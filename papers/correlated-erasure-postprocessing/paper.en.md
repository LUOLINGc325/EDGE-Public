# Causal comparison and critical information in quantum erasure simulation

Stationary entropy, exact Markov thinning, and a finite-poset advice law

# Abstract

Receiver-only simulation of a flagged erasure process has two distinct information constraints: output deadlines restrict access to future erasure flags, while a bounded advice message limits how much foresight can be supplied before the experiment. We give structural and quantitative results for both constraints, preserving the full quantum reference-assisted operational error.

For visible, finite-state, strictly positive stationary Markov masks with no future advice, the online error-complement exponent equals a minimum over all stationary paired processes. The objective is the maximum of the target relative-entropy rate and the sum of the source's causal innovation entropy penalty and irreversible loss. The source penalty conditions on the entire strict joint past; replacing it by a source-marginal divergence or restricting the optimizer to paired first-order Markov chains is not justified. The minimum is attained. Its zero set is exactly the set of processes admitting a stationary zero-loss causal joining, equivalently exact simulation at every finite horizon. Any finite-horizon obstruction therefore forces a strictly positive asymptotic exponent, with an explicit quantitative lower bound. A monotone sequence of finite convex programs converges to the same exponent. These classical variational statements extend to arbitrary finite nonnegative losses under the same positive Markov assumptions.

For binary masks we solve the exact causal simulation question throughout the four-parameter positive Markov family. The antipersistent source regime has an alternating posterior recursion: its contracting branch has two additional inequalities, whereas its expanding branch is feasible only on an exact spectral relation. Exact causal simulation can require more than a time-homogeneous first-order paired Markov joining. Even in this binary family, there is no uniform finite horizon at which failure must first become visible.

Separately, for independent repetitions of an arbitrary fixed finite partially ordered alphabet, we determine the exact critical advice window. If the zero-loss relation is the order, the source and target have the same positive law p, and there is at least one strict comparable pair, a budget nH(p)-c sqrt(n) log(n)+o(sqrt(n) log(n)) gives error tending to 2 Phi(c/sigma_p)-1. The coefficient sigma_p squared is the minimum p-variance of a potential that drops by at least one on every strict order edge. It is the reciprocal of an explicit finite flow minimization and need not equal the variance of the number of retained physical carriers. Antichains have a different boundary scale. An attributed application of the Frenkel–Weiner theorem gives finite exact equivalence with unentangled dimension-bounded quantum advice in the specified single-measurement setting.

The two experiments remain separate. The results do not assert an advice-assisted Markov theorem, a hidden-state causal reduction, efficient general finite-state synthesis, or a general quantum-channel capacity result. Established adaptive testing, causal transport, entropy-rate, source-coding and Gaussian approximation techniques retain their attribution.

# 1. Operational questions and scope

All physical inputs are unknown quantum systems and may be entangled with the tester's reference systems. The receiver cannot encode them before the source erases subsystems, cannot access the source environment, and must respect the declared output deadlines. The visible erasure masks are exogenous. Let delta denote the normalized operational error, using one half of the final trace norm and optimizing against all allowed adaptive testers. We write C=1-delta. This quantity is an error complement or overlap, not a heralded success probability.

The present mathematical parts have different resource contracts.

| Part | Source law | Information available to the receiver | Principal question |
| --- | --- | --- | --- |
| V | Positive stationary finite Markov chain | Present and past visible masks; arbitrary receiver memory | Exact online exponent and its zero set |
| BMC | Positive stationary binary Markov chain | The same causal information, no future advice | Complete exact-simulation parameter region |
| U | Independent repetitions of a fixed finite block law | A bounded message describing the future mask; unlimited independent shared randomness unavailable to the tester | Exact critical advice budget |
| U, quantum-advice corollary | The same independent-block experiment | An unentangled D-dimensional advice system instead of a D-valued message | Finite equality of the two optima under a single receiver measurement context |

The source and target chains in V and BMC start from their own stationary laws. Strict positivity is a substantive hypothesis, used for cut comparisons, continuity of finite-history relative entropies, compactness arguments and total-variation contraction. No hidden Markov state is disclosed by these assumptions: V applies directly only when the observed mask itself is the Markov state. The preceding results for offline hidden-memory comparison and for online cut enclosures are retained, but they do not supply a hidden-state version of the new dichotomy.

For U, the alphabet and loss are fixed as n grows. Correlations among carriers inside one block are arbitrary; different blocks are independent. For every shared seed, the number of possible messages is bounded by M. The seed is independent of the masks and the tester's initial state and is not given to the tester. There is no pre-shared entanglement with the oracle. Later tester inputs may depend on observed outputs; this does not relax the communication bound.

# 2. Main mathematical statements

## 2.1. The stationary causal variational principle

For a causal router W, let

$$
b_W(y^n)=\sum_{x^n}P_n(x^n)W(y^n\Vert x^n)
\exp\!\left[-\sum_{j=1}^n\rho(x_j,y_j)\right],
\qquad C_n=\max_W\sum_{y^n}\min\{Q_n(y^n),b_W(y^n)\}.
$$

For mask loss, rho(x,y)=2 sum_{i in y minus x} log(d_i), the complete finite physical reduction C1 identifies this with the full quantum optimum. For a stationary paired law mu, define

$$
a_P(\mu)=\mathbb E_\mu[-\log P(X_0\mid X_{-1})]
-H_\mu(X_0\mid X_{<0},Y_{<0}),
\qquad b_Q(\mu)=\overline D(\mu_Y\Vert Q).
$$

Theorem V4 proves

$$
E_c=\lim_{n\to\infty}-\frac1n\log C_n
=\min_{\mu\ \mathrm{stationary}}
\max\{a_P(\mu)+\mathbb E_\mu\rho(X_0,Y_0),\ b_Q(\mu)\}.
$$

The candidate mu is not required to have the reference marginals and may have infinite memory. Both deviations are charged by the objective. The proof starts from a single successful submeasure that controls both entropy budgets. Its chronological source divergence retains one-way causality. Periodic stationarization supplies the lower variational bound; the inherited internally causal block exponent and cut comparison supply the reverse bound.

Theorem V5 identifies E_c=0 with exact causal simulation at every finite horizon and with a stationary causal joining supported on zero loss. Corollary V7 converts a finite optimal error delta_T>0 into an explicit strictly positive bound on E_c. Corollary V8 gives increasing finite convex lower approximations, while the inherited O4 supplies finite upper approximations. These statements do not identify a universal finite stopping level.

## 2.2. Exact binary Markov classification

Write u=P(1|0), v=P(1|1), s=Q(1|0), t=Q(1|1), all in (0,1). Exact causal simulation always requires s<=u and t<=v. If v>=u these inequalities suffice. If u>v, put

$$
\kappa=u-v,\qquad b=u-\kappa\frac{v-t}{1-t},\qquad
F(r)=u-\kappa\frac{r-s}{1-s}.
$$

If kappa<=1-s, exactness additionally requires b>=s and F(b)>=s. If kappa>1-s, it instead requires s-t=kappa. These conditions are necessary and sufficient, including equality cases. The source belief conditioned on the output history is forced by the desired exact output law, even when the receiver has arbitrary additional private memory. An output one resets the belief; consecutive zeros iterate F. The alternating orbit explains the two branches.

At (u,v,s,t)=(4/5,1/2,3/5,2/5), exact causal simulation exists but no time-homogeneous first-order paired Markov joining implements it. This does not exclude all finite hidden-state controllers. For the family (4/5,1/2,3/4,9/20+epsilon), every positive sufficiently small epsilon eventually fails, while its first failure horizon diverges as log(1/epsilon)/log(6/5)+O(1). Any prescribed finite inspection horizon can therefore miss a true obstruction. Combined with V5, every member of this failing family has a positive exponent, however late its first obstruction appears.

## 2.3. The finite-poset advice law

Let p_i>0 on a finite partially ordered alphabet. The loss is zero exactly when the output symbol is below the source symbol, and is bounded below by a positive constant on forbidden pairs. If at least one strict order pair exists, define

$$
\sigma_p^2=\min_g\{\operatorname{Var}_p(g):
g_i-g_j\ge1\text{ for }j\prec i\}.
$$

Theorem U proves, for c>=0,

$$
\log M_n=nH(p)-c\sqrt n\log n+o(\sqrt n\log n)
\quad\Longrightarrow\quad
\delta_{n,M_n}\longrightarrow2\Phi(c/\sigma_p)-1.
$$

Its converse applies to every kernel in the full message-bounded code polytope. Its achievability pays for the source type and constructs a matching ordered joint type. The covariance geometry determines sigma_p, while the logarithmic scale comes from the entropy of a sublinear number of changed coordinates. Every strict comparable pair changes one block coordinate, including a jump across several order levels. The coefficient can nevertheless be optimized using cover edges alone.

The Bernoulli coefficient is recovered as sigma_p squared=t(1-t). For a full three-bit support with p_1=p_6=47/100 and all other p_i=1/100, the exact optimum is sigma_p squared=71/625, whereas the variance of the number of surviving carriers is 29/100. Thus the general theorem involves an optimized order potential, not a direct substitution of carrier-count variance. For an antichain the strict-edge mechanism disappears; positive sqrt(n) log(n) savings force C to zero, and a nonuniform law has the usual sqrt(n) information-variance window instead.

# 3. Relation to established work

Quantum channel comparison and comparison of quantum networks have general decision-theoretic and norm-dual formulations [N1]. Our claims concern the precise causal erasure objective under the declared resource restrictions, rather than a new general comparison framework. The complete preceding finite physical reductions, advice polytope, fixed-block exponents and online cut enclosure are included in Appendix I; their original attributions and operational scopes remain in force.

The adversarial Chernoff theorem of Brandao, Harrow, Lee and Peres already handles adaptively chosen distributions from compact convex families [N2]. Its cemetery-state application is used in inherited O3 and hence in V4. The generic adaptive-testing exponent is not a new contribution. The further statement proved here is its exact identification with a stationary objective containing a one-way source-innovation entropy penalty and a target-marginal entropy rate, together with the zero-exponent equivalence and finite obstruction certificate.

Causal optimal transport supplies dynamic programming and posterior-state constructions [N3]. Bicausal transport and transition couplings for stationary Markov chains have finite-state formulations [N4,N5], but they impose different conditional transition restrictions. The BMC example separates our one-way causal class from time-homogeneous first-order paired Markov joinings. Stationary optimal transport and entropy regularization [N6], as well as risk-sensitive variational formulas involving conditional relative entropy [N7], are direct methodological antecedents. We do not claim that stationarization, entropy-rate regularization or a belief state is itself new.

For binary stochastic domination, attractive chains and hidden-chain-to-iid comparison have important earlier exact results [N8,N9]. The attractive branch of BMC is elementary and is not counted as a new general principle. The principal classification here is the antipersistent Markov-to-Markov causal region, including its expanding branch and exact spectral relation. The no-uniform-horizon result follows from that explicit recursion and makes no undecidability claim.

Shared-randomness channel simulation has exact exponents for a prescribed channel under worst-case input total variation [N10]. Randomized quantization with a constrained output distribution already uses mixtures of finite-output deterministic maps [N11]. Those frameworks, source coding, type counting and small-distortion entropy expansions are established. U optimizes a loss-weighted output submeasure capped by the target law, and determines its exact fixed-error order-boundary window. It is not a new derivation of a generic communication/common-randomness tradeoff.

Lei Yu develops large-, moderate- and central-limit results for Strassen transport using empirical types and Gaussian transport [N12]. Those asymptotic tools and convex Gaussian geometry are precedents. The finite-poset statement proved here also enforces a worst-case message cardinality and operates at the zero-loss order boundary; its matching converse, explicit potential coefficient and paid type-code construction supply the specific additional theorem. Regular fixed-distortion normal approximations [N13] cannot simply be substituted at a vanishing boundary distortion without a uniform argument.

Frenkel and Weiner prove equality between the convex classical and quantum storage kernels for a dimension-bounded system with one measurement context per kernel [N14]. The quantum-advice statement in U is an application of that theorem to the finite Bell-test reduction, together with the missing-reference identity. It is an attributed corollary, not a new universal no-advantage theorem. Pre-shared entanglement and extra receiver measurement inputs are excluded.

The comparisons above concern the accessible primary versions and exact models identified in the bibliography. They establish the stated technical distinctions, not worldwide priority. No claim below depends on an unavailable full-text source. In particular, the abstract-only second-order rate-distortion-perception comparison recorded in the accompanying bibliography is not treated as an excluded equivalence.

# 4. Reading route and proof dependencies

For the Markov question, read V0–V5, then the binary classification and its examples. V6–V8 give quantitative and computational consequences. For advice, read U1–U4 for the finite model and geometry, then its converse and type-code construction; the antichain boundary and quantum-advice corollary have separate assumptions.

The inherited material is preserved in Appendix I with its local theorem labels and nested appendices. References such as C1, O3–O4, A1 and A-critical refer to the indicated inherited parts, while V, BMC and U identify the new parts. Historical statements that a preceding version did not cover a result describe that version's scope; the new results change only the scopes explicitly stated here. The complete proofs of the inherited mathematical inputs remain available in the same manuscript. This organization preserves the exact earlier results without counting their length or number as new contribution.

# Part V. Stationary causal entropy and exact Markov comparison

## V0. Model and definitions

Let X and Y be finite nonempty collections of retention masks for a fixed finite set of fresh carriers at each time. Carrier dimensions d_i are fixed and at least two. Let P and Q be strictly positive stochastic matrices on X and Y, respectively, and let pi_P and pi_Q be their unique stationary distributions. The source and target mask trajectories have their stationary Markov laws P_n and Q_n. The receiver sees each present source mask, must return the present target output before the next fresh input, and may have arbitrary quantum memory. No future advice, input access before loss, or source-environment access is added.

Define the nonnegative one-step cost

    rho(x,y) = 2 sum_{i in y minus x} log d_i.

Thus rho(x,y)=0 exactly when y is a subset of x. For a causal classical router W(y^n || x^n), put

    J_W(x^n,y^n) = P_n(x^n) W(y^n || x^n),
    b_W(y^n) = sum_x J_W(x,y) exp(-sum_t rho(x_t,y_t)),
    C_n = max_W sum_y min{Q_n(y), b_W(y)}.

By inherited C1, delta_n=1-C_n is the optimum full quantum adaptive strategy error. C_n is an error complement, not a heralded success probability. By O4 the finite limit E_c=lim_n -(log C_n)/n exists. Strict positivity of P,Q supplies its uniform cut bounds: for example P_{n+m}/(P_n P_m)=P(x_n,z_1)/pi_P(z_1), bounded above and below by positive constants independent of n,m.

Let M_st be all shift-invariant probability measures on the two-sided finite-alphabet sequence space (X times Y)^Z. For mu in M_st and an integer L>=1, define

    a_L(mu) = E_mu D(mu(X_0 | X_{-L:-1},Y_{-L:-1}) || P(X_{-1},.)),
    b_L(mu) = E_mu D(mu(Y_0 | Y_{-L:-1}) || Q(Y_{-1},.)).

Conditional values on null histories do not matter. All logarithms are natural. The a_L and b_L are finite continuous functions of the indicated finite marginals, jointly convex in those marginals, nonnegative, and nondecreasing in L. Indeed each is a linear cross-entropy term minus the relevant conditional Shannon entropy, or equivalently a relative entropy D(mu_{history,next} || mu_history times the fixed transition). Strict positivity of the reference transition makes continuity hold even at zero conditional masses. Conditioning on more history decreases entropy without changing the cross-entropy term.

Set

    a_P(mu) = sup_L a_L(mu),
    b_Q(mu) = sup_L b_L(mu),
    r(mu)   = E_mu rho(X_0,Y_0),
    F(mu)   = max{a_P(mu)+r(mu), b_Q(mu)}.

Equivalently,

    a_P(mu) = E_mu[-log P(X_{-1},X_0)]
              - H_mu(X_0 | the strict joint past),
    b_Q(mu) = E_mu[-log Q(Y_{-1},Y_0)] - h(mu_Y).

These definitions impose neither the source nor target marginals on mu. They are entropy penalties for a tilted stationary joint law. In particular a_P is a causal source-innovation penalty; it is not generally the ordinary relative-entropy rate of mu_X against P.

## Lemma V1. A finite successful-submeasure entropy budget

For each n and causal W with positive overlap C, there is a probability measure R on paired length-n paths satisfying

    D(R || J_W) + E_R sum_t rho(X_t,Y_t) <= -log C,       (V1a)
    D(R_Y || Q_n) <= -log C.                             (V1b)

Proof. Let A(x,y)=J_W(x,y) exp(-sum rho), b(y)=sum_x A(x,y), and z(y)=min{Q_n(y),b(y)}. On b(y)>0 define

    R(x,y) = A(x,y) z(y)/(C b(y)),

and set it to zero otherwise. Its total mass is one and R_Y=z/C. Therefore

    D(R||J_W)+E_R sum rho
       = -log C + E_R log(z(Y)/b(Y)) <= -log C,

while R_Y<=Q_n/C gives (V1b). Zero terms are interpreted only on the positive support of R. This also proves finiteness of both divergences. QED.

## Lemma V2. The source budget retains causality

For any R supported on a causal reference J_W=P_n W,

    D(R||J_W) >= D(R_{X_1}||pi_P)
      + sum_{t=2}^n E_R D(R(X_t | X_{< t},Y_{< t}) || P(X_{t-1},.)).

Proof. Apply the chain rule in the chronological order X_1,Y_1,X_2,Y_2,... . The source transition of J_W is pi_P at t=1 and P(X_{t-1},.) thereafter. Its output transition is W_t(.|X_{<=t},Y_{< t}). The chain rule also contains the nonnegative output divergences from the corresponding R-conditionals to W_t. Dropping precisely those terms gives the displayed inequality. This argument does not replace a history-dependent receiver by a pair-state Markov receiver. QED.

## Lemma V3. Stationary extraction from subexponential or exponential overlap

Let W_n attain C_n and apply V1 to obtain R_n. Write e_n=-(log C_n)/n. There exists a stationary measure mu such that

    a_P(mu)+r(mu) <= E_c,       b_Q(mu) <= E_c.           (V3)

Proof. Sample a paired word of length n with law R_n, repeat that word periodically in both time directions, and choose its origin uniformly among its n positions. Call the resulting stationary measure nu_n. Its one-site cost is exactly E_{R_n}(sum rho)/n.

Fix L>=1. A length-L past crosses the seam of the sampled word at at most L origins. At every other origin t, conditional data processing gives

    E D(R_n(X_t | X_{t-L:t-1},Y_{t-L:t-1}) || P(X_{t-1},.))
      <= E D(R_n(X_t | X_{< t},Y_{< t}) || P(X_{t-1},.)).

The same reduction of conditioning holds for the target divergence. Joint convexity of relative entropy allows the uniform mixture over origins to be moved outside either finite-history divergence. Put p_min=min P and q_min=min Q. A seam origin contributes at most log(1/p_min), respectively log(1/q_min), because the conditional entropy is nonnegative. V1 and V2 consequently imply

    a_L(nu_n)+r(nu_n) <= e_n + (L/n) log(1/p_min),
    b_L(nu_n)         <= e_n + (L/n) log(1/q_min).       (V4)

For the first inequality keep the entire nonnegative cost term from V1 while retaining only the interior source-divergence terms from V2. For the second use the ordinary chronological chain rule of D((R_n)_Y||Q_n).

The set of stationary finite-alphabet measures is compact in the topology of finite-dimensional marginals. Along a subsequence nu_n converges to mu. Continuity of every finite-history functional and of r, followed by n to infinity in (V4), proves the bounds for every L. Taking the supremum in L proves (V3). QED.

## Theorem V4. Exact stationary variational formula

Under V0,

    E_c(P,Q) = min_{mu in M_st}
                   max{a_P(mu)+E_mu rho(X_0,Y_0), b_Q(mu)}.      (V5)

The minimum is attained. The minimizing measure is not asserted to be a first-order or finite-order Markov law on paired masks.

Proof of the lower bound and attainment. V3 produces a stationary mu with F(mu)<=E_c, so min F<=E_c. Independently, a_P and b_Q are suprema of continuous finite-history functions, hence lower semicontinuous; r is continuous. Compactness of M_st gives attainment of min F.

Proof of the upper bound. Fix any stationary mu and an integer k. Let R=mu_{1:k}. Define W^mu_t to be R(Y_t|X_{<=t},Y_{< t}), with arbitrary values at null histories. This is an admissible causal router. Let J=P_k W^mu. Its source transition is P, so the exact chronological chain-rule identity is

    D(R||J) = D(mu_{X_1}||pi_P) + sum_{t=2}^k a_{t-1}(mu).    (V6)

All output divergences vanish by construction. Let b be this router's weighted success vector. The log-sum inequality, applied to A=J exp(-sum rho), gives

    D(R_Y||b) <= D(R||A)
               = D(R||J) + k r(mu).                          (V7)

Inherited O3 minimizes max{D(r||Q_k),D(r||b)} over r and the causal success polytope. Taking r=R_Y and this b shows

    E_k^c <= max{D(mu_{Y_1:k}||Q_k), D(R||J)+k r(mu)}.        (V8)

The other exact chain-rule identity is

    D(mu_{Y_1:k}||Q_k)
      = D(mu_{Y_1}||pi_Q) + sum_{t=2}^k b_{t-1}(mu).          (V9)

Initial divergences are bounded constants, since pi_P and pi_Q are positive. Cesaro convergence of the bounded monotone finite-history terms gives D(R||J)/k to a_P(mu) and D(mu_Y1:k||Q_k)/k to b_Q(mu). O4 gives E_c <= (E_k^c+h_-)/k with a fixed cut constant h_-. Divide (V8) by k and let k tend to infinity to obtain E_c<=F(mu). This holds for every stationary mu, proving equality. QED.

This proof uses the inherited finite-block exponent as an ingredient, including its established adversarial-Chernoff attribution. It adds an exact variational characterization in terms of stationary joint laws while preserving the one-sided causal information constraint. Stationarization and entropy chain rules themselves are established tools, not new claims of this manuscript.

## Theorem V5. Complete zero/exponent dichotomy for visible positive Markov masks

The following are equivalent:

1. E_c(P,Q)=0.
2. There is a stationary joint process (X_t,Y_t) such that Y_t is a subset of X_t almost surely, Y has stationary Markov law Q, and for every finite joint past the conditional source transition is P(X_{t-1},.).
3. At every finite horizon n the target is exactly simulable by a causal receiver: C_n=1 and delta_n=0.

Consequently, if exact causal simulation fails at even one finite horizon, then E_c>0 and

    1-delta_n = exp(-n E_c+o(n)).                            (V10)

Proof. If E_c=0, an attaining mu from V4 has a_P=b_Q=r=0 because all three terms are nonnegative. Since dimensions are at least two, r=0 imposes the inclusion support. Each a_L=0 imposes the reference source transition even after conditioning on that length of the joint past. Each b_L=0 imposes the target transition after conditioning on its own past. Stationarity and uniqueness of the stationary distributions of positive P,Q give the required source and target one-site marginals; all finite trajectory laws then follow by the chain rule.

For every n, factor the restriction of this mu in the chronological order. Its source factors are pi_P,P,...,P and its remaining output factors define a causal W_t using only the observed prefix. The restriction is therefore P_n W, has target marginal Q_n, and is supported on inclusion at every time. Inherited C2 gives exact simulation. No hidden initial state or access to a future mask is supplied. Conversely, exact simulation at every horizon gives C_n=1 and E_c=0. The exponential assertion is the definition of the already existing limit. QED.

Scope restriction. This theorem is for visible finite Markov masks, with strictly positive transitions. The preceding, more general exponent theorem for HMMs with strictly positive hidden transitions still holds, but V5 is not extended to a hidden observed process by pretending that its hidden state is visible. No universal finite bound on the first obstructed horizon is claimed.

## Lemma V6. Converting a stationary entropy budget to a finite causal approximation

Let theta_P=max_{x,x'} TV(P(x,.),P(x',.))<1 and define A_P=1/(1-theta_P). Define theta_Q,A_Q similarly. For a stationary mu with

    a_P(mu)<=e, b_Q(mu)<=e, r(mu)<=e,

and any T>=1, there exists an admissible source-P causal router with operational error at most

    (A_P+A_Q+2T-2) sqrt(e/2) + T e.                        (V11)

Proof. Let m_X be the source one-site marginal under mu. Stationarity and Pinsker's inequality give

    TV(m_X,m_X P)<=sqrt(a_1(mu)/2)<=sqrt(e/2).

The total-variation contraction coefficient of P yields

    TV(m_X,pi_P)<=A_P sqrt(e/2).                           (V12)

On length T use the output conditionals of mu but replace the source initial law by pi_P and its chronological source transition at each later step by P. Denote this realizable joint law by nu=P_T W. Sequential telescoping in total variation, with the reference prefix distributed as mu, gives

    TV(mu_{1:T},nu)
      <= TV(m_X,pi_P)
         +sum_{t=2}^T E_mu TV(mu(X_t|joint prefix),P(X_{t-1},.))
      <= (A_P+T-1) sqrt(e/2).                             (V13)

Each summand is bounded by Pinsker followed by Jensen and a_{t-1}<=e. The same argument, applied to the target marginal and Q, gives

    TV(mu_{Y_1:T},Q_T)<=(A_Q+T-1) sqrt(e/2).              (V14)

For a paired law lambda define B_lambda(y)=sum_x lambda(x,y)exp(-sum rho). The map lambda to sum_y min{Q_T(y),B_lambda(y)} changes in either direction by at most TV(lambda,lambda') when lambda and lambda' are probability laws: the positive part of a weighted pushforward of lambda-lambda' has mass at most the positive part of lambda-lambda'. Also B_mu<=mu_Y and

    sum_y (mu_Y(y)-B_mu(y))
       =E_mu[1-exp(-sum rho)]<=T r(mu)<=T e.

Thus the complement of the error of nu is at least

    1-TV(mu_Y,Q_T)-T e-TV(mu,nu).

Use (V13)–(V14). C1 turns this into the full quantum operational statement (V11). QED.

## Corollary V7. An explicit positive exponent from one finite LP obstruction

Suppose the inherited finite causal LP gives delta_T>0. Put

    B_T=(A_P+A_Q+2T-2)/sqrt(2).

Then

    E_c >= [2 delta_T /
               (B_T+sqrt(B_T^2+4T delta_T))]^2 > 0.           (V15)

Proof. Apply V6 to an attaining mu in V4 with e=E_c. The sharper joint budget a_P+r<=E_c in particular implies all three separate inequalities required there. Since delta_T is the minimum error, delta_T<=B_T sqrt(E_c)+T E_c. Solve the nonnegative quadratic in sqrt(E_c); rationalizing its root gives (V15). QED.

The bound is conservative and is not presented as the exact positive exponent. It certifies every finite obstruction without confusing a finite-horizon overlap C_T with the repeated-block exponent E_T^c. For positive rational transition matrices, fixed integer carrier dimensions, and a certified rational LP gap delta_T, all inputs of this strictly positive bound are finite and explicit.

## Corollary V8. A monotone finite convex hierarchy

Use the hypotheses and notation of V0. Put Z=X times Y. For L>=1 let Gamma_L be the polytope of probability vectors gamma on Z^(L+1) whose first-L and last-L marginals agree. Interpret the last coordinate as time zero and the preceding coordinates as times -L,...,-1. Define a_L(gamma), b_L(gamma), and r(gamma) by the finite formulas in V0 and set

    m_L = min_{gamma in Gamma_L}
              max{a_L(gamma)+r(gamma), b_L(gamma)}.

Each is a finite-dimensional convex optimization over a compact polytope, with a continuous objective. Its optimum is attained, and

    0 <= m_1 <= m_2 <= ... <= E_c,
    lim_{L -> infinity} m_L = E_c.                         (V16)

Together with O4, this gives finite-dimensional lower and upper approximations to the same online exponent. This statement supplies neither a uniform convergence rate for m_L nor a polynomial-time algorithm in L. It does not assert that any global optimizer in V4 is a first-order paired Markov chain.

Proof. The functions a_L and b_L are sums of a linear cross-entropy and a negative conditional entropy. The reference transitions are strictly positive, so these expressions extend continuously to all zero-mass faces; they are convex in gamma. The cost r is linear. Gamma_L is nonempty, for example by taking any iid joint process, so the minimum exists.

Every gamma in Gamma_L is the (L+1)-block marginal of a stationary process on Z. To prove this explicitly, let h be the common L-block marginal. On a history z_1,...,z_L of positive h-mass, append z with probability gamma(z_1,...,z_L,z)/h(z_1,...,z_L) and shift the history left by one position. On a zero-mass history select any stochastic transition of this shift-and-append form. The balance equations defining Gamma_L show that h is invariant for this history chain; a positive-mass history has no positive probability of entering a history of h-mass zero. Starting the finite history chain in h and reading its successive last symbols yields the required stationary process, including its two-sided stationary extension. Consequently every finite minimizer can be extended to some stationary mu_L, with the stated a_L, b_L, and r. Such an extension need not attain the infinite-history target penalty b_Q.

Projection of Gamma_(L+1) onto its last L+1 coordinates belongs to Gamma_L. Conditioning on an additional joint past coordinate can only increase a_L, and conditioning on an additional target past coordinate can only increase b_L. The cross-entropy and one-site cost terms are unchanged. Thus m_L<=m_(L+1). Every stationary mu in V4 supplies a feasible finite marginal and a_L(mu)+r(mu)<=a_P(mu)+r(mu), b_L(mu)<=b_Q(mu), giving m_L<=E_c.

Let m_infinity=lim_L m_L, and extend an optimizer at each level to stationary mu_L as above. Compactness gives a subsequence L_j tending to infinity for which mu_(L_j) converges in every finite marginal to a stationary mu. For each fixed k and all L_j>=k,

    a_k(mu_(L_j))+r(mu_(L_j)) <= m_(L_j),
    b_k(mu_(L_j)) <= m_(L_j).

Continuity gives the same inequalities at mu with right side m_infinity. Taking the supremum over k shows F(mu)<=m_infinity. V4 gives E_c<=F(mu)<=m_infinity, proving equality and (V16). QED.

In particular, a strictly positive m_L certifies a positive exponent. If E_c>0, some finite level eventually has m_L>0. The implication is qualitative: no parameter-independent finite stopping level is implied. BMC-H exhibits a related lack of a uniform exact-simulation inspection horizon, even in dimension two.

## Corollary V9. Transfer to general finite nonnegative loss

The stationary formula V4, the zero/exponential dichotomy V5, the finite-obstruction bound V7, and the convex hierarchy V8 also hold for arbitrary nonempty finite alphabets X,Y and any fixed finite loss rho:X times Y -> [0,infinity), with the following purely classical operational definition:

    C_n = max_{causal W} sum_y min{Q_n(y),
                      sum_x P_n(x) W(y||x) exp(-sum_t rho(x_t,y_t))}.

The positive stationary Markov hypotheses on P,Q remain unchanged. In the zero-exponent equivalence, replace mask inclusion by the zero-loss relation R={(x,y):rho(x,y)=0}. Exactness means C_n=1. This corollary is a weighted causal comparison theorem; its quantum interpretation requires the separately proved physical reduction for mask loss.

Proof. The finite kernel set is compact, and every loss weight lies in (0,1]. For a fixed block size, the possible weighted output vectors form a compact convex subprobability polytope. Repetition is governed by the same adaptive-testing theorem used in O3, with the same cemetery-state reduction. The likelihood-ratio cut comparison uses only positivity of the reference Markov laws, positivity of the weights, and monotonicity of minimum; thus the existence and block enclosure of O4 apply to this definition as well. No quantum premise is used for these classical statements.

All steps V1–V4 then use only the chronological factorization P_n W, finite relative entropy against positive P,Q, bounded continuous one-site rho, and the block enclosure. Their proofs apply unchanged. In V5, nonnegativity makes r=0 equivalent to support on R; C_n=1 forces both a full-mass output marginal and zero accumulated loss, and conversely such a causal coupling gives C_n=1. V6 uses only exp(-rho)<=1 and 1-exp(-sum rho)<=sum rho, so V7 remains valid. The proof of V8 is identical. QED.

No extension to unbounded alphabets, infinite losses, nonpositive Markov references, hidden source states, or receiver input-dependent erasures is asserted by V9.

# Part BMC. Complete causal thinning of binary Markov processes

## 2. Model and notation

Let the source mask process be the stationary Markov chain on `{0,1}` with

$$
 P(1\mid0)=u,\qquad P(1\mid1)=v,
 \qquad 0< u,v<1.
$$

The target chain has

$$
 Q(1\mid0)=s,\qquad Q(1\mid1)=t,
 \qquad 0< s,t<1.
$$

The stationary survival probabilities are

$$
 \pi={u\over1-v+u},\qquad
 \tau={s\over1-t+s}.
$$

At each time the receiver sees the current source mask, must output before the next input arrives, and may use all past masks and private memory. Exact simulation requires `Y_j ≤ X_j` almost surely. These masks represent a fixed carrier of any dimension `d≥2`; by inherited C1/C2, arbitrary quantum memory does not enlarge this exact-simulation region.

## 3. Complete finite criterion

**Theorem BMC (all-parameter exact causal simulation).** Exact simulation is possible for every finite horizon if and only if the following conditions hold.

1. In every case,

   $$
   s\le u,\qquad t\le v. \tag{B1}
   $$

2. If `v≥u`, no further condition is needed.

3. If `u>v`, put

   $$
   \kappa=u-v>0,\quad d_0=1+\kappa,
   \quad b=u-\kappa{v-t\over1-t},
   \quad F(r)=u-\kappa{r-s\over1-s}.
   \tag{B2}
   $$

   If `κ≤1−s`, require additionally

   $$
   b\ge s,\qquad F(b)\ge s. \tag{B3}
   $$

   If `κ>1−s`, require instead the exact relation

   $$
   s-t=\kappa. \tag{B4}
   $$

For rational transition probabilities this is a finite exact decision procedure using rational comparisons. No finite-horizon truncation or spectral approximation is part of the criterion.

In the contracting/nonexpanding branch, (B3) can equivalently be written

$$
0\le b-s\le{(u-s)(1-s)\over\kappa}.
\tag{B5}
$$

The expanding branch is a thin equal-eigenvalue set: (B4) is exactly `t−s=v−u`, equality of the nontrivial eigenvalues of the two transition matrices. It is not legitimate to replace this equality by an approximate tolerance for exact simulation.

### Proof: necessary row bounds

Under an exact ordered coupling, an all-zero source word forces an all-zero target word. Therefore, for every `n`,

$$
(1-\pi)(1-u)^{n-1}\le(1-\tau)(1-s)^{n-1}.
$$

Since both stationary masses are strictly positive, taking `n→∞` gives `s≤u`. Similarly an all-one target word forces an all-one source word, so

$$
\tau t^{n-1}\le\pi v^{n-1},
$$

and hence `t≤v`. These are necessary for even noncausal domination. They imply `τ≤π`, since the stationary survival probability is increasing in both transition probabilities.

### Proof: the unique predictive belief recursion

For a target history before time `j`, write

$$
r=\Pr\{X_j=1\mid Y_{< j}\},
$$

and let `q` denote the target's required next survival probability: `q=τ` initially, `q=t` after a target one, and `q=s` after a target zero. Exact ordered simulation forces

$$
\Pr\{X_j=1,Y_j=1\mid Y_{< j}\}=q.
$$

Thus it is possible at this history only if `r≥q`. On output `Y_j=1`, the source current state is exactly one, so the next predictive belief equals `v`. On output zero, Bayes' rule and the Markov source property give

$$
r_{\rm next}=u+(v-u){r-q\over1-q}.
\tag{B6}
$$

The source transition conditional on its current state is still `P` after conditioning on the joint observed past: the source is exogenous and the router is causal. This is the only Markov reduction used. No assertion about first-order Markovization of the entire pair process is made.

Crucially, (B6) is forced for every exact causal router, including routers with arbitrary additional private memory. It is derived from the joint mass of `X_j,Y_j` conditional only on target history, not from an assumption that the router itself depends on this belief alone.

Conversely, whenever the recursively generated beliefs satisfy `r≥q`, the explicit causal rule

$$
\Pr\{Y_j=1\mid X_j=1,Y_{< j}\}=q/r,
\qquad
\Pr\{Y_j=1\mid X_j=0,Y_{< j}\}=0
\tag{B7}
$$

realizes the required target conditional law. Induction gives all target finite-dimensional distributions and the update (B6).

### Proof: attractive source

If `v≥u`, (B1) permits a standard monotone one-step transition coupling. The only allowed pairs are `(0,0),(1,0),(1,1)`. Their required Bernoulli comparisons are respectively `u≥s`, `v≥s`, and `v≥t`; the middle comparison follows from `v≥u≥s`. The initial stationary probabilities are ordered. Repeating the ordered transition coupling proves sufficiency. This familiar attractive-chain argument should not be presented as a novel contribution.

### Proof: antipersistent source

Suppose `κ=u−v>0`. Once a target one is seen, the next predictive source belief is `v`; the condition `t≤v` handles that next decision. If the next output is zero, the following predictive belief equals `b` in (B2). Each additional zero then applies the same affine map `F`. Since all target transition probabilities are positive, every finite string `1 0^m` has positive target probability. Hence every point of the orbit

$$
r_n=F^n(b),\qquad n\ge0,
\tag{B8}
$$

must be at least `s`.

The unique fixed point is

$$
r_*={u-vs\over d_0-s},
\qquad
r_*-s={(u-s)(1-s)\over d_0-s}\ge0.
\tag{B9}
$$

The denominator is strictly positive because `d_0>1>s`. The orbit is exactly

$$
r_n=r_*+\left(-{\kappa\over1-s}\right)^n(b-r_*).
\tag{B10}
$$

If `κ/(1−s)≤1`, the entire orbit lies in the closed interval with endpoints `b` and `F(b)`. This follows directly from the alternating, nonincreasing absolute deviations in (B10); when the multiplier is `−1`, the orbit simply alternates between the two endpoints. Consequently its nonnegativity relative to `s` is equivalent to (B3).

If `κ/(1−s)>1`, any nonzero `b−r_*` produces one parity of iterates tending to `−∞`, so feasibility forces `b=r_*`. Conversely a fixed orbit is feasible by (B9). The exact algebraic identity

$$
b-r_*={\kappa(1-v)(\kappa-s+t)\over(1-t)(d_0-s)}
\tag{B11}
$$

shows that `b=r_*` is equivalent to (B4).

It remains to handle histories before the first target one. Initially `r=π`, and `τ≤π` has already been proved. After an initial zero, the predictive belief is

$$
a=u-\kappa{\pi-\tau\over1-\tau}.
$$

A direct substitution gives

$$
a-r_*={s\over d_0}(b-r_*).
\tag{B12}
$$

Since `0< s/d_0<1`, every iterate `F^n(a)` is a convex combination of `F^n(b)` and `r_*`. Thus feasibility of the post-one orbit implies feasibility of every initial all-zero history. All possible target histories have now been covered. Rule (B7) proves sufficiency, and the forced recursion proves necessity. ∎

## 4. Explicit separation from transition couplings

Take

$$
(u,v,s,t)=\left({4\over5},{1\over2},{3\over5},{2\over5}\right).
\tag{B13}
$$

Here

$$
\pi={8\over13},\quad\tau={1\over2},\quad
\kappa={3\over10},\quad {\kappa\over1-s}={3\over4},
\quad b={3\over4},\quad F(b)={11\over16},\quad r_*={5\over7}.
$$

All conditions of Theorem BMC hold, so there is exact causal simulation at every horizon. Yet no ordered transition coupling whose two one-step conditional marginals are `P` and `Q` at every pair state exists in stationary operation. Such a coupling has

$$
\Pr\{X=1,Y=0\}=\pi-\tau={3\over26}>0.
$$

At that pair, the target would require next survival probability `s=3/5`, while the source provides only `v=1/2`; ordered next states are impossible.

This exclusion applies to the usual bicausal/transition-coupling restriction, not to every finite-state randomized controller. The latter stronger exclusion is not proved here.

### A stronger, still precisely scoped history requirement

For the same parameters, no time-homogeneous first-order Markov law on the pair `(X_j,Y_j)` can be both an exact causal ordered joining and have the stated stationary target law. Here is a direct argument, avoiding an unwarranted generic Markovization claim.

Suppose such a pair law existed. At `Y_j=0`, write `α=Pr(X_j=1|Y_{≤j})`. Its next target survival probability, under a fixed pair transition kernel, has the form

$$
h_0+(h_1-h_0)\alpha,
$$

where `h_x=Pr(Y_{j+1}=1|X_j=x,Y_j=0)`. Causality and order require `h_1≤v` and `h_0≤u`. The forced belief orbit (B10) has distinct values after two different positive-probability zero-run lengths, because `b≠r_*` and the multiplier is neither zero nor one. Since `v≠u`, the corresponding `α=(r_{\rm next}-u)/(v-u)` values are also distinct. The target conditional probability must equal `s` at both histories, forcing `h_0=h_1=s`. This contradicts `h_1≤v< s`.

The proof relies on time-homogeneous first-order Markovity of the full pair law. It does not exclude a larger finite hidden controller state, time-inhomogeneous pair kernels, or the explicit full-history causal construction.

## 5. A finite-horizon failure despite both row bounds

Let

$$
(u,v,s,t)=\left({9\over10},{1\over10},{4\over5},{1\over20}\right).
\tag{B14}
$$

Both `s≤u` and `t≤v` hold, and the stationary source survival probability `1/2` exceeds the target `16/35`. However

$$
b={163\over190},\qquad F(b)={127\over190}<{4\over5}.
$$

After the positive-probability target prefix `100`, the fourth output would require survival probability `4/5` but the source conditional survival probability is only `127/190`. Exact causal simulation therefore fails already at horizon four. The contradiction is independent of the carrier dimension `d≥2` and of quantum memory size.

## 6. The expanding equal-eigenvalue branch is nonempty

For

$$
(u,v,s,t)=\left({4\over5},{1\over2},{3\over4},{9\over20}\right),
$$

one has `κ/(1−s)=6/5>1` but `s−t=κ=3/10`. The post-zero belief is the fixed point `b=r_*=17/22`, and exact simulation succeeds. Perturbing `t` off this equality while remaining in the expanding regime eventually makes one parity of the zero-run belief sequence infeasible. This is an exact feasibility boundary, not a discontinuity claim about finite-horizon error: for any fixed horizon the LP value remains continuous in the parameters.

## 7. No uniform finite verification horizon, even for two states

**Corollary BMC-H (arbitrarily late finite obstructions).** There is no integer `N` that decides exact causal simulation for all strictly positive stationary binary Markov source/target pairs by testing only horizons through `N`.

Fix

$$
u={4\over5},\quad v={1\over2},\quad s={3\over4},
\quad t={9\over20}+\varepsilon,\qquad 0<\varepsilon<{1\over20}.
\tag{B15}
$$

The row bounds (B1) hold throughout this interval. The expanding multiplier is `q=κ/(1−s)=6/5`, and

$$
r_*={17\over22},\qquad r_*-s={1\over44},\qquad
A_\varepsilon=b-r_*={60\varepsilon\over121-220\varepsilon}>0.
\tag{B16}
$$

At `ε=0`, the equal-eigenvalue condition holds and all target histories are feasible with strictly positive local slack: `π−τ=1/26`, `v−t=1/20`, and `r_*−s=1/44`. For each fixed finite horizon there are only finitely many target prefixes. Their forced beliefs and required probabilities vary continuously with `ε`, so all remain feasible for sufficiently small positive `ε`. The constructive rule (B7) then gives exact finite-horizon quantum simulation. Yet any `ε>0` violates (B4), so exact simulation eventually fails. This proves the absence of a universal finite horizon.

The lateness can be quantified exactly. Define `n(A)` as the smallest positive odd integer satisfying

$$
\left({6\over5}\right)^{n(A)}A>{1\over44}.
\tag{B17}
$$

The post-one zero-run orbit first violates `r≥s` at index `n(A_ε)`. The initial all-zero orbit has the smaller deviation `(15/26)A_ε`, by (B12). Therefore the first failing horizon is

$$
T_{\rm fail}(\varepsilon)
=\min\left\{n(A_\varepsilon)+3,
             n\!\left({15\over26}A_\varepsilon\right)+2\right\}.
\tag{B18}
$$

To verify the indexing, `b` is the prediction at time three after the prefix `10`; `F^n(b)` is used at time `n+3`. The initial prediction `a` is used at time two after the prefix `0`; `F^n(a)` is used at time `n+2`. An output one resets the next prediction to `v`, so no other history can produce an earlier new kind of obstruction. The first required probability `τ` and every step immediately after one remain feasible by the row bounds. Positive-parity deviations cannot create the first feasibility failure because a valid preceding update always maps to the probability interval `[v,u]`.

Consequently,

$$
T_{\rm fail}(\varepsilon)
={\log(1/\varepsilon)\over\log(6/5)}+O(1)
\qquad(\varepsilon\downarrow0).
\tag{B19}
$$

The `O(1)` accounts for fixed multiplicative constants, integer rounding and parity; it is uniform for sufficiently small positive `ε`. For example, `ε=1/100` gives `A_ε=1/198`, `n(A_ε)=9`, `n((15/26)A_ε)=13`, and hence exact feasibility through horizon eleven followed by failure at horizon twelve. This exact statement can be checked using rational recurrence and does not depend on a floating logarithm calculation.

By the general positive-Markov exponent dichotomy V5, every `ε>0` in this family has a strictly positive asymptotic optimal error-complement exponent, despite exact simulation on an arbitrarily long prescribed finite prefix. This exponent consequence uses V5; the absence of a uniform finite feasibility horizon is proved directly by the posterior recursion above.

## 8. Implementation and limits

The criterion has a fixed number of rational comparisons. A feasible receiver maintains the current predictive belief or the time since the last output one and applies (B7). For rational data, the affine update has numerator and denominator bit lengths growing at most linearly with the horizon, so an exact finite-horizon implementation has polynomial arithmetic bit complexity. This does not solve the optimal nonzero-error exponent or establish a polynomial algorithm for general alphabet Markov processes.

No claim is made about the minimal size of a finite hidden controller, the same classification with hidden source observations, or a closed formula for every positive exponent. The finite-obstruction bound is supplied separately by V7.

# Part U. The critical advice window for finite partial orders

## 1. Abstract finite problem and definitions

Let $\mathcal X=\{1,\ldots,k\}$, let $p_i>0$, and let $\preceq$ be a partial order on $\mathcal X$. Fix a loss $\rho(i,j)\ge0$ such that

$$
\rho(i,j)=0\quad\Longleftrightarrow\quad j\preceq i.
$$

There is a fixed $\gamma>0$ with $\rho(i,j)\ge\gamma$ on every forbidden pair, since the alphabet is finite. Infinite forbidden losses can also be allowed, with weight zero. The positive numerical values of forbidden losses will not enter the critical coefficient.

For words $s,a\in\mathcal X^n$, put $\rho_n(s,a)=\sum_{r=1}^n\rho(s_r,a_r)$. Let $\mathcal H_M$ be all maps $h:\mathcal X^n\to\mathcal X^n$ with at most $M$ distinct values. A permissible kernel is any convex mixture

$$
W(a\mid s)=\sum_h\lambda_h\mathbf 1\{a=h(s)\},\qquad
\lambda\in\Delta(\mathcal H_M).
$$

Define

$$
b_a(W)=\sum_s p^{\otimes n}(s)W(a\mid s)e^{-\rho_n(s,a)},
\qquad
C_{n,M}=\max_W\sum_a\min\{p^{\otimes n}(a),b_a(W)\}.
\tag{U1}
$$

This is precisely A1 when the source and target block laws coincide, $\mathcal X$ is the positive support of the block survival-mask law, $a\preceq s$ means set inclusion, and $\rho(s,a)=2\log d_{a\setminus s}$. The maximum exists because the polytope is finite.

Let

$$
\mathcal E=\{(i,j):j\prec i\},\qquad b_{ij}=e_i-e_j.
$$

**Every strict comparable pair is included.** A transition across several levels still changes one block symbol, so its combinatorial cost below is one changed coordinate. No replacement by a Hasse-diagram cost is assumed.

Suppose $\mathcal E\ne\varnothing$. For $v$ with $\sum_i v_i=0$, define

$$
\|v\|_p^2=\sum_i v_i^2/p_i.
$$

The geometric coefficient and its equivalent variance are

$$
\kappa_p^2=\min_{f\ge0,\,\sum_{e\in\mathcal E}f_e=1}
 \Big\|\sum_e f_e b_e\Big\|_p^2,
\tag{U2}
$$

$$
\sigma_p^2=\min\left\{\operatorname{Var}_p(g):
 g_i-g_j\ge1\text{ whenever }j\prec i\right\}.
\tag{U3}
$$

These are finite-dimensional convex quadratic programs. They satisfy
$0<\kappa_p<\infty$, $0<\sigma_p<\infty$, and

$$
\sigma_p^2=\kappa_p^{-2}.
\tag{U4}
$$

The convention that potentials are centered by $\sum_i p_i g_i=0$ makes the minimizing potential unique. The minimizing divergence vector in U2 is unique, although the edge flow need not be.

### Proof of U4, with exact primal-dual witnesses

Write $D=\operatorname{diag}(p)$, and let $v_*$ be the unique closest point to zero in the compact convex hull of the $b_e$, in the $D^{-1}$ norm. A strict topological ranking $r$ exists with $r_i-r_j\ge1$ on each edge. Consequently $r\cdot v\ge1$ on this convex hull, so it does not contain zero and $\kappa_p=\|v_*\|_p>0$.

The first-order optimality condition gives

$$
v_*^TD^{-1}b_e\ge v_*^TD^{-1}v_*=\kappa_p^2
\quad(e\in\mathcal E).
$$

Thus $g_*=D^{-1}v_*/\kappa_p^2$ is feasible in U3. Its mean is zero because $\sum_i(v_*)_i=0$, and its variance is $\kappa_p^{-2}$. Conversely, for any feasible centered $g$ and any minimizing edge mixture $f_*$,

$$
1\le\sum_e(f_*)_e(g_i-g_j)=g\cdot v_*
\le\sqrt{\operatorname{Var}_p(g)}\,\|v_*\|_p.
$$

This proves U4 and gives exact certificates in both directions. Moreover, every edge used with positive $(f_*)_e$ has $(g_*)_i-(g_*)_j=1$.

Although all strict comparable pairs belong in the model and in the joint-type count, the optimizer in U2 can in fact be supported on Hasse edges. If a non-cover edge has positive flow, replace that flow by the same amount along a cover path. This preserves its divergence and strictly increases its total edge mass. Renormalizing the enlarged flow to total mass one strictly decreases the divergence norm, contradicting minimality. Equivalently, unit potential gaps on cover edges imply a gap at least the path length on every non-cover edge; such an edge cannot satisfy the equality required for positive optimal flow. This computational simplification does not assign a multi-coordinate cost to a single non-cover transition. No example claiming that non-cover edges are necessary for the optimal coefficient is valid.

## 2. Main theorem

**Theorem U (finite-poset critical law).** Assume $\mathcal E\ne\varnothing$, fix $c\ge0$, and let the integer message bounds obey

$$
\log M_n=nH(p)-c\sqrt n\log n+o(\sqrt n\log n).
\tag{U5}
$$

Then the optimum U1 satisfies

$$
\lim_{n\to\infty} C_{n,M_n}
=2\Phi(-c\kappa_p)
=2\Phi(-c/\sigma_p).
\tag{U6}
$$

For the original quantum task, therefore,

$$
\delta_{n,M_n}\longrightarrow2\Phi(c/\sigma_p)-1.
\tag{U7}
$$

All forbidden losses may be changed arbitrarily while keeping them bounded below by some fixed positive number; U6 is unchanged. In particular, the leading coefficient is independent of fixed carrier dimensions $d_i\ge2$. This is a zero-loss-order result, not an assertion for dimensions or costs tending to a degenerate limit with $n$.

For a prescribed fixed error $0<\eta<1$, the least integer message bound satisfies

$$
\log M_n^*(\eta)=nH(p)
-\sigma_p\Phi^{-1}((1+\eta)/2)\sqrt n\log n
+o(\sqrt n\log n).
\tag{U8}
$$

As in inherited A-critical, U8 follows from monotonicity and U6 at two fixed values of $c$ straddling the displayed coefficient. For bits, replace every logarithm by base two; integer ceilings cost only $O(1)$.

## 3. Converse against every allowed code and quantum receiver

The quantum part is inherited A1; no further restriction of its receiver class is made. For any admissible $W$, set $z_a=\min\{p^n(a),b_a\}$ and define

$$
\mu(s,a)=p^n(s)W(a\mid s)e^{-\rho_n(s,a)}z_a/b_a
\tag{U9}
$$

when $b_a>0$, and zero otherwise. Its total mass is the objective U1. Its source marginal is bounded above by $p^n$, and its target marginal equals $z\le p^n$. Both domination statements are essential. In particular, one must not substitute the unweighted output law for the target marginal of this successful subcoupling.

Let $F(s,a)$ count forbidden coordinate pairs, and put $u_n=\lfloor n^{1/4}\rfloor$. The $\mu$-mass on $F>u_n$ is at most $e^{-\gamma u_n}$, because $\mu\le p^n W e^{-\rho_n}$.

Let $g_*$ be the centered minimizing potential in U3, and let $L=\max_{i,j}|(g_*)_i-(g_*)_j|$. Write $G(s)=\sum_r(g_*)_{s_r}$. Each allowed strict change contributes at least one to $G(s)-G(a)$, whereas each forbidden coordinate contributes at least $-L$. Therefore, if $F\le u_n$ and $G(s)-G(a)< g\sqrt n$, then their Hamming distance is at most

$$
g\sqrt n+(L+1)u_n.
\tag{U10}
$$

For each fixed $B>0$, restrict the source counts to
$|N_i(s)-np_i|\le B\sqrt n$ for all $i$. The discarded $\mu$-mass is at most the corresponding multinomial tail, denoted $\varepsilon_B$ in the $\limsup_n$ sense, with $\varepsilon_B\to0$ as $B\to\infty$. A union of Chebyshev bounds already suffices. Every remaining source atom has probability

$$
p^n(s)=\exp\left[-nH(p)+\sum_i(N_i(s)-np_i)\log p_i\right]
\le\exp[-nH(p)+O_{B,p}(\sqrt n)].
\tag{U11}
$$

This explicitly retains the nonuniform-source entropy linear term. It is of order $\sqrt n$, strictly below the critical $\sqrt n\log n$ scale.

For $m_n=g\sqrt n+o(\sqrt n)$, the size of a $k$-ary Hamming ball obeys

$$
\log\sum_{r\le m_n}{n\choose r}(k-1)^r
\le(g/2+o(1))\sqrt n\log n.
\tag{U12}
$$

Indeed $\log {n\choose r}\le r\log(en/r)$, the factor $(k-1)^r$ costs $O(\sqrt n)$, and summing over $r$ costs $O(\log n)$. The extra $O(n^{1/4})$ radius in U10 contributes only $o(\sqrt n\log n)$.

Suppose $c>0$, fix $0<\epsilon<2c$, and set $g=2c-\epsilon$. For each deterministic code component there are at most $M_n$ output words. By U10–U12, the mass with central source type, at most $u_n$ forbidden pairs, and potential difference below $g\sqrt n$ is at most

$$
M_n\exp[-nH(p)+O_{B,p}(\sqrt n)]
\exp[(g/2+o(1))\sqrt n\log n]
=\exp[-(\epsilon/2+o(1))\sqrt n\log n]\to0.
\tag{U13}
$$

This is uniform over code components, hence survives arbitrary shared-randomness mixtures. The objective subcoupling is bounded by the same unweighted code mass, so U13 applies to it as well.

After discarding at most $\varepsilon_B+o(1)$, the subcoupling is supported on $G(s)-G(a)\ge g\sqrt n$. For any real cut $r_n$, its mass is at most

$$
\Pr_p\{G(A)< r_n\}+\Pr_p\{G(S)\ge r_n+g\sqrt n\}.
\tag{U14}
$$

Choose $r_n=-g\sqrt n/2$, since the potential is centered. Under either marginal, $G/\sqrt n$ converges to $N(0,\sigma_p^2)$ by the ordinary finite-variance central limit theorem. Thus U14 tends to $2\Phi(-g/(2\sigma_p))$. First let $B\to\infty$, then $\epsilon\downarrow0$. This proves the upper bound in U6. For $c=0$, the needed upper bound is simply $C\le1$.

## 4. Achievability with charged source-type messages

Fix $\tau>2c$. Choose a minimizing flow $f_*$ in U2. For each edge $e=(i,j)$, put

$$
F_e^{(n)}=\lfloor\tau\sqrt n(f_*)_e\rfloor,
\qquad
\Delta_n=\sum_e F_e^{(n)}b_e.
\tag{U15}
$$

Then $\sum_e F_e^{(n)}=\tau\sqrt n+O(1)$ and
$\Delta_n/\sqrt n\to\tau v_*$. Constants depend only on the fixed finite alphabet and the selected flow.

For a source type count $j=(j_i)$ in the central box $|j_i-np_i|\le B\sqrt n$, prescribe the joint counts

$$
N_{ij}=F_{ij}^{(n)}\quad(j\prec i),\qquad
N_{ii}=j_i-\sum_{a:a\prec i}F_{ia}^{(n)},
$$

with all other off-diagonal entries zero. For sufficiently large $n$, all diagonal counts are nonnegative. The output type is exactly $j-\Delta_n$; its counts are positive for large $n$. Every allowed pair has zero loss.

For a fixed source word of type $j$, the number of output words with these prescribed joint counts is

$$
N(j,F)=\prod_i\frac{j_i!}
{(j_i-F_{i\bullet})!\prod_{a\prec i}F_{ia}!},
\qquad F_{i\bullet}=\sum_{a\prec i}F_{ia}.
\tag{U16}
$$

Consequently a uniform random word from the output type class $T_{j-\Delta_n}$ has the prescribed joint counts with probability

$$
\alpha_{n,j}=N(j,F)/|T_{j-\Delta_n}|.
\tag{U17}
$$

Uniformly over the central box, elementary factorial/Stirling estimates give

$$
\log N(j,F)=(\tau/2)\sqrt n\log n+O_{B,p,\tau,f_*}(\sqrt n),
$$

$$
\log|T_{j-\Delta_n}|=nH(p)+O_{B,p,\tau,f_*}(\sqrt n).
\tag{U18}
$$

For clarity, each positive $F_e$ is of order $\sqrt n$; the factors $j_i!/(j_i-F_{i\bullet})!$ contribute $(\sum_eF_e)\log n+O(\sqrt n)$, and the factorials $F_e!$ subtract $(\sum_eF_e)\log n/2+O(\sqrt n)$. Edges with $(f_*)_e=0$ have $F_e=0$ and contribute exactly zero. The output entropy expansion has only an $O(\sqrt n)$ first-order term because all $p_i$ are fixed and positive.

There are at most $(n+1)^k$ source types. Reserve one fallback message. For each eligible type independently draw

$$
L_n=\left\lfloor\frac{M_n-1}{(n+1)^k}\right\rfloor
$$

uniform output codewords of the prescribed output type, using shared randomness. Send the source type and the first matching codeword index, or the fallback. This uses at most $1+(n+1)^kL_n\le M_n$ messages for every seed and source word. The source-type overhead is explicitly charged and is polynomial.

By U5 and U18,

$$
\log(L_n\alpha_{n,j})
=(\tau/2-c)\sqrt n\log n+o(\sqrt n\log n)\to\infty
$$

uniformly over eligible types. The failure probability is at most
$\exp(-L_n\alpha_{n,j})=o(1)$. The strict margin $\tau>2c$ absorbs an arbitrary signed little-o remainder in U5.

Averaging over the shared codebook and a source uniform within its type, the designated output is uniform on $T_{j-\Delta_n}$, by permutation invariance. Let $P_n(j)$ be the multinomial type probability. Thus the total designated good output has type masses $P_n(j)(1-o(1))$ at output type $j-\Delta_n$. All its coordinate losses are zero. Other output mass is nonnegative. It follows that

$$
C_{n,M_n}\ge
\sum_j\min\{P_n(j),P_n(j+\Delta_n)\}
-\varepsilon_B-o(1).
\tag{U19}
$$

Invalid count vectors have probability zero. The type translation is one-to-one, so there is no uncharged mixing of different source types in U19.

### Multinomial translation lemma

If $\sum_i\Delta_{n,i}=0$, $\Delta_n\in\mathbb Z^k$, and
$\Delta_n/\sqrt n\to v$ with $\sum_i v_i=0$, then

$$
\sum_j\min\{P_n(j),P_n(j+\Delta_n)\}
\longrightarrow2\Phi(-\|v\|_p/2).
\tag{U20}
$$

**Proof.** For a random count vector $N\sim\mathrm{Multinomial}(n,p)$, on sets whose probability tends to one, Stirling's formula and Taylor expansion about $np$ give

$$
\log\frac{P_n(N+\Delta_n)}{P_n(N)}
=-\sum_i\frac{v_i(N_i-np_i)}{p_i\sqrt n}
-\tfrac12\sum_i v_i^2/p_i+o_p(1).
\tag{U21}
$$

One can first restrict $|N_i-np_i|\le B\sqrt n$ for fixed $B$, where the expansion is uniform, and then let $B\to\infty$. Rounding errors in $\Delta_n/\sqrt n\to v$ contribute $o_p(1)$. The linear statistic in U21 has limiting variance
$\sum_i v_i^2/p_i-(\sum_i v_i)^2=\|v\|_p^2$, so the ordinary scalar CLT gives a normal log-likelihood ratio with mean $-\|v\|_p^2/2$ and variance $\|v\|_p^2$. The overlap on the left of U20 is
$\mathbb E\min\{1,P_n(N+\Delta_n)/P_n(N)\}$. Apply convergence in distribution to the bounded continuous function $x\mapsto\min(1,e^x)$. The expectation for the limiting lognormal ratio is $2\Phi(-\|v\|_p/2)$. Boundary-invalid types have probability tending to zero. This proves U20 without requiring a multivariate local central limit theorem.

Apply U20 to $v=\tau v_*$ in U19, then let $B\to\infty$ and finally $\tau\downarrow2c$. The lower bound becomes $2\Phi(-c\kappa_p)$. When $c=0$, use every fixed $\tau>0$ and then $\tau\downarrow0$; no uniform expansion at zero or unproved diagonal choice is needed. Together with the converse this proves Theorem U.

## 5. Gaussian subcoupling geometry underlying the coefficient

The proof above deliberately uses scalar CLTs. The geometric principle can also be stated independently.

**Lemma G (Gaussian cone-constrained subcoupling).** Let $\Gamma$ be a centered nondegenerate Gaussian measure on a finite-dimensional Euclidean space, with covariance $\Sigma$. Let $K$ be a nonempty closed convex set, and let $r=\inf_{v\in K}\|v\|_{\Sigma^{-1}}$. Among subprobability couplings $\mu$ whose two marginals are each dominated by $\Gamma$ and whose support satisfies $x-y\in K$, the largest total mass is

$$
2\Phi(-r/2).
\tag{G1}
$$

The same statement holds on the sum-zero hyperplane for the multinomial covariance $\Sigma=\operatorname{diag}(p)-pp^T$, using its intrinsic inverse. On that hyperplane the squared norm is exactly $\sum_i v_i^2/p_i$.

**Proof.** Let $v_*$ be the nearest point of $K$. If $r=0$, closedness gives $0\in K$, and the diagonal coupling has mass one. If $r>0$, set $w=\Sigma^{-1}v_*$. The projection inequality gives $w\cdot v\ge r^2$ for every $v\in K$. Hence every supported pair satisfies $w\cdot x-w\cdot y\ge r^2$. Cut at $w\cdot y=-r^2/2$: domination by the two equal Gaussian marginals yields mass at most $2\Phi(-r/2)$, since $w\cdot X\sim N(0,r^2)$. For attainment, use the fixed displacement $x=y+v_*$ with the common density $\min\{\varphi_\Sigma(y),\varphi_\Sigma(y+v_*)\}\,dy$. Its two marginals are dominated by $\Gamma$, its displacement belongs to $K$, and its total mass is the standard equal-covariance Gaussian overlap $2\Phi(-r/2)$, obtainable by the same one-dimensional likelihood-ratio calculation. This proves G1.

For Theorem U, the limiting feasible displacement region is

$$
K_c=\left\{\sum_e f_e b_e:f_e\ge0,\;\sum_e f_e\ge2c\right\}.
$$

When $c>0$, a strict ranking bounds $\sum f_e$ by a linear function of the displacement, so this image is closed. It is convex. Its distance from zero is $2c\kappa_p$: scale any flow with total mass greater than $2c$ down to that total to decrease its norm, and then apply U2. Thus G1 reproduces U6. The discrete proof above supplies the missing coding/compactness justification rather than assuming a Gaussian approximation is automatically an operational theorem.

## 6. Important examples and the antichain phase boundary

### 6.1 Bernoulli masks

For a two-element chain with probabilities $(1-t,t)$, U3 has minimizer with level difference exactly one, and $\sigma_p^2=t(1-t)$. Theorem U reduces exactly to inherited A-critical.

### 6.2 Any totally ordered positive support

For a chain $x_0\prec\cdots\prec x_{k-1}$, all feasible potentials have
$g_j-g_i\ge j-i$ when $j>i$. The identity

$$
\operatorname{Var}_p(g)=\tfrac12\sum_{i,j}p_ip_j(g_i-g_j)^2
$$

shows that the minimizer has consecutive gaps one. Hence

$$
\sigma_p^2=\operatorname{Var}_{I\sim p}(I).
$$

For a uniform three-symbol chain, $\sigma_p^2=2/3$, not the Bernoulli variance of the total number of nonempty blocks. The theorem therefore handles more than a change of the Bernoulli success parameter.

### 6.3 Diamond support with unequal physical cardinalities

Take the support $\{\varnothing,\{1\},\{2,3\},\{1,2,3\}\}$, with the inclusion order and uniform probability. Its order is a four-element diamond: the incomparable middle masks may have the same minimizing potential, although their physical cardinalities differ. U3 is minimized by levels $(0,1,1,2)$, up to centering, and gives $\sigma_p^2=1/2$. Physical cardinality instead has variance $5/4$. Thus replacing the coefficient by the variance of the number of retained carriers gives a demonstrably wrong prediction. The coefficient depends on the order geometry of the support.

### 6.4 Antichain support

The assumption $\mathcal E\ne\varnothing$ cannot be dropped. If the support is an antichain with $k\ge2$, the only zero-loss transition is equality. For every fixed $c>0$, U5 implies $C_{n,M_n}\to0$: after trimming at most $u_n=n^{1/4}$ forbidden coordinates, each output word has only $\exp[o(\sqrt n\log n)]$ eligible source words. Combine this with U11 and the message bound, then send the source-type central cutoff to infinity.

At $c=0$, the hypothesis in U5 does **not** specify a universal limit in the antichain case. For example,

$$
\log M_n^\pm=nH(p)\pm\sqrt n\sqrt{\log n}+O(1)
$$

both meet U5 with $c=0$. The minus sequence has overlap tending to zero by the same counting argument (the Hamming ball of radius $n^{1/4}$ has logarithm $O(n^{1/4}\log n)$, negligible relative to $\sqrt n\sqrt{\log n}$). The plus sequence has overlap tending to one by elementary fixed-length lossless coding: keep all words with information content at most $\log M_n^+-\log n$, use one additional fallback, and apply Chebyshev or the scalar CLT. If the allowed bound exceeds $k^n$, the identity code already suffices. Integer adjustments can be made with ceilings and do not affect either limit.

The exact order-theoretic phase distinction is therefore: at least one strict comparable pair produces the nontrivial $\sqrt n\log n$ Gaussian window with a positive finite order-variance coefficient; no strict comparable pair makes every positive saving at that scale fatal, while the zero coefficient leaves a smaller-scale question.

### 6.5 A full-support three-bit example with a genuinely optimized potential

Index all eight masks by their binary value $0,\ldots,7$, use inclusion, and take

$$
p_1=p_6=47/100,\qquad p_i=1/100\ (i\ne1,6).
$$

Thus every mask has positive probability; no support reduction creates the geometry. A feasible minimizing potential, before centering, is

$$
g=(0,46/25,1,71/25,1,71/25,2,96/25).
$$

Its mean is $48/25$ and variance is $71/625$. The eight positive edge flows are

| Edge $s\to a$ | Flow |
| --- | --- |
| $6\to2$ | $47/284$ |
| $6\to4$ | $47/284$ |
| $2\to0$ | $24/284$ |
| $4\to0$ | $24/284$ |
| $7\to3$ | $24/284$ |
| $7\to5$ | $24/284$ |
| $3\to1$ | $47/284$ |
| $5\to1$ | $47/284$ |

They sum to one. Their divergence vector is

$$
v=(-48,-94,-23,23,-23,23,94,48)/284
=D(g-\mathbb E_pg)/(71/625).
$$

Every active edge has potential drop one, all comparable edges have drop at least one, and
$\|v\|_p^2=625/71$. The primal-dual proof of U4 therefore certifies exact optimality:

$$
\sigma_p^2=71/625,\qquad\kappa_p^2=625/71.
$$

In contrast, the physical mask cardinality has variance $29/100$. The critical coefficient is not obtained by replacing a Bernoulli variable with the total number of surviving carriers; optimizing the order potential makes a substantive difference even on the full Boolean support. `advice_geometry_exact.py` checks this certificate using rational arithmetic only.

### 6.6 Exact smaller-scale antichain law for nonuniform sources

Let the support be an antichain, and suppose the information variance

$$
V(p)=\operatorname{Var}_p(-\log p_I)>0.
$$

For fixed $a\in\mathbb R$, if
$\log M_n=nH(p)+a\sqrt n+o(\sqrt n)$, then

$$
C_{n,M_n}\longrightarrow\Phi(a/\sqrt{V(p)}).
\tag{U22}
$$

This matches the ordinary fixed-length lossless-source-coding normal approximation, but the converse here still allows the full lossy code polytope and the inherited arbitrary quantum receiver.

**Proof.** Set $u_n=\lfloor n^{1/8}\rfloor$ and $v_n=n^{1/3}$. Since every unequal coordinate is forbidden, trimming more than $u_n$ mismatches costs at most $e^{-\gamma u_n}$. Each codeword has at most $B_n=\sum_{r\le u_n}{n\choose r}(k-1)^r$ nearby source words, and $\log B_n=O(n^{1/8}\log n)=o(v_n)$. On source atoms with information content $-\log p^n(s)>\log M_n+v_n$, the remaining covered mass is at most $M_nB_ne^{-\log M_n-v_n}=B_ne^{-v_n}\to0$, uniformly over deterministic code components and mixtures. Source domination of the successful subcoupling thus gives

$$
C_{n,M_n}\le\Pr\{-\log p^n(S)\le\log M_n+v_n\}+o(1).
$$

For the reverse bound, reproduce exactly every source word with information content at most $\log M_n-v_n$, reserving one fallback message. There are at most $M_ne^{-v_n}$ such words, so this respects the message budget for large $n$. The resulting overlap is at least their probability. Apply the scalar CLT to the information content; $v_n=o(\sqrt n)$ makes both limits equal to U22. This proves the assertion. If $p$ is uniform, $V(p)=0$; U22 must not be used without a separate degenerate analysis.

## 7. Failure modes and boundaries that remain explicit

- Theorem U assumes a fixed finite positive support and iid repetition of the entire block. It does not prove a temporally correlated advice-assisted theorem.
- Source and target laws coincide. Unequal laws require a different critical center and possibly a different fluctuation problem.
- The zero-loss relation must be a partial order (an acyclic relation would also suffice after restating the relevant assumptions). If zero-loss cycles are allowed, equal marginals need not force the identity coupling; the entropy threshold may already change. This theorem must not be applied to such cycles.
- The receiver/encoder seed is uncharged and hidden from the tester. Finite common randomness, visible transcripts and entanglement assistance are separate resource models. The unentangled quantum-advice extension is treated separately in Section 8.
- Strict positivity of the supported probabilities is fixed in $n$. Vanishing probabilities and growing alphabets are not covered.
- Forbidden penalties have a fixed positive lower bound. The proof fails if they vanish rapidly with $n$; dimension-one carriers likewise require redefining the zero-loss relation.
- The convex programs give a computable coefficient. No claim is made here about efficient implementation of the exponentially large type codebooks.
- The Gaussian subcoupling lemma is proved here as a mathematical lemma, but no claim that it has no classical transport or hypothesis-testing predecessor is made.
- All source-coding, type-counting, Stirling and CLT ingredients retain their classical attribution. The additional statement here is the exact operational finite-poset theorem and its order-variance constant, with the source comparisons in the introduction.

## 8. Quantum advice: exact collapse is an attributed corollary

A separate resource extension allows the classical-mask oracle to send one unentangled quantum system of dimension $D$, with the same hidden shared classical seed and with no other communication. The advice can remain in the receiver's memory and undergo arbitrary coherent processing. This extension has an exact finite reduction, but the decisive storage theorem is already known and must not be claimed as a new general quantum-information result.

For the kernels $W(a\mid s)=\operatorname{Tr}(\rho_s E_a)$ in Frenkel and Weiner's Theorem 3, each kernel uses a single $D$-dimensional POVM independent of the classical input; taking the convex hull over all POVMs and input-indexed state families gives exactly the convex hull of deterministic kernels having at most $D$ distinct outputs. The theorem does not assert equality after an arbitrary POVM has been fixed in advance. The application below only needs the resulting inclusion for each fixed-POVM kernel. Their model has a classical input, a classical output, shared classical randomness, and no receiving measurement choice supplied as an extra input. See P. E. Frenkel and M. Weiner, *Classical information storage in an n-level quantum system*, Commun. Math. Phys. **340** (2015), 563–574, [DOI 10.1007/s00220-015-2463-0](https://doi.org/10.1007/s00220-015-2463-0), [arXiv:1304.5723v3, Section 2, Theorem 3](https://arxiv.org/pdf/1304.5723).

To apply this theorem here, fix the product-Bell tester used in inherited A1 and condition on the shared seed. The early inputs, receiver ancillas and reference states have a fixed state independent of the future mask. After these fixed auxiliary systems are absorbed into the measurement, the early output-mask distribution of any receiver has the form $\operatorname{Tr}(\rho_s E_a)$. The missing late reference systems remain independent maximally mixed states even if unused quantum advice remains in memory. The inherited missing-reference identity therefore bounds the target-good block weights by the same $b_a(W)$ as in A1.

Frenkel–Weiner puts this extracted kernel in $\operatorname{conv}\mathcal H_D$, so A1 bounds the quantum-advice overlap above by $C_{n,D}$. Conversely, encode a classical message with at most $D$ values into orthogonal states and use A1's keep/fill implementation. Thus the optimal finite overlap with this quantum advice is exactly $C_{n,D}$, for every block length and every source/target pair admitted by A1. Theorem U and the inherited exponent consequently apply after replacing $M$ by $D$. This is an operational corollary of the established storage theorem plus the existing physical reduction, not an independent priority claim.

No statement here extends this equality to prior entanglement with the oracle. Teleportation and dense coding alone do not settle equality of the relevant entanglement-assisted kernel sets, and an additional receiver measurement input would also change the storage problem.

# References for Parts V, BMC and U

[N1] A. Jencova, *A General Theory of Comparison of Quantum Channels (and Beyond)*, IEEE Transactions on Information Theory **67**(6), 3945–3964 (2021). [DOI 10.1109/TIT.2021.3070120](https://doi.org/10.1109/TIT.2021.3070120). [Author version](https://arxiv.org/pdf/2002.04240).

[N2] F. G. S. L. Brandao, A. W. Harrow, J. R. Lee and Y. Peres, *Adversarial hypothesis testing and a quantum Stein's Lemma for restricted measurements*, IEEE Transactions on Information Theory **66**(8), 5037–5054 (2020). [DOI 10.1109/TIT.2020.2979704](https://doi.org/10.1109/TIT.2020.2979704). [Author full text](https://homes.cs.washington.edu/~jrl/papers/pdf/bhlp.pdf), especially Theorem 7.

[N3] J. Backhoff, M. Beiglbock, Y. Lin and A. Zalashko, *Causal Transport in Discrete Time and Applications*, SIAM Journal on Optimization **27**(4), 2528–2562 (2017). [DOI 10.1137/16M1080197](https://doi.org/10.1137/16M1080197). [Author full text](https://www.mat.univie.ac.at/~mathias/Causal_arxive.pdf).

[N4] V. Moulos, *Bicausal Optimal Transport for Markov Chains via Dynamic Programming*, IEEE International Symposium on Information Theory, 1688–1693 (2021). [DOI 10.1109/ISIT45174.2021.9517977](https://doi.org/10.1109/ISIT45174.2021.9517977). [Author version](https://arxiv.org/pdf/2010.06831).

[N5] K. O'Connor, K. McGoff and A. B. Nobel, *Optimal Transport for Stationary Markov Chains via Policy Iteration*, Journal of Machine Learning Research **23** (2022). [Publisher full text](https://www.jmlr.org/papers/volume23/21-0519/21-0519.pdf). The comparison concerns transition couplings, rather than all one-way causal joinings.

[N6] K. O'Connor, K. McGoff and A. B. Nobel, *Estimation of stationary optimal transport plans*, Information and Inference **13**(2), iaae006 (2024). [DOI 10.1093/imaiai/iaae006](https://doi.org/10.1093/imaiai/iaae006). [Author version](https://arxiv.org/pdf/2107.11858).

[N7] V. Anantharam and V. S. Borkar, *A Variational Formula for Risk-Sensitive Reward*, SIAM Journal on Control and Optimization **55**(2) (2017). [DOI 10.1137/151002630](https://doi.org/10.1137/151002630). [Author version](https://arxiv.org/pdf/1501.00676), especially Theorem 4.

[N8] T. M. Liggett and J. E. Steif, *Stochastic domination: the contact process, Ising models and FKG measures*, Annales de l'Institut Henri Poincare, Probabilites et Statistiques **42**(2), 223–243 (2006). [DOI 10.1016/j.anihpb.2005.04.002](https://doi.org/10.1016/j.anihpb.2005.04.002). [Publisher full text](https://www.numdam.org/article/AIHPB_2006__42_2_223_0.pdf). The attractive/tree-indexed hypotheses and the exact comparison objects must be retained.

[N9] E. I. Broman, *Stochastic domination for a hidden Markov chain with applications to the contact process in a randomly evolving environment*, Annals of Probability **35**(6), 2263–2293 (2007). [DOI 10.1214/0091179606000001187](https://doi.org/10.1214/0091179606000001187). [Author full text](https://arxiv.org/pdf/0711.3597).

[N10] A. Oufkir, M. X. Cao, H.-C. Cheng and M. Berta, *Exponents for Shared Randomness-Assisted Channel Simulation*, IEEE Transactions on Information Theory **72**(5), 2624–2640 (2026). [DOI 10.1109/TIT.2026.3665384](https://doi.org/10.1109/TIT.2026.3665384). [Author version](https://arxiv.org/pdf/2410.07051). The primary author publication record supplies the journal metadata; the technical comparison uses the accessible author manuscript.

[N11] N. Saldi, T. Linder and S. Yuksel, *Randomized Quantization and Source Coding With Constrained Output Distribution*, IEEE Transactions on Information Theory **61**(1), 91–106 (2015). [DOI 10.1109/TIT.2014.2373382](https://doi.org/10.1109/TIT.2014.2373382). [Author version](https://arxiv.org/pdf/1309.2915).

[N12] L. Yu, *Asymptotics for Strassen's Optimal Transport Problem*, Annales de l'Institut Henri Poincare, Probabilites et Statistiques **59**(4), 1745–1777 (2023). [DOI 10.1214/22-AIHP1258](https://doi.org/10.1214/22-AIHP1258). [Author version](https://arxiv.org/pdf/1912.02051), especially Theorem 6 and its stated finite-cost/interior assumptions.

[N13] V. Kostina and S. Verdu, *Fixed-Length Lossy Compression in the Finite Blocklength Regime*, IEEE Transactions on Information Theory **58**(6), 3309–3338 (2012). [DOI 10.1109/TIT.2012.2186786](https://doi.org/10.1109/TIT.2012.2186786). [Author version](https://arxiv.org/pdf/1102.3944).

[N14] P. E. Frenkel and M. Weiner, *Classical information storage in an n-level quantum system*, Communications in Mathematical Physics **340**(2), 563–574 (2015). [DOI 10.1007/s00220-015-2463-0](https://doi.org/10.1007/s00220-015-2463-0). [Author version](https://arxiv.org/pdf/1304.5723), Section 2, Theorem 3. The convex hull varies both the POVM and the input-indexed states; each individual kernel uses one POVM without an extra measurement-choice input.

[N15] R. Nomura, *A Lower Bound on the Second-Order RDP Function*, ICSPCC (2024). [DOI 10.1109/ICSPCC62635.2024.10770545](https://doi.org/10.1109/ICSPCC62635.2024.10770545). [Author institution record](https://waseda.elsevierpure.com/ja/publications/a-lower-bound-on-the-second-order-rdp-function/). Only the institutional abstract and metadata were available for this comparison; no claim of complete exclusion of equivalence is made from that evidence.

The source-coding and small-distortion references in inherited Part A, and the strategy-distance, finite quantum comparison and transport references in inherited Parts C, M, G and the baseline appendix, continue to apply. Their local reference labels are scoped to those inherited parts.

# Appendix I. Complete preceding mathematical manuscript

The following preceding manuscript is retained in full. Its theorem labels and reference numbers are local to its parts; its nested appendices contain the complete earlier proofs. Scope exclusions in its historical introductions refer to those parts and do not override the separately stated new theorems above.

# Information constraints in quantum erasure simulation

Compressed foresight, a critical advice law, and genuine online memory exponents

# Abstract

We quantify two distinct information constraints in receiver-only simulation of fully flagged quantum erasure processes. In a two-stage experiment, a classical oracle may describe the future erasure mask to the receiver using a worst-case bounded message and unlimited shared classical randomness unavailable to the tester. We reduce optimization over every allowed quantum receiver to a finite classical code polytope, and obtain the exact strong-converse exponent for arbitrary repeated finite-block source and target mask laws. The formula retains source deviations, output-law deviations, the irreversible-loss penalty, and a mutual-information communication deficit.

For identical independent Bernoulli masks, we prove an exact critical advice law. For fixed $0< t<1$, fixed carrier dimension $d\ge2$, and $c\ge0$, if the logarithm of the message alphabet is $nh(t)-c\sqrt n\log n+o(\sqrt n\log n)$, the optimal adaptive strategy error converges to $2\Phi(c/\sqrt{t(1-t)})-1$. Consequently the minimum advice budget for any fixed error strictly between zero and one has an explicit $\sqrt n\log n$ correction below the entropy term. The coefficient follows from a successful subcoupling converse and a matching subset-code construction, and is independent of a fixed carrier dimension. The logarithmic small-distortion mechanism has classical predecessors; the claim here is the precise global strategy-error law under the stated resource contract. A two-carrier instance has exact one-bit error $9/64$, compared with $3/16$ for revealing one specified future coordinate.

Separately, with no oracle or future advice, we prove a genuine online exponent theorem for exogenous temporal memory. A physical success-tree reduction identifies serial repetition with a convex adversarial-testing problem. Its exponent and fixed-router optimality apply the established adversarial Chernoff theorem; a self-contained controlled-type proof also supplies finite polynomial bounds. Uniform cut likelihood-ratio bounds then give a convergent $O(1/k)$ finite-block enclosure of the true online optimum, including stationary positive Markov and hidden-Markov models. One law-independent causal processor attains this exponent using doubly logarithmic block lengths and a mixture over complete causal policy tables. No efficient runtime or new zero-exponent dichotomy is asserted.

The complete preceding manuscript is retained as Appendix P. Existing channel-comparison, strategy-norm, teleportation, source-coding, type-counting, convex-duality and blocking techniques are credited; neither coding capacity, quantum advice, tester-visible shared randomness, nor arbitrary hidden or input-dependent loss is included.

# 1. Main results, notation, and reading route

There are two independent experiments. **Part A** adds bounded classical foresight to the two-stage task of inherited Part S. **Part O** retains every original online output deadline of inherited Part C and adds no future information. They must not be combined into an unproved oracle-assisted Markov theorem.

Throughout, $\delta$ is the operational adaptive strategy distance, normalized using one half of the final trace norm as in inherited C0/S1, and $C=1-\delta$ is its complement. It is not a heralded success probability. All inputs are unknown quantum systems that can be entangled with a tester's references. The receiver has no encoder access before source loss and no access to its environment. Fully visible erasure masks are exogenous. Ordinary channel capacities are different tasks.

For Part A, $S$ denotes the source's future survival mask, $A$ the target's late-retention mask, $p,q$ their block laws, and $d_U$ the product of carrier dimensions in $U$. Define $\rho(s,a)=2\log d_{a\setminus s}$. For a joint law $\pi$ on the positive supports of $p,q$, the exact rate exponent is

$$
E(R)=\min_{\pi}\max\left\{
D(\pi_A\Vert q),\;
D(\pi_S\Vert p)+\mathbb E_\pi\rho+
\bigl(I_\pi(S;A)-R\bigr)_+
\right\}.
$$

Here $R$ is measured in nats per repeated block. The theorem includes finite polynomial bounds and recovers the inherited no-advice exponent at $R=0$. For $p=q$, the reliable fixed-rate threshold is $H(p)$, while exact finite-length simulation requires the message alphabet to distinguish every source word. The boundary between these notions is resolved sharply for fixed $0< t<1$, fixed $d\ge2$, and $c\ge0$ in the Bernoulli case:

$$
\log M_n=nh(t)-c\sqrt n\log n+o(\sqrt n\log n)
\quad\Longrightarrow\quad
\delta_{n,M_n}\longrightarrow
2\Phi\!\left(\frac{c}{\sqrt{t(1-t)}}\right)-1.
$$

The seed shared by oracle and receiver is independent of the masks and of the tester's initial state, reference systems and private randomness, and is **unavailable to the tester**. Later tester inputs may depend on observed earlier outputs and thereby become correlated with the seed and future masks. Its rate is not charged. The message alphabet bound holds for every seed and every source word. There is no shared entanglement with the oracle and no quantum advice. Changing these conditions changes the problem.

For Part O, $K_k$ is the polytope of Bell-good subprobability vectors produced by **internally causal** $k$-turn routers. With $r$ a probability vector on the target support, define

$$
E_k^{\mathrm c}=\min_{b\in K_k,\,r}
\max\{D(r\Vert q_k),D(r\Vert b)\}.
$$

The second argument of $D(r\Vert b)$ may have mass less than one; its definition is stated in Part O. For the uniform source/target cut constants $\alpha\le1\le\beta$,

$$
\frac{E_k^{\mathrm c}-\log\beta}{k}
\le E_{\mathrm c}\le
\frac{E_k^{\mathrm c}-\log\alpha}{k}.
$$

The interval concerns the actual deadline-constrained strategy optimum, not the earlier offline channel optimum. The complete proof appears in O1-O7, including zero-support cases, a finite certification procedure and an implementable, although inefficient, universal causal policy.

A reader interested in advice should start with Part A Sections 1-3, then read the exact critical proof in Section 5 and the rational instance in Section 6. A reader interested in temporal memory should read O0-O3 before the cut comparison and universal construction. Appendix P supplies every inherited statement and proof; its historical front matter and local labels are retained as part of that record.

# 2. Relation to established information theory

Shared-randomness channel synthesis already identifies the communication-versus-common-randomness tradeoff for a prescribed conditional law [F1]. Output-constrained randomized quantization and lossy source coding already study source/reconstruction marginals and the role of common randomness [F2,F3]. The present advice objective optimizes the coupling itself and caps a loss-weighted output submeasure by a target law. It is not merely the approximation of one prescribed channel in worst-case input total variation.

The latter channel-simulation problem has exact error and strong-converse exponents in the work of Oufkir, Cao, Cheng and Berta [F4]. He, Pradhan and Winter give the exact classical soft-covering strong-converse exponent, with closely related type-counting and two-parameter structure [F5]. These are strong comparisons, not theories superseded by this paper. Our source-deviation and communication-deficit terms use established type methods. The distinction requiring a proof is their combination with the target cap and irreversible quantum loss in the declared advice experiment.

The scale $\sqrt n\log n$ alone is not asserted to be a new information-theoretic mechanism. The classical one-sided Bernoulli test-channel expression $h(t-\Delta)-t h(\Delta/t)$ has a $\Delta\log(1/\Delta)$ expansion [F6]. Substituting $\Delta$ of order $n^{-1/2}$ already suggests the scale. Part A instead proves its exact coefficient for a fixed nonzero error of the entire quantum process, with a converse against all permitted quantum receivers. Neither an average per-coordinate distortion constraint nor a bare first-order entropy threshold supplies that coefficient.

Part O uses the established quantum finite-horizon reduction in Appendix P. Brandão, Harrow, Lee and Peres already prove that adaptive sampling from closed convex families has the corresponding single-letter Chernoff exponent [F7, Theorem 7]. Adding a cemetery coordinate to each subprobability vector gives its application to O3. We therefore do not claim generic adaptive Chernoff optimality as new. The operational identification of the causal success polytope, explicit finite polynomial comparison, online cut enclosure and universal causal-policy implementation are the contributions assessed here. Relative-entropy variational identities, multinomial bounds, Dirichlet integrals and subadditivity are established ingredients.

These comparisons are limited to the primary versions and sections recorded in the accompanying source register. They do not establish worldwide priority or assert that an outside author previously posed this exact combined problem. The mathematical results below stand on their written proofs and explicitly retained hypotheses.

# Part A. Compressed foresight and the exact critical advice law

## 1. Resource and operational contract

In the experiment of Part S, a classical oracle sees the entire future
source mask string `S^n` before the first-round output is due. It sends a
single message from an alphabet of size at most `M` to the receiver. The
oracle and receiver may share unlimited classical randomness `U`, independent
of `S^n` and of the tester's initial state, reference systems and private
randomness. Later inputs may depend on earlier outputs and can therefore
become correlated with `U` and future masks. The tester is not given `U`, the message, or
an oracle transcript. The shared randomness is therefore not called public
randomness. The communication bound holds for every seed and every source
string; it is neither an expected-length bound nor a Shannon-information
bound. There is no shared entanglement with the oracle, quantum advice, side
channel, or access to late quantum inputs. The receiver itself retains the
full arbitrary-quantum-memory and arbitrary-coherent-processing freedom of
Part S. Its early outputs remain due before any late quantum input arrives.

The target's early-erasure/late-retention mask has law `q`, and the source
late mask has law `p`. On `n` independent fixed blocks write

`rho(s,a)=2 log d_(a\\s)` and `rho_n(s^n,a^n)=sum_i rho(s_i,a_i)`.

For single Bernoulli coordinates of common fixed dimension `d>=2`, this is
`rho_n=2 log(d) |A\\S|`. All logarithms are natural unless explicitly marked
base two. Let `C_(n,M)=1-delta_(n,M)` be the optimal operational strategy
overlap in this augmented resource model. It is still not a heralded
success probability.

## 2. Exact finite characterization

Let `H_M` be all functions `h:X^n -> Y^n` whose ranges contain at most `M`
strings. A classical advice channel is a convex combination of the kernels
`1[a=h(s)]`, `h in H_M`. To see this, condition on all shared randomness and
table out the oracle's and decoder's remaining random choices for every
possible input/message. The resulting fixed-seed oracle is deterministic
and the fixed-seed decoder has only `M` possible outputs. Conversely, any
such function is implemented by sending the index of its output in its
range. Mixing these implementations uses shared randomness.

### Proposition A1. Full quantum finite reduction

Define `t_(h,a)=sum_s p^n(s) 1[h(s)=a] exp(-rho_n(s,a))`. Then

```
C_(n,M) = max_(lambda in Delta(H_M))
             sum_a min(q^n(a), sum_h lambda_h t_(h,a)).             (A1)
```

The maximum exists. An optimizer can be implemented by a classical advice
code and the same keep/fill receiver as in Part S.

**Quantum converse.** Apply the nonadaptive product-Bell tester of S1.
Conditionally on `U=u` and message `m`, the early mask distribution of an
arbitrary quantum receiver is some `r(a|m,u)` on this fixed test input.
It is independent of `S` given `(m,u)`: the only early information about the
exogenous future mask is the specified classical advice. Thus the early-mask
kernel is

`W(a|s)=E_U sum_m e(m|s,U) r(a|m,U)`.

It belongs to the convex hull just described, even when `r` arises from an
arbitrary quantum instrument. On a target-matching branch, each missing
late reference remains independent maximally mixed. The missing-reference
identity from S1 bounds its Bell-good weight by

`b_a=sum_s p^n(s)W(a|s)exp(-rho_n(s,a))`.

The blockwise target-good test gives strategy distance at least
`1-sum_a min(q^n(a),b_a)`. The early Bell tests can only reduce the good
weight, so retaining early quantum systems does not evade this bound.

**Attainment.** Implement `W` by its shared-randomness code, choose `A`
before the first deadline, and use keep/fill. The Bell-good block weights
are exactly `b_a`. The same causally ordered two-round Weyl-teleportation
program used in S1 realizes both target and coded receiver processes.
Trace-norm contraction after attaching any adaptive tester bounds strategy
distance by the program's block trace distance
`1-sum_a min(q^n(a),b_a)`. This matches the converse. This argument does not
assert a Choi-distance equality for arbitrary quantum processes.

An equivalent ordinary finite LP has variables `lambda_h>=0`, `sum lambda=1`
and `0<=z_a<=q^n(a)`, `z_a<=sum_h lambda_h t_(h,a)`, maximizing `sum z_a`.
Its exact dual is

```
C_(n,M) = min_(0<=v_a<=1) [sum_a q^n(a)(1-v_a)
              + max_(B subset Y^n, 1<=|B|<=M)
                   sum_s p^n(s) max_(a in B) v_a exp(-rho_n(s,a))].  (A2)
```

Indeed `min(q,b)=min_(0<=v<=1)((1-v)q+vb)`, finite LP duality interchanges
the convex mixture and this box, and a maximizing deterministic encoder
chooses the best output from its codebook separately for each source word.
This is an exact finite description; no efficient algorithm is claimed.

## 3. General fixed-block rate exponent and finite polynomial bounds

Restrict `X` and `Y` to the positive supports of `p` and `q`, of cardinalities
`k` and `l`. Target-zero outputs can always be removed from a codebook
without harming overlap. For a joint law `pi` on `X x Y` write `tau=pi_X`,
`nu=pi_Y` and `I_pi=I_pi(X;Y)`. For `R>=0` define

```
F_R(pi)=max { D(nu||q),
             D(tau||p)+E_pi rho+(I_pi-R)_+ },
E(R)=min_pi F_R(pi).                                           (A3)
```

### Theorem A2. Sharp advice-rate exponent

If `log M_n/n -> R`, then

```
lim_n -log C_(n,M_n)/n = E(R).                                  (A4)
```

More explicitly, let `E_n(R)` minimize (A3) over joint `n`-types, and set
`R=log(M)/n`. With `c0=1-exp(-1)`, the following deliberately conservative
polynomial bounds hold:

```
c0 (n+1)^-(k+kl+l) exp(-n E_n(R))
    <= C_(n,M)
    <= (n+1)^(kl+k) exp(-n E_n(R)).                             (A5)
```

**Converse.** Fix a deterministic encoder `h` with at most `M` outputs.
For joint type `pi`, only source words of type `tau` can contribute. A
fixed output word of type `nu` has at most `exp(n H_pi(X|Y))` compatible
source words. Since `|T_tau|>=(n+1)^-k exp(nH(tau))`, the fraction of the
source type covered by all `M` codewords is at most

`min(1, M (n+1)^k exp(-n I_pi))`.

The source type mass is at most `exp(-nD(tau||p))`; every joint-type pair
has weight `exp(-n E_pi rho)`. Thus its Bell-good mass is at most

`(n+1)^k exp[-n(D(tau||p)+E_pi rho+(I_pi-R)_+)]`.

The same bound survives mixtures of deterministic codes. On output type
`nu` the target cap is at most `exp(-nD(nu||q))`. Use
`min(q,sum_i b_i)<=sum_i min(q,b_i)` and at most `(n+1)^(kl)` joint types
to obtain the upper bound in (A5).

**Attainment.** Fix a joint type `pi`. Independently draw `M` codewords
uniformly from the output type class `T_nu`, using shared randomness.
For a source word of type `tau`, use the first codeword having joint type
`pi` if one exists, and otherwise any codeword. A random codeword matches
that joint type with probability

`f>= (n+1)^(-kl) exp(-n I_pi)`.

Its coverage probability `1-(1-f)^M` is at least
`c0 (n+1)^(-kl) exp[-n(I_pi-R)_+]`. Conditional on the designated source
type and a matching codeword, permutation symmetry makes the resulting
output word uniform on `T_nu`. The total designated good mass is at least

`c0 (n+1)^(-k-kl) exp[-n(D(tau||p)+E_pi rho+(I_pi-R)_+)]`.

The target type mass is at least `(n+1)^-l exp(-nD(nu||q))`. Both designated
output measures are uniform, so their overlap is the minimum of these two
total masses. Other source words only add nonnegative good weight. This
proves the lower bound in (A5). Joint types approximate all joint laws;
all functions in (A3) are continuous on these finite positive supports.
Uniform continuity and (A5) imply (A4).

### Exact check against the inherited zero-advice theorem

At `R=0`,

`D(tau||p)+I_pi+E_pi rho
 =sum_a nu(a)[D(pi(X|a)||p)+E_(pi(X|a))rho(X,a)]`.

For each `a`, minimizing the bracket over its conditional source law gives
`-log sum_s p(s)exp(-rho(s,a))=-log c_a`; this is the elementary tilted-law
relative-entropy identity. Consequently

`E(0)=min_nu max(D(nu||q),sum_a nu(a)(-log c_a))`,

exactly S4, without dropping a source-deviation term or imposing a false
fixed source marginal inside the exponent.

### Bernoulli specialization

For one binary coordinate let `s=Pr(S=1)`, `a=Pr(A=1)`, `j=Pr(S=A=1)`.
Here `s,a,j` are optimizing joint-law parameters, not the fixed source
parameter `t`. The four cell probabilities are
`(j,s-j,a-j,1-s-a+j)` and obey
`max(0,s+a-1)<=j<=min(s,a)`. Then

```
E_t,d(R)=min_(s,a,j) max {
   D(a||t),
   D(s||t)+2 log(d)(a-j)+(I(s,a,j)-R)_+
}.                                                            (A6)
```

This is a three-dimensional continuous optimization with its boundary
conventions supplied by the joint-law form, not a guess based only on
Shannon entropy.

## 4. Exact zero error and the first-order threshold

For `q=p`, a zero exponent in (A3) forces `tau=nu=p`, `rho=0` almost
surely and `I_pi<=R`. Zero distortion means `A subset S` blockwise. Since
their marginals agree, `E|A|=E|S|`, so `A=S` almost surely. Hence

`E(R)=0 iff R>=H(p)`; for `R< H(p)` compactness makes it strictly positive.

At every finite `n`, exact zero error is much more demanding:

### Proposition A3. Exact finite advice requirement

If `p` has `K` positive-probability block masks and `q=p`, then

`delta_(n,M)=0 iff M>=K^n`.

Full overlap forces total Bell-good mass one and exact target marginal.
Every contributing route therefore has `A subset S`, and the equal-marginal
argument again gives `A=S` almost surely. A mixture of deterministic codes
can equal the identity kernel only if almost every component code is the
identity on every positive-probability source word. Each such code has
`K^n` distinct outputs. The converse sends the whole mask word.

For fixed `R>H(p)`, ordinary fixed-length lossless source coding also gives
`delta_(n,ceil(exp(nR)))->0`: select at most `M` highest-probability source
words, reproduce them exactly, and route all other words arbitrarily. The
overlap is at least their total mass. This argument proves an upper bound,
not the optimal second-order law. In fact the next result shows why the
classical lossless-code second-order law is not sharp for this task.

## 5. Theorem A-critical: the sqrt(n) log(n) advice window

Fix `0< t<1` and fixed carrier dimension `d>=2`. Let
`sigma=sqrt(t(1-t))`. Suppose the integer message bounds satisfy

```
log M_n = n h(t) - c sqrt(n) log n + o(sqrt(n) log n),            (A7)
```

where `c>=0` and `h(t)=-t log t-(1-t)log(1-t)`. Then

```
lim_n C_(n,M_n)=2 Phi(-c/sigma),
lim_n delta_(n,M_n)=2 Phi(c/sigma)-1.                            (A8)
```

The leading law is independent of fixed `d`. In particular, if the saving
below `n h(t)` is only `o(sqrt(n)log n)`, the error tends to zero, even when
that saving is much larger than the usual lossless-source-coding square-root
scale. The theorem does not concern dimensions that change with `n`.

### 5.1. Achievability, including the source-type message overhead

Fix `K>0`, and choose a fixed `kappa>2c`. Put
`k_n=ceil(kappa sqrt(n))`, and call source weights
`j` with `|j-nt|<=K sqrt(n)` eligible. For sufficiently large `n` these
weights all satisfy `j>=k_n`. There are at most `n+1` such types. For each
eligible `j`, independently sample

`L_n=floor((M_n-1)/(n+1))`

codewords uniformly from the masks of size `j-k_n`. All codebooks are shared
classical randomness. The oracle seeks the first codeword `A subset S` in
the book for `j=|S|`, then sends `(j,index)`. Reserve one fallback message.
The number of messages is at most `1+(n+1)L_n<=M_n`; thus conveying the
source type is explicitly charged and costs only a polynomial factor.

For a fixed source word of weight `j`, one codeword is a subset with exact
probability

```
f_(n,j)=binom(j,k_n)/binom(n,j-k_n).                             (A9)
```

Uniformly for eligible `j`, elementary Stirling estimates give

```
log binom(n,j-k_n) = n h(t)+O_(K,kappa,t)(sqrt(n)),
log binom(j,k_n) = (kappa/2) sqrt(n) log n
                         +O_(K,kappa,t)(sqrt(n)).               (A10)
```

Consequently

`log(L_n f_(n,j))=(kappa/2-c)sqrt(n)log n+o(sqrt(n)log n)->+infinity`.

The `o` term in (A7), regardless of sign, is absorbed by the fixed positive
margin `kappa/2-c`. The chance of failure is at most
`exp(-L_n f_(n,j))`, uniformly tending to zero on the eligible types.

When a subset is found, no late quantum input must be invented. Averaging
over the shared codebook and the uniform source conditional on its type,
the output is uniform among masks of size `j-k_n`. This follows from
coordinate-permutation symmetry, including the first-matching-codeword
rule. Write `b_(n,j)=Pr(Bin(n,t)=j)`. The good output on this type therefore
has total mass `b_(n,j)(1-o(1))`, spread uniformly over output type `j-k_n`.
As a result,

```
C_(n,M_n) >= sum_a min(b_(n,a),b_(n,a+k_n))
             -Pr(|Bin(n,t)-nt|>Ksqrt(n))-o(1).                 (A11)
```

For any `k_n/sqrt(n)->kappa`, the elementary local central-limit estimate
obtained from Stirling's formula, followed by tail control, yields

```
sum_a min(b_(n,a),b_(n,a+k_n))
  -> integral min(phi_sigma(x),phi_sigma(x+kappa)) dx
   =2 Phi(-kappa/(2 sigma)).                                  (A12)
```

For completeness, on any fixed compact interval in `x`, Stirling gives
`sqrt(n)b_(n,floor(nt+x sqrt(n))) -> phi_sigma(x)` uniformly. The overlap
sum restricted to that interval is a Riemann sum. Outside it, either
binomial tail bounds or the ordinary CLT makes both tails arbitrarily
small. The two Gaussian densities cross at `x=-kappa/2`, giving (A12).

Take `liminf_n` in (A11), then let `K` tend to infinity, then let the fixed
`kappa` decrease to `2c`. This proves the lower half of (A8). When `c=0`,
this sequential limiting argument uses every fixed `kappa>0` and then
`kappa downarrow0`; it does not assume an unproved uniform Stirling bound
at `kappa=0`, nor a uniform diagonal selection. Thus it also proves reliable
simulation for all arbitrary `o(sqrt(n)log n)` perturbations in (A7).

### 5.2. Converse for every advice-assisted quantum receiver

Apply Proposition A1 and write its extracted classical kernel as `W`.
Let

`b_a=sum_s p_n(s) W(a|s) d^(-2|a\\s|)` and `z_a=min(p_n(a),b_a)`.

For `b_a>0` define the successful subcoupling

```
mu(s,a)=p_n(s)W(a|s)d^(-2|a\\s|) z_a/b_a,                     (A13)
```

and set it to zero otherwise. Its total mass is the overlap. Its source
marginal is bounded by `p_n`; its target marginal is `z<=p_n`. Hence
source- and target-weight atypical events each cost at most the appropriate
binomial tail, regardless of code design or shared randomness.

Fix `K>0`, let `u_n=floor(n^(1/4))`, and discard pairs with more than `u_n`
missing late ones. Their total mass is at most `d^(-2u_n)`, which tends
to zero. Restrict both weights `j=|s|`, `a=|a|` to `nt +/- Ksqrt(n)`.
For `c>0`, fix `epsilon` with `0< epsilon<2c`, and put `g=2c-epsilon>0`.
We show that the remaining subcoupling mass with

`j-a < g sqrt(n)`

tends to zero, uniformly over all codes.

Condition on a deterministic component of the code. Its output codebook
has at most `M_n` words. For any one central output word of weight `a`,
the number of source words of weight `j` having exactly
`ell=|A\\S|<=u_n` is

```
binom(a,ell) binom(n-a,j-a+ell).                                (A14)
```

Impossible binomial coefficients are zero. Uniformly over central `j,a`,
`ell<=u_n`, and `j-a< g sqrt(n)`,

```
log[(A14)] <= (g/2+o(1))sqrt(n)log n.                           (A15)
```

Here is a direct bound, avoiding a hidden uniformity assumption. For
`0<=r<=Bsqrt(n)`, the inequality
`log binom(n,r)<=r log(en/r)` implies
`log binom(n,r)<=0.5 r log n+O_B(sqrt(n))`, because
`x log(e/x)` is bounded above on `[0,B]`. The first factor in (A14) costs
at most `u_n log(en/u_n)=o(sqrt(n)log n)`. The second has
`r=j-a+ell< g sqrt(n)+u_n`; apply the displayed bound. Summing over the at
most `(n+1)^2` choices of `j,ell` adds only `O(log n)`.

Every central source atom has probability

`p_n(s)=exp[-n h(t)+(j-nt)log(t/(1-t))]
       <=exp[-n h(t)+O_(K,t)(sqrt(n))]`.

Multiplying this atom bound, (A15), and the number `M_n` of codewords,
the mass of the specified low-separation pairs is at most

`exp[-(epsilon/2+o(1))sqrt(n)log n] -> 0`.

The bound is uniform over deterministic components, so it survives every
mixture, stochastic encoder, and extracted quantum receiver. Dropping
the Bell penalty only enlarged this counted bad mass.

Up to the two binomial tails and vanishing errors, the successful
subcoupling is therefore supported on `J-A>=g sqrt(n)`. For any real cut
`r`, its mass is bounded by

`Pr(A< r)+Pr(J>=r+g sqrt(n))`,

because every pair with `A>=r` must satisfy the latter source event.
Choose `r=nt-g sqrt(n)/2`; lattice rounding changes only `o(1)`.
The ordinary binomial CLT makes this bound tend to
`2 Phi(-g/(2sigma))`. Let `K` increase to infinity and `epsilon` decrease
to zero, proving `limsup C<=2Phi(-c/sigma)`. For `c=0`, the trivial bound
`C<=1` is exactly the needed converse. This completes (A8).

### Corollary: sharp message budget for a prescribed nontrivial error

For fixed `0< eta<1`, let `M_n^*(eta)` be the smallest message bound allowing
`delta_(n,M)<=eta`. Monotonicity in `M` and (A8), applied with fixed values
of `c` on either side of

`c_eta=sigma Phi^(-1)((1+eta)/2)`,

give

```
log M_n^*(eta)
   =n h(t)-c_eta sqrt(n)log n+o(sqrt(n)log n).                   (A16)
```

For a fixed-length binary message the minimum number of bits is therefore

```
h_n^*(eta)
   =n h_2(t)-c_eta sqrt(n)log_2 n+o(sqrt(n)log n).               (A17)
```

The ceiling needed for an integer bit count is only `O(1)`. The statement
does not identify a smaller-order constant or an exact finite-n code.

## 6. Exact finite example: one advice bit beats one revealed coordinate

Let `n=2`, `t=1/2`, `d=2`, and `M=2`. Number masks `0,1,2,3` in binary.
Using shared randomness, choose one of the following deterministic maps
from the future mask `S` to the early-selected late mask `A`:

| Map `(h(0),h(1),h(2),h(3))` | Mixing probability |
| --- | --- |
| `(0,0,0,3)` | `1/3` |
| `(2,1,2,1)` | `5/12` |
| `(2,1,2,2)` | `1/6` |
| `(2,3,2,3)` | `1/12` |

Every map has at most two distinct outputs, so only one advice bit is sent.
Their Bell-good vector is exactly `(1/4,1/4,1/4,7/64)`, giving
`C=55/64`, `delta=9/64`.

For an exact matching dual in (A2), choose
`v=(11/32,5/8,5/8,1)`. The target contribution is `45/128`. The best
linear payoffs for the six size-two codebooks, in lexicographic order, are
`31/64,31/64,65/128,65/128,65/128,65/128`. Single-codeword sets cannot be
better than a containing pair. Thus the exact dual objective is
`45/128+65/128=55/64`. The one-bit optimum is proved by rational arithmetic.

The baseline fixed-coordinate theorem gives only `C=13/16`, `delta=3/16`
when one specified future bit is revealed. The compressed-advice improvement
is therefore strict already at two carriers; it is not a relabeling of the
coordinate-foresight formula.

## 7. Scope and attribution

The fixed-rate proof uses classical type covering/counting and the already
proved quantum reduction mechanism. These techniques must not be described
as new general information theory. The substantive candidate increment is
their exact resource-constrained strategy law and, especially, the unusual
`sqrt(n)log n` operational window caused by one-sided deletion with a
distributional target. The hidden common-randomness contract is material.

No conclusion here covers quantum advice, entanglement with the oracle,
advice available to the tester, variable expected-length messages, adaptive or additional oracle
queries or communication after the initial message, dimensions varying with `n`, or the online Markov/HMM
problem. The source-coding and coordination comparisons are restricted to the precise operational contracts and accessible primary versions identified in the references.


# Part O. Genuine online memory exponents and a law-independent causal processor

This part addresses the online model of Part C, with every current output
returned before the next fresh input. It does not reinterpret the offline
processor of Part M as a causal one. The physical inputs, exogenous fully
visible masks, arbitrary receiver quantum memory, and adaptive reference-
entangled testers remain exactly those of C0. All logarithms are natural.

## O0. Finite causal experiments and their success polytopes

First fix a finite causal experiment of length k. Let p be its source mask
word law and q its target mask word law. The local dimensions are at least
two, and

    c_k(x,y) = product_t product_{i in y_t \ x_t} d_i^(-2).

Write W(y||x) for a block-internal causal router, with no access to a later
source mask when producing the current target mask. Let

    b_W(y) = sum_x p(x) W(y||x) c_k(x,y).

The full set of these success vectors is a compact convex polytope: causal
path kernels satisfy finitely many linear nonanticipation constraints, and
the map W -> b_W is linear. Equivalently, it is the convex hull of the
success vectors of all deterministic causal policies. Randomizing a full
table of decisions before the experiment proves this last assertion;
conditioning decisions on earlier output masks introduces no additional
deterministic maps, because those masks are already functions of the source
prefix under a deterministic policy.

Restrict the vector coordinates to Y = supp(q), and call the resulting
projected polytope K. Do not impose sum_y b(y)=1 or b=q: in general
sum_y b(y)<=1. Output words outside supp(q) remain legitimate physical
outputs but give no target overlap. Projection, rather than deletion of
causal decision branches, is the correct way to remove them.

The polytope contains a vector b_0 strictly positive on Y. Indeed the router
that samples the target process independently of the source is causal and
has

    b_0(y) = q(y) sum_x p(x)c_k(x,y) >= c_min q(y) > 0,

where c_min=min_{x,y}c_k(x,y)>0. This positivity is used only in support and
approximation arguments; it does not exclude other vectors with zero
coordinates.

For a probability vector r on Y and a nonnegative subprobability vector b,
use the unnormalized relative entropy

    D(r||b) = sum_y r(y) log(r(y)/b(y)),

with 0 log(0/b)=0 and D=+infinity if r(y)>0=b(y). It is nonnegative when
sum_y b(y)<=1. Set

    J_K(r) = min_{b in K} D(r||b),
    E(K,q) = min_{r in Delta(Y), b in K}
                 max{D(r||q), D(r||b)}.                         (O1)

These are finite minima. Compactness and lower semicontinuity give
attainment, and the positive b_0 gives a finite comparison point. The
program in (O1) is a finite convex optimization: both relative entropies
are jointly convex in their relevant variables, and K is a polytope.
Convexity here concerns the mathematical optimization, not a claim that
the full causal polytope has polynomial size in k.

## Lemma O1. Exact success-tree reduction for serial independent blocks

Run m independent copies of the above source experiment in chronological
order. Every block finishes its k output deadlines before the next block
starts. The target consists of m independent copies of q. Allow a receiver
arbitrary quantum memory and adaptation both within and between blocks.
Let A_m^ser be one minus the optimal adaptive strategy error, using the half-trace-norm normalization of C0/S1.

Then

    A_m^ser = max_B sum_{y_1,...,y_m}
                       min{product_j q(y_j), B(y_1,...,y_m)},     (O2)

where B ranges over subprobability trees

    B(y_1,...,y_m) = product_j b_j(y_j | y_1,...,y_{j-1}),
    b_j(. | history) in K.                                     (O3)

The maximization is attained.

**Proof.** Part C1 first reduces arbitrary quantum receivers to global
causal classical routers without weakening the strategy norm. For such a
router, condition the past source histories on a fixed output-block
history and on all earlier Bell tests being good. If that history has
positive good mass, this is an ordinary probability distribution on past
source and decision histories, weighted by their actual source law,
routing probabilities, and earlier success factors.

The next source block still has law p independently of that entire past:
the source blocks are independent, and success in earlier blocks depends
on no later source mask. For every fixed old history, the receiver's next
block decision rule is causal internally. Averaging these rules against
the normalized good-history distribution is a convex combination of
causal block kernels. Its success vector therefore belongs to K. This
proves the factorization (O3). A zero-good-mass history can be assigned
any element of K, because it contributes zero to every subsequent leaf.

This conditioning is a mathematical argument, not a Bell-success signal
made available to a physical receiver. Conversely, for any tree in (O3),
choose a causal block router representing the selected vector at each
output-block history. The receiver can implement that selection using
its own past classical output masks; it needs no Bell outcome. Success
masses then multiply exactly as in (O3). C1 gives its full strategy-norm
overlap (O2). Finite-horizon compactness gives attainment. In particular,
private old source masks and old quantum memory cannot enlarge the
conditional set K in an independent future block. ∎

## Lemma O2. Controlled type bound, with zero coordinates allowed

Let Y have s elements. For any tree B in (O3), any length-m empirical
distribution r, and its type class T_r,

    B(T_r) <= exp[-m J_K(r)].                                   (O4)

**Proof.** For every positive vector f on Y put

    M(f) = max_{b in K} sum_y b(y)f(y) > 0.

Backward induction through the subprobability tree gives

    sum_{y^m} B(y^m) product_j f(y_j) <= M(f)^m.

The product on a type class is exp[m sum_y r(y)log f(y)]. Hence

    B(T_r) <= exp[-m sup_u {< r,u>
                              - log max_{b in K}< b,exp(u)>}].    (O5)

The supremum in (O5) equals min_{b in K}D(r||b). Here are the support
details. For epsilon in (0,1), replace K by

    K_epsilon = (1-epsilon)K + epsilon b_0.

All of its coordinates are positive. The usual finite relative-entropy
variational identity and convex minimax, applied to
< r,u>-log< b,exp(u)>, give the equality for K_epsilon. The function is
convex in b, concave in u, continuous on this positive compact set in b,
and u ranges over a convex Euclidean space, so no compactness of the
u-domain is needed for the compact-side minimax theorem.

Write M_epsilon for the corresponding maximum. Because b_0 belongs to K,

    (1-epsilon) M(f) <= M_epsilon(f) <= M(f).

Consequently the two variational suprema differ by at most
-log(1-epsilon). On the entropy side, K_epsilon is a subset of K, while
for every b with finite D(r||b),

    D(r||(1-epsilon)b+epsilon b_0)
       <= D(r||b)-log(1-epsilon).

Thus its entropy minimum also converges to J_K(r). This proves the
variational identity without a convention-dependent Renyi endpoint or
an unsupported interchange across zero coordinates. Substitution in
(O5) proves (O4). ∎

## Theorem O3. Exact serial causal exponent; adaptation does not improve it

**Attribution.** The asymptotic assertion is an application of the adversarial Chernoff theorem [F7, Theorem 7], after the physical reduction O1 and the addition of a cemetery outcome. The proof below is retained to give explicit finite bounds (O7)-(O8) and all support details.

For the serial independent experiment of Lemma O1,

    lim_{m->infinity} -(1/m)log A_m^ser = E(K,q).                 (O6)

There exists one fixed internally causal block router, independent of m,
whose independent repetition attains this exponent. This statement
allows, and bounds, all competing cross-block adaptations and quantum
memories; it is not an assumption that the optimizer is local.

More precisely, let R_m be the finite set of length-m types on Y and put

    F_m = min_{r in R_m} max{D(r||q), J_K(r)}.

Then

    (m+1)^(-s) exp(-m F_m) <= A_m^ser
                             <= (m+1)^s exp(-m F_m).            (O7)

For every m the best fixed product block router has overlap at least

    (m+1)^(-2s) A_m^ser.                                       (O8)

**Proof.** The target type probability is at most exp[-mD(r||q)]. By
(O4), the success-tree probability of that type is at most
exp[-mJ_K(r)]. Aggregating the capped overlap over each type can only
increase it:

    sum_{y^m in T_r} min{q^m(y^m),B(y^m)}
       <= min{q^m(T_r),B(T_r)}.

There are at most (m+1)^s types, giving the upper half of (O7).

For a minimizing type r, choose b in K minimizing D(r||b). Under the
fixed product router realizing b, both q^m and b^m are constant on T_r.
The elementary multinomial bound

    |T_r| >= (m+1)^(-s) exp[m H(r)]

therefore gives overlap on that type at least

    (m+1)^(-s) exp[-m max{D(r||q),D(r||b)}].

This proves the lower half and (O8).

Clearly F_m>=E(K,q). For the reverse limiting inequality, take a
minimizing pair (r_*,b_*) in (O1), first replace b_* by the positive
(1-epsilon)b_*+epsilon b_0, and approximate r_* by types. For fixed
epsilon both entropy expressions are continuous in r, including at
r(y)=0. The cost of the positive replacement is at most
-log(1-epsilon). Let m tend to infinity, then epsilon decrease to zero.
Thus F_m converges to E(K,q), proving (O6).

Finally, for a fixed b, the same elementary type argument gives the
product overlap exponent min_r max{D(r||q),D(r||b)}. Coordinates with
b=0 can be restricted to its support; q need not renormalize on that
support, because the displayed relative entropy already accounts for
the missing target mass. A minimizing pair (r_*,b_*) in (O1) makes the
fixed-b exponent equal to E(K,q). A causal router realizing b_* exists
by the definition of K, and proves the fixed-router assertion. ∎

This is a general finite-experiment statement after the quantum
reduction. The entropy type method and convex minimax are classical
tools. The new operational conclusion is the constrained set K of
internally causal erasure routes, rather than the unrestricted row
stochastic set of the inherited offline theorem.

## O4. Effective certification of the finite convex program

For rational finite source/target data and integer dimensions, (O1) has
an effective certified approximation to arbitrary precision. There is
no requirement to solve a real-valued optimization exactly.

One explicit procedure uses the positive regularization above. Let
E_epsilon be (O1) with K_epsilon. Then

    E(K,q) <= E_epsilon <= E(K,q)-log(1-epsilon).                 (O9)

In K_epsilon every coordinate is at least
epsilon c_min q_min, with q_min=min_{y in Y}q(y)>0. Enumerate the finite
deterministic causal policies, and grid their convex mixture weights
and the probability vector r with rational meshes. The images under
W->b are rational and give an explicit covering of K_epsilon. On this
positive compact domain the objective has an explicit modulus from
finite entropy continuity and the derivative bound
|d(log z)/dz|<=1/(epsilon c_min q_min). A grid minimum, this modulus,
the error -log(1-epsilon), and outward-rounded logarithms enclose the
true value. This deliberately slow procedure proves computability;
it does not claim favorable complexity or a polynomial policy count.
Primal/dual convex certificates may be used instead.

## O5. The genuine online exponent under uniform cut comparisons

Now take a stationary or otherwise consistently specified sequence of
source word laws p_n and target word laws q_n on fixed one-time alphabets
X,Y. Let a=|X|, b=|Y|, and assume the pointwise cut inequalities of Part M:

    a_P p_n(x)p_m(z) <= p_{n+m}(xz) <= b_P p_n(x)p_m(z),
    a_Q q_n(y)q_m(w) <= q_{n+m}(yw) <= b_Q q_n(y)q_m(w),            (O10)

where 0< a_P,a_Q<=1<=b_P,b_Q< infinity. Write

    alpha=min(a_P,a_Q), beta=max(b_P,b_Q),
    h_-=-log alpha, h_+=log beta, C=h_-+h_+.

Let c_*=min_{x,y}c(x,y)>0 and L=-log c_*. If alphabets are restricted,
one may instead use the same conservative L=2 sum_i log d_i as Part M.
Let A_n^c=1-delta_c(p_n->q_n) in the actual n-turn online model of C0.
For each k construct K_k from the k-turn internally causal experiment
with source p_k, and set

    E_k^c = E(K_k,q_k).                                        (O11)

Here q_k is restricted to its positive support in (O1), as before.

## Theorem O4. Online memory exponent and a certified O(1/k) hierarchy

The limit

    E_c = lim_{n->infinity} -(1/n)log A_n^c                      (O12)

exists in [0,L]. For every positive k,

    (E_k^c-h_+)/k <= E_c <= (E_k^c+h_-)/k.                      (O13)

In particular,

    E_c = lim_k E_k^c/k
        = sup_k (E_k^c-h_+)/k
        = inf_k (E_k^c+h_-)/k.                                (O14)

Intersecting (O13) with [0,L] gives a certificate of width at most C/k,
plus the certified optimization error divided by k. An individual
finite causal LP value A_k^c is not being confused with its repeated-
experiment exponent E_k^c.

**Proof.** The pointwise bounded-ratio comparison in M1 is valid for
any one fixed global causal router, since all weights are nonnegative.
Maximizing over the same set of causal path kernels preserves it.
The set of kernels is defined by timing, not by the probability values
of p_n or q_n. Zero-probability source histories can be completed
arbitrarily, exactly as in C1.

Concatenating two causal routers is causal, and
min(uv,st)>=min(u,s)min(v,t). Hence

    A_{n+m}^c >= alpha A_n^c A_m^c.                            (O15)

Also 1>=A_n^c>=A_{n+1}^c>=c_*^(n+1)>0. The monotonicity follows by
restricting a causal router to its first n turns and discarding the
last target output; summing the last success masses cannot exceed
the prefix success mass. The lower bound uses a source-independent
causal router that samples q_n. Fekete's lemma applied to
-log A_n^c+h_- therefore proves (O12) and

    E_c = inf_n [-log A_n^c+h_-]/n.

For m blocks of length k, repeated cut comparison gives

    alpha^(m-1) A_m^{ser,[k]} <= A_{mk}^c
                                <= beta^(m-1) A_m^{ser,[k]},    (O16)

where the middle object has the true temporal laws and the flanking
object is the optimal *chronologically serial* iid-block experiment.
Within every block it retains every original output deadline. It is
not an offline experiment on a giant k-position input.

Apply Theorem O3 to the serial experiment, take logarithms, divide by
mk, and let m tend to infinity. This proves (O13). Letting k grow gives
all equalities in (O14). ∎

Strictly positive stationary finite mask Markov chains and stationary
finite hidden-Markov sources/targets with strictly positive hidden
transition matrices satisfy (O10) by the already proved M4/M5 cut
argument. The latter statement permits emission zeros and observed
processes with no finite Markov order. The new assertion here is the
online exponent and causal optimization hierarchy for these models.
It does not require the receiver to observe a hidden HMM state.

## Corollary O5. Fixed causal blocks approximate the optimum exponent

For every k there is one k-turn causal router W_k such that repetition
of W_k on consecutive k-blocks of the true temporal source has an
overlap exponent E_c^(k) satisfying

    E_c <= E_c^(k) <= (E_k^c+h_-)/k <= E_c+C/k.                  (O17)

**Proof.** Choose the fixed optimizer supplied by O3 for the iid
k-block experiment. For its repetition on the true source, the ideal
success word laws inherit the source cut inequalities: sum (O10)
against the nonnegative product of the fixed causal block kernels and
the success weights. The target laws have their own cut inequalities.
The fixed-router overlap therefore satisfies the product lower bound
with factor alpha, so Fekete gives its exponent. Comparison with the
iid repetition gives the upper bound (E_k^c+h_-)/k. Global causal
optimality gives the lower bound E_c, and (O13) gives the last step.
A remainder of fewer than k turns can use an independent uniform
target-mask route; it changes the logarithm by a bounded amount and
does not change the limiting exponent. ∎

## O6. A law-independent universal causal processor

Let N_k be the number of all deterministic causal policies on a k-turn
block with input-mask alphabet X and output-mask alphabet Y. They may
be enumerated as functions

    y_t=f_t(x_1,...,x_t),  1<=t<=k,

so one can take

    N_k = b^(sum_{t=1}^k a^t).                                (O18)

Duplicate success vectors do not matter. If some source histories are
impossible, still keep the same full policy list: the construction must
not need the source law. When b=1 there is only one policy.

For n=mk+r, 0<=r< k, first sample a uniform Dirichlet distribution theta
on these N_k policy labels. In each complete block sample a policy
label independently with law theta and implement that policy causally
by keep, discard, and maximally mixed replacement. Use independent
uniform output masks for the final r turns.

Equivalently, the policy labels can be sampled from an ordinary Polya
urn with one initial count per policy. This gives exactly the same
finite distribution without storing a continuum-valued theta. The
processor has classical memory but no knowledge of p_n, q_n, hidden
states, transition matrices, or mixing constants. It obeys every
original output deadline. It is not a claim of efficient computation
or bounded-size classical storage.

### Lemma O6. A finite universal ratio for serial blocks

For the iid serial k-block experiment, let U_m^{ser,[k]} be the overlap
of the above mixture on its m full blocks. Write s_k=|supp q_k|. Then

    U_m^{ser,[k]} >= A_m^{ser,[k]} /
       [binom(m+N_k-1,N_k-1) (m+1)^(2s_k)].                   (O19)

**Proof.** Write v_1,...,v_{N_k} for the projected ideal vectors of
the deterministic policies. Every b in K_k is some convex combination
b_lambda=sum_j lambda_j v_j. For any list of m policy labels with
counts n_1,...,n_{N_k}, integration against the uniform Dirichlet law
gives

    E_theta product_j theta_j^(n_j)
      = (N_k-1)! product_j n_j! / (m+N_k-1)!
      = 1/[binom(m+N_k-1,N_k-1) binom(m;n_1,...,n_{N_k})].

The probability of that count type under any lambda is at most one,
so the right side is at least
product_j lambda_j^(n_j)/binom(m+N_k-1,N_k-1).
Expand product_l b_lambda(y_l) into the nonnegative sum over policy
labels. The universal ideal vector dominates every b_lambda^m
pointwise by the same inverse-binomial factor. Capped overlap respects
this lower bound. Apply (O8) to the best fixed product vector to obtain
(O19). The Dirichlet mixture's overlap is computed after mixing the
processes; no false equality between overlap-of-mixture and average
overlap is used. ∎

## Theorem O7. Universal online attainment under temporal memory

Let U_n^(k) be the overlap of this actual causal processor on the true
temporal laws satisfying (O10). For m>=1 and r=n-mk,

    alpha (alpha/beta)^(m-1) (c_*/b)^r
    ------------------------------------------------ A_n^c
    binom(m+N_k-1,N_k-1) (m+1)^(2 b^k)

       <= U_n^(k) <= A_n^c.                                  (O20)

The initial alpha can be omitted when r=0. Keeping it gives one
formula valid for every remainder.

Choose, for example, with a_bar=max(2,a),

    k_n = min(n, max(1, floor(
              log(log(n+exp(exp(1)))) / (2 log a_bar) ))).      (O21)

Then k_n tends to infinity, k_n=O(log log n), and the same sequence
of law-independent causal processors satisfies

    lim_n -(1/n)log U_n^(k_n) = E_c                           (O22)

for every pair of laws satisfying the cut assumption, including the
positive Markov and hidden-Markov models above.

**Proof.** On the mk prefix the fixed universal mixture has true
overlap at least alpha^(m-1) times its iid-block overlap. The true
optimal causal overlap is at most beta^(m-1) times the iid serial
optimum. Combine these comparisons with (O19), replacing s_k by the
law-independent bound b^k. A uniform tail route has overlap at least
(c_*/b)^r. One further cut comparison supplies alpha when r>0, and
A_{mk}^c>=A_n^c gives (O20). The upper bound is optimality.

The number of weak count compositions obeys

    binom(m+N_k-1,N_k-1) <= (m+1)^(N_k-1).

Taking logarithms of (O20) bounds the normalized excess exponent by

    [(m-1)C+h_-+r(L+log b)
       +(N_k-1+2b^k)log(m+1)]/n.                             (O23)

For a>=2, (O18) and (O21) give
N_k=exp[O(sqrt(log n))]=n^{o(1)}; for a=1, N_k=b^k is only a
fixed power of log n. In both cases b^k is a fixed power of log n.
Thus the last term in (O23) tends to zero. The cut term is O(1/k),
and the remainder term is O(k/n); they also tend to zero. Combine
with the established optimum limit (O12). ∎

## O7. Boundaries and the precise increment

The finite convex program retains the internally causal policy
constraint. Replacing K_k with success vectors of arbitrary offline
row routers gives a different, weaker obstruction and reverts to the
earlier offline hierarchy. Conversely, the new result covers all
online receivers with quantum memory, not only the displayed universal
class. The optimizer in the finite serial experiment may benefit at
finite m from adaptation; (O8) is a polynomial loss bound and (O6) is
an exponent equality, not finite-size equality.

The universal construction uses double-logarithmic block length because
the catalogue of deterministic *causal policies* is exponentially large
in the number of source-prefix histories. The earlier offline rowwise
Dirichlet mixture and its logarithmic block length cannot simply be
relabelled as this processor. No favorable runtime or memory-complexity
claim accompanies (O21).

No new full dichotomy is claimed here. The offline stochastic-order
criterion M9 does not settle whether E_c=0 forces exact causal
simulation at every finite horizon. That question requires an
additional causal argument and is not a consequence of the bounds
above. Nor is a finite first-order pair-state Markov coupling silently
assumed sufficient for the whole causal problem.

The new closed obstruction addressed by this part is the previously
unresolved *genuine online temporal-memory exponent*. It supplies an
explicit convergent convex certificate, near-optimal fixed causal
blocks, and one law-independent online processor. These follow from
the physical success-tree identification, a finite controlled-type
refinement of the established adversarial Chernoff argument [F7], and
the inherited quantum finite-horizon reduction and cut comparison. The
generic adaptive Chernoff exponent, classical entropy, Dirichlet, and
subadditivity tools are not claimed as new inventions.



# References for the new parts

[F1] P. Cuff, *Distributed Channel Synthesis*, IEEE Transactions on Information Theory 59(11), 7071-7096 (2013), DOI: [10.1109/TIT.2013.2279330](https://doi.org/10.1109/TIT.2013.2279330). Author version: [arXiv:1208.4415](https://arxiv.org/abs/1208.4415).

[F2] N. Saldi, T. Linder and S. Yüksel, *Randomized Quantization and Source Coding with Constrained Output Distribution*, IEEE Transactions on Information Theory 61(1), 91-106 (2015). Author version: [arXiv:1309.2915](https://arxiv.org/abs/1309.2915).

[F3] N. Saldi, T. Linder and S. Yüksel, *Output Constrained Lossy Source Coding with Limited Common Randomness*, IEEE Transactions on Information Theory 61(9), 4984-4998 (2015). Author version: [arXiv:1411.5767](https://arxiv.org/abs/1411.5767).

[F4] A. Oufkir, M. X. Cao, H.-C. Cheng and M. Berta, *Exponents for Shared Randomness-Assisted Channel Simulation*, IEEE Transactions on Information Theory 72(5), 2624-2640 (2026), DOI: [10.1109/TIT.2026.3665384](https://doi.org/10.1109/TIT.2026.3665384). Author version: [arXiv:2410.07051](https://arxiv.org/abs/2410.07051). The author manuscript and author publication record were inspected; the final publisher layout was not audited.

[F5] X. He, S. S. Pradhan and A. Winter, *On the Strong Converse Exponent and Error Exponent of the Classical Soft Covering*, [arXiv:2409.18307v4](https://arxiv.org/html/2409.18307v4), 30 March 2026. Comparisons concern the abstract, model, Theorem 20, Theorem 21 and Proposition 33; the complete proof was not independently audited here.

[F6] A. Maor and N. Merhav, *On Joint Information Embedding and Lossy Compression*, author manuscript, Section 8.1, equations (68)-(76), [author-hosted PDF](https://ece.technion.ac.il/wp-content/uploads/2021/01/publication_450-1.pdf). Used for the classical one-sided Bernoulli rate-distortion comparison; no publication metadata beyond the verified author text is assumed.

[F7] F. G. S. L. Brandão, A. W. Harrow, J. R. Lee and Y. Peres, *Adversarial Hypothesis Testing and a Quantum Stein's Lemma for Restricted Measurements*, IEEE Transactions on Information Theory 66(8), 5037-5054 (2020), DOI: [10.1109/TIT.2020.2979704](https://doi.org/10.1109/TIT.2020.2979704). [Author PDF](https://homes.cs.washington.edu/~jrl/papers/pdf/bhlp.pdf); [institutional publication record](https://authors.library.caltech.edu/records/exs50-4wt58). The comparison uses the classical adaptive model and Theorem 7, including its zero-support regularization. The same work is already reference [16] in the inherited Appendix B; the direct O3 relation is made explicit here.

# Appendix P. Complete preceding manuscript

In the cumulative manuscript, the following earlier manuscript is retained in full. Its statements remain in their original operational scope; results proved there are not counted as new contributions of Parts A and O. Its local theorem labels and references are unchanged. The new parts distinguish oracle-aided advice, genuine online temporal memory, and the inherited offline problem.

# Causality and temporal memory in correlated quantum erasure simulation

Exact causal optimization, offline–causal separation, and optimal memory exponents

# Abstract

We compare fully flagged quantum erasure processes using receiver-side operations on the entire unknown input, including its entanglement with an arbitrary reference. For arbitrary finite exogenous mask histories, fresh input ports and fixed output deadlines, we prove that optimization over all quantum receivers with memory is exactly a finite linear program over nonanticipating mask routers. The operational error is the full adaptive strategy half-distance. A success-conditioned domination argument proves the converse without assuming that an arbitrary receiver is classical; a common sequential teleportation circuit proves attainment against adaptive testers. The program gives an exact causal stochastic-order criterion and a dynamic-program dual.

For a two-stage family with matching source and target selection laws p=q and all early outputs due before any late input, waiting for the future mask permits exact offline simulation, whereas the optimal causal error approaches one. We give the exact finite-size fractional-knapsack solution, a sharp positive exponent for every nondeterministic repeated finite mask law with p=q, a scalar variational formula for general p,q, and an exact law for preview of predetermined coordinates. For independent masks of survival probability t and carrier dimension d, the exponent is D(a||t)=a[-log(t+(1-t)d^(-2))], at its unique root a in (0,t).

A separate offline analysis treats genuine temporal memory. Uniform cut likelihood-ratio bounds yield a convergent finite-block enclosure of the optimal error-complement exponent, with explicit O(1/k) width. Stationary positive Markov chains and stationary finite hidden-Markov models with strictly positive hidden transition matrices satisfy these bounds. One law-independent processor using logarithmically growing groups attains the optimal exponent for every such pair of processes. These mixing models have an exact dichotomy: simulation is exact at every length, or the optimal error tends to one exponentially. Within these classes, different temporal laws with identical one-time marginals therefore cause exponential failure in both directions. A common-shock counterexample shows why arbitrary stationary memory is excluded. A full-retention target admits an exact Perron formula and a continuous range of exponents at the same one-time source channel.

The complete preceding mathematical manuscript is preserved as Appendix H. Its finite routing formula, independent-block exponent, universal mixture, local-order geometry and Gaussian limits are inherited results. Strategy norms, quantum combs, causal transport, teleportation simulation, type methods, Doeblin concentration and Perron theory are established tools. The present claims concern the stated operational erasure models; they do not assert an encoding-capacity theorem, arbitrary hidden-flag reduction, global priority or conclusions beyond the stated resource models.

# 1. Reading map and distinct operational questions

The physical task is to transform the output of a fixed source erasure process into the output of a specified target process. The receiver has no access to an encoder before the loss, nor to the inaccessible source environment. A mask records all surviving subsystems and is revealed orthogonally. All dimensions are at least two. Throughout, an error complement 1-delta is not a heralded success probability.

| Part | Allowed time structure | Error criterion | Main result |
|---|---|---|---|
| C | Each current output is returned before the next fresh input; arbitrary temporal mask memory | Adaptive strategy half-distance | Exact causal LP, causal stochastic order and dynamic dual |
| S | Two synchronized stages, with n carriers in each; every early output precedes every late input | Adaptive strategy half-distance | Offline error zero versus causal error tending to one; exact finite optimum and exponent |
| M | The receiver may wait for the entire length-n output and its masks | Half diamond distance of the full block channel | Exact memory exponent, universal local groups, mixing dichotomy and spectral law |
| H | Complete earlier mathematical content | The specific offline criteria stated there | Inherited mathematical foundation and all earlier correct results |

The online and offline metrics must not be substituted for one another. Part M does not prove a causal memory exponent. Part S is not an interleaved stream in which each two-turn pair finishes before the next pair starts. Part C allows zero-probability mask trajectories and arbitrary exogenous history laws; the positive-memory assumptions in Part M apply only where stated.

Parts C, S and M contain complete proofs, not a list of conjectured extensions. Equation and theorem labels are local to their lettered part. Appendix H preserves its local numbering, including its own Appendix B. New statements referring to inherited Theorems 1, C, P2 or U mean those in Appendix H's Appendix B. Appendix H preserves the complete earlier mathematical content, with standardized typography; its older front matter and date describe that earlier manuscript.

# 2. Relationship to established work

General channel comparison and restricted convertibility already possess operational characterizations. Jenčová [N1] treats postprocessing deficiency and explains how combs and parallel or sequential schemes fit the broader theory. The new problem is an exact evaluation for flagged irreversible losses with the stated timing restrictions; the metric and comparison framework are inherited concepts. Gutoski [N2] and Chiribella–D'Ariano–Perinotti [N3] supply the established interactive-strategy and network setting. A Choi trace-distance calculation alone would be insufficient for an arbitrary process; Part C supplies the common sequential simulation needed for the present special class.

Causal transport [N4,N7] already formalizes the information constraint behind nonanticipating kernels and distinguishes it from unrestricted coupling. No novelty attaches merely to observing that future information can help a classical coupling. Churilov [N5, Section III, Theorem 3] is a close quantum comparison: for orbit-resolving random-unitary histories, arbitrary output-side quantum memories are allowed and a correction history sampled initially attains the optimum obtained even after allowing a global offline CPTP map. Part S exhibits the opposite behavior for the flagged-loss family. The distinction is irreversible loss and its weighted causal constraints, not a relaxation of the converter's quantum memory.

Conditional simulation of correlated channel ensembles [N6] already uses history-correlated program states and adaptive-to-block reductions. Our proof employs that established circuit mechanism but optimizes a receiver acting on an existing source process with fixed deadlines. In Part M, blocking and coupling asymptotics are classical tools; [N8] is a relevant classical transport-asymptotic comparison. Neither the existence of an exponent nor an invocation of Perron theory is itself claimed as a new general method. Parallel/sequential channel resource conversions also predate this work [N9], under different errors and allowed resources.

These comparisons delimit claims within the retrieved literature. None of these sources has been identified as independently posing the same exact flagged-erasure question as a previously open problem. The absence of such evidence is not a proof of global novelty. Access versions and limitations are listed below and in the accompanying source register.

# Part C. Exact causal routing for flagged erasure processes

## C0. Operational model and conventions

Fix a finite horizon T. At time t there is a finite set I_t of fresh input carriers, with dimensions d_i >= 2; the sets I_t are pairwise disjoint. Write X_t=Y_t=2^{I_t}. A source draws an exogenous full mask trajectory x=(x_1,...,x_T) with an arbitrary law P, independently of the tester's and receiver's initial states and private randomness. The source law is not changed by their actions, and they have no initial side information about the trajectory. Later tester inputs may become statistically correlated with future masks through observed past outputs; this is allowed. At time t the source reveals x_t and delivers exactly the subsystems of the current input in x_t, tracing out the others. The receiver does not see future masks or the source environment. Correlations in P are unrestricted, and zero-probability paths are allowed.

At time t the receiver must deliver its designated target output for I_t before the next input is supplied. It can use all its received systems, past and present flags, private randomness, and arbitrary quantum memory. It cannot retrieve previous target outputs or encode the sender's fresh input before the source erasure. An arbitrary adaptive tester may prepare the input at time t using its own memory and all preceding target outputs; it retains arbitrary references. Receiver ancillas are initially independent of the tester and the source masks.

The target process draws y~Q independently of the tester's initial state and randomness, and at each time delivers exactly the current subsystems y_t together with orthogonal erasure flags. Its law is similarly exogenous; later adaptive inputs need not remain statistically independent of y. This defines a causal process even when Q has temporal memory: its hidden trajectory may be sampled at the start.

Let delta_c(P->Q) be the infimum, over these receiver protocols, of the operational strategy distance: the supremum over adaptive testers of one half of the trace norm of the difference of their final states. This fixes the normalization without requiring a particular Choi convention for the strategy norm. Set A_c=1-delta_c. It is an error complement, not a heralded success probability.

For each local pair put

    c_t(x_t,y_t)=product_{i in y_t\x_t} d_i^(-2),
    c(x,y)=product_{t=1}^T c_t(x_t,y_t).

A classical causal router is a collection of stochastic kernels

    W_t(y_t | x_1,...,x_t,y_1,...,y_{t-1}).

Its path probability is W(y||x)=product_t W_t(y_t|x_<=t,y_< t). Conditional kernels on unreachable histories can be defined arbitrarily. They do not depend on future x or on any input state.

## Theorem C1. Complete finite-horizon quantum-to-causal-LP reduction

Under precisely C0,

    A_c(P,Q) = max_{causal W} sum_y min{Q(y), b_W(y)},
    b_W(y) = sum_x P(x) W(y||x) c(x,y).                 (C1)

The maximum is attained. A classical router attaining it, followed at every round by retaining available requested inputs and preparing maximally mixed missing requested inputs, attains the quantum optimum against arbitrary adaptive reference-entangled testers. The formula does not constrain the simulator's output flag law to equal Q.

### C1a. A receiver-independent nonadaptive lower-bound tester

Use, at every round, independent normalized maximally entangled pairs for all fresh carriers. Keep the reference halves. Measure the output erasure flag y_t in its orthogonal direct-sum decomposition. For every retained carrier i in y_t, test its output and its original reference with the normalized Bell projector Phi_i; the combined round is called good if all these projectors pass. Discarded target inputs require no test. The tester continues to supply independent fresh Bell pairs regardless of previous results. In particular it sends no success flag back to the receiver. These measurements can equivalently be postponed, since previous outputs never re-enter the receiver and the tester's future inputs do not depend on the outcomes.

Under the target, every round is good, and the final target mask has law Q. For an arbitrary receiver D, let u_D(y) be the probability of output trajectory y with every retained Bell test good. The coarse final measurement consisting of each pair (y,all-good) and an aggregate bad outcome for each y has total variation distance

    1 - sum_y min{Q(y),u_D(y)}.                         (C2)

Indeed the target assigns Q(y) to the good outcomes and zero to every bad outcome, while the receiver's good and bad masses together sum to one. Data processing makes (C2) a lower bound on D's strategy distance.

### C1b. The missing-reference identity

Let J be a collection of current inputs erased by the source but requested by the receiver. In the Bell tester, their reference systems are independent maximally mixed states and are independent of all accessible current inputs and the receiver's memory. For any positive operator Z on the requested output systems, all other references and memory,

    Tr[(Phi_{R_J B_J} tensor H) (tau_{R_J} tensor Z)]
      = (product_{i in J} d_i^(-2))
        Tr[H Tr_{B_J} Z],                              (C3)

for every operator H acting only on the other registers. Here tau_RJ is the product of I/d_i and Phi_RJBJ is the product of normalized Bell projectors. Formula (C3) follows successively from

    Tr_R[(I_R/d) Phi_RB]=I_B/d^2.

Taking H to be the projector for all requested available current inputs, hence 0<=H<=I, bounds simultaneous Bell success by c_t times the probability of that output flag. This holds when the output systems are entangled with each other or with arbitrarily large receiver memory.

### C1c. Constructing a causal classical domination kernel

Fix a source prefix x_<=t, an output prefix y_< t and the event that all earlier Bell tests were good. On a positive-probability history, normalize the receiver memory conditional on these events. Its state depends only on the displayed prefixes, not future source masks: the source is exogenous and only masks up to t have interacted with the protocol; the Bell tester is nonadaptive. Given x_t and the fresh source outputs, let

    h_t(y_t | x_<=t,y_< t)

be the distribution of the receiver's next measured output flag, before the current Bell tests. It is stochastic because the flag instrument is trace preserving after summing outcomes. By (C3), the conditional probability of flag y_t and success of the current Bell tests is at most

    c_t(x_t,y_t) h_t(y_t | x_<=t,y_< t).                 (C4)

Define W_t=h_t on these histories and arbitrarily on all zero-good-mass histories. These are valid classical causal kernels. Applying (C4) recursively, conditional on each fixed full x path, gives

    Pr_D{y,all-good | x} <= W(y||x)c(x,y).              (C5)

A path whose good probability first becomes zero remains zero, so arbitrary completion of W at that history cannot violate (C5). Averaging over the actual exogenous P yields u_D(y)<=b_W(y). Combining with (C2), every quantum receiver has strategy distance at least the right-hand error in (C1). No claim that every receiver itself is a classical router is needed; the success-conditioned domination kernel is sufficient.

### C1d. Achievability in the full adaptive strategy distance

For a given causal W, implement a receiver which at each time samples y_t with W_t, retains every available requested carrier, prepares I/d_i for each requested missing one, and traces out all unrequested systems. The protocol is causal and uses only the allowed data.

For each fixed (x,y), the effective map on the full fresh-input sequence is a product of identity channels on y_t intersect x_t, completely depolarizing replacement channels on y_t\x_t, and trace/erasure channels off y_t. Averaging their input-independent trajectories with law P(x)W(y||x) gives the resulting process. Both this process and the target admit the same causal sequential teleportation circuit applied to their normalized Choi program states: at time t, teleport each fresh input through the t-th resource pair, apply the usual same-round Weyl correction when its flag is retained, and otherwise output the erasure flag. The resource state contains classical correlations between rounds but no actual tester input. Identity, replacement and erasure are teleportation covariant. Therefore the circuit is exact even when the next input is adaptively entangled with previous outputs and tester memory. Connecting any adaptive tester yields a single CPTP map of the initial program state; trace norm contractivity bounds its output distance by half the trace distance of the two program states. The converse Bell tester already supplies the opposite inequality for these particular processes.

For clarity, this program representation is a mathematical representation of the already-constructed effective process. It is not an implementation giving the physical receiver access to future source flags. Its actual implementation remains the causal W protocol above.

The program states are block diagonal in the output path flag y and in a product Bell basis. In the target's good subspace for y, the target is Q(y) times a fixed normalized state (Bell states on retained inputs and maximally mixed references on erased inputs). The simulator is b_W(y) times exactly the same state, by (C3). All remaining simulator weight lies in orthogonal Bell-error sectors. Consequently half of their trace distance equals

    1 - sum_y min{Q(y),b_W(y)}.

This proves the matching upper bound, C1 and attainment once the finite causal-polytope description below is given.

## Corollary C2. Ordinary linear program and causal stochastic order

For every positive source prefix, use the known conditional P(x_t|x_< t). Variables v_t(x_<=t,y_<=t) are the joint prefix probabilities, with v_0=1 and v_t>=0. Impose

    sum_{y_t} v_t(x_<=t,y_<=t)
      = P(x_t|x_< t) v_{t-1}(x_< t,y_< t)                (C6)

for every x prefix and y_< t. On zero-P prefixes use any fixed conditional completion; (C6) forces zero mass whenever the prefix is unreachable. These finitely many linear constraints characterize exactly the distributions P(x)W(y||x). One direction is multiplication of the kernels. In the other direction recover W_t by dividing v_t by the right-hand denominator on its positive entries, with arbitrary stochastic completion elsewhere.

Add variables z_y>=0 with

    z_y<=Q(y),
    z_y<=sum_x c(x,y)v_T(x,y),                        (C7)

and maximize sum_y z_y. The bounded prefix-polytope is compact, so this is an attained LP. For rational P,Q and integer dimensions every coefficient and one optimal solution are rational; this is not a polynomial-in-T complexity claim.

Zero error holds if and only if there is a causal coupling v_T of P and Q supported on y_t subseteq x_t at every time. For the forward direction, C1 and A_c=1 imply sum_y b_W(y)>=1. But sum_y b_W(y)=E[c]<=1, hence c=1 almost surely. Since every d_i>=2, that is precisely the coordinatewise inclusion support. Also min(Q,b_W) must equal Q at every y and both total masses are one, so b_W=Q. Conversely such a coupling implements exact discarding. This is stronger than the inherited noncausal stochastic-order condition: a monotone coupling with access to future source flags need not be causal.

## Corollary C3. Dynamic-program dual with no quantum optimization

For an arbitrary terminal score f:Y_1 x ... x Y_T -> [0,1], define the following backward recursion on all reachable histories:

    V_{T+1}(x_<=T,y_<=T)=f(y_<=T),
    V_t(x_< t,y_< t)=sum_{x_t} P(x_t|x_< t)
         max_{y_t} [c_t(x_t,y_t)V_{t+1}(x_<=t,y_<=t)].  (C8)

Then

    delta_c(P->Q)=max_{0<=f<=1} {E_Q f - V_1}.         (C9)

Proof. For nonnegative a,b, min(a,b)=min_{0<=f<=1}[(1-f)a+fb]. Apply this coordinatewise to (C1). Finite-dimensional minimax on the compact convex prefix-polytope and score cube exchanges max over routers and min over f. For fixed f the routing objective is E_PW[c(x,y)f(y)], whose optimum is exactly (C8), by backward induction. A maximizing local action can be deterministic, although the optimal router in C1 may need randomization. This proves C9. Classical finite-horizon control and LP minimax are background tools; the specific quantum operational reduction is C1.

## C4. What this theorem does and does not settle

The source and target are entire unknown-input processes, not classical-message encoders. The tester can be adaptive, but it cannot choose or correlate the exogenous mask law with its initial state. Hidden erasure flags, input-dependent losses, receivers accessing the source environment, time-travel access to future masks, or altered output deadlines are different models. The LP grows with trajectory space; no general efficient compression for Markov inputs is asserted here. The memory exponent in the separate derivation concerns offline full-block CPTP simulation and must not be substituted for this causal strategy-norm quantity.

The general quantum strategy framework, channel-comparison deficiency, sequential teleportation simulation, causal transport and dynamic programming predate this manuscript. The precise literature comparisons concern the weighted causal routing identity and its derived operational separations.


# Part S. Exact two-stage selection and a sharp causal separation

## 1. Precise two-turn experiment

Let `I` be a finite set. In each of two rounds the tester supplies fresh quantum
systems `(A_{t,i})_{i in I}`, of dimensions `d_i >= 2`. The tester may keep an
arbitrary reference and may choose its second input by a quantum operation on
its first output and memory. All such finite-dimensional adaptive testers are
allowed. The receiver has arbitrary quantum memory, but must return the first
output before receiving the second input or learning the second source mask.
It has no encoder access and no access to the source environment.

The source experiment transmits every first-round input. In round two it draws
an input-independent mask `S` with law `p` on `2^I`, transmits `A_{2,S}`, erases
its complement, and reveals `S` to the receiver. One may equivalently draw `S`
at time zero and keep it inaccessible until round two. The law is independent
of the tester and the receiver's initial memory.

The target experiment samples `A` with law `q` before round one. It transmits
the first-round inputs on `A^c`, erases those on `A`, and announces `A^c`. In
round two it transmits the inputs on `A`, erases those on `A^c`, and announces
`A`. Thus exactly one member of every temporal pair survives in the target.
The target is a causal process with classical memory `A`.

For two processes `C,D`, let

$$
d_{\rm seq}(C,D)=\sup_{\mathsf T}
\tfrac12\|\rho_{\mathsf T,C}-\rho_{\mathsf T,D}\|_1,
$$

where the supremum is over the adaptive testers just described. This is the
operational normalization of the two-turn strategy distance; its range for
normalized processes is `[0,1]`. Put

$$
\delta_{\rm caus}(p,q)=\inf_{\mathcal D_1,\mathcal D_2}
d_{\rm seq}(\mathcal T_q,\mathcal D\circ\mathcal S_p),
\qquad C(p,q)=1-\delta_{\rm caus}(p,q).
\tag{S1}
$$

The infimum is over all causally ordered quantum receiver operations, including
coherent operations across all carriers and unlimited finite quantum memory.
No prechosen classical-router restriction is part of the definition.

For `A subset I` define

$$
c_A=\sum_{S\subseteq I}p_S d_{A\setminus S}^{-2},
\qquad d_U=\prod_{i\in U}d_i.
\tag{S2}
$$

All `c_A` are strictly positive, at most one, and `c_empty=1`.

## 2. Exact theorem for arbitrary correlated future masks

**Theorem S1 (full quantum causal optimum).** For every pair of laws `p,q`,

$$
\boxed{C(p,q)=\max_{r\in\Delta(2^I)}
\sum_A\min\{q_A,r_Ac_A\}.}
\tag{S3}
$$

An optimal receiver needs only classical randomness and the classical record
`A`: it chooses `A~r` before round one, transmits the early complement `A^c`,
then transmits every late surviving member of `A` and fills every missing late
member of `A` with its maximally mixed state. Its output flags are always
`(A^c,A)`. In particular, quantum memory cannot improve the optimum.

### 2.1. Converse against arbitrary quantum receivers

Use the admissible nonadaptive tester that supplies a fresh product of
maximally entangled pairs in each round, keeps every reference, and eventually
measures the output flags and the Bell projectors on target-retained systems.
Dephasing the returned flags cannot increase distance to the target, so it is
harmless to insert it in a proposed receiver.

Let `r_A` be the probability that the receiver's first flag is `A^c` on this
tester. This is a probability law; it is defined only on this test input, and
does not assume that the arbitrary receiver has input-independent flag
probabilities. Causality and the exogeneity of `S` imply that the joint weight
of this first flag and a future source mask `S` is exactly `r_A p_S`.

In the final flag sector `(A^c,A)`, let `u_A` be the total weight passing all
target Bell tests. A receiver may also output a different late mask; such
sectors have zero target weight and need not be credited. Conditional on the
first flag and `S`, the references for the missing late inputs
`A\setminus S` remain independent maximally mixed factors. This remains true
with arbitrary retained quantum memory, arbitrary early quantum operations,
and conditioning on the receiver's late output flag, since no receiver
operation acts on those missing references.

For one missing factor of dimension `d`,

$$
\operatorname{Tr}_{R}[(\tau_R\otimes I_B)\Phi_{RB}]=d^{-2}I_B.
\tag{S4}
$$

Contracting every missing factor leaves an effect at most the identity on the
remaining state. The target-matching branch has trace at most `r_A p_S`.
Consequently

$$
u_A\le\sum_Sr_Ap_Sd_{A\setminus S}^{-2}=r_Ac_A.
\tag{S5}
$$

This upper bound does not require the early Bell tests to succeed; retaining
them can only decrease the left side. The direct sum of the target-good
projectors over those `A` with `q_A>u_A` is one valid final binary effect. Its
target-versus-receiver probability difference is

$$
\sum_A(q_A-u_A)_+\ge
1-\sum_A\min\{q_A,r_Ac_A\}.
\tag{S6}
$$

This one tester therefore proves the lower bound in (S3) for every quantum
receiver. The argument allows the receiver to retain erased early inputs,
postselect internally on arbitrary instruments, or correlate all output
systems; none restores an independent missing late reference.

### 2.2. Attainment in the adaptive strategy distance

Fix `r` and use the stated keep/fill receiver. On the two-round product Bell
tester, its normalized Choi operator in flag sector `(A^c,A)` has the form

$$
J_{r,A}=\frac{r_Ac_A}{D_A}\Pi_A+X_A,
\quad X_A\ge0,\quad \Pi_AX_A=0,
\quad\operatorname{Tr}X_A=r_A(1-c_A),
\tag{S7}
$$

where `Pi_A` projects onto the Bell states on the retained early and late
coordinates, is the identity on the erased references, and `D_A` is the
dimension of those erased reference factors. The target block is
`q_A Pi_A/D_A`. Equation (S7) follows by the joint eigenspace decomposition
of each Bell projector and its orthogonal complement: an appended maximally
mixed factor puts precisely `d_i^-2` mass in its Bell component. Correlations
in `p` change the mixture weights, not this common decomposition. Thus

$$
\tfrac12\|J(\mathcal T_q)-J(\mathcal D_r\mathcal S_p)\|_1
=\tfrac12\sum_A\{|q_A-r_Ac_A|+r_A(1-c_A)\}
=1-\sum_A\min\{q_A,r_Ac_A\}.
\tag{S8}
$$

The following explicit simulation is needed: Choi trace distance is not the
strategy distance for general processes. Prepare the full two-turn normalized
Choi state as a program. In round one teleport each first input through its
corresponding reference half by a Weyl Bell measurement, and correct only
those first output systems indicated as retained by the first output flag.
Release the first output immediately. Keep the second program reference and
output systems until round two, when the same procedure is performed on the
second input and the second output flag. Bell outcomes are discarded after
the appropriate local correction.

Conditional on the input-independent classical branch `(A,S)`, this circuit
implements a tensor product of identities, complete replacements, and traces.
The first Weyl correction never acts on a second-round output, and the second
correction requires no first-round input. Product Weyl teleportation is valid
in every integer dimension. Linearity therefore proves that the same
causally ordered circuit realizes both the target program and the keep/fill
program, including on entangled or adaptively chosen second inputs. Classical
correlations between the two output flags are carried by the program state.

Connect any allowed adaptive tester to this fixed circuit. The final tester
state is the output of one and the same CPTP map applied to the program state.
Trace-norm contraction bounds its distinguishing distance by (S8). The product
Bell tester attains (S8), proving equality with the operational strategy
distance and finishing Theorem S1. This is a direct use of established
teleportation-program simulation; no new general strategy norm is asserted.

## 3. Complete finite solution and zero-error classification

The theorem is equivalent to the fractional knapsack

$$
C(p,q)=\max\left\{\sum_Az_A:
0\le z_A\le q_A,\quad\sum_Az_A/c_A\le1\right\}.
\tag{S9}
$$

Indeed a feasible `r,z` in (S3) has `z_A/c_A<=r_A`. Conversely extend
`r_A=z_A/c_A` to a probability law by assigning any unused mass to any mask;
the overlap is at least the chosen `sum z_A`. This proves equality of optima.

Remove target-zero masks and order the others as `A_1,...,A_m` so
`c_1>=...>=c_m`. Let `q_j=q(A_j)`. If `sum_j q_j/c_j<=1`, then `C=1`.
Otherwise choose the first `k` for which `sum_{j<=k}q_j/c_j>=1`. Then

$$
\boxed{C=\sum_{j< k}q_j+
c_k\left(1-\sum_{j< k}q_j/c_j\right).}
\tag{S10}
$$

Ties may be split arbitrarily. For a direct matching dual certificate,

$$
C=\min_{\lambda\ge0}
\left\{\lambda+\sum_Aq_A(1-\lambda/c_A)_+\right\}.
\tag{S11}
$$

For every feasible `z`, its sum is bounded by the expression in braces,
because `sum z/c<=1` and `z<=q`. Taking `lambda=c_k` and the allocation
in (S10) makes the inequality an equality. This supplies finite exact rational
primal/dual certificates whenever the data are rational; it does not require
a general-purpose SDP.

**Corollary S2 (causal zero-error criterion).** Exact causal simulation holds
if and only if `c_A=1` for every target-positive mask `A`. Equivalently,
every such `A` is contained in `S` almost surely under `p`.

**Proof.** Full overlap requires `sum q_A/c_A<=1`; since each `c_A<=1` and
`sum q_A=1`, equality is possible exactly under the stated condition. Since
all dimensions exceed one, the random variable `d_{A\setminus S}^-2` equals
one exactly when `A subset S`. QED.

When `q=p`, an offline receiver that may wait for all outputs achieves zero
ordinary diamond error: set `A=S`, keep the early complement and late `S`.
In contrast, Corollary S2 gives zero causal error for `q=p` if and only if `p`
is a point mass. If two distinct masks have positive probability, one of them
is not contained in the other, contradicting the condition. This comparison
is between an offline channel task and a deadline-constrained strategy task;
it does not claim that the offline operation is a causal implementation.

## 4. Independent Bernoulli masks: exact all-length formula

Suppose every late carrier independently survives with probability `t` in
`(0,1)`, all have common dimension `d>=2`, and `q=p`. Put

$$
s=t+(1-t)d^{-2}\in(t,1),\qquad \ell=-\log s>0.
\tag{S12}
$$

Then `c_A=s^{|A|}` and the total target mass at cardinality `j` is

$$
b_{n,j}=\binom njt^j(1-t)^{n-j}.
$$

Define `B_{n,-1}=0` and `B_{n,k}=sum_{j=0}^k b_{n,j}s^{-j}`. Since
`B_{n,n}=(1-t+t/s)^n>1`, the least `k_n` with `B_{n,k_n}>=1` exists.
The exact causal overlap is

$$
\boxed{C_n=\sum_{j< k_n}b_{n,j}+
s^{k_n}(1-B_{n,k_n-1}),\qquad\delta_n=1-C_n.}
\tag{S13}
$$

The receiver fully allocates every lower-cardinality target mask, partially
allocates masks of size `k_n`, and gives no mass to larger masks. This is an
exact expression at every finite `n`, including threshold equalities.

For one carrier,

$$
\delta_1=t(1-t)(1-d^{-2}).
\tag{S14}
$$

For `t=1/2,d=2`, this is `3/16`; at `n=2`, (S13) gives `C_2=23/32` and
`delta_2=9/32`. An optimizer assigns early-erasure-mask probabilities
`r_empty=1/4`, `r_{1}=r_{2}=3/8`, `r_{1,2}=0`.

## 5. Sharp strong-converse exponent

Write the binary relative entropy in natural logarithms as

$$
D(a\Vert t)=a\log(a/t)+(1-a)\log((1-a)/(1-t)).
$$

**Theorem S3 (offline exact, causal exponentially complete failure).** There
is a unique `alpha` in `(0,t)` satisfying

$$
D(\alpha\Vert t)=\alpha\ell.
\tag{S15}
$$

For the fully general causal receivers and adaptive testers above,

$$
\boxed{\lim_{n\to\infty}-\frac1n\log C_n
=E(t,d)=D(\alpha\Vert t)=\alpha\ell>0.}
\tag{S16}
$$

Offline error is exactly zero for every `n`, whereas the optimal causal error
is `1-exp[-nE(t,d)+o(n)]`. The exponent refers to two turns with `n` parallel
carriers in each turn, with every first output due before any second input.
It is not a claim about an interleaved sequence of separately completed pairs.

**Proof by the exact knapsack.** On `[0,t]`, `D(a||t)` decreases strictly
from `-log(1-t)>0` to zero, while `a ell` increases strictly from zero to
`t ell>0`. This proves existence and uniqueness in (S15).

Let `g(a)=-D(a||t)+a ell`. It is strictly increasing on `[0,t]` and crosses
zero at `alpha`. Elementary binomial type bounds give, uniformly for integer
`j`,

$$
(n+1)^{-1}e^{-nD(j/n\Vert t)}\le b_{n,j}
\le e^{-nD(j/n\Vert t)}.
\tag{S17}
$$

For a fixed `a` in `(0,t)`, the exponent of
`B_{n,floor(na)}` is `g(a)`. To see this without an unproved tail shortcut,
every summand has exponent `g(j/n)`; on the range in question `g` is
increasing, so its last summand supplies the lower bound in (S17), and at
most `n+1` terms supply the upper bound. The harmless floor tends to `a`.
Thus `k_n/n -> alpha`: any fixed `a< alpha` eventually has `B<1`, and any
fixed `a` between `alpha` and `t` eventually has `B>1`.

The exact formula satisfies

$$
b_{n,k_n-1}\le C_n
\le\sum_{j\le k_n}b_{n,j}+s^{k_n}.
\tag{S18}
$$

Eventually `1<=k_n< nt`. In the upper binomial tail bound all `j<=k_n`
have `D(j/n||t)>=D(k_n/n||t)`, so
`sum_{j<=k_n}b_{n,j}<=(n+1)exp[-nD(k_n/n||t)]`.
Applying (S17) to the left side of (S18), and using `k_n/n->alpha`, proves
that the lower and upper exponential rates agree with (S16). QED.

### 5.1. A fixed local receiver attains the exponent

Choose every early-erasure decision independently with probability `alpha`,
the root in (S15), and use keep/fill in round two. This rule is independent of
`n`. Its overlap is

$$
\sum_{a^n}\min\{\mathrm{Bern}(t)^{\otimes n}(a^n),
\mathrm{Bern}(\alpha)^{\otimes n}(a^n)s^{|a^n|}\}.
\tag{S19}
$$

Choose a type `j_n/n->alpha`. Its contribution has exponential rate
`max{D(alpha||t),D(alpha||alpha)+alpha ell}=E`. The elementary type lower
bound contributes only a polynomial prefactor. Thus this receiver attains
rate at most `E`; the unrestricted converse already gives at least `E`.
No coherent processing across carriers is needed to attain the optimal
exponent, even though correlated early decisions can improve finite-length
overlap.

## 6. Arbitrary fixed-block laws: a closed scalar exponent formula

The same argument is not confined to Bernoulli masks. Fix arbitrary `p,q` on
a fixed finite mask alphabet and the costs (S2). Make `m` independent copies
of the entire two-turn source/target block, running all their first rounds
before all their second rounds. Write `Q=supp(q)` and `L_A=-log c_A>=0`.
The exact finite knapsack now has target law `q^{otimes m}` and cost
`prod_j c_{A_j}`.

**Theorem S4 (finite-block repetition exponent).** The optimal causal
overlap satisfies

$$
\lim_{m\to\infty}-m^{-1}\log C_m
=\min_{\nu\in\Delta(Q)}\max\{D(\nu\Vert q),\sum_A\nu_AL_A\}
=\sup_{\beta\ge0}\frac{-\log\sum_Aq_Ac_A^\beta}{1+\beta}.
\tag{S20}
$$

This exponent is zero if and only if `c_A=1` for every target-positive `A`.
One fixed product early-selection law `r=nu_*`, where `nu_*` minimizes the
first expression, attains the exponent.

**Proof of the variational expression.** Average a feasible early-selection
law over permutations of the `m` blocks. The objective is concave in that law,
and the target weights and costs are permutation invariant, so averaging
cannot hurt. For a type `nu`, its target mass lies between
`(m+1)^(-|Q|) exp[-mD(nu||q)]` and `exp[-mD(nu||q)]`. Its cost is exactly
`exp[-m sum nu L]`. Assigning all early-selection mass to one type gives the
lower exponential bound. For any allocation, each type receives mass at most
one, and there are at most `(m+1)^|Q|` types, giving the upper bound with the
same variational minimum over types. Rounding arbitrary probability vectors
to types and continuity of relative entropy on the support of `q` establish
the stated limit.

**Proof of the scalar expression without invoking a minimax theorem.** If
all logarithmic costs `L_A` have the same value `L_0`, both expressions equal `L_0` (possibly zero). In
general set `Z(beta)=sum q_A exp(-beta L_A)` and
`nu_beta(A)=q_A exp(-beta L_A)/Z(beta)`. Let `l(beta)=E_nu_beta L` and
`d(beta)=D(nu_beta||q)=-beta l(beta)-log Z(beta)`. For any `nu` and `beta>=0`,
nonnegativity of `D(nu||nu_beta)` gives

$$
D(\nu\Vert q)+\beta\,\mathbb E_\nu L\ge-\log Z(\beta).
$$

Therefore `max(D,E L)>=-log Z(beta)/(1+beta)`, proving one inequality.
The functions satisfy `l'=-Var_nu_beta(L)` and
`d'=beta Var_nu_beta(L)`, so `l-d` is strictly decreasing unless all costs
are equal. At beta zero it equals `E_q L>=0`. Write `L_min=min L` and
`q_min=sum_{L_A=L_min}q_A`. Its limiting value is
`L_min+log q_min`.

If that limit is negative, the unique finite root of `l=d` gives
`max(d,l)=-log Z/(1+beta)` and attains both expressions. If the limiting
value is nonnegative, take `nu` to be `q` conditioned on the minimum-cost
set. Its relative entropy is `-log q_min<=L_min`, so the primal value is
`L_min`; the scalar expression tends to `L_min` as beta tends to infinity.
The equality case is covered by the same limit. If all costs vanish, the
zero exponent is immediate. These cases prove the second equality.

The first minimum is attained by compactness. It is zero precisely when
its two nonnegative terms vanish, requiring `nu=q` and `E_q L=0`. Finally
take the product early law `nu_*^{otimes m}`. A type tending to `nu_*` has
source-law relative entropy tending to zero; its overlap with the target
has rate at most `max(D(nu_*||q),E_nu_* L)`. The unrestricted converse
gives the matching opposite inequality. QED.

For `q=p`, every nondegenerate mask law thus yields a strict positive
causal repetition exponent, despite admitting exact offline simulation.

## 7. Coordinate foresight as a precisely delimited resource

Return to the independent Bernoulli setting of Section 4. Suppose a fixed
subset `H` of `h` future survival bits is revealed to the receiver before its
first output. No other future bit, late input, or environment system is
available early. Then the exact optimum is

$$
\delta_{n,h}=\delta_{n-h},\qquad C_{n,h}=C_{n-h},\quad C_0=1.
\tag{S21}
$$

For the upper bound, simulate the known coordinates exactly by setting their
target late mask equal to the revealed source bits, and use the optimum
causal receiver on the remaining coordinates. Tensoring a common process
with two alternatives does not enlarge their strategy distance: any tester
on the product may absorb the known common process into its own memory,
and a tester ignoring it gives the converse. For the lower bound, restrict a
tester to the unknown coordinates, feed fixed independent states into the
known coordinates, and discard their outputs. Since the revealed bits are
independent of all unknown source bits, the induced receiver on the unknown
coordinates has only extra independent classical randomness and quantum
ancillas, both already permitted in (S1). It cannot beat `delta_{n-h}`.

Consequently, for fixed `t,d` and fixed `eta<1`, a sequence of such schemes
with `delta_{n,h_n}<=eta` must have `n-h_n` bounded. Otherwise a diverging
subsequence would contradict the strictly positive exponent in (S16).
This conclusion concerns revealed coordinates, not arbitrary compressed
advice of `h` bits; no general advice-rate theorem is claimed.

More quantitatively, if `(n-h_n)/n -> theta` in `[0,1]`, then

$$
\lim_{n\to\infty}-n^{-1}\log C_{n,h_n}=\theta E(t,d).
\tag{S22}
$$

For `theta>0` this follows directly from (S16) and (S21). For `theta=0`,
the feasible choice `r=q` gives `C_m>=s^m`, since every cost is at least
`s^m`; hence `0<=-log C_{n,h_n}/n<=(n-h_n)ell/n->0`.



# Part M. Temporal memory and optimal offline exponents

## M0. Model and inherited input

Fix a nonempty finite physical coordinate set I, with integer dimensions
`d_i >= 2`. A time symbol is a visible survival mask in `Omega = 2^I`.
Let X,Y be fixed nonempty source/target mask alphabets; the full lattice may
always be used. Put

$$
c(x,y)=\prod_{i\in y\setminus x}d_i^{-2},\qquad
\ell(x,y)=-\log c(x,y),\qquad
L=2\sum_{i\in I}\log d_i,\quad c_*=e^{-L}.
\tag{M0}
$$

Thus `c_* <= c(x,y) <= 1`. For words, `c_n(x,y)=prod_t c(x_t,y_t)`
and `ell_n=sum_t ell`. Let `(p_n)` and `(q_n)` be consistent probability
laws on the source and target word alphabets. The quantum channels erase
exactly the indicated factors and reveal the entire mask word; the input
across all n time positions is arbitrary and may be reference-entangled.
The receiver may use an arbitrary joint CPTP postprocessor but no encoder.
Write `delta_n` for the optimal half-diamond error and `A_n=1-delta_n`.

The inherited exact finite theorem, applied to the n-time physical block,
gives

$$
A_n=\max_W\sum_{y\in Y^n}\min\left\{
q_n(y),\ \sum_{x\in X^n}p_n(x)c_n(x,y)W(y\mid x)\right\},
\tag{M1}
$$

where every row of W is a probability vector. A row route is physically
implemented by keeping surviving requested factors, discarding the others,
and replacing missing requested factors by maximally mixed states. For
each such W, its displayed capped-overlap value is exactly one minus its
half-diamond error, by the inherited shared teleportation-covariance proof.
The output flag marginal is free; imposing q as a routing marginal would
change the problem.

The quantity A is the complement of normalized diamond error. It is not a
heralded quantum-transmission probability.

For a fixed block length k define the finite convex-program value

$$
\mathcal E_k=
\min_{R\in\mathcal P(X^k\times Y^k)}
\max\left\{D(R_Y\Vert q_k),\
D(R_X\Vert p_k)+\mathbb E_R\ell_k\right\}.
\tag{M2}
$$

Zero-probability source/target words are removed from the respective
alphabets in this formula. The inherited iid theorem says that the optimum
overlap for m independent copies of these k-block laws has exponent
`mathcal E_k` per k-block, as m tends to infinity. No Markov type argument
is being asserted: the marginal of a joint Markov process need not be
Markov, and conditional Markov type classes cannot simply replace iid
joint types.

## M1. Uniform cut comparison

Assume constants

$$
0< a_P,a_Q\le1\le b_P,b_Q<\infty
$$

such that for every positive n,m and every pair of words,

$$
a_P p_n(x)p_m(z)\le p_{n+m}(xz)\le b_Pp_n(x)p_m(z),
\tag{M3P}
$$

and the analogous inequalities hold for q with constants `a_Q,b_Q`.
Define

$$
\alpha=\min(a_P,a_Q),\quad \beta=\max(b_P,b_Q),\quad
h_-=-\log\alpha,\quad h_+=\log\beta,\quad C=h_-+h_+.
\tag{M4}
$$

This is an assumption on likelihoods across a cut, not merely decay of a
covariance or an informal mixing condition.

### Lemma M1. Bounded-ratio comparison

If `u' >= a u` and `v' >= b v` pointwise, then for any fixed W its capped
overlap at `(u',v')` is at least `min(a,b)` times its value at `(u,v)`.
The same holds for the optimum. The reversed pointwise inequalities give
the upper factor `max(a,b)`.

Proof: use nonnegativity inside each source sum and
`min(a s,b t) >= min(a,b) min(s,t)`; the upper inequality is identical.
Maximizing over the same compact stochastic-matrix set preserves both
bounds. The comparison is valid even for finite measures that do not
normalize to one. In particular no illicit rescaling of a CPTP map is
involved.

### Lemma M2. Product lower bound and marginal upper bound

For two independent pairs of mask laws,

$$
A(p\otimes p',q\otimes q')\ge A(p,q)A(p',q').
\tag{M5}
$$

This is true also for the values of two fixed product routers. Indeed the
ideal sector mass factors, and
`min(ab,cd) >= min(a,c) min(b,d)`; then sum over both target indices.

For arbitrary consistent source and target word laws,

$$
1\ge A_n\ge A_{n+1}\ge c_*^{n+1}>0.
\tag{M6}
$$

For monotonicity, start with any router on n+1 positions. Average its
source-tail argument against the conditional source law and sum its
target-tail argument. This gives a stochastic router on the first n
positions. Its ideal mass in a given target prefix is at least the sum
of the long router's ideal masses over the target tail, since the last
cost factor is at most one. Finally
`min(sum_j q_j,sum_j r_j) >= sum_j min(q_j,r_j)` proves the overlap
inequality. Zero-probability source prefixes can have arbitrary rows.
The lower bound follows by taking the input-independent route `W(y|x)=q_n(y)`:
its ideal mass is at least `q_n(y)c_*^n` at every y.

Combining (M3), Lemma M1 and (M5) gives

$$
A_{n+m}\ge\alpha A_nA_m.
\tag{M7}
$$

## M2. Exact exponent and a computable hierarchy

### Theorem M3. Memory exponent and explicit finite-block enclosure

Under (M3), the limit

$$
E=\lim_{n\to\infty}-{1\over n}\log A_n
\tag{M8}
$$

exists, lies in `[0,L]`, and for every positive integer k,

$$
\boxed{
{\mathcal E_k-h_+\over k}\le E\le
{\mathcal E_k+h_-\over k}.}
\tag{M9}
$$

Consequently

$$
E=\lim_{k\to\infty}{\mathcal E_k\over k}
=\sup_{k\ge1}{\mathcal E_k-h_+\over k}
=\inf_{k\ge1}{\mathcal E_k+h_-\over k}.
\tag{M10}
$$

The bounds may be intersected with `[0,L]`. A finite convex optimization
at any k certifies the true exponent within an interval of width `C/k`,
plus the certified optimization error divided by k. This is an effective
finite-dimensional hierarchy; its dimension is generally exponential in
k and in the physical mask alphabet. It is not a polynomial-time claim.

Proof of existence: put `a_n=-log A_n`. By (M7),
`a_{n+m}+h_- <= (a_n+h_-)+(a_m+h_-)`. Fekete's lemma applied to this
subadditive sequence gives the limit, with the stronger identity

$$
E=\inf_{n\ge1}{-\log A_n+h_-\over n}.
\tag{M11}
$$

The finite bounds in (M6) ensure `0<=E<=L`.

For the quantitative hierarchy, cut a word of length mk into m blocks
of length k. Repeated application of (M3) and Lemma M1 gives

$$
\alpha^{m-1}A_m^{[k]}\le A_{mk}\le
\beta^{m-1}A_m^{[k]},
\tag{M12}
$$

where `A_m^[k]` is the optimal overlap for iid k-block laws `p_k,q_k`.
Take logarithms, divide by mk, and apply the inherited iid exponent
theorem. This yields (M9). Letting k grow gives all equalities in (M10).

An alternative existence argument, independent of Fekete, is available:
(M12) confines the liminf and limsup along multiples of k to an interval
of width C/k. For general n, set `m=floor(n/k)` and use
`A_mk >= A_n >= A_(m+1)k` from (M6). Since the adjacent lengths have ratio
tending to one and the normalized logarithms are bounded, the same
interval confines the global liminf and limsup. Their difference is at
most C/k for every k and therefore zero. This explicitly checks that
passing to multiples has not omitted other block lengths.

### Finite-precision certification, if required

All references in (M2) are finite and positive on their supports. A
rational grid on the joint-probability simplex plus entropy continuity
provides one entirely explicit certification method. If a grid table
approximates a candidate table within total variation `eta<=1/2`, then
each marginal has the same accuracy. Writing `s=|X_k|`, `t=|Y_k|`,
`p_min=min p_k`, and `q_min=min q_k`, a valid common modulus is

$$
\omega_k(\eta)=h_2(\eta)+\eta\max\{
\log s+\log(1/p_{\min})+kL,
\log t+\log(1/q_{\min})\}.
\tag{M13}
$$

Here `h_2` is binary entropy with natural logarithms; using `log s` rather
than `log(s-1)` makes the formula harmless at s=1. Standard entropy
continuity gives the entropy term; the cross-entropy term is bounded by
total variation times the range of `log p_k` or `log q_k`; the nonnegative
cost range is at most kL. Thus if a grid minimum is G and the grid has
covering variation radius eta, then `G-omega_k(eta) <= mathcal E_k <= G`.
Logarithms can be outward-enclosed. This proves computable certification
for rational transition/emission data without assuming an exact real
optimization oracle. More efficient primal/dual convex certificates are
permitted but are not needed for the theorem.

## M3. Positive Markov and hidden-Markov models satisfy the assumption

### Corollary M4. Strictly positive stationary mask Markov chains

Let P,Q be strictly positive row-stochastic transition matrices on X,Y,
with stationary laws pi,rho. Then (M3) holds with

$$
a_P=\min_{i,j}{P_{ij}\over\pi_j},\quad
b_P=\max_{i,j}{P_{ij}\over\pi_j},
\qquad
a_Q=\min_{i,j}{Q_{ij}\over\rho_j},\quad
b_Q=\max_{i,j}{Q_{ij}\over\rho_j}.
\tag{M14}
$$

Proof: the ratio at a single cut is exactly
`P_(last prefix,first suffix)/pi_(first suffix)`, and similarly for Q.
The constants are positive and finite. Their indicated relation to one
follows because the ratio has conditional average one.

### Corollary M5. Hidden finite-state memory

The same conclusion holds for an arbitrary emission channel from a
stationary finite hidden Markov chain whose hidden transition matrix T
is strictly positive. The cut constants can be chosen as
`min T_ij/pi_j` and `max T_ij/pi_j` of that hidden chain, irrespective of
emission zeros. The observed mask process need not have any finite
Markov order.

Proof: use the convention that hidden state H_t emits the mask X_t and
then transitions by T. Conditional on the hidden state at the last
prefix position, the hidden state at the first suffix position has law
`T_(H_n,j)`. Relative to a fresh stationary suffix it is bounded between
`a pi_j` and `b pi_j`. Sum the remainder of the hidden path and emissions,
then average over the posterior hidden state given the prefix. All
weights are nonnegative, so the same two bounds survive. The full
finite-block laws needed by (M2) are obtained by the usual finite forward
sum. These bounds do not hold merely because a hidden chain is finite;
strict positivity (or another proved cut bound) is an explicit condition.

## M4. Near-optimal fixed-size block processors

### Theorem M6. Local blocks approximate the unrestricted exponent

For every fixed k there is a single router W_k on k time positions,
depending on p_k,q_k and the dimensions but not on the number of repeated
groups, such that applying it independently to consecutive k-blocks of
the true memory source has an overlap exponent E^(k) and

$$
E\le E^{(k)}\le {\mathcal E_k+h_-\over k}
\le E+{C\over k}.
\tag{M15}
$$

Proof: choose W_k by the inherited iid-block Theorem P2, so its iid
overlap exponent is mathcal E_k. For this fixed product router the same
pointwise comparisons as (M12) hold. Its ideal sector subprobability
law r_m over m target blocks satisfies
`a_P r_m r_l <= r_(m+l) <= b_P r_m r_l`, by summing (M3P) against the
nonnegative product route and product overlap factors. The target law
has its analogous cut inequalities. Hence its capped overlap obeys
`O_(m+l) >= alpha O_m O_l`; Fekete gives its exponent. Comparison with
the iid router gives the upper bound, and unrestricted optimality gives
the lower bound E. A bounded residual tail does not change the exponent:
use a fixed uniform target-mask route on that tail, whose overlap is
bounded below as in the next theorem; tracing it out bounds the full
overlap from above by the prefix overlap.

This does not assert that k=1 is always optimal or that any fixed k
achieves E exactly. Neither joint coherent quantum operations nor
classical communication between the k-block groups is used by the
selected product processor.

## M5. One universal logarithmic-block processor reaches the optimum

Set `a=|X|`, `b=|Y|`. For a chosen k and n=mk+r, `0<=r< k`, m>=1,
draw a row-stochastic matrix on `X^k x Y^k` with independent uniform
Dirichlet rows, share this one matrix among the m block processors, and
use the inherited keep/discard/replacement map in each block. On the
r tail positions choose a target word uniformly from `Y^r` and perform
the same physical operations. This processor knows the alphabets,
dimensions, n and k, but neither probability law nor transition matrix.
Let its overlap be U_n^(k).

### Theorem M7. Finite-length memory-universal ratio

For every n,k as above,

$$
\boxed{
{\alpha\,(\alpha/\beta)^{m-1}(c_*/b)^r
 \over K_m(a^k,b^k)}\,A_n
\le U_n^{(k)}\le A_n,}
\tag{M16}
$$

where the inherited exact iid Dirichlet overhead obeys

$$
K_m(a^k,b^k)\le(m+1)^{a^k(b^k-1)}.
\tag{M17}
$$

For r=0 the initial alpha in (M16) can be omitted; retaining it gives a
single formula for every remainder.

Proof: on the mk prefix, compare the true laws to m iid k-blocks.
The universal processor has true overlap at least alpha^(m-1) times its
iid overlap. The inherited Dirichlet theorem lower-bounds this iid
overlap by the iid optimum divided by K_m. The true unrestricted prefix
optimum is at most beta^(m-1) times the iid optimum. Hence

`U_mk^(k) >= (alpha/beta)^(m-1) A_mk/K_m`.

For the tail uniform route, every ideal target-word mass is at least
`b^(-r)c_*^r`; for each target probability v<=1,
`min(v,b^(-r)c_*^r) >= b^(-r)c_*^r v`. Summing proves a tail overlap of
at least `(c_*/b)^r`, uniformly over the unknown tail source/target laws.
One further cut comparison and the fixed-router product inequality give
the alpha factor when r>0. Finally `A_mk>=A_n` by Lemma M2. This proves
the lower bound, while the upper bound is unrestricted optimality.

If ab>1, choose for example

$$
k_n=\max\left\{1,
\left\lfloor{\log(n+1)\over2\log(ab)}\right\rfloor\right\}
\tag{M18}
$$

(with k_n capped at n for harmless very small n). Then `k_n -> infinity`,
`k_n=O(log n)`, and `(ab)^k_n=O(sqrt n)`. Equations (M16)-(M17) give

$$
0\le -{\log U_n^{(k_n)}\over n}+{\log A_n\over n}
\le {C(m-1)+h_-+r(L+\log b)
+a^{k_n}(b^{k_n}-1)\log(m+1)\over n}\longrightarrow0.
\tag{M19}
$$

Thus this **same sequence of law-independent processors** has exponent
exactly E for every pair satisfying (M3), in particular for every pair
of the positive Markov or hidden-Markov mask models above. The constants
in the convergence guarantee depend on the laws, but the processor does
not. If ab=1 there is only one word in each alphabet and the deterministic
route is already the sole relevant choice; the conclusion is immediate.

The shared-Dirichlet formulation is an exact CPTP mixture and entails no
communication between the logarithmic-sized groups. The equivalent
Pólya-counter implementation needs shared sequential classical state;
these are distinct implementations of the same averaged route and must
not be conflated. Quantum actions within each chosen route are still
individual keep, discard, or maximally-mixed replacement operations.
No global coherent gate is required. This is an exponent statement,
not vanishing diamond error or a multiplicative approximation of delta.

## M6. Exact simulation or exponential failure for positive stationary memory

The exponent theorem above needs only cut comparisons. The following
zero/positive classification also uses finite-state positive Markov or
hidden-Markov mixing, through an explicit Doeblin concentration proof.

### Lemma M8. A bounded block-observable concentration inequality

Let Z_j be a stationary finite-state Markov chain with transition matrix
K satisfying `K(z,z') >= a nu(z')` for its stationary law nu, where
0< a<=1. For any f taking values in [0,1], with mean mu,

$$
\Pr\!\left\{\sum_{j=1}^mf(Z_j)-m\mu\ge t\right\},\quad
\Pr\!\left\{\sum_{j=1}^mf(Z_j)-m\mu\le-t\right\}
\le \exp[-2a^2t^2/m].
\tag{M20}
$$

Proof: write `K=a 1 nu+(1-a)R`. The span of `K^l f` is at most
`(1-a)^l span(f)`. In the Doob martingale obtained by revealing Z_1,...,
Z_m, the conditional range length of increment i is no larger than the
span of `f+Kf+...+K^(m-i)f`, hence at most 1/a. Apply conditional
Hoeffding to each increment, obtaining the exponential-moment upper
bound `exp(lambda^2 m/(8a^2))`; optimizing lambda proves both tails.
The first increment is covered by the same range argument.

For a stationary positive mask Markov chain, the nonoverlapping word
process `Z_j=X_((j-1)k+1:jk)` is Markov and satisfies this Doeblin bound
with a=a_P from (M14), independent of k. Its transition probability to
word z' divided by p_k(z') equals
`P_(last z,first z')/pi_(first z')`.

For a hidden-Markov observation model use instead the finite block state
`Z_j=(H_(jk), X_((j-1)k+1:jk))`, on its stationary support. It is Markov.
Its conditional transition distribution, relative to its stationary
law, is again bounded below by a_P, by the hidden cut proof in Corollary
M5. Any score of the observed word is a bounded score on this enlarged
state. Thus (M20) holds in that case as well.

### Theorem M9. Complete qualitative dichotomy with an explicit witness bound

For positive stationary finite-state Markov or hidden-Markov mask laws,
exactly one of the following holds:

1. `p_n >=st q_n` in coordinatewise mask inclusion for every n. Then
   `delta_n=0` for every n and E=0.
2. There are k and an upward event `U subseteq Omega^k` such that
   `g=q_k(U)-p_k(U)>0`. Then E>0, so `A_n=exp(-nE+o(n))` and
   `delta_n -> 1` exponentially.

More precisely, let `ell_min=2 min_i log d_i>0`. In the second case

$$
E\ge {1\over k}\min\left\{
{a_Q^2g^2\over2},\ {a_P^2g^2\over8},\
{\ell_{\min}g\over4}\right\}>0.
\tag{M21}
$$

Proof: the first alternative is exactly the inherited finite zero-error
criterion at each n. If it fails, the finite stochastic-order theorem
gives k,U,g as stated. On m nonoverlapping k-blocks put
`S_m=sum_j 1_U(x^(j))`, `mu_P=p_k(U)`, `mu_Q=q_k(U)`,
`t=m(mu_P+mu_Q)/2`, and

`H(x)=min(1,exp(ell_min (S_m(x)-t)))`.

For a block pair, a positive increment of the indicator is one; because
U is upward, this requires at least one requested target subsystem
missing from the source and hence costs at least ell_min. Consequently
`ell_min(S_m(y)-S_m(x)) <= ell_mk(x,y)`. Since log H is the clipped
increasing ell_min-Lipschitz exponential score,
`c_mk(x,y)H(y)<=H(x)`. Insert this admissible profile into the inherited
quantum dual. It gives

$$
A_{mk}\le\mathbb E_q(1-H)+\mathbb E_pH.
\tag{M22}
$$

Under q, the first expectation is at most `Pr_q(S_m< t)`, bounded by
`exp(-a_Q^2 g^2 m/2)` from (M20). Under p, split at
`S_m=m(mu_P+g/4)`. The upper event has probability at most
`exp(-a_P^2g^2m/8)` and on its complement H is at most
`exp(-ell_min gm/4)`. Therefore

$$
A_{mk}\le e^{-a_Q^2g^2m/2}
+e^{-a_P^2g^2m/8}+e^{-\ell_{\min}gm/4}.
\tag{M23}
$$

Take logarithms and the established exponent limit. This proves (M21).
There is no appeal to a fictitious independent-block concentration law.

The first alternative is also equivalent to a coupling of the complete
stationary mask processes with Y_t subseteq X_t at every time. For
completeness, finite ordered couplings extend to full paths using the
true conditional marginal tails; the sets of such full-path couplings
which satisfy inclusion on the first n coordinates are nonempty nested
closed subsets of the compact coupling space. Their intersection gives
a pathwise ordered coupling. If a stationary coupling is desired,
Cesàro averages of its shifts have an invariant limit with the same
marginals and preserve the closed inclusion constraint. Conversely any
such coupling restricts to the finite ordered couplings.

### Corollary M10. Temporal correlations alone cause mutual exponential failure

Suppose the two stationary models have the same single-time mask law
but different finite-dimensional process laws. Then neither process can
dominate the other, and both directed receiver-only errors tend to one
with strictly positive exponents.

Proof: an ordered coupling on any finite interval, if its two one-time
mask marginals agree, has `|X_t|-|Y_t|>=0` with zero expectation for every
t. It follows that X_t=Y_t almost surely at every coordinate, so the
entire coupled word laws agree. Therefore differing finite-dimensional
laws force finite stochastic-order failure in both directions. Apply
Theorem M9 separately.

Example: a single d-dimensional carrier per time, with stationary
survival probability 1/2. Let P have persistence 1/4 and Q persistence
3/4, namely matrices `[[1/4,3/4],[3/4,1/4]]` and
`[[3/4,1/4],[1/4,3/4]]`. The one-time quantum channels are identical.
For P-to-Q the two-time upward event {11} has gap g=1/4; for Q-to-P use
the upward event {01,10,11}, again gap 1/4. Both Doeblin constants are
1/2 and k=2. Hence both exponents are at least 1/1024 for every d>=2.
This constant is merely an explicit uniform witness bound, not an
optimal exponent.

The exact two-time error in either direction is
`(1-d^(-2))/4`. To attain it from P to Q, keep the 11 and 00 source
masses, keep 1/8 of each singleton source mass as that singleton, send
1/8 of each singleton to 00 and 1/8 to 11. Only the latter two branches
fill a missing subsystem. The reverse route keeps the 00 mass needed by
the target, preserves the 11 mass needed by the target, retains each
singleton source mass, routes the excess 11 mass equally to the two
singletons, and routes the excess 00 mass equally to the singletons.
The soft-indicator dual with value 1 on the relevant upward event and
d^(-2) elsewhere proves the matching lower bound in each direction.

## M7. A boundary showing why arbitrary memory is not being claimed

Let the mask word be either all-zero or all-one, selected once for the
entire stationary sequence. Source survival probability is a and target
survival probability b, where 0< a< b<1. The hidden transition is the
identity matrix and is not positive. The inherited one-carrier formula,
applied to the effective carrier of dimension d^n, gives exactly

$$
\delta_n=(b-a)(1-d^{-2n}).
\tag{M24}
$$

Thus the exponent of A_n is zero although every finite-n error is
positive and tends to b-a rather than one. Positive transitions or a
separate hypothesis supporting the relevant results cannot be silently
dropped. The present work proves results for the stated memory classes,
not for all stationary erasure processes, input-dependent losses,
unobserved erasure flags, encoders, or channel coding capacity.

## M8. A complete exact spectral law for a full-retention target

### Theorem M11. Perron formula and a sharp one-parameter memory range

Let the target retain the same fixed mask y_* at every time. Let the
source be a stationary positive finite-state mask Markov chain with
transition P and stationary law pi. Set `D_xx=c(x,y_*)`. Then, for every n,

$$
\boxed{A_n=\pi^\mathsf T D(PD)^{n-1}\mathbf1,\qquad
E=-\log\rho(PD).}
\tag{M25}
$$

Proof: the target support consists of one word, so the finite routing
formula has only one useful target column. Its ideal mass is at most one,
and routing all source mass to it is optimal. Hence
`A_n=E_p prod_t c(X_t,y_*)`. Expanding the Markov path probability gives
the matrix product exactly. The matrix PD is strictly positive, so its
Perron root is simple and has positive left and right eigenvectors.
The positive prefactor against pi^T D and the all-one vector implies
`A_n=K rho(PD)^(n-1)(1+o(1))` for K>0; taking normalized logarithms
proves the exponent. If every source mask already contains y_*, D=I and
E=0. Otherwise a strictly positive P visits a row with a cost below one,
and the substochastic positive matrix has Perron root below one.

For one d-dimensional carrier per time, put `t=d^(-2)` and take

$$
P_a=\begin{pmatrix}a&1-a\\1-a&a\end{pmatrix},\qquad
\pi=(1/2,1/2),\qquad 0< a<1.
$$

The target always retains the carrier, and D=diag(t,1). Therefore

$$
\lambda(a)=
{a(1+t)+\sqrt{a^2(1+t)^2-4t(2a-1)}\over2},
\qquad E(a)=-\log\lambda(a).
\tag{M26}
$$

For every fixed d>=2, E(a) is strictly decreasing and its range is exactly
`(0,log d)` as a varies over `(0,1)`, even though the source one-time
channel has the same erasure probability 1/2 throughout. At a=1/2,
the iid value is `-log((1+t)/2)`. At the endpoints,
`lim_(a downarrow 0) E(a)=log d` and `lim_(a uparrow 1)E(a)=0`.
These are limits of the positive-chain family, not a claim that the
endpoint chains satisfy all the positive-memory hypotheses.

To verify strict monotonicity, the discriminant can be written
`a^2(1-t)^2+4t(1-a)^2>0`. The characteristic polynomial evaluated at
sqrt(t) is `-a sqrt(t)(1-sqrt(t))^2<=0`, so lambda(a)>=sqrt(t).
Implicit differentiation of
`lambda^2-a(1+t)lambda+t(2a-1)=0` gives

$$
\lambda'(a)={(1+t)\lambda(a)-2t\over
2\lambda(a)-a(1+t)}>0,
$$

because the denominator is the positive square root of the discriminant
and the numerator is at least `sqrt(t)(1-sqrt(t))^2>0`.

The mathematical matrix method is the classical finite-state
Feynman--Kac/Perron method, already standard for Markov additive
functionals. The operational statement here follows by identifying its
matrix functional with the exact unrestricted receiver-only quantum
simulation error complement. It is not a new Perron theorem, a new
general large-deviation method, or an encoded quantum-capacity formula.




# New references and access scope

[N1] A. Jenčová, *A General Theory of Comparison of Quantum Channels (and Beyond)*, IEEE Transactions on Information Theory 67(6), 3945–3964 (2021). DOI: [10.1109/TIT.2021.3070120](https://doi.org/10.1109/TIT.2021.3070120). [Primary preprint](https://arxiv.org/pdf/2002.04240), v2, 17 February 2021: introduction, postprocessing comparison and conclusion inspected; publisher metadata checked. No assertion of a full audit of the journal typesetting.

[N2] G. Gutoski, *On a measure of distance for quantum strategies*, Journal of Mathematical Physics 53, 032202 (2012). DOI: [10.1063/1.3693621](https://doi.org/10.1063/1.3693621). [Primary preprint](https://arxiv.org/pdf/1008.4636), v4: strategy-norm definition and discrimination interpretation inspected.

[N3] G. Chiribella, G. M. D'Ariano and P. Perinotti, *Theoretical framework for quantum networks*, Physical Review A 80, 022339 (2009). DOI: [10.1103/PhysRevA.80.022339](https://doi.org/10.1103/PhysRevA.80.022339). [Primary preprint](https://arxiv.org/pdf/0904.4483): memory realization and causality sections inspected.

[N4] J. Backhoff, M. Beiglböck, Y. Lin and A. Zalashko, *Causal Transport in Discrete Time and Applications*, SIAM Journal on Optimization 27(4), 2528–2562 (2017). DOI: [10.1137/16M1080197](https://doi.org/10.1137/16M1080197). [Primary preprint](https://arxiv.org/pdf/1606.04062), v2: causal dynamic programming and counterexample sections inspected.

[N5] M. V. Churilov, *Optimal Temporal Hiding in Correlated Quantum Reference-Frame Processes*, arXiv:2609.18948v1 (2026), [original author PDF served by a public mirror](https://pdfs.assets.alphaxiv.org/2609.18948v1.pdf). The original manuscript was read, especially Sections II–III and Corollary 22. Official arXiv retrieval failed; the mirror's bytes were not compared with a separately obtained official copy. This citation is to the original paper, not to an autogenerated summary. No journal publication is asserted.

[N6] S. Pirandola, R. Laurenza and L. Banchi, *Conditional channel simulation*, Annals of Physics 400, 289–302 (2019). DOI: [10.1016/j.aop.2018.11.014](https://doi.org/10.1016/j.aop.2018.11.014). [Primary preprint](https://arxiv.org/pdf/1807.00784), v2: correlated history programs in Section VI inspected.

[N7] V. Moulos, *Bicausal Optimal Transport for Markov Chains via Dynamic Programming*, ISIT 2021. [Primary preprint](https://arxiv.org/pdf/2010.06831). The one-sided receiver constraint here is not identified with bicausal transport.

[N8] L. Yu, *Asymptotics for Strassen's Optimal Transport Problem*, Annales de l'Institut Henri Poincaré (B), Probabilités et Statistiques 59(4), 1745–1777 (2023). DOI: [10.1214/22-AIHP1258](https://doi.org/10.1214/22-AIHP1258). [Primary preprint](https://arxiv.org/pdf/1912.02051): asymptotic coupling results inspected; no equality of resource models is asserted.

[N9] X. Wang and M. M. Wilde, *Resource theory of asymmetric distinguishability for quantum channels*, Physical Review Research 1, 033169 (2019). DOI: [10.1103/PhysRevResearch.1.033169](https://doi.org/10.1103/PhysRevResearch.1.033169). Primary publisher material inspected for the channel-box, parallel and sequential resource distinction.

# Appendix H. Complete inherited mathematical content

The following is the complete prior manuscript. No prior theorem is counted as a new result of Parts C, S or M, and no historical source-access statement is silently upgraded. This preservation also makes every inherited proof available in the same full manuscript.

# Local order geometry of correlated quantum erasure simulation

Dimension-independent exponent neighborhoods and operational local limits

# Abstract

We study receiver-only simulation of fully flagged subset-erasure channels on the entire unknown physical input, with its reference entanglement retained in the diamond-error criterion. Starting from an exact finite routing program and its fixed-law repetition exponent, we establish an explicit neighborhood in which that exponent is exactly independent of all carrier dimensions at least two. For arbitrary fully supported stochastically ordered baseline mask laws, the locally perturbed quantum simulation problem is governed by a weighted projection onto the active stochastic-order cone. If the resulting effective displacement is sigma, the unrestricted half-diamond error at inverse-square-root block scale tends to twice the standard normal distribution function at sigma/2, minus one. A fixed-direction error bound has order inverse square root of the block count. In the full moderate-deviation regime, the error-complement exponent is sigma squared divided by eight, without an additional logarithmic growth condition. A tensor power of a local discarding operation, allowed to depend on the perturbation, attains these limits; an explicitly feasible quantum dual gives the matching converse. Examples distinguish full monotone scores from single-event witnesses, isolate correlation changes invisible to every one-carrier marginal, and show that newly appearing support points restore linear, dimension-dependent behavior. Classical transport asymptotics, Fisher-cone geometry, Gaussian testing and Berry--Esseen approximation are explicitly treated as prior methods. No claim about encoding capacity, arbitrary memory or global priority is made.

# Reader's map and notation

Parts L, A and G contain the new mathematical continuation. Part L proves a finite sufficient threshold for exact removal of the missing-subsystem cost from the asymptotic exponent. Part A develops the active-order geometry at an arbitrary ordered baseline, including the fixed-pair quadratic expansion. Part G gives the operational Gaussian and moderate-deviation results: it first proves the common-baseline case in full, then extends the same proofs to unequal ordered baselines and establishes a quantitative local rate. Numbered references to sections inside each part are local to that part. Part G retains its development-section labels: Sections 7 and 8 follow Section 4; no mathematical section is omitted from this consolidated text. Part R provides current literature comparisons and limitations. Appendix B preserves the complete mathematical body and references of the preceding manuscript; these inherited results are not counted as new.

For a finite set of physical carriers with dimensions $d_i\ge2$, a mask $x$ records exactly which carriers survive. A fully flagged erasure channel is

$$
\mathcal N_p(\rho)=\bigoplus_x p_x\operatorname{Tr}_{x^c}\rho.
$$

The postprocessor is an arbitrary CPTP map on the received carriers and flags; it cannot encode the original input. We use

$$
\delta(p\to q)=\inf_{\mathcal D\,\mathrm{CPTP}}
\tfrac12\|\mathcal N_q-\mathcal D\circ\mathcal N_p\|_\diamond.
$$

Appendix B proves the exact finite formula, its dual, the zero-error order criterion and the fixed-law exponent. In particular, with
$\ell_{xy}=2\sum_{i\in y\setminus x}\log d_i$, the independent-block repetition exponent is

$$
E_d(p,q)=\lim_{n\to\infty}-\frac1n\log[1-\delta(p^{\otimes n}\to q^{\otimes n})]
=\min_R\max\{D(R_Y\|q),D(R_X\|p)+\langle\ell,R\rangle\}.
$$

The minimization is over probability tables on the displayed source and target supports; their marginals are free. The error complement is not a heralded transmission probability. Fixed-law limits and changing-law limits are proved separately.

The scope of the principal local theorem is precise. Fix strictly positive laws $p_0\succeq q_0$ on the full finite mask lattice, and zero-sum directions $a,b$. Let $C_0$ be the cone defined by those upward-set inequalities that are exactly tight at $(p_0,q_0)$. Define

$$
\sigma=\operatorname{dist}_{q_0}(b-a,C_0),
\qquad \|v\|_{q_0}^2=\sum_xv_x^2/q_{0,x}.
$$

For $p_n=p_0+a/\sqrt n$ and $q_n=q_0+b/\sqrt n$, Part G proves

$$
\delta(p_n^{\otimes n}\to q_n^{\otimes n})
=2\Phi(\sigma/2)-1+O(n^{-1/2})\quad(\sigma>0).
$$

For $p_n=p_0+\varepsilon_na$ and $q_n=q_0+\varepsilon_nb$, where $\varepsilon_n\downarrow0$ and $\sqrt n\varepsilon_n\to\infty$, it proves

$$
-\log[1-\delta(p_n^{\otimes n}\to q_n^{\otimes n})]
\sim n\varepsilon_n^2\sigma^2/8\quad(\sigma>0).
$$

If $\sigma=0$, sufficiently small straight perturbations admit exact simulation at every block count. The common-baseline part additionally allows an arbitrary fixed common mask alphabet, with no new support points introduced. The statements do not concern unflagged or input-dependent erasure laws.

# Part L. Exact low-exponent reduction

## L.1. Definitions and inherited variational input

Let `M=2^I` for a nonempty finite physical coordinate set, with carrier dimensions `d_i>=2`. The source law `p` has **full support on M**. The target law `q` may have zeros. Put `Y=supp(q)` and

$$
\ell_{xy}=2\sum_{i\in y\setminus x}\log d_i,\qquad
\ell_*=2\log d_{\min}>0.
$$

For a probability table `R` on `M x Y`, denote its source and target marginals by `u,v` and its mean cost by `L(R)`. The inherited unrestricted receiver-only diamond-error-complement exponent is

$$
E_d(p,q)=\min_R\max\{D(v\Vert q),D(u\Vert p)+L(R)\}.
\tag{L1}
$$

The minimization is compact and continuous on the displayed supports. No target marginal constraint `v=q` is imposed. All logarithms are natural.

Write `v <=st u` when there is a coupling supported on `y subseteq x`, equivalently `v(U)<=u(U)` for every upward closed subset `U` of `M`. Define the purely classical ordered Chernoff variational quantity

$$
E_{\rm ord}(p,q)=
\min_{v\le_{\rm st}u}\max\{D(v\Vert q),D(u\Vert p)\},
\tag{L2}
$$

where `v` is supported on `Y`, and `u` is a law on `M`. This is finite because `u=v=q` is allowed. By the zero-cost coupling characterization, `E_d<=E_ord`.

## L.2. Exact low-exponent theorem

**Theorem L (finite threshold, including targets with zeros).** Let

$$
m_0=\min_xp_x>0,\quad
\tau=\tanh(\ell_*/2),\quad
E_0=\min\left\{\frac{m_0^2\tau^2}{2},
\frac{\ell_*m_0\tau}{2}\right\}.
\tag{L3}
$$

If `E_d(p,q)<=E_0`, then

$$
\boxed{E_d(p,q)=E_{\rm ord}(p,q).}
\tag{L4}
$$

More precisely, every minimizing table in (L1) has a zero-cost replacement with the same target marginal and no larger variational objective. This is **not** a statement that every minimizing table itself has zero cost, and it is not a statement that finite-block optimal processors need never fill a missing carrier.

**Proof.** Choose a minimizing table `R` with marginals `u,v`; put `E=E_d(p,q)`. Let

$$
B=\{(x,y):y\nsubseteq x\},\qquad m=R(B).
$$

Each bad edge costs at least `ell_*`, so `m<=E/ell_*`. Pinsker gives

$$
\operatorname{TV}(u,p)\le\sqrt{E/2}.
\tag{L5}
$$

For every bad edge `(x,y)`, move its mass `R_xy` to `(y,y)`. This is permitted because every target mask belongs to the source alphabet and `p_y>0`. Call the resulting table `Rhat` and its source marginal `uhat`. Its target marginal is exactly `v`, all its edges have zero cost, and

$$
\operatorname{TV}(\widehat u,u)\le m.
\tag{L6}
$$

For every point `z` on the segment from `u` to `uhat`, each coordinate satisfies

$$
|z_x-p_x|\le\sqrt{E/2}+m\le\sqrt{E/2}+E/\ell_*.
$$

Set

$$
a=\frac{\sqrt{E/2}+E/\ell_*}{m_0}.
$$

Condition (L3) implies `a<=tau<1`, so every segment coordinate is positive and `z_x/p_x` lies in `[1-a,1+a]`. The zero sum of `uhat-u` eliminates the constant term in the KL gradient. For any zero-sum vector `w` and scalar vector `f`,

$$
\left|\sum_xw_xf_x\right|\le
\tfrac12\|w\|_1(\max f-\min f).
$$

Apply this with `w=uhat-u` and `f_x=log(z_x/p_x)` and integrate the KL derivative along the segment:

$$
D(\widehat u\Vert p)-D(u\Vert p)
\le m\log\frac{1+a}{1-a}
\le m\log\frac{1+\tau}{1-\tau}
=m\ell_*\le L(R).
\tag{L7}
$$

Therefore

$$
\max\{D(v\Vert q),D(\widehat u\Vert p)\}
\le\max\{D(v\Vert q),D(u\Vert p)+L(R)\}=E.
$$

Since `Rhat` certifies `v<=st uhat`, (L2) gives `E_ord<=E`. Combined with the reverse inequality already noted, this proves (L4). QED.

### L.2.1. Usable sufficient certificates

The condition in (L3) involves the optimal exponent, but it can be certified by any feasible upper bound. For example:

1. `E_d<=E_ord<=D(q||p)` from the diagonal table `u=v=q`. Thus `D(q||p)<=E0` is an elementary sufficient condition.
2. If an ordered pair `v0<=st u0` is known, then
   $$
   E_d(p,q)\le\max\{D(v_0\Vert q),D(u_0\Vert p)\}.
   $$
   This certifies an entire neighborhood of any full-support ordered base pair `(u0,v0)`.
3. A dimension-uniform certificate is obtained by replacing `ell_*` in (L3) by `log(4)`. If an ordered feasible witness has both divergences below the resulting threshold, then (L4) holds for **every** choice of integer carrier dimensions `d_i>=2` on that fixed mask lattice. The thresholds are sufficient, not claimed sharp.

### L.2.2. Meaning and limitations

The precise new mathematical content relative to the inherited manuscript is an explicit arbitrary-correlated-mask neighborhood where the weighted physical exponent becomes **exactly** the order-constrained classical exponent. The use of an exact-penalty argument and the KL derivative bound is elementary convex analysis and should not be advertised as a new general method. The original scalar manuscript already has a classical/physical two-regime result; (L4) extends that property to the entire correlated mask lattice under a stated support hypothesis.

The full source-support assumption matters. The proof moves bad-edge mass to a diagonal source mask and controls the logarithmic gradient using `p_min`. It does not extend uniformly to support boundaries. The theorem concerns the asymptotic exponent inherited from independent fixed-block repetitions; it does not identify exact finite-n optimal operations or a heralded success probability.


# Part A. Active-order geometry

Let the finite mask alphabet be the full Boolean lattice $\Omega=2^I$, with
$y\preceq x$ meaning $y\subseteq x$. Write $V=\{v:\sum_xv_x=0\}$.
For a strictly positive probability vector $r$, set
$\|v\|_r^2=\sum_xv_x^2/r_x$. Stochastic domination $p\succeq q$
means $p(U)\ge q(U)$ for every upward closed set $U$.

Fix strictly positive $p_0,q_0$ with $p_0\succeq q_0$, and fixed
$a,b\in V$. For sufficiently small positive $\epsilon$, put
$p_\epsilon=p_0+\epsilon a$, $q_\epsilon=q_0+\epsilon b$, and $h=b-a$.
Let $\mathcal U_0$ be the upward closed sets for which
$p_0(U)=q_0(U)$, and define the polyhedral cone

$$
C_0=\{c\in V:c(U)\le0\text{ for every }U\in\mathcal U_0\}.
$$

Let $c_*$ be the unique $q_0$-weighted least-squares projection of
$h$ onto $C_0$, and set

$$
w=h-c_*,\qquad \sigma^2=\sum_xw_x^2/q_{0,x},\qquad f_x=w_x/q_{0,x}.
\tag{A1}
$$

## Lemma A1: the contact witness and an exact local simulator

The function $f$ is increasing on the Boolean lattice. It satisfies

$$
\mathbb E_{p_0}f=\mathbb E_{q_0}f=0,\quad
\operatorname{Var}_{p_0}f=\operatorname{Var}_{q_0}f=\sigma^2,
\quad h\cdot f=\sigma^2,\quad c_*\cdot f=0.
\tag{A2}
$$

For all sufficiently small positive $\epsilon$, the law

$$
q'_\epsilon=q_0+\epsilon(b-w)
\tag{A3}
$$

is strictly positive and $p_\epsilon\succeq q'_\epsilon$. Consequently a
one-block random keep/discard map exactly sends $\mathcal N_{p_\epsilon}$
to $\mathcal N_{q'_\epsilon}$; it fabricates no quantum coordinate.

**Proof.** The projection variational inequality gives
$\langle w,c-c_*\rangle_{q_0}\le0$ for every $c\in C_0$.
Taking $c=0$ and $c=2c_*$ gives $w\cdot c_*/q_0=0$, and hence
$f\cdot c\le0$ for every $c\in C_0$. The polar of this finite
intersection of halfspaces is the cone generated, modulo constants, by
the indicators $1_U$, $U\in\mathcal U_0$. One direct justification
is finite-dimensional separation: if a vector is outside that finitely
generated closed cone, its separating vector lies in every defining
halfspace but has positive pairing with it, contradicting polarity.
Thus $f=k\mathbf1+\sum_U\lambda_U1_U$, $\lambda_U\ge0$, so $f$
is increasing and has equal $p_0$- and $q_0$-means. Its $q_0$-mean
is $\sum_xw_x=0$. Since stochastic domination admits a coupling
$(X,Y)$ with $Y\subseteq X$, the nonnegative variable
$f(X)-f(Y)$ has mean zero. It therefore vanishes almost surely.
The two baseline score laws are identical, giving the variance identity.
The remaining pairings follow from $h=w+c_*$.

For every active upward set,
$q'_\epsilon(U)-p_\epsilon(U)=\epsilon c_*(U)\le0$.
Every inactive set has a fixed strictly negative baseline difference.
There are finitely many such sets, so all their inequalities persist for
sufficiently small positive $\epsilon$. Positivity also persists by
full support. The finite stochastic-order coupling theorem supplies a
coupling with target contained in source; its conditional probabilities
implement the stated thinning channel. This uses the inherited zero-error
order theorem, not a new transport existence result. QED.

## Lemma A2: a dual description and the binary-witness limitation

Let $\mathcal F_0$ consist of all increasing real functions $g$ with
$\mathbb E_{p_0}g=\mathbb E_{q_0}g$. Then

$$
\sigma=\sup_{\substack{g\in\mathcal F_0\\\operatorname{Var}_{q_0}g>0}}
\frac{(h\cdot g)_+}{\sqrt{\operatorname{Var}_{q_0}g}},
\tag{A4}
$$

with value zero if there is no nonconstant feasible function. The same
quantity is obtained with $p_0$ in the variance. Equivalently,

$$
\frac{\sigma^2}{8}=
\min_{\substack{\alpha,\beta\in V\\h+\beta-\alpha\in C_0}}
\frac12\max\{\|\alpha\|_{p_0}^2,\|\beta\|_{q_0}^2\}.
\tag{A5}
$$

**Proof.** Every increasing $g$ has a finite layer decomposition into a
constant plus positive multiples of indicators of its strict superlevel
sets. Each is upward closed. Equal baseline means force every positive
layer to have zero stochastic-order slack. Thus $\mathcal F_0$, modulo
constants, is exactly the ordinary polar cone of $C_0$. For such a
$g$, $c_*\cdot g\le0$, and Cauchy--Schwarz gives
$h\cdot g\le w\cdot g\le\sigma\sqrt{\operatorname{Var}_{q_0}g}$.
When $\sigma>0$, $g=f$ attains equality by (A2). Every contact
function has identical baseline laws by the monotone coupling argument,
so its two variances are equal.

For completeness the two-ball formula (A5) can be checked without an
optimizer guess. The smallest $t\ge0$ for which
$h\in C_0+t(B_{p_0}+B_{q_0})$, where $B_r$ is the $\|\cdot\|_r$
unit ball in $V$, is the square root of twice its right-hand side.
The sum of a closed polyhedral cone and a compact set is closed. By
separation, membership is equivalent to
$h\cdot g\le t(\sqrt{\operatorname{Var}_{p_0}g}+ \sqrt{\operatorname{Var}_{q_0}g})$ for all polar $g$; functions
outside the polar have infinite cone support and impose no constraint.
The minimal $t$ is $\sigma/2$ by (A4) and the variance equality.
QED.

The supremum in (A4) must range over all monotone contact scores, not
just one upward-set indicator. Layer decomposition alone cannot move a
variance normalization through the layers. A concrete rational strict
example is supplied separately.

## Theorem A3: exact quadratic onset of the fixed-pair repetition exponent

With the exact exponent $E(p,q)$ of the inherited manuscript,

$$
E(p_\epsilon,q_\epsilon)=\epsilon^2\sigma^2/8+o(\epsilon^2).
\tag{A6}
$$

Moreover, for a straight perturbation of this fully supported ordered
baseline there are only two possibilities: if $\sigma=0$, then
$p_\epsilon\succeq q_\epsilon$ for every sufficiently small positive
$\epsilon$, and the exponent and all repeated errors are exactly
zero; if $\sigma>0$, the onset in (A6) is strictly quadratic.
This is not a claim about curved perturbations or support-boundary laws.

**Proof.** The inherited exponent is
$\min_R\max\{D(R_Y\|q_\epsilon),D(R_X\|p_\epsilon)+L(R)\}$.
An arbitrary baseline monotone coupling supplies a candidate with
$L=0$ and both marginal divergences $O(\epsilon^2)$, so its optimum
is $O(\epsilon^2)$. Pinsker then makes both optimized marginal
deviations from $p_\epsilon,q_\epsilon$ of order $\epsilon$.
Write them as $\epsilon\alpha_\epsilon,\epsilon\beta_\epsilon$,
with bounded zero-sum vectors. Since every nonmonotone edge has a fixed
strictly positive cost, its total mass is $O(\epsilon^2)$. For any
active upward set, its target-minus-source marginal mass is at most
that bad-edge mass. Dividing by $\epsilon$ and taking a convergent
subsequence proves $h+\beta-\alpha\in C_0$. Uniform quadratic Taylor
expansion of relative entropy about positive references and dropping
the nonnegative cost proves the lower limit is at least (A5).

Conversely take any feasible $\alpha,\beta$ in (A5). The two laws
$p_0+\epsilon(a+\alpha)$, $q_0+\epsilon(b+\beta)$ are positive
and stochastically ordered for all sufficiently small $\epsilon$, by
the same finite active/inactive argument as Lemma A1. A zero-cost
coupling and the quadratic entropy expansion prove the matching upper
limit; compactness of the two-ball problem ensures an optimizer, but
an approximating sequence would also suffice. Formula (A5) gives (A6).
Finally $\sigma=0$ is equivalent to $h\in C_0$, which gives exact
order along the original straight path by that same finite argument.
QED.


# Part G. Operational local limits

## 1. Fixed finite mask model and the order cone

Let $I$ be a fixed finite set of physical coordinates, of dimensions $d_i\ge2$. Let $\mathcal M\subseteq2^I$ be a fixed nonempty finite alphabet of masks. All distributions below are supported on $\mathcal M$; the baseline distribution $p$ satisfies $p_x>0$ for every $x\in\mathcal M$. This allows arbitrary correlations within the physical block and does not require $\mathcal M$ to be all masks or to be closed under taking subsets. Directions do not introduce new support points.

For masks $x,y$, put

$$
c_{xy}=d_{y\setminus x}^{-2},\qquad
\ell_{xy}=-\log c_{xy}=2\sum_{i\in y\setminus x}\log d_i.
$$

Thus $\ell_{xy}=0$ if and only if $y\subseteq x$. The physical postprocessor acts on the entire unknown quantum input including reference entanglement, exactly as in the inherited model. Blocks are independent repetitions, although processing across the repetitions is unrestricted.

Write

$$
V=\left\{v\in\mathbb R^{\mathcal M}:\sum_xv_x=0\right\},\quad
\|v\|_p^2=\sum_x\frac{v_x^2}{p_x},\quad
K=\operatorname{cone}\{e_y-e_x:x,y\in\mathcal M,\ y\subsetneq x\}.
\tag{G1}
$$

The cone $K$ is a closed finitely generated cone in $V$. Its directions are downward probability transfers that can be implemented by discarding surviving quantum subsystems.

Fix $a,b\in V$, let $h=b-a$, and let $c_*$ be the unique $\|\cdot\|_p$-metric projection of $h$ onto $K$. Define

$$
r=h-c_*,\qquad \sigma=\|r\|_p,\qquad f_x=\frac{r_x}{p_x}.
\tag{G2}
$$

Every distribution used below is positive for sufficiently small positive $\varepsilon$, because $p$ is strictly positive and the alphabet and directions are fixed.

### Lemma G1: projection and monotone score identities

The score $f$ satisfies

$$
\sum_xp_xf_x=0,\qquad
\operatorname{Var}_p(f)=\sigma^2,\qquad
f_y\le f_x\quad(y\subseteq x),\qquad
c_*\cdot f=0,\qquad h\cdot f=\sigma^2.
\tag{G3}
$$

**Proof.** Projection onto the closed convex cone gives
$\sum_xr_x(k_x-c_{*,x})/p_x\le0$ for all $k\in K$. Substituting $k=0$ and $k=2c_*$ gives $c_*\cdot f=0$, and then $k\cdot f\le0$ for all $k\in K$. Substituting a cone generator gives $f_y-f_x\le0$ whenever $y\subsetneq x$. Since $r\in V$, the $p$-mean of $f$ is zero. Its variance is $\sum_xp_x(r_x/p_x)^2=\sigma^2$, and $h\cdot f=(c_*+r)\cdot f=\sigma^2$. QED.

### Lemma G2: exact local thinning

For every fixed $c\in K$ and $a\in V$, there exists $\varepsilon_0>0$ such that for $0<\varepsilon<\varepsilon_0$ an actual one-block receiver postprocessor maps the erasure channel with law $p+\varepsilon a$ exactly to the erasure channel with law $p+\varepsilon(a+c)$. It uses only flag-dependent random discarding of subsystems. Its tensor power performs the corresponding exact map on every number of repetitions.

**Proof.** Choose a finite conic representation
$c=\sum_{y\subsetneq x}\lambda_{xy}(e_y-e_x)$, with $\lambda_{xy}\ge0$. Put $u_x=\sum_{y\subsetneq x}\lambda_{xy}$. For small positive $\varepsilon$, each source mass $p_x+\varepsilon a_x$ is positive and is at least $\varepsilon u_x$. Route mass $\varepsilon\lambda_{xy}$ from source flag $x$ to $y$, and keep the remaining source mass on its original flag. Divide these masses by the source flag probability to obtain a stochastic router. Every routed target is a subset of its source, so partial trace implements each branch exactly. The output flag law is $p+\varepsilon(a+c)$. Taking a tensor power proves the repeated statement. QED.

This is a local construction for small perturbations, not an assertion that any finite displacement in the cone is realizable from any starting distribution without nonnegativity restrictions.

### Lemma G3: monotone-score dual witnesses

Suppose $f$ is any fixed real score on $\mathcal M$, nondecreasing under inclusion. There exists a fixed $\beta>0$ such that for every repetition count $n$ and every real threshold $t$,

$$
H_{n,t}(x^n)=\min\left\{1,\exp\left[\beta\left(\sum_{j=1}^nf_{x_j}-t\right)\right]\right\}
\tag{G4}
$$

is a feasible exact quantum deficiency dual profile. Consequently, for any two laws $u,v$ on $\mathcal M$,

$$
\delta(u^{\otimes n}\to v^{\otimes n})
\ge \mathbb E_{v^{\otimes n}}H_{n,t}
-\mathbb E_{u^{\otimes n}}H_{n,t}.
\tag{G5}
$$

**Proof.** If there are positive score differences, choose

$$
0<\beta\le
\min_{x,y:f_y>f_x}\frac{\ell_{xy}}{f_y-f_x}.
\tag{G6}
$$

All denominators in this finite minimum are positive. All numerators are also positive: $\ell_{xy}=0$ would imply $y\subseteq x$ and hence $f_y\le f_x$. Thus a positive choice exists. If there are no positive differences, choose any $\beta>0$.

For every pair of sequences, summing the coordinate inequalities gives
$\beta(\sum_jf_{y_j}-\sum_jf_{x_j})\le\sum_j\ell_{x_jy_j}$. If the score difference is nonpositive, $\log H(y^n)-\log H(x^n)\le0$; otherwise the same difference is at most $\beta$ times the score difference, because $z\mapsto\min(0,\beta(z-t))$ is nondecreasing and $\beta$-Lipschitz. Hence

$$
\Bigl(\prod_j c_{x_jy_j}\Bigr)H(y^n)\le H(x^n).
$$

Equality holds when $y^n=x^n$. Therefore the max-transform appearing in the inherited exact dual sends $H$ to itself. Substitution in that dual gives (G5). Zero target masks outside $\mathcal M^n$ may be deleted exactly as in the inherited finite optimization; no constraint on those unused targets is required. QED.

The strict physical condition $d_i\ge2$ is used here. If a nonempty missing subsystem were dimension one, the zero-cost relation would be larger and $K$ would need to be changed accordingly.

## 2. Exact local central-limit theorem

### Theorem G4: correlated-mask Gaussian tangent law

Let

$$
p_n=p+\frac a{\sqrt n},\qquad q_n=p+\frac b{\sqrt n},
\qquad
\Delta_n=\delta(p_n^{\otimes n}\to q_n^{\otimes n}).
$$

For all sufficiently large $n$ these are probability distributions. With $K,\sigma$ as in (G1)–(G2),

$$
\boxed{\lim_{n\to\infty}\Delta_n
=2\Phi\!\left(\frac{\sigma}{2}\right)-1.}
\tag{G7}
$$

The right side depends on the order relation and the baseline mask law, but not on the numerical carrier dimensions as long as all $d_i\ge2$. It concerns the full quantum receiver-only diamond deficiency, not a classical replacement of that task.

#### Proof: exact case $\sigma=0$

Then $h\in K$. By Lemma G2 with $c=h$, the one-block law $p_n$ can be thinned exactly into $q_n$ for every sufficiently large $n$. Thus $\Delta_n=0$ eventually, proving (G7).

#### Proof: upper bound when $\sigma>0$

Use Lemma G2 to map $p_n$ exactly to

$$
v_n=p+\frac{a+c_*}{\sqrt n}.
$$

For any two flagged erasure laws $u,v$ on the same masks, the half-diamond distance of their channels is exactly $\operatorname{TV}(u,v)$. Indeed, each flag sector contains the same conditional partial-trace channel multiplied by its law coefficient; for every input-reference density matrix its trace-norm difference is $\sum_x|u_x-v_x|$, since the normalized conditional output in each sector has trace one. The upper bound for arbitrary inputs is the same by the triangle inequality, and a density matrix achieves it. This applies on the entire repeated block as well. Therefore

$$
\Delta_n\le\operatorname{TV}(v_n^{\otimes n},q_n^{\otimes n}).
\tag{G8}
$$

We give the finite-alphabet local TV calculation explicitly. For fixed $\alpha,\gamma\in V$, put $u_n=p+\alpha/\sqrt n$, $v_n=p+\gamma/\sqrt n$, $g_x=(\gamma_x-\alpha_x)/p_x$, and $s^2=\sum_xp_xg_x^2>0$. Uniform Taylor expansion on the finite alphabet gives, for one observation,

$$
\log(v_n(x)/u_n(x))=n^{-1/2}g_x
-\frac{\gamma_x^2-\alpha_x^2}{2n p_x^2}+O(n^{-3/2}).
$$

Under $u_n$, its mean is $-s^2/(2n)+O(n^{-3/2})$, and its variance is $s^2/n+O(n^{-3/2})$. Under $v_n$, the mean is $+s^2/(2n)+O(n^{-3/2})$ with the same variance asymptotic. The triangular-array central limit theorem applies because the individual centered summands are uniformly $O(n^{-1/2})$. Hence the sum log likelihood converges to $N(-s^2/2,s^2)$ under $u_n^{\otimes n}$ and to $N(s^2/2,s^2)$ under $v_n^{\otimes n}$. The likelihood-ratio event that this sum is nonnegative achieves total variation. Its two limiting probabilities differ by $2\Phi(s/2)-1$, since a normal law has no atom at zero.

Apply this calculation with $\alpha=a+c_*$, $\gamma=b$, so $s=\sigma$. Equation (G8) gives the desired limsup.

#### Proof: lower bound when $\sigma>0$

Use $f$ from (G2), a corresponding fixed $\beta$ from Lemma G3, and threshold

$$
t_n=\sqrt n\left(a\cdot f+\frac{\sigma^2}{2}\right).
\tag{G9}
$$

Under $p_n^{\otimes n}$, the normalized score sum $n^{-1/2}\sum_jf_{X_j}$ converges to $N(a\cdot f,\sigma^2)$. Under $q_n^{\otimes n}$ it converges to $N(b\cdot f,\sigma^2)$. This is again the bounded triangular-array CLT; (G3) gives the mean and variance. Since $(b-a)\cdot f=\sigma^2$, the threshold is the midpoint of these two means.

The soft profile in (G4) has the same limiting expectation as the indicator that this normalized score exceeds the midpoint. To justify this without interchange of a varying discontinuous function and weak convergence, for any $\eta>0$ use

$$
\Pr(S_n\ge t_n)\le\mathbb E H_{n,t_n}
\le\Pr(S_n\ge t_n-\eta\sqrt n)+e^{-\beta\eta\sqrt n},
$$

where $S_n=\sum_jf_{X_j}$. Take limits and then $\eta\downarrow0$, using continuity of the limiting normal laws. Thus (G5) tends from below to

$$
\Phi(\sigma/2)-[1-\Phi(\sigma/2)]
=2\Phi(\sigma/2)-1.
$$

This matches the upper bound and proves (G7). QED.

### Corollary G5: dual statistical form

Let $\mathcal F$ be all real scores on $\mathcal M$ nondecreasing under inclusion. Then

$$
\sigma=\sup_{f\in\mathcal F:\ \operatorname{Var}_p(f)>0}
\frac{(h\cdot f)_+}{\sqrt{\operatorname{Var}_p(f)}},
\tag{G10}
$$

where the supremum is zero if there is no admissible score or if all numerators are nonpositive. When $\sigma>0$, the score in (G2) attains this supremum.

**Proof.** Add a constant to any score to center its $p$-mean; neither numerator nor variance changes because $h\in V$. Since $c_*\cdot f\le0$, Cauchy–Schwarz gives $h\cdot f\le r\cdot f\le\|r\|_p\sqrt{\operatorname{Var}_p(f)}$. The score (G2) has numerator $\sigma^2$ and standard deviation $\sigma$, proving equality. If $\sigma=0$, $h\in K$, and every monotone score has nonpositive numerator. QED.

This is a finite weighted isotonic projection problem. An additive score over individual physical carriers need not be sufficient: the optimizer may be a genuinely joint mask statistic.

## 3. Exact moderate-deviation law without a logarithmic restriction

### Theorem G6: moderate quantum deficiency exponent

Let $\varepsilon_n>0$, $\varepsilon_n\to0$, and $\sqrt n\varepsilon_n\to\infty$. Put

$$
p_n=p+\varepsilon_na,\qquad q_n=p+\varepsilon_nb,
\qquad A_n=1-\delta(p_n^{\otimes n}\to q_n^{\otimes n}).
$$

Then

$$
\boxed{\lim_{n\to\infty}-\frac{\log A_n}{n\varepsilon_n^2}
=\frac{\sigma^2}{8}.}
\tag{G11}
$$

There is no additional assumption such as $n\varepsilon_n^2\gg\log n$. The fixed-law type prefactors from the previous manuscript are not used to establish this limit. If $\sigma=0$, exact thinning gives $A_n=1$ eventually, so (G11) remains valid.

#### Lower bound on $A_n$: a local processor attains the rate

By Lemma G2, map $p_n$ exactly to $v_n=p+\varepsilon_n(a+c_*)$. Then

$$
A_n\ge1-\operatorname{TV}(v_n^{\otimes n},q_n^{\otimes n})
=\sum_{x^n}\min\{v_n^{\otimes n}(x^n),q_n^{\otimes n}(x^n)\}.
\tag{G12}
$$

For general finite-alphabet vectors $u_\varepsilon=p+\varepsilon\alpha$, $v_\varepsilon=p+\varepsilon\gamma$, define

$$
s^2=\sum_x\frac{(\gamma_x-\alpha_x)^2}{p_x},\quad
Z_\varepsilon=\sum_x\sqrt{u_\varepsilon(x)v_\varepsilon(x)},\quad
m_\varepsilon(x)=\frac{\sqrt{u_\varepsilon(x)v_\varepsilon(x)}}{Z_\varepsilon}.
$$

Uniform Taylor expansion gives

$$
Z_\varepsilon=1-\frac{\varepsilon^2s^2}{8}+O(\varepsilon^3).
\tag{G13}
$$

With $L_n=\sum_j\log[v_\varepsilon(X_j)/u_\varepsilon(X_j)]$ under $m_\varepsilon^{\otimes n}$, the exact overlap identity is

$$
O_n=Z_\varepsilon^n\,\mathbb E_{m_\varepsilon^{\otimes n}}
e^{-|L_n|/2}.
\tag{G14}
$$

The first two Taylor terms cancel in the mean log ratio under the Hellinger tilt: its one-coordinate mean is $O(\varepsilon^3)$, while its variance is $O(\varepsilon^2)$. Indeed,
$m_\varepsilon=p+\varepsilon(\alpha+\gamma)/2+O(\varepsilon^2)$, and multiplying the expansion of $\log(v_\varepsilon/u_\varepsilon)$ shows that the coefficient of $\varepsilon$ is zero by normalization and the coefficient of $\varepsilon^2$ equals
$\sum_x(\alpha_x+\gamma_x)(\gamma_x-\alpha_x)/(2p_x)-\sum_x(\gamma_x^2-\alpha_x^2)/(2p_x)=0$.

Therefore $L_n/(n\varepsilon_n^2)\to0$ in probability: its mean is $O(\varepsilon_n)$ and its variance is $O(1/(n\varepsilon_n^2))$. For every fixed $\eta>0$,

$$
Z_{\varepsilon_n}^n\ge O_n\ge
Z_{\varepsilon_n}^n e^{-\eta n\varepsilon_n^2/2}
\Pr(|L_n|\le\eta n\varepsilon_n^2).
$$

The last probability tends to one. Divide logarithms by $n\varepsilon_n^2$, use (G13), and then let $\eta\downarrow0$. This proves

$$
-\frac{\log O_n}{n\varepsilon_n^2}\longrightarrow\frac{s^2}{8}.
\tag{G15}
$$

Apply it in (G12) with $\alpha=a+c_*$, $\gamma=b$, so $s=\sigma$. This proves $\limsup -\log A_n/(n\varepsilon_n^2)\le\sigma^2/8$.

#### Upper bound on $A_n$: unrestricted quantum converse

Suppose $\sigma>0$. Use the fixed score $f$ from (G2), fixed $\beta>0$ from (G6), and threshold

$$
t_n=n\varepsilon_n\left(a\cdot f+\frac{\sigma^2}{2}\right).
$$

Let $S_n=\sum_jf_{X_j}$ and take $w_n=n\varepsilon_n^{3/2}$. From the exact dual (G5),

$$
\begin{aligned}
A_n
&\le\mathbb E_{p_n^{\otimes n}}H_{n,t_n}
+\mathbb E_{q_n^{\otimes n}}(1-H_{n,t_n})\\
&\le\Pr_{p_n^{\otimes n}}(S_n\ge t_n-w_n)
+\Pr_{q_n^{\otimes n}}(S_n< t_n)
+e^{-\beta w_n}.
\end{aligned}
\tag{G16}
$$

The means of one score under $p_n,q_n$ are exactly $\varepsilon_na\cdot f$ and $\varepsilon_nb\cdot f$, respectively. Their variances are $\sigma^2+O(\varepsilon_n)$. Since the score is bounded on a fixed alphabet, its centered logarithmic moment-generating function, uniformly for either law, is

$$
\log\mathbb E e^{\theta(f-\mathbb E f)}
=\frac{\theta^2}{2}[\sigma^2+O(\varepsilon_n)]+O(|\theta|^3).
\tag{G17}
$$

For the first probability in (G16), exponential Markov with $\theta=\varepsilon_n/2$ yields the exponent

$$
-\frac{\varepsilon_n}{2}
n\varepsilon_n\left(\frac{\sigma^2}{2}-\sqrt{\varepsilon_n}\right)
+\frac n2\frac{\varepsilon_n^2}{4}[\sigma^2+O(\varepsilon_n)]
+O(n\varepsilon_n^3)
=-\frac{n\varepsilon_n^2\sigma^2}{8}
+o(n\varepsilon_n^2).
$$

For the second, the deviation below its own mean is exactly $n\varepsilon_n\sigma^2/2$; use $\theta=-\varepsilon_n/2$ in (G17) to obtain the same exponent bound. The third term is superexponentially small on this scale because
$\beta w_n/(n\varepsilon_n^2)=\beta/\sqrt{\varepsilon_n}\to\infty$.

Since $n\varepsilon_n^2\to\infty$, the constant factor from summing three terms disappears after logarithmic normalization. Thus (G16) gives $\liminf -\log A_n/(n\varepsilon_n^2)\ge\sigma^2/8$. Combined with (G12)–(G15), this proves (G11). QED.

The processor attaining this moderate exponent is a tensor power of a one-block thinning map depending on $n$ through $\varepsilon_n$. It is not asserted to be one fixed router for the entire changing sequence. Unrestricted joint quantum processing cannot improve the leading moderate-deviation constant.

## 4. An explicit correlation-only example

Take two physical carriers, any dimensions at least two, and order the masks as
$\varnothing,\{1\},\{2\},\{1,2\}$. Let

$$
p=(1/4,1/4,1/4,1/4),\qquad
a=0,\qquad b=\kappa(1,-1,-1,1),\qquad \kappa>0.
\tag{G18}
$$

Both one-carrier survival marginals of $q_\varepsilon=p+\varepsilon b$ equal $1/2$, exactly for every admissible $\varepsilon$. Every one-carrier marginal channel is therefore identical to its source counterpart. Only the within-block correlation changes.

The cone projection and residual are

$$
c_*=\left(\frac{4\kappa}{3},-\frac{2\kappa}{3},-\frac{2\kappa}{3},0\right)
=\frac{2\kappa}{3}(e_\varnothing-e_{\{1\}})
+\frac{2\kappa}{3}(e_\varnothing-e_{\{2\}}),
$$

$$
r=\left(-\frac\kappa3,-\frac\kappa3,-\frac\kappa3,\kappa\right),\qquad
f=\left(-\frac{4\kappa}3,-\frac{4\kappa}3,-\frac{4\kappa}3,4\kappa\right),
\qquad \sigma^2=\frac{16\kappa^2}{3}.
\tag{G19}
$$

To certify that this is the projection, verify $c_*\in K$, that $f=r/p$ is nondecreasing under inclusion, and that $c_*\cdot f=0$. These are precisely the cone projection normal conditions used in Lemma G1, so they are sufficient as well as necessary.

The local limit is therefore

$$
\lim_{n\to\infty}\delta(p^{\otimes n}\to(p+b/\sqrt n)^{\otimes n})
=2\Phi\left(\frac{2\kappa}{\sqrt3}\right)-1.
\tag{G20}
$$

For moderate perturbations the exponent constant is $2\kappa^2/3$. The optimal first-order witness is the indicator of the full mask, after affine centering and scaling, rather than a sum of one-carrier marginal statistics. The full unconstrained classical Fisher norm of $b$ is $4\kappa$, whereas the order-constrained effective norm is $4\kappa/\sqrt3$: allowed receiver thinning removes part of the classical distinguishability direction.

This example shows a nonzero repeated quantum simulation obstruction invisible to all single-carrier marginal channels. It does not assert a communication capacity advantage or an entanglement advantage of collective processing.


## 7. Extension to arbitrary ordered full-support baselines

Part A, Lemma A1, gives the following contact geometry; we now apply it to the operational limits. Work on the fixed full mask alphabet, or on a fixed finite relative inclusion poset with the same stochastic-order coupling property. Fix strictly positive $p_0\succeq q_0$ and directions $a,b\in V$. Let $\mathcal U_0$ be the upward sets with $p_0(U)=q_0(U)$, and put

$$
C_0=\{c\in V:c(U)\le0\text{ for every }U\in\mathcal U_0\},
\quad h=b-a,\quad
c_* = \operatorname{proj}^{q_0}_{C_0}h,\quad
w=h-c_*,\quad f=w/q_0,\quad \sigma^2=\|w\|_{q_0}^2.
\tag{G21}
$$

The needed conclusions of that lemma are:

1. $f$ is inclusion-isotone and its pushforward laws under $p_0$ and $q_0$ coincide exactly; in particular both means are zero and both variances are $\sigma^2$.
2. $h\cdot f=\sigma^2$, $c_*\cdot f=0$.
3. For all sufficiently small positive $\varepsilon$, the law $q'_\varepsilon=q_0+\varepsilon(b-w)$ is positive and $p_\varepsilon=p_0+\varepsilon a\succeq q'_\varepsilon$, so an exact one-block thinning channel exists.

**Recall of the key geometric point.** The normal cone calculation gives $f=k\mathbf1+\sum_{U\in\mathcal U_0}\lambda_U1_U$ with all $\lambda_U\ge0$. Thus the score is increasing and has equal baseline means. The score's $q_0$-mean is $\sum_xw_x=0$, and equal means under a monotone coupling force pointwise equality of the coupled scores, proving equality of the entire score laws. For the local thinning statement, the difference on an active upward set is exactly $\varepsilon c_*(U)\le0$, while each inactive set has a fixed negative slack and there are finitely many sets. Full support ensures positivity persists. This resolves the possible concern that a mere abstract tangent vector might fail to be locally implementable by a physical zero-cost router.

### Theorem G7: operational Gaussian law at every ordered interior pair

For $p_n=p_0+a/\sqrt n$ and $q_n=q_0+b/\sqrt n$,

$$
\delta(p_n^{\otimes n}\to q_n^{\otimes n})
\longrightarrow 2\Phi(\sigma/2)-1.
\tag{G22}
$$

For every positive $\varepsilon_n\to0$ with $\sqrt n\varepsilon_n\to\infty$,

$$
-\frac{1}{n\varepsilon_n^2}
\log\bigl[1-\delta((p_0+\varepsilon_na)^{\otimes n}
\to(q_0+\varepsilon_nb)^{\otimes n})\bigr]
\longrightarrow\frac{\sigma^2}{8}.
\tag{G23}
$$

If $\sigma=0$, the simulation is exactly achievable for all sufficiently small positive perturbations and all numbers of repetitions.

**Proof.** For the upper error bound in (G22) and the lower error-complement bound in (G23), use the exact thinning channel from conclusion 3 and compare $(q'_\varepsilon)^{\otimes n}$ to $q_\varepsilon^{\otimes n}$. These two laws have the same base $q_0$ and difference $\varepsilon w$, so the local TV and Hellinger-tilt arguments in Sections 2–3 apply with exactly the variance $\|w\|_{q_0}^2$.

For the matching quantum converses, use the same score $f$, soft dual profile (G4), and midpoint thresholds (G9) or its moderate counterpart. The baseline score laws under $p_0$ and $q_0$ coincide, so both triangular arrays have the same limiting mean zero and variance $\sigma^2$. Their first-order mean shifts are $a\cdot f$ and $b\cdot f$, differing by $\sigma^2$. All score boundedness, logarithmic moment-generating-function expansions, and dual-feasibility inequalities are exactly those already proved. The proofs of (G7) and (G11) therefore apply with no additional limit interchange. If $\sigma=0$, then $w=0$, so the exact local simulator targets $q_\varepsilon$ itself. QED.

The projection may be defined using $q_0$, but the resulting $\sigma$ also equals the contact-score dual norm with $p_0$, because contact scores have identical baseline distributions. This does not mean that arbitrary vectors have the same Fisher norm under the two different laws.

## 8. A fixed-direction finite-n rate for the local normal approximation

### Theorem G8: quantitative local limit

Under the fixed assumptions of Theorem G7, suppose $\sigma>0$. There exist finite constants $C$ and $n_0$, depending on the fixed baselines, directions, alphabet and carrier dimensions, such that

$$
\left|\delta((p_0+a/\sqrt n)^{\otimes n}\to(q_0+b/\sqrt n)^{\otimes n})
-\bigl[2\Phi(\sigma/2)-1\bigr]\right|
\le\frac C{\sqrt n}\qquad(n\ge n_0).
\tag{G24}
$$

No uniform constant over vanishing $\sigma$, baseline support boundaries, growing alphabets, or changing physical dimensions is claimed.

**Upper bound.** The exact thinning comparison bounds the error by the total variation between $(q'_n)^{\otimes n}$ and $q_n^{\otimes n}$, both with base $q_0$. In the likelihood-ratio calculation in the proof of Theorem G4, the total log-likelihood mean is respectively $-\sigma^2/2+O(n^{-1/2})$ and $+\sigma^2/2+O(n^{-1/2})$, its variance is $\sigma^2+O(n^{-1/2})$, and the sum of the third absolute centered moments of the individual summands is $O(n^{-1/2})$. The variance stays bounded away from zero. The Berry–Esseen bound for independent summands thus bounds each log-likelihood distribution uniformly in its threshold by its corresponding Gaussian distribution to order $n^{-1/2}$. Replacing its Gaussian mean and variance by their limits costs another $O(n^{-1/2})$, since normal tail probabilities are locally Lipschitz in these parameters at positive variance. The likelihood-ratio event attains total variation, giving the asserted upper error bound. A possible atom at the threshold changes either convention by at most $O(n^{-1/2})$, also bounded by the same Berry–Esseen estimate.

**Lower bound.** Use the midpoint score threshold and the soft dual from Theorem G7. The one-coordinate scores are bounded, their variances converge to $\sigma^2>0$, and their total mean shifts are explicit. Berry–Esseen therefore gives $O(n^{-1/2})$ approximations to both hard-threshold tail probabilities. It remains to control the exponential soft boundary, without introducing an artificial $\log n$ factor.

For either triangular score law and every interval $J$ of length one,

$$
\Pr(S_n\in J)\le\frac{C_1}{\sqrt n}.
\tag{G25}
$$

Indeed, the difference of the two Gaussian CDF values at the endpoints is at most the interval length times the maximum Gaussian density of $S_n$, which is $O(n^{-1/2})$; two Berry–Esseen errors have the same order. The bound is uniform over the location of $J$, and includes any endpoint atoms by the same estimate.

Partition $\{S_n< t_n\}$ into intervals $[t_n-j-1,t_n-j)$, $j=0,1,\ldots$. Then

$$
0\le\mathbb EH_{n,t_n}-\Pr(S_n\ge t_n)
\le\sum_{j\ge0}e^{-\beta j}\Pr(t_n-j-1\le S_n< t_n-j)
\le\frac{C_1}{(1-e^{-\beta})\sqrt n}.
\tag{G26}
$$

The fixed positive $\beta$ comes from (G6). Combining the hard-tail approximations with (G26), and inserting them in the exact quantum dual bound, gives the matching lower error bound. This proves (G24). QED.

This quantitative result invokes only the classical Berry–Esseen inequality beyond the elementary CLT derivation. Its classical role is explicit here; the finite-n quantum statement comes from its combination with the exact cone-based physical simulator and feasible quantum dual.

# Part R. Examples, comparisons and boundaries

## R.1. Nontrivial four-mask example: no single increasing event is sharp

Use masks in the order `empty,{1},{2},{1,2}`. Set

$$
r=(1,1,1,1)/4,\quad a=0,\quad
b=h=(-3,-1,1,3),\quad 0<\epsilon<1/12.
$$

The vector `h/r` is increasing on the Boolean lattice, so `h` itself lies in the weighted polar cone. Therefore `projection_C(h)=0` and

$$
\frac18\operatorname{dist}_r(h,C)^2
=\frac18\cdot4(9+1+1+9)=10.
\tag{R1}
$$

The increasing non-indicator statistic `f=(-3,-1,1,3)` attains the same value: its mean is zero, variance is 5, and `h dot f=20`, yielding `20^2/(8*5)=10`.

Every nontrivial upward-set indicator gives strictly less. The complete list is:

| Upward set U | h(U) | r(U) | [h(U)]_+^2 / (8 r(U)(1-r(U))) |
|---|---:|---:|---:|
| `{ {1,2} }` | 3 | 1/4 | 6 |
| `{ {1},{1,2} }` | 2 | 1/2 | 2 |
| `{ {2},{1,2} }` | 4 | 1/2 | 8 |
| `{ {1},{2},{1,2} }` | 3 | 3/4 | 6 |

Thus the full local coefficient is 10 while the best single upward event gives 8. Empty and whole sets contribute zero. This exact example shows why the one-number order deficit or one maximally violating event does not determine the local exponent. It does **not** establish a new quantum-measurement advantage: the witness is an ordinary classical function of the erasure mask.

## R.2. Support boundary counterexample

For one carrier of dimension `d`, put `p_h=(h,1-h)` and `q=(0,1)` in erased/surviving order. At the limiting base both laws are concentrated on survival, so full baseline support fails. The inherited singleton-target formula is

$$
E_d(p_h,q)=-\log[1-(1-d^{-2})h]
=(1-d^{-2})h+O(h^2).
\tag{R2}
$$

The leading scale is linear and dimension dependent. This rules out extending the local quadratic expansion to arbitrary support boundaries. For `h>0`, the finite threshold in Part L scales as `h^2`; (R2) does not satisfy it, so there is no conflict with Theorem L.


## R.3. Classical tools and exact operational differences

Fisher-metric Taylor expansion and weighted cone projection are classical. Shapiro's published treatment [N1, Section 2] explicitly develops weighted projections, polar cones and residual projection identities. The normal-tail form of closest-point Gaussian testing is also classical; Goldenshluger, Juditsky and Nemirovski [N2, Section 2.3.1] give the relevant convex-testing construction. The finite-alphabet likelihood-ratio CLT, Hellinger tilt, exponential Markov bound and Berry--Esseen inequality used above are not proposed as new methods.

Yu [N3, Theorems 5--6] already proves moderate-deviation and central-limit results for Strassen excess-cost transport. In particular its moderate variational expression contains the maximum of two Fisher quadratic forms. Its stated theorems hold for fixed marginals and a moving transport-cost threshold at a strictly interior baseline cost. The present ordered erasure boundary has zero minimal cost, at the lower endpoint of the nonnegative cost range, and perturbs the marginals themselves. Thus those stated theorems do not directly imply the result above. This difference does not establish that every equivalent reformulation has been excluded. The specific proof obligations supplied here are an exact physical thinning construction, a bounded monotone score that remains feasible in the quantum dual despite strictly positive missing-system overlaps, and a finite exponent neighborhood in which such overlaps disappear from the optimum exactly.

Wang, Fang and Tomamichel [N4, Section VI, Theorems 13--14] already analyze second-order and moderate-deviation behavior of classical communication over quantum erasure channels. Their task uses encoding and decoding of classical messages, with different assistance classes, rather than the present receiver-only fixed-input deficiency. Accordingly this manuscript does not claim the first erasure-channel second-order law, or the first quantum moderate-deviation formula. The comparison is between precise operational objects, not terminology.

The original finite-group channel-comparison source [N5] was newly inspected at theorem-text level in this continuation. Its accessible statements describe unflagged random-unitary channels and a convolution-constrained postprocessor on a fixed carrier. The current model instead exposes the subset mask and uses variable surviving subalgebras. Those statements do not contain the exact row-routing program above. Some formula rendering and the requested PDF version remain unresolved, and this is not an exhaustive non-overlap certificate. The prior source [N6] was still available only at abstract level; its full theorem-level comparison remains open.

The inherited exact scalar Gaussian law, fixed-law exponent, product-router exponent attainment, and finite LOSR gap in Appendix B remain prior results of this project. The present general active-face limits do not recredit them. In particular the local processor in Part G may depend on the changing law and on n; it is not one fixed channel working identically along the entire sequence.

## R.4. Full-scale interpretation and remaining boundaries

For the fixed straight perturbations in Part G, if $\sqrt n\varepsilon_n\to\tau\in(0,\infty)$ the same proof gives the limit $2\Phi(\tau\sigma/2)-1$. If $\sqrt n\varepsilon_n\to0$, local thinning followed by the finite-alphabet Hellinger bound gives error tending to zero. If $\sqrt n\varepsilon_n\to\infty$ and $\sigma>0$, the error tends to one with the proved moderate exponent. These are separate scaling consequences of the supplied finite physical upper and lower bounds; they do not follow by swapping the fixed-law and large-n limits. For $\sigma=0$, exact simulation holds eventually along the straight path.

The proofs are for a fixed finite block alphabet and independent repetitions. They do not cover arbitrary inter-block memory, newly appearing support points, hidden erasure flags, input-dependent noise, encoders, capacities, or a uniform rate constant at support boundaries. The sufficient threshold in Part L is not proved sharp. No general finite-n equality of global and local processors is claimed. A nonzero correlation-only obstruction does not imply an entanglement advantage of the global postprocessor. The finite computations provide reproducible examples and do not replace the general written proofs. Source comparisons remain restricted to the primary versions actually inspected.

## Additional references

[N1] A. Shapiro, "Towards a Unified Theory of Inequality Constrained Testing in Multivariate Analysis," International Statistical Review 56(1), 49--62 (1988), DOI: 10.2307/1403361. Published author-hosted PDF: [https://bpb-us-e1.wpmucdn.com/sites.gatech.edu/dist/4/1470/files/2021/03/UTI.pdf](https://bpb-us-e1.wpmucdn.com/sites.gatech.edu/dist/4/1470/files/2021/03/UTI.pdf).

[N2] A. Goldenshluger, A. Juditsky, A. Nemirovski, "Hypotheses testing by convex optimization," Electronic Journal of Statistics 9(2), 1645--1712 (2015), DOI: 10.1214/15-EJS1054. Author manuscript: [https://arxiv.org/abs/1311.6765](https://arxiv.org/abs/1311.6765).

[N3] L. Yu, "Asymptotics for Strassen's Optimal Transport Problem," Annales de l'Institut Henri Poincare, Probabilites et Statistiques (2023), DOI: 10.1214/22-AIHP1258. Examined author version v4: [https://arxiv.org/pdf/1912.02051](https://arxiv.org/pdf/1912.02051).

[N4] X. Wang, K. Fang, M. Tomamichel, "On Converse Bounds for Classical Communication over Quantum Channels," IEEE Transactions on Information Theory 65(7), 4609--4619 (2019), DOI: 10.1109/TIT.2019.2898656. Author-hosted published PDF: [https://www.kunfang.info/pdfs/WFT19-TIT.pdf](https://www.kunfang.info/pdfs/WFT19-TIT.pdf). The source comparison record supplies the inspected theorem scope; this item must be read with its actual operational task.

[N5] Churilov, arXiv:2607.12968, original finite-group channel-comparison text: [https://arxiv.org/abs/2607.12968](https://arxiv.org/abs/2607.12968). Title, version and access metadata are preserved in the published record; a rendered official PDF was unavailable.

[N6] Wilde, arXiv:2610.00440, original record: [https://arxiv.org/abs/2610.00440](https://arxiv.org/abs/2610.00440). Abstract-level access only in this continuation; no claim of full theorem comparison.


# Appendix B. Inherited complete mathematical baseline

The following body reproduces the complete mathematical content of the preceding research manuscript, with standardized typography. Its section numbering and references are local to this appendix. The prior introductory Section 1 is not reproduced; the reference to Section 1 in Section 9.5 points to that introduction in the archived baseline, not to Part G of this manuscript. All prior definitions, theorem statements, proofs and references from Section 2 onward are retained for complete proof coverage and are not counted as new contributions.

# 2. Model and notation

Let $I$ be a finite set. For each $i\in I$, let $A_i$ have integer dimension $d_i\ge2$. Put

$$
A_S=\bigotimes_{i\in S}A_i,\qquad d_S=\prod_{i\in S}d_i,
\qquad A=A_I,\qquad B=\bigoplus_{S\subseteq I}A_S.
$$

The empty product is one dimensional. Fix an ordering of factors; permutations below mean canonical unitary identifications. The direct-sum sector is a classical flag identifying exactly the surviving coordinates. For a probability law $p=(p_S)$ on $2^I$, define

$$
\mathcal N_p(\rho)=\bigoplus_{S\subseteq I}p_S\operatorname{Tr}_{S^c}\rho.
\tag{2.1}
$$

The mask is independent of the input. In particular, it is not an encoder's message. For another probability law $q$, define

$$
\delta(p\!\to\!q)=\inf_{\mathcal D\text{ CPTP}}
\frac12\|\mathcal N_q-\mathcal D\circ\mathcal N_p\|_\diamond.
\tag{2.2}
$$

Our normalization gives $0\le\delta\le1$. An unhalved diamond convention gives twice our value. The diamond norm includes arbitrary reference-assisted inputs; for a difference of channels, the supremum can be taken over density operators on the input and a reference of input dimension.

For a channel $\mathcal C$, write $J(\mathcal C)=(\mathrm{id}_R\otimes\mathcal C)(\Phi_I)$ for its normalized Choi state, where $\Phi_I=\bigotimes_i\Phi_i$ and $\Phi_i$ is the normalized maximally entangled projector on $R_iA_i$. Write $\tau_X=I_X/\dim X$ for a maximally mixed state.

# 3. Exact finite optimization

Define

$$
c_{ST}=d_{T\setminus S}^{-2},\qquad
\mathcal A_p=\{a\ge0:\ \sum_T a_{ST}=p_S\text{ for every }S\},
\qquad b_T(a)=\sum_S c_{ST}a_{ST}.
\tag{3.1}
$$

**Theorem 1 (exact postprocessing error).** For all probability laws $p,q$ and all dimensions $d_i\ge2$,

$$
\boxed{\delta(p\!\to\!q)=1-\max_{a\in\mathcal A_p}
\sum_T\min\{q_T,b_T(a)\}.}
\tag{3.2}
$$

An optimal postprocessor can be chosen to read $S$, randomly choose $T$, keep the factors in $S\cap T$, discard the factors in $S\setminus T$, append maximally mixed states on $T\setminus S$, and announce $T$. Arbitrary coherent quantum postprocessing cannot improve the value.

The optimization is a linear program after introducing $z_T\ge0$ with $z_T\le q_T$ and $z_T\le b_T(a)$ and maximizing $\sum_Tz_T$. Its feasible region is nonempty and compact. Source flags with zero probability can be removed. Target flags with zero probability can also be removed: redirect their outgoing mass to any target of positive probability, which can only increase the objective. Thus the number of variables is at most $|\operatorname{supp}p|\,|\operatorname{supp}q|+|\operatorname{supp}q|$. This is a support-size statement, not polynomial complexity in the number of physical carriers; dense laws have exponentially many patterns.

## 3.1. Converse for arbitrary quantum maps

Dephase the output flag of any competing map $\mathcal D$. This cannot increase its distance to the flag-diagonal target. For source flag $S$ and target flag $T$, let $\mathcal D_{ST}$ be the resulting completely positive branch. The sum over $T$ is trace preserving on $A_S$. Individual branch probabilities may depend on the quantum input.

On the product EPR input, the source block is $p_S\Phi_{R_SB_S}\otimes\tau_{R_{S^c}}$. Let $\chi_{ST}$ be its image under $\mathcal D_{ST}$ and set $a_{ST}=\operatorname{Tr}\chi_{ST}$. Then $a\in\mathcal A_p$. This defines $a$ on this test input only and does not assume input-independent probabilities for a general competitor.

In target sector $T$, introduce

$$
\Pi_T=\Phi_{R_TB_T}\otimes I_{R_{T^c}}.
$$

The missing references $R_{T\setminus S}$ remain independent maximally mixed tensor factors, even after conditioning on the branch: the branch acts only on $B_S$. For a missing subsystem of dimension $d_U$,

$$
\operatorname{Tr}_{R_U}
[(\tau_{R_U}\otimes I_{B_U})\Phi_{R_UB_U}]
=d_U^{-2}I_{B_U}.
$$

Contract these missing factors; the remaining Bell projection is an effect bounded above by the identity. Hence

$$
\operatorname{Tr}(\Pi_T\chi_{ST})\le c_{ST}a_{ST}.
\tag{3.3}
$$

The dimension is squared because both the independent reference and the Bell projection contribute an inverse-dimension factor. Let $u_T=\sum_S\operatorname{Tr}(\Pi_T\chi_{ST})\le b_T(a)$. The target has weight $q_T$ on this projection. The direct sum of $\Pi_T$ over sectors with $q_T>u_T$ is one valid binary measurement effect. The variational trace-distance formula therefore implies

$$
\begin{aligned}
\tfrac12\|J(\mathcal N_q)-J(\mathcal D\mathcal N_p)\|_1
&\ge\sum_T(q_T-u_T)_+\\
&\ge\sum_T(q_T-b_T(a))_+\\
&=1-\sum_T\min\{q_T,b_T(a)\}.
\end{aligned}
\tag{3.4}
$$

The diamond norm is at least this EPR-input trace distance. Minimization over all $\mathcal D$ proves the converse in (3.2).

## 3.2. A map attaining the lower bound

Fix $a\in\mathcal A_p$. On a positive-probability flag $S$, choose $T$ with probability $a_{ST}/p_S$ and use the map described in Theorem 1. On a zero-probability flag, choose any trace-preserving map. Denote this processor by $\mathcal D_a$ and set $r_T=\sum_Sa_{ST}$.

The normalized Choi contribution in sector $T$ from the branch $S$ is

$$
a_{ST}\Phi_{R_{S\cap T}B_{S\cap T}}
\otimes\tau_{R_{T\setminus S}}\otimes\tau_{B_{T\setminus S}}
\otimes\tau_{R_{T^c}}.
\tag{3.5}
$$

The projections $\Phi_i$ and $I-\Phi_i$ give a common orthogonal decomposition of these operators. Their sum in sector $T$ equals

$$
\frac{b_T}{d_{T^c}}\Pi_T+X_T,
\qquad X_T\ge0,\quad \Pi_TX_T=0,\quad
\operatorname{Tr}X_T=r_T-b_T.
$$

The target block is $q_T\Pi_T/d_{T^c}$. Its trace-norm difference from the processed block is exactly $|q_T-b_T|+r_T-b_T$. Since $\sum_Tq_T=\sum_Tr_T=1$,

$$
\frac12\|J(\mathcal N_q)-J(\mathcal D_a\mathcal N_p)\|_1
=1-\sum_T\min\{q_T,b_T\}.
\tag{3.6}
$$

We must justify using Choi distance in place of diamond distance; that substitution is false for general channels. Choose a Weyl unitary error basis on every input factor, with $d_i^2$ elements. Product Weyl teleportation works in every integer dimension. If $U_x$ is a product input Weyl, let $V_x$ act in output sector $T$ by the corresponding restricted Weyl on $A_T$. Both $\mathcal N_q$ and $\mathcal D_a\mathcal N_p$ obey the same covariance relation

$$
\mathcal C(U_x\rho U_x^*)=V_x\mathcal C(\rho)V_x^*.
\tag{3.7}
$$

Partial trace commutes with these local conjugations; the appended maximally mixed factors are invariant. Explicitly, on the input and the first resource half use the Bell vectors $|\beta_x\rangle=(U_x^*\otimes I)|\Omega\rangle$, where $U_x^*$ denotes the adjoint. Their unnormalized transfer output is $d_I^{-2}U_x\rho U_x^*$, so each outcome has probability $1/d_I^2$. Running the resource half through $\mathcal C$ and correcting by $V_x^*$ implements $\mathcal C$ using $J(\mathcal C)$. The Bell measurement, flag-controlled correction, and summation form the same CPTP processor for both channels. For any input-reference state $\omega$, the difference of their outputs is therefore the image of $\omega\otimes[J(\mathcal N_q)-J(\mathcal D_a\mathcal N_p)]$ under a common CPTP map. Trace-norm contraction gives the upper bound by the Choi trace norm. Testing with $\Phi_I$ gives the reverse bound. Thus (3.6) is the exact diamond distance, proving attainment and Theorem 1.

## 3.3. Why output flag probabilities must remain free

**Example 1.** Take two qubit inputs, a source that always erases both, and a target that retains $\{1\}$ or $\{1,2\}$, each with probability $1/2$. The overlap coefficients are $1/4$ and $1/16$. If the processor is forced to reproduce the target flag probabilities, its overlap sum is $1/8+1/32=5/32$, giving error $27/32$. Instead, always emitting the flag $\{1\}$ and a maximally mixed qubit gives overlap $1/4$ and error $3/4$. No larger overlap is possible because every coefficient is at most $1/4$ and the total branch mass is one. Therefore the optimum is $3/4$. The constraints $\sum_Sa_{ST}=q_T$ would change the problem and yield an incorrect formula.

**Corollary 1 (one carrier).** For one $d$-dimensional carrier with source survival $s$ and target survival $t$,

$$
\delta(s\!\to\!t)=(t-s)_+(1-d^{-2}).
\tag{3.8}
$$

For $s\ge t$, thinning surviving outputs is exact. For $s< t$, keep all surviving source mass and replace exactly $t-s$ of the erased mass by maximally mixed success outputs. This attains (3.8). A dual witness with success coordinate one and erasure coordinate $d^{-2}$, as in (4.1), gives the matching lower bound.

# 4. Dual witnesses and zero-error order

**Proposition 1 (dual formula).** The error also equals

$$
\delta(p\!\to\!q)=\max_{0\le w_T\le1}
\left\{\sum_Tq_Tw_T-\sum_Sp_S\max_T(c_{ST}w_T)\right\}.
\tag{4.1}
$$

To verify this, dualize the linear program following Theorem 1. Assign nonnegative multipliers $\lambda_T$ and $\mu_T$ to $z_T\le q_T$ and $z_T\le b_T$, and free multipliers $y_S$ to the row equalities. The dual constraints are $\lambda_T+\mu_T\ge1$ and $y_S\ge c_{ST}\mu_T$. At an optimum one may take $0\le\mu_T\le1$: clipping any larger value at one and setting $\lambda_T=1-\mu_T$ cannot increase the objective. Then take $y_S=\max_Tc_{ST}\mu_T$. Finite LP strong duality gives (4.1) with $w=\mu$. Both primal and dual optima are attained. This uses ordinary LP duality, not a new duality theorem.

**Theorem 2 (exact simulation).** The following conditions are equivalent:

1. $\delta(p\!\to\!q)=0$.
2. There exists a joint law of $(S,T)$ with marginals $p,q$ and $T\subseteq S$ almost surely.
3. $p(\mathcal U)\ge q(\mathcal U)$ for every upward-closed family $\mathcal U\subseteq2^I$.

For $1\Rightarrow2$, choose an optimal $a$. A zero objective deficit implies $b_T\ge q_T$, while

$$
1=\sum_Tq_T\le\sum_Tb_T
=\sum_{S,T}c_{ST}a_{ST}\le\sum_{S,T}a_{ST}=1.
$$

All inequalities are equalities. Every positive entry of $a$ has $c_{ST}=1$, equivalent to $T\subseteq S$ since $d_i\ge2$. The column sums then equal $q_T$. Conversely, such a coupling is implemented by partial traces. Condition 2 implies 3 because an upward-closed target family can only be supplied by the same source family. For the converse, any family $\mathcal F$ of target sets has admissible source neighborhood $\uparrow\mathcal F$. Then $q(\mathcal F)\le q(\uparrow\mathcal F)\le p(\uparrow\mathcal F)$. The weighted finite Hall condition, or equivalently max-flow/min-cut, supplies the coupling. This is the finite stochastic-order criterion specialized to the channel problem.

If dimension-one factors are retained, literal subset containment must be replaced by containment after deleting those trivial factors. We exclude that degeneracy in the theorem.

# 5. Complementary channels and a sharp separation

The following complement and entropy identities are standard for this model and are stated explicitly in [5]. Let $U_S$ reorder input tensor factors into $A_S\otimes A_{S^c}$. The isometry

$$
V|\psi\rangle=\sum_S\sqrt{p_S}\,
|S\rangle_{F_B}|S^c\rangle_{F_E}U_S|\psi\rangle
\tag{5.1}
$$

uses orthogonal receiver and environment sectors. Orthogonality and $\sum_Sp_S=1$ give $V^*V=I$. Its receiver channel is $\mathcal N_p$ and its complementary channel is $\mathcal N_{\bar p}$ with $\bar p_T=p_{T^c}$. The environment flag must not be discarded. Theorem 1 with $q=\bar p$ gives the exact normalized approximate-degradability parameter; Theorem 2 gives its zero-error criterion. Reversing the comparison gives antidegradability.

For any input state, block-diagonal entropy yields

$$
I_c(\rho,\mathcal N_p)=\sum_Sp_S[H(\rho_S)-H(\rho_{S^c})],
\tag{5.2}
$$

because the two mask Shannon entropies cancel. For maximally mixed input this reduces to the weighted difference of logarithmic subsystem dimensions.

## 5.1. The replicated-star family

Fix integers $m\ge3$, $r\ge1$, and $d\ge2$. Put $r$ physical $d$-dimensional carriers on each edge of $K_m$. All $r$ carriers on one edge share an erasure event, and all are counted as resources. Choose a vertex $i$ uniformly, erase its incident star $E_i$, and retain the complementary edges $S_i$. Denote the resulting channel by $\mathcal N_{m,r,d}$. The number of physical carriers is $N=r\binom m2$ and their total logarithmic dimension is $W=N\log_2d$.

The stars satisfy $|E_i|=m-1$ and $E_i\cap E_j=\{\{i,j\}\}$ for $i\ne j$. This familiar intersection geometry has a distributed-storage antecedent [6]; we use the complementary erasure law and evaluate a different quantity.

**Theorem 3 (global degrading error).**

$$
\boxed{\inf_{\mathcal D\text{ CPTP}}\frac12
\|\mathcal N_{m,r,d}^c-\mathcal D\mathcal N_{m,r,d}\|_\diamond
=1-d^{-2r}.}
\tag{5.3}
$$

Every transition from a surviving set $S_i$ to a target environment star $E_j$ lacks all carriers of $E_i\cap E_j$, hence at least $r$ carriers. Every coefficient in Theorem 1 on the target support is at most $d^{-2r}$, so its total overlap is at most $d^{-2r}$. For attainment, choose a fixed-point-free permutation $\sigma$ of the vertices. From $S_i$, output $E_{\sigma(i)}$, preserving available carriers and replacing its single missing edge block by the maximally mixed state. Each target flag has mass $1/m$ and exactly $r$ carriers are missing. Theorem 1 gives equality.

**Theorem 4 (local restrictions and coherent information).** Let $K$ be any set of $k$ selected physical carriers. Keep only their quantum outputs and local erasure flags, discarding all other outputs and flags. Let $V(K)$ be the set of vertices incident to their edge blocks. The resulting restricted channel is independent of how the unselected inputs were initialized, and

$$
\frac12\|\mathcal N_{m,r,d}^{(K)}-\mathrm{id}_{K,\mathrm{flag}}\|_\diamond
=\frac{|V(K)|}{m}\le\min\{1,2k/m\}.
\tag{5.4}
$$

For maximally mixed full input,

$$
\frac{I_c(\tau,\mathcal N_{m,r,d})}{W}=1-\frac4m.
\tag{5.5}
$$

Indeed, no selected carrier is lost precisely when the erased vertex avoids $V(K)$. The full-survival branch, of probability $1-|V(K)|/m$, is the identity. Every other branch has a flag orthogonal to the identity's full-survival flag. Convexity bounds the normalized distance by the failure probability; measuring the flag attains that probability. The trace over unselected systems leaves exactly the selected marginal, proving independence of their initialization. Every full-block mask erases $r(m-1)$ carriers. Substitution in (5.2) gives (5.5).

Taking $r=m\to\infty$ yields local convergence to the identity for every fixed $k$, coherent-information density approaching one, and best global degrading error approaching one. More generally the local bound holds uniformly for $k=o(m)$. For one carrier the loss probability is $2/m$, so each marginal is itself degradable when $m\ge4$. The whole block has an erasure in every use and therefore lies at normalized diamond distance one from the flag-embedded identity. This explains why the family does not satisfy, and does not contradict, the global low-noise hypothesis in [4]. Keeping the global flag instead of local flags also changes the local observation model.

**Operational interpretation, using an external standard theorem.** For independent repetitions of the whole block channel, the quantum coding theorem [7] implies $Q(\mathcal N)\ge\max\{0,I_c(\tau,\mathcal N)\}$. Thus (5.5) yields $Q/W\ge\max\{0,1-4/m\}$ and $Q/W\to1$. This is a lower bound using an established coding theorem, not an exact capacity formula, a new coding theorem, or a claim about losses correlated between repeated blocks. The new finite-dimensional assertions are (5.3)--(5.5); the operational coding theorem is an explicitly cited background input.

# 6. Exchangeable laws and exact joint processing

Assume now that there are $n$ carriers of a common dimension $d\ge2$ and put $D=d^2$. A mask law is exchangeable if it is invariant under coordinate permutations. Such a law is specified by the distribution of its retained count. Let $P_i$ and $Q_j$ be these count distributions for the source and target.

**Proposition 2 (exact count reduction).** For arbitrary exchangeable source and target laws, Theorem 1 reduces exactly to

$$
\delta(P\!\to\!Q)=1-\max_{\substack{a_{ij}\ge0\\\sum_ja_{ij}=P_i}}
\sum_{j=0}^n\min\left\{Q_j,\sum_{i=0}^n D^{-(j-i)_+}a_{ij}\right\}.
\tag{6.1}
$$

For a proof, symmetrize a mask allocation over simultaneous coordinate permutations. The overlap objective is concave in the allocation, so this operation does not decrease it. For masks of cardinalities $i,j$, at least $(j-i)_+$ coordinates of the target are missing from the source, whence $c_{ST}\le D^{-(j-i)_+}$. Summing the overlap in each cardinality sector gives the upper bound on achievable overlap in (6.1). Conversely, given $a_{ij}$, condition on a uniform source $i$-subset. Choose $j$ with probability $a_{ij}/P_i$; if $j\le i$, choose a uniform target $j$-subset of the source, and if $j\ge i$, choose a uniform target $j$-superset. Each target $j$-subset is uniform by permutation invariance. Its missing dimension attains the bound exactly. The contribution within each target cardinality is constant per flag, so summing minima gives precisely the right side. This proves equality, including zero count masses and $i=j$.

The dual formula becomes

$$
\delta(P\!\to\!Q)=\max_{0\le w\le1}\left\{
\sum_jQ_jw_j-\sum_iP_i\max_jD^{-(j-i)_+}w_j\right\}.
\tag{6.2}
$$

Set $(Tw)_i=\max_jD^{-(j-i)_+}w_j$. Its image is exactly the polytope

$$
\mathcal H_D=\{0\le h_0\le\cdots\le h_n\le1:
h_{i+1}\le D h_i\ (0\le i< n)\}.
\tag{6.3}
$$

Each kernel component is nondecreasing in $i$ and grows by at most $D$ per step, so $Tw$ satisfies (6.3). Also $Tw\ge w$. Conversely, if $h\in\mathcal H_D$, then for $j\le i$ one has $h_j\le h_i$, and for $j>i$ repeated growth bounds give $D^{i-j}h_j\le h_i$. The term $j=i$ attains equality, so $Th=h$. Replacing $w$ by $Tw$ in (6.2) cannot decrease the objective, since $Q\ge0$. Thus

$$
\delta(P\!\to\!Q)=\max_{h\in\mathcal H_D}\sum_i(Q_i-P_i)h_i.
\tag{6.4}
$$

This exact statement holds for all exchangeable laws; no single-crossing assumption is needed for (6.1)--(6.4).

## 6.1. Independent erasures, all finite block lengths

Let $\mathcal E_s$ be the one-carrier channel with survival probability $s$. Define $\delta_n(s,t;d)$ as the receiver-only postprocessing error from $\mathcal E_s^{\otimes n}$ to $\mathcal E_t^{\otimes n}$. The processor may act jointly on the whole block. In (6.1), $P=\mathrm{Bin}(n,s)$ and $Q=\mathrm{Bin}(n,t)$.

**Theorem 5 (finite-block closed formula).** For $n\ge1$, $d\ge2$, and $0\le s< t\le1$, put

$$
h_k(i)=\min\{1,D^{i-k}\},\qquad
H_p(k)=\mathbb E_{X\sim\mathrm{Bin}(n,p)}h_k(X).
$$

Then

$$
\boxed{\delta_n(s,t;d)=\max_{k=0,\ldots,n}[H_t(k)-H_s(k)].}
\tag{6.5}
$$

If $t\le s$, the error is zero. If $t=1$, the formula simplifies to

$$
\delta_n(s,1;d)=1-[s+(1-s)/D]^n.
\tag{6.6}
$$

For internal $0< s< t<1$ the likelihood ratio

$$
\frac{Q_i}{P_i}=\left(\frac{1-t}{1-s}\right)^n
\left(\frac{t(1-s)}{s(1-t)}\right)^i
$$

is strictly increasing. Let $j_0$ be the first index with $Q_{j_0}>P_{j_0}$. It lies in $\{1,\ldots,n\}$. Fix any feasible $h$ and set $z=h_{j_0}$. Define $g_i(z)=\min\{1,zD^{i-j_0}\}$. For $i< j_0$, feasibility gives $h_i\ge g_i(z)$ and $Q_i-P_i\le0$. For $i>j_0$, feasibility gives $h_i\le g_i(z)$ and $Q_i-P_i>0$. The vectors agree at $j_0$, and $g(z)$ itself is feasible. Therefore replacing $h$ by $g(z)$ increases the objective in (6.4).

The objective of $g(z)$ is continuous and piecewise linear for $0\le z\le1$. Its breakpoints are $z=D^{j_0-k}$ for $k=j_0,\ldots,n$, together with $z=0$. At a breakpoint $g=h_k$, while $z=0$ gives zero, also represented by the objective at $h_0\equiv1$. Thus the maximum is among the claimed $n+1$ profiles. Endpoints $s=0$ or $t=1$ follow by continuity of the finite-dimensional optimization, or directly by its same one-crossing argument. Thinning proves the case $t\le s$. If $t=1$, Theorem 1 has one target flag, all carriers. Its largest possible overlap is $\mathbb E_sD^{-(n-X)}=[s+(1-s)/D]^n$, proving (6.6).

For calculation, with $Z_p=1-p+pD$ and $\theta_p=pD/Z_p$, an exact binomial tilting identity is

$$
H_p(k)=\Pr_p(X\ge k)+D^{-k}Z_p^n\Pr_{\theta_p}(X< k).
\tag{6.7}
$$

It follows by multiplying each term with $i< k$ by $D^{i-k}$ and absorbing $D^i$ into the binomial parameter. Logarithmic probabilities should be used when numerical underflow is possible. Equation (6.7) is an exact identity; it does not itself certify numerical precision.

## 6.2. A rational witness of improvement from joint processing

**Example 2.** For $n=2$, $d=2$, $s=1/5$, and $t=4/5$, the exact joint error is

$$
\delta_2(1/5,4/5;2)=9/16.
\tag{6.8}
$$

The source mask masses, ordered as empty, either singleton, full, are $16/25,4/25,4/25,1/25$. Retain each nonempty source mask unchanged. Split the empty source mass into $1/25$ outputting empty and $15/25$ outputting full with a maximally mixed two-qubit state. All target overlap deficits then occur in the full sector. Its target mass is $16/25$ and its simulated Bell overlap is $1/25+(15/25)/16=31/400$. Their difference is $225/400=9/16$. The count-dual profile $h_2=(1/16,1/4,1)$ gives the same value, proving optimality.

For comparison, take the explicit one-carrier optimum that outputs the correct target flag probabilities: it keeps source successes and promotes $3/5$ of the erased mass to a maximally mixed success. Apply that particular one-carrier map independently twice. The target-overlap masses per coordinate are $1/5$ in the erased sector and $7/20$ in the success sector. All processed Choi weight on each ideal target subspace is at most the corresponding target weight. Thus the total overlap is $(1/5+7/20)^2=121/400$ and its normalized diamond error is $279/400>9/16$.

This is a comparison with the stated product processor, not a proof that $279/400$ is the optimum over every product of individually optimal or arbitrary one-carrier processors. A one-carrier optimum need not be unique. The example establishes that applying this natural single-carrier optimum separately is suboptimal for the joint problem. Formula (6.5) already optimizes all joint processors.

# 7. Finite-sample comparison and a local limit

**Proposition 3 (uniform comparison with classical count distance).** For $0< s< t<1$, let

$$
V_n=\operatorname{TV}(\mathrm{Bin}(n,t),\mathrm{Bin}(n,s)),
\qquad M_n(s)=\max_i\Pr[\mathrm{Bin}(n,s)=i].
$$

Then

$$
0\le V_n-\delta_n(s,t;d)\le\frac{M_n(s)}{D-1}.
\tag{7.1}
$$

Every feasible profile lies between zero and one, proving $\delta_n\le V_n$. If $j_0$ is the first strictly positive difference $Q_i-P_i$, then the ordinary indicator of $i\ge j_0$ attains $V_n$. Evaluate (6.5) at $k=j_0$. Its deficit from the indicator equals

$$
\sum_{i< j_0}(P_i-Q_i)D^{i-j_0}
\le M_n(s)\sum_{\ell=1}^{\infty}D^{-\ell}
=\frac{M_n(s)}{D-1}.
$$

This proves (7.1). For fixed internal $s$, the elementary Stirling estimate for the maximal binomial mass is $M_n(s)=O(n^{-1/2})$. Notice that an absolute $O(n^{-1/2})$ comparison does not determine the exponent of $1-\delta_n$ when that quantity is exponentially small.

**Theorem 6 (local normal limit).** Fix $0< s<1$, an integer $d\ge2$, and $a\ge0$. For sufficiently large $n$, set $t_n=s+a/\sqrt n$. With $\Phi$ the standard normal distribution function,

$$
\boxed{\lim_{n\to\infty}\delta_n(s,t_n;d)
=2\Phi\left(\frac{a}{2\sqrt{s(1-s)}}\right)-1.}
\tag{7.2}
$$

For $a=0$, the two channels coincide. For $a>0$, the likelihood crossing satisfies

$$
j_0=n\,c(s,t_n)+O(1),\qquad
c(s,t)=\frac{\log((1-s)/(1-t))}
{\log(t(1-s)/(s(1-t)))}.
$$

Taylor expansion at $t=s+u$ gives $c(s,s+u)=s+u/2+O(u^2)$; the numerator and denominator have nonzero linear coefficients, so their ratio has a removable singularity. Hence $j_0=ns+a\sqrt n/2+O(1)$. The binomial central limit theorem, also for the triangular sequence $t_n\to s$, gives the difference of upper tails at this crossing as $2\Phi(a/(2\sqrt{s(1-s)}))-1$. One may obtain the triangular version directly from the bounded Bernoulli triangular-array central limit theorem; its total variance is asymptotic to $ns(1-s)$ and the Lindeberg condition holds since the summands are bounded. Formula (7.1) transfers this limit to $\delta_n$. This proves (7.2).

The conditions $d\ge2$ and $0< s<1$ are essential to this statement. If $d=1$, all promised input algebras are trivial and the error is zero for every pair of flag laws. At $s=0$ or $s=1$, the displayed normal scale is not the appropriate limit.

# 8. The exact fixed-separation exponent

Use natural logarithms in this section. Write the Bernoulli relative entropy as

$$
K(x\Vert s)=x\log(x/s)+(1-x)\log((1-x)/(1-s)),
$$

with the usual continuous endpoint values for $x$. Fix $0< s< t<1$ and put $L=\log D$. Define

$$
\psi_s(\alpha)=\min_{0\le x\le1}
\{K(x\Vert s)+(\alpha-x)_+L\}.
\tag{8.1}
$$

**Theorem 7 (strong error exponent for fixed-input postprocessing).**

$$
\boxed{\lim_{n\to\infty}-\frac1n\log(1-\delta_n(s,t;d))
=\max_{\alpha\in[s,t]}\min\{K(\alpha\Vert t),\psi_s(\alpha)\}.}
\tag{8.2}
$$

This exponent concerns the simulation error in (2.2). It is not an unassisted quantum communication capacity or coding strong-converse exponent.

For each threshold $k$, (6.5) gives

$$
1-[H_t(k)-H_s(k)]=A_t(k)+B_s(k),
$$

$$
A_t(k)=\mathbb E_t[(1-D^{X-k})\mathbf1_{X< k}],\qquad
B_s(k)=\mathbb E_sD^{-(k-X)_+}.
\tag{8.3}
$$

For $k\ge1$,

$$
(1-D^{-1})\Pr_t(X< k)\le A_t(k)\le\Pr_t(X< k).
\tag{8.4}
$$

We give the asymptotic justification including optimization over $k$. The elementary binomial type bound is

$$
\frac{e^{-nK(j/n\Vert p)}}{n+1}
\le\Pr_p(X=j)\le e^{-nK(j/n\Vert p)}.
\tag{8.5}
$$

It follows from the usual upper and lower entropy bounds on $\binom nj$; these can also be obtained by observing that the $j$th type is a mode of $\mathrm{Bin}(n,j/n)$ and therefore has probability at least $1/(n+1)$. Multiplying the type probability at parameter $j/n$ by $e^{-nK(j/n\Vert p)}$ yields (8.5).

Along any $k_n/n\to\alpha\in(s,t)$, (8.4)--(8.5) give

$$
-n^{-1}\log A_t(k_n)\to K(\alpha\Vert t),\qquad
-n^{-1}\log B_s(k_n)\to\psi_s(\alpha).
\tag{8.6}
$$

For the second limit, bound a sum of $n+1$ terms between its largest term and $n+1$ times that term. Its exponent is the minimum over the grid $j/n$ of $K(j/n\Vert s)+(k_n/n-j/n)_+L$, up to $O(\log(n+1)/n)$. Uniform continuity on $[0,1]$ gives (8.1). The exponent of the sum in (8.3) is the smaller exponent in (8.6).

Now $1-\delta_n=\min_k[A_t(k)+B_s(k)]$. Choosing $k_n=\lfloor n\alpha\rfloor$ for any internal $\alpha$ gives the lower bound on its limiting exponent. For the reverse bound, choose a minimizing threshold sequence and a subsequence with $k_n/n\to\alpha\in[0,1]$. If $\alpha\le s$, the $B_s$ exponent is zero by (8.5) and (8.1). If $\alpha\ge t$, the $A_t$ exponent is zero, again by a type approaching $t$ or the lower-tail estimate at $t$; this also covers thresholds approaching $t$ from below. At $k=0$ the sum is exactly one. Since any internal $\alpha\in(s,t)$ gives a positive exponent, an optimizing limit must lie inside $(s,t)$. Apply (8.6) on that subsequence. Compactness proves the upper bound and the existence of the limit in (8.2).

## 8.1. Two regimes and their sharp boundary

Let $\theta_s=sD/(1-s+sD)$. Direct minimization in (8.1) gives the full-domain formula

$$
\psi_s(\alpha)=
\begin{cases}
0,&0\le\alpha\le s,\\
K(\alpha\Vert s),&s\le\alpha\le\theta_s,\\
\alpha\log D-\log(1-s+sD),&\theta_s\le\alpha\le1.
\end{cases}
\tag{8.7}
$$

Indeed, for $x\ge\alpha$ the penalty vanishes. For $x\le\alpha$, differentiate $K(x\Vert s)-x\log D$; its unique unconstrained minimum is at $x=\theta_s$. These two pieces match at the displayed boundaries.

On $(s,t)$, $K(\alpha\Vert t)$ strictly decreases and $\psi_s(\alpha)$ strictly increases. Their endpoint order is opposite, so there is exactly one crossing $\alpha_*$. The optimum exponent is their common value there. Let $\alpha_C=c(s,t)$, the crossing of $K(\alpha\Vert s)$ and $K(\alpha\Vert t)$. This is the classical binomial testing threshold.

If $\alpha_C\le\theta_s$, then $\alpha_*=\alpha_C$ and (8.2) equals the classical Chernoff exponent. If $\alpha_C>\theta_s$, then $\psi_s(\alpha_C)< K(\alpha_C\Vert s)$, the new crossing lies strictly to its right, and the exponent is strictly smaller than the classical one. This second regime records the nonzero Bell overlap of a fabricated missing subsystem. It is an exponential-scale distinction, despite the absolute comparison (7.1).

For illustration, $s=0.1$, $t=0.99$, and $d=2$ give $\theta_s\approx0.307692$, $\alpha_C\approx0.662483$, $\alpha_*\approx0.713659$, classical exponent about $0.921608$, and postprocessing exponent about $0.726978$. These decimals illustrate the implicit exact definitions and are not proof certificates. At the endpoint $t=1$, use (6.6) directly: the exponent is $-\log[s+(1-s)/D]$. The internal-parameter tail proof is not being asserted unchanged at that endpoint.


# 9. Independent repetitions of an arbitrary correlated block

## 9.1. Fixed-block setting

Let a fixed finite physical coordinate set have carrier dimensions $d_i \ge  2$. For source and target erasure-mask laws $p,q$, delete zero-probability source and target masks and write

$$
X=\operatorname{supp}p,\qquad Y=\operatorname{supp}q,
\qquad a=|X|\ge1,\quad b=|Y|\ge1.
$$

Rows with zero source mass vanish. A target mask with zero target probability contributes no overlap; any mass assigned to it can be moved to a positive-target-probability column without decreasing the objective. Restricting the optimization to the displayed supports therefore loses nothing. Thus $p_x,q_y$ are strictly positive on their displayed finite alphabets. These are arbitrary correlated laws within one physical block; they are not assumed exchangeable, independent across physical coordinates, or equal in support. Put

$$
c_{xy}=d_{y\setminus x}^{-2}\in(0,1],\qquad
\ell_{xy}=-\log c_{xy}=2\sum_{i\in y\setminus x}\log d_i.
$$

For $n \ge  1$, the source and target are the product channels
$\mathcal N_p^{\otimes n}$ and $\mathcal N_q^{\otimes n}$ on the same entire unknown block input. The postprocessor is an arbitrary single CPTP channel on all $n$ source outputs; there is no encoder. Define

$$
\delta_n=\inf_{\mathcal D\mathrm{\ CPTP}}
\tfrac12\|\mathcal N_q^{\otimes n}-\mathcal D\circ
\mathcal N_p^{\otimes n}\|_\diamond,
\qquad A_n=1-\delta_n.
\tag{T1}
$$

The one-block theorem in Section 3, applied to the union of these $n$ physical blocks, is valid because the masks are still input independent and fully flagged. It gives

$$
A_n=\max_{w\ge0:\ \sum_{y^n}w_{x^ny^n}=p^{\otimes n}(x^n)}
\sum_{y^n}\min\left\{q^{\otimes n}(y^n),
\sum_{x^n}\prod_{k=1}^n c_{x_ky_k}\,w_{x^ny^n}\right\}.
\tag{T2}
$$

Importantly, no target marginal constraint is imposed on $w$. The source and target distributions are independent repetitions across the displayed blocks, not arbitrary correlated processes across repetitions. The full reference-assisted diamond norm is retained.

## 9.2. Exact compression by joint types

Let $\mathcal T_n(X)$ and $\mathcal T_n(Y)$ be the sets of probability vectors with coordinates integer multiples of $1/n$. Let $\mathcal T_n(X\times Y)$ be their joint-type analogue. For a joint type $R$, write $r=R_X$, $s=R_Y$ and

$$
L(R)=\sum_{x,y}R_{xy}\ell_{xy}.
$$

Let $M_n(r)$ and $N_n(s)$ denote the total probabilities, under $p^{\otimes n}$ and $q^{\otimes n}$, of source type $r$ and target type $s$, respectively.

**Theorem A (exact joint-type LP).** For every positive integer $n$,

$$
A_n=\max_{\substack{v_R\ge0\\
\sum_{R:R_X=r}v_R=M_n(r)\ \forall r}}
\sum_{s\in T_n(Y)}\min\left\{
N_n(s),\ \sum_{R:R_Y=s}e^{-nL(R)}v_R\right\}.
\tag{T3}
$$

The maximum is attained. It is a linear program after the usual auxiliary variables for the displayed minima. For a fixed physical block, its number of variables is polynomial in $n$: there are at most $(n+1)^{ab}$ joint types and at most $(n+1)^b$ target-type auxiliary variables. When the fixed laws and dimensions are rational/integer, respectively, its coefficients are exact rational numbers with bit length growing at most linearly in $n$ apart from the explicit combinatorial factors. This is polynomial scaling in the repetition count for a *fixed* block alphabet; it is not a polynomial bound in the number of coordinates inside that block.

**Proof.** Permute the $n$ blocks simultaneously in a source sequence and target sequence. Both product laws and the product overlap coefficient in (T2) are invariant. The objective in (T2) is concave in $w$, since each summand is the minimum of a constant and a linear function. Averaging any feasible $w$ over the finite permutation group therefore preserves feasibility and cannot reduce its objective.

Two pairs $(x^n,y^n)$ lie in the same permutation orbit exactly when they have the same joint type $R$. For a permutation-invariant $w$, let $v_R$ be its total mass on that orbit. A fixed source sequence of type $r$ receives the same total row mass as every other source sequence of that type. Hence the original row equalities are equivalent to $\sum_{R:R_X=r}v_R=M_n(r)$.

Conversely, any nonnegative $v_R$ satisfying those constraints defines a feasible symmetric allocation by spreading $v_R$ uniformly over the pair orbit of type $R$. Equivalently, for a source of type $r$, choose joint type $R$ with conditional probability $v_R/M_n(r)$ and then choose $y^n$ uniformly from the compatible conditional type class. Every compatible class is nonempty by the definition of a joint type. This is an input-independent random mask route, followed by the inherited keep/discard/maximally-mix quantum processor.

The product overlap factor is constant on the joint-type orbit and equals $\exp[-nL(R)]$. For every target sequence of type $s$, the resulting Bell overlap is the common value

$$
\frac{1}{|\mathcal T_s|}\sum_{R:R_Y=s}e^{-nL(R)}v_R,
$$

where $T_s$ is the target type class. The target probability at that sequence is $N_n(s)/|T_s|$. Summing their minimum over that class gives exactly the $s$ term in (T3). Thus every symmetric feasible allocation gives (T3), and every feasible (T3) is realized by an actual postprocessor. Compactness and continuity give attainment. QED.

## 9.3. Explicit finite-n exponential bounds

Use the conventions $0\log 0=0$ and

$$
D(r\|p)=\sum_x r_x\log(r_x/p_x),\qquad
D(s\|q)=\sum_y s_y\log(s_y/q_y).
$$

Both are continuous on the respective closed simplexes because the reference laws are strictly positive on the chosen supports. Define

$$
F(R)=\max\{D(R_Y\|q),\ D(R_X\|p)+L(R)\},
\qquad E_n=\min_{R\in T_n(X\times Y)}F(R).
\tag{T4}
$$

**Theorem B (finite-n sandwich).** For every $n \ge  1$,

$$
\boxed{(n+1)^{-\max(a,b)}e^{-nE_n}
\ \le A_n\ \le
\min\{1,(n+1)^{ab}e^{-nE_n}\}.}
\tag{T5}
$$

**Type-probability bounds used in the proof.** For each source type $r$,

$$
(n+1)^{-a}e^{-nD(r\|p)}\le M_n(r)\le e^{-nD(r\|p)},
\tag{T6}
$$

and the analogous statement with exponent $b$ holds for $N_n(s)$. To see this without importing an asymptotic theorem, multiply the probability of the same type under the law $r$ by $\exp[-nD(r\|p)]$. The type probability under $r$ is at most one. For its lower bound, successively factor a multinomial mass into at most $a-1$ binomial masses. At each nontrivial step the observed count is exactly the integer mean of that binomial distribution. A binomial mass at an integer mean is a mode, as is immediate from consecutive probability ratios, so it is at least the inverse of the number of possible counts, at least $1/(n+1)$. Zero remaining counts contribute a factor one. This even gives $(n+1)^{-(a-1)}$; the weaker exponent in (T6) suffices and treats all degenerate supports uniformly.

**Lower bound in (T5).** Pick a joint type $R$ attaining $E_n$. In (T3), assign the entire mass $M_n(r)$ of its source type $r$ to $R$; for every other source type, choose any compatible target type, for example the constant sequence on a fixed element of $Y$. This is feasible. The contribution at target type $s=R_Y$ is at least

$$
\min\{N_n(s),e^{-nL(R)}M_n(r)\}
\ge (n+1)^{-\max(a,b)}e^{-nF(R)},
$$

using (T6). Other contributions are nonnegative.

**Upper bound in (T5).** For any feasible allocation, $v_R \le  M_n(R_X)$. Also $\min(t,\sum_i u_i)\le\sum_i\min(t,u_i)$ for nonnegative numbers. Applying these two facts to (T3), followed by the upper bounds in (T6), gives

$$
\begin{aligned}
A_n
&\le\sum_R\min\{N_n(R_Y),e^{-nL(R)}M_n(R_X)\}\\
&\le\sum_R e^{-nF(R)}
\le |T_n(X\times Y)|e^{-nE_n}
\le(n+1)^{ab}e^{-nE_n}.
\end{aligned}
$$

The additional bound $A_n \le  1$ follows from its definition. QED.

## 9.4. The exact strong-converse exponent

**Theorem C (single-block variational exponent).** For all fixed laws $p,q$ as above, the limit exists and equals

$$
\boxed{\lim_{n\to\infty}-\frac1n\log(1-\delta_n)
=E(p,q):=
\min_{R\in\mathcal P(X\times Y)}
\max\{D(R_Y\|q),D(R_X\|p)+L(R)\}.}
\tag{T7}
$$

All boundary cases in which either law has zeros are handled by the support convention in Section 9.1; no full-support condition on the Boolean mask lattice is needed.

**Proof.** The displayed $F$ is continuous on the compact joint-probability simplex, so it attains a minimum $E$. Since the type distributions form a subset, $E_n \ge  E$. For a minimizing $R_*$, take integer joint counts by flooring $nR_*$ and distributing the remaining integer count over entries with nonzero fractional parts. Every coordinate changes by at most $1/n$, so the normalized joint counts converge to $R_*$. Thus $\limsup E_n\le F(R_*)=E$. Hence $E_n \to  E$.

Taking $-\log(\cdot)/n$ in (T5) gives

$$
E_n-ab\frac{\log(n+1)}n
\le-\frac1n\log A_n
\le E_n+\max(a,b)\frac{\log(n+1)}n.
$$

The result follows. Each $A_n$ is strictly positive because every overlap coefficient is positive and the support sets are nonempty; no logarithm of zero occurs. QED.

**Convex-program form.** The exponent is the optimum of a finite-dimensional convex program, with variables $R$ and $z$: minimize $z$, subject to $R$ being a probability table,
$D(R_Y\|q)\le z$, and $D(R_X\|p)+L(R)\le z$. This dimension depends only on the original block. Equivalently, if

$$
W_\ell(r,s)=\min_{R:R_X=r,R_Y=s}\sum_{x,y}R_{xy}\ell_{xy},
$$

then

$$
E(p,q)=\min_{r,s}\max\{D(s\|q),D(r\|p)+W_\ell(r,s)\}.
\tag{T8}
$$

This is an ordinary finite transport cost between *tilted* mask laws; its appearance is an asymptotic consequence of the physical overlap penalties, not a newly named general duality theorem.

## 9.5. Exact simulation versus exponentially complete failure

**Corollary D (known qualitative dichotomy, with the exact exponent).** Exactly one of the following occurs.

1. There is a coupling of $p,q$ supported on $y\subseteq x$. Then $\delta_n=0$ for every $n$ and $E=0$.
2. No such coupling exists. Then $E>0$,

   $$
   1-\delta_n=\exp[-nE+o(n)],
   $$

   and in particular

   $$
   \delta_n\ge1-(n+1)^{ab}e^{-nE}.
   \tag{T9}
   $$

**Proof.** Every term defining $F$ is nonnegative. If its attained minimum is zero, both divergences vanish: $R_X=p$, $R_Y=q$. In addition $L(R)=0$. Since $\ell_{xy}\ge0$, the support of $R$ lies on $\ell_{xy}=0$, which, because every $d_i\ge 2$, is exactly $y\subseteq x$. Conversely, a coupling supported there gives $F(R)=0$ and implements exact partial-trace simulation in one block, and its product gives exact simulation for every $n$. The inherited zero-error theorem identifies these equivalent conditions with one-block exact CPTP simulation. Compact attainment is essential for the strict inequality $E>0$ when there is no zero-cost coupling. Equation (T9) follows from (T5) and $E_n\ge E$. QED.

As noted in Section 1, qualitative exponential obstruction is already implied by [13]; the exact rate and finite bounds here follow from Theorems A–C. Consequently, keeping the entire unknown block input does not allow collective postprocessing to restore approximate simulation of a fixed incomparable pair in the repeated limit. This statement does not concern encoders, catalysts, preshared entanglement, arbitrary inter-block memory, or asymptotically changing laws $p_n,q_n$.

## 9.6. Exact boundary check: a single target mask

If $q$ is concentrated on a fixed target mask $y_0$, then

$$
A_n=\left(\sum_xp_xc_{x,y0}\right)^n,
\qquad E=-\log\sum_xp_xc_{x,y0}.
\tag{T10}
$$

For the exact equality, there is only one possible target sequence. Sending every source sequence to it yields total Bell overlap equal to the displayed product, and (T2) permits no larger value. For agreement with (T7), $s$ is fixed and $D(s\|q)=0$, so the variational problem reduces to $\min_r[D(r\|p)+\sum_xr_x\ell_{x,y_0}]$. With $Z=\sum_xp_xc_{x,y_0}$ and $r_x^*=p_xc_{x,y_0}/Z$, this objective equals $D(r\|r^*)-\log Z$, whose minimum is $-\log Z$. No internal-parameter large-deviation argument is being silently extended to this boundary.

# 10. A fixed local processor attains the unrestricted exponent

## 10.1. Product overlap for a subprobability reference

Let $q$ be a strictly positive probability vector on a finite alphabet $Y$, and let $r$ be a nonzero nonnegative vector of total mass at most one. Put $Y_+=\operatorname{supp}r$. Define $D(v\|r)=\sum_y v_y\log(v_y/r_y)$ for probability vectors supported on $Y_+$, with the usual zero-term convention. This is a divergence to a subprobability vector; it equals $D(v\|r/\sum_y r_y)-\log(\sum_y r_y)$ and is nonnegative.

**Lemma P1.** The overlap $O_n(q,r)=\sum_{y^n}\min\{q^{\otimes n}(y^n),r^{\otimes n}(y^n)\}$ satisfies

$$
\lim_{n\to\infty}-n^{-1}\log O_n(q,r)
=J(q,r):=\min_{v\in\mathcal P(Y_+)}
\max\{D(v\|q),D(v\|r)\}.
\tag{P1}
$$

**Proof.** Terms outside $Y_+^n$ vanish. For a type $v$ on $Y_+$, its total $q^{\otimes n}$ mass is its multinomial class cardinality times $\prod_y q_y^{nv_y}$, and analogously for $r$. Both are the mass of that type under $v^{\otimes n}$, multiplied respectively by $\exp[-nD(v\|q)]$ and $\exp[-nD(v\|r)]$. The common type mass under $v^{\otimes n}$ lies between $(n+1)^{-|Y_+|}$ and 1. Thus the overlap contributed by this type has those same prefactors around $\exp[-n\max\{D(v\|q),D(v\|r)\}]$. Sum over at most $(n+1)^{|Y_+|}$ types and use one minimizing type for the lower bound. Continuity on the closed simplex on $Y_+$ and rounding a minimizing probability vector to types prove (P1), exactly as in Section 9. No full support for $r$ and no ambiguous $0^0$ endpoint of a Chernoff affinity is required. This is the usual classical type proof, extended only by the explicit subprobability normalization.

## 10.2. One fixed single-block router achieves the global exponent

Use $X,Y,p,q,c,\ell$ and $E$ from Theorem C. For a stochastic matrix $W(y\mid x)$, form the actual one-block keep/discard/maximally-mix channel $\mathcal D_W$. Its ideal target-sector Choi masses are

$$
r_W(y)=\sum_xp_xc_{xy}W(y|x),\qquad
0<\sum_yr_W(y)\le1.
\tag{P2}
$$

Its tensor power has ideal masses $r_W^{\otimes n}$. The common product teleportation processor in the inherited exact finite theorem therefore gives the exact identity

$$
1-\tfrac12\|\mathcal N_q^{\otimes n}
-\mathcal D_W^{\otimes n}\mathcal N_p^{\otimes n}\|_\diamond
=O_n(q,r_W).
\tag{P3}
$$

**Theorem P2.** There exists a single $W_*$, independent of $n$, for which the limit in (P3) has exponent $E(p,q)$, the optimum over all joint CPTP processors. Consequently

$$
E(p,q)=\min_WJ(q,r_W).
\tag{P4}
$$

**Proof.** Let $R_*$ attain the compact joint-probability variational minimum and write $u=R_{*,X},\ v=R_{*,Y}$. When $u_x>0$ set $W_*(y\mid x)=R_*(x,y)/u_x$; for zero rows choose any stochastic vector. Define $K_{xy}=p_xc_{xy}W_*(y\mid x)$. On every positive entry of $R_*$, $K$ is positive, and

$$
D(R_*\|K)=D(u\|p)+\sum_{xy}R_*(x,y)\ell_{xy}.
\tag{P5}
$$

Here $K$ may have mass below one, so the divergence uses the same explicit convention as P1. The log-sum inequality, applied separately in each target column, gives

$$
D(v\|r_{W_*})\le D(R_*\|K).
\tag{P6}
$$

The support of $v$ is contained in the support of $r_{W_*}$. Evaluating (P1) at $v$ proves $J(q,r_{W_*})\le E$. Conversely every $\mathcal D_W^{\otimes n}$ is one of the joint CPTP competitors, so $O_n(q,r_W)\le A_n$; taking the established limits yields $J(q,r_W)\ge E$. This proves equality and the stated minimum. The argument does not claim $W_*$ minimizes one-block diamond error. It depends on $p,q$ and dimensions through $R_*$, whereas the Dirichlet mixture in Section 11 is universal but uses shared randomness.

The optimum exponent is therefore unchanged if processors are restricted to a tensor power of one fixed local channel, to arbitrary products, or to local operations with shared randomness (LOSR): all these classes lie between this attaining strategy and the unrestricted class. This equality concerns only the exponential rate of 1 minus normalized error. It does not assert equality at finite $n$, and it does not interpret that complement as a heralded transmission probability.

# 11. A universal local mixture and its finite-length ratio

Here $A=1-\delta$ is the **complement of normalized diamond error**, equivalently the capped Bell-overlap objective in the exact LP. It is not a heralded quantum-transmission success probability. This distinction applies to every ratio and exponent below.

## 11.1. The processor

Fix finite allowed source and target mask alphabets $X,Y$, of sizes $a,b$. They may be supersets of the actual supports; in particular both can be the full Boolean mask lattice, so the construction need not know either law or its support. Draw a stochastic matrix $W(y|x)$ by taking its rows independently and uniformly on the $(b-1)$-simplex, that is, with Dirichlet parameters all equal to one. Share this random matrix among the $n$ block processors. In each block, upon observing source mask $x$, privately sample target mask $y$ according to the corresponding row of $W$; keep the available target factors, discard the others, and replace missing target factors by maximally mixed states.

For a fixed $W$, write this one-block channel as $\mathcal D_W$. The universal $n$-block processor is

$$
\mathcal D_{\mathrm{univ},n}=
\int \mathcal D_W^{\otimes n}\,\mathrm d\nu(W),
\tag{U1}
$$

with the independent uniform-simplex row law $\nu$. It uses local operations and shared randomness between repeated blocks; it requires **no communication or joint quantum operation between blocks**. The prior does not depend on $p,q$, the overlap costs, or $n$. Knowledge of the physical coordinate spaces is of course needed to execute the keep/discard/replacement operation.

Let $A_{\mathrm{univ},n}$ be one minus the normalized diamond error attained by (U1), against the desired target law. Define

$$
K(r)=\prod_{x\in X}\binom{nr_x+b-1}{b-1},\qquad
K_n(a,b)=\max_{r\in T_n(X)} K(r).
\tag{U2}
$$

## 11.2. Finite-n guarantee

**Theorem U (universal polynomial approximation in overlap).** For every finite-block source and target law, including zero masses on the allowed alphabets,

$$
\boxed{\frac{A_n}{K_n(a,b)}\le A_{\mathrm{univ},n}\le A_n,
\qquad K_n(a,b)\le(n+1)^{a(b-1)}.}
\tag{U3}
$$

Consequently the *same* target-law-independent shared-randomness processor has the exact optimal exponent in Theorem C in Section 9 for every fixed pair of laws. If the optimal exponent is zero, (U3) is only a polynomial-overlap guarantee; it does not imply that the universal processor's diamond error vanishes, or even remains bounded away from one.

**Proof.** For a fixed source sequence $x^n$, let $n_{xy}$ be the joint counts with a specified target sequence and $n_x=\sum_y n_{xy}$. The Dirichlet moment formula gives its conditional probability under (U1) as

$$
\int\prod_{k=1}^n W(y_k|x_k)\,\mathrm d\nu(W)
=\prod_x\frac{(b-1)!\prod_y n_{xy}!}{(n_x+b-1)!}.
\tag{U4}
$$

For completeness, this also follows from the usual independent Pólya urn for each source letter: after previous counts $m_{xy}$, select the next target letter, when source letter $x$ arrives, with probability $(m_{xy}+1)/(\sum_y m_{xy}+b)$. Multiplying these rational probabilities gives the right side of (U4). The uniform-simplex integral has the same value by successive integer beta integrals, so this classical-memory implementation and the no-communication shared-$W$ implementation produce exactly the same conditional law. The Pólya implementation is an optional equivalent algorithm; no-communication implementability follows from (U1), not from pretending that its global counters are local.

For the given $x^n$, the number of target sequences having a specified compatible joint table is $\prod_x[n_x!/\prod_y n_{xy}!]$. Multiplying (U4) by this count shows that **every compatible conditional joint type has probability exactly $1/K(r)$**, where $r$ is the source type. Therefore the universal type allocation is

$$
v_R^{\mathrm{univ}}=\frac{M_n(R_X)}{K(R_X)}.
\tag{U5}
$$

This formula also covers zero source-type masses, and no positivity assumption on the actual laws is used. Let $v_R^*$ be an optimal type allocation from the exact type LP. Its row constraint gives $v_R^* \le  M_n(R_X)$, hence

$$
v_R^{\mathrm{univ}}\ge \frac{v_R^*}{K_n(a,b)}.
$$

Every overlap coefficient is nonnegative. Thus the universal Bell overlap in every target type is at least $1/K_n$ of the optimal one. For $k\ge 1$, nonnegative $u,v$ satisfy $\min(u,v/k)\ge\min(u,v)/k$. Applying this separately to all target caps in the exact type LP proves the lower bound in (U3). The upper bound is optimality of $A_n$ over all CPTP processors. Finally, the binomial coefficient in (U2) counts $b$-component nonnegative integer compositions of $n_x$; the first $b-1$ entries determine the last and each has at most $n+1$ possibilities. Multiplying over $x$ gives the stated bound on $K_n$. QED.

The normalized diamond error for this explicit processor equals the capped Bell-overlap expression because it is precisely one of the random-routing, keep/discard/maximally-mix maps for which the inherited manuscript establishes a shared teleportation realization with the target. No Choi-to-diamond equality is assumed for arbitrary processors without that covariance argument.

## 11.3. Exact overhead and implementation

The exact overhead has a closed expression. Put $u=\lfloor n/a\rfloor$ and $v=n-au$. Then

$$
K_n(a,b)=
\binom{u+b-1}{b-1}^{a-v}
\binom{u+b}{b-1}^{v}.
\tag{U6}
$$

Indeed, the ratio between successive factors $B(k)=\binom{k+b-1}{b-1}$ is $B(k+1)/B(k)=(k+b)/(k+1)$, which is nonincreasing in $k$. If two source counts differ by at least two, moving one count from the larger to the smaller cannot decrease their factor product. Iteration makes all counts differ by at most one and yields (U6); the formula includes $b=1$, where every factor is one.

The optional Pólya realization needs $ab$ integer counters, or $O(ab\log(n+1))$ classical bits at time $n$, and rational sampling probabilities. It processes each repeated block separately in the quantum systems. This is an application of classical Dirichlet-mixture/type-class machinery to the quantum error objective. The same coarse polynomial domination is already given for all symmetric conditional laws by [18, Corollary 3], including signaling laws. The specific uniform-Dirichlet calculation below supplies an explicit realization and exact overhead; it does not establish a new de Finetti method.

The shared-randomness representation (U1) is a valid finite-dimensional CPTP mixture. It may be taken as the exact mathematical implementation of local operations and shared randomness. The Pólya version provides a finite, rational-probability sequential realization of the *same averaged channel*, but that optional implementation uses global classical counters. Neither interpretation is a heralded recovery algorithm.

## 11.4. Relation to the other continuation results

Theorem P2 selects one fixed router tailored to $p,q$ and the overlap costs. The universal processor instead fixes the shared prior for the whole mask alphabet and achieves a finite-n ratio simultaneously for every pair. These claims are compatible with a strict finite-n advantage of joint *classical* access to all flags over local operations with shared randomness: (U3) permits a polynomial factor in the complement of diamond error. There is no claim of uniform relative accuracy in the diamond error itself.

For laws varying with $n$, the finite-n inequality (U3) still holds on fixed alphabets, but one should state whatever exponent exists for that changing sequence separately. The exact variational formula in Section 9 was proved for fixed $p,q$; (U3) does not silently extend that formula to arbitrary memory processes.

# 12. An exact finite-block gap against the entire LOSR class

Consider two qubit carriers. In each carrier the source has survival $s=1/5$ and the target has survival $t=2/5$. Thus the full source is $\mathcal E_s\otimes\mathcal E_s$ and the target is $\mathcal E_t\otimes\mathcal E_t$. Define LOSR to be all convex mixtures of products $\mathcal D_1\otimes\mathcal D_2$, where each $\mathcal D_i$ is an arbitrary local CPTP map on its own source output, including its own erasure flag. Shared randomness is independent of the input and there is no communication or preshared entanglement between the processors.

**Theorem P3.** In normalized diamond distance,

$$
\delta_{\mathrm{joint}}=\frac{21}{100},\qquad
\delta_{\mathrm{LOSR}}=\frac{21}{80}.
\tag{P7}
$$

The LOSR value is already attained by one product $\mathcal D_1\otimes\mathcal D_2$ with different local channels. The joint optimum uses only global classical erasure flags and local keep/replace operations; no entangling quantum operation is necessary.

## 12.1. Complete local reduction

Dephase target flags and average each local processor over $U(2)$, conjugating its source surviving-qubit block and conjugating back its target surviving block. Source and target erasure channels are covariant under these conjugations. Convexity and unitary invariance of diamond distance make the average no worse. The operation preserves LOSR, and averaging the two local variables independently preserves a product term.

On a surviving source block the probability $\alpha$ of announcing a surviving target is independent of the quantum input by unitary invariance. Its normalized conditional qubit map has EPR overlap at most one, achieved by the identity. From an erased source block, an announced qubit is maximally mixed after averaging, with EPR overlap $\kappa=1/4$. Let $\beta$ be its announcement probability. If $e$ is the output-erasure mass and $g$ its ideal surviving EPR mass, then

$$
1-e=s\alpha+(1-s)\beta,\qquad
g\le s\alpha+\kappa(1-s)\beta.
\tag{P8}
$$

At each fixed $e$, the maximum $g$ is obtained by using surviving inputs first. Its graph is the two line segments joining

$$
v_0=(1,0),\quad v_1=(4/5,1/5),\quad v_2=(0,2/5).
\tag{P9}
$$

They are actual channels: always erase; preserve the source; always announce a qubit, preserving genuine survivors and replacing erased inputs. The averaged qubit Choi blocks are linear combinations of the Bell projector and its orthogonal complement. For a product or mixture, the ideal target-pattern masses $r_T$ are therefore the products or convex mixtures of the local $e,g$ components. All residual Choi weight is positive and orthogonal to the ideal target projectors. The product Weyl teleportation argument from the inherited theorem proves exactly that the normalized error is $1-\sum_T\min\{q_T,r_T\}$.

Increasing $g$ with $e$ fixed only increases these ideal pattern masses, so it cannot reduce the overlap objective. Each maximal local pair in (P9) is a convex combination of the adjacent vertices; expanding products shows that optimization over **all** LOSR CPTP maps is exactly optimization over the convex hull of the nine vectors $v_i\otimes v_j$. This establishes the full-class reduction, rather than testing a selected family without a converse.

## 12.2. Exact LOSR upper certificate and attainment

Order target patterns as $00,01,10,11$, where 1 denotes survival. Then

$$
q=(9/25,6/25,6/25,4/25).
$$

For $\mu=(1/16,1,1,1)$, direct multiplication gives $\mu\cdot(v_i\otimes v_j)\le2/5$ for all nine vertices. Their $3\times3$ table is

$$
\begin{pmatrix}
1/16&1/4&2/5\\
1/4&2/5&2/5\\
2/5&2/5&4/25
\end{pmatrix}.
\tag{P10}
$$

For $z_T=\min\{q_T,r_T\}$, use $z_{00}\le q_{00}$ and $\mu\ge0$ to obtain

$$
\sum_Tz_T
\le\frac{15}{16}q_{00}+\mu\cdot r
\le\frac{15}{16}\frac9{25}+\frac25
=\frac{59}{80}.
\tag{P11}
$$

The product $v_1\otimes[(9/16)v_1+(7/16)v_2]$ attains this bound. Its ideal masses are

$$
r=(9/25,23/100,9/100,23/400),
$$

all at most their target masses, and their sum is 59/80. Hence the LOSR error is 21/80. Symmetrizing the two sites with shared randomness preserves the same value but is unnecessary for attainment.

## 12.3. Exact joint upper certificate and attainment

The inherited count formula at $n=2$ gives candidate errors

$$
(t-s)(1-\kappa)(2-s-t)=21/100,
\quad
(t-s)(1-\kappa)[2\kappa+(1-\kappa)(s+t)]=57/400,
$$

so the larger is 21/100. An independent direct primal and dual certificate is useful. Use the target-pattern dual $w=(1/4,1,1,1)$. Its target expectation is 73/100. Its source weighted maximum is

$$
\tfrac{16}{25}\tfrac14+\tfrac9{25}=\tfrac{13}{25}.
$$

Their difference is 21/100. For attainment, preserve every nonempty source mask. On the empty source mask, output empty with conditional probability 9/16 and output either singleton with probability 7/32 each, filling its qubit with the maximally mixed state. The target ideal masses are

$$
r=(9/25,39/200,39/200,1/25),
$$

all below or equal to $q$ and of total 79/100. Thus the two CPTP bounds agree exactly. This completes (P7).

The example closes the inherited comparison gap for this new parameter pair: it optimizes the whole product and shared-randomness classes. It does not retroactively change the inherited $s=1/5,\ t=4/5$ example, whose specified product baseline had never been the product optimum. Neither example establishes an advantage from entangling quantum processing.

# 13. Quantitative order deficit and two boundary scales

Assume the physical coordinate set is nonempty. If it is empty, the only mask law gives $E=h=0$ and the statements involving $d_{\min}$ are unnecessary. For any $p,q$ on the full mask lattice, let

$$
h=\max_{U\ \mathrm{upward\ closed}}[q(U)-p(U)]\in[0,1],
\qquad \ell_{\min}=2\log d_{\min}>0.
\tag{P12}
$$

**Proposition P4.** The exact exponent satisfies

$$
h\le\sqrt{2E}+E/\ell_{\min},\qquad
E\ge\frac{\ell_{\min}^2}{2}
\left(\sqrt{1+2h/\ell_{\min}}-1\right)^2.
\tag{P13}
$$

**Proof.** For any joint distribution $R$ with marginals $u,v$, put $e=R\{(x,y):y\nsubseteq x\}$. For every upward $U$, $v(U)-u(U)\le e$: when $y$ lies in $U$ and $x$ does not, inclusion must fail. Thus $h\le\operatorname{TV}(q,v)+\operatorname{TV}(u,p)+e$. Pinsker's inequality in natural-log normalization bounds each TV by the square root of its corresponding KL divergence divided by two. If $M=\max\{D(v\|q),D(u\|p)+L(R)\}$, both divergences are $\le M$ and $L(R)\ge\ell_{\min}e$, so $h\le\sqrt{2M}+M/\ell_{\min}$. Evaluate at a minimizer and solve the increasing quadratic in $\sqrt E$. QED.

This lower bound has leading term $h^2/2$ as $h$ tends to zero, and that constant cannot be improved uniformly. Indeed, in the inherited one-carrier formula take $s=(1-h)/2$, $t=(1+h)/2$, $D=d^2$. For $0\le h\le(D-1)/(D+1)$, the classical testing crossing 1/2 is at most $\theta_s$, so Section 8.1 gives

$$
E=-\tfrac12\log(1-h^2)=h^2/2+O(h^4).
\tag{P14}
$$

There is no universal $O(h^2)$ upper bound. If the target always retains the carrier and the source retains it with probability $1-h$, the singleton-target formula gives

$$
E=-\log[1-(1-d^{-2})h]=(1-d^{-2})h+O(h^2).
\tag{P15}
$$

These examples retain their exact supports and should not be described as one universal local limit theorem. P13 is an elementary consequence of the exact exponent plus Pinsker; P14 and P15 use inherited scalar results. They are quantitative calibration and scope checks, not a new general information-geometric method or an independent quantum-capacity breakthrough.


# 14. Interpretation, verification scope, and limitations

The exponential and finite-length conclusions answer different questions. Theorem P2 gives a single local channel whose tensor powers attain the unrestricted asymptotic rate of $1-\delta_n$. Theorem P3 gives a strict finite-length gap even against all local operations with shared randomness; its unrestricted attaining map uses joint classical information about the flags. It is not an entangling-gate advantage. Theorem U gives a uniform polynomial ratio for the error complement, not a relative-error approximation to $\delta_n$ and not vanishing error when $E=0$.

The capped-overlap expression is particular to the receiver-only task and to the common teleportation realization used in Section 3. Arbitrary input-dependent CPTP maps are included through the full converse; equality of diamond distance and a Choi test is not asserted for arbitrary channels without that proof. The type compression does not impose target column marginals. Its polynomial complexity is in repetition count with the block alphabet fixed, which can itself be exponential in the number of physical coordinates. The variational formula assumes fixed laws and independent repeated blocks; it is not an exponent theorem for arbitrary memory channels or changing laws.

The reproduction package contains nine full-sequence/type-LP comparisons for three fixed two-coordinate laws at repetition counts one through three. Every compressed optimum additionally has a reconstructed exact rational primal and dual certificate. Separate exact arithmetic verifies the complete two-carrier LOSR and joint certificates, including the full nine-vertex dual table, and checks a shared-randomness attainment for the inherited $1/5$ to $4/5$ example. Full-sequence LP comparisons use floating-point optimization; compressed optimum and finite separation certificates use rational arithmetic. These checks are finite diagnostics and certificates, not substitutes for the general written proofs.

The results of these sections comprise: arbitrary-correlated-block exact repetition optimization, a tailored fixed local optimizer for its exponent, and a complete finite-length LOSR separation. Type methods, log-sum, covariance, conditional de Finetti domination, generalized fidelity tensorization, and the inherited scalar formulas retain their prior attribution. No unrestricted channel-repair problem, new quantum-capacity bound, general information-geometric principle, or exhaustive publication-priority claim is made.

# References

[1] A. Jenčová, *Comparison of quantum channels and statistical experiments*, arXiv:1512.07016 and arXiv:1601.06370 (2015--2016). [https://arxiv.org/abs/1601.06370](https://arxiv.org/abs/1601.06370).

[2] A. Jenčová, *A general theory of comparison of quantum channels (and beyond)*, IEEE Transactions on Information Theory **67**, 3945--3964 (2021). DOI: 10.1109/TIT.2021.3070120. [https://arxiv.org/abs/2002.04240](https://arxiv.org/abs/2002.04240).

[3] D. Sutter, V. B. Scholz, A. Winter, and R. Renner, *Approximate Degradable Quantum Channels*, IEEE Transactions on Information Theory **63**, 7832--7844 (2017). DOI: 10.1109/TIT.2017.2754268. [https://arxiv.org/html/1412.0980v3](https://arxiv.org/html/1412.0980v3). The later correction, DOI: 10.1109/TIT.2025.3646986, concerns a private-capacity bound for approximate antidegradability; no such bound is used here.

[4] F. Leditzky, D. Leung, and G. Smith, *Quantum and Private Capacities of Low-Noise Channels*, Physical Review Letters **120**, 160503 (2018). DOI: 10.1103/PhysRevLett.120.160503. [https://arxiv.org/html/1705.04335v3](https://arxiv.org/html/1705.04335v3).

[5] R. Lin / GoGoKo699, *Correlated-Erasure-Capacity*, public research repository, inspected in the inherited source record fixed commit `80e01317d45c7bb7538228cab5504939a157ad84`. README, `science/model.md`, and `references/related-work.md` inspected in the inherited source record. [https://github.com/GoGoKo699/Correlated-Erasure-Capacity/tree/80e01317d45c7bb7538228cab5504939a157ad84](https://github.com/GoGoKo699/Correlated-Erasure-Capacity/tree/80e01317d45c7bb7538228cab5504939a157ad84). This repository is an inherited prior research record, not external validation of the present manuscript.

[6] H. Sun and S. A. Jafar, *On the Capacity of Distributed Quantum Storage*, arXiv:2510.10568 (2025), especially the intersection-graph family. [https://arxiv.org/html/2510.10568v1](https://arxiv.org/html/2510.10568v1).

[7] I. Devetak, *The private classical capacity and quantum capacity of a quantum channel*, IEEE Transactions on Information Theory **51**, 44--55 (2005). DOI: 10.1109/TIT.2004.839515. [https://arxiv.org/abs/quant-ph/0304127](https://arxiv.org/abs/quant-ph/0304127).

[8] M. A. Alhejji, N. Lordi, O. Baraskar, A. Shlosberg, and E. Knill, *Constraints on recovering quantum information after erasure*, arXiv:2607.17319 (2026). [https://arxiv.org/abs/2607.17319](https://arxiv.org/abs/2607.17319). Original-author full-text transcription inspected in the inherited source record for the simulation discussion; the complete appendix was not audited.

[9] M. V. Churilov, *Maximal Classicalization of Finite-Group Quantum Reference-Frame Noise*, arXiv:2607.12968v2 (2026). [https://arxiv.org/abs/2607.12968](https://arxiv.org/abs/2607.12968). Abstract and original-author record inspected in the inherited source record; v2 full text unavailable in the inherited run and still not obtained in this continuation.

[10] R. G. Ahmed and G. Smith, *Distributed Monogamy of Entanglement limits Quantum Channel Simulation*, arXiv:2607.08591 (2026). [https://arxiv.org/abs/2607.08591](https://arxiv.org/abs/2607.08591). Original-author full-text transcription inspected in the inherited source record around Theorem 10; no claim of a complete audit of that paper.

[11] M. M. Wilde, *Finite-blocklength classical communication over the quantum erasure channel with and without classical feedback*, arXiv:2610.00440 (submitted 30 September 2026). [https://arxiv.org/abs/2610.00440](https://arxiv.org/abs/2610.00440). Original arXiv abstract inspected in the inherited source record; full text unavailable in the inherited run and still not obtained in this continuation.

[12] X. Wang, K. Fang, and M. Tomamichel, *On Converse Bounds for Classical Communication Over Quantum Channels*, IEEE Transactions on Information Theory **65**(7), 4609--4619 (2019). DOI: 10.1109/TIT.2019.2898656. [https://www.kunfang.info/pdfs/WFT19-TIT.pdf](https://www.kunfang.info/pdfs/WFT19-TIT.pdf). Published author PDF inspected in the inherited source record, particularly Section VI, Theorems 13 and 14.


[13] M. Berta and M. Tomamichel, *The Fidelity of Recovery is Multiplicative*, IEEE Transactions on Information Theory **62**(4), 1758–1763 (2016). DOI: 10.1109/TIT.2016.2527683. [https://arxiv.org/pdf/1502.07973](https://arxiv.org/pdf/1502.07973). Primary version v2 read, especially Eq. (6) and Proposition 2, Eq. (26).

[14] L. Yu and V. Y. F. Tan, *Asymptotic Coupling and Its Applications in Information Theory*, IEEE Transactions on Information Theory **65**(3), 1321–1344 (2019). DOI: 10.1109/TIT.2018.2857763. [https://arxiv.org/pdf/1712.06804](https://arxiv.org/pdf/1712.06804). Primary PDF read for classical overlap, coupling, and Chernoff comparisons.

[15] L. Yu, *Asymptotics for Strassen's Optimal Transport Problem*, Annales de l'Institut Henri Poincaré (B), Probabilités et Statistiques **59**(4), 1745–1777 (2023). DOI: 10.1214/22-AIHP1258. [https://arxiv.org/pdf/1912.02051](https://arxiv.org/pdf/1912.02051). Theorem 4 and its transport-constrained marginal-divergence exponent are a close methodological comparison, not an asserted exact equivalence to the present weighted objective.

[16] F. G. S. L. Brandão, A. W. Harrow, J. R. Lee, and Y. Peres, *Adversarial hypothesis testing and a quantum Stein's Lemma for restricted measurements*, IEEE Transactions on Information Theory **66**(8), 5037–5054 (2020). DOI: 10.1109/TIT.2020.2979704. [https://homes.cs.washington.edu/~jrl/papers/pdf/bhlp.pdf](https://homes.cs.washington.edu/~jrl/papers/pdf/bhlp.pdf). Author PDF read, especially Theorem 7 on adversarial Chernoff testing; the causal-adversary model is not identified with unrestricted offline routing.

[17] A. Oufkir, M. X. Cao, H.-C. Cheng, and M. Berta, *Exponents for Shared Randomness-Assisted Channel Simulation*, IEEE Transactions on Information Theory **72**(5), 2624–2640 (2026). [https://arxiv.org/pdf/2410.07051](https://arxiv.org/pdf/2410.07051). Primary arXiv v1 read, especially Theorems 18 and 23; journal metadata verified on an author's publication page. Resource model differs from receiver-only postprocessing of a fixed source channel; the final journal text was not read.

[18] R. Arnon-Friedman and R. Renner, *de Finetti reductions for correlations*, Journal of Mathematical Physics **56**(5), 052203 (2015). DOI: 10.1063/1.4921341. [https://arxiv.org/pdf/1308.0312](https://arxiv.org/pdf/1308.0312). Primary v2 read, especially Definition 2, Corollary 3, and Appendix B. The coarse polynomial conditional-law domination used in Section 11 is already present in this source.
