# Exact body-centered recovery prefactors and finite Jensen certification for lattice Gaussian and Poisson laws

Research manuscript, 28 November 2026. This manuscript has not undergone external peer review. It presents written mathematical proofs and explicitly identified finite computations; no proof-assistant formalization is claimed.

## Main results and reading guide

We first address exact recovery and Jensen certification in two general settings. For lattice Gaussian convolutions, we match the global eventual exact convex-extension recovery scale on the open class of precision matrices for which real spanning occurs strictly before lattice generation. If these energies are alpha(Q)< gamma(Q), then the ordinary and strong recovery thresholds are both Theta_Q(beta exp(gamma(Q) beta)); the previous general upper bound is shown to have the necessary order, including its factor beta. The proof treats every character of a finite quotient, with explicit families of arbitrary cyclic quotient order. A vanishing total-variation distance to the whole strong-extension class can still coexist with an exact Jensen failure at smaller orders beta^r exp(gamma beta), 0< r<1.

Second, a new finite-degree truncation resolves the infinite comparison domain for each fixed center of an arbitrary finite rational homogeneous Poisson coefficient law. For m columns and center degree r, all Jensen comparisons reduce exactly to degrees below 3m(r+1). A rational-arithmetic decision procedure terminates, with polynomial complexity in the numerical degree for fixed configuration, and an explicit K5 interior certificate is completed over the entire infinite support by an analytic tail bound.

Part XVIII supplies a sharp log-beta midpoint window and explicit lower constants for weighted body-centered lattices. Part XX then proves the exact first global recovery prefactor D/A for this family when the weights are fixed and D=gamma-max_i a_i>0, with gamma=sum_i a_i/4 and A=2^{d+1}. The general strict-gap class of Part XVII still has a matched recovery order; its exact global prefactor is not identified. The midpoint window in Part XVIII is not by itself a global sufficiency criterion: Part XX supplies a separate all-space proof. The global log(beta) correction and the full global critical window remain open. The finite comparison domain at a fixed Poisson center remains an exact certification result, without a universal K5 conclusion.

Parts XVII--XIX contain the general recovery, midpoint-window, and finite-certification results. Part XX, placed after the supporting developments, proves the exact first global prefactor for the fixed-weight body-centered family. Its lower bound is Theorem BC in Part XVIII, and its upper construction uses the quantitative theorem GU in Part XI. The dependencies of the other principal results on GU, the finite-support local-limit lemma RA.1 in Part XIV, and the all-line K5 inequality in Part XIII remain explicit. Parts I--XVI contain the complete supporting proofs, counterexamples, and limitations. Part labels and local equation numbers are retained throughout.

All twenty parts are included in full. The principal developments are presented first, their supporting results follow, and the full proof of the body-centered first-prefactor theorem appears in Part XX. Theorem and equation numbers, and symbols such as a_*, are local to their named part. Cross-part references identify the applicable part. A result used from a preceding part is not counted again as a new contribution.

| Location | Mathematical content | Dependencies and precise remaining scope |
|---|---|---|
| XVII | Matched global eventual recovery under the strict gap between real spanning and lattice generation; separation of approximation from exact membership | Uses GU from XI and RA.1 from XIV; supplies the recovery order for the general class, not its exact prefactor |
| XVIII | Weighted body-centered midpoint sign window and matching recovery order | Uses GU; the specified midpoint becoming positive is not a global sufficient condition |
| XIX | Finite degree reduction and exact decision at each fixed homogeneous Poisson center; one complete K5 interior certificate | Uses the all-line K5 result from XIII; the coefficient object is known in A-hypergeometric theory, and no universal K5 conclusion is asserted |
| XIV--XVI | All-rank noncritical shape approximation, exact activation barrier, and a conditional sharp-exponent certificate | Uses VII--VIII and XI--XIII; approximation does not imply finite-order exact recovery |
| XI--XIII | Quantitative global upper recovery, computable geometric bounds, and the unresolved K5 coefficient geometry | Includes the full GU and critical-transfer proofs; the original recovery exponent remains between one half and three quarters |
| VII--X | Finite-quotient shape distance, all schedules, activated lattices, moving-tilt obstruction, and an exact finite certificate | Extends I--VI; each part states its rank, phase, and center restrictions |
| I--VI | Common-precision closure and higher-order failure, finite-temperature criteria, univariate curvature and exact aggregation, sharp central envelopes, and parity-modulated approximation | Complete foundational proofs and source comparisons; all finite-parameter and joint-limit scopes remain explicit |
| XX | Exact first global recovery prefactor D/A for the fixed-weight body-centered family with D>0 | Uses the BC lower bound from XVIII and GU above a bounded relative order interval; proves all-site sufficiency within that interval; does not determine the global log(beta) term or the original K5 exponent |

The all-rank extension in XIV supplements the rank restriction stated in VIII. The general strict-gap theorem in XVII matches the order of the upper bound in XI. Part XX strengthens the body-centered specialization at its first global prefactor by an additional full-space argument. These results do not remove the unresolved K5 problem for the original five-dimensional form.


The original five-dimensional form has alpha=gamma=3/4 and is outside the new strict-gap theorem. Its global recovery exponent remains bracketed by 1/2 and 3/4, and full Jensen for every K5 center remains open. Neither the new pointwise decision algorithm nor its successful finite/infinite certificate is a proof of that universal statement. Existing Fourier, lattice, convex-duality and log-concavity methods receive their prior attribution; the source discussions record the limits of access to the literature.

---

## Part XVII. General strict-gap global recovery

*Global exact recovery when real spanning precedes lattice generation*

The results below use the quantitative upper theorem GU in Part XI, whose proof is included in full. They do not settle the original five-dimensional K5 example, for which the two geometric thresholds in this part coincide.

### 1. Definitions and results

Fix a positive-definite quadratic form Q on R^d and set

    p_beta,b(x) = exp(-beta Q[x-b])/Z_beta,b,   x in Z^d.

All temperatures below satisfy beta >= 1. Define two attained positive thresholds:

    alpha(Q) = min{r : span_R{x : Q[x] <= r} = R^d},
    gamma(Q) = min{r : span_Z{x : Q[x] <= r} = Z^d}.

Coercivity makes each bounded sublevel finite, so both minima exist. Necessarily alpha <= gamma. For C equal either to positive convex-extensible probability laws or to positive laws admitting a finite integrable strongly convex negative-log extension, define

    N_C(beta;Q) = min{N in N : p_beta,0^{*n} belongs to C for every n >= N}.

The common-center parameter does not change this definition: multiplying the summand law by an exponential affine function multiplies its convolution by an exponential affine function, and preserves every Jensen ratio and both extension properties. No monotonicity in the individual convolution order is assumed in this definition.

Assume henceforth that

    alpha(Q) < gamma(Q).                                      (SG.1)

Write alpha=alpha(Q), gamma=gamma(Q), and put

    L = span_Z{x : Q[x] < gamma},       G = Z^d/L.

This is a proper full-rank sublattice. The finite abelian group G is nontrivial. For each nontrivial character chi of G set

    a_chi = sum_{Q[x]=gamma} (1 - Re chi([x])),
    a_*   = min_{chi != 1} a_chi.                              (SG.2)

Every a_chi is strictly positive: the points of energy at most gamma generate the entire lattice, while chi is trivial on L. Pairing x with -x also shows that the corresponding complex sum is real.

**Theorem SG (matched global recovery scale).** For every fixed Q satisfying (SG.1), both recovery thresholds are finite and satisfy

    0 < (gamma-alpha)/a_*
       <= liminf_{beta->infinity} N_C(beta;Q)/(beta exp(gamma beta))
       <= limsup_{beta->infinity} N_C(beta;Q)/(beta exp(gamma beta))
       < infinity.                                           (SG.3)

Consequently

    N_C(beta;Q) = Theta_Q(beta exp(gamma(Q) beta)).              (SG.4)

The upper bound in (SG.3) is the retained theorem GU, not a new estimate. The new lower bound proves that both its exponential scale and its extra factor beta are necessary on this entire class. It excludes convex extensibility, not merely one proposed Gaussian interpolation.

**Theorem SD (approximation and exact membership separate).** Under the same hypotheses, fix 0< r<1 and let

    n_beta = floor(beta^r exp(gamma beta)).

At center zero there are positive strongly convex-extensible discrete Gaussian laws g_beta such that

    TV(p_beta,0^{*n_beta}, g_beta) -> 0.                        (SG.5)

Nevertheless, for all sufficiently large beta, p_beta,b^{*n_beta} fails a strict lattice midpoint inequality for every common center b. Thus even approximation to the entire strong-extension class does not supply exact membership, and the failure here occurs in a regime whose scale is smaller than the matched global recovery scale by beta^(1-r).

The shape-distance statements of Parts VII--VIII and XIV are used here as preceding results, not as additional contributions of this part. The new assertions concern their separation from a *matching global exact recovery scale* under (SG.1).

### 2. A uniform two-scale Fourier lemma

Only the zero-centered symmetric Gaussian is needed for the lower bound. Set

    phi_beta(theta)=sum_x p_beta,0(x) exp(i theta dot x),
    Sigma_beta=sum_x p_beta,0(x) x x^T.

The function phi_beta is real and even. Since p_beta,0(0)->1, phi_beta is positive on the entire torus for all sufficiently large beta. Let Gamma be the finite annihilator of L in R^d/(2 pi Z^d), identified with the character group of G. For t_chi in Gamma put

    rho_chi,beta = phi_beta(t_chi).

Choose one sufficiently small fixed Euclidean ball U around zero so that its translates by Gamma on the torus are disjoint. Integrals across a torus boundary are read in local periodic coordinates.

**Lemma SG.1 (central and alias masses).** Let beta->infinity and let n=n_beta satisfy

    n exp(-gamma beta) -> infinity,
    n exp(-gamma beta) <= C beta.                             (SG.6)

For each fixed finite F subset Z^d there is a positive number A_beta,n, independent of x, such that uniformly for x in F,

    p_beta,0^{*n}(x)/A_beta,n
       = 1 + sum_{chi != 1} rho_chi,beta^n conjugate(chi([x]))
           + O(1/M) + o(epsilon_beta),                        (SG.7)

where

    M=n exp(-alpha beta),
    epsilon_beta=max_{chi != 1} rho_chi,beta^n.

The o term is relative to epsilon_beta; it is not merely an unspecified local-limit o(1). Moreover, for some eta>0 depending only on Q,

    rho_chi,beta=1-a_chi exp(-gamma beta)
                     +O(exp(-(gamma+eta) beta)),              (SG.8)

and

    A_beta,n=(2 pi)^(-d/2) det(n Sigma_beta)^(-1/2)(1+o(1)).   (SG.9)

The constants in O(1/M) may depend on Q and F. This lemma is a local statement at bounded lattice locations; global exact recovery will use GU separately.

#### Proof: moment and torus estimates

Select finitely many real-spanning vectors of energy at most alpha. Their masses and their negatives imply

    c exp(-alpha beta) I <= Sigma_beta <= C I.                 (SG.10)

For every fixed nonnegative integer k and every v in R^d,

    E[|X|^k (v dot X)^2] <= C_k v^T Sigma_beta v.              (SG.11)

Indeed, inside a sufficiently large fixed ball use |X|^k <= R^k. Outside that ball, coercivity supplies Q[x]>=alpha+c|x|^2; the remaining sum is at most C exp(-alpha beta)|v|^2, which is bounded by the right side of (SG.11). Normalizing constants are bounded above and below. In particular

    E[(theta dot X)^4] <= C |theta|^2 theta^T Sigma_beta theta.

Shrinking U if necessary, Taylor's formula and this inequality give throughout U

    c theta^T Sigma_beta theta <= 1-phi_beta(theta)
                                  <= C theta^T Sigma_beta theta,
    phi_beta(theta)^n <= exp(-c n theta^T Sigma_beta theta).   (SG.12)

A fixed finite subset of {Q[x]< gamma} generates L. If alpha_L is the largest energy in that subset, then alpha_L< gamma. On the compact complement of the translates of U, at least one generator has its phase bounded away from 1. Therefore

    0 < phi_beta(theta)^n <= exp(-c n exp(-alpha_L beta)).     (SG.13)

The right side is superexponentially small in beta under (SG.6). After division by (SG.9), it is o(epsilon_beta/M). To see that no hidden small denominator is used, det(n Sigma_beta)^(1/2)<=C n^(d/2), log n=gamma beta+O(log beta), and (SG.8) implies epsilon_beta>=exp(-C' beta).

The states outside L all have Q[x]>=gamma. Their moments of every fixed order are O(exp(-gamma beta)): factor out the least energy, then use the Gaussian sum at beta=1. The next distinct energy above gamma is separated by a positive gap. Together with Z_beta=1+O(exp(-q_min beta)), q_min=min_{x!=0}Q[x]>0, this proves (SG.8).

#### Proof: central integral and bounded-location error

Define

    A_beta,n=(2 pi)^(-d) integral_U phi_beta(theta)^n dtheta.

It is positive. With z=sqrt(n) Sigma_beta^(1/2) theta, Taylor expansion, (SG.10)--(SG.12), and dominated convergence give (SG.9). Explicitly, the fourth-order exponent remainder on bounded z sets is at most C|z|^4/M, and the transformed domains exhaust R^d. The Gaussian bound in (SG.12) controls their complement.

Since the central integrand and U are even, its sine term vanishes. For x in any fixed F,

    | integral_U phi_beta(theta)^n (exp(-i theta dot x)-1)dtheta |
       <= C_F integral_U |theta|^2 phi_beta(theta)^n dtheta
       <= C_F A_beta,n/M.                                   (SG.14)

Thus the central contribution varies by O(1/M) across F. No order-one local-limit error is substituted for this crucial second-order estimate.

#### Proof: comparison at every alias

For a fixed chi define

    D_chi(theta)=phi_beta(t_chi+theta)
                             -rho_chi,beta phi_beta(theta).

D_chi(0)=0. The contributions from L cancel up to the normalizing multiple, and the outside-L moment bounds give

    |D_chi(theta)| <= C exp(-gamma beta)|theta|,
    |D_chi(theta)-D_chi'(0)theta|
                                 <= C exp(-gamma beta)|theta|^2.

All constants can be uniform over the finitely many characters. A non-real character can have a nonzero first derivative at its alias; that derivative is not discarded. On the scale theta=Sigma_beta^(-1/2)z/sqrt(n),

    n |D_chi(theta)| <= C (n exp(-gamma beta))/sqrt(M) |z|
                     <= C beta/sqrt(M) |z| -> 0              (SG.15)

on every bounded z set. The rho factors tend to 1. Also (SG.12), the second derivative bound and completion of the square show

    [phi_beta(t_chi+theta)/rho_chi,beta]^n
       <= exp(-c n theta^T Sigma_beta theta
                         + C n exp(-gamma beta)|theta|)
       <= exp(o(1)) exp(-c'|z-z_beta|^2),                     (SG.16)

where |z_beta|=O(beta/sqrt(M))->0. This estimate holds on the fixed U after reducing its radius once; the outside-L quadratic error is absorbed by (SG.10). It supplies an integrable dominating function in z. The factor exp(-i theta dot x) tends to 1 uniformly on bounded z sets for fixed F. Consequently the alias integral equals

    (2 pi)^(-d) integral_{t_chi+U}
        phi_beta(theta)^n exp(-i theta dot x)dtheta
       = A_beta,n rho_chi,beta^n conjugate(chi([x]))(1+o(1)),  (SG.17)

uniformly on F. The error is in complex modulus, so it remains valid when characters are paired to obtain a real sum. Summing (SG.17), (SG.14) and the negligible complement (SG.13) proves (SG.7). QED.

### 3. A nonconstant finite-group profile must violate a midpoint

**Lemma SG.2.** Let h be a nonconstant real function on a finite abelian group G. Then there exist g,u in G such that

    2h(g)-h(g-u)-h(g+u) < 0.                                (SG.18)

Proof. Otherwise fix any u and sum its nonnegative second differences over g. The sum is zero by translation, so every second difference is zero. Along each finite u-cycle h is affine and periodic, hence constant. This holds for every u, so h is constant on G, a contradiction. Choose integer representatives for g and u when G=Z^d/L. The three representatives g-u,g,g+u need not lie in a prescribed fundamental domain; they are nevertheless fixed lattice locations, and the function values depend only on their cosets. QED.

### 4. Proof of the global scale theorem

Fix

    0 < c < (gamma-alpha)/a_*,
    n=floor(c beta exp(gamma beta)).

Let J={chi!=1 : a_chi=a_*}. Expansion (SG.8) yields

    epsilon_beta=exp(-c a_* beta+o(1)),
    sum_{chi!=1}rho_chi,beta^n conjugate(chi(g))
                 = epsilon_beta h(g)+o(epsilon_beta),
    h(g)=sum_{chi in J}conjugate(chi(g)).                     (SG.19)

The set J is closed under conjugation. Thus h is real. It is nonconstant, since it has nonzero Fourier coefficient 1 at each character in the nonempty set J and has zero constant coefficient. Further,

    1/M=O(beta^(-1) exp(-(gamma-alpha)beta))
                                      =o(epsilon_beta).     (SG.20)

Choose g,u using Lemma SG.2 and use Lemma SG.1 on their three fixed integer representatives. Taylor expansion of log(1+epsilon h+o(epsilon)) gives

    log[p^{*n}(g)^2/(p^{*n}(g-u)p^{*n}(g+u))]
      =epsilon_beta[2h(g)-h(g-u)-h(g+u)]+o(epsilon_beta)<0.

This excludes a convex negative-log extension. Exponential tilting transfers the same strict ratio to every common center b. Since failure occurs at this n, the definition of the eventual threshold gives N_C(beta;Q)>n. This holds for every fixed c below (gamma-alpha)/a_*, proving the liminf in (SG.3).

The retained theorem GU proves that all integers

    n >= C_Q(beta+1)exp(gamma beta)

admit a globally strongly convex extension. It applies to every Q and every common center. Combining it with the lower bound proves (SG.3)--(SG.4) for both classes. The proof does not claim that the displayed lower constant is the exact global asymptotic constant. QED.

### 5. Proof of the approximation/exactness separation

Use n=floor(beta^r exp(gamma beta)), 0< r<1. The same proof of Lemma SG.1 applies. Now

    epsilon_beta=exp(-a_* beta^r+o(1)),
    1/M=O(beta^(-r)exp(-(gamma-alpha)beta))=o(epsilon_beta).

The finite-group argument again supplies a strict midpoint violation at all sufficiently large beta, at every common center.

Here is a separate total-variation argument for center zero. Let S={x:Q[x]< gamma}. It is a fixed symmetric finite set containing zero and generating L. Condition a sample on S and denote its covariance by Sigma_S,beta. Its least atom is at least c exp(-alpha_S beta), where alpha_S=max_{x in S}Q[x]< gamma. The finite-support local-limit lemma RA.1 in Part XIV applies uniformly to n-k active samples for 0<=k<=beta^(r+1), because

    (n-k) min_{x in S}P(X=x|X in S)/log(n+1) -> infinity.

The number K of inactive samples has expectation O(beta^r), so K<=beta^(r+1) with probability tending to one. States of energy strictly above gamma occur in the whole sample with probability o(1), using their fixed energy gap and a Gaussian tail bound. Thus all inactive displacements have total length at most C beta^(r+1) on an event of probability tending to one. Their components within L, their changes of the sample number, and their differences between any fixed coset representatives are negligible relative to the least Gaussian standard deviation, which is at least c sqrt(n exp(-alpha beta)).

In more detail, the conditional Gaussian on L for n-k active samples differs in TV from the one with covariance n Sigma_S,beta by o(1) uniformly in k<=beta^(r+1). If the inactive sum is y and [y]=g, translating that Gaussian by y puts it on y+L. Compare it only with the ambient Gaussian conditioned on this same coset g+L; their centers differ by a vector of length at most C beta^(r+1), so their TV distance is o(1). No TV closeness between laws supported on different cosets is asserted. These claims follow by changing variables in the Gaussian density and summing over lattice cubes; the least covariance eigenvalue tends to infinity exponentially and the displacement is polynomial. Poisson summation, or the same cube comparison, makes every coset normalization equal to 1/|G|+o(1) for the ambient Gaussian.

Consequently the full convolution is within o(1) in TV of the mixture of conditional ambient Gaussians on the cosets of L, with the *exact* quotient weights P([X_1+...+X_n]=g). Those weights tend to uniform, because their nontrivial Fourier coefficients are rho_chi,beta^n=exp(-a_chi beta^r+o(1))->0. The mixture therefore approaches the ambient discrete Gaussian with covariance n Sigma_S,beta. This is a strictly positive strongly convex-extensible law. It proves (SG.5), independently of the pointwise argument excluding exact membership. QED.

### 6. The hypothesis is open and nonempty in every dimension at least five

The strict threshold gap is stable under sufficiently small perturbations of Q. Indeed, if

    (1-epsilon)Q <= Q' <= (1+epsilon)Q,
    (1+epsilon)alpha < (1-epsilon)gamma,

the vectors of original energy at most alpha still span R^d at Q'-energy at most (1+epsilon)alpha, while every vector outside the fixed proper subgroup L has Q'-energy at least (1-epsilon)gamma. No set below the latter energy can generate Z^d. Hence alpha(Q')< gamma(Q'). This is openness in the full cone of positive-definite matrices, not just within a diagonal slice.

For an explicit family work first on the body-centered lattice

    Lambda_d=Z^d union (Z+1/2)^d,
    Q_a[y]=sum_{i=1}^d a_i y_i^2,   a_i>0,
    gamma=sum_i a_i/4 > alpha=max_i a_i.                     (SG.21)

The group is a lattice: addition of two half-integer vectors is integral. The basis (e_1,...,e_{d-1},(1/2,...,1/2)) identifies it with Z^d and turns Q_a into a positive-definite precision matrix in the original model.

Before energy gamma all available vectors are integral. The coordinate vectors, of energies a_i< gamma, span and generate the integral sublattice. Any vector with a nonzero i-th coordinate has energy at least a_i if it is integral. Every half-integer vector has energy at least gamma. Thus alpha(Q_a)=max_i a_i, gamma(Q_a)=sum_i a_i/4, and G is the group of order two. Exactly 2^d half-integer vectors have energy gamma, one for every sign vector with coordinates +/-1/2. Its unique nontrivial character is -1 on each of them, giving

    a_*=2^(d+1),
    liminf N_C(beta;Q_a)/(beta exp(gamma beta))
                         >= (gamma-max_i a_i)/2^(d+1)>0.    (SG.22)

Condition (SG.21) has a nonempty open parameter set for every d>=5: take all a_i=1, for which gamma=d/4>1. The global recovery scale is therefore matched on a nonempty open set of genuinely multivariate precision matrices in every such dimension. An accompanying body-centered analysis refines a fixed midpoint's transition to its log beta window; that sharper local sign change is not automatically the final global recovery constant.

#### Non-parity quotients of arbitrarily large order

The finite-group part is not redundant with the two-mode body-centered calculation. Fix any integer q>=3 and d>q^2, and work on

    Lambda_d,q=Z^d+Z v,      v=(1/q,...,1/q),      Q[y]=|y|^2.

The basis (e_1,...,e_{d-1},v) identifies this lattice with Z^d; the missing coordinate vector is e_d=qv-sum_{i< d}e_i. In the coset k v+Z^d, the minimum energy is d times the squared distance of k/q to the nearest integer. Among nonintegral cosets it is gamma=d/q^2>1, attained only by v and -v, because q>=3 makes each nearest representative unique for those two cosets. The coordinate vectors have energy one, so alpha=1, L=Z^d in these physical coordinates, and G is cyclic of order q. The two critical jumps generate it. For its j-th character,

    a_j=2(1-cos(2 pi j/q)),
    a_*=2(1-cos(2 pi/q)).

Theorem SG therefore gives, for each fixed q and d as above,

    N_C(beta;Q)=Theta(beta exp(d beta/q^2)),
    liminf N_C(beta;Q)/(beta exp(d beta/q^2))
        >= (d/q^2-1)/(2(1-cos(2 pi/q))).

These are applications of SG, not separate new mechanisms or uniform-in-q bounds. They explicitly exercise non-real conjugate characters and finite quotients of unbounded order. The open-perturbation argument above applies at each of these fixed precision forms.

### 7. Relation to the supporting results and prior mechanisms

The original five-dimensional example has alpha=gamma=3/4. It is expressly excluded by (SG.1); its exact recovery exponent remains in [1/2,3/4], and the K5 full-Jensen question remains open. Theorem SG is not a solution of that different regime.

Parts XI, VII--VIII, and V already establish GU, activated-subgroup approximation, finite-group mixing, and a two-resonance local curvature transition for another center and scale. The new result is the matching *global eventual* recovery theorem under a checkable open geometric condition, including necessity of GU's factor beta, and its strict separation from vanishing whole-class approximation. The argument for necessity uses a nonconstant profile on an arbitrary finite quotient; it is not restricted to parity.

Fourier inversion, alias expansions, lattice-generation thresholds, Gaussian moment estimates, and periodic second-difference arguments are established ingredients. Odlyzko--Richmond (AOP 1985, DOI 10.1214/aop/1176993082) proves fixed-law one-dimensional eventual log-concavity. Dolgopyat--Hafouta (SPA 2022, DOI 10.1016/j.spa.2022.07.001) develops Edgeworth expansions with nonzero resonances and logarithmic aperiodicity conditions in its stated one-dimensional bounded-variable setting. Neither the logarithm nor resonant Fourier analysis is claimed as a new method here. The asserted increment is the precise all-space recovery conclusion for the present low-temperature multivariate Gaussian class. The source comparisons are limited to the versions and materials explicitly identified in the bibliographic discussions.

The conclusions here rely on the written proofs above; no external peer review or formal verification is claimed.


---

## Part XVIII. Body-centered sharp midpoint windows

*A sharp recovery order and a central sign window on body-centered lattices*

This part specializes the recovery analysis to body-centered lattices and gives an explicit central sign window. Its dependence on the general upper bound is stated below.

### 1. The new statement

The retained quantitative global-recovery theorem GU proves, for every fixed
positive-definite form, an upper bound of the form

\[
 N_{\mathrm{rec},Q}(\beta)\le C_Q(\beta+1)
                       e^{R_{\mathrm{gen}}(Q)\beta}.
 \tag{BC.1}
\]

Here recovery means exact finite strong convex extensibility of the negative
logarithm, at every subsequent convolution order and every common Gaussian
center. It is stronger than a vanishing approximation distance.

This note proves that both the exponential factor and the additional linear
factor in (BC.1) are necessary on an open family of diagonal quadratic forms
on a fixed lattice in every dimension at least five. It also identifies the
complete transition window for one explicit central midpoint inequality. It
does not claim that this one inequality characterizes global recovery.

Let

\[
 \Lambda_d=\mathbb Z^d\ \cup\ (\mathbb Z+\tfrac12)^d,
 \qquad Q_a[y]=\sum_{i=1}^d a_i y_i^2,
 \qquad a_i>0.
 \tag{BC.2}
\]

Write

\[
 \gamma=\frac14\sum_i a_i,
 \quad a_* = \max_i a_i,
 \quad D=\gamma-a_*,
 \quad m=\#\{i:a_i=a_*\},
 \quad A=2^{d+1}.
 \tag{BC.3}
\]

The hypothesis throughout is

\[
                         D>0.                  \tag{BC.4}
\]

It is nonempty precisely when such weights are possible in dimension
\(d\ge5\); in each such dimension it is an open cone in the positive weight
parameters. No uniformity as weights approach its boundary or as maximal
weights coalesce is asserted.

Let

\[
 p_{\beta,b}(y)=Z_{\beta,b}^{-1}
                     e^{-\beta Q_a[y-b]},\qquad y\in\Lambda_d,
 \tag{BC.5}
\]

and set \(f_{\beta,n}=p_{\beta,0}^{*n}\). Put
\(w=(1/2,\ldots,1/2)\in\Lambda_d\), so \(2w\in\mathbb Z^d\), and define
the exact log midpoint ratio

\[
 \mathcal M_{\beta,n}
       =\log\frac{f_{\beta,n}(w)^2}
                    {f_{\beta,n}(0)f_{\beta,n}(2w)}.
 \tag{BC.6}
\]

Positive convex-extensible mass functions must have
\(\mathcal M_{\beta,n}\ge0\). A strict negative value rules out every
convex extension, not just a selected smooth interpolation.

**Theorem BC (sharp order and midpoint window).** Under (BC.4), the following
statements hold.

1. The lattice-generation energy of \(Q_a\) on \(\Lambda_d\) is exactly
   \(\gamma\).
2. If \(\beta\to\infty\), \(n\in\mathbb N\), and
   \[
       A n e^{-\gamma\beta}-D\beta-\log\beta\longrightarrow s
                       \quad\text{in }\mathbb R,
       \tag{BC.7}
   \]
   then, with \(V_*=2n e^{-a_*\beta}\),
   \[
       V_*\mathcal M_{\beta,n}
         \longrightarrow
           \frac m4-\frac{8D}{A}e^{-s}.
       \tag{BC.8}
   \]
   In particular the displayed midpoint inequality is strictly violated for
   all sufficiently large \(\beta\) when
   \[
       s< s_*:=\log\frac{32D}{Am},                  \tag{BC.9}
   \]
   and strictly satisfied at these three points when \(s>s_*\).
   No conclusion is made at \(s=s_*\) without finer terms.
3. If \(N_{\mathrm{rec},a}(\beta)\) is the eventual exact strongly
   convex-extensible recovery threshold, then
   \[
   \liminf_{\beta\to\infty}
       \left[A e^{-\gamma\beta}N_{\mathrm{rec},a}(\beta)
                         -D\beta-\log\beta\right]\ge s_*.
       \tag{BC.10}
   \]
   In conjunction with the retained GU theorem,
   \[
          N_{\mathrm{rec},a}(\beta)
                       =\Theta_a(\beta e^{\gamma\beta}).
       \tag{BC.11}
   \]
   Thus a bound \(C_a e^{\gamma\beta}\), with no unbounded prefactor,
   is impossible even on this family.

For equal weights \(a_i=1\), this says \(\gamma=d/4\), \(D=d/4-1\),
\(m=d\). For example in dimension five,

\[
 A=64,\quad D=\tfrac14,\quad
 s_*=\log(1/40),\quad
 \liminf \frac{N_{\mathrm{rec},a}(\beta)}
                     {\beta e^{5\beta/4}}\ge\frac1{256}.
 \tag{BC.12}
\]

The lower bound in (BC.10) is sharper than the coefficient bound in (BC.12).
The upper constant in (BC.11) is not identified by this note.

### 2. Lattice coordinates and the exact two-mode formula

The lattice in (BC.2) has covolume \(1/2\). To translate it into the
original convention on \(\mathbb Z^d\), use the basis matrix

\[
 T(x_1,\ldots,x_d)
    =(x_1+x_d/2,\ldots,x_{d-1}+x_d/2,x_d/2).
 \tag{BC.13}
\]

Then \(T\mathbb Z^d=\Lambda_d\), \(|\det T|=1/2\), and the fixed positive
precision form in integer coordinates is
\(Q_a^{\mathrm{phys}}=T^{\mathsf T}\operatorname{diag}(a_i)T\).
Finite convex and strongly convex extensions are carried between these
coordinates by the invertible linear map. Its strong-convexity constant is
changed by fixed singular-value factors, which is immaterial to recovery.

Every point outside \(\mathbb Z^d\) has all coordinates half-integral, so
its energy is at least \(\gamma\), with equality at the \(2^d\) sign
vectors \((\pm1/2,\ldots,\pm1/2)\). The integer vectors \(e_i\) have energies
\(a_i<\gamma\). They generate \(\mathbb Z^d\), a proper index-two
sublattice of \(\Lambda_d\), and adjoining \(w\), of energy \(\gamma\),
generates all of \(\Lambda_d\). No energy sublevel below \(\gamma\) can do
so. This proves assertion 1 of the theorem.

For each coordinate put \(u_i=e^{-a_i\beta}\) and define one-dimensional
theta sums

\[
 \begin{split}
 a_i(\theta)&=\sum_{k\in\mathbb Z}
                 e^{-\beta a_i k^2}e^{i\theta k},\\
 b_i(\theta)&=\sum_{k\in\mathbb Z+1/2}
                 e^{-\beta a_i k^2}e^{i\theta k},\\
 \alpha_i(\theta)&=a_i(\theta)/a_i(0),\\
 \eta_i(\theta)&=b_i(\theta)/b_i(0).
 \end{split}                                                  \tag{BC.14}
\]

The notation \(a_i(\theta)\) for a theta sum is distinguished from the
fixed positive weight \(a_i\) by its argument. These sums and their
derivatives converge absolutely.

Let

\[
 \varepsilon=
   \frac{\prod_i b_i(0)}{\prod_i a_i(0)+\prod_i b_i(0)},
 \qquad q=1-2\varepsilon.
 \tag{BC.15}
\]

The one-factor law is exactly a mixture: with probability \(1-\varepsilon\)
its coordinates are independent centered integer Gaussians, and with
probability \(\varepsilon\) they are independent centered half-integer
Gaussians. The selector is common to all coordinates.

For \(\theta\in[-\pi,\pi]^d\) set

\[
 a(\theta)=\prod_i\alpha_i(\theta_i),\qquad
 b(\theta)=\prod_i\eta_i(\theta_i),
\]

\[
 \rho_+(\theta)=(1-\varepsilon)a(\theta)+\varepsilon b(\theta),
 \qquad
 \rho_-(\theta)=\frac{(1-\varepsilon)a(\theta)-\varepsilon b(\theta)}q.
 \tag{BC.16}
\]

The plus sign is an ordinary characteristic function. The minus sign is
the Fourier transform of a normalized signed measure; none of the proof
below assumes it is a probability measure.

Let \(\sigma(y)=1\) for \(y\in\mathbb Z^d\) and \(\sigma(y)=-1\) for
\(y\in(\mathbb Z+1/2)^d\). For real \(x\) define

\[
 I_\pm(x)=(2\pi)^{-d}\int_{[-\pi,\pi]^d}
                     \rho_\pm(\theta)^n e^{-i\theta\cdot x}\,d\theta.
 \tag{BC.17}
\]

For sufficiently large \(\beta\), \(q>0\). Fourier inversion on the
lattice gives the exact identity

\[
 f_{\beta,n}(y)=\frac12
                 \left[I_+(y)+\sigma(y)q^n I_-(y)\right],
                    \qquad y\in\Lambda_d.
 \tag{BC.18}
\]

Indeed the dual lattice is
\(\Lambda_d^*=\{z\in\mathbb Z^d:\sum_i z_i\text{ is even}\}\).
Two representatives of the torus
\(\mathbb R^d/(2\pi\Lambda_d^*)\) are the box \([-\pi,\pi]^d\) and its
translate by \(2\pi e_1\), up to boundary sets of measure zero. Translation
preserves each integer theta factor and negates each first-coordinate
half-integer theta factor. The Fourier phase is multiplied by
\(e^{-2\pi i y_1}=\sigma(y)\). The inversion coefficient is the lattice
covolume \(1/2\) divided by \((2\pi)^d\). These facts give (BC.18), including
its normalization.

### 3. Uniform one-factor estimates, including the signed mode

All constants in this proof may depend on \(a\) and \(d\); they do not
depend on \(\beta\) or \(n\) after \(\beta\) exceeds a fixed value. Let

\[
 u_*=\min_i u_i=e^{-a_*\beta}.
\]

The elementary first-shell expansions of (BC.14) give

\[
 \begin{split}
 a_i(0)&=1+2u_i+O(u_i^4),\\
 b_i(0)&=2e^{-a_i\beta/4}
                          (1+O(e^{-2a_i\beta})),\\
 \varepsilon&=2^d e^{-\gamma\beta}
                          (1+O(e^{-a_{\min}\beta})).
 \end{split}                                                   \tag{BC.19}
\]

Here and below bounds for the infinite tails follow by comparison with
the Gaussian sum at a fixed positive inverse temperature. In particular
the displayed estimates are not finite-shell assumptions. By (BC.4),
\(\varepsilon/u_*\to0\).

Let \(\sigma_i^2\) be the variance of the centered integer Gaussian in
coordinate \(i\), and \(\tau_i^2\) that of the half-integer Gaussian.
The same absolutely convergent sums yield

\[
 \sigma_i^2=2u_i(1+O(u_i)),\qquad
 \tau_i^2=\tfrac14+O(e^{-2a_i\beta}).             \tag{BC.20}
\]

Every fixed positive even moment of the integer law is \(O(u_i)\), and
every fixed moment of the half-integer law is bounded uniformly. The
covariance parameters in (BC.16) are diagonal and equal to

\[
 s_i^+=(1-\varepsilon)\sigma_i^2+\varepsilon\tau_i^2,
 \qquad
 s_i^-=\frac{(1-\varepsilon)\sigma_i^2-\varepsilon\tau_i^2}{q}.
 \tag{BC.21}
\]

In particular, for both signs,

\[
       c u_i\le s_i^\pm\le C u_i,
       \qquad s_i^\pm=2u_i(1+o(1)).             \tag{BC.22}
\]

These are positive even for the signed minus mode when \(\beta\) is
sufficiently large.

**Lemma BC.1 (two uniform Gaussian Fourier bounds).** For both signs,

\[
 0<\rho_\pm(\theta)
     \le\exp\left(-c\sum_i u_i\theta_i^2\right)
             \qquad(\theta\in[-\pi,\pi]^d),       \tag{BC.23}
\]

and on a fixed neighborhood of zero,

\[
 \log\rho_\pm(\theta)
       =-\tfrac12\sum_i s_i^\pm\theta_i^2+R_\pm(\theta),
 \qquad
 |R_\pm(\theta)|\le C\sum_i u_i\theta_i^4.         \tag{BC.24}
\]

*Proof.* Since the integer law puts probability \(\Theta(u_i)\) at each
of \(1,-1\), and its remaining nonzero probability is \(O(u_i)\),

\[
 c u_i\theta_i^2\le 1-\alpha_i(\theta_i)
            \le C u_i\theta_i^2,
 \qquad \alpha_i(\theta_i)\ge1-Cu_i>0.
 \tag{BC.25}
\]

The lower inequality uses
\(1-\cos t\ge2t^2/\pi^2\) for \(|t|\le\pi\); the upper uses the
second moment and \(1-\cos t\le t^2/2\). Multiplying a fixed number of
factors close to one gives
\(c\sum_i u_i\theta_i^2\le1-a(\theta)\le C\sum_i u_i\theta_i^2\).
For the half-integer factors, \(|\eta_i|\le1\) and
\(0\le1-\eta_i(\theta_i)\le C\theta_i^2\). A telescoping product gives

\[
               0\le1-b(\theta)\le C\sum_i\theta_i^2.
 \tag{BC.26}
\]

For the plus mode, \(1-\rho_+\ge(1-\varepsilon)(1-a)\).
For the minus mode,

\[
 1-\rho_-=
     \frac{(1-\varepsilon)(1-a)-\varepsilon(1-b)}q
        \ge c\sum_i u_i\theta_i^2
 \tag{BC.27}
\]

after increasing the lower bound on \(\beta\), because
\(\varepsilon/u_*\to0\). Both numerators in (BC.16) are uniformly
positive: \(a\ge1-C\sum_i u_i\) and \(|b|\le1\). Also \(q\to1\).
Thus both modes are in \((0,1]\); the inequality
\(1-t\le e^{-t}\) proves (BC.23).

For (BC.24), regard either mode as the Fourier transform of its normalized
even signed measure. Independence of coordinates within each of the two
mixture components and the moment bounds give

\[
  \int |\theta\cdot x|^4\,d|\nu_\pm|(x)
               \le C\sum_i u_i\theta_i^4.        \tag{BC.28}
\]

To check the cross terms, the integer component contributes
\(O(u_i u_j\theta_i^2\theta_j^2)\), bounded by a constant times
\(u_i\theta_i^4+u_j\theta_j^4\). The half-integer component contributes
\(O(\varepsilon(\sum_i\theta_i^2)^2)\), bounded by the same sum because
\(\varepsilon\le C u_*\). Odd mixed moments vanish by separate sign
symmetry of every coordinate. Taylor's remainder for cosine therefore
gives
\(\rho_\pm=1-\frac12\sum_i s_i^\pm\theta_i^2+
O(\sum_i u_i\theta_i^4)\). The additional logarithmic remainder is
\(O((\sum_i u_i\theta_i^2)^2)\), also bounded by the same fourth-order
sum by the weighted Cauchy--Schwarz inequality. This proves (BC.24).
\(\square\)

### 4. The differentiable local estimate that controls the sign

Set

\[
 V_i^\pm=n s_i^\pm,\quad
 V_0=n u_*,\quad
 H_\pm=(2\pi)^{-d/2}\prod_i(V_i^\pm)^{-1/2},
 \quad
 G_\pm(x)=H_\pm
            \exp\left(-\frac12\sum_i x_i^2/V_i^\pm\right).
 \tag{BC.29}
\]

**Lemma BC.2 (local masses with two controlled derivatives).** If
\(\beta\to\infty\) and \(V_0\to\infty\), then for every multi-index
\(\nu\) of order at most two,

\[
  \sup_{x\in\mathbb R^d}
    |\partial_x^\nu(I_\pm(x)-G_\pm(x))|
       \le C H_\pm V_0^{-1-|\nu|/2}.            \tag{BC.30}
\]

For every fixed compact set of real \(x\), in particular,

\[
 I_\pm(x)>0,\qquad
 I_\pm(x)=H_\pm(1+O(V_0^{-1})),
 \tag{BC.31}
\]

and uniformly on that compact set

\[
 \nabla^2[-\log I_+(x)]
      =\operatorname{diag}((V_i^+)^{-1})+O(V_0^{-2}).
 \tag{BC.32}
\]

The error matrix in (BC.32) is in operator norm. An identical conclusion
holds for the minus mode, though it is not needed for the sign test.

*Proof.* Fix a sufficiently small \(\delta>0\). On \(|\theta|\le\delta\),
the remainder in (BC.24) is bounded by a small fixed fraction of
\(\sum_i s_i^\pm\theta_i^2\). The identity
\(e^r-e^t=(r-t)\int_0^1 e^{(1-v)t+vr}\,dv\), together with (BC.23)--(BC.24),
then gives

\[
 \left|\rho_\pm(\theta)^n
        -e^{-\frac12\sum_i V_i^\pm\theta_i^2}\right|
   \le C n\sum_i u_i\theta_i^4
                    e^{-c n\sum_i u_i\theta_i^2}.
 \tag{BC.33}
\]

The Fourier integral for a derivative of order \(|\nu|\) gains exactly
the factor \((-i\theta)^\nu\). Integrating its absolute value against
(BC.33), and changing variables
\(z_i=\sqrt{n u_i}\,\theta_i\), bounds the near-region error by

\[
 C\prod_i(nu_i)^{-1/2}\,
       V_0^{-|\nu|/2}\sum_i(nu_i)^{-1}
       \le C H_\pm V_0^{-1-|\nu|/2}.
 \tag{BC.34}
\]

All Gaussian polynomial moments in this calculation are finite and depend
only on \(d\). On the rest of the box, (BC.23) supplies an extra factor
\(e^{-c_1 V_0}\) in addition to an integrable Gaussian bound. The same
estimate controls the Gaussian integral outside the box. Any fixed
polynomial factors are absorbed by the exponential bound. Its integral is
therefore no larger than the right side of (BC.34), once \(V_0\) is large.
This proves (BC.30), without an undifferentiated approximation being
silently differentiated.

For bounded \(x\), the Gaussian in (BC.29) equals
\(H_\pm(1+O(V_0^{-1}))\), so (BC.31) follows. At such \(x\),
\(\nabla G_+/H_+=O(V_0^{-1})\), and

\[
 \nabla^2 G_+/H_+
       =-\operatorname{diag}((V_i^+)^{-1})+O(V_0^{-2}).
\]

The value and second-derivative errors in (BC.30) are respectively
\(O(H_+/V_0)\) and \(O(H_+/V_0^2)\); its first-derivative error is
\(O(H_+/V_0^{3/2})\). Substitution into
\(-\nabla^2\log I_+=-\nabla^2 I_+/I_+
 +(\nabla I_+)(\nabla I_+)^{\mathsf T}/I_+^2\)
proves (BC.32). \(\square\)

This derivative estimate is the point that is absent from a mere
total-variation comparison. In the window (BC.7), the midpoint gap is
exponentially small. A central limit statement with an unspecified
absolute error would not determine its sign.

### 5. Proof of the exact midpoint window

In the window (BC.7), put \(L=n e^{-\gamma\beta}\). Then

\[
 L=\frac{D\beta+\log\beta+s+o(1)}A,
 \qquad
 V_0=n e^{-a_*\beta}=L e^{D\beta}\longrightarrow\infty.
 \tag{BC.35}
\]

Let \(\Delta=q^n\). From (BC.19) and
\(\log(1-2\varepsilon)=-2\varepsilon+O(\varepsilon^2)\),

\[
 \log\Delta=-A L+o(1).
 \tag{BC.36}
\]

The error is indeed \(o(1)\), not just \(o(\beta)\): the first-shell
relative correction is \(O(\beta e^{-a_{\min}\beta})\), and
\(n\varepsilon^2=O(\beta e^{-\gamma\beta})\). Consequently

\[
 V_*\Delta
 =2L e^{D\beta}\exp(-AL+o(1))
 \longrightarrow \frac{2D}A e^{-s}.
 \tag{BC.37}
\]

The two Gaussian normalizers have ratio

\[
 \frac{H_-}{H_+}=1+O(\varepsilon/u_*)=1+o(1),
 \tag{BC.38}
\]

by (BC.21). Lemma BC.2 therefore implies, at the three fixed points
\(0,w,2w\),

\[
                       I_-(x)/I_+(x)=1+o(1).       \tag{BC.39}
\]

Using (BC.18), \(\sigma(0)=\sigma(2w)=1\), and \(\sigma(w)=-1\), we have
the exact decomposition

\[
 \begin{split}
 \mathcal M_{\beta,n}
   ={}&2\log I_+(w)-\log I_+(0)-\log I_+(2w)\\
      &+2\log(1-\Delta I_-(w)/I_+(w))\\
      &-\log(1+\Delta I_-(0)/I_+(0))\\
      &-\log(1+\Delta I_-(2w)/I_+(2w)).
 \end{split}                                                    \tag{BC.40}
\]

The first line is the second difference of the potential
\(-\log I_+\). Equation (BC.32), integrated on the bounded segment from
zero to \(2w\), yields

\[
 2\log I_+(w)-\log I_+(0)-\log I_+(2w)
       =\frac14\sum_i (n s_i^+)^{-1}+O(V_0^{-2}).
 \tag{BC.41}
\]

By (BC.22), multiplying this by \(V_*=2n e^{-a_*\beta}\) makes the
summands for \(a_i< a_*\) vanish and each maximal-weight summand tend to
\(1/4\). Its limit is therefore \(m/4\). The last three lines of
(BC.40), by (BC.39) and \(\Delta\to0\), equal
\(-4\Delta(1+o(1))+O(\Delta^2)\). Equation (BC.37) shows that their
product with \(V_*\) tends to \(-8D e^{-s}/A\), while the quadratic error
vanishes. This proves (BC.8) and its two strict-sign consequences.

### 6. From the sign test to eventual exact recovery

Changing the common center from zero to any \(b\) multiplies a one-factor
mass by a positive constant times \(e^{2\beta b^{\mathsf T}Q_a y}\).
After \(n\) convolutions the multiplier is still exponential affine in
\(y\). It cancels exactly from (BC.6). Thus every negative midpoint
certificate just proved applies to every common center, including centers
depending on \(n\) and \(\beta\).

Fix \(s< s_*\) and take

\[
 n_\beta=\left\lfloor\frac{e^{\gamma\beta}}A
                   (D\beta+\log\beta+s)\right\rfloor.
 \tag{BC.42}
\]

It is positive for all sufficiently large \(\beta\), and integer rounding
alters the left side of (BC.7) by at most \(A e^{-\gamma\beta}\). By (BC.8),
\(f_{\beta,n_\beta}\) fails even ordinary convex extensibility. The eventual
strong recovery threshold must therefore exceed \(n_\beta\). This proves
(BC.10), first with any \(s< s_*\), then by letting \(s\uparrow s_*\).

The exact generation-energy calculation in Section 2 permits the retained
GU theorem to be applied to \(Q_a^{\mathrm{phys}}\) with exponent
\(\gamma\). Its upper bound and (BC.10), since \(D>0\), give (BC.11).
In particular the upper-order factor \(\beta\) is not an artifact of an
overly crude Fourier tail bound in GU: an exact lattice Jensen inequality
still fails at a positive multiple of that scale. \(\square\)

### 7. What remains unproved

The original five-dimensional form studied in Part I has
\(B_{\mathrm{act}}=1/2\) and \(R_{\mathrm{gen}}=3/4\). This note does not
evaluate its exact recovery exponent and does not resolve its critical K5
full-Jensen problem. The forms (BC.2) are a different explicit family.

The sign change in (BC.8) is complete for the displayed three-point
inequality. Its positive side is not a proof of global log-concavity,
strong extensibility, or recovery at that exact prefactor. The exact
leading constant of \(N_{\mathrm{rec},a}(\beta)\) is not determined by this midpoint argument;
(BC.10) is a lower bound and (BC.11) is a matching order statement. Theorem GP in Part XX proves the first global constant for the same fixed-weight family by a separate all-space construction. The global log(beta) correction and full global critical window remain undetermined.

The proof is analytic and includes every infinite tail. The low-dimensional
search diagnostics are separate exploratory calculations. They have not
supplied a counterexample and do not establish or validate this theorem. They should not be counted as part of its proof or
as an additional scientific result.

The Fourier inversion, Gaussian integral, and differentiable local-limit
techniques are established ingredients. The claimed new increment is their
uniform use at the residual-character/curvature scale to prove the exact
window and a matching global recovery order for the open weighted
body-centered family. No unrestricted priority claim is made beyond the
primary-source comparisons stated in this manuscript. The positive upper bound is an
explicit dependency on retained theorem GU, not a newly re-proved theorem
in this note.


---

## Part XIX. Finite exact Jensen certification

*Finite exact certification at each centre of a homogeneous Poisson law*

This part proves a finite degree bound for the previously infinite supporting-plane problem. It does not settle the K5 full-Jensen assertion at every centre and does not determine the original five-dimensional Gaussian's exact recovery exponent.

### 1. General setting and the new finite bound

Let A have m>=1 integer columns a_1,...,a_m of rank k. Assume that a real linear functional ell satisfies ell(a_j)=1 for every j. Let the weights w_j be strictly positive rational numbers. On the semigroup S=A N^m put

    C_w(z) = sum_{A n=z} prod_j w_j^{n_j}/n_j!.

The degree q=ell(z) of a point of S is a nonnegative integer, and every term in its coefficient has sum_j n_j=q. Thus every coefficient is a positive rational number computable by a finite sum. The grading assumption also implies C_w(0)=1. No unimodularity, normality, or existing concavity theorem is assumed.

Fix d in S and r=ell(d). The centre-Jensen assertion J(d) means that

    log C_w(d) >= sum_i alpha_i log C_w(z_i)

for every finite probability vector alpha whose support points z_i belong to S and whose barycentre is d.

**Theorem FC (linear degree truncation).** Define

    u_j = C_w(d+a_j)/C_w(d),
    K_d = sum_j w_j/u_j.

Then K_d<=m(r+1). Choose any integer B>r+1 such that

    B >= K_d,
    B! >= K_d^B.

The assertion J(d) is equivalent to its restriction to points of degree strictly less than B. In particular, the entirely explicit choice

    B = 3m(r+1)

always works. Equivalently, J(d) holds if and only if there is an affine majorant of log C_w on the finite set

    S_< B = {z in S : ell(z)< B}

which has equality at d. Every such majorant automatically majorizes log C_w on the entire infinite support.

The cutoff B can be computed with rational arithmetic: start at max(r+2,ceil(K_d)) and increase B until B!>=K_d^B. The displayed universal bound proves termination.

#### Proof

For a fixed column j, adding one copy of that column injects the fibre of d into the fibre of d+a_j. Therefore

    C_w(d+a_j)
      >= w_j sum_{A n=d} (prod_i w_i^{n_i}/n_i!)/(n_j+1)
      >= w_j C_w(d)/(r+1).

This proves K_d<=m(r+1).

Suppose first that J(d) holds for all comparisons in S_< B. Maximize the linear functional sum_z alpha_z log C_w(z) subject to alpha>=0, sum alpha=1, and sum alpha z=d. The feasible polytope is nonempty and compact because it includes the unit mass at d. By the assumed finite Jensen assertion its optimum equals log C_w(d). Finite linear-programming duality supplies a vector t such that

    log C_w(z) <= log C_w(d)+t.(z-d)            (FC.1)

for every z in S_< B. This argument does not require d to be an interior point of the cone or the semigroup to be saturated.

Write a=log C_w(d)-t.d. The constraint at zero gives a>=0. Each d+a_j has degree r+1< B, so (FC.1) gives

    t.a_j >= log u_j.

Consequently

    Lambda(t) := sum_j w_j exp(-t.a_j) <= K_d. (FC.2)

For every integer q>=0, the exact exponential generating identity is

    sum_{z in S:ell(z)=q} C_w(z) exp(-t.z)
       = Lambda(t)^q/q!.

All its summands are nonnegative. Thus for any point z of degree q>=B,

    C_w(z) exp(-t.z) <= K_d^q/q! <= 1 <= exp(a).

The middle inequality follows from the initial test B!>=K_d^B and the monotonicity of q!/K_d^q for q>=B, since q+1>=K_d. This is precisely (FC.1) for every omitted support point. The resulting global affine majorant proves J(d). The converse follows by restriction.

For the universal choice put L=m(r+1). Since q!>=exp(q log q-q+1)>(q/e)^q and e<3, every q>=3L satisfies q!>L^q>=K_d^q. Also 3L>r+1 and 3L>=K_d. This verifies all conditions for B=3m(r+1). QED.

### 2. A terminating exact algorithm, without an oracle for logarithms

**Corollary FC.1.** For any fixed rational homogeneous configuration (A,w), the assertion J(d) is decidable by an algorithm using only finite integer and rational arithmetic. For fixed A and w its bit complexity is bounded by a polynomial in the numerical degree r, with a possibly large fixed exponent. This is not a claim of polynomial complexity in the binary length log(r).

#### Proof

Generate all degree-q coefficient tables for 0<=q< B, for example by the recurrence for the coefficients P_q of (sum_j w_j z^{a_j})^q, and divide by q!. Form the finite barycentre polytope from the proof of FC. Every vertex of that polytope has at most k+1 positive coordinates. Its positive weights solve an affine system with integer data and are rational.

Enumerate all subsets of at most k+1 distinct support points. For each affinely independent subset, solve the barycentre system exactly. Discard inconsistent systems, negative weights, and zero weights. Write the remaining weights as positive integers b_i/N, with sum_i b_i=N. A strict Jensen violation is equivalent to

    C_w(d)^N < prod_i C_w(z_i)^{b_i}.          (FC.3)

Both sides are positive rational numbers. Clear their denominators and compare integers. If any such vertex violates, output it. If none violates, every point of the compact barycentre polytope satisfies Jensen, and Theorem FC proves J(d) against all infinite-support comparisons. Repeated support points and dependent subsets are unnecessary because a maximizing vertex has affinely independent positive support.

For a fixed rank-k integer configuration every point of degree at most B has coordinates bounded by a fixed constant times B, so the number of distinct points is O(B^k). Coefficient numerators and denominators have polynomial bit length in B. Cramer's rule bounds the common weight denominators by determinants with entries O(B), hence by a polynomial in B for fixed k. Enumeration of subsets of size at most k+1 and all exact integer-power comparisons therefore have polynomial bit complexity in B=O(r), for the fixed configuration. QED.

This is a centre-by-centre decision procedure. It supplies no uniform upper bound on a violating centre's degree. Running it at finitely many centres cannot prove J(d) for all d.

The general enumerating algorithm is implemented in `finite_center_decider.py`. Its default demonstrations execute complete decisions for an ordinary Poisson coefficient sequence, a weighted duplicate-column configuration, and a two-coordinate weighted product law, and return an exact violation for a deliberately nonconcave homogeneous configuration. A work-cap negative control returns `INCONCLUSIVE_work_cap`; it is never interpreted as an acceptance. The implementation has not been run to completion on the full K5 truncation at an arbitrary centre. Its potentially high fixed polynomial exponent is retained, not hidden behind a practical-efficiency claim.

### 3. Consequence for the critical K5 law

Take the ten columns a_{ij}=e_i+e_j and w_{ij}=1. Then ell(z)=sum_i z_i/2, k=5, and

    C(z) = [x^z] exp(sum_{i< j}x_i x_j).

The feasible support is z_i>=0, sum z_i even, and max z_i<=sum z_i/2. For every fixed feasible centre d of degree r, its entire infinite full-Jensen problem is equivalent to the finite problem with

    degree(z)<30(r+1).                         (FC.4)

Combining this with the retained all-line theorem gives a strictly stronger certificate statement than the old bounded-arity reduction: if Jensen fails at d, there are three to six distinct noncollinear points z_i with degree(z_i)<30(r+1), rational weights b_i/N, and a strict rational inequality (FC.3). One may take

    1<=N<=6! [30(r+1)-1]^5.                   (FC.5)

Indeed, an extreme barycentre subsystem with s<=6 points has an invertible s-by-s minor consisting of a row of ones and s-1 coordinate rows. Every coordinate lies in [0,B-1]. Expansion of its determinant gives absolute value at most s!(B-1)^{s-1}. Cramer's rule provides a common denominator dividing that determinant. The retained line theorem excludes collinear or two-point strict violations; it is not reproved or counted as new here.

This does not mean that all K5 inequalities have been checked. The centre d remains arbitrary and its degree remains unbounded. It also does not turn a positive answer to K5 Jensen into a proof of exact finite-temperature Gaussian recovery.

### 4. One explicit infinite-support interior certificate

**Theorem FC.2.** For every feasible z in D5, with q=sum_i z_i/2,

    C(z) (3/2)^{z_1} (1/2)^q <= 27/16,        (FC.6)

with equality only at z=(2,1,1,1,1). Hence every finite Jensen inequality whose barycentre is (2,1,1,1,1) is valid against arbitrary feasible comparison points, without any degree restriction. The same conclusion holds at its five coordinate permutations.

#### Certificate and proof

The target coefficient is C(2,1,1,1,1)=6, so the left side there is 27/16. The effective edge activities are (3/4) on the four edges incident with vertex 1 and (1/2) on the six other edges. Their sum is six. Thus the entire q-th degree layer has tilted mass 6^q/q!.

For q>=14 this mass is at most

    6^14/14! = 157464/175175 < 1 < 27/16,

and it decreases thereafter. The finite complementary range q<14 is verified by `verify_interior_certificate.py` using exact integer matching counts and rational arithmetic. The script checks all 3,912 representatives obtained by sorting coordinates 2 through 5, and verifies that the sole equality representative is the stated target. This symmetry reduction is exact because both C and the tilt are invariant under those four coordinate permutations.

For completeness, the counting recurrence is independent of the previous generating-polynomial dynamic program. If M(z) counts perfect matchings on labelled stubs partitioned into five colours of sizes z_i, with no same-colour pair, then

    C(z)=M(z)/prod_i z_i!.

Pair one distinguished stub of a nonempty colour i with a stub of colour j!=i. This partitions all matchings and proves

    M(z)=sum_{j!=i} z_j M(z-e_i-e_j).

The base cases are M(0)=1, and M(z)=0 when a coordinate is negative, total degree is odd, or the largest colour exceeds half the total. The implementation uses this recurrence with exact integers. The finite rational record, plus the displayed infinite tail bound, proves (FC.6). Taking logarithms yields an explicit affine upper support at d, and summing that support over any finite barycentric relation proves the claimed full Jensen inequality. QED.

The finite component of this result is a reproducible exact computation, not a purely symbolic proof and not a Lean kernel verification. Its scope is one symmetry orbit of centres, not the whole K5 problem.

### 5. Relation to the supporting results and source scope

The old CW result already proves that a noncollinear witness, if found anywhere, determines the original Gaussian recovery exponent as 3/4, and already reduces its arity to three through six. Those statements are retained and not credited again. The new results are the linear degree cutoff at each centre, explicit denominator bound, exact centre decision procedure, and a finite certificate with an analytic infinite-tail completion at an interior centre.

No previously retrieved source is asserted to prove FC. The proof here uses elementary coefficient injection, the exponential generating identity, and finite linear-programming duality. The source investigation of general stable/Lorentzian coefficients and unimodular fibre inequalities does not close the full K5 assertion. Neither the source comparison nor this exact algorithm establishes global priority or the universal K5 assertion.

**A-hypergeometric coefficients.** The coefficient family itself is established. In the nonnegative-matrix convention of Nobuki Takayama, Satoshi Kuriki and Akimichi Takemura, *A-hypergeometric distributions and Newton polytopes*, Advances in Applied Mathematics 99 (2018), 109--133, definition (1) gives the same partition function Z(z;w)=C_w(z), and equations (2)--(3) identify the conditional Poisson interpretation. See DOI https://doi.org/10.1016/j.aam.2018.05.001 and the inspected author manuscript https://arxiv.org/pdf/1510.02269. Their moment-map results and normalizer asymptotics along fixed rays are prior work. Theorem FC concerns a different question: exact Jensen comparisons of log C_w across different integer margins, with all comparison degrees at a fixed center reduced to the finite bound 3m(r+1). The inspected results do not supply that finite-degree criterion. This is a bounded comparison, not an exhaustive priority claim or a universal K5 theorem.


---

## Reading guide to Parts XIV--XVI

*Activated lattices, all-rank shape approximation, and exact recovery bounds*


### Additional closed results and unchanged limits

Theorem RA removes the rank restriction from the noncritical activated-lattice approximation theorem. If L is the lattice generated by the active differences and Lambda_sat=span_R(L) intersect Z^d, the optimal total-variation distance to the entire positive convex-extensible class is 1-1/[Lambda_sat:L]+o(1), in every rank including zero. The same limit holds separately for the positive strongly convex class and for the larger class unimodal along every integer direction. Ambient-coordinate unimodality alone is explicitly excluded. The proof works in the saturated plane with subprobability candidates and uses a strictly positive ambient Gaussian whose transverse variance collapses. The general Gibbs corollary needs one finite partition sum, with no assumption on the unconditioned moments.

A general short-vector saturation theorem now computes the geometric barrier of the five-dimensional example exactly: B_act(Q)=1/2, while R_gen(Q)=3/4. It proves primitivity at every rank, including critical activation levels, once kappa>=1/2. Combined with RA this gives the sharp noncritical fixed-center approximation barrier 1/2 at every rank. These arithmetic and approximation claims do not identify the exact finite-order recovery exponent, which remains bracketed by [1/2,3/4].

The critical K5 coefficient problem is reduced further to an exact certificate format: any full Jensen failure admits three to six noncollinear support points with positive rational weights. If such a failure exists, the proved Poisson transfer and positive upper bound imply that the exact recovery exponent is 3/4. No such witness is claimed. The converse assumption that the coefficient law is convex-extensible would still leave uniform finite-temperature recovery to prove.

The following parts include the full proofs of the approximation, saturation, and conditional-certificate results. Their mathematical limitations are stated with the respective conclusions.


---

## Part XIV. All-rank noncritical shape classification

*Activated-lattice shape distance in every rank*

This part removes the rank restriction in the noncritical activated-lattice approximation theorem. It does not prove exact finite-order convex extensibility, a critical-energy classification, or a uniform theorem for moving centers.

### 1. Statement

Fix a positive-definite quadratic form Q on R^d and a center b. Define

    e0=min_{x in Z^d} Q[x-b],
    E(x)=Q[x-b]-e0,
    p_beta(x)=exp(-beta E(x))/Z_beta.

Choose a ground point x0, so E(x0)=0. Suppose beta=beta_n tends to infinity and

    log n / beta_n -> kappa > 0,

where kappa is not equal to any excitation energy E(x). Put

    S={x in Z^d:E(x)< kappa},
    L=span_Z(S-x0),
    H=span_R(L),
    Lambda=H intersect Z^d,
    r=dim H,
    m=[Lambda:L].                                         (RA.1)

The set S is finite. The index m is finite even when r< d, because L and its saturation Lambda have the same real span. At rank zero both groups are {0} and m=1.

Let L_fin^+ be the class of strictly positive probability mass functions on Z^d whose negative logarithms have finite convex extensions to R^d. Let L_strong^+ be the subclass admitting a finite strongly convex negative-log extension whose exponential is integrable. Let U_all be all probability mass functions whose restrictions to every integer line are unimodal: for every a,u in Z^d with u nonzero, the sequence q(a+j u), j in Z, is unimodal, with the zero sequence allowed. Thus

    L_strong^+ subset L_fin^+ subset U_all.

**Theorem RA (all-rank noncritical shape plateau).** Under the hypotheses above, for each class C in {U_all,L_fin^+,L_strong^+},

    inf_{q in C} TV(p_beta_n^{*n},q)=1-1/m+o(1).          (RA.2)

The distances to these classes therefore have the same limit; no exact equality between their finite-n distances is asserted.

The same limit holds for the intermediate class allowing zero-valued convex-extensible laws, under its usual extended-convex negative-log definition. The lower bound is uniform over every candidate q, including candidates selected using the entire target distribution. The approximating positive strongly extensible Gaussian constructed below is allowed to depend on n and beta.

In particular, a rank-deficient activated lattice creates a persistent shape error exactly when it is not primitive in its real span. A rank-zero phase has error tending to zero. Lower rank by itself does not force a positive approximation error.

The theorem does **not** replace U_all by unimodality only along the ambient coordinate axes. The directions needed for the lower bound lie in the activated plane and need not be ambient coordinate directions.

### 2. Coordinates on the saturated plane and the target Gaussian

The subgroup Lambda=H intersect Z^d is primitive: if a positive integer multiple of an integer vector belongs to Lambda, that vector lies in H and therefore already belongs to Lambda. A basis B=(b_1,...,b_r) of Lambda can consequently be extended to an integer basis

    U=(B,C) in GL_d(Z).                                   (RA.3)

For example, this follows from Smith normal form: the invariant factors of a primitive subgroup are all one. The completion and B are fixed once the activated lattice is fixed.

For r>0, let X_beta^S be a sample from p_beta conditioned on S. There is a unique Z^r-valued variable Y_beta satisfying

    X_beta^S=x0+B Y_beta.

Its support is a fixed finite set T containing zero. Its integer span is the full-rank sublattice

    L'={z in Z^r:Bz in L},
    [Z^r:L']=m.

Write

    a_n=n E Y_beta,
    W_n=n Cov(Y_beta),
    g_n(z)=Z_{g,n}^{-1}
           exp[-(z-a_n)^T W_n^{-1}(z-a_n)/2],  z in Z^r.    (RA.4)

The covariance W_n is positive definite on these r intrinsic coordinates. Define H_n as the probability law supported on n x0+L whose intrinsic coordinates have the conditional Gaussian law

    h_n(z)=1_{L'}(z) g_n(z)/g_n(L').                       (RA.5)

Thus H_n(n x0+Bz)=h_n(z), and H_n vanishes outside the activated affine plane.

Two intermediate conclusions will be proved:

    TV(p_beta_n^{*n},H_n)->0,
    lambda_min(W_n)->infinity.                            (RA.6)

The eigenvalues in the plane may grow at different rates. No bounded condition number is required. These are intrinsic covariances of the truncated distribution; they are not ambient inverses of Q.

At r=0 define H_n to be the point mass at n x0. No intrinsic covariance is needed in that case.

### 3. Intrinsic local limit and removal of inactive samples

We give the finite-support local limit needed here to make the rank reduction explicit.

#### Lemma RA.1. Finite-support triangular local limit

Let T be a fixed finite subset of Z^r containing zero and generating Z^r. Let nu_N be probabilities on T such that nu_N(0)>=c0>0 and

    N min_{y in T}nu_N(y) / log(N+1) -> infinity.           (RA.7)

Then the sum of N independent nu_N samples is at total-variation distance o(1) from the normalized lattice Gaussian with mean parameter N mu_N and covariance parameter W_N=N Sigma_N. Moreover lambda_min(W_N)->infinity. The same statement holds on a fixed full-rank sublattice, using the Gaussian conditional on that sublattice.

Proof. Write p_*=min nu_N and M_N=E(YY^T). Cauchy--Schwarz on Y!=0 gives

    c0 M_N <= Sigma_N <= M_N.

Because the fixed support spans R^r, M_N>=c_T p_* I and M_N<=C_T I. Hence

    lambda_min(W_N)>=c N p_*,
    sqrt(det W_N)<=C N^{r/2}.                              (RA.8)

For phi_N(theta)=E exp(i theta dot Y), the independent-copy identity and the atom at zero give

    1-|phi_N(theta)|^2
       >=2c0 sum_y nu_N(y)[1-cos(theta dot y)].

On a fixed small zero neighborhood this yields

    |phi_N(theta)|^N<=exp(-c theta^T W_N theta).

On the complementary compact part of the torus, the sum of the finitely many cosines is separated from zero: the generating property of T and the presence of zero make the zero torus point the only point where all phases agree. Thus

    |phi_N(theta)|^N<=exp(-c N p_*).

By (RA.7), the integral of the latter bound times sqrt(det W_N) tends to zero. For theta=W_N^{-1/2}z and centered Y, bounded support gives

    N E(theta dot (Y-mu_N))^2=|z|^2,
    N E|theta dot (Y-mu_N)|^3
       <=C |z|^3/sqrt(lambda_min(W_N)).

Taylor expansion proves convergence of the centered characteristic function to exp(-|z|²/2) on every bounded z set. The near-region bound gives an integrable Gaussian majorant. Fourier inversion then gives the uniform local error

    sup_k |sqrt(det W_N) P(sum Y_i=k)
                -phi_r(W_N^{-1/2}(k-N mu_N))| ->0,         (RA.9)

where phi_r is the standard Gaussian density.

For fixed R the number of lattice points in the covariance ellipsoid of radius R is O_R(sqrt(det W_N)). This follows by placing disjoint unit cubes around those points: their union lies in the same ellipsoid with radius enlarged by at most sqrt(r)/(2 sqrt(lambda_min W_N)). Sum (RA.9) on this ellipsoid. Its complement has sum-law probability at most r/R² by Chebyshev. Poisson summation, or the same Gaussian cube estimates, gives the normalization and tightness of the comparison lattice Gaussian. First N tends to infinity and then R tends to infinity, proving total-variation convergence. A fixed basis change proves the sublattice version. QED.

To apply the lemma, the noncritical energy assumption gives

    E_max=max_{x in S} E(x)< kappa,
    E_next=min_{x notin S} E(x)>kappa.                     (RA.10)

The omitted mass obeys

    P_beta(X notin S)<=C exp(-beta E_next).

For instance, factor exp[-(beta-1)E_next] from the tail and use the finite Gaussian sum sum_x exp(-E(x)). Replacing n independent samples by samples conditioned on S therefore costs at most

    C n exp(-beta E_next)->0.                             (RA.11)

The selected ground probability in the truncated law is at least 1/|S|, and every active probability is at least exp(-beta E_max)/|S|. Consequently

    n min_{x in S}P_beta(X=x | S)/log(n+1)
       >= exp[beta(kappa-E_max+o(1))]/(|S|log(n+1))
       ->infinity.                                       (RA.12)

For r>0, choose a fixed basis of L' in the intrinsic coordinates and apply Lemma RA.1. Transforming back gives exactly (RA.5), together with lambda_min(W_n)->infinity. Combining with (RA.11) proves (RA.6).

At r=0, S consists only of x0. Equation (RA.11) directly gives TV(p_beta_n^{*n},delta_{n x0})->0.

### 4. A subprobability overlap bound inside the plane

The lower bound requires no mass normalization of an arbitrary candidate on the plane.

#### Lemma RA.2. Conditional Gaussian against a unimodal subprobability

Fix a full-rank L' subset Z^r of index m, with r>=1. Let g_n be normalized Gaussians as in (RA.4), with arbitrary centers and lambda_min(W_n) tending to infinity. Let h_n=g_n conditioned on L'. For every nonnegative array rho on Z^r with total mass at most one and unimodal restrictions to all coordinate lines,

    sum_z min{h_n(z),rho(z)} <= 1/m+o(1),                 (RA.13)

uniformly over rho. The covariance condition number may be unbounded.

Proof. Put ell=lambda_min(W_n). Poisson summation on the fixed lattice and its cosets gives, uniformly over the center,

    g_n(L')=1/m+O(exp(-c ell)),
    sup_z h_n(z)<=C/sqrt(det W_n).

On the ellipsoid

    B_R={z:(z-a_n)^T W_n^{-1}(z-a_n)<=R²},

the complement has h_n probability at most C exp(-R²/4), uniformly in n and its center. This follows by comparing the normalizing Gaussian sums for W_n and 2W_n.

Choose M_n=C/sqrt(det W_n)>=sup h_n and define

    rho_tilde(z)=1_{B_R}(z) min{rho(z),M_n}.

Capping and restriction to an interval preserve unimodality. Every coordinate line meets the ellipsoid in an interval, so the adjacent variation on each line is at most 2M_n. The number of occupied lines in coordinate direction i is at most

    C_r(R+1)^{r-1} sqrt(det(W_n)_{-i,-i})
      =C_r(R+1)^{r-1} sqrt(det W_n)
                            sqrt((W_n^{-1})_{ii}).

The count follows from unit cubes in the projected ellipsoid; its least eigenvalue is at least ell. The identity is the principal-cofactor formula. In dimension one the projected line count is one. Consequently

    sum_z |rho_tilde(z+e_i)-rho_tilde(z)|
       <=C(R+1)^{r-1}/sqrt(ell).                           (RA.14)

Push rho_tilde to the finite quotient Z^r/L'. Coordinate residues generate this quotient, so its coset masses all differ from their own average by at most the right side of (RA.14) times a fixed finite constant. The total clipped mass is at most one. Therefore its mass in L' is at most

    1/m+C(R+1)^{r-1}/sqrt(ell).

Capping does not change min{h_n,rho} on B_R, because h_n<=M_n. Since h_n is supported on L', the total overlap is bounded by the last display plus C exp(-R²/4). First take ell to infinity at fixed R, then R to infinity. This gives (RA.13) uniformly over every allowed subprobability. One may instead choose R proportional to sqrt(log(2+ell)) for an explicit vanishing bound. QED.

Now let q be any probability law in U_all on the ambient lattice. Restrict it to the affine saturated plane:

    rho_q(z)=q(n x0+Bz),       z in Z^r.

This array has total mass at most one. Its coordinate-line restrictions are unimodal because their ambient directions are the integer vectors b_i. Every convex-extensible q has this property as well: its convex negative-log extension restricts to a convex function on every such line.

The target H_n has no mass off that plane. Thus the full-lattice overlap identity gives

    TV(H_n,q)
       =1-sum_{z in Z^r}min{h_n(z),rho_q(z)}
       >=1-1/m-o(1).                                     (RA.15)

All candidate dependence has disappeared from the error term. No conditioning of q on the plane and no unjustified normalization are performed. This proves the required lower bound even for U_all.

### 5. A strictly positive Gaussian upper approximation

The primitive basis completion U=(B,C) in (RA.3) gives unique integer coordinates

    k=n x0+U(z,w),
    z in Z^r,    w in Z^{d-r}.

For r>0 keep g_n from (RA.4). Define the normalized transverse Gaussian

    t_n(w)=Z_{t,n}^{-1} exp(-n |w|²/2),

and the full-lattice probability law

    q_n^+(n x0+U(z,w))=g_n(z)t_n(w).                       (RA.16)

When r=d the transverse space has one point and t_n(0)=1. Otherwise t_n(0) tends to one, because its variance parameter is 1/n. The law q_n^+ is strictly positive everywhere, and its negative logarithm extends to the finite positive-definite quadratic

    (1/2)(z-a_n)^T W_n^{-1}(z-a_n)+(n/2)|w|²+constant

in the real coordinates U^{-1}(x-n x0). Hence q_n^+ belongs to L_strong^+ for every n, and the exponential of this extension is integrable.

There is an exact overlap calculation. On the support of H_n, w=0 and z belongs to L', so

    H_n(n x0+Bz)=g_n(z)/g_n(L')
                  >=t_n(0)g_n(z)=q_n^+(n x0+Bz).

Outside that support H_n is zero. It follows that

    TV(H_n,q_n^+)=1-t_n(0)g_n(L')->1-1/m.                 (RA.17)

This achieves the lower bound. Although the limiting target is supported on a lower-dimensional plane, every upper candidate in (RA.16) has a finite strongly convex extension on the full ambient space.

At r=0 use q_n^+(n x0+U w)=t_n(w) with any U in GL_d(Z), for example the identity. It converges in total variation to delta_{n x0}. The lower bound is then the trivial nonnegative bound and m=1, so the same conclusion holds.

Finally, distance in total variation to any fixed class of probability laws is 1-Lipschitz in its first argument. Transfer the lower and upper bounds from H_n by (RA.6). The class inclusions in Section 1 give all the equalities in (RA.2). The same sandwich covers the zero-allowed convex-extension class. This proves Theorem RA.

### 6. Why ambient coordinate unimodality is insufficient

Even the limiting comparison problem shows the distinction. In Z², put a diffuse conditional Gaussian on

    {(2j,2j):j in Z}.

The saturated plane lattice is {(j,j):j in Z}, so the intrinsic index is two. This law has asymptotic distance 1/2 from the full convex-extensible class by the preceding overlap and Gaussian upper arguments. Yet every horizontal or vertical lattice line meets its support in at most one point. The law itself is therefore unimodal on every ambient coordinate line, and its distance to that larger coordinate-only class is exactly zero.

This example concerns the comparison lemma and explains the proof's direction requirement; it is not offered as a rank-one activated quadratic example. Theorem RA uses convex extensibility or U_all, both of which control the needed directions in the saturated plane.

### 7. Consequence of short-vector saturation

In Part XV, Theorem SB gives a sufficient condition for every activated
lattice, at every rank, to be primitive above a computable energy deficit.
For the retained five-dimensional Q it proves the following two facts:

1. Every activated lattice at kappa>=1/2 is primitive in its real span, for every ground-point center.
2. For every 0< kappa<1/2 there is a fixed center and a noncritical phase whose activated lattice has full rank and index two.

The finite-geometric deduction is as follows. In homogeneous coordinates the twenty shortest vectors have word length r(y)=2||y||_infinity and energy 3/4. The bound

    Q[y]>=(3/4)r(y)-1/2

follows from the squared-gap formulas `(M-1)²/2` in the integral case and `(M-3/2)²/2` in the half-integral case. For an active endpoint at kappa>=1/2, a shortest decomposition has total excitation energy less than 2kappa, so at most one step is inactive. Subtracting the active steps puts that last step in the activated lattice too. Therefore the activated lattice is generated by the shortest vectors it contains.

Every linearly independent subset of the shortest-vector configuration extends, using other shortest vectors, to an ambient integer basis: its K5 unsigned-incidence representation is unimodular in the even-sum degree lattice. Hence every subconfiguration generates a primitive lattice in its real span, including lower-rank ones. This proves the primitivity needed here; full rank is not required.

Combining these facts with Theorem RA yields:

**Corollary RA.3 (sharp noncritical approximation barrier for the example).** For the retained Q, every fixed center b and every noncritical exponential rate kappa>=1/2 satisfy

    inf_{q in L_fin^+} TV(p_beta_n,b^{*n},q)->0,

with no rank restriction on the activated set. For every 0< kappa<1/2 there exists a fixed center b with a noncritical phase in which this distance tends to 1/2.

Equivalently, the supremum of rates admitting a positive noncritical shape plateau at some fixed center is exactly 1/2 even when all ranks are included. This is a statement about noncritical fixed-center approximation. It does not cover centers varying to keep an excitation critical, and it does not promote vanishing TV error to exact finite-order convex extensibility. In particular the K5 critical compound-Poisson problem and the separate exact-recovery exponent bracket remain different questions.

### 8. General fixed Gibbs energies without a moment assumption

**Corollary RA.4 (general all-rank activation formula).** Let E:Z^d->[0,infinity) be finite at every point, with nonempty zero set, and suppose

    sum_{x in Z^d} exp(-beta0 E(x))< infinity

for some fixed beta0>0. Set p_beta proportional to exp(-beta E). Fix x0 with E(x0)=0 and a noncritical kappa>0, meaning kappa is not a value of E. For every sequence beta_n->infinity with log n/beta_n->kappa, define S,L,H,Lambda,r,m by (RA.1). Then (RA.2) and the total-variation approximation in (RA.6) hold. When r>0, the intrinsic Gaussian parameters are defined from the distribution **conditioned on S**, and the eigenvalue conclusion in (RA.6) holds as well. When r=0, H_n is the point mass at n x0 and no covariance assertion is made. No moment of the unconditioned p_beta is assumed.

If an initial energy has a nonzero minimum, first subtract that minimum and use the resulting excitation energy in the statement; subtracting it leaves p_beta unchanged.

Proof. Summability makes each bounded energy sublevel finite: infinitely many points of energy at most R would already force the partition sum at beta0 to diverge. Thus S is finite and contains x0. There is a smallest energy E_next outside S, and it is strictly greater than kappa. To see attainment, choose any point outside S with some energy a; the finitely many points in the sublevel E<=a contain a minimizer of the complementary energy. The absence of an energy equal to kappa makes the inequality strict. The largest active energy E_max is strictly below kappa as well.

For beta>=beta0 the full inactive mass is at most

    exp[-(beta-beta0)E_next]
                    sum_x exp(-beta0 E(x))
       <=C exp(-beta E_next),

because the partition normalizer is at least the ground weight one. This gives (RA.11). The truncated law has fixed finite support and obeys the same lower bounds on its ground and smallest active probabilities used in (RA.12). Its moments therefore exist irrespective of the moments of the original law. Lemma RA.1 applies in the intrinsic lattice, and the overlap and positive-Gaussian arguments in Sections 4–5 are purely geometric. They prove the stated conclusions without any other property of E. QED.

Thus rank-deficient approximation can be treated for substantially more general energies than quadratic forms. The result uses a vanishing total probability of observing any inactive sample, so it never replaces an unconditioned mean or covariance by a finite quantity that might not exist.

### 9. Scope and provenance

The finite-support local limit, Smith normal form, Gaussian Poisson summation, and clipping variation estimates are established ingredients. The full-rank activated-lattice theorem and the anisotropic clipping argument are established in Parts VII--VIII. The new step is their exact treatment in a lower-dimensional saturated plane, with a subprobability restriction for every competing shape and a positive ambient Gaussian upper approximation. It removes the former rank exclusion rather than assuming the missing covariance directions diverge.

Corollary RA.4 spells out the general Gibbs version; quadratic energies guarantee its hypotheses. No statement is made here for a changing active set at a critical equality scale, a moving quadratic form, or constants uniform as a center approaches a phase boundary.

The proofs above use the saturation result of Part XV, with its hypotheses checked explicitly.


---

## Part XV. Exact activation barrier and primitive lattices

*Exact activated barrier from a short-vector saturation criterion*

The statements here concern activated lattices. They do **not** identify the exact global convex-extension recovery exponent of the original five-dimensional form. The quantitative global-recovery proof and the geometric lower bound are given separately in Parts XI--XII.

### 1. Statement of the new result

Let Q be a positive-definite quadratic form on R^d, and put

    V_Q={b: E_b(x):=Q[x]-2b^TQx>=0 for all x in Z^d}.

Thus zero is a ground point for every b in V_Q. For kappa>0 define the
activated lattice

    L_{b,kappa}=span_Z {x in Z^d:E_b(x)< kappa}.

As in the accompanying geometric note, let B_act(Q) be the supremum of
the positive noncritical levels kappa at which some b in V_Q has a
full-rank proper activated sublattice. The supremum of an empty set is
taken to be zero. A noncritical level means kappa is not an excitation
energy at the chosen center.

For the original five-dimensional form

    B=(e1,e2,e3,e4,(1,1,1,1,2)^T),
    Q=B^{-T}(I_5+J_5)B^{-1}/2,

the exact answer is

    B_act(Q)=1/2.                                               (SB.1)

More strongly, for every b in V_Q and every kappa>=1/2, including
critical levels, L_{b,kappa} is primitive in its real span, at every
rank. In particular a full-rank L_{b,kappa} equals Z^5. This arithmetic
statement alone does not assert exact shape of a convolution with a
rank-deficient activated set. Every positive kappa<1/2 does occur in
a noncritical phase with a full-rank activated lattice of index two.

The proof uses a general criterion stated next. It separates an exact
statement about activation geometry from the still unresolved finite-n
convex-extension question in the interval between the known recovery
exponents 1/2 and 3/4.

### 2. A general saturation criterion

Let S be a finite symmetric subset of Z^d excluding zero, and suppose:

1. S generates Z^d as an additive group.
2. All s in S have the same energy Q[s]=gamma>0.
3. Every d linearly independent members of S form a Z-basis of Z^d.

The third condition is the precise full-rank unimodularity condition used
here. It does not assert that every minor in every order is 0 or ±1.

Let r_S(y) be the shortest number of S-steps whose sum is y, with
r_S(0)=0. Define the energy deficit

    delta_S=max_{y in Z^d} {gamma r_S(y)-Q[y]}.                  (SB.2)

This maximum is finite and attained. Indeed choose fixed S-word
expressions for each coordinate vector. Symmetry then gives
r_S(y)<=C||y||_1. The positive quadratic Q[y] eventually dominates this
linear bound, so the expression in (SB.2) tends to minus infinity as
||y|| tends to infinity. It is zero at y=0 and at every s in S, and
therefore delta_S>=0.

**Theorem SB (short-vector saturation).** Under the three assumptions,
for every b in V_Q and every positive kappa>=delta_S, the activated
lattice is saturated in its real span:

    L_{b,kappa}=Z^d intersect span_R(L_{b,kappa}).              (SB.3a)

In particular a full-rank activated lattice is the whole lattice Z^d.

**Proof.** Write L=L_{b,kappa}. For any activated y choose a shortest
representation

    y=s_1+...+s_r,       s_j in S,       r=r_S(y).

The excitation energy is a quadratic term plus a linear term. Hence

    sum_j E_b(s_j)
      =gamma r-2b^TQy
      =E_b(y)+gamma r-Q[y]
      <=E_b(y)+delta_S
      < kappa+delta_S<=2kappa.                                 (SB.3)

Every E_b(s_j) is nonnegative because b is a ground-point center. Thus
at most one of the step occurrences can have energy at least kappa.
Every other step is activated and belongs to L. If one step is not
activated, subtract the other steps from y in L; this puts that last
step in L as well.

It follows that every activated generator y is a sum of members of
S intersect L. Therefore

    L=span_Z(S intersect L).                                  (SB.4)

Choose a maximal linearly independent subset T of S intersect L.
Equation (SB.4) says it spans the real span of L. Extend T to d
linearly independent vectors chosen from S, which is possible since S
spans R^d. By assumption the resulting d vectors form an integer basis
of Z^d. In the coordinates of that basis, an integer vector in span_R T
has zero coordinates on the added basis vectors. Consequently

    Z^d intersect span_R T=span_Z T subset L
                          subset Z^d intersect span_R T.

Equality proves (SB.3a) at every rank, including zero. The full-rank
case gives L=Z^d. The case y=0 in the earlier decomposition uses the
empty representation and causes no exception. QED.

The theorem proves the bound B_act(Q)<=delta_S whenever such an S
exists. It neither asserts that this bound is attained for an arbitrary
Q nor supplies exact finite-n convex extensibility.

### 3. The five-dimensional lattice in homogeneous coordinates

For x in Z^5 put

    lambda=B^{-1}x,
    y=(-sum_i lambda_i,lambda_1,...,lambda_5).

Then sum_{i=0}^5 y_i=0 and

    Q[x]=|y|^2/2.                                             (SB.5)

The image lattice is

    Lambda={y in Z^6:sum_i y_i=0}
       union {y in (Z+1/2)^6:sum_i y_i=0}.                     (SB.6)

For example, lambda_i=x_i-x_5/2 for i<=4 and lambda_5=x_5/2,
so all six homogeneous coordinates have the claimed common parity.
Conversely any vector in (SB.6) maps back to an integer x through

    x_i=y_i+y_5 (i<=4),       x_5=2y_5.

The twenty shortest vectors are exactly

    S_y={s in {±1/2}^6:sum_i s_i=0}.                          (SB.7)

Each has three plus signs and three minus signs and Q-energy 3/4.
A nonzero integral vector of sum zero has squared norm at least two;
a half-integral vector has squared norm at least 6/4, with equality
precisely in (SB.7). In the original coordinates the twenty vectors are
±(e_i,1) and ±(e_i+e_j,1), with 1<=i< j<=4 for the second type.

Denote their inverse image in Z^5 by S. They generate the lattice: a
difference (e_i+e_j,1)-(e_i,1) gives (e_j,0), and then (e_1,1)-(e_1,0)
gives the fifth coordinate vector.

### 4. Exact shortest-word length and the energy deficit

For y in Lambda set

    r=2||y||_infinity.

The number r is a nonnegative integer. For any representation using
shortest steps, each step has sup norm 1/2, so at least r steps are
necessary. They are also sufficient:

**Lemma SB.1.** Every y in Lambda is the sum of exactly
2||y||_infinity shortest steps.

**Proof.** The case y=0 is immediate. Otherwise define six integers

    d_i=y_i+r/2,        0<=d_i<=r,        sum_i d_i=3r.

We construct r binary rows of length six, each with exactly three ones,
whose column sums are the d_i. There are at least three positive d_i,
and at most three equal to r. Choose three positive entries including
all entries equal to r, and subtract one from each. The new entries
are nonnegative, at most r-1, and sum to 3(r-1). Repeat the argument.
After r steps all entries are zero. Subtracting 1/2 from each binary
row yields a member of S_y. The sum of those r rows is exactly y.
QED.

Thus r_S(x)=2||y||_infinity under the lattice identification. To compute
the maximal energy deficit, write M=||y||_infinity. For a nonzero integral
y, choose a coordinate of magnitude M. The other coordinates sum to
its negative, so their squared sum is at least M. Therefore

    Q[x]>= (M^2+M)/2
          =3M/2-1/2+(M-1)^2/2.

For a half-integral y, the other five squared coordinates sum to at
least 5/4. Hence

    Q[x]>=M^2/2+5/8
          =3M/2-1/2+(M-3/2)^2/2.

In both cases

    Q[x]>= (3/4) r_S(x)-1/2.                                 (SB.8)

Equality in the deficit is attained at the physical point x=e_1:
its homogeneous coordinates are (-1,1,0,0,0,0), its shortest-word length
is two, and Q[e_1]=1. Consequently

    delta_S=max_x{(3/4)r_S(x)-Q[x]}=1/2.                     (SB.9)

This is an exact maximum over the entire infinite lattice, not a finite
enumeration or a numerical estimate.

### 5. Full-rank unimodularity of the shortest vectors

Choose the ten vectors in (SB.7) with y_0=-1/2, one from each opposite
pair. Introduce the linear coordinate map

    d_i=-y_0-y_i,             1<=i<=5.

It is a lattice isomorphism between Lambda and the even-sum lattice

    D_5={d in Z^5:sum_i d_i is even}.

Indeed sum_i d_i=-4y_0 is even, and conversely, for d in D_5, set

    r=(sum_i d_i)/2,
    y_0=-r/2,       y_i=r/2-d_i.

This gives a vector in Lambda and the inverse original coordinates

    x_i=r-d_i-d_5 (i<=4),       x_5=r-2d_5.

A shortest vector with y_0=-1/2 has two entries y_i=-1/2 among i=1,...,5.
It therefore maps to a column e_i+e_j, an unsigned edge-incidence column
of the complete graph K5. The opposite shortest vectors map to the
negatives of these columns.

Consider any five linearly independent shortest vectors. Reorienting
their signs does not affect their generated lattice. Their degree
columns are five distinct edges of a simple graph on five vertices,
with a nonsingular square unsigned incidence matrix A.

For completeness, the determinant of such a matrix has absolute value
two. After ordering vertices and edges by connected components, the
matrix has rectangular diagonal blocks. Since the total number of
rows and columns is the same and the whole matrix is nonsingular,
each component has equal numbers of vertices and edges and its block
is nonsingular. Each component is therefore unicyclic. An even cycle
would be bipartite and give an alternating-sign row dependence, so its
cycle must be odd. Each odd-unicyclic component contains at least three
vertices. With only five vertices there can be only one such component.
Expanding along leaf rows reduces its determinant to that of its odd
cycle. The unsigned incidence matrix of an odd cycle has determinant
of absolute value two (the two cyclic permutation terms add).

All columns of A belong to D_5, whose index in Z^5 is two. Since
|det A|=2, those columns form a basis of D_5. Transporting this basis
back through the lattice isomorphism gives a basis of the original
Z^5. Thus every five linearly independent shortest vectors form an
integer basis, precisely the unimodularity hypothesis of Theorem SB.

Theorem SB and (SB.9) now prove, at every rank:

    for every b in V_Q and kappa>=1/2,
    L_{b,kappa}=Z^5 intersect span_R L_{b,kappa};
    in particular rank L_{b,kappa}=5 implies L_{b,kappa}=Z^5. (SB.10)

This includes critical levels because the proof uses the strict
activation inequality E_b(x)< kappa directly and does not use an
asymptotic activation theorem. For a general common center one first
subtracts any integer ground point; the same statement then holds for
the lattice generated by activated differences from that ground point.

### 6. Index-two phases approach the barrier from below

It remains to prove the reverse inequality in (SB.1). Put

    c=(1,1,1,1,1)/3,       b=(1-a)c,       0< a<1/2.

Use affine barycentric coordinates

    ell_0=1-sum_i lambda_i=1+y_0,
    ell_i=lambda_i=y_i  (1<=i<=5).

Their sum is one, and they are either all integral or all half-integral.
The exact excitation energy relative to zero is

    E_a(ell)=(|ell|^2-1)/2+a(1-ell_0).                       (SB.11)

The six barycentric vertices ell=e_j correspond to the physical points
0,v_1,...,v_5, where v_i are the columns of B. Their energies are zero
at 0 and a at the other five vertices.

The first half-integral shell has four +1/2 entries and two -1/2
entries. Its energy is 1/4+a/2 if ell_0=+1/2, and 1/4+3a/2 if
ell_0=-1/2. Every other lattice point has energy at least one. Here is
an all-shell verification of the last statement.

- For integral ell outside the six vertices with ell_0<=1, the squared
  norm is at least three and the tilt term is nonnegative.
- For integral ell_0=t>=2, the remaining coordinates have squared sum
  at least t-1. Since a<=1/2, (SB.11) is at least (t^2-1)/2>=3/2.
- A half-integral ell outside the first shell has squared norm at
  least 7/2. If ell_0<=1/2, its tilt term is nonnegative and the energy
  is at least 5/4.
- For half-integral ell_0=t>=3/2, the other five squares sum to at
  least 5/4. Using a<=1/2 in (SB.11) gives the lower bound
  (t-1/2)^2/2+1/2>=1.

These cases exhaust the infinite lattice. They also show that zero is
the unique ground point, so the chosen b lies in V_Q.

For every

    a< kappa<1/4+a/2,

the activated set is exactly {0,v_1,...,v_5}. It has full-rank span
B Z^5 of index det B=2. The level is noncritical, since no energy
lies between the displayed strict bounds.

For any prescribed 0< kappa<1/2, choose a satisfying

    max{0,2kappa-1/2}< a< min{kappa,1/2}.

This interval is nonempty, and the preceding index-two phase applies.
Thus every positive kappa<1/2 contributes to B_act(Q), proving
B_act(Q)>=1/2. Combining this with (SB.10) proves B_act(Q)=1/2. QED.

### 7. Consequences and the remaining gap

The lower geometric invariant in the accompanying recovery theorem is
therefore evaluated exactly for this example:

    B_act(Q)=1/2,              R_gen(Q)=3/4.

The general saturation theorem explains why the first value is 1/2:
it is the maximal deficit between the energy of a shortest-vector word
and the quadratic energy of its endpoint, together with the full-rank
unimodularity of those shortest vectors.

For noncritical levels at or above 1/2, the activated-lattice theorem
consequently gives a zero shape-distance plateau whenever the activated
set is full rank. This statement is about approximation and saturation.
It does not turn that zero distance into an exact convex extension of
the finite convolution. In particular rank-deficient activation regimes,
critical compound-Poisson limits, and perturbations of their finite
Jensen inequalities remain possible sources of an obstruction above
the geometric barrier.

The quantitative global interpolation proof separately gives the upper
recovery exponent 3/4. The present result does not improve that upper
exponent or prove a sharp recovery exponent of 1/2. It computes the
activated-lattice barrier exactly and provides a general sufficient
criterion for its saturation. These conclusions concern the stated
activation problem and do not assert a sharp exact-recovery theorem.


---

## Part XVI. Conditional sharp exponent and exact certificate format

*A finite noncollinear certificate would determine the recovery exponent*

This note records a conditional consequence of the proved K5 Poisson transfer and Theorem GU. It neither supplies a Jensen counterexample nor claims that one exists.

For a feasible degree vector d in the even-sum lattice D5, write

\[
 C(d)=\sum_{A m=d}\frac1{\prod_e m_e!}>0,
 \qquad r(d)=\tfrac12\sum_i d_i,
\]

where A is the unsigned K5 incidence matrix. Every coefficient is rational, since its fiber is finite and every edge multiplicity is at most r(d).

### Conditional sharp-exponent conclusion

If C violates any finite Jensen inequality at a feasible integer barycenter, then both the ordinary and the strongly convex eventual recovery thresholds for the five-dimensional quadratic form satisfy

\[
 \lim_{\beta\to\infty}\frac{\log N_{\rm rec}(\beta)}{\beta}
 =\frac34.
 \tag{CW.1}
\]

**Proof.** Fix any kappa in (1/2,3/4). Along n_beta=floor(exp(kappa beta)), the critical Poisson transfer theorem applies with limiting intensity one. A fixed strict finite Jensen violation persists at its finitely many positive-mass lattice points for every sufficiently large beta. Exponential tilting then gives exact nonextendibility at every common center. Consequently N_rec(beta)>n_beta, for either threshold, and the lower limiting exponential rate is at least kappa. This is true for every kappa<3/4, so the lower limit is at least 3/4. Theorem GU gives an upper limit at most 3/4. These inequalities prove (CW.1). QED.

### Bounded-arity, exact certificates

If a strict finite Jensen violation exists, one exists using between three and six distinct noncollinear feasible degree vectors and positive rational weights.

**Proof.** Start with any finite violating set of degree vectors d^(1),...,d^(s), with integer barycenter d_bar. On the compact polytope of weights satisfying

\[
 \alpha_j\ge0,\quad \sum_j\alpha_j=1,\quad
 \sum_j\alpha_j d^{(j)}=\bar d,
\]

maximize the linear objective sum_j alpha_j log C(d^(j)). Its maximum is attained at an extreme point and is at least the strictly violating value. The constraint matrix has at most six independent rows, so an extreme point has at most six positive coordinates. Those positive weights solve a nonsingular subsystem with integer coefficients and are rational. Repeated degree vectors can be merged and zero weights discarded. One or two points cannot violate the proved collinear Jensen inequalities, nor can a larger collinear set. Hence a certificate must use at least three noncollinear points. QED.

Writing the rational weights as a_j/N with positive integers a_j summing to N, the exact conditions are

\[
 \sum_j a_j d^{(j)}=N\bar d,
 \qquad
 C(\bar d)^N<\prod_j C(d^{(j)})^{a_j}.
 \tag{CW.2}
\]

All quantities in (CW.2) are rational, so a candidate can be certified by integer arithmetic after clearing denominators. There is no bound here on the degrees, the denominator N, or the search complexity. Finite searches without a violation do not prove the full Jensen property. A proof that all Jensen inequalities hold would also not prove the exponent-1/2 recovery theorem, because the latter requires uniform control of all finite-temperature tilted phases.


---

## Reading guide to Parts XI--XIII

*Activated lattices, optimal shape approximation, and quantitative exact recovery*


### Quantitative recovery and the remaining coefficient problem

Theorem GU proves a positive global recovery bound for every fixed positive-definite quadratic form Q in every fixed dimension. Let gamma(Q)=R_gen(Q) be the least quadratic energy at which lattice vectors generate the full integer lattice. If n exp(-gamma(Q) beta) >= K_Q log(n+1), the convolution has an exact positive smooth interpolation whose negative logarithm has Hessian bounded below by c_Q I/n at every real point. In particular its eventual recovery threshold is at most C_Q(beta+1) exp(gamma(Q) beta). The proof controls all exponential tilts through relative moment estimates, centered Fourier first/second derivative cancellations, and the inverse-mean-map chain rule. The fixed-beta existence result in the retained baseline is not recounted as new.

The geometric lower bound B_act(Q), obtained from full-rank proper activated lattices, and the upper bound R_gen(Q) give an explicit general sandwich for the recovery exponent. Both geometric quantities are exactly finitely computable for rational Q; this does not claim polynomial complexity or equality of the bounds. For the five-dimensional example, the rigorous exponent bracket is [1/2,3/4]. The matching exponent remains unresolved.

A critical tilted limit in the interval (1/2,3/4) is exactly the degree law of ten independent Poisson counts on K5. Full noncollinear Jensen concavity of its explicit factorial coefficients is a necessary condition for the proposed exponent-1/2 recovery theorem. All collinear inequalities follow from an existing unimodular-fiber theorem by replicated columns; a standard M-concavity shortcut is disproved by an exact small coefficient example. Neither the full coefficient inequality nor the sharp recovery theorem is claimed.

Parts VII--X below develop the quotient approximation and global obstruction results used here, and Parts I--VI contain their foundational results and full proofs.


---

## Part XI. Quantitative all-center exact recovery

*Quantitative global recovery and the remaining critical Poisson problem*

The sharp upper exponent 1/2 for the original five-dimensional form is **not proved**. The complete argument below gives its explicit upper exponent 3/4 and a quantitative transfer principle for possible stronger obstructions from a critical compound-Poisson limit.

### 1. Result and its precise scope

For a fixed positive-definite symmetric form Q on R^d, write

    p_{beta,b}(k) proportional to exp(-beta Q[k-b]),  k in Z^d.

Define the lattice-generation energy

    gamma(Q) = min {r>0 : span_Z {s in Z^d : Q[s]<=r}=Z^d}.

This minimum exists and is positive: the coordinate basis supplies a finite
upper bound and coercivity makes each bounded-energy set finite.

**Theorem GU (quantitative all-center exact recovery).** There are positive
constants K_Q and C_Q, depending only on Q and d, such that, for beta>=1,

    n exp(-gamma(Q) beta) >= K_Q log(n+1)

implies that the negative logarithm of p_{beta,b}^{*n} has a finite
strongly convex extension V on R^d with exp(-V) integrable, for every
common center b.
The strong-convexity modulus can be chosen at least c_Q/n. In particular
the eventual recovery threshold satisfies

    N_rec(beta;Q) <= C_Q (beta+1) exp(gamma(Q) beta),

after increasing C_Q to account for integer rounding.

For the original form

    B=(e1,e2,e3,e4,(1,1,1,1,2)^T),
    Q=B^{-T}(I_5+J_5)B^{-1}/2,

the twenty shortest nonzero vectors are

    ±(e_i,1)                  (1<=i<=4),
    ±(e_i+e_j,1)              (1<=i< j<=4),

where the first component in this notation is a vector in Z^4. All have
energy 3/4. They generate Z^5: subtracting (e_i,1) from (e_i+e_j,1)
gives (e_j,0), and then subtracting (e_1,0) from (e_1,1) gives the fifth
coordinate vector. There are no smaller nonzero vectors, as follows from
the homogeneous coordinates in Section 5. Therefore gamma(Q)=3/4 and

    limsup_{beta->infinity} log N_rec(beta;Q)/beta <= 3/4.

Together with the existing moving-tilt obstruction, this yields the
rigorous bracket

    1/2 <= liminf log N_rec(beta;Q)/beta
        <= limsup log N_rec(beta;Q)/beta <= 3/4.

The upper theorem controls all real interpolation points and hence all
lattice sites, phases, and directions. It is not merely an approximation
in total variation. It does not settle whether the lower endpoint 1/2,
the upper endpoint 3/4, or an intermediate value is the true exponent.

### 2. Uniform estimates for the tilted family

Fix Q and put gamma=gamma(Q) and m=exp(-gamma beta). Constants in this
proof may depend on Q and d but not on beta>=1, the tilt, or n.

Take a finite set S containing one representative of each pair ±s of
nonzero vectors of energy at most gamma. It generates Z^d after adjoining
negatives, and sign changes of its individual elements do not change the
generated group.

#### 2.1 Reduction to a compact Voronoi cell

Every center can be translated by an integer ground point so that zero
is a nearest lattice point. The resulting center lies in the compact cell

    V={b: E_b(x):=Q[x]-2 b^T Q x >=0 for every x in Z^d}.

Compactness follows already from the inequalities for ±e_j. For b in V,
the unnormalized ground weight is one. Uniform coercivity gives

    E_b(x) >= a|x|^2-C,

and hence a uniform bound on sum_x exp(-E_b(x)). Since E_b>=0, the
normalizing constant at every beta>=1 is bounded by this same bound.
Thus the ground probability is at least c>0.

For each s in S choose its sign so that b^T Q s>=0. Then

    0 <= E_b(s) <= Q[s] <= gamma,

so every selected atom has probability at least c m. Sign changes leave
both the group generated by S and each matrix ss^T unchanged.

Let X have the tilted lattice-Gaussian law after this integer translation,
mu=E X, Z=X-mu, and Sigma=Cov(X). Set M=E(XX^T). The independent-copy
identity, or Cauchy--Schwarz on X!=0, gives

    p(0) M <= Sigma <= M.

The selected atoms and uniform Gaussian tails therefore imply

    c m I <= Sigma <= C I.                                      (GU.1)

For a sufficiently large fixed R_0, uniform coercivity also gives

    E_b(x) >= gamma+a'|x|^2,             |x|>=R_0,

with a'>0. Consequently the probability of each such x is at most
m exp(-a'|x|^2), uniformly in beta>=1. This relative tail estimate is
stronger than a mere bound on ordinary moments.

#### 2.2 Moments relative to covariance

For every fixed nonnegative integer r and every vector v,

    E[|Z|^r (v dot Z)^2] <= C_r v^T Sigma v.                     (GU.2)

To prove this first with X in place of Z, split at a sufficiently large
fixed radius. The interior contribution is at most R^r v^T M v. The
exterior contribution is at most

    |v|^2 m sum_{|x|>R}|x|^{r+2} exp(-a'|x|^2)
       <= C_r m |v|^2 <= C'_r v^T Sigma v.

Use M<=c^{-1}Sigma to control the first term. Centering does not destroy
the estimate: mu and all fixed moments of X are uniformly bounded,
(v dot mu)^2<=v^T Mv, and the inequalities
|X-mu|^r<=C_r(|X|^r+|mu|^r) and
(v dot (X-mu))^2<=2(v dot X)^2+2(v dot mu)^2 finish the proof.

Write Y=Sigma^{-1/2}Z. Equations (GU.1)--(GU.2) imply, for example,

    E[|h dot Y| |z dot Y|^2] <= C m^{-1/2}|h||z|^2,
    E[|h dot Y| |w dot Y| |z dot Y|^2]
                              <= C m^{-1}|h||w||z|^2.          (GU.3)

Indeed, bound one or two factors |h dot Y| pointwise by
C m^{-1/2}|h||Z| and apply (GU.2) to the remaining square.
Similarly the standardized third cumulant tensor obeys

    |E[(h dot Y)(w dot Y)(z dot Y)]|
                              <= C m^{-1/2}|h||w||z|.          (GU.4)

#### 2.3 Characteristic-function bounds

Let phi(theta)=E exp(i theta dot X) and
psi(theta)=E exp(i theta dot Z). Their moduli agree. There is a fixed
ball B about zero in the torus [-pi,pi]^d such that

    |psi(theta)| <= exp(-c theta^T Sigma theta),    theta in B,
    |psi(theta)| <= exp(-c m),                    theta outside B. (GU.5)

For the first bound, choose a fixed radius R so large that the second
moment matrix of the tail |X|>R is at most M/2. The relative tail estimate
and M>=Sigma>=c m I justify this choice uniformly. The identity

    1-|phi(theta)|^2
      >=2 p(0) sum_x p(x)[1-cos(theta dot x)]

and 1-cos u>=c u^2 on a bounded neighborhood of zero then control
theta^T M theta on |theta|<=c/R, hence theta^T Sigma theta.

For the second bound, retain only the selected signed vectors in S.
The function sum_{s in S}[1-cos(theta dot s)] has no zero on the torus
except zero because S generates the whole lattice. Its minimum away
from B is positive; signs do not change it. Their probabilities are at
least c m. This proves the second estimate.

These estimates are global in the original center: integer translation
does not change Sigma, the centered characteristic function, or (GU.2).

### 3. A positive C^2 saddlepoint integral with uniform derivative control

Use the natural exponential parameter t for the family based at center
zero, and write

    K_beta(t)=log E_{p_{beta,0}} exp(t dot X),
    mu(t)=grad K_beta(t),       Sigma(t)=Hess K_beta(t),
    psi_t(theta)=E_t exp(i theta dot (X-mu(t))),
    J_n(t)=(2pi)^{-d} integral_{[-pi,pi]^d} psi_t(theta)^n dtheta.

The integral is real by conjugation symmetry. It is smooth in t by the
Gaussian tails. We will show that there are fixed K,C,c>0 such that

    n m >= K log(n+1)                                            (GU.6)

implies

    c A_n(t) <= J_n(t) <= C A_n(t),
    A_n(t)=n^{-d/2}(det Sigma(t))^{-1/2},                         (GU.7)

and, at any base t, for the fixed natural-parameter directions
v=Sigma(t)^{-1/2}h and w=Sigma(t)^{-1/2}g,

    |D_v log J_n(t)| <= C m^{-1/2}|h|,
    |D_v D_w log J_n(t)| <= C m^{-1}|h||g|.                      (GU.8)

The vectors v,w in these derivatives are held fixed at the base point;
one does not differentiate the normalization matrix in (GU.8).

#### 3.1 Positivity and the integral scale

Put theta=n^{-1/2}Sigma^{-1/2}z. For z in a fixed bounded set, Taylor's
formula and (GU.3) give

    psi_t(theta)=1-|z|^2/(2n)
                    +O(|z|^3/(n^{3/2}sqrt(m))).

Thus psi_t(theta)^n tends to exp(-|z|^2/2) uniformly on bounded z sets
whenever n m tends to infinity. On the transformed near region the first
bound in (GU.5) supplies the integrable majorant exp(-c|z|^2). The
transformed region contains every fixed ball once n m is sufficiently
large, by the smallest-eigenvalue bound in (GU.1).

The absolute contribution of the far region, divided by A_n(t), is at
most

    C n^{d/2} exp(-c n m),

using the upper covariance bound. Choose a fixed large z-radius first,
so the Gaussian majorant tail is small. Then choose K in (GU.6) large
enough to make the bounded-z Taylor error and the displayed far error
small. This proves that J_n/A_n stays between two positive constants;
in particular the integral is positive, not just asymptotically real.
Increasing K also ensures n>=4. This proves (GU.7).

#### 3.2 Differentiating the centered characteristic function

At the base t write Z=X-mu, A=theta^T Sigma v, and
B'=theta^T Sigma w. Direct exponential-family differentiation gives

    D_v psi=E[(v dot Z) exp(i theta dot Z)]-i A psi,

and

    D_v D_w psi
      =E[((v dot Z)(w dot Z)-v^T Sigma w)exp(i theta dot Z)]
       -i B' E[(v dot Z)exp(i theta dot Z)]
       -i A E[(w dot Z)exp(i theta dot Z)]
       -i theta dot K_3(v,w,.) psi -A B' psi,                   (GU.9)

where K_3 is the third derivative tensor of K_beta, equivalently the
third centered moment tensor. All first-order terms in theta cancel.

For the first derivative, an explicit useful cancellation is

    D_v psi
      =E[(v dot Z)(exp(i theta dot Z)-1-i theta dot Z)]
         + i A(1-psi).

Since |1-psi|<=E(theta dot Z)^2/2, (GU.3) implies, on theta in B and
with theta=n^{-1/2}Sigma^{-1/2}z,

    |D_v psi| <= C |h||z|^2/(n sqrt(m)).                       (GU.10)

To see that the apparently extra cubic term is harmless, note that
|z|/sqrt(n)=|Sigma^{1/2}theta| is bounded uniformly on B.

For the second derivative, subtract the constant and linear Taylor
terms from the first expectation in (GU.9). The linear term is exactly
i theta dot K_3(v,w,.), which cancels its displayed counterpart up to
the factor 1-psi. The remaining fourth-moment term is bounded by
(GU.3); the three terms involving A and B' are bounded using
|E[(v dot Z)(exp(i theta dot Z)-1)]|<=|h||z|/sqrt(n).
Equations (GU.3)--(GU.4) then yield

    |D_v D_w psi| <= C |h||g||z|^2/(n m).                     (GU.11)

This proves the necessary cancellation without estimating a centered
derivative by an uncancelled term of order n.

The product rule, (GU.5), and n>=4 now give, on the near region,

    |D_v(psi^n)|
       <= C |h| m^{-1/2}|z|^2 exp(-c'|z|^2),
    |D_v D_w(psi^n)|
       <= C |h||g| m^{-1}(|z|^2+|z|^4) exp(-c'|z|^2).        (GU.12)

For completeness, the derivatives of psi on the entire torus obey the
rough bounds C|h| and C|h||g|, respectively. The first follows from
E|v dot Z|<=|h| and |Sigma v|<=C|h|. For the second use (GU.9), together
with

    |K_3(v,w,.)|
       <= E[|Z||v dot Z||w dot Z|] <= C|h||g|,

which follows from (GU.2) and Cauchy--Schwarz. Thus the far-region
derivatives of psi^n are bounded by

    C n |h| exp(-c' n m),
    C n^2 |h||g| exp(-c' n m).

After division by A_n, these tend to zero under (GU.6) with K increased
if necessary; choose c'K>d/2+3. Integrating (GU.12) gives

    |D_v J_n(t)|/A_n(t) <= C m^{-1/2}|h|,
    |D_v D_w J_n(t)|/A_n(t) <= C m^{-1}|h||g|.

Here A_n(t) is evaluated at the base point and is not differentiated in
these two displays. Combining these estimates with (GU.7) and

    D log J=(D J)/J,
    D^2 log J=(D^2 J)/J-(D J)(D J)/J^2

proves (GU.8). No differentiated Edgeworth remainder is assumed.

### 4. Construction of the exact strongly convex extension

For each fixed beta the map t->mu(t) is a smooth bijection of R^d onto
R^d. Its Jacobian is the positive-definite covariance. To verify global
surjectivity, complete the square:

    K_beta(t)=t^T Q^{-1}t/(4 beta)
                 +log Theta_beta((2 beta Q)^{-1}t)-log Theta_beta(0),

where Theta_beta(b)=sum_k exp(-beta Q[k-b]) is positive, smooth, and
Z^d-periodic. For fixed beta its logarithm is bounded. Thus K_beta is
superlinear; minimizing K_beta(t)-u dot t gives a unique t for each u.
The inverse is smooth by the inverse function theorem.

Let t(x) be the unique solution n mu(t(x))=x, let I_beta be the Legendre
transform of K_beta, and define

    F_n(x)=exp[-n I_beta(x/n)] J_n(t(x)),
    V_n(x)=-log F_n(x)=n I_beta(x/n)-log J_n(t(x)).

Under (GU.6), F_n is finite, positive, and smooth everywhere. At every
integer k, exponential tilting followed by Fourier inversion gives

    p_{beta,0}^{*n}(k)
       =exp[n K_beta(t)-t dot k]
          (2pi)^{-d} integral phi_t(theta)^n exp(-i theta dot k)dtheta.

Take t=t(k); then k=n mu(t) and the integral is exactly J_n(t).
Therefore F_n(k)=p_{beta,0}^{*n}(k), with no approximation at lattice
sites.

It remains to verify global strong convexity. Set R(t)=-log J_n(t),
and fix a real interpolation point x and direction a. Write

    h=Sigma^{-1/2}a,       v=Sigma^{-1}a=Sigma^{-1/2}h,

at t=t(x). The inverse mean-map differentiation gives

    D_x t[a]=v/n,
    D_x^2 t[a,a]=-Sigma^{-1} K_3(v,v,.)/n^2.

Hence

    D_x^2(R(t(x)))[a,a]
      =n^{-2}{D_t^2R[v,v]
                    -D_tR[Sigma^{-1}K_3(v,v,.)]}.

By (GU.4),

    |Sigma^{-1/2}K_3(v,v,.)|<=C m^{-1/2}|h|^2.

Use this and (GU.8) to obtain

    |D_x^2(R(t(x)))[a,a]|
       <= C |h|^2/(n^2 m)
       = C a^T Sigma^{-1}a/(n^2 m).                           (GU.13)

The Legendre-transform contribution has exact Hessian Sigma^{-1}/n.
Increasing K once more ensures C/(n m)<=1/2. Equations (GU.1) and
(GU.13) therefore imply, for all real x,

    Hess V_n(x) >= (2n)^{-1}Sigma(t(x))^{-1} >= c_Q I/n.       (GU.14)

Thus V_n is a finite strongly convex extension, and exp(-V_n) is
integrable because a globally strongly convex function has a quadratic
lower bound after subtracting its tangent plane at any point.

Changing the common center from zero to b is an exponential tilt with
parameter t_b=2 beta Qb. The exact extension for that center is

    F_{n,b}(x)=F_n(x) exp(t_b dot x-n K_beta(t_b)).

Its negative logarithm differs from V_n by an affine function. The same
strong-convexity bound and integrability therefore hold for every b.

Finally choose a sufficiently large constant A_Q so that

    A_Q >= K_Q[gamma(Q)+1+log(2 A_Q)].

For n at least A_Q(beta+1)exp(gamma beta), the condition (GU.6) follows
at the lower endpoint from the elementary logarithm bound; it continues
to hold for larger n because n/log(n+1) is increasing. Enlarging the
constant handles integer rounding. This proves Theorem GU. QED.

### 5. A critical compound-Poisson family in the unresolved interval

We now return to the original five-dimensional Q. Define homogeneous
coordinates

    lambda=B^{-1}x,      y=(-sum_i lambda_i,lambda_1,...,lambda_5).

Then sum_{i=0}^5 y_i=0 and Q[x]=|y|^2/2. The image lattice is exactly

    Lambda={y in Z^6:sum y_i=0}
             union {y in (Z+1/2)^6:sum y_i=0}.

The shortest vectors are the twenty sign vectors with three entries
+1/2 and three entries -1/2. A nonzero integral vector has squared norm
at least two; a nonzero half-integral vector has squared norm at least
3/2. This also proves the shortest-vector assertion used in Section 1.

Let c=(1,1,1,1,1)/3. The identity 2 c^TQx=-y_0 gives, for b=h c,

    E_h(x)=Q[x-b]-Q[b]=|y|^2/2+h y_0.

Fix 1/2< kappa<3/4 and set

    h=3/2-2 kappa,             b_kappa=h c.

Here 0< h<1/2. Exactly ten shortest vectors have y_0=-1/2, and each has
energy kappa. Denote them by A. The other ten shortest vectors have
energy 3/2-kappa. Every other point has energy at least

    E_2(kappa)=min{2 kappa-1/2,3/2-kappa}>kappa.                (GU.15)

To check the infinite part of this assertion, for an integral vector
with y_0=-r, r>=1, use sum_{i>0}y_i^2>=r to obtain
E_h>=r(r+1)/2-hr>=1-h=2 kappa-1/2. For y_0>=0, a nonzero integral
vector has energy at least one. For a half-integral vector outside the
twenty shortest ones with |y_0|=1/2, the next squared norm is at least
7/2. For |y_0|>=3/2, the remaining five squares sum to at least 5/4,
and the increasing quadratic gives

    E_h >= 7/4-(3/2)h=3 kappa-1/2.

Both half-integral bounds exceed E_2. This proves (GU.15) for every
lattice point. In particular zero is the unique ground point.

There is also a uniform quantitative tail bound. Since h<=1/2,

    E_h(y)>=|y|^2/4-1/4.

Using (GU.15), beta>=1, and the two product Gaussian sums containing
Lambda gives

    sum_{x notin {0} union A} exp(-beta E_h(x))
       <= C_* exp(-beta E_2(kappa)),
    C_*=2 exp(5/4)(2+2 sqrt(pi))^6 < 2^20.                    (GU.16)

The bound is uniform for kappa in the entire interval (1/2,3/4).

### 6. Quantitative transfer to the K5 Poisson degree law

Put w=exp(-kappa beta) and tau=nw. Let P_tau be the law of

    sum_{a in A} N_a a,          independent N_a~Poisson(tau).

The conditional one-step distribution on {0} union A has ten equal
nonzero probabilities q=w/(1+10w). Couple away the omitted states using
(GU.16). The standard Bernoulli-to-Poisson coupling, applied to the total
nonzero indicator in each categorical trial and then its uniform mark,
bounds the distance of the ten categorical counts from independent
Poisson(nq) counts by at most 100nq^2. Changing each of the ten Poisson
rates from nq to nw costs at most 10|nq-nw|<=100nw^2. Therefore

    TV(p_{beta,b_kappa}^{*n},P_{n exp(-kappa beta)})
       <= C_* n exp(-beta E_2(kappa))
                                  +200n exp(-2 kappa beta).   (GU.17)

The Bernoulli-to-Poisson bound used here can be verified directly:
TV(Bernoulli(p),Poisson(p))=p(1-exp(-p))<=p^2. A common uniform mark
preserves the coupling whenever both counts equal one. The measurable
sum map can only decrease total variation.

Consequently if n exp(-kappa beta)->tau in (0,infinity), the convolution
converges in TV to P_tau. The error is uniform when kappa stays in a
compact subinterval of (1/2,3/4) and tau stays bounded. No relative
rare-tail asymptotic is needed for finite pointwise or Jensen witnesses.

The ten vectors in A can be indexed by the edges of K5. If r is the
total number of selected jumps, let d_i count how many of them have
y_i=-1/2, for i=1,...,5. Each jump contributes exactly two such minus
signs. Thus

    sum_i d_i=2r,       y_0=-r/2,       y_i=r/2-d_i,
    x_i=r-d_i-d_5 (i<=4),               x_5=r-2d_5.             (GU.18)

This is a linear bijection between the even-sum lattice in Z^5 of degree
vectors and the original lattice Z^5. Define

    C(d)=[z_1^{d_1}...z_5^{d_5}] exp(sum_{i< j}z_i z_j).

At feasible d the exact compound-Poisson mass is

    P_tau(x(d))=exp(-10tau) tau^{r(d)} C(d),
    C(d)=[z^d](sum_{i< j}z_i z_j)^{r(d)}/r(d)!.                (GU.19)

**Corollary CT (conditional obstruction transfer).** Suppose there are
finitely many feasible degree vectors d^(j), positive convex weights
alpha_j summing to one, and a feasible even-sum integer vector
d_bar=sum_j alpha_j d^(j), such that

    C(d_bar) < product_j C(d^(j))^{alpha_j}.                   (GU.20)

Then for every fixed kappa in (1/2,3/4) and every fixed tau>0, all
sufficiently large members of any sequence with
n exp(-kappa beta)->tau fail exact convex extensibility, for every
common center.

Proof. The factor exp(-10tau) cancels in Jensen's inequality, and r(d)
is linear, so the factors tau^{r(d)} also cancel. Thus (GU.20) is a
strict Jensen violation for the positive limiting masses in (GU.19).
Equation (GU.17) gives convergence of each of the finitely many masses;
the strict inequality persists. Finally common exponential tilting
preserves every such Jensen ratio, so the failure transfers from
b_kappa to every common center. QED.

No example satisfying (GU.20) is claimed in this file. Full Jensen
concavity of C, or a strict counterexample, remains an unresolved
subproblem of the present author analysis. Local exchange inequalities,
one-dimensional line checks, or log-concavity of a generating polynomial
are not silently substituted for this full convex-extension question.

### 7. What has and has not been closed

The new positive result is an explicit all-phase, all-site exact recovery
bound at the lattice-generation energy gamma(Q), with full C^2 control
of the interpolation and a concrete value gamma(Q)=3/4 for the original
form. It improves the unquantified fixed-beta eventual-existence statement
but does not match the earlier 1/2 lower exponent.

The new critical-limit statement provides a rigorous test mechanism for
raising the lower exponent. It does not assert that the mechanism finds
a violation. If full Jensen concavity of the Poisson coefficient C is
proved, that fact alone would still leave uniform finite-beta perturbation
and other tilted phases to control before an upper exponent 1/2 follows.

The Fourier method, convex duality, Poisson coupling, and lattice span facts used here are established tools. The contribution is the quantitative theorem under the hypotheses stated above; no unrestricted priority claim is made beyond the identified source comparisons.


---

## Part XII. Computable lower and upper geometric barriers

*A finite geometric lower bound for global exact recovery*

This contribution uses the proved activated-lattice theorem in Part VIII. Its lower bound and finite computation are independent of the upper-bound proof in the accompanying recovery note. The two bounds are not asserted to coincide.

### 1. Definitions

Fix a positive-definite real quadratic form Q on R^d. Write Q[x]=x^T Q x and let p_{beta,b}(x) be proportional to exp(-beta Q[x-b]) on Z^d. Let N_Q(beta) be the smallest integer N such that, for every integer n>=N and every common center b, p_{beta,b}^{*n} has a finite convex negative-log extension. The fixed-precision interpolation theorem in Part II, Appendix A, proves that N_Q(beta) is finite; its strongly convex conclusion also supplies the corresponding strong-extension threshold. Nothing in this note reclaims that existence result as new.

Define the generating radius

\[
 R_{\rm gen}(Q)=\min\{r>0:
       \operatorname{span}_{\mathbb Z}\{x\in\mathbb Z^d:Q[x]\le r\}
       =\mathbb Z^d\}.
 \tag{RG.1}
\]

The minimum exists: bounded ellipsoids contain finitely many lattice points, and the coordinate vectors are present by r=max_i Q[e_i]. Let

\[
 \mathcal V_Q=\{b\in\mathbb R^d: Q[b]\le Q[x-b]\text{ for all }x\in\mathbb Z^d\}
 \tag{RG.2}
\]

be the closed Q-Voronoi cell at zero. For b in this compact cell set

\[
 E_b(x)=Q[x]-2b^TQx\ge0,
 \qquad L_{b,\kappa}=
  \operatorname{span}_{\mathbb Z}\{x:E_b(x)<\kappa\}.
 \tag{RG.3}
\]

For positive kappa which is not a value of E_b on Z^d, call (b,kappa) obstructed if L_{b,kappa} has full rank and has index strictly larger than one. Define

\[
 B_{\rm act}(Q)=\sup\bigl(\{0\}\cup
 \{\kappa:(b,\kappa)\text{ is obstructed for some }b\in\mathcal V_Q\}\bigr).
 \tag{RG.4}
\]

This definition does not count rank-deficient activated sets or critical energy levels as classified. These omissions can matter for exact shape, so B_act is a lower-bound invariant, not an asserted exact recovery barrier.

### 2. Lower bound and comparison with the generating radius

#### Theorem RG1

For every positive-definite Q,

\[
 0\le B_{\rm act}(Q)\le R_{\rm gen}(Q),\qquad
 \liminf_{\beta\to\infty}\frac{\log N_Q(\beta)}{\beta}
 \ge B_{\rm act}(Q).
 \tag{RG.5}
\]

The same lower bound holds for the threshold defined using finite, integrable, strongly convex negative-log extensions.

**Proof.** Fix an obstructed (b,kappa) and take n_beta=floor(exp(kappa beta)). The activated-lattice theorem applies to this fixed center, with zero chosen as a ground point. It gives

\[
 \inf_{q\in\mathcal L_{\rm ext}}
 d_{\rm TV}(p_{\beta,b}^{*n_\beta},q)
 \longrightarrow 1-\frac1{[\mathbb Z^d:L_{b,\kappa}]}>0.
 \tag{RG.6}
\]

Thus p_{beta,b}^{*n_beta} is outside the extension class for all sufficiently large beta. The Gaussian exponential-tilt identity shows that extension membership is independent of the common center: changing b adds an affine function of the sum variable to its negative logarithm. In particular the counterexample is not a conclusion restricted to one center. Since eventual recovery for all n>=N_Q(beta) would include n_beta if N_Q(beta)<=n_beta, necessarily N_Q(beta)>n_beta. Take the logarithmic lower limit, then the supremum over obstructed pairs. If that set is empty the lower bound zero is immediate from N_Q(beta)>=1.

To prove the upper bound on B_act itself, take the finite symmetric generating set S={x:Q[x]<=R_gen(Q)}. For each pair {s,-s} and any b in V_Q choose a sign with b^TQs>=0. These signed vectors still generate Z^d, and their excitation energies satisfy

\[
 0\le E_b(s)=Q[s]-2b^TQs\le Q[s]\le R_{\rm gen}(Q).
 \tag{RG.7}
\]

If kappa>R_gen(Q), all these vectors are activated and L_{b,kappa}=Z^d. Such a pair cannot be obstructed. This proves (RG.5). Failure of a finite convex extension also excludes a strongly convex integrable one. QED.

### 3. Exact finite computation for rational Q

#### Theorem RG2

If Q is positive definite with rational entries, both R_gen(Q) and B_act(Q) can be computed by a terminating procedure using finite rational polyhedral operations and integer-lattice indices. In particular B_act(Q) is a nonnegative rational number.

**Proof.** The radius R_gen is bounded above by max_i Q[e_i]. Enumerate the finitely many integer points in that rational ellipsoid. Sort their rational Q-values, and at each value compute the Smith normal form of the matrix of included vectors. The first value generating Z^d is R_gen.

Here are explicit finite bounds for the remaining operations. The inequalities for the coordinate vectors and their negatives imply

\[
 |(Qb)_i|\le Q[e_i]/2\quad(1\le i\le d).
 \tag{RG.8}
\]

They define a rational bounded parallelepiped P containing V_Q. Find a rational M>0 with ||b||<=M for all b in P, and rational constants a>0 and A>0 with a I<=Q<=A I. These can be obtained by finite rational linear algebra and enlarging rational bounds until their positive-definiteness tests succeed. For b in P,

\[
 E_b(x)\ge a\|x\|^2-2AM\|x\|.
 \tag{RG.9}
\]

Choose an integer T so large that the right side exceeds R_gen for ||x||>T. Then all inequalities defining V_Q beyond this finite ball are automatically satisfied on P, and no such point can belong to an activated set at kappa<=R_gen. Consequently V_Q is given exactly by the finitely many rational inequalities E_b(x)>=0 for ||x||<=T, together with (RG.8).

In the bounded rational polyhedron V_Q x [0,R_gen], consider the finite arrangement of hyperplanes

\[
 \kappa=Q[x]-2b^TQx\qquad(x\in\mathbb Z^d,\ \|x\|\le T).
 \tag{RG.10}
\]

Enumerate sign patterns for these comparisons and retain those with a feasible point having kappa>0 and all the comparison signs strict. Feasibility of strict rational inequalities is decidable by a linear program with a common positive slack variable. The cell may lie on a boundary face of V_Q; no full-dimensionality in b is imposed. Each retained cell has a fixed activated set. Compute its integer span, rank and index by Smith normal form; discard ranks below d and index one.

For each remaining cell, maximize kappa over its rational closure. This computes its supremum over the original strict cell: any point of the closure can be approached by convex combinations with one feasible strict point, while staying inside V_Q and preserving the strict signs. The maximum is rational and attained in the compact closure. The maximum of these finitely many values, together with zero if none survive, is exactly B_act. This proves termination, exactness and rationality. No claim of polynomial running time is made. QED.

### 4. Interpretation and the five-dimensional example

R_gen identifies a finite set of lattice directions which can be made thermally available, one sign at a time, at every tilted center. B_act identifies full-rank proper sublattices which persist over an open activation interval. Both are finite geometric quantities for rational input, but they describe different sufficient mechanisms.

For the five-dimensional Q in the retained example, Q[x] has minimum nonzero value 3/4. The twenty shortest vectors are the vectors ±(e_i,1) for 1<=i<=4 and ±(e_i+e_j,1) for 1<=i< j<=4. Differences of these vectors generate the first four coordinate vectors and then the fifth, so R_gen(Q)=3/4. The moving-center obstruction proves a recovery-exponent lower bound 1/2; alternatively, fixed centers approaching that tilt and Theorem RG1 give the same lower bound through a supremum of open activation intervals. This note does not compute B_act(Q) exactly or prove that 1/2 is the sharp threshold.

Combining RG1 with Theorem GU in the accompanying recovery note gives the following geometric bounds, for either the ordinary eventual extension threshold or its stronger, finite-integrable-strong-extension version:

\[
 B_{\rm act}(Q)\le
 \liminf_{\beta\to\infty}\frac{\log N_Q(\beta)}{\beta}
 \le \limsup_{\beta\to\infty}\frac{\log N_Q(\beta)}{\beta}
 \le R_{\rm gen}(Q).
 \tag{RG.11}
\]

The proof of the last inequality is precisely the positive interpolation construction in GU, not the finite computation of RG2 alone. Equality of the two geometric bounds is a sufficient condition for identifying the exponential rate; equality is not asserted in general or for the five-dimensional example. Neither theorem turns a vanishing TV approximation into exact convex extensibility.


---

## Part XIII. The critical Poisson coefficient problem and failed shortcuts

*The proposed exponent 1/2: a precise Poisson coefficient obstruction*

This analysis does not establish the proposed sharp positive recovery theorem. Its conclusions distinguish proved reductions from the remaining unsolved inequality.

### 1. Status of the proposed positive theorem

The proposed assertion is that, for the retained five-dimensional form Q and every fixed epsilon>0, sufficiently large beta and every integer

    n >= exp((1/2+epsilon) beta)

give a convolution admitting an exact convex negative-log extension. A change of the common kernel center is an exponential tilt and does not change this exact membership question.

**This analysis neither proves nor refutes that assertion.** It establishes a necessary coefficient-concavity problem in a concrete finite-dimensional Poisson family, proves that the shortest-jump geometry has no tropical hole above exponent 1/2, and rules out two tempting shortcuts. In particular, the remaining coefficient question is not settled by real stability, by the existing unimodular line-concavity theorem, or by a proposed M-concavity argument.

The reduction describes the obstruction to further work and does not replace the missing positive theorem.

### 2. Six homogeneous coordinates and the exact shortest-step norm

Use coordinates y=(y_0,...,y_5) with sum y_i=0. For an original lattice point x=(x_1,...,x_4,x_5), put

    y_i = x_i-x_5/2  (1<=i<=4),
    y_5 = x_5/2,
    y_0 = -sum_{i=1}^4 x_i + 3x_5/2.

This is an isomorphism from Z^5 to

    Lambda = {y in Z^6 : sum y_i=0}
             union
             {y in (Z+1/2)^6 : sum y_i=0}.

The retained quadratic form becomes

    Q[x] = (1/2) sum_{i=0}^5 y_i^2.

Its shortest nonzero vectors are the twenty vectors with three coordinates +1/2 and three coordinates -1/2. Call this set S. Each has energy 3/4. The next integral shell consists of the thirty roots e_i-e_j of energy 1. Let

    r(y)=2 ||y||_infinity.

For nonzero y in Lambda, r(y) is a positive integer.

#### Lemma 2.1. Exact shortest-step length

Every y in Lambda is a sum of exactly r(y) elements of S, and no shorter sum is possible.

Proof. A sum of h elements of S has infinity norm at most h/2, proving the lower bound. Set r=r(y) and t_i=y_i+r/2. The t_i are integers satisfying

    0<=t_i<=r,     sum_i t_i=3r.

There exists a zero-one matrix with r rows, six columns, row sums three and column sums t_i. Here is an elementary inductive construction. If r>0, there are at least three positive t_i, and at most three equal to r. Choose the three largest positive column sums and subtract one from each. Every column previously equal to r has been reduced, the new sums lie in [0,r-1], and their total is 3(r-1). Apply induction. Replacing each row entry by that entry minus 1/2 produces r vectors of S whose sum is y. QED.

Thus the shortest-step length is the restriction of a genuine convex norm, not a norm with integer holes. The corresponding polytope is the cube slice

    conv(S) = [-1/2,1/2]^6 intersect {sum y_i=0}.

#### Lemma 2.2. A universal energy bound

For every nonzero y in Lambda,

    Q[y] >= r(y)/4 + 1/2.                         (2.1)

Equality holds exactly for the twenty shortest vectors and the thirty integral roots.

Proof. Write m=||y||_infinity. If y is integral, then

    sum_i y_i^2 >= sum_i |y_i| >= 2m >= m+1,

where m>=1 and the middle inequality uses sum y_i=0. Equality requires m=1 and exactly one +1 and one -1. If y is half-integral, every coordinate has absolute value at least 1/2, so

    sum_i y_i^2 >= m^2+5/4
                  = m+1+(m-1/2)^2 >= m+1.

Equality requires m=1/2. Divide by two to obtain (2.1). QED.

#### Corollary 2.3. No shortest-path tropical Jensen obstruction above 1/2

Fix 1/2< kappa<3/4. Charge a nonzero jump y the cost Q[y]-kappa. The least total cost of any finite path from zero to z is

    F_kappa(z) = (3/4-kappa) r(z).                 (2.2)

Every minimizing path consists of r(z) shortest jumps.

Proof. For each nonzero y, rearranging (2.1) gives

    Q[y]-kappa
       >= (3/4-kappa) r(y) + (kappa-1/2)(r(y)-1).

For any path, the sum of the r(y) is at least r(z). The first coefficient is positive; the second is strictly positive for every nonsmallest jump, since such a jump has r(y)>=2. Lemma 2.1 gives an attaining path of r(z) shortest jumps. QED.

The direct root cost is 1-kappa and the cost of two shortest jumps is 3/2-2kappa. Their crossover is exactly kappa=1/2. This explains the appearance of 1/2 geometrically, but establishes only the leading path cost. Convexity of F_kappa does not establish the exact Jensen inequalities for the probabilities.

### 3. The facet coefficient is a K5 Poisson degree coefficient

Consider the cone of shortest paths on which y_0=-r(y)/2. Each minimal jump then has y_0=-1/2 and, among the remaining five coordinates, two entries -1/2 and three entries +1/2. Label a jump by its two negative coordinates, an edge of K5.

For a sum of r such jumps, let d_i be the number of jumps whose edge contains i, for 1<=i<=5. Then

    d_i>=0,  sum_i d_i=2r,  d_i<=r,
    y_0=-r/2,  y_i=r/2-d_i.

Conversely every integer degree vector with those inequalities is realized by a loopless multigraph: the same inductive row construction as above, now with five columns and row sums two, proves this directly. In original coordinates, the inverse map is

    x_i=r-d_i-d_5  (1<=i<=4),
    x_5=r-2d_5,         r=(1/2)sum_i d_i.           (3.1)

The degree lattice is

    D5={d in Z^5 : sum_i d_i is even}.

Equation (3.1) is a linear lattice isomorphism from D5 to the original lattice. Its cone of realizable degrees maps to the chosen shortest-norm facet cone.

Define

    C(d) = [z_1^{d_1}...z_5^{d_5}]
           exp(sum_{1<=i< j<=5} z_i z_j)
         = sum_{m_ij>=0 : sum_{j!=i}m_ij=d_i}
                    1 / product_{i< j} m_ij! .    (3.2)

For r=(1/2)sum d_i, this is also the coefficient of e_2(z)^r/r!. It is positive exactly on the degree cone above. If each of the ten edge multiplicities is an independent Poisson(tau) variable, the degree law is

    P_tau(d) = exp(-10 tau) tau^r C(d).            (3.3)

The tau-dependent factor in (3.3) is exponential affine in d. Hence it cancels from every Jensen ratio. Exact convex extendibility of this Poisson degree law, on its lattice and convex support, requires the following assertion:

> For every finite probability vector (alpha_j), every feasible degree vectors d^(j), and every feasible degree vector d=sum_j alpha_j d^(j) in D5,
>
>     log C(d) >= sum_j alpha_j log C(d^(j)).      (CJ)

Only finite Jensen relations are used here. There is no suggestion that a limiting distribution with zero mass outside its cone has a finite negative-log extension on the whole space.

### 4. An actual Gaussian limit makes (CJ) necessary for the sharp theorem

The preceding coefficient does not merely occur in a formal zero-temperature expansion. It is an actual limiting distribution at a suitable fixed common center.

Fix kappa in (1/2,3/4), set s=3/2-2kappa in (0,1/2), and choose b_kappa=s c, where c is the retained barycenter. Relative to the ground point zero, direct substitution in the retained form gives

    E_kappa(y)=Q[y]+s y_0.                        (4.1)

For each of the ten shortest vectors with y_0=-1/2 this energy is kappa. For the other ten shortest vectors it is 3/2-kappa. For every vector with r(y)>=2, Lemma 2.2 gives

    E_kappa(y)
       >= r(y)/4+1/2-s r(y)/2
        = (kappa-1/2) r(y)+1/2
       >= kappa+(kappa-1/2).                     (4.2)

Consequently zero is the unique ground state, precisely the ten selected jumps have energy kappa, and every other nonzero state has energy at least

    kappa+delta_kappa,
    delta_kappa=min{kappa-1/2,3/2-2kappa}>0.       (4.3)

The quadratic tail bounds the full remainder, not only a finite enumeration. In particular, for all large beta its total unnormalized mass is at most a fixed constant times exp[-beta(kappa+delta_kappa)]. One can prove this by factoring exp[-(beta-beta0)(kappa+delta_kappa)] from the tail and using the finite Gaussian sum at any fixed beta0>0.

Suppose beta tends to infinity and n exp(-beta kappa) tends to tau in (0,infinity). Coupling away all other nonzero jumps costs at most

    C n exp[-beta(kappa+delta_kappa)] -> 0.

In the remaining eleven-state distribution, each selected jump has probability

    q_beta = exp(-beta kappa)/(1+10 exp(-beta kappa)).

Its ten counts converge in total variation to independent Poisson(tau) variables. A direct multivariate law-of-small-numbers bound is at most C n q_beta^2 plus the distance from Poisson(n q_beta) to Poisson(tau), both vanishing. Pushing forward by (3.1) therefore proves convergence in total variation to (3.3).

#### Proposition 4.1. Necessary full-Jensen condition

If (CJ) has a strict violation, then, for every kappa in (1/2,3/4), every tau>0 and all sufficiently large beta along n exp(-beta kappa)->tau, the original Gaussian convolution fails exact convex extensibility at every common center.

Proof. Apply the displayed total-variation convergence to the finitely many positive-mass points in a strict Jensen violation. All their probabilities converge to positive numbers, so their logarithms converge. The strict inequality persists. The factors exp(-10 tau) tau^r cancel because r is affine in d. A common-center change multiplies the original convolution masses by an exponential affine function, so the same Jensen failure transfers to every common center. QED.

Thus a positive recovery theorem at exponent 1/2 necessarily proves (CJ). Conversely, proving (CJ) alone would not prove the positive recovery theorem: it treats this limit family and gives no uniform curvature margin for all lattice locations and all n-dependent tilts.

### 5. The K5 system is unimodular, and all line inequalities are already available

Let A have the ten columns e_i+e_j, i< j. Its column lattice is D5. One way to verify this is to take the five columns from a triangle on vertices 1,2,3 and the two edges 14,15: their determinant has absolute value two. Since every column has even coordinate sum, this basis already spans D5.

Every nonzero five-column determinant has absolute value two. Indeed, the corresponding five-edge subgraph must have full unsigned-incidence rank. Every component must then contain an odd cycle; with five vertices there cannot be two such components. The subgraph is connected and unicyclic, with its unique cycle odd. Removing leaves reduces the determinant to that of an odd-cycle incidence matrix, which is plus or minus two.

After expressing A in any fixed basis of D5, all nonzero maximal minors have absolute value one. Thus the configuration is unimodular in its correct lattice. Its known regular-matroid identification is R10, the even-cycle matroid of K5. This identification is prior mathematics, not a new result of this project; see Berczi, Matravolgyi and Schwarcz, *Reconfiguration of basis pairs in regular matroids*, JCTB 177 (2026), 105–142, section 5.1.2, DOI https://doi.org/10.1016/j.jctb.2025.10.009. The official indexed full-text passage explicitly identifies this representation.

Leake and Mohammadi Yekta's Theorem 1.4 proves midpoint log-concavity for finite nonnegative integer fibers of a unimodular system. Their Question 1.6 explicitly distinguishes that theorem from the still open full finite-Jensen assertion for those fiber counts. Primary text: *Log-concavity and Approximate Counting for Totally Unimodular Polytopes*, arXiv:2609.39917v2, 24 November 2026, https://arxiv.org/html/2609.39917v2.

The factorial weights in (3.2) require an argument, rather than simply relabeling the unweighted theorem. The following replicated-column limit provides that argument for line inequalities.

#### Proposition 5.1. Inherited all-line log-concavity of C

If d-u,d,d+u are feasible points of D5, then

    C(d)^2 >= C(d-u) C(d+u).                      (5.1)

Therefore (CJ) holds for every collinear finite Jensen relation.

Proof. For each positive integer M, repeat each of the ten columns of A exactly M times, still in a basis of D5. Repetition preserves unimodularity. The finite fiber count at d is the coefficient

    B_M(d) = [z^d] product_{i< j}(1-z_i z_j)^(-M)
           = sum_{A m=d} product_{i< j}
                     binom(M+m_ij-1,m_ij).

The cited theorem gives B_M(d)^2>=B_M(d-u)B_M(d+u). Put r(d)=sum d_i/2 and C_M(d)=M^(-r(d)) B_M(d). The same inequality holds for C_M because r is affine. Every fiber in the last sum is finite, and all its elements have sum m_ij=r(d). Hence

    C_M(d) -> sum_{A m=d} product_{i< j}1/m_ij! = C(d).

Pass to the limit to prove (5.1). On any primitive lattice line, the feasible support is an interval because the degree cone is convex. Adjacent midpoint inequalities make the piecewise linear interpolation of log C concave on that line. This gives all collinear Jensen inequalities, including relations with more than two collinear points. QED.

This proposition is a corollary of existing work plus a limiting argument; it is not offered as an original proof of full Jensen. It explains why further midpoint searches cannot produce a counterexample to (CJ). Any strict counterexample would require at least three noncollinear points.

The same limit would transfer a full-Jensen theorem for all the replicated-column fiber counts if such a theorem were available. The current cited theorem supplies only the line inequalities. No equivalence with the general open unimodular-fiber problem is claimed.

### 6. A failed shortcut: log C is not M-concave

A natural attempted proof is to claim that log C is M-concave on each fixed-degree slice and then use discrete convex analysis. That claim is false.

Take

    x=(2,0,0,0,2),     y=(1,1,0,1,1).

Both vectors have total degree four. There is only a doubled edge at x, so C(x)=1/2. The four vertices of degree one at y admit three pairings, so C(y)=3. The product is 3/2.

Coordinate 1 is an excess coordinate of x over y. The only deficit coordinates are 2 and 4. After exchanging one unit between coordinate 1 and either of those deficit coordinates, both resulting degree vectors are two-edge stars, and each has coefficient one. Thus every permitted single-coordinate exchange has coefficient product one, strictly less than 3/2.

This violates the M-concavity exchange inequality. It is an exact rational computation with coefficients of e_2^2/2!, not a floating numerical diagnostic. It does **not** violate convex extensibility: the exchanged pairs have the same sum but no Jensen comparison to the original pair is asserted by ordinary convexity. The calculation rules out this proposed sufficient-structure proof only.

Similarly, the real stability of each homogeneous polynomial e_2^r does not, without an additional theorem, establish all of the noncollinear Jensen relations needed in (CJ), including relations between different r values.

### 7. Exact remaining barriers and what would count as progress

There are two logically separate unsolved steps.

1. **Coefficient geometry.** Prove (CJ), or give a strict finite noncollinear Jensen violation for the explicit rational coefficients (3.2). An exact violation would, through Proposition 4.1, refute the exponent-1/2 positive conjecture throughout the interval (1/2,3/4). The known all-line inequalities and the absence of midpoint failures in finite exploration do not settle this step. The M-concavity shortcut fails as shown above.

2. **Uniform exact recovery.** Even if (CJ) is true, construct an exact supporting-plane/convex-extension argument for the original convolution uniformly over every lattice point, every center tilt needed by the saddlepoint parameterization, and every n above the claimed threshold. Pointwise convergence to a log-concave Poisson limit does not supply this. Neither a local limit in total variation nor a nonnegative leading tropical Jensen cost controls the sign of a vanishing exact Jensen gap.

Separate finite exact midpoint checks and floating convex-envelope checks were reported to find no violation. Those checks were not independently reproduced for this analysis and are not used as proof. Proposition 5.1 renders additional midpoint exploration unnecessary for C itself. If numerical exploration continues, it should address genuinely noncollinear finite Jensen relations and retain an exact rational certificate for any claimed strict failure.

For the definition and limit behavior of the discrete extensible-log-concave class, a directly relevant established source is Jankowski and Tian, *Estimating a discrete log-concave distribution in higher dimensions*, Statistica Sinica 28 (2018), 2697–2712, DOI https://doi.org/10.5705/ss.202017.0344, full text https://www3.stat.sinica.edu.tw/statistica/oldpdf/A28n524.pdf. Definition 1 and Theorem 1 concern this convex-extendible class and pointwise-limit closure under a support condition. Their separable sufficient condition does not cover the K5 Poisson marginal in (3.2).

This part records a rigorous reduction and explicit limits of known tools. It does not close either unsolved step or assert the sharp recovery threshold.


---

## Reading guide to Parts VII--X

*Activated lattices, optimal shape approximation, and global obstructions for discrete Gaussian convolution*


### Quotient approximation and global obstructions

Part VII proves the optimal whole-class shape error from finite-quotient geometry, including an unconditional all-schedule theorem for cold lattice Gibbs distributions and a finite hierarchy of activation barriers. Part VIII treats fixed arbitrary centers and open exponential scales through the activated lattice, allowing ground covariance to be degenerate and the sum covariance to be arbitrarily anisotropic. Part IX gives an explicit all-center midpoint obstruction whenever n exp(-beta/2) tends to zero, and separates exact global shape from the earlier central approximation scale exp(beta/4). Part X contains one exact rational finite certificate.

The Fourier local-limit, tilting, finite-group mixing, Poisson approximation and clipping tools have prior literature and are attributed in the proofs and source discussions. The new claim is the precise combination of proved whole-class distance formulas, energy criteria, and global obstruction, within their explicit hypotheses. Vanishing total-variation distance never certifies exact finite-order convex extensibility. Parts VII--X do not supply a matching upper bound for the exponential global-recovery threshold. Critical energy levels with a degenerate ground span, and rank-deficient activated sets, remain outside Part VIII.




---

## Part VII. General quotient geometry and all schedules

*Finite quotient geometry determines the optimal shape error of cold lattice sums*

The fixed-temperature interpolation and finite-time one-shell quotient local limit already established in Parts II and V are used as preceding results, not as new conclusions of this part.

### 1. Statements and relation to Parts V--VI

Parts V--VI identify a particular parity-modulated Gaussian limit and prove its optimal distance to the whole log-concave-extensible class. The results below remove both the prescribed single-parity profile and the bounded one-shell time assumption. They identify the optimal error for every joint low-temperature/order schedule, from the energy and the lattice generated by the ground states. An arbitrary finite abelian quotient may have several distinct activation scales and intermediate subgroup plateaus. No Gaussian local expansion is assumed as an input: it is proved by conditioning on the excited samples.

The first lemma is useful beyond this application: its covariance may be arbitrarily anisotropic, provided its smallest eigenvalue diverges. This permits application to low-temperature tilts whose ground covariance degenerates, once a local limit theorem has been separately established at the actual covariance scale.

For probability mass functions, write

\[
 d_{\mathrm{TV}}(p,q)=\frac12\sum_{x\in\mathbb Z^d}|p(x)-q(x)|,
 \qquad d_{\mathrm{TV}}(p,\mathcal C)=\inf_{q\in\mathcal C}d_{\mathrm{TV}}(p,q).
\]

Let \(\mathcal L_{\mathrm{ext}}\) be the positive mass functions whose negative logarithm has a finite convex extension to \(\mathbb R^d\). Let \(\mathcal U_{\mathrm{coord}}\) be the larger class of all mass functions whose restriction to each coordinate line is unimodal. Here a summable sequence is unimodal when it increases weakly up to a possibly flat mode and then decreases weakly. Then \(\mathcal L_{\mathrm{ext}}\subset\mathcal U_{\mathrm{coord}}\). Every positive discrete Gaussian belongs to the smaller class.

#### Theorem G1. Anisotropic finite-quotient shape projection

Fix a full-rank sublattice \(L\subset\mathbb Z^d\) of index \(m\), and write \(G=\mathbb Z^d/L\). Let \(\Lambda_j\) be positive-definite matrices with \(\ell_j=\lambda_{\min}(\Lambda_j)\to\infty\). The centers \(a_j\in\mathbb R^d\), the coset shifts \(z_j\in\mathbb Z^d\), and probability laws \(w_j\) on \(G\) are arbitrary and may vary with \(j\). Define

\[
 g_j(k)=Z_j^{-1}\exp\!\left[-\tfrac12(k-a_j)^T\Lambda_j^{-1}(k-a_j)\right],
 \qquad
 h_j(k)=w_j([k-z_j])\,
       \frac{g_j(k)}{g_j(z_j+[k-z_j]+L)}.
 \tag{G1.1}
\]

In the denominator, \(g_j(z_j+g+L)\) means the total mass of that coset. Thus \(h_j\) is obtained by assigning the exact weights \(w_j\) to the Gaussian conditional laws on the cosets. Then

\[
\begin{split}
 d_{\mathrm{TV}}(h_j,\mathcal U_{\mathrm{coord}})
 &=d_{\mathrm{TV}}(h_j,\mathcal L_{\mathrm{ext}})+o(1)\\
 &=d_{\mathrm{TV}}(h_j,g_j)+o(1)
 =d_{\mathrm{TV}}(w_j,U_G)+o(1).
\end{split}
\tag{G1.2}
\]

The errors are uniform over \(a_j,z_j,w_j\) and over all \(\Lambda_j\) with the specified lower eigenvalue bound; no upper bound on the condition number is required. More precisely, for \(\ell_j\ge 2\), the absolute errors in replacing any of the three distances in (G1.2) by \(d_{\mathrm{TV}}(w_j,U_G)\) are at most

\[
 C_{L,d}\frac{(1+\log\ell_j)^{(d-1)/2}}{\sqrt{\ell_j}}.
 \tag{G1.3}
\]

Consequently, if \(d_{\mathrm{TV}}(p_j,h_j)\to0\), the same formula holds with \(p_j\) in place of \(h_j\), with an additional error bounded by \(d_{\mathrm{TV}}(p_j,h_j)\).

#### Theorem G2. All schedules for a fixed finite ground set

Let \(E:\mathbb Z^d\to[0,\infty)\) be finite-valued. Assume that

1. \(V=\{x:E(x)=0\}\) is finite and affinely spans \(\mathbb R^d\);
2. \(\delta=\inf_{x\notin V}E(x)>0\);
3. for some \(\beta_0>0\), \(\sum_x(1+\|x\|^2)e^{-\beta_0 E(x)}<\infty\).

Let

\[
 p_\beta(x)=\frac{e^{-\beta E(x)}}{Z_\beta},\quad
 b\in V,\quad
 L=\operatorname{span}_{\mathbb Z}(V-b),\quad
 G=\mathbb Z^d/L.
 \tag{G2.1}
\]

Let \(\nu_0\) be the uniform distribution on \(V\), with mean \(\mu_0\) and positive-definite covariance \(\Sigma_0\). Let \(\mu_\beta\) be the exact mean of \(p_\beta\), let \(\rho_\beta\) be the law of \([X-b]\) on \(G\) for \(X\sim p_\beta\), and let \(w_{n,\beta}=\rho_\beta^{*n}\). Take \(g_{n,\beta}\) to be the discrete Gaussian with center \(n\mu_\beta\) and covariance parameter \(n\Sigma_0\), and let \(h_{n,\beta}\) be (G1.1) with coset shift \(nb\) and weights \(w_{n,\beta}\).

There exist finite constants depending only on \(E,V,\beta_0\) such that, for all sufficiently large \(n\) and \(\beta\),

\[
 d_{\mathrm{TV}}(p_\beta^{*n},h_{n,\beta})
 \le C\left\{\frac{(1+\log n)^{d/2}}{\sqrt n}
                 +e^{-\beta\delta/2}\right\}.
 \tag{G2.2}
\]

It follows that, with the same right-hand error up to its constant,

\[
\begin{split}
 d_{\mathrm{TV}}(p_\beta^{*n},\mathcal U_{\mathrm{coord}})
 &=d_{\mathrm{TV}}(w_{n,\beta},U_G)+O\!\left(
      n^{-1/2}(1+\log n)^{d/2}+e^{-\beta\delta/2}\right),\\
 d_{\mathrm{TV}}(p_\beta^{*n},\mathcal L_{\mathrm{ext}})
 &=d_{\mathrm{TV}}(w_{n,\beta},U_G)+O\!\left(
      n^{-1/2}(1+\log n)^{d/2}+e^{-\beta\delta/2}\right).
\end{split}
\tag{G2.3}
\]

In particular these conclusions hold for **every** joint sequence \(n\to\infty\), \(\beta\to\infty\), without a restriction on \(n e^{-\beta\delta}\), without convergence of the quotient weights, and without a prescribed Gaussian/parity approximation hypothesis.

#### Theorem G3. The energy barrier for shape approximation and all intermediate scales

Assume Theorem G2 and \(m=|G|>1\). For a nontrivial character \(\chi\in\widehat G\), define

\[
 \Delta_\chi=\min\{E(x):\chi([x-b])\ne1\},\qquad
 A_\chi=\frac1{|V|}\sum_{E(x)=\Delta_\chi}
                         (1-\chi([x-b])).
 \tag{G3.1}
\]

These are finite, the sum is finite, and \(\operatorname{Re}A_\chi>0\). Put

\[
 \Delta_* =\max_{\chi\ne1}\Delta_\chi
 =\min\{r:\langle[x-b]:E(x)\le r\rangle=G\}.
 \tag{G3.2}
\]

For every joint sequence as in Theorem G2,

\[
 d_{\mathrm{TV}}(p_\beta^{*n},\mathcal L_{\mathrm{ext}})\to0
 \quad\Longleftrightarrow\quad
 n e^{-\beta\Delta_*}\to\infty.
 \tag{G3.3}
\]

The same equivalence holds for \(\mathcal U_{\mathrm{coord}}\) and for distance to \(g_{n,\beta}\). If \(m=1\), all three distances tend to zero along every joint sequence; no nontrivial barrier is needed.

More precisely, let \(0< r_1<\cdots< r_s=\Delta_*\) be the energy levels at which

\[
 H(r)=\langle[x-b]:E(x)\le r\rangle
 \tag{G3.4}
\]

strictly increases, with \(H_0=\{0\}\) and \(H_j=H(r_j)\). There are finitely many such levels, since every strict inclusion increases the order of a subgroup of the finite group \(G\).

* If \(\log n/\beta\to\kappa\in(0,\infty)\) and \(\kappa\notin\{r_1,\ldots,r_s\}\), let \(H=H(\kappa)\) (equivalently use the strict inequality \(E(x)<\kappa\)). Then

\[
 w_{n,\beta}\to U_H,\qquad
 d_{\mathrm{TV}}(p_\beta^{*n},\mathcal L_{\mathrm{ext}})
 \to 1-\frac{|H|}{|G|}.
 \tag{G3.5}
\]

* At a critical level \(r_j\), suppose \(n e^{-\beta r_j}\to\lambda\in(0,\infty)\). On \(G/H_{j-1}\), run the compound-Poisson walk starting at zero whose rate of jump \(\bar g\ne0\) is

\[
 q_{j,\bar g}=\frac1{|V|}
       \#\{x:E(x)=r_j,\ [x-b]+H_{j-1}=\bar g\}.
 \tag{G3.6}
\]

Call its law at time \(\lambda\) \(\pi_{j,\lambda}\). Then \(w_{n,\beta}\) tends to the law obtained by lifting \(\pi_{j,\lambda}\) uniformly on each \(H_{j-1}\)-coset, and

\[
 d_{\mathrm{TV}}(p_\beta^{*n},\mathcal L_{\mathrm{ext}})
 \longrightarrow d_{\mathrm{TV}}(\pi_{j,\lambda},U_{G/H_{j-1}}).
 \tag{G3.7}
\]

Every statement concerns approximation to the entire shape class. Vanishing distance is not asserted to imply exact convex extensibility at any finite convolution order.

### 2. Proof of the anisotropic shape theorem

Write \(\Lambda=\Lambda_j\), \(a=a_j\), \(z=z_j\), \(\ell=\lambda_{\min}(\Lambda)\), and suppress \(j\). Gaussian Poisson summation on \(\mathbb Z^d\) and on each fixed coset of \(L\) gives, uniformly in \(a,z\),

\[
 Z=(2\pi)^{d/2}\sqrt{\det\Lambda}\,(1+O(e^{-c_L\ell})),\qquad
 g(z+g_0+L)=\frac1m+O(e^{-c_L\ell}).
 \tag{2.1}
\]

For clarity, the nonzero dual terms on the coset lattice have absolute sum bounded by \(\sum_{v\in L^*\setminus\{0\}}e^{-2\pi^2\ell\|v\|^2}\le C_L e^{-c_L\ell}\). Their phases have modulus one. This proves uniformity even for unbounded condition numbers and arbitrary centers.

It follows that \(\max_k h(k)\le C_L/\sqrt{\det\Lambda}\). The Gaussian ellipsoid

\[
 B_R=\{k\in\mathbb Z^d:(k-a)^T\Lambda^{-1}(k-a)\le R^2\}
 \tag{2.2}
\]

has \(h(B_R^c)\le C_L e^{-R^2/4}\). Indeed, on its complement \(e^{-r^2/2}\le e^{-R^2/4}e^{-r^2/4}\); the latter Gaussian normalizing sum corresponds to \(2\Lambda\), and (2.1) bounds its ratio to \(Z\). The factor relating \(h\) to \(g\) is uniformly bounded.

Take any \(q\in\mathcal U_{\mathrm{coord}}\), and choose

\[
 M=C_L/\sqrt{\det\Lambda}\ge\max h,\qquad
 \widetilde q(k)=\mathbf 1_{B_R}(k)\min\{q(k),M\}.
 \tag{2.3}
\]

Its total mass \(a_q\) is at most one. Restricting a coordinate-unimodal sequence to an interval and capping its height preserves unimodality. Every coordinate line intersects the ellipsoid in an interval. On such a line the total variation of the capped and truncated sequence, extended by zero to the whole line, is at most \(2M\).

The number of occupied lines parallel to \(e_i\) is at most

\[
 C_d(R+1)^{d-1}\sqrt{\det\Lambda_{-i,-i}}
 =C_d(R+1)^{d-1}\sqrt{\det\Lambda}
                         \sqrt{(\Lambda^{-1})_{ii}}.
 \tag{2.4}
\]

To verify this counting bound without an isotropy assumption, the projection of the ellipsoid onto the other coordinates is the ellipsoid with shape matrix \(\Lambda_{-i,-i}\). Its least eigenvalue is at least \(\ell\ge1\). Put a unit cube around each projected lattice point. Their interiors are disjoint and their union lies in the same ellipsoid with radius enlarged by at most \(\sqrt{d-1}/(2\sqrt\ell)\). Taking volumes proves the inequality. The determinant identity in (2.4) is the cofactor formula.

Summing the line variations and using (2.4),

\[
 \sum_k|\widetilde q(k+e_i)-\widetilde q(k)|
 \le C_{L,d}(R+1)^{d-1}/\sqrt\ell.
 \tag{2.5}
\]

Let \(v_q(g)=\sum_{[k-z]=g}\widetilde q(k)\). The coordinate images generate \(G\). Pushing (2.5) to the quotient and following a fixed finite set of coordinate paths connecting its elements shows

\[
 \sum_{g\in G}|v_q(g)-a_q/m|
 \le C_{L,d}(R+1)^{d-1}/\sqrt\ell.
 \tag{2.6}
\]

One can obtain the bound explicitly by averaging \(\|v_q-T_gv_q\|_1\) over \(g\in G\); each translation \(T_g\) is a product of a bounded number of coordinate translations. Its average is exactly \(a_q U_G\).

The overlap representation of total variation now gives a lower bound uniform over every candidate. Since capping does not change \(\min(h,q)\) on \(B_R\),

\[
\begin{split}
 \sum_k\min\{h(k),q(k)\}
 &\le h(B_R^c)+\sum_{g\in G}\min\{w(g),v_q(g)\}\\
 &\le C_L e^{-R^2/4}
   +\sum_{g\in G}\min\{w(g),a_q/m\}
   +C_{L,d}(R+1)^{d-1}/\sqrt\ell\\
 &\le \sum_{g\in G}\min\{w(g),1/m\}
       +C_{L,d}\{e^{-R^2/4}+(R+1)^{d-1}/\sqrt\ell\}.
\end{split}
\tag{2.7}
\]

The last inequality uses only \(a_q\le1\); it does not normalize the clipped function or assume that it remains a probability law. Subtracting from one proves the required lower bound. For the upper bound, use \(g\in\mathcal L_{\mathrm{ext}}\). Since \(g,h\) have the same conditional laws on each coset,

\[
 d_{\mathrm{TV}}(h,g)=
 d_{\mathrm{TV}}\bigl(w,(g(z+g_0+L))_{g_0\in G}\bigr)
 =d_{\mathrm{TV}}(w,U_G)+O(e^{-c_L\ell}).
 \tag{2.8}
\]

Taking \(R=\sqrt{4\log(2+\ell)}\) proves (G1.3). The final assertion follows from the fact that distance to any fixed set of probability laws is 1-Lipschitz in total variation. This proves Theorem G1.

### 3. Conditioning proves the all-schedule local approximation

#### 3.1 A fixed ground-law local limit, with a sufficient quantitative bound

Let \(Y_1,\ldots,Y_r\) be independent with the fixed uniform law \(\nu_0\) on \(V\). Their sum lives in \(rb+L\). The lattice generated by \(V-b\) is exactly \(L\), and \(0\in V-b\). In coordinates given by a basis of \(L\), the characteristic function of the translated ground law has modulus one only at the zero point of the Fourier torus. It has positive-definite covariance and bounded support.

Fourier inversion and the Taylor expansion at zero therefore give, uniformly over \(k\in rb+L\),

\[
 \mathbb P\!\left(\sum_{i=1}^rY_i=k\right)
 =\frac{m}{(2\pi r)^{d/2}\sqrt{\det\Sigma_0}}
   \exp\!\left[-\frac{(k-r\mu_0)^T\Sigma_0^{-1}(k-r\mu_0)}{2r}\right]
   +O(r^{-(d+1)/2}).
 \tag{3.1}
\]

Here the factor \(m\) is the covolume of \(L\). To spell out the error argument, the centered characteristic function has logarithm \(-t^T\Sigma_0t/2+O(\|t\|^3)\) near zero, with modulus bounded by \(e^{-c\|t\|^2}\). Scaling \(t=u/\sqrt r\) bounds the difference from its Gaussian characteristic function in \(L^1\) by \(Cr^{-1/2}\), after multiplying by the Jacobian \(r^{-d/2}\). The complement of a fixed zero neighborhood has modulus bounded by \(\rho^r\) for \(\rho<1\). These estimates imply (3.1), independently of \(k\).

The bounded ground variables have exponential concentration outside a radius \(C\sqrt{r\log(r+1)}\) around their mean, by applying the exponential-moment Markov bound separately in each coordinate. Choosing the fixed constant large makes this tail at most \(r^{-2}\); the corresponding lattice Gaussian has the same bound. The number of lattice points inside this ball is \(O(r^{d/2}(1+\log r)^{d/2})\). Summing (3.1) over the ball and treating its complement separately proves

\[
 d_{\mathrm{TV}}\left(\nu_0^{*r},
  \text{Gaussian}_{r\mu_0,r\Sigma_0}\mid(rb+L)\right)
 \le C(1+\log r)^{d/2}/\sqrt r.
 \tag{3.2}
\]

The Gaussian in (3.2) is normalized on the indicated coset. Its normalizing factor differs from the leading integral factor in (3.1) by an exponentially small relative error, by (2.1).

#### 3.2 A Gaussian comparison uniform over translations and cosets

For a fixed coset \(C\) of \(L\), let \(G_C(a,t)\) be the Gaussian law on \(C\) with mean parameter \(a\in\mathbb R^d\) and covariance parameter \(t\Sigma_0\). There is a constant independent of the coset and center such that, for \(t\ge1\),

\[
 \|D_aG_C(a,t)\|_{\ell^1}\le C/\sqrt t,
 \qquad \|\partial_t G_C(a,t)\|_{\ell^1}\le C/t.
 \tag{3.3}
\]

Indeed differentiation of a normalized mass function gives centered scores. The mean score is \(\Sigma_0^{-1}(k-a)/t\) minus its Gaussian expectation; its first absolute moment is \(O(t^{-1/2})\). The scale score is \((k-a)^T\Sigma_0^{-1}(k-a)/(2t^2)\) minus its expectation; its first absolute moment is \(O(t^{-1})\). Uniform Gaussian moment bounds follow by (2.1), or by comparing the theta sums at \(t\) and \(2t\). Integrating (3.3), for \(n/2\le r\le n\),

\[
 d_{\mathrm{TV}}(G_C(a,r),G_C(a',n))
 \le C\left(\frac{\|a-a'\|}{\sqrt n}+\frac{n-r}{n}\right).
 \tag{3.4}
\]

The bound can be replaced by its minimum with one. It holds also for arbitrarily large center displacements.

#### 3.3 Splitting ground and excited samples

Put \(\varepsilon_\beta=p_\beta(V^c)\) and

\[
 D_\beta=\sum_{x\notin V}p_\beta(x)\|x-\mu_0\|^2.
 \tag{3.5}
\]

The summability and gap assumptions give \(\varepsilon_\beta+D_\beta\le C e^{-\beta\delta}\). For example, factor \(e^{-(\beta-\beta_0)\delta}\) out of the excited summands and use the fixed finite weighted sum at \(\beta_0\). Absorb \(e^{\beta_0\delta}\) into the constant.

Generate each sample by first selecting ground versus excited. Conditional on being ground, it has exactly the law \(\nu_0\); conditional on being excited, use \(\eta_\beta=p_\beta(\cdot\mid V^c)\). Let \(N\) be the number of excited samples and let their realized values be \(Z_1,\ldots,Z_N\). Conditional on this information, the sum is

\[
 S=\sum_{i=1}^{n-N}Y_i+\sum_{i=1}^N Z_i,
 \quad
 A=(n-N)\mu_0+\sum_{i=1}^N Z_i,
 \quad
 C=(n-N)b+\sum_{i=1}^N Z_i+L.
 \tag{3.6}
\]

Moreover,

\[
 \mathbb E A=n\mu_\beta,\qquad
 \mathbb E\|A-n\mu_\beta\|^2\le nD_\beta,\qquad
 \mathbb E(N/n)=\varepsilon_\beta,\qquad
 \mathbb P(N>n/2)\le2\varepsilon_\beta.
 \tag{3.7}
\]

For the variance bound, write \(A=n\mu_0+\sum_{i=1}^n I_i(Z_i-\mu_0)\) with independent Bernoulli indicators and excited samples, and use \(\operatorname{tr}\operatorname{Var}(I_i(Z_i-\mu_0))\le D_\beta\).

On \(N\le n/2\), (3.2) replaces the conditional ground sum by \(G_C(A,n-N)\) with error at most \(C(1+\log n)^{d/2}/\sqrt n\). Equation (3.4) then replaces it by \(G_C(n\mu_\beta,n)\). Average the errors and apply (3.7) and Cauchy--Schwarz. The total is at most

\[
 C\{(1+\log n)^{d/2}/\sqrt n+\sqrt{D_\beta}+\varepsilon_\beta\}.
 \tag{3.8}
\]

The remaining mixture weights of the cosets \(C\), relative to \(nb\), are **exactly** \(\rho_\beta^{*n}\): every ground sample has residue \([X-b]=0\), and the construction has exactly the original sample law. The final Gaussian on each coset has common center parameter \(n\mu_\beta\) and covariance parameter \(n\Sigma_0\). Thus the final mixture is \(h_{n,\beta}\), and (3.8) proves (G2.2). Theorem G1 proves (G2.3).

This conditioning argument is why no restriction on \(n\varepsilon_\beta\) is needed. The number of excited samples may diverge arbitrarily rapidly; their *fraction* and their contribution to variance relative to the ground covariance vanish. Their residues retain the exact finite-group convolution law instead of being discarded or replaced by a single Poisson approximation.

### 4. Proof of the activation classification

The summability assumption implies that every bounded energy sublevel contains finitely many lattice points. Since \(E\) is finite everywhere, each quotient residue is represented at some finite energy. Therefore the minima and finite sums in (G3.1) exist.

Use the Fourier convention \(\widehat\rho(\chi)=\sum_g\rho(g)\chi(g)\). Then

\[
 1-\widehat\rho_\beta(\chi)
 =\frac{\sum_x e^{-\beta E(x)}(1-\chi([x-b]))}{Z_\beta}
 =A_\chi e^{-\beta\Delta_\chi}
       +o(e^{-\beta\Delta_\chi}).
 \tag{4.1}
\]

The strict positivity of \(\operatorname{Re}A_\chi\) follows because each summand has nonnegative real part, and at least one has positive real part by the definition of \(\Delta_\chi\). The spectral remainder is valid even if the energies are not integer multiples of a common number: each bounded sublevel is finite, so the next unequal energy is separated by a positive gap; its tail is bounded by the summability at \(\beta_0\).

It follows that

\[
 \log|\widehat\rho_\beta(\chi)|
 =-\operatorname{Re}A_\chi e^{-\beta\Delta_\chi}
       (1+o(1)).
 \tag{4.2}
\]

On a finite group, convergence to the uniform law is equivalent to the vanishing of every nontrivial Fourier coefficient. For completeness,

\[
 \tfrac12|\widehat w(\chi)|\le d_{\mathrm{TV}}(w,U_G)
 \le\tfrac12\sum_{\chi\ne1}|\widehat w(\chi)|.
 \tag{4.3}
\]

Apply this to \(\widehat w_{n,\beta}(\chi)=\widehat\rho_\beta(\chi)^n\). By (4.2), these coefficients all vanish exactly when \(n e^{-\beta\Delta_*}\to\infty\). To check the converse for an arbitrary nonconvergent schedule, if the latter condition fails, take a subsequence on which \(n e^{-\beta\Delta_*}\) is bounded. A character attaining \(\Delta_*\) then has Fourier magnitude bounded away from zero. Equations (4.3) and (G2.3) rule out shape distance tending to zero.

A subgroup \(H(r)\) is proper precisely when some nontrivial character is one on every generator with energy at most \(r\). The smallest energy breaking such a character is \(\Delta_\chi\). Consequently all characters are broken by level \(r\) exactly when \(r\ge\max_{\chi\ne1}\Delta_\chi\). This proves the two formulas for \(\Delta_*\).

If \(\log n/\beta\to\kappa\) avoids the strict subgroup-increase levels, then \(\Delta_\chi<\kappa\) for characters nontrivial on \(H(\kappa)\), while \(\Delta_\chi>\kappa\) for characters trivial on \(H(\kappa)\). Their limiting Fourier coefficients are respectively zero and one. These are exactly the Fourier coefficients of \(U_{H(\kappa)}\). A possible energy value at \(\kappa\) that does not enlarge the subgroup cannot be \(\Delta_\chi\) for any character and therefore does not alter this argument. Fourier inversion proves (G3.5). The total-variation distance of \(U_H\) to \(U_G\) is \(1-|H|/|G|\).

At \(n e^{-\beta r_j}\to\lambda\in(0,\infty)\), any character nontrivial on \(H_{j-1}\) has \(\Delta_\chi< r_j\), so its coefficient vanishes. For characters trivial on \(H_{j-1}\), expand (4.1) specifically at level \(r_j\):

\[
 \widehat\rho_\beta(\chi)
 =1+e^{-\beta r_j}\frac1{|V|}
       \sum_{E(x)=r_j}(\chi([x-b])-1)
       +o(e^{-\beta r_j}).
 \tag{4.4}
\]

All lower-energy terms vanish because their residues lie in \(H_{j-1}\). Its nth power converges to

\[
 \exp\!\left[\lambda\sum_{\bar g\ne0}
                    q_{j,\bar g}(\chi(\bar g)-1)\right].
 \tag{4.5}
\]

These are the Fourier coefficients of the stated compound-Poisson law on the quotient, uniformly lifted over \(H_{j-1}\). Finite Fourier inversion proves convergence. Lifting both the law and the uniform law with the same conditional uniform distribution preserves their total-variation distance, giving (G3.7).

### 5. Discrete Gaussians and examples with more than one activation scale

For a fixed positive-definite form \(Q\) and a fixed center \(c\), set

\[
 E(x)=Q[x-c]-\min_{z\in\mathbb Z^d}Q[z-c].
 \tag{5.1}
\]

All summability and gap assumptions hold. The only substantive restriction for Theorems G2--G3 is that the nearest-point set \(V\) affinely spans \(\mathbb R^d\). This is the case for a full-dimensional Delaunay contact cell. The theorem does not assume that the cell is a simplex, that its index is two, or that the excited-shell barycenter equals the ground barycenter. Using the **exact** mean \(\mu_\beta\) in (G2.2) handles nonzero accumulated mean drift even when \(n e^{-\beta\delta}\) is unbounded.

The barrier \(\Delta_*\) can be computed as the smallest energy level whose residue classes generate \(G\). It may exceed the smallest excitation gap: early shells can mix only a proper subgroup. Therefore a condition based only on the total excited mass can be insufficient for convergence to the whole shape class.

As a concrete family entirely within discrete Gaussians, take an orthogonal product of two copies of the retained five-dimensional example, with distinct positive energy multipliers \(a< b\). The ground quotient is \((\mathbb Z/2\mathbb Z)^2\), and the two subgroup-increase levels are \(a/4\) and \(b/4\). For \(n=\exp(\kappa\beta+o(\beta))\) with \(\kappa\) different from those levels, the optimal whole-shape TV errors tend to

\[
 \begin{cases}
 3/4,&0<\kappa< a/4,\\
 1/2,&a/4<\kappa< b/4,\\
 0,&\kappa>b/4.
 \end{cases}
 \tag{5.2}
\]

At the second critical scale \(n e^{-\beta b/4}\to\lambda\), the first parity has already mixed and the error is \(e^{-5\lambda}/2\). At the first scale, it is the distance from the partially mixed first-bit walk with frozen second bit to the four-point uniform law. This example illustrates the hierarchy; it is not offered as a replacement for the general theorem or as a separate new parity mechanism. Products with more blocks realize arbitrarily many strictly separated activation scales as dimension grows.

More general finite groups and shell rates are permitted by the general Gibbs theorem, subject to an actual energy function satisfying the stated assumptions. No assertion is made that every abstract group/rate system is realizable by a positive-definite quadratic form.

### 6. Rare-vertex coupling and the tilted obstruction

This section establishes the coupling estimates for the rare-vertex
tilted obstruction. They are treated separately from Theorem G2 because
the ground covariance in this construction degenerates.

In the retained five-dimensional barycentric lattice, let \(0< a<1/2\), \(c_a=(1-a)c\), \(t=e^{-\beta/4}\), and \(\varepsilon=e^{-a\beta}\). Relative to the vertex \(v_0=0\), the energy is

\[
 E_a(\lambda)=\tfrac12(\sum_{i=0}^5\lambda_i^2-1)+a(1-\lambda_0).
 \tag{6.1}
\]

The six vertices have weights \(1,\varepsilon,\ldots,\varepsilon\). The first odd shell splits into ten weights \(t\sqrt\varepsilon\) and five weights \(t\varepsilon^{3/2}\). Every other state has \(E_a\ge1\), uniformly for \(a\in[0,1/2]\). For the potentially delicate half-integral case \(\lambda_0=3/2\), the least unperturbed energy is \(5/4\), so the tilted energy is at least \(5/4-a/2\ge1\); larger \(\lambda_0\) have a larger quadratic lower bound. Integer \(\lambda_0\le1\) only increases the unperturbed energy, while \(\lambda_0\ge2\) is controlled by its quadratic square and the remaining sum constraint. Compactness of the tilt interval together with the fixed quadratic coefficient gives a uniform summable Gaussian tail above this energy bound.

Thus the mass outside the six vertices is at most \(C(t\sqrt\varepsilon+e^{-\beta})\). Coupling the n samples to the normalized six-vertex law costs at most \(Cn(t\sqrt\varepsilon+e^{-\beta})\). Its five rare vertex counts can in turn be coupled to independent Poisson variables with mean

\[
 \lambda=\frac{n\varepsilon}{1+5\varepsilon}
 \tag{6.2}
\]

at total-variation cost at most \(25n\varepsilon^2\). This last bound follows by the elementary law-of-small-numbers coupling for the independent trials with a common rare-category indicator; it is also the usual multivariate Le Cam bound.

Let \(L_n=n e^{-\beta/2}\to0\) and choose

\[
 v_n=\min\{n^{1/8},L_n^{-1/8}\},\quad
 \varepsilon_n=v_n/n,\quad
 a_n=\log(n/v_n)/\beta.
 \tag{6.3}
\]

Then \(v_n\to\infty\), \(0< a_n<1/2\) eventually, and the above combined TV error is

\[
 \mathcal E_n\le C\{\sqrt{L_n v_n}+L_n^2/n+v_n^2/n\}
            =o(v_n^{-5/2}).
 \tag{6.4}
\]

For the equality, multiply the three terms by \(v_n^{5/2}\): they are bounded respectively by \(L_n^{1/8}\), \(L_n^2 n^{-11/16}\), and \(n^{-7/16}\).

The Poisson vector is pushed forward by the retained integer basis matrix \(B\), with determinant two. Its law lies on the even-fifth-coordinate sublattice. The one-dimensional Poisson local limit, proved directly from its characteristic function or Stirling's formula and exponential tails, gives a TV Gaussian approximation after centering at \(B\lambda\mathbf 1\), with covariance \(\lambda BB^T\). The smallest eigenvalue tends to infinity. Apply Theorem G1 with quotient weights concentrated on the even coset. Since that quotient has order two,

\[
 d_{\mathrm{TV}}(p_{\beta,c_{a_n}}^{*n},\mathcal L_{\mathrm{ext}})
 =d_{\mathrm{TV}}(p_{\beta,c_{a_n}}^{*n},\mathcal U_{\mathrm{coord}})+o(1)
 \longrightarrow\tfrac12.
 \tag{6.5}
\]

For this parity-only application one may enlarge the class to all laws unimodal only on fifth-coordinate fibers: the proof of Theorem G1 needs just the fifth-coordinate translation to generate the two-point quotient.

The stronger pointwise Jensen certificate proposed in the companion contribution is also consistent with this approximation. For \(u=(1,0,0,0,1)^T\),

\[
 B^{-1}(2u)=(1,-1,-1,-1,1)^T.
 \tag{6.6}
\]

Hence at \(k_0=B(\lfloor\lambda\rfloor\mathbf 1)\), both even endpoints \(k_0,k_0+2u\) have product-Poisson masses of order \(v_n^{-5/2}\), while the odd midpoint has product-Poisson mass zero. The actual Gaussian-convolution midpoint mass is at most \(\mathcal E_n=o(v_n^{-5/2})\), and the actual endpoint masses retain their positive leading order. Therefore the actual midpoint log-concavity ratio tends to zero. Transferring this exact Jensen failure to every common kernel center uses the explicit center-tilt invariance argument in Part IX; TV distance itself is not tilt invariant.

### 7. Novelty boundaries, sources, and unresolved claims

The local-limit and compound-Poisson mechanisms are established probability tools. Dolgopyat's multivariate local-limit theorem already identifies Gaussian behavior together with a compact quotient; Dolgopyat--Hafouta's work retains nonzero resonant modes in bounded triangular arrays. The present proof does not claim invention of either principle. Its finite-ground conditioning argument is elementary, and Theorem G1 extends the retained clipping idea rather than introducing clipping or unimodal variation bounds for the first time.

The conclusions established in this part are the unconditional, all-schedule formula for the distance to the *whole* shape class, its general anisotropic version, and the energy/subgroup criterion that determines all separated scales and critical laws for an entire class of cold lattice Gibbs models. The retained Part V Theorem 2.1 only fixes one finite first-shell time and compares to a selected Gaussian; retained Part VI assumes a single parity Gaussian profile. Neither statement gives (G2.3)--(G3.7) under the energy hypotheses above.

Primary sources inspected or retrieved for this comparison:

* Dmitry Dolgopyat, *A Local Limit Theorem for sums of independent random vectors*, Electronic Journal of Probability 21 (2016), paper 39, DOI https://doi.org/10.1214/16-EJP4232. Author full text: https://math.umd.edu/~dolgop/LLTHDRevEJP.pdf. Its introduction and main local-limit assumptions explicitly include a residual compact quotient. The author's PDF header retains a placeholder DOI; the actual DOI above is confirmed in SIAM's reference metadata at https://epubs.siam.org/doi/10.1137/25M1806971.
* Dmitry Dolgopyat and Yeor Hafouta, *Edgeworth expansions for independent bounded integer valued random variables*, Stochastic Processes and their Applications 152 (2022), 486--532, DOI https://doi.org/10.1016/j.spa.2022.07.001. Publisher abstract and open accepted/published text retrieved at https://par.nsf.gov/servlets/purl/10431519; author manuscript https://math.umd.edu/~dolgop/IntExpIndep29-11-2020.pdf. The published abstract describes trigonometric-polynomial corrections and triangular-array counterparts. Those mechanisms are prior art.

The source comparison is not exhaustive and does not constitute external peer review. Exact convex-extension recovery beyond the separately proved obstructions remains a different question. Theorem G2 excludes a degenerate affine span of the fixed ground set; section 6 is an explicitly separate triangular example, not a silent removal of that hypothesis. No claim of dimension-free constants, efficient algorithms for all energy barriers, arbitrary moving quadratic forms, or a uniform upper recovery threshold is made.


---

## Part VIII. Activated lattices at exponential scales

*Activated lattices and the exact shape error at exponential convolution scales*

### 1. Statement and scope

This section considers arbitrary fixed centers, including centers with a unique
nearest lattice point. It does not assume that the zero-temperature ground
distribution has a nonsingular covariance. The observation scale is restricted
to an open interval between excitation energies. Critical equality scales and
rank-deficient activated sets are explicitly excluded from this theorem.

Fix a positive-definite real symmetric matrix Q on R^d and a center b. Set

    e0 = min_{x in Z^d} Q[x-b],     E(x) = Q[x-b] - e0,
    p_beta(x) = exp(-beta E(x)) / Z_beta.

Choose any ground point x0 with E(x0)=0. Let beta_n tend to infinity and suppose

    log(n)/beta_n -> kappa > 0,

where kappa is not an excitation energy E(x). The finite activated set and its
difference lattice are

    S_kappa = {x in Z^d : E(x) < kappa},
    L_kappa = span_Z {x-x0 : x in S_kappa}.

Assume L_kappa has rank d, and write m_kappa=[Z^d:L_kappa]. Neither S_kappa nor
L_kappa depends on n. Let mu_beta and Sigma_beta be the mean and covariance
of the finite distribution p_beta conditioned on S_kappa. Define the full
lattice Gaussian

    G_n(k) proportional to
      exp[-(k-n mu_beta)^T (n Sigma_beta)^(-1)(k-n mu_beta)/2],

and let H_n be G_n conditioned on the coset n x0+L_kappa. The parameters here
are the actual moments of the truncated law; Sigma_beta is not Q^(-1)/(2 beta).

Let U_coord be all probability mass functions on Z^d whose restrictions to
every line parallel to each coordinate axis are unimodal. Let LC_ext be all
mass functions admitting a log-concave extension to R^d. Zero values and
plateau modes are allowed in both classes. Let SLC_ext be the strictly positive
mass functions with a finite integrable strongly log-concave extension.
Thus SLC_ext is contained in LC_ext, which is contained in U_coord.

**Theorem AF (activated-lattice shape plateau).** Under these hypotheses,

    TV(p_beta_n^{*n}, H_n) -> 0,

and

    inf_{q in U_coord} TV(p_beta_n^{*n},q)
      = 1 - 1/m_kappa + o(1),

    inf_{q in LC_ext} TV(p_beta_n^{*n},q)
      = 1 - 1/m_kappa + o(1),

    inf_{q in SLC_ext} TV(p_beta_n^{*n},q)
      = 1 - 1/m_kappa + o(1),

    TV(p_beta_n^{*n},G_n)
      = 1 - 1/m_kappa + o(1).

In particular a nonsaturated full-rank activated lattice gives a positive
whole-class shape obstruction, whereas a saturated activated lattice gives
TV approximation by a strongly extensible Gaussian. The latter statement
does not imply exact convex extensibility of the convolution itself.

The eigenvalues of n Sigma_beta may diverge at different exponential rates.
No bounded condition number or fixed nondegenerate limiting covariance is
assumed. The conclusion is uniform over the approximating distribution q,
including distributions chosen using the entire target or data.

### 2. A finite-support anisotropic local limit lemma

**Lemma AF.1.** Let S be a fixed finite subset of Z^d containing 0 and
generating Z^d as an additive group. Let p_N be probabilities on S with
p_N(0)>=c0>0 and p_*(N)=min_{x in S}p_N(x)>0. Suppose

    N p_*(N) / log(N+1) -> infinity.

Write mu_N=E X, Sigma_N=Cov X and W_N=N Sigma_N. Then the law of a sum of N
independent p_N variables has TV distance tending to zero from the full
lattice Gaussian with center N mu_N and covariance parameter W_N.

Proof. All constants in this proof may depend on S and c0, but not on N or
the individual probabilities. Put M_N=E(XX^T). Cauchy--Schwarz on the event
X!=0 gives

    c0 M_N <= Sigma_N <= M_N.

Because S spans R^d, M_N>=c1 p_* I, whereas M_N<=C1 I. Consequently
lambda_min(W_N)>=c2 N p_* tends to infinity and det(W_N)^(1/2)<=C N^(d/2).

Let phi_N(t)=E exp(i t dot X). The independent-copy identity gives

    1-|phi_N(t)|^2
      = sum_{x,y} p_N(x)p_N(y) [1-cos(t dot (x-y))]
      >= 2 c0 sum_x p_N(x)[1-cos(t dot x)].

On a fixed sufficiently small neighborhood B of zero in [-pi,pi]^d,
all |t dot x| are small and hence

    |phi_N(t)|^N <= exp(-c t^T W_N t).

On the complement of B, the continuous function
sum_{x in S}[1-cos(t dot x)] has a strictly positive minimum: its zeros on
the torus are exactly zero because S generates Z^d. Thus

    |phi_N(t)|^N <= exp(-c N p_*),     t outside B.

The integral of this last bound, multiplied by sqrt(det W_N), tends to zero
by the assumed logarithmic separation.

For a fixed z put t=W_N^(-1/2)z and center the characteristic function.
Every possible centered jump has norm at most a constant D. If
Y=t dot (X-mu_N), then

    N E Y^2 = |z|^2,
    N E |Y|^3 <= D |z|^3 / sqrt(lambda_min W_N).

Taylor's formula with |exp(iu)-1-iu+u^2/2|<=|u|^3/6, followed by the
logarithm expansion at 1, therefore proves

    [exp(-i t dot mu_N) phi_N(t)]^N -> exp(-|z|^2/2).

The Gaussian modulus estimate on B is an integrable majorant after the z
change of variables. Its transformed domain exhausts R^d since
lambda_min W_N tends to infinity. Fourier inversion and dominated
convergence give the uniform local limit

    sup_k | sqrt(det W_N) P(S_N=k)
               - phi_d(W_N^(-1/2)(k-N mu_N)) | -> 0,

where phi_d is the standard Gaussian density. Uniformity follows directly
from the L1 norm of the Fourier error, because the remaining inversion
factor has modulus one.

For completeness, on each fixed ellipsoid
{k: (k-N mu_N)^T W_N^(-1)(k-N mu_N)<=R^2}, the number of lattice points is
O_R(sqrt(det W_N)). To see this, place disjoint unit cubes around the lattice
points; all cubes are contained in the enlarged ellipsoid with radius
R+sqrt(d)/(2 sqrt(lambda_min W_N)). Its volume supplies the bound. Summing
the uniform local error gives convergence of L1 distance on the ellipsoid.
The sum law has exterior probability at most d/R^2 by Chebyshev.
Gaussian Riemann sums, using the same cube enlargement and shrinkage,
converge to the corresponding Gaussian integral and show tightness of the
normalized lattice Gaussian. First let N increase and then R increase.
This proves TV convergence. QED.

The same conclusion holds on any fixed full-rank sublattice L and coset:
apply the lemma after an integer-basis linear identification L=B Z^d.
There is no conditioning loss, and the Gaussian parameter transforms by
B Sigma B^T.

### 3. Why an arbitrary shape candidate cannot improve the error

The following argument also appears in the general quotient-distance
theorem, Theorem G1 in Part VII. It is included here to make the
activated-lattice result self-contained.

**Lemma AF.2 (single-coset shape distance).** Fix a full-rank sublattice
L of index m. Let W_N be positive definite with lambda_min(W_N)->infinity,
and let a_N be arbitrary real centers. Let G_N be the normalized full
lattice Gaussian with these parameters. For arbitrary cosets r_N+L let
H_N be G_N conditioned on r_N+L. Then

    inf_{q in U_coord} TV(H_N,q) = TV(H_N,G_N)+o(1) = 1-1/m+o(1).

Proof. Gaussian Riemann sums on each of the finitely many cosets give
G_N(r_N+L)=1/m+o(1), uniformly in the center and chosen coset. Equivalently,
Poisson summation bounds every nonzero dual-lattice Fourier term by
exp(-c_L lambda_min W_N). Consequently

    sup_k H_N(k) <= C / sqrt(det W_N).

Fix R and restrict to the ellipsoid
B_N(R)={k:(k-a_N)^T W_N^(-1)(k-a_N)<=R^2}. For any q in U_coord define

    q^M(k) = 1_{B_N(R)}(k) min{q(k), M_N},
    M_N = C / sqrt(det W_N),

with C large enough to dominate H_N everywhere. Each coordinate-line
restriction of q^M is unimodal, since a line intersects an ellipsoid in an
interval and clipping preserves unimodality. A nonnegative unimodal
sequence bounded by M_N has total adjacent variation at most 2 M_N.

The number of coordinate-j lines meeting B_N(R) is at most

    C_R sqrt(det (W_N)_{-j,-j})
      = C_R sqrt(det W_N) sqrt((W_N^(-1))_{jj}).

Here the lattice-point count of the projected ellipsoid follows from
disjoint unit cubes as above; the smallest eigenvalue of its covariance
matrix is at least lambda_min W_N. For d=1 the projected line count is 1.
It follows that

    sum_k |q^M(k+e_j)-q^M(k)|
      <= C_R / sqrt(lambda_min W_N) = o_R(1),

uniformly over q. Let alpha_g be the q^M mass on coset g in Z^d/L. The last
display bounds |alpha_{g+e_j}-alpha_g| by o_R(1). Coordinate residues
generate this fixed finite group, so every alpha_g differs from their
average by o_R(1). Since sum_g alpha_g<=1, alpha_g<=1/m+o_R(1).

On the target coset inside the ellipsoid,
min{H_N(k),q(k)}<=min{q(k),M_N}. Hence

    sum_k min{H_N(k),q(k)}
      <= 1/m + o_R(1) + H_N(B_N(R)^c).

Gaussian Riemann sums imply uniform tightness of H_N on this ellipsoid
scale. The identity TV(P,Q)=1-sum min(P,Q), first N->infinity and then
R->infinity, proves the lower bound for all q simultaneously. The upper
bound follows by choosing G_N, which belongs to SLC_ext, and the exact
identity TV(H_N,G_N)=1-G_N(r_N+L). QED.

The ellipsoid and projected-minor estimate are essential. An ambient cube
controlled only by the largest eigenvalue would insert an unbounded
condition-number factor and would not prove the stated anisotropic result.

### 4. Proof of Theorem AF

Coercivity of Q implies that there are only finitely many lattice points
below any energy bound. Since kappa is not an energy, put

    E_max = max_{x in S_kappa} E(x) < kappa,
    E_next = min_{x notin S_kappa} E(x) > kappa.

For beta>=1 the Gaussian tail obeys

    sum_{x notin S_kappa} exp(-beta E(x))
      <= exp[-(beta-1)E_next] sum_x exp(-E(x))
      <= C exp(-beta E_next).

As Z_beta>=1, the mass outside S_kappa is at most this quantity. A product
coupling, followed by the measurable sum map, bounds the TV error from
replacing all n samples by their laws conditioned on S_kappa by

    n C exp(-beta_n E_next) -> 0.

For the truncated law, the probability of the selected ground point x0
is at least 1/|S_kappa|, and every active point has probability at least
exp(-beta_n E_max)/|S_kappa|. Therefore

    n min_{x in S_kappa} p_beta_n(x | S_kappa) / log(n+1)
      >= exp[beta_n(kappa-E_max+o(1))]/(|S_kappa|log(n+1))
      -> infinity.

After subtracting x0 and choosing a fixed basis for L_kappa, Lemma AF.1
applies. It yields TV convergence to H_n and lambda_min(n Sigma_beta_n)
going to infinity. Lemma AF.2 gives the closest-shape distance for H_n;
the infimum of TV distance to any fixed class is 1-Lipschitz as a function
of its first argument. Transfer by the coupling error proves the matching asymptotic formulas
in Theorem AF. QED.

### 5. Finite geometric phase information

For fixed Q,b and x0, the nested lattices L_kappa increase only at excitation
energies. Once the activated set contains x0 and x0+e_j for every j,
L_kappa=Z^d forever. Thus before saturation only finitely many energies
need be inspected. One explicit upper limit is

    K0 = max_{1<=j<=d} E(x0+e_j).

Enumerate the finite set {x:E(x)<=K0}, sort its distinct energies and, in
each open interval, compute the rank and Smith normal form of the matrix
with columns x-x0 for activated points. Every full-rank open interval has
the exact limit 1-1/m_kappa. Rank-deficient intervals and equality points
are reported as outside Theorem AF, rather than guessed from this rule.
For rational Q,b all energies and the finite enumeration bounds are
available by exact rational arithmetic. This is a finite procedure for
the stated asymptotic plateau problem, not a procedure deciding exact
finite-n convex extensibility.

This rule displays how the ambient lattice, and not just covariance or a
central limit theorem, determines the persistent whole-class approximation
error. A usual weak CLT on the covariance scale does not see the quotient.

### 6. A concrete off-center plateau in the original five-dimensional form

Use the original Q, vertices 0,v1,...,v5, and c=(1,1,1,1,1)/3. For
0< a<1/2 take b=(1-a)c and subtract the ground energy at 0. The exact shell
calculation in Section 2 of Part IX proves:

* E(0)=0 and E(v_i)=a for i=1,...,5;
* every other point with even fifth coordinate has energy at least 1;
* every point with odd fifth coordinate has energy at least 1/4+a/2.

Consequently for

    a < kappa < 1/4+a/2

the activated set is exactly {0,v1,...,v5}; its lattice has index 2. Theorem
AF gives closest-shape TV error tending to 1/2 for
n=exp(kappa beta+o(beta)), at this fixed off-center law. For every kappa in (0,1/2) such an a exists: choose

    max{0,2 kappa-1/2} < a < min{kappa,1/2}.

Exponential tilting of a lattice Gaussian only changes its center, and
tilting an n-fold convolution multiplies its mass by a positive exponential
linear factor. Convex extensibility of its negative logarithm is therefore
unchanged. A positive shape-distance obstruction for the displayed center
disproves exact extensibility for every other common center at the same
Q,beta,n. The drifting-tilt argument in the global-obstruction section
strengthens this fixed-rate corollary to every sequence with
n exp(-beta/2)->0.

### 7. Provenance and limits

Fourier local limit arguments, sublattice spans, Gaussian Riemann sums,
Poisson summation, and Smith normal form are established tools. The new
claim here is their complete connection to the exact optimal distance from
the convolution to the full shape class, using the activated lattice and
allowing arbitrary anisotropic covariance and degenerate ground laws.
It is not a claim of a new central limit theorem mechanism. Parts V--VI already contain the finite-variance single-parity case, and
Part II contains a bounded-precision global interpolation. Those are
preceding results used here. The contribution is the resulting theorem
and its stated consequences. Critical energy levels, rank-deficient
activated lattices, and a sharp global positive-recovery threshold are not
settled by this section.


---

## Part IX. Global obstruction beyond central mixing

*A global obstruction beyond bulk Gaussian mixing*

This part proves a moving-tilt global obstruction for the original five-dimensional form, with the fixed-precision positive result identified separately below.

### 1. The baseline boundary and the new assertion

Part II, Appendix A, establishes a uniform exact saddlepoint
interpolation for fixed upper and lower precision bounds. Consequently, for each fixed positive-definite precision,
sufficiently high convolution powers already have a strongly log-concave
extension. Repeating that assertion would not constitute a new result.

The unresolved issue relevant here is uniformity when the precision grows
with the convolution order. A central-limit or total-variation statement
at one center cannot control exact convexity at every lattice site.
The proof below makes that distinction quantitatively decisive for the
original five-dimensional Gaussian: the global obstruction persists on
an exponential scale strictly larger than the already proved central
parity-mixing scale.

Let

\[
 B=\begin{pmatrix}
 1&0&0&0&1\\
 0&1&0&0&1\\
 0&0&1&0&1\\
 0&0&0&1&1\\
 0&0&0&0&2
 \end{pmatrix},\qquad
 Q=B^{-\mathsf T}\frac{I_5+J_5}{2}B^{-1},\qquad
 c=\frac13(1,1,1,1,1)^{\mathsf T}.
 \tag{1.1}
\]

Thus \(Q\) is exactly the positive-definite matrix of the retained
five-dimensional example. Define

\[
 p_{\beta,b}(x)=Z_{\beta,b}^{-1}
          \exp[-\beta(x-b)^{\mathsf T}Q(x-b)],
 \quad x\in\mathbb Z^5,
 \tag{1.2}
\]

for \(\beta>0\), \(b\in\mathbb R^5\). Let \(\mathcal L_{\rm ext}\)
be the class of probability mass functions on \(\mathbb Z^5\) whose
negative logarithms have finite convex extensions to \(\mathbb R^5\).
Let \(\mathcal U_5\) be the larger class of probability mass functions
whose sequence on every line parallel to the fifth coordinate axis is
unimodal. Zeros and arbitrary peak heights are permitted in
\(\mathcal U_5\). In particular,
\(\mathcal L_{\rm ext}\subseteq\mathcal U_5\).

**Theorem 1.1 (global obstruction at the half-temperature exponent).**
Let \(n\to\infty\) through arbitrary positive integers and
\(\beta_n\to\infty\), and suppose

\[
 L_n:=n e^{-\beta_n/2}\longrightarrow0.
 \tag{1.3}
\]

There are explicit centers \(b_n\), explicit even-sublattice points
\(k_n\), and a fixed integer vector
\(u=(1,0,0,0,1)^{\mathsf T}\) such that:

1. The tilted sums \(P_n=p_{\beta_n,b_n}^{*n}\) satisfy
   \[
   \inf_{q\in\mathcal U_5}\operatorname{TV}(P_n,q)
    \longrightarrow\frac12,
   \qquad
   \inf_{q\in\mathcal L_{\rm ext}}\operatorname{TV}(P_n,q)
    \longrightarrow\frac12.
   \tag{1.4}
   \]
   A positive discrete Gaussian gives the asymptotically optimal upper
   bound in both assertions.
2. For every sequence of common centers \(b'_n\in\mathbb R^5\),
   with \(F_n=p_{\beta_n,b'_n}^{*n}\), one has
   \[
    \frac{F_n(k_n+u)^2}{F_n(k_n)F_n(k_n+2u)}\longrightarrow0.
   \tag{1.5}
   \]
   Hence these convolution powers fail log-concave extensibility for
   all sufficiently large \(n\), for every common center.

The choices in the theorem are

\[
 \begin{split}
 v_n&=\min\{n^{1/8},L_n^{-1/8}\},&
 \varepsilon_n&=v_n/n,&
 a_n&=\frac{\log(n/v_n)}{\beta_n},\\
 b_n&=(1-a_n)c,&
 \lambda_n&=\frac{v_n}{1+5v_n/n},&
 m_n&=\lfloor\lambda_n\rfloor,\qquad
 k_n=B(m_n,m_n,m_n,m_n,m_n)^{\mathsf T}.
 \end{split}
 \tag{1.6}
\]

Eventually \(0< a_n<1/2\), \(\lambda_n\to\infty\), and
\(k_n=2m_n(1,1,1,1,1)^{\mathsf T}\). Thus the obstruction is a
three-point lattice certificate at fully specified locations; it does
not assert only the existence of an unspecified bad direction or phase.

**Corollary 1.2 (bulk approximation and global exact shape separate).**
For any fixed \(\rho\in(1/4,1/2)\), take
\(n=\lfloor e^{\rho\beta}\rfloor\) as \(\beta\to\infty\).
At the original barycentric center \(c\), the retained Part VI theorem
gives

\[
 \inf_{q\in\mathcal L_{\rm ext}}
       \operatorname{TV}(p_{\beta,c}^{*n},q)\longrightarrow0,
 \tag{1.7}
\]

because \(ne^{-\beta/4}\to\infty\). Nevertheless
\(p_{\beta,c}^{*n}\) is not log-concave extensible for all sufficiently
large \(\beta\), by Theorem 1.1. At the explicitly tilted centers
\(b_n\), its distance from the whole shape class instead tends to
\(1/2\). Total variation is not preserved by the exponential tilt;
the exact midpoint ratio is preserved.

For example, \(\rho=3/8\) lies strictly between the two exponents.
The distinction is not a failure of a Gaussian weak limit: the tilted
laws below also have a nondegenerate Gaussian limit after their own
centering and scaling. Their unresolved parity remains visible at
individual lattice points.

**Corollary 1.3 (lower bound on eventual global recovery).**
Let \(N_{\rm rec}(\beta)\) be the least integer \(N\) such that
\(p_{\beta,b}^{*n}\) has a strongly log-concave extension for every
\(n\ge N\). Its existence for every fixed \(\beta\) follows from
the retained bounded-precision interpolation theorem, and it is
independent of the common center. Then

\[
 \liminf_{\beta\to\infty}
       \frac{\log N_{\rm rec}(\beta)}{\beta}\ge\frac12.
 \tag{1.8}
\]

This is a lower bound. No matching upper bound or sharp global recovery
threshold is claimed here.

### 2. Uniform shell control under a moving tilt

For \(x=(x_1,x_2,x_3,x_4,x_5)\in\mathbb Z^5\), define affine
barycentric coordinates

\[
 \ell_i=x_i-x_5/2\ (1\le i\le4),\quad
 \ell_5=x_5/2,\quad
 \ell_0=1-\sum_{i=1}^4x_i+3x_5/2.
 \tag{2.1}
\]

They sum to one and give a bijection from \(\mathbb Z^5\) onto

\[
 \Lambda=
 \{\ell\in\mathbb Z^6:\textstyle\sum_i\ell_i=1\}
 \ \cup\
 \{\ell\in(\mathbb Z+1/2)^6:\textstyle\sum_i\ell_i=1\}.
 \tag{2.2}
\]

The lattice with integer barycentric coordinates is
\(L=B\mathbb Z^5=\{x:x_5\text{ is even}\}\). The six vertices
are \(V=\{0,e_1,e_2,e_3,e_4,(1,1,1,1,2)\}\); their barycentric
coordinates are the six coordinate unit vectors in \(\mathbb R^6\).
Direct substitution into (1.1) gives

\[
 Q[x-c]-Q[c]=\tfrac12(\|\ell\|^2-1).
 \tag{2.3}
\]

For \(a\in[0,1/2]\), put \(b_a=(1-a)c\). Since
\(c^{\mathsf T}Qv_i=1/2\) for \(1\le i\le5\), the energy
relative to the vertex zero at the tilted center is exactly

\[
 E_a(\ell):=Q[x-b_a]-Q[b_a]
       =\tfrac12(\|\ell\|^2-1)+a(1-\ell_0).
 \tag{2.4}
\]

Let \(\varepsilon=e^{-a\beta}\) and \(t=e^{-\beta/4}\).
The vertex zero has weight one and the other five vertices have weight
\(\varepsilon\) under the unnormalized weights \(e^{-\beta E_a}\).
The fifteen vectors with four barycentric coordinates \(+1/2\) and
two \(-1/2\) form the first odd shell. Ten have \(\ell_0=1/2\)
and weight \(t\sqrt\varepsilon\); five have \(\ell_0=-1/2\)
and weight \(t\varepsilon^{3/2}\).

**Lemma 2.1 (all other points, uniformly in the tilt).**
Every point outside the six vertices and these fifteen odd-shell points
satisfies \(E_a\ge1\) for every \(a\in[0,1/2]\). Consequently,
for every \(\beta\ge1\), the total weight outside the six vertices
obeys

\[
 R_{\beta,a}
  \le 10t\sqrt\varepsilon+5t\varepsilon^{3/2}
         +C_0e^{-\beta}
  \le15t\sqrt\varepsilon+C_0e^{-\beta},
 \tag{2.5}
\]

where the following explicit universal constant is admissible:

\[
 C_0=2e^{7/4}(2+2\sqrt\pi)^6.
 \tag{2.6}
\]

*Proof.* On the integer part of \(\Lambda\), the original energy
\((\|\ell\|^2-1)/2\) is an integer and is at least one away
from the six unit vectors. If \(\ell_0\le1\), the extra term in
(2.4) is nonnegative. If \(\ell_0=r\ge2\), then the five other
integer coordinates have sum \(1-r\) and squared sum at least
\(r-1\). Therefore

\[
 E_a\ge\frac{r^2+r-2}{2}-\frac{r-1}{2}
       =\frac{r^2-1}{2}\ge\frac32.
 \tag{2.7}
\]

On the half-integer part of \(\Lambda\), a point outside the fifteen
listed points has at least one coordinate of absolute value at least
\(3/2\). Its squared norm is consequently at least \(7/2\), so
its original energy is at least \(5/4\). If \(\ell_0\le1/2\),
the tilt term is again nonnegative. If \(\ell_0=r\ge3/2\), the
other five squared coordinates have sum at least \(5/4\). Hence

\[
 E_a\ge\frac12(r^2+5/4-1)+\frac12(1-r)
       =\frac12(r-1/2)^2+\frac12\ge1.
 \tag{2.8}
\]

It remains to sum infinitely many points, not merely the displayed
shells. Uniformly in \(a\in[0,1/2]\),

\[
 E_a(\ell)\ge\tfrac14\|\ell\|^2-\tfrac34.
 \tag{2.9}
\]

Indeed, \(-a\ell_0\ge-|\ell_0|/2\), and
\(|\ell_0|/2\le\ell_0^2/4+1/4\). For all remaining points,
using \(E_a\ge1\) and \(\beta\ge1\),

\[
 e^{-\beta E_a}\le e^{-(\beta-1)}e^{-E_a}
       \le e^{7/4}e^{-\beta}e^{-\|\ell\|^2/4}.
 \tag{2.10}
\]

Summing and dropping the affine sum constraint bounds the last sum by
the sum of the sixth powers of the one-dimensional Gaussian sums on
\(\mathbb Z\) and \(\mathbb Z+1/2\). Each is at most
\(2+2\sqrt\pi\): bound the first nonnegative term by one and
the remaining decreasing terms by the Gaussian integral, then reflect.
This gives (2.6) and proves (2.5). The
same proof with any fixed polynomial factor in \(\|\ell\|\)
gives a corresponding weighted-moment bound, when needed. \(\square\)

The uniformity includes \(a\) approaching either endpoint. It is
essential because the centers chosen in Theorem 1.1 may approach the
boundary \(a=1/2\); a fixed-\(a\) asymptotic alone would not prove
the theorem.

### 3. Reduction to five independent Poisson variables

Let \(Y_1,\ldots,Y_n\) be independent categorical variables taking
values in \(V\), with probability \(1/(1+5\varepsilon)\) at zero
and probability
\(p=\varepsilon/(1+5\varepsilon)\) at each of the five other
vertices. This is exactly the conditional distribution of
\(p_{\beta,b_a}\) on \(V\). The one-factor total-variation
distance is the probability of falling outside \(V\), at most
\(R_{\beta,a}\). Independent coupling and summation therefore give

\[
 \operatorname{TV}\left(p_{\beta,b_a}^{*n},
                  \mathcal L\left(\sum_{j=1}^nY_j\right)\right)
       \le nR_{\beta,a}.
 \tag{3.1}
\]

Let \(C_i\) count the choices of the \(i\)-th nonzero vertex.
Then \(\sum_jY_j=BC\), and \(C\) is a multinomial count vector.
For completeness, its elementary Poisson approximation follows by
comparing one categorical trial with five independent Poisson variables
of means \(p\). The latter have total count \(\operatorname{Poi}(5p)\)
and, conditional on count one, the same choice of vertex. The
total-variation distance of \(\operatorname{Ber}(r)\) and
\(\operatorname{Poi}(r)\), for \(0\le r\le1\), is
\(r(1-e^{-r})\le r^2\). Coupling the \(n\) trials and then
summing proves

\[
 \operatorname{TV}(\mathcal L(C),
           \operatorname{Poi}(np)^{\otimes5})
       \le25np^2\le25n\varepsilon^2.
 \tag{3.2}
\]

Write \(\mathsf P_\lambda\) for the law of \(BZ\), where
\(Z_1,\ldots,Z_5\) are independent \(\operatorname{Poi}(\lambda)\).
Equations (2.5), (3.1), and (3.2) give the explicit bound

\[
 \operatorname{TV}(p_{\beta,b_a}^{*n},\mathsf P_{np})
 \le15nt\sqrt\varepsilon+C_0ne^{-\beta}
                       +25n\varepsilon^2.
 \tag{3.3}
\]

Now make the choices (1.6). For all large \(n\), \(L_n<1\),
\(1< v_n< n\), and
\(0<\log(n/v_n)<\log n<\beta_n/2\), proving
\(a_n\in(0,1/2)\). Also \(v_n\to\infty\),
\(v_n/n\to0\), and \(\lambda_n/v_n\to1\). Bound (3.3) becomes

\[
 E_n:=15\sqrt{L_nv_n}
       +C_0\frac{L_n^2}{n}+25\frac{v_n^2}{n}.
 \tag{3.4}
\]

In fact the stronger estimate

\[
 E_n v_n^{5/2}\longrightarrow0
 \tag{3.5}
\]

holds. To check every term, use the two bounds in the minimum defining
\(v_n\):

\[
 \begin{split}
 \sqrt{L_n}\,v_n^3&\le L_n^{1/8},\\
 L_n^2v_n^{5/2}/n&\le L_n^2 n^{-11/16},\\
 v_n^{9/2}/n&\le n^{-7/16}.
 \end{split}
 \tag{3.6}
\]

All three tend to zero. This is stronger than mere weak convergence or
vanishing total variation: it controls the error on the scale of an
individual central lattice mass in five dimensions.

### 4. The exact three-point obstruction

Let \(\lambda=\lambda_n\), \(m=\lfloor\lambda\rfloor\),
and \(k=B(m,m,m,m,m)^{\mathsf T}\). Then \(k\in L\),
\(k+u\notin L\), and

\[
 B^{-1}(2u)=(1,-1,-1,-1,1)^{\mathsf T}=:\delta.
 \tag{4.1}
\]

For \(\pi_\lambda(j)=e^{-\lambda}\lambda^j/j!\), Stirling's
formula at \(m=\lambda+O(1)\) gives

\[
 \mathsf P_\lambda(k)=\pi_\lambda(m)^5
       \sim(2\pi\lambda)^{-5/2}.
 \tag{4.2}
\]

The other even endpoint has the exact ratio

\[
 \frac{\mathsf P_\lambda(k+2u)}{\mathsf P_\lambda(k)}
  =\frac{\lambda^2}{(m+1)^2}\frac{m^3}{\lambda^3}
  =\frac{m^3}{\lambda(m+1)^2}\longrightarrow1.
 \tag{4.3}
\]

The middle point has \(\mathsf P_\lambda(k+u)=0\). Total variation
controls the error on each singleton. Combining (3.5) with (4.2)--(4.3),
and \(\lambda/v_n\to1\), yields

\[
 \begin{split}
 P_n(k)&\sim(2\pi v_n)^{-5/2},\\
 P_n(k+2u)&\sim(2\pi v_n)^{-5/2},\\
 P_n(k+u)&=o(v_n^{-5/2}).
 \end{split}
 \tag{4.4}
\]

This proves (1.5) for the selected centers \(b_n\).

For any two centers \(b,b'\), the single-factor masses satisfy

\[
 p_{\beta,b'}(x)=C e^{\theta^{\mathsf T}x}p_{\beta,b}(x),
 \qquad \theta=2\beta Q(b'-b),\quad C>0.
 \tag{4.5}
\]

The convolution masses therefore satisfy
\(p_{\beta,b'}^{*n}(k)=C^n e^{\theta^{\mathsf T}k}
p_{\beta,b}^{*n}(k)\). Both factors cancel identically from the
midpoint ratio. This proves (1.5) at every other common center, including
centers depending on \(n\).

Every mass function \(f\) with a convex extension of its negative
logarithm would require \(f(k+u)^2\ge f(k)f(k+2u)\). The strict failure
above thus rules out all convex extensions, including nonsmooth ones.
It is not merely a failure of one chosen smooth interpolation.

#### 4.1 A finite-parameter certificate without asymptotic notation

The same construction gives a directly evaluable bound. For
\(\beta\ge1\), \(a\in(0,1/2)\), \(\varepsilon=e^{-a\beta}\),
let

\[
 D=15n e^{-\beta/4}\sqrt\varepsilon+C_0ne^{-\beta}.
 \tag{4.6}
\]

For integers \(m\ge1\) and \(n\ge5m\), put
\(j=(m,m,m,m,m)\), \(j'=j+\delta\), and

\[
 M(j)=\frac{n!}{(n-\sum_i j_i)!\prod_i j_i!}
           \frac{\varepsilon^{\sum_i j_i}}{(1+5\varepsilon)^n}.
 \tag{4.7}
\]

If \(D<1\), the actual odd midpoint has mass at most \(D\),
while the two even endpoints have masses at least
\((1-D)M(j)\) and \((1-D)M(j')\). Indeed, the probability that
all \(n\) factors lie in \(V\) is at least \(1-D\), and on
that event the sum has the categorical law used above. Therefore,
at \(k=Bj\),

\[
 \frac{p_{\beta,b_a}^{*n}(k+u)^2}
      {p_{\beta,b_a}^{*n}(k)p_{\beta,b_a}^{*n}(k+2u)}
 \le \frac{D^2}{(1-D)^2M(j)M(j')}.
 \tag{4.8}
\]

Whenever the right-hand side is below one, this is an explicit
finite-temperature certificate for all common centers by (4.5).
The constant in (2.6) may be upper bounded with elementary Gaussian
integral tails, so the formula does not require evaluating an unknown
normalization or an infinite convolution.

### 5. Distance from the whole shape class

The lower bound must apply to every candidate distribution, including
candidates having spikes much larger than those of the target. The
following proof provides that uniformity.

**Lemma 5.1 (diffuse even-sublattice Poisson laws).** As
\(\lambda\to\infty\),

\[
 \inf_{q\in\mathcal U_5}\operatorname{TV}(\mathsf P_\lambda,q)
 \longrightarrow\frac12,
 \qquad
 \inf_{q\in\mathcal L_{\rm ext}}
             \operatorname{TV}(\mathsf P_\lambda,q)
 \longrightarrow\frac12.
 \tag{5.1}
\]

*Lower bound.* Fix \(R>0\), and let

\[
 K=\{x\in\mathbb Z^5:
       |(B^{-1}x)_i-\lambda|\le R\sqrt\lambda,
                         \ 1\le i\le5\}.
 \tag{5.2}
\]

The target \(P=\mathsf P_\lambda\) has mass
\(t_K=P(K)\ge1-5/R^2\), by the five Poisson variances and the
union bound. For \(\lambda\ge2\), the largest Poisson mass is at
\(m=\lfloor\lambda\rfloor\) (with the usual adjacent tie at
integer means). The factorial lower bound from Stirling and
\(m-\lambda+m\log(\lambda/m)\le0\) give

\[
 \sup_j\pi_\lambda(j)\le(2\pi m)^{-1/2}
                         \le(\pi\lambda)^{-1/2}.
 \tag{5.3}
\]

Thus \(P(x)\le M=(\pi\lambda)^{-5/2}\) everywhere.
The projection of \(K\) onto the first four coordinates has at most

\[
 N_R\le(4R\sqrt\lambda+3)^4
 \tag{5.4}
\]

lattice points, because \(x_i=(B^{-1}x)_i+(B^{-1}x)_5\).
Its intersection with each fifth-coordinate fiber is an interval.

Take any \(q\in\mathcal U_5\), and set
\(q'(x)=1_K(x)\min\{q(x),M\}\), with total mass \(s\le1\).
Restriction to an interval and clipping preserve unimodality on each
fiber. For every finite nonnegative unimodal sequence bounded by \(M\),
the absolute value of its alternating sum is at most \(M\).
To verify this, express it as the integral over levels
\(r\in[0,M]\) of the indicators of its superlevel intervals;
the alternating sum of an integer interval has absolute value at most
one. Summing the fibers gives

\[
 \left|\sum_x(-1)^{x_5}q'(x)\right|\le N_RM.
 \tag{5.5}
\]

The target \(P1_K\) lies on even fifth coordinates and is bounded by
\(M\). Clipping/removing \(q\) therefore decreases its L1 error
against \(P1_K\) by exactly \(1-s\), so

\[
 \begin{split}
 \|P-q\|_1
 &\ge\|P1_K-q\|_1-(1-t_K)\\
 &=\|P1_K-q'\|_1+(1-s)-(1-t_K)\\
 &\ge t_K-N_RM+t_K-s\\
 &\ge2t_K-1-N_RM.
 \end{split}
 \tag{5.6}
\]

Consequently

\[
 \operatorname{TV}(P,q)
 \ge\frac12-\frac5{R^2}
       -\frac{(4R\sqrt\lambda+3)^4}
                    {2(\pi\lambda)^{5/2}}.
 \tag{5.7}
\]

The bound is uniform in \(q\). First let \(\lambda\to\infty\)
and then \(R\to\infty\). Alternatively, choosing
\(R=\lambda^{1/12}\) gives an explicit lower error
\(C\lambda^{-1/6}\), with
\(C=5+7^4/(2\pi^{5/2})\). This proves the required lower bound
for the larger class, hence also for the smaller class.

*Upper bound.* Let \(G_\lambda\) be the probability mass function
on all of \(\mathbb Z^5\) proportional to

\[
 \exp\left[-\frac1{2\lambda}
             \|B^{-1}x-\lambda\mathbf1\|^2\right].
 \tag{5.8}
\]

It belongs to \(\mathcal L_{\rm ext}\), since its negative logarithm
extends to a positive-definite quadratic function. The preimage
\(B^{-1}\mathbb Z^5\) is the disjoint union of \(\mathbb Z^5\)
and \((\mathbb Z+1/2)^5\). Gaussian Riemann sums on these two
grids imply \(G_\lambda(L)\to1/2\). Conditional on \(L\),
the law is exactly the image under \(B\) of five independent lattice
Gaussians of center \(\lambda\) and variance parameter \(\lambda\).

A Poisson law of mean \(\lambda\) and that lattice Gaussian have
total-variation distance tending to zero. One elementary verification
uses Stirling uniformly for \(|j-\lambda|\le R\sqrt\lambda\)
at each fixed \(R\), followed by the Poisson Chebyshev tail bound and
Gaussian Riemann-sum tails, then lets \(R\) increase. Tensorization
over five fixed factors gives

\[
 \operatorname{TV}(\mathsf P_\lambda,G_\lambda(\,\cdot\mid L))
          \longrightarrow0.
 \tag{5.9}
\]

Since the exact distance of a probability measure and its conditional
law on an event is the complement probability,

\[
 \operatorname{TV}(G_\lambda(\,\cdot\mid L),G_\lambda)
       =1-G_\lambda(L)\longrightarrow\frac12.
 \tag{5.10}
\]

The triangle inequality proves the upper bound for the smaller class
and completes the lemma. \(\square\)

The distance from a fixed set of probability laws is 1-Lipschitz in
total variation. Therefore (3.4), \(E_n\to0\), and Lemma 5.1 give
(1.4). The same \(G_{\lambda_n}\) provides its upper bound. This
finishes Theorem 1.1.

### 6. Scope and the remaining positive problem

The new increment is the moving-tilt shell analysis and its conversion
into an explicit, center-invariant global obstruction on the scale
\(n\ll e^{\beta/2}\). The Poisson approximation, Gaussian local
limit, exponential-tilt cancellation, and clipping/parity argument are
established or retained ingredients and are not separately advertised
as new principles.

Theorem 1.1 does not follow from the retained balanced-center expansion:
its dominant tilted law tends to a point mass, its covariance per
summand degenerates, and the relevant diffusion scale is
\(\sqrt{n\varepsilon_n}\), not \(\sqrt n\). The local
Gaussian shape appears only after enough rare ground-vertex choices,
while still rarer odd-lattice choices have not mixed the parity. The
two conditions are compatible precisely through the parameter product
\(n e^{-\beta/2}\) used here.

This note proves a lower obstruction and an exponential separation
from bulk approximation. It does not establish recovery when
\(n e^{-\beta/2}\) is large, decide the bounded critical regime,
or classify all Delaunay faces and tilts. A matching all-site positive
theorem would require additional work. These remaining questions are
not counted as completed conclusions.



---

## Part X. Exact finite certificate

*An exact finite three-point obstruction beyond the original linear-temperature bound*

Use the Q, B, c and u of the global-obstruction theorem. Set

    n = 2^288,       beta = 768 log(2),
    epsilon = 2^-284,       a = 71/192,
    b_a = (121/576,121/576,121/576,121/576,121/576),
    j = (15,15,15,15,15),
    j' = (16,14,14,14,16),
    k = B j = (30,30,30,30,30),
    u = (1,0,0,0,1).

These are exact parameters, not decimal approximations. Since e<3 and
pi<4, the infinite-tail constant in Lemma 2.1 of the global-obstruction
theorem satisfies

    C0 = 2 exp(7/4)(2+2 sqrt(pi))^6 < 2*9*6^6 < 2^20.

Consequently the probability that any of the n samples leaves the six
vertices is bounded by the exact rational number

    D = 15*2^-46 + 2^-460.

The conditional law on the six vertices has rare-vertex weights
epsilon/(1+5 epsilon). For a count vector v of total s equal to 74 or 75,
its probability is

    M(v) = (n)_s epsilon^s /
                  [ (product_i v_i!) (1+5 epsilon)^n ].

The product inequality product_l(1-l/n)>=1-s(s-1)/(2n)>1/2 proves
(n)_s>n^s/2. Furthermore (1+5 epsilon)^n<=exp(5n epsilon)=exp(80)<3^80.
Since n epsilon=16, the two conditional endpoint masses therefore exceed

    M0 = 16^75 / [ 2 (15!)^5 3^80 ],
    M1 = 16^74 / [ 2 (16!)^2 (14!)^3 3^80 ].

The middle point is outside the even-fifth-coordinate sublattice. For the
actual convolution F=p_beta,b_a^{*n}, the mixture bound gives

    F(k+u) <= D,
    F(k) >= (1-D) M0,
    F(k+2u) >= (1-D) M1.

Exact rational comparison now yields

    F(k+u)^2/[F(k)F(k+2u)]
      <= D^2 / [ (1-D)^2 M0 M1 ] < 1/1000000.

The rational upper bound is approximately 1.69812066523e-8; the decimal
is only a display aid. The independently executable certificate compares
integer numerators and denominators, so the strict sign does not use
floating-point arithmetic or a truncated Gaussian convolution.

For every other common center b, exponential tilting multiplies F(k) by
C exp(theta dot k), and this cancels from the ratio. The same strict
three-point inequality therefore holds at the displayed points for every
common center. No function with convex negative logarithm can interpolate
these masses.

The example fixes a large integer n to make the exact proof short. It is
not an efficient enumeration of 2^288 samples or an empirical performance
claim. The original sufficient failure condition beta>=16n does not apply
to this instance; the present certificate follows from the new moving-tilt
energy analysis. This is a verification example for the general theorem,
not a separate source of its asymptotic proof or an additional theorem.


---

## Reading guide to Parts I--VI

*Discrete Gaussian convolution: exact curvature, arithmetic resonance, and sublattice mixing*


### Abstract

We study exact lattice shape under convolution of discrete Gaussian laws. The retained multivariate results establish common-precision two-factor convex extensibility, higher-order failure in an explicit five-dimensional family, finite certificates at every temperature, and eventual exact decision for rational forms. The retained univariate analysis gives parameter-unrestricted curvature expansions at vanishing and diverging tilted variance, the finite-variance limit class, and an arithmetic characterization of exact Gaussian closure. We add four groups of quantitative conclusions with complete proofs. First, the optimal global curvature of two univariate factors has an exact phase formula at every temperature; rational precision ratios yield upward jumps and a denominator-dependent low-temperature growth law. Exact Gaussian aggregation obeys a sharp positive lower bound on the largest individual variance and a single-dropout restriction. Second, the central curvature of every symmetric finite Gaussian convolution has sharp fixed-variance lower and upper envelopes, attained in the limit by a binomial-plus-three-point law and a symmetric Skellam law, respectively. The lower formula changes at half-integer variances, and all equality cases in the explicit symmetric Bernoulli–Poisson class are classified. Third, the original five-dimensional Gaussian has an explicit residual parity obstruction in a joint low-temperature, large-order limit: its total-variation distance from the matching lattice Gaussian tends to exp(-5 lambda)/2 when n exp(-beta/4) tends to lambda. In the finer window 5n exp(-beta/4)-log n tending to s, a specified actual midpoint curvature satisfies nC tending to 9-4 exp(-s). This identifies the exact sign change of that witness without asserting global convexity restoration. Fourth, a clipping and pairing certificate gives a general, candidate-uniform shape-approximation criterion for parity-modulated Gaussian local limits. Applied to the same five-dimensional convolution, its distance to the entire extensible log-concave class, and even to all laws unimodal on every fifth-coordinate fiber, is d_beta^n/2+o(1), where d_beta is the single-factor parity expectation. The matching lattice Gaussian attains this asymptotic infimum. Thus the shape-class approximation error vanishes exactly when n exp(-beta/4) tends to infinity. Classical theta identities, concentration models, nearly periodic local-limit mechanisms, and closest-shape optimization are attributed separately from these candidate-specific conclusions.

### Reading map and conventions

Parts I--VI form a self-contained group of foundational and complementary results. Theorem and equation numbers are local to their named part; every cross-part reference names its part. Parts I and II include the full multivariate and univariate arguments. Parts III--VI develop the phase, curvature, and approximation results described in the table below. Their dependencies on Parts I and II are retained explicitly.

For a mass f on Z^d, a midpoint curvature is C_f(k;u)=log(f(k)^2/[f(k-u)f(k+u)]). A negative value disproves convex extensibility of -log f. Positive values for one direction or one point do not prove full multivariate extensibility. In Parts II–IV, D(q,c) has kernel exp[-q(j-c)^2/2]. In Parts I and V, p_beta has kernel exp[-beta Q[x-c]], so its precision matrix in the first convention is 2 beta Q. The comparison Gaussian in Part V has kernel exp[-6 Q[x-nc]/n], equivalently precision 12Q/n. All logarithms are natural.

| Part | Contents | Relation to the preceding results |
|---|---|---|
| I | Common-precision closure; all-order failure; finite certificates; temperature phases; rational eventual decision | Complete multivariate foundations and proofs |
| II | Every univariate variance regime; exact Gaussian zero-grid closure; bounded-precision multidimensional interpolation | Complete univariate foundations and proofs; used by the later parts |
| III | Exact all-temperature phase optimum; rational/irrational jumps; effective-precision ceiling; sharp individual-variance and dropout bounds | New Theorems B1–B5, with classical identities and Part II dependencies made explicit |
| IV | Sharp fixed-variance central-curvature envelopes and equality cases; exact-variance Gaussian approximation | New ratio theorem in the explicitly defined symmetric class, plus an all-law small-variance lower bound |
| V | Finite-quotient Gaussian modulation; explicit five-dimensional TV defect and critical midpoint curvature | General mechanism credited to prior local-limit theory; new application and constants separated from that mechanism |
| VI | Exact distance to the whole shape class, a general parity criterion, and complete approximation-scale classification | New class-wide consequence; Gaussian comparison is now proved asymptotically optimal over all fiber-unimodal candidates |

### Closest comparisons and precise remaining scope

**Theta arithmetic.** Jacobi product and addition formulas are classical (NIST DLMF §§20.5, 20.7). Cao's published *Integer Matrix Exact Covering Systems and Product Identities for Theta Functions* (IMRN 2011, DOI 10.1093/imrn/rnq253) and the 2025 manuscript *Quadratic Forms, Exact Covering Systems, and Product Identities for Theta Functions* (arXiv:2503.11445v2) already connect covering systems with theta products. Thus neither this connection nor theta factorization itself is a novelty claim. Part III uses these ingredients to determine the complete global-curvature optimizer, the arithmetic discontinuities, and exact aggregation restrictions. Part II supplies the scalar zero-grid closure theorem used in Part III.

**Central probability versus central ratio.** Mattner and Roos, *A shorter proof of Kanter's Bessel function concentration bound* (Probability Theory and Related Fields 139 (2007), 191–205, DOI 10.1007/s00440-006-0043-0), study the same symmetric three-point convolution and Skellam model. Their Theorem 2.1 bounds the sum of two neighboring masses; Remark 2.2(f) supplies relevant Schur-concavity and Fourier-product background. Part IV instead optimizes the ratio g_1/g_0 at exactly fixed variance, with both extremal laws and equality cases. A bound on g_0+g_1 alone does not imply these ratio statements. The original Kanter 1976 full text was not newly accessible; the precise comparison here is to the full Mattner–Roos paper. No global priority claim is made beyond the inspected sources.

**Nearly periodic sums.** Dolgopyat and Hafouta, *Edgeworth expansions for independent bounded integer valued random variables* (Stochastic Processes and their Applications 152 (2022), 486–532, DOI 10.1016/j.spa.2022.07.001; arXiv:2011.14852), retain nonzero resonant Fourier modes in local expansions and explicitly discuss triangular arrays and logarithmic mixing thresholds. Dolgopyat's *A Local Limit Theorem for sums of independent random vectors* (Electronic Journal of Probability 21 (2016), paper 39) already has a multivariate Gaussian envelope with residual compact-quotient structure. Roos, *Refined total variation bounds in the multivariate and compound Poisson approximation* (ALEA 14 (2017), 337–360, DOI 10.30757/ALEA.v14-19), treats compound-Poisson approximation on Abelian semigroups. Part V therefore gives a self-contained specialization and combination of established mechanisms. Its candidate-specific increments are the exact five-dimensional excited-shell generator, the full-Gaussian TV limit, and the midpoint transition nC -> 9-4 exp(-s), including the cancellation of the order-1/n terms and exact twisted centering. The selected witness becoming positive is not a global shape theorem.

**Discipline-level comparison.** Hillion and Johnson, *Discrete versions of the transport equation and the Shepp–Olkin conjecture* (The Annals of Probability 44 (2016), 276–306, DOI 10.1214/14-AOP973), construct a discrete transport framework and weighted log-concavity inequalities and resolve the monotone Shepp–Olkin entropy-concavity case. This is a technically relevant probability benchmark because both works derive structural coefficient inequalities for Bernoulli convolution. The present manuscript does not prove a transport or entropy-concavity theorem of that paper's scope. Its precise contribution is to actual lattice curvature and exact Gaussian aggregation; no equivalence in scope or discipline-wide importance is inferred from the number of results.

**Operational scope.** Kairouz, Liu and Steinke, *The Distributed Discrete Gaussian Mechanism for Federated Learning with Secure Aggregation* (ICML 2021, PMLR 139, 5201–5212), analyze approximate Gaussian aggregation in a privacy protocol. Exact staggered-center designs here fix the entire participant set; their individual-variance and dropout restrictions do not supply an end-to-end protocol, communication improvement, or new privacy guarantee.

**Closest-shape approximation.** Canonne, Diakonikolas, Gouleakis and Rubinfeld, *Testing Shape Restrictions of Discrete Distributions* (STACS 2016, DOI 10.4230/LIPIcs.STACS.2016.25), already formulate exact distance to unimodality and shape-restricted testing. Diakonikolas, Kane and Stewart (arXiv:1606.03077) optimize TV error over the full log-concave class in robust proper learning; Stout (DOI 10.1016/j.csda.2008.08.005) supplies L1 unimodal regression algorithms. Part VI does not invent these optimization targets or improve their algorithms. It proves an exact asymptotic error under a local parity modulation, uniformly over all candidates, and shows when convolution of the original strongly log-concave Gaussian kernels remains separated from the whole shape class. The closest-shape and bounded-variation ingredients are credited; the new claim is the quantitative class-wide consequence and its scope.

The original bounded literature limitation concerning Ligthart arXiv:2606.30330 is preserved: only its primary abstract was accessible, so no full theorem-level exclusion of overlap is claimed. The optimal nonsymmetric fixed-positive-variance envelope, the global multivariate convexity recovery threshold for the original five-dimensional form in the joint regime, the minimal failure dimension, and any complexity improvement for the eventual decision procedure remain unresolved here. None is counted as a result.

---

## Part I. Multivariate foundations

*Discrete Gaussian convolution: closure, finite certificates, and temperature phases*

**Research manuscript — 25 November 2026.** Written proofs and reproducible algebraic certificates; formal verification has not been completed.

### Abstract

We study whether convolution preserves the existence of a log-concave extension of a probability mass function from a lattice to its ambient Euclidean space. For every dimension, every positive-definite precision matrix, and arbitrary two centre parameters, the convolution of two discrete Gaussians with that common precision admits a finite, integrable, strongly log-concave extension. A self-contained proof combines a strict oscillation bound for a periodic Gaussian with global lattice supporting planes and a uniform positive quadratic margin. This positive result cannot be iterated within the larger class of log-concave-extensible distributions. We give one explicit five-dimensional quadratic form for which, for each integer convolution order n at least three, every inverse temperature beta at least 16n produces a strictly positive discrete Gaussian whose n-fold convolution violates a barycentric log-concavity inequality by a factor greater than two. The same failure holds at every centre and in every dimension at least five. A general transfer theorem explains the obstruction through integer-decomposition holes in sets of nearest lattice points. For the explicit family we compute the leading low-temperature defect exactly. Finally, two factors with different precisions can already fail in dimension two. The underlying volume-two Delaunay simplex is classical; the contributions concern exact Gaussian convolution shape and the finite-temperature transfer, rather than a new simplex or the already known failure for general finitely supported distributions.

For every fixed quadratic form and convolution order, a temperature-independent finite set of rational Jensen configurations gives necessary and sufficient conditions for both ordinary and strong extensibility. We identify the zero-temperature convex envelope through Delaunay integer decomposition, resolve critical energy ties by the first unequal excitation coefficient, and prove that only finitely many temperature transitions can occur. For rational quadratic forms, this yields a terminating exact decision procedure for eventual low-temperature behavior, without a complexity bound.

**Keywords:** discrete Gaussian; convolution; log-concave extension; periodic Gaussian; Delaunay simplex; integer decomposition; finite certificates; temperature phases.

### 1. The question and the boundary

For a continuous Gaussian density, convolution stays within the Gaussian family. Restricting the kernel to a lattice and normalizing its values changes this question. In several dimensions, the natural notion studied here asks whether the lattice masses are the values of some log-concave function on the entire ambient space. It requires every barycentric inequality whose arguments are lattice points. Checking coordinate directions, or even all lattice midpoints, is not a substitute for constructing that extension.

Fradelizi, Gavalakis and Rapaport discuss convolution closure in their work on discrete entropy [1]. The publisher's full text, in its Question 40 discussion, singles out the multivariate discrete-Gaussian case and gives a positive separable example. A version distinction is essential. The authors' arXiv version 4, dated 17 December 2025, removes that question and example and adds a Reeve-tetrahedron counterexample for general identically distributed lattice variables in Remark 12 [2]. Thus the unrestricted question has already received a negative answer. The present manuscript addresses the Gaussian-restricted branch: full lattice support, a strictly positive quadratic kernel, and exact finite-parameter shape.

#### 1.1. Precise main conclusions

Write

\[
p_{A,a}(k)=\frac{\exp[-(k-a)^{\mathsf T}A(k-a)/2]}{Z_A(a)},
\qquad k\in\mathbb Z^d,
\]

where $A$ is symmetric positive definite and $a\in\mathbb R^d$. We call a strictly positive mass function *log-concave extensible* when its negative logarithm has a finite convex extension to $\mathbb R^d$. The convention for strong convexity and normalization is specified in Section 2.

**Main theorem.** The following statements hold.

1. For all $d\geq1$, all positive-definite $A$, and all $a,b\in\mathbb R^d$, the convolution $p_{A,a}*p_{A,b}$ admits an integrable strongly log-concave extension. Theorem 2.5 gives a positive modulus and an explicit supremum construction.
2. For the fixed matrix $Q$ in (3.11), every integer $n\geq3$, every $\beta\geq16n$, and every $b\in\mathbb R^5$, the $n$-fold convolution of $p_{2\beta Q,b}$ is not log-concave extensible. An explicit Jensen ratio is strictly less than $1/2$. Block-diagonal embedding gives the same statement in every $d\geq5$.
3. More generally, an integer-decomposition hole among sums of nearest lattice points gives a finite-temperature obstruction by Theorem 3.1. In the explicit family, the ratio is independent of the centre and satisfies

\[
\mathcal J_{\beta,b,n}
=5n(n-1)(2n-3)e^{-\beta/4}+O_n(e^{-\beta/2})
\quad\text{for each fixed }n\geq3.
\]

4. When the two precision matrices may differ, Proposition 2.7 gives a two-dimensional counterexample with specified finite parameters.

5. For every common-precision convolution order and arbitrary centres, Proposition 4.1 and Theorems 4.2–4.4 reduce convex extensibility to an explicit finite linear program, or equivalently to finitely many rational Jensen configurations, each with at most $d+1$ endpoints. Strict positivity of all certificates is equivalent to an integrable strongly log-concave extension. Corollary 4.6 gives one displacement set valid for every inverse temperature of an i.i.d. power.
6. Fix any real positive-definite $Q$ and integer $n\geq2$, and set $p_{\beta,b}=p_{2\beta Q,b}$. The set of $\beta>0$ for which $p_{\beta,b}^{*n}$ is log-concave extensible is independent of $b$ and is a finite union of relatively closed intervals, allowing isolated points. It contains an interval next to zero and is constant at sufficiently large inverse temperature. Away from finitely many temperatures, every feasible extension can be chosen strongly log-concave. Theorems 5.4 and 5.6 describe its zero-temperature energy geometry and complete eventual classification, including exact energy and multiplicity ties.
7. If $Q$ is rational, Theorem 5.8 gives a terminating exact procedure deciding the eventual low-temperature alternative and producing a certified threshold. It does not assert a complexity bound or an algorithm locating every transition temperature.

The first four assertions identify the universal order boundary: two common-precision factors always preserve extensibility, while every fixed higher order has a counterexample. The finite criteria and temperature theorems describe every fixed form and order, but do not enumerate all preserving forms or provide a closed-form list of transition temperatures. Dimension five is not claimed to be minimal, and no single fixed finite temperature is claimed to make every higher convolution power fail simultaneously.

#### 1.2. Prior ingredients and the increment

Regev and Stephens-Davidowitz establish sharp inequalities for Gaussian mass on shifted lattices and derive periodic-Gaussian Hessian and covariance inequalities [3, Theorem 2.1, Proposition 3.1 and Corollary 3.2]. This is a particularly close technical benchmark: exact lattice Gaussian inequalities at arbitrary scales, rather than only a high-temperature approximation. Our positive proof uses elementary Gaussian summation and strict Jensen instead of invoking their covariance theorem. We do not claim that periodic Gaussian identities, covariance identities, or theta parameterization are new. Agostini and Amendola develop the theta-function description and statistical geometry of discrete Gaussian distributions [4].

The negative direction uses classical Delaunay geometry. The relative-volume-two simplex used in Section 3 belongs to Erdahl and Rybnikov's family after a coordinate reflection [7]; the dimension-five volume-two case is also recorded by Santos, Schuermann and Vallentin [8]. We give the quadratic form and verify its complete lattice energy spectrum at the first two levels so that the probabilistic application is self-contained. The step from a geometric hole to a full-support finite-temperature failure, its all-order realization, and the exact defect coefficient are the mathematical assertions studied here.

Gaussian convolution approximations in lattice cryptography, including Genise, Micciancio, Peikert and Walter [5], control closeness to another Gaussian under smoothing hypotheses. Such approximation statements do not by themselves establish an exact convex extension at arbitrary precision. Conversely, our low-temperature counterexample does not contradict those approximation theorems. The general definition of multivariate discrete log-concavity and its use in estimation also precede this work [6].

The recent preprint of Letwin, Reis and Rothvoss [9] constructs continuous strongly log-concave densities with uniform projection to a flat torus and studies consequences for lattice geometry. Its Theorem 1.1 and Section 3 concern that continuous lifting problem, rather than the exact discrete convolution assertions proved here.

Finite convex-envelope descriptions are established tools. Cule, Samworth and Stewart [10] use finite tent-function parameters and convex optimization to compute a multivariate log-concave maximum likelihood estimator. Eisenbrand and Rothvoss [11] obtain a finite residue-class description of parameterized integer hulls, with fixed-parameter algorithmic consequences. These results preclude treating finite parameterization or linear duality alone as our contribution. The present finite criterion uses a quadratic tail margin to control every displacement on an infinite lattice; its temperature consequences additionally require a uniform radius, Gaussian high-temperature expansion, and an excitation-spectrum argument that resolves exact ties. No statistical or integer-programming complexity improvement over [10] or [11] is claimed.

Barvinok [12] studies approximation of theta functions under spectral assumptions, whereas the eventual decision theorem here uses exact rational energy coefficients and makes no efficiency claim. Ligthart's recent preprint [13] explicitly connects periodic convexity of separable integer-program value functions with integer decomposition. Only its primary abstract was accessible for this comparison, so detailed theorem-level priority relative to that work remains a stated literature limitation. Neither general periodic convexity nor its connection with integer decomposition is claimed as a new principle here.

The literature comparison is bounded by the primary materials and access dates identified in this manuscript. It supports the stated differences; it is not a certificate that no equivalent result exists anywhere. No new entropy monotonicity theorem, cryptographic algorithm, or statistical risk bound is claimed.

#### 1.3. Proof structure

Section 2 proves the two-factor result by controlling the finitely many parity phases of the exact convolution formula. Section 3 transfers an integer-decomposition hole to a strict Jensen failure, verifies a five-dimensional example on the entire lattice, bounds its tails at an explicit temperature, and counts its leading defect. Section 4 proves the finite criteria and their uniformity in temperature. Section 5 identifies the zero-temperature envelope, resolves all spectral ties, proves the finite temperature phase diagram, and gives the rational-input eventual decision procedure. Section 6 records the remaining boundaries and the role of the finite reproducibility checks.

### 2. Two Gaussian factors with a common precision

Throughout this section, $d\geq1$, $Q\in\mathbb R^{d\times d}$ is symmetric positive definite, and

\[
 \lVert x\rVert_Q^2=x^{\mathsf T}Qx.
\]

For a kernel centre $a\in\mathbb R^d$, define the discrete Gaussian mass function

\[
 p_{Q,a}(k)=\frac{\exp(-\lVert k-a\rVert_Q^2/2)}{Z_Q(a)},
 \qquad
 Z_Q(a)=\sum_{z\in\mathbb Z^d}\exp(-\lVert z-a\rVert_Q^2/2),
 \qquad k\in\mathbb Z^d.                                      \tag{2.1}
\]

The centre $a$ and the inverse precision $Q^{-1}$ are parameters of the Gaussian kernel. They need not be the expectation and covariance of its lattice restriction. All normalizing constants in (2.1) are finite and strictly positive.

A strictly positive lattice mass function $q$ is *log-concave extensible* if there is a finite convex function $F:\mathbb R^d\to\mathbb R$ satisfying

\[
 F(k)=-\log q(k)\quad(k\in\mathbb Z^d).
\]

It admits a *strongly log-concave extension* if such an $F$ can be chosen so that $F(x)-\gamma\lVert x\rVert_2^2/2$ is convex for some $\gamma>0$. The associated extension is $e^{-F}$. Its integral over Euclidean space is not required to be one: the extension must preserve the specified lattice masses. The extensions constructed below are integrable.

We use the Gaussian periodization

\[
 \rho_Q(x)=\sum_{z\in\mathbb Z^d}\exp(-\lVert z-x\rVert_Q^2),
 \qquad x\in\mathbb R^d.                                    \tag{2.2}
\]

#### Lemma 2.1. Strict oscillation bound along a lattice direction

For every $x\in\mathbb R^d$ and nonzero $v\in\mathbb Z^d$, the function

\[
 H(t)=\rho_Q(x+tv),\qquad t\in\mathbb R,
\]

is positive, smooth and $1$-periodic. Writing $A=\lVert v\rVert_Q^2>0$, it satisfies

\[
 \frac{\max_{t\in\mathbb R}H(t)}{\min_{t\in\mathbb R}H(t)}
 < e^{A/4}.                                                   \tag{2.3}
\]

Consequently,

\[
 \rho_Q(x+v/2)< e^{\lVert v\rVert_Q^2/4}\rho_Q(x).             \tag{2.4}
\]

**Proof.** Let $\lambda>0$ be the smallest eigenvalue of $Q$. On a compact set of centres, every differentiated summand in (2.2) is bounded by a fixed polynomial in $\lVert z\rVert_2$ times $C\exp(-\lambda\lVert z\rVert_2^2/2)$. The latter bound is summable over $\mathbb Z^d$. Thus the Gaussian series is finite and can be differentiated term by term on compact sets. Positivity is immediate. The substitution $z\mapsto z-v$ proves $H(t+1)=H(t)$.

Choose a point $t_0$ at which $H$ attains its period maximum. Put $c=x+t_0v$, and let $Y$ have the probability mass function

\[
 \mathbb P(Y=z)=\frac{e^{-\lVert z-c\rVert_Q^2}}{\rho_Q(c)}.
\]

Since $H'(t_0)=0$, termwise differentiation gives

\[
 \mathbb E\bigl[v^{\mathsf T}Q(Y-c)\bigr]=0.                 \tag{2.5}
\]

Expanding the square and applying Jensen's inequality, for every $s\in\mathbb R$ we obtain

\[
 \begin{split}
 \frac{H(t_0+s)}{H(t_0)}
 &=e^{-As^2}\,
   \mathbb E\exp\bigl(2s\,v^{\mathsf T}Q(Y-c)\bigr)\\
 &\geq e^{-As^2}.                                           \tag{2.6}
 \end{split}
\]

For $s\neq0$, this inequality is strict. Indeed, $Qv\neq0$, and some coordinate of $Qv$ is nonzero. Every lattice point has strictly positive probability, so the random variable $v^{\mathsf T}Q(Y-c)$ is nonconstant. Strict convexity of the exponential therefore makes Jensen's inequality strict.

Given any $t$, choose an integer translate of $t_0$ whose distance from $t$ is at most $1/2$. If that distance is nonzero, (2.6) yields

\[
 H(t)>H(t_0)e^{-A/4}.
\]

If the distance is zero, the same strict inequality follows from $A>0$ and $H(t)=H(t_0)$. Apply this conclusion at a point attaining the period minimum. This proves (2.3), and (2.4) is an immediate consequence. $\square$

#### Lemma 2.2. Exact convolution and lattice supporting planes

Let $a,b\in\mathbb R^d$, $m=a+b$, $\delta=a-b$, and $q=p_{Q,a}*p_{Q,b}$. Then

\[
 q(k)=\frac{e^{-\lVert k-m\rVert_Q^2/4}}{Z_Q(a)Z_Q(b)}
        \rho_Q\!\left(\frac{k+\delta}{2}\right).             \tag{2.7}
\]

Set $F(k)=-\log q(k)$ and $g_k=Q(k-m)/2$. For every $k\in\mathbb Z^d$ and nonzero $v\in\mathbb Z^d$,

\[
 F(k+v)>F(k)+g_k^{\mathsf T}v.                               \tag{2.8}
\]

**Proof.** Direct expansion gives

\[
 \begin{split}
 \frac{\lVert z-a\rVert_Q^2+\lVert k-z-b\rVert_Q^2}{2}
 =\frac{\lVert k-m\rVert_Q^2}{4}
  +\left\lVert z-\frac{k+\delta}{2}\right\rVert_Q^2.
                                                                  \tag{2.9}
 \end{split}
\]

Summing (2.9) after exponentiation proves (2.7). Write

\[
 T(k)=\rho_Q\!\left(\frac{k+\delta}{2}\right),\qquad
 C=\log Z_Q(a)+\log Z_Q(b).
\]

Thus

\[
 F(k)=C+\frac14\lVert k-m\rVert_Q^2-\log T(k).               \tag{2.10}
\]

The exact supporting-plane defect is

\[
 \begin{split}
 D(k,v)
 &:=F(k+v)-F(k)-g_k^{\mathsf T}v\\
 &=\frac14\lVert v\rVert_Q^2+\log T(k)-\log T(k+v).          \tag{2.11}
 \end{split}
\]

Applying (2.4) at $x=(k+\delta)/2$ proves $D(k,v)>0$, which is (2.8). $\square$

#### Theorem 2.3. Common-precision two-factor closure in every dimension

For every positive-definite $Q$ and every pair of centres $a,b\in\mathbb R^d$, the mass function $p_{Q,a}*p_{Q,b}$ is log-concave extensible. One explicit convex extension of its negative logarithm is

\[
 \overline F(x)=\sup_{k\in\mathbb Z^d}
       \bigl\{F(k)+g_k^{\mathsf T}(x-k)\bigr\}.              \tag{2.12}
\]

**Proof.** The function in (2.12) is a supremum of affine functions, hence is convex wherever it is finite. Periodicity of $\rho_Q$ implies that $T(k)$ depends only on $k\bmod 2\mathbb Z^d$. There are consequently finite constants

\[
 0< T_{\min}:=\min_{k\in\mathbb Z^d}T(k)
 \leq T_{\max}:=\max_{k\in\mathbb Z^d}T(k)<\infty.          \tag{2.13}
\]

Completing the square in the affine expression gives

\[
 F(k)+g_k^{\mathsf T}(x-k)
 =C+\frac14\lVert x-m\rVert_Q^2
    -\frac14\lVert x-k\rVert_Q^2-\log T(k).                 \tag{2.14}
\]

It follows that the supremum is bounded above by

\[
 C+\tfrac14\lVert x-m\rVert_Q^2-\log T_{\min}.
\]

It is bounded below by the finite value of any one affine term. Therefore $\overline F$ is finite on all of $\mathbb R^d$.

At any lattice point $j$, Lemma 2.2, including equality when $k=j$, shows that

\[
 F(k)+g_k^{\mathsf T}(j-k)\leq F(j)
 \quad\hbox{for every }k,
\]

and the term $k=j$ attains equality. Thus $\overline F(j)=F(j)$. Choosing a coordinatewise nearest lattice point $k$ to $x$ in (2.14) also gives $\overline F(x)\geq C+\lVert x-m\rVert_Q^2/4-\log T_{\max}-d\lVert Q\rVert_{\mathrm{op}}/16$, so $e^{-\overline F}$ is integrable. This proves the required convex extension on the entire lattice. In particular, the argument verifies all barycentric log-concavity constraints through a global convex extension; it does not rely on testing a finite set of coordinate directions. $\square$

#### Lemma 2.4. Uniform positive quadratic margin

For the convolution in Theorem 2.3, there is a constant $\eta>0$, depending only on $Q$ and $\delta=a-b\bmod2\mathbb Z^d$, such that

\[
 D(k,v)\geq\eta\lVert v\rVert_2^2
 \quad\hbox{for all }k,v\in\mathbb Z^d.                    \tag{2.15}
\]

The constant can be obtained by a finite minimum once the $2^d$ phase values in (2.13) are fixed.

**Proof.** Let $\lambda=\lambda_{\min}(Q)>0$,

\[
 K=\log(T_{\max}/T_{\min})\geq0,
 \qquad R=\max\{1,\sqrt{8K/\lambda}\}.
\]

Equation (2.11) implies

\[
 D(k,v)\geq\frac{\lambda}{4}\lVert v\rVert_2^2-K.
                                                                  \tag{2.16}
\]

For $\lVert v\rVert_2>R$, this is at least $\lambda\lVert v\rVert_2^2/8$. For the remaining nonzero $v$, there are only finitely many vectors to consider. The defect depends on $k$ only through its residue modulo $2\mathbb Z^d$, and every one of these finitely many defects is strictly positive by Lemma 2.2. Hence

\[
 \eta=\min\left\{\frac{\lambda}{8},
   \min_{\substack{r\in\{0,1\}^d,\ v\in\mathbb Z^d\\
                    0<\lVert v\rVert_2\leq R}}
       \frac{D(r,v)}{\lVert v\rVert_2^2}\right\}>0           \tag{2.17}
\]

satisfies (2.15). The finite set in (2.17) is nonempty because $R\geq1$. The case $v=0$ holds with equality. $\square$

#### Theorem 2.5. Strongly log-concave extension

Every convolution in Theorem 2.3 admits a strongly log-concave, integrable extension. In the notation of Lemma 2.4, the function

\[
 F_\eta(x)=\sup_{k\in\mathbb Z^d}
  \left\{F(k)+g_k^{\mathsf T}(x-k)
                 +\eta\lVert x-k\rVert_2^2\right\}          \tag{2.18}
\]

is finite, equals $-\log q$ on $\mathbb Z^d$, and is $2\eta$-strongly convex. Thus $e^{-F_\eta}$ is a $2\eta$-strongly log-concave extension of $q$.

**Proof.** At an integer point $j$, (2.15) says that every term in (2.18) is at most $F(j)$. The term $k=j$ is exactly $F(j)$. Therefore the extension has the prescribed lattice values.

Each function inside the supremum becomes affine after subtracting $\eta\lVert x\rVert_2^2$. Consequently $F_\eta(x)-\eta\lVert x\rVert_2^2$ is convex, provided finiteness is established. By (2.14), the expression in braces equals

\[
 C+\frac14\lVert x-m\rVert_Q^2-\log T(k)
  -(x-k)^{\mathsf T}\bigl(Q/4-\eta I\bigr)(x-k).             \tag{2.19}
\]

Our choice $\eta\leq\lambda/8$ makes $Q/4-\eta I$ positive definite. Equation (2.19) gives the finite upper bound

\[
 F_\eta(x)\leq C+\frac14\lVert x-m\rVert_Q^2-\log T_{\min}.
\]

A lower bound follows by selecting a coordinatewise nearest lattice point $k$ to $x$; then $\lVert x-k\rVert_2^2\leq d/4$. In particular,

\[
 F_\eta(x)\geq C+\frac14\lVert x-m\rVert_Q^2-\log T_{\max}
 -\frac d4\lVert Q/4-\eta I\rVert_{\mathrm{op}}.             \tag{2.20}
\]

Finiteness, strong convexity, and integrability of $e^{-F_\eta}$ follow. The lower bound in (2.20) also makes explicit the Gaussian decay of the extension. $\square$

The same conclusions hold on an arbitrary full-rank lattice $\Lambda=B\mathbb Z^d$: replacing lattice coordinates by $B^{-1}x$ changes the kernel precision to $B^{\mathsf T}QB$. Positive definiteness and convex extensibility are preserved by this invertible linear change. Strong convexity is preserved with a possibly different positive modulus.

#### Proposition 2.6. Exponential tilting and invariance of the centre

Let $p_1,\ldots,p_n$ be lattice probability mass functions whose exponential moments

\[
 M_i(\ell)=\sum_{k\in\mathbb Z^d}e^{\ell^{\mathsf T}k}p_i(k)
\]

are finite at a fixed $\ell\in\mathbb R^d$. Define $p_i^{(\ell)}(k)=e^{\ell^{\mathsf T}k}p_i(k)/M_i(\ell)$. Then

\[
 (p_1^{(\ell)}*\cdots*p_n^{(\ell)})(k)
 =\frac{e^{\ell^{\mathsf T}k}}{\prod_{i=1}^nM_i(\ell)}
       (p_1*\cdots*p_n)(k).                                 \tag{2.21}
\]

For strictly positive mass functions, log-concave extensibility and the existence of an extension with a given strong-convexity modulus are invariant under this transformation. In particular, for fixed $Q$ and $n$, whether $p_{Q,a}^{*n}$ is log-concave extensible is independent of $a\in\mathbb R^d$.

**Proof.** In the convolution sum, a tuple $k_1+\cdots+k_n=k$ contributes the common tilt factor $e^{\ell^{\mathsf T}k}$. Factoring it out proves (2.21); nonnegative summands justify the rearrangement. A tilted negative logarithm differs from the original one by the affine function

\[
 -\ell^{\mathsf T}x+\sum_{i=1}^n\log M_i(\ell).
\]

Adding or subtracting an affine function preserves convexity and every specified strong-convexity modulus. This proves both implications.

For Gaussian kernels, all exponential moments exist, and expansion of the square yields

\[
 p_{Q,a}(k)=\frac{e^{(Qa)^{\mathsf T}k}}{M_0(Qa)}p_{Q,0}(k),
 \qquad
 M_0(Qa)=e^{\lVert a\rVert_Q^2/2}\frac{Z_Q(a)}{Z_Q(0)}.
                                                                  \tag{2.22}
\]

Apply (2.21) with all $p_i=p_{Q,0}$. $\square$

This observation allows a low-temperature construction to be analyzed at a convenient nonintegral centre and then transferred to a symmetric, zero-centred Gaussian with the same precision. It preserves every barycentric log-concavity defect because the affine tilt cancels at the barycentre.

#### Proposition 2.7. Unequal precisions can fail in dimension two

Let $a=(1/2,1/2)^{\mathsf T}$, $t=8$, and

\[
 Q_+=t\begin{pmatrix}2&1\\1&2\end{pmatrix},\qquad
 Q_-=t\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
                                                                  \tag{2.23}
\]

Both matrices are positive definite. The convolution $q=p_{Q_+,a}*p_{Q_-,a}$ is not log-concave extensible. More precisely,

\[
 q(0,1)=q(2,1),\qquad
 \frac{q(1,1)}{q(0,1)}<\frac{64}{225}<1.                    \tag{2.24}
\]

**Proof.** The eigenvalues of both precision matrices are $t$ and $3t$. Define

\[
 T_A(s)=\sum_{j\in\mathbb Z}e^{-A(j-s)^2},
 \qquad
 r(k)=\frac14\binom{2k_1-k_2+1}{-k_1+2k_2+1}.
\]

A direct quadratic identity is

\[
 \begin{split}
 &\frac12\bigl((z-a)^{\mathsf T}Q_+(z-a)
       +(k-z-a)^{\mathsf T}Q_-(k-z-a)\bigr)\\
 &\hspace{2cm}=2t\lVert z-r(k)\rVert_2^2
       +\frac{3t}{8}\lVert k-(1,1)^{\mathsf T}\rVert_2^2.
                                                                  \tag{2.25}
 \end{split}
\]

Therefore, with the same positive normalizing factor omitted from all three values,

\[
 \begin{split}
 q(1,1)&\ \propto\ T_{2t}(1/2)^2,\\
 q(0,1)=q(2,1)&\ \propto\ e^{-3t/8}T_{2t}(0)T_{2t}(1/4).
                                                                  \tag{2.26}
 \end{split}
\]

Here we used $T_A(s+1)=T_A(s)=T_A(-s)$. At $t=8$,

\[
 \begin{split}
 T_{16}(1/2)
 &=2e^{-4}\sum_{j=0}^{\infty}e^{-16j(j+1)}
 \leq\frac{2e^{-4}}{1-e^{-32}},\\
 T_{16}(0)&\geq1,\qquad T_{16}(1/4)\geq e^{-1}.              \tag{2.27}
 \end{split}
\]

The geometric upper bound follows from $j(j+1)\geq2j$ for every integer $j\geq0$. Equations (2.26)–(2.27) imply

\[
 \frac{q(1,1)}{q(0,1)}
 \leq\frac{4e^{-4}}{(1-e^{-32})^2}
 <\frac{1/4}{(15/16)^2}=\frac{64}{225}.                      \tag{2.28}
\]

For the last strict inequality it is enough that $e^4>16$ and $e^{32}>16$, which follow, for example, from the positive Taylor series of the exponential. Since $(1,1)$ is the midpoint of $(0,1)$ and $(2,1)$, every log-concave extension would require

\[
 q(1,1)^2\geq q(0,1)q(2,1)=q(0,1)^2.
\]

This contradicts (2.24). $\square$

The common-precision hypothesis in Theorem 2.3 is therefore material for a theorem applying uniformly to all Gaussian pairs. Proposition 2.7 does not assert that every unequal-precision pair fails.

### 3. Higher powers: the integer-decomposition obstruction

Throughout this section, a probability mass function on \(\mathbb Z^d\) is called log-concave extensible if it is the restriction of a log-concave function on \(\mathbb R^d\). In particular, log-concavity requires the following finite Jensen inequality: if \(z,z_1,\ldots,z_s\in\mathbb Z^d\), \(\alpha_i\geq0\), \(\sum_i\alpha_i=1\), and \(z=\sum_i\alpha_i z_i\), then

\[
q(z)\geq\prod_{i=1}^s q(z_i)^{\alpha_i}.
\tag{3.1}
\]

We use the notation \(Q[x]=x^{\mathsf T}Qx\) for a real symmetric positive-definite matrix \(Q\). The inverse-temperature convention in this section is \(\exp(-\beta Q[x-b])\); a convention with an additional factor \(1/2\) in the exponent requires the corresponding rescaling of the matrix or temperature.

#### A general transfer principle

**Theorem 3.1 (a hole among sums of minimizers obstructs Gaussian convolution).** Let \(Q\) be positive definite, let \(c\in\mathbb R^d\), and define

\[
m=\min_{x\in\mathbb Z^d}Q[x-c],\qquad
V=\{x\in\mathbb Z^d:Q[x-c]=m\},\qquad P=\operatorname{conv}V.
\]

For an integer \(n\geq2\), write

\[
nV=\{v_1+\cdots+v_n:v_j\in V\}.
\]

Suppose that there exists

\[
w\in (nP\cap\mathbb Z^d)\setminus nV.
\tag{3.2}
\]

Then, for all sufficiently large \(\beta\), the \(n\)-fold self-convolution of

\[
p_{\beta,c}(x)=
\frac{\exp(-\beta Q[x-c])}
{\sum_{z\in\mathbb Z^d}\exp(-\beta Q[z-c])}
\qquad (x\in\mathbb Z^d)
\tag{3.3}
\]

is not log-concave extensible. The conclusion holds for the same \(Q\) and \(\beta\) after replacing \(c\) by any centre \(b\in\mathbb R^d\).

More quantitatively, set

\[
E(x)=Q[x-c]-m,\quad s=|V|,\quad
\delta=\min_{x\in\mathbb Z^d\setminus V}E(x)>0,
\quad R_\beta=\sum_{x\notin V}e^{-\beta E(x)}.
\]

For any \(\beta_0>0\), it suffices to take

\[
\beta\geq\beta_0+
\frac1\delta\max\!\left\{0,
\log\!\bigl(2n(s+1)^{n-1}R_{\beta_0}\bigr)\right\}.
\tag{3.4}
\]

At this temperature, one can choose a lattice Jensen configuration for which the value at \(w\) is at most one half of the geometric interpolation of the endpoint values.

*Proof.* Positive definiteness makes \(Q[x-c]\) coercive on the lattice. Thus \(V\) is finite and nonempty, the gap \(\delta\) exists and is positive, and every Gaussian sum appearing below is finite. Subtracting the minimum from the energy does not change the normalized probability mass function. Put

\[
u_\beta(x)=e^{-\beta E(x)},\qquad
Z_\beta=\sum_xu_\beta(x)=s+R_\beta,
\]

and let

\[
C_{\beta,n}(y)=u_\beta^{*n}(y)
=\sum_{x_1+\cdots+x_n=y}
e^{-\beta\sum_{j=1}^n E(x_j)}.
\tag{3.5}
\]

Then \(p_{\beta,c}^{*n}(y)=Z_\beta^{-n}C_{\beta,n}(y)\). Since \(w\in nP\), there are coefficients \(\alpha_v\geq0\), \(\sum_{v\in V}\alpha_v=1\), such that

\[
w=\sum_{v\in V}\alpha_v(nv).
\]

For each \(v\in V\), the tuple \((v,\ldots,v)\) gives \(C_{\beta,n}(nv)\geq1\). By contrast, (3.2) implies that every tuple contributing to \(C_{\beta,n}(w)\) has at least one entry outside \(V\). Summing over all such tuples, without the constraint on their sum, yields

\[
C_{\beta,n}(w)\leq(s+R_\beta)^n-s^n.
\tag{3.6}
\]

For \(\beta\geq\beta_0\),

\[
R_\beta\leq R_{\beta_0}e^{-(\beta-\beta_0)\delta}.
\tag{3.7}
\]

In particular, \(R_\beta\to0\). This proves the qualitative assertion because eventually \(C_{\beta,n}(w)<1\), while every endpoint coefficient is at least one. For (3.4), the bound gives

\[
R_\beta\leq\frac{1}{2n(s+1)^{n-1}}\leq1.
\]

Consequently, the mean value theorem applied to \(r\mapsto(s+r)^n\) gives

\[
C_{\beta,n}(w)
\leq nR_\beta(s+1)^{n-1}\leq\frac12.
\]

The normalization cancels in (3.1):

\[
\frac{p_{\beta,c}^{*n}(w)}
{\prod_{v\in V}p_{\beta,c}^{*n}(nv)^{\alpha_v}}
=\frac{C_{\beta,n}(w)}
{\prod_{v\in V}C_{\beta,n}(nv)^{\alpha_v}}
\leq\frac12.
\tag{3.8}
\]

It remains to justify the assertion for arbitrary centres. Define

\[
h=2\beta Q(b-c),\qquad
M(h)=\sum_{x\in\mathbb Z^d}e^{h^{\mathsf T}x}p_{\beta,c}(x).
\]

Completing the square shows that \(M(h)<\infty\) and

\[
p_{\beta,b}(x)=\frac{e^{h^{\mathsf T}x}}{M(h)}p_{\beta,c}(x),
\qquad
p_{\beta,b}^{*n}(y)=
\frac{e^{h^{\mathsf T}y}}{M(h)^n}p_{\beta,c}^{*n}(y).
\tag{3.9}
\]

The additional factors cancel in every lattice Jensen ratio because the arguments satisfy an affine relation. Hence the same failure, with the same ratio, occurs at every centre \(b\). \(\square\)

**Remark 3.2.** When \(P\) is a Delaunay cell for the quadratic form \(Q\), condition (3.2) is a lattice-point hole in the \(n\)-fold sum of the nearest lattice points. The theorem is a sufficient obstruction. It neither characterizes all possible failures of Gaussian convolution nor gives a minimal dimension for such failures.

#### An explicit five-dimensional empty ellipsoid

Let \(e_1,\ldots,e_5\) be the standard basis of \(\mathbb R^5\), and set

\[
v_0=0,\qquad v_i=e_i\ (1\leq i\leq4),\qquad
v_5=(1,1,1,1,2)^{\mathsf T}.
\tag{3.10}
\]

Let \(V=\{v_0,\ldots,v_5\}\), \(B=[v_1\ \cdots\ v_5]\), and \(G=(I_5+J_5)/2\), where \(J_k\) is the \(k\times k\) all-ones matrix. Define

\[
Q=B^{-\mathsf T}GB^{-1}
=\begin{pmatrix}
1&\tfrac12&\tfrac12&\tfrac12&-1\\
\tfrac12&1&\tfrac12&\tfrac12&-1\\
\tfrac12&\tfrac12&1&\tfrac12&-1\\
\tfrac12&\tfrac12&\tfrac12&1&-1\\
-1&-1&-1&-1&\tfrac74
\end{pmatrix},
\qquad
c=\tfrac13(1,1,1,1,1)^{\mathsf T}.
\tag{3.11}
\]

The matrix \(Q\) is positive definite because \(G\) is positive definite and \(\det B=2\). The simplex \(P=\operatorname{conv}V\) therefore has relative lattice volume two. We now verify the entire lattice minimum problem explicitly.

**Lemma 3.3 (barycentric lattice and exact energy gap).** For the matrix and centre in (3.11),

\[
\min_{x\in\mathbb Z^5}Q[x-c]=\frac5{12},
\]

the minimizers are exactly the six points of \(V\), and the gap to the next energy level is exactly \(1/4\).

*Proof.* For \(x=(x_1,x_2,x_3,x_4,t)\), write its affine barycentric coordinates with respect to (3.10) as

\[
\lambda_i=x_i-\frac t2\quad(1\leq i\leq4),\qquad
\lambda_5=\frac t2,\qquad
\lambda_0=1-\sum_{i=1}^4x_i+\frac{3t}{2}.
\tag{3.12}
\]

Then \(\sum_{i=0}^5\lambda_i=1\) and \(x=\sum_{i=0}^5\lambda_i v_i\). Formula (3.12) is a bijection between \(\mathbb Z^5\) and

\[
\left\{\lambda\in\mathbb Z^6:\sum_{i=0}^5\lambda_i=1\right\}
\;\cup\;
\left\{\lambda\in(\mathbb Z+\tfrac12)^6:
\sum_{i=0}^5\lambda_i=1\right\}.
\tag{3.13}
\]

Indeed, even \(t\) produces integer coordinates and odd \(t\) produces half-integer coordinates. Conversely, either class in (3.13) maps back to the integer point given by \(x_i=\lambda_i+\lambda_5\) and \(t=2\lambda_5\).

The centre is the barycentre of the six vertices, so its barycentric coordinates are all \(1/6\). Since \(Q=B^{-\mathsf T}GB^{-1}\), a direct calculation gives

\[
Q[x-c]
=\frac12\sum_{i=0}^5(\lambda_i-\tfrac16)^2
=\frac12\left(\sum_{i=0}^5\lambda_i^2-\frac16\right).
\tag{3.14}
\]

For integer \(\lambda\) with coordinate sum one, \(\sum_i\lambda_i^2\geq1\), with equality exactly at the six unit vectors. Moreover, \(\sum_i\lambda_i^2\equiv\sum_i\lambda_i=1\pmod2\), so every other integer point has squared norm at least three. For half-integer \(\lambda\), each square is at least \(1/4\), giving \(\sum_i\lambda_i^2\geq3/2\). Equality is possible: precisely four coordinates are \(+1/2\) and two are \(-1/2\), and their sum is one. There are \(\binom62=15\) such points.

It follows that the reduced energy has the exact expression

\[
E(x)=Q[x-c]-\frac5{12}
=\frac12\left(\sum_{i=0}^5\lambda_i^2-1\right).
\tag{3.15}
\]

It vanishes exactly on \(V\). At every other integer-barycentric point it is at least one; at every half-integer-barycentric point it is at least \(1/4\), attained at the fifteen points just described. This proves all assertions. \(\square\)

#### Every convolution order at least three admits a strictly positive Gaussian counterexample

**Theorem 3.4 (an explicit family for all higher orders).** Fix the matrix \(Q\) in (3.11). For every integer \(n\geq3\), every real \(\beta\geq16n\), and every centre \(b\in\mathbb R^5\), the probability mass function

\[
p_{\beta,b}(x)=
\frac{e^{-\beta Q[x-b]}}
{\sum_{z\in\mathbb Z^5}e^{-\beta Q[z-b]}}
\tag{3.16}
\]

is strictly positive and has an analytic, strongly log-concave extension to \(\mathbb R^5\), whereas its \(n\)-fold self-convolution is not log-concave extensible.

An explicit Jensen certificate uses

\[
w=(1,1,1,1,1)^{\mathsf T},\qquad
\alpha_0=1-\frac{5}{2n},\qquad
\alpha_i=\frac{1}{2n}\quad(1\leq i\leq5),
\tag{3.17}
\]

for which \(w=\sum_{i=0}^5\alpha_i(nv_i)\), all \(\alpha_i>0\), and

\[
\frac{p_{\beta,b}^{*n}(w)}
{\prod_{i=0}^5p_{\beta,b}^{*n}(nv_i)^{\alpha_i}}
<\frac12.
\tag{3.18}
\]

*Proof.* The identity \(w=\frac12\sum_{i=0}^5v_i\) gives (3.17). Every sum of vertices from \(V\) has even fifth coordinate, whereas \(w\) has odd fifth coordinate. Thus \(w\in nP\cap\mathbb Z^5\) and \(w\notin nV\) for every \(n\geq3\). Theorem 3.1 already yields failure at sufficiently low temperature. We give a fully explicit common formula for the threshold.

Use the reduced energy (3.15) and write

\[
Z_\beta=\sum_{x\in\mathbb Z^5}e^{-\beta E(x)}=6+R_\beta.
\]

For \(s\in\{0,1/2\}\), put

\[
\vartheta_2(s)=\sum_{k\in\mathbb Z}e^{-2(k+s)^2}.
\]

Discarding the sum constraint in (3.13) gives

\[
Z_4\leq e^2\bigl(\vartheta_2(0)^6+
\vartheta_2(1/2)^6\bigr)<100.
\tag{3.19}
\]

For completeness, the numerical constant follows from elementary geometric-series bounds:

\[
\vartheta_2(0)
\leq1+\frac{2e^{-2}}{1-e^{-6}}<\frac43,
\qquad
\vartheta_2(1/2)
\leq\frac{2e^{-1/2}}{1-e^{-4}}<\frac43.
\tag{3.20}
\]

The first bound uses \((k+1)^2-k^2\geq3\) for \(k\geq1\); the second uses \((k+3/2)^2-(k+1/2)^2\geq2\) for \(k\geq0\). The strict estimates follow, for example, from \(e^2>7\), \(e^{1/2}>8/5\), and \(e^2<8\). Thus the right side of (3.19) is less than

\[
16(4/3)^6=\frac{65536}{729}<100.
\]

By the exact gap \(1/4\), for all \(\beta\geq4\),

\[
R_\beta\leq R_4e^{-(\beta-4)/4}
<100e^{-(\beta-4)/4}.
\tag{3.21}
\]

When \(R_\beta\leq1\), (3.6) gives

\[
C_{\beta,n}(w)
\leq(6+R_\beta)^n-6^n
\leq nR_\beta7^{n-1}
<100n7^{n-1}e^{-(\beta-4)/4}.
\tag{3.22}
\]

One explicit threshold is therefore

\[
\beta\geq4+4\log(200n7^{n-1}).
\tag{3.23}
\]

The simpler threshold \(\beta\geq16n\) also suffices for all \(n\geq3\). Indeed, let

\[
a_n=100n7^{n-1}e^{1-4n}.
\]

We have \(a_3=14700e^{-11}<1/2\), since \(e^{11}>2\cdot7^5>29400\). Moreover,

\[
\frac{a_{n+1}}{a_n}
=\frac{n+1}{n}\,7e^{-4}
<\frac43\frac7{49}=\frac4{21}<1
\qquad(n\geq3).
\]

Also \(100e^{1-4n}<1\) for \(n\geq3\), so the prerequisite \(R_\beta\leq1\) holds. Thus \(C_{\beta,n}(w)<1/2\), while \(C_{\beta,n}(nv_i)\geq1\), proving (3.18) at centre \(c\). Equation (3.9) proves exactly the same inequality for every centre \(b\).

Finally, the function

\[
x\longmapsto
\frac{e^{-\beta Q[x-b]}}
{\sum_{z\in\mathbb Z^5}e^{-\beta Q[z-b]}}
\qquad(x\in\mathbb R^5)
\]

is analytic and positive, and the Hessian of its logarithm is \(-2\beta Q\), a negative-definite matrix. It is therefore a strongly log-concave extension of (3.16). \(\square\)

**Quantifier note.** Theorem 3.4 fixes a single quadratic form \(Q\) and treats every order \(n\geq3\), with a sufficient inverse temperature depending on \(n\). It does not assert that one fixed finite \(\beta\) makes all convolution powers \(n\geq3\) fail simultaneously. In particular, \(n=3\) and \(\beta=48\) give one completely specified counterexample, including at the zero centre \(b=0\).

**Corollary 3.5 (all higher dimensions).** For every integer \(d\geq5\), put \(Q_d=\operatorname{diag}(Q,I_{d-5})\). For every integer \(n\geq3\), every \(\beta\geq16n\), and every \(b\in\mathbb R^d\), the \(n\)-fold convolution of the discrete Gaussian proportional to \(e^{-\beta Q_d[x-b]}\) is not log-concave extensible.

*Proof.* The distribution factors into the five-dimensional distribution of Theorem 3.4 and a positive discrete Gaussian on \(\mathbb Z^{d-5}\). Its convolution factors in the same way. Apply the Jensen certificate at \((w,0)\) and \((nv_i,0)\). All factors from the last \(d-5\) coordinates cancel. The case \(d=5\) is interpreted with no auxiliary factor. \(\square\)

#### The leading defect at low temperature

**Proposition 3.6 (exact leading coefficient).** For each fixed integer \(n\geq3\), define the Jensen ratio

\[
\mathcal J_{\beta,b,n}=
\frac{p_{\beta,b}^{*n}(w)}
{\prod_{i=0}^5p_{\beta,b}^{*n}(nv_i)^{\alpha_i}},
\]

with the arguments and weights in (3.17). Uniformly over the centre in the sense that this ratio is independent of \(b\),

\[
\mathcal J_{\beta,b,n}
=5n(n-1)(2n-3)e^{-\beta/4}
+O_n(e^{-\beta/2})
\qquad(\beta\longrightarrow\infty).
\tag{3.24}
\]

*Proof.* We first count the tuples of total reduced energy \(1/4\) contributing to \(C_{\beta,n}(w)\). Such a tuple consists of one of the fifteen first-excited points from Lemma 3.3 and \(n-1\) ground-state vertices. If \(\lambda^{(j)}\) are the barycentric coordinates of the tuple entries, the target constraint is

\[
\sum_{j=1}^n\lambda^{(j)}
=\left(n-\frac52,\frac12,\frac12,\frac12,\frac12,\frac12\right).
\tag{3.25}
\]

If the excited point has \(\lambda_0=+1/2\), two of its other five coordinates are negative. There are ten choices for those coordinates; the required ground-state multiplicities are \(n-3\) copies of \(v_0\) and one copy of each of the two vertices corresponding to the negative coordinates. For each choice there are \(n!/(n-3)!=n(n-1)(n-2)\) ordered tuples. If the excited point has \(\lambda_0=-1/2\), exactly one of its other five coordinates is negative. There are five choices; the ground-state multiplicities are \(n-2\) copies of \(v_0\) and one copy of the corresponding vertex, giving \(n(n-1)\) ordered tuples for each choice. The resulting coefficient is

\[
A_n=10n(n-1)(n-2)+5n(n-1)
=5n(n-1)(2n-3).
\tag{3.26}
\]

For integer barycentric coordinates, (3.15) is a nonnegative integer. For half-integer barycentric coordinates, writing \(\lambda_i=k_i+1/2\) shows that

\[
E(x)=\frac14+\frac12\sum_i k_i(k_i+1)
\in\frac14+\mathbb Z_{\geq0}.
\]

Every total energy is therefore a nonnegative multiple of \(1/4\). After the energy-\(1/4\) tuples just counted are removed, every remaining tuple with sum \(w\) has energy at least \(1/2\). For \(\beta\geq4\), its total contribution is bounded by

\[
e^{-(\beta-4)/2}Z_4^n=O_n(e^{-\beta/2}).
\]

Hence \(C_{\beta,n}(w)=A_ne^{-\beta/4}+O_n(e^{-\beta/2})\). At \(nv_i\), affine independence of the vertices implies that the only zero-energy ordered tuple is \((v_i,\ldots,v_i)\). The same gap estimate consequently gives \(C_{\beta,n}(nv_i)=1+O_n(e^{-\beta/4})\). Substituting these estimates into the unnormalized Jensen ratio proves (3.24) at \(c\). Exact invariance under (3.9) proves the claim at all centres. \(\square\)

#### Scope and geometric provenance

The non-unimodular simplex geometry used here belongs to the established theory of Delaunay simplices. In particular, the relative-volume-two five-dimensional simplex is not claimed as a new geometric object. Erdahl and Rybnikov's family of “fat simplices” includes the coordinate form \(0,e_1,\ldots,e_{d-1},(1,\ldots,1,-(d-3))\); at \(d=5\), reflection of the last coordinate gives (3.10). Santos, Schürmann and Vallentin record that Delaunay simplices are unimodular up to dimension four and that relative volume two first occurs in dimension five. These facts provide context for this construction, not a proof that dimension five is necessary for non-log-concavity of higher Gaussian convolution powers.

The claims established in this section concern the transfer from a lattice hole to a strictly positive discrete Gaussian obstruction, the explicit quadratic form and energy certificate, the finite-temperature bound, all-centre invariance, and the all-orders family for \(n\geq3\). Their literature position is discussed in Section 1.2 and the identified source comparisons. The geometric provenance is documented by [7, Section 3] and [8].

### 4. Finite certificates for quadratic data with a periodic correction

This section gives a finite necessary-and-sufficient test for convex extension of a quadratic function perturbed by finitely many lattice phases. The test applies to every convolution order of discrete Gaussians with a common precision. Strictness of a finite collection of Jensen inequalities characterizes the existence of a strongly convex extension. The finite displacement set can be chosen independently of inverse temperature for an identically distributed Gaussian convolution.

A convex extension below is finite on the whole ambient space. A function is \(\gamma\)-strongly convex when subtracting \(\gamma\lVert x\rVert_2^2/2\) leaves a convex function. Adding an affine function does not change convex extensibility or any specified strong-convexity modulus. Multiplication by a positive scalar preserves extensibility and rescales the modulus.

#### 4.1. Exact phases at an arbitrary convolution order

**Proposition 4.1 (common-precision Gaussian convolution at every order).** Fix \(n\geq2\), \(d\geq1\), a real symmetric positive-definite matrix \(Q\), and arbitrary kernel centres \(a_1,\ldots,a_n\in\mathbb R^d\). Use the convention

\[
p_{Q,a_i}(z)=Z_Q(a_i)^{-1}
 \exp\!\left[-\frac12(z-a_i)^{\mathsf T}Q(z-a_i)\right].
\]

Write \(S=\sum_i a_i\), \(d_i=a_i-S/n\), so that \(\sum_i d_i=0\), and define

\[
\Phi(k)=
 \sum_{\substack{z_1,\ldots,z_n\in\mathbb Z^d\\
                         z_1+\cdots+z_n=k}}
 \exp\!\left[-\frac12\sum_{i=1}^n
       \left\lVert z_i-\frac{k}{n}-d_i\right\rVert_Q^2\right].
\tag{4.1}
\]

Then \(\Phi\) is finite, strictly positive, and periodic modulo \(n\mathbb Z^d\). The convolution \(q=p_{Q,a_1}*\cdots*p_{Q,a_n}\) satisfies

\[
q(k)=\frac{\exp[-\lVert k-S\rVert_Q^2/(2n)]}
                  {\prod_{i=1}^n Z_Q(a_i)}\,\Phi(k),
\qquad
\Phi(k+nu)=\Phi(k)\quad(u\in\mathbb Z^d).
\tag{4.2}
\]

Consequently, up to an affine function and an additive constant, \(-\log q\) is

\[
\frac12 k^{\mathsf T}Ak+h_{[k]},
\qquad
A=\frac Qn,\qquad
h_r=-\log\Phi(r),\qquad
[k]\in\mathbb Z^d/n\mathbb Z^d.
\tag{4.3}
\]

For general \(n\), these are residue phases modulo \(n\), with parity as the special case \(n=2\).

*Proof.* For a tuple with sum \(k\),

\[
z_i-a_i=\frac{k-S}{n}
       +\left(z_i-\frac{k}{n}-d_i\right).
\]

The second terms sum to zero. Expanding their quadratic norms therefore gives the exact identity

\[
\sum_{i=1}^n\lVert z_i-a_i\rVert_Q^2
 =\frac1n\lVert k-S\rVert_Q^2
  +\sum_{i=1}^n\left\lVert z_i-\frac{k}{n}-d_i\right\rVert_Q^2.
\]

Exponentiation and summation yield the first identity in (4.2). Gaussian summability, or comparison of the constrained sum with the product of the \(n\) unconstrained Gaussian sums, proves finiteness. A tuple of integers with sum \(k\) always exists, so \(\Phi(k)>0\).

The map \(z_i\mapsto z_i+u\) is a bijection between the tuples with sums \(k\) and \(k+nu\). It preserves every residual in (4.1). This proves periodicity. Expansion of the first quadratic in (4.2) gives (4.3); the omitted affine term is \(-S^{\mathsf T}Qk/n\), and the omitted constant is
\(\sum_i\log Z_Q(a_i)+S^{\mathsf T}QS/(2n)\). \(\square\)

The phase sum also has a useful lattice description. Let

\[
\mathcal H_n=\{(x_1,\ldots,x_n)\in(\mathbb R^d)^n:
                                      \textstyle\sum_i x_i=0\},
\quad
\mathcal L_n=\mathcal H_n\cap(\mathbb Z^d)^n,
\quad
\mathcal Q[x]=\sum_i x_i^{\mathsf T}Qx_i.
\]

The lattice \(\mathcal L_n\) has full rank \((n-1)d\) in \(\mathcal H_n\), and \(\mathcal Q\) is positive definite on that space. For a representative \(r\), choose an integer tuple \(t_r\) with sum \(r\), and put
\(u_r=t_r-(r/n,\ldots,r/n)-(d_1,\ldots,d_n)\). Then

\[
\Phi(r)=\sum_{\ell\in\mathcal L_n}
                   e^{-\mathcal Q[\ell+u_r]/2}.
\tag{4.4}
\]

Indeed, all integer tuples with sum \(r\) are exactly \(t_r+\mathcal L_n\). Changing the choice of \(t_r\) translates \(u_r\) by a vector in \(\mathcal L_n\) and leaves the sum unchanged.

If all centres are translated by the same \(b\), their differences \(d_i\) are unchanged. Equivalently, the exponential-tilt identity gives

\[
p_{Q,a_i+b}(k)=
 \frac{e^{(Qb)^{\mathsf T}k}}{M_i(Qb)}p_{Q,a_i}(k),
\qquad
(p_{Q,a_1+b}*\cdots*p_{Q,a_n+b})(k)
 =\frac{e^{(Qb)^{\mathsf T}k}}{\prod_iM_i(Qb)}q(k),
\tag{4.5}
\]

where \(M_i(\ell)=\sum_k e^{\ell^{\mathsf T}k}p_{Q,a_i}(k)<\infty\).
Thus extension properties are invariant under a common translation of all centres. In the identically distributed case, every \(d_i=0\), so the extension question is independent of the single centre. Independent changes of the different centres can change the phases; no invariance under those changes is asserted.

#### 4.2. A finite system of supporting-plane inequalities

Let \(m\geq1\) be an integer, let
\(\mathcal R_m=\{0,\ldots,m-1\}^d\), and write \([k]\) for the representative of \(k\bmod m\mathbb Z^d\). Fix a real symmetric positive-definite matrix \(A\) and real numbers \(h_r\), \(r\in\mathcal R_m\). Consider

\[
F(k)=\frac12 k^{\mathsf T}Ak+h_{[k]},
\qquad k\in\mathbb Z^d.
\tag{4.6}
\]

Put

\[
\begin{split}
\lambda&=\lambda_{\min}(A)>0,\qquad
B=\frac m2\left(\sum_{i=1}^d A_{ii}^2\right)^{1/2},\\
H&=\max_rh_r-\min_rh_r,\qquad
R=\frac2\lambda\left(B+\sqrt{B^2+\lambda H}\right),\\
\mathcal V_R&=\{v\in\mathbb Z^d:0<\lVert v\rVert_2\leq R\}.
\end{split}
\tag{4.7}
\]

Any known upper bound for \(H\) may be used in this formula. In particular, the displacement set is specified by finite input data and a displayed radius.

**Theorem 4.2 (finite supporting-plane criterion).** The following are equivalent:

1. \(F\) has a finite convex extension to \(\mathbb R^d\).
2. There are vectors \(p_r\in\mathbb R^d\), one for each \(r\in\mathcal R_m\), satisfying the finite linear feasibility problem
   \[
   p_r^{\mathsf T}v
   \leq b_{r,v}:=\frac12v^{\mathsf T}Av+h_{[r+v]}-h_r
   \quad(r\in\mathcal R_m,\ v\in\mathcal V_R).
   \tag{4.8}
   \]
3. There are such vectors for which \(g_k=Ak+p_{[k]}\) is a global supporting slope at every lattice point:
   \[
   F(k+v)\geq F(k)+g_k^{\mathsf T}v
   \quad(k,v\in\mathbb Z^d).
   \]

Every feasible family in (4.8) supplies an integrable log-concave extension of \(e^{-F}\). It supplies a convex extension whose correction to \(x^{\mathsf T}Ax/2\) is \(m\mathbb Z^d\)-periodic. The linear program has \(dm^d\) variables and at most
\(m^d((2\lfloor R\rfloor+1)^d-1)\) inequalities.

*Proof.* A finite convex function on \(\mathbb R^d\) has a subgradient at every point. This follows from the supporting-hyperplane theorem for its epigraph: continuity and the full domain exclude a vertical supporting hyperplane. If \(G\) is a convex extension of \(F\), choose \(g_r\in\partial G(r)\) at every representative \(r\), and set \(p_r=g_r-Ar\). Evaluating the supporting inequality at \(r+v\) gives (4.8), in fact for every integer \(v\). Thus 1 implies 2.

We prove the substantive finite-to-infinite implication. Since \(A_{ii}\geq\lambda\),

\[
B\geq \frac{m\lambda\sqrt d}{2},
\qquad
R\geq\frac{4B}{\lambda}\geq2m\sqrt d.
\]

Consequently \(\pm me_i\in\mathcal V_R\). Their phases do not change \(r\), so their two inequalities in (4.8) imply

\[
|p_{r,i}|\leq\frac m2 A_{ii},
\qquad
\lVert p_r\rVert_2\leq B.
\tag{4.9}
\]

For arbitrary integer \(k,v\), with \(r=[k]\), the supporting-plane difference is exactly

\[
D_r(v)
 :=F(k+v)-F(k)-(Ak+p_r)^{\mathsf T}v
 =\frac12v^{\mathsf T}Av+h_{[r+v]}-h_r-p_r^{\mathsf T}v.
\tag{4.10}
\]

Writing \(t=\lVert v\rVert_2\), (4.9) gives
\(D_r(v)\geq\lambda t^2/2-Bt-H\). The radius in (4.7) is the nonnegative root of
\(\lambda t^2/4-Bt-H=0\). Therefore

\[
D_r(v)\geq\frac{\lambda}{4}\lVert v\rVert_2^2
\quad\text{whenever }\lVert v\rVert_2\geq R.
\tag{4.11}
\]

The finite constraints handle all remaining nonzero \(v\), and \(D_r(0)=0\). This proves 3. Notice that (4.11) gives a uniform quadratic tail margin, rather than merely an assertion that sufficiently distant constraints are harmless.

Define

\[
G_0(x)=\sup_{k\in\mathbb Z^d}
  \{F(k)+(Ak+p_{[k]})^{\mathsf T}(x-k)\}.
\tag{4.12}
\]

For \(r=[k]\) and \(y=x-k\), the expression in braces is

\[
\frac12x^{\mathsf T}Ax+h_r+p_r^{\mathsf T}y
                                    -\frac12y^{\mathsf T}Ay.
\tag{4.13}
\]

Completing the square gives the finite upper bound

\[
G_0(x)\leq\frac12x^{\mathsf T}Ax+
             \max_r\left(h_r+\frac12p_r^{\mathsf T}A^{-1}p_r\right).
\]

Choosing a coordinatewise nearest integer point \(k\), so that
\(\lVert x-k\rVert_2\leq\sqrt d/2\), gives the lower bound

\[
G_0(x)\geq\frac12x^{\mathsf T}Ax+\min_r h_r
                       -\frac{B\sqrt d}{2}
                       -\frac{d\lVert A\rVert_{\mathrm{op}}}{8}.
\]

Thus \(G_0\) is finite and convex, and \(e^{-G_0}\) is integrable. At a lattice point \(j\), statement 3 bounds every term in (4.12) by \(F(j)\), and the term \(k=j\) attains equality. Hence \(G_0(j)=F(j)\), proving 1.

Finally, for \(u\in m\mathbb Z^d\), reindexing \(k\mapsto k+u\) in (4.12) gives

\[
G_0(x+u)=G_0(x)+u^{\mathsf T}Ax+\frac12u^{\mathsf T}Au.
\tag{4.14}
\]

This is exactly periodicity of \(G_0(x)-x^{\mathsf T}Ax/2\). The finite counts follow by placing \(\mathcal V_R\) in its bounding coordinate cube. \(\square\)

There is also a nearest-lattice-point form of the same criterion. For a positive-definite \(A\), write
\(\operatorname{dist}_A(y,L)^2=\min_{v\in L}(v-y)^{\mathsf T}A(v-y)\).
Grouping (4.10) by the terminal phase \(s\) and completing the square shows that the global constraints are equivalent to the \(m^{2d}\) conditions

\[
\operatorname{dist}_A(A^{-1}p_r,\ s-r+m\mathbb Z^d)^2
 \geq p_r^{\mathsf T}A^{-1}p_r+2(h_r-h_s)
\quad(r,s\in\mathcal R_m).
\tag{4.15}
\]

These can be viewed as empty-ellipsoid inequalities, with centres \(A^{-1}p_r\). The finite linear program (4.8) already avoids an infinite search. Even the nearest-point values in (4.15) have a uniform finite enumeration bound when (4.9) holds. To see this, put
\(L=m\sqrt d/2\), \(M=\lVert A\rVert_{\mathrm{op}}\), and
\(C=ML^2/2+BL\). Every coset has a representative \(a\) with \(\lVert a\rVert_2\leq L\). A minimizer of
\(v^{\mathsf T}Av/2-p_r^{\mathsf T}v\) in that coset therefore has value at most \(C\), and consequently norm at most

\[
R_{\mathrm{cvp}}=
       \frac{B+\sqrt{B^2+2\lambda C}}{\lambda}.
\tag{4.16}
\]

This proves a finite bound for the nearest-point formulation as well.

The word “finite” is not a polynomial-time claim. Both the number of phases and the displacement radius can be large. For rational \(A,h\), the finite feasibility problem is an exact rational linear program once an integer radius above (4.7) is certified. One may replace \(\lambda\) by any certified positive lower bound and \(B,H\) by upper bounds in the tail argument. For arbitrary real input data, the theorem is an exact finite-dimensional characterization, not an assumption that equality comparisons of arbitrary computable real numbers are decidable.

#### 4.3. Complete finite Jensen certificates

Fix the displacement set \(\mathcal V_R\) of Theorem 4.2. Define the finite-dimensional polytope

\[
\mathcal K_R=
 \left\{\alpha\in\mathbb R^{\mathcal V_R}:
  \alpha_v\geq0,\quad
  \sum_v\alpha_v=1,\quad
  \sum_v\alpha_vv=0\right\},
\qquad
\mathcal C_R=\operatorname{vert}(\mathcal K_R).
\tag{4.17}
\]

It is nonempty because \(\mathcal V_R\) contains opposite vectors. Each vertex has rational coordinates and at most \(d+1\) nonzero coordinates. For \(r\in\mathcal R_m\) and \(\alpha\in\mathcal C_R\), put

\[
J_{r,\alpha}
 :=\sum_v\alpha_v b_{r,v}
 =\frac12\sum_v\alpha_vv^{\mathsf T}Av
                  +\sum_v\alpha_vh_{[r+v]}-h_r.
\tag{4.18}
\]

We call these the finite Jensen certificates. The word “circuit” below refers precisely to the vertices in (4.17), with their nonzero supports, rather than to an additional infinitary object.

**Proposition 4.3 (finite Jensen characterization).** The function \(F\) has a finite convex extension if and only if

\[
J_{r,\alpha}\geq0
\quad\text{for all }r\in\mathcal R_m,\ \alpha\in\mathcal C_R.
\tag{4.19}
\]

Failure therefore has a certificate consisting of one phase, at most \(d+1\) endpoints within radius \(R\), and rational positive barycentric weights. Every such certificate is a genuine lattice Jensen inequality, since
\(r=\sum_v\alpha_v(r+v)\) and
\(J_{r,\alpha}=\sum_v\alpha_vF(r+v)-F(r)\).

*Proof.* We give the finite alternative explicitly. For arbitrary real numbers \(b_v\) on \(\mathcal V_R\), set

\[
L(p)=\max_{v\in\mathcal V_R}(p^{\mathsf T}v-b_v).
\]

The presence of \(\pm me_i\) makes \(L\) coercive: it is at least
\(m\lVert p\rVert_\infty-\max_v|b_v|\). Thus it has a minimizer \(p_*\). Let \(I\) be its active set at \(p_*\). We claim \(0\in\operatorname{conv}I\). Otherwise strict separation supplies a vector \(u\) with \(u^{\mathsf T}v>0\) for every \(v\in I\). For sufficiently small positive \(\varepsilon\), replacing \(p_*\) by \(p_*-\varepsilon u\) decreases every active value, while the finitely many inactive values remain below the old maximum. This contradicts minimality.

Choose weights \(\alpha\) supported on \(I\) with total one and zero weighted displacement. Then
\(L(p_*)=-\sum_v\alpha_vb_v\). Conversely, for every \(p\) and every \(\alpha\in\mathcal K_R\),

\[
L(p)\geq\sum_v\alpha_v(p^{\mathsf T}v-b_v)
       =-\sum_v\alpha_vb_v.
\]

It follows that

\[
\min_p L(p)
 =-\min_{\alpha\in\mathcal K_R}\sum_v\alpha_vb_v
 =-\min_{\alpha\in\mathcal C_R}\sum_v\alpha_vb_v.
\tag{4.20}
\]

The finite inequalities \(p^{\mathsf T}v\leq b_v\) are feasible exactly when the last minimum on the right is nonnegative. Apply this statement separately to every phase \(r\), and then use Theorem 4.2.

For completeness, if a vertex of \(\mathcal K_R\) had more than \(d+1\) positive coordinates, the corresponding vectors \((1,v)\in\mathbb R^{d+1}\) would be linearly dependent. A sufficiently small positive and negative perturbation along this dependence would preserve all constraints, contradicting extremality. The same argument shows that the columns in a vertex support are linearly independent. Its positive coordinates solve a full-rank linear system with integer coefficients, so they are rational. \(\square\)

#### 4.4. Strict certificates characterize strong extension

**Theorem 4.4 (strictness is necessary and sufficient).** For \(F\) in (4.6), the following are equivalent:

1. \(F\) has a finite \(\gamma\)-strongly convex extension for some \(\gamma>0\).
2. All the finitely many numbers \(J_{r,\alpha}\) in (4.18) are strictly positive.
3. At every phase there is a vector \(p_r\) for which every inequality in (4.8) is strict.

When these conditions hold, a positive strong-convexity modulus and an integrable extension can be constructed from the same finite data.

*Proof.* If \(G\) is a \(\gamma\)-strongly convex extension, its Jensen inequality at
\(r=\sum_v\alpha_v(r+v)\) gives

\[
J_{r,\alpha}\geq
       \frac{\gamma}{2}\sum_v\alpha_v\lVert v\rVert_2^2>0.
\]

Every displacement is nonzero, so the last factor is positive. This proves 1 implies 2. Identity (4.20) shows that all inequalities at a phase can hold strictly exactly when every certificate at that phase is strictly positive. Thus 2 and 3 are equivalent.

Assume 2. Define

\[
\kappa=
 \min_{\substack{r\in\mathcal R_m\\\alpha\in\mathcal C_R}}
 \frac{J_{r,\alpha}}
      {\sum_v\alpha_v\lVert v\rVert_2^2}>0,
\qquad
\eta=\min\{\lambda/4,\kappa/2\}>0.
\tag{4.21}
\]

Apply the finite alternative (4.20) to the modified right sides
\(b_{r,v}-\eta\lVert v\rVert_2^2\). Their certificates are strictly positive because \(\eta\leq\kappa/2\). We obtain vectors \(p_r\) satisfying

\[
D_r(v)\geq\eta\lVert v\rVert_2^2
\quad(v\in\mathcal V_R).
\]

These inequalities imply the original ones, hence the box bound (4.9). The tail estimate (4.11) and \(\eta\leq\lambda/4\) then prove the global margin

\[
D_{[k]}(v)\geq\eta\lVert v\rVert_2^2
\quad(k,v\in\mathbb Z^d).
\tag{4.22}
\]

Set

\[
G_\eta(x)=\sup_{k\in\mathbb Z^d}
 \left\{F(k)+(Ak+p_{[k]})^{\mathsf T}(x-k)
                         +\eta\lVert x-k\rVert_2^2\right\}.
\tag{4.23}
\]

At a lattice point \(j\), (4.22) bounds every term by \(F(j)\), with equality for \(k=j\). Each term becomes affine after subtracting
\(\eta\lVert x\rVert_2^2\). To prove finiteness, write \(y=x-k\) and \(r=[k]\). The expression inside the supremum is

\[
\frac12x^{\mathsf T}Ax+h_r+p_r^{\mathsf T}y
                   -y^{\mathsf T}(A/2-\eta I)y.
\tag{4.24}
\]

The matrix \(M_\eta=A/2-\eta I\) is positive definite, since
\(\eta\leq\lambda/4\). Completing the square gives

\[
G_\eta(x)\leq\frac12x^{\mathsf T}Ax+
           \max_r\left(h_r+\frac14p_r^{\mathsf T}M_\eta^{-1}p_r\right).
\]

A coordinatewise nearest lattice point gives

\[
G_\eta(x)\geq\frac12x^{\mathsf T}Ax+\min_rh_r
               -\frac{B\sqrt d}{2}
               -\frac d4\lVert M_\eta\rVert_{\mathrm{op}}.
\]

Hence \(G_\eta\) is finite and \(2\eta\)-strongly convex, and \(e^{-G_\eta}\) is integrable. Reindexing also proves (4.14) with \(G_\eta\) in place of \(G_0\). This proves 1 and the constructive assertion. \(\square\)

In particular, nonnegative certificates with at least one zero characterize the case in which convex extension is possible but strongly convex extension is not. The displayed modulus is a certified positive modulus, not a claim of an optimal modulus.

#### 4.5. A displacement set valid at every inverse temperature

The next bound is a standard periodic-Gaussian fact; its role here is to make the finite test uniform in temperature. We include an elementary proof and do not claim the bound itself as a new Gaussian inequality.

**Lemma 4.5 (Gaussian mass on a lattice coset).** Let \(L\) be a full-rank lattice in a finite-dimensional Euclidean space \(E\), let \(\mathcal A\) be a positive-definite quadratic form on \(E\), and let \(\beta>0\). Define

\[
\Theta_\beta(a)=\sum_{\ell\in L}e^{-\beta\mathcal A[\ell+a]},
\qquad
\delta(a)=\min_{\ell\in L}\mathcal A[\ell+a].
\]

Then

\[
e^{-\beta\delta(a)}\Theta_\beta(0)
 \leq\Theta_\beta(a)\leq\Theta_\beta(0).
\tag{4.25}
\]

*Proof.* All the Gaussian sums converge uniformly on compact sets of shifts, by a summable Gaussian bound. In particular their periodizations are continuous and square-integrable on a fundamental domain \(P_L\). Put
\(\Psi(x)=\sum_{\ell\in L}e^{-2\beta\mathcal A[x+\ell]}\).
By unfolding the nonnegative sums and completing a square,

\[
\begin{split}
\int_{P_L}\Psi(x)\Psi(x+a)\,dx
 &=\sum_{\ell\in L}\int_E
       e^{-2\beta\mathcal A[y]}
       e^{-2\beta\mathcal A[y+a+\ell]}\,dy\\
 &=c_\beta\Theta_\beta(a),\qquad
 c_\beta=\int_Ee^{-4\beta\mathcal A[y]}\,dy>0.
\end{split}
\]

Translation preserves the integral of an \(L\)-periodic function over a fundamental domain. Cauchy--Schwarz therefore bounds the left side by
\(\int_{P_L}\Psi(x)^2\,dx=c_\beta\Theta_\beta(0)\), proving the upper bound.

Positive definiteness ensures that the minimum defining \(\delta(a)\) is attained. Translate \(a\) by a lattice vector to a minimizer \(a_*\), without changing \(\Theta_\beta(a)\). Pairing \(\ell\) with \(-\ell\) gives

\[
\begin{split}
\Theta_\beta(a)
 &=e^{-\beta\mathcal A[a_*]}
   \sum_{\ell\in L}e^{-\beta\mathcal A[\ell]}
        \cosh(2\beta\,\ell^{\mathsf T}\mathcal A a_*)\\
 &\geq e^{-\beta\delta(a)}\Theta_\beta(0).
\end{split}
\]

Here the bilinear expression denotes the symmetric bilinear form associated with \(\mathcal A\), in any orthonormal coordinates on \(E\). This proves the lower bound. \(\square\)

We now use the inverse-temperature convention of Section 3:

\[
p_{\beta,b}(x)=
 \frac{e^{-\beta Q[x-b]}}
      {\sum_{z\in\mathbb Z^d}e^{-\beta Q[z-b]}}
 =p_{2\beta Q,b}(x).
\]

The matrix \(Q\) in this display is fixed while \(\beta\) varies. Let \(n\geq2\) be fixed. For \(r\in\mathcal R_n\), define the residual theta sum and its minimum by

\[
\begin{split}
\Theta_{\beta,r}
 &=\sum_{\substack{z_1,\ldots,z_n\in\mathbb Z^d\\
                            \sum_i z_i=r}}
       \exp\!\left[-\beta\sum_{i=1}^n Q[z_i-r/n]\right],\\
\delta_r
 &=\min_{\substack{z_1,\ldots,z_n\in\mathbb Z^d\\
                            \sum_i z_i=r}}
                   \sum_{i=1}^n Q[z_i-r/n],\qquad
h_{\beta,r}=\log\frac{\Theta_{\beta,0}}{\Theta_{\beta,r}}.
\end{split}
\tag{4.26}
\]

The zero residue represents the unshifted residual lattice. Applying Lemma 4.5 in \(\mathcal H_n\) gives
\(0\leq h_{\beta,r}\leq\beta\delta_r\), and \(h_{\beta,0}=0\).

The residual minima have an explicit upper bound requiring no nearest-point oracle:

\[
\delta_r\leq
       \sum_{j=1}^d Q_{jj}\frac{r_j(n-r_j)}n,
\qquad
\delta_{\max}:=\max_r\delta_r
 \leq \overline\delta:=
            \frac{\lfloor n^2/4\rfloor}{n}\operatorname{tr}Q.
\tag{4.27}
\]

To prove it, for each coordinate \(j\), independently choose a uniform subset of \(r_j\) of the \(n\) tuple positions. Set the \(j\)th coordinate of \(z_i\) equal to one on that subset and zero elsewhere. The sum of the resulting integer tuple is \(r\). Each centred coordinate \(z_{i,j}-r_j/n\) has mean zero; independence between different coordinates makes all expected off-diagonal quadratic terms vanish. The expected total residual energy is exactly the right side of the first inequality in (4.27). At least one tuple has energy no greater than this average. Finally \(r_j(n-r_j)\leq\lfloor n^2/4\rfloor\), proving the second inequality.

**Corollary 4.6 (a temperature-independent finite Gaussian criterion).** Fix \(Q\), \(n\geq2\), and \(d\geq1\). Put

\[
\lambda_Q=\lambda_{\min}(Q),\qquad
B_Q=\left(\sum_{j=1}^dQ_{jj}^2\right)^{1/2},\qquad
R_*=\frac n{\lambda_Q}
       \left(B_Q+
        \sqrt{B_Q^2+\frac{2\lambda_Q\overline\delta}{n}}\right).
\tag{4.28}
\]

Let \(\mathcal V_*=\{v\in\mathbb Z^d:0<\lVert v\rVert_2\leq R_*\}\), and let \(\mathcal C_*\) be the vertex set of the polytope (4.17) built from \(\mathcal V_*\). These two finite sets depend on \(Q,n,d\), but not on \(\beta>0\) or the centre \(b\).

For every \(\beta>0\) and every \(b\in\mathbb R^d\), the convolution \(p_{\beta,b}^{*n}\) has a log-concave extension if and only if, for every \(r\in\mathcal R_n\) and \(\alpha\in\mathcal C_*\),

\[
\begin{split}
S_{r,\alpha}(\beta)
 &:=\frac{\beta}{n}\sum_v\alpha_vQ[v]
       +\sum_v\alpha_vh_{\beta,[r+v]}-h_{\beta,r}\\
 &=\frac{\beta}{n}\sum_v\alpha_vQ[v]
       +\log\Theta_{\beta,r}
       -\sum_v\alpha_v\log\Theta_{\beta,[r+v]}
 \geq0.
\end{split}
\tag{4.29}
\]

It has an integrable strongly log-concave extension if and only if all these finitely many inequalities are strict. Each endpoint configuration has at most \(d+1\) endpoints and rational weights.

*Proof.* Proposition 4.1, with precision \(2\beta Q\) and identical centres, gives
\(p_{\beta,b}^{*n}(k)\) as a Gaussian quadratic factor times
\(\Theta_{\beta,[k]}\). Expanding its negative logarithm yields

\[
-\log p_{\beta,b}^{*n}(k)
 =\frac{\beta}{n}Q[k]+h_{\beta,[k]}
      -2\beta b^{\mathsf T}Qk+C_{\beta,b},
\tag{4.30}
\]

where
\(C_{\beta,b}=n\log Z_\beta(b)+\beta nQ[b]-\log\Theta_{\beta,0}\)
and \(Z_\beta(b)=\sum_z e^{-\beta Q[z-b]}\).
Discard the affine term and divide by \(\beta>0\). The remaining lattice function has the form (4.6) with

\[
A=\frac{2Q}{n},\qquad m=n,\qquad
h_r=\frac{h_{\beta,r}}{\beta}.
\]

By (4.25)--(4.27), its phase oscillation is at most \(\overline\delta\), for every positive \(\beta\). The parameters in (4.7) are consequently
\(\lambda=2\lambda_Q/n\), \(B=B_Q\), and the permitted upper bound
\(H=\overline\delta\). Substitution gives precisely (4.28). In particular, the tail bound in (4.11) is valid uniformly after this division by \(\beta\); no limit in \(\beta\) was used.

Apply Proposition 4.3 and Theorem 4.4 with this fixed displacement set, then multiply their certificate values by \(\beta\). This gives (4.29), including its strict version. Adding back the affine term and multiplying by \(\beta\) preserves the existence of a positive strong-convexity modulus. Integrability can either be read from the quadratic lower bound on the constructed extension or from completing a square after adding the affine term. The independence of the centre also follows directly from (4.30). \(\square\)

The radius may be decreased by replacing \(\overline\delta\) with the exact \(\delta_{\max}\), if that finite collection of nearest-point minima has been certified. The explicit bound (4.27) avoids needing that additional computation. One may also replace \(R_*\) by any larger integer radius without changing the criterion.

For fixed, possibly different centres \(a_1,\ldots,a_n\), the same method provides a temperature-independent finite set. Put
\(d_i=a_i-\sum_j a_j/n\) and \(D=\sum_iQ[d_i]\). In the residual space, the square root of the distance to a shifted lattice obeys the triangle inequality. Starting with the identically distributed residual cosets, (4.27) therefore bounds all the new squared distances by

\[
\overline\delta_{\mathrm{rel}}
       =(\sqrt{\overline\delta}+\sqrt D)^2.
\tag{4.31}
\]

More explicitly, take an identically distributed residual minimizer with norm at most \(\sqrt{\overline\delta}\) and subtract the residual centre tuple, whose norm is \(\sqrt D\). This produces a point in the required coset and proves the bound. Use the unshifted residual theta sum, rather than necessarily the phase-zero sum, as the common normalizing reference in (4.25). The new phase corrections divided by \(\beta\) lie in
\([0,\overline\delta_{\mathrm{rel}}]\). Substituting that upper bound for \(H\) in the same finite test proves the assertion. Common translation of all centres leaves \(D\) and the phases unchanged.

These results establish a fixed finite family of exact inequalities. They do not, by themselves, furnish a terminating numerical decision procedure for a specified arbitrary real temperature at which an equality may occur. The separate temperature analysis must distinguish strict signs, exact ties, and any additional effective assumptions on \(Q\).

### 5. Temperature phases, the zero-temperature envelope, and an exact eventual decision procedure

This section concerns i.i.d. convolutions. Fix an integer \(d\geq1\), an integer \(n\geq2\), and a real symmetric positive-definite matrix \(Q\). For \(\beta>0\) and \(b\in\mathbb R^d\), let

\[
p_{\beta,b}(x)=\frac{e^{-\beta Q[x-b]}}
{\sum_{z\in\mathbb Z^d}e^{-\beta Q[z-b]}},
\qquad x\in\mathbb Z^d.
\tag{5.1}
\]

All conclusions below hold at every centre \(b\). Indeed, changing \(b\) is an exponential tilt, and its \(n\)-fold convolution acquires only an affine term in the negative logarithm. We therefore prove the results at \(b=0\). Strong log-concavity means the existence of an extension whose negative logarithm remains convex after subtraction of \(\varepsilon\|x\|_2^2\) for some \(\varepsilon>0\).

#### 5.1. Phase energies and finite circuits

Choose representatives \(\mathcal R=\{0,\ldots,n-1\}^d\) for \(\mathbb Z^d/n\mathbb Z^d\). For \(r\in\mathcal R\), define

\[
\Theta_r(\beta)=
\sum_{x_1+\cdots+x_n=r}
\exp\!\left[-\beta\left(\sum_{i=1}^nQ[x_i]-\frac1nQ[r]\right)\right].
\tag{5.2}
\]

The summation is over \(x_i\in\mathbb Z^d\). Completing the square gives

\[
\sum_iQ[x_i]-\frac1nQ[r]
=\sum_iQ[x_i-r/n]\geq0.
\tag{5.3}
\]

For \(k=nz+r\), translation of every summand by \(z\) shows that

\[
p_{\beta,0}^{*n}(k)
=Z_{\beta,0}^{-n}e^{-\beta Q[k]/n}\Theta_r(\beta),
\qquad Z_{\beta,0}=\sum_xe^{-\beta Q[x]}.
\tag{5.4}
\]

Consequently, after removing an additive constant from its negative logarithm, the convolution is represented by

\[
F_\beta(k)=\frac\beta nQ[k]+h_{\beta,[k]},
\qquad h_{\beta,r}=\log\frac{\Theta_0(\beta)}{\Theta_r(\beta)}.
\tag{5.5}
\]

The phase minimum, its multiplicity, and the first excitation gap are

\[
\begin{aligned}
\delta_r&=\min_{\sum_i x_i=r}
\left(\sum_iQ[x_i]-\frac1nQ[r]\right),\\
m_r&=\#\left\{(x_1,\ldots,x_n):
\sum_i x_i=r,\ \sum_iQ[x_i]-Q[r]/n=\delta_r\right\},\\
\gamma_r&=\min\left\{
\sum_iQ[x_i]-Q[r]/n-\delta_r:
\sum_i x_i=r,\ \sum_iQ[x_i]-Q[r]/n>\delta_r
\right\}.
\end{aligned}
\tag{5.6}
\]

All minima are attained, \(m_r\) is finite and positive, and \(\gamma_r>0\). To see this, the left side of (5.3) is a positive-definite quadratic norm on a coset of a rank-\(d(n-1)\) lattice. Every bounded sublevel set is finite. In particular, \(\delta_0=0\) and \(m_0=1\).

Put

\[
T_r(\beta)=e^{\beta\delta_r}\Theta_r(\beta).
\]

For \(\beta\geq1\), absolute convergence gives the useful bound

\[
0\leq T_r(\beta)-m_r
\leq\bigl(T_r(1)-m_r\bigr)e^{-(\beta-1)\gamma_r}.
\tag{5.7}
\]

Thus the energy and multiplicity expansion is

\[
h_{\beta,r}=\beta\delta_r-\log m_r
+O_{Q,n}(e^{-\beta\gamma}),
\qquad \gamma=\min_{r\in\mathcal R}\gamma_r>0.
\tag{5.8}
\]

We now fix one finite circuit family, valid at every positive temperature. Corollary 4.6 supplies such a family. For clarity, one admissible completely explicit choice uses

\[
\lambda=\lambda_{\min}(Q),\quad
B=\|\operatorname{diag}Q\|_2,\quad
\overline\delta=\frac{\lfloor n^2/4\rfloor}{n}\operatorname{tr}Q,
\quad
R=\frac n\lambda
\left(B+\sqrt{B^2+\frac{2\lambda\overline\delta}{n}}\right),
\tag{5.9}
\]

and the finite displacement set

\[
\mathcal V=\{v\in\mathbb Z^d:0<\|v\|_2\leq R\}.
\]

Let \(\mathcal K\) be the rational polytope

\[
\mathcal K=
\left\{(\alpha_v)_{v\in\mathcal V}:
\alpha_v\geq0,\ \sum_v\alpha_v=1,\
\sum_v\alpha_vv=0\right\}.
\tag{5.10}
\]

For each vertex of \(\mathcal K\), clear denominators to obtain nonnegative integer coefficients \(a_v\), not all zero, with \(\sum_va_vv=0\). Write \(A=\sum_va_v\). Each such coefficient vector, together with a base phase \(r\in\mathcal R\), is a circuit \(C=(r,a)\). The resulting set \(\mathcal C\) is finite. Its coefficients depend on \(Q,n\) through the finite displacement set, and thereafter remain fixed as \(\beta\) varies.

For \(s_v=[r+v]\), define

\[
\begin{aligned}
\mathfrak a_C&=\frac1n\sum_va_vQ[v]>0,\\
S_C(\beta)&=\beta\mathfrak a_C
+A\log\Theta_r(\beta)-\sum_va_v\log\Theta_{s_v}(\beta),\\
D_C&=\mathfrak a_C-A\delta_r+\sum_va_v\delta_{s_v},\\
L_C&=A\log m_r-\sum_va_v\log m_{s_v}.
\end{aligned}
\tag{5.11}
\]

The finite-circuit results 4.3–4.4 state exactly that

\[
\begin{array}{ll}
p_{\beta,b}^{*n}\text{ is log-concave extensible}
&\Longleftrightarrow S_C(\beta)\geq0\text{ for every }C\in\mathcal C,\\
p_{\beta,b}^{*n}\text{ has a strongly log-concave extension}
&\Longleftrightarrow S_C(\beta)>0\text{ for every }C\in\mathcal C.
\end{array}
\tag{5.12}
\]

The signs are precisely Jensen signs; multiplying a circuit by a positive integer does not change them. Equation (5.8) yields

\[
S_C(\beta)=\beta D_C+L_C
+O_{Q,n,C}(e^{-\beta\gamma}).
\tag{5.13}
\]

The important issue is what happens when both displayed leading terms vanish. We resolve that case below rather than omitting it from the classification.

#### 5.2. Strict high-temperature log-concavity

**Lemma 5.1 (the common high-temperature expansion).** There exist positive constants \(c_Q\) and \(\kappa\), depending on \(Q,n\), such that, uniformly over the finite set of phases,

\[
\Theta_r(\beta)=c_Q\beta^{-d(n-1)/2}
\left(1+O_{Q,n}(e^{-\kappa/\beta})\right)
\qquad(\beta\downarrow0).
\tag{5.14}
\]

In particular,

\[
S_C(\beta)=\beta\mathfrak a_C
+O_{Q,n,C}(e^{-\kappa/\beta})>0
\tag{5.15}
\]

for all sufficiently small positive \(\beta\), for every circuit \(C\).

*Proof.* Work in the real subspace

\[
\mathcal H=\{(y_1,\ldots,y_n)\in(\mathbb R^d)^n:
\sum_iy_i=0\}
\]

with squared norm \(\sum_iQ[y_i]\). After an isometry to Euclidean space, the subgroup with integer coordinates is a full lattice \(\Lambda\) of rank \(M=d(n-1)\). The summation set in (5.3) becomes a coset \(\Lambda+t_r\). Poisson summation gives

\[
\Theta_r(\beta)=
\frac{(\pi/\beta)^{M/2}}{\operatorname{covol}\Lambda}
\sum_{\xi\in\Lambda^*}
e^{-\pi^2\|\xi\|_2^2/\beta}
e^{2\pi i\langle\xi,t_r\rangle}.
\tag{5.16}
\]

The zero dual vector supplies the common leading term. The dual lattice has a positive shortest squared length \(\rho>0\). For \(0<\beta\leq1\), its remaining terms have absolute sum at most

\[
e^{-\pi^2\rho(1/\beta-1)}
\sum_{\xi\ne0}e^{-\pi^2\|\xi\|_2^2}.
\]

This proves (5.14) with \(\kappa=\pi^2\rho\). In the circuit, the common logarithmic term cancels because \(A=\sum_va_v\). Since \(\mathfrak a_C>0\), the linear term dominates the exponentially small remainder and proves (5.15). \(\square\)

**Theorem 5.2 (high-temperature interval).** For every fixed \(Q\) and \(n\), there exists \(\beta_{\mathrm{hot}}>0\) such that \(p_{\beta,b}^{*n}\) has a strongly log-concave extension for every \(0<\beta\leq\beta_{\mathrm{hot}}\) and every centre \(b\).

*Proof.* There are finitely many circuits, so Lemma 5.1 and (5.12) already prove the assertion. One can also see strong convexity directly. Let

\[
\mu_Q=\min_{v\in\mathbb Z^d\setminus\{0\}}Q[v]>0.
\]

Equation (5.14) gives

\[
\max_{r,s}|h_{\beta,r}-h_{\beta,s}|
=O_{Q,n}(e^{-\kappa/\beta})
\leq\frac\beta{2n}\mu_Q
\]

at sufficiently small \(\beta\). For every lattice point \(k\) and every nonzero integer displacement \(v\),

\[
F_\beta(k+v)-F_\beta(k)
-\left\langle\frac{2\beta}{n}Qk,v\right\rangle
\geq\frac\beta{2n}Q[v].
\]

Thus \(F_\beta(k)-\beta Q[k]/(2n)\) has a supporting affine function at every lattice point, with bounded periodic residual slopes, and admits a finite convex extension. Adding \(\beta Q[x]/(2n)\) yields a strongly convex extension of \(F_\beta\). The affine tilt for \(b\ne0\) preserves this conclusion. \(\square\)

#### 5.3. The complete zero-temperature energy layer

Define the discrete minimum energy

\[
E_n(k)=\min_{x_1+\cdots+x_n=k}\sum_{i=1}^nQ[x_i]
=\frac1nQ[k]+\delta_{[k]}.
\tag{5.17}
\]

Every minimum is attained by coercivity. We next identify its entire convex envelope, including contact and attainment, so that the zero-temperature obstruction has an exact geometric meaning.

Let \(g_Q\) be the greatest convex function on \(\mathbb R^d\) that is at most \(Q[v]\) at every \(v\in\mathbb Z^d\). For \(a\in\mathbb R^d\), put

\[
m(a)=\min_{v\in\mathbb Z^d}\{Q[v]-\langle a,v\rangle\},
\qquad
V(a)=\operatorname*{argmin}_{v\in\mathbb Z^d}
\{Q[v]-\langle a,v\rangle\}.
\tag{5.18}
\]

The finite sets \(V(a)\) are precisely nearest-point sets of empty \(Q\)-ellipsoids: their centres are \(Q^{-1}a/2\). We call \(P(a)=\operatorname{conv}V(a)\) a Delaunay contact cell. This definition includes lower-dimensional contact cells.

**Lemma 5.3 (attained lattice convex envelope).** The function \(g_Q\) is finite and has the dual representation

\[
g_Q(z)=\max_{a\in\mathbb R^d}
\{\langle a,z\rangle+m(a)\}.
\tag{5.19}
\]

For every \(z\), a maximizer \(a\) exists, \(z\in P(a)\), and \(g_Q\) agrees on \(P(a)\) with the affine function \(\langle a,z\rangle+m(a)\). In particular, the convex-combination formula for \(g_Q(z)\) attains its minimum on at most \(d+1\) lattice points of one contact set. Moreover, \(P(a)\cap\mathbb Z^d=V(a)\), and there are only finitely many contact cells up to integer translation.

*Proof.* Positive definiteness makes the minimum in (5.18) attained and its active set finite. Uniform coercivity for \(a\) in a compact set implies that \(m\) is locally the minimum of finitely many affine functions, hence continuous.

There is a uniform bound \(C_Q<\infty\) for the squared \(Q\)-distance from a real point to its nearest lattice point: coordinatewise rounding gives, for example, \(C_Q=\frac14\sum_{i,j}|Q_{ij}|\). Completing the square therefore gives

\[
m(a)\leq C_Q-\frac14a^{\mathsf T}Q^{-1}a.
\]

Consequently, \(\langle a,z\rangle+m(a)\) tends to \(-\infty\) as \(\|a\|\to\infty\), and its maximum is attained. If a maximizer \(a\) had \(z\notin\operatorname{conv}V(a)\), strict separation would provide a direction \(u\) with

\[
\langle u,z\rangle>
\max_{v\in V(a)}\langle u,v\rangle.
\]

Local finiteness of the active affine functions shows that the right directional derivative of \(m\) in direction \(u\) is \(-\max_{v\in V(a)}\langle u,v\rangle\). The displayed strict inequality would increase the objective, a contradiction. Hence \(z\in P(a)\).

Choose a convex combination \(z=\sum_j\alpha_jv_j\) of points of \(V(a)\). Their values satisfy \(Q[v_j]=\langle a,v_j\rangle+m(a)\), so

\[
\sum_j\alpha_jQ[v_j]=\langle a,z\rangle+m(a).
\]

Every affine function in (5.19) lies below the lattice data. Conversely, any convex function below those data is at most this convex combination at \(z\). This proves (5.19), its finiteness, and its equality with the greatest convex minorant. Carathéodory's theorem reduces the combination to at most \(d+1\) points.

If a lattice point of \(P(a)\) were not in \(V(a)\), strict convexity of \(Q[x]-\langle a,x\rangle\) would make its value strictly smaller than the common minimum on a nontrivial convex combination of the contact points, a contradiction. Finally, move the ellipsoid centre by an integer translation into \([0,1]^d\). The distance bound \(C_Q\) and the lower eigenvalue bound imply that all its nearest lattice points lie in one fixed bounded region. There are only finitely many possible contact sets in that region. \(\square\)

**Theorem 5.4 (the zero-temperature envelope and integer decomposition).** The greatest convex minorant of \(E_n\) on the lattice is

\[
\operatorname{conv}(E_n)(z)=n\,g_Q(z/n)
\qquad(z\in\mathbb R^d).
\tag{5.20}
\]

The following conditions are equivalent:

1. \(E_n\) is the restriction of a convex function on \(\mathbb R^d\).
2. \(E_n(k)=n g_Q(k/n)\) for every \(k\in\mathbb Z^d\).
3. For every Delaunay contact cell \(P=\operatorname{conv}V\),
   \[
   nP\cap\mathbb Z^d=nV.
   \tag{5.21}
   \]
4. \(D_C\geq0\) for every circuit \(C\in\mathcal C\).

Here \(nV\) denotes sums of exactly \(n\) points of \(V\), with repetitions allowed. Condition (5.21) is the fixed-order integer-decomposition property for these cells.

*Proof.* Convexity and \(g_Q\leq Q\) on the lattice give

\[
n g_Q(k/n)\leq\sum_i g_Q(x_i)\leq\sum_iQ[x_i]
\]

for every admissible tuple, so \(z\mapsto n g_Q(z/n)\) is a convex minorant of \(E_n\). Conversely, use Lemma 5.3 to choose a contact cell and coefficients with \(z/n=\sum_j\alpha_jv_j\). Strict convexity of the quadratic form gives \(E_n(nv_j)=nQ[v_j]\). Every convex minorant \(f\) of \(E_n\) therefore satisfies

\[
f(z)\leq\sum_j\alpha_j E_n(nv_j)
=n\sum_j\alpha_jQ[v_j]=n g_Q(z/n).
\]

This proves (5.20), with an attained finite convex combination, and proves equivalence of the first two conditions.

Fix a contact cell with supporting affine function \(\ell(x)=\langle a,x\rangle+m(a)\). If \(k\in nP\), then \(n g_Q(k/n)=n\ell(k/n)\). For a minimizing tuple of \(E_n(k)\),

\[
\sum_i Q[x_i]-n\ell(k/n)=\sum_i(Q[x_i]-\ell(x_i))\geq0.
\]

Equality holds exactly when every \(x_i\) is in the contact set \(V\). Thus equality in (5.20) at every lattice point is equivalent to (5.21) for every cell. This argument also covers points on intersections of cells. Finally, (5.17) is a quadratic plus a periodic function; applying the finite-circuit criterion to its phase values \(\delta_r\) gives the fourth condition. The same displacement set is valid because \(0\leq\delta_r\leq\overline\delta\). \(\square\)

This theorem makes the earlier empty-ellipsoid obstruction exact at the energy level. A failure of integer decomposition is equivalent to failure of convex extensibility of the limiting minimum energy. It does not imply that integer decomposition alone guarantees log-concavity at finite temperature; the multiplicity and excitation terms still matter.

#### 5.4. Critical energy ties and eventual low-temperature stability

For each phase, record its excitation spectrum with multiplicity:

\[
T_r(\beta)=\sum_{\eta\in\mathcal E_r}c_r(\eta)e^{-\beta\eta},
\qquad c_r(\eta)\in\mathbb Z_{>0},\quad
0\in\mathcal E_r,\quad c_r(0)=m_r.
\tag{5.22}
\]

The spectrum is locally finite: every bounded interval contains only finitely many energies and only finitely many contributing lattice tuples. Its series converges absolutely for every \(\beta>0\).

For a circuit with \(D_C=0\), form the difference

\[
\mathcal D_C(\beta)=T_r(\beta)^A
-\prod_v T_{s_v}(\beta)^{a_v}
=\sum_{\eta\in\mathcal E_C}c_C(\eta)e^{-\beta\eta}.
\tag{5.23}
\]

The coefficients \(c_C(\eta)\) are integers, possibly negative; the union of the product spectra is again locally finite. The coefficient at zero is

\[
c_C(0)=m_r^A-\prod_vm_{s_v}^{a_v}.
\tag{5.24}
\]

**Lemma 5.5 (every critical circuit has a finite first spectral difference).** If \(D_C=0\), then \(\mathcal D_C\) is not identically zero. There is a smallest energy \(\eta_C\geq0\) with \(c_C(\eta_C)\ne0\), and for some \(\varepsilon_C>0\),

\[
\mathcal D_C(\beta)=c_C(\eta_C)e^{-\beta\eta_C}
+O_{Q,n,C}(e^{-\beta(\eta_C+\varepsilon_C)})
\qquad(\beta\to\infty).
\tag{5.25}
\]

In particular, its sign is eventually the sign of that integer coefficient.

*Proof.* When \(D_C=0\), substitution of \(\Theta_s=e^{-\beta\delta_s}T_s\) in (5.11) gives

\[
e^{S_C(\beta)}=
\frac{T_r(\beta)^A}{\prod_vT_{s_v}(\beta)^{a_v}}.
\tag{5.26}
\]

Lemma 5.1 makes \(S_C(\beta)>0\) at sufficiently small positive \(\beta\). Therefore the two products in (5.23) cannot be identical. At least one coefficient differs, and local finiteness gives a smallest such energy. Local finiteness also separates it by a positive gap from every larger energy in the union of the two product spectra. Absolute convergence at \(\beta=1\) bounds the entire remaining tail after multiplication by the corresponding exponential, proving (5.25). \(\square\)

The use of the high-temperature expansion in this lemma is essential to the decision statement: it excludes an endless sequence of exact coefficient ties. No assumption that a tied circuit is generic is needed.

**Theorem 5.6 (complete eventual low-temperature criterion).** For each circuit \(C\), assign a sign as follows:

- If \(D_C\ne0\), use \(\operatorname{sgn}D_C\).
- If \(D_C=0\), use the sign of the first nonzero coefficient \(c_C(\eta_C)\) in (5.23).

There is a finite \(\beta_{\mathrm{cold}}>0\) such that, for all \(\beta\geq\beta_{\mathrm{cold}}\), exactly one of the following holds:

1. Every assigned sign is positive, and \(p_{\beta,b}^{*n}\) has a strongly log-concave extension for every centre \(b\).
2. At least one assigned sign is negative, and \(p_{\beta,b}^{*n}\) is not log-concave extensible for any centre \(b\).

These conditions are necessary and sufficient for the respective eventual behaviours. The multiplicity comparison (5.24) resolves every tied-energy circuit unless its two integer products are equal; in that remaining case a finite higher excitation level always resolves the sign.

*Proof.* If \(D_C\ne0\), (5.13) determines the eventual sign of \(S_C\). If \(D_C=0\), equations (5.26) and (5.25) determine the same sign from the first nonzero spectral coefficient. There is no zero assigned sign by Lemma 5.5. The family of circuits is finite, so a single finite threshold makes all their signs strict and fixed. Apply (5.12). \(\square\)

Several immediate special cases make the hierarchy explicit. If \(E_n\) has no convex extension, one energy slack is negative and failure occurs at every sufficiently low temperature. If all energy slacks are strictly positive, strong log-concavity occurs at every sufficiently low temperature. More generally, when the energy is convex-extensible, only its zero-slack circuits need multiplicity or excitation analysis. An integer-decomposition test alone settles the negative energy case but does not discard these critical circuits.

#### 5.5. Finitely many temperature transitions

**Theorem 5.7 (finite temperature phase diagram).** For every fixed \(Q\) and \(n\), the set

\[
\mathcal T_{Q,n}=
\{\beta>0:p_{\beta,b}^{*n}\text{ is log-concave extensible}\}
\tag{5.27}
\]

is independent of \(b\) and is a finite union of relatively closed intervals in \((0,\infty)\), allowing singletons and unbounded intervals. It contains an interval \((0,\beta_{\mathrm{hot}}]\). Its membership is constant at all sufficiently large \(\beta\). Outside a finite exceptional set of temperatures, every member of \(\mathcal T_{Q,n}\) has a strongly log-concave extension.

*Proof.* Gaussian convergence is locally uniform on the complex half-plane \(\operatorname{Re}\beta>0\); hence each \(\Theta_r\) is holomorphic there and positive on the positive real axis. Each \(S_C\) is consequently real analytic on \((0,\infty)\). It is not identically zero, because Lemma 5.1 makes it strictly positive near zero. Lemma 5.1 and Theorem 5.6 also show that its sign is strict and fixed near each endpoint of this interval. All its zeros therefore lie in a compact subinterval of \((0,\infty)\). A nonzero real analytic function has only finitely many zeros on such a compact subinterval.

Taking the union of these zero sets over the finite circuit family gives a finite set. On every complementary interval, all signs are fixed and nonzero. Equation (5.12) gives the asserted finite decomposition, while continuity makes the weak log-concavity set relatively closed. At every temperature away from the exceptional set, weak feasibility already means that every circuit is strictly positive, hence gives a strongly log-concave extension. The two endpoint assertions follow from Theorems 5.2 and 5.6. \(\square\)

This is a finiteness theorem for each fixed quadratic form and order. It supplies no uniform bound on the number of transitions and no procedure here for locating all critical temperatures. It also does not assert monotonicity in temperature: several intervals are allowed by the conclusion.

#### 5.6. A terminating exact low-temperature procedure for rational quadratic forms

**Theorem 5.8 (effective eventual decision for rational input).** Suppose that \(Q\) has rational entries and is positive definite. Given \(Q\) and \(n\), there is a terminating exact procedure that decides which alternative in Theorem 5.6 holds. It can additionally produce a certified finite threshold beyond which that decision holds. No complexity bound is asserted.

*Proof.* Choose an integer \(D\geq1\) for which \(DQ\) has integer entries. A positive rational lower bound on \(\lambda_{\min}(Q)\), together with rational upper bounds in (5.9), gives a computable integer radius at least as large as the required one. Enumerate its finite lattice displacement set and the rational vertices of the polytope (5.10). Thus all circuits are obtained by finite rational linear algebra.

For each phase, an explicit admissible tuple gives an initial upper bound on its minimum energy. The lower bound

\[
\sum_iQ[x_i-r/n]\geq\lambda_0\sum_i\|x_i-r/n\|_2^2,
\qquad 0<\lambda_0\leq\lambda_{\min}(Q),
\tag{5.28}
\]

restricts every tuple below that bound to a finite, effectively enumerable set. Exact rational comparison therefore computes \(\delta_r\) and \(m_r\). Every excitation energy is a nonnegative integer multiple of

\[
\tau=\frac1{nD}.
\]

With \(t=e^{-\beta\tau}\), the phase sums become formal power series

\[
T_r(\beta)=\sum_{j\geq0}u_{r,j}t^j,
\qquad u_{r,j}\in\mathbb Z_{\geq0}.
\tag{5.29}
\]

Every coefficient through any prescribed degree is computable by finite enumeration using (5.28). The energy slack \(D_C\) is rational, so its sign or exact vanishing is decidable. For a zero energy slack, form the two integer power-series products in (5.23) and compare successive coefficients. Lemma 5.5 proves that a first unequal coefficient is reached after finitely many steps. Since there are only finitely many circuits, this gives a terminating decision procedure.

For completeness, a threshold can also be certified without an unproved numerical truncation. For \(\beta\geq1\),

\[
1\leq T_r(\beta)\leq T_r(1)
\leq \exp\!\left(\delta_r+\frac1nQ[r]\right)
\left(1+\sqrt{\pi/\lambda_0}\right)^{dn}=:U_r.
\tag{5.30}
\]

The last inequality discards the sum constraint in (5.2), uses \(Q\geq\lambda_0 I\), and bounds the one-dimensional Gaussian sum by its central value plus the integral. If \(D_C\ne0\), then

\[
|S_C(\beta)-\beta D_C|
\leq A\log U_r+\sum_va_v\log U_{s_v},
\tag{5.31}
\]

so an explicit upper bound on the right side gives a finite sufficient threshold.

If \(D_C=0\), let \(j_C\) be the first unequal degree, \(c\ne0\) its integer coefficient, and \(\eta_C=j_C\tau\). Put

\[
M_C=U_r^A+\prod_vU_{s_v}^{a_v}.
\]

All remaining energies are at least \(\eta_C+\tau\). Their absolute total contribution is bounded, for \(\beta\geq1\), by

\[
M_Ce^{-(\beta-1)(\eta_C+\tau)}.
\tag{5.32}
\]

In particular, any \(\beta\geq1\) satisfying

\[
\beta\tau>
\log\frac{2M_C}{|c|}+\eta_C+\tau
\tag{5.33}
\]

makes the first unequal coefficient dominate the entire tail and certifies its sign. Elementary certified upper approximations to the constants in (5.30)–(5.33) yield a rational threshold. The maximum over the finitely many circuit thresholds proves the final assertion. \(\square\)

The algorithm decides eventual low-temperature behaviour for rational \(Q\); it does not claim an effective exact representation of every transition temperature. Its terminating coefficient search depends on the nonidentity argument in Lemma 5.5. The energy criterion alone, or the energy-plus-multiplicity criterion with unresolved exact ties, would not give this conclusion.

#### Scope of the temperature-classification results

The earlier explicit example proves failure of every convolution order at least three for suitable five-dimensional Gaussian parameters. The present results address arbitrary positive-definite \(Q\) and every fixed \(n\geq2\): they identify the complete zero-temperature convex envelope, characterize its energy obstruction by integer decomposition in Delaunay cells, resolve every critical circuit through a finite first spectral difference, prove eventual stability and a finite temperature phase diagram, and give an exact terminating eventual decision procedure for rational input. These are statements about the full parameter family, not merely improvements to the temperature constant of the example.

All arguments here are written mathematical proofs. They make no claim of formal verification, of a uniform algorithmic complexity bound, or of a minimal counterexample dimension.

### 6. Scope, verification and remaining questions

All Gaussian mass functions in the main statements are strictly positive on their full lattice. Their input kernels already have analytic strongly log-concave extensions. Failure of the convolution therefore does not come from zeros in the Gaussian input. The low-temperature nearest-point set is used to construct and bound a finite-temperature defect; no conclusion rests only on taking a singular limiting support.

The matrix parameter is a kernel precision, and the centre is a kernel centre. They should not be identified with the inverse of the discrete covariance and the discrete mean. The inverse-temperature convention in Section 3 is $\exp[-\beta Q[x-b]]$, so the corresponding precision in Section 2 is $2\beta Q$. In particular, the fully specified cubic example is $p_{96Q,0}^{*3}$.

The two-factor extension is an existence construction with an explicit formula and a positive finite-minimum modulus. We do not assert that the natural real-valued continuation of the theta convolution formula is itself log-concave, nor that the displayed modulus is optimal. Integrability is proved, but its integral is not normalized to one because rescaling would change the prescribed lattice masses.

The counterexample temperature is a sufficient bound, not an optimal threshold. The transfer theorem in Section 3 is a sufficient geometric mechanism; Section 5 strengthens the energy-level statement to an equivalence with Delaunay integer decomposition and then handles multiplicities and higher excitations. The temperature phase diagram is finite for each fixed form and order, and no monotonicity assertion is made. Classification of forms that preserve all orders, the minimum counterexample dimension, a complexity bound for the rational-input decision procedure, and exact locations of all temperature transitions remain outside the resolved target. The exact defect expansion is for each fixed order; its implied constant is not asserted to be uniform in the order.

The accompanying script checks rational matrix and barycentric identities, the explicit witnesses, elementary rational bounds used for the exponential tails, and the low-energy coefficient by independent finite counting. A small finite-box enumeration is labelled as a diagnostic. These checks help detect transcription errors; the all-lattice statements and infinite-series estimates are proved above. They do not constitute proof-assistant kernel verification. Full formal verification remains outstanding, including every auxiliary analytic and geometric obligation. No formal proof code accompanies these written arguments.

### References

[1] M. Fradelizi, L. Gavalakis and M. Rapaport. *On the Monotonicity of Discrete Entropy for Log-Concave Random Vectors on $\mathbb Z^d$*. Discrete & Computational Geometry 76 (2026), 1111–1149. DOI: [10.1007/s00454-025-00813-7](https://doi.org/10.1007/s00454-025-00813-7). Publisher full text inspected on 25 November 2026, including its Question 40 and Example 41.

[2] M. Fradelizi, L. Gavalakis and M. Rapaport. Same title, [arXiv:2401.15462v4](https://arxiv.org/html/2401.15462v4), 17 December 2025. Remark 12 and the version note contain the general finite-support counterexample and the removal of the earlier question. References [1] and [2] identify different inspected presentations of the same work.

[3] O. Regev and N. Stephens-Davidowitz. *An Inequality for Gaussians on Lattices*. SIAM Journal on Discrete Mathematics 31(2) (2017), 749–757. DOI: [10.1137/15M1052226](https://doi.org/10.1137/15M1052226). [Author full text, arXiv:1502.04796v3](https://arxiv.org/pdf/1502.04796v3).

[4] D. Agostini and C. Amendola. *Discrete Gaussian Distributions via Theta Functions*. SIAM Journal on Applied Algebra and Geometry 3(1) (2019), 1–30. DOI: [10.1137/18M1164937](https://doi.org/10.1137/18M1164937). [Author full text](https://arxiv.org/pdf/1801.02373).

[5] N. Genise, D. Micciancio, C. Peikert and M. Walter. *Improved Discrete Gaussian and Subgaussian Analysis for Lattice Cryptography*. Public-Key Cryptography — PKC 2020, LNCS 12110, 623–651. DOI: [10.1007/978-3-030-45374-9_21](https://doi.org/10.1007/978-3-030-45374-9_21). [Author full text](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf).

[6] H. Jankowski and Y. Tian. *Estimating a Discrete Log-Concave Distribution in Higher Dimensions*. Statistica Sinica 28 (2018), 2697–2712. DOI: [10.5705/ss.202017.0344](https://doi.org/10.5705/ss.202017.0344). [Journal full text](https://www3.stat.sinica.edu.tw/sstest/oldpdf/A28n524.pdf).

[7] R. M. Erdahl and K. Rybnikov. *An Infinite Series of Perfect Quadratic Forms and Big Delaunay Simplexes in $\mathbb Z^n$*. Proceedings of the Steklov Institute of Mathematics 239 (2002), 159–167. [arXiv:math/0112098v1](https://arxiv.org/html/math/0112098v1), Section 3.

[8] F. Santos, A. Schuermann and F. Vallentin. *Lattice Delone simplices with super-exponential volume*. European Journal of Combinatorics 28 (2007), 801–806. DOI: [10.1016/j.ejc.2005.12.003](https://doi.org/10.1016/j.ejc.2005.12.003). [Author full text](https://arxiv.org/pdf/math/0507119).

[9] B. Letwin, V. Reis and T. Rothvoss. *Strongly log-concave measures and lattices*. [arXiv:2610.29238v2](https://arxiv.org/pdf/2610.29238v2), 23 October 2026. Theorem 1.1 and Section 3 inspected; a preprint, not an additional published-journal benchmark.

[10] M. Cule, R. Samworth and M. Stewart. *Maximum likelihood estimation of a multi-dimensional log-concave density*. Journal of the Royal Statistical Society, Series B 72(5) (2010), 545–607. DOI: [10.1111/j.1467-9868.2010.00753.x](https://doi.org/10.1111/j.1467-9868.2010.00753.x). Publisher metadata and summary inspected; [early author manuscript](https://arxiv.org/pdf/0804.3989), Sections 3–4 and Theorems 2–3 inspected. The numbering refers to that inspected version.

[11] F. Eisenbrand and T. Rothvoss. *A parameterized linear formulation of the integer hull*. Proceedings of SODA 2026, 4560–4571. DOI: [10.1137/1.9781611978971.164](https://doi.org/10.1137/1.9781611978971.164). [Author manuscript, arXiv:2501.02347v3](https://arxiv.org/pdf/2501.02347v3), Theorem 1 and Section 3 inspected. Publisher metadata fixes the conference year as 2026.

[12] A. Barvinok. *Computing the theta function*. [Author manuscript dated 4 June 2023](https://sites.lsa.umich.edu/barvinok/wp-content/uploads/sites/1434/2025/05/thetalog.pdf), Sections 1–2 inspected; [arXiv:2208.05405](https://arxiv.org/abs/2208.05405). Cited for its approximation problem and spectral assumptions, without asserting a verified journal publication.

[13] K. Ligthart. *Value Functions of Separable Convex Integer Programs are Periodically Convex*. [arXiv:2606.30330](https://arxiv.org/abs/2606.30330), submitted 29 June 2026. Primary abstract inspected; full text was not accessible for this comparison. No detailed theorem-number or non-equivalence claim is based on unavailable content.


---

## Part II. Univariate theory

*Pointwise curvature and exact closure of univariate discrete Gaussian convolutions*

### Abstract

We study the second lattice difference of the negative log mass of a sum of independent discrete Gaussians on \(\mathbb Z\). Precisions and centers are arbitrary, may differ across summands, and may vary with the number of summands. At an integer \(k\), let \(V\) be the variance under the exponential tilt with mean \(k\). At large \(V\) the curvature is \(V^{-1}+\kappa_4/(2V^3)-\kappa_3^2/V^4+O(V^{-3})\), where \(\kappa_j\) are the tilted cumulants. The scaled second correction ranges sharply from \(-1/2\) to \(1/2\). At small \(V\) the curvature is \(2\log(2/V)\) plus a correction of order \(V\) with sharp normalized range \([-2,0]\). At bounded positive variance we characterize all possible limits of the centered tilted laws and obtain strict local curvature in every limit. This gives the sharp first-order minimum curvature for a convolution with large maximal tilted variance. Separately, we characterize exactly when a convolution remains a discrete Gaussian. Its generating-function zeros must partition one arithmetic grid, and the corresponding residues provide a finite test.

### 1. Model and results

For \(q>0\) and \(c\in\mathbb R\), write \(D(q,c)\) for the law with masses proportional to \(e^{-q(j-c)^2/2}\) for \(j\in\mathbb Z\). Let \(S=\sum_{i=1}^n X_i\), with \(n\ge1\) and independent \(X_i\sim D(q_i,c_i)\). If \(f(k)=\Pr(S=k)\), define
\[
 \mathcal C(k)=\log \frac{f(k)^2}{f(k-1)f(k+1)} .
 \tag{1}
\]
For \(\theta\in\mathbb R\), the tilt of \(S\) has masses \(e^{\theta k}f(k)/\mathbb E e^{\theta S}\). The tilted factors remain independent, with centers \(c_i+\theta/q_i\). The log moment generating function is strictly convex and has derivative with range \(\mathbb R\). To see the range, completing the square for each marginal gives a quadratic \(\theta^2/(2q_i)+c_i\theta\) plus a bounded periodic term, since the Gaussian normalizer is a positive continuous function of the center modulo one. The log moment generating function minus \(y\theta\) is therefore coercive for each \(y\in\mathbb R\) and has one minimum. Denote the tilt with mean \(k\) by \(\theta_k\), and its total variance and cumulants by \(V_k\) and \(K_j(k)\). All three masses in (1) can be evaluated under this *same* tilt, because its exponential factors cancel.

**Theorem 1 (two variance regimes).** Uniformly over the number and all parameters of the factors and over \(k\in\mathbb Z\), the following estimates hold, with absolute constants in the error terms. Write \(V=V_k\), \(K_j=K_j(k)\).

1. As \(V\to\infty\),
   \[
      \mathcal C(k)=\frac1V+\frac{K_4}{2V^3}
                        -\frac{K_3^2}{V^4}+O(V^{-3}).
      \tag{2}
   \]
   The limit points of \(V^2(\mathcal C(k)-1/V)\) along all such arrays are exactly \([-1/2,1/2]\).
2. Define the tilted Bernoulli parameters \(p_j\) by (6) below, collecting both signs and all summands. As \(V\downarrow0\),
   \[
      \mathcal C(k)=2\log(2/V)-4\frac{\sum_j p_j^2}{V}+O(V^2).
      \tag{3}
   \]
   The limit points of \([\mathcal C(k)-2\log(2/V)]/V\) are exactly \([-2,0]\).

All limits in the two statements can be attained with the *smallest* precision of the summands tending to infinity.

**Theorem 2 (bounded positive variance).** Let \(V_k\to v\in(0,\infty)\) along a sequence of arrays and matched integers. The possible subsequential laws of the tilted \(S-k\) are exactly the centered laws of
\[
 T=P_+-P_-+\sum_{j\ge1}B_j^+-\sum_{j\ge1}B_j^- ,
 \quad
 P_\pm\sim\operatorname{Poi}(\lambda_\pm),\quad
 B_j^\pm\sim\operatorname{Ber}(p_j^\pm).
 \tag{4}
\]
All the displayed variables are independent, \(0\le p_j^\pm\le1/2\), \(\sum_j(p_j^++p_j^-)<\infty\), \(\lambda_\pm\ge0\), \(\mathbb ET\in\mathbb Z\) and \(\operatorname{Var}(T)=v\). Convergence along the subsequence is in total variation. Along it (1) converges to the strictly positive, finite curvature of \(T\) at \(\mathbb ET\). Every such law can be realized with smallest precision tending to infinity and an exactly matched integer at every step.

In particular \(\mathcal C(k)\) is bounded away from zero and infinity uniformly on any compact positive range of \(V_k\). Variance alone does not determine its limit there. For \(v=1\), the rate-one Poisson law gives \(\log 2\) and the sum of four fair Bernoulli variables gives \(2\log(3/2)\).

**Corollary 3 (minimum curvature).** Let \(V_{\max}\) be the supremum of the variance of \(S\) over real tilts. Along arrays with \(V_{\max}\to\infty\),
\[
 \inf_{k\in\mathbb Z}\mathcal C(k)=V_{\max}^{-1}+O(V_{\max}^{-2})
 \tag{5}
\]
uniformly. In this regime the largest tilted variance sets the strongest global quadratic log-concavity constant on the lattice: the mass \(f(k)e^{b k^2/2}\) is log-concave exactly for \(b\le\inf_k\mathcal C(k)\).

Section 5 gives the independent exact closure test. That test also gives a family for which phase offsets of the summands substantially change the minimum curvature at fixed precisions.

### 2. Bernoulli factors from the theta product

Choose an integer \(b\) so that a Gaussian center \(c\) has \(d=c-b\in[-1/2,1/2)\). The two-sided probability generating function of \(X-b\), for \(X\sim D(q,c)\), is
\[
 \prod_{r\ge1}(1+p_r^+(z-1))(1+p_r^-(z^{-1}-1)),\qquad
 \frac{p_r^\pm}{1-p_r^\pm}=e^{-q(r-1/2\mp d)} .
 \tag{6}
\]
This is the Jacobi triple product obtained from \(\sum_j Q^{j^2}u^j\) with \(Q=e^{-q/2}\) and \(u=e^{qd}z\), then normalized at \(z=1\). The product converges locally uniformly on the punctured complex plane. The odds are at most one and are summable. Thus \(X-b\) is the difference of two independent sums of Bernoulli variables with the specified probabilities. The sums are almost surely finite, and their moment generating functions exist on all of \(\mathbb R\). This exact representation is classical. [NIST DLMF, Eq. 20.5.3](https://dlmf.nist.gov/20.5.E3) [Balázs–Bowen, §7](https://arxiv.org/pdf/1606.00639v2)

Apply (6) to all the tilted factors and collect the integer shifts. For a Bernoulli parameter \(p\), write \(v_p=p(1-p)\). In the decomposition of \(S\), each factor has a sign \(s_j\in\{-1,1\}\) and, in our convention, \(0< p_j\le1/2\). The total variance is \(V=\sum_j v_{p_j}\). In particular, \(\sum p_j\le2V\). For a centered signed Bernoulli variable the modulus squared of its characteristic function is \(1-4v_{p_j}\sin^2(t/2)\). Consequently the centered characteristic function \(\chi\) of \(S\) satisfies
\[
 |\chi(t)|\le\exp[-2V\sin^2(t/2)]\le \exp[-2Vt^2/\pi^2]\qquad (|t|\le\pi).
 \tag{7}
\]
This bound handles arbitrarily high precision without a uniform positive probability on any fixed pair of lattice atoms of an individual summand.

To control cumulants, for \(|z|\le1/2\) consider the analytic logarithm of \(1-p+p e^{sz}\) with value zero at zero. Its second derivative is \(v_p e^{sz}/(1-p+p e^{sz})^2\), bounded in modulus by a constant times \(v_p\) because \(|e^{sz}-1|\le e^{1/2}-1<1\). Subtract the linear mean term. The resulting analytic functions are summable uniformly on this disk, and their sum gives \(\log\chi(t)\) with \(z=it\). Cauchy bounds therefore control every fixed-order cumulant and every fixed-order Taylor remainder by the total variance times a constant of that order. In particular,
\[
 K_3=\sum_j s_j v_{p_j}(1-2p_j),\qquad
 K_4=V-6\sum_j v_{p_j}^{\,2}.
 \tag{8}
\]

### 3. Proof of the endpoint laws

#### Large tilted variance

Let \(s\in\{0,1,-1\}\). At the matched tilt the mass at \(k+s\) is the Fourier coefficient \((2\pi)^{-1}\int_{-\pi}^\pi\chi(t)e^{-ist}\,dt\). Put \(u=V^{-1/2}\) and \(a=K_3/V\), \(b=K_4/V\), \(c=K_5/V\), \(d=K_6/V\) in this paragraph. Substitute \(t=uz\); the integral outside \(|z|\le V^{1/20}\) is smaller, relative to \(u\), than any power of \(V^{-1}\) by (7). On the central interval the exponent after removing \(-z^2/2\) is
\[
 -iu A_s(z)+u^2 B(z)+iu^3 D(z)+u^4 E(z)
     +i u^5 R_5(z)+O(u^6 |z|^8),
\]
where
\[
 A_s(z)=sz+az^3/6,\quad B(z)=bz^4/24,\quad
 D(z)=cz^5/120,\quad E(z)=-dz^6/720
\]
and \(R_5\) is a real odd monomial of degree seven with uniformly bounded coefficient. These statements follow by Taylor expansion of the logarithm through degree seven and (7)–(8). Exponentiating to degree five in \(u\) gives a remainder bounded by \(O(u^6)\) times a fixed polynomial in \(|z|\), since the displayed non-Gaussian exponent is uniformly bounded on the central interval. More explicitly the sixth-order remainder of the scalar exponential is bounded by a constant times \(u^6\) times the sixth power of the sum of the absolute coefficient polynomials, and every discarded monomial in the first five powers has \(u\)-degree at least six. The odd \(u\)-degree terms have odd integrands and vanish. Integrating against a standard normal variable \(Z\), and adding back the negligible outer contributions, gives the mass
\[
 (2\pi V)^{-1/2}\bigl[1+u^2 A(s)+u^4 B(s)+O(u^6)\bigr],
\]
where
\[
 \begin{split}
 A(s)&=\mathbb E[B(Z)-A_s(Z)^2/2]
       =b/8-s^2/2-as/2-5a^2/24,\\
 B(s)&=\mathbb E[E(Z)+A_s(Z)D(Z)+B(Z)^2/2
                 -A_s(Z)^2 B(Z)/2+A_s(Z)^4/24].
 \end{split}
\]
To form (1), the log mass has the fourth-order coefficient \(B(s)-A(s)^2/2\). Its quartic term in \(s\) cancels. Its quadratic coefficient is \(-b/4+a^2/2\): the contributions from \(B(s)\) are \(-5b/16+35a^2/48\), and those from \(A(s)^2/2\) are \(-b/16+11a^2/48\). In (1) the constant and odd terms vanish, and the quadratic terms are multiplied by \(-2\). This yields (2).

Put \(w=\sum_j v_{p_j}^{\,2}/V\). Equations (2) and (8) give
\[
 V^2\bigl(\mathcal C(k)-1/V\bigr)
 =1/2-3w-(K_3/V)^2+O(V^{-1}).
\]
By weighted Cauchy–Schwarz, \((K_3/V)^2\le V^{-1}\sum_j v_{p_j}(1-2p_j)^2=1-4w\). Thus the second coefficient lies between \(-1/2\) and \(1/2\) asymptotically.

For attainability, take \(n\) positive-side and \(n\) negative-side identical factors within each group, all with precision \(q_n=8\log n\). Fix \(0\le\alpha\le1\). Choose the two nonnegative centers before reflection to give exact means \(\lfloor\alpha\sqrt n\rfloor/n\) and \(\lfloor(1-\alpha)\sqrt n\rfloor/n\). These centers exist in \([0,1/2]\) because the mean is continuous strictly increasing from zero to \(1/2\) as the center moves through that interval. Reflect the second group, giving integer total mean. For a nonnegative center the total negative Bernoulli probability is at most \(e^{-q_n/2}/(1-e^{-q_n})\), and the sum of positive probabilities is the marginal mean plus the negative probability total. Thus the total probability mass among the Bernoulli factors is asymptotic to \(\sqrt n\); their largest probability is \(O(n^{-1/2})\). It follows from (8) that \(V\asymp\sqrt n\), \(w\to0\), and \(K_3/V\to2\alpha-1\). The resulting coefficient \(1/2-(2\alpha-1)^2\) ranges over the promised interval.

#### Small tilted variance

When \(V\) is sufficiently small, the mean of the signed Bernoulli sum after removal of integer shifts is an integer of magnitude at most \(2V<1\), so equals zero. Let \(m\) be the sum of the probabilities on either sign, which therefore agree. Write \(S_2=\sum_j p_j^2\). Then \(V=2m-S_2\), \(m=O(V)\) and \(S_2\le2m^2\).

Divide each of the three masses at \(0,1,-1\) by the positive probability of no successes. For the divided masses, each subset of successes has weight equal to the product of its odds \(x_j=p_j/(1-p_j)\). The total odds are \(O(m)\). The sum of weights of subsets of size \(r\) is at most \((\sum_jx_j)^r/r!\), by comparison to ordered tuples. The divided mass at zero is therefore \(1+O(m^2)\). The divided masses at \(+1\) and \(-1\) are respectively
\[
 m+\sum_{j:s_j=1} p_j^2+O(m^3),\qquad
 m+\sum_{j:s_j=-1} p_j^2+O(m^3).
\]
Here size-two subsets cannot yield \(1\) or \(-1\), and each summed remainder from \(x_j=p_j+p_j^2+O(p_j^3)\) is \(O(m^3)\). Taking the logarithms, with the common dividing probability canceled, gives
\[
 \mathcal C(k)=-2\log m-S_2/m+O(m^2)
             =2\log(2/V)-4S_2/V+O(V^2).
\]
The bounds on \(S_2\) imply the claimed limit range.

For every finite positive probability vector \((r_i)\), use centered Gaussians with precisions \(2\log(1/(\varepsilon r_i))\) and take \(\varepsilon\downarrow0\). The first odds in each sign are \(\varepsilon r_i\), and the sum of all further odds is \(O(\varepsilon^3)\). Thus \(V\sim 2\varepsilon\) and \(S_2/V^2\to\frac12\sum_i r_i^2\). Finite probability vectors realize every value of \(\sum_i r_i^2\) in \((0,1]\): use the continuous segment from the uniform vector to a point mass of sufficiently large dimension. The value zero is approached by equal weights \(r_i=1/n\) with \(n\to\infty\) and \(\varepsilon\to0\); summing the same geometric bound on further odds proves the asymptotic in this case too. All the means are exactly zero.

### 4. Bounded tilted variance and minimum curvature

Fix an array sequence with \(V\) bounded above. Remove the total integer shift in (6) from \(S\), giving a signed Bernoulli sum \(W\). The sum of the Bernoulli probabilities is at most \(2V\). Its mean is an integer whose magnitude is at most \(2V\), so along a subsequence it is a fixed integer \(m\). Sort the two sequences of probabilities separately in decreasing order, padding with zeros, and pass to a further subsequence on which each ordered coordinate and each signed total probability converges. Denote the limiting coordinates by \(p_j^\pm\) and the limiting totals by \(\Lambda_\pm\). Then \(\lambda_\pm=\Lambda_\pm-\sum_j p_j^\pm\ge0\).

The sums of squared tail probabilities after the first \(M\) coordinates of each sign are uniformly \(O(1/(M+1))\): the largest tail probability is at most \(2V/(M+1)\). For \(M\) sufficiently large all such tail factors have an analytic logarithm at \(e^{\pm it}\), uniformly in \(t\in[-\pi,\pi]\), and differ from their linear terms \(p_j(e^{\pm it}-1)\) by \(O(p_j^2)\). Passing first to the subsequential coordinate limits and then letting \(M\to\infty\) gives uniform characteristic-function convergence to (4). Fourier inversion gives convergence at each lattice point. All row sums have uniformly bounded exponential moments of the absolute value, as the independent total number of successes has generating function bounded by \(\exp[2V(e^{|t|}-1)]\). This gives tightness, total variation convergence, and convergence of the first two moments. The same facts apply to \(W-m=S-k\) under the tilt.

Conversely, take parameters in (4) and an integer \(m=\mathbb ET\). Truncate each of the two Bernoulli lists at \(n\), and approximate each Poisson variable by a sum of \(n\) Bernoulli variables of parameter \(\lambda_\pm/n\), for sufficiently large \(n\). These approximations converge in total variation and in the first two moments, by the Bernoulli product formula and the same uniform exponential bounds. Replace each of the at most \(4n\) nonzero Bernoulli parameters \(p\) by a discrete Gaussian of precision \(q_n\) with leading positive odds \(p/(1-p)\), using the center \(1/2+q_n^{-1}\log(p/(1-p))\), and reflect as needed. Choose \(q_n\to\infty\) large enough for all positive centers to lie in \([0,1/2]\) and for \(ne^{-q_n/2}\to0\). At a center exactly \(1/2\) use the tie decomposition with integer shift zero and a positive leading fair Bernoulli. The probability sum of all additional factors in these Gaussians is \(O(n e^{-q_n/2})\) by (6), so their effect vanishes in total variation and in the first two moments.

At this point the mean differs from \(m\) by an amount \(\Delta_n\to0\). Add a single independent Gaussian of precision \(q_n\) and choose its center in \([-1/2,1/2]\) to have mean \(m-\mathbb EW\) exactly. For large \(n\) this is possible by strict monotonicity and the endpoint means \(\pm1/2\). For its nonnegative center case, the sum of negative probabilities is at most \(e^{-q_n/2}/(1-e^{-q_n})\), and the sum of all probabilities is its mean plus twice this negative total. Reflection treats negative means. Its law thus tends to zero in total variation and in the first two moments. This gives realization with matched mean at every step.

We next show strictness of the curvature in every nondegenerate limit. For a sequence of masses \(g_j\) call its Toeplitz matrix \((g_{j-i})_{i,j\in\mathbb Z}\) totally nonnegative if every finite minor is nonnegative. The Toeplitz matrices of a Bernoulli variable and its negative are respectively upper and lower bidiagonal with nonnegative entries, and are totally nonnegative because any nonzero determinant term has the order-preserving matching of rows to columns. Convolution multiplies the Toeplitz matrices. Cauchy–Binet proves total nonnegativity for every finite signed Bernoulli sum, and entrywise limits give it for (4), with Poisson variables approximated as above. In particular the masses are log-concave. Their support is an integer interval, since every finite pattern of Bernoulli successes and failures elsewhere has positive probability (\(\sum_j p_j^\pm<\infty\)), and each nonzero Poisson component has all nonnegative integer outcomes before applying its sign. In a nondegenerate law the mean is interior to that interval, so at an integer mean its two immediate neighbors have positive masses.

Suppose \(g_k^2=g_{k-1}g_{k+1}>0\) at some interior \(k\). By log-concavity, consecutive ratios are decreasing in the weak sense, and there is a maximal geometric stretch \([a,b]\) containing \(k-1,k,k+1\). It is finite on both sides since this law has all exponential moments. Multiplying masses by a positive exponential and a constant makes the stretch equal to one, and preserves signs of Toeplitz minors. Its immediately adjacent masses \(g_{a-1},g_{b+1}\) are strictly below one, including when they are zero. For the rescaled sequence take rows \(0,1,2\) and columns \(a+1,a+2,b+1\). Their determinant is
\[
 \det\begin{pmatrix}
 1&1&g_{b+1}\\ 1&1&1\\ g_{a-1}&1&1
 \end{pmatrix}=-(1-g_{a-1})(1-g_{b+1})<0,
\]
a contradiction. This proves strictness. Since all three limiting masses are positive, curvature itself converges along the subsequence. If the curvatures failed to stay in a compact subinterval of \((0,\infty)\) on a compact positive range of \(V\), a sequence of such failures would have a subsequence converging as just proved, a contradiction. This completes Theorem 2.

For Corollary 3 view variance as a function of the real mean \(y\), via its unique tilt. Its derivative with respect to \(y\) is \(K_3/V\), which has magnitude at most one by (8). The supremum of this variance over integer means is within \(1/2\) of \(V_{\max}\), by rounding any real mean with variance near the supremum. For each finite array \(V_{\max}<\infty\), because each individual tilted variance is continuous and periodic in the tilted center. The large-variance estimate (2) gives two-sided bounds \(1/V\pm C/V^2\). At all sufficiently large \(V\) the lower bound decreases with \(V\). For bounded \(V\) the curvature is uniformly bounded below by a positive number from Theorems 1 and 2. Taking the infimum, and testing an integer mean with variance within one of \(V_{\max}\), proves (5). Finally the second difference of \(b k^2/2\) is \(b\), giving the exact curvature criterion there.

### 5. Exact closure and precision–center arithmetic

Define the effective precision \(q=(\sum_{i=1}^nq_i^{-1})^{-1}\) and center \(c=\sum_i c_i\).

**Theorem 4 (exact Gaussian closure).** The sum \(S\) has a pure discrete Gaussian law if and only if the following expressions are integers and the indicated congruence classes are pairwise disjoint:
\[
 m_i=q_i/q\in\mathbb N,\qquad
 r_i=m_i(1/2-c_i)-(1/2-c)\in\mathbb Z,\qquad
 r_i+m_i\mathbb Z \ \ (1\le i\le n).
 \tag{9}
\]
In this case the law is \(D(q,c)\). In (9) the pairwise disjoint classes cover \(\mathbb Z\), since \(\sum_i1/m_i=1\). To test disjointness one can check \(r_i\not\equiv r_j\pmod{\gcd(m_i,m_j)}\) against every other factor.

To prove the theorem, any candidate Gaussian output has parameters \(q,c\) by comparing the quadratic and linear terms of the real log moment generating functions as \(\theta\to+\infty\). For a single \(D(q_i,c_i)\), the log moduli of its negative-real zeros from (6) form the grid \(q_i(\mathbb Z+1/2-c_i)\). There are no other zeros on the punctured plane, and each is simple: within a factor the grid has no repeated points and the locally convergent products have summable deviations from one. The integer shift contributes a monomial with no zeros on that plane. Products have no cancellation. Therefore output Gaussianity requires a disjoint partition of \(q(\mathbb Z+1/2-c)\) by the input grids. Dividing by \(q\) and translating gives (9). Each \(m_i\) is an integer because the difference of any two consecutive input-grid points lies in \(q\mathbb Z\). Conversely pairwise disjoint integer classes of reciprocal densities summing to one cover, as seen by counting their residues modulo the common least common multiple.

If the grids partition as required, regroup the normalized factors in (6) according to the sign of the logarithmic modulus of the associated zero. A positive value \(t\) gives the plus factor with odds \(e^{-t}\); a nonpositive \(t\) gives the minus factor with odds \(e^t\). The tie convention \(d\in[-1/2,1/2)\) assigns a possible zero at \(-1\) to the minus factors. Hence both generating functions have the same normalized factors and differ only by an integer monomial. Their linear log moment generating coefficients coincide by the definition of \(c\), so this monomial is one. This proves sufficiency.

For equal precisions \(q_i=q_0\), a convenient centered example uses \(c_i=(i-(n-1)/2)/n\) for \(i=0,\ldots,n-1\). It gives every residue modulo \(n\) in (9), so the sum is exactly \(D(q_0/n,0)\) and its curvature is \(q_0/n\) everywhere. With unequal precisions an example is \((q_i)=(2q,4q,4q)\) and \((c_i)=(1/4,1/8,-3/8)\), covering even integers and the two odd residues modulo four. The two-factor equal-precision condition reduces to the two centers differing by \(1/2\) modulo one.

In contrast, with all \(n\) centers aligned and precision \(q_0\to\infty\), the maximal tilted variance is \(n(1/4+O(e^{-q_0/2}))\). Indeed the Bernoulli factor corresponding to the nearer half-integer transition can have variance \(1/4\), and all other factors together have total variance \(O(e^{-q_0/2})\) by (6). The aligned case reaches the first variance at the same tilt for every summand. Thus the minimum curvature is asymptotic to \(4/n\) when both \(n,q_0\to\infty\). For equally spaced centers the exact result above is \(q_0/n\) at the same precisions. In particular the number and precision of the factors alone do not predict a uniform global curvature when center phases vary.

### 6. Relation to earlier results

The discrete Gaussian theta parameterization and exponential tilt are established. Szabłowski studies exact theta formulas, moments and an approximate two-distribution addition theorem. The Bernoulli representation used here is the classical Jacobi product, and Balázs and Bowen give it probabilistically through the charge of a product blocking measure in §7. The present variance analysis starts from this representation and concerns second differences of the actual lattice masses, with constants across all heterogeneous precision arrays. [Szabłowski](https://doi.org/10.1016/S0167-7152(00)00223-6) [Agostini–Amendola](https://doi.org/10.1137/18M1164937) [Balázs–Bowen, author text](https://arxiv.org/pdf/1606.00639v2)

De Angelis, Theorems 2–4 and §6, derives saddlepoint coefficient expansions and strict log-concavity for powers of one analytic function under prescribed positivity conditions. His neighboring-coefficient calculation anticipates the cancellation giving the leading \(1/V\) term. Here the tilted factors may all change, including under freezing, and the summable Bernoulli representation provides both the uniform second correction and the bounded- and low-variance regimes. The product form of the possible critical limits belongs to the classical theory of totally positive sequences. Edrei's bilateral generating-function theorem includes the products of linear factors and Poisson factors in (4). Our statement identifies the exact class realized by the discrete Gaussian arrays at matched integer means, with small- and large-variance asymptotics and a strictness proof for the critical curvature. [De Angelis](https://doi.org/10.1155/S0161171203205056) [Edrei](https://doi.org/10.1090/S0002-9947-1953-0053989-2)

The relationship between theta identities and exact covering systems is also classical. Cao studies matrix exact covers and rewrites products of theta series as sums of products. The one-grid closure test here asks when a finite product of normalized Laurent generators of probability laws is a *single* Gaussian generator, including the converse for arbitrary real input parameters. The criterion is an application of the simple zero grids in the Jacobi product. The two results do not require a comparison to a continuous Gaussian approximation. [Cao, Theorem 2.1](https://doi.org/10.1093/imrn/rnq253) [Author version](https://arxiv.org/abs/1005.5116)

All variance regimes above concern pure lattice Gaussians in one dimension. The independent-coordinate case follows coordinatewise. For nonseparable multivariate precisions the one-dimensional zero factorization is unavailable in this form. Appendix A records the earlier smooth curvature result with bounded precisions and bounded weight multipliers, which has different hypotheses and remains applicable in any fixed dimension.

### Appendix A. Bounded-precision saddlepoint interpolation in fixed dimension

Fix a dimension and let independent \(X_j\) on \(\mathbb Z^d\) have mass proportional to \(w_j(k)\exp[-(k-c_j)^TQ_j(k-c_j)/2]\), with \(aI\preceq Q_j\preceq bI\) and \(0< m\le w_j\le M\). The centers are arbitrary. Define \(\psi(\theta)=n^{-1}\sum_j\log\mathbb E e^{\theta^TX_j}\), \(V=\nabla^2\psi\), and \(\theta(y)=(\nabla\psi)^{-1}(y)\). For the exact smooth interpolation \(f_n\) from centered-tilt Fourier inversion,
\[
 \nabla_x^2[-\log f_n](x)
 =\frac1n V(\theta(x/n))^{-1}
  +\frac1{2n^2}\left.D_y^2\log\det V(\theta(y))\right|_{y=x/n}
  +O(n^{-3})
\tag{A.1}
\]
uniformly in \(x\) and in every heterogeneous array. In dimension one the second term is nonzero somewhere even for a single pure discrete Gaussian repeated \(n\) times.

**Proof.** Tilting shifts \(c_j\) by \(Q_j^{-1}\theta\). Integer translations put all shifted centers in a bounded unit cell and preserve the multiplier bounds. The translated probabilities of \(0,e_1,\ldots,e_d\) are bounded below, while every centered moment of fixed order is bounded above. Hence the covariance eigenvalues have uniform positive lower and finite upper bounds. The independent-copy characteristic-function formula and the same atoms give a uniform bound \(|\chi_j(\theta,t)|\le e^{-c\|t\|^2}\) on \([-\pi,\pi]^d\) for the centered tilted characteristic functions. Differentiating the tilted expectations shows that their first two \(\theta\)-derivatives are bounded by \(C\|t\|^2\): the constant and in-\(t\) linear terms vanish identically and their second \(t\)-derivatives are bounded by the uniform moments.

For a fixed sufficiently small \(t\), the log characteristic functions with branch at one have the Taylor expansion through degree three with a uniform \(O(\|t\|^4)\) remainder also in \(C^2_\theta\). This follows by first writing the mixed derivatives as expectations of polynomial centered factors of bounded degree, then Taylor expanding in \(t\), since \(\chi_j\) stays bounded away from zero near zero. Write \(\overline T_3(\theta)\) for the averaged third cumulant tensor. On \(\|z\|\le n^{1/12}\) this gives
\[
 \prod_j\chi_j(\theta,z/\sqrt n)
 =e^{-z^TVz/2}
 \Big[1-\frac{i\,\overline T_3[z,z,z]}{6\sqrt n}
       +O_{C^2_\theta}\!\big(n^{-1}(\|z\|^4+\|z\|^6)\big)\Big].
\]
Here the error after differentiation including the leading Gaussian is bounded by \(n^{-1}\) times a fixed polynomial in \(\|z\|\) times \(e^{-c'\|z\|^2}\). Indeed \(n^{-1/2}\|z\|^3\) is uniformly small on this ball and the second-order exponential remainder introduces its square. Outside this ball, the derivative bounds on individual factors and the uniform Gaussian characteristic bound control the undifferentiated, once differentiated and twice differentiated products by a fixed polynomial in \(\|z\|\) times \(e^{-c'\|z\|^2}\) after including their sums of \(n\) and \(n^2\) terms. The integrated outer tail and the tails of the reference Gaussian are smaller than any power of \(n^{-1}\).

Let \(A_n(\theta)=(2\pi)^{-d}\int_{[-\pi,\pi]^d}\prod_j\chi_j(\theta,t)dt\). The odd cubic term integrates to zero on the centered ball and this remains so after the derivatives. Therefore
\[
 \log A_n(\theta)=-\frac d2\log(2\pi n)-\tfrac12\log\det V(\theta)
                     +O_{C^2_\theta}(n^{-1}).
\tag{A.2}
\]
The logarithm is defined for all \(\theta\) at large \(n\), since (before taking logs) its determinant leading term has a uniform positive lower bound after multiplication by \(n^{d/2}\). Strict covariance bounds make the mean map a global smooth diffeomorphism, by the unique minimizer of the coercive function \(\psi(\theta)-y^T\theta\), and bound the first two derivatives of its inverse. Put \(f_n(x)=e^{-n\psi^*(x/n)}A_n(\theta(x/n))\). At lattice points it is the exact convolution probability: under that tilt the total mean is \(x\), and its centered Fourier integral is precisely the tilted mass at \(x\). Applying two \(x\)-derivatives to (A.2) proves (A.1).

In the repeated one-dimensional pure Gaussian, \(V(\theta)=\psi''(\theta)\) is periodic in \(\theta\) and nonconstant. Completing the square writes \(\psi(\theta)=\theta^2/(2q)+c\theta+\log Z(c+\theta/q)-\log Z(c)\). The normalizing lattice theta sum \(Z\) has nonzero first Fourier coefficient by Poisson summation and thus nonconstant logarithm. Its second derivative cannot be identically zero since it is periodic. Translation of \(\theta\) by \(q\) translates the mean \(y\) by one. Thus the nonconstant \(\log V(\theta(y))\) is periodic in \(y\), so its second derivative cannot vanish identically. \(\square\)

The earlier interpolation provided a uniform \(O(n^{-2})\) curvature error. This determines that correction and shows that it cannot simply be omitted for the natural Fourier interpolation. The claim specifies the curvature of this particular exact interpolation. Classical coefficient and saddlepoint expansions supply the univariate comparison. [De Angelis](https://doi.org/10.1155/S0161171203205056)


---

## Part III. Arithmetic resonance and exact aggregation

*Arithmetic resonance and exact phase design for discrete Gaussian convolution*

This part uses the univariate results of Part II, including its exact Gaussian closure criterion, as preceding results. Classical theta identities are explicitly attributed. All logarithms are natural.

### 1. Exact global curvature for two factors

Let independent $X_i\sim D(q_i,c_i)$, $i=1,2$, have masses proportional to $\exp[-q_i(j-c_i)^2/2]$ on $\mathbb Z$, where $q_i>0$. Define

$$s=q_1+q_2,\qquad a=q_2/s\in(0,1),\qquad q=q_1q_2/s=s a(1-a),\qquad t_0=(q_1c_1-q_2c_2)/s.$$

For $s>0$, put

$$Z_s(t)=\sum_{j\in\mathbb Z}\exp[-s(j-t)^2/2],\qquad
G_{s,a}(t)=q+2\log Z_s(t)-\log Z_s(t-a)-\log Z_s(t+a).\tag{B1}$$

Write $b(q_1,q_2;c_1,c_2)=\inf_{k\in\mathbb Z}\log[f(k)^2/(f(k-1)f(k+1))]$, where $f$ is the law of $X_1+X_2$.

**Theorem B1 (complete two-factor phase law).** The function $G_{s,a}$ is continuous, one-periodic, symmetric about both $0$ and $1/2$, and strictly decreasing on $[0,1/2]$. It is strictly positive everywhere. Moreover:

1. The exact lattice curvature at $k$ is $G_{s,a}(t_0+ka)$.
2. If $a$ is irrational, then $b=G_{s,a}(1/2)$, independently of both centers.
3. If $a=p/r$ in lowest terms, let $\delta=\operatorname{dist}(t_0-1/2,r^{-1}\mathbb Z)\in[0,1/(2r)]$. Then $b=G_{s,a}(1/2-\delta)$.
4. Consequently the optimal global curvature over all centers is
$$B(s,a):=\sup_{c_1,c_2}b=
\begin{cases}
G_{s,a}(1/2),&a\notin\mathbb Q,\\
G_{s,a}(1/2-1/(2r)),&a=p/r\text{ in lowest terms}.
\end{cases}\tag{B2}$$
In the rational case the optimizers are exactly those with $t_0-1/2\equiv1/(2r)\pmod{1/r}$. In particular, at $a=1/2$ they are exactly $c_1-c_2\equiv1/2\pmod 1$, and $B(s,1/2)=s/4$.

**Proof.** Completing the square in the convolution gives
$$f(k)=C\exp[-q(k-c_1-c_2)^2/2]Z_s(t_0+ka),\tag{B3}$$
where $C>0$ does not depend on $k$. This proves assertion 1 and the elementary periodicities.

For the strict monotonicity set $\rho=\exp(-2\pi^2/s)\in(0,1)$ and suppress this common nome in Jacobi theta notation. Poisson summation gives $Z_s(t)=\sqrt{2\pi/s}\,\theta_3(\pi t,\rho)$. The classical addition and square identities (DLMF 20.7.8, 20.7.2 and 20.7.4) imply
$$\frac{\theta_3(w+z)\theta_3(w-z)}{\theta_3(w)^2}
=\frac{\theta_3(z)^2+\theta_1(z)^2[\theta_1(w)/\theta_3(w)]^2}{\theta_3(0)^2}.\tag{B4}$$
For clarity, substitute
$\theta_4(w)^2=[\theta_4(0)^2\theta_3(w)^2+\theta_2(0)^2\theta_1(w)^2]/\theta_3(0)^2$
into the addition formula; the remaining coefficient simplifies by the last square identity. Thus no new theta identity is claimed.

On $0< w<\pi/2$, the quotient $\theta_1(w)/\theta_3(w)$ is strictly increasing and positive. Indeed the product formulas DLMF 20.5.1 and 20.5.3 express it as
$$2\rho^{1/4}\sin w\prod_{j\ge1}
\frac{1-2\rho^{2j}\cos(2w)+\rho^{4j}}
 {1+2\rho^{2j-1}\cos(2w)+\rho^{4j-2}}.$$
Every factor is positive and nondecreasing, and the sine factor is strictly increasing; the product converges locally uniformly and its ratio at two distinct points is at least the strictly larger ratio of the sine factors. With $z=\pi a$, $\theta_1(z)^2>0$. Equation (B4) therefore shows that the ratio $Z_s(t+a)Z_s(t-a)/Z_s(t)^2$ is strictly increasing for $0< t<1/2$. This proves strict decrease of $G$.

Its positivity also follows directly from strict discrete log-concavity of convolution. A fully elementary justification uses the adjacent $2\times2$ Toeplitz minor of the convolution: Cauchy--Binet writes it as a sum of products of $2\times2$ minors of the two Gaussian Toeplitz matrices. All those minors are strictly positive because, for ordered rows and columns, their diagonal-to-antidiagonal ratio is $\exp[q_i(\text{row gap})(\text{column gap})]>1$. Gaussian decay justifies passage from finite Cauchy--Binet sums to the convergent infinite sum. For any prescribed $t$ choose centers with $t_0=t$ and test $k=0$; this gives $G(t)>0$.

An irrational rotation has dense orbit on the circle, proving assertion 2. A rational rotation with reduced denominator $r$ has precisely the equally spaced orbit $t_0+r^{-1}\mathbb Z$ modulo one. Its point nearest to $1/2$ is at distance $\delta$. The symmetry and strict monotonicity now prove assertion 3. Maximizing the nearest-point distance gives assertion 4, including the complete equality condition. At $a=1/2$, $t_0=1/4$ modulo $1/2$ makes $Z_s(t_0+ka)$ constant, so (B3) gives the exact Gaussian and $B=s/4$. $\square$

### 2. A discontinuous optimal modulus and sharp low-temperature growth

**Theorem B2 (arithmetic jumps and their size).** For every fixed $s>0$, $B(s,a)$ is continuous at every irrational $a\in(0,1)$ and discontinuous at every rational $a=p/r\in(0,1)$. Its limit along irrational $a_j\to p/r$ is $G_{s,p/r}(1/2)$, strictly less than its value at $p/r$. The same continuity and jump statements hold when $s$ also varies continuously to a positive limit. For $s$ in a compact positive interval and $a$ in a compact subinterval of $(0,1)$, the excess of $B(s,p/r)$ over $G_{s,p/r}(1/2)$ is $O(r^{-2})$, uniformly.

For fixed irrational $a\in(0,1)$,
$$B(s,a)\longrightarrow\log4\qquad(s\to\infty).\tag{B5}$$
For fixed reduced rational $a=p/r\in(0,1)$,
$$B(s,p/r)=\frac{s}{2r}+O(e^{-\gamma_{p,r}s})\qquad(s\to\infty)\tag{B6}$$
for some $\gamma_{p,r}>0$. At $a=1/2$ the expression is exactly $s/4$, with zero error. Therefore an arbitrarily small precision perturbation from an optimally phased equal-precision pair can lower its global curvature from $s/4$ to a value tending to $\log4$ at low temperature. This concerns the infimum over the entire lattice; no discontinuity of any fixed finite set of masses is asserted.

**Proof.** The functions in (B1) are smooth jointly in $s>0,a\in(0,1),t\in\mathbb R$. Every sequence of distinct reduced rationals tending to an irrational has denominators tending to infinity. By (B2), its evaluation points approach $1/2$, proving continuity there. At a rational the evaluation point is strictly separated from $1/2$, so strict monotonicity proves a positive jump above the irrational limiting value. Symmetry gives $\partial_tG(1/2)=0$; a uniform bound on its second derivative on the specified compact parameter set gives the $O(r^{-2})$ jump bound.

For fixed $t$, if $t\notin1/2+\mathbb Z$ then
$$\log Z_s(t)=-\tfrac s2\operatorname{dist}(t,\mathbb Z)^2+O(e^{-\gamma_t s}),$$
whereas $\log Z_s(1/2)=-s/8+\log2+O(e^{-s})$. These follow by isolating the one or two nearest integers and bounding the remaining Gaussian series geometrically. At the irrational evaluation point $1/2$, symmetry gives
$G(1/2)=s a(1-a)+2\log Z_s(1/2)-2\log Z_s(1/2-a)$.
The quadratic terms cancel exactly and yield (B5).

For the rational optimum put $\delta=1/(2r)$ and $t=1/2-\delta$. None of $t,t-a,t+a$ is a half-integer. Indeed $0<\delta<1/2$, while $t\pm a=1/2+(-1\pm2p)/(2r)$ and equality to a half-integer would require an odd integer to equal a multiple of $2r$. Moreover $\delta<\min(a,1-a)$. The nearest-integer squared distances satisfy
$$a(1-a)-\operatorname{dist}(t,\mathbb Z)^2+
\tfrac12\{\operatorname{dist}(t-a,\mathbb Z)^2+\operatorname{dist}(t+a,\mathbb Z)^2\}=\delta.$$
This is verified by using $\operatorname{dist}(t,\mathbb Z)=1/2-\delta$ and the signed distances $1/2-a-\delta$ and $-1/2+a-\delta$ for $t-a$ and $t+a$, respectively. Both signed distances lie in $(-1/2,1/2)$. Substitution in (B1) proves (B6). $\square$

### 3. Arbitrarily many factors: the curvature ceiling and rigidity

**Theorem B3 (optimal precision ceiling).** For a finite convolution of arbitrary one-dimensional discrete Gaussians, set $q=(\sum_iq_i^{-1})^{-1}$ and $c=\sum_i c_i$. Its global lattice curvature satisfies $0< b\le q$. Equality $b=q$ holds if and only if the convolution itself is exactly $D(q,c)$. Equivalently, the arithmetic-grid partition criterion of the earlier univariate Theorem 4 holds. Thus exact-cover phase designs are precisely the maximizers of the continuous effective-precision ceiling, and failure of that criterion implies a strict loss.

**Proof of the ceiling and equality statement.** Completing the square subject to $\sum_ix_i=k$ gives
$$f(k)=C e^{-q(k-c)^2/2}H_k,$$
where $H_k$ is the theta sum of a fixed positive-definite form on the rank $n-1$ fiber lattice, shifted by a point depending affinely on $k$. This theta sum is a positive continuous function on a compact torus, hence $0< m\le H_k\le M<\infty$. If $h_k=\log H_k$, then
$$\mathcal C(k)=q+2h_k-h_{k-1}-h_{k+1}.$$
If $b>q$, summing the uniformly positive second difference forces a bounded sequence to have quadratic growth, a contradiction. If $b=q$, $h$ is a bounded concave sequence on the whole integer line and must be constant (its consecutive slopes are nonincreasing; any nonzero slope causes an unbounded tail). Thus $f=D(q,c)$. Conversely that Gaussian has constant curvature $q$. The positive lower bound $b>0$ follows from compactness and strict log-concavity on the full phase torus: each torus phase is realized by changing the input centers, and Cauchy--Binet gives strict positivity of the resulting convolution, as in Theorem B1. The fiber-theta function and its three neighboring evaluations vary continuously on that compact torus. $\square$

### 4. Exact aggregation and its irreducible noise concentration

The earlier exact-cover theorem gives, for every $q>0$ and integer $n\ge1$,
$$\sum_{j=0}^{n-1}D\left(nq,\frac{j-(n-1)/2}{n}\right)\ \stackrel{d}=\ D(q,0),\tag{B7}$$
with independent summands. Identity (B7) is recorded as an application of the already-proved closure result, not counted again as a new theorem. It provides exact integer-valued aggregation for a fixed known participant set without a high-temperature approximation. It does not solve sampling, clipping, communication, or adversarial dropout issues in an end-to-end private protocol.

**Theorem B4 (sharp irreducible individual variance).** Fix $q>0$. Among all finite exact decompositions of $D(q,0)$ into independent discrete Gaussian factors, allowing the number and parameters of the factors to vary,
$$\inf\max_i\operatorname{Var}(X_i)=v_q:=\frac{e^{q/2}}{(1+e^{q/2})^2}>0.\tag{B8}$$
Every finite decomposition has maximum variance strictly greater than $v_q$; the equally spaced designs (B7) converge to this infimum as $n\to\infty$. Thus an exact fixed nondegenerate discrete Gaussian cannot be synthesized by an infinitesimal triangular array of such Gaussian factors.

**Proof.** In the normalized Jacobi product, a negative-real zero of log modulus $t$ contributes the variance $v(t)=e^t/(1+e^t)^2$ of its signed Bernoulli factor. For $D(q,0)$ the zero grid is $q(\mathbb Z+1/2)$, whose closest two zeros have $t=\pm q/2$. Exact closure partitions this zero grid into the disjoint input grids. At least one input contains a closest zero, so its variance is at least $v_q$. Each input contains infinitely many other zeros, each with strictly positive variance, making the inequality strict for a finite decomposition. In design (B7), the grids are the residue classes of this grid modulo $nq$. Each input contains at most one of the finitely many near-zero points; the other points lie at distances at least $nq/2$ apart from a possible central one. More explicitly any class has a nearest representative $t\in[-nq/2,nq/2]$, with $|t|\ge q/2$, and its remaining variance is at most $2e^{-nq/2}/(1-e^{-nq})$. Since $v(t)\le v_q$, the maximum variance is at most $v_q+2e^{-nq/2}/(1-e^{-nq})$. This proves (B8) and the convergence. $\square$

For the infinitesimal-array statement, a variance lower bound alone would not suffice. The factor containing the zero at $q/2$ contains an independent Bernoulli component with parameter $p=(1+e^{q/2})^{-1}$. Its maximal atom is therefore at most $1-p$, because convolution cannot increase the maximal atom of this component. Any interval of length strictly less than one contains at most one integer. Even after arbitrary deterministic centering, this factor has probability at least $p$ outside such an interval. This rules out an infinitesimal triangular array in probability, not merely in variance.

**Theorem B5 (dropout obstruction within the Gaussian-factor class).** Suppose $n\ge3$, all $X_i$ are nondegenerate discrete Gaussians, and the full sum is a discrete Gaussian. There is at most one index $i$ for which the sum with $X_i$ removed is also a discrete Gaussian. Consequently exact Gaussianity of both the full sum and every single-dropout sum is impossible for $n\ge3$.

**Proof.** If the full sum and the complementary sum are Gaussian, apply the two-factor exact closure criterion to $X_i$ and its complement. The two integer moduli $m_1,m_2\ge2$ satisfy $1/m_1+1/m_2=1$, hence both equal two. Therefore $1/q_i=\frac12\sum_j1/q_j$. Two distinct removable indices would already exhaust this positive sum, contradicting the positive precision reciprocals of the other $n-2$ factors. The conclusion concerns exact Gaussianity and independent Gaussian factors; it is not an impossibility result for approximate privacy, interactive protocols, or other noise laws. $\square$

### Sources and dependence on Part II

- NIST DLMF, §§20.5 and 20.7, especially E1/E3 and E2/E4/E8: the classical product and addition identities used in B1.
- Part II: signed-Bernoulli representation and exact Gaussian closure via disjoint zero grids. Their complete proofs are included there, and they are not additional contributions of the present part.
- Kairouz, Liu and Steinke, ICML 2021, PMLR 139, 5201--5212, *The Distributed Discrete Gaussian Mechanism for Federated Learning with Secure Aggregation*, https://proceedings.mlr.press/v139/kairouz21a.html and its supplement: a primary operational comparison for approximate centered discrete-Gaussian aggregation. B7 changes the local center design and requires a fixed participant set; B4--B5 give precise restrictions rather than claiming an end-to-end replacement.

The new mathematical contributions in this note are the complete finite-temperature two-factor phase optimization, its rational/irrational discontinuity and denominator-dependent low-temperature law, the global-curvature rigidity interpretation, and the sharp individual-variance and dropout restrictions for exact Gaussian aggregation. No unrestricted priority claim is made beyond the stated source comparisons.


---

## Part IV. Fixed-variance central-curvature envelopes

*Exact central-curvature envelopes for symmetric discrete-Gaussian limits*


### 1. Scope and relation to Part II

Part II establishes uniform large-variance and small-variance expansions for the actual lattice curvature of arbitrary heterogeneous univariate discrete-Gaussian convolutions. It also characterized the possible bounded-variance limits as signed Bernoulli–Poisson sums. The present note does not count those results as new.

The new result below determines, at every positive variance, the exact lower and upper central-curvature envelopes within the symmetric class defined in (2.2). Both envelopes remain sharp if the competitors are restricted to finite convolutions of pure discrete Gaussians with exactly that variance. The lower extremizer changes whenever the variance crosses a half-integer. The upper extremizer is the symmetric Skellam law. A separate elementary lemma gives the exact lower envelope for all integer-mean discrete-Gaussian convolutions, without symmetry, when the variance is at most one half.

The result does not determine the optimal finite-variance envelope of nonsymmetric signed Bernoulli–Poisson laws. In particular, the unproved inequality C >= log(1+1/V) for all such laws is not used below.

### 2. The symmetric class

For u in [0,1/2], let Y_u have probabilities

\[
 \Pr(Y_u=-1)=\Pr(Y_u=1)=u/2,\qquad \Pr(Y_u=0)=1-u.
 \tag{2.1}
\]

It has mean zero and variance u. Equivalently, Y_u = B-B' for independent Bernoulli variables of the same parameter p in [0,1/2], with u=2p(1-p).

Let

\[
 T=P_+-P_-+\sum_{j\ge1}Y_{u_j},\qquad
 P_+,P_-\stackrel{\mathrm{ind}}\sim\operatorname{Poi}(\lambda/2),
 \tag{2.2}
\]

with all terms independent, lambda >= 0, 0 <= u_j <= 1/2, and sum_j u_j < infinity. The sum is almost surely finite after its zero terms are removed: the expected number of nonzero Y variables is sum_j u_j. Its variance is

\[
 V=\lambda+\sum_j u_j.
 \tag{2.3}
\]

For V>0 the masses g_0 and g_1=g_{-1} are positive. Define the central curvature

\[
 C(T)=\log\frac{g_0^2}{g_{-1}g_1}=2\log\frac{g_0}{g_1}.
 \tag{2.4}
\]

Write I_j(v) for the modified Bessel function, here defined by the real integral

\[
 I_j(v)=\frac1\pi\int_0^\pi e^{v\cos t}\cos(jt)\,dt.
 \tag{2.5}
\]

### 3. Complete envelope theorem

**Theorem 3.1.** Fix V>0 and put

\[
 m=\lfloor2V\rfloor,\qquad r=V-m/2\in[0,1/2).
 \tag{3.1}
\]

Every T of the form (2.2) with variance V satisfies

\[
 2\log\!\left(
 \frac{(m+1-r)(m+2)}{m(m+2)+r(1-m)}
 \right)
 \ \le C(T)\le\
 2\log\frac{I_0(V)}{I_1(V)}.
 \tag{3.2}
\]

For m=0, necessarily r=V>0, so the lower expression is well-defined and equals 2 log(2(1-V)/V).

The lower bound is attained exactly by

\[
 T_*\ \stackrel{d}=\ \operatorname{Bin}(2m,1/2)-m+Y_r,
 \tag{3.3}
\]

with the last summand omitted when r=0. More precisely, in the representation (2.2) equality holds precisely when lambda=0 and the nonzero u_j consist of m copies of 1/2 and, if r>0, one copy of r.

The upper bound is attained exactly by the symmetric Skellam law

\[
 T^*=P_+-P_-,\qquad P_+,P_-\sim\operatorname{Poi}(V/2).
 \tag{3.4}
\]

The lower-bound formula agrees from the two sides at V=m/2, so there is no ambiguity at the half-integers.

#### 3.1 Fourier comparison lemma

Let x(t)=1-cos t, for 0<=t<=pi. By independence the characteristic function of T is

\[
 H(x(t))=e^{-\lambda x(t)}\prod_j(1-u_jx(t)).
 \tag{3.5}
\]

The infinite product converges uniformly on [0,2], by summability of u_j. It is nonnegative on the whole interval and strictly positive on [0,2). Fourier inversion gives

\[
 \frac{g_1}{g_0}
 =1-\mathbb E_H[x],
 \tag{3.6}
\]

where E_H is expectation under the probability measure on [0,pi] with density proportional to H(x(t)) with respect to dt. The ratio is strictly between zero and one: H(1-cos t) is a strictly increasing function of cos t when V>0, and the unweighted integral of cos t is zero. The strict covariance identity for two independent copies proves positivity; cos t<1 almost everywhere proves that the ratio is below one.

If two admissible functions H_1,H_2 obey H_2/H_1 nondecreasing in x, then

\[
 \mathbb E_{H_2}[x]\ge\mathbb E_{H_1}[x],\qquad
 C(H_2)\ge C(H_1).
 \tag{3.7}
\]

Indeed, with R=H_2/H_1, the difference of expectations has the sign of Cov_{H_1}(x,R(x)); for independent X,X' this covariance is one half of E[(X-X')(R(X)-R(X'))], which is nonnegative. It is positive if R is strictly increasing on an interior subinterval. Possible zeros at x=2 affect a measure-zero endpoint and can also be handled by truncation before passing to the limit.

#### 3.2 The upper envelope

Compare H with H^*(x)=exp(-Vx). For 0< x<2,

\[
 \frac{d}{dx}\log\frac{H^*(x)}{H(x)}
 =\sum_j\left(\frac{u_j}{1-u_jx}-u_j\right)
 =\sum_j\frac{u_j^2x}{1-u_jx}\ge0.
 \tag{3.8}
\]

The sums and differentiation are valid locally uniformly away from x=2, because sum_j u_j< infinity and u_j<=1/2. If any u_j>0, the derivative is strictly positive. The Fourier comparison lemma proves C(H)<=C(H^*), with equality if and only if all u_j vanish. The latter case has lambda=V. Its masses are exp(-V) I_j(V), yielding the upper bound and equality statement.

#### 3.3 Concentrating the pair variances gives the lower envelope

First take finitely many u_j and lambda=0. Consider two coordinates a,b in [0,1/2], with s=a+b. Replace them by the most unequal pair permitted by the interval:

\[
 (a',b')=
 \begin{cases}(s,0),&s\le1/2,\\(1/2,s-1/2),&s>1/2.
 \end{cases}
 \tag{3.9}
\]

Then a'b'<=ab, with equality only if the original pair was already extremal up to permutation. The ratio of the old product to the new product is

\[
 R(x)=\frac{1-sx+abx^2}{1-sx+a'b'x^2}
 =1+\frac{(ab-a'b')x^2}{1-sx+a'b'x^2}.
 \tag{3.10}
\]

For 0< x<2 its derivative is

\[
 R'(x)=\frac{(ab-a'b')x(2-sx)}{(1-sx+a'b'x^2)^2}\ge0,
 \tag{3.11}
\]

since s<=1. Unless the pair was already extremal, the derivative is positive in the interior. Other factors cancel from the ratio. Thus concentrating two pair variances weakly decreases C, and decreases it strictly for a nontrivial change.

Repeat (3.9) until at most one coordinate lies strictly between zero and one half. Each nontrivial step puts at least one of the selected coordinates on the boundary, so the finite procedure terminates. The variance constraint forces the terminal configuration to be m copies of 1/2 and the remainder r. Therefore C(T)>=C(T_*).

For a countable sequence and a Poisson part, truncate at N and replace the omitted variance lambda+sum_{j>N}u_j by L_N equal coordinates, with L_N increasing sufficiently fast. All finite approximations have variance exactly V, and their characteristic functions converge uniformly to (3.5): the retained infinite product converges uniformly and (1-a_N x/L_N)^{L_N} converges uniformly to exp(-lambda x), where a_N tends to lambda. The three central masses converge by Fourier inversion, and g_1>0. The finite lower bound therefore passes to the limit.

For strictness, if lambda=0 and the vector is not concentrated, it contains two coordinates strictly between zero and one half, so (3.9) gives a strict reduction while retaining variance. If lambda>0, choose 0< a< min(lambda,1/2) and replace a portion exp(-ax) by a single factor 1-ax. The ratio exp(-ax)/(1-ax) has strictly positive logarithmic derivative a^2x/(1-ax). The original law has strictly larger curvature than the modified law, which itself satisfies the non-strict lower bound. Thus equality is possible only in the stated finite concentrated configuration.

Finally let b_j=4^{-m} binom(2m,m+j), with b_j=0 outside its support. Then

\[
 \frac{g_0}{b_0}=1-\frac{r}{m+1},\qquad
 \frac{g_1}{b_0}=\frac{m}{m+1}+
    \frac{r(1-m)}{(m+1)(m+2)}.
 \tag{3.12}
\]

For m=0 these identities mean b_0=1,b_1=b_2=0 and remain valid. Their ratio proves the lower formula in (3.2). This completes the proof.

### 4. Application to symmetric discrete-Gaussian convolutions

Write D(q,c) for the pure discrete Gaussian on the integers with mass proportional to exp(-q(j-c)^2/2). The classical Jacobi product in Part II, Section 2, equation (6) represents a centered D(q,c), up to an integer translation, as a countable signed Bernoulli sum with summable parameters at most one half.

**Lemma 4.1.** If a finite convolution of these discrete Gaussians is symmetric about an integer k, its centered law S-k has a representation (2.2) with lambda=0.

**Proof.** The normalized Laurent generating function is a convergent product of the Jacobi linear factors times an integer monomial. A positive-sign Bernoulli factor with parameter p<1/2 has one negative-real zero outside the unit circle, at -(1-p)/p; a negative-sign factor has the reciprocal zero -p/(1-p). Symmetry about k gives F(z)=z^{2k}F(1/z), hence zeros away from -1 occur in reciprocal pairs with the same multiplicities. Pairing these factors gives B_p-B'_p, hence Y_{2p(1-p)}. The normalized products converge absolutely locally away from zero, and pairing does not change them. A fair Bernoulli factor contributes a zero at -1 and has center plus or minus one half. The number of fair factors is finite; it must be even, since the other paired factors have integer center and the total center is the integer k. Pairing fair factors, with an integer translation where necessary, gives Y_{1/2}. The remaining monomial is fixed by the mean and disappears after subtracting k. There is no Poisson factor because the original Jacobi products consist entirely of these linear factors. All pair variances are summable, as are the original Bernoulli probabilities. QED.

The same argument applies after exponential tilting whenever that matched-mean tilted law is symmetric. It does not assert symmetry for an arbitrary tilt or an arbitrary convolution.

By Lemma 4.1 every such symmetric convolution satisfies (3.2). Both inequalities are strict for each finite convolution of nondegenerate discrete Gaussians. For the upper bound, at least one u_j>0. For the lower bound, a finite-support extremizer cannot equal a full-support Gaussian convolution, and the factor representation contains infinitely many interior positive pair variances.

#### 4.1 Sharpness with variance fixed exactly, including half-integer endpoints

**Lemma 4.2.** Fix u in (0,1/2]. There are q_l tending to infinity and centers c_l in [0,1/2] such that, for independent X_l,X'_l distributed as D(q_l,c_l),

\[
 \operatorname{Var}(X_l-X'_l)=u\quad\hbox{for every l},\qquad
 X_l-X'_l\longrightarrow Y_u
 \quad\hbox{in total variation}.
 \tag{4.1}
\]

**Proof.** The variance of D(q,c) is continuous in c. At c=0 it tends to zero as q tends to infinity. At c=1/2 the law is symmetric about one half and has strictly positive mass at points farther than one half from that center, so its variance is strictly greater than 1/4 for every finite q. For all sufficiently large q the intermediate value theorem supplies c(q) in [0,1/2] with variance u/2. This includes u=1/2: it uses a center slightly below one half rather than ignoring the nonzero tails at the half-integer center.

Uniformly for c in [0,1/2], the total probability and every fixed moment of the mass outside {0,1} are O(exp(-q/2)), by comparison of the Gaussian tail with its mass at zero. The ratio of the mass at one to the mass at zero is exp(-q(1/2-c))<=1. Consequently every subsequential limit is Bernoulli(p), p<=1/2, and has p(1-p)=u/2. This fixes p uniquely as (1-sqrt(1-2u))/2. Thus the whole chosen family converges in total variation to Bernoulli(p), and the independent differences converge to Y_u. The variance constraint holds exactly at each step by construction. QED.

For the lower envelope, apply Lemma 4.2 independently to m pair variances 1/2 and, when nonzero, the remainder r. Every approximating Gaussian convolution has exactly total variance V, is symmetric with integer mean zero, and converges to (3.3). Its curvature converges to the lower bound.

For the upper envelope, take N sufficiently large that u_N=V/N<=1/2. Approximate N independent copies of Y_{u_N} by the Gaussian pairs in Lemma 4.2, choosing their precision so large that the total-variation error of the entire convolution is at most 1/N. Every approximating convolution still has variance exactly V. The characteristic function of the intermediate finite paired-Bernoulli law is

\[
 (1-(V/N)(1-\cos t))^N
 \longrightarrow \exp[-V(1-\cos t)]
 \tag{4.2}
\]

uniformly in t. The three masses converge to the symmetric Skellam masses, proving sharpness of the upper envelope within the finite discrete-Gaussian class. Both boundaries are supremum/infimum limits in that class, not falsely claimed to be achieved by a finite positive-temperature Gaussian convolution.

### 5. Nonsymmetric low-variance envelope

**Proposition 5.1.** Let X be any integer-valued law with integer mean k and variance 0< V<1. If its three masses at k-1,k,k+1 are positive, then

\[
 C_X(k)\ge 2\log\frac{2(1-V)}{V}.
 \tag{5.1}
\]

Equality holds precisely for the symmetric three-point law with masses (V/2,1-V,V/2) at k-1,k,k+1.

**Proof.** Translate k to zero. Since j^2>=1 for nonzero integers,

\[
 p_0\ge1-V,\qquad p_{-1}+p_1\le V,\qquad
 p_{-1}p_1\le V^2/4.
 \tag{5.2}
\]

For V<1, substituting these bounds into p_0^2/(p_{-1}p_1) proves (5.1). Equality in all steps requires that all off-zero mass lie at +/-1 and that those two masses agree; conversely that law gives equality. QED.

When 0< V<=1/2 the equality law is Y_V, which is a signed Bernoulli sum and, by Lemma 4.2, is approached by a fixed-variance pair of discrete Gaussians. Hence (5.1) is the exact lower envelope for all discrete-Gaussian convolutions at a matched integer tilt in that variance range, without a symmetry assumption on the competitors. The endpoint V=1/2 follows directly from the same proof, not merely by an asymptotic argument. For V>1/2 this elementary lower bound is not claimed to be sharp in the Pólya-frequency class.

### 6. Verification and novelty boundary

The companion script `check_curvature.py` performs exact rational finite convolutions for the lower formula and pair-concentration monotonicity; it also compares rational paired-Bernoulli examples with a high-precision Bessel upper bound and diagnoses fixed-variance Gaussian realization. Finite numerical work is only a check of the formulas, not the proof of the universal statements.

The Jacobi product, the signed Bernoulli representation, the Skellam law, elementary majorization moves, and monotone-likelihood-ratio comparison are classical tools and are not claimed as new. The precise conclusion is the sharp ratio-of-neighboring-masses envelope (3.2), its equality cases and exact-variance Gaussian attainability, together with (5.1) as a complete small-variance lower envelope.

The comparison with existing literature is limited to the sources
identified here. Whether an equivalent sharp central-ratio theorem has
already been published remains unresolved. Kanter's Bessel-function
concentration bounds compare probabilities of sets, and their possible
overlap with the neighboring-ratio optimization in (3.2) has not been
excluded. The theorem-level comparison with Mattner--Roos is given in
the reading guide to Parts I--VI. No unconditional priority claim is made.

The general nonsymmetric conjectures C>=log(1+1/V), and C<=2log(I_0(V)/I_1(V)), passed exploratory finite tests but have not been proved here; they are excluded from the results.


---

## Part V. Sublattice mixing and the critical midpoint window

*Sublattice mixing and a sharp multivariate curvature transition*

This part uses the original five-dimensional Gaussian and proves results in a joint temperature/order regime. It retains the original finite-parameter statements, whose scope is distinct from the joint limit below.

### 1. Joint temperature and convolution-order limits

Part I proves failure for the fixed five-dimensional form
when `beta >= 16 n`, and computes a fixed-order low-temperature defect.
Those statements do not determine the behavior when the convolution order
itself grows exponentially in inverse temperature. Part II's
one-dimensional result controls arbitrary precision arrays by their tilted
variance. The present results exhibit a specifically multivariate
obstruction: a nontrivial finite quotient of the lattice retains a local
oscillation even when covariance diverges in every direction and the usual
weak central limit theorem holds.

We prove two results.

1. A finite-quotient local-limit statement identifies the entire limiting
   total-variation error of a low-temperature lattice sum: it is the
   distance between a continuous-time random walk on the quotient and its
   uniform law. The proof is supplied; the general Fourier/finite-group
   mechanism should be compared to existing nearly periodic triangular
   array local-limit theory before any priority claim.
2. For the original Gaussian, a concrete actual-mass midpoint curvature has
   the sharp critical asymptotic `n C -> 9 - 4 exp(-s)` when
   `5 n exp(-beta/4) - log n -> s`. Thus its sign changes at a logarithmic,
   rather than linear, inverse-temperature scale. The positive sign only
   certifies this particular midpoint inequality, not global convex
   extensibility.

All logarithms are natural. For a mass function f on Z^d and an integer
direction u, put

\[
 C_f(k;u)=\log\frac{f(k)^2}{f(k-u)f(k+u)}.
\tag{1.1}
\]

Negative C excludes every convex extension of -log f.

### 2. A finite-quotient local-limit theorem

Let nu_t, t>0, be probability distributions on Z^d. Suppose there are a
probability distribution nu_0 and a signed measure nu_1, both with finite
exponentially weighted total variation for some a>0, such that

\[
 \sum_x e^{a\|x\|}\,
 |\nu_t(x)-\nu_0(x)-t\nu_1(x)|=o(t).
\tag{2.1}
\]

Suppose the covariance Sigma_0 of nu_0 is positive definite, and the lattice
L generated by differences of points in its support has finite index m in
Z^d. Fix a support point b, so supp(nu_0) is contained in b+L. Write
G=Z^d/L. For g != 0 define

\[
 q_g=\sum_{x-b\equiv g\pmod L}\nu_1(x)\geq0.
\tag{2.2}
\]

The inequality follows from positivity of nu_t and zero ground mass off
b+L. Set q_0=-sum_{g != 0}q_g. Let pi_lambda be the compound-Poisson law on
G with Fourier transform

\[
 \widehat\pi_\lambda(\chi)
   =\exp\!\left[\lambda\sum_{g\ne0}q_g(\chi(g)-1)\right].
\tag{2.3}
\]

It is the distribution at time lambda of the finite-group random walk
started at zero with rates q_g. Let g_n be the probability distribution on
Z^d proportional to

\[
 \exp\left[-\frac1{2n}(x-n\mu_0)^T
                         \Sigma_0^{-1}(x-n\mu_0)\right],
\tag{2.4}
\]

where mu_0 is the mean of nu_0. Its conditional law on a residue class is
well-defined because (2.4) is positive everywhere. Define h_n by first
choosing a residue g with law pi_lambda, and then drawing from g_n
conditioned on x-nb == g modulo L.

**Theorem 2.1 (finite-quotient local limit and exact TV defect).** If
t_n -> 0 and n t_n -> lambda in (0,infinity), then

\[
 \|\nu_{t_n}^{*n}-h_n\|_{\rm TV}\longrightarrow0,
\qquad
 \|\nu_{t_n}^{*n}-g_n\|_{\rm TV}
       \longrightarrow\|\pi_\lambda-U_G\|_{\rm TV}.
\tag{2.5}
\]

If m>1 and the nonzero-rate jumps generate G, the convolutions fail
log-concave extensibility for all sufficiently large n. Their covariance
is nevertheless n(Sigma_0+o(1)), and their centered, n^{-1/2}-rescaled laws
converge weakly to the nondegenerate Gaussian N(0,Sigma_0).

#### Proof

Let phi_t be the characteristic function on the torus R^d/(2pi Z^d).
The points xi with |phi_0(xi)|=1 are exactly the m characters of G,
represented on this torus. Indeed, equality in the triangle inequality
requires all support phases to agree, which is exactly the annihilator of
the support-difference lattice L. At such a point,

\[
 \phi_0(\xi)=e^{i\xi\cdot b},\qquad
 e^{-i\xi\cdot b}\phi_t(\xi)
  =1+t A_\xi+o(t),
\quad
 A_\xi=\sum_{g\ne0}q_g(e^{i\xi\cdot g}-1).
\tag{2.6}
\]

Equation (2.1) implies these expansions together with every fixed number
of derivatives. It also bounds exponential moments uniformly for small t.
Off fixed disjoint neighborhoods of the m points, compactness gives
|phi_t| <= rho<1. Within a sufficiently small neighborhood, the ground
characteristic function has a positive-definite quadratic modulus loss.
Consequently, for z in that neighborhood,

\[
 |\phi_t(\xi+z)|\leq 1-c\|z\|^2+Ct,
\qquad
 |\phi_t(\xi+z)|^n\leq e^{Cnt}e^{-cn\|z\|^2}.
\tag{2.7}
\]

The second inequality uses 1+w<=exp(w); constants can be reduced by
shrinking the neighborhood. Since nt remains bounded, (2.7) is an
integrable Gaussian majorant after z=u/sqrt(n). Expansion at each xi gives

\[
 e^{-in\mu_0\cdot u/\sqrt n}
 e^{-in\xi\cdot b}\phi_{t_n}(\xi+u/\sqrt n)^n
 \longrightarrow e^{\lambda A_\xi}
                  e^{-u^T\Sigma_0u/2}.
\tag{2.8}
\]

Terms involving the derivative of the order-t perturbation are
O(sqrt(n)t)=o(1); the nth power of the remainder in (2.1) contributes
n o(t)=o(1). Dominated Fourier inversion therefore yields, uniformly for
bounded (k-n mu_0)/sqrt(n),

\[
 n^{d/2}\nu_{t_n}^{*n}(k)
 =\gamma_{\Sigma_0}\!\left(\frac{k-n\mu_0}{\sqrt n}\right)
    \sum_{\xi\in\widehat G}
       e^{-i\xi\cdot(k-nb)}e^{\lambda A_\xi}+o(1)
 =m\pi_\lambda([k-nb])\,
   \gamma_{\Sigma_0}\!\left(\frac{k-n\mu_0}{\sqrt n}\right)+o(1).
\tag{2.9}
\]

Here gamma is the continuous Gaussian density. The local statement is
uniform because the Fourier error is controlled in L1 and the remaining
factor has modulus one. Gaussian Riemann sums on each coset give
g_n(x-nb == g)->1/m and the corresponding local approximation for g_n.
Thus (2.9) proves convergence in total variation on every fixed ball of
radius R sqrt(n). The means of the sums differ from n mu_0 by O(nt)=O(1),
and the covariance is n(Sigma_0+O(t)+o(t)); Chebyshev gives a uniform
O(R^{-2}) tail bound. The analogous Gaussian tail is smaller. Letting
R increase proves the first assertion in (2.5).

The laws h_n and g_n have identical conditional distributions inside each
coset, so their total-variation distance is exactly the distance between
their coset weights. Those weights tend to pi_lambda and U_G. The
triangle inequality proves the second assertion in (2.5).

Every nontrivial Fourier coefficient in (2.3) is nonzero at finite
lambda. Hence pi_lambda is not uniform when m>1. The generating-jumps
assumption makes it strictly positive: any residue can be reached by some
finite list of positive-rate jumps, an event of positive compound-Poisson
probability. If all coordinate cyclic second differences of log pi were
nonnegative, their sums around each finite cycle would be zero, forcing
log pi constant on each coordinate orbit, hence on G. Thus some residue g
and coordinate direction e_j have

\[
 2\log\pi_\lambda(g)-\log\pi_\lambda(g-e_j)
       -\log\pi_\lambda(g+e_j)<0.
\tag{2.10}
\]

Choose k_n in that coset within a fixed distance of n mu_0, possible using
a fixed set of coset representatives. The three Gaussian envelopes in
(2.9) have ratio tending to one. Their actual midpoint ratio therefore
tends to the exponential of (2.10), which is strictly below one. Finally,
uniform exponential moments imply the triangular-array Lindeberg
condition, or directly the characteristic-function expansion at zero;
this proves the weak central limit theorem. Square-root scaling does not
resolve the finite quotient and so does not contradict (2.10). QED.

**Scope.** This theorem is an elementary finite-group specialization of
the established nearly periodic local-limit mechanism. The general
Fourier mechanism is part of prior local-limit theory; the contribution
studied here is its application to the exact five-dimensional Gaussian
family and the curvature crossover below.

### 3. The original five-dimensional Gaussian

Use the exact form and center from Part I:

\[
 Q=\begin{pmatrix}
1&1/2&1/2&1/2&-1\\
1/2&1&1/2&1/2&-1\\
1/2&1/2&1&1/2&-1\\
1/2&1/2&1/2&1&-1\\
-1&-1&-1&-1&7/4
\end{pmatrix},\qquad c=(1,1,1,1,1)^T/3.
\tag{3.1}
\]

Let p_beta(x) be proportional to exp[-beta Q[x-c]], and put
t=exp(-beta/4). The original Lemma 3.3 gives the following self-contained
description. Affine barycentric coordinates lambda in R^6 satisfy
sum lambda_i=1 and lie either all in Z or all in Z+1/2. The map to x is
x_i=lambda_i+lambda_5 for 1<=i<=4 and x_5=2lambda_5. The reduced energy is

\[
 E(x)=Q[x-c]-5/12=\tfrac12(\sum_{i=0}^5\lambda_i^2-1).
\tag{3.2}
\]

There are six ground states, the coordinate unit vectors in lambda, with
even x_5. The next shell has fifteen points, consisting of four +1/2 and
two -1/2 barycentric coordinates. Their energy is 1/4 and x_5 is odd.
Every other integer-barycentric point has energy at least 1, while every
other half-integer-barycentric point has energy at least 5/4. Moreover
integer energies are integers and half-integer energies belong to
1/4+Z_{≥0}. All weighted moment bounds needed below follow from (3.2)
and Gaussian summability, with beta bounded below by any fixed positive
number.

The lattice generated by ground-state differences is
L={x:x_5 is even}; it has index two. Its covariance is exactly

\[
 \Sigma_0=Q^{-1}/12.
\tag{3.3}
\]

For example, with B=[e_1,e_2,e_3,e_4,(1,1,1,1,2)^T],
Q=B^{-T}(I+J)B^{-1}/2. Uniform ground covariance is
B(6I-J)B^T/36=Q^{-1}/12. The odd jump rate in Theorem 2.1 is 15/6=5/2.

**Corollary 3.1 (full Gaussian approximation defect).** If beta_n ->
infinity and n exp(-beta_n/4)->lambda in (0,infinity), then, for the
discrete Gaussian g_n with precision 12Q/n and center nc,

\[
 \|p_{\beta_n}^{*n}-g_n\|_{\rm TV}
     \longrightarrow \tfrac12 e^{-5\lambda}.
\tag{3.4}
\]

The sum laws are asymptotically a mixture of g_n conditioned on even and
odd fifth coordinate with weights (1+e^{-5lambda})/2 and
(1-e^{-5lambda})/2. They are not log-concave extensible for all
sufficiently large n, despite covariance n(Q^{-1}/12+o(1)) and the ordinary
nondegenerate Gaussian weak limit after square-root scaling.

This is about exact lattice masses. It neither contradicts high-temperature
Gaussian-convolution approximation theorems nor interprets kernel Q^{-1}
as the actual covariance away from the stated limit.

### 4. Exact centering, the two Fourier modes, and a uniform expansion

Let epsilon(x)=(-1)^{x_5} and

\[
 d_\beta=\mathbb E_{p_\beta}\epsilon(X).
\tag{4.1}
\]

For sufficiently large beta, d_beta>0. Define the real signed probability
measure p_beta^-(x)=epsilon(x)p_beta(x)/d_beta. It has total mass one but is
not a positive measure. We use it only as a local Fourier device.

**Lemma 4.1 (both means are exactly c).** For all sufficiently large beta,
the mean of p_beta and the signed mean of p_beta^- both equal c. Their
covariances Sigma_beta^+ and Sigma_beta^- are real positive definite and

\[
 \Sigma_\beta^\pm=(1/12+O(t))Q^{-1},
\qquad d_\beta=1-5t+O(t^2),
\qquad \log d_\beta=-5t+O(t^2).
\tag{4.2}
\]

*Proof.* Permuting the six barycentric coordinates preserves their lattice,
their energy, and their integer versus half-integer class. Thus it also
preserves epsilon. In either normalized measure all six barycentric
expectations are equal; since their sum is one, they are exactly 1/6. This
proves the two mean statements, including the twisted mean that could
otherwise have moved by order nt. The covariance on the sum-zero
five-dimensional barycentric space is a scalar multiple of the identity
by permutation invariance, giving a scalar multiple of Q^{-1} in x
coordinates. The six ground states determine its positive limiting
scalar 1/12. Weighted moment convergence makes the error O(t) and ensures
positive definiteness of the signed covariance for all sufficiently large
beta. Finally, if Z_even and Z_odd denote the unnormalized shell masses,

\[
 Z_{\rm even}=6+O(t^4),\qquad Z_{\rm odd}=15t+O(t^5),
\quad d_\beta=(Z_{\rm even}-Z_{\rm odd})/
                    (Z_{\rm even}+Z_{\rm odd}),
\tag{4.3}
\]

which gives (4.2). These big-O statements follow from the exact spectral
gaps and a fixed-temperature exponential-moment bound, not a finite
enumeration assertion. QED.

For additional checking, the first excited shell has covariance
(2/15)Q^{-1}. Hence the two scalar covariance coefficients are
1/12 +/- t/8 + O(t^2); this refinement is not required below.

Write phi_beta for the ordinary characteristic function. Let
xi=(0,0,0,0,pi) on the Fourier torus and let psi_beta^+ and psi_beta^-
be the centered characteristic functions of p_beta and p_beta^-.
The identities

\[
 \phi_\beta(z)=e^{ic\cdot z}\psi_\beta^+(z),\qquad
 \phi_\beta(\xi+z)=d_\beta e^{ic\cdot z}\psi_\beta^-(z)
\tag{4.4}
\]

are exact. The ground law has modulus one only at zero and xi: the phases
of 0,e_1,...,e_4 and (1,1,1,1,2) must all coincide. Off fixed small
neighborhoods of these two points, |phi_beta|<=rho<1 uniformly for large
beta. Within either neighborhood, the logarithms of psi_beta^+ and
psi_beta^- exist near zero, have mean zero, covariance uniformly positive,
uniformly bounded cumulants of every fixed order, and satisfy

\[
 |\psi_\beta^\pm(z)|\leq e^{-c_0\|z\|^2}.
\tag{4.5}
\]

For the signed branch, (4.5) follows by taking the real part of its analytic
logarithm. Its quadratic term is the negative positive-definite covariance
form and the next real term is O(||z||^4), uniformly. Positivity of that
measure is not being assumed. Uniform analyticity follows from uniform
exponential moments and its normalization d_beta bounded away from zero.

**Lemma 4.2 (uniform two-mode local expansion).** Fix a finite set of
offsets z in Z^5. For n divisible by six and all sufficiently large beta,
letting f=p_beta^{*n} and k_0=nc, one has

\[
\begin{split}
 f(k_0+z)
  ={}&K_\beta^+(n)
        \{1+n^{-1}A_\beta^+(z)+O(n^{-2})\}\\
    &+(-1)^{z_5}d_\beta^n K_\beta^-(n)
        \{1+n^{-1}A_\beta^-(z)+O(n^{-2})\}
      +O(\rho^n),\\
 K_\beta^\pm(n)
  ={}&(2\pi n)^{-5/2}\det(\Sigma_\beta^\pm)^{-1/2}.
\end{split}
\tag{4.6}
\]

All constants are uniform in beta. Each A_beta^pm is a quadratic polynomial
in z whose quadratic homogeneous part is

\[
 -\tfrac12 z^T(\Sigma_\beta^\pm)^{-1}z.
\tag{4.7}
\]

*Proof.* Apply Fourier inversion to the two neighborhoods and their
complement. Equation (4.4) gives the two factors in (4.6); n/3 is even, so
(-1)^{(k_0+z)_5}=(-1)^{z_5}. A neighborhood meeting the boundary of a chosen
fundamental cube is interpreted on the torus, and its two pieces give a
full neighborhood of xi. The complement is O(rho^n).

On either branch, set the integration variable to u/sqrt(n). Uniform
cumulant bounds give

\[
 n\log\psi(u/\sqrt n)-iz\cdot u/\sqrt n
 =-\tfrac12u^T\Sigma u
   -\frac{i}{\sqrt n}\{z\cdot u+\kappa_3[u,u,u]/6\}
   +\frac1n\kappa_4[u,u,u,u]/24
   +O(n^{-3/2}\|u\|^5)
\tag{4.8}
\]

with expansions through degree five and a uniform O(n^{-2}||u||^6)
remainder when needed. Work first on ||u||<=n^{1/12}. The non-Gaussian
exponent is uniformly small there. Expanding its exponential through
degree three in n^{-1/2}, the degree-one and degree-three terms are odd
imaginary polynomials and integrate to zero. The remaining error is
O(n^{-2}) times a fixed polynomial under a uniform Gaussian majorant.
Outside this ball, (4.5) makes the contribution smaller than any inverse
power of n. Thus

\[
 A(z)=\mathbb E\left[
    \kappa_4[U,U,U,U]/24
   -\tfrac12\{z\cdot U+\kappa_3[U,U,U]/6\}^2\right],
 \qquad U\sim N(0,\Sigma^{-1}).
\tag{4.9}
\]

The formula applies to the real signed branch because its cumulants are
real and the same analytic bounds hold. Equation (4.7) follows immediately
from (4.9); the other terms are constant or linear in z. This proves the
expansion and its uniformity. QED.

### 5. Sharp actual-mass curvature crossover

Let

\[
 u=(1,0,0,0,1)^T,
 \qquad Q[u]=3/4,\qquad 12Q[u]=9.
\tag{5.1}
\]

It has odd fifth coordinate. In linear barycentric coordinates it has
three +1/2 and three -1/2 entries. Every vector with odd fifth coordinate
has six half-integer linear barycentric coordinates of sum zero, so its
Q-norm is at least (1/2)6(1/4)=3/4. Thus u is a shortest odd direction in
the Q metric, although the theorem only needs this explicit vector.

**Theorem 5.1 (sharp local transition for the full Gaussian).** Let n run
through positive multiples of six, beta_n -> infinity, and suppose

\[
 5n e^{-\beta_n/4}-\log n\longrightarrow s\in\mathbb R.
\tag{5.2}
\]

Let f_n=p_{beta_n,c}^{*n} and k_0=nc. Then

\[
 n\log\frac{f_n(k_0+u)^2}{f_n(k_0)f_n(k_0+2u)}
       \longrightarrow 9-4e^{-s}.
\tag{5.3}
\]

The ratio in (5.3) is exactly unchanged if the common kernel center c of
all n factors is replaced by any b in R^5, which may itself vary with n.
Consequently all these convolutions fail log-concave extensibility for
large n whenever s< log(4/9). If s>log(4/9), this particular midpoint
inequality is strictly satisfied for large n. No global positive result is
asserted in that case or at the boundary s=log(4/9).

#### Proof

Put t_n=e^{-beta_n/4} and r_n=d_{beta_n}^n. Equation (5.2) implies
t_n=O(log(n)/n), n t_n^2=o(1), and Lemma 4.1 yields

\[
 r_n=\exp[-5nt_n+O(nt_n^2)]
       =n^{-1}e^{-s}(1+o(1)).
\tag{5.4}
\]

The prefactor ratio K^- / K^+ is 1+O(t_n). Since r_n=O(n^{-1}), Lemma
4.2 can be logarithmically expanded without any cancellation problem:

\[
 \log f_n(k_0+z)
  =\log K^+ +n^{-1}A^+(z)
       +(-1)^{z_5}r_n+o(n^{-1}),
\tag{5.5}
\]

uniformly for z in {0,u,2u}. More explicitly the omitted terms are
O(n^{-2})+O(r_n t_n)+O(r_n/n)+O(r_n^2)+O(n^{5/2}rho^n), each o(n^{-1}).
The constant and linear parts of A^+ cancel from
2A^+(u)-A^+(0)-A^+(2u). Its quadratic part gives
u^T(Sigma_beta^+)^{-1}u. The parity contribution is
2(-r_n)-r_n-r_n=-4r_n. Hence

\[
 n C_{f_n}(k_0+u;u)
  =u^T(\Sigma_{\beta_n}^+)^{-1}u-4nr_n+o(1)
  \longrightarrow 12Q[u]-4e^{-s},
\tag{5.6}
\]

which proves (5.3). This calculation explicitly includes the constant and
linear order-1/n Edgeworth terms; discarding them separately would not
justify a curvature expansion.

Finally, for every b,

\[
 p_{\beta,b}(x)=C_{\beta,b,c}
        e^{2\beta(b-c)^TQx}p_{\beta,c}(x).
\tag{5.7}
\]

Convolution raises the constant to the nth power and keeps the same
exponential factor at the sum. Both cancel from a midpoint ratio.
Therefore the assertion holds at every common center. QED.

#### The quantitative improvement and its exact limitation

Parameterizing the critical window by

\[
 \beta_n(s)=4\log\frac{5n}{\log n+s}
\tag{5.8}
\]

gives a sharp sign change for the specified witness at

\[
 s_*=\log(4/9),\qquad
 \beta_n(s_*)=
 4\log n-4\log\log n+4\log5+O(1/\log n).
\tag{5.9}
\]

This closes an actual second-difference transition of the infinite-support
Gaussian. It replaces the old sufficient linear-temperature failure region
by an exponentially larger convolution-order regime. It does not identify
the last possible Jensen obstruction or the global restoration threshold.

### 6. Reproduction and the finite-shell diagnostic

The companion `verify_parity_transition.py` independently checks the matrix
identity Sigma_0=Q^{-1}/12, the fifteen first-excited lattice points, their
energy and covariance, and the odd-direction coefficient 9 using exact
rational algebra. Its large-order calculation uses the exact distribution
supported on the six ground states and fifteen first-excited states.

For n divisible by six, write a=n/6. At a target barycentric vector with
three coordinates a+delta and three a-delta, delta in {0,1/2,1}, let m
be the number of first-excited summands. Each such summand chooses a
negative pair of coordinates, an edge of the complete graph K_6. If the
degree sequence of those m edges is d_i, the required ground counts are

\[
 g_i=a\pm\delta-m/2+d_i.
\tag{6.1}
\]

The coefficient is summed over the exact edge-degree counts of e_2(z)^m.
Sorting the six degrees reduces the computation by permutation symmetry;
every ordered edge list is counted, with the identity sum counts=15^m
checked at every order. The three plus target coordinates are assigned by
averaging over all twenty 3-subsets, including repeated degrees with their
correct multiplicities.

After canceling common factors from the midpoint ratio, the normalized
series has Poisson weights of mean (5/2)nt and a factorial correction

\[
 w= a!^6 a^{-m}/\prod_i g_i!\leq1.
\tag{6.2}
\]

For each coordinate,
log[a!/(a+r)!]+r log a is nonpositive: it is a sum of -log(1+j/a) for
r>=0 or log(1-j/a) for r<0. The sum of the six r's is -m, proving
(6.2). Thus the omitted Poisson tail bounds every normalized coefficient.
The script records that numerical tail bound and its effect on the log
ratio. Floating logarithms are diagnostics, not rigorous interval
certificates.

This finite-shell computation is not misreported as a direct convolution
of the full Gaussian. Transfer to the full Gaussian is already covered by
the proof in Sections 4-5. One can additionally see its scale directly:
the omitted single-factor mass is O(t^4). Both the full and truncated
laws have a uniform O(n^{-5/2}) convolution concentration bound, from
their six ground atoms and the two-mode Fourier estimate. Expanding the
contamination mixture gives pointwise discrepancy O(nt^4 n^{-5/2}) in
the central region, while the three central masses there are bounded
below by a constant times n^{-5/2}. The resulting curvature error is
O(nt^4). At (5.2), its n-scaled value is O(n^2t^4)=o(1).

For completeness, the concentration step for the mixture can be obtained
by conditioning on the number J of omitted-shell draws. For J<=n/2,
the remaining finite-shell convolution has supremum at most Cn^{-5/2};
the probability of J>=1 is O(nt^4). For J>n/2 the binomial tail is
superpolynomially small. This justifies the stated transfer estimate,
without claiming a numerical constant for it.

### 7. Scope and source comparison

The local expansion and signed branch are the substantive proof steps in this part. The general finite-quotient mechanism uses established nearly periodic lattice local-limit and finite-group mixing ideas; the source comparison in the reading guide to Parts I--VI identifies these ingredients. The precise total-variation and actual-curvature consequences concern the stated regime, and a different limiting regime alone does not establish priority.

The joint asymptotic window complements the original finite-parameter all-order counterexample and positive results; it does not replace them. No conclusion of global convex restoration, minimal failure dimension, or optimal global temperature follows from this part. No external peer review or Lean completion is claimed.



---

## Part VI. Exact distance to the whole shape class

*Exact distance from Gaussian convolutions to the whole extensible log-concave class*

This part develops the clipping argument for the whole shape class and supplies its full proof and quantifier boundaries. The local-limit result used in the application is proved separately in Part V.

### 1. Main conclusion

Let Q and c be the original five-dimensional form and its simplex center:

\[
Q=\begin{pmatrix}
1&1/2&1/2&1/2&-1\\
1/2&1&1/2&1/2&-1\\
1/2&1/2&1&1/2&-1\\
1/2&1/2&1/2&1&-1\\
-1&-1&-1&-1&7/4
\end{pmatrix},\qquad c=(1,1,1,1,1)^T/3.
\tag{1.1}
\]

Write p_beta(x) proportional to exp[-beta Q[x-c]], and put

\[
d_\beta=\mathbb E_{p_\beta}(-1)^{X_5},\qquad
\Sigma_0=Q^{-1}/12.
\tag{1.2}
\]

For sufficiently large beta, 0< d_beta<1. Let L_ext be the class of all
probability mass functions on Z^5 admitting a log-concave extension to
R^5. The lower bound below also covers the larger class U_5 in which, for
each fixed y in Z^4, the sequence j -> q(y,j) is merely unimodal. Zero
fibers and plateau modes are allowed. In particular,

\[
 \mathcal L_{\rm ext}\subset\mathcal U_5.
\tag{1.3}
\]

For any sequence beta_n -> infinity, with n -> infinity, set
P_n=p_{beta_n}^{*n}. No arithmetic subsequence condition is needed. Let
G_n be the discrete Gaussian with center nc and kernel precision 12Q/n:

\[
g_n(k)=\frac{\exp[-6Q[k-nc]/n]}
                 {\sum_{z\in\mathbb Z^5}\exp[-6Q[z-nc]/n]}.
\tag{1.4}
\]

**Theorem 1.1 (exact asymptotic shape-approximation frontier).** Along every
such joint sequence,

\[
\begin{split}
 \inf_{q\in\mathcal U_5}\|P_n-q\|_{\rm TV}
   &=\tfrac12 d_{\beta_n}^{\,n}+o(1),\\
 \inf_{q\in\mathcal L_{\rm ext}}\|P_n-q\|_{\rm TV}
   &=\tfrac12 d_{\beta_n}^{\,n}+o(1),\\
 \|P_n-G_n\|_{\rm TV}
   &=\tfrac12 d_{\beta_n}^{\,n}+o(1).
\end{split}
\tag{1.5}
\]

The same equality holds if L_ext is restricted to strictly positive mass
functions with finite, integrable, strongly log-concave extensions,
because G_n belongs to that smaller class. The remainders are sequential
asymptotic statements for beta_n -> infinity and n -> infinity; no
numerical finite-n error constant is claimed.

In particular, if

\[
 n e^{-\beta_n/4}\longrightarrow\lambda\in(0,\infty),
\tag{1.6}
\]

then all three quantities in (1.5) tend to

\[
 \tfrac12e^{-5\lambda}>0.
\tag{1.7}
\]

Thus changing the approximating Gaussian to an arbitrary extensible
log-concave distribution does not improve the asymptotic total-variation
error. The lower bound already holds under the weaker one-direction
fiber-unimodality constraint. It is uniform over the candidate q, even if
q depends on n, beta, the entire target distribution, or observed data.

This is stronger than a single midpoint failure. All central fibers carry
oscillating probability mass, and their aggregate yields the positive TV
barrier. A single violated midpoint inequality would not suffice to prove
(1.7).

**Corollary 1.2 (complete approximation-scale classification).** Along
beta_n -> infinity and n -> infinity, the distance to either shape class
tends to zero if and only if n exp(-beta_n/4) -> infinity. It tends to
one half when n exp(-beta_n/4) -> 0, and to exp(-5 lambda)/2 when that
quantity tends to any finite positive lambda. Indeed
log d_beta / exp(-beta/4) -> -5, so Theorem 1.1 gives all assertions,
including the only-if direction by a bounded subsequence. This is a
sharp approximation criterion; it does not assert exact finite-n
membership in the shape class.

### 2. A finite, candidate-uniform clipping bound

For d>=1, write k=(y,j) in Z^{d-1} times Z. Let B be a finite rectangular
integer box. On each fiber of B, pair consecutive sites (y,2ell) and
(y,2ell+1) whenever both sites lie in B. At most two unpaired endpoints
remain. Let E_B denote these pairs and N_B the number of nonempty fibers.

**Lemma 2.1 (clipped pairing certificate).** For every probability mass
function p on Z^d, every M>=max_{k in B}p(k), and every probability mass
function q whose last-coordinate fibers are unimodal,

\[
 2\|p-q\|_{\rm TV}
 \geq\sum_{(a,b)\in E_B}|p(a)-p(b)|-2MN_B.
\tag{2.1}
\]

There is no assumption that q is bounded, diffuse, near p, approximately
Gaussian, or free of spikes.

*Proof.* On B put q^M(k)=min{q(k),M}. Since p(k)<=M,

\[
 |p(k)-q(k)|\geq|p(k)-q^M(k)|.
\tag{2.2}
\]

Clipping a nonnegative unimodal sequence by a constant preserves
unimodality. A finite unimodal sequence taking values in [0,M] has total
adjacent variation at most 2M: it rises by at most M and falls by at most
M. The differences across E_B are a subset of its adjacent differences,
so their absolute sum is at most 2M on each fiber. On a pair (a,b), the
triangle inequality gives

\[
 |p(a)-q^M(a)|+|p(b)-q^M(b)|
 \geq |p(a)-p(b)|-|q^M(a)-q^M(b)|.
\tag{2.3}
\]

Sum (2.3), use (2.2), and then sum over the fibers. The left side is at
most the full L1 distance between p and q, which equals 2TV for the two
original probability distributions. This proves (2.1). The clipped
function need not be normalized, and is never claimed to be a candidate
probability distribution or a globally log-concave function. QED.

The clipping step is essential for a uniform bound. Without it, summing
the adjacent differences of q would produce its possibly large fiber
modes. One cannot assume those modes vanish merely because the target
obeys a central limit theorem.

**Proposition 2.2 (a general parity-modulated approximation criterion).**
Fix d>=1 and a nondegenerate centered Gaussian density phi on R^d. Let
h_n -> infinity, a_n in R^d, and 0<=r_n<=1. Suppose probability mass
functions f_n on Z^d satisfy, for every fixed R,

\[
 f_n(k)=h_n^{-d}\phi((k-a_n)/h_n)
              [1+r_n(-1)^{k_d}]+o_R(h_n^{-d})
\tag{2.4}
\]

uniformly on ||k-a_n||_infinity<=R h_n. Let g_n be the normalized lattice
sampling of the same Gaussian density. Then

\[
 \begin{aligned}
 \inf_{q\in\mathcal U_d}\|f_n-q\|_{\rm TV}
   &=r_n/2+o(1),\\
 \inf_{q\in\mathcal L_{\rm ext}(\mathbb Z^d)}
       \|f_n-q\|_{\rm TV}
   &=r_n/2+o(1),\\
 \|f_n-g_n\|_{\rm TV}
   &=r_n/2+o(1).
 \end{aligned}
\tag{2.5}
\]

Here U_d imposes only last-coordinate fiber unimodality. The conclusion
is a uniform lower bound over every candidate sequence, not merely over
Gaussian or parametrically chosen candidates.

*Proof.* On the indicated box, (2.4) bounds f_n by M_n=C_R h_n^{-d}.
There are O_R(h_n^{d-1}) fibers, so the subtraction in Lemma 2.1 is
O_R(h_n^{-1}). Uniform continuity of phi shows that each paired mass
difference is 2r_n h_n^{-d}phi((k-a_n)/h_n)+o_R(h_n^{-d}). Its sum over
the even sites is r_n times the Gaussian box mass plus o_R(1). Hence
Lemma 2.1 gives the lower bound r_n/2 after increasing R. The parity
Riemann sums also show that the f_n mass of each such box tends to the
Gaussian box mass: the periodic signed part cancels, uniformly in r_n.
Since f_n is a probability distribution and the Gaussian box masses
increase to one, this implies tightness on the h_n scale without an
extra moment assumption. The normalized Gaussian samples have the same
tightness and local main term without modulation. Subtracting the two
local formulas gives their L1 distance on a fixed box as r_n times its
Gaussian mass plus o_R(1); tightness and then R -> infinity prove the
matching TV upper bound. Finally g_n belongs to the strongly extensible
log-concave class, which is contained in U_d. These lower and upper bounds yield each asymptotic formula in (2.5). The argument allows arbitrary grid translations a_n and
does not require r_n to converge. QED.

This proposition separates the shape-distance consequence from the
model-specific calculation of the modulation. Nearly periodic local
limits and one-dimensional bounded-variation estimates are prior tools;
the comparison with closest-shape literature is stated below.

### 3. Uniform two-mode local limit for the original Gaussian

The previously established barycentric description gives the exact input
facts needed here. Its six ground points have covariance Sigma_0 and
even fifth coordinate. The fifteen first-excited points have odd fifth
coordinate and reduced energy 1/4. Permutations of the six barycentric
coordinates preserve both energy and parity. Consequently the ordinary
mean and the normalized parity-twisted signed mean are both exactly c,
not just asymptotically c.

For t=exp(-beta/4), the two covariance matrices satisfy

\[
 \Sigma_\beta^\pm=\Sigma_0+O(t),\qquad
 d_\beta=1-5t+O(t^2).
\tag{3.1}
\]

Their covariances stay uniformly positive for sufficiently large beta.
All fixed exponential moments and fixed-order cumulants are uniformly
bounded. The only modulus-one Fourier points of the ground law are 0 and
xi=(0,0,0,0,pi). Off fixed small neighborhoods of them the full
characteristic function has modulus at most rho<1. In the two
neighborhoods the centered ordinary and signed characteristic functions
obey a uniform bound exp(-c_0||z||^2), as established in the earlier
two-mode proof.

We record explicitly the consequence needed for arbitrary joint beta,n
limits, since the earlier high-order expansion at fixed offsets alone
would not be enough for a TV theorem. Let

\[
 r_n=d_{\beta_n}^{\,n}\in[0,1],\qquad
 y_{n,k}=(k-nc)/\sqrt n,
\quad \varphi(y)=\gamma_{\Sigma_0}(y).
\tag{3.2}
\]

For every fixed R< infinity,

\[
 P_n(k)=n^{-5/2}\varphi(y_{n,k})
                   \{1+(-1)^{k_5}r_n\}+o_R(n^{-5/2})
\tag{3.3}
\]

uniformly over ||y_{n,k}||_infinity<=R, along every beta_n -> infinity.
There is no requirement that nt or r_n converge.

*Proof of (3.3).* In the zero-frequency neighborhood, center exactly at c
and substitute z=u/sqrt(n). The uniform cumulant bounds give

\[
 (\psi_\beta^+(u/\sqrt n))^n
   =e^{-u^T\Sigma_\beta^+u/2}(1+o(1))
\tag{3.4}
\]

on fixed u-balls, with an integrable Gaussian majorant on the expanding
domain. The convergence of the resulting integrals is uniform for
bounded y because the extra factor exp(-iy.u) has modulus one. The
parity neighborhood gives the same expression with Sigma_beta^- and
prefactor (-1)^{k_5}d_beta^n. Its mean is also exactly c, so no
n-dependent displacement has been discarded. Its signed measure is
used through the analytic local characteristic function, not through a
positivity assertion. The two covariance matrices converge to Sigma_0,
and 0<=r_n<=1 prevents any multiplication of the error by an unbounded
coefficient. The remaining torus contribution is O(rho^n). These facts
prove (3.3). QED.

Gaussian Riemann sums, including arbitrary bounded translations of their
grid, similarly give

\[
 g_n(k)=n^{-5/2}\varphi(y_{n,k})+o_R(n^{-5/2}).
\tag{3.5}
\]

The sums of (3.5) on any fixed parity class of k_5 tend to one half of the
corresponding continuous Gaussian mass. Both P_n and G_n are tight on
the square-root scale uniformly for large n: the former has exact mean
nc and covariance n(Sigma_0+O(t_n)), so Chebyshev suffices; the latter is
a Gaussian Riemann sum. This also justifies passing from central-box
statements to full TV.

### 4. Proof of the exact class-distance frontier

Fix R>0 and take

\[
 B_n(R)=\{k\in\mathbb Z^5:
                   \|k-nc\|_\infty\leq R\sqrt n\},
\quad
 a_R=\int_{[-R,R]^5}\varphi(y)\,dy.
\tag{4.1}
\]

This is a rectangular integer box even though nc need not be integral.
The local limit (3.3) implies max_{B_n}P_n<=C_R n^{-5/2}. Use
M_n=C_R n^{-5/2} in Lemma 2.1. There are O_R(n^2) fibers, so

\[
 2 M_n N_{B_n}=O_R(n^{-1/2})=o(1).
\tag{4.2}
\]

For a pair a=(y,2ell), b=a+e_5 inside B_n, uniform continuity of the
Gaussian density on a slightly larger compact box gives

\[
 P_n(a)-P_n(b)
  =2r_n n^{-5/2}\varphi(y_{n,a})+o_R(n^{-5/2})
\tag{4.3}
\]

uniformly over the pairs. Indeed the additional envelope difference is
n^{-5/2}(1-r_n)[varphi(y_{n,a})-varphi(y_{n,b})], which is uniformly
o_R(n^{-5/2}). The leading term in (4.3) is nonnegative; the inequality
||A+e|-A|<=|e| for A>=0 remains valid even if r_n tends to zero. Summing
over O_R(n^{5/2}) pairs and using the parity Riemann sum yields

\[
 \sum_{(a,b)\in E_{B_n}}|P_n(a)-P_n(b)|
       =r_n a_R+o_R(1).
\tag{4.4}
\]

The unpaired endpoints carry only O_R(n^{-1/2}) mass and do not alter
this limit. Lemma 2.1 therefore supplies, simultaneously for every
q in U_5,

\[
 2\|P_n-q\|_{\rm TV}\geq r_n a_R+o_R(1).
\tag{4.5}
\]

Take the infimum over q. Because 0<=r_n<=1 and a_R increases to one,
letting first n and then R increase proves

\[
 \liminf_{n\to\infty}
   \left[\inf_{q\in\mathcal U_5}\|P_n-q\|_{\rm TV}
                         -r_n/2\right]\geq0.
\tag{4.6}
\]

For the matching upper bound, subtract (3.5) from (3.3), take absolute
values, and sum over B_n. This gives

\[
 \sum_{k\in B_n}|P_n(k)-g_n(k)|=r_n a_R+o_R(1).
\tag{4.7}
\]

The uniform tightness in Section 3 controls the omitted L1 tails. It
follows that ||P_n-G_n||_TV-r_n/2 -> 0. G_n has the finite strongly convex
negative-log extension 6Q[x-nc]/n+constant, and belongs to every candidate
class in Theorem 1.1. The inclusion sandwich now gives all equalities in
(1.5).

Finally, under (1.6), t_n -> 0 and nt_n^2 -> 0; hence
n log d_{beta_n}=-5nt_n+O(nt_n^2)->-5lambda. This proves (1.7). QED.

### 5. What this result establishes, and what it does not

The conclusion is an exact distance from the target to an entire
shape class. It is not just a comparison with one selected Gaussian or
another unnormalized local violation. The optimizing Gaussian is
asymptotically optimal among all fiber-unimodal candidates, so allowing
arbitrary non-Gaussian log-concave shapes cannot circumvent the parity
barrier.

Every input p_beta itself is the restriction of an analytic strongly
log-concave function. Nevertheless, in the specified joint regime, even
an oracle that knows the sum distribution exactly incurs the positive
error (1.7) when its output must belong to L_ext. Consequently any
estimator whose output is always in that class has at least the same
asymptotic TV misspecification error, pointwise in every possible output
and hence also in expectation. This is a direct approximation consequence;
it is not a new sample-complexity theorem, and no sampling model or
minimax estimation rate is asserted.

The result is stated at the simplex barycenter c. The local three-point
curvature ratio in the earlier theorem is invariant under a common
exponential tilt, but total variation and best shape-approximation
distances are not invariant under tilting. Therefore (1.5)-(1.7) are not
automatically extended to arbitrary kernel centers b.

No claim is made that finite beta and finite n admit an exact best
log-concave approximant, or that G_n is the exact finite-n minimizer. The
theorem proves asymptotic equality of the infima and the Gaussian error.
It also does not locate the global convexity-restoration threshold in the
much finer critical window where r_n is of order 1/n; a TV error tending
to zero is compatible with a remaining negative midpoint curvature.

The source comparison below distinguishes this conclusion from prior shape-approximation and lattice local-limit work. It is bounded by the inspected sources and is not an external peer review.

### 6. Primary-source comparison

The optimization target itself is established in earlier shape
restriction literature. Canonne, Diakonikolas, Gouleakis and Rubinfeld,
*Testing Shape Restrictions of Discrete Distributions* (STACS 2016,
DOI 10.4230/LIPIcs.STACS.2016.25; expanded arXiv:1507.03558), discuss
exact distance to unimodality in Lemma 4.8 and closest-shape procedures
in Appendix C.3. Diakonikolas, Kane and Stewart, *Efficient Robust Proper
Learning of Log-concave Distributions* (arXiv:1606.03077), define the
optimal TV error over the entire log-concave class and study approximation
algorithms; no verified publication DOI is asserted here. Stout,
*Unimodal regression via prefix isotonic regression* (Computational
Statistics and Data Analysis 53 (2008), 289–297, DOI
10.1016/j.csda.2008.08.005), supplies prior L1 unimodal regression
algorithms. The present theorem is not a first formulation of closest
unimodal or log-concave approximation and does not improve those
algorithms or sample bounds.

The precise additional claim is the candidate-uniform asymptotic
distance under (2.4), its attainment by the Gaussian sequence, and its
application to convolution of full-support strongly log-concave kernels.
The inspected sources did not state this joint-limit result. That is a
bounded comparison, not an exhaustive priority certificate. The clipping
and bounded-variation ingredients are not individually claimed as new.



---

## Part XX. Exact global first prefactor for weighted body-centered lattices

*Exact global recovery prefactor for weighted body-centered lattices*

This part proves the exact first global recovery constant for the fixed-weight body-centered family. The complete lower-bound argument is Theorem BC in Part XVIII, and the quantitative upper theorem GU is in Part XI. The proof below establishes the matching upper prefactor over the full space and all sufficiently large convolution orders.

### 1. Statement, dependencies, and the issue being resolved

Let

\[
 \Lambda=\mathbb Z^d\cup(\mathbb Z+\tfrac12)^d,
 \qquad Q_a[y]=\sum_{i=1}^d a_i y_i^2,
 \qquad a_i>0,
\]

and write

\[
 \gamma=\frac14\sum_i a_i,
 \quad a_* =\max_i a_i,
 \quad D=\gamma-a_*>0,
 \quad A=2^{d+1}.
 \tag{GP.1}
\]

All weights and the dimension are fixed. There is no assertion of uniformity
as D tends to zero. Let N_rec(beta) be the least integer N such that, for
every integer n>=N and every common center b, the negative logarithm of the
n-fold convolution of the law proportional to exp(-beta Q_a[y-b]) has a
finite smooth strongly convex extension to R^d.

**Theorem GP (exact global first prefactor).** Under (GP.1),

\[
 \lim_{\beta\to\infty}
 \frac{N_{\rm rec}(\beta)}{\beta e^{\gamma\beta}}
       =\frac{\gamma-a_*}{2^{d+1}}.
 \tag{GP.2}
\]

More precisely, for every fixed c>D/A, every sufficiently large beta, every
integer n>=c beta exp(gamma beta), and every common center, there is such an
extension with strong-convexity modulus at least c_a/n, where c_a>0 depends
only on the fixed weights. The size of the required beta may depend on c.

For unit weights a_i=1 in dimension five this gives

\[
          \lim_{\beta\to\infty}
          \frac{N_{\rm rec}(\beta)}{\beta e^{5\beta/4}}
                         =\frac1{256}.
 \tag{GP.3}
\]

The lower bound in (GP.2) is an immediate consequence of Theorem BC in Part XVIII. Theorem GU in Part XI supplies an upper bound C_a beta exp(gamma beta). The present part proves the matching upper prefactor. It uses GU's proved moment and differentiated Fourier estimates, and gives below the pointwise improvement needed for their use away from a small neighborhood of each lattice center.

The main extra choice is a Fourier interpolation whose parity oscillation
uses only a coordinate j with a_j=a_*. Convex extension is an existence
property; its values between lattice points need not respect all coordinate
permutations. An unnecessarily symmetric interpolation would charge the
oscillation to directions of much smaller curvature and could suggest the
incorrect larger constant (gamma-min_i a_i)/A. The construction below keeps
the full all-site problem while avoiding that loss.

### 2. One global, exact interpolation

Fix j with a_j=a_*. The dual lattice is

\[
 \Lambda^*=\{z\in\mathbb Z^d:\textstyle\sum_i z_i\text{ is even}\}.
\]

A centrally symmetric fundamental region of 2 pi Lambda^* is

\[
 F_j=\{\theta: |\theta_j|\le2\pi,
                    \ |\theta_i|\le\pi\ (i\ne j)\}.
 \tag{GP.4}
\]

Indeed first reduce all coordinates other than j modulo 2 pi. The parity
condition then fixes the allowed parity of the j-th translation, so its
remaining period is 4 pi. This gives a unique representative except on
boundary null sets. Its volume is 2(2 pi)^d, as required by covol(Lambda)=1/2.

Let p_beta be the law with center zero and define its exponential family

\[
 K(t)=\log E_{p_\beta} e^{t\cdot X},
 \qquad \mu(t)=\nabla K(t),
 \qquad \Sigma(t)=\nabla^2K(t),
 \qquad
 \psi_t(\theta)=E_t e^{i\theta\cdot(X-\mu(t))}.
 \tag{GP.5}
\]

For fixed beta, t -> mu(t) is a smooth bijection of R^d onto R^d. To check
surjectivity, completing the square writes K(t) as
sum_i t_i^2/(4 beta a_i) plus a bounded smooth periodic function of
(t_i/(2 beta a_i))_i and a constant. Thus K is superlinear. Its covariance
is positive definite because the law has full lattice support. Minimizing
K(t)-v dot t and applying the inverse function theorem prove the assertion.

Put

\[
 J_n(t)=\frac{1}{2(2\pi)^d}\int_{F_j}\psi_t(\theta)^n\,d\theta,
 \qquad n\mu(t(x))=x,
\]

\[
 V_n(x)=nK^*(x/n)-\log J_n(t(x)).
 \tag{GP.6}
\]

The integral is real and smooth: the domain is symmetric and the law is
real, and Gaussian tails justify all differentiations. Wherever J_n>0,
V_n is smooth. Fourier inversion gives exactly

\[
             e^{-V_n(y)}=p_\beta^{*n}(y),\qquad y\in\Lambda.
 \tag{GP.7}
\]

Thus it suffices to prove positive J_n and positive Hessian everywhere for
the indicated n. This same single interpolation will be used in both
parameter regions below; no gluing of different extensions is involved.

Choose a constant C_0>c large enough that GU already gives recovery for
n>=C_0 beta exp(gamma beta), for all sufficiently large beta. It remains
to treat, uniformly in integer n,

\[
    c\beta e^{\gamma\beta}\le n\le C_0\beta e^{\gamma\beta}.
 \tag{GP.8}
\]

### 3. Reduction by a ground point and the outer region

Translate the tilted law by a nearest lattice point to its Gaussian center.
The resulting center b lies in its Voronoi cell at zero. In particular

\[
 |b_i|\le\tfrac12,
 \qquad \tau_b:=\sum_i a_i|b_i|\le\gamma.
 \tag{GP.9}
\]

These inequalities in fact describe the cell: zero is a nearest integral
point by the first set, and the nearest half-integral energy gap is
gamma-tau_b. Completeness of this description is not needed below.
Translation does not change the centered characteristic function, its
covariance, or J_n. Near a center the translating lattice point is unique
and remains fixed during local differentiation. For the general outer
estimate it suffices to choose any nearest point at the base parameter.

Write E_b(y)=Q_a[y]-2 sum_i a_i b_i y_i. The atom at zero has probability
bounded below uniformly for beta>=1 and b in the cell. For each i choose
the sign of e_i agreeing with b_i. Its gap is at most a_i. Choose also
the half-integral sign vector h=(sign(b_i)/2)_i, with either sign if b_i=0.
Its gap is gamma-tau_b. These d+1 atoms generate Lambda. Consequently they
all have probabilities at least a fixed positive constant times

\[
 m_b=\exp[-\beta\max\{a_*,\gamma-\tau_b\}]
    = e^{-\gamma\beta}
                       e^{\min\{D\beta,\beta\tau_b\}}.
 \tag{GP.10}
\]

This is the improved generating-atom scale. Replacing it by exp(-gamma beta)
would lose precisely the improvement required in the outer region.

**Lemma GP.1 (pointwise quantitative saddlepoint estimate).** There are
constants K,C,c_1>0 depending only on a and d such that, at a base parameter
t whose translated center is b, the condition

\[
                    n m_b\ge K\log(n+1)
 \tag{GP.11}
\]

implies J_n(t)>0 and, at x=n mu(t),

\[
            \nabla^2V_n(x)\succeq\frac1{2n}\Sigma(t)^{-1}.
 \tag{GP.12}
\]

*Proof of the stated improvement of GU.* The selected signed generators
come from a finite collection, every member of which generates Lambda.
Their matrices span R^d uniformly. Uniform coercivity on the compact cell
gives, for a fixed sufficiently large R,

\[
 E_b(y)\ge\gamma+c_1|y|^2\quad(|y|>R).
\]

Because m_b>=exp(-gamma beta), the tail probabilities are at most
C m_b exp(-c_1|y|^2). The ground atom and selected generators therefore give

\[
 c_1m_b I\preceq\Sigma\preceq CI,
 \qquad
 E[|Z|^r(v\cdot Z)^2]\le C_r v^T\Sigma v,
 \quad Z=X-\mu.
 \tag{GP.13}
\]

For the moment inequality, split at R, compare the interior with the
second-moment matrix, and use the relative tail bound and the lower
covariance bound outside R. Centering is harmless because the mean and
all fixed moments are bounded uniformly. This is the same proof as GU.2,
now with the larger base-point quantity m_b.

The independent-copy characteristic-function identity gives a Gaussian
bound exp(-c_1 theta^T Sigma theta) on a fixed ball. Outside that ball in
F_j the sum of 1-cos(theta dot s) over the selected generators has a
strictly positive lower bound: its only zero in F_j is zero. There are
only finitely many selections. Hence the far bound is exp(-c_1 m_b).

Set theta=n^(-1/2) Sigma^(-1/2) z. The centered derivative identities
and their constant/linear cancellations, as proved in GU.9--GU.12, give
for fixed v=Sigma^(-1/2)h, w=Sigma^(-1/2)g at the base point

\[
 |D_v\log J_n|\le C m_b^{-1/2}|h|,
 \qquad |D_vD_w\log J_n|\le C m_b^{-1}|h||g|.
 \tag{GP.14}
\]

Here positivity and comparison with
n^(-d/2)(det Sigma)^(-1/2) follow from the central Gaussian integral;
the far integral and its two derivatives, divided by this scale, are
bounded by a fixed polynomial in n times exp(-c_1 n m_b). Condition
(GP.11) absorbs that polynomial. The domain F_j is bounded, contains a fixed ball, and has no nonzero resonance for the selected generators, as proved above. These are the domain properties used in these GU estimates.

The third cumulant bound following from (GP.13) is

\[
 |\Sigma^{-1/2}K_3(v,v,\cdot)|\le C m_b^{-1/2}|h|^2.
\]

For a physical direction a_0, set h=Sigma^(-1/2)a_0 and
v=Sigma^(-1)a_0. The exact inverse-mean chain rule is

\[
 D_xt[a_0]=v/n,\qquad
 D_x^2t[a_0,a_0]=-\Sigma^{-1}K_3(v,v,\cdot)/n^2.
 \tag{GP.15}
\]

It bounds the Hessian correction from -log J_n by
C |h|^2/(n^2m_b). The Legendre Hessian equals Sigma^(-1)/n. Increasing
K gives (GP.12). All estimates differentiate actual smooth integrals;
the quantity m_b is used only as a bound evaluated at the base point.
It is not differentiated, nor assumed smooth across cell walls. QED.

Apply the lemma on the outer region

\[
                         \beta\tau_b\ge\log\beta.
 \tag{GP.16}
\]

Since D>0, (GP.10) gives m_b>=beta exp(-gamma beta) for sufficiently
large beta. In the range (GP.8), n m_b>=c beta^2, whereas log(n+1)=O(beta).
Thus (GP.11) holds uniformly. The outer region is completely controlled.

### 4. The inner region and two normalized exponential families

It remains to consider beta tau_b<=log beta. After the fixed local ground
translation, put t_i=2 beta a_i b_i. Then

\[
       \tfrac12\sum_i|t_i|\le\log\beta,
       \qquad |t_i|\le2\log\beta.
 \tag{GP.17}
\]

Let S_I(t) and S_H(t) be the unnormalized partition sums over Z^d and
(Z+1/2)^d, respectively. Denote their probability laws by nu_I and nu_H,
and their characteristic functions by alpha(theta) and eta(theta). Set

\[
 \varepsilon=\frac{S_H}{S_I+S_H},\quad q=1-2\varepsilon,
 \quad
 \phi_+=(1-\varepsilon)\alpha+\varepsilon\eta,
 \quad
 \phi_- =\frac{(1-\varepsilon)\alpha-\varepsilon\eta}{q}.
 \tag{GP.18}
\]

The plus law is the actual probability law; the minus law is a normalized
signed exponential family. Write mu_+, Sigma_+ and mu_-, Sigma_- for their
means and covariance/cumulant matrices. In this section Sigma means Sigma_+.
Put

\[
 u_i=e^{-a_i\beta},\quad u=e^{-a_*\beta},\quad
 w_i=u_i\cosh t_i,\quad W=\operatorname{diag}(w_i).
 \tag{GP.19}
\]

First-shell bounds, with the infinite remainders estimated by the convergent
Gaussian tails, imply uniformly under (GP.17)

\[
 S_I=1+O(\beta^2e^{-a_{\min}\beta}),
 \qquad
 S_H=2^d e^{-\gamma\beta}\prod_i\cosh(t_i/2)(1+o(1)),
\]

\[
 (2^d-o(1))e^{-\gamma\beta}\le\varepsilon
                  \le C\beta e^{-\gamma\beta},
 \qquad q>0,
 \qquad \varepsilon/u\longrightarrow0.
 \tag{GP.20}
\]

The upper bound uses product cosh(t_i/2)<=exp(sum_i |t_i|/2)<=beta.
The error terms are uniform: for example the first omitted half-integer
shell has a relative factor bounded by C beta^2 exp(-2 a_min beta),
and subsequent shells are smaller by Gaussian tail comparison.

The product integer law has diagonal covariance comparable to W. Its
coordinate moments of every fixed positive even order, when centered,
are O(w_i). The half-integer law has uniformly bounded moments. Therefore

\[
 c_1W\preceq\Sigma_\pm\preceq CW,
 \quad \Sigma\succeq c_1uI,
 \quad \Sigma_{jj}\le C\beta^2u,
 \tag{GP.21}
\]

where the signed covariance is positive definite for sufficiently large
beta. The perturbation of the integer covariance is O(epsilon), which
is negligible compared with u. Absolute centered moments of either
normalized measure satisfy

\[
 \int |z|^r(v\cdot z)^2\,d|\nu_\pm|(z+\mu_\pm)
                       \le C_r v^T\Sigma v.
 \tag{GP.22}
\]

For the integer component this follows by independence and its coordinate
moment bounds. Changing its mean by O(epsilon) costs O(epsilon^2)|v|^2.
The half component costs O(epsilon)|v|^2. Both are absorbed by
v^T Sigma v>=c_1u|v|^2. The total variation of the signed family is bounded.

The two log partition functions differ by log q. In particular the alias
mean displacement is retained exactly:

\[
 \delta(t):=\mu_-(t)-\mu_+(t)=\nabla\log q(t).
 \tag{GP.23}
\]

For every fixed derivative order used here (up to three for log q),
Euclidean t derivatives of epsilon and log q are O(epsilon). This follows
by differentiating the two partition sums: their normalized moments are
uniformly bounded, and differentiation of S_H/(S_I+S_H) retains a factor
epsilon. Thus

\[
 |\delta|\le C\varepsilon,\quad
 |D_v\delta|\le C\varepsilon|v|,\quad
 |D_vD_w\delta|\le C\varepsilon|v||w|.
 \tag{GP.24}
\]

No equality mu_-=mu_+ is asserted at a nonzero tilt.

### 5. Whole-box bounds and two differentiated half-box integrals

Put B=[-pi,pi]^d and B_-={theta in B:theta_j<=0}. The following estimates
are all at a fixed base t, with v=Sigma^(-1/2)h and w=Sigma^(-1/2)g held
fixed during differentiation.

**Lemma GP.2 (inner centered modes).** For both signs, with
psi_+(theta)=exp(-i mu_+ dot theta)phi_+(theta) and the analogous psi_-
centered at its own mean mu_-,

\[
 |\psi_\pm(\theta)|\le e^{-c_1\theta^T\Sigma\theta}
                      \quad(\theta\in B).
 \tag{GP.25}
\]

Let theta=n^(-1/2)Sigma^(-1/2)z. For n>=4,

\[
 |D_v(\psi_\pm^n)|
   \le C u^{-1/2}|h|\,P_1(|z|)e^{-c_1|z|^2},
\]

\[
 |D_vD_w(\psi_\pm^n)|
   \le C u^{-1}|h||g|\,P_2(|z|)e^{-c_1|z|^2},
 \tag{GP.26}
\]

where P_1,P_2 are fixed polynomials with nonnegative coefficients.

*Proof.* The independent-copy identity for each integer coordinate, using
its zero and +/-1 atoms, gives
1-|alpha(theta)|^2>=c_1 sum_i w_i theta_i^2 on B. To compare either
mixture with alpha, note

\[
 |\alpha-\eta|\le C|\theta|,
 \qquad
 |\mathop{\rm Re}(\overline\alpha(\alpha-\eta))|
                                      \le C|\theta|^2.
\]

The second bound is the difference of two cosine expectations for
independent differences, each of which equals one at zero and has bounded
second moment. The first follows from their bounded first moments.
Both mixture coefficients differ from the integer law by O(epsilon), so

\[
 |\phi_\pm|^2\le|\alpha|^2+C\varepsilon|\theta|^2.
\]

Absorb the last term using epsilon/u->0 and (GP.21). This proves (GP.25),
including for the signed mode.

For clarity, the centered natural-parameter derivative identity for either
family is

\[
 D_v\psi=E[(v\cdot Z)e^{i\theta\cdot Z}]
                    -i(\theta^T\Sigma_\pm v)\psi.
\]

Subtract 1+i theta dot Z in the first expectation. Its linear term cancels
the displayed second term up to the factor 1-psi. For the second derivative,
differentiating once more and subtracting its constant and linear terms
gives the same cancellation of the third cumulant as GU.9. Those are
algebraic exponential-family identities and hold also for the normalized
signed family. Its absolute moments, not positivity of that family, justify
the bounds.

Using (GP.21)--(GP.22) gives, on the whole fixed box B,

\[
 |D_v\psi_\pm|\le C|h||z|^2/(n\sqrt u),\qquad
 |D_vD_w\psi_\pm|\le C|h||g||z|^2/(nu).
\]

The possible cubic remainders are absorbed because
|z|/sqrt(n)=|Sigma^(1/2)theta| is bounded on B. Applying the product rule
and (GP.25) proves (GP.26). One can take fixed multiples of |z|^2 and
|z|^2+|z|^4, after reducing the Gaussian decay constant. QED.

Define

\[
 I(t)=(2\pi)^{-d}\int_B\psi_+(\theta)^n\,d\theta,
\]

\[
 H(t)=(2\pi)^{-d/2}n^{-d/2}(\det\Sigma)^{-1/2},
\]

\[
 T(t)=(2\pi)^{-d}\int_{B_-}
       \psi_-(\theta)^n e^{in\delta(t)\cdot\theta}\,d\theta.
 \tag{GP.27}
\]

**Lemma GP.3 (amplitudes with the alias mean displacement).** Uniformly
under (GP.8), (GP.17), for all sufficiently large beta,

\[
 I>0,\quad I/H\longrightarrow1,
 \quad |D_v I|\le CHu^{-1/2}|h|,
 \quad |D_vD_w I|\le CHu^{-1}|h||g|,
\]

\[
 |T|\le CH,\quad |D_v T|\le CHu^{-1/2}|h|,
 \quad |D_vD_w T|\le CHu^{-1}|h||g|.
 \tag{GP.28}
\]

*Proof.* The first value limit is the uniform local central limit estimate
obtained by scaling theta as in GP.2. The standardized third moment is
O(u^(-1/2)); the bounded-z Taylor error is O((nu)^(-1/2)). Since
nu>=c beta exp(D beta)->infinity, that error tends to zero uniformly.
The transformed box contains every fixed ball and (GP.25) supplies an
integrable Gaussian majorant. Its full Gaussian integral gives the stated
H, including the normalization. Reality and I/H->1 give I>0.
The derivative estimates for I follow by integrating (GP.26); H is
evaluated at the base point and is not differentiated in this bound.

For T one must differentiate the additional phase. Define

\[
 \zeta^2= n\varepsilon^2/u.
\]

Equations (GP.8), (GP.20) imply

\[
               \zeta^2\le C\beta^3e^{-D\beta}\longrightarrow0.
 \tag{GP.29}
\]

The phase has unit modulus. With the same scaled z, (GP.24) gives

\[
 |D_v e^{in\delta\cdot\theta}|
              \le C u^{-1/2}\zeta |h||z|,
\]

\[
 |D_vD_w e^{in\delta\cdot\theta}|
       \le C u^{-1}|h||g|
                         (\zeta|z|+\zeta^2|z|^2).
 \tag{GP.30}
\]

These include the n D^2 delta term and the product of two n D delta terms.
In particular the possibly large unscaled displacement n delta is never
discarded; its derivatives are small on the Fourier fluctuation scale.
Combine (GP.30), zeta<=1 and (GP.26), then integrate the resulting Gaussian
polynomials on the half-box. This proves all three bounds for T. The half-
box need not give a real integral or a positive integral. QED.

Consequently, for B_0(t)=T(t)/I(t),

\[
 |B_0|\le C,\quad |D_vB_0|\le Cu^{-1/2}|h|,
 \quad |D_vD_wB_0|\le Cu^{-1}|h||g|.
 \tag{GP.31}
\]

This follows directly by differentiating the quotient using (GP.28).

### 6. Exact alias decomposition and its Hessian

Decompose F_j into B and its two outer slabs. Translate the slab
theta_j in [pi,2 pi] by -2 pi e_j and the opposite slab by +2 pi e_j.
Integer atoms acquire no sign, while half-integral atoms acquire -1.
The translated centered integrand is q^n psi_-^n exp(in delta dot theta),
with the additional phase exp(-2 pi i n mu_j) on B_- and its conjugate
on the other half. Hence the exact identity is

\[
 J_n(t)=\tfrac12 I(t)
  \{1+2\mathop{\rm Re}[e^{-2\pi i n\mu_j(t)}q(t)^nB_0(t)]\}.
 \tag{GP.32}
\]

After a local ground translation by ell in Lambda, replace n mu_j by
x_j-n ell_j in this formula. The extra factor has constant modulus one
and has no effect on the derivative estimates. On lattice sites both
phases equal the correct parity sign; away from those sites (GP.32) remains
the identity for the single global interpolation (GP.6).

Let

\[
 E(t)=q(t)^nB_0(t),\qquad P=1+n\varepsilon.
\]

Since Euclidean first and second derivatives of log q are O(epsilon),
(GP.31) gives the fixed-base standardized bounds

\[
 |E|\le Cq^n,\qquad
 |D_vE|\le Cq^nP u^{-1/2}|h|,
 \qquad
 |D_vD_wE|\le Cq^nP^2 u^{-1}|h||g|.
 \tag{GP.33}
\]

In the inner region P<=C beta^2. The sharp part of the decay is

\[
 q^n\le e^{-2n\varepsilon}
       \le \exp[-(A-o(1))n e^{-\gamma\beta}]
       \le \exp[-(Ac-o(1))\beta].
 \tag{GP.34}
\]

The o(1) coefficient is uniform over (GP.17). It is crucial here that
S_H has its smallest leading value at t=0 and that S_I=1+o(1) uniformly
on this shrinking-center region. This controls all inner tilts, rather
than merely the central one.

For a physical direction a_0, set h=Sigma^(-1/2)a_0 as before. Equations
(GP.15), (GP.22) and (GP.33) imply

\[
 |D_x(E\circ t)[a_0]|
       \le Cq^nP|h|/(n\sqrt u),
\]

\[
 |D_x^2(E\circ t)[a_0,a_0]|
       \le Cq^nP^2|h|^2/(n^2u).
 \tag{GP.35}
\]

For the second estimate the inverse-mean correction has standardized
size at most C u^(-1/2)|h|^2 before the n^(-2) factor. Thus it contributes
at most Cq^nP|h|^2/(n^2u), already included in (GP.35). In particular no
inverse-mean second derivative is omitted.

Let

\[
 U(x)=2\mathop{\rm Re}
       [e^{-2\pi i(x_j-n\ell_j)}E(t(x))].
\]

The phase oscillates only in coordinate j, and
|a_{0,j}|<=sqrt(Sigma_jj)|h|. Differentiating it twice using (GP.35) gives

\[
 n|D_x^2U[a_0,a_0]|
 \le Cq^n\left[n\Sigma_{jj}
             +P\sqrt{\Sigma_{jj}/u}+\frac{P^2}{nu}\right]|h|^2.
 \tag{GP.36}
\]

The square of the first derivative obeys

\[
 n|D_xU[a_0]|^2
 \le Cq^{2n}\left[n\Sigma_{jj}+\frac{P^2}{nu}\right]|h|^2.
 \tag{GP.37}
\]

These are the full directional Hessian bounds, including mixed directions;
they are not a collection of coordinatewise second-difference checks.
By (GP.21), Sigma_jj<=C beta^2u. Together with P<=C beta^2,
nu between c beta exp(D beta) and C_0 beta exp(D beta), and (GP.34), the
right-hand coefficients of (GP.36)--(GP.37) are bounded by

\[
              C\beta^5\exp[(D-Ac+o(1))\beta]
                             \longrightarrow0.
 \tag{GP.38}
\]

Also |U|<=Cq^n->0. Thus J_n>0 throughout the inner region by (GP.32), and

\[
 |D_x^2[-\log(1+U)][a_0,a_0]|
                             =o(1)|h|^2/n
 \tag{GP.39}
\]

uniformly in the inner t, all physical directions, and all n in (GP.8).
The square-gradient term in the logarithmic Hessian is included using
(GP.37), and 1+U is uniformly bounded away from zero.

Finally the bounds for I in (GP.28), combined with (GP.15), give

\[
 |D_x^2[-\log I(t(x))][a_0,a_0]|
                           \le C|h|^2/(n^2u)
                           =o(1)|h|^2/n.
 \tag{GP.40}
\]

The Hessian of the Legendre contribution is exactly Sigma^(-1)/n.
Equations (GP.32), (GP.39)--(GP.40) therefore prove, throughout the inner
region and for sufficiently large beta,

\[
                  \nabla^2V_n\succeq\frac1{2n}\Sigma^{-1}.
 \tag{GP.41}
\]

### 7. Global conclusion and the exact scope

Every parameter belongs to the inner or outer region after ground
translation. Both analyses use exactly J_n over F_j, so they prove its
positivity everywhere and the same Hessian inequality everywhere in the
range (GP.8). The full exponential family has Sigma<=CI uniformly in
beta>=1 after reduction to the compact Voronoi cell. Consequently

\[
                 \nabla^2V_n(x)\succeq c_a I/n
                         \quad\hbox{for every real }x.
\]

Its negative exponential is integrable: strong convexity gives a quadratic
lower bound on V_n after subtracting a tangent plane. Changing the common
Gaussian center multiplies the convolution by an exponential affine
function on Lambda, so subtracting that affine function from V_n gives
the exact extension for every common center, with the same modulus.

For n above the upper endpoint in (GP.8), Theorem GU in Part XI supplies
the extension. Thus every n>=c beta exp(gamma beta) is covered. Taking
c down to D/A yields limsup N_rec/(beta exp(gamma beta))<=D/A. The BC lower bound in Part XVIII gives the reverse liminf. This proves (GP.2).

This result identifies only the first global
prefactor. It does not identify the global log(beta) correction or a full
global critical window. The earlier central three-point window need not
determine those finer global terms. The original, different five-dimensional
K5 precision form is not covered by Theorem GP. No change is
made to its unresolved exponent bracket.

### 8. Structural features and proof dependencies

The following features identify the structure and dependencies of the proof:

1. F_j is a genuine centrally symmetric fundamental region for the parity
   dual lattice, and (GP.32) has the correct half-box phases and covolume.
2. The outer estimate uses m_b from actual generating atoms, with relative
   tails and all constants uniform in the Voronoi cell; no derivative of
   the nonsmooth bound m_b is taken.
3. The signed exponential family is normalized by q and centered at mu_-.
   Its difference delta=mu_--mu_+ is kept in (GP.27), and its first and
   second derivatives are controlled through (GP.29)--(GP.30).
4. The standardized t derivatives in (GP.28), (GP.31), and (GP.33) hold
   with their directions fixed at the base point. The inverse-mean chain
   correction is explicitly included in (GP.35) and (GP.40).
5. The directional operator bound (GP.36) uses the chosen coordinate
   a_j=a_*; replacing it with a worst-coordinate Euclidean estimate would
   erase the claimed sharp constant.
6. The proof covers all interpolation points and all n in (GP.8), then
   uses GU above that interval. No central-midpoint sign is used as a
   surrogate for global sufficiency.

The argument is analytic and uses neither numerical search nor numerical certification. The written proof above does not constitute proof-assistant verification.
