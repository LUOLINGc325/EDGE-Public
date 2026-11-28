# Topology, Curvature, and Irreparable Congestion Effects in Radial Charging Networks

## Abstract

We study how optimized charging power per vehicle responds to populations in a common resistance-to-reactance-ratio, angle-free AC model. On a regular active-voltage face, the response is governed by a positive-semidefinite kernel with a positive null vector. Its nonzero graph has a component partition independent of positive diagonal utility curvature. Curvature can make every cross effect nonpositive if and only if the number of these components equals the codimension of the face. Otherwise every curvature vector leaves positive cross effects, with a lower bound given by the excess nullity. This criterion yields a topology obstruction for radial charging networks. For every fixed load-connected tree with at least two terminal leaves, every fixed positive conductance profile, and every fixed common relative curvature in $(0,1)$, we construct fixed power utilities, fixed positive populations, and fixed finite inactive caps whose globally optimal allocations have positive cross elasticities bounded away from zero as the voltage floor tends to one. At least one fewer than the number of terminal leaves distinct pairs have this property. An explicit symmetric family uses identical utilities and has limiting leaf-to-leaf elasticity $3/14$ for two leaves and square-root utility. Combined with a self-contained uniform path estimate, the result identifies outward rooted chains as exactly the topologies admitting uniform high-voltage protection at each positive relative-curvature floor. A separate four-load path family has critical curvature $(8/27)(1-v)^3+O((1-v)^4)$; the constant is optimal within its stated parameter family. All nonlinear constructions have a direct global support certificate over the full second-order-cone relaxation. The results are local population comparative statics on strict regular faces, not claims about unrestricted complex AC power flow, active-set transitions, or stochastic stability.

**Keywords:** congestion monotonicity; network utility allocation; radial power networks; relative curvature; comparative statics; signed Laplacian.

## 1. Introduction and relation to previous work

In an increasing, strictly concave resource allocation problem, an increase in one population need not reduce the optimal rate received by every other population. Whether it does so depends on the feasible geometry as well as the utility functions. Radial electric-vehicle charging makes this distinction concrete: voltages create overlapping capacity restrictions, and their active normals can differ substantially from link-capacity normals in communication networks.

Aveklouris, Vlasiou, and Zwart [AVZ20, Section 6] formulate a congestion-monotonicity conjecture for a simplified AC *line*. Their Section 6.1 already gives a numerical counterexample on the three-load branching tree $0\to1\to\{2,3\}$, for both AC and linearized DistFlow constraints. Consequently, neither tree nonmonotonicity nor its survival under linearization is a new assertion here. The question addressed by the present work is stronger: can a fixed positive amount of utility curvature and arbitrarily high voltage protect general radial topologies, or is there a structural obstruction that survives both protections?

The main contribution is the following quantified obstruction, together with its complementary positive topology classification.

> For every fixed load-connected rooted tree with at least two terminal leaves, every fixed positive conductance profile, and every fixed $0\lt \alpha\lt 1$, there are fixed positive utility weights, populations equal to one, and fixed finite inactive caps such that, for every sufficiently small voltage deficit, the unique global aggregate optimum has all terminal voltage floors strictly active and at least one fewer than the number of leaves fixed pairs with positive cross elasticities bounded away from zero.

The quantifiers matter. The topology and conductances do not change as the voltage floor tends to one. Neither the utility weights nor populations change. The anomalous response persists in relative rather than merely absolute terms. The construction also supplies positive loads at every vertex and a global certificate against all relaxed feasible allocations. Thus it does not rely on a hypothetical active set or on a local stationary point.

The mechanism is expressed by a finite-dimensional curvature classification. If $T$ is a full-column-rank tangent matrix, $B\succeq0$ its weighted curvature, and $q>0$ a normal vector, then the kernel

$$
K_D=T(B+T^{\mathsf T}DT)^{-1}T^{\mathsf T},\qquad D>0\text{ diagonal},
\tag{1.1}
$$

has a component partition independent of $D$. If its nullity is $k$ and this graph has $c$ components, then $c\le k$. Some positive curvature makes every off-diagonal entry nonpositive exactly when $c=k$; in that case every positive diagonal ray is eventually good. If $c\lt k$, at least $k-c$ positive unordered pairs remain for every curvature vector. Multiple active leaf floors on a load-connected tree force $c=1$, so every additional independent active floor contributes to the obstruction.

These statements distinguish three regimes: all positive curvatures work, sufficiently strong curvatures can work, and no curvature vector can repair the entire sign pattern. The criterion depends on the curved response family, not just on the normal space. We give an example in which the normal space admits disjoint positive block generators, but the face curvature couples those blocks and prevents complete repair.

The positive side is a path bound proved in Appendix A. On a regular outward rooted chain, all cross effects are strictly negative whenever the operating relative curvatures satisfy

$$
\gamma_i=-\frac{p_i u_i''(p_i)}{u_i'(p_i)}\ge\rho>
\frac{8v^2(1-v)}{(2v-1)^3}.
\tag{1.2}
$$

The bound is independent of chain length, positive impedance ratios, and minimum positive loads. Together with the branching construction, it gives the precise rooted-topology boundary: every nonfeeder vertex must have at most one child. A separate path result locates a more severe small-curvature failure family, with a cubic critical exponent and an explicit optimal coefficient within that family. It does not close the gap between a cubic counterexample scale and the first-order sufficient bound (1.2).

### 1.1. What is inherited, and what is added

The implicit-function sensitivity method is classical. Reed and Zwart [RZ14] establish sensitivity properties for rate-constrained bandwidth-sharing networks and use them in stochastic limit theorems. Our use of differentiated optimality equations does not itself supply a new general sensitivity theorem, nor does a local sign failure imply any failure of stochastic stability or convergence.

Positive-semidefinite Z-matrices, inverse positivity, and graph-Laplacian nullspaces are also standard [Johnson82, Chung97]. The diagonal resolvent identity and the large-curvature projection limit below are elementary matrix tools. Their role is to identify a curvature-invariant obstruction and to transfer it, with full realizability and nonvanishing elasticities, to every fixed branching tree in the specified charging model.

There are close connections to gross substitutes. Danilov, Koshevoy, and Lang [DKL03] study quasi-polymatroid face geometry and continuous gross substitution. Fujishige and collaborators [FMKT04] study polybasic polyhedra. Chen and Li [CL24] connect S-convexity, gross substitutability, and inverse-M Hessian conditions. We therefore treat the flat-face exchange interpretation and inverse-M closure as established foundations rather than as a new global characterization of substitutes. Our curved criterion retains the interaction with $B$ and applies at arbitrary codimension; the AC consequence additionally depends on a realizable simultaneous-leaf construction. The definition of monotone packing scheduling in Im, Kulkarni, and Munagala [IKM18] provides another relevant comparison, but its global discrete-job setting is different from the continuous, local population derivatives considered here. We do not claim to classify that entire scheduling class. The more recent dual-submodularity framework of Galichon, Hsieh, and Sylvestre [GHS26] is likewise a broader comparative-statics framework, not a source of the specific radial-tree construction proved below.

For power networks, Gan, Li, Topcu, and Low [GLTL15] establish exact convex relaxation under checkable conditions in a broader radial OPF model. Our support certificate is direct and specialized; it does not replace their general exactness results. Dvijotham, Mallada, and Simpson-Porco [DMS17] concern high-voltage solutions and injection-to-voltage properties, whereas our parameter is population and our observable is the rate at an optimized allocation. Christianen, Vlasiou, and Zwart [CVZ24] compare distribution-network models and their feasible performance regions; the result here is a population-response topology classification.

The sources have unequal accessibility. The original charging preprint, its formal successor [AVZ22], the cited author manuscripts for [RZ14], [GLTL15], [IKM18], [DMS17], and [CVZ24], and the current [GHS26] preprint were available in full. For [DKL03], indexed original text supplied the relevant definition and theorem, but a complete publisher PDF was unavailable. For [FMKT04], only metadata and the abstract were checked. For [CL24], official metadata, the abstract, its complete online supplement, and the corresponding author's thesis material were available; the complete final main article was unavailable. No proof below depends on an unexamined theorem from these limited-access sources, and absence of a matching result in this search is not a proof of originality.

### 1.2. Scope and organization

Sections 2--3 develop the nonlinear certificate, response formula, and curvature obstruction. Sections 4--6 prove the arbitrary-tree construction, topology boundary, and explicit identical-utility family. Section 7 proves the cubic path result. Appendix A supplies the full positive path estimate required by the topology theorem.

The physical model throughout is the angle-free, common resistance-to-reactance-ratio specialization of the simplified AC model. There is one class at each load vertex, continuous positive populations, a common lower voltage bound, and finite station and per-vehicle caps that are strictly inactive at the operating points. There is no additional capacity constraint coupling independent feeder components. Population derivatives are taken within the resulting regular neighborhoods. We do not classify arbitrary active-set changes, unequal voltage floors, binding charging caps, multiple classes at one node, or unrestricted complex AC equations. In particular, regular-face differentiability here does not resolve the removal of the strict-complementarity hypothesis in the AC Lipschitz discussion of [AVZ22, Lemma 3.1].

## 2. Model, global certificate, and local response

### 2.1. Nodal formulation

Let $\mathcal T$ be a finite rooted tree with feeder $0$, voltage $V_0=1$, and load vertices $I=\{1,\ldots,n\}$. Every edge has resistance $r_{ij}>0$ and reactance $x_{ij}=\kappa r_{ij}$ for a common $\kappa>0$; write $g_{ij}=g_{ji}=r_{ij}^{-1}$. Let $L$ be the grounded weighted Laplacian: $L_{ii}=\sum_{j\sim i}g_{ij}$ and $L_{ij}=-g_{ij}$ on load-to-load edges. Put $h=L\mathbf1$, so $h_i=g_{0i}$ when $i$ is adjacent to the feeder and otherwise $h_i=0$. Define

$$
\tau=h-LV,\qquad
\Lambda(V)=\operatorname{diag}(V)\tau.
\tag{2.1}
$$

This is the nodal charging formulation of the stated common-ratio model. In the edge formulation, elimination by subtree sums gives

$$
\lambda_i(W)=\sum_{j\sim i}g_{ij}(W_{ij}-W_{ii}),\qquad W_{00}=1.
\tag{2.2}
$$

To check the elimination on a tree, put $\Delta W_e=W_{ii}+W_{jj}-2W_{ij}$ on edge $e=ij$. The active and reactive loss terms satisfy $\ell_e^P+\kappa\ell_e^Q=\Delta W_e/r_e$. If $e$ enters vertex $i$, the branch voltage equation divided by $r_e$ gives $S_e=(W_{\pi(i),i}-W_{ii})/r_e$, equal to the total downstream real load plus $\sum_{f\text{ strictly downstream}}\Delta W_f/r_f$. Subtract the equations for all child edges $f=ij$. The resulting nodal balance is $\lambda_i=S_e-\sum_{j\text{ child}}(S_{ij}+\Delta W_{ij}/r_{ij})$. Each child summand equals $(W_{ii}-W_{ij})/r_{ij}$, which proves (2.2). This elimination does not require rank-one edge matrices. At a rank-one voltage point $W_{ij}=V_iV_j$, equation (2.2) is exactly (2.1). Alternatively, (2.2) and the following constraints specify the mathematical allocation model directly.

The relaxed feasible set imposes $v^2\le W_{ii}\le1$, nonnegative loads, the edge second-order-cone constraints $W_{ij}^2\le W_{ii}W_{jj}$, and finite station and per-vehicle caps $\lambda_i\le\bar\lambda_i$ and $\lambda_i\le z_i\bar p_i$. An optional nonnegativity condition on $W_{ij}$ does not affect any argument. Since all $g_{ij}$ are positive, each product point with $V_i\in[v,1]$ and $\Lambda(V)\ge0$ is feasible when its caps allow it. The relaxed set is convex and compact.

For a population vector $z>0$, the objective is

$$
\Phi_z(\lambda)=\sum_{i=1}^n z_i u_i(\lambda_i/z_i),
\qquad p_i=\lambda_i/z_i.
\tag{2.3}
$$

Every utility is continuous and finite at zero, twice continuously differentiable on $(0,\infty)$, strictly increasing, with $u_i''\lt 0$ and $u_i'(0+)=\infty$. Only positive rates are differentiated. Strict concavity implies uniqueness of the optimal aggregate vector whenever it exists. At an optimum with all power caps strictly slack, every edge must attain its upper SOC bound: increasing a strictly smaller $W_{ij}$ slightly with its diagonals fixed would increase the incident load or loads and improve the strictly increasing objective while preserving feasibility. Thus such an optimum is a product point with $W_{ij}=\sqrt{W_{ii}W_{jj}}$ on every edge.

### 2.2. A global supporting quadratic

Assume a product point satisfies $1/2\lt V_i\lt 1$ and $\tau_i>0$. Its Jacobian is

$$
J=\operatorname{diag}(\tau)-\operatorname{diag}(V)L,
\qquad J(\mathbf1-V)=\tau\mathbin{\odot}(\mathbf1-2V)\lt 0,
\tag{2.4}
$$

where $\odot$ denotes entrywise multiplication. As $-J$ is a Z-matrix with a strictly positive vector mapped to a strictly positive vector, it is a nonsingular M-matrix. For completeness, scaling its columns by that vector makes each diagonal entry exceed the sum of the absolute off-diagonal entries in its row; a Neumann series then gives inverse nonnegativity. On each connected load component, irreducibility makes the inverse strictly positive.

Let $S\subset I$ be the active floor set, $V_a=v$ for $a\in S$, and $F=I\setminus S$, with $V_f>v$ for $f\in F$. Suppose

$$
q>0,\quad J^{\mathsf T}q=-\mu,\qquad
\mu_a>0\ (a\in S),\quad \mu_f=0\ (f\in F).
\tag{2.5}
$$

Write $Q=\operatorname{diag}(q)$ and $C=QL+LQ$. A direct substitution gives

$$
CV=Qh+\mu.
\tag{2.6}
$$

The congruence $\operatorname{diag}(V)C\operatorname{diag}(V)$ has off-diagonal edge entries $-g_{ij}(q_i+q_j)V_iV_j$ and row sums $V_i(q_i h_i+\mu_i)\ge0$. Its energy is a sum of positive edge difference squares and these nonnegative grounding terms. Each load component has a feeder-adjacent vertex with a strictly positive grounding term. Therefore $C\succ0$.

**Proposition 2.1 (global support).** Under (2.5), for every $U$ with $U_a\ge V_a$ on $S$,

$$
q^{\mathsf T}[\Lambda(U)-\Lambda(V)]
=-\mu^{\mathsf T}(U-V)-\tfrac12(U-V)^{\mathsf T}C(U-V)\le0.
\tag{2.7}
$$

The same $q$ supports $\Lambda(V)$ against every relaxed feasible allocation. If $u_i'(p_i)=q_i$ at $p_i=\Lambda_i(V)/z_i$, then $\Lambda(V)$ is the unique global optimal aggregate allocation.

**Proof.** The map $q^{\mathsf T}\Lambda$ is quadratic, with gradient $J^{\mathsf T}q=-\mu$ at $V$ and Hessian $-C$, proving the identity and inequality. For a relaxed point, put $U_i=\sqrt{W_{ii}}$. Each internal edge has positive coefficient $g_{ij}(q_i+q_j)$ in $q^{\mathsf T}\lambda(W)$; a feeder edge has positive coefficient $g_{0i}q_i$. Thus $W_{ij}\le U_iU_j$ implies

$$
q^{\mathsf T}\lambda(W)\le q^{\mathsf T}\Lambda(U)\le q^{\mathsf T}\Lambda(V).
$$

Concavity gives $\Phi_z(\lambda)\le\Phi_z(\Lambda(V))+q^{\mathsf T}(\lambda-\Lambda(V))$, and strict concavity makes the aggregate maximizer unique. This compares with the full relaxation and does not assume that the optimizer was already known to be a product point. $\square$

### 2.3. Curvature response and admissible utilities

Put

$$
T=J_{:F},\quad B=C_{FF},\quad
D_i=-\frac{u_i''(p_i)}{z_i}>0,\quad
M_D=B+T^{\mathsf T}DT,\quad K_D=TM_D^{-1}T^{\mathsf T}.
\tag{2.8}
$$

Here $D=\operatorname{diag}(D_i)$, and an empty $F$ is interpreted separately as $K_D=0$. Otherwise $T$ has full column rank because $J$ is nonsingular; $B\succ0$ and $M_D\succ0$. Assume all caps are strictly inactive at the reference allocation.

**Proposition 2.2 (response of global optima).** In a neighborhood of $z$, the unique global aggregate optimizer and its rates are continuously differentiable, with the same active floor set, and

$$
\frac{\partial p_i}{\partial z_j}
=\frac{D_jp_j}{z_i}(K_D)_{ij}
-\mathbf1_{\{i=j\}}\frac{p_i}{z_i}.
\tag{2.9}
$$

All own-population derivatives are strictly negative. A cross-population derivative has precisely the sign of the corresponding off-diagonal entry of $K_D$.

**Proof.** With $V_S=v\mathbf1$ fixed, free-voltage stationarity reads $T^{\mathsf T}u'(\Lambda(V)/z)=0$. Its derivative with respect to $V_F$ is $-M_D$: differentiating the Jacobian contributes $-B$, and differentiating the utility marginal contributes $-T^{\mathsf T}DT$. The implicit-function theorem gives a local branch with

$$
dV_F=M_D^{-1}T^{\mathsf T}D\operatorname{diag}(p)\,dz.
$$

The strict floor multipliers, positive loads, free-voltage gaps, and cap slack persist by continuity. Proposition 2.1 then certifies every nearby branch point as the unique global aggregate optimum. Dividing $d\lambda=T\,dV_F$ by $z$ and differentiating the denominators gives (2.9).

The kernel is positive semidefinite, with $\ker K_D=\ker T^{\mathsf T}$ and $q\in\ker K_D$. More generally if $B\succeq0$, set $R=T^{\mathsf T}DT$, $U=D^{1/2}TR^{-1/2}$, and $H=R^{-1/2}BR^{-1/2}\succeq0$. Then

$$
D^{1/2}K_DD^{1/2}=U(I+H)^{-1}U^{\mathsf T}\preceq UU^{\mathsf T}\preceq I.
$$

The range of $U$ is orthogonal to $D^{-1/2}q$, whose coordinates are all positive. Every diagonal entry of the projector $UU^{\mathsf T}$ is consequently strictly smaller than one. Thus $D_i(K_D)_{ii}\lt 1$, proving strict negativity of the own effect. When $F$ is empty, (2.9) gives it directly. $\square$

**Lemma 2.3 (realization of every positive local curvature).** At any prescribed $p,q,d>0$, an admissible utility can satisfy $u'(p)=q$ and $-u''(p)=d$.

**Proof.** Put $\rho=pd/q>0$, choose $0\lt a\lt \min(1,\rho)$, and set $b=(\rho-a)/p>0$. Define

$$
u'(x)=q(x/p)^{-a}\exp[-b(x-p)],\qquad
u(x)=\int_0^x u'(t)\,dt.
\tag{2.10}
$$

Integrability at zero follows from $a\lt 1$. The derivative is positive, decreases strictly, diverges at zero, and has logarithmic derivative $-a/x-b$. At $p$ this gives the required slope and curvature. Apply this coordinatewise with $d=D_i z_i$. For a prescribed common $0\lt \alpha\lt 1$, the simpler power utility $u_i(x)=q_i p_i^\alpha x^{1-\alpha}/(1-\alpha)$ realizes $D_i=\alpha q_i/\lambda_i$. $\square$

## 3. Curvature repair and the obstruction from multiple normals

In this section, $T$ is any real $n\times r$ full-column-rank matrix, $B\succeq0$ is symmetric, and $q>0$ lies in $\ker T^{\mathsf T}$. Put $k=n-r\ge1$, and define $K_D$ by (1.1) for positive diagonal $D$. A Z-matrix means a real matrix whose off-diagonal entries are nonpositive. These algebraic statements do not assert that every such triple is realizable by a physical network.

### 3.1. An invariant partition

**Lemma 3.1 (diagonal resolvent and invariant components).** For positive diagonal $D,E$,

$$
K_D=K_E[I+(D-E)K_E]^{-1}.
\tag{3.1}
$$

The graph on $I$ having an edge $ij$ whenever $(K_D)_{ij}\ne0$ has a connected-component partition independent of $D$. If this partition has $c$ blocks, then $c\le k$.

**Proof.** Sylvester's determinant identity gives

$$
\det[I+(D-E)K_E]
=\frac{\det(B+T^{\mathsf T}DT)}{\det(B+T^{\mathsf T}ET)}>0.
$$

The rectangular resolvent identity, or direct multiplication using $M_D=M_E+T^{\mathsf T}(D-E)T$, proves (3.1); no sign assumption on $D-E$ is needed. Every coordinate block decomposition of $K_E$ is preserved by its right side, since $D-E$ is diagonal. Reversing $D$ and $E$ proves equality of component partitions. Individual zero entries need not be invariant. In each block, the restriction of $q$ is a positive null vector. The sum of block nullities is $k$, so $c\le k$. $\square$

### 3.2. Exact criterion and the curvature trichotomy

**Theorem 3.2 (existence of curvature repair).** The following are equivalent:

1. Some positive diagonal $D$ makes $K_D$ a Z-matrix.
2. The invariant component count satisfies $c=k$.
3. Every invariant block has nullity one.
4. For every positive diagonal $R$, all sufficiently large $t$ make $K_{tR}$ strictly negative off the diagonal within each nonsingleton block and zero between blocks.

If $c\lt k$, every positive diagonal curvature leaves a strictly positive off-diagonal entry.

**Proof.** Conditions 2 and 3 are equivalent because each block already has a positive null vector. If condition 1 holds, $QK_DQ$ is a positive-semidefinite Z-matrix with zero row sums, hence a graph Laplacian. Its energy is

$$
\sum_{i\lt j}[-(QK_DQ)_{ij}](x_i-x_j)^2.
$$

Its null vectors are exactly those constant on every connected component. Thus $k=c$; this includes zero singleton blocks.

Conversely suppose $c=k$. For fixed $R>0$, set $G=T^{\mathsf T}RT$, $U=R^{1/2}TG^{-1/2}$, and $H=G^{-1/2}BG^{-1/2}\succeq0$. Then $U^{\mathsf T}U=I$ and

$$
tR^{1/2}K_{tR}R^{1/2}
=Ut(H+tI)^{-1}U^{\mathsf T}\longrightarrow P=UU^{\mathsf T}.
\tag{3.2}
$$

On a block $C_b$, the orthogonal complement of the range of $U$ is the single direction $w_i=q_i/\sqrt{R_i}$, $i\in C_b$. For distinct $i,j$ in that block,

$$
P_{ij}=-\frac{w_iw_j}{\sum_{\ell\in C_b}w_\ell^2}\lt 0.
\tag{3.3}
$$

There are finitely many such pairs, so they are all negative for sufficiently large $t$. Cross-block entries remain zero by Lemma 3.1. This proves condition 4, which implies condition 1. The contrapositive gives the final assertion. $\square$

The proof gives an explicit finite-dimensional threshold. Put $\beta=\|H\|_2$ and let $s$ be the minimum of $w_iw_j/(\sum_{\ell\in C_b}w_\ell^2)$ over distinct pairs in nonsingleton blocks. If such a block exists, $s>0$ and $t>\beta/s$ suffices, because the operator-norm error in (3.2) is at most $\beta/t$. If $\beta=0$, every $t>0$ works. If all blocks are singletons, $K_D=0$ and no threshold is needed. The threshold can depend on the geometry and the ray.

**Proposition 3.3 (upward closure and all-curvature criterion).** If $K_D$ is a Z-matrix and $\Delta\ge0$ is diagonal, then $K_{D+\Delta}$ is a Z-matrix. If every entry of $\Delta$ is positive, its off-diagonal entries are strictly negative within each nonsingleton invariant block. If $B\succ0$, put $K_0=TB^{-1}T^{\mathsf T}$. Then

$$
K_D\text{ is a Z-matrix for every }D>0
\quad\Longleftrightarrow\quad K_0\text{ is a Z-matrix}.
\tag{3.4}
$$

**Proof.** For $\Delta>0$, equation (3.1) becomes

$$
K_{D+\Delta}=\Delta^{-1/2}
\left[I-(I+\Delta^{1/2}K_D\Delta^{1/2})^{-1}\right]\Delta^{-1/2}.
\tag{3.5}
$$

The middle inverse is entrywise nonnegative, because its argument is a positive-definite Z-matrix; it is strictly positive within each irreducible block. This proves the sign statement. Replace a merely nonnegative $\Delta$ by $\Delta+\varepsilon I$ and let $\varepsilon\downarrow0$. When $B\succ0$, the same formula with base $D=0$ proves sufficiency in (3.4); continuity as $D\downarrow0$ proves necessity. These are standard inverse-M closure arguments [Johnson82]. $\square$

For $B\succ0$, Theorem 3.2 and (3.4) give an exact trichotomy: all positive curvatures work; some sufficiently large curvatures work but some small curvatures fail; or no positive curvature vector works. For a prescribed positive diagonal lower bound $R$, every $D\ge R$ works if and only if $K_R$ is a Z-matrix.

### 3.3. Normal-space information and its limitation

If $\ker T^{\mathsf T}$ cannot be written

$$
\operatorname{span}\{q\mathbf1_{C_1},\ldots,q\mathbf1_{C_k}\}
\tag{3.6}
$$

for a partition into $k$ nonempty coordinate blocks, Theorem 3.2 shows that every curvature leaves a positive cross entry. The converse to this normal-space test is false for curved faces. For example, take

$$
T=\begin{pmatrix}1&0\\-1&0\\0&1\\0&-1\end{pmatrix},\qquad
B=\begin{pmatrix}2&1\\1&2\end{pmatrix},\qquad q=\mathbf1.
\tag{3.7}
$$

Its normal space has the form (3.6) for blocks $\{1,2\}$ and $\{3,4\}$. Nevertheless $B+T^{\mathsf T}DT$ has off-diagonal entry one, and its inverse has a strictly negative off-diagonal entry. Multiplication by the opposite-sign column pairs produces both positive and negative cross-block entries. The graph of $K_D$ is connected, so $c=1\lt k=2$ for every $D$. Increasing curvature makes the obstruction small but never removes all its positive entries.

When $B=0$, condition (3.6) is both necessary and sufficient; it gives, on each block,

$$
(K_D)_{C_b}=D_{C_b}^{-1}
-\frac{D_{C_b}^{-1}q_{C_b}q_{C_b}^{\mathsf T}D_{C_b}^{-1}}
{q_{C_b}^{\mathsf T}D_{C_b}^{-1}q_{C_b}}.
\tag{3.8}
$$

This follows because $K_D$ is the constrained inverse of $D$ on the orthogonal complement of the block normal. Its off-diagonal entries have the required sign for every $D$. The relation to established flat-face exchange geometry [DKL03, FMKT04] is immediate; (3.8) is not asserted as a new global substitutes characterization.

### 3.4. Counting positive cross effects

**Theorem 3.4 (excess-nullity bound).** Let $K\succeq0$ have a positive null vector $q$, nullity $k$, and $c$ connected components in its nonzero off-diagonal graph. Then at least $k-c$ unordered off-diagonal pairs are strictly positive. The incidence vectors of those pairs span a space of dimension at least $k-c$.

**Proof.** Put $\mathcal L=QKQ$. It has zero row sums. Split its signed-Laplacian representation as

$$
\mathcal L=\mathcal L_+
-\sum_{i\lt j:\,\mathcal L_{ij}>0}\mathcal L_{ij}(e_i-e_j)(e_i-e_j)^{\mathsf T},
\tag{3.9}
$$

where $\mathcal L_+$ has positive edge weights $-\mathcal L_{ij}$ on pairs with $\mathcal L_{ij}\lt 0$. Its graph has the same connected components as the full graph. To prove this, let $x$ be the indicator of a component of the negative-entry graph. Then $x^{\mathsf T}\mathcal L_+x=0$. Formula (3.9) would make $x^{\mathsf T}\mathcal Lx\lt 0$ if any positive entry crossed that component. Positive semidefiniteness excludes such an edge. Thus no nonzero edge crosses it, proving the claim.

Write the subtracted term as $PP^{\mathsf T}$, with columns $\sqrt{\mathcal L_{ij}}(e_i-e_j)$. Rank subadditivity gives

$$
n-c=\operatorname{rank}\mathcal L_+
\le\operatorname{rank}\mathcal L+\operatorname{rank}P
=n-k+\operatorname{rank}P.
$$

Hence $\operatorname{rank}P\ge k-c$, and the number of positive pairs is at least that large. Congruence preserves nullity, graph components, and entry signs. $\square$

**Corollary 3.5 (several active leaf floors).** On a load-connected tree satisfying Section 2, if $k\ge2$ voltage floors are strictly active, every positive local utility-curvature vector has at least $k-1$ positive unordered cross-response pairs.

**Proof.** For every block $C_b$ of $K_D$, the truncated vector $q\mathbf1_{C_b}$ belongs to $\ker T^{\mathsf T}$. At a free vertex $f\notin C_b$, its equation is

$$
\sum_{i\in C_b}J_{if}q_i=0.
$$

All nonzero terms are positive. Hence no load neighbor of $f$ belongs to that block. It follows that every load-tree edge with a free endpoint joins vertices in the same block.

Positive currents imply strict voltage decrease along every outward edge: summing $\tau=h-LV$ over a child subtree gives $g_e(V_{\mathrm{parent}}-V_{\mathrm{child}})=\sum_{i\text{ downstream}}\tau_i>0$. Under a common floor, an active vertex must therefore be a terminal leaf. With at least two active vertices there is a free vertex, and no edge joins two active leaves. Every load edge has a free endpoint, so the full connected load tree lies in one kernel block: $c=1$. Since $J$ is nonsingular, $\operatorname{rank}T=|F|$ and $\dim\ker K_D=k$. Theorem 3.4 and the positive prefactor in (2.9) conclude the proof. $\square$

The corollary is conditional on the stated active set; it does not assert that all leaves are active at arbitrary populations or weights. The pairs can depend on curvature, and no magnitude lower bound follows from rank alone. The next construction closes these realizability and magnitude gaps.

## 4. Fixed branching trees at high voltage

Throughout this section, the rooted network is a fixed finite tree with feeder
vertex $0$. Its $n$ load vertices form a connected graph, so the feeder has one
child. Every edge conductance is fixed and strictly positive. Let $S$ be the
set of its $m$ terminal load vertices, and let $F$ be the remaining load
vertices. We assume $m\geq2$. Voltage upper bounds are one, all load vertices
have the common lower bound $v$, and station and per-vehicle power caps are
strictly inactive at the operating points considered below. There is no
additional shared feeder-power constraint.

The first result fixes the topology, impedances, utilities, and populations
before taking the voltage floor to nominal voltage. Its positive effects are
quantified by the population elasticity

$$
E_{ij}(v)=\frac{z_j}{p_i}\frac{\partial p_i}{\partial z_j}.
\tag{4.1}
$$

**Theorem 4.1 (fixed-parameter obstruction on every branching tree).**
Fix the tree and its positive conductances as above, and fix any
$\alpha\in(0,1)$. There are positive constants $b_i$, fixed positive finite
power caps, a number $\delta_0>0$, a set $\mathcal P$ of at least $m-1$
unordered pairs of distinct load vertices, and a constant $c>0$ with the
following property. For every $0\lt \delta\lt \delta_0$, set

$$
v=1-\delta,\qquad z_i=1,\qquad
u_i(p)=\frac{b_i}{1-\alpha}p^{1-\alpha}.
\tag{4.2}
$$

The allocation has a unique global aggregate optimum over the complete SOC
feasible set, attained by a rank-one voltage point. Precisely the terminal
voltage lower bounds are active; their multipliers are strictly positive. All
loads are strictly positive, all nonterminal voltages lie strictly between
$v$ and one, and the power caps are strictly slack. The optimum is
continuously differentiable in population near $z=\mathbf1$, and

$$
E_{ij}(1-\delta)\geq c,\qquad
E_{ji}(1-\delta)\geq c
\quad\text{for every }\{i,j\}\in\mathcal P.
\tag{4.3}
$$

The pairs in this theorem need not all be terminal vertices. The construction
in Section 6 gives positivity for every pair of distinct leaves in a
depth-two tree. In Theorem 4.1 the weights $b_i$, populations, conductances,
caps, pair set, and constant $c$ are independent of $\delta$.

### 4.1. A strictly positive linear reference point

Let $L$ be the grounded tree Laplacian. Set the feeder voltage deficit to zero
and all terminal deficits to one. The harmonic extension $d^h$ is defined by

$$
d^h_S=\mathbf1,
\qquad L_{FF}d^h_F=-L_{FS}\mathbf1.
\tag{4.4}
$$

The discrete maximum principle gives $0\lt d_i^h\lt 1$ for every $i\in F$. Strictness
follows because the load tree is connected to the zero feeder boundary and to
the terminal boundary at one, with positive conductances. The matrix
$L_{FF}$ is positive definite, and its inverse is strictly positive: deleting
the terminal leaves leaves a connected free-vertex tree attached to the
boundary. Thus the vector $w$, defined by
$w_S=0$ and $w_F=L_{FF}^{-1}\mathbf1$, is strictly positive on $F$.

Choose

$$
0\lt \varepsilon\lt \min_{i\in F}\frac{1-d_i^h}{w_i},
\qquad d^*=d^h+\varepsilon w,
\qquad a=Ld^*.
\tag{4.5}
$$

Then $0\lt d_i^*\lt 1$ on $F$ and $d_i^*=1$ on $S$. Every entry of $a$ is strictly
positive. Indeed, $a_i=\varepsilon$ for $i\in F$. If $s\in S$ has parent
$\pi(s)$ and incident conductance $g_s$, then
$a_s=g_s(1-d^*_{\pi(s)})>0$.
Current summation also shows that deficits strictly increase down each
rooted edge:

$$
g_e(d^*_{\mathrm{child}(e)}-d^*_{\mathrm{parent}(e)})
=\sum_{i\text{ in the child subtree}}a_i>0.
\tag{4.6}
$$

In particular, the construction does not put zero loads at internal vertices.

Choose any vector $\mu$ with $\mu_s>0$ on $S$ and $\mu_i=0$ on $F$, and set

$$
q=L^{-1}\mu>0,
\qquad b_i=q_i a_i^\alpha.
\tag{4.7}
$$

Inverse positivity of the irreducible grounded Laplacian proves the displayed
positivity of $q$. Equations (4.4)--(4.7) explicitly determine the fixed
weights from the fixed tree and the choices of $\varepsilon$, $\mu$, and
$\alpha$.

### 4.2. Joint continuation in voltage and population

Write $V=\mathbf1-\delta d$. Since $h=L\mathbf1$, the exact nodal equations give

$$
\tau=\delta Ld,
\qquad y_\delta(d)=\operatorname{diag}(\mathbf1-\delta d)Ld,
\qquad \lambda=\delta y_\delta(d).
\tag{4.8}
$$

For the fixed utilities in (4.2), maximization of the original objective is
equivalent, when $\delta>0$, to maximization of

$$
G(\delta,d,z)
=\sum_i\frac{b_i z_i^\alpha}{1-\alpha}
                y_{\delta,i}(d)^{1-\alpha}.
\tag{4.9}
$$

The omitted factor $\delta^{1-\alpha}$ is common and positive. Because
$y_0(d^*)=a>0$, the function in (4.9) is smooth on a neighborhood of
$(0,d^*,\mathbf1)$. At this point,

$$
\nabla_dG=L^Tq=\mu,
\qquad
\nabla^2_{dd}G=-L^TDL\prec0,
\qquad
D=\operatorname{diag}\left(\frac{\alpha q_i}{a_i}\right)>0.
\tag{4.10}
$$

Fix $d_S=\mathbf1$. The free-coordinate Hessian is
$-L_{:F}^TDL_{:F}\prec0$, since $L_{:F}$ has full column rank. The implicit
function theorem therefore gives a unique smooth map

$$
d_F=d_F(\delta,z),
\qquad d_F(0,\mathbf1)=d_F^*.
\tag{4.11}
$$

It solves $\partial_FG=0$ jointly for $\delta$ near zero and $z$ near
$\mathbf1$. By continuity, after restricting this neighborhood, we retain
$0\lt d_F\lt 1$, $Ld>0$, $y_\delta>0$, and strictly positive terminal multipliers

$$
\nu_s(\delta,z)
=\partial_{d_s}G(\delta,d(\delta,z),z)>0,
\qquad s\in S.
\tag{4.12}
$$

For positive sufficiently small $\delta$, all voltages exceed $1/2$. Define

$$
\widetilde q_i
=b_i z_i^\alpha y_{\delta,i}(d(\delta,z))^{-\alpha}.
\tag{4.13}
$$

The true utility marginal is $\delta^{-\alpha}\widetilde q_i$; this common
factor does not affect the maximizing allocation. Moreover
$J=D_V\Lambda=-D_dy_\delta$, so (4.11)--(4.12) give

$$
J^T\widetilde q=-\nu,
\qquad \nu_F=0,\qquad \nu_S>0.
\tag{4.14}
$$

These are precisely the hypotheses of the global support theorem. To make
the application explicit, put
$C=\operatorname{diag}(\widetilde q)L+
L\operatorname{diag}(\widetilde q)$. The identity
$CV=\operatorname{diag}(\widetilde q)h+\nu$ makes $C$ positive definite.
For every competing voltage $U$ satisfying the active lower bounds,

$$
\widetilde q^T[\Lambda(U)-\Lambda(V)]
=-\nu^T(U-V)-\frac12(U-V)^TC(U-V)\leq0.
\tag{4.15}
$$

The support inequality also covers every SOC feasible competitor: take
$U_i=\sqrt{W_{ii}}$ and increase every edge entry to $U_iU_j$. Each coefficient
of an internal edge in the weighted load is
$(\widetilde q_i+\widetilde q_j)g_{ij}>0$, and every feeder-edge coefficient
is positive. The replacement can only increase the weighted load, after
which (4.15) applies. Strict concavity of the utilities gives uniqueness of
the globally optimal aggregate allocation. Thus the implicit-function branch
is globally optimal, rather than merely stationary on the terminal face.

The loads and per-vehicle rates tend to zero as $\delta\downarrow0$, uniformly
for population in a smaller neighborhood of $\mathbf1$. We can therefore
choose fixed finite positive station and per-vehicle caps and shrink
$\delta_0$ so that all these caps are strictly slack throughout that
neighborhood. The upper voltage bounds are strict because all deficits are
positive. This proves the feasibility, strict complementarity, and
differentiability assertions of Theorem 4.1.

### 4.3. The limiting response kernel and positive-pair count

Differentiating the free stationarity equations at
$(\delta,d,z)=(0,d^*,\mathbf1)$ yields the kernel

$$
K_*=L_{:F}(L_{:F}^TDL_{:F})^{-1}L_{:F}^T.
\tag{4.16}
$$

It is symmetric positive semidefinite, has rank $n-m$, and satisfies
$\ker K_*=\ker L_{:F}^T$. Its nullspace contains the positive vector $q$ from
(4.7). The count below verifies the network connectivity needed to apply the
rank-count mechanism; rank deficiency alone would be insufficient.

**Lemma 4.2 (terminal-count obstruction).** If a symmetric positive
semidefinite matrix $K$ has
$\ker K=\ker L_{:F}^T$, then it has at least $m-1$ positive unordered
off-diagonal entries.

**Proof.** Put $Q=\operatorname{diag}(q)$ and $N=QKQ$. Then
$N\mathbf1=0$ and $\operatorname{rank}N=n-m$. Let $\mathcal P_+$ be the
unordered pairs with $N_{ij}>0$, and define

$$
\widehat N=N+
\sum_{\{i,j\}\in\mathcal P_+}
N_{ij}(e_i-e_j)(e_i-e_j)^T.
\tag{4.17}
$$

The added summands are positive semidefinite. All positive off-diagonal
entries are cancelled, all others remain nonpositive, and
$\widehat N\mathbf1=0$. Thus $\widehat N$ is a weighted graph Laplacian.
Suppose its graph had a proper connected component $C_0$. Its indicator
$\mathbf1_{C_0}$ belongs to $\ker\widehat N$ and hence to $\ker N$, because
all summands in (4.17) are positive semidefinite. Therefore
$x=Q\mathbf1_{C_0}$ satisfies $L_{:F}^Tx=0$.

At a free vertex $f\notin C_0$, this harmonic equation reads
$-\sum_{j\sim f,\ j\in C_0}g_{fj}q_j=0$, forcing no neighbor in $C_0$.
At a free vertex $f\in C_0$, subtracting the truncated harmonic equation
from $(Lq)_f=0$ forces
$\sum_{j\sim f,\ j\notin C_0}g_{fj}q_j=0$, so there is no neighbor outside
$C_0$. Every load edge has a free endpoint: two terminal leaves cannot be
adjacent in a rooted tree with at least two terminal leaves. Thus no load
edge crosses $C_0$ and its complement, contrary to load connectivity.
The graph of $\widehat N$ is connected and its rank is $n-1$.

Each correction in (4.17) has rank one. Hence

$$
n-1\leq(n-m)+|\mathcal P_+|,
\qquad |\mathcal P_+|\geq m-1.
\tag{4.18}
$$

Positive diagonal congruence preserves off-diagonal signs, proving the
claim. $\square$

For $i\ne j$, differentiating (4.9) now gives

$$
\left.
\frac{\partial}{\partial z_j}
\frac{y_{0,i}(d(0,z))}{z_i}
\right|_{z=\mathbf1}
=\alpha q_j(K_*)_{ij}.
\tag{4.19}
$$

Indeed, the derivative in $d_F$ of the free stationarity equation is
$-L_{:F}^TDL_{:F}$, and its derivative in $z_j$ is
$L_{:F}^Te_j\alpha q_j$. The explicit factor $1/z_i$ contributes only when
$i=j$.

Let
$r_i(\delta,z)=y_{\delta,i}(d(\delta,z))/z_i$. The joint continuation makes
$r$ and its population derivatives continuous through $\delta=0$, with
$r_i(0,\mathbf1)=a_i>0$. Since $p_i(\delta,z)=\delta r_i(\delta,z)$, the common
factor cancels in elasticity. Consequently

$$
E_{ij}(1-\delta)\longrightarrow
\frac{\alpha q_j}{a_i}(K_*)_{ij}
\quad(i\ne j).
\tag{4.20}
$$

Choose $m-1$ positive unordered entries of $K_*$, as provided by Lemma 4.2,
and call this fixed pair set $\mathcal P$. The constant

$$
c=\frac12\min_{\{i,j\}\in\mathcal P}
\left\{
\frac{\alpha q_j}{a_i}(K_*)_{ij},
\frac{\alpha q_i}{a_j}(K_*)_{ij}
\right\}>0
\tag{4.21}
$$

works after a further restriction of $\delta_0$. This proves (4.3) and
completes Theorem 4.1. The absolute loads vanish proportionally to
$\delta$; the conclusion concerns nonvanishing relative responses.

### 4.4. Arbitrarily large prescribed operating curvature

The fixed-population construction uses $0\lt \alpha\lt 1$, exactly the range in
which the displayed constant-relative-curvature power utility is finite at
zero. For an arbitrary prescribed operating-curvature lower bound
$\rho>0$, we use a different fixed utility and allow population to vary
with the voltage floor.

**Theorem 4.3 (any positive curvature bound).** Fix the same branching tree,
conductances, and any $\rho>0$. There are fixed admissible finite-at-zero
utilities and a family of positive populations $z_\delta$, defined for all
sufficiently small $\delta>0$, such that the unique global SOC optima have
voltage floor $1-\delta$, strictly positive loads, strictly active terminal
floors, and operating relative curvatures at least $\rho$. At least $m-1$
fixed unordered pairs have positive elasticities bounded away from zero in
both directions as $\delta\downarrow0$.

**Proof.** Keep $d^*$, $a$, and $\mu$ from (4.5)--(4.7) fixed and set
$V_\delta=\mathbf1-\delta d^*$. At this physical point,
$\lambda_\delta=\delta\operatorname{diag}(\mathbf1-\delta d^*)a>0$.
For small $\delta$, the nonsingular M-matrix property gives

$$
q_\delta=(-J_\delta)^{-T}\mu>0,
\qquad q_\delta\longrightarrow q=L^{-1}\mu.
\tag{4.22}
$$

Choose the fixed utility functions through their derivatives:

$$
u_i'(p)=q_i p^{-1/2}
 \exp[-(\rho+1/2)(p-1)],
\qquad u_i(p)=\int_0^p u_i'(t)\,dt.
\tag{4.23}
$$

The integrable square-root singularity makes $u_i$ finite and continuous at
zero, with the Inada condition. Its derivative is smooth, strictly positive,
strictly decreasing, and ranges from infinity to zero. These utilities are
strictly increasing and strictly concave, and

$$
\gamma_i(p)=-\frac{pu_i''(p)}{u_i'(p)}
=\frac12+(\rho+1/2)p,
\qquad \gamma_i(1)=\rho+1.
\tag{4.24}
$$

Put $p_{\delta,i}=(u_i')^{-1}(q_{\delta,i})$, so that
$p_\delta\to\mathbf1$, and define
$z_{\delta,i}=\lambda_{\delta,i}/p_{\delta,i}$.
The exact equation $J_\delta^Tq_\delta=-\mu$ provides the global SOC support
certificate, with all terminal multipliers strictly positive. It also gives
the unique global optimum for these populations and utilities. Continuity
ensures $\gamma_i(p_{\delta,i})\geq\rho$ for all sufficiently small
$\delta$. Station caps can be fixed and slack because loads vanish; fixed
per-vehicle caps greater than one are slack because rates tend to one.

To quantify the response, use the network tangent
$T_\delta=(J_\delta)_{:F}$ and $B_\delta=(C_\delta)_{FF}$. Then
$T_\delta\to-L_{:F}$ and $B_\delta$ has a finite limit, while

$$
\delta D_{\delta,i}
=\frac{\gamma_i(p_{\delta,i})q_{\delta,i}}
       {(1-\delta d_i^*)a_i}
\longrightarrow \frac{(\rho+1)q_i}{a_i}=:D_{*,i}>0.
\tag{4.25}
$$

The exact response kernel therefore obeys

$$
\begin{aligned}
\frac{K_{D_\delta}}{\delta}
&=T_\delta[\delta B_\delta+
 T_\delta^T(\delta D_\delta)T_\delta]^{-1}T_\delta^T\\
&\longrightarrow
L_{:F}(L_{:F}^TD_*L_{:F})^{-1}L_{:F}^T=:K_*.
\end{aligned}
\tag{4.26}
$$

For $i\ne j$, the response formula gives
$E_{ij}=\gamma_j(p_j)q_j(K_D)_{ij}/\lambda_i$. Thus

$$
E_{ij}(1-\delta)\longrightarrow
\frac{(\rho+1)q_j}{a_i}(K_*)_{ij}.
\tag{4.27}
$$

Lemma 4.2 and a finite minimum as in (4.21) finish the proof. $\square$

In Theorem 4.3, utilities and impedances are fixed, while
$z_{\delta,i}\sim\delta a_i$ changes with voltage. This is distinct from
Theorem 4.1, where all populations are fixed and the common curvature lies
in $(0,1)$.

## 5. A rooted-topology classification

We now allow the feeder to have several children. Its load components are
independent because feeder voltage is fixed and there is no additional
coupled feeder-power cap. The relevant positive topology is a collection of
**rooted chains attached to the feeder through their initial endpoints**.
Equivalently, every non-feeder vertex has at most one child. Requiring the
unrooted load components merely to be paths would be incorrect: the tree
$0\to1\to\{2,3\}$ has unrooted load graph $2-1-3$, but vertex $1$ has two
children.

**Theorem 5.1 (rooted-chain dichotomy).** Within the positive-load model with
common voltage floor, upper voltage bounds one, and strictly inactive power
caps, the following are equivalent for a finite rooted-tree topology.

1. Every non-feeder vertex has at most one child.
2. For every positive operating relative-curvature bound $\rho$, a sufficiently
   high common voltage floor guarantees nonpositive population cross effects
   for every positive impedance profile and every regular optimum satisfying
   that bound.

Under the first condition the explicit, topology- and impedance-independent
sufficient criterion is

$$
\rho>\frac{8v^2(1-v)}{(2v-1)^3}.
\tag{5.1}
$$

All within-component cross effects are strictly negative when a component
has at least two load vertices; cross effects between components are zero.
If the first condition fails, then for every fixed positive impedance
profile and every prescribed $\rho>0$, counterexamples satisfying the
curvature bound occur at all sufficiently high voltage floors. Moreover,
for each fixed $\alpha\in(0,1)$, such counterexamples can use fixed
populations and fixed weighted common-$\alpha$ utilities.

**Proof.** Suppose every non-feeder vertex has at most one child. Each feeder
child is then the initial endpoint of a rooted chain. Positive loads force
voltages to decrease strictly along that chain. Since power caps are
strictly inactive, only its terminal lower-voltage bound can be active.
At a regular positive optimum it must be active: if every voltage bound
were inactive, stationarity would require $J^Tq=0$ with $q>0$, contradicting
invertibility of $J$ in the high-voltage region. The path recovery theorem
of Appendix A applies and gives (5.1). A one-load component has its
aggregate allocation fixed by its terminal voltage; its own per-user
derivative is negative and it has no within-component cross pair.
Independence gives zero cross derivatives between feeder components.

Conversely, if a non-feeder vertex has two or more children, its feeder
component contains at least two terminal leaves. Theorem 4.3 applies to
that fixed connected component for every prescribed $\rho>0$, and
Theorem 4.1 gives the fixed-population common-$\alpha$ version. The
remaining feeder components can be chosen independently and cannot
remove the positive responses in this component. Thus no sufficiently
high voltage floor provides the stated universal guarantee. $\square$

The theorem classifies local population comparative statics under the
stated regularity and inactivity assumptions. It does not extend (5.1)
across arbitrary changes of active power caps, additional shared feeder
constraints, or the unrestricted complex AC equations.

## 6. Explicit symmetric branching and nonvanishing elasticity

The original source includes a numerical branching-tree counterexample
[AVZ20, Section 6.1]. This section gives complete analytic families, including
arbitrary leaf number, every positive local utility curvature, and a
high-voltage limit with fixed identical utilities and populations.

### 6.1. A complete sign pattern for a depth-two tree

Consider the tree with feeder $0$, center $c$, and $m\geq2$ terminal leaves.
Let the feeder-center edge have conductance $g_0>0$, and let the center-leaf
edges have conductances $g_j>0$. Set $G=\sum_jg_j$ and $H=g_0+G$.
Fix $v\in(1/2,1)$ and choose

$$
\delta=1-v,
\qquad 0\lt d\lt \frac{g_0\delta}{H},
\qquad V_c=s=v+d,
\qquad V_j=v.
\tag{6.1}
$$

The currents and aggregate loads are

$$
\begin{aligned}
\tau_c&=g_0\delta-Hd>0,&\lambda_c&=s(g_0\delta-Hd),\\
\tau_j&=g_jd>0,&\lambda_j&=vg_jd.
\end{aligned}
\tag{6.2}
$$

Only the center voltage is free. Its tangent column is

$$
T=(-a,vg_1,\ldots,vg_m)^T,
\qquad a=2Hs-g_0-Gv>0.
\tag{6.3}
$$

The positive supporting prices

$$
q_c=\frac{vG}{a},\qquad q_j=1
\tag{6.4}
$$

satisfy free stationarity. The terminal multipliers are

$$
\begin{aligned}
\mu_j
&=g_j(2v-s-sq_c)\\
&=\frac{g_j}{a}
\left[g_0v(2v-1)+g_0d-2Hd^2\right]>0.
\end{aligned}
\tag{6.5}
$$

To verify the final sign, (6.1) gives $2Hd\lt 2g_0\delta\lt g_0$, so
$g_0d-2Hd^2>0$; also $g_0v(2v-1)>0$. The global support theorem consequently
applies to the full SOC feasible set.

For any strictly positive utility-curvature vector $D$, put

$$
M=2Hq_c+D_ca^2+v^2\sum_jD_jg_j^2>0.
\tag{6.6}
$$

Since $B=2Hq_c$, the response kernel is $K_D=TT^T/M$. Every pair of
distinct leaves therefore satisfies

$$
(K_D)_{jk}=\frac{v^2g_jg_k}{M}>0,
\qquad
\frac{\partial p_j}{\partial z_k}
=\frac{D_kp_k}{z_j}\frac{v^2g_jg_k}{M}>0.
\tag{6.7}
$$

Every center-leaf cross entry is $-avg_j/M\lt 0$, and every own derivative is
strictly negative. This is the complete sign pattern, valid for every
strictly positive local curvature vector, without taking any curvature
to zero.

These curvature choices can be realized by legal utilities. For prescribed
$p_i^*,z_i,q_i,D_i>0$, set

$$
\beta_i=\min\left\{\frac12,
                  \frac{z_iD_ip_i^*}{2q_i}\right\},
\qquad
b_i^\flat=\frac{z_iD_i}{q_i}-\frac{\beta_i}{p_i^*}>0,
\tag{6.8}
$$

and define

$$
u_i'(p)=q_i\left(\frac{p_i^*}{p}\right)^{\beta_i}
e^{-b_i^\flat(p-p_i^*)},
\qquad u_i(p)=\int_0^p u_i'(t)\,dt.
\tag{6.9}
$$

The exponent $0\lt \beta_i\leq1/2$ is integrable at zero, and
$u_i''(p)=-u_i'(p)(\beta_i/p+b_i^\flat)\lt 0$. Thus these utilities are
finite at zero, strictly increasing and strictly concave, satisfy the
Inada condition, and have the exact prescribed marginal and curvature
at $p_i^*$. Their global optimum at the operating point is guaranteed by
(6.4)--(6.5), not by local stationarity alone.

### 6.2. Identical utilities and populations at every voltage

Set every conductance equal to one. Fix $m\geq2$ and
$\alpha\in(0,1)$ independently of $v$. At all vertices use population one
and the same unweighted utility

$$
u(p)=\frac{p^{1-\alpha}}{1-\alpha}.
\tag{6.10}
$$

For $d\in(0,\delta/(m+1))$, put
$s=v+d$, $\tau=\delta-(m+1)d$, and
$a=2(m+1)s-1-mv$. There is a unique $d$ solving

$$
a\left(\frac{vd}{s\tau}\right)^\alpha=mv.
\tag{6.11}
$$

Indeed, $a$ is strictly positive and increasing, and

$$
\frac{d}{dd}\left(\frac{d}{s\tau}\right)
=\frac{v\tau+(m+1)sd}{(s\tau)^2}>0.
\tag{6.12}
$$

The left side of (6.11) increases continuously from zero to infinity on
the specified interval. At its unique solution,

$$
\frac{u'(\lambda_c)}{u'(\lambda_j)}
=\left(\frac{vd}{s\tau}\right)^\alpha
=\frac{mv}{a}.
\tag{6.13}
$$

Thus the marginal vector agrees, up to a common positive factor, with
(6.4). The strict multipliers (6.5) certify the globally optimal point,
and (6.7) gives positive responses between every distinct leaf pair.
For each reference voltage we may normalize all prices by the same
positive constant so that $q_j=1$; this constant is held fixed when
differentiating with respect to population.

This construction works for every $v\in(1/2,1)$ with the topology,
impedances, populations, and identical utilities fixed. Even the power
caps may remain fixed for the whole family. Every voltage and current
in this unit-conductance family is less than one, so all aggregate
loads are less than one. Taking every station and per-vehicle cap to
be two makes them strictly slack at population one. Their slack persists
under small population perturbations.

### 6.3. A positive high-voltage elasticity limit

For two distinct leaves, the common-$\alpha$ curvature is
$D_i=\alpha q_i/\lambda_i$. Substituting it into (6.6)--(6.7) yields

$$
E_{jk}(v)
=\frac{\alpha v}{dM}
=\frac{1}{m\left[1+\frac{ad}{s\tau}
                   +\frac{2(m+1)d}{\alpha a}\right]}.
\tag{6.14}
$$

Let

$$
k=\left(\frac{m+1}{m}\right)^{1/\alpha}.
\tag{6.15}
$$

Write $t=d/\delta$. Equation (6.11) can be rewritten as

$$
\frac{s[1-(m+1)t]}{vt}
=\left(\frac a{mv}\right)^{1/\alpha}=:k(v,t),
\qquad
t=\frac{s}{(m+1)s+vk(v,t)}.
\tag{6.16}
$$

Because $0\lt t\lt 1/(m+1)$, the limits $s\to1$ and $a\to m+1$ are uniform
over the allowed interval as $v\uparrow1$. It follows that
$k(v,t)\to k$ uniformly and

$$
\frac d\delta\longrightarrow\frac1{m+1+k},
\qquad
\frac{\lambda_c}{\delta}\longrightarrow\frac{k}{m+1+k},
\qquad
\frac{\lambda_j}{\delta}\longrightarrow\frac1{m+1+k}.
\tag{6.17}
$$

Substitution into (6.14) proves

$$
\boxed{\displaystyle
\lim_{v\uparrow1}E_{jk}(v)=\frac{k}{m(m+1+k)}>0.}
\tag{6.18}
$$

For two leaves and the fixed square-root utility $u(p)=2\sqrt p$,
$\alpha=1/2$ and $k=9/4$, so the limit is exactly $3/14$. Thus a high
voltage floor does not suppress the relative reversal of congestion
response in this fixed homogeneous family. Absolute rates and absolute
derivatives still tend to zero with the voltage deficit.

### 6.4. An exact rational witness

Take two leaves, all conductances equal to one,
$v=4/7$, $s=9/14$, $\alpha=1/3$, and all populations equal to one.
Every utility is $u(p)=\tfrac32p^{2/3}$. Direct substitution gives

$$
\lambda=(27/196,\ 2/49,\ 2/49),
\qquad a=12/7,
\qquad q=(2/3,1,1),
\qquad \mu_1=\mu_2=1/14.
\tag{6.19}
$$

The price normalization is exact because
$\lambda_c/\lambda_j=27/8$ and $(27/8)^{-1/3}=2/3$.
The full supporting curvature matrix has leading principal minors
$4$, $47/9$, and $44/9$, all strictly positive. The scalar free curvature
and utility curvature are

$$
B=4,
\qquad D=\operatorname{diag}(392/243,49/6,49/6),
\qquad M=380/27.
\tag{6.20}
$$

The exact response kernel and per-user derivative matrix are

$$
K_D=\frac1{4655}
\begin{pmatrix}
972&-324&-324\\
-324&108&108\\
-324&108&108
\end{pmatrix},
\tag{6.21}
$$

$$
D_zp=
\begin{pmatrix}
-243/2660&-108/4655&-108/4655\\
-72/4655&-22/665&36/4655\\
-72/4655&36/4655&-22/665
\end{pmatrix}.
\tag{6.22}
$$

Consequently the elasticity matrix, with center first and leaves second
and third, is

$$
\boxed{\displaystyle
E=\frac1{95}
\begin{pmatrix}
-63&-16&-16\\
-36&-77&18\\
-36&18&-77
\end{pmatrix}.}
\tag{6.23}
$$

Every row sum is $-1$, as required by common-$\alpha$ scaling when every
population is increased by the same factor. The two positive entries
$18/95$ demonstrate the reversal without numerical rounding.

For a near-nominal-voltage check with the identical square-root utility,
take $m=2$ and $v=19/20$. Equation (6.11) is equivalent on
$0\lt d\lt 1/60$ to

$$
36d^3+45d^2+\frac{462}{25}d-\frac{361}{2000}=0.
\tag{6.24}
$$

Its derivative is positive on this interval. Exact substitution at the
two rational endpoints gives the strict enclosure

$$
\frac{4373}{458202}\lt d\lt \frac{28563}{2992825}.
\tag{6.25}
$$

The root is approximately $0.00954382564917523$. The general uniqueness,
global optimality, and sign assertions follow from the preceding analytic
arguments; this finite enclosure provides an independently reproducible
parameter check.

## 7. A cubic curvature threshold on paths

The high-voltage protection of paths does not imply that their population responses are monotone for every positive utility curvature. This section gives an explicit four-load family whose exact critical common curvature is cubic in the voltage deficit. Both the impedance profile and the utility weights vary with that deficit. The optimal leading constant derived below is an optimum within the specified five-parameter family, not over all paths.

### 7.1. Statement and a strictly feasible physical family

**Theorem 7.1 (cubic path failure and the sharp family coefficient).** Let $a,b,c,k,\ell>0$, with $a+b+c=1$ and $k+\ell\lt 8b$. For all sufficiently small $\delta>0$, there is a regular four-load path with terminal voltage $v=1-\delta$, strictly positive loads, strictly slack finite power caps, and a positive supporting normal such that its common-curvature response $(K_D)_{24}$ changes sign at exactly one positive value $\alpha_\star(\delta)$. This value satisfies

$$
\alpha_\star(\delta)
=\mathcal C(a,b,c,k,\ell)\delta^3+O(\delta^4),
\qquad
\mathcal C(a,b,c,k,\ell)
=\frac{ac\,k\ell(8b-k-\ell)}{c\ell+ak}.
\tag{7.1}
$$

The largest value of $\mathcal C$ in this family is $8/27$, attained precisely at

$$
a=c=\frac16,\qquad b=\frac23,\qquad k=\ell=\frac43.
\tag{7.2}
$$

At these parameters, every fixed $0\lt \theta\lt 8/27$ gives

$$
\alpha=\theta\delta^3,
\qquad
\frac{\partial p_4}{\partial z_2}>0
\tag{7.3}
$$

for all sufficiently small positive $\delta$. The derivative is that of the unique global optimal allocation, for utilities finite at zero. Every voltage magnitude is at least $1-\delta$.

We construct the family and prove the sign and asymptotic assertions explicitly. Set

$$
r=(1,k\delta,\ell\delta,\delta^{-1}),
\qquad s_i=\sum_{j\le i}r_j,
\qquad G_{ij}=s_{\min(i,j)}.
\tag{7.4}
$$

The matrix $G$ is the inverse of the grounded path Laplacian $L$. Define

$$
\xi=\delta-s_4\delta^4,
\qquad
\tau=\left(a\xi,\frac{b\xi}{s_2},\frac{c\xi}{s_3},\delta^4\right),
\qquad V=\mathbf1-G\tau,
\qquad\lambda_i=V_i\tau_i.
\tag{7.5}
$$

For small positive $\delta$, the number $\xi$ and all components of $\tau$ are strictly positive. Since $s_1=1$ and $a+b+c=1$,

$$
\sum_{i=1}^4s_i\tau_i=\xi+s_4\delta^4=\delta,
\qquad
V_4=1-\delta,\qquad V_3=1-\delta+\delta^3.
\tag{7.6}
$$

The last identity uses $V_3-V_4=r_4\tau_4=\delta^3$. More generally, $V_0=1$ and

$$
V_{i-1}-V_i=r_i\sum_{j=i}^4\tau_j>0.
\tag{7.7}
$$

Thus $1>V_1>V_2>V_3>V_4>1/2$ for small $\delta$. All four loads are strictly positive, and only the terminal voltage floor is active. Every individual instance has finite positive resistances and positive terminal demand; neither an infinite resistance nor a zero load is used as an operating point. We take the reactances proportional to the resistances with a common positive ratio, so the family lies in the stipulated simplified AC model.

### 7.2. Supporting prices, global optimality, and admissible utilities

Let $J=\operatorname{diag}(\tau)-\operatorname{diag}(V)L$, let $F=\{1,2,3\}$, and write the free Jacobian $T=J_{:,F}$ as

$$
T=
\begin{pmatrix}
a_0&b_0&0\\
c_0&d_0&e_0\\
0&f_0&g_0\\
0&0&h_0
\end{pmatrix},
\tag{7.8}
$$

where

$$
\begin{aligned}
a_0&=\tau_1-V_1(1/r_1+1/r_2),&b_0&=V_1/r_2,\\
c_0&=V_2/r_2,&d_0&=\tau_2-V_2(1/r_2+1/r_3),&e_0&=V_2/r_3,\\
f_0&=V_3/r_3,&g_0&=\tau_3-V_3(1/r_3+1/r_4),&h_0&=V_4/r_4.
\end{aligned}
\tag{7.9}
$$

Normalize the supporting prices by $q_1=1$. The equations $T^Tq=0$ determine them through

$$
q_2=-\frac{a_0}{c_0},\qquad
q_3=-\frac{b_0+q_2d_0}{f_0},\qquad
q_4=-\frac{q_2e_0+q_3g_0}{h_0}.
\tag{7.10}
$$

The expansions proved below give $q_2,q_3=1+O(\delta)$ and $q_4=\delta^{-1}+O(1)$, so all prices are positive. The remaining normal equation is $J^Tq=-\mu e_4$, with

$$
-\mu=q_3V_3\delta+q_4(\delta^4-V_4\delta)=-1+O(\delta).
\tag{7.11}
$$

Hence $\mu>0$ for sufficiently small $\delta$. Put $Q=\operatorname{diag}(q)$ and $C=QL+LQ$. The identity

$$
CV=Qh+\mu e_4
\tag{7.12}
$$

shows directly that $C\succ0$. Indeed, $\operatorname{diag}(V)C\operatorname{diag}(V)$ is a symmetric Z-matrix with nonnegative row sums, strictly positive row sums at the root-adjacent and terminal nodes, and a connected off-diagonal graph. Its quadratic form is the sum of positive edge difference terms and endpoint grounding terms. It is therefore positive definite.

The weighted aggregate load has the exact supporting identity

$$
q^T[\Lambda(U)-\Lambda(V)]
=-\mu(U_4-V_4)-\frac12(U-V)^TC(U-V)\le0
\quad(U_4\ge V_4).
\tag{7.13}
$$

As in the general SOC support argument, replacing each relaxed edge entry by the product of the square roots of its diagonal entries can only increase $q^T\lambda$: all its edge coefficients are positive. Thus the same inequality supports $\lambda=\Lambda(V)$ against every feasible SOC competitor, not just nearby voltage configurations.

Take $z_i=1$ and, for $0\lt \alpha\lt 1$, choose

$$
u_i(p)=\frac{q_i\lambda_i^\alpha}{1-\alpha}p^{1-\alpha},\qquad p\ge0.
\tag{7.14}
$$

These utilities are finite and continuous at zero, have infinite right marginal at zero, and are smooth, strictly increasing, and strictly concave on the positive axis. At the reference point they satisfy

$$
u_i'(\lambda_i)=q_i,\qquad
D_i=-u_i''(\lambda_i)=\frac{\alpha q_i}{\lambda_i},\qquad
-\frac{\lambda_i u_i''(\lambda_i)}{u_i'(\lambda_i)}=\alpha.
\tag{7.15}
$$

Choose each finite power cap strictly above the corresponding operating allocation, for example twice its reference value. The strictly concave utility tangent inequality and (7.13) give the unique global optimal aggregate allocation over both the simplified AC feasible set and its SOC relaxation. Strict slack and the positive normal persist on the local population branch. With $B=C_{F,F}$ and

$$
K_D=T(B+T^TDT)^{-1}T^T,
\tag{7.16}
$$

the general sensitivity formula therefore gives the actual optimizer derivative

$$
\frac{\partial p_4}{\partial z_2}
=\alpha q_2(K_D)_{42}.
\tag{7.17}
$$

In this family the impedance profile and the weights $q_i\lambda_i^\alpha$ in (7.14) depend on $\delta$. The conclusion does not assert failure on one fixed physical path with one fixed positive fairness exponent.

### 7.3. An exact quadratic sign certificate

Write the first two diagonal and consecutive off-diagonal entries of $B$ as

$$
A_0=2(1/r_1+1/r_2),\qquad B_0=-\frac{1+q_2}{r_2},\qquad
C_0=2q_2(1/r_2+1/r_3),\qquad D_0=-\frac{q_2+q_3}{r_3}.
\tag{7.18}
$$

Define

$$
\begin{aligned}
N_0&=D_0(c_0B_0-d_0A_0)+e_0(A_0C_0-B_0^2),\\
F_1&=D_0(c_0a_0b_0-d_0a_0^2)
 +e_0(A_0b_0^2+C_0a_0^2-2B_0a_0b_0),\\
F_3&=f_0g_0(c_0B_0-d_0A_0)+e_0A_0f_0^2,\\
F_{13}&=f_0g_0(c_0a_0b_0-d_0a_0^2)+e_0a_0^2f_0^2,\\
N_1&=F_1/\lambda_1+F_3q_3/\lambda_3,\qquad
N_2=F_{13}q_3/(\lambda_1\lambda_3).
\end{aligned}
\tag{7.19}
$$

**Lemma 7.2 (exact sign polynomial).** For $D$ in (7.15) and $M=B+T^TDT$,

$$
\frac{\det M}{h_0}(K_D)_{24}
=N(\alpha):=N_0+N_1\alpha+N_2\alpha^2,\qquad N_2\lt 0.
\tag{7.20}
$$

Whenever $N_0>0$, there is exactly one positive critical value

$$
\alpha_\star=
\frac{2N_0}{\sqrt{N_1^2-4N_0N_2}-N_1}.
\tag{7.21}
$$

The entry $(K_D)_{24}$ is positive below it, zero at it, and negative above it. For the utilities (7.14), this is also the sign classification of (7.17) on $0\lt \alpha\lt 1$.

**Proof.** Adding a rank-one curvature term at either queried row 2 or 4 multiplies $\det M$ by $1+d(K_D)_{ii}$ and divides $(K_D)_{24}$ by that same positive factor. The numerator in (7.20) is therefore independent of $D_2,D_4$. With these two terms omitted, $M$ is tridiagonal and the entries needed for its cofactor are

$$
\begin{aligned}
A'&=A_0+D_1a_0^2,&B'&=B_0+D_1a_0b_0,\\
C'&=C_0+D_1b_0^2+D_3f_0^2,&D'&=D_0+D_3f_0g_0.
\end{aligned}
\tag{7.22}
$$

The cofactor expression is
$D'(c_0B'-d_0A')+e_0(A'C'-B'^2)$.
Its $D_1^2$ term cancels. Expansion and the substitutions $D_1=\alpha/\lambda_1$ and $D_3=\alpha q_3/\lambda_3$ give (7.19)--(7.20).

Finally,

$$
F_{13}=-a_0f_0\det
\begin{pmatrix}
a_0&b_0&0\\c_0&d_0&e_0\\0&f_0&g_0
\end{pmatrix}\lt 0.
\tag{7.23}
$$

Here $J(\mathbf1-V)=\tau(1-2V)\lt 0$, so the irreducible Z-matrix $-J$ has a strict positive-vector certificate and is a nonsingular M-matrix. In particular $a_0\lt 0$, $f_0>0$, and the displayed determinant is negative because its negative is a positive leading principal minor of $-J$. Thus $N_2\lt 0$. If $N_0>0$, the two quadratic roots have opposite signs. Rationalizing the positive root gives (7.21). The positive factors $h_0$, $\det M$, and $\alpha q_2$ prove all sign assertions. $\square$

### 7.4. Laurent coefficients and the critical-root limit

We now compute the leading coefficients for the finite family (7.4)--(7.5). All parameters $a,b,c,k,\ell$ are fixed in the limits. Its voltages and current demands satisfy

$$
\begin{aligned}
V_1&=1-\delta+[k(b+c)+\ell c]\delta^2+O(\delta^3),\\
V_2&=1-\delta+\ell c\delta^2+O(\delta^3),\qquad
V_3=1-\delta+\delta^3,\\
\tau_1&=a\delta+O(\delta^3),\qquad
\tau_2=b\delta-kb\delta^2+O(\delta^3),\\
\tau_3&=c\delta-(k+\ell)c\delta^2+O(\delta^3).
\end{aligned}
\tag{7.24}
$$

The first formula in (7.10) gives
$q_2=[V_1(1+k\delta)-k\delta\tau_1]/V_2$.
Substituting this into the next normal equation gives the useful exact identity

$$
q_3=\frac{V_1(1+(k+\ell)\delta)
 -(k+\ell)\delta\tau_1-\ell\delta\tau_2q_2}{V_3}.
\tag{7.25}
$$

Consequently,

$$
\begin{aligned}
q_2&=1+k\delta+k(1-2a)\delta^2+O(\delta^3),\\
q_3&=1+(k+\ell)\delta+
 [k(1-2a)+\ell(2c-1)]\delta^2+O(\delta^3),\\
q_4&=\delta^{-1}+O(1),\qquad
\lambda_1=a\delta+O(\delta^2),\qquad
\lambda_3=c\delta+O(\delta^2).
\end{aligned}
\tag{7.26}
$$

For the third price, the second-order coefficient in (7.25) is
$k(b+c)+\ell c-(k+\ell)a-\ell b
=k(1-2a)+\ell(2c-1)$.
For the last price, the constant term of $q_2e_0+q_3g_0$ is $-1$, while $h_0=\delta+O(\delta^2)$, proving the displayed asymptotic for $q_4$.

**The constant coefficient $N_0$.** Put $u=(k\delta)^{-1}$, $w=(\ell\delta)^{-1}$, $y=V_2$, $d=q_2-1$, and $e=q_3-q_2$. Substituting (7.18) into the first line of (7.19) and collecting terms gives the exact cancellation identity

$$
N_0=w\left[
y\,d(2+d+e)u^2
-2y\,e(u+w+uw)
+2(2+2d+e)(1+u)\tau_2
\right].
\tag{7.27}
$$

In particular, the apparently larger poles in the original cofactor expression cancel. From (7.24)--(7.26),
$d=k\delta+k(1-2a)\delta^2+O(\delta^3)$ and
$e=\ell\delta+\ell(2c-1)\delta^2+O(\delta^3)$.
The three bracketed summands in (7.27) are respectively

$$
\begin{aligned}
y\,d(2+d+e)u^2
&=\frac{2}{k\delta}+\frac{k+\ell-4a}{k}+O(\delta),\\
-2y\,e(u+w+uw)
&=-\frac{2}{k\delta}+\frac{-2(k+\ell)+4-4c}{k}+O(\delta),\\
2(2+2d+e)(1+u)\tau_2
&=\frac{4b}{k}+O(\delta).
\end{aligned}
\tag{7.28}
$$

Using $a+c=1-b$ therefore yields

$$
N_0=\frac{8b-k-\ell}{k\ell\delta}+O(1).
\tag{7.29}
$$

**The coefficients $F_1,F_3,F_{13}$.** Only the leading and constant terms of the quantities in (7.9) and (7.18) are needed:

$$
\begin{aligned}
a_0&=-\frac1{k\delta}+\left(\frac1k-1\right)+O(\delta),&
b_0,c_0&=\frac1{k\delta}-\frac1k+O(\delta),\\
d_0&=-\frac{1/k+1/\ell}{\delta}+\left(\frac1k+\frac1\ell\right)+O(\delta),&
e_0,f_0&=\frac1{\ell\delta}-\frac1\ell+O(\delta),\\
g_0&=-\frac1{\ell\delta}+\frac1\ell+O(\delta),&
A_0&=\frac2{k\delta}+2,\\
B_0&=-\frac2{k\delta}-1+O(\delta),&
C_0&=\frac{2(1/k+1/\ell)}{\delta}+2+\frac{2k}{\ell}+O(\delta),\\
D_0&=-\frac2{\ell\delta}-\frac{2k+\ell}{\ell}+O(\delta).
\end{aligned}
\tag{7.30}
$$

For explicit cancellation, put
$U=c_0a_0b_0-d_0a_0^2$ and $Z=c_0B_0-d_0A_0$.
Multiplying the terms in (7.30) gives

$$
\begin{aligned}
k^2\ell^2D_0U
&=-2\delta^{-4}-3(2k+\ell-2)\delta^{-3}+O(\delta^{-2}),\\
k^2\ell^2e_0(A_0b_0^2+C_0a_0^2-2B_0a_0b_0)
&=2\delta^{-4}+2(3k+\ell-3)\delta^{-3}+O(\delta^{-2}),\\[2pt]
k\ell^3 f_0g_0Z
&=-2\delta^{-4}-(2k+\ell-6)\delta^{-3}+O(\delta^{-2}),\\
k\ell^3 e_0A_0f_0^2
&=2\delta^{-4}+2(k-3)\delta^{-3}+O(\delta^{-2}),\\[2pt]
k^2\ell^3 f_0g_0U
&=-\delta^{-5}-(2k+\ell-5)\delta^{-4}+O(\delta^{-3}),\\
k^2\ell^3 e_0a_0^2f_0^2
&=\delta^{-5}+(2k-5)\delta^{-4}+O(\delta^{-3}).
\end{aligned}
\tag{7.31}
$$

The first pair sums to $k^2\ell^2F_1$, the second to $k\ell^3F_3$, and the third to $k^2\ell^3F_{13}$. In every pair the highest pole cancels, and the next coefficient sums to $-\ell$. Hence

$$
F_1=-\frac1{k^2\ell\delta^3}+O(\delta^{-2}),\qquad
F_3=-\frac1{k\ell^2\delta^3}+O(\delta^{-2}),\qquad
F_{13}=-\frac1{k^2\ell^2\delta^4}+O(\delta^{-3}).
\tag{7.32}
$$

These computations use the finite last resistance $r_4=\delta^{-1}$. Its contribution $-V_3\delta$ to $g_0$ is $O(\delta)$, which is too low an order to change any coefficient displayed in (7.31).

Combining (7.26), (7.29), and (7.32) proves

$$
\begin{aligned}
\delta N_0&\longrightarrow\frac{8b-k-\ell}{k\ell},\\
\delta^4N_1&\longrightarrow
-\left(\frac1{ak^2\ell}+\frac1{ck\ell^2}\right),\\
\delta^6N_2&\longrightarrow-\frac1{ack^2\ell^2}.
\end{aligned}
\tag{7.33}
$$

Because $k+\ell\lt 8b$, the first limit is positive, so $N_0>0$ for all sufficiently small $\delta$. In the exact polynomial set $\alpha=\theta\delta^3$ and multiply by $\delta$. The limit is

$$
\delta N(\theta\delta^3)\longrightarrow
\frac{8b-k-\ell}{k\ell}
-\theta\left(\frac1{ak^2\ell}+\frac1{ck\ell^2}\right).
\tag{7.34}
$$

The quadratic contribution tends to zero: it is $\theta^2\delta^7N_2=O(\delta)$. The limiting affine function has the unique positive zero $\mathcal C$ in (7.1). Values of $\theta$ on either side of this zero, together with the unique positive root in Lemma 7.2, imply $\alpha_\star/\delta^3\to\mathcal C$. After removing the displayed Laurent poles, all coefficients are rational functions regular at $\delta=0$. The limiting zero is simple, so the implicit-function theorem yields the stronger expansion in (7.1). This proves the cubic asymptotic without interchanging a fixed-voltage limit with the high-voltage limit.

### 7.5. Optimization within the five-parameter family

It remains to prove the sharp constant in Theorem 7.1. Let $t=k+\ell$. Cauchy--Schwarz gives

$$
\frac1{ak}+\frac1{c\ell}
\ge\frac{(a^{-1/2}+c^{-1/2})^2}{t},
\tag{7.35}
$$

with equality exactly when $k/\ell=\sqrt{c/a}$. Therefore

$$
\mathcal C
\le\frac{t(8b-t)ac}{(\sqrt a+\sqrt c)^2}
\le\frac{16b^2ac}{(\sqrt a+\sqrt c)^2}.
\tag{7.36}
$$

The second equality requires $t=4b$. For fixed $a+c=1-b$, write $x=\sqrt{ac}\le(a+c)/2$. The function $x^2/(a+c+2x)$ is strictly increasing for $x>0$, so

$$
\frac{ac}{(\sqrt a+\sqrt c)^2}\le\frac{1-b}{8},
\qquad
\mathcal C\le2b^2(1-b)\le\frac8{27}.
\tag{7.37}
$$

Equality in the first inequality requires $a=c=(1-b)/2$; the last polynomial is uniquely maximized at $b=2/3$. Equality in all preceding steps then gives exactly (7.2). At these parameters the three limits in (7.33) are $3/2,-81/16,-729/64$. Thus every $0\lt \theta\lt 8/27$ makes (7.34) positive, proving (7.3). For example, $\theta=1/4$ gives the positive limiting value $15/64$. This completes the proof of Theorem 7.1. $\square$

### 7.6. A fixed-geometry test for a lower curvature bound

The common-curvature test also has an exact robust interpretation. This consequence uses the diagonal-update closure of positive-semidefinite Z-matrices; that matrix mechanism is classical.

**Corollary 7.3 (testing all curvatures above a lower bound).** Fix a regular terminal-face path geometry, its allocation $\lambda$, and its positive supporting marginal vector $q$. For $\alpha>0$, define

$$
D_\alpha=\operatorname{diag}\left(\frac{\alpha q_i}{\lambda_i}\right).
\tag{7.38}
$$

Every admissible utility vector with those operating marginal values and relative curvatures $\gamma_i\ge\alpha$ has nonpositive population cross effects if and only if $K_{D_\alpha}$ is a Z-matrix. If this condition holds and all $\gamma_i>\alpha$, every cross effect is strictly negative.

**Proof.** The common lower-curvature choice is admissible even when $\alpha\ge1$. To see this, at the operating $p_i^*=\lambda_i/z_i$ choose $0\lt \eta_i\lt \min\{\alpha,1\}$ and set $u_i'(p)=q_i(p_i^*/p)^{\eta_i}\exp[-(\alpha-\eta_i)(p-p_i^*)/p_i^*]$. Integrating this marginal from zero gives a finite-at-zero, strictly increasing, strictly concave Inada utility with operating relative curvature $\alpha$. Necessity follows by taking this common lower-curvature choice at every node. For sufficiency, the induced curvature is $D_i=\gamma_iq_i/\lambda_i$, and $\Delta=D-D_\alpha$ is a nonnegative diagonal matrix. The exact matrix update is

$$
K_D=K_{D_\alpha}(I+\Delta K_{D_\alpha})^{-1}.
\tag{7.39}
$$

For positive diagonal $\Delta$, the diagonal-update closure theorem applies because $K_{D_\alpha}\succeq0$. Nonnegative diagonal increments follow by continuity. This proves the nonpositive off-diagonal signs. The kernel of $K_{D_\alpha}$ is spanned by $q>0$ and has dimension one; if it is a Z-matrix, its off-diagonal graph is connected. The irreducible inverse-M-matrix argument therefore gives strict signs when every diagonal increment is positive. Multiplication by the positive factors in the optimizer sensitivity formula preserves these signs. $\square$

Theorem 7.1 also supplies a universal obstruction: any curvature function $g(\delta)$ whose lower bound guarantees monotonicity for every positive path impedance and load profile must satisfy

$$
\liminf_{\delta\downarrow0}\frac{g(\delta)}{\delta^3}\ge\frac8{27}.
\tag{7.40}
$$

Indeed, below the constructed family's critical value one can choose a common positive curvature at least $g(\delta)$ and strictly less than $\alpha_\star(\delta)$, contradicting the proposed guarantee. This cubic lower bound and the dimension-independent sufficient bound of order $\delta$ leave a gap. The family optimization in (7.37) does not close it. The result remains within the common-ratio simplified AC model and the regular terminal-voltage face; it makes no assertion about full complex AC power flow or arbitrary active-set transitions.

## 8. Interpretation, reproducibility, and remaining boundaries

The topology obstruction survives a linear high-voltage limit: its limiting kernel is a weighted constrained inverse on the subspace determined by simultaneous terminal restrictions. Nonlinear AC geometry is essential to certifying the realized finite-voltage optima, but is not the sole cause of the branching failure. The fixed-tree theorem turns this limiting obstruction into a family of exact globally optimal AC allocations with positive relative responses. The explicit two-leaf family makes the effect transparent: square-root utility has relative curvature $1/2$ at every positive rate, yet its leaf cross elasticity tends to $3/14$ while the voltage floor tends to one.

On outward rooted chains, in contrast, there is a single positive active normal. Curvature can eventually enforce the desired signs, and the stronger path estimates in Appendix A make this uniform over every finite path length and positive impedance profile. The cubic family in Section 7 shows that increasingly weak curvature can still fail near nominal voltage when the impedances vary with the voltage deficit. It provides no counterexample to the fixed-positive-curvature path guarantee. Its optimal coefficient is a family-specific result; the universal sharp curvature-versus-voltage threshold remains undetermined.

The exact-arithmetic supplement checks the symbolic identities for the symmetric tree, the rational response and elasticity matrices, and five distinct fixed-tree constructions with three, five, seven, eight, and ten load vertices. It also checks the rooted-chain predicate on the minimal Y-shaped tree and on multiple independent chains. The cubic-path supplement independently extracts cofactor coefficients, checks the general Laurent identities, and tests three exact rational voltage deficits. These checks detect algebraic or indexing errors; the arbitrary-tree existence, component-count theorem, limiting passage, and uniform path estimates rest on the proofs above and below. No numerical optimizer is required for any theorem.

All populations are positive real parameters. A positive local derivative is not a claim about an arbitrary finite change in an integer vehicle count. A derivative on a strict regular face does not describe an active-set transition. Nor does failure of an allocation monotonicity assumption establish instability, nonuniqueness of a stochastic invariant distribution, or failure of a fluid limit. Those questions require additional arguments beyond this paper.

## Appendix A. Uniform protection on an outward rooted chain

This appendix supplies the complete positive estimate used in Theorem 5.1. It is a one-active-floor result and uses only the model and support certificate of Section 2. In particular, the topology theorem does not rely on an external or unproved path-protection claim.

Number the chain $0,1,\ldots,n$, with edge resistances $r_i>0$. Put $s_i=\sum_{j=1}^i r_j$, $S_0=s_n$, and assume

$$
1>V_1>\cdots>V_n=v>\tfrac12,\qquad \tau_i>0.
\tag{A.1}
$$

Only the terminal lower floor is active and all caps are strictly slack. Normalize $q_n=1$ in $J^{\mathsf T}q=-\mu e_n$, $\mu>0$. Multiplying all utilities by a common positive factor changes neither the optimizer nor relative curvature, so this normalization is harmless. Set

$$
\delta=1-v,\quad \eta=\delta/v\lt 1,\quad
E_0=\operatorname{diag}(\tau_i/V_i),\quad
G=L^{-1},\quad H=(L-E_0)^{-1}.
\tag{A.2}
$$

### A.1. Green bounds retaining small coordinates

Weighted first differences verify the classical chain Green formula $G_{ij}=s_{\min(i,j)}$ [Meurant92]. Since $\mathbf1-V=G\tau$, its last coordinate gives

$$
\delta=\sum_i s_i\tau_i.
\tag{A.3}
$$

The minimum formula implies $G_{ik}G_{kj}\le s_kG_{ij}$. Thus $GE_0G\le\eta G$ entrywise. More precisely, the maximum row sum of $GE_0$ is $a_0=\sum_i s_i\tau_i/V_i\le\eta\lt 1$, because its last row dominates the other rows. The Neumann series converges, and induction gives

$$
G\le H=\sum_{m\ge0}(GE_0)^mG\le\frac{G}{1-\eta}.
\tag{A.4}
$$

Every column of $H$ increases strictly down the chain. To see this, put $x=He_j>0$ and $x_0=0$. Summing $(L-E_0)x=e_j$ over rows $k,\ldots,n$ yields

$$
\frac{x_k-x_{k-1}}{r_k}
=\mathbf1_{\{j\ge k\}}+\sum_{\ell=k}^n\frac{\tau_\ell}{V_\ell}x_\ell>0.
\tag{A.5}
$$

Symmetry consequently gives $H_{ij}\le H_{in}$ and $H_{ij}\le H_{nj}$. The normal equation, using $J=-\operatorname{diag}(V)(L-E_0)$, gives

$$
q_i=\frac{\mu H_{in}}{V_i},\qquad
\mu=\frac{v}{H_{nn}},\qquad
\frac{2v-1}{S_0}\le\mu\le\frac{v}{S_0}.
\tag{A.6}
$$

### A.2. A normalized full curvature estimate

Define

$$
\mathcal C=J^{-\mathsf T}CJ^{-1}\succ0,\qquad
\mathcal E=Q^{-1}\mathcal C Q^{-1}\succ0.
\tag{A.7}
$$

Since $J^{-1}T$ embeds the first $n-1$ coordinates, $T^{\mathsf T}\mathcal C T=B$. Moreover,

$$
0\lt \mathcal E_{ij}\le b:=\frac{2S_0}{(2v-1)^2}
\quad\text{for every }i,j.
\tag{A.8}
$$

To prove this bound, use $L=(L-E_0)+E_0$ and $H(L-E_0)=I$ to obtain

$$
HCH=HQ+QH+2HQE_0H.
$$

Equations (A.6)--(A.7) therefore give

$$
\mathcal E_{ij}=
\frac{(q_i+q_j)H_{ij}+2\sum_kH_{ik}q_k(\tau_k/V_k)H_{kj}}
{\mu^2H_{in}H_{jn}}>0.
\tag{A.9}
$$

The first summand is at most $2/(\mu v)$ by (A.5)--(A.6). In the second, $H_{ik}H_{kj}/(H_{in}H_{jn})\le1$. Also

$$
\sum_kq_k\frac{\tau_k}{V_k}
=\mu\sum_kH_{kn}\frac{\tau_k}{V_k^2}
\le\frac{\mu}{v^2}(H\tau)_n,
\qquad (H\tau)_n\le\frac{\delta}{1-\eta},
\tag{A.10}
$$

where the last inequality uses (A.3)--(A.4). Combining these estimates gives

$$
\begin{aligned}
\mathcal E_{ij}
&\le\frac2{\mu v}+\frac{2\delta}{\mu v^2(1-\eta)}
=\frac2{\mu v(1-\eta)}\\
&\le\frac{2S_0}{v^2(1-\eta)^2}
=\frac{2S_0}{(2v-1)^2}.
\end{aligned}
$$

No minimum positive coordinate of either price or load was used.

### A.3. A weighted constrained-inverse lemma

**Lemma A.1.** Let $E\succeq0$ be symmetric with $|E_{ij}|\le b$, and let $W=\operatorname{diag}(w_i)$ with every $w_i>0$. Put $w_+=\sum_iw_i$, $t=bw_+\lt 1/4$, and

$$
Z=(W^{-1}+E)^{-1},\qquad
\mathcal R=Z-\frac{Z\mathbf1\mathbf1^{\mathsf T}Z}{\mathbf1^{\mathsf T}Z\mathbf1}.
\tag{A.11}
$$

Then for $i\ne j$,

$$
\mathcal R_{ij}\le-(1-4t)\frac{w_iw_j}{w_+}\lt 0.
\tag{A.12}
$$

**Proof.** The maximum absolute row sum of $EW$ is at most $t$, so $Z=W\sum_{m\ge0}(-EW)^m$. For $m\ge1$, the absolute value of entry $ij$ of $W(EW)^m$ is at most $bw_iw_jt^{m-1}$; summing gives

$$
|Z_{ij}-w_i\mathbf1_{\{i=j\}}|\le\frac{bw_iw_j}{1-t}.
\tag{A.13}
$$

Write $h=Z\mathbf1$ and $r=t/(1-t)\lt 1$. Summation yields

$$
w_i(1-r)\le h_i\le w_i(1+r),\qquad
\mathbf1^{\mathsf T}Z\mathbf1\le w_+(1+r).
$$

In particular every $h_i>0$. For $i\ne j$,

$$
\begin{aligned}
\mathcal R_{ij}
&\le\frac{w_iw_j}{w_+}
\left[\frac{t}{1-t}-\frac{(1-r)^2}{1+r}\right]\\
&=\frac{w_iw_j}{w_+}\frac{t-(1-2t)^2}{1-t}
=-(1-4t)\frac{w_iw_j}{w_+}.
\end{aligned}
$$

Retaining $w_iw_j$ in every estimate is what removes a minimum-weight hypothesis. $\square$

### A.4. Dimension- and impedance-independent protection

**Theorem A.2 (uniform path protection).** Suppose the operating relative curvatures satisfy $\gamma_i\ge\rho>0$. If

$$
\rho>\frac{8v^2(1-v)}{(2v-1)^3},
\tag{A.14}
$$

then $\partial p_i/\partial z_j\lt 0$ for every $i,j$ on the regular chain face. This holds for every finite chain length and every positive impedance profile, with no minimum-load condition.

**Proof.** For $n=1$, the aggregate allocation is fixed and the own-rate derivative is negative directly. Otherwise $\operatorname{im}T=q^\perp$. Since $D_i=\gamma_iq_i/\lambda_i$, put $w_i=q_i\lambda_i/\gamma_i$. Then

$$
D+\mathcal C=Q(W^{-1}+\mathcal E)Q,
\qquad T^{\mathsf T}(D+\mathcal C)T=M_D.
$$

The constrained inverse on $q^\perp$ is

$$
K_D=(D+\mathcal C)^{-1}
-\frac{(D+\mathcal C)^{-1}qq^{\mathsf T}(D+\mathcal C)^{-1}}
{q^{\mathsf T}(D+\mathcal C)^{-1}q}.
\tag{A.15}
$$

One can verify the identity by its annihilation of $q$ and its inverse action for the bilinear form $D+\mathcal C$ on $q^\perp$. Congruence by $Q$ gives $QK_DQ=\mathcal R$ from Lemma A.1 with $E=\mathcal E$.

Using (A.6), (A.10), and $H_{nn}\ge S_0$ gives

$$
\begin{aligned}
w_+&\le\frac1\rho\sum_i q_i\lambda_i
=\frac\mu\rho(H\tau)_n\\
&\le\frac{v\delta}{\rho S_0(1-\eta)}
=\frac{v^2\delta}{\rho S_0(2v-1)}.
\end{aligned}
\tag{A.16}
$$

Thus

$$
bw_+\le\Theta:=\frac{2v^2(1-v)}{\rho(2v-1)^3}\lt \frac14.
\tag{A.17}
$$

Lemma A.1 proves every off-diagonal entry of $K_D$ is strictly negative. Quantitatively,

$$
(K_D)_{ij}\le-(1-4\Theta)
\frac{\lambda_i\lambda_j}{\gamma_i\gamma_jw_+}\lt 0\qquad(i\ne j).
$$

Proposition 2.2 supplies the cross-derivative and own-derivative conclusions, with global optimality certified by Proposition 2.1. $\square$

At $v=19/20$, the right side of (A.14) is $361/729\lt 1/2$. Consequently every positively weighted square-root utility has strictly negative cross effects on every regular outward rooted chain at that voltage floor. The identical square-root utility branching family in Section 6 violates the corresponding conclusion, even as $v\uparrow1$. This is a topology distinction within the same utility convention and physical model.

## References

**[AVZ20]** A. Aveklouris, M. Vlasiou, and B. Zwart. *A Fluid Model of an Electric Vehicle Charging Network*. arXiv:2004.05637v1, 2020. [Original version](https://arxiv.org/html/2004.05637v1). Section 6 contains the line conjecture; Section 6.1 contains the tree counterexample.

**[AVZ22]** A. Aveklouris, M. Vlasiou, and B. Zwart. A fluid model of an electric vehicle charging network. *Stochastic Systems* **12**(2):151--180, 2022. DOI: [10.1287/stsy.2021.0084](https://doi.org/10.1287/stsy.2021.0084). [Full institutional copy](https://ir.cwi.nl/pub/31743/31743.pdf).

**[RZ14]** J. Reed and B. Zwart. Limit theorems for Markovian bandwidth-sharing networks with rate constraints. *Operations Research* **62**(6):1453--1466, 2014. DOI: [10.1287/opre.2014.1321](https://doi.org/10.1287/opre.2014.1321). [Author manuscript](https://pages.stern.nyu.edu/~jreed/papers/paper14.pdf).

**[GLTL15]** L. Gan, N. Li, U. Topcu, and S. H. Low. Exact convex relaxation of optimal power flow in radial networks. *IEEE Transactions on Automatic Control* **60**(1):72--87, 2015. DOI: [10.1109/TAC.2014.2332712](https://doi.org/10.1109/TAC.2014.2332712). [Full author-hosted article](https://smart.caltech.edu/papers/exactconvexrelaxation.pdf).

**[DKL03]** V. I. Danilov, G. A. Koshevoy, and C. Lang. Gross substitution, discrete convexity, and submodularity. *Discrete Applied Mathematics* **131**(2):283--298, 2003. DOI: [10.1016/S0166-218X(02)00456-0](https://doi.org/10.1016/S0166-218X(02)00456-0).

**[FMKT04]** S. Fujishige, K. Makino, T. Takabatake, and K. Kashiwabara. Polybasic polyhedra: Structure of polyhedra with edge vectors of support size at most 2. *Discrete Mathematics* **280**:13--27, 2004. DOI: [10.1016/j.disc.2003.06.005](https://doi.org/10.1016/j.disc.2003.06.005).

**[CL24]** X. Chen and M. Li. S-convexity and gross substitutability. *Operations Research* **72**(3):1242--1254, 2024; online 2022. DOI: [10.1287/opre.2022.2394](https://doi.org/10.1287/opre.2022.2394). [Online supplement](https://pubsonline.informs.org/doi/suppl/10.1287/opre.2022.2394/suppl_file/opre.2022.2394.sm1.pdf).

**[IKM18]** S. Im, J. Kulkarni, and K. Munagala. Competitive algorithms from competitive equilibria: Non-clairvoyant scheduling under polyhedral constraints. *Journal of the ACM* **65**(1), article 3, 2018; online 2017. DOI: [10.1145/3136754](https://doi.org/10.1145/3136754). [Full author manuscript](https://faculty.ucmerced.edu/sim3/papers/psp-jacm.pdf).

**[GHS26]** A. Galichon, Y.-W. Hsieh, and M. Sylvestre. *Monotone comparative statics under dual submodularity, with an application to aggregate deferred acceptance*. arXiv:2304.12171v3, 2026. [Current version](https://arxiv.org/html/2304.12171v3). This citation refers to the preprint version dated 28 October 2026.

**[CVZ24]** M. H. M. Christianen, M. Vlasiou, and B. Zwart. Comparing power flow models in tree networks with stochastic load demands. In *Operations Research and Enterprise Systems: ICORES 2022/2023, Revised Selected Papers*, 2024. DOI: [10.1007/978-3-031-49662-2_8](https://doi.org/10.1007/978-3-031-49662-2_8). [Full institutional copy](https://pure.tue.nl/ws/portalfiles/portal/344989898/978-3-031-49662-2_8.pdf).

**[DMS17]** K. Dvijotham, E. Mallada, and J. W. Simpson-Porco. High-voltage solution in radial power networks: Existence, properties, and equivalent algorithms. *IEEE Control Systems Letters* **1**(2):322--327, 2017. DOI: [10.1109/LCSYS.2017.2717578](https://doi.org/10.1109/LCSYS.2017.2717578). [Author article](https://www.control.utoronto.ca/~jwsimpson/papers/2017d.pdf).

**[Johnson82]** C. R. Johnson. Inverse M-matrices. *Linear Algebra and its Applications* **47**:195--216, 1982. DOI: [10.1016/0024-3795(82)90238-5](https://doi.org/10.1016/0024-3795(82)90238-5).

**[Chung97]** F. R. K. Chung. *Spectral Graph Theory*. CBMS Regional Conference Series in Mathematics, vol. 92, American Mathematical Society, 1997. [Chapter 1](https://fanchung.ucsd.edu/research/cb/ch1.pdf), especially the graph-Laplacian nullspace statement in Lemma 1.7.

**[Meurant92]** G. Meurant. A review on the inverse of symmetric tridiagonal and block tridiagonal matrices. *SIAM Journal on Matrix Analysis and Applications* **13**(3):707--728, 1992. DOI: [10.1137/0613045](https://doi.org/10.1137/0613045).
