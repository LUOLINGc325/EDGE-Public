# Post-hoc power admissibility under stopping, repetition and nondomination

## Abstract

An e-variable controls one null expectation, while a randomized post-hoc test must retain power at every loss that may be selected after observation. These requirements produce different complete-class questions. We study three ways in which an admissible rule in a fixed experiment can cease to provide a complete statistical solution: optional stopping, independent repetition and the removal of a common dominating measure.

Our main sequential result fixes one finite iid experiment with distinct, strictly positive null and alternative laws. Among all nonnegative history-dependent processes, the ones whose stopped tests are valid and full-menu admissible at every bounded stopping time are exactly the fixed mixtures of constant capital and the likelihood-ratio martingale. No martingale assumption, common optimizing utility, lattice assumption or external stopping randomizer is imposed. Admissibility first forces sharpness at every stopping time. Prefix-free comparisons then create a single monotone harmonic function of log likelihood; a classical positive-convolution representation completes the classification. Every excluded rational process admits a finite exact stopped-experiment witness. In one fixed binary experiment no prescribed finite stopping horizon can certify the infinite-horizon property. A complementary theorem covers independent, possibly non-identical, standard-Borel observations whose log-likelihood increments have densities positive almost everywhere on the real line. For a process specified only at two observation times, the same affine form already follows from the two deterministic times and countably many threshold stops. An entire process uses the adjacent-time checks at every n, as stated in Theorem S.6. An explicit Gaussian dominator illustrates why deterministic-time admissibility does not survive that mixed stop.

We separately characterize a broad part of the global process comparison, in which one competitor must improve every stopping rule. On an arbitrary discrete filtration, if the baseline reaches arbitrarily high values under the alternative, global expected cap-power dominance is equivalent to pointwise process dominance. Even one bounded strictly increasing utility gives this equivalence. Together with the established pointwise complete-class theorem, this identifies every globally admissible valid process in the stated consistent region as a sharp null martingale. Without consistency, a conditional-step theorem still proves global admissibility for every predictable fractional likelihood betting strategy in a general dependent observation model. These statements give a rigorous separation: a natural product strategy can have an exponentially decreasing fixed-horizon risk price while admitting no single uniformly improving process. The localization argument also supplies finite stopping witnesses and an exact positive-deficit representation.

For a positive one-step bet repeated independently, we also give the exact exponential rate of the smallest null risk that preserves all its loss-specific powers. Two entropy-constrained quantile curves determine this rate. It vanishes exactly on normalized nonnegative powers of the likelihood ratio, and otherwise yields an exponential, simultaneously optimal improvement of every loss scale. Fixed-experiment rearrangement and tensor-order rigidity are established ingredients. The rate formula must be interpreted against existing payoff pricing, complete passivity and expected-utility work-extraction results, including an earlier optimization objective equivalent to ours for rational observation weights.

Finally, for alternatives obtained by adding an unknown distribution on at most k atoms to an atomless null, we solve an all-rule optimization of the remaining Pareto improvement. The answer is an exact occupancy expression for every sample size, contamination proportion and loss-menu supremum. It classifies when any admissible procedure exists. Every countable restriction has a simultaneous optimum, whereas a full weakly compact, full-support family can have no admissible rule at any finite sample size. Thus a weakly dense countable approximation cannot replace the domination and total-variation reduction in the complete-class theory.

The full earlier dominated complete-class theory, finite loss-menu compression, quantitative certificate obstructions and simple-experiment results are retained below with their proofs. Classical rearrangement, positive harmonic representation, collision bounds and large deviations are explicitly credited. Exact finite calculations are corroborating certificates; the general quantifiers are proved analytically.

## The decision question in plain language

A safe betting score controls its average size under the null hypothesis. After data have been observed, a user may choose a loss level and turn that score into a randomized test. Improving this procedure means preserving its power at every permitted loss, with a strict gain somewhere. For sequential data, a second choice matters: does one compare the final test after a particular stopping rule, or require one new process to improve every stopping rule at once?

These choices lead to sharply different answers. In the finite iid and continuous independent models stated below, requiring each stopped experiment to be individually unbeatable restricts the process to a fixed mixture of constant capital and the likelihood ratio. In contrast, on general dependent models a process that reaches arbitrarily high evidence under the alternative can be globally unbeatable whenever it is a sharp null martingale. A single process cannot turn every separate terminal improvement into a simultaneous improvement.

The distinction has an exact consequence for ordinary fractional likelihood betting. Its final score can require exponentially less null risk to preserve all terminal powers, while the entire sequence admits no uniform process improvement. The improvement is an asymptotic statement; the displayed example retains risk price one through seven observations. A separate atom-contamination model shows why complete classes can also fail to exist when common domination is removed, even though every countable restriction has a simultaneous optimum.

## Reading route and notation

| Symbol or part | Meaning |
| --- | --- |
| P, Q | Null and designated alternative laws; a family is introduced explicitly where needed. |
| E or M | A nonnegative envelope or an adapted sequence of envelopes. |
| L | The likelihood ratio, with its time index in a sequential experiment. |
| cap at a loss | Rejection probability equal to the smaller of score divided by loss and one. |
| S | Individual stopped-experiment complete classes and the finite/continuous horizon distinction. |
| G | One-process global comparison, its relation to pointwise order, and composition under dependence. |
| T | Exact terminal risk prices and the two-tail exponential rate. |
| U | Exact remaining Pareto improvement under finite atomic contamination. |
| R | The complete dominated-model theory and all retained supporting proofs. |

The parts use local theorem numbering. The model assumptions are stated at the beginning of each part; no assertion silently transfers from a finite experiment to an arbitrary dependent or nondominated model.

## 1. One decision problem, three changes of experiment

Given a measurable nonnegative envelope E and a loss ell>0, the canonical randomized decision rejects with probability min(E/ell,1). Safety means that its envelope has null expectation at most one. The power order compares expectations under every designated alternative and every allowed loss. A strict improvement must preserve all these coordinates and increase at least one. For composite nulls safety applies to each null separately.

This entire power order is distinct from pathwise ordering of processes, one selected utility, one loss, or the existence of some powerful test. A procedure can be a valid sharp nonnegative martingale and still fail a stopped full-menu comparison. Likewise, an admissible procedure for each known member of a family need not assemble into a procedure admissible for the full family.

The new parts address the following exact questions.

| Part | Question | Proved answer |
| --- | --- | --- |
| S: stopping | Which arbitrary adapted processes retain full-menu admissibility at every bounded stopping time in a finite iid experiment or a continuous experiment with the stated likelihood-density condition? | Exactly M_n=(1-lambda)+lambda L_n for one lambda in [0,1]. Finite alphabets admit arbitrarily late obstructions. The continuous two-time version already has this affine form; the full sequence uses every adjacent-time pair. |
| G: one global competitor | When does simultaneous expected-power dominance over every stopping rule force pointwise process dominance, and can separate terminal improvements be assembled? | They coincide for baselines unbounded under the alternative. Every sharp null martingale in this region is globally admissible; conditional one-step admissibility gives another broad dependent-model class. Exponential terminal risk savings need not admit any global process improvement. |
| T: repetition | How much null risk is actually needed to preserve every loss-specific power of an iid product bet? | An attained quantile price at each n and an exact two-tail entropy-ball exponent; the exponent is zero exactly for normalized likelihood powers. |
| U: nondomination | Can a weakly compact family of full-support alternatives fail to have any admissible randomized procedure, even though every countable restriction has a simultaneous optimum? | Yes; an exact all-rule Pareto-defect formula gives the complete finite-sample classification for contaminated finite-support alternatives. |

Part S is the primary structural advance. Its quantifier is over every adapted process in one fixed experiment, rather than a common utility chosen for all experiments. The continuous extension also permits independent non-identical observations and includes Gaussian simple mean comparisons. Its density assumption is essential to the stated two-time argument; a concrete non-identical finite experiment shows why it cannot simply be dropped. The classification is a statement about decision-theoretic power after stopping. It does not claim that the excluded processes fail null validity, nor that one new process improves all stopping times at once.

Part G answers the latter comparison directly on a broader filtered model. A stopping rule can expose a deficit on an observed event while waiting for the baseline to saturate the bounded utility on other paths. This rules out compensation across events and reduces the global power order to pointwise order under the stated crossing condition. The martingale majorant used afterward is inherited. Conditional one-step composition supplies a separate sufficient condition without consistency, while an exact example with a reversed first bet shows that this local condition is not a necessary characterization of every globally admissible adapted process. Thus G does not claim a complete global class outside its declared consistent region.

Part T quantifies the price of an arbitrary preassigned positive bet, with competitors allowed to use the whole sample. The power-class geometry at a fixed sample size is inherited. The statistical contribution is the exact optimal all-loss rate, its equality cases and simultaneous scale interpretation, with the overlap of the underlying optimization with earlier work made explicit. It does not claim that a numerical estimate of a rate proves its positivity or that a positive asymptotic rate forces improvement at sample size one.

Part U describes a failure of existence and a sharp quantitative substitute. Its defect is optimized over actual competitors that dominate the baseline at every coordinate. It is not an unconstrained difference between a coordinatewise oracle and an arbitrary baseline. The defect is zero exactly when the baseline is admissible. The finite-support and contamination construction, collision idea and random-support averaging are inherited; the exact full-menu defect and all-rule classification are the stated result.

## 2. Relation to the retained complete-class theory

The earlier complete text is reproduced as Part R, including Parts C, F, I, D and N and Appendices A, B and L. Its hypotheses and negative representation results remain in force. The present results neither replace it with a simpler model nor silently enlarge its assumptions.

- Part C gives an admissible majorant and complete limiting finite certificates for dominated composite families, using a declared risk anchor when the loss menu is unbounded.
- Part F compresses weak and strict power comparisons to finitely many baseline-dependent loss thresholds on a finite observation space.
- Part I constructs a regular compact family with an admissible rule but no covering ordinal lexicographic system of ordinary finite priors, and quantifies the finite-certificate cost.
- Parts D and N connect exact certificate mass to the power-deficit frontier and to a Neyman-Pearson boundary profile.
- Appendix A proves the simple-pair normal form, its original-space admissible improvement and exact risk-price construction. Its finite full-menu criterion is used in Part S.

Part U shows why removing common domination is a substantive change: the full family need not possess any maximal element, even when countable restrictions do. Part S shows why sharpness and single-experiment admissibility do not by themselves survive arbitrary stopping. Part G proves when global stopped-power comparisons instead reduce to the known pointwise process order, and identifies a natural strategy for which global admissibility coexists with the exponential terminal improvement in Part T. These consequences concern different operations on the same risk-and-power order, with their domains kept separate.

The introduction to Part R describes the scope of the dominated-model results. Its limits concerning nondomination apply to Part R; Part U supplies the specific atomic-contamination classification stated here. Local theorem and equation numbers remain local to their part. Results in S, G, T and U are labeled separately from the dominated-model theory.

## 3. Prior results that are not counted again

The fixed-experiment cap-power formulation comes from post-hoc testing. Classical Neyman-Pearson optimization, payoff-distribution pricing, concave-order rearrangement and complete-passivity rigidity are not new principles of this work. The positive harmonic measure theorem used in S.4 is Deny's. The nonnegative-martingale foundation of anytime validity is established. Cash/likelihood mixtures and their Bayesian update are also established; the new sequential claim is their necessity under the specified all-stopping power comparisons within one fixed experiment.

In particular, Koning and van Meer's conditioning-compatibility characterization of utility optimization is a close mathematical comparison, not a remote thematic citation. Their common-utility and across-experiments conditions differ from the fixed-experiment, all-process conditions in S.4. The exact distinction, with primary-source locators, is stated in Part S. Ramdas, Ruf, Larsson and Koolen compare processes pathwise, which allows every sharp nonnegative martingale under a point null. That theorem and the smaller stopped-power class here address different orders.

The same pointwise martingale complete-class theorem is used, with attribution, in G.3. The new global question is when alternative-side expected utility comparisons at every stopping rule imply that pointwise order. The proof uses observable-event pasting and bounded-utility saturation; optional sampling, Snell envelopes, Doob compensation and the usual meaning of power-one consistency are established ingredients. The conditional-step composition and its counterexample do not claim to invent conditional multiplication or a new general dynamic-programming method.

For Part T, Francica and Dell'Anna's expected-utility work-extraction objective can encode the same finite-n optimization when Q is rational. Unequal rational weights alone are therefore not a novelty claim. Our proof directly controls both exponential rank tails and the endpoint quantiles; the precise limitation of the earlier entropy-shell saturation argument is treated separately from its priority for the optimization objective. The bare power-family rigidity is also deducted because of the complete-passivity theorems.

For Part U, the recent testability characterization of Larsson, Ramdas and Ruf already contains Dirac-versus-continuous examples and contamination obstructions. Random empirical supports and birthday comparisons also occur in distribution-free testing impossibility results. The exact remaining full-menu Pareto gain, its optimization over every measurable rule, its endpoints and its countable-versus-full-family comparison are the asserted additions.

## 4. Proof, computation and scope

The finite certificates use exact rational arithmetic. The sequential examples check complete finite order relations and an explicit null-budget-preserving improvement. The repetition calculation merges exact multinomial masses and separately checks cap dominance on the finite set of relevant breakpoints. The structural calculation independently enumerates categorical labels to verify the occupancy identity, unequal weights and endpoint cases. Floating-point entropy optimization is labeled a diagnostic only.

The mathematical claims retain their stated domains. Part S concerns equivalent simple finite iid experiments, or independent standard-Borel experiments with the specified positive likelihood-increment densities, and bounded stopping. Part G permits arbitrary discrete filtrations for the order theorem, and uses local equivalence or regular conditional laws only where stated. All comparisons still use bounded stopping times; possibly unbounded hitting times enter only through their bounded truncations. Part T assumes a strictly positive sharp one-step bet. Part U allows extended envelopes on common null-polar sets, and separately proves the different answer when envelopes must be finite everywhere. No arbitrary nondominated complete class, unrestricted history-dependent global classification or universal numerical convergence rate is claimed.

---

---

# Part S. Optional stopping

# Optional stopping and full-menu power admissibility

This part compares full-menu expected power on each stopped experiment. Pathwise process admissibility and the global stopped-power order are distinguished throughout.

## S1. Model and the meaning of the property

Let the observation alphabet be A={1,...,k}, and let P=(p_i) and Q=(q_i) be strictly positive probability vectors. Put r_i=q_i/p_i. Observations are iid under each hypothesis. A nonnegative one-observation e-variable e=(e_i) satisfies sum_i p_i e_i <= 1, and generates

\[
L_n=\prod_{j=1}^n r_{X_j},\qquad M_n=\prod_{j=1}^n e_{X_j},\qquad L_0=M_0=1.
\]

For a bounded stopping time tau in the natural observation filtration, the stopped sample is the entire finite word (X_1,...,X_tau). Its laws P_tau,Q_tau are equivalent and its likelihood ratio is L_tau. In particular the stopping rule contributes no additional likelihood factor. A candidate stopped envelope F is safe if E_{P_tau} F <= 1. The full loss menu is (0,infinity), and its canonical randomized powers are E_{Q_tau} min(F/ell,1).

Call M stable under stopped full-menu comparison if, for every bounded tau>=1, no safe F on this stopped experiment weakly increases every one of those powers and strictly increases at least one. The improving F may depend on tau. The definition does not require one process to dominate M simultaneously at every stopping time, and no such stronger conclusion is asserted.

## S2. A completely explicit two-atom improvement

**Lemma S.1.** In any finite equivalent simple experiment, suppose two distinct atoms u,v have null probabilities p_u,p_v>0, likelihood ratios r_u< r_v, and envelope values x_u>x_v>=0. For any

\[
0< t\le \frac{x_u-x_v}{p_u^{-1}+p_v^{-1}},
\]

replace the two values by

\[
f_u=x_u-t/p_u,\qquad f_v=x_v+t/p_v,
\]

leaving every other atom unchanged. The null expectation is unchanged, all full-menu powers weakly increase, and for ell>=x_u the power increase is exactly

\[
\frac{(r_v-r_u)t}{\ell}>0. \tag{S.1}
\]

**Proof.** The chosen range gives x_v<=f_v<=f_u<=x_u. For a cap at ell<=x_v neither altered term changes. For x_v< ell<=f_v the low-valued atom gains and the high-valued atom is still capped, so the change is nonnegative. For f_v< ell<=f_u the gain is r_v t and the loss is zero. For f_u< ell< x_u the loss is at most r_u t, while the gain remains r_v t. Above x_u the gain and loss are r_v t and r_u t. Divide the cap differences by ell. The null risk transfer is -t+t=0. This covers zero x_v as well. QED.

## S3. Exact rigidity for iid products

**Theorem S.2 (stopped full-menu rigidity).** Suppose P != Q. The following are equivalent:

1. M is stable under stopped full-menu comparison.
2. Either e_i=1 for every i or e_i=r_i for every i.

If neither alternative holds, there is a finite, explicitly constructible stopping rule and a full-menu improvement: use constant addition at time one when the null budget is not exhausted, and otherwise use a two-atom modification as in Lemma S.1. The improvement is strict at some loss and weak at every loss. When P,Q,e are rational, the counterexample and its risk/power certificate can be produced by a finite exact rational procedure.

**Proof, budget and zero cases.** Admissibility at tau=1 forces sum_i p_i e_i=1: otherwise adding the missing budget as the same positive constant to every coordinate is safe, improves every cap, and strictly improves at any loss above max_i e_i plus that constant.

If e_b=0, sharpness supplies a symbol a with e_a>0. Since r is nonconstant and has P-mean one, some symbol c has r_c>1. Choose an integer m>=0 with r_b r_c^m>r_a. The two words v=a and w=b c^m start with distinct symbols and hence are prefix-free. Stop at v when its prefix occurs, stop at w when its prefix occurs, and otherwise at N=max(1,m+1). The stopped atoms have L(w)>L(v), M(w)=0< M(v). Lemma S.1 applies with donor v and recipient w. Thus all e_i must be positive.

**Proof, an integer separation.** Let y_i=log r_i and z_i=log e_i. If z is not a nonnegative scalar multiple of the nonzero vector y, there is a real vector h with h dot y>0 and h dot z<0. Indeed, for noncollinear y,z take a vector orthogonal to y with negative scalar product against z, and add a sufficiently small positive multiple of y. A negative scalar multiple is immediate. The inequalities are open, so h can be replaced by a rational vector and then multiplied by a positive common denominator. We obtain d in Z^k such that

\[
d\mathbin{\cdot}y>0,\qquad d\mathbin{\cdot}z<0. \tag{S.2}
\]

Write d=d_+-d_- coordinatewise, and put n=d_++(1,...,1), m=d_-+(1,...,1). Both count vectors contain every symbol. Choose a word w with counts n beginning with symbol 1 and a word v with counts m beginning with symbol 2. Such words exist, are prefix-free, and obey

\[
L(w)/L(v)=\exp(d\mathbin{\cdot}y)>1,\qquad
M(w)/M(v)=\exp(d\mathbin{\cdot}z)<1.
\]

Again stop at these two word prefixes and otherwise at their larger length. Every stopped atom has positive probability. Lemma S.1 gives the required strict full-menu improvement. Notice that this argument does not assume distinct r_i, rationally independent logarithms, or r_i != 1 for each coordinate. Repeated likelihood ratios and r_i=1 are included in the integer separation.

Therefore stopped stability forces z=alpha y for alpha>=0, equivalently e_i=r_i^alpha. Sharpness becomes sum_i p_i r_i^alpha=1. The left side is strictly convex in alpha because r is nonconstant. It equals one at 0 and 1, is strictly below one between them, and strictly above one for alpha>1. Hence alpha is 0 or 1.

**Proof, sufficiency.** For e=1 the stopped envelope is constant one. Any dominating envelope has cap-one power one, so F>=1 Q_tau-almost surely, and equivalence plus E_P F<=1 force F=1. For e=r the stopped envelope is the stopped likelihood ratio L_tau. Its P_tau expectation is one by finite optional sampling. The complete simple-pair classification retained in Appendix A says that every sharp nondecreasing function of the likelihood ratio is C-admissible for the full menu; in particular L_tau is. Alternatively, cap dominance would increase every increasing concave utility, whereas the likelihood ratio uniquely maximizes Q_tau-expected log utility subject to the null budget. The finite experiment and the cap constraints below min L_tau keep the logarithm away from zero, so that argument has no integrability loophole.

For rational data, first compute b=sum_i p_i e_i. If b<1, stop at time one and return F_i=e_i+(1-b). Its null expectation is one; coordinatewise increase preserves every cap power and strictly increases power at every loss above max_i F_i. This includes e=0 and positive nonsharp likelihood powers. Only when b=1 proceed to test e=1 and e=r exactly. If neither holds and some e_i=0, increase m until the rational likelihood inequality in the zero case holds. Otherwise enumerate integer vectors by increasing maximum norm until the two product inequalities equivalent to (S.2) hold. For this sharp non-endpoint case existence was proved above, so the search terminates. All word probabilities, envelope values and the choice t=(x_u-x_v)/(2(p_u^{-1}+p_v^{-1})) are rational. QED.

**Degenerate experiment.** If P=Q, full-menu admissibility at tau=1 forces e=1: the cap at one and Jensen show that the constant-one envelope dominates any nonconstant sharp e, and missing budget is handled as above. In that case the two alternatives in the theorem coincide.

## S4. No fixed stopping horizon can certify the property

**Theorem S.3 (arbitrarily late obstruction).** Fix once and for all

\[
P=(1/2,1/2),\qquad Q=(1/3,2/3),\qquad r=(2/3,4/3).
\]

For every integer N>=1 define

\[
\epsilon_N=\frac1{3N4^N},\qquad
e^{(N)}=(2/3+\epsilon_N,\;4/3-\epsilon_N).
\]

The product process generated by e^{(N)} is C-admissible on the stopped experiment for **every** stopping time 1<=tau<=N. Nevertheless it is inadmissible on some later bounded stopped experiment. Thus the quantifier over all finite horizons in Theorem S.2 cannot be replaced by any fixed horizon, even in this single binary rational experiment with strictly positive factors.

**Proof.** A word with counts (a,b), a+b<=N, has likelihood ratio R_{a,b}=2^{a+2b}/3^{a+b}. Distinct count vectors give distinct ratios: equality implies equality of the powers of both primes 2 and 3 and hence equality of a,b. All ratios have denominators dividing 3^N, so unequal ones differ by at least 3^{-N}.

Each factor lies between zero and 4/3. The telescoping product identity, or the mean value theorem applied to the product, gives uniformly for every such count vector

\[
\left|(2/3+\epsilon_N)^a(4/3-\epsilon_N)^b-R_{a,b}\right|
\le N(4/3)^{N-1}\epsilon_N
=\tfrac14 3^{-N}. \tag{S.3}
\]

Consequently the perturbed products preserve every strict ordering of likelihood ratios across all words of lengths at most N. Words with the same count vector have equal products. For every tau<=N its stopped envelope is therefore a nondecreasing function of L_tau. It has P_tau expectation one, since the factors have P-mean one and tau is bounded. Appendix A's full-menu criterion proves admissibility. The vector e^{(N)} is neither 1 nor r, so Theorem S.2 supplies a longer failure. QED.

The same proof also permits a common independent randomizer used by the stopping rule; one can include the empty word with ratio and product one. The explicit short example below instead uses the natural filtration and tau>=1.

## S5. A small exact witness

Keep P,Q as in S4 and take e=(4/5,6/5). Define tau=1 if X_1=0 and tau=8 otherwise. Compare the stopped word v=0 with u=10000111. They have

\[
P_\tau(v)=1/2,\quad L(v)=2/3,\quad M(v)=4/5,
\]
\[
P_\tau(u)=1/256,\quad L(u)=4096/6561<2/3,\quad
M(u)=331776/390625>4/5.
\]

Use u as donor and v as recipient in Lemma S.1, with

\[
t=\frac{M(u)-M(v)}{2(256+2)}=\frac{4819}{50390625}.
\]

The null budget stays exactly one. Every full-menu power weakly increases, and the loss-one improvement is the positive rational number

\[
\frac{278}{6561}\frac{4819}{50390625}.
\]

This process is nevertheless a sharp nonnegative P-martingale. In the pathwise e-process admissibility of Ramdas et al. it is admissible. In addition, the exact count-order check for all positive word lengths <=7 shows that every natural-filtration stopping time bounded by 7 is C-admissible in the present full-menu sense. The failure at 8 is not a failure of validity.

## S6. The complete history-dependent class

We now remove the product assumption altogether. The filtration remains the natural filtration of the finite-alphabet iid experiment, with trivial initial sigma field. A nonnegative adapted process M is called bounded-stopping valid if E_P M_tau <= 1 for every bounded stopping time tau>=1. Set M_0=1. Neither a martingale representation nor a Markov representation is assumed.

**Theorem S.4 (all histories and all bounded stopping rules).** Let P,Q be distinct strictly positive probability vectors on a finite alphabet. For an arbitrary nonnegative adapted process M, the following are equivalent:

1. For every bounded stopping time tau>=1, M_tau is safe and C-admissible on the stopped simple experiment (P_tau,Q_tau), for the complete loss menu (0,infinity).
2. There is one constant lambda in [0,1] such that, on every finite observation history,

\[
M_n=(1-\lambda)+\lambda L_n,\qquad n\ge0. \tag{S.4}
\]

In particular, the only history-dependent processes that satisfy the property are fixed mixtures of the null and designated-alternative likelihood martingales. The theorem does not assume distinct one-step likelihood ratios, a lattice condition, an external stopping randomizer, uniform integrability, or any a priori regularity of M as a function of the likelihood ratio.

**Proof, Step 1: sharpness forces a martingale.** If a finite stopped experiment has E_P M_tau<1, adding the same positive missing-budget constant to every stopped atom is a safe all-loss improvement, strict at sufficiently large loss. Hence condition 1 forces E_P M_tau=1 for every bounded tau. In particular, E_P M_n=1 for every n>=1. For n>=1 and A in F_n, take tau=n on A and tau=n+1 on its complement. Comparing its expectation with E_P M_n=1 gives

\[
E_P[(M_{n+1}-M_n)1_{A^c}]=0.
\]

Since A was arbitrary, M is a P-martingale. Its time-zero martingale condition follows from M_0=E_P M_1=1. Every node value is finite because each finite history has positive P-probability.

**Step 2: every prefix-free pair must obey the same likelihood order.** A word means a nonempty finite history. If words u,v are prefix-free, they can both be leaves of one bounded stopped experiment: stop at either designated prefix when it occurs, and stop all remaining histories at max(|u|,|v|). Lemma S.1 shows that

\[
L(u)< L(v)\quad\Longrightarrow\quad M(u)\le M(v). \tag{S.5}
\]

If L(u)=L(v) but M(u) differs from M(v), replace their two values by their P-weighted common average. Concavity of every capped-linear utility gives weak improvement at every loss. The improvement is strict at the common average, which lies strictly between the two original values and is positive. Thus

\[
L(u)=L(v)\quad\Longrightarrow\quad M(u)=M(v) \tag{S.6}
\]

for every prefix-free pair. The same arguments at the deterministic stopping time n show that M is constant on each likelihood-ratio level at time n. In particular, since iid likelihood ratios depend only on the symbol counts, the value M(w) depends only on the count vector of w.

**Step 3: an interior count semigroup gives one monotone harmonic function.** Put y_i=log r_i. The finite set {y_i} contains at least one positive and one negative number. Define

\[
D=\left\{\sum_{i=1}^k n_i y_i:n_i\in\mathbb Z,\ n_i\ge1\right\}.
\]

All symbols occur in each count vector used here. Given two such count vectors, arrange their words to start with different symbols. The words are then prefix-free, and changing the arrangement does not change M by the deterministic-time conclusion. Equations (S.5)--(S.6) therefore define a single-valued nonnegative nondecreasing function h on D with

\[
M(w)=h(\log L(w))
\]

for every word that contains every symbol. The martingale identity at any such word gives

\[
h(x)=\sum_{i=1}^k p_i h(x+y_i),\qquad x\in D. \tag{S.7}
\]

The set D is closed under addition of each y_i, so every term is defined.

**Step 4: the interior semigroup fills a lattice or is dense.** Let G be the closed additive subgroup of R generated by the y_i. Since y is nonzero, either G=d Z for some d>0 or G=R.

In the lattice case write y_i=d a_i, where the a_i are integers with greatest common divisor one. Their positive and negative sums are A=sum_{a_i>0}a_i>0 and -B=sum_{a_i<0}a_i<0. The integer vector c defined by c_i=B on positive a_i, c_i=A on negative a_i, and c_i=1 on zero a_i is strictly positive and satisfies sum_i c_i a_i=0. Any integer combination of the a_i can consequently be represented with all coefficients positive: add a sufficiently large multiple of c to its coefficient vector. It follows that D=G.

In the nonlattice case there are y_i=a>0 and y_j=-b<0 with a/b irrational. Indeed, if every opposite-sign ratio were rational, every y_i would be a rational multiple of one fixed nonzero y, and finiteness of the alphabet would make G a lattice. Irrational rotation of multiples of b modulo a shows that {m a-n b:m,n>=0} is dense in R: take n arbitrarily large with the desired residue modulo a and choose the nonnegative integer m nearest (x+n b)/a. Adding the fixed sum of all y_i proves that D is dense in R.

In the nonlattice case define the right-continuous extension

\[
H(x)=\inf\{h(s):s\in D,\ s>x\},\qquad x\in\mathbb R.
\]

It is nonnegative, finite and locally bounded, because h is nondecreasing and D has points above and below every real number. For s_m in D decreasing to x, h(s_m) converges to H(x), and h(s_m+y_i) converges to H(x+y_i). Passing to the limit in the finite sum (S.7) gives

\[
H(x)=\sum_i p_iH(x+y_i),\qquad x\in\mathbb R. \tag{S.8}
\]

**Step 5: apply the inherited positive harmonic representation.** Deny's positive convolution theorem, Theorem 3' in *Sur l'equation de convolution mu=mu*sigma* (1960, printed page 5-10), says the following in the case used here. On G=R or d Z, every nonnegative Radon measure nu satisfying nu=nu*sigma, whose finite-support sigma generates G as a closed group, is a positive mixture of Haar densities exp(alpha x) for the real alpha satisfying

\[
\int_G e^{-\alpha z}\,\sigma(dz)=1.
\]

Use sigma=sum_i p_i delta_{-y_i}. In the lattice case take nu to have counting-measure density h. In the nonlattice case take nu(dx)=H(x) dx. Equation (S.7), respectively (S.8), makes these Radon measures sigma-harmonic; local finiteness in the real case was established above. All hypotheses of Deny's theorem are now checked. Its exponential equation becomes

\[
\sum_i p_i e^{\alpha y_i}=\sum_i p_i r_i^\alpha=1. \tag{S.9}
\]

The left side is strictly convex on all of R, equals one at alpha=0,1, is less than one between those points, and exceeds one outside [0,1]. Thus these are its only two roots. Deny's representation yields

\[
h(x)=a+b e^x\quad (x\in D),\qquad a,b\ge0. \tag{S.10}
\]

In the real case the representation first gives H(x)=a+b e^x almost everywhere. Right continuity upgrades it to every x. Monotonicity bounds h(s), for s in D, between the left and right limits of H at s; continuity of a+b e^x then gives (S.10). This explains why no regularity assumption on the original process is needed. The representation theorem is classical and is an explicit inherited component of this proof.

**Step 6: recover every boundary history.** Fix any nonempty word w, including one that omits some symbols. For every x in D one can choose a word with log likelihood x that starts with a different symbol from w, because its count vector contains every symbol. It is prefix-free with w. In the lattice case log L(w) belongs to D=G, and (S.6) and (S.10) give M(w)=a+bL(w). In the real case choose x_-< log L(w)< x_+ in D, tending to log L(w) from either side. Equation (S.5) places M(w) between a+b exp(x_-) and a+b exp(x_+); hence the same conclusion follows. Finally E_P M_1=1 and E_P L_1=1 imply a+b=1. Set lambda=b. This proves necessity.

**Sufficiency.** For any lambda in [0,1], (S.4) is a nonnegative P-martingale. At a bounded stopping time its null expectation equals one and its value is a nondecreasing function of the stopped likelihood ratio. Appendix A's finite full-menu criterion proves C-admissibility. QED.

The adaptive multiplicative update of a permitted nontrivial mixture is

\[
\frac{M_{n+1}}{M_n}
  =(1-\lambda_n)+\lambda_n r_{X_{n+1}},\qquad
\lambda_n=\frac{\lambda L_n}{(1-\lambda)+\lambda L_n}.
\]

This is the usual posterior mixture weight. The new statement is the necessity of this single fixed-mixture process under stopped full-menu comparisons within one fixed iid experiment. The mixture formula and Bayesian update themselves are not new.

**Corollary S.5 (finite constructive witness for an excluded process).** Suppose P,Q are positive rational vectors and a bounded-stopping-valid process supplies exact rational node values algorithmically. If it is not of form (S.4), a terminating enumeration finds a finite stopped experiment and an exact full-menu improvement. At stage N, check the expectation at each deterministic time <=N and enumerate every prefix-free pair of words of lengths <=N. A budget deficit gives the constant-addition improvement. A strict reversal gives Lemma S.1. Equal likelihood ratios with different envelope values give the common-average improvement from Step 2. If no deterministic budget deficit occurs, every deterministic expectation is one; validity at the two-valued stopping times used in Step 1 gives E_P[(M_{n+1}-M_n)1_A]<=0 for every A in F_n, and zero mean then forces the martingale identity. If neither pair search ever succeeds, Steps 2--6 force (S.4), a contradiction. Word probabilities and each improving modification are rational. Theorem S.3 proves that no fixed universal truncation of this search can be sound and complete, even among iid-product processes in one fixed binary experiment.

## S7. Continuous likelihood increments: rigidity already in two steps

The finite-alphabet assumption can be removed under a different, explicit support condition. This extension also permits independent, non-identically distributed observations. It has a stronger finite-horizon conclusion than Theorem S.4.

Let X_i take values in standard Borel spaces. Under the null their laws are independent with marginal distributions P_i, and under the alternative their laws are independent with marginals Q_i equivalent to P_i. Write

\[
Y_i=\log\frac{dQ_i}{dP_i}(X_i),\qquad
S_n=\sum_{i=1}^nY_i,\qquad L_n=e^{S_n}.
\]

Assume that for every i the P_i-law mu_i of Y_i has a Lebesgue density k_i that is strictly positive Lebesgue-almost everywhere on the entire real line. Only finite-horizon equivalence is needed; the infinite product laws need not be equivalent. The filtration is generated by the observations X_i, so it may contain ancillary information beyond the likelihood increments. As before, M is an arbitrary nonnegative adapted process and M_0=1.

**Theorem S.6 (continuous all-history class and two-step determination).** Under these assumptions the following are equivalent:

1. M_tau is safe and C-admissible for the complete loss menu on every bounded stopped experiment.
2. M_n is safe and C-admissible for every deterministic n>=1, and so is M_tau for each of the countably many stopping rules

\[
\tau_{n,c}=\begin{cases}
n,&S_n\le c,\\
n+1,&S_n>c,
\end{cases}\qquad n\ge1,\ c\in\mathbb Q.
\tag{S.11}
\]

3. There is one lambda in [0,1] such that M_n=(1-lambda)+lambda L_n almost surely for every n.

There is also an exact two-time statement. For a process specified only at times 1 and 2, safety and full-menu admissibility at every stopping time taking values in {1,2} are equivalent to

\[
M_1=(1-\lambda)+\lambda L_1,\qquad
M_2=(1-\lambda)+\lambda L_2
\tag{S.12}
\]

with the same lambda in [0,1]. It suffices to check the deterministic times and the rules tau_{1,c}, c rational. This is a statement about arbitrary history-dependent processes, not only iid products.

**Proof, Step 1: deterministic-time normal forms and sharpness.** We use the standard-Borel, equivalent-simple-pair full-menu criterion proved in Appendix A: a safe envelope is C-admissible exactly when it has null expectation one and is a nondecreasing function of the likelihood ratio. The proof of that criterion uses bounded capped-linear powers and requires no finite Q-expectation of the envelope. In particular it applies even when E_Q M_n is infinite.

For clarity, the sharpness implication does not require a finite observation space. If E_P M_tau<1, add the missing-budget constant delta>0. The envelope is finite Q_tau-almost surely by equivalence and its finite P_tau-expectation. Some set {M_tau<=a} with a finite has positive Q_tau-probability. At any loss exceeding a+delta, the addition gives a strictly positive power gain on that set, while all other cap powers weakly increase.

Let a_n denote the Lebesgue density of S_n. Independence and k_i>0 almost everywhere imply a_n>0 almost everywhere on R. Deterministic-time admissibility gives

\[
M_n=h_n(S_n),\qquad E_P M_n=1,
\tag{S.13}
\]

where h_n is nonnegative and nondecreasing. Each h_n has a finite right-continuous version on all of R. Indeed, a_n is equivalent to Lebesgue measure, and a monotone function that is infinite at a finite point would be infinite on an interval of positive probability to its right. We use these versions. This step also removes any ancillary dependence of M_n.

**Step 2: a measurable mixed stop identifies adjacent functions.** Fix n and a rational c. On the early branch {S_n<=c}, the stopped log likelihood has density

\[
A_{n,c}(s)=1_{\{s\le c\}}a_n(s).
\]

On the late branch {S_n>c}, its density is

\[
B_{n,c}(s)=\int_c^\infty a_n(u)k_{n+1}(s-u)\,du.
\tag{S.14}
\]

The latter is positive Lebesgue-almost everywhere on R: for each fixed s the translated null set where k_{n+1}(s-u) vanishes has Lebesgue measure zero, while a_n(u)>0 almost everywhere on the positive-measure half-line u>c. Tonelli gives the stated density and its almost-everywhere finiteness. Thus the late branch alone has a log-likelihood law equivalent to Lebesgue measure.

The stopped data space is the disjoint union of the early and late observation histories, a standard Borel space. Its likelihood ratio is exp(S_tau). Apply the same fixed-experiment classification at tau_{n,c}: there is a common nondecreasing function g_{n,c} such that M_tau=g_{n,c}(S_tau) almost surely on both branches. On the late branch this says g_{n,c}=h_{n+1}, B_{n,c}(s)ds-almost everywhere, hence Lebesgue-almost everywhere on all of R. On the early branch it says g_{n,c}=h_n almost everywhere on (-infinity,c]. Consequently h_n=h_{n+1} almost everywhere on that half-line.

Let c run through the rationals. The two functions agree Lebesgue-almost everywhere on R, and their right-continuous versions agree everywhere. Repeating over n gives one nonnegative, nondecreasing, finite and locally bounded function h such that M_n=h(S_n) almost surely for every n. Only countably many n and rational c were used, so exceptional sets can be combined into one null set. No argument swaps zero-probability individual observations or conditions on an individual observation of positive probability.

**Step 3: the sharp mixed-stop budgets imply harmonicity almost everywhere.** Fix n. By (S.13) and sharpness at tau_{n,c},

\[
0=E_P[(h(S_{n+1})-h(S_n))1_{\{S_n>c\}}]
  =\int_c^\infty (K_{n+1}h(s)-h(s))a_n(s)\,ds,
\tag{S.15}
\]

where K_{n+1}h(s)=int h(s+y) mu_{n+1}(dy). The integrand in (S.15) defines a finite signed measure, since both nonnegative terms have integral one. The signed measure vanishes on every rational half-line and hence is zero. Since a_n>0 almost everywhere,

\[
h(s)=\int h(s+y)\,\mu_{n+1}(dy)
\quad\text{for Lebesgue-almost every }s.
\tag{S.16}
\]

This derivation does not presuppose that M is a martingale or that untested stopping rules are valid.

**Step 4: harmonic measures, without a pointwise or moment shortcut.** Let nu(ds)=h(s)ds, a nonnegative Radon measure by local boundedness, and let sigma be the law of -Y_2 under P_2. By Tonelli the convolution nu*sigma has density int h(s+y) mu_2(dy). Equation (S.16) for n=1 therefore gives nu*sigma=nu as Radon measures. It also establishes local finiteness of the convolution; no pointwise upgrade of (S.16) is needed.

Deny's Theorem 3' is stated for general positive Radon sigma, not only for the compact-support special case used in S.4. Here sigma is a probability measure whose support generates R, and the convolution equality is already verified. The representing positive exponentials satisfy

\[
E_{P_2}\left[\left(\frac{dQ_2}{dP_2}(X_2)\right)^\alpha\right]=1.
\tag{S.17}
\]

Only alpha=0,1 solve this equation. For 0< alpha<1 strict concavity of x^alpha gives an expectation strictly below one. For alpha<0 or alpha>1, strict convexity gives an expectation strictly above one, allowing the value infinity. Thus the proof does not assume moments outside [0,1] exist. Deny's representation gives h(s)=a+b exp(s) Lebesgue-almost everywhere, with a,b>=0. Right continuity gives equality everywhere. Finally E_P M_1=1 and E_P exp(Y_1)=1 imply a+b=1, proving condition 3.

Condition 1 implies condition 2 immediately. Conversely a process in condition 3 is a nonnegative P-martingale, and every bounded stopped envelope is sharp and nondecreasing in its stopped likelihood ratio. Appendix A proves condition 1. All steps for a two-time process use only n=1, the deterministic times 1 and 2, and rational cutoffs. This proves (S.12) as well. QED.

**Corollary S.7 (Gaussian simple hypotheses).** For P=N(0,1) and Q=N(theta,1), theta!=0, Y=theta X-theta^2/2 has the N(-theta^2/2,theta^2) density under P. Therefore the complete class is

\[
M_n=(1-\lambda)+\lambda\exp\!\left(\theta\sum_{i=1}^nX_i-n\theta^2/2\right),
\qquad 0\le\lambda\le1.
\tag{S.18}
\]

The two-time conclusion applies already at times 1 and 2. The same reasoning covers independent Gaussian observations with known, possibly different, variances and distinct null/alternative means at each time: their log-likelihood increments have positive-variance Gaussian laws.

### S7.1. An explicit continuous two-step improvement

This calculation gives an all-loss dominator on measurable observation sets, in addition to the classification. Continue with the Gaussian model and put v=theta^2. For alpha>0, alpha!=1, consider the normalized power factor and its product martingale

\[
e_\alpha(X)=c_\alpha e^{\alpha Y},\qquad
c_\alpha=\exp\{\alpha(1-\alpha)v/2\},\qquad
M_n=c_\alpha^n e^{\alpha S_n}.
\tag{S.19}
\]

At every deterministic n this envelope is sharp and nondecreasing in L_n, so it is full-menu admissible. Use the same stopping rule for every alpha:

\[
\tau=1\quad\text{if }S_1\le0,\qquad \tau=2\quad\text{otherwise}.
\tag{S.20}
\]

Let phi_{m,w} denote the density of N(m,w), with w the variance, and let Phi be the standard normal distribution function. The early and late branch densities of S_tau under P are

\[
A(s)=1_{\{s\le0\}}\phi_{-v/2,v}(s),\qquad
B(s)=\phi_{-v,2v}(s)\Phi\!\left(\frac{s}{\sqrt{2v}}\right).
\tag{S.21}
\]

For B, use S_2~N(-v,2v) and the conditional distribution Y_1|S_2=s~N(s/2,v/2). The two original envelope values given s are c_alpha exp(alpha s) and c_alpha^2 exp(alpha s), respectively. Define the measurable envelope

\[
F(s)=e^{\alpha s}\,
\frac{c_\alpha A(s)+c_\alpha^2B(s)}{A(s)+B(s)}.
\tag{S.22}
\]

This is E_P[M_tau|S_tau=s]. Because dQ_tau/dP_tau=exp(S_tau), the conditional law given S_tau is the same under P_tau and Q_tau. Conditional cap Jensen therefore gives

\[
E_{P_\tau}F(S_\tau)=1,\qquad
E_{Q_\tau}\min(F(S_\tau)/\ell,1)
\ge E_{Q_\tau}\min(M_\tau/\ell,1)
\quad(\ell>0).
\tag{S.23}
\]

Only bounded cap functions are used. The comparison thus does not rely on an integrable alternative expectation, although Gaussian powers happen to have one here.

Since c_alpha!=1, the two branch values are different for every s<0, and A(s),B(s) are both positive there. Set ell_*=exp(-alpha)(c_alpha+c_alpha^2)/2. At s=-1 this loss lies strictly between the branch values, and it continues to do so on a nonempty interval around -1. Strict conditional cap Jensen on that interval gives a strictly positive gain at ell_*. Formula (S.22) is consequently a safe, explicit, strict all-loss dominator of the stopped power martingale.

For example, theta=2 and alpha=1/2 give ell_*=(1+exp(1/2))/2, approximately 1.32436063535. Numerical integration of the explicit bounded gain in (S.23) gives approximately 0.00304511235734 at that loss; this numerical value is illustrative, while its strict positivity and the full-loss inequalities follow analytically above.

The contrast with Theorem S.3 is exact: the finite binary model admits nontrivial product processes that pass every stopping rule up to an arbitrarily prescribed finite horizon; positive-density continuous likelihood increments force the two-time class (S.12), and every nonendpoint Gaussian power martingale is exposed by the single rule (S.20). No positive uniform lower bound on the power gain is asserted as alpha approaches 0 or 1.

### S7.2. Why unrestricted non-identical experiments do not suffice

The density/support assumption cannot simply be dropped when allowing non-identical observations. Take a first finite experiment with three distinct likelihood ratios and a sharp increasing nonlinear envelope f(R_1), and let every later observation have the same law under the null and alternative. Set M_n=f(R_1) for all n>=1. Then L_tau=R_1 and M_tau=f(R_1) at every bounded stopping rule, so every stopped envelope is sharp and full-menu admissible, although the process need not be a cash/likelihood mixture. An exact example is P_1=(1/3,1/3,1/3), Q_1=(1/6,1/3,1/2), and f(r)=r^2/E_{P_1}R_1^2. This limitation does not apply to the continuous model of S.6, where every new log-likelihood increment has a density positive on the whole real line.

## S8. Primary-source positioning and limitations

- Ramdas, Ruf, Larsson and Koolen, *Admissible anytime-valid sequential inference must rely on nonnegative martingales*, arXiv:2009.03167v3, sections 4.2 and 6, Theorem 18(2), [primary full text](https://arxiv.org/html/2009.03167v3). Their comparison is pointwise process domination; every sharp nonnegative martingale is admissible for a point null. S2 fixes an alternative and compares the entire expected cap-power curve after each stopping rule, and therefore does not contradict that theorem. Martingale validity and martingale complete classes are inherited facts.
- Koning and van Meer, *Anytime validity is free: inducing sequential tests*, JRSS B 88(4) (2026), 1366–1384, [DOI 10.1093/jrsssb/qkag050](https://doi.org/10.1093/jrsssb/qkag050); inspected author version [arXiv:2501.03982v5](https://arxiv.org/html/2501.03982v5), section 6.2, Theorem 7 and Proposition 6. They characterize logarithmic utility through compatibility of utility optimization and conditioning over all experiments. Their discussion already derives affine likelihood-ratio transforms and cash/likelihood mixtures before an endpoint condition removes the shift. S.4 instead fixes one finite iid experiment, allows all adapted processes and imposes full-menu admissibility at all bounded stopping rules; S.3 quantifies why any fixed horizon misses the restriction. We do not claim that likelihood-ratio conditioning invariance, cash/likelihood mixtures, or log utility are new.
- Deny, *Sur l'equation de convolution mu=mu*sigma*, Seminaire Brelot--Choquet--Deny, Theorie du potentiel 4 (1959--1960), expose 5, pp. 1--11, Theorem 3' on printed page 5-10, [original Numdam scan](https://numdam.org/item/SBCD_1959-1960__4__A5_0.pdf). Its positive harmonic measure representation is used in Step 5 of S.4. We do not claim this representation or its two-exponential consequence on the real line. The reduction from all stopping-rule power comparisons to one harmonic function, including the prefix-free realization, dense/lattice interior semigroup and recovery of every boundary history, is the separate statistical argument proved here.
- Chugg, Lardy, Ramdas and Gruenwald, *On admissibility in post-hoc hypothesis testing*, IJAR 191 (2026), 109634, [DOI 10.1016/j.ijar.2026.109634](https://doi.org/10.1016/j.ijar.2026.109634); inspected [arXiv:2508.00770v3](https://arxiv.org/html/2508.00770v3), sections 2 and 5.3. The definitions and full-menu fixed-experiment order are inherited from that problem. Appendix A supplies the proved complete simple-pair criterion used here.

The full-menu claims now cover both finite equivalent simple iid hypotheses (S.2--S.5) and independent, possibly non-identical, standard-Borel observations whose log-likelihood increments have densities positive almost everywhere on R (S.6--S.7). The latter class includes Gaussian simple mean hypotheses and has a two-time complete-class conclusion. Arbitrary composite nulls, unrestricted continuous laws, dependent Markov models, sparse loss menus and unbounded stopping times are outside the claims. The stopping witnesses improve their own stopped experiments, not a single sequential process simultaneously at all stopping rules.


---

# Part G. Global stopped-power order

# Global stopped-power comparison: collapse, composition, and an offline boundary

The global order requires one competing process to work at every stopping rule. It differs from terminal stability, which permits a different terminal competitor after each stopping rule.

## G1. Definitions and a general order-collapse theorem

Work on an arbitrary discrete filtered probability space (Omega,F,(F_t),Q). Let M,N be nonnegative adapted processes, finite at each finite time. Put c_l(x)=min(x/l,1), l>0. Write N >=_G M if

\[
E_Q c_\ell(N_\tau)\ge E_Q c_\ell(M_\tau)
\quad\text{for every bounded stopping time }\tau\ge1\text{ and every }\ell>0.
\tag{G.1}
\]

This definition alone makes no validity or martingale assumption. A strict global improvement means that at least one of these inequalities is strict.

**Theorem G.1 (power-one collapse of the global order).** If

\[
Q\{\limsup_{n\to\infty}M_n=\infty\}=1,
\tag{G.2}
\]

then, for any nonnegative adapted N,

\[
N\ge_G M
\quad\Longleftrightarrow\quad
N_t\ge M_t\quad Q\text{-almost surely for every finite }t\ge1.
\tag{G.3}
\]

The order equivalence does not require a null law, iid observations, a finite alphabet, conditional densities, or validity of either process.

**Proof.** Pointwise order implies (G.1), since a countable union of exceptional sets is null. Conversely fix t and l, and suppose

\[
A=\{c_\ell(M_t)>c_\ell(N_t)\},\qquad
d=E_Q[1_A(c_\ell(M_t)-c_\ell(N_t))]>0.
\]

Let H=inf{n>=t+1:M_n>=l}. Assumption (G.2) gives Q(H< infinity)=1. For an integer K>=t+1 define the bounded stopping time tau_K=t on A and tau_K=H wedge K on A^c. On A the baseline's power advantage is exactly d after integration. On A^c cap(N)<=1. If H<=K the baseline cap is one and no negative contribution is possible. Therefore

\[
E_Q[c_\ell(M_{\tau_K})-c_\ell(N_{\tau_K})]
\ge d-E_Q[1_{A^c\cap\{H>K\}}(1-c_\ell(M_K))]
\ge d-Q(A^c\cap\{H>K\}).
\tag{G.4}
\]

The last probability tends to zero, contradicting (G.1). Thus c_l(N_t)>=c_l(M_t) almost surely. Taking all positive rational l and all finite t gives N_t>=M_t simultaneously. Indeed, if N_t< M_t, some rational loss strictly between them gives a strict cap deficit. QED.

Only a tail power-one property is used: for each (t,l), one needs to approximate cap one by bounded stopping rules after t. The stronger condition M_n->infinity in Q-probability suffices using deterministic continuation K; (G.2) permits repeated downward excursions and uses hitting times instead.

**Corollary (a single bounded strictly increasing utility suffices).** Let u:[0,infinity)->[0,1) be strictly increasing with limit one at infinity; concavity is not required. Under (G.2), the inequalities E_Q u(N_tau)>=E_Q u(M_tau) at every bounded stopping time are equivalent to N_t>=M_t almost surely at every finite t. Thus the collapse is not caused by requiring an entire menu of losses. For example the single utility u(x)=x/(1+x) suffices.

**Proof.** If A={u(M_t)>u(N_t)} has integrated deficit d>0, choose a threshold B with 1-u(B)< d/3. On A stop at t; on A^c stop when M next reaches B, truncated at K. The baseline advantage is at least d-(1-u(B))-Q(H_B>K). The latter probability tends to zero by (G.2), giving a contradiction for large finite K. Strict increase of u identifies the wealth order. This argument requires a bounded utility with a common upper limit and does not apply to the unbounded linear objective u(x)=x. QED.

### G1.1. A quantitative finite witness

Inequality (G.4) is a finite-horizon certificate. A cap deficit of size d at a known time/event cannot be hidden once the baseline's remaining crossing-tail probability is below d. It is a bound for the actual stopped-power comparison, not an appeal to an unbounded stopping rule.

For an iid positive product M_K=product_{i<=K}e(X_i), suppose log e under Q lies in [a,b] and has mean g>0. If Kg>log l, the classical bounded-increment Hoeffding bound gives

\[
Q(H>K)\le Q(M_K<\ell)
\le\exp\!\left\{-\frac{2(Kg-\log\ell)^2}{K(b-a)^2}\right\}.
\tag{G.5}
\]

Consequently any integer K larger than

\[
\max\left\{t,\frac{2(\log\ell)_+}{g},
\frac{2(b-a)^2}{g^2}\log\frac1d\right\}
\tag{G.6}
\]

is sufficient for a strictly negative comparison for N at tau_K. The Hoeffding inequality is an inherited concentration bound; the stopping witness and (G.4) are the relevant order argument. The constant-increment case b=a is handled directly and does not require division by b-a.

There is also an exact quantitative form. For fixed l define

\[
D_\ell=\sup_{\tau\text{ bounded}} E_Q[c_\ell(M_\tau)-c_\ell(N_\tau)].
\]

Under (G.2),

\[
D_\ell=\sup_{\tau\text{ bounded}}
E_Q[(c_\ell(M_\tau)-c_\ell(N_\tau))_+].
\tag{G.7}
\]

The upper bound is immediate. For the reverse bound, take any bounded sigma, stop on its positive-deficit event, and on the complement continue until M next reaches l, with a deterministic truncation K. The proof of (G.4) applies with the bounded random time sigma, and its error tends to zero. Then take the supremum over sigma. Thus uniform epsilon dominance over all stopped expected caps is exactly equivalent to bounding the optimal stopped expected positive deficit by epsilon; favorable outcomes cannot compensate for an avoidable loss on another observed event.

## G2. Consequences for anytime-valid processes

Now introduce a null law P with P|F_t equivalent to Q|F_t for every finite t. A process is bounded-stopping valid if it is nonnegative, adapted, M_0=1 and E_P M_tau<=1 for every bounded stopping time, including time zero.

**Corollary G.2.** If M is a sharp nonnegative P-martingale and satisfies (G.2), any bounded-stopping-valid N with N >=_G M is identical to M at every finite time almost surely under both laws. In particular M is globally Pareto admissible.

**Proof.** Theorem G.1 gives N_t>=M_t under Q and hence under P by local equivalence. But E_P N_t<=1=E_P M_t. The nonnegative difference is zero. Countably many times can be handled simultaneously. QED.

**Corollary G.3 (complete class inside the consistent region).** Within the bounded-stopping-valid processes satisfying (G.2), global Pareto admissibility is equivalent to being a sharp nonnegative P-martingale.

**Proof.** The preceding corollary proves sufficiency. The point-null pathwise complete-class result of Ramdas--Ruf--Larsson--Koolen supplies a sharp nonnegative P-martingale H that dominates any bounded-stopping-valid M. Its construction uses the Snell envelope and Doob compensation, not an alternative-power calculation. In the present bounded-stop formulation, take U_t=ess sup_{sigma>=t, sigma bounded}E_P[M_sigma|F_t]. Upward-directed pasting gives E_P U_t<=1; thus U is a finite nonnegative P-supermartingale dominating M, with U_0=1. Its Doob compensation H=U+A is a sharp nonnegative martingale and H>=M. If M is not itself such a martingale, H differs at some finite time on a set of positive P, hence positive Q, probability. A rational loss detects a strict expected cap gain there. Moreover H also satisfies (G.2), since H>=M. Thus M is inadmissible even within the consistent region. The inherited component is the pathwise martingale majorant; Theorem G.1 is the connection from expected stopped power to that pointwise order. QED.

Consistency is sufficient for the order collapse, not claimed necessary. Without a power-one condition the global order need not be pointwise. For example, under P=(1/2,1/2), Q=(1/3,2/3), the product of e=(3/2,1/2) is a sharp P-martingale but a Q-supermartingale. Cash N=1 dominates its cap powers at every bounded stopping time by conditional sampling and Jensen, and strictly improves loss one at time one. Nevertheless N_1< M_1 on the first symbol, a positive-Q event.

## G3. Conditional composition gives a second large global class

The following simple uniqueness fact is useful beyond finite experiments.

**Lemma G.4 (uniqueness of a full-menu admissible envelope).** In any equivalent simple experiment, if E is safe and full-menu C-admissible, any safe F weakly dominating all its cap powers satisfies F=E almost surely.

**Proof.** Admissibility implies equality of every cap power. The midpoint (E+F)/2 is safe and cap concavity gives weak domination of E. If E differs from F on a positive-probability set, one positive rational loss lies strictly between E and F on a positive-probability subset. At that loss the cap Jensen inequality for their midpoint is strict on the subset. This contradicts admissibility. No alternative-side first moment is used. QED.

For the next theorem assume a standard-Borel history model with regular conditional laws, trivial initial sigma field, and finite-time local equivalence of P,Q. Dependence across observations is allowed. Write P_h,Q_h for the next-observation conditional laws at history h.

**Theorem G.5 (global admissibility from conditional steps).** Let M be a sharp nonnegative P-martingale. For every t>=0, including the empty initial history at t=0, assume that at almost every history h with M_t(h)>0 the next factor M_{t+1}/M_t is full-menu C-admissible for (P_h,Q_h). Then M is globally Pareto admissible among all bounded-stopping-valid adapted competitors, without a consistency assumption.

**Proof.** At time one, global cap dominance and Lemma G.4 give N_1=M_1. Suppose N_t=M_t. For any A in F_t use the bounded stopping time t+1 on A and t on A^c. Null validity and E_P M_t=1 give

\[
E_P[1_A(N_{t+1}-M_t)]\le0.
\]

Hence E_P[N_{t+1}|F_t]<=M_t almost surely. Global cap dominance at the same stops gives

\[
E_Q[c_\ell(N_{t+1})|F_t]
\ge E_Q[c_\ell(M_{t+1})|F_t]
\]

for each positive rational l. Regular conditional laws and continuity in l give a common full-measure set of histories on which these inequalities hold for every l>0. Local equivalence makes P_h,Q_h equivalent at almost every history. When M_t(h)>0, divide both envelopes by this known capital and apply conditional safety, the assumed one-step admissibility and Lemma G.4. Thus N_{t+1}=M_{t+1}. When M_t(h)=0, the nonnegative conditional null expectation forces both next values to be zero. Induction proves equality at every time. The use of arbitrary measurable A replaces any finite-atom argument. QED.

**Predictable fractional likelihood betting.** Let R_{t+1}=dQ_h/dP_h be the conditional likelihood ratio, and let lambda_t in [0,1] be any history-measurable choice. The process

\[
M_{t+1}=M_t\{(1-\lambda_t)+\lambda_tR_{t+1}\}
\tag{G.8}
\]

is a sharp nonnegative P-martingale. Each conditional factor is sharp and nondecreasing in its conditional likelihood ratio, hence is full-menu admissible by Appendix A. Theorem G.5 therefore proves global Pareto admissibility for all these history-dependent strategies, in dependent as well as iid models. This is a power-order consequence; validity of conditional multiplication itself is inherited.

**Binary iid product class.** In a binary iid experiment label the symbols so that q_1>p_1 and r_1>r_0. A nonnegative fixed factor e with E_P e<=1 generates a globally admissible product if and only if

\[
E_Pe=1,\qquad e_0\le e_1.
\tag{G.9}
\]

Sufficiency is Theorem G.5. If the mean is strictly between zero and one, dividing the factor by its mean gives a strict pointwise process improvement; the zero-mean case is immediate. If the mean is one but e_0>e_1, then E_Q e=1+(q_1-p_1)(e_1-e_0)<1. The product is a Q-supermartingale. For every bounded tau, Jensen gives E_Q c_l(M_tau)<=c_l(E_Q M_tau)<=c_l(1). The nonconstant first factor gives a strict loss-one improvement. Thus cash is a single global dominator. Zero factors and the constant-one factor are included.

## G4. A natural product with exponential offline savings and no global process improvement

Take

\[
P=(1/3,1/3,1/3),\quad Q=(1/6,1/3,1/2),\quad
r=(1/2,1,3/2),\quad e=(3/5,1,7/5)=\tfrac15+\tfrac45r.
\tag{G.10}
\]

This is ordinary fixed-fraction likelihood betting: retain one fifth of current wealth and invest four fifths in the likelihood-ratio bet at each observation. It is positive and P-sharp. Strict concavity of log gives

\[
E_Q\log e>\tfrac45E_Q\log r
=\tfrac45D(Q\Vert P)>0.
\tag{G.11}
\]

The inequality is strict because r differs from one with positive Q-probability. The iid strong law implies product e(X_i)->infinity Q-almost surely. Corollary G.2 therefore forbids every nontrivial single-process global dominator. Theorem G.5 independently reaches the same conclusion from the conditional steps.

Yet this e is not a normalized likelihood-ratio power. Its middle coordinate e_2=r_2=1 would force the normalizing constant to be one. Strict convexity of E_P r^alpha and its values at alpha=0,1 leave only those two possible exponents, and e is neither cash nor r. The companion Theorem T.2 in Part T therefore yields a strictly positive kappa and

\[
C_n=\exp\{-n\kappa+o(n)\},\qquad\kappa>0,
\tag{G.12}
\]

for the minimum null risk of preserving all cap powers at the fixed sample size n. Its original-space attainers exist by Lemma T.1. Thus every sufficiently large fixed experiment has a strictly better full-menu test, with exponentially decreasing risk price, while no single anytime-valid process can improve the full vector over all bounded stopping rules.

This conclusion does not assert a large gain at small n. Exact rational rearrangement gives C_n=1 for n=1,...,7 and

\[
C_8=\frac{622781600743}{622782421875}<1.
\tag{G.13}
\]

For orientation C_20 is approximately 0.9995400 and C_80 approximately 0.9947774. The exponential conclusion is asymptotic and its exact exponent is the companion variational formula, not an inference from these finite numbers.

## G5. Local monotonicity is sufficient but is not the global complete class

A finite exact example rules out an attempted classification of all globally admissible binary martingales by the sign of each one-step bet.

Use P=(1/2,1/2), Q=(1/3,2/3), r=(2/3,4/3). Set tau=1 if X_1=1, and tau=4 if X_1=0. Let

\[
F=\frac{L_\tau^{13}}{E_P L_\tau^{13}},\qquad
M_n=E_P[F\mid F_n],\quad n\ge0.
\tag{G.14}
\]

Here F is measurable at tau, so the process remains constant after tau. It is sharp and nonnegative. Its terminal envelope is a strictly increasing likelihood-ratio power, hence full-menu admissible. Any globally dominating martingale N must have N_tau=F by Lemma G.4. Optional conditioning then forces equality up to tau. After any stopped leaf w with value x>0, compare stops that extend only that leaf to a later time and use loss x. The baseline cap is one on that leaf; domination forces the competitor to be at least x there. Its conditional null budget equals x, forcing equality. A zero leaf is already absorbing by nonnegativity. Thus N=M at all times. General bounded-stopping-valid competitors reduce to this case by the inherited pointwise martingale majorant from G.3. This proves global admissibility.

Nevertheless the first bet runs against the likelihood ordering. Put B=E_P r^{13}=11186176/531441. The ratio of the two conditional first-step values is B^3/8192, namely

\[
\frac{M_1(0)}{M_1(1)}
=\frac{170865743498313728}{150094635296999121}>1,
\]

and the values themselves are

\[
M_1(0)=\frac{341731486996627456}{320960378795312849}
\approx1.06471549,
\quad
M_1(1)=\frac{300189270593998242}{320960378795312849}
\approx0.93528451.
\tag{G.15}
\]

The branch with a smaller one-step likelihood ratio receives more capital because its prescribed terminal experiment continues for three additional observations. This example is globally admissible and fails local one-step admissibility. It prevents a bet-sign condition from being promoted from G.5 to a necessary condition.

The results above do not classify every history-dependent globally admissible martingale outside the consistent region. Compact-convex Pareto existence arguments and finite-tree dynamic programming remain available for majorants, but no new general complete class is claimed from those standard methods.

## G6. Primary-source comparison

- Ramdas, Ruf, Larsson and Koolen, *Admissible anytime-valid sequential inference must rely on nonnegative martingales*, [arXiv:2009.03167v3](https://arxiv.org/html/2009.03167v3), section 4.2, Remark 7, Theorem 18(2), section 6.2 and the final paragraph of section 11. Their dominance is defined pointwise; their point-null martingale majorant and characterization are inherited in G.3. The inspected statements do not formulate the alternative-side expected-cap order (G.1) or derive its collapse from (G.2). Section 11 explicitly leaves alternative-specific optimality criteria for further work. This is a statement about the inspected source, not a comprehensive priority claim.
- The same authors, *Testing exchangeability: fork-convexity, supermartingales, and e-processes*, [arXiv:2102.00630v4](https://arxiv.org/abs/2102.00630), International Journal of Approximate Reasoning 141 (2022), 83--109, [DOI 10.1016/j.ijar.2021.06.017](https://doi.org/10.1016/j.ijar.2021.06.017), equations (5a)--(5b), use limsup e=infinity as the power-one/consistency condition. That terminology and hitting-time interpretation are inherited.
- Polson and Zantedeschi, *Bayes with No Shame: Admissibility Geometries of Predictive Inference*, [arXiv:2603.05335v4](https://arxiv.org/pdf/2603.05335), Definitions 5.4--5.5 and Theorem 5.6, also define the anytime-valid order pointwise and attribute the point-null result to Ramdas et al. The cited pointwise definition does not establish the alternative-side cap-power order equivalence in G.1.
- Koning and van Meer, *Preferences over E-processes*, [SAVI 2026 official program](https://savi-conference.github.io/2026/program/). The available talk abstract describes time preferences, a discount-indexed utility family and likelihood-power processes optimal over stopping rules. G.1 instead compares two arbitrary processes using one fixed bounded terminal utility under the stated alternative-side crossing condition. This distinguishes the stated objectives, but no full manuscript or theorem statement was retrieved for this talk; a complete theorem-level overlap assessment remains unavailable. The abstract is not treated as proof either of equivalence or of disjointness.
- The finite price formula and its exponential limit in G.4 are inherited from the companion T module, whose separate complete-passivity, financial cost-efficiency and large-deviation comparisons remain applicable. G.4 combines that result with the global impossibility theorem; the prior comparisons in T remain applicable.

The additional mechanisms here are observable-event stopping pasting, cap saturation, and uniqueness under the full family of capped utilities. Classical optional sampling, conditional multiplication, conditional Jensen, the pointwise martingale complete class, the strong law and Hoeffding's inequality are not claimed as new.


---

# Part T. Independent repetition

# Exact all-loss risk exponents for repeated bets

## T1. Statistical problem and inherited finite-experiment geometry

Let the alphabet be \(\{1,\ldots,d\}\), let \(p_i,q_i>0\) be probability vectors, and assume \(P\ne Q\). Write \(r_i=q_i/p_i\). A positive sharp one-observation e-variable is a vector \(e_i>0\) with \(\sum_i p_i e_i=1\). Under the independent repeated experiment define

\[
 E_n(x_1,\ldots,x_n)=\prod_{j=1}^n e_{x_j},\qquad
 R_n(x_1,\ldots,x_n)=\prod_{j=1}^n r_{x_j}.
\tag{T.1}
\]

The loss menu in this part is the entire interval \((0,\infty)\). The canonical randomized test associated with a nonnegative envelope \(F\) has power

\[
 b_F(\ell)=\mathbb E_{Q^n}\min(F/\ell,1).
\]

Its risk is \(\mathbb E_{P^n}F\). Define the **all-loss risk price**

\[
 C_n=\inf\{\mathbb E_{P^n}F:
 F\ge0,\ b_F(\ell)\ge b_{E_n}(\ell)\text{ for every }\ell>0\}.
\tag{T.2}
\]

The competitor may be any function on the full sample, including a function of the full likelihood ratio. It need not factor or be produced by a sequential betting algorithm. Thus the optimization does not restrict the competitor to the original product family. Since every sample atom has positive probability, the problem involves ordinary finite vectors. Always \(0< C_n\le1\).

We use and prove the finite version of the established cost-efficient rearrangement principle. It is the full-menu specialization of Appendix A, Theorem 5; it also belongs to the payoff-distribution pricing and stochastic-dominance literature of Dybvig, Bernard--Chen--Vanduffel and Beare. This principle, and the existence of an improvement at a fixed horizon, are not claimed as new here.

**Lemma T.1 (risk price and original-space attainer).** Let \(Y>0\) and \(R=dQ/dP>0\) on a finite experiment, and let \(q_Y,q_R\) be their increasing quantiles under \(Q\). Then

\[
 C(Y)=\int_0^1\frac{q_Y(u)}{q_R(u)}\,du.
\tag{T.3}
\]

For a value \(r\) of \(R\), let
\(I_r=(Q\{R< r\},Q\{R\le r\}]\). An attainer is the original-space function

\[
 F^*(x)=\frac{1}{Q(R=r)}\int_{I_r}q_Y(u)\,du,
 \qquad r=R(x).
\tag{T.4}
\]

**Proof.** For a nonnegative finite random variable \(Z\), put
\(A_Z(v)=\int_0^v q_Z(u)\,du\). The elementary identity

\[
 A_Z(v)=\sup_{t\ge0}\{\mathbb E_Q\min(Z,t)-(1-v)t\}
\tag{T.5}
\]

follows by choosing a \(v\)-quantile, splitting any atom at its endpoint. Full-cap dominance therefore implies \(A_F\ge A_Y\) on \([0,1]\). The rearrangement inequality minimizes \(\mathbb E_Q[F/R]\), for fixed marginal laws, by coupling \(F\) increasingly with \(R\). One can verify this finite inequality by exchanging two oppositely ordered pieces of equal \(Q\)-mass: the cost difference is the product of their ordered differences. Splitting atoms on an auxiliary uniform interval justifies arbitrary unequal masses. Hence

\[
 \mathbb E_PF\ge\int_0^1 w(u)q_F(u)\,du,
 \qquad w=1/q_R.
\]

The decreasing step function \(w\) satisfies
\(\int wq_F=w(1)A_F(1)+\sum_j (w_j-w_{j+1})A_F(u_j)\).
All coefficients are nonnegative. This proves the lower bound in (T.3). For (T.4), its risk is the right side of (T.3), while Jensen's inequality for \(z\mapsto\min(z,t)\) gives every cap dominance. The auxiliary atom splitting has disappeared after the conditional average, so no extra random variable is needed in the envelope. Positivity and finiteness follow from the finite, strictly positive input. \(\square\)

## T2. The exact exponent

Write

\[
 a_i=\log e_i,\quad b_i=\log r_i,\quad
 D(v\Vert q)=\sum_i v_i\log(v_i/q_i),\quad 0\log0=0.
\]

For \(c\ge0\) and \(z\in\mathbb R^d\), define the two entropy-constrained means

\[
 m_z^+(c)=\max_{v\in\Delta_d:D(v\Vert q)\le c}\sum_i v_i z_i,
 \qquad
 m_z^-(c)=\min_{v\in\Delta_d:D(v\Vert q)\le c}\sum_i v_i z_i.
\tag{T.6}
\]

The constraint set is compact and nonempty. The functions are continuous in \(c\), agree with \(q\cdot z\) at zero, and saturate at the extreme values of \(z\). Put \(c_*=-\log\min_i q_i\); every distribution in \(\Delta_d\) has relative entropy at most \(c_*\).

**Theorem T.2 (sharp all-loss exponent).** For every input above, the following limit exists:

\[
 \lim_{n\to\infty}\frac1n\log C_n
 =\max_{\sigma\in\{-,+\}}\max_{0\le c\le c_*}
 \{m_a^\sigma(c)-m_b^\sigma(c)-c\}
 =:-\kappa(P,Q,e).
\tag{T.7}
\]

Moreover \(\kappa\ge0\), and its zero set is exactly

\[
 \kappa=0
 \quad\Longleftrightarrow\quad
 e_i=\frac{r_i^\alpha}{\sum_j p_jr_j^\alpha}
 \quad(i=1,\ldots,d)
 \text{ for some }\alpha\ge0.
\tag{T.8}
\]

In particular, every other strictly positive sharp e-variable incurs a strictly positive, exactly characterized exponential risk-price loss under independent repetition. No generic nonlattice assumption, distinct-likelihood assumption, or local central-limit approximation is used.

### T2.1. Quantiles at exponential ranks

Let \(Z_1,\ldots,Z_n\) be iid with \(P(Z=z_i)=q_i\), write \(\bar Z_n=n^{-1}\sum_j Z_j\), and let \(q_{z,n}\) be its increasing quantile. For \(c\ge0\), put

\[
 h_{z,n}^-(c)=q_{z,n}(\tfrac12e^{-nc}),\qquad
 h_{z,n}^+(c)=q_{z,n}(1-\tfrac12e^{-nc}).
\tag{T.9}
\]

**Lemma T.3.** For either sign, \(h_{z,n}^\sigma(c)\to m_z^\sigma(c)\) at every \(c\ge0\), and the convergence is uniform on every compact interval of \(c\).

**Proof.** The constant \(z\) case is immediate. Otherwise the finite-alphabet method of types gives the large-deviation rate

\[
 I_z(t)=\min\{D(v\Vert q):v\in\Delta_d,\ v\cdot z=t\}.
\tag{T.10}
\]

For completeness, a type \(v\) of denominator \(n\) has probability between
\((n+1)^{-d}e^{-nD(v\Vert q)}\) and \(e^{-nD(v\Vert q)}\), and there are at most \((n+1)^d\) types. Approximating a minimizing distribution by types proves the corresponding upper and lower tail exponential bounds. On \([\min z,q\cdot z]\), \(I_z\) is continuous and strictly decreasing until its zero at \(q\cdot z\); on \([q\cdot z,\max z]\), it is continuous and strictly increasing. This also follows from the unique exponentially tilted distribution at each interior mean. At the extremes the rates are \(-\log\sum_{i:z_i=\min z}q_i\) and \(-\log\sum_{i:z_i=\max z}q_i\).

For \(c>0\), a number strictly below \(m_z^-(c)\) has lower-tail rate greater than \(c\), while a number strictly between \(m_z^-(c)\) and the mean has lower-tail rate less than \(c\). These facts sandwich the quantile in (T.9). At a saturated extreme the same argument is one-sided. The upper tail is identical with inequalities reversed. At \(c=0\), the law of large numbers forces the median quantiles to the mean. The factor \(1/2\) avoids the erroneous substitution of rank one at \(c=0\).

The entropy-constrained means are continuous, including the saturation points, by the rate description. For each \(n\), the lower function is nonincreasing in \(c\), and the upper function is nondecreasing. Pointwise convergence of such monotone functions to a continuous function on a compact interval is uniform: choose a partition on which the limit oscillates by less than \(\epsilon\), use convergence at its finitely many endpoints, then sandwich every intermediate value by adjacent endpoints. This argument uses monotonicity in \(c\), not an unproved monotonicity in \(n\). \(\square\)

### T2.2. Laplace calculation and endpoint control

Apply Lemma T.1 with \(Y=E_n\), \(R=R_n\). Monotonicity of the exponential function turns its quantiles into exponentials of the quantiles of the two sample means. Split the integral at \(u=1/2\), and on each half set \(u=\tfrac12e^{-nc}\) or \(1-u=\tfrac12e^{-nc}\). Then

\[
 C_n=\frac n2\sum_{\sigma\in\{-,+\}}
 \int_0^\infty
 \exp\{n[h_{a,n}^\sigma(c)-h_{b,n}^\sigma(c)-c]\}\,dc.
\tag{T.11}
\]

For \(c\ge c_*\), both sample-mean quantiles are already at their corresponding extreme values: any chosen extreme repeated symbol has probability at least \((\min_iq_i)^n\), exceeding the half-rank in (T.9). Thus the integrand's exponent is exactly a constant minus \(c\) beyond \(c_*\). On \([0,c_*]\), Lemma T.3 gives uniform convergence of the exponent to the continuous function in (T.7). The upper exponential bound follows by its maximum plus an arbitrarily small error. The lower bound follows by integrating over a nonempty one-sided neighborhood of a maximizing point; this also covers an endpoint maximum. The explicit exponential tail contributes the value at \(c_*\) and cannot increase the maximum. The prefactor \(n/2\), the fixed interval lengths and the sum over two signs have zero logarithmic rate. This proves (T.7).

### T2.3. Nonnegativity and the equality classification

Define the probability \(A_i=p_i e_i\), which has full support. For every \(v\in\Delta_d\),

\[
 v\cdot a-v\cdot b-D(v\Vert q)=-D(v\Vert A).
\tag{T.12}
\]

For the plus branch choose a maximizer \(v\) of \(a\) in (T.6). Then

\[
 m_a^+(c)-m_b^+(c)-c
 \le v\cdot a-v\cdot b-D(v\Vert q)
 =-D(v\Vert A)\le0.
\tag{T.13}
\]

For the minus branch choose instead a minimizer \(v\) of \(b\). Since \(m_a^-(c)\le v\cdot a\), precisely the same upper bound holds. Hence \(\kappa\ge0\).

If the plus branch has value zero, all inequalities in (T.13) are equalities. Consequently \(v=A\), \(c=D(A\Vert q)\), and \(A\) maximizes both \(a\) and \(b\) on the entropy ball. If \(A=q\), then \(a=b\) and \(e=r\). Otherwise \(c>0\), and a full-support maximizer of the nonconstant linear statistic \(b\) on this entropy ball is a positive exponential tilt

\[
 A_i=\frac{q_i e^{\theta b_i}}{\sum_jq_j e^{\theta b_j}},\qquad\theta>0.
\tag{T.14}
\]

To justify this fact without boundary assumptions, the entropy gradient at the interior point \(A\ne q\) is nonconstant. The multiplier condition for the two smooth constraints \(\sum v_i=1\), \(D(v\Vert q)=c\) therefore applies. Its multiplier has positive sign for a maximum: equivalently, strict convexity of entropy makes the positive exponential tilt the unique maximizer at its own entropy radius. A zero multiplier would make \(b\) constant. A negative tilt would have mean below \(q\cdot b\), so would not maximize over a set containing \(q\). Formula (T.14) follows. Since \(\log(A_i/q_i)=a_i-b_i\), this gives \(a_i=(1+\theta)b_i+\beta\), a power with exponent greater than one.

If the minus branch has value zero, it gives \(v=A\), \(c=D(A\Vert q)\), and \(A\) minimizes both \(a\) and \(b\). Apart from \(A=q\), the corresponding tilt has parameter \(-\theta\), \(\theta>0\), so
\(a=(1-\theta)b+\beta\). Since \(A\) minimizes \(b\) and has mean strictly below that of \(q\), a negative coefficient \(1-\theta\) would make \(q\) have a strictly smaller \(a\)-mean than \(A\). This contradicts the simultaneous minimum. Hence \(0\le1-\theta<1\). The normalization \(\sum p_i e_i=1\) determines \(\beta\). Compactness in (T.7) ensures a zero supremum is attained, so the preceding alternatives exhaust its zero set.

Conversely, if \(e_i=r_i^\alpha/Z\) for \(\alpha\ge0\), then \(E_n=R_n^\alpha/Z^n\). The two variables are comonotone, so (T.3) is their actual expectation \(\mathbb E_{P^n}E_n=1\). Thus \(C_n=1\) for every \(n\), proving (T.8). \(\square\)

## T3. Operational meaning: the largest common improvement of all loss levels

For an arbitrary positive finite baseline \(Y\), call \(\gamma>0\) an attainable common risk scale if there is a safe \(G\), \(\mathbb E_PG\le1\), such that

\[
 b_G(\ell/\gamma)\ge b_Y(\ell)
 \quad\text{for every }\ell>0.
\tag{T.15}
\]

**Corollary T.4 (sharp simultaneous significance improvement).** The smallest attainable \(\gamma\) is exactly \(C(Y)\). It is attained by \(G=F^*/C(Y)\), with \(F^*\) from (T.4). Therefore for the repeated experiment the best simultaneous loss multiplier is

\[
 1/C_n=\exp\{n\kappa+o(n)\}.
\tag{T.16}
\]

For each \(n\) with \(C_n<1\), the normalized risk-price attainer strictly dominates the original product rule at some loss and weakly dominates it at every loss. If \(\kappa>0\), this holds for every sufficiently large \(n\), but need not hold at the first few sample sizes. This is a comparison against all safe full-sample rules, not merely against another one-step transform.

**Proof.** Condition (T.15) is exactly full-cap dominance of \(\gamma G\) over \(Y\). Thus its cost is at least \(C(Y)\), whereas its cost is at most \(\gamma\); this proves necessity. The claimed attainer proves sufficiency. When \(C(Y)<1\), scaling the positive finite \(F^*\) upwards strictly increases a cap power for a sufficiently large finite cap. \(\square\)

## T4. Complete fixed-horizon repetition class and its boundaries

**Corollary T.5.** For a strictly positive sharp e-variable on the finite nontrivial experiment, its product at every deterministic sample size is all-loss admissible if and only if it has the form (T.8).

**Proof.** A nonpower has \(C_n<1\) for every sufficiently large \(n\) by Theorem T.2, so Corollary T.4 gives a strict dominator. For a power with \(\alpha>0\), the envelope is a strictly increasing function of the likelihood ratio, with equal envelopes on equal likelihood ratios and sharp null budget. To check sufficiency directly, choose an increasing strictly concave bounded differentiable utility \(U\) with \(U'(E_n(x))=1/R_n(x)\). Such a derivative is obtained by strictly decreasing interpolation through the finitely many specified points, with positive integrable tails. The envelope uniquely maximizes \(U(z)-z/R_n(x)\) pointwise. A full-cap dominator would have at least as large expected \(U\), strictly larger if some cap improves (represent \(U\) by a positive mixture of caps with curvature of full support). Its risk budget and pointwise optimality give the opposite inequality. For \(\alpha=0\), the envelope is one; domination at loss one forces the competitor to be at least one everywhere, and the sharp budget forces equality. \(\square\)

This fixed-horizon class is not a claim of a new general tensor-rigidity principle. The classical complete-passivity theorems of Pusz--Woronowicz and Lenard already show that scalar ordering preserved through all tensor powers imposes an exponential form. Large-sample Blackwell dominance and tensor majorization also have a substantial existing information-theoretic theory. The additional object that must be compared to those results is the exact risk-price exponent (T.7), its full-support equality cases, and the simultaneous operational optimum (T.15). In particular, arbitrary unequal rational \(Q\)-weights do not by themselves distinguish the finite-n optimization from the expected-utility work-extraction objective discussed in T6.

The assumptions are material. If \(P=Q\), the price of any sharp envelope is one although it can be inadmissible by conditional averaging. Zero-valued e-variables require separate support-endpoint cases and are not covered by (T.7)--(T.8). With a restricted menu, full-cap quantile dominance no longer describes the same optimization. For a nonsharp positive input with mean \(m\in(0,1)\), homogeneity gives \(C_n(e)=m^nC_n(e/m)\), so its exponent is \(-\log m+\kappa(P,Q,e/m)\).

## T5. Exact finite checks and reference obligations

For \(P=(1/3,1/3,1/3)\), \(Q=(1/6,1/3,1/2)\), and \(e=(1/10,14/10,15/10)\), the one-step envelope is increasing and sharp but not a likelihood-ratio power. The companion exact checker aggregates the \((n+1)(n+2)/2\) multinomial types, sorts their integer product numerators, and merges their exact integer \(Q^n\)-masses. Thus its risk prices have exact rational certificates; numerical entropy-ball optimization is reported separately as a diagnostic of (T.7), not as proof of the limit or of an inequality.

The general proof above is analytic. The closest primary sources include Dybvig's payoff-distribution pricing; Beare's stochastic-dominance cost result; the two 1978 complete-passivity papers; the 2021 Econometrica large-sample Blackwell/Renyi theorem; Jensen's 2019 tensor-majorization theorem; Francica--Dell'Anna's expected-utility optimization; and the current e-value complete-class and GROW literature.

## T6. An equivalent earlier objective and the role of both tails

Francica and Dell'Anna, *Optimal work extraction from quantum batteries based on the expected utility hypothesis*, Physical Review E 109 (2024), 044119, DOI [10.1103/PhysRevE.109.044119](https://doi.org/10.1103/PhysRevE.109.044119), study the minimum exponential work moment. In the inspected [author version, arXiv:2311.14489v3](https://arxiv.org/html/2311.14489v3), Section III.1.5, Eq. (53), their incoherent-state objective is

\[
 J_n=\min_U\operatorname{Tr}\!\left[B^{\otimes n}U^*C^{\otimes n}U\right],
 \quad B=\rho e^{-sH},\quad C=e^{sH}.
\tag{T.17}
\]

Here \(s>0\) is physical risk aversion. It is unrelated to the likelihood-ratio notation \(r_i\) above. This objective is an exact prior for the finite-n optimization, not merely an analogy.

For \(q_i=1/d\), take \(s=1\), \(\rho_i=p_ie_i\), and \(H_i=-\log(q_i/p_i)\). Then \(B_i=e_i/d\) and \(C_i=1/r_i\). The minimum trace pairs the increasingly ordered eigenvalues of \(B^{\otimes n}\) with the decreasingly ordered eigenvalues of \(C^{\otimes n}\), by the finite rearrangement inequality. It is therefore exactly \(C_n\). For rational \(q_i=m_i/M\), replace state i by \(m_i\) copies, each with probabilities \(p_i/m_i\) and \(1/M\), and keep its envelope value \(e_i\). This preserves all laws entering (T.3) and gives the same objective on a uniform reference experiment. Possible repeated energies are harmless to the trace minimization. Thus the unequal rational reference probabilities are not a new optimization problem.

The same paper's Eqs. (69)--(75) derive an entropy-shell lower bound and assert asymptotic saturation. They use a same-entropy Gibbs output distribution. The minimum-energy, nonnegative-temperature branch of this argument cannot be applied as an unconditional exact-rate theorem. The following exact input displays the obstruction.

Take \(s=1\), \(H=\operatorname{diag}(0,\log2)\), and \(\rho=\operatorname{diag}(1/3,2/3)\). Then \(B=I/3\) and \(C=\operatorname{diag}(1,2)\). Consequently, for every n and every unitary U,

\[
 \operatorname{Tr}[B^{\otimes n}U^*C^{\otimes n}U]
 =3^{-n}\operatorname{Tr}(C^{\otimes n})=1.
\tag{T.18}
\]

Its exact optimal logarithmic rate is zero. This is also the statistical input \(e\equiv1\), for which (T.3) and (T.8) give \(C_n=1\).

In the same-entropy, minimum-energy branch, a binary type with excited-state mass x is sent to a distribution with excited-state mass \(\min(x,1-x)\). The proposed exponential expression in Eq. (70) then reduces to

\[
 f(x)=D(\operatorname{Bern}(x)\Vert\operatorname{Bern}(2/3))
       +(\log2)\max(0,2x-1).
\tag{T.19}
\]

On \([0,1/2]\) the first divergence decreases toward its minimum at \(2/3\), which lies outside that interval. On \([1/2,1]\) the unconstrained minimum of the full expression would be at \(1/3\), again outside the interval. Thus

\[
 \min_{0\le x\le1} f(x)=f(1/2)
 =\log\frac{3}{2\sqrt2}>0.
\tag{T.20}
\]

The exponential lower bound \(J_n\ge\exp[-n\min f+o(n)]\) is consistent with (T.18); a claim of saturation on this branch is not. Choosing a different entropy branch is a different optimization argument and would require its own compatibility conditions. This calculation concerns that specific unconditional saturation inference in the inspected version, not the priority of (T.17), the validity of its finite-n ordering, or every other result of that paper.

The direct proof of (T.7) avoids a separate type-by-type saturation assertion. It orders the complete product marginals on one common quantile scale and controls both exponential tails. This gives a formula with its equality set for every positive finite input, including flat spectra such as (T.18), repeated likelihood values and nonuniform reference weights. The variational exponent and its statistical scale interpretation are studied with these prior results deducted.


---

# Part U. Nondominated families

# Exact failure of Pareto admissibility under finite atomic contamination

The established ingredients are the null-polar modification argument, empirical-support randomization, the birthday inequality, and elementary symmetric-polynomial maximization. The proposed increment is the exact uniform Pareto-domination defect for every sample size, support bound, contamination fraction and loss menu, together with the resulting existence classification and the contrast between every countable subproblem and the complete weakly compact experiment. Section U.10 records the closest inspected primary literature and the limited claim.

## U.1. The experiment and the exact meaning of a defect

Let \(P\) be an atomless Borel probability measure on \([0,1]\), and let \(n,k\) be positive integers. Let \(\mathcal R_k\) contain every Borel probability measure supported on at most \(k\) points. For a fixed \(\varepsilon\in[0,1]\), the null and alternatives on \(\Omega=[0,1]^n\) are

\[
\mathsf P=P^{\otimes n},
\qquad
\mathsf Q_R=((1-\varepsilon)P+\varepsilon R)^{\otimes n},
\qquad R\in\mathcal R_k.                                      \tag{U.1}
\]

The loss menu \(\mathcal L\subset(0,\infty)\) is any nonempty set, and \(M=\sup\mathcal L\in(0,\infty]\). A randomized family is a collection \(\delta=(\delta_\ell)_{\ell\in\mathcal L}\) of Borel maps \(\Omega\to[0,1]\) whose pointwise envelope

\[
E_\delta(x)=\sup_{\ell\in\mathcal L}\ell\delta_\ell(x)           \tag{U.2}
\]

is Borel measurable. We require

\[
\int E_\delta\,d\mathsf P\le 1.                              \tag{U.3}
\]

The envelope may take the value \(+\infty\) on a \(\mathsf P\)-null set. This convention matters only when \(M=\infty\), and is the same convention used in Part C for null-polar saturation. Each actual decision \(\delta_\ell\) remains bounded and finite. Section U.8 separately proves the answer when an unbounded-menu envelope is required to be finite at every point.

All families below are actual Borel functions. They are **not** identified modulo \(\mathsf P\)-null sets, because such sets may have positive alternative probability. No joint measurability in the loss index is assumed or needed. There is no continuity, symmetry, likelihood-ratio, canonical-form, or finite-dimensional restriction on competitors.

Write \(\mathcal D\) for the safe families, and

\[
\pi_\delta(R,\ell)=\int\delta_\ell\,d\mathsf Q_R.
\]

The relation \(\psi\succeq\delta\) means

\[
\pi_\psi(R,\ell)\ge\pi_\delta(R,\ell)
\quad\text{for every }R\in\mathcal R_k,\ \ell\in\mathcal L.
\]

A strict dominator satisfies this relation and has a strict inequality at at least one coordinate. Define

\[
\begin{split}
D(\delta)
&=\sup_{\substack{\psi\in\mathcal D\\\psi\succeq\delta}}
  \ \sup_{\substack{R\in\mathcal R_k\\\ell\in\mathcal L}}
  \{\pi_\psi(R,\ell)-\pi_\delta(R,\ell)\},\\
d_{n,k,\varepsilon,\mathcal L}
&=\inf_{\delta\in\mathcal D}D(\delta).
\end{split}                                                   \tag{U.4}
\]

The inner and outer suprema in \(D\) are suprema, not assumed maxima. The competitor \(\delta\) itself is feasible, so \(0\le D(\delta)\le1\). Directly from the quantifiers,

\[
D(\delta)=0
\quad\Longleftrightarrow\quad
\delta\text{ is Pareto admissible}.                            \tag{U.5}
\]

In particular, the equality does not depend on attainment of either supremum. A positive uniform lower bound for \(D\) rules out admissibility for **every** family in (U.2)–(U.3).

Set

\[
m_\ell=\min(1,1/\ell),\qquad
h_M=\sup_{\ell\in\mathcal L}(1-m_\ell)
   =(1-1/M)_+,\qquad b=(1-\varepsilon)^n,                       \tag{U.6}
\]

where \(1/\infty=0\). Write \((k)_r=k(k-1)\cdots(k-r+1)\), with \((k)_0=1\), and define

\[
a_{n,k}(\varepsilon)=
\sum_{r=0}^{\min(n,k)}
 {n\choose r}(1-\varepsilon)^{n-r}\varepsilon^r
 \frac{(k)_r}{k^r}.                                           \tag{U.7}
\]

Equivalently, draw \(r\sim\mathrm{Bin}(n,\varepsilon)\); conditional on \(r\), draw \(r\) independent labels from \(\{1,\ldots,k\}\). Then \(a_{n,k}(\varepsilon)\) is the probability that no positive label is repeated. This description fixes all endpoint conventions, including \(\varepsilon=0,1\).

## U.2. Main theorem

**Theorem U.1 (exact minimal Pareto defect).** Under (U.1)–(U.3),

\[
\boxed{\displaystyle
d_{n,k,\varepsilon,\mathcal L}
=h_M\bigl[a_{n,k}(\varepsilon)-(1-\varepsilon)^n\bigr].}
                                                                  \tag{U.8}
\]

The infimum over all safe randomized families is attained. If \(M>1\), let

\[
C=\{x\in[0,1]^n:\text{some }i< j\text{ satisfy }x_i=x_j\},
\qquad
\delta^*_\ell(x)=
\begin{cases}
1,&x\in C,\\
m_\ell,&x\notin C.
\end{cases}                                                       \tag{U.9}
\]

Its envelope equals \(M\) on \(C\) and \(1\) outside \(C\); its null risk is \(1\); and it attains (U.8). If \(M\le1\), the full-rejection family \(\delta_\ell=1\) is safe and attains zero defect.

For \(\delta^*\), the outer supremum over competitors in (U.4) is always attained by a single competitor: choose an \(R\) uniform on any \(k\) distinct points and use the pointwise modification in Lemma U.2. There is a separate coordinate-attainment issue. If the right side of (U.8) is positive and \(M\in\mathcal L\), then \(M<\infty\), and an individual gain attains \(D(\delta^*)\) at that \(R\) and loss \(M\). If \(M\notin\mathcal L\), no triple of competitor, alternative and loss attains that positive value: it is approached along losses tending to \(M\), including for the fixed maximizing competitor just described. No general attainment assertion is made for an arbitrary \(\delta\).

The minimizing rule \(\delta^*\) is itself inadmissible whenever (U.8) is positive. Thus minimizing this exact admissibility defect does not create a Pareto-maximal procedure in an experiment in which no such procedure exists.

### U.2.1. Null-polar improvements and the individual power ceiling

**Lemma U.2.** Fix \(R\in\mathcal R_k\), let \(A_R\) be its finite support, and put

\[
S_R=\{x:\text{some coordinate }x_i\in A_R\}.
\]

Then \(\mathsf P(S_R)=0\), and there is a positive measure \(\nu_R\), supported on \(S_R\), such that

\[
\mathsf Q_R=b\mathsf P+\nu_R,\qquad \nu_R(\Omega)=1-b.            \tag{U.10}
\]

Every safe family \(\psi\) satisfies

\[
\pi_\psi(R,\ell)\le b m_\ell+1-b.                              \tag{U.11}
\]

For any \(\delta\in\mathcal D\), the family

\[
\psi^{R}_\ell(x)=
\begin{cases}
1,&x\in S_R,\\
\delta_\ell(x),&x\notin S_R
\end{cases}                                                    \tag{U.12}
\]

belongs to \(\mathcal D\), dominates \(\delta\) pointwise at every loss, and has gain

\[
\pi_{\psi^R}(R,\ell)-\pi_\delta(R,\ell)
=G_{R,\ell}(\delta)
:=\int_{S_R}(1-\delta_\ell)\,d\mathsf Q_R.                      \tag{U.13}
\]

**Proof.** Atomlessness gives \(P(A_R)=0\) and hence \(\mathsf P(S_R)=0\). Expand the product in (U.1). The term in which all \(n\) observations come from \(P\) is \(b\mathsf P\); every other term gives probability one to \(S_R\). Their sum is \(\nu_R\), proving (U.10).

The envelope constraint gives \(\ell\psi_\ell\le E_\psi\), so
\(\int\psi_\ell\,d\mathsf P\le m_\ell\). Integrating (U.10), and using \(\psi_\ell\le1\), proves (U.11).

The envelope of (U.12) is \(M\) on \(S_R\) and \(E_\delta\) outside. It is Borel and has the same null expectation as \(E_\delta\), including under the extended-envelope convention. Each coordinate is pointwise at least the old coordinate. Equation (U.13) follows by subtraction. \(\square\)

The exceptional set in this lemma depends on \(R\). Its uncountable union need not be null. Confusing those two statements would incorrectly suggest that all individual ceilings are simultaneously attainable.

### U.2.2. A lower bound for every measurable randomized family

**Lemma U.3.** For every \(\delta\in\mathcal D\) and every \(\ell\in\mathcal L\),

\[
D(\delta)\ge
\bigl[a_{n,k}(\varepsilon)-b\bigr]
\left(1-\int\delta_\ell\,d\mathsf P\right)
\ge
\bigl[a_{n,k}(\varepsilon)-b\bigr](1-m_\ell).                  \tag{U.14}
\]

**Proof.** Let \(Z_1,\ldots,Z_k\) be iid with law \(P\) and set
\(R_Z=k^{-1}\sum_{j=1}^k\delta_{Z_j}\). With probability one these are distinct, but \(R_Z\in\mathcal R_k\) even on the remaining event.

Conditionally on \(Z\), construct independent draws from \((1-\varepsilon)P+\varepsilon R_Z\) as follows. Draw independent labels \(B_i\sim\mathrm{Bernoulli}(\varepsilon)\), independent \(J_i\sim\mathrm{Unif}\{1,\ldots,k\}\), and independent \(W_i\sim P\), all independent of \(Z\). Let \(Y_i=W_i\) if \(B_i=0\), and \(Y_i=Z_{J_i}\) if \(B_i=1\).

Let \(H\) be the event that at least one \(B_i\) is one and that the labels \(J_i\) for those indices are distinct. Then
\(\Pr(H)=a_{n,k}(\varepsilon)-b\). For any fixed discrete label pattern in \(H\), the coordinates \(Y_1,\ldots,Y_n\), after averaging over \(Z,W\), are independent with law \(P\): they use distinct independent \(Z_j\)'s and independent fresh \(W_i\)'s. Thus

\[
\mathbb E\bigl[1_H(1-\delta_\ell(Y))\bigr]
=\bigl[a_{n,k}(\varepsilon)-b\bigr]
 \int(1-\delta_\ell)\,d\mathsf P.                              \tag{U.15}
\]

Whenever \(H\) occurs, \(Y\in S_{R_Z}\). Since the integrand is nonnegative, Tonelli and the conditional construction give

\[
\begin{split}
\sup_{R\in\mathcal R_k}G_{R,\ell}(\delta)
&\ge \mathbb E_Z G_{R_Z,\ell}(\delta)\\
&=\mathbb E[1_{\{Y\in S_{R_Z}\}}(1-\delta_\ell(Y))]\\
&\ge\mathbb E[1_H(1-\delta_\ell(Y))].
\end{split}                                                    \tag{U.16}
\]

All integrands here are Borel: the event \(Y\in S_{R_Z}\) is a finite union of coordinate equalities \(Y_i=Z_j\). The family of conditional product laws is a Borel kernel, also evident from this explicit finite-label construction. No supremum over an uncountable parameter set is integrated.

Lemma U.2 implies \(D(\delta)\ge\sup_R G_{R,\ell}(\delta)\), and safety gives the last inequality in (U.14). This proves the lemma. Notice that (U.16) proves a supremum bound; it does not claim that some \(R\) attains that average or the supremum. \(\square\)

Taking the supremum over \(\ell\) in (U.14) proves the lower bound in Theorem U.1 for every safe family, including noncanonical and nonsymmetric families.

### U.2.3. Collision probabilities and a matching upper bound

**Lemma U.4 (classical birthday inequality in the needed form).** Let \(p=(p_1,\ldots,p_k)\) be nonnegative with \(\sum p_i=1\), allowing zero masses, and let \(e_r(p)\) be its elementary symmetric polynomial of degree \(r\). Put \(e_0=1\). Then

\[
r!e_r(p)\le\frac{(k)_r}{k^r}\quad(0\le r\le k).               \tag{U.17}
\]

Equality holds simultaneously for all \(r\) at \(p_i=1/k\).

**Proof.** The cases \(r=0,1\) are identities. For \(2\le r\le k\), choose a maximizer of \(e_r\) on the compact probability simplex and, among maximizers, choose one minimizing \(\sum_i p_i^2\). If two coordinates \(a,b\) differ, write the other coordinates as \(q\). The decomposition

\[
e_r(q,a,b)=e_r(q)+(a+b)e_{r-1}(q)+ab\,e_{r-2}(q)
\]

shows that replacing \(a,b\) by their common average cannot decrease \(e_r\), because \(e_{r-2}(q)\ge0\). An increase contradicts maximality. Equality contradicts the minimal squared norm because \(a\ne b\). Therefore all coordinates of this chosen maximizer equal \(1/k\), giving
\(e_r(p)\le {k\choose r}k^{-r}\). This is (U.17). \(\square\)

For \(R\) with masses \(p_1,\ldots,p_m\), pad the vector by zeroes to length \(k\). Fresh \(P\) draws coincide neither with each other nor with the finite atomic support, almost surely. Therefore only a repeated atomic label can cause a collision, and

\[
\begin{split}
a_R:=\mathsf Q_R(C^c)
&=\sum_{r=0}^{\min(n,k)}
 {n\choose r}(1-\varepsilon)^{n-r}\varepsilon^r r!e_r(p),\\
b&\le a_R\le a_{n,k}(\varepsilon).
\end{split}                                                    \tag{U.18}
\]

The upper equality holds for any \(R\) uniform on \(k\) distinct points.

**Completion of Theorem U.1.** Atomlessness gives \(\mathsf P(C)=0\), so the family (U.9) is safe and its claimed envelope is measurable. Its power is

\[
\pi_{\delta^*}(R,\ell)=1-(1-m_\ell)a_R.                       \tag{U.19}
\]

For any safe \(\psi\), whether or not it dominates \(\delta^*\), (U.11) and (U.19) imply

\[
\pi_\psi(R,\ell)-\pi_{\delta^*}(R,\ell)
\le(1-m_\ell)(a_R-b)
\le h_M[a_{n,k}(\varepsilon)-b].                             \tag{U.20}
\]

This proves the matching upper bound for \(D(\delta^*)\). For each fixed \(R\), applying (U.12) to \(\delta^*\) attains the first bound in (U.20): outside \(S_R\), the law \(\mathsf Q_R\) equals \(b\mathsf P\), and \(\delta^*=m_\ell\) almost surely there under \(\mathsf P\); on \(S_R\) the modification is one. Thus

\[
\pi_{\psi^R}(R,\ell)=b m_\ell+1-b,\qquad
\pi_{\psi^R}(R,\ell)-\pi_{\delta^*}(R,\ell)
=(1-m_\ell)(a_R-b).                                          \tag{U.21}
\]

For uniform \(R\), the same competitor \(\psi^R\) works at every loss, so taking losses tending to \(M\) gives exactly the lower bound in (U.8) and proves attainment of the outer supremum over competitors. If \(M\in\mathcal L\) and the value is positive, take \(\ell=M\) to attain an individual gain. If \(M\notin\mathcal L\), every finite loss has \(1-m_\ell< h_M\) whenever the value is positive. Equation (U.20) then makes every individual gain strictly smaller than (U.8), although their supremum equals it. The case \(M\le1\) is immediate from safe full rejection. \(\square\)

## U.3. Exact existence and nonexistence consequences

**Corollary U.5.** Suppose \(M>1\).

1. If \(0<\varepsilon<1\), there is no Pareto-admissible family for any finite \(n\) and any \(k\ge1\).
2. If \(\varepsilon=1\) and \(n\le k\), there is no Pareto-admissible family, and
   \[
   d_{n,k,1,\mathcal L}=h_M\frac{(k)_n}{k^n}>0.               \tag{U.22}
   \]
3. If \(\varepsilon=1\) and \(n>k\), admissible families exist. In fact, the zero-risk family
   \[
   \delta^0_\ell=1_C\quad(\ell\in\mathcal L)                 \tag{U.23}
   \]
   has power one at every alternative and loss.
4. If \(\varepsilon=0\), the constant family \(\delta_\ell=m_\ell\) is simultaneously optimal and admissible.

If \(M\le1\), full rejection is safe and admissible for every parameter choice.

**Proof.** If \(0<\varepsilon<1\), the \(r=1\) summand in \(a_{n,k}(\varepsilon)-b\) is
\(n\varepsilon(1-\varepsilon)^{n-1}>0\). Theorem U.1 and (U.5) prove item 1 with the stated all-families quantifier. If \(\varepsilon=1\), (U.7) equals \((k)_n/k^n\) for \(n\le k\), and zero for \(n>k\), proving item 2.

For item 3, iid observations from a law on at most \(k\) points must contain a collision when \(n>k\). Thus \(\mathsf Q_R(C)=1\) for every \(R\), whereas \(\mathsf P(C)=0\). The envelope of (U.23) is \(M1_C\) (with the declared extended-value interpretation), so its null risk is zero and its powers all equal one. Any competitor has powers at most one. Null-polar modifications may change a representative without changing its powers, but cannot give a strict power increase at any coordinate; hence (U.23) is admissible.

For item 4, all alternatives equal \(\mathsf P\), and the elementary bound \(\int\delta_\ell\,d\mathsf P\le m_\ell\) is attained by the constant family. The last assertion follows from the safe envelope \(M\le1\). \(\square\)

The positive lower bound means that no safe rule has an admissible majorant in the regimes of items 1–2. A theorem asserting existence of such a majorant therefore cannot retain this conclusion for arbitrary nondominated families merely by assuming weak compactness or a positive common absolutely continuous component.

## U.4. Compactness, full support, total variation, and nondomination

**Proposition U.6.** Take \(P\) to be uniform on \([0,1]\). The alternative family in (U.1) is weakly compact. For \(0<\varepsilon<1\), every one-observation alternative has full topological support and includes the same positive component \((1-\varepsilon)P\). For every \(R\in\mathcal R_k\),

\[
d_{\rm TV}((1-\varepsilon)P+\varepsilon R,P)=\varepsilon,
\qquad
d_{\rm TV}(\mathsf Q_R,\mathsf P)=1-(1-\varepsilon)^n.         \tag{U.24}
\]

For every \(\varepsilon>0\), no \(\sigma\)-finite measure dominates all of the \(\mathsf Q_R\).

**Proof.** The compact set \(\Delta_{k-1}\times[0,1]^k\) maps onto \(\mathcal R_k\) by
\((p,x)\mapsto\sum_jp_j\delta_{x_j}\). It is weakly continuous because integration of each continuous function is \(\sum_jp_jf(x_j)\). The contamination map is weakly continuous. The \(n\)-fold product map is also weakly continuous: convergence holds first for products of coordinatewise continuous functions and then for every continuous function on the compact product space by uniform approximation. The image is therefore weakly compact.

Every nonempty relatively open interval has positive \(P\)-probability, hence positive alternative probability when \(\varepsilon<1\). The first identity in (U.24) follows from \(R\perp P\). For the second, (U.10) decomposes the difference as \(\nu_R-(1-b)\mathsf P\), with mutually singular positive parts of mass \(1-b\). Here \(d_{\rm TV}\) is the supremum over measurable events.

If a \(\sigma\)-finite measure \(\mu\) dominated all alternatives, the choice \(R=\delta_x\) would force
\(\mu(\{(x,\ldots,x)\})>0\) for every \(x\in[0,1]\), since \(\mathsf Q_{\delta_x}\) assigns that singleton mass \(\varepsilon^n>0\). A \(\sigma\)-finite measure has at most countably many positive-mass singletons: cover the space by countably many finite-measure sets, and in each set count the finitely many singletons with mass at least \(1/j\), for each positive integer \(j\). This contradicts uncountability. \(\square\)

Consequently, even arbitrarily small positive TV contamination of a known atomless law can destroy all Pareto-admissible procedures for a fixed nontrivial menu. The exact defect tends to zero with the contamination fraction; its positivity, and not a discontinuity in its magnitude, produces the existence failure.

## U.5. Every countable restriction has a simultaneous optimum

**Theorem U.7.** Fix any countable collection \(R_1,R_2,\ldots\) in \(\mathcal R_k\). There is a single safe randomized family attaining the individual power ceiling (U.11) for every \(R_j\) and every loss. In particular, this restricted problem has a simultaneously optimal, Pareto-admissible family.

**Proof.** For \(M\le1\), use full rejection. For \(M>1\), the union \(A=\bigcup_j\operatorname{supp}(R_j)\) is countable, Borel, and \(P\)-null. The set

\[
N_A=\{x:\text{some coordinate lies in }A\}
\]

is \(\mathsf P\)-null. Let \(\delta^A_\ell=1\) on \(N_A\) and \(m_\ell\) outside. Its envelope is \(M\) on \(N_A\) and \(1\) outside, and its null risk is one. For each \(j\), all singular mass \(\nu_{R_j}\) lies in \(N_A\); the \(b\mathsf P\) component gives \(N_A\) zero mass. Therefore

\[
\pi_{\delta^A}(R_j,\ell)=1-b+b m_\ell
\]

for all \(j,\ell\), which is the upper bound (U.11). No strict dominator exists in this restricted problem. \(\square\)

There are countable weakly dense collections of such alternatives, obtained from rational weights and rational atom locations. Their simultaneous optimum does not extend to the whole compact family in the nonexistence regimes. For an explicit failure of the same rule, choose \(x\notin A\) and take \(R=\delta_x\). Then \(\mathsf Q_R(N_A)=0\), so \(\pi_{\delta^A}(R,\ell)=m_\ell\). Saturation on \(S_R\) gives a pointwise dominator with gain

\[
(1-b)(1-m_\ell)>0
\]

whenever \(\varepsilon>0\) and \(\ell>1\).

This is an exact obstruction to replacing the common-domination/countable-coordinate argument by weak density. Arbitrary Borel decision powers need not be continuous under weak convergence of the distributions. The theorem does not say that finite information can never prove a fact about a specified rule; it says that every countable restriction of this particular experiment is soluble even when the complete experiment has no admissible rule at all.

## U.6. Composite atomless nulls

**Corollary U.8.** Let \(\mathcal P_0\) be any nonempty family of atomless Borel probabilities on \([0,1]\). Require safety under every \(P^{\otimes n}\), \(P\in\mathcal P_0\), and compare powers at every

\[
((1-\varepsilon)P+\varepsilon R)^{\otimes n},
\qquad P\in\mathcal P_0,\quad R\in\mathcal R_k.
\]

With \(D\) defined using all these coordinates and this feasible class, the exact formula (U.8), its attaining collision rule, and the existence classification in Corollary U.5 continue to hold. For a countable set of atomic laws \(R_j\), the conclusion of Theorem U.7 holds simultaneously over every \(P\in\mathcal P_0\).

**Proof.** For the lower bound, fix one \(P_0\in\mathcal P_0\) and repeat Lemma U.3 with iid latent points from \(P_0\). Every improvement (U.12) remains safe under every null: \(S_R\) is null for the product of every atomless law. It is pointwise at least the old family, hence preserves all composite-alternative coordinates.

For the upper bound, each safe \(\psi\) has \(\int\psi_\ell\,dP^{\otimes n}\le m_\ell\) for each \(P\). The collision set is null for all those products, and the probability calculation (U.18) depends only on \(\varepsilon,n\) and the masses of \(R\). Equations (U.19)–(U.21) apply at every pair \(P,R\). Finally, the countable union \(A\) in Theorem U.7 is null under every atomless law. \(\square\)

No compactness assertion is made for an unrestricted family of atomless nulls; that family generally is not weakly closed.

## U.7. Quantitative consequences and the classical birthday scale

For \(M>1\) the quantity in (U.8) is explicit and finite. The first few cases illustrate how the smooth component changes the pure finite-support boundary:

\[
\begin{array}{c|c}
\text{case} & d_{n,k,\varepsilon,\mathcal L}/h_M\\ \hline
n=1 & \varepsilon\\
n=2 & 2\varepsilon(1-\varepsilon)+
             \varepsilon^2(1-1/k)\\
k=1 & n\varepsilon(1-\varepsilon)^{n-1}\\
\varepsilon=1,\ n\le k & (k)_n/k^n\\
\varepsilon=1,\ n>k & 0 .
\end{array}                                                     \tag{U.25}
\]

In the \(k=1,n=1,\varepsilon=1\) entry, the probabilistic convention gives one.

For fixed \(n,k\),

\[
d_{n,k,\varepsilon,\mathcal L}
=h_M\,n\varepsilon+O(\varepsilon^2)
\quad\text{as }\varepsilon\downarrow0.                        \tag{U.26}
\]

For fixed \(k\) and \(0<\varepsilon<1\), the defect is positive for every finite \(n\), but tends to zero as \(n\to\infty\). Indeed, with at most \(k\) atomic labels usable without repetition, the expression (U.7) is a finite sum of polynomial factors in \(n\) times an exponentially decaying factor \((1-\varepsilon)^{n-r}\).

If \(M>1\) and \(\varepsilon\in(0,1]\) are fixed and \(n,k\to\infty\) with \(n/\sqrt{k}\to c\in[0,\infty)\), then

\[
d_{n,k,\varepsilon,\mathcal L}
\longrightarrow h_M\exp(-\varepsilon^2c^2/2).                \tag{U.27}
\]

To verify this, for \(0\le r\le n=O(\sqrt{k})\), expand

\[
\log\frac{(k)_r}{k^r}
=\sum_{j=0}^{r-1}\log(1-j/k)
=-\frac{r(r-1)}{2k}+O(n^3/k^2),
\]

uniformly in \(r\). For \(r\sim\mathrm{Bin}(n,\varepsilon)\), one has
\(r/\sqrt{k}\to\varepsilon c\) in probability, since its variance divided by \(k\) tends to zero. The factors are bounded by one, so their expectations converge to the right side without \(h_M\). Also \(b=(1-\varepsilon)^n\to0\). These facts prove (U.27).

The birthday mechanism and the \(\sqrt{k}\) scale are classical and are not claimed as a new threshold. The content here is their exact conversion into a defect defined through genuine, simultaneous Pareto dominators, including the contamination and loss-menu factors.

## U.8. Why the envelope convention changes an unbounded-menu answer

Consider instead the class \(\mathcal D_{\rm fin}\) in which \(E_\delta(x)<\infty\) for every \(x\in\Omega\), while \(M=\infty\). Define \(D_{\rm fin}\) and \(d_{\rm fin}\) by (U.4) with this feasible class.

**Proposition U.9.** In this alternative convention,

\[
\boxed{\displaystyle
d_{\rm fin}=1-(1-\varepsilon)^n.}                             \tag{U.28}
\]

The constant canonical family \(\delta_\ell=m_\ell\) attains the infimum. For \(\varepsilon>0\), no admissible family exists, even if \(\varepsilon=1\) and \(n>k\).

**Proof.** For any \(\delta\in\mathcal D_{\rm fin}\), choose a sequence \(\ell_j\in\mathcal L\) tending to infinity. The envelope inequality gives

\[
0\le\delta_{\ell_j}(x)\le
\min(E_\delta(x)/\ell_j,1)\longrightarrow0
\quad\text{at every }x.
\]

Fix any \(R\in\mathcal R_k\). To improve the coordinate \(\ell_j\), change only \(\delta_{\ell_j}\) to one on \(S_R\), leaving every other coordinate unchanged. The new envelope on \(S_R\) is at most \(\max(E_\delta,\ell_j)\), hence is finite everywhere, measurable, and has the same null expectation. This is a pointwise dominator in \(\mathcal D_{\rm fin}\), with gain
\(\int_{S_R}(1-\delta_{\ell_j})\,d\mathsf Q_R\).
Dominated convergence makes this gain tend to
\(\mathsf Q_R(S_R)=1-b\). Therefore \(D_{\rm fin}(\delta)\ge1-b\) for every such \(\delta\).

For the constant family \(\delta_\ell=m_\ell\), (U.11) bounds every gain by
\((1-b)(1-m_\ell)\le1-b\). The preceding lower bound gives equality. Positivity implies the nonexistence assertion by the same quantifier argument as (U.5). \(\square\)

Thus (U.23) is a zero-risk admissible rule for a bounded menu, or for an unbounded menu with extended envelopes on null-polar sets. It is not a finite-everywhere-envelope rule in the unbounded case. The difference is a change of the decision class, not an exception to the main theorem.

## U.9. Verification scope

The universal statements are proved above. The companion exact-arithmetic script checks the finite-label probability identities by a direct enumeration independent of the elementary-symmetric formula. It tests nonuniform atomic masses, the pure and contaminated endpoints, the uniform maximum on finite rational grids, the oracle gain identity, and the strict/non-strict phase boundaries for small \(n,k\). The result file binds the script by SHA-256.

The run of 2026-11-27 UTC passed 43,775 exact rational assertions across 1,425 cases and 121,084 positive-probability label strings. It covers \(n=1,\ldots,5\), \(k=1,\ldots,4\), five contamination fractions including both endpoints, and all denominator-four mass vectors plus the uniform vector. The script is code/check_structural_formula.py; the result is results/structural_exact_checks.json; the script SHA-256 is 23d8843d8a24fc882737575e823368aee3ca7956f3db69e3d7ffdaf440c99fef.

This enumeration is not a discretization proof for arbitrary Borel rules and does not certify nonexistence over an uncountable family. The analytical random-support argument in Lemma U.3 is essential for those statements.

## U.10. Prior work, source scope, and limited contribution claim

The sources below were inspected in their primary full-text versions on 2026-11-27 UTC. Version identifiers, rather than a rendering date, identify the research text.

| Primary source and inspected scope | Established content used or separated | Difference addressed by this module |
| --- | --- | --- |
| Larsson, Ramdas and Ruf, [A complete characterization of testable hypotheses, arXiv:2601.05217v3](https://arxiv.org/html/2601.05217v3), version dated 23 July 2026; introduction, Examples 1.3–1.4, Appendix E.1–E.2. | General nondominated testability through finitely additive closures; Dirac/continuous examples; atomic contamination and quantized alternatives. Example 1.3 attributes its point-mass construction to van der Vaart (2002). | We do not claim discovery of nondominated failure or atomic counterexamples. The object here is the existence of any Pareto-maximal family and the exact all-\(n,k,\varepsilon\) domination defect, with every countable restriction soluble. |
| Müller, Luo and Barber, [Are all models wrong? Fundamental limits in distribution-free empirical model falsification, arXiv:2502.06765v2](https://arxiv.org/html/2502.06765v2), version dated 5 June 2025; Appendix A.2, with related occupancy calculations in Appendix B. | Random empirical distributions, sampling with and without replacement, and a birthday-based impossibility argument. | The random-support lower-bound mechanism is inherited. Here it is combined with null-polar pointwise dominators and a matching exact oracle bound for the Pareto defect. |
| Paninski, [A coincidence-based test for uniformity given very sparsely-sampled discrete data](https://sites.stat.columbia.edu/liam/research/pubs/sparse-unif-test.pdf), primary author PDF; abstract, introduction, collision calculation. | Collision tests, the classical birthday inequality, and sparse finite-alphabet testing scales. The paper explicitly attributes uniform distributions minimizing coincidences to older work. | Neither Lemma U.4 nor the \(\sqrt{k}\) birthday scale is claimed as new. The decision class and exact domination-defect question differ from uniformity testing on a known alphabet. |
| Koning, [How e-values generalize hypothesis testing: a Neyman–Pearson lemma for the e-value, arXiv:2409.05654v10](https://arxiv.org/html/2409.05654v10), version dated 29 July 2026; discussion of general composite-null/simple-alternative optimization and negligible events in Sections 1.4 and 6, outlook in Section 8. | General optimization for a fixed simple alternative, including negligible events and no common-domination assumption. | A scalar optimizer for each fixed alternative does not give a family that is undominated simultaneously at every alternative and loss. Our nonexistence statement does not contradict that theory. |

The closest general nondominated source is considerably broader than this construction in its testability criterion. Its results should not be presented as superseded. The exact construction here provides a quantitative boundary for the particular all-coordinate admissible-majorant claim in Part C.

The sources inspected do not contain the displayed formula (U.8) or the stated Pareto-existence/countable-restriction classification in this same decision problem. This is a bounded literature comparison, not a guarantee of worldwide priority. The established ingredients identified at the start are not counted as new.


---

# Part R. Background complete-class results and proofs

# Composite randomized post-hoc tests: complete certificates and sharp finite obstructions

## Technical abstract

Randomized post-hoc tests share a worst-loss risk budget while their powers are compared at every fixed alternative and loss. We study the resulting entire Pareto class. On a standard Borel observation space, arbitrary dominated null and alternative families and an arbitrary menu of finite positive losses admit a complete asymptotic certificate theory. For unbounded menus the construction uses an explicit dominating null risk anchor; a countable mixture of original nulls supplies the anchor on their joint support, while a null-polar region is saturated separately. A certificate has finitely many power coordinates, a finite knot maximum, and finitely many null prices in the augmented family. Its nonnegative defect converges in infimum to the exact maximal weighted power gain among all dominators. Every certificate bounds that gain by its defect plus an explicit summable tail. A maximizing dominator exists on the original observation space. No least-favourable ordinary null, dual minimizer, common positive scalarization, or universal convergence rate is assumed.

The theory has two sharp operational complements. On n observations with finitely many positive null and alternative laws, at most 4n+1 baseline-dependent loss thresholds decide all weak and strict power comparisons on an otherwise arbitrary, possibly unbounded menu. A finite linear program therefore decides admissibility exactly, subject to an explicitly supplied menu oracle. In contrast, a compact countable alternative family with likelihood ratios in [1/2,3/2], each at total-variation distance 1/8 from the null, has an admissible constant envelope that cannot be represented by any covering ordinal-indexed lexicographic system of finite countably additive nonnegative priors. It has an absolutely convergent centered certificate with infinite total weight. For every p>1, a subfamily has a power-deficit frontier of order g^p and a matching necessary and sufficient ordinary certificate mass of order eta^(1-p). More generally the required mass can diverge arbitrarily fast while the common likelihood bounds, separation and compactness bound remain fixed.

For compact families continuous in total variation, a general identity also equates the infimal mass of finite positive approximate-Bayes certificates with a ratio determined by the entire power-deficit frontier. It includes the finite-support endpoint distinction and an exact transfer of local frontier constants. A separate Neyman–Pearson boundary calculation expresses the frontier by two subprobability quantile integrals, permits atoms through original-space randomization, and yields explicit certificate costs from the boundary mass profile. These links use classical minimax, exact-penalty, margin and sorting principles; neither the existence of approximate Bayes certificates nor the margin exponent itself is asserted as new.

The simple-hypothesis normal form, exact risk-price construction, finite-alternative results and their complete proofs are retained in self-contained appendices. Classical separation, Neyman–Pearson optimization, rearrangement, dual quantization and the Komlós theorem are used as established methods. The asserted extension is the complete all-coordinate certificate, its exact finite-observation reduction, and the regular infinite-family obstruction with quantitative sharpness, together with the stated operational and statistical cost identities.

## A guide to the question and the results

For a measurable nonnegative envelope E and a loss ell, the canonical decision is min(E/ell,1). Safety requires E_P E<=1 for every null P. A competitor improves the original decision problem only when it preserves every alternative/loss power and increases at least one. Maximizing the power of one alternative, or a single worst-case growth criterion, does not characterize this whole frontier.

Part C gives a positive complete-class result. Choose countable dense nulls and alternative/loss pairs. Positive summable weights turn strict coordinatewise improvement into a strict scalar gain, but the optimization still imposes every baseline power constraint. Finite problems keep only initial constraints. A common risk bound prevents their optimizers from escaping; concave caps preserve inequalities when Cesàro averages converge. Finite convex duality then turns each approximating problem into an explicit nonnegative regret expression. This is stronger operational content than merely defining an optimization value: any exhibited finite multiplier vector provides a verified all-menu upper bound, and those certificates are complete in the limit.

Part F proves that the loss menu itself can be compressed exactly on a finite experiment. The adjacent menu endpoints of the baseline envelope suffice for weak dominance. One additional representative in each relevant interval is essential for strict dominance. This distinction prevents a false zero-improvement verdict. The resulting linear program returns a strict dominator when one exists; it need not return an admissible majorant, which is supplied separately by Part C.

Part I explains why the asymptotic qualification in Part C is substantive. Finite-dimensional covering lexicographic representations fail even for a compact family with uniformly bounded positive likelihood ratios. The failure persists for every ordinal number of ordinary prior layers and for an atomless observation realization. An explicit centered identity still proves admissibility. Its finite truncations quantify the price of replacing an exact infinite certificate with an ordinary finite one.

Part D makes the quantitative connection usable beyond the recursive example. The mass of a positive finite-support certificate is characterized by the whole gain-deficit frontier. A local lower power bound on that frontier is equivalent to a corresponding upper bound on certificate growth. Part N computes the exact frontier for a Neyman–Pearson boundary model and translates its two-sided boundary mass distribution into sharp certificate constants. These are applications and refinements of established variational tools, not a claim to originate minimax duality, exact penalization or low-noise margin theory.

The parts and appendices use local section, theorem and equation numbering. A reference to a numbered statement is local to its part unless another part is named. Appendix A contains the full simple-pair classification and constructive risk-price results. Appendix B contains the finite-experiment, finite-alternative positive-weight class and the loss-dependent likelihood-order obstruction. Appendix L contains the finite-menu, finite-alternative lexicographic theorem on general observation spaces.

## Relation to the closest established results

| Established result | Its scope | The distinction addressed here |
| --- | --- | --- |
| Chugg, Lardy, Ramdas and Grünwald, DOI 10.1016/j.ijar.2026.109634, §§5.3 and 6 | Randomized post-hoc admissibility and the question of composite classifications. | Simultaneous composite-null, composite-alternative, arbitrary-menu power comparisons; exact limitations of finite representations. |
| Koning, arXiv:2409.05654v10, §6 | General utility optimization, effective nulls and composite Neyman–Pearson forms. | Every Pareto-admissible baseline, including those without a covering ordinary scalar or lexicographic representation; operational approximation defects. |
| Larsson, Ramdas and Ruf, Annals of Statistics 53 (2025), DOI 10.1214/24-AOS2487 | Numeraire and generalized reverse information projection for arbitrary composite nulls and a point alternative; additional scalar utilities. | A full alternative/loss power order, with a dominated-model assumption stated explicitly. No claim of greater generality in domination or of inventing effective nulls. |
| Grünwald, de Heide and Koolen, JRSS B 86 (2024), DOI 10.1093/jrsssb/qkae011 | Growth-optimal safe testing for composite hypotheses and substantive statistical examples. | Componentwise power admissibility rather than a worst-case logarithmic objective. |
| Zhang, Ramdas and Wang, Annals of Statistics 52 (2024), DOI 10.1214/24-AOS2434 | Powerful composite p/e-values, simultaneous transport and infinite-family separation criteria. | Classification and improvement of every safe power vector rather than existence of a powerful e-variable. |
| Duanmu and Roy, Annals of Statistics 49 (2021), DOI 10.1214/20-AOS2026; Duanmu, Roy and Schrittesser, arXiv:2112.14257 | Generalized and nonstandard Bayes characterizations of admissibility. | Explicit ordinary finite certificates for this risk geometry, and a covering-lexicographic impossibility with sharp quantitative obstructions. The target in Part I is still Bayes under a degenerate anchor prior. |
| Halpern, arXiv:cs/0306106v2, Example 4.10 and Proposition A.9 | In infinite state spaces, some nonstandard expected-utility preferences have no representation by any ordinal-indexed ordinary lexicographic probability system. | A single admissible post-hoc rule in a regular statistical experiment has no covering such certificate; the experiment additionally realizes sharp power-deficit and certificate-mass rates. The general qualitative failure of lexicographic representations is prior work. |
| Duanmu, Roy and Schrittesser, arXiv:2112.14257v1, Definition 4.2 and Theorem 4.5 | Stein's target-mass-normalized approximate Bayes regret condition, with necessity under the stated compactness/minimax hypotheses. | The candidate increment is quantitative minimal certificate mass in the specified statistical models. Approximate-certificate existence is classical. |
| Engau, DOI 10.1287/moor.2016.0796, especially Example 5 | Infinite-criterion proper-efficiency failures and a fixed gain with compensating losses arbitrarily small. | The controlled compact statistical realization and all-competitor sharp rates; qualitative unbounded tradeoffs are already known. |
| Basu, Martin and Ryan, DOI 10.1287/moor.2014.0665, author manuscript Theorem 4.3 | Asymptotic finite-support dual sequences for semi-infinite linear programs with finite-dimensional primal variables. | The full cap-power order on an arbitrary dominated observation model; the idea of a limiting finite dual sequence is inherited. |
| Sion, DOI 10.2140/pjm.1958.8.171; Dolgopolik, DOI 10.1080/02331934.2015.1122005, Proposition 3.4 | General minimax exchange and least exact-penalty ratios on general topological spaces. | An operational finite-support statistical certificate interpretation, with endpoint and approximation details. The ratio geometry itself is not a new principle. |
| Audibert and Tsybakov, DOI 10.1214/009053606000001217, Lemma 6.1; Tong, JMLR 14 (2013), Proposition 1 | Margin control of disagreement and excess risk, including a direct Neyman–Pearson classification setting. | Exact attained two-sided frontiers and certificate-mass constants. The underlying margin power law is inherited. |

The cited general complete-class results are not contradicted. Ordinary Bayes optimality under a prior with missing coordinates, covering ordinary lexicographic optimality, generalized Bayes optimality, and an asymptotically complete certificate are distinct statements. The general difference between nonstandard and ordinal lexicographic probabilities is already present in Halpern's work. Cheng and Boergers' Example 2, discussed by Kambhampati (arXiv:2604.06105v2), also exhibits an admissible endpoint with no fully supported ordinary Bayes prior; its two-state example admits a covering two-stage lexicographic selection. The novelty claim is limited to the precise proved statements and the inspected primary sources. The finite convex duality and averaging machinery are classical.

## Reproducibility and exact verification

The general statements are proved analytically. The accompanying code checks finite identities and rational optimization certificates. The finite-menu compressor is compared with an independent piecewise-cap comparator on 12,000 seeded rational candidate pairs across six menu types, including unbounded intervals. Five linear programs have rational primal and dual witnesses with exact equality; floating-point optimization is used only to discover a candidate face before exact rational verification. Their exact improvement values are 1/4, 0, 0, 0, and 1/6.

For the infinite experiment, 125 exact aggregated-tail models test five epsilon profiles and N=0,...,24. All 15,725 rational assertions hold. The aggregate tail retains its original probability; it is not a renormalized finite approximation. These checks verify likelihood bounds, separation, explicit gains and deficits, telescoping remainders and finite dual residuals. They do not replace the infinite-dimensional, ordinal or all-g proofs. The scripts and machine-readable results record their own SHA-256 bindings.

## Scope and limitations

All claims distinguish the original null family from an augmented family containing a declared countable-mixture anchor. Finite support in the augmented family does not mean finite support in the original nulls. For unbounded menus, null-polar regions may have infinite envelope, but the actual decision at each finite loss is a measurable [0,1]-valued function. A measurable envelope is always required. Arbitrary menus without an encoded endpoint/intersection oracle do not come with an algorithmic input model. General continuous models still require integration of finitely many pointwise functions; finite certificates do not imply finite observation spaces. No uniform convergence speed or bounded certificate mass follows from the regularity assumptions alone.

Part R does not provide a classification of arbitrary nondominated model families or a universal numerical integration routine. Part U treats the specified atomic-contamination family. The different assumptions of the finite-observation and infinite-family theorems are stated throughout.

---

# Part C. Composite nulls and full-menu finite certificates

## Full-menu admissibility under composite nulls: finite certificates without a least-favourable law

### 1. Scope of the proposed increment

Appendix A treats one null and one alternative with an arbitrary loss menu. Appendix L treats one null, finitely many alternatives, and a finite menu, using finite-dimensional lexicographic supporting faces. This part treats arbitrary dominated null and alternative families and arbitrary menus, including unbounded menus. It gives necessary and sufficient sequences of explicit finite certificates for the **whole Pareto power order**, and an admissible dominating procedure on the original observation space.

For an unbounded menu, the theorem explicitly assumes a null probability \(P_0\) dominating all nulls and alternatives. This common risk anchor is not an implicit consequence of finitely many null constraints. A countable-mixture version separately records the precise support of its certificates. A bounded menu needs only a common dominating measure.

The proposed increment is not a generalized Neyman–Pearson lemma, a utility-dependent effective null, or the admissibility of one scalar utility maximizer. Those have substantial prior literature. The object classified here is every Pareto-admissible family, including families unsupported by a single strictly positive scalarization. Each certificate retains a fixed positive weight on every included power coordinate; auxiliary multipliers impose domination of the candidate. No least-favourable law, dual attainment in the unrelaxed problem, or finite termination is assumed.

### 2. Model and countable reduction

Let \((\Omega,\mathcal F)\) be a standard Borel measurable space, and let \(\mathcal P,\mathcal Q\) be nonempty families of probability measures. Initially assume

\[
P_0\in\mathcal P,\qquad P\ll P_0\ (P\in\mathcal P),\qquad
Q\ll P_0\ (Q\in\mathcal Q).                                  \tag{2.1}
\]

Write \(\mu=P_0\). Let \(\mathcal L\subset(0,\infty)\) be nonempty and \(M=\sup\mathcal L\in(0,\infty]\). The original nontrivial regime \(M>1\) is permitted. Define

\[
c_\ell(z)=\min(z/\ell,1),\qquad
\mathcal E=\{E:\Omega\to[0,M]\text{ measurable}:
       \mathbb E_P E\le1\ \text{for every }P\in\mathcal P\}.    \tag{2.2}
\]

When \(M=\infty\), every \(E\in\mathcal E\) is finite \(\mu\)-almost surely because \(P_0\in\mathcal P\). Functions are identified \(\mu\)-almost surely. The canonical randomized test at loss \(\ell\) is \(\delta_\ell^E=c_\ell(E)\), with power

\[
b_{Q,\ell}(E)=\mathbb E_Q c_\ell(E).                         \tag{2.3}
\]

A safe \(F\) dominates \(E\) when all these powers weakly increase; it strictly dominates when at least one increases strictly. Admissibility means absence of a strict dominator.

Separability of \(L^1(\mu)\) supplies a total-variation dense sequence \((P_r)_{r\ge1}\subset\mathcal P\), chosen with \(P_1=P_0\), and a total-variation dense sequence in \(\mathcal Q\). Choose a sequence dense in \(\mathcal L\) in its relative Euclidean topology, and enumerate the Cartesian product of the latter two sequences as

\[
(Q_i,\ell_i),\qquad i\ge1.                                  \tag{2.4}
\]

Repeat elements when necessary so the sequences are infinite. Write

\[
p_r=dP_r/d\mu,\qquad q_i=dQ_i/d\mu,\qquad
b_i(F)=\int q_i c_{\ell_i}(F)\,d\mu,\qquad a_i=2^{-i},
\]
\[
W(F)=\sum_{i\ge1}a_i b_i(F),\qquad
W_n(F)=\sum_{i=1}^n a_i b_i(F).                              \tag{2.5}
\]

Thus \(0\le W-W_n\le2^{-n}\) uniformly over nonnegative measurable \(F\).

#### Lemma 2.1 — Countable lists preserve safety and the full power order

For nonnegative measurable \(F\), safety is equivalent to

\[
\int p_r F\,d\mu\le1\qquad(r\ge1).                           \tag{2.6}
\]

For nonnegative measurable \(E,F\), the inequalities \(b_i(F)\ge b_i(E)\) for all \(i\) are equivalent to domination over the original product \(\mathcal Q\times\mathcal L\). A strict improvement at an original pair is detected at an enumerated pair. Under domination,

\[
F\text{ strictly dominates }E
\quad\Longleftrightarrow\quad W(F)>W(E).                     \tag{2.7}
\]

**Proof.** Given an original null density \(p\), choose listed densities converging to \(p\) in \(L^1(\mu)\), then a subsequence converging almost surely. Fatou gives

\[
\int pF\,d\mu\le\liminf_k\int p_{r_k}F\,d\mu\le1.
\]

This argument, rather than continuity of unbounded expectations, is essential when \(F\) is unbounded. For powers, uniformly in \(F\),

\[
|b_{Q,\ell}(F)-b_{Q',\ell}(F)|
\le\|dQ/d\mu-dQ'/d\mu\|_1,
\]

and uniformly in \(z\ge0\),

\[
|c_\ell(z)-c_{\ell'}(z)|\le
\frac{|\ell-\ell'|}{\max(\ell,\ell')}.
\]

These inequalities preserve weak and strict comparisons under the chosen dense product. Strict positivity of all \(a_i\) proves (2.7). \(\square\)

### 3. The domination defect and an admissible majorant

For \(E\in\mathcal E\), set

\[
\mathcal A(E)=\{F\in\mathcal E:b_i(F)\ge b_i(E)\ (i\ge1)\},
\qquad
\Delta(E)=\sup_{F\in\mathcal A(E)}[W(F)-W(E)].                \tag{3.1}
\]

Any fixed positive summable sequence can replace the \(a_i\); its values affect the defect but not whether the defect is zero.

#### Theorem 3.1 — Attainment and a complete dominating class on the original space

The supremum in (3.1) is attained. Every maximizing \(F^\star\in\mathcal A(E)\) is admissible. In particular every safe canonical family has an admissible family dominating it, and

\[
E\text{ is admissible}\quad\Longleftrightarrow\quad\Delta(E)=0.
                                                                  \tag{3.2}
\]

**Proof.** Choose \(F_k\in\mathcal A(E)\) with \(W(F_k)\to W(E)+\Delta(E)\). The anchor gives \(\sup_k\int F_k\,d\mu\le1\). The Komlós subsequence theorem supplies a subsequence whose Cesàro averages \(H_m\) converge \(\mu\)-almost surely to a finite nonnegative \(F^\star\in L^1(\mu)\). If \(M<\infty\), the bound \(F^\star\le M\) is preserved. For every original null, absolute continuity and Fatou give

\[
\mathbb E_PF^\star\le\liminf_m\mathbb E_PH_m\le1.
\]

Cap concavity gives \(b_i(H_m)\ge b_i(E)\); bounded convergence under \(Q_i\) gives \(b_i(F^\star)\ge b_i(E)\). Also

\[
W(H_m)\ge \frac1m\sum_{j=1}^m W(F_{k_j}).
\]

Bounded convergence of each cap and the uniform tail bound in (2.5) imply \(W(H_m)\to W(F^\star)\). Thus \(F^\star\) attains (3.1). A strict dominator of \(F^\star\) would still lie in \(\mathcal A(E)\) and have greater \(W\), contradicting maximality. Equation (3.2) follows from Lemma 2.1. All averages and limits are ordinary measurable functions on the original observation space; no additional sample or atomlessness is needed. \(\square\)

### 4. Finite problems and finite certificates

Define

\[
B_n=\max_{1\le i\le n}\ell_i,\qquad K_n=\{0,\ell_1,\ldots,\ell_n\},
\]
\[
\mathcal F_n(E)=\left\{F\in L^\infty(\mu):
\begin{array}{l}
0\le F\le B_n,\\
\int p_rF\,d\mu\le1\quad(1\le r\le n),\\
b_i(F)\ge b_i(E)\quad(1\le i\le n)
\end{array}\right\},
\qquad
V_n(E)=\max_{F\in\mathcal F_n(E)}W_n(F).                     \tag{4.1}
\]

These problems still permit arbitrary observation spaces. “Finite” refers to the numbers of null constraints, power constraints, and pointwise knots; it does not assert a finite observation partition or automatic numerical integration.

For nonnegative finite vectors \(\lambda=(\lambda_1,\ldots,\lambda_n)\) and \(\nu=(\nu_1,\ldots,\nu_n)\), put

\[
Z_\lambda(x)=\sum_{r=1}^n\lambda_rp_r(x),\qquad
U_\nu(x,z)=\sum_{i=1}^n(a_i+\nu_i)q_i(x)c_{\ell_i}(z),
\]
\[
\begin{split}
D_n(\lambda,\nu;E)
={}&\sum_{r=1}^n\lambda_r
 +\int\max_{z\in K_n}\{U_\nu(x,z)-Z_\lambda(x)z\}\,d\mu(x)\\
 &-\sum_{i=1}^n(a_i+\nu_i)b_i(E),
\end{split}                                                      \tag{4.2}
\]
\[
d_n(E)=\inf_{\lambda,\nu\ge0}D_n(\lambda,\nu;E).              \tag{4.3}
\]

The price \(Z_\lambda\) is an unnormalized finite nonnegative combination of listed null densities. The utility coefficients retain fixed positive weights \(a_i\); the \(\nu_i\) may depend on the candidate and on \(n\).

#### Lemma 4.1 — Finite primal attainment and pointwise maximization

The maximum in (4.1) exists. The maximum in (4.2) equals the pointwise supremum over all \(z\ge0\); it is measurable and integrable. The supremum of the corresponding integral over measurable \(F\in[0,B_n]\) equals the integral of the pointwise maximum.

**Proof.** The interval \(\{0\le F\le B_n\}\) is weak-star compact in \(L^\infty(\mu)\). Risk functionals are weak-star continuous. For a fixed \(i\),

\[
b_i(F)=\inf_{\substack{0\le h\le1\\h\text{ measurable}}}
 \int q_i\left(hF/\ell_i+1-h\right)d\mu.                     \tag{4.4}
\]

The terms on the right are weak-star continuous affine functions; equality follows by taking \(h=1_{\{F\le\ell_i\}}\). Thus \(b_i\) is weak-star upper semicontinuous and concave. The feasible set is compact and convex, and \(W_n\) is upper semicontinuous. It is nonempty since \(E\wedge B_n\) preserves every first-\(n\) power and reduces every risk.

For each \(x\), \(U_\nu(x,z)-Z_\lambda(x)z\) is piecewise linear on \([0,B_n]\), with knots in \(K_n\), and nonincreasing after \(B_n\). Its maximum therefore occurs in \(K_n\). The least indexed maximizing knot is a measurable choice. Moreover

\[
0\le\max_{z\in K_n}\{U_\nu(x,z)-Z_\lambda(x)z\}
\le\sum_{i=1}^n(a_i+\nu_i)q_i(x),
\]

which is integrable. The measurable maximizing choice proves the assertion about integrating the maximum. \(\square\)

#### Lemma 4.2 — Nonnegative regret decomposition and quantitative bounds

For every \(\lambda,\nu\ge0\),

\[
\begin{split}
D_n(\lambda,\nu;E)
={}&\sum_{r=1}^n\lambda_r(1-\mathbb E_{P_r}E)\\
 &+\int\left[
 \max_{z\in K_n}\{U_\nu(x,z)-Z_\lambda(x)z\}
 -U_\nu(x,E(x))+Z_\lambda(x)E(x)\right]d\mu.
\end{split}                                                      \tag{4.5}
\]

Both terms are nonnegative. If \(F\) obeys the first \(n\) null constraints and \(b_i(F)\ge b_i(E)\) for \(i\le n\), then

\[
W_n(F)-W_n(E)\le D_n(\lambda,\nu;E).                         \tag{4.6}
\]

In particular

\[
0\le\Delta(E)\le D_n(\lambda,\nu;E)+2^{-n},                 \tag{4.7}
\]

and every full dominator \(F\) satisfies, for \(j\le n\),

\[
0\le b_j(F)-b_j(E)\le D_n(\lambda,\nu;E)/a_j.                \tag{4.8}
\]

**Proof.** Add and subtract the utility and price integrals at \(E\) in (4.2) to obtain (4.5). Every expression is finite because \(E\) has risk at most one under the selected nulls and the utility is bounded by an integrable finite combination of densities. Pointwise regret is nonnegative even where \(E>B_n\), by Lemma 4.1. For a competitor \(F\), pointwise maximality and its selected null constraints give

\[
\sum_{i=1}^n(a_i+\nu_i)[b_i(F)-b_i(E)]\le D_n(\lambda,\nu;E).
\]

Dropping nonnegative terms gives (4.6) and (4.8). A full dominator's objective tail improvement is at most \(\sum_{i>n}a_i=2^{-n}\). Taking the maximum in Theorem 3.1 gives (4.7). \(\square\)

#### Theorem 4.3 — Exact finite dual values without an attainment assumption

For every \(n\ge1\),

\[
d_n(E)=V_n(E)-W_n(E).                                      \tag{4.9}
\]

The infimum defining \(d_n\) need not be attained. No dual attainment is used below.

**Proof.** Lemma 4.2 gives weak duality and hence \(d_n\ge V_n-W_n(E)\).

For \(0<\varepsilon<1\), retain the same box and risks but relax every power constraint to \(b_i(F)\ge b_i(E)-\varepsilon\). Let \(V_{n,\varepsilon}\) be the attained maximum. The point

\[
F_0=(1-\varepsilon/2)(E\wedge B_n)
\]

strictly satisfies every finite constraint:

\[
\mathbb E_{P_r}F_0\le1-\varepsilon/2<1,
\qquad
b_i(F_0)\ge(1-\varepsilon/2)b_i(E)
\ge b_i(E)-\varepsilon/2>b_i(E)-\varepsilon.
\]

The power inequality uses cap concavity and \(c_\ell(0)=0\). Finite-dimensional separation consequently gives nonnegative multipliers for the relaxed problem. More explicitly, consider the set of vectors \((u,v,t)\) for which some \(F\in[0,B_n]\) satisfies

\[
u_r\le1-\mathbb E_{P_r}F,\qquad
v_i\le b_i(F)-b_i(E)+\varepsilon,\qquad
t\le W_n(F).
\]

This is closed, convex and downward closed: closedness follows from weak-star compactness and upper semicontinuity. The point \((0,0,V_{n,\varepsilon})\) belongs to its boundary. A supporting normal has nonnegative coordinates. Its coefficient on \(t\) is strictly positive, since otherwise the strictly feasible \(F_0\) would contradict the supporting inequality. Normalize that coefficient to one. The resulting nonnegative multipliers \(\lambda,\nu\) give

\[
\begin{split}
V_{n,\varepsilon}
={}&\sum_r\lambda_r-\sum_i\nu_i b_i(E)
 +\varepsilon\sum_i\nu_i\\
 &+\int\max_{z\in K_n}\{U_\nu(x,z)-Z_\lambda(x)z\}\,d\mu.
\end{split}
\]

Here Lemma 4.1 justifies moving the supremum inside the integral. It follows that

\[
D_n(\lambda,\nu;E)
=V_{n,\varepsilon}-W_n(E)-\varepsilon\sum_i\nu_i
\le V_{n,\varepsilon}-W_n(E).                              \tag{4.10}
\]

Compactness implies \(V_{n,\varepsilon}\downarrow V_n\) as \(\varepsilon\downarrow0\): cluster points of relaxed maximizers satisfy every unrelaxed constraint, and upper semicontinuity bounds the limiting value by \(V_n\). Taking the infimum in (4.10) and then the decreasing limit proves the reverse inequality in (4.9). In particular the argument does **not** require controlling \(\varepsilon\sum_i\nu_i\); its sign is enough. \(\square\)

### 5. The full-menu finite-certificate complete class

#### Theorem 5.1 — Convergence and necessary and sufficient certificates

Under (2.1), every \(E\in\mathcal E\) satisfies

\[
V_n(E)\longrightarrow W(E)+\Delta(E),\qquad
d_n(E)\longrightarrow\Delta(E).                            \tag{5.1}
\]

The following statements are equivalent:

1. \(E\) is admissible for the original \(\mathcal P,\mathcal Q,\mathcal L\).
2. \(\Delta(E)=0\).
3. \(d_n(E)\to0\).
4. There exist finite nonnegative vectors \(\lambda^{(n)},\nu^{(n)}\) such that \(D_n(\lambda^{(n)},\nu^{(n)};E)\to0\).

Every finite certificate gives the rigorous full-menu error bound (4.7). Neither \(d_n\) nor \(V_n\) is asserted to be monotone. No universal convergence rate is asserted.

**Proof.** Let \(F^\star\) be the maximizer from Theorem 3.1. For each \(n\), \(F^\star\wedge B_n\in\mathcal F_n(E)\), with its first \(n\) powers unchanged. Therefore

\[
V_n(E)\ge W_n(F^\star)\longrightarrow W(F^\star).            \tag{5.2}
\]

For the opposite bound, choose increasing \(n_k\to\infty\) such that \(V_{n_k}\to v:=\limsup_nV_n\), and optimizers \(F_k\in\mathcal F_{n_k}(E)\). Because \(P_1=P_0=\mu\) is constrained in **every** finite problem,

\[
\int F_k\,d\mu\le1\qquad\text{for every }k.                  \tag{5.3}
\]

Komlós provides a subsequence, relabeled \(F_k\), whose Cesàro averages \(H_m\) converge almost surely to a finite nonnegative \(F\).

Fix a null index \(r\). Every sufficiently late \(F_k\) satisfies \(\mathbb E_{P_r}F_k\le1\). Each of the finitely many earlier terms has finite \(P_r\)-expectation because it is individually bounded by \(B_{n_k}<\infty\). Thus \(\limsup_m\mathbb E_{P_r}H_m\le1\), and Fatou yields \(\mathbb E_{P_r}F\le1\). Lemma 2.1 extends this to every original null. When \(M<\infty\), the bound \(F\le M\) is preserved.

Fix a power index \(i\). Every sufficiently late \(F_k\) has \(b_i(F_k)\ge b_i(E)\). Concavity and bounded convergence give

\[
b_i(F)=\lim_m b_i(H_m)
\ge\liminf_m\frac1m\sum_{k=1}^m b_i(F_k)\ge b_i(E).
\]

Hence \(F\in\mathcal A(E)\). Since

\[
V_{n_k}\le W(F_k)\le V_{n_k}+2^{-n_k},
\]

we have \(W(F_k)\to v\). Concavity and bounded convergence with the uniform objective tail bound imply

\[
W(F)=\lim_m W(H_m)
\ge\lim_m\frac1m\sum_{k=1}^m W(F_k)=v.
\]

Consequently \(v\le W(F^\star)\). Together with (5.2) this proves convergence of \(V_n\). Equation (4.9) and \(W_n(E)\to W(E)\) prove convergence of \(d_n\).

Theorem 3.1 proves the first three equivalences. If \(d_n\to0\), choose finite multipliers with \(D_n\le d_n+1/n\). Conversely any sequence in item 4 satisfies \(0\le d_n\le D_n\to0\). \(\square\)

#### Interpretation and implementation limits

Each dual expression uses finitely many listed nulls, finitely many alternative/loss pairs, and a known finite knot set. It gives a sufficient certificate with a known objective-tail error; completeness says certificates approach zero for every admissible baseline. This does not assert finite exact certificates, an integration oracle for arbitrary models, a least-favourable null, or a uniform finite accuracy schedule for arbitrary enumerations.

The admissible majorant is obtained by optimization and averaging on the original space. Relaxed finite problems have dual multipliers and measurable maximizing knot selectors. An unrelaxed finite problem need not have a dual minimizer; the infinite problem need not be represented by one utility or one price exposing its entire Pareto face.

### 6. Arbitrary randomized families

Let \((\delta_\ell)_{\ell\in\mathcal L}\) be measurable functions with values in \([0,1]\), whose envelope

\[
E(x)=\sup_{\ell\in\mathcal L}\ell\delta_\ell(x)
\]

is measurable and safe for every null. Measurability of the uncountable supremum is an explicit hypothesis. Since \(E\le M\), it belongs to \(\mathcal E\). For every fixed \(\ell\), \(\delta_\ell\le c_\ell(E)\).

#### Corollary 6.1 — Complete class for the original family formulation

The family \((\delta_\ell)\) is admissible if and only if

\[
\mathbb E_Q\delta_\ell=\mathbb E_Qc_\ell(E)
\quad\text{for every }(Q,\ell)\in\mathcal Q\times\mathcal L,   \tag{6.1}
\]

and \(E\) satisfies the equivalent finite-certificate conditions of Theorem 5.1.

If \(\mathcal Q\) contains \(Q_0\sim\mu\), condition (6.1) is equivalent to \(\delta_\ell=c_\ell(E)\), \(\mu\)-almost surely, for every fixed \(\ell\). The exceptional null set may depend on \(\ell\).

**Proof.** The canonical family weakly improves the original family, and its envelope is \(E\), since \(\sup_{\ell\in\mathcal L}\ell c_\ell(E)=E\) for \(0\le E\le M\). It is therefore safe. Failure of (6.1) gives a strict improvement. When (6.1) holds the power vectors coincide, so their admissibility is identical. Canonicalizing any competitor only increases its powers; thus checking canonical competitors is enough. Theorem 5.1 applies. The last assertion follows from the nonnegative difference \(c_\ell(E)-\delta_\ell\) and equivalence of \(Q_0,\mu\). \(\square\)

### 7. The risk anchor: extensions and its precise limitation

#### Corollary 7.1 — Countable-mixture anchor

Suppose there are original nulls \(P^{(k)}\) and positive weights \(\theta_k\) summing to one such that

\[
P_0=\sum_{k\ge1}\theta_kP^{(k)}
\]

dominates every original null and alternative. Adding \(P_0\) to the null family does not change safety, since Tonelli gives

\[
\mathbb E_{P_0}E=\sum_{k\ge1}\theta_k\mathbb E_{P^{(k)}}E\le1.
\]

Theorems 3.1–5.1 apply to this unchanged problem. A finite certificate may then involve the one explicitly stated countable-mixture anchor and finitely many original nulls. Such a certificate must **not** be called finitely supported in the original null family unless the anchor itself has finite support.

#### Corollary 7.2 — Bounded menus need only common domination

If \(M<\infty\), replace (2.1) by a probability \(\mu\) dominating all nulls and alternatives, without requiring \(\mu\in\mathcal P\). The same conclusions hold without an anchor constraint. The finite primal may retain \(B_n\) or use the bound \(M\).

**Proof.** Countable reduction and the finite dual argument are unchanged. For Theorem 3.1, the feasible set is a weak-star compact subset of \(\{0\le F\le M\}\); cap superlevel constraints are weak-star closed. The uniform limit \(W\) of the upper semicontinuous concave functions \(W_n\) is upper semicontinuous, so its maximum exists. For Theorem 5.1, all finite optimizers lie in the same weak-star compact interval. A cluster point along a subsequence attaining the limsup satisfies every fixed constraint, and upper semicontinuity of \(W\) gives the required upper bound. Separability of \(L^1(\mu)\) makes the bounded weak-star compact interval metrizable, so subsequences suffice. \(\square\)

#### A missing anchor cannot be inferred from finite selected risks

Forming \(\mu=\sum_r2^{-r}P_r\) while constraining only \(P_1,\ldots,P_n\) does not bound \(\int F_n\,d\mu\): the tail null risks are unconstrained. On \(\mathbb N\), let \(P_r=\delta_r\), \(\mu(\{r\})=2^{-r}\), and \(F_n=2^{2n}1_{\{n+1\}}\). Every selected risk is zero, but

\[
\int F_n\,d\mu=2^{n-1}\longrightarrow\infty.
\]

Each \(F_n\) is individually bounded. This does not give the common Komlós bound (5.3). The common risk anchor or bounded menu supplies the actual compactness used in this note.

#### Corollary 7.3 — General dominated families, with an explicit mixture anchor and null-polar saturation

Suppose only that all original nulls and alternatives are dominated by a common probability \(\rho\) on the standard Borel space. Choose a total-variation dense original-null sequence \((\widehat P_r)\), and set

\[
P_\star=\sum_{r\ge1}2^{-r}\widehat P_r,\qquad
A=\{dP_\star/d\rho>0\}.                                    \tag{7.1}
\]

Then every original null is concentrated on \(A\) and is dominated by \(P_\star\). The complement \(A^c\) is a null-polar set: every null gives it probability zero.

Allow the safe envelope to be extended-valued on a null-polar set, with \(c_\ell(\infty)=1\). For \(M=\infty\), setting the envelope equal to infinity on \(A^c\) means the ordinary randomized family \(\delta_\ell=1\) there for every finite loss; it is not an infinite-valued test. For \(M<\infty\), use envelope \(M\) there.

The full classification is:

1. Every admissible family has \(\delta_\ell=1\), \(Q\)-almost surely on \(A^c\), for every fixed original \(Q,\ell\).
2. After saturation on \(A^c\), admissibility is exactly the admissibility problem on \(A\), with anchor \(P_\star\), original nulls restricted to \(A\), and the alternative subprobabilities \(Q|_A\).
3. On \(A\), Theorems 3.1–5.1 and Corollary 6.1 hold verbatim with \(q_i=d(Q_i|_A)/dP_\star\). A finite certificate contains the explicitly stated countable-mixture anchor \(P_\star\) and finitely many original nulls. It is not generally finitely supported among the original nulls.
4. Every safe family has an admissible dominating family on the original observation space. The construction saturates the null-polar part, then applies Theorem 3.1 on \(A\).

For a polar-saturated canonical baseline, the full-model defect \(\Delta\), defined using its original alternative/loss coordinates, equals the defect on \(A\) using the restricted subprobability coordinates. Hence (4.7) remains the same quantitative full-model bound.

**Proof.** Every listed \(\widehat P_r\) is dominated by \(P_\star\). If an original \(P\) is approximated by listed nulls in total variation, any \(P_\star\)-null set has \(P\)-probability zero by this approximation. Thus every original \(P\ll P_\star\), and all nulls give \(A^c\) mass zero. On \(A\), positivity of \(dP_\star/d\rho\) implies \(Q|_A\ll P_\star\) for every original alternative. The anchor inequality is redundant by Tonelli, as in Corollary 7.1.

Replacing every \(\delta_\ell\) by 1 on \(A^c\) costs no null risk and weakly improves every power. If some \((Q,\ell)\) sees a positive deficit there, this is a strict improvement, establishing item 1. One may also saturate every proposed competitor. After saturation, each power is

\[
\mathbb E_Q\delta_\ell
  =Q(A^c)+\int_A\delta_\ell\,dQ.                             \tag{7.2}
\]

The first term is fixed, so all comparisons, strict comparisons, and objective differences reduce to \(A\). The original null constraints are unchanged.

All preceding arguments remain valid for subprobability alternatives: they require only \(q_i\ge0\), integrability, and \(\int q_i\,dP_\star\le1\). These give the same power bounds, Slater inequalities, dominated convergence, and uniform objective-tail estimate. Zero subprobabilities produce identically zero coordinates and cause no problem. A dense original alternative list in \(L^1(\rho)\) remains dense after restriction, because its \(L^1(P_\star)\) density distance on \(A\) is at most its original \(L^1(\rho)\) distance. Thus countable reduction also survives. Apply the preceding theorems on \(A\) and extend the resulting family by 1 on \(A^c\). The constants in (7.2) cancel in the defect, proving its equality and the claimed bound. \(\square\)

**Finiteness convention matters.** If \(M=\infty\), if some \(Q(A^c)>0\), and if one artificially requires envelopes to be finite \(\rho\)-almost surely, then no admissible family exists in that restricted class. Indeed any such envelope can be increased on \(A^c\) without null cost; finiteness and an unbounded loss menu ensure a strict power gain at some finite loss on a positive-\(Q\) subset. The extended-envelope convention is needed for the original randomized families that reject at every finite loss on this null-polar region. No enlarged randomization space is needed.

### 8. Two-state obstruction: every literal null mixture misses an admissible test

This example concerns exact certificates using literal null mixtures. It does not contradict effective nulls in a suitable closure, which prior dual theories allow.

Let \(\Omega=\{0,1\}\), \(\mathcal L=\{2\}\), and

\[
Q=(3/4,1/4),\qquad
P_r=\left(\frac12-\frac1{4r},\frac12+\frac1{4r}\right),\quad r\ge1.
\]

Set \(\mathcal P=\{P_r:r\ge1\}\), use the legitimate anchor \(\mu=P_1=(1/4,3/4)\), and take \(E=(2,0)\). Its power is \(b(E)=3/4\), while every original null has strictly slack risk:

\[
\mathbb E_{P_r}E=1-\frac1{2r}<1.                            \tag{8.1}
\]

Nevertheless \(E\) is the unique composite-null power maximizer. A safe canonical \(F=(f_0,f_1)\in[0,2]^2\) satisfies \(f_0+f_1\le2\), by taking \(r\to\infty\) in its risks. Consequently

\[
b(F)=\frac38f_0+\frac18f_1
     =\frac18(f_0+f_1)+\frac14f_0\le\frac34,
\]

with equality only at \(F=(2,0)\).

Every finite or countable probability mixture \(P_\pi=\sum_r\pi_rP_r\) satisfies

\[
P_\pi(\{0\})=\frac12-\eta_\pi,\qquad
\eta_\pi=\sum_r\frac{\pi_r}{4r}>0.
\]

The test \(E\) therefore leaves risk slack \(2\eta_\pi\) under that single mixture. Increasing its second coordinate slightly remains \(P_\pi\)-safe and strictly increases power. No literal finite or countable probability mixture makes \(E\) simple-null admissible. The weak limit \(P_\infty=(1/2,1/2)\), absent from the literal family, does expose it.

For a direct check of Theorem 5.1, repeat the unique power pair in the enumeration and put \(s_n=\sum_{i=1}^na_i=1-2^{-n}\). The exact optimizer under the first \(n\) nulls is

\[
F_n=\left(2,\frac{2}{2n+1}\right),
\]

and

\[
d_n(E)=s_n[b(F_n)-b(E)]
      =\frac{1-2^{-n}}{4(2n+1)}>0,\qquad d_n(E)\to0.          \tag{8.2}
\]

Indeed \(Q(0)/P_n(0)>Q(1)/P_n(1)\), so the \(P_n\)-constrained linear objective fills the first coordinate to 2 and uses remaining risk at the second. Since \(F_n(0)\ge F_n(1)\), its risks increase with \(r\); hence all earlier constraints also hold.

An exact finite dual optimizer for this example is

\[
\nu_i=0,\qquad\lambda_r=0\ (r< n),\qquad
\lambda_n=\frac{s_n n}{2(2n+1)}.                            \tag{8.3}
\]

Relative to \(\mu=P_1\), the pointwise regret in (4.5) vanishes: the knot 2 maximizes the priced utility at state 0, and the priced utility is constant on \([0,2]\) at state 1. The budget-slack term equals (8.2).

No finite certificate (4.2) has value zero here. Any positive \(\lambda_r\) makes the slack term strictly positive by (8.1). If all \(\lambda_r=0\), positive base weights create positive regret at state 1, where \(E=0\) and \(Q\) gives positive mass. Thus exact finite zero certificates can fail even on two observations, although arbitrarily accurate finite certificates exist.

### 9. Exact composite-null validation with two loss slopes

The following example validates the certificate and the original-space tie allocation. It is not offered as a new general theorem.

Take three observations, two nulls, one alternative, and the menu \(\{1,2\}\):

\[
P_1=(1/3,1/2,1/6),\qquad
P_2=(1/2,1/4,1/4),\qquad
Q=(2/9,2/5,17/45).
\]

Let

\[
E=(1/2,1,2).
\]

Both null risks are exactly one. Its two powers are

\[
b_1(E)=8/9,\qquad b_2(E)=19/30.
\]

For \(n=2\), use the ordered power pairs \((Q,1),(Q,2)\), so the base weights are \(a_1=1/2,a_2=1/4\). Choose

\[
\lambda_1=\lambda_2=2/5,\qquad
\nu_1=1/2,\quad\nu_2=3/4.
\]

Then \(a_1+\nu_1=a_2+\nu_2=1\). In mass rather than density notation, the price masses are

\[
(\lambda_1P_1+\lambda_2P_2)(\{j\})
=(1/3,3/10,1/6).
\]

The pointwise utility mass at state \(j\) is \(Q_j[c_1(z)+c_2(z)]\). Its slope is \(3Q_j/2\) for \(0< z<1\) and \(Q_j/2\) for \(1< z<2\). The exact comparison is:

| State | Utility slope on \((0,1)\) | Utility slope on \((1,2)\) | Price mass | Maximizing interval or point |
| --- | ---: | ---: | ---: | --- |
| 0 | \(1/3\) | \(1/9\) | \(1/3\) | \([0,1]\) |
| 1 | \(3/5\) | \(1/5\) | \(3/10\) | \(\{1\}\) |
| 2 | \(17/30\) | \(17/90\) | \(1/6\) | \(\{2\}\) |

Thus \(E\) maximizes the priced utility pointwise, including its interior tie value \(E(0)=1/2\). Both slack and regret terms in (4.5) vanish, so

\[
D_2(\lambda,\nu;E)=0.
\]

Since this finite menu and alternative family contain only these two power coordinates, (4.6) immediately proves admissibility. A fully explicit computation of (4.2) gives pointwise maximum masses \(0,3/10,19/45\), and

\[
D_2=\frac45+\frac3{10}+\frac{19}{45}
       -\left(\frac89+\frac{19}{30}\right)=0.
\]

In fact \(E\) uniquely maximizes \(b_1+b_2\) over the composite-safe set. Equality in the dual bound forces state 1 to equal 1 and state 2 to equal 2. Since both price coefficients are positive, equality also forces both null risks to equal one. Either risk equation then fixes state 0 at \(1/2\). This tie is resolved on the original three-point observation space, without splitting atoms or importing auxiliary observations.

Both null constraints have a substantive role in feasibility and both are active. Neither individual power objective is maximized at \(E\). The constant envelope 1 is safe and improves \(b_1\) from \(8/9\) to 1. For the other objective, take

\[
G=(1/4,7/6,2).
\]

Its risks under \(P_1,P_2\) are respectively \(1,11/12\), and \(b_2(G)-b_2(E)=1/180>0\), while \(b_1\) decreases. The positive two-loss utility, rather than either individual power objective, exposes the efficient tradeoff.

### 10. Prior work and the limits of the novelty claim

| Existing result family | Use in this note | Statement studied here |
| --- | --- | --- |
| Komlós subsequence theorem | Compactness from the explicit common risk anchor. | No novelty claimed for this compactness tool. |
| Finite convex separation and Slater duality | The finite identity (4.9), with a relaxation argument at saturated baseline powers. | No novelty claimed for convex duality itself. |
| Composite Neyman–Pearson and effective-null utility maximization | Scalar utility optimizers and generalized least-favourable objects. | Every full-menu Pareto-admissible baseline characterized by finite null/power defects tending to zero. |
| Earlier single-null finite-menu lexicographic class | A finite power frontier and finitely many priorities. | Arbitrary dominated model classes and arbitrary unbounded menus, without a finite power frontier. |
| Robust cost-efficiency and inverse utility in finance | Close precedent for scalar robust risk minimization and payoff construction. | Scalar robust prices are not the proposed main novelty; baseline-constrained full-power order and finite-certificate convergence are. |

Relevant primary references and comparisons:

1. J. Komlós, “A generalization of a problem of Steinhaus,” *Acta Mathematica Academiae Scientiarum Hungaricae* 18 (1967), 217–229. DOI: <https://doi.org/10.1007/BF02020976>. This is the classical subsequence/Cesàro theorem invoked above.
2. B. Rudloff and I. Karatzas, “Testing composite hypotheses via convex duality,” *Bernoulli* 16 (2010). DOI: <https://doi.org/10.3150/10-BEJ249>. Composite testing duality is a predecessor, not a new ingredient here.
3. N. Koning, arXiv:2409.05654, version 10 (2026). <https://arxiv.org/abs/2409.05654v10>. Section 6, Theorem 3 and its consequences give general utility-dependent effective nulls. This full scope is included in the comparison.
4. C. Bernard and S. Sturm, “Cost-efficiency in Incomplete Markets,” arXiv:2206.12511, version 3 (2026-05-12). <https://arxiv.org/html/2206.12511v3>. Its scalar minimax/maximin cost-efficiency and utility rationalization are close to possible robust-price corollaries.
5. “Cost-efficient payoffs under model ambiguity,” *Finance and Stochastics* (2024). DOI: <https://doi.org/10.1007/s00780-024-00547-z>. Primary article: <https://link.springer.com/article/10.1007/s00780-024-00547-z>.
6. M. Larsson, A. Ramdas and J. Ruf, *The numeraire e-variable and reverse information projection*, Annals of Statistics 53(3) (2025), 1015–1043, DOI <https://doi.org/10.1214/24-AOS2487>; [author version](https://arxiv.org/abs/2402.18810). It establishes the numeraire and log-optimality for arbitrary composite nulls against a point alternative, and also treats power utilities.
7. A. Ram, M. Larsson, J. Ruf and A. Ramdas, *Strong duality for the GROW criterion*, [arXiv:2606.24768v2](https://arxiv.org/abs/2606.24768v2) (2026). It gives minimax log-utility duality for arbitrary null and alternative families with bounded e-variables, and extensions to unbounded e-variables under additional assumptions. These scalar criteria are prior results; this section concerns the whole baseline-constrained cap-power order.

These results concern the explicit dominated model and its common risk anchor. The comparison is limited to the full-menu Pareto order and convergence of finite null/power certificates; scalar optimization and effective-null representations are established prior results.

---

# Part F. Exact finite-observation loss-menu compression

## Exact compression of arbitrary loss menus on a finite experiment

### F1. Model

Let the observation space have n states. Let P_1,...,P_m and Q_1,...,Q_J be strictly positive probability vectors. A canonical envelope e has 0 <= e_i <= M, where L is any nonempty subset of (0,infinity), M=sup L>1 may be infinite, and p_a dot e <=1 for every a. Its power is sum_i q_{ji} min(e_i/l,1). Strict domination means weak improvement at every (j,l), and strict improvement at at least one pair. All statements below are exact, with no finite-grid approximation to L.

Let D=closure({0} union L). For every e_i choose the adjacent D endpoints a_i<=e_i<=b_i, equal to e_i when e_i belongs to D. They exist and are finite, including when L is unbounded. Let S be the distinct positive endpoints and write 0=s_0< s_1<...< s_r. There are at most 2n such positive endpoints. If every e_i=0, take r=0.

For each interval (s_{v-1},s_v) meeting L, choose one point of its intersection with L. If L meets (s_r,infinity), choose one such point as well. Let T consist of S and these representatives. Then |T|<=2r+1<=4n+1. Endpoints in D need not belong to L; all cap functions extend continuously to them.

Define C_j^e(t)=sum_i q_{ji}min(e_i,t). Endpoint-randomize each e_i to a_i,b_i with its unique mean-preserving two-point law. Its j-weighted cap curve Z_j is affine between consecutive points of S, equals C_j^e at every point of D, vanishes at zero, and is constant after s_r. This uses the previously attributed endpoint projection and does not claim that projection itself as new.

### F2. Weak and strict finite witnesses

**Theorem F2.** For every nonnegative candidate f (bounded by M when M is finite), the following statements hold.

1. f weakly dominates e on the entire menu, for all alternatives, if and only if C_j^f(s)>=C_j^e(s) for every j and s in S.
2. Subject to those inequalities, f strictly dominates e somewhere on the menu if and only if at least one inequality C_j^f(t)>=C_j^e(t), j=1,...,J and t in T, is strict.

**Proof.** Necessity of the S comparisons follows from continuity in the loss threshold. For sufficiency fix j. On every finite interval between successive S endpoints, C_j^f is concave and Z_j is affine; endpoint comparisons imply C_j^f>=Z_j throughout the interval. After s_r, Z_j is constant and C_j^f is nondecreasing. At every menu point Z_j=C_j^e. If r=0, the same conclusion follows from nonnegativity.

For the strictness statement, any strict comparison at a positive D endpoint persists at nearby original menu points. Strict comparisons at chosen representatives already concern the menu. Conversely assume equality at all T points. On a finite interval containing a menu representative u, h=C_j^f-Z_j is nonnegative and concave and h(u)=0. For t< u use the chord joining t and the right endpoint; for t>u use the chord joining the left endpoint and t. Nonnegativity and the zero at u force h(t)=0. Thus the whole interval has equality. Intervals with no menu points require no conclusion. On the last interval, equality both at s_r and a selected u>s_r implies

sum_i q_{ji}[min(f_i,u)-min(f_i,s_r)]=0.

Every summand is nonnegative, and each is strictly positive when f_i>s_r and q_{ji}>0. Thus no such mass occurs, C_j^f stays constant beyond s_r, and equality holds at all remaining menu points. The same argument with s_r=0 handles r=0. This proves the theorem. Q positivity is unnecessary for this cap argument itself; it is used below for canonicality. QED.

### F3. Exact linear decision and certificates

All P_a budgets jointly imply f_i<=B_i:=min_a 1/p_{ai}. Impose also f_i<=M if M is finite. Let B_i'=min(B_i,M), with the obvious infinite-M convention. Introduce variables f_i and z_it for every i and t in T. Solve the finite linear program

maximize sum_{j=1}^J sum_{t in T} [sum_i q_{ji} z_it - C_j^e(t)]

subject to 0<=f_i<=B_i', 0<=z_it<=f_i, z_it<=t, sum_i p_ai f_i<=1 for every a, and sum_i q_ji z_is>=C_j^e(s) for every j and s in S.

There are n(1+|T|)=O(n^2) variables and O(n^2+m+Jn) scalar constraints. Writing the coefficients of the null budgets costs mn entries. No bound independent of the input representation of the null or alternative families is asserted.

**Theorem F3.** The optimal objective is nonnegative. It is zero exactly when the canonical envelope e is C-admissible against the stated finite composite hypotheses on the entire arbitrary menu. A positive optimum produces an original-space strict dominator f. Any feasible LP solution at its cap values gives a valid witness, and ordinary primal/dual equality certifies the exact decision.

**Proof.** e with z_it=min(e_i,t) is feasible with zero objective. All objective coefficients of each z_it are positive, so every optimizer uses z_it=min(f_i,t). Every feasible f satisfies the S comparisons because z_is<=min(f_i,s), and hence the full-menu weak comparisons by F2. F2 also says that a strict full-menu improvement occurs exactly when the objective of these canonical cap values is positive. Conversely every safe full-menu dominator supplies such feasible cap values. Compactness gives attainment. QED.

For rational P,Q,e and rational returned menu endpoints/representatives, this is a rational LP with polynomial bit complexity in its explicitly supplied finite input. No computability is asserted for a completely arbitrary menu given without an endpoint/intersection oracle. If the input menu is a union of rational intervals and isolated rational points, the needed queries are elementary. The resulting exact decision depends on at most 4n+1 thresholds, regardless of how many other losses the menu contains, and also applies to an unbounded menu.

For noncanonical families, canonicalization is first performed. If at any fixed loss the family differs from its canonical cap decision on a positive-Q set, it is already dominated. On a finite experiment with positive Q masses, this is pointwise equality for every state and fixed loss. Representing or checking an arbitrary input function indexed by an unencoded menu remains an input-model issue; no algorithm can bypass it.

### F4. Why the extra witnesses are essential

It is false that equality at just S certifies no strict improvement. Take P=Q=(1/2,1/2), e=(0,2), and L=[1,2]. Then S={2}. The safe f=(1,1) has the same cap at 2, but strictly improves every loss in [1,2). The additional representative inside (0,2) detects this. This example is not claimed as new; it invalidates an incorrect endpoint-only menu-compression test.

The LP's positive-optimum output is a strict dominator, not necessarily an admissible majorant: a further improvement can keep these baseline-specific witnesses unchanged while improving other losses. A general majorant requires the separate full-menu construction. This limitation is part of the theorem's scope, not a numerical implementation omission.

### F5. Relation to earlier work

Appendix A gives exact simple-null/simple-alternative rearrangement and admissible improvement. Appendix B treats a finite-menu, finite-alternative positive-weight complete class under one null, and Appendix L treats finite lexicographic priorities on general observation spaces. This section concerns a composite-null, arbitrary-menu decision on a finite observation space, with menu size controlled by the number of observed states. Endpoint projection, finite-dimensional linear programming, and standard LP duality are established tools. The result here is the exact weak/strict witness reduction and its full-menu operational certificate.

---

# Part I. Infinite comparisons and sharp certificate obstructions

## Infinite comparison menus: exact failure of ordinary lexicographic priors and compensating certificates

The proofs in this part are self-contained. The comparison includes general decision-theoretic complete-class results as well as post-hoc testing.

### 1. Scope and summary of the proved statements

The finite-alternative lexicographic theorem in Appendix L cannot simply be extended by allowing countably many ordinary prior layers. We construct a countably compact family of alternatives with all likelihood ratios in `[1/2,3/2]`, every alternative at total-variation distance exactly `1/8` from the simple null, and an admissible randomized post-hoc family that is not a covering lexicographic optimum for **any ordinal-indexed sequence of finite, countably additive, nonnegative prior measures**.

The example is available on a countable observation space or on the atomless Lebesgue experiment. It already works for the one-element loss menu `{2}`; the same obstruction holds for any nonempty menu of finite positive losses `L` contained in `[a,infinity)` with `a>1`, including uncountable and unbounded menus.

Nevertheless, admissibility has a direct, absolutely convergent certificate in centered likelihoods with a positive but infinite-total-mass sequence of coefficients. Its remainder is explicit in total variation. Every finite selection of alternatives that includes `T_0` misses a strict improvement, and the loss at the unique omitted alternative can be prescribed to be arbitrarily small. For a geometric subfamily we also prove a matching-order power frontier: gaining `g` at one isolated alternative while preserving both anchors costs a worst remaining power deficit of order `g^p`, for any prescribed `p>1`.

These statements do not deny general complete-class theorems using limiting Bayes procedures, nonstandard infinitesimal priors, or other generalized notions of Bayes optimality. The excluded class here is stated precisely: well-ordered lexicographic systems made of ordinary finite countably additive measures and covering the original comparison coordinates.

### 2. A regular, uniformly separated experiment

Let the observation space be

\[
\mathcal X=\{-1,+1\}\times\mathbb N_0,
\qquad P(z,n)=2^{-n-2}.
\tag{I.1}
\]

Write `p_n=2^{-n-1}` for the marginal law of `n`. Put

\[
c=\frac1{16},\qquad a_0=\frac14,
\qquad Q_\pm(z,n)=(1\pm a_0z)P(z,n).
\tag{I.2}
\]

Here `a_0` is an anchor parameter, distinct from the lower bound `a>1` on the loss menu. Let `m_n` denote the probability measure assigning mass `1/2` to each of `(+,n)` and `(-,n)`, and define the signed measure

\[
b_n=m_n-m_0\qquad(n\ge1).
\]

Choose any sequence satisfying

\[
0<\varepsilon_n\le c2^{-n}\qquad(n\ge1).
\tag{I.3}
\]

The nonanchor alternatives are

\[
T_0=Q_++cb_1,
\qquad
T_n=Q_++\varepsilon_n(b_{n+1}-2b_n)\quad(n\ge1).
\tag{I.4}
\]

Let `Theta={-,+,0,1,2,...}` index these measures, with `T_n -> Q_+` as `n -> infinity`, and with the two labels `-` and `0` isolated. This is a compact metrizable index set. Every finite label `n` is isolated.

**Proposition I.1 (uniform regularity).** All measures in (I.2)--(I.4) are probabilities equivalent to `P`, all their likelihood ratios lie in `[1/2,3/2]`, and

\[
\operatorname{TV}(P,Q)=\frac18
\quad\text{for every }Q\in\{Q_-,Q_+,T_0,T_1,\ldots\}.
\tag{I.5}
\]

The map from `Theta` to its likelihood ratio in `L^1(P)` is continuous, and the family is therefore `L^1` compact.

**Proof.** Every perturbation in (I.4) has total mass zero. It has the same signed mass in each `z` coordinate and hence preserves the `z` marginal of `Q_+`.

Write the likelihood ratio of a nonanchor as `1+a_0 z+r_n`, where `r_n` is a function of the second coordinate and does not depend on `z`. For `T_0`, its only nonzero values are `r_1=c/p_1=1/4` and `r_0=-c/p_0=-1/8`. For `T_j`, `j>=1`, its only nonzero values are

\[
r_0=2\varepsilon_j,\qquad
r_j=-2^{j+2}\varepsilon_j,\qquad
r_{j+1}=2^{j+2}\varepsilon_j.
\]

By (I.3) their magnitudes are at most `1/4`. Thus all likelihood ratios are between `1-1/4-1/4=1/2` and `1+1/4+1/4=3/2`, proving strict positivity and the stated bound. Also, for any real `r` with `|r|<=a_0`,

\[
\frac{|a_0+r|+|-a_0+r|}{2}=a_0.
\]

Average first over the two equally likely `z` values and then over `n`. This gives `E_P |dQ/dP-1|=a_0`, hence (I.5). For `j>=1`, the perturbation in (I.4) has absolute-mass norm `4 epsilon_j`, which tends to zero; this proves the asserted continuity and compactness. The anchors satisfy the same claims directly. □

For a nonempty set `L subset [a,infinity)` with `a>1`, all losses are assumed finite. The risk of a randomized family is the expectation under `P` of its measurable envelope `sup_{ell in L} ell delta_ell`, and the risk bound is one. Comparison is coordinatewise power under every pair `(Q,ell)` in this alternative family and menu. Define

\[
\delta^*_\ell(x)=\frac1\ell\qquad(\ell\in L).
\tag{I.6}
\]

Its envelope is exactly one, so it is safe and exhausts the budget.

### 3. A positive infinite certificate with finite centered norm

Define

\[
w_0=1,\qquad
w_n=\frac{c2^{-n}}{\varepsilon_n}\quad(n\ge1).
\tag{I.7}
\]

Every `w_n` is at least one, so their total mass is infinite. In contrast, the centered likelihood series converges absolutely in `L^1` (equivalently in absolute-mass norm for signed measures):

\[
\|T_0-Q_+\|_1+\sum_{n\ge1}w_n\|T_n-Q_+\|_1
=2c+4c\sum_{n\ge1}2^{-n}=6c=\frac38.
\tag{I.8}
\]

Here `|| ||_1` is the absolute-mass norm, twice total variation for a zero-mass signed measure. Direct telescoping gives, for every `N>=0`,

\[
(T_0-Q_+)+\sum_{n=1}^{N}w_n(T_n-Q_+)
=c2^{-N}b_{N+1}.
\tag{I.9}
\]

The sum is empty when `N=0`. Its remainder has absolute-mass norm `2c2^{-N}` and total variation `c2^{-N}`. Letting `N` increase gives the exact identity

\[
(T_0-Q_+)+\sum_{n\ge1}w_n(T_n-Q_+)=0.
\tag{I.10}
\]

**Theorem I.2 (admissibility).** The family (I.6) is admissible for every menu stated above, against all measurable randomized competitors with measurable envelope and null risk at most one.

**Proof.** Suppose a competitor `psi` weakly improves every comparison coordinate. Fix one finite loss `ell in L`. Its envelope `F` satisfies `ell psi_ell <= F`, and hence

\[
E_P\psi_\ell\le\frac1\ell E_PF\le\frac1\ell.
\]

Since `(Q_++Q_-)/2=P`, the two nonnegative anchor gains have a nonpositive average. Consequently both anchor gains vanish, in particular

\[
E_{Q_+}(\psi_\ell-\delta^*_\ell)=0.
\tag{I.11}
\]

Integrate the bounded measurable function `psi_ell-delta^*_ell` in (I.10). Absolute convergence is justified by (I.8); no subtraction of two infinite expectations is involved. By (I.11) the result is

\[
\bigl[E_{T_0}\psi_\ell-1/\ell\bigr]
+\sum_{n\ge1}w_n\bigl[E_{T_n}\psi_\ell-1/\ell\bigr]=0.
\]

Every summand is nonnegative and every coefficient is positive. Every gain at this loss is therefore zero. The argument applies to each fixed loss separately, and thus no comparison coordinate can be strictly improved. No common null set over all losses is needed. □

The same theorem admits an elementary recurrence check for a singleton menu `{2}`. Put `h=psi_2-1/2`, `bar h_n=(h(+,n)+h(-,n))/2`, and `u_n=bar h_n-bar h_0`. The anchors force `E_Ph=E_P[z h]=0`; the other gains imply `u_1>=0` and `u_{n+1}>=2u_n`. Since `u_n` is bounded, all `u_n` must be zero, and every comparison gain is zero. This is an independent way to see why the chain closes only at infinity.

#### 3.1 General certificate principle

The argument extends beyond this example. Suppose an anchor part of a comparison problem ensures that every weak dominator of a fixed procedure has zero gain at a reference alternative `Q_*`. Suppose further that a countable collection of the remaining alternatives `Q_i` has coefficients `v_i>0` with

\[
\sum_i v_i\|Q_i-Q_*\|_1<\infty,
\qquad
\sum_i v_i(Q_i-Q_*)=0
\quad\text{in absolute-mass norm}.
\tag{I.12}
\]

For bounded decision payoffs, every nonnegative gain at those alternatives is then zero. If the anchors and these alternatives exhaust the comparison coordinates (with this condition checked at each fixed loss), the procedure is admissible. The proof is exactly integration of the absolutely convergent centered series. This is a sufficient certificate, not a claim that all admissible procedures possess one. For an uncountable index set, the same argument works for a positive measure with an integrable centered norm; full support together with continuity of gains converts almost-everywhere zero gains into zero gains at every index.

### 4. No ordinary covering lexicographic system, even transfinite

**Lemma I.3 (all finite positive mixtures equal to the null).** Let `nu` be a finite, countably additive, nonnegative measure on `Theta`, of mass `m`. Then

\[
\int Q_\theta\,\nu(d\theta)=mP
\tag{I.13}
\]

if and only if `nu` gives zero mass to all `T_n`, `n>=0`, and gives equal masses to `Q_+` and `Q_-`.

**Proof.** Countable additivity on this countable space gives ordinary nonnegative weights. Denote the tail weights by `v_0,v_1,...`. The nonanchor signed perturbation is

\[
A=cv_0b_1+\sum_{n\ge1}\varepsilon_nv_n(b_{n+1}-2b_n).
\]

This series converges absolutely because `nu` is finite and the perturbation norms are bounded. The `z` marginal of (I.13) first forces equality of the total `Q_+`-side and `Q_-` weights. Hence `A=0`. Its coefficients at levels `1,2,...` give

\[
2\varepsilon_1v_1=cv_0,
\qquad 2\varepsilon_nv_n=\varepsilon_{n-1}v_{n-1}\quad(n\ge2),
\]

so `epsilon_n v_n=cv_0 2^{-n}`. By (I.3), `v_n>=v_0` for every `n>=1`. Finiteness forces `v_0=0`, and then every `v_n=0`. Only the two anchors remain and their masses are equal. The converse follows from their average being `P`. □

An ordinary prior layer will mean a finite countably additive nonnegative measure `mu` on `Theta times L`, with scalar objective

\[
U_\mu(\delta)=\int E_{Q_\theta}\delta_\ell\,\mu(d\theta,d\ell).
\tag{I.14}
\]

The measures are on the product of the stated compact index sigma-field and the trace Borel sigma-field of `L`. In discussing these integrated objectives we restrict to families for which the power map is jointly measurable, or to any larger comparison class on which the objective is defined. In particular, all canonical families and all perturbations used below have this property. Finiteness then bounds the integral in (I.14). A system covers the original alternatives if every isolated label `T_n` receives positive projected mass at some layer; the usual full coordinate-coverage requirement is at least this strong.

For any ordinal `gamma`, a `gamma`-indexed lexicographic maximizer means a procedure which maximizes layer `alpha` over all feasible procedures that have attained all preceding layer maxima, for each `alpha< gamma`. At a limit ordinal the feasible face is the intersection of all preceding faces. This definition does not allow an ill-ordered sequence with no first nontrivial priority.

**Theorem I.4 (ordinal obstruction).** For the experiment above and every menu `L subset [a,infinity)`, `a>1`, if `delta^*` is a lexicographic maximizer for any ordinal-indexed system of ordinary prior layers, each layer gives zero mass to every nonanchor alternative. In particular no such system covers the alternatives.

**Proof.** Associate with a layer its finite effective measure

\[
\nu_\mu(B)=\int_{B\times L}\frac1\ell\,\mu(d\theta,d\ell).
\tag{I.15}
\]

It is finite because `ell>=a`, and a tail label has positive `nu_mu` mass exactly when it has positive projected `mu` mass: the integrand `1/ell` is strictly positive at every permitted finite loss.

Let `q_mu` be the density of its mixture relative to `P`, and `m_mu=nu_mu(Theta)`. Consider the common local set of canonical families generated by envelopes

\[
F=1+h,\qquad E_Ph=0,\qquad
\|h\|_\infty< r,\qquad
0< r<\min\{1,a-1\}.
\tag{I.16}
\]

All are safe, and all their envelopes are strictly below every loss in the menu. On this set the scalar objective is exactly linear:

\[
U_\mu(\delta^F)=\int q_\mu F\,dP.
\tag{I.17}
\]

If `q_mu=m_mu` almost surely, every member of (I.16) globally maximizes that layer. Indeed any safe family with envelope `G` satisfies

\[
U_\mu(\delta)\le\int q_\mu G\,dP
=m_\mu E_PG\le m_\mu
=U_\mu(\delta^*).
\]

If instead `q_mu` is nonconstant, choose a measurable set `B` such that `int_B(q_mu-m_mu)dP>0`, and set `h=t(1_B-P(B))` for sufficiently small `t>0`. This is in (I.16) and gives a strictly larger value in (I.17). Integrability of `q_mu` is sufficient for this argument; here its boundedness also follows from the uniform likelihood bounds and finite `nu_mu` mass.

Suppose some layer of a purported lexicographic representation has a nonconstant effective mixture. Because its index is an ordinal, there is a first such layer. Every preceding layer has constant effective mixture, so the entire common local set (I.16) remains in the intersection of preceding maximizing faces, including at limit stages. The displayed perturbation then contradicts optimality at this first nonconstant layer. Hence every effective mixture is proportional to `P`. Lemma I.3 and (I.15) imply that every layer has zero nonanchor mass. □

Thus even arbitrarily long well-ordered ordinary lexicographic systems cannot certify this admissible family while considering all alternatives. The example does have a degenerate ordinary Bayes representation supported on the two anchors. The failed property is coverage of all comparison coordinates, not Bayes optimality under every possible degenerate prior.

### 5. Exact finite-subproblem failure with arbitrarily hidden deficits

For `N>=0`, put

\[
t_N=2^{-N-2},\qquad
u^{(N)}_0=0,\qquad
u^{(N)}_n=
\begin{cases}2^{n-1}t_N,&1\le n\le N+1,\\0,&n>N+1,\end{cases}
\]

and

\[
S_N=\sum_{n\ge0}p_nu^{(N)}_n=\frac{(N+1)t_N}{4},
\qquad
d_N(z,n)=\frac12-S_N+u^{(N)}_n.
\tag{I.18}
\]

The letter `d_N` here denotes a test at loss two, not a deficiency value. We use `D_N` for the latter below. For an arbitrary menu in `[2,infinity)`, use the canonical envelope `F_N=2d_N`; it always lies below two.

**Proposition I.5 (one hidden losing coordinate).** The test in (I.18) satisfies

\[
\frac7{16}\le d_N<\frac34,\qquad E_Pd_N=\frac12,
\]

and its power differences from the constant test `1/2` are exactly

\[
\begin{array}{ll}
Q_+,Q_-:&0,\\
T_0:&g_N:=ct_N=2^{-N-6},\\
T_{N+1}:&-D_N:=-\varepsilon_{N+1}/2,\\
T_n\ (n\ge1,n\ne N+1):&0.
\end{array}
\tag{I.19}
\]

For the canonical family generated by `F_N` and any loss `ell>=2`, these differences are multiplied by `2/ell`.

**Proof.** The formula for `S_N` follows because every nonzero summand `p_n u_n` is `t_N/4`. The inequality `N+1<=2^N` for `N>=0` gives `S_N<=1/16`, and the largest `u_n` is `u_{N+1}=1/4`; this proves the bounds and mean. Independence of `z` gives equality at both anchors. Integration against the perturbations yields `c u_1` for `T_0` and `epsilon_n(u_{n+1}-2u_n)` for `T_n`. The recurrence is exact except at `n=N+1`, where `u_{N+2}-2u_{N+1}=-1/2`. All formulas follow. □

Every finite subset of the alternatives is contained in a set omitting some `T_{N+1}` while containing no tail label larger than `N`. Proposition I.5 strictly improves `T_0` and preserves all selected coordinates (and all loss coordinates) for that finite problem. Thus the globally admissible family is not admissible on **any** finite alternative subproblem that includes `T_0`; no finite selection can certify its full admissibility by restriction.

For a menu whose lower bound is an arbitrary `a>1`, replace `F_N` by `1+lambda(F_N-1)` with a fixed `0< lambda< min{1,2(a-1)}`. This envelope remains below every loss, has the same null mean, and scales every power difference by the same positive factor. Thus the finite-subproblem failure also holds for every menu of Theorem I.2. The numerical formulas (I.19) refer to loss two.

More strongly, let `(eta_N)_{N>=0}` be any positive sequence. Choosing

\[
0<\varepsilon_n\le\min\{c2^{-n},2\eta_{n-1}\}
\tag{I.20}
\]

retains all the regularity and impossibility conclusions above while making `D_N<=eta_N` in (I.19). All these experiments even share the explicit compactness bound `||T_n-Q_+||_1<=4c2^{-n}`. In particular, no inverse error modulus based only on these common likelihood bounds, this geometric compactness bound, and the fixed null-alternative separation can rule out these false finite-subproblem improvements. One can make the unique missed deficit smaller than every polynomial in the displayed gain by choosing a supergeometric epsilon sequence. This is a statement about lack of a **uniform** quantitative certificate from those regularity assumptions, not a denial of model-specific approximation bounds supplied with additional tail information.

### 6. A matching-order power-deficit frontier for every exponent p>1

Specialize to

\[
\varepsilon_n=c2^{-pn},\qquad p>1.
\tag{I.21}
\]

For a test `d:X->[0,1]`, require null safety `E_Pd<=1/2` and anchor preservation `E_{Q_+}d>=1/2`, `E_{Q_-}d>=1/2`. These three conditions force equality of all three expectations. Define, for `0< g<=1/64`,

\[
\mathfrak D_p(g)=\inf_d\ \sup_{n\ge1}\bigl(1/2-E_{T_n}d\bigr)_+,
\tag{I.22}
\]

where the infimum additionally requires `E_{T_0}d>=1/2+g`. The competitors are all measurable randomized tests, not merely the displayed finite-support perturbations.

**Theorem I.6 (sharp order of the frontier).** Put `r=2^{p-1}>1`. Then

\[
\frac{r(r-1)}2\,g^p
\ \le\ \mathfrak D_p(g)
\ \le\ 64^{p-1}g^p
\qquad(0< g\le1/64).
\tag{I.23}
\]

The constants depend only on `p`. In particular the exponent `p` cannot be replaced by a uniformly larger exponent in a matching upper bound for this fixed experiment. At the explicit dyadic gains from (I.19),

\[
D_N=32^{p-1}g_N^p.
\tag{I.24}
\]

**Proof of the lower bound.** Let `h=d-1/2`, `bar h_n=(h(+,n)+h(-,n))/2`, and `u_n=bar h_n-bar h_0`. Then `|u_n|<=1`. The anchors imply `E_{Q_+}h=0`, so the gain at `T_0` is `c u_1`. Write `b=u_1>=g/c>0`, and let `D` be the supremum in (I.22). The tail inequalities give

\[
u_{n+1}\ge2u_n-(D/c)2^{pn}.
\]

Iterating, for every `k>=1`,

\[
u_{k+1}\ge2^k\left[b-(D/c)\sum_{j=1}^k r^j\right].
\]

Since `u_{k+1}<=1`,

\[
b\le2^{-k}+(D/c)\frac{r(r^k-1)}{r-1}.
\tag{I.25}
\]

Choose the smallest positive integer `k` with `2^{-k}<=b/2`. Since `0< b<=1`, it satisfies `2^k<4/b`. Equation (I.25) and `r^k<(4/b)^{p-1}` imply

\[
D\ge c\frac{r-1}{2r4^{p-1}}b^p
\ge\frac{r-1}{2r4^{p-1}}c^{1-p}g^p
=\frac{r(r-1)}2g^p.
\]

Replacing strict bounds by weak bounds only weakens the result. This lower bound applies to every competitor in the stated class.

**Proof of the upper bound.** The exact calculation in (I.19), using (I.21), gives (I.24). For any allowed `g`, choose `N` such that `g<=g_N<2g`, and let `lambda=g/g_N`. The convexly mixed test `d=(1-lambda)/2+lambda d_N` preserves safety and the anchors, gives gain exactly `g` at `T_0`, and has its only tail deficit equal to

\[
\lambda D_N=32^{p-1}g g_N^{p-1}
\le64^{p-1}g^p.
\]

Thus the feasible set in (I.22) is nonempty and the claimed upper bound holds. □

### 7. Atomless realization

Partition `[0,1]` into Borel intervals `I_{z,n}` of Lebesgue measure `2^{-n-2}`. Let the null be Lebesgue measure and assign to each interval the constant likelihood ratio of the corresponding countable-state experiment. All the probability, compactness, likelihood-bound, and total-variation claims are unchanged. For any measurable competing test, averaging it on each interval preserves every power and the null expectation at any fixed loss; for an arbitrary safe family the direct certificate proof uses only these bounded coordinate payoffs and therefore still applies without joint averaging of uncountably many losses. Every perturbation (I.18) is realized by an interval-constant test. The mixture and lexicographic proofs remain valid because the effective densities are interval-constant and the improving bounded mean-zero perturbations can be chosen interval-constant. Hence none of the obstruction depends on atoms in the observation law.

### 8. Comparison with prior work

1. The finite-alternative theorem in Appendix L proves a finite covering lexicographic representation by a supporting-face argument. The present counterexample shows that its covering conclusion fails for countably compact alternatives even with uniformly positive bounded likelihoods and arbitrary ordinal many ordinary layers. The example does not dispute that finite theorem.
2. General finite-parameter and finite-sample-space complete-class theory is prior work; in particular stepwise Bayes procedures and finite admissibility must not be presented as invented here.
3. Duanmu and Roy, *On extended admissible procedures and their nonstandard Bayes risk*, Annals of Statistics 49(4) (2021), DOI `10.1214/20-AOS2026`, is a directly relevant prior comparison. Its compact-parameter result implies ordinary Bayes optimality for extended admissibility, and the present target indeed is Bayes under a degenerate balanced-anchor prior. Our theorem concerns the failure of all covering ordinary lexicographic systems and the exact operational finite-subproblem deficits, which are different claims.
4. Duanmu, Roy and Schrittesser, *Admissibility is Bayes optimality with infinitesimals*, arXiv:2112.14257v1 (2021), gives a much broader general characterization with nonstandard priors and other methods. Its general equivalence and the principle that generalized priors may be needed are prior methodology; no claim of replacing that characterization is made here.
5. Kambhampati, *Lexicographic Robustness and the Efficiency of Optimal Mechanisms*, arXiv:2604.06105v2 (25 October 2026), discusses ordinary full-support Bayes optimality and points to Cheng and Boergers (2026), Example 2. The latter's inspected author manuscript gives a two-state quadratic-utility example with an admissible endpoint selected only by a degenerate prior. A first prior concentrated at one state uniquely selects that endpoint and a second layer can cover the other state, so that example does not itself prohibit a covering lexicographic representation. The qualitative one-prior failure is prior work.
6. Halpern, *Lexicographic probability, conditional probability, and nonstandard probability*, arXiv:cs/0306106v2 (2009), Section 2.2, Example 4.10 and Proposition A.9, permits ordinal-indexed lexicographic systems and exhibits an infinite-state nonstandard preference with no equivalent such system. Thus failure of ordinal lexicographic representation in general is not new. The theorem here concerns coverage for a single admissible statistical rule, with the common bounded-likelihood and fixed-separation realization, the prescribed unique missed-deficit profile, and the matching power and certificate-mass rates. Those exact additional assertions require their own comparison.

The comparison is limited to the cited primary sources and their stated theorem scopes; it does not certify worldwide priority.

### 9. Sharp divergence of ordinary certificate mass

This section concerns the singleton loss menu `{2}`, so a feasible test is simply `d:X->[0,1]` with `E_Pd<=1/2`. The nonanchor label `T_0` is kept at a fixed positive weight. No statement here assumes that the other weights form a normalized probability prior.

For nonnegative weights `v_theta` of finite total mass `B=sum_theta v_theta`, define their excess weighted-power value at the constant test by

\[
\mathcal R(v)=\sup_{0\le d\le1,\ E_Pd\le1/2}
\sum_\theta v_\theta\bigl(E_{Q_\theta}d-1/2\bigr).
\tag{I.26}
\]

The sum is absolutely convergent. Finite support is permitted but not needed for the lower bound. A certificate with tolerance `eta` means `R(v)<=eta`; any valid pointwise linear dual certificate for this inequality is subject to the same necessary bounds.

**Lemma I.7 (a necessary weight at each hidden coordinate).** If `v_0>=A>0` and `R(v)<=eta`, then for every `N>=0`,

\[
v_{N+1}\frac{\varepsilon_{N+1}}2
\ge A g_N-\eta.
\tag{I.27}
\]

In particular, if `A g_N>eta`, the hidden coordinate `T_{N+1}` must occur with positive weight.

**Proof.** Evaluate the defining supremum at `d_N` from Proposition I.5. Every gain except those at `T_0` and `T_{N+1}` is zero. Therefore `R(v)>=v_0g_N-v_{N+1}epsilon_{N+1}/2`, proving the claim. □

**Theorem I.8 (matching mass exponent).** For the geometric family (I.21), let `B_{p,A}(eta)` be the infimum of total weight over finite-support nonnegative certificates with `v_0>=A` and `R(v)<=eta`. For `0< eta<=A/256`,

\[
\frac{A^p}{2\,128^{p-1}}\eta^{1-p}
\ \le\ B_{p,A}(\eta)
\ \le\ \frac{2r}{r-1}(2c)^{p-1}A^p\eta^{1-p},
\qquad r=2^{p-1}.
\tag{I.28}
\]

The lower bound continues to hold if countable weights of finite total mass are allowed. Thus the divergence exponent of certificate mass is sharp even though an exact normalized covering lexicographic certificate does not exist.

**Lower bound.** Choose `N` with `2eta/A<=g_N<4eta/A`; the specified eta range ensures such a dyadic gain is available. By (I.24) and (I.27),

\[
B\ge v_{N+1}\ge\frac{A g_N/2}{32^{p-1}g_N^p}
\ge\frac{A^p}{2\,128^{p-1}}\eta^{1-p}.
\]

**Upper bound and explicit pointwise certificate.** Choose `N>=0` with `A c2^{-N}<=eta` and minimal with that property. Put

\[
v_0=A,\quad v_n=Ar^n\ (1\le n\le N),\quad
v_-=A\left(1+\sum_{n=1}^N r^n\right),\quad v_+=0,
\]

and set all other weights to zero. Write `S=A(1+sum_{n=1}^N r^n)`, so total weight is `B=2S`. By (I.9), their mixture is

\[
\sum_\theta v_\theta Q_\theta
=B P+A c2^{-N}b_{N+1}.
\tag{I.29}
\]

Every feasible `d` has weighted excess power at most

\[
B(E_Pd-1/2)+A c2^{-N}\int d\,db_{N+1}
\le A c2^{-N}\le\eta.
\]

Equivalently, the nonnegative null multiplier `B` leaves the signed residual in (I.29), whose positive part has mass exactly `A c2^{-N}`. This is a directly checkable pointwise linear dual certificate; there is no asserted invocation of an unverified infinite-dimensional multiplier theorem. Finally, minimality of `N` gives `2^N<2Ac/eta`, and

\[
B=2A\sum_{n=0}^N r^n
\le\frac{2Ar}{r-1}(2^N)^{p-1}
\le\frac{2r}{r-1}(2c)^{p-1}A^p\eta^{1-p},
\]

which proves (I.28). □

**Corollary I.9 (prescribed certificate-mass divergence).** For the general epsilon family, fix `A=1` and define `eta_N=g_N/2`. Given any positive sequence `H_N`, choose

\[
0<\varepsilon_{N+1}\le
\min\{c2^{-(N+1)},\ g_N/H_N\}.
\tag{I.30}
\]

Then every finite-total-mass certificate with `v_0>=1` and tolerance `eta_N` has mass at least `H_N`, by (I.27). This realizes arbitrarily fast necessary growth along the explicit tolerance sequence without changing the common likelihood bounds, fixed total-variation separation, or the geometric compactness upper bound. Finite certificates nevertheless exist at every positive tolerance by the truncated construction (I.29), using the general weights (I.7). Thus existence of arbitrarily accurate finite certificates does not imply any uniform useful bound on their multipliers.

### 10. Reproducible exact diagnostics and scope

The accompanying program `../code/check_infinite_menu.py` was run successfully with Python 3. It writes `../results/infinite_menu_exact_checks.json`, including every checked prefix, the exact gain and unique deficit, the positive dual defect, and the finite-certificate total mass as rational strings. It also records its own SHA-256 digest.

| Item | Recorded result |
|---|---|
| Arithmetic | `fractions.Fraction`, exact throughout |
| Families | Geometric exponents `p=2,3,5`; supergeometric; alternating rates |
| Prefixes per family | `N=0,...,24` |
| Cases | 125 |
| Assertions | 15,725, all passed |
| Script SHA-256 | `a50f254603fbe9d0ff3ab92af46ece1c4a76623d194a8129ba1435b15b4e9d95` |
| Results SHA-256 | `66a1ec6c31d2705effb943ba23bcd14fb8f1ecb22c6a6b439a3a9297e8a69aae` |

The finite state representation aggregates both infinite observation tails into two exact cells, one for each anchor sign. All tested density perturbations are below the chosen cutoff, and all tested decisions are constant beyond it. Thus the expectations, normalization, likelihood bounds, total-variation distances, telescoping residuals, and pointwise certificate residuals are exact values for the countable experiment, rather than values of renormalized finite truncations. The checks include the loss values `2`, `7/3`, `10`, and `1000`; the arbitrary-menu statement itself is proved analytically above.

These diagnostics verify finite algebraic identities and explicit witnesses. They do not replace the analytic proofs of infinite admissibility, the transfinite ordinary-prior obstruction, the all-`g` frontier, or the all-certificate lower bound. The computation reports only program assertions; the general claims rely on the analytic proofs.

The proved scope is the regular dominated experiment above, its atomless realization, menus bounded below by a number greater than one with only finite losses, and finite countably additive ordinary prior layers of any well-ordered length. The target remains ordinary Bayes under balanced anchor weights. Its failure is specifically the failure of coverage by such layers. Qualitative impossibility for generalized priors, universal representation theorems, and priority over the cited decision-theory literature are not asserted.

---

# Part D. Exact certificate mass and the power-deficit frontier

## Certificate mass and the power-deficit frontier

### 1. Scope and precise definitions

Let `nu` be a common dominating probability measure. Let

\[
\mathcal D=\{d\in L^\infty(\nu):0\le d\le1,
                 \ E_Pd\le\alpha\text{ for every }P\in\mathcal P\},
\tag{CF.1}
\]

where the null family may be arbitrary and every null has an `L^1(nu)` density. The proof below works for any nonempty weak-star compact convex subset of the unit order interval, not only (CF.1). Let `Theta` be compact metric, and suppose `theta -> q_theta=dQ_theta/dnu` is continuous in `L^1(nu)`. Fix **any** distinguished parameter `theta_0`; it need not be isolated. Fix an admissible `d^* in D`, where admissibility compares all alternative powers. Define

\[
g_\theta(d)=E_{Q_\theta}(d-d^*),\qquad
g_0(d)=g_{\theta_0}(d),\qquad
h(d)=\max_{\theta\in\Theta}[-g_\theta(d)]_+.
\tag{CF.2}
\]

The deficit includes the distinguished alternative. On the only relevant set `g_0(d)>0`, its deficit is zero, so this equals the worst deficit among all other alternatives. This convention avoids removing a potentially nonisolated point from the compact parameter space.

For a finite nonnegative Borel measure `v` on `Theta`, put

\[
R(v)=\max_{d\in\mathcal D}\int g_\theta(d)\,v(d\theta).
\tag{CF.3}
\]

Because `d^*` is feasible, `R(v)>=0`. Fix `A>0` and a strictly positive tolerance `eta>0`. Let

\[
B_A^{\rm fin}(\eta)=
\inf\{v(\Theta):v\ge0\text{ has finite support},\
 v(\{\theta_0\})\ge A,\ R(v)\le\eta\}.
\tag{CF.4}
\]

This is an infimum, not an assertion that an optimal finite support is attained. The same infimum results if the atom constraint in (CF.4) is equality: if its mass is `a>A`, replace `v` by `(A/a)v`. This reduces total mass and changes `R(v)` to `(A/a)R(v)<=eta`.

Write

\[
G=\max_{d\in\mathcal D}g_0(d)\in[0,1],\qquad
D(g)=\min_{d\in\mathcal D:\ g_0(d)\ge g}h(d)
\quad(0\le g\le G).
\tag{CF.5}
\]

Set `D(g)=+infinity` for `g>G`. We will take suprema only over `eta/A< g<=G`, so there is no ambiguous division by infinity.

### 2. Main operational identity

**Theorem CF.1.** Under the assumptions above,

\[
\boxed{
B_A^{\rm fin}(\eta)=A+
\sup_{d\in\mathcal D:\ g_0(d)>\eta/A}
 \frac{A g_0(d)-\eta}{h(d)}
=A+\sup_{\eta/A< g\le G}\frac{Ag-\eta}{D(g)}.}
\tag{CF.6}
\]

The supremum of an empty set in this formula is defined to be zero. Every denominator displayed in a nonempty supremum is strictly positive. The quantities in (CF.6) are finite for every `eta>0`. The same value is obtained by allowing arbitrary finite nonnegative Borel measures in place of finite support; in that relaxed class the minimum is attained. No bound on the size of the finite support is asserted by the theorem.

#### 2.1. Compactness and continuity

The set (CF.1) is weak-star compact by Banach--Alaoglu: its order interval is weak-star closed and bounded, and every null constraint is weak-star closed. It is convex. Every `g_theta` is weak-star continuous and affine.

More strongly, the map `d -> (theta -> g_theta(d))` from `D` to `C(Theta)` is continuous for its uniform norm. To see this, for a given positive tolerance choose a finite `L^1` net of the compact density family. Weak-star convergence gives convergence against the finitely many net densities, while `||d-d'||_infinity<=1` bounds each remaining integral error by the `L^1` net error. This argument applies to nets as well as sequences. Thus `h` is continuous and convex, and the extrema in (CF.3) and (CF.5) are attained when their feasible sets are nonempty.

Admissibility implies the implication

\[
h(d)=0\quad\Longrightarrow\quad g_0(d)\le0.
\tag{CF.7}
\]

Indeed, `h(d)=0` means that all powers weakly improve; a positive distinguished gain would be a strict domination. Therefore `D(0)=0`, and `D(g)>0` for every feasible `g>0`, by compactness. The function `D` is nondecreasing and convex: mix two feasible decisions, use affinity of `g_0` and convexity of `h`. Full admissibility is stronger than required for this proof; (CF.7) suffices.

#### 2.2. Correct minimax budget: mass at most t

For `t>=0`, let `M_t` be all nonnegative Borel measures `w` on `Theta` with `w(Theta)<=t`. These measures form a weakly compact convex subset of the dual of `C(Theta)`. Define

\[
H_A(t)=\min_{w\in M_t}R(A\delta_{\theta_0}+w).
\tag{CF.8}
\]

Sion's minimax theorem applies to the two convex compact sets and the continuous affine payoff. For fixed `w`, its mixture density is a Bochner integral in `L^1(nu)`, so the payoff is weak-star continuous in `d`; for fixed `d`, it is weakly continuous in `w`. Consequently

\[
\begin{aligned}
H_A(t)
&=\max_{d\in\mathcal D}\min_{w\in M_t}
   \left[A g_0(d)+\int g_\theta(d)w(d\theta)\right]\\
&=\max_{d\in\mathcal D}\left[A g_0(d)-t h(d)\right].
\end{aligned}
\tag{CF.9}
\]

The second equality uses the option `w=0`: if every gain is nonnegative, the inner minimum is zero; otherwise put all available mass at an alternative of minimum gain. Equivalently one may append a dummy alternative with identically zero payoff. Requiring **exactly** mass `t` would instead give `t min_theta g_theta`, which can increase with `t` and is not the required budget problem.

The minimum in (CF.8) is attained: `R` is lower semicontinuous in `w` as a supremum of continuous affine functions, and `M_t` is compact. One may if desired replace the minimizing total measure by its scaled version with distinguished atom exactly `A`; its regret cannot increase because regret is nonnegative and homogeneous.

#### 2.3. Solving the scalar budget inequality

Let

\[
t_*=
\sup_{d:\ g_0(d)>\eta/A}\frac{A g_0(d)-\eta}{h(d)},
\tag{CF.10}
\]

with empty supremum zero. Formula (CF.9) gives the exact equivalence

\[
H_A(t)\le\eta\quad\Longleftrightarrow\quad t\ge t_*.
\tag{CF.11}
\]

Decisions with `g_0(d)<=eta/A` impose no constraint, and for all remaining decisions (CF.7) makes the denominator positive. The ratio is bounded: on the compact set `{g_0>=eta/A}`, `h` has a positive minimum whenever that set is nonempty, because `eta>0`. If the strict set is empty then `t_*=0` and `A delta_theta0` is already a feasible finite certificate.

This proves the relaxed minimum `A+t_*`, attained at a minimizing measure in (CF.8). It also gives the lower bound for every finite-support certificate, since every measure with distinguished mass at least `A` can be written `A delta_theta0+w`.

#### 2.4. Finite support does not change the infimum at positive tolerance

Fix any `t>t_*`. For every feasible decision,

\[
A g_0(d)-t h(d)<\eta.
\tag{CF.12}
\]

If `g_0>eta/A`, this follows from `t>t_*` and `h>0`. If `g_0< eta/A`, it is immediate. If `g_0=eta/A`, then `h>0` by (CF.7), and `t>0`, again giving strict inequality. Since the left side is continuous and `D` is compact, its maximum is strictly less than `eta`. Let `gamma=eta-H_A(t)>0`.

Choose a minimizer `w_t in M_t`. Compactness of the density family gives a finite Borel partition of `Theta` with representatives `theta_i` such that `||q_theta-q_thetai||_1<=epsilon` on each cell. Replace the mass of each cell by an atom at its representative. The resulting finite-support measure `w_t^epsilon` has exactly the same total mass and, uniformly over `d in D`,

\[
\left|\int g_\theta(d)w_t(d\theta)
      -\int g_\theta(d)w_t^\epsilon(d\theta)\right|
\le t\epsilon,
\tag{CF.13}
\]

because `||d-d^*||_infinity<=1`. Taking `epsilon< gamma/t` gives `R(A delta_theta0+w_t^epsilon)< eta` and total mass at most `A+t`. Letting `t` decrease to `t_*` proves the first equality in (CF.6). An equality atom can again be obtained by scaling. This argument justifies the **infimum** exactly; it does not assert a finite-support minimizer at the endpoint `t_*`.

#### 2.5. Replacing the decisions by the frontier

If `s=g_0(d)>eta/A`, then `h(d)>=D(s)`, so its ratio in (CF.10) is at most `(As-eta)/D(s)`. Conversely, for any `g>eta/A`, a minimizer `d_g` of `D(g)` has `s=g_0(d_g)>=g`, and its ratio in (CF.10) is at least `(Ag-eta)/D(g)`. Taking suprema proves the second equality in (CF.6). This finishes the proof. Square.

### 3. Boundary cases and what the theorem does not assert

- If `eta>=AG`, (CF.6) reads `B_A^fin(eta)=A`; the single atom `A delta_theta0` attains this value.
- Only strictly positive `eta` is covered. At `eta=0`, finite-support approximation cannot use the strict tolerance margin (CF.12). One must separately decide exact representability, and it is not legitimate to infer it from positive-tolerance certificates.
- For `eta<0`, no certificate exists because `R(v)>=0`. The standing assumption is `A>0`; with `A=0`, the zero certificate has zero cost.
- No isolated-parameter assumption, finite null family, least-favourable null, or finite observation space is required.
- Finite support here concerns the alternative weights in the regret condition `R(v)<=eta`. When the null family is infinite, this theorem alone does not produce a finite collection of null multipliers or a pointwise dual representation for that regret inequality. Such a representation requires its own duality argument.
- Without admissibility, a decision with `h=0` and `A g_0>eta` obstructs every certificate. More delicate endpoint cases can also remove the strict margin. This note does not state (CF.6) beyond its given assumptions.
- The compactness and total-variation continuity assumptions have concrete roles: they make the deficit continuous and strictly positive on fixed positive-gain slices, and give approximation uniformly over all feasible decisions. Pointwise weak convergence alone is not substituted for this argument.

### 4. The regular infinite experiment has the same frontier when anchors may lose power

Use exactly the experiment of Part I, with `c=1/16`, `epsilon_n=c 2^{-pn}` for `p>1`, distinguished alternative `T_0`, null budget `1/2`, and constant baseline `d^*=1/2`. In this section competitors need satisfy only null safety; there is **no** anchor-preservation restriction. Define `D_all(g)` by (CF.5), using the maximum deficit over all alternatives. Put

\[
r=2^{p-1},\qquad
\kappa_p=\min\left\{\frac12,\frac{r(r-1)}{2^{p+2}}\right\},
\qquad K_p=64^{p-1}.
\tag{CF.14}
\]

**Proposition CF.2.** For every feasible positive `g`,

\[
D_{\rm all}(g)\ge\kappa_p g^p.
\tag{CF.15}
\]

For every `0< g<=1/64`, the slice is nonempty and

\[
D_{\rm all}(g)\le K_p g^p.
\tag{CF.16}
\]

**Proof.** Given an arbitrary safe `d`, write `H=d-1/2`, `a=E_Q+ H`, `b=E_Q- H`, and `D=h(d)`. Both anchor deficits are at most `D`, so `a,b>=-D`. Since `(a+b)/2=E_P H<=0`, this also gives `a,b<=D`. Define `u_n` as the sign-averaged `H` at index `n` minus its sign-average at index zero; then `|u_n|<=1` and

\[
g_0(d)=a+c u_1,\qquad
g_{T_n}(d)=a+\varepsilon_n(u_{n+1}-2u_n).
\tag{CF.17}
\]

Suppose `g_0(d)>=g>0`. If `D>g/2`, then `D>g^p/2` because `g<=1` and `p>1`. Otherwise

\[
u_1\ge\frac{g-D}{c}\ge\frac{g}{2c}>0,\qquad
u_{n+1}\ge2u_n-\frac{2D}{c}2^{pn}.
\tag{CF.18}
\]

The second inequality uses `g_Tn>=-D` and `a<=D`. Repeating the bounded-sequence argument in Theorem I.6 with `2D` in place of its deficit yields

\[
2D\ge c\frac{r-1}{2r4^{p-1}}u_1^p
\ge\frac{r(r-1)}{2^{p+1}}g^p.
\tag{CF.19}
\]

Thus `D>=r(r-1)g^p/2^(p+2)`. Both cases give (CF.15). This argument covers every safe measurable test, including those losing power at the anchors. For the upper bound, the tests and convex mixtures constructed in Proposition I.5 and Theorem I.6 preserve the anchors, gain exactly `g` at `T_0`, and have a unique deficit at most `K_p g^p`. They remain feasible in the enlarged comparison problem. Square.

### 5. Certificate rates obtained from the general identity

For `p>1`, put

\[
C_p=\frac{(p-1)^{p-1}}{p^p}.
\tag{CF.20}
\]

Elementary one-variable differentiation gives

\[
\sup_{g>\eta/A}\frac{Ag-\eta}{g^p}
=C_p A^p\eta^{1-p},
\quad\text{attained at }g_* =\frac{p\eta}{A(p-1)}.
\tag{CF.21}
\]

Combining Theorem CF.1 and Proposition CF.2 gives, for
`0< eta<=A(p-1)/(64p)`,

\[
\boxed{
A+\frac{C_p}{K_p}A^p\eta^{1-p}
\ \le\ B_A^{\rm fin}(\eta)
\ \le\ A+\frac{C_p}{\kappa_p}A^p\eta^{1-p}.}
\tag{CF.22}
\]

The lower bound uses the feasible slice at `g_*<=1/64`; the upper bound uses the all-feasible-gain lower bound (CF.15). This recovers the previously explicit certificate-mass exponent from the statistical power frontier itself. The explicit truncated certificate in Part I remains useful as a directly checkable construction; the general identity supplies the relation that persists in other compact dominated experiments.

More generally, under Theorem CF.1's assumptions, suppose a frontier has an exact local asymptotic

\[
D(g)\sim K g^p\quad(g\downarrow0),\qquad K>0,\ p>1,
\tag{CF.23}
\]

with positive gains feasible in a neighborhood of zero. Then, for each fixed `A>0`,

\[
B_A^{\rm fin}(\eta)-A
\sim \frac{C_p}{K}A^p\eta^{1-p}
\quad(\eta\downarrow0).
\tag{CF.24}
\]

To prove this, sandwich `D(g)` between `(K-epsilon)g^p` and `(K+epsilon)g^p` on a fixed small interval and use (CF.21), whose maximizing gain tends to zero. On the complementary feasible interval `g>=gamma`, monotonicity gives `D(g)>=D(gamma)>0`, so its contribution to (CF.6) stays bounded, whereas `eta^(1-p)` diverges. Let epsilon decrease to zero. No exact local constant for the present geometric example is claimed: Proposition CF.2 proves its order, not (CF.23).

#### 5.1 A necessary and sufficient quantitative criterion

Suppose `G>0` and fix `p>1`. Under Theorem CF.1, the following local statements are equivalent:

1. There are `c>0` and `g_bar>0` such that `D(g)>=c g^p` whenever `0< g<=min(g_bar,G)`.
2. There are `C>0` and `eta_bar>0` such that `B_1^fin(eta)-1<=C eta^(1-p)` whenever `0< eta<=eta_bar`.

**Proof.** For the first implication, split the supremum (CF.6) at a fixed `gamma` in `(0,min(g_bar,G))`. Below gamma, (CF.21) bounds it by `(C_p/c) eta^(1-p)`. Above gamma it is bounded by `G/D(gamma)`. Since `eta^(1-p)` tends to infinity, the second term is absorbed into a constant multiple for all sufficiently small eta. For the reverse implication, choose `eta=g/2<=eta_bar` in (CF.6). Its term at gain g gives

\[
\frac{g/2}{D(g)}\le B_1^{\rm fin}(g/2)-1
\le C(g/2)^{1-p},
\qquad D(g)\ge\frac{g^p}{2^p C}.
\tag{CF.24a}
\]

Scaling every measure by A shows `B_A^fin(eta)=A B_1^fin(eta/A)`, so the criterion applies at any fixed positive target weight. This is a quantitative tradeoff interpretation of the classical approximate-Bayes criterion, obtained from (CF.6); it is not a new minimax or complete-class principle. The analogous p=1 statement is bounded certificate mass if and only if a positive linear tradeoff bound holds, the established proper-efficiency regime.

### 6. An exact two-state check of the budget convention

Let `P=(1/2,1/2)`, `alpha=1/2`, `Q_0=(3/4,1/4)`, `Q_1=(1/4,3/4)`, and `d^*=(1/2,1/2)`. Null safety means `d_1+d_2<=1`. Since `g_0+g_1=2E_P(d-d^*)<=0`, a distinguished gain at least `g>0` forces deficit at least `g` at `Q_1`. The decision `(1/2+2g,1/2-2g)` attains exactly these gains for `0<=g<=1/4`. Therefore

\[
G=1/4,\qquad D(g)=g\ (0\le g\le1/4),\qquad
B_A^{\rm fin}(\eta)=A+\max\{0,A-4\eta\}.
\tag{CF.25}
\]

The certificate `v_0=A`, `v_1=max(0,A-4eta)` attains the mass in (CF.25): for `0<=v_1<=A`, direct maximization over the two-state safe triangle gives `R(v)=(A-v_1)/4`. This example also checks the distinction between mass **at most** a budget and mass **exactly** a budget. With exact distinguished mass `A`, forcing the other weight to exceed `A` gives `R(v)=(v_1-A)/4`, which increases with the forced mass. A budget inequality permits leaving mass unused and maintains zero regret once the budget permits `v_1=A`. This is a sanity check, not a novelty claim.

### 7. Attribution and interpretation

The minimax exchange is the classical theorem of Maurice Sion, *On general minimax theorems*, Pacific Journal of Mathematics 8(1), 171--176 (1958), Theorem 3.4 / its one-compact-set corollary, DOI [10.2140/pjm.1958.8.171](https://doi.org/10.2140/pjm.1958.8.171). The publisher's [original article](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf) was consulted. The mathematical input is not claimed as new.

Approximate Bayes certificates for admissibility belong to classical complete-class theory, including Charles Stein, *A Necessary and Sufficient Condition for Admissibility*, Annals of Mathematical Statistics 26(3), 518--522 (1955), [primary archive record](https://www.jstor.org/stable/2236479). Duanmu, Roy and Schrittesser, [arXiv:2112.14257v1, Definition 4.2 and Theorem 4.5](https://arxiv.org/html/2112.14257v1), state the normalized Bayes-regret condition and its equivalence under the specified compactness/minimax hypotheses. If `pi=v/v(Theta)`, the regret requirement here implies `regret(pi)/pi({theta_0})<=eta/A`. Thus the approximate-certificate principle is inherited. This note does not use an unverified quotation or assert an exact theorem-level equivalence with Stein's original hypotheses.

Engau, [DOI 10.1287/moor.2016.0796](https://doi.org/10.1287/moor.2016.0796), treats infinite-criterion proper efficiency and tradeoff failures; his Example 5 already exhibits a fixed-coordinate gain with compensating losses tending to zero. Such qualitative mechanisms are prior work. The present operational formula resolves finite-support infima under the explicit compact statistical model and connects their quantitative costs to all-competitor frontiers. Priority for this exact formula is not established merely by its proof.

Dolgopolik, *A Unifying Theory of Exactness of Linear Penalty Functions*, [DOI 10.1080/02331934.2015.1122005](https://doi.org/10.1080/02331934.2015.1122005), Proposition 3.4 and equation (15) of [arXiv:1802.00404v2](https://arxiv.org/pdf/1802.00404), expresses a least exact-penalty parameter as a supremum of objective gain divided by constraint violation. The ratio in (CF.10) has this same established structure: use the clipped objective `min(0,eta-A g_0(d))` and violation `h(d)`. Sion's exchange gives the statistical measure-mass interpretation and total-variation discretization gives the finite-support infimum. The ratio structure and error-bound principle themselves are not claimed as new.

The purpose of (CF.6) here is operational: it identifies the infimal mass of finite ordinary positive certificates at every positive tolerance with an explicitly defined power-deficit frontier, resolves the finite-support endpoint issue, and permits a direct transfer of frontier rates to certificate costs. The established ingredients are attributed above and in the sharp statistical example.

---

# Part N. Neyman–Pearson boundary profiles and certificate costs

## Neyman–Pearson boundary margins and exact certificate costs

The proofs in this part concern a statistical class with two alternatives. They establish exact power-deficit frontiers, their relation to boundary margins, and attainable finite certificate costs.

### 1. A score model and its admissible baseline

Let \((\Omega,\mathcal F,P)\) be a probability space and let \(S\) be an integrable real random variable satisfying

\[
1+S\ge0,\qquad \mathbb E_PS=0,\qquad
P(S>0)=P(S<0)=1/2.                                         \tag{NP.1}
\]

In particular \(P(S=0)=0\). Fix \(0<\beta<1\) and define two alternatives by

\[
\frac{dQ_1}{dP}=1+S,\qquad
\frac{dQ_0}{dP}=1-\beta\,\operatorname{sign}(S).
\]

Both integrate to one and are nonnegative; \(Q_0\sim P\), while \(Q_1\ll P\) is sufficient. The safe randomized decisions and baseline are

\[
\mathcal D=\{d:\Omega\to[0,1]\text{ measurable}:
                 \mathbb E_Pd\le1/2\},\qquad
d^\star=1_{\{S>0\}}.                                       \tag{NP.2}
\]

This is the singleton-loss post-hoc problem \(\mathcal L=\{2\}\): the canonical envelope is \(E=2d\), and \(\mathbb E_PE\le1\) is exactly the displayed safety condition.

Write the target gain and the other alternative's loss as

\[
g_0(d)=\mathbb E_{Q_0}(d-d^\star),\qquad
L_1(d)=\mathbb E_{Q_1}(d^\star-d).
\]

For every \(d\in\mathcal D\), let

\[
a=\int_{\{S<0\}}d\,dP,\qquad
b=\int_{\{S>0\}}(1-d)\,dP.
\]

Thus \(a,b\in[0,1/2]\) and safety is exactly \(b\ge a\). Direct expansion gives

\[
g_0(d)=(1+\beta)a-(1-\beta)b
      =2\beta a-(1-\beta)(b-a),                              \tag{NP.3}
\]
\[
L_1(d)=(b-a)
 +\int_{\{S>0\}}S(1-d)\,dP
 +\int_{\{S<0\}}(-S)d\,dP.                                 \tag{NP.4}
\]

All terms on the right of (NP.4) are nonnegative. Since \(|S|>0\) almost surely, equality implies \(d=d^\star\), \(P\)-almost surely. Thus \(d^\star\) is the unique \(Q_1\)-power maximizer, and consequently is admissible for the pair \(\{Q_0,Q_1\}\). This verifies the needed Neyman–Pearson conclusion directly, including possible atoms in the law of \(S\).

Equation (NP.3) gives \(g_0(d)\le\beta\), with equality at \(d=1_{\{S<0\}}\). Every intermediate gain is feasible by randomization, so the maximum target gain is \(G=\beta\).

Define the full-safe-class frontier by

\[
D(g)=\inf\{L_1(d):d\in\mathcal D,\ g_0(d)\ge g\},
\qquad 0\le g\le\beta.                                     \tag{NP.5}
\]

There is no requirement to preserve any extra power coordinate. On a positive-target-gain slice, the deficit used in Theorem CF.1 in Part D is exactly \(L_1\), since \(Q_1\) cannot improve and \(Q_0\) already improves.

### 2. The exact integrated-quantile frontier, including score atoms

For \(t\ge0\), define the two **subprobability** distribution functions

\[
A_+(t)=P(0< S\le t),\qquad A_-(t)=P(0<-S\le t).
\]

Each has total mass \(1/2\). They are not conditional distribution functions. For \(0< u<1/2\), set

\[
q_\pm(u)=\inf\{t\ge0:A_\pm(t)\ge u\},\qquad
I_\pm(m)=\int_0^m q_\pm(u)\,du,\quad 0\le m\le1/2.           \tag{NP.6}
\]

The endpoint integral means its monotone limit as \(m\uparrow1/2\). Although the endpoint quantile can be infinite, it is never needed as a pointwise threshold. Integrability of \(S\) gives

\[
I_+(1/2)=\mathbb E_P[S_+],\qquad
I_-(1/2)=\mathbb E_P[S_-],
\]

so both integrals are finite.

#### Lemma NP.1 — Minimum cost of selecting a prescribed mass

On either sign region, among measurable selectors \(h\in[0,1]\) with \(P\)-mass \(m\), the minimum of \(\int |S|h\,dP\) is \(I_\pm(m)\), and it is attained on the original space.

**Proof.** At \(m=0\), select nothing; at \(m=1/2\), select the entire sign region. For \(0< m<1/2\), let \(t=q_\pm(m)\). This is finite and strictly positive, and the quantile inequalities give

\[
P(0<\pm S< t)\le m\le P(0<\pm S\le t).
\]

Choose

\[
h_m=1_{\{0<\pm S< t\}}+\theta\,1_{\{\pm S=t\}},
\]

where \(\theta\in[0,1]\) makes its mass \(m\). If the tie set has zero mass, both surrounding masses already equal \(m\) and one may take \(\theta=0\).

For any competing selector \(h\) of the same mass, restricted to the sign region, the product

\[
(|S|-t)(h-h_m)
\]

is nonnegative pointwise. Since the two masses agree, integration yields

\[
\int |S|h\,dP\ge\int |S|h_m\,dP.
\]

Finally the layer-cake identity gives

\[
\int_0^m q_\pm(u)\,du
 =\int_0^\infty(m-A_\pm(t))_+\,dt
 =\int |S|h_m\,dP.
\]

The first equality follows from \(q_\pm(u)>t\) if and only if \(u>A_\pm(t)\); the second follows from the threshold construction. At \(m=1/2\), the same layer-cake formula reduces to the integrable full-side cost. The allowed randomized decision is a measurable \([0,1]\)-valued function, so a constant tie value introduces no enlarged observation space. \(\square\)

#### Theorem NP.2 — Exact frontier

For every \(0\le g\le\beta\),

\[
\boxed{D(g)=I_+\!\left(\frac{g}{2\beta}\right)
              +I_-\!\left(\frac{g}{2\beta}\right).}          \tag{NP.7}
\]

The infimum in (NP.5) is attained with exact gain \(g_0(d_g)=g\) and exact null size \(1/2\). In particular \(D(g)>0\) for \(g>0\), and

\[
D(\beta)=\mathbb E_P|S|<\infty.
\]

**Proof.** Put \(m=g/(2\beta)\). If \(g_0(d)\ge g\), (NP.3) and \(b\ge a\) imply

\[
b\ge a\ge m.
\]

Apply Lemma NP.1 separately to positive-side removals of mass \(b\) and negative-side additions of mass \(a\). Equation (NP.4) gives

\[
L_1(d)\ge(b-a)+I_+(b)+I_-(a)
       \ge I_+(m)+I_-(m),
\]

since the integrated quantiles are nondecreasing.

Conversely, select mass \(m\) of the smallest positive scores for removal, and mass \(m\) of the smallest negative absolute scores for addition, using the threshold selectors from Lemma NP.1. Define \(d_g=1-h_{+,m}\) on \(\{S>0\}\) and \(d_g=h_{-,m}\) on \(\{S<0\}\). Then \(a=b=m\). The null size is \(1/2\), the target gain is \(2\beta m=g\), and the loss is exactly \(I_+(m)+I_-(m)\). The endpoint \(g=\beta\) uses full reversal rather than an infinite threshold. Positivity for \(g>0\) follows from \(|S|>0\) almost surely. \(\square\)

### 3. Certificate cost and a boundary-margin transfer

Fix \(A>0\). A nonnegative certificate with weights \(v_0,v_1\) has regret

\[
R(v_0,v_1)=\sup_{d\in\mathcal D}
                 [v_0g_0(d)-v_1L_1(d)].
\]

Define

\[
B_A(\eta)=\inf\{v_0+v_1:v_0\ge A,\ v_1\ge0,\
                         R(v_0,v_1)\le\eta\},\qquad\eta>0.
\]

These are automatically finite-support certificates, because there are only two alternatives. Homogeneity and nonnegativity of regret permit rescaling to \(v_0=A\) without increasing cost or regret.

#### Proposition NP.3 — Exact and attained two-alternative mass formula

For every \(\eta>0\),

\[
\boxed{B_A(\eta)=A+
 \sup_{\eta/A< g\le\beta}\frac{Ag-\eta}{D(g)},}                \tag{NP.8}
\]

where the empty supremum is zero. The minimum is attained by weights \((A,t_\eta)\), with \(t_\eta\) equal to the displayed supremum.

**Proof.** Since \(L_1(d)\ge0\), a decision with \(g_0(d)\le0\) cannot give positive weighted regret. If \(g_0(d)=g>0\), its loss is at least \(D(g)\). Conversely Theorem NP.2 supplies a decision with exact gain \(g\) and exact loss \(D(g)\). Therefore

\[
R(A,t)=\max\left\{0,\sup_{0< g\le\beta}[Ag-tD(g)]\right\}.
                                                                  \tag{NP.9}
\]

The inequality \(R(A,t)\le\eta\) is equivalent to

\[
t\ge\sup_{\eta/A< g\le\beta}\frac{Ag-\eta}{D(g)}.
\]

The right side is finite: when the set is nonempty its denominators are at least \(D(\eta/A)>0\), and its numerators are at most \(A\beta\). Choosing exactly this value of \(t\) satisfies every inequality. This proves both the identity and attainment. It also proves this special case directly, without using the general minimax theorem CF.1. \(\square\)

#### Corollary NP.4 — Exact margin exponent and certificate asymptotic

Suppose, for some \(\kappa>0\) and constants \(c_+,c_->0\),

\[
A_\pm(t)\sim c_\pm t^\kappa\qquad(t\downarrow0).
                                                                  \tag{NP.10}
\]

Set \(p=1+1/\kappa\) and

\[
K=\frac{c_+^{-1/\kappa}+c_-^{-1/\kappa}}
        {(1+1/\kappa)(2\beta)^{1+1/\kappa}}.
\]

Then

\[
D(g)\sim Kg^p\qquad(g\downarrow0),                          \tag{NP.11}
\]

and, with \(C_p=(p-1)^{p-1}/p^p\),

\[
\boxed{B_A(\eta)-A
 \sim\frac{C_p}{K}A^p\eta^{1-p}
 =\frac{(2\beta)^{1+1/\kappa}A^{1+1/\kappa}}
        {(\kappa+1)^{1/\kappa}
         (c_+^{-1/\kappa}+c_-^{-1/\kappa})}
       \eta^{-1/\kappa}.}                                  \tag{NP.12}
\]

**Proof.** Squeezing \(A_\pm(t)\) between \((c_\pm-\varepsilon)t^\kappa\) and \((c_\pm+\varepsilon)t^\kappa\) for small \(t\) gives

\[
q_\pm(u)\sim (u/c_\pm)^{1/\kappa}.
\]

Integrating the same upper and lower bounds yields

\[
I_\pm(m)\sim
 \frac{c_\pm^{-1/\kappa}}{1+1/\kappa}m^{1+1/\kappa}.
\]

Equation (NP.7) proves (NP.11).

For completeness, maximization of \((Ag-\eta)/g^p\) over \(g>\eta/A\) gives the maximizer \(g=p\eta/[A(p-1)]\) and maximum \(C_pA^p\eta^{1-p}\). On a fixed small gain interval, squeeze \(D(g)\) between \((K-\varepsilon)g^p\) and \((K+\varepsilon)g^p\). Its maximizing scale tends to zero. On the complementary interval \(g\ge\gamma>0\), \(D(g)\ge D(\gamma)>0\), so the ratio in (NP.8) stays bounded; the small-gain contribution diverges as \(\eta^{1-p}\). Let \(\varepsilon\downarrow0\). This proves (NP.12), equivalently the specialization of CF.24. \(\square\)

The exponent in (NP.12) is a tolerance-to-certificate-mass exponent. No sample-size learning rate or estimation minimax assertion is being made. Under (NP.10), \(D(g)/g\to0\), so no finite certificate with \(v_0\ge A>0\) has exactly zero regret, even though every positive tolerance has an attained certificate on the same two alternatives.

### 4. Closed form for any exact monomial frontier

The following elementary calculation will be used twice. Suppose a two-alternative experiment has an individually optimal baseline at the nontarget alternative and an exact attained frontier

\[
D(g)=Kg^p\qquad(0\le g\le G),\qquad K,G>0,\quad p>1,
                                                                  \tag{NP.13}
\]

with exact-gain frontier witnesses. Define

\[
\eta_c=AG\,\frac{p-1}{p}.
\]

Then Proposition NP.3's proof applies verbatim and gives

\[
\boxed{
B_A(\eta)-A=
\begin{cases}
\displaystyle\frac{(p-1)^{p-1}}{p^pK}
                 A^p\eta^{1-p},&0<\eta\le\eta_c,\\[6pt]
\displaystyle\frac{AG-\eta}{KG^p},
                 &\eta_c<\eta< AG,\\[6pt]
0,&\eta\ge AG.
\end{cases}}                                                \tag{NP.14}
\]

For the first range the maximizing gain is \(g_\eta=p\eta/[A(p-1)]\). For the middle range it is \(G\). Both branches agree at \(\eta_c\); at \(AG\), the middle branch reaches zero. The two weights \((A,B_A(\eta)-A)\) attain the displayed cost.

Indeed differentiation gives

\[
\frac{d}{dg}\frac{Ag-\eta}{Kg^p}
=\frac{p\eta-A(p-1)g}{Kg^{p+1}},
\]

which proves all the assertions including the transition. The lower gain boundary is \(g>\eta/A\); the critical point is strictly above it whenever the set is nonempty.

### 5. An exact family with arbitrarily high contact order

Let \(P\) be uniform on \([-1,1]\), and take

\[
S(x)=c\,\operatorname{sign}(x)|x|^r,\qquad
0< c<1,\quad r>0,\quad0<\beta<1.
\]

The two likelihood ratios are

\[
R_1(x)=1+c\,\operatorname{sign}(x)|x|^r,\qquad
R_0(x)=1-\beta\,\operatorname{sign}(x).
\]

They integrate to one and are bounded above and bounded away from zero. The baseline is \(d^\star(x)=1_{\{x>0\}}\).

Here

\[
A_\pm(t)=\frac12\min\{(t/c)^{1/r},1\},\qquad
q_\pm(u)=c(2u)^r.
\]

Consequently Theorem NP.2 gives the exact full-range formula

\[
\boxed{D(g)=\frac{c}{r+1}\left(\frac g\beta\right)^{r+1},
\qquad0\le g\le\beta.}                                     \tag{NP.15}
\]

A frontier witness reverses \(d^\star\) on \(\{|x|\le g/\beta\}\) and leaves it unchanged elsewhere. The endpoints of this interval have \(P\)-mass zero. This swaps equal \(P\)-masses on the two sides, preserves the null size, and gives exactly the stated gain and loss.

Thus \(G=\beta\), \(p=r+1\), and \(K=c/[(r+1)\beta^{r+1}]\). Formula (NP.14) becomes

\[
\boxed{
B_A(\eta)-A=
\begin{cases}
\displaystyle
\frac{\beta^{r+1}r^r A^{r+1}}
     {c(r+1)^r\eta^r},
 &0<\eta\le\displaystyle\frac{Ar\beta}{r+1},\\[8pt]
\displaystyle\frac{(r+1)(A\beta-\eta)}c,
 &\displaystyle\frac{Ar\beta}{r+1}<\eta< A\beta,\\[6pt]
0,&\eta\ge A\beta.
\end{cases}}                                                \tag{NP.16}
\]

Every positive-tolerance minimum is attained with two weights. The low-tolerance maximizing gain is

\[
g_\eta=\frac{(r+1)\eta}{Ar}.
\]

#### Direct regret calculation

There is an additional independent calculation of the finite certificate. For weights \((A,t)\), optimizing the symmetric swap interval gives

\[
R(A,t)=
\begin{cases}
\displaystyle A\beta-\frac{ct}{r+1},
 &0\le t\le A\beta/c,\\[6pt]
\displaystyle\frac r{r+1}A\beta
       \left(\frac{A\beta}{ct}\right)^{1/r},
 &t\ge A\beta/c.
\end{cases}                                                 \tag{NP.17}
\]

One can derive this from (NP.9) by maximizing
\(A\beta h-tc h^{r+1}/(r+1)\) over \(0\le h\le1\). Its maximizing interval width is \(h=1\) in the first range and \(h=(A\beta/(ct))^{1/r}\) in the second. Solving \(R(A,t)\le\eta\) reproduces (NP.16), including the transition \(t=A\beta/c\).

The case \(r=1,c=\beta=1/2\), after the change of coordinates \(x=2u-1\), is the linear-score counterexample already present in Appendix L, Section 4. It is not counted as a new unsupported-scalarization example here. Equations (NP.15)–(NP.17) quantify the entire frontier and certificate cost and extend the calculation to every \(r>0\).

### 6. A two-score class with smooth polynomial special cases

The target likelihood need not jump at the decision boundary. Retain the uniform null on \([-1,1]\), and let

\[
R_1(x)=1+c\,\operatorname{sign}(x)|x|^r,\qquad
R_0(x)=1-\beta\,\operatorname{sign}(x)|x|^\sigma,
\qquad0\le\sigma< r,\quad0< c,\beta<1.                        \tag{NP.18}
\]

At \(\sigma=0\), define the value at zero arbitrarily; this is a \(P\)-null point. Both likelihoods integrate to one, are bounded away from zero, and \(d^\star=1_{\{x>0\}}\) remains the unique \(Q_1\)-power maximizer. The exponent \(\sigma\) is distinct from the score variable \(S\) in Sections 1–3.

#### Theorem NP.5 — Exact weighted-boundary frontier

For the model (NP.18), the maximum target gain and exact full-safe-class frontier are

\[
G=\frac{\beta}{\sigma+1},\qquad
\boxed{D(g)=\frac c{r+1}
       \left(\frac{(\sigma+1)g}{\beta}\right)^{(r+1)/(\sigma+1)},
       \quad0\le g\le G.}                                  \tag{NP.19}
\]

These frontiers are attained by symmetric interval swaps on the original observation space. Formula (NP.14) gives the exact attained certificate cost with

\[
p=\frac{r+1}{\sigma+1}>1,\qquad
K=\frac c{r+1}\left(\frac{\sigma+1}{\beta}\right)^p.
                                                                  \tag{NP.20}
\]

**Proof.** For \(u\in(0,1)\), write

\[
a(u)=d(-u),\qquad b(u)=1-d(u),\qquad k(u)=\frac{a(u)+b(u)}2.
\]

The null budget slack is

\[
\delta=\frac12-\mathbb E_Pd
       =\frac12\int_0^1[b(u)-a(u)]\,du\ge0.
\]

Expansion of the two powers yields

\[
g_0(d)=-\delta+\beta\int_0^1u^\sigma k(u)\,du,\qquad
L_1(d)=\delta+c\int_0^1u^r k(u)\,du.                        \tag{NP.21}
\]

Replace the decision by \(\widetilde d(-u)=k(u)\) and \(\widetilde d(u)=1-k(u)\). Since \(0\le k\le1\), this is a permitted decision. It has exact null size \(1/2\); its target gain increases by \(\delta\), and its \(Q_1\)-loss decreases by \(\delta\). Therefore the infimum over the entire original safe class equals

\[
\inf_{0\le k\le1}
 \left\{c\int_0^1u^r k(u)\,du:
           \beta\int_0^1u^\sigma k(u)\,du\ge g\right\}.
                                                                  \tag{NP.22}
\]

In particular the maximum gain is \(G=\beta/(\sigma+1)\), attained by \(k=1\).

For \(0< g\le G\), put

\[
h=\left(\frac{(\sigma+1)g}{\beta}\right)^{1/(\sigma+1)}
\in(0,1].
\]

Under the measure \(u^\sigma\,du\), the cost per unit of selected mass is \(u^{r-\sigma}\), strictly increasing in \(u\). The minimizing selector is \(k_h=1_{[0,h]}\). An elementary verification, also allowing competitors with greater target gain, is

\[
\begin{split}
\int_0^1u^r(k-k_h)\,du
={}&\int_0^1u^\sigma
   (u^{r-\sigma}-h^{r-\sigma})(k-k_h)\,du\\
 &+h^{r-\sigma}\int_0^1u^\sigma(k-k_h)\,du
\ge0.
\end{split}
\]

The first integrand is nonnegative on both sides of \(h\), and the second integral is nonnegative by the gain constraint. The selector \(k_h\) has exact gain \(g\) and loss \(ch^{r+1}/(r+1)\). The case \(g=0\) uses \(k=0\). This proves (NP.19), exact-gain attainment, and applicability of Proposition NP.3 and formula (NP.14). \(\square\)

#### Direct regret formula for the two-score class

For any nonnegative weights \((A,t)\), the symmetrization above increases the weighted objective by \((A+t)\delta\). Thus it is also valid for computing regret, not only the frontier. The remaining objective is

\[
\int_0^1[A\beta u^\sigma-tc u^r]\,k(u)\,du.
\]

Its maximizer is the interval \(k=1_{[0,h]}\) with

\[
h=\min\left\{1,\left(\frac{A\beta}{ct}\right)^{1/(r-\sigma)}\right\}
\]

when \(t>0\), and \(h=1\) when \(t=0\). Consequently

\[
R(A,t)=
\begin{cases}
\displaystyle AG-\frac{ct}{r+1},
 &0\le t\le A\beta/c,\\[6pt]
\displaystyle AG\frac{p-1}{p}
       \left(\frac{A\beta}{ct}\right)^{1/(p-1)},
 &t\ge A\beta/c.
\end{cases}                                                 \tag{NP.23}
\]

This directly confirms the constants and finite attainment asserted through (NP.14).

#### Polynomial example

Taking \(r=3,\sigma=1\) gives the ordinary smooth likelihood ratios

\[
R_1(x)=1+cx^3,\qquad R_0(x)=1-\beta x.
\]

Both are polynomials and strictly positive throughout \([-1,1]\). The exact formulas reduce to

\[
G=\beta/2,\qquad D(g)=\frac c{\beta^2}g^2
       \quad(0\le g\le\beta/2),                            \tag{NP.24}
\]

and

\[
\boxed{
B_A(\eta)-A=
\begin{cases}
\displaystyle\frac{A^2\beta^2}{4c\eta},
 &0<\eta\le A\beta/4,\\[6pt]
\displaystyle\frac{2A\beta-4\eta}{c},
 &A\beta/4<\eta< A\beta/2,\\[6pt]
0,&\eta\ge A\beta/2.
\end{cases}}                                                \tag{NP.25}
\]

This is a two-alternative, bounded positive density model. Its diverging certificate mass is caused by contact of the two power objectives at the decision boundary; it does not depend on infinitely many alternatives, a recursive construction, or an unbounded likelihood ratio.

More generally, positive odd integers \(r>\sigma\) in (NP.18) give polynomial likelihoods. These exact examples still use only two alternatives and a single loss.

### 7. Scope and attribution

The foundational ingredients are classical:

1. The Neyman–Pearson comparison and uniqueness argument concern the classical most-powerful-test problem. See J. Neyman and E. S. Pearson, “On the Problem of the Most Efficient Tests of Statistical Hypotheses,” *Philosophical Transactions of the Royal Society A* 231 (1933), 289–337, DOI <https://doi.org/10.1098/rsta.1933.0009>. Here the needed conclusion is proved directly in (NP.4).
2. Selecting the lowest costs with a fractional threshold tie is the classical rearrangement or bathtub principle. See E. H. Lieb and M. Loss, *Analysis*, second edition, AMS (2001), Theorem 1.14. The authors' book-resource page is <https://loss.math.gatech.edu/Analysis.html>. Lemma NP.1 and the weighted inequality after (NP.22) give the full elementary proofs needed here.
3. Boundary-mass or margin conditions are established tools in classification theory. One primary comparison is A. B. Tsybakov, “Optimal aggregation of classifiers in statistical learning,” *Annals of Statistics* 32(1) (2004), 135–166, DOI <https://doi.org/10.1214/aos/1079120131>. The present condition (NP.10) is stated exactly, rather than identified without proof with every classical margin convention. This note studies a fixed experiment's power geometry and certificate tolerance, not statistical estimation from \(n\) observations.
4. The relation between the power-deficit frontier and finite positive certificate mass is Theorem CF.1 in Part D and its asymptotic formula CF.24. For the present two-alternative classes, (NP.9) additionally proves the required identity directly and establishes actual finite attainment.
5. The linear-score case noted after (NP.17) preserves and quantifies the earlier counterexample; that example's prior existence is not omitted.

Two closer margin comparisons are Xin Tong, *A Plug-in Approach to Neyman–Pearson Classification*, JMLR 14 (2013), 3011–3040, [Definition 2 and Proposition 1](https://www.jmlr.org/papers/volume14/tong13a/tong13a.pdf), and Audibert and Tsybakov, *Fast learning rates for plug-in classifiers*, Annals of Statistics 35 (2007), 608–633, [DOI 10.1214/009053606000001217](https://doi.org/10.1214/009053606000001217), Lemma 6.1. They already relate boundary mass, disagreement and excess risk; Tong treats the Neyman–Pearson setting directly. The margin power law is inherited. The statements above concern the exact attained frontier and its translation into ordinary certificate mass, rather than a new margin principle.

The permitted randomized decisions matter at score atoms. Replacing them by deterministic tests can prevent prescribed masses from being selected and invalidate the exact formula. The absence of mass at the NP boundary matters for uniqueness. Balanced sign probabilities and the displayed two-sided target likelihoods matter for the equal-mass formula. Finally, the common-exponent assumption in (NP.10) supplies the stated constant; it is not asserted for arbitrary one-sided bounds.

All principal formulas are proved for the entire safe class, including competitors with unused null budget. The exact endpoint gains, finite endpoint quantile integrals, positive-tolerance certificate attainment, and zero-tolerance obstruction have been accounted for.

---

# Appendix A. Complete simple-hypothesis results and full proofs

## Abstract

Post-hoc testing controls the expected worst loss over a menu of type-I losses, while constant-scenario admissibility compares power at each fixed loss. Chugg, Lardy, Ramdas and Grünwald ask for a complete classification of admissible randomized families and conjecture admissibility of compatible finite mixtures of Neyman–Pearson e-values. We give a necessary-and-sufficient classification for equivalent simple hypotheses on a standard Borel space. The loss menu may be arbitrary, bounded or unbounded, and the likelihood-ratio distribution may have atoms. After canonicalization and a sharp risk budget, the classification consists of three conditions: equality in conditional cap Jensen inequalities, a nondecreasing conditional mean as a function of the likelihood ratio, and at most one likelihood-ratio level in the interior of each gap of the closed loss menu. A quantile proof handles unbounded menus without assuming a finite alternative expectation of the e-variable. For a finite menu of size k, every admissible power class has an explicit representative that is a convex mixture of at most k standard Neyman–Pearson e-values. Ordered compatible mixture platforms are sufficient, including tie randomization. Section 9 gives an exact minimum-risk formula for dominating any benchmark envelope, attainment on the original experiment, and a one-parameter construction of an admissible majorant of every safe family. The finite rational construction is exact and does not require an iterative sequence of local exchanges. Exact counterexamples distinguish continuity of the data law from absence of likelihood-ratio atoms, and show why mixture ordering and the choice of tie representative matter.

Classical rearrangement, cap duality, inverse utility, and Neyman–Pearson theory are not claimed as new.

## 1. Problem and scope

Let P and Q be equivalent probability measures on a standard Borel measurable space. The null is P, the alternative is Q, and

$$
R=\frac{dQ}{dP},\qquad 0< R<\infty\quad P\text{-a.s.},\qquad \mathbb E_P R=1.
$$

Let $L\subset(0,\infty)$ be a nonempty menu of finite losses, and put $M=\sup L$. Except in the boundary discussion below, assume $M>1$; $M=\infty$ is allowed. A randomized family is a collection of measurable functions $\delta_\ell:\Omega\to[0,1]$, indexed by $\ell\in L$, whose pointwise envelope

$$
E_\delta=\sup_{\ell\in L}\ell\delta_\ell
$$

is measurable. The family is safe if $\mathbb E_P E_\delta\le1$. If joint measurability is desired, all constructed competitors have it on the loss menu with its trace Borel structure. We use the envelope constraint itself; no measurable-selection theorem identifying it with a different scenario definition is needed.

The power at loss $\ell$ is $\pi_\delta(\ell)=\mathbb E_Q\delta_\ell$. A safe family $\psi$ strictly dominates $\delta$ if its power is no smaller at every $\ell\in L$ and is strictly larger at at least one fixed loss. A safe family is **C-admissible** if no such $\psi$ exists. Two families are **power-equivalent** if all these powers agree. The C in C-admissibility refers to constant loss scenarios in the power comparison, not to a relaxation of the null risk constraint.

The source problem is [1, §5.3 and §6]. Its arXiv version is 2508.00770v3, 19 January 2026; the published article is *International Journal of Approximate Reasoning* 191 (2026), 109634. The published §5.3, after Lemmas 5.1–5.2, asks for the randomized classification and presents the finite-mixture question as Eq. (20). We work in its simple-null/simple-alternative setting, make likelihood-ratio atoms explicit, and prove the required directions independently.

General concave-utility optimization and inverse utility have substantial prior theory [2,3]. Beare [4, Proposition 2.1 and Appendix A] also treats rearrangement and second-order stochastic-dominance cost comparisons without atomlessness, bounded pricing kernels, or integrable payoffs. Thus neither inverse utility nor the atom-inclusive unbounded rearrangement argument is new here. The contribution is the exact sparse-menu normal form and its equality classes, together with the finite constructive representation. The unrestricted-menu proof supplies the required justification for this classification using those classical tools.

### 1.1 Notation and conventions

For a nonnegative random variable X define its cap curve

$$
C_X(t)=\mathbb E_Q\min(X,t),\qquad t\ge0.
$$

Every cap is bounded, even when $\mathbb E_Q X=\infty$. For $0\le E\le M$ with $\mathbb E_P E\le1$, the **canonical family** is

$$
\delta^E_\ell=\min(E/\ell,1).
$$

Its envelope is E and its power is $C_E(\ell)/\ell$. With $M=\infty$, the condition $E\le M$ has no additional content; integrability under P still makes E finite almost surely.

Set

$$
D=\overline{\{0\}\cup L}\subset[0,M].
$$

A **menu gap** is a component $(a,b)$ of $(0,M)\setminus D$, including a possible initial gap $(0,b)$. Gaps are countable in number. Every gap has finite endpoints: if M is finite it belongs to D, and otherwise D is unbounded. For finite $t\in[0,M]$, let

$$
a_D(t)=\max(D\cap[0,t]),\qquad b_D(t)=\min(D\cap[t,\infty)).
$$

Both exist. At $t\in D$ they equal t; in a gap they are its endpoints. Conditional expectations and equalities are understood up to null sets. An equality asserted for every fixed loss initially permits a loss-dependent null set; common null sets are obtained only when explicitly justified by countable density.

## 2. The complete classification

**Theorem 1 (complete normal form).** In the setting of §1 with $M>1$, let $\delta$ be safe, let $E=E_\delta$, and write

$$
f(R)=\mathbb E_P[E\mid R].
$$

Then $\delta$ is C-admissible if and only if all the following conditions hold.

1. **Canonical and sharp.** For each fixed $\ell\in L$, $\delta_\ell=\min(E/\ell,1)$ almost surely, and $\mathbb E_P E=1$.
2. **J: cap equality.** For every $\ell\in L$,
   $$\mathbb E_P[\min(E,\ell)\mid R]=\min(f(R),\ell)\quad\text{a.s.}$$
   Equivalently,
   $$a_D(f(R))\le E\le b_D(f(R))\quad\text{a.s.}$$
3. **O: likelihood order.** The conditional mean f has a nondecreasing Borel version as a function of R on a set of full likelihood-ratio law.
4. **G: one likelihood level per gap.** For each menu gap $(a,b)$, either $P(a< f(R)< b)=0$, or there is a number $r_{a,b}>0$ such that
   $$P(a< f(R)< b,\ R\ne r_{a,b})=0.$$

These are structural conditions on the given family, rather than a restatement involving all possible competitors. In O, one may equivalently use a nondecreasing Borel map into $[0,\infty]$ that is finite at R almost surely. A globally finite extension on all positive real arguments is not required: f may diverge toward a finite essential upper endpoint of R. Under J, replacing E by $f(R)$ preserves every menu power and preserves the risk budget. Nontrivial variation of E after conditioning on R is possible only inside one closed menu gap, and G confines such interior conditional means to likelihood-ratio atoms. There are at most countably many such atoms relevant to the gaps.

**Corollary 2 (atomless likelihood-ratio law).** If the distribution of R under P has no atoms, Theorem 1 reduces to canonicality, sharpness, and

$$
E=f(R)\quad\text{a.s.},\qquad f\text{ nondecreasing},\qquad E\in D\quad\text{a.s.}
$$

Indeed G removes every gap interior, since the gaps are countable, and J then forces $E=f(R)$. Conversely these conditions imply J, O and G. This is a condition on the distribution of R. Continuity of the observations' distribution does not imply it; §7 gives explicit examples.

**Boundary $M\le1$.** The family $\delta_\ell=1$ is safe. A family is C-admissible exactly when it has power one at each fixed loss, equivalently $\delta_\ell=1$ almost surely for every fixed loss. In particular budget sharpness at one must not be imposed when $M<1$.

## 3. Necessity and constructive improvements

### 3.1 Canonicalization, sharpness, and closing the menu

For each loss, $\delta_\ell\le\min(E_\delta/\ell,1)$ pointwise. The canonical envelope family is safe and weakly improves every power. If strict inequality holds on a positive-P set for any fixed loss, equivalence of P and Q gives a strict power improvement. Thus admissibility implies canonicality. The bound $E_\delta\le M$ follows directly from $\delta_\ell\le1$.

Suppose $c=\mathbb E_P E<1$. If M is finite, put

$$
F=(1-\eta)E+\eta M,\qquad \eta=\frac{1-c}{M-c}\in(0,1).
$$

Then $0\le F\le M$, $\mathbb E_P F=1$, and $F>E$ whenever $E< M$. This event has positive probability because $c<1< M$. Choose a countable subset of L cofinal at M. The union of its events $\{E<\ell\}$ is $\{E< M\}$, so one fixed loss has positive probability of strict cap improvement. If $M=\infty$, use $F=E+1-c$ and an unbounded sequence in L. This proves sharpness without taking an uncountable union of null events.

The inequality

$$
|C_X(s)-C_X(t)|\le|s-t|
$$

extends weak comparisons from L to D. A strict comparison at a positive point of D persists at a nearby original loss. Adding the zero cap changes nothing. We may therefore use menu endpoints in proofs without silently enlarging the admissibility order.

### 3.2 Conditional Jensen and the bracket

For a fixed loss define

$$
A_\ell=\mathbb E_P[(\ell-E)_+\mid R],\qquad
B_\ell=\mathbb E_P[(E-\ell)_+\mid R].
$$

Both are finite almost surely. Since $f-\ell=B_\ell-A_\ell$,

$$
\min(f,\ell)-\mathbb E_P[\min(E,\ell)\mid R]
=\min(A_\ell,B_\ell)\ge0. \tag{1}
$$

Multiplication by R and integration show $C_f(\ell)\ge C_E(\ell)$. If (1) is positive on a positive-P set for one loss, the improvement is strict because $R>0$. The competitor f has the same P budget. Thus J is necessary.

For completeness, J has exactly the bracket interpretation in Theorem 1. Take a countable dense subset of L, and choose common versions of its conditional caps. Conditional cap functions are 1-Lipschitz in the loss, so the equalities extend to all finite points of D on one full-measure set of conditional laws. At a point $f\in D$, equality at loss f and mean f force $E=f$ conditionally almost surely. If $f\in(a,b)$, equality at a forces $E\ge a$ (unless $a=0$, when this is automatic), and equality at b forces $E\le b$. Conversely, on $[a,b]$ every menu cap is affine, so conditional averaging preserves it. This proves both directions, including endpoints that are limits rather than members of L.

Conditioning under P or Q given R gives the same conditional law: for any nonnegative Y,

$$
\mathbb E_Q[Y\mid R]=\frac{\mathbb E_P[RY\mid R]}R
=\mathbb E_P[Y\mid R]. \tag{2}
$$

Equation (2), or its bounded version, also proves power equivalence of E and f under J.

### 3.3 An exchange proves likelihood order

After J, it suffices to improve f. Suppose there are positive-P sets A and B and constants $0< r_-< r_+<\infty$ and $u>v\ge0$ such that

$$
R\le r_-\text{ on A},\quad R\ge r_+\text{ on B},\quad
f\ge u\text{ on A},\quad f\le v\text{ on B}.
$$

The sets may be chosen with bounded R by further restriction. Take $\varepsilon>0$ so small that

$$
t=\varepsilon/P(A),\quad s=\varepsilon/P(B),\qquad t+s< u-v,
$$

and set $g=f-t\mathbf1_A+s\mathbf1_B$. The budget is unchanged; nonnegativity and the finite-M upper bound are preserved. For $\ell\le v+s$, the donor cap on A is unchanged and the recipient cap cannot decrease. For $\ell>v+s$, the recipient cap increases by exactly s on B, while the donor cap decreases by at most t on A. Therefore

$$
C_g(\ell)-C_f(\ell)\ge\varepsilon(r_+-r_-)>0
\qquad(\ell>v+s). \tag{3}
$$

Some loss in L exceeds $v+s$, since $v+s< u\le M$. This is a strict dominator.

Why does failure of a monotone version provide these sets? If the product of the likelihood-ratio law with itself gives positive measure to $\{r< s, f(r)>f(s)\}$, rationally separated rectangles provide A, B, u and v as above. Otherwise, for each rational c the set $\{f>c\}$ is, up to null sets, an upper ray in R: a positive lower part of this set and a positive higher part of its complement would be a product inversion. Its possible boundary atom has a single membership because f is a function of R. Taking the countable collection of rational upper-level sets yields a nondecreasing Borel version. This proves O.

### 3.4 An exchange inside a menu gap

Suppose G fails for a gap $(a,b)$. The R-law on $\{a< f< b\}$ is not concentrated at one point. Choose positive-P subsets A and B at separated likelihood levels $R\le r_-< r_+\le R$, both with f bounded away from a and b. With sufficiently small $\varepsilon>0$, the same transfer

$$g=f-\varepsilon\mathbf1_A/P(A)+\varepsilon\mathbf1_B/P(B)$$

keeps both allocations in $[a,b]$ and preserves P risk. No menu loss lies in $(a,b)$. For $\ell\le a$ all affected caps are unchanged; for $\ell\ge b$ their Q difference is at least $\varepsilon(r_+-r_-)>0$. There is an original loss at least b: otherwise b could not be a closure point above the gap. Hence g strictly dominates. This proves G and completes necessity.

These arguments provide explicit improvements when a condition fails. They never compare two infinite alternative expectations of an uncapped variable.

## 4. Sufficiency for arbitrary menus

We prove the remaining direction of Theorem 1. The proof uses bounded caps and nonnegative integrals; in particular it does not assume $\mathbb E_Q E<\infty$.

### 4.1 An endpoint lift preserving all menu powers

Introduce an independent uniform variable U on an auxiliary product space, extending P and Q by the same uniform law. This is only a proof device; an implemented test on the original space is not required to have a new random input. If $f(R)\in D$, set $Z=f(R)$. If $f(R)=t\in(a,b)$, set

$$
Z=\begin{cases}
a,&U\le(b-t)/(b-a),\\
b,&U>(b-t)/(b-a).
\end{cases} \tag{4}
$$

The endpoints are finite. Countability of the gaps makes this construction measurable. It satisfies $Z\in D$ and $\mathbb E_P[Z\mid R]=f(R)$, so $\mathbb E_P Z=1$. Since each menu cap is affine between a and b, J and (2) give

$$
C_Z(\ell)=C_f(\ell)=C_E(\ell),\qquad \ell\in L. \tag{5}
$$

Moreover Z and R are weakly comonotone. For two distinct likelihood levels, O orders the two means. The closed bracket intervals of different gaps, or of a gap and an outside D point, are ordered. The only possible crossing of such intervals would put the two means in the same gap; G excludes this except on a null set. Equal R values cause no inversion. Thus for two independent copies,

$$
(R_1-R_2)(Z_1-Z_2)\ge0\quad\text{a.s.} \tag{6}
$$

### 4.2 Extending a competitor's cap dominance

Let a safe competitor dominate the original family. Replace it by its canonical envelope F, which preserves safety and any strict improvement. Work with F on the same product space, ignoring U. We have $C_F(\ell)\ge C_Z(\ell)$ on L and hence on D.

Because $Z\in D$, its cap curve is affine on each gap $(a,b)$. The concave function $C_F$ lies no lower at both endpoints, so it lies no lower throughout the gap. Both curves vanish at zero. If M is finite, $C_Z$ is constant beyond M while $C_F$ is nondecreasing. Consequently

$$
C_F(t)\ge C_Z(t)\qquad(t\ge0). \tag{7}
$$

### 4.3 Lower quantiles and a rearrangement cost

For a nonnegative, almost surely finite X under Q, let $q_X(p)$ denote its nondecreasing lower quantile, $0< p<1$, and let

$$
A_X(p)=\int_0^p q_X(u)\,du.
$$

This is finite for every $p<1$ and is locally absolutely continuous. Direct integration of the quantile representation of a cap gives

$$
A_X(p)=\sup_{t\ge0}\{C_X(t)-(1-p)t\}. \tag{8}
$$

To verify (8), split the cap integral at p. For any t, the expression is at most $\int_0^p q_X$; choosing a p-quantile for t gives equality. At an atom the same choice still works because the quantile is constant through the atom's interval. By (7),

$$
H(p):=A_F(p)-A_Z(p)\ge0,\qquad0< p<1. \tag{9}
$$

Let $\xi=1/R=dP/dQ$, and let $w(p)=q_\xi(1-p)$, with a nonincreasing representative. It is positive and finite at every interior point. The lower rearrangement inequality is

$$
\mathbb E_P F=\mathbb E_Q[\xi F]
\ge I(F):=\int_0^1w(p)q_F(p)\,dp. \tag{10}
$$

Here is a proof sufficient for our use. The layer-cake expression for the product is the integral over positive s,t of $Q(\xi>s,F>t)$. This intersection is at least $[Q(\xi>s)+Q(F>t)-1]_+$. Coupling a decreasing quantile of $\xi$ with an increasing quantile of F attains this lower bound at every s,t. Tonelli applies to these nonnegative integrands, which proves (10), even for an infinite cost. By (6), the actual pair $(\xi,Z)$ is already oppositely ordered. Its upper-level events have the extremal intersection just used: otherwise positive mass in both $\{\xi>s,Z>t\}$ and $\{\xi\le s,Z\le t\}$ would give two independent samples with a strict order inversion. Thus equality holds for Z, including ties:

$$
I(Z)=\mathbb E_P Z=1. \tag{11}
$$

### 4.4 The Stieltjes identity and endpoint control

Write $w_*=\lim_{p\uparrow1}w(p)\ge0$ and let $\nu=-dw$ be the nonnegative Stieltjes measure of its decreasing part on $(0,1)$. Values at individual discontinuities do not affect the integrals. Tonelli gives

$$
I(X)=w_*\int_0^1q_X(p)\,dp+
\int_{(0,1)}A_X(t)\,\nu(dt). \tag{12}
$$

If $w_*=0$, the first term is omitted; no product $0\cdot\infty$ is used. If $w_*>0$ and I(X) is finite, the ordinary Q expectation of X is finite. Equations (9)–(12) and the risk bound give

$$
1\ge\mathbb E_P F\ge I(F)\ge I(Z)=1. \tag{13}
$$

Thus all inequalities are equalities. Both Stieltjes integrals in (12) are now finite, so their difference is legitimate and $H=0$ $\nu$-almost everywhere. Continuity of H on $(0,1)$ implies

$$
H=0\text{ on }K:=\operatorname{supp}\nu. \tag{14}
$$

Also $H(0)=0$, interpreted by continuity from the right. If $w_*>0$, equality of the finite first terms gives $H(1)=0$ as well. These endpoint statements matter when the likelihood ratio has an extreme atom.

### 4.5 Flat weight intervals exclude strict menu improvement

The complement of K in $(0,1)$ is a countable union of disjoint open intervals I. On each such interval w is a finite positive constant, so I corresponds to one atom of the likelihood-ratio distribution under Q. The endpoints of I have H equal to zero: interior endpoints lie in K; an endpoint at zero uses $H(0)=0$; and an interval reaching one has a positive constant weight $w_*>0$, so $H(1)=0$ is available.

On such an I, the quantile $q_Z$ is either a single constant or two adjacent menu endpoints a,b from (4). Indeed the extremal joint law in the preceding layer-cake argument is represented by the pair of quantiles $(w(p),q_Z(p))$ with uniform p. Restricting p to a constant-w interval gives precisely the conditional distribution at the corresponding likelihood atom. That conditional distribution was either a point mass or the two-point law (4).

In the constant case, $A_Z$ is affine on I, whereas $A_F$ is convex. Hence H is convex, nonnegative, and zero at both endpoints; it vanishes throughout I.

In the two-endpoint case, $q_Z$ first equals a and then b, with both portions positive. Near the left endpoint, $H\ge0$ and $H=0$ at the endpoint imply that the right-hand slope of $A_F$ cannot be below a; monotonicity of $q_F$ then implies $q_F\ge a$ almost everywhere on I. The corresponding argument from the right endpoint gives $q_F\le b$. Equivalently, if $q_F< a$ on a positive initial interval, H would immediately be negative; if $q_F>b$ on a positive final interval, integrating back from its zero terminal value would make H negative. Equality of H at the two endpoints also gives

$$
\int_I q_F(p)\,dp=\int_I q_Z(p)\,dp.
$$

Every menu loss is at most a or at least b. Its cap is therefore affine on $[a,b]$, and the two cap integrals over I agree.

On K, the locally absolutely continuous function H is identically zero, so its derivative is zero almost everywhere on K. Thus $q_F=q_Z$ almost everywhere there. Combining K with the countably many flat intervals, and using bounded caps, yields

$$
C_F(\ell)=C_Z(\ell)=C_E(\ell),\qquad\ell\in L. \tag{15}
$$

The original competitor has no more power than its canonical envelope F. Equation (15) excludes a strict improvement at any menu loss and completes the proof of Theorem 1.

## 5. Finite menus: a constructive complete class

**Theorem 3 (at most k Neyman–Pearson components).** Let $L=\{\ell_1<\cdots<\ell_k\}$ with $\ell_k>1$. Every C-admissible power class has a representative $f(R)$ which is a convex mixture of at most k sharp standard Neyman–Pearson e-values. The component losses need not belong to the original menu.

**Proof.** Put $\ell_0=0$, $d_j=\ell_j-\ell_{j-1}$ and

$$
\theta_j(R)=\min\left(1,\max\left(0,
\frac{f(R)-\ell_{j-1}}{d_j}\right)\right),\qquad
p_j=\mathbb E_P\theta_j. \tag{16}
$$

O makes each $\theta_j$ nondecreasing. G says that an intermediate value strictly between zero and one occurs at at most one likelihood level. Thus $\theta_j$ is a standard threshold rule

$$
\theta_j(R)=\mathbf1\{R>\tau_j\}+\gamma_j\mathbf1\{R=\tau_j\}
\quad\text{a.s.}, \tag{17}
$$

with a constant tie coefficient $\gamma_j\in[0,1]$; the identically zero and identically one rules are included. To justify threshold existence even across gaps in the support of R, take the common boundary between the almost-sure lower zero set and upper one set. If the intermediate set is nonempty its sole likelihood value is the boundary. When it is empty, any separating boundary gives the same rule almost surely. The Neyman–Pearson inequality follows directly from $(R-\tau_j)(\varphi-\theta_j)\le0$ for any competitor $0\le\varphi\le1$, together with $\mathbb E_P\varphi\le p_j$; equivalently these are most powerful level-$p_j$ tests.

The layer identity $f=\sum_{j=1}^k d_j\theta_j$ is pointwise. Delete terms with $p_j=0$ and define

$$
Z_j=\theta_j/p_j,\qquad \lambda_j=d_jp_j.
$$

Then $\mathbb E_P Z_j=1$, $\lambda_j>0$, and

$$
f=\sum_{j:p_j>0}\lambda_jZ_j,\qquad
\sum_j\lambda_j=\mathbb E_P f=1. \tag{18}
$$

J makes f power-equivalent to the original envelope. This proves the result. If $p_j=1$, $Z_j=1$ is the constant rule. Its nominal loss is $1/p_j=1$; for other components the nominal loss is $1/p_j>1$. These nominal losses may fall outside L, so (18) is not a closure theorem using only components indexed by the original menu. Nor does it say that every arbitrary mixture is admissible. The ordering and menu conditions remain essential. □

**Finite certification.** For a finite rational experiment, group states having equal $R_i=q_i/p_i$ and compute their P-conditional means f. J says that every E value in a group lies between the adjacent D endpoints around its mean. O is a sorted-mean check. G says that no two distinct likelihood groups have means strictly inside the same menu gap. The reference implementation uses direct exact checks; it does not claim an optimized running time. The exchanges in §3 return an exact rational strict dominator whenever a normal-form condition fails. The accompanying implementation supplies independently checkable risk and power differences, not merely a Boolean answer.

## 6. Compatible finite mixtures

For a nominal loss $b_i\ge1$, write a sharp standard Neyman–Pearson e-variable as

$$
E_i=b_i\left(\mathbf1\{R>\tau_i\}+
\gamma_i\mathbf1\{R=\tau_i\}\right),\qquad
\mathbb E_P E_i=1, \tag{19}
$$

where $\gamma_i$ is constant on the tie atom. The case $b_i=1$ can be represented by $\tau_i=0$ and the all-one test. Take positive weights $\alpha_i$ summing to one, and let $h=\sum_i\alpha_iE_i$. Group equal thresholds and sort the distinct thresholds increasingly. For each threshold group j define its cumulative full height

$$
S_j=\sum_{i:\tau_i\le\tau^{(j)}}\alpha_i b_i. \tag{20}
$$

**Theorem 4 (ordered-platform mixture sufficiency).** If every $S_j$ belongs to D and $h\le M$ almost surely, then the canonical family generated by h is C-admissible. In particular the upper bound is automatic if every component loss $b_i$ belongs to L. Actual values of h on tie atoms need not belong to D.

**Proof.** Sharpness and O follow from (19). J is automatic because h is a function of R. Away from thresholds, h equals a cumulative height and thus lies in D. At a threshold it lies between the preceding and current full heights, both in D. Two distinct thresholds cannot have interior outputs in the same menu gap: one of the intervening cumulative heights would lie in that gap, contradicting its membership in D. Thus G holds, and Theorem 1 applies. The constant threshold-zero block is already a D height and causes no exception. □

This establishes the intended compatible finite-mixture conclusion of [1] with explicit ordering, arbitrary positive weights, and likelihood-ratio atoms. If the source's convention already orders components by their thresholds, our ordering requirement simply makes that convention explicit. It must not be replaced by prefixes in an arbitrary input order.

There is also a finite scalar certificate when the distinct thresholds are strictly positive and there is no constant threshold-zero block. Write them as $0<\tau_1<\cdots<\tau_m$, put $\tau_{m+1}=\infty$, and define

$$
U(z)=\sum_{j=1}^m\left(\frac1{\tau_j}-\frac1{\tau_{j+1}}\right)\min(z,S_j). \tag{21}
$$

The coefficients are positive. Between two successive heights its slope is the reciprocal of the corresponding threshold, so h pointwise maximizes $R U(z)-z$. At a threshold the whole interval between the two heights maximizes it. If a safe F weakly dominates h, its cap comparisons at the $S_j$ and the supporting inequality imply equality throughout

$$
0\le\mathbb E_Q[U(F)-U(h)]\le\mathbb E_P(F-h)\le0.
$$

All terms are finite because U is bounded. Therefore equality holds at every $S_j$, and the pointwise supporting regret is zero. F can differ from h only on threshold atoms, within the adjacent full heights. At a height $S_j$, changes on later atoms have zero cap effect, while changes on earlier atoms contribute their Q means. Successive height equalities force the mean change to vanish on each atom. Conditional Jensen then makes every menu power of F at most that of h. No strict dominance is possible. This second proof is a useful finite certificate, not a claim to have invented concave-utility scalarization [2,3].

## 7. Exact examples and the limits of simplified statements

### 7.1 Continuous observations can have likelihood-ratio atoms

Let P be uniform on $[0,1]$, let $R=1/2$ on the lower half and $R=3/2$ on the upper half, and take $L=\{4\}$. The allocation E equal to zero on the lower half and two on the upper half has P budget one. Its power is $3/8$. Every safe competitor satisfies $4\mathbb E_P\psi_4\le1$, and therefore

$$\mathbb E_Q\psi_4=\mathbb E_P[R\psi_4]\le(3/2)\mathbb E_P\psi_4\le3/8.$$

Hence E is admissible, although its value two is not in $D=\{0,4\}$. A second admissible allocation $E'=4\mathbf1_{(1/2,3/4]}$ has the same budget and power but is not a function of R. Its conditional mean is precisely E, and its support on the high-likelihood atom is contained in $[0,4]$ as permitted by J.

Both P and Q are nonatomic and have Lebesgue densities. If continuous densities themselves are required, replace the two half intervals by two disjoint smooth normalized bump densities with P mass one half each and multiply them by $1/2$ and $3/2$ for Q. Splitting the high bump into two equal-P pieces gives the second example unchanged. Thus even continuous densities do not imply an atomless likelihood-ratio law. Assertions that require that stronger property must state it. We do not rely on the corresponding simplified necessity assertions in [1].

### 7.2 An admissible mixture with non-menu tie outputs

Take four states with $P_i=1/4$ and

$$R=(1/4,3/4,5/4,7/4),\qquad Q=(1,3,5,7)/16.$$

For losses $b_1=3/2$ and $b_2=3$, standard NP e-values are

$$E_1=(0,1,3/2,3/2),\qquad E_2=(0,0,1,3).$$

Their equal mixture is

$$h=(0,1/2,5/4,9/4).$$

For $L=\{3/4,3/2,9/4,3\}$, the cumulative full heights are $3/4,9/4$, both in the menu. The actual tie outputs $1/2,5/4$ are not. Theorem 4 certifies admissibility; (21) becomes

$$U(z)=\frac8{15}\min(z,3/4)+\frac45\min(z,9/4).$$

The exact powers at the four losses are respectively

$$\left(\frac78,\frac{73}{96},\frac{47}{72},\frac{47}{96}\right).$$

This is a positive example of the corrected mixture statement, not a counterexample to it. A continuous-density realization is obtained by replacing the four states by four disjoint normalized smooth bumps with the same masses and likelihood ratios.

### 7.3 Arbitrary input-order prefixes are insufficient

Let

$$
P=(1/2,1/8,1/8,1/4),\quad R=(8,16,24,32)/17,\quad
Q=(4,2,3,8)/17.
$$

The sharp NP e-values for losses two and four are $(0,2,2,2)$ and $(0,0,0,4)$. Their mean is $E=(0,1,1,3)$. For $L=\{2,3,4\}$, the incorrect input order $(4,2)$ has cumulative weighted heights two and three, both in L. Nevertheless $F=(0,0,2,3)$ has the same P budget and improves each power by

$$\pi_F(\ell)-\pi_E(\ell)=\frac1{17\ell},\qquad\ell\in\{2,3,4\}.$$

The correct threshold order $(2,4)$ instead has heights one and three; one is missing from the menu. The normal form identifies the failure directly: two distinct likelihood levels have mean one inside the gap $(0,2)$.

### 7.4 A nonconstant tie representative can lose power elsewhere

Let $P=Q=(1/2,1/2)$ and $L=\{1,2\}$. The rejection rule $(0,1)$ is most powerful at size one half for the loss-two problem. Its e-variable $E=(0,2)$ is not a standard constant tie representative because R is identically one. The allocation $F=(1,1)$ has the same budget, increases power at loss one from one half to one, and keeps loss-two power at one half. Thus arbitrary NP-optimal representatives cannot replace the constant-$\gamma$ convention in Theorem 4. The general normal form still handles them through J.

## 8. Reproducibility and limitations

The mathematical proof is independent of computational searches. The supplementary scripts [finite_certifier.py](reproduction/finite_certifier.py) and [risk_price.py](reproduction/risk_price.py) implement finite rational J/O/G certification, explicit domination witnesses, minimum-risk envelopes and admissible majorants using the Python standard library. Their [example inputs](reproduction/finite_examples.json) and [commands and input conventions](reproduction/README.md) specify reproducible checks. For the full-menu price, [independent_price_lp.py](reproduction/independent_price_lp.py) independently optimizes over continuous finite-state competitors. Floating-point LP outcomes are diagnostic evidence, not certificates for the infinite-dimensional theorem.

The theorem assumes equivalent simple hypotheses, a positive finite loss at each menu point, a measurable envelope, and the stated worst-envelope risk constraint. It does not claim a composite-null classification, singular P/Q extensions, adaptive multiple-testing optimality, or a solution to a general statistical admissibility problem. Theorem 3 permits component losses outside the original menu. The finite utility certificate (21) is supplementary; the main arbitrary-menu proof needs neither a finite utility expectation nor bounded R.

The proposed novel increment is the complete J/O/G characterization with likelihood atoms and arbitrary menus, its constructive finite-menu consequence, and the precise resolution of the mixture and tie boundaries. The classical tools used in its proof are explicitly attributed. The literature comparison is limited to the cited sources and does not guarantee worldwide priority.

## 9. Exact risk price and admissible improvement

This section retains Theorems 1–4 and adds a global optimization and construction result. Its ingredients are explicitly inherited: one-dimensional mean-preserving endpoint splitting is dual quantization [5,6], the full-cap stochastic-dominance cost comparison is classical and particularly close to [4], and conditional averaging uses Jensen. The result here is their precise menu-constrained combination and its relation to the complete class.

### 9.1 The menu projection of a benchmark

Let $0\le E\le M$ be a measurable benchmark with $\mathbb E_P E<\infty$, not necessarily at most one. Define its endpoint projection $Z_D$ on an auxiliary product space: leave E fixed when $E\in D$, and if $E=t\in(a,b)$, put $Z_D=a$ with probability $(b-t)/(b-a)$ and $Z_D=b$ with the remaining probability, conditionally independently given E. Thus

$$
\mathbb E[Z_D\mid E,R]=E,\qquad Z_D\in D,\qquad
C_{Z_D}(\ell)=C_E(\ell)\quad(\ell\in L). \tag{22}
$$

The conditional-mean identity holds under both extended measures. In particular $\mathbb E_PZ_D=\mathbb E_PE<\infty$. Write $q_D$ for the Q-quantile of $Z_D$ and retain $w=q_{1/R}(1-p)$. The curve $C_{Z_D}$ is the affine interpolation of $C_E$ across every gap of D, and equals $C_E$ on D. Consequently a nonnegative F satisfies the menu constraints $C_F\ge C_E$ on L if and only if it satisfies $C_F\ge C_{Z_D}$ at every nonnegative cap. The reverse implication is immediate; the forward implication is exactly the concavity argument of §4.2.

### 9.2 Exact minimum risk and attainment with atoms

**Theorem 5 (risk price and original-space attainment).** Under these assumptions,

$$
\mathcal K_L(E):=
\inf\left\{\mathbb E_PF:0\le F\le M,\
C_F(\ell)\ge C_E(\ell)\ \text{for all }\ell\in L\right\}
=\int_0^1w(p)q_D(p)\,dp. \tag{23}
$$

The infimum is finite and attained by a Borel function $h_0(R)$ on the original experiment. It is nondecreasing relative to the R-law and satisfies G. It may strictly improve some menu powers even when the value in (23) equals $\mathbb E_PE$.

**Proof of the bound.** By (22) and the full-cap extension, every feasible F has $A_F\ge A_{Z_D}$. The layer-cake rearrangement inequality and Stieltjes comparison of §4.3–§4.4 imply

$$\mathbb E_PF\ge\int_0^1w q_F\ge\int_0^1w q_D.$$

These are nonnegative integrals. The right side is finite, because applying the rearrangement inequality to the original pair $(1/R,Z_D)$ bounds it by $\mathbb E_PZ_D=\mathbb E_PE$.

**Attainment.** On the unit interval with uniform probability, set

$$\rho(p)=q_R(p),\qquad Y(p)=q_D(p),$$

where $q_R$ is the Q-quantile of R. Then $1/\rho(p)=w(p)$ almost everywhere, and $\rho$ has the original Q-law of R. Take a regular conditional law of Y given $\rho$, and let

$$h_0(r)=\mathbb E[Y\mid\rho=r]. \tag{24}$$

Initially this is a nonnegative extended conditional mean. Its weighted integral is

$$\int h_0(r)\frac1r\,Q_R(dr)=\int_0^1\frac{Y(p)}{\rho(p)}\,dp<\infty.$$

Because $1/r>0$, it is finite $Q_R$-almost everywhere. Thus $h_0(R)$ is a well-defined original-space random variable with P expectation equal to the right side of (23); when M is finite it is bounded by M. Conditional Jensen under the auxiliary uniform law gives

$$C_{h_0(R)}(\ell)\ge\int_0^1\min(Y(p),\ell)\,dp=C_{Z_D}(\ell).$$

Hence it attains the lower bound without requiring the original space to implement randomized quantile splitting.

**Order and gap structure.** The pair $(\rho,Y)$ is comonotone, so its conditional supports are ordered across distinct $\rho$ levels. Their finite means give a nondecreasing version of $h_0$, by the no-inversion argument already used in §3.3. To verify G, fix a gap $(a,b)$. Because $Y\in D$, a conditional mean strictly inside $(a,b)$ requires both positive conditional mass at $Y\le a$ and positive conditional mass at $Y\ge b$. If this occurred at two separated positive-mass groups of likelihood levels, draw a high Y from the lower group and a low Y from the higher group. Their product event has positive probability and is a strict inversion, contradicting comonotonicity. More explicitly, if the R-law restricted to these interior means were not a point mass, choose separated positive-measure lower and upper R sets; integrating the two positive conditional probabilities over those sets gives exactly that contradiction. Therefore G holds. □

The theorem must not be misread as an admissibility criterion based only on $\mathcal K_L(E)=1$. Example §7.4 has $P=Q$, $E=(0,2)$ and $L=\{1,2\}$, so its risk price is one, but the attaining conditional mean $h_0=1$ strictly improves the loss-one power. The original-space averaging in (24) remains necessary at full cost.

### 9.3 A global improvement to an admissible family

**Theorem 6 (constructive admissible majorant).** For every safe family in §1 with $M>1$, the following construction yields a canonical C-admissible family whose power is at least as large at every loss. It has strictly larger power somewhere if and only if the original family was not C-admissible.

Start from the original envelope E and its Q-law $\mu_0$ after endpoint projection $Z_D$. Choose any finite $B\in D$ with $B>1$; this exists because $M>1$. Let $\mu_1$ be the law of $\max(Z_D,B)$, and define the mixture laws and risk costs

$$
\mu_\theta=(1-\theta)\mu_0+\theta\mu_1,\qquad
\kappa(\theta)=\int_0^1w(p)q_{\mu_\theta}(p)\,dp,
\qquad0\le\theta\le1. \tag{25}
$$

Choose $\theta_*$ with $\kappa(\theta_*)=1$. Couple $q_{\mu_{\theta_*}}(p)$ comonotonically with $q_R(p)$ and conditionally average as in (24), obtaining $g(R)$. Return $\delta^g_\ell=\min(g(R)/\ell,1)$.

**Proof that the budget choice exists.** Theorem 5 gives $\kappa(0)\le\mathbb E_PE\le1$. Every variable with law $\mu_1$ is at least B, so $\kappa(1)\ge B\int_0^1w=B>1$, since $\mathbb E_Q(1/R)=1$. The laws in (25) are ordered increasingly in $\theta$. They admit a coupling $Z_D\le W_\theta\le Z_D+B$, hence

$$0\le q_{\mu_\theta}(p)-q_D(p)\le B.$$

Weak continuity of $\mu_\theta$ implies almost-everywhere convergence of its quantiles as $\theta$ tends to any fixed value: the exceptional ranks are discontinuities of the limiting monotone quantile and are countable. Dominated convergence applied to $w(q_{\mu_\theta}-q_D)$, bounded by the integrable function Bw, proves continuity of $\kappa$. The intermediate value theorem gives $\theta_*$. If $\kappa(0)=1$, choose zero but still perform conditional averaging. All costs are finite by the same bound.

**Proof of admissibility and dominance.** Every $\mu_\theta$ is supported on D. Repeating the order-and-gap argument of Theorem 5 shows that g has O and G. J is automatic because g is a function of R, and its P budget is one. Finite M bounds it because $B\le M$ and all projected values are at most M. Theorem 1 therefore makes $\delta^g$ C-admissible. Conditional Jensen and the stochastic increase from $\mu_0$ to $\mu_{\theta_*}$ imply

$$
C_g(\ell)\ge\int\min(z,\ell)\,\mu_{\theta_*}(dz)
\ge C_{Z_D}(\ell)=C_E(\ell),\qquad\ell\in L.
$$

Canonicalization then compares to the original family. If it was admissible, no strict increase can occur. Conversely, if all powers remain equal, the original family is power-equivalent to an admissible one and is itself admissible. Thus an inadmissible input is strictly improved. This construction does not require convergence of repeated local exchanges. □

### 9.4 An exact finite rational implementation

**Proposition 7 (finite exact construction).** For positive rational P,Q on finitely many states, a finite rational loss menu with maximum $M>1$, and a rational safe envelope, both the minimum-risk attainer in Theorem 5 and an admissible majorant in Theorem 6 can be computed using finitely many exact rational operations and comparisons.

**Proof and algorithm.** Aggregate states with equal R and sort the resulting ratios $r_1<\cdots< r_n$. Let $v_i$ be their Q masses and $u_i=\sum_{s\le i}v_s$, with $u_0=0$. Write the projected D-values as $z_0=0< z_1<\cdots< z_k=M$, allowing zero masses. Their Q probabilities are rational, since endpoint splitting has rational barycentric weights. Let $t_j$ be their cumulative probabilities, with $t_{-1}=0$ and $t_k=1$. Quantile overlap gives

$$
\kappa(0)=\sum_{i=1}^n\sum_{j=0}^k
\frac{z_j}{r_i}\left|(u_{i-1},u_i)\cap(t_{j-1},t_j)\right|, \tag{26}
$$

where length is Lebesgue length. The original-space attainer on likelihood group i is the same sum without $1/r_i$, divided by $v_i$.

Choose $B=M$. Then $\mu_1$ is the point mass at M. For $j< k$, the mixture cumulative probabilities are $t_j(\theta)=(1-\theta)t_j$, while $t_k(\theta)=1$. All overlaps in (26) are continuous piecewise affine functions of $\theta$. A finite rational set containing every breakpoint is

$$\{0,1\}\cup\{1-u_i/t_j:j< k,\ t_j>0,\ 0\le1-u_i/t_j\le1\}.$$

Identically zero boundaries do not create breakpoints. Sort them, evaluate the exact costs, and choose an interval whose endpoint costs bracket one. If an endpoint already has cost one, take it; otherwise solve the affine equation within that interval by rational interpolation. Recompute the overlap means at this $\theta_*$ and assign each group mean to all its original states. Equations (23)–(26) and Theorem 6 verify the output. No floating-point root finder is required. □

These optimization and improvement results extend the classification by computing a minimum-risk envelope and constructing an admissible majorant. The rearrangement and endpoint-randomization tools are attributed to [4–6].

## References

1. B. Chugg, T. Lardy, A. Ramdas and P. Grünwald. *On admissibility in post-hoc hypothesis testing*. International Journal of Approximate Reasoning **191** (2026), 109634. [DOI: 10.1016/j.ijar.2026.109634](https://doi.org/10.1016/j.ijar.2026.109634). [arXiv:2508.00770v3](https://arxiv.org/html/2508.00770v3), §5.3 and §6. [Official CWI published PDF](https://ir.cwi.nl/pub/36228/36228.pdf). The classification question and finite-mixture conjecture are the research target, not results attributed to this manuscript.
2. N. W. Koning. *How e-values generalize hypothesis testing: a Neyman–Pearson lemma for the e-value*. [arXiv:2409.05654v10](https://arxiv.org/html/2409.05654v10), 29 July 2026, especially Theorem 1 and Proposition 2. Utility optimization and converse optimality are close prior work; this manuscript does not claim them as new.
3. C. Bernard, J. S. Chen and S. Vanduffel. *Rationalizing investors’ choices*. Journal of Mathematical Economics **59** (2015), 10–23. [DOI: 10.1016/j.jmateco.2015.05.002](https://doi.org/10.1016/j.jmateco.2015.05.002). [arXiv:1302.4679](https://arxiv.org/abs/1302.4679), especially Theorems 4–5 of the accessible version. Inverse concave utility and cost-efficient rearrangement are prior methodology; a discrete payoff is not the same issue as an atom in the pricing kernel or likelihood ratio.
4. B. K. Beare. *Optimal measure preserving derivatives revisited*. Mathematical Finance **33** (2) (2023), 370–388. [DOI and full text: 10.1111/mafi.12377](https://onlinelibrary.wiley.com/doi/full/10.1111/mafi.12377). Proposition 2.1 and Appendix A provide particularly close prior arguments for stochastic-dominance cost efficiency, two-set transfers, quantile integrals, and rearrangement with arbitrary atoms. They do not state the sparse cap-menu bracket/gap characterization proved here.
5. G. Pagès and B. Wilbertz. *Dual Quantization for random walks with application to credit derivatives*. [arXiv:0910.5655](https://arxiv.org/abs/0910.5655), §2.1, Definition 1 and Proposition 1; Journal of Computational Finance **16** (2) (2012), 33–60. The endpoint probabilities and conditional-mean-preservation operator used in §9.1 are already present in this work.
6. G. Pagès and B. Wilbertz. *Intrinsic stationarity for vector quantization: Foundation of dual quantization*. SIAM Journal on Numerical Analysis **50** (2) (2012), 747–780. [DOI: 10.1137/110827041](https://doi.org/10.1137/110827041); [arXiv:1010.4642v2](https://arxiv.org/abs/1010.4642v2). Dual quantization and piecewise-affine interpolation are prior tools, not separate novelty claims of this manuscript.

---

# Appendix B. Finite alternatives on a finite experiment

## Finite composite alternatives and an obstruction to a single likelihood ordering

The simple-alternative completion and ordering results use one likelihood ratio. With several alternatives, Pareto efficient tests can require different likelihood orderings on different loss segments.

### Complete class on a finite experiment

Let \(P,Q_1,\ldots,Q_J\) be probability measures with strictly positive masses on a common finite space \(\mathcal X\). The null is \(P\). Fix a finite loss menu \(0<\ell_1<\cdots<\ell_k=M\), \(M>1\), and put \(\ell_0=0\). A randomized test family \(\delta_j(x)\in[0,1]\) is safe when
\[
  \sum_x P(x)\max_{1\le j\le k}\ell_j\delta_j(x)\le1.
 \tag{1}
\]
This is equivalent to safety against every data-measurable choice of loss, since the menu is finite. Compare safe families by all \(Jk\) power coordinates \(E_{Q_i}\delta_j\) and use usual Pareto efficiency, in which domination needs at least one strict improvement. Write \(R_i(x)=Q_i(x)/P(x)\).

Every Pareto efficient family is canonical, of the form
\(\delta_j^e(x)=\min(e(x)/\ell_j,1)\) with \(0\le e\le M\) and \(E_Pe=1\). It optimizes a strictly positive weighted sum of all \(Jk\) powers. Conversely, every maximizer of such a sum is Pareto efficient. For fixed positive weights \(\omega_{ij}\), the explicit rule is to distribute the unit \(P\)-weighted envelope budget in decreasing order of the slopes
\[
 S_j(x)=\sum_{h=j}^k\sum_{i=1}^{J}
              \omega_{ih}R_i(x)/\ell_h,
 \quad\text{on }(\ell_{j-1},\ell_j).
 \tag{2}
\]
More precisely, the mass of this segment is \(P(x)(\ell_j-\ell_{j-1})\). A cutoff allocates all segments with slope above it, allocates none with slope below it, and distributes the remainder among equality segments. All maximizers are described by this cutoff rule.

**Proof.** Saturating each \(\delta_j(x)\) at the canonical value corresponding to its envelope \(e=\max_j\ell_j\delta_j\) increases every pointwise decision weakly and preserves (1). If any increase is strict, strict positivity of the alternative masses makes some power increase. Thus efficiency implies canonicality. If \(E_Pe<1\), at least one state lies below \(M\) because \(M>1\). Raising \(e\) there a small amount strictly increases power at loss \(M\) within the available budget. Thus the budget is exhausted.

The attainable power set \(Y\subset\mathbb R^{Jk}\) is a compact convex polytope. Its description uses the auxiliary linear inequalities \(0\le\delta_j(x)\le1,\ \ell_j\delta_j(x)\le e(x)\le M,\ \sum_xP(x)e(x)\le1\), followed by the linear map to power coordinates. If \(y\in Y\) is efficient, the cone \(C=\operatorname{cone}(Y-y)\) is closed because it is finitely generated. It meets the nonnegative orthant only at zero, since any nonzero vector in the intersection is a positive multiple of a dominating attainable difference. Thus \(C\) is disjoint from the compact simplex of nonnegative vectors of coordinate sum one. Strong separation gives a vector \(\omega\) with \(\sup_{c\in C}\omega\cdot c < \inf_{v\text{ in simplex}}\omega\cdot v\). The left side is zero because \(C\) is a cone containing zero and the supremum is finite. Hence all entries of \(\omega\) are strictly positive, and \(y\) maximizes its linear functional. Conversely a strict coordinatewise improvement against any such maximizer would strictly increase the functional.

After canonicalization the functional is a separable concave piecewise-linear function of \(e(x)\), with slopes (2) per unit of \(P\)-weighted budget. Within a state the slopes strictly decrease across its segments. Filling the largest slopes first, with arbitrary fractions across ties, solves the unconstrained fractional allocation problem over all segments. This allocation automatically observes the state's segment order since the earlier slopes are strictly larger. Any allocation below the cutoff paired with an unfilled segment above the cutoff could be improved by transferring a positive amount of budget. This also yields the stated description of all maximizers.

### Two alternatives that require different orderings

Even with two alternatives, two losses \(1,2\), and four states, an efficient expanded power vector may have no canonical representative that is nondecreasing in the likelihood ratio of any one mixture of alternatives. Let \(P\) be uniform and use the following raw columns. Normalize each column by its mean under \(P\) to obtain \(R_1,R_2\).

| State | Raw column 1 | Raw column 2 |
|---|---:|---:|
| A | 10 | 1 |
| B | 2 | 10 |
| C | 1 | \(42/5\) |
| D | 7 | 2 |

Write \(c_i\) for the raw column means. Take \(\omega_{i,1}=\ell_1 c_i a_i\) and \(\omega_{i,2}=\ell_2 c_i b_i\) with
\(a=(1/100,19/20)\), \(b=(1,1/100)\). All weights are positive. The last segment uses the raw slope combination with coefficient \(b\). The first segment uses coefficient \(a+b=(101/100,24/25)\). At threshold \(9\), exactly the first segments of A, B, C and the last segment of A qualify. No slope equals \(9\). Their total mass is one. Therefore the unique optimizer has
\[
 e(A)=2,\qquad e(B)=e(C)=1,\qquad e(D)=0.
 \tag{3}
\]
This determines a unique family for these weights, including among noncanonical families, since canonicalizing a strictly different family would raise the objective.

After rescaling by column means and an overall constant, the likelihood ratio of any mixture is ordered by \(u\) times raw column 1 plus \(1-u\) times raw column 2, for some \(u\in[0,1]\). For (3) to be nondecreasing in that likelihood ratio, the ratio at A must be at least that at B, implying \(u\ge9/17\). The ratio at C must be at least that at D, implying \(u\le16/31\). Since \(9/17>16/31\), this is impossible. The same contradiction applies to an ordering allowing ties to be broken freely. Uniqueness of the optimizer means that a distinct family with the same expanded power vector cannot evade this obstruction.

A stronger loss-of-information statement follows from the same example. For every mixture, (3) is strictly dominated in the simple-mixture power coordinates for the two losses. The incompatible weak inequalities guarantee a strict inversion, either \(R(A)< R(B)\) or \(R(C)< R(D)\) for the mixture ratio \(R\). In the first case move \(\varepsilon\in(0,1)\) of envelope from A to B. This keeps both decisions at the lower loss saturated and strictly raises power at the higher loss. In the second case move \(\varepsilon\) of envelope from C to D. Both resulting envelopes remain in \([0,1]\), so the power at each loss strictly rises. In either case the equal masses under \(P\) preserve the budget. Thus taking the union of the simple-mixture complete classes across all mixtures omits an efficient family of the expanded problem.

### Nearby evidence and scope

Chugg–Lardy–Ramdas–Grünwald §5.3 study randomized tests for a single alternative, with a point null. Their §6 identifies the composite extension of the classification as an open direction. See their Lemmas 5.7–5.8 and Section 6. The scalarization above is the standard finite polyhedral positive-weight argument in vector optimization. The statistical result is how to implement this scalarization for a shared post-hoc risk budget and why it can require a different alternative mixture at different losses. The obstruction uses a finite experiment with two strictly positive alternatives, so it does not require a limit, zero-probability states, or a pathological loss set. The classification covers a point null, finitely many alternative laws and losses, and a finite observation alphabet. Full composite nulls and infinite menus of losses or alternatives are outside the scope of this appendix. [Chugg–Lardy–Ramdas–Grünwald, author v3](https://arxiv.org/html/2508.00770v3#S5.SS3) · [Geoffrion, DOI 10.1016/0022-247X(68)90201-1](https://doi.org/10.1016/0022-247X%2868%2990201-1)

---

# Appendix L. Finite lexicographic priorities on general observation spaces

## Lexicographic likelihood thresholds for post-hoc testing on general observation spaces

### Abstract

With one null, finitely many equivalent alternatives and a finite loss menu, we characterize all Pareto efficient randomized post-hoc tests on a general observation space. They solve a finite lexicographic sequence of nonnegative weighted power problems. The number of priorities is at most the dimension of the power vector. Each sequence is implemented by explicit nested likelihood-slope thresholds and a final tie allocation. A two-alternative atomless example with all likelihood ratios bounded above and away from zero has an efficient test that maximizes no strictly positive single weighted sum. Thus multinomial finite-dimensional optimization of the power vector alone does not justify ordinary positive scalarization.

### 1. Model and result

Let \(P,Q_1,\ldots,Q_J\) be equivalent probability measures on a measurable space \((\mathcal X,\mathcal F)\), with \(R_i=dQ_i/dP\). Fix \(0<\ell_1<\cdots<\ell_k=M\), \(M>1\), and put \(\ell_0=0\). A randomized family \(\delta_j\in[0,1]\) has risk budget
\[
 E_P\max_j \ell_j\delta_j\le1 .
\tag{1}
\]
Indeed the loss menu is finite, and choosing a measurable maximizing loss label achieves the pointwise maximum. Its power vector is \(y_{ij}=E_{Q_i}\delta_j\). A safe family is Pareto efficient if another safe family cannot weakly increase every coordinate and strictly increase some coordinate.

For any \(E:\mathcal X\to[0,M]\) with \(E_PE\le1\), the corresponding canonical family has \(\delta_j=\min(E/\ell_j,1)\). A priority array \(\omega^1,\ldots,\omega^m\) consists of nonnegative vectors in \(\mathbb R^{Jk}\), and covers all power coordinates if each coordinate is positive at some priority. To maximize the priorities lexicographically means to maximize \(\omega^1\cdot y\), then \(\omega^2\cdot y\) among its maximizers, and so on.

**Theorem.** A family is Pareto efficient if and only if it lexicographically maximizes a covering priority array with \(m\le Jk\). Every such family is canonical and has \(E_PE=1\). For any covering array, all its optimizers are given by the threshold rule below.

For \(u\in(\ell_{j-1},\ell_j)\), set
\[
 S^h(x,u)=\sum_{i=1}^J\sum_{v=j}^k \omega^h_{iv}R_i(x)/\ell_v,
 \qquad h=1,\ldots,m .
\tag{2}
\]
View the \(u\) coordinate as budget mass over each state, with measure \(P(dx)\,du\). At priority one, fill all positions above a cutoff in \(S^1\), exclude those below, and keep the cutoff positions for later priorities. Choose the cutoff so that the exclusion and inclusion inequalities allow total mass one. Repeat at each later priority on the preceding equality set, filling the remaining budget there. A final exact tie may be split arbitrarily subject to the remaining budget and to filling lower \(u\) before higher \(u\) in each state. The resulting height \(E(x)\) gives the canonical allocation.

The theorem includes continuous or mixed likelihood laws, arbitrary atoms in the observation law, and unbounded \(R_i\) (with only the integrability implicit in being likelihood ratios).

### 2. A finite priority representation of efficient vectors

First canonicalize a safe family using its envelope \(E=\max_j\ell_j\delta_j\). Setting all decisions to \(\min(E/\ell_j,1)\) preserves safety and raises each decision weakly. If any decision strictly rises on a positive-\(P\) set, strict positivity of the likelihood ratios makes at least one power rise. This proves canonicality for efficient families. If such a family leaves unused budget, some set with \(E< M\) has positive mass, since \(M>1\). Raising \(E\) there by a sufficiently small amount improves the decision at loss \(M\). Hence its budget is exhausted.

Write \(Y\) for the power set of all safe families. It is compact and convex in the finite-dimensional space \(\mathbb R^{Jk}\) even though the family is defined on the original observation space. To see this, use auxiliary variables \((\delta_1,\ldots,\delta_k,E)\in L^\infty(P)^{k+1}\) with \(0\le\delta_j\le1\), \(\ell_j\delta_j\le E\le M\), and \(E_PE\le1\). The inequalities are weak-star closed because they can be tested against \(L^1_+(P)\). The bounded feasible set is weak-star compact by Banach–Alaoglu. Its linear power maps are continuous since \(R_i\in L^1(P)\).

Here is a finite-dimensional separation argument that allows vanishing weights. Let \(d=Jk\) and enlarge the power set to \(Z=Y-\mathbb R^d_+\), which is closed and convex by compactness of \(Y\). If \(y\in Y\) is efficient, \(y+\varepsilon e_i\) lies outside \(Z\) for every coordinate \(i\) and \(\varepsilon>0\). Expose successive faces of \(Z\) through \(y\).

Suppose \(y\) lies in the current face \(F\) and some coordinate \(i\) has received zero weight at every preceding step. Then \(F\) is closed under subtraction of any \(\lambda e_i\) with \(\lambda\ge0\). This holds for \(Z\) by definition. It remains true on all previously exposed faces because the supporting functionals have coefficient zero in that coordinate. As a result \(y\) cannot be in the relative interior of \(F\). Otherwise \(y+\varepsilon e_i\) would lie in \(F\) for some \(\varepsilon>0\) since \(e_i\) belongs to its affine direction space.

Take a supporting linear functional for \(F\) at \(y\) that exposes a proper relative face there. Its coefficient in any still-uncovered coordinate is nonnegative, by testing against the downward ray from \(y\) in that coordinate. Add a sufficiently large multiple of the sum of the earlier functionals to make it nonnegative in the already-covered coordinates as well. These earlier functionals are constant on \(F\), so the exposed face and its properness are preserved. While a coordinate remains uncovered, each step lowers the affine dimension. The process ends in at most \(d\) steps with coverage. Restricting to \(Y\) gives exactly the claimed lexicographic optimization, since every face was cut at the value attained by \(y\). The converse follows since a dominating vector weakly raises each priority and strictly raises at least one.

This argument also describes where the finite-state single-positive-weight result can fail. For polytopes, the cone of attainable differences at an efficient point is closed and can be strictly separated from the simplex of positive directions, giving a single strictly positive supporting weight. The downward-face argument does not require that cone to be closed.

### 3. Threshold implementation and completeness

A canonical family's priority \(h\) is \(\int_{\mathcal X}\int_0^{E(x)} S^h(x,u)\,du\,dP(x)\): for each likelihood term, its prior sum over the relevant vertical interval equals \(\omega^h_{iv}R_i(x)\min(E(x)/\ell_v,1)\). Every slope is integrable on the capacity space and nonincreasing in \(u\).

Relax a canonical choice to any measurable selector \(A(x,u)\in[0,1]\) on the capacity space with integral at most one. At every point outside a null set, at least one slope is strictly positive. Indeed the pair \((i,k)\) gets positive weight in some priority and \(R_i>0\) almost surely. Thus any selector with unused budget can be increased on a positive-mass set and strictly improve at some priority while decreasing none. Relaxed lexicographic optimization therefore uses total mass one.

For a scalar integrable slope \(S\) on a surviving set of finite measure, and remaining budget \(b\) between zero and its measure, a quantile yields a finite cutoff whenever \(b\) is interior. A selector maximizing \(\int S A\) has value one almost everywhere where \(S\) exceeds the cutoff and zero where it is below, with remaining mass in the equality set. To prove this, construct one such selector using a constant fraction of the tie measure. Its improvement compared to any other selector equals \(\int (S-\lambda)(A_{\rm cut}-A)\), which has nonnegative integrand and is strictly positive if the other selector differs on a positive-mass subset of the strict regions. The endpoint budgets force the entire set or the empty selection. Apply this equality characterization at every priority. This gives the claimed staged threshold rules exactly for all relaxed maximizers.

Because the slope vector is componentwise nonincreasing in \(u\), for each state the lexicographically selected strict region is an initial interval, followed by an interval of final ties if any. All the tie intervals can be allocated in order of height. In particular a common fraction of each tie interval achieves any allowed leftover mass and preserves measurability by integration in the \(u\) coordinate. Thus the relaxed value is achievable by canonical heights and the equality characterization applies to every optimal height. This proves the complete class, including designs that randomize only to fill the final ties.

### 4. Failure of a single strictly positive scalarization

Let \(P\) be uniform on \([0,1]\), \(J=2\), and use the loss menu consisting of \(\ell_1=2\). Let
\[
 R_1(x)=\tfrac12+x,\qquad
 R_2(x)=\begin{cases}3/2,&x<1/2,\\1/2,&x\ge1/2.\end{cases}
\]
Both likelihood ratios integrate to one and lie in \([1/2,3/2]\). The test \(\delta^\star=\mathbf1_{\{x>1/2\}}\) uniquely maximizes \(Q_1\)-power at budget \(E_P\delta\le1/2\). Indeed for any feasible competitor the product \((\delta-\delta^\star)(R_1-1)\) is nonpositive and is strictly negative wherever the decisions differ away from the cutoff. Adding \(E_P(\delta-\delta^\star)\le0\) proves uniqueness. Consequently \(\delta^\star\) is Pareto efficient.

Exchange the two intervals of length \(h\) immediately to the right and left of \(1/2\), removing the right interval from rejection and adding the left interval. The budget is preserved. The \(Q_1\) power decreases by \(h^2\) and the \(Q_2\) power increases by \(h\). For any strictly positive pair of weights, small enough \(h>0\) gives a strict weighted-power improvement. Hence \(\delta^\star\) has no strictly positive single-weight representation, although it is represented by \(\omega^1=(1,0)\), \(\omega^2=(0,1)\) in our theorem. The example uses one loss, so the obstruction already occurs before the piecewise-linear structure creates further slope rankings.

### 5. Nearby results and scope

Chugg, Lardy, Ramdas and Grünwald formulate the post-hoc envelope and the randomized-admissibility problem for point hypotheses, and identify a composite extension of admissibility as an open direction. The present result treats finitely many equivalent alternatives under one null and a finite menu, and supplies an implementation on the original observation space. The weak-star compactness and supporting-face separation are standard convex methods. The new step at this level is the exact likelihood-slope threshold complete class and its strict distinction from finite-state positive scalarization. Neyman–Pearson testing for one weighted alternative supplies only one priority; the two-alternative example shows why that cannot represent every efficient family. The result does not classify arbitrary loss menus, composite nulls or infinitely many alternatives. [Chugg et al., DOI 10.1016/j.ijar.2026.109634, author v3 §§5.3 and 6](https://arxiv.org/html/2508.00770v3) · [Geoffrion, DOI 10.1016/0022-247X(68)90201-1](https://doi.org/10.1016/0022-247X%2868%2990201-1)
