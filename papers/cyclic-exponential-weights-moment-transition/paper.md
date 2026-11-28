# All-moment fixation and graph-dependent growth in sampled regularized learning

## Abstract

We prove that the time after which sampled exponential weights permanently plays one strict equilibrium in any finite strong coordination game has every positive moment. The result uses the original fixed positive gains and full-information sampling rule and answers the integrability question posed by D'Andrea, Gensbittel, and Renault. A self-contained all-power drift estimate, a return-time moment hierarchy, and a stopping-time retry construction handle the fact that permanent fixation itself is not a stopping time. We also study the contrasting weak-dominance graph process with conditional means \(f_i((WN)_i)\), where \(f_i(s)\sim a_i s^{-p_i}\). Contractive directed loop products yield a clipped maximum-neighbor exponent law and, off critical zero faces, exact finite, linear, and sublinear classes with computable amplitudes. This permits some locally summable responses and dependence among simultaneous increments. We realize the law by mixed regularizers and prove a functional crossover under vanishing strict payoff advantages, including its singular entrance and both endpoint asymptotics. Critical reciprocal two-population models instead have random amplitudes; an exact shared-Poisson embedding identifies the two-player law and its moment strip. Complete cyclic exponential-weights proofs retain fixed-instance infinite-moment waiting times, iterated-logarithm tails, and a three-player log-periodic refinement. The different moment conclusions reflect precise strategic hypotheses and stopping variables, not a change in the meaning of convergence.

## I. Questions, principal results, and comparison

### I.1. Permanent coordination and contrasting weak-dominance behavior

In a strong coordination game all players share a finite action set, every unanimous profile gives each player a strictly positive payoff, and all nonunanimous profiles give zero. Let \(T\) be the first stage after which the realized profile is forever one fixed unanimous profile. For \(n\ge2\) players with positive constant EW gains and interior initialization, Part S proves, for every \(r>0\),

\[
\mathbb E_p T^r\le K_r\left(1+Z(p)^{(n-1)r/n}\right),
\qquad Z(p)=\left(\max_k\prod_i p_i(k)\right)^{-1}.
\tag{I.0}
\]

The constant is uniform over initial profiles for a fixed game, gains, and moment order. The permanent strategy-accuracy time has the additional term \(K_r\log^r(1/\varepsilon)\). D'Andrea, Gensbittel, and Renault [DGR] already proved almost-sure permanent coordination and displayed a first-power drift for this potential. The new proof strengthens the drift to every positive power and converts the return estimates to a non-stopping final-fixation variable. It includes two players without assuming mutually exclusive coordinate updates. It does not claim an exponential moment or a bound uniform as positive payoffs vanish.

The weak-dominance models below have different strategic geometry. They permit exact growth and waiting-time laws which can be much slower than the strong coordination conclusion. We keep both classes explicit, so the negative waiting-time examples are not misread as counterexamples to (I.0).

### I.2. From a cycle obstruction to a network law

Consider a finite directed graph with nonnegative weights \(w_{ij}\). A player has actions \(G,B\), and the payoff advantage of \(G\) is

\[
u_i(G,a_{-i})-u_i(B,a_{-i})
=\sum_{j\ne i}w_{ij}\mathbf1\{a_j=B\}.
\tag{I.1}
\]

Full-information learning observes the opponents' realized actions and accumulates this advantage. With a separable regularizer, the probability of \(B\) is a decreasing function of the cumulative neighbor count. For exponential weights the response is logistic; for a power or fractional regularizer it has a power tail. The graph counting model also permits diagonal weights, although the opponent-only game interpretation of (I.1) requires \(w_{ii}=0\).

Three questions organize the paper. First, which parts of the graph and which response exponents decide whether a player continues to choose \(B\), and at what rate? Second, what replaces a deterministic growth amplitude at a critical feedback loop? Third, how does the non-strict model pass to a strictly dominant model when the payoff advantage tends to zero together with the observation scale? These questions involve the sampling law, not just the deterministic choice map.

For the graph theorem, write \(i\to j\) when \(w_{ij}>0\). The structural assumption is

\[
\prod_{i\text{ on }C}p_i<1
\quad\text{for every directed simple cycle }C.
\tag{I.2}
\]

It is equivalent to the existence of positive weights \(v_i\) and \(\kappa<1\) satisfying \(p_i v_j\le\kappa v_i\) on every edge. In particular, some individual \(p_i\) may exceed one. Under (I.2), the unique fixed point

\[
\beta_i=\max\left(0,1-p_i\max_{j:i\to j}\beta_j\right)
\tag{I.3}
\]

gives \(1+N_i(t)=t^{\beta_i+o(1)}\) almost surely. With \(b_i=\max_{j:i\to j}\beta_j\), the strict condition \(p_i b_i>1\) at every zero coordinate makes the classification exact: \(\beta_i=0\) means a finite terminal count; \(\beta_i=1\) means a positive linear rate determined by finite neighboring terminal counts; and \(0<\beta_i<1\) gives an exact power law. At positive coordinates, only neighbors attaining \(b_i\) contribute to the leading amplitude equation. A zero coordinate with \(p_i b_i=1\) is not classified as finite by this result.

The proof separates a relative counting martingale law, clipped exponent bounds, an anisotropic invariant rectangle, and an amplitude contraction. This separation is essential: convergence of logarithmic powers alone does not bound normalized amplitudes, and a uniform square-root fluctuation estimate would not suffice when some count powers are below one half.

### I.3. What the principal theorems say

| Result | Hypotheses | Exact conclusion and scope |
| --- | --- | --- |
| Theorem S, Part S | Any finite strong coordination game, \(n\ge2\), positive constant gains, interior initial probabilities, sampled full-information EW | Every positive moment of permanent realized-action fixation is finite, with initialization bound (I.0), and a logarithmic strategy-precision cost. This answers the original strong coordination integrability question. |
| Theorem WG, Part II | Finite weighted directed graph; every row nonzero; power responses; (I.2); all \(\beta_i>0\) | \(N_i(t)\sim z_i t^{\beta_i}\) and \(\pi_i(t)\sim\beta_i z_i t^{\beta_i-1}\) almost surely. The amplitudes are deterministic and uniquely computable. Simultaneous coordinates need not be independent. |
| Theorem P, Part III | Same graph condition; strict inequality \(p_i b_i>1\) at every zero coordinate | Finite, linear, and sublinear classes with exact amplitudes. Randomness enters through finite terminal counts and their induced linear boundary rates. |
| Theorem C, Part V | All \(0< p_i<1\); payoff margins \(d_iL^{b_i-1}\), \(d_i>0\) | Uniform convergence in probability on compact scaled time intervals to a unique singular-entrance integral equation, matching the zero-margin graph law at small scaled time and the strict law at large scaled time. |
| Theorem 2.1, Part VI | Arbitrary two finite populations with reciprocal response; conditional independence | Exact powers \(L_A/(L_A+L_B)\), \(L_B/(L_A+L_B)\), individual proportions, and full-support random amplitudes whose product is \(L_A+L_B\). |
| Theorem 3.1, Part VI | Two players; arbitrary responses in \((0,1)\) | Complete summability classification, preserving simultaneous double increments. Monotonicity is unnecessary. |
| Theorem 4.1 and Corollary 4.2, Part VI | Two reciprocal responses \(1/(a_i+b_i k)\), \(a_i>1,b_i>0\) | Shared-Poisson representation of the joint Gamma marginals, their dependence, and an exact exponential-moment strip for the logarithmic amplitude ratio. |
| Theorem U, Part X | Connected symmetric weighted graph; exact reciprocal responses; strictly positive edge-mass feasibility | \(N/\sqrt t\) converges almost surely. The amplitude is the unique deterministic scaling on a nonbipartite graph, and a finite point in a one-dimensional scaling family on a bipartite graph. Arbitrary simultaneous dependence is allowed. |
| Parts VII–IX | The stated odd-cycle logistic or polynomial-response hypotheses | Complete waiting-time results, exact long-odd-cycle iterated-logarithm orders, and the three-player periodic refinement. These are separate from the graph power-response hypotheses. |

Part IV spells out consequences for edge deletion, large count targets, and vanishing strategy precision. The inverse-design result in Part II constructs, on any fixed graph with no zero row or self-loop, regularizers and gains giving any prescribed count powers in \((1/2,1)\) and any positive amplitudes. It is a construction within this behavioral learning model, not an adversarial-regret or general minimax assertion.

Two examples show why neither parity alone nor coordinatewise summability is adequate for the graph class. On a three-cycle with \((p_1,p_2,p_3)=(6/5,9/10,9/10)\), all counts diverge with a deterministic power profile although the first response is summable. In a three-vertex bidirectional star with exponents \((1/2,1/4,3/4)\), one incoming observation is absent from all leading-amplitude equations despite having any fixed positive weight; deleting the other observation changes the power profile. At critical reciprocal response, a star with \(d\) leaves has leaf power \(d/(d+1)\) and center power \(1/(d+1)\), contrasting with the common \(1/2\) limit approached by homogeneous subcritical responses on a fixed graph. The order of parameter and time limits matters.

For homogeneous \(p\in(0,1)\), a strict payoff margin \(\delta\) has transition time \(\delta^{-(1+p)/p}\) and count scale \(\delta^{-1/p}\). Part V proves these scales through convergence of the entire scaled process and the entrance-law uniqueness argument. It does not transfer this formula to exponentially decaying EW responses.

### I.4. Relation to established work

D'Andrea, Gensbittel, and Renault [DGR] study sampled exponential weights with constant gains, characterize possible limits, and prove convergence for strong coordination games. Their non-strict equilibrium question motivates the cyclic construction. Their separate question about integrability of the final fixation time is answered by Theorem S in its original model. Its all-power extension and return-to-permanent-fixation argument are distinct from the already published potential and first-power drift. The fixed-neighborhood tails and strictly dominant power-response result are not used as substitutes for that question.

Boone and Mertikopoulos [BM23] characterize stable attracting product spans by closedness under better replies and provide rates under their assumptions. Our weak-dominance target need not satisfy that premise. Their continuous finite-boundary regularizer kernels also exclude the divergent power and logarithmic barriers used in some graph applications here; a steep derivative alone does not mean a divergent boundary value. The graph theorem supplies exact global trajectory laws for a distinct negative-feedback class. Theorem S concerns unconditioned moments of a final realized-action variable. Neither result contradicts their stability equivalence or extends it to all finite games. Cai et al. [CFF24] establish slow game-independent last-iterate duality-gap behavior for a broad non-forgetful OFTRL class. The payoff/strategy separation in Part VII prevents interpreting our sampled fixed-instance strategy tails as a general approximate-equilibrium complexity lower bound.

Negative reinforcement and contraction are established in urn theory. Kaur [K19] uses normalized color weights and a balanced replacement rule; Kaur and Sahasrabudhe [KS25] study directed interacting urns with affine sampling of proportions and linear total-mass growth. Aletti et al. [ACGN26] use synchronous reinforced Bernoulli counts with an affine numerator divided by time, obtaining Perron growth and random amplitude. Network-dependent discovery powers also appear in Iacopini et al. [IDULL20]. Our model instead uses a decreasing function of an unnormalized weighted count. Its new identification is the maximum-neighbor exponent equation and dominant-neighbor amplitude law, with exact stochastic phase and perturbation conclusions under the stated hypotheses. Neither the use of a contraction nor the broad theme of graph-dependent powers is claimed as new.

The two-player embedding is an application of classical exponential-clock ideas associated with Rubin and Davis [D90]. Poisson immigration with Yule families is classical [JT87, DJT24], and shared-Poisson constructions of correlated Gamma laws are also established [IZ09, B09]. The contribution of Part VI is the exact reduction of the synchronous three-jump chain, its retained common double-increment clock, and the resulting identification of its learning amplitudes and moment thresholds. In particular the Gamma marginals are dependent. An independent-Gamma ratio formula does not follow from those marginals; the amplitude law is specified by the proved joint transform.

The 2026 preprint of Dahiya, Kaur, and Sahasrabudhe [DKS26] is a relevant current comparison on agent sampling and connection reinforcement. Only its abstract was accessible for this study; no theorem-level nonoverlap is asserted. Bondesson [B09] was also available only at abstract level. The comparisons use the displayed transition rules and the accessible theorems; they do not certify global priority.

For the critical graph result, deterministic diagonal scaling and its bipartite freedom are classical [Br74]. Benaïm, Benjamini, Chen, and Lima [BBCL15], Chen and Lucas [CL14], and Lima [L16] also establish graph-dependent deterministic limits and convergence to a point in a limiting interval for graph Pólya urns. Their process adds one ball on every edge per step, choosing an endpoint with probability proportional to its own count; total mass grows linearly. Part X instead treats vertex Bernoulli increments whose mean is the reciprocal of a weighted sum of neighbor counts. Its positive square-root amplitudes satisfy a different scaling equation. The distinction between bipartite and nonbipartite limits, and the idea of convergence along a family of equilibria, are therefore not claimed as new themes. The result identifies those limits for this precise inverse-count stochastic process, with its feasibility hypothesis and without a within-stage independence requirement.

Alves, Barros, and Lima [ABL25] extend the graph urn to hypergraphs and formulate the neutral equilibrium directions through the incidence kernel. Their Remark 4.2 also repairs a gap in the transverse-contraction step of [L16]: concavity alone does not rule out extra zero eigenvalues. These are relevant prior results, not open gaps claimed here. Part X computes its own Hessian on the orthogonal complement of the incidence kernel, proves compactness of the projected trajectory, and establishes strict positive definiteness on that compact set. It therefore does not rely on the disputed concavity inference. The hypergraph urn still adds one ball per hyperedge per step with endpoint probabilities proportional to current own counts, so its linear mass clock and sampling rule differ from the reciprocal-neighbor Bernoulli process treated here.

### I.5. Reading conventions and limitations

The manuscript includes complete proofs for both the graph additions and the cyclic results. Each Roman-numbered part is a self-contained local numbering namespace: for example, “Part VI, Theorem 2.1” and “Part VII, equation (2.1)” are different references. Parts VII–IX retain their local hypotheses; no result is extended merely by its placement in this manuscript. All internal uses of a preceding cyclic manuscript in Parts VIII–IX refer to Part VII and, for the iterated-logarithm refinement, Part VIII.

The directed-graph classification is restricted to contractive loop products and excludes critical zero faces from its exact-amplitude conclusion. Part X supplies a separate critical theorem on symmetric supports inside the strict positive-scaling region; it does not classify all graphs at cycle product one. General even-cycle localization for length at least four, arbitrary noncontractive directed graph phases, original EW growing-target asymptotics, and uniform finite-time rates in dimension remain outside the proved statements. The crossover theorem has all margins positive and all \(p_i<1\). No theorem here permits exchanging almost-sure limits with expectations without the stated integrability argument.

---

# S. All positive moments of permanent coordination

## S1. Model, stopping variables, and result

There are \(n\ge2\) players and a common finite set \(\{1,\ldots,m\}\) of actions, \(m\ge2\). The payoff of player \(i\) is \(u_i(k)>0\) at the unanimous profile \(k^n=(k,\ldots,k)\), and is zero at every nonunanimous profile. Thus every unanimous profile is a strict Nash equilibrium. This is the strong coordination model of D'Andrea, Gensbittel, and Renault [DGR, Section 5]. Their Section 7, question 3 asks for quantitative estimates and whether its permanent-fixation time is integrable.

Each player uses sampled full-information exponential weights with a fixed gain \(\eta_i>0\). Write \(g_i(k)=\eta_i u_i(k)\), and assume initially all action probabilities are positive. With \(\mathcal F_t\) generated by completed stages \(0,\ldots,t-1\), the actions \(a_i^t\) are conditionally independent with probabilities \(p_i^t\). The update is

\[
p_i^{t+1}(k)=
\frac{p_i^t(k)\exp\{g_i(k)\mathbf1\{a_{-i}^t=k^{n-1}\}\}}
{\sum_{\ell=1}^m p_i^t(\ell)
\exp\{g_i(\ell)\mathbf1\{a_{-i}^t=\ell^{n-1}\}\}}.
\tag{S1}
\]

Define

\[
q_k(p)=\prod_{i=1}^n p_i(k),\qquad
Z(p)=\bigl(\max_k q_k(p)\bigr)^{-1},\qquad
a=\frac{n-1}{n}.
\tag{S2}
\]

All finite-time probabilities remain positive, so \(1\le Z_t<\infty\). The last-fixation variable is

\[
T=\inf\{t\in\mathbb N_0:\ \exists k\ \forall s\ge t,\ a^s=k^n\},
\tag{S3}
\]

with \(T=\infty\) if the set is empty. **This is not a stopping time.** For \(0<\varepsilon<1\), define the permanent strategy-accuracy time

\[
T_\varepsilon=\inf\{t:\ \exists k\ \forall s\ge t,
\max_i[1-p_i^s(k)]\le\varepsilon\}.
\tag{S4}
\]

**Theorem S (all-moment permanent coordination).** For every real \(r>0\), there is a finite constant \(K_r\), depending only on \(r,n,m\) and the positive numbers \(g_i(k)\), such that, for every interior initial profile,

\[
\mathbb E_p T^r\le K_r\bigl(1+Z(p)^{ar}\bigr).
\tag{S5}
\]

Moreover, with another such constant,

\[
\mathbb E_p T_\varepsilon^r
\le K_r\left(1+Z(p)^{ar}+\log^r(1/\varepsilon)\right).
\tag{S6}
\]

In particular, the precise permanent-fixation variable of the strong coordination question is integrable, and indeed has every positive moment. Constants need not be moderate or uniform as gains or positive coordination payoffs tend to zero. No positive exponential moment or optimal dependence on initialization is asserted.

The first-power negative drift behind this proof is already visible in [DGR, proof of Lemma 7]. We give a self-contained drift estimate for every positive power, including two players where different coordinates may move in opposite directions at one stage. The new steps are the moment hierarchy and the conversion from return times to the non-stopping fixation variable.

## S2. An all-power drift inequality

Put

\[
g_-:=\min_{i,k}g_i(k)>0,\quad
g_+:=\max_{i,k}g_i(k)<\infty,\quad
\alpha_+:=e^{g_+}-1,\quad d_-:=1-e^{-g_-}.
\]

For \(r>0\), define positive finite constants

\[
A_r=r\alpha_+\max\{1,e^{(r-1)g_+}\},\qquad
B_r=rd_-\min\{1,e^{-(r-1)g_+}\},
\]

\[
U_r=e^{r(n-1)g_+}A_r,\qquad
L_r=e^{-r(n-1)g_+}B_r,
\]

\[
C_r=n[(m-1)U_r+L_r],\qquad c_r=nL_r.
\tag{S7}
\]

**Lemma S1.** At every finite state,

\[
\mathbb E[Z_{t+1}^r-Z_t^r\mid\mathcal F_t]
\le C_r Z_t^{r-1}-c_r Z_t^{r-a}.
\tag{S8}
\]

Also, pathwise,

\[
e^{-ng_+}Z_t\le Z_{t+1}\le e^{ng_+}Z_t.
\tag{S9}
\]

### Proof

Fix the current state and select, measurably, a label \(k\) maximizing \(q_k\); ties are resolved by the smallest label. Put \(Z_k=(q_k)^{-1}=Z\). Let \(R_i\) be the ratio of the new inverse \(k\)-probability to its old inverse probability. From (S1), if the opponents are unanimous at \(k\),

\[
R_i=\frac{1+(e^{g_i(k)}-1)p_i(k)}{e^{g_i(k)}}
=1-d_i(k)(1-p_i(k)),\qquad d_i(k)=1-e^{-g_i(k)}.
\tag{S10}
\]

If the opponents are unanimous at \(\ell\ne k\), then

\[
R_i=1+(e^{g_i(\ell)}-1)p_i(\ell).
\tag{S11}
\]

Otherwise \(R_i=1\). For \(n=2\), the opponents consist of one player, so the first two cases exhaust the possibilities. No assertion of independence between these update factors is needed.

Every \(R_i\) lies in \([e^{-g_+},e^{g_+}]\). For any numbers \(y_i\) in \([b,B]\) with \(0< b\le1\le B\), telescoping their product gives

\[
\prod_{i=1}^n y_i-1
\le B^{n-1}\sum_i(y_i-1)_+
-b^{n-1}\sum_i(1-y_i)_+.
\tag{S12}
\]

Indeed the coefficient of \(y_i-1\) in the telescoping identity is a prefix product. It is at most \(B^{n-1}\) on positive terms and at least \(b^{n-1}\) on negative terms; reversing neither sign is essential. Apply (S12) with \(y_i=R_i^r\), \(b=e^{-rg_+}\), \(B=e^{rg_+}\).

The mean value theorem on \([1,e^{g_+}]\) shows that (S11) contributes at most \(A_r p_i(\ell)\) to \((R_i^r-1)_+\). On the negative side, for \(0\le x\le1\),

\[
1-(1-d_i(k)x)^r\ge B_r x.
\tag{S13}
\]

This follows by bounding the derivative \(rd_i(k)(1-d_i(k)x)^{r-1}\) below on the indicated interval. Conditional independence of the players' realized actions gives

\[
\Pr(a_{-i}=\ell^{n-1}\mid p)=\prod_{j\ne i}p_j(\ell).
\]

Therefore the expected positive sum in (S12) is at most

\[
A_r\sum_i\sum_{\ell\ne k}p_i(\ell)\prod_{j\ne i}p_j(\ell)
=nA_r\sum_{\ell\ne k}q_\ell
\le\frac{n(m-1)A_r}{Z}.
\tag{S14}
\]

The expected negative sum is at least

\[
B_r\sum_i(1-p_i(k))\prod_{j\ne i}p_j(k)
=B_r\left(\sum_i\prod_{j\ne i}p_j(k)-\frac nZ\right).
\tag{S15}
\]

The arithmetic-geometric mean inequality gives

\[
\sum_i\prod_{j\ne i}p_j(k)
\ge n\left(\prod_jp_j(k)\right)^{(n-1)/n}
=nZ^{-a}.
\tag{S16}
\]

Finally \(Z_{t+1}\le Z_k\prod_iR_i\). Multiplying the resulting expectation bound by \(Z^r\) proves (S8) with the constants (S7). Applying the uniform factor bounds to every label before taking the minimum gives both inequalities in (S9). This proof works for all \(n\ge2\), including mixed simultaneous upward and downward factors.

## S3. Every positive return-time moment

Fix an integer \(h\ge1\). Let

\[
M=M_h:=\max\left\{2,\max_{1\le j\le h}
\left(\frac{2C_{ja}}{c_{ja}}\right)^n\right\},
\quad K=\{p:Z(p)\le M\},\quad
\tau=\inf\{t\ge0:p^t\in K\}.
\tag{S17}
\]

The letter \(K\) denotes a return set, not a payoff threshold. This set need not keep every action probability away from zero; its defining property is that some unanimous profile has probability at least \(1/M\).

For \(1\le j\le h\), (S8) gives, outside \(K\),

\[
\mathbb E[Z_{t+1}^{ja}-Z_t^{ja}\mid\mathcal F_t]
\le-\frac{c_{ja}}2 Z_t^{(j-1)a}.
\tag{S18}
\]

Here the ratio of the positive term to the negative term is proportional to \(Z^{-1/n}\). Stop at \(\tau\wedge t\), sum expectations, discard the nonnegative final power, and let \(t\to\infty\). Every bounded-time stopped expectation is finite by (S9). Monotone convergence gives the occupation bound

\[
\mathbb E_p\sum_{s<\tau}Z_s^{(j-1)a}
\le\frac{2}{c_{ja}} Z(p)^{ja}.
\tag{S19}
\]

In particular \(\tau<\infty\) almost surely and \(\mathbb E_p\tau\le2Z(p)^a/c_a\). Define \(H_0=1\) and

\[
H_j=\frac{2j}{c_{ja}}H_{j-1}\quad(1\le j\le h).
\]

We claim inductively that

\[
\mathbb E_p\tau^j\le H_j Z(p)^{ja}.
\tag{S20}
\]

On every path with finite integer \(\tau\),

\[
\tau^j\le j\sum_{s<\tau}(\tau-s)^{j-1}.
\]

On \(\{s<\tau\}\), the Markov property and the induction hypothesis bound the conditional expectation of \((\tau-s)^{j-1}\) by \(H_{j-1}Z_s^{(j-1)a}\). Tonelli's theorem and (S19) prove (S20), without assuming the desired moment is finite in advance. The same set \(K\) was chosen for all levels up to \(h\), so this induction does not change the hitting time between levels.

## S4. From returns to permanent action fixation

We give the construction explicitly because a last-fixation time cannot be treated as a stopping time. From a stopping time \(\sigma\) with \(p^\sigma\in K\), choose a maximizing label \(k\). Let \(g_i=g_i(k)\), and put \(O_i=(1-p_i^\sigma(k))/p_i^\sigma(k)\). Since \(q_k\ge1/M\), every \(p_i^\sigma(k)\ge1/M\) and \(O_i\le M-1\).

Along a run of \(r\) consecutive unanimous \(k\)-profiles, the exact EW update gives

\[
p_i^{\sigma+r}(k)=\frac1{1+O_i e^{-g_i r}}.
\tag{S21}
\]

The probability that this run continues forever, conditional on \(\mathcal F_\sigma\), is the product of its stage probabilities. Using \(\log(1+x)\le x\), it is at least

\[
\rho:=\exp\left\{-\frac{n(M-1)}{1-e^{-g_-}}\right\}>0.
\tag{S22}
\]

If the first deviation occurs after exactly \(r\) unanimous stages, its conditional probability is at most

\[
1-\prod_i p_i^{\sigma+r}(k)
\le n(M-1)e^{-g_-r}.
\tag{S23}
\]

The probability of the preceding run is at most one, so (S23) bounds the unconditional mass of that finite failure length as well. Thus every moment of the length of a failed run, including the detected failure stage, is bounded uniformly over starting states in \(K\). Its duration is infinite on success; only the failure contribution is assigned a trial cost.

Define the first trial start \(\sigma_0=\tau\). At a finite trial start \(\sigma_j\), choose its label \(k_j\), and define the failure-detection time

\[
\zeta_j=\inf\{t\ge\sigma_j+1:a^{t-1}\ne k_j^n\}.
\tag{S24}
\]

Unlike the stage index before observation, \(\zeta_j\) is a stopping time for \(\mathcal F_t\). If \(\zeta_j=\infty\), the trial succeeds permanently and all later trial starts are set to infinity. If it is finite, set

\[
\sigma_{j+1}=\inf\{t\ge\zeta_j:Z_t\le M\}.
\tag{S25}
\]

Before the deviation, \(q_{k_j}\) has increased along the unanimous run, so \(Z\le M\). The update at detection and (S9) give

\[
Z_{\zeta_j}\le e^{ng_+}M.
\tag{S26}
\]

Consequently (S20), applied at \(\zeta_j\), bounds every return-time moment uniformly after a failed trial. In particular the next trial starts almost surely on failure. The conditional success probability is always at least \(\rho\); induction gives

\[
\Pr(\sigma_j<\infty)\le(1-\rho)^j.
\tag{S27}
\]

Let \(R_j=\sigma_{j+1}-\sigma_j\) on a finite failed trial, and set \(R_j=0\) on success or when the trial was never started. The failed-run bound (S23), the return bound (S20), and \((x+y)^h\le2^{h-1}(x^h+y^h)\) give a finite constant \(J_h\), independent of the trial number and state in \(K\), such that

\[
\mathbb E R_j^h\le J_h(1-\rho)^j.
\tag{S28}
\]

More explicitly, on an active trial the conditional estimate is \(\mathbb E[R_j^h\mid\mathcal F_{\sigma_j}]\le J_h\); multiplying by its activation probability (S27) gives (S28). This estimate requires no independence between failures or excursions. For example one may take

\[
J_h=2^{h-1}\left[
n(M-1)\sum_{r\ge0}(r+1)^h e^{-g_-r}
+H_h(e^{ng_+}M)^{ha}\right].
\tag{S29}
\]

By (S27), there is a successful trial almost surely. Its start \(S\) obeys

\[
S=\sigma_0+\sum_{j\ge0}R_j,\qquad T\le S.
\]

Minkowski's inequality for partial sums, followed by monotone convergence, yields

\[
\|S\|_h
\le H_h^{1/h}Z(p)^a
+\frac{J_h^{1/h}}{1-(1-\rho)^{1/h}}<\infty.
\tag{S30}
\]

This proves (S5) at integer \(r=h\). For general \(r>0\), choose an integer \(h\ge\max\{1,r\}\) and use \(\mathbb E T^r\le(\mathbb E T^h)^{r/h}\); the bound has initialization power \(ar\), as asserted.

Along the final successful run, (S21) gives \(1-p_i^{S+s}(k)\le(M-1)e^{-g_-s}\). Hence

\[
T_\varepsilon\le S+
\left\lceil g_-^{-1}\log_+\frac{M-1}{\varepsilon}\right\rceil.
\tag{S31}
\]

Combining this pathwise inequality with (S30) proves (S6). This completes the proof of Theorem S, independently of any a priori almost-sure fixation theorem.

## S5. Attribution, comparison, and scope

The source question is D'Andrea, Gensbittel, and Renault, *Games played by Exponential Weights Algorithms*, DOI [10.1287/moor.2025.1310](https://doi.org/10.1287/moor.2025.1310), author version [arXiv:2407.06676v2](https://arxiv.org/abs/2407.06676v2), dated 18 November 2026. Section 7, question 3 explicitly asks: “Is it true that T is integrable?” Theorem S addresses that same strong coordination game, sampled full-information rule, constant gains, and permanent realized-action variable. Its conclusion is stronger than finite expectation.

The potential \(Z\), almost-sure fixation, and a negative first-power drift belong to [DGR]. Their proof of Lemma 7 already displays a bound of the form \(\mathbb E\Delta Z\le C-cZ^{1/n}\); we do not count that observation as a new potential or drift principle. Equation (S8) supplies a uniform all-positive-power extension with an elementary proof that does not require mutually exclusive coordinate updates. Equations (S19)–(S30) then supply the missing moment hierarchy and a valid passage to the non-stopping final fixation time.

The result does not apply to arbitrary common-payoff or potential games. It requires zero payoffs off the diagonal and strictly positive diagonal payoffs. It does not give selection probabilities of the different equilibria, an exponential-moment theorem, or a dimension-uniform complexity bound. The graph laws and odd-cycle heavy tails elsewhere concern different strategic assumptions; their contrasting moments do not contradict Theorem S.

---

# II. Weighted directed-graph power laws

## Theorem WG

Let \(W\ge0\) be a finite \(d\times d\) matrix with no zero row. Let \(N_i(0)\in\mathbb N_0\), and let the adapted counts have Bernoulli increments with conditional means

\[
\pi_i(t)=f_i\!\left(\sum_jw_{ij}N_j(t)\right),
\qquad f_i(s)\sim a_i s^{-p_i},
\]

where \(a_i>0\), \(p_i>0\), and every \(f_i:[0,\infty)\to(0,1)\) is nonincreasing. Dependence among simultaneous coordinates is unrestricted.

Assume that there are positive weights \(v_1,\ldots,v_d\) and a number \(0<\kappa<1\) such that

\[
p_iv_j\le\kappa v_i
\quad\text{whenever }w_{ij}>0.
\tag{W1}
\]

Define the clipped exponent map

\[
\mathcal T_i(x)
=\max\left\{0,1-p_i\max_{j:w_{ij}>0}x_j\right\}
\quad (x\in[0,1]^d).
\tag{W2}
\]

It has a unique fixed point \(\beta\). Assume, additionally, that

\[
\min_i\beta_i>0.
\tag{W3}
\]

Then the clipping is inactive at the fixed point. Put

\[
b_i=\max_{j:w_{ij}>0}\beta_j,
\qquad D_i=\{j:w_{ij}>0:\beta_j=b_i\}.
\]

There is a unique positive vector \(z\) solving

\[
\beta_i z_i
=a_i\left(\sum_{j\in D_i}w_{ij}z_j\right)^{-p_i}.
\tag{W4}
\]

Almost surely, simultaneously for all \(i\),

\[
N_i(t)\sim z_it^{\beta_i},
\qquad \pi_i(t)\sim\beta_i z_it^{\beta_i-1}.
\tag{W5}
\]

In particular every count diverges, even if some individual responses are summable (\(p_i>1\)). All \(\beta_i\) lie strictly between zero and one, so every strategy error tends to zero. The case with all \(p_i<1\) is the special case \(v_i=1\), \(\kappa=\max_i p_i\); positivity then follows automatically.

## 1. The loop condition is exactly constructive weighted contraction

With the convention that an edge points from the observing vertex \(i\) to the observed vertex \(j\), (W1) is equivalent to

\[
\prod_{r=0}^{m-1}p_{i_r}<1
\quad\text{for every directed simple cycle }
i_0\to i_1\to\cdots\to i_{m-1}\to i_0.
\tag{W6}
\]

Necessity follows by multiplying (W1) around the cycle. For sufficiency, there are finitely many directed simple cycles and, because no row is zero, at least one. Let \(\rho\) be the largest geometric mean of their products and choose \(\rho<\kappa<1\). Give edge \(i\to j\) the real weight \(c_{ij}=\log p_i-\log\kappa\). Every directed cycle has strictly negative total weight, since every closed walk decomposes into simple directed cycles.

For each \(i\), let \(y_i\) be the maximum total weight of a finite directed walk beginning at \(i\), including the empty walk of weight zero, and with arbitrary ending vertex. Removing a negative cycle increases a walk's total weight, so this maximum is attained among the finitely many simple paths of length at most \(d-1\). Concatenating \(i\to j\) with an optimal walk from \(j\) gives \(y_i\ge c_{ij}+y_j\). Therefore \(v_i=e^{y_i}\) satisfies (W1). This proves equivalence without irreducibility assumptions.

The loop condition is a sufficient structural hypothesis for the conclusion, paired with (W3). We do not claim it is necessary for every particular model to have a deterministic asymptotic law outside this class.

## 2. Fixed points

Use the weighted sup norm

\[
\|x\|_v:=\max_i|x_i|/v_i.
\]

The maximum and positive-part maps are one-Lipschitz. Consequently

\[
|\mathcal T_i(x)-\mathcal T_i(y)|
\le p_i\max_{j:w_{ij}>0}|x_j-y_j|
\le\kappa v_i\|x-y\|_v.
\]

Thus \(\mathcal T\) is a strict contraction of the complete cube \([0,1]^d\), so the fixed point exists and is unique. By (W3), \(\beta_i=1-p_ib_i>0\). Since \(p_i,b_i>0\), also \(\beta_i<1\).

For amplitudes put \(z_i=e^{y_i}\). The logarithmic map

\[
\mathcal F_i(y)
=\log(a_i/\beta_i)
-p_i\log\left(\sum_{j\in D_i}w_{ij}e^{y_j}\right)
\]

is \(\kappa\)-Lipschitz in \(\|\cdot\|_v\): if \(\|y-y'\|_v\le r\), each summand's logarithm differs by at most \(rv_j\), hence each log-sum differs by at most \(r\max_{j\in D_i}v_j\). By (W1), multiplying by \(p_i\) gives at most \(\kappa rv_i\). Banach contraction on \(\mathbb R^d\) proves (W4).

## 3. Counts and compensators are comparable before divergence is known

### Relative counting lemma

Let \(X_t\in\{0,1\}\), \(\pi_t=\mathbb E[X_t\mid\mathcal F_t]\), and \(A_n=\sum_{t< n}\pi_t\). If \(A_n\to\infty\), then

\[
\frac{\sum_{t< n}X_t}{A_n}\to1\quad\text{almost surely}.
\tag{G9}
\]

For completeness, the differences \(D_t=X_t-\pi_t\) have conditional variance at most \(\pi_t\), and \(1+A_{t+1}\) is \(\mathcal F_t\)-measurable. Thus

\[
\sum_{t\ge0}
\frac{\mathbb E[D_t^2\mid\mathcal F_t]}{(1+A_{t+1})^2}
\le\sum_{t\ge0}\frac{\pi_t}{(1+A_{t+1})^2}
\le\int_0^\infty\frac{dx}{(1+x)^2}=1.
\]

The martingale series \(\sum_tD_t/(1+A_{t+1})\) converges almost surely (and in \(L^2\)). On a path with \(A_n\to\infty\), the deterministic Kronecker lemma applied to the increasing denominators \(1+A_{t+1}\) gives \(\sum_{t< n}D_t/(1+A_n)\to0\), proving (G9).

### Application before divergence is known

Put

\[
A_i(t)=\sum_{s< t}\pi_i(s),\quad
H_i(t)=1+N_i(0)+A_i(t),\quad
Z_i(t)=1+N_i(t).
\]

The relative martingale law just proved gives \(Z_i(t)/H_i(t)\to1\) on \(\{A_i(\infty)=\infty\}\). On \(\{A_i(\infty)<\infty\}\), the total number of increments is finite almost surely. A direct proof of this last standard fact is to stop the compensator at integer levels: for any integer \(m\),

\[
\mathbb E\sum_t X_i(t)\mathbf1\{A_i(t)\le m\}
=\mathbb E\sum_t\pi_i(t)\mathbf1\{A_i(t)\le m\}
\le m+1.
\]

On \(\{A_i(\infty)\le m\}\), that sum is the full count of future increments. Taking the union over integers \(m\) proves the assertion. Thus, on one common probability-one event, for every \(i\) the ratios \(Z_i/H_i\) have a finite strictly positive limit (equal to one when the compensator diverges). In particular, the two sequences are bounded above and below by positive pathwise constant multiples of one another for all times.

We use this coarse comparability to prove divergence, rather than assuming divergence while bootstrapping.

## 4. The clipped exponent bootstrap

For deterministic vectors \(L,U\in[0,1]^d\), say that they bound the exponents when, almost surely, for every \(\varepsilon>0\), eventually

\[
t^{L_i-\varepsilon}\le Z_i(t)\le t^{U_i+\varepsilon}
\quad\text{for every }i.
\tag{W7}
\]

Initial vectors \(L^{(0)}=0\), \(U^{(0)}=1\) satisfy this. The functions \(f_i\), being positive, nonincreasing, and asymptotic to powers, admit deterministic constants \(c_i,C_i>0\) with

\[
c_i(1+s)^{-p_i}\le f_i(s)\le C_i(1+s)^{-p_i}
\quad(s\ge0).
\tag{W8}
\]

Also \(1+\sum_jw_{ij}N_j(t)\) is comparable, by deterministic positive constants, to \(\sum_jw_{ij}Z_j(t)\). If (W7) holds, (W8) bounds \(\pi_i(t)\) between powers with exponents arbitrarily close to

\[
-p_i\max_{j:w_{ij}>0}U_j,
\qquad
-p_i\max_{j:w_{ij}>0}L_j.
\]

For any real \(r\),

\[
1+\sum_{s=1}^{t-1}s^{-r}=t^{\max\{0,1-r\}+o(1)}.
\tag{W9}
\]

The logarithmic case \(r=1\) is included in the \(o(1)\) exponent. Summing the probability bounds, using comparability of \(Z_i\) and \(H_i\), and letting their arbitrarily small exponent tolerances tend to zero shows that a new pair of exponent bounds is

\[
L'=\mathcal T(U),\qquad U'=\mathcal T(L).
\tag{W10}
\]

Iterating from \(0,1\), the antitone map gives

\[
0\le L^{(k)}\le\beta\le U^{(k)}\le1,
\qquad
\|U^{(k)}-L^{(k)}\|_v
\le\kappa^k\|\mathbf1\|_v.
\]

Hence

\[
Z_i(t)=t^{\beta_i+o(1)},\qquad H_i(t)=t^{\beta_i+o(1)}.
\tag{W11}
\]

Since \(\beta_i>0\), this proves all compensators and all counts diverge. We may now strengthen coarse comparability to \(N_i(t)/H_i(t)\to1\); the extra ones in \(H_i,Z_i\) are asymptotically negligible.

## 5. Anisotropic invariant rectangle

Let

\[
S_i=\sum_{j\in D_i}w_{ij}z_j>0,
\quad R_i=\sum_jw_{ij}z_j>0,
\quad r_i=\max_{j:w_{ij}>0}v_j.
\]

By (W1), \(p_ir_i\le\kappa v_i< v_i\). Choose a positive \(\delta\) with \(\delta r_i< b_i\) for every \(i\). On a path where (W11) and the exact relative martingale law hold, choose a sufficiently large integer \(T\) such that, for every \(t\ge T\),

\[
\tfrac12H_i(t)\le N_i(t)\le2H_i(t),
\]

and, at time \(T\),

\[
T^{-\delta v_i/2}
\le H_i(T)/(z_iT^{\beta_i})
\le T^{\delta v_i/2}.
\]

Put \(U=T^\delta\). We claim that, increasing \(T\) if necessary,

\[
U^{-v_i}z_it^{\beta_i}
\le H_i(t)\le U^{v_i}z_it^{\beta_i}
\quad\text{for every }t\ge T.
\tag{W12}
\]

If (W12) holds at time \(t\), then

\[
\tfrac12S_iU^{-r_i}t^{b_i}
\le\sum_jw_{ij}N_j(t)
\le2R_iU^{r_i}t^{b_i}.
\tag{W13}
\]

The lower score at \(T\) diverges as \(T\to\infty\), because \(b_i-\delta r_i>0\). The response asymptotics therefore give fixed constants \(k_i,K_i>0\), independent of \(T,U,t\), such that

\[
k_iU^{-p_ir_i}t^{\beta_i-1}
\le H_i(t+1)-H_i(t)
\le K_iU^{p_ir_i}t^{\beta_i-1}.
\tag{W14}
\]

The strict inequalities \(p_ir_i< v_i\) ensure that, for \(T\) large,

\[
k_iU^{-p_ir_i}\ge\beta_i z_iU^{-v_i},
\qquad
K_iU^{p_ir_i}\le\tfrac12\beta_i z_iU^{v_i}.
\]

Using \(\frac12\beta_it^{\beta_i-1}\le(t+1)^{\beta_i}-t^{\beta_i}\le\beta_it^{\beta_i-1}\), the actual compensator increment lies between the increments of the two boundaries in (W12). Discrete induction proves the claimed rectangle.

Thus the normalized counts and compensators have finite, strictly positive lower and upper limits.

## 6. Exact weighted amplitude squeeze

Let \(\ell_i,u_i\) be the liminf and limsup of \(N_i(t)/(z_it^{\beta_i})\); by the relative law these equal the corresponding limits for \(H_i\). Define

\[
Q=\max\left\{1,\max_i u_i^{1/v_i},\max_i\ell_i^{-1/v_i}\right\}<\infty.
\]

For any small enlargement of \(Q\), eventually every normalized coordinate is between the corresponding negative and positive \(v_i\)-powers. Since each nondominant neighbor has a strictly smaller time exponent, its score contribution is negligible. Consequently

\[
Q^{-r_i}S_i
\le\liminf_{t\to\infty}t^{-b_i}\sum_jw_{ij}N_j(t)
\le\limsup_{t\to\infty}t^{-b_i}\sum_jw_{ij}N_j(t)
\le Q^{r_i}S_i.
\]

The asymptotic response and summation of \(t^{\beta_i-1}\), with (W4), give

\[
\ell_i\ge Q^{-p_ir_i}\ge Q^{-\kappa v_i},
\qquad
u_i\le Q^{p_ir_i}\le Q^{\kappa v_i}.
\]

Therefore \(Q\le Q^\kappa\), forcing \(Q=1\). This proves the count part of (W5); substitution proves its probability part.

## 7. Examples and precise boundaries

### A summable response can lie in the all-divergent phase

For the directed three-cycle \(1\to2\to3\to1\), take

\[
(p_1,p_2,p_3)=(6/5,9/10,9/10).
\]

The cycle product is \(243/250<1\), and the positive exponent solution is

\[
(\beta_1,\beta_2,\beta_3)
=(220/493,455/986,295/493).
\]

Thus every count diverges with its exact deterministic power and amplitude although \(\sum_k f_1(k)<\infty\). A test based solely on whether every response is summable/nonsummable cannot capture this graph-coupled regime.

### Positivity is a substantive hypothesis

On the two-cycle let \(p_1=2\), \(p_2=1/4\). The loop product is \(1/2<1\), but the clipped exponent fixed point is \((0,1)\). Indeed \(N_1(t)\le N_1(0)+t\) gives \(\pi_2(t)\ge c t^{-1/4}\), hence \(N_2(t)\ge c'(\omega)t^{3/4}\) eventually by the relative counting law. Therefore \(\pi_1(t)\le C(\omega)t^{-3/2}\) eventually, so \(N_1(\infty)<\infty\) almost surely. Then

\[
N_2(t)/t\to f_2(w_{21}N_1(\infty))>0.
\]

This limiting constant depends on the finite terminal count and can be random. Thus deleting (W3) would make the asserted positive deterministic-amplitude theorem false.

### A theorem-level expansion, with remaining limits

Theorem WG covers arbitrary directed support, heterogeneous response exponents, some summable local responses, nonuniform interaction magnitudes, and arbitrary within-stage dependence. The conditions and exponents are computable by a contraction, and the amplitude is another contraction after the dominant graph has been identified. It retains the common-exponent and edge-screening examples, growing-target inversion, and power-barrier FTRL applications in Part IV wherever their hypotheses apply.

Theorem WG itself treats positive clipped exponents. The companion Theorem P classifies zero exponents with a strict summability margin and the resulting random boundary amplitudes. Neither theorem claims a classification when the loop product condition fails, when a zero coordinate satisfies the exact critical equality \(p_i b_i=1\), or when the relevant responses are exponentially decaying. They also do not supply uniform crossover scales near zero edge weights, critical cycle products, or positive exponents approaching zero. No differentiability or continuity of the response functions is required; positivity, monotonicity, and the stated pure-power asymptotics suffice.

## 8. Mixed regularizers and inverse design on a fixed graph

For every response exponent \(p_i>0\), put \(r_i=1/p_i\). The convex two-action regularizer

\[
h_{r_i}(x)=
\begin{cases}
\bigl(x^{1-r_i}+(1-x)^{1-r_i}\bigr)/(r_i-1),&r_i\ne1,\\
-\log x-\log(1-x),&r_i=1,
\end{cases}
\qquad0< x<1
\]

has derivative \(-x^{-r_i}+(1-x)^{-r_i}\), positive second derivative, and a unique interior choice for every finite score. With gain \(\eta_i>0\), the probability of the weakly dominated action after accumulated score \(s\) satisfies

\[
f_i(s)\sim\eta_i^{-p_i}s^{-p_i}.
\]

For \(p_i>1\), this is the finite boundary-value fractional/Tsallis class; for \(p_i=1\), it is the logarithmic barrier; for \(p_i<1\), it is a power barrier. The mixed three-cycle example in Section 7 therefore gives an exact all-divergent asymptotic in a game where one player uses a finite boundary-value regularizer and the other two use barriers. This is not a statement about exponential-weights regularization or adversarial no-regret.

**Inverse-design corollary.** Fix any finite weighted directed graph with no zero row and no self-loop. Prescribe any desired count powers \(\beta_i\in(1/2,1)\) and amplitudes \(z_i>0\). Set

\[
b_i=\max_{j:w_{ij}>0}\beta_j,
\quad p_i=(1-\beta_i)/b_i,
\quad D_i=\{j:w_{ij}>0:\beta_j=b_i\},
\]

and choose

\[
a_i=\beta_i z_i\left(\sum_{j\in D_i}w_{ij}z_j\right)^{p_i},
\qquad \eta_i=a_i^{-1/p_i}.
\]

Then \(0< p_i<1\). The graphical game with payoff difference \(\sum_jw_{ij}\mathbf1\{a_j=B\}\), power-barrier regularizers \(h_{1/p_i}\), and gains \(\eta_i\) satisfies exactly

\[
N_i(t)\sim z_it^{\beta_i}
\quad\text{almost surely}.
\]

The proof is substitution into (W2) and (W4), followed by Theorem WG. Arbitrary finite initial scores (equivalently, all interior initial probabilities) preserve the same powers and amplitudes.

**Sharp worst-coordinate exponent boundary within the theorem's class.** Let \(\beta\) be any positive exponent vector satisfying Theorem WG. Then

\[
\max_i\beta_i>1/2.
\]

Indeed, if \(M:=\max_i\beta_i\le1/2\), then \(b_i\le M\) and
\(p_i=(1-\beta_i)/b_i\ge(1-M)/M\ge1\) for every vertex. Every directed cycle would then have product at least one, contradicting (W6). Thus the slowest strategy-error power \(\min_i(1-\beta_i)\) is strictly below \(1/2\) in this class. The supremum \(1/2\) is approached on every graph by common exponents \(p\uparrow1\), for which \(1-\beta_i=p/(1+p)\uparrow1/2\). This is a sharp boundary for the almost-sure leading power under the stated contractive-loop assumptions, not a minimax theorem over all learning algorithms.

---

# III. Finite, linear, and sublinear graph phases

## 1. Statement

Use the model and weighted loop assumption (W1) of Part II, with arbitrary \(p_i>0\). Let \(\beta\in[0,1]^d\) be the unique clipped fixed point

\[
\beta_i=\max\{0,1-p_i b_i\},
\qquad b_i=\max_{j:w_{ij}>0}\beta_j.
\tag{P1}
\]

Define

\[
F=\{i:\beta_i=0\},\quad
L=\{i:\beta_i=1\},\quad
Q=\{i:0<\beta_i<1\}.
\]

Assume the explicit noncritical condition

\[
p_i b_i>1\quad\text{for every }i\in F.
\tag{P2}
\]

If \(F\) is empty, this condition is vacuous and the theorem reduces to Theorem WG.

**Theorem P (complete vertex classification off the critical surfaces).** Almost surely:

1. Every \(i\in F\) has a finite terminal count \(N_i(\infty)<\infty\).
2. Every \(i\in L\) has linear growth with a positive limiting rate
   \[
   q_i=f_i\!\left(\sum_{j\in F}w_{ij}N_j(\infty)\right),
   \qquad N_i(t)/t\to q_i.
   \tag{P3}
   \]
3. For every \(i\in Q\), the count satisfies \(N_i(t)\sim z_it^{\beta_i}\), where \(z\) is the unique positive solution on \(L\cup Q\) of
   \[
   z_i=q_i\quad(i\in L),
   \qquad
   \beta_i z_i=a_i\left(\sum_{j\in D_i}w_{ij}z_j\right)^{-p_i}
   \quad(i\in Q),
   \tag{P4}
   \]
   with \(D_i=\{j:w_{ij}>0,\ \beta_j=b_i\}\).
4. For every \(i\in F\cup Q\),
   \[
   \pi_i(t)\sim a_i
   \left(\sum_{j\in D_i}w_{ij}z_j\right)^{-p_i}
   t^{-p_i b_i}.
   \tag{P5}
   \]
   For \(i\in Q\), the coefficient is \(\beta_i z_i\) and the exponent is \(\beta_i-1\); for \(i\in F\), the decay exponent \(p_i b_i\) is strictly greater than one.

The partition \((F,L,Q)\) and all powers are deterministic and computed from the directed support and response exponents. The amplitudes can be random, precisely through the finite terminal counts appearing in the boundary rates \(q_i\). If \(L=\varnothing\), the fixed-point system (P4) has no random boundary data and the amplitudes on \(Q\) are deterministic even if some other counts terminate.

## 2. Proof

### Step 1: the exponent law does not require positivity

Sections 3--4 of Part II prove, without condition (W3),

\[
1+N_i(t)=t^{\beta_i+o(1)},\qquad
1+N_i(0)+A_i(t)=t^{\beta_i+o(1)},
\tag{P6}
\]

where \(A_i(t)=\sum_{s< t}\pi_i(s)\). This uses clipped exponent bounds and the coarse pathwise comparability of one plus the count and one plus its compensator. In particular, no count divergence is assumed in this step.

### Step 2: zero coordinates are finite under the strict margin

For \(i\in F\), (P2) implies \(b_i>0\). Choose a neighbor \(j\) with \(\beta_j=b_i\). By (P6), for every sufficiently small \(\varepsilon>0\), eventually

\[
N_j(t)\ge t^{b_i-\varepsilon}.
\]

Thus \(\pi_i(t)\le C t^{-p_i(b_i-\varepsilon)}\) eventually. Choose \(\varepsilon\) so that \(p_i(b_i-\varepsilon)>1\). The compensator sum is finite on the path. The conditional counting lemma then proves \(N_i(\infty)<\infty\). This is simultaneous for all finitely many vertices in \(F\).

### Step 3: the linear vertices provide boundary data

Because \(p_i>0\), (P1) gives \(\beta_i=1\) if and only if \(b_i=0\). Therefore every outgoing neighbor of a vertex in \(L\) lies in \(F\). Each such finite count becomes exactly constant after its last increment. Since there are finitely many neighbors, \(\pi_i(t)\) is eventually the positive random constant \(q_i\) in (P3). Its compensator is asymptotic to \(q_it\), and the relative counting law gives (P3).

### Step 4: the amplitude equations have a unique solution

For \(i\in Q\), \(b_i>0\), so all its dominant neighbors belong to \(L\cup Q\). Fix the pathwise constants \(q_i>0\) on \(L\). In logarithmic coordinates, map every \(i\in L\) to the constant \(\log q_i\), and map each \(i\in Q\) to

\[
\log(a_i/\beta_i)
-p_i\log\left(\sum_{j\in D_i}w_{ij}e^{y_j}\right).
\]

The same weighted norm and (W1) make this map a contraction with factor at most \(\kappa<1\). Hence a unique positive \(z\) exists. It is a measurable function of the finite-dimensional random vector \((q_i)_{i\in L}\), for instance as the pointwise limit of the fixed-point iterations from a deterministic initial point.

### Step 5: compactness on the positive coordinates

Work on a path with the conclusions of Steps 1--3. On \(L\cup Q\), the counts and compensators diverge and have exact relative ratio one. For \(i\in Q\), use the anisotropic rectangle

\[
U^{-v_i}z_it^{\beta_i}\le H_i(t)\le U^{v_i}z_it^{\beta_i},
\qquad H_i(t)=1+N_i(0)+A_i(t).
\]

Here the same rectangle is imposed on every \(i\in L\cup Q\), with \(\beta_i=1\) on \(L\). To make the discrete induction explicit, write \(r_i=\max_{j:w_{ij}>0}v_j\), and choose \(\delta>0\) with \(\delta r_i< b_i\) for every \(i\in Q\). If \(Q\) is empty, there is nothing to prove in this step. Take a sufficiently large integer \(T\), set \(U=T^\delta\), and arrange that all finite counts have stabilized, the count-to-compensator ratios on \(L\cup Q\) lie in \([1/2,2]\), and the rectangle contains \(H(T)\). Its last requirement is possible because \(H_i(t)=t^{\beta_i+o(1)}\) and the amplitude vector \(z\) is a fixed positive vector on the path.

For a row \(i\in Q\), put \(S_i=\sum_{j\in D_i}w_{ij}z_j>0\). Conditional on the rectangle at time \(t\ge T\), there is a finite path-dependent \(R_i>0\), independent of \(T,U,t\), such that

\[
\tfrac12 S_i U^{-r_i}t^{b_i}
\le (WN(t))_i
\le R_i U^{r_i}t^{b_i}.
\tag{P7}
\]

For the upper bound, each positive coordinate has exponent at most \(b_i\); the finite contribution from \(F\) can be included in \(R_i\), because \(U,t\ge1\). The lower bound uses only dominant neighbors, all of which belong to \(L\cup Q\). At \(t=T\), its right-hand scale tends to infinity with \(T\), since \(b_i-\delta r_i>0\). The pure-power response asymptotics consequently give constants \(k_i,K_i>0\), independent of \(T,U,t\), with

\[
k_iU^{-p_ir_i}t^{\beta_i-1}
\le H_i(t+1)-H_i(t)
\le K_iU^{p_ir_i}t^{\beta_i-1}.
\tag{P8}
\]

Because \(p_ir_i\le\kappa v_i< v_i\), for sufficiently large \(T\) the lower bound in (P8) is at least the increment of \(U^{-v_i}z_it^{\beta_i}\), and the upper bound is at most the increment of \(U^{v_i}z_it^{\beta_i}\). This uses
\(\tfrac12\beta_i t^{\beta_i-1}\le(t+1)^{\beta_i}-t^{\beta_i}\le\beta_i t^{\beta_i-1}\).
For \(i\in L\), the actual increment is exactly \(q_i=z_i\); the lower and upper boundary increments are exactly \(U^{-v_i}z_i\) and \(U^{v_i}z_i\). Thus, for every positive coordinate, the actual increment lies between the increments of its two boundaries whenever the current state lies inside the rectangle. Starting at \(T\), simultaneous discrete induction proves invariance without a first-crossing or interpolation assumption. The positive normalized counts and compensators therefore remain between finite positive bounds.

### Step 6: exact amplitudes and the finite-vertex probability tail

For \(i\in L\), the normalized count already tends to one relative to \(z_it\). For \(i\in Q\), finite neighbors and positive neighbors of strictly smaller exponent vanish after division by \(t^{b_i}\). The weighted liminf/limsup argument in Section 6 of Part II therefore applies on \(L\cup Q\), treating the \(L\)-coordinates as already equal to one. It gives \(N_i(t)/(z_it^{\beta_i})\to1\) for every \(i\in Q\).

Finally, for \(i\in F\), (P2) ensures that its dominant-neighbor set is nonempty and lies in \(L\cup Q\). Their just-proved amplitudes give

\[
\sum_jw_{ij}N_j(t)
\sim t^{b_i}\sum_{j\in D_i}w_{ij}z_j.
\]

Substitution into \(f_i\) yields (P5), including its strictly summable exponent. The same substitution gives (P5) on \(Q\). This completes the proof.

## 3. A mixed-phase example and the selected equilibrium

Take four vertices with edges \(1\to2\), \(2\to1\), \(3\to2\), and \(4\to3\), all of positive weight, and exponents

\[
(p_1,p_2,p_3,p_4)=(2,1/4,1/2,1/2).
\]

The only directed simple cycle has product \(1/2\), and the clipped fixed point is

\[
\beta=(0,1,1/2,3/4).
\]

The unique zero coordinate has strict margin \(p_1b_1=2>1\). Hence \(N_1\) terminates, \(N_2(t)\sim qt\), and

\[
q=f_2(w_{21}N_1(\infty)),\qquad
N_3(t)\sim 2a_3(w_{32}q)^{-1/2}t^{1/2},
\]

\[
N_4(t)\sim \frac{4a_4}{3}
\left[2w_{43}a_3(w_{32}q)^{-1/2}\right]^{-1/2}t^{3/4}.
\]

The finite, linear, and sublinear phases occur in the same graph. A finite random count propagates into the amplitudes of later vertices, while every time exponent is deterministic.

For the graphical weak-dominance game with no self-loops and payoff difference
\(u_i(G,a_{-i})-u_i(B,a_{-i})=\sum_jw_{ij}\mathbf1\{a_j=B\}\), the limiting probability of playing \(B\) is \(q_i\) on \(L\) and zero on \(F\cup Q\). The empirical frequencies have the same limits. This limiting mixed profile is a Nash equilibrium: every player assigning positive probability to \(B\) lies in \(L\), and all of that player's observed neighbors lie in \(F\), where the limiting \(B\)-probability is zero. Thus that player is indifferent between the two actions; all other players choose the weakly dominant action with limiting probability one. The support of the limiting mixed profile is determined by the graph and response powers, while its mixing probabilities may depend on the realized terminal counts.

## 4. What remains open in this classification

When a zero fixed-point coordinate satisfies the equality \(p_i b_i=1\), the power-exponent law (P6) remains proved, but it cannot decide whether that coordinate is finite, logarithmic, or another subpower scale. In particular, exponent zero must not be relabeled as finite without the strict margin. Likewise a vertex of exponent one need not have positive asymptotic frequency if it observes a critical zero-exponent count that diverges. The exact phase theorem explicitly excludes these critical zero faces.

The contraction hypothesis itself also excludes cycles with product one or larger. Those boundaries can carry different behavior and are not settled by the present proof. The two-player critical model in Part VI and supercritical localization examples should be cited only within their own established hypotheses.

---

# IV. Graph and precision consequences

The statements in this part assume \(0< p_i<1\) at all vertices, unless their applicability under Theorem WG is stated separately.

### 7.1. Common exponent: every directed graph, one exact power

If all \(p_i=p\in(0,1)\), then \(\beta_i=1/(1+p)\) for all vertices. Every outgoing neighbor is dominant, and

\[
\frac{z_i}{1+p}
=a_i\left(\sum_jw_{ij}z_j\right)^{-p}.
\]

The count and strategy powers do not depend on cycle parity or graph connectivity. This is a full asymptotic law, not only divergence of the counts or almost-sure convergence of strategies.

### 7.2. A three-vertex edge-screening example

Let row 1 observe vertices 2 and 3, and let rows 2 and 3 observe only vertex 1. Let

\[
(p_1,p_2,p_3)=(1/2,1/4,3/4).
\]

If all four described edges have positive weights, then

\[
(\beta_1,\beta_2,\beta_3)=(4/7,6/7,4/7).
\]

The only dominant neighbor of vertex 1 is vertex 2. Hence \(w_{13}\) does not appear in any leading-amplitude equation, even though this edge can have an arbitrarily large fixed weight. Deleting the edge \(1\to2\), while retaining \(1\to3\), changes the exponent vector to

\[
(\beta_1,\beta_2,\beta_3)=(4/5,4/5,2/5).
\]

Consequently the exact long-time powers have a singular limit as a newly added edge weight tends to zero. This is an order-of-limits statement: for every fixed positive weight the first vector applies; at weight zero the second applies. It does not give a uniform crossover time in that edge weight.

More generally, for a directed star with center exponent \(p_0\), where the center observes every leaf and every leaf observes the center, let \(p_{\min}\) be the minimum leaf exponent. Then

\[
\beta_0=\frac{1-p_0}{1-p_0p_{\min}},
\qquad \beta_j=1-p_j\beta_0.
\]

Exactly the leaves with \(p_j=p_{\min}\) enter the leading center-amplitude equation.

### 7.3. Growing count targets and vanishing strategy precision

For \(\tau_i(K)=\inf\{t:N_i(t)\ge K\}\), monotone inversion of (W5) gives

\[
\tau_i(K)\sim(K/z_i)^{1/\beta_i}\quad\text{almost surely as }K\to\infty.
\]

The same argument handles finitely many joint targets: if \(K_i(r)/r^{\beta_i}\to k_i>0\), then

\[
\frac{\max_i\tau_i(K_i(r))}{r}
\longrightarrow\max_i(k_i/z_i)^{1/\beta_i}
\quad\text{almost surely}.
\]

Since each response is nonincreasing, the probabilities \(\pi_i(t)\) are nonincreasing. Write \(\gamma_i=1-\beta_i>0\), \(\gamma_*:=\min_i\gamma_i\), and \(T_\varepsilon=\inf\{t:\max_i\pi_i(t)\le\varepsilon\}\). Then

\[
\varepsilon^{1/\gamma_*}T_\varepsilon
\longrightarrow
\max_{i:\gamma_i=\gamma_*}(\beta_i z_i)^{1/\gamma_*}
\quad\text{almost surely as }\varepsilon\downarrow0.
\]

These are large-target and small-error statements for the subcritical graph-response regime. They do **not** solve growing-target asymptotics for the original exponentially decaying EW response.

---

# V. Vanishing strict advantages

## C1. Model and scaling

Let W be a nonnegative d by d matrix, with every row nonzero. Let 0< p_i<1 and let f_i:[0,infinity) -> (0,1) be nonincreasing, with

\[
 \lim_{u\to\infty}u^{p_i}f_i(u)=\lambda_i\in(0,\infty).
\]

All initial counts are zero. Let beta be the unique fixed point in (0,1)^d of

\[
 \beta_i=1-p_i\max_{j:W_{ij}>0}\beta_j,
 \qquad b_i=\max_{j:W_{ij}>0}\beta_j,
 \qquad D_i=\{j:W_{ij}>0,\ \beta_j=b_i\}.
 \tag{C1}
\]

Existence and uniqueness follow from the sup-norm contraction with constant max p_i, and the invariant box [1-max p_i,1]^d. No component equals one, because every b_i is positive. Let z be the unique positive solution of

\[
 \beta_i z_i=\lambda_i\left(\sum_{j\in D_i}W_{ij}z_j\right)^{-p_i}.
 \tag{C2}
\]

The logarithmic fixed-point map is again a contraction. For arbitrary d_i>0 and each scale L tending to infinity, consider the perturbed process

\[
 \Pr\{N_i^L(t+1)-N_i^L(t)=1\mid\mathcal F_t\}
 = f_i\left(d_iL^{b_i-1}t+\sum_j W_{ij}N_j^L(t)\right).
 \tag{C3}
\]

The added deterministic term is the accumulated payoff of a strict advantage d_i L^{b_i-1} per stage. Define the linearly interpolated paths

\[
 X_i^L(s)=L^{-\beta_i}N_i^L(\lfloor Ls\rfloor)
 \tag{C4}
\]

with linear interpolation between lattice times. Using a step version instead changes each coordinate by at most L^{-beta_i}.

**Theorem C (joint network crossover).** For every finite S, X^L converges in probability, uniformly on [0,S], to the unique continuous solution x of

\[
 x_i(s)=\int_0^s\lambda_i
 \left(d_i r+\sum_{j\in D_i}W_{ij}x_j(r)\right)^{-p_i}\,dr,
 \quad x_i(0)=0.
 \tag{C5}
\]

The solution is positive for s>0 and has the two matching limits

\[
 x_i(s)\sim z_i s^{\beta_i}\quad(s\downarrow0),
 \qquad
 x_i(s)\sim\frac{\lambda_i d_i^{-p_i}}{1-p_i}s^{1-p_i}
 \quad(s\to\infty).
 \tag{C6}
\]

Thus the zero-advantage network law and the strictly dominant law are the two ends of one rigorously identified transition. The statement is a joint limit in which the game varies with L. It does not assert uniformity over unbounded graphs, gains, or response exponents.

In the homogeneous case p_i=p, all beta_i=b_i=1/(1+p), so there is no deletion of edges. Writing the common margin as delta gives the characteristic time and count scales

\[
 L=\delta^{-(1+p)/p},\qquad L^{\beta}=\delta^{-1/p}.
 \tag{C7}
\]

The constants d_i allow fixed relative margins. These scales are not inferred by dimensional balancing alone: convergence to (C5) and both endpoint limits are part of the theorem.

## C2. Tightness and identification

There is a finite constant C_i such that f_i(u)<=C_i(1+u)^(-p_i) for all u>=0. Let H_i^L(t) be the predictable compensator of N_i^L(t), and M_i^L=N_i^L-H_i^L. For k>=1, the deterministic strict term in (C3) gives

\[
 L^{-\beta_i}\,\mathbb E N_i^L(\lfloor Ls\rfloor)
 \le C_i'L^{-\beta_i}+C_i''s^{1-p_i}.
 \tag{C8}
\]

Indeed sum k^(-p_i), use p_i b_i=1-beta_i, and treat stage zero separately. The same estimate holds pathwise for the compensator, and its increment between scaled times u and v is bounded by a constant times (v-u)^(1-p_i), plus a vanishing lattice error. This follows by bounding the sum of k^(-p_i) over any consecutive interval by its sum over an equally long interval starting at one.

The conditional variance of a Bernoulli increment is at most its conditional mean. Doob's inequality therefore gives, for fixed S,

\[
 \mathbb E\left[\sup_{s\le S}|L^{-\beta_i}M_i^L(\lfloor Ls\rfloor)|^2\right]
 \le 4L^{-2\beta_i}\mathbb E H_i^L(\lfloor LS\rfloor)
 =O(L^{-\beta_i}).
 \tag{C9}
\]

The interpolated compensators lie in a deterministic uniformly bounded and equicontinuous family up to a vanishing lattice error. Hence the paths X^L are tight in the uniform topology; every subsequential limit is continuous, vanishes at zero, and has a deterministic modulus bound. This tightness assertion may equivalently be proved by a finite mesh and Arzela-Ascoli, using (C9).

On a fixed interval [epsilon,S], the scaled strict term is at least d_i epsilon. Uniformly over bounded path sets, regular variation at a pure power gives

\[
 L^{1-\beta_i} f_i\left(L^{b_i}\left[d_i r+
 \sum_jW_{ij}L^{\beta_j-b_i}X_j^L(r)\right]\right)
 \longrightarrow
 \lambda_i\left(d_i r+\sum_{j\in D_i}W_{ij}x_j(r)\right)^{-p_i}.
 \tag{C10}
\]

Terms with beta_j< b_i vanish. The floor in r=k/L makes an error tending to zero on this interval. The contribution from [0,epsilon] is uniformly bounded by C epsilon^(1-p_i)+o(1), from (C8). Riemann sums, (C9), and then epsilon down to zero identify every subsequential limit with (C5). One may apply these arguments on an almost surely converging representation of a tight subsequence; all asserted limits in the original space follow once uniqueness is established below. The envelope r^(-p_i) is integrable at zero, which is exactly why this theorem assumes p_i<1.

## C3. The entrance law is unique

We first show that any continuous solution of (C5) is comparable to s^beta at zero. Positivity for s>0 follows from the positive integrand. Put p_*=max p_i<1. On 0< s<=1 the strict term gives the initial upper bound

\[
 x_i(s)\le C_0s^{u_i^{(0)}},\qquad u_i^{(0)}=1-p_i.
\]

If x_j(s)<=C_k s^(u_j), then d_i s+sum_(D_i)W_ij x_j(s) is at most K(1+C_k)s^(min_(D_i)u_j), because 0< u_j<=1 and the graph is finite. Integrating gives a common positive lower constant c_(k+1) and exponents

\[
 v_i^{(k+1)}=1-p_i\min_{j\in D_i}u_j^{(k)}.
\]

Conversely, a lower bound c_(k+1)s^(v_j) for all coordinates gives an upper bound C_(k+1)s^(u_i^(k+1)), where

\[
 u_i^{(k+1)}=1-p_i\min_{j\in D_i}v_j^{(k+1)}.
\]

For this direction choose a neighbor attaining the minimum exponent; the smallest positive W entry bounds its coefficient below. All resulting exponents lie in [1-p_*,1], so all integration denominators are bounded below by 1-p_*. Constants can be chosen to satisfy

\[
 c_{k+1}\ge c(1+C_k)^{-p_*},\qquad
 C_{k+1}\le C(1+C_k)^{p_*^2},
 \tag{C11}
\]

after increasing C and decreasing c, and taking C_k>=1,c_k<=1. All these constants apply on the same interval \(0< s\le1\). Choose \(M\ge C_0\) so large that \(C(1+M)^{p_*^2}\le M\). Induction bounds every upper constant by M and bounds every lower constant away from zero.

The map a_i -> 1-p_i min_(D_i)a_j is a contraction. Its fixed point is beta: all beta_j with j in D_i equal b_i by definition. Both exponent sequences thus converge to beta. Taking k to infinity at each fixed s proves

\[
 0< c s^{\beta_i}\le x_i(s)\le C s^{\beta_i}\quad(0< s\le1).
 \tag{C12}
\]

Let x and y be two solutions on [0,S]. Their coordinatewise ratios are bounded above and away from zero on (0,S], by (C12) and continuity/positivity elsewhere. Set Q=max(1,sup_(i,s)x_i(s)/y_i(s),sup_(i,s)y_i(s)/x_i(s)). The addition of the same positive term d_i s preserves the interval [1/Q,Q] for ratios of the two denominators in (C5). Taking powers and integrating gives ratios of solutions at most Q^(p_*). Thus Q<=Q^(p_*), forcing Q=1. This proves uniqueness without assuming differentiability at the singular initial point. Tightness plus uniqueness yields the convergence in probability asserted by Theorem C.

## C4. The two endpoint laws

Let ell and u be respectively the minimum coordinate liminf and maximum coordinate limsup of x_i(s)/(z_i s^beta_i) as s decreases to zero. They are positive and finite by (C12). Since b_i<1, the term d_i s/s^b_i tends to zero. Formula (C5), (C2), and integration of r^(beta_i-1) yield

\[
 \ell\ge\min_i u^{-p_i},\qquad
 u\le\max_i\ell^{-p_i}.
\]

With Q=max(u,1/ell,1), these imply Q<=Q^(p_*), hence ell=u=1. This proves the first asymptotic in (C6).

For large s, the strict term gives x_i(s)<=lambda_i d_i^(-p_i)s^(1-p_i)/(1-p_i) directly from (C5). Every coordinate is therefore o(s). Consequently the denominator in the integrand is asymptotic to d_i s. Integrating the resulting asymptotic derivative proves the second relation in (C6).

## C5. Fixed strictness and the last realized deviation

For comparison, keep arbitrary fixed d_i>0 and allow any p_i>0 in the model with probability f_i(d_i t+(WN)_i), with the same pure-power response asymptotics. The deterministic strict term implies probabilities tend to zero, and the bounded martingale law gives N_i(t)/t->0. Therefore

\[
 \Pr(B_i(t)\mid\mathcal F_t)\sim\lambda_i d_i^{-p_i}t^{-p_i}\quad\text{almost surely}.
 \tag{C13}
\]

The usual relative compensator law gives N_i(t)~lambda_i d_i^(-p_i)t^(1-p_i)/(1-p_i) if p_i<1, and N_i(t)~lambda_i d_i^(-1)log t if p_i=1. For p_i>1, the deterministic summable upper bound implies a finite terminal count almost surely. Thus full eventual action fixation requires every p_i>1.

If the players are conditionally independent at each stage and all p_i>1, let R be one plus the last stage at which any player chooses B (with R=0 if none), and let p_0=min_i p_i. Then

\[
 \Pr(R>t)\sim
 \frac{\sum_{i:p_i=p_0}\lambda_i d_i^{-p_0}}{p_0-1}
 t^{1-p_0}.
 \tag{C14}
\]

To prove this, the expected total number Z_t of B actions from stage t onward is asymptotic to the right side, by (C13), dominated convergence, and summation of power tails. For events at different stages, the tower property bounds the pair probability by the product of deterministic upper bounds C_i(1+s)^(-p_i). For two distinct players at the same stage, conditional independence gives the same bound. Hence E[Z_t(Z_t-1)]=O(t^(2(1-p_0)))=o(E Z_t). The two Bonferroni bounds E Z_t-E[Z_t(Z_t-1)]/2 <= Pr(Z_t>0) <= E Z_t yield (C14). In particular E R^q is finite exactly for 0< q< p_0-1, including divergence at equality. This theorem concerns realized-action fixation, not a fixed strategy-neighborhood time, and does not itself answer the strong-coordination EW question of D'Andrea--Gensbittel--Renault; that different model is treated in Part S.

For half-Tsallis responses p_i=2, fixed strictness produces a 1/t last-deviation tail and infinite mean fixation time. For logistic EW under the same strictly positive margins, the deterministic exponential response bound instead gives a positive exponential moment for R. These consequences are elementary once the response asymptotics are known; the main new robustness result of this section is the joint transition theorem (C3)--(C7), not a new claim about summability or Bonferroni inequalities.

---

# VI. Critical populations and exact two-player laws

## 2. Reciprocal response on two arbitrary populations

Let A and B be nonempty finite disjoint sets. Give each i in A a parameter
lambda_i>0 and each j in B a parameter mu_j>0, and set

\[
L_A=\sum_{i\in A}\lambda_i,\qquad
L_B=\sum_{j\in B}\mu_j,\qquad L=L_A+L_B.
\]

Choose h_B>max_i lambda_i and h_A>max_j mu_j. All counts start at zero; arbitrary
fixed nonnegative initial counts are covered by incorporating their group sums
in h_A,h_B. Given the history F_t, all indicators are independent, with

\[
\Pr(X_i(t)=1\mid\mathcal F_t)
 =\frac{\lambda_i}{h_B+S_B(t)},\qquad
\Pr(X_j(t)=1\mid\mathcal F_t)
 =\frac{\mu_j}{h_A+S_A(t)},
\tag{2.1}
\]

where S_A=sum_{i in A}N_i, S_B=sum_{j in B}N_j, and N_k(t+1)=N_k(t)+X_k(t).
Put x(t)=h_A+S_A(t), y(t)=h_B+S_B(t), and

\[
D(t)=L_B\log x(t)-L_A\log y(t),\qquad
\alpha=\frac{L_A}{L},\qquad \beta=\frac{L_B}{L}.
\]

### Theorem 2.1 (critical population growth and amplitude law)

There is a finite real random variable D_infinity such that, almost surely,

\[
D(t)\longrightarrow D_\infty,
\qquad \frac{x(t)y(t)}t\longrightarrow L,
\tag{2.2}
\]

and

\[
\frac{S_A(t)}{t^\alpha}\longrightarrow
C_A=L^\alpha e^{D_\infty/L},\qquad
\frac{S_B(t)}{t^\beta}\longrightarrow
C_B=L^\beta e^{-D_\infty/L}.
\tag{2.3}
\]

In particular C_A,C_B are strictly positive and finite and C_A C_B=L. For
every individual,

\[
\frac{N_i(t)}{t^\alpha}\longrightarrow
\frac{\lambda_i}{L_A}C_A\quad(i\in A),\qquad
\frac{N_j(t)}{t^\beta}\longrightarrow
\frac{\mu_j}{L_B}C_B\quad(j\in B).
\tag{2.4}
\]

The law of D_infinity has full support on the real line. Consequently the
limiting amplitudes are not deterministic. These assertions hold for every
choice of the positive parameters satisfying the probability constraints,
including L_A=L_B.

### Proof

Write U(t)=sum_{i in A}X_i(t), V(t)=sum_{j in B}X_j(t), and m_A=|A|,
m_B=|B|. Conditional independence of the two populations gives

\[
\mathbb E_t U=\frac{L_A}{y},\qquad
\mathbb E_t V=\frac{L_B}{x},\qquad
\mathbb E_t UV=\frac{L_A L_B}{xy},
\tag{2.5}
\]

and 0<=U<=m_A, 0<=V<=m_B. Within-population independence is part of the stated
model; the proof of (2.2)--(2.3) uses only these bounded increments, their means,
and the displayed cross-moment.

#### Step 1: a deterministic summability estimate

For any nondecreasing sequence z(t+1)=z(t)+W(t), z(0)>0, with
0<=W(t)<=m, one has

\[
\frac{W(t)}{z(t)^2}
\le \left(1+\frac{m}{z(0)}\right)
\left(\frac1{z(t)}-\frac1{z(t+1)}\right).
\tag{2.6}
\]

Indeed, the ratio of the left side to the telescoping difference is
(z(t)+W(t))/z(t)<=1+m/z(0), with the zero-increment case interpreted directly.
Thus the sum of the left side is bounded by
(1+m/z(0))/z(0). Apply this to (x,U) and (y,V). By conditional expectation and
Tonelli,

\[
\mathbb E\sum_t\frac{\mathbb E_tU}{x(t)^2}<\infty,
\qquad
\mathbb E\sum_t\frac{\mathbb E_tV}{y(t)^2}<\infty.
\tag{2.7}
\]

The same statements hold conditionally from any finite time, with the current
x,y replacing their initial values.

#### Step 2: cancellation of the logarithmic drift

For z>=0, |log(1+z)-z|<=z^2/2. Therefore

\[
\mathbb E_t[D(t+1)-D(t)]
=L_B\frac{\mathbb E_t U}{x}
 -L_A\frac{\mathbb E_t V}{y}+R(t)=R(t),
\]

where the leading terms cancel exactly and

\[
|R(t)|\le
\frac{L_Bm_A}{2}\frac{\mathbb E_tU}{x^2}
+\frac{L_Am_B}{2}\frac{\mathbb E_tV}{y^2}.
\tag{2.8}
\]

The drift series converges absolutely almost surely by (2.7). Also

\[
\mathbb E_t\bigl[(D(t+1)-D(t))^2\bigr]
\le 2L_B^2m_A\frac{\mathbb E_tU}{x^2}
+2L_A^2m_B\frac{\mathbb E_tV}{y^2}.
\tag{2.9}
\]

The centered martingale consequently has summable second moments and converges
in L2 and almost surely. Adding its convergent drift proves that D(t) tends to
a finite real D_infinity.

At least one of x,y is unbounded almost surely. Otherwise both integer-valued
group counts eventually stop at a finite state; at each such state the chance
of any future increment is positive and the probability of remaining there
forever is zero. A countable union over states and stopping stages excludes
this event. If exactly one of x,y diverged, D(t) would tend to positive or
negative infinity, contradicting its finite limit. Hence both diverge.

#### Step 3: the physical-time product law

Set P(t)=x(t)y(t). Its increment is

\[
\Delta P=yU+xV+UV.
\]

Equation (2.5) gives the exact conditional drift

\[
\mathbb E_t\Delta P=L+\frac{L_A L_B}{P(t)}.
\tag{2.10}
\]

This drift is bounded uniformly in time. Thus E P(t)<=C(1+t). Markov's
inequality on dyadic times and Borel--Cantelli imply, for each fixed epsilon>0,
P(t)=O(t^{1+epsilon}) almost surely. Monotonicity of P extends the dyadic bound
to all integer times.

The identities defining P and D give

\[
x=e^{D/L}P^\alpha,\qquad y=e^{-D/L}P^\beta.
\tag{2.11}
\]

Because D is bounded and max(alpha,beta)<1, choose epsilon>0 small enough that
gamma=(1+epsilon)max(alpha,beta)<1. It follows that
x(t)+y(t)=O(t^gamma) almost surely.

Since U^2<=m_A U and V^2<=m_B V,

\[
\mathbb E_t(\Delta P)^2
\le 3\left(y^2\mathbb E_tU^2+x^2\mathbb E_tV^2
                  +\mathbb E_tU^2V^2\right)
\le C(x+y+1).
\tag{2.12}
\]

In the last term use U^2V^2<=m_A m_B UV and (2.5). The centered product
martingale M_P therefore satisfies

\[
\sum_t\frac{\mathbb E_t(\Delta M_P)^2}{(t+1)^2}<\infty
\quad\hbox{almost surely}.
\]

Localization and the martingale convergence theorem show that
sum_t Delta M_P/(t+1) converges almost surely. Kronecker's lemma gives
M_P(t)/t->0. Both x,y diverge, so the last term in (2.10) tends to zero.
Cesaro averaging of (2.10) yields P(t)/t->L. Substitution in (2.11) proves
(2.3); fixed h_A,h_B do not affect the limits for S_A,S_B.

#### Step 4: individual shares

For i in A, the compensated count

\[
M_i(t)=N_i(t)-\lambda_i\sum_{s< t}\frac1{y(s)}
\]

has conditional increment variance at most lambda_i/y(t). From (2.3),
y(t)~C_B t^beta, and hence

\[
\sum_t\frac{\mathbb E_t(\Delta M_i)^2}{(t+1)^{2\alpha}}
<\infty
\]

almost surely, because beta+2alpha=1+alpha>1. Localized martingale convergence
and the generalized Kronecker lemma imply M_i(t)/t^alpha->0. Since

\[
\sum_{s< t}\frac1{y(s)}\sim
\frac{t^\alpha}{\alpha C_B}
=\frac{C_A}{L_A}t^\alpha,
\]

the first part of (2.4) follows. The other population is identical with the
roles exchanged.

#### Step 5: nondegeneracy and full support

The conditional versions of (2.7)--(2.9) imply, for current x,y>=1,

\[
\Pr\bigl(|D_\infty-D(t)|>\epsilon\mid\mathcal F_t\bigr)
\le C\left(\frac1x+\frac1y\right)
             (\epsilon^{-1}+\epsilon^{-2}).
\tag{2.13}
\]

The drift part uses Markov's inequality for its total absolute variation; the
martingale part uses its conditional L2 bound and Chebyshev's inequality.

Fix d in R and epsilon>0. Choose reachable group counts with x,y arbitrarily
large and L_B log x-L_A log y within epsilon/2 of d. This is possible by
choosing large y and rounding x=e^{d/L_B}y^{L_A/L_B} to the nearest reachable
shifted integer; the resulting logarithmic rounding error tends to zero.
Every finite sequence of individual successes and failures has positive
probability, since all probabilities in (2.1) lie strictly between zero and
one. In particular these chosen counts can be reached with positive
probability at some finite deterministic time. Make them large enough that
the right side of (2.13), with epsilon/2, is below 1/2. Conditional on that
finite event, the limit lies within epsilon of d with positive probability.
Thus every real open interval has positive D_infinity probability. This proves
full support and completes the theorem.

### Corollary 2.2 (arbitrarily asymmetric critical exponents)

On a bidirected star with d leaves in A and one center in B, take every
lambda_i=mu_j=1 and h_A,h_B>1. Then each leaf count has exponent d/(d+1), the
center has exponent 1/(d+1), and all their B-probabilities tend to zero. The
limiting leaf shares are all 1/d. The exponents can be arbitrarily close to
one and zero as the star grows. At the common reciprocal order p=1 there is
therefore no topology-independent common exponent 1/2. This does not conflict
with a common p<1 theorem: the limit p->1 and the limit t->infinity need not
commute.

### Algorithmic realization

Use the complete bipartite weak-dominance game in which player i in A receives
the number of B-actions in B by playing G and zero by playing B, and vice
versa. For i in A write q for its B-probability and use the one-sided
logarithmic regularizer

\[
h_i(q)=-\lambda_i\log q+h_Bq,\qquad 0< q\le1.
\]

After accumulated score difference S_B, FTRL minimizes
(h_B+S_B)q-lambda_i log q. Its unique minimizer is exactly
q=lambda_i/(h_B+S_B), strictly inside (0,1). The B-population uses
-mu_j log q+h_Aq. Thus (2.1) is an actual fixed-gain sampled full-information
FTRL process, not an abstract response chosen independently of a regularizer.
The regularizer is intentionally asymmetric between the two actions; no claim
about a symmetric log barrier is being made.

## 3. Exact classification of all two-player response pairs

Let f_1,f_2:N_0->(0,1) be arbitrary functions and sample independent indicators
with p_1=f_1(N_2), p_2=f_2(N_1). Monotonicity is not required in this section.
Write H_i=sum_{k>=0}f_i(k).

### Theorem 3.1 (synchronous two-player summability classification)

1. If H_1=H_2=infinity, both counts diverge almost surely.
2. If H_1< infinity and H_2=infinity, N_1 is eventually finite and
   N_2(t)/t->f_2(N_1(infinity))>0 almost surely. Interchanging the indices gives
   the opposite mixed case.
3. If H_1,H_2< infinity, almost surely exactly one count is eventually finite
   and the other has the corresponding positive linear rate. Each of these
   two alternatives has positive probability.

For nonincreasing nonsummable responses which tend to zero, case 1 entails
convergence to all G even on this even cycle. For logistic EW and for
polynomial responses of orders greater than one, case 3 is exhaustive. This
two-player exhaustiveness is stronger than a mere positive-probability
construction, but is not being generalized here to all longer even cycles.

### Proof

At a fixed count state write

\[
w_1(N_1)=\frac1{f_2(N_1)}-1,\qquad
w_2(N_2)=\frac1{f_1(N_2)}-1.
\tag{3.1}
\]

Condition on at least one success in a stage. The probabilities of increments
(1,0),(0,1),(1,1) are respectively proportional to

\[
w_1(N_1),\qquad w_2(N_2),\qquad 1.
\tag{3.2}
\]

This follows by dividing the three original probabilities p_1(1-p_2),
p_2(1-p_1),p_1p_2 by p_1p_2. Waiting stages at a fixed state are geometric with
positive success parameter, so the next nonempty stage is finite almost
surely. Countably many applications justify the infinite embedded chain.

Construct a continuous-time pair Z_1,Z_2 whose single-coordinate birth rates
are w_1(Z_1),w_2(Z_2), together with an independent Poisson clock of rate one
which increments both coordinates. Conditional on the common Poisson clock,
the two collections of single-coordinate birth clocks are independent. Until
the first explosion this process has exactly (3.2) as its jump chain.

Marginally, Z_1 is a pure-birth process with total rate w_1(k)+1=1/f_2(k), and
Z_2 has rate 1/f_1(k). Its explosion time is a sum of independent exponential
variables with the corresponding reciprocal rates as means. Such a sum is
finite almost surely exactly when the sum of its means is finite. For the
divergent direction, the Laplace product

\[
\mathbb E e^{-s\sum_k E_k/r_k}
=\prod_k(1+s/r_k)^{-1}
\]

vanishes for every s>0 whenever sum 1/r_k diverges; in the present setting
1/r_k=f_i(k)<1, so log(1+s/r_k) is bounded below by a fixed positive multiple
of 1/r_k. For the convergent direction finite expectation suffices. Thus
Z_1 explodes iff H_2< infinity, and Z_2 explodes iff H_1< infinity.

Two finite explosion times are almost surely different. The common Poisson
clock is locally finite. Between two consecutive common arrivals, the
single-coordinate pure-birth clocks are independent given the past, and a
finite pure-birth explosion time has an atomless law (the first waiting time
has a density and is independent of the remaining tail). Hence there is no
simultaneous explosion in such an interval. Explosion at a common arrival
also has probability zero, by conditioning on its independent exponential
waiting time; a single finite increment cannot itself produce infinity. A
countable union over common-arrival intervals proves the assertion.

If exactly one coordinate explodes, or if both do at distinct times, the
embedded chain stopped at the first explosion has infinitely many increments
of the first exploding coordinate and only finitely many of the other. This
is an infinite discrete jump chain, so it describes the infinite physical
stage process after insertion of its finite geometric holding times. If
neither coordinate explodes, continuous time runs to infinity and the common
Poisson clock alone makes both coordinates diverge; hence both physical
counts diverge.

When both are explosive, either can win with positive probability: choose T
so that its independent pure-birth process explodes before T with positive
probability, require no common arrivals before T, and require no single birth
of the other coordinate before T. These independent events have positive
joint probability. Finally, if N_1 eventually equals K, then the conditional
probability of an increment of N_2 eventually equals f_2(K). The bounded
martingale strong law yields N_2(t)/t->f_2(K). This proves all cases.

### Attribution boundary

The exponential-clock proof of strong reinforcement is classical Rubin
embedding, published in the appendix of Davis, *Reinforced random walk*,
Probability Theory and Related Fields 84 (1990), 203--229,
DOI 10.1007/BF01197845. It is not a newly invented principle. The content
specific to this learning process is the exact synchronous three-direction
reduction (3.2), the shared Poisson immigration, and the resulting handling of
all response pairs without discarding simultaneous updates. The proof above is self-contained. The publisher metadata and abstract of Davis were checked; access to its full text was unavailable.

## 4. Explicit critical two-player amplitude distribution

Take the exact reciprocal pair

\[
f_1(k)=\frac1{a_1+b_1k},\qquad
f_2(k)=\frac1{a_2+b_2k},
\quad a_1,a_2>1,\quad b_1,b_2>0.
\tag{4.1}
\]

Set x=N_1+a_2/b_2, y=N_2+a_1/b_1, c=1/b_1+1/b_2, B=b_1+b_2. Theorem 2.1
specializes, after a fixed rescaling of D, to

\[
D(t)=b_1\log x-b_2\log y\longrightarrow D_\infty,
\quad xy/t\longrightarrow c,
\]

\[
N_1(t)/t^{b_2/B}\longrightarrow c^{b_2/B}e^{D_\infty/B},
\qquad
N_2(t)/t^{b_1/B}\longrightarrow c^{b_1/B}e^{-D_\infty/B}.
\tag{4.2}
\]

### Theorem 4.1 (Gamma--Poisson representation)

Let T_k be the times of a rate-one Poisson process. Independently of these
times let

\[
G_1\sim\operatorname{Gamma}((a_2-1)/b_2,1),\qquad
G_2\sim\operatorname{Gamma}((a_1-1)/b_1,1),
\]

and let all E_{1k},E_{2k} be independent mean-one exponential variables. Define

\[
X=G_1+\sum_{k\ge1}e^{-b_2T_k}E_{1k},\qquad
Y=G_2+\sum_{k\ge1}e^{-b_1T_k}E_{2k}.
\tag{4.3}
\]

The sums are finite almost surely. Then

\[
D_\infty\ \stackrel{\rm law}=\ b_1\log X-b_2\log Y.
\tag{4.4}
\]

Their joint Laplace transform is

\[
\mathbb E e^{-uX-vY}
=(1+u)^{-(a_2-1)/b_2}(1+v)^{-(a_1-1)/b_1}
\exp\left\{-\int_0^\infty
\left[1-\frac1{(1+ue^{-b_2s})(1+ve^{-b_1s})}\right]ds\right\},
\tag{4.5}
\]

for u,v>=0. In particular

\[
X\sim\operatorname{Gamma}(a_2/b_2,1),\qquad
Y\sim\operatorname{Gamma}(a_1/b_1,1),\qquad
\operatorname{Cov}(X,Y)=\frac1{b_1+b_2}.
\tag{4.6}
\]

The two Gamma variables in (4.6) are generally dependent. Replacing them by
independent Gamma variables would discard the proved joint dependence. An independent-Gamma ratio formula cannot be inferred from the marginal distributions; the amplitude law is specified by the joint transform.

### Proof

For (4.1), the rates in (3.1) are

\[
w_1(k)=a_2-1+b_2k,\qquad w_2(k)=a_1-1+b_1k.
\]

In continuous embedding time s, normalize the two weights by b_2 and b_1.
Each initial normalized population is a linear pure-birth family: a family
whose current mass is z jumps by one at rate bz. Each common Poisson arrival
starts one additional mass-one family in each coordinate. Conditional on the
arrival times, all family birth clocks in the two coordinates are independent.

For a linear pure-birth family starting with mass theta>0, the normalized mass
e^{-bs}Z(s) is an L2-bounded martingale and has Gamma(theta,1) limit. One direct
verification uses the negative-binomial generating function of its integer
increment K(s):

\[
\mathbb E z^{K(s)}
=\left(\frac{e^{-bs}}{1-(1-e^{-bs})z}\right)^\theta.
\]

Substitution z=exp(-u e^{-bs}) gives the limiting Laplace transform
(1+u)^{-theta}; the elementary first and second moments give L2 boundedness.
For a mass-one family the limit is mean-one exponential. The following
argument justifies the infinite-family passage, including almost-sure and L1
convergence. For either coordinate, write b for its birth parameter and theta
for its initial mass, and let Z_b(s) be the total unnormalized mass of all its
families at embedding time s. This marginal process jumps from z to z+1 at
rate bz+1. It is nonexplosive, since its successive mean holding times have a
divergent harmonic sum. Put M_b(s)=e^{-bs}Z_b(s). Its conditional first-moment
identity is

\[
\mathbb E[M_b(t)\mid\mathcal F_s]
=M_b(s)+\int_s^t e^{-bu}\,du\quad(t\ge s).
\tag{4.8}
\]

Thus M_b is a nonnegative right-continuous submartingale with
E M_b(s)=theta+(1-e^{-bs})/b<=theta+1/b. The submartingale convergence theorem
gives a finite almost-sure limit M_b(infinity), with expectation at most
theta+1/b. On one probability-one event, every individual family's normalized
birth martingale converges; only countably many families are involved. For
each finite K, positivity of all family masses then yields

\[
M_b(\infty)\ge G+\sum_{k=1}^K e^{-bT_k}E_k.
\]

The series on the right, as K increases, has expectation
theta+integral_0^infinity e^{-bu}du=theta+1/b, by the Poisson first-moment
formula and the mean-one immigrant marks. It is consequently finite almost
surely and in L1. Denote its limit by X_b. Monotone passage in K gives
M_b(infinity)>=X_b almost surely. Fatou's lemma and the preceding expectation
identity imply

\[
\mathbb E M_b(\infty)\le\theta+1/b=\mathbb E X_b.
\]

The two random variables are therefore equal almost surely. Since M_b(s)
converges almost surely to X_b and its expectations converge to E X_b,
nonnegativity gives convergence in L1 as well (the elementary Scheffe
argument). For completeness, the expected normalized contribution at any
time t>=S from families immigrating after S is
integral_S^t e^{-bu}du<=e^{-bS}/b. This is a uniform L1 tail bound, so truncating
the immigration calendar at S is also justified. Applying this reasoning to
the two coordinates on their common probability space proves (4.3) jointly;
the shared arrival times do not require or imply independence of the limits.

Consequently in embedding time

\[
e^{-b_2s}N_1(s)\to X,\qquad
e^{-b_1s}N_2(s)\to Y
\quad\hbox{almost surely}.
\]

Both limits are positive because the initial Gamma families are positive.
The fixed shifts in x,y are negligible. The embedding-time terms cancel in
b_1 log x-b_2 log y, giving (4.4). This limit depends on the embedded count
sequence, so insertion of the original empty stages does not change it.

The Poisson Laplace functional and the independent Gamma initial families
give (4.5). At v=0 the integral equals log(1+u)/b_2; the analogous identity
holds at u=0, yielding the marginal laws in (4.6). The covariance comes only
from common immigration times. Its value is
integral_0^infinity e^{-(b_1+b_2)s}E(E_1E_2)ds=1/(b_1+b_2).

When b_1=b_2=b, the integral in (4.5) is explicitly

\[
\frac1b\frac{u\log(1+u)-v\log(1+v)}{u-v}
\quad(u\ne v),
\]

with continuous value [log(1+u)+u/(1+u)]/b at u=v. This supplies a directly
computable transform without assuming an independent-Gamma ratio law.

### Corollary 4.2 (exact moment boundary for the critical amplitude)

For every real q,

\[
\mathbb E e^{qD_\infty}<\infty
\quad\Longleftrightarrow\quad
-\frac{a_2}{b_1b_2}< q<\frac{a_1}{b_1b_2}.
\tag{4.7}
\]

Both boundary moments diverge. In particular the positive-moment threshold
of the first random amplitude in (4.2) is a_1(b_1+b_2)/(b_1b_2), and that
of the second is a_2(b_1+b_2)/(b_1b_2).

*Proof.* If q>0, the integrand is X^{b_1q}Y^{-b_2q}. All positive moments of
X are finite, while a Gamma(a_1/b_1,1) variable Y has finite negative moment
of order s exactly when s< a_1/b_1. Whenever b_2q< a_1/b_1, choose h>1 with
hb_2q< a_1/b_1 and use Holder's inequality; the remaining X exponent is
positive and finite. Conversely X>=G_1, and G_1 is independent of Y, so

\[
\mathbb E[X^{b_1q}Y^{-b_2q}]
\ge\mathbb E[G_1^{b_1q}]\,\mathbb E[Y^{-b_2q}]=\infty
\]

at and beyond the endpoint. The first factor is finite and strictly
positive. For q<0 exchange X,Y and use the independence of G_2 and X.
The case q=0 is immediate. Substitute q/B and -q/B for the two amplitudes.

The moment statement concerns the limiting random amplitude, not the finite
time count moment or the hitting-time moment. Interchanging t->infinity
with an expectation would require separate uniform-integrability evidence.

---

# VII. Complete cyclic learning results

The following paper is included with its complete local definitions, proofs, and references. Its local statements are not enlarged by the graph extensions.

# Regularizer-dependent waiting times in cyclic learning games

## Abstract

Almost-sure convergence of a learning process need not give an integrable time to approach its limit. We study this distinction in finite directed-cycle games with two actions per player and payoffs in \(\{0,1\}\). Sampled full-information exponential weights converges almost surely on every odd cycle, from every interior initialization and every positive constant learning-rate vector, to a non-strict pure equilibrium with nonmaximal equalizing-payoff support. Every player still chooses its other action infinitely often. For three players, all finite count and fixed-accuracy times have explicit matching power tails and exact positive-moment thresholds. On every longer odd cycle, each nontrivial fixed strategy-accuracy time is almost surely finite but has no finite positive moment. We then change the response to accumulated payoffs. For positive nonincreasing responses comparable to powers \((1+k)^{-p_i}\), \(p_i>1\), every odd cycle instead has matching stretched-exponential hitting-time tails, with an explicit exponent determined by alternating products of the \(p_i\). This includes constant-gain Tsallis FTRL; half-Tsallis regularization gives exponent \(1/7\) on the same five-player game where exponential weights has no positive accuracy-time moment. The classification persists under predictable gains bounded above and below; an explicit gain construction shows why the upper bound matters. Finally, for sampled exponential weights in any finite game with a weakly dominant action for each player, a classical loss budget yields an exponential-moment bound for cumulative Nash payoff error and a certificate for permanent approximate equilibrium. Thus the same five-player process has exponentially controlled Nash-accuracy time despite infinite moments for distance to its selected equilibrium. The results separate convergence, effective regularization, and the performance metric within a common stochastic learning model.

## 1. Question, contribution, and scope

D'Andrea, Gensbittel, and Renault [DGR26] study exponential weights driven by realized opponent actions. Their Definition 3 introduces Nash equilibria with equalizing payoffs (NEEP). After Example 6 and again in Section 7, item 1, they ask whether limiting NEEP must have maximal support and whether a non-strict pure equilibrium can occur as a limit. We answer these questions using the cyclic games below. Our quantitative results concern approach to their non-strict equilibrium, a different time and game class from the eventual-absorption question for strong coordination games in that paper.

The main separation already holds in one five-player game, with every learning rate equal to \(1\) and every initial \(B\)-probability equal to \(1/2\). For every fixed \(0\lt \varepsilon\lt 1/2\), its time \(T_\varepsilon\) to enter the \(\varepsilon\)-neighborhood of the limiting strategy profile is almost surely finite, yet

\[
\mathbb E[T_\varepsilon^s]=\infty\qquad\text{for every }s>0.
\]

The game, initial state, learning rates, and accuracy are fixed in this assertion. The conclusion does not arise by taking a worst case over an instance family whose parameters deteriorate with time.

There is a sharp contrast within the odd-cycle family. With three players, every fixed nontrivial accuracy has a positive, explicitly computable moment threshold. With five or more players, every such threshold is zero. The proof identifies two mechanisms. A two-layer shadow process produces a geometric count and hence matching power-tail bounds in three players. Four distinct consecutive vertices allow one rare prefix to create an exponentially long accumulation phase, which then creates a doubly exponentially long waiting phase.

The choice of regularizer changes this waiting-time class within the same game. Section 7 proves a matching theorem for every odd length \(n=2m+1\) and polynomial response exponent vector. For a common exponent \(p>1\), every nontrivial fixed-accuracy time has

\[
\Pr(T_\varepsilon>t)=\exp\{-\Theta(t^{1/(1+p+\cdots+p^m)})\}.
\]

An alternating triangular shadow yields the upper bound, while a sequence of weighted growth windows realizes the same exponent from below. Standard Tsallis regularizers give this response class. Bounded predictable gains preserve the exponent, whereas unbounded gains can make the very same Tsallis choice map reproduce logistic EW responses exactly. The theorem is therefore about effective responses to accumulated counts, with explicit algorithmic instances, rather than a ranking based only on regularizer names.

The error criterion is equally consequential. Section 8 distinguishes distance to the specified all-\(G\) limit from unilateral Nash payoff gains. It proves a positive exponential moment for permanent Nash-accuracy time in the cyclic model and, with an explicit initialization-dependent constant, throughout the class of finite weak-dominance games. This positive result uses the classical zero-loss Hedge potential; the present contribution is its explicit combination with a compensator estimate and a monotone normalized-gap certificate. It does not reinterpret the heavy strategy-distance tail as a lower bound on approximate-Nash computation.

All time-tail comparisons use constants that may depend on the fixed game parameters and accuracy. A statement \(\Pr(T>t)=\Theta(t^{-\alpha})\) means matching upper and lower positive constant bounds for all sufficiently large integer \(t\). We do not assert convergence of \(t^\alpha\Pr(T>t)\), regular variation, or a sharp logarithmic-tail exponent. We do not classify all even-cycle trajectories or games on arbitrary graphs.

## 2. The game and the sampled update

Fix \(n\ge3\). Player indices are interpreted modulo \(n\). Every player has actions \(G,B\), with payoffs

\[
u_i(G,a_{-i})=\mathbf1\{a_{i+1}=B\},\qquad
u_i(B,a_{-i})=0.
\]

Thus \(G\) weakly dominates \(B\), and strictly improves on it exactly when the successor chooses \(B\). The game is generally not zero-sum, common-payoff, or a strong coordination game.

At stage \(t=0,1,\ldots\), let \(\mathcal F_t\) contain the pre-stage history. Players sample actions independently conditional on \(\mathcal F_t\) using their current mixed strategies. After observing the realized opponents' actions, player \(i\) updates the weights of **both** own actions:

\[
w_i^{t+1}(a)=w_i^t(a)\exp\{\eta_i u_i(a,a_{-i}(t))\},
\qquad
p_i^t(a)=\frac{w_i^t(a)}{w_i^t(G)+w_i^t(B)}.
\]

Until Section 6, \(\eta_i>0\) is constant. The initial weights are positive. Write

\[
q_i=p_i^0(B)\in(0,1),\qquad
c_i=\frac{1-q_i}{q_i}>0,\qquad
X_i(t)=\mathbf1\{a_i(t)=B\},\qquad
N_i(t)=\sum_{s=0}^{t-1}X_i(s).
\]

Taking the ratio of the two weight updates gives the exact identity

\[
p_i^t(B)=f_i(N_{i+1}(t)),\qquad
f_i(k)=\frac1{1+c_i e^{\eta_i k}}.
\tag{2.1}
\]

Each \(f_i\) is strictly decreasing, takes values in \((0,1)\), and is summable over the nonnegative integers. In particular,

\[
q_i e^{-\eta_i k}\le f_i(k)\le c_i^{-1}e^{-\eta_i k}.
\tag{2.2}
\]

The process can be constructed with mutually independent uniforms \(U_i(t)\), setting \(X_i(t)=\mathbf1\{U_i(t)\le p_i^t(B)\}\). This representation will specify the shadow couplings below. It is a realized-action, full-information update; it is neither expected-payoff deterministic dynamics nor a bandit update.

All hitting times count **completed stages**:

\[
\tau_i(K)=\inf\{t\ge0:N_i(t)\ge K\},\quad K\ge1,
\qquad
T_\varepsilon=\inf\{t\ge0:\max_i p_i^t(B)\le\varepsilon\}.
\tag{2.3}
\]

We use \(\inf\varnothing=\infty\). Thus \(\tau_i(1)=1\) if player \(i\) chooses \(B\) at stage zero. Since all \(p_i^t(B)\) are nonincreasing, \(T_\varepsilon\) is also the first time from which its accuracy condition holds permanently. For two actions, \(p_i^t(B)\) is the total-variation distance of player \(i\)'s strategy from pure \(G\).

## 3. Odd cycles select a nonmaximal-support equilibrium

### 3.1. Two probability facts

**Lemma 3.1 (counting facts).** Let \(X_t\in\{0,1\}\) be adapted to \(\mathcal F_{t+1}\), and put \(p_t=\mathbb E[X_t\mid\mathcal F_t]\) and \(N(t)=\sum_{s\lt t}X_s\). Almost surely,

\[
\frac{N(t)-\sum_{s\lt t}p_s}{t}\longrightarrow0.
\tag{3.1}
\]

Moreover, on the event \(\sum_t p_t\lt \infty\), the count \(\sum_tX_t\) is finite almost surely.

*Proof.* The differences \(D_t=X_t-p_t\) are bounded martingale differences. The martingale series \(\sum_t D_t/(t+1)\) has bounded second moments, because \(\sum_t\mathbb E[D_t^2]/(t+1)^2\lt \infty\), and therefore converges almost surely. Kronecker's lemma gives (3.1).

For the second claim, fix an integer \(m\ge1\) and let \(A_t=\sum_{s\lt t}p_s\). Then

\[
\mathbb E\sum_{t\ge0}X_t\mathbf1\{A_t\le m\}
=\mathbb E\sum_{t\ge0}p_t\mathbf1\{A_t\le m\}\le m+1.
\]

The pathwise bound follows since \(A_t\) is nondecreasing and each increment is at most one. The displayed count is finite almost surely. On \(\sum_t p_t\le m\), it is the full count. Taking the union over \(m\) proves the claim. \(\square\)

### 3.2. The parity mechanism

**Theorem 3.2 (odd-cycle convergence).** For every odd \(n\ge3\), every \(q\in(0,1)^n\), and every \(\eta\in(0,\infty)^n\), almost surely, for every player \(i\),

\[
N_i(t)\longrightarrow\infty,\qquad
p_i^t(B)\longrightarrow0,\qquad
\frac{N_i(t)}t\longrightarrow0.
\tag{3.2}
\]

Thus the mixed strategies converge to all \(G\), but each player chooses \(B\) infinitely many times.

*Proof.* Work on a common probability-one event where Lemma 3.1 holds for all finitely many players. Suppose \(N_j(\infty)\lt \infty\). Because it is an integer-valued nondecreasing count, \(N_j(t)\) is eventually a finite constant \(k\). Hence

\[
p_{j-1}^t(B)\longrightarrow f_{j-1}(k)=:r>0.
\]

By (3.1) and Cesaro averaging, \(N_{j-1}(t)/t\to r\). For sufficiently large \(t\), (2.2) therefore gives

\[
p_{j-2}^t(B)\le c_{j-2}^{-1}\exp(-\eta_{j-2}rt/2).
\]

This sequence is summable, so Lemma 3.1 implies \(N_{j-2}(\infty)\lt \infty\). Finiteness consequently propagates backward by two vertices. When \(n\) is odd, these steps visit every vertex. A finite count would therefore make all counts finite, contradicting the positive linear rate of its predecessor. All counts diverge. Identity (2.1) now gives \(p_i^t(B)\to0\), and a second use of (3.1) and Cesaro averaging yields \(N_i(t)/t\to0\). \(\square\)

The qualitative argument has a useful abstraction. Suppose instead that the conditional marginal probabilities are \(f_i(N_{i+1}(t))\), where each \(f_i:\mathbb N_0\to(0,1)\) is nonincreasing and summable. The conclusions of Theorem 3.2 still hold on every odd cycle. Indeed, a finite successor count makes the predecessor frequency positive, and positive linear successor growth makes \(\sum_t f_i(\lfloor at\rfloor)\) finite for every \(a>0\): each integer value is repeated only a bounded number of times. The same parity argument applies. Conditional independence between players is not needed for this qualitative abstraction; the quantitative shadow constructions use the stronger sampling model of Section 2.

### 3.3. Equilibrium support and the even-cycle boundary

Recall that a NEEP is a Nash equilibrium \(p\) for which, for each player, any two actions in that player's support have equal payoff at every pure opponent profile in the opponents' support [DGR26, Definition 3]. Support inclusion means coordinatewise inclusion of the players' action supports.

**Proposition 3.3 (non-strict, nonmaximal-support limit).** The all-\(G\) profile is a non-strict pure NEEP. Its support is properly contained in the support of another NEEP. Consequently, Theorem 3.2 supplies almost-sure limits of the kind asked about in [DGR26, Section 7, item 1].

*Proof.* If every successor plays \(G\), both own actions give payoff zero. All \(G\) is therefore Nash and non-strict; the equalizing condition is vacuous on singleton supports. Now let one player \(j\) mix with any \(B\)-probability in \((0,1)\), with all others playing \(G\). Player \(j\) is indifferent because its successor plays \(G\). Its predecessor obtains a strictly positive expected payoff from \(G\) and zero from \(B\), so its prescribed pure action is optimal. Every remaining player is indifferent between its two actions and is prescribed \(G\). This is a Nash equilibrium. The only player with two supported actions is \(j\), and these actions both give zero against the sole supported action of its successor; the NEEP condition follows. Its support strictly contains the all-\(G\) support. \(\square\)

**Proposition 3.4 (even cycles need not select all \(G\)).** For every even \(n\ge4\), every interior initial state, and every positive constant learning-rate vector, each of the two alternating parity patterns has a positive-probability realization in which one parity never chooses \(B\), while every player of the other parity has a positive asymptotic \(B\)-frequency. In particular, the universal almost-sure all-\(G\) conclusion does not extend to even cycles.

*Proof.* Fix a parity class \(A\), and let \(C\) be its complement. Under an auxiliary law, force every player in \(A\) always to choose \(G\); players in \(C\) then choose \(B\) independently across stages with their constant probabilities \(q_j\), because their successors lie in \(A\). For each \(i\in A\), its successor count grows linearly almost surely, so \(\sum_t f_i(N_{i+1}(t))\lt \infty\). Consequently

\[
W_\infty=\prod_{t\ge0}\prod_{i\in A}(1-f_i(N_{i+1}(t)))>0
\]

almost surely under that auxiliary law. For every finite horizon, multiplying the probabilities of the forced actions gives the original probability of the same free trajectory and no \(B\) in \(A\). Bounded convergence shows that the original probability of never choosing \(B\) in \(A\) is \(\mathbb E W_\infty>0\). The auxiliary strong-law event has probability one and still has full measure under this positive weighted subprobability law. On this event, the \(C\)-frequencies equal their positive initial probabilities, and their strategies never become pure \(G\). Interchanging \(A\) and \(C\) proves the other pattern. \(\square\)

This proposition asserts positive probability of the two patterns, not that they exhaust all even-cycle trajectories.

## 4. Exact moment thresholds for three players

Throughout this section \(n=3\) and the learning rates are constant.

### 4.1. A two-layer shadow count

**Lemma 4.1 (geometric shadow tail).** Let \(a,b\in(0,1)\), \(\lambda>0\), and

\[
g(m)=\left(1+\frac{1-a}{a}e^{\lambda m}\right)^{-1}.
\]

Let \(X_2(t)\) be iid Bernoulli\((b)\), let \(M_2(t)=\sum_{s\lt t}X_2(s)\), and, conditionally on this sequence, let \(X_1(t)\) be independent Bernoulli\((g(M_2(t)))\), generated from another independent sequence of uniforms. Put \(Z=\sum_{t\ge0}X_1(t)\) and

\[
r=\frac{a(1-b)}{b+a(1-b)}\in(0,1).
\]

Then \(Z\lt \infty\) almost surely, and \(\Pr(Z\ge k)\sim C_Zr^k\) for a finite strictly positive constant \(C_Z\). For every \(\delta,\nu>0\),

\[
\mathbb E\exp(-\delta t e^{-\nu Z})
=O(t^{-\log(1/r)/\nu}).
\tag{4.1}
\]

*Proof.* Partition stages into blocks with \(M_2=m\), including the final stage in each block at which \(X_2=1\). Inclusion of this final stage is necessary because \(X_1\)'s probability uses the count at the beginning of the stage. The block lengths \(L_m\) are independent geometric\((b)\) variables on \(\{1,2,\ldots\}\). If \(Y_m\) counts the \(X_1=1\) events in block \(m\), then conditionally on \(L_m\), it is Binomial\((L_m,g(m))\). Distinct blocks use disjoint independent uniforms; their boundaries depend only on the second sequence. Thus the \(Y_m\) are independent, and

\[
Z=\sum_{m\ge0}Y_m,\qquad
\mathbb E Z=\frac1b\sum_{m\ge0}g(m)\lt \infty.
\]

Write \(g_m=g(m)\), \(D_m=b+(1-b)g_m\), and \(r_m=(1-b)g_m/D_m\). The generating function, in its finite domain, is

\[
G_m(z)=\mathbb E[z^{Y_m}]
=\frac{b(1-g_m+g_mz)}{1-(1-b)(1-g_m+g_mz)}.
\tag{4.2}
\]

Expansion gives

\[
\Pr(Y_m=0)=\frac{b(1-g_m)}{D_m},\qquad
\Pr(Y_m\ge k)=\frac{g_m}{D_m}r_m^{k-1}\quad(k\ge1).
\tag{4.3}
\]

Strict decrease of \(g_m\) implies \(r_0=r>r_1>r_2>\cdots\). Let \(W=\sum_{m\ge1}Y_m\), and choose \(z_*\) strictly between \(1/r\) and \(1/r_1\). All \(G_m(z_*)\), \(m\ge1\), are finite, and \(G_m(z_*)=1+O(g_m)\). Independence, summability of \(g_m\), and monotone convergence yield

\[
\mathbb E[z_*^W]=\prod_{m\ge1}G_m(z_*)\lt \infty.
\]

Since \(Y_0\) and \(W\) are independent,

\[
\Pr(Z\ge k)
=\frac{g_0}{D_0}r^{k-1}
\mathbb E[r^{-W};W\le k-1]+\Pr(W\ge k).
\]

The last term is \(o(r^k)\), by the \(z_*\)-moment, and the truncated expectation tends to the finite positive value \(\mathbb E r^{-W}\). Thus

\[
C_Z=\frac{g_0}{D_0r}\mathbb E r^{-W}\in(0,\infty).
\]

In particular, \(\Pr(Z=k)\le Cr^k\) for all \(k\ge0\). To prove (4.1), split the resulting geometric sum at \(k_0=\lfloor\log(t)/\nu\rfloor\). The terms \(k\ge k_0\) sum to \(O(r^{k_0})\). Writing \(k=k_0-j\) for the remaining terms bounds them by

\[
r^{k_0}\sum_{j\ge1}r^{-j}\exp(-\delta e^{\nu j})=O(r^{k_0}).
\]

The series converges because the last exponential decays faster than any geometric sequence. Finally \(r^{k_0}=\Theta(t^{-\log(1/r)/\nu})\). \(\square\)

### 4.2. The first occurrence of an action

**Theorem 4.2 (first-action tail).** Let \(T=\tau_3(1)\), and set

\[
r=\frac{q_1(1-q_2)}{q_2+q_1(1-q_2)},\qquad
\alpha=\frac{\log(1/r)}{\eta_3}.
\]

Then \(\Pr(T>t)=\Theta(t^{-\alpha})\). For \(s>0\), \(\mathbb E[T^s]\lt \infty\) if and only if \(s\lt \alpha\); the critical moment \(s=\alpha\) diverges.

*Upper bound.* Force player 3 to play \(G\) in a shadow process, and continue players 1 and 2 with their independent uniforms. Player 2 then has constant \(B\)-probability \(q_2\). Let \(\widetilde N_1\) be the shadow count and \(Z=\widetilde N_1(\infty)\). Lemma 4.1 applies with \(a=q_1\), \(b=q_2\), and \(\lambda=\eta_1\). Using a fresh independent sequence \(U_3\), stop the shadow at the first stage satisfying \(U_3(t)\le f_3(\widetilde N_1(t))\). Before that stage, the construction exactly reproduces the original game. Consequently, conditional on the whole shadow trajectory,

\[
\Pr(T>t\mid\text{shadow})
=\prod_{s=0}^{t-1}(1-f_3(\widetilde N_1(s)))
\le\exp(-t f_3(Z)).
\]

By (2.2), \(f_3(Z)\ge q_3e^{-\eta_3Z}\). Equation (4.1) proves the upper bound.

*Lower bound.* Let \(H_k\) be the event that player 1 accumulates \(k\) occurrences of \(B\) before either player 2 or player 3 first chooses \(B\). Simultaneous occurrences involving player 2 or 3 count as failure. At count state \((m,0,0)\), the probabilities of a self-loop and a successful advance to \((m+1,0,0)\) are

\[
s_m=(1-q_1)(1-q_2)(1-f_3(m)),\qquad
v_m=q_1(1-q_2)(1-f_3(m)).
\]

Allowing any number of self-loops, the probability of advancing before failure is \(a_m=v_m/(1-s_m)\). For \(d=q_2+q_1(1-q_2)\),

\[
\frac{a_m}{r}
=\frac{1-f_3(m)}{1+[(1-q_1)(1-q_2)/d]f_3(m)}.
\]

All factors are positive. Summability of \(f_3\) makes their infinite product positive: for all sufficiently large \(m\), the absolute value of the logarithm of the displayed factor is bounded by a constant times \(f_3(m)\); the remaining product is finite and positive. Thus, for some \(C_H>0\),

\[
C_Hr^k\le\Pr(H_k)=\prod_{m=0}^{k-1}a_m\le r^k.
\tag{4.4}
\]

On \(H_k\), let \(\sigma_k\) be the time of reaching \((k,0,0)\). At every later stage the \(B\)-probability of player 3 is at most \(f_3(k)\), since \(N_1\) cannot decrease. It follows that

\[
\Pr(T>t)\ge\Pr(H_k)(1-f_3(k))^t.
\tag{4.5}
\]

To justify this bound with a random \(\sigma_k\), split \(H_k\) into \(\{\sigma_k\ge t\}\) and its complement. On the first event survival to \(t\) is already assured. On the second, condition at each finite value of \(\sigma_k\), and successively bound the remaining \(t-\sigma_k\) survival probabilities by \(1-f_3(k)\). Their product is at least \((1-f_3(k))^t\).

For sufficiently large \(t\), choose

\[
k=\left\lceil\frac{\log t+\log(2/c_3)}{\eta_3}\right\rceil.
\]

Then \(f_3(k)\le1/(2t)\), while \(r^k=\Theta(t^{-\alpha})\). The last factor in (4.5) is bounded below by a positive constant, proving the lower bound. For a nonnegative integer-valued time, finiteness of its \(s\)-moment is equivalent to convergence of \(\sum_{t\ge1}t^{s-1}\Pr(T>t)\). The matching tails give the stated criterion, including divergence at equality. \(\square\)

### 4.3. Arbitrary count thresholds

**Theorem 4.3 (finite-count tail).** For \(i\in\{1,2,3\}\) and \(K\ge1\), define

\[
b_i(K)=f_{i-1}(K-1),\qquad
r_i(K)=\frac{q_{i+1}(1-b_i(K))}
{b_i(K)+q_{i+1}(1-b_i(K))},
\]

\[
\alpha_i(K)=\frac{\log(1/r_i(K))}{\eta_i}
=\frac1{\eta_i}\log\left(1+\frac{b_i(K)}{q_{i+1}(1-b_i(K))}\right).
\tag{4.6}
\]

Then

\[
\Pr(\tau_i(K)>t)=\Theta(t^{-\alpha_i(K)}),\qquad
\mathbb E[\tau_i(K)^s]\lt \infty\ \Longleftrightarrow\ 0\lt s\lt \alpha_i(K).
\tag{4.7}
\]

*Proof.* By cyclic symmetry take \(i=3\), and put \(b=f_2(K-1)\). At all stages before \(\tau_3(K)\), \(N_3\le K-1\), so player 2's actual \(B\)-probability is at least \(b\). Using the same \(U_1,U_2\) as in the original process, define a shadow process by

\[
\widetilde X_2(t)=\mathbf1\{U_2(t)\le b\},\qquad
\widetilde X_1(t)=\mathbf1\{U_1(t)\le f_1(\widetilde N_2(t))\}.
\]

Stage by stage, until the actual hitting time,

\[
N_2(t)\ge\widetilde N_2(t),\qquad
N_1(t)\le\widetilde N_1(t)\le Z:=\widetilde N_1(\infty).
\tag{4.8}
\]

The second comparison reverses direction because \(f_1\) decreases. Lemma 4.1 applies to \(Z\) with \(a=q_1\) and success probability \(b\). This random variable depends only on \(U_1,U_2\), so it is independent of the entire \(U_3\) sequence.

Before \(\tau_3(K)\), the actual probability of \(B_3\) is at least \(P=f_3(Z)\). Let \(S_K(P)\) be the number of completed stages required for \(K\) successes in \(\mathbf1\{U_3(t)\le P\}\). Pathwise, \(\tau_3(K)\le S_K(P)\): otherwise all \(K\) auxiliary successes before \(S_K(P)\) would also be actual successes, a contradiction. Conditional on \(Z\), this is a negative-binomial waiting time and

\[
\begin{aligned}
\Pr(S_K(P)>t\mid Z)
&=\Pr(\operatorname{Binomial}(t,P)\le K-1\mid Z)\\
&\le e^{K-1}\exp(-(1-e^{-1})tP).
\end{aligned}
\tag{4.9}
\]

The inequality is Markov's inequality for the exponential of minus the binomial count, followed by \(1-x\le e^{-x}\). Since \(P\ge q_3e^{-\eta_3Z}\), Lemma 4.1 proves the upper bound in (4.7). The stopped comparisons in (4.8) are never assumed after the actual hitting time.

For the lower bound, require that only player 3 chooses \(B\) in each of the first \(K-1\) stages. This finite prefix has probability

\[
\prod_{m=0}^{K-2}q_3(1-q_1)(1-f_2(m))>0,
\]

with empty product one if \(K=1\). At its end the counts are \((0,0,K-1)\), and the current \(B\)-probabilities are exactly \((q_1,b,q_3)\). The process from that state has the same update rule, with these new initial probabilities and unchanged learning rates. Its remaining time to the next \(B_3\) therefore has the tail from Theorem 4.2, with precisely exponent \(\alpha_3(K)\). Multiplication by the positive prefix probability and a deterministic time shift give the matching lower bound. The moment criterion follows from the same tail-sum argument. \(\square\)

### 4.4. The complete accuracy time

For \(\varepsilon\in(0,1)\), put

\[
K_i(\varepsilon)=\min\{k\ge0:f_{i-1}(k)\le\varepsilon\},\qquad
I_\varepsilon=\{i:K_i(\varepsilon)\ge1\}.
\tag{4.10}
\]

All these integers are finite. A coordinate with \(K_i=0\) already satisfies its accuracy requirement at time zero.

**Theorem 4.4 (precision-time classification in three players).** If \(I_\varepsilon\) is empty, \(T_\varepsilon=0\). Otherwise, define

\[
\alpha_\varepsilon=\min_{i\in I_\varepsilon}\alpha_i(K_i(\varepsilon))>0.
\]

Then

\[
\Pr(T_\varepsilon>t)=\Theta(t^{-\alpha_\varepsilon}),\qquad
\mathbb E[T_\varepsilon^s]\lt \infty\ \Longleftrightarrow\ 0\lt s\lt \alpha_\varepsilon.
\tag{4.11}
\]

For each fixed interior initial state and positive constant learning-rate vector,

\[
\alpha_\varepsilon=\Theta(\varepsilon)\qquad(\varepsilon\downarrow0).
\tag{4.12}
\]

*Proof.* By monotonicity and (2.1), when \(I_\varepsilon\ne\varnothing\),

\[
T_\varepsilon=\max_{i\in I_\varepsilon}\tau_i(K_i(\varepsilon)).
\]

The tail of this maximum is bounded below by the largest individual tail and above by the sum of the tails. No independence of hitting times is used. Theorem 4.3 gives (4.11), including the critical divergence.

For sufficiently small \(\varepsilon\), all \(K_i\) are positive. Let \(b_i=f_{i-1}(K_i-1)\). Minimality of \(K_i\) and the one-step logistic relation imply

\[
\varepsilon\lt b_i\le
\frac{e^{\eta_{i-1}}\varepsilon}
{1-\varepsilon+e^{\eta_{i-1}}\varepsilon}.
\]

Therefore (4.6) yields

\[
\frac1{\eta_i}\log\left(1+\frac{\varepsilon}{q_{i+1}(1-\varepsilon)}\right)
\le\alpha_i(K_i)
\le\frac1{\eta_i}\log\left(1+
\frac{e^{\eta_{i-1}}\varepsilon}{q_{i+1}(1-\varepsilon)}\right).
\tag{4.13}
\]

Both bounds are positive constant multiples of \(\varepsilon\) for fixed parameters. Taking the minimum over three coordinates proves (4.12). \(\square\)

In particular, for every \(s>0\) and every fixed choice of positive learning rates and interior initial state, all sufficiently high accuracies have \(\mathbb E[T_\varepsilon^s]=\infty\). Making a constant learning rate arbitrarily small does not guarantee a finite mean time for every requested accuracy.

**Example 4.5 (a critical first moment).** For \(q_1=q_2=q_3=1/2\), a common rate \(\eta>0\), and \(0\lt \varepsilon\lt 1/2\),

\[
K=\left\lceil\eta^{-1}\log\frac{1-\varepsilon}{\varepsilon}\right\rceil,
\qquad
\alpha_\varepsilon=\eta^{-1}\log(1+2e^{-\eta(K-1)}).
\]

In particular, \(\eta=\log3\) and \(\varepsilon=1/4\) give \(K=1\) and \(\alpha_\varepsilon=1\). The accuracy time has infinite mean, while all its moments of orders strictly between zero and one are finite. Integer thresholds can make \(\alpha_\varepsilon/\varepsilon\) oscillate; (4.12) does not assert a limiting ratio.

## 5. Four distinct vertices destroy every positive moment

### 5.1. A logarithmic tail lower bound

**Theorem 5.1 (four-vertex trapping).** Let \(n\ge4\). For each player \(i\), set

\[
\beta_i=q_{i+3}\prod_{j\notin\{i+2,i+3\}}(1-q_j),\qquad
\gamma_i=\frac{-\log\beta_i}{\eta_{i+2}}.
\tag{5.1}
\]

There exist \(C_i>0\) and \(t_i\lt \infty\), depending on the fixed parameters, such that

\[
\Pr(\tau_i(1)>t)\ge C_i(\log t)^{-\gamma_i}
\qquad(t\ge t_i).
\tag{5.2}
\]

Hence \(\mathbb E[\tau_i(1)^s]=\infty\) for every \(s>0\). For even cycles this assertion allows \(\Pr(\tau_i(1)=\infty)>0\); almost-sure finiteness on odd cycles follows from Theorem 3.2.

*Proof.* By cyclic relabeling it suffices to take \(i=1\). The vertices \(1,2,3,4\) are distinct. Write

\[
\beta=q_4\prod_{j\notin\{3,4\}}(1-q_j)\in(0,1).
\]

**The prefix.** For \(k\ge1\), let \(E_k\) be the event that at each of the first \(k\) stages only player 4 chooses \(B\). At its end \(N_4(k)=k\) and all other counts vanish. Only player 3's mixed strategy changes along this prefix. Thus

\[
\Pr(E_k)=\beta^k\prod_{r=0}^{k-1}(1-f_3(r))\ge A\beta^k,
\tag{5.3}
\]

where the following explicit constant is valid:

\[
A=\exp\left(-\frac1{c_3(1-e^{-\eta_3})}\right)>0.
\]

Indeed, the infinite product equals \(\prod_{r\ge0}(1+c_3^{-1}e^{-\eta_3r})^{-1}\), and \(\log(1+x)\le x\) proves the bound.

**The accumulation window.** Put

\[
x_k=f_3(k),\qquad
m_k=\left\lfloor\frac1{2x_k}\right\rfloor.
\tag{5.4}
\]

For sufficiently large \(k\), \(x_k\le1/2\) and \((1-x_k)^{m_k}\ge e^{-1}\), using \(\log(1-x)\ge-2x\) on \([0,1/2]\).

Conditional on the prefix state, define an auxiliary process over the next \(m_k\) stages that forces players 1 and 3 to choose \(G\), while all other players use their original transition probabilities. Under its law \(Q_k\), player 2's actions are iid Bernoulli\((q_2)\), because player 3 has never chosen \(B\). Write \(M(s)\) for player 2's count in this window and \(R(s)\) for player 4's additional count. Player 3's successor count is \(k+R(s)\ge k\).

For any event \(H\) of the freely sampled trajectories in this window, multiplication of the successive conditional probabilities gives the exact finite-horizon identity

\[
\begin{aligned}
&\Pr(H,\ X_1=X_3=0\text{ throughout the window}\mid E_k)\\
&\quad=\mathbb E_{Q_k}\left[
\mathbf1_H\prod_{s=0}^{m_k-1}
(1-f_1(M(s)))(1-f_3(k+R(s)))\right]\\
&\quad\ge e^{-1}\mathbb E_{Q_k}\left[
\mathbf1_H\prod_{s=0}^{m_k-1}(1-f_1(M(s)))\right].
\end{aligned}
\tag{5.5}
\]

This is a separate auxiliary law with a path weight, not a claim that conditioning the original process on future forced actions preserves independence. No independence between the two factors in the path weight is used.

For an infinite iid Bernoulli\((q_2)\) sequence with count \(M(s)\), define

\[
W_m=\prod_{s=0}^{m-1}(1-f_1(M(s))),\qquad
W_\infty=\lim_{m\to\infty}W_m.
\]

The holding times \(G_r\) at count levels \(r\ge0\), including each next success stage, are independent geometric\((q_2)\) variables on the positive integers. Hence, by bounded convergence of the finite-level products,

\[
\begin{aligned}
\mathbb E W_\infty
&=\prod_{r\ge0}\mathbb E[(1-f_1(r))^{G_r}]\\
&=\prod_{r\ge0}\frac{q_2(1-f_1(r))}
{1-(1-q_2)(1-f_1(r))}\\
&=\prod_{r\ge0}\frac1{1+(q_2c_1)^{-1}e^{-\eta_1r}}\\
&\ge\exp\left(-\frac1{q_2c_1(1-e^{-\eta_1})}\right)=:w>0.
\end{aligned}
\tag{5.6}
\]

The binomial Chernoff inequality gives \(\Pr(M(m)\lt q_2m/2)\le e^{-q_2m/8}\). Since \(W_m\ge W_\infty\) and \(W_m\le1\),

\[
\mathbb E[W_m\mathbf1\{M(m)\ge q_2m/2\}]
\ge w-e^{-q_2m/8}\ge w/2
\tag{5.7}
\]

for all sufficiently large \(m\). Thus, conditional on \(E_k\), with probability at least \(w/(2e)\), no \(B_1\) has occurred by time \(b_k=k+m_k\) and

\[
N_2(b_k)\ge q_2m_k/2.
\tag{5.8}
\]

**The long survival window.** Set

\[
h_k=\lfloor q_2m_k/2\rfloor,\qquad
L_k=\left\lfloor\frac1{2f_1(h_k)}\right\rfloor.
\tag{5.9}
\]

On the successful event (5.8), all later conditional probabilities of \(B_1\) are at most \(f_1(h_k)\), because \(N_2\) never decreases. Conditional union bounds and the tower property therefore give a probability at least \(1/2\) of no \(B_1\) during the next \(L_k\) stages. Combining this with (5.3), (5.5), and (5.7),

\[
\Pr(\tau_1(1)>k+m_k+L_k)\ge\frac{Aw}{4e}\beta^k
\tag{5.10}
\]

for every sufficiently large \(k\). The time convention in (2.3) makes the inequality strict: no occurrence in stages \(0,\ldots,k+m_k+L_k-1\) means the completed-stage first time exceeds their number.

The exact definitions imply

\[
m_k=\frac{c_3}{2}e^{\eta_3k}+O(1),\qquad
h_k=\frac{q_2c_3}{4}e^{\eta_3k}+O(1),
\]

\[
\log L_k=\frac{\eta_1q_2c_3}{4}e^{\eta_3k}+O(1).
\tag{5.11}
\]

In particular, \(L_k\ge\exp(d e^{\eta_3k})\) for some \(d>0\) and all sufficiently large \(k\). Given large \(t\), take

\[
k=\left\lceil\eta_3^{-1}\log\frac{\log t}{d}\right\rceil.
\]

Then \(L_k\ge t\), and, because \(0\lt \beta\lt 1\),

\[
\beta^k\ge\beta\left(\frac{\log t}{d}\right)^{\log\beta/\eta_3}.
\]

Equation (5.10) proves (5.2). Alternatively, for every \(s>0\),

\[
\mathbb E[\tau_1(1)^s]
\ge L_k^s\Pr(\tau_1(1)>L_k)
\ge\frac{Aw}{4e}\exp(sd e^{\eta_3k}+k\log\beta),
\]

and the right-hand side tends to infinity. This proves the moment assertion directly. \(\square\)

### 5.2. Almost-sure accuracy with no positive moment

**Corollary 5.2 (moment phase transition).** Let \(n\ge5\) be odd. For every interior initial profile, every positive constant learning-rate vector, and every

\[
0\lt \varepsilon\lt \max_jq_j,
\]

the time \(T_\varepsilon\) is finite almost surely, but

\[
\mathbb E[T_\varepsilon^s]=\infty\qquad\text{for every }s>0.
\tag{5.12}
\]

For any \(j\) with \(q_j>\varepsilon\), (5.2) also gives a logarithmic tail lower bound for \(T_\varepsilon\) using \(i=j+1\). If \(\varepsilon\ge\max_jq_j\), then \(T_\varepsilon=0\).

*Proof.* Almost-sure finiteness follows from Theorem 3.2 and finiteness of the number of players. Before player \(j+1\)'s first \(B\), its predecessor has received no payoff difference, so \(p_j^t(B)=q_j>\varepsilon\). With completed-stage time,

\[
T_\varepsilon\ge\tau_{j+1}(1).
\]

Theorem 5.1 now gives (5.12) and the tail lower bound. The last case follows directly from the definition at time zero. \(\square\)

For the fixed five-player example \(q_i=1/2\), \(\eta_i=1\), we have \(\beta_i=1/16\) and may take \(\gamma_i=\log16\). Thus every \(0\lt \varepsilon\lt 1/2\) has

\[
\Pr(T_\varepsilon>t)\ge C_\varepsilon(\log t)^{-\log16}
\]

for sufficiently large \(t\), as well as almost-sure finiteness. This is one valid lower exponent, not an optimality claim.

Theorems 4.4 and 5.2 distinguish a genuine moment threshold at each fixed accuracy in three players from the absence of any positive moment at each nontrivial fixed accuracy on every longer odd cycle. Neither assertion says that a finite sample mean or a typical simulated trajectory can diagnose the infinite-horizon expectation.

## 6. Predictable learning rates bounded away from zero

Consider the **incremental** variable-rate update

\[
w_i^{t+1}(a)=w_i^t(a)\exp\{\eta_i(t)u_i(a,a_{-i}(t))\}.
\tag{6.1}
\]

Assume each \(\eta_i(t)\) is finite and \(\mathcal F_t\)-measurable, and that fixed deterministic constants \(\ell_i>0\) satisfy \(\eta_i(t)\ge\ell_i\) at every stage. Rates can depend on the past; they are chosen before that stage's fresh action randomization. Conditional independence of the actions remains in force. There is no required upper bound on the rates.

Define weighted exposures

\[
S_i(t)=\sum_{s\lt t}\eta_i(s)X_{i+1}(s).
\]

Then

\[
p_i^t(B)=\frac1{1+c_i e^{S_i(t)}},\qquad
S_i(t)\ge\ell_iN_{i+1}(t).
\tag{6.2}
\]

**Proposition 6.1 (predictable-rate extension).** The odd-cycle conclusions of Theorem 3.2 remain valid for (6.1). For every \(n\ge4\), the logarithmic lower-tail and infinite-moment conclusions of Theorem 5.1 remain valid with

\[
\gamma_i=\frac{-\log\beta_i}{\ell_{i+2}}.
\tag{6.3}
\]

Consequently, Corollary 5.2, including its accuracy boundary, holds for every odd \(n\ge5\) in this variable-rate model. The exact three-player exponents in Section 4 are asserted only for constant rates.

*Proof of convergence.* If \(N_j(\infty)\lt \infty\), then \(S_{j-1}(\infty)\) has only finitely many nonzero terms, each finite. Hence \(p_{j-1}^t(B)\) converges to a strictly positive value. Lemma 3.1 makes \(N_{j-1}\) grow linearly. The lower bound in (6.2) then makes player \(j-2\)'s probabilities exponentially summable, so its count is finite. The same odd-cycle contradiction proves divergence of every count. Equation (6.2) gives convergence of all strategy errors to zero; (3.1) gives zero limiting frequencies.

*Proof of the tail bound.* Repeat the construction in Theorem 5.1, with target player 1, and define

\[
f_i^-(k)=\frac1{1+c_i e^{\ell_i k}}.
\]

On the prefix with only player 4 choosing \(B\), every strategy except player 3's remains at its initial value. Player 3's weighted exposure after \(r\) stages is at least \(\ell_3r\). Therefore

\[
\Pr(E_k)\ge\beta^k\prod_{r\lt k}(1-f_3^-(r))
\ge A^-\beta^k,
\qquad
A^-=\exp\left(-\frac1{c_3(1-e^{-\ell_3})}\right)>0.
\]

Take \(m_k=\lfloor1/(2f_3^-(k))\rfloor\). In the auxiliary middle window force players 1 and 3 to choose \(G\), retaining the original predictable rate rules evaluated on the auxiliary histories. Player 2's exposure remains zero, so its actions are still iid Bernoulli\((q_2)\). Player 3's probability is at most \(f_3^-(k)\), and player 1's probability is at most \(f_1^-(M(s))\). The original no-\(B\) path weight is consequently bounded below by

\[
\prod_{s\lt m_k}(1-f_3^-(k))(1-f_1^-(M(s))).
\]

All bounds (5.5)--(5.8) apply with \(\eta_3,\eta_1\) replaced by \(\ell_3,\ell_1\). Once \(N_2\ge\lfloor q_2m_k/2\rfloor\), player 1's weighted exposure stays at least \(\ell_1\lfloor q_2m_k/2\rfloor\), regardless of subsequent rate choices. The final conditional union bound therefore applies with

\[
L_k=\left\lfloor\frac1{2f_1^-(\lfloor q_2m_k/2\rfloor)}\right\rfloor,
\qquad
\log L_k=\frac{\ell_1q_2c_3}{4}e^{\ell_3k}+O(1).
\]

Interpolation proves (6.3), and the same moment argument applies. These estimates are uniform over the possible prefix histories satisfying the prescribed actions; no Markov property for the adaptive rates is needed. Finally, until \(B_{j+1}\) first occurs, \(S_j=0\), so the comparison \(T_\varepsilon\ge\tau_{j+1}(1)\) remains valid. \(\square\)

The lower-bound assumption is sufficient, not asserted necessary. Finiteness of each individual rate matters: an infinite update could set a probability to zero in finite time. Some control excluding finite total exposure is also necessary for an unrestricted convergence statement. For example, if deterministic positive rates satisfy \(\sum_t\eta_i(t)\lt \infty\) for every player, then \(S_i(t)\le\sum_t\eta_i(t)\lt \infty\) pathwise, so each \(p_i^t(B)\) stays bounded away from zero. Finally, (6.1) must not be confused with an algorithm that rescales the entire past payoff sum using its current rate; that is a different update.

## 7. Polynomial responses give a different waiting-time class

### 7.1. Response functions and the exponent

Keep the same cyclic game, conditional independence of action draws, and completed-stage time convention. Consider more generally

\[
p_i^t(B)=f_i(N_{i+1}(t)),\qquad q_i=f_i(0),
\tag{7.1}
\]

where \(f_i:\mathbb N_0\to(0,1)\) is nonincreasing. Unlike the logistic responses, suppose there are constants \(A_i,B_i>0\) and \(p_i>1\) such that

\[
A_i(1+k)^{-p_i}\le f_i(k)\le B_i(1+k)^{-p_i}
\qquad(k\ge0).
\tag{7.2}
\]

These responses are positive and summable, so the qualitative odd-cycle conclusion already follows from the abstraction after Theorem 3.2. Their quantitative behavior is different.

**Theorem 7.1 (matching stretched-exponential tails).** Let \(n=2m+1\ge3\), and assume (7.1)--(7.2). Define

\[
\theta_i=
\left(1+p_i+p_i p_{i+2}+\cdots+
p_i p_{i+2}\cdots p_{i+2m-2}\right)^{-1}.
\tag{7.3}
\]

For every player \(i\) and fixed integer \(K\ge1\), there are constants \(c,C>0\) and \(t_0\lt\infty\) such that

\[
e^{-C t^{\theta_i}}\le\Pr(\tau_i(K)>t)
\le C e^{-c t^{\theta_i}}
\qquad(t\ge t_0).
\tag{7.4}
\]

Consequently every positive moment of \(\tau_i(K)\) is finite. Define the precision thresholds \(K_j(\varepsilon)\) and active set \(I_\varepsilon\) as in (4.10), using the current responses. If \(I_\varepsilon\) is empty, then \(T_\varepsilon=0\). Otherwise its tail satisfies (7.4), with exponent

\[
\theta_\varepsilon=\min_{j\in I_\varepsilon}\theta_j.
\tag{7.5}
\]

All constants may depend on the fixed responses, count thresholds, and accuracy. These assertions identify the power in the stretched exponential; they do not identify a leading tail constant or claim uniformity as accuracy tends to zero.

### 7.2. A two-layer bound uniform in the success probability

**Lemma 7.2.** Let \(g:\mathbb N_0\to(0,1)\) be nonincreasing and summable, and put \(S_g=\sum_{r\ge0}g(r)\). Let \(M(t)\) count iid Bernoulli\((b)\) trials, with \(0\lt b\le1\). Using an independent uniform sequence, generate successes of probability \(g(M(t))\), and let \(Z\) be their total number. Then

\[
\mathbb E e^{bZ/4}\le e^{S_g},\qquad
\Pr(Z\ge z)\le e^{S_g-bz/4}.
\tag{7.6}
\]

*Proof.* The holding times \(G_r\) at levels \(r\), including the next success stage, are independent geometric\((b)\) variables on the positive integers. If \(V_r\) is the number of generated successes in this block, then conditionally on \(G_r\) it is Binomial\((G_r,g(r))\). The blocks are independent. At \(z_b=1+b/2\), their generating functions give

\[
\mathbb E z_b^{V_r}
=\frac{1+g(r)b/2}{1-(1-b)g(r)/2},
\qquad
\log\mathbb E z_b^{V_r}\le g(r).
\]

The last inequality uses \(\log(1+u)\le u\) and \(-\log(1-v)\le2v\) for \(0\le v\le1/2\). Multiplication over finite collections of blocks and monotone convergence yield \(\mathbb E z_b^Z\le e^{S_g}\). Since \(\log(1+b/2)\ge b/4\), (7.6) follows. \(\square\)

In particular, for every \(s>0\), tail integration gives

\[
\mathbb E Z^s\le e^{S_g}\Gamma(s+1)(4/b)^s.
\tag{7.7}
\]

### 7.3. An alternating shadow proves the upper bound

Relabel the target as vertex \(0\), with the other vertices \(1,\ldots,2m\), and fix \(K\ge1\). Let \(b=f_{2m}(K-1)>0\). Construct a triangular shadow using the independent uniforms of the non-target players:

\[
Y_{2m}(t)=\mathbf1\{U_{2m}(t)\le b\},\qquad
C_j(t)=\sum_{s\lt t}Y_j(s),
\]

\[
Y_j(t)=\mathbf1\{U_j(t)\le f_j(C_{j+1}(t))\},
\qquad j=2m-1,\ldots,1.
\tag{7.8}
\]

Before \(\tau_0(K)\), player \(2m\)'s actual probability is at least \(b\). Induction backwards along the chain, reversing the inequality at each nonincreasing response, gives

\[
N_{2r}(t)\ge C_{2r}(t),\qquad
N_{2r-1}(t)\le C_{2r-1}(t).
\tag{7.9}
\]

For odd \(j\), write \(Z_j=C_j(\infty)\). Lemma 7.2 gives an exponential tail for \(Z_{2m-1}\). Suppose \(Z_{j+2}\) is finite. Condition on the complete uniform sequences with indices \(j+2,\ldots,2m\). The value \(Z_{j+2}\) is then known, while \(U_{j+1}\) and \(U_j\) remain independent uniform sequences. The intermediate shadow count dominates iid Bernoulli trials with parameter

\[
b_j=f_{j+1}(Z_{j+2})>0.
\]

Consequently its predecessor's total count is bounded by the two-layer variable of Lemma 7.2 with response \(f_j\) and parameter \(b_j\). In particular,

\[
\Pr(Z_j>z\mid U_{j+2},\ldots,U_{2m})
\le e^{S_j}\exp\{-z f_{j+1}(Z_{j+2})/4\},
\quad S_j=\sum_k f_j(k).
\tag{7.10}
\]

If \(\Pr(Z_{j+2}>u)\le C e^{-cu^a}\), split (7.10) according to whether \(Z_{j+2}\le u\), and set \(u=z^{1/(p_{j+1}+a)}\). The lower bound in (7.2) then gives

\[
\Pr(Z_j>z)\le C'\exp\{-c'z^{a/(p_{j+1}+a)}\}.
\tag{7.11}
\]

Starting with exponent one at the final odd vertex, this proves

\[
\Pr(Z_1>z)\le C e^{-c z^a},\qquad
a=\left(1+p_2+p_2p_4+\cdots+p_2p_4\cdots p_{2m-2}\right)^{-1}.
\tag{7.12}
\]

When \(m=1\), the denominator in (7.12) is one.

The variable \(Z_1\) is independent of the target uniform sequence. By (7.9), before the actual \(K\)th target success its probability is at least \(P=f_0(Z_1)\). With the same target uniforms, the actual hitting time is therefore bounded by the completed-stage time \(S_K(P)\) of \(K\) iid Bernoulli\((P)\) successes. This comparison uses only the process before its actual stopping time: otherwise \(K\) auxiliary successes before that time would already give \(K\) actual successes. Conditional exponential Markov for the corresponding binomial count yields

\[
\Pr(S_K(P)>t\mid Z_1)
\le e^{K-1}\exp\{-(1-e^{-1})t f_0(Z_1)\}.
\tag{7.13}
\]

Combining (7.13) and (7.12) with the split used in (7.11) gives exponent \(a/(p_0+a)=\theta_0\). This proves the upper bound in (7.4).

### 7.4. Successively released windows prove the lower bound

Choose large integers \(x_1,\ldots,x_m\). First require that only player \(2m-1\) chooses \(B\) for \(x_m\) stages. Only player \(2m-2\)'s response changes along this prefix, so its probability is

\[
d^{x_m}\prod_{k\lt x_m}(1-f_{2m-2}(k))\ge A d^{x_m},
\quad
d=q_{2m-1}\prod_{j\notin\{2m-2,2m-1\}}(1-q_j)>0,
\tag{7.14}
\]

where \(A>0\) by summability. For \(m=1\), the changing response is that of the target itself, and the construction proceeds directly to the final survival window below.

For \(r=m-1,m-2,\ldots,1\), suppose even vertices \(0,2,\ldots,2r\) have never chosen \(B\), and \(N_{2r+1}\ge x_{r+1}\). Take a new window of length

\[
\ell_r=\lceil2x_r/q_{2r-1}\rceil.
\]

In an auxiliary process for this window, force those even vertices to choose \(G\), and keep all other transitions unchanged. Then odd vertices \(1,3,\ldots,2r-1\) use independent iid Bernoulli\((q_j)\) sequences, because their successors have never chosen \(B\). Let their fresh counts be \(M_j(s)\). For each lower forced even vertex \(e\lt2r\), monotonicity bounds its no-\(B\) path weight below by

\[
W_{e,\ell_r}=\prod_{s\lt\ell_r}(1-f_e(M_{e+1}(s))).
\]

Previous successor counts only increase this weight. Independent geometric holding times give

\[
w_e=\mathbb E W_{e,\infty}
=\prod_{k\ge0}
\frac{q_{e+1}(1-f_e(k))}
{q_{e+1}+(1-q_{e+1})f_e(k)}>0.
\tag{7.15}
\]

Positivity follows from summability of \(f_e\). The infinite weights for distinct lower even vertices are independent, as they use distinct odd-vertex sequences. Put \(w_r=\prod_{e=0,2,\ldots,2r-2}w_e>0\), and let \(H_r=\{M_{2r-1}(\ell_r)\ge x_r\}\). The binomial Chernoff inequality gives \(\Pr(H_r^c)\le e^{-x_r/4}\). Therefore

\[
\mathbb E\left[\mathbf1_{H_r}
\prod_{e=0,2,\ldots,2r-2}W_{e,\ell_r}\right]
\ge w_r-e^{-x_r/4}\ge w_r/2
\tag{7.16}
\]

for large \(x_r\). This is a weighted successful-growth estimate under the auxiliary law.

The remaining forced vertex, \(2r\), has successor count at least \(x_{r+1}\) throughout. Its no-\(B\) weight is at least \((1-f_{2r}(x_{r+1}))^{\ell_r}\). Multiplying all the path weights restores the original probability. Since \(f_{2r}(x_{r+1})\le1/2\) for large \(x_{r+1}\), (7.16) implies, uniformly over all admissible earlier histories,

\[
\Pr(\text{successful window }r\mid\text{earlier history})
\ge c_r\exp\{-C_r x_r f_{2r}(x_{r+1})\}.
\tag{7.17}
\]

The successful window preserves zero counts at all lower even vertices and yields \(N_{2r-1}\ge x_r\), allowing the next stage. This argument uses separate auxiliary laws with likelihood weights; it does not assume that conditioning the original process on future forced actions preserves independence.

After the final accumulation window, \(N_1\ge x_1\). All subsequent target probabilities are at most \(f_0(x_1)\), so the conditional probability of no target \(B\) for a further \(t\) stages is at least \(e^{-2t f_0(x_1)}\) for large \(x_1\). No target \(B\) occurred in the construction either. Even if the construction itself lasts longer than \(t\), this event still implies \(\tau_0(1)>t\). Consequently

\[
\Pr(\tau_0(1)>t)\ge
c\exp\left\{-C\left[x_m+
\sum_{r=1}^{m-1}x_r f_{2r}(x_{r+1})+t f_0(x_1)\right]\right\}.
\tag{7.18}
\]

To optimize this bound, set \(d_m=1\), \(d_r=1+p_{2r}d_{r+1}\), and \(\theta=(1+p_0d_1)^{-1}\). Choose \(x_r=\lceil t^{\theta d_r}\rceil\). The upper bounds in (7.2) give

\[
x_m=O(t^\theta),\qquad
x_r f_{2r}(x_{r+1})=O(t^{\theta(d_r-p_{2r}d_{r+1})})=O(t^\theta),
\]

\[
t f_0(x_1)=O(t^{1-p_0\theta d_1})=O(t^\theta).
\]

The resulting \(\theta\) equals (7.3) for target zero. This proves the lower bound for \(K=1\), and \(\tau_0(K)\ge\tau_0(1)\) proves it for all fixed \(K\). Cyclic relabeling gives every player. Finally,

\[
T_\varepsilon=\max_{j\in I_\varepsilon}\tau_j(K_j(\varepsilon))
\]

when the active set is nonempty. An individual-tail lower bound and a union upper bound yield (7.5), without independence. Tail integration proves all positive moments finite. This completes the proof of Theorem 7.1. \(\square\)

The same shadow argument also gives a weaker conclusion under broader hypotheses. If each \(f_i\) is positive, nonincreasing and summable, and \(f_i(k)^{-1}\le C_i(1+k)^{a_i}\) for finite \(a_i\), then all positive moments of every count and precision time are finite on odd cycles. Indeed, (7.7) bounds each finite shadow count's conditional \(s\)-moment by a constant times \(f_{j+1}(Z_{j+2})^{-s}\), hence by a polynomial moment of the next finite layer. Induction and (7.13) finish the argument. Matching powers as in (7.2) are needed for the explicit stretched-exponential exponent, not for this all-moments conclusion.

### 7.5. Fractional regularization and gain bounds

The response class arises in two-action FTRL. Write \(x=p(B)\) and \(D=Y(G)-Y(B)\) for the score gap. A player chooses the minimizer of \(Dx+h(x)\) over \([0,1]\). For \(a\in(0,1)\), take the standard fractional, or Tsallis, regularizer

\[
h_a(x)=\frac{x^a+(1-x)^a}{a(a-1)}.
\tag{7.19}
\]

It is strictly convex and steep: \(h_a''(x)=x^{a-2}+(1-x)^{a-2}>0\). Its interior choice \(x=F_a(D)\) satisfies

\[
D=-h_a'(x)=\frac{x^{a-1}-(1-x)^{a-1}}{1-a},
\qquad
F_a(D)\sim ((1-a)D)^{-1/(1-a)}
\quad(D\to\infty).
\tag{7.20}
\]

For initial probability \(q_i\), set \(d_i=-h_{a_i}'(q_i)\). Constant-gain sampled full-information FTRL on the present game has

\[
D_i(t)=d_i+\eta_iN_{i+1}(t),\qquad
f_i(k)=F_{a_i}(d_i+\eta_i k).
\tag{7.21}
\]

Equation (7.20) implies (7.2) with \(p_i=1/(1-a_i)>1\). Thus Theorem 7.1 applies to this family of regularizers, not just to a designed abstract response.

**Corollary 7.3 (fractional versus entropic waiting times).** With a common \(a\in(0,1)\), put \(p=1/(1-a)\). On an odd cycle of length \(2m+1\), every fixed \(0\lt\varepsilon\lt\max_i q_i\) has

\[
\Pr(T_\varepsilon>t)=
\exp\{-\Theta(t^{1/(1+p+\cdots+p^m)})\}.
\tag{7.22}
\]

In particular, \(a=1/2\) uses \(h_a(x)=-4(\sqrt{x}+\sqrt{1-x})\) and gives exponents \(1/3,1/7,1/15\) for three, five, and seven players. For the fixed five-player game and initial state in Section 5, every positive precision-time moment is therefore finite under this constant-gain fractional FTRL rule, whereas every positive moment is infinite under the entropic EW rule.

The fractional regularizer and its choice map are standard; for example, [BM23, Example 3.1] treats the same family and [BM23, Theorem 3 and Corollary 2] studies regularizer-dependent rates to club sets. Here the limiting singleton has payoff ties, and the result concerns the full accuracy-time distribution from every interior initialization in this specific game. The full-information algorithm above is not the bandit Tsallis-INF protocol. No adversarial no-regret assertion for constant gains, or general comparison that one regularizer is always faster, is implied.

**Proposition 7.4 (bounded predictable gains).** The conclusions of Theorem 7.1 and Corollary 7.3 continue to hold if the score update uses finite predictable incremental gains satisfying

\[
0\lt\ell_i\le\eta_i(t)\le L_i\lt\infty,
\qquad
D_i(t)=d_i+\sum_{s\lt t}\eta_i(s)X_{i+1}(s).
\tag{7.23}
\]

More generally, this holds for any positive nonincreasing score response \(F_i(d_i+s)\) comparable to \((1+s)^{-p_i}\), with \(p_i>1\). The gains are chosen before fresh action draws and may otherwise depend on the entire past.

*Proof.* Define

\[
\underline f_i(k)=F_i(d_i+L_i k),\qquad
\overline f_i(k)=F_i(d_i+\ell_i k).
\]

These count envelopes have the same exponent \(p_i\) and bound the actual probability from below and above. For the upper proof, use \(\underline f\) at even lower-count shadow levels, \(\overline f\) at odd upper-count levels, and \(b=\underline f_{2m}(K-1)\). The pathwise comparisons and tail recursion are unchanged, and the target hazard is at least \(\underline f_0(Z_1)\). For the lower proof, every relevant odd vertex's successor has zero count throughout its forced window; its exposure is zero and its probability remains \(q_j\). All forced no-\(B\) weights are bounded below using \(\overline f\). Thus (7.14)--(7.18) remain valid. Auxiliary processes apply the gain rules to their own histories, so no Markov assumption is required.

In this adaptive setting there need not be an exact fixed-count identity for \(T_\varepsilon\). Instead, the finite thresholds obtained from \(\underline f\) and \(\overline f\) sandwich it between two count-time maxima. Both maxima have precisely the same active coordinates, since both envelopes equal \(q_i\) at zero, and the same exponents (7.3). Their tail bounds therefore give (7.5). \(\square\)

An upper gain bound matters for this conclusion. For a Tsallis choice map, choose any strictly decreasing target response \(g(k)\), and put \(D(k)=-h_a'(g(k))\). The predictable gain

\[
\eta_i(t)=D(N_{i+1}(t)+1)-D(N_{i+1}(t))
\tag{7.24}
\]

is positive and implements exactly \(g(N_{i+1}(t))\). If \(g(k)=(1+c e^{\lambda k})^{-1}\), these increments are finite at every finite count, grow exponentially for large counts, and have a positive lower bound. The resulting fractional FTRL process is exactly the entropic count-response process, including its all-positive-moment divergence on long odd cycles. Therefore a lower gain bound alone cannot imply the finite-moment conclusion of Proposition 7.4. The effective response to accumulated counts, rather than the regularizer's name alone, determines the waiting-time class.

## 8. Nash-payoff accuracy has a different time scale

The time \(T_\varepsilon\) measures distance to the specified all-\(G\) limit. It is not a time to attain small unilateral payoff gains. We now prove an explicit positive result for that second criterion, first in a broader class of finite games and then on the same cyclic instance. The zero-loss exponential-weights potential used below is classical [FS97, Theorem 2]; we do not claim a new regret method.

### 8.1. A classical loss budget and its predictable compensator

Consider a finite game in which each player \(i\) has a distinguished weakly dominant pure action \(G_i\). Choose a common finite \(M>0\) such that

\[
0\le\Delta_i(a_i,a_{-i})
:=u_i(G_i,a_{-i})-u_i(a_i,a_{-i})\le M
\tag{8.1}
\]

for every pure profile. If all differences vanish, all Nash gaps are identically zero; otherwise such an \(M\) exists by finiteness. Use the sampled full-information incremental update (6.1), with the action variable ranging over each player's finite action set, with finite predictable \(\eta_i(t)\ge\ell_i>0\), and assume \(g_i(0):=p_i^0(G_i)>0\). Other initial action probabilities may be zero. Conditional independence of action draws is retained.

Put

\[
a_i=\frac{1-e^{-\ell_iM}}M,
\qquad
B=\sum_i\frac{\log(1/g_i(0))}{a_i}.
\tag{8.2}
\]

For realized opponents, let
\(R_i(t)=\sum_{a_i}p_i^t(a_i)\Delta_i(a_i,A_{-i}(t))\).
Dividing the update by the weight of \(G_i\) gives

\[
\frac{g_i(t+1)}{g_i(t)}
=\left[\sum_{a_i}p_i^t(a_i)
e^{-\eta_i(t)\Delta_i(a_i,A_{-i}(t))}\right]^{-1}.
\]

For \(0\le x\le M\), convexity gives
\(e^{-\eta_i(t)x}\le e^{-\ell_i x}\le1-a_i x\).
Thus \(g_i(t)\) is nondecreasing and
\(\log g_i(t+1)-\log g_i(t)\ge a_iR_i(t)\).
Telescoping, with \(g_i(t)\le1\), yields the pathwise budget

\[
\sum_{t\ge0}R_i(t)
\le\frac{\log(1/g_i(0))}{a_i},
\qquad
\sum_{t\ge0}\sum_iR_i(t)\le B.
\tag{8.3}
\]

For constant learning rates this is exactly the zero-comparator-loss specialization of the classical Hedge bound. The displayed argument also covers the predictable lower-bounded rates used here.

**Lemma 8.1 (budget-to-compensator bound).** Let \(Y_t\) be \(\mathcal F_{t+1}\)-measurable, with \(0\le Y_t\le M\) and \(\sum_{t\ge0}Y_t\le B\) almost surely, where \(B\lt \infty\) is deterministic. Set \(h_t=\mathbb E[Y_t\mid\mathcal F_t]\) and \(H=\sum_{t\ge0}h_t\). Then

\[
\mathbb EH\le B,
\qquad
\mathbb E e^{\theta H}\le(1-\theta M)^{-B/M}
\quad(0\lt\theta\lt1/M).
\tag{8.4}
\]

*Proof.* The expectation bound follows from the tower property and monotone convergence. For \(\alpha>0\) and \(z\in[0,1]\), convexity places the exponential below its chord:
\(e^{-\alpha z}\le1-(1-e^{-\alpha})z\).
Therefore

\[
\mathbb E[e^{-\alpha Y_t/M}\mid\mathcal F_t]
\le\exp\{-(1-e^{-\alpha})h_t/M\}.
\]

Consequently

\[
Z_T=\exp\left\{
\frac{1-e^{-\alpha}}M\sum_{t\lt T}h_t
-\frac\alpha M\sum_{t\lt T}Y_t\right\}
\]

is a nonnegative supermartingale with \(Z_0=1\). Since \(\sum_{t\lt T}Y_t\le B\),

\[
\mathbb E\exp\left\{
\frac{1-e^{-\alpha}}M\sum_{t\lt T}h_t\right\}
\le e^{\alpha B/M}.
\]

Let \(T\to\infty\) and take \(\theta=(1-e^{-\alpha})/M\). This gives (8.4). No independence or Markov assumption is used in this lemma. \(\square\)

### 8.2. A permanent-accuracy certificate for weak-dominance games

Write

\[
d_i(p)=\max_{a_i}u_i(a_i,p_{-i})-u_i(p_i,p_{-i}),
\qquad \rho_t=\max_i d_i(p^t),
\qquad G_t=\prod_i g_i(t),
\qquad \nu_t=\rho_t/G_t.
\tag{8.5}
\]

Weak dominance means that \(G_i\) attains the maximum defining \(d_i\). Thus \(\rho_t\le\varepsilon\) is the usual additive \(\varepsilon\)-Nash condition in payoff units. Define

\[
\sigma_\varepsilon=\inf\{t:\rho_t\le\varepsilon\},
\qquad
\widehat\sigma_\varepsilon=\inf\{t:\nu_t\le\varepsilon\}.
\]

**Theorem 8.2 (Nash-payoff accuracy under weak dominance).** Under (8.1)--(8.3), every strategy has a pathwise limit, and the limiting profile is Nash almost surely. The cumulative gap \(H=\sum_{t\ge0}\rho_t\) satisfies (8.4). For every \(\varepsilon>0\),

\[
\mathbb E\sigma_\varepsilon\le B/\varepsilon,
\qquad
\mathbb E e^{\lambda\sigma_\varepsilon}
\le(1-\lambda M/\varepsilon)^{-B/M}
\quad(0\lt\lambda\lt\varepsilon/M).
\tag{8.6}
\]

Moreover, \(\nu_t\) is nonincreasing. Hence every \(s\ge\widehat\sigma_\varepsilon\) satisfies \(\rho_s\le\varepsilon\), and

\[
\mathbb E\widehat\sigma_\varepsilon\le\frac{B}{G_0\varepsilon},
\qquad
\mathbb E e^{\lambda\widehat\sigma_\varepsilon}
\le\left(1-\frac{\lambda M}{G_0\varepsilon}\right)^{-B/M}
\quad\left(0\lt\lambda\lt\frac{G_0\varepsilon}{M}\right).
\tag{8.7}
\]

In particular, the first time after which the Nash gap remains at most \(\varepsilon\) forever is bounded above by \(\widehat\sigma_\varepsilon\), and thus has a positive exponential moment. Also,

\[
\mathbb E\rho_t\le\frac{B}{G_0(t+1)}.
\tag{8.8}
\]

*Proof.* Conditional product sampling gives
\(\mathbb E[R_i(t)\mid\mathcal F_t]=d_i(p^t)\).
Let \(i_t\) be the smallest maximizing index in (8.5), an \(\mathcal F_t\)-measurable choice, and put \(Y_t=R_{i_t}(t)\). Then

\[
0\le Y_t\le M,
\quad \mathbb E[Y_t\mid\mathcal F_t]=\rho_t,
\quad \sum_tY_t\le\sum_t\sum_iR_i(t)\le B.
\]

Lemma 8.1 proves (8.4) for the cumulative Nash gap. Before \(\sigma_\varepsilon\), each \(\rho_t\) exceeds \(\varepsilon\), so \(\varepsilon\sigma_\varepsilon\le H\), and (8.6) follows. This argument does not require \(\rho_t\) itself to be monotone.

For each action, the ratio
\(r_{i,a_i}(t)=p_i^t(a_i)/g_i(t)\)
is multiplied at every update by
\(e^{-\eta_i(t)\Delta_i(a_i,A_{-i}(t))}\le1\).
Thus every ratio is nonincreasing and has a finite limit; the ratio for \(G_i\) is one. Normalizing these ratios proves pathwise convergence of each strategy.

The normalized Nash gap has the exact expression

\[
\frac{d_i(p^t)}{G_t}
=\sum_{a\in\prod_j A_j}
\Delta_i(a_i,a_{-i})\prod_jr_{j,a_j}(t).
\tag{8.9}
\]

Its coefficients and ratios are nonnegative, so it is nonincreasing. The same is true of their finite maximum \(\nu_t\). Since \(G_0\le G_t\le1\),
\(\rho_t\le\nu_t\le\rho_t/G_0\).
It follows that

\[
\varepsilon\widehat\sigma_\varepsilon
\le\sum_t\nu_t\le H/G_0.
\]

After \(\widehat\sigma_\varepsilon\), monotonicity gives \(\rho_s\le\nu_s\le\varepsilon\). Equation (8.7) now follows from (8.4). Similarly,
\((t+1)\nu_t\le\sum_{s=0}^t\nu_s\le H/G_0\), proving (8.8). Finally, \(H\lt \infty\) almost surely implies \(\rho_t\to0\); by continuity, the already existing strategy limit is Nash. \(\square\)

The theorem covers arbitrary finite action counts and weak-dominance payoff tables, but its constants must be read literally. For uniform initializations with \(m_i\) actions, \(B=\sum_i M\log(m_i)/(1-e^{-\ell_iM})\) and \(G_0^{-1}=\prod_i m_i\). The latter may be exponential in the number of players. This is a behavioral guarantee for the specified sampled EW process, not a claim of efficient equilibrium computation for general games or of a new general-purpose regret algorithm. The conditional expectation identity uses the full-information product-sampling model; neither arbitrary correlated draws nor bandit estimates are included.

### 8.3. Exponential Nash accuracy and infinite strategy-distance moments

In the cyclic game, with \(x_i(t)=p_i^t(B)\),

\[
d_i(p^t)=x_i(t)x_{i+1}(t),
\qquad \rho_t=\max_i x_i(t)x_{i+1}(t).
\tag{8.10}
\]

Every \(x_i\) is nonincreasing, so \(\rho_t\) itself is nonincreasing. Its first-accuracy time
\(Q_\varepsilon=\inf\{t:\rho_t\le\varepsilon\}\)
is therefore already its permanent-accuracy time. Equation (8.6) applies without the factor \(G_0\). Here \(M=1\) and

\[
B=\sum_i\frac{\log(1/(1-q_i))}{1-e^{-\ell_i}},
\qquad
\mathbb E Q_\varepsilon\le B/\varepsilon,
\qquad
\mathbb E e^{\lambda Q_\varepsilon}
\le(1-\lambda/\varepsilon)^{-B}
\quad(0\lt\lambda\lt\varepsilon).
\tag{8.11}
\]

In particular,
\(\Pr(Q_\varepsilon>t)\le2^B e^{-\varepsilon t/2}\).
These constants need not be sharp.

For the fixed five-player example with \(q_i=1/2\) and \(\eta_i=1\), one has \(B=5\log2/(1-e^{-1})\). At every \(0\lt\varepsilon\lt1/4\), both accuracy conditions are nontrivial, yet Corollary 5.2 and (8.11) give, on this same fixed process,

\[
\mathbb E T_\varepsilon^s=\infty\quad(s>0),
\qquad
\mathbb E e^{\lambda Q_\varepsilon}\lt \infty
\quad(0\lt\lambda\lt\varepsilon).
\tag{8.12}
\]

Here the first statement concerns strategy distance to all \(G\); the second concerns Nash payoff error. For \(\varepsilon\ge1/4\), \(Q_\varepsilon=0\) in this example, whereas \(T_\varepsilon=0\) only when \(\varepsilon\ge1/2\). Thus the heavy strategy-distance tails cannot be interpreted as heavy times to approximate the Nash set in payoff error.

### 8.4. A specified strict-dominance perturbation

The reliance on exact payoff ties can also be quantified directly. For any \(0\lt\delta\lt1\), replace the cyclic payoff by

\[
u_i^\delta(G,a_{-i})=\delta+(1-\delta)\mathbf1\{a_{i+1}=B\},
\qquad u_i^\delta(B,a_{-i})=0.
\]

The largest payoff change is \(\delta\), and the advantage of \(G\) is at least \(\delta\) at every stage. Consequently, under the incremental rates of Section 6, every sample path satisfies

\[
p_i^t(B)\le\frac1{1+c_i e^{\ell_i\delta t}}.
\tag{8.13}
\]

For \(0\lt\varepsilon\lt1\), the perturbed strategy-accuracy time is at most the deterministic integer

\[
\max_i\left\lceil
\max\left\{0,
\frac{\log((1-\varepsilon)/(c_i\varepsilon))}{\ell_i\delta}
\right\}\right\rceil.
\tag{8.14}
\]

Indeed, the cumulative payoff difference in the weight ratio is at least \(\ell_i\delta t\), proving (8.13), and solving its right-hand side for \(\varepsilon\) gives (8.14). Hence all positive moments are finite after this specified arbitrarily small perturbation. This is a precise boundary of the heavy-tail construction; it is not a statement about every perturbation, nor a new strict-equilibrium convergence mechanism.

## 9. Relation to prior results and remaining boundaries

Giannou, Vlatakis-Gkaragkounis, and Mertikopoulos [GVM21] analyze stochastic stability under regularized learning. Their mixed-equilibrium exclusion uses a nondegeneracy hypothesis, and their strictness equivalence for the settings at issue requires a generic game. Our limit is pure and non-strict in a nongeneric game with exact payoff ties. The present result does not contradict those formal theorems. In particular, initialization through an entropic choice map is interior; a comparison cannot simply appeal to other stationary boundary profiles.

Bailey, Nagarajan, and Piliouras [BNP21, Theorem 4] already show infinite expected return times to interior compact sets under assumptions on stochastic FTRL in network zero-sum games. The new object here is a time to approach an almost-sure limiting equilibrium, with divergence of **every** positive moment in a single fixed game. We do not claim that infinite mean waiting times in stochastic multiplicative weights were previously unknown.

Cai et al. [CFF24, Theorems 1--2] establish a game-independent rate obstruction for a broad class of optimistic FTRL algorithms using a family of two-player zero-sum games. Our algorithm class and game class differ: we fix a sampled vanilla EW process in a weak-dominance game, and quantify the randomness of its accuracy time within that fixed instance. The conclusions are complementary, rather than an extension of their zero-sum or algorithm-uniform theorem.

Shcherbakov and Volkov [SV10] study cyclic growth with geometric local interaction; their asynchronous model adds exactly one coordinate per step with normalized rates involving a site's own and neighboring counts. It already contains nontrivial cyclic growth behavior. Our synchronous Bernoulli/logistic transitions are different. No exact equivalence has been established that would transfer their theorems to the present accuracy times, and we do not claim invention of cyclic reinforcement as a general mechanism.

Boone and Mertikopoulos [BM23, Theorems 2--3] study stochastic stability and rates for sets closed under better replies. The all-\(G\) singleton here is not closed under better replies: a switch to \(B\) at all \(G\) loses no payoff. Their club-set rate theorem therefore does not apply. Our cycle convergence statements quantify over strictly positive initial weights. Under the support-preserving extension to boundary weights, profiles with only one player mixing and all others at \(G\) are stationary, and approach all \(G\) arbitrarily closely. Thus all \(G\) does not attract a full neighborhood of the closed simplex. These boundary initializations are not images of finite scores under a steep choice map. Definition 2 of [BM23] uses neighborhoods in the complete strategy space, and its converse proof in Appendix D restricts to a boundary face. That convention must be distinguished from a finite-score-only reading; the boundary fixed points alone do not reconcile such a reading. We state our initialization and convergence claims directly, without claiming either a refutation or a complete resolution of that interpretive issue.

Ito, Luo, Tsuchiya, and Wu [ILTW25, Proposition 1 and Theorem 4 in the cited author version] give last-iterate and equilibrium-identification guarantees for bandit Tsallis-INF in two-player zero-sum games with a unique pure equilibrium. Our Tsallis result uses sampled full counterfactual information, incremental gains, and non-strict equilibria in cyclic games. Neither its protocol nor its stopping-time statement is an instance of that bandit theorem. Cauvin, Legacci, and Mertikopoulos [CLM25, Theorem 1] bound the mean time for a player to approach some pure strategy under continuous-time stochastic FTRL, with a uniformly positive noise covariance and their regularizer assumptions. Our discrete sampled-action noise degenerates near the boundary, and our time requires all players to approach a specified limit permanently. Their finite-mean theorem does not cover this setting. These comparisons do not claim that regularizer-dependent learning rates or FTRL hitting-time estimates are new in themselves.

The results have several deliberate limits. The payoff ties are part of the construction; stability under generic perturbations of the game has not been proved. Boundary initial weights are excluded. Fixed positive learning rates are not asserted to give a general adversarial no-regret guarantee. The exact EW power-tail exponent calculation is confined to three players; Section 7 gives a separate matching stretched-exponential theorem for polynomial responses on every odd cycle. The logarithmic lower bound is not accompanied by a matching upper bound. Even-cycle paths and general interaction graphs remain incompletely classified. Vanishing-rate schedules outside the stated positive-lower-bound assumptions are not covered. The source paper's separate integrability question for eventual action fixation in strong coordination games remains open here, because our own processes never fix their realized actions to all \(G\).

The proofs are analytic. Finite arithmetic checks of the generating function and the explicit threshold formulas can verify their algebra and examples; they cannot establish an infinite-time tail or moment by sampling. Literature positioning is restricted to the original sources listed below and the stated versions; it is not a claim of exhaustive global priority. This is a research manuscript, not an assertion of external peer review or machine-checked proof.

## References and source versions

- **[DGR26]** Maurizio D'Andrea, Fabien Gensbittel, and Jérôme Renault. *Games played by Exponential Weights Algorithms*. Mathematics of Operations Research, Articles in Advance, 2026. DOI: [10.1287/moor.2025.1310](https://doi.org/10.1287/moor.2025.1310). The model, Definition 3, Example 6, and Section 7 were checked in [arXiv:2407.06676v2](https://arxiv.org/abs/2407.06676v2), dated 18 November 2026, [full text](https://arxiv.org/pdf/2407.06676v2).
- **[GVM21]** Angeliki Giannou, Emmanouil Vasileios Vlatakis-Gkaragkounis, and Panayotis Mertikopoulos. *Survival of the strictest: Stable and unstable equilibria under regularized learning with partial information*. Proceedings of the Thirty Fourth Conference on Learning Theory, PMLR 134:2147--2148, 2021. [Official record](https://proceedings.mlr.press/v134/giannou21a.html); the technical comparison also uses the [authors' 30-page full version](https://www.cs.columbia.edu/~emvlatakis/Papers/Survival_of_the_strictest__Stable_and_unstable_equilibria_under_regularized_learning_with_partial_information.pdf).
- **[BNP21]** James P. Bailey, Sai Ganesh Nagarajan, and Georgios Piliouras. *Stochastic Multiplicative Weights Updates in Zero-Sum Games*. [arXiv:2110.02134v1](https://arxiv.org/abs/2110.02134v1), 2021, [full text](https://arxiv.org/pdf/2110.02134). The comparison uses Theorem 4 and its network-zero-sum, rational fully mixed equilibrium assumptions.
- **[CFF24]** Yang Cai, Gabriele Farina, Julien Grand-Clément, Christian Kroer, Chung-Wei Lee, Haipeng Luo, and Weiqiang Zheng. *Fast Last-Iterate Convergence of Learning in Games Requires Forgetful Algorithms*. Advances in Neural Information Processing Systems 37, NeurIPS 2024, main conference track. DOI: [10.52202/079017-0737](https://doi.org/10.52202/079017-0737). [Official proceedings record](https://proceedings.neurips.cc/paper_files/paper/2024/hash/29c861b02308a57aec18990f0dfe3777-Abstract-Conference.html), [full text](https://proceedings.neurips.cc/paper_files/paper/2024/file/29c861b02308a57aec18990f0dfe3777-Paper-Conference.pdf).
- **[SV10]** Vadim Shcherbakov and Stanislav Volkov. *Stability of a growth process generated by monomer filling with nearest-neighbour cooperative effects*. Stochastic Processes and their Applications 120(6):926--948, 2010. DOI: [10.1016/j.spa.2010.01.020](https://doi.org/10.1016/j.spa.2010.01.020). The model and Theorem 2 were checked in the [author-uploaded full text](https://www.researchgate.net/publication/222659555_Stability_of_a_growth_process_generated_by_monomer_filling_with_nearest-neighbour_cooperative_effects), which identifies itself as arXiv:0905.0835v1, 6 May 2009; this does not assert verification of a later full-text version.

- **[BM23]** Victor Boone and Panayotis Mertikopoulos. *The Equivalence of Dynamic and Strategic Stability under Regularized Learning in Games*. Advances in Neural Information Processing Systems 36, NeurIPS 2023, Main Conference Track. DOI: [10.52202/075280-3434](https://doi.org/10.52202/075280-3434). [Official record](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f7e8bc4c853e3e58bc487e213c79c587-Abstract-Conference.html); [official full text](https://proceedings.neurips.cc/paper_files/paper/2023/file/f7e8bc4c853e3e58bc487e213c79c587-Paper-Conference.pdf). The comparison uses Example 3.1, Definition 2, Theorems 2--3, Corollary 2, and the Appendix D face restriction.
- **[ILTW25]** Shinji Ito, Haipeng Luo, Taira Tsuchiya, and Yue Wu. *Instance-Dependent Regret Bounds for Learning Two-Player Zero-Sum Games with Bandit Feedback*. Proceedings of the Thirty Eighth Conference on Learning Theory, PMLR 291:2858--2892, 2025. [Official record](https://proceedings.mlr.press/v291/ito25a.html). The technical comparison uses Section 4, Proposition 1 and Theorem 4 in the [author version, arXiv:2502.17625v1](https://arxiv.org/pdf/2502.17625v1); the official linked PDF was unavailable through the retrieval interface.
- **[CLM25]** Pierre-Louis Cauvin, Davide Legacci, and Panayotis Mertikopoulos. *The impact of uncertainty on regularized learning in games*. Proceedings of the 42nd International Conference on Machine Learning, PMLR 267:6920--6957, 2025. [Official record](https://proceedings.mlr.press/v267/cauvin25a.html). Model, Assumptions 1--2, Theorem 1, and its proof were checked in the [authors' 50-page version](https://polaris.imag.fr/panayotis.mertikopoulos/files/StochasticFTRL.pdf), retrieved 26 November 2026.
- **[FS97]** Yoav Freund and Robert E. Schapire. *A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting*. Journal of Computer and System Sciences 55(1):119--139, 1997. DOI: [10.1006/jcss.1997.1504](https://doi.org/10.1006/jcss.1997.1504). The classical loss budget is the zero-loss specialization of Theorem 2, equation (7), checked in the [journal text](https://cim.mcgill.ca/~dmeger/mrlRead/papers/Boosting/AdaOrig.pdf).


---

# VIII. Sharp iterated-logarithm tails

# Sharp iterated-logarithm tails for exponential weights on odd cycles

## Statement

Use the original sampled game and fixed parameters in the preceding manuscript, equation (2.1). Label the \(2m+1\ge3\) players \(0,1,\ldots,2m\) cyclically, with the target player 0. At each stage the players sample independently conditional on the past, with
\[
 \Pr(B_i\mid\mathcal F_t)=
 f_i(N_{i+1}(t)),\qquad
 f_i(k)=(1+c_i e^{\eta_i k})^{-1},\quad
 q_i=f_i(0)\in(0,1),\quad \eta_i>0.
\]
Let \(T=\tau_0(K)\) count completed stages until the \(K\)-th target success, for a fixed integer \(K\ge1\). Set
\[
 b=f_{2m}(K-1),\qquad
 R=1+\frac{b}{(1-b)q_{2m-1}},\qquad
 \alpha=\frac{\log R}{\eta_{2m-2}}.
 \tag{1}
\]
With \(L_0(t)=t\) and \(L_{j+1}(t)=\log L_j(t)\), for all sufficiently large \(t\),
\[
 \Pr(T>t)=\Theta\!\left(L_{m-1}(t)^{-\alpha}\right).
 \tag{2}
\]
The constants may depend on all fixed parameters and \(K\). Indices in (1) are relative to the target. For three players (2) is a power tail and agrees with the earlier exact power classification. For five players it has an exact power of \(\log t\). For seven and more players it identifies the additional needed logarithms.

An accuracy time is the maximum of finitely many active count times, by (2.1) of the preceding manuscript. If at least one count is active, it has the same form (2), with the minimum exponent across the active counts. This follows from a union bound and the one-count lower bounds. A matching tail constant or a regular-variation statement is outside (2).

## Upper bound

Use the alternating triangular shadow of the preceding manuscript §7.3. We recall the argument with the features relevant to the exponent. Couple using independent uniform variables at each vertex and stage. The shadow even vertex \(2m\) has iid successes of probability \(b\). Each other shadow vertex \(j=2m-1,\ldots,1\) samples at \(f_j(C_{j+1}(t))\), with \(C\) the shadow counts. Until the target reaches \(K\), the actual vertex \(2m\) has probability at least \(b\). Backward induction through the nonincreasing responses makes the real even counts no smaller than their shadows, and the real odd counts no larger. In particular, the target has success probability at least \(f_0(Z_1)\) before its stopping time, where \(Z_j=C_j(\infty)\) for odd \(j\).

The first total \(Z_{2m-1}\) decomposes into independent blocks between the successes of shadow vertex \(2m\). At its count level \(r\) the holding time has geometric law of parameter \(b\) on the positive integers, including the next success step. With \(u_r=f_{2m-1}(r)\), the corresponding number of vertex-\((2m-1)\) successes has PGF
\[
 \frac{b(1-u_r+u_r s)}{1-(1-b)(1-u_r+u_r s)}.
\]
For \(r=0\) its positive coefficients are geometric with ratio \(1/R\); its tail is at most a constant times \(R^{-z}\) at integer threshold \(z\). Because \(u_1< u_0\), the remaining blocks have a finite exponential moment at \(R\): their log PGFs at \(R\) are \(O(u_r)\) uniformly for \(r\ge1\), and the \(u_r\) sum to a finite value. Bounding the first-block tail after conditioning on the independent remaining sum shows
\[
 \Pr(Z_{2m-1}\ge z)\le C R^{-z}.
 \tag{3}
\]
The parameter \(b\) and the first-block law retain the fixed target threshold \(K\).

For another odd shadow vertex \(j\), condition on all uniforms at vertices \(j+2\) and higher. They determine \(Z_{j+2}\) and leave the two necessary fresh sequences independent. The intervening even count then dominates an iid Bernoulli count with parameter \(f_{j+1}(Z_{j+2})\). By the two-layer geometric-block bound of the preceding manuscript, Lemma 7.2,
\[
 \Pr(Z_j\ge z\mid \text{those uniforms})
 \le \exp\{S_j-z f_{j+1}(Z_{j+2})/4\},
 \qquad S_j=\sum_k f_j(k).
 \tag{4}
\]
This also proves finiteness at each step by induction from the first total. For the final conversion, \(Z_1\) is independent of all target uniforms. Conditional on \(Z_1\), the coupling bounds \(T\) by the time of \(K\) iid successes with probability \(p=f_0(Z_1)\). If \(B_t\sim\operatorname{Bin}(t,p)\), then \(\Pr(B_t< K)\le e^{K-1}E e^{-B_t}\). This gives
\[
 \Pr(T>t)\le e^{K-1}E\exp\{-(1-e^{-1})t f_0(Z_1)\}.
\]


The first exponential-to-inverse-scale conversion needs a sharper bound than a threshold split. If \(\Pr(Z\ge z)\le C e^{-a z}\) and \(f(k)\ge c e^{-\eta k}\), then \(\Pr(f(Z)\le v)\le C'v^{a/\eta}\) for \(v>0\) after enlarging the constant. Integrate this distribution function against \(s e^{-sv}\,dv\) to get
\[
 E e^{-s f(Z)}\le C'\Gamma(1+a/\eta)s^{-a/\eta}.
 \tag{5}
\]
For \(m\ge2\), apply (5) to the first use of (4), whose intervening even response is \(f_{2m-2}\); for \(m=1\) it is the final conversion with \(f_0\). This gives the exponent (1) without an extra logarithm. Each later conversion preserves the power and adds one logarithm: if the tail at \(z\) is \(O(L_r(z)^{-\alpha})\), split at \((\log s)/(2\eta)\) to bound \(E e^{-s f(Z)}\) by \(O(L_r((\log s)/(2\eta))^{-\alpha})+e^{-c\sqrt{s}}\). This is \(O(L_{r+1}(s)^{-\alpha})\). Counting the conversions proves the desired upper bound.

## Lower bound

First create the finite prefix with exactly \(K-1\) target successes and all other counts zero by requiring only vertex 0 to choose \(B\) for \(K-1\) stages. Its probability is a positive constant. The following argument starts at that state. We will prohibit additional target successes until the final survival period.

The main change to the lower bound is a randomized-length seed with the exact cost \(R^{-k}\). Under an auxiliary law force every even vertex \(0,2,\ldots,2m\) to choose \(G\). Each odd vertex then has fixed iid success probability \(q_j\), since its even successor's count is stationary and zero. Let the seed end at \(S_k\), the completed-stage time of the \(k\)-th success of vertex \(2m-1\). Vertex \(2m\) has no-success weight \((1-b)^{S_k}\) when restoring the original law. Vertex \(2m-2\) has no-success weight \(\prod_{r=0}^{k-1}(1-f_{2m-2}(r))^{G_r}\), where \(G_r\) are the independent geometric holding times with success probability \(q=q_{2m-1}\). These formulas are valid for the stopped original-path event by summing the finite path identity over all possible lengths \(S_k\). They do not condition the original uniforms on future forced outcomes.

Every other forced even vertex depends on a distinct odd sequence independent of \(S_k\) and of the seed-success sequence. Its expected no-success path weight, conditional on any deterministic seed duration, is bounded below by its infinite-window expected weight \(w_e>0\). Indeed the factors within each geometric block give
\[
 w_e=\prod_{r\ge0}\frac{q_{e+1}(1-f_e(r))}
                 {q_{e+1}+(1-q_{e+1})f_e(r)}>0
\]
by summability. These bounds multiply for the other even vertices.

For the two remaining weights the expectation factors across the seed's \(k\) blocks. Without the weight from vertex \(2m-2\), the factor at every block is
\[
 E(1-b)^{G_r}=\frac{q(1-b)}{1-(1-q)(1-b)}=\frac1R.
\]
Including that vertex's weight multiplies the block expectation by
\[
 (1-f_{2m-2}(r))\,
 \frac{1-(1-q)(1-b)}
      {1-(1-q)(1-b)+(1-q)(1-b) f_{2m-2}(r)}.
\]
The products of these ratios have a common positive lower bound by summability and \(f_{2m-2}(0)<1\). Thus the original probability of seeding \(k\) highest-odd successes while all even counts stay at their prefix values is at least \(cR^{-k}\). For \(m=1\), vertex \(2m-2\) is the target itself and there are no other even vertices.

For \(m>1\), use release windows down the remaining pairs, as in the preceding manuscript §7.4. Here are the probability details to see that the new seed state is compatible. Suppose \(N_{2r+1}\ge x_{r+1}\), and no even vertex \(0,2,\ldots,2r\) has had a new success, for \(r=m-1,\ldots,1\). Force these vertices to choose \(G\) in an auxiliary window of length \(\lceil2x_r/q_{2r-1}\rceil\). Every odd vertex below \(2r\) now uses an independent iid sequence at \(q_j\), since its successor is frozen at count zero. Previous counts can only increase the path weight of keeping the lower even vertices at their current counts. Their expected product of path weights is at least a constant, by the infinite-window calculation above and independence. The probability of fewer than \(x_r\) new successes of vertex \(2r-1\) is at most \(e^{-x_r/4}\), so the product weight restricted to success is still bounded below by a positive constant for large \(x_r\). The last forced vertex's no-success weight is at least \((1-f_{2r}(x_{r+1}))^{\lceil2x_r/q_{2r-1}\rceil}\). Restoring the original law gives a successful window probability at least
\[
 c_r\exp\{-C_r x_r f_{2r}(x_{r+1})\},
 \tag{6}
\]
uniformly over the preceding histories satisfying the stated conditions. The target's old \(K-1\) successes do not enter the response of any of these lower odd vertices. At the end, \(N_1\ge x_1\), and target survival for another \(t\) stages has conditional probability at least \(\exp(-2t f_0(x_1))\) for large \(x_1\).

Choose \(x_1=\lceil\log(t)/\eta_0\rceil\) and \(x_{r+1}=\lceil\log(x_r)/\eta_{2r}\rceil\) successively, using the highest seed \(k=x_m\). All thresholds tend to infinity. Every exponent in (6) and in the final survival factor stays bounded by the exponential upper bound on \(f\). By induction \(x_r=L_r(t)/\eta_{2r-2}+O(1)\). The original probability of the full event is therefore bounded below by
\[
 c R^{-x_m}\ge c' \exp\{-\alpha L_m(t)\}
 =c' L_{m-1}(t)^{-\alpha}.
\]
The total path includes a final no-target window of length \(t\), so its duration before the next target success exceeds \(t\) regardless of the random length of the seed. This proves (2).

## Near neighbors and limits

The odd-cycle game and the three-player power result are proved in Part VII. The proof above reuses its alternating triangular shadow, first-block structure, and successive release windows. It changes the seed to the exact race and uses (5) to retain the sharp exponent at the first conversion. That yields a matching tail for every long odd cycle, including a slower iterated logarithm than the earlier four-vertex lower bound can give when \(m>2\).

[D'Andrea–Gensbittel–Renault, DOI 10.1287/moor.2025.1310, author v2](https://arxiv.org/abs/2407.06676v2) concerns sampled exponential-weights limits and is the prior source for the motivating learning question. The comparison uses author v2, Example 6 and Section 7. Its support and equilibrium questions supply context, while the fixed-count tail on these odd cycles is the present target. The previous comparison with [Boone–Mertikopoulos, NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f7e8bc4c853e3e58bc487e213c79c587-Abstract-Conference.html) and [Cai et al., NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/29c861b02308a57aec18990f0dfe3777-Abstract-Conference.html) remains applicable to its distinct rate metrics. This part concerns the original fixed sigmoid response and the time to specified strategy accuracy. Even-cycle polarization, general interaction graphs, growing accuracy thresholds, and Nash-payoff computational complexity remain separate.

---

# IX. Three-player log-periodic survival

# Log-periodic survival in three-player sampled exponential weights

At each discrete stage three players independently sample conditional on their past. Player \(i\), with indices modulo three, plays \(B\) with probability \(f_i(N_{i+1})\), where \(N_j\) is the number of previous \(B\)'s of \(j\), and
\[
 f_i(n)=(1+c_i e^{\eta_i n})^{-1},\qquad c_i,\eta_i>0 .
\]
All counts start at zero. Let \(T_K\) be the completed-stage time of the \(K\)-th \(B\) of player zero, for a fixed integer \(K\ge1\). Set
\[
 b=f_2(K-1),\qquad q=f_1(0),\qquad
 R=1+\frac{b}{(1-b)q},\qquad \eta=\eta_0,\quad
 \alpha=\log R/\eta,\quad a_0=1/c_0.
\]

**Theorem.** There is a constant \(C_K>0\), given below, for which
\[
 t^\alpha\Pr(T_K>t)
   = C_K a_0^{-\alpha}\Phi\!\left(\frac{\log(a_0t)}{\eta}\right)+o(1),
 \qquad
 \Phi(u)=\sum_{\ell\in\mathbb Z}
           \exp\{\log R\,(u-\ell)-e^{\eta(u-\ell)}\}.
 \tag{1}
\]
The function \(\Phi\) is continuous, strictly positive, and has fundamental period one. Thus the rescaled survival has distinct subsequential limits. In particular, the power-order estimate alone does not characterize the shape even for three players. For any \(d>0\) with \(\log(d)/\eta\notin\mathbb Z\), the ratio \(\Pr(T_K>\lfloor dt\rfloor)/\Pr(T_K>t)\) has no limit along integers.

## The auxiliary no-success chain

Fix the target's count at \(K-1\), and start the two other counts at \(z,w\), respectively. In this auxiliary chain player two has iid \(B\)'s of probability \(b\), and player one uses \(f_1\) of the current count of player two. Let \(Z_s\) be the count of player one after \(s\) stages. The conditional survival probability for another \(t\) stages in the original chain started at these counts is exactly
\[
 S_{z,w}(t)=E\prod_{s=0}^{t-1}(1-f_0(Z_s)).
 \tag{2}
\]
Indeed, for any finite path of the other players, the original probability of that path and no target \(B\) is the auxiliary path probability times the displayed product. No conditioning on a future survival event is used to generate the auxiliary chain.

Partition the auxiliary time into successive blocks at a fixed count \(r\) of player two, each including the stage on which that count next increases. Each block length is geometric on the positive integers, with parameter \(b\). Player one's successes in the block are iid given this length, with probability \(q_r=f_1(r)\). The blocks, including their success counts, are independent. The success-count generating function of the \(r\)-th block is
\[
 \frac{b(1-q_r+q_rs)}{1-(1-b)(1-q_r+q_rs)}.
 \tag{3}
\]
For \(w=0\), the first block's mass at positive counts is proportional to \(R^{-k}\). All remaining blocks together have a finite \(R\)-moment, in fact a finite moment at some argument larger than \(R\). To see this, the next block has pole \(1+b/[(1-b)q_1]>R\). At any fixed argument below that pole the factors in (3) for \(r\ge1\) are \(1+O(q_r)\) with a uniform constant. Their product is finite since \(\sum_r q_r < \infty\). The same argument at a starting count \(w\ge1\) gives a terminal increment with tail \(O(R_w^{-k})\), where \(R_w=1+b/[(1-b)q_w]>R\). In either case convolve the geometric first-block tail with the finite exponential moment of the remaining blocks. In particular \(Z=\lim_s Z_s\) is finite, and at \(w=0\) its excess over \(z\) has tail bounded by \(C R^{-k}\).

We will also use an exponential tail for the time of the last success of player one. At stage \(s+1\) its probability is at most \(C E e^{-\eta_1 N_2(s)}\le C(1-b+b e^{-\eta_1})^s\), since the count of player two is \(w+\operatorname{Bin}(s,b)\). Summing proves the claim. All these bounds allow arbitrary fixed starting counts.

## The weighted terminal law

Let \(w=0\). Write \(G\) for the first success time of player two, and let \(H\) be the later of \(G\) and the last success time of player one, taking the latter as zero when there is none. Then \(H\) has an exponential tail. Let \(w_j=1-f_0(j)\), and define
\[
 V=\prod_{s=0}^{H-1} w_{Z_s},\qquad W=\frac{V}{w_Z^H}.
\]
Since \(Z_s\le Z\) and \(w_j\) is increasing, \(0 < W\le1\). On \(H\le t\) the product in (2) is exactly \(W w_Z^t\). Both quantities are at most one, so
\[
 S_{z,0}(t)=E[W w_Z^t]+O(e^{-c t}).
 \tag{4}
\]

To compute the weighted law, set
\[
 A_j=\frac{q(1-b)w_j}{1-(1-q)(1-b)w_j},\qquad
 D_j=\frac{(1-q)bw_j}{1-(1-q)(1-b)w_j},\qquad
 E_j=\frac{qbw_j}{1-(1-q)(1-b)w_j}.
\]
Inside the first block, at count \(j\) sum all repeated stages at which neither player succeeds, with weight \(w_j\) per stage. The three expressions are then the respective weighted transitions for success of player one alone, exit by player two alone, and exit by both. If \(m_z(k)\) is the mass of \(Z_G=k\) weighted by the product up through stage \(G\), this gives
\[
 m_z(k)=\left(\prod_{j=z}^{k-1} A_j\right)D_k
        +\mathbf1_{\{k>z\}}\left(\prod_{j=z}^{k-2}A_j\right)E_{k-1}
 \qquad(k\ge z).
 \tag{5}
\]
Set it to zero for \(k  <  z\). The limits satisfy \(A_\infty=1/R\), and \(D_\infty,E_\infty>0\). The product \(\prod_{j\ge z}(R A_j)\) converges to a positive number because \(0 < R A_j\le1\) and \(1-R A_j=O(f_0(j))\) is summable. Consequently
\[
 \lim_{k\to\infty} R^k m_z(k)=
 R^z(D_\infty+R E_\infty)\prod_{j\ge z}(R A_j)
 =:B_z ,
 \qquad \sup_k R^k m_z(k)\le C R^z.
 \tag{6}
\]

After the first block, the subsequent success counts of player one and their times, relative to \(G\), are independent of the first block. Call the post-block total \(Y\). Its moment \(E R^Y\) is finite by (3). For a fixed realization of this subsequent chain, the weight from stage \(G+1\) through \(H\), when the first block ends at count \(k-Y\), tends to one as \(k\to\infty\). This is a finite product since the last success time after \(G\) is finite, and its factors tend to one since the starting count increases. If there are no subsequent successes the product is empty. Thus (6) and dominated convergence give
\[
 R^k E[V\mathbf1_{\{Z=k\}}]\longrightarrow B_z E R^Y=:C(z) .
\]
The bound for dominated convergence is \(C R^z R^Y\). On \(H\le k^2\), the ratio \(W/V=w_k^{-H}\) on \(\{Z=k\}\) tends uniformly to one since \(k^2 f_0(k)\to0\). On \(H>k^2\), both weights are at most one and the probability is \(O(e^{-c k^2})\). This proves
\[
 E[W\mathbf1_{\{Z=k\}}]\sim C(z) R^{-k},
 \qquad 0 < C(z)\le C R^z .
 \tag{7}
\]

## The lattice sum

For each \(t\), let \(n=\lfloor\log(a_0t)/\eta\rfloor\) and let \(\theta=\log(a_0t)/\eta-n\in[0,1)\). For each fixed integer \(\ell\) and \(k=n+\ell\), one has
\[
 f_0(k)\sim a_0 e^{-\eta k},
 \qquad w_k^t=\exp[-e^{\eta(\theta-\ell)}]+o(1),
 \qquad t^\alpha R^{-k}=a_0^{-\alpha}R^{\theta-\ell}.
\]
The error in the second formula is uniform over \(\theta\in[0,1)\) as \(n\to\infty\). We can sum these approximations in (4) using (7) and the bound \(f_0(k)\ge c e^{-\eta k}\). The terms after rescaling are bounded for \(\ell\ge0\) by \(C'_zR^{-\ell}\). For \(\ell  <  0\) they are bounded by \(C'_zR^{-\ell}\exp[-c' e^{-\eta\ell}]\), uniformly in \(t\), omitting terms with \(n+\ell  <  0\). Both bounds are summable. This proves (1) for the fixed auxiliary state \((z,0)\) with \(C(z)\) in place of \(C_K\).

The same estimates give a useful bound \(S_{z,w}(t)\le C R^z(1+t)^{-\alpha}\) for all \(z,w\), uniformly over those starting counts. By monotone coupling, a higher initial count \(w\) of player two only decreases the count of player one compared with starting at \(w=0\), so (2) is bounded above by \(E\exp(-c t e^{-\eta(z+Y_0)})\) where \(Y_0\) is the unweighted terminal increment starting at \(w=0\). Its geometric tail implies \(\Pr(e^{-\eta Y_0}\le u)\le C u^\alpha\) for \(u\in(0,1]\). Integrating this distribution function against the Laplace kernel gives a bound \(C(t e^{-\eta z})^{-\alpha}\) when \(t e^{-\eta z}\ge1\). Otherwise the desired bound follows from \(S\le1\), with a fixed enlarged constant. For a fixed \(w\ge1\), use \(R_w>R\) and \(Y_w\) instead to get \(S_{z,w}(t)=O(t^{-\log R_w/\eta})\) for any fixed \(z\).

## Arbitrary fixed count

If \(K=1\), take \(C_1=C(0)\) from (7) with starting count \(z=0\). For \(K\ge2\), let \(\sigma=T_{K-1}\). Before hitting \(\sigma\), player two has conditional success probability at least \(b'=f_2(K-2)>b\). Couple using the action uniforms with a fresh auxiliary count of player two with iid success probability \(b'\), and a corresponding count of player one using its response. Before and at the hit, the actual player two's count is at least the auxiliary count, and the actual player one's count is at most the auxiliary one. The latter terminal count from zero has tail \(O((R')^{-k})\) with \(R'=1+b'/[(1-b')q]>R\) by (3). It depends only on the uniforms of players one and two. Conditional on those auxiliary variables, the time \(\sigma\) is bounded by the time of \(K-1\) successes of the target uniforms at constant probability \(f_0\) of that auxiliary terminal count. For \(J_t\sim\operatorname{Bin}(t,p)\), the estimate \(\Pr(J_t < K-1)\le e^{K-2}\exp[-(1-e^{-1})tp]\) and the preceding Laplace argument therefore give \(\Pr(\sigma>t)=O(t^{-\log R'/\eta})\). This also proves finiteness of \(\sigma\) almost surely.

Write \((Z_\sigma,U_\sigma)=(N_1(\sigma),N_2(\sigma))\) for the actual counts at the hit. The auxiliary tail gives \(E R^{Z_\sigma}  <  \infty\). For the contribution to \(\Pr(T_K>t)\) with \(\sigma\le t/2\), the Markov property gives the expectation of \(S_{Z_\sigma,U_\sigma}(t-\sigma)\) on that event. The uniform upper bound after (7), rescaled by \(t^\alpha\), is at most \(C R^{Z_\sigma}\) there. For each fixed starting outcome with finite \(\sigma\), the asymptotic with \((t-\sigma)/t\to1\) and continuity of the phase replaces the leading term by \(C(Z_\sigma)a_0^{-\alpha}\Phi(\log(a_0t)/\eta)\) on \(U_\sigma=0\), and by zero for \(U_\sigma\ge1\). The convergence concerns the difference from the displayed periodic expression. Dominated convergence now proves (1), since the contribution with \(\sigma>t/2\) is \(o(t^{-\alpha})\). In particular
\[
 C_K=E[C(Z_\sigma)\mathbf1_{\{U_\sigma=0\}}]\in(0,\infty).
\]
Positivity follows by considering the positive-probability prefix in which only the target chooses \(B\) in each of the first \(K-1\) stages.

## Nonconstancy and comparison

The series defining \(\Phi\) is absolutely and uniformly convergent on a period, by the same two summable bounds. Its Fourier coefficient at integer \(j\) is
\[
 \int_0^1\Phi(u)e^{-2\pi iju}\,du
   =\int_{\mathbb R} e^{(\log R-2\pi ij)x-e^{\eta x}}\,dx
   =\eta^{-1}\Gamma(\alpha-2\pi ij/\eta).
\]
The gamma function has no zeros on this line, so the first coefficient is nonzero, and the fundamental period is one. The phase of integer \(t\) can approach any point modulo one, by rounding \(a_0^{-1}e^{\eta(n+u)}\). If the ratio at multiplier \(d>0\) had a limit, the function \(\Phi(u+\log(d)/\eta)/\Phi(u)\) would have to be constant. Its constant would be one, by integrating the translates of \(\Phi\) over a period. This is possible only at the integer periods.

D'Andrea, Gensbittel and Renault give the general sampled exponential-weights framework and motivate the non-strict equilibrium question. The preceding odd-cycle result already computes the power exponent for three players or the iterated-logarithmic tail order on longer odd cycles. The weighted law (7) and its preservation at each fixed target count provide the new refinement here. The Fourier calculation uses the standard periodization of a lattice harmonic sum, as in Flajolet, Gourdon and Dumas. Longer odd cycles with several intervening amplification steps are outside (1). [D'Andrea–Gensbittel–Renault, Mathematics of Operations Research](https://doi.org/10.1287/moor.2025.1310) [Flajolet–Gourdon–Dumas, Theoretical Computer Science](https://doi.org/10.1016/0304-3975(95)00002-E)

---

# X. Critical selection on connected undirected graphs

## 1. Model, coefficient feasibility, and theorem

Let \(W\) be a finite symmetric nonnegative \(d\times d\) matrix with zero diagonal. Its undirected support graph \(G=(V,E)\) is connected, with \(d\ge2\). For every edge \(e=\{i,j\}\), write

\[
b_e=e_i+e_j,\qquad w_e=w_{ij}>0.
\]

Let \(\lambda_i>0\) and \(h_i\ge\lambda_i\). At integer times let the nonnegative integer counts have Bernoulli increments with predictable conditional marginals

\[
N_i(t+1)=N_i(t)+X_i(t),\qquad
\mathbb E[X_i(t)\mid\mathcal F_t]
=\pi_i(t)=\frac{\lambda_i}{h_i+(WN(t))_i}.
\tag{U1}
\]

Initial counts are fixed and finite. The assumption \(h_i\ge\lambda_i\) makes (U1) a valid probability, even when all counts vanish. Taking \(h_i>\lambda_i\) makes all finite-state probabilities strictly between zero and one. Conditional independence among simultaneous coordinates is not needed for the theorem.

The coefficient assumption is the following finite linear feasibility condition:

\[
\text{there are }\alpha_e>0\ (e\in E)
\quad\text{such that}\quad
\sum_{e\in E}\alpha_e b_e=2\lambda.
\tag{U2}
\]

Thus each vertex receives the prescribed mass \(2\lambda_i\) from strictly positive masses on all incident edges. This condition depends on the support and response coefficients; it is not automatic from connectedness or the presence of an odd cycle. It can be checked by maximizing \(\varepsilon\) subject to
\(\sum_e\alpha_e b_e=2\lambda\), \(\alpha_e\ge\varepsilon\): strict feasibility means the maximum is positive.

**Theorem U (critical graph selection).** Under (U1)--(U2), there exists a strictly positive finite random vector \(Z\) such that, simultaneously for all vertices,

\[
\frac{N_i(t)}{\sqrt t}\longrightarrow Z_i,\qquad
\sqrt t\,\pi_i(t)\longrightarrow Z_i/2
\quad\text{almost surely},
\tag{U3}
\]

and

\[
Z_i(WZ)_i=2\lambda_i.
\tag{U4}
\]

The form of \(Z\) is completely determined up to the following distinction.

1. If \(G\) is not bipartite, (U4) has a unique positive solution \(z\), and \(Z=z\) almost surely. The limiting amplitudes are deterministic and independent of the finite initial counts and the constants \(h_i\).
2. If \(G\) is bipartite, let \(\sigma_i=1\) on one part and \(\sigma_i=-1\) on the other. There is a unique positive solution \(z\) of (U4) with \(\sum_i\sigma_i\log z_i=0\). Every positive solution is
   \[
   z_i(c)=e^{c\sigma_i}z_i,\qquad c\in\mathbb R.
   \tag{U5}
   \]
   There is a finite real random variable \(C\) such that \(Z_i=e^{C\sigma_i}z_i\) almost surely.

The second assertion proves convergence to one finite member of the family, not merely convergence in distance to that family. In particular, neither \(C=+\infty\) nor \(C=-\infty\) is possible. It does not assert that \(C\) is nondegenerate or has full support for every allowed graph and every within-stage dependence rule. The complete-bipartite model in Part VI supplies full-support examples under its additional sampling assumptions.

The coefficient feasibility (U2) is equivalent to existence of a positive solution of (U4). Thus the assumption has an exact deterministic interpretation. The theorem does not classify coefficient vectors on or outside the boundary of this positive-scaling region.

## 2. The classical scaling geometry, proved here for completeness

Define the smooth convex potential on \(\mathbb R^d\)

\[
V(y)=\sum_{\{i,j\}\in E}w_{ij}e^{y_i+y_j}
-2\sum_i\lambda_i y_i.
\tag{U6}
\]

For \(r_i=e^{y_i}\), put \(d_i(y)=r_i(Wr)_i\). Then

\[
\partial_i V(y)=d_i(y)-2\lambda_i,
\qquad
\nabla^2 V(y)=\sum_{e\in E}w_e e^{b_e\cdot y}b_eb_e^{\mathsf T}.
\tag{U7}
\]

Let

\[
K=\{k:b_e\cdot k=0\text{ for all }e\},\qquad
S=K^\perp=\operatorname{span}\{b_e:e\in E\}.
\]

Because the support is connected, propagating the equation \(k_i=-k_j\) along edges proves:

- if an odd cycle exists, \(K=\{0\}\);
- if the graph is bipartite, \(K=\mathbb R\sigma\).

Under (U2),

\[
V(y)=\sum_{e\in E}
\left[w_e e^{b_e\cdot y}-\alpha_e(b_e\cdot y)\right].
\tag{U8}
\]

Every scalar function \(u\mapsto w_e e^u-\alpha_eu\) is bounded below and tends to infinity at both ends, since \(\alpha_e>0\). Hence a bounded sublevel of \(V\) bounds every edge sum \(b_e\cdot y\). The map \(y\mapsto(b_e\cdot y)_e\) is injective on \(S\), so the projection of such a sublevel onto \(S\) is compact. The potential is invariant under translations by \(K\) and strictly convex on \(S\). It therefore has a unique minimizer \(u_*\in S\). Its gradient belongs to \(S\), so minimization on \(S\) gives the full equation \(\nabla V(u_*)=0\).

Consequently \(z=e^{u_*}\) solves (U4), and all solutions are \(e^{u_*+k}\), \(k\in K\). This proves the stated deterministic/one-dimensional distinction. Conversely, a positive solution \(z\) gives the strictly positive edge masses

\[
\alpha_e=w_{ij}z_iz_j
\]

in (U2). Thus feasibility and positive scaling are equivalent.

This is a special case of classical symmetric diagonal scaling: the diagonal matrix \(D=\operatorname{diag}(z)\) makes \(DWD\) have row sums \(2\lambda\). In particular, the DAD existence problem, the convex scaling potential, and bipartite scaling freedom are background tools rather than novelty claims. A primary reference is Richard A. Brualdi, “The DAD theorem for arbitrary row sums,” *Proceedings of the American Mathematical Society* 45 (1974), 189--194, DOI [10.1090/S0002-9939-1974-0354737-8](https://doi.org/10.1090/S0002-9939-1974-0354737-8).

## 3. Counts, compensators, and a martingale estimate

Write

\[
A_i(n)=\sum_{t< n}\pi_i(t),\qquad
H_i(n)=1+N_i(0)+A_i(n),\qquad
M_i(n)=N_i(n)-N_i(0)-A_i(n).
\]

The bounded increments imply \(N_j(n)\le N_j(0)+n\), hence \(\pi_i(n)\ge c_i/(1+n)\) for a deterministic \(c_i>0\). Thus \(A_i(n)\to\infty\) at least logarithmically.

We use the following elementary martingale fact. If \(D_n=X_n-\pi_n\), \(A_n=\sum_{t< n}\pi_t\), and \(q>1/2\), then

\[
\sum_n
\frac{\mathbb E[D_n^2\mid\mathcal F_n]}
{(1+A_{n+1})^{2q}}
\le
\sum_n\frac{\pi_n}{(1+A_{n+1})^{2q}}
\le \int_0^\infty(1+x)^{-2q}\,dx<\infty.
\tag{U9}
\]

The denominator is predictable. The martingale series
\(\sum_nD_n/(1+A_{n+1})^q\) converges almost surely and in \(L^2\). On \(A_n\to\infty\), the pathwise Kronecker lemma gives

\[
M_n=o((1+A_n)^q).
\tag{U10}
\]

Taking \(q=1\) first proves \(N_i/H_i\to1\). This relative law and all later pathwise estimates hold simultaneously for the finite number of coordinates.

## 4. The missing critical bootstrap: square-root powers without a contraction

Fix a positive solution \(z\) of (U4), and choose any \(0<\eta<1/2\). We prove, on every path on which the relative laws hold,

\[
c(\omega)t^{1/2-\eta}
\le H_i(t)\le C(\omega)t^{1/2+\eta}
\quad\text{eventually, for every }i.
\tag{U11}
\]

For every sufficiently small \(\varepsilon>0\), after a finite random time, simultaneously for all \(i\),

\[
(1-\varepsilon)H_i(t)\le N_i(t)\le(1+\varepsilon)H_i(t),
\qquad
h_i\le\varepsilon(WH(t))_i.
\]

The second assertion holds because all coordinates of \(H\) diverge and every row is nonzero. Consequently

\[
\frac{\lambda_i}{(1+2\varepsilon)(WH(t))_i}
\le\pi_i(t)\le
\frac{\lambda_i}{(1-\varepsilon)(WH(t))_i}.
\tag{U12}
\]

Consider the time-dependent rectangle

\[
U^{-1}z_it^{1/2-\eta}
\le H_i(t)\le
Uz_it^{1/2+\eta},
\qquad U\ge1.
\tag{U13}
\]

Whenever (U13) holds at time \(t\), equation (U4) and (U12) give

\[
\frac{z_i}{2(1+2\varepsilon)U}t^{-1/2-\eta}
\le H_i(t+1)-H_i(t)
\le
\frac{Uz_i}{2(1-\varepsilon)}t^{-1/2+\eta}.
\tag{U14}
\]

Choose \(\varepsilon\) so small that

\[
\frac1{2(1+2\varepsilon)}>1/2-\eta,\qquad
\frac1{2(1-\varepsilon)}<1/2+\eta.
\]

Then, for all sufficiently large integer \(t\), the lower bound in (U14) is at least the increment of the lower boundary of (U13), and the upper bound is at most the increment of its upper boundary. The latter comparison uses
\((t+1)^{1/2+\eta}-t^{1/2+\eta}\sim(1/2+\eta)t^{-1/2+\eta}\).
These strict inequalities are independent of \(U\).

Choose a starting time \(T\) after all these comparisons hold, and then choose a finite \(U\) large enough that (U13) contains \(H(T)\). Discrete induction makes the rectangle invariant for every integer \(t\ge T\). This proves (U11). Taking a countable sequence \(\eta\downarrow0\) gives

\[
N_i(t)=t^{1/2+o(1)},\qquad
H_i(t)=t^{1/2+o(1)},\qquad
A_i(t)=t^{1/2+o(1)}.
\tag{U15}
\]

This argument uses slope slack from the two slightly different powers \(1/2-\eta\) and \(1/2+\eta\); it does not apply the invalid strict-contraction argument at \(p=1\).

Applying (U10) with \(q>1/2\) arbitrarily close to \(1/2\), and using (U15), yields

\[
|M_i(t)|=O_\omega(t^{1/4+\eta})
\quad\text{for every }\eta>0.
\tag{U16}
\]

## 5. An integrably perturbed gradient flow for log-compensators

Interpolate \(H_i\) linearly between integer times, so that \(H_i'(t)=\pi_i(\lfloor t\rfloor)\) almost everywhere. For \(t=e^s\ge1\), set

\[
y_i(s)=\log H_i(e^s)-s/2,\qquad r_i(s)=e^{y_i(s)}.
\]

Equation (U15) says \(y_i(s)=o(s)\). If \(n=\lfloor t\rfloor\), then

\[
N_i(n)-H_i(t)=M_i(n)-1-(t-n)\pi_i(n)
=O_\omega(t^{1/4+\eta})
\tag{U17}
\]

for every \(\eta>0\). Since \((WH(t))_i=t^{1/2+o(1)}\), (U17) implies

\[
h_i+(WN(n))_i
=(WH(t))_i[1+O_\omega(t^{-1/4+o(1)})].
\]

Differentiating the log-compensator, with the derivative understood almost everywhere,

\[
\begin{aligned}
y_i'(s)
&=\frac{t\,\pi_i(n)}{H_i(t)}-\frac12\\
&=\frac{\lambda_i}{r_i(s)(Wr(s))_i}-\frac12+e_i(s)\\
&=-\frac{\partial_iV(y(s))}{2d_i(y(s))}+e_i(s).
\end{aligned}
\tag{U18}
\]

Because \(r_i=e^{o(s)}\), the error has the concrete bound

\[
\|e(s)\|\le C(\omega)e^{-s/8}
\quad\text{for all sufficiently large }s.
\tag{U19}
\]

Indeed the relative score error is \(t^{-1/4+o(1)}\), and multiplication by
\(t\lambda_i/[H_i(t)(WH(t))_i]=t^{o(1)}\) preserves this exponent. Any fixed decay exponent less than \(1/4\) could be used in place of \(1/8\). No stochastic approximation theorem is being invoked here: (U18) is a pathwise differential identity for the interpolated compensators with an explicitly bounded error.

## 6. Coercivity prevents collapse

Along (U18),

\[
\frac{d}{ds}V(y(s))
=-\sum_i\frac{(\partial_iV(y(s)))^2}{2d_i(y(s))}
+\nabla V(y(s))\cdot e(s)
\quad\text{a.e.}
\tag{U20}
\]

Because \(y_i(s)=o(s)\), every \(d_i(y(s))\) and every gradient coordinate are \(e^{o(s)}\) in absolute upper bound. Thus (U19) implies

\[
\int^\infty|\nabla V(y(s))\cdot e(s)|\,ds<\infty.
\tag{U21}
\]

The potential is bounded below by (U8). Integrating (U20) therefore proves that \(V(y(s))\) remains bounded above and that its nonnegative dissipation is integrable. By the coercivity proved in Section 2, the projected path
\(u(s)=P_S y(s)\) stays in a compact subset of \(S\). In particular, all edge sums and all \(d_i(y(s))\) are bounded above and below by strictly positive finite constants.

The original unprojected \(y(s)\) need not yet be bounded in the bipartite case. That missing neutral direction is addressed next; boundedness of the potential alone is not being mistaken for boundedness of \(y\).

## 7. Convergence of the transverse and neutral coordinates

The potential depends only on \(u=P_Sy\). On the compact convex hull of the projected path and \(u_*\), its Hessian restricted to \(S\) has a strictly positive lower eigenvalue: every edge coefficient \(w_e e^{b_e\cdot u}\) is bounded below, and the edge vectors span \(S\). The Hessian is also bounded above. Thus the usual finite-dimensional strong-convexity inequalities hold there:

\[
c_1\|u-u_*\|^2
\le V(u)-V(u_*)\le c_2\|u-u_*\|^2,
\]

\[
\|\nabla V(u)\|^2\ge c_3[V(u)-V(u_*)],
\qquad
\|\nabla V(u)\|\le c_4\sqrt{V(u)-V(u_*)}.
\]

Combining these with (U20), the positive upper bound on all \(d_i\), and Young's inequality, the nonnegative energy gap \(E(s)=V(u(s))-V(u_*)\) satisfies

\[
E'(s)\le-c_5E(s)+c_6\|e(s)\|^2
\quad\text{a.e.}
\tag{U22}
\]

Together with (U19), elementary integration of this scalar inequality gives
\(E(s)=O_\omega(e^{-c_7s})\) for some \(c_7>0\), after weakening the exponent if necessary. Consequently

\[
\|u(s)-u_*\|=O_\omega(e^{-c_8s}).
\tag{U23}
\]

For a nonbipartite graph, \(S=\mathbb R^d\), so this already gives \(y(s)\to u_*\).

For a bipartite graph write

\[
y(s)=u(s)+c(s)\sigma,\qquad
c(s)=\frac{\sigma\cdot y(s)}{\|\sigma\|^2}.
\]

The unperturbed vector field
\(G_i(y)=\lambda_i/d_i(y)-1/2\) depends only on edge sums, hence only on \(u\), and \(G(u_*)=0\). It is Lipschitz on the compact projected region. Projecting (U18) onto \(\sigma\) gives

\[
|c'(s)|\le C\|u(s)-u_*\|+C\|e(s)\|.
\tag{U24}
\]

The right side is integrable by (U19) and (U23). Hence \(c(s)\) converges to a finite real random limit \(C\). We obtain
\(H_i(t)/\sqrt t\to e^{u_{*,i}+C\sigma_i}\).
The difference between \(N_i(t)\) and \(H_i(t)\) divided by \(\sqrt t\) vanishes by (U16). This proves the count part of (U3). Substitution into (U1), followed by (U4), gives its probability part and completes the proof.

## 8. Deterministic edge observables despite a neutral random amplitude

For every edge \(\{i,j\}\), the product \(Z_iZ_j=z_iz_j\) is deterministic, including in the bipartite case. Therefore

\[
\frac{N_i(t)N_j(t)}t\longrightarrow z_iz_j,
\qquad
t\pi_i(t)\pi_j(t)\longrightarrow z_iz_j/4
\quad\text{almost surely}.
\tag{U25}
\]

Also

\[
\frac{N(t)^{\mathsf T}WN(t)}{2t}
\longrightarrow\sum_i\lambda_i.
\tag{U26}
\]

In the bipartite case, ratios of counts within either part converge to deterministic ratios \(z_i/z_j\). Products of counts across the two parts have deterministic leading coefficients, even when that particular pair is not an edge. The remaining freedom is exactly the common multiplicative factor on one part and its reciprocal on the other.

The linearized log-coordinate drift makes the source of this freedom explicit. At any equilibrium define

\[
P_{ij}=\frac{w_{ij}z_j}{(Wz)_i}.
\]

This is a stochastic matrix, and
\(\lambda_iP_{ij}=\tfrac12w_{ij}z_iz_j=\lambda_jP_{ji}\), so it is reversible. Direct differentiation gives the Jacobian

\[
DG=-\tfrac12(I+P).
\tag{U27}
\]

Its zero mode is exactly the eigenvalue \(-1\) of the connected reversible walk, which occurs precisely for a bipartite support. All other modes have strictly negative real eigenvalues. This identity explains the topology of the limiting family; no fluctuation CLT or uniform spectral convergence rate is asserted.

For a disconnected graph with no isolated vertices and the same strict feasibility on its support, apply Theorem U to each connected component. Each nonbipartite component has deterministic amplitudes, while each bipartite component contributes one finite scalar to the limiting amplitude family. The scalars of different components need not be independent, since no independence of their driving randomness was assumed. This identifies the dimension of the admissible limiting family, without asserting that every mode is nondegenerate under every coupling.

## 9. Explicit examples and an essential obstruction

### A triangle: coefficients matter even on a graph with an odd cycle

For the three-vertex complete graph with unit edge weights, (U2) is equivalent to the strict triangle inequalities

\[
\lambda_1<\lambda_2+\lambda_3,\quad
\lambda_2<\lambda_1+\lambda_3,\quad
\lambda_3<\lambda_1+\lambda_2.
\]

The edge masses are
\(\alpha_{12}=\lambda_1+\lambda_2-\lambda_3\),
\(\alpha_{13}=\lambda_1+\lambda_3-\lambda_2\),
and \(\alpha_{23}=\lambda_2+\lambda_3-\lambda_1\). The unique amplitudes are

\[
z_1=\sqrt{\alpha_{12}\alpha_{13}/\alpha_{23}},\quad
z_2=\sqrt{\alpha_{12}\alpha_{23}/\alpha_{13}},\quad
z_3=\sqrt{\alpha_{13}\alpha_{23}/\alpha_{12}}.
\]

For \(\lambda_1=\lambda_2=\lambda_3=1\), every \(N_i(t)\sim\sqrt t\) almost surely.

By contrast, \(\lambda=(100,1,1)\) violates feasibility. There cannot be a positive square-root amplitude: the equations would require
\(z_1(z_2+z_3)=200\), while adding the other two equations gives
\(z_1(z_2+z_3)+2z_2z_3=4\). This disproves any unqualified claim that strong connectivity plus nonbipartiteness alone forces deterministic positive square-root amplitudes. The actual asymptotic regime in this infeasible example is not asserted by Theorem U.

### Arbitrary support with an explicit feasible coefficient choice

For any connected symmetric nonnegative \(W\) with zero diagonal, set

\[
\lambda_i=\tfrac12\sum_jw_{ij}.
\]

Then \(z_i=1\) solves (U4), with edge certificate \(\alpha_e=w_e>0\). Hence every nonbipartite such graph has
\(N_i(t)/\sqrt t\to1\) for all \(i\). Every bipartite such graph has
\(N_i(t)/\sqrt t\to e^{C\sigma_i}\), with finite \(C\). This includes sparse graphs with arbitrary degrees and weights; no complete-bipartite aggregation is used.

### Relation to the complete-bipartite theorem

For a complete bipartite support, strict feasibility reduces to equality of the two total coefficient masses, together with positivity of the individual \(\lambda_i\). If the common mass is \(L\), the explicit certificate
\(\alpha_{ij}=2\lambda_i\lambda_j/L\) is positive. The complete-bipartite theorem in Part VI, in its population-aggregation model, also treats unequal masses, obtains unequal powers, and under independent sampling proves a full-support random amplitude. The present theorem extends the balanced critical square-root regime to arbitrary connected undirected weighted supports; it does not re-count that complete-bipartite special case as an independent invention.

## 10. Scope

- The proof covers arbitrary dependence among coordinates at the same stage, subject to the conditional marginals (U1).
- Exact reciprocal response is used to obtain the integrable perturbation in (U19). An arbitrary \(f_i(s)\sim\lambda_i/s\) can have slowly vanishing relative errors that accumulate along the neutral bipartite mode. Such responses are not silently included.
- Symmetry and strict edge feasibility are substantive assumptions. General directed supports, boundary coefficient vectors, and infeasible coefficient vectors require additional analysis.
- The theorem proves a finite positive limit in the bipartite family without claiming its law or nondegeneracy in every model.
- DAD scaling, convex potentials, reversibility, and martingale normalization are established tools. The stochastic graph selection law is the distinct assertion studied here.

---

# XI. References for the graph and coordination results

The cyclic parts contain their original reference lists and source-version notes. The following records support Parts I–VI, S, and X. Retrieval limits are attached to the relevant comparison; an unavailable full text is not used as a theorem premise.

- **[DGR]** Maurizio D'Andrea, Fabien Gensbittel, and Jérôme Renault. *Games played by Exponential Weights Algorithms*. Mathematics of Operations Research, Articles in Advance. DOI [10.1287/moor.2025.1310](https://doi.org/10.1287/moor.2025.1310). Full author text read: [arXiv:2407.06676v2](https://arxiv.org/abs/2407.06676v2), 18 November 2026; [PDF](https://arxiv.org/pdf/2407.06676). Publication metadata checked against the [Toulouse School of Economics record](https://www.tse-fr.eu/publications/journal-article/games-played-exponential-weights-algorithms). The comparisons use that author version, particularly Sections 5 and 7, rather than asserting that the publisher typesetting was retrieved.

- **[BM23]** Victor Boone and Panayotis Mertikopoulos. *The Equivalence of Dynamic and Strategic Stability under Regularized Learning in Games*. Advances in Neural Information Processing Systems 36, Main Conference Track, 2023. DOI [10.52202/075280-3434](https://doi.org/10.52202/075280-3434). [Official proceedings record](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f7e8bc4c853e3e58bc487e213c79c587-Abstract-Conference.html) and [full paper](https://proceedings.neurips.cc/paper_files/paper/2023/file/f7e8bc4c853e3e58bc487e213c79c587-Paper-Conference.pdf). The relevant comparisons use Definition 2, Theorems 2–3, Corollary 2, and the continuous finite-boundary kernel assumption.

- **[CFF24]** Yang Cai, Gabriele Farina, Julien Grand-Clément, Christian Kroer, Chung-Wei Lee, Haipeng Luo, and Weiqiang Zheng. *Fast Last-Iterate Convergence of Learning in Games Requires Forgetful Algorithms*. Advances in Neural Information Processing Systems 37, Main Conference Track, 2024. DOI [10.52202/079017-0737](https://doi.org/10.52202/079017-0737). [Official record](https://proceedings.neurips.cc/paper_files/paper/2024/hash/29c861b02308a57aec18990f0dfe3777-Abstract-Conference.html) and [full paper](https://proceedings.neurips.cc/paper_files/paper/2024/file/29c861b02308a57aec18990f0dfe3777-Paper-Conference.pdf).

- **[K19]** Gursharn Kaur. *Negatively reinforced balanced urn schemes*. Advances in Applied Mathematics 105, 48–82, 2019. DOI [10.1016/j.aam.2019.01.001](https://doi.org/10.1016/j.aam.2019.01.001). Full [author manuscript](https://arxiv.org/pdf/1808.00796).

- **[KS25]** Gursharn Kaur and Neeraja Sahasrabudhe. *Interacting urns on directed networks with node-dependent sampling and reinforcement*. Journal of Applied Probability 62(3), 972–996, 2025. DOI [10.1017/jpr.2024.105](https://doi.org/10.1017/jpr.2024.105). [Publisher full text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8B0B012549F054F6100F7A65468E8DC0/S0021900224001050a.pdf/interacting-urns-on-directed-networks-with-node-dependent-sampling-and-reinforcement.pdf).

- **[DKS26]** Dahiya, Kaur, and Sahasrabudhe. *Interacting Stochastic Systems with Agent-Based Sampling and Connection-Based Reinforcement*. [arXiv:2610.13884](https://arxiv.org/abs/2610.13884), October 2026. Abstract-level comparison only; the full text was not accessible. Its broad graph and reinforcement themes are not claimed as new here, and no theorem-level nonoverlap is certified.

- **[ACGN26]** Giacomo Aletti, Irene Crimaldi, Andrea Ghiglietti, and Federico Nutarelli. *Modeling Innovation Ecosystem Dynamics through Interacting Reinforced Bernoulli Processes*. Research Policy 55(9), article 105587, 2026. DOI [10.1016/j.respol.2026.105587](https://doi.org/10.1016/j.respol.2026.105587). Full author text read: [arXiv:2505.13364v3](https://arxiv.org/pdf/2505.13364), 9 April 2026.

- **[IDULL20]** Iacopo Iacopini, Gabriele Di Bona, Enrico Ubaldi, Vittorio Loreto, and Vito Latora. *Interacting Discovery Processes on Complex Networks*. Physical Review Letters 125, 248301, 2020. DOI [10.1103/PhysRevLett.125.248301](https://doi.org/10.1103/PhysRevLett.125.248301). [Publisher full text](https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.125.248301).

- **[D90]** Burgess Davis. *Reinforced random walk*. Probability Theory and Related Fields 84, 203–229, 1990. DOI [10.1007/BF01197845](https://doi.org/10.1007/BF01197845). Publisher metadata and abstract were checked; the subscription full text was not retrieved. The exponential-clock argument used here is given in full, without relying on an unread proof.

- **[JT87]** Paul Joyce and Simon Tavaré. *Cycles, permutations and the structure of the Yule process with immigration*. Stochastic Processes and their Applications 25, 309–314, 1987. [Author-hosted full text](https://www.columbia.edu/cu/simontavare/STpapers-pdf/JT87.pdf).

- **[DJT24]** Poly H. da Silva, Arash Jamshidpey, and Simon Tavaré. *Another view of sequential sampling in the birth process with immigration*. Journal of Mathematical Biology 88, article 27, 2024. DOI [10.1007/s00285-023-02041-0](https://doi.org/10.1007/s00285-023-02041-0). [Publisher full text](https://link.springer.com/article/10.1007/s00285-023-02041-0).

- **[IZ09]** Hemant Ishwaran and Mahmoud Zarepour. *Series representations for multivariate generalized gamma processes via a scale invariance principle*. Statistica Sinica 19, 1665–1682, 2009. [Publisher full text](https://www3.stat.sinica.edu.tw/sstest/oldpdf/A19n417.pdf). Shared-Poisson dependence and Gamma process constructions are prior tools.

- **[B09]** Lennart Bondesson. *On univariate and bivariate generalized gamma convolutions*. Journal of Statistical Planning and Inference 139(11), 3759–3765, 2009. DOI [10.1016/j.jspi.2009.05.015](https://doi.org/10.1016/j.jspi.2009.05.015). Publisher abstract only; no particular theorem or formula from the inaccessible full text is used.

- **[Br74]** Richard A. Brualdi. *The DAD theorem for arbitrary row sums*. Proceedings of the American Mathematical Society 45, 189–194, 1974. DOI [10.1090/S0002-9939-1974-0354737-8](https://doi.org/10.1090/S0002-9939-1974-0354737-8). Symmetric positive diagonal scaling is classical; Part X includes the required finite-dimensional proof and attributes that component separately from the stochastic limit.

- **[BBCL15]** Michel Benaïm, Itai Benjamini, Jun Chen, and Yuri Lima. *A generalized Pólya's urn with graph based interactions*. Random Structures & Algorithms 46(4), 614–634, 2015. DOI [10.1002/rsa.20523](https://doi.org/10.1002/rsa.20523). Full [author manuscript](https://arxiv.org/pdf/1211.1247).

- **[CL14]** Jun Chen and Cyrille Lucas. *A generalized Pólya's urn with graph based interactions: convergence at linearity*. Electronic Communications in Probability 19, no. 67, 1–13, 2014. DOI [10.1214/ECP.v19-3094](https://doi.org/10.1214/ECP.v19-3094). Full [author manuscript](https://arxiv.org/pdf/1306.5465) and [journal PDF](https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/3094/3094-18886-3-PB.pdf).

- **[L16]** Yuri Lima. *Graph-based Pólya's urn: completion of the linear case*. Stochastics and Dynamics 16(2), 2016. DOI [10.1142/S0219493716600078](https://doi.org/10.1142/S0219493716600078). Full [author manuscript](https://arxiv.org/pdf/1409.7826). Its balanced-bipartite point-convergence conclusion is prior work; [ABL25, Remark 4.2] corrects a step in the transverse-contraction argument. The comparison does not treat this point-convergence question as open, and Part X supplies its own Hessian and contraction proof.

- **[K20]** Peter Kevei. *Regularly log-periodic functions and some applications*. Probability and Mathematical Statistics 40(1), 159–182, 2020. DOI [10.37190/0208-4147.40.1.10](https://doi.org/10.37190/0208-4147.40.1.10). [Publisher full text](https://www.math.uni.wroc.pl/~pms/files_doi/f1659/f1659.pdf). The theory of log-periodic asymptotics is prior background; Part IX concerns its specific sampled-chain identification.

- **[MS20]** Mikhail Menshikov and Vadim Shcherbakov. *Localisation in a growth model with interaction. Arbitrary graphs*. ALEA 17, 473–489, 2020. DOI [10.30757/ALEA.v17-19](https://doi.org/10.30757/ALEA.v17-19). [Publisher full text](https://alea.impa.br/articles/v17/17-19.pdf). Its normalized one-coordinate attractive growth law differs from the synchronous inhibitory count response considered here.


- **[ABL25]** Pedro Alves, Matheus Barros, and Yuri Lima. *Pólya urns on hypergraphs*. Nonlinearity 38(7), article 075004, 2025. DOI [10.1088/1361-6544/addbbc](https://doi.org/10.1088/1361-6544/addbbc). Full [author manuscript](https://arxiv.org/pdf/2310.00159), version 2, 21 May 2025. The graph and hypergraph incidence-kernel comparison uses its displayed transition rule, Theorem 1.1, and Remark 4.2; the latter corrects the indicated proof step in [L16].
