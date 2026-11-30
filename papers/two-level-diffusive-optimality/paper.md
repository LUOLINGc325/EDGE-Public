# Exact optimal diffusive energy extraction for two energy levels

## Abstract

Consider finitely many equal-volume cells with two assigned energies. An allowed operation symmetrically averages any pair by a fraction between zero and one half. For arbitrary initial populations, we give an exact algorithm for the minimum final energy over every finite protocol and the closure of its reachable set. Sort the cells by population, fully average an adjacent low-energy/high-energy pair whenever its labels occur in this order, and exchange the equal entries in the sorted representation. Every legal choice gives the same terminal energy, and at most the product of the two group sizes operations suffice. The proof constructs a continuous piecewise-linear value function whose coefficients, in population order, are nonincreasing. It is therefore nondecreasing under every allowed pair average, including same-energy mixing and temporary energy increases. For a rectangular zero-one initial population, the optimum is an exact binomial positive-part expectation. In the balanced case, the previously known central-binomial protocol error is globally optimal. Thus a square-root resolution obstruction is unavoidable in this model. The statements concern idealized equal-volume mixing, not a kinetic or engineering model of a fusion device.

## 1. Problem and relation to prior work

Phase-space rearrangement and diffusive energy extraction [7,8] provide idealized bounds on how much particle energy an externally imposed mixing process can release. This paper studies a finite model with a particularly important degeneracy: the cell energy has only two values. The initial populations need not have two values.

Hay, Schiff and Fisch [1,2] developed the finite diffusive-exchange problem and its extreme-point description. Their results already justify finite searches using full pair averages and reduced words; neither that reduction nor the diffusion-polytope framework is a contribution of this paper. Kolmes and Fisch [3] gave an explicit fine-grid protocol approaching Gardner restacking. Their Eq. (14) already contains the central-binomial residual for equal initially empty and filled blocks, and their Eq. (15) gives its square-root decay. They leave open whether a different sequence can have a faster convergence rate. We attribute both their construction and its evaluated output to that work.

For the same two-energy setting, Kolmes, Helander and Fisch [8] already prove that diffusive extraction releases at least one half of the Gardner-available energy for arbitrary equal-size two-row populations, and determine the exact optimum of the four-cell uniform example. Their pairing construction is not asserted to solve the general optimum. The present result replaces such a guaranteed extraction bound by the exact optimum for all initial populations and both group sizes.

In a related thermal setting, Korzekwa and Lostaglio [4] give general reachability and optimization procedures for Markovian thermal processes. Czartowski, de Oliveira Junior and Korzekwa [5] give memory-assisted protocols, including uniform-equilibrium approximations, and ask about optimal convergence with memory size. Liu and Hu [6] study further cooling and work protocols. General optimization procedures and constructive convergence bounds therefore precede the present work. The contribution here is an explicit solution for the entire two-valued objective class, for every finite size and every initial population, together with a sharp finite-resource converse. Our proof does not require an external extreme-point theorem.

**Contribution statement.** For every two-level energy assignment and every initial population vector, a sorted adjacent-inversion algorithm attains the minimum energy over all symmetric partial-averaging protocols and their reachable closure, in at most mn full averages; its value function certifies a matching lower bound against all such protocols.

The scope of the convergence claim is precise. The balanced zero-one family supplies a worst-case obstruction for any assertion that is uniform over a class containing that family. We do not claim the same convergence rate for every continuum profile, every multi-energy system, nonuniform cells, or finite-temperature thermal operations. The literature assessment is a bounded search rather than a certification of worldwide priority.

## 2. Model and statement of the main theorem

Let I be a finite set with $d=m+n$ elements, partitioned into A and B, where $|A|=m$ and $|B|=n$. The cell volumes are equal and fixed. The energies are $e_A\lt e_B$. A population vector is $x\in\mathbb R^I$; physical populations satisfy $x_i\ge0$. Write


$$
M(x)=\sum_{i\in I}x_i,\qquad C_B(x)=\sum_{i\in B}x_i,
 \qquad E(x)=e_A M(x)+(e_B-e_A)C_B(x).                 \tag{2.1}
$$


For distinct i,j and $0\le t\le1/2$, define $T_{ij}(t)$ by


$$
(T_{ij}(t)x)_i=(1-t)x_i+t x_j,\qquad
 (T_{ij}(t)x)_j=t x_i+(1-t)x_j,                       \tag{2.2}
$$


leaving all other coordinates unchanged. A protocol is a finite composition, including the empty composition, of these operations. It may use any pair, repeat pairs, and increase energy at intermediate steps. The choices and stopping length may depend on the observed state. All operations conserve M and preserve nonnegativity. Let $\mathcal{R}(x)$ be the set of finite-protocol endpoints and let its closure be the ordinary Euclidean closure. No physical permutation or swap is an additional free operation.

The algorithm maintains a list of physical cells sorted by nondecreasing population. Each cell keeps its fixed energy label. If adjacent entries have labels AB, fully average those two physical cells and then put their equal-valued entries in the opposite order in the list. Thus the label substring becomes BA. This last exchange is a choice of representation of equal values: it is not a physical population swap. Continue until there is no adjacent AB. Define $V_B(x)$ to be the final sum over the physical B cells.

**Theorem 2.1 (exact two-level optimum).** The algorithm is well defined for every real x: its terminal ordered value list, and hence $V_B(x)$, does not depend on the choice of legal adjacent pair; its value does not depend on the ordering of initially tied populations. It uses exactly the number of A-before-B inversions of its chosen initial label word and at most mn full averages. Moreover,


$$
\min_{y\in \mathcal{R}(x)}C_B(y)
 =\min_{y\in\overline{\mathcal{R}(x)}}C_B(y)=V_B(x).           \tag{2.3}
$$


In particular, the minimum energy is $e_A M(x)+(e_B-e_A)V_B(x)$. Every finite prefix of any infinite sequence satisfies the same lower bound; therefore so does the liminf of its energy. The complete bipartite set of A-B pairs suffices to attain the optimum allowed by the complete graph.

The theorem does not assert that mn is the minimum possible number of operations. It bounds the length of an attaining construction. The $m=0$ or $n=0$ cases, when used below as auxiliary boundary cases, have constant objectives and require no operations.

## 3. A canonical sorted averaging process

### 3.1. Termination and independence of the legal choices

A sorted state consists of a nondecreasing real list $z_1,\ldots,z_d$ and a binary label word w with m letters A and n letters B. A legal move at k requires $w_k=A$ and $w_{k+1}=B$. Replace $z_k,z_{k+1}$ by their arithmetic mean and replace the two labels AB by BA. The list remains nondecreasing because that mean lies between the replaced entries.

Define $J(w)$ as the number of pairs $p\lt q$ with $w_p=A$ and $w_q=B$. A legal adjacent exchange decreases J by exactly one. No other pair changes its relative order, so all sequences terminate after at most mn moves. A terminal word is $B^nA^m$: if an A occurred before any B, the segment joining them would contain an adjacent AB. Conversely this terminal word has no legal move. Consequently every terminating sequence has exactly $J(w)$ moves.

**Lemma 3.1 (choice independence).** Every initial sorted state has one terminal sorted state, independently of legal choices.

*Proof.* Induct on J. The assertion is immediate at $J=0$. If two distinct moves are available, their adjacent index sets are disjoint: two occurrences of AB cannot overlap. The averages therefore commute, and their label exchanges commute. Either first move leaves the other available, and performing both produces exactly the same state. The common state has inversion count $J-2$. By induction, the states after one move have the same terminal state as this common descendant. Comparing any pair of first moves proves the claim. The case of a single available move uses the induction hypothesis directly. This argument includes coincident numerical values. ∎

### 3.2. Independence of population ties

**Lemma 3.2 (tie invariance).** The final B sum is unchanged by any reordering of equal initial populations.

*Proof.* It suffices to consider an adjacent transposition inside a tie block. If the two labels agree, the numerical list and label word are unchanged. Physical identities within that one energy class do not enter the final sum. If the labels differ, call the ordering with AB the first representation and the one with BA the second. In the first, applying this legal move leaves both numerical values unchanged and produces precisely the second numerical-label state. Lemma 3.1 identifies their terminal states. Every tie-block permutation is a product of adjacent transpositions. ∎

Thus $V_B$ is defined on physical vectors without a choice of sorting rule. Its entire real domain is useful for the proof, although nonnegative vectors are the physical domain.

## 4. A monotone value function and the global converse

### 4.1. Linear coefficients on each ordering chamber

Fix a permutation of the physical cells and the closed chamber in which this order is nondecreasing. The label word is fixed. Choose a legal sequence of adjacent moves $k_1,\ldots,k_r$ for this word, for example always the leftmost legal move. The choices depend only on the word. Let $H_k$ denote the $d\times d$ matrix that averages coordinates k,k+1 and fixes the others. It is symmetric and doubly stochastic. With the initially sorted vector z and the terminal cost vector


$$
c=(\underbrace{1,\ldots,1}_{n},\underbrace{0,\ldots,0}_{m}),
$$


we have on this entire closed chamber


$$
V_B(x)=c^T H_{k_r}\cdots H_{k_1}z=g^Tz,
 \qquad g=H_{k_1}\cdots H_{k_r}c.                    \tag{4.1}
$$


There is no omitted permutation matrix: exchanging the two entries after a full average does not change the numerical list, and the label changes are already used to choose subsequent moves and the final vector c.

**Lemma 4.1 (ordered coefficients).** In every such chamber,


$$
1\ge g_1\ge g_2\ge\cdots\ge g_d\ge0,
 \qquad \sum_{k=1}^d g_k=n.                         \tag{4.2}
$$


*Proof.* Adjacent averaging preserves a nonincreasing list: its new common value lies between the two old values and therefore between the unchanged neighboring values. Begin with c, which is nonincreasing, and apply the matrices in (4.1) from right to left. Each also preserves the interval $[0,1]$ and the coordinate sum. ∎

**Lemma 4.2 (continuity).** $V_B$ is a globally continuous piecewise-linear function on $\mathbb R^I$.

*Proof.* There are finitely many sorting permutations. Formula (4.1) is linear on each of their closed chambers. On intersecting chambers, the permissible sorting orders differ only inside equal-value blocks. Lemma 3.2 shows that the formulas agree there. The finite closed-chamber formulas therefore define a continuous function: a convergent sequence has subsequences in finitely many chambers, each with the same limiting value. ∎

### 4.2. Monotonicity under an arbitrary partial average

**Lemma 4.3 (universal mixing monotonicity).** For every x, every pair i,j and every $0\le a\le1/2$,


$$
V_B(T_{ij}(a)x)\ge V_B(x).                          \tag{4.3}
$$


*Proof.* If $x_i=x_j$ there is no change. Relabel the pair so that $x_i\lt x_j$ and put $\Delta=x_j-x_i>0$. Parameterize the operation by $y(t)=T_{ij}(t)x$, $0\le t\le a$. The two moving coordinates are $x_i+t\Delta$ and $x_j-t\Delta$. They remain in this order until their possible meeting at $t=1/2$. Each moving coordinate crosses each unchanged coordinate at most once. Subdivide $[0,a]$ at these finitely many crossing times. On each open subinterval choose a sorting order compatible with all weak inequalities, keeping any permanently tied unchanged coordinates in a fixed order. Then one formula (4.1) applies throughout the subinterval, and the rank r of i is smaller than the rank s of j. Consequently


$$
\frac{d}{dt}V_B(y(t))=\Delta(g_r-g_s)\ge0.          \tag{4.4}
$$


Here $\Delta$ is the difference of the original coordinates, not their time-dependent difference. Formula (4.2) gives the sign. Continuity from Lemma 4.2 joins the finitely many intervals and includes all crossing times and the endpoint. The assertion follows. ∎

The derivative argument uses neither the energy labels of i,j nor the sign of the actual energy change. It therefore covers same-level pairs and all temporary energy increases.

### 4.3. Proof of Theorem 2.1

Every legal greedy move averages an A population u and a B population v with $u\le v$. Its change in $C_B$ is $(u-v)/2\le0$. Thus, for every state y,


$$
V_B(y)\le C_B(y).                                 \tag{4.5}
$$


By Lemma 4.3, a finite protocol x to y satisfies $V_B(y)\ge V_B(x)$. Combining this with (4.5),


$$
C_B(y)\ge V_B(y)\ge V_B(x).                        \tag{4.6}
$$


The greedy protocol attains the right-hand side by definition. Lemmas 3.1 and 3.2 give its choice and tie independence, and the inversion count gives its length. If y is only in the closure of $\mathcal{R}(x)$, approximate it by finite endpoints and pass to the limit in the continuous linear function $C_B$. This proves (2.3). Each finite prefix of any infinite sequence obeys (4.6), so its liminf also does. Mass conservation converts the result to E by (2.1). All moves of the attaining algorithm are A-B moves, proving the bipartite assertion. ∎

Sorting costs $O(d\log d)$ comparisons. Maintaining the sorted list and its legal adjacent pairs permits $O(mn)$ arithmetic updates after sorting. This is an arithmetic-operation bound, not a bound on bit complexity, experimental time, radio-frequency power, or the time needed to realize exact equilibration.

## 5. Rectangular populations and an exact finite-resource law

Set $x_i=0$ for $i\in A$ and $x_i=1$ for $i\in B$. Let $R(m,n)=V_B(x)$, with $R(0,n)=n$ and $R(m,0)=0$. The scalar residual $R(m,n)$ is distinct from the reachable set denoted by calligraphic R.

One legal schedule moves the rightmost A successively across all B entries, then repeats with the remaining rightmost A. In physical terms, each fresh zero A cell is averaged with the B cells in their order. If $q_{ij}$ is the common output at the crossing of the i-th processed A cell and the j-th B cell, then


$$
q_{0j}=1\ (j\ge1),\qquad q_{i0}=0\ (i\ge1),\qquad
 q_{ij}=\tfrac12(q_{i-1,j}+q_{i,j-1})\ (i,j\ge1).     \tag{5.1}
$$


The value at (0,0) is unused. The final B populations are $q_{m1},\ldots,q_{mn}$. This grid construction is the same kind of protocol used in [3]; optimality follows here from Theorem 2.1.

**Theorem 5.1 (rectangular optimum).** If X has binomial distribution with $m+n$ trials and success probability 1/2, then


$$
R(m,n)=2\mathbb E[(X-m)_+]
 =2^{1-m-n}\sum_{k=m+1}^{m+n}(k-m)\binom{m+n}{k}.    \tag{5.2}
$$


*Proof.* Summing (5.1) over $j=1,\ldots,n$ gives


$$
R(m,n)=\tfrac12 R(m-1,n)+\tfrac12 R(m,n-1),          \tag{5.3}
$$


for $m,n\ge1$, with the stated boundary values. For the candidate $F(m,n)=2\mathbb E[(X-m)_+]$, write $X=Y+Z$ with $Y\sim\operatorname{Bin}(m+n-1,1/2)$ and Z an independent fair Bernoulli variable. Conditioning on Z yields


$$
F(m,n)=\mathbb E[(Y-m)_+]+
         \mathbb E[(Y-(m-1))_+]
        =\tfrac12 F(m,n-1)+\tfrac12 F(m-1,n).
$$


Also $F(0,n)=2\mathbb E[X]=n$ and $F(m,0)=0$. Induction on $m+n$ proves equality; expanding the expectation gives the finite sum. ∎

With arbitrary physical permutations, the rearranged minimum for this zero-one state is $(n-m)_+$: at most m of the n occupied cells can be assigned to A. The extra residual forced by diffusive operations is


$$
G(m,n)=R(m,n)-(n-m)_+
       =2\mathbb E[(X-\max\{m,n\})_+].              \tag{5.4}
$$


To verify this, binomial symmetry and $u_+-(-u)_+=u$ give $R(m,n)-R(n,m)=n-m$. If $n\ge m$, subtracting n-m leaves $R(n,m)$; if $m\ge n$, nothing is subtracted. Formula (5.2) then gives (5.4).

**Corollary 5.2 (balanced obstruction in the rectangular family).** At fixed $d=m+n$, fixed cell volume, unit population contrast and unit energy gap, G(m,n) is maximized when m,n are as equal as possible.

*Proof.* The distribution of X is fixed. The positive-part expectation in (5.4) decreases as its threshold increases, and $\max(m,n)$ is minimized by a balanced or nearest-balanced split. ∎

This is a comparison within the specified rectangular family and normalization. It is not a maximization over all possible initial populations or all energy spectra. In particular, dividing separately by the initial occupied mass n changes the objective of such a comparison.

## 6. Balanced cells and the unavoidable square-root error

**Theorem 6.1 (sharp balanced residual).** For $m=n=N\ge1$,


$$
R(N,N)=N c_N,\qquad
 c_N=\frac{\binom{2N}{N}}{4^N}.                      \tag{6.1}
$$


The normalized minimum $c_N$ strictly decreases with N and obeys


$$
\frac1{\sqrt{\pi(N+1/2)}}\lt c_N\lt \frac1{\sqrt{\pi N}},
 \qquad c_N\sqrt{\pi N}\longrightarrow1.             \tag{6.2}
$$


*Proof.* For $N\lt k\le2N$,


$$
(k-N)\binom{2N}{k}
 =N\left[\binom{2N-1}{k-1}-\binom{2N-1}{k}\right].
$$


The sum telescopes, using a binomial coefficient of zero when the lower index exceeds the upper index. It equals $N\binom{2N-1}{N}=(N/2)\binom{2N}{N}$, so (5.2) gives (6.1). The ratio $c_{N+1}/c_N=(2N+1)/(2N+2)$ proves strict decrease.

For completeness, set $I_r=\int_0^{\pi/2}\sin^r\theta\,d\theta$. Integration by parts gives $I_r=(r-1)I_{r-2}/r$ for integer $r\ge2$, with $I_0=\pi/2$ and $I_1=1$. Thus $I_{2N}=(\pi/2)c_N$, $I_{2N+1}=1/((2N+1)c_N)$, and $I_{2N-1}=1/(2N c_N)$. Since $0\lt\sin\theta\lt1$ in the interior,


$$
I_{2N+1}\lt I_{2N}\lt I_{2N-1}.
$$


Substitution gives the two strict bounds in (6.2). Multiplying by $\sqrt{\pi N}$ and squeezing proves the limit. ∎

The exact sequence $c_N$ and its asymptotic behavior are already outputs of the construction in [3]. The new assertion is that no allowed protocol at the same finite N can improve $c_N$. The attaining construction uses $N^2$ full averages; no optimality claim is made for that operation count. For any $\epsilon>0$, if an error at most $\epsilon$ is required, (6.2) implies the necessary condition $N>1/(\pi\epsilon^2)-1/2$, while $N\ge1/(\pi\epsilon^2)$ is sufficient. These are cell-resolution requirements inside the model, not estimates of hardware resources.

Within the classical population-only model at uniform equilibrium, a two-state system with an N-state uniform auxiliary memory has 2N equal-weight joint entries. Starting with zero population in A and population $1/N$ in each B entry, linear scaling gives a smallest remaining B probability $c_N$. After discarding the memory, this is the total variation distance to the perfectly exchanged pure system state. This identification allows arbitrary pair equilibration on the fixed joint space; it excludes an additional independent supply of fresh memory, repeated resetting with external resources, finite-temperature changes in the invariant weights, and coherent unitary trajectories. In particular, the larger quantum operation classes considered in [9] are not covered by this bound. Full averages are permitted idealized operations; a continuous finite-rate implementation may reach them only as a limit.

The following threshold values are obtained by exact integer comparison of the central binomial coefficient with the indicated rational error. Strict decrease proves minimality once the predecessor fails.

| Required residual fraction | Minimum cells per group N | Total cells 2N |
|---|---:|---:|
| 10 percent | 32 | 64 |
| 5 percent | 128 | 256 |
| 2 percent | 796 | 1592 |
| 1 percent | 3183 | 6366 |

## 7. Sensitivity and the full interval of reachable energies

The exact two-level solution also gives useful perturbation bounds and a complete scalar reachability description. These are consequences of Theorem 2.1, not claims that finite extreme-point optimization or concavity of an infimum of linear functions is new.

**Theorem 7.1 (finite certificates and sharp stability constants).** For fixed A,B, there is a finite family of vectors $a_\sigma$ with entries in $[0,1]$ and coordinate sum n such that


$$
V_B(x)=\min_{\sigma} a_\sigma^T x.                  \tag{7.1}
$$


In particular $V_B$ is concave. For any x,y,


$$
|V_B(x)-V_B(y)|\le
 \min\{\|x-y\|_1,\ n\|x-y\|_\infty\}.              \tag{7.2}
$$


If $M(x)=M(y)$, the stronger bound


$$
|V_B(x)-V_B(y)|\le\tfrac12\|x-y\|_1                \tag{7.3}
$$


holds. For every $m,n\ge1$ the constants 1, n and 1/2 in these respective norm bounds are individually sharp, even among nonnegative populations. A greedy optimal protocol at x supplies a vector $a_x$ from this family satisfying the global certificate


$$
V_B(y)\le V_B(x)+a_x^T(y-x)\quad\hbox{for every }y. \tag{7.4}
$$


*Proof.* For each permutation sigma of the physical cells, fix one legal greedy schedule for its binary label word. Track the physical identities through the label exchanges. This specifies a fixed finite sequence of physical pair averages, hence a doubly stochastic matrix $P_\sigma$, even when that permutation does not sort the particular input being considered. Such a sequence is always an allowed protocol: sortedness was needed for its optimality proof, not for the admissibility of a pair average. Set $a_\sigma=P_\sigma^T\mathbf1_B$, where $\mathbf1_B$ is the physical indicator vector. Its entries belong to $[0,1]$ and its sum is n. Theorem 2.1 implies $V_B(x)\le a_\sigma^T x$ for every sigma and x. Choosing a permutation that sorts x gives equality. This proves (7.1), including ties. The minimum is over at most $d!$ vectors; this representation is a certificate, not a recommendation to enumerate them. The minimum of these linear functions is concave, as follows directly by distributing any convex combination inside each linear function and taking the minimum.

Choose a schedule optimal at x. Substituting it in (7.1) for y proves (7.4). Since each coefficient belongs to $[0,1]$ and their sum is n, the absolute value of its action on a difference vector is bounded by either its $\ell^1$ norm or n times its maximum-coordinate norm. Use (7.4) first at x and then at y to obtain (7.2). If the difference has sum zero, subtract 1/2 from every coefficient without changing the action. All resulting coefficients have absolute value at most 1/2, proving (7.3) by the same two-sided argument.

For sharpness, set every B population to zero and every A population to two. This state is already terminal. Increasing one B population by $0\lt\delta\lt1$ keeps the state terminal and changes $V_B$ by $\delta$, achieving the coefficient 1 for the $\ell^1$ bound. Increasing every coordinate by $\delta$ changes $V_B$ by $n\delta$ and the maximum-coordinate norm by $\delta$, achieving the coefficient n. Finally, transfer $\delta$ from one A coordinate to one B coordinate in the first state. Both states remain terminal, their total masses agree, their $\ell^1$ distance is $2\delta$, and the value changes by $\delta$. This achieves 1/2. ∎

**Theorem 7.2 (exact scalar reachable interval).** Let $V_A$ be the same value construction with the roles of A and B interchanged. Then


$$
\{C_B(y):y\in \mathcal{R}(x)\}
   =[V_B(x),\ M(x)-V_A(x)].                         \tag{7.5}
$$


The same scalar interval results from the closure of $\mathcal{R}(x)$. Each of its values is attained by a finite partial-averaging protocol. Consequently the corresponding exact energy interval follows by the affine map c to $e_A M(x)+(e_B-e_A)c$.

*Proof.* By mass conservation and Theorem 2.1 applied separately to B and A, every endpoint obeys $V_B(x)\le C_B(y)\le M(x)-V_A(x)$. The lower endpoint is attained by the B-minimizing greedy protocol. The A-minimizing greedy protocol attains the upper endpoint. During the first protocol, $C_B$ is nonincreasing; during the second it is nondecreasing. Replace each full average along either protocol by its continuous family of partial averages, beginning at the state reached by the previous complete steps. This gives two finite, continuous, piecewise-linear paths of scalar values, from $C_B(x)$ to the respective endpoints. Every point on either path is itself a valid finite-protocol endpoint: execute its completed prefix and then the last partial average. The intermediate value property covers the entire lower and upper subintervals. Their union is (7.5). The already-proved bounds persist on the reachable closure, and the finite reachable set already attains the whole interval. This argument does not assert convexity of the reachable set of full vectors. ∎


## 8. Reproducibility, scope, and remaining questions

The analytic results above hold for every finite dimension. Exact rational diagnostics accompany the paper: confluence for binary words, tie invariance, coefficient order, random rational partial-average inequalities, reduced-word endpoint searches in small dimensions, and independent grid/binomial comparisons. These computations are checks of the implementation and useful tests for counterexamples. They are not the proof of the universal quantifiers or of the infinite-protocol limit.

The assumptions doing substantive work are equal cell volumes, symmetric pair averaging with strength at most one half, a two-valued fixed energy assignment, and availability of every A-B pair. Unequal equilibrium weights change the averaging matrices; three or more energy values change the terminal cost vector and admissible label process. Sparse coupling graphs may remove the attaining schedule. No extension to those settings is asserted. External peer review and a machine-checked proof of the full theorem are not claimed.

The theorem describes an energy bound, not the dynamics that produce a chosen diffusion. It makes no claim about plasma stability, wave generation, collision operators, quantum coherence, actual fusion gain, or device efficiency. The method suggests studying which more general objectives admit an ordered-coefficient potential, but that question is separate from the results proved here.

## References

[1] M. J. Hay, J. Schiff and N. J. Fisch, “Maximal energy extraction under discrete diffusive exchange,” *Physics of Plasmas* **22**, 102108 (2015). DOI: [10.1063/1.4933018](https://doi.org/10.1063/1.4933018). Author manuscript: [arXiv:1508.03499](https://arxiv.org/abs/1508.03499).

[2] M. J. Hay, J. Schiff and N. J. Fisch, “On extreme points of the diffusion polytope,” *Physica A* **473**, 225–236 (2017). DOI: [10.1016/j.physa.2017.01.038](https://doi.org/10.1016/j.physa.2017.01.038).

[3] E. J. Kolmes and N. J. Fisch, “Recovering Gardner restacking with purely diffusive operations,” *Physical Review E* **102**, 063209 (2020). DOI: [10.1103/PhysRevE.102.063209](https://doi.org/10.1103/PhysRevE.102.063209). Author manuscript: [arXiv:2009.03882](https://arxiv.org/abs/2009.03882).

[4] K. Korzekwa and M. Lostaglio, “Optimizing Thermalization,” *Physical Review Letters* **129**, 040602 (2022). DOI: [10.1103/PhysRevLett.129.040602](https://doi.org/10.1103/PhysRevLett.129.040602). Author manuscript: [arXiv:2202.12616](https://arxiv.org/abs/2202.12616).

[5] J. Czartowski, A. de Oliveira Junior and K. Korzekwa, “Thermal Recall: Memory-Assisted Markovian Thermal Processes,” *PRX Quantum* **4**, 040304 (2023). DOI: [10.1103/PRXQuantum.4.040304](https://doi.org/10.1103/PRXQuantum.4.040304). Author manuscript: [arXiv:2303.12840](https://arxiv.org/abs/2303.12840).

[6] Y. Liu and X. Hu, “Cooling and work extraction under memory-assisted Markovian thermal processes,” *Physical Review A* **108**, 032216 (2023). DOI: [10.1103/PhysRevA.108.032216](https://doi.org/10.1103/PhysRevA.108.032216). Author manuscript: [arXiv:2306.06883](https://arxiv.org/abs/2306.06883).

[7] E. J. Kolmes and N. J. Fisch, “Upper and lower bounds on phase-space rearrangements,” *Physics of Plasmas* **31**, 042109 (2024). DOI: [10.1063/5.0202456](https://doi.org/10.1063/5.0202456).

[8] E. J. Kolmes, P. Helander and N. J. Fisch, “Available energy from diffusive and reversible phase space rearrangements,” *Physics of Plasmas* **27**, 062110 (2020). DOI: [10.1063/5.0009760](https://doi.org/10.1063/5.0009760).

[9] J. Son and N. H. Y. Ng, “A hierarchy of thermal processes collapses under catalysis,” *Quantum Science and Technology* **10**, 015011 (2025). DOI: [10.1088/2058-9565/ad7ef5](https://doi.org/10.1088/2058-9565/ad7ef5). Author manuscript: [arXiv:2303.13020](https://arxiv.org/abs/2303.13020).
