# A sharp squared-degree bound for weighted cuts and a fourth-moment inequality for centered vectors

## Abstract

Let a finite loopless graph have nonnegative real edge weights, total weight $W$, weighted degrees $d_i$, and maximum cut weight $M$. We prove
$$
8WM\ge 4W^2+\sum_i d_i^2,
$$
Conjecture 5 of Braverman, Efremenko, Kol, Saxena and Zhang on weighted MaxCut. For a nonzero graph, equality holds precisely for a uniformly weighted complete graph of odd order, together with any isolated vertices. The proof combines contraction of nonadjacent vertices with an extremal argument on the edge-weight simplex. A stationary probability distribution on maximum cuts yields incompatible second-moment bounds at a hypothetical counterexample. We then prove the vector inequality
$$
\max_{s_i\in\{-1,1\}}\left\|\sum_i s_i x_i\right\|^2
\ge L+\frac{\sum_i\|x_i\|^4}{L},\qquad L=\sum_i\|x_i\|^2>0,
$$
for every finite centered family of vectors in a real inner-product space. Its equality configurations are odd-cardinality regular simplices with a common positive length, with zero vectors allowed. Finally, convex separation gives a degree-affine upper bound on sign correlations for every prescribed real vector of parameters.

## 1. Introduction

For a finite graph with nonnegative edge weights, independent random signs give a cut of expected weight $W/2$. A natural question is how much the maximum cut exceeds this baseline when the weighted degree sequence is known. Braverman, Efremenko, Kol, Saxena and Zhang [1, Section 1.3, Conjecture 5] proposed the lower bound
$$
M\ge \frac W2+\frac{\sum_i d_i^2}{8W}\qquad(W>0).       \tag{1.1}
$$
Uniformly weighted complete graphs of odd order attain this bound. We establish (1.1) for arbitrary finite nonnegative real weights and characterize all equality cases.

The proof uses a reduction specific to the squared-degree expression. Identifying two nonadjacent vertices preserves total weight, increases the sum of squared degrees, and cannot increase the maximum cut. Consequently, a counterexample with the fewest vertices must have strictly positive weights on every pair. At a minimum of the normalized deficit on the edge-weight simplex, finite-dimensional separation provides a probability distribution on maximum cuts with explicit pair moments. The local optimality of each cut then contradicts those moments.

Finite active-branch stationarity and single-coordinate sign-flip optimality are established extremal mechanisms. They occur in earlier large signed-sum arguments, including Pinasco [3, Section 3] and Ambrus and González Merino [6, Proposition 1]. These general mechanisms are methodological antecedents of the proof below. Here they are combined with the squared-degree contraction and the explicit moment identities to establish the full weighted bound.

The same graph theorem also gives a geometric result for vectors whose sum is zero. A pair of vectors with nonnegative inner product can be merged without decreasing the proposed lower bound. Repeating this operation leaves a strictly obtuse centered family. Its Gram matrix is a graph Laplacian, so (1.1) applies. This route avoids a separate optimization over the cone of positive semidefinite matrices.

The centered equal-length setting has direct precedents. Ambrus and González Merino [6, Theorem 6] prove the squared signed-sum lower bound $d+2$ for a centered family of $d+1$ unit vectors when $d$ is even; this is the odd-cardinality equal-length case of the vector inequality considered here. Joós and Lángi [2, Theorem 5] compare circumradii for centered canonical zonotopes at fixed mean width. Pinasco [3, Theorem 1.1] determines the smallest possible largest signed sum of $d+1$ unit vectors in $\mathbb R^d$, including the equality configurations. Pinasco [4, Theorem 1.2] also gives a common rounding law with prescribed marginals for a cardinality-constrained small-error problem.

Ambrus and Grundbacher [7, Corollaries 2 and 3], in their revised manuscript of 12 August 2026, obtain lower bounds for arbitrary-length vectors in terms of the sum of their lengths, with dimension-dependent constants and a planar refinement. Their displayed bounds have a different dependence on the lengths from the centered fourth-moment expression in Theorem 2.2. The contribution here is the complete weighted Conjecture 5, the arbitrary-length centered fourth-moment inequality, and the necessity as well as sufficiency of their equality classifications. The proofs below are self-contained; the cited geometric results provide the comparison and methodological background.

The sign-correlation formulation in Section 6 uses the standard finite convex-hull description of admissible sign correlations; see Huber and Marić [5]. The new graph bound supplies the support inequalities required for the particular degree-affine target.

The weighted MaxCut statement proved here is Conjecture 5 of [1]. The general Conjecture 3 of that paper is a separate assertion involving a Rademacher absolute moment. It is not proved here, and no communication-channel consequence requiring that separate assertion is claimed.

## 2. Notation and main statements

Let $V=[n]$, where $n$ is finite. Edge weights satisfy $w_{ij}=w_{ji}\ge0$ for $i\ne j$, and $w_{ii}=0$. Set
$$
W=\sum_{i\lt j}w_{ij},\qquad d_i=\sum_{j\ne i}w_{ij},
\qquad D=\sum_i d_i^2.
$$
For a sign vector $s\in\{-1,1\}^n$, its cut weight is
$$
\operatorname{cut}_w(s)=\frac12\sum_{i\lt j}w_{ij}(1-s_is_j),
\qquad M=\max_s\operatorname{cut}_w(s).
$$
The maximum exists because there are finitely many sign vectors. Let $A=(w_{ij})$ be the adjacency matrix.

**Theorem 2.1 (weighted squared-degree bound).** Every such graph satisfies
$$
\boxed{8WM\ge4W^2+D.}                                  \tag{2.1}
$$
If $W>0$, equality holds if and only if the vertices of positive degree form a complete graph of odd order $k\ge3$, all its edge weights have one common positive value, and every other vertex is isolated. If $W=0$, both sides vanish.

For a finite family $x_1,\ldots,x_n$ in a real inner-product space, write
$$
L=\sum_i\|x_i\|^2,\qquad
D_x=\sum_i\|x_i\|^4,\qquad
m_x=\max_{s\in\{-1,1\}^n}\left\|\sum_i s_i x_i\right\|^2.
$$

**Theorem 2.2 (centered-vector fourth-moment bound).** If $\sum_i x_i=0$, then
$$
\boxed{L m_x\ge L^2+D_x.}                               \tag{2.2}
$$
For $L>0$, equality holds if and only if, after deleting zero vectors, the family is a centered regular simplex with an odd number $k\ge3$ of vertices and a common positive length. Equivalently, its nonzero Gram matrix has diagonal entries $L/k$ and off-diagonal entries $-L/[k(k-1)]$. The all-zero family is the degenerate equality case.

**Theorem 2.3 (degree-affine sign correlations).** For every $n\ge1$ and every $p\in\mathbb R^n$, there is a probability distribution on $\{-1,1\}^n$ such that every coordinate has mean zero and
$$
\boxed{\mathbb E[s_is_j]\le \|p\|_2^2-p_i-p_j
       \quad(i\ne j).}                                 \tag{2.3}
$$
In each fixed order $n\ge2$, the weighted bound (2.1) is equivalent to the existence of the distributions in (2.3). For the implication from (2.3) to (2.1), it is sufficient to assume (2.3) only for nonnegative $p$ with $\sum_i p_i=1$ and $\max_i p_i\le1/2$.

The correlation conclusion is a componentwise upper bound. The theorem asserts existence of a finite distribution; it gives no complexity bound for finding or sampling one.

## 3. Proof of the weighted inequality

### 3.1. Contraction and normalization

Suppose two distinct vertices $i,j$ are nonadjacent, so $w_{ij}=0$. Identify them as one vertex and add their weights to every other vertex. Use primes for the contracted graph. Then
$$
W'=W,\qquad M'\le M,\qquad D'=D+2d_i d_j\ge D.         \tag{3.1}
$$
The cut inequality follows because every cut of the contracted graph is a cut of the original graph in which $i$ and $j$ have the same sign. The new vertex has degree $d_i+d_j$, and all other degrees are unchanged, proving the formula for $D'$. Thus a strict counterexample to (2.1) contracts to a strict counterexample with fewer vertices.

Assume that a counterexample exists, and let $n\ge2$ be the smallest order of one. The zero-weight graph satisfies (2.1), so every counterexample has $W>0$. All terms in (2.1) are homogeneous of degree two in the weights. We may therefore normalize
$$
2W=1,\qquad \sum_i d_i=1.
$$
For this normalization put
$$
Q=\sum_i d_i^2,\qquad m=4M,
\qquad f(w)=m-1-Q.
$$
The desired inequality is $f(w)\ge0$.

Consider all weight vectors of order $n$ in the compact simplex
$$
\mathcal S_n=\left\{(w_{ij})_{i\lt j}:w_{ij}\ge0,
                                \ \sum_{i\lt j}w_{ij}=\frac12\right\}.
$$
The function $m$ is the maximum of finitely many linear functions of $w$, and $Q$ is a polynomial. Hence $f$ is continuous and attains a minimum on $\mathcal S_n$. Choose a minimizing weight vector. Since a counterexample of this order exists, its minimum value is negative. If any edge weight vanished, (3.1) would produce a counterexample of order $n-1$, contradicting the choice of $n$. We have therefore reached a minimizing graph with
$$
w_{ij}>0\quad\text{for every }i\lt j.                      \tag{3.2}
$$
This weight vector is in the relative interior of the simplex.

### 3.2. A stationary distribution on maximum cuts

For any normalized weight vector, define the sign energy
$$
m_s(w)=4\operatorname{cut}_w(s)
       =2\sum_{i\lt j}w_{ij}(1-s_is_j).
$$
At the minimizing graph, let $\mathcal A=\{s:m_s(w)=m(w)\}$ be the nonempty finite set of active signs. For $s\in\mathcal A$, the gradient of $m_s-Q$ in the coordinate $w_{ij}$ is
$$
g_{s,ij}=2(1-s_is_j)-2d_i-2d_j.                          \tag{3.3}
$$

There are probabilities $\pi_s\ge0$, $s\in\mathcal A$, summing to one, whose averaged gradient is constant across the edges. To see this directly, let
$$
\mathcal T=\left\{z\in\mathbb R^{\binom n2}:\sum_{i\lt j}z_{ij}=0\right\}
$$
be the tangent space to the weight simplex. Orthogonally project the finitely many gradients $g_s$ onto $\mathcal T$. If zero were outside their convex hull, strict finite-dimensional separation would provide $z\in\mathcal T$ such that $\langle g_s,z\rangle\lt 0$ for every active sign. Since all weights in (3.2) are positive, $w+tz$ remains feasible for sufficiently small positive $t$. The finitely many inactive signs have a positive gap below the current maximum, so, for a sufficiently small step, all active branches decrease and the inactive branches remain below the old value. This would give $f(w+tz)\lt f(w)$, contradicting minimality. Zero therefore belongs to the projected convex hull. Its convex coefficients give the asserted probabilities. The orthogonal complement of $\mathcal T$ consists of the constant vectors, which proves the claim.

Let
$$
C_{ij}=\sum_{s\in\mathcal A}\pi_s s_i s_j.
$$
Then $C_{ii}=1$, and for some scalar $\kappa$,
$$
2-2C_{ij}-2d_i-2d_j=\kappa\quad(i\lt j).                  \tag{3.4}
$$
Multiply by $w_{ij}$ and sum over edges. Since every sign in the support is active,
$$
2\sum_{i\lt j}w_{ij}(1-C_{ij})=m,
\qquad
\sum_{i\lt j}w_{ij}(d_i+d_j)=Q,
\qquad
\sum_{i\lt j}w_{ij}=\frac12.
$$
Consequently $\kappa=2m-4Q$, and (3.4) becomes
$$
C_{ij}=1-m+2Q-d_i-d_j\quad(i\ne j).                    \tag{3.5}
$$
These identities hold at every relative-interior local minimum of $f$, regardless of the sign of its value. This observation will also be used for equality.

### 3.3. Local cut optimality and the moment contradiction

At the putative counterexample write
$$
m=1+Q-\delta,\qquad \delta>0.
$$
Equation (3.5) says
$$
C_{ij}=Q+\delta-d_i-d_j\quad(i\ne j).                  \tag{3.6}
$$

Fix an active sign vector $s$. For each vertex define
$$
\rho_i=-s_i(As)_i.
$$
Flipping sign $s_i$ changes the cut weight by $s_i(As)_i$. Since the cut is maximum, that change is nonpositive; hence $\rho_i\ge0$. Furthermore,
$$
\sum_i\rho_i=-s^TAs=m-1=:r,                            \tag{3.7}
$$
because $m_s=2W-s^TAs=1-s^TAs$. Symmetry of $A$ gives a second identity:
$$
\sum_i s_i\rho_i=-\sum_i(As)_i=-\sum_i d_i s_i.       \tag{3.8}
$$
It follows from (3.7)–(3.8) that
$$
\left|\sum_i d_i s_i\right|\le r.
$$
Averaging its square over the stationary active-sign distribution yields
$$
d^TCd\le r^2=(Q-\delta)^2.                            \tag{3.9}
$$

Put $T=\sum_i d_i^3$. Using $\sum_i d_i=1$, the diagonal entries $C_{ii}=1$, and (3.6), we obtain
$$
\begin{aligned}
d^TCd
&=Q+(Q+\delta)(1-Q)-2(Q-T)\\
&=2T-Q^2+\delta(1-Q).
\end{aligned}                                                   \tag{3.10}
$$
Cauchy–Schwarz applied to $(d_i^{3/2})_i$ and $(d_i^{1/2})_i$ gives
$$
Q^2\le T\sum_i d_i=T.
$$
Subtracting the upper bound in (3.9) from (3.10),
$$
d^TCd-r^2
=2(T-Q^2)+\delta(1+Q-\delta)
\ge\delta m>0.                                        \tag{3.11}
$$
Here $m\ge1$, because independent uniform signs have mean energy $2W=1$. This contradicts (3.9). Thus no counterexample exists, proving (2.1) for $W>0$. If $W=0$, nonnegativity forces all weights and degrees to vanish, completing the proof of the inequality.

## 4. Equality in the graph bound

Suppose $W>0$ and equality holds in (2.1). Delete isolated vertices, which do not change $W,M,D$. Every remaining degree is positive. If a pair of remaining vertices were nonadjacent, contraction would give $D'=D+2d_i d_j>D$, while $W'=W$ and $M'\le M$. The contracted graph would violate the inequality already proved. Thus the graph on its positive-degree vertices is complete with strictly positive edge weights.

Normalize $2W=1$. By the inequality, $f=m-1-Q\ge0$ everywhere on the weight simplex. The equality graph is therefore a relative-interior global minimum of $f$. The stationary distribution and formulas (3.5), (3.9), and (3.10) apply with $\delta=0$, giving
$$
d^TCd\le Q^2,
\qquad d^TCd=2T-Q^2.
$$
Hence $T\le Q^2$, whereas Cauchy–Schwarz gives $T\ge Q^2$. Equality in Cauchy–Schwarz, together with positivity of every degree, forces all degrees to be equal. If the positive-degree graph has order $n$, then
$$
d_i=\frac1n,\qquad Q=\frac1n,\qquad m=1+\frac1n,
\qquad C_{ij}=-\frac1n\quad(i\ne j).                   \tag{4.1}
$$

For every active sign, (3.7)–(3.8) show $|\sum_i s_i|\le1$. For the stationary law, the square of this sum has expectation one by (4.1). Thus at least one sign vector has total sum $1$ or $-1$, and $n$ must be odd. A positive-weight loopless graph has at least two vertices, so oddness gives $n\ge3$.

For odd $n$, consider the uniform distribution on all sign vectors with $|\sum_i s_i|=1$. Permutation symmetry and
$$
1=\mathbb E\left(\sum_i s_i\right)^2
 =n+n(n-1)\mathbb E[s_1s_2]
$$
give its pair correlations $-1/n$. Its mean energy is consequently
$$
2\sum_{i\lt j}w_{ij}\left(1+\frac1n\right)=1+\frac1n=m.
$$
Every sign energy is at most $m$. Since every balanced sign has positive probability under this finite uniform distribution, every balanced sign must attain $m$.

Let $r=(n-1)/2$. It follows that every $r$-vertex subset $S$ has the same cut weight. Because its degree sum is $r/n$, the identity
$$
\operatorname{cut}(S)=\sum_{i\in S}d_i-2\sum_{\{i,j\}\subseteq S}w_{ij}
$$
shows that the total internal weight is also the same for all such $S$.

If $n=3$, equal degrees imply equal edge weights directly. Suppose $n\ge5$. Fix distinct $i,j$. Comparing the internal weights of $U\cup\{i\}$ and $U\cup\{j\}$, for every $(r-1)$-subset $U\subseteq[n]\setminus\{i,j\}$, yields
$$
\sum_{t\in U}(w_{it}-w_{jt})=0.                         \tag{4.2}
$$
There are $n-2$ available indices, and $1\le r-1\le n-3$. Exchanging one element of $U$ shows that all the numbers $w_{it}-w_{jt}$, $t\notin\{i,j\}$, are equal; (4.2) then forces their common value to be zero. For every fixed vertex $t$, all its incident edge weights are therefore equal. Symmetry makes this value common to the whole graph. We have proved necessity of the stated equality configuration.

Conversely, take a complete graph of odd order $n\ge3$ with common edge weight $a>0$. Then
$$
W=\frac{a n(n-1)}2,\qquad
D=n a^2(n-1)^2,\qquad
M=\frac{a(n^2-1)}4.
$$
Substitution gives equality in (2.1). Adding isolated vertices preserves it. This completes Theorem 2.1.

## 5. Centered vectors: reduction, inequality, and equality

Let $\sum_i x_i=0$. If $L=0$, every vector is zero and (2.2) is immediate. Assume $L>0$.

Suppose $h=\langle x_i,x_j\rangle\ge0$ for some distinct $i,j$. Merge the pair into $x_i+x_j$. The new family remains centered, and every new signing is an old signing with the two selected signs equal. Consequently
$$
m_x'\le m_x,
\qquad L'=L+2h\ge L,
$$
and, with $d_i=\|x_i\|^2$,
$$
D_x'=D_x+2d_i d_j+4h(d_i+d_j)+4h^2\ge D_x.             \tag{5.1}
$$
Since $D_x\le L^2$, the exact identity
$$
\left(L'+\frac{D_x'}{L'}\right)-\left(L+\frac{D_x}{L}\right)
=(L'-L)\left(1-\frac{D_x}{LL'}\right)
 +\frac{D_x'-D_x}{L'}                                  \tag{5.2}
$$
shows that the proposed lower bound cannot decrease under the merger. All denominators are positive, as $L'\ge L>0$.

Repeat the merger whenever such a pair exists. Each step reduces the number of vectors, so after finitely many steps we reach a centered family $y_1,\ldots,y_k$ with strictly negative pairwise inner products. It cannot have only one vector, since centering would make its trace zero, whereas the trace never decreased. It cannot contain a zero vector either, since its inner product with another vector would be zero. Thus $k\ge2$.

Define positive edge weights
$$
w_{ij}=-\langle y_i,y_j\rangle\quad(i\ne j).
$$
Centering gives
$$
\|y_i\|^2=\sum_{j\ne i}w_{ij}.
$$
The Gram matrix of the $y_i$ is therefore the Laplacian of this weighted graph. For every signing,
$$
\left\|\sum_i s_i y_i\right\|^2
=\sum_{i\lt j}w_{ij}(s_i-s_j)^2
=4\operatorname{cut}_w(s).                              \tag{5.3}
$$
Its trace is $2W$. Applying Theorem 2.1 to this graph proves
$$
m_y\ge L_y+\frac{D_y}{L_y}.
$$
Following the inequalities (5.1)–(5.2) back through all mergers yields
$$
m_x\ge m_y\ge L_y+\frac{D_y}{L_y}
                  \ge L+\frac{D_x}{L},
$$
which is (2.2).

For equality, first delete zero vectors. If two remaining vectors had nonnegative inner product, (5.1) would give $D_x'>D_x$ because $2d_i d_j>0$. Formula (5.2) would then make the lower bound strictly increase under the merger. Applying the vector inequality just proved to the merged family would contradict equality for the original one. Thus every remaining pair has negative inner product, and its Gram matrix is already a positive complete graph Laplacian. By (5.3), vector equality is exactly graph equality. The classification in Theorem 2.1 gives an odd order $k\ge3$, common diagonal $L/k$, and common off-diagonal $-L/[k(k-1)]$.

Conversely, such a Gram matrix is realized, for example, by
$$
x_i=\sqrt{\frac{L}{k-1}}
       \left(e_i-\frac1k\mathbf1\right)\in\mathbb R^k,
\qquad i\in[k].
$$
For any signs,
$$
\left\|\sum_i s_ix_i\right\|^2
=\frac{L}{k-1}\left(k-\frac{(\sum_i s_i)^2}{k}\right).
$$
When $k$ is odd, its maximum is $L(k+1)/k$, attained at $|\sum_i s_i|=1$. Since $D_x=L^2/k$, this is equality in (2.2). Additional zero vectors have no effect. The same Gram matrix identifies the configuration up to an isometry of its span, proving Theorem 2.2. In particular, the coefficient $1$ multiplying $D_x/L$ is sharp, already for an equal-length centered triangle.

## 6. Degree-affine sign distributions

We prove Theorem 2.3 by finite-dimensional separation. The case $n=1$ is vacuous for pair correlations; a uniform sign supplies the zero mean. Assume $n\ge2$, and let $E=\{\{i,j\}:i\lt j\}$. In $\mathbb R^E$ put
$$
K=\operatorname{conv}\{(s_is_j)_{i\lt j}:s\in\{-1,1\}^n\},
\qquad U=K+\mathbb R_+^E.
$$
The set $K$ is compact because it is the convex hull of finitely many points. The set $U$ is closed and convex: for closedness, any convergent sequence $k_t+z_t$, with $k_t\in K$ and $z_t\ge0$, has a subsequence with $k_t$ convergent in $K$, after which $z_t$ also converges in the closed nonnegative orthant.

For $p\in\mathbb R^n$, write $Q_p=\|p\|_2^2$ and define the target
$$
t_{ij}=Q_p-p_i-p_j.
$$
Membership $t\in U$ is exactly the existence of a sign law whose pair moments are componentwise at most $t$.

Suppose $t\notin U$. Strict separation of a point from a nonempty closed convex set gives a nonzero vector $w\in\mathbb R^E$ such that
$$
w\cdot t\lt \inf_{u\in U}w\cdot u.                        \tag{6.1}
$$
The vector $w$ is nonnegative: if any coordinate were negative, addition of arbitrarily large nonnegative multiples of that coordinate to points of $U$ would make the infimum $-\infty$, impossible in (6.1). Thus $w$ is a nonzero vector of admissible graph weights, with $W>0$, and
$$
\inf_{u\in U}w\cdot u=\min_{z\in K}w\cdot z
                    =W-2M.
$$
By Theorem 2.1,
$$
W-2M\le-\frac{D}{4W}.                                  \tag{6.2}
$$
On the other hand, completing the square gives
$$
\begin{aligned}
w\cdot t
&=W\|p\|_2^2-\sum_i d_ip_i\\
&=W\left\|p-\frac{d}{2W}\right\|_2^2-\frac{D}{4W}
\ge-\frac{D}{4W}.
\end{aligned}                                                   \tag{6.3}
$$
Equations (6.2)–(6.3) contradict (6.1). Hence $t\in U$, proving the pair-moment assertion. Mixing any realizing law equally with its global sign reversal makes every coordinate mean zero while preserving all pair moments.

For completeness, the implication back to the weighted graph bound is immediate. If $W>0$, take $p=d/(2W)$. These parameters are nonnegative, sum to one, and satisfy $p_i\le1/2$, because $d_i\le W$ in a loopless nonnegative graph. The pair bound then gives
$$
\sum_{i\lt j}w_{ij}\mathbb E[s_is_j]
\le W\|p\|_2^2-\sum_i d_ip_i
=-\frac{D}{4W}.
$$
The expected cut weight is at least $W/2+D/(8W)$, and the maximum cut is at least that expectation. This proves the equivalence stated in Theorem 2.3, including the sufficient restricted parameter domain.

## 7. Scope and further questions

All graph inequalities in this paper allow arbitrary finite orders, disconnected support, isolated vertices, and nonnegative real weights. The zero case is covered by the undivided forms (2.1) and (2.2). The vector theorem applies to arbitrary lengths and any real Hilbert space, because a finite family spans a finite-dimensional inner-product space.

The equality descriptions are exact. Quantitative stability estimates and efficient algorithms are separate questions. The separation proof in Section 6 establishes the componentwise correlation upper bound; a prescribed exact matrix of pair correlations requires additional analysis.

For clarity, let $\Phi(d)=\mathbb E|\sum_i d_i\varepsilon_i|$, where the $\varepsilon_i$ are independent uniform signs. Conjecture 3 of [1] asks for
$$
M\ge\frac25W+\frac4{15}\Phi(d).
$$
The present proof establishes Conjecture 5 and does not establish this additional bound. The distinction matters because the one-feedback resilience consequence in [1, Theorem 4] uses the complete Conjecture 3 assertion.

## References

1. Mark Braverman, Klim Efremenko, Gillat Kol, Raghuvansh R. Saxena and Zhijun Zhang. **Round-Vs-Resilience Tradeoffs for Binary Feedback Channels.** In *16th Innovations in Theoretical Computer Science Conference (ITCS 2025)*, LIPIcs 325, 22:1–22:23, 2025. DOI: [10.4230/LIPIcs.ITCS.2025.22](https://doi.org/10.4230/LIPIcs.ITCS.2025.22). [Official full text](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/html/LIPIcs.ITCS.2025.22/LIPIcs.ITCS.2025.22.html).

2. Antal Joós and Zsolt Lángi. **Isoperimetric problems for zonotopes.** *Mathematika* 69(2), 508–534, 2023. DOI: [10.1112/mtk.12191](https://doi.org/10.1112/mtk.12191). [Author manuscript, arXiv:2206.03204v2](https://arxiv.org/pdf/2206.03204).

3. Damián Pinasco. **Large signed sums of unit vectors: the first linearly dependent case.** arXiv:2609.21101v1, 2026. [arXiv record](https://arxiv.org/abs/2609.21101). [Inspected full-text copy](https://borowiecki.dev/pdf/2609.21101).

4. Damián Pinasco. **Small subset sums in Euclidean space: the sharp constant and its extremal families.** arXiv:2611.39059v1, 2026. [Official full text](https://arxiv.org/pdf/2611.39059).

5. Mark Huber and Nevena Marić. **Admissible Bernoulli correlations.** *Journal of Statistical Distributions and Applications* 6, article 2, 2019. DOI: [10.1186/s40488-019-0091-5](https://doi.org/10.1186/s40488-019-0091-5).

6. Gergely Ambrus and Bernardo González Merino. **Large signed subset sums.** *Mathematika* 67, 579–595, 2021. DOI: [10.1112/mtk.12091](https://doi.org/10.1112/mtk.12091). [Author manuscript, arXiv:2012.13164v4](https://arxiv.org/pdf/2012.13164).

7. Gergely Ambrus and Florian Grundbacher. **Large Signed Sums and the Polarization Constant of Convex Bodies.** arXiv:2502.13752v2, revised 12 August 2026; first submitted 19 February 2025. [Version record](https://arxiv.org/abs/2502.13752). [Official full text](https://arxiv.org/pdf/2502.13752).
