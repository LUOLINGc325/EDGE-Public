# Capacity and temporal order in finite-advice online conversion

## Abstract

We determine how known capacity constraints change the amount of trusted finite advice needed for online conversion with switching costs. For uniformly bounded and uniformly Lipschitz purchase gradients, we obtain matching advice bounds throughout the entire uniform-capacity range, at sufficiently small additive regret. If the common capacity is $d$, the movable minority mass is $r=\min\{1,Td-1\}$ and its effective coordinate cap is $a=\min\{d,r\}$. The answer is the binomial entropy order $\Psi(T,\max\{r/a,Sr^2/\varepsilon\})$, where $\Psi(T,M)=T\log_2(1+M/T)+M\log_2(1+T/M)$. The capacity term already occurs for linear costs, whose exact advice complexity is $\Theta((r/a)\log(1+Ta/r))$. We then show that a capacity multiset does not determine information complexity: two permutations of the same capacities, arbitrarily close to uniform, have respective complexities $\Theta(\log T)$ and $\Theta(T)$ at identical accuracy. For near-saturated heterogeneous profiles with $\rho$ constant-capacity runs, we give an all-accuracy upper bound consisting of $O(\rho\log(1+T/\rho))$ geometry bits and a binomial smooth-precision term. The codes use mesh vertices within an optimal total-variation cell; their decoding requires no continuous advice and no description of the full cell. The lower bounds account for arbitrary causal policies through rank, Hamming, and triangular-volume arguments. Classical entropy shapes, causal volume preservation, and the general one-free-component principle are explicitly attributed. Earlier fixed-gradient, fixed-smoothness, and near-saturation results are retained with their proofs.

## 1. Problem and information model

The horizon $T$ and capacities $d_1,\ldots,d_T\in[0,1]$, with $\sum_t d_t\ge1$, are public. A convex differentiable function $g_t:[0,d_t]\to\mathbb R$, normalized by $g_t(0)=0$, is revealed immediately before the irrevocable action $x_t\in[0,d_t]$. The total demand is $\sum_t x_t=1$. With $x_0=x_{T+1}=0$, the objective is

\[
 F_g(x)=\sum_{t=1}^Tg_t(x_t)+\beta\sum_{t=0}^T|x_{t+1}-x_t|.
\]

A trusted oracle sees the whole cost sequence and sends one of at most $2^b$ messages before execution. Each message selects a measurable causal policy, which may adapt to every cost revealed so far. The decoder knows the capacities and all model parameters. We minimize the number of bits that guarantees additive regret $F_g(x)-\min_yF_g(y)\le\varepsilon$ on every legal input. Computational time for finding the optimal message or decoding it is not charged. The model does not grant a stream of real-valued forecasts. For randomized policies the oracle is independent of the private seed, and the guarantee is expected regret.

In Parts U and H the fixed numerical class has $S=1/2$, $\beta=1/4$, $3/4\le g_t'\le11/4$, and $S$-Lipschitz derivatives on the entire action domain. Upper geometric bounds are stated more generally when their proofs permit it. Linear functions belong to this smooth class. We write $B(T,d,\varepsilon)$ for a uniform capacity, and $B_{\boldsymbol d}(\varepsilon)$ for a specified heterogeneous profile. These are worst-case complexities over costs at that public profile, not worst cases over unknown capacities. All asymptotic constants in the uniform-capacity theorem are independent of the capacity and its surplus. All logarithms in bit bounds have base two.

## 2. Main conclusions and their precision ranges

**Uniform capacities.** For every $d\in[1/T,1]$, put $r=\min\{1,Td-1\}$. At $r=0$ the schedule is unique and needs no advice. Otherwise define $a=\min\{d,r\}$, $K=r/a$, and $R=Sr^2/\varepsilon$. Part U proves, for absolute $c,C_1,C_2,T_0>0$,

\[
 C_1\Psi(T,\max\{K,R\})\le B(T,d,\varepsilon)
 \le C_2\Psi(T,\max\{K,R\}),
 \qquad T\ge T_0,\quad0<\varepsilon\le cSr^2.
\]

The theorem covers the complete capacity range within this stated small-regret range; it does not assert a matching classification for every larger error. For $K=1$ it recovers the familiar two precision regimes. Binding capacities introduce the additional term $K\log(1+T/K)$, which remains even for linear purchase costs. The capacity/precision transition is at $\varepsilon$ of order $Sra$, and the fine-precision transition is at $Sr^2/T$. A separate theorem gives the exact linear advice order for every uniform capacity, without a positive-error parameter.

**Temporal ordering of the same capacities.** Part H constructs $T=6m+1$ slots, $m\ge5$, and any $0<\sigma\le1/(T+1)$. The capacity multiset contains $4m$ copies of $(1-\sigma)/T+\sigma/(2m)$ and $2m+1$ copies of $(1-\sigma)/T$. Two different orders of this exact multiset satisfy

\[
 B_{\rm easy}(\sigma/128)=\Theta(\log T),\qquad
 B_{\rm hard}(\sigma/128)=\Theta(T).
\]

Both are worst-case statements for the entire fixed-smoothness cost class. They also hold for exact optimization restricted to linear costs. Every capacity is at least $\sigma$, and both profiles have distance $2\sigma/T$ in maximum norm from the uniform profile with the same total capacity. The feasible polytopes are isometric under a coordinate permutation. Nevertheless, the sequential information structure and switching geometry distinguish them. No symmetric statistic of the capacity multiset can determine the advice order on this family.

**A capacity-run upper bound at all accuracies.** If $\sum_t d_t=1+\sigma$ and $\min_t d_t\ge\sigma>0$, let $\rho=1+\#\{t< T:d_{t+1}\ne d_t\}$. For $S>0$ and every $\varepsilon>0$, Part H proves

\[
 B_{\boldsymbol d}(\varepsilon)\le
 \left\lceil\log_2\left(6^{3\rho}{T+3\rho\choose3\rho}\right)
 +\log_2{T+n\choose T}\right\rceil,
 \qquad n=\max\{1,\lfloor S\sigma^2/\varepsilon\rfloor\}.
\]

The first term is $O(\rho\log(1+T/\rho))$. At error at least $S\sigma^2/2$, a vertex catalogue alone suffices with that order; it is also exact for linear costs. Thus a bounded number of capacity runs requires only logarithmic geometry information, while unrestricted run counts permit a linear contribution. We do not claim a matching classification for every individual heterogeneous profile.

The permutation separation uses error $\sigma/128$, which is generally larger than the uniform theorem's $S\sigma^2$ scale. Its easy and hard bounds are proved directly at the same error. It must not be deduced by substituting that error into the small-regret uniform theorem.

## 3. Proof mechanisms and relation to prior work

Lechowicz et al. [R1] establish the online-conversion model, robust algorithms, and learning-augmented tradeoffs. Our question fixes a finite trusted advice alphabet and asks how its size depends jointly on capacity, accuracy, and temporal ordering. We do not improve their robustness guarantees. Work on untrusted advice [R8] already treats advice length as a resource, and work on online conversion predictions [R9] studies brittleness and error profiles. A trusted finite-message theorem is distinct from protection against wrong predictions; no such protection is asserted here.

The shape of $\Psi$ is not a new entropy law. Classical finite-dimensional $\ell_1$ to $\ell_2$ entropy estimates are due to Schütt [R3], with the relevant orders explicitly restated in [R4, equation (1)]. Approximate Carathéodory bounds and sparse mixture approximation are also established [R5]. We use these as overlap checks rather than as evidence that an offline covering number automatically equals causal advice complexity. All lower bounds in Parts U and H explicitly analyze what each fixed message can predict before the next hidden cost is revealed.

Weissman and Merhav [R2, Section IV-B] already use volume-preserving causal error maps. The triangular-volume step is reused with attribution. Its contribution here is the globally legal, capacity-compatible cost embedding and its combination with discrete causal obstructions. The capacity lower bound permits false marked actions and counts their ranks; the permutation lower bound uses a triangular bijection between hidden bit strings and causal error strings. Both arguments permit arbitrary measurable policies and adaptation to past revelations.

Yang [R6, Section 2, Propositions 1 and 3] gives a graph/budget total-variation basic-solution structure with at most one component lacking a bound pin. We do not claim that principle, its path specialization, or the classical interval representation as new. The coding refinement intersects an optimal cell with local mesh boxes and reconstructs its vertex using public capacities, an integer mass vector, and at most one free height fixed by the demand. In heterogeneous profiles, every non-grid pinned plateau must cross a capacity-change edge. This localization permits a finite catalogue without communicating the entire optimal face. These refinements support the uniform matching theorem, the run-count upper bound, and the same-multiset separation.

The full text of [R3] was not available in the literature check; the precise entropy formula is checked against the original author preprint [R4]. The full author manuscript of [R1] is distinguished from its short conference abstract. These access limits are not treated as evidence of global novelty. The manuscript makes a bounded, source-specific contribution claim, not a worldwide priority certification or an external peer-review claim.

## 4. Organization, retained conclusions, and limitations

Part U contains the full uniform-capacity proof, including the exact complement identity, a public filler construction, finite decoding, causal lower bounds, and regime assembly. Part H proves the capacity-run catalogue and the exact same-multiset separation in original purchase coordinates, retaining all offsets in heterogeneous switching costs. These parts are self-contained apart from elementary convexity, finite-dimensional polytope facts, Tonelli's theorem, and standard volume or binomial estimates, whose applications are stated explicitly.

Appendix A retains the earlier fixed-gradient theorem, exact two-slot law, linear interval solution set, capacity lifting, and their proofs. Appendix B retains the fixed-smoothness two-regime theorem, including its arbitrary-capacity fine upper bound. Appendix C retains the near-saturated uniform theorem on its original larger precision range $\varepsilon\le S\sigma^2/1024$. Their theorem and equation numbers have local appendix scope. Earlier statements of unresolved directions are historical to those appendices; the current boundaries are those stated here. None of those retained results, nor the classical tools identified above, is counted as a new conclusion of Parts U and H.

The present results do not determine optimal leading constants, sharp dependence on a varying switching coefficient, efficient code search, arbitrary-profile matching bounds, or guarantees for incorrect advice. All capacities are known before execution. The uniform theorem does not cover $T< T_0$ with the same displayed constants, although its explicit upper code remains valid. Finite rational computations check selected identities, KKT gaps, mesh vertices, and decoding; they are diagnostics and do not replace the continuous proofs. No machine-checked proof or external peer-review acceptance is asserted.

## References for the main text

[R1] A. Lechowicz, N. Christianson, B. Sun, N. Bashir, M. Hajiesmaili, A. Wierman, and P. Shenoy. *Online Conversion with Switching Costs: Robust and Learning-Augmented Algorithms*. Full author manuscript, arXiv:2310.20598v3, 2024. [Full text](https://arxiv.org/html/2310.20598v3). The conference abstract is a separate short publication, DOI [10.1145/3652963.3655074](https://doi.org/10.1145/3652963.3655074).

[R2] T. Weissman and N. Merhav. *On Competitive Prediction and Its Relation to Rate-Distortion Theory*. IEEE Transactions on Information Theory 49(12), 3185–3194, 2003. DOI [10.1109/TIT.2003.820014](https://doi.org/10.1109/TIT.2003.820014). [Author full text](https://web.stanford.edu/~tsachy/pdf_files/On%20competitive%20prediction%20and%20its%20relation%20to%20rate-distortion%20theory.pdf).

[R3] C. Schütt. *Entropy numbers of diagonal operators between symmetric Banach spaces*. Journal of Approximation Theory 40(2), 121–128, 1984. DOI [10.1016/0021-9045(84)90021-2](https://doi.org/10.1016/0021-9045(84)90021-2). Metadata checked; the entropy orders used here are checked through [R4].

[R4] J. Prochno, M. Sonnleitner, and J. Vybíral. *Entropy numbers of finite-dimensional Lorentz space embeddings*. arXiv:2404.06058v2, 2024, Section 1, equation (1). [Full text](https://arxiv.org/html/2404.06058v2).

[R5] V. Mirrokni, R. Paes Leme, A. Vladu, and S. C.-w. Wong. *Tight Bounds for Approximate Carathéodory and Beyond*. ICML, PMLR 70, 2440–2448, 2017. [Official paper](https://proceedings.mlr.press/v70/mirrokni17a.html).

[R6] D. Yang. *A Specialized Simplex Algorithm for Budget-Constrained Total Variation-Regularized Problems*. arXiv:2507.13493v3, 18 May 2026, Section 2. [Full text](https://arxiv.org/html/2507.13493v3).

[R7] N. Christianson, T. Handina, and A. Wierman. *Chasing Convex Bodies and Functions with Black-Box Advice*. COLT, PMLR 178, 867–908, 2022. [Official publication](https://proceedings.mlr.press/v178/christianson22a.html).

[R8] S. Angelopoulos, C. Dürr, S. Jin, S. Kamali, and M. Renault. *Online Computation with Untrusted Advice*. ITCS, LIPIcs 151, 52:1–52:15, 2020. DOI [10.4230/LIPIcs.ITCS.2020.52](https://doi.org/10.4230/LIPIcs.ITCS.2020.52).

[R9] A. Elenter, S. Angelopoulos, C. Dürr, and Y. Lefki. *Overcoming Brittleness in Pareto-Optimal Learning Augmented Algorithms*. Advances in Neural Information Processing Systems 37, 2024. DOI [10.52202/079017-0296](https://doi.org/10.52202/079017-0296). [Official paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/11c6625b0481a7d5625831369f6b7c82-Abstract-Conference.html).



# Part U. Uniform capacities

## 1. Main theorem

Fix

\[
 S=\tfrac12,\qquad \beta=\tfrac14,\qquad
 3/4\le g_t'(x)\le11/4,
\]

and assume every purchase derivative is $S$-Lipschitz on its entire domain. There are $T$ slots, a known common capacity $d\in[1/T,1]$, total purchase one, and the two exterior actions are zero. The cost and trusted finite advice model are those of Section 1 of the introduction. Let $B(T,d,\varepsilon)$ be the least number of advice bits that guarantee additive regret at most $\varepsilon$ on every legal input.

Put

\[
 r=\min\{1,Td-1\}.
\]

If $r=0$, the feasible schedule is unique and $B=0$. If $r>0$, put

\[
 a=\min\{d,r\},\qquad K=r/a=\max\{1,r/d\},\qquad
 R=Sr^2/\varepsilon,
\]

and define

\[
 \Psi(T,M)=T\log_2(1+M/T)+M\log_2(1+T/M).
\]

**Theorem U (capacity-uniform law).** There are absolute constants $c,C_1,C_2>0$ and $T_0$ such that for every $T\ge T_0$, every $d\in[1/T,1]$ with $r>0$, and every $0<\varepsilon\le cSr^2$,

\[
 C_1\Psi\bigl(T,\max\{K,R\}\bigr)
 \le B(T,d,\varepsilon)
 \le C_2\Psi\bigl(T,\max\{K,R\}\bigr).                 \tag{U1}
\]

One may take $c=2^{-16}$ and $T_0=2^{16}$; the proof below does not optimize either constant. The lower bound also holds for expected regret of private randomized algorithms when the advice message is independent of the private seed.

The upper bound in fact holds without a small-$\varepsilon$ restriction and does not need marginal-cost bounds. The lower bound uses only costs whose prototype derivatives lie in $[1,5/2]$, mapped back to $[3/4,11/4]$ when complementing the schedule.

Consequences, all in the stated precision range:

* For $d=1$, $K=1$ and $r=1$, so (U1) reproduces the two-regime smooth law of Appendix B.
* For $Td-1\le d$, $K=1$ and $r=Td-1$; (U1) reproduces the near-saturation law of Appendix C, within the precision range of (U1).
* For intermediate binding caps, a combinatorial term remains. When $K$ dominates $R$, the complexity is of order $K\log(1+T/K)$, even for linear purchase costs. In particular, $d=\alpha/T$ with a fixed $\alpha>1$ gives order $T$ at a sufficiently small fixed additive precision, except that the precision scale carries the minority mass $r=\min(1,\alpha-1)$.
* The transition between capacity-dominated and smooth-precision-dominated advice occurs at $\varepsilon$ of order $Sra$, since $R=K$ there. The fine-precision transition remains $\varepsilon$ of order $Sr^2/T$.

A more explicit description is the maximum, up to universal constants, of a capacity term $K\log(1+T/K)$ and the classical simplex-shaped smooth term. This is a statement about the complete causal OCS class; its lower bound is not inferred merely by counting offline schedules.

## 2. Exact minority-mass conjugacy

It is useful to work with a prototype demand $r$ and common cap $a$, where

\[
 0< r\le1,\qquad a\le r,\qquad K=r/a,\qquad
 1\le K\le\max\{1,T/2\}.
\]

If $Td-1\ge1$, use the original schedule $x$ itself: $r=1$, $a=d$. Otherwise put $z_t=d-x_t$, so $\sum_t z_t=Td-1=r$. Since $z$ is nonnegative with mass $r$, replacing its cap $d$ by $a=\min(d,r)$ does not change the feasible set. For any constant $C$ define

\[
 h_t(z)=g_t(d-z)-g_t(d)
           +(C-2\beta\mathbf1_{\{t=1,T\}})z.
\]

Directly from the two endpoint switches,

\[
 F_g(x)=\sum_tg_t(d)+2\beta d-Cr
                 +\sum_th_t(z_t)+\beta\operatorname{TV}(z). \tag{U2}
\]

Both policy maps are causal and preserve regret exactly. Convexity and the $S$-Lipschitz derivative bound are preserved. For upper bounds the transformed marginal range is irrelevant.

For lower bounds take any prototype costs $h_t$ with derivatives in $[1,5/2]$, and, if $a< d$, extend the derivative constantly from $a$ to $d$. Set $C=15/4$ and define original costs by

\[
 g_t'(x)=C-2\beta\mathbf1_{\{t=1,T\}}-h_t'(d-x),
 \qquad g_t(0)=0.
\]

The resulting $g_t$ are convex and $S$-smooth. Interior derivatives lie in $[5/4,11/4]$ and endpoint derivatives in $[3/4,9/4]$, hence all satisfy the original bounds. Formula (U2) realizes the prototype problem exactly, including its information structure.

The case $r=0$ is separate: $x_t=d=1/T$ is forced and no advice is needed.

## 3. A finite dictionary preserving the optimal TV cell

This section proves the upper bound for arbitrary differentiable convex $S$-smooth costs on the demand-$r$, common-cap-$a$ polytope. It also gives an exact finite code when $S=0$.

### 3.1. Quadratic error inside an optimal cell

Let $x^*$ minimize the prototype objective. Let $P$ be the closed polytope obtained by retaining:

1. the demand $\sum_t x_t=r$ and bounds $0\le x_t\le a$;
2. any coordinate equality $x_t=0$ or $x_t=a$ active at $x^*$;
3. the weak sign of each adjacent difference at $x^*$, with equality when that difference is zero.

TV is affine on $P$ and $x^*$ is in its relative interior. For every $y\in P$, both directions along $y-x^*$ are feasible for a sufficiently small distance from $x^*$. Therefore the directional derivative of the objective restricted to the affine hull is zero. Smoothness of the separable purchase part gives

\[
 0\le F(y)-F(x^*)\le \frac S2\|y-x^*\|_2^2.            \tag{U3}
\]

The smooth optimal-cell estimate also appears in Appendix B. Here we approximate in $P$ without encoding $P$ or requiring a laminar decomposition.

### 3.2. One free plateau lemma

**Prior structural principle.** Yang [Y, Section 2, Propositions 1 and 3] proves a general-graph one-free-component structure for budget-constrained TV linear programs; The introduction cites this result. On a path, connected components are intervals. The elementary perturbation argument below applies that established principle to the auxiliary, coordinatewise mesh-localized polytope (U4), whose pinned values are public grid points rather than only the original endpoints. The contribution of this section is this localization together with the exact mass decoder and advice count, not a claim to have discovered the underlying one-free-component structure.

Choose an integer $q\ge1$ and $\delta=a/q$. Define the auxiliary polytope

\[
 Q=P\cap\prod_{t=1}^T
 \left[\delta\left\lfloor x_t^*/\delta\right\rfloor,
       \delta\left\lceil x_t^*/\delta\right\rceil\right]. \tag{U4}
\]

It is nonempty and compact. At coordinates exactly on the grid the interval degenerates. Every displayed bound lies in $[0,a]$, because $a=q\delta$.

**Lemma U2.** Every vertex $y$ of $Q$ has all coordinates on the $\delta$ grid except possibly the coordinates of one contiguous interval $I$. On that interval $y$ is constant. Its off-grid height is determined exactly by the demand and the other coordinates.

**Proof.** At $y$, merge neighboring coordinates whenever their equality is active. The resulting equality components are contiguous intervals. Call a component pinned if one of its coordinates is at an active coordinate bound of $Q$. All coordinate bounds in (U4), and the retained active original bounds, lie on the $\delta$ grid. Consequently each pinned component has a grid-valued common height.

Suppose two components $A$ and $B$ are unpinned. They can be shifted by small constants $u$ and $v$ with $|A|u+|B|v=0$. Every inequality between distinct components is strict, and every coordinate bound on an unpinned component is strict. Thus a sufficiently small nonzero such displacement and its negative preserve all inequalities, all retained equalities and the demand. This contradicts extremality. There is at most one unpinned component. If its height happens to lie on the grid, there are no off-grid coordinates. Otherwise it is the asserted interval $I$. Finally its height equals

\[
 h_I=\frac{r-\delta\sum_{t\notin I} k_t}{|I|},
 \qquad y_t=\delta k_t\quad(t\notin I),                 \tag{U5}
\]

which is known from the code. No integrality of $r/d$ or $d$ itself is assumed. This proves the lemma. $\square$

The argument depends on the path equality graph. It is not a claim about arbitrary general-graph free components being intervals.

### 3.3. Dictionary size and error

Choose

\[
 q=\max\{1,\lceil Sra/\varepsilon\rceil\},\quad
 \delta=a/q,\quad M=\lfloor r/\delta\rfloor=\lfloor Kq\rfloor. \tag{U6}
\]

For any vertex $y$ of $Q$, coordinate errors are at most $\delta$. Since $x^*$ and $y$ are nonnegative and both have mass $r$,

\[
 \|y-x^*\|_2^2\le\delta\|y-x^*\|_1\le2r\delta.
\]

Equations (U3) and (U6) yield regret at most $Sr\delta\le\varepsilon$.

Encode the interval $I$ (or an empty symbol) and the integer vector $k$, setting $k_t=0$ on $I$. Its sum is at most $M$. The number of nonnegative integer $T$-vectors of total at most $M$ is $\binom{T+M}{T}$. The decoder uses (U5). Invalid codewords may be assigned a fixed feasible schedule; the successful codeword is valid and is a fixed schedule, so it is a legal causal policy. The code does not contain $x^*$, $P$, any real-valued height or an arbitrary real multiplier.

Therefore

\[
 B(T,d,\varepsilon)\le
 \left\lceil\log_2\left[
 \left(1+\frac{T(T+1)}2\right){T+M\choose T}\right]\right\rceil. \tag{U7}
\]

Since $K\le Kq\le K+R$ when $q$ is chosen by (U6), $M\le K+R$. A binomial entropy bound gives $\log\binom{T+M}{T}\le\Psi(T,M)$, and the interval term is absorbed by $\Psi(T,\max(K,R))$ because $K\ge1$. This proves the upper side of (U1).

When $S=0$, take $q=1$. Formula (U3) is zero, so the same dictionary gives exact optimality with order $K\log(1+T/K)$ bits. This is an upper bound for all linear cost sequences at the given uniform capacity, not merely for the lower-bound family.

## 4. A reusable filler construction

All lower constructions below use a hard subproblem with demand $q_0\le r$. Put

\[
 f=\left\lfloor\frac{r-q_0}{a}\right\rfloor,
 \qquad u=r-q_0-fa\in[0,a).
\]

Place $f$ known full-cap slots as one block, followed by a known high-cost zero slot. If $u>0$, place one known slot of intended height $u$ and a high-cost zero slot. The hard groups come afterward; append high-cost zero slots to reach $T$. At most $f+3$ slots are consumed before the hard groups.

The full-cap block has linear purchase slope $1$. Its TV subgradient at its intended schedule is at most $2\beta$, so its total subgradient is at most $3/2$. For a target common multiplier $\lambda>3/2$, it has the correct nonpositive slack at its upper bounds. If the partial slot exists, give it linear purchase slope $\lambda-2\beta$. Being an isolated positive slot, its total subgradient is exactly $\lambda$. Every high-cost zero slot has linear purchase slope $H=5/2$; its total subgradient is at least $H-2\beta=2$, so it has nonnegative lower-bound slack whenever $\lambda\le2$.

For hard groups with fixed total mass $q_0$ and common multiplier $\lambda\in(3/2,2)$, these fillers prove global optimality of the combined schedule and do not remove any nonnegative hard-slot regret term. Their costs are known and reveal no hidden parameters. The hard groups therefore retain their causal information obstruction. The filling capacities are the same common $a$ as every other slot.

This construction uses linear costs for fillers, so a partial filler does not contribute artificial strong convexity. Its ability to absorb mass does not invalidate the lower bounds: the KKT gap terms on hard slots remain valid for every feasible schedule with total demand $r$.

## 5. Linear capacity obstruction

This section proves, uniformly over $1\le K\le T/2$ and sufficiently large $T$,

\[
 B(T,d,\varepsilon)\ge c_1 K\log_2(1+T/K)
 \quad\text{when }0<\varepsilon\le2^{-16}Sr^2.          \tag{U8}
\]

All prototype purchase costs in this section are linear; thus the bound does not arise from curvature.

### 5.1. At least two capacity units

Suppose $K\ge2$. Let

\[
 m=\max\{1,\lfloor K/64\rfloor\},\quad
 f=\lfloor K\rfloor-2m,\quad
 u=r-a\lfloor K\rfloor.
\]

Here $f\ge0$, and $m\ge K/128$. Use a known $f$-slot full-cap block and one partial filler of height $u$ if needed. The hard subproblem has $m$ groups and $J$ candidate pairs per group, separated by high-cost zero slots. We may choose

\[
 J=\left\lfloor\frac{T-f-3}{3m}\right\rfloor.          \tag{U9}
\]

For $T\ge2^{16}$, $J\ge16$ and $\log J$ is bounded below by a positive universal multiple of $\log(1+T/K)$. There are $3mJ-1$ hard slots, so the layout fits.

The first slot of each candidate pair has purchase slope $p=3/2$. Exactly one pair in each group has the same slope $p$ at its second slot; the other second slots and separators have slope $H=5/2$. The hidden selected index $\theta_i$ belongs to $\{1,\ldots,J\}$. It is revealed only at the second slot of its selected pair. The proposed optimum buys $a$ in both slots of each selected pair, uses the stated fillers and buys zero elsewhere.

Use common multiplier

\[
 \lambda=p+3\beta/2=15/8.
\]

At a selected fused pair, take internal TV edge sign zero. Each selected coordinate has total subgradient $p+\beta=\lambda-\beta/2$ and is at its upper cap. At an unselected first slot, both neighboring target values are zero. Choose entering TV sign $+1$ and exiting sign $-1$, so its total subgradient is $p+2\beta=\lambda+\beta/2$. These edge prescriptions do not conflict because successive candidate pairs have a separator. All remaining unused zero-zero edges can take sign zero. High-cost coordinates have total subgradient at least $2>\lambda$. Give the partial filler slope $\lambda-2\beta=11/8$ and full-cap fillers slope $1$ as in Section 4.

Thus convexity and the demand equality give the global certificate

\[
 F(x)-F(x^*)\ge\frac\beta2
 \left[\sum_{\text{selected pair coordinates}}(a-x_t)
       +\sum_{\text{unselected first slots}}x_t\right]. \tag{U10}
\]

The proposed total purchase is $(f+2m)a+u=r$, and every summand in (U10) is nonnegative.

Call a first-slot action marked when it is at least $a/2$. Let $F$ be the number of marked unselected first slots and let $M_0$ be the number of groups whose selected first slot is not marked. Every such event contributes at least $\beta a/4$ in (U10). Hence a successful input satisfies

\[
 F+M_0\le\frac{4\varepsilon}{\beta a}
 \le 8\cdot2^{-16}K\le m/8.                           \tag{U11}
\]

The last inequality uses $r\le1$, $S/\beta=2$ and $m\ge K/128$.

### 5.2. Causal rank counting with false marks

One cannot demand zero false marks when $K$ grows: a uniform additive error may pay for several. The following count handles them explicitly.

Fix an advice message and the deterministic causal policy it selects. In each group, conditional on preceding labels, follow the hypothetical path with all second-slot costs high. Its marked first slots form a sequential list. If the selected first slot is marked on the true input, its position is the $\rho_i$-th mark on that list, where $\rho_i-1$ false marks occurred before the selected label was revealed. Once previous labels are known, $\rho_i$ determines the selected label by simulation.

A successful input can therefore be reconstructed from:

1. the subset of at most $q=\lfloor m/8\rfloor$ missed groups;
2. their labels, each with at most $J$ choices;
3. positive ranks $\rho_i$ for hit groups, whose sum is at most $m+q$.

The number of such rank vectors of length $h$ is at most $\binom{m+q}{h}$. Consequently a single message can serve at most

\[
 2^m J^q 2^{m+q}
 \le 2^{17m/8}J^{m/8}
\]

of the $J^m$ inputs. This bound allows the policy to depend on all earlier revealed costs and on its own earlier actions. It also allows marks after the label was revealed; they only increase the actual false-mark budget and are not needed by the reconstruction.

Coverage by $2^b$ messages yields

\[
 b\ge\frac{7m}{8}\log_2J-\frac{17m}{8}
   \ge\frac{11m}{32}\log_2J,                          \tag{U12}
\]

because $J\ge16$. Since $m\ge K/128$, this proves (U8) for $K\ge2$.

### 5.3. Fewer than two capacity units

If $1\le K<2$, use one group of $J=\lfloor(T+1)/3\rfloor$ candidate pairs and no fillers. The selected pair has slope $p=3/2$ in both slots; every other first slot has slope $p$ and every other second slot and separator has slope $H=5/2$. The optimum places $r/2$ in both selected slots, which is feasible because $a>r/2$.

For any feasible schedule let $z$ be total purchase on high-cost slots, $v$ total purchase on unselected first slots, and $(u,w)$ the purchases at the selected pair. Deleting purchases on the high-cost slots changes TV by at most $2z$. After deletion the selected pair and the other first slots are isolated. Therefore

\[
 F(x)- (p+\beta)r
 \ge\beta\{v+z+|u-w|\}
 \ge\beta|r-2u|.                                     \tag{U13}
\]

Here $H-p-3\beta=\beta$. A regret at most $\varepsilon\le2^{-16}Sr^2$ forces the selected first slot to be marked at threshold $r/4$ and prohibits any marked unselected first slot. Each fixed message can identify at most one label by its first mark on the all-high path. Thus $b\ge\log J$, which is of order $K\log(1+T/K)$ for $K\in[1,2)$.

This completes the combinatorial lower bound.

## 6. Smooth causal lower constructions at arbitrary caps

The fine and coarse constructions here retain the causal-volume and hidden-index mechanisms of Appendices A and B, but the filler lemma embeds them uniformly under every binding common cap. They establish the smooth term without mistaking metric covering numbers for online advice lower bounds.

### 6.1. Fine continuous parameters with a controllable hard mass

Choose $m$ groups, hard mass $q_0$ and $h=q_0/(4m)$, with $3h/2\le a$. Group $i$ has two fused purchase pairs with heights $h+\theta_i$ and $h-\theta_i$, where $\theta_i\in[-h/2,h/2]$. Separate every pair by a high-cost zero slot. The first cost in both pairs is

\[
 g_0(x)=p x+(S/2)x^2,\qquad p=3/2.
\]

The second cost in the two pairs is

\[
 (p-2S\theta_i)x+(S/2)x^2,
 \qquad (p+2S\theta_i)x+(S/2)x^2.
\]

The common active multiplier is $\lambda=p+\beta+Sh$. Internal fused-edge subgradients of magnitude $S|\theta_i|$ cancel the opposite linear perturbations. They are valid whenever $Sh/2\le\beta$. Fill demand $r-q_0$ by Section 4. If $h\le1/4$ then $\lambda<2$; the prototype derivatives throughout $[0,a]$ remain in $[1,5/2]$. The global gap obeys

\[
 F(x)-F(x^*)\ge\frac S2
             \sum_{\text{hard purchase slots}}(x_t-x_t^*)^2. \tag{U14}
\]

For a fixed message, the first action in the positive pair of group $i$ depends only on $\theta_1,\ldots,\theta_{i-1}$. Its error from $h+\theta_i$ is a triangular translation and reflection. Successive conditioning/Tonelli gives the same volume preservation as in Appendix A. Each message's successful parameter set has volume at most $v_m(2\varepsilon/S)^{m/2}$. The cube side is $h$, and $v_m^{2/m}\le2\pi e/m$. Therefore

\[
 \varepsilon\ge\frac{S q_0^2}{64\pi e m}\,2^{-2b/m}.   \tag{U15}
\]

The number of used slots is at most $\lfloor(r-q_0)/a\rfloor+3+6m-1$.

Two choices will be used:

* **Sparse fine family:** if $K\le T/8192$, take $m=\lfloor T/4096\rfloor$, $q_0=r/2$. Then $m\ge T/8192$, the slot count fits, and $3h/2\le a$. For $R\ge T$, (U15) yields
  \[
   b\ge\frac m2\log_2\left(\frac{16}{\pi e}\frac RT\right),
  \]
  which is a universal positive multiple of $T\log(1+R/T)$, including $R=T$.
* **Dense fine family:** for every $K\le T/2$, take $m=\lfloor T/32\rfloor$, $q_0=r/16$. Then $m\ge T/64$ and $3h/2\le3r/(2T)\le a$. At most $T/2$ filler slots and $3T/16$ hard slots are needed. Equation (U15) gives
  \[
   b\ge\frac m2\log_2\left(c_f\frac RT\right),
   \qquad c_f=1/(512\pi e).                           \tag{U16}
  \]
  This is of order $T\log(1+R/T)$ when $R/T\ge c_f^{-2}$. When $1\le R/T< c_f^{-2}$ and $K>T/8192$, the combinatorial lower bound (U8) is already of order $T$, which suffices throughout this fixed ratio range. The constants may depend on the numerical $c_f$, which is universal.

Thus the smooth fine term is proved for every common cap and every $R\ge T$.

### 6.2. Coarse hidden positions when precision dominates capacity

Suppose $R< T$ and $R\ge1024K$. Take $q_0=r/2$ and

\[
 m=\left\lfloor\frac{S q_0^2}{128\varepsilon}\right\rfloor
   =\lfloor R/512\rfloor,
 \qquad h=q_0/(2m).
\]

The precision restriction in Theorem U ensures $m\ge8$. Also $m\ge R/1024\ge K$, so $h\le a/4$. Use $m$ groups with $J$ candidate pairs, high-cost separators, and the Section 4 fillers for demand $r-q_0$. Choose $J$ as the largest integer fitting the available slots. Then $J$ is of order $T/m$, $J\ge16$, and the layout fits because $m\le T/512$ and the fillers use at most $K/2+3$ slots.

Every first slot has cost $px+(S/2)x^2$, $p=3/2$. Exactly one second slot in each group has the same cost; all other second slots and separators are linear with slope $H=5/2$. The selected pair heights are $h$. The common multiplier is $\lambda=p+\beta+Sh$. At an unselected first slot prescribe TV subgradient $2\beta$; because $Sh\le\beta/2$, its linear slack is at least $\beta/2$. The global gap has the certificate

\[
 F(x)-F(x^*)\ge
 \frac\beta2\sum_{\text{unselected first slots}}x_t
  +\frac S2\sum_{\text{selected first slots}}(x_t-h)^2. \tag{U17}
\]

Mark at threshold $h/2$. One false mark costs at least $\beta q_0/(8m)>\varepsilon$, so none can occur on a successful input. A missed selected first slot costs at least $Sq_0^2/(32m^2)$; hence at most $m/4$ groups can be missed. A fixed message predicts the selected position in at least $3m/4$ groups without false marks. Conditioning in chronological order bounds its successful fraction by $2^mJ^{-3m/4}$. Therefore

\[
 b\ge (3m/4)\log_2J-m
       \ge c_2 R\log_2(1+T/R).                       \tag{U18}
\]

All costs have the required prototype derivative range and smoothness. This is a causal lower bound on the same known capacity profile.

## 7. Combining the regimes

Write $M=\max(K,R)$. Elementary entropy comparisons give

\[
 \Psi(T,M)\asymp
 \begin{cases}
 M\log(1+T/M),&M\le T,\\
 T\log(1+M/T),&M\ge T.
 \end{cases}
\]

If $R\le1024K$, monotonicity and these comparisons show $\Psi(T,M)\le C\Psi(T,K)$, with an absolute $C$. As $K\le\max(1,T/2)$, (U8) gives the desired lower bound.

If $R>1024K$ and $R< T$, use (U18). If $R\ge T$, use the sparse fine family when $K\le T/8192$. Otherwise use (U16) when $R/T\ge c_f^{-2}$ and (U8) when $R/T< c_f^{-2}$. This covers all possibilities and proves the lower side of Theorem U.

For private randomized policies with seed-independent advice, fix a message and replace each action on each cost history by its expectation over the private seed. Linear constraints preserve feasibility, and convexity of the full objective makes the deterministic expected-action schedule no worse than expected randomized cost. The deterministic lower bounds therefore apply. This does not cover an oracle that observes the random seed.

## 8. Separate linear theorem and scope

The proof of (U8) only needs $\varepsilon\le c'\beta r$, for a sufficiently small absolute $c'$; it does not use $S$. Together with the exact $q=1$ dictionary, it gives

**Theorem L (linear uniform-capacity advice).** For sufficiently large $T$, all uniform caps $d\in[1/T,1]$ and $r>0$, the exact optimal advice complexity for linear purchase costs is of order $K\log(1+T/K)$, and the same lower order persists for all $0<\varepsilon\le c'\beta r$. The exact case follows because any exact algorithm is also $\varepsilon$-accurate. The prototype and reflected marginal ranges are as above.

The theorem does not classify arbitrary heterogeneous profiles. The one-free-plateau lemma still has a useful heterogeneous version, but arbitrary $d_t$ are not all on a common public grid and can introduce additional pinned values. Nor does (U1) assert optimal leading constants, computationally efficient coding, or competitive robustness under incorrect advice. Every message in the upper dictionary can be made feasible, but no cost guarantee under wrong advice is claimed.

The contribution is the joint capacity/precision classification and its exact causal realization, including the localized dictionary that does not encode the entire optimal face. The underlying binomial entropy shape, triangular volume method and one-free-component structural principle are classical, established in the literature or already used in the baseline; none is claimed as a new general principle here.

## Reference for the polyhedral structural principle

[Y] Dominic Yang. *A Specialized Simplex Algorithm for Budget-Constrained Total Variation-Regularized Problems*. arXiv:2507.13493v3, 18 May 2026. Section 2, Propositions 1 and 3. https://arxiv.org/html/2507.13493v3 .

# Part H. Heterogeneous capacities and temporal order

## 1. Model and the capacity parameter

Let $T\ge2$, $d\in(0,1]^T$, and
\[
 \sum_{t=1}^T d_t=1+\sigma,\qquad \sigma>0,\qquad \min_t d_t\ge\sigma.       \tag{H1}
\]
The capacities and horizon are public. A feasible schedule satisfies $0\le x_t\le d_t$, $\sum_t x_t=1$, with $x_0=x_{T+1}=0$. The objective is
\[
 F_g(x)=\sum_{t=1}^T g_t(x_t)+\beta\sum_{t=0}^T|x_{t+1}-x_t|.           \tag{H2}
\]
Each convex differentiable cost is revealed before its action, has $g_t(0)=0$, and has $S$-Lipschitz derivative on its entire domain. Fixed marginal bounds may also be imposed. A trusted advice message selects a deterministic measurable causal policy; it need not select a fixed schedule. The oracle sees the input, but not any independent private random seed. The lower bounds below also apply to expected regret in that randomization model.

Write
\[
 r(d)=1+\#\{t< T:d_{t+1}\ne d_t\}                                    \tag{H3}
\]
for the number of maximal constant-capacity runs. Define the deficit $z_t=d_t-x_t$. Under (H1), the entire feasible set becomes exactly
\[
 \Delta_\sigma=\{z\in\mathbb R_+^T:\sum_t z_t=\sigma\}.               \tag{H4}
\]
Indeed $z_t\le\sigma\le d_t$, so the original lower constraints $x_t\ge0$ are redundant. This observation remains valid at equality $d_t=\sigma$; no strict inequality is needed. At $\sigma=0$, the unique feasible schedule is $x=d$, and all the advice complexities below are zero.

The switching expression in these coordinates is
\[
 d_1+d_T-z_1-z_T+
 \sum_{t=1}^{T-1}|d_{t+1}-d_t-z_{t+1}+z_t|.                           \tag{H5}
\]
The offsets in (H5) are retained throughout the proof.

## 2. A smooth estimate on the optimum's minimal affine face

For every sign vector $s\in\{-1,+1\}^{T-1}$, intersect $\Delta_\sigma$ with
\[
 s_t\bigl(d_{t+1}-z_{t+1}-d_t+z_t\bigr)\ge0\quad(1\le t< T).
\]
This gives a compact polyhedral sign cell $C_s$. Switching cost is affine on each cell, including its boundary. For an offline optimum $z^*$, choose a cell containing it and let $P$ be the smallest face of that cell containing $z^*$. Then $z^*\in\operatorname{relint}P$. On the affine hull of $P$, the objective is differentiable. Its derivative at $z^*$ annihilates every feasible tangent direction: for any $z\in P$, both signs of a sufficiently small displacement in direction $z-z^*$ stay in $P$, and $z^*$ minimizes the objective. Consequently
\[
 F_g(d-z)-F_g(d-z^*)\le {S\over2}\|z-z^*\|_2^2\quad(z\in P).           \tag{H6}
\]
This is the ordinary smoothness inequality for the separable purchase part, with a zero first-order term. No differentiability of total variation outside the cell, and no global strong convexity, is assumed.

## 3. Vertices are controlled by capacity changes

**Prior-work attribution.** The active-component dimension principle behind Lemma H1 is established polyhedral TV structure, already covered in the general graph setting by D. Yang, *A Specialized Simplex Algorithm for Budget-Constrained Total Variation-Regularized Problems*, [arXiv:2507.13493v3](https://arxiv.org/html/2507.13493v3), Section 2, Propositions 1 and 3. The path and coordinate-box proof below is included to make this continuation self-contained; the assertion that at most one component is free is not counted as a new contribution. The candidate increments developed here are the localization of non-grid components to capacity-change edges, the resulting precision-dependent catalogue and its compressed count, and the causally proved separation between permutations of an identical capacity multiset.

**Lemma H1 (unpinned-component lemma).** Consider a face of a sign cell, with or without additional coordinate grid-box constraints. At one of its vertices, make a graph on the $T$ time slots by joining adjacent slots when their purchase heights $x_t=d_t-z_t$ agree. Its connected components are intervals. A component is pinned if it contains an active coordinate bound. At most one component is unpinned.

**Proof.** All active edge constraints say that purchase heights agree. If a component contains no active coordinate bound, its common purchase height can move slightly in both directions while preserving every active constraint and every inactive inequality. If two such components $I,J$ existed, move their heights by $u/|I|$ and $-u/|J|$. This preserves total demand. For sufficiently small positive and negative $u$, all inequalities remain feasible, contradicting extremality. Faces introduce only equalities from the original active inequalities, so the argument also applies to their vertices. $\square$

Without added grid boxes, coordinate pins in (H4) are precisely $z_a=0$. Thus a pinned interval $I$ has
\[
 x_t=\min_{u\in I}d_u,\qquad z_t=d_t-\min_{u\in I}d_u\quad(t\in I).    \tag{H7}
\]
If this component has a positive deficit anywhere, $d$ is nonconstant on $I$, so $I$ contains a capacity-change edge. Disjoint positive-deficit pinned components contain distinct such edges. There are therefore at most $r(d)-1$ of them. All other pinned components have zero deficit and can be omitted. There is at most one remaining free interval $J$; its common purchase height is determined by total demand after the pinned intervals have been specified.

**Corollary H2 (universal vertex catalogue).** Under (H1), all vertices of all sign cells belong to a finite catalogue depending only on $d$ and $\sigma$. Each catalogue point is specified by at most $r-1$ disjoint pinned intervals and at most one disjoint free interval. On pinned intervals use (H7), outside the displayed intervals use $z=0$, and on the free interval use its unique height determined by $\sum z_t=\sigma$. Invalid descriptions may simply be discarded.

A useful explicit coarse bound on the catalogue size is
\[
 M_{T,r}\le Q_T^r,\qquad Q_T=1+T(T+1)/2.                             \tag{H8}
\]
For an estimate uniform up to $r=T$, sort the disjoint intervals, encode their endpoints as a nondecreasing word, and distinguish pinned and free intervals with token types. Padding with coordinate zero gives the safe bound
\[
 M_{T,r}\le C_{T,r}:=6^{3r}{T+3r\choose3r},\qquad
 \log_2 C_{T,r}=O\!\left(r\log_2(1+T/r)\right).                       \tag{H9}
\]
The extra anchor tokens allowed by (H9) will also encode the grid refinement below. For completeness, at most $r-1$ pinned intervals use three tokens (start, optional anchor, end) and one free interval uses two (start, end). There are at most $3r$ tokens. Coordinates are in ${0,\ldots,T}$, and the six types are pinned-start, anchor, pinned-end, free-start, free-end, padding. A fixed order of types at coincident coordinates preserves singleton intervals. Thus the number of coordinate words is ${T+3r\choose3r}$, and at most $6^{3r}$ type words suffice. Invalid words are not used. The asymptotic estimate follows from the standard binomial upper bound, since $1\le r\le T$.

**Theorem H3 (exact linear and coarse smooth advice).** Under (H1), arbitrary linear purchase costs admit an exactly optimal trusted-advice schedule using at most
\[
 \left\lceil\log_2\min\{Q_T^r,C_{T,r}\}\right\rceil                 \tag{H10}
\]
bits. For arbitrary $S$-smooth convex purchase costs, the same bound guarantees additive regret at most $S\sigma^2/2$.

**Proof.** A linear objective plus switching is affine on each sign cell. A global optimum therefore occurs at one of the catalogue vertices. For the smooth assertion, express $z^*$ as a convex combination of vertices of its minimal face $P$, which are vertices of its sign cell. Let $V$ be a random vertex from this combination. Since $V\in\Delta_\sigma$,
\[
 \mathbb E\|V-z^*\|_2^2=\mathbb E\|V\|_2^2-\|z^*\|_2^2\le\sigma^2.
\]
Equation (H6) shows that at least one vertex has regret at most $S\sigma^2/2$. The oracle sends its catalogue index. The decoder knows $d$ and reconstructs a feasible schedule before seeing any costs. This is a legitimate causal policy. $\square$

In particular, the exact linear complexity is $O(T)$ for every profile satisfying (H1), and is $O(\log T)$ for any fixed number of constant-capacity runs. The statement is an upper bound; it does not claim that every profile with $r$ runs attains the bound.

## 4. Full-precision mesh coding with capacity-localized exceptions

**Theorem H4 (all positive accuracies).** Assume (H1), $S>0$, and $\varepsilon>0$. Put
\[
 A=S\sigma^2,\qquad
 \delta=\min\{\sigma,\varepsilon/(S\sigma)\},\qquad
 n=\lfloor\sigma/\delta\rfloor=\max\{1,\lfloor A/\varepsilon\rfloor\}.
\]
There is a trusted-advice code of length at most
\[
 \left\lceil \log_2 C_{T,r}+\log_2{T+n\choose T}\right\rceil         \tag{H11}
\]
which guarantees additive regret at most $\varepsilon$ for every admissible cost sequence with this capacity vector.

**Proof.** Use the minimal face $P$ from Section 2. Around $z^*$, add the grid boxes
\[
 \delta\lfloor z_t^*/\delta\rfloor\le z_t
 \le\delta(\lfloor z_t^*/\delta\rfloor+1).
\]
Their intersection with $P$ is a nonempty compact polytope. Choose any of its vertices $v$. Coordinatewise $|v_t-z_t^*|\le\delta$, and both vectors have nonnegative mass $\sigma$. Therefore
\[
 \|v-z^*\|_2^2\le\|v-z^*\|_\infty\|v-z^*\|_1\le2\sigma\delta.
\]
By (H6), the corresponding purchase schedule has regret at most $S\sigma\delta\le\varepsilon$.

It remains to encode $v$ without sending the optimum's entire face or its grid-box vector. Apply Lemma H1 to the refined polytope. Every pin now has the form $v_a=k_a\delta$, including pins at zero. A pinned purchase-height interval $I$ with anchor $a$ satisfies
\[
 v_t=d_t-d_a+k_a\delta\quad(t\in I).                                \tag{H12}
\]
If the capacity is constant on $I$, every coordinate in it is a grid multiple. Hence every pinned interval containing a non-grid coordinate contains a capacity-change edge. Call these intervals exceptional. There are at most $r-1$ disjoint exceptional intervals, and at most one unpinned interval. Describe each exceptional interval by its endpoints and one anchor index, and describe the free interval by its endpoints. The token count in (H9) covers these descriptions.

For every coordinate outside the exceptional and free intervals, record the integer $k_t=v_t/\delta$. For each exceptional interval record only its anchor integer at that anchor's position. Put zero at all other positions of a length-$T$ integer vector. The recorded coordinates are a subset of the actual nonnegative deficits, so
\[
 \delta\sum_{t=1}^T k_t\le\sum_{t=1}^T v_t=\sigma,
 \qquad \sum_{t=1}^T k_t\le n.
\]
There are ${T+n\choose T}$ such vectors. Given the interval description and this vector, the decoder reconstructs ordinary coordinates directly, exceptional intervals by (H12), and the sole free height from total demand. This reconstructs $v$ exactly. The decoder never needs the untransmitted face or grid boxes. Restrict the catalogue to valid descriptions, or send invalid descriptions to a fixed feasible schedule. Multiplying the two message counts proves (H11). $\square$

The proof includes $d_t=\sigma$. An apparent non-grid lower purchase pin $x_t=0$ need not be treated separately: the description (H4) removes that redundant constraint at the outset. If $z_t=\sigma=d_t$, all other deficits are zero; the resulting singleton is covered by the same component argument.

The binomial term has the two standard precision orders, up to absolute multiplicative constants:
\[
 \log{T+n\choose T}\asymp
 \begin{cases}
 T\log(1+A/(T\varepsilon)),&0<\varepsilon\le A/T,\\
 (A/\varepsilon)\log(1+T\varepsilon/A),&A/T\le\varepsilon\le A.
 \end{cases}                                                       \tag{H13}
\]
Thus the code splits into a capacity-order description and a smooth precision term. For $r=1$, the first term is absorbed into the precision term on the range in (H13). For $r\asymp T$, the first term is $O(T)$. No matching lower bound for every arbitrary capacity profile is asserted.

## 5. A sharply separated pair of capacity permutations

Fix the numerical parameters
\[
 \beta=\eta=1/4,\qquad S=1/2,\qquad L=3/4,\qquad U=11/4.
\]
Let $m\ge5$, $T=6m+1$, and $0<\sigma\le1/(T+1)$. Define
\[
 a={1-\sigma\over T},\qquad q={\sigma\over2m},\qquad b=a+q.           \tag{H14}
\]
Use $4m$ capacity-$b$ slots and $2m+1$ capacity-$a$ slots. Every capacity is at least $\sigma$, since $a\ge\sigma$, and
\[
 Ta+4mq=1+\sigma.
\]

The hard order starts with an $a$-slot, then alternates a pair of $b$-slots and an $a$-separator, using $2m$ pairs. The easy order places all $4m$ capacity-$b$ slots consecutively, followed by all $2m+1$ capacity-$a$ slots. These orders have exactly the same capacity multiset, not merely the same total, minimum, and maximum. The easy order has two constant runs. The hard order has $4m+1$ runs.

### 5.1. Linear cost family and optimum

Group consecutive pairs in groups of two. Each group $i$ has an independent hidden bit $\theta_i$. It identifies which pair is expensive. Every first slot of a pair has fixed linear cost coefficient $c=3/2$. The second slot of the expensive pair has coefficient $c+\eta$; the second slot of the other pair has coefficient $c-\eta$. Every separator has coefficient $3/4$. These are all legal $S$-smooth costs (their actual smoothness is zero), with marginal costs in the fixed interval $[L,U]$.

The target schedule fills every separator at $a$, places height $a$ on both slots of every expensive pair, and fills both slots of every cheap pair at $b$. Exactly one pair in each group is reduced by $q$ per slot. Its total purchase is
\[
 Ta+2mq=1.
\]

**Lemma H5 (global sharpness certificate).** This schedule $x^*(\theta)$ is the unique optimum. Every feasible schedule obeys
\[
 F_\theta(x)-F_\theta(x^*)\ge {\eta\over2}
       \sum_{t\text{ in a pair}}|x_t-x_t^*|.                         \tag{H15}
\]

**Proof.** Use signs $s_t\in\operatorname{sign}(x_t^*-x_{t-1}^*)$, including $s_1=1$ and $s_{T+1}=-1$. The switching subgradient at slot $t$ is $\beta(s_t-s_{t+1})$. Set $\lambda=c+\beta=7/4$.

For an expensive reduced pair use, in order, entering, internal, and leaving signs
\[
 (s_{\rm in},s_{\rm middle},s_{\rm out})=(1/2,-1/2,-1/2).
\]
All three edges have equal target heights, so these signs are valid. Both objective subgradient coordinates equal $\lambda$. For a cheap full pair use $(1,1/2,-1)$. The outer edges have the required signs, and both objective subgradient coordinates equal $\lambda-\eta/2$. There is a separator between every two pairs, so none of these edge assignments conflicts. A separator's objective subgradient $v_t$ is at most $3/4+2\beta=5/4$, whence $\lambda-v_t\ge1/2=2\eta$.

For any edge, its convex remainder is nonnegative. At an outer edge of a reduced pair, the target difference is zero and the chosen sign has magnitude $1/2$. Its switching remainder is therefore at least $(\beta/2)|x_t-x_s|=(\eta/2)|x_t-x_s|$, where $s$ is the adjacent separator. Write $z_s=a-x_s\ge0$. The triangle inequality gives
\[
 |x_t-x_s|\ge|x_t-a|-z_s.
\]
Each separator touches at most two such edges. Its certified linear term contributes at least $2\eta z_s$, which absorbs the total subtraction, at most $\eta z_s$. Each coordinate in a full cheap pair contributes the linear term $(\eta/2)(b-x_t)$. Subtracting $\lambda$ times the zero total-demand displacement and adding the remainders proves (H15), in fact with an additional nonnegative separator term. This is a global subgradient argument and permits actions below $a$, asymmetric pairs, and non-full separators.

If the gap vanishes, (H15) fixes every pair coordinate at its target. Total demand then forces all separators to be full as well. Uniqueness follows. $\square$

### 5.2. The causal Hamming lower bound

Label the bit so that the first pair in group $i$ is reduced when $\theta_i=0$ and full when $\theta_i=1$. Its first cost is the same in both cases. For a fixed advice message $j$, its first action $A_i^j$ is therefore a function only of $\theta_{< i}$. Predict bit one exactly when
\[
 A_i^j\ge a+q/2.
\]
An incorrect prediction incurs first-action error at least $q/2$. Equation (H15) implies
\[
 F_\theta(x^j)-F_\theta(x^*)\ge {\eta q\over4}
       \#\{i:\widehat\theta_i^j(\theta_{< i})\ne\theta_i\}.           \tag{H16}
\]

For any fixed causal binary predictor, the map from the bit string to its error string is a bijection: recover bits successively from the earlier recovered bits and the current error. Thus exactly ${m\choose k}$ input strings have $k$ mistakes. If a $B$-bit code guarantees regret at most $\varepsilon$ on every input, union coverage by its at most $2^B$ messages requires
\[
 2^m\le2^B\sum_{k=0}^{\lfloor4\varepsilon/(\eta q)\rfloor}{m\choose k}. \tag{H17}
\]
When $\varepsilon\le\eta\sigma/32=\sigma/128$, the summation cutoff is at most $m/4$, because $mq=\sigma/2$. The elementary binary entropy bound therefore gives
\[
 B\ge[1-h_2(1/4)]m,\qquad
 h_2(p)=-p\log_2p-(1-p)\log_2(1-p).                                \tag{H18}
\]
For exact optimization, (H17) gives $B\ge m$. This lower bound explicitly allows arbitrary causal adaptation after previous hidden bits have been revealed. It is not a packing argument for fixed action vectors.

For independent private randomization and expected regret, average each message's actions over its private seed on every observed cost history. The resulting policy is causal and feasible; convexity of (H2) makes its deterministic cost no greater than the expected randomized cost. Thus the same lower bounds apply.

### 5.3. A matching logarithmic lower bound for the easy order

The easy capacity order has a constant-capacity initial run of length $4m$. Put
\[
 J=\left\lfloor{4m-1\over3}\right\rfloor .
\]
Inside that run use candidate pairs at slots $(3j-1,3j)$, $1\le j\le J$. The slots $1,4,\ldots,3J+1$ separate the pairs and keep every pair strictly inside the constant-capacity run.

Let $P_0=9/4$ and $Q_0=3/4$. All first slots have original purchase coefficient $P_0$. A single hidden index $\theta\in\{1,\ldots,J\}$ has second-slot coefficient $P_0$; all other second slots, all separators, and all remaining slots have coefficient $Q_0$. These costs obey the fixed marginal bounds and have zero smoothness.

The proposed optimum is full capacity everywhere except on the selected pair, whose two deficits are $\sigma/2$. The shared pair capacity is $b\ge\sigma$, so it is feasible. Use the original purchase-coordinate switching signs. At the selected pair choose entering, internal, and leaving signs $(-1,0,1)$; its two objective subgradients equal
\[
 \lambda=P_0-\beta=2.
\]
At every unselected first slot choose entering and internal signs $(-1,1)$, giving subgradient $P_0-2\beta=\lambda-\beta$. These edges are between equal target heights. The candidate pairs are separated, so the prescriptions do not conflict. Fill all remaining edges with their actual signs, using any valid sign on equal-height edges. All $Q_0$-slots have subgradient at most $Q_0+2\beta=5/4$, leaving cap slack at least $3/4$. This proves optimality by subtracting the common demand multiplier.

For an arbitrary feasible schedule, let $u,v$ be its deficits at the selected first and second slots and let
\[
 W=\sigma-u-v
\]
be total deficit outside that pair. The certified cap slacks are at least $\beta$ on every outside slot. The selected internal edge has zero target difference and chosen sign zero, so its TV remainder is exactly $\beta|u-v|$. Consequently
\[
 F_\theta(x)-F_\theta(x^*)\ge
 \beta W+\beta|u-v|
 =\beta\bigl(\sigma-2\min\{u,v\}\bigr).                         \tag{H20}
\]
In addition, every unselected first-slot deficit is individually charged at least $\beta$ per unit. A zero gap in (H20) forces $W=0$ and $u=v=\sigma/2$, hence the optimum is unique.

Call a first slot marked when its deficit is at least $\sigma/4$. If regret is at most $\varepsilon_*=\sigma/128$, (H20) forces the selected first slot to be marked, whereas any marked unselected first slot would alone incur at least $\beta\sigma/4=\sigma/16>\varepsilon_*$. Thus success requires a mark exactly at the selected candidate and no false mark.

Fix one advice message. Consider its hypothetical history in which all second-slot coefficients encountered so far are $Q_0$. Its first mark, if one exists, predicts one index. Before the selected second slot is revealed, the actual history matches this hypothetical history. A successful run must therefore have its selected index at that fixed first mark. Each message can serve at most one of the $J$ inputs. Hence
\[
 B\ge\lceil\log_2 J\rceil=\Omega(\log T).                       \tag{H21}
\]
This argument is causal and also applies to exact optimization. Private expected-randomization lower bounds follow by the same averaging argument as in Section 5.2. The construction also fits the uniform profile with the same total capacity, by taking a sufficiently long internal part of its single constant run.

### 5.4. Consequences at identical accuracy

Take $\varepsilon_*=\sigma/128$. Since $m\ge5$ implies $\sigma\le1/32$,
\[
 {S\sigma^2\over2}={\sigma^2\over4}\le\varepsilon_*.
\]
Theorem H3 therefore gives $O(\log T)$ bits for every admissible smooth input on the easy capacity order, and (H21) gives the matching lower bound. Equation (H18) gives $\Omega(T)$ bits for the hard order, while Theorem H3 gives $O(T)$ bits. Thus at the same accuracy $\varepsilon_*$, the full smooth-class complexities of the easy and hard permutations are respectively $\Theta(\log T)$ and $\Theta(T)$. For the linear class, their exact advice complexities are likewise $\Theta(\log T)$ and $\Theta(T)$.

The uniform profile with the same total capacity has one run and also has the $O(\log T)$ bound at $\varepsilon_*$. Both of the two-valued profiles satisfy
\[
 \left\|d-{1+\sigma\over T}{\bf1}\right\|_\infty={2\sigma\over T},
 \qquad \max d_t-\min d_t=q=O(\sigma/T).                            \tag{H19}
\]
Indeed the low deviation is $-2\sigma/T$, and the high deviation is $q-2\sigma/T=(1+1/(2m))\sigma/T$, whose magnitude is smaller. Thus the first-order advice obstruction persists for capacities arbitrarily close to uniform, while all individual capacities are at least the entire surplus. In particular, total surplus, minimum/maximum, sorted capacities, and every symmetric function of the capacity multiset cannot determine the advice complexity even to a constant-factor order at this accuracy.

The result isolates a new obstruction relative to the previous uniform-capacity precision law: heterogeneous capacity order can contribute a linear-cost, first-order regret scale $\sigma$, whereas the uniform smooth precision scale is $S\sigma^2$. The mesh theorem supplies a reusable upper bound separating capacity-order information from the smooth precision entropy. It does not claim a complete sharp characterization for every heterogeneous profile or a robustness guarantee for incorrect advice.


# Appendix A. Earlier fixed-gradient and linear results

The following earlier results and their proofs are retained. Numbering and references in this appendix are local. Historical scope comments refer to this appendix alone; the current conclusions and limitations are stated in the introduction.

## Abstract

We study the number of trusted advice bits needed to approximate the offline optimum in scalar online conversion with switching costs. The horizon and capacity profile are known, while convex purchase costs arrive sequentially. For the class with fixed marginal-cost bounds and a fixed positive switching coefficient, we give an explicit feasible rounding code using $O(T\log(1/\varepsilon))$ bits for additive error $\varepsilon$. A family of continuously differentiable convex costs embeds $m$ sequentially hidden real parameters into $6m-1$ time slots and gives a matching-order lower bound even when all capacities are one. Its marginal costs lie in $[3/4,11/4]$ and its switching coefficient is $1/4$, independently of $m$. The lower bound accounts for the information revealed during execution: an advice message selects a causal predictor, not a fixed action vector. A two-slot subfamily also has an exact finite-bit minimax error. For context, we give self-contained interval and capacity formulations for linear costs, explicitly separating classical total-variation and coding tools from the candidate application-specific increment. The order result holds already in the uncapacitated class, but it does not cover a fixed global smoothness bound or establish robustness to incorrect advice. These are written mathematical results in a research manuscript, without external peer review or machine-checked proofs.

## 1. Model and meaning of the result

Fix an integer $T\geq1$, capacities $d_t\in[0,1]$ with $\sum_td_t\geq1$, and $\beta\geq0$. The entire capacity profile is known in advance. At time $t$, a differentiable convex function $g_t:[0,d_t]\to\mathbb R$ is revealed. It satisfies $g_t(0)=0$ and

$$0< L\leq g_t'(x)\leq U<\infty.$$

At a zero-capacity slot take any linear extension with slope in $[L,U]$; the only feasible action is zero. The player chooses $x_t\in[0,d_t]$ irrevocably and must satisfy $\sum_tx_t=1$. With $x_0=x_{T+1}=0$, the total cost is

$$F_g(x)=\sum_{t=1}^Tg_t(x_t)+\beta\sum_{t=0}^T|x_{t+1}-x_t|. \tag{1}$$

Let $\mathrm{OPT}(g,d)=\min F_g$. Existence follows from continuity and compactness. This is the minimization model in [1], with the information available to the algorithm stated explicitly.

A trusted oracle sees the whole input and sends one of at most $2^b$ messages before execution. A deterministic measurable algorithm may use that message, the known parameters, and all costs already revealed. A message does not specify a fixed action vector: different observed histories can produce different actions under the same message. We study accurate advice only. The oracle is not a stream of free real-valued predictions.

Let $B_T(\varepsilon;L,U,\beta)$ be the smallest integer $b$ such that one such algorithm, with a suitable advice message on every input, is feasible and has cost at most $\mathrm{OPT}+\varepsilon$ for every admissible cost sequence and capacity profile. Computational effort to find or decode advice is not charged. The advice alphabet may depend on $T,\varepsilon,L,U,\beta$ and the publicly known capacities.

**Theorem 1 (precision order).** Put $K=U+2\beta$ and

$$N=\left\lceil\frac{2KT}{\varepsilon}\right\rceil.$$

For every $\varepsilon>0$,

$$B_T(\varepsilon;L,U,\beta)\leq\left\lceil\log_2{N+T\choose T}\right\rceil. \tag{2}$$

For the fixed values $L=3/4$, $U=11/4$, $\beta=1/4$, let $m=\lfloor(T+1)/6\rfloor$ and $c_0=1/(64\pi e)$. If $T\geq5$ and $0<\varepsilon< c_0$, then, even when the input class is restricted to $d_t=1$ at every time,

$$B_T(\varepsilon;3/4,11/4,1/4)\geq\frac m2\log_2\frac{c_0}{\varepsilon}. \tag{3}$$

Consequently there are universal positive constants and an absolute $\varepsilon_0>0$ such that this worst-case bit complexity is $\Theta(T\log(1/\varepsilon))$ for all $T\geq5$ and $0<\varepsilon\leq\varepsilon_0$. The same order holds for the restricted class $d_t=1$. This notation refers to matching order, not matching leading constants.

The theorem is not a lower bound for every capacity profile: when $\sum_td_t=1$, the only feasible schedule is $x=d$ and zero advice suffices. The hard family below has no effective capacity restriction. It uses quadratic curvature $m$ near zero and a linear continuation beyond $1/(2m)$. Its gradients are uniformly bounded, but its smoothness constant is not bounded independently of $T$.

## 2. A feasible finite code for arbitrary convex costs

**Lemma 2 (cost continuity).** On the feasible set,

$$|F_g(x)-F_g(y)|\leq (U+2\beta)\|x-y\|_1. \tag{4}$$

**Proof.** Each purchase term is $U$-Lipschitz. The reverse triangle inequality gives

$$\left|\sum_{t=0}^T|x_{t+1}-x_t|-\sum_{t=0}^T|y_{t+1}-y_t|\right|
\leq\sum_{t=0}^T|(x_{t+1}-y_{t+1})-(x_t-y_t)|\leq2\|x-y\|_1.$$

The endpoint differences vanish. Adding the bounds proves (4). $\square$

**Proof of the upper bound in Theorem 1.** Let $x^*$ be any offline optimum. Define integers $k_t=\lfloor Nx_t^*\rfloor$ and $z_t=k_t/N$. Then $0\leq z_t\leq x_t^*\leq d_t$ and $\sum_tk_t\leq N$. Let $r=1-\sum_tz_t$. Because each rounding loss is smaller than $1/N$,

$$0\leq r< T/N.$$

From $z$, fill this residual greedily in increasing time order, adding at slot $t$ the smaller of the remaining residual and $d_t-z_t$. This gives a feasible schedule $\widehat x\geq z$ with total mass one: total residual capacity is at least $r$. Moreover

$$\|\widehat x-x^*\|_1\leq\|\widehat x-z\|_1+\|x^*-z\|_1=2r<2T/N.$$

Equation (4) gives error at most $\varepsilon$. The number of nonnegative integer vectors with $\sum_tk_t\leq N$ is ${N+T\choose T}$, by adjoining a slack coordinate. A fixed enumeration encodes $k$ using (2). The decoder knows all capacities and can reconstruct $\widehat x$ before execution. Hence the scheme is online-feasible even though the oracle used future costs to choose its message. $\square$

The elementary inequality ${a\choose T}\leq(ea/T)^T$ gives the convenient explicit estimate

$$B_T(\varepsilon;L,U,\beta)\leq1+T\log_2\left[e\left(1+\frac{2K}{\varepsilon}+\frac1T\right)\right]. \tag{5}$$

The rounding code does not require capacities to lie on a rational grid. Rounding a target schedule without the residual-fill step would generally violate the demand constraint.

## 3. An embedded family with many hidden coordinates

Fix $m\geq1$ and first take $T=6m-1$. There are $2m$ purchase pairs, each followed by a high-cost separator, except for the last pair. Group pairs $2i-1$ and $2i$ together. All capacities, including those at separators, are one. Set

$$\beta=\frac14,\qquad h_0=\frac1{4m},\qquad a=\frac1{8m},\qquad c=\frac1{2m},\qquad\theta\in[-a,a]^m.$$

Use the continuously differentiable convex function

$$q_m(x)=\begin{cases}\frac m2x^2,&0\leq x\leq c,\\[2pt]\frac x2-\frac1{8m},&c\leq x\leq1.\end{cases}$$

Its derivative is $\min\{mx,1/2\}$. In particular it has bounded derivative on the entire common action domain, not only along the proposed optimum.

The first cost in every pair is

$$g_0(x)=x+q_m(x).$$

The second cost in the positive pair of group $i$ is

$$g_i^+(x)=(1-2m\theta_i)x+q_m(x),$$

and the second cost in its negative pair is

$$g_i^-(x)=(1+2m\theta_i)x+q_m(x). \tag{6}$$

Every separator has the fixed cost $g_{\rm sep}(x)=9x/4+q_m(x)$. All marginal costs on $[0,1]$ belong to $[3/4,11/4]$. A cost $g_i^+$ reveals $\theta_i$, but it is revealed only after the first action in that positive pair has been chosen. All previous groups can reveal only $\theta_1,\ldots,\theta_{i-1}$.

**Lemma 3 (the optimum and its truncated-curvature certificate).** Let $P$ denote the purchase slots and $S$ the separators. The unique optimum purchases $h_0+\theta_i$ in both slots of the positive pair and $h_0-\theta_i$ in both slots of the negative pair. Its separator actions are zero. For every feasible $x$,

$$F_\theta(x)-F_\theta(x^*)\geq\frac m2\sum_{t\in P}(\min\{x_t,c\}-x_t^*)^2+\frac14\sum_{t\in S}x_t. \tag{7}$$

**Proof.** Each proposed purchase-slot action lies in $[1/(8m),3/(8m)]\subset(0,c)$, and each group purchases $4h_0=1/m$. Total demand is exactly one.

For a pair $(p,q)$ surrounded by zeros, the switching term is $\beta(p+|q-p|+q)$. At a fused value $p=q=h$, choose a subgradient $s\in[-1,1]$ for $|p-q|$. In a positive pair the two total-cost subgradient coordinates are

$$1+mh+\beta+\beta s,\qquad1-2m\theta_i+mh+\beta-\beta s.$$

With $h=h_0+\theta_i$ and $s=-m\theta_i/\beta=-4m\theta_i$, both coordinates equal $3/2$. Since $|s|\leq1/2$, this is a valid subgradient. The negative pair has $h=h_0-\theta_i$ and $s=4m\theta_i$, again yielding $3/2$ in both coordinates. At a zero separator with two positive neighbors the total-cost right subgradient is $9/4-2\beta=7/4$. Thus the certified linear term on a feasible displacement equals $\frac14\sum_{t\in S}x_t\geq0$, after subtracting $3/2$ times the zero total-mass displacement. This certifies global optimality.

For $0< h< c$, direct calculation gives

$$q_m(x)-q_m(h)-q_m'(h)(x-h)\geq\frac m2(\min\{x,c\}-h)^2.$$

It is equality for $x\leq c$. For $x\geq c$, the left-hand side is $\frac m2(c-h)^2+m(c-h)(x-c)$, which proves the inequality. Add these bounds over $P$, use nonnegative convex remainders at separators, and use the switching subgradient inequality to obtain (7). If the objective gap is zero, every separator action is zero and $\min\{x_t,c\}=x_t^*< c$ at each purchase slot. Hence $x_t=x_t^*$ everywhere, proving uniqueness. Global strong convexity is neither assumed nor used. $\square$

Direct substitution also gives

$$\mathrm{OPT}(\theta)=\frac{11}{8}-2m\sum_{i=1}^m\theta_i^2\in\left[\frac{43}{32},\frac{11}{8}\right].$$

## 4. The causal volume lower bound

We state the geometric fact used in the proof, including the information structure. Related causal prediction and volume-preservation arguments are classical; see Weissman and Merhav [4], Section IV-B. The lemma is included to make the reduction self-contained.

**Lemma 4 (triangular error volumes).** Let $f_i:\mathbb R^{i-1}\to\mathbb R$ be Borel functions and put

$$E_i(\theta)=f_i(\theta_1,\ldots,\theta_{i-1})-\theta_i.$$

The map $E:\mathbb R^m\to\mathbb R^m$ preserves Lebesgue measure. In particular, for any cube $Q$ and $R\geq0$,

$$\left|\{\theta\in Q:\|E(\theta)\|_2\leq R\}\right|\leq v_mR^m,\qquad v_m=\frac{\pi^{m/2}}{\Gamma(m/2+1)}. \tag{8}$$

**Proof.** Compose the coordinate transformations in reverse order $m,m-1,\ldots,1$. While coordinate $i$ is transformed, the earlier coordinates are still the original ones. Conditional on all other coordinates, the transformation is a translation followed by reflection in coordinate $i$. It preserves one-dimensional Lebesgue measure. Tonelli's theorem therefore shows that each such coordinate map preserves product Lebesgue measure; their composition is exactly $E$. This argument applies to arbitrary nonnegative measurable test functions and needs no differentiability or Jacobian assumption. Intersecting the inverse image of a radius-$R$ ball with $Q$ can only reduce its measure. $\square$

**Theorem 5 (finite-bit regret on the embedded family).** For every $b$-bit measurable deterministic algorithm, its worst-case additive regret over (6), even with the best message for each input, is at least

$$\frac1{64\pi e}\,2^{-2b/m}. \tag{9}$$

Conversely, this family admits a $b$-bit scheme with worst-case regret at most

$$\frac1{32}\,4^{-\lfloor b/m\rfloor}. \tag{10}$$

**Proof of (9).** Fix one message $j$. Let $A_i^j(\theta_{< i})$ be the first action in the positive pair of group $i$. It is a causal function of previously revealed parameters, because the current first-slot cost is fixed. Earlier actions under message $j$ are themselves functions of the same history. Its error from the offline optimum is

$$e_i^j=\min\{A_i^j(\theta_{< i}),c\}-h_0-\theta_i.$$

Functions defined only on feasible parameter histories can be extended Borel-measurably outside the cube, for example by coordinate clipping. If message $j$ gives regret at most $r$, (7) implies $\sum_i(e_i^j)^2\leq2r/m$. Lemma 4 bounds the volume of this successful parameter set by $v_m(2r/m)^{m/2}$. If the best of at most $2^b$ messages works everywhere, these sets must cover a cube of side length $\ell=1/(4m)$. Hence

$$\ell^m\leq2^b v_m(2r/m)^{m/2},\qquad
r\geq\frac{m\ell^2}{2v_m^{2/m}}\,2^{-2b/m}.$$

Finally $v_m^{2/m}\leq2\pi e/m$. One way to see this is to bound the integral of $\exp(-m\|z\|_2^2/2)$ below by $e^{-m/2}v_m$ on the unit ball, and evaluate its Gaussian integral. Substituting $\ell=1/(4m)$ proves (9). The same conclusion follows by applying this reasoning to every proposed uniform regret bound larger than the worst-case supremum, so no attainment of that supremum is required. $\square$

**Proof of (10).** Allocate $k=\lfloor b/m\rfloor$ bits to each coordinate and quantize $[-a,a]$ into $2^k$ equal cells, using their midpoints $q_i$. Follow the fused schedule with heights $h_0\pm q_i$. It is feasible and exactly meets demand. Direct expansion, or cancellation of the certified linear terms, gives

$$F_\theta(x(q))-F_\theta(x(\theta))=2m\sum_{i=1}^m(q_i-\theta_i)^2.$$

Each error is at most $a2^{-k}$, so the regret is at most $2m^2a^2 4^{-k}=4^{-k}/32$. $\square$

For a general horizon $T\geq5$, use $m=\lfloor(T+1)/6\rfloor$ groups and append up to five fixed high-cost separator slots, all still with capacity one. The proposed optimum is extended by zero. Choose zero subgradients on edges joining two appended zeros. Each appended coordinate then has total-cost subgradient at least $9/4-2\beta=7/4$, so the certificate (7) still holds with the extra nonnegative separator terms. These slots reveal no new parameters and leave the optimal value unchanged. Equation (9) implies (3). For $T\geq5$, $m\geq T/10$. Taking, for example, $\varepsilon_0=c_0^2$ makes (3) at least $(T/40)\log_2(1/\varepsilon)$; together with (5) this proves Theorem 1.

The theorem is formulated for deterministic algorithms. It also covers expected regret with private randomization independent of the oracle message: for each fixed message, replace actions by their expectations over the internal random seed on the given observed prefix. This is a causal feasible deterministic policy because the constraints are linear. Convexity of (1) makes its cost no larger than the expected randomized cost. An oracle permitted to inspect the private random seed is a different model and is not covered.

## 5. An exact two-slot precision law

The preceding order bound has a particularly transparent one-dimensional counterpart. Take $T=2$, capacities one, $\beta\geq0$, $\kappa>0$, and an interval $[a_0,a_1]\subset(0,1/2)$ of length $\ell>0$. Choose a known constant $A$ large enough that all purchase marginal costs are positive. Define

$$g_1(x)=Ax+\frac\kappa2x^2,\qquad
g_{2,\theta}(y)=(A-\kappa-2\beta+2\kappa\theta)y+\frac\kappa2y^2,\quad\theta\in[a_0,a_1]. \tag{11}$$

The parameter $\theta$ is unknown when $x_1$ is chosen. Demand forces $x_2=1-x_1$. For $x_1\leq1/2$, the switching cost equals $2\beta(1-x_1)$ and the derivative of the whole objective with respect to $x_1$ is $2\kappa(x_1-\theta)$. Convexity shows that the unique optimum is $x_1^*=\theta$.

**Theorem 6 (exact scalar minimax value).** Over the family (11), the smallest worst-case additive regret using at most $b$ trusted bits is exactly

$$R_b=\frac{\kappa\ell^2}{4}\,4^{-b}. \tag{12}$$

**Proof.** Projecting any first action onto $[a_0,a_1]$ cannot increase its cost for any parameter in that interval: the objective is convex with unique minimizer $\theta$. On the interval the regret is exactly $\kappa(x_1-\theta)^2$. Since the first observed cost is fixed, $2^b$ messages provide at most $2^b$ first actions. Intervals of radius $r$ around these actions can cover an interval of length $\ell$ only if $2(2^b)r\geq\ell$. Equally spaced cell midpoints attain radius $\ell/2^{b+1}$. Squaring and multiplying by $\kappa$ proves (12). $\square$

Every finite $b$ leaves positive regret, even when $\kappa$ is arbitrarily small. This is a statement about exact encoding, not a discontinuity of the achievable approximation error: the error in (12) tends to zero with $\kappa$. Scalar quantization is a classical mechanism, and (12) is its exact realization inside this two-slot model.

## 6. Linear costs: classical structure and capacity effects

This section gives a self-contained comparison with the nonlinear precision phenomenon. It is not presented as a new coarea theory or as a new general method for total-variation linear programs. Yang [3] already gives a general graph/budget structural theorem from which the uncapacitated single-interval existence statement can be recovered.

### 6.1. All minimizers without capacity restrictions

For linear costs $g_t(x)=c_tx$ and $d_t=1$, let $\mathcal I_T$ be all nonempty consecutive intervals, and define

$$r_I=\frac{\sum_{t\in I}c_t+2\beta}{|I|},\qquad r_* =\min_Ir_I,\qquad u_I=\mathbf1_I/|I|.$$

**Proposition 7 (interval representation).** The optimal value is $r_*$ and the complete optimal solution set is

$$\operatorname{conv}\{u_I:r_I=r_*\}. \tag{13}$$

**Proof.** For $y>0$, decompose $\{t:x_t>y\}$ into its consecutive components. Integrating over $y$ decomposes $x$ into positive multiples of interval indicators. Each component has exactly two boundary edges, so both purchase cost and total variation decompose without loss. Writing the weights in normalized form gives $x=\sum_I\lambda_Iu_I$, $\sum_I\lambda_I=1$ and $F(x)=\sum_I\lambda_Ir_I$ for this particular layer decomposition. Hence $F(x)\geq r_*$. Equality permits only minimizing intervals in that decomposition. Conversely, any convex combination of minimizing normalized intervals is optimal by convexity. $\square$

The unique-optimum criterion is exactly that one interval minimizes $r_I$. If $\Delta=\min\{r_I-r_*:r_I>r_*\}>0$, the same decomposition yields

$$\operatorname{dist}_1(x,\operatorname{argmin}F)\leq\frac{2(F(x)-r_*)}{\Delta}. \tag{14}$$

Indeed, the weight on nonoptimal intervals is at most the objective gap divided by $\Delta$, and replacing that weight by one optimal interval changes $x$ by at most twice that weight in $\ell_1$. If all intervals minimize, (14) is unnecessary and $\Delta$ is not defined. The set in (13) is not generally a face of the original simplex.

Encoding the index of one minimizing interval costs at most $\lceil\log_2(T(T+1)/2)\rceil$ trusted bits and gives an exactly optimal online schedule. When $\beta>0$ and $U-L>2\beta$, a matching-order lower bound is $\lceil\log_2 T\rceil$. To prove it, for each $j\in\{1,\ldots,T\}$ put price $L$ in the first $j$ slots and price $U$ thereafter. The unique minimizing interval is $[1,j]$: a shorter all-low interval has a larger switching ratio, and adding $s>0$ high-price slots changes the ratio relative to $[1,j]$ by $s[j(U-L)-2\beta]/[j(j+s)]>0$. An interval with fewer low-price slots is no better than extending it to all $j$ low slots, and a purely high-price interval is also worse. All these inputs have the same first observed price, but unique optimal first actions $1/j$. One message cannot produce two different first actions on that common observation. At least $T$ messages are necessary. Thus the exact trusted-advice complexity of this linear uncapacitated class is $\Theta(\log T)$ under these parameter conditions.

### 6.2. An exact interval lifting with capacities

For arbitrary feasible capacities, introduce heights $h_I\geq0$ for all intervals and let $q_I=\sum_{t\in I}c_t+2\beta$. Then the linear-cost optimum equals the finite linear program

$$\min_{h\geq0}\sum_Iq_Ih_I\quad\text{subject to}\quad
\sum_I|I|h_I=1,\qquad\sum_{I\ni t}h_I\leq d_t\quad(t=1,\ldots,T). \tag{15}$$

**Proposition 8 (exact lifting and dual certificate).** Program (15) has the same optimum as (1) with linear costs, and its dual value is

$$\max_{z\geq0}\left\{\min_{I\in\mathcal I_T}\frac{\sum_{t\in I}(c_t+z_t)+2\beta}{|I|}-\sum_td_tz_t\right\}. \tag{16}$$

**Proof.** Any feasible $x$ has its layer decomposition with interval heights. It yields feasible $h$ in (15), with identical cost. Conversely, any feasible $h$ defines $x_t=\sum_{I\ni t}h_I$. The triangle inequality gives $\mathrm{TV}(x)\leq2\sum_Ih_I$, and its linear purchase cost is exactly $\sum_Ih_I\sum_{t\in I}c_t$. Thus the cost of $x$ is at most the lifted objective. These two comparisons prove equality of optimal values. They do not assert cost equality for every arbitrary, overlapping interval representation.

For the dual, attach multiplier $\lambda\in\mathbb R$ to the demand equality and $z_t\geq0$ to the capacity inequalities. The Lagrangian is

$$\lambda-\sum_td_tz_t+\sum_Ih_I\left(q_I+\sum_{t\in I}z_t-\lambda|I|\right).$$

Its infimum over $h\geq0$ is finite exactly when every parenthesized coefficient is nonnegative. Eliminating $\lambda$ gives (16). Both finite linear programs are feasible and bounded, so finite-dimensional linear-programming strong duality applies. $\square$

Capacity can force disconnected purchasing. For example $T=3$, $d=(1/2,0,1/2)$ forces $x=(1/2,0,1/2)$. More generally, isolated slots of capacity $1/k$ reduce exact optimization to selecting the $k$ smallest prices: the switching cost is then the constant $2\beta$. The exact $k$-search advice bound is already studied in [5]; this reduction is context, not a new coding theorem.

## 7. Relation to prior work and actual increment

The open discussion in [1] motivates distinguishing cost shape and capacity structure. Its full online conversion theory is much broader than the interval calculation here. Our upper bound does not improve its robust competitive algorithms. Our lower bound uses a common-history construction and therefore does not infer online hardness merely by counting offline feasible solutions.

Established ingredients must be separated from any candidate novelty. Total variation as a level-set/Lovasz extension is standard [2]; the exact threshold relaxation in [6] also directly implies the existence of an optimal interval in the linear specialization. Graph total-variation programs with one budget, including connected constant components in basic solutions, are treated by [3]. Causal prediction codebooks, rate-distortion comparisons, and volume-preserving error maps are treated by [4]. The isolated-slot $k$-search information requirement has a direct antecedent [5].

The application-specific candidate increment is the explicit feasible embedding (6), whose first action in each positive pair must predict a new coordinate while the switching coefficient and gradient bounds stay fixed, together with the arbitrary-capacity rounding code. They yield the finite, nonasymptotic bounds (2), (3), (9), and (10) in the stated OCS advice model. We do not claim that the underlying geometric method or the generic precision exponent is new. A bounded literature search did not establish worldwide priority for this exact OCS result, and absence of a retrieved duplicate is not a priority certificate.

## 8. Verification and unresolved boundaries

The proofs establish statements over the continuous parameter sets; computational checks only corroborate selected identities, certificates and finite cases. The accompanying material includes exact rational checks of the embedded KKT certificate and quantized-family loss, independent convex/linear optimization comparisons, feasible-rounding checks, and a causal-volume toy example. None is a substitute for the proofs or a machine-checked formalization.

The main unresolved boundaries are: a sharp law under a smoothness constant independent of $T$; complexity for a specified general capacity profile; the optimal leading constants and dependence on $\beta$; and an advice scheme that combines finite precision with an optimal robustness guarantee under wrong advice. The main lower bound already uses the uniform profile $d_t=1$, so it does not rely on zero-capacity gaps or on capacities vanishing with $T$. The hard costs are $C^1$ and have a change of second derivative at $1/(2m)$; no same-constant assertion for a globally $C^2$ or uniformly smooth subclass is made.

For fixed $L>0$, $L\leq\mathrm{OPT}\leq U+2\beta$. Thus the order statement can be translated between small additive and multiplicative errors using these constants. It remains a trusted-advice result; its operational interpretation should not be conflated with a prediction-robust guarantee.

## References

[1] A. Lechowicz, N. Christianson, B. Sun, N. Bashir, M. Hajiesmaili, A. Wierman, and P. Shenoy. *Online Conversion with Switching Costs: Robust and Learning-Augmented Algorithms*. arXiv:2310.20598v3, 8 November 2024. Full text: https://arxiv.org/html/2310.20598v3 . The SIGMETRICS/PERFORMANCE 2024 abstract DOI is https://doi.org/10.1145/3673660.3655074 ; it must not be confused with the full 47-page author manuscript.

[2] F. Bach. *Learning with Submodular Functions: A Convex Optimization Perspective*. Foundations and Trends in Machine Learning 6(2-3), 2013. Author full text: https://www.di.ens.fr/~fbach/2200000039-Bach-Vol6-MAL-039.pdf .

[3] D. Yang. *A Specialized Simplex Algorithm for Budget-Constrained Total Variation-Regularized Problems*. arXiv:2507.13493v3, 18 May 2026. https://arxiv.org/html/2507.13493v3 .

[4] T. Weissman and N. Merhav. *On Competitive Prediction and Its Relation to Rate-Distortion Theory*. IEEE Transactions on Information Theory 49(12), 3185-3194, 2003. DOI: https://doi.org/10.1109/TIT.2003.820014 . Author full text: https://web.stanford.edu/~tsachy/pdf_files/On%20competitive%20prediction%20and%20its%20relation%20to%20rate-distortion%20theory.pdf .

[5] J. B. Clemente, H. N. Adorna, and P. L. Fernandez Jr. *Online Algorithms with Advice for the k-search Problem*. Philippine Journal of Science 151(4), 1321-1331, 2022. DOI: https://doi.org/10.56899/151.04.03 .

[6] T. Buhler, S. S. Rangapuram, S. Setzer, and M. Hein. *Constrained fractional set programs and their application in local clustering and community detection*. Proceedings of the 30th International Conference on Machine Learning, PMLR 28(1), 624-632, 2013, Theorem 1. https://proceedings.mlr.press/v28/buhler13.html .

# Appendix B. Earlier fixed-smoothness precision regimes

The following earlier results and their proofs are retained. Numbering and references in this appendix are local. Historical scope comments refer to this appendix alone; the current conclusions and limitations are stated in the introduction.

## Two precision regimes for finite advice in smooth online conversion

### Model and result

A schedule $x$ has $0\le x_t\le d_t$, $\sum_{t=1}^T x_t=1$ and $x_0=x_{T+1}=0$. Its cost is
\[
 F_g(x)=\sum_{t=1}^Tg_t(x_t)+\beta\sum_{t=0}^{T}|x_{t+1}-x_t|.
\]
Capacities are known and have sum at least one. Each convex cost $g_t$, with $g_t(0)=0$, is observed just before the irrevocable choice of $x_t$. Assume that $g_t'$ is $S$-Lipschitz on the entire feasible interval. A trusted oracle sends a finite message before the first cost is observed. A message selects a causal policy. Regret is excess cost over the offline optimum. Deterministic policies may be any measurable causal rules.

**Theorem.** Fix $S=1/2$, $\beta=1/4$ and marginal costs in $[3/4,11/4]$. For all sufficiently large $T$ and all $0<\varepsilon\le S/1024$, the optimal number of bits, with all capacities one, is
\[
 B_T(\varepsilon)=
 \begin{cases}
 \Theta\!\left(T\log(1+S/(T\varepsilon))\right),&0<\varepsilon\le S/T,\\
 \Theta\!\left((S/\varepsilon)\log(1+T\varepsilon/S)\right),&S/T\le\varepsilon\le S/1024.
 \end{cases}
\]
The constants are absolute. The upper bound in the first branch also holds for all known feasible capacity profiles. Both lower bounds also hold for private randomization and expected regret, provided the oracle message is independent of the private seed.

### Upper bounds

Choose an offline optimum $x^*$. Form a polytope $P$ inside the feasible set. Fix every coordinate at its active lower or upper bound at $x^*$, and require the weak sign of each neighbor difference to agree with that at $x^*$. Require equality on an edge when its difference at $x^*$ is zero. The endpoint differences give affine terms on the feasible set. Thus total variation is affine on $P$. The point $x^*$ is in the relative interior of $P$, since all remaining inequalities are strict at that point. For each $y\in P$, a small movement from $x^*$ in direction $x^*-y$ stays on $P$. Optimality and differentiability on this polytope imply that the directional derivative at $x^*$ toward $y$ is zero. Lipschitz continuity of the purchase gradients then yields
\[
 F_g(y)-F_g(x^*)\le(S/2)\|y-x^*\|_2^2.                \tag{1}
\]

For the fine precision bound, the oracle specifies the box and edge constraints of $P$, using at most $2T$ ternary symbols. Set $N=\lceil\sqrt{ST/(2\varepsilon)}\rceil$. There is a point $z$ of the simplex with integer coordinates in units of $1/N$ and $|z_t-x_t^*|\le1/N$. To obtain it, round all coordinates down and round up the required number of coordinates with nonzero fractional parts. The decoder knows the capacities and projects $z$ onto $P$ in Euclidean distance. Since $x^*\in P$, the projection $\widehat x$ satisfies $\|\widehat x-x^*\|_2^2\le T/N^2$, hence has regret at most $\varepsilon$ by (1). There are $\binom{N+T-1}{T-1}$ possible simplex grid points. The resulting $O(T)+\log_2\binom{N+T-1}{T-1}$ bits give the fine-precision bound. This includes arbitrary known capacities.

For the coarse precision bound assume all capacities are one. For each real $a>0$, decompose $\{t:x_t^*>a\}$ into its contiguous components. For a nonempty component $I$ let $z^I={\bf1}_I/|I|$. Every $z^I$ belongs to $P$. Neighboring coordinates with equal heights are either both included in the same component or neither included. At an entering or leaving edge the nonzero indicator has the same order as the original heights. Zero coordinates stay zero. If an upper bound of one is active, $x^*$ is a singleton schedule and all nonempty components are that singleton. The layer formula
\[
 x^*=\int_0^\infty\sum_{I\text{ component at }a}|I|z^I\, da,
 \qquad
 1=\int_0^\infty\sum_{I\text{ component at }a}|I|\, da
\]
expresses $x^*$ as a mixture of these vectors. The component intervals over all levels form a laminar family. As the level increases, each surviving component stays inside an earlier component.

Draw $N=\lceil S/(2\varepsilon)\rceil$ interval vectors independently from the mixture. Their average $y$ belongs to $P$, and $\mathbb E\|y-x^*\|_2^2\le1/N$ since all interval vectors have squared norm at most one. Some realization therefore satisfies (1) with regret at most $\varepsilon$. It is enough to encode its multiset of $N$ intervals. Encode the sorted list of their $2N$ endpoints and a word of opening and closing brackets. Laminarity gives a stack decoding. At a shared endpoint, open outer intervals before inner ones and close inner before outer ones, placing openings before closings. Copies of an identical interval can be nested in an arbitrary order. The number of such messages is at most
\[
 2^{2N}\binom{T+2N-1}{2N}.
\]
The decoder averages the normalized interval vectors. When $\varepsilon\ge S/T$, this costs $O((S/\varepsilon)\log(1+T\varepsilon/S))$ bits. The optimal face was used only by the oracle to prove the representation.

### Fine precision lower bound

Let $m=\lfloor T/2048\rfloor$, $h=1/(4m)$, and $\theta_i\in[-1/(8m),1/(8m)]$ independently specify real parameters for $i=1,\ldots,m$. Use two pairs per group and place a high-cost separator after every pair except the last. Append high-cost slots to attain horizon $T$. The first slot of each pair has cost $x+(S/2)x^2$. The second slots have costs $(1-2S\theta_i)x+(S/2)x^2$ and $(1+2S\theta_i)x+(S/2)x^2$, respectively. Every high-cost slot has cost $(9/4)x+(S/2)x^2$.

The optimum has height $h+\theta_i$ on both slots of the first pair and $h-\theta_i$ on both slots of the other. All high-cost slots are zero. The group mass is $1/m$, so the schedule is feasible. For a pair of equal positive heights, the two exterior TV edges contribute $\beta$ to the corresponding end slots, and the internal edge permits a contribution $(u,-u)$ with $|u|\le\beta$. In the first pair choose $u=-S\theta_i$ and in the second choose $u=S\theta_i$. Then both objective subgradients in each pair equal $1+Sh+\beta$. At a high-cost slot any compatible TV gradient leaves its initial derivative at least $9/4-2\beta>1+Sh+\beta$. This verifies optimality. Quadratic curvature gives objective gap at least $(S/2)\|x-x^*\|_2^2$ for any feasible $x$.

Fix one advice message. The first choice of group $i$ depends only on $\theta_{< i}$, since the first pair has a fixed first-slot cost. Its error from $h+\theta_i$ is a measurable triangular map in the parameters. This map preserves Lebesgue measure by successively applying coordinate translations and reflections in reverse coordinate order. Thus the message can achieve regret at most $\varepsilon$ on a parameter subset of volume at most $v_m(2\varepsilon/S)^{m/2}$, where $v_m$ is the volume of the Euclidean unit ball. The parameter cube has volume $(1/(4m))^m$. Using $v_m^{2/m}\le2\pi e/m$, coverage by $2^b$ messages implies
\[
 \varepsilon\ge \frac{S}{64\pi e m}2^{-2b/m}.
\]
The volume estimate follows by integrating $\exp(-m\|z\|_2^2/2)$ over the ball and over all space. Since $m\asymp T$ and $2048>2(64\pi e)$, this proves the lower bound throughout $0<\varepsilon\le S/T$ for sufficiently large $T$.

### Coarse precision lower bound

Suppose $S/T\le\varepsilon\le S/1024$. Set $m=\lfloor S/(128\varepsilon)\rfloor\ge8$, $J=\lfloor(T+1)/(3m)\rfloor\ge 4$ and $h=1/(2m)$. There are $m$ groups, each with $J$ candidate pairs. Place high-cost separators after all pairs except the last, and append high-cost slots if needed. On each first slot the cost is $x+(S/2)x^2$. Exactly one pair in each group has the same cost on its second slot. Its index is $\theta_i\in\{1,\ldots,J\}$, revealed only at the second slot. Every other second slot and every separator costs $(9/4)x+(S/2)x^2$.

The optimum buys $h$ at both slots of each selected pair and zero elsewhere. To certify this, write the TV gradient using edge signs $s_t\in\operatorname{sign}(x_t-x_{t-1})$, with subgradient $\beta(s_t-s_{t+1})$ at slot $t$. At a selected fused pair choose internal edge sign zero, so both subgradients total $1+Sh+\beta$. Each unselected first slot has both adjacent edges between zeros. Assign its entering edge $+1$ and its exiting edge $-1$, giving total marginal $1+2\beta$. These prescriptions do not conflict because all pairs have a separator between them. Remaining edges between zeros can use zero. Each high-cost slot has total marginal at least $9/4-2\beta$. For $m\ge8$, the resulting linear slack is at least $\beta/2$ at each unselected first slot and nonnegative elsewhere after subtracting the common demand multiplier. With the purchase quadratic remainder,
\[
 F_g(x)-F_g(x^*) \ge
 (\beta/2)\sum_{\text{unselected first slots}}x_t+
 (S/2)\sum_{\text{selected first slots}}(x_t-h)^2.          \tag{2}
\]

Call an action on a first slot marked when its amount is at least $h/2$. A marked unselected slot alone would cost at least $\beta/(8m)>\varepsilon$ by (2), since $m\varepsilon\le S/128$ and $S=2\beta$. A selected slot without a mark costs at least $S/(32m^2)$, so at most $m/4$ selected slots can be unmarked at regret at most $\varepsilon$. Thus a successful message must mark at least $3m/4$ selected first slots, without falsely marking any unselected first slot.

For a fixed message and history from earlier groups, consider the first mark in the current group along the hypothetical path where every previous candidate in that group has a high second-slot cost. This gives at most one prediction of $\theta_i$ as a function of $\theta_{< i}$. Before the selected second slot the actual history matches the hypothetical path. On any group that is hit with no false mark, the prediction must equal $\theta_i$. Under independent uniform indices, the conditional chance of each hit is at most $1/J$. For a fixed subset of groups the chance of hits on all of them is at most the product of these bounds, by conditioning in chronological order. Hence the fraction of all inputs served by one message is at most
\[
 2^m J^{-3m/4}.
\]
Coverage by $2^b$ messages gives $b\ge (3m/4)\log_2J-m\ge (m/4)\log_2J$. Here $m\asymp S/\varepsilon$ and $\log J\asymp\log(1+T\varepsilon/S)$. This proves the second lower bound.

For a randomized policy and a fixed message, averaging its actions over the private seed yields a feasible deterministic causal rule. Convexity makes the average schedule's cost no greater than expected randomized cost. The same lower bounds therefore apply in the stated private-randomization model.

### Comparison

The earlier fixed-gradient construction for online conversion uses a curvature that grows with the horizon. The fine branch here derives from a second-order cover on the optimal TV and capacity face and a globally smooth causal construction. The coarse branch uses a different obstruction, since it forces the oracle to locate several hidden favorable purchase pairs while preserving the shared budget. Its upper bound uses the classical one-dimensional layer representation, with a laminar code tailored to the selected interval mixture. The argument is for trusted messages with additive regret and gives no guarantee against incorrect advice.

- Lechowicz et al., [Online Conversion with Switching Costs: Robust and Learning-Augmented Algorithms](https://arxiv.org/abs/2310.20598v3), for the scalar conversion model.
- Weissman and Merhav, [On Competitive Prediction and Its Relation to Rate-Distortion Theory](https://doi.org/10.1109/TIT.2003.820014), for finite-message causal coding background.

# Appendix C. Earlier near-saturated uniform capacities

The following earlier results and their proofs are retained. Numbering and references in this appendix are local. Historical scope comments refer to this appendix alone; the current conclusions and limitations are stated in the introduction.

## Finite advice with almost fully used uniform conversion capacities

A schedule buys \(0\le x_t\le d\) over \(T\) slots, with total purchase one and \(x_0=x_{T+1}=0\). Costs are \(\sum_t g_t(x_t)+\beta\sum_{t=0}^T|x_{t+1}-x_t|\). The cost \(g_t\) is convex, is revealed before the slot's purchase, and has \(S\)-Lipschitz derivative. A trusted finite advice message arrives before the sequence starts. We analyze uniform capacities whose total exceeds the required purchase by a small amount.

**Theorem.** Let \(S=1/2\), \(\beta=1/4\), and restrict the purchase marginal costs to \([3/4,11/4]\). Set \(d=(1+\sigma)/T\) for \(0<\sigma\le1/(T-1)\). For all sufficiently large \(T\) and \(0<\varepsilon\le S\sigma^2/1024\), the necessary and sufficient advice length to guarantee additive regret at most \(\varepsilon\) on every input is
\[
 \begin{cases}
 \Theta\!\left(T\log(1+S\sigma^2/(T\varepsilon))\right),
       & 0<\varepsilon\le S\sigma^2/T,\\[2mm]
 \Theta\!\left((S\sigma^2/\varepsilon)\log(1+T\varepsilon/(S\sigma^2))\right),
       & S\sigma^2/T\le\varepsilon\le S\sigma^2/1024 .
 \end{cases}
\]
Constants are absolute, including as \(\sigma\downarrow0\). The same orders hold with expected regret and private randomization independent of the advice. At \(\sigma=0\) there is a unique feasible schedule and no advice is required.

### Deficit transformation

Put \(y_t=(d-x_t)/\sigma\). Then \(\sum y_t=1\) and \(0\le y_t\le d/\sigma\). Interior switching costs scale by \(\sigma\) since \(d\) is common. The two exterior switches are \(2d-\sigma(y_1+y_T)\). Extend \(y\) by zero at the endpoints and, for any constant \(C\), define
\[
 \widetilde g_t(y)=
       [g_t(d-\sigma y)-g_t(d)]/\sigma+(C-2\beta\mathbf1_{\{t=1,T\}})y .
\]
For \(T>1\), direct substitution gives
\[
 F_g(x)=\sum_t g_t(d)+2\beta d-\sigma C
       +\sigma\left[\sum_t\widetilde g_t(y_t)+\beta\,{\rm TV}(y)\right].
\]
There is one factor \(-\beta(y_1+y_T)\) from the original exterior switches, and a second factor in the new linear costs to cancel the new positive exterior switches. Thus regret is multiplied by \(\sigma\). The map between policies is causal in both directions. The transformed derivative is \(S'=\sigma S\)-Lipschitz. The assumption on \(\sigma\) is equivalent to \(d/\sigma\ge1\), so the transformed capacity imposes no constraint beyond the nonnegative demand-one simplex. Reflection changes the signs of purchase marginals, but the upper approximation argument below uses only convexity and the smoothness constant.

### Upper advice bound with variable smoothness

For an optimum on the simplex, retain its zero coordinates and the weak signs of all adjacent differences, including equality when it was equal. This makes a face of a polyhedral cell on which total variation is affine and the optimum is in the relative interior. Its objective gap at any point in that cell is at most \(S'/2\) times the squared Euclidean distance, by vanishing of the restricted first derivative and the smoothness of the purchase costs.

At target regret \(\varepsilon'=\varepsilon/\sigma\), encode this cell with \(O(T)\) bits. Encode a simplex grid approximation in mass units \(1/N\) for \(N=\lceil\sqrt{S'T/(2\varepsilon')}\rceil\), rounding with each coordinate within \(1/N\). Project the grid approximation into the cell. Nonexpansiveness relative to the optimum gives regret at most \(\varepsilon'\). The grid uses \(\binom{N+T-1}{T-1}\) points. This yields \(O(T\log(1+S'/(T\varepsilon')))\) bits in the fine regime.

In the coarse regime, layer the optimum by the connected intervals of its strict superlevel sets. The normalized indicator of every such interval stays in the same cell, including the zero constraints and equal heights. The layer weights, equal to the interval length times the height increment, sum to one. The optimum is the mean of a normalized interval vector of squared norm at most one. An average of \(N=\lceil S'/(2\varepsilon')\rceil\) independent such vectors has squared error at most \(1/N\) in expectation. Some such average meets the regret bound. The chosen intervals are laminar. Their sorted \(2N\) endpoints and a bracket word encode the entire multiset using at most \(2^{2N}\binom{T+2N-1}{2N}\) possibilities, with nested ordering for repeated intervals and endpoints. This gives the coarse rate. Both calculations use constants independent of \(S'\).

### Lower advice bounds and legal marginal costs

The smooth simplex lower constructions remain uniform for \(0< S'\le S\). We specify which quantities rescale. Every purchase cost has quadratic curvature \(S'\). In the fine construction take \(m=\lfloor T/2048\rfloor\), four inexpensive slots per group arranged in two pairs, and high-cost separators between pairs. For \(h=1/(4m)\), the pair heights are \(h+\theta_i,h-\theta_i\) with \(\theta_i\in[-1/(8m),1/(8m)]\). Each first slot has linear marginal 1, and the second slots have marginals \(1-2S'\theta_i,1+2S'\theta_i\). Other slots have linear marginal \(9/4\). Interior fused edges require TV subgradients of size at most \(S'|\theta_i|\le\beta\), so the target schedules have the same common multiplier \(1+S'h+\beta\) on the active slots. Inactive slots have strictly larger marginal. Strong convexity gives regret at least \(S'/2\) times squared distance. For a fixed message and deterministic policy the first-slot errors form a triangular translation and reflection of the independent hidden \(\theta_i\), thus preserve Lebesgue volume. The volume of the box covered by one message is at most the \(m\)-ball volume at radius \(\sqrt{2\varepsilon'/S'}\). With \(v_m^{2/m}\le2\pi e/m\), \(2^b\) messages require \(\varepsilon'\ge S' 2^{-2b/m}/(64\pi e m)\), giving the fine rate with uniform constants.

For the coarse construction take \(m=\lfloor S'/(128\varepsilon')\rfloor\ge8\), \(J=\lfloor(T+1)/(3m)\rfloor\), and place \(J\) candidate pairs per group with high-cost separators. The first slot of every pair has linear marginal 1; the second slot has marginal 1 only for the one hidden selected pair, and \(9/4\) otherwise. The optimal purchases are \(h=1/(2m)\) on both slots in each selected pair. The unused first slots have TV subgradient \(2\beta\), while the selected ones have \(\beta\). Since \(S'\le2\beta\) and \(m\ge8\), the linear slack at the unused first slots is at least \(\beta/2\). Buying \(h/2\) on a false pair therefore costs more than \(\varepsilon'\), and missing \(h/2\) on a selected first slot costs at least \(S'/(32m^2)\). A successful policy must predict at least \(3m/4\) of the selected indices without any false marked first slot. For each message and in each group the first mark before revealing the selected second slot can predict only one index as a function of previous groups. For independent uniform indices one message succeeds on at most \(2^m J^{-3m/4}\) of all inputs. The logarithm of this counting bound yields the coarse rate.

For an original input with these transformed costs, choose \(C=29/8\). For \(0\le y\le1\) prescribe
\[
 g_t'(d-\sigma y)=C-2\beta\mathbf1_{\{t=1,T\}}-\widetilde g_t'(y).
\]
The transformed derivatives are at least \(1-2S'\max_i|\theta_i|\), using zero in place of the \(\theta_i\) bound for the coarse construction, and at most \(9/4+S'\). Since \(S'\le1/[2(T-1)]\), the original derivatives are in \([3/4,11/4]\) for all sufficiently large \(T\). Extend the derivative constantly when \(y>1\) and choose the additive constant so \(g_t(0)=0\). The resulting \(g_t\) is convex with derivative Lipschitz constant \(S'/\sigma=S\). Its transformed costs agree on the entire relevant interval. This realizes the lower constructions by legal original inputs. Averaging private-seed policies at every observed history makes a deterministic causal schedule of no larger regret by convexity, so the same lower bounds hold for the stated randomness model.

### Scope

The result concerns the small-surplus capacity profiles where a deficit coordinate can carry all the surplus. The proof reduces the effective smoothness scale in the regret problem from \(S\) to \(S\sigma^2\). The exact conjugacy is valid even beyond this surplus range, but then the transformed simplex has binding caps and its coarse advice rate is unresolved. In a nonuniform capacity profile the neighboring deficit differences contain different offsets, so this conjugacy to ordinary TV does not apply. The basic scalar conversion model is developed in the online conversion literature. [Lechowicz et al.](https://arxiv.org/abs/2310.20598v3)
