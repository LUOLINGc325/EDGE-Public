# Spectral Clock Thresholds and Critical Minimax Laws for Hamiltonian Recovery

## Abstract

We study Hamiltonian recovery with bounded causal uncertainty in evolution times. For an arbitrary known finite Hermitian spectrum \(G\), the unknown generator is \(H_\theta=\theta G\), \(\theta\in[-R,R]\). Each classically commanded duration \(t\) is replaced by an unobserved nonnegative duration \(s\) with \(|s-t|\le\delta\). Let \(D\) be the set of positive spectral gaps of \(G\), and let \(L(D)\) be the supremum of the lengths of intervals on which a real linear combination of \(\{\sin(dv):d\in D\}\) is strictly positive. The sharp operational threshold is \(R\delta=L(D)/2\). At or above it a legal timing strategy makes the two extreme parameters indistinguishable under arbitrary ancillary and adaptive quantum protocols, so their minimax root mean squared error is \(R\). Below it a fixed measurement of all relevant spectral coherence moments and multiscale localization achieve the optimal \(1/T\) order on the full parameter interval. The positive-interval and moment-duality tools are classical; the result identifies their exact operational role in this timing oracle.

The three-level family \(G_m=\operatorname{diag}(0,m,2m+1)\) has \(L(D)=3\pi/(2m+1)\). The ratio of its sharp timing tolerance to that of protocols restricted on each call to a classically selected pair of spectral levels is \(3m/(2m+1)\). It equals one for \(m=1\), is strictly greater than one for every \(m\ge2\), and approaches \(3/2\). Positive trigonometric certificates and finite moment-null clocks give matching bounds. After normalizing the spectral radius, the threshold is discontinuous at a symmetric limiting spectrum. A finite-time lower bound shows that exploiting this discontinuity requires time diverging inversely with the spectral asymmetry.

For the qubit \(G=Z\), the threshold is \(R\delta=\pi/4\), and we additionally identify the full continuous-parameter minimax risk as it is approached. Put \(\gamma=\pi/4-R\delta\). If \(\gamma^2N\to v\) and \(\gamma^2RT\to u\), then the minimax mean squared error divided by \(R^2\) converges to
\[
J\!\left(\min\{v,4u/\pi\}\right),\qquad
J(w)=\mathbb E\left[\{1-\tanh(4w+2\sqrt w Z_0)\}^2\right],
\quad Z_0\sim N(0,1).
\]
Here \(J(0)=1\) and \(J(\infty)=0\). This is the familiar binary Gaussian estimation curve; the result identifies its exact appearance in a continuous-frequency quantum problem with two resource constraints and a causal timing nuisance. The lower bound follows from one Bernoulli program that simulates every commanded duration under a legal least-favourable clock. A finite measurement grid identifies the frequency away from the two confounded endpoints at asymptotically negligible cost, and a robust soft Ramsey estimator supplies the matching global upper bound. For the endpoint binary subproblem we also obtain exact finite-call squared, absolute and testing risks whenever the total-time budget permits the optimal repeated interrogation time.

For the qubit, any fixed minimum allowed query duration leaves the consistency threshold unchanged, with nonuniform constants. Separate controlled-unitary and relative-timing variants respectively double the absolute-error threshold and produce an exact scale floor. Complete deterministic fixed-clock and compact-calibration stability results are included with their proofs; their full projective-matrix observations are distinct from quantum measurement resources.

## Organization and notation

Part I establishes the qubit absolute-timing threshold, Part II treats a minimum allowed query duration, Part III proves the exact binary resource formulas, and Part IV proves the qubit full-interval critical minimax law. Part V proves the general finite-spectrum threshold classification, the exact three-level family, and its finite-time limitations. The controlled and relative-timing variants occur within Part I. Appendices A–D contain the complete deterministic fixed-clock, calibration-fiber, uniform small-noise, and nonwrapping-qubit analyses. Section and equation labels are local to each named part or appendix; a cross-part reference always names its part. In particular the deterministic calibration reference time denoted \(\tau\) in Appendix B is not an exact clock supplied to the operational model.

All operational minimax statements take an infimum over finite protocols, allowing the finite call count to grow with the resource budget. Controls and state preparation are parameter independent and occur between channel invocations. The actual duration is not returned as classical side information. No coherent superposition of commanded durations, control Hamiltonian inside an invocation, or trusted timer revealing the actual duration is supplied. A controlled-unitary oracle is introduced only in its explicitly separate variant. Resource budgets in the principal theorems are branchwise upper bounds on the sum of commanded durations. Stated constant-factor comparisons with actual evolution time do not identify the two budget definitions or transfer their exact critical constants.

## Relation to established methods

Robust phase estimation, multiscale phase lifting, and confidence-budget allocation already support Heisenberg-order single-parameter estimation [Q1–Q4]. The corrected robust-phase-estimation analysis must be used: the erratum to [Q1] and the stage-ratio condition studied in [Q2] prevent an unjustified fixed-doubling argument near a large phase-error threshold. Our proof uses the standard mechanisms with a ratio approaching one as necessary. Their presence is not itself a contribution.

Programmable-channel and classical-simulation bounds likewise predate this problem [Q5–Q7]. The parameter-independent-processor condition in the erratum to [Q7] is essential. Environment-seizable channels can have exact finite-call testing performance equal to that of their environment states, with dephasing as an explicit example [Q8]. Bosonic dephasing sensing already has exact classical phase-density reductions in the energy-unconstrained setting and a general random-time simulation observation [Q9]. Thus a fixed dephasing pair's binomial decision formula, a generic absence of adaptive advantage, and a quantum-to-classical simulation principle are not new claims here. The additional step is one physically admissible bounded clock strategy with the same sign-dependent Bernoulli program for every commanded duration, together with an attaining procedure robust against every allowed causal clock.

The function \(J\) is the binary-input Gaussian-channel minimum mean squared error, whose posterior mean has the familiar hyperbolic-tangent form [Q10]. Two-stage localization is also established, including in regular quantum local asymptotic normality [Q11]. The critical theorem below is not a new central limit theorem or a new Gaussian posterior. It proves that the minimax risk over the entire continuous frequency interval, under arbitrary causal bounded timing errors, has exactly this limit with effective parameter \(\min\{v,4u/\pi\}\). The finite grid handles a nonidentifiable endpoint pair at the limiting clock bound; a two-point lower bound alone would not establish this global statement.

Learning without short-time access is studied by Shin, Lee and Oh [Q12], who discuss timing imprecision as a further direction. Our minimum-duration theorem addresses the known-axis single-frequency channel family under a hard absolute bound. It does not establish their many-parameter sparse-Hamiltonian complexity claims with imperfect timing, nor a uniform bound as the minimum allowed duration diverges. The exact full-interval critical law assumes the unrestricted commanded-duration set, including the specified Ramsey time. It is not automatically a critical law for every additional minimum-duration constraint.

Specified-frequency zero-free intervals have a substantial mathematical history. Kozma and Oravecz formulate and solve several such extremal problems [Q14]; their general sine-and-cosine class is different from the odd sine space imposed here by the two opposite parameter values. The equivalence between a positive linear combination, separation from a moment-curve convex hull, and a finite positive quadrature is standard [Q15]. Common phase uncertainty acts on spectral coherences through the Fourier components of one probability law [Q16]. None of these principles is a new claim of Part V. Its contribution is the complete necessity-and-achievability link to the bounded causal timing oracle, including Heisenberg-order recovery on the continuous parameter interval, and the explicitly solved spectrum family.

Multilevel gains under common phase noise are also known: Dey et al. study stochastic ac-field estimation and demonstrate advantages over two-extreme-level probes in some regimes [Q17]. Their stochastic information criteria differ from a worst-case duration bound and an exact consistency threshold. We therefore claim the specific hard-clock threshold family and the precisely defined adaptive spectral-pair comparison, not a first general multilevel advantage. Likewise, Hamiltonian-distance limits on ancillary and adaptive discrimination already imply inverse-perturbation time costs [Q18]. Our spectral-discontinuity bound couples those estimates to a legal common rounding clock and the commanded-time budget; it does not introduce a new time-energy principle.

The deterministic appendices address other information models. In particular, taking relative evolutions to synthesize a shorter evolution is already an established technique [Q13], and scalar aliasing, phase unwrapping, calibration-scale ambiguity, and transformation-group identifiability have substantial prior literature cited in those appendices. No complete projective observation is silently treated as one quantum sample. No global priority claim follows from the finite literature comparison.

## References for the operational analysis

[Q1] S. Kimmel, G. H. Low and T. J. Yoder. Robust calibration of a universal single-qubit gate set via robust phase estimation. *Physical Review A* **92**, 062315 (2015). [doi:10.1103/PhysRevA.92.062315](https://doi.org/10.1103/PhysRevA.92.062315). Use the corrected author version and [Erratum, *Physical Review A* **104**, 069901 (2021)](https://doi.org/10.1103/PhysRevA.104.069901).

[Q2] A. E. Russo et al. Consistency testing for robust phase estimation. *Physical Review A* **103**, 042609 (2021). [doi:10.1103/PhysRevA.103.042609](https://doi.org/10.1103/PhysRevA.103.042609).

[Q3] H. Li, Y. Tong, T. Gefen, H. Ni and L. Ying. Heisenberg-limited Hamiltonian learning for interacting bosons. *npj Quantum Information* **10**, 83 (2024). [doi:10.1038/s41534-024-00881-2](https://doi.org/10.1038/s41534-024-00881-2). The robust frequency-estimation comparison uses Appendix A of the [author manuscript](https://arxiv.org/abs/2307.04690).

[Q4] K. Rudinger, S. Kimmel, D. Lobser and P. Maunz. Experimental Demonstration of a Cheap and Accurate Phase Estimation. *Physical Review Letters* **118**, 190502 (2017). [doi:10.1103/PhysRevLett.118.190502](https://doi.org/10.1103/PhysRevLett.118.190502).

[Q5] Z. Ji, G. Wang, R. Duan, Y. Feng and M. Ying. Parameter Estimation of Quantum Channels. *IEEE Transactions on Information Theory* **54**, 5172–5185 (2008). [doi:10.1109/TIT.2008.929940](https://doi.org/10.1109/TIT.2008.929940).

[Q6] R. Demkowicz-Dobrzański, J. Kołodyński and M. Guţă. The elusive Heisenberg limit in quantum-enhanced metrology. *Nature Communications* **3**, 1063 (2012). [doi:10.1038/ncomms2067](https://doi.org/10.1038/ncomms2067).

[Q7] S. Pirandola and C. Lupo. Ultimate Precision of Adaptive Noise Estimation. *Physical Review Letters* **118**, 100502 (2017). [doi:10.1103/PhysRevLett.118.100502](https://doi.org/10.1103/PhysRevLett.118.100502), with [Erratum, **119**, 129901 (2017)](https://doi.org/10.1103/PhysRevLett.119.129901).

[Q8] M. M. Wilde, M. Berta, C. Hirche and E. Kaur. Amortized channel divergence for asymptotic quantum channel discrimination. *Letters in Mathematical Physics* **110**, 2277–2336 (2020). [doi:10.1007/s11005-020-01297-7](https://doi.org/10.1007/s11005-020-01297-7). The finite-call comparison uses Section VII.B of the author manuscript, including its dephasing example.

[Q9] Z. Huang, L. Lami and M. M. Wilde. Exact Quantum Sensing Limits for Bosonic Dephasing Channels. *PRX Quantum* **5**, 020354 (2024). [doi:10.1103/PRXQuantum.5.020354](https://doi.org/10.1103/PRXQuantum.5.020354).

[Q10] D. Guo, S. Shamai and S. Verdú. Mutual Information and Minimum Mean-Square Error in Gaussian Channels. *IEEE Transactions on Information Theory* **51**, 1261–1282 (2005). [doi:10.1109/TIT.2005.844072](https://doi.org/10.1109/TIT.2005.844072).

[Q11] J. Kahn and M. Guţă. Local Asymptotic Normality for Finite Dimensional Quantum Systems. *Communications in Mathematical Physics* **289**, 597–652 (2009). [doi:10.1007/s00220-009-0787-3](https://doi.org/10.1007/s00220-009-0787-3).

[Q12] M. Shin, J. Lee and C. Oh. Heisenberg-Limited Hamiltonian Learning Without Short-Time Control. *PRX Quantum* **7**, 043011 (2026). [doi:10.1103/kjvf-jgqj](https://doi.org/10.1103/kjvf-jgqj).

[Q13] M. Holzäpfel, T. Baumgratz, M. Cramer and M. B. Plenio. Scalable reconstruction of unitary processes and Hamiltonians. *Physical Review A* **91**, 042129 (2015). [doi:10.1103/PhysRevA.91.042129](https://doi.org/10.1103/PhysRevA.91.042129).

[Q14] G. Kozma and F. Oravecz. On the gaps between zeros of trigonometric polynomials. *Real Analysis Exchange* **28**(2), 447–454 (2002/03). [Author manuscript](https://arxiv.org/abs/math/0601021). The inspected preprint was posted in 2006; its formula permits general sine and cosine coefficients.

[Q15] F. Cantor, J. D’Amico, F. Frick and E. Myzelev. Roots of real-valued zero mean maps: Compositions of linear functionals and equivariant maps. *European Journal of Mathematics* **12**, article 1 (2026). [doi:10.1007/s40879-025-00870-5](https://doi.org/10.1007/s40879-025-00870-5).

[Q16] I. Marvian and R. W. Spekkens. Modes of asymmetry: The application of harmonic analysis to symmetric quantum dynamics and quantum reference frames. *Physical Review A* **90**, 062110 (2014). [doi:10.1103/PhysRevA.90.062110](https://doi.org/10.1103/PhysRevA.90.062110).

[Q17] A. Dey, S. Mouradian, C. Lupo and Z. Huang. Quantum-Optimal Frequency Estimation of Stochastic ac Fields. *Physical Review Letters* **135**, 130802 (2025). [doi:10.1103/v4x6-2dzs](https://doi.org/10.1103/v4x6-2dzs).

[Q18] Y. Aharonov, S. Massar and S. Popescu. Measuring energy, estimating Hamiltonians, and the time-energy uncertainty relation. *Physical Review A* **66**, 052107 (2002). [doi:10.1103/PhysRevA.66.052107](https://doi.org/10.1103/PhysRevA.66.052107).

## Part I. Operational timing threshold and variants

The statement concerns an operational quantum channel oracle and a one-parameter qubit family; it does not assert a matching upper bound for arbitrary unknown matrix Hamiltonians.

### 1. Oracle, risk, and adversary

The unknown parameter is theta in [-R,R], where R>0. The Hamiltonian is H_theta=theta Z, Z=diag(1,-1). For a commanded duration t>=0 the oracle applies the channel

    C_theta,s(rho) = exp(-i theta s Z) rho exp(i theta s Z),

where the actual duration s satisfies s>=0 and |s-t|<=delta. The clock adversary may choose a new actual duration on every call, may know theta and the complete previous classical transcript, and may randomize. Its choice is made before the fresh measurement result of that call. The construction below also allows dependence on the current prepared state, because that state is always the same known state. The adversary is causal, not a postselection rule conditioned on a future measurement result.

Algorithms may use ancillas, arbitrary theta-independent quantum controls between oracle invocations, classical adaptation, and classical randomness. Durations are commanded classically. The actual duration s is not returned as readable classical side information, and no trusted external timer that reveals s is supplied. The worst-case sum of commanded durations is at most T on every branch. The oracle is a channel oracle: controlled-U access that would expose an otherwise global phase is not supplied.

Define

    M(R,delta,T) = inf_alg sup_theta sup_causal_clock E[(theta_hat-theta)^2],
    e(R,delta,T) = sqrt(M(R,delta,T)).

An estimate can always be clipped to [-R,R] without increasing squared or absolute error. The zero estimate has e<=R. Expectations refer to the algorithm's quantum measurement outcomes and any randomness, not to a probabilistic clock model.

### 2. Exact nonidentifiability threshold

**Theorem A.** If R delta >= pi/4, then

    e(R,delta,T)=R

for every finite or unbounded resource budget. The deterministic worst-case expected absolute error is also exactly R. The impossibility holds even if one permits arbitrary numbers of calls, arbitrary ancillas, and adaptive controls.

**Proof.** Put h=pi/(2R). Let s(t) be a nearest element of h Z_{>=0} to t, with a deterministic convention at ties. Every t>=0 is within h/2=pi/(4R)<=delta of a nonnegative grid point. Thus this is an admissible timing strategy independent of the unknown sign. At s=kh,

    exp(-i R s Z)=exp(-i k pi Z/2),
    exp(+i R s Z)=(-1)^k exp(-i k pi Z/2).

The two unitaries define exactly the same channel, including when tensored with any ancilla. The same rounding strategy therefore gives identical quantum channels, and hence identical distributions of the complete adaptive transcript, in the worlds theta=R and theta=-R. If X is the common law of the final estimate,

    (E[(X-R)^2]+E[(X+R)^2])/2 = E[X^2]+R^2 >= R^2.

The average absolute loss is at least R by the triangle inequality. This proves both lower bounds, and the zero estimate attains them. The argument does not rely on a long-time phase approximation or a matrix-tomography reduction. QED.

**Boundary and scope.** Equality R delta=pi/4 is included. For controlled-U access, the sign-dependent factor (-1)^k can be observable, so Theorem A cannot be transferred to that different oracle. No assumption of independent or identically distributed jitter was used.

### 3. Robust phase estimation at a single commanded time

Assume a=R delta< pi/4, and put beta=2a< pi/2. Prepare the qubit in |+>=(|0>+|1>)/sqrt(2). Its output at actual time s has Bloch vector

    (cos(2 theta s), sin(2 theta s), 0).

Use the fixed four-outcome POVM

    (I+X)/4, (I-X)/4, (I+Y)/4, (I-Y)/4.

These positive operators sum to I. Associate their outcomes with the vectors (2,0), (-2,0), (0,2), (0,-2), respectively. The vector W has conditional expectation equal to the first two output Bloch coordinates. The fixed POVM avoids a requirement that the adversary fail to anticipate a future choice between X and Y measurement settings.

Repeat this experiment N times at the same commanded time t. With phi=2 theta t modulo 2pi, every actual phase is phi+e with |e|<=beta. For randomized clocks the conditional mean is in the convex hull of this arc. In either case, the average of the N conditional means remains in the convex hull of the same arc.

Fix beta< b< pi/2, and let g=b-beta>0. Let u=(cos phi,sin phi), and let u_perp be its counterclockwise perpendicular. The unit vectors

    n_+ = sin(b) u + cos(b) u_perp,
    n_- = sin(b) u - cos(b) u_perp

satisfy, for every point u_e on the phase arc,

    n_+ dot u_e = sin(b+e) >= sin(b-beta),
    n_- dot u_e = sin(b-e) >= sin(b-beta).

Indeed b+/-e lies in [b-beta,b+beta] subset (0,pi); the smaller of its two endpoint sines is sin(b-beta), since cos(b)>0. Consequently the same inequalities hold for each conditional mean and their average mu_bar. The intersection of the strict half-planes n_+ dot v>0 and n_- dot v>0 is the nonzero angular sector of half-angle b centered at u.

Each coordinate of W lies in [-2,2]. The bounded conditional-range martingale form of Hoeffding's inequality therefore yields

    P(|N^{-1} sum W_x - N^{-1} sum E[W_x|past]| >= x)
        <= 2 exp(-N x^2/8),

and the same for y. This inequality follows directly by applying the conditional Hoeffding exponential bound at each observation and iterating conditional expectation; independence of actual clock errors is unnecessary. A union bound at x=sin(g)/(2 sqrt(2)) gives

    P(||W_bar-mu_bar||_2 >= sin(g)/2)
        <= 4 exp(-N sin^2(g)/64).                    (P1)

On the complementary event both half-plane inequalities remain strictly positive, so W_bar is nonzero and its argument phi_hat obeys circular distance

    dist_{2pi}(phi_hat,phi) < b.                    (P2)

When W_bar=0 define phi_hat arbitrarily. This only affects the failure event. Thus a commanded-time phase estimate with error b< pi/2 is available with exponentially small failure probability uniformly over every causal bounded timing strategy, including strategies that vary on every invocation.

### 4. Multiscale unwrapping up to the sharp threshold

Choose the explicit parameters

    b=(beta+pi/2)/2 = a+pi/4,
    g=b-beta = pi/4-a,
    q=pi/(2b)>1,
    t0=pi/(4R),
    tj=q^j t0,  j=0,...,L.

Then

    (q+1)b = pi/2+b < pi.                         (U1)

All commanded times satisfy tj>=t0>delta, so the nonnegative-time condition causes no issue in this construction.

Let theta_hat_{-1}=0. At stage j, obtain phi_hat_j by the single-time experiment and set

    theta_raw_j = theta_hat_{j-1}
                  + wrap_{[-pi,pi)}(phi_hat_j-2tj theta_hat_{j-1})/(2tj),
    theta_hat_j = projection of theta_raw_j onto [-R,R].            (U2)

This is simply the candidate phase lift nearest the preceding estimate, followed by clipping. Always,

    |theta_hat_j-theta_hat_{j-1}| <= pi/(2tj).      (U3)

If stage zero satisfies (P2), then the true unwrapped phase lies in [-pi/2,pi/2]; adding an error of magnitude < b< pi/2 stays in (-pi,pi). Hence the nearest lift is correct and

    |theta_hat_0-theta| <= b/(2t0).

Inductively, suppose stages through j-1 were good. The predicted phase differs from the true unwrapped phase by at most q b. A good new phase estimate has some lift within b of the true phase. By (U1), its distance from the prediction is less than pi, so (U2) chooses that lift. Clipping cannot worsen the error. Thus, on simultaneous success of stages 0,...,j,

    |theta_hat_j-theta| <= b/(2tj).                (U4)

The use of q near 1 as a approaches pi/4 is essential. A proof that fixes q=2 and requires 3b< pi would introduce a strictly smaller artificial threshold.

### 5. Expected squared error without a logarithmic time loss

Put

    A=64/sin^2(g),
    pj=(1/4) q^{-3(L-j)},
    Nj=ceil(A [log(16)+3(L-j) log(q)]).             (R1)

By (P1), conditional on every history before a stage, its failure probability is at most pj. On the event of no failure, (U4) gives squared error at most b^2/(4tL^2).

Suppose j is the first failed stage. For j>=1, the error immediately before it is at most q b/(2tj). For j=0 the same expression bounds the initial error, because q b=pi/2 and R=pi/(4t0). The deterministic increment bound (U3) then gives, regardless of what happens at all later stages,

    |theta_hat_L-theta| <= C0/tj,
    C0=pi/4 + pi q/[2(q-1)].                      (R2)

Indeed sum_{i=j}^L 1/ti <= q/[(q-1)tj]. Since the probability that j is the first failure is at most pj,

    E[(theta_hat_L-theta)^2]
        <= b^2/(4tL^2) + C0^2 sum_{j=0}^L pj/tj^2
        <= K^2/tL^2,
    K^2=b^2/4 + (C0^2/4) q/(q-1).                (R3)

The total commanded duration satisfies

    S_L=sum Nj tj <= B tL,
    B=(A log(16)+1) q/(q-1)
      +3 A log(q) q/(q-1)^2.                      (R4)

This follows from the exact geometric sums sum q^{-r}=q/(q-1) and sum r q^{-r}=q/(q-1)^2, with the ceiling bounded by one. The total number of queries is at most

    (L+1)(A log(16)+1)
        +(3/2) A log(q) L(L+1),                   (R5)

which is O_a(log^2(2+RT)).

For T>=B t0 choose the largest integer L with B tL<=T. Then tL>T/(Bq), and (R3) gives root mean squared error at most BqK/T. For smaller T use the zero estimate. Since qK>=q b/2=pi/4, the constant C(a)=BqK also satisfies C(a)>=B pi/4. Consequently the two regimes combine into the uniform bound

    e(R,delta,T) <= min{R, C(Rdelta)/T},           (R6)

for every T>0. C(a) is finite for each a< pi/4, and is not asserted uniformly bounded as a approaches the threshold.

The actual total evolution duration is at most

    sum s <= sum (t+delta)
           <= (1+delta/t0) sum t
           = (1+4Rdelta/pi) S_L <2 S_L.           (R7)

Thus the same Heisenberg order holds if one budgets worst-case actual total evolution, after a constant rescaling. This is not merely a conclusion in a matrix observation norm.

### 6. Matching Heisenberg lower order below threshold

The adversary may choose perfect timing s=t. For this submodel, a channel hybrid bound gives total output trace distance at most |theta-theta'| T for any finite protocol with total interrogation duration at most T (trace distance here is half the trace norm). Here is an explicit adaptive-budget proof. Before a query, represent the two worlds by classical-quantum states with subnormalized quantum blocks rho_h and sigma_h at common classical histories h. The algorithm commands the same function t(h) of a history in the two worlds. Insert C_theta,t(h)(sigma_h) between C_theta,t(h)(rho_h) and C_theta',t(h)(sigma_h). Contractivity and Duhamel give

    D(new_rho,new_sigma) <= D(rho,sigma)
        + |theta-theta'| sum_h tr(sigma_h) t(h).

The bound also holds with ancillary systems: the single-query unitary difference is at most |theta-theta'|t, and it bounds the output trace distance of any normalized state. Subsequent common instruments are contractive in classical-quantum trace distance. Summing the displayed recursion over all queries charges precisely the expected total commanded time in the theta' world, which is <=T by the branchwise budget. Thus the bound is |theta-theta'|T, not a sum of unrelated worst-case branch durations. Terminated branches can be padded by zero-duration identity queries. This proof includes arbitrary ancillas, intermediate measurements and classical adaptation.

Take the two parameters theta=+eta and theta=-eta with

    eta=min{R,1/(4T)}.

Their transcript trace distance is at most 2 eta T<=1/2. Every binary test between them has average error at least 1/4. Turning an estimator into a sign test shows that its average squared loss is at least eta^2/4. Therefore

    e(R,delta,T) >= (1/8) min{R,1/T}.              (R8)

The numerical constant is deliberately loose. If the admissible protocol definition allows an unbounded number of calls with a convergent duration sum, apply the finite-query bound to truncations; the finite-protocol convention specified in the introduction applies; any extension to countably infinite protocols requires the stated operational limit and continuity convention. The constructive algorithm is finite.

Combining (R6), (R8), and Theorem A gives the sharp consistency threshold:

    Rdelta < pi/4:  e(R,delta,T) = Theta_{Rdelta}(min{R,1/T});
    Rdelta >= pi/4: e(R,delta,T) = R for every T.

The exact minimax leading constant below threshold is not computed. This theorem proves the threshold and optimal resource order.

### 7. Confidence bounds

Given p in (0,1), allocate per-stage failure probabilities

    pj=p(1-q^{-1}) q^{-(L-j)}.

The sum is at most p. Taking Nj according to (P1) gives total commanded duration at most

    tL times a finite a-dependent constant times [1+log(1/p)].

On all successes the error is at most b/(2tL). Thus there is a confidence-(1-p) estimator with error at most C_a[1+log(1/p)]/T and no additional log(T) factor in total interrogation time. Counts remain finite. This confidence statement is separate from the expected-squared-error allocation (R1).

### 8. Scope of the qubit results

1. The model is the scalar qubit Hamiltonian family theta Z with a known bound R, bounded adversarial *absolute* timing error on each invocation, and the usual projective channel oracle.
2. The supercritical strategy rounds every commanded time to one physical grid, independent of theta's sign, and proves impossibility for all quantum strategies in that model.
3. The subcritical construction uses only preparation of |+>, a fixed four-outcome POVM, geometric interrogation times, and classical unwrapping. It tolerates arbitrary causal correlations in timing error and uses actual total evolution O(T).
4. It does not solve general many-parameter sparse Hamiltonian learning, fixed unknown multiplicative calibration, noncausal postselection noise, or controlled-unitary global-phase access.
5. Single-time phase concentration and multiscale phase unwrapping are classical mathematical mechanisms in quantum phase-estimation analysis. The fixed-oracle threshold and its resource consequences are the model-specific results; the established phase-estimation ingredients are attributed in the introduction.

### I.A. Controlled-unitary access doubles the absolute timing threshold

Now supply the controlled oracle

    CU_theta(s) = |0><0| tensor I + |1><1| tensor exp(-i theta s Z)
               = diag(1,1,exp(-i theta s),exp(i theta s)),

as a quantum channel on control and target. All other rules, including the nonnegative actual duration and per-invocation absolute jitter, are unchanged. Let e_c denote the corresponding minimax RMSE.

**Theorem B.** For this controlled oracle,

    Rdelta >= pi/2: e_c(R,delta,T)=R for every T;
    Rdelta < pi/2:  c min{R,1/T} <= e_c(R,delta,T)
                         <= min{R,C_c(Rdelta)/T},

where c>0 is numerical and C_c(a)< infinity for every fixed a< pi/2. The upper algorithm uses O_a(log^2(2+RT)) calls and actual total evolution at most (1+2Rdelta/pi) times its commanded budget, hence less than twice that budget.

**Supercritical proof.** Round each t>=0 to a nearest nonnegative point of (pi/R) Z. The rounding error is <=pi/(2R)<=delta. At s=k pi/R,

    CU_{+R}(s)=diag(1,1,(-1)^k,(-1)^k)=CU_{-R}(s).

These are now equal unitaries, not just equal projective classes. The same adaptive-transcript and two-endpoint loss proof as Theorem A applies.

**Subcritical proof.** Prepare the target in the known +1 eigenstate of Z and the control in |+>. The control output has a relative phase -theta s. Change the sign of the recorded Y coordinate so that its phase convention is theta s. The single-time proof above applies with phase sensitivity kappa=1 instead of kappa=2, and beta=Rdelta< pi/2. Set

    b=(beta+pi/2)/2, g=b-beta, q=pi/(2b), t0=pi/(2R).

Use the same phase-estimation sample counts, but divide the unwrapped phase by tj rather than 2tj. A good stage gives error b/tj; an arbitrary step changes the estimate by at most pi/tj. The phase-unwrapping condition remains (q+1)b< pi. For a first failure at j the terminal error is at most C0_c/tj with

    C0_c=pi/2+pi q/(q-1),
    K_c^2=b^2+(C0_c^2/4)q/(q-1).

The same B from (R4), now computed at the controlled beta, gives C_c=BqK_c. Since tj>=t0>delta, actual time is <=(1+delta/t0) commanded time=(1+2Rdelta/pi) commanded time. The lower bound uses perfect timing; the controlled query has theta-generator |1><1| tensor Z with operator norm one, so the same Duhamel/hybrid proof applies unchanged. QED.

The factor-of-two change is a property of the oracle. In the ordinary channel family, exp(-i theta s Z) and its negative implement the same channel; controlled access can expose that sign relative to the unaffected control branch. Both theorems permit the customary global phase equivalence of the *whole* oracle, but the controlled oracle has identity entries anchoring that phase.

### I.B. Relative timing error has a nonvanishing scale floor

Consider instead the relative-jitter rule

    (1-eta)t <= s <= (1+eta)t,  t>=0,

with eta>=0 and actual durations nonnegative. For eta>=1, s=0 is admissible for every command; choosing it makes every query the identity. Thus minimax RMSE and expected absolute error are exactly R for all T.

For 0<=eta<1, define

    rho=(1+eta)/(1-eta),
    F=R(1-rho^{-1})/2=eta R/(1+eta).

For either the ordinary or controlled oracle, the asymptotic worst-case RMSE is exactly

    lim_{T->infinity} e_relative(R,eta,T)=F.        (B1)

The same limit holds for worst-case expected absolute error. This statement computes the limiting floor, not a sharp convergence rate above the floor.

**Lower bound.** Compare theta_+=R and theta_-=R/rho. In the first world use the fixed multiplier s=(1-eta)t, and in the second use s=(1+eta)t. Then theta_+s_+=theta_-s_- at every command. The unitaries, including controlled unitaries when supplied, are identical at every step of any adaptive strategy. Their parameter distance is 2F, so two-point squared and absolute loss arguments give the floor F at every T. This is the ordinary reciprocal scale ambiguity; it is explicitly not claimed to be a new general gauge principle.

**Matching asymptotic upper bound with finite measurements.** Let kappa=2 for the ordinary Ramsey experiment and kappa=1 for the controlled Ramsey experiment. Use one fixed commanded time

    t*=pi/[8 kappa R(1+eta)].

All allowed phases kappa theta s belong to [-pi/8,pi/8]. At a fixed theta, their interval is between kappa t*(theta-eta|theta|) and kappa t*(theta+eta|theta|). The mean of any collection of conditional Bloch vectors lies in the convex hull of that short phase arc. Its argument lies in the same interval, and its length is at least cos(pi/8). Apply the same fixed four-outcome POVM N times. The bounded martingale estimate implies, uniformly over theta and causal relative-jitter strategies, that its empirical argument is within o(1) of that mean argument with probability 1-o(1). For example choose a coordinate error N^{-1/4}; the failure probability is at most 4 exp(-c sqrt(N)). Dividing by kappa t* yields a scalar a_N within e_N=o(1) of some z in

    [theta-eta|theta|, theta+eta|theta|].

Let I_N be all theta' in [-R,R] whose corresponding interval contains a point within e_N of a_N, and return its midpoint when nonempty. Define f(theta)=theta-eta|theta| and g(theta)=theta+eta|theta|. Both are strictly increasing and their inverse Lipschitz constants are at most 1/(1-eta). Hence I_N is a closed interval and its diameter is at most the maximal noiseless interval diameter plus 2e_N/(1-eta).

The maximal noiseless interval diameter is 2F. To see this, for z>=0 the feasible set is

    [z/(1+eta), min{R,z/(1-eta)}],

when nonempty. Its width increases up to z=(1-eta)R and then decreases, attaining R-R/rho=2F there. Negative z is symmetric; at z=0 the only feasible parameter is zero. Thus on the good event the midpoint loss is at most F+e_N/(1-eta). The estimate is clipped, so its loss is bounded by 2R on the failure event. Taking N=floor(T/t*) and then T->infinity proves the upper limit F for RMSE and absolute loss. QED.

This asymptotic upper argument uses actual total time <=(1+eta)T. For eta=0 it only proves convergence to zero; the sharper 1/T resource order is furnished by the absolute-jitter theorem at delta=0. No rate above F is asserted for eta>0.

### I.C. Zero-time calls and random timing

**Zero-time calls do not invalidate the minimax lower bounds.** Under absolute jitter, command t=0 permits a positive actual duration, but it also permits s=0. An adversary can always choose the identity at every such call. In the perfect-timing lower-bound submodel it necessarily does so. Infinitely many zero-duration calls therefore cannot supply guaranteed information. The constructive algorithms never use this loophole: all their commanded durations are at least the strictly positive t0>delta, and their actual resource use is explicitly bounded. Under relative jitter, t=0 forces s=0.

For definiteness the theorems may take the infimum over finite quantum protocols with a finite maximum number of calls and a branchwise duration budget. The infimum allows this finite number to grow with T. If countably infinite protocols with summable durations are admitted, the same lower bound follows for limits of finite truncations whenever the operational final-state/decision limit is required to exist; Theorem A/B's channel equality is unaffected even without a budget. The finite constructive upper bound is already enough for the displayed rate.

**Random adversaries.** Clock choices may be randomized and correlated with all previous measurement outcomes. Conditional on the past, an upper-bound query output is then a mixture of the allowable phase states. Every conditional mean remains in the same convex arc wedge, which is the only property used in the martingale proof. There is no independent-jitter hypothesis. A coherent oracle that couples to an unobserved time register or an adversary allowed to choose s after the current measurement outcome is a different model and is not covered by the proof.

## Part II. A fixed minimum query duration

### Statement

Let the ordinary qubit channel oracle have Hamiltonian \(H_\theta=\theta Z\), \(\theta\in[-R,R]\), and causal absolute timing error \(|s-t|\le\delta\), \(s\ge0\). Impose in addition a fixed minimum commanded duration \(t\ge\tau>0\) on each informative call. The algorithm may make no calls. Its total commanded duration is at most \(T\) on every branch.

For every fixed \(R>0,\tau>0\), and \(a=R\delta<\pi/4\), there is a finite-query Ramsey protocol with
\[
\left(\sup_{\theta,\text{causal clock}}\mathbb E(\widehat\theta-\theta)^2\right)^{1/2}
\le \min\{R,C(a,R\tau)/T\}.
\]
The lower order \(c\min\{R,1/T\}\) remains valid. If \(a\ge\pi/4\), the exact risk is \(R\) for every budget, by the same rounding clock as in the unrestricted theorem. Thus a finite minimum available evolution time does not change the sharp absolute-jitter consistency threshold for this one-parameter oracle. Constants and finite initialization costs may depend on \(R\tau\); no uniform claim in a growing minimum time is made.

### Phase primitive and finite initialization

Use the already proved causal four-outcome-POVM phase primitive. Put
\[
\beta=2R\delta<\pi/2,\quad
b=(\beta+\pi/2)/2<\pi/2,\quad
g=b-\beta>0,\quad q=\pi/(2b)>1.
\]
At any commanded time, \(N\) repetitions give a circular phase estimate within \(b\) of \(2\theta t\) except with conditional probability at most
\(4\exp[-N\sin^2(g)/64]\), under every causal timing strategy.

Let
\[
t_b=\max\{\tau,\pi/(4R)\},\quad
d_0=\min\{R,b/t_b\},\quad
\kappa=\pi-2b>0,\quad
h=\kappa/(8R),\quad
K=\left\lceil\frac{\pi}{d_0h}\right\rceil,
\quad u_j=t_b+jh\ (0\le j\le K).
\]
All these times obey the minimum constraint. They form a finite grid, fixed independently of \(T\).

**Separation lemma.** For every \(d\in[d_0,2R]\), at least one grid time obeys
\[
\operatorname{dist}_{2\pi}(2du_j,0)>2b.
\]
Indeed, as \(u\) ranges over \([t_b,t_b+\pi/d_0]\), the phase \(2du\) ranges over an interval of length at least \(2\pi\), hence equals \(\pi\) modulo \(2\pi\) somewhere. A grid point is within \(h\) of that time, and the circular phase change is at most \(4Rh=\kappa/2\). Its distance from zero is at least \(\pi-\kappa/2>\pi-\kappa=2b\). The last grid point lies beyond the right endpoint when necessary, so there is always a grid point within \(h\).

At each \(u_j\) estimate the phase with tolerance \(b\). Define the compact set
\[
S=\{x\in[-R,R]:\operatorname{dist}_{2\pi}(2u_jx,\widehat\phi_j)\le b\text{ for all }j\}.
\]
On simultaneous success the true parameter lies in \(S\). If \(x,y\in S\), the circular triangle inequality gives \(\operatorname{dist}_{2\pi}(2u_j(x-y),0)\le2b\) for every grid time. The separation lemma therefore implies \(|x-y|< d_0\). Set the initial estimate to the midpoint of \(\min S\) and \(\max S\), using zero if \(S\) is empty. On success,
\[
|\widehat\theta_b-\theta|\le d_0/2\le b/(2t_b).
\]
This is a finite classical computation: each constraint is a finite union of closed intervals inside \([-R,R]\); their intersection, extrema, and midpoint can be computed. No full propagator matrices or oracle access beyond the stated measurements is used.

### Resource allocation and subsequent refinement

Choose a terminal stage \(L\ge1\), with \(t_L=q^Lt_b\). Make the total initialization failure probability at most
\[
p_{\rm init}=\min\{1/4,(4R^2t_L^2)^{-1}\}
\]
by assigning each of the \(K+1\) grid estimates failure probability \(p_{\rm init}/(K+1)\). The required repetitions at each grid time are at most a constant depending on \(a,R\tau\) times \(L+1\), since \(R t_L=(Rt_b)q^L\). Therefore the entire initialization time is at most \(C_1(a,R\tau)(L+1)/R\), and its number of calls is at most \(C_2(a,R\tau)(L+1)\). Its contribution to squared error is at most \(4R^2p_{\rm init}\le t_L^{-2}\), because all estimates are clipped.

Starting from \(\widehat\theta_b\), run the phase-unwrapping recursion at times \(q t_b,\ldots,q^Lt_b\). Conditional on initialization success, the inductive starting accuracy is exactly the one required for the previously proved recursion, and \((q+1)b<\pi\). Give stage \(j\) failure probability \((1/4)q^{-3(L-j)}\). The first-failure argument, valid conditional on every prior history, yields a squared-error contribution at most \(C_3(a)/t_L^2\), and refinement time at most \(C_4(a)t_L\).

The total time is bounded by \(B(a,R\tau)t_L\). To see that the linear initialization overhead is absorbed, use
\[
L+1\le\sum_{j=0}^Lq^j\le\frac{q^{L+1}}{q-1},
\]
and \(t_L=q^Lt_b\). The total number of queries is \(O_{a,R\tau}(\log^2(2+RT))\), and every query has duration at least \(t_b\ge\pi/(4R)>\delta\). Hence worst-case actual total duration is at most \((1+\delta/t_b)T<2T\).

For sufficiently large \(T\), choose the largest \(L\) for which \(B t_L\le T\); the resulting RMSE is \(O_{a,R\tau}(1/T)\). Enlarge the finite constant to cover smaller \(T\) by the zero estimator, which proves the stated bound for all \(T>0\). The perfect-clock hybrid lower bound applies unchanged to the smaller admissible protocol class.

### Scope and novelty boundary

The separation grid is an initialization device, not an additional Heisenberg resource primitive. It gives a constructive connection to learning without short-duration access for the exact scalar duration-jitter oracle. The standard robust unwrapping and failure allocation are inherited methods. This result does not establish the general many-parameter Hamiltonian-learning upper bound, a uniform complexity as \(R\tau\to\infty\), or a theorem for simultaneous Hamiltonian controls inside the clock-corrupted oracle.

## Part III. Exact binary resource formulas

### 1. Precisely stated binary problem

Let R>0 and theta= sigma R with unknown sigma in {-1,+1}. A query commanded at t>=0 applies the channel of exp(-i theta s Z), with s>=0 and |s-t|<=delta. Timing errors are chosen causally, may be randomized and correlated with past outcomes, and can depend on theta. The actual duration s is not returned as readable classical output; no trusted external timer revealing s is available. The oracle is the ordinary channel oracle without controlled-unitary access. All algorithmic controls are between oracle invocations. Algorithms may use arbitrary ancillas, entanglement, measurements, randomized decisions and adaptive classically commanded durations.

There are at most N calls, where N is a nonnegative integer, and the total commanded duration is <=T on every branch. Write P*(R,delta;N,T) for the minimax probability of incorrectly estimating sigma. Randomized tie decisions are allowed. The lower bounds use a timing strategy that is independent of the unknown sign.

Assume for now 0< a=Rdelta < pi/4, and set

    c=cos(2a) in (0,1),  p=(1+c)/2,
    t*=pi/(4R),
    M=min{N,floor(T/delta)},
    M0=min{N,floor(T/t*)}.

Since delta< t*, M0<=M. For n>=0 define

    B_n(c)=P[Bin(n,p)< n/2] + (1/2)P[Bin(n,p)=n/2].       (1)

In particular B_0(c)=1/2. For n>=1,

    B_n(c)=sum_{k=0}^{floor((n-1)/2)} binom(n,k)p^k(1-p)^(n-k)
           + (1/2)1_{n even} binom(n,n/2)[p(1-p)]^(n/2).

The main finite-resource statement is

    B_M(c) <= P*(R,delta;N,T) <= B_M0(c).                (2)

These are bounds on the full two-resource plane, not an assertion that they always agree. In the query-limited region T>=N t*, they do agree:

    P*(R,delta;N,T)=B_N(c).                              (3)

The condition T>=Nt* is sufficient; it is not asserted to be necessary, especially because fair-tie testing gives B_(2l)=B_(2l-1). At delta=0 one can put c=1 and M=N in the lower bound, use the same M0 upper bound, and retain (3). For c=1, B_n(1)=0 for n>=1 and B_0(1)=1/2.

### 2. A common classical program for every commanded time

For a complex z with |z|<=1 define the qubit Schur channel

    D_z([[u,v],[w,x]]) = [[u,zv],[conj(z)w,x]].           (4)

Its normalized Choi matrix has nonzero block (1/2)[[1,z],[conj(z),1]], whose eigenvalues are (1+|z|)/2 and (1-|z|)/2. Hence (4) is completely positive and trace preserving, including on systems entangled with arbitrary ancillas.

For a lower bound choose this physical clock strategy independently on every invocation:

* if t< delta, choose s=0;
* if t>=delta, choose s=t-delta or s=t+delta with equal probability.

Both durations in the second rule are nonnegative and feasible. In the world theta=sigma R, a query with t>=delta is the channel D_z_sigma(t), where

    phi=2Rt,
    z_sigma(t)=c exp(-i sigma phi)
              =c cos(phi)-i sigma c sin(phi).          (5)

Now let B be a binary program bit with

    P_sigma(B=+1)=(1+sigma c)/2,
    E_sigma[B]=sigma c.

Conditional on this bit, apply the parameter-independent channel

    D_{z_B(t)},  z_B(t)=c cos(phi)-i B sin(phi).        (6)

This is a valid channel because

    |z_B(t)|^2=c^2 cos^2(phi)+sin^2(phi)<=1.

Its average over the program bit is exactly (5). The processor in (6) depends on the known R,delta and commanded t, but not on the unknown sign sigma. All sign dependence is in a single Bernoulli sample. For t< delta the simulator simply applies the identity and consumes no program sample.

This is an exact complete-positivity statement, not only a representation of one input state's measurement probabilities. It therefore applies to arbitrary ancillary and adaptively controlled quantum protocols.

### 3. Adaptive protocols are dominated by finitely many iid Bernoulli bits

Under the selected clock strategy, every invocation with t>=delta consumes at least delta of the commanded-duration budget. There are therefore at most M such calls on every branch. Supply the simulator with M independent program bits, each having the distribution above, and consume the next bit whenever an informative call occurs. Unused bits are discarded. All smaller-time queries are identities.

Under this particular least-favorable timing strategy, the entire output state and classical transcript of any original adaptive quantum algorithm can thus be produced by parameter-independent quantum/classical processing of these M iid bits. This remains true if the future command durations, stopping decisions, input states or controls depend on prior measurement outcomes. A fixed list of M program bits is sampled first; the subsequent processor is the same in the two worlds. This is not a claim that the full compound family of all unknown causal clocks is Blackwell equivalent to one iid experiment for every possible loss. The upper bounds for the stated losses are proved separately below.

No decision made from such a processed experiment can have smaller equal-prior Bayes testing error than an optimal decision made from the complete M-bit sample. The classical likelihood ratio is

    ((1+c)/(1-c))^(sum_i B_i).

The equal-prior testing error is minimized by a majority test with a fair tie decision, and equals B_M(c). The symmetric pair of Bernoulli laws has the same minimax testing error, but only the Bayes lower bound is needed: worst-case risk of any quantum algorithm is at least its equal-prior risk. This proves the lower bound in (2).

The use of floor(T/delta) is a valid convenient bound. At t=delta the adversary could choose s=0 instead and strengthen some small-budget endpoints, but that refinement is unnecessary for (2), (3), or the critical limits. In particular (2) is not a claim of exactness at every T.

### 4. An upper procedure valid for every causal timing strategy

Command M0 repetitions at t*. On every call prepare |+> and measure Pauli Y. Let Y_i in {-1,+1} be the result. At actual time s in [t*-delta,t*+delta],

    E_sigma[Y_i | past, s] = sin(2 sigma R s),
    E_sigma[sigma Y_i | past, s]
        =cos(2R(s-t*)) >= cos(2Rdelta)=c.              (7)

Therefore, conditional on every preceding history, the correct-sign indicator X_i=1_{Y_i=sigma} has probability at least p. This remains true after averaging over randomized, correlated, history-dependent clock choices.

The sum of such adapted Bernoulli variables stochastically dominates Bin(M0,p). One elementary proof uses successive independent uniforms U_i: a Bernoulli variable with conditional success probability p_i>=p can be represented as 1_{U_i<=p_i}, while 1_{U_i<=p} are iid Bernoulli(p) and are bounded above pathwise. This construction is made recursively and does not assume the original outcomes or clocks are independent.

Return the majority of the Y_i, with an independent fair coin at a tie. Conditional sign error as a function of the count of correct outcomes is 1 below M0/2, 1/2 at a tie, and 0 above. It is nonincreasing. The stochastic comparison thus gives worst-case error at most B_M0(c), proving the upper bound in (2).

At t*, (6) has z_B=-iB. The program channels send |+> to the two orthogonal Y eigenstates; the Y measurement reads the program bit exactly. This explains the equality of upper and lower experiments when N calls can all be made at t*. No entangled or adaptive protocol can improve their minimax sign risk.

### 5. Exact binary squared and absolute losses as well

Let Q*(R,delta;N,T) be minimax mean squared error for estimating theta in the same binary parameter problem. Outputs may be arbitrary real numbers and can be clipped to [-R,R]. For 0<=c<1 put h=atanh(c), and for a sample with S=sum_i B_i define the equal-prior posterior mean

    theta_hat=R tanh(h S).                            (8)

For n samples its normalized Bayes/minimax squared risk is

    H_n(c)=E_{B_i iid, E[B_i]=c}[(1-tanh(h sum_i B_i))^2].        (9)

Equivalently, averaging over the equal-prior mixture of the two experiments,

    H_n(c)=E_mixture[sech^2(h sum_i B_i)].             (10)

Both formulas follow from the posterior odds exp(2hS). The posterior-mean rule is symmetric, so its two parameter risks are equal and its Bayes risk is also minimax. Set H_0(c)=1. At c=1 set H_n(1)=0 for n>=1.

The same program argument proves a lower bound R^2 H_M(c). For the upper bound use (8) with the M0 Y measurements. In the +R world, squared loss divided by R^2 is (1-tanh(hS))^2, a nonincreasing function of the correct-sign count. The stochastic domination proved above bounds it by H_M0(c). The -R world is symmetric. Consequently

    R^2 H_M(c) <= Q*(R,delta;N,T) <= R^2 H_M0(c),      (11)

and in the region T>=Nt*,

    Q*(R,delta;N,T)=R^2 H_N(c).                       (12)

For expected absolute error, the posterior median is the majority sign estimate, with any central estimate at a tie. The same argument gives bounds 2R B_M(c) and 2R B_M0(c), and exact risk 2R B_N(c) when T>=Nt*.

These are exact statements for the *binary subproblem*. They give lower bounds for the full interval theta in [-R,R]; they do not identify the full-interval minimax squared error at a finite resource pair.

### 6. Sharp joint critical window

Let gamma=pi/4-Rdelta decrease to zero through positive values. Then

    c=sin(2gamma)=2gamma+O(gamma^3),
    delta=(pi/4-gamma)/R,
    t*=pi/(4R).

Along any parameter/resource sequence satisfying

    gamma^2 N -> v in [0,infinity],
    gamma^2 R T -> u in [0,infinity],

put

    w=min{v,4u/pi},

with the usual extended-real conventions. Integer floors disappear under multiplication by gamma^2, and

    gamma^2 M -> w,  gamma^2 M0 -> w.                (13)

Indeed T/delta=RT/(pi/4-gamma) and T/t*=4RT/pi. In particular, their ratio tends to one, while their relative difference is O(gamma).

For any integers n=n_gamma with gamma^2 n -> w,

    B_n(sin(2gamma)) -> Phi(-2 sqrt(w)),              (14)

where Phi is the standard normal distribution function, Phi(0)=1/2 and the value at w=infinity is zero.

For 0< w< infinity this is the ordinary triangular-array Bernoulli central limit theorem: the standardized majority threshold is

    - c sqrt(n)/sqrt(1-c^2) -> -2 sqrt(w),

and the tie probability tends to zero. If w=0, total variation between the two n-sample laws tends to zero (for example their relative entropy is O(nc^2)), so the Bayes error tends to 1/2 even if n is bounded. If w=infinity, the Chernoff upper bound below makes the error tend to zero. Thus the boundary cases do not silently rely on a central limit approximation outside its valid range.

By (2), (13), and (14), the exact binary quantum minimax sign risk obeys

    P*(R,delta;N,T) -> Phi(-2 sqrt(min{v,4u/pi})).      (15)

This is a simultaneous limit in query number, total interrogation time and distance to the timing threshold. It is not an iterated fixed-noise statement.

The squared-loss version also has an exact limit. Let Z_0 be a standard normal variable and define

    J(w)=E[(1-tanh(4w+2sqrt(w) Z_0))^2],
    J(0)=1, J(infinity)=0.

Under the +R Bernoulli law, h S has mean tending to 4w and variance tending to 4w. The central limit theorem and bounded continuity prove H_n(c)->J(w) for finite positive w. At w=0, hS tends to zero in L2; at w=infinity it tends to +infinity in probability, and boundedness gives the stated limits. Equation (11) therefore yields

    Q*(R,delta;N,T)/R^2 -> J(min{v,4u/pi}).            (16)

This normalized limit remains valid when R varies along the sequence. Absolute risk divided by 2R converges to the right side of (15).

### 7. A finite tail sandwich and the time-limited error exponent

For 0<=c<1 define

    I(c)=-0.5 log(1-c^2).

For every n>=0,

    [sqrt((1-c)/(1+c))/(2(n+1))] exp(-n I(c))
        <= B_n(c) <= exp(-n I(c)).                  (17)

The upper bound is the binomial Chernoff bound at threshold n/2. For the lower bound retain the central term k=floor(n/2) (with the factor 1/2 when tied). Its binomial coefficient is maximal and at least 2^n/(n+1). When n is even its probability is at least exp(-n I(c))/(n+1); when n is odd it is at least this quantity times sqrt((1-c)/(1+c)). Taking half of the latter bound works for both parities and also n=0.

At c=sin(2gamma),

    I(c)=-log(cos(2gamma))=2gamma^2+O(gamma^4).       (18)

Suppose gamma->0, the query cap is inactive (for example N>=floor(T/delta)), and

    RT gamma^2 ->infinity,
    log(2+RT)/(RT gamma^2) ->0.

Then both M and M0 are asymptotic to 4RT/pi. The logarithmic prefactors in (17) are negligible on the scale RTgamma^2. Combining (2), (17), and (18) gives the exact leading time-limited exponent

    -log P*(R,delta;N,T)/(RT gamma^2) -> 8/pi.        (19)

The stated moderate-deviation condition is retained; (19) is not asserted merely from RTgamma^2->infinity without control of the logarithmic remainder in this proof. No controlled-oracle counterpart is inferred from this ordinary-oracle program.

### 8. Scope and model boundaries

* The Bernoulli-program lower bound is an exact simulation for all input states and ancillas, and it respects adaptive, variable-duration, bounded-call algorithms.
* The upper bound tolerates arbitrary causal jitter correlation; it does not replace the clock model by iid endpoint errors. The iid endpoint strategy is only a least-favorable lower-bound choice.
* The pair of counts in (2)/(11) is generally different. Exact finite-resource equality is claimed in the sufficient region T>=Nt*, and asymptotic equality is proved in the critical window.
* The ordinary-oracle global phase convention is essential. This exact program should not be transferred to the controlled-unitary variant without a new proof.
* The stochastic comparison, Bernoulli majority formula, and standard CLT/Chernoff tools are classical. The specified-loss minimax identities and timing/resource consequences are the model-specific statements; the general simulation and statistical tools are established.

## Part IV. Full-interval critical minimax law

### 1. Model, normalization, and the statement

The unknown Hamiltonian is

\[
H_\theta=\theta Z,\qquad -R\leq\theta\leq R,\qquad R>0.
\]

A classically commanded duration \(t\geq0\) applies the ordinary channel of \(e^{-i\theta sZ}\), where the actual duration satisfies

\[
s\geq0,\qquad |s-t|\leq\delta.
\]

The clock may know the parameter, the commanded duration, the prepared state, and preceding history. It may randomize and correlate its choices across calls, but it chooses a duration before the fresh measurement outcome produced after that call. The actual duration is not returned as a readable classical output; a trusted external timer revealing it is not part of the oracle. Arbitrary ancillas, entanglement, measurements, randomization, and adaptive controls between calls are allowed. Controlled-unitary access is not included. There are at most \(N\) calls and the sum of commanded durations is at most \(T\) on every branch.

Let \(Q_{\mathrm{int}}(R,\delta;N,T)\) be the minimax mean squared error on the full interval \([-R,R]\), with the supremum over parameters and admissible causal clocks. Estimators may be clipped to \([-R,R]\) without increasing squared error.

Normalize exactly by

\[
x=\theta/R,\qquad \tau=Rt,\qquad \sigma=Rs,
\qquad a=R\delta,\qquad B=RT.
\]

The query is now the channel of \(e^{-ix\sigma Z}\), with \(x\in[-1,1]\), \(|\sigma-\tau|\leq a\), and total commanded budget \(B\). Rescaling commands and estimates is a bijection of admissible protocols, so

\[
q(a;N,B):=\frac{Q_{\mathrm{int}}(R,\delta;N,T)}{R^2}
\tag{1}
\]

depends only on \((a,N,B)\). In particular, this identity also holds when \(R\) varies along an asymptotic sequence.

Write

\[
a_*:=\frac\pi4,\qquad a=a_*-\gamma,
\qquad 0<\gamma< a_*.
\]

For a standard normal random variable \(Z_0\), define

\[
J(w)=\mathbb E\!\left[
  \left(1-\tanh(4w+2\sqrt w\,Z_0)\right)^2
\right],\qquad 0< w<\infty,
\tag{2}
\]

with \(J(0)=1\) and \(J(\infty)=0\).

**Theorem 1 (full-interval critical window).** Along any sequence \(\gamma\downarrow0\), \(R>0\), integer call caps \(N\geq0\), and budgets \(T\geq0\) such that

\[
\gamma^2N\longrightarrow v\in[0,\infty],
\qquad
\gamma^2RT\longrightarrow u\in[0,\infty],
\tag{3}
\]

one has

\[
\boxed{\quad
\frac{Q_{\mathrm{int}}(R,\delta;N,T)}{R^2}
\longrightarrow
J\!\left(\min\left\{v,\frac{4u}{\pi}\right\}\right).
\quad}
\tag{4}
\]

The normalized minimax RMSE consequently tends to the square root of the right-hand side. This is a simultaneous critical limit for the entire continuous parameter interval, including the zero and infinite effective-resource windows. It does not assert an exact finite-\((N,T)\) continuous-interval formula.

The lower bound comes from the endpoint pair. The new work is a uniform full-interval upper bound: a negligible preliminary experiment determines either a short interval containing the parameter or that the parameter lies close to one of the two endpoints.

### 2. A finite upper bound that implies the theorem

For \(0\leq c<1\), put \(h=\operatorname{atanh}(c)\), and let \(B_1,\ldots,B_n\) be iid signs with mean \(c\). Define

\[
H_n(c)=\mathbb E\!\left[
 \left(1-\tanh\left(h\sum_{i=1}^n B_i\right)\right)^2
\right],\qquad H_0(c)=1.
\tag{5}
\]

This is the minimax squared risk for the binary parameter \(x\in\{-1,+1\}\) observed through \(n\) signs with conditional mean \(xc\). Indeed, under the equal prior the posterior mean is \(\tanh(h\sum_iB_i)\), and its two parameter risks are equal by symmetry. This classical binary identity is also used in Part III.

Fix any

\[
0<\varepsilon<\tfrac14,\qquad 0< p<1.
\]

Define the following explicit initializer:

\[
d_\varepsilon=\sin(\pi\varepsilon/2),
\quad h_\varepsilon^{\mathrm{grid}}=d_\varepsilon/16,
\quad r_\varepsilon=d_\varepsilon/8,
\quad L_\varepsilon=\frac{\pi}{2\varepsilon},
\tag{6}
\]

\[
K_\varepsilon
=1+\left\lceil
\frac{L_\varepsilon-a_*}{h_\varepsilon^{\mathrm{grid}}}
\right\rceil,
\qquad
\tau_j=a_*+j h_\varepsilon^{\mathrm{grid}},
\quad 0\leq j< K_\varepsilon,
\tag{7}
\]

\[
m_{\varepsilon,p}
=\left\lceil
16r_\varepsilon^{-2}
\log\left(\frac{4K_\varepsilon}{p}\right)
\right\rceil.
\tag{8}
\]

Its deterministic number of calls and normalized commanded-time cost are

\[
Q_{\varepsilon,p}=K_\varepsilon m_{\varepsilon,p},
\qquad
A_{\varepsilon,p}
=m_{\varepsilon,p}\sum_{j=0}^{K_\varepsilon-1}\tau_j.
\tag{9}
\]

If \(N\geq Q_{\varepsilon,p}\) and \(B\geq A_{\varepsilon,p}\), let

\[
n=\min\left\{
N-Q_{\varepsilon,p},
\left\lfloor\frac{B-A_{\varepsilon,p}}{a_*}\right\rfloor
\right\},
\qquad
c_{\gamma,\varepsilon}
=\sin\bigl(2\gamma(1-\varepsilon)\bigr).
\tag{10}
\]

**Proposition 2 (finite full-interval upper bound).** For every admissible \(a=a_*-\gamma\), \(\varepsilon,p,N,B\) as above,

\[
q(a;N,B)
\leq
\min\left\{1,
H_n(c_{\gamma,\varepsilon})+4\varepsilon+4p
\right\}.
\tag{11}
\]

The first bound in the minimum is the estimator zero. The second comes from the finite initializer followed, only if necessary, by \(n\) Ramsey measurements at the normalized duration \(a_*\). The construction and proof occupy Sections 3–6.

### 3. Critical-clock caps and their finite separation

Identify the plane with the complex numbers. At a normalized commanded duration \(\tau\geq a_*\), prepare \(|+\rangle\). Its Bloch vector after actual duration \(\sigma\) is \(e^{i2x\sigma}\). Under the larger critical clock uncertainty \(a_*\), the convex set of possible conditional mean vectors is

\[
\mathcal K_x(\tau)
=\operatorname{conv}\left\{
e^{i2x\sigma}:\sigma\in[\tau-a_*,\tau+a_*]
\right\}.
\tag{12}
\]

All times in this interval are nonnegative. Since the arc has angular half-width \(\pi|x|/2\leq\pi/2\), its convex hull is the circular cap

\[
\mathcal K_x(\tau)
=\left\{
z\in\mathbb C:\ |z|\leq1,
\ \operatorname{Re}(e^{-i2x\tau}z)
\geq\cos(\pi|x|/2)
\right\}.
\tag{13}
\]

For the actual subcritical uncertainty \(a< a_*\), every conditional mean still belongs to this larger set. The sets in (12)–(13) therefore give conservative constraints uniform in \(\gamma\).

Consider the compact set of parameter pairs

\[
\mathcal D_\varepsilon=
\left\{(x,y)\in[-1,1]^2:
|x-y|\geq\varepsilon,
\ \min\{|x|,|y|\}\leq1-\varepsilon
\right\}.
\tag{14}
\]

These are the pairs that must be separated: they are not close, and at least one member lies outside the two endpoint neighborhoods.

For a pair in (14), put

\[
\tau_0(x,y)=\frac{\pi}{2|x-y|}
\in\left[a_*,\frac{\pi}{2\varepsilon}\right].
\tag{15}
\]

The two cap centers at this duration point in opposite directions, because \(2(x-y)\tau_0=\pm\pi\). Let \(\nu=e^{i2x\tau_0}\) be the unit direction of the first center. For all \(z\in\mathcal K_x(\tau_0)\) and \(w\in\mathcal K_y(\tau_0)\),

\[
\operatorname{Re}(\overline\nu(z-w))
\geq
\cos(\pi|x|/2)+\cos(\pi|y|/2)
\geq d_\varepsilon.
\tag{16}
\]

The last inequality holds because one absolute parameter is at most \(1-\varepsilon\), whereas both cosine terms are nonnegative.

The time grid in (7) has a point \(\tau_j\) with \(|\tau_j-\tau_0|\leq h_\varepsilon^{\mathrm{grid}}\). When time changes by \(\Delta\), the cap \(\mathcal K_x\) is rotated by \(2x\Delta\); its Hausdorff displacement is at most \(2|x||\Delta|\). Thus (16), using the same separating direction \(\nu\), gives

\[
\inf_{\substack{z\in\mathcal K_x(\tau_j)\\
w\in\mathcal K_y(\tau_j)}}
\operatorname{Re}(\overline\nu(z-w))
\geq d_\varepsilon-2(|x|+|y|)h_\varepsilon^{\mathrm{grid}}
\geq\frac{3d_\varepsilon}{4}.
\tag{17}
\]

In particular,

\[
\operatorname{dist}\bigl(\mathcal K_x(\tau_j),
\mathcal K_y(\tau_j)\bigr)
\geq\frac{3d_\varepsilon}{4}.
\tag{18}
\]

This is an explicit finite cover of all pairs in the compact set (14); no unspecified compactness constant is used. The excluded pair \((-1,+1)\) is essential: at the critical uncertainty both endpoint caps contain zero for every commanded duration, so no positive cap separation is possible for that pair.

### 4. Causal tomography and a compact feasible parameter set

At each duration \(\tau_j\), use \(m=m_{\varepsilon,p}\) fresh copies of \(|+\rangle\), each followed by the fixed four-outcome POVM

\[
\frac{I+X}{4},\quad \frac{I-X}{4},\quad
\frac{I+Y}{4},\quad \frac{I-Y}{4}.
\tag{19}
\]

Associate the outcomes with the vectors \((2,0),(-2,0),(0,2),(0,-2)\), respectively. Their conditional mean is the output Bloch vector, averaged over any current random clock choice. Let \(W_{j,k}\) be the vector on the \(k\)-th repetition at \(\tau_j\), and let

\[
\mu_{j,k}=\mathbb E[W_{j,k}\mid\mathcal F_{j,k-1}],
\qquad
\overline W_j=\frac1m\sum_{k=1}^mW_{j,k},
\qquad
\overline\mu_j=\frac1m\sum_{k=1}^m\mu_{j,k}.
\tag{20}
\]

The filtration includes previous calls and outcomes; the current clock choice precedes the fresh current outcome. For every fixed true parameter \(x\) and every causal strategy,

\[
\mu_{j,k}\in\mathcal K_x(\tau_j),
\qquad
\overline\mu_j\in\mathcal K_x(\tau_j)
\tag{21}
\]

pointwise. No independence of the clock choices or of the outcomes is assumed.

Each coordinate of \(W_{j,k}\) lies in \([-2,2]\). The conditional Hoeffding bound for the centered coordinate martingale, followed by a union bound over coordinates and signs, gives

\[
\Pr\!\left\{
\|\overline W_j-\overline\mu_j\|_2>r
\right\}
\leq4\exp(-mr^2/16).
\tag{22}
\]

For clarity, the scalar conditional range has width four, so a scalar deviation \(u\) of the mean has probability at most \(2e^{-mu^2/8}\). Applying this with \(u=r/\sqrt2\) yields (22). This argument is valid even when the conditional means themselves depend on preceding outcomes.

Equations (8), (21), (22), and a union bound over the \(K_\varepsilon\) time points show that, with probability at least \(1-p\),

\[
\operatorname{dist}\bigl(\overline W_j,
\mathcal K_x(\tau_j)\bigr)\leq r_\varepsilon
\quad\hbox{for every }j.
\tag{23}
\]

Define from the observed data the feasible set

\[
\mathcal S=
\left\{z\in[-1,1]:
\operatorname{dist}\bigl(\overline W_j,
\mathcal K_z(\tau_j)\bigr)\leq r_\varepsilon
\quad\hbox{for every }j
\right\}.
\tag{24}
\]

The map \(z\mapsto\mathcal K_z(\tau)\) is Hausdorff continuous. For example, comparing equal actual durations in (12) gives the bound

\[
d_H\bigl(\mathcal K_z(\tau),\mathcal K_{z'}(\tau)\bigr)
\leq2(\tau+a_*)|z-z'|.
\tag{25}
\]

Hence \(\mathcal S\) is compact, possibly empty. Uniformly over the parameter and causal clock,

\[
\Pr\{x\notin\mathcal S\}\leq p.
\tag{26}
\]

The event in (26) is determined by the initializer's observed data for any fixed parameter. Subsequent conditional-risk arguments can therefore condition on that history without conditioning on a future event.

For any data whatsoever, the set \(\mathcal S\) contains no pair from \(\mathcal D_\varepsilon\). Indeed, if it contained such a pair, (18) would provide a grid point at which its two caps have distance at least \(3d_\varepsilon/4\). But (24) would put the observed vector within \(r_\varepsilon=d_\varepsilon/8\) of each cap, forcing their distance to be at most \(2r_\varepsilon=d_\varepsilon/4\), a contradiction.

Only the oracle resources in (9) are counted. The rule (24) is a well-defined finite-data feasibility problem in one real parameter; no additional claim about optimal classical computation time is required.

### 5. The geometric dichotomy for the feasible set

**Lemma 3.** If \(\mathcal S\neq\varnothing\) contains no pair from (14), then either

\[
\operatorname{diam}\mathcal S<\varepsilon,
\tag{27}
\]

or

\[
\mathcal S\subset
[-1,-1+\varepsilon)\ \cup\ (1-\varepsilon,1].
\tag{28}
\]

**Proof.** Let \(\ell=\min\mathcal S\) and \(r=\max\mathcal S\). If \(r-\ell<\varepsilon\), (27) holds. Otherwise, the absence of a pair in (14) forces both \(|\ell|>1-\varepsilon\) and \(|r|>1-\varepsilon\). They cannot belong to the same endpoint neighborhood, because any two points in either half-open neighborhood are less than \(\varepsilon\) apart. Therefore

\[
\ell<-1+\varepsilon,
\qquad r>1-\varepsilon,
\qquad r-\ell>2-2\varepsilon.
\]

If another point \(z\in\mathcal S\) had \(|z|\leq1-\varepsilon\), then

\[
\max\{|z-\ell|,|r-z|\}
\geq(r-\ell)/2>1-\varepsilon>\varepsilon,
\]

because \(\varepsilon<1/4\). That point and one extreme would form a pair in (14), a contradiction. Thus (28) holds. \(\square\)

The proof uses the extrema. The weaker observation that one interior feasible point is within \(\varepsilon\) of every other point would only directly give a diameter bound of \(2\varepsilon\), which is not the stated dichotomy.

### 6. Endpoint-mode estimation under every causal clock

Use the following estimator after initialization:

1. If \(\mathcal S=\varnothing\), return zero.
2. If \(\operatorname{diam}\mathcal S<\varepsilon\), return the midpoint of its minimum and maximum.
3. Otherwise, perform \(n\) fresh Ramsey calls at \(\tau_*=a_*\), prepare \(|+\rangle\) on each, measure \(Y\), and return

\[
\widehat x=
\tanh\left(h_{\gamma,\varepsilon}\sum_{i=1}^nY_i\right),
\qquad
h_{\gamma,\varepsilon}
=\operatorname{atanh}(c_{\gamma,\varepsilon}).
\tag{29}
\]

All outputs belong to \([-1,1]\). The call and commanded-time budgets hold on every branch by (9)–(10). Early stopping in the small-diameter branch merely leaves some budget unused.

On the event \(x\in\mathcal S\), the small-diameter branch has squared error at most \(\varepsilon^2/4\). In the other branch, Lemma 3 gives \(|x|>1-\varepsilon\). Put \(\xi=\operatorname{sign}(x)\).

At commanded duration \(a_*\), the actual normalized duration lies in

\[
\sigma\in[\gamma,\pi/2-\gamma].
\tag{30}
\]

For \(|x|\in[1-\varepsilon,1]\), the absolute Bloch phase consequently satisfies

\[
2|x|\sigma
\in\left[
2\gamma(1-\varepsilon),
\pi-2\gamma(1-\varepsilon)
\right].
\tag{31}
\]

The interval is symmetric about \(\pi/2\), so for every feasible actual duration,

\[
\mathbb E[\xi Y_i\mid\text{preceding history},\sigma]
=\sin(2|x|\sigma)
\geq\sin\bigl(2\gamma(1-\varepsilon)\bigr)
=c_{\gamma,\varepsilon}.
\tag{32}
\]

This bound holds for all \(0<\gamma< a_*\); it needs no additional small-\(\gamma\) angle condition. Averaging over the clock's current randomization preserves it.

Conditional on any initializer history for which \(x\in\mathcal S\) and the endpoint branch is used, the adapted correct-sign indicators therefore have conditional success probabilities at least \((1+c_{\gamma,\varepsilon})/2\). Their sum stochastically dominates the corresponding iid binomial count. One may prove this by representing each adapted indicator recursively as \(\mathbf 1\{U_i\leq p_i\}\), with fresh iid uniforms and \(p_i\geq(1+c_{\gamma,\varepsilon})/2\), and comparing it pathwise to the indicators with the constant threshold.

The squared loss relative to the endpoint \(\xi\) is

\[
(\xi-\widehat x)^2
=\left(1-\tanh\left(
h_{\gamma,\varepsilon}\sum_{i=1}^n\xi Y_i
\right)\right)^2,
\tag{33}
\]

which is a nonincreasing function of the correct-sign count. Stochastic domination therefore gives, conditionally on the initializer history,

\[
\mathbb E[(\xi-\widehat x)^2]
\leq H_n(c_{\gamma,\varepsilon}).
\tag{34}
\]

The loss at the true, possibly nonendpoint parameter differs by at most

\[
\left|(x-\widehat x)^2-(\xi-\widehat x)^2\right|
=|x-\xi|\,|x+\xi-2\widehat x|
\leq4\varepsilon.
\tag{35}
\]

Thus, on every good initializer history, conditional squared risk is at most

\[
\max\{\varepsilon^2/4,
H_n(c_{\gamma,\varepsilon})+4\varepsilon\}
=H_n(c_{\gamma,\varepsilon})+4\varepsilon.
\tag{36}
\]

The equality uses \(\varepsilon<1/4\) and \(H_n\geq0\). On the remaining histories, squared error is at most four. Equation (26) then proves the second upper bound in (11), and the zero estimator proves the first. This completes Proposition 2.

### 7. Explicit initializer resources and a vanishing choice

For \(0<\varepsilon<1/4\), concavity of sine on \([0,\pi/2]\) gives

\[
\varepsilon\leq d_\varepsilon\leq(\pi/2)\varepsilon.
\tag{37}
\]

Writing \(C_K=8\pi+1\), equations (6)–(8) imply

\[
K_\varepsilon
\leq\frac{8\pi}{\varepsilon d_\varepsilon}+2
\leq C_K\varepsilon^{-2},
\tag{38}
\]

\[
m_{\varepsilon,p}
\leq1+1024\varepsilon^{-2}
\log\left(\frac{4C_K}{p\varepsilon^2}\right).
\tag{39}
\]

Every grid time is less than \(L_\varepsilon+h_\varepsilon^{\mathrm{grid}}\leq2/\varepsilon\). Consequently,

\[
Q_{\varepsilon,p}
\leq C_K\varepsilon^{-2}
\left[
1+1024\varepsilon^{-2}
\log\left(\frac{4C_K}{p\varepsilon^2}\right)
\right],
\tag{40}
\]

\[
A_{\varepsilon,p}\leq\frac2\varepsilon Q_{\varepsilon,p}.
\tag{41}
\]

In particular,

\[
Q_{\varepsilon,p}
=O\!\left(\varepsilon^{-4}
\log\frac1{p\varepsilon}\right),
\qquad
A_{\varepsilon,p}
=O\!\left(\varepsilon^{-5}
\log\frac1{p\varepsilon}\right).
\tag{42}
\]

The actual commanded-time cost in the original units is \(A_{\varepsilon,p}/R\). The constants in (40)–(41) are numerical, independent of \(R,\gamma,N,T\), the true parameter, and the clock strategy.

For all sufficiently small \(\gamma\), take explicitly

\[
\varepsilon_\gamma=\gamma^{1/4},\qquad
p_\gamma=\varepsilon_\gamma.
\tag{43}
\]

One can set \(\varepsilon_\gamma=\min\{1/8,\gamma^{1/4}\}\) away from the asymptotic range. Equations (40)–(43) give

\[
Q_{\varepsilon_\gamma,p_\gamma}
=O(\gamma^{-1}\log(1/\gamma)),
\qquad
A_{\varepsilon_\gamma,p_\gamma}
=O(\gamma^{-5/4}\log(1/\gamma)),
\tag{44}
\]

and hence

\[
\gamma^2Q_{\varepsilon_\gamma,p_\gamma}\to0,
\qquad
\gamma^2A_{\varepsilon_\gamma,p_\gamma}\to0,
\qquad
p_\gamma+\varepsilon_\gamma\to0.
\tag{45}
\]

Thus a nonconstructive diagonal choice of increasingly fine finite covers is unnecessary. The displayed choice already makes both initializer resources negligible at the \(\gamma^{-2}\) scale while its failure probability and residual geometric error vanish. The powers in (42)–(44) are sufficient bounds, not asserted to be optimal initialization rates.

### 8. The endpoint lower bound for arbitrary quantum protocols

For completeness, the needed part of the binary program argument is recalled here. Restrict to \(x=\xi\in\{-1,+1\}\), put

\[
c_\gamma=\cos(2a)=\sin(2\gamma),
\qquad
M=\min\{N,\lfloor B/a\rfloor\}.
\tag{46}
\]

Use the same clock strategy in the two parameter worlds: for \(\tau< a\), choose \(\sigma=0\); for \(\tau\geq a\), choose \(\sigma=\tau-a\) or \(\tau+a\) with independent equal probabilities. All durations are feasible and nonnegative. The latter query is a qubit Schur channel with upper-right coherence multiplier

\[
c_\gamma e^{-i2\xi\tau}.
\tag{47}
\]

It has the following common classical program. Draw a sign \(D\) with mean \(\xi c_\gamma\), and apply the parameter-independent Schur channel with coherence multiplier

\[
z_D=c_\gamma\cos(2\tau)-iD\sin(2\tau).
\tag{48}
\]

This is completely positive and trace preserving, since

\[
|z_D|^2=c_\gamma^2\cos^2(2\tau)+\sin^2(2\tau)\leq1.
\]

Averaging over \(D\) gives (47). The simulation is valid on inputs entangled with arbitrary ancillas. Every invocation that needs a program bit costs at least \(a\) commanded time. Pre-sampling \(M\) iid program bits and consuming them as needed simulates every adaptive protocol, including adaptive durations and stopping, under this particular clock strategy. Calls with \(\tau< a\) are identities and need no bit.

The Bayes squared risk of the complete \(M\)-bit sample under the equal endpoint prior is \(H_M(c_\gamma)\), and parameter-independent processing cannot reduce that Bayes risk. The full-interval minimax risk therefore satisfies

\[
q(a;N,B)\geq H_M(c_\gamma).
\tag{49}
\]

This is a least-favorable-program lower bound for the stated squared loss. It does not claim that the compound family of all causal clocks is equivalent to a Bernoulli experiment for every loss. The continuous-interval upper bound was established independently in Sections 3–6.

### 9. Statistical limit and completion of the proof

We use the following elementary triangular-array fact. If

\[
c_\gamma/(2\gamma)\to1,
\qquad
\gamma^2n_\gamma\to w\in[0,\infty],
\tag{50}
\]

then

\[
H_{n_\gamma}(c_\gamma)\to J(w).
\tag{51}
\]

To verify it, let \(h_\gamma=\operatorname{atanh}(c_\gamma)\) and \(S_\gamma\) be a sum of \(n_\gamma\) iid signs of mean \(c_\gamma\). When \(0< w<\infty\),

\[
\mathbb E[h_\gamma S_\gamma]
=n_\gamma h_\gamma c_\gamma\to4w,
\quad
\operatorname{Var}(h_\gamma S_\gamma)
=n_\gamma h_\gamma^2(1-c_\gamma^2)\to4w.
\tag{52}
\]

The Bernoulli triangular-array central limit theorem gives

\[
h_\gamma S_\gamma\ \Rightarrow\ 4w+2\sqrt w\,Z_0.
\]

Since \((1-\tanh z)^2\) is continuous and bounded by four, this proves (51). If \(w=0\), both the mean and variance in (52) tend to zero, so \(h_\gamma S_\gamma\to0\) in \(L^2\), including cases of bounded \(n_\gamma\). If \(w=\infty\), its mean tends to infinity and

\[
\frac{\operatorname{Var}(h_\gamma S_\gamma)}
{\mathbb E[h_\gamma S_\gamma]^2}
=\frac{1-c_\gamma^2}{n_\gamma c_\gamma^2}\to0.
\tag{53}
\]

Hence it tends to positive infinity in probability, and boundedness gives \(H_{n_\gamma}(c_\gamma)\to0\). These arguments establish both boundary conventions in (2).

Now set

\[
w=\min\{v,4u/\pi\}.
\]

For the lower bound count in (46),

\[
\gamma^2 M
=\gamma^2\min\{N,\lfloor B/(a_*-\gamma)\rfloor\}
\longrightarrow w.
\tag{54}
\]

Since \(\sin(2\gamma)/(2\gamma)\to1\), (49)–(51) imply

\[
\liminf q(a;N,B)\geq J(w).
\tag{55}
\]

If \(w=0\), the zero estimator gives \(q\leq1=J(0)\), so (55) already proves the theorem. No initializer must fit in this regime.

If \(0< w\leq\infty\), both \(N\) and \(B\) are eventually bounded below by a positive multiple of \(\gamma^{-2}\). Thus the initializer in (43) fits in both budgets by (45). For the remaining count in (10),

\[
\gamma^2 n
=\gamma^2\min\left\{
N-Q_{\varepsilon_\gamma,p_\gamma},
\left\lfloor
\frac{B-A_{\varepsilon_\gamma,p_\gamma}}{a_*}
\right\rfloor
\right\}
\longrightarrow w.
\tag{56}
\]

This identity holds with extended-real limits as well: subtracting quantities that are \(o(\gamma^{-2})\) does not alter a positive finite or infinite scaled budget, and integer floors contribute at most \(\gamma^2\).

Moreover,

\[
\frac{c_{\gamma,\varepsilon_\gamma}}{2\gamma}
=\frac{\sin(2\gamma(1-\varepsilon_\gamma))}{2\gamma}
\longrightarrow1.
\tag{57}
\]

Proposition 2, (45), and (50)–(57) imply

\[
\limsup q(a;N,B)
\leq J(w).
\tag{58}
\]

Together with (55), this proves (4) for every window, including \(w=\infty\), without a separate truncation or diagonal argument. \(\square\)

### 10. Scope and interpretation

The endpoint pair is asymptotically least favorable for squared error throughout the critical joint resource window. This conclusion follows from a continuous-parameter procedure, not solely from embedding a binary lower bound.

The initializer uses only finitely many specified durations and fixed POVMs for each \(\gamma\). It tolerates arbitrary causal clock correlations through conditional-mean concentration. No independent-noise assumption, readable actual duration, trusted external stopwatch, or controlled-unitary access enters the upper proof.

The construction establishes the exact limiting function (4) and an explicit, generally nonsharp finite upper bound (11). It does not identify the exact continuous-interval finite-resource minimax risk, optimize the initializer powers, provide a noncommuting matrix-Hamiltonian upper theorem, or automatically extend this critical-window formula to the controlled-unitary oracle or to other losses.

## Part V. The sharp finite-spectrum timing threshold

### 1. Oracle and risk

Let G be a known finite-dimensional Hermitian operator with at least two distinct eigenvalues. The unknown Hamiltonian is

\[
H_\theta=\theta G,\qquad \theta\in[-R,R],\qquad R>0.
\]

A command t>=0 applies the ordinary channel of exp(-i theta s G), where s>=0 and |s-t|<=delta. The actual duration is not returned as a readable classical output, and there is no trusted external timer revealing it. The clock may know the parameter, input state, command and past history, may randomize and correlate its choices, and chooses its current duration before the fresh outcome of a subsequent measurement. The algorithm may use arbitrary ancillas, entanglement, measurements, adaptive classical commands and controls between calls. Controlled-unitary access is not included.

The sum of commanded durations is at most T on every branch. Let \(\mathcal Q_G(R,\delta;T)\) be the infimum of worst-case mean squared error over finite-call protocols obeying that budget, and let \(\mathcal R_G=\sqrt{\mathcal Q_G}\). A finite call cap can additionally be imposed; the upper construction below states its call usage explicitly. Estimators can be clipped to [-R,R]. If R=0, the parameter is known and every stated risk is zero; subsequent normalization assumes R>0.

Normalize

\[
x=\theta/R,\quad \tau=Rt,\quad \sigma=Rs,
\quad a=R\delta,\quad B=RT.
\tag{1}
\]

Then x lies in [-1,1], the query is the channel of exp(-i x sigma G), actual duration satisfies |sigma-tau|<=a, and the commanded budget is B. This is an exact rescaling of protocols and risks.

Let

\[
\lambda_1<\cdots<\lambda_q
\]

be the distinct eigenvalues of G, and let

\[
D(G)=\{\lambda_j-\lambda_i:j>i\}
=\{\kappa_1,\ldots,\kappa_m\}
\tag{2}
\]

be the set of distinct positive gaps. Repeated gaps occur only once in this set. Write \(\kappa_{\min}=\min D(G)\) and \(W=\lambda_q-\lambda_1>0\).

The global scalar part of G has no effect on this ordinary channel oracle. If G is a scalar operator, every channel is the identity for every parameter, clock and budget, so the minimax RMSE for estimating theta is R. One may set D(G) empty and L(G)=0 in that degenerate case, but the subsequent constructive formulas assume q>=2. This loss is error in the scalar parameter theta; it is not a projective operator-norm loss on the physically indistinguishable scalar Hamiltonians.

### 2. A spectral quantity and the sharp theorem

Define the real sine space

\[
\mathcal V_G=
\left\{P(v)=\sum_{\kappa\in D(G)}b_\kappa\sin(\kappa v):
b_\kappa\in\mathbb R\right\}.
\tag{3}
\]

Let L(G) be the supremum of the lengths of open intervals on which some nonzero P in this space is strictly positive:

\[
L(G)=\sup\left\{|I|:
I\subset\mathbb R\text{ is an open interval and }
P(v)>0\text{ on }I\text{ for some }P\in\mathcal V_G
\right\}.
\tag{4}
\]

This is a finite spectral quantity. The definition allows the positive interval to occur anywhere on the real line. It is not restricted to an interval starting at zero.

**Theorem 1 (sharp spectral threshold and time order).** Put

\[
a_*(G)=\frac{L(G)}2.
\tag{5}
\]

Then:

1. If \(R\delta\geq a_*(G)\),
   \[
   \mathcal Q_G(R,\delta;T)=R^2,
   \qquad \mathcal R_G(R,\delta;T)=R
   \tag{6}
   \]
   at every budget and call cap. A causal clock using the same rule for the two parameters +R and -R makes their channels identical on every invocation.
2. If \(a=R\delta< a_*(G)\), there is a finite constant C(G,a) such that
   \[
   \frac14\min\left\{R,\frac1{WT}\right\}
   \leq \mathcal R_G(R,\delta;T)
   \leq \min\left\{R,\frac{C(G,a)}T\right\}.
   \tag{7}
   \]
   The convention at T=0 is the zero estimator. The upper protocol uses
   \[
   O_{G,a}\bigl(\log^2(2+RT)\bigr)
   \tag{8}
   \]
   calls and less than twice its commanded total duration in actual evolution time.

Thus uniform consistency is possible exactly below (5), and below threshold the full continuous-parameter task has Heisenberg time order. Formula (4) is a finite-dimensional harmonic characterization; Sections 8–9 evaluate it exactly on an infinite qutrit family and demonstrate a strict advantage over every two-eigenvalue restriction.

The following explicit bounds and invariances are useful:

\[
\frac{\pi}{\kappa_{\min}}
\leq L(G)
\leq \pi\sum_{\kappa\in D(G)}\frac1\kappa,
\tag{9}
\]

\[
L(cG+dI)=\frac{L(G)}{|c|}\qquad(c\neq0).
\tag{10}
\]

If every gap belongs to g Z for some g>0, then also

\[
L(G)\leq\frac\pi g.
\tag{11}
\]

In particular, incommensurability does not remove the finite absolute-jitter obstruction: the upper bound in (9) needs no common spectral period.

### 3. Finiteness and elementary spectral bounds

The polynomial sin(kappa_min v) is positive on (0,pi/kappa_min), proving the lower bound in (9).

For the upper bound, let independent signs epsilon_kappa be uniform on {-1,+1} and set

\[
X=\sum_{\kappa\in D(G)}
\epsilon_\kappa\frac{\pi}{2\kappa},
\qquad
H=\frac\pi2\sum_{\kappa\in D(G)}\frac1\kappa.
\tag{12}
\]

Then X lies in [-H,H], and for every d in D(G),

\[
\mathbb E e^{idX}
=\prod_{\kappa\in D(G)}
\cos\left(\frac{d\pi}{2\kappa}\right)=0,
\tag{13}
\]

because the factor kappa=d vanishes. Consequently E P(b+X)=0 for every real b and every P in the sine space. If P were strictly positive on an interval longer than 2H, translating the support of X into that interval would make this expectation strictly positive. Hence L(G)<=2H, proving (9).

Equation (10) follows by changing the argument v and by observing that spectral shifts do not change any gap. If the gaps are integer multiples of g, all sine polynomials vanish at every point of (pi/g) Z. No open positive interval can have length greater than pi/g, proving (11).

The convolution argument is also an explicit, generally nonoptimal, finite-support dephasing-clock obstruction. Sharpness of Theorem 1 uses only zero sine moments and may occur strictly earlier than complete dephasing or common-period rounding.

### 4. Above threshold: a measurable shared clock that masks the endpoint pair

Work in the normalized model with a>=L(G)/2. For a command tau>=a, define the sine moment curve

\[
S(v)=(\sin(\kappa v))_{\kappa\in D(G)}\in\mathbb R^m.
\]

We claim

\[
0\in\operatorname{conv}
\{S(\tau+e):e\in[-a,a]\}.
\tag{14}
\]

Otherwise strict separation of a compact convex set from zero gives real coefficients b_kappa such that

\[
\sum_\kappa b_\kappa\sin(\kappa v)>0
\qquad\text{for every }v\in[\tau-a,\tau+a].
\]

Strict positivity on this compact interval persists on a slightly longer open interval. Its length is then greater than 2a>=L(G), contradicting (4). This also handles equality a=L(G)/2: no assertion that the supremum in (4) is attained is needed.

By finite-dimensional convexity, (14) can be realized with at most m+1 atoms. Thus there are weights p_i>=0 summing to one and offsets e_i in [-a,a] such that

\[
\sum_{i=1}^{m+1}p_i\sin(\kappa(\tau+e_i))=0
\quad\text{for every }\kappa\in D(G).
\tag{15}
\]

These choices can be made Borel measurable in tau; the point matters for protocols with continuously distributed commands. Here is a direct justification. The possible weight-offset tuples form the compact metric space

\[
X=\Delta_{m+1}\times[-a,a]^{m+1}.
\]

The set of pairs (tau,tuple) satisfying (15) is closed, with nonempty compact sections. Cover X at each scale 2^{-l} by finitely many closed balls of that radius. Recursively choose the first ball at the next scale whose intersection with the previously chosen balls and the feasible section is nonempty. For any fixed finite history of chosen balls, the set of tau values for which such an intersection is nonempty is closed: its graph is closed and its target lies in a fixed compact set. Thus the selected ball indices are Borel functions of tau. The nested nonempty compact intersections have diameter tending to zero and determine a single feasible tuple. It is a pointwise limit of Borel center-valued functions and hence is Borel. This supplies the required measurable selection without a hidden restriction to a discrete command set.

The clock uses the following rule, identically in the x=+1 and x=-1 worlds:

- If tau< a, return actual duration sigma=0.
- If tau>=a, sample i with the weights in (15) and return sigma=tau+e_i.

The durations are nonnegative and satisfy the jitter constraint. In an eigenbasis of G, the averaged channel multiplies a coherence with gap kappa by

\[
\mathbb E e^{-ix\kappa\sigma}.
\]

For x=+1 and x=-1 these multipliers are complex conjugates. They are real by (15), so the two channels are exactly the same. This is equality of complete quantum channels, including on arbitrary ancillas, not just equality of selected measurement statistics.

Induction over the calls now gives identical complete transcripts and output states for every adaptive quantum protocol. The clock is causal and independent of the unknown endpoint sign. If Z is any normalized estimator under the common output distribution, the average endpoint squared loss is

\[
\tfrac12\mathbb E[(Z-1)^2+(Z+1)^2]
=1+\mathbb E Z^2\geq1.
\]

The estimator zero attains one. This proves (6). The same argument gives exact minimax expected absolute error R. Zero-duration queries and any finite increase in the number of queries cannot break equality of the channels.

### 5. Below threshold: one fixed measurement obtains shared moment data

Assume a< L(G)/2. Choose a sine polynomial

\[
P(v)=\sum_{\kappa\in D(G)}b_\kappa\sin(\kappa v),
\qquad \sum_\kappa b_\kappa^2=1,
\tag{16}
\]

and constants b>w>a such that

\[
P(v)\geq\eta>0
\quad\text{on }[b-w,b+w].
\tag{17}
\]

They exist by choosing a compact subinterval of an open positive interval longer than 2a. Since an odd polynomial vanishes at zero, that interval lies on one side of zero; reflection, if necessary, puts it on the positive side. All constants in the following construction depend only on this fixed witness and G,a.

Choose one eigenvector for each distinct eigenvalue and prepare

\[
|\psi\rangle=q^{-1/2}\sum_{i=1}^q|i\rangle
\tag{18}
\]

on every call. A single output state contains all spectral coherences from the same actual duration.

For each unordered pair of eigenvectors, orient its labels so lambda_i-lambda_j>0 and form the four rank-one projectors onto

\[
\frac{|i\rangle\pm|j\rangle}{\sqrt2},
\qquad
\frac{|i\rangle\pm i|j\rangle}{\sqrt2}.
\tag{19}
\]

Multiply every projector by 1/[2(q-1)]. Their sum over all pairs and signs is the identity on the prepared q-dimensional subspace, so these operators form one fixed POVM. Any complementary eigenspace can be given a separate outcome; it has probability zero on these prepared states.

For each distinct gap kappa, fix one representative eigenvector pair. Assign that pair's two real-coherence outcomes the values +A,-A in its cosine coordinate, and its two imaginary-coherence outcomes +A,-A in its sine coordinate, where

\[
A=q(q-1).
\]

All other coordinates are zero, and outcomes from nonrepresentative pairs may be assigned the zero vector. The sign convention in (19) is chosen according to the indicated ordering of eigenvalues. The conditional mean score vector at phase v=x sigma is exactly

\[
F(v)=(\cos(\kappa v),\sin(\kappa v))_{\kappa\in D(G)}
\in\mathbb R^{2m}.
\tag{20}
\]

Indeed, a real pair of outcome probabilities has difference cos(kappa v)/[q(q-1)], and an imaginary pair has difference sin(kappa v)/[q(q-1)]. Each score coordinate lies in [-A,A]. The POVM is fixed and applied after the query; separate moments are not obtained using different clock-visible measurement settings or different input states.

At a commanded tau>=a define

\[
\mathcal C_x(\tau)=
\operatorname{conv}\{F(x(\tau+e)):e\in[-a,a]\}.
\tag{21}
\]

For every causal clock, the conditional mean of each score vector is in this set. An average of conditional means at the same command is also in the set. If n repetitions give empirical mean Z and average conditional mean mu, conditional Hoeffding inequalities and a union bound over the 2m coordinates give

\[
\Pr\{\|Z-\mu\|_2>\rho\}
\leq4m\exp\left(-\frac{n\rho^2}{4mA^2}\right).
\tag{22}
\]

The scalar conditional range has width 2A; taking a coordinate deviation rho/sqrt(2m) yields (22). No independent-clock assumption is used.

For any real c, the functional

\[
\ell_c(F(v))=P(v-c)
\tag{23}
\]

has Euclidean coefficient norm one, since each sine coefficient in (16) is merely rotated into its corresponding sine and cosine coordinates. This uniform norm is what allows a common finite-precision moment estimate to test all candidate parameter pairs.

### 6. A localizer with constants independent of the current interval scale

Suppose the current candidate interval I is contained in [-1,1] and has length at most 2r, where 0< r<=1. Put

\[
h=\frac{w-a}{2}>0,
\qquad K_0=1+\left\lceil\frac{3b}{h}\right\rceil,
\qquad
\tau_k=\frac{b+kh}{r},\quad 0\leq k< K_0.
\tag{24}
\]

These times cover [b/r,4b/r] with mesh h/r; the last time is less than (4b+h)/r. Every time is greater than a.

Consider two candidates x>y in I with

\[
r/2\leq x-y\leq2r.
\]

Their ideal command tau_0=2b/(x-y) lies in [b/r,4b/r]. Some grid time tau satisfies |tau-tau_0|<=h/r, and therefore

\[
\left|\frac{(x-y)\tau}{2}-b\right|\leq h.
\tag{25}
\]

Let c=(x+y)tau/2. For any feasible timing error in the x world,

\[
x(\tau+e)-c
\in[b-h-a,b+h+a]\subset[b-w,b+w].
\]

The corresponding interval in the y world is contained in the negative of [b-w,b+w]. Oddness of P and (17) imply that ell_c is at least eta on all of C_x(tau) and at most -eta on all of C_y(tau). By (23),

\[
\operatorname{dist}(\mathcal C_x(\tau),\mathcal C_y(\tau))
\geq2\eta.
\tag{26}
\]

Set rho=eta/4. At every grid point estimate the moment vector with

\[
n(p)=\left\lceil C_0\log\frac{4mK_0}{p}\right\rceil,
\qquad C_0=\frac{4mA^2}{\rho^2}.
\tag{27}
\]

Define the feasible subset

\[
S_I=\{x\in I:
\operatorname{dist}(Z_k,\mathcal C_x(\tau_k))\leq\rho
\text{ for all }k\}.
\tag{28}
\]

The sets in (21) vary continuously in Hausdorff distance with x, so S_I is compact. For any data, it has diameter less than r/2: a pair with larger separation would violate (26), since their two moment sets would both lie within rho of the same estimate and hence be at distance at most 2rho<2eta.

If the true x belongs to I, equations (22) and (27) give

\[
\Pr\{x\notin S_I\mid\text{preceding history}\}\leq p.
\tag{29}
\]

For the update, if S_I is nonempty, take its extreme-point midpoint z and replace I by

\[
I\cap[z-r/2,z+r/2].
\tag{30}
\]

This is a nonempty interval of length at most r and contains S_I. If S_I is empty, take the central half of I. The intervals remain nested for every outcome, including failures. On success the true parameter is retained, and the guaranteed interval radius decreases from r to r/2.

The localizer uses K_0 n(p) calls and commanded normalized time at most

\[
\frac{K_0(4b+h)}r\,n(p).
\tag{31}
\]

Thus the number of time points and required estimation precision are independent of r; only interrogation duration grows as 1/r.

### 7. Global RMSE and budget proof

Start with I_0=[-1,1] and nominal radii r_j=2^{-j}. For a chosen depth L>=1, apply the localizer at stages j=0,...,L-1 with failure probabilities

\[
p_j=\frac14\,2^{-3(L-j)}.
\tag{32}
\]

Return the midpoint of I_L. If every stage succeeds, the normalized error is at most r_L. If the first failure is at stage j, the true parameter still belonged to I_j; all subsequent estimates stay in that interval by nesting. Hence the eventual error is at most 2r_j. Uniformly over the parameter and causal clock,

\[
\mathbb E(\widehat x-x)^2
\leq r_L^2+4\sum_{j=0}^{L-1}r_j^2p_j
\leq2r_L^2.
\tag{33}
\]

The last inequality follows by writing k=L-j and summing sum_{k>=1}2^{-k}=1. This first-failure calculation converts conditional confidence bounds into an RMSE bound without assigning the same failure probability to every scale.

Define

\[
C_A=1+C_0\log(16mK_0),
\qquad C_B=3C_0\log2.
\]

The repetition count at stage j is at most C_A+C_B(L-j). From (31),

\[
B_L
\leq K_0(4b+h)\sum_{j=0}^{L-1}
2^j[C_A+C_B(L-j)]
\leq C_*2^L,
\tag{34}
\]

where

\[
C_*=K_0(4b+h)(C_A+2C_B).
\tag{35}
\]

Here sum_{k>=1}2^{-k}=1 and sum_{k>=1}k2^{-k}=2 were used. The total number of queries is at most

\[
K_0\left(C_A L+\frac{C_B L(L+1)}2\right).
\tag{36}
\]

For B>=2C_*, take the largest integer L>=1 with C_*2^L<=B. Then r_L<2C_*/B and (33) gives normalized RMSE at most 2 sqrt(2) C_*/B. For smaller B use the estimator zero. This proves the upper part of (7), with C(G,a)=2 sqrt(2) C_*, and proves (8). Whenever a finite call cap is at least (36), the same upper bound holds under that cap.

Each command is at least b in normalized units. Since b>a, every actual duration satisfies

\[
\sigma\leq\tau+a\leq(1+a/b)\tau<2\tau.
\tag{37}
\]

Thus the total actual evolution time is also at most twice the commanded budget. The construction does not obtain information through infinitely many zero-duration calls.

For the lower bound, the clock is allowed to be perfect: s=t. Shift G by the midpoint of its extreme eigenvalues; its operator norm is then W/2 without changing any ordinary channel. For a single call, the trace-distance contraction bound for the two parameter channels is at most

\[
\frac{W}{2}|\theta-\theta'|t.
\tag{38}
\]

This follows from the unitary operator-norm difference bound and remains valid with ancillas. The adaptive hybrid argument adds these contributions along a reference world's classical histories. At a common history, insert that world's state under the other parameter's current channel; contractivity handles the propagated difference and charges the new term to the probability of that history times its commanded duration. Summing therefore charges expected total commanded time, which is at most T by the branchwise budget. It does not sum the separately worst branch duration at each depth. The final output trace distance is at most W |theta-theta'|T/2.

Choose the two parameters +/-zeta, where

\[
\zeta=\min\left\{R,\frac1{2WT}\right\}.
\]

Their output trace distance is at most 1/2, so their equal-prior testing error is at least 1/4. A sign error of a real parameter estimate costs at least zeta^2 in squared loss. Thus RMSE is at least zeta/2, which is at least the lower bound in (7). This completes Theorem 1.

### 8. An exact infinite qutrit family

In Sections 2–7, m denotes the number of distinct positive spectral gaps. In this section only, m is the integer family index below; every member of this family has exactly three distinct positive gaps. These two roles must not be identified when substituting this family into the earlier resource constants.

Consider

\[
G_m=\operatorname{diag}(0,m,2m+1),
\qquad m=1,2,\ldots,
\qquad K=2m+1.
\tag{39}
\]

Its distinct positive gaps are m,m+1,K.

**Theorem 2 (exact spectral evaluation).**

\[
\boxed{L(G_m)=\frac{3\pi}{2m+1},
\qquad
a_*(G_m)=\frac{3\pi}{2(2m+1)}.}
\tag{40}
\]

#### 8.1 A positive-polynomial certificate for the lower bound

Set

\[
r=\sin\frac{\pi}{2K},
\qquad
P_0(v)=\sin(mv)-\sin((m+1)v)+r\sin(Kv).
\tag{41}
\]

The elementary identity

\[
P_0(v)
=2\cos(Kv/2)\,[r\sin(Kv/2)-\sin(v/2)]
\tag{42}
\]

shows that P_0 is positive on (0,3pi/K), except for the single interior zero v=pi/K.

For details, on 0< v< pi/K put z=Kv/2 in (0,pi/2). The ratio sin(z/K)/sin z is strictly increasing from 1/K to r. Its logarithmic derivative has the sign of

\[
(z/K)\cot(z/K)-z\cot z>0,
\]

because u cot u is strictly decreasing on (0,pi). The bracket and cosine in (42) are therefore both positive. For pi/K< v<3pi/K, one has sin(v/2)>r, since 3pi/K<=pi, while r sin(Kv/2)<=r. The bracket is strictly negative and cos(Kv/2)<0, giving positivity again. At v=pi/K both factors vanish.

Now define

\[
Q(v)=\sin(mv)+\sin((m+1)v)
=2\sin(Kv/2)\cos(v/2).
\tag{43}
\]

It is strictly positive at the interior zero pi/K. On any compact subinterval J of (0,3pi/K), a sufficiently small positive perturbation P_0+epsilon Q is strictly positive throughout J. To see this without an unstated perturbation assumption, choose a neighborhood of the zero on which Q is positive; P_0 is nonnegative there. Outside that neighborhood, P_0 has a positive minimum on J, so a sufficiently small perturbation preserves positivity. If J omits the zero, positivity is already strict.

Taking compact intervals with lengths tending to 3pi/K proves

\[
L(G_m)\geq3\pi/K.
\tag{44}
\]

#### 8.2 A matching finite-moment obstruction

All three frequencies are integers, so every sine polynomial in this space vanishes at every integer multiple of pi. A strictly positive interval cannot cross those points. Translating by an integer multiple of pi only changes signs of coefficients; it is enough to consider intervals inside (0,pi).

At the nodes

\[
v_k=\frac{k\pi}{K},\qquad k=0,1,\ldots,K,
\tag{45}
\]

the third sine coordinate vanishes. For k=2j+1 odd, the other coordinates are

\[
\bigl(\sin(mv_k),\sin((m+1)v_k)\bigr)
=(-1)^j\cos\frac{k\pi}{2K}\,(1,1).
\tag{46}
\]

For k=2j even, they are

\[
\bigl(\sin(mv_k),\sin((m+1)v_k)\bigr)
=(-1)^{j+1}\sin\frac{k\pi}{2K}\,(1,-1).
\tag{47}
\]

Consequently the moment vectors at any interior nodes k and k+2 are nonzero, collinear, and opposite. A positive convex combination of them is zero. The endpoint nodes themselves have zero sine moment vector.

Every open interval in (0,pi) longer than 3pi/K contains three consecutive nodes strictly in its interior. The first and third therefore support a zero sine-moment probability distribution. No polynomial in the sine space can be strictly positive on that interval: its average against this distribution would be both positive and zero. For K=3, the statement also follows directly from the common zeros at multiples of pi. Hence

\[
L(G_m)\leq3\pi/K.
\tag{48}
\]

Equations (44) and (48) prove Theorem 2. The exact equality threshold is handled by the compact-interval argument in Section 4, so open-interval endpoint conventions do not leave a gap at criticality.

#### 8.3 Strict multilevel improvement

For a precise comparison, call a protocol **publicly selected eigenpair restricted** if, before every invocation, it classically declares a pair of eigenspaces of G and the joint probe-ancilla state is supported in their direct sum tensored with the ancilla. The declared pair and command may change adaptively with previous history. The clock knows this declared spectral support before choosing the current duration. This is consistent with the stated clock model, which allows knowledge of the prepared input. Coherent selection of different pairs that gives the probe support on three or more eigenspaces is not in this restricted class. The restriction concerns spectral support, not the rank of the input density matrix.

**Proposition 2a (the comparison class has an exact threshold).** For every G, the sharp consistency threshold within publicly selected eigenpair-restricted protocols is

\[
a_{\mathrm{pair}}(G)=\frac{\pi}{2\kappa_{\min}}.
\tag{49a}
\]

Below this value, a fixed pair with gap kappa_min achieves the time order in (7). At and above it, every such adaptive pair protocol has exact minimax RMSE R at every budget.

To prove the upper assertion, restrict to the minimum-gap pair and apply Theorem 1 to its single-frequency sine space, whose positive-interval length is pi/kappa_min. For the converse, at each invocation with declared gap kappa the clock rounds the commanded t to the nearest nonnegative multiple of pi/(R kappa). Its error is at most pi/(2R kappa)<=delta. At the selected actual duration, the +R and -R unitaries on the declared two-eigenspace sum differ only by one common scalar phase: the relative phase between the two levels is exp(-i 2R kappa s)=1. Their channels on every supported probe-ancilla state are therefore identical. The clock rule is independent of the unknown sign. Induction through the classical adaptive choice of the next pair gives identical full transcripts in the two endpoint worlds, establishing the lower assertion. There is no step in this proof that assumes a fixed pair throughout the protocol.

For G_m, (49a) is pi/(2m). The ratio of the exact full-qutrit threshold in (40) to this eigenpair threshold is

\[
\frac{3m}{2m+1}.
\tag{49}
\]

It is equal for m=1, strictly greater for every m>=2, and tends to 3/2. This comparison is valid even against adaptive changes of a publicly declared eigenpair, not just against one fixed pair. The improvement is obtained by one multilevel input and one fixed POVM per query, which retain the fact that all coherences have the same actual duration. Combining separately queried moments under unrelated time distributions is not the proof. No claim about private or coherently selected support is needed for the comparison.

For the first nontrivial member,

\[
G_2=\operatorname{diag}(0,2,5),\qquad
a_*(G_2)=\frac{3\pi}{10}\approx0.94247780,
\tag{50}
\]

whereas the publicly selected adaptive eigenpair class has threshold pi/4. The multilevel recovery protocol and the adversarial impossibility construction thus give the same exact threshold in this example.

An alternative explicit certificate in this example sets r=cos(2pi/5), c=cos(pi/5) and uses

\[
\sin(2v)-\sin(3v)+r\sin(5v)
=16r\sin v\,(\cos v+r)(\cos v-c)^2(\cos v+1+r).
\tag{51}
\]

The upper obstruction uses the pairs {pi/5,3pi/5} or {2pi/5,4pi/5}. For the first pair, weights (3-sqrt(5))/2 and (sqrt(5)-1)/2 annihilate all three sine moments. This is random-clock masking before pointwise common-period aliases become unavoidable.

### 9. Fixed operator norm, a discontinuous threshold, and its necessary time cost

Shift and scale the family to

\[
\widetilde G_m=\frac2K G_m-I
=\operatorname{diag}(-1,-1/K,1),
\qquad K=2m+1.
\tag{52}
\]

Every member has operator norm one. Equations (10) and (40) give

\[
a_*(\widetilde G_m)=3\pi/4.
\tag{53}
\]

Its best two-level threshold is pi/[2(1-1/K)], tending to pi/2. Meanwhile the limiting generator diag(-1,0,1) has gaps {1,2}, with L=pi by sin v and the common zeros at multiples of pi. Its exact threshold is pi/2. Thus a_*(G) is not continuous under this convergent sequence of known generators. The constants in (7) were not claimed to be uniform in G.

The discontinuity does not give a cost-free operational improvement. The following direct resource bound quantifies its singularity.

**Proposition 3 (necessary time near the limiting spectrum).** Let

\[
G_\epsilon=\operatorname{diag}(-1,-\epsilon,1),
\qquad0<\epsilon<1,
\qquad R\delta\geq\pi/2.
\]

Then, for every budget and every finite call cap,

\[
\boxed{\quad
\mathcal Q_{G_\epsilon}(R,\delta;T)
\geq R^2(1-4\epsilon RT)_+.
\quad}
\tag{54}
\]

In particular, if T<=1/(8 epsilon R), RMSE is at least R/sqrt(2). If epsilon RT tends to zero, normalized minimax MSE tends to one, since the zero estimator also gives the upper bound one.

**Proof.** Use the same deterministic clock in both endpoint worlds: round t to its nearest nonnegative multiple s of h=pi/R, with any fixed tie rule. Its error is at most h/2<=delta. At these actual times, the two outer-level entries of exp(-i(+/-R)sG_epsilon) are exactly equal in the two worlds; only the middle entries differ, by at most

\[
2|\sin(\epsilon Rs)|\leq2\epsilon Rs.
\tag{55}
\]

The single-call channel trace-distance difference, including ancillas, is bounded by the same unitary operator-norm difference. When s is nonzero, t>=h/2 and s<=t+h/2<=2t. When s=0 the channels coincide. The adaptive hybrid argument with the branchwise budget therefore bounds the final output trace distance by

\[
4\epsilon RT.
\tag{56}
\]

For any final measurement, let P_+,P_- be its classical output distributions. Under an equal endpoint prior, let z be the posterior mean of the endpoint sign. The optimal normalized squared Bayes risk is E(1-z^2), which is at least E(1-|z|). Moreover E|z| equals the total variation distance between P_+ and P_-. Thus Bayes MSE is at least R^2(1-TV), and (56), together with nonnegativity, proves (54). Worst-case risk is at least Bayes risk. \(\square\)

For epsilon=1/(2m+1), the range pi/2<=R delta<3pi/4 is therefore consistent for each fixed member by Theorem 1, but exploiting this fact requires a time scale at least of order 1/(epsilon R). A uniform-in-spectrum version of the constant C(G,a) would contradict (54).

### 10. Scope and limits

The general threshold uses finite-dimensional convex separation, finite sine moments, a measurable finite-support clock, and a fixed measurement of the relevant spectral coherence moments. These are mathematical tools whose prior use must be deducted in any novelty assessment. The explicit qutrit family supplies a matching closed-form spectral evaluation and a strict multilevel enhancement; it is not just an unevaluated intersection criterion.

The upper theorem concerns the full scalar interval for a known finite Hermitian generator, and the converse covers arbitrary quantum controls and ancillas in the ordinary channel oracle. The model still assumes a single unknown scalar multiplying a known generator. It is not a theorem for an arbitrary unknown noncommuting Hamiltonian matrix.

No exact finite-resource MSE formula or general-spectrum critical-window function is claimed. The logarithm-squared call bound is sufficient, not proved optimal. Constants can deteriorate as jitter approaches the threshold or as distinct spectral gaps coalesce. Controlled-unitary access, readable actual durations, and quantum superpositions of commanded durations require separate models and are outside the result.

The qubit-specific risk formulas and critical-window result are established in Parts III and IV; they are not asserted for every finite spectrum.

## Appendix A. Corrupted fixed-clock projective observations

### Abstract
Consider recovery of a finite-dimensional self-adjoint generator, modulo scalar shifts, from m full projective propagators at prescribed times in [1,2], with r known erasures, s arbitrary corruptions and deterministic error at most epsilon at every other clock. Write k=m-r-2s. For k>=2 there exists one radius-independent algebraic clock design with minimax error of order min(R, R^(1+1/(k-1)) epsilon), uniformly in matrix dimension >=2 and all noise levels, for sufficiently large spectral radius bound R. No fixed design improves the exponent uniformly in R: either it has exact aliases, or the matching lower bound holds on an unbounded sequence of radii. If the clock design may depend on R, the optimal order improves to min(R,R epsilon), using clustered but individually long times. For k<=1 exact recovery is impossible for all sufficiently large R. The lower bound uses rotated two-dimensional eigenspaces, which permit arbitrarily small observation discrepancies even at near-alias frequencies. The upper bound synthesizes a short evolution from integer words of projective conjugation channels.

### 1. Model and precise results
Let m>=1 and s,r>=0 be fixed integers with r<=m, s<=m. For n>=2, the unknown H is a complex n by n Hermitian matrix with operator norm <=R. The loss is d(H,G)=inf over real a of ||H-G-aI||, equivalently half the spectral diameter of H-G. The observed tuple consists of projective unitary classes [Y_j], or a known erasure symbol at at most r positions. At at most s of the remaining positions, [Y_j] is unrestricted. At all other positions rho(Y_j, exp(-it_j H))<=epsilon, where rho(U,V)=min over |z|=1 of ||U-zV||. All clocks t_j are in [1,2]; the radius bound is known. No stochastic measurement model, query complexity claim, locality assumption or access to coherent inverse evolution is made. Full matrix observations are assumed; multiplying their classical conjugation operators is postprocessing. Define E_t(R,epsilon;n) as the infimum over deterministic reconstruction maps of their worst-case d-loss for admissible data. Estimators may output a Hermitian matrix; candidate estimates will be in the given ball. The quantity k=m-r-2s counts the guaranteed overlap of two sets of reliable data, not the actual number of good observations.

Theorem 1 (fixed clocks). For k>=2 put d0=k-1. There are explicit clocks depending only on m,k and constants c,C,R0>0 depending only on m,k such that for every n>=2, R>=R0 and epsilon>=0,
  c min{R, R^(1+1/d0) epsilon} <= E_t(R,epsilon;n) <= C min{R,R^(1+1/d0) epsilon}.
For any fixed clocks in [1,2], if some k-subset is commensurate (all its times are rational multiples of one time), then E_t(R,0;n)>=c R for all sufficiently large R. Otherwise there is an unbounded sequence R_l, depending on the clocks, on which the preceding lower bound holds for all epsilon>=0, with a positive constant independent of n,l,epsilon. Thus no single fixed design can have a uniformly smaller power of R in its small-noise Lipschitz constant.

Theorem 2 (radius-dependent design). For k>=2 the infimum of E_t over designs allowed to depend on R is of order min{R,R epsilon}, uniformly over n>=2,R>=1,epsilon>=0, with constants depending on m. No clock choice attains exact recovery for every H at sufficiently large R if k<=1, even with epsilon=0; the worst-case error is of order R uniformly in clocks.

Proposition 3 (identifiability). If k>=2 and every k-subset contains an irrational ratio, the inverse problem is identifiable at epsilon=0 for every finite R, and has a finite dimension-free Lipschitz constant at each fixed R. If any k-subset is commensurate, exact identifiability fails for sufficiently large R.

### 2. Projective data and short-time inversion
For Hermitian H define A_H(X)=-i(HX-XH) on the space of complex matrices equipped with the operator norm. Its exponential C_H(t) is conjugation by exp(-itH), hence an isometry for all real t. One has ||A_H||<=2R and ||A_H-A_G||=2d(H,G). For the latter identity center H-G at the midpoint of its extreme eigenvalues, which gives the upper bound; a rank-one matrix between corresponding unit eigenvectors gives the spectral diameter as a lower bound. For unitaries U,V, the induced conjugation operators differ by at most 2rho(U,V): choose a minimizing scalar and expand UXU*-(zV)X(zV)* into two terms. Both conjugations have norm one.

Let J be a set of clocks for which rho(exp(-it_j H),exp(-it_j G))<=Delta. Given integers a_j, set tau=sum_{j in J} a_j t_j and L=sum |a_j|. Because the channel factors for each fixed generator commute, a word using |a_j| copies of each channel or its inverse yields C_H(tau) and C_G(tau), respectively. The inverse-channel difference is at most the forward difference, by multiplying the difference on left and right by isometries. Telescoping the word gives ||C_H(tau)-C_G(tau)||<=2L Delta.

For bounded operators A,B of norms <=M, the power identity A^l-B^l=sum_{u=0}^{l-1} A^u(A-B)B^(l-1-u) gives
 ||exp(tau A)-exp(tau B)-tau(A-B)|| <= |tau|(exp(|tau|M)-1)||A-B||.
This follows by summing the exponential series starting at l=2. For M=2R and 0<|tau|<=1/(8R), the right hand coefficient is less than |tau|/2. Combining the two estimates proves the key bound
 d(H,G) <= 2L Delta/|tau|.                                      (1)
No diagonalization of two distinct H,G in a shared basis is assumed.

If two candidates H,G are compatible with the same data, the erasures are the same and the union of their two bad sets contains at most 2s positions. Hence at least k positions are reliable for both, with Delta<=2epsilon by the triangle inequality for rho. If every such k-subset admits a short integer combination, (1) bounds the diameter of the feasible set. The feasible set is a finite union of closed subsets of a compact ball, and contains the true generator. Choosing any feasible candidate yields the diameter bound; the zero estimate gives loss <=R. This establishes an upper minimax bound. When exact data are used and a subset contains two clocks with irrational ratio, the additive group of those times contains arbitrarily small nonzero elements by the elementary pigeonhole approximation of an irrational. Equation (1) with Delta=0 establishes identifiability; for fixed R a suitable word can be chosen once per subset, and finitely many subsets give a dimension-independent constant.

### 3. A single algebraic clock design
Let k>=2, d0=k-1, theta=2^(1/k), D=1+sum_{l=1}^{d0}(2m)^l and
 t_j=1+D^(-1) sum_{l=1}^{d0} j^l theta^l,  j=1,...,m.             (2)
These lie in (1,2). For any k-subset J and nonzero integer vector a on J, the algebraic integer
 D tau=D sum a_j+sum_{l=1}^{d0}(sum a_j j^l)theta^l
 is nonzero. Indeed X^k-2 is irreducible by Eisenstein at 2; if this polynomial of degree < k vanishes at theta, all coefficients vanish. The k by k Vandermonde matrix on distinct j is nonsingular, so a=0, a contradiction. Every conjugate other than the real one has magnitude at most 2D L, where L=sum|a_j|. The product of all conjugates is a nonzero integer (the determinant of multiplication in the integral basis 1,theta,...,theta^(k-1)). Therefore
 |tau| >= D^(-1)(2D L)^(-d0).                                    (3)
This elementary norm estimate holds uniformly over all k-subsets.

For an arbitrary k-subset, fix its first clock t_1 (local relabeling), alpha_i=t_{i+1}/t_1, 1<=i<=d0. For an integer Q>=1, compare fractional parts of sum b_i alpha_i for b in {0,...,Q}^d0. There are (Q+1)^d0 points and Q^d0 half-open equal intervals. A collision gives integers a_i not all zero, |a_i|<=Q and a_0 with |a_0+sum a_i alpha_i|<=Q^(-d0). Since alpha_i<=2, |a_0|<=2d0 Q+1. Consequently L<=(3d0+1)Q and |tau|<=2/Q^d0. With (2), tau cannot vanish. Set Q=ceil((16R)^(1/d0)); this gives |tau|<=1/(8R), and (3) gives |tau|>=c Q^(-d0). Thus L/|tau|<=C Q^(d0+1)<=C' R^(1+1/d0) for R>=1. Apply (1) and the common-good-subset argument. This proves the fixed-design upper bound with constants independent of n.

### 4. Two-world lower bound and a continuously tunable noncommuting construction
If there are two generators with rho distance at most epsilon at all clocks in one k-subset J, they can produce identical data under the allowed corruption/erasure budgets. Erase r clocks in its complement and partition the remaining 2s clocks into two sets of size s. On J use the first generator's exact data. On one complement set use its exact data, on the other use the second generator's exact data. Each world declares only the other complement set corrupted. This constructs a common data tuple, including the case epsilon=0. Triangle inequality implies at least one world has estimation loss >=d(H,G)/2.

On a two-dimensional block take H=(omega/2) diag(1,-1), and G=S H S* where S is the real rotation through angle beta in [0,pi/2]. Extend both by zero on any orthogonal complement. Direct multiplication (or the eigenvalues of the difference of rank-one projections) yields
 d(H,G)=omega sin(beta),
 ||exp(-itH)-exp(-itG)||=2|sin(t omega/2)| sin(beta).              (4)
The loss identity holds also in higher dimension since the nonzero eigenvalues of H-G are opposite, and the additional eigenvalues are zero. The second formula follows from exp(-itH)=cos(t omega/2) I_2-i sin(t omega/2) diag(1,-1) on the block and equality on the complement. Ordinary norm bounds rho from above. The matrices are in the radius-R ball if omega<=2R.

Unlike a scalar alias example, beta lets the discrepancy and parameter distance shrink continuously while keeping the spectral gap at a near-alias frequency. This is important for a lower bound at every positive epsilon, not just at a fixed noise threshold.

### 5. Uniform lower bound for the algebraic design
For ratios alpha_i of any one subset from (2), put E(q)=max_i dist(q alpha_i,Z). We prove E(q)>=c q^(-1/d0) for all integers q>=1. Let p_i be nearest integers to q alpha_i and B=ceil(q^(1/d0)). Among (B+1)^d0 vectors b with coordinates 0,...,B, two have the same residue of sum b_i p_i modulo q. Subtract them to get nonzero a with |a_i|<=B and q dividing sum a_i p_i. Set a_0=-(sum a_i p_i)/q. Then L<=C B (since |p_i|/q<=5/2) and
 0<|tau|=t_1 |sum a_i(alpha_i-p_i/q)|<=2d0 B E(q)/q.
Nonvanishing and (3) imply E(q)>=c q B^(-d0-1)>=c' q^(-1/d0).

For an integer Q>=1, compare the Q^d0+1 points (fractional parts of l alpha_i)_i, l=0,...,Q^d0, in the Q^d0 half-open boxes of side 1/Q. Two fall into the same box, giving 1<=q<=Q^d0 with E(q)<=1/Q. The just-established lower bound forces q>=c Q^d0 (after adjusting c). For large R choose Q=floor((t_1 R/pi)^(1/d0)). Then omega=2pi q/t_1<=2R and omega>=cR. The first clock is an exact alias for the gap, and every other clock in J satisfies |sin(t_j omega/2)|<=pi/Q. In (4) choose sin(beta)=min{1,epsilon Q/(2pi)}. All required discrepancies are <=epsilon and loss is >=c R min{1,epsilon R^(1/d0)}. Section 4 yields the lower minimax bound, uniformly in every noise level. For epsilon=0 this lower bound is zero, as required by exact identifiability. This proves Theorem 1 for the explicit design.

### 6. Universal fixed-design obstruction
Fix any set of clocks. For a commensurate k-subset, choose a positive common base time h with all times integer multiples of h. For sufficiently large R choose omega=2pi q/h<=2R with omega>=R (take q=floor(Rh/pi)). All gaps are exact aliases. With beta=pi/2, Section 4 gives error >=R/2 even at zero noise.

If the chosen subset has an irrational ratio, simultaneous pigeonhole approximation from Section 5 gives q<=Q^d0 and E(q)<=1/Q<=q^(-1/d0). Along an unbounded sequence Q, the selected q must be unbounded: if they were bounded on an infinite subsequence, one fixed q would satisfy E(q)=0, contrary to an irrational ratio. Take a strictly increasing subsequence of q and set R_l=pi q/t_1. Then omega=2R_l and all phases in J have alias error at most pi q^(-1/d0). Choose sin(beta)=min{1,epsilon q^(1/d0)/(2pi)} and apply (4) and Section 4. This gives the claimed lower bound for every epsilon on the same sequence R_l. It is not asserted for every large R for arbitrary nonalgebraic clocks. In particular for a putative uniform bound O(R^a epsilon) with a<1+1/d0, choose epsilon proportional to R_l^(-1/d0), contradicting the lower bound of order R_l. This proves the universal part of Theorem 1 and Proposition 3.

### 7. Radius-dependent clocks and the threshold k<=1
For R>=1 and k>=2, set h=1/(16mR) and t_j=1+(j-1)h. Any two distinct good-overlap clocks differ by tau between h and 1/(16R), and the word has L=2. Equation (1) bounds the error by C_m R epsilon. Together with the zero estimate, this gives O(min{R,R epsilon}). This construction uses two long-time snapshots and their relative conjugation, not a physical short-time query. Its close clocks are allowed to depend on R.

For any clock choices, take omega=2R, sin(beta)=min{1,epsilon/2} in (4). Every clock now has discrepancy <=epsilon, no corruptions or erasures are needed, and the common-data lower bound is R min{1,epsilon/2}. This proves optimality for every R>=1.

For k<=0 choose erasures so that the remaining clock indices can be partitioned into two sets each of size <=s (if all can be erased, the partition is empty). Two arbitrarily separated generators can then be made compatible with the same data without any common reliable clock, so exact error is >=R, using H=R diag(1,-1), G=-H and zero extension. For k=1 the only common reliable clock can be t_j in [1,2]. For R>=2pi choose omega=2pi floor(R t_j/pi)/t_j, which lies in [R,2R]. Equation (4) with beta=pi/2 yields exact agreement at this clock and parameter distance >=R. Apply the common-data construction. In both cases the zero estimate yields the upper bound R. Hence k>=2 is the sharp clock-count threshold for uniformly recovering arbitrarily large spectral ranges.

### 8. Boundaries and comparison
The results are deterministic inverse-stability bounds, not statistical sample/query-complexity bounds. They use complete projective propagator observations with absolute matrix-norm errors, and do not imply efficient tomography from local probes. The range [1,2] is a normalization; errors in the clock times themselves are not modeled. The fixed-design result optimizes a uniform power of R, not the exact finite-R constant or the pointwise optimum for all irrational clock sets. Computational complexity of feasible-set selection is not established. Dimension one is excluded because the generator modulo scalars is then trivial.

Related work: Zeng et al., IEEE TAC 69(12), 8402-8417 (2024), DOI 10.1109/TAC.2024.3409639, treats exact identification and aliasing using Koopman invariant spaces. Mu et al., Automatica 60, 100-114 (2015), DOI 10.1016/j.automatica.2015.07.009, addresses irregular/random output sampling and identification in SISO systems. McKilliam et al., IEEE TSP 58(6), 2953-2963 (2010), DOI 10.1109/TSP.2010.2045786, concerns scalar phase-unwrapping regression. Shin, Lee and Oh, arXiv:2604.27838 and PRX Quantum DOI 10.1103/kjvf-jgqj (2026), address long-time controlled Hamiltonian learning with a broader adaptive time oracle, sparsity and query-resource objectives. Their retrieved material does not by itself settle the exact fixed finite clock, adversarial observation and projective matrix-norm minimax question here. Classical telescoping, exponential series, Dirichlet pigeonhole approximation, algebraic norms and two-dimensional unitary rotations are standard ingredients and are not claimed as new. The possible incremental contribution is the combined sharp robust fixed/tunable clock frontier, including the all-noise lower bound in dimension two. No global priority claim is made.

## Appendix B. Exact compact-calibration fibers

### Abstract

Consider a finite-dimensional Hermitian generator observed through its unitary evolution at one exact reference time and several additional times whose offsets belong to a prescribed compact calibration set. The unitary matrices are observed up to global phase. When every offset lies below the spectral wrapping threshold, equality of the observations forces any two compatible generators to lie on the same positive ray modulo scalar matrices. The exact reference time then quantizes their distance. We obtain an exact deterministic minimax formula in terms of a single geometric parameter: the largest ratio between two calibration vectors on the same positive ray. The formula applies to arbitrary nonempty compact calibration sets, including disconnected and nonconvex sets, and is attained in every matrix dimension at least two by generators with two spectral values. We also characterize every individual data fiber by the arithmetic of its spectral gaps. Independent interval errors, a common multiplicative error, and a common additive offset have different consequences. A known affine calibration relation gives an explicit reconstruction identity and a dimension-independent perturbation bound. In dimensions at least three, an incommensurate-gap restriction makes every exact fiber a singleton, but its small-noise minimax error converges to the unrestricted zero-noise error, which can be positive.

### Background and relation to earlier work

An unknown evolution time and an unknown generator can compensate each other by reciprocal scaling. After a short-time logarithm, the observation in this paper is a fully observed rank-one product of a calibration vector and a commutator operator. Transformation-group identifiability and scaling ambiguity are established features of bilinear inverse problems [1]. Linear normalization of a calibration factor is also a standard way to fix scale [2]. Quantum self-calibration has been studied for jointly unknown states and measurement devices [3,4]. We use these mechanisms explicitly; the ray reduction or its affine special case is not presented as a new general principle.

Our main result concerns the additional information supplied by an exact periodic reference observation. We identify every projective data fiber and compute its worst-case Chebyshev radius for an arbitrary compact positive calibration set. The answer combines a same-ray calibration ratio with a spectral period lattice. It is exact at finite generator radius, includes nonconvex calibration sets, and is attained in each dimension at least two. The spectral restriction in Section 7 then separates exact identifiability from uniform recovery at positive noise.

Timing precision is a substantive assumption in Hamiltonian learning. Shin, Lee, and Oh [5] analyze learning with a lower bound on available evolution times, and identify imprecise timing as a further problem. Their objective is quantum-query and total-evolution-time complexity. Here the data are complete projective matrices and one reference time remains exact. Neither the main theorem nor the perturbation bound resolves their Heisenberg-scaling question. Taking a difference of two long evolutions is already part of their framework; it is not a contribution claimed here.

Scalar interferometry is another close comparison: wavelength uncertainty and integer-order ambiguity already interact in multiwavelength phase reconstruction [6–8]. In particular, the author version of [7], Sections 5.1–5.2, treats wavelength-ratio uncertainty and associated phase-order errors. Our loss, nuisance set, and observation model differ: we recover a Hermitian generator modulo a scalar from full projective propagators with one exact reference. This distinction is essential to the exact minimax statement, rather than evidence that calibration ambiguity itself is new.

The literature comparison has a finite scope. For [1] we inspected the early author preprint's transformation-group framework and verified the final journal metadata; its theorem numbering is not attributed to the journal version. For [2] and [7] we inspected public author manuscripts. We inspected the relevant formal full texts of [3] and [5], but only metadata, abstracts, or limited excerpts for [4], [6], and [8]. No equivalent combined compact-calibration/projective-fiber/minimax formula was located in the material inspected. This observation is not a global priority claim, and inaccessible full texts remain a limitation of the comparison. All results below are proved independently of those unavailable texts.

### 1. Model and notation

Let \(\mathbb H_n\) be the real vector space of Hermitian \(n\times n\) complex matrices. A global energy shift is unobservable in a projective unitary evolution. The parameter space is therefore

\[
\mathcal Q_n=\mathbb H_n/\mathbb RI.
\]

For a class \([H]\), define

\[
\|[H]\|_{\mathrm q}
=\inf_{a\in\mathbb R}\|H-aI\|_{\mathrm{op}}
=\frac{\lambda_{\max}(H)-\lambda_{\min}(H)}2.
\tag{1.1}
\]

The equality follows by centering the smallest and largest eigenvalues. This is a norm on the quotient. We write

\[
d_{\mathrm q}([H],[G])=\|[H-G]\|_{\mathrm q},
\qquad
\mathcal K_R=\{[H]:\|[H]\|_{\mathrm q}\le R\}.
\tag{1.2}
\]

The ball \(\mathcal K_R\) is compact and convex. For example, identify each class with its unique trace-zero representative. A trace-zero matrix with spectral range at most \(2R\) has operator norm at most \(2R\), so this identification turns \(\mathcal K_R\) into a closed bounded subset of a finite-dimensional real vector space.

Write \(\operatorname{PU}(n)=\operatorname{U}(n)/\mathbb T\) for the projective unitary group. The class of a unitary \(U\) is denoted \([U]\). When a metric is needed, we use

\[
d_{\mathrm U}([U],[V])
=\min_{|z|=1}\|U-zV\|_{\mathrm{op}}.
\tag{1.3}
\]

The minimum exists because the unit circle is compact. Our observations are the complete projective matrices, not a selected set of expectation values or measurement outcomes.

Fix an exact reference time \(\tau>0\). There are \(m\ge1\) additional observations, at times

\[
\tau+\gamma_1,\ldots,\tau+\gamma_m,
\qquad \gamma=(\gamma_1,\ldots,\gamma_m)\in\Gamma,
\tag{1.4}
\]

where \(\Gamma\) is a nonempty compact subset of \((0,\infty)^m\). Throughout Sections 2–5, assume

\[
2R\,\overline\gamma\lt \pi,
\qquad
\overline\gamma=\max_{\gamma\in\Gamma}\max_{1\le j\le m}\gamma_j.
\tag{1.5}
\]

The observation map is

\[
\Phi([H],\gamma)=
\bigl([e^{-i\tau H}],
[e^{-i(\tau+\gamma_1)H}],\ldots,
[e^{-i(\tau+\gamma_m)H}]\bigr).
\tag{1.6}
\]

Both \([H]\in\mathcal K_R\) and the calibration vector \(\gamma\in\Gamma\) are unknown. There is no matrix observation error in this model. Calibration errors are deterministic nuisance parameters, and their coordinates may be coupled through any compact set \(\Gamma\).

For a feasible data value \(y\), let

\[
\mathcal F_y=
\{[H]\in\mathcal K_R:
\Phi([H],\gamma)=y\text{ for some }\gamma\in\Gamma\}
\tag{1.7}
\]

be its generator fiber. The deterministic minimax error is

\[
\mathcal E_0(R,\tau,\Gamma)=
\inf_T\ 
\sup_{[H]\in\mathcal K_R,\ \gamma\in\Gamma}
d_{\mathrm q}\bigl(T(\Phi([H],\gamma)),[H]\bigr),
\tag{1.8}
\]

where \(T\) ranges over maps from the feasible data set into \(\mathcal K_R\). The estimator need not itself reproduce the observations with a calibration vector in \(\Gamma\). No probability distribution on parameters, calibration vectors, or observations is imposed.

### 2. The exact minimax formula

The relevant geometric quantity is the largest ratio of two calibration vectors on a common positive ray:

\[
\rho_\Gamma=
\max\left\{\rho\ge1:
\gamma^+=\rho\gamma^-,\quad
\gamma^+,\gamma^-\in\Gamma\right\}.
\tag{2.1}
\]

The choice \(\gamma^+=\gamma^-\) makes this set nonempty. Compactness inside the positive orthant gives constants \(0\lt a\le b\lt \infty\) bounding every coordinate of every element of \(\Gamma\). Any admissible ratio satisfies \(\rho\le b/a\). The constraint \(\gamma^+=\rho\gamma^-\) is closed, so the maximum in (2.1) is attained. In particular, \(1\le\rho_\Gamma\lt \infty\).

#### Theorem 2.1. Exact calibration ambiguity

Let \(n\ge2\), \(R\ge0\), \(\tau>0\), and let \(\Gamma\subset(0,\infty)^m\) be nonempty and compact. Under (1.5), the largest diameter of a feasible generator fiber is

\[
D_\Gamma=
\frac\pi\tau
\left\lfloor
\frac{\tau R}{\pi}
\left(1-\frac1{\rho_\Gamma}\right)
\right\rfloor.
\tag{2.2}
\]

Moreover,

\[
\boxed{
\mathcal E_0(R,\tau,\Gamma)=
\frac\pi{2\tau}
\left\lfloor
\frac{\tau R}{\pi}
\left(1-\frac1{\rho_\Gamma}\right)
\right\rfloor.}
\tag{2.3}
\]

When the expression in (2.2) is positive, its value is attained by two generators with two spectral values. The calibration set need not be convex or connected.

We prove the theorem in four steps.

#### 2.1. Relative observations recover scaled commutators

Let \(\mathcal M_n=\mathbb C^{n\times n}\), equipped with the Hilbert–Schmidt inner product. Define

\[
\operatorname{ad}_H(X)=HX-XH,
\qquad
\operatorname{Ad}_U(X)=UXU^*.
\tag{2.4}
\]

The operator \(\operatorname{ad}_H\) is self-adjoint on \(\mathcal M_n\). If the eigenvalues of \(H\) are \(\lambda_1,\ldots,\lambda_n\), its eigenvalues are the differences \(\lambda_a-\lambda_b\). Consequently,

\[
\|\operatorname{ad}_H\|_{2\to2}=2\|[H]\|_{\mathrm q}.
\tag{2.5}
\]

Here the operator norm is that induced by the Hilbert–Schmidt norm. Also,

\[
\operatorname{Ad}_{e^{-itH}}=e^{-it\operatorname{ad}_H}.
\tag{2.6}
\]

The map \([U]\mapsto\operatorname{Ad}_U\) is injective: if \(\operatorname{Ad}_U=\operatorname{Ad}_V\), then \(V^*U\) commutes with every matrix, hence is a scalar unitary.

Let \(\mathcal C_0\) and \(\mathcal C_j\) be the conjugation operators obtained from the reference observation and the \(j\)-th additional observation. Their relative operator is

\[
\mathcal W_j=\mathcal C_j\mathcal C_0^{-1}
=e^{-i\gamma_j\operatorname{ad}_H}.
\tag{2.7}
\]

By (1.5), the spectrum of \(\gamma_j\operatorname{ad}_H\) lies strictly inside \((-\pi,\pi)\). Therefore its principal logarithm has no branch ambiguity:

\[
i\log\mathcal W_j=\gamma_j\operatorname{ad}_H.
\tag{2.8}
\]

Equation (2.8) uses the unitary conjugation operator on the full matrix space. It does not require choosing a global phase for the observed unitary matrix.

#### Lemma 2.2. Every nonzero fiber lies on a positive ray

Suppose \(( [H],\gamma)\) and \(([G],\zeta)\) produce the same data. If \([H]=0\), then \([G]=0\). Otherwise there is \(a>0\) such that

\[
[G]=a[H],\qquad \gamma=a\zeta.
\tag{2.9}
\]

**Proof.** Equality of the relative observations and (2.8) give

\[
\gamma_j\operatorname{ad}_H=
\zeta_j\operatorname{ad}_G
\quad(1\le j\le m).
\tag{2.10}
\]

If \(\operatorname{ad}_H=0\), positivity of \(\zeta_j\) implies \(\operatorname{ad}_G=0\). A Hermitian matrix with zero commutator against every matrix is scalar. If \(\operatorname{ad}_H\ne0\), use any coordinate, say the first, to obtain

\[
\operatorname{ad}_G=a\operatorname{ad}_H,
\qquad a=\gamma_1/\zeta_1>0.
\]

Thus \([G]=a[H]\). Substituting this into every other equation in (2.10) yields \(\gamma_j=a\zeta_j\). \(\square\)

#### 2.2. The exact reference time quantizes distances

#### Lemma 2.3. Quantized fiber distances

Any two generators in one fiber satisfy

\[
d_{\mathrm q}([H],[G])\in
\frac\pi\tau\mathbb Z_{\ge0}.
\tag{2.11}
\]

**Proof.** The zero case is immediate. Otherwise Lemma 2.2 allows representatives with \(G=aH\). Equality of the reference observations gives

\[
e^{-i\tau(H-G)}=zI
\quad\text{for some }|z|=1.
\]

Hence every difference between two eigenvalues of \(\tau(H-G)\) belongs to \(2\pi\mathbb Z\). Its spectral range is therefore \(2\pi k\) for an integer \(k\ge0\). Dividing this range by \(2\tau\) gives (2.11). \(\square\)

Now take two members of one fiber and arrange them so that
\(\|[G]\|_{\mathrm q}\le\|[H]\|_{\mathrm q}\). By Lemma 2.2, \([G]=a[H]\) with \(0\lt a\le1\), and \(\zeta=\gamma/a\). The definition of \(\rho_\Gamma\) gives

\[
a\ge1/\rho_\Gamma.
\]

Therefore

\[
d_{\mathrm q}([H],[G])
=(1-a)\|[H]\|_{\mathrm q}
\le R(1-1/\rho_\Gamma).
\tag{2.12}
\]

Combining (2.11) and (2.12) proves that every fiber diameter is at most (2.2).

#### 2.3. Two spectral values attain the diameter in every dimension

Let \(D\) denote the right-hand side of (2.2). If \(D=0\), the upper bound already proves that every generator fiber is a singleton. Suppose \(D>0\). Then \(\rho_\Gamma>1\). Choose calibration vectors attaining (2.1),

\[
\gamma^+=\rho_\Gamma\gamma^-.
\]

Set

\[
r=\frac{D}{1-1/\rho_\Gamma}\le R.
\tag{2.13}
\]

Choose a Hermitian matrix \(S\) having only the two eigenvalues \(+1\) and \(-1\), with both present. For example, in every dimension \(n\ge2\), one may take

\[
S=\operatorname{diag}(1,-1,\ldots,-1).
\tag{2.14}
\]

Define

\[
H=rS,\qquad G=(r/\rho_\Gamma)S.
\tag{2.15}
\]

Their quotient norms are \(r\) and \(r/\rho_\Gamma\). Their difference has quotient norm \(D\). Since \(\tau D=\pi k\) for an integer \(k\),

\[
e^{-i\tau(H-G)}=e^{-i\pi k S}=(-1)^kI.
\tag{2.16}
\]

Thus the reference observations agree projectively. For each additional observation,

\[
\gamma_j^-H=\gamma_j^+G.
\tag{2.17}
\]

The relative evolution matrices agree exactly, and together with (2.16) this gives

\[
\Phi([H],\gamma^-)=\Phi([G],\gamma^+).
\tag{2.18}
\]

This attains the upper bound. Unequal multiplicities of the two spectral values cause no problem: the parameter and observation spaces both quotient out global scalar shifts and phases. If trace-zero representatives are desired, subtract the trace mean from each matrix in (2.15).

The construction uses only the calibration pair attaining \(\rho_\Gamma\). It does not assume that the line segment between these two vectors lies in \(\Gamma\).

#### 2.4. The minimax radius is half the diameter

For feasible \(y\), its joint preimage in \(\mathcal K_R\times\Gamma\) is compact because the domain is compact and the observation map is continuous. Its generator projection \(\mathcal F_y\) is therefore compact.

If the fiber is nonzero, Lemma 2.2 places it on a positive ray. Write it as

\[
\mathcal F_y=\{a[H_0]:a\in\Lambda_y\},
\tag{2.19}
\]

for a fixed nonzero \([H_0]\) and a nonempty compact subset \(\Lambda_y\subset(0,\infty)\). Let \(a_-\) and \(a_+\) be its minimum and maximum. The quotient norm is linear on this ray, so

\[
\operatorname{diam}(\mathcal F_y)
=(a_+-a_-)\|[H_0]\|_{\mathrm q}.
\]

The midpoint

\[
T(y)=\frac{a_-+a_+}{2}[H_0]
\tag{2.20}
\]

belongs to \(\mathcal K_R\) and has maximum distance exactly half the fiber diameter. For the zero fiber, set \(T(y)=0\). This yields the upper bound \(\mathcal E_0\le D_\Gamma/2\).

Conversely, for any two indistinguishable generators at distance \(D_\Gamma\), the triangle inequality forces every estimator to incur error at least \(D_\Gamma/2\) on one of them. The pair in (2.15) supplies such generators when the diameter is positive. This proves (2.3). \(\square\)

### 3. Spectral arithmetic of an individual data fiber

The global worst case is attained by two spectral values, but a particular data value can be uniquely identifying even when \(D_\Gamma>0\).

Fix a feasible nonzero pair \(([H_0],\gamma^0)\). Let

\[
r_0=\|[H_0]\|_{\mathrm q}>0,
\qquad
\lambda_1\le\cdots\le\lambda_n
\]

be the quotient radius and the eigenvalues of a representative. Define the spectral gaps

\[
\Delta_j=\lambda_j-\lambda_1,
\quad 1\le j\le n.
\tag{3.1}
\]

At least one gap is positive.

#### Theorem 3.1. Fiber arithmetic

The generator fiber of \(\Phi([H_0],\gamma^0)\) is exactly

\[
\{a[H_0]:a\in\Lambda\},
\tag{3.2}
\]

where

\[
\Lambda=
\left\{a>0:
\frac{\gamma^0}{a}\in\Gamma,\quad
ar_0\le R,\quad
\tau(a-1)\Delta_j\in2\pi\mathbb Z\text{ for every }j
\right\}.
\tag{3.3}
\]

If the positive spectral gaps are not rationally commensurate, then \(\Lambda=\{1\}\). If they are rationally commensurate, there is a unique \(g>0\) such that

\[
\Delta_j=gk_j,\qquad k_j\in\mathbb Z_{\ge0},
\qquad \gcd\{k_j:k_j>0\}=1,
\tag{3.4}
\]

and in that case

\[
\Lambda=
\left(1+\frac{2\pi}{\tau g}\mathbb Z\right)
\cap
\left\{a>0:\gamma^0/a\in\Gamma,\ ar_0\le R\right\}.
\tag{3.5}
\]

In particular, every generator fiber is finite. For a nonconvex calibration set, the finite subset in (3.5) may have missing intermediate lattice points.

**Proof.** Lemma 2.2 gives the positive scale \(a\) and the unique compatible calibration vector \(\gamma^0/a\). This makes all the relative evolution operators agree. The reference evolutions agree projectively if and only if the eigenvalue phases of \(\tau(a-1)H_0\) differ by integer multiples of \(2\pi\), which is exactly the last condition in (3.3). This proves both necessity and sufficiency of (3.3).

Suppose \(a\ne1\) satisfies that condition. Any two positive gaps then have a rational ratio, since their products with the same nonzero number \(\tau(a-1)/(2\pi)\) are nonzero integers. Thus incommensurate gaps force \(a=1\).

For a finite commensurate family, write its gaps as a common positive real number times integers and divide those integers by their greatest common divisor. This gives (3.4). Put \(u=\tau(a-1)g/(2\pi)\). The phase condition is \(uk_j\in\mathbb Z\) for every \(j\). Bézout's identity for the integers in (3.4) shows that this is equivalent to \(u\in\mathbb Z\). Hence (3.5) follows.

Compactness of \(\Gamma\) inside the positive orthant bounds feasible \(a\) above and away from zero. The remaining constraints are closed. The feasible scale set is therefore compact, and its intersection with the discrete lattice in (3.5) is finite. \(\square\)

If \(K=\max_j k_j\), then \(r_0=gK/2\). Consecutive admissible lattice scales before calibration restrictions correspond to generator distances

\[
\frac{2\pi}{\tau g}\,r_0=\frac{\pi K}{\tau}.
\tag{3.6}
\]

Thus the universal spacing \(\pi/\tau\) in Lemma 2.3 can be a strict divisor of the spacing in a particular fiber. Two spectral values have \(K=1\) and realize the universal spacing.

For a box calibration set \(\Gamma=\prod_j[\ell_j,u_j]\) with \(0\lt \ell_j\le u_j\), the nonarithmetic constraints in (3.5) form the interval

\[
A\le a\le B,
\quad
A=\max_j\frac{\gamma_j^0}{u_j},
\quad
B=\min\left\{\frac R{r_0},\min_j\frac{\gamma_j^0}{\ell_j}\right\}.
\tag{3.7}
\]

Writing \(s=2\pi/(\tau g)\), the extreme scale indices are

\[
k_- =\left\lceil\frac{A-1}{s}\right\rceil,
\qquad
k_+ =\left\lfloor\frac{B-1}{s}\right\rfloor.
\tag{3.8}
\]

Feasibility ensures \(k_-\le k_+\). The exact radius of this individual fiber is \(r_0s(k_+-k_-)/2\).

### 4. Calibration sets with explicit formulas

#### 4.1. Independent interval errors

Let

\[
\Gamma=\prod_{j=1}^m[h_j-\delta_j,h_j+\delta_j],
\qquad 0\le\delta_j\lt h_j,
\tag{4.1}
\]

and retain (1.5). Then

\[
\rho_\Gamma=
\min_j\frac{h_j+\delta_j}{h_j-\delta_j},
\qquad
1-\frac1{\rho_\Gamma}=
\min_j\frac{2\delta_j}{h_j+\delta_j}.
\tag{4.2}
\]

To prove the upper bound, if \(\gamma^+=\rho\gamma^-\), each coordinate gives
\(\rho\le(h_j+\delta_j)/(h_j-\delta_j)\). Conversely, choose

\[
\gamma_j^-=h_j-\delta_j,
\qquad
\gamma_j^+=\rho_\Gamma(h_j-\delta_j).
\]

Both vectors belong to the box. Substituting (4.2) into Theorem 2.1 gives the exact minimax error.

In this deterministic model, additional independently uncertain clocks affect the worst-case zero-noise ambiguity through the smallest relative interval width in (4.2). This is a statement about the specified box uncertainty set, not about independent random calibration errors with a known distribution.

#### 4.2. A common multiplicative calibration error

Let \(h\in(0,\infty)^m\) be known and

\[
\Gamma=\{ah:a\in[a_-,a_+]\},
\qquad 0\lt a_-\le a_+.
\tag{4.3}
\]

Then

\[
\rho_\Gamma=a_+/a_-.
\tag{4.4}
\]

The exact error therefore depends on \(a_+/a_-\), \(R\), and \(\tau\), and does not improve merely by adding more clocks that share this same unknown multiplier. The small-offset requirement (1.5) must still hold for every clock.

#### 4.3. A common additive offset

Suppose

\[
\Gamma=\{h+\eta\mathbf1:\eta\in I\},
\tag{4.5}
\]

where \(I\) is a nonempty compact set and \(\Gamma\) satisfies positivity and (1.5). If at least two coordinates of \(h\) differ, then

\[
\rho_\Gamma=1,
\qquad \mathcal E_0=0.
\tag{4.6}
\]

Indeed, if \(h+\eta_1\mathbf1=\rho(h+\eta_2\mathbf1)\), subtracting two coordinates whose nominal offsets differ gives \(\rho=1\), and then \(\eta_1=\eta_2\).

This case admits an explicit reconstruction. Let \([B_j]\) be the uniquely determined quotient class satisfying

\[
\operatorname{ad}_{B_j}=i\log\mathcal W_j.
\tag{4.7}
\]

Equation (2.8) gives \([B_j]=(h_j+\eta)[H]\). Hence for \(h_j\ne h_k\),

\[
[H]=\frac{[B_j]-[B_k]}{h_j-h_k}.
\tag{4.8}
\]

Two additional distinct offsets remove the common additive nuisance in this model.

#### 4.4. General affine calibration relations

Let

\[
\Gamma=\{h+B\theta:\theta\in\Theta\},
\tag{4.9}
\]

where \(B:\mathbb R^k\to\mathbb R^m\) is linear and \(\Gamma\) is nonempty, compact, positive, and satisfies (1.5). If

\[
h\notin\operatorname{range}B,
\tag{4.10}
\]

then \(\rho_\Gamma=1\), so exact recovery is possible.

For if \(h+B\theta_+=\rho(h+B\theta_-)\), then

\[
(1-\rho)h=B(\rho\theta_- -\theta_+).
\]

Condition (4.10) excludes \(\rho\ne1\).

There exists \(\ell\in\mathbb R^m\) with

\[
\ell^TB=0,\qquad \ell^Th=1.
\tag{4.11}
\]

Using (4.7), one obtains the exact reconstruction identity

\[
\operatorname{ad}_H=
i\sum_{j=1}^m\ell_j\log\mathcal W_j,
\qquad
[H]=\sum_{j=1}^m\ell_j[B_j].
\tag{4.12}
\]

Condition (4.10) is sufficient; it is not necessary for exact recovery. For example, a nonconvex calibration set can meet every positive ray at most once even if its chosen affine representation has \(h\in\operatorname{range}B\).

### 5. A single uncertain offset and its first ambiguity threshold

Take \(m=1\) and

\[
\Gamma=[h-\delta,h+\delta],\qquad
0\le\delta\lt h,
\qquad 2R(h+\delta)\lt \pi.
\tag{5.1}
\]

Theorem 2.1 becomes

\[
\mathcal E_0=
\frac\pi{2\tau}
\left\lfloor
\frac{2\tau R\delta}{\pi(h+\delta)}
\right\rfloor.
\tag{5.2}
\]

If \(R\le\pi/\tau\), the argument of the floor is strictly less than one for every \(\delta\lt h\), so \(\mathcal E_0=0\).

If \(R>\pi/\tau\), the first nonzero step occurs at

\[
\delta_*=
\frac{\pi h}{2\tau R-\pi}.
\tag{5.3}
\]

This value lies strictly below \(h\). At equality \(\delta=\delta_*\), the minimax error is already at least \(\pi/(2\tau)\). Equation (5.3) describes an admissible threshold only when the small-offset assumption in (5.1) holds there.

If the nominal difference is chosen as \(h=c/R\), then

\[
\delta_*=
\frac{\pi c}{R(2\tau R-\pi)}
\sim\frac{\pi c}{2\tau R^2}
\quad(R\to\infty).
\tag{5.4}
\]

Thus an order-\(R^{-1}\) nominal time difference requires order-\(R^{-2}\) absolute calibration control to remain below its first exact ambiguity step. The statement concerns exact projective observations with unknown calibration; it does not follow from replacing a timing error by a generic matrix observation error.

Several boundaries matter. When \(\delta=0\), (5.2) gives exact recovery. The endpoint \(\delta=h\) is excluded because a zero relative time becomes possible and Lemma 2.2 can fail. To consider the limit \(\delta\uparrow h\) while retaining (5.1) at every interior point, one needs \(4Rh\le\pi\). Equality is allowed because \(\delta\lt h\) remains strict before the limit. For \(R>0\), the design \(h=c/R\) therefore allows \(c\le\pi/4\); a uniform positive wrapping margin would require strict inequality. Under this condition and for \(R>0\), the limiting largest fiber diameter is

\[
\frac\pi\tau\left(\left\lceil\frac{\tau R}{\pi}\right\rceil-1\right),
\tag{5.5}
\]

because the continuous upper bound approaches \(R\) from below. If \(\tau R/\pi\) is an integer, the limit has one fewer lattice step than \((\pi/\tau)\lfloor\tau R/\pi\rfloor\).

For \(n=1\), every Hermitian generator is scalar, so the quotient parameter space has one element and the minimax error is always zero. For \(R=0\), the same conclusion holds in every dimension. These degenerate cases require no spectral reconstruction.

### 6. Stability under an affine calibration identity

This section gives an upper bound with matrix observation error for the affine model of Section 4.4. It is not an exact noisy minimax formula.

Let the true observations satisfy (1.6), and suppose projective unitary estimates \([\widehat U_j]\), \(0\le j\le m\), obey

\[
d_{\mathrm U}([\widehat U_j],[U_j])\le\varepsilon
\quad(0\le j\le m).
\tag{6.1}
\]

The noisy representatives are assumed unitary. Define their conjugation operators \(\widehat{\mathcal C}_j\) and the relative operators

\[
\widehat{\mathcal W}_j=
\widehat{\mathcal C}_j\widehat{\mathcal C}_0^{-1}.
\tag{6.2}
\]

Set \(b=2R\overline\gamma\lt \pi\). Choose \(0\lt c\lt \pi\) with \(b\le c\), and assume that every noisy relative operator has spectrum in the arc

\[
\{e^{i\theta}:|\theta|\le c\}.
\tag{6.3}
\]

This is a condition on the observed relative operators. A sufficient small-error condition is given below.

#### Lemma 6.1. Principal-logarithm perturbation bound

If two unitary operators \(V,W\) have spectra in the arc \(e^{i[-c,c]}\), \(0\lt c\lt \pi\), then

\[
\|\log V-\log W\|_{\mathrm{op}}
\le\frac c{\sin c}\|V-W\|_{\mathrm{op}}.
\tag{6.4}
\]

The constant is attained by the scalar endpoints \(e^{ic},e^{-ic}\).

**Proof.** The principal-logarithm integral and the resolvent identity give

\[
\log V-\log W
=\int_0^\infty
(sI+V)^{-1}(V-W)(sI+W)^{-1}\,ds.
\]

For either unitary operator,

\[
\|(sI+V)^{-1}\|_{\mathrm{op}}
\le(s^2+2s\cos c+1)^{-1/2}.
\]

Integrating the product bound yields

\[
\int_0^\infty\frac{ds}{s^2+2s\cos c+1}
=\frac c{\sin c}.
\]

The scalar pair in the statement has log difference \(2c\) and unitary difference \(2\sin c\). \(\square\)

The integral representation is a standard matrix-function identity. We include the calculation to specify the constant and its required spectral arc.

#### Proposition 6.2. Dimension-independent recovery bound

Suppose the affine relation (4.9) is known and \(\ell\) satisfies (4.11). Under (6.1) and (6.3), there exists an estimator with

\[
d_{\mathrm q}([\widehat H],[H])
\le
\min\left\{
R,
4\frac c{\sin c}\,\varepsilon\|\ell\|_1
\right\}.
\tag{6.5}
\]

The bound is independent of \(n\), and applies uniformly to every calibration vector in the specified affine set.

**Proof.** For any two unitary matrices,

\[
\|\operatorname{Ad}_U-\operatorname{Ad}_V\|_{2\to2}
\le2d_{\mathrm U}([U],[V]).
\tag{6.6}
\]

To see this, choose a phase achieving the minimum in (1.3), replace \(V\) by that representative, and expand
\(UXU^*-VXV^*=(U-V)XU^*+VX(U^*-V^*)\).

Since conjugation operators are unitary on Hilbert–Schmidt space, (6.1) gives

\[
\|\widehat{\mathcal W}_j-\mathcal W_j\|_{2\to2}
\le4\varepsilon.
\tag{6.7}
\]

Form the self-adjoint operator

\[
\widehat{\mathcal A}=
i\sum_{j=1}^m\ell_j\log\widehat{\mathcal W}_j.
\tag{6.8}
\]

Using (4.12), Lemma 6.1, and (6.7),

\[
\|\widehat{\mathcal A}-\operatorname{ad}_H\|_{2\to2}
\le E,
\qquad
E=4\frac c{\sin c}\varepsilon\|\ell\|_1.
\tag{6.9}
\]

The operator \(\widehat{\mathcal A}\) need not be a commutator derivation. Choose a nearest admissible commutator,

\[
[\widetilde H]\in
\arg\min_{[K]\in\mathcal K_R}
\|\widehat{\mathcal A}-\operatorname{ad}_K\|_{2\to2}.
\tag{6.10}
\]

The minimizer exists by compactness. The true parameter is feasible, so

\[
\|\operatorname{ad}_{\widetilde H}-\operatorname{ad}_H\|_{2\to2}
\le2E.
\]

Equation (2.5), applied to the difference, gives
\(d_{\mathrm q}([\widetilde H],[H])\le E\). The zero estimator always has error at most \(R\). Choose it when \(E\ge R\), and choose (6.10) otherwise. This proves (6.5). \(\square\)

A sufficient condition for (6.3), with \(b\lt c\lt \pi\), is

\[
4\varepsilon\lt 2\sin\bigl((c-b)/2\bigr).
\tag{6.11}
\]

Indeed, each true relative operator is normal with spectrum in \(e^{i[-b,b]}\). If a point is farther than \(\|V-W\|\) from the spectrum of a normal operator \(W\), the resolvent identity shows it cannot be an eigenvalue of \(V\). Thus (6.7) places the noisy spectrum within chordal distance \(4\varepsilon\) of the true spectrum. Every point of the unit circle outside \(e^{i[-c,c]}\) has distance at least \(2\sin((c-b)/2)\) from \(e^{i[-b,b]}\), proving the claim. The stricter inequality avoids boundary ambiguity.

#### 6.3. The best linear nuisance-elimination certificate

Among coefficients satisfying (4.11), finite-dimensional norm duality gives

\[
\min_{\ell^TB=0,\ \ell^Th=1}\|\ell\|_1
=\frac1{\operatorname{dist}_\infty(h,\operatorname{range}B)}.
\tag{6.12}
\]

For completeness, let \(L=\operatorname{range}B\) and
\(\Delta=\operatorname{dist}_\infty(h,L)>0\). Every feasible \(\ell\) satisfies, for \(v\in L\),

\[
1=\ell^T(h-v)\le\|\ell\|_1\|h-v\|_\infty.
\]

Taking the infimum over \(v\) proves \(\|\ell\|_1\ge1/\Delta\). The finite-dimensional Hahn–Banach theorem, applied to the class of \(h\) in \(\mathbb R^m/L\) with the quotient \(\ell_\infty\) norm, supplies a functional \(z\) annihilating \(L\) with \(\|z\|_1=1\) and \(z^Th=\Delta\). Then \(\ell=z/\Delta\) attains equality.

Equation (6.12) is a classical dual-norm identity. It optimizes the stated linear certificate and therefore the displayed upper bound. It does not assert that this certificate minimizes the risk over all nonlinear estimators.

Combining (6.5) and (6.12) gives the bound

\[
d_{\mathrm q}([\widehat H],[H])
\le
\min\left\{
R,
\frac{4(c/\sin c)\varepsilon}
{\operatorname{dist}_\infty(h,\operatorname{range}B)}
\right\}.
\tag{6.13}
\]

### 7. Exact spectral identifiability can have a positive small-noise jump

Fix \(n\), \(R>0\), \(\tau\), and \(\Gamma\) satisfying the assumptions of Theorem 2.1. Let

\[
\mathcal Y=\operatorname{PU}(n)^{m+1},\qquad
d_{\mathrm{obs}}(y,z)=\max_{0\le j\le m}d_{\mathrm U}(y_j,z_j).
\tag{7.1}
\]

This observation space is compact. For a parameter subset \(\mathcal A\subseteq\mathcal K_R\), define its bounded-noise minimax risk by

\[
\mathcal E_{\mathcal A}(\varepsilon)=
\inf_{T:\mathcal Y\to\mathcal K_R}
\sup\left\{
d_{\mathrm q}(T(y),[H]):
[H]\in\mathcal A,\ \gamma\in\Gamma,\quad
d_{\mathrm{obs}}(y,\Phi([H],\gamma))\le\varepsilon
\right\}.
\tag{7.2}
\]

The estimator can output a class in the full ball \(\mathcal K_R\), even when the true parameter is restricted to \(\mathcal A\). Observations remain projective unitary matrices. Thus the lower bounds below do not use a nonunitary arithmetic midpoint of two unitary data sets.

Write \(\mathcal E_{\mathrm{full}}=\mathcal E_{\mathcal K_R}\). For \(n\ge3\), let \(\mathcal A_{\mathrm{inc}}\) consist of the generators with at least two positive spectral gaps whose ratio is irrational, and write \(\mathcal E_{\mathrm{inc}}\) for its risk.

#### Theorem 7.1. The exact and small-noise risks separate

For \(n\ge3\),

\[
\mathcal E_{\mathrm{inc}}(0)=0.
\tag{7.3}
\]

Nevertheless, for every \(\varepsilon>0\),

\[
\mathcal E_{\mathrm{inc}}(\varepsilon)
\ge\mathcal E_{\mathrm{full}}(0)
=\frac{D_\Gamma}{2}.
\tag{7.4}
\]

For each fixed dimension and fixed model,

\[
\lim_{\varepsilon\downarrow0}
\mathcal E_{\mathrm{full}}(\varepsilon)
=\mathcal E_{\mathrm{full}}(0),
\tag{7.5}
\]

and consequently

\[
\boxed{
\lim_{\varepsilon\downarrow0}
\mathcal E_{\mathrm{inc}}(\varepsilon)
=\mathcal E_{\mathrm{full}}(0).}
\tag{7.6}
\]

Thus a positive \(D_\Gamma\) produces a jump at zero noise for the incommensurate-gap parameter class. When \(D_\Gamma=0\), the limit in (7.6) is zero, so no positive jump is asserted.

**Proof of (7.3) and (7.4).** Theorem 3.1 makes every exact generator fiber containing an incommensurate-gap parameter a singleton, even in the unrestricted parameter ball. This proves (7.3).

If \(D_\Gamma=0\), (7.4) is immediate. Suppose \(D=D_\Gamma>0\), and choose the maximizing calibration pair and amplitude \(r\) from (2.13)–(2.15). For \(0\lt z\lt 2r\), define

\[
H_z=\operatorname{diag}(r,-r,-r+z,-r,\ldots,-r),
\qquad
G_z=H_z/\rho_\Gamma.
\tag{7.7}
\]

Choose \(z/(2r)\) irrational. The spectral gaps \(2r,z\) are then incommensurate for \(H_z\), and their scaled versions are incommensurate for \(G_z\). The extreme eigenvalues remain \(r,-r\), so

\[
\|[H_z]\|_{\mathrm q}=r\le R,
\qquad
d_{\mathrm q}([H_z],[G_z])
=r(1-1/\rho_\Gamma)=D.
\tag{7.8}
\]

All relative evolutions still agree exactly, because
\(\gamma_j^-H_z=\gamma_j^+G_z\). At the reference time, all coordinates except the third have the common relative phase \((-1)^k\), where \(\tau D=\pi k\). After removing that phase, the third coordinate differs by

\[
e^{-i\tau(1-1/\rho_\Gamma)z}.
\]

Consequently,

\[
d_{\mathrm{obs}}
\bigl(\Phi([H_z],\gamma^-),\Phi([G_z],\gamma^+)\bigr)
\le \tau(1-1/\rho_\Gamma)z.
\tag{7.9}
\]

The same bound holds at every additional time because the common relative evolution is a common right factor, which preserves the projective operator metric.

For any \(\varepsilon>0\), choose an irrational-ratio \(z\) small enough that the right-hand side of (7.9) is at most \(\varepsilon\). Use the exact data of \(([H_z],\gamma^-)\) as the observed data in both experiments. It has zero error in the first experiment and error at most \(\varepsilon\) in the second. Both generators are in \(\mathcal A_{\mathrm{inc}}\), and their distance remains \(D\). The triangle inequality forces worst-case error at least \(D/2\). This proves (7.4).

**Proof of (7.5).** For \(y\in\mathcal Y\), define the approximate fiber

\[
\mathcal F_y^{\varepsilon}=
\{[H]\in\mathcal K_R:
d_{\mathrm{obs}}(y,\Phi([H],\gamma))\le\varepsilon
\text{ for some }\gamma\in\Gamma\}.
\tag{7.10}
\]

Every nonempty approximate fiber is compact. Its Chebyshev radius, with centers restricted to the compact ball \(\mathcal K_R\), is attained. Choosing such a center separately for each data value shows that

\[
\mathcal E_{\mathrm{full}}(\varepsilon)
=\sup_{y:\mathcal F_y^\varepsilon\ne\varnothing}
\inf_{c\in\mathcal K_R}
\sup_{H\in\mathcal F_y^\varepsilon}d_{\mathrm q}(c,H).
\tag{7.11}
\]

Since zero observation error is permitted, the left-hand side is at least \(\mathcal E_{\mathrm{full}}(0)\).

Suppose its upper limit as \(\varepsilon\downarrow0\) were strictly larger. Then for some \(a>0\), there would be \(\varepsilon_k\downarrow0\) and nonempty approximate fibers at data \(y_k\) whose radii exceed \(\mathcal E_{\mathrm{full}}(0)+a\). By compactness of \(\mathcal Y\), pass to a subsequence with \(y_k\to y_*\). Selecting one compatible approximate parameter and calibration vector from each fiber and using compactness of \(\mathcal K_R\times\Gamma\) shows that \(y_*\) is feasible exact data.

Moreover,

\[
\sup_{H\in\mathcal F_{y_k}^{\varepsilon_k}}
\operatorname{dist}_{\mathrm q}(H,\mathcal F_{y_*})\longrightarrow0.
\tag{7.12}
\]

Otherwise a sequence of offending parameters, together with compatible calibration vectors, would have a convergent subsequence. Continuity of \(\Phi\), the convergence \(y_k\to y_*\), and \(\varepsilon_k\to0\) would place its limit in \(\mathcal F_{y_*}\), contradicting the positive distance from that compact fiber.

Let \(c_*\) be the exact fiber midpoint from (2.20). Its radius is at most \(\mathcal E_{\mathrm{full}}(0)\). Equation (7.12) implies that the radius of every approximate fiber along this subsequence, using the same center \(c_*\), is at most \(\mathcal E_{\mathrm{full}}(0)+o(1)\). This contradicts the choice of \(y_k\), proving (7.5).

Finally, \(\mathcal E_{\mathrm{inc}}(\varepsilon)\le\mathcal E_{\mathrm{full}}(\varepsilon)\). Combine this inequality with (7.4) and (7.5) to obtain (7.6). \(\square\)

The convergence in (7.5) is a compactness statement for each fixed finite dimension, not a uniform rate over dimension or calibration sets. The incommensurate-gap restriction is not closed: its closure contains the commensurate two-level witnesses. That distinction allows exact uniqueness at every restricted parameter while preserving a positive worst-case limit at every positive noise level.

### 8. Scope and further questions

The exact formula (2.3) depends on three structural assumptions: a genuinely exact reference time, positive calibrated offsets, and the strict spectral wrapping bound (1.5). Without an exact reference time, proportional changes of the generator and all times can produce continuous scale ambiguity without the lattice spacing \(\pi/\tau\). If an offset can be zero, the corresponding relative observation may contain no generator information. If (1.5) fails, the principal logarithm can no longer be identified with the scaled commutator without additional branch analysis.

The compact calibration set may be nonconvex and disconnected. Its largest same-ray ratio controls the global zero-noise risk, while its angular geometry can matter for stability. In particular, \(\rho_\Gamma=1\) establishes exact identifiability but by itself supplies no uniform quantitative noisy recovery bound across all such calibration sets.

Identifiability here concerns the generator class. If that class is nonzero and recovered, (2.8) also determines each actual offset \(\gamma_j\). At the zero generator class, every calibration vector gives the same identity observations, so calibration remains unidentifiable. In an affine parametrization \(\gamma=h+B\theta\), recovering \(\gamma\) does not determine \(\theta\) unless the parametrization is injective on its allowed set.

The arithmetic description in Theorem 3.1 distinguishes a particular generator from the global worst case. Incommensurate spectral gaps force a singleton fiber. Commensurate gaps produce a calibration-truncated scale lattice, and the worst global ambiguity is already realized by two spectral values. Additional structural priors on spectra can therefore change the global worst-case formula if they exclude its two-level witnesses.

Section 6 supplies a stable recovery guarantee when a known affine calibration identity removes the nuisance. A sharp noisy minimax theory for general compact calibration sets would have to combine approximate same-ray intersections with the phase lattice imposed by the reference time. No such matching noisy formula is claimed here.

#### Two boundary counterexamples

Positivity cannot simply be replaced by nonnegativity. Take \(\tau=1\), \(R=10\pi\), and a single-offset set \(\Gamma=[0,2h]\), with \(h>0\) small enough that \(4Rh\lt \pi\). Let \(S\) be (2.14). At actual offset zero, both \(H=RS\) and \(G=-RS\) produce identity projective data at both observation times. Their quotient distance is \(2R\), so the risk is \(R\), attained by the zero estimator. For comparison, the limit from strictly positive offset intervals is only \(9\pi/2\) by (5.5), which is smaller than \(R=10\pi\). Zero offsets invalidate the positive-ray argument and the extension is false.

The strict wrapping inequality is also necessary for the asserted formula. Let \(\tau=1\), \(R=\pi\), and \(\Gamma=\{1/2\}\). The offset is known, so \(\rho_\Gamma=1\). Yet \(H=\pi S\) and \(G=-\pi S\) give the same projective observations at times \(1\) and \(3/2\): the matrices at the second time differ by a global sign. Their quotient distance is \(2\pi\), and the minimax risk equals \(\pi\). Here \(2R\overline\gamma=\pi\); applying (2.3) at equality would incorrectly give zero.

#### Classical mathematical ingredients

The proofs use finite-dimensional spectral calculus, the principal matrix logarithm and its resolvent integral, Bézout's identity, and finite-dimensional Hahn–Banach duality. The contribution of the analysis lies in the identification of the projective data fibers and their exact calibration-dependent minimax radius. The classical identities are derived or explicitly identified where they enter.

### References

[1] Yanjun Li, Kiryung Lee, and Yoram Bresler. Identifiability in Bilinear Inverse Problems With Applications to Subspace or Sparsity-Constrained Blind Gain and Phase Calibration. *IEEE Transactions on Information Theory* **63**(2), 822–842 (2017). [doi:10.1109/TIT.2016.2637933](https://doi.org/10.1109/TIT.2016.2637933). Inspected author preprint: [arXiv:1501.06120](https://arxiv.org/abs/1501.06120).

[2] Shuyang Ling and Thomas Strohmer. Self-Calibration and Bilinear Inverse Problems via Linear Least Squares. *SIAM Journal on Imaging Sciences* **11**(1), 252–292 (2018). [doi:10.1137/16M1103634](https://doi.org/10.1137/16M1103634). Inspected [author manuscript](https://www.math.ucdavis.edu/~strohmer/papers/2016/Blind-Cali.pdf).

[3] Ingo Roth, Jadwiga Wilkens, Dominik Hangleiter, and Jens Eisert. Semi-device-dependent blind quantum tomography. *Quantum* **7**, 1053 (2023). [doi:10.22331/q-2023-07-11-1053](https://doi.org/10.22331/q-2023-07-11-1053).

[4] Agata M. Brańczyk, Dylan H. Mahler, Lee A. Rozema, Ardavan Darabi, Aephraim M. Steinberg, and Daniel F. V. James. Self-calibrating quantum state tomography. *New Journal of Physics* **14**, 085003 (2012). [doi:10.1088/1367-2630/14/8/085003](https://doi.org/10.1088/1367-2630/14/8/085003).

[5] Myeongjin Shin, Junseo Lee, and Changhun Oh. Heisenberg-Limited Hamiltonian Learning Without Short-Time Control. *PRX Quantum* **7**, 043011 (2026). [doi:10.1103/kjvf-jgqj](https://doi.org/10.1103/kjvf-jgqj). Published 16 October 2026.

[6] Konstantinos Falaggis, David P. Towers, and Catherine E. Towers. Method of excess fractions with application to absolute distance metrology: Wavelength selection and the effects of common error sources. *Applied Optics* **51**(27), 6471–6479 (2012). [doi:10.1364/AO.51.006471](https://doi.org/10.1364/AO.51.006471).

[7] Konstantinos Falaggis, David P. Towers, and Catherine E. Towers. Algebraic solution for phase unwrapping problems in multiwavelength interferometry. *Applied Optics* **53**(17), 3737–3747 (2014). [doi:10.1364/AO.53.003737](https://doi.org/10.1364/AO.53.003737). Inspected [author institutional manuscript](https://wrap.warwick.ac.uk/id/eprint/97977/7/WRAP-algebraic-solution-multi-wavelength-interferometry-Towers-2014.pdf).

[8] Xiaoting Guo, Xiaojun Liu, Zili Lei, Cheng Chen, and Wenjun Yang. Unambiguous measurement range and error tolerance in dual-wavelength interferometry. *Applied Optics* **59**(29), 9272–9278 (2020). [doi:10.1364/AO.401876](https://doi.org/10.1364/AO.401876).

## Appendix C. Dimension-independent small-noise excess

Let \([H]\) be a Hermitian matrix modulo scalar multiples of the identity, with quotient norm \(\|[H]\|_{\mathrm q}=(\lambda_{\max}(H)-\lambda_{\min}(H))/2\le R\). Fix \(R>0\), an exact reference time \(\tau>0\), and a nonempty compact \(\Gamma\subset(0,\infty)^m\). Write
\[
 a=\min_{\gamma\in\Gamma,j}\gamma_j>0,\qquad
 b=\max_{\gamma\in\Gamma,j}\gamma_j,\qquad 2Rb<\pi .
\]
The complete projective unitary observations have times \(\tau,\tau+\gamma_1,\ldots,\tau+\gamma_m\), with unknown \(\gamma\in\Gamma\). At each clock the observation error is at most \(\epsilon\) in \(d_{\mathrm U}([U],[V])=\min_{|z|=1}\|U-zV\|_{\mathrm{op}}\). The reconstruction loss is the quotient norm. Write \(\mathcal E_n(\epsilon)\) for the deterministic minimax error with centers in the radius-\(R\) ball. All results below keep \(R,\tau,\Gamma\) fixed while \(n\ge2\) varies.

Let \(\rho_\Gamma\) be the largest ratio \(\rho\ge1\) of calibration vectors satisfying \(\gamma^+=\rho\gamma^-\). Define
\[
 W=R(1-1/\rho_\Gamma),\qquad
 D=\frac{\pi}{\tau}\left\lfloor\frac{\tau W}{\pi}\right\rfloor,\qquad
 L=\frac{2Rb}{\sin(2Rb)}.
\]
The preceding calibration theorem gives \(\mathcal E_n(0)=D/2\). We establish the sharp small-noise order of the excess above this value.

**Theorem.** For all sufficiently small \(\epsilon>0\), with a threshold independent of \(n\ge2\),
\[
 \frac{\epsilon}{2(\tau+b)}
 \le \mathcal E_n(\epsilon)-\frac D2
 \le \left(\frac2\tau+\frac{12L}a\right)\epsilon .
\tag{1}
\]
For \(n\ge3\), the same upper bound for the excess, and the lower bound with \(4(\tau+b)\) in the denominator, hold if the unknown generator is restricted to have incommensurate positive spectral gaps and estimator centers remain in the full ball. Its exact zero-noise risk remains zero even when \(D>0\).

### Controlling entry to the next alias level

Set \(\lambda_+=D+\pi/\tau\), \(\delta=(\lambda_+-W)/2>0\), \(s_0=W+\delta>0\). For \((\gamma,\zeta)\in\Gamma^2\) put \(t=\gamma_1/\zeta_1\). Define the calibration separation
\[
 \kappa=\inf\{\|\gamma-t\zeta\|_\infty:
             (\gamma,\zeta)\in\Gamma^2,\ t\le1,\ R(1-t)\ge s_0\},
\tag{2}
\]
with value \(+\infty\) if the set is empty. Otherwise the set is compact and disjoint from the zero set of its objective, by the definition of \(W\). Thus \(\kappa>0\). For the upper bound use
\[
 u=4L\epsilon,\quad \Delta=u/a,\quad
 v=2\epsilon+\tau\Delta,\quad q=2v/\tau .
\tag{3}
\]
It suffices that \(v\le1/2\), \(q<\delta\), and \(u+b\Delta<\kappa s_0\) when the right side is finite. This gives a concrete threshold for arbitrary compact \(\Gamma\), including disconnected or nonconvex sets. No regularity of its angular parametrization is needed.

Suppose two parameter pairs \(([H],\gamma),([G],\zeta)\) fit the same noisy observation. Their exact data differ at each clock by at most \(2\epsilon\). Conjugation by unitaries acts on Hilbert–Schmidt matrix space and has distance at most twice the projective unitary distance. Relative conjugation removes the reference evolution, so the two relative operators differ in norm by at most \(8\epsilon\). Their spectra lie in the arc \(e^{i[-2Rb,2Rb]}\). For unitaries with spectra in \(e^{i[-c,c]}\), \(0< c<\pi\), the principal-log difference is bounded by \((c/\sin c)\) times their norm difference: the resolvent identity bounds the integrand in the logarithm difference by \((x^2+2x\cos c+1)^{-1}\) times that difference, and its integral over \(x\ge0\) is \(c/\sin c\). Taking \(c=2Rb\), the principal relative logarithms are \(-i\gamma_j\operatorname{ad}_H\) and \(-i\zeta_j\operatorname{ad}_G\). Since \(\|\operatorname{ad}_K\|_{2\to2}=2\|[K]\|_{\mathrm q}\), this gives
\[
 \|\gamma_j[H]-\zeta_j[G]\|_{\mathrm q}\le u,\qquad
 \|[G]-t[H]\|_{\mathrm q}\le\Delta .
\tag{4}
\]
With \(h=\|[H]\|_{\mathrm q}\), applying the triangle inequality to the first relation in (4) yields
\[
 h\|\gamma-t\zeta\|_\infty\le u+b\Delta.
\tag{5}
\]

Duhamel's inequality after centering the scalar difference gives \(d_{\mathrm U}([e^{-i\tau G}],[e^{-i\tau tH}])\le\tau\Delta\). Thus \([e^{-i\tau H}]\) and \([e^{-i\tau tH}]\) differ by at most \(v\). The two extreme eigenvalues of \(e^{-i\tau(1-t)H}\) are each within \(v\) of one common phase, so their mutual separation is at most \(2v\). Their difference in phase is \(2\tau(1-t)h\), giving
\[
 |\sin(\tau(1-t)h)|\le v,\qquad
 \operatorname{dist}\bigl((1-t)h,(\pi/\tau)\mathbb Z\bigr)\le q .
\tag{6}
\]
The second inequality uses \(\arcsin(v)\le 2v\) on \([0,1/2]\).

For \(t\le1\), if the lattice point in (6) were at least \(\lambda_+\), then \(s=(1-t)h\ge\lambda_+-q>s_0\). This implies \(h>s_0\) and \(R(1-t)\ge s>s_0\). An empty constraint set in (2) already gives a contradiction. Otherwise equations (2) and (5) would yield \(u+b\Delta\ge h\kappa>\kappa s_0\), a contradiction. Therefore \(0\le(1-t)h\le D+q\).

### Upper and lower minimax bounds

For each nonempty approximate data fiber choose a compatible generator \([H]\) with largest quotient norm \(h\), and one of its compatible calibration vectors \(\gamma\). This choice is possible by compactness. If \(h=0\), all compatible generators vanish. Otherwise apply (4)–(6) to each compatible \([G]\) and one of its calibrations. When \(t\le1\), the approximating point \(t[H]\) on the positive ray has norm in \([\max(0,h-D-q),h]\) and is within \(\Delta\) of \([G]\). When \(t>1\), use the point \([H]\). Since \(\|[G]\|_{\mathrm q}\le h\), (4) gives \((t-1)h\le\Delta\), so this point is within \(2\Delta\). The midpoint of the common ray segment has worst-case loss at most \((D+q)/2+2\Delta\). It belongs to the parameter ball. Substitution of (3) gives the upper inequality in (1), also when the true parameter is restricted.

For \(D>0\), choose a maximizing same-ray calibration pair \(\gamma^+=\rho_\Gamma\gamma^-\) and let \(r=D/(1-1/\rho_\Gamma)\le R\). For any two-level \(S\) with eigenvalues \(+1,-1\), the pairs \((r[S],\gamma^-)\) and \(((r/\rho_\Gamma)[S],\gamma^+)\) have identical data. Their relative offset propagators agree, and their reference difference is a global phase because \(\tau D\in\pi\mathbb Z\). Lower the second amplitude by \(\alpha=\epsilon/(\tau+b)\). For all sufficiently small \(\epsilon\) it stays positive. Its data change by at most \(\epsilon\) by Duhamel, and the new distance is \(D+\alpha\). Use the first pair's exact data as the observation in both worlds. Their minimax loss is at least \((D+\alpha)/2\). When \(D=0\), use \(0\) and \(\alpha[S]\) under the same calibration, choosing \(\epsilon\) small enough that \(\alpha\le R\).

For the incommensurate restriction take \(\alpha=\epsilon/[2(\tau+b)]\). When \(D=0\) use amplitudes \(R/2\) and \(R/2-\alpha\) instead of zero. In both cases each two-level generator has positive amplitude and may be chosen diagonal with a third coordinate equal to its lower eigenvalue. Increase the third coordinate in each by arbitrarily small positive \(z,w\) whose ratios to the respective full spectral gaps are irrational. This keeps the extreme levels and the existing distance from their first two coordinates. Choose \(z,w\) so small that the new data separation is at most \(\epsilon\), using Duhamel and the \(\epsilon/2\) reserve. This gives the claimed incommensurate lower bound. Any exact ambiguity between incommensurate generators would require proportional generators whose gaps all lie on one lattice, by the exact relative logarithms and reference phase. Thus no such ambiguity is possible at \(\epsilon=0\).

### Comparison and limits

The preceding work proves the exact lattice staircase, an affine-calibration upper bound, and fixed-dimension compactness convergence at small positive matrix noise. Here approximate proportionality plus separation from the next lattice level gives a linear, dimension-independent excess even under arbitrary compact calibration. Li–Lee–Bresler treat identifiability up to transformation groups in general bilinear inverse problems, and Falaggis–Towers–Towers treat scalar multiwavelength phase arithmetic and measurement error. The present claim combines these classical mechanisms for full projective unitary data. It concerns deterministic reconstruction error. The exact linear coefficient, larger-noise minimax curve, and measurement query complexity remain unspecified. [Li–Lee–Bresler](https://arxiv.org/abs/1501.06120) [Falaggis–Towers–Towers](https://wrap.warwick.ac.uk/id/eprint/97977/7/WRAP-algebraic-solution-multi-wavelength-interferometry-Towers-2014.pdf)

## Appendix D. Exact nonwrapping qubit constant

This appendix assumes \(R>0\). If \(R=0\), the parameter space is a singleton and the minimax error is exactly zero for every observation-error level; the positive-radius coefficient formula below is not asserted at zero radius.

Let $H=h\cdot\sigma$ modulo scalars, where $h\in\mathbb R^3$, $\|h\|\le R$, and $\sigma$ are the Pauli matrices. The quotient operator norm of a difference is its Euclidean norm. Clock $j$ measures the full projective unitary at a time $t_j>0$, with deterministic error at most $\epsilon$ in
\[
 d_{\rm U}([U],[V])=\min_{|z|=1}\|U-zV\|_{\rm op}.
\]
Some times are known, including at least one exact reference. Other times range independently in given compact nondegenerate intervals. Let $t_0$ be the largest known time and $t_*$ the maximum of $t_0$ and the lower endpoints of the uncertain intervals. Assume that $Rt<\pi/2$ for every possible time. Denote by $E(\epsilon)$ the deterministic minimax error of recovering $h$ in Euclidean norm.

**Result.**
\[
 \lim_{\epsilon\downarrow0}\frac{E(\epsilon)}{\epsilon}
 =
 \left[\frac1{t_0^2}+
   \left(1-\frac{\sin^2(t_0 R)}{t_0^2R^2}\right)
               \frac{R^2}{\sin^2(t_*R)}\right]^{1/2}.
 \tag{1}
\]
When all times are known, this reduces to $R/\sin(t_0R)$. Each genuinely uncertain clock can improve the angular part of the estimate but its radial change can be absorbed locally by its time uncertainty. This explains the different roles of $t_0$ and $t_*$ in (1).

### Quaternion coordinates

The traceless qubit model has an $\mathrm{SU}(2)$ lift with quaternion
\[
 q_t(h)=(\cos(t\|h\|),\sin(t\|h\|)\,h/\|h\|),
\]
with $(1,0)$ at zero and a harmless common sign convention for the spatial coordinates. If two unitary lifts are at quaternion angle $\theta$, the eigenvalues of their relative unitary are $e^{\pm i\theta}$ and the projective chord distance is $2\sin(\min\{\theta,\pi-\theta\}/2)$. This follows by choosing the midpoint of the shorter arc between the two eigenvalues as the common phase. Thus for nearby observations, the lift with positive scalar coordinate is unique and the distance is Euclidean chord distance of these quaternion representatives. The assumption on $Rt$ gives a uniform margin from the equator. All compatible observations at sufficiently small $\epsilon$ can be treated in this chart.

At $h=r u$ with $\|u\|=1$, the squared derivative of $q_t$ in direction $z u+x$, $x\perp u$, is
\[
  t^2 z^2+b_t(r)^2\|x\|^2,\qquad
  b_t(r)=\sin(tr)/r .
 \tag{2}
\]
The derivative in the clock time is radial in the same two-dimensional plane as the derivative in $z$. Formula (2) extends at $r=0$ with $b_t(0)=t$.

### Upper bound for arbitrary feasible noisy data

Invert the observation at $t_0$ in the positive lift to obtain $h_0=r_0u_0$, without yet projecting to the parameter ball. Since the reference chart has a smooth inverse with uniformly bounded derivative on the relevant compact region, $\|h-h_0\|=O(\epsilon)$ uniformly. For $r_0$ bounded below away from zero, put $h=h_0+z u_0+x$, $x\perp u_0$. Equation (2) gives
\[
 t_0^2 z^2+b_{t_0}(r_0)^2\|x\|^2
      \le\epsilon^2+O(\epsilon^3).
 \tag{3}
\]
Take the observation whose guaranteed time is $t_*$ and let $u_1$ be the direction of its quaternion's spatial part. Put $x_1=r_0 P_{u_0^\perp}u_1$. Its actual time $t$ may vary, but $t\ge t_*$. Both $u_1$ and $h/\|h\|$ differ from $u_0$ by $O(\epsilon)$, since their spatial quaternion lengths are bounded below. Project their quaternion spatial difference onto $u_0^\perp$. Replacing either spatial length by the true length $\sin(t\|h\|)$ changes this projected difference by $O(\epsilon^2)$, since the corresponding direction projects with norm $O(\epsilon)$. Replacing $\|h\|$ by $r_0$ in its role as scale for the direction makes another $O(\epsilon^2)$ error. Since the sine is increasing throughout the allowed phases, this gives
\[
 \|x-x_1\|\le \frac{r_0}{\sin(t_*r_0)}\epsilon+O(\epsilon^2).
 \tag{4}
\]
When the selected clock is $t_0$ itself, $u_1=u_0$ and the same relation follows directly from projecting that quaternion difference.

Set $a_0=b_{t_0}(r_0)^2/t_0^2$ and forecast $h_0+(1-a_0)x_1$. Divide (3) by $t_0^2$, add $(1-a_0)$ times the square of (4), and complete the square:
\[
 z^2+\|x-(1-a_0)x_1\|^2
 \le \epsilon^2\left[t_0^{-2}
      +(1-a_0)\frac{r_0^2}{\sin^2(t_*r_0)}\right]+O(\epsilon^3).
\]
The omitted term on the left is $a_0(1-a_0)\|x_1\|^2\ge0$. Projecting the forecast onto the Euclidean radius-$R$ ball can only improve it. The bracket is increasing in $r_0$ on the positive nonwrapping range, because both $r_0/\sin(t_*r_0)$ and $1-(\sin(t_0r_0)/(t_0r_0))^2$ are increasing. Since $r_0\le R+O(\epsilon)$, this proves the required upper constant away from zero. For $r_0$ below a fixed small cutoff, use the reference estimate alone. The inverse derivative there is arbitrarily close to $1/t_0$ as the cutoff decreases, and the proposed coefficient at $R>0$ is strictly larger than $1/t_0$. This completes the uniform upper bound.

### Matching lower bound

Fix $0< r< R$ and an interior time $t_j$ in each uncertain interval. Let $\widehat t$ be the largest of all times at this base point. Choose perpendicular directions $u,x$ with $\|u\|=1$ and
\[
 \|x\|=\frac r{\sin(\widehat t r)},\qquad
 z=t_0^{-1}\sqrt{1-\frac{\sin^2(t_0r)}{\sin^2(\widehat t r)}} .
\]
For any fixed $\lambda<1$ use the two alternatives $h_\pm=r u\pm\lambda\epsilon(zu+x)$. In each uncertain clock, take
$t_{j,\pm}=t_j\mp\lambda\epsilon\, t_j z/r$; they remain in their intervals at small error. The first-order radial change cancels on all uncertain clocks. Their angular quaternion changes have norm at most $\lambda\epsilon$ by the definition of $\widehat t$. Exact clocks have derivative norm at most that for $t_0$ by (2) and monotonicity of the sine and time; the latter is exactly one in the chosen direction. Hence the clean observations at $r u$ and times $t_j$ fit both alternatives for all sufficiently small $\epsilon$. Their half-distance is $\lambda\epsilon\sqrt{z^2+\|x\|^2}$, which lower bounds the minimax error. Send $\lambda$ to one, $r$ to $R$, and all the interior times down to their corresponding lower endpoints. Then $\widehat t$ tends to $t_*$. This proves (1).

### Comparison and limitation

The previous dimension-uniform linear bounds control arbitrary compact calibration sets near a lattice staircase, with constants that do not give a minimax limit. The result here computes that limit exactly for a nonwrapping qubit and independent interval uncertainties. The Euclidean ball geometry, two radial–angular constraints and their quadratic completion are used in the exact coefficient proof. Coupled calibration sets, higher dimensions, and alias plateaus outside the nonwrapping regime remain distinct questions.

- K. Falaggis, D. P. Towers and C. E. Towers, *Algebraic solution for phase unwrapping problems in multiwavelength interferometry*. [Public author text](https://wrap.warwick.ac.uk/id/eprint/97977/7/WRAP-algebraic-solution-multi-wavelength-interferometry-Towers-2014.pdf)
- Y. Li, K. Lee and Y. Bresler, *Identifiability in bilinear inverse problems with applications to subspace or sparsity-constrained blind gain and phase calibration*. [Author text](https://arxiv.org/abs/1501.06120)
