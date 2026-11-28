# Quantitative Time Inconsistency: Certified Tree Discrepancies, Optimal-Decision Loss, and Conditional Risk Structure

## Plain-language summary / 通俗摘要

A recursive risk calculation can select a different decision from a static calculation. The algorithms below bound the largest possible discrepancy on a supplied tree and return actual losses witnessing the lower bound. Their guarantee covers every unit-bounded terminal loss, although the reference implementation can be expensive at high precision. A separate exact example measures the resulting loss in optimization. The conditioning results explain which risk families survive Bayesian updating and what appears at rare nodes.

对同一批终端情景，直接计算风险与逐层递推风险可能给出不同决策。本文的算法针对给定的有限树，返回最坏差异的上下界和实际损失见证；误差保证覆盖全部单位区间损失，参考实现则仍可能因高精度而计算昂贵。另一个精确结果衡量更换优化目标造成的损失。条件化部分区分了“对名义条件分布再次应用同一风险”与“更新整个静态概率包络”，并解释哪些结构能保留、稀有节点会趋向何种风险。

## Abstract

Replacing a static risk objective by a recursively evaluated objective changes both risk values and optimal decisions. We study three related quantitative questions while keeping their conditioning operations distinct. First, for every explicit finite rational scenario tree, with arbitrary positive conditional probabilities and heterogeneous CVaR tail parameters, we give fully polynomial additive approximation schemes for both directed uniform discrepancies on unit losses. The schemes return actual loss witnesses and certified error intervals, and their state counts contain no numerical reciprocals of tail parameters or atom probabilities. Deciding whether the forward discrepancy reaches one half is already weakly NP-complete for the same fixed half-tail CVaR on a depth-two tree. The forward discrepancy admits an event reduction, whereas a four-leaf example has exact reverse discrepancy $9/64$ and maximum indicator discrepancy only $1/16$. Second, for a specified nonuniform two-stage CVaR tree we compute the exact worst loss caused by substituting the recursive optimizer for the static optimizer. The same supremum persists for affine one-dimensional convex decision sets with a unique recursive optimizer. Third, we classify all concave distortions whose entire static probability envelope remains comonotone additive after every finite Bayesian conditioning: precisely the truncated-affine family, including maximum as a limiting case. Global comonotone additivity of the canonical rectangular hull on every finite tree holds only for expectation and maximum, with every failure witnessed at depth two on at most four leaves. For a general continuous concave distortion with finite positive endpoint slopes, rare-event conditional envelopes converge uniformly over every finite conditional law and every unit loss to an expectile determined by the slope ratio. Explicit finite-event bounds, a sharp first-order example, and a tree substitution certificate accompany the limit. Complete earlier results on binary-tower rigidity, finite-query limitations, sharp depth envelopes and common-extreme synchronization are retained in the appendices.

## 1. Motivation and the three mathematical objects

A risk-averse planner may evaluate all terminal scenarios together, or aggregate losses successively along a scenario tree. The two objectives need not agree, and a small error at a given decision does not certify the optimizer obtained after substitution. Existing theory establishes coherent probability envelopes, rectangularity, dynamic decompositions and important multiplicative comparisons [S1, S2]. This paper asks for bounded-loss additive certificates, exact optimizer loss in a fixed model, and the local structure induced when a static envelope is made dynamically decomposable.

All new finite-tree results take losses in $[0,1]$. Translation equivariance and positive homogeneity transfer them to any specified finite loss interval by multiplying errors by its length. A tree is supplied explicitly: its nodes, edges, rational conditional probabilities and rational risk parameters are part of the input. The complexity statements are polynomial in this input and $1/\varepsilon$; they make no polynomial claim for a succinct process whose full tree has exponentially many nodes.

A tree consisting only of its terminal root has both risks equal to that one loss, so its two discrepancies are zero. The nontrivial algorithm proofs below therefore take height at least one.

Three operations occur and must not be identified:

| Object | Definition | Role in the paper |
|---|---|---|
| Static risk $F$ | Apply one specified risk to the unconditional terminal law. | Reference objective in Parts I–III. |
| Prescribed recursive risk $N_T$ | Apply the given node risk to each nominal conditional distribution and work backwards. | Approximate objective in Parts I–III; node parameters may be heterogeneous. |
| Rectangular upper hull $R_T$ | At each node use the conditional projection of the entire original static dual envelope, then compose. | Classical construction studied structurally in Part IV. |

In particular, Bayes conditioning every measure in a static envelope is different from applying its original distortion to the nominal conditional law. The classification and limit in Part IV concern the former. Their regret bound compares a substituted rectangular hull with the exact rectangular hull, not with the original static objective.

## 2. Main results and what their certificates mean

For the static CVaR $F=C_{\eta_0}$, the specified nested CVaR functional $N_T$, and $n$ leaves, put

\[
 U(T)=\max_{x\in[0,1]^n}(N_T(x)-F(x)),\qquad
 V(T)=\max_{x\in[0,1]^n}(F(x)-N_T(x)).
\]

**Fixed-tree certification theorem.** For every explicit finite tree with positive rational probabilities and rational CVaR tail parameters, and every rational $0<\varepsilon<1$, the algorithms in Parts I and II return rational witnesses $x^+,x^-$, whose exactly reevaluated discrepancies $u,v$ satisfy

\[
0\le u\le U(T)\le u+\varepsilon,
\qquad 0\le v\le V(T)\le v+\varepsilon.
\]

Both algorithms have arithmetic and bit complexity polynomial in the explicit input and $1/\varepsilon$. The root loss range is one, and the conclusion is additive accuracy. For the full uniform distance $D(T)=\max\{U(T),V(T)\}$, a certified interval is

\[
\max\{u,v\}\le D(T)\le\min\{1,\max\{u,v\}+\varepsilon\}.
\]

For a feasible decision set with unit-bounded losses, any exact minimizer of $N_T$ has static regret at most $U(T)+V(T)\le u+v+2\varepsilon$, capped by one. A solver tolerance adds to this bound. This last implication is the usual objective-perturbation argument; the contribution lies in computing its two inputs with certified uniform accuracy on the original rational model. The precise polynomial counts and proofs appear in Parts I and II.

The positive-direction proof uses an event reduction and two resource counts: rounded nominal event mass and local dual mass. The reverse-direction proof cannot use an event reduction. It tracks rounded static dual mass and an upper bound on nested risk; a CVaR epigraph threshold supplies a second bounded integer resource at each internal node. Both constructions retain actual feasible witnesses, so their final lower bounds do not rely on an abstract grid optimum being feasible in the original model.

**Exact decision-loss theorem.** Fix $0<\eta\le1/2$ and a two-stage tree with root probabilities $(\eta,1-\eta)$, arbitrary finite positive conditional law $p$ in the first branch, and a deterministic second branch. Use the same $C_\eta$ at every node and statically. With

\[
b=\max_{S:p(S)\le\eta}p(S),\qquad
c=\min_{S:p(S)\ge\eta}p(S),
\]

the exact worst static regret of a recursive optimizer over all finite menus is

\[
\mathcal R=\max\{b(1-b)/\eta,1-c\}.
\]

The same supremum holds over affine one-dimensional compact convex menus with unique recursive optimizers. This conclusion retains the ordering constraint between two decisions; it is not obtained by simply adding the two directional discrepancies. Part III proves the formula, supplies witnesses, and transfers classical subset-sum approximation to relative regret certificates.

**Conditional-structure theorems.** A concave distortion has comonotone-additive Bayes conditional envelope risks on every finite positive space and every nonempty event if and only if it is truncated affine on positive probabilities, or is maximum. Four atoms already detect every failure of this universal property. The sufficiency and the transformed parameters belong to the established vertical-barrier-model literature [S8, S9, S14]; Part IV proves necessity across the entire concave-distortion class and includes the full conditional-envelope argument.

For a continuous concave distortion with $M=g'(0+)<\infty$ and $m=g'(1-)>0$, let $R_{g,s,p}$ denote its conditional envelope risk on a nominal event of mass $s$, with conditional law $p$. Then, uniformly over all finite $p$ and all unit losses,

\[
E_{\kappa_s}\le R_{g,s,p}\le E_{M/m},\qquad
0\le E_{M/m}-R_{g,s,p}\le\delta_s/m\longrightarrow0,
\]

where $\kappa_s=g(s)/(1-g(1-s))$ and

\[
\delta_s=\max\{M-g(s)/s, [1-g(1-s)]/s-m\}.
\]

Expectiles and their density-ratio representations are established [S10, S11]. The statement here describes how a general distortion envelope selects that known family through rare-event conditioning, with a distribution-free finite-$s$ certificate. It covers conditional distributions of unbounded finite dimension and arbitrarily small atom masses. It does not cover an infinite initial slope or a zero terminal slope.

## 3. Relation to the strongest nearby results

Iancu, Petrik and Subramanian [S1] develop finite-tree submodular representations, multiplicative comparison factors, hardness results, CVaR calculations and the minimal rectangular upper hull. Their earlier 2011 version also contains exact two-stage and multistage multiplicative AVaR comparisons. Neither the general themes of fixed-risk comparison nor tree algorithms are new here. The objective, encoding and guarantee must be compared precisely: the algorithms in Parts I and II approximate each additive discrepancy uniformly on unit losses, on arbitrary explicit rational trees of variable depth, without reciprocal tail-parameter state counts. Part III instead computes the flat loss between two decisions subject to their nested ordering. No claim of global priority follows merely from a bounded literature search.

Shapiro [S2] gives a general theory of rectangularity and dynamic decomposition. The author-uploaded full text of Asamov and Ruszczynski [S3, §§7–10] gives optimization-dependent cutting planes, convergence at the iterated policies, and universal mean-semideviation bounds through scenario or policy enumeration. Our certificate instead bounds both discrepancies over the entire unit loss cube for a fixed prescribed CVaR tree, with an explicit polynomial accuracy budget. Kernel approximation and scenario effectiveness also have substantial existing theories [S5, S6]. Elementary error propagation and standard support-function identities used below are tools from this context, not separate new methods.

The closest structural question is [S1, §4.2.3]. Its terminology follows Definition 3: a time-consistent comonotonic risk measure has comonotone one-step node mappings. Part IV identifies the concave distortions satisfying this nodewise property universally over finite models. Part V studies the separately defined, stronger requirement of comonotone additivity of the entire terminal functional, and derives its universal classification as a structural corollary. Neither statement classifies every exceptional fixed tree or requires preservation of an originally fixed one-parameter subfamily. The AVaR conditional construction was already given in [S1, Theorem 10]; older recursive Choquet restrictions are credited in Part V to [S19].

Miranda and Montes [S7] distinguish conditional event capacities from conditional expectations of arbitrary gambles. Pelessoni and Vicig [S8], and subsequent vertical-barrier work [S9, S14], establish the truncated-affine family and its conditioning properties. Montes, Miranda and Destercke [S10] and Delbaen [S11] provide the expectile/constant-odds-ratio structures used here. The event-ratio identity, the generalized Bayes rule, VBM sufficiency, expectile non-comonotonicity, and rectangularization are all attributed prior ingredients.

The source inspection has specific limits. Full text was not obtained for every directly relevant source, including the separately cited 2012 working paper *Static and Dynamic Conditional Value at Risk* and the papers identified in the reference access notes below. A missing result in an abstract is not evidence that it is absent from the paper. The reference notes state the portions actually inspected; proofs here do not assume any unavailable statement.

## 4. Reading guide and retained scope

Parts I–II give the two directional algorithms, including the failure of reverse event reduction and its exact rational certificate. Part III develops optimizer loss from common-level value profiles. Part IV uses finite-envelope conditioning to prove the closure classification and rare-event law. Part V derives the separate global-hull corollary and explicit small-tree witnesses. Appendix A retains the complete binary-tower rigidity and query results; Appendix B retains the complete sharp propagation and stage-alignment results. Their respective reference labels and equation numbers are local to those appendices. The new parts likewise use local equation numbering; references to an equation always include its part.

The finite-tree approximation schemes do not replace the earlier uniform results over all trees and all coherent risks. Conversely, the sharp class envelope in Appendix B is not the exact discrepancy of each fixed risk on each fixed tree. The distinction is essential. No result here determines the optimal inverse constant in the original binary-rigidity estimate, treats arbitrary unbounded losses, establishes a finite algorithm for every coherent risk oracle, or claims empirical performance in an application.



# Part I. Event reduction, complexity and the forward certificate

## 1. Precise scope

Let $T$ be an explicitly given finite rooted tree, with positive rational conditional probabilities $p_{vi}$ summing to one at each interior node $v$. Its $n$ terminal leaves have nominal probabilities $P_\ell$. The height $H$ is the maximum number of interior nodes along a root-to-leaf path. At an interior node $v$, use upper-tail CVaR with tail mass $\eta_v\in(0,1]$, possibly varying among nodes. These parameters are rational and binary encoded. For terminal losses $x\in[0,1]^n$, let $N_T(x)$ be the bottom-up evaluation. Let $F(x)=C_{\eta_0}(x;P)$, where $\eta_0\in(0,1]$ is a separately specified rational static tail mass. The homogeneous case is $\eta_v=\eta_0$ for all $v$.

The principal quantity is

$$
U(T)=\max_{0\le x\le1}\bigl[N_T(x)-F(x)\bigr].
$$

All arithmetic claims refer to the size of the explicit tree and the binary input, not the number of states in a succinct Markov representation. The approximation is additive on unit-range losses. It is not a relative-error FPTAS.

### Result A: event witnesses

For any static concave distortion $g$ and any coherent terminal risk $N$, including any finite coherent nesting,

$$
\max_{0\le x\le1}\bigl[N(x)-\rho_g(x)\bigr]
=\max_{A\subseteq\mathrm{leaves}}\bigl[N(\mathbf{1}_A)-g(P(A))\bigr].
\tag{1}
$$

### Result B: exact hardness already for fixed half-tail CVaR

Consider the depth-two tree with root branch probabilities $(1/2,1/2)$, conditional leaf probabilities $p_1,\ldots,p_m$ on its first branch, and a deterministic second branch. Use $C_{1/2}$ at every node and statically. Then

$$
U(T)=\max_{S\subseteq\{1,\ldots,m\}}\min\{p(S),1-p(S)\}.
\tag{2}
$$

Consequently, deciding $U(T)\ge1/2$ is NP-complete by a PARTITION reduction. The reduction establishes weak NP-hardness; it does not prove strong NP-hardness. Exact computation would solve PARTITION even though risk preference and depth are fixed.

### Result C: fully polynomial additive approximation on arbitrary trees

For every rational $0<\epsilon<1$, an algorithm returns an explicit terminal event $A$ and its exactly reevaluated discrepancy $u$, or the empty event with $u=0$, such that

$$
0\le u\le U(T)\le u+\epsilon.
\tag{3}
$$

Its arithmetic count is

$$
\begin{aligned}
&O\!\left(\sum_{v\text{ interior}}b_v(K+1)^2(L_v+1)^2\right),\\
&K=\left\lfloor\frac{2n}{\epsilon}\right\rfloor,
\qquad L_v=\left\lceil\frac{2Hb_v}{\epsilon}\right\rceil,
\end{aligned}
\tag{4}
$$

up to ordinary initialization, witness storage, and sorting for exact reevaluation. Here $b_v$ is the number of children. Thus the bit running time is polynomial in the explicit rational input and $1/\epsilon$. In particular, no lower bound is required on edge probabilities, leaf probabilities, $\eta_0$, or any $\eta_v$, and no numerical factor $1/\eta_0$ or $1/\eta_v$ occurs in the state count. Unbalanced trees, deterministic nodes, and heterogeneous tail parameters are allowed.

The known coherent support-function/total-variation-distance identity is not claimed as a new result. Nor are risk-envelope rectangularization, polymatroid representation, CVaR's capped-density dual, or the layer-cake principle claimed as new tools. The concrete candidate contribution is their algorithmic combination with two distinct quantizations, together with the fixed-risk exact-hardness boundary.

## 2. Proof of event sufficiency

Order the distinct positive values of $x$ as $0< t_1<\cdots< t_r\le1$, put $t_0=0$, and let $A_j=\{\ell:x_\ell\ge t_j\}$. Then

$$
x=\sum_j(t_j-t_{j-1})\mathbf{1}_{A_j}.
$$

The coefficients sum to $\max_\ell x_\ell\le1$. Coherence of $N$ gives

$$
N(x)\le\sum_j(t_j-t_{j-1})N(\mathbf{1}_{A_j}),
$$

whereas the defining Choquet/layer-cake formula for $\rho_g$ gives equality for the corresponding static sum. Subtracting bounds the discrepancy by the largest event discrepancy, since this largest discrepancy is nonnegative: the empty and full events both give zero. Indicators supply the reverse inequality. This proof applies to concave distortions that are discontinuous at zero as well.

Nesting is coherent: monotonicity, cash equivariance, and positive homogeneity pass by induction; subadditivity follows by first using subadditivity in every child and then monotonicity and subadditivity at the parent. Thus (1) applies.

For CVaR, $g(p)=\min\{p/\eta_0,1\}$. An event with $P(A)\ge\eta_0$ has discrepancy at most zero. If $U(T)>0$, there is therefore an optimal event with $P(A)<\eta_0$. This strict localization of the relevant event mass is essential: a naive uniform probability grid on $[0,1]$ would introduce the unnecessary state count $1/(\eta_0\epsilon)$.

## 3. Fixed-risk depth-two formula and hardness

Let $S$ be the chosen terminal event on the first root branch, let $s=p(S)$, and let $z\in\{0,1\}$ be its value on the deterministic second root branch. The conditional risk on the first branch is $\min\{2s,1\}$. Half-tail CVaR on the fair root is a maximum, so

$$
N_T(\mathbf{1}_A)=\max\{\min\{2s,1\},z\}.
$$

If $z=1$, both nested and static values are one. If $z=0$, the terminal success probability is $s/2$, hence $F(\mathbf{1}_A)=s$. Its discrepancy is $\min\{2s,1\}-s$, exactly the right-hand side of (2). Event sufficiency establishes (2) for all $[0,1]$-valued losses.

For positive integer PARTITION input $a_1,\ldots,a_m$, set $p_i=a_i/\sum_j a_j$. The encoding size is polynomial. Formula (2) is at most $1/2$, with equality exactly when some subset sums to half the total. A subset is a polynomial-size witness, and all values can be evaluated rationally in polynomial time, proving NP membership and NP-hardness of this exact threshold problem. An ordinary subset-sum dynamic program in the integer total also gives a pseudo-polynomial exact algorithm for this restricted family. None of these statements is an inference from a finite numerical search.

## 4. The two quantizations

Set

$$
\delta=\frac{\eta_0\epsilon}{2n},
\qquad w_\ell=\left\lfloor\frac{P_\ell}{\delta}\right\rfloor,
\qquad K=\left\lfloor\frac{\eta_0}{\delta}\right\rfloor
=\left\lfloor\frac{2n}{\epsilon}\right\rfloor.
$$

Each event $A$ has integer mass $k(A)=\sum_{\ell\in A}w_\ell$. Any event with $P(A)\le\eta_0$ has $k(A)\le K$. Leaves with $w_\ell>K$ can never occur in such a represented event; their unselected state remains available. Zero integer weights are permitted.

The crucial rounding bound is that, if $k(A)=k(B)$, then

$$
|P(A)-P(B)|< n\delta.
\tag{5}
$$

Indeed, $P(A)=\delta k(A)+r_A$ and $P(B)=\delta k(B)+r_B$, with both remainders in $[0,n\delta)$. There is no factor two in (5).

At each node, keep one actual event $B_v(k)$ in its terminal subtree and a conservative value $W_v(k)$. Only attainable $k\le K$ are stored. The invariant is

$$
0\le W_v(k)\le N_v(\mathbf{1}_{B_v(k)}),
\tag{6}
$$

$$
\begin{aligned}
W_v(k)&\ge N_v(\mathbf{1}_A)-\frac{h(v)\epsilon}{2H}\\
&\text{for every subtree event }A\text{ with }k(A)=k,
\end{aligned}
\tag{7}
$$

where $h(v)$ is the subtree height. The events compared in (7) have identical rounded global mass, not identical conditional probability.

At a terminal leaf, the two possibilities are the empty event, with $(k,\text{value})=(0,0)$, and the selected leaf, with $(k,\text{value})=(w_\ell,1)$, if $w_\ell\le K$. For each integer state, keep a maximizing possibility. In particular, a zero-weight selected leaf displaces the empty event in state zero. This does not invalidate either invariant. The empty global event is always retained separately as the discrepancy-zero candidate.

## 5. Node recursion by a two-resource dynamic program

For a node $v$ with children $i=1,\ldots,b$, write $\eta=\eta_v$, $p_i=p_{vi}$, and

$$
L=L_v=\left\lceil\frac{2Hb}{\epsilon}\right\rceil,
\qquad c_i=\min\!\left\{L,\left\lfloor\frac{Lp_i}{\eta}\right\rfloor\right\}.
$$

The CVaR dual formula on nonnegative child values $z$ is

$$
C_\eta(z;p)=\max\!\left\{
\sum_i q_i z_i:
0\le q_i\le\frac{p_i}{\eta},\quad\sum_i q_i=1
\right\}.
$$

The equality constraint may equivalently be replaced by $\sum_i q_i\le1$: every such subprobability can be extended to a full probability under the caps, since $\sum_i p_i/\eta=1/\eta\ge1$ and $z_i\ge0$.

For each state $k$, define

$$
W_v(k)=\max\sum_i\frac{j_i}{L}W_i(k_i),
\tag{8}
$$

over attainable child states $k_i$ and integers $0\le j_i\le c_i$, subject to $\sum_i j_i\le L$ and $\sum_i k_i=k$. Keep the union of the maximizing child witness events. Compute (8) by processing children sequentially with two resource coordinates: used integer leaf mass and used integer dual mass. This is a finite ordinary knapsack convolution; its profit for child $i$'s choice $(k_i,j_i)$ is $j_iW_i(k_i)/L$. It does not enumerate the exponentially many extreme points of the local CVaR envelope or the terminal rectangular envelope.

### Soundness

Every chosen vector $j/L$ respects all caps and has total mass at most one. By child soundness and nonnegative coefficients,

$$
\begin{aligned}
\sum_i\frac{j_i}{L}W_i(k_i)
&\le\sum_i\frac{j_i}{L}N_i(\mathbf{1}_{B_i(k_i)})\\
&\le C_\eta\!\left(\bigl(N_i(\mathbf{1}_{B_i(k_i)})\bigr)_i;p\right).
\end{aligned}
$$

The last expression is the true nested value of the union witness. Thus (6) holds at $v$.

### Uniform lower approximation

Fix any event $A$ in the subtree. Let $A_i$ be its restrictions, $k_i=k(A_i)$, and $z_i=N_i(\mathbf{1}_{A_i})$. Let $q$ be an exact maximizing CVaR dual vector for $z$. Put $j_i=\lfloor Lq_i\rfloor$. Then $j_i\le c_i$, $\sum_i j_i\le L$, and

$$
\sum_i\left(q_i-\frac{j_i}{L}\right)z_i
\le\frac{b}{L}\le\frac{\epsilon}{2H}.
\tag{9}
$$

Let $e=\max_i h(i)\epsilon/(2H)$. By the child invariant,

$$
W_i(k_i)\ge z_i-e.
$$

Since $\sum_i j_i/L\le1$, this choice in (8) yields

$$
\begin{aligned}
W_v(k)&\ge\sum_i\frac{j_i}{L}W_i(k_i)\\
&\ge\sum_i q_i z_i-\frac{b}{L}-e\\
&\ge N_v(\mathbf{1}_A)-\frac{h(v)\epsilon}{2H}.
\end{aligned}
$$

This proves (7). The proof uses no stability of conditional probabilities under perturbation. Actual probabilities are never perturbed; only the two resource bookkeeping coordinates are discretized. This is why arbitrarily rare branches do not create hidden inverse-probability constants.

## 6. Root selection and certified interval

Compute the true nominal mass and exactly reevaluate the nested CVaR value of each stored root event $B_o(k)$. Select the largest true discrepancy, also including the empty event. Its value $u$ is feasible and hence $0\le u\le U(T)$.

If $U(T)>0$, choose an optimal event $A$ with $P(A)<\eta_0$ and set $k=k(A)\le K$. From (6)–(7), the representative $B=B_o(k)$ satisfies

$$
N_T(\mathbf{1}_B)\ge W_o(k)\ge N_T(\mathbf{1}_A)-\frac{\epsilon}{2}.
$$

CVaR's Bernoulli distortion is $1/\eta_0$-Lipschitz, so (5) gives

$$
|F(\mathbf{1}_B)-F(\mathbf{1}_A)|
<\frac{n\delta}{\eta_0}=\frac{\epsilon}{2}.
$$

Consequently, the discrepancy of $B$ is at least $U(T)-\epsilon$, proving (3). If $U(T)=0$, the empty event yields the result directly. Thus $[u,\min\{1,u+\epsilon\}]$ is a rigorously certified interval for the exact one-sided discrepancy.

The conservative $W_o(k)$ can replace exact nested reevaluation when a lower certificate alone is wanted; reevaluation improves the returned witness without weakening the proof. Exact reevaluation is polynomial: sort child risk values at each node and fill the upper $\eta$ tail, taking fractional mass at ties.

## 7. Complexity and bit size

For each processed child, there are at most $(K+1)(L+1)$ prior states and the same number of possible choices, giving $O((K+1)^2(L+1)^2)$ elementary updates. Summing over nodes gives (4). Storing all node value tables and witness pointers is polynomial. One may use sparse states to reduce practical cost without changing the proof.

All capped integers $c_i$ can be computed by exact rational arithmetic. Very small $\eta_v$ may make $p_i/\eta_v$ large, but $c_i$ is capped at $L$; very small $\eta_0$ may make some $w_\ell$ large, but values larger than $K$ are discarded. Their comparison can be performed without expanding a unary integer. The state counts depend on $n$, $H$, $b_v$, and $\epsilon$, not these numerical ratios.

The $W$ values are built from integers $j$ divided by $L_v$ along a finite tree. A common denominator dividing the product of the node $L_v$'s in a subtree suffices. The product has logarithm $\sum_v\log L_v$, polynomial in input size and $\log(1/\epsilon)$. Leaf probabilities computed by path products have polynomial bit length as well. Exact objective reevaluation uses only rational additions, products, comparisons, and divisions involving the given rational input. Therefore the arithmetic-count statement strengthens to polynomial bit complexity.

## 8. Extension of the static side to finite spectral risks

Suppose the nested nodes remain CVaR but the static risk has distortion

$$
\begin{aligned}
g(p)&=a_0\mathbf{1}_{\{p>0\}}+\sum_{r=1}^m a_r\min\!\left\{\frac{p}{\eta_r},1\right\},\\
a_r&\ge0,\qquad\sum_{r=0}^m a_r=1,\qquad0<\eta_r\le1,
\end{aligned}
$$

with rational input. Equal breakpoints may be merged. Pure maximum, $a_0=1$, has upward discrepancy zero. Otherwise, sort the positive breakpoints $0<\tau_1<\cdots<\tau_s\le1$. Between consecutive breakpoints, the positive-domain distortion slope is $c_j=\sum_{\eta_r\ge\tau_j}a_r/\eta_r$. Zero-weight or zero-slope segments can be omitted. The key bound is

$$
c_j\tau_j\le\sum_{\eta_r\ge\tau_j}a_r\le1.
\tag{10}
$$

For each segment, run the same algorithm with

$$
\delta_j=\frac{\epsilon}{2nc_j},
\qquad K_j=\left\lfloor\frac{\tau_j}{\delta_j}\right\rfloor
\le\left\lfloor\frac{2n}{\epsilon}\right\rfloor,
$$

leaving the local dual-mass grids unchanged. Its root candidates are reevaluated under the full static $g$, and the best over all runs and the empty event is returned.

To prove correctness, take an optimal positive-mass event with probability $s$ in the segment ending at $\tau_j$; if $g(s)=1$, its positive discrepancy is impossible. It is represented in the $j$th run. If its selected representative has mass $t\le s$, the static cost does not increase. If $t>s$, concavity on the positive domain gives

$$
g(t)-g(s)\le c_j(t-s)< c_jn\delta_j=\frac{\epsilon}{2}.
$$

This remains true when $t$ crosses a later breakpoint, where slopes only decrease. The possible jump at zero is harmless because $s>0$. The same nested-value loss bound completes the proof. The number of runs is at most $m$, so the scheme is polynomial also in the number of static spectral components. There is still no numerical reciprocal-tail dependence.

This extension does not claim arbitrary spectral risk at every nested node. A mixture at a node requires shared event choices across its components; replacing it by one CVaR or exchanging maximization with summation would be incorrect.

## 9. Directional asymmetry: a three-level reverse witness

Use the same $C_{1/3}$ statically and at every node of a depth-two binary tree. At all three interior nodes, the left-child probability is $1/4$. The terminal probability vector is $(1,3,3,9)/16$. For $x=(3/4,3/4,1,0)$, the two child risks both equal $3/4$, and therefore $N_T(x)=3/4$. The static upper third first includes the mass $3/16$ at loss one, then mass $7/48$ at loss $3/4$, giving

$$
\begin{aligned}
F(x)&=3\left[\frac{3}{16}+\frac{7}{48}\frac{3}{4}\right]=\frac{57}{64},\\
F(x)-N_T(x)&=\frac{9}{64}.
\end{aligned}
\tag{11}
$$

For the sixteen indicators, direct rational evaluation gives maximum reverse discrepancy $1/16$. This finite statement is exactly enumerable; the supplemental `check_algorithm_result.json` lists all sixteen values. Thus indicator reduction is false in the reverse direction. The full reverse maximum is exactly $9/64$, as the following finite rational certificate proves.

The rectangular envelope is the convex hull of these six attainable probability vectors; the labels $r_0,\ldots,r_5$ are used in the table below:

$$
\begin{aligned}
r_0&=(0,0,0,1),
&r_1&=(0,0,3/4,1/4),\\
r_2&=(0,3/4,0,1/4),
&r_3&=(0,3/4,3/16,1/16),\\
r_4&=(9/16,3/16,0,1/4),
&r_5&=(9/16,3/16,3/16,1/16).
\end{aligned}
$$

Indeed, each binary conditional CVaR envelope has first coordinate in $[0,3/4]$. Choosing endpoint values at every node gives these six distinct product vectors; multilinearity, or backward induction, shows that their convex hull is the full terminal envelope. The static envelope has coordinate caps $(3,9,9,27)/16$ and total mass one. Filling those caps in every ordering gives exactly the ten vertices $q$ listed in the next table. For each vertex, the displayed convex combination $r$ has total variation distance at most $9/64$.

| $16q$ | Chosen $r$ in the rectangular envelope | $\operatorname{TV}(q,r)$ |
|---|---|---|
| $(0,0,0,16)$ | $r_0$ | $0$ |
| $(0,0,9,7)$ | $(r_0+3r_1)/4$ | $0$ |
| $(0,7,9,0)$ | $(5r_1+7r_3)/12$ | $9/64$ |
| $(0,9,0,7)$ | $(r_0+3r_2)/4$ | $0$ |
| $(0,9,7,0)$ | $(r_1+3r_3)/4$ | $7/64$ |
| $(3,0,0,13)$ | $(3r_0+r_4)/4$ | $3/64$ |
| $(3,0,9,4)$ | $(r_0+11r_1+4r_5)/16$ | $3/64$ |
| $(3,4,9,0)$ | $(5r_1+3r_3+4r_5)/12$ | $9/64$ |
| $(3,9,0,4)$ | $(2r_2+r_4)/3$ | $0$ |
| $(3,9,4,0)$ | $(2r_3+r_5)/3$ | $1/16$ |

For every unit-range loss $x$ and each table row,

$$
q\cdot x\le r\cdot x+\operatorname{TV}(q,r)\le N_T(x)+\frac{9}{64}.
$$

Taking convex combinations covers the whole static envelope, hence its support function satisfies $F(x)\le N_T(x)+9/64$. The witness in (11) gives equality. All ten convex combination and total-variation identities were checked with exact `Fraction` arithmetic; the certificate is in `reverse_exact_certificate.json`. The resulting upper proof is rational and does not rely on floating-point optimality claims.

## 10. Source comparison and limitations

Iancu, Petrik, and Subramanian, *Mathematics of Operations Research* **40**(3), 655–682 (2015), DOI [10.1287/moor.2014.0689](https://doi.org/10.1287/moor.2014.0689), is the directly comparable reference. The [manuscript](https://marek.petrik.us/pub/Iancu2014.pdf) was consulted on 2026-11-27. Proposition 8 supplies the multistage probability-envelope and polymatroid representation. Theorem 5 gives multiplicative approximation-factor characterizations; Theorem 9 discusses CVaR algorithms and formulas in the stated models. Those results are credited and are not relabeled as new. The contribution here concerns normalized additive error, a fixed-risk depth-two exact-hardness instance, and an explicit additive approximation scheme for all explicit rational trees with parameter-independent state counts. A bounded search found no identical algorithm, but this is not a global novelty certificate.

The scheme in this part certifies the upward difference $N-F$. It does not solve the reverse $F-N$ problem on general trees, does not provide a relative approximation when the true discrepancy is arbitrarily small, and does not make a general fixed-policy optimization regret equal to $U(T)$.

# Part II. The reverse certificate

Reverse witnesses generally require more than two loss values, so a separate construction complements the forward event algorithm.

## R1. Model and result

Let T be an explicit finite rooted tree with n leaves and height H>=1, where height counts interior nodes. All conditional edge probabilities and all node CVaR tail masses eta_v in (0,1] are positive binary-encoded rationals. Let P_l be the product probability at leaf l. At every node apply the specified CVaR to its children's values, giving N_T(x). The static comparison is F(x)=C_eta0(x;P), with a positive rational eta0<=1. Define

\[
 V(T)=\max_{x\in[0,1]^n}\{F(x)-N_T(x)\}.
\]

**Theorem R1.** Given a rational 0< epsilon<1, there is an algorithm returning a rational loss vector x and an exactly reevaluated number v=F(x)-N_T(x), or the zero vector with v=0, such that

\[
 0\le v\le V(T)\le v+\epsilon.
\]

With

\[
 M=\lceil8H/\epsilon\rceil,\qquad L=\lceil4n/\epsilon\rceil,
\]

the arithmetic count is O(sum_v b_v^2 (L+1)^2 (M+1)^3), where b_v is the number of children. The bit complexity is polynomial in the entire explicit rational input and 1/epsilon. The state counts contain no numerical reciprocal of eta0, eta_v, edge probabilities, or leaf probabilities. Together with the forward algorithm this yields certified additive intervals for both directions and for the full uniform distance max{U(T),V(T)} on every fixed tree.

The statement is an additive approximation scheme on losses of range one; it does not claim a relative approximation to arbitrarily small discrepancies, an exact polynomial algorithm, or polynomial complexity for a succinct Markov encoding with exponentially many paths.

## R2. Two finite approximations at the terminal leaves

The nested functional is normalized, monotone, translation equivariant and therefore 1-Lipschitz in the sup norm. These properties also hold for F. For an optimizer x*, replace each coordinate by floor(M x*_l)/M, obtaining y. Since 0<=x*-y<1/M,

\[
 F(y)-N_T(y)\ge F(x^*)-N_T(x^*)-1/M.\tag{R1}
\]

The bound needs only one Lipschitz loss: N_T(y)<=N_T(x*).

Choose a maximizing static CVaR dual vector r for y, so r_l>=0, sum_l r_l=1 and r_l<=P_l/eta0. Set j_l=floor(L r_l). Then

\[
 \sum_l j_l\le L,\quad
 j_l\le\min\{L,\lfloor LP_l/\eta_0\rfloor\},\quad
 \sum_l(j_l/L)y_l\ge F(y)-n/L.\tag{R2}
\]

Conversely, every nonnegative vector j/L satisfying these caps and total mass at most one can be extended to a full static CVaR dual probability: the total capacities sum to 1/eta0>=1. Since terminal losses are nonnegative, its linear objective is a lower bound on F. Quantizing this static dual mass, rather than nominal leaf probability, is the important reverse-direction choice.

## R3. The dynamic-programming table

At node v store a table D_v(j,k), indexed by integers 0<=j<=L and 0<=k<=M. Each finite entry has an actual loss vector on the subtree, actual integer terminal dual masses whose sum is j, and profit

\[
 D_v(j,k)=\sum_{l\text{ below }v}(j_l/L)x_l.
\]

The stored vector's true nested risk is at most k/M. Among candidates with the same two states retain one with maximum profit, together with its reconstruction pointers.

The completeness invariant is as follows. For every choice of grid losses x_l in {0,1/M,...,1} and admissible terminal integer masses j_l in the subtree with sum j<=L, there is a stored state (j,k) such that

\[
 D_v(j,k)\ge\sum_l(j_l/L)x_l,\qquad
 k/M\le N_v(x)+2h(v)/M,\tag{R3}
\]

where h(v) is the subtree height. The stored witness need not be the original x; its risk is bounded by the same state and its profit is at least as large.

At a leaf l, enumerate j from zero to min{L,floor(LP_l/eta0)} and k=0,...,M. The corresponding witness is x_l=k/M, and its profit is jk/(LM). The invariant holds with h=0.

## R4. Internal transitions: CVaR epigraph costs

Suppose node v has children i=1,...,b, conditional probabilities p_i and tail mass eta=eta_v. For each integer threshold t=0,...,M, set z=t/M. If child i uses state (j_i,k_i), define its nonnegative integer cost

\[
 h_i=\left\lceil Mb\,\frac{p_i}{\eta}
                  (k_i/M-t/M)_+\right\rceil.
\]

Process the children by an ordinary two-resource knapsack convolution, tracking total static dual integer mass j=sum j_i<=L and total cost h=sum h_i<=B, where B=b(M+1). The objective is the sum of child profits. For every reached state define

\[
 k=\min\{M,\ t+\lceil h/b\rceil\}.\tag{R4}
\]

Offer this candidate to D_v(j,k). Repeat over all thresholds. Options with h_i>B, or cumulative cost above B, can be discarded. All costs are nonnegative, so a prefix of a retained complete combination never exceeds its final cost.

### Soundness

The CVaR epigraph formula gives, for the stored child risks z_i<=k_i/M,

\[
 N_v(x)\le z+\eta^{-1}\sum_i p_i(k_i/M-z)_+
       \le t/M+h/(Mb)\le [t+\lceil h/b\rceil]/M.
\]

If this last quantity exceeds one, clipping it to one remains valid because all terminal losses are in [0,1]. Thus every stored state is a sound risk upper bound. Profit is exactly additive across disjoint children. Replacing a witness by another of higher profit at the same state therefore preserves soundness.

### Completeness and error accumulation

Fix an arbitrary target combination of grid losses and admissible leaf masses. Apply the child invariant, obtaining states with profits at least the target profits and upper values u_i=k_i/M<=N_i(x)+e, where e=2 max_i h(i)/M. Some u_i may be below the target's actual child value because that state represents a different witness; the inequality in this direction is sufficient.

By monotonicity and sup-norm Lipschitz continuity,

\[
 C_\eta(u;p)\le C_\eta((N_i(x))_i;p)+e.
\]

A minimizing CVaR threshold for a finite law may be chosen equal to one of its values, hence to t/M for some t in {0,...,M}. For that threshold,

\[
 \sum_i (p_i/\eta)(u_i-t/M)_+
   =C_\eta(u;p)-t/M\le1.
\]

Consequently sum h_i<=Mb+b=B. This particular transition is not discarded. The first upward rounding contributes at most 1/M to the risk estimate, and the second rounding in (R4) contributes at most another 1/M. Before clipping, its upper state is at most C_eta(u;p)+2/M. Clipping can only improve that upper estimate. Its profit is at least the target profit. Therefore (R3) holds at v, since h(v)=1+max_i h(i).

This proof explains why B is b(M+1), not Mb. Dropping the final b states would incorrectly remove a near-one CVaR optimum after upward cost rounding.

## R5. Root certificate

For each stored root state evaluate the lower score D_o(j,k)-k/M. Include the zero vector as a score-zero candidate, and select a maximum. Reconstruct its real grid loss vector x and reevaluate F(x) and N_T(x) exactly. The dual subprobability argument and soundness ensure

\[
 F(x)-N_T(x)\ge D_o(j,k)-k/M.
\]

For the rounded optimizer and rounded dual from (R1)--(R2), the completeness invariant supplies a root score at least

\[
 V(T)-1/M-n/L-2H/M.
\]

The chosen constants give

\[
 1/M+n/L+2H/M\le\epsilon/(8H)+\epsilon/4+\epsilon/4
 \le5\epsilon/8<\epsilon.
\]

Thus exact reevaluation provides a feasible lower certificate v and V(T)<=v+epsilon. No inference that an extremizer is binary has been used.

## R6. Complexity and exact arithmetic

For a fixed node and threshold, the running two-resource table has at most (L+1)(B+1) states, and each child offers at most (L+1)(M+1) choices. Processing b children and M+1 thresholds costs

\[
 O\bigl(b(L+1)^2(B+1)(M+1)^2\bigr)
 =O\bigl(b^2(L+1)^2(M+1)^3\bigr).
\]

Store maximum profits and pointers; actual loss vectors can be reconstructed at the end. Each profit is an integer multiple of 1/(LM), and is between zero and one, so rational comparison has polynomial bit cost. Edge-product probabilities have bit lengths bounded by sums of input bit lengths along paths. Cost ceilings and cap comparisons involve exact input rationals and grid integers, followed by discarding values above B; a large numerical ratio p_i/eta does not cause a large table or unary computation. Exact final CVaR reevaluation sorts child values and fills the tail, with partial probability at a threshold. This proves the claimed bit-complexity bound.

## R7. Relation to the original research gap

The original class-envelope result did not compute the exact fixed-risk/fixed-tree discrepancy. The forward and reverse schemes now give certified additive intervals of arbitrary requested precision for each explicit rational CVaR tree, while the fixed-half-tail two-layer reduction shows why exact polynomial computation cannot generally be expected. The reverse three-level witness also certifies that the forward event reduction cannot be reused in this direction. Extension to arbitrary coherent node envelopes, succinctly encoded processes, or efficient relative error remains outside this theorem.


# Part III. Exact optimizer loss

## 1. Contribution and precise scope

The generic objective-perturbation estimate is `regret <= upward error + downward error`. The result below computes the exact worst regret for a specified nonuniform tree and a fixed CVaR functional. It also shows that this regret is approached by a one-dimensional convex optimization problem having a unique nested-risk minimizer. Thus the conclusion is not an artifact of an adverse tie-breaking rule.

Fix positive probabilities \(p_1,\ldots,p_m\) summing to one, and a tail mass \(0<\eta\le1/2\). Use the same upper-tail CVaR \(C_\eta\) at every node. The root has two children of probabilities \(\eta\) and \(1-\eta\). The first child has terminal conditional probabilities \(p_i\); the second has one deterministic terminal leaf. A loss vector is \((x,z)\in[0,1]^m\times[0,1]\).

Let \(F\) be CVaR of the terminal loss law and \(N\) its recursive evaluation. Define the finite subset-mass set and its two neighbors of the tail threshold by

\[
\mathcal S=\{p(S):S\subseteq[m]\},\qquad
b=\max(\mathcal S\cap[0,\eta]),\quad
c=\min(\mathcal S\cap[\eta,1]).
\tag{1}
\]

Both extrema exist, including the empty and full sets. The exact regret for replacing minimization of \(F\) by minimization of \(N\) is

\[
\boxed{\mathcal R(F,N)=\max\left\{\frac{b(1-b)}{\eta},\,1-c\right\}.}
\tag{2}
\]

Here regret means the supremum over finite nonempty menus of unit-bounded terminal loss vectors, with any nested minimizer allowed. The same supremum is obtained over affine one-dimensional compact convex menus with a unique nested minimizer. At \(\eta=1/2\), complementation gives \(c=1-b\), hence

\[
\boxed{\mathcal R(F,N)=2b(1-b).}
\tag{3}
\]

The formulas are for this specified tree, not for arbitrary trees. They apply to all finite positive conditional laws \(p\), with no equal-probability or positive atom-mass lower bound. The constraint \(\eta\le1/2\) is essential to the stated root simplification.

## 2. Two exact risk formulas

The CVaR probability envelope on the conditional branch is

\[
Q_\eta(p)=\{q\ge0:\ \sum_iq_i=1,\ q_i\le p_i/\eta\},
\qquad C_\eta(x)=\max_{q\in Q_\eta(p)}q\cdot x.
\tag{4}
\]

The root has enough mass at either child to fill a tail of mass \(\eta\), since \(1-\eta\ge\eta\). Consequently

\[
N(x,z)=\max\{C_\eta(x),z\}.
\tag{5}
\]

For the flat risk, every conditional branch observation exceeding \(z\) belongs to the upper tail. Their total unconditional probability is at most \(\eta\). The remaining upper-tail mass can be filled at \(z\), because the deterministic branch has probability at least \(\eta\). Thus

\[
F(x,z)=z+\sum_i p_i(x_i-z)_+
=\sum_i p_i\max\{x_i,z\}.
\tag{6}
\]

For another proof, the terminal envelope consists of \((r_1,\ldots,r_m,1-\sum_i r_i)\) with \(0\le r_i\le p_i\). Its support function is exactly (6). The final coordinate automatically satisfies its CVaR upper cap, since that cap is \((1-\eta)/\eta\ge1\).

## 3. Reducing all menus to a common risk level

For any two continuous risk criteria on the compact loss cube,

\[
\mathcal R(F,N)=\max_{N(u)\le N(v)}\{F(u)-F(v)\}.
\tag{7}
\]

Indeed, a nested minimizer and a flat minimizer in any finite menu form a feasible pair. Conversely, every feasible pair is itself a two-action menu, in which the first action is an allowed nested minimizer.

Set

\[
\alpha(t)=\max_{N(x,z)\le t}F(x,z),\qquad
\beta(t)=\min_{N(x,z)\ge t}F(x,z),\quad 0\le t\le1.
\tag{8}
\]

The extrema exist. Pairing optimizers in (8), and selecting \(t=N(u)\) for the reverse inequality, gives

\[
\mathcal R(F,N)=\max_{0\le t\le1}\{\alpha(t)-\beta(t)\}.
\tag{9}
\]

### Lemma 1: exact upper profile

For every \(t\in[0,1]\),

\[
\alpha(t)=t+\max_{s\in\mathcal S\cap[0,\eta]}
\{\min(s,\eta t)-st\}.
\tag{10}
\]

**Proof.** Under \(N(x,z)\le t\), increasing \(z\) to \(t\) preserves feasibility and cannot decrease (6). Let \(S=\{i:x_i>t\}\) and \(s=p(S)\). If \(s\ge\eta\), the entire top \(\eta\) portion of \(x\) would exceed \(t\), contradicting \(C_\eta(x)\le t\). Thus \(s<\eta\), unless \(S\) is empty. The vector assigning density \(1/\eta\) on \(S\) can be completed to a probability density using the complement, so

\[
\sum_{i\in S}p_i x_i\le \eta C_\eta(x)\le\eta t.
\]

The left side is also at most \(s\). Hence \(F(x,t)-t\le\min(s,\eta t)-st\). For any set of mass \(0< s\le\eta\), choose \(x=a\mathbf1_S\), with \(a=\min\{1,\eta t/s\}\), and \(z=t\). Then \(a\ge t\), \(C_\eta(x)\le t\), and equality holds. The empty set gives zero. This proves (10). \(\square\)

### Lemma 2: lower profile and its tail shape

For every \(t\),

\[
\beta(t)=\min\{p\cdot y:C_\eta(y)\ge t,\ 0\le y\le1\}.
\tag{11}
\]

It satisfies

\[
\beta(t)=\eta t\quad(0\le t\le b/\eta),\qquad
\beta(1)=c.
\tag{12}
\]

If \(b<\eta\), the function \(\beta\) is concave on \([b/\eta,1]\).

**Proof.** A loss with \(z\ge t\) has flat risk at least \(t\). If instead \(C_\eta(x)\ge t\), setting \(z=0\) yields flat risk \(p\cdot x\). The latter infimum is at most \(t\), by taking the constant vector \(x=t\), proving (11).

The cap in (4) gives \(C_\eta(y)\le(p\cdot y)/\eta\), so \(\beta(t)\ge\eta t\). For \(t\le b/\eta\), a set \(S\) of mass \(b>0\) and \(y=(\eta t/b)\mathbf1_S\) attain equality. If \(b=0\), this assertion concerns only \(t=0\).

The equality \(C_\eta(y)=1\) requires that the set \(\{i:y_i=1\}\) have mass at least \(\eta\): otherwise every admissible density has positive mass on a coordinate below one. The converse also holds. Minimizing \(p\cdot y\) therefore gives exactly \(c\).

It remains to prove concavity. The vertices of the capped simplex (4) have every coordinate at a bound, except possibly one coordinate. When \(b<\eta\), no subset has mass exactly \(\eta\). Every vertex is therefore represented by a full-cap set \(S\), of mass \(s<\eta\), and one residual coordinate \(j\notin S\), with

\[
q_i=p_i/\eta\ (i\in S),\quad
q_j=1-s/\eta,\quad q_k=0\text{ otherwise},\quad
p_j\ge\eta-s.
\tag{13}
\]

For this fixed \(q\), minimizing \(p\cdot y\) subject to \(q\cdot y\ge t\) is fractional knapsack. Coordinates in \(S\) have cost-to-mass ratio \(\eta\), and the residual coordinate has ratio \(\eta p_j/(\eta-s)\ge\eta\). For \(t\ge b/\eta\ge s/\eta\), the optimum is thus

\[
\beta_{S,j}(t)=s+
\frac{\eta p_j}{\eta-s}\left(t-\frac{s}{\eta}\right).
\tag{14}
\]

The event \(C_\eta(y)\ge t\) is the union of the corresponding inequalities for the finitely many envelope vertices. Hence \(\beta(t)\) is the minimum of the affine functions (14) on \([b/\eta,1]\). Such a lower envelope is concave. The vertex description itself follows because two coordinates strictly between their bounds can be perturbed in opposite directions, so cannot define an extreme point. \(\square\)

## 4. Proof of the exact regret formula

Put \(t_0=b/\eta\). For \(t\le t_0\), the elementary continuous relaxation

\[
\min(s,\eta t)-st\le\eta t(1-t)
\]

and (12) yield

\[
\alpha(t)-\beta(t)\le t-\eta t^2.
\tag{15}
\]

This upper bound is nondecreasing on \([0,1]\), because \(\eta\le1/2\). At \(t=t_0\), it is \(b(1-b)/\eta\), and a maximizing subset of mass \(b\) makes (10) and (12) equalities. Therefore the maximum over \([0,t_0]\) is exactly the first term in (2).

For \(t\ge t_0\), every subset mass \(s\le\eta\) is at most \(b\le\eta t\). Formula (10) reduces to

\[
\alpha(t)=t+b(1-t).
\tag{16}
\]

When \(b<\eta\), Lemma 2 makes \(\alpha-\beta\) convex on \([t_0,1]\). Its maximum is therefore at an endpoint. The values are \(b(1-b)/\eta\) at \(t_0\), and \(1-c\) at one. If \(b=\eta\), the interval is the singleton \(\{1\}\), and \(c=\eta\), so the same formula follows. This proves (2).

### Explicit two-action attainment

For the first term choose a set \(S\) of mass \(b\), and compare

\[
u=(\mathbf1_S,b/\eta),\qquad v=(\mathbf1_S,0).
\]

Both nested values equal \(b/\eta\), and

\[
F(u)-F(v)=(1-b)b/\eta.
\tag{17}
\]

For the second term choose a set \(A\) of mass \(c\), take \(u\equiv1\), and \(v=(\mathbf1_A,0)\). Their nested values are one, and their flat values are one and \(c\), respectively.

### Unique nested minimizers in affine convex problems

Assume \(0< b<\eta\), let \(t_0=b/\eta\), and choose \(0<\epsilon\le1\). On the affine family indexed by \(\lambda\in[0,1]\), set

\[
x_\lambda=\mathbf1_S+\lambda\epsilon\mathbf1_{S^c},
\qquad z_\lambda=(1-\lambda)t_0.
\tag{18}
\]

All losses remain in \([0,1]\). Translation equivariance and homogeneity give

\[
N(x_\lambda,z_\lambda)
=t_0+(1-t_0)\lambda\epsilon.
\tag{19}
\]

Thus the unique nested minimizer is \(\lambda=0\). The flat criterion is

\[
F(x_\lambda,z_\lambda)
=b+(1-b)\max\{\lambda\epsilon,(1-\lambda)t_0\},
\]

and its minimum is attained at \(\lambda=t_0/(t_0+\epsilon)\). The exact regret of this convex optimization problem is

\[
(1-b)\frac{t_0^2}{t_0+\epsilon}
\longrightarrow\frac{b(1-b)}{\eta}
\quad(\epsilon\downarrow0).
\tag{20}
\]

For the second term, compare the constant loss \(1-\epsilon\) with \((\mathbf1_A,0)\), and include their affine segment. Nested risk increases strictly from \(1-\epsilon\) to one along this segment; flat risk is affine. For \(\epsilon<1-c\), the unique nested minimizer therefore has regret \(1-\epsilon-c\), tending to \(1-c\). This construction also covers \(b=\eta\), where the two terms coincide. When the target value is zero, there is no positive-regret claim. Hence imposing convexity and unique nested optimization does not reduce the supremum.

## 5. Directed discrepancies and why their sum is insufficient

The same model has the exact directed errors

\[
U:=\max(N-F)=\max\left\{\frac{(1-\eta)b}{\eta},1-c\right\},
\quad
L:=\max(F-N)=\max_{s\in\mathcal S\cap[0,\eta]}
s\left(1-\frac{s}{\eta}\right).
\tag{21}
\]

For the upward bound, \(F\ge p\cdot x\) and \(F\ge z\), so \(N-F\le\max\{C_\eta(x)-p\cdot x,0\}\). Layer-cake integration of CVaR gives its exact maximum as \(\max_{s\in\mathcal S}(\min(s/\eta,1)-s)\), attained with \(z=0\) and an indicator. The displayed expression for \(U\) follows by monotonicity on either side of \(\eta\).

For the downward error, a maximizer at nested level \(t\) has value \(\alpha(t)-t\). Each term of (10) is maximized at \(t=s/\eta\), giving \(s(1-s/\eta)\), attained by the loss \((\mathbf1_S,s/\eta)\).

The following examples are exact rational values:

| Conditional law | Tail \(\eta\) | \(U\) | \(L\) | Exact regret \(\mathcal R\) | Generic \(U+L\) |
|---|---:|---:|---:|---:|---:|
| \((3/10,7/10)\) | \(1/2\) | \(3/10\) | \(3/25\) | \(21/50\) | \(21/50\) |
| \((1/4,1/4,1/4,1/4)\) | \(1/2\) | \(1/2\) | \(1/8\) | \(1/2\) | \(5/8\) |
| \((3/10,3/10,2/5)\) | \(1/2\) | \(2/5\) | \(3/25\) | \(12/25\) | \(13/25\) |
| \((1/10,9/10)\) | \(1/5\) | \(2/5\) | \(1/20\) | \(9/20\) | \(9/20\) |
| \((3/20,1/4,3/5)\) | \(1/5\) | \(3/4\) | \(3/80\) | \(3/4\) | \(63/80\) |

These examples show both phenomena: regret can exceed either directional error alone, and the sum of the two exact directional errors can still strictly overestimate decision regret.

## 6. Exact complexity and a relative approximation scheme

With rational input probabilities and fixed \(\eta=1/2\), deciding whether \(\mathcal R=1/2\) is weakly NP-complete. Map a positive-integer PARTITION instance \(w_1,\ldots,w_m\) to \(p_i=w_i/\sum_jw_j\). By (3), the equality holds precisely when some subset has mass \(1/2\). Such a subset is also a polynomial-size certificate. The hardness concerns the worst optimization loss of one fixed, standard CVaR functional on a depth-two tree, even though evaluation of either risk for a specified loss is elementary.

There is nevertheless a relative FPTAS for (2), including an explicit two-action witness. Write

\[
d=1-c=\max\{p(S):p(S)\le1-\eta\},
\quad f(s)=s(1-s)/\eta.
\]

Obtain feasible subset sums \(\widehat b\ge(1-\varepsilon)b\) under budget \(\eta\), and \(\widehat d\ge(1-\varepsilon)d\) under budget \(1-\eta\). Then

\[
\widehat R=\max\{f(\widehat b),\widehat d\}
\quad\text{satisfies}\quad
(1-\varepsilon)\mathcal R\le\widehat R\le\mathcal R.
\tag{22}
\]

Indeed, \(f\) is nondecreasing on \([0,\eta]\), and for \(0<\widehat b\le b\),

\[
\frac{f(\widehat b)}{f(b)}
=\frac{\widehat b}{b}\frac{1-\widehat b}{1-b}
\ge1-\varepsilon.
\]

Zero optima are handled directly. Each returned subset gives the corresponding feasible witness in Section 4; the complement of the \(\widehat d\)-subset has mass at least \(\eta\).

For completeness, the needed subset approximation can be implemented without assuming an oracle. For budget \(B\), discard items above \(B\). If none remain, return zero. Let \(P\) be the largest remaining probability and put \(K=\varepsilon P/m\). Round each remaining profit to \(k_i=\lfloor p_i/K\rfloor\), and use a dynamic program that stores the minimum exact rational weight for each total rounded profit, subject to one use of each item. There are \(O(m^2/\varepsilon)\) profit states and \(O(m^3/\varepsilon)\) arithmetic steps. Recover the largest rounded-profit state whose weight is at most \(B\). If \(s^*\) is the optimal exact subset sum, the recovered sum is at least \(s^*-mK\ge(1-\varepsilon)s^*\), since \(s^*\ge P\). Rational bit complexity remains polynomial in the encoded input. This is the standard knapsack rounding idea applied to the exact risk formula; the rounding idea itself is not claimed as new.

The classical approximation lineage is Oscar H. Ibarra and Chul E. Kim, *Fast Approximation Algorithms for the Knapsack and Sum of Subset Problems*, **Journal of the ACM 22(4), 463–468 (1975)**, DOI [10.1145/321906.321909](https://doi.org/10.1145/321906.321909), with bibliographic details verified against [Ibarra's own bibliography](https://sites.cs.ucsb.edu/~ibarra/bib.html) and the [JACM bibliography](https://projects.csail.mit.edu/jacm/References/ibarrak1975:463.html). The original article's complete text was not retrieved here; the simple rounding scheme above is independently specified and proved, and is not represented as a transcription of their particular implementation. Only its transfer through the exact regret formula and recovery of explicit decision witnesses is specific to this note.

## 7. General exact envelope formula for substitution regret

The following companion identity is useful for computation and verification; its derivation uses routine convex duality, so it should not be sold independently as a major methodological invention.

Let \(C,D\) be nonempty compact convex sets of probability vectors on \(\ell\) outcomes, and let \(F=h_C\), \(N=h_D\) be their support functions. Then

\[
\mathcal R(F,N)=\frac12\max_{p\in C,\,q\in D}
\min_{0\le\lambda\le2}
\left\{\operatorname{dist}_1(p,\lambda D)
+\operatorname{dist}_1(\lambda q,C)\right\}.
\tag{23}
\]

For polytopes, the outer maximum can be restricted to vertex pairs. For each such pair it is the value of a linear program. This does not assert polynomial time when the numbers of vertices are exponential.

**Proof.** In (7), expose the value \(F(u)\) with \(p\in C\). The inequality \(N(u)\le N(v)\) is equivalent to existence of \(q\in D\) with \(h_D(u)\le q\cdot v\). For fixed \(p,q\), the remaining convex optimization problem is

\[
\max_{u,v\in[0,1]^\ell,\ h_D(u)\le q\cdot v}
\{p\cdot u-h_C(v)\}.
\]

It has a strictly feasible point in the interior of the cubes, for example \(u\equiv1/4,v\equiv3/4\). Lagrangian duality and the compact bilinear minimax theorem give its value as

\[
\min_{\lambda\ge0,r\in D,s\in C}
\left\{\sum_i(p_i-\lambda r_i)_+
+\sum_i(\lambda q_i-s_i)_+\right\}.
\]

Since \(p,q,r,s\) all have total mass one, the two mass terms cancel when positive parts are replaced by one-half of the \(\ell^1\)-norm plus mass difference. This is (23), initially with \(\lambda\ge0\). At \(\lambda=0\) the objective is one, while at \(\lambda>2\) it exceeds one by the reverse triangle inequality, so \([0,2]\) suffices. Exposing a support function can always use a vertex in a finite polytope, giving the final assertion. \(\square\)

In particular, if \(U=\max(N-F)\) and \(L=\max(F-N)\),

\[
\max\{U,L\}\le\mathcal R(F,N)\le\min\{1,U+L\}.
\]

The lower bounds pair an extremal loss with a constant at its nested value. The upper bound is the ordinary error-transfer argument. Equation (23) retains the ordering constraint discarded by that argument; Sections 1–6 evaluate it for the fixed CVaR tree.

## 8. Verification and source comparison

Author verification files are [the script](reproduction/verify_decision_regret.py) and [its recorded results](reproduction/decision_regret_checks.json). The script checks the explicit witnesses with exact rational arithmetic, then compares (2) against a separate full risk-envelope linear-program formulation on 36 probability/tail instances, requiring 2,368 LP solves. All checks passed. LP solutions are floating-point diagnostics, not exact general certificates or an independent mathematical review. The general proof is Sections 2–4.

The source comparison checked Iancu, Petrik and Subramanian, *Tight Approximations of Dynamic Risk Measures*, **Mathematics of Operations Research 40(3), 655–682 (2015)**, DOI [10.1287/moor.2014.0689](https://doi.org/10.1287/moor.2014.0689), and its [39-page author manuscript](https://marek.petrik.us/pub/Iancu2014.pdf). Their abstract and the scanned manuscript discuss domination, multiplicative approximation factors, submodular representations, and computational hardness. Those mechanisms and general warnings are prior work. This note's candidate increment is the exact normalized additive optimizer-loss formula for the stated fixed risk/tree, its uniquely selected convex decision witnesses, and the associated operational approximation certificate. A bounded search did not establish global novelty. The earlier project already contains the directed TV/support-function identity and generic regret bounds; neither is being counted as a new contribution here.

The [38-page original version, arXiv:1106.6102v1](https://arxiv.org/pdf/1106.6102v1), by Pu Huang, Dan Iancu, Marek Petrik and Dharmashankar Subramanian, is titled *The Price of Dynamic Inconsistency for Distortion Risk Measures* (2011). Its Section 4 already derives exact two-stage AVaR comparison factors for a uniform \(N\)-by-\(N\) tree, and Section 5 extends multiplicative scaling comparisons to arbitrary numbers of stages, with polynomial computation in a uniform-reference AVaR setting. Theorem 5.1 explicitly defines the target as the smallest \(\alpha\) such that \(\mu_I(Y)\le\alpha\mu_C(Y)\) for every nonnegative \(Y\). Thus exact fixed-risk comparisons, managerial implications, subset-sum hardness mechanisms, and multistage algorithms are not themselves new themes. The different target here is the maximum *difference of flat values of two ordered decisions*, constrained by their nested values, with both loss vectors bounded by one. The displayed regret formula, common-level profiles, and unique-minimizer construction were not located in the inspected sections of either version. This is a scoped comparison, not a proof of priority.

The 2015 source cites a separate 2012 working paper by Huang, Iancu, Petrik and Subramanian, *Static and Dynamic Conditional Value at Risk*. Its full contents were not obtained in this subtask. The 2011 version has been inspected as a nearby earlier source; it is not assumed to be identical to that separately cited 2012 working paper. No claim excludes overlap with the unavailable working paper. This access limit must be retained in any novelty or value assessment.


# Part IV. Conditional closure and rare-event limits

The Bayesian conditioning used here is the conditioning of the entire static dual envelope, as required in the minimal rectangular upper hull. It differs from applying the original distortion to the nominal conditional law. The finite-envelope, rectangular-hull, and regular-extension constructions themselves are established literature.

## C1. Finite model and elementary support facts

Let P be a strictly positive probability vector on a finite set Omega. Let g:[0,1]->[0,1] be nondecreasing and concave, with g(0)=0, g(1)=1; a right jump at zero is permitted. Put

\[
 Q_g(P)=\{q\ge0:q(\Omega)=1,\ q(A)\le g(P(A))\text{ for every }A\subseteq\Omega\}.
\]

This is a compact convex set and contains P. Its support function is the distortion risk. For completeness, if x is ordered decreasingly, the vector that assigns the successive increments of g along the corresponding cumulative P-masses is feasible. Concavity gives diminishing increments, which proves every subset inequality. Summation by parts then proves optimality and the Choquet formula. The same construction allows any chosen ordered list of disjoint blocks, splitting inside a block in arbitrary order.

For a nonempty event B, define the conditional envelope

\[
 K_{g,P,B}=\overline{\{q(\cdot\mid B):q\in Q_g(P),q(B)>0\}},
 \qquad R_{g,P,B}(x)=\max_{r\in K_{g,P,B}}r\cdot x.
\]

The closure makes the definition apply when B can have zero dual mass. The conditional set is convex: a mixture of two conditional vectors is realized by a suitably reweighted mixture of their unconditional vectors. With positive lower mass, no closure is necessary. Write s=P(B), and p=P(.|B). Write R_{g,s,p}: merging all outside atoms into one preserves the projected envelope. Indeed, support functions of the projected sets are evaluated on losses constant on each merged block; their Choquet formulas depend only on the block masses. Equality of these support functions identifies the compact convex projections exactly.

For A subset B, with P(A)=x>0 and P(B\A)=s-x>0, let

\[
 u(x)=g(x),\quad l_s(x)=1-g(1-s+x),\quad d_s(x)=u(x)+l_s(x).
\]

If l_s(x)>0, the exact conditional upper probability is

\[
 R_{g,P,B}(1_A)=\frac{g(x)}{g(x)+1-g(1-s+x)}.\tag{C1}
\]

Indeed q(A)<=u and q(B\A)>=l imply the ratio bound. The greedy block order A, B^c, B\A simultaneously attains q(A)=u and q(B\A)=l. If a conditional vector attains the bound with l>0, every unconditional q representing it must have both these equalities: the ratio is strictly increasing in its positive numerator and strictly decreasing in its positive complement. In particular q(B)=d_s(x). Formula (C1), without a new priority claim, is the classical regular-extension event formula. Event values do not determine the entire conditional risk unless comonotonic additivity has separately been proved.

## C2. Universal spectral closure classification

**Theorem C2.** The following are equivalent.

1. For every strictly positive finite probability space P and every nonempty B, the risk R_{g,P,B} is comonotone additive on B.
2. It suffices in (1) to test four-atom spaces and events B containing three of the atoms.
3. Either g(t)=1 for every t>0, or there are a in [0,1), b>0 with a+b>=1 such that

\[
 g(0)=0,\qquad g(t)=\min\{a+bt,1\}\quad(0< t\le1).\tag{C2}
\]

For (C2), put d=1-b(1-s). The exact conditional risk is again a distortion risk under p=P(.|B), with distortion

\[
 g_s(0)=0,\qquad
 g_s(t)=
 \begin{cases}
  1,&d\le a,\ t>0,\\
  \min\{(a+bs t)/d,1\},&d>a,\ t>0.
 \end{cases}\tag{C3}
\]

The truncated-affine sufficiency and update formula overlap the established vertical-barrier model literature. The necessity across the entire concave-distortion class is the part requiring the separate novelty comparison.

**Proof of necessity.** Let tau=inf{t>0:g(t)=1}. If tau=0, monotonicity gives the maximum functional. Otherwise g is continuous on (0,1), and strictly positive there. Fix u in (0,tau), set s=1-u, and choose 0< x1< x2< tau-u. Form a four-atom space with masses x1,x2-x1,s-x2,u, and let B be its first three atoms. For nested events A1 subset A2 inside B of masses x1,x2, both complement lower probabilities in (C1) are strictly positive. Also q(B)>=1-g(u)>0, so K is compact without taking closure.

Comonotone additivity applied to 1_A1 and 1_A2 forces a single maximizer r in K to attain both individual support maxima. An unconditional q representing r must therefore have q(B)=d_s(x1)=d_s(x2). Consequently

\[
 g(x+u)-g(x)\text{ is independent of }x\in(0,tau-u).\tag{C4}
\]

This holds for every u in (0,tau). Concavity and continuity now force g to be affine on (0,tau): for example (C4) with u equal to the distance between two adjacent equal subintervals gives midpoint equality whenever their endpoints lie in (0,tau); continuous midpoint-affine functions are affine. Thus g(t)=a+bt on (0,tau), where a=g(0+) in [0,1), b>0 and a+b tau=1. Since tau<=1, a+b>=1, and monotonicity forces g=1 after tau. This proves (C2).

**Proof of sufficiency and the full conditional envelope.** For (C2), the unconditional subset inequalities are equivalent to

\[
 \sum_{i\in\Omega}(q_i-bP_i)_+\le a.\tag{C5}
\]

This follows because the maximum over subsets of q(A)-bP(A) is the sum of its positive coordinates, while q(A)<=1 supplies the capped part. First take a proper nonempty event B. For a conditional vector r on B and a prescribed total dual mass t=q(B), the least possible contribution of B^c to (C5) is (1-t-b(1-s))_+=(d-t)_+. It is attained by distributing the outside mass proportionally to its nominal probabilities. Hence r is conditionally feasible exactly when some t in (0,1] satisfies

\[
 f_r(t):=\sum_{i\in B}(tr_i-bs p_i)_+ +(d-t)_+\le a.\tag{C6}
\]

If d>a, then 0< d<=1. The function f_r is nonincreasing up to d and nondecreasing afterwards: to the left, the slope of the first sum is at most sum r_i=1 and the second term has slope -1; to the right both assertions are immediate. Its minimum is at d. Thus (C6) is equivalent to

\[
 \sum_i(r_i-(bs/d)p_i)_+\le a/d,
\]

which is exactly the distortion envelope of the second case of (C3), by (C5). If d<=a, take t>0 sufficiently small that tr_i<=bs p_i for every i. Then f_r(t)=(d-t)_+<=a. Every r is feasible, giving the full simplex and the first case of (C3). B=Omega is checked directly; the same formula yields the original g. The maximum functional is immediate. This proves the theorem.

## C3. A uniform expectile limit for rare conditioning

Assume now g is continuous at zero and has finite endpoint slopes

\[
 M=g'(0+)<\infty,\qquad m=g'(1-)>0.
\]

Concavity and normalization imply 0< m<=1<=M. Define the loss expectile E_kappa of a finite law X by the unique solution e to

\[
 \kappa\,\mathbb E(X-e)_+=\mathbb E(e-X)_+,\quad\kappa\ge1.
\]

The expectile and its coherent density-ratio representation are classical. Set

\[
 \kappa=M/m,\quad
 \alpha_s=g(s)/s,\quad
 \beta_s=[1-g(1-s)]/s,\quad
 \kappa_s=\alpha_s/\beta_s,
\]
\[
 \delta_s=\max\{M-\alpha_s,\ \beta_s-m\}.
\]

**Theorem C3.** For every s in (0,1], every strictly positive finite conditional probability vector p, and every loss x in [0,1],

\[
 E_{\kappa_s}(x)\le R_{g,s,p}(x)\le E_\kappa(x),
 \qquad 0\le E_\kappa(x)-R_{g,s,p}(x)\le\delta_s/m.\tag{C7}
\]

Consequently R_{g,s,p} converges to E_kappa as s decreases to zero, uniformly over all finite p and all x in [0,1], including arbitrarily many atoms and arbitrarily small individual atom masses. For a fixed conditional law, R_{g,s,p}(x) is nonincreasing in s. If g has bounded one-sided second derivatives near its endpoints, the uniform rate is O(s). This order cannot in general be replaced by o(s).

**Proof.** Embed the conditional law in B of mass s and give the complement one atom. All q in the static envelope satisfy q(B)>=1-g(1-s)>=ms>0. The conditional risk is therefore the unique zero z of

\[
 \Psi_s(z)=\rho_g(1_B(x-z))
 =\int_z^1g(s\,p\{x>t\})\,dt
 -\int_0^z[1-g(1-s\,p\{x< t\})]\,dt.\tag{C8}
\]

The zero identity follows directly from
max_q q(B)(E_q[x|B]-z): it is positive below the largest conditional expectation, zero at it and strictly negative above it. The integral formula is the signed Choquet layer formula. Strict versus weak inequalities at finitely many values do not affect the integrals.

Concavity gives, for every u in [0,1],

\[
 \alpha_s u\le g(su)/s\le Mu,\qquad
 mu\le[1-g(1-su)]/s\le\beta_s u.
\]

Therefore Psi_s(z)/s lies between
alpha_s E(x-z)_+ - beta_s E(z-x)_+ and
M E(x-z)_+ - m E(z-x)_+. Their respective zeros prove the expectile sandwich. At z=R, the latter expression lies in [0,delta_s], because E|x-z|<=1. This expression decreases by at least m times every increase in z, giving the norm bound in (C7). The functions g(su)/s decrease in s, and [1-g(1-su)]/s increase in s; comparison of their zeros proves monotonicity. Endpoint differentiability gives delta_s->0. Bounded second derivatives give delta_s=O(s).

For sharpness of the order, take g(t)=(1+c)t-ct^2 with 0< c<1 and conditional X=Ber(1/2). Then M=1+c,m=1-c, E_kappa(X)=(1+c)/2, and the exact event formula gives

\[
 R_{g,s}(X)=(1+c)/2-cs/4.
\]

The difference is cs/4 for every s in (0,1]. This proves the claimed order lower bound.

## C4. Persistent loss of comonotonicity and a dynamic approximation consequence

For kappa>1, the expectile has event upper probability
h(p)=kappa p/[1+(kappa-1)p]. On three equiprobable atoms let A subset C have probabilities 1/3 and 2/3, and put X=(1_A+1_C)/2. Direct solution gives

\[
 \frac{E_\kappa(1_A)+E_\kappa(1_C)}2-E_\kappa(X)
 =\frac{\kappa-1}{2(2\kappa+1)(\kappa+2)}=:c_\kappa>0.\tag{C9}
\]

By (C7), the analogous comonotonic additivity gap of R_{g,s} differs from c_kappa by at most 2 delta_s/m. Thus even a smooth static spectral risk may have conditional risk maps with a positive, dimension-independent failure of comonotonic additivity on sufficiently rare nodes. The phenomenon is not a failure of coherence or an assertion about applying g to the nominal conditional law.

The classical minimal rectangular upper hull of Q_g is obtained by using its conditional projections at each tree node. Under the slopes above these projections have positive lower masses. Replacing any selected node v of nominal mass s_v by E_kappa changes its local unit-loss operator by at most epsilon_v=delta_{s_v}/m and increases it. At unmodified nodes let epsilon_v=0. If R_T is the exact rectangular-hull risk and E_T the partially substituted risk, then

\[
 0\le E_T(X)-R_T(X)\le
 \max_{\text{root--leaf paths }\pi}\sum_{v\in\pi}\epsilon_v.\tag{C10}
\]

Proof is backward induction using monotonicity and the common sup-norm Lipschitz constant one of each coherent normalized node map. For a feasible menu of unit-bounded losses, a minimizer of E_T has R_T-regret at most the same one-sided bound (plus the supplied optimization tolerance). This does not assert that the regret relative to the original static risk is small: the conservative rectangularization can itself change the objective substantially.

## C5. Attribution and unresolved comparison

Regular extension, the event-ratio formula, conditional loss of comonotone additivity on gambles, VBM sufficiency, expectile coherence, and minimal rectangular upper hulls must be attributed to their original sources. In particular, a conditional event capacity may remain two-monotone while the conditional risk on all gambles differs from that capacity's Choquet extension. The proposed contribution is the exact all-distortion necessity classification with a four-atom witness, the uniform finite-law rare-conditioning expectile limit with a sharp-order rate, and their precise connection to fixed-tree approximation.


# Part V. Global terminal comonotonicity of the canonical hull

## G1. Precise construction and statement

Fix a normalized nondecreasing concave distortion \(g\), allowing a right jump
at zero. For a finite positive nominal law \(P\) and a finite scenario tree
\(T\) with that leaf law, let \(Q_g(P)\) be its static envelope. At each
nonterminal node \(B\), take all conditional probabilities of its child blocks
obtained from measures in \(Q_g(P)\) having positive mass on \(B\), with closure
when needed. Compose these conditional envelopes independently over the tree.
Denote the resulting terminal risk by \(\widehat\rho_{g,T}\). This is the
classical minimal rectangular coherent upper hull.

**Corollary G1.** The terminal functional \(\widehat\rho_{g,T}\) is comonotone
additive for every finite positive nominal law and every finite scenario tree
if and only if either \(g(t)=t\) for every \(t\), or \(g(0)=0\) and \(g(t)=1\)
for every \(t>0\). Every other concave distortion has a counterexample on a
tree of depth two with at most four leaves. For a truncated-affine distortion
other than expectation or maximum, three leaves suffice.

Here comonotonicity is a property of the entire terminal functional: whenever
two terminal loss vectors have a common ordering, their risks add. Nodewise
comonotonicity is a different, weaker property, classified by Theorem C2.
The theorem is universal over trees; it does not characterize every exceptional
fixed tree on which a given nontrivial distortion might retain comonotonicity.

## G2. From global closure to the nodewise classification

The case \(B=\Omega\) already has the original static Choquet risk and needs
no reduction. Given a finite law and a proper event \(B\), with \(0< P(B)<1\),
use a depth-two tree whose root children
are \(B\) and its complement, splitting \(B\) into its individual atoms at the
next level. If the complement has several atoms, split it as well and assign
zero loss to each of them, so the original leaf law is preserved. For any
nonnegative loss \(x\) supported on \(B\), the recursive
conditional construction gives

\[
 \widehat\rho_{g,T}(x\,1_B)=g(P(B))\,R_{g,P,B}(x).
 \tag{G1}
\]

Indeed, the value at \(B\) is the conditional-envelope support \(R_{g,P,B}(x)\),
the outside value is zero, and the root's greatest mass on \(B\) is \(g(P(B))\).
The positive multiplier is nonzero because concavity gives \(g(s)\ge s>0\).
Comonotone nonnegative vectors on \(B\), extended by zero, remain comonotone
on the full space. If arbitrary bounded comonotone vectors are needed, each
can first be shifted to be nonnegative; cash equivariance makes the
additivity gap invariant under these separate constant shifts.

Consequently, universal global comonotonicity implies every conditional
envelope is comonotone additive. Theorem C2 then restricts \(g\) to maximum or

\[
 g(0)=0,\qquad g(t)=\min\{a+bt,1\}\quad(t>0),
 \quad 0\le a<1,\ b>0,\ a+b\ge1.
 \tag{G2}
\]

If \(g\) is not in this family, the four-atom construction in the necessity
proof of C2 supplies a conditional comonotonicity failure with a three-atom
event \(B\) and a one-atom complement. Formula (G1) lifts that same failure
to a depth-two four-leaf global counterexample.

## G3. An explicit three-leaf witness for every remaining nontrivial member

Take (G2), excluding \(a=0,b=1\). Put \(\tau=(1-a)/b\), and choose

\[
 0< u<\min\{\tau,1/2\},\quad s=1-u,\quad d=1-bu>a,\qquad
 r=\frac{d-a}{2bs}.
\]

All parameters are positive, and \(r\le1/2\), since
\(d-a=1-a-bu\le b-bu=bs\). Let the root have a child \(B\) of mass \(s\)
and one outside leaf of mass \(u\). Inside \(B\), put a high leaf of
conditional mass \(r\) and a low leaf of mass \(1-r\).

By the exact conditional-envelope formula in Part IV, equation (C3), the risk at \(B\) of the
unit indicator of the high leaf is

\[
 \theta=\frac{a+bsr}{d}=\frac{a+d}{2d}\in[1/2,1).
\]

Define the root curvature

\[
 \Delta=g(s)+g(u)-1>0. \tag{G3}
\]

For the strict inequality, \(g(u)=a+bu>0\) because \(u<\tau\).
If \(g(s)=1\), then \(\Delta=g(u)>0\). Otherwise
\(\Delta=2a+b-1\). This is positive when \(a>0\), using \(a+b\ge1\);
when \(a=0\), it is positive because the excluded expectation is the only
case \(b=1\).

Choose \(e=\min\{\theta,1-\theta\}/2>0\). In the order
(low leaf, outside leaf, high leaf), let

\[
 X=(0,\theta-e,1),\qquad Y=(0,\theta+e,1).
\]

The two vectors have the same strict ordering, and both conditional values
inside \(B\) equal \(\theta\). The binary root formula therefore gives

\[
\begin{aligned}
 \widehat\rho_{g,T}(X)&=\theta-(1-g(s))e,\\
 \widehat\rho_{g,T}(Y)&=\theta+g(u)e,\\
 \widehat\rho_{g,T}((X+Y)/2)&=\theta.
\end{aligned}
\]

It follows that

\[
 \frac{\widehat\rho_{g,T}(X)+\widehat\rho_{g,T}(Y)}2
 -\widehat\rho_{g,T}((X+Y)/2)
 =\frac{e\Delta}{2}>0. \tag{G4}
\]

Positive homogeneity turns this strict convexity gap into failure of
comonotone additivity. Every leaf has positive nominal mass and every loss
lies in the unit interval. This completes necessity. For expectation, all
conditional envelopes are single nominal laws and the hull is expectation.
For maximum, all conditional envelopes are simplices and the hull is maximum.
Both terminal functionals are comonotone additive, proving sufficiency.

## G4. Scope and literature boundary

The construction of a rectangular upper hull, classifications for other
notions of law-invariant time consistency, and truncated-affine nodewise
sufficiency are existing theory. G1 follows from C2 and a terminal-order
crossing witness; it is not a new proof of the older classification for the
same law-invariant risk applied recursively.

Restrictions on recursive Choquet representations are classical. Sarin and
Wakker [S19, Theorem 3.1 and Corollary 3.2], under strong monotonicity, show
that sequentially consistent folding back within the rank-dependent family
forces expected utility at the first stage. Accordingly, G1 is a structural
consequence with explicit finite witnesses, not a new general impossibility
principle. Its canonical Bayes rectangular hull includes non-strict cases
such as saturated distortions and maximum. It neither classifies every
exceptional fixed pair \((g,T)\) nor identifies global terminal
comonotonicity with the nodewise convention of Iancu, Petrik and Subramanian
[S1, Definition 3]. The targeted comparison does not establish global priority.

# References for the new finite-tree and conditioning results

Appendix reference lists remain separate. The following access descriptions delimit the comparison; they do not assert that uninspected text contains no related result.

**[S1]** Dan A. Iancu, Marek Petrik, Dharmashankar Subramanian. Tight Approximations of Dynamic Risk Measures. *Mathematics of Operations Research* 40(3):655-682, 2015. [doi:10.1287/moor.2014.0689](https://doi.org/10.1287/moor.2014.0689). [Author/full text](https://marek.petrik.us/pub/Iancu2014.pdf). Inspection: Author manuscript: section 2; Proposition 4 and Lemma 2; Proposition 8 and Theorem 5; sections 4.1-4.3, Theorems 6-10; especially section 4.2.3, printed p.24. The candidate nodewise closure classification addresses a defined branch of this issue; it does not by itself prove global comonotonicity of the composite mapping.

**[S2]** Alexander Shapiro. Rectangular Sets of Probability Measures. *Operations Research* 64(2):528-541, 2016. [doi:10.1287/opre.2015.1466](https://doi.org/10.1287/opre.2015.1466). [Author/full text](https://optimization-online.org/wp-content/uploads/2014/10/4613.pdf). Inspection: Definition 2.1; Theorems 2.1-2.3; Corollary 2.2; Proposition 3.3; section 5.

**[S3]** Tsvetan Asamov, Andrzej Ruszczynski. Time-consistent approximations of risk-averse multistage stochastic optimization problems. *Mathematical Programming* 153(2):459-493, 2015. [doi:10.1007/s10107-014-0813-x](https://doi.org/10.1007/s10107-014-0813-x). [Author/full text](https://www.researchgate.net/publication/271682732_Time-consistent_approximations_of_risk-averse_multistage_stochastic_optimization_problems). Inspection: Author-posted full text; page identifies Tsvetan Asamov as uploader on 2016-06-21. Read introduction, sections 7-10 (Algorithm 1, Theorem 6, Algorithms 2-3), and section 12. Publisher independently verifies DOI, venue and dates. No arbitrary-depth, rational-input CVaR-tree bidirectional uniform additive fully polynomial approximation scheme located in the inspected sections. This is a scoped comparison, not proof that every detail in every version has been exhausted; numerical and optimization-driven approximation itself is already established.

**[S4]** Linwei Xin, David A. Goldberg. Time (in)consistency of multistage distributionally robust inventory models with moment constraints. *European Journal of Operational Research* 289(3):1127-1141, 2021. [doi:10.1016/j.ejor.2020.07.041](https://doi.org/10.1016/j.ejor.2020.07.041). [Author/full text](https://optimization-online.org/wp-content/uploads/2013/04/3824.pdf). Inspection: Author manuscript introduction and conclusion; final published author list independently checked. Inventory-specific future direction, not an exact same-question open-problem certificate for all coherent risks.

**[S5]** Zhengqi Lin, Andrzej Ruszczynski. An Integrated Transportation Distance between Kernels and Approximate Dynamic Risk Evaluation in Markov Systems. *SIAM Journal on Control and Optimization* 61(6):3559-3583, 2023. [doi:10.1137/22M1530665](https://doi.org/10.1137/22M1530665). Inspection: Official abstract and metadata.

**[S6]** Hamed Rahimian, Guzin Bayraksan, Tito Homem-de-Mello. Effective Scenarios in Multistage Distributionally Robust Optimization with a Focus on Total Variation Distance. *SIAM Journal on Optimization* 32(3):1698-1727, 2022. [doi:10.1137/21M1446484](https://doi.org/10.1137/21M1446484). Inspection: Official abstract and metadata.

**[S7]** Enrique Miranda, Ignacio Montes. Coherent updating of non-additive measures. *International Journal of Approximate Reasoning* 56 Part B:159-177, 2015. [doi:10.1016/j.ijar.2014.05.003](https://doi.org/10.1016/j.ijar.2014.05.003). [Author/full text](https://bellman.ciencias.uniovi.es/~emiranda/belief-updating-final.pdf). Inspection: Definitions of natural/regular extension; Proposition 4; section 4 and Example 4, author manuscript p.17. No global iff classification for concave probability distortions located in inspected text. Correct authors are Miranda and Montes, not Pelessoni and Vicig.

**[S8]** Renato Pelessoni, Paolo Vicig. Conditioning and Dilation with Coherent Nearly-Linear Models. *IPMU 2020 / Communications in Computer and Information Science* 1238:137-150, 2020. [doi:10.1007/978-3-030-50143-3_11](https://doi.org/10.1007/978-3-030-50143-3_11). [Author/full text](https://arts.units.it/retrieve/e2913fdd-a9ce-f688-e053-3705fe0a67e0/NLConditioningResub.pdf). Inspection: Introduction; section 3, Propositions 3-5; concluding discussion of conditional gambles and regular extension. Do not count clipped-affine sufficiency or parameter update as original. Paper's focus is natural extension; conclusion separately proposes studying regular extension, relevant when lower probability of B is zero.

**[S9]** Enrique Miranda, Renato Pelessoni, Paolo Vicig. Evaluating uncertainty with Vertical Barrier Models. *International Journal of Approximate Reasoning* 167:109132, 2024. [doi:10.1016/j.ijar.2024.109132](https://doi.org/10.1016/j.ijar.2024.109132). [Author/full text](https://arts.units.it/retrieve/abb37f6c-7e1c-4772-98fd-3b634ee1c71a/1-s2.0-S0888613X24000197-main.pdf). Inspection: Introduction; Definition 1; section 3.2; conditioning references [25]-[27].

**[S10]** Ignacio Montes, Enrique Miranda, Sebastien Destercke. Unifying neighbourhood and distortion models: part I – new results on old models. *International Journal of General Systems* 49(6):602-635, 2020. [doi:10.1080/03081079.2020.1778682](https://doi.org/10.1080/03081079.2020.1778682). [Author/full text](https://bellman.ciencias.uniovi.es/~emiranda/Distortion_part_1-web.pdf). Inspection: Section 2.2 regular extension; sections 6.1.1-6.2, Definition 3, Proposition 12, Example 1, Proposition 17. Expectile/COR representation and conditioning invariance are old. This paper does not in inspected sections state the universal small-event limit of a general concave distortion core.

**[S11]** Freddy Delbaen. A Remark on the Structure of Expectiles. *arXiv preprint* 2013. [doi:10.48550/arXiv.1307.5881](https://doi.org/10.48550/arXiv.1307.5881). [Author/full text](https://arxiv.org/pdf/1307.5881). Inspection: Theorem 2; section 2 density-ratio scenario set; section 3, Theorem 6, Corollary 1, Remarks 4-6. The candidate cannot claim expectile non-comonotonicity or its dual representation as new. A quantitative witness can be a diagnostic, with novelty limited to its use in a new convergence result.

**[S12]** Sally Giuseppe Arcidiacono, Damiano Rossello. Distorted expectiles risk measure and LP formulation. *Statistics & Probability Letters* 226:110496, 2025. [doi:10.1016/j.spl.2025.110496](https://doi.org/10.1016/j.spl.2025.110496). Inspection: Publisher indexed abstract/highlights; Catania IRIS listing of open Creative Commons publisher PDF (983.26 kB); SSRN abstract (10-page preprint, posted 2025-03-08); author ResearchGate listings. Publisher/SSRN attachment and institution access attempts were unsuccessful; no author contact was made. No rare-event Bayes-core limit visible in abstract, but full-text overlap cannot be excluded.

**[S13]** Maicol Ochoa, Ignacio Cascos. Data Depth and Multiple Output Regression, the Distorted M-Quantiles Approach. *Mathematics* 10(18):3272, 2022. [doi:10.3390/math10183272](https://doi.org/10.3390/math10183272). Inspection: Abstract, introduction, section 3 Eq.(4) and Remark 1. Statistical distorted-distribution construction; inspected sections do not study Bayes projection of a fixed distortion core as event mass tends to zero.

**[S14]** Renato Pelessoni, Paolo Vicig, Chiara Corsato. Extending Nearly-Linear Models. *ISIPTA 2019 / Proceedings of Machine Learning Research* 103:82-90, 2019. [Author/full text](https://proceedings.mlr.press/v103/corsato19a/corsato19a.pdf). Inspection: Definitions 2.2-2.3 and section 3.2 framing; natural extensions of VBM to gambles.

**[S15]** Dieter Denneberg. Conditioning (updating) non-additive measures. *Annals of Operations Research* 52:21-42, 1994. [doi:10.1007/BF02032159](https://doi.org/10.1007/BF02032159). Inspection: Publisher abstract and bibliographic information. Full text not inspected; no claim of excluding all classification results in this source.

**[S16]** David Nieto-Barba, Ignacio Montes, Enrique Miranda. The imprecise vertical barrier models for distorting lower probabilities. *International Journal of Approximate Reasoning* 197:109731, 2026. [doi:10.1016/j.ijar.2026.109731](https://doi.org/10.1016/j.ijar.2026.109731). Inspection: Publisher indexed abstract/highlights and DOI. The abstract does not state an all-concave-distortion conditional closure iff or a rare-event expectile limit. Full text uninspected.

**[S17]** Jan Dhaene, Roger J. A. Laeven, Yiying Zhang. Systemic risk: Conditional distortion risk measures. *Insurance: Mathematics and Economics* 102:126-145, 2022. [doi:10.1016/j.insmatheco.2021.12.002](https://doi.org/10.1016/j.insmatheco.2021.12.002). [Author/full text](https://jandhaene.org/wp-content/uploads/2025/10/2021-dhaene-laeven-zhang.pdf). Inspection: Definition 3.1; author manuscript dated 2021-12-05 (35 pages), with author front matter and publisher/institutional metadata independently checked. Publication is January 2022. This is a different conditioning object from Bayesian projection of every measure in a static distortion credal set.

**[S18]** Pu Huang, Dan A. Iancu, Marek Petrik, Dharmashankar Subramanian. Static and Dynamic Conditional Value at Risk. *Working paper cited in S1* 2012. Inspection: S1 reference [32] and companion-paper statement; exact-title and author/institution searches in both search engines; Petrik public publications list and Iancu current faculty/home pages. No separate manuscript or DOI was located. Do not identify this paper with the 2011 four-author arXiv v1 solely from overlapping authors, or treat its failure to appear in searches as evidence of nonexistence. Separate 2011-v1 reading does not close this citation-specific gap.


**[S19]** Rakesh Sarin and Peter P. Wakker. Dynamic Choice and NonExpected Utility. *Journal of Risk and Uncertainty* 17(2):87–119 (1998). [doi:10.1023/A:1007769628257](https://doi.org/10.1023/A:1007769628257). [Author full text](https://personal.eur.nl/wakker/pdfspubld/98.3seqconsjru.pdf). Inspected: Assumption 1.1, Theorem 3.1, Corollary 3.2, Theorem 7.1, and Appendices B and F. The printed article and author list give pages 87–119; the current publisher landing page displays 87–120. Strong-monotonicity and solvability hypotheses are not silently applied to saturated or maximum risks.

# Appendix A. Complete binary-tower rigidity and finite-query results

## 相干风险度量的二元塔检验：统一线性刚性与有限认证边界

### Binary Tower Tests for Coherent Risk: Uniform Linear Rigidity and Limits of Finite Certification

**版本：2026-11-25；研究稿，未投稿、未获外部同行评审。**

本稿研究标准无原子概率空间上、按损失方向约定的风险泛函。所有距离均在 $0\le X\le1$ 上归一化。本文提出的定量问题属于由既有精确分类引出的新扩展；截至本次有界查新，尚未取得作者明示同一精确问题未解的原文证据。

### 摘要

对法则不变相干风险泛函，精确时间一致性与期望、本质上确界之间的关系已有经典分类。本文考虑其定量逆问题：少量结构的条件风险塔偏差，能否控制整个风险算子到这两个极端的距离？

设 $\rho$ 是一族凹畸变风险的上确界，$v(p)=\rho(\operatorname{Ber}(p))$，并定义
$$
 a=\lim_{p\downarrow0}v(p),\qquad A=\sup_{0\le p\le1}(v(p)-p),\qquad d=\min\{A,1-a\}.
$$
证明 $A$ 和 $1-a$ 分别等于 $\rho$ 到期望和本质上确界的完整一致距离。构造三个一参数二层 Bernoulli 塔的单侧残差，其最坏值记为 $S$；二元绝对塔缺陷记为 $D_2$，任意有限分区的完整塔缺陷记为 $D_{\mathrm{all}}$。主结论为
$$
\boxed{S\le D_2^-\le D_2\le D_{\mathrm{all}}\le d\le8S.}
$$
常数不依赖维数、共同 Lipschitz 界或正事件概率下界。完整塔的正向常数 $1$ 最优，误差的线性阶不可改善；二元逆常数的最优值仍在 $[4,8]$ 之间。对 $H$ 层递归，得到 $\min\{1,(H-1)d\}$ 上界及同阶 CVaR 构造。此外，任何在本质上确界风险上几乎处处有限停止的随机 Bernoulli 点值查询算法，都不能统一区分零缺陷与至少 $3/4$ 的缺陷。已知全局 Lipschitz 界时则有有限网格证书和对数查询见证。进一步以连续谱的有限矩补偿证明：任意有界法则的有限确定性精确查询，也不能统一区分任意小正容差的近一致性与严重不一致；但精确零缺陷恰可由一次均匀法则查询识别。任意法则的正容差查询则仍有随机有限认证下界。附录从相干性、法则不变性和 Fatou 性质直接推出同一结论，使一般相干类的覆盖不依赖将 Kusuoka 表示作为新公理。

### Abstract

We study a quantitative inverse form of time consistency for law-invariant coherent risk. On losses in the unit interval, let $d$ be the uniform distance to the nearer of expectation and essential supremum. Three explicit one-parameter families of one-sided Bernoulli tower violations define a quantity $S$. We prove $S\le D_2^-\le D_2\le D_{\mathrm{all}}\le d\le8S$, where $D_{\mathrm{all}}$ ranges over all finite conditioning partitions. No common slope bound or positive lower bound on event probabilities is imposed. The forward constant is sharp and the linear order cannot be improved. Finite-horizon errors are bounded by $\min\{1,(H-1)d\}$, with matching-order examples. Exact finite Bernoulli-value queries cannot uniformly certify consistency, even with randomization and almost surely finite stopping on the maximum-risk functional. A known global Lipschitz bound restores finite certification. A finite-moment compensation argument extends nonidentifiability of positive-tolerance near-consistency to deterministic exact queries of arbitrary bounded loss laws, whereas exact zero consistency is identified by one uniform-law query. With strictly positive response tolerances, randomized finite certification remains impossible even for arbitrary bounded laws. We distinguish these claims from classical classifications and representation results.

### 1. 问题、范围与既有工作

多阶段随机优化中，对终端损失直接评价与逐节点递归评价可能不同。本文固定同一个法则风险泛函，在每个节点作用于相应条件分布；不允许通过改变节点偏好、改变测度或引入路径相关状态来消除差异。风险方向为“损失越大，风险越大”。

精确的期望／本质上确界刚性不是本文的新结论。Kupper–Schachermayer 的分类 [R1]、Shapiro 的有限场景树定理及连续推广 [R2]、Pflug–Pichler 的相关反例与分解讨论 [R6] 已提供直接背景。2026 年的 adapted-law-invariance 研究也包含两期精确分类 [R8]。本文不把“两期已足够”记作贡献。

定量比较亦有重要前作。Iancu–Petrik–Subramanian [R4] 研究静态与动态风险的紧逼近、支配关系及一般有限时域的乘法比较。Xin–Shapiro [R5] 给出嵌套 AVaR 及谱混合的包络界。本文的目标不同：从固定泛函自身的小加法塔缺陷，推出其到两个极端的统一距离；关键是这一逆方向和三个单侧测试族。

指标包络 $v$ 及由谱风险上确界形成的静态结构也已有系统研究 [R3, R7]。二元塔的代数形式与经典 casino/Hosszú 不等式相邻 [R9]。这些事实均作为背景使用。本文声称新增的内容限于定理 4.1 的统一定量链、相应尺度界，以及明确定义的点值查询模型中的认证边界；“尚未检出同一结果”不是对全球文献不存在性的证明。

在运筹学方法层面，Shapiro [R11] 将歧义集的矩形性联系到相干风险分解和多阶段优化，并给出有限均匀场景上的精确排斥结论。本文固定同一法则泛函，讨论所有有限条件分区的统一加法缺陷；并未证明任意歧义集的矩形性距离定理。Delage–Li [R12] 从有限偏好比较构造歧义集并求解稳健优化。本文第 7 节讨论另一环节：即使给予更直接的完整风险值查询，校准数据能否认证该未知偏好在所有未来法则上的递归一致性；不以认证下界替代其优化算法。

查询结论也须与非参数风险辨识区分。Cheng–Coache–Jaimungal [R13] 在已知统一谱密度界下证明有限交互辨识，速率结果再使用 Lipschitz 正则性；这与本文允许零点跳跃且无统一尾部界的类不同。Kratsios–Pesenti–Zimmermann [R14] 从固定有限报价构造满足凸性、现金可加和相应范数 Lipschitz 条件的兼容延拓，明确不处理查询设计；它没有给出同一报价对应近、远两种塔缺陷的结论。谱偏好矩约束优化已有专门工作 [R15]，其矩方法本身不属于本文创新；本次仅核得该文摘要及元数据，未据此排除未读正文中的全部相关引理。

#### 1.1 本文承诺与排除项

承诺覆盖任意非空凹畸变族、其可能不凹的上包络、零点右跳、任意有限条件分区，以及标准无原子空间上的一般法则不变相干 Fatou 风险。允许有限树中有确定性节点；概率为零的边删除。正事件概率不设统一下界；涉及稀有事件的上确界按相应极限理解，不预设极值达到。

本文不确定最优逆常数，不处理无界损失或任意节点变化的风险偏好。所谓“三个测试”始终是三个连续参数族，绝非三个预先固定的数值查询。第 7.1–7.3 节首先研究指标点值查询；二次研究新增的第 7.4–7.7 节明确转向任意有界损失的法则值查询，并区分精确零缺陷、正容差近一致性、确定性算法和随机算法。

### 2. 模型与条件风险

#### 定义 2.1：凹畸变族及风险泛函

令 $\mathcal G\ne\varnothing$。每个 $g\in\mathcal G$ 是从 $[0,1]$ 到 $[0,1]$ 的非减凹函数，满足 $g(0)=0,g(1)=1$，允许在零点右跳。对 $0\le X\le1$，定义
$$
\rho_g(X)=\int_0^1g(\mathbb P[X>z])\,dz,\qquad
\rho(X)=\sup_{g\in\mathcal G}\rho_g(X).
\tag{2.1}
$$
借助现金平移与正齐次性，可一致地扩展到所有有界实损失。若 $X\in[l,h]$，则其值等于 $l+(h-l)\rho((X-l)/(h-l))$，常数变量另按自身数值评价。

每个 $\rho_g$ 及其上确界均单调、现金可加、正齐次、次可加、法则不变，并满足 Fatou 性质。相干性和条件平均的收缩性质在引理 2.3 中落实，而非作为未经说明的额外假设。

#### 定义 2.2：条件提升与完整塔缺陷

令 $\mathcal F$ 由有限个正概率原子组成。在每个原子上，把同一泛函作用于 $X$ 的条件法则，所得简单随机变量记为
$$
Z_\mathcal F=\rho(X\mid\mathcal F).
$$
这里不是对一组不同的节点泛函取上确界，也不要求 $X$ 与该分区独立。定义
$$
D_{\mathrm{all}}(\rho)
=\sup_{\mathcal F,\,0\le X\le1}
\left|\rho(X)-\rho\bigl(\rho(X\mid\mathcal F)\bigr)\right|.
\tag{2.2}
$$
原子为全空间的平凡分区也包括在内。标准无原子空间能实现本文所需的全部有限法则和条件法则。

#### 引理 2.3：平均收缩与基本风险性质

对有限 $\mathcal F$ 和有界损失，
$$
\rho(\mathbb E[X\mid\mathcal F])\le\rho(X),\qquad
|\rho(X)-\rho(Y)|\le\|X-Y\|_\infty.
\tag{2.3}
$$
并且 $\mathbb EX\le\rho(X)\le\operatorname{esssup}X$。

**证明。** 记尾部质量参数为 $\eta$。对 $0<\eta\le1$，令
$$
C_\eta(X)=\inf_{r\in\mathbb R}
\left(r+\eta^{-1}\mathbb E(X-r)_+\right),
\qquad C_0(X)=\operatorname{esssup}X.
$$
其对应畸变为 $g_\eta(p)=\min\{p/\eta,1\}$；当 $\eta=0$ 时取 $g_0(p)=1_{\{p>0\}}$。从分位数或层析积分可得
$$
C_\eta(X)=\int_0^1g_\eta(\mathbb P[X>z])\,dz
\quad(0\le X\le1).
\tag{2.4}
$$
具体地，选择尾部概率跨越 $\eta$ 的阈值 $r$，阈值上下两段积分分别给出 $r$ 和 $\eta^{-1}\mathbb E(X-r)_+$；含原子的边界由阈值处的部分质量补齐。该表达也表明 $C_\eta$ 是相干风险：例如其对偶形式是
$$
C_\eta(X)=\sup\{\mathbb E[WX]:0\le W\le\eta^{-1},\ \mathbb EW=1\},
$$
阈值以上取最大密度、阈值处补足总质量即可证明取等；$\eta=0$ 由本质上确界直接处理。

任一凹畸变是这些尾风险畸变的概率混合：
$$
g(p)=\int_{[0,1]}g_\eta(p)\,\nu_g(d\eta),\qquad
\rho_g(X)=\int_{[0,1]}C_\eta(X)\,\nu_g(d\eta).
\tag{2.5}
$$
这里的混合表示只针对一个给定的一维凹函数，不调用一般风险的 Kusuoka 定理。说明其构造：令 $b=g(0+)$，$h(p)=g(p)-b$（$p>0$），$h(0)=0$。则 $h$ 连续、非减且凹。以其非增右导数 $k$ 的负 Stieltjes 导数构造
$$
\nu_g=b\delta_0+\eta(-dk(\eta))\big|_{(0,1)}
+k(1-)\delta_1.
$$
凹函数的绝对连续积分式与 Tonelli 定理给出
$$
h(p)=pk(1-)+\int_{(0,1)}\min\{p,\eta\}\,(-dk(\eta)).
$$
总质量是 $b+h(1)=1$；零端点项利用 $t k(t)\to0$，该极限来自 $k$ 非增、非负且在零点附近可积。由此得到 (2.5)。

条件 Jensen 不等式给出
$$
\mathbb E(\mathbb E[X\mid\mathcal F]-r)_+
\le\mathbb E(X-r)_+.
$$
逐个 $r$ 比较，再取下确界，得 $C_\eta(\mathbb E[X\mid\mathcal F])\le C_\eta(X)$。最大值分支直接成立；积分并取 $\sup_g$ 得第一式。单调性与现金可加性给出第二式。平凡分区给出 $\rho(\mathbb EX)=\mathbb EX\le\rho(X)$，上界由单调性得到。

每个 $C_\eta$ 的 Fatou 性质可由上述对偶形式和有界收敛证明；非负损失上的 Fatou 引理、现金平移及上确界保留它。这也完成 (2.1) 对整个给定族的风险性质证明。证毕。

#### 2.4 与一般相干风险的关系

经典 Kusuoka 表示在标准无原子空间、$L^\infty$、法则不变、相干且具有 Fatou 性质的条件下，将风险写成 AVaR 概率混合的上确界 [R3]。按本文尾部质量参数转换，即为 (2.1)。例如若原文以置信参数 $\alpha$ 表示，则
$$
g_\mu(p)=\int_{[0,1]}\min\{p/(1-\alpha),1\}\,\mu(d\alpha),
$$
其中 $\alpha=1$ 的被积项解释为 $1_{\{p>0\}}$。

该表示本身不是新结果。附录 A 另从风险公理直接证明本文使用的所有结构性质，并将主结论提升到上述一般相干类。这一直接路线不将 Kusuoka 表示作为额外假设。

### 3. 指标包络与完整算子距离

#### 定义 3.1：包络与两个距离参数

令
$$
v(p)=\rho(\operatorname{Ber}(p))=\sup_{g\in\mathcal G}g(p),
\quad
a=\lim_{p\downarrow0}v(p),\quad
A=\sup_{p\in[0,1]}(v(p)-p),\quad B=1-a,\quad d=\min\{A,B\}.
\tag{3.1}
$$
$v$ 未必凹。先取 $\sup_g$，再取零点极限；不得交换这两个操作。

#### 引理 3.2：包络的可用结构

$v$ 非减，$v(0)=0,v(1)=1,p\le v(p)\le1$，在每个 $[\delta,1]$、$\delta>0$ 上是 $1/\delta$-Lipschitz 的，并满足
$$
v(y+(x-y)p)\ge y+(x-y)v(p)
\quad(0\le y\le x\le1,\ 0\le p\le1),
\tag{3.2}
$$
$$
A\le2\bigl(v(1/2)-1/2\bigr)=2v(1/2)-1.
\tag{3.3}
$$

**证明。** 端点、单调性和 $g\ge\mathrm{id}$ 直接传到上确界。凹函数在 $[\delta,1]$ 上的非负割线斜率不超过 $1/\delta$，统一界也传到上确界，故得到局部连续性。对 $s=x-y<1$，写
$$
y+sp=sp+(1-s)\frac y{1-s}.
$$
凹性及 $g\ge\mathrm{id}$ 给出 $g(y+sp)\ge s g(p)+y$，取上确界即 (3.2)；$s=1$ 时是恒等式。

对 $h_g=g-\mathrm{id}$，凹性、非负性和零端点给出
$$
h_g(t)\le
\begin{cases}2(1-t)h_g(1/2),&t\le1/2,\\
2t h_g(1/2),&t\ge1/2.
\end{cases}
$$
先对 $g$ 再对 $t$ 取上确界，得到 (3.3)。证毕。

#### 命题 3.3：精确算子距离

有
$$
\sup_{0\le X\le1}|\rho(X)-\mathbb EX|=A,\qquad
\sup_{0\le X\le1}|\rho(X)-\operatorname{esssup}X|=B.
\tag{3.4}
$$
所以 $d$ 是 $\rho$ 到集合 $\{\mathbb E,\operatorname{esssup}\}$ 的一致距离。

**证明。** 对任意 $g$，层析积分与 $g(p)-p\le A$ 给出
$\rho_g(X)-\mathbb EX\le A$。取上确界得到同一上界，Bernoulli 损失达到参数上确界。

令 $M=\operatorname{esssup}X$。若 $0< t< M$，则 $\mathbb P[X>t]>0$，且
$$
\rho(X)\ge t\,v(\mathbb P[X>t])\ge ta.
$$
令 $t\uparrow M$ 得 $\rho(X)\ge aM$，故 $M-\rho(X)\le(1-a)M\le B$。反向取正概率 $p\downarrow0$ 的 Bernoulli 损失，差趋于 $1-a$。$M=0$ 直接成立。证毕。

现金平移允许将 (3.4) 等价写在本质振幅不超过 $1$ 的损失上。若改为整个 $\|X\|_\infty\le1$ 单位球，两个距离分别为 $2A,2B$，不可沿用原常数。

### 4. 三个单侧测试与统一刚性

#### 定义 4.0：二元残差及测试族

定义平坦评价减去嵌套评价的残差
$$
R(p,x,y)=v(px+(1-p)y)-v(y)-(v(x)-v(y))v(p),
\tag{4.1}
$$
其中 $p\in[0,1]$、$0\le y\le x\le1$。外层分支概率是 $p$，两个条件成功率分别是 $x,y$。由两点风险公式
$$
\rho(l+(h-l)\operatorname{Ber}(p))=l+(h-l)v(p)
\tag{4.2}
$$
可知 (4.1) 确为真实二层塔的残差。定义
$$
D_2=\sup|R(p,x,y)|,\qquad D_2^-=\sup\max\{0,-R(p,x,y)\}.
\tag{4.3}
$$
记 $q=v(1/2)$。对 $t\in[0,1]$，令 $c=v(t),u=v(t^2),w=v(2t-t^2)$，并定义
$$
L_1(t)=u-c^2,\quad
L_2(t)=w-2c+c^2,\quad
L_3(t)=c-(1-q)u-qw,
\tag{4.4}
$$
$$
S=\sup_{t\in[0,1]}\max\{0,-L_1(t),-L_2(t),-L_3(t)\}.
\tag{4.5}
$$
三个残差分别对应 $(p,x,y)=(t,t,0),(t,1,t),(1/2,2t-t^2,t^2)$。

#### 定理 4.1：统一线性刚性与完整塔控制

对定义 2.1 的任意非空畸变族，
$$
\boxed{S\le D_2^-\le D_2\le D_{\mathrm{all}}\le d\le8S.}
\tag{4.6}
$$
同一结论适用于标准无原子概率空间上的每个实值、法则不变、相干且有 Fatou 性质的 $L^\infty$ 风险泛函。

**证明第一步：三族到距离的逆界。** 精确代数恒等式为
$$
L_3+(1-q)L_1+qL_2=-(2q-1)c(1-c).
\tag{4.7}
$$
每个 $L_i\ge-S$，系数非负且总和为 $2$，所以
$$
(2q-1)c(1-c)\le2S.
\tag{4.8}
$$
若 $a<1/2$，由局部连续性与端点值，存在 $t>0$ 使 $v(t)=1/2$。若 $a=1/2$，令 $t\downarrow0$ 即得到同样不等式。由 (4.8) 得 $2q-1\le8S$，再由 (3.3) 得 $d\le A\le8S$。

若 $a>1/2$，令 $t\downarrow0$，则 $w,c\to a$，因此
$$
L_2(t)\longrightarrow-a(1-a),\qquad S\ge a(1-a).
$$
于是 $d\le B=1-a\le2a(1-a)\le2S$。当 $a=1$ 时直接有 $d=0$，不需要除以零。该分支特别依赖单侧负残差 $L_2$，不能误用正残差 $L_1$ 代替。合并两支即得 $d\le8S$。

**证明第二步：完整条件塔不超过 $A$。** 固定 $X,\mathcal F$，写
$$
F=\rho(X),\quad Z=\rho(X\mid\mathcal F),\quad
m=\mathbb E[X\mid\mathcal F],\quad N=\rho(Z).
$$
对每个条件法则用命题 3.3，得到 $m\le Z\le m+A$。由引理 2.3，
$$
N\le\rho(m)+A\le F+A.
$$
另一方面 $N\ge\mathbb EZ\ge\mathbb EX$，而 $F\le\mathbb EX+A$，所以 $F\le N+A$。故 $|F-N|\le A$。此处没有使用一般可能不成立的 $\mathbb E\rho(X\mid\mathcal F)\le\rho(X)$，也没有交换期望与 $\sup_g$。

**证明第三步：完整条件塔不超过 $B$。** 令 $M=\operatorname{esssup}X$，$M_\mathcal F$ 为各原子上的条件本质上确界。命题 3.3 的证明逐原子给出 $Z\ge aM_\mathcal F$。因此
$$
N\ge a\rho(M_\mathcal F)\ge aF,\qquad F-N\le(1-a)F\le B.
$$
同时 $N\le M,F\ge aM$，故 $N-F\le(1-a)M\le B$。所以 $D_{\mathrm{all}}\le\min\{A,B\}=d$。

每个二元塔属于有限分区塔，每个 $L_i$ 属于二元残差，故其余顺序关系直接成立。一般相干类由附录 A 的直接证明覆盖；也与经典表示 [R3] 一致。证毕。

#### 4.2 不经过完整塔的二元上界核查

为使主证明具有不同的核查路线，令 $z=y+p(x-y)$，$N=(1-v(p))v(y)+v(p)v(x)$。有 $N\ge z$，故 $v(z)-N\le A$。由 (3.2)，
$$
N-v(z)\le(1-v(p))(v(y)-y)+v(p)(v(x)-x)\le A.
$$
对 $B$ 的界：当 $y>0$ 且 $0< p<1$ 时，$v(z),N\in[a,1]$。当 $y=0< x$ 时，令 $r=v(p),s=v(x)$，则
$$
v(px)\in[a,\min(r,s)],\qquad N=rs.
$$
于是 $rs-v(px)\le1-a$，且
$$
v(px)-rs\le\min(r,s)(1-\max(r,s))\le1-a.
$$
端点 $p=0,1$ 及 $x=y=0$ 直接为零。这一核查只使用已证明的包络结构，未假设 $v$ 凹。

#### 推论 4.3：精确分类与近似保证

$S=0$ 当且仅当 $\rho=\mathbb E$ 或 $\rho=\operatorname{esssup}$；这是经典精确分类在当前模型中的定量推论。若 $S\le\varepsilon$，则对两个极端中的至少一个 $\rho_\star$，有
$$
\sup_{0\le X\le1}|\rho(X)-\rho_\star(X)|\le8\varepsilon.
$$
这不要求算法事先知道靠近期望分支还是最大值分支。

### 5. 常数、非凹包络与极限边界

#### 命题 5.1：CVaR 的精确缺陷与线性阶

对 $0<\eta\le1$，取 $g_\eta(p)=\min\{p/\eta,1\}$。则
$$
a=0,\quad A=d=1-\eta,\quad
S=D_2^-=D_2=D_{\mathrm{all}}=d=1-\eta.
\tag{5.1}
$$
**证明。** $v=g_\eta$ 的最大竖直偏差在 $p=\eta$ 取得，等于 $1-\eta$。在第一族取 $t=\eta$，得到 $L_1=\eta-1$。其余由 (4.6) 夹住。证毕。

因此 $D_{\mathrm{all}}\le d$ 的常数 $1$ 最优。令 $\eta\uparrow1$，可知不存在在零点为 $o(\varepsilon)$ 的统一函数代替逆界右侧的线性误差阶。该结论不等于逆常数 $8$ 最优。

#### 命题 5.2：二元逆常数至少为 $4$

取 $g_\varepsilon(t)=t+\varepsilon t(1-t)$，$0<\varepsilon\le1$。则
$$
d=\varepsilon/4,\qquad D_2=\varepsilon(1+\varepsilon)/16.
\tag{5.2}
$$
**证明。** $g_\varepsilon$ 非减且凹，$a=0$，最大竖直偏差为 $\varepsilon/4$。设 $s=x-y$，直接展开得
$$
R=-\varepsilon p(1-p)s\left[(1-s)+\varepsilon(1-x-y)\right].
\tag{5.3}
$$
因为 $0\le y\le1-s$，所以 $1-x-y\in[-(1-s),1-s]$。方括号非负且不超过 $(1+\varepsilon)(1-s)$。再用 $p(1-p),s(1-s)\le1/4$，得绝对值不超过 (5.2)；在 $p=x=1/2,y=0$ 取等。证毕。

因此若 $d\le C_2D_2$ 对整个类成立，则 $C_2\ge4$。本文只得到 $4\le C_2^\ast\le8$。这里讨论的是二元绝对缺陷的最优常数；不得把该区间未经论证地当成 $D_{\mathrm{all}}$ 的最优逆常数结论，也不得把 $S$ 与 $D_2$ 的最优常数混为一谈。

#### 例 5.3：包络可以不凹

令
$$
g_1(p)=\min(2p,1),\qquad
g_2(0)=0,\quad g_2(p)=1/4+3p/4\ (p>0),
$$
并取 $\rho=\max(\rho_{g_1},\rho_{g_2})$。则
$$
v(1/10)=13/40,\quad v(1/5)=2/5,\quad v(3/10)=3/5.
$$
中点值 $2/5$ 小于两端均值 $37/80$，所以 $v$ 不凹。这说明从单个畸变扩展到一般上确界族具有实际内容。

#### 例 5.4：零点极限不能与族上确界交换

令 $g_n(p)=\min(np,1)$。每个 $g_n(0+)=0$，但 $\sup_n g_n(p)=1$ 对所有 $p>0$ 成立，因此包络的 $a=1$。本例也解释了为何无共同端点正则性会使有限查询失效。

### 6. 多层传播与精确模型

#### 定义 6.0：有限时域误差

在深度 $H\ge1$ 的有限场景树上，从终端损失向根逐层应用同一 $\rho$，所得值记为 $N_H(X)$。每条实际存在的边有正概率，允许单子节点；终端损失满足 $0\le X\le1$。定义
$$
\Delta_H(\rho)=\sup_{\text{有限树},\,X}|N_H(X)-\rho(X)|.
\tag{6.1}
$$
深度计算的是风险评价次数；$H=1$ 时递归与平坦评价相同。

#### 定理 6.1：统一时域界与匹配阶

对每个 $H\ge1$，
$$
\Delta_H(\rho)\le\min\{1,(H-1)d\}
\le\min\{1,8(H-1)S\}.
\tag{6.2}
$$
对 $C_\eta$，$0<\eta\le1$，存在有限树使
$$
N_H=1,\qquad \rho(X)=\eta^{H-1},
$$
因而
$$
\Delta_H(C_\eta)\ge1-\eta^{H-1}
=1-(1-d)^{H-1}.
\tag{6.3}
$$
对 $H\ge2$，该下界至少为
$$
(1-e^{-1})\min\{1,(H-1)d\}.
\tag{6.4}
$$

**证明。** 由归纳，根的各子树的嵌套值与该子树终端损失的平坦风险相差不超过 $(H-2)d$。根风险的 $1$-Lipschitz 性质将这一误差原样传递；将子树平坦风险再作用一次根风险，与全局平坦风险的差不超过 $D_{\mathrm{all}}\le d$。加和得 $(H-1)d$；两个数均在 $[0,1]$，又得上界 $1$。基础情形 $H=1$ 为零。

下界令每一层有独立成功概率 $\eta$，终端损失是 $H$ 次全部成功的指示变量。$C_\eta(\operatorname{Ber}(\eta))=1$，所以逐层递归恒为 $1$；全局成功率为 $\eta^H$，平坦风险为 $\eta^{H-1}$。当 $\eta=1$ 时结果为零，理解为确定性树。最后由 $(1-d)^k\le e^{-kd}$ 以及 $1-e^{-u}\ge(1-e^{-1})\min\{1,u\}$ 得 (6.4)。证毕。

所以跨风险类的最坏传播阶是 $\min\{1,(H-1)d\}$。本文没有主张每个具体 $\rho$ 都达到该阶。

#### 命题 6.2：期望与最大值混合的精确时域误差

对 $a\in[0,1]$，设
$$
\rho_a(X)=a\operatorname{esssup}X+(1-a)\mathbb EX.
$$
则
$$
\boxed{\Delta_H(\rho_a)=
\max\{a-a^H,\ (1-a)-(1-a)^H\}.}
\tag{6.5}
$$

**证明。** 写 $b=1-a,M=\operatorname{esssup}X,E=\mathbb EX$。对任意树归纳得到
$$
a^H M+bE\le N_H(X)
\le(1-b^H)M+b^H E.
\tag{6.6}
$$
上界的归纳步使用每个子树的上界、$\max_j M_j\le M$ 和 $\mathbb E M_j\le M$；各系数合并为 $1-b^H$。下界中，至少一个子树有全局最大终端值 $M$，其嵌套值不小于 $a^{H-1}M$；所有子树嵌套值均不小于各自条件期望。根的 $a\max+b\mathbb E$ 因而至少为 $a^H M+bE$。基础 $H=1$ 两边取等。

从 (6.6) 减去平坦值 $aM+bE$，两个方向分别不超过 $a-a^H$ 和 $b-b^H$。为渐近达到第一方向，取独立成功概率 $p$ 的 $H$ 层 AND：
$$
N_H=(a+bp)^H,\qquad \rho_a(X)=a+bp^H.
$$
令 $p\downarrow0$，平坦值减嵌套值趋于 $a-a^H$。为达到第二方向，取 OR：
$$
N_H=1-[b(1-p)]^H,\qquad
\rho_a(X)=1-b(1-p)^H.
$$
嵌套减平坦等于 $(b-b^H)(1-p)^H$，其极限为 $b-b^H$。端点 $a=0,1$ 及 $H=1$ 直接成立。证毕。

这里的精确值是对有限正概率树的上确界，通常由稀有事件极限达到。嵌套混合风险的包络机制及任意时域分析已有前作 [R4–R6]；本命题作为明确的加法尺度校验，不承担主贡献的原创性负荷。

### 7. 有限查询的认证边界

#### 定义 7.0：Bernoulli 点值 oracle

算法在每一步选择 $p\in[0,1]$，精确收到 $v(p)$。可依据此前回答自适应选择，也可使用独立随机种子。策略、停止规则与输出均可测。只要在 $v_\ast(0)=0,v_\ast(p)=1\ (p>0)$ 上几乎处处有限停止即可，不预设统一查询次数上限。未停止的运行记为一个独立输出符号。

该模型覆盖由有限次指标风险调用组成的二元塔实验，不覆盖任意连续分布的风险值查询。

#### 定理 7.1：无端点正则性时的有限查询不可能性

对任意满足定义 7.0 的算法及任意 $\epsilon>0$，存在 $0<\eta\le1/4$，使其在 $v_\ast$ 与 $v_\eta(p)=\min(p/\eta,1)$ 下的输出分布的总变差距离不超过 $\epsilon$。然而
$$
D_2(v_\ast)=D_{\mathrm{all}}(\rho_\ast)=0,\qquad
D_2(v_\eta)=D_{\mathrm{all}}(C_\eta)=1-\eta\ge3/4.
\tag{7.1}
$$
因而不存在统一成功概率严格大于 $1/2$ 的此类二分类算法。

**证明。** 在 $v_\ast$ 上运行算法，固定随机种子后的有限查询中，令 $R$ 为最小正查询值；若没有正查询则置 $R=1$。几乎处处有 $R>0$。由概率测度从上连续性，可以取充分小的固定 $\eta\le1/4$，使 $\mathbb P(R\le\eta)<\epsilon$。

以同一随机种子耦合两个 oracle 的运行。在事件 $R>\eta$ 上，$p=0$ 的回答同为零，而所有正查询均有 $p>\eta$，回答同为一。对查询步数归纳可知，自适应查询、停止时间和输出全部相同。这一事件的概率超过 $1-\epsilon$，所以耦合不等式给出总变差界；另一 oracle 是否在剩余事件上停止不影响结论。

若某二分类算法对两个假设均有统一成功概率至少 $1/2+\gamma$，$\gamma>0$，则“判定为零缺陷”的概率在两个模型下相差至少 $2\gamma$。取 $\epsilon<2\gamma$ 即矛盾。(7.1) 来自命题 5.1 和极端风险的精确塔性质。证毕。

不可能性发生在确切点值模型中，不能归因于数值舍入或统计噪声。反之，若允许查询均匀连续损失的精确风险，最大风险与 $C_\eta$ 已可被区分。第 7.4–7.7 节进一步说明：精确零检测可以变得容易，但近一致性检测及正容差查询具有不同的下界。

#### 命题 7.2：已知 Lipschitz 界的有限网格证书

若已知 $v$ 在 $[0,1]$ 上为 $L$-Lipschitz，取正整数 $m$。在
$$
G_m=\{(p,x,y):p,x,y\in\{0,1/m,\ldots,1\},\ y\le x\}
$$
上计算二元残差的最大绝对值。允许每次点值近似 $\widehat v\in[0,1]$ 具有误差至多 $\xi$，将计算结果记为 $\widehat D_m$。则
$$
\max\{0,\widehat D_m-3\xi\}\le D_2
\le\min\{1,\widehat D_m+3\xi+4L/m\}.
\tag{7.2}
$$
所有必要输入均为 $j/m^2$，故至多 $m^2+1$ 个不同的点值查询足够；枚举开销为 $O(m^3)$，本文不主张该复杂度最优。

**证明。** 对任意合法三元组，把 $x,y$ 向下取整到网格，仍保留 $y\le x$，并把 $p$ 取到距离不超过 $1/m$ 的网格点。混合概率 $z=px+(1-p)y$ 改变不超过 $2/m$，故其 $v$ 值改变不超过 $2L/m$。嵌套表达对 $v(p)$ 的变化至多为该变化本身，对端点值的变化至多为二者最大变化，因此总计不超过另一个 $2L/m$。残差的网格逼近误差至多 $4L/m$。

对噪声，平坦项误差至多 $\xi$；嵌套项中，系数误差与端点值误差各贡献至多 $\xi$，总误差至多 $3\xi$。对绝对值及最大值应用同一界，得到 (7.2)。证毕。

结合定理 4.1，可将 (7.2) 的上端点乘以 $8$ 并截断到 $1$，作为 $d$ 的有限上界。这里的已知 $L$ 正是排除不可见端点陡变的额外信息。

#### 命题 7.3：对数查询的常数因子见证

仍假设已知 $L$，给定 $0<\zeta<1/2$。二分搜索可找到 $t$ 使 $|v(t)-1/2|\le\zeta$。再读取 $v(1/2),v(t^2),v(2t-t^2)$，令
$$
s_t=\max\{0,-L_1(t),-L_2(t),-L_3(t)\}.
$$
则
$$
s_t\le D_2\le d\le\frac{8s_t}{1-4\zeta^2}.
\tag{7.3}
$$
所需精确点值查询不超过
$$
\left\lceil\log_2\frac{L}{2\zeta}\right\rceil+4.
\tag{7.4}
$$

**证明。** 全局 Lipschitz 性与 $v(0)=0$ 给出 $a=0$，故 $d=A$。保持夹住水平 $1/2$ 的区间，执行 $k=\lceil\log_2(L/(2\zeta))\rceil$ 次二分查询，再读最后区间的中点；该点距某个 $v=1/2$ 的点至多 $2^{-k-1}$，值误差至多 $\zeta$。额外三个值给出 (7.4)，重复点可复用。

由 (4.7)，
$$
2s_t\ge(2q-1)c(1-c)\ge A(1/4-\zeta^2),
$$
即 (7.3) 的右界；左界来自定义和主定理。证毕。

两个正向结果分别给出可控加法误差的网格证书与查询较少的乘法见证。它们需要已知正则性，与定理 7.1 的无统一正则性结论不冲突。

#### 命题 7.4：任意法则精确 oracle 下，零缺陷单查询可判

现在允许查询任意 $[0,1]$ 上概率法则的精确风险值。令 $U$ 服从 $[0,1]$ 均匀分布，$r=\rho(U)$。则
$$
\frac A2\le r-\frac12\le A,\qquad
D_{\mathrm{all}}=0\ \Longleftrightarrow\
r\in\{1/2,1\}.
\tag{7.5}
$$

**证明。** 对 $p\in(0,1)$，按最高 $p$ 分位事件划分，条件均值的两个取值是 $(1-p)/2$ 与 $1-p/2$。由条件平均收缩，
$$
r\ge\rho(\mathbb E[U\mid\mathcal F_p])
=\frac12+\frac12(v(p)-p).
$$
对 $p$ 取上确界给出左界，命题 3.3 给出右界。所以 $r=1/2$ 当且仅当 $A=0$，亦即 $\rho=\mathbb E$。

又有逐点界 $U\le(1-p)+p1_{\{U>1-p\}}$，因而
$$
r\le1-p+p\,v(p).
$$
若 $r=1$，则每个 $p>0$ 均有 $v(p)=1$，故 $a=1$ 且 $\rho=\operatorname{esssup}$；逆向显然。最后由定理 4.1 的精确分类得 (7.5)。证毕。

这一结果依赖精确实数比较，不能据此宣称有稳定的有限精度零检测器。尤其 $C_\eta(U)=1-\eta/2\to1$，但其缺陷趋于 $1$。

#### 引理 7.5：有限连续矩的正密度补偿

令 $\phi:[0,1]\to\mathbb R^k$ 连续，$\lambda$ 为区间上的均匀概率测度，记
$$
m=\int\phi\,d\lambda,\quad y(\eta)=\phi(\eta)-m,\quad
V=\operatorname{span}\{y(\eta):0<\eta\le1\},\quad
\Gamma=\int y(\eta)y(\eta)^\mathsf T\,d\lambda(\eta).
$$
对 $V$ 中充分小的向量 $b$，存在连续密度 $w_b\ge1/2$，满足
$$
\int w_b\,d\lambda=1,\qquad
\int\phi\,w_b\,d\lambda=m+b.
\tag{7.6}
$$

**证明。** $V$ 有限维，因而闭；由连续性 $y(0)\in V$。若 $V=\{0\}$，则只能有 $b=0$，取 $w_b=1$。否则，$\Gamma$ 将 $V$ 映到 $V$，且在 $V$ 上正定。事实上，对非零 $h\in V$，若
$$
\langle h,\Gamma h\rangle=\int\langle h,y(\eta)\rangle^2\,d\lambda=0,
$$
连续性和 $\lambda$ 的全支撑性强迫 $\langle h,y(\eta)\rangle=0$ 对所有 $\eta$ 成立，与 $h\in V\setminus\{0\}$ 矛盾。

令 $h_b=\Gamma_V^{-1}b$，定义
$$
w_b(\eta)=1+\langle h_b,y(\eta)\rangle.
$$
由于 $y$ 有界且 $h_b\to0$，当 $b$ 充分小时 $w_b\ge1/2$。由 $\int y\,d\lambda=0$ 得密度积分为一，而
$$
\int\phi\langle h_b,y\rangle\,d\lambda
=\Gamma h_b=b.
$$
由此得 (7.6)。证毕。该引理是有限维矩补偿工具；不将其线性代数本身单独宣称为新发现。

#### 定理 7.6：任意有界法则的精确有限查询不能统一检测近一致性

固定 $0<\delta\le1/16$，定义谱风险
$$
\rho_0(X)=(1-\delta)\operatorname{esssup}X
+\delta\int_0^1 C_\eta(X)\,d\eta.
\tag{7.7}
$$
则 $d(\rho_0)=\delta$，因而 $D_{\mathrm{all}}(\rho_0)\le\delta$。

对任何在 $\rho_0$ 上经过有限次查询后停止的确定性自适应算法，即使它可选择任意 $[0,1]$ 上概率法则并取得精确风险值，仍存在另一个单谱风险 $\rho_1$，使所有查询回答及最终输出完全相同，但
$$
D_2(\rho_1)\ge97/128>3/4.
\tag{7.8}
$$
因此，此模型不能在整个风险类上始终正确地区分 $D_{\mathrm{all}}\le\delta$ 与 $D_2\ge3/4$。本定理没有声称随机精确法则查询也有同样下界。

**证明。** $\rho_0$ 的畸变在 $p>0$ 时为
$$
v_0(p)=1-\delta+\delta\,p(1-\log p),
$$
在零点取零。所以 $a_0=1-\delta$、$B_0=\delta$、$A_0\ge1-\delta\ge\delta$，得 $d_0=\delta$。

在 $\rho_0$ 上运行算法，记录其有限查询损失法则 $X_1,\ldots,X_k$。定义
$$
\phi(\eta)=(C_\eta(X_1),\ldots,C_\eta(X_k)),\quad 0\le\eta\le1,
$$
其中 $\phi(0)$ 使用各损失的本质上确界。对有界损失，尾部均值在正 $\eta$ 上连续，并在 $\eta\downarrow0$ 时趋于本质上确界，故 $\phi$ 连续。记 $m,V,\Gamma$ 如引理 7.5。

对充分小的 $\varepsilon>0$，令
$$
b_\varepsilon=\frac{1-\delta}{\delta}\bigl(\phi(0)-\phi(\varepsilon)\bigr).
$$
由于 $V$ 闭且包含所有 $\phi(\eta)-m$，有 $b_\varepsilon\in V$，并且 $b_\varepsilon\to0$。取同时满足 $\varepsilon\le1/16$ 和引理正密度条件的 $\varepsilon$，以引理得到的概率密度 $w_\varepsilon$ 定义
$$
\rho_1(X)=(1-\delta)C_\varepsilon(X)
+\delta\int_0^1 C_\eta(X)w_\varepsilon(\eta)\,d\eta.
\tag{7.9}
$$
这仍是单个合法凹畸变对应的相干风险。对每个已查询的 $X_i$，其风险向量为
$$
(1-\delta)\phi(\varepsilon)+\delta(m+b_\varepsilon)
=(1-\delta)\phi(0)+\delta m,
$$
正好等于 $\rho_0$ 的回答。按查询顺序归纳，自适应算法在 $\rho_1$ 上提出同一查询、在同一步停止并给出同一输出。

另一方面，$\rho_1$ 的混合测度在 $\eta=0$ 无原子。由支配收敛，其指标畸变的零点右极限为零。无需计算完整畸变，只取 $t=\varepsilon$，便有
$$
v_1(\varepsilon)\ge1-\delta,\qquad
v_1(\varepsilon^2)\le(1-\delta)\varepsilon+\delta.
$$
第一族的负残差因此满足
$$
D_2(\rho_1)\ge-L_1(\varepsilon)
\ge(1-\delta)^2-\delta-(1-\delta)\varepsilon
\ge\frac{97}{128}.
$$
最后一步在 $0<\delta,\varepsilon\le1/16$ 上取最小值。$k=0$ 时取任意均匀密度即可完成同样构造。证毕。

关键在于：基准风险的少量连续谱质量为任意有限查询提供了精确矩补偿空间。新模型不是仅“数值上接近”基准，而是在完整有限自适应轨迹上逐次相等。因此定理 7.6 比指标查询的端点遮蔽更强；它的分类承诺也从精确零改为任意给定的正容差近一致性，与命题 7.4 不矛盾。

这一困难与允许最大风险原子密切相关，不能笼统改写为“所有非参数谱风险都无法有限辨识”。例如若事先知道 $a=0$，则 $d=A$，命题 7.4 已给出单次均匀法则查询的两倍因子距离证书
$$
r-\frac12\le d\le2r-1.
\tag{7.10}
$$

#### 定理 7.7：任意有界法则的正容差查询，随机有限认证仍不可能

算法每次提出一对 $(\mu,\tau)$，其中 $\mu$ 是 $[0,1]$ 上的概率法则，$\tau>0$ 是算法自行选择的容差；oracle 可返回任意满足 $|z-\rho(\mu)|\le\tau$ 的数值。策略、停止规则及输出可测。假设它在本质上确界风险、且 oracle 每次返回精确本质上确界时几乎处处有限停止。

则对任意 $\epsilon>0$，存在 $0<\eta\le1/4$ 及一个对 $C_\eta$ 合法的回答规则，使算法在这两个模型下的输出分布总变差距离不超过 $\epsilon$，但真实缺陷分别为零和至少 $3/4$。所以不存在对所有合法容差回答都统一成功概率严格大于 $1/2$ 的此类随机有限认证器。未停止的运行记为独立输出符号；基准不停止的零概率种子上的事件可任意定义，零次查询时的条件交集解释为全事件。

**证明。** 在最大风险的精确回答规则下运行算法。对每个随机种子的有限轨迹，记查询为 $(\mu_j,\tau_j)$、本质上确界为 $M_j$。每个固定有界法则都满足 $C_\eta(\mu_j)\uparrow M_j$（$\eta\downarrow0$），而每个 $\tau_j>0$。因此事件
$$
K_\eta=\{M_j-C_\eta(\mu_j)\le\tau_j
\text{ 对该有限轨迹的全部 }j\text{ 成立}\}
$$
随 $\eta\downarrow0$ 递增到概率一的事件。可取固定 $\eta\le1/4$ 使 $\mathbb P(K_\eta)>1-\epsilon$。

对 $C_\eta$ 定义如下合法 oracle：若当前查询满足 $M(\mu)-C_\eta(\mu)\le\tau$，回答 $M(\mu)$；否则回答精确的 $C_\eta(\mu)$。这些映射是可测的；可把概率法则置于 $[0,1]$ 上弱拓扑的标准 Borel 空间，尾部均值及支持上端点均为 Borel 函数。以同一随机种子耦合，在 $K_\eta$ 上，两个运行每一步的回答、下一查询和停止输出均相同。故输出总变差距离不超过 $\epsilon$。即使算法可将容差选得任意小，只要每次仍严格为正，该论证不变。最后用命题 5.1 和定理 7.1 的二分类论证结束证明。证毕。

这里的误差模型是确定的有界容差保证，未假设独立噪声、已知噪声分布或固定机器精度；不把此结论外推到那些不同实验模型。

#### 7.8 查询能力的精确分界

| 可获得的信息 | 分类或估计目标 | 已证明结论 |
|---|---|---|
| Bernoulli 风险精确点值，可随机自适应 | 零缺陷与至少 $3/4$ | 在最大风险上几乎处处有限停止仍不可能统一可靠分类 |
| 任意有界法则的精确风险值 | 精确零缺陷 | 一次均匀法则查询足够 |
| 任意有界法则的精确风险值，确定性算法 | 不超过 $\delta$ 与至少 $3/4$ | 对每个 $0<\delta\le1/16$，有限查询不能始终正确分类 |
| 任意有界法则、每次严格正容差，可随机自适应 | 零缺陷与至少 $3/4$ | 对所有合法有界误差回答不存在统一可靠的有限分类 |
| 已知全局 Lipschitz 界的指标点值 | 定量缺陷与算子距离 | 有限网格加法证书及对数查询常数因子见证 |

### 8. 结果解释、限制与可复现性

主定理将经典零误差刚性提升为统一误差控制。它同时处理非共单调相干风险的上确界结构、零点跳跃及全部有限条件分区；本文使用的检测结构是三个明确参数族的单侧偏差，未证明测试族数量最少。另一方面，存在参数见证并不意味着可由有限黑盒查询统一找到它：任意小的正事件概率正是两者之间的障碍。

二次研究进一步区分了“极端风险的精确识别”与“近一致性的稳健认证”。任意法则精确查询能一次识别零缺陷，却不能由有限个确定性风险报价统一认证近一致性；如果每个报价只保证严格正容差，随机查询的零检测也失去统一可靠性。定理 7.6 的连续谱补偿提供了对任意有限法则查询的精确不可辨识构造，而非仅对某个有限测试集作数值反例。

本稿仍有清楚的未解边界。二元逆常数最优值未知，单侧三族常数可能不同；无限时域、无界损失、节点相关风险均不在范围。任意法则精确查询下的随机近一致性下界尚未证明，也未给出受限参数族中的最优查询复杂度。本文未报告真实投资、监管、通信系统或控制部署的经验效果。

复现目录提供精确有理数与符号恒等式检查，包括 (4.7)、(5.3)、CVaR 极值、非凹包络实例和 mean-max 有限树值。它们用于发现转写和代数错误，不替代对无穷函数类、全部分区、随机算法量词和极限的书面证明。

### 附录 A：从相干风险公理直接证明一般性

本附录不使用 Kusuoka 表示。令 $\rho:L^\infty\to\mathbb R$ 在标准无原子概率空间上法则不变、相干，并有 Fatou 性质；按损失方向单调。正齐次性给出 $\rho(0)=0$，现金可加性给出 $\rho(c)=c$。

#### 引理 A.1：条件平均收缩的直接证明

对有限正概率分区 $\mathcal F$，在每个原子 $E_j$ 上构造条件独立同分布的序列 $X_1,X_2,\ldots$，各自条件法则等于 $X\mid E_j$。标准无原子条件空间可承载独立均匀序列，再用相应条件分位数变换实现这些副本；这不要求副本与原来的 $X$ 共同独立。拼接各原子后，每个 $X_i$ 的无条件法则与 $X$ 相同。

由相干性与法则不变性，
$$
\rho\left(\frac1n\sum_{i=1}^nX_i\right)
\le\frac1n\sum_{i=1}^n\rho(X_i)=\rho(X).
$$
每个条件空间上强大数律成立，有限个原子拼接后，样本平均几乎处处收敛到 $\mathbb E[X\mid\mathcal F]$，并具有共同本质上界。Fatou 性质给出
$$
\rho(\mathbb E[X\mid\mathcal F])
\le\liminf_n\rho\left(\frac1n\sum_iX_i\right)\le\rho(X).
\tag{A.1}
$$
这一步使用的是有界随机变量的强大数律及标准无原子空间上的条件副本实现；这些概率构造是论证的一部分，不能省略为额外风险公理。

#### 引理 A.2：一般指标函数的结构

定义 $v(p)=\rho(\operatorname{Ber}(p))$。利用同一均匀变量上的嵌套事件可得 $v$ 非减；平凡分区的 (A.1) 给出 $v(p)\ge p$。

取外层概率 $p$，在两分支内构造成功率分别为 $x,y$ 的 Bernoulli 损失 $B$。其总体成功率为 $z=y+(x-y)p$，条件均值为 $y+(x-y)\operatorname{Ber}(p)$。由 (A.1)、现金可加性与正齐次性，
$$
v(z)\ge y+(x-y)v(p).
\tag{A.2}
$$
这正是 (3.2)。若 $0< r< s\le1$，取外层概率 $s$、端点 $x=r/s,y=0$，则
$$
v(r)\ge(r/s)v(s),\qquad
0\le v(s)-v(r)\le(s-r)/s.
$$
因此 $v$ 在 $[\delta,1]$ 上局部 Lipschitz，零点右极限存在。

若 $t\le1/2$，在 (A.2) 中取 $p=t,x=1,y=(1/2-t)/(1-t)$；若 $t\ge1/2$，取 $p=t,x=1/(2t),y=0$。分别得到
$$
v(t)-t\le2(1-t)(v(1/2)-1/2),\qquad
v(t)-t\le2t(v(1/2)-1/2).
$$
所以 (3.3) 对一般相干风险直接成立，无需假设包络凹性。

#### 引理 A.3：一般风险的精确距离

对 $0\le X\le1$，令
$$
X_n=\frac1n\sum_{k=1}^n1_{\{X\ge k/n\}}.
$$
有 $\|X-X_n\|_\infty\le1/n$。相干性给出
$$
\rho(X_n)\le\frac1n\sum_{k=1}^n v(\mathbb P[X\ge k/n])
\le\mathbb EX_n+A.
$$
由单调性、现金可加性得到的 $1$-Lipschitz 性，令 $n\to\infty$ 得 $\rho(X)\le\mathbb EX+A$。另一方面 (A.1) 的平凡分区给出 $\rho(X)\ge\mathbb EX$，而 Bernoulli 损失达到距离的上确界。

到本质上确界的距离完全沿用命题 3.3 的指标下界证明，不依赖表示。两点法则公式、(A.1)、(A.2)、局部连续性和这两个距离公式，已包含定理 4.1 全部前提。后续多层、查询和正则性定理的证明因此逐字适用于一般类。这完成一般相干覆盖的直接证明。

### 参考文献

- **[R1]** M. Kupper and W. Schachermayer (2009). Representation Results for Law Invariant Time Consistent Functions. *Mathematics and Financial Economics* 2(3):189–210. DOI: [10.1007/s11579-009-0019-9](https://doi.org/10.1007/s11579-009-0019-9). [作者稿](https://www.mat.univie.ac.at/~schachermayer/pubs/preprnts/prpr0138.pdf)，Theorem 1.10、Remark 1.12。
- **[R2]** A. Shapiro (2012). Time consistency of dynamic risk measures. *Operations Research Letters* 40(6):436–439. DOI: [10.1016/j.orl.2012.08.007](https://doi.org/10.1016/j.orl.2012.08.007). [作者稿](https://optimization-online.org/wp-content/uploads/2012/01/3306.pdf)，Theorem 2.1、§3。
- **[R3]** A. Shapiro (2013). On Kusuoka Representation of Law Invariant Risk Measures. *Mathematics of Operations Research* 38(1):142–152. DOI: [10.1287/moor.1120.0563](https://doi.org/10.1287/moor.1120.0563). [作者稿](https://optimization-online.org/wp-content/uploads/2011/09/3164.pdf)，§1、式 (1.10)。原始表示见 S. Kusuoka (2001), *Advances in Mathematical Economics* 3:83–95，DOI [10.1007/978-4-431-67891-5_4](https://doi.org/10.1007/978-4-431-67891-5_4)；[同作者 RIMS 版本](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1215-14.pdf) p159 Theorem 4。
- **[R4]** D. A. Iancu, M. Petrik and D. Subramanian (2015). Tight Approximations of Dynamic Risk Measures. *Mathematics of Operations Research* 40(3):655–682. DOI: [10.1287/moor.2014.0689](https://doi.org/10.1287/moor.2014.0689). [作者稿](https://marek.petrik.us/pub/Iancu2014.pdf)，§3.4 Theorem 5、§4.3 Theorem 9。任意有限时域已经包含在前作中。
- **[R5]** L. Xin and A. Shapiro (2012). Bounds for nested law invariant coherent risk measures. *Operations Research Letters* 40:431–435. DOI: [10.1016/j.orl.2012.09.002](https://doi.org/10.1016/j.orl.2012.09.002). [作者托管刊版](https://bpb-us-e1.wpmucdn.com/sites.gatech.edu/dist/4/1470/files/2021/03/ORL-Xin2012.pdf)，Propositions 3.2、4.2。
- **[R6]** G. Ch. Pflug and A. Pichler (2016). Time-Consistent Decisions and Temporal Decomposition of Coherent Risk Functionals. *Mathematics of Operations Research* 41(2):682–699. DOI: [10.1287/moor.2015.0747](https://doi.org/10.1287/moor.2015.0747). [作者稿](https://optimization-online.org/wp-content/uploads/2012/05/3482.pdf)，§7.2、Figure 3。
- **[R7]** C. Fröhlich and R. C. Williamson (2024). Risk Measures and Upper Probabilities: Coherence and Stratification. *Journal of Machine Learning Research* 25. [刊物全文](https://www.jmlr.org/papers/volume25/22-0641/22-0641.pdf)，§4.8 的 fundamental function 及其静态分层。
- **[R8]** M. Beiglböck, S. Pesenti and M. Sylvestre (2026). Adapted Law Invariance and Time-Consistent Dynamic Risk Measures. [arXiv:2607.04392v2](https://arxiv.org/html/2607.04392v2)，Theorem 2.15。此处使用的是 2026-08-12 的预印本版本，未将其称为已发表刊物论文。
- **[R9]** W. Fechner (2025; online 2024). Jensen and Hosszú Meet in a Casino. A Case Study of Two Functional Inequalities in Gambling Theory. *Results in Mathematics* 80, article 4. DOI: [10.1007/s00025-024-02321-1](https://doi.org/10.1007/s00025-024-02321-1). [刊物全文](https://link.springer.com/article/10.1007/s00025-024-02321-1)，式 (1)、Theorem 1 的经典 casino inequality。
- **[R10]** T. R. Bielecki, I. Cialenco and H. Liu (2025; online 2024). Time consistency of dynamic risk measures and dynamic performance measures generated by distortion functions. *Stochastic Models* 41(2):180–207. DOI: [10.1080/15326349.2024.2353045](https://doi.org/10.1080/15326349.2024.2353045). [作者预印本 v2](https://arxiv.org/pdf/2309.02570)，§4、Theorem 4.6。不同弱时间一致性方向与本文的定量缺陷应分别理解。
- **[R11]** A. Shapiro (2016). Rectangular Sets of Probability Measures. *Operations Research* 64(2):528–541. DOI: [10.1287/opre.2015.1466](https://doi.org/10.1287/opre.2015.1466). [作者稿](https://optimization-online.org/wp-content/uploads/2014/10/4613.pdf)，Definition 2.1、Theorems 2.1–2.3、Proposition 3.3、§5。
- **[R12]** E. Delage and J. Y.-M. Li (2018; online 2017). Minimizing Risk Exposure When the Choice of a Risk Measure Is Ambiguous. *Management Science* 64(1):327–344. DOI: [10.1287/mnsc.2016.2593](https://doi.org/10.1287/mnsc.2016.2593). [作者稿](https://optimization-online.org/wp-content/uploads/2015/01/4760.pdf)，§3、Propositions 3.4/3.9；官方卷期为 2018 年，在线日期为 2017-01-03。
- **[R13]** Z. Cheng, A. Coache and S. Jaimungal. Eliciting Risk Aversion with Inverse Reinforcement Learning via Interactive Questioning. [arXiv:2308.08427v2](https://arxiv.org/pdf/2308.08427v2)，arXiv 版本日期 2025-12-24，PDF 标示日期 2025-12-25；Assumptions 4.1/4.5、Theorems 4.2/4.6、Assumption 6.1。此处引用预印本，不记作已发表旗舰论文。
- **[R14]** A. Kratsios, S. M. Pesenti and P. Zimmermann (2026). Reconstructing risk preferences from data. [arXiv:2611.27692v1](https://arxiv.org/pdf/2611.27692v1)，arXiv 提交日期 2026-11-20，PDF 标示日期 2026-11-23；引言、Theorems 2.4/2.6、Corollary 2.8、§2.3。
- **[R15]** S. Guo and H. Xu (2022; online 2021). Robust spectral risk optimization when the subjective risk aversion is ambiguous: a moment-type approach. *Mathematical Programming* 194:305–340. DOI: [10.1007/s10107-021-01630-5](https://doi.org/10.1007/s10107-021-01630-5). 本次仅核查[官方摘要及元数据](https://link.springer.com/article/10.1007/s10107-021-01630-5)，未取得全文；不将其他 Wang–Xu 作者稿误当本文全文。



# Appendix B. Complete sharp propagation and common-extreme synchronization results

## Sharp propagation of coherent risk across scenario trees

Repeated evaluation of a law-invariant coherent risk functional on a scenario tree can disagree with one evaluation of the terminal loss. We give a sharp envelope over all admissible risk functionals within a given uniform distance from expectation or essential supremum. We also allow preferences to vary across layers and nodes. Two directed, locally computable certificates follow from retaining common transition mass and retaining the maximum loss along a path, respectively. For a fixed sequence of stagewise risk functionals, small disagreement on all trees forces all stages to be close to the same extreme. Small distances to individually chosen extremes allow a disagreement arbitrarily close to one.

### 1. Model and statements

Let each risk functional $\rho$ act on $L^\infty$ of a standard atomless probability space. It is finite, normalized, law invariant, monotone in losses, translation equivariant, positively homogeneous, subadditive, and has the Fatou property for bounded almost surely convergent sequences. Thus it acts on every bounded probability law. Write
\[
A(\rho)=\sup_{0\le X\le1}(\rho(X)-\mathbb EX),\quad
a(\rho)=\inf_{p>0}\rho(\operatorname{Ber}(p)),\quad
B(\rho)=1-a(\rho),\quad d(\rho)=\min\{A(\rho),B(\rho)\}.
\]
Then $A,B$ are the uniform distances to expectation and essential supremum, respectively.

A scenario tree is finite, with finitely many nodes and finitely many children at each interior node. Its depth is $H\ge1$, all existing edges have positive conditional probability, and every interior node is assigned a risk functional $\rho_v$. One-child nodes are permitted and may be used to extend all terminal paths to depth $H$. A terminal loss $X$ lies in $[0,1]$. Denote the bottom-up nested value by $N(X)$ and the root functional evaluated directly on the terminal law by $F(X)=\rho_o(X)$.

**Theorem 1.** Let $A_h=\max_{v\ {\rm at\ stage}\ h}A(\rho_v)$ and $a_h=\min_{v\ {\rm at\ stage}\ h}a(\rho_v)$, where the root is stage one. For any such tree and loss,
\[
\begin{split}
N(X)-F(X)&\le
\min\!\left\{1-a_1,\ 1-\prod_{h=2}^H(1-A_h)\right\},\\
F(X)-N(X)&\le
\min\!\left\{A_1,\ 1-\prod_{h=2}^H a_h\right\}.
\end{split}
\tag{1}
\]
The proof gives tighter certificates for the individual tree. The two product terms are sharp over the indicated stagewise envelopes. More precisely, for any $A_1,\ldots,A_H < 1$ the upper product term is achieved with $\rho_h$ equal to CVaR of tail mass $1-A_h$. For any specified $a_2,\ldots,a_H\in[0,1]$, the lower product term is approached with a maximum at the root and conditional mean–maximum mixtures downstream.

**Corollary 2.** Suppose that the same $\rho$ is used everywhere, and let $\Delta_H(\rho)=\sup_{T,\,0\le X\le1}|N(X)-\rho(X)|$. For each $d_0\in[0,1]$,
\[
\sup_{d(\rho)\le d_0}\Delta_H(\rho)=1-(1-d_0)^{H-1}.
\tag{2}
\]
At $H=1$ the value is zero. For $d_0 < 1$ the supremum is attained by CVaR, on a finite binary tree if $0 < d_0 < 1$.

**Theorem 3.** Suppose $H\ge2$ and one risk functional $\rho_h$ is specified per stage, with arbitrary scenario trees allowed. Let $\Delta=\sup_{T,X}|N(X)-\rho_1(X)|$. There exists a single functional $\rho_\star\in\{\mathbb E,\operatorname{esssup}\}$ such that
\[
\max_{1\le h\le H}\sup_{0\le X\le1}|\rho_h(X)-\rho_\star(X)|\le17\Delta .
\tag{3}
\]
Conversely, if the distance to a common extreme is at most $\epsilon\in[0,1]$ at all stages, then $\Delta\le1-(1-\epsilon)^{H-1}$. Different extremes at different stages give no nontrivial bound based solely on those individual distances.

### 2. Finite envelopes

For every finite partition $\mathcal F$ one has $\rho(\mathbb E[X\mid\mathcal F])\le \rho(X)$. To see this, construct conditionally independent copies of $X$ on each positive-probability atom of $\mathcal F$ using its atomless probability space. The unconditional laws are all the law of $X$. Convexity bounds the risk of their average by $\rho(X)$, and the conditional strong law and Fatou property give the assertion. The trivial partition gives $\rho(X)\ge\mathbb EX$. Monotonicity gives $\rho(X)\le\operatorname{esssup}X$. On unit losses $\rho(X)\ge a(\rho)\operatorname{esssup}X$ by testing $X\ge t\mathbf1_{\{X>t\}}$ and taking $t$ up to the essential supremum. Applying this bound to rare Bernoulli losses shows that the uniform distance to the maximum is exactly $1-a(\rho)$.

For a node with child law $p_v$, the function of finitely many child values is sublinear, monotone and translation equivariant. The finite-dimensional supporting-hyperplane theorem gives a compact convex probability envelope $Q_v$ such that
\[
\rho_v(x)=\max_{q_v\in Q_v}q_v\cdot x .
\]
Indeed any supporting linear functional is nonnegative by monotonicity and has mass one by translation equivariance. The nominal vector $p_v$ belongs to $Q_v$ because $\rho_v(x)\ge p_v\cdot x$. For each $q_v\in Q_v$,
\[
\|q_v-p_v\|_{\mathrm{TV}}=\max_{S}(q_v(S)-p_v(S))\le A(\rho_v).
\tag{4}
\]
Fresh choices at each node give the terminal product-law envelope $\mathcal R_T$. Maximizing the expected terminal loss by backward induction gives $N(X)=\max_{Q\in\mathcal R_T}E_QX$. The set $\mathcal R_T$ is compact by continuity of products and convex because the conditional law of a mixture at each visited node is a mixture of its component conditionals. At an unvisited node one may choose any permitted kernel.

### 3. The two directions

#### Change in probability below the root

For a given $Q\in\mathcal R_T$, keep its root kernel and replace every downstream kernel with the nominal one. Call the resulting terminal law $Q'$ and let $m_i$ be the nominal conditional mean loss under root child $i$. Then
\[
E_{Q'}X=\sum_i q_{o,i}m_i\le \rho_o(m)\le \rho_o(X).
\tag{5}
\]
The last inequality is the conditional averaging property. Along synchronized paths in the two laws, couple each conditional pair of child laws with common mass $\min(p_{v,i},q_{v,i})$ on child $i$. Both marginals of this coupling are the required transition laws. If paths differ, their continuations can be coupled arbitrarily. With leaves assigned $g_v=1$, define for nonroot interior nodes
\[
g_v=\min_{q_v\in Q_v}\sum_i\min(p_{v,i},q_{v,i})g_i .
\tag{6}
\]
Induction shows that the probability that the two paths agree at the terminal leaf is at least $\min_{q_o\in Q_o}\sum_iq_{o,i}g_i$. For losses between zero and one the resulting certificate is
\[
N(X)-F(X)\le1-\min_{q_o\in Q_o}\sum_i q_{o,i}g_i.
\tag{7}
\]
This bound can be evaluated node by node from the envelopes. In (6) the weighted sum of minima is the minimum of finitely many affine forms, obtained by deciding for each child which of its two terms to use. Taking the minimum over the envelope requires only its support values in those directions.

By (4), $\sum_i\min(p_{v,i},q_{v,i})\ge1-A(\rho_v)$. Thus (7) gives the first product in (1). Also $F(X)\ge a_1\max X$ and $N(X)\le\max X$, giving the other bound in that direction.

#### Retaining a subtree maximum

For an edge $v\to i$, write $\theta_{vi}=\max_{q_v\in Q_v}q_{v,i}=\rho_v(\operatorname{Ber}(p_{v,i}))$. Set $s_v=1$ at leaves and $s_v=\min_i\theta_{vi}s_i$ at each nonroot interior node. If $M_v$ is the largest terminal loss below $v$, its recursively evaluated value is at least $s_vM_v$. Indeed a child attaining the largest terminal loss can be assigned mass $\theta_{vi}$ by a permissible kernel, and all other child values are nonnegative. The flat root value obeys $F(X)\le\rho_o((M_i)_i)$ by monotonicity. The nested root value is at least $\rho_o((s_iM_i)_i)$. Subadditivity yields
\[
F(X)-N(X)\le \rho_o((1-s_i)_i)
=1-\min_{q_o\in Q_o}\sum_iq_{o,i}s_i.
\tag{8}
\]
Each $\theta_{vi}\ge a(\rho_v)$, giving the second product in (1). The root also satisfies $F(X)\le\mathbb EX+A_1$ and the nested evaluation is at least $\mathbb EX$, completing the proof.

The certificates apply to two trees with the same terminal probability space and the same root functional, even if their intermediate partitions differ. If $(U_T,L_T)$ and $(U_{T'},L_{T'})$ bound the respective directed errors, then $N_T(X)-N_{T'}(X)\le U_T+L_{T'}$. They also bound optimization error for replacing a flat criterion with its nested version. If the bounds hold on the entire feasible family of losses, a minimizer under the nested criterion has flat regret at most $U_T+L_T$, by comparing its nested value and that of a flat minimizer.

For given full envelopes there is also an exact description of the worst directed error. For compact convex probability envelopes $C,D$ on a common finite space, let $h_C,h_D$ be their support functions. Then
\[
\sup_{0\le X\le1}(h_C(X)-h_D(X))
=\max_{q\in C}\min_{r\in D}\|q-r\|_{\mathrm{TV}} .
\tag{9}
\]
For each fixed $q$, finite-dimensional minimax interchanges $\max_{X\in[0,1]^L}$ and $\min_{r\in D}$ in $(q-r)\cdot X$. Maximizing this linear expression over the unit cube gives total variation. This identity works for the flat and rectangular envelopes and for the envelopes of two different trees.

### 4. Sharpness

For $\eta\in(0,1]$ write $C_\eta$ for upper-tail CVaR of mass $\eta$. Its dual probabilities have likelihood ratio at most $1/\eta$ with respect to the nominal probabilities. Equivalently it is the average of the highest $\eta$ portion of the loss distribution, with partial mass at ties. For Bernoulli losses its value is $\min(p/\eta,1)$. The dual likelihood ratio cap gives overlap at least $\eta$ with the nominal law, so $A(C_\eta)\le1-\eta$, with equality at $p=\eta$. Also $a(C_\eta)=0$.

Assign $C_{\eta_h}$ to stage $h$ and use independent successes of probabilities $\eta_h$, with terminal loss one when every trial succeeds and zero otherwise. At every live node the evaluation of success is one. The nested value is one and the flat value is $\prod_{h=2}^H\eta_h$. Deterministic stages with $\eta_h=1$ can use one child. This proves upper product sharpness. For the other direction choose maximum at the root and use $a_h\max+(1-a_h)\mathbb E$ at stages $h\ge2$. Take independent successes of probability $p>0$ in all those stages and count their conjunction as terminal loss. The root may have one child. The flat value is one while the nested value is $\prod_{h=2}^H(a_h+(1-a_h)p)$. Taking $p\downarrow0$ gives the lower product result.

For a homogeneous functional, if $d=A$, the first product bounds upward error and $A$ bounds downward error. If $d=1-a$, the second product bounds downward error and $1-a$ bounds upward error. For $H\ge2$ the relevant geometric expression is at least the one-stage bound. This proves the upper bound in (2), and the CVaR construction with $\eta_h=1-d_0$ gives equality for $d_0 < 1$. Letting $d_0$ increase to one supplies the endpoint supremum.

These examples also describe uniform guarantees over arbitrarily long finite truncations. For example, with fixed $A_1 < 1$ and $\sum_{h\ge2} A_h < \infty$, $A_h < 1$ individually, the upward gap is bounded by $1-\prod_{h\ge2}(1-A_h) < 1$. If the sums diverge, the finite-truncation supremum can be one even when each level uses CVaR and $A_h\to0$. The corresponding downward statement holds for $1-a_h$ with a maximum root. No convergence of infinite-stream risk functionals is required for these statements.

### 5. Rigidity under changes of stage preference

First, for any one risk functional let $v(p)=\rho(\operatorname{Ber}(p))$. Finite-layer approximations of an arbitrary $X\in[0,1]$, subadditivity, and uniform continuity of the risk imply
\[
A=\sup_{p\in[0,1]}(v(p)-p).
\]
Indeed represent a lower uniform-step approximation of $X$ as a sum of scaled level-set indicators, subtract its expectation and pass to the uniform limit. A Bernoulli loss supplies the reverse inequality. The conditional averaging property gives
\[
v(y+(x-y)p)\ge y+(x-y)v(p),\qquad 0\le y\le x\le1.
\tag{10}
\]
This is obtained by taking the conditional mean of a success indicator whose probabilities on the two branches of masses $p,1-p$ are $x,y$. For $0 < p < q$, take $x=p/q,y=0$ in (10) to see $v(p)\ge (p/q)v(q)$, so $v$ is continuous on $(0,1]$. Write $r=v(1/2)$. To bound $v(p)-p$ at $p\le1/2$, use $x=1$, $y=(1/2-p)/(1-p)$ in (10). For $p\ge1/2$ use $x=1/(2p)$ and $y=0$. Both give $v(p)-p\le2r-1$, hence $A\le2r-1$.

Let $D_2$ be the supremum absolute discrepancy for success indicators on two successive binary branches when both stages use $\rho$. At $t\in(0,1)$ set $c=v(t)$, $u=v(t^2)$ and $w=v(2t-t^2)$. The three signed flat-minus-nested residuals
\[
u-c^2,\qquad w-2c+c^2,\qquad c-(1-r)u-rw
\]
are legitimate tests. The first is an intersection, the second a union, and the third uses a half-mass split between conditional success probabilities $t^2$ and $2t-t^2$. Weight their sum by $1-r,r,1$, respectively, to obtain $-(2r-1)c(1-c)$. Each residual is at least $-D_2$, so when $a\le1/2$ one can take or approach $c=1/2$ to get $A\le8D_2$. If $a>1/2$, the union residual tends to $-a(1-a)$ as $t\downarrow0$, giving $1-a\le2D_2$. Thus $d(\rho)\le8D_2$.

For stagewise varying preferences, a tree with randomness only at stage $h$ has nested risk $\rho_h$ and flat risk $\rho_1$. Therefore $\|\rho_h-\rho_1\|_{[0,1]}\le\Delta$, first on finite laws and then by uniform discretization. Use a two-live-stage tree with stages one and two. Substituting $\rho_1$ for $\rho_2$ changes the first-stage nested result by at most $\Delta$ since a normalized monotone translation-equivariant risk is $1$-Lipschitz in the sup norm. Thus $D_2(\rho_1)\le2\Delta$ and the single-functional inverse just proved gives $d(\rho_1)\le16\Delta$. The triangle inequality gives (3). The converse follows from (1). To see why stagewise synchronization is essential, take expectation at the root and maximum at stage two, with the same rare-success conditional law on both first-stage branches. The nested value is one and the flat value tends to zero. For maximum followed by expectation, the opposite directed discrepancy tends to one.

### 6. Relation to existing theory

The finite probability-envelope and pasting constructions are established. Shapiro uses rectangular sets to characterize dynamic decomposition, and proves the expectation/maximum restriction under symmetry in equal-probability finite scenarios. The new estimates use the probability mass preserved by each transition to give sharp additive quantitative control for bounded losses across depth, independently of minimum atom mass. The alignment result uses the uniform family of trees, including one-live-stage trees. It does not infer rigidity from one fixed filtration. [Shapiro, Operations Research 64(2), 528–541, DOI 10.1287/opre.2015.1466](https://doi.org/10.1287/opre.2015.1466) [Shapiro, Operations Research Letters 40(6), 436–439, DOI 10.1016/j.orl.2012.08.007](https://doi.org/10.1016/j.orl.2012.08.007)

Iancu, Petrik and Subramanian characterize multiplicative approximation factors for given static and dynamic risk measures, with multiperiod results for comonotone risks and CVaR calculations in §4.3 and Theorem 8 of their author manuscript. Their nested CVaR envelope analysis anticipates the product of tail masses for that family. Here the product is a sharp additive stability modulus across the whole law-invariant coherent class, plus directed certificates for heterogeneous preferences. The fixed-envelope identity (9) is ordinary support-function duality. The present bounds do not supply their multiplicative domination factors or solve the general exact envelope optimization efficiently. [Iancu, Petrik and Subramanian, Mathematics of Operations Research 40(3), 655–682, DOI 10.1287/moor.2014.0689](https://doi.org/10.1287/moor.2014.0689)
