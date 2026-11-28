# Collision acquisition under prescribed marginals: spectral laws and adaptive reuse

28 November 2026.

## Abstract

For a uniform iid source on K categories and an arbitrary prescribed target distribution w, we prove that the optimal expected cost of acquiring a category observed d times is comparable to \(K\sum_{i=1}^K w_{(i)}i^{-1/d}\), for every fixed order d. The lower bound covers every adaptive stopping rule; the same spectral law governs all bounded exact conditional-power estimators. It extends to sources with bounded density relative to uniform. Partial acquisition has an explicit target-clipping frontier. The Lorentz functional and the prefix-mixture identity are classical; their all-policy collision-cost interpretation is the contribution established here.

For separated uniform blocks, a hierarchy of occupancy powers has bounded stopped drift and yields a weighted summability law under an explicit block-size condition. This resolves harmonic critical boundaries, gives matching logarithmic and log-logarithmic bias-cost rates, and yields a simultaneous finite natural-weight family with cost of order \(K^{3/5}\). We also prove that geometric scale separation alone is insufficient: on a single fixed geometric singleton source there is a prescribed target with finite mean acquisition cost but divergent sum of target-weighted individual collision scales. A recursive stopping construction shows how retained first occurrences allow waiting costs to be shared. The unrestricted finite natural-weight dyadic-spectrum conjecture remains open.

We study bounded, exactly unbiased estimation of conditional functionals from an ordinary iid stream of group identities and responses. The group law is known; conditional response laws are arbitrary and unknown; every original observation is charged. A common-reference moment comparison and random-set selection convert every response-adaptive estimator into prescribed-marginal collision acquisition, giving a constant-factor finite optimization for conditional powers and all nondegenerate bounded finite-order kernels. The reduction also applies to continuous nonpolynomial targets. For any such target with an intrinsic factory of uniformly finite worst-case mean, uniform-group query complexity has dimension exponent one. More sharply, if \(f(p)=\sum c_np^n\), \(c_n\ge0\), \(\sum c_n=1\), and \(\log c_n=-\beta n\log n+O(n)\), then the optimum over all exact \([0,1]\)-valued estimators satisfies \(M_{f,K}=K\exp[-(1+o(1))\sqrt{2\beta\log K\log\log K}]\). We prove a sharper variational remainder using collision bounds uniform in a growing order. Additional results give an exact rare-block cost jump, weighted countable-support thresholds including the critical endpoint, and conditional scoring applications. We distinguish inherited moment-matching, power-series, and control tools from the new all-procedure reduction and dimension laws, and provide rational primal-dual certificates for finite examples.

## Reader's guide

### The question in plain language

A data stream mixes observations from many categories. We can read the next
observation, but cannot request a particular category. Suppose we must return
one category with a prescribed probability distribution, and may return it only
after seeing it at least twice, or more generally at least a fixed number d of
times. How many original observations must we read on average? We allow the
algorithm to remember everything it has seen and decide adaptively when to stop.

This sampling question also controls an estimation question. To estimate a
conditional d-th power without bias using an output between zero and one, an
algorithm can multiply d responses from a selected category. A more complicated
algorithm might use the responses to decide how long to keep reading. Theorem 1
shows that such decisions can improve the query cost by at most a constant
depending on d. Its proof compares one common artificial response distribution
with several alternatives, and then selects a sufficiently observed category.
Every observation used by that construction is charged.

Under a uniform source, two examples illustrate the range. If the target also
is uniform, the first category to reach d occurrences has the right law by
symmetry, and the mean cost has order \(K^{1-1/d}\). If the target is concentrated
on one specified category, one must wait for that category d times; the mean
cost is exactly dK. Theorem L1 covers every intermediate target. Sort its weights
from largest to smallest, multiply the i-th weight by \(i^{-1/d}\), add, and
multiply by K. The resulting quantity gives the optimal cost up to constants
depending only on the fixed order. Thus a target concentrated on a few
categories can be much more expensive than a diffuse one.

Partial acquisition permits a dummy output with a specified probability
budget. Theorem U1 shows how to use that budget: cap all large target weights at
one common level while preserving as much target mass as required. Its exact
acquisition statement uses the same budget on both sides. The application to
approximately unbiased estimation compares two different budgets; no universal
same-bias formula for every target is asserted.

The source assumptions matter. On suitable separated blocks, a sum of
target-weighted collision scales determines finite mean cost. On a fixed
geometric source with one category per block, Theorem N2 constructs a target
with finite mean cost for which that sum diverges. Retaining a first occurrence
can let later waiting serve more than one purpose. The counterexample gives a
precise limit to the sum law, while leaving the natural-target impossibility
and the stated block-size assumptions intact.

### Main notation

| Symbol | Meaning |
|---|---|
| \(K,d\) | Number of categories and required repeat order; d is fixed in the spectral and block theorems |
| \(q_a,w_a\) | Known source probability and required output probability of category a |
| \(p_a\) | Unknown Bernoulli response parameter conditional on category a |
| \(T,N_a(T)\) | Number of charged queries and the number of observations of category a |
| \(V_d(q,w)\) | Infimum mean query cost of acquiring a d-fold observed category with output law w |
| \(M_d^I(q,w),W\) | Infimum worst-case mean query cost of exact estimation with output in interval I; W is its fixed width |
| \(\gamma_d=2^{2-2d}\) | Moment gap used in the statistical-to-acquisition comparison |
| \(w_{(i)}\) | i-th largest target weight, with zeros retained |
| \(\mathcal Q_d(w),\mathcal R_d(w)\) | Equivalent ranked target sums defined in Section 17 |
| \(m_j,\pi_j,\eta_j\) | Block size, source block mass, and target block mass |
| \(\lambda_j=m_j^{1-1/d}/\pi_j\) | Individual collision scale of block j |
| \(\delta,\varepsilon\) | Missing target-mass budget and absolute statistical bias budget, respectively |

Other symbols are defined locally. In particular, the coefficient-decay
parameter in Section 11 and the occupancy exponent in Sections 15--17 have
different roles. The reward \(W_A\) of a probe in Section 19 is unrelated to the
output-interval width W. Constants in fixed-order comparisons need not remain
uniform when d, density ratios, or the displayed source parameters vary.

### How the proofs fit together

Sections 2--3 specify the experiment and prove the common-reference reduction.
Sections 4--9 give finite optimization, countable and rare-block boundaries,
approximate acquisition, and kernel applications. Sections 10--12 treat
continuous targets and growing collision order. Section 13 describes the exact
finite diagnostics and their limits.

For the spectral results, Section 14 introduces the stopped maximum of block
progress functions. Section 15 extends it to every fixed order; Section 16
gives a finite family where summing block charges is essential. Section 17
applies that progress bound to complete rank blocks of an arbitrary target,
and bounds the leftover ranks. Section 18 minimizes the resulting resource
under a retained-mass constraint. Section 19 separately constructs the
geometric singleton counterexample through bounded probes, reward amplification,
and a countable mixture on one unchanged source. Section 20 gives the partial
frontier under the separated-block hypotheses. Each of these sections includes
its proof and keeps its source, target, and error assumptions explicit.

## 1. Problem, results, and prior boundaries

Repeated observations from one conditional distribution are easy to request when a conditional oracle is available. In an ordinary joint iid stream, their cost depends on which groups arrive. Exactness together with a fixed output bound makes even tiny-probability groups relevant. The question here is the minimum mean number of original observations, allowing arbitrary decisions based on both group identities and true responses.

The rank law in Section 17 supplies an explicit cost expression for every target under a uniform source. The clipping theorem in Section 18 gives its partial-acquisition frontier, and Section 19 proves an unbounded adaptive advantage over the individual-scale sum on geometric singleton sources. The main reduction answers the finite-order query-cost question up to a dimension-independent constant for every finite known source law and every target weighting. Its extension to general conditional functions yields a sharp nonpolynomial dimension law, obtained by optimizing a growing collision order against coefficient decay. The finite-profile control characterization has an exponential general state space; no closed-form solution of every mass profile is asserted. The principal results are:

| Result | Precise scope |
|---|---|
| All-target Lorentz cost law | Every finite K and arbitrary target w under a uniform source, with bounded-density robustness; matching all-policy cost up to constants depending only on fixed d and density bounds |
| Explicit partial-acquisition frontier | All target weights and every retained-mass budget under a uniform source; clipping at one common target level minimizes the spectral resource |
| Adaptive reuse counterexample | A fixed geometric singleton source admits a finite-mean exact acquisition target whose target-weighted individual collision sum diverges |
| Separated-block summability | Every finite or countable target distribution and every fixed order, under the displayed scale separation and block-size summability conditions |
| Critical bias-cost laws | Matching constant, double-logarithmic, and logarithmic-power rates for the stated geometric-source and polynomial-correction target families |
| Sharp nonpolynomial dimension law | For factorial-scale positive-series coefficients, an explicit variational formula with remainder \(O_f(\sqrt{\log K/\log\log K})\); lower bounds cover every label-adaptive exact estimator |
| General finite-order kernels | Arbitrary standard-Borel response distributions; nonzero top mixture coefficient; the acquisition complexity class of the kernel order |
| Statistical-to-acquisition reduction | All exact bounded label-adaptive estimators; every finite known source and target law; factor \(4^{d-1}\) for conditional powers |
| Explicit optimization and dual certificates | \((d+1)^K\) capped-count states; rational witnesses for rational input; polynomial state count for a fixed number of equal-probability levels |
| Rare-block cost law | Exact limit \(V_d(q)+H_{m,d}-1\) after adding a uniform block of mass tending to zero; additive iterated multiscale limits |
| Countable support and reweighting | Natural weights: finite mean is possible exactly for finite support; geometric block family: exact threshold \(b>a+1-1/d\), with equality excluded |
| Conditional scoring | Fixed signed bounded Brier-divergence scores within factor five; bounded Gini scores within factor two; explicit infinite-support consequences |

Rare-group resource separations, the unknown-law linear group-count order, and the known-uniform birthday order motivate the present question. For a known source law, individual dyadic-block charges give a maximum as a lower bound and a sum as an upper bound. These comparisons are starting points for the analysis below. The present contribution replaces that unresolved general query-cost comparison by a single finite optimization, and proves sharp additive multiscale families and a countable weighted phase transition. The universal analytic tightness of the old dyadic sum remains open here. Sections 14--16 prove simultaneous matching sum laws in a specified source class, including finite natural-weight instances where the sum exceeds every single-block charge by an unbounded factor.

The closest sampling precedent is Jiang, Austern, Dobriban and Klusowski [3], whose prescribed joint-output/count-feasibility framework includes the diagonal target underlying our acquisition problem. Its count-indexed stopping programs are therefore direct prior work. Artstein's random-set selection criterion [1] and constrained-MDP occupation measures [2] are also established. The new step is proving that this group-only control problem lower-bounds *every* unknown-response estimator, even one whose stopping and output depend arbitrarily on responses. The common-reference and restart arguments are essential to that inference. The passive group-observation model and matching-moment collision bounds also occur in Levi, Ron and Rubinfeld [8]. For a nonpolynomial target the argument can use a collision order that grows with dimension. This yields the coefficient-tail dimension law in Section 11, which is not a restatement of the control LP. Moment matching versus uniform approximation is prior statistical approximation theory [6], and random-degree scalar Bernoulli constructions are prior work [7]; their role in the new result is explicitly separated.

For comparison with exact-sampling theory, Niazadeh, Paes Leme and Schneider [5] give a structural combinatorial Bernoulli-factory theory, including affine slices, Bernstein certificates, and matching applications. Our iid joint-observation cost model differs from a unit-cost selected-coin oracle; our result is not an improvement to their matching or flow algorithms. Boeken, Zoeter and Mooij [B2] supply the conditional-divergence scoring motivation, with a repeated-observation estimator. Our contribution there is an all-procedure sequential query-cost guarantee under the explicit known-source and output-bound assumptions, not a replacement of their causal forecasting theory.


The prefix-mixture representation [12] and the Lorentz sequence functional [13] are classical. Arratia and DeSalvo [14] distinguish the pair-color laws of memoryless sampling and first-repeat sampling; their probabilistic divide-and-conquer work [15] also reuses observations in exact mix-and-match simulation. Neither memory, Poissonization, recursion, nor prefix mixing is claimed as a new idea here. Sections 17--19 establish the particular all-target cost law and clipping consequence, and the fixed-geometric-source amplification and finite-mean counterexample. The restricted positive summability theorem and this negative boundary are complementary.

## 2. Experiment and cost model

Let \(\mathcal A=\{1,\ldots,K\}\), let \(q\) be a known distribution with \(q_a>0\), and let \(w\) be a known probability distribution on the same set. A query returns \((A,Y)\), where \(A\sim q\), and, conditional on \(A=a\), \(Y\) is Bernoulli with an unknown parameter \(p_a\). All observations are independent conditional on the fixed vector \(p\in[0,1]^K\). For an integer \(d\ge2\), the target is

\[
 F_{d,w}(p)=\sum_a w_a p_a^d.
\tag{1}
\]

An estimator has a parameter-independent private seed, a stopping time \(T\), and a terminal output \(Z\in[0,1]\). It stops almost surely at every \(p\). Let

\[
 M_d(q,w)=\inf_{\mathbb E_pZ=F_{d,w}(p)\ \forall p}
                   \sup_{p\in[0,1]^K}\mathbb E_pT.
\tag{2}
\]

The original conditional power has \(w=q\); we abbreviate \(V_d(q,q)\) by \(V_d(q)\), and similarly for the corresponding estimator value. The source law and target weights are supplied exactly and may be used in private randomization, whereas the unknown conditional vector \(p\) may not. Computation and private randomness are free in this query model. Rational source laws and weights yield an exactly executable finite rational policy; statements for arbitrary real input laws are in the ideal exact-arithmetic model and do not claim Turing computability of arbitrary reals. The individual comparable-mass block lower bounds combine by a maximum, whereas the block-selection upper construction gives a sum. Those expressions do not determine the cost when many scales coexist. We address the all-law query-cost gap by a single finite optimization problem, with an approximation factor depending only on the fixed order \(d\), not on \(K,q,w\).

The auxiliary acquisition problem observes only iid group labels with law \(q\). A procedure stops at \(\tau\), chooses \(J\in\mathcal A\), satisfies

\[
 \Pr(J=a)=w_a,\qquad N_J(\tau)\ge d\quad\text{almost surely},
\tag{3}
\]

and minimizes \(\mathbb E\tau\). Denote its infimum by \(V_d(q,w)\). This is a prescribed-distribution sampling problem with an observation quota. It is not asserted to be a new sampling model: random-set selection and constrained stopping have substantial precedents, and Jiang et al. (2026), Appendix A.2, treat prescribed joint attributes and count-indexed stopping programs. The proposed contribution is the reduction from arbitrary unknown-label estimators, together with the finite capped-state implementation and consequences proved below.

## 3. From exact estimation to acquisition

### 3.1. Moment-matching priors

For \(i=0,\ldots,d\), put

\[
 x_i=\frac{1+\cos(i\pi/d)}2,
 \qquad c_0=c_d=\frac12,\quad c_i=1\ (0\lt i\lt d).
\]

Define the signed measure

\[
 \sigma_d=\frac2d\sum_{i=0}^d(-1)^i c_i\delta_{x_i}.
\]

Its positive and negative parts are probability measures \(\nu_+,\nu_-\). They agree on powers of degree less than \(d\), and

\[
 \int x^d\,d\nu_+(x)-\int x^d\,d\nu_-(x)
 =\gamma_d:=2^{2-2d}>0.
\tag{4}
\]

Indeed, the endpoint-weighted discrete cosine sums satisfy
\(\sum_i(-1)^i c_i\cos(ri\pi/d)=0\) for \(0\le r\lt d\). This follows by taking real parts of the finite geometric series, with half weight at the endpoints. A degree-less-than-\(d\) polynomial in \(x=(1+\cos\theta)/2\) is a cosine polynomial of degree less than \(d\), proving moment cancellation and zero total mass. The sum of all \(c_i\) is \(d\), so the total variation of \(\sigma_d\) is two and each part has mass one. The polynomial \(T_d(2x-1)\) has leading coefficient \(2^{2d-1}\), and its integral against \(\sigma_d\) is two. The lower-degree terms cancel, giving (4).

Only existence of a positive fixed \(\gamma_d\) is needed. Rational grid priors from alternating binomial coefficients may instead be used, with the smaller explicit gap \(d!/(2^{d-1}d^d)\). The sharper gap (4) is the familiar Chebyshev alternation construction, not an originality claim.

### 3.2. The reduction and its proof

**Theorem 1 (estimation–acquisition equivalence).** For every finite \(K\), every positive known \(q\), every probability vector \(w\), and every integer \(d\ge2\),

\[
 \gamma_d V_d(q,w)\ \le\ M_d(q,w)\ \le\ V_d(q,w).
\tag{5}
\]

Consequently a group-only acquisition policy is within the factor \(4^{d-1}\) of the optimum over all label-adaptive exact estimators. At \(d=2\) the factor is four. The constant is a proved guarantee; it is not claimed to be optimal.

**Proof of the upper bound.** Run an acquisition rule on the group labels, retaining the first \(d\) actual binary labels of each group. Upon selecting \(J\), return the product of its retained labels. The group stopping and selection decisions ignore all actual labels. Conditional on the entire group history and private randomness, the retained labels of \(J=a\) are independent Bernoulli \(p_a\), so the conditional mean is \(p_a^d\). Averaging (3) gives (1). The runtime law is independent of \(p\). Taking infima proves the upper bound.

For the converse, consider an exact estimator with worst-case mean \(M<\infty\). Before running it, independently draw each latent conditional probability \(p_a\) from \(\nu_-\). This defines one reference mixture law. Its expected stopping cost is at most \(M\) by Tonelli. Let

\[
 C=\{a:N_a(T)\ge d\}
\]

be its random set of completed groups. Fix any subset \(S\subseteq\mathcal A\). Replace the latent prior by \(\nu_+\) on precisely the groups in \(S\), preserving \(\nu_-\) elsewhere. Under this alternative, the mean of the target and hence of the output is larger by \(\gamma_d w(S)\).

For each group in \(S\), its first \(d-1\) binary labels have the same joint law under the two priors: the probability of every binary word of that length is a polynomial in its conditional probability of degree at most \(d-1\). Couple these initial words identically, couple all group observations and the private seed identically, and complete each group's subsequent conditional label stream with its proper law. Until a \(d\)th observation of some group in \(S\), the two runs have identical observations, stopping decisions, and outputs. Therefore, since the output range has width one,

\[
 \Pr_-(C\cap S\ne\varnothing)\ge\gamma_d w(S)
 \qquad\text{for every }S\subseteq\mathcal A.
\tag{6}
\]

All inequalities use the *same* reference distribution. No separate hard input is chosen after choosing \(S\).

Here is the finite random-set selection fact used on (6). If a random subset \(C\) has probabilities \(r_D=\Pr(C=D)\), then numbers \(z_{D,a}\ge0\), supported on \(a\in D\), satisfying

\[
 \sum_{a\in D}z_{D,a}\le r_D,
 \qquad \sum_{D:a\in D}z_{D,a}=\gamma_d w_a
\tag{7}
\]

exist exactly when (6) holds. To prove sufficiency, form a flow network with capacities \(r_D\) from the source to subset vertices, infinite-capacity arcs from \(D\) to its elements, and capacities \(\gamma_dw_a\) from element vertices to the sink. A finite cut separating the elements in \(S\) from the source has capacity at least
\(\gamma_d(1-w(S))+\Pr(C\cap S\ne\varnothing)\), which is at least \(\gamma_d\). Conversely every full flow implies (6). The finite max-flow/min-cut theorem proves (7). This is the finite Hall–Artstein random-selection criterion.

For each realized \(D\) with \(r_D>0\), choose an element \(a\in D\) with probability \(z_{D,a}/r_D\), and otherwise declare failure. The chance of success is exactly \(\gamma_d\); the unconditional chance of selecting \(a\) is \(\gamma_dw_a\).

Implement this reference experiment using the true iid group stream, but privately generate the latent \(p_a\)'s and **fake** labels for the estimator. These reference labels do not use the unknown true conditional labels. Every queried true pair nevertheless supplies its group and its true label, which can be retained separately. Thus the reference stopping time, random set, and flow-based selection are all independent of actual labels conditional on the group stream. On failure, begin a fresh reference episode with new private randomness on the unused stream. The expected total query cost until success is

\[
 \frac{\mathbb E_-T}{\gamma_d}\le\frac M{\gamma_d}.
\tag{8}
\]

For clarity, (8) does not require episode duration to be independent of success. If \(c=\mathbb E_-T\) and \(L\) is the total cost, the fresh-restart identity is \(\mathbb EL=c+(1-\gamma_d)\mathbb EL\); alternatively sum the expected costs of episode \(j\), which equal \((1-\gamma_d)^{j-1}c\). A fresh episode uses iid unused observations after an almost surely finite stopping time. Conditional on success the selected group has law \(w\), and it has at least \(d\) observations in the successful episode. This is an admissible acquisition rule, so \(V_d(q,w)\le M/\gamma_d\). Taking the infimum over estimators proves (5). \(\square\)

**Output-range variant.** If the estimator's allowed output is an interval \([L,U]\) containing \([0,1]\), with width \(W=U-L\), the same argument gives
\[
 (\gamma_d/W)V_d(q,w)\le M_d^{[L,U]}(q,w)\le V_d(q,w).
\tag{9}
\]
The flow now allocates mass \(\gamma_d/W\). Thus the conclusion is not restricted to Bernoulli outputs, and applies to a fixed signed bound \(|Z|\le B\) with \(W=2B\), provided \(B\ge1\). Enlarging an output bound changes the proved comparison constant and is never done as the accuracy changes.

**Corollary 1.1 (one common hard reference).** The proof gives the stronger inequality
\[
\gamma_d V_d(q,w)\le
\mathbb E_{p\sim\nu_-^{\otimes K}}\mathbb E_pT
\]
for every exact estimator, with the extended-real interpretation if the reference mean is infinite. For \(d=2\), \(\nu_-=\delta_{1/2}\); hence
\[
\tfrac14V_2(q,w)\le\mathbb E_{p_a\equiv1/2}T.
\]
Thus the same fixed conditional vector is a constant-factor hard input for every finite mass profile, target marginal, and admissible estimator. This is a consequence of the common reference in the proof, not a separate lower-bound method.


## 4. Finite optimization and certificates

### 4.1. Occupation program and policy recovery

Let \(\mathcal S=\{0,1,\ldots,d\}^K\). A state \(s\) records each observed count capped at \(d\). After querying group \(a\), the new state is \(s^{+a}\), where only coordinate \(a\) is increased, up to \(d\). Write
\[
 P_{s,t}=\sum_{a:s^{+a}=t}q_a.
\]

The variables are \(x_s\ge0\), the expected number of query actions taken from \(s\), and \(z_{s,a}\ge0\), the probability of terminating in state \(s\) and choosing \(a\). Impose \(z_{s,a}=0\) when \(s_a\lt d\). The linear program is

\[
 \begin{split}
 \text{minimize }&\sum_s x_s,\\
 \text{subject to }&x_s+\sum_a z_{s,a}
       -\sum_t P_{t,s}x_t=\mathbf1_{\{s=0\}},\quad s\in\mathcal S,\\
 &\sum_s z_{s,a}=w_a,\quad a\in\mathcal A,\\
 &x_s,z_{s,a}\ge0.
 \end{split}
\tag{10}
\]

**Theorem 2 (finite certificate and executable policy).** The minimum in (10) is attained and is exactly \(V_d(q,w)\). For rational \(q,w\), its data and an optimal basic solution are rational. An optimal policy uses only capped counts and private randomness. The state space has \((d+1)^K\) states; no polynomial-in-\(K\) running-time claim is made.

**Proof.** Any acquisition rule of finite mean, including one depending on its entire history, produces the occupation variables above. Predictability of each query gives the incoming flow term, and counting visits before termination gives every balance equation. The expected number of queries is the objective. This proves that the LP optimum is no greater than \(V_d(q,w)\).

The LP is feasible: privately choose \(J\sim w\), then wait for \(d\) occurrences of \(J\). Its mean is \(d\sum_a w_a/q_a<\infty\). If \(C\) is that cost, restricting the objective to \(\sum_sx_s\le C\) gives a closed bounded set: every \(x_s\le C\), and each \(z_{s,a}\le w_a\le1\). Thus a minimizing solution exists.

Given a feasible finite solution, first delete any query self-loop at the all-complete state if its strictly incoming mass is zero. This leaves feasibility unchanged and reduces cost; such a loop is absent from any optimum. Put \(h_s=x_s+\sum_a z_{s,a}\). At a reached state with \(h_s>0\), query with probability \(x_s/h_s\) and stop selecting \(a\) with probability \(z_{s,a}/h_s\). States with \(h_s=0\) are never reached under the constructed policy and may be assigned arbitrary actions. We next justify that the policy's actual occupations equal the prescribed ones, so a finite LP flow is not mistaken for a proper policy without proof.

All transitions either strictly increase the capped count vector or remain at the same state. Write \(Q_s=P_{s,s}=\sum_{a:s_a=d}q_a\). For every nonterminal capped state \(s\ne(d,\ldots,d)\), positivity of all \(q_a\) gives \(Q_s<1\). If \(\alpha_s=x_s/h_s\), the expected number of visits to \(s\) is its incoming mass from strictly smaller states divided by \(1-\alpha_sQ_s\). Induction in the sum of coordinates, using (10), identifies this number with \(h_s\). At the all-complete state \(s_*\), there are no strict successors and \(Q_{s_*}=1\). If positive incoming mass reaches \(s_*\), its balance equation forces \(\sum_a z_{s_*,a}>0\), so \(\alpha_{s_*}<1\), and the same geometric formula applies. If no incoming mass reaches \(s_*\), any artificial self-loop flow \(x_{s_*}>0\) can be deleted without changing feasibility and only lowers cost. It is absent from an optimum.

Every positive incoming state is therefore left or terminated at almost surely, the policy terminates almost surely, and its expected total query count is \(\sum_sx_s\). Its terminal selection probabilities are \(\sum_s z_{s,a}=w_a\). It attains the optimal LP cost, proving equality. Rationality follows from ordinary finite rational linear programming. \(\square\)

Combining Theorems 1 and 2 gives an explicit algorithm within \(4^{d-1}\) of the infimum over all admissible unknown-label exact estimators for **every** finite known mass profile, including arbitrarily many simultaneous scales. A dual feasible solution supplies a lower certificate for all such estimators, not just for group-only algorithms. LP duality and the occupation-measure formalism themselves are standard constrained-MDP facts; the universal statistical interpretation depends on Theorem 1.

### 4.2. Bellman dual

Use capped count states

\[
\mathcal S=\{0,1,\ldots,d\}^K,\qquad
D(s)=\{a:s_a=d\},\quad U(s)=\{a:s_a\lt d\}.
\]

For a vector \(\lambda\in\mathbb R^K\), define \(V_\lambda(s)\) to be the minimum of

\[
\mathbb E_s[T-\lambda_J]
\]

over collision extractors with no output-marginal constraint. Here \(T\) counts only additional queries after state \(s\). This is an ordinary finite optimal stopping problem with bounded terminal costs. A rule that always waits until all groups have appeared \(d\) times has finite mean, so every state has a finite value.

For the full state \(s=(d,\ldots,d)\),

\[
V_\lambda(s)=-\max_a\lambda_a.
\]

For every other state the exact recursion is

\[
V_\lambda(s)=\min\left\{
-\max_{a\in D(s)}\lambda_a,
\frac{1+\sum_{a\in U(s)}q_aV_\lambda(s+e_a)}
{\sum_{a\in U(s)}q_a}
\right\},                                      \tag{D1}
\]

with the first term interpreted as \(+\infty\) when \(D(s)=\varnothing\). It is evaluated in decreasing total count. The denominator handles self-loops caused by already saturated groups; it is not an approximation.

To verify (D1), before eliminating self-loops the Bellman equation is

\[
V(s)=\min\{a,\ b+rV(s)\},
\quad a=-\max_{D(s)}\lambda_a,
\quad b=1+\sum_{U(s)}q_aV(s+e_a),
\quad r=\sum_{D(s)}q_a<1.
\]

The unique solution is \(\min\{a,b/(1-r)\}\). Stopping or continuing according to which term attains the minimum gives a deterministic stationary optimum for this unconstrained problem; ties may be randomized.

The constrained acquisition value is

\[
V_d(q,w)=\sup_{\lambda\in\mathbb R^K}
\{w\cdot\lambda+V_\lambda(0)\}.                 \tag{D2}
\]

**Proof.** For every feasible extractor, \(\mathbb E\lambda_J=w\cdot\lambda\), hence \(\mathbb ET\ge w\cdot\lambda+V_\lambda(0)\). The reverse inequality is finite linear-program duality for the occupation-flow LP. The primal is feasible: privately choose \(J\sim w\), then read until its \(d\)-th occurrence, with mean \(d\sum_a w_a/q_a<\infty\). It is bounded below by zero. Eliminating the state-value dual variables via their largest feasible Bellman solution gives (D2). No interchange of an infinite family of unknown label laws is used here.

Translation \(\lambda\mapsto\lambda+c\mathbf1\) leaves the dual objective invariant. Thus one coordinate may be fixed to zero. For rational \(q,w\), the primal and dual have rational coefficients, so exact rational optimal witnesses and a rational randomized Markov policy exist. This is a finite, explicit calculation, not an implicit quantification over the original unknown-label estimators. The state space is exponential in \(K\); no polynomial-time claim in arbitrary dimension is made.

### 4.3. Exact state aggregation

Suppose categories lie in \(J\) blocks, each with \(m_j\) equal probabilities, and the requested marginal is uniform within each block. Average the finite occupation measures of a feasible policy over all within-block permutations. The averaged flow remains feasible, preserves its objective and terminal block masses, and is invariant under these permutations. Recover the stationary randomized policy from this invariant flow by Theorem 2. Transition and block-selection probabilities depend only on the orbit of the count vector. The resulting state can therefore be taken to be

\[
n_{j,0},\ldots,n_{j,d}\ge0,\qquad
\sum_{k=0}^d n_{j,k}=m_j,
\]

where \(n_{j,k}\) counts the categories in block \(j\) that have occurred \(k\) times, capped at \(d\). If one category in that block has probability \(r_j\), the transition \(k\to k+1\) has probability \(r_j n_{j,k}\), and saturated categories supply the self-loop. A terminal action chooses any block with \(n_{j,d}>0\), then chooses uniformly among its completed categories. Symmetry yields the required individual marginals once the block masses are correct.

The aggregated state count is

\[
\prod_{j=1}^J\binom{m_j+d}{d}.                  \tag{D13}
\]

The aggregated occupation LP has exactly the same optimum as the unsymmetrized one. It is polynomial in the total number of categories for fixed \(d\) and fixed number \(J\) of distinct probability levels. Its arithmetic bit complexity is that of an explicitly constructed rational LP; no constant-time real arithmetic or polynomial bound when \(J\) grows is asserted.

## 5. Sharp dependence on the source law

### 5.1. Two groups

**Theorem 3.** For \(d=2\), \(q=(p,r)\), \(r=1-p\), \(1/2\le p<1\),

\[
V_2(q)=2+p.                                      \tag{D3}
\]

At \(p=1\), after the zero-mass group is deleted the value is \(2\), so the right-hand limit at this boundary is discontinuous.

**Achieving algorithm.** Read until the first repeated category. If the rare group repeats first, return it. If the common group repeats before the rare group has appeared, return the common group. The remaining possibility is that the first three categories are either rare–common–common or common–rare–common, giving capped state \((2,1)\). At that state continue until the next rare category with probability

\[
\gamma=\frac{2p-1}{2p};
\]

otherwise return the common group immediately. On continuation return the rare group.

The rare group wins the initial collision with probability \(r^2(1+2p)\). The probability of reaching state \((2,1)\) at that collision is \(2p^2r\). Therefore its final output probability is

\[
r^2(1+2p)+2p^2r\gamma=r.
\]

The expected first collision count is \(2+2pr\). Continuing from \((2,1)\) costs \(1/r\) further queries. The total is

\[
2+2pr+2p^2r\gamma/r=2+p.
\]

**Matching lower bound.** Use (D2) with \(\lambda_0=0\), \(\lambda_1=1/r\). The Bellman recursion gives

\[
V(2,0)=V(2,1)=0,\quad
V(1,1)=0,\quad V(1,0)=1,\quad V(0,1)=0.
\]

Here states with second coordinate two have value \(-1/r\). Consequently \(V(0,0)=1+p\), and the dual objective is

\[
r(1/r)+(1+p)=2+p.
\]

This proves (D3) without numerical optimization. Its interpretation is precise: (D3) is an exact collision-extraction value; the original bounded-estimation optimum is bounded by the constant-factor reduction and is not asserted to equal (D3).

### 5.2. Partition composition

**Proposition 4.** For every partition \(B_1,\ldots,B_J\) of the positive support of \(q\), let \(q^{(j)}=q(\cdot\mid B_j)\). Then

\[
V_d(q)\le 1+\sum_{j=1}^J\bigl(V_d(q^{(j)})-1\bigr). \tag{D4}
\]

**Proof.** Read the first category. Its block \(j\) is sampled with probability \(\pi_j=q(B_j)\). Feed this first category, which conditionally has law \(q^{(j)}\), as the first query to an optimal within-block extractor. Supply subsequent within-block queries by discarding all observations outside the chosen block. The within-block extractor must make at least one query, so its expected remaining conditional-query count is \(V_d(q^{(j)})-1\). Each further accepted query costs \(1/\pi_j\) original queries in mean. Its output within block has marginal \(q^{(j)}\), so the overall output marginal is exactly \(q\). Averaging the remaining cost gives (D4). One can use \(\eta\)-optimal extractors and pass to the infimum if optimal attainment has not yet been established.

The first observation is reused. Applying the rule to singleton blocks gives the familiar \(1+(d-1)K\) bound. Applying it to comparable-mass blocks and an independently verified thinning procedure recovers the prior dyadic upper order. This composition identity supplies the blockwise upper constructions used below.

### 5.3. Uniform birthday constants

Let \(u_m\) be uniform on \(m\) categories, and let \(\sigma_{m,d}\) be the first time any category has appeared \(d\) times. Put \(H_{m,d}=\mathbb E\sigma_{m,d}\).

**Proposition 5.**

\[
V_d(u_m)=H_{m,d}
=m\int_0^\infty e^{-mu}
\left(\sum_{k=0}^{d-1}\frac{u^k}{k!}\right)^mdu.     \tag{D5}
\]

The equality follows because every extractor must wait at least until the first \(d\)-fold collision, while returning that collision winner has the required uniform marginal by symmetry. Poissonization at total rate one gives the integral. The Poisson interarrival times are independent of the category sequence and have mean one, so expected clock time equals expected query count.

Writing \((\sum_{k\lt d}u^k/k!)^m=\sum_r c_ru^r\), the exact value is the finite rational sum

\[
H_{m,d}=\sum_{r=0}^{m(d-1)}c_r\frac{r!}{m^r}.       \tag{D6}
\]

For fixed \(d\), standard rescaling of the survival integral gives

\[
H_{m,d}\sim (d!)^{1/d}\Gamma(1+1/d)m^{1-1/d}.       \tag{D7}
\]

For clarity about domination: on times \(t\le m\), a single category has at least \(d\) Poisson arrivals with probability at least \(e^{-1}(t/m)^d/d!\), giving a uniform integrable majorant after rescaling by \(m^{1-1/d}\). Beyond time \(m\), independent length-\(m\) blocks have collision probability bounded away from zero and in fact failure at most \(e^{-c_dm}\). Their integrated remainder is negligible on that scale. Pointwise convergence of the survival function is \(\exp(-x^d/d!)\).

### 5.4. Exact rare-block discontinuity

**Theorem 6.** Fix a positive finite group law \(q\) and a positive integer \(m\). Introduce a new, disjoint uniform block of total mass \(\delta\):

\[
Q_\delta=((1-\delta)q,\delta u_m),\qquad0<\delta<1.
\]

Then

\[
\lim_{\delta\downarrow0}V_d(Q_\delta)
=V_d(q)+H_{m,d}-1.                              \tag{D8}
\]

Thus a block of arbitrarily small total probability has a strictly positive exact acquisition-cost jump. For large fixed \(m\), the jump is of birthday order \(m^{1-1/d}\), and not proportional to its vanishing mass.

#### 5.4.1. Upper bound

Proposition 4 with the old and new blocks gives

\[
V_d(Q_\delta)\le V_d(q)+H_{m,d}-1
\]

for every \(\delta\). It uses the same iid oracle throughout.

#### 5.4.2. A universal charge after the first new-block observation

Let \((T,J)\) be any feasible extractor under \(Q_\delta\). Let \(\tau\) be the first observation in the new block and let \(N_B(T)\) be its total number of observations by \(T\). The conditional category stream inside the new block is iid uniform on \(m\) categories.

For a nonempty new-block count state \(s\) that has not yet collided, let \(h(s)\) be the expected number of further uniform draws to its first \(d\)-fold collision; set \(h(s)=0\) once a collision exists. Define \(h_1=H_{m,d}-1\). Every one-observation state has \(h=h_1\) by symmetry. Every nonempty state can only be more advanced than a one-observation state, so

\[
0\le h(s)\le h_1.
\]

The potential \(\psi(s)=h_1-h(s)\) is nonnegative, starts at zero immediately after the first block observation, and equals \(h_1\) on any collided state. At every further uniform draw its expected increment is one before collision and zero afterwards. Stopping, truncation and monotone convergence therefore imply

\[
\mathbb E[(N_B(T)-1)_+]
\ge\mathbb E\psi(s_T)
\ge h_1\Pr(\text{a new-block collision is read by }T)
\ge h_1\delta,                                  \tag{D9}
\]

because the prescribed output marginal selects the new block with probability \(\delta\).

Predictability and independence of the next membership indicator give the exact identity

\[
\mathbb E[(N_B(T)-1)_+]
=\delta\,\mathbb E[(T-\tau)_+].                  \tag{D10}
\]

Hence \(\mathbb E[(T-\tau)_+]\ge h_1\). For every fixed integer \(L\),

\[
(T-\tau)_+\le(T-L)_++L\mathbf1_{\{\tau\le T\}},
\quad
\Pr(\tau\le T)\le\mathbb EN_B(T)=\delta\mathbb ET.
\]

Consequently

\[
\mathbb E[(T-L)_+]\ge h_1-L\delta\mathbb ET.       \tag{D11}
\]

The charge is a tail-cost charge. It cannot be paid from the bounded-duration portion of a limiting old-law experiment.

#### 5.4.3. Limit of the bounded-duration part

Take any sequence \(\delta_n\downarrow0\) attaining the lower limit, and optimal randomized Markov policies for the finite capped-count LP. Their means are uniformly at most \(C=V_d(q)+H_{m,d}-1\), by the upper bound. The product of their finite action simplices is compact. Pass to a subsequence whose action probabilities converge at every state.

When the new-block mass is zero, the limiting policy stays in states with all new counts zero. For each fixed horizon \(L\), the distribution of its stopped old-category histories and \(T\wedge L\) is the limit of the corresponding finite-horizon distributions. Markov's inequality \(\Pr(T>L)\le C/L\) shows almost sure termination of the limiting policy. Moreover, finite-horizon convergence gives \(\mathbb E(T_0\wedge L)\le C\) for every \(L\); monotone convergence, not the tail bound alone, gives \(\mathbb ET_0\le C\). The limit returns each old group \(a\) with probability \(q_a\): the new-group terminal probability is \(\delta_n\to0\), while all missing terminal mass beyond \(L\) is at most \(C/L\). A terminal action can only select a group with \(d\) observations, since that restriction is closed under the policy limit. The limiting policy is therefore a feasible extractor for \(q\), with mean \(\mathbb ET_0\ge V_d(q)\).

Combining (D11) with the convergence of \(\mathbb E(T\wedge L)\) gives

\[
\liminf_n\mathbb ET_n
\ge\mathbb E(T_0\wedge L)+h_1.
\]

Let \(L\to\infty\) to obtain the lower half of (D8). Every limit in this proof has fixed finite \(q,m,d\). No uniformity in a simultaneously growing \(m\) is silently asserted.

#### 5.4.4. Consequence for several separated blocks

Start with a uniform block of size \(m_0\), then successively adjoin disjoint uniform blocks of sizes \(m_1,\ldots,m_J\), each with a new small total mass. The iterated limit, taking the last added mass to zero first and proceeding backwards, is exactly

\[
1+\sum_{j=0}^J(H_{m_j,d}-1).                     \tag{D12}
\]

Since \(H_{m,d}-1\asymp_d m^{1-1/d}\), these are explicit known-law families for which the sum of the collision costs across distinct mass scales is necessary and sufficient. This replaces the old separated-singleton linear example by a sharp block-valued multiscale statement with exact limiting constants. It does not assert that the dyadic sum is tight for every law; the finite LP is the complete all-law characterization.

#### 5.4.5. Exact worst-law acquisition value

For every \(K\ge1\) and \(d\ge2\),

\[
\sup_{q\in(0,1]^K:\,\sum_aq_a=1}V_d(q)
       =1+(d-1)K.                              \tag{D12a}
\]

For the upper bound, partition into singletons in (D4), or read one anchor group and wait for its next \(d-1\) appearances. The mean is exactly \(1+\sum_aq_a(d-1)/q_a=1+(d-1)K\). For the lower bound, start with \(K=1\), where \(V_d=d\). Each addition of an infinitesimal singleton raises the limiting value by \(H_{1,d}-1=d-1\), by Theorem 6. Induction, choosing each positive added mass sufficiently small after fixing the preceding law, produces positive \(K\)-group laws arbitrarily close to the right-hand side. The expression is a supremum; no assertion of interior attainment is needed. This is an exact acquisition constant, not an exact constant for \(M_d(q)\), whose established relation to \(V_d(q)\) is multiplicative up to \(\gamma_d\).

## 6. Countable supports and reweighting

### 6.1. Natural weights

We now pass from a finite group alphabet to countably infinite positive support while keeping the source distribution known and fixed.

**Theorem 8 (fixed-reference infinite-mean obstruction).** Let \(q\) be any known distribution with infinitely many positive masses. Let \(d\ge2\), and let a single bounded-output procedure be exactly unbiased for
\(\sum_aq_a p_a^d\) for every conditional vector \(p\in[0,1]^{\mathbb N}\). Suppose it stops almost surely at every such vector. Then

\[
 \mathbb E_{p_a\equiv1/2}T=\infty.
\tag{11}
\]

This is stronger than saying that the worst-case mean is infinite: it identifies the same fixed reference vector for every admissible algorithm.

**Proof.** Let the output lie in an interval of finite width \(W\). Fix a positive-mass group \(a\). Compare the reference \(p_b=1/2\) for every \(b\) with an alternative that leaves all other groups unchanged and draws \(p_a\) to be zero or one with equal probabilities. The first label from \(a\) has the same law in both experiments. Couple all observations identically up to the second appearance of \(a\). Exactness changes mean output by
\(q_a\Delta_d\), where \(\Delta_d=1/2-2^{-d}>0\). Thus
\[
 \Pr_0(\tau_{a,2}\le T)\ge(\Delta_d/W)q_a.
\tag{12}
\]
Predictability and independence of the next group give
\[
 \Pr_0(\tau_{a,2}\le T)
 \le q_a\,\mathbb E_0\sum_{t=1}^{T}
                 \mathbf1_{\{N_a(t-1)\ge1\}}.
\tag{13}
\]
Now take a sequence of distinct positive-mass groups \(a_j\). On every path with finite \(T\), only finitely many groups have been observed, so the sum inside (13) is eventually zero as \(j\to\infty\). It is bounded by \(T\). If \(\mathbb E_0T<\infty\), dominated convergence would make the right side of (13), divided by \(q_{a_j}\), tend to zero, contradicting (12). \(\square\)

Consequently, for the exact conditional-power target and known fixed \(q\), a bounded-output procedure with a uniformly finite mean exists **if and only if** the positive support of \(q\) is finite. Sufficiency follows from choosing the first group and waiting for \(d-1\) further observations of it, whose mean is \(1+(d-1)|\operatorname{supp}q|\). The stronger pointwise necessity (11) applies even if no uniform mean promise was made. This classification concerns conditional powers; it is not a classification of all intrinsic Bernoulli target functions.

### 6.2. A complete geometric-block phase diagram

This section is an explicitly stated extension of the known-law model. The observation law is still an ordinary iid stream of pairs; there is no conditional-sampling oracle. The target weights are known and may differ from the group probabilities. The conclusion is an existence classification for a uniformly finite mean over the unknown conditional label parameters, not an assertion that every parameter point has infinite mean below the boundary.

Fix \(d\ge2\), \(a>0\), and \(b>0\). Partition the countable group set into disjoint finite blocks \(B_j\), \(j=0,1,\ldots\), with

\[
m_j=|B_j|=2^j,\qquad
\pi_j=(1-2^{-a})2^{-aj},\qquad
\eta_j=(1-2^{-b})2^{-bj}.
\]

Every group in \(B_j\) has input probability \(\pi_j/m_j\), and the target is

\[
\theta(p)=\sum_{j=0}^{\infty}\frac{\eta_j}{m_j}
             \sum_{u\in B_j}p_u^d.                  \tag{D15}
\]

The weights sum to one, so \(0\le\theta(p)\le1\). Let \(\alpha_d=1-1/d\).

**Theorem 9.** There exists an exact \([0,1]\)-valued estimator of (D15), using only the iid pair stream and private randomness, with

\[
\sup_{p\in[0,1]^{\mathbb N}}\mathbb E_pT<\infty
\]

if and only if

\[
b>a+\alpha_d.                                   \tag{D16}
\]

The critical boundary \(b=a+\alpha_d\) is impossible as well. For \(d=2\), every exact bounded estimator has infinite mean at the single parameter point \(p_u=1/2\) for every \(u\) whenever \(b\le a+1/2\).

#### 6.2.1. Sufficiency

Choose the block index \(J\) privately with distribution \(\eta\). Retain just the iid observations whose groups belong to \(B_J\), waiting in the original pair stream for each retained observation. Stop when one retained group first occurs \(d\) times, and output the product of its \(d\) labels.

Inside the selected block the category law is uniform. Permutation symmetry makes the first completed group's marginal uniform on that block, while stopping and winner selection do not use its genuine labels. The output is therefore unbiased for (D15). Its mean cost, independent of \(p\), is

\[
\sum_{j\ge0}\eta_j\frac{H_{m_j,d}}{\pi_j}
\asymp_{a,b,d}\sum_{j\ge0}2^{j(a-b+\alpha_d)}.
                                                        \tag{D17}
\]

The series converges exactly under (D16). The waiting time \(1/\pi_j\) is charged in original iid input queries; no free restriction to a block is used.

#### 6.2.2. A block collision charge valid at a common reference prior

Let an exact estimator take values in one fixed bounded interval \(I\) of width \(W>0\), uniformly over all conditional parameters. Use one product reference prior \(\nu_-^{\otimes\mathbb N}\), where \(\nu_-\) and \(\nu_+\) match all moments below \(d\), with positive \(d\)-th moment gap \(\gamma_d\). The collision charge below requires only \(\mathbb E_0T<\infty\). A finite worst-case mean \(M\) implies this condition by averaging, with \(\mathbb E_0T\le M\). For the first assertion of Theorem 9, take \(I=[0,1]\) and \(W=1\).

For each fixed block \(B_j\), switch the parameter prior from \(\nu_-\) to \(\nu_+\) only on that finite block. The expectations of the target under these two priors differ by \(\gamma_d\eta_j\). The distributions of the first \(d-1\) conditional labels in each affected group coincide: the probability of any binary word of that length is a polynomial of degree at most \(d-1\) in its group's parameter. Thus these initial labels can be coupled identically, jointly across groups. The stopped outputs can differ only after some group in \(B_j\) has been observed \(d\) times. Since the two coupled outputs lie in an interval of width \(W\),

\[
\mathbb P_0(\text{some group in }B_j\text{ has }d
\text{ observations by }T)\ge \gamma_d\eta_j/W.      \tag{D18}
\]

Write \(\tau_j\) for the first input observation in block \(B_j\), and let \(N_j(T)\) be the number of its input observations by \(T\). The same uniform-block potential as in Section 5.4 applies even when \(T\) uses labels: conditionally on every past history, the next category is still an independent draw from the known input law. With \(h_j=H_{m_j,d}-1\), it gives

\[
\mathbb E_0[(N_j(T)-1)_+]
\ge h_j\,\mathbb P_0(\text{a }d\text{-collision in }B_j\text{ by }T)
\ge \gamma_d\eta_jh_j/W.                            \tag{D19}
\]

For completeness, the potential after the first block draw is \(h_j-h(s)\), where \(h(s)\) is the expected additional number of uniform block draws to the first \(d\)-collision. It starts at zero, remains between zero and \(h_j\), is \(h_j\) after collision, and has conditional expected increment one on each subsequent block draw before collision. Stopping at \(T\wedge L\), then using monotone convergence for the draw count and bounded convergence for the potential, proves (D19).

The predictable-sampling identity is

\[
\mathbb E_0[(N_j(T)-1)_+]
=\pi_j\mathbb E_0[(T-\tau_j)_+].                \tag{D20}
\]

Indeed the left side is the expectation of \(\sum_{t\ge1}\mathbf1\{t\le T,\tau_j\lt t,A_t\in B_j\}\); the first two indicator conditions are measurable before input \(t\), so the third has conditional probability \(\pi_j\). Combining (D19) and (D20) yields

\[
\mathbb E_0[(T-\tau_j)_+]
\ge \frac{\gamma_d}{W}\frac{\eta_j}{\pi_j}(H_{m_j,d}-1).
                                                        \tag{D21}
\]

#### 6.2.3. Necessity, including the critical boundary

Since \(\mathbb E_0T<\infty\), \(T<\infty\) almost surely. Every finite input path visits only finitely many of the disjoint blocks. Hence

\[
(T-\tau_j)_+\longrightarrow0
\quad\text{almost surely as }j\to\infty,
\]

with the convention that this quantity is zero if the block has not appeared by \(T\). It is bounded by the integrable random variable \(T\). Dominated convergence makes the left side of (D21) tend to zero. But by the uniform birthday asymptotics,

\[
\frac{\eta_j}{\pi_j}(H_{m_j,d}-1)
\asymp_{a,b,d}2^{j(a-b+\alpha_d)}.               \tag{D22}
\]

This does not tend to zero when \(b\le a+\alpha_d\), a contradiction. For \(d=2\), take \(\nu_-=\delta_{1/2}\) and \(\nu_+=(\delta_0+\delta_1)/2\). They match degree-one moments and have degree-two gap \(1/4\). For the additional statement, assume only that the mean at the fixed reference parameter \(p_u=1/2\) is finite. This is precisely \(\mathbb E_0T<\infty\), so (D18)--(D22), with the fixed width \(W\), give the same contradiction. No uniformly finite mean assumption on the other parameter points is needed.

For \(d>2\), the chosen matching reference prior is generally nondegenerate. The argument excludes a uniform finite mean; it does not by itself exclude finite but unbounded pointwise mean across all parameter points. When the natural weights equal the input masses, \(b=a\), Theorem 8 supplies that obstruction for every \(d\ge2\).

#### 6.2.4. Scope relative to the finite all-law question

Theorem 9 is a complete analytic feasibility criterion on a parameterized countable class, with a sharp critical boundary governed by the collision exponent. Its proof uses only a block lower bound and dominated convergence. It does not prove that the dyadic sum in the original finite known-law bound is always necessary: for finitely many blocks at the critical relation, a maximum lower bound still leaves a possible number-of-blocks gap. The exact finite acquisition LP remains the complete computable characterization in that generality.

## 7. Approximate bias and partial acquisition

**Proposition 10 (approximate-bias sandwich).** Let \(V_d^{\rm part}(q,\eta)\) minimize mean queries over category-only procedures that return either a completed group or a dummy symbol. If \(r_a\) is the probability of returning \(a\), impose

\[
0\le r_a\le q_a,\qquad \sum_a r_a\ge1-\eta.
\]

Returning zero on dummy and the label product otherwise has mean \(\sum_a r_a p_a^d\); its downward bias is at most \(\eta\), uniformly in \(p\). The same occupation LP computes this value, with a dummy terminal action and linear inequalities replacing exact marginal constraints.

For an arbitrary \([0,1]\)-valued estimator with uniform absolute bias at most \(\varepsilon\), the subset moment-matching argument gives

\[
\Pr(S_T\cap B\ne\varnothing)\ge \gamma_dq(B)-2\varepsilon
\quad\text{for all }B.
\]

Finite max-flow/min-cut supplies a selection subdistribution \(r\le \gamma_dq\) of total mass \(h\ge \gamma_d-2\varepsilon\). One reference-model episode therefore selects \(a\) with probability \(r_a\), or dummy with probability \(1-h\). On dummy, retry independently with probability

\[
\frac{1-\gamma_d}{1-h}\le1,
\]

and otherwise terminate with dummy. Every episode has total terminating probability \(\gamma_d\); the final category marginal is \(r/\gamma_d\), total dummy mass at most \(2\varepsilon/\gamma_d\), and expected total cost is \(\mathbb ET/\gamma_d\). Thus

\[
\gamma_d V_d^{\rm part}(q,2\varepsilon/\gamma_d)
\le M_{d,\varepsilon}(q)
\le V_d^{\rm part}(q,\varepsilon),              \tag{D14}
\]

for \(0\le\varepsilon<\gamma_d/2\). The cost/success dependence inside an episode is harmless: the standard renewal equation uses the unconditional episode mean and the independent fresh restart. The left and right tolerances differ by a fixed \(d\)-dependent factor. This is a rigorously stated resource sandwich, not a same-tolerance multiplicative characterization.

The same proof works with an arbitrary finite target vector w: replace the marginal caps q by w and keep the query-transition law q unchanged. The upper and lower tolerances in (D14) differ by a fixed factor; this is not a claim of same-tolerance multiplicative optimality.


## 8. Conditional scoring applications

### 8.1. Conditional divergence

Let a query return an iid pair `(A,Y)`, where A has known positive masses q_a and Y conditional on A=a is Bernoulli with unknown probability p_a. The vector of reported forecasts f_a in [0,1] is known. Let w be a known probability vector supported where q is positive. Consider

\[
D_w(f,p)=\sum_a w_a(p_a-f_a)^2.
\tag{A1}
\]

This is a weighted conditional Brier divergence. When A indexes the distinct reported forecast values and w=q, it is the population reliability component of the usual Brier decomposition. With a more refined grouping A it instead measures conditional forecast accuracy at that refinement; it need not equal ordinary calibration error computed by pooling all equal forecasts. In a designed audit, q can represent the known source sampling design and w the population or policy weights under which conditional forecast accuracy is to be assessed. The latter interpretation is a mathematical use case, not an empirical deployment claim.

The ordinary single-observation Brier loss already satisfies

\[
\mathbb E[(Y-f_A)^2]
=\sum_aq_a\{(p_a-f_a)^2+p_a(1-p_a)\}.
\tag{A2}
\]

Thus one bounded observation estimates ordinary expected Brier loss. The conditional divergence (A1) removes the conditional outcome variance. It is this subtraction, not evaluation of ordinary Brier loss, that creates the repeated-group requirement.

Ferro and Fricker study the bias in the reliability and resolution components for fixed-size iid forecast-verification samples, including impossibility of an unbiased decomposition in their model [B1]. Boeken, Zoeter and Mooij use unbiased conditional divergence estimates to obtain proper evaluation of conditional performative forecasts; their displayed Brier estimator contains denominators n_a−1 and explicitly requires n_a≥2 for every group [B2, §5, Lemma 1]. These are relevant motivations, but neither result in the checked scope supplies the all-algorithm sequential cost theorem below.

### 8.2. Paired score

Let V_2(q,w) be the acquisition value defined in this manuscript: observe only group identities, stop and select J with law w, with at least two observations of J available. Store the first two true binary labels from that group and return

\[
Z_f=(Y_{J,1}-f_J)(Y_{J,2}-f_J).
\tag{A3}
\]

The acquisition policy ignores true labels. Conditional on its group history, selection and private randomness, the selected pair is independent Bernoulli(p_J). Hence

\[
\mathbb E[Z_f\mid J=a]=(p_a-f_a)^2,
\qquad \mathbb E Z_f=D_w(f,p).
\tag{A4}
\]

For every f_a∈[0,1], the possible products are f_a², (1−f_a)² and −f_a(1−f_a). Therefore

\[
-\frac14\le Z_f\le1.
\tag{A5}
\]

The same fixed interval works for every q,w,p,f. The score requires repeated observations only in the eventually selected group. It does not assume that every group has been covered twice. All discarded joint observations still count toward runtime; there is no free conditional sampling oracle.

### 8.3. All-procedure constant-factor guarantee

For fixed q,w,f on a finite group set, define

\[
M_D(q,w;f)
=\inf\left\{\sup_p\mathbb E_pT:
\mathbb E_p Z=D_w(f,p)\ \forall p,
\ Z\in[-1/4,1],\ T<\infty\ \text{a.s. for all }p\right\}.
\tag{A6}
\]

**Theorem 11.** For every finite positive q, known w and f,

\[
\frac15 V_2(q,w)\le M_D(q,w;f)\le V_2(q,w).
\tag{A7}
\]

An optimal acquisition policy is consequently within a factor five of the best exact score using any adaptation to true binary labels. This is a guarantee for a fixed signed output interval; the factor is not asserted to be sharp.

**Proof.** Equations (A3)–(A5) give the upper bound. For the converse, run an arbitrary estimator under the single reference vector p_a=1/2 for all a, and write C={a:N_a(T)≥2}. For each subset S, replace p_a, independently for a∈S, by a latent random value zero or one with equal probability; leave all other groups at 1/2. These are priors over fixed input vectors, not input probabilities resampled at every observation.

The first label of each changed group has the same law under the two experiments. The runs can be coupled identically until a second observation of some group in S. Meanwhile

\[
\frac12\{(0-f_a)^2+(1-f_a)^2\}-(1/2-f_a)^2=\frac14,
\]

so exactness makes the mean-output difference w(S)/4. Since the output interval has width 5/4,

\[
\Pr_0(C\cap S\ne\varnothing)\ge\frac15w(S)
\quad\text{for every }S.
\tag{A8}
\]

All inequalities concern the same reference experiment. The finite Hall–Artstein selection fact gives a selected completed group with unconditional marginals w_a/5, otherwise failure. Privately simulate the reference fair labels, using actual queries only for their group identities, and restart independently on failure. This yields a valid group-only acquisition rule with mean at most five times the estimator's reference mean. Episode cost may depend on its success; the fresh-restart sum still gives the stated factor. Since the reference mean is at most the worst-case mean, V_2≤5M_D. ∎

More generally, for any fixed interval of width W containing the possible values in (A3), the same argument gives V_2/(4W) as the lower bound. It is the interval width, not the nonnegativity of the target, that enters the lower-bound comparison.

The repeated-pair kernel is an elementary classical unbiased construction. The claimed new application is its constant-factor optimality relative to all exact label-adaptive bounded scores, supplied by this manuscript's common-reference selection reduction.

### 8.4. Infinite support

**Theorem 12.** Let q be any known distribution with infinitely many positive masses, let w=q, and fix any forecast vector f_a∈[0,1]. Suppose a single procedure has bounded output, stops almost surely for every conditional vector p, and is exactly unbiased for D_q(f,p) at every such vector. Then

\[
\mathbb E_{p_a\equiv1/2}T=\infty.
\tag{A9}
\]

Consequently there exists an exact bounded score with uniformly finite expected query cost for D_q if and only if q has finite positive support.

**Proof.** Let the output interval have finite width W. Fix a group a and use the reference and single-group alternative from the preceding proof. Their target means differ by q_a/4. Thus

\[
\Pr_0(\tau_{a,2}\le T)\ge\frac{q_a}{4W}.
\tag{A10}
\]

Predictability of the query decision gives

\[
\Pr_0(\tau_{a,2}\le T)
=q_a\mathbb E_0\sum_{t=1}^{T}\mathbf1\{N_a(t-1)=1\}
\le q_a\mathbb E_0\sum_{t=1}^{T}\mathbf1\{N_a(t-1)\ge1\}.
\tag{A11}
\]

Choose distinct positive-mass groups a_j. On every path with finite T, only finitely many groups have appeared, so the final sum in (A11) is eventually zero as j→∞. It is bounded by T. If the reference mean were finite, dominated convergence would contradict (A10) after division by q_{a_j}.

For finite support of size K, an upper construction is to select the first observed group and wait for its next occurrence. Its selected law is q, its mean is 1+K, and (A3) gives the exact bounded score. This particular feasibility construction does not require knowing q; knowledge of q is needed for the optimized acquisition program in Theorem 11. ∎

This is a support classification for exact bounded conditional divergence scoring over the unrestricted family of conditional label laws. It is not a claim that calibration cannot be estimated approximately, that smoothness-restricted models are impossible, or that every proper calibration measure has this obstruction.

### 8.5. Signed-output necessity

If every f_a is strictly between zero and one and w has positive total mass, no nonnegative, almost surely terminating exact estimator of D_w(f,p) can exist for all p. This holds even with a finite group set and without any bound on mean runtime.

Indeed, at p=f the target equals zero, so nonnegative output must be zero almost surely. At any fixed finite stopping horizon, the observed finite-history law under an arbitrary p is absolutely continuous with respect to the law at the interior vector f. Therefore each event {T=t,Z>0} also has probability zero under every p. Taking the countable union over finite t contradicts the positive target at any p with D_w(f,p)>0.

This is the standard interior-zero obstruction behind Bernoulli-factory necessity, presented here with its elementary proof. It is not a new impossibility method. Negative realized values of (A3) are compatible with a nonnegative expected divergence and are essential to the stated application. Clipping (A3) at zero changes its expectation and forfeits exact unbiasedness.

### 8.6. Gini and Bayes risk

The weighted binary conditional Gini impurity is

\[
G_w(p)=\sum_a w_a\,2p_a(1-p_a).
\]

After acquisition, return 1{Y_{J,1}≠Y_{J,2}}. This is [0,1]-valued and exactly unbiased for G_w. The same prior comparison changes G_w by magnitude w(S)/2 and consequently gives

\[
\frac12V_2(q,w)\le M_G(q,w)\le V_2(q,w).
\tag{A12}
\]

For w=q, G_q/2=E Var(Y|A), the Bayes risk for binary squared-error prediction. The finite-support criterion and fixed-reference obstruction of Theorem 12 apply, with the corresponding constant. The agreement probability 1−G_w has the same cost statement by complementing the estimator.

These are probability or quadratic-risk functionals. No claim about exact unbiased estimation of the logarithm defining a conditional Rényi entropy follows merely by taking a logarithm of an unbiased probability estimate.

### 8.7. Source-versus-target decay boundary

The weighted version gives more information than the same-law support obstruction. Partition the countable groups into blocks B_j of size 2^j, j≥0. Put

\[
\pi_j=(1-2^{-a})2^{-aj},\qquad
\eta_j=(1-2^{-b})2^{-bj},\qquad a,b>0,
\]

and assign source mass q_u=π_j/2^j and target weight w_u=η_j/2^j to each u∈B_j. For any fixed forecasts f_u∈[0,1], there exists a signed bounded exact estimator of D_w with uniformly finite mean if and only if

\[
b>a+\frac12.
\tag{A13}
\]

At or below the boundary, every bounded exact estimator has infinite mean at the single input p_u=1/2 for all u. In particular, this is an endpoint impossibility, not just a strict-inequality rate comparison.

For sufficiency, choose block j with probability η_j, observe its uniform group stream until its first pair collision, and output (A3) for the winner. The mean query cost is Σ_jη_j H_{2^j,2}/π_j, which is finite precisely above (A13), since H_{m,2} has order √m. For necessity, the common-half reference experiment and the blockwise alternative in Theorem 11 force a pair collision in B_j with probability at least η_j/(4W), where W is the output interval width. The post-first uniform-block collision potential from this manuscript then gives

\[
\mathbb E_0(T-\tau_j)_+
\ge\frac{\eta_j}{4W\pi_j}(H_{2^j,2}-1),
\tag{A14}
\]

where τ_j is the first observation in B_j. If E_0T were finite, the left side would tend to zero by dominated convergence: every finite path visits only finitely many disjoint blocks. The right side has order 2^{j(a-b+1/2)}, which does not tend to zero at or below the boundary. The stopped block potential and predictable-sampling identity used here are proved in Sections 5.4.2 and 6.2.2.

Thus sufficiently fast decay of evaluation weights relative to source sampling weights can restore finite-mean exact scoring, even on infinite support. The boundary includes the cost of obtaining a repeated group inside increasingly large blocks. This is a complete criterion for the stated geometric block family, not a general classification for every countable pair (q,w). If all forecasts are interior, the nonnegative-output obstruction in Section 8.5 still applies above the boundary: the feasible score here is signed.

### 8.8. Scope and examples

For uniform q=w on K groups, the first repeated group has the required uniform marginal. Its mean is the ordinary birthday waiting time H_{K,2}, of order √K. Thus a bounded exact divergence score can be generated with that mean, and (A7) shows that no label-adaptive exact score in the same output interval improves the order. The birthday rate is established background; this application combines it with the conditional-power comparison to obtain the scoring-cost conclusion.

The manuscript's new rare-block law concerns V_2 directly. Theorem 6 shows that a uniform block with vanishing total source and target mass can impose an additional acquisition cost of H_{m,2}−1 in the limit. Theorem 11 transfers the resulting growth orders and constant-factor certificates to conditional-divergence scoring. It **does not** transfer the exact additive limiting constant to M_D: a constant-factor equivalence is insufficient for that conclusion.

An accuracy tolerance changes this obstruction. If a finite set F has q(F^c)≤ε, ignoring its complement incurs at most ε absolute bias in D_q, since every squared difference in (A1) lies in [0,1]. More explicitly, privately choose the zero output with probability q(F^c), otherwise take the first query whose group belongs to F as the anchor and wait for its next occurrence. This selects a group with law q conditioned on F; all queries outside F are counted. The resulting mean equals the contribution from F and the score remains in [-1/4,1]. Its unconditional expected query count is at most 1+|F|. This elementary truncation gives a bounded finite-mean approximation for every ε>0; it is not asserted to be an optimal accuracy-cost tradeoff.

Knowledge of q is a substantive input assumption. The optimized LP does not establish that plugging in an estimated group law preserves exactness. In a performative setting where q itself varies with the submitted forecast, one must be supplied the relevant q or use a separate valid unknown-q scheme. The present theorem therefore supplies a query-complexity result for a specified evaluation subproblem, not a solution of every causal elicitation problem in [B2].

Bounded output is also substantive. For example, on a known geometric q over countably many groups, privately select J with r_a proportional to q_a^(3/2), wait for two J observations, and output

\[
\widetilde Z=(q_J/r_J)(Y_{J,1}-f_J)(Y_{J,2}-f_J).
\]

This estimator is exact, has finite mean queries 2Σ_a r_a/q_a, and has uniformly bounded second moment at most Σ_a q_a²/r_a. Both sums are finite for geometric q. Its output has no common finite bound as J varies. Thus Theorem 12 cannot be restated as an impossibility for all unbiased estimators or all finite-variance estimators.


## 9. Universality for bounded finite-order response kernels

### 9.1. General kernel theorem

Let \(\mathcal Y\) be a standard Borel space. Given a group \(A=a\), a response has an arbitrary unknown probability law \(\mu_a\) on \(\mathcal Y\). Group identities have a known strictly positive finite law \(q\), and the target weights form a known probability vector \(w\), with \(w_a\ge0\) and \(\sum_aw_a=1\). Fix a known bounded measurable symmetric kernel
\[
h:\mathcal Y^d\longrightarrow [L,U],\qquad W=U-L>0,
\]
and put
\[
\Phi_h(\mu)=\int h\,d\mu^{\otimes d},\qquad
\Theta_h(\boldsymbol\mu)=\sum_a w_a\Phi_h(\mu_a).
\tag{K1}
\]
An exact estimator must work for every vector of conditional response laws, stop almost surely, and have output in the same prescribed interval \([L,U]\). Let \(M_h(q,w)\) be the infimum of its worst-case mean query count.

Suppose two known laws \(\mu_0,\mu_1\) have the following nondegeneracy property: in the polynomial
\[
P_h(p)=\Phi_h((1-p)\mu_0+p\mu_1),
\]
the coefficient \(c_h\) of \(p^d\) is nonzero. Equivalently,
\[
c_h=\int h\,d(\mu_1-\mu_0)^{\otimes d}\ne0.
\tag{K2}
\]
This is an explicit highest-order assumption. A kernel that actually represents a lower-order functional must not be classified by the number of arguments in an unnecessarily padded representation.

**Theorem 13 (kernel universality).** With \(\gamma_d=2^{2-2d}\),
\[
\frac{\gamma_d|c_h|}{W}\,V_d(q,w)
\ \le\ M_h(q,w)\ \le\ V_d(q,w).
\tag{K3}
\]
The comparison constants depend on the fixed functional and output interval, and are independent of the number of groups, the source profile, and the target weighting. For a fixed nondegenerate kernel and uniform source and target law,
\[
M_h(u_K,u_K)\asymp_h K^{1-1/d}.
\tag{K4}
\]

**Proof.** The upper procedure uses a group-only acquisition policy and returns \(h\) evaluated on the first \(d\) true responses of the selected group. Conditional on all group observations and private randomization, these responses have law \(\mu_J^{\otimes d}\). The required selected marginal gives (K1), and the output belongs to \([L,U]\).

For the lower bound, use the finite moment-matching pair \(\nu_-,\nu_+\) from Section 3, and make the unknown conditional law in each group a latent mixture \(\mu_P=(1-P)\mu_0+P\mu_1\). Choose the reference orientation so that switching the mixing-parameter prior increases the expected value of \(\Phi_h\). All powers of \(P\) below \(d\) cancel, while its \(d\)th moment changes by \(\gamma_d\). Thus switching any subset \(S\) of groups changes the target expectation by \(\gamma_d|c_h|w(S)\).

For every \(n\lt d\), the predictive law of the first \(n\) responses of a changed group is the same under these two priors. Indeed, expansion of
\[
\int ((1-p)\mu_0+p\mu_1)^{\otimes n}\,d\nu_\pm(p)
\]
is a finite sum of product measures with coefficients that are polynomials of degree at most \(n\). Moment equality makes the two probability measures identical. On a standard Borel space they can be coupled identically for these initial responses, with regular conditional distributions giving the correct latent law and subsequent response stream. Couple group identities and the estimator's private seed as well.

The two runs agree until a \(d\)th response of some group in \(S\) is requested. Under the single reference mixture, its completed-group set \(C\) therefore satisfies
\[
\Pr_0(C\cap S\ne\varnothing)
\ge\frac{\gamma_d|c_h|}{W}w(S)
\quad\text{for every }S.
\tag{K5}
\]
Write \(\delta=\gamma_d|c_h|/W\). The expected difference of two \([L,U]\)-valued quantities has magnitude at most \(W\), so \(0<\delta\le1\). The finite random-set selection argument supplies a completed-group selection with unconditional marginal \(\delta w\), otherwise failure. Simulate the reference mixture responses privately and feed the estimator the actual group identities. These fake responses use only the known auxiliary laws and are independent of the true responses. Fresh episodes until success give an acquisition rule of mean \(\mathbb E_0T/\delta\). No within-episode independence between duration and success is needed. This proves the lower bound; the uniform birthday law gives (K4). \(\square\)

The theorem also holds for group-dependent kernels and auxiliary pairs with coefficients \(c_a\), provided their output values lie in one common interval of width \(W\) and \(\inf_a|c_a|\ge c_*>0\). Orient the reference prior separately in each group, obtain subset gaps at least \(\gamma_dc_*w(S)\), and allocate the smaller common selection mass. The resulting lower factor is \(\gamma_dc_*/W\). This extension does not permit a coefficient bound that deteriorates silently with the dimension.

### 9.2. Conditional third central moment

For responses in \([0,1]\), the conditional third central moment is a genuine order-three functional:
\[
\Phi(\mu)=\mathbb E Y^3-3\mathbb EY\,\mathbb EY^2+2(\mathbb EY)^3.
\]
A symmetric kernel is
\[
h(y_1,y_2,y_3)=\tfrac13\sum_i y_i^3
-\tfrac12\sum_{i\ne j}y_i^2y_j+2y_1y_2y_3.
\tag{K6}
\]
It lies in \([-3,3]\), because the nonnegative first and last terms sum to at most three and the subtracted term is at most three. Along \((1-p)\delta_0+p\delta_1\), its expectation is \(p-3p^2+2p^3\), so \(c_h=2\). For the fixed output interval \([-3,3]\),
\[
\tfrac1{48}V_3(q,w)\le M_h(q,w)\le V_3(q,w).
\tag{K7}
\]
In particular its exact bounded estimation cost under uniform groups is of order \(K^{2/3}\), against all response-adaptive procedures and for arbitrary unknown distributions on \([0,1]\), not just Bernoulli responses.

The product-moment identity and the symmetric unbiased kernel are standard. The new statement is their complete all-procedure query-cost class through (K3). Higher bounded central moments can be handled by the same theorem once a bounded order-\(d\) kernel and its nonzero mixture coefficient are exhibited; no assertion is based solely on naming a moment order.

### 9.3. General conditional energy divergence

Let \((\mathcal Y,\rho)\) be a standard Borel metric space of finite diameter \(D>0\). Fix distinct known points \(x,y\) at distance \(r>0\), and known reference forecast distributions \(F_a\). Define
\[
\mathcal E(\mu,F_a)
=2\mathbb E\rho(Y,X)-\mathbb E\rho(Y,Y')
-\mathbb E\rho(X,X'),
\tag{K8}
\]
where \(Y,Y'\) are iid from \(\mu\), \(X,X'\) are iid from \(F_a\), and all draws are independent. If nonnegativity is needed for its interpretation as a divergence, assume the usual negative-type condition on the metric. The estimation identity itself does not require that condition.

After a pair acquisition selecting \(J\), draw independent \(X_1,X_2\sim F_J\) privately and return
\[
Z=\rho(Y_{J,1},X_1)+\rho(Y_{J,2},X_2)
-\rho(Y_{J,1},Y_{J,2})-\rho(X_1,X_2).
\tag{K9}
\]
This output belongs to \([-2D,2D]\), and its conditional mean is (K8). Integrating the private forecast randomness gives a deterministic order-two kernel in the same interval. Along \(\mu_p=(1-p)\delta_x+p\delta_y\), the two forecast terms are affine in \(p\), while
\[
\mathbb E\rho(Y,Y')=2r p(1-p).
\]
Its quadratic coefficient in (K8) is therefore \(2r\), independently of the forecast distribution. The group-dependent form of Theorem 13 gives
\[
\frac r{8D}V_2(q,w)
\le M_{\mathcal E,[-2D,2D]}(q,w;F)
\le V_2(q,w).
\tag{K10}
\]
If the diameter is attained, one may choose \(r=D\), giving a factor-eight guarantee. Otherwise any fixed pair at positive distance gives a finite uniform comparison factor. If response distances are unbounded, this fixed-output theorem does not apply as stated.

This is an application to unknown general conditional response distributions, with arbitrary supplied forecast laws. It does not require that every group be covered twice, and it does not grant a free conditional-response oracle. The known forecast samples are auxiliary randomness and are explicitly distinguished from unknown-response observations.

Boeken, Zoeter and Mooij, NeurIPS 2025, Section 5 and Lemma 1, already supply an unbiased energy-divergence score and its role in conditional forecasting. Their scoring identity is background here. The asserted consequence is the all-procedure acquisition-cost comparison (K10), inherited from the new kernel reduction; no new causal incentive theorem is claimed.

### 9.4. Degree and output restrictions

Conditional power targets are witnesses for a more general complexity class: every bounded finite-order functional with a fixed nonzero highest-order mixture coefficient has the same group-acquisition complexity, up to a fixed functional-dependent factor. Padding an effectively lower-order kernel, changing the allowed output interval with dimension, letting the leading coefficient vanish, or using an unbounded metric invalidates that inference. These restrictions are explicit in the theorem and examples.

## 10. Continuous targets and the nonpolynomial dimension exponent

Let \(f:[0,1]\to[0,1]\) be known and continuous, and let \(M_f(q,w)\) be the infimal worst-case mean of an exact \([0,1]\)-valued estimator of

\[
F_{f,w}(p)=\sum_a w_af(p_a).
\]

All observations remain ordinary iid pairs from the known group law \(q\); the conditional parameters are unknown. For \(d=1\), use the same acquisition definition with a one-observation quota; its uniform-law value is \(H_{K,1}=1\). Suppose probability measures \(\nu_0,\nu_1\) agree on moments of orders \(0,\ldots,d-1\), and

\[
\Delta_{f,d}:=\int f\,d\nu_1-\int f\,d\nu_0>0.
\]

**Proposition 14 (functional moment-gap lower bound).** For every finite positive \(q\) and every prescribed probability vector \(w\),

\[
M_f(q,w)\ge\Delta_{f,d}\,V_d(q,w).              \tag{D26}
\]

**Proof.** Use the same product reference prior \(\nu_0\) in every group. Switching only a subset \(S\) to \(\nu_1\) changes the mean target by \(\Delta_{f,d}w(S)\), while the initial \(d-1\) labels in each affected group can be coupled identically. Thus every exact bounded estimator's completed set satisfies

\[
\Pr_0(C_T\cap S\ne\varnothing)\ge\Delta_{f,d}w(S)
\quad\text{for every }S.
\]

The finite Hall selection of Section 3 and private-reference-label simulation allocate a terminal subdistribution \(\Delta_{f,d}w\). Repeating independent failed episodes converts it into a category-only acquisition rule of mean at most the estimator's reference mean divided by \(\Delta_{f,d}\). Taking infima gives (D26). The argument does not require \(f\) to be a polynomial, a positive series, or differentiable. Only the matching moments and the displayed positive gap are used. For output in an interval of width \(W\), the same proof replaces \(\Delta_{f,d}\) by \(\Delta_{f,d}/W\). \(\square\)

If \(f\) is not a polynomial of degree below \(d\), there is always such a finite-support pair. To see this without any infinite-dimensional duality, choose distinct points \(x_0,\ldots,x_d\) with nonzero order-\(d\) divided difference of \(f\). Such points exist: otherwise interpolation on any fixed \(d\) points would agree with \(f\) at every additional point, making \(f\) a polynomial of degree below \(d\). Put

\[
b_i=\frac1{\prod_{j\ne i}(x_i-x_j)}.
\]

The signed measure \(\sum_i b_i\delta_{x_i}\) annihilates every polynomial of degree below \(d\) and has nonzero integral against \(f\). Its positive and negative total masses agree. Normalize each part to mass one and orient the signs to obtain the desired pair. Optimizing over matching pairs gives the classical value \(2E_{d-1}(f)\), where \(E_{d-1}\) is best uniform polynomial approximation error, but that sharper approximation-duality identity is not needed below and is not claimed as a new result.

**Corollary 15 (nonpolynomial dimension exponent).** Suppose a fixed nonpolynomial \(f\) admits an intrinsic one-coin \([0,1]\)-valued exact estimator with a uniformly finite mean \(C_f\). For known uniform group law \(u_K\),

\[
\lim_{K\to\infty}\frac{\log M_f(u_K,u_K)}{\log K}=1.
                                                        \tag{D27}
\]

For every fixed integer \(d\), Proposition 14 and the uniform birthday bound give \(M_f(u_K,u_K)\ge c_{f,d}K^{1-1/d}\), with a positive constant independent of \(K\). For the upper bound, take the first observed group as an anchor, then run the intrinsic estimator on further observations from that group. Waiting for each retained observation costs \(K\) ordinary queries, so the worst-case mean is at most \(1+C_fK\). Letting the fixed \(d\) tend to infinity after taking the lower limit in \(K\) proves (D27).

The order of these limits matters: (D27) alone does not identify the subpower correction. Section 11 does identify it sharply for a substantial positive-series class. No claim is made that an arbitrary range-\([0,1]\) polynomial of algebraic degree \(D\) has range-\([0,1]\) Bernstein coefficients of degree \(D\); that issue cannot be skipped in a polynomial upper bound.

## 11. A sharp coefficient-tail dimension law

### 11.1. Birthday bounds uniform in the collision order

**Lemma 16 (uniform growing-order birthday bounds; classical collision scale).** Write \(L=\log K\). For all sufficiently large \(K\), uniformly in the integers

\[
1\le d\le L^{2/3},
\]

there are absolute constants \(0\lt c\lt C<\infty\) such that

\[
c\,dK^{1-1/d}\le H_{K,d}\le C\,dK^{1-1/d}.
                                                        \tag{D28}
\]

For every integer \(d\ge1\), including larger orders, the elementary bound \(H_{K,d}\le dK\) also holds. Unlike the fixed-order asymptotic in Section 5, (D28) states the uniformity needed when the collision order is optimized as a function of \(K\). Levi, Ron and Rubinfeld [8, Section 4.2, Lemma 9] already prove the growing-order collision scale on a range containing the orders used here. The self-contained expectation proof below makes its uniform constants explicit for this manuscript; neither the passive group model nor the growing-order birthday scale is claimed as new.

**Lower bound.** If a \(d\)-collision occurs among the first \(n\) samples, some \(d\)-subset of sample positions is monochromatic. Hence

\[
\Pr(T_d\le n)\le\binom nd K^{1-d}
\le\frac{n^d}{d!}K^{1-d}.
\]

Set \(x=(d!/2)^{1/d}K^{1-1/d}\), and use \(n=\lfloor x\rfloor\). When \(x\ge2\), this gives \(\Pr(T_d>n)\ge1/2\), and therefore

\[
H_{K,d}\ge n/2\ge x/4
\ge\frac{d}{8e}K^{1-1/d},
\]

where \(d!\ge(d/e)^d\) was used. The only small-order exception needed here is \(d=1\), for which \(H_{K,1}=1\) directly.

**Upper bound.** Poissonize the total input stream at rate one. Its \(K\) category processes are independent Poisson processes of rate \(1/K\). The mean continuous time to the first \(d\)-collision equals \(H_{K,d}\), because the independent interarrival times have mean one and are independent of the stopped category sequence.

Consider an interval of length

\[
t=(2d!)^{1/d}K^{1-1/d},\qquad
x=t/K\le2d\exp(-L/d).
\]

Uniformly for \(1\le d\le L^{2/3}\), \(x\le1\) once \(K\) is large enough. For each category,

\[
\Pr(\operatorname{Poisson}(x)\ge d)
\ge e^{-x}x^d/d!,
\]

so the probability that at least one category has \(d\) observations in this interval is at least

\[
1-\exp(-Ke^{-x}x^d/d!)
\ge1-\exp(-2/e)=:c_0>0.
\]

Independent intervals of that same length therefore give a geometric upper bound on the mean time until an interval contains a collision. The genuine first collision occurs no later. Thus

\[
H_{K,d}\le t/c_0\le(2/c_0)dK^{1-1/d}.
\]

Finally, the first collision cannot occur later than the \(d\)-th observation of any one specified category, whose mean is \(dK\). This proves the remaining bound. Poissonization is used only in this analysis of the ordinary iid sample count; the estimator does not receive an additional input oracle.

### 11.2. Factorial-scale positive series

Let \(f\) be a fixed known target of the form

\[
f(p)=\sum_{n=0}^{\infty}c_np^n,\qquad
c_n\ge0,\quad\sum_{n=0}^{\infty}c_n=1.
                                                        \tag{D29}
\]

Assume that for some fixed \(\beta>0\),

\[
\log c_n=-\beta n\log n+O_f(n)
\quad(n\to\infty).                             \tag{D30}
\]

In particular the coefficients are positive for all sufficiently large \(n\). Their distribution has a finite mean, and the series defines an entire nonpolynomial function taking values in \([0,1]\) on \([0,1]\). For each \(K\), the known input group law is uniform on \(K\) groups, the conditional binary parameters are arbitrary and unknown, and the exact target is

\[
F_{f,K}(p)=\frac1K\sum_{a=1}^K f(p_a).
\]

Write \(M_{f,K}=M_f(u_K,u_K)\), with output restricted to \([0,1]\). Define the explicit one-variable variational function

\[
\Phi_\beta(L)=\inf_{x\ge1}\left\{\frac Lx+\beta x\log x\right\}.
                                                        \tag{D31}
\]

**Theorem 17 (factorial-series dimension law).** As \(K\to\infty\),

\[
\boxed{\quad
\log M_{f,K}
=\log K-\Phi_\beta(\log K)
 +O_f\!\left(\sqrt{\frac{\log K}{\log\log K}}\right).
\quad}                                                 \tag{D32}
\]

In particular,

\[
\boxed{\quad
M_{f,K}
=K\exp\left[-(1+o(1))
       \sqrt{2\beta\log K\log\log K}\right].
\quad}                                                 \tag{D33}
\]

The lower bound ranges over all label-adaptive stopping estimators, not just the collision algorithm used for the upper bound. Every query is an ordinary iid pair observation, the output bound is fixed at \([0,1]\), and \(f,\beta\) are fixed as \(K\) grows. The result is a dimension-asymptotic characterization; it is not claimed for an unknown or nonuniform group law.

### 11.2.1. An explicit exact upper algorithm

Privately draw \(D\) with \(\Pr(D=n)=c_n\). If \(D=0\), return one immediately. Otherwise, read iid input pairs until one group occurs \(D\) times, and return the product of the \(D\) labels of that group. By permutation symmetry, the first completed group has marginal \(u_K\), and its selection is independent of its true labels. Hence the output mean is exactly (D29) averaged over groups. Its mean query cost is

\[
C_{f,K}=\sum_{d\ge1}c_dH_{K,d}.                 \tag{D34}
\]

This is finite for every \(K\), since \(H_{K,d}\le dK\) and \(\sum_dc_dd<\infty\). Consequently \(M_{f,K}\le C_{f,K}\).

Choose \(U=\lfloor L^{2/3}\rfloor\), where \(L=\log K\). By (D30), after enlarging a fixed constant \(A\),

\[
c_d\le\exp[-\beta d\log d+Ad]\quad(d\ge1).
\]

The growing-order birthday bound gives

\[
\sum_{d=1}^{U}c_dH_{K,d}
\le CK\sum_{d=1}^{U}d
  \exp\left[-\frac Ld-\beta d\log d+Ad\right].
                                                        \tag{D35}
\]

For the remaining terms, elementary summation of the superexponential coefficient bound yields, for large \(U\),

\[
\sum_{d>U}dc_d\le\exp[-c_\beta U\log U]
\]

with some positive constant \(c_\beta\). Thus

\[
\sum_{d>U}c_dH_{K,d}
\le K\exp[-c_\beta U\log U].                   \tag{D36}
\]

This tail is negligible on the logarithmic scale in (D32), because \(U\log U\) grows faster than \(\sqrt{L\log L}\).

### 11.2.2. A matching lower bound from a positive divided difference

For each integer \(d\ge1\), take the signed measure

\[
\sigma_d=\frac1{2^{d-1}}
 \sum_{i=0}^{d}(-1)^{d-i}\binom di\delta_{i/d}.
\]

Its positive and negative parts are probability measures matching every moment below \(d\). For every \(n\ge d\), its \(n\)-th moment is nonnegative. Indeed, it is the positive multiple \(2^{1-d}\Delta_{1/d}^{d}(x^n)|_{x=0}\); the iterated integral formula for finite differences expresses it as the integral of the nonnegative derivative \((n)_d x^{n-d}\) over \([0,1/d]^d\). At \(n=d\), its moment is exactly

\[
g_d=\frac{d!}{2^{d-1}d^d}.
\]

Absolute summability of the coefficient series permits integration term by term. Thus the gap in the \(f\)-means of these priors is

\[
\Delta_{f,d}=\int f\,d\sigma_d
       \ge c_dg_d>0
\]

for every sufficiently large \(d\). Applying Proposition 14 and uniformity of the first-collision winner gives the exact finite-\(K,d\) inequality

\[
M_{f,K}\ge\Delta_{f,d}H_{K,d}
            \ge c_dg_dH_{K,d}.                 \tag{D37}
\]

By (D30) and \(d!\ge(d/e)^d\),

\[
\log(c_dg_d)\ge-\beta d\log d-A'd
\]

for a fixed constant \(A'\). For \(d\le L^{2/3}\), (D28) therefore yields

\[
\log M_{f,K}
\ge L-\frac Ld-\beta d\log d-A'd+\log d-O(1).
                                                        \tag{D38}
\]

No constant depending silently on \(d\) is discarded when \(d\) is chosen as a function of \(K\): both \(g_d\) and the growing-order birthday estimate are explicit.

### 11.2.3. Evaluating the common variational scale

For large \(L\), the objective in (D31) is strictly convex and has a unique minimizer \(x_\beta(L)>1\). It satisfies

\[
x_\beta(L)^2\bigl(\log x_\beta(L)+1\bigr)=L/\beta,
\qquad
x_\beta(L)\sim\sqrt{\frac{2L}{\beta\log L}}.
                                                        \tag{D39}
\]

In particular \(x_\beta(L)\) lies below \(L^{2/3}\) for all large \(L\). For any fixed real \(A\), the minimizer of

\[
L/x+\beta x\log x+Ax
\]

has the same asymptotic scale, since its derivative equation is \(x^2(\beta\log x+\beta+A)=L\). Evaluating each objective at the other's minimizer shows

\[
\inf_{x\ge1}\{L/x+\beta x\log x+Ax\}
=\Phi_\beta(L)+O_{\beta,A}\!\left(\sqrt{L/\log L}\right).
                                                        \tag{D40}
\]

Rounding \(x_\beta(L)\) to the nearest integer changes its objective by \(o(\sqrt{L/\log L})\), as is immediate from the second derivative \(2L/x^3+\beta/x\) near the minimizer.

The at most \(U\) terms in (D35), each with a prefactor at most \(CU\), add only \(O(\log L)\) to their logarithm. Use (D40) with \(-A\), combine with the negligible tail (D36), and obtain

\[
\log M_{f,K}\le L-\Phi_\beta(L)+O_f(\sqrt{L/\log L}).
\]

In (D38), choose the nearest integer to \(x_\beta(L)\). Equations (D39) and (D40) give the reverse inequality with an error of the same size. This proves (D32). Finally,

\[
\Phi_\beta(L)\sim\sqrt{2\beta L\log L},
\]

so the error in (D32) is lower order and (D33) follows. An optional closed expression, for sufficiently large \(L\), uses the principal Lambert function \(W\): if \(v=W(2e^2L/\beta)\), then

\[
\Phi_\beta(L)=\sqrt{2\beta Lv}-\sqrt{2\beta L/v}.
\]

### 11.2.4. Explicit examples and the exponential target

For any fixed \(\lambda,\beta>0\), the normalized coefficients

\[
c_n=\frac{\lambda^n/(n!)^\beta}
           {\sum_{r\ge0}\lambda^r/(r!)^\beta}
\]

satisfy (D30). Thus Theorem 17 supplies a continuous family of sharp nonpolynomial dimension laws. The case \(\beta=1\) is particularly elementary:

\[
f(p)=\exp(\lambda(p-1)),\qquad D\sim\operatorname{Poisson}(\lambda).
\]

For this target the lower-prior gap is exactly

\[
\Delta_{f,d}
=\frac{e^{-\lambda}}{2^{d-1}}
          (e^{\lambda/d}-1)^d,
\]

whose logarithm is \(-d\log d+O_\lambda(d)\). The result specializes to

\[
\log M_{f,K}
=\log K-(1+o(1))\sqrt{2\log K\log\log K}.
\]

The common mechanism is the optimization of a growing collision order against the coefficient-decay cost. The fixed-order birthday theorem, finite-difference moment cancellation, and elementary saddle-point analysis are standard ingredients. Their combination with the functional moment-gap acquisition reduction gives the sharp dimension law against every exact bounded label-adaptive estimator. Section 11.3 records the alternative classical route and its implications for attribution.


### 11.3. A classical fixed-budget route also gives the stated asymptotic precision

Theorem 17's uniform-group logarithmic law does not uniquely require the Hall selection step. A standard fixed-budget moment comparison, of the type developed for passive group sampling in [8], followed by Markov truncation also suffices at its stated precision. We give the calculation to identify exactly which method is being credited.

Let two product priors match moments below \(d\), with target expectation gap \(\Delta>0\), and let an arbitrary exact \([0,1]\)-valued estimator have worst-case mean at most \(M\). Replace its output by zero if it has not stopped after \(n\) observations. Each prior changes its mean output by at most \(M/n\). The two length-\(n\) histories can be coupled identically unless a \(d\)-fold group collision occurs. Therefore
\[
\Delta\le \frac{2M}{n}+\binom nd K^{1-d}
\le \frac{2M}{n}+\frac{n^d}{d!K^{d-1}}.
\tag{D41}
\]
Set \(x=(\Delta d!K^{d-1}/2)^{1/d}\). When \(x\ge2\), choose \(n=\lfloor x\rfloor\), so \(n\ge x/2\) and the collision term is at most \(\Delta/2\). It follows that
\[
M\ge\frac{d}{16e}\,
\Delta^{1+1/d}K^{1-1/d}.
\tag{D42}
\]
For the priors used in Theorem 17, \(\log\Delta=-\beta d\log d+O_f(d)\). The factor \(\Delta^{1/d}\) in (D42), compared with the stronger linear-gap acquisition bound, has logarithm only \(O_f(\log d)\). This is smaller than the \(O_f(d)\) error already allowed in (D38) at the optimizing order. Thus (D42) proves the same lower asymptotic precision in Theorem 17. Theorem 1 and Proposition 14 retain the stronger linear-gap inequality and the prescribed-marginal, arbitrary-source optimization interpretation; the uniform factorial-series asymptotic is also a consequence of this classical truncation route. The moment-matching methods and saddle calculation are established ingredients of this alternative route.

## 12. Noncritical bias-cost frontier on the weighted block family

Keep the model and all known constants of Section 6.2, and let

\[
M_{d,\varepsilon}^{a,b}
=\inf\left\{\sup_p\mathbb E_pT:
  Z\in[0,1],\ \sup_p|\mathbb E_pZ-\theta(p)|\le\varepsilon\right\}.
\]

Algorithms may depend on \(\varepsilon,a,b,d\) and the known countable law, but not on the unknown conditional label parameters. Set \(\kappa=a+\alpha_d\).

**Corollary 18.** If \(0\lt b<\kappa\), then as \(\varepsilon\downarrow0\),

\[
M_{d,\varepsilon}^{a,b}
\asymp_{a,b,d}\varepsilon^{-(\kappa-b)/b}.        \tag{D23}
\]

If \(b>\kappa\), the same quantities remain bounded as \(\varepsilon\downarrow0\), since an exact estimator of finite uniform mean exists. At the critical value \(b=\kappa\),

\[
M_{d,\varepsilon}^{a,b}\longrightarrow\infty,
\qquad
M_{d,\varepsilon}^{a,b}=O_{a,d}(\log(1/\varepsilon)).
                                                        \tag{D24}
\]

The argument in this section gives only (D24); Theorem G2 in Section 15 supplies its matching logarithmic lower rate and the broader polynomially corrected critical classification.

**Upper bounds.** Retain the blocks \(j\le L\), draw block \(j\) with its original weight \(\eta_j\), and return zero on the remaining private-randomness mass. On a retained block use the exact uniform collision procedure. The uniform downward bias is at most

\[
\sum_{j>L}\eta_j=2^{-b(L+1)},
\]

and its mean cost is

\[
\sum_{j=0}^L\frac{\eta_j}{\pi_j}H_{m_j,d}
\asymp_{a,b,d}\sum_{j=0}^L2^{j(\kappa-b)}.
\]

Choose the least nonnegative \(L\) making the omitted weight at most \(\varepsilon\). Then \(2^L\asymp_b\varepsilon^{-1/b}\). This proves the upper half of (D23), the logarithmic upper bound at equality, and boundedness when \(b>\kappa\).

**Subcritical lower bound.** For any estimator in the definition of \(M_{d,\varepsilon}^{a,b}\), the comparison of reference and alternative block priors now gives a mean-output difference of at least \(\gamma_d\eta_j-2\varepsilon\). The potential and predictable-count arguments therefore imply

\[
\sup_p\mathbb E_pT
\ge\frac{H_{m_j,d}-1}{\pi_j}
             (\gamma_d\eta_j-2\varepsilon)_+.
                                                        \tag{D25}
\]

For all sufficiently small \(\varepsilon\), choose the largest \(j\) with \(\eta_j\ge4\varepsilon/\gamma_d\). Then \(\eta_j\asymp_{b,d}\varepsilon\), \(2^j\asymp_{b,d}\varepsilon^{-1/b}\), and \(\gamma_d\eta_j-2\varepsilon\ge \gamma_d\eta_j/2\). Applying the birthday estimate in (D25) gives the lower half of (D23). This is a fixed positive-gap argument, and its constants are allowed to depend on \(a,b,d\).

**Divergence at criticality.** We use a simple closure fact for the fixed known countable alphabet: if a sequence of \([0,1]\)-valued algorithms has uniformly bounded worst-case mean \(C\), and its mean target functions converge uniformly, the limiting function has an exact algorithm of worst-case mean at most \(C\).

To prove the fact, round each terminal value \(Z\) using a fresh private uniform variable to a Bernoulli value with conditional mean \(Z\). This changes neither its mean nor its stopping time. Represent the resulting procedure at each finite observed pair history by probabilities of the three actions continue, stop with zero, and stop with one. This representation is independent of the unknown parameters: conditional on a fixed observed history and survival, the observation likelihood is the same for every compatible private seed and cancels when the private seed is conditioned on that history. There are countably many finite histories, because the group alphabet is countable and labels are binary. Compactness of the action simplex and a diagonal subsequence give convergence of all action probabilities.

For every fixed finite horizon and every fixed conditional parameter vector, all finite-history probabilities converge. The sums over countably many histories also converge: their terms are bounded by the corresponding probabilities of complete input histories of that fixed length, which sum to one. Thus truncated stopping distributions and output probabilities converge. The uniform bound \(\Pr_p(T>L)\le C/L\) ensures that the limiting policy halts almost surely for every parameter vector and loses no terminal output mass. Truncated expectations converge and remain at most \(C\), so monotone convergence gives a limiting mean at most \(C\). Uniform convergence of the target means and the same tail bound make its mean exactly the limiting function.

If the critical quantities in (D24) failed to diverge, choose \(\varepsilon_n\downarrow0\) with algorithms of uniformly bounded worst-case means. The closure fact would produce an exact estimator of uniformly finite mean, contradicting Theorem 9 at \(b=\kappa\). This proves divergence from the older closure argument. The quantitative aggregation argument in Section 15 determines the critical rate.
## 13. Reproducibility and scope

The accompanying `code/acquisition.py` constructs either the full singleton-block occupation program or its exact equal-level aggregation. SciPy proposes basic solutions. Rational reconstruction, with exact linear solving when needed, verifies every flow balance, nonnegative occupation, and target marginal. A separate backwards Bellman recursion evaluates a rational dual vector. Eleven examples have exactly equal rational primal and dual objectives, including four two-group instances, uniform birthday constants, full-versus-aggregated four-group programs, and a reweighted target.

For two blocks of two equal-probability groups, with new-block mass \(\delta\), numerical values are 3.21875 at \(\delta=1/2\), 3.805 at \(\delta=1/10\), and 3.9980005 at \(\delta=1/1000\). Theorem 6 proves that the limit is \(2H_{2,2}-1=4\). The numerical trends are illustrations; the exact limit and the all-input claims are proved analytically above. The stored rational certificates and dependency versions permit independent reproduction.

The model counts queries, not total computation. General input profiles require exponentially many LP states; the polynomial claim is restricted to fixed power and a fixed number of equal-probability levels. The order-dependent comparison factor is not asserted to be sharp, and the exact acquisition discontinuity does not become an exact estimator discontinuity merely through constant-factor comparison. The approximate-bias sandwich uses two different tolerances. Optimized policies require the source law; substituting an estimate for it does not preserve exactness automatically. Countable impossibility statements require a common finite output bound and exactness over the unrestricted family of conditional label laws.

The series law in Section 11 is a uniform-group asymptotic for a fixed known function. Its constants may depend on the fixed coefficient law and on \(\beta\), but not on \(K\). Known auxiliary distributions are part of the private-randomness model; the Poisson example supplies a concrete explicit law. The growing-order birthday lemma states absolute constants precisely to avoid substituting a fixed-order asymptotic into a varying-order saddle.

An auxiliary note derives a general oblivious finite-moment criterion from Taylor's Bernstein compression and lifting lemmas [4]. It is accurately attributed to those prior results, is not used in the proofs in this manuscript, and is not claimed as the principal original advance. A general adaptive intrinsic-function finite-mean criterion and universal analytic tightness of the old finite dyadic sum remain outside the proved scope.


The new finite diagnostics in `research/verify_weighted_potential.py` use exact rational arithmetic to check 29,160 full occupancy states for the pair potential. Independently, `research/verify_uniform_target.py` verifies the exact prefix-mixture marginals of 2,002 rational target vectors and the clipping majorization inequalities for 107,788 feasible partial-target comparisons, including zero weights, ties, point targets and both trimming endpoints. These finite checks are reproducibility aids; the all-input and stopped-time assertions are proved analytically in Sections 14--20. The inherited eleven primal-dual certificates were rerun without modifying their generator. Numerical experiments are not used to establish the adaptive-reuse counterexample.

## 14. Pair collisions: a maximum-progress potential and weighted summability

### 14.1. Block model and assumptions

Partition a finite or countably infinite category set into finite nonempty blocks
\(B_j\), indexed by \(j=0,1,\ldots\). Set \(m_j=|B_j|\) and let the known
source law be uniform within each block, with block mass \(\pi_j>0\),
\(\sum_j\pi_j=1\). Thus every category in \(B_j\) has source probability
\(\pi_j/m_j\). Each charged query is an ordinary iid draw of a category.

The target law is also uniform within each block, but its known block masses
\(\eta_j\ge0\), \(\sum_j\eta_j=1\), are otherwise arbitrary. The acquisition
rule must stop almost surely, output a category with this target law, and have
observed its output category at least twice. Its optimum mean cost is denoted
\(V_2(\pi,m;\eta)\), with the value \(+\infty\) allowed.

Define
\[
\lambda_j=\frac{\sqrt{m_j}}{\pi_j},\qquad
S=\sum_jm_j^{-1/2}.
\tag{W1}
\]
Assume that the blocks have been ordered so that
\[
\lambda_{j+1}\ge\rho\lambda_j\quad(\rho>1),
\qquad S<\infty.
\tag{W2}
\]
For finite collections the same theorem holds, with their actual finite sum
\(S\). Uniform constants across a family require a uniform bound on \(S\)
and a common \(\rho>1\). No assertion about arbitrary nonseparated finite
profiles or infinitely many singleton blocks is made.

### 14.2. The aggregation theorem

**Theorem W1 (uniform weighted summability law).** Under (W1)--(W2), put
\[
C_{\rho,S}=\frac{3}{1-\rho^{-1/2}}+S,
\qquad C_H=2+\sqrt{\pi/2}<4.
\tag{W3}
\]
Then, as inequalities of extended nonnegative real numbers,
\[
\frac1{C_{\rho,S}}\sum_j\eta_j\lambda_j
\ \le\ V_2(\pi,m;\eta)
\ \le\ C_H\sum_j\eta_j\lambda_j.
\tag{W4}
\]
In particular, a finite-mean acquisition rule exists if and only if
\(\sum_j\eta_j\sqrt{m_j}/\pi_j<\infty\).

The lower bound holds for every history-dependent stopping and selection rule;
private randomization is permitted. It is a simultaneous finite-profile bound
and a countable-support criterion, not an iterated small-block limit.

#### 14.2.1. Discrete-time potential

After \(t\) observations, in a block with no repeated category let \(k_j(t)\)
be its number of distinct observed categories. Define
\[
f_j(t)=
\begin{cases}
\lambda_j\min\{k_j(t)^2/m_j,1\},&\text{if block }j\text{ has no pair},\\
\lambda_j,&\text{if block }j\text{ has a pair},
\end{cases}
\qquad F_t=\max_jf_j(t),\quad F_0=0.
\tag{W5}
\]
At each finite time, at most \(t\) blocks have been visited, so this maximum
is well-defined and finite even for countably many blocks. The potential is
nonnegative and nondecreasing. A pair in block \(j\) forces \(F_t\ge\lambda_j\).
The potential may already reach \(\lambda_j\) before a pair; this is harmless.

Fix a history with \(F_t=R\). Blocks with \(\lambda_j\le R\) cannot increase
the maximum. If \(\lambda_j>R\), block \(j\) has no pair and has some
\(k_j=k\) distinct observations satisfying
\[
\lambda_jk^2/m_j\le R,
\qquad k/\sqrt{m_j}\le\sqrt{R/\lambda_j}.
\tag{W6}
\]
Conditional on the next observation lying in block \(j\), it repeats one of
these categories with probability \(k/m_j\). Such an observation can increase
\(F\) by at most \(\lambda_j\). A fresh category increases \(f_j\), and
hence can increase \(F\), by at most \(\lambda_j(2k+1)/m_j\).
Therefore the contribution of this block to the conditional drift is at most
\[
\pi_j\lambda_j\frac{3k+1}{m_j}
=\frac{3k+1}{\sqrt{m_j}}
\le 3\sqrt{R/\lambda_j}+m_j^{-1/2}.
\tag{W7}
\]
This deliberately overbounds the repeat increment and the probability of a
fresh observation; all bounds have the correct direction.

For \(R>0\), geometric separation gives
\[
\sum_{j:\lambda_j>R}\sqrt{R/\lambda_j}
\le\frac1{1-\rho^{-1/2}}.
\tag{W8}
\]
If \(R<\lambda_0\), the sum starts below one; otherwise start at the first
\(j\) with \(\lambda_j>R\), whose first term is less than one. The remaining
terms are bounded by successive powers of \(\rho^{-1/2}\). For \(R=0\) this
sum is zero. Combining (W7)--(W8) proves the pointwise conditional bound
\[
\mathbb E[F_{t+1}-F_t\mid\mathcal F_t]
\le C_{\rho,S}.
\tag{W9}
\]
Countable sums in this calculation are justified by nonnegativity; their
displayed bound is finite. This proof uses the ordinary discrete iid stream.
No Poisson clock, interarrival-time independence, or response-independent
stopping assumption is used.

#### 14.2.2. Optional stopping with only a first moment

For any stopping time \(T\), including one using independent responses and
private randomness, \(\{T>t\}\) is measurable before query \(t+1\). Thus
for every integer \(n\),
\[
\begin{aligned}
\mathbb E F_{T\wedge n}
&=\sum_{t=0}^{n-1}
\mathbb E\bigl[\mathbf1_{\{T>t\}}(F_{t+1}-F_t)\bigr]\\
&\le C_{\rho,S}\sum_{t=0}^{n-1}\Pr(T>t)
=C_{\rho,S}\mathbb E(T\wedge n).
\end{aligned}
\tag{W10}
\]
Monotone convergence gives
\[
\mathbb E F_T\le C_{\rho,S}\mathbb E T.
\tag{W11}
\]
If \(T\) is almost surely finite, the pathwise limit is precisely \(F_T\).
If \(\mathbb ET=\infty\), the lower-cost assertion is automatic. There is
no use of an unproved optional-stopping uniform-integrability premise.

On every terminating acquisition path, if the selected category belongs to
block \(J\), it has a pair, so \(\lambda_J\le F_T\). Taking expectations
proves the lower bound in (W4), including the case of divergent weighted sum.

#### 14.2.3. Matching upper construction

Privately choose a block with law \(\eta\). In the ordinary iid stream retain
only observations belonging to that block; stop at its first pair and output
the pair's category. Symmetry gives the required uniform marginal inside the
block. The expected original-query cost conditional on block \(j\) is
\(H_{m_j,2}/\pi_j\), where \(H_{m,2}\) is the mean ordinary birthday count.
Waiting for observations inside the chosen block is fully charged.

For completeness, the standard elementary birthday bound is
\[
\begin{aligned}
H_{m,2}
&=1+\sum_{n\ge1}\Pr(\text{the first }n\text{ categories are distinct})\\
&\le1+\sum_{n\ge1}e^{-n(n-1)/(2m)}\\
&\le2+\int_0^\infty e^{-x^2/(2m)}\,dx
=2+\sqrt{\pi m/2}
\le C_H\sqrt m.
\end{aligned}
\tag{W12}
\]
The true survival probability is zero beyond \(m\); extending its exponential
upper bound to all integers only enlarges the sum. Averaging conditional costs
gives the upper bound in (W4). Each privately selected finite block has an almost
surely finite waiting time, including when the average over blocks is infinite.

### 14.3. Consequences for every bounded exact estimator

Let iid observations now include an independent Bernoulli response conditional
on category \(a\), with arbitrary unknown parameter \(p_a\). Consider
\[
\theta_\eta(p)=\sum_j\frac{\eta_j}{m_j}
                      \sum_{a\in B_j}p_a^2.
\tag{W13}
\]
The algorithm must be correct for every \(p\), uses a parameter-independent
private seed, and stops almost surely at every \(p\). Suppose its terminal
output lies in an interval of finite width \(W>0\).

**Theorem W2 (fixed-reference lower bound).** Every exact estimator of (W13)
satisfies
\[
\mathbb E_{p\equiv1/2}T
\ge\frac{1-\rho^{-1}}{4W C_{\rho,S}}
                         \sum_j\eta_j\lambda_j.
\tag{W14}
\]
For \([0,1]\)-valued exact estimators, the block-selection upper construction
returns the product of the two responses of the pair and has mean at most the
upper bound in (W4). Thus the same weighted summability condition is necessary
and sufficient for a uniformly finite mean; if it fails, every such bounded
exact estimator has infinite mean at the single fair-response point.

**Proof.** Write \(E_j\) for the event that a pair in block \(j\) has appeared
by the estimator's stopping time. Compare the fixed reference \(p_a=1/2\)
with a prior that independently assigns \(p_a=0\) or \(1\) with equal chances
for the finitely many categories in block \(j\), leaving all other categories
fair. The first response in every changed category has the same Bernoulli-half
law in both experiments. Couple all observations and the private seed until
the first repeated category in this block. The target's prior mean changes by
\(\eta_j/4\); boundedness and exactness therefore force
\[
\Pr_0(E_j)\ge\eta_j/(4W).
\tag{W15}
\]
This is the existing manuscript's common-reference pair-collision argument,
not a new coupling principle. Because block \(j\) is finite, the alternative
prior has finite support, so prior averaging invokes no pointwise-versus-prior
integrability issue.

On each finite stopped path, geometric separation implies
\[
\sum_{j:E_j}\lambda_j
\le\frac1{1-\rho^{-1}}\max_{j:E_j}\lambda_j
\le\frac1{1-\rho^{-1}}F_T.
\tag{W16}
\]
There are only finitely many completed blocks on that path. Tonelli, (W15),
(W16), and (W11) give (W14). No countable Hall theorem is needed.
The upper construction is label-independent and its response product is
unbiased. This completes the proof. \(\square\)

### 14.4. Resolution of the harmonic critical boundary

Take the geometric block source from Section 6.2:
\[
m_j=2^j,\quad
\pi_j=(1-2^{-a})2^{-aj},\quad a>0.
\tag{W17}
\]
Then
\[
\lambda_j=\frac{2^{(a+1/2)j}}{1-2^{-a}},\quad
\rho=2^{a+1/2}>\sqrt2,\quad
S=\frac1{1-2^{-1/2}}.
\tag{W18}
\]
Theorems W1--W2 therefore apply to **every** known target block distribution
\(\eta\), not just a geometric one. The exact criterion is
\[
\sum_{j\ge0}\eta_j2^{(a+1/2)j}<\infty.
\tag{W19}
\]
In particular, for
\[
\eta_j=\frac1{Z_s}\frac{\rho^{-j}}{(j+1)^s},\qquad
Z_s=\sum_{j\ge0}\frac{\rho^{-j}}{(j+1)^s},\qquad s\in\mathbb R,
\tag{W20}
\]
the normalizer is finite and positive for every real \(s\), and an exact
finite-mean procedure exists **if and only if \(s>1\)**. In particular, the
previously unresolved harmonic case \(s=1\) has infinite mean for every exact
bounded estimator already at \(p\equiv1/2\).

This is stronger than the old per-block necessary charge, which only forces
\(\eta_j\lambda_j\to0\). For every \(0\lt s\le1\), that old charge tends to zero
but the new necessary sum diverges.

### 14.5. Matching same-tolerance approximate-cost rates

Let \(M_\varepsilon\) be the infimum, over \([0,1]\)-valued estimators with
uniform absolute bias at most \(\varepsilon\), of their worst-case mean number
of original iid queries. Stop almost surely at every parameter vector as above.

**Theorem W3 (critical polynomial correction).** In the fixed source family
(W17) and fixed target family (W20), as \(\varepsilon\downarrow0\),
\[
M_\varepsilon\asymp_{a,s}
\begin{cases}
1,&s>1,\\
\log\log(1/\varepsilon),&s=1,\\
(\log(1/\varepsilon))^{1-s},&s<1.
\end{cases}
\tag{W21}
\]
The same tolerance \(\varepsilon\) occurs in the actual upper and lower
statistical problems. This is a rate statement, not an exact asymptotic constant.

**Lower bound.** The same blockwise prior comparison now changes expected output
by at least \(\eta_j/4-2\varepsilon\). Thus
\[
\Pr_0(E_j)\ge(\eta_j/4-2\varepsilon)_+.
\]
The potential argument gives the finite- and countable-profile bound
\[
\mathbb E_0T\ge
\frac{1-\rho^{-1}}{C_{\rho,S}}
\sum_j\lambda_j(\eta_j/4-2\varepsilon)_+.
\tag{W22}
\]
Set \(N_-(\varepsilon)=\lfloor\log(1/\varepsilon)/(2\log\rho)\rfloor\).
For every fixed real \(s\), uniformly over \(0\le j\le N_-\),
\(\eta_j/\varepsilon\to\infty\) as \(\varepsilon\downarrow0\): indeed
\(\eta_j\ge Z_s^{-1}\varepsilon^{1/2}
(N_-+1)^{-\max\{s,0\}}\). Consequently, for sufficiently small
\(\varepsilon\), the summands over these indices are at least
\(\lambda_j\eta_j/8\). This gives a lower bound proportional to
\(\sum_{j=0}^{N_-}(j+1)^{-s}\).

**Upper bound.** Take
\(N_+(\varepsilon)=\lceil2\log(1/\varepsilon)/\log\rho\rceil\).
The tail of (W20) past \(N_+\) is at most \(\varepsilon\) for sufficiently
small \(\varepsilon\): a geometric tail times any fixed polynomial is
\(O_{a,s}(\rho^{-N_+}(N_++1)^{|s|})=o(\varepsilon)\).
Privately choose block \(j\le N_+\) with its original probability \(\eta_j\),
use its collision-product estimator, and otherwise stop immediately and output
zero. The omitted target contribution is between zero and the tail mass, so
the absolute bias is at most \(\varepsilon\). The mean cost is bounded by a
constant times \(\sum_{j=0}^{N_+}(j+1)^{-s}\), uniformly in all labels.

The standard partial-sum asymptotics are bounded for \(s>1\), logarithmic for
\(s=1\), and of order \(N^{1-s}\) for \(s<1\). For \(s>1\), a positive
constant lower bound follows already from the \(j=0\) term of (W22).
Since \(N_-\) and \(N_+\) are constant multiples of \(\log(1/\varepsilon)\),
this proves (W21). \(\square\)

In particular, the unmodified geometric critical case \(s=0\) has the previously
missing matching lower rate \(\Theta(\log(1/\varepsilon))\). The harmonic
critical case \(s=1\) has the sharper \(\Theta(\log\log(1/\varepsilon))\) rate.

### 14.6. A controlled robustness extension

The lower-potential argument also works when source probabilities inside block
\(j\) are nonuniform but each is at most \(\kappa\pi_j/m_j\), for one common
\(\kappa\ge1\). Before a pair the next-query repeat probability is at most
\(\kappa\pi_jk/m_j\); the fresh-category contribution remains at most
\(\pi_j\lambda_j(2k+1)/m_j\). Replace the factor 3 in (W3) by
\(\kappa+2\). The target-side coupling only uses block target mass and remains
valid for arbitrary within-block target weights.

For a matching upper law under nonuniform source and target, one may assume in
addition source probabilities at least \(\pi_j/(\kappa m_j)\), and target
conditional probabilities at most \(\kappa' /m_j\). Thin the source within
the chosen block to a uniform stream using its minimum category mass; its
rate is at least \(\pi_j/\kappa\). Generate a uniform collision winner and
accept it with probability \(m_jw_a/(\kappa'\eta_j)\), restarting this
within-block procedure on rejection. Acceptance probability is exactly
\(1/\kappa'\), so the expected original-query cost is at most
\(\kappa\kappa'H_{m_j,2}/\pi_j\). This proves the same summability criterion
with explicit comparison-factor losses. It still requires (W2); it is not a
solution to arbitrary finite source profiles.

### 14.7. Dependence on the earlier reductions

The birthday scale, the target-block upper algorithm, and the fixed-reference
pair-collision coupling were established in the earlier sections and are
not new ingredients of the aggregation argument. The new ingredient here is the discrete
maximum-progress potential (W5) and its uniform stopped drift bound (W9)--(W11).
It aggregates the old individual block constraints into a summability lower
bound while fully allowing adaptive stopping. This closes both the harmonic
critical gap and the missing critical approximate-cost lower rate in the
geometric block family specified above.

The general natural-weight dyadic profile equivalence and a complete
arbitrary-function intrinsic Bernoulli-factory criterion remain outside this
result. Section 19 proves that the infinite-singleton extension of the
weighted reward bound is false without an additional source restriction. The unrestricted finite-profile question therefore remains open.

The simultaneous finite natural-weight consequence is stated and proved in Section 16.

## 15. The occupancy-power hierarchy for every fixed order

### 15.1. Block model and theorem

Fix an integer \(d\ge2\), and partition a finite or countably infinite source
alphabet into finite nonempty blocks \(B_j\). Write \(m_j=|B_j|\),
\(\pi_j>0\), \(\sum_j\pi_j=1\). The source is uniform within each block,
so a category in block \(j\) has probability \(\pi_j/m_j\). The target
is uniform within each block and has arbitrary specified block masses
\(\eta_j\ge0\), \(\sum_j\eta_j=1\). The acquisition rule observes the
ordinary iid source stream, stops, and outputs a category with the prescribed
target law after observing that category at least \(d\) times. Every original
query is charged; no choice of the next source block is available.

Set
\[
 \alpha_d=1-1/d,\qquad
 \lambda_j=\frac{m_j^{\alpha_d}}{\pi_j},\qquad
 \beta_d=\frac{(d-1)^2}{d},\qquad
 S_d=\sum_jm_j^{-\beta_d}.
\tag{G1}
\]
Assume, after ordering the blocks, that
\[
 \lambda_{j+1}\ge\rho\lambda_j\quad(\rho>1),\qquad S_d<\infty.
\tag{G2}
\]
For finite collections, the same estimates hold with their actual \(S_d\).
Uniformity over different finite instances requires common bounds on \(\rho\)
away from one and on \(S_d\). This is a structural source-class assumption,
not a claim covering every finite source profile.

For an explicit permissible constant put \(A_d=d2^{d-1}\) and
\[
 C_{d,\rho,S_d}=
 \frac{1+(d-1)A_d}{1-\rho^{-\alpha_d}}
 +A_d\sum_{r=2}^{d-1}\frac1{1-\rho^{-(r-1)/d}}
 +A_d S_d,
\tag{G3}
\]
where the middle sum is empty for \(d=2\).

**Theorem G1 (weighted cost for fixed-order acquisition).** There is a finite
constant \(B_d\), depending only on \(d\), such that
\[
 \frac1{C_{d,\rho,S_d}}\sum_j\eta_j\lambda_j
 \ \le\ V_d(\pi,m;\eta)
 \ \le\ B_d\sum_j\eta_j\lambda_j.
\tag{G4}
\]
The inequalities are in the extended nonnegative reals. They hold
simultaneously for every target distribution and every finite or countable
number of blocks satisfying (G2). In particular, finite mean is possible
exactly when the displayed weighted sum is finite.

### 15.2. The progress function

Let \(n_{j,r}(t)\) be the number of categories in block \(j\) observed at
least \(r\) times by time \(t\). For \(1\le r\le d-1\), set
\[
 a_{j,r}=m_j^{1-r/d},\qquad
 x_{j,r}(t)=n_{j,r}(t)/a_{j,r}.
\]
Before block \(j\) has any \(d\)-fold repeat define
\[
 f_j(t)=\lambda_j
 \min\left\{\sum_{r=1}^{d-1}x_{j,r}(t)^{d/r},1\right\}.
\tag{G5}
\]
After its first \(d\)-fold repeat define \(f_j(t)=\lambda_j\).
Finally let \(F_t=\max_j f_j(t)\) and \(F_0=0\).

Only finitely many blocks have been visited at any finite time, so this maximum
is finite and attained, even for a countable source. All its terms are
nonnegative and nondecreasing. In particular, completion of a category in
block \(j\) implies \(F_t\ge\lambda_j\).

Fix a full observed history and let \(R=F_t\). A block with
\(\lambda_j\le R\) cannot increase \(F\). For a block with
\(\lambda_j>R\), it has not completed, its cap is inactive, and writing
\(y=R/\lambda_j<1\) gives
\[
 x_{j,r}\le y^{r/d}\quad(1\le r\le d-1).
\tag{G6}
\]
For calculation use \(n_{j,0}=m_j\), \(a_{j,0}=m_j\), \(x_{j,0}=1\).

A query can increase at most one \(n_{j,r}\), by one. The probability of
an increase at level \(r\le d-1\) is at most
\(\pi_j n_{j,r-1}/m_j\): its precise value counts categories currently
at level exactly \(r-1\), and replacing that number by the number at least
\(r-1\) is an upper bound. Such a query increases the block potential by
at most
\[
 \lambda_j\big[(x_{j,r}+a_{j,r}^{-1})^{d/r}-x_{j,r}^{d/r}\big].
\tag{G7}
\]
The possible truncation at one only decreases this increment. If this change
does not overtake the current maximum, its actual increment in \(F\) is zero;
otherwise the increment in \(F\) is no larger than (G7), because
\(f_j(t)\le R\).

For \(1\le p\le d\) and \(u,h\ge0\), the elementary mean-value bound
\[
 (u+h)^p-u^p\le A_d(u^{p-1}h+h^p)
\tag{G8}
\]
follows from \(p(u+h)^{p-1}h\) and
\((u+h)^{p-1}\le2^{p-1}(u^{p-1}+h^{p-1})\).
Here all exponents \(p=d/r\) are strictly greater than one, so there is
no zero-power ambiguity at \(u=0\).

Multiplying (G8) by the probability of a level-\(r\) increment gives two
terms. The first simplifies exactly to
\[
 \frac{\pi_j\lambda_j}{m_j}\,
       n_{j,r-1}\frac{x_{j,r}^{d/r-1}}{a_{j,r}}
 =x_{j,r-1}x_{j,r}^{d/r-1}
 \le y^{(d-1)/d}.
\tag{G9}
\]
For \(r=1\), use \(x_{j,0}=1\); for \(r>1\), the last inequality uses
(G6) for both indices. The discrete increment term is
\[
 \frac{\pi_j\lambda_j}{m_j}\,
       \frac{n_{j,r-1}}{a_{j,r}^{d/r}}
 =x_{j,r-1}m_j^{-(d-r)^2/(dr)}
 \le y^{(r-1)/d}m_j^{-(d-r)^2/(dr)}.
\tag{G10}
\]
For \(r=1\) this is exactly \(m_j^{-\beta_d}\), independent of \(R\).
For \(r\ge2\), its exponent of \(y\) is positive and the additional
power of \(m_j\) is at most one.

A \(d\)-fold repeat in this block has probability at most
\(\pi_j n_{j,d-1}/m_j\). Its increment in \(F\) is at most \(\lambda_j\).
Thus its contribution is at most
\[
 \frac{\pi_j\lambda_j}{m_j}n_{j,d-1}
 =x_{j,d-1}\le y^{(d-1)/d}.
\tag{G11}
\]
Adding (G9)--(G11), and permitting harmless overcounting of the disjoint
next-query events, bounds the contribution of block \(j\) by
\[
 [1+(d-1)A_d]y^{\alpha_d}
 +A_dm_j^{-\beta_d}
 +A_d\sum_{r=2}^{d-1}y^{(r-1)/d}.
\tag{G12}
\]
For any exponent \(v>0\), geometric separation implies
\[
 \sum_{j:\lambda_j>R}(R/\lambda_j)^v
 \le(1-\rho^{-v})^{-1}
\tag{G13}
\]
when \(R>0\), by starting at the first eligible block and summing a
geometric series; for \(R=0\) every summand is zero. The remaining
initial-progress contributions sum to \(S_d\). Consequently, on every
history,
\[
 \mathbb E[F_{t+1}-F_t\mid\mathcal F_t]
 \le C_{d,\rho,S_d}.
\tag{G14}
\]
The bound remains valid when the filtration includes responses and private
randomness, because the next category is iid from the same known source.
The countable conditional sums are sums of nonnegative terms with the finite
bound displayed in (G14).

### 15.3. Stopping and the matching construction

For every stopping time \(T\) and every integer \(n\), predictable querying
and summation of (G14) give
\[
 \mathbb E F_{T\wedge n}
 =\sum_{t\lt n}\mathbb E[
       \mathbf1_{\{T>t\}}(F_{t+1}-F_t)]
 \le C_{d,\rho,S_d}\mathbb E(T\wedge n).
\tag{G15}
\]
Since the potential is nondecreasing, monotone convergence proves
\(\mathbb E F_T\le C_{d,\rho,S_d}\mathbb ET\) whenever \(T\) is almost
surely finite, allowing infinite expectations. On an acquisition path
\(\lambda_J\le F_T\); taking expectations proves the lower half of (G4).
No second moment or uniform integrability of the stopping time is assumed.

For the upper half, privately draw block \(j\) with law \(\eta\), retain
its iid within-block stream, and stop at its first \(d\)-fold repeat. The
winner is uniform by symmetry, and the expected charged cost is
\(H_{m_j,d}/\pi_j\). The classical fixed-order birthday estimate
\(H_{m,d}\le B_dm^{1-1/d}\) proves (G4).

Here is a direct justification that a uniform \(B_d\) exists. Poissonize a
uniform \(m\)-category stream at total rate one and take
\(t=m^{1-1/d}\). Each category has Poisson mean \(m^{-1/d}\le1\), so
the probability that it has at least \(d\) arrivals is at least
\(e^{-1}/(d!m)\). Independence gives a probability at least
\(p_d=1-\exp[-e^{-1}/d!]\) that some category completes within a
length-\(t\) interval. Independent successive intervals show that the mean
continuous time to a \(d\)-fold repeat is at most \(t/p_d\). The genuine
repeat time is no later than a repeat achieved within one interval. The
category sequence is independent of the rate-one exponential spacings, so
Tonelli gives that the mean continuous time equals the mean number of iid
queries; hence \(B_d=p_d^{-1}\) is permissible. This Poisson argument is
only a proof of the inherited birthday bound; the upper algorithm and the
new lower potential use the original discrete stream.

### 15.4. Exact and approximate estimation, including general kernels

For conditional Bernoulli powers let
\[
 \theta_\eta(p)=\sum_j\frac{\eta_j}{m_j}
                       \sum_{a\in B_j}p_a^d.
\tag{G16}
\]
An estimator is required to stop almost surely for every conditional vector,
have parameter-independent private randomness, and have a terminal output in
a fixed interval of width \(W\) containing the target range. For the
constructive upper bound use the fixed range \([0,1]\). Denote by
\(M_d(\pi,m;\eta)\) the infimum of the worst-case mean over these exact
\([0,1]\)-valued estimators on the stated finite or countable alphabet.

Let \(\nu_-\), \(\nu_+\) be the moment-matching priors from Section 3
of this manuscript, with gap \(\gamma_d=2^{2-2d}\). Under a
single reference experiment, assign the latent conditional parameters of all
groups independently with law \(\nu_-\). Countable products of these
finite probability spaces define this reference law without ambiguity.
For any one finite block, change just its latent parameters to \(\nu_+\).
The common initial \(d-1\) response laws can be coupled exactly as in the
inherited proof. If \(E_j\) is the event that a \(d\)-fold repeat in
block \(j\) has been read before stopping, exactness forces
\[
 \Pr_-(E_j)\ge\gamma_d\eta_j/W.
\tag{G17}
\]
For uniform absolute bias at most \(\varepsilon\), the same argument gives
\[
 \Pr_-(E_j)\ge(\gamma_d\eta_j-2\varepsilon)_+/W.
\tag{G18}
\]
Target functions and terminal outputs are bounded, so prior averaging of
their means is justified independently of any stopping-time moment. If a
worst-case mean is finite it bounds the reference mean by Tonelli. A divergent
reference mean proves that the worst-case mean is infinite; for \(d>2\) it
is not asserted to prove infinite mean at a specified fixed conditional vector.
For \(d=2\), the reference is exactly \(p_a=1/2\) for every category,
and the stronger fixed-input statement does hold.

Every stopped path has only finitely many completed blocks, and geometric
separation gives
\[
 \sum_{j:E_j}\lambda_j
 \le(1-\rho^{-1})^{-1}F_T.
\tag{G19}
\]
Combining (G15), (G18), and Tonelli proves the explicit simultaneous bound
\[
 \sup_p\mathbb E_pT
 \ge\mathbb E_-T
 \ge\frac{1-\rho^{-1}}{WC_{d,\rho,S_d}}
       \sum_j\lambda_j(\gamma_d\eta_j-2\varepsilon)_+.
\tag{G20}
\]
At \(\varepsilon=0\), the birthday block-selection construction returns
the product of its \(d\) responses and gives the matching upper bound
\(B_d\sum_j\eta_j\lambda_j\). Consequently, in this source class,
bounded exact conditional-power estimation has uniformly finite mean if and
only if \(\sum_j\eta_j\lambda_j<\infty\).

The same proof applies to the nondegenerate kernel model of Section 9. Namely,
let \(h\) be a bounded symmetric \(d\)-argument kernel, with an allowed
fixed output interval containing its range. Suppose known probability laws
\(\mu_0,\mu_1\) on a standard Borel response space give a polynomial
\[
 g_h(p)=\int h\,d((1-p)\mu_0+p\mu_1)^{\otimes d}
\]
whose leading coefficient \(c_h\ne0\). The target is the corresponding
weighted conditional kernel functional. Restricting every unknown response
law to this mixture family makes the first \(d-1\) observations match
under the same priors. The block gap is
\(\gamma_d|c_h|\eta_j\), so replace \(\gamma_d\) in (G17)--(G20) by
\(\gamma_d|c_h|\). The upper algorithm evaluates \(h\) on the \(d\)
retained responses from its selected category. Thus the same summability law
holds for every such fixed kernel. Constants depend on the fixed kernel and
output interval, never on the number of blocks or target weights. This uses
the inherited moment/kernel comparison; the new content is the aggregation
of the resulting requirements by (G5).

### 15.5. All target laws on a geometric source; sharp critical rates

Take the already studied source class
\[
 m_j=2^j,\qquad \pi_j=(1-2^{-a})2^{-aj},\qquad a>0.
\tag{G21}
\]
For each fixed \(d\), put \(\kappa=a+\alpha_d\) and \(\rho=2^\kappa\).
Then
\[
 \lambda_j=(1-2^{-a})^{-1}\rho^j,\qquad
 S_d=(1-2^{-\beta_d})^{-1}.
\tag{G22}
\]
For every target block distribution \(\eta\), Theorem G1 and (G20) give
\[
 V_d(\pi,m;\eta)\asymp_{a,d}
 M_d(\pi,m;\eta)\asymp_{a,d}
 \sum_{j\ge0}\eta_j2^{\kappa j}.
\tag{G23}
\]
The extended-real statement covers finite truncations with constants
independent of their length as well as infinite target support. Here the
source is the fixed infinite law (G21); an algorithm may ignore blocks whose
target mass is zero. If the source itself is truncated and renormalized,
(G4) applies with its own \(\pi_j\); the normalization lies between the
fixed positive constant \(1-2^{-a}\) and one, preserving uniform comparability.

In particular, for every real \(s\), let
\[
 \eta_j=\frac{\rho^{-j}(j+1)^{-s}}{Z_s},\qquad
 Z_s=\sum_{j\ge0}\rho^{-j}(j+1)^{-s}.
\tag{G24}
\]
The positive normalizer is finite for every real \(s\). Exact finite mean
is possible precisely for \(s>1\). Thus the harmonic boundary \(s=1\)
is impossible even though the inherited individual tail charges tend to zero.

**Theorem G2 (same-tolerance critical approximation law).** Let
\(M_{d,\varepsilon}^{a,s}\) denote the infimum worst-case mean of an
almost surely terminating \([0,1]\)-valued estimator of (G16) with uniform
absolute bias at most \(\varepsilon\), for source (G21) and target (G24).
For fixed \(a,d,s\), as \(\varepsilon\downarrow0\),
\[
 M_{d,\varepsilon}^{a,s}\asymp_{a,d,s}
 \begin{cases}
 1,&s>1,\\
 \log\log(1/\varepsilon),&s=1,\\
 (\log(1/\varepsilon))^{1-s},&s<1.
 \end{cases}
\tag{G25}
\]

For the lower bound use (G20) with \(W=1\). Let
\(N_- =\lfloor\log(1/\varepsilon)/(2\log\rho)\rfloor\).
Uniformly for \(j\le N_-\),
\[
 \eta_j/\varepsilon\ge
 Z_s^{-1}\varepsilon^{-1/2}
 (N_-+1)^{-\max(s,0)}\longrightarrow\infty.
\]
Thus for small enough \(\varepsilon\),
\(\gamma_d\eta_j-2\varepsilon\ge\gamma_d\eta_j/2\) on all these
indices. The lower bound is a positive fixed multiple of
\(\sum_{j=0}^{N_-}(j+1)^{-s}\).

For the upper bound let
\(N_+=\lceil2\log(1/\varepsilon)/\log\rho\rceil\). The target tail
above \(N_+\) is \(O_{a,d,s}(\rho^{-N_+}(N_++1)^{|s|})=o(\varepsilon)\).
Choose retained block \(j\le N_+\) with its original target probability
\(\eta_j\), apply its birthday/product procedure, and return zero
immediately on the remaining private-randomness mass. Its absolute bias is
at most the omitted target mass, and its worst-case mean is at most a fixed
multiple of \(\sum_{j=0}^{N_+}(j+1)^{-s}\). The elementary partial-sum
orders give (G25); for \(s>1\), the \(j=0\) term in (G20) also supplies
a positive constant lower bound. Both sides concern the same original bias
tolerance \(\varepsilon\); no exact asymptotic constant is claimed.

Setting \(s=0\) supplies the missing matching logarithmic lower bound
at the unmodified geometric critical exponent. Setting \(s=1\) proves the
logarithm-of-a-logarithm rate at the earlier unresolved harmonic boundary.
For \(d=2\) both lower bounds hold at the single fair conditional input.

### 15.6. Stability under comparable within-block probabilities

The theorem has a source distortion extension. Suppose the true within-block
source probabilities lie in
\([\pi_j/(K_s m_j),K_s\pi_j/m_j]\), with one fixed \(K_s\ge1\).
Every level-increment and completion probability in (G7)--(G11) is at most
\(K_s\) times its uniform bound. Thus the same potential satisfies
\(\mathbb EF_T\le K_s C_{d,\rho,S_d}\mathbb ET\). For the upper bound,
thin source observations inside the selected block to a uniform stream by
retaining category \(a\) with probability \(q_{\min,j}/q_a\).
The accepted stream has rate \(m_j q_{\min,j}\ge\pi_j/K_s\).

If target conditional probabilities inside the block are at most
\(K_t/m_j\), generate a uniform completed category and accept it with
probability \(m_j w_a/(K_t\eta_j)\), restarting that block's procedure
on rejection. The success probability is exactly \(1/K_t\), and the
successful category has the prescribed conditional target law. Independent
fresh episodes give the cost bound
\(K_sK_t B_d\sum_j\eta_j\lambda_j\), irrespective of dependence
between an episode's cost and its success. Blocks with \(\eta_j=0\) are
never chosen, so there is no division by zero. All thinning and rejected
episodes are charged. Lower comparison arguments change all conditional
response parameters in a block, so they use its target mass \(\eta_j\)
and remain valid for these nonuniform within-block target weights.

These perturbations preserve the explicit geometric source construction and
its summability and critical-rate conclusions up to the stated constants.
They do not remove the assumptions (G2), and no arbitrary-source or unknown-
source conclusion is asserted.

### 15.7. Contribution boundary

The fixed-order birthday bound, moment-matching priors, kernel embedding,
and block-selection upper algorithm are inherited. The new proof mechanism
is the compatible occupancy-power hierarchy (G5): every level of a partial
collision has the same homogeneous drift order (G9), while its discretization
is handled by (G10). Taking their blockwise maximum and using the separated
collision scales yields one first-moment bound valid at arbitrary stopping
times. This proves a sum law, rather than only the old maximum over blocks,
and closes the all-weight and critical-rate gaps for the stated source class.
The unrestricted finite dyadic-source conjecture and a general intrinsic
finite-mean criterion for arbitrary conditional functions remain open here.

## 16. Simultaneous finite natural-weight profiles

**Corollary P1.** There is an explicit sequence of positive finite known source
laws \(q^{(J)}\), with \(K_J\asymp J^5\) categories and natural target
weights \(w=q^{(J)}\), for which
\[
 V_2(q^{(J)},q^{(J)})\asymp J^3\asymp K_J^{3/5},
 \qquad
 M_2(q^{(J)},q^{(J)})\asymp K_J^{3/5}.
\tag{P1}
\]
All comparison constants are independent of \(J\). The largest individual
dyadic-block birthday charge is only of order \(J^2\). Thus the simultaneous
sum lower bound improves the inherited maximum lower bound by an unbounded
factor of order \(J\), or \(K_J^{1/5}\), on these same finite instances.

**Proof.** For \(j=0,\ldots,J-1\), take
\[
 m_j=(j+1)^4,\quad
 Z_J=\sum_{j=0}^{J-1}(j+1)^2 4^{-j},\quad
 \pi_j=\frac{(j+1)^2 4^{-j}}{Z_J},\quad \eta_j=\pi_j.
\tag{P2}
\]
All categories in block \(j\) have source mass
\(r_j=4^{-j}/[Z_J(j+1)^2]\). The normalizers satisfy
\(1\le Z_J\le\sum_{j\ge0}(j+1)^2 4^{-j}=80/27\).
Here
\[
 \lambda_j=\sqrt{m_j}/\pi_j=Z_J4^j,
 \qquad\sum_{j\lt J}m_j^{-1/2}
 =\sum_{j\lt J}(j+1)^{-2}\le2.
\]
The last inequality follows from \(1+\int_1^\infty x^{-2}dx=2\), so no
evaluation of the zeta function is needed. The pair-potential theorem has
uniform constants with \(\rho=4\). Its charge is exactly
\[
 \sum_{j\lt J}\eta_j\lambda_j
 =\sum_{j\lt J}(j+1)^2
 =J(J+1)(2J+1)/6\asymp J^3.
\tag{P3}
\]
The known estimator--acquisition comparison
\(V_2/4\le M_2\le V_2\) transfers the same order to every bounded exact
label-adaptive estimator; it does not transfer an exact asymptotic constant.

The total number of categories is
\(K_J=\sum_{j\lt J}(j+1)^4\), which is between \(J^5/5\) and
\((J+1)^5/5\) by elementary integral bounds. Finally,
\(r_{j+1}/r_j=\frac14[(j+1)/(j+2)]^2\le1/4\), so different blocks
occupy different dyadic probability bins; identical masses within a block
belong to one bin, including when the mass is a dyadic boundary. Therefore
the largest bin charge is \(\max_j\sqrt{m_j}=J^2\), and the bin-charge
sum is (P3). No succession of vanishing-mass limits is used: each whole
finite law is treated at once by the same constants. \(\square\)

A fixed-order extension is immediate but is stated with its assumptions.
Choose an integer \(p\ge1\) with \(p(d-1)^2/d>1\), set
\(m_j=(j+1)^p\), and choose
\(\pi_j=m_j^{1-1/d}4^{-j}/Z_J\), again with natural target weights.
Then \(S_d\) is uniformly finite, \(\lambda_j=Z_J4^j\), and
\[
 V_d(q^{(J)},q^{(J)})\asymp_{d,p}
 M_d(q^{(J)},q^{(J)})\asymp_{d,p}
 K_J^{[p(1-1/d)+1]/(p+1)}.
\tag{P4}
\]
Here \(p\) is fixed, and the comparison constants may depend on it. This
exhibits a family of simultaneous finite-profile laws for each fixed quota.
It does not assert the full dyadic-sum conjecture for all finite distributions.


## 17. A Lorentz cost law for arbitrary target distributions

### 17.1. Model and the scalar quantity

Fix an integer \(d\ge2\), a finite alphabet of size \(K\ge1\), a known
source distribution \(q\), and an arbitrary known target distribution \(w\).
Zero target weights are allowed. Each query supplies the next independent
source category. A category-only acquisition rule stops almost surely and
returns a category \(J\) with law exactly \(w\), having observed that category
at least \(d\) times. Let \(V_d(q,w)\) be the infimum of its expected number
of original queries. Rules may use the entire category history and independent
private randomness. Observations outside a currently useful set are charged.

In the statistical problem a query also supplies an independent Bernoulli
response of unknown mean \(p_a\) conditional on category \(a\). For the target
\[
\theta_w(p)=\sum_{a=1}^K w_a p_a^d,
\tag{L1}
\]
let \(M_d^I(q,w)\) be the infimum of \(\sup_p\mathbb E_pT\) over all
exactly unbiased estimators that stop almost surely at every parameter and
have output in a fixed interval \(I=[L,U]\supseteq[0,1]\) of finite width
\(W=U-L\). The estimator may use responses in its stopping rule. The
constructive upper bound below has output in \([0,1]\).

Relabel the categories so that
\(w_1\ge w_2\ge\cdots\ge w_K\ge0\), breaking ties arbitrarily, and put
\(w_{K+1}=0\). Set
\[
\alpha=1-1/d,\qquad \beta=(d-1)^2/d,
\qquad
\mathcal Q_d(w)=\sum_{i=1}^K w_i i^{-1/d},
\tag{L2}
\]
and define the equivalent scalar
\[
\mathcal R_d(w)
 =\sum_{n=1}^K n^\alpha(w_n-w_{n+1})
 =\sum_{i=1}^K w_i\bigl(i^\alpha-(i-1)^\alpha\bigr).
\tag{L3}
\]
Thus \(\mathcal Q_d\) is the usual finite sorted-weight Lorentz expression [13],
with its normalization fixed explicitly by (L2). No facts about Lorentz
spaces are needed in the proof.

Use the constants from Section 15:
\[
A_d=d2^{d-1},\qquad B_d=(1-e^{-e^{-1}/d!})^{-1},
\tag{L4}
\]
\[
C_{d,\rho,S}
 =\frac{1+(d-1)A_d}{1-\rho^{-\alpha}}
  +A_d\sum_{r=2}^{d-1}\frac1{1-\rho^{-(r-1)/d}}+A_dS.
\tag{L5}
\]
The middle sum is empty if \(d=2\). In this note take the fixed values
\[
\rho_d=2^{1/d},\qquad S_d^*=(1-2^{-\beta})^{-1},\qquad
C_d^*=C_{d,\rho_d,S_d^*},\qquad
c_d=\bigl[(1+2^\alpha)C_d^*\bigr]^{-1}.
\tag{L6}
\]
All these constants depend only on the fixed order \(d\), not on \(K\),
the weights, their number of distinct levels, or the number of nonzero weights.

### 17.2. Theorem L1: arbitrary target weights

**Theorem L1.** Suppose there are constants \(0<\ell\le1\le u<\infty\)
such that
\[
\ell/K\le q_a\le u/K\qquad(1\le a\le K).
\tag{L7}
\]
Then every target law \(w\) satisfies
\[
\boxed{
\frac{c_d K}{u}\mathcal Q_d(w)
\ \le\ V_d(q,w)
\ \le\ \frac{B_d K}{\ell}\mathcal R_d(w)
\ \le\ \frac{B_d K}{\ell}\mathcal Q_d(w).
}
\tag{L8}
\]
For the statistical problem, with \(\gamma_d=2^{2-2d}\),
\[
\boxed{
\frac{\gamma_d c_d K}{W u}\mathcal Q_d(w)
\ \le\ M_d^I(q,w)
\ \le\ \frac{B_d K}{\ell}\mathcal R_d(w).
}
\tag{L9}
\]
In particular,
\[
V_d(u_K,w)\asymp_d K\mathcal Q_d(w),\qquad
M_d^I(u_K,w)\asymp_{d,W}K\mathcal Q_d(w),
\tag{L10}
\]
simultaneously for all finite \(K\) and all \(w\), where \(u_K\) denotes
the uniform source. The same equivalences hold with constants depending on
\(d,\kappa\), and on \(W\) for estimation, whenever
\(1/(\kappa K)\le q_a\le\kappa/K\).

There is no separated-spectrum or block-summability assumption on the input
target distribution. The lower proof constructs a suitable family of rank
blocks from any target. There is also no such input assumption on the source
beyond the explicit bounded-density condition (L7). The theorem does not claim
a constant independent of density ratio for arbitrary nonuniform sources.

### 17.3. The scalar identities and the upper algorithm

The equality in (L3) follows by summation by parts. For every integer
\(i\ge1\),
\[
\alpha i^{-1/d}
\le i^\alpha-(i-1)^\alpha\le i^{-1/d}.
\tag{L11}
\]
For the lower inequality integrate \(\alpha t^{\alpha-1}\) over
\([i-1,i]\); this integrand is at least \(\alpha i^{\alpha-1}\).
For the upper inequality use
\((1-1/i)^\alpha\ge1-1/i\). These arguments include \(i=1\).
Consequently,
\[
\alpha\mathcal Q_d(w)\le\mathcal R_d(w)\le\mathcal Q_d(w).
\tag{L12}
\]
Equivalently, writing \(N_w(t)=|\{i:w_i\ge t\}|\),
\[
\mathcal R_d(w)=\int_0^1N_w(t)^\alpha\,dt.
\tag{L13}
\]
The values at the finitely many jump points do not affect the integral.

The representation of a decreasing mass function as a mixture of uniform
prefix laws is classical. Jankowski and Wellner [12, equations (1.1)--(1.2)]
record exactly this representation and its mixing weights, with indices
starting at zero. We use its finite, one-indexed version. For a uniform
source, define
\[
a_n=n(w_n-w_{n+1}),\qquad 1\le n\le K.
\tag{L14}
\]
The numbers \(a_n\) are nonnegative and sum to \(\sum_iw_i=1\). Privately
choose \(N=n\) with probabilities \(a_n\). Retain source categories in
the prefix \(\{1,\ldots,n\}\), and stop at its first \(d\)-fold repeat.
The repeated category is uniform in this prefix by permutation symmetry.
Therefore the returned category has probability
\[
\Pr(J=i)=\sum_{n\ge i}\frac{a_n}{n}
        =\sum_{n\ge i}(w_n-w_{n+1})=w_i.
\tag{L15}
\]

Let \(H_{n,d}\) be the expected number of uniform \(n\)-category draws to
the first \(d\)-fold repeat. The elementary birthday estimate proved in
Section 15 gives \(H_{n,d}\le B_dn^\alpha\). Prefix draws arrive
with probability \(n/K\); their geometric waiting times are independent of
their uniform prefix labels. Thus, conditional on \(N=n\), the expected
number of original queries is
\[
\frac K n H_{n,d}\le B_dK n^{-1/d}.
\tag{L16}
\]
Averaging (L16) using (L14) gives
\(B_dK\mathcal R_d(w)\). This proves the uniform-source acquisition upper
bound without rejection of a collision winner.

For a source satisfying the lower inequality in (L7), independently retain a
query of category \(a\) with probability
\[
\frac{\ell}{Kq_a}\le1.
\tag{L17}
\]
Each retained category then has unconditional per-query probability
\(\ell/K\). The retained stream is iid uniform, with retention probability
\(\ell\). Its geometric query gaps are independent of the retained labels.
Run the preceding uniform-source algorithm on that stream. If it uses \(H\)
retained draws, summing the gap means, conditionally on the retained label
sequence and the algorithm's private seed, gives
\(\mathbb ET=\mathbb EH/\ell\). This accounts for every discarded original
query and proves the upper half of (L8).

For estimation, use exactly this response-independent acquisition rule and
return the product of the first \(d\) retained Bernoulli responses from its
winner. Conditional on the winner and on all category information, those
responses have product mean \(p_J^d\). Hence the output is in \([0,1]\),
has expectation (L1), and has the same query cost. This proves the upper half
of (L9).

### 17.4. The selected-block progress lemma

We spell out why the progress theorem may be applied to a selected family
whose source masses sum to less than one, and why only a pointwise upper
bound on the true source is needed for the lower proof.

Take any disjoint finite blocks \(B_j\) of a uniform \(K\)-category
alphabet, not necessarily covering the alphabet. Write \(m_j=|B_j|\) and
\[
\pi_j=m_j/K,\qquad \lambda_j=m_j^\alpha/\pi_j=Km_j^{-1/d}.
\tag{L18}
\]
Suppose their \(\lambda_j\), in increasing order, satisfy
\(\lambda_{j+1}\ge\rho\lambda_j\), and
\(\sum_jm_j^{-\beta}\le S\). For occupancy counts
\(n_{j,r}=|\{a\in B_j:a\text{ has been seen at least }r\text{ times}\}|\),
put
\[
x_{j,r}=n_{j,r}/m_j^{1-r/d}\qquad(1\le r\le d-1).
\]
Before the first \(d\)-fold repeat in block \(j\), set
\[
f_j=\lambda_j\min\left\{\sum_{r=1}^{d-1}x_{j,r}^{d/r},1\right\};
\tag{L19}
\]
after that repeat set \(f_j=\lambda_j\). Finally set \(F=\max_jf_j\),
with the empty maximum zero. The counts use every original query, including
any observations an upper-bound algorithm might elect to discard.

The following two properties hold under any true source with \(q_a\le u/K\):
\[
\text{completion in block }j\ \Longrightarrow\ F_T\ge\lambda_j,
\qquad
\mathbb E F_T\le u C_{d,\rho,S}\mathbb ET.
\tag{L20}
\]
The stopping time can depend on responses. For a finite alphabet and an
almost surely finite stopping time, the second inequality uses extended
nonnegative expectations and requires no second moment.

Here are the drift details. In a current state with \(F=R\), only blocks
with \(\lambda_j>R\) can increase the maximum. Such a block is unfinished,
its cap is inactive, and, with \(y=R/\lambda_j<1\),
\(x_{j,r}\le y^{r/d}\). Under the uniform template source, a level-\(r\)
increment occurs with probability at most
\(\pi_j n_{j,r-1}/m_j\), taking \(n_{j,0}=m_j\). Apply
\[
(z+h)^p-z^p\le A_d(z^{p-1}h+h^p),\qquad 1\lt p\le d,
\tag{L21}
\]
with \(p=d/r\) and \(h=m_j^{-(1-r/d)}\). Multiplication by that event
probability and by \(\lambda_j\) yields a main contribution at most
\(A_d y^\alpha\), and a remainder at most
\[
A_d y^{(r-1)/d}m_j^{-(d-r)^2/(dr)}.
\tag{L22}
\]
For \(r=1\) the remainder is \(A_dm_j^{-\beta}\); for \(r\ge2\)
it is at most \(A_dy^{(r-1)/d}\). The first \(d\)-fold repeat itself
has probability at most \(\pi_jn_{j,d-1}/m_j\), and its jump is at most
\(\lambda_j\), giving a further \(y^\alpha\). Hence one block's
conditional expected contribution to the increase of the maximum is at most
\[
[1+(d-1)A_d]y^\alpha
 +A_dm_j^{-\beta}
 +A_d\sum_{r=2}^{d-1}y^{(r-1)/d}.
\tag{L23}
\]
The maximum's increase is no greater than the increment of the affected
block. Geometric separation gives, for every \(v>0\),
\(\sum_{j:\lambda_j>R}(R/\lambda_j)^v\le(1-\rho^{-v})^{-1}\);
for \(R=0\) all these terms are zero. Sum (L23) to obtain conditional
drift at most \(C_{d,\rho,S}\). A category outside the selected union
changes no block potential, so the fact that \(\sum_j\pi_j\) can be less
than one creates no missing term.

For a nonuniform source, the increment for each possible next category is
a fixed nonnegative number once the full history is fixed. As
\(q_a\le u/K\), the sum of these increments weighted by the true source
is at most \(u\) times the uniform-template sum. Thus the conditional
drift is at most \(uC_{d,\rho,S}\), even when the history contains
responses and private randomness. Predictable stopped summation gives
\[
\mathbb EF_{T\wedge n}
 \le uC_{d,\rho,S}\mathbb E(T\wedge n).
\tag{L24}
\]
The potential is nondecreasing; monotone convergence proves (L20).

### 17.5. Rank blocks give the acquisition lower bound

Let \(R=\lfloor\log_2(K+1)\rfloor\ge1\), and use all complete dyadic
rank blocks
\[
B_r=\{2^r,\ldots,2^{r+1}-1\},\qquad 0\le r\le R-1.
\tag{L25}
\]
These blocks cover ranks \(1,\ldots,2^R-1\). The remaining tail, if
nonempty, is not included in the potential. Write
\[
\eta_r=\sum_{i\in B_r}w_i,\qquad
H(w)=\sum_{r=0}^{R-1}\eta_r2^{-r/d}.
\tag{L26}
\]
Their sizes are \(m_r=2^r\), and their scales are
\(\lambda_r=K2^{-r/d}\). Ordered by decreasing rank-block index, the
scales increase with ratio exactly \(\rho_d=2^{1/d}\). Also,
\[
\sum_{r=0}^{R-1}m_r^{-\beta}
\le(1-2^{-\beta})^{-1}=S_d^*.
\tag{L27}
\]
Consequently (L20) holds with constant \(uC_d^*\).

Every complete block contributes at most \(\eta_r2^{-r/d}\) to
\(\mathcal Q_d(w)\). To bound the uncovered tail, let
\(h=K-2^R+1\), so \(0\le h<2^R\). Monotonicity of the target weights
gives
\[
\sum_{i=2^R}^K w_i
\le h w_{2^R-1}
\le2\eta_{R-1}.
\tag{L28}
\]
Indeed the preceding complete block has \(2^{R-1}\) members, each with
weight at least \(w_{2^R-1}\). Since all tail ranks are at least
\(2^R\),
\[
\sum_{i=2^R}^K w_i i^{-1/d}
\le2\eta_{R-1}2^{-R/d}
=2^\alpha\eta_{R-1}2^{-(R-1)/d}.
\tag{L29}
\]
The tail sum is zero if it is empty. Thus, for every \(K\ge1\),
\[
\mathcal Q_d(w)\le(1+2^\alpha)H(w).
\tag{L30}
\]

Consider any admissible acquisition rule. If it returns a category from a
selected block, that block has completed. Its terminal potential therefore
dominates the block scale on that event, so
\[
K H(w)=\sum_r\eta_r\lambda_r
\le\mathbb EF_T\le uC_d^*\mathbb ET.
\tag{L31}
\]
There is no assumption that the target is uniform within a rank block:
only its total output probability \(\eta_r\) enters this inequality.
Combining (L30)--(L31) gives the lower half of (L8).

### 17.6. The lower bound for every bounded exact estimator

This section uses the finite moment-matching prior pair inherited from
Section 3. They are laws \(\nu_-\),
\(\nu_+\) on \([0,1]\) whose moments through order \(d-1\) agree and
whose degree-\(d\) moments differ by
\(\gamma_d=2^{2-2d}>0\), with the plus prior having the larger moment.
Under a common reference experiment independently draw every \(p_a\) from
\(\nu_-\), and run any estimator admissible for \(M_d^I(q,w)\).

Let \(D\) be the random subset of selected rank blocks in which a category
has been read at least \(d\) times before the estimator stops. For any
subset \(A\) of the finitely many selected blocks, compare the reference
with the experiment replacing the priors by \(\nu_+\) in all categories
of those blocks. The target expectations differ by
\[
\gamma_d\sum_{r\in A}\eta_r.
\tag{L32}
\]
For each changed category, the laws of its first \(d-1\) response bits
coincide: each bit-pattern probability is a polynomial of degree at most
\(d-1\) in its Bernoulli mean. Couple these response prefixes and the
whole category stream and private randomness identically. The two stopped
experiments coincide unless a changed category's \(d\)-th response is
read. The probability of that event is the reference probability
\(\Pr_-(D\cap A\ne\varnothing)\). Since both terminal outputs lie in
the same interval of width \(W\), exactness implies
\[
\Pr_-(D\cap A\ne\varnothing)
\ge\frac{\gamma_d}{W}\sum_{r\in A}\eta_r.
\tag{L33}
\]
The difference (L32) is valid for all weights inside a block, without any
uniformity assumption. Prior integration of bounded terminal outputs and
targets is justified independently of a stopping-time moment.

For completeness, the finite random-set selection principle applied to
(L33) has the following elementary proof. Write \(p_E=\Pr_-(D=E)\) and
\(t_r=\gamma_d\eta_r/W\). Form a finite network with a source-to-set
edge of capacity \(p_E\), an unlimited-capacity edge from \(E\) to
each \(r\in E\), and an element-to-sink edge of capacity \(t_r\).
For a fixed set \(A\) of element vertices on the sink side, the minimum
finite cut has capacity
\[
\sum_{r\notin A}t_r+\Pr_-(D\cap A\ne\varnothing)
\ge\sum_r t_r.
\tag{L34}
\]
Here every set vertex meeting \(A\) must lie on the sink side, and all
others can lie on the source side. The cut containing every element on
the source side has capacity \(\sum_rt_r\). Max-flow/min-cut therefore
provides a flow saturating every element-to-sink edge. Divide the outgoing
flow from set vertex \(E\) by \(p_E\), when \(p_E>0\), to obtain a
randomized selector that returns \(r\in E\) with unconditional
probability exactly \(t_r\), and returns a dummy symbol otherwise.
This is feasible because \(\sum_rt_r\le\gamma_d/W\le1\).

The selector is needed only as a probability certificate; it need not be
implemented by the estimator. Its returned scale is at most \(F_T\),
with scale zero for dummy. Hence (L20), (L26), and (L30) give
\[
\frac{\gamma_d K}{W}H(w)
\le\mathbb E_-F_T
\le uC_d^*\mathbb E_-T
\le uC_d^*\sup_p\mathbb E_pT,
\tag{L35}
\]
and the lower half of (L9) follows. The last inequality follows by Tonelli,
including infinite expectations. For \(d=2\), the minus reference prior
is concentrated at \(1/2\), so the lower bound already holds at the
single parameter vector \(p_a=1/2\). For general \(d\) the reference
prior can be nondegenerate; the proof does not assert a particular fixed
parameter with the full lower-bound constant.

### 17.7. Explicit target profiles and the range of the theorem

If \(w\) is uniform on exactly \(m\) categories, then
\(\mathcal Q_d(w)=m^{-1}\sum_{i=1}^m i^{-1/d}\asymp_d m^{-1/d}\).
Thus under a uniform source the cost is \(\Theta_d(Km^{-1/d})\),
including the endpoints of a point target and the full uniform target.
The full theorem additionally resolves arbitrary unequal target weights.

For a fixed exponent \(s\ge0\), take
\[
w_i=\frac{i^{-s}}{\sum_{j=1}^Kj^{-s}},\qquad 1\le i\le K.
\tag{L36}
\]
These weights are already in decreasing order. From (L2),
\[
K\mathcal Q_d(w)
=K\frac{\sum_{i=1}^K i^{-(s+1/d)}}{\sum_{i=1}^K i^{-s}}.
\tag{L37}
\]
Integral comparison for these two elementary sums gives, as \(K\to\infty\),
\[
V_d(u_K,w)\asymp_{d,s}
\begin{cases}
K^\alpha,&0\le s<\alpha,\\
K^\alpha\log K,&s=\alpha,\\
K^s,&\alpha\lt s<1,\\
K/\log K,&s=1,\\
K,&s>1.
\end{cases}
\tag{L38}
\]
For fixed \(W\), the same five regimes hold for \(M_d^I\), with
constants also depending on \(W\). For example, for \(d=2\) and
\(w_i\propto i^{-1/2}\), both resource costs are of order
\(\sqrt K\log K\), whereas a uniform target has order \(\sqrt K\).
No logarithmic dependence is hidden in the constants in (L8)--(L10).

The source condition (L7) extends these rates to every fixed bounded-density
family of source distributions. Its proof uses separate source bounds:
the lower theorem needs only \(q_a\le u/K\), and the upper construction
needs only \(q_a\ge\ell/K\). Taking \(u=K\max_aq_a\) and
\(\ell=K\min_aq_a>0\) also yields the valid, generally nonmatching bounds
\[
\frac{c_d\mathcal Q_d(w)}{\max_aq_a}
\le V_d(q,w)
\le\frac{B_d\mathcal R_d(w)}{\min_aq_a}.
\tag{L39}
\]
They are not advertised as a complete spectral answer for arbitrary source
profiles. The separate unrestricted weighted-sum claim for geometric singleton sources is refuted in Section 19.

### 17.8. Dependency and scope record

The step developed here is the rank-block extraction (L25)--(L31): a single
family of complete dyadic rank blocks has a dimension-free progress constant
and captures the Lorentz target weight up to a constant. This turns the
previous structured-block lower mechanism into a result applying to every
target distribution for a uniform, or bounded-density, source. The classical
prefix-mixture representation gives the matching explicit acquisition algorithm.

The progress inequalities themselves are the hierarchy proved in
Section 15; the birthday estimate and moment-matching/finite-Hall
estimation reduction are inherited components. This note supplies the
selected-subfamily extension, pointwise source domination, and the full
finite lower proof so that none of those applications requires uniform
target weights inside the constructed blocks. The theorem is finite; no
infinite uniform probability distribution or countable limiting statement
is asserted. The proposed contribution is the passive repeated-acquisition
cost interpretation, including its lower bound. Neither the Lorentz
functional nor the prefix-mixture identity is claimed as a new mathematical
object. The comparison with prior constructions is given in Section 1 and the references.


## 18. Partial acquisition by clipping the target distribution

### 18.1. Model and spectral quantity

Fix an integer d at least two and K positive categories. Every query is one
original observation from the uniform source on these categories. The known
target w is any probability vector, including vectors with zero coordinates.
Put alpha = 1 - 1/d. For a nonnegative vector u, let u_(i) denote its
decreasing rearrangement and define

\[
 \mathcal R_d(u)=\sum_{i=1}^K u_{(i)}
                 \bigl(i^\alpha-(i-1)^\alpha\bigr),
 \qquad
 \mathcal L_d(u)=\sum_{i=1}^K u_{(i)}i^{-1/d}.
\tag{U1}
\]

These quantities are homogeneous, and
\(\alpha\mathcal L_d(u)\le\mathcal R_d(u)\le\mathcal L_d(u)\).
For the lower coefficient bound use the integral of
\(\alpha x^{\alpha-1}\) over \([i-1,i]\); for the upper one use
\((1-1/i)^\alpha\ge 1-1/i\). In particular the constants depend only on d.

Let \(V_d^{\rm part}(u_K,w;\delta)\) be the infimum expected number of queries
over almost surely terminating rules that output a category observed at least
d times or a dummy symbol. With r_a the unconditional non-dummy output
probability, require \(0\le r_a\le w_a\) and
\(\sum_a r_a\ge1-\delta\). A dummy may be returned at time zero.

For \(0\le\delta\le1\), choose t in \([0,\max_a w_a]\) such that
\[
 \sum_a\min\{w_a,t\}=1-\delta,
 \qquad u_a^\delta=\min\{w_a,t\}.
\tag{U2}
\]
Use t = max w at delta zero and t = 0 at delta one. Continuity gives an
admissible threshold at every intermediate value. Set
\(\mathcal Q_d(w;\delta)=\mathcal R_d(u^\delta)\), and set it to zero
when delta exceeds one.

### 18.2. Theorem U1

**Theorem U1 (uniform-source partial frontier).** Let c_d and B_d be the
positive constants in the uniform-source full-target bounds
\[
 c_d K\mathcal L_d(v)\le V_d(u_K,v)
       \le B_d K\mathcal R_d(v)
\]
for every probability vector v. For every probability vector w and every
\(\delta\ge0\),
\[
 c_d K\mathcal Q_d(w;\delta)
 \le V_d^{\rm part}(u_K,w;\delta)
 \le B_d K\mathcal Q_d(w;\delta).
\tag{U3}
\]
The constants are independent of K, w, and delta. This is a same-delta
comparison for the partial-acquisition problem. It is not a claim of
same-epsilon equivalence for all approximate statistical estimators.

The optimal retained spectrum in the scalar comparison is obtained by
clipping large target masses to one common level, rather than deleting
categories in decreasing order of their source waiting times. If ell is the
number of coordinates with w_(i) at least t, then
\[
 \mathcal Q_d(w;\delta)=t\ell^\alpha+
      \sum_{i>\ell} w_{(i)}
             \bigl(i^\alpha-(i-1)^\alpha\bigr).
\tag{U4}
\]
At t = 0 the value is zero, so its possible tied choice of ell is immaterial.

#### Proof: minimizing the spectral cost

First we prove
\[
 \inf_{0\le u_a\le w_a,\,\sum_a u_a\ge1-\delta}
       \mathcal R_d(u)
       =\mathcal Q_d(w;\delta).
\tag{U5}
\]
For delta at least one, both sides of (U3) are zero by the immediate-dummy rule and the definition of the scalar quantity. The endpoint delta one of (U5) is immediate. When delta is less than one, scaling
down any feasible vector with excess total mass preserves its coordinate
bounds and decreases its homogeneous cost. It suffices to consider total
mass s = 1 - delta.

Sort w decreasingly. Coordinate bounds before sorting imply
\(u_{(i)}\le w_{(i)}\) for every i: otherwise at least i coordinates of u
would exceed w_(i), while fewer than i corresponding caps could do so.
Let ell be the last index with w_(ell) at least t. For every k at least ell,
\[
 \sum_{i\le k}u_{(i)}
 =s-\sum_{i>k}u_{(i)}
 \ge s-\sum_{i>k}w_{(i)}
 =\sum_{i\le k}u_i^\delta.
\tag{U6}
\]
For k below ell, the average of the first k entries of a decreasing vector
is at least the average of its first ell entries. The case k = ell of (U6)
therefore gives
\(\sum_{i\le k}u_{(i)}\ge kt=\sum_{i\le k}u_i^\delta\).
Thus every feasible u has at least as much mass in every leading prefix as
the clipped vector does. The two vectors have the same total mass.

The coefficients \(a_i=i^\alpha-(i-1)^\alpha\) are nonnegative and
decreasing. Summation by parts writes
\[
 \sum_i a_i u_{(i)}
 =a_Ks+\sum_{k=1}^{K-1}(a_k-a_{k+1})
                           \sum_{i\le k}u_{(i)}.
\tag{U7}
\]
Every coefficient in the latter sum is nonnegative, proving (U5).
Formula (U4) telescopes the equal clipped prefix.

#### Proof: lower acquisition bound

Consider any feasible partial rule of finite mean, with output probabilities
r and total real-output mass s' = sum r. If s' is zero, the desired lower
bound is zero. Otherwise restart the entire rule with independent private
randomness and fresh iid observations whenever it returns dummy. The first
real output has distribution r/s'; it has already appeared at least d
times in its successful run, and hence in the full concatenated stream.
The expected total number of charged queries is E T / s'. This follows by
summing the independent cycle costs, or by the elementary renewal equation;
zero-query failed cycles cause no issue because s' is positive.

The full-target lower bound gives
\[
 \mathbb ET\ge s' V_d(u_K,r/s')
       \ge c_d K\mathcal L_d(r)
       \ge c_d K\mathcal R_d(r)
       \ge c_d K\mathcal Q_d(w;\delta).
\tag{U8}
\]
Infinite mean rules satisfy the same inequality in the extended sense.

#### Proof: upper acquisition bound

Use u = u^delta and s = sum u. If s is zero return dummy. Otherwise run the
full-target upper construction for u/s with private probability s, and
return dummy immediately with the remaining probability. The real category
probabilities are exactly u_a, and the expected charged cost is at most
\(s B_d K\mathcal R_d(u/s)=B_d K\mathcal Q_d(w;\delta)\).
This proves (U3).

The construction is explicit. With u sorted and u_(K+1) = 0, choose a top-i
prefix with subprobability \(i(u_{(i)}-u_{(i+1)})\), whose total is s.
Ignore categories outside the chosen prefix until some inside category has
appeared d times, then output that category. Symmetry makes it uniform on
the prefix. Its mean cost is at most \(B_d K i^{-1/d}\). Averaging is
exactly the upper expression in (U3), and every ignored observation is
charged.

### 18.3. Consequence for approximate conditional powers

Let \(M_{d,\varepsilon}(u_K,w)\) minimize the worst-case query mean over all
almost surely terminating, \([0,1]\)-valued estimators having absolute bias
at most epsilon for \(\sum_a w_a p_a^d\) at every conditional parameter
vector p. The inherited common-reference moment comparison and finite
deficient Hall selection imply
\[
 \gamma_d c_d K
      \mathcal Q_d(w;2\varepsilon/\gamma_d)
 \le M_{d,\varepsilon}(u_K,w)
 \le B_d K\mathcal Q_d(w;\varepsilon),
 \qquad \gamma_d=2^{2-2d}.
\tag{U9}
\]

For clarity, the two trimming budgets are different. This is not an exact
all-epsilon characterization, and it does not exclude cheaper lower-degree
approximations. For epsilon at least one half, the constant output one half
already has zero cost; (U9) is consistent with that fact.

Here are the details of the lower transfer. In one common reference product
prior, changing the latent prior on a category subset A changes target mean
by gamma_d w(A). Bias at most epsilon at each parameter gives a mean-output
gap at least gamma_d w(A) - 2 epsilon. The coupling of the first d-1
responses in every changed category therefore gives
\(\Pr(C_T\cap A\ne\varnothing)\ge\gamma_d w(A)-2\varepsilon\)
for every A, where C_T is the random set of d-completed categories. Finite
deficient Hall selection supplies real-output probabilities
\(r_a\le\gamma_d w_a\) with total at least gamma_d - 2 epsilon.
Under the known reference prior the responses may be privately simulated;
this is a category acquisition rule of the same expected query cost and
with a possible dummy. Applying (U8) to the subprobability r gives
\[
 \mathbb E_-T\ge c_d K\mathcal R_d(r)
   \ge\gamma_d c_d K\mathcal Q_d(w;2\varepsilon/\gamma_d).
\]
The worst-case mean is at least the reference mean. When the displayed
mass requirement is nonpositive the bound is zero by convention.

For the upper bound use the clipped partial acquisition rule at budget
epsilon. On a real output return the product of its first d responses, and
on dummy return zero. The output is bounded by one, and missing target mass
at most epsilon bounds the absolute bias by epsilon. Decisions use category
identities only. At d = 2 the reference prior is the fixed fair parameter
vector; at higher d it is generally a nondegenerate product prior.

This section adds a closed scalar acquisition frontier in the unrestricted
target uniform-source setting. The moment-coupling and Hall tools are
inherited and are not counted again as new methods.

## 19. Adaptive reuse invalidates the unrestricted weighted sum

### 19.1. Conclusions and exact scope

Fix any \(\rho>1\). The geometric separation of the collision scales alone
does **not** imply a uniform inequality

\[
 \mathbb E\max\{\lambda_j:\text{block }j\text{ has completed by }T\}
 \le C_\rho\mathbb ET.
\tag{N1}
\]

The failure already occurs when every block is a singleton, so
\(\lambda_j=1/\pi_j\), and the scales are exactly geometric.

**Theorem N1 (finite-profile failure).** For every \(G>0\) there are a finite
integer \(M\), a singleton source

\[
 Q_M=\sum_{j=0}^{M-1}\rho^{-j},\qquad
 \pi_j=\rho^{-j}/Q_M,\qquad \lambda_j=Q_M\rho^j,
\tag{N2}
\]

and a randomized acquisition algorithm with finite mean ordinary iid query
count \(T\), which outputs a category \(J\) observed at least twice, such
that

\[
 \mathbb E\lambda_J>G\mathbb ET.
\tag{N3}
\]

Writing its output law as \(\eta_j=\Pr(J=j)\) gives a prescribed, known
target law. Thus the proposed lower bound by a constant depending only on
\(\rho\) times \(\sum_j\eta_j\lambda_j\) is false. The ordinary block
selection upper bound remains valid.

**Theorem N2 (failure of the infinite summability criterion).** On the single
fixed countable source

\[
 \pi_j=(1-\rho^{-1})\rho^{-j},\qquad j\ge0,
\tag{N4}
\]

there is a known target probability distribution \(\eta\) for which

\[
 V_2(\pi,1;\eta)<\infty,
 \qquad
 \sum_{j\ge0}\frac{\eta_j}{\pi_j}=\infty.
\tag{N5}
\]

This target can be chosen by the construction below and necessarily satisfies
\(\eta_j/\pi_j\to0\). In particular, it is not the natural target
\(\eta=\pi\), whose infinite-mean obstruction is preserved.

These conclusions do not contradict Section 14 or
Section 15: their hypotheses explicitly include the relevant
summability assumption. Here all \(m_j=1\), so \(S=M\) in a finite source
and \(S=\infty\) in the countable source. The new conclusion is that some
additional restriction really is needed for their uniform weighted lower
bound. It is not merely necessary to repair the first step of their existing
potential.

### 19.2. A precise clock device, with ordinary queries fully charged

It is convenient to establish a construction using independent Poisson
processes, then realize it by ordinary iid category queries plus private
randomness. This is only a device for specifying an allowed algorithm.

For a finite prefix or for all nonnegative indices, let the unnormalized
category rates be

\[
 r_j=\rho^{-j},\qquad
 Q=\sum_jr_j<\infty,
 \qquad v_j=r_j^{-1}=\rho^j.
\tag{N6}
\]

Let \(N_j(t)\) be independent Poisson processes of rates \(r_j\). Their
superposition has rate \(Q\); its successive category marks are iid with
law \(\pi_j=r_j/Q\), independently of its exponential interarrival times.
The actual singleton collision scale is

\[
 \lambda_j=1/\pi_j=Qv_j.
\tag{N7}
\]

An algorithm can generate the exponential interarrival times privately. At
each arrival it makes one ordinary iid category query; arrivals with
irrelevant marks are still queried and charged. It may stop at an internal
deadline before the next query. Its decisions use observed marks, time, and
private randomness, never an unqueried mark. Consequently its number of
charged queries is a permissible randomized discrete stopping time.

The calendar argument uses the natural filtration of the Poisson processes,
together with independent algorithmic randomization. None of the probes
conditions its calendar stopping rule on a future arrival gap. In the
discrete implementation a private gap may be generated before deciding
whether the next deadline permits another query; its only role is to
implement that same nonanticipating calendar rule. No future category mark
is revealed. The martingale identity below is applied in the natural
calendar filtration, not a filtration enlarged by unrevealed gaps.

If the calendar stopping time \(\tau\) is bounded, the expected number of
charged queries is exactly

\[
 \mathbb EN_{\rm all}(\tau)=Q\mathbb E\tau.
\tag{N8}
\]

Here there is no first-moment optional-stopping gap: for bounded \(\tau\),
apply the martingale identity for \(N_{\rm all}(t)-Qt\) first at bounded
grid stopping times decreasing to \(\tau\). The stopped counts are
dominated by the integrable count at a fixed larger time, so right
continuity and dominated convergence give (N8). All probes below have a
deterministic finite calendar horizon. The only unbounded final part is a
fresh wait for two occurrences of category 0; its expected charged cost is
directly \(2/\pi_0=2Q\), by the elementary negative-binomial mean.

Multiplying both the clock-model reward \(v_J\) and clock-model cost
\(\mathbb E\tau\) by \(Q\) leaves their ratio unchanged. Thus an
unbounded reward/cost ratio in this construction is exactly an unbounded
ratio for the required ordinary iid query cost. This applies both to finite
normalizations (N2) and to the one fixed infinite normalization (N4).

### 19.3. Bounded probes and their exact scaling

A **probe** uses only the Poisson processes with indices
\(0,\ldots,L-1\), has a stopping time \(0\le\tau_A\le H<\infty\), and
has nonnegative reward

\[
 W_A=\max\bigl(\{v_j:0\le j\lt L,\ N_j(\tau_A)\ge2\}\cup\{0\}\bigr).
\tag{N9}
\]

The probe is allowed to finish without a pair; it then has reward zero.
This permission is only for the intermediate construction. Section 19.5
turns the probes into genuine acquisition algorithms on every path.

Write

\[
 c=\mathbb E\tau_A>0,\qquad
 r=\mathbb EW_A,\qquad R=r/c,\qquad
 \Lambda=\rho^{L-1}.
\tag{N10}
\]

Both moments are finite, and \(W_A\le\Lambda\). Shifting the probe by
\(k\ge0\) means running the same rule on indices
\(k,\ldots,k+L-1\), with its internal clock divided by \(\rho^k\).
The shifted processes have precisely the required rescaled joint law.
Therefore its duration and reward have joint law

\[
 (\tau_A^{(k)},W_A^{(k)})
 \overset{d}= (\rho^k\tau_A,\rho^kW_A).
\tag{N11}
\]

Its duration is at most \(\rho^kH\). Observations outside that shifted
window are ignored in its decision rule, while remaining charged globally.

The class is nonempty. On the one-category process of rate 1, stop at
calendar time 1 and reward a pair if one has appeared. This gives

\[
 L=H=c=1,\qquad r=1-2/e>0.
\tag{N12}
\]

### 19.4. The amplification lemma

**Lemma N3.** Given any bounded probe A with \(c>0\) and any
\(0<\varepsilon<1\), there is another bounded probe B, depending on
finitely many indices, for which

\[
 \frac{\mathbb EW_B}{\mathbb E\tau_B}
 \ge R+1-\varepsilon.
\tag{N13}
\]

Moreover B can be chosen with arbitrarily large mean duration.

#### 19.4.1. Selecting the gap and the trigger window

Choose an integer \(D\ge L\) so large that

\[
 b=\rho^{-D}\Lambda<1,\qquad
 \delta=\rho^{-D}H<1,\qquad
 b+\delta/2\le\varepsilon/2.
\tag{N14}
\]

Let \(N\ge1\), to be enlarged below, and set

\[
 M=D+N,\qquad
 Q_M=\sum_{i=0}^{M-1}\rho^{-i},\qquad
 p=1-e^{-1}.
\tag{N15}
\]

B first waits for the first arrival among indices \(0,\ldots,M-1\),
but stops this wait at time \(1/Q_M\). If no such arrival has occurred, B
stops. If its first mark is outside the trigger window

\[
 \{D,D+1,\ldots,D+N-1\},
\tag{N16}
\]

B also stops. Otherwise let that first mark be \(j\). At this moment there
has been exactly one occurrence of category \(j\) within the relevant
prefix. B starts a fresh shifted copy of A at offset \(k=j-D\), and stops
when that copy stops. B retains all observations, in particular any further
occurrence of category \(j\), when computing its terminal reward (N9).

The shifted copy uses only

\[
 j-D,\ldots,j-D+L-1\le j-1.
\tag{N17}
\]

Thus it does not use the future process of category \(j\) in its stopping
rule. The processes after the first prefix arrival are fresh independent
Poisson processes. The initial condition on the first prefix mark creates
no dependence between their future increments. In particular, conditional
on the complete shifted-A path, the number of new \(j\)-arrivals during
its duration \(t\) is Poisson with mean \(r_jt\).

Only the finite prefix \(0,\ldots,M-1\) affects B. Its time is bounded by

\[
 \tau_B\le 1/Q_M+\rho^{N-1}H.
\tag{N18}
\]

The initial first-arrival test must be restricted to this finite prefix.
This restriction ensures that B remains a finitely supported probe for the
next application of the lemma; it also keeps the high trigger process out
of its shifted-A stopping rule.

#### 19.4.2. Conditional reward from the retained first occurrence

Conditional on the trigger mark \(j\), let \((t,w)\) denote the duration
and reward of shifted A. Then

\[
 t\le\rho^{j-D}H=\delta v_j,\qquad
 w\le\rho^{j-D}\Lambda=bv_j.
\tag{N19}
\]

If at least one new \(j\)-arrival occurs during the shifted probe, its
initial occurrence and this new occurrence form a genuine pair in category
\(j\). Therefore the terminal reward of B is at least

\[
 \max\{w,v_j\mathbf1_{\{\text{new }j\text{-arrival}\}}\}.
\]

Conditional on \((t,w)\), the expectation of this lower bound is

\[
 w+(v_j-w)(1-e^{-t/v_j}).
\tag{N20}
\]

The elementary inequality \(1-e^{-x}\ge x-x^2/2\), with
\(0\le t/v_j\le\delta\), now gives

\[
 \begin{aligned}
 w+(v_j-w)(1-e^{-t/v_j})
 &\ge w+(1-b)(1-\delta/2)t\\
 &\ge w+(1-\varepsilon/2)t.
 \end{aligned}
\tag{N21}
\]

Let \(\beta=(1-b)(1-\delta/2)\ge1-\varepsilon/2\). On integrating
over shifted A, the conditional expected reward is at least

\[
 \rho^{j-D}(r+\beta c).
\tag{N22}
\]

This is a same-category pair argument. No second-largest-observation bound,
unrestricted pair across distinct blocks, fixed-time-to-stopped-time
extrapolation, or unbounded optional-stopping assertion enters it.

#### 19.4.3. Amortizing the initial query

The mean initial waiting time is \(p/Q_M\). The probability that its first
mark is a specified trigger \(j\) before the deadline is
\(p\rho^{-j}/Q_M\). Consequently each trigger contributes the *same*
amount to unconditional continuation time:

\[
 \frac{p\rho^{-j}}{Q_M}\,\rho^{j-D}c
 =\frac{p\rho^{-D}c}{Q_M}.
\tag{N23}
\]

Thus, putting \(u=N\rho^{-D}c\), we have the exact mean-time identity
and a reward lower bound

\[
 \mathbb E\tau_B=\frac p{Q_M}(1+u),\qquad
 \mathbb EW_B\ge\frac p{Q_M}N\rho^{-D}(r+\beta c).
\tag{N24}
\]

In particular,

\[
 \frac{\mathbb EW_B}{\mathbb E\tau_B}
 \ge (R+\beta)\frac{u}{1+u}.
\tag{N25}
\]

Choose \(N\) so large that \(u\ge2(R+1)/\varepsilon\). Since
\(\beta\ge1-\varepsilon/2\), equation (N25) gives (N13). Moreover
\(Q_M\le Q_\infty=(1-\rho^{-1})^{-1}\), so (N24) tends to infinity
as \(N\to\infty\). Enlarging N further preserves the asserted ratio and
gives any prescribed lower bound on \(\mathbb E\tau_B\). This proves
the lemma.

All quantities needed to choose the parameters can be specified from known
rates and the finite instructions. In the choice of N one may use the
explicit bound \(R\le\Lambda/c\), hence require
\(u\ge2(\Lambda/c+1)/\varepsilon\). Formula (N24) gives c exactly at
each stage, and (N22) propagates an explicit reward lower bound. Thus the
construction does not require solving an unknown optimal-stopping problem
or learning a response parameter.

### 19.5. From probes to exact acquisition: proof of Theorem N1

Start from (N12) and repeatedly apply Lemma N3 with, for example,
\(\varepsilon=1/2\). Each application increases the guaranteed reward/time
ratio by at least \(1/2\). Hence bounded finite-prefix probes have
unbounded reward/time ratio. The final application can also ensure that its
mean duration c is at least 2.

For a requested G choose such a probe with

\[
 r/c>2G,\qquad c\ge2.
\tag{N26}
\]

After the probe, always wait for two **new** arrivals of category 0. Then
output the category of largest \(v_j\) among the pairs retained from the
probe and this fresh category-0 pair. The fresh wait has mean time 2,
independently of the past. Every path terminates almost surely and outputs
a category observed at least twice. The expected output reward is at least
r, and the expected clock duration is exactly \(c+2\). Therefore

\[
 \frac{\mathbb Ev_J}{\mathbb E\tau_{\rm total}}
 \ge\frac r{c+2}\ge\frac R2>G.
\tag{N27}
\]

Use the finite prefix containing all indices of the probe as the whole
source, normalize its rates as in (N2), and implement the clock privately.
Equations (N7)--(N8), followed by the direct mean for the fresh two-arrival
wait, yield

\[
 \mathbb ET=Q_M(c+2),\qquad
 \mathbb E\lambda_J=Q_M\mathbb Ev_J.
\tag{N28}
\]

Thus (N27) proves Theorem N1 for ordinary charged iid queries. Since every
block is a singleton, the requirement of a uniform target within a block is
automatic. The output law \(\eta\) is a fixed law determined entirely by
known rates and private randomness. Defining it as that law is legitimate
for this existential counterexample; no unknown input or conditional
parameter is used to select the target.

An immediate consequence is that no nonnegative zero-initial potential,
dominating every completed-block scale and having a historywise drift bound
depending only on \(\rho\), can exist for this source class. Such a
potential \(\Phi\) would satisfy \(\mathbb E\Phi_{T\wedge n}\le C_\rho\mathbb E(T\wedge n)\) by bounded stopping. Since \(T<\infty\) almost surely, \(\Phi_{T\wedge n}\to\Phi_T\) almost surely. Nonnegativity and Fatou's lemma give \(\mathbb E\Phi_T\le C_\rho\mathbb ET\), while monotone convergence applies only to \(T\wedge n\). This is the contradicted bound. No pathwise monotonicity of \(\Phi\) is assumed. A successful modification must change the claimed generality, the reward, or its bound.

### 19.6. A finite-mean target with divergent weighted sum: proof of Theorem N2

Keep the one fixed infinite source (N4). The same finite-prefix probes and
the same category-0 completion work on this source: every background event
outside a probe's finite prefix is ignored but charged. The conversion
factor is now the single constant \(Q_\infty\). Hence for every integer
\(n\ge1\) there is a genuine acquisition algorithm \(A_n\), with
ordinary expected query count \(C_n<\infty\), whose output satisfies

\[
 R_n:=\mathbb E\lambda_{J_n}\ge 2^{2n} C_n.
\tag{N29}
\]

Each \(C_n\ge2\), because the algorithm observes two new occurrences in
its final completion step. In fact its expected cost is explicitly
\(Q_\infty(c_n+2)\), using (N24) for the probe mean.

Privately choose algorithm n with probability

\[
 a_n=2^{-n}/C_n\quad(n\ge1).
\tag{N30}
\]

Since \(\sum_{n\ge1}a_n\le1/2\), put the remaining mass \(a_0\) on
the elementary algorithm that waits for two occurrences of category 0.
This choice can be implemented directly: first draw n with probability
\(2^{-n}\), then use \(A_n\) with private probability \(1/C_n\);
otherwise use the category-0 algorithm. The cost \(C_n\) is known from
the finite recursive construction. This procedure has exactly the
probabilities (N30) and requires no inversion of an unspecified infinite
cumulative distribution.
Let its finite expected cost be \(C_0=2/\pi_0\). The mixture is almost
surely terminating and has

\[
 \mathbb ET=a_0C_0+\sum_{n\ge1}a_nC_n
 =a_0C_0+\sum_{n\ge1}2^{-n}<\infty.
\tag{N31}
\]

Every selected algorithm outputs a completed category. Define the target
law \(\eta\) to be the output law of this fixed mixture. Tonelli gives

\[
 \sum_j\eta_j\lambda_j
 =\mathbb E\lambda_J
 \ge\sum_{n\ge1}a_nR_n
 \ge\sum_{n\ge1}2^n=\infty.
\tag{N32}
\]

This proves Theorem N2. The target is fixed by an explicit countable mixture
of algorithms with known source-dependent instructions; it need not have a
short closed-form mass function.

The divergence is not due to an infinite-cost component, an unobserved
output, or a change of source between components. All components have finite
mean on the same infinite geometric source and output actually observed
pairs. The finite-support component laws are allowed to overlap.

### 19.7. Compatibility with the natural-target obstruction

Here is a useful necessary condition valid for any countably infinite
singleton source, with no geometric assumption.

**Lemma N4.** If an acquisition algorithm with target \(\eta\) has finite
ordinary mean query count, then

\[
 \eta_j/\pi_j\longrightarrow0.
\tag{N33}
\]

Let \(N_j(t)\) now denote the number of discrete observations of category j
among the first t queries. Predictability of querying and the iid next mark
give, by nonnegative summation,

\[
 \begin{aligned}
 \eta_j
 &\le\Pr(N_j(T)\ge2)\\
 &\le\mathbb E\sum_{t=1}^{T}
       \mathbf1_{\{A_t=j,\ N_j(t-1)\ge1\}}\\
 &=\pi_j\mathbb E\sum_{t=1}^{T}
       \mathbf1_{\{N_j(t-1)\ge1\}}.
 \end{aligned}
\tag{N34}
\]

On each almost surely finite stopped path, only finitely many categories
appear. The final sum in (N34), as a function of j, is therefore eventually
zero. It is bounded by T. Dominated convergence under \(\mathbb ET<\infty\)
proves (N33).

For the natural target \(\eta=\pi\), the ratios in (N33) equal 1, so
finite mean remains impossible. For the target of Theorem N2, the ratios
instead belong to \(c_0\setminus\ell^1\): they tend to zero but their sum
diverges. This is a concrete distinction between the old natural-weight
obstruction and the invalid proposed no-S summability equivalence.

Lemma N4 is a necessary condition, not a sufficient condition. No complete
analytic classification of finite-mean targets for arbitrary singleton
profiles is established here.

### 19.8. A correct general finite structure: the occupation linear program

The scalar weighted sum is not an unrestricted equivalent of cost. For a
finite singleton profile, an exact replacement is the finite occupation
linear program. This section records the structure explicitly; it does not
claim that occupation formulations themselves are new.

Let states be \(s\in\{0,1,2\}^M\), recording each category count capped
at two. Write \(P(s,s')\) for the one-query transition matrix under the
known source. Let \(x_s\ge0\) be expected numbers of queries initiated in
state s, and \(z_{s,j}\ge0\) be terminal probability masses, with
\(z_{s,j}=0\) unless \(s_j=2\). Then

\[
 \begin{array}{ll}
 \text{minimize}&\displaystyle\sum_sx_s,\\[2mm]
 \text{subject to}&
 \displaystyle x_s+\sum_jz_{s,j}
 =\mathbf1_{\{s=0\}}+\sum_rx_rP(r,s),\quad\text{for every }s,\\[2mm]
 &\displaystyle\sum_sz_{s,j}=\eta_j,\quad\text{for every }j.
 \end{array}
\tag{N35}
\]

Its optimum equals \(V_2(\pi,1;\eta)\). An algorithm's expected
occupation counts satisfy these equations by flow conservation. Conversely
a finite feasible flow defines a randomized stationary decision rule: at s,
query with probability \(x_s/(x_s+\sum_jz_{s,j})\) and output j with
probability \(z_{s,j}/(x_s+\sum_jz_{s,j})\). Unreachable zero-mass states
can be assigned any valid fallback. The actual transient occupations are
bounded by the supplied feasible occupations, by iterating the transition
equation from the initial state. Consequently the induced rule terminates
almost surely with finite cost. Its terminal masses are coordinatewise at
most the supplied masses, and both total to one, so they coincide. Its cost
is at most the feasible objective. This proves equality of the optima.

The corresponding finite LP dual is

\[
 \begin{array}{ll}
 \text{maximize}&\displaystyle\sum_ja_j\eta_j-f(0),\\[2mm]
 \text{subject to}&
 \displaystyle\sum_{s'}P(s,s')f(s')-f(s)\le1,\quad\text{for every }s,\\[2mm]
 &f(s)\ge a_j\quad\text{whenever }s_j=2.
 \end{array}
\tag{N36}
\]

All variables \(a_j,f(s)\) in the dual are real. Finite linear-programming
duality applies: the primal is feasible with finite value by private block
selection, and a bounded-cost sublevel set is compact. Equation (N36)
explains exactly what a uniform potential proof would need. Taking terminal
rewards proportional to \(1/\pi_j\), with zero initial cost and a common
drift bound, is not possible uniformly under geometric separation alone.
The state-dependent continuation and terminal selection represented in
(N35) are precisely what the amplification construction exploits.

The valid broad conclusions therefore are:

- \(\sum_j\eta_j/\pi_j<\infty\) remains sufficient by private category
  selection and waiting for two hits.
- Finite mean requires \(\eta_j/\pi_j\to0\) for singleton categories.
- Summability is not necessary, even for a fixed geometric source.
- The exact finite frontier remains described by (N35), while a simpler
  analytic criterion between these necessary and sufficient conditions is
  not proved in this note.


## 20. The partial frontier on separated source scales

### 20.1. Model, source assumptions, and inherited constants

Fix an integer \(d\ge2\). The finite or countable category alphabet is
partitioned into finite nonempty blocks \(B_j\), ordered by
\(j=0,1,\ldots\). Write \(m_j=|B_j|\). The known source block masses
are \(\pi_j>0\), \(\sum_j\pi_j=1\), and source categories are uniform
within each block: \(q_a=\pi_j/m_j\) for \(a\in B_j\). The known target
law is also uniform within each block, with arbitrary block masses
\(\eta_j\ge0\), \(\sum_j\eta_j=1\), so \(w_a=\eta_j/m_j\).

Every query observes one original iid source category; in the statistical
problem it also observes a Bernoulli response of unknown conditional mean
\(p_a\). All original queries, including observations from unwanted blocks,
are charged. There is no oracle for choosing the next block. Private
randomness is parameter-independent. All stopping times below may be zero;
a dummy outcome can therefore terminate without making a query.

Use the source-class hypotheses of Section 15:
\[
\alpha_d=1-1/d,\qquad
\lambda_j=\frac{m_j^{\alpha_d}}{\pi_j},\qquad
\beta_d=\frac{(d-1)^2}{d},\qquad
\lambda_{j+1}\ge\rho\lambda_j\ (\rho>1),\qquad
S_d=\sum_jm_j^{-\beta_d}<\infty.
\tag{F1}
\]
For finitely many blocks, use their finite sum \(S_d\). A uniform comparison
over a family of finite problems requires a common lower bound \(\rho>1\)
and a common upper bound on \(S_d\). Neither condition is being removed.

Set \(A_d=d2^{d-1}\) and take the already proved constants
\[
C=C_{d,\rho,S_d}
=\frac{1+(d-1)A_d}{1-\rho^{-\alpha_d}}
 +A_d\sum_{r=2}^{d-1}\frac1{1-\rho^{-(r-1)/d}}
 +A_dS_d,
\qquad
B_d=\left(1-e^{-e^{-1}/d!}\right)^{-1}.
\tag{F2}
\]
The sum over \(r\) is empty when \(d=2\). The progress theorem supplies a
nonnegative nondecreasing process \(F_t\), starting at zero, with two
properties:

1. If some category in block \(j\) has been observed \(d\) times by time
   \(t\), then \(F_t\ge\lambda_j\).
2. For every almost surely finite stopping time \(T\), even one using
   responses and private randomness,
   \[
   \mathbb EF_T\le C\mathbb ET.
   \tag{F3}
   \]

These are the stopped drift conclusions (G14)--(G15) of Section 15.
They use only a first moment; extended nonnegative expectations are allowed.
The classical birthday bound used in the upper construction is
\(H_{m,d}\le B_dm^{1-1/d}\), where \(H_{m,d}\) is the mean number of
uniform draws to the first \(d\)-fold repeat.

### 20.2. Definitions of the three frontiers

For \(0\le\delta<1\), define the trimmed spectral cost by
\[
\mathcal L_\eta(\delta)
=\inf\left\{\sum_j u_j\lambda_j:
       0\le u_j\le\eta_j,\quad \sum_j u_j\ge1-\delta\right\}.
\tag{F4}
\]
At \(\delta=0\), this definition gives the extended sum
\(\mathcal L_\eta(0)=\sum_j\eta_j\lambda_j\), possibly infinite.
For every \(\delta\ge1\), set \(\mathcal L_\eta(\delta)=0\).
No negative \(\delta\) is used.

Let \(V_d^{\rm part}(\delta)\) be the minimum expected number of original
queries, or its infimum if not attained, over category-only rules that stop
almost surely and return either a category or a dummy symbol. Whenever they
return a category, it must have been observed at least \(d\) times. If
\(r_a\) is its unconditional output probability, require
\[
0\le r_a\le w_a,
\qquad \sum_a r_a\ge1-\delta.
\tag{F5}
\]
For \(\delta\ge1\), immediate dummy output is allowed and has zero cost.
Rules may depend on the full category history and private randomness; a
partial rule is not required to have uniform selected marginals inside a block.

In the statistical problem define
\[
\theta_\eta(p)=\sum_j\frac{\eta_j}{m_j}
                         \sum_{a\in B_j}p_a^d.
\tag{F6}
\]
Fix one output interval \(I=[L,U]\) that contains \([0,1]\), with finite
width \(W=U-L\ge1\). This interval is fixed as \(\varepsilon\) varies.
Let \(M_{d,\varepsilon}^{I}\) be the infimum of
\(\sup_p\mathbb E_pT\) over all estimators which stop almost surely at
every \(p\in[0,1]^{\mathcal A}\), have output \(Z\in I\), and satisfy
\[
\left|\mathbb E_p Z-\theta_\eta(p)\right|\le\varepsilon
\quad\hbox{for every }p.
\tag{F7}
\]
The quantity \(\varepsilon\ge0\) is the original absolute bias in target
units. It is not divided by the output width. For \(I=[0,1]\), \(W=1\).

### 20.3. Theorem F1

**Theorem F1 (trimmed spectral resource frontier).** Under (F1), the following
statements hold for every target block distribution \(\eta\).

**(a) Partial acquisition.** For every \(\delta\ge0\),
\[
\frac{\mathcal L_\eta(\delta)}{C}
\le V_d^{\rm part}(\delta)
\le B_d\mathcal L_\eta(\delta).
\tag{F8}
\]
The statement includes \(\delta=0\) and divergent extended sums.

**(b) Explicit scalar formula.** For \(0<\delta<1\), let \(k\) be the first
index for which \(\sum_{j\le k}\eta_j\ge1-\delta\). Then \(k\) is finite
and
\[
\mathcal L_\eta(\delta)
=\sum_{j\lt k}\eta_j\lambda_j
 +\left(1-\delta-\sum_{j\lt k}\eta_j\right)\lambda_k.
\tag{F9}
\]
Thus this acquisition frontier is evaluated by a prefix and at most one
fractionally retained block.

**(c) Approximate statistical estimation.** Let
\(\gamma_d=2^{2-2d}\) be the inherited degree-\(d\) moment gap. For every
\(\varepsilon\ge0\),
\[
\boxed{
\frac{\gamma_d}{WC}
   \mathcal L_\eta\!\left(\frac{2\varepsilon}{\gamma_d}\right)
\le M_{d,\varepsilon}^{I}
\le B_d\mathcal L_\eta(\varepsilon).
}
\tag{F10}
\]
The lower bound is nontrivial when its trimmed cost is positive; it is
automatically zero when \(2\varepsilon/\gamma_d\ge1\). The upper construction
has output in \([0,1]\subseteq I\). The two trimming budgets in (F10) differ:
this is a rigorous resource sandwich, not a uniform same-tolerance
multiplicative equivalence for arbitrary target distributions.

The lower bound in (F10) holds already for the mean under one common product
reference prior. For \(d=2\), that prior is the fixed vector \(p_a=1/2\)
for every category. For \(d>2\), it is generally nondegenerate; no fixed-input
infinite-mean claim is inferred from a divergent prior mean alone.

### 20.4. Proof of the partial-acquisition bounds

Take an admissible partial rule and collect its output probabilities into
block masses \(u_j=\sum_{a\in B_j}r_a\). They satisfy
\(u_j\le\eta_j\) and \(\sum_j u_j\ge1-\delta\). If the rule returns
a non-dummy category in block \(J\), that block is completed; hence
\[
\lambda_J\mathbf1_{\{J\ne\mathrm{dummy}\}}\le F_T.
\]
Taking expectations, using nonnegative summation and (F3), yields
\[
\mathcal L_\eta(\delta)
\le\sum_j u_j\lambda_j
\le\mathbb EF_T\le C\mathbb ET.
\tag{F11}
\]
This holds without assuming uniform selected marginals inside a block.

Conversely, given any feasible \(u\) in (F4), choose a block privately with
subprobabilities \(u_j\) and select dummy immediately with the remaining
probability. For a selected block, retain its categories from the ordinary
source stream until the first \(d\)-fold repeat, then output that category.
The winner is uniform within the block by permutation symmetry. Its category
output probabilities are \(u_j/m_j\le\eta_j/m_j=w_a\), and the dummy mass
is at most \(\delta\). Conditional mean cost is \(H_{m_j,d}/\pi_j\), so
the total mean is at most
\[
\sum_j u_j H_{m_j,d}/\pi_j
\le B_d\sum_j u_j\lambda_j.
\tag{F12}
\]
Each privately selected finite block terminates almost surely, even when
averaging the costs gives infinity. Taking the infimum over \(u\) proves
(F8). For \(\delta\ge1\), immediate dummy output proves both sides are zero.

### 20.5. Proof of the threshold formula

Write \(s=1-\delta\in(0,1)\). Since the target masses sum to one, a finite
prefix has mass at least \(s\), so the first index \(k\) in (F9) exists.
The displayed allocation retains every \(\eta_j\) for \(j\lt k\), then retains
exactly \(s-\sum_{j\lt k}\eta_j\) from block \(k\), and retains no later mass.
It is feasible.

For any other feasible \(u\) with finite weighted cost, nonnegativity and the
increasing costs imply
\[
\begin{aligned}
\sum_j\lambda_j u_j
&\ge\sum_{j\lt k}\lambda_j u_j
       +\lambda_k\sum_{j\ge k}u_j\\
&\ge\lambda_k s
       +\sum_{j\lt k}(\lambda_j-\lambda_k)u_j\\
&\ge\lambda_k s
       +\sum_{j\lt k}(\lambda_j-\lambda_k)\eta_j.
\end{aligned}
\tag{F13}
\]
The final inequality uses \(u_j\le\eta_j\) and nonpositive coefficients.
The resulting value is exactly (F9). Infinite-cost allocations cannot improve
it. Zero target masses and equality at the prefix boundary cause no problem.
For \(\delta=0\), the bounds \(u_j\le\eta_j\) and the total-mass constraint
force \(u_j=\eta_j\) for every \(j\), proving the extended-sum convention.

### 20.6. Finite random-set selection with a deficit

We record precisely the form needed for the lower bound.

**Lemma F2 (finite deficient selection).** Let \(D\) be a random subset of
a finite index set \(I_N\). Let nonnegative target capacities \(t_j\) satisfy
\(\sum_{j\in I_N}t_j\le1\), and let \(b\ge0\). If
\[
\Pr(D\cap A\ne\varnothing)\ge\sum_{j\in A}t_j-b
\quad\hbox{for every }A\subseteq I_N,
\tag{F14}
\]
then an additional randomized selection, choosing an element of \(D\) or
declaring failure, has unconditional selected probabilities \(r_j\le t_j\)
and total selected mass
\[
\sum_jr_j\ge\left(\sum_jt_j-b\right)_+.
\tag{F15}
\]

**Proof.** Put \(p_E=\Pr(D=E)\). Form a finite network: source-to-subset
edge capacities are \(p_E\), subset-to-element edges have infinite capacity
when \(j\in E\), and element-to-sink capacities are \(t_j\). For a cut with
element set \(A\) on the sink side, every subset vertex intersecting \(A\)
must also be on the sink side to avoid an infinite edge. All other subset
vertices may be placed on the source side. Thus the minimum cut compatible
with \(A\) has exact capacity
\[
\sum_{j\in I_N\setminus A}t_j+\Pr(D\cap A\ne\varnothing).
\tag{F16}
\]
By (F14), every cut has capacity at least \(\sum_jt_j-b\), and of course
at least zero. Finite max-flow/min-cut gives a flow of mass at least the right
side of (F15). Let \(z_{E,j}\) denote its flow from subset \(E\) to element
\(j\). Conditional on \(D=E\) with \(p_E>0\), choose \(j\) with probability
\(z_{E,j}/p_E\) and choose failure with the unused probability. The selected
probabilities are the element-to-sink flows, bounded by \(t_j\). Subsets
of probability zero need no conditional rule. This proves the lemma. \(\square\)

This is the deficient version of the inherited finite Hall--Artstein flow
argument. It does not require independence among completion events, and the
same deficit \(b\) applies once to each cut; it is not multiplied by
\(|A|\). No countable selection theorem is used below.

### 20.7. Statistical comparison and the bias units

Use the inherited probability measures \(\nu_-,\nu_+\) on \([0,1]\),
matching moments of degrees \(0,\ldots,d-1\) and satisfying
\[
\int p^d\,d\nu_+(p)-\int p^d\,d\nu_-(p)=\gamma_d.
\tag{F17}
\]
In one common reference experiment, all latent conditional parameters are
independently drawn with law \(\nu_-\). The conditional iid pair stream and
the estimator are then run. For countable categories this product prior is
well-defined; the priors used in the inherited construction have finite support.
The estimator stops almost surely under the reference, since it does so for
each fixed parameter vector. Boundedness of target and output justifies
averaging their means, while Tonelli gives
\(\mathbb E_-T\le\sup_p\mathbb E_pT\) with extended values.

Let \(I_N=\{0,\ldots,N-1\}\), or the entire block set in the finite case,
and let \(D_N\subseteq I_N\) be the set of blocks containing a category
observed at least \(d\) times by the reference stopping time. For any
\(A\subseteq I_N\), change the latent priors to \(\nu_+\) on every category
in the blocks of \(A\), leaving the other priors unchanged. Only finitely
many categories are changed. The mean of the target increases by
\(\gamma_d\eta(A)\), where \(\eta(A)=\sum_{j\in A}\eta_j\).

Uniform bias at most \(\varepsilon\) in the original target units therefore
gives
\[
\mathbb E_+Z-\mathbb E_-Z
\ge\gamma_d\eta(A)-2\varepsilon.
\tag{F18}
\]
For each changed category, the first \(d-1\) response bits have the same joint
law under the two priors, since each word probability is a polynomial of
degree at most \(d-1\) in its latent Bernoulli parameter. Couple these words,
the source categories, all unchanged labels, and the private seed identically.
The two stopped runs agree unless a changed block has completed a category
by the reference stopping time. The output difference is at most \(W\), so
\[
W\Pr_-(D_N\cap A\ne\varnothing)
\ge\gamma_d\eta(A)-2\varepsilon.
\tag{F19}
\]
Every subset inequality uses the same reference distribution and the same
random set \(D_N\); alternatives may vary with \(A\), as in the inherited
comparison proof.

Apply Lemma F2 with
\[
c=\frac{\gamma_d}{W},\qquad
t_j=c\eta_j,\qquad b=\frac{2\varepsilon}{W}.
\tag{F20}
\]
The capacity sum is at most \(c\le1\), because \(W\ge1\). The selected
submarginals \(r_j\le c\eta_j\) have total mass at least
\(c(\eta(I_N)-2\varepsilon/\gamma_d)_+\). Hence \(u_j=r_j/c\) satisfy
\[
0\le u_j\le\eta_j,\qquad
\sum_{j\lt N}u_j\ge
\left(\eta(I_N)-\frac{2\varepsilon}{\gamma_d}\right)_+.
\tag{F21}
\]
This calculation explains why the output width occurs in the prefactor of
(F10) but **cancels from its trimming argument**: \(b/c=2\varepsilon/\gamma_d\).
Using \(2\varepsilon/(W\gamma_d)\) or \(2W\varepsilon/\gamma_d\) as that
argument would mix incompatible bias units.

The selection is only a mathematical certificate on finitely many completed
blocks. We do not claim that it creates uniform category marginals within a
selected block, nor do we need such a claim for this lower bound. On any
successful selected path its reward \(\lambda_j\) is at most \(F_T\).
Consequently, defining the finite-prefix cost
\[
\mathcal L_{\eta,N}(\delta)=
\inf\left\{\sum_{j\lt N}\lambda_j u_j:
0\le u_j\le\eta_j,\quad
\sum_{j\lt N}u_j\ge(\eta(I_N)-\delta)_+\right\},
\tag{F22}
\]
we obtain, for each finite \(N\),
\[
C\mathbb E_-T\ge\mathbb E_-F_T
\ge\sum_{j\lt N}\lambda_jr_j
\ge\frac{\gamma_d}{W}
       \mathcal L_{\eta,N}(2\varepsilon/\gamma_d).
\tag{F23}
\]

### 20.8. The countable-prefix limit, including the endpoints

Write \(a_N=\eta(I_N)\uparrow1\). Because the \(\lambda_j\) increase,
the cheapest way to retain any mass \(s\le a_N\) from the full target law
can be supported in the first \(N\) blocks: filling cheaper coordinates first
never increases cost. Let \(G(s)\) denote this minimum cost to retain mass
\(s\). The same threshold proof as (F13) gives
\[
\mathcal L_{\eta,N}(\delta)=G((a_N-\delta)_+).
\tag{F24}
\]

For \(0<\delta<1\), the limiting mass \(1-\delta\) is strictly less than
one. There is a finite prefix with mass strictly greater than this number.
In a neighborhood of \(1-\delta\), the function \(G\) is therefore a
continuous piecewise-linear function determined by that finite prefix.
Since \((a_N-\delta)_+\uparrow1-\delta\),
\[
\mathcal L_{\eta,N}(\delta)\uparrow
\mathcal L_\eta(\delta).
\tag{F25}
\]
This also covers a limiting mass exactly at a prefix boundary: the adjacent
linear pieces meet continuously.

For \(\delta=0\), every finite-prefix capacity must be fully retained, so
\[
\mathcal L_{\eta,N}(0)=\sum_{j\lt N}\eta_j\lambda_j
\uparrow\sum_j\eta_j\lambda_j=\mathcal L_\eta(0)
\tag{F26}
\]
by monotone convergence, including divergence. For \(\delta\ge1\), every
prefix constraint is zero and all costs are zero. Thus the limit needed in
(F23) is valid for every nonnegative trimming argument. Only finite Hall
networks were used at each stage.

Taking \(N\to\infty\) in (F23), then using
\(\sup_p\mathbb E_pT\ge\mathbb E_-T\) and taking the infimum over
estimators, proves the lower half of (F10). If the reference mean is infinite,
the bound is automatic. No optional-stopping uniform-integrability assertion
or finite second moment is used in this passage.

### 20.9. Statistical upper bound

Apply any partial category-only rule with deficit at most \(\varepsilon\).
On a non-dummy output, return the product of the first \(d\) real responses
of its selected category; on dummy return zero. The rule ignores real labels
when making category selections and stopping decisions, so conditional on
its category history the product has mean \(p_a^d\). Its mean is therefore
\(\sum_a r_a p_a^d\), with \(r_a\le w_a\). It follows that
\[
0\le\theta_\eta(p)-\mathbb E_p Z
  =\sum_a(w_a-r_a)p_a^d
\le\sum_a(w_a-r_a)\le\varepsilon.
\tag{F27}
\]
All sums are nonnegative; the argument works on countable support. The runtime
law is independent of \(p\), and the output is in \([0,1]\subseteq I\).
Combining this construction with the explicit partial rule proving (F8)
gives \(M_{d,\varepsilon}^{I}\le B_d\mathcal L_\eta(\varepsilon)\).
When \(\varepsilon\ge1\), immediate zero output has zero cost and bias at
most one. This completes the proof of Theorem F1. \(\square\)

### 20.10. Scope of the partial-frontier result

The new progress potential is used only through its stopped bound and terminal
domination. The finite Hall selection and moment-matching comparison are
inherited mechanisms, and the threshold minimization is elementary. Their
combination supplies a directly computable partial-resource frontier for the
stated separated source class and preserves the original absolute-bias units.

At zero bias it gives a sharper constant than summing individual completed
blocks. At positive bias it retains the constant change in trimming tolerance;
it does not solve same-tolerance multiplicative comparability for arbitrary
\(\eta\), nor does it remove the source assumptions in (F1). The critical
families' matching same-tolerance rates remain the separate conclusions already
proved in Section 15.

## 21. References and inspected prior scope


1. Z. Artstein. *Distributions of random sets and random selections*. Israel Journal of Mathematics 46, 313–324 (1983). DOI: [https://doi.org/10.1007/BF02762891](https://doi.org/10.1007/BF02762891). The finite selection condition is used with a complete max-flow proof in Section 3.
2. E. Altman. *Constrained Markov Decision Processes*. Chapman & Hall/CRC (1999), especially the total-cost occupation-measure and linear-programming treatment in Chapters 8–9. These control methods are background.
3. K. Jiang, M. Austern, E. Dobriban, J. M. Klusowski. *Statistical attribute alignment for black-box generative AI via output post-processing*. arXiv:2609.31607v1 (25 September 2026). [https://arxiv.org/html/2609.31607v1](https://arxiv.org/html/2609.31607v1). Inspected prescribed joint-output laws, count feasibility, and Appendix A.2. Its product-target rejection optimum must not be applied to our diagonal joint target without justification.
4. J. Taylor. *Dice enterprises and polynomial approximation: uniform query tails*. arXiv:2610.38964v1 (28 October 2026). Author full-text mirror: [https://hub.valency.io/works/W_wxbzmzfd](https://hub.valency.io/works/W_wxbzmzfd). Bernstein lifting and arbitrary-order compression are prior ingredients; the auxiliary moment criterion is their attributed consequence.
5. R. Niazadeh, R. Paes Leme, J. Schneider. *Combinatorial Bernoulli factories: matchings, flows, and other polytopes*. Proceedings of the 53rd Annual ACM SIGACT Symposium on Theory of Computing (STOC 2021), 833–846. DOI: [https://doi.org/10.1145/3406325.3451072](https://doi.org/10.1145/3406325.3451072). Official conference entry: [https://acm-stoc.org/stoc2021/toc.html](https://acm-stoc.org/stoc2021/toc.html). Its exact simulation/rounding model and structural results provide the formal conference comparison. Results added to the later expanded version are not backdated to the conference paper.

The scoring references [B1] and [B2] below are inspected separately. Their existing statistical constructions and modeling aims are distinguished from the sequential cost results in Section 8.


**[B1]** C. A. T. Ferro and T. E. Fricker, *A bias-corrected decomposition of the Brier score*, Quarterly Journal of the Royal Meteorological Society (2012), DOI [https://doi.org/10.1002/qj.1924](https://doi.org/10.1002/qj.1924). Author accepted full text: [https://empslocal.ex.ac.uk/people/staff/ferro/Publications/ferro-fricker2012copyright.pdf](https://empslocal.ex.ac.uk/people/staff/ferro/Publications/ferro-fricker2012copyright.pdf). Inspected the iid model, population reliability/resolution definitions, bias correction, and appendix impossibility argument. The existing impossibility concerns its fixed-sample model; it is not a prior proof of Theorem 12's known-law, arbitrary sequential, fixed-reference infinite-mean statement.

**[B2]** Philip Boeken, Onno Zoeter, Joris M. Mooij, *Conditional Forecasts and Proper Scoring Rules for Reliable and Accurate Performative Predictions*, NeurIPS 2025, main conference track. Official proceedings PDF: [https://proceedings.neurips.cc/paper_files/paper/2025/file/17da6ad7f0821c9b62a9116ff9c1cf1b-Paper-Conference.pdf](https://proceedings.neurips.cc/paper_files/paper/2025/file/17da6ad7f0821c9b62a9116ff9c1cf1b-Paper-Conference.pdf). Inspected introduction and §5, Definition 7, Theorem 5, Corollary 1, Lemma 1 and its appendix proof. The checked result states the use of unbiased divergence estimates for proper evaluation and explicitly imposes repeated observations in each group for its displayed estimator. No claim here is made about the correctness or applicability of uninspected parts of that paper.

The acquisition-control and random-selection precedents are [1]–[3] above. The paired-product construction, Brier decomposition and signed-output obstruction are background. The contribution claimed here is the all-algorithm cost reduction and its newly proved structural consequences.


**[6]** Y. Wu and P. Yang. *Minimax rates of entropy estimation on large alphabets via best polynomial approximation*. IEEE Transactions on Information Theory 62(6), 3702–3720 (2016). DOI: [https://doi.org/10.1109/TIT.2016.2548468](https://doi.org/10.1109/TIT.2016.2548468). Author full text: [https://arxiv.org/html/1407.0381v3](https://arxiv.org/html/1407.0381v3), especially Appendix E. The moment-matching/uniform-approximation duality is existing theory. The paper studies fixed-sample approximate risk, not our bounded exact sequential group-stream query objective.

**[7]** L. Mendo. *An asymptotically optimal Bernoulli factory for certain functions that can be expressed as power series*. Stochastic Processes and their Applications (2019). DOI: [https://doi.org/10.1016/j.spa.2018.11.017](https://doi.org/10.1016/j.spa.2018.11.017). Author full text: [https://arxiv.org/html/1612.08923v5](https://arxiv.org/html/1612.08923v5), especially Section 2 and Sections 7.2–7.3. Random power-series degree and coin products are existing scalar constructions. The new upper construction uses group collisions, and Theorem 17's matching lower bound concerns every group-stream label-adaptive estimator.


**[8]** R. Levi, D. Ron, R. Rubinfeld. *Testing Similar Means*. SIAM Journal on Discrete Mathematics 28(4), 1699–1724 (2014). DOI: [https://doi.org/10.1137/120903737](https://doi.org/10.1137/120903737). Author full text: [https://people.csail.mit.edu/ronitt/papers/similars.pdf](https://people.csail.mit.edu/ronitt/papers/similars.pdf). Inspected the passive sampling model, Section 4.1 moment-matching bounds, and Section 4.2 Lemma 9 on growing-order collisions. Its model and these tools are direct prior work. Its testing objective differs from the exact bounded sequential estimation objective here; Section 11.3 nevertheless shows how the classical route already supplies the required asymptotic lower-bound precision.

**[9]** Y. Wu and P. Yang. *Chebyshev polynomials, moment matching, and optimal estimation of the unseen*. The Annals of Statistics 47(2), 857–883 (2019). DOI: [https://doi.org/10.1214/17-AOS1665](https://doi.org/10.1214/17-AOS1665). Author full text: [https://arxiv.org/html/1504.01227v2](https://arxiv.org/html/1504.01227v2). Official issue metadata: [https://imstat.org/publications/aos/aos_47_2/aos_47_2.pdf](https://imstat.org/publications/aos/aos_47_2/aos_47_2.pdf). The fixed-sample minimax support-size result and its approximation/moment-matching techniques give a formal statistics-journal comparison; no improvement to that paper's statistical risk or computational guarantee is claimed here.


**[10]** L. Holst. *The general birthday problem*. Random Structures & Algorithms 6(2--3), 201--208 (1995). DOI: [https://doi.org/10.1002/rsa.3240060207](https://doi.org/10.1002/rsa.3240060207). The nonuniform birthday problem and Poisson/Gamma embedding are established background; the new stopped progress bound adds prescribed-marginal multiscale cost aggregation. The available publisher abstract and metadata were inspected; its full proofs were not independently read.

**[11]** M. Camarri. *Asymptotics for k-fold repeats in the birthday problem with unequal probabilities*. Random Structures & Algorithms 15, 176--195 (1999). Author institutional version: [https://statistics.berkeley.edu/sites/default/files/tech-reports/524.pdf](https://statistics.berkeley.edu/sites/default/files/tech-reports/524.pdf). The introduction, main statements and Poisson construction were inspected; the full paper was not independently audited.


**[12]** H. K. Jankowski and J. A. Wellner. *Estimation of a discrete monotone distribution*. Electronic Journal of Statistics 3, 1567--1605 (2009). DOI: [https://doi.org/10.1214/09-EJS526](https://doi.org/10.1214/09-EJS526). Author full text: [https://faculty.washington.edu/jonw/JAW-papers/jaw-jankowski-ejs.09.pdf](https://faculty.washington.edu/jonw/JAW-papers/jaw-jankowski-ejs.09.pdf). Equations (1.1)--(1.2) give the classical mixture of uniform prefixes used in Section 17; that identity is not claimed as a new construction.

**[13]** A. Doležalová and J. Vybíral. *On the volume of unit balls of finite-dimensional Lorentz spaces*. Journal of Approximation Theory 255, 105407 (2020). DOI: [https://doi.org/10.1016/j.jat.2020.105407](https://doi.org/10.1016/j.jat.2020.105407). Author full text: [https://arxiv.org/pdf/1906.04997](https://arxiv.org/pdf/1906.04997). The sequence-space definition in equation (2), at parameters p = d/(d-1) and q = 1, gives the sorted-weight expression used here. The norm itself is classical; the acquisition-cost theorem is a separate assertion.

**[14]** R. Arratia and S. DeSalvo. *On the random sampling of pairs, with pedestrian examples*. Advances in Applied Probability 47(1), 292--305 (2015). DOI: [https://doi.org/10.1239/aap/1427814592](https://doi.org/10.1239/aap/1427814592). This work distinguishes the color laws induced by memoryless pair sampling and first-repeat sampling; retaining earlier observations and the Poisson embedding are established ideas. The arbitrary-target all-policy cost law and the specific recursive geometric-source counterexample proved here require separate arguments.

**[15]** R. Arratia and S. DeSalvo. *Probabilistic divide-and-conquer: a new exact simulation method, with integer partitions as an example*. Combinatorics, Probability and Computing 25(3), 324--351 (2016). DOI: [https://doi.org/10.1017/S0963548315000358](https://doi.org/10.1017/S0963548315000358). Author version: [https://arxiv.org/abs/1110.3856v7](https://arxiv.org/abs/1110.3856v7). The inspected mix-and-match construction in Sections 4.1--4.3 reuses a stream to satisfy multiple conditional demands while preserving exactness. The general idea of reuse and recursive exact matching is attributed to this prior work; the source-specific impossibility of a uniform inverse-probability reward bound is proved separately in Section 19.
