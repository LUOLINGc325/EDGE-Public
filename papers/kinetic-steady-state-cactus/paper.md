---
title: "Graph topology and log-convex kinetic steady-state spaces"
subtitle: "Joint realizability beyond homogeneous thermodynamic probe bounds"
author: "Research manuscript produced by a multi-model collaborative research system"
date: "29 November 2026"
lang: en
---

# Abstract

For a finite connected reaction graph, fix every forward-to-reverse rate ratio and vary the positive kinetic prefactor of each reversible channel independently. We characterize the topologies for which the stationary compositions always form a convex set in logarithmic concentration-ratio coordinates. For simple graphs they are exactly the cactus graphs, in which each edge belongs to at most one simple cycle. With parallel channels allowed, the underlying simple graph must be a cactus and every edge on a cycle must have multiplicity one; bridge edges may have arbitrary multiplicity. Every graph outside the relevant class admits two realizable compositions whose normalized geometric midpoint is excluded by a strict one-way current cut, with all physical channels present and all rates finite and positive. A minimal four-state simple-graph example has rational endpoint generators with all present rates in [1/248,1], an explicit robustness neighborhood, and exact Hilbert-projective exclusion distance log(3/2). With parallel channels the minimal obstruction uses three states and four channels. Every valid homogeneous log-affine concentration probe nevertheless accepts the excluded midpoint. These statements concern chemostatted linear internal dynamics with independent kinetic control. They distinguish individual thermodynamic restrictions from joint kinetic realizability without asserting a corresponding classification for arbitrary nonlinear chemistry.

# 1. The question and the scope of the contribution

Changing an activation barrier or an enzyme amount can change a reaction's speed while preserving its forward-to-reverse rate ratio. Suppose all such ratios have been fixed. A design problem then asks whether one can choose the remaining positive kinetic factors so that a specified vector of concentrations is stationary. Bounds on each concentration quotient are useful necessary tests. A complete design test must also ensure that the desired concentrations can satisfy every stationarity equation under one common choice of kinetics.

Maes and Netočný [MN13] give thermodynamic bounds on pairwise stationary occupations when antisymmetric heat data are fixed and symmetric activities vary. Liang, De Los Rios and Busiello [LDB26] derive affinity and concentration-quotient bounds for general reaction networks by using elementary flux modes and conservation-compatible chemical probes. Their necessary inequalities remain valid throughout this paper. Our question is whether inequalities that are affine in logarithmic concentration ratios can completely describe the set realized by varying kinetics, and which simple graph topologies guarantee that this set is convex.

Neither the stationary-current criterion nor cactus decomposition is claimed as a new general method. The former is elementary circulation theory, closely related to conformal decompositions [MR16] and induced-direction balance arguments [MJ20]. One-vertex gluing of paths and cycles for stationary distributions is already used in reaction-network design [MBSM17]. Our principal statement is the converse-complete topology classification for a fixed-ratio kinetic image, together with a robust joint-feasibility obstruction that scalar homogeneous probes cannot detect. Section 7 extends the classification to distinct parallel chemical channels; it shows precisely which channel duplications preserve the universal convexity guarantee.

The distinction between a known question and our formulation matters. We are not resolving a cactus conjecture attributed to [LDB26]; that paper does not state such a conjecture. We formulate the joint-realizability question from its thermodynamic-bound framework. The novelty assessment is bounded to the references and searches documented with this manuscript; it does not establish worldwide priority or external peer review.

We use projective logarithmic coordinates, not the componentwise logarithm of a normalized probability vector treated as an affine subspace. This distinction is essential. Our probe impossibility result applies to coefficients whose sum is zero. It does not apply to every linear functional of the logarithms of normalized concentrations.

# 2. Model, definitions and principal statements

## 2.1. Fixed thermodynamics and variable positive kinetics

Let \(G=(V,E)\) be a finite connected simple undirected graph with at least two vertices. The one-vertex case in the classification theorems is understood separately: its sole normalized state is attainable and its zero-dimensional log-ratio image is convex. Each undirected edge has both transition directions. Choose a bookkeeping orientation \(i\to j\) for each edge \(e\), and fix \(K_e>0\). The rates are

\[
 q_{ij}=c_eK_e,\qquad q_{ji}=c_e,\qquad c_e>0,
 \qquad q_{ii}=-\sum_{j\ne i}q_{ij}.                         \tag{2.1}
\]

All other off-diagonal entries vanish. Thus \(Q\) is a row generator. Concentrations are positive column vectors; stationarity means \(Q^{\mathsf T}x=0\). Fix the total concentration to one. This normalization loses no generality for the linear model.

Equivalently, write \(q_{ij}=\psi_e\sqrt{K_e}\) and
\(q_{ji}=\psi_e/\sqrt{K_e}\), with \(\psi_e=c_e\sqrt{K_e}>0\).
Thus our variation is precisely independent variation of positive symmetric activities at fixed local thermodynamic ratios. No common speed, activity, entropy-production or enzyme budget is imposed. The finite interval for the explicit example is a property of its witnesses, not an additional assumption in the classification.

Define the positive simplex and attainable set

\[
 \Delta^\circ_V=\{x_i>0:\ \sum_i x_i=1\},\qquad
 \mathcal R_K(G)=
 \{x\in\Delta^\circ_V:\ \exists c\in(0,\infty)^E,\
                              Q(c,K)^{\mathsf T}x=0\}.       \tag{2.2}
\]

Choose a reference vertex \(o\) and put

\[
 \Lambda_o(x)_i=\log(x_i/x_o),\quad i\ne o,\qquad
 \mathcal Y_K(G)=\Lambda_o(\mathcal R_K(G)).                 \tag{2.3}
\]

Changing the reference is an invertible linear coordinate change. Consequently convexity does not depend on \(o\).

For \(p,q\in\Delta^\circ_V\) and \(0\le t\le1\), let

\[
 \gamma_t(p,q)_i=
 \frac{p_i^{1-t}q_i^t}{\sum_j p_j^{1-t}q_j^t}.              \tag{2.4}
\]

Then \(\Lambda_o(\gamma_t)=(1-t)\Lambda_o(p)+t\Lambda_o(q)\).
In this paper, log-convexity means convexity of \(\mathcal Y_K\), or equivalently closure of \(\mathcal R_K\) under this normalized geometric interpolation.

## 2.2. Currents and cuts

Let the incidence matrix have column \(e_j-e_i\) on an oriented edge \(i\to j\). Define

\[
 F_e(x)=K_ex_i-x_j,\qquad J_e=c_eF_e(x),\qquad
 A_e(x)=\log K_e+\log x_i-\log x_j.                         \tag{2.5}
\]

The three quantities \(F_e,J_e,A_e\) have the same sign when \(c_e>0\).
The stationarity equation is \(BJ=0\).

Orient every nonzero-affinity edge in its positive-current direction and omit zero-affinity edges. Call the resulting directed graph \(D_K(x)\). Omitting such an edge here does not remove either physical transition from \(Q\); both rates remain positive and their net current is zero.

A strict one-way cut is a nonempty proper vertex set \(S\) for which every crossing edge has nonzero affinity directed from \(S\) to its complement, or all are directed the other way. More generally, a weak one-way cut may also contain zero-affinity crossing edges but must have at least one nonzero crossing edge.

## 2.3. Main results

**Theorem 2.1 (topology classification).** For every finite connected simple undirected graph \(G\), the following are equivalent:

1. For every assignment \(K\in(0,\infty)^E\), the set \(\mathcal Y_K(G)\) is convex.
2. Each edge of \(G\) belongs to at most one simple cycle; that is, \(G\) is a cactus.

For every noncactus \(G\), one can choose one fixed \(K\) and two finite strictly positive rate assignments \(c^p,c^q\) such that \(p,q\in\mathcal R_K(G)\), but \(\gamma_{1/2}(p,q)\) has a strict one-way cut. Every edge of the original graph is present in both endpoint generators.

The quantifier is important: a noncactus graph admits a choice of ratios causing nonconvexity. The theorem does not say that every choice of ratios does so. A detailed-balance ratio assignment gives a single stationary composition even on a noncactus graph.

**Theorem 2.2 (finite rational obstruction).** On the diamond with oriented edges
\[
        (01,02,03,12,23),\qquad K=(1,8,1/2,1,4),            \tag{2.6}
\]
both
\[
 p=(1,3,4,3)/11,\qquad q=(4,3,1,3)/11                     \tag{2.7}
\]
are attainable with rational rates. Their normalized geometric midpoint
\[
                 r=(2,3,2,3)/10                           \tag{2.8}
\]
is unattainable for every positive choice of kinetic factors. The endpoint rates can all be placed in the common interval \([1/248,1]\). The example is minimal in vertex count and then edge count among connected simple graphs exhibiting this failure.

For the Hilbert projective metric
\[
 d_H(x,z)=\max_i\log(x_i/z_i)-\min_i\log(x_i/z_i),            \tag{2.9}
\]
the exact exclusion distance is
\[
        \inf_{x\in\mathcal R_K(G)}d_H(x,r)=\log(3/2).        \tag{2.10}
\]
An explicit simultaneous perturbation neighborhood is given in Section 5.3.

**Corollary 2.3 (homogeneous probes are incomplete).** For the fixed diamond and \(K\) in Theorem 2.2, consider any family, finite or infinite, of valid inequalities
\[
 a_\alpha\ \le\ \sum_i s_{\alpha i}\log x_i\
                    \le\ b_\alpha,\qquad
 \sum_i s_{\alpha i}=0,                                   \tag{2.11}
\]
where validity means that every \(x\in\mathcal R_K(G)\) satisfies the inequality. Then \(r\) satisfies the entire family while \(r\notin\mathcal R_K(G)\). The same conclusion holds for valid strict halfspaces and affine equalities in log-ratio coordinates.

These are precisely homogeneous concentration-monomial probes. In a linear internal network the conserved total is \(\sum_i x_i\); conservation-compatible reaction probes have stoichiometric coefficients summing to zero. No assertion is made about arbitrary nonhomogeneous log-linear concentration constraints.

**Theorem 2.4 (parallel-channel classification).** Let \(M\) be a finite connected loopless undirected multigraph, with each channel individually reversible, and let \(H\) be its underlying simple graph. Fix a positive ratio for every channel and vary its positive kinetic factor independently; add channel rates to obtain the generator. The attainable set is log-convex for every assignment of these ratios if and only if \(H\) is a cactus and every edge of \(H\) belonging to a simple cycle has exactly one channel. There is no restriction on the multiplicity of a bridge of \(H\).

Outside this class there are two positive finite-rate endpoint realizations at one common assignment of channel ratios whose normalized geometric midpoint has a strict one-way cut, counting all channels across the cut. A smallest multigraph witness has three vertices and four channels. Section 7 proves the theorem and supplies an exact witness.

# 3. Elementary realizability tools

## 3.1. The positive-circulation criterion

**Lemma 3.1.** For any positive \(x\), the following are equivalent:

(a) \(x\), after normalization, belongs to \(\mathcal R_K(G)\).

(b) \(D_K(x)\) admits a circulation positive on every one of its arcs.

(c) Every arc of \(D_K(x)\) lies on a directed cycle.

(d) There is no weak one-way cut.

**Proof.** A realization has current magnitude \(c_e|F_e(x)|>0\) on every nonzero-affinity edge and satisfies current balance, giving (a) implies (b). A circulation has equal inflow and outflow across each cut, so (b) excludes (d)'s prohibited cuts.

If an arc \(u\to v\) is on no directed cycle, there is no directed path from \(v\) back to \(u\). Let \(S\) be the set of vertices reachable from \(v\), including \(v\). There is no outgoing arc from \(S\), while \(u\to v\) enters it. This gives a weak one-way cut. Hence absence of such a cut implies (c).

Conversely, under (c), choose a directed cycle through each arc. Sum the indicator currents of these finitely many cycles. The resulting circulation has strictly positive magnitude \(h_e\) on every arc. Set
\[
                c_e=h_e/|F_e(x)|
\]
on nonzero-affinity edges, with its sign interpreted through the chosen orientation. Assign any positive \(c_e\) on zero-affinity edges. The resulting signed current is balanced, so (a) holds. If there are no arcs, all currents are zero and arbitrary positive factors work. \(\square\)

The criterion is constructive. Strongly connected component computation checks whether every arc has both endpoints in one component. A failed check supplies a cut; a passed check supplies cycles and then positive kinetic factors. The criterion is a standard flow argument specialized to the present inverse problem, and is not our novelty claim.

## 3.2. Continuity under adding positive edges

We use a local continuity result with a direct finite-dimensional proof. It avoids any assumption that a zero-rate limit with a disconnected support has a unique stationary law.

**Lemma 3.2.** Suppose \(Q_0\) is a finite row generator whose positive reciprocal support is connected, and \(x_0>0\), \(\sum_i x_{0i}=1\), satisfies \(Q_0^{\mathsf T}x_0=0\). Let every \(Q_\varepsilon\) also be a row generator, with nonnegative off-diagonal entries and zero row sums. If \(Q_\varepsilon\to Q_0\) entrywise and \(Q_\varepsilon\) retains that connected positive support for small \(\varepsilon\), then its normalized stationary vector \(x_\varepsilon\) exists, is positive and is unique for sufficiently small \(\varepsilon\), and \(x_\varepsilon\to x_0\).

**Proof.** The kernel of \(Q_0\) consists only of constant vectors. Indeed, if \(Q_0f=0\), at a vertex where \(f\) attains its maximum every term \(q_{ij}(f_j-f_i)\) is nonpositive and their sum is zero. Every positive-rate neighbor therefore has the same value. Connectedness propagates that value to all vertices. Hence \(Q_0\) has rank \(|V|-1\), and the kernel of \(Q_0^{\mathsf T}\) is spanned by \(x_0\).

Replace one row, say row \(o\), of \(Q_\varepsilon^{\mathsf T}\) by the all-one row and call the matrix \(M_\varepsilon\). Its right-hand side is the coordinate vector \(e_o\). If \(M_0h=0\), all but the \(o\)-th component of \(Q_0^{\mathsf T}h\) vanish. The sum of these components is zero because \(Q_0\mathbf1=0\), so the remaining component also vanishes. Thus \(h=\lambda x_0\); the replacement row forces \(\lambda=0\). Consequently \(M_0\) is invertible.

For small \(\varepsilon\), continuity of the determinant gives invertibility of \(M_\varepsilon\), and the adjugate formula gives
\[
                 x_\varepsilon=M_\varepsilon^{-1}e_o
                              \longrightarrow x_0 .
\]
The replacement row imposes normalization, and the zero-row-sum identity restores the omitted stationary equation. Positivity follows from the strict positivity of \(x_0\) and finiteness of \(V\). The same maximum argument yields uniqueness. \(\square\)

# 4. Exactly which graph topologies give log-convexity?

## 4.1. Cactus graphs: an exact halfspace description

Orient each simple cycle \(C\) coherently around that cycle. For an edge whose bookkeeping orientation is opposite, use the reciprocal \(K\) and the negative of its bookkeeping affinity. Define
\[
                         a_C=\sum_{e\in C}\log K_e .        \tag{4.1}
\]
This total does not depend on \(x\), because vertex logarithms telescope.

**Proposition 4.1.** On a cactus, a positive \(x\) is attainable if and only if:

* every bridge has zero affinity;
* on a cycle with \(a_C>0\), every coherently oriented edge affinity is strictly positive;
* on a cycle with \(a_C<0\), every such affinity is strictly negative;
* on a cycle with \(a_C=0\), every such affinity is zero.

**Proof.** The simple cycles of a cactus are edge-disjoint. Removing one edge from each leaves a spanning tree: connectedness is preserved because each removed edge still has its own cycle's remaining path, and every simple cycle has been broken. The fundamental cycles are exactly the removed-edge cycles. Thus every circulation is a linear combination of their coherently oriented unit currents, and every bridge current is zero.

At a stationary composition, the current on the coherently oriented edges of \(C\) is one common scalar \(j_C\). Positive kinetic factors make all nonzero affinities have the sign of \(j_C\). If \(j_C=0\), every affinity on \(C\) is zero, so \(a_C=0\). If \(j_C>0\), their sum is positive; if \(j_C<0\), their sum is negative. This proves all the necessary conditions, including the zero-total-affinity case.

Conversely, on each cycle with \(a_C\ne0\), prescribe the common current \(j_C=\operatorname{sign}(a_C)\). Divide its signed edge value by \(F_e(x)\) in the bookkeeping orientation to obtain \(c_e>0\). Set positive arbitrary factors on bridges and zero-total-affinity cycles, whose currents are zero. The sum of these cycle currents is a circulation. Therefore \(x\) is attainable. \(\square\)

Every condition in this proposition is an affine equality or a strict affine inequality in \(\Lambda_o(x)\). Their intersection is convex. This proves the cactus direction of Theorem 2.1.

It also explains the finite-rate boundary. On a cycle with positive total affinity, a zero affinity on one edge and positive affinities on the others cannot be supported by a common nonzero current when every kinetic factor is finite. Therefore the exact attainable set generally has strict faces. Convexity alone must not be substituted for equality with an intersection of closed probe bounds.

## 4.2. The graph obstruction is a theta

A theta consists of three internally vertex-disjoint paths between distinct vertices \(A,B\).

**Lemma 4.2.** Every noncactus simple graph contains a theta subgraph, and some path of that theta has an internal vertex.

**Proof.** An edge of a noncactus lies on two distinct simple cycles \(C,D\). Because the cycles are distinct, \(D\) has a path segment outside \(C\), with distinct endpoints on \(C\) and no internal vertex on \(C\). That segment together with the two arcs of \(C\) between its endpoints is a theta. A simple graph has at most one single-edge path between \(A,B\), so at least one of the three paths has an internal vertex. \(\square\)

## 4.3. A nonconvex construction on every theta subdivision

Let \(P_0\) be a theta path with an internal vertex \(v\). Let the two others be \(P_+\) and \(P_-\). Orient all three paths from \(A\) to \(B\).

Put \(K_e=1\) on \(P_0\). On \(P_+\) of length \(L_+\), put \(K_e=8^{1/L_+}\) on every edge; on \(P_-\) of length \(L_-\), put \(K_e=8^{-1/L_-}\). Thus their total ratios are 8 and \(1/8\).

We first use unnormalized positive weights. Set
\[
 p_A=q_A=1,\quad p_B=4,\quad q_B=1/4,\quad
 p_v=3,\quad q_v=3/4.                                    \tag{4.2}
\]
Along each of the two segments \(A\!-\!v\) and \(v\!-\!B\), interpolate \(\log p\) and \(\log q\) linearly with graph distance. Hence \(p\) increases strictly and \(q\) decreases strictly along all of \(P_0\).

At the \(j\)-th vertex on each outer path of length \(L\), set
\[
                    p_j=4^{j/L},\qquad q_j=4^{-j/L}.        \tag{4.3}
\]
For both endpoints, every edge of \(P_+\) has positive affinity and every edge of \(P_-\) has negative affinity. On \(P_0\), the \(p\)-affinities are all negative and the \(q\)-affinities all positive.

The following pathwise currents are balanced at every vertex:
\[
\begin{array}{c|rrr}
 &P_+&P_0&P_-\\ \hline
 p&2&-1&-1\\
 q&1& 1&-2
\end{array}                                               \tag{4.4}
\]
Every prescribed current has the corresponding affinity's strict sign. Dividing by \(F_e\) constructs finite positive kinetic factors for both endpoint weights.

Their unnormalized geometric midpoint has weight 1 at \(A,B\), weight \(3/2\) at \(v\), and weight 1 along both outer paths. On each segment of \(P_0\), its log weight interpolates strictly between the endpoint log values. Thus both neighbors of \(v\) on \(P_0\) have smaller midpoint weight than \(v\). Since the two incident ratios on \(P_0\) are one, both edges carry net current outward from \(v\), for every positive choice of their factors. The cut \(\{v\}\) excludes the midpoint.

Normalization of \(p,q\) only multiplies this geometric midpoint by one common positive constant; it has no effect on these signs.

## 4.4. Adding the rest of the graph without losing the obstruction

It would not suffice to set every edge outside the theta to zero, because the theorem requires positive rates on every edge of \(G\). The following construction addresses this issue.

Extend the theta to a connected spanning subgraph \(H\) by attaching a forest rooted at its vertices. Such a forest can be obtained by assigning each vertex outside the theta a parent one step nearer to the theta. Every component of the added forest has exactly one theta root. On all forest edges set \(K_e=1\), and extend each endpoint weight by the value of its root. Put, for example, \(c_e=1\) on these edges.

All forest currents are zero at both endpoints. The theta currents remain balanced. Consequently the endpoint weights, normalized over all vertices, are stationary for two generators supported on \(H\). Both generators have connected positive reciprocal support.

Let \(r^0\) be their unnormalized geometric midpoint, and let \(S\) consist of \(v\) and all vertices in the forest rooted at \(v\). Exactly two \(H\)-edges cross this cut: the two theta edges incident to \(v\) on \(P_0\). Their affinities are strictly outward.

Now assign fixed positive ratios to every missing edge in \(E(G)\setminus E(H)\). If its bookkeeping orientation \(i\to j\) crosses the cut from \(S\) to its complement, set
\[
                         K_e=2r^0_j/r^0_i.
\]
If it crosses in the opposite direction, set \(K_e=r^0_j/(2r^0_i)\). On noncrossing missing edges choose, for example, \(K_e=1\). Every missing crossing edge then has outward midpoint affinity \(\log2\). These ratios are fixed before the following perturbation.

Give each missing edge inverse rate \(c_e=\varepsilon>0\) in each endpoint generator, leaving the respective \(H\)-rates unchanged. Lemma 3.2 gives positive normalized stationary vectors \(p^\varepsilon,q^\varepsilon\) converging to the respective \(H\)-endpoint vectors as \(\varepsilon\downarrow0\). Their normalized geometric midpoint also converges.

There are finitely many cut edges, and every cut affinity at \(\varepsilon=0\) is strictly outward. By continuity, all retain that sign for every sufficiently small positive \(\varepsilon\). Fix one such \(\varepsilon\). Then every edge of \(G\) has finite positive rates at both endpoints, their ratios \(K\) agree, and their geometric midpoint is excluded by the strict cut \(S\).

This proves the noncactus direction and completes Theorem 2.1. No disconnected-support stationary limit, interchange of limits, or zero-rate final realization is used.

# 5. A minimal rational witness and its exact separation

## 5.1. Two positive realizations

Use the diamond and ratios in (2.6). The following table specifies inverse rates in the bookkeeping orientation; forward rates are \(K_ec_e\).

| Edge | \(K_e\) | \(c^p_e\) | \(c^q_e\) |
|:---:|---:|---:|---:|
| 01 | \(1\) | \(1/2\) | \(1/2\) |
| 02 | \(8\) | \(1/2\) | \(1/62\) |
| 03 | \(1/2\) | \(2/5\) | \(1\) |
| 12 | \(1\) | \(1\) | \(1/4\) |
| 23 | \(4\) | \(1/13\) | \(1\) |

For the unnormalized weights \(\widetilde p=(1,3,4,3)\) and
\(\widetilde q=(4,3,1,3)\), direct multiplication gives
\[
\begin{split}
 F(\widetilde p)&=(-2,4,-5/2,-1,13),\\
 J(\widetilde p)&=(-1,2,-1,-1,1),\\
 F(\widetilde q)&=(1,31,-1,2,1),\\
 J(\widetilde q)&=(1/2,1/2,-1,1/2,1).
\end{split}                                               \tag{5.1}
\]
For either current vector, the four components of \(BJ\) are zero. Thus normalization by 11 produces the two stationary probability vectors in (2.7).

The smallest present rate in the two generators is \(1/62\); the largest is 4. Dividing both generators by 4 changes only time units and produces the common rate interval in Theorem 2.2. All five physical edges remain present in both directions.

The normalized geometric midpoint is \(r=(2,3,2,3)/10\). The stationary balance at vertex 1 would require
\[
 (Q^{\mathsf T}r)_1
   =c_{01}(r_0-r_1)+c_{12}(r_2-r_1)
   =-\frac{c_{01}+c_{12}}{10}=0,                          \tag{5.2}
\]
which is impossible for positive \(c_{01},c_{12}\). The rest of the graph cannot supply an incoming edge to vertex 1. This is an exact sign obstruction, independent of any optimization algorithm.

## 5.2. Minimality

Every connected simple graph on at most three vertices is a tree or a triangle and hence is a cactus. Every connected simple four-vertex graph with at most four edges has cycle rank at most one and is also a cactus. Theorem 2.1 therefore excludes any smaller counterexample in vertex count, or in edge count at four vertices. The diamond has four vertices and five edges and realizes the failure.

## 5.3. Simultaneous perturbations of thermodynamics and targets

At each endpoint, all five affinities are nonzero. Their absolute values are at least
\[
                         \delta=\log(4/3).
\]
The two outward cut affinities at the geometric midpoint are
\(\mu=\log(3/2)\).

Perturb each \(\log K_e\), each \(\log\widetilde p_i\), and each
\(\log\widetilde q_i\) independently by at most
\[
                         \varepsilon_0=\frac{\log(4/3)}6. \tag{5.3}
\]
An endpoint affinity changes by at most \(3\varepsilon_0=\delta/2\), so every endpoint sign is preserved. Both endpoint directed-current graphs are strongly connected: the original endpoint currents in (5.1) are positive on all their directed arcs. Lemma 3.1 therefore provides positive kinetic realizations for the perturbed endpoints at their common perturbed \(K\).

The log of an unnormalized midpoint weight is the mean of the two endpoint logs, so each midpoint log weight changes by at most \(\varepsilon_0\). Each cut affinity changes by at most \(3\varepsilon_0\). Since \(\mu>\delta/2\), the two midpoint cut affinities remain strictly outward. Normalization cancels in all affinity differences. This proves an open family of nonconvex examples under joint thermodynamic and composition perturbations.

The common interval \([1/248,1]\) was proved for the displayed rational endpoint generators. It is not asserted with the same endpoints for every member of this perturbation neighborhood.

## 5.4. Exact distance to every realizable target

Let \(x>0\) satisfy \(d_H(x,r)<\log(3/2)\). For \(j=0,2\),
\[
\begin{split}
 \log(x_1/x_j)
 &=\log(r_1/r_j)+\log(x_1/r_1)-\log(x_j/r_j)\\
 &\ge \log(3/2)-d_H(x,r)>0.
\end{split}
\]
Thus \(x_1>x_0,x_2\), and the cut \(\{1\}\) again excludes \(x\). This proves the distance lower bound.

For the matching upper bound, the uniform distribution
\[
                         u=(1,1,1,1)/4
\]
is attained by
\[
                    c=(1,1/7,2,1,1/3).                   \tag{5.4}
\]
The unnormalized currents are \((0,1,-1,0,1)\): the outer triangle circulates and the two edges incident to vertex 1 have zero net current, although their two rates are positive. Directly,
\[
                          d_H(u,r)=\log(3/2).
\]
This proves (2.10). The excluded target lies a definite positive distance from the entire realizable set.

# 6. Why homogeneous thermodynamic probes miss the obstruction

For any \(s\in\mathbb R^V\) with \(\sum_i s_i=0\), normalization in (2.4) cancels:
\[
 \sum_i s_i\log\gamma_t(p,q)_i
  =(1-t)\sum_i s_i\log p_i+t\sum_i s_i\log q_i.              \tag{6.1}
\]
Every real interval is convex. If a two-sided inequality of form (2.11) holds at both attainable endpoints, it holds at every point of their normalized geometric interpolation, in particular at \(r\). The argument applies separately to every member of an arbitrary family, so it proves Corollary 2.3 without requiring finite enumeration of probes.

The same convex-combination argument handles strict affine bounds and affine equalities. In geometric terms, every convex subset of log-ratio space containing the attainable set also contains the line segment between the two endpoints. The strict current cut shows that the actual attainable set does not.

This is directly relevant to conservation-compatible chemical probes in the present model. Their stoichiometric vectors are orthogonal to the conserved all-one vector, so their concentration quotients are homogeneous. The chemical-probe necessary bounds of [LDB26] fit this restriction. They remain valid and informative; passing all such bounds cannot by itself establish joint attainability on the diamond.

The qualification cannot be removed. On the normalized simplex, a log-linear functional with coefficients summing to one need not be affine under normalized geometric interpolation. For example, the cross-entropy functional \(\sum_i r_i\log x_i\) has its unique simplex maximum at \(x=r\). We make no impossibility claim for this broader class, for nonlinear inequalities in log ratios, or for explicit disjunctions of feasible sign chambers.

Nor do we claim that every noncactus ratio assignment defeats convex tests. If the ratios have the form \(K_{ij}=z_j/z_i\) for a positive vector \(z\), detailed balance fixes the stationary composition to \(z/\sum_i z_i\), independently of the factors. The failure is a property that a noncactus topology can support, rather than an unavoidable effect at equilibrium.

# 7. Parallel chemical channels: the complete extension

## 7.1. The channel model and bridge bundles

Let \(M\) have a finite set of individually labeled undirected channels and no self-loops. Distinct channels may join the same pair of vertices. Its underlying simple graph \(H\) has one edge for every adjacent vertex pair. Orient all channels in a bundle consistently, say \(i\to j\), with fixed channel ratios \(K_e>0\) and factors \(c_e>0\). Reversing a channel's bookkeeping orientation replaces its ratio by its reciprocal and rescales its freely variable factor, so this convention loses no generality. The off-diagonal generator rates are
\[
 q_{ij}=\sum_{e:i\to j}c_eK_e,\qquad
 q_{ji}=\sum_{e:i\to j}c_e .                              \tag{7.1}
\]
Currents and affinities remain channelwise quantities. The incidence matrix has one column per channel, and stationarity remains \(BJ=0\). Lemma 3.1 applies with parallel arcs and Lemma 3.2 applies to the aggregated generator. In particular, a channelwise strict one-way cut is still impossible.

Suppose the underlying edge \(ij\) is a bridge of \(H\). Summing stationarity over either component of \(H-ij\) forces the total current of its entire bundle to vanish. Thus, writing \(t=x_j/x_i\),
\[
          t=\frac{\sum_{e\in E_{ij}}c_eK_e}
                   {\sum_{e\in E_{ij}}c_e}.              \tag{7.2}
\]
If all bundle ratios equal \(k\), the only possibility is \(t=k\). Otherwise the possibilities are exactly
\[
             \min_{e\in E_{ij}}K_e< t<\max_{e\in E_{ij}}K_e . \tag{7.3}
\]

For completeness, every strict interior value is obtainable with all channel coefficients positive. Put \(a=\min K_e< b=\max K_e\), choose one channel at each extreme, and let the number of channels be \(m\). Give every channel an initial weight \(\eta>0\). For sufficiently small \(\eta<1/m\),
\[
 t_\eta=\frac{t-\eta\sum_eK_e}{1-m\eta}
\]
still lies strictly between \(a\) and \(b\), by continuity at \(\eta=0\). Distribute the remaining weight \(1-m\eta\) between the two selected extreme channels with proportions \((b-t_\eta)/(b-a)\) and \((t_\eta-a)/(b-a)\). The resulting weights are all positive, sum to one and have weighted mean \(t\). Taking these weights as \(c_e\) proves sufficiency. Strictness of (7.3) follows because positive weights include at least one minimum and one maximum channel. These are elementary weighted-mean facts, not a separate novelty claim.

## 7.2. Proof of the multigraph classification

First assume that \(H\) is a cactus and all its cycle edges have multiplicity one. Aggregate channel currents within each underlying edge. The resulting edge current is a circulation on \(H\). The cycle-space argument of Proposition 4.1 implies zero aggregate current on each bridge bundle and one common current around each coherently oriented simple cycle. On cycle edges there is only one channel, so the exact cycle conditions of Proposition 4.1 remain necessary. On bridge bundles, (7.2) gives the equality or strict interval just proved.

These conditions are also sufficient. Realize each bridge bundle with the positive coefficients of Section 7.1, producing zero aggregate current. Independently assign a common signed current to each nonzero-affinity simple cycle and divide it by the corresponding edge force, exactly as in Proposition 4.1. Assign arbitrary positive coefficients on zero-affinity cycles. The aggregate currents balance on \(H\), so the sum of all channel currents balances on \(M\).

In log-ratio coordinates each bridge bundle contributes either
\[
 y_j-y_i=\log k
 \quad\hbox{or}\quad
 \log(\min_eK_e)< y_j-y_i<\log(\max_eK_e),                  \tag{7.4}
\]
and each simple cycle contributes the affine conditions of Proposition 4.1. We use \(y_o=0\) for the reference coordinate. The exact attainable set is their intersection and is convex.

Conversely, suppose the stated condition fails. If \(H\) is not a cactus, choose the theta from Lemma 4.2 and choose one physical channel for each of its edges. If \(H\) is a cactus but some cycle edge \(AB\) has at least two channels, take two distinct \(AB\) channels as paths \(P_+,P_-\) and the rest of that simple cycle as \(P_0\). In the latter case \(P_0\) has at least two edges and hence an internal vertex. In either case we obtain three edge-disjoint, internally vertex-disjoint channel paths between \(A\) and \(B\), at least one of which has an internal vertex.

The construction in Section 4.3 only requires those properties. It permits outer paths of length one, even when the two paths have the same endpoints. It therefore gives positive endpoint factors on this channel theta and a strict source at an internal vertex \(v\) of \(P_0\). Extend the theta to all vertices by a rooted spanning forest in the underlying graph, choosing one channel for each added forest edge and copying its root's endpoint weights. This connected spanning support has exactly two chosen channels crossing the peak-root cut \(S\).

For every remaining channel, including channels parallel to already chosen ones, fix its ratio according to the rule in Section 4.4: make its midpoint force strictly outward if it crosses \(S\), and choose any positive ratio otherwise. Give every remaining channel factor \(\varepsilon>0\) in both endpoint generators. The aggregated generators converge to their connected-support generators as \(\varepsilon\downarrow0\). Lemma 3.2 and the finite strict margins preserve the cut for sufficiently small positive \(\varepsilon\). All channels are present in the resulting finite positive realizations. The midpoint is excluded. This proves the necessity and Theorem 2.4. \(\square\)

Channelwise thermodynamic ratios must not be silently replaced by a fixed aggregate edge ratio in this argument. From (7.1), the aggregate ratio is a weighted mean that generally changes when the channel factors change. Retaining the individual channels is therefore essential to the model and to the classification.

## 7.3. A minimal three-state, four-channel witness

Order the vertices as \((A,B,v)\). There are two distinct channels from \(A\) to \(B\), one from \(A\) to \(v\), and one from \(v\) to \(B\). Use the following data:

| Channel | \(K_e\) | \(c^p_e\) | \(c^q_e\) |
|:---:|---:|---:|---:|
| \(A\to B\), high ratio | \(8\) | \(1/2\) | \(4/31\) |
| \(A\to B\), low ratio | \(1/8\) | \(8/31\) | \(16\) |
| \(A\to v\) | \(1\) | \(1/2\) | \(4\) |
| \(v\to B\) | \(1\) | \(1\) | \(2\) |

The target distributions and their normalized geometric midpoint are
\[
 p=(1,4,3)/8,\qquad q=(4,1,3)/8,\qquad r=(2,2,3)/7.       \tag{7.5}
\]
Using unnormalized weights \(\widetilde p=(1,4,3)\) and
\(\widetilde q=(1,1/4,3/4)\), the channel currents, in table order, are
\[
 J(\widetilde p)=(2,-1,-1,-1),\qquad
 J(\widetilde q)=(1,-2,1,1).                              \tag{7.6}
\]
At \(A\), the sum of the outgoing signed currents is zero; at \(B\), the sum of the incoming signed currents is zero; at \(v\), the two middle-path currents agree. Thus both normalized endpoints are stationary. At their midpoint,
\[
 (Q^{\mathsf T}r)_v
   =c_{Av}(r_A-r_v)+c_{vB}(r_B-r_v)
   =-(c_{Av}+c_{vB})/7<0,                               \tag{7.7}
\]
for every positive choice of the four channel factors.

All displayed channel rates lie in \([1/31,16]\), so a common rescaling places them in \([1/496,1]\). This witness also has exact exclusion distance \(\log(3/2)\): if \(d_H(x,r)<\log(3/2)\), then \(x_v>x_A,x_B\), and (7.7)'s cut argument excludes \(x\). The uniform distribution \((1,1,1)/3\) is attainable with channel factors \((1,8,1,1)\), whose unnormalized currents are \((7,-7,0,0)\), and lies at distance \(\log(3/2)\). The rates and distance are finite certificates for this witness; no rate budget is added to Theorem 2.4.

Every connected loopless multigraph on two vertices consists of one bridge bundle and has the log-convex interval in (7.2)--(7.3). At three vertices with at most three channels, either the underlying graph is a tree with bridge bundles, or it is a triangle with one channel per edge. Theorem 2.4 makes both cases universally log-convex. Hence (7.5) is minimal first in vertex count and then channel count. It also supplies the homogeneous-probe obstruction of Section 6 in three states. This does not contradict the four-state minimum in Theorem 2.2, which is explicitly for simple graphs.

# 8. Chemical interpretation, design use and limitations

## 8.1. A local-detailed-balance realization

For every edge \(i\to j\), introduce distinct chemostatted fuel and waste species and a reversible mass-action reaction
\[
                    X_i+F_e\rightleftharpoons X_j+W_e.    \tag{8.1}
\]
Choose dimensionless standard activities so that the internal and reservoir standard chemical potentials are equal, fix reservoir activities
\([F_e]=K_e\), \([W_e]=1\), and choose equal microscopic forward and reverse kinetic coefficients \(c_e\). The effective rates on the internal species are exactly (2.1). The forward-to-reverse flux ratio is
\[
          \frac{c_e[F_e]x_i}{c_e[W_e]x_j}
                   =K_ex_i/x_j=\exp(A_e(x)).
\]
Thus each reaction obeys local detailed balance. Reservoirs supply or absorb the chemical free energy around nonzero-affinity cycles. The construction is an open chemostatted network, not a closed equilibrium network with inconsistent equilibrium constants.

Multiplying both microscopic coefficients on an edge preserves its ratio and models an ideal independently adjustable catalytic activity. The \(X\)-moiety total is conserved. The reservoirs and rate coefficients are finite and strictly positive for the explicit example. This is a thermodynamically consistent theoretical realization; a specific molecule, catalyst library or experimentally tested implementation is not supplied.

## 8.2. A concrete design decision

Suppose a designer has two feasible target compositions at the same reservoir conditions and proposes a multiplicative compromise, obtained by interpolating their log concentration ratios. For a cactus, Proposition 4.1 certifies that the compromise has some positive kinetic realization. The proof constructs one by retaining the permitted cycle directions and dividing cycle currents by the new edge forces.

For the diamond targets (2.7), the proposed compromise fails even though every valid homogeneous scalar probe accepts it. Neither increasing nor decreasing positive rate factors can repair its stationary balance. In this model one must instead change the target, change at least one fixed thermodynamic ratio, or change the reaction topology. Adding more inequalities of the same homogeneous log-affine type cannot certify the omitted joint constraint.

The cut certificate makes the failure transparent: a group of internal states cannot sustain net outward flux on every boundary reaction at stationarity. Lemma 3.1 supplies the corresponding exact feasibility test on arbitrary graphs. Its graph algorithm and the cactus classification serve different roles: the former checks a particular target at a particular \(K\), while the latter characterizes the topologies guaranteeing convexity for every \(K\).

## 8.3. Limits of the statements

Both classifications assume reciprocal positive channel support, independently variable activities, fixed channel ratios and linear internal dynamics. Theorem 2.1 concerns simple graphs; Theorem 2.4 gives the different condition for loopless multigraphs. They do not classify all particular ratio assignments on a topology outside the universal class. They do not impose a prescribed relaxation time or bound the cost of an optimal realization.

For example, two internal states joined by three parallel reversible channels have the log-convex interval in Section 7.1. This multigraph is not a cactus in the edge-unique-cycle sense, so the simple-graph hypothesis in Theorem 2.1 cannot be deleted without replacing its criterion. Conversely, duplicating an edge on a three-state cycle can permit nonconvexity, as Section 7.3 proves. The exact criterion distinguishes these two operations.

Likewise, the theorem does not establish a corresponding topology classification for nonlinear mass-action systems, shared enzyme constraints, time-dependent kinetic control, or partial observations. Varying \(c\) generally changes stationary currents and entropy-production rates; fixed thermodynamic ratios must not be described as fixed dissipation power. The argument does not identify a new universal microscopic law or establish experimental efficacy.

# 9. Reproducibility and evidence

The mathematical arguments above establish the arbitrary finite-graph statements. Supplementary Python programs use exact rational arithmetic to reconstruct the diamond generators, independently solve their stationary linear systems, verify every current balance and rate interval, and check the uniform distribution attaining the projective-distance bound. Additional finite tests instantiate theta subdivisions, attached trees, restored positive edges, cactus boundary cases, positive bridge-bundle mixtures and the minimal parallel-channel obstruction. These finite checks can catch construction or transcription errors; they do not replace the general proof.

The accompanying computational certificates check finite cases. The mathematical conclusions follow from the written proofs. This manuscript does not supply a completed Lean proof or external peer review. Any later formalization must retain strict positivity, the distinct simple-graph and multigraph hypotheses, channelwise fixed ratios and the homogeneous-probe restriction.

# References

[LDB26] Shiling Liang, Paolo De Los Rios and Daniel Maria Busiello.
Thermodynamic Space of Chemical Reaction Networks.
*Physical Review X* **16**, 041026 (2026).
DOI: [10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5).
Author version: [arXiv:2407.11498v4](https://arxiv.org/abs/2407.11498v4).
The comparison uses the chemical-probe construction, the concentration bounds and the linear-network conservation law.

[MN13] Christian Maes and Karel Netočný.
Heat Bounds and the Blowtorch Theorem.
*Annales Henri Poincaré* **14**, 1193-1202 (2013).
DOI: [10.1007/s00023-012-0214-8](https://doi.org/10.1007/s00023-012-0214-8).
Author version: [arXiv:1207.1122v2](https://arxiv.org/abs/1207.1122v2).

[MR16] Stefan Müller and Georg Regensburger.
Elementary Vectors and Conformal Sums in Polyhedral Geometry and their Relevance for Metabolic Pathway Analysis.
*Frontiers in Genetics* **7**, 90 (2016).
DOI: [10.3389/fgene.2016.00090](https://doi.org/10.3389/fgene.2016.00090).

[MBSM17] X. Flora Meng, Ania-Ariadna Baetica, Vipul Singhal and Richard M. Murray.
Recursively constructing analytic expressions for equilibrium distributions of stochastic biochemical reaction networks.
*Journal of the Royal Society Interface* **14**, 20170157 (2017).
DOI: [10.1098/rsif.2017.0157](https://doi.org/10.1098/rsif.2017.0157).

[MJ20] Stefan Müller and Badal Joshi.
Detailed Balance = Complex Balance + Cycle Balance: A Graph-Theoretic Proof for Reaction Networks and Markov Chains.
*Bulletin of Mathematical Biology* **82**, 116 (2020).
DOI: [10.1007/s11538-020-00792-1](https://doi.org/10.1007/s11538-020-00792-1).
