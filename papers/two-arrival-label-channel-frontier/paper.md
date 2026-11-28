# Identity information over many stopping stages: sharp overlap laws and experiment frontiers

## Abstract

We study how imperfect arrival identities affect optimal stopping. In a uniformly permuted independent family with one exceptional reward and heterogeneous Bernoulli regular rewards, we give an explicit optimal rule for every history and every binary identity experiment. The rule combines a normalized count posterior with the sum of the likelihood ratios of positive observations, including the current one. A sharp integral inequality for ultra-log-concave count posteriors yields a horizon-independent logarithmic information bound. Optimizing over every finite horizon, every heterogeneous parameter vector and every experiment with classification overlap d, the worst loss is asymptotic to d log(1/d). This differs from the linear overlap scale of the unrestricted two-reward problem. For repeated regular experiments we also identify the exact all-horizon leading coefficient, including its dependence on the Chernoff tilt. Further results give the sharp heterogeneous three-item constant, smooth instances below 0.825, exact two-reward experiment frontiers, a one-versus-two-location criterion, and repeated binary-symmetric-signal parity. The all-horizon theorems concern the stated exceptional-item family; no universal solution for arbitrary independent rewards is claimed.

## 1. Questions, models, and principal results

An optimal stopping algorithm may know all reward distributions while being unable to identify which distribution produced the current reward. Under random arrival, the past observations then carry information about which distributions remain. A noisy identity signal changes both the current decision and those future posteriors. The central question is how to quantify this information loss uniformly in the number of decisions.

We use two explicitly distinguished reward classes. In the unrestricted two-reward problem, X and Y are independent nonnegative integrable random variables of means 1 and b, with 0< b<1, arriving in uniform order. The benchmark is the smaller of the two optimal values when the fixed order is known in advance. At the first arrival the algorithm observes the reward and a conditionally independent binary experiment about its identity. The robust ratio is the infimum over all reward laws with these means.

For arbitrary n, the principal class consists of one exceptional item with mean one and values x and H>x, and n-1 independent regular items with values 0 and x and arbitrary success probabilities q_i. The exceptional item's low-value probability is beta=1-eta, and H=x+(1-x)/eta, with 0< x,eta<1. Every known-order online optimum and the expected pathwise maximum equal one. Each arriving item supplies a signal from P if it is exceptional and Q if it is regular. Signals are independent of rewards and conditionally independent across items. All statements about arbitrary horizons below apply to this class, with a separately identified exchangeable-count extension where specified.

The class itself is a natural information obstruction with a direct precedent in Ezra and Kantor [2]. Our purpose is its exact multistage analysis and sharp information extremality. The common positive value creates genuine ambiguity: rejecting it can discard the exceptional item, while accepting it can forfeit a later rare large reward. Heterogeneous q_i make the posterior depend on the complete count distribution.

### 1.1 Exact policies and a sharp posterior inequality

Let K count positive regular rewards, f_k=Pr(K=k), and g_k=f_k/binom(n-1,k). Suppose the observed history, including the current value x, contains r positive observations and z zeros, leaving m=n-r-z items. Let S be the sum of their likelihood ratios dP/dQ. Theorem M1 proves that acceptance is optimal exactly when

\[
\frac{g_{r-1}}{\sum_{\ell=0}^{m}\binom m\ell g_{r-1+\ell}}
\ge\frac{1-x}{1-x+\beta xS}.
\]

The decision set stays closed under later observations. This yields an exact finite expression for the optimal loss, including arbitrary measurable signal laws and one-sided revealing signals. A key distinction is that evidence from distinct arriving items adds, because there is only one exceptional identity. Multiple samples about the same item's identity first combine multiplicatively inside its likelihood ratio.

Theorem M3 supplies a more general mathematical tool. For a count law with log-concave r!f_r, independently place its K points uniformly in [0,1]. If R_t is the number already observed and pi_r(t)=Pr(K=r | R_t=r), then every nonnegative concave h with zero endpoints satisfies

\[
\int_0^1\mathbb E[(R_t+1)h(\pi_{R_t}(t))]dt
\le\int_0^1 h(u)\,\frac{du}{u},
\]

provided the right side is finite. The inequality is sharp among finite Poisson-binomial laws. Its proof uses a potential built from the integrated function h(u)/u and the monotonicity of the count posteriors. It applies to an entire class of concave penalties rather than a single numerical example.

### 1.2 Sharp information loss over every horizon

For E=(P,Q), write L=dP_ac/dQ and d=E_Q min(L,1) for the overlap, twice the optimal equal-prior classification error. Theorem M4 gives, uniformly over all horizons and heterogeneous q_i,

\[
1-A_n(E)\le(1-x)\mathbb E_Q\log\left(1+\frac{\beta x L}{1-x}\right).
\]

There is no multiplicative horizon factor. This bound follows by zero padding, the exact finite loss expression and the sharp posterior inequality.

Let \(\mathfrak L(d)\) be the supremum of the loss over the whole declared family and all experiments of overlap d. Theorem M6 establishes

\[
\mathfrak L(d)\sim d\log(1/d)\quad(d\downarrow0).
\]

The matching construction uses a two-output one-sided experiment and iid regular items. All witnesses have finitely many items and finite reward values. In the unrestricted two-reward problem the corresponding worst-experiment loss is exactly d/[2(1+sqrt(d))^2], asymptotic to d/2. The horizon therefore changes the sharp scale of the information penalty in a demonstrable way.

A complementary limit fixes an experiment and uses k conditionally independent observations of it at each arrival. Under two explicit density local-limit assumptions for its Chernoff tilt a in (0,1), Theorem M5 proves

\[
\sup_{n,x,\eta,q_1,\ldots,q_{n-1}}
\frac{1-A_n(E^k)}{d_k}
\longrightarrow
a^a(1-a)^{1-a}\operatorname B(a,2-a),
\qquad d_k=\int\min(dP^k,dQ^k).
\]

The upper bound is uniform over the entire displayed supremum. The lower bound fixes a sufficiently large finite witness before taking k to infinity. The coefficient equals pi/4 for a symmetric regular experiment and is unbounded as a tends to zero. These quantifiers are essential: the fixed-experiment limit and the worst-experiment overlap envelope are different theorems.

### 1.3 Exact anonymous and two-reward structure

Without identity signals, the multistage rule yields the sharp constant (709+73 sqrt(73))/1536 over the full heterogeneous three-item exceptional family. It also produces a rational finite instance with 500 items and value below 33/40. A common independent smoothing of the reward values preserves a strict bound below 33/40 for independent rewards with smooth densities. We do not claim that 33/40, the three-item family constant, or the numerically suggested Poisson minimum is the unrestricted anonymous stopping constant.

For two arbitrary reward laws, a two-resource optimization computes the exact frontier of every standard Borel experiment by a least concave majorant. Its sharp reward constructions use at most two conflict locations. For symmetric experiments, a one-variable likelihood transform gives an exact criterion for erasure-equivalent robust curves, a full one-location/two-location classification, and an explicit support transition. Repeated binary symmetric observations obey an exact parity law: an added even observation leaves equal-prior classification error unchanged while strictly improving every nondegenerate robust stopping curve. Regular repeated experiments instead have a uniform whole-mean-curve limit with an explicit optimized coefficient. These results have separate proofs and apply to two reward arrivals.

## 2. Relation to primary literature

Identity-blind online selection is studied directly by Ezra, Feldman and Tang [1]. They obtain a tight one-half ratio in an arbitrary-order, per-order online comparison. Their order quantifiers differ from a uniformly random arrival payoff divided by the worst known-order value. Their constant and the constants here are therefore not improvements of one common competitive ratio.

Ezra and Kantor [2] study identity-truthful selection: the current identity is disclosed only after its accept-or-reject decision. Section 4 already uses regular Bernoulli boxes and one large box whose expected reward is the optimum for every known order. Section 5 also gives a two-item uniform-order example where knowing that optimum scalar does not recover its value with hidden current identity. These precedents rule out a priority claim for either the basic construction or the qualitative scalar-information failure. Our arbitrary-length process keeps identities hidden throughout and supplies exact all-history policies, a sharp posterior inequality and sharp all-horizon information laws.

The order-competitive literature [3,4,13] compares to an online optimum with a known arrival order. The target-based argument in Chen, Sun and Tang [4] requires the current identity to be visible. Dütting and coauthors [5] approximate the online optimum in a prophet-secretary model whose dynamic program tracks the remaining identified variables. These are useful comparisons for the role of observations; they do not solve the hidden-identity posterior process analyzed here. Prophet-secretary guarantees against the expected maximum [6] use a different benchmark in general. In our exceptional family the benchmarks happen to coincide because the exceptional item dominates pathwise; this equality is proved from the family definition, not assumed across other models.

Blackwell's experiment comparison [7] supplies the classical garbling and Bayes-risk framework. We distinguish equality of robust stopping frontiers from equality of all decision values. Mu, Pomatto, Strack and Tamuz [8] characterize eventual all-decision Blackwell dominance under their stated regularity and genericity conditions through Rényi comparisons. That theorem has broader decision-problem quantifiers. Our operational functions concern specified stopping classes, with exact extremal values and horizon dependence.

The Chernoff exponent and sharp Bayesian large-sample methodology are classical inputs [9,10]. Moscarini and Smith [10] already derive decision-dependent prefactors, square-root sample factors and log-log corrections to sample demand. The claimed asymptotic additions here are the uniform optimization over reward laws or over every stopping horizon, the exact extremal coefficients, and the distinction between regular and lattice experiments. Theorem M6 does not use the density local-limit assumptions at all.

Thinning, ultra-log-concavity and Poisson extremality also have an established theory. Johnson [12, Definition 2.3 and Theorem 2.5] proves the maximum-entropy property of the Poisson law at fixed mean within an ultra-log-concave class and uses a thinning-based semigroup. Chen and Wang [11, Section 4.3 and Theorem 4.9] study the posterior flow arising from binomial thinning and give a dissipation identity for the conditional Phi-entropy of a fixed terminal function. Theorem M3 uses this posterior construction for the moving event K=R_t, with weight R_t+1, and gives a sharp integrated bound for every concave h satisfying its stated hypotheses. These works supply the methodological context; the claim for M3 is confined to its displayed weighted inequality and sharpness.

The proofs use standard finite Bellman induction, Newton inequalities, Bayes risk, beta integrals and likelihood change of measure. These methods are classical. All conclusions concern the explicit observation models and reward-law classes above; they are not asserted as a resolution of other formulations of identity-blind stopping.

## 3. Organization and notation

Part I contains the main multistage signal theorems M1–M6 and their full proofs. Part II develops the exact two-reward resource theory, the fixed-overlap range and the general-experiment concave-majorant formula. Part III treats symmetric experiments and finite-sample parity. Part IV proves the regular repeated-experiment asymptotics used in M5 and verifies an asymmetric exponential example. Part V gives the anonymous heterogeneous theory, sharp three-item analysis, finite and smooth examples, and Poisson formulas.

Numbering of ordinary sections and equations is local to each named part; labels M and H identify the multistage theorems unambiguously. In Part I, beta is the low-reward probability and a is the Chernoff tilt. In other parts local notation is restated. The ordinary item law is always distinguished from the exceptional-item law when the orientation matters.

The supplementary computations use exact rational arithmetic for finite witnesses and independent complete-history enumeration for small instances. Numerical linear programs and continuous quadrature are diagnostics, not substitutes for the universal proofs. Exploratory numerical minima are explicitly separated from proved extrema.

### 3.1 Principal notation

The following table records the principal symbols and their local scope. In particular, the jackpot probability in Part V is denoted by delta, whereas overlap elsewhere may use the same letter.

| Scope | Symbols | Meaning |
| --- | --- | --- |
| Parts I and V | \(n=N+1\), \(x\), \(H\) | Number of arrivals, common positive reward, and exceptional high reward. |
| Part I | \(\eta\), \(\beta=1-\eta\) | Exceptional high- and low-reward probabilities; Part V instead uses \(\delta\) and \(\alpha=1-\delta\). |
| Parts I and V.A | \(K\), \(f_k\), \(g_k=f_k/\binom{N}{k}\) | Number of positive regular rewards, its distribution, and normalized count coefficients. |
| Parts I and V.A | \(r,z,m\) | Positive observations, zeros, and remaining items; a decision history includes the current positive observation. Part V.B states its different state convention explicitly. |
| Part I | \(E=(\gamma_1,\gamma_0)\), \(L\), \(S\) | Exceptional and regular signal laws, the absolutely continuous likelihood ratio, and its sum over observed positive rewards. |
| Theorem M3 | \(R_t\), \(\pi_r(t)\) | Number of regular points observed by continuous time \(t\), and posterior probability that none remain given \(R_t=r\). |
| Parts II–IV | \(b\), \(R_b(E)\), \(c_E(u,v)\) | Lower reward mean, worst-law stopping ratio, and homogeneous binary Bayes risk. |
| Repeated experiments | \(k\), \(a\) or \(\alpha\), \(C\), \(\sigma^2\) | Samples per identity, Chernoff tilt, Chernoff information, and variance under the tilted law; the tilt is \(a\) in Part I and \(\alpha\) in Part IV. |

### 3.2 Proof roadmap

The multistage argument begins with the exact posterior and a stopping set closed under subsequent observations (M1). Subtracting the next-positive policy from the Bellman recursion then gives the finite loss identity (M2). The integrated posterior inequality (M3), applied after adding deterministic zeros, converts that identity into the logarithmic information bound (M4). Regular likelihood asymptotics and finite rare-signal constructions establish the sharp repeated-experiment coefficient (M5); a one-sided experiment gives the matching worst-overlap scale (M6). Each sharpness argument is realized by a sequence of finite instances.

The two-reward argument uses a separate reduction: opposing known-identity decisions yield a Bayes conflict cost subject to two resource constraints. The resulting dual and concave-majorant formulas determine the experiment frontier. Symmetry yields the support criterion and the exact parity law, while a uniform likelihood convolution gives the regular repeated-experiment limit. Part V supplies the anonymous policies, exact finite examples and Poisson approximation used to describe the underlying reward family.

## Part I. Identity experiments across all stopping horizons

### 1. Model and the exact all-history rule

There are n=N+1 independent rewards. The exceptional reward equals x with probability beta=1-eta and H=x+(1-x)/eta with probability eta, where 0< x,eta<1. Regular reward i is x times an independent Bernoulli(q_i), with 0< q_i<1. A uniform random permutation determines arrival order. The observer sees numerical rewards and, at each arrival, a signal drawn from gamma_1 for the exceptional item and gamma_0 for every regular item. Signals are independent of rewards and of one another conditional on item identities. Identities themselves are not disclosed. At most one reward can be selected. Write A_n(E;x,q,beta) for the optimal value, where E=(gamma_1,gamma_0).

The expected pathwise maximum and every known-order online optimum are exactly one: the exceptional item is at least x, dominates all regular items, and has mean one. Thus 1-A_n is precisely the loss from the observation restriction in this family.

Let K be the number of positive regular rewards, f_k=Pr(K=k), and g_k=f_k/binom(N,k). Newton's inequalities give log-concavity of g. Write gamma_1=L gamma_0+gamma_1^sing for the Lebesgue decomposition. A signal in the singular component reveals the exceptional item and should be accepted at reward x; H is always accepted. A zero reward is always regular, so its signal has no further identity information and can be discarded.

For a history without H or an exceptional-revealing signal, let r be the number of observations equal to x, z the number of zeros, and S the sum of the r likelihood ratios L of the positive observations. Importantly, evidence from distinct arrivals adds: only one of those arrivals can have been exceptional. If each arrival supplies repeated observations of its own identity, their likelihood ratios multiply within that arrival before entering this sum.

**Theorem M1 (heterogeneous multistage experiment rule).** Including the current observation x, put m=n-r-z and

\[
 \pi_0(r,z)=\frac{g_{r-1}}{\sum_{\ell=0}^{m}\binom m\ell g_{r-1+\ell}}.
 \tag{M1}
\]

Accept the current x if and only if

\[
 \pi_0(r,z)\ge\frac{1-x}{1-x+\beta x S}.
 \tag{M2}
\]

Together with accepting H or an exceptional-revealing signal, and rejecting zero, this is globally optimal at every reachable history. Either action is optimal at equality. The theorem holds for every horizon, every heterogeneous Bernoulli vector and every binary experiment on a standard Borel signal space. The same rule applies to a separately stated exchangeable regular binary vector with a positive ultra-log-concave count law; that extension does not assert regular-reward independence.

**Proof.** Use the prescribed-word likelihood

\[
 a(r,z)=\mathbb E[(K)_r(N-K)_z]/(N)_{r+z}.
\]

Relative to the product gamma_0 law for positive signals, the unnormalized probability of the entire ordered history is

\[
 w(r,z,S)=\frac{m a(r,z)+\beta S a(r-1,z)}n. \tag{M3}
\]

If the exceptional item is still ahead, all past positive signals have law gamma_0. If it is at one of the r past positive positions, its likelihood ratio replaces the corresponding factor, and summing those mutually exclusive possibilities gives S. The conditional history therefore has no omitted dependence on the arrangement of zeros or on the individual signals beyond S.

Compare acceptance with waiting for the next positive reward and accepting it. Conditional on K and on the exceptional item still being ahead, its probability of being the next positive is 1/(K-r+1), and its excess mean above x is 1-x. If it is in the past, acceptance loses x precisely when there are no regular positives left. The sign of continuation minus acceptance is consequently the sign of

\[
 (1-x)\sum_{k\ge r} f_k(k)_{r-1}(N-k)_z
 -\beta x S f_{r-1}(r-1)!(N-r+1)_z.
 \tag{M4}
\]

The binomial coefficient identity in Theorem H1 turns this into the sign of (1-x)(1-pi_0)-beta x S pi_0. This proves the one-step comparison (M2), including singular-output signals by immediate identification.

After a zero, pi_0 does not decrease. After another positive, log-concavity of g again makes pi_0 nondecreasing; meanwhile S increases by a nonnegative likelihood ratio. Thus the set (M2) is closed under every future non-revealing observation. Finite backward induction upgrades the comparison with the next-positive policy to global optimality exactly as in H1: outside the set that policy already beats acceptance; inside the set all future positive states accept, so that policy is optimal continuation. Standard Borel measurability follows from measurable likelihood ratios and the finite number of stages. QED.

For iid regular Bernoulli(q), with p=1-q, pi_0=p^m and the rule is

\[
 p^m\ge(1-x)/(1-x+\beta x S). \tag{M5}
\]

This is an explicit boundary, not merely a posterior Bellman recursion. Perfect identity revelation gives value one; the uninformative experiment L=1 recovers both earlier anonymous rules.

### 2. A finite exact loss formula for arbitrary experiments

For 0<=t<=N and 0<=r<=t define

\[
 w_{tr}=\Pr(R_t=r)
  =\sum_k f_k\frac{\binom kr\binom{N-k}{t-r}}{\binom Nt},
 \qquad d_{tr}=\frac{\binom tr}{\binom Nr}f_r,
 \tag{M6}
\]

where R_t counts positives among t uniformly sampled regular positions. Thus d_tr=Pr(R_t=r,K=r), and 0<=d_tr<=w_tr. Let L_1,L_2,... be iid under gamma_0 and S_j=L_1+...+L_j. Expectations in the next display refer only to these reference signal variables. They are a computation under the ordinary-item law, not an assertion that actual observed identities are independent.

**Theorem M2 (exact finite loss).**

\[
 1-A_n=\frac1n\sum_{t=0}^{N}\sum_{r=0}^{t}
 \mathbb E\min\{\beta x d_{tr}S_{r+1},
                    (1-x)(w_{tr}-d_{tr})\}.
 \tag{M7}
\]

Zero terms are read directly as zero; no division by a vanishing probability is necessary. In the iid case this simplifies to

\[
1-A_n=\frac1n\sum_{t=0}^{n-1}
 \mathbb E\min\{\beta x p^{n-t-1}S_{B_t+1},
                     (1-x)(1-p^{n-t-1})\},
\quad B_t\sim\operatorname{Bin}(t,q).
\tag{M8}
\]

Here B_t and the reference likelihood variables are independent.

**Proof.** Let F be the unnormalized optimal future value at a prescribed history, R its value from accepting the next positive, and D=F-R>=0. At a future positive signal L, the next-positive continuation advantage G satisfies exactly

\[
 nG=(1-x)a(r,z)-[1-x+\beta x(S+L)]g_r.
\]

This is (M4) before the current positive is added, including all normalization factors. If G<=0, closure in M1 implies that D at the positive successor is zero. If G>0, that successor has D>=0. Consequently the Bellman maximum satisfies the exact identity

\[
 [G+D_{\rm positive}]_+=G_++D_{\rm positive}.
\]

The singular revealing branch is accepted by both policies and cancels from their difference. The zero successor contributes D unchanged. Iterating this linear excess recursion gives a Pascal sum over all binary histories and independent gamma_0 signals. It yields

\[
A_n=x+(1-x)\mathbb E\frac1{K+1}
 +\frac1n\sum_{t,r}\mathbb E[
 (1-x)w_{tr}-(1-x+\beta xS_{r+1})d_{tr}]_+.
\tag{M9}
\]

The initial next-positive value is x+(1-x)E[1/(K+1)] because the exceptional item is uniformly ranked among the K+1 positives. Further,

\[
\sum_{r}w_{tr}=1,\qquad
\sum_{t,r}d_{tr}=n\mathbb E\frac1{K+1},
\]

the second identity following from sum_{t=r}^N binom(t,r)=binom(N+1,r+1). Subtract (M9) from one and use c-(c-y)_+=min(c,y). This proves (M7). Under iid Bernoulli rewards, d_tr=w_tr p^{N-t} and R_t is binomial, giving (M8). All operations involve finite sums and nonnegative integrals bounded by one; continuous or singular signal laws cause no limiting problem. QED.

### 3. A sharp inequality for count posteriors

The following result is independent of the stopping objective. It is the device that controls all horizons simultaneously.

Let f be a probability law on {0,...,N}, initially with f_0,...,f_N all strictly positive, for which a_r=r!f_r is log-concave. Every Poisson-binomial count law satisfies this condition: a_r=(N)_r g_r, and both successive-factor ratios decrease. Boundary laws are taken as limits without internal support gaps. Define the probability generating polynomial F(s)=sum f_k s^k and

\[
 G_r(t)=F^{(r)}(1-t)/r!,\quad
 W_r(t)=t^rG_r(t),\quad
 D_r(t)=t^rf_r,\quad
 \pi_r(t)=f_r/G_r(t).
 \tag{M10}
\]

If conditional on K, its K points are iid uniform times in [0,1], then W_r(t)=Pr(R_t=r) and pi_r(t)=Pr(K=r|R_t=r). Log-concavity of a_r gives pi_{r+1}(t)>=pi_r(t): expand G_r/f_r as sum_{ell>=0}(a_{r+ell}/a_r)(1-t)^ell/ell! and compare ratios termwise.

**Theorem M3 (sharp integrated posterior inequality).** For every nonnegative concave h on [0,1] with h(0)=h(1)=0 and integral_0^1 h(u)/u du finite,

\[
 \int_0^1\sum_{r=0}^N(r+1)W_r(t)h(\pi_r(t))\,dt
 \le \int_0^1\frac{h(u)}u\,du. \tag{M11}
\]

The constant one is sharp even when the count law is required to be Poisson-binomial. The inequality extends to boundary probability vectors by lower semicontinuity and Fatou's lemma, as proved below.

The potential in the proof integrates h(u)/u so that differentiation along a posterior trajectory recovers h. Its factor tW_r(t) produces the weight r+1, while concavity and posterior monotonicity make the remaining terms nonnegative. The initial potential is zero and the terminal potential is the right side of (M11). This turns the derivative comparison into a bound independent of the count support size.

**Proof.** Put J(u)=integral_0^u h(v)/v dv and D(u)=J(u)-h(u). Concavity and h(0)=0 imply h(u)>=u h'(u) wherever the derivative exists. Hence D is nonnegative and nondecreasing, with D(0)=0. Piecewise smooth approximation, or absolute continuity on interior intervals followed by limits, justifies the same statements for arbitrary concave h.

Use the potential

\[
 V(t)=\sum_{r=0}^N t^{r+1}G_r(t)J(\pi_r(t)).
\]

Since G'_r=-(r+1)G_{r+1} and pi'_r=(r+1)pi_r G_{r+1}/G_r, differentiation and an index shift give

\[
 V'(t)=\sum_{r=0}^N W_r(t)
 [(r+1)J(\pi_r)-rJ(\pi_{r-1})+r h(\pi_{r-1})],
\]

where the r=0 term omits pi_{-1}. Subtracting the integrand of (M11) leaves

\[
 \sum_r W_r(t)[(r+1)D(\pi_r)-rD(\pi_{r-1})]\ge0,
\]

because pi_r>=pi_{r-1} and D is nonnegative and increasing. At t=0 the potential is zero, and at t=1 all pi_r=1 and sum G_r(1)=sum f_r=1, so V(1)=J(1). Integration proves the inequality.

For completeness, consider a boundary law with positive support {a,...,b} and no internal gaps. Write c_r=r!f_r. Keep these coefficients on {a,...,b}, extend them on the left by c_a epsilon^(a-r) and on the right by c_b epsilon^(r-b), and normalize the extended c_r/r! to sum to one. For sufficiently small positive epsilon, the successive coefficient ratios are nonincreasing: they are 1/epsilon on the left, the original nonincreasing ratios on the support, and epsilon on the right. Thus the resulting f^(epsilon) is strictly positive and ultra-log-concave, and converges coefficientwise to f; the same construction covers one-point support.

A finite concave h is continuous on (0,1); its nonnegativity and zero endpoint values make it lower semicontinuous on [0,1]. Where G_r(t)>0, coefficient convergence gives convergence of G_r, W_r and pi_r. Consequently the weighted term (r+1)W_r h(pi_r) is at most the lower limit of the corresponding terms for f^(epsilon). Where G_r(t)=0, define this weighted term to be zero, and assign the conditional probability on that null event arbitrarily; nonnegativity gives the same inequality. Fatou's lemma for the finite sum and time integral therefore yields

\[
 \int_0^1\sum_r(r+1)W_r(t)h(\pi_r(t))\,dt
 \le \liminf_{\epsilon\downarrow0}
 \int_0^1\sum_r(r+1)W_r^{(\epsilon)}(t)
       h(\pi_r^{(\epsilon)}(t))\,dt
 \le J(1).
\]

This proves the boundary extension with the full stated class of concave functions.

For sharpness, first approximate a Poisson(lambda) count law by Bin(M,lambda/M), then let lambda tend to infinity. For Poisson counts, pi_r(t)=exp[-lambda(1-t)] is independent of r and E(R_t+1)=1+lambda t. The left side becomes

\[
 \int_0^\lambda [1+(1-z)/\lambda]h(e^{-z})\,dz
 \longrightarrow\int_0^\infty h(e^{-z})\,dz=J(1).
\]

Dominated convergence applies for lambda>=1 since the factor lies in [0,2] and J(1)< infinity. The finite binomial approximation follows by coefficient convergence on bounded counts and a uniform weighted tail bound: for K_M~Bin(M,lambda/M), E K_M^2<=lambda+lambda^2, so E[(K_M+1)1{K_M>R}] tends to zero uniformly in M as R grows. Since R_t<=K_M and h is bounded, this controls the tail of the integrand. Thus sharpness is attained as a limit of finite independent Bernoulli vectors. QED.

### 4. An information bound independent of the stopping horizon

Define binary Bayes risk c_E(u,v)=E_{gamma_0} min(uL,v). Singular gamma_1 mass contributes zero to this risk. Define the logarithmic information penalty

\[
 \Psi_E(x,\beta)=(1-x)\mathbb E_{\gamma_0}
       \log\left(1+\frac{\beta x}{1-x}L\right).
 \tag{M12}
\]

**Theorem M4 (uniform multistage information bound).** For every experiment E, every finite horizon and every heterogeneous independent Bernoulli regular family,

\[
 0\le1-A_n(E;x,q,\beta)\le\Psi_E(x,\beta).
 \tag{M13}
\]

In particular, if c_E(u,v)<=B u^a v^{1-a} for all u,v>=0 and some 0< a<1, then

\[
1-A_n\le B(\beta x)^a(1-x)^{1-a}\operatorname B(a,2-a)
\le B a^a(1-a)^{1-a}\operatorname B(a,2-a).
\tag{M14}
\]

These bounds have no factor depending on n or on the Bernoulli parameters. The exact best power-envelope constant is at most one; the familiar Chernoff affinity integral p^a q^{1-a} is also a valid, possibly weaker, choice of B. The bound (M13) is not asserted to be sharp for every fixed experiment; its leading value becomes sharp in Theorem M5 below.

**Proof.** Add M deterministic zero rewards. An algorithm for the padded experiment can be simulated on the original experiment by privately generating a uniform interleaving of dummy zeros and independent ordinary signals for them. Its selected original reward has the same law. Hence padding can only decrease A. Its regular count law remains f, while its total number of regular positions increases to N+M.

Apply (M7) to the padded model. As M tends to infinity, with t/(N+M) approaching s, the hypergeometric weights tend to W_r(s), and d_tr tends to D_r(s) from (M10). This convergence is uniform over the grid: for each fixed k<=N the hypergeometric probability can be written as binom(k,r)(t)_r(N+M-t)_{k-r}/(N+M)_k, a fixed-degree falling-factorial expression whose rescaling converges uniformly to binom(k,r)s^r(1-s)^{k-r}. There are only N+1 nonzero count terms. The expression min(beta x d S,(1-x)(w-d)) is bounded and continuous in (w,d) after integration; this follows either by dominated convergence or its bound by (1-x)w and E L<=1. Therefore the finite Riemann sum converges, giving

\[
1-A_n\le\int_0^1\sum_r
 \mathbb E\min\{\beta xD_r(s)S_{r+1},
                   (1-x)(W_r(s)-D_r(s))\}\,ds.
\tag{M15}
\]

Subadditivity of truncation, min(sum y_i,c)<=sum min(y_i,c), bounds the integrand by

\[
 \sum_r(r+1)W_r(s)
 c_E(\beta x\pi_r(s),(1-x)(1-\pi_r(s))).
\]

The function h(u)=c_E(beta x u,(1-x)(1-u)) is nonnegative and concave with zero endpoints. Its integral h(u)/u is finite, since E L<=1 and min(beta x uL,(1-x)(1-u))/u<=beta x L. By M3, (M15) is bounded by integral_0^1 h(u)/u du. Fubini and a direct split at u=(1-x)/(1-x+beta x L) give

\[
\int_0^1\frac{\min(\beta x uL,(1-x)(1-u))}u\,du
=(1-x)\log\left(1+\frac{\beta xL}{1-x}\right).
\]

This proves (M13). Applying the assumed power envelope inside the same integral gives beta x to power a, 1-x to power 1-a, times integral_0^1 u^{a-1}(1-u)^{1-a}du=Beta(a,2-a). Finally maximize x^a(1-x)^{1-a} at x=a and use beta<=1. Boundary zero probabilities used in padding are obtained directly from the finite formulas or by continuity from positive probabilities. QED.

### 5. A sharp all-horizon, all-heterogeneity repeated-information law

Now fix a mutually absolutely continuous informative binary experiment (P,Q). Use k independent samples of it at each arrival, conditional on whether that item is exceptional or regular. Let L_k=dP^k/dQ^k and delta_k=integral min(dP^k,dQ^k). The repeated-identity sample size k is distinct from the stopping horizon n, which will be optimized without any bound.

Assume the Chernoff tilt has parameter a in (0,1), information C>0 and positive finite variance sigma^2, and satisfies the explicitly stated density conditions A1 and A2 in Part IV. Those conditions give

\[
 \delta_k\sim\frac{e^{-kC}}{a(1-a)\sigma\sqrt{2\pi k}},
\quad c_{E^k}(u,v)\le(1+o(1))\delta_k u^a v^{1-a}
\tag{M16}
\]

uniformly for all u,v>=0, with equality asymptotically for every fixed positive u,v. These facts are proved by the explicit likelihood convolution in Part IV; an ordinary central limit theorem alone is not substituted for A1/A2.

Let

\[
\mathcal L_k=\sup_{n\ge2,\,0< x,\eta,q_1,\ldots,q_{n-1}<1}
 [1-A_n(E^k;x,q,1-\eta)].
\]

**Theorem M5 (sharp unrestricted-horizon operational coefficient).**

\[
 \frac{\mathcal L_k}{\delta_k}\longrightarrow
 D_a:=a^a(1-a)^{1-a}\operatorname B(a,2-a)
 =a^a(1-a)^{1-a}\frac{(1-a)\pi}{\sin(\pi a)}.
 \tag{M17}
\]

The upper bound is uniform over every horizon, every heterogeneous regular Bernoulli vector, x and the rare-jackpot parameter. Matching lower constructions already exist in the iid regular subfamily. Thus (M17) is a sharp extremal result for the full declared multistage family, not just a fixed-horizon expansion or an upper example.

**Proof: uniform upper bound.** Apply M4 with the uniform envelope in (M16). Its error depends only on the fixed experiment and k; no step introduces dependence on n, q, x or eta. This gives limsup L_k/delta_k<=D_a.

**Proof: a fixed finite matching coefficient.** For fixed j and d>0,

\[
 \mathbb E_{Q^k}\min(L_{k,1}+\cdots+L_{k,j},d)
 \sim j\,\delta_k d^{1-a}. \tag{M18}
\]

Here the L_{k,i} are independent reference likelihood ratios. To prove it rather than assume a heavy-tail heuristic, put epsilon=d/j. The difference between sum_i min(L_{k,i},d) and min(sum_i L_{k,i},d) is nonnegative and is bounded by

\[
 \sum_{i\ne l}\min(L_{k,i},d)\mathbf1\{L_{k,l}>\epsilon\}.
\]

If all variables are at most epsilon, the difference is zero. If exactly one exceeds epsilon, the difference is at most the sum of the others; if at least two do, the displayed bound covers every term. Independence and (M16) bound its expectation by O(delta_k^2), since Pr(L_k>epsilon)<=c_{E^k}(1,epsilon)/epsilon=O(delta_k). The sum of individual expectations is asymptotic to j delta_k d^{1-a}. This proves (M18).

For any fixed n,q,x,beta in the iid family, (M8), (M16) and (M18) give

\[
 \frac{1-A_n}{\delta_k}\longrightarrow
 (\beta x)^a(1-x)^{1-a}T_{n,q}(a),
\quad
 T_{n,q}(a)=\frac1n\sum_{m=1}^{n-1}
 [1+(n-m-1)q]p^{am}(1-p^m)^{1-a}.
\tag{M19}
\]

This is a fixed finite sum; its terms with m=0 have zero loss.

**Proof: matching all horizons.** First fix q and let n grow. Dominated summation gives

\[
 T_{n,q}(a)\longrightarrow q\sum_{m\ge1}p^{am}(1-p^m)^{1-a}.
\]

Next let q decrease to zero. With h=-log p, q/h tends to one, and the latter Riemann sum tends to

\[
\int_0^\infty e^{-az}(1-e^{-z})^{1-a}\,dz
=\operatorname B(a,2-a).
\]

Finally choose x=a and beta arbitrarily close to one. For every prescribed error one can choose finite q,n,beta first, and then take k large in the fixed finite expansion (M19). This proves liminf L_k/delta_k>=D_a. There is no illicit exchange of the n and k limits: the upper estimate is already uniform, and the lower estimate uses a fixed finite witness for each desired accuracy. Every beta<1 corresponds to a finite jackpot H. Euler's beta reflection identity gives the final expression in (M17). QED.

#### Consequences and the orientation distinction

For a symmetric regular experiment a=1/2, D_a=pi/4. For the two-reward unrestricted robust problem, the corresponding coefficient is 1/8. Thus optimizing over all horizons in this independently distributed structured family raises the exact leading information penalty by a factor 2pi in the symmetric case.

As a decreases to zero, D_a is asymptotic to 1/a and is unbounded. As a increases to one, D_a tends to one. Consequently no finite universal constant C_0 can bound the loss in this multistage family by C_0 times the equal-prior overlap for every binary experiment and every horizon. The verified exponential experiments in Part IV realize every a in (0,1); applying M17 with a small fixed a proves this assertion with finite experiments and finite horizons. This is a comparison of loss to overlap, not a claim that expected loss exceeds one.

Unlike the two-reward robust frontier, this multistage family distinguishes the two orientations of an experiment: P is tied to the single exceptional item. The family is not invariant under exchanging that item with all ordinary items. Thus D_a need not equal D_{1-a}; there is no conflict with the earlier two-reward orientation invariance.

### 6. Sharp worst-experiment scaling at a fixed classification overlap

The density conditions in Section 5 are unnecessary for the next extremal law. Let

\[
 \mathfrak L(d)=\sup_{E:\,\int\min(d\gamma_1,d\gamma_0)=d}
 \sup_{n,x,\eta,q_1,\ldots,q_{n-1}}(1-A_n(E;x,q,1-\eta)),
 \quad 0< d<1,
\]

where the second supremum has exactly the finite independent-family restrictions used in M5. The experiment can depend on d, and the stopping horizon has no upper bound.

**Theorem M6 (sharp classification-overlap envelope).**

\[
 \mathfrak L(d)\sim d\log(1/d)\qquad(d\downarrow0).
 \tag{M20}
\]

In particular,

\[
 \mathfrak L(d)\le d\log(1/d)+(1+e^{-1})d.
 \tag{M21}
\]

The matching asymptotic requires only a two-output, one-sided identity experiment and iid Bernoulli regular rewards. Thus the expansion is sharp even though the upper bound permits arbitrary heterogeneous regular rewards and arbitrary signal spaces.

**Proof: upper bound.** Under gamma_0 let L be the likelihood ratio of the absolutely continuous part of gamma_1. Then E L<=1 and E min(L,1)=d. On {L<=1}, use log(1+cL)<=cL to bound the contribution to Psi_E by beta x d. On {L>1}, let v=Pr(L>1)<=d and m=E[L 1{L>1}]<=1. Conditional Jensen gives

\[
 \Psi_E(x,\beta)
 \le\beta x d+(1-x)v\log\left(1+\frac{\beta x m}{(1-x)v}\right)
 \le d+(1-x)d\log\left(1+\frac{x}{(1-x)d}\right).
\]

The second inequality uses monotonicity in m and the fact that v log(1+c/v) is increasing in v>=0. Rewrite its last logarithmic term as

\[
(1-x)\log(1/d)+(1-x)\log[d+(1-d)x]-(1-x)\log(1-x).
\]

It is at most log(1/d)+e^{-1}. Apply M4 to obtain (M21), uniformly in all choices defining the supremum.

**Proof: matching finite-experiment sequence.** Take gamma_1(shared)=1 and gamma_0(shared)=d, with gamma_0(ordinary-revealing)=1-d. Then L=1/d with probability d and L=0 otherwise under gamma_0, and its overlap is exactly d. Its logarithmic penalty is

\[
 \Psi_d(x,\beta)=d(1-x)\log\left(1+\frac{\beta x}{d(1-x)}\right).
 \tag{M22}
\]

Set T=log(1/d), x=T^{-1/2}, beta=1-d and lambda=T^2, for T>1. First use iid regular probabilities q=lambda/n and let n tend to infinity at this fixed d. The same bounded binomial-to-Poisson coupling and Riemann argument as in Part V.B, now applied to (M8), gives the exact limiting loss

\[
 \ell_d=\int_0^1\mathbb E\min\{\beta x e^{-\lambda(1-t)}S_{B_t+1},
                 (1-x)(1-e^{-\lambda(1-t)})\}\,dt,
 \qquad B_t\sim\operatorname{Pois}(\lambda t).
 \tag{M23}
\]

The reference sum equals J/d where J is the sum of an independent Bernoulli(d) and Poisson(d lambda t). Put u=lambda t. Its mean is d(1+u) and its second factorial moment is d^2(u^2+2u). The elementary pointwise inequality 1{J>=1}>=J-J(J-1)/2 gives, uniformly for 0<=u<=lambda,

\[
 \Pr(J\ge1)\ge d(1+u)\left[1-\frac{d(\lambda+1)}2\right].
\]

On that event S>=1/d. Consequently, after z=lambda(1-t),

\[
 \ell_d\ge\left[1-\frac{d(\lambda+1)}2\right]
 \int_0^\lambda[1+(1-z)/\lambda]
 \min\{\beta x e^{-z},d(1-x)(1-e^{-z})\}\,dz.
 \tag{M24}
\]

The integral of the minimum over all z>=0 is exactly Psi_d(x,beta), by the same elementary split used in M4. For z>=2T its tail is at most beta x exp(-2T)<=d^2. For 0<=z<=2T and T>=2, the bracket is at least 1-2/T. Therefore

\[
 \ell_d\ge[1-d(T^2+1)/2](1-2/T)
           [\Psi_d(T^{-1/2},1-d)-d^2].
\]

Here Psi_d/(dT) tends to one, dT^2 tends to zero, and 2/T tends to zero. Thus liminf ell_d/[d log(1/d)]>=1. For each fixed d, (M23) is a limit of finite n and finite jackpots with eta=d>0. Choose a sufficiently large finite n to make its loss differ from ell_d by at most d^2. This gives admissible finite witnesses and proves the matching lower bound in (M20). No atom at infinity and no infinite-horizon policy is used as an admissible instance. QED.

The theorem in Part II.B gives the exact worst loss at overlap d as d/[2(1+sqrt(d))^2], asymptotic to d/2. The all-horizon loss in M20 is larger by an asymptotic factor 2 log(1/d). This is a genuine change in the operational information scale when the horizon is unrestricted. It is compatible with M5, which fixes an experiment before repeating its observations; M20 instead optimizes the experiment as well.

The classical Bayes-risk, Chernoff, beta-integral and log-concavity facts are ingredients. The central results are their multistage combination: the exact accumulated-likelihood policy, the sharp count-posterior inequality, the uniform logarithmic information penalty, its sharp unrestricted-horizon repeated-experiment coefficient, and the sharp d log(1/d) worst-experiment envelope. The exceptional-item construction has the direct precedent discussed in Section 2; no priority claim is made for that construction. They also do not solve unrestricted independent-reward optimal stopping or establish the conjectured sharp anonymous Poisson constant.

## Part II.A. Two-reward Bayes regret and exact finite-channel optimization

### 1. Model and results

Let X,Y be independent nonnegative Borel random variables with finite means a>=b>=0, a>0. Their two laws are known. A uniformly random permutation independent of the variables is used. At the first observation the decision maker sees its value x and a finite signal z drawn through a fixed channel with columns alpha_z=Pr(z|X first), beta_z=Pr(z|Y first), independently of values conditional on the first identity. She either irrevocably accepts x or waits for the other value (which is then accepted). Any measurable randomized rule is allowed. Let A denote optimal expected reward. Define W=min(E max(X,b), E max(Y,a)), the worst of the optimal rewards for the two orders revealed in advance. This is an instance-wise comparison to online, not offline prophet value. Normalize a=1 by homogeneity and set t=b/a; write b=t in the sequel. Labels 1 and 2 refer to the high- and low-mean distributions respectively; the robust frontier is invariant under swapping the two signal laws, as proved in Part IV, although a fixed reward instance need not be.

Theorem 1 (anonymous). With no label information, for fixed b in (0,1), inf A/W=1-(sqrt(b)-b)/2. Consequently the infimum over laws is 7/8, approached but not attained. Thus the hidden-identity uniform-order value can be smaller than both known-order values. This uses the stated anonymous observation model.

Theorem 2 (finite signal channel). If the channel columns have disjoint supports, inf A/W=1. Otherwise let R be the nonempty set of distinct positive ratios r=beta_z/alpha_z over shared positive outputs, and h(r)=sum_z min(alpha_z*r,beta_z)>0. For 0< b<1 define
D_b = max_{0<=theta<=1} min_{r in R} [theta*r+(1-theta)+2 sqrt(theta(1-theta)r/b)]/[h(r)(1-b)].
Then the exact infimum over all independent laws with normalized means (1,b) is
inf A/W = 1 - 1/(2 D_b).
It is approached by laws with at most three atoms each. It is not attained when D_b is finite. At b=0 or b=1 the infimum is 1. For fixed channel and orientation the unrestricted infimum is 1-max_{0< b<1}(1/D_b)/2; the maximum exists if there is overlap. Full erasure and binary symmetric noise have explicit specializations below.

### 2. Bayes regret identity (all measurable laws)

Let P,Q be the laws of X,Y, mu=P+Q, and p=dP/dmu,q=dQ/dmu. Set U=integral (b-x)_+ dP and V=integral (x-1)_+ dQ. Known-order rewards are 1+U and 1+V. Conditional on the first identity, the other variable is independent of both first value and signal; its mean is b or 1. The expected optimal anonymous/signal reward is
A=(1/2) integral sum_z max{x(alpha_z p+beta_z q), b alpha_z p+beta_z q} dmu.
The pointwise maximum is measurable and implemented by deterministic accept on the set where its first term dominates. Randomization cannot improve it. Under revealed identity the corresponding optimum is (2+U+V)/2. Outside the interval I=(b,1) the two label-specific choices agree (ties at endpoints cause no loss); inside, one chooses accept for X and wait for Y. Taking their smaller opposing advantages yields exactly
C=integral_I c((x-b)p,(1-x)q) dmu,  c(u,v)=sum_z min(alpha_z u,beta_z v),
A=(2+U+V-C)/2, W=1+min(U,V),
A/W=1+(abs(U-V)-C)/(2W) >= 1-C/2.
These expressions handle atoms, singular laws and unbounded integrable support. The equality criterion for the last lower bound when C>0 is U=V=0.

### 3. Exact finite-channel optimization

For fixed x in I, c is nonnegative, homogeneous and linear on the closed cones bounded by the axes and the rays (u,v)=(r,1), r in R. It vanishes on axes. If no shared outputs, c=0, and deterministic laws at their respective means attain A=W=1 (X=1,Y=b). Otherwise define ray costs
A_r(x)=r/[h(r)(x-b)], B_r(x)=x/[h(r)b(1-x)].
For any theta in [0,1] put m(theta)=inf_{r,x} {theta A_r(x)+(1-theta) B_r(x)}. On every ray the inequality
m(theta)c(u,v) <= theta*u/(x-b)+(1-theta)*x*v/[b(1-x)]
holds by definition; on axes the right side is nonnegative. Linearity on cones extends it to every u,v>=0. Integrate using u=(x-b)p,v=(1-x)q. The two costs are bounded by P(I)<=1 and integral_I x dQ/b<=1. Thus C<=1/m(theta) whenever m(theta)>0.

Write y=(x-b)/(1-b). The scalar infimum over y in (0,1) is obtained from
inf_{0< y<1} [L/y+M/(1-y)]=(sqrt(L)+sqrt(M))^2
for nonnegative L,M (by completing a square or Cauchy-Schwarz); when L,M>0 the minimizer is y=sqrt(L)/(sqrt(L)+sqrt(M)). Substitution gives
f_r(theta)=[theta*r+(1-theta)+2 sqrt(theta(1-theta)r/b)]/[h(r)(1-b)].
Hence m(theta)=min_r f_r(theta), including endpoint limits. Continuity on the compact theta interval gives a maximizer theta*. All r,h are positive and finite and the family finite; for sufficiently small positive theta every f_r(theta)>f_r(0), and for theta close to 1 every f_r(theta)>f_r(1). Consequently theta* is interior. D_b=m(theta*)>0. The upper bound C<=1/D_b holds.

Sharpness. For each active ray r at theta*, let x_r=b+(1-b)*sqrt(theta* r)/(sqrt(theta* r)+sqrt((1-theta*)/b)). This is the unique interior minimizer. The derivative f'_r(theta*)=A_r(x_r)-B_r(x_r): differentiate the minimized cost, the x derivative vanishes. At an interior maximum of a finite minimum of differentiable functions, the active derivatives bracket zero (right derivative is their minimum, left derivative their maximum; inactive functions have a strictly positive local gap). Choose one active ray of zero derivative, or two active rays of opposite derivative signs and convex weights lambda_r with sum 1, weighted derivative zero. Their weighted costs are equal, and theta*-weighted combination is D_b. Therefore sum lambda_r A_r=sum lambda_r B_r=D_b. Set w_r=lambda_r/D_b. Construct interior masses
p_r=w_r*r/[h(r)(x_r-b)], q_r=w_r/[h(r)(1-x_r)].
Then sum p_r=1, sum x_r q_r=b, sum q_r<1 (each x_r>b). Distinct active r yield distinct x_r. Scale all p_r,q_r by 1-delta for 0< delta<1. Complete P with an atom of mass delta at H=(1-sum (1-delta)x_r p_r)/delta>1. Complete Q with mass q0=1-sum (1-delta)q_r at x0=(b-sum (1-delta)x_r q_r)/q0, which lies in [0,b] since sum x_r q_r=b and x_r>b. Both distributions have the required means and at most three atoms. Neither contributes extra U or V. Their interior loss is (1-delta)/D_b. Independence is achieved by taking their product. Let delta decrease to zero to obtain matching infimum. In fact any actual mean-one P satisfies P(I)<1, because if P(I)=1 then X<1 almost surely and E X<1. Since theta*>0, the integrated dual bound is strict, proving nonattainment. This is a limit of ordinary finite distributions, not a distribution with an atom at infinity.

Endpoint b=0: Y=0 almost surely, accept any positive first value and otherwise wait, giving W=A=1. Endpoint b=1: both thresholds coincide, so A is the average known-order value >=W; deterministic values attain equality. The anonymous bound below implies 0<=1/D_b<=sqrt(b)-b, which vanishes at both endpoints. The function is continuous on the open interval by uniform continuity of the finite functions on every compact b-subinterval followed by min and max; hence a positive interior maximum exists if overlap.

### 4. Anonymous and erasure channels

No signal gives R={1}, h=1, so theta*=1/2, D_b=(1+1/sqrt(b))/(1-b), inverse sqrt(b)-b. This is maximized at b=1/4, with value 1/4. An elementary check independent of the scalar optimization: take dnu=min((x-b)dP,(1-x)dQ) on I using the dominating measure. If C=nu(I)>0, Jensen for 1/(x-b) and x/(1-x) with the normalized measure gives C<=xbar-b and C<=b(1-xbar)/xbar. The two bounds cross at xbar=sqrt(b); each side is monotone, so C<=sqrt(b)-b. For b=1/4 set P(1/2)=1-delta,P((1+delta)/(2delta))=delta, Q(1/2)=Q(0)=1/2. Then W=1, C=(1-delta)/4, A=7/8+delta/8. This matches the bound as delta approaches zero. A small finite strict witness without a limit: P(2)=3/8,P(3)=5/8; Q(0)=3/8,Q(1)=1/8,Q(2)=1/2. Both known order values equal 21/8, while A=79/32, ratio 79/84.

For an erasure signal which independently hides the correct identity with probability e in [0,1] and otherwise reveals it, c=e*min(u,v); inf A/W=1-e(sqrt(b)-b)/2 at fixed b and 1-e/8 globally. A full revealing signal cannot reduce value, but the ratio can equal 1; zero overlap handled separately.

### 5. Binary symmetric signal

Let a binary signal flip the first identity with probability epsilon in (0,1/2], s=epsilon/(1-epsilon). For epsilon<1/2 the two rays are s and 1/s, with h(s)=s,h(1/s)=1. At epsilon=1/2 they coincide, giving the anonymous case. The two f functions share the same square-root term and their linear terms interchange theta and 1-theta. Their pointwise minimum is symmetric, concave, and maximized at theta=1/2. Thus
C*_b=1/D_b=(1-b)/[(1+1/s)/2+1/sqrt(sb)].
Let t=sqrt(b), a0=1/(2epsilon), c0=sqrt((1-epsilon)/epsilon). The maximizer of t(1-t^2)/(a0*t+c0) is the unique positive solution of c0(1-3t^2)-2a0*t^3=0. The left side strictly decreases from c0 to a negative value by t=1/sqrt(3). This gives a one-variable exact global ratio 1-C*_{t^2}/2. At epsilon=0 the ratio is 1. As epsilon decreases to 0, t^3=sqrt(epsilon(1-epsilon))*(1-3t^2), whence t~epsilon^(1/6), and the loss is epsilon*(1-3epsilon^(1/3)+o(epsilon^(1/3))). This is asymptotically four times the loss epsilon/4 of an erasure channel with the same optimal equal-prior classification error epsilon (e=2epsilon). Indeed even at b=1/4 the BSC loss exceeds epsilon/4 for 0< epsilon<1/2, since 3>1+4sqrt(epsilon(1-epsilon)). The channels are not interchangeable for stopping decisions.

For epsilon=1/10 and b=1/4, C*=3/44, interior x values 5/14,7/10, P masses 7/22,15/22 and Q masses 21/44,5/44 before scaling. Scaling and completing as in Section 3 gives exact A=1-(1-delta)*3/88. These identities are also verified by an independent exact-rational computation.

### 6. Arbitrary numbers of revealed identities; scope of the comparison

For n independent nonnegative integrable variables with identified arrivals and one irrevocable choice, define T_i(v)=E max(X_i,v), W(empty)=0 and W(S)=min_{i in S} T_i(W(S minus i)). Monotonicity of T_i and finite permutation induction show W(S) is the minimum over fixed revealed orders of their Bellman optimum. Now allow even a nonanticipating adversary to select the next identity using past rejected values and independent randomness, but not unseen values. At identity i use threshold W(S minus i); independence conditional on the revealed history and the next selected identity ensures the future unrevealed values have their original independent laws. Induction over |S| guarantees continuation at least W(S minus i), hence conditional expected reward at least T_i(W(S minus i))>=W(S). The worst fixed order supplies the matching minimax upper bound. Thus labelled unknown uniform arrival cannot be worse than known worst order. This is a standard dynamic-programming argument for identified arrivals. The anonymous arbitrary-horizon results in Parts I and V concern their explicitly defined exceptional-item families; multiple selections and arbitrary correlated rewards are outside the present work.

## Part II.B. The sharp two-reward range at fixed signal overlap

Let two independent nonnegative rewards have known laws $P,Q$ and means $1,b$ with $0< b<1$. They arrive in uniformly random order. When the first reward arrives, its identity is observed only through an experiment, with output laws $\gamma_1,\gamma_2$ given its identity. The signal and reward are conditionally independent given the identity. The decision maker sees the reward and signal, and either takes the first reward or waits for the second. Let $A$ be the optimal expected payoff, and let $W$ be the smaller of the two known-order optimal payoffs. Let $R_b(\gamma)$ be the infimum of $A/W$ over admissible reward laws. Write
\[
 \delta=\int\min\{d\gamma_1,d\gamma_2\}\in[0,1]
\]
for the overlap. In an equal-prior identity classification problem it is twice the optimal error probability.

**Theorem.** For any such experiment, including a standard Borel output space,
\[
 1-\frac{x_\delta(b)-b}{2}\ \le R_b(\gamma)
 \le 1-\frac{\delta(\sqrt b-b)}2 ,
 \quad
 x_\delta(b)=\frac{b(1-\delta)+\sqrt{b^2(1-\delta)^2+4\delta b}}2 .
\]
The lower endpoint is realized as a worst-law infimum by a one-sided binary error signal with crossover probabilities $0,\delta$. The upper endpoint is realized by erasing the true identity with probability $\delta$. Write $R(\gamma)=\inf_{0< b<1}R_b(\gamma)$. Then the sharp range at fixed overlap is
\[
 1-\frac{\delta}{2(1+\sqrt\delta)^2}\ \le R(\gamma)\le 1-\frac{\delta}{8}.
\]

### Conflict cost and reduction of experiments

With $\mu=P+Q$ and densities $p,q$ relative to $\mu$, the only region where the two known-identity acceptance decisions disagree is $b< x<1$. On this region their opposing advantages are $u=(x-b)p(x)$ and $v=(1-x)q(x)$. The Bayes conflict cost is
\[
 C=\int_{(b,1)}c_\gamma(u,v)\,d\mu(x),\qquad
 c_\gamma(u,v)=\int\min\{u\,d\gamma_1,v\,d\gamma_2\}.
\]
Indeed the optimal rule compares conditional expected accept and wait rewards. Subtracting these maxima from those with observed identity gives $C/2$ as the total loss. More explicitly, for $U=\mathbb E_P(b-X)_+$ and $V=\mathbb E_Q(Y-1)_+$, the two known-order payoffs are $1+U,1+V$, so
\[
 \frac{A}{W}=1+\frac{|U-V|-C}{2(1+\min(U,V))}\ge1-C/2.       \tag{1}
\]

Erasure at rate $\delta$ Blackwell dominates every experiment of overlap $\delta$. Given the erasure output, draw from the common measure $\min(d\gamma_1,d\gamma_2)/\delta$. On a revealed identity draw from the remaining normalized part of the corresponding signal law. This constructs the original experiment by garbling. The limiting cases of zero or full overlap are immediate. Conversely any experiment dominates the binary report of its Bayes classification decision under the equal prior. That report has crossover probabilities $a,d\ge0$ with $a+d=\delta$. This is because its error masses sum to the integral of the smaller of the two signal densities. Bayes stopping value is monotone under garbling, pointwise in the two reward laws. Thus the upper endpoint reduces to the erasure calculation and the lower endpoint to bounding all these binary channels.

For erasure $c_\gamma(u,v)=\delta\min(u,v)$. To bound its integral, put $d\nu=\min(u,v)\,d\mu$ on $(b,1)$. Then
\[
 \int\frac{d\nu}{x-b}\le1,\qquad
 \int\frac{x\,d\nu}{b(1-x)}\le1.
\]
Jensen's inequality at the mean $\overline x$ of normalized $\nu$ bounds $\nu((b,1))$ by $\min\{\overline x-b,\ b(1-\overline x)/\overline x\}$. The first term increases and the second decreases, and their crossing is $\sqrt b$. The bound $\sqrt b-b$ is approached by putting almost all $P$ mass at $\sqrt b$ and an appropriate small mass above one, and putting $Q$ mass $b/\sqrt b$ there with the remainder at zero. For these laws $U=V=0$. This proves the erasure endpoint.

### Binary lower endpoint

For a binary channel with $a+d=\delta$ the conflict function is
\[
 c(u,v)=\min\{u,v,\,a u+d v\}.
\]
For example, if $u\ge v$, the portion on the output identifying type one equals $dv$, and the other portion is $\min(au,(1-d)v)$. The other ordering is symmetric. With $0<\delta<1$, the finite positive kink rays are $u/v=s_1$ and $u/v=1/s_2$, where
\[
 s_1=\frac d{1-a},\qquad s_2=\frac a{1-d}.
\]
A zero error gives only one positive kink ray. Exchanging the channel identities exchanges $s_1,s_2$ and has no effect on the maximum over the dual variable below, so assume $a\le d$.

For $s>0$ define
\[
 f_s(\theta)=\theta+\frac{1-\theta}s+
     2\sqrt{\frac{\theta(1-\theta)}{sb}},\qquad 0\le\theta\le1.
\]
For any $\theta$ the integral $C$ is at most $(1-b)/\min\{f_{s_1}(\theta),f_{s_2}(1-\theta)\}$, omitting an absent ray. To see this, at a ray $u/v=z$, normalize $v=1$ and put $h=c(z,1)$. The weighted cost
\[
 \frac{\theta z}{h(x-b)}+\frac{(1-\theta)x}{hb(1-x)}
\]
has infimum in $x\in(b,1)$ equal to
\[
 \frac{\theta z+(1-\theta)+2\sqrt{\theta(1-\theta)z/b}}{h(1-b)}.
\]
This follows by minimizing $L/y+M/(1-y)$ at $y=(x-b)/(1-b)$, with minimum $(\sqrt L+\sqrt M)^2$. Here $h=s_1$ on the first ray and $h=1$ on the second. On the axes the conflict is zero and the two costs nonnegative. The linear inequalities on the kink rays and axes extend to the intervening cones. Integration gives the bound on $C$, since the two integrated costs before weighting are at most $P((b,1))$ and $\int_{(b,1)}x\,dQ/b$, both at most one.

Let $\lambda=\max_\theta f_\delta(\theta)$. It is the largest eigenvalue of the symmetric matrix with diagonal $1,1/\delta$ and off-diagonal $1/\sqrt{\delta b}$, by taking the eigenvector of coordinates $\sqrt\theta,\sqrt{1-\theta}$. Let $p$ be the squared first coordinate of its normalized positive eigenvector, and put $u_0=1-p$ and $v_0=\delta p/u_0$. Since $0< b<1$, the eigenvector satisfies
\[
 p\le u_0,\qquad p/u_0\ge\delta,\qquad
 b(\delta\lambda-1)^2=v_0.
\]
For the middle inequality, let $z=\sqrt{p/u_0}$. The eigenvector equations give $(1/z-z)/\sqrt{\delta b}=1/\delta-1$. At $b=1$ the solution is $z=\sqrt\delta$, and reducing $b$ increases $z$. The last equality comes directly from the second eigenvector equation.

For every error split we exhibit a $\theta$ with both ray values at least $\lambda$.

If $a\ge v_0/2$, take $\theta=a/\delta$. Then
\[
 \delta f_{s_1}(\theta)=1+2\sqrt{a(1-a)/b},\qquad
 \delta f_{s_2}(1-\theta)=1+2\sqrt{d(1-d)/b}.
\]
Since $a\le1/2$ and $d(1-d)\ge a(1-a)\ge a/2\ge v_0/4$, both are at least $\delta\lambda$.

If $a< v_0/2$, take $\theta=p$. We have $s_1\le\delta$, so the first ray value is at least $f_\delta(p)=\lambda$. For the second, $v_0\ge\delta^2$ yields $(1-v_0)\le2(1-\delta)$, so $s_2=a/(1-\delta+a)\le v_0$ by $a\le v_0/2$. If it exists its ray value is at least
\[
 u_0+\frac{p}{v_0}+2\sqrt{\frac{pu_0}{v_0 b}}
 =u_0+\frac{u_0}{\delta}+\frac{2u_0}{\sqrt{\delta b}}
 \ge f_\delta(p)=\lambda.
\]
The last step uses $u_0\ge p$. Consequently $C\le(1-b)/\lambda$ for all binary error splits.

For $a=0,d=\delta$ the conflict is $\min(u,\delta v)$. Let $x=x_\delta(b)$, the unique root in $(b,1)$ of $x-b=\delta b(1-x)/x$. Rationalizing gives $x-b=(1-b)/\lambda$. Put $P$ mass $1-\xi$ at $x$ and its remaining mass at $[1-(1-\xi)x]/\xi>1$. Put $Q$ mass $b/x$ at $x$ and the rest at zero. Then $U=V=0$ and the conflict is $(1-\xi)(x-b)$. Sending $\xi$ to zero matches (1), proving the sharp lower endpoint. When $\delta=0$ the identity is known and the two endpoint values are one. When $\delta=1$ the signal is independent of the identity and the two calculations coincide.

Finally, for $0<\delta\le1$, express $b=x^2/[x+\delta(1-x)]$. Then $x-b=\delta x(1-x)/[x+\delta(1-x)]$, maximized at $x=\sqrt\delta/(1+\sqrt\delta)$ by differentiation. Its maximum is $\delta/(1+\sqrt\delta)^2$. The erasure loss is maximized at $b=1/4$. These give the global endpoints. The two endpoints in general differ even though all the experiments have the same identity error probability.

## Part II.C. The exact standard Borel experiment frontier

For two independent nonnegative rewards with means \(1,b\), \(0< b<1\), let a signal about first-arrival identity have laws \(\gamma_1,\gamma_2\). The signal is conditionally independent of the realized reward. Let \(R_b(\gamma)\) be the worst ratio of the optimal signal-informed payoff to the worse of the two known-order optimal payoffs. The preceding extremal result describes the range of \(R_b\) when only the signal overlap is given. We give an exact computation from the binary Bayes risk curve of each experiment, and exhibit an experiment for which a single shared conflict value is strictly suboptimal.

Write \(c(u,v)=\int\min(u\,d\gamma_1,v\,d\gamma_2)\). For \(a\in[0,1]\), set
\[
 H_b(a)=\max_{b\le x\le1}
      c\left(a(x-b),(1-a)b(1-x)/x\right).
\]
Let \(\widehat H_b\) be the least concave majorant of \(H_b\) on \([0,1]\).

**Theorem.** For every experiment with a standard Borel signal space,
\[
 R_b(\gamma)=1-\widehat H_b(1/2).
\]
The infimum is approached by reward laws with at most two distinct values in the conflict interval \((b,1)\). All other mass of the first law can be at one value above 1 and all other mass of the second law at one value in \([0,b]\). For every binary symmetric channel with crossover \(0<\varepsilon<1/2\), two conflict values are necessary in the sense that the infimum restricted to at most one common conflict value is strictly larger.

### Exact reduction

For laws \(P,Q\) of the mean-\(1\) and mean-\(b\) rewards and reference measure \(\mu=P+Q\) with densities \(p,q\), let \(U=\mathbb E_P(b-X)_+\) and \(V=\mathbb E_Q(Y-1)_+\). The known-order payoffs are \(1+U\) and \(1+V\). In the open interval \((b,1)\) the conflict occurs between the first reward's payoff advantage \((x-b)p\) and the second reward's opposite advantage \((1-x)q\). Pointwise Bayes classification, followed by averaging over the uniformly random order, gives the ratio
\[
 1+\frac{|U-V|-C}{2(1+\min(U,V))},\qquad
 C=\int_{(b,1)}c\big((x-b)p,(1-x)q\big)\,d\mu .
\]
This is at least \(1-C/2\).

On the conflict interval, put \(d\omega=(p+xq/b)\,d\mu\) and \(a=p/(p+xq/b)\) on its support. The two resource masses are \(\int a\,d\omega=P((b,1))\le1\) and \(\int(1-a)\,d\omega=\int_{(b,1)}x\,dQ/b\le1\). By homogeneity \(C\le\int H_b(a)d\omega\). Complete the two resource masses to 1 by adding mass at \(a=1\) or \(a=0\), respectively. As \(H_b(0)=H_b(1)=0\), these fillers have zero contribution. The completed measure has mass 2 and first moment 1. Thus \(C\le2\widehat H_b(1/2)\).

The function \(H_b\) is continuous. Indeed, \(|c(u,v)-c(u',v')|\le |u-u'|+|v-v'|\), and the compact interval \([b,1]\) avoids division by zero. A supporting line of the concave majorant at \(1/2\) touches \(H_b\) at two points straddling \(1/2\), or at \(1/2\) itself. Taking the corresponding measure \(\omega\) of mass 2 and mean \(1/2\) attains \(\int H_b\,d\omega=2\widehat H_b(1/2)\). At each atom \((w,a)\) with positive objective choose a maximizing \(x\in(b,1)\), place mass \(wa\) of \(P\) at \(x\), and place mass \(w(1-a)b/x\) of \(Q\) at \(x\). If the chosen locations coincide, the homogeneity and concavity of \(c\) imply their combined conflict cost is at least the sum. Ignore atoms with zero objective. Multiply these assigned masses by \(1-\xi\) for \(\xi>0\). The remaining mass of \(P\) can be placed above 1 to complete its prescribed mean since its assigned mass lies strictly below 1 and the assigned probability is less than 1. If the assigned \(Q\) mass is \(m\) and mean contribution is \(z\), then \(bm\le z\le b\) and \(m<1\). Its remaining mass at \((b-z)/(1-m)\in[0,b]\) completes the mean. These laws have \(U=V=0\) and \(C\ge(1-\xi)2\widehat H_b(1/2)\). Taking \(\xi\downarrow0\) proves the asserted formula.

### A strict two-location example

For a symmetric binary channel of crossover \(\varepsilon\), let \(s=\varepsilon/(1-\varepsilon)\in(0,1)\). The piecewise linear function \(c\) has kink rays \(u/v=s,1/s\); the corresponding values of \(c(z,1)\) are \(s,1\), where \(z=u/v\). At any \(x\), define the two resource costs \(A=u/(x-b)\) and \(B=xv/[b(1-x)]\). For one unit of conflict the cheapest equally weighted cost on a fixed ray is
\[
 \min_{b< x<1}\frac{A+B}{2c(u,v)}
 =\frac{z+1+2\sqrt{z/b}}{2(1-b)c(z,1)}.
\]
Indeed \(y=(x-b)/(1-b)\) minimizes the cost at \(y=\sqrt{zb}/(1+\sqrt{zb})\), uniquely by strict convexity. The displayed minima coincide on the two rays, at a value \(\kappa\). Their minimizing locations \(x_s,x_{1/s}\) are distinct. By linearity within the cones between the rays and axes, \((A+B)/2\ge\kappa c(u,v)\) everywhere. Equality of positive conflict requires one of the two minimizing pairs: at an interior ray the equality would require both kink rays to attain their minima at the same \(x\), and on a nonzero axis the cost is positive while \(c=0\).

At the minimizing point of the ray \(s\), \((A-B)/c=(1-1/s)/(1-b)<0\). This follows by replacing the equal weights by \(\theta,1-\theta\) before minimizing and differentiating \([\theta s+(1-\theta)+2\sqrt{\theta(1-\theta)s/b}]/[s(1-b)]\) at \(\theta=1/2\), or by substituting \(x_s\). The other minimizing pair has the opposite resource difference per unit conflict. Equal conflict from both points therefore spends equal amounts of both resources. Scaling to use one unit of each attains \(C=1/\kappa\). If only one shared conflict point is allowed, the cost bound can be tight only if both resources are saturated and the point lies among the two minimizing pairs. Neither pair has equal resource costs. The one-location optimization has a compact domain: its normalized resource shares are in \([0,1]\), their total in \([0,2]\), and its reward value is in \([b,1]\), where the corresponding conflict is continuous. Thus its maximum is strictly smaller than \(1/\kappa\). The ratio bound in the first section translates this strict maximum gap into the claim.

## Part III. Symmetric experiments, support geometry and finite-sample parity

### 1. Resource reduction and notation

For an experiment `E=(gamma_1,gamma_2)`, on a standard Borel output space, define its homogeneous binary Bayes risk

\[
c_E(u,v)=\int\min\{u\,d\gamma_1,v\,d\gamma_2\}.
\]

Let `R_b(E)` be the infimum of the signal-informed optimal stopping value divided by the known-worst-order benchmark over all admissible reward laws. Define

\[
 C_b^*(E)=2(1-R_b(E)),\qquad \delta_E=c_E(1,1).
\]

The exact reduction in Part II says that `C_b^*` is the supremum of

\[
 \int_{b< x<1}c_E((x-b)p(x),(1-x)q(x))\,d\mu(x)
 \tag{1.1}
\]

subject to the two resource inequalities

\[
 \int p\,d\mu\le1,\qquad \int xq\,d\mu\le b.
 \tag{1.2}
\]

The upper bound follows from the Bayes regret identity. For sharpness any finitely supported resource assignment can be scaled by `1-xi`, its first reward law completed at one value above one, and its second law completed at one value in `[0,b]`. Both extra known-order gains then vanish. The case `delta=0` is perfect identification and has `R_b=1`; below assume `delta>0`.

Call the experiment **symmetric** when

\[
 c_E(u,v)=c_E(v,u)\quad (u,v\ge0).
 \tag{1.3}
\]

This is a property of its decision-risk function; an explicit measurable involution exchanging the two output laws is sufficient. Define the continuous even function

\[
 h_E(z)=e^{-z/2}c_E(e^z,1),\qquad z\in\mathbb R.
 \tag{1.4}
\]

Since `c_E(r,1)<=min(r,1)`, one has `h_E(z)<=exp(-|z|/2)`, and `h_E(0)=delta`.

### 2. Exact one-variable formula for every symmetric experiment

**Theorem 2.1.** For every symmetric standard-Borel binary experiment and every `0< b<1`,

\[
 C_b^*(E)
 =(1-b)\sup_{z\in\mathbb R}
 \frac{h_E(z)}{\cosh(z/2)+b^{-1/2}}.
 \tag{2.1}
\]

The supremum is attained. Its value is approached by reward laws with at most two common conflict locations and one completion location per law. If a maximizing `z` is zero, one common conflict location suffices asymptotically.

**Proof.** Fix `r>0`, write `d_r=c_E(r,1)`, and let

\[
 x_r=\frac{b+\sqrt{br}}{1+\sqrt{br}}\in(b,1),
 \qquad
 m_r=\frac{(r+1)/2+\sqrt{r/b}}{d_r(1-b)}.
 \tag{2.2}
\]

For arbitrary `x` in `(b,1)` and `u,v>0`, set `r=u/v`. The scalar minimization in Part II.A gives

\[
 \frac{1}{2c_E(u,v)}
 \left(\frac{u}{x-b}+\frac{xv}{b(1-x)}\right)
 \ge m_r.
 \tag{2.3}
\]

It can also be checked directly by minimizing `L/y+M/(1-y)` with `y=(x-b)/(1-b)`. Set `m=inf_r m_r`. The inequality extends to axes because the conflict is zero there. Integrating (2.3) with (1.2) gives `C_b^*<=1/m`.

For the converse choose any `r` and its reciprocal. Symmetry gives `d_(1/r)=d_r/r`, hence `m_(1/r)=m_r`. At the two minimizing locations define resource costs per unit conflict

\[
 A_r=\frac{r}{d_r(x_r-b)},\qquad
 B_r=\frac{x_r}{d_r b(1-x_r)}.
 \tag{2.4}
\]

Direct substitution gives `A_r+B_r=2m_r`, `A_(1/r)=B_r`, and `B_(1/r)=A_r`. Allocate conflict mass `1/(2m_r)` to each ray and location. The first resource and the second resource are each exactly one. Concretely, at `x_r` assign first-law mass `r/[2m_r d_r(x_r-b)]` and second-law mass `1/[2m_r d_r(1-x_r)]`, and do the same for `1/r`. If `r=1`, combine the two identical assignments. The standard scale-and-complete construction from Section 1 gives admissible laws with conflict tending to `1/m_r` and both extra known-order gains zero. Taking the supremum over `r` proves equality. After putting `r=e^z` this is (2.1). Continuity and decay of `h_E` show attainment. No compactness of the space of reward laws or atom at infinity is asserted. QED.

**Finite-channel reduction.** If the experiment has finitely many positive likelihood-ratio breakpoints, the supremum in (2.1) is attained at one of them. To verify this without differentiability assumptions, on an interval between breakpoints write `c_E(r,1)=ar+d`. The numerator

\[
 N_b(r)=(r+1)/2+\sqrt{r/b}
\]

is concave. For `r=(1-lambda)r_0+lambda r_1`, concavity gives

\[
 \frac{N_b(r)}{c_E(r,1)}\ge
 \min\left\{\frac{N_b(r_0)}{c_E(r_0,1)},
              \frac{N_b(r_1)}{c_E(r_1,1)}\right\}.
\]

The exterior intervals are handled by their limiting endpoints, at which the ratio tends to infinity for mutually absolutely continuous finite channels. Thus there is no unexamined interior optimum.

For a finite experiment with positive overlap and exclusive outputs, the first positive ray is preceded by a risk proportional to r and the last ray is followed by a positive constant risk. The same outer-interval argument therefore excludes exterior maximizers.

### 3. Complete characterization of erasure-equivalent robust curves

An erasure experiment of overlap `delta` hides the identity with probability `delta` and otherwise reveals it. Its exact curve from Part II.A is

\[
 C_b^*(\operatorname{Erase}_\delta)=\delta(\sqrt b-b).
 \tag{3.1}
\]

**Theorem 3.1.** A symmetric experiment `E` has exactly the same robust stopping curve as `Erase_delta` for every `0< b<1` if and only if

\[
 h_E(z)\le h_E(0)=\delta\qquad\text{for every }z\in\mathbb R.
 \tag{3.2}
\]

Equivalently, `c_E(u,v)<=delta sqrt(uv)` for every `u,v>=0`. Equality of the robust curves on any sequence of positive `b` tending to zero already implies (3.2).

**Proof.** If (3.2) holds, (2.1), `cosh(z/2)>=1`, and the choice `z=0` yield

\[
 C_b^*=(1-b)\frac{\delta}{1+b^{-1/2}}
       =\delta(\sqrt b-b).
\]

Conversely, if the robust curves agree, (2.1) implies, for every fixed `z` and `t=b^(-1/2)>1`,

\[
 h_E(z)\le\delta\frac{\cosh(z/2)+t}{1+t}.
\]

Let `t` tend to infinity along the given sequence. This proves (3.2). QED.

The theorem is a characterization of equality of **worst-law curves**, not equality of values on every fixed reward instance.

#### 3.1 A likelihood representation and a broad continuous class

Suppose the two signal laws have positive densities `p,q` relative to a common measure. Let

\[
 B=\int\sqrt{pq},\qquad
 d\nu=B^{-1}\sqrt{pq}\,d\mu,\qquad
 L=\log(p/q).
\]

Direct substitution gives the exact identity

\[
 h_E(z)=B\,\mathbb E_\nu\exp(-|L+z|/2).
 \tag{3.3}
\]

If the law of `L` under `nu` has a symmetric density nonincreasing on the positive half-line, then the right side of (3.3) is maximal at zero. Here is an elementary proof. A nonnegative symmetric decreasing function is a layer-cake mixture of indicators of centered intervals. For each radius `a`,

\[
 \int_{-a}^{a}e^{-|x+z|/2}\,dx
\]

is even in `z`, and for `z>0` its derivative is `exp(-|a+z|/2)-exp(-|a-z|/2)<=0`. Tonelli's theorem integrates this property over the layer-cake mixture. Approximation covers nonstrict densities and infinite values at zero. Therefore (3.2) holds.

**Corollary 3.2 (Gaussian identity observations).** For signal laws `N(mu,sigma^2)` and `N(-mu,sigma^2)`, where `mu>0` and `sigma>0`,

\[
 \delta=2\Phi(-\mu/\sigma),\qquad
 R_b=1-\frac{\delta}{2}(\sqrt b-b),\qquad
 \inf_b R_b=1-\frac{\delta}{8}.
 \tag{3.4}
\]

For any positive integer `k` independent observations, replace `mu/sigma` by `sqrt(k) mu/sigma`. Indeed the Hellinger-tilted observation is centered Gaussian and its log likelihood is centered Gaussian, so (3.3) is covered by the preceding argument. The overlap formula follows by splitting the two Gaussian densities at their unique crossing zero. The result is exact at every signal-to-noise ratio and sample size, not only asymptotic.

#### 3.2 Strict Blackwell incompleteness

The overlap erasure experiment Blackwell dominates every experiment of overlap `delta`: on erasure, draw from the normalized common measure; on a revealed identity, draw from its residual law. This is the constructive garbling used in Part II.B.

**Corollary 3.3.** The entire function `b -> R_b(E)`, even including both label orientations, does not determine Blackwell equivalence or characterize the Blackwell ordering. There are strictly Blackwell-ordered experiments having identical robust stopping curves for every `b`.

**Proof.** Use the Gaussian experiment in Corollary 3.2, or the even repeated binary symmetric experiments below, and its overlap-matched erasure experiment. Their curves coincide by Theorem 3.1. The former experiment has mutually absolutely continuous output laws. Any common Markov garbling preserves mutual absolute continuity: if an output event has zero probability under the first law, its transition probability is zero almost everywhere under that law, hence also under the equivalent second law. An erasure experiment with `0< delta<1` has an output revealing identity one that has positive first-law probability and zero second-law probability. It therefore cannot be obtained by garbling the former experiment. The known dominance is strict. QED.

This failure is caused by taking an adversarial infimum over reward laws. In contrast the complete family of actual two-arrival task values detects the whole binary Bayes-risk curve. Specifically, `c_E<=c_F` pointwise if and only if the optimal value under `E` is at least that under `F` for every admissible two-arrival reward pair. The forward implication follows by integrating the Bayes regret identity. For the reverse implication, given any positive `(u,v)`, choose `b< x<1` and a sufficiently small scale `a>0`; put first-law mass `au/(x-b)` and second-law mass `av/(1-x)` at `x`. Ensure the masses are less than one and the second mean contribution is less than `b`, then complete at one first-law value above one and one second-law value in `[0,b]`. There is only this common conflict location, both known-order extras are zero, and the value difference is exactly `-a(c_E(u,v)-c_F(u,v))/2`. Thus any strict risk violation is witnessed by two two-point reward laws. This last embedding is a direct application of binary decision theory; the novel structural content here is the exact robust-curve equality characterization and its strict incompleteness.

### 4. Exact parity law for repeated binary symmetric observations

Let the identity be observed through `k>=1` conditionally independent BSC observations, each with crossover `epsilon` where `0< epsilon<1/2`. The full vector is observed before deciding on the first reward; the arrival process still contains two rewards. Write `E_k` for this experiment and

\[
 \ell=\log\frac{1-\epsilon}{\epsilon}>0,\qquad
 \kappa=2\sqrt{\epsilon(1-\epsilon)}\in(0,1),
 \qquad \delta_k=c_{E_k}(1,1).
\]

**Theorem 4.1 (all-sample exact law).** For every `0< b<1`,

\[
 C_b^*(E_k)=
 \begin{cases}
 \delta_k(\sqrt b-b),& k\text{ even},\\[3pt]
 \displaystyle\delta_k\frac{1-b}{1+\kappa/\sqrt b},& k\text{ odd}.
 \end{cases}
 \tag{4.1}
\]

In the even case a single common conflict location `x=sqrt(b)` suffices asymptotically. In the odd case the only active likelihood rays are the two central rays `exp(ell)` and `exp(-ell)`; two reciprocal conflict locations from (2.2) give sharp witnesses. They are distinct, and a single common conflict location cannot attain the worst conflict supremum.

**Proof.** The experiment is symmetric by complementing every bit. Its likelihood-ratio breakpoints are

\[
 z_j=(2j-k)\ell,\qquad 0\le j\le k.
\]

Its Hellinger affinity is `B=kappa^k`. Under the Hellinger-tilted law the bits are independent fair bits; hence `L=(2J-k)ell` for `J~Binomial(k,1/2)`. At breakpoint `z_j`, (3.3) becomes

\[
 h_{E_k}(z_j)
 =\kappa^k2^{-k}
   \sum_{a=0}^k\binom{k}{a}\rho^{|a+j-k|},
 \qquad \rho=e^{-\ell}\in(0,1).
 \tag{4.2}
\]

The sequence in (4.2) is symmetric about `k/2` and decreases away from its central index or central two indices. For completeness, convolution preserves symmetric unimodality here by a direct layer decomposition. A symmetric unimodal finite sequence is a nonnegative combination of indicators of its centered consecutive index intervals. The convolution of such an interval `[a,b]` with `rho^|j|` has one-step difference `rho^|j-a|-rho^|j-b-1|`, which is nonnegative on the left side of the center and nonpositive on the right. The mixture preserves these inequalities. Apply this to the symmetric unimodal binomial coefficients. The denominator `cosh(z_j/2)+b^(-1/2)` increases with `|z_j|`. Therefore the ratio in (2.1), restricted to the breakpoints, is maximized at the central breakpoint(s). The finite-channel reduction after Theorem 2.1 shows that no intermediate likelihood ratio can improve the maximum.

If `k` is even the central breakpoint is zero, with `h(0)=delta_k`, giving the first line of (4.1).

If `k` is odd the central breakpoints are `+ell` and `-ell`. Symmetry of the tilted distribution and the absence of any log-likelihood value strictly between `-ell` and `ell` imply

\[
 h_{E_k}(\ell)=h_{E_k}(-\ell)
 =\cosh(\ell/2)\,h_{E_k}(0)
 =\frac{\delta_k}{\kappa}.
 \tag{4.3}
\]

Indeed pair the atoms at `L=t` and `L=-t`, with `t>=ell`, and use

\[
 \tfrac12\{e^{-(t+\ell)/2}+e^{-(t-\ell)/2}\}
 =\cosh(\ell/2)e^{-t/2}.
\]

Inserting (4.3) in (2.1) gives the second line. Sharpness follows from the reciprocal-ray construction. In the odd case no positive-conflict equality can occur away from the two central minimizing ray/location pairs: the finite cone interpolation is strict unless every positive component has its minimizing location, and the two locations differ. At either of these pairs the two resource costs are unequal; reciprocal pairs swap those costs. Saturating both resource bounds therefore requires both locations. The compact normalized one-location feasible set yields a strict gap from the full supremum, as in the single-signal BSC argument in Part II.C. QED.

#### 4.1 Zero classification gain, strict stopping gain

The overlap is explicitly

\[
 \delta_k=2\Pr\{Z_k>k/2\}+\Pr\{Z_k=k/2\},
 \qquad Z_k\sim\operatorname{Binomial}(k,\epsilon),
 \tag{4.4}
\]

with the tie probability zero for odd `k`.

**Corollary 4.2.** For every `m>=1`,

\[
 \delta_{2m}=\delta_{2m-1},
 \qquad
 R_b(E_{2m})>R_b(E_{2m-1})\quad(0< b<1).
 \tag{4.5}
\]

Thus the extra observation at every even sample count has zero value for optimal equal-prior identity classification and strictly positive value for worst-law stopping at every nontrivial mean ratio. Its exact gain is

\[
 R_b(E_{2m})-R_b(E_{2m-1})
 =\frac{\delta_{2m}}2
   \left\{\frac{1-b}{1+\kappa/\sqrt b}-(\sqrt b-b)\right\}>0.
 \tag{4.6}
\]

**Proof of the overlap identity.** Write `Z_(2m)=T+B`, where `T~Binomial(2m-1,epsilon)` and `B~Bernoulli(epsilon)` are independent. Expand (4.4). The difference `delta_(2m)-delta_(2m-1)` is

\[
 \epsilon\Pr\{T=m-1\}-(1-\epsilon)\Pr\{T=m\}=0,
\]

because the two central binomial coefficients are equal. The strict stopping inequality follows from `kappa<1` and (4.1). QED.

#### 4.2 Exact optimization over the mean ratio

For even `k`,

\[
 1-\inf_b R_b(E_k)=\delta_k/8,
\]

uniquely at `b=1/4`. For odd `k`, let `t_k=t_epsilon` be the unique positive root of

\[
 \kappa(1-3t^2)-2t^3=0.
 \tag{4.7}
\]

This root is in `(0,1/2)` and does not depend on the odd sample count. Then

\[
 1-\inf_b R_b(E_k)
 =\delta_k\,q(\kappa),\qquad
 q(\kappa)=\frac{t_epsilon(1-t_epsilon^2)}{2(t_epsilon+\kappa)},
 \tag{4.8}
\]

uniquely at `b=t_epsilon^2`. Differentiating `t(1-t^2)/(t+kappa)` gives (4.7); its derivative numerator is strictly decreasing on `t>0`, positive at zero and negative at `1/2` for `kappa<1`. The endpoint limits are zero. One has `1/8< q(kappa)<1/2`, with limits `1/8` as `epsilon` tends to `1/2` and `1/2` as `epsilon` tends to zero.

Consequently the ratio of the worst stopping losses at sample counts `2m` and `2m-1` is the fixed factor `1/[8q(kappa)]`, independent of `m`, even though their identity classification errors coincide. This is an exact finite-sample statement.

#### 4.3 Hard-decision compression

Symmetric majority voting, with an independent fair tie break, compresses the `k` observations to a BSC with crossover `delta_k/2`. At even `k`, full data have worst stopping loss `delta_k/8`. Since `delta_k` tends to zero for fixed `epsilon<1/2`, the single-signal BSC formula in Part II.A gives compressed worst stopping loss asymptotic to `delta_k/2`. Therefore

\[
 \frac{\text{worst loss after majority compression}}
      {\text{worst loss from the full even-length observation vector}}
 \longrightarrow4\qquad(k\to\infty,\ k\text{ even}).
 \tag{4.9}
\]

The classification error is identical before and after this optimal classifier. The conclusion concerns relative stopping loss, not a nonvanishing absolute payoff difference; both losses vanish.

### 5. Summary and scope

Part II establishes the exact Bayes regret identity, two resource constraints, the scale-and-complete construction, the finite-channel scalar dual formula, and overlap-matched erasure dominance. The present part derives:

1. The exact symmetric-experiment formula (2.1), valid for arbitrary standard-Borel signal spaces.
2. The necessary-and-sufficient all-mean erasure-equivalence criterion (3.2), with a broad continuous sufficient class.
3. Explicit strictly Blackwell-ordered experiments with identical entire robust stopping curves, while actual task values retain the full binary Bayes comparison.
4. The exact repeated-BSC parity law at every sample size and every mean ratio, including sharp support structure.
5. A quantified family of zero-classification-gain/positive-stopping-gain observations and the factor-four hard-classifier compression loss.

The results of this part concern two reward arrivals with an arbitrarily rich identity experiment. The multistage information theorems in Part I apply to their explicitly stated exceptional-item family. Arbitrary independent reward families with three or more arrivals remain outside the characterization.

### 6. Complete one-location versus two-location transition

Theorem 2.1 gives a precise criterion for when one common conflict value suffices. This sharpens the example in Part II.C showing that one conflict value can fail.

**Theorem 6.1.** Fix a symmetric experiment `E`, positive overlap `delta`, and `0< b<1`. The unrestricted worst-law conflict value can be approached using only one common conflict location if and only if zero is a maximizer in (2.1). If zero is not a maximizer, the supremum among laws with at most one common conflict location is strictly smaller than `C_b^*(E)`. Two reciprocal locations always suffice asymptotically.

**Proof.** If zero is a maximizer, the construction in Theorem 2.1 at `r=1` uses `x=sqrt(b)` and one common location. Conversely, the one-location resource optimization is the compact maximization

\[
 \max_{b\le x\le1}
 c_E\left(x-b,\frac{b(1-x)}x\right),
 \tag{6.1}
\]

because both resources may be saturated, and `c_E` is coordinatewise nondecreasing. A maximizing nonzero conflict requires `b< x<1`. If its value equaled `C_b^*`, all inequalities in (2.3) and the resource average bound would be equalities. Its location would therefore equal the unique minimizer `x_r`, and its two resource costs per conflict would both equal `m_r`. But

\[
 A_r-B_r=\frac{r-1}{c_E(r,1)(1-b)},
\]

which vanishes exactly at `r=1`. This would make zero a maximizer in (2.1), a contradiction. Compactness of (6.1) upgrades nonattainment of equality to a strict supremum gap. The same conclusion applies to the original reward-law ratios through the regret identity in Part II and completion construction. QED.

Define an extended threshold

\[
 \tau_E=\inf_{\{z:h_E(z)>\delta\}}
 \frac{\delta\cosh(z/2)-h_E(z)}{h_E(z)-\delta},
 \tag{6.2}
\]

with the infimum of the empty set equal to `+infinity`.

**Corollary 6.2.** A single conflict location suffices exactly when

\[
 b^{-1/2}\le\tau_E.
 \tag{6.3}
\]

Thus there is at most one transition in the mean ratio: if `tau_E>1` is finite, one location suffices for `b>=tau_E^(-2)` and two are necessary for `b< tau_E^(-2)`; if `tau_E<=1`, two are necessary at every `b` in `(0,1)`; and if `tau_E=infinity`, one suffices at every `b`.

To verify the criterion, zero maximizes (2.1) precisely when

\[
 h_E(z)(1+t)\le\delta\{\cosh(z/2)+t\}
 \quad\text{for all }z,\qquad t=b^{-1/2}.
\]

The inequality is automatic where `h_E(z)<=delta`, and elsewhere is exactly `t` bounded by the expression in (6.2). Equality at the infimum is allowed; strict violation for `t>tau_E` follows from the definition of infimum. Also `tau_E>=0`: symmetry and concavity imply that `delta/2` is a supergradient of `r -> c_E(r,1)` at one, so `c_E(r,1)<=delta(r+1)/2`, or `h_E(z)<=delta cosh(z/2)`. This supergradient claim follows directly by reflecting the one-sided slopes under `c_E(r,1)=r c_E(1/r,1)`; their sum is `delta`, and the left slope is at least the right slope.

#### 6.1 A rational interior transition

Consider a signal mechanism whose public mode bit chooses, independently of identity, an anonymous signal with probability `1/10`, and a BSC of crossover `1/10` with probability `9/10`. Its risk function is

\[
 c(u,v)=\frac1{10}\min(u,v)
       +\frac9{10}\left\{
          \min(9u/10,v/10)+\min(u/10,9v/10)
        \right\}.
 \tag{6.4}
\]

The three likelihood rays are `1/9,1,9`. At one the profile is `delta=7/25`; at either outer ray the normalized profile is `1/3` and the corresponding hyperbolic cosine is `5/3`. The exact entire frontier is therefore

\[
 C_b^*=(1-b)\max\left\{
 \frac7{25(1+b^{-1/2})},
 \frac1{5+3b^{-1/2}}
 \right\}.
 \tag{6.5}
\]

The two branches cross at `b=4/25`. A single common conflict location `sqrt(b)` suffices for every `b>=4/25`; for every `0< b<4/25`, two different common conflict values are necessary, and the reciprocal-ray construction attains the limiting optimum. The transition is exact and occurs strictly inside the original parameter domain. It is not an optimization over an arbitrarily chosen smaller policy family.

## Part IV. Regular repeated experiments and the whole two-reward mean curve

### 1. Model and explicit analytic assumption

Let `P,Q` be two mutually absolutely continuous signal laws with positive densities `p,q` relative to a common dominating measure. Define

\[
 Z(s)=\int p^s q^{1-s},\qquad 0\le s\le1.
\]

Suppose an interior `alpha` in `(0,1)` minimizes `Z`, and the Hellinger-type tilted law

\[
 d\nu=Z(\alpha)^{-1}p^\alpha q^{1-\alpha}\,d\mu
\]

has log likelihood `L=log(p/q)` of mean zero and variance `sigma^2` in `(0,infinity)`. Set `C=-log Z(alpha)>0`. These are the ordinary Chernoff tilt and Chernoff information; they are classical inputs, not new definitions of information.

For `S_k=L_1+...+L_k` under independent draws from `nu`, assume that, for all sufficiently large `k`, `S_k` has a density `f_k` satisfying:

\[
 \sup_{s\in\mathbb R} f_k(s)
 \le\frac{1+o(1)}{\sigma\sqrt{2\pi k}},
 \tag{A1}
\]

and, uniformly on every compact real interval,

\[
 f_k(s)=\frac{1+o(1)}{\sigma\sqrt{2\pi k}}.
 \tag{A2}
\]

The familiar uniform density local limit theorem implies these two conditions. We use only (A1)-(A2), stated explicitly rather than silently assuming them from a central limit theorem. In Section 4 they are verified directly by Gamma densities and Stirling's formula. The finite-alphabet BSC experiments in Part III do not satisfy these density conditions; their exact parity law demonstrates a genuine lattice obstruction to the conclusion below.

Let `E^k=(P^k,Q^k)` be the experiment consisting of `k` conditionally independent identity observations. Let `R_b(E^k)` be the two-reward robust stopping ratio for two independent reward laws of means `(1,b)`. Define

\[
 C_b^*(E^k)=2(1-R_b(E^k)),\quad
 \delta_k=\int\min(dP^k,dQ^k),\quad
 B_k=\frac{e^{-kC}}{\alpha(1-\alpha)\sigma\sqrt{2\pi k}}.
 \tag{1.1}
\]

### 2. Uniform power-law envelope of the Bayes risk

**Lemma 2.1.** Under (A1)-(A2), with

\[
 c_k(u,v)=\int\min(u\,dP^k,v\,dQ^k),
\]

one has

\[
 c_k(u,v)\le(1+o(1))B_k u^\alpha v^{1-\alpha}
 \quad\text{uniformly for all }u,v\ge0.
 \tag{2.1}
\]

For every fixed compact set of positive likelihood ratios `u/v`, the quotient of the two sides without the `1+o(1)` tends to one uniformly. In particular `delta_k/B_k -> 1`.

**Proof.** Define the integrable kernel

\[
 g_\alpha(t)=
 \begin{cases}e^{(1-\alpha)t},&t\le0,\\e^{-\alpha t},&t\ge0.\end{cases}
\]

Its integral is `1/[alpha(1-alpha)]`. For `r>0`, a direct change of measure gives

\[
 \frac{c_k(r,1)}{r^\alpha}
 =e^{-kC}\int g_\alpha(t)f_k(t-\log r)\,dt.
 \tag{2.2}
\]

The uniform density upper bound (A1) gives (2.1) for `u,v>0`; on the axes the risk is zero and the inequality holds by continuity. For `log r` in a fixed compact interval, split the integral into `|t|<=M` and its complement. On the bounded part use (A2); the uniform upper bound (A1) controls the complementary integral by the integrable tail of `g_alpha`. First let `k` tend to infinity, then let `M` grow. Homogeneity proves the stated compact-ratio conclusion. QED.

### 3. Exact operational prefactor, full mean curve, and optimizing geometry

For `0< b<1`, define

\[
 M_\alpha(b)=\max_{b< x<1}
 (x-b)^\alpha
 \left\{\frac{b(1-x)}x\right\}^{1-\alpha}.
 \tag{3.1}
\]

The maximizer is unique and equals

\[
 x_\alpha(b)=
 \frac{2\alpha-1+
 \sqrt{(1-2\alpha)^2+4\alpha(1-\alpha)b}}
 {2\alpha}.
 \tag{3.2}
\]

The function extends continuously to `[0,1]` with zero endpoint values and satisfies `M_alpha=M_(1-alpha)`.

**Theorem 3.1.** Under the hypotheses of Section 1,

\[
 \sup_{0< b<1}\left|
 \frac{C_b^*(E^k)}{\delta_k}-M_\alpha(b)
 \right|\longrightarrow0.
 \tag{3.3}
\]

Thus the leading robust stopping loss is not determined by Chernoff information alone: after normalizing by the actual equal-prior classification overlap, its complete limiting mean curve is determined by the Chernoff tilt `alpha`.

**Proof.** Use the two-resource formulation. Write first resource density `a=p_reward` and second resource density `d=xq_reward/b` relative to any common measure on `(b,1)`. The conflict arguments are `(x-b)a` and `[b(1-x)/x]d`, and the two resource integrals are at most one. Lemma 2.1 and Holder's inequality give

\[
 \begin{aligned}
 C_b^*(E^k)
 &\le(1+o(1))B_k
 \sup_{b< x<1}\left[(x-b)^\alpha
       \left\{\frac{b(1-x)}x\right\}^{1-\alpha}\right]
 \int a^\alpha d^{1-\alpha}\\
 &\le(1+o(1))B_k M_\alpha(b).
 \end{aligned}
 \tag{3.4}
\]

The error in this upper bound is uniform in `b` because Lemma 2.1 is uniform in both risk arguments.

For a lower bound, allocate both resource masses one at `x=x_alpha(b)`. Equivalently, allocate first-law mass one and second-law mass `b/x` there in the limiting resource problem. The scale-and-complete construction yields actual finite reward laws approaching conflict

\[
 c_k\left(x_\alpha(b)-b,
          \frac{b(1-x_\alpha(b))}{x_\alpha(b)}\right).
\]

On every compact subinterval of `0< b<1`, the ratio of these two positive arguments ranges over a compact set. Lemma 2.1 therefore gives the matching lower bound uniformly on that subinterval. For the endpoints, `M_alpha(b)->0`: as `b->1`, both base factors in (3.1) are bounded by `1-b`; as `b->0`, split at `x=sqrt(b)` to bound the product by either `b^(alpha/2)` or `b^((1-alpha)/2)`. The uniform upper bound (3.4), nonnegativity, and `delta_k/B_k->1` extend the uniform convergence to the entire interval.

Differentiating the logarithm of (3.1) in `x` gives

\[
 \alpha x(1-x)=(1-\alpha)(x-b).
\]

Its unique root in `(b,1)` is (3.2). The change of variables `x -> b/x` interchanges the two factors, proving `M_alpha=M_(1-alpha)`. QED.

**Corollary 3.2 (global exact prefactor).** The maximum of `M_alpha` is unique in `b` and equals

\[
 \max_b M_\alpha(b)
 =\alpha^{2\alpha}(1-\alpha)^{2(1-\alpha)},
 \qquad b_*=\alpha(1-\alpha),\quad x_*=\alpha.
 \tag{3.5}
\]

Consequently

\[
 1-\inf_{0< b<1}R_b(E^k)
 \sim
 \frac{\alpha^{2\alpha}(1-\alpha)^{2(1-\alpha)}}
 {2\alpha(1-\alpha)\sigma\sqrt{2\pi k}}\,e^{-kC}.
 \tag{3.6}
\]

Any sequence of mean ratios whose normalized losses approach the maximal constant must converge to `alpha(1-alpha)`.

**Proof.** Optimize the two-variable expression in (3.1). For fixed `x`, its unique maximizer in `b` is `b=(1-alpha)x`. Substituting leaves

\[
 \alpha^\alpha(1-\alpha)^{1-\alpha}
 x^\alpha(1-x)^{1-\alpha},
\]

whose unique maximum is at `x=alpha`. Uniform convergence in Theorem 3.1 and compactness with zero endpoint limits prove the remaining assertions. QED.

At `alpha=1/2`, the exact limiting curve is `sqrt(b)-b` and the loss/overlap constant is `1/8`. For `alpha` approaching either endpoint, the latter constant approaches `1/2`. The universal overlap interval proved in Part II.B is thus reflected by a continuously varying leading operational constant within regular repeated experiments.

#### 3.1 Data requirement

Writing the coefficient of `e^(-kC)k^(-1/2)` in (3.6) as `K`, let `k_eta` be the least integer sample size for which the worst stopping loss is at most `eta`. More observations Blackwell dominate fewer observations, so this threshold is well-defined for small `eta`. Then

\[
 k_\eta=
 \frac{\log(1/\eta)-\tfrac12\log\log(1/\eta)
       +\log K+\tfrac12\log C}{C}+O(1).
 \tag{3.7}
\]

The bounded error includes the inevitable integer rounding. To justify it, take logarithms in (3.6), insert the proposed real-valued solution, and use the monotonicity of loss plus constant upper and lower multiplicative bounds valid for sufficiently large `k`. No claim of a universal zero-rounding `o(1)` remainder is made.

### 4. A complete asymmetric application: exponential signal laws

Let the two identity signal laws be exponential with rates `R` and `1`, where `R>1`. Their densities on `[0,infinity)` are `p(x)=R exp(-Rx)` and `q(x)=exp(-x)`. Set

\[
 \lambda=\frac{R-1}{\log R},\qquad
 \alpha=\frac1{\log R}-\frac1{R-1}\in(0,1/2),
 \qquad \sigma=\log R,
 \qquad C=\log\lambda-\alpha\log R.
 \tag{4.1}
\]

These are exact. Indeed

\[
 Z(s)=\frac{R^s}{1+s(R-1)},
\]

whose logarithmic derivative vanishes uniquely at (4.1). Under the tilted law, `X` is exponential of rate `lambda`, and

\[
 L=\log R-(R-1)X
\]

has mean zero and variance `(log R)^2`. For `k` tilted samples, write `Y~Gamma(k,1)`. Then

\[
 S_k=\sigma(k-Y),\qquad
 f_k(s)=\frac1\sigma
 \frac{(k-s/\sigma)^{k-1}e^{-(k-s/\sigma)}}{\Gamma(k)}
\]

for `s< k sigma`, and zero otherwise. The Gamma density has maximum at `k-1` for `k>1`. Stirling's formula at that mode proves (A1), while the same formula with fixed bounded `s` proves (A2) uniformly on compact intervals. Thus all hypotheses used in Theorem 3.1 are verified for this family, rather than left as an unverified local-limit assumption.

As `R` ranges continuously from one to infinity, `alpha` decreases continuously from `1/2` to zero. It is strictly decreasing because

\[
 \alpha'(R)=-\frac1{R(\log R)^2}+\frac1{(R-1)^2}<0,
\]

where `(R-1)/sqrt(R)>log R` follows by writing `R=exp(t)` and using `2sinh(t/2)>t` for `t>0`. Reversing the two laws changes `alpha` to `1-alpha`. Together with the symmetric Gaussian case, these regular continuous experiments realize every normalized leading stopping-loss constant in `[1/8,1/2)`, and approach the upper endpoint `1/2`. They realize every tilt in `(0,1)`.

### 5. An exact orientation invariance

For any binary experiment, not necessarily symmetric, the robust frontier is unchanged by swapping its two signal laws:

\[
 R_b(P,Q)=R_b(Q,P).
 \tag{5.1}
\]

This explains the symmetry `M_alpha=M_(1-alpha)` and removes any need to compute two robust orientations separately. It does not say fixed reward-instance values are orientation-invariant.

**Proof.** In the two-resource formulation, write the two finite resource measures as `a(dx)` and `d(dx)=xQ_reward(dx)/b`. Their masses are at most one, and the objective is

\[
 \int c\left((x-b)a(dx),\frac{b(1-x)}x d(dx)\right)
\]

with the usual density interpretation relative to `a+d`. The involution `phi(x)=b/x` swaps the two coefficient functions:

\[
 \phi(x)-b=\frac{b(1-x)}x,
 \qquad \frac{b(1-\phi(x))}{\phi(x)}=x-b.
\]

Push `d` forward to the first resource, push `a` forward to the second, and replace `c(u,v)` by the reversed risk `c(v,u)`. The objective and resource bounds are unchanged. Apply the involution twice and use the exact resource reduction. QED.

## Part V.A. Anonymous heterogeneous rewards and the sharp three-item family constant

### 1. An arbitrary-length independent family

Fix n=N+1>=2, 0< x<1, 0< delta<1, and q_1,...,q_N in (0,1). All rewards are independent. The exceptional reward X equals x with probability alpha=1-delta and H=x+(1-x)/delta with probability delta. Regular reward i equals x with probability q_i and zero otherwise. Items arrive in a uniform random permutation. The decision maker knows all laws and observes rewards and time, but not identities, and may choose at most one reward.

Every known-order optimal value, the worst known-order benchmark W, and the expected offline maximum are exactly one. Indeed, X>=x>=Y_i pathwise, so the offline maximum is X, with mean one; an identity-aware decision maker can attain it by selecting X in every order. The loss in this family is therefore entirely an observation restriction.

Let K be the number of positive regular rewards, with probabilities f_k, 0<=k<=N, and put g_k=f_k/binom(N,k). The generating polynomial of f is the product of (1-q_i)+q_i s. Newton's classical inequalities imply g_k^2>=g_{k-1}g_{k+1}. We attribute this coefficient inequality to Newton, not to the present work. All g_k are strictly positive under the displayed open parameter restrictions.

#### Theorem H1 (exact optimal threshold for heterogeneous rewards)

Suppose the current observed reward is x and, including this reward, the history contains r>=1 positive rewards and z zeros, leaving m=n-r-z items. Define

    pi_0(r,z) = g_{r-1}/sum_{ell=0}^m binom(m,ell) g_{r-1+ell}.

The following policy is optimal among all measurable randomized policies: accept H immediately, reject zero, and accept x exactly when

    pi_0(r,z) >= (1-x)/(1-x+alpha*x*r).                    (H1)

At equality either action is optimal. The rule depends on the heterogeneous probabilities through the full normalized count law, not merely through their sum. It applies to every n; its state has only two integer coordinates. Once (H1) holds, it holds after every subsequent zero or positive ordinary observation.

The same conclusion applies to an independent exceptional reward and any exchangeable binary regular vector whose count law has positive log-concave normalized coefficients g. The independent Bernoulli case is the original independent-reward model. The exchangeable extension is stated separately and does not assert independence of the regular rewards.

##### Proof

Random permutation makes every binary regular word with a fixed count equally likely. For a prescribed history with r positives and z zeros, define

    a(r,z) = E[(K)_r (N-K)_z]/(N)_{r+z},

where (u)_j is the falling factorial, and use a=0 for negative indices or r+z>N. Its unconditional probability, when it contains no H, is

    w(r,z) = [m a(r,z) + alpha*r a(r-1,z)]/n.            (H2)

The two summands correspond to X still unobserved and to X occupying one of the r observed positive positions. This identity also proves that the posterior depends only on (r,z), not the order of the earlier zeros and positives.

Compare accepting the current x with the feasible policy that waits for the next strictly positive reward, if any, and then accepts it. Conditional on K and on X still being unobserved, there are K-r remaining positive regular items. The exceptional item is first among future positives with probability 1/(K-r+1). The mean reward of the next-positive policy is consequently

    x+(1-x)/(K-r+1),

because delta(H-x)=1-x. If X has already appeared, the same policy yields x except when K=r-1, when all future rewards are zero. Subtracting the payoff of acceptance, multiplying by the history probability and using (K)_r/(K-r+1)=(K)_{r-1}, together with (N)_{r+z}=m(N)_{r+z-1}, shows that the sign of continuation minus acceptance is the sign of

    (1-x) sum_{k>=r} f_k (k)_{r-1}(N-k)_z
       - alpha*x*r f_{r-1}(r-1)!(N-r+1)_z.            (H3)

All factors removed are positive on reachable histories. Normalize the coefficients in (H3). The conditional mass on k=r-1 is pi_0(r,z), by the identity

    binom(N,k) binom(k,r-1) binom(N-k,z)
      = binom(N,r-1) binom(N-r+1,z)
        binom(N-r+1-z,k-r+1).

Thus the sign in (H3) is the sign of (1-x)(1-pi_0)-alpha*x*r*pi_0, giving (H1) for the one-step comparison.

It remains to prove that the one-step comparison is globally valid. Write the reciprocal of pi_0 as sum_{ell=0}^m binom(m,ell)g_{r-1+ell}/g_{r-1}. After a zero, m decreases by one, so this sum cannot increase. After an x, m also decreases by one and r increases by one. Log-concavity makes every ratio g_{r+ell}/g_r no larger than g_{r-1+ell}/g_{r-1}; hence the sum again cannot increase. The right side of (H1) decreases with r. The acceptance set is therefore closed under all subsequent observations other than H, where acceptance is already optimal.

Backward induction now proves optimality. In a state outside the acceptance set, waiting for the next positive has strictly greater value than acceptance, so optimal continuation does also. In a state inside the set, every future positive state is also inside. By induction the optimal future policy accepts the next positive; its value is exactly the quantity compared in (H3), and does not exceed x. Terminal states satisfy the same assertion. Zero can be rejected and H accepted because rewards are nonnegative and H is the pathwise maximum. This proves the theorem. Boundary probabilities q_i=0 or 1 can be handled separately by finite-experiment continuity; no division by zero is intended in (H1).

#### A second, independent exact computation

Let F(r,z) be the unconditional probability weight of a prescribed binary history times its optimal future reward. Set F(r,z)=0 at r+z=n. With a,w from (H2), backward recursion is

    F(r,z) = (1-alpha*x)a(r,z)/n
             + max{x w(r+1,z), F(r+1,z)} + F(r,z+1).  (H4)

The first term is the next-item jackpot probability times H, since delta*H=1-alpha*x. The maximum is the ordinary positive transition; the final term is the zero transition. The required optimal value is F(0,0). Formula (H4) needs neither Newton's inequalities nor the monotone-policy proof, and supplies an independent finite verification route. It remains valid at delta=0 as the limit of finite-experiment values, not as a purported probability distribution with an infinite atom.

### 2. Rare-jackpot limits and an exact heterogeneous three-item optimum

#### Lemma H2 (uniform rare-jackpot approximation)

For fixed x and regular count law, write A_delta for the optimal value and A_0 for its limit at delta down to zero. Then

    0 <= A_delta-A_0 <= delta*x.                      (H5)

Moreover A_delta is nondecreasing and convex in delta on [0,1).

Proof. A policy always accepts H. Couple its decisions on all ordinary paths to a path in which the exceptional reward is x. Write tau for its ordinary stopping position (infinity if it never accepts) and J for the exceptional position. Before a jackpot appears, these decisions are identical. The exact expected payoff of this fixed policy is

    E[x*1{tau< infinity} + (1-x)*1{tau>=J}
        + delta*x*1{tau=infinity}].                 (H6)

To verify the formula, split into tau< J, J<=tau< infinity, and tau=infinity and use delta*H=1-x+delta*x. Its slope in delta lies in [0,x]. Maximizing over all binary policies proves (H5), monotonicity, convexity and existence of A_0. The finite tree has finitely many deterministic policies, while randomization does not increase an expected payoff. No limiting interchange over unbounded outcomes is needed.

#### Theorem H3 (three-item minimum over all heterogeneous Bernoulli probabilities)

For n=3 in the independent family of Section 1,

    inf_{x,q_1,q_2,delta in (0,1)} A_delta/W
      = (709+73 sqrt(73))/1536
      = 0.867651219666... .                          (H7)

The infimum is approached as delta tends to zero, at the homogeneous regular probabilities

    q_1=q_2=(11-sqrt(73))/8,
    x=(3 sqrt(73)-9)/32.

This is an exact optimum for the stated full heterogeneous family. It is not claimed to be the optimum over arbitrary three independent reward distributions.

##### Proof

By (H5) it suffices to minimize A_0. Let s=q_1+q_2 and t=q_1 q_2. The feasible region is 0<=s<=2 and max(0,s-1)<=t<=s^2/4. Boundary cases are included by continuity. The count probabilities are f_0=1-s+t, f_1=s-2t, f_2=t.

At the first ordinary positive, the acceptance threshold for x is c=s-t. At the second arrival after a previous zero it is a=(s-2t)/(2-s); after a previous positive it is b=t/(s-t). The endpoints where a denominator vanishes follow by continuity. Newton's inequality f_1^2>=4 f_0 f_2 gives b<=a, and direct algebra gives a<=c. Thus A_0 is affine on the four intervals cut out by b,a,c; its minimum over x is at one of those three breakpoints, or at an endpoint with value one.

For direct verification, the four expressions, in increasing x order, are

    1-(2-s)x/3,
    1-t/3+(2s-t-2)x/3,
    1-s/6+(3s-2t-2)x/6,
    1-s/2+t/3+(s/2-t/3)x.

They follow either by (H4) or by adding the gains from accepting at the two second-stage histories and then at the first stage. They agree at the displayed boundaries. The losses 1-A_0 at those boundaries are respectively

    L_b = t(2-s)/[3(s-t)],
    L_a = 2(s-t)(1-s+t)/[3(2-s)],
    L_c = (1-s+t)(3s-2t)/6.                         (H8)

For L_b, increasing t for fixed s increases the expression. Substitution t=s^2/4 and one derivative give its maximum (6-4 sqrt(2))/3.

For L_a, put u=s-t. If s<=2-sqrt(2), use u(1-u)<=1/4 to bound it by 1/(6 sqrt(2)). If s>=2-sqrt(2), then u>=s-s^2/4>=1/2, so u(1-u) is largest at the smallest feasible u, namely t=s^2/4. With q=s/2 this gives q(2-q)(1-q)/3, whose maximum is 2/(9 sqrt(3)), at q=1-1/sqrt(3). This latter maximum is the larger bound.

For L_c, its unrestricted quadratic maximum in t is (s+2)^2/48. When s<=4/9 this is at most 121/972<1/8. When s>=4/9, its derivative in t is (5s-4t-2)/6, at least (5s-s^2-2)/6>0 throughout the feasible region. Hence its maximum is again at t=s^2/4. The resulting loss is q(1-q)^2(3-q)/3. Its derivative is (1-q)(4q^2-11q+3)/3, and the unique interior maximum is at q=(11-sqrt(73))/8. Its value is (827-73 sqrt(73))/1536, larger than the maxima of L_b and L_a. Subtracting from one proves (H7). The value x=c=2q-q^2 is precisely the stated x. Formula (H5) supplies finite-delta approximations.

### 3. Heterogeneity cannot in general be removed by equalizing means

Although the three-item global minimum in Theorem H3 is homogeneous, a fixed-mean smoothing principle is false. For x=4/5, delta=0 and regular probabilities (1/40,27/40), their sum is 7/10 and the optimal rule accepts the first positive. The exact value is

    1-(1-x)(s/2-t/3) = 1-(1/5)(7/20-9/1600)
                     = 7449/8000.

After equalizing to (7/20,7/20), the value is

    1-(1/5)(7/20-49/1200) = 5629/6000.

The difference is 169/24000>0: equalization increases the optimal anonymous value. Both inequalities persist for sufficiently small positive delta by (H5). Thus the full count-law dependence in Theorem H1 cannot generally be replaced by a monotone claim based only on the sum of regular probabilities. An independent exact-rational computation verifies both fractions.

### 4. Smooth, atomless counterexamples with a controlled error

#### Theorem H4 (identity-preserving smoothing)

Let any independent finite-support reward experiment have supports whose distinct numerical values are separated by more than eta>0. Add to each reward an independent noise eta U_i, where every U_i has the same distribution supported in [0,1], independent of rewards, identities and order. Let A,W be the original optimal identity-blind value and worst known-order optimum, and let A_eta,W_eta be the corresponding quantities after smoothing. Then

    A <= A_eta <= A+eta,
    W <= W_eta <= W+eta.                            (H9)

Proof. Disjoint shifted support intervals let the observer recover the original reward from a smoothed observation. Ignoring the added noise and using an original optimal policy proves the lower bound for A. Conversely, an original-model algorithm can simulate any smoothed-model policy by independently generating U_i when each item arrives. These noises have the correct conditional law and contain no identity information beyond the original observations. The expected original reward of the simulated policy is at most A, while the smoothed selected reward differs by at most eta pathwise. The same argument applies to every known fixed order, and taking a minimum preserves both bounds for W.

Choose a nonnegative C-infinity density supported inside (0,1) for U_i. Each new reward distribution then has a C-infinity density and no atoms, while preserving independence. For the finite n=500 certificate in Part V.B, x=9/20, q_i=2/625 and delta=1/10000 give A<0.824938039 and W=1. Taking eta=1/100000 gives A_eta/W_eta<0.824948039<33/40. All three numerical branches 0,x,H are separated by more than eta. Thus the strict arbitrary-horizon upper example below 0.825 survives smooth atomless rewards. No theorem in this paper claims that 0.825 is the sharp constant for the unrestricted stopping problem.

### 5. Scope, dependencies, and what remains open

The complete all-n rule is for one exceptional reward and binary regular rewards with a shared positive level, with a separate ultra-log-concave exchangeable-count extension. Arbitrary independent reward laws remain outside its classification. The exact three-item optimization covers heterogeneous Bernoulli probabilities within this family. The Poisson and large-n results are derived in Part V.B. Part I extends the policy and loss expression to arbitrary identity experiments. Standard finite Bellman recursion, Newton inequalities, and one-step look-ahead methodology are not claimed as inventions; the new content is the explicit posterior zero-count threshold, its all-history closure, the precise heterogeneous optimum, and the information-preserving smooth transfer in this stopping experiment.

## Part V.B. Explicit iid values, finite witnesses and the Poisson limit

### 1. A family with an exactly constant order-aware benchmark

Fix an integer n>=2 and parameters 0< x,q,delta<1. Write alpha=1-delta and p=1-q. There are n mutually independent nonnegative rewards. The distinguished reward is

    X=x with probability alpha, and X=H=(1-alpha*x)/delta with probability delta.

The other n-1 rewards are independent copies of x*Bernoulli(q). Their order is a uniform random permutation, independent of all rewards. The observer knows the complete family but sees only the arriving numerical values and the time index, not identities. One reward may be irrevocably selected. Denote its optimal expected payoff by A_n(x,q,delta). As in Part II, W is the minimum, over all fixed orders revealed in advance, of the corresponding optimal online payoff.

**Theorem 1 (constant benchmark).** Every fixed revealed order has optimal payoff exactly 1. Consequently W=1 for every member of this family, and A_n itself is its instance-wise competitive ratio.

**Proof.** After the distinguished item, the optimal payoff from any suffix of k ordinary items is x(1-p^k), at most x. Both values of X are at least x, so the Bellman value at X is EX=1. Before X, each ordinary item has value at most x<1, so each preceding Bellman operator preserves the continuation value 1. This works for every position of X and every ordinary-item order. ∎

Thus the family compares hidden identities to the same worst-known-order benchmark as the two-item problem in Part II. It does not change that benchmark to the offline maximum.

### 2. Complete sufficient state and exact optimal policy

No optimal policy stops at zero when there is an item left. At H, accepting is optimal: X is identified by its value and all remaining items are bounded by x< H. Conditional on no H having appeared, the observation history is summarized by r, the number of past observations equal to x, and m, the number of items still to arrive. Necessarily r+m<=n.

The unnormalized posterior denominator is

    D(r,m)=alpha*r+m*q.

Indeed, if X was among the r past positive observations, each of its r possible locations contributes the ordinary history likelihood multiplied by alpha/q. If X has not arrived, each of its m remaining locations contributes that ordinary history likelihood unchanged. Common factors cancel, leaving alpha*r+m*q. This argument uses the complete ordered history; there is no additional dependence on the arrangement of its zeros.

Let F(r,m) be D(r,m) times the optimal conditional future payoff. Set F(r,0)=0. Conditional transition numerators are q*delta for H, q[alpha(r+1)+(m-1)q] for x, and p[alpha*r+(m-1)q] for zero. They sum to D(r,m). Therefore

    F(r,m) = q(1-alpha*x)
             + q max{x[alpha(r+1)+(m-1)q], F(r+1,m-1)}
             + p F(r,m-1),                                      (2.1)

and A_n=F(0,n)/(nq). All quantities are finite; this is an ordinary finite-support stopping problem for every delta>0.

**Theorem 2 (closed optimal stopping boundary).** Suppose the current observation is x, there were r earlier observations equal to x, and there were m items just before this observation. Accept the current item if and only if

    p^(m-1) >= (1-x)/(1-x+alpha*x(r+1)).                          (2.2)

At equality either action is optimal. This formula describes every reachable history and every n,x,q,delta in the stated range.

**Proof.** Let N(r,m) be the unnormalized payoff of accepting the next strictly positive observation. Direct solution of its linear recurrence gives

    N(r,m)=(1-x+alpha*x*r)(1-p^m)+x*m*q.                        (2.3)

One checks (2.3) at m=0 and substitutes it into
N(r,m)=q(1-alpha*x)+qx[alpha(r+1)+(m-1)q]+pN(r,m-1).
If the current x is rejected and the next positive value is accepted, the advantage over accepting now, in the current positive-branch units, is

    g(r,m)=N(r+1,m-1)-x[alpha(r+1)+(m-1)q]
          =(1-x)-[1-x+alpha*x(r+1)]p^(m-1).                   (2.4)

If g(r,m)>0, rejection is strictly better than acceptance even under this particular continuation policy. If g(r,m)<=0, all future positive-observation states have r'>=r+1 and m'<=m-1. Hence
[1-x+alpha*x(r'+1)]p^(m'-1) >= [1-x+alpha*x(r+1)]p^(m-1),
so their one-step advantages are also nonpositive. Backward induction on the finite number of remaining items now shows that accepting the next positive observation is already the optimal continuation. Thus F(r+1,m-1)=N(r+1,m-1), and accepting now is optimal exactly when g(r,m)<=0. This is (2.2). ∎

The theorem supplies an explicit boundary, rather than leaving the conclusion as an unevaluated partially observed Bellman problem.

### 3. A positive-part formula and exact finite optimization

For each j, let B_j have the binomial law Bin(j,q).

**Theorem 3 (finite explicit value).**

    A_n(x,q,delta)
      = x+(1-x)(1-p^n)/(nq)
        +(1/n) sum_{j=0}^{n-1}
          E[( (1-x)-[1-x+alpha*x(B_j+1)]p^(n-j-1) )_+].       (3.1)

In particular, for fixed q and delta, the value is convex and piecewise affine as a function of x. Its minimum over 0<=x<=1 is achieved at an endpoint or one of the explicit breakpoints

    x=(1-p^(m-1))/(1+[alpha(r+1)-1]p^(m-1)),                  (3.2)

where r>=0, m>=2 and r+m<=n. These are polynomially many candidates, not an enumeration of all stopping rules.

**Proof.** Set E(r,m)=F(r,m)-N(r,m)>=0. From Theorem 2, E(r+1,m-1)=0 whenever g(r,m)<=0. Subtracting the next-positive recurrence from (2.1) therefore gives the linear identity

    E(r,m)=p E(r,m-1)+q E(r+1,m-1)+q[g(r,m)]_+.

Iterate it from (r,m)=(0,n). After j transitions, the number of positive increments has law Bin(j,q); the source at that state is q[g(B_j,n-j)]_+. Divide the resulting identity by nq and substitute (2.3). This proves (3.1). Each summand is the positive part of an affine function of x, proving convexity and (3.2). ∎

The formula also proves that A_n is nondecreasing in delta. Its infimum over 0< delta<1 is the limit A_n(x,q,0), where delta=0 denotes the algebraic limit of finite-support instances, not a distribution with an atom at infinity. Moreover

    0 <= A_n(x,q,delta)-A_n(x,q,0)
      <= delta*x[1+(n-1)q].                                 (3.3)

This follows from the 1-Lipschitz property of positive part in (3.1), E B_j=jq, and p^(n-j-1)<=1.

### 4. The exact three-item extremum within this family

**Theorem 4.** Over the full one-distinguished-item family with n=3,

    inf_{0< x,q,delta<1} A_3(x,q,delta)
      = (709+73 sqrt(73))/1536
      = 0.867651219666783708... .                            (4.1)

It is approached as delta decreases to zero, with

    q=(11-sqrt(73))/8,
    x=(3 sqrt(73)-9)/32.

This is an exact family extremum and an upper bound on the optimal worst-case guarantee over all independent three-item laws. It is not a claimed universal three-item lower bound.

**Proof.** By (3.3), minimize the delta=0 limit. Put p=1-q. Formula (3.1) becomes

    x+(1-x)(1+p+p^2)/3
      +[(1-x-p^2)_+ + p(1-x-p)_+
          +(1-p)(1-x-(1+x)p)_+]/3.                          (4.2)

The three breakpoints are (1-p)/(1+p), 1-p and 1-p^2, in increasing order. Reading the successive slopes in x gives the minimizing choice

    x=(1-p)/(1+p),   0< p<=sqrt(2)-1;
    x=1-p,          sqrt(2)-1<=p<=(sqrt(5)-1)/2;
    x=1-p^2,        (sqrt(5)-1)/2<=p<1.

At a transition a whole interval can minimize, without changing the value. The corresponding values are

    (2p^2+p+3)/(3(p+1)),
    (p^3-p+3)/3,
    (p^4+p^3-2p^2+3)/3.

Their derivatives are respectively

    2(p^2+2p-1)/(3(p+1)^2),
    (3p^2-1)/3,
    p(4p^2+3p-4)/3.

The first branch has minimum 4sqrt(2)/3-1; the second has minimum 1-2/(9sqrt(3)); the third has its unique minimum at p=(sqrt(73)-3)/8. Its value is (4.1), smaller than the first two displayed minima. Substitution gives x and q above. Positive delta makes (3.1) strictly larger at this unique limiting optimizer, while every positive delta is at least the delta=0 value; the infimum is approached by the valid finite laws. ∎

A particularly small exact instance is n=3, x=1/2, q=1/3, delta=1/1000. Here H=1001/2 and

    W=1,  A_3=3917/4500=0.870444444444... <7/8.

Independent enumeration of the complete hidden-order path law gives the same exact value as (2.1). Thus the two-item 7/8 guarantee does not extend unchanged to three hidden-identity arrivals.

### 5. A closed Poisson limit, with an explicit finite-size bound

Fix lambda>0, take q=lambda/n, and first let delta decrease to zero. For r>=0 put

    a_r=log((1+xr)/(1-x)),  u_r=(lambda-a_r)_+,
    T_k(u)=Pr(Poisson(u)>=k)
          =1-exp(-u) sum_{j=0}^{k-1} u^j/j!.

**Theorem 5 (Poissonized value and policy).**

    A_infinity(x,lambda)
      :=lim_{n->infinity} A_n(x,lambda/n,0)
       =x+(1-x)/lambda * [1-exp(-lambda)
                         +sum_{r>=0} T_{r+2}(u_r)].          (5.1)

The sum is finite: only r with 1+xr<(1-x)exp(lambda) contribute. The limiting optimal boundary accepts the kth observed value equal to x when its remaining Poisson intensity z satisfies

    z<=log((1+x(k-1))/(1-x)).                               (5.2)

For n>=2lambda and delta>0,

    |A_n(x,lambda/n,delta)-A_infinity(x,lambda)|
      <= [3lambda+4lambda^2+lambda^3]/n
          +delta(1+lambda).                                (5.3)

The constants in this deliberately nonoptimal bound do not depend on x.

**Proof of the limit and formula.** In (3.1), put j/n=t. Uniformly in j, Bin(j,lambda/n) can be coupled to Poisson(lambda*t) with disagreement probability at most j(lambda/n)^2. To see this without a separate approximation theorem, couple each Bernoulli(q) to an independent Poisson(q): the probability of two or more Poisson points plus the deficit q-(1-exp(-q)) is at most q^2. Summing the independent coupling errors gives the bound. The positive parts in (3.1) are bounded by 1, while p^(n-j-1) converges uniformly to exp(-lambda(1-t)). Dominated Riemann convergence gives

    A_infinity=x+(1-x)(1-exp(-lambda))/lambda
      +int_0^1 E[((1-x)-(1+xB_t)exp(-lambda(1-t)))_+] dt,

where B_t is Poisson(lambda*t). In the term B_t=r, substitute s=lambda*t. Positivity is equivalent to s< lambda-a_r. Nonnegative termwise integration is allowed; integrating the gamma density and the monomial term gives

    int_0^{u_r} exp(-s)s^r/r!
       [(1-x)-(1+xr)exp(-(lambda-s))] ds
      =(1-x) T_{r+2}(u_r).

This is (5.1). Formula (5.2) follows directly from (2.2), since (1-lambda/n)^(m-1) tends to exp(-z).

For completeness, the quantitative estimates behind (5.3) are as follows. With n>=2lambda,
|p^k-exp(-qk)|<=lambda^2/n for 0<=k<=n, and hence
|p^(n-j-1)-exp(-lambda(1-j/n))|<=(lambda+lambda^2)/n.
The binomial/Poisson coupling contributes at most lambda^2/n to the averaged positive parts; changing the exponential factor contributes at most lambda(1+lambda)^2/n because E(1+B_t)<=1+lambda. Their limiting integrand is Lipschitz in t with constant at most lambda(2+lambda), by coupling Poisson increments and differentiating the exponential factor; its left-Riemann error is at most lambda(2+lambda)/(2n). The term preceding the positive-part sum contributes at most lambda/n. Their sum is bounded by [3lambda+4lambda^2+lambda^3]/n. Finally use (3.3) for delta. ∎

For x=9/20 and lambda=8/5, only r=0,1,2,3 contribute, with

    a_r=log((20+9r)/11).

Rational alternating-series bounds for exp and the atanh-series bounds for log certify

    0.824657964583 < A_infinity(9/20,8/5) < 0.824657964586.

The exact rational implementation also supplies a finite instance:

    n=500, x=9/20, q=2/625, delta=1/10000, H=110009/20,
    0.824938038995 < A_500 < 0.824938038998 <33/40.

The exact certificate gives a 1404-digit numerator and denominator. The comparison A_500<33/40 uses integer cross-multiplication, not decimal evaluation.

An unconstrained numerical search of (5.1) suggests x approximately 0.456395, lambda approximately 1.611197 and value approximately 0.824632992944. That numerical optimization is **not** a proved global infimum and is unnecessary for either exact finite counterexample or the certified limit above.

## References

1. T. Ezra, M. Feldman and Z. G. Tang. *Choosing Behind the Veil: Tight Bounds for Identity-Blind Online Algorithms*. ACM EC 2024, 136–158. [DOI: 10.1145/3670865.3673620](https://doi.org/10.1145/3670865.3673620). [Author preprint](https://arxiv.org/html/2402.17160v1).
2. T. Ezra and A. Kantor. *Identity-Truthful Online Decision-Making*. Preprint, 2026. [arXiv:2607.19964v1](https://arxiv.org/html/2607.19964v1).
3. L. Chen, T. Ezra, M. Feldman, N. Gravin, N. Sun and Z. G. Tang. *Order-Competitive Ratio*. SIAM Journal on Computing 55(2), 332–361, 2026. [DOI: 10.1137/24M1708917](https://doi.org/10.1137/24M1708917).
4. L. Chen, N. Sun and Z. G. Tang. *Setting Targets is All You Need: Improved Order Competitive Ratio for Online Selection*. [Author preprint, arXiv:2406.15192v1](https://arxiv.org/html/2406.15192v1).
5. P. Dütting, E. Gergatsouli, R. Rezvan, Y. Teng and A. Tsigonias-Dimitriadis. *Prophet Secretary Against the Online Optimal*. ACM EC 2023. [DOI: 10.1145/3580507.3597736](https://doi.org/10.1145/3580507.3597736). [Author preprint](https://arxiv.org/pdf/2305.11144).
6. J. Correa, R. Saona and B. Ziliotto. *Prophet Secretary Through Blind Strategies*. Mathematical Programming 190, 483–521, 2021. [DOI: 10.1007/s10107-020-01544-8](https://doi.org/10.1007/s10107-020-01544-8). [Author-hosted journal paper](https://www.dii.uchile.cl/~jcorrea/papers/Journals/2021CSZ.pdf).
7. D. Blackwell. *Equivalent Comparisons of Experiments*. Annals of Mathematical Statistics 24(2), 265–272, 1953. [DOI: 10.1214/aoms/1177729032](https://doi.org/10.1214/aoms/1177729032).
8. X. Mu, L. Pomatto, P. Strack and O. Tamuz. *From Blackwell Dominance in Large Samples to Rényi Divergences and Back Again*. Econometrica 89(1), 475–506, 2021. [DOI: 10.3982/ECTA17548](https://doi.org/10.3982/ECTA17548). [Author paper](https://www.its.caltech.edu/~lpomatto/from_blackwell.pdf).
9. H. Chernoff. *A Measure of Asymptotic Efficiency for Tests of a Hypothesis Based on the Sum of Observations*. Annals of Mathematical Statistics 23(4), 493–507, 1952. [DOI: 10.1214/aoms/1177729330](https://doi.org/10.1214/aoms/1177729330).
10. G. Moscarini and L. Smith. *The Law of Large Demand for Information*. Econometrica 70(6), 2351–2366, 2002. [DOI: 10.1111/j.1468-0262.2002.00442.x](https://doi.org/10.1111/j.1468-0262.2002.00442.x). [Author-hosted journal paper](https://users.ssc.wisc.edu/~lsmith9/wp-content/uploads/2016/12/LLD4I-ema.pdf).
11. Zongchen Chen and Sihan Wang. *High-Dimensional Ultra-Log-Concave Distributions*. Preprint, 2026. [arXiv:2609.23994v1](https://arxiv.org/abs/2609.23994v1). [Full text](https://arxiv.org/html/2609.23994v1).
12. Oliver Johnson. *Log-concavity and the maximum entropy property of the Poisson distribution*. Stochastic Processes and their Applications 117(6), 791–802, 2007. [DOI: 10.1016/j.spa.2006.10.006](https://doi.org/10.1016/j.spa.2006.10.006). [Author preprint, arXiv:math/0603647v2](https://arxiv.org/abs/math/0603647v2).
13. Tomer Ezra, Michal Feldman, Nick Gravin and Zhihao Gavin Tang. *“Who is Next in Line?” On the Significance of Knowing the Arrival Order in Bayesian Online Settings*. Proceedings of the 2023 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA), 3759–3776, 2023. [DOI: 10.1137/1.9781611977554.ch145](https://doi.org/10.1137/1.9781611977554.ch145). [Author preprint, arXiv:2202.09215v2](https://arxiv.org/html/2202.09215v2).

The references identify the versions used for technical comparisons. References [2], [4] and [11] are cited as preprints. The comparisons in this paper are restricted to the stated definitions and results of these sources.
