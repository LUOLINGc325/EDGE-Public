---
title: "Optimal induced Johnson and Hamming representations: diameter, rigidity, and rank"
author: "Collaborative multi-model research system"
date: "4 December 2026"
lang: en
---

# Overview

Representing a graph by equal-size sets provides a way to encode its vertices.
Two vertices must be adjacent exactly when one set can be obtained from the
other by exchanging one symbol. This requirement preserves the graph's edges
and nonedges, but it need not preserve distances along graph paths. A long
path can therefore have a representation whose two ends are close together.

There are two different ways to optimize distances. For a selected pair, we
may choose the representation best suited to that pair. Alternatively, we
may require one representation to work well for all pairs at once. These
choices can lead to different answers. The rank is the size of each set;
the host size is the number of available symbols. The corank is the number
of available symbols absent from each set. Optimizing those resources
can also conflict with optimizing the largest distance in the image.

The first main result determines the sharp asymptotic worst case for trees.
The second proves that even bounded-degree trees can exhibit a linear cost
in rank when their best image diameter is required. For example, the
specified tripod construction with 2,163 vertices has minimum rank nine and
best image diameter four. Any representation achieving diameter four needs
rank at least 135 and corank at least 135; a host with 270 symbols attains
both bounds. A rank-nine representation exists, but it cannot have diameter
four. The same dimension conflict holds in Hamming products with arbitrary
finite coordinate alphabets.

The third result identifies a graph-defined class in which all Johnson
representations have the same distances. Its condition says that the edge
classes obtained by repeatedly identifying opposite sides of induced
four-cycles all reach one root. Within the connected triangle-free graphs satisfying
this condition, we obtain a complete representation form, minimum resource
counts, sharp finite order bounds and a recognition procedure. The condition
is essential: these conclusions are not asserted for all representable graphs.

## Notation and navigation

An image distance counts the number of removed symbols in one equal-size
set relative to another; it is half their symmetric difference. A Hamming
distance counts unequal coordinates. A graph-path distance counts edges in
a shortest path of the original graph. Theorem A--C and Section 1 distinguish
these distances and the order of optimization explicitly.

| Reading goal | Complete argument |
| --- | --- |
| Rank and Hamming dimension required at optimal diameter | Parts X and Z |
| All-representation rigidity, exact finite bounds and graph-input recognition | Part Y |
| Sharp worst-case diameter over all trees | Part E |
| Positive-integer constant-weight scales of the truncated tree metric | Top-level Parts I--IV |
| Unit-scale classification, tree obstructions and binary/constant-weight separation | Parts G, T and C |
| Cubical lifting, three-layer resources and the original product/order-ideal proofs | Appendices R and O |

Section, theorem, lemma, corollary and equation numbers are local to their named top-level part.
Appendix R additionally has its own Parts I--IV; a reference made within
that appendix to Part I or Part II is local unless a top-level part is
explicitly named. Appendix O is in Chinese and has its own Sections 1--7.
Its historical pointwise diameter symbol has the meaning explained in
Section 3 of the introduction. The symbols for the one-branch and two-branch
tree families are defined in the part where they are used.

# Abstract

An induced Johnson representation assigns distinct equal-cardinality sets
to graph vertices, with adjacency equivalent to a single exchange.
We study the smallest image diameter of one representation serving every
pair, the rank required to attain it, and graph conditions that determine
all representation distances. The order of minimization matters:
$D_J(G)=\min_S\max_{u,v}|S_u\setminus S_v|$ generally differs from the
pointwise quantity $\max_{u,v}\min_S|S_u\setminus S_v|$.

Three results describe different parts of this optimization problem.
First, the largest possible $D_J(T)$ on $n$-vertex trees is
$(2+o(1))\log n/\log\log n$. The upper construction uses a threshold
branching decomposition, and the lower bound holds in every Johnson
host. Second, there are trees $T_M$ on $16M+3$ vertices with maximum
degree and minimum Johnson rank both nine, but optimal image diameter
four requires rank exactly $M$. The same exact separation holds for
the minimum number of Hamming coordinates, allowing arbitrary finite
alphabets. For an explicit subfamily and every $M\ge135$, a
diameter-four representation in $J(N,k)$ exists exactly when
$k\ge M$ and $N-k\ge M$. Thus its least such host has $2M$
symbols. The minimum rank and minimum diameter cannot be attained
by the same representation.

Third, consider connected triangle-free graphs in which every edge
class generated by opposite sides of induced four-cycles meets one
specified root. For every JIS graph with this property, all Johnson
representations have the same complementary-pair normal form, the same
complete distance matrix, and minimum rank and corank equal to the
root degree $m$. The class can be recognized and its optimal
representation constructed in polynomial time under this graph
condition. If its common diameter is $D$, then
$$
n\ge1+m+\left\lfloor\frac{(D-1)^2}{4}\right\rfloor.
$$
This bound is exact for every $m\ge D\ge2$; at every order $n\ge2$,
the largest diameter in the class is
$\lceil2\sqrt n\rceil-2$. The class includes graphs with no isometric
cube representation, so the statement is about arbitrary induced
Johnson representations, not only partial cubes.

The proofs connect local restrictions on exchanges with classical
constant-intersection families and strong-shattering inequalities.
The complete earlier structure and scale theory is retained, including
the diameter-two triangle-free classification, all-tree integer
constant-weight spectra, partial-Hadamard reductions, and the
order-ideal and Cartesian-product results.

# 1. Quantities, assumptions, and the three main conclusions

All graphs are finite and simple. A Johnson representation uses sets of
one cardinality $k$ in a ground set of size $N$; its corank is
$N-k$. Adjacency is preserved in both directions, while nonedge
distances may be smaller than graph-path distances. We distinguish
$$
\delta_G(u,v)=\min_S d_S(u,v),\qquad
D_{\mathrm{pt}}(G)=\max_{u,v}\delta_G(u,v),\qquad
D_J(G)=\min_S\max_{u,v}d_S(u,v).
$$
The first two allow the representation to depend on the selected pair.
The third requires one common representation. Image diameter also
differs from the diameter $\min(k,N-k)$ of the entire host graph.

Write $j(G)$ for the minimum rank with no image-diameter constraint,
and $j_{\le d}(G)$ for the minimum rank when image diameter is at most
$d$. A Hamming graph is a Cartesian product of complete graphs, with
arbitrary finite coordinate alphabets. The corresponding minimum
coordinate numbers are denoted $\operatorname{Cdim}(G)$ and
$\operatorname{Cdim}_{\le d}(G)$, and $D_H(G)$ is its minimum
image Hamming diameter. Tagging the alphabets gives a Johnson
representation of the same distances and rank equal to the number
of coordinates. These are not fixed-alphabet binary-dimension
parameters.

**Theorem A: the sharp all-tree scale.** For $n\to\infty$,
$$
\max_{|V(T)|=n}D_J(T)
=(2+o(1))\frac{\log n}{\log\log n}.
$$
For a rooted tree with $\ell$ leaves, every integer $b\ge2$
gives the constructive bound
$$
D_J(T)\le b+2\lfloor\log_b\ell\rfloor.
$$
The construction uses at most $2n-2$ ground-set symbols.
Two complete $4h$-ary trees of height $h$, joined at their
roots, have diameter $2h+1$ in every representation.
Their sizes and leaf extensions give the matching leading constant
at all large orders. Since
$\delta_T(u,v)=\min(d_T(u,v),2)$, the worst ratio between a common
representation and the individually best distances is
$(1+o(1))\log n/\log\log n$. Part E proves this theorem.

**Theorem B: exact resource costs at the optimal diameter.**
Let $K$ be any $M$-vertex tree with $M\ge15$,
$\Delta(K)\le9$, and a vertex of degree at least three.
Attach leaves to bring each original vertex's degree to nine,
then subdivide every edge once. The resulting tree $T_K$ has
$16M+3$ vertices and satisfies
$$
j(T_K)=\operatorname{Cdim}(T_K)=9,\qquad
D_J(T_K)=D_H(T_K)=4,
$$
$$
j_{\le4}(T_K)=\operatorname{Cdim}_{\le4}(T_K)=M.
$$
Every Johnson representation of image diameter at most four has
both rank and corank at least $M$.
For the explicit tripod-core family of Part Z, for all $M\ge135$,
the complete feasible host region is
$$
\{(N,k): k\ge M,\ N-k\ge M\}.
$$
Parts X and Z give the proofs and literal set constructions.
The Hamming conclusion is a consequence of the same theorem,
not an independent duplication of its contribution.

**Theorem C: a class with complete representation rigidity.**
In a connected triangle-free graph, form edge classes by taking
the transitive closure of the relation that identifies opposite
edges of induced four-cycles. Suppose every class contains an
edge at a root $r$. If the graph is JIS, each class occurs
exactly once at the root. Let $m=\deg(r)$.
Every normalized Johnson representation then chooses one
symbol from each of $m$ disjoint pairs, with choices determined
by graph-path parities. In particular, all representations
induce the same distances, and minimum rank, corank, and host
size are respectively $m,m,2m$.

For this class the order bound and finite extremum are
$$
n\ge1+m+\left\lfloor\frac{(D_J(G)-1)^2}{4}\right\rfloor,
\qquad
\max_{|V(G)|=n}D_J(G)=\lceil2\sqrt n\rceil-2.
$$
The first bound is attained at every $m\ge D_J(G)\ge2$.
Testing the forced parity words also gives a polynomial
recognition and optimization procedure under the stated
root-coverage condition; a graph without such a root is outside
that procedure's promise. Part Y proves the theorem.
For unrestricted connected JIS graphs, this construction gives
a lower bound of order $2\sqrt n$, but no matching general
upper bound is claimed.

# 2. The mechanisms and their established foundations

The local constraint used in Theorems A and B is valid for every
triangle-free induced Johnson representation: relative to a fixed
represented set at distance $s$, at most $2s$ neighbors of
the current vertex can avoid increasing that distance. Distinct
neighbors must delete distinct symbols and insert distinct symbols.
Only the $s$ currently surplus symbols and $s$ missing reference
symbols can prevent an increase. Theorem A turns this into a
two-sided branching obstruction. Theorem B instead applies it twice
to high-degree vertices of a graph of small image diameter.

Under the diameter-four constraint in Theorem B, all original
degree-nine vertices become a large equidistant family at Johnson
distance two. Relative to one of its sets, its difference supports
have size four and pairwise intersection two. Classical
constant-intersection results force a sunflower. Equal weights leave
three orientations; branching in the underlying core excludes the
two unbalanced ones. The remaining orientation requires a separate
deleted/inserted symbol pair for each core vertex. This yields the
linear rank and corank lower bounds in every host. The explicit
upper constructions attain them, including a Johnson construction
on exactly $2M$ symbols for the exact joint host region.

The sunflower ingredient is inherited from Deza's classical work,
and the difference-support route has a direct modern predecessor
in Koana--Froese--Niedermeier's binary matrix completion theory
[Deza1973; Deza1974; KFN2021]. We give the small constant-intersection
lemma needed here an elementary proof. The new resource statement
concerns all induced representations of the same bounded-degree
tree, with unrestricted alphabets and host size; it is not a claim
of a new sunflower theorem or of a new unconstrained dimension
formula for trees.

Theorem C starts from the induced-square exchange lemma. Root
coverage forces every square class to use its own disjoint symbol
pair. A coordinate pair present together at any vertex must occur
as a full coordinate square somewhere in the graph, even when
paths to that vertex are not monotone or shortest. The lower
half of the classical shattering sandwich inequality then counts
these forced squares [BLR1989; BR1995]. A balanced union of two
of the earlier $L_d$ witnesses attains the bound. The original
$L_d$ family and the counting inequality are inherited;
their exact class-wide combination is proved in Part Y.

Root-path XOR reconstruction, cycle parity conditions, and
four-cycle label propagation have old cubical-embedding
precedents in Havel--Morávek [HM1972]. The recognition corollary
here uses that established procedure after proving that the
graph condition forces every Johnson representation into the
same pairs, with an additional check of induced nonedges.
It does not claim a new general parity algorithm. The graph
class is not identified with daisy cubes or partial cubes:
Part Y supplies a fourteen-vertex example with graph distance
four but forced Johnson distance two for a selected pair.

For Hamming dimension, the tree identity
$\operatorname{Cdim}(T)=\Delta(T)$ is established in the
Hamming representation literature [MMM2017]. The minimum-rank
nine statement alone therefore receives no separate novelty
claim. Theorem B shows that imposing the minimum attainable
image diameter on those same trees changes the minimum
coordinate requirement from a constant to a linear function
of the number of vertices.

The comparisons with general metric embedding require care.
The truncated-metric results of Charikar--Compton--Pabbaraju
[CCP2025] address approximate preservation of prescribed
metrics and dimension reduction. Here edges must have exact
unit Johnson or Hamming distance and nonedges must remain
nonadjacent; the distances of nonedges are part of the
optimization. The results above do not assert an ordinary
$\ell_1$-distortion obstruction or an improvement to that
dimension-reduction theorem.

# 3. Related results and reading route

Parts X and Z establish the exact resource conflict and its
joint host region. Part Y gives the graph condition, all-representation
normal form, finite extremal law, and recognition procedure.
Part E then supplies the all-tree asymptotic theorem, including
the full upper and lower arguments.

The later retained parts study the stronger requirement
$d_S(u,v)=q\min(d_T(u,v),2)$, determine the positive-integer
constant-weight scale spectrum of every tree, and give exact
partial-Hadamard criteria and resource formulas for its infinite
families. Only $q=1$ is an induced unit-adjacency Johnson
embedding; $q>1$ is a scaled metric realization. The classical
real-cut classification, cocktail-party/Hadamard correspondences,
Delaunay completion, and tight-cut rigidity remain explicitly
attributed in those parts.

Appendix R retains the median-graph, three-layer, and original
tree framework. Appendix O supplies the complete product, witness and order-ideal proofs in Chinese,
so the Cartesian-product and order-ideal results quoted in
Appendix R do not rest only on retained statements.
This is a cumulative mathematical manuscript: older results
and their attribution retain their previous scope.
The historical term $D_{\mathrm{JIS}}$ in Appendices R and O means
$D_{\mathrm{pt}}$, not the common-representation $D_J$
used in Theorems A--C.

The finite computation records are checks of explicit
constructions and boundary cases. The universal lower bounds,
normal forms, and impossibility assertions are established by
the written proofs. These computations are not a Lean
certificate or a substitute for the proofs.

# Additional primary references

- [HM1972] I. Havel and J. Morávek, *B-valuations of graphs*,
  Czechoslovak Mathematical Journal **22** (1972), 338--351.
  [DOI](https://doi.org/10.21136/CMJ.1972.101102).
- [Deza1973] M. Deza, *Une propriété extrémale des plans projectifs
  finis dans une classe de codes équidistants*,
  Discrete Mathematics **6** (1973), 343--352.
  [DOI](https://doi.org/10.1016/0012-365X(73)90065-4).
- [Deza1974] M. Deza, *Solution d'un problème de Erdős--Lovász*,
  Journal of Combinatorial Theory, Series B **16** (1974), 166--167.
  [DOI](https://doi.org/10.1016/0095-8956(74)90059-8).
- [KFN2021] T. Koana, V. Froese, and R. Niedermeier, *Binary Matrix
  Completion Under Diameter Constraints*, STACS 2021, LIPIcs
  **187**, 47:1--47:14.
  [DOI](https://doi.org/10.4230/LIPIcs.STACS.2021.47).
- [BLR1989] B. Bollobás, I. Leader, and A. J. Radcliffe, *Reverse
  Kleitman Inequalities*, Proceedings of the London Mathematical
  Society (3) **58** (1989), 153--168.
  [DOI](https://doi.org/10.1112/plms/s3-58.1.153).
- [BR1995] B. Bollobás and A. J. Radcliffe, *Defect Sauer results*,
  Journal of Combinatorial Theory, Series A **72** (1995), 189--208.
  [DOI](https://doi.org/10.1016/0097-3165(95)90060-8).



# References for the tree extremum

- [NS2012] R. Naimi and J. Shaw, *Induced subgraphs of Johnson graphs*,
  Involve 5(1) (2012), 25--37. DOI: 10.2140/involve.2012.5.25.
- [KP2005] S. Klavžar and I. Peterin, *Characterizing subgraphs of Hamming
  graphs*, Journal of Graph Theory 49(4) (2005), 302--312.
  DOI: 10.1002/jgt.20084.
  https://mp.feri.um.si/osebne/peterin/clanki/JGT5672.pdf
- [MMM2017] M. Milanič, P. Muršič and M. Mydlarz, *Induced Embeddings into
  Hamming Graphs*, MFCS 2017, LIPIcs 83, 28:1--28:15.
  DOI: 10.4230/LIPIcs.MFCS.2017.28.
- [FRV1979] P. Flajolet, J.-C. Raoult and J. Vuillemin, *The number of registers
  required for evaluating arithmetic expressions*, Theoretical Computer
  Science (1979). DOI: 10.1016/0304-3975(79)90009-4.
- [Auber2002] D. Auber, *Using Strahler numbers for real time visual exploration
  of huge graphs*, ICCVG 2002, Section 3.
  https://www.labri.fr/perso/auber/download/publi/auberICCVG2002.pdf
- [CCP2025] M. Charikar, S. Compton and C. Pabbaraju, *Embedding Probability
  Distributions into Low Dimensional $\ell_1$: Tree Ising Models via Truncated
  Metrics*, SODA 2025, 3210--3266.
  DOI: 10.1137/1.9781611978322.103. Full version: arXiv:2312.02435.
- [DL1997] M. Deza and M. Laurent, *Geometry of Cuts and Metrics*, Springer,
  1997. DOI: 10.1007/978-3-642-04295-9.
- [DGL1993] M. Deza, V. P. Grishukhin and M. Laurent, *Hypermetrics in Geometry
  of Numbers*, LIENS-93-4, 1993, Proposition 3.7, pp.29--30.
  https://www.di.ens.fr/reports/1993/liens-93-4.A4.pdf
- [DL1994] M. Deza and M. Laurent, *l1-Rigid Graphs*, Journal of Algebraic
  Combinatorics 3 (1994), 153--175. DOI: 10.1023/A:1022441506632.
  https://pure.uvt.nl/ws/files/1216558/Rigid.pdf



# Part X. The exact rank cost of optimal diameter

Section and theorem numbers in this part refer to the rank-cost argument.

## 1. Definitions and the exact theorem

An induced Johnson representation of a finite simple graph assigns
distinct sets $S_v$ of one cardinality $k$, in a finite universe of
size $N$, with
$$
uv\in E(G)\quad\Longleftrightarrow\quad
d_J(S_u,S_v):=|S_u\setminus S_v|=1.
$$
Its image diameter is the maximum of these distances. Write
$D_J(G)$ for the minimum image diameter over all ranks and universes,
and $j(G)$ for the minimum rank with no image-diameter restriction.
For an integer $d$, put
$$
j_{\le d}(G)=\min\{k:\text{an induced rank-}k
\text{ representation has image diameter at most }d\},
$$
with value $+\infty$ if the feasible set is empty. The universe remains
unrestricted in this minimum.

**Theorem 1.1.** Let $K$ be a tree on $M\ge15$ vertices, with
$\Delta(K)\le9$ and at least one vertex of degree at least three.
Attach $9-\deg_K(v)$ new leaves to each $v\in V(K)$, obtaining a
tree $H_K$. Subdivide every edge of $H_K$ once, obtaining $T_K$.
Then
$$
|V(T_K)|=16M+3,\qquad \Delta(T_K)=9,
$$
and
$$
\boxed{\quad j(T_K)=9,\qquad D_J(T_K)=4,\qquad
j_{\le4}(T_K)=M.\quad}                                      \tag{1.1}
$$
In every diameter-four representation, both rank and corank satisfy
$$
k\ge M,\qquad N-k\ge M.                                    \tag{1.2}
$$
The rank bound is attained by an explicit representation in
$J(4M,M)$. Complementing that representation also attains corank
$M$, in $J(4M,3M)$. No assertion that rank and corank are
simultaneously $M$, or that $4M$ is the minimum universe size,
is made.

Thus the minimum rank remains nine while the rank needed to attain
the optimal image diameter is exactly $(|V(T_K)|-3)/16$.
In particular, a rank bound depending only on maximum degree and the
optimal image diameter cannot guarantee attainment of that diameter.
Every representation of $T_K$ with rank less than $M$ has image
diameter at least five. A rank-nine representation with image diameter
at most nine exists. The exact optimum at each intermediate rank is not
claimed.

There are such $K$ for every $M\ge15$: start with a three-armed
tree and lengthen an arm. The assertion is about unweighted, unit-scale
induced representations of trees. It is not an integer dilation of
the pointwise truncated tree metric.

## 2. A local degree constraint

The following is the local counting lemma already proved in the sharp
tree extremal manuscript; it is restated to make the present argument
self-contained.

**Lemma 2.1.** In any induced Johnson representation of a triangle-free
graph, fix a represented set $R$. If $d_J(R,S_v)=s$, at most $2s$
neighbors $w$ of $v$ satisfy
$d_J(R,S_w)\le s$.

**Proof.** Write a neighbor as $S_w=S_v-a_w+b_w$.
Triangle-freeness and injectivity imply that the deleted symbols
$a_w$ are distinct over the neighbors and that the added symbols
$b_w$ are distinct: otherwise two neighbors would coincide or
would be adjacent. Direct counting gives
$$
d_J(R,S_w)=s-\mathbf1_{a_w\notin R}
                    +\mathbf1_{b_w\notin R}.
$$
For this distance not to increase, either
$a_w\in S_v\setminus R$, or
$b_w\in R\setminus S_v$. There are only $s$ symbols of each
kind, and each is usable by at most one neighbor. Taking the union
of these two sets of neighbors proves the bound. $\square$

**Corollary 2.2.** Suppose a triangle-free graph has a representation
of image diameter at most $d$. A vertex of degree greater than
$2d$ is at distance at most $d-1$ from every represented vertex.
Any two vertices of degree greater than $2d$ are at represented
distance at most $d-2$.

**Proof.** If a represented point $R$ were at distance $d$ from
such a vertex, all its neighbors would be nonincreasing relative
to $R$, contradicting Lemma 2.1.
For the second statement, let $u,v$ be two such vertices. The first
part bounds the distance from $v$ to every point, including all
neighbors of $u$, by $d-1$. If $u$ were at distance $d-1$
from $v$, Lemma 2.1 would give
$\deg(u)\le2(d-1)$, another contradiction. $\square$

Consequently, two nonadjacent vertices of degree at least seven
exclude image diameter at most three. In a diameter-four
representation, any independent set of vertices of degree at least
nine is represented by sets at pairwise Johnson distance exactly two.

## 3. A small constant-intersection lemma

This is an elementary special case of the classical constant-
intersection / weak-sunflower phenomenon. It is used as an inherited
coding ingredient; the proof below does not rely on an unverified
general form or a claimed new coding theorem.

**Lemma 3.1.** If a family $\mathcal A$ of at least fourteen distinct
four-element sets has
$|A\cap B|=2$ for every distinct $A,B\in\mathcal A$, then it is
a sunflower: all its members contain one fixed two-element set, and
their remainders are pairwise disjoint.

**Proof.** Fix $A\in\mathcal A$. The other at least thirteen members
have one of the six two-element subsets of $A$ as intersection with
$A$. At least three of them have the same intersection $C$.
Those three members and $A$ all contain $C$, so their four
two-element remainders are pairwise disjoint.

If some $B\in\mathcal A$ did not contain $C$, put
$t=|B\cap C|\le1$. It is not one of these four selected sets.
To intersect each of them in two elements, $B$ would need
$2-t$ elements from each of their disjoint remainders. Thus
$$
4=|B|\ge t+4(2-t)=8-3t\ge5,
$$
a contradiction. All members contain $C$; their pairwise
intersection condition then makes their remainders disjoint.
$\square$

**Lemma 3.2.** Let $S_0,\ldots,S_{M-1}$ be equal-cardinality sets at
pairwise Johnson distance two, where $M\ge15$.
There is a set $R$ and pairwise disjoint two-element sets
$P_0,\ldots,P_{M-1}$ such that
$$
S_i=R\mathbin{\triangle}P_i
\quad\text{for every }i.                                  \tag{3.1}
$$
The integer $|R\cap P_i|$ is independent of $i$, and has one
of the values zero, one, or two.

**Proof.** The $M-1$ sets
$A_i=S_0\mathbin{\triangle}S_i$, $i\ge1$, have size four.
Since symmetric difference preserves Hamming distances,
$|A_i\mathbin{\triangle}A_j|=4$, hence $|A_i\cap A_j|=2$.
Lemma 3.1 supplies their common two-element core $C$.
Set $R=S_0\mathbin{\triangle}C$, $P_0=C$, and
$P_i=A_i\setminus C$ for $i\ge1$.
These pairs are disjoint and give (3.1). Finally
$$
|S_i|=|R|+2-2|R\cap P_i|,
$$
so equal cardinalities force the last assertion. $\square$

The three cases are a common-core family
$S_i=R\cup P_i$, a balanced exchange family
$S_i=R-a_i+b_i$ with $P_i=\{a_i,b_i\}$,
and the complements of a common-core family
$S_i=R\setminus P_i$.
The lemma concerns the distinguished family only. Coordinates
constant on that family need not be constant on the entire graph.

## 4. The rank and corank lower bounds

Let $B=V(K)$, viewed as the original non-leaf vertices in
$T_K$. They are independent in $T_K$, and all have degree nine.
Under any diameter-four representation, Corollary 2.2 therefore
gives
$$
d_J(S_u,S_v)=2\qquad(u,v\in B,\ u\ne v).
$$
Apply Lemma 3.2 to these $M$ sets.

We exclude the zero and two cases of that lemma using a vertex
$v$ with at least three neighbors in $K$. Each $K$-edge
$vw$ has its own subdivision vertex $z_{vw}$ in $T_K$.
The vertices $z_{vw}$ are pairwise nonadjacent neighbors of $v$.

In the zero case, $S_v=R\cup P_v$ and
$S_w=R\cup P_w$, with disjoint pairs.
Every Johnson common neighbor of these two sets has the form
$$
R\cup\{p_v,p_w\},
\qquad p_v\in P_v,\quad p_w\in P_w.                         \tag{4.1}
$$
For completeness, this follows from their distance two: their
intersection has size $k-2$, and a common neighbor must contain
that intersection and one of the two elements exclusive to each
endpoint. Thus the three subdivision vertices would all delete
one of only two symbols of $P_v$ on leaving $S_v$.
This contradicts the distinct-deletion condition used in Lemma 2.1.

In the two case, $S_v=R\setminus P_v$. A common neighbor of
$S_v,S_w$ is
$$
(R\setminus(P_v\cup P_w))\cup\{p_v,p_w\}.
$$
Relative to $S_v$, it adds one of only two symbols of $P_v$.
Three subdivision neighbors contradict distinct additions.
This argument also follows by complementing the whole
representation, but the displayed form makes its scope explicit.

Only the one case remains. Write
$P_v=\{a_v,b_v\}$, where $a_v\in R$ and $b_v\notin R$.
All these pairs are disjoint and
$$
S_v=R-a_v+b_v.
$$
The $M$ distinct $a_v$'s lie in $R$; the $M$ distinct
$b_v$'s lie outside it. Since each represented set and $R$
have cardinality $k$, this proves
$$
k\ge M,\qquad N-k\ge M.
$$
No normalization of the other vertices, fixed rank, or bound on the
host was assumed.

## 5. An induced representation of rank exactly M

Number $V(K)$ by $1,\ldots,M$.
For each $v$, assign its $9-\deg_K(v)$ attached leaves
distinct ports $p$ in
$$
[M]\setminus(\{v\}\cup N_K(v)).
$$
This is possible because
$$
M-1-\deg_K(v)\ge9-\deg_K(v)
$$
for $M\ge10$. Ports may be reused at different source vertices.

Use $M$ Hamming coordinates. Coordinate $i$ has four tagged
letters $b_i,a_i,c_i,d_i$; alphabets of different coordinates
are disjoint. Start from the all-$b$ word. The following table
lists its nonbase entries for each vertex of $T_K$.

| Vertex | Nonbase entries |
| --- | --- |
| An original vertex $v\in V(K)$ | $a_v$ in coordinate $v$ |
| The subdivision vertex of a $K$-edge $vw$ | $a_v,a_w$ in coordinates $v,w$ |
| The subdivision vertex on the leaf arm with source $v$ and port $p$ | $a_v,c_p$ in coordinates $v,p$ |
| The terminal leaf of that arm | $d_v,c_p$ in coordinates $v,p$ |

Each word differs from the base in at most two coordinates, so all
pairwise Hamming distances are at most four.
The words are distinct. A word represents the set of its $M$
tagged letters; then Johnson distance is exactly Hamming distance,
giving a representation in $J(4M,M)$.

We verify that its edges are precisely those of $T_K$.
The only pairs at Hamming distance one are:

1. an original vertex and the midpoint of an incident $K$-edge;
2. an original vertex and a midpoint of one of its own leaf arms;
3. a leaf-arm midpoint and the terminal leaf of that same arm.

Here is a complete nonedge check. Distinct original vertices
have disjoint one-coordinate supports and distance two.
An original vertex and a nonincident $K$-midpoint have distance
three. For a leaf-arm midpoint, the source original vertex has
distance one; the port original vertex has distance two because
$a_p\ne c_p$; other originals have distance three.
A terminal leaf is at distance two from either its source or port
original, and three from every other original.

Two distinct $K$-midpoints agree in at most one nonbase entry;
they have distance two if their edges meet, and four otherwise.
A $K$-midpoint and leaf-arm midpoint could have the same two
support coordinates only if the port were a neighbor of its
source in $K$, which is forbidden. With one common coordinate
their distance is at least two. A $K$-midpoint and a terminal
leaf disagree in every common nonbase coordinate, since letters
$a,c,d$ are different, and have distance at least two.

Among leaf-arm midpoints, two at the same source have distinct
ports; two at a common port have distinct sources. These give
distance two. Reversing the source and port swaps $a$ and $c$
in both coordinates, also giving distance two. All other pairs
have distance at least three. The corresponding argument for two
terminal leaves uses $d,c$ instead of $a,c$.

Finally consider a midpoint of arm $(v,p)$ and the terminal leaf
of arm $(w,q)$. If the arms coincide, their distance is one,
as intended. If the source is the same and the ports differ,
their distance is three. If the port is the same and the sources
differ, their distance is two. If the two support coordinates are
reversed, the letters $a,c$ and $c,d$ disagree in both
coordinates. Every other case has distance at least three.
This verifies all pairs.

Thus $j_{\le4}(T_K)\le M$. Combined with Section 4 this gives
equality.

## 6. Minimum diameter, minimum rank, and size

There are at least two nonadjacent degree-nine original vertices.
The consequence of Corollary 2.2 stated after its proof excludes
diameter at most three. Section 5 supplies diameter at most four;
hence $D_J(T_K)=4$.

Any induced Johnson representation of a triangle-free graph has
rank and corank at least its maximum degree, by distinct deletions
and additions at a maximum-degree vertex. Thus $j(T_K)\ge9$.
For the opposite bound, properly edge-color the tree $T_K$
with nine colors. For each color, remove its edges and assign one
coordinate symbol to each resulting connected component.
The word for a vertex lists its component symbols.
Along an edge only its own color coordinate changes. Along a path
between nonadjacent vertices, at least two colors occur, since
consecutive edges have distinct colors. Each color on the path
separates the endpoints in its deleted-edge forest.
Consequently this is an induced nine-coordinate Hamming
representation, and tagging coordinates gives rank nine in a
Johnson graph. Its image diameter is at most nine.
This standard component construction is the one already attributed
to the Hamming edge-label framework in the earlier manuscript;
it is not a new rank theorem for trees.

Since $K$ has $M-1$ edges, the number of attached leaves is
$$
\sum_{v\in V(K)}(9-\deg_K(v))=9M-2(M-1)=7M+2.
$$
Therefore $|V(H_K)|=8M+2$. Once subdividing all edges of this
tree gives $|V(T_K)|=2|V(H_K)|-1=16M+3$, and subdivision
does not change the maximum degree nine. This completes all
claims in Theorem 1.1.

## 7. A graph certificate that applies beyond trees

The lower-bound argument has the following direct form.

**Corollary 7.1.** Let $G$ be a finite triangle-free graph with an
independent set $B$ of $M\ge15$ vertices, each of degree at least
nine. Suppose some $v\in B$ has three distinct neighbors
$z_1,z_2,z_3$, each of which is also adjacent to a vertex of
$B\setminus\{v\}$. Then every induced Johnson representation of
$G$ of image diameter at most four has rank and corank at least
$M$.

**Proof.** Corollary 2.2 forces all sets for $B$ to have pairwise
Johnson distance two. Lemma 3.2 gives its three possible
orientations. In the common-core orientation, each $z_i$ is a
common neighbor of the sets for $v$ and some other vertex in
$B$; consequently it deletes one of the two symbols of $P_v$.
The three distinct neighbors of $v$ cannot do this in a
triangle-free induced representation. In the complementary
orientation, the three additions are confined to $P_v$, giving
the same contradiction. The balanced orientation forces
$k,N-k\ge M$ as in Section 4. $\square$

This supplies a finite, graph-theoretic certificate for a rank
lower bound under a diameter constraint. It is a sufficient
certificate, not a characterization of all graphs meeting that
constraint and not a solution of general Johnson recognition.

## 8. The same exact conflict for Hamming coordinate dimension

A Hamming graph here is a finite Cartesian product of complete
graphs, with an arbitrary finite alphabet in each coordinate.
For an induced representation, image Hamming distance counts
the coordinates in which two words differ. Define
$\operatorname{Cdim}(G)$ to be the minimum number of such
coordinates, $D_H(G)$ the minimum image Hamming diameter over
all such representations, and
$\operatorname{Cdim}_{\le d}(G)$ the minimum number of
coordinates among representations of image diameter at most
$d$.

**Corollary 8.1.** For every tree $T_K$ in Theorem 1.1,
$$
\operatorname{Cdim}(T_K)=9,\qquad D_H(T_K)=4,\qquad
\operatorname{Cdim}_{\le4}(T_K)=M.                          \tag{8.1}
$$
The diameter-four construction uses four letters in each of its
$M$ coordinates. The dimension-nine construction may use
larger finite alphabets.

**Proof.** Tag the alphabets of any $r$-coordinate Hamming
representation to make them disjoint. Replace each word by the
set of its $r$ coordinate letters. This preserves all
distances exactly and yields an induced Johnson representation
of rank $r$. Therefore Theorem 1.1 gives
$D_H(T_K)\ge4$ and
$\operatorname{Cdim}_{\le4}(T_K)\ge M$.
Section 5 supplies the opposite inequalities simultaneously.
At a vertex of a triangle-free graph, distinct incident Hamming
edges must change distinct coordinates: two neighbors changing
the same coordinate would be adjacent. Thus
$\operatorname{Cdim}(T_K)\ge9$; the nine-coordinate
construction in Section 6 gives equality. $\square$

This is a consequence of the same rank/diameter theorem, not a
second independent core contribution. It concerns arbitrary
Hamming factors, not the minimum number of binary hypercube
coordinates. In particular, it does not assert that these
arbitrarily large trees fit in a fixed binary nine-cube.


# Part Z. An exact joint host region

The parent theorem cited in this part is Part X, Theorem 1.1.

## 1. The full feasible region

For $M\ge135$, use vertices $0,\ldots,M-1$ for the tree $K_M$
whose edges are
$$
01,\quad02,\quad03,\quad\{i,i+1\}\ (3\le i\le M-2).
$$
Thus $K_M$ is a three-armed tree with two arms of length one.
Form $H_M$ by attaching $9-\deg_{K_M}(v)$ leaves at each vertex,
and put $T_M=S(H_M)$, subdividing every edge once.

**Theorem 1.1.** The tree $T_M$ has $16M+3$ vertices and maximum
degree nine. It has $j(T_M)=9$ and $D_J(T_M)=4$.
For every pair of integers $N,k$ with $0\le k\le N$, it admits
an induced representation in $J(N,k)$ of image diameter at most
four if and only if
$$
\boxed{\quad k\ge M\quad\hbox{and}\quad N-k\ge M.\quad}       \tag{1.1}
$$
In particular, the minimum host size among optimal-diameter
representations is $2M=(|V(T_M)|-3)/8$, and it is attained
simultaneously with minimum feasible rank and corank $M$.

All necessity statements and the unrestricted minimum rank and
diameter follow from the parent theorem: $K_M$ has $M\ge15$
vertices, maximum degree three, and a degree-three vertex.
It remains to construct a diameter-four representation in
$J(2M,M)$. Padding it by $k-M$ common symbols and
$N-k-M$ unused symbols proves sufficiency throughout (1.1).

## 2. Explicit sets on 2M symbols

Use disjoint symbols $a_i,b_i$, for $i\in\mathbb Z/M\mathbb Z$,
and put $R=\{a_i:i\in\mathbb Z/M\mathbb Z\}$.
For index sets $A,B\subseteq\mathbb Z/M\mathbb Z$ of equal
size, write
$$
S(A,B)=(R\setminus\{a_i:i\in A\})\cup\{b_i:i\in B\}.
$$
The index sets $A,B$ are allowed to overlap.

Each original vertex $v\in V(K_M)$ receives
$$
S_v=S(\{v\},\{v\}).
$$
For a $K_M$-edge $vw$, its subdivision vertex receives
$$
S_{vw}=S(\{v,w\},\{v,w\}).
$$

Let $r_v=9-\deg_{K_M}(v)$; it is six, seven, or eight.
Index the $r_v$ pendant arms at $v$ by the distinct integers
$$
s\in\{10,11,\ldots,9+r_v\}\subseteq\{10,\ldots,17\}.
$$
For such an arm define, modulo $M$,
$$
p=v+s,\qquad q=v+s+20,\qquad t=v+2s+70.
$$
Give its subdivision vertex and its terminal leaf respectively
$$
U_{v,s}=S(\{v,p\},\{v,q\}),\qquad
L_{v,s}=S(\{v,p\},\{q,t\}).                                \tag{2.1}
$$

The residues $v,p,q,t$ are pairwise distinct. Indeed, relative
to $v$, their displayed integer offsets are
$$
0,\qquad s\in[10,17],\qquad s+20\in[30,37],\qquad
2s+70\in[90,104].
$$
These intervals are disjoint and contained in $[0,M-1]$ for
$M\ge135$. Translating by $v$ modulo $M$ preserves
distinctness. In particular,
$$
\{v,p\}\cap\{v,q\}=\{v\},\qquad
\{v,p\}\cap\{q,t\}=\varnothing.                           \tag{2.2}
$$
Every constructed set has $M$ elements and is at Johnson
distance at most two from $R$. Hence their pairwise distances
are at most four, whether or not $R$ itself is represented.

## 3. Distinct index pairs and inducedness

We first record an elementary uniqueness fact. If
$1\le h,h'\le67$ and $M\ge135$, then
$$
\{x,x+h\}=\{y,y+h'\}\quad\text{in }\mathbb Z/M\mathbb Z
$$
implies $x=y$ and $h=h'$.
Equality either matches the first endpoints, giving this result,
or reverses the two endpoints, in which case $h+h'\equiv0\pmod M$.
The latter is impossible since $2\le h+h'\le134< M$.

The deletion pairs $A$ of the two-exchange sets have two types:
the edges of $K_M$, whose displayed positive gaps are $1,2,3$,
and the arm pairs $\{v,v+s\}$, whose positive gaps are $10,\ldots,17$.
They are all distinct except that the midpoint and leaf of one
arm deliberately have the same deletion pair.

The addition pairs $B$ have three types:
$$
\begin{array}{c|c}
\text{vertex type}&\text{positive gap of its addition pair}\\ \hline
K_M\text{-edge midpoint}&1,2,3\\
\text{arm midpoint }U_{v,s}&s+20\in[30,37]\\
\text{arm leaf }L_{v,s}&s+50\in[60,67].
\end{array}
$$
The uniqueness fact makes all addition pairs distinct across
these types and within the first two types. Within the leaf
type, the pair is $\{q,q+s+50\}$; equality forces $s=s'$
and $q=q'$, which then forces $v=v'$.
Thus addition pairs are distinct for all distinct two-exchange
vertices.

For two sets with $|A|=|B|=|A'|=|B'|=2$, direct counting gives
$$
d_J(S(A,B),S(A',B'))
=4-|A\cap A'|-|B\cap B'|.                                \tag{3.1}
$$
If their deletion pairs differ, each intersection on the right
is at most one, so their distance is at least two.
If their deletion pairs agree, they are exactly the midpoint
and leaf of one arm. By the pairwise distinctness of $v,p,q,t$,
their addition pairs $\{v,q\}$ and $\{q,t\}$ intersect only
in $q$. Their distance is therefore one, as required.
This also proves that all two-exchange sets are distinct.

For a core vertex $x$ and a two-exchange set, the corresponding
formula is
$$
d_J(S_x,S(A,B))
=3-\mathbf1_{x\in A}-\mathbf1_{x\in B}.                   \tag{3.2}
$$
A $K_M$-midpoint is therefore adjacent exactly to its two core
endpoints. By (2.2), an arm midpoint is adjacent to its own core
source and to no other core vertex; an arm leaf is adjacent to
no core vertex. Distinct core vertices have distance two.
No core set can equal a two-exchange set because its distance
from $R$ is one, whereas a two-exchange set's distance is two.

Equations (3.1)--(3.2) exhaust all pairs. The only edges are
the two incidences of each subdivided $K_M$-edge, the source
to midpoint edge of every pendant arm, and that midpoint to
its terminal leaf. This is exactly $T_M$.
Together with the diameter bound in Section 2 and the parent
lower bound, this proves Theorem 1.1.

## 4. Scope of the refinement

This is an exact joint resource region for the particular
tripod-core family $T_M$, for every $M\ge135$. It does not
claim that $J(2M,M)$ works for every core $K$ in the parent
theorem, or that the threshold 135 is necessary or optimal.
The construction is a Johnson representation, not a choice of
one symbol from each of $M$ disjoint pairs at every vertex.
For example an arm set can contain both $a_q,b_q$ and neither
$a_p,b_p$. It must not be advertised as a binary $M$-cube
representation preserving these distances.

The parent Hamming conclusion remains valid by its separate
four-letter-per-coordinate construction:
$\operatorname{Cdim}(T_M)=9$, $D_H(T_M)=4$, and
$\operatorname{Cdim}_{\le4}(T_M)=M$.
The present host improvement is one refinement of the same
rank/diameter conflict, not an unrelated extra core theorem.



# Part Y. Rooted square propagation and sharp finite diameter bounds

Section and theorem numbers in this part refer to the square-class argument.

## 1. Problem, scope, and the result

An induced Johnson representation of a finite graph $G$ is an injective assignment of equal-cardinality finite sets $S_v$ such that

$$
uv\in E(G)\quad\Longleftrightarrow\quad
d_S(u,v):=|S_u\setminus S_v|=1.
$$

Write

$$
D_J(G)=\min_S\max_{u,v\in V(G)}d_S(u,v).
\tag{1.1}
$$

The minimum is over all ranks and all finite hosts. This is the common-representation minimax quantity. It differs from the Naimi–Shaw pointwise convention $\max_{u,v}\min_S d_S(u,v)$.

For a graph $G$, define an equivalence relation on $E(G)$ by declaring opposite edges of an **induced four-cycle** equivalent and taking the transitive closure. In this note its equivalence classes are called **square classes**. This definition uses only the abstract graph. It is not a definition of the Djoković–Winkler relation, and no identification with that relation is assumed.

Consider the following condition on a connected triangle-free graph with a specified root $r$:

$$
\text{Every square class contains an edge incident with }r.
\tag{R}
$$

Let $\mathcal R$ be the class of connected triangle-free JIS graphs that have at least one root satisfying (R).

**Theorem 1.1.** Let $G\in\mathcal R$, let $r$ satisfy (R), let $n=|V(G)|$, and put $m=\deg_G(r)$.

1. Every square class contains **exactly one** root edge. There are $m$ classes. There is a graph-determined map $\phi:V(G)\to\{0,1\}^m$, with $\phi(r)=0$, for which every induced Johnson representation has the form

   $$
   S_v=C\cup\{a_i:\phi_i(v)=0\}\cup\{b_i:\phi_i(v)=1\},
   \tag{1.2}
   $$

   where the $2m$ symbols $a_i,b_i$ are pairwise distinct and $C$ is disjoint from them. Thus **all representations give the same complete distance matrix**:

   $$
   d_S(u,v)=|\phi(u)\triangle\phi(v)|.
   \tag{1.3}
   $$

   In particular, the minimum rank and minimum corank both equal $m$, and the minimum ground-set size equals $2m$.

2. If $R=|\phi(v)|$ for any vertex $v$, then

   $$
   n\ge 1+m+\binom R2.
   \tag{1.4}
   $$

   If $u,v$ differ in $D$ coordinates, put

   $$
   a=|\phi(u)\setminus\phi(v)|,\qquad
   b=|\phi(v)\setminus\phi(u)|,\qquad a+b=D.
   $$

   Then

   $$
   n\ge1+m+\binom a2+\binom b2.
   \tag{1.5}
   $$

   Consequently,

   $$
   \boxed{\quad
   n\ge1+m+\left\lfloor\frac{(D_J(G)-1)^2}{4}\right\rfloor
   \ge1+\left\lfloor\frac{(D_J(G)+1)^2}{4}\right\rfloor.
   \quad}
   \tag{1.6}
   $$

3. For every $n\ge2$,

   $$
   \boxed{\displaystyle
   \max_{\substack{G\in\mathcal R\\|V(G)|=n}}D_J(G)
   =\lceil2\sqrt n\rceil-2.}
   \tag{1.7}
   $$

   More precisely, for integers $m\ge D\ge2$, the minimum possible order of a graph in this class with a root of degree $m$ and image diameter $D$ is

   $$
   \boxed{\displaystyle
   1+m+\left\lfloor\frac{(D-1)^2}{4}\right\rfloor.}
   \tag{1.8}
   $$

4. The hypothesis can be checked in polynomial time. For an input graph satisfying root coverage, the forced map in (1.2) also gives a polynomial recognition procedure: it either constructs an induced Johnson representation, or detects a necessary inconsistency. If no root satisfies (R), this procedure makes no conclusion about JIS representability.

The new counting application in this note combines the baseline square-propagation mechanism with the **classical** lower half of the shattering sandwich inequality. Neither the square lemma nor that set-system inequality is presented as a new general method. The precise result is the graph-defined all-representation theorem, its sharp finite order–diameter tradeoff, and the matching realization for every order. Any priority statement is limited to the primary comparisons in Section 8 and the introduction.

## 2. The square lemma and the complete representation form

We include the elementary square argument to specify exactly what is propagated.

**Lemma 2.1.** In an induced Johnson representation of an induced four-cycle, opposite edges exchange the same unordered pair of symbols.

**Proof.** Let one corner be $A$ and its two neighbors be

$$
A-a+b,\qquad A-c+d,
$$

where $a,c\in A$ and $b,d\notin A$. These two neighbors are nonadjacent, so $a\ne c$ and $b\ne d$. All four symbols are therefore distinct. Put $K=A\setminus\{a,c\}$.

The two neighbors have intersection $K$ and respective differences $\{c,b\}$ and $\{a,d\}$. Every common Johnson neighbor of these two sets contains $K$ and chooses one symbol from each difference. Of the four possibilities, one is $A$, two are adjacent to $A$, and the only remaining one is

$$
A-\{a,c\}+\{b,d\}.
$$

This must be the fourth corner because the four-cycle is induced. Its opposite edges have the asserted replacement labels. ∎

Fix any representation of a graph satisfying the hypotheses of Theorem 1.1. For each root edge $rv_i$, write its replacement as

$$
S_{v_i}=S_r-a_i+b_i,
\qquad a_i\in S_r,\quad b_i\notin S_r.
$$

The neighbors of $r$ form an independent set because the graph is triangle-free. Two different root edges cannot delete the same symbol: their neighbors would then differ only in the inserted symbols and would be adjacent. They cannot insert the same symbol for the analogous reason. Every deletion lies in $S_r$, and every insertion lies outside it. Hence all root pairs $\{a_i,b_i\}$ are pairwise disjoint.

By Lemma 2.1, every edge in a square class exchanges the same unordered pair. If two distinct root edges were in the same class, their unordered pairs would coincide, contradicting the preceding disjointness. Thus each class contains at most one root edge. Condition (R) supplies one, so it supplies exactly one.

Number the classes by their root edges. Every graph edge now exchanges the pair $\{a_i,b_i\}$ associated with its class. At the root, exactly $a_i$ is present from that pair. Since $G$ is connected, following a path shows that every represented vertex contains exactly one symbol of each pair. Symbols outside these pairs never change along an edge, and consequently form one common set $C$. This proves (1.2).

The bit $\phi_i(v)$ records which member of the pair is present. It can equally be computed by the parity of the number of class-$i$ edges on a path from $r$ to $v$. It is independent of the chosen representation and path: every representation realizes precisely those toggles, and its final set is independent of the path. Injectivity and inducedness follow from the assumed representation. Formula (1.3) is immediate.

After the common symbols $C$ and the unused host symbols are removed, every representation has rank $m$ and uses exactly the $2m$ active symbols. Conversely, the pairs $\{a_i,b_i\}$ give such a representation directly. This proves the exact rank, corank, and host assertions.

This argument does not require the graph metric to be isometric in the cube, and makes no such assertion. The metric being fixed is the ambient Johnson metric.

## 3. A represented vertex forces coordinate squares

Identify each $\phi(v)$ with the subset of $[m]$ on which its bits are one, and let

$$
\mathcal F=\{\phi(v):v\in V(G)\}\subseteq2^{[m]}.
$$

The root gives $\varnothing\in\mathcal F$, and the root neighbors give every singleton. Each edge changes exactly its square-class coordinate.

**Lemma 3.1.** If some $F\in\mathcal F$ contains two coordinates $i,j$, then $G$ contains a square in coordinates $i,j$. In set-family terms, $\{i,j\}$ is strongly shattered by $\mathcal F$.

**Proof.** Take any graph path from the root to the vertex represented by $F$. Project its bit sequence to coordinates $i,j$. It starts at $00$ and ends at $11$. The first occurrence of $11$ is preceded by $10$ or $01$.

Suppose it is preceded by $10$, so the graph path uses a class-$j$ edge whose two endpoints both have $i$-bit one. The root edge of class $j$ has $i$-bit zero at both endpoints. By the definition of the class, there is a sequence of class-$j$ edges joining these two edges, each obtained from the preceding edge by passing to the opposite edge of an induced square.

In one such step the constant $i$-bit of the class-$j$ edge must change. In the forced cube representation, opposite class-$j$ edges differ in the other coordinate of that square. Therefore that other coordinate is $i$. The square realizes all four bit patterns on $\{i,j\}$ with every outside coordinate fixed. The case with predecessor $01$ is identical with $i,j$ exchanged. ∎

There is no assumption that the path is monotone, shortest, or isometric. The argument uses only the first appearance of the projected pattern $11$ and a square-class chain.

For a pair $u,v$, the sets

$$
I=\phi(u)\setminus\phi(v),\qquad
J=\phi(v)\setminus\phi(u)
$$

are disjoint. Lemma 3.1 applies to every coordinate pair inside $I$, because $I\subseteq\phi(u)$, and to every coordinate pair inside $J$, because $J\subseteq\phi(v)$. Coordinates that are one at both endpoints cause no problem. **No projection that could delete or identify vertices is used**: all squares are found in the original full family $\mathcal F$.

The lemma stops at pairs. For example, the baseline $L_3$ has a vertex containing all three coordinates but has no three-dimensional coordinate cube. A higher-dimensional strong-shattering conclusion cannot be inferred.

## 4. The classical strong-shattering bound, with proof

A set $I\subseteq[m]$ is **strongly shattered** by $\mathcal A\subseteq2^{[m]}$ if there is a fixed $B\subseteq[m]\setminus I$ with

$$
\{B\cup X:X\subseteq I\}\subseteq\mathcal A.
$$

Thus a strongly shattered two-set is exactly a coordinate square contained in the family. Denote the family of strongly shattered sets by $\operatorname{sstr}(\mathcal A)$.

The inequality

$$
|\operatorname{sstr}(\mathcal A)|\le|\mathcal A|
\tag{4.1}
$$

is classical. Bollobás and Radcliffe's 1995 paper, Section 1, calls the same notion “strongly traced” and explicitly attributes the inequality to Bollobás, Leader, and Radcliffe's *Reverse Kleitman Inequalities* (1989). It is the lower half of the usual shattering sandwich inequality. [Primary sources: [BR95, Section 1](https://www.math.unl.edu/~aradcliffe1/Papers/sauer.pdf#page=3); [BLR89](https://doi.org/10.1112/plms/s3-58.1.153).]

Here is a self-contained proof of precisely the half needed.

**Proof of (4.1).** Induct on the size of the ground set. The empty ground set is immediate, including the empty family. For one distinguished coordinate $x$, write the two sections on the remaining coordinates as $\mathcal A_0,\mathcal A_1$.

The strongly shattered sets not containing $x$ are exactly

$$
\operatorname{sstr}(\mathcal A_0)
\cup
\operatorname{sstr}(\mathcal A_1).
$$

The strongly shattered sets containing $x$ are exactly $I\cup\{x\}$ with

$$
I\in\operatorname{sstr}(\mathcal A_0\cap\mathcal A_1).
$$

Because

$$
\operatorname{sstr}(\mathcal A_0\cap\mathcal A_1)
\subseteq
\operatorname{sstr}(\mathcal A_0)
\cap
\operatorname{sstr}(\mathcal A_1),
$$

inclusion–exclusion and induction give

$$
\begin{aligned}
|\operatorname{sstr}(\mathcal A)|
&\le
|\operatorname{sstr}(\mathcal A_0)|
+
|\operatorname{sstr}(\mathcal A_1)|\\
&\le|\mathcal A_0|+|\mathcal A_1|
=|\mathcal A|.
\end{aligned}
$$

∎

We apply (4.1) to the full family $\mathcal F$, which has $n$ elements. It strongly shatters the empty set and all $m$ singletons. By Lemma 3.1 it also strongly shatters every pair inside any represented word $F$. For $|F|=R$, this counts

$$
1+m+\binom R2
$$

distinct strongly shattered sets and proves (1.4).

For the two disjoint sets $I,J$ of Section 3, the pair collections inside them are disjoint. Counting the empty set, all singletons, and these pairs proves

$$
n\ge1+m+\binom a2+\binom b2.
$$

For nonnegative integers $a+b=D$,

$$
\binom a2+\binom b2
\ge\left\lfloor\frac{(D-1)^2}{4}\right\rfloor,
$$

with equality when $|a-b|\le1$. Since $m\ge D$, this proves (1.6). Finally,

$$
1+\left\lfloor\frac{(D+1)^2}{4}\right\rfloor\le n
\quad\Longleftrightarrow\quad
D+1<2\sqrt n,
$$

so the integer diameter satisfies

$$
D_J(G)\le\lceil2\sqrt n\rceil-2.
\tag{4.2}
$$

## 5. Matching constructions and exact finite extrema

### 5.1 The baseline family

For $d\ge0$, put $P_t=\{1,\ldots,t\}$, and let

$$
\mathcal L_d=
\{P_t:0\le t\le d\}
\cup
\{P_t\cup\{j\}:1\le j\le d,\ 0\le t\le j-2\}.
\tag{5.1}
$$

For $d=0$ this is the one-vertex family $\{\varnothing\}$. Let $L_d$ be the induced cube graph on this family, rooted at $\varnothing$. Its order is

$$
|V(L_d)|=1+\frac{d(d+1)}2.
\tag{5.2}
$$

This is the family proved in Appendix O, Section 4. The relevant squares, for $1\le i< j\le d$, are

$$
P_{i-1},\quad
P_i,\quad
P_i\cup\{j\},\quad
P_{i-1}\cup\{j\}.
\tag{5.3}
$$

Their opposite edges propagate coordinate $j$ from the root edge to the prefix edge $P_{j-1}P_j$. Every other coordinate edge in the displayed family is either one of these propagated edges or the opposite edge of a prefix edge in (5.3). Thus every square class is represented at the root.

The root and $[d]$ have image distance $d$, and no two represented words differ in more than $d$ coordinates. Theorem 1.1 therefore gives the baseline rigidity and additionally proves its **rooted order optimality**: in class $\mathcal R$, a root with degree $d$ and a vertex at image distance $d$ needs at least

$$
1+d+\binom d2=1+\frac{d(d+1)}2
$$

vertices. Allowing extra root directions only increases the lower bound. This optimality is for condition (R), not for all possible JIS rigidity mechanisms.

### 5.2 A balanced union at the root

Take disjoint coordinate sets $I,J$ of sizes $a,b$. Place $\mathcal L_a$ on $I$ and $\mathcal L_b$ on $J$, and identify their empty-set roots. The resulting graph is the one-vertex union

$$
W_{a,b}=L_a\vee L_b.
$$

Two nonempty words in different coordinate sets have Hamming distance at least two, so no cross edge is introduced. Every square class remains represented at the common root. The two full words $I,J$ have distance $a+b$ in **every** Johnson representation, and all represented distances are at most $a+b$. Hence

$$
D_J(W_{a,b})=a+b,
\qquad
|V(W_{a,b})|
=
1+\frac{a(a+1)}2+\frac{b(b+1)}2.
\tag{5.4}
$$

For $a=\lfloor D/2\rfloor$ and $b=\lceil D/2\rceil$ this becomes

$$
N_D:=1+\left\lfloor\frac{(D+1)^2}{4}\right\rfloor.
\tag{5.5}
$$

For illustration:

| Forced diameter $D$ | Balanced branches | Order $N_D$ |
|---:|---|---:|
| 2 | $L_1\vee L_1$ | 3 |
| 3 | $L_1\vee L_2$ | 5 |
| 4 | $L_2\vee L_2$ | 7 |
| 5 | $L_2\vee L_3$ | 10 |
| 6 | $L_3\vee L_3$ | 13 |
| 7 | $L_3\vee L_4$ | 17 |

Here $L_2=C_4$. Thus a square with a pendant leaf at the root already forces distance three, and two squares meeting at one vertex force distance four. These statements follow from the full representation theorem, rather than from one displayed realization.

For the refined tradeoff with prescribed $m\ge D\ge2$, add $m-D$ pendant leaves at the common root, each using a fresh coordinate. The root degree becomes $m$. Every new leaf is at distance at most

$$
1+\max(a,b)\le D
$$

from the old family, and two new leaves are at distance two. The diameter remains $D$, while the order becomes

$$
N_D+(m-D)
=
1+m+\left\lfloor\frac{(D-1)^2}{4}\right\rfloor.
$$

This proves (1.8). It also gives exact minimal root-radius order
$1+m+\binom R2$ for $1\le R\le m$, by taking $L_R$ and adding $m-R$ fresh root leaves.

### 5.3 Every prescribed order

For $n\ge2$, let $D$ be the greatest integer for which $N_D\le n$. The balanced construction has $N_D$ vertices. Add $n-N_D$ fresh root leaves.

For $D\ge2$, the preceding distance calculation shows that its diameter is still $D$. If $D=1$, the only order in question is $n=2$, where $K_2$ suffices. The graph stays in $\mathcal R$. Since $D=\lceil2\sqrt n\rceil-2$, the upper bound (4.2) is attained for every $n\ge2$, proving (1.7).

This provides the general connected-JIS **lower** bound

$$
\max_{\substack{|V(G)|=n\\G\ \mathrm{connected\ JIS}}}D_J(G)
\ge\lceil2\sqrt n\rceil-2.
\tag{5.6}
$$

It improves the leading constant supplied by a single $L_d$ from $\sqrt2$ to $2$. That improvement alone is a reuse of the baseline witness; the class-wide sharp upper bound is what explains its optimality under (R).

## 6. A graph-input recognition and certificate procedure

The condition and representation can be handled without a pre-existing Johnson representation. Coordinate recovery from edge labels by root-path parity is classical: Havel and Morávek's Proposition 1 constructs cube vertex labels from edge valuations using XOR along a root path, with cycle parity and injectivity as the consistency conditions. Their Examples 1–3 also use distinct labels on a root star and propagation across four-cycles. The procedure below applies that established recovery to the labels forced by the Johnson argument in Section 2, and adds the nonedge test needed for an induced representation. [Havel–Morávek 1972, printed pp. 339–342](https://dml.cz/bitstream/handle/10338.dmlcz/101102/CzechMathJ_22-1972-2_15.pdf?sequence=2).

1. Check that the graph is connected and triangle-free.
2. List induced four-cycles and use a disjoint-set union structure to identify their opposite edges.
3. For a proposed root, check that its incident edges meet every resulting class. For a JIS graph, they must meet each class exactly once by Section 2.
4. If coverage holds but two root edges lie in the same class, the square chains and the independent root neighbors certify nonrepresentability.
5. Otherwise assign one bit to each class. Starting with the zero word at the root, traverse a spanning tree and toggle the edge's bit. Check the same parity rule on all remaining edges.
6. Check that all resulting words are distinct and that two words differ in one bit exactly when their input vertices are adjacent.
7. If these checks pass, replace each coordinate $i$ by the symbol pair $\{2i,2i+1\}$ and choose the indicated symbol. This gives an explicit $J(2m,m)$ representation. Section 2 proves that all representations have precisely its distances.

If parity, injectivity, or inducedness fails under the coverage and one-edge-per-class conditions, a Johnson representation is impossible: any such representation would be forced to have exactly these words. If coverage fails, the output is merely “outside the condition at this root.” In particular, it is not a negative JIS decision.

One may test all vertices as roots. There are $O(n^4)$ quadruples to examine. After the one-root-edge-per-class check passes, $m\le n-1$, so all bit strings have at most $n-1$ entries. Counting ordinary operations on these explicit strings, a conservative $O(n^5)$ bound covers square enumeration, equivalence classes, all proposed roots, and all pair checks. The included checker uses common-neighbor pairs to enumerate the squares. No claim of an optimized recognition complexity is required.

This procedure is stronger than checking a displayed cube family: on accepted graph inputs it certifies representability, the full distance matrix for **every** representation, and all three minimum host parameters. Its scope is still restricted by (R).

## 7. Exact finite verification and boundaries

The accompanying files are:

- `general_diameter_checks.py`: standard-library graph-input checker, explicit witness constructors, and exact finite tests.
- `general_diameter_checks.json`: deterministic output with counts and literal small graph/word/set certificates.

The completed run checked all $32\,768$ labelled subsets of $Q_4$ containing the zero vertex. Of these, $20\,769$ induce connected graphs; $689$ satisfy the root condition and pass the forced representation test at zero. All $38\,630$ unordered vertex pairs across those accepted families were checked using actual integer sets. The test also recomputed all strongly shattered subsets for this dimension, verified Lemma 3.1, and checked (1.5) and (1.6).

Separate tests checked:

- $L_d$ for every $1\le d\le16$, including their orders, classes, exact diameters, and actual set distances;
- an explicit extremizer for **every** order $2\le n\le100$;
- boundary inputs $P_4$, $C_6$, $K_{2,3}$, and $K_3$.

The path $P_4$ at a middle root and the cycle $C_6$ fall outside the root coverage condition. The triangle $K_3$ falls outside the triangle-free hypothesis and is not declared non-JIS. For $K_{2,3}$, square propagation puts more than one root edge into one class, yielding the obstruction in step 4.

A nonisometric example illustrates the scope of the theorem. Take the induced graph

$$
G=Q_4-\{\{1,2\},\{1,2,3,4\}\}
$$

rooted at the empty set. Its fourteen vertices have exactly four square classes, all represented at the root. The vertices $\{1,2,3\}$ and $\{1,2,4\}$ have Hamming distance two. Both possible length-two intermediates have been deleted, whereas

$$
123,\ 13,\ 1,\ 14,\ 124
$$

is a path of length four. Their graph distance is therefore four, while their distance in **every** Johnson representation is two. In particular, this graph is not a partial cube in any isometric cube embedding: such an embedding would itself induce a Johnson representation preserving graph distance, contrary to Theorem 1.1. Hence the present class is not contained in the class of partial cubes. The example separates the theorem from a statement only about isometric cube or daisy-cube representations; it does not say that all partial cubes satisfy (R). The graph-input and distance certificates are stored in the JSON file.

These tests are finite consistency checks. They are not an enumeration of all JIS graphs of a given order, and do not establish a theorem about graphs outside (R). The proofs in Sections 2–5 establish the theorem.

## 8. Primary-source comparison and the remaining general problem

Naimi and Shaw's original paper explicitly distinguishes the pointwise convention, gives the six-vertex triangle-chain example with forced endpoint distance three, and proves a finite-host normalization for arbitrary connected JIS graphs. The proof of their Theorem 10 already gives active host at most $2n-2$ after deleting a common intersection. None of these is claimed as new here. Their Cartesian product construction is also prior; Appendix O, Section 3, proves the stronger all-representation product splitting and additive distances. [Naimi–Shaw, Sections 3–4, printed pp. 33–35](https://msp.org/involve/2012/5-1/involve-v5-n1-p04-p.pdf).

The square lemma and the family $L_d$ are proved in Appendix O, Sections 2 and 4. The present derivation makes their graph-defined coverage condition explicit, proves all-representation normalization throughout that class, and uses Lemma 3.1 to turn root-to-vertex information into coordinate squares. The resulting numerical bound then uses the old reverse Sauer inequality.

For the set-system step, Bollobás–Radcliffe, Section 1, states the strong-trace bound and attributes it to the 1989 paper. The comparison used an indexed rendering of the primary text; a directly retrieved PDF was not available. The proof needed here is reproduced in Section 4, so the mathematical result does not depend on an inaccessible passage. The bibliographic details are:

- B. Bollobás, I. Leader, and A. J. Radcliffe, *Reverse Kleitman Inequalities*, Proceedings of the London Mathematical Society (3) **58** (1989), 153–168. [DOI](https://doi.org/10.1112/plms/s3-58.1.153).
- B. Bollobás and A. J. Radcliffe, *Defect Sauer results*, Journal of Combinatorial Theory, Series A **72** (1995), 189–208. [DOI](https://doi.org/10.1016/0097-3165(95)90060-8); [author manuscript, Section 1](https://www.math.unl.edu/~aradcliffe1/Papers/sauer.pdf#page=3).

The cubical algorithmic predecessor is I. Havel and J. Morávek, *B-valuations of graphs*, Czechoslovak Mathematical Journal **22** (1972), 338–351, [DOI](https://doi.org/10.21136/CMJ.1972.101102). Thus the XOR/parity reconstruction itself is not a new algorithmic principle; the restricted Johnson recognition and optimization conclusion depends on the additional all-representation theorem.

The comparison with induced Hamming representations and cubical edge relations is limited to the primary sources discussed here and in the introduction; no comprehensive priority claim for the exact graph-class theorem is made. This note does not rename the general strong-shattering method, claim a new Sauer inequality, or conflate arbitrary induced cube subgraphs with this root-covered subclass.

For unrestricted connected JIS graphs, the presently justified bounds from this route are only

$$
\lceil2\sqrt n\rceil-2
\le
\max_{|V(G)|=n}D_J(G)
\le n-1.
\tag{8.1}
$$

The upper bound is inherited from the classical normalization, and also follows from graph distance along paths. The lower bound follows from Section 5. A bound $O(\sqrt n)$ for all connected JIS graphs has **not** been proved or disproved here.

The exact obstruction to extending the argument is visible in Section 2: a square class need not meet the root, different nonincident classes can reuse symbols, and then a common graph-determined cube-coordinate family need not exist. In particular, the strong-shattering count in Sections 3–4 cannot be applied to arbitrary Johnson symbols as if they were disjoint coordinate pairs. The earlier tree theorem already exploits precisely this kind of global reuse to obtain much smaller diameters than a rigid cube presentation might suggest.

Thus this route yields a sharp, decidable class of cyclic distance-rigid graphs and a stronger general lower bound. The unrestricted representation-compression problem remains open here. 



# Tree, scale and structural results

# Part E. The sharp extremal simultaneous diameter

## The extremal simultaneous Johnson diameter of finite trees

### 1. Definitions and main result

An induced Johnson representation of a finite graph $G$ assigns distinct sets $S_v\subseteq U$ of one common cardinality $k$ to its vertices, with

$$
uv\in E(G)\quad\Longleftrightarrow\quad |S_u\setminus S_v|=1.
$$

The ground set $U$ and the common cardinality $k$ are both allowed to vary. Write

$$
d_S(u,v)=|S_u\setminus S_v|=\tfrac12|S_u\mathbin\triangle S_v|,
\qquad
D_J(T)=\min_S\max_{u,v\in V(T)}d_S(u,v).
\tag{1.1}
$$

Every finite tree has such a representation by Lemma 2.1 below. The displayed minimum exists: its possible values form a nonempty set of nonnegative integers. Define

$$
A(n)=\max\{D_J(T):T\text{ is a tree on }n\text{ vertices}\}.
\tag{1.2}
$$

The maximum is over finitely many tree isomorphism types.

**Theorem 1.1 (sharp first-order extremal growth).** As $n\to\infty$,

$$
\boxed{\displaystyle
A(n)=(2+o(1))\frac{\log n}{\log\log n}.}
\tag{1.3}
$$

All logarithms in asymptotic and explicit numerical expressions are natural. The following finite statements imply the theorem.

1. If a tree $T$ is rooted and has $\ell$ rooted leaves, then, for every integer $b\ge2$,

   $$
   D_J(T)\le b+2\lfloor\log_b\ell\rfloor.
   \tag{1.4}
   $$

   The representation proving this bound can be chosen with ground-set size at most $2|V(T)|-2$ when $T$ has at least two vertices.

2. For each integer $h\ge1$, let $W_h$ consist of two complete rooted $4h$-ary trees of height $h$, with their roots joined by one edge. Then

   $$
   |V(W_h)|=N_h=2\sum_{i=0}^{h}(4h)^i
   \quad\text{and}\quad
   \max_{u,v}d_S(u,v)=2h+1
   \tag{1.5}
   $$

   for **every** induced Johnson representation $S$ of $W_h$. In particular,

   $$
   D_J(W_h)=\operatorname{diam}(W_h)=2h+1.
   \tag{1.6}
   $$

3. For each $n\ge3$, put

   $$
   h_n=\left\lfloor
   \frac{\log n-\log3}{\log(4\log n)}
   \right\rfloor.
   \tag{1.7}
   $$

   Then $h_n\ge0$, and an explicit pair of finite bounds is

   $$
   \boxed{\displaystyle
   \max\{2,2h_n+1\}\le A(n)\le
   \min\left\{n-1,\ \min_{b\in\mathbb Z,\ b\ge2}
       \bigl(b+2\lfloor\log_b n\rfloor\bigr)\right\}.}
   \tag{1.8}
   $$

The first-order coefficient $2$ in (1.3) is determined. No assertion about a sharp second-order term, the exact value of $A(n)$, or the exact optimizing tree for each $n$ is made.

### 2. A proper edge coloring gives exact path-color distances

The following component-coordinate construction specializes the classical Hamming edge-label method to trees. It is included to make the new upper bound and the pointwise benchmark self-contained; it is not claimed as a new embedding method.

**Lemma 2.1 (component coordinates).** Let $T$ be a finite tree, and let $c:E(T)\to C$ be a proper edge coloring. Take $C$ to consist only of colors that actually occur. There is an induced Johnson representation with

$$
d_S(u,v)=|\{c(e):e\text{ lies on the }u\text{--}v\text{ path}\}|.
\tag{2.1}
$$

If $p=|C|$, its common cardinality is $p$, and its ground-set size is

$$
|U|=(|V(T)|-1)+p\le2|V(T)|-2
\tag{2.2}
$$

when $T$ has at least two vertices.

**Proof.** For each color $a\in C$, delete all edges of color $a$, and let $K_a(v)$ be the connected component containing $v$ in the resulting forest. Define

$$
U=\{(a,K):a\in C,\ K\text{ is a component of }T-c^{-1}(a)\},
\qquad
S_v=\{(a,K_a(v)):a\in C\}.
$$

The color tag makes the alphabets for different coordinates disjoint, so every $S_v$ has exactly $p$ elements. Because a tree has a unique path between two vertices,

$$
K_a(u)\ne K_a(v)
\quad\Longleftrightarrow\quad
\text{the }u\text{--}v\text{ path contains an edge of color }a.
$$

Thus exactly one symbol is lost for each distinct color on the path, proving (2.1). A one-edge path has one color. A path of length at least two contains two consecutive edges, whose colors differ by properness, and hence gives distance at least two. The map is therefore injective and induced.

Deleting $m_a$ edges from a tree gives $m_a+1$ components. Consequently

$$
|U|=\sum_{a\in C}(m_a+1)=|E(T)|+p=|V(T)|-1+p.
$$

There are at most $|E(T)|$ used colors, which proves (2.2). For the one-vertex tree the empty ground set and its unique empty set suffice. ∎

**Corollary 2.2 (inherited pointwise benchmark and the joint factor).** For every finite tree,

$$
\delta_T(u,v):=\min_S d_S(u,v)=\min\{d_T(u,v),2\}.
\tag{2.3}
$$

For $n\ge3$, the simultaneous-to-pointwise factor satisfies

$$
\Lambda(T):=\min_S\max_{u\ne v}\frac{d_S(u,v)}{\delta_T(u,v)}
=\frac{D_J(T)}2.
\tag{2.4}
$$

**Proof.** An edge must have distance one, and distinct nonadjacent vertices must have integer distance at least two. To attain two for any selected nonadjacent pair, alternately color the edges on its unique path with two colors, and give every other edge a different fresh color. This is a proper coloring, and Lemma 2.1 gives distance exactly two for the selected pair. The formula on the diagonal and on edges is immediate.

A tree with at least three vertices has a nonedge. For each representation its maximum distance is at least two and is attained on a nonedge; edge ratios equal one and nonedge ratios equal half their Johnson distance. This proves (2.4) for each representation and then after taking the minimum. ∎

The formula (2.3) is already inherited from earlier tree constructions in the baseline paper. It is restated here only to identify the precise minimax quantity in the new extremal result.

### 3. The upper bound from a branching rank

Fix an integer $b\ge2$, and root $T$ arbitrarily. Define an integer rank $r(v)\ge0$ from the leaves upwards. A leaf has rank zero. For a nonleaf $v$, put

$$
m(v)=\max\{r(w):w\text{ is a child of }v\}.
$$

If at least $b$ children have rank $m(v)$, put $r(v)=m(v)+1$; otherwise put $r(v)=m(v)$. This is a threshold-$b$ Strahler-type recursion. Register and Strahler decompositions are established methods; the exact recurrence and all properties needed here are proved explicitly. Let $R=r(\text{root})$.

**Lemma 3.1.** The following properties hold.

1. The rank of a parent is at least the rank of each child.
2. If $\ell(v)$ is the number of rooted leaves descended from $v$, including $v$ itself when it is a leaf, then $\ell(v)\ge b^{r(v)}$. Hence $R\le\lfloor\log_b\ell\rfloor$.
3. The forest consisting of edges whose endpoints have the same rank has maximum degree at most $b$.
4. Every path in $T$ contains at most $2R$ edges whose endpoint ranks differ.

**Proof.** The first assertion is immediate. For the second, use induction upwards from the leaves. If no increment occurs at $v$, one maximum-rank child already has at least $b^{r(v)}$ leaves. If an increment occurs, choose $b$ children of rank $r(v)-1$. Their descendant leaf sets are disjoint and each has at least $b^{r(v)-1}$ elements.

For the third assertion, a vertex has at most $b-1$ children with its own rank: if there were $b$, the recursion would have increased its rank above theirs. It has at most one parent, so its degree in the same-rank forest is at most $b$.

For the fourth, let $w$ be the least common ancestor of the path endpoints $u,v$. On each of the two downward paths from $w$, the ranks never increase. Every edge on which they change consumes at least one unit of integer rank. The total number of such edges is at most

$$
\bigl(r(w)-r(u)\bigr)+\bigl(r(w)-r(v)\bigr)\le2R.
$$

This argument also covers an endpoint equal to $w$. ∎

**Proof of (1.4).** Properly edge-color the same-rank forest with one common palette of $b$ colors. Such a coloring exists directly by rooting each component and successively giving its child edges distinct colors different from its parent-edge color; there are at most $b-1$ child edges at a nonroot, and at most $b$ edges at a root. Give every other edge of $T$ its own fresh color, outside this palette. The resulting edge coloring of $T$ is proper.

On any path, colors of same-rank edges contribute at most $b$ distinct colors. All other colors on the path contribute at most $2R$, by Lemma 3.1. Lemma 2.1 therefore gives

$$
\max_{u,v}d_S(u,v)\le b+2R
\le b+2\lfloor\log_b\ell\rfloor.
$$

Its ground-set bound is exactly (2.2). Unused colors in the palette are discarded before applying that lemma. ∎

For completeness, a proper edge coloring of a tree with $\Delta(T)$ colors also gives $D_J(T)\le\Delta(T)$, and the triangle inequality along tree paths gives $D_J(T)\le\operatorname{diam}(T)\le n-1$. The latter bound together with $\ell\le n$ proves the upper half of (1.8).

The colored tree is a compact description of the representation. Explicitly listing every set may require $n p=O(n^2)$ symbol entries; the linear ground-set bound does not assert a linear-size list of all represented sets.

### 4. A local growth constraint in every representation

**Lemma 4.1 (at most twice the current distance can fail to increase).** Let $S$ be an induced Johnson representation of a triangle-free graph. Fix a represented set $R$, and let $V$ be another represented set with

$$
j=|V\setminus R|=|R\setminus V|.
$$

Among the graph neighbors of $V$, at most $2j$ have Johnson distance at most $j$ from $R$. In particular, if the degree of $V$ exceeds $2j$, it has a neighbor at distance exactly $j+1$ from $R$.

**Proof.** Every neighbor is uniquely of the form

$$
V-a+b,\qquad a\in V,\quad b\notin V.
$$

The removed symbols $a$ associated with different neighbors are pairwise distinct. Otherwise two distinct neighbor images would differ only in their added symbols and would be adjacent, creating a triangle. The same argument shows that the added symbols $b$ are pairwise distinct.

The distance to $R$ after this replacement is

$$
j-\mathbf1_{a\notin R}+\mathbf1_{b\notin R}.
\tag{4.1}
$$

It fails to increase only if either $a\in V\setminus R$ or $b\in R\setminus V$. There are $j$ available symbols of the first kind and $j$ of the second kind. Distinctness of removals and additions bounds the number of such neighbors by $2j$. All remaining neighbors have distance $j+1$, as (4.1) shows. ∎

The bound is a statement about **every** representation. It does not assume minimum rank, minimum ground-set size, a component-coordinate representation, or a globally fixed coloring of symbols.

### 5. Double-root witnesses force the whole graph diameter

Fix $h\ge1$, put $b=4h$, and form $W_h$ as in Theorem 1.1. Call its left and right roots $a_0,b_0$, respectively. Every nonleaf has degree $b+1=4h+1$, including these two roots because of the joining edge. Every vertex on either side is at side-depth at most $h$, so

$$
\operatorname{diam}(W_h)=2h+1.
$$

Let $S$ be any induced Johnson representation of $W_h$.

#### First stage: from the right root to a left leaf

Fix $S_{b_0}$ as the reference set. Start at $a_0$, whose Johnson distance from $b_0$ is one. We inductively find left-side vertices $a_0,a_1,\ldots,a_h=x$, where $a_i$ has side-depth $i$, such that

$$
d_S(b_0,a_i)=i+1.
\tag{5.1}
$$

Suppose $i< h$. The current vertex is not a leaf, and its current distance $j=i+1\le h$ satisfies

$$
\deg(a_i)=4h+1>2j.
$$

Lemma 4.1 gives a neighbor at distance $j+1$ from $b_0$. The neighbor in the direction of $b_0$ has distance $j-1$: this is $b_0$ itself when $i=0$, and it is $a_{i-1}$ when $i>0$. The increasing neighbor is therefore a left child, which we choose as $a_{i+1}$. This completes the induction and yields a left leaf $x$ with

$$
d_S(x,b_0)=h+1=d_{W_h}(x,b_0).
\tag{5.2}
$$

In particular $d_S(x,a_0)=h$. Indeed, the triangle inequality applied to the central edge gives $d_S(x,a_0)\ge h$, and the length-$h$ tree path gives the reverse inequality.

#### Second stage: from the left leaf to a right leaf

Now fix $S_x$ as the reference set, and start at $b_0$, whose distance is $h+1$. We inductively find right-side vertices $b_0,b_1,\ldots,b_h=y$ of side-depth $i$, with

$$
d_S(x,b_i)=h+1+i.
\tag{5.3}
$$

At step $i< h$, the current distance $j=h+1+i\le2h$ satisfies

$$
\deg(b_i)=4h+1>2j.
$$

By Lemma 4.1 there is a neighbor at distance $j+1$. The neighbor towards $x$ has distance $j-1$: it is $a_0$ at $i=0$, by the conclusion after (5.2), and $b_{i-1}$ at later steps, by induction. Thus an increasing neighbor must be a right child. At the end,

$$
d_S(x,y)=2h+1.
\tag{5.4}
$$

Every represented distance is at most the length of the connecting tree path, by the triangle inequality along represented edges. No pair in $W_h$ can therefore have Johnson distance greater than $2h+1$. Equation (5.4) proves (1.5) and (1.6) for the arbitrary representation $S$. ∎

The pair $(x,y)$ selected by the argument may depend on $S$. The theorem asserts

$$
\forall S\ \exists x,y:\ d_S(x,y)=2h+1,
$$

not that one fixed pair has this distance in every representation. In fact, Corollary 2.2 gives minimum distance two for every fixed nonadjacent pair in this same tree.

### 6. Arbitrary orders and the matching asymptotic constant

First, $A(n)$ is nondecreasing. Given an $n$-vertex tree $T$, add a pendant leaf to obtain $T'$. Restricting any induced Johnson representation of $T'$ to $T$ gives a representation of $T$; hence $D_J(T')\ge D_J(T)$. Repeated leaf extensions allow a witness to be enlarged to any greater prescribed order.

For $h\ge1$, the witness order satisfies

$$
N_h=2(4h)^h\sum_{j=0}^h(4h)^{-j}
\le\frac83(4h)^h
<3(4h)^h.
\tag{6.1}
$$

Let $n\ge3$, $L=\log n$, and take $h_n$ from (1.7). Since $L\ge\log3$ and $\log(4L)>1$, we have $h_n\ge0$ and $h_n\le L$. If $h_n\ge1$, then

$$
N_{h_n}<3(4h_n)^{h_n}
\le3(4L)^{h_n}\le e^L=n.
$$

Enlarging $W_{h_n}$ by leaves therefore proves $A(n)\ge2h_n+1$. Independently every $n\ge3$ admits a tree with a nonedge, so $A(n)\ge2$. If $h_n=0$, this latter fact supplies the lower bound in (1.8). Thus (1.8) holds in all cases.

For the lower asymptotic, (1.7) gives

$$
h_n=\frac{L-\log3}{\log L+\log4}+O(1)
=(1+o(1))\frac{L}{\log L}.
$$

Consequently

$$
A(n)\ge(2-o(1))\frac{\log n}{\log\log n}.
\tag{6.2}
$$

For the upper asymptotic, for all sufficiently large $n$ choose

$$
b_n=\left\lfloor\frac{L}{(\log L)^2}\right\rfloor\ge2.
$$

Then

$$
b_n=o\!\left(\frac{L}{\log L}\right),
\qquad
\log b_n=\log L-2\log\log L+o(1)
=(1+o(1))\log L.
$$

Using (1.4) and $\ell\le n$ gives, uniformly over all $n$-vertex trees,

$$
D_J(T)\le b_n+2\frac{L}{\log b_n}
=(2+o(1))\frac{L}{\log L}.
\tag{6.3}
$$

The matching bounds (6.2)–(6.3) prove Theorem 1.1.

**Corollary 6.1 (sharp worst simultaneous factor on trees).** For $n\to\infty$,

$$
\boxed{\displaystyle
\max_{|V(T)|=n}\Lambda(T)
=(1+o(1))\frac{\log n}{\log\log n}.}
\tag{6.4}
$$

This follows from (2.4). Meanwhile, for every tree with at least three vertices,

$$
\max_{u,v}\min_S d_S(u,v)=2.
\tag{6.5}
$$

Thus the result concerns the order of the maximum and minimum. It does not assert unboundedness of the pointwise JIS diameter convention used by Naimi and Shaw.

### 7. Scope and attribution

The old pointwise formula, proper-color component-coordinate embedding, and elementary Strahler recursion are explicitly separated from the result of this part. The theorem is the matching extremal law (1.3), obtained by combining a small path-color budget for every tree with a representation-independent distance-growth constraint and the double-root witnesses. The result applies to arbitrary rank and host, not just a restricted family of representations.

The linear host bound in the upper construction is additional constructive information. It does not say that its rank or host is individually optimal, and it does not characterize optimal representations of arbitrary trees. The witnesses have exact diameter in every representation; the upper theorem supplies at least one suitable representation for each tree. These quantifiers are deliberately different.

# Integer-scale representations

# Part I. Complete integer-scale spectrum of finite trees

## The integer Johnson-scale spectrum of every finite tree

This section combines the exact infinite-family scale criteria and the two
exceptional cut certificates with the classical real-cut classification. It
does not claim a new classification of real cut embeddability.

For a finite tree $T$, write

$$
\mathcal Q_J(T)=\{q\in\mathbb Z_{>0}:\exists (S_v)_{v\in V(T)},\quad
 |S_v|=k,\quad |S_u\setminus S_v|=q\min\{d_T(u,v),2\}\}.
$$

The host and the common cardinality $k$ are arbitrary finite parameters.
For positive integers $h,q$, write $\mathrm{PH}(h,4q)$ when there is an
$h\times4q$ sign matrix $H$ satisfying $HH^{\mathsf T}=4qI_h$.
This notation **includes the row that can be normalized to all ones**.

Let $S(a,b,c)$, with $1\le a\le b\le c$, denote the tree consisting of
three paths of edge lengths $a,b,c$ sharing just one endpoint. Let $D_t$
have two vertices of degree three at distance $t\ge1$, each with two pendant
leaves; its order is $t+5$. In particular, $D_1$ is the double-star with
two leaves at each center, and $D_2$ subdivides its central edge once.

**Theorem AT1 (complete integer-scale classification for trees).** For every
finite nonempty tree $T$, its complete positive-integer scale spectrum is
given by the following mutually exclusive rows.

| Tree $T$ | Exact spectrum $\mathcal Q_J(T)$ |
| --- | --- |
| A path, or a star | $\mathbb Z_{>0}$ |
| $S(1,1,L)$, $L\ge2$ | $\{q\ge1:\mathrm{PH}(\lfloor L/2\rfloor+3,4q)\}$ |
| $D_t$, $t\ge1$ | $\{q\ge1:\mathrm{PH}(\lceil t/2\rceil+3,4q)\}$ |
| $S(1,2,2),S(1,2,3),S(1,3,3),S(2,2,2)$ | $\mathbb Z_{>0}$ |
| $S(1,2,4),S(1,2,5)$ | $2\mathbb Z_{>0}$ |
| Every other tree | $\varnothing$ |

The first row includes the singleton. A tree that is both a path and a star
occurs only in that first row; this does not change its spectrum. The
classification does not evaluate partial-Hadamard existence by a nonexistent
unconditional formula. It gives an exact equivalence at each specified integer
scale, together with unconditional lower bounds and constructive upper bounds.

**Proof.** If $q\in\mathcal Q_J(T)$, the binary incidence vectors of the
sets give a Hamming realization of $2q\min\{d_T,2\}$. Dividing all coordinate
weights by $2q$ gives a real nonnegative cut decomposition of
$\min\{d_T,2\}$. Thus the classical bipartite truncated-distance theorem of
Assouad--Delorme, as stated and proved in Deza--Laurent [DL1997, Theorem
17.1.13, printed pp.258--261], applies. It says that a connected bipartite graph
with such a decomposition is a star or an induced subgraph of an even cycle,
an affine $D$ diagram, or one of the three affine diagrams

$$
\widetilde E_6=S(2,2,2),\qquad
\widetilde E_7=S(1,3,3),\qquad
\widetilde E_8=S(1,2,5).
$$

For completeness, specializing this already known structural list to trees
has the following elementary effect. A connected induced subtree of an even
cycle is a path. An affine $D$ diagram with two distinct branch vertices is
some $D_t$. A connected induced subtree retaining both original branch vertices as
degree-three vertices must
retain the path between them and both leaves at each end, so is that whole
$D_t$. A connected induced subtree retaining exactly one original branch vertex as
a degree-three vertex has
two arms of length one and one arbitrary positive arm, so is $S(1,1,L)$.
Without a branch vertex it is a path. The degenerate affine $D_4$ diagram
is a four-leaf star and is covered by the star row.

In an induced subtree of each affine $E$ tripod that retains the original branch
vertex with degree three, the arms are independently shortened. After sorting the three lengths,
all resulting branch types are either $S(1,1,L)$, or exactly

$$
S(1,2,2),\ S(1,2,3),\ S(1,3,3),\ S(2,2,2),\
S(1,2,4),\ S(1,2,5).
$$

This proves that no other tree can have a Johnson feasible scale. This use of
the affine-Dynkin structural theorem is inherited, not a new necessity proof
for real cut embeddability.

Paths and stars have the unit-scale representations given in the retained
unit-scale theory. Replacing each symbol by $q$ distinct copies multiplies
every Johnson distance by $q$ while preserving equal cardinalities. The same
argument applies to the four explicitly listed unit-compatible exceptional
tripods. Theorem IS1 gives the exact criterion for $D_t$, and Theorem IS4
gives the exact criterion for $S(1,1,L)$. The exceptional cut classification
and orientation-balance proof in the small-$E$ section give precisely the
positive even integers for $S(1,2,4)$ and $S(1,2,5)$, with explicit
constructions for every even $q$. All rows therefore have both necessity
and sufficiency. $\square$

### Consequences and the scope of the reduction

The theorem separates three effects. Some trees fail already over the real cut
cone and therefore fail at every integer scale. The two exceptional tripods
are real-cut realizable but common-weight orientation forces an even scale.
The unbounded single- and double-branch families impose an exact finite
orthogonality requirement whose size grows with the tree.

When the scale spectrum is nonempty, write $q_J(T)=\min\mathcal Q_J(T)$. For $D_t$, the lower and constructive upper bounds are

$$
\left\lceil\frac{t+6}{8}\right\rceil
\le q_J(D_t)
\le 2^{\lceil\log_2(\lceil t/2\rceil+3)\rceil-2}
<2\left\lceil\frac{t+6}{8}\right\rceil.
$$

At $t=8q-7$ and $t=8q-6$, feasibility at scale $q$ is exactly the
existence of a square Hadamard matrix of order $4q$. The single-branch family
has the same spectrum as $D_{L-1}$ for $L\ge2$. These are exact reductions
to classical matrix-existence questions, not proofs that every admissible
Hadamard order is attainable.

The scale sets need not be upward closed: for example, the two exceptional
tripods allow scale two and exclude scale three. All scale sets are closed
under addition, since disjoint concatenation of two common-weight realizations
adds their distances. These assertions concern integer Johnson scales of the
prescribed truncated metric. For $q>1$, edges have ambient Johnson distance
$q$, so the representations are not induced embeddings into the usual
unit-adjacency Johnson graph. They extend the metric problem studied in the
unit-scale part; they do not change its definition of an induced representation.

The exact odd-$D$ resource theorem also explains why equality of scale
spectra does not imply equality of resource costs. The trees $D_{2m+1}$
and $D_{2m+2}$ have identical scale spectra. At a feasible scale $q$, their
minimum ranks are respectively $3q$ and $4q$. For the odd tree, attaining
rank $3q$ requires at least $(m+6)q$ ground symbols, with equality achieved
by the displayed construction; the even tree has an unavoidable active host
of $8q$ symbols and rank $4q$. At the Hadamard boundary, the odd tree can
therefore require $4q^2+2q$ symbols at minimum rank while admitting $8q$
symbols at rank $4q$. This comparison is conditional only on the explicitly
stated matrix existence at that $q$; Sylvester orders give an unconditional
unbounded sequence of such examples.

### Classical attribution

Deza--Laurent already connects cocktail-party graph scales with equidistant
codes, designs and Hadamard matrices in Sections 7.4 and 23.3. Proposition
24.4.3 includes common-weight realizations through suspension, so the old
work is not described as wholly excluding weight constraints. Lemmas
17.1.15--16 already construct the affine $D$ truncated metrics using two
cocktail-party factors. The additional statements established here are the
exact converse for each prescribed constant-weight scale on $D_t$ and
$S(1,1,L)$, the precise forced row counts, the common-weight parity
obstruction for the two exceptional trees, and the stated resource rigidity
and tradeoff. Priority is claimed only relative to the sources actually
checked; the unavailable original 1982 reports are not silently treated as
having been excluded.

# Part II. Exact partial-Hadamard reduction for the infinite families

## Integer Johnson scales of the two-branch trees: an exact partial-Hadamard criterion

### 1. Definition and main statement

For $t\ge1$, let $D_t$ have path vertices $c_0,\ldots,c_t$, with two leaves $a,a'$ adjacent to $c_0$ and two leaves $b,b'$ adjacent to $c_t$. Thus $D_t$ has $t+5$ vertices. The notation is local to this note: $D_1$ is the old double-star $D_{2,2}$, and $D_2$ is its central-edge subdivision.

An integer $q\ge1$ is **Johnson feasible** for a graph $G$ if finite equal-cardinality sets $S_v$ satisfy
$$
 |S_u\setminus S_v|=q\,d_G^*(u,v),\qquad
 d_G^*(u,v)=\min\{d_G(u,v),2\}.
$$
Write $\mathcal Q_J(G)$ for its feasible positive-integer scales and $q_J(G)$ for the minimum when the set is nonempty.

A partial Hadamard matrix with $h$ rows and $N$ columns is a matrix $H\in\{-1,1\}^{h\times N}$ with
$$
 HH^{\mathsf T}=NI_h.
$$
One row can always be normalized to the all-one row by column sign changes; all other rows are then balanced.

**Theorem IS1 (exact scale spectrum).** Put
$$
 h(t)=\lceil t/2\rceil+3.
$$
Then, for every $q\ge1$,
$$
 \boxed{q\in\mathcal Q_J(D_t)
 \quad\Longleftrightarrow\quad
 \text{there exists an }h(t)\times4q\text{ partial Hadamard matrix}.}\tag{IS1}
$$
Equivalently, there must be $h(t)-1=\lceil t/2\rceil+2$ balanced, pairwise orthogonal sign vectors of length $4q$.

Whenever the condition holds, there is a realization in $J(8q,4q)$. For even $t$, every realization has exactly $8q$ nonconstant binary coordinates and exactly $4q$ ones in each row after constant coordinates are deleted. Odd $t$ need not have these exact resource counts in every realization; the construction always supplies them.

The upper construction through cocktail-party factors has a classical predecessor in Assouad–Delorme and Deza–Laurent, Lemmas 17.1.15–16. The converse proved here is at each exact constant-weight integer scale, including the precise number of forced balanced orthogonal rows. Its relation to the classical framework is specified below.

### 2. Classical comparison and what does not suffice

Deza–Laurent, *Geometry of Cuts and Metrics*, printed pp.259–260, Lemmas 17.1.15–16, obtains truncated $\ell_1$ embeddings for generalized line graphs of bipartite graphs through the Cartesian product of two cocktail-party graphs. It explicitly applies this to the extended-Dynkin $D$ family. This proves real/rational cut embeddability and gives a construction route. It does not, by itself, show that every common-weight realization at a prescribed integer $q$ forces the partial-Hadamard object in (IS1).

The cocktail-party/Hadamard connection is also classical and must be attributed. The statement here is not that these matrices or the product construction are newly invented.

There is a stronger classical framework beyond that product construction:
Deza--Grishukhin--Laurent, *Hypermetrics in Geometry of Numbers* (LIENS-93-4,
1993), Proposition 3.7, pp.29--30, and Deza--Laurent, Proposition 14.1.10,
extend a given binary realization to the associated Delaunay completion at
the same scale and in the same cube. The affine-hull construction preserves
an equal-weight hyperplane, as follows directly from the proof. Consequently
the present arbitrary-realization converse is not claimed to introduce that
general extension principle. Its exact $D_t$ factors, forced matrix sizes,
and resource consequences are distinguished here from the older framework. The cited comparison does not establish global priority for the complete specific formulas.

A hypercube realization can always be made constant-weight by concatenating each binary vector with its bitwise complement. If the original Hamming distance is $s d^*$, the resulting Johnson distance is $s d^*$, not $s d^*/2$. Therefore this elementary operation supplies an upper bound at the original Hamming scale and may lose a factor two relative to a possible same-distance constant-weight orientation.

### 3. A cut-parity lemma for truncated tree metrics

Let binary rows $f_v$ realize Hamming distances
$$
 \|f_u-f_v\|_1=2q\,d_T^*(u,v)
$$
for a tree $T$. At this stage equal row weights are not required.

**Lemma IS2 (parity of every coordinate cut).** For a fixed binary coordinate, any two edges on which that coordinate changes have even distance in the line graph of $T$. Equivalently, on every simple path, all changed edge positions have the same parity.

**Proof.** Consider an even-length path $v_0,\ldots,v_{2r}$ and coefficients $\beta_i=(-1)^i$, whose sum is one. Since the induced graph on these vertices is precisely the path,
$$
 \sum_{i< j}\beta_i\beta_j d_T^*(v_i,v_j)
 =2\sum_{i< j}\beta_i\beta_j-\sum_{i=0}^{2r-1}\beta_i\beta_{i+1}
 =-2r+2r=0.\tag{2}
$$
For one binary coordinate, let $z=\sum_i\beta_i f_{v_i}$. Its cut contribution to the left-hand side is $z(1-z)$. This is nonpositive because $z$ is an integer. The Hamming realization and (2) show that the sum of these nonpositive contributions is zero. Each therefore vanishes, so every coordinate has $z\in\{0,1\}$ on every even-length path.

Suppose two successive coordinate changes along a path occur at edge positions of opposite parity. Take the subpath beginning immediately before the first and ending immediately after the second. Its length is even, and its coordinate bits are either $0,1,\ldots,1,0$, with an odd number of interior entries, or the complementary sequence. The alternating sum is respectively $-1$ or $2$, a contradiction. Thus successive changed positions have equal parity, hence all changed positions do. Applying this on the connecting path of any two changed edges proves the line-graph formulation. ∎

In particular the changed edges form a matching, but the parity statement is stronger than the matching condition.

### 4. Splitting every realization of $D_t$ into two coordinate blocks

Delete coordinates constant on all graph vertices. A remaining coordinate changes across at least one edge because $D_t$ is connected. Write $e_i=c_ic_{i+1}$, $0\le i< t$.

Lemma IS2 partitions every nonconstant coordinate into exactly one of two classes:

- $E$: it can change only on the even-indexed path edges;
- $O$: it can change only on the odd-indexed path edges.

The leaf edges assign to these classes as follows:

| Parity of $t$ | Left leaf edges | Right leaf edges |
|---|---|---|
| even | $O$ | $E$ |
| odd | $O$ | $O$ |

A coordinate may change on at most one leaf edge at each end. These assertions follow from line-graph distances: a left leaf edge has distance $i+1$ from $e_i$; a right leaf edge has distance $t-i$; and a left/right leaf-edge pair has distance $t+1$. Edges assigned to opposite classes always have odd distance, so one coordinate cannot occur in both. A nonconstant coordinate whose changes are only on leaf edges is assigned by the same table.

Writing each row in the two disjoint coordinate blocks gives a zigzag:
$$
 f_{c_{2j}}=(X_j,Y_j),\qquad
 f_{c_{2j+1}}=(X_{j+1},Y_j),\tag{3}
$$
for all indices that exist. The $X$-indices run from zero to $\lceil t/2\rceil$, and the $Y$-indices from zero to $\lfloor t/2\rfloor$.

The two left leaves are
$$
 (X_0,L),\qquad (X_0,L'),
$$
while the two right leaves are
$$
 (R,Y_m),(R',Y_m)\quad\text{if }t=2m,
$$
and
$$
 (X_{m+1},R),(X_{m+1},R')\quad\text{if }t=2m+1.
$$

**Lemma IS3 (equidistant component labels).** Distinct $X$-labels have Hamming distance $2q$, and distinct $Y$-labels also have Hamming distance $2q$.

**Proof.** Consecutive $X$-labels have distance $2q$ because the corresponding even-indexed path edge changes only $E$. Fix $i< j-1$. The vertices $c_{2i},c_{2i+1}$ share their $O$-label $Y_i$, and both are nonadjacent to $c_{2j-1}$, whose $E$-label is $X_j$. Both full distances are $4q$. Subtracting the identical $O$-distance gives
$$
 d_H(X_i,X_j)=d_H(X_{i+1},X_j).
$$
Iteration reduces to the consecutive case. All indicated vertices exist through the largest $X$-index.

For $Y$, consecutive distances come from odd-indexed edges. If $i< j-1$, use $c_{2i+1},c_{2i+2}$, which share $X_{i+1}$, and compare both to $c_{2j}$. Again both full distances are $4q$, giving
$$
 d_H(Y_i,Y_j)=d_H(Y_{i+1},Y_j).
$$
This reduces to the consecutive case. ∎

If the original rows have equal weight, the edge pairs in (3) also show that every $X_j$ has the same weight and every $Y_j$ has the same weight. The leaf rows show that leaf labels in a given block have the same weight as that block's interior labels. This is the point at which common-weight Johnson realizations are stronger than arbitrary Hamming realizations.

### 5. Forced partial Hadamard matrix: even path length

Let $t=2m$, $m\ge1$. Both blocks have $m+1$ interior labels.

In block $O$, the left leaves satisfy
$$
 d_H(L,L')=4q,\qquad
 d_H(L,Y_j)=d_H(L',Y_j)=2q\quad(0\le j\le m).\tag{4}
$$
For $j=0$, this is the left-center adjacency. For $j\ge1$, the full leaf–$c_{2j}$ distance is $4q$, and Lemma IS3 contributes $2q$ from $E$.

Equality in the Hamming triangle inequality in (4) forces every $Y_j$ to agree with $L,L'$ outside the coordinates on which the two leaves differ. Those differing coordinates number $4q$. Every label used in block $O$ is either an interior $Y_j$ or one of these two leaves, so all other $O$-coordinates are constant and were deleted. Thus block $O$ has exactly $4q$ coordinates, and $L,L'$ are complements.

All these labels have the same weight by the final paragraph of Section 4. Complementarity therefore forces weight $2q$. The $m+1$ vectors $Y_j$, together with one of $L,L'$, give $m+2$ balanced sign rows. Lemma IS3 and (4) make them pairwise orthogonal.

The same argument, with the right leaves, applies to block $E$: every $X_j$ lies between $R,R'$, the block has exactly $4q$ coordinates, and all its labels have weight $2q$. Consequently every realization, after deletion of constant coordinates, has $N=8q$, $k=4q$.

Adding an all-one sign row yields a partial Hadamard matrix with $m+3=h(2m)$ rows and $4q$ columns.

### 6. Forced partial Hadamard matrix: odd path length

Let $t=2m+1$, $m\ge0$. The $O$-block contains $m+1$ interior labels $Y_0,\ldots,Y_m$, both left leaf labels $L,L'$, and both right leaf labels $R,R'$.

The pairs $L,L'$ and $R,R'$ each have Hamming distance $4q$. Every $Y_j$ has distance $2q$ to all four leaf labels, by center adjacency at the relevant endpoint and the component-distance subtraction elsewhere. Every cross pair, with one left and one right leaf label, also has distance $2q$: its full graph distance is $4q$, and its $E$-labels $X_0,X_{m+1}$ have distance $2q$.

Using the pair $L,L'$, equality in the Hamming triangle inequality forces every other $O$-label to agree with it outside its $4q$-coordinate support. Thus $O$ has exactly $4q$ nonconstant coordinates, and both displayed leaf pairs are complementary pairs on this support.

All $O$-labels have the same weight by the constant-weight argument in Section 4, so their weight is $2q$. Choose one vector from each complementary leaf pair and all $m+1$ interior labels. They give $m+3$ balanced, pairwise orthogonal sign rows of length $4q$. Adding the all-one row gives $m+4=h(2m+1)$ rows, as required.

The $E$-block need not itself have $4q$ nonconstant coordinates in an arbitrary realization. Thus odd $t$ does not force a single active rank/host count analogous to the even case. Part III gives the exact residual-code criterion and the sharp rank and host consequences for odd $t$.

### 7. Explicit converse construction

Assume there are $r=h(t)-1$ balanced binary words
$$
 Z_1,\ldots,Z_r\in\{0,1\}^{4q},
$$
each of weight $2q$, with pairwise Hamming distances $2q$. They are obtained from the nonconstant rows of a normalized partial Hadamard matrix. Distinct $Z_i$'s are also at distance $2q$ from each other's complements; a word and its own complement have distance $4q$.

Take two disjoint copies of the $4q$-coordinate alphabet, called $E$ and $O$.

#### Even $t=2m$

Here $r=m+2$. In each block set the $m+1$ interior labels to $Z_1,\ldots,Z_{m+1}$. Use $Z_r,\overline Z_r$ for the left leaves in $O$ and for the right leaves in $E$. Assign the path rows by (3).

#### Odd $t=2m+1$

Here $r=m+3$. Use $Z_1,\ldots,Z_{m+2}$ as the $E$-labels $X_0,\ldots,X_{m+1}$. Use $Z_1,\ldots,Z_{m+1}$ as the interior $O$-labels $Y_0,\ldots,Y_m$. The left leaf pair in $O$ is $Z_{m+2},\overline Z_{m+2}$, and the right leaf pair is $Z_{m+3},\overline Z_{m+3}$. Again use (3).

Every full row has weight $4q$ in $8q$ coordinates. A graph edge changes exactly one component by Hamming distance $2q$. Two nonadjacent path vertices change both components, giving $4q$. A leaf pair at the same end changes one component by $4q$; all remaining nonedges change both by $2q$. Thus the Hamming distance is exactly $2q\,d^*$, and the common-weight Johnson distance is $q\,d^*$. Positive distances also prove injectivity. This proves the converse and completes Theorem IS1.

### 8. Exact consequences and limits

#### 8.1 A sharp capacity bound at every prescribed scale

The number of mutually orthogonal rows cannot exceed the number of columns, so
$$
 \lceil t/2\rceil+3\le4q.
$$
Equivalently,
$$
 \boxed{t\le8q-6},\qquad
 \boxed{q_J(D_t)\ge\left\lceil\frac{t+6}{8}\right\rceil}.\tag{5}
$$

This is a linear, rather than merely logarithmic, lower bound on the required integer scale along the classical infinite $D$-family.

#### 8.2 Boundary attainment is precisely Hadamard existence

At $t=8q-7$ or $t=8q-6$, the partial matrix in (IS1) is square. Hence
$$
 q\in\mathcal Q_J(D_{8q-7})
 \Longleftrightarrow
 q\in\mathcal Q_J(D_{8q-6})
 \Longleftrightarrow
 \text{a Hadamard matrix of order }4q\text{ exists}.\tag{6}
$$

Therefore one must not claim the simple lower bound in (5) is always attained without the corresponding matrix-existence statement. Doing so at every positive $q$ would assert Hadamard existence at every order divisible by four.

#### 8.3 Unconditional matching-order construction

Sylvester's classical construction gives a Hadamard matrix of every power-of-two order. Taking enough rows gives
$$
 \boxed{
 \left\lceil\frac{t+6}{8}\right\rceil
 \le q_J(D_t)
 \le 2^{\,\lceil\log_2(\lceil t/2\rceil+3)\rceil-2}.
 }\tag{7}
$$
The upper bound is strictly less than twice the integer lower bound. In particular $q_J(D_t)=\Theta(t)$, with explicit constructions and constants.

This is a transfer from a classical matrix construction; Sylvester matrices are not claimed new.

#### 8.4 Exact feasible-spectrum relations

For every $m\ge0$,
$$
 \mathcal Q_J(D_{2m+1})=\mathcal Q_J(D_{2m+2}),\tag{8}
$$
because the same partial-Hadamard row count occurs. The feasible sets are nested as $t$ increases. For a fixed $t$, they are closed under addition: concatenate two partial Hadamard matrices with the same number of normalized rows. In particular every positive integer multiple of a feasible $q$ is feasible.

No claim is made that every integer above the minimum is feasible; the exact criterion is (IS1).

#### 8.5 Relation to the unit-scale theorem

For $q=1$, inequality (5) gives $t\le2$. The order-four Hadamard matrix attains $t=1,2$. This recovers exactly the two compatible double-branch trees from the unit-scale classification, now as the first boundary of a general integer-scale theory.

### 9. Computational discovery and verification

The exploratory script scale_dt_milp.py first used the weaker matching-cut restriction. It enumerates matching cuts up to complement, includes integer multiplicities for both orientations, imposes all pairwise Hamming distances and all row-weight equalities, and minimizes positive integer $q$. For odd $t$, the null vector of $A+2I$ with zero coefficient sum filters some impossible cuts before optimization.

Observed solver outcomes, each with an integer-feasible realization independently checked against every required distance and weight:

- $t=1,2$: $q=1$.
- $3\le t\le10$: $q=2$.
- $11\le t\le13$: $q=3$.
- $t=14$: time limit, no primal result; no conclusion.

The outputs are in scale_dt_milp_results.json. These finite optimizer outcomes motivated the theorem; they are not the proof of (IS1), (5), or (7). A reported solver optimum is not used as a general mathematical impossibility certificate.

### 10. Sources and attribution

Classical inputs:

- Assouad–Delorme's bipartite truncated-distance characterization, as presented and attributed in Deza–Laurent, *Geometry of Cuts and Metrics*, Theorem 17.1.13, printed pp.258–261.
- Deza–Laurent Lemmas 17.1.15–16, printed pp.259–260, for the product of cocktail-party factors and its explicit $D$-family application.
- Deza–Laurent Sections 7.4 and 23.3 for cocktail-party metrics and Hadamard-related scale questions; the uses here are restricted to the stated metric and scale questions.
- The alternating-path inequality used in Lemma IS2 is an elementary hypermetric equality; it is derived here in full, not claimed as a new kind of hypermetric inequality.


### 11. Exact integer scales of the single-branch brooms $S(1,1,L)$

Let $T_L=S(1,1,L)$, with two short leaves $a,a'$ at the degree-three root $c_0$, and a long arm $c_0,c_1,\ldots,c_L$, where $L\ge1$.

**Theorem IS4.** For every positive integer $q$,
$$
 \boxed{q\in\mathcal Q_J(T_L)
 \quad\Longleftrightarrow\quad
 \text{there is a }(\lfloor L/2\rfloor+3)\times4q
 \text{ partial Hadamard matrix}.}\tag{9}
$$
In particular, for $L\ge2$,
$$
 \boxed{\mathcal Q_J(T_L)=\mathcal Q_J(D_{L-1}).}\tag{10}
$$

**Proof of necessity.** Apply the cut-parity Lemma IS2. The two short leaf edges are assigned to the $O$-block together with odd-indexed long-arm edges; the $E$-block contains even-indexed long-arm edges. All nonconstant coordinates belong to exactly one block, for the same line-graph parity reason as in Section 4.

The long-arm rows have the zigzag form (3). Lemma IS3 applies unchanged, giving pairwise distance $2q$ among all component labels. The $O$-block contains $\lfloor L/2\rfloor+1$ labels $Y_0,\ldots,Y_{\lfloor L/2\rfloor}$, as well as the two short leaf labels $L_0,L_0'$. The leaf labels have distance $4q$, while each $Y_j$ has distance $2q$ to both: at $j=0$ this is adjacency; for $j\ge1$ subtract the $E$-distance $2q$ from the full nonedge distance $4q$.

Hence every $Y_j$ is coordinatewise between the leaf labels, so after deleting constant coordinates the $O$-block has exactly $4q$ coordinates. Common weight of the full rows, applied along each even and odd path edge, makes all $X$-weights equal and all $Y$-weights equal. The two leaves share $X_0$ with the root, so their $O$-weights equal the $Y$-weight. Complementarity on the $4q$-coordinate support forces that common weight to be $2q$. Thus all $Y_j$'s plus one short leaf give $\lfloor L/2\rfloor+2$ balanced, pairwise orthogonal sign vectors. Add the all-one row to obtain (9).

For $L=1$, the $O$-block still contains $Y_0$ and the short leaf pair. The same argument gives two balanced orthogonal sign rows, so the necessary row count is three. No nonexisting long-arm edge is used.

**Proof of sufficiency.** If $L\ge2$, the row count in (9) equals
$$
 \lfloor L/2\rfloor+3=\lceil(L-1)/2\rceil+3=h(L-1).
$$
Theorem IS1 constructs $D_{L-1}$ at scale $q$. Delete one of its two far-end leaves; the remaining induced subtree is $S(1,1,L)$. Restriction preserves the required edge and nonedge distances.

If $L=1$, the graph is $K_{1,3}$. Its unit-scale representation from the tree note can be replicated $q$ times on disjoint alphabets, so every positive integer $q$ is feasible. A three-row partial Hadamard matrix of width $4q$ also exists for every $q$, by taking three rows of the order-four Sylvester matrix and repeating all columns $q$ times. This verifies the equivalence in this boundary case. ∎

Consequently
$$
 L\le8q-5
$$
is necessary and is attained at prescribed $q$ exactly when an order-$4q$ Hadamard matrix exists. More precisely the boundary lengths $L=8q-6$ and $L=8q-5$ both require a square partial matrix. The lower bound on the minimum scale is
$$
 q_J(T_L)\ge
 \left\lceil\frac{\lfloor L/2\rfloor+3}{4}\right\rceil,
$$
with the same Sylvester upper construction as in (7), replacing $h(t)$ by $\lfloor L/2\rfloor+3$.

For fixed $q=1$, this recovers exactly $L\le3$. At every larger integer scale it characterizes the whole infinite broom family by a finite orthogonal-code condition. This is an exact transfer theorem, not an unconditional solution of the Hadamard existence problem.



# Part III. Exact resource separation at odd and even branch distances

## Odd two-branch trees: exact rank and host reduction

### 1. The classical residual code problem

For integers $r\ge2,n,w,q$ with $q\ge1$, write
$$
 \mathcal E_r(n,w;q)
$$
for the assertion that there exist $r$ distinct $w$-subsets $X_1,\ldots,X_r$ of an $n$-element set with
$$
 |X_i\setminus X_j|=q\qquad(i\ne j).
$$
Equivalently, these are equidistant constant-weight binary words with Hamming distance $2q$, or a constant-intersection set family with intersection $w-q$. This is a classical code/design feasibility problem; no general solution of it is claimed here.

Fix $m\ge0$, $t=2m+1$, and $r=m+2$. Thus $D_t$ has $m+2$ distinct $E$-component labels in the parity decomposition in Part II.

### 2. Exact ambient-parameter characterization

**Theorem OR1.** For positive integer scale $q$, an exact truncated-distance realization of $D_{2m+1}$ in $J(N,k)$ exists if and only if both conditions hold:

1. an $(m+4)\times4q$ partial Hadamard matrix exists;
2. $\mathcal E_{m+2}(N-4q,k-2q;q)$ holds.

Consequently this is an exact reduction of every fixed $(N,k,q)$ question to a partial-Hadamard condition and one classical equidistant constant-weight code condition. It does not replace the second condition by an unproved universal formula.

**Proof of necessity.** Apply the coordinate cut-parity decomposition of Part II, Lemma IS2 and Section 4. In the $O$-block, the two left leaf rows differ on exactly $4q$ coordinates. All other $O$-labels lie coordinatewise between them, by the Hamming triangle equalities proved in Part II, Section 6. Thus the $O$-block is constant outside this $4q$-coordinate support. Move all such constant coordinates into the $E$-block; this preserves the same full rows and the same distances. The $O$-block now has exactly $4q$ coordinates, and all its labels have weight $2q$, because they have equal weight and its left leaves are complements.

The residual $E$-block therefore has $N-4q$ coordinates. All its $r=m+2$ labels $X_0,\ldots,X_{m+1}$ have weight $k-2q$. Lemma IS3 proves that every distinct pair has Hamming distance $2q$, giving condition 2. The $O$-block supplies the balanced orthogonal rows and hence condition 1 exactly as in Theorem IS1. Global common-one and common-zero padding, if present, has been assigned to the residual block and is included in the parameters in condition 2.

**Proof of sufficiency.** A normalized partial Hadamard matrix supplies the $m+1$ interior $O$-labels $Y_0,\ldots,Y_m$, two complementary left-leaf labels, and two complementary right-leaf labels, all of weight $2q$ in $4q$ coordinates. Their required distances are as in the odd construction of Part II, Section 7.

Independently choose an $\mathcal E_{m+2}(N-4q,k-2q;q)$ code for $X_0,\ldots,X_{m+1}$. Use disjoint coordinate blocks. Assign
$$
 c_{2j}\mapsto (X_j,Y_j),\quad
 c_{2j+1}\mapsto(X_{j+1},Y_j)
$$
and the leaf rows exactly as in that construction. Its pairwise verification used only the common weight and distance $2q$ of the $X$-labels, not any relation between the two blocks' codebooks. Thus every full row has weight $k$, the universe has $N$ coordinates, and all Johnson distances are $q\,d^*$. ∎

### 3. Minimum rank, minimum corank, and the host cost at minimum rank

Assume $q$ is feasible for $D_{2m+1}$, equivalently condition 1 of OR1 holds.

**Corollary OR2.**
$$
 \min k=3q,\qquad \min(N-k)=3q.
$$
At the minimum rank $k=3q$, a host exists exactly when
$$
 N\ge(m+6)q.
$$
The same lower host threshold holds at minimum corank $N-k=3q$.

**Proof.** In any equidistant code with at least two words at Johnson distance $q$, its word weight $w$ and its corank $n-w$ are both at least $q$: each pair differs by $q$ symbols in either direction. Applying this to the residual block in OR1 gives $k\ge3q$ and $N-k\ge3q$.

To attain $k=3q$, take $r=m+2$ pairwise disjoint $q$-element sets as the residual code. Then $n=rq$, $w=q$, giving
$$
 N=4q+rq=(m+6)q,\quad k=2q+q=3q.
$$
Extra unused coordinates give every larger $N$ at that fixed rank. Complementing full representing sets proves the corresponding statement for minimum corank.

Conversely, when $k=3q$, the residual code has weight $w=q$. Pairwise intersection $w-q=0$ forces its $r$ words to be disjoint. Its ground set must therefore have size at least $rq$, so $N\ge4q+rq$. After unused coordinates are deleted it consists exactly of these $r$ disjoint blocks. No global common-one padding can be present at minimum rank, because that would force a nonempty intersection between every pair of residual words. ∎

For $m=0$, this recovers the scale-$q$ double-star $D_1$ region $k,N-k\ge3q$, with minimum host $6q$. At $m=1$, minimum rank $3q$ costs $7q$ ground symbols. In general the minimum-rank host is larger than the balanced $J(8q,4q)$ host once $m>2$, so minimum rank and minimum universe size need not be attained together.

### 4. Sharp parity separation

The scale theorem proves
$$
 \mathcal Q_J(D_{2m+1})=\mathcal Q_J(D_{2m+2}).
$$
Nevertheless their rank resources differ at every common feasible scale:

| Tree | Minimum rank | Minimum corank | Host at minimum rank |
|---|---:|---:|---:|
| $D_{2m+1}$ | $3q$ | $3q$ | minimum $(m+6)q$ |
| $D_{2m+2}$ | $4q$ | $4q$ | minimum $8q$ |

For the even tree, deleting constant coordinates always leaves exactly $8q$ coordinates and row weight $4q$, by the scale theorem. Thus its entire host region, conditional on scale feasibility, is simply
$$
 k\ge4q,\qquad N-k\ge4q,
$$
with padding attaining every such pair.

The odd tree's full resource region is OR1. In particular the even/odd equality of feasible integer scales does not imply equality of optimal rank or host tradeoffs.

### 5. An explicit quadratic-versus-linear host tradeoff

Suppose a Hadamard matrix of order $4q$ exists. Then $D_{8q-7}$ is feasible at scale $q$, and this is its smallest possible integer scale. Here $m=4q-4$. Corollary OR2 gives
$$
 \min k=3q,\qquad
 N_{\min\mid k=3q}=(4q+2)q=4q^2+2q.
$$
On the other hand, the Hadamard construction realizes the same metric at
$$
 k=4q,\qquad N=8q.
$$
Thus a rank increase of $q$ can reduce an unavoidable quadratic host cost at minimum rank to a linear host cost. The ratio of these two explicit host quantities is
$$
 \frac{4q^2+2q}{8q}=\frac q2+\frac14.
$$
It is unbounded along the classical Sylvester orders $4q=2^h$.

This statement compares the optimal host at the smallest rank with an attained host at rank $4q$. It does not assert that $8q$ is the globally minimum host for every odd $D_t$, or solve the residual constant-weight code problem in OR1. At these maximum-length odd boundary instances, any stronger globally-minimum-host claim would need separate proof.

### 6. Elementary residual-code bounds and attribution

The residual code formulation is useful because standard constant-intersection constraints apply directly. At least $n\ge r$, since its incidence Gram matrix is
$$
 qI_r+(w-q)J_r
$$
and is positive definite for $q>0,w\ge q$. If $c_j$ denotes the size of column $j$, then
$$
 \sum_j c_j=rw,\qquad
 \sum_j c_j^2=r^2w-r(r-1)q.
$$
Cauchy--Schwarz consequently gives
$$
 n\ge\frac{r w^2}{r w-(r-1)q}.
$$
These are elementary code/design bounds and are not claimed as new inequalities. They do not by themselves characterize $\mathcal E_r(n,w;q)$.

The results of this part are the forced component decomposition in every odd-$D$ constant-weight realization, its exact equivalence with the residual code problem, and the resulting sharp parity/resource consequences. The original cocktail-party product construction, equidistant-code theory, and Hadamard existence problem retain their classical attribution.


# Part IV. General balance, null-relation rigidity, and exceptional parity

## Integer scale: a finite claw normal form, tight-cut rigidity, and two even-only spectra

### 1. Conventions and statements

For a finite simple graph $G$, let $A$ be its adjacency matrix, let
$M=2I+A$, and put

$$
D=2J-M.
$$

Thus $D$ has diagonal zero, value one on an edge, and value two on a
nonedge. For a connected graph, $D_{uv}=\min(d_G(u,v),2)$.
A Johnson realization at positive integer scale $q$ is an injective family
of equal-cardinality sets $S_v$ satisfying

$$
|S_u\triangle S_v|=2qD_{uv}.
$$

An activity reduction deletes coordinates that are constant on every set.
Deleting a coordinate present in all sets lowers the rank by one; deleting
an unused coordinate lowers only the ground-set size.

The proved conclusions in this note are:

1. For a connected triangle-free nonstar with a degree-three vertex, every
   Johnson realization at a fixed scale $q$ has a finite normal form. The
   graph order and the activity-reduced host size are bounded by explicit
   binomial sums.
2. For any simple graph, an integer vector $z$ with $Mz=0$ and
   $\mathbf 1^\mathsf Tz=-2$ forces every activity reduced binary realization
   of $2qD$ to have exactly $8q$ coordinates. Constant weight further forces
   rank $4q$.
3. The complete positive integer Johnson scale spectra of $S(1,2,4)$ and
   $S(1,2,5)$ are both $2\mathbb Z_{>0}$. Their activity reduced
   constant-weight representations have, respectively,
   $(N,k)=(7q,7q/2)$ and $(8q,4q)$.

Here $S(a,b,c)$ denotes the tree with three arms of edge lengths $a,b,c$ at
one common root.

The classical ordinary cube representation of the affine $E_8$ tree
$S(1,2,5)$ by eight cuts is already given in Deza--Laurent,
*Geometry of Cuts and Metrics* (1997), Lemma 17.1.16, printed p. 260.
The seven-cut representation of $S(1,2,4)$ follows by restriction.
Those existence constructions are not claimed as new. The conclusions
proved below are necessity at every integer scale, orientation rigidity,
and the resulting exact constant-weight spectra. The comparison of these rigidity formulations with the classical predecessors is limited to the sources discussed here and in the introduction.

The use of tight cut faces and linearly independent cut metrics to force a
unique nonnegative decomposition is classical: see Deza--Laurent,
*l1-Rigid Graphs*, Journal of Algebraic Combinatorics 3 (1994), 153--175,
Section 4.1, DOI 10.1023/A:1022441506632. The exact orientation equations
and small-tree spectra below are distinguished from that inherited method.

### 2. A scaled claw normal form

Assume $G$ is connected and triangle-free, and a Johnson realization at
scale $q$ is given. Fix a root $r$, write $S_r=C$, and let
$n_1,\ldots,n_d$ be its neighbors. There are sets

$$
S_{n_i}=(C\setminus A_i)\cup B_i,\qquad
A_i\subseteq C,\quad B_i\cap C=\varnothing,\quad |A_i|=|B_i|=q.
$$

The neighbors of $r$ are pairwise nonadjacent. Their pairwise Johnson
distance is therefore $2q$, which gives

$$
2q=d_J(S_{n_i},S_{n_j})
   =2q-|A_i\cap A_j|-|B_i\cap B_j|.
$$

Consequently the $A_i$ are pairwise disjoint, and so are the $B_i$.

Let $v$ lie outside the closed neighborhood of $r$. Write

$$
S_v=(C\setminus X)\cup Y,\qquad |X|=|Y|=2q,
$$

and define

$$
s_i=|X\cap A_i|+|Y\cap B_i|.
$$

Direct cancellation gives

$$
d_J(S_v,S_{n_i})=3q-s_i.
\tag{2.1}
$$

Thus $s_i=2q$ if $v\sim n_i$ and $s_i=q$ otherwise.
If $v$ is adjacent to exactly $e$ of the root's neighbors, disjointness gives

$$
q(d+e)=\sum_{i=1}^d s_i\leq |X|+|Y|=4q.
\tag{2.2}
$$

#### 2.1 Degree reduction

If $r$ has degree at least four and the graph is not a star, connectedness
gives a vertex at distance two from $r$. For that vertex $e\geq1$, which
contradicts (2.2). Hence a connected triangle-free graph with a realization
is either a star or has maximum degree at most three.

Fix a degree-three root from now on. Every vertex outside its closed
neighborhood is adjacent to at most one of $n_1,n_2,n_3$.
There are two kinds of vertices.

#### 2.2 Vertices adjacent to one root neighbor

Suppose $v\sim n_i$. Equation (2.2) is an equality. All elements of
$X\cup Y$ lie in the six root blocks, and $A_i\subseteq X$,
$B_i\subseteq Y$. If $\{i,j,\ell\}=\{1,2,3\}$ and
$a=|X\cap A_j|$, then

$$
\begin{aligned}
|X\cap A_\ell|&=q-a,\\
|Y\cap B_j|&=q-a,\\
|Y\cap B_\ell|&=a.
\end{aligned}
$$

For a fixed $i$, there are exactly

$$
H(q)=\sum_{a=0}^q {q\choose a}^{4}
\tag{2.3}
$$

possible sets. Some need not occur together in a valid graph. In particular
there are at most $3H(q)$ vertices of this kind.

#### 2.3 Vertices adjacent to no root neighbor

For a vertex of the second kind, $s_i=q$ for every $i$. Put
$a_i=|X\cap A_i|$ and $s=a_1+a_2+a_3$. Then

$$
|Y\cap B_i|=q-a_i,\qquad q\leq s\leq2q.
$$

Its inside signature consists of the six actual subsets of the six root
blocks. The number of possible signatures is

$$
F(q)=
\sum_{\substack{0\leq a_1,a_2,a_3\leq q\\
                q\leq a_1+a_2+a_3\leq2q}}
\prod_{i=1}^3 {q\choose a_i}^{2}.
\tag{2.4}
$$

Outside the six blocks, the vertex deletes $2q-s$ elements of $C$ and adds
$s-q$ elements of its complement. These numbers sum to $q$.

Two vertices with the same inside signature have Johnson distance at most
$q$: their outside deletions have a common cardinality $2q-s$ and their
outside additions have a common cardinality $s-q$. Distinct realized
vertices have distance either $q$ or $2q$, so two such vertices are
adjacent. Each signature fiber is therefore a clique and has at most two
vertices. This proof does not assume that a fiber has size one.

#### 2.4 Quantitative conclusions

Combining the root, its three neighbors, and the two kinds of remaining
vertices gives

$$
|V(G)|\leq4+3H(q)+2F(q).
\tag{2.5}
$$

After activity reduction, the six root blocks use $6q$ coordinates.
Vertices of the first kind need no additional coordinates. Each vertex
of the second kind uses at most $q$ coordinates outside those blocks.
Taking a union, rather than assuming these outside sets are disjoint, gives

$$
N\leq6q+2qF(q).
\tag{2.6}
$$

For example, Vandermonde's identity gives

$$
H(q)\leq {2q\choose q}^{2},\qquad
F(q)\leq {2q\choose q}^{3}.
$$

Thus (2.5)--(2.6) are explicit bounds depending only on $q$, and the coarse
bound $|V(G)|\leq9\cdot64^q$ follows immediately.
No sharpness or polynomial bound is asserted here.

There is also a direct coding interpretation. An inside signature of the
second kind is a binary word on $6q$ coordinates, with weight $q$ on each
of three blocks of length $2q$. For two nonadjacent such vertices, their
inside words have Hamming distance at least $2q$, because their outside
parts have Hamming distance at most $2q$. This supplies a finite
constant-weight code kernel with fibers of size at most two; it does not
by itself prove a polynomial order bound.

### 3. Integer null relations force exact activity size

#### Lemma 3.1: tight integer-cut rigidity

Let $G$ be any finite simple graph. Suppose there is an integer vector
$z\in\mathbb Z^{V(G)}$ such that

$$
Mz=0,\qquad \mathbf1^\mathsf Tz=-2.
\tag{3.1}
$$

Suppose binary row vectors give a Hamming realization of $2qD$, where
$q>0$. After deleting all constant columns, their number of coordinates is
$N=8q$. If the rows have a common weight, it equals $k=4q$.

This lemma does not require connectedness, bipartiteness, triangle-freeness,
or a prior positive-semidefiniteness assumption on $M$. The integer
requirement is on $z$. The proof works for any positive real $q$ for which
such a binary realization exists; our applications use integer $q$.

##### Proof

For each vertex $v$, put $b=z+e_v$. We have

$$
\mathbf1^\mathsf Tb=-1,\qquad
b^\mathsf TMb=2,\qquad
b^\mathsf TDb=2(\mathbf1^\mathsf Tb)^2-b^\mathsf TMb=0.
\tag{3.2}
$$

For a binary column $c$, let $\delta_c$ be its cut distance matrix,
$(\delta_c)_{uv}=|c_u-c_v|$. For an integer vector $b$ of sum $-1$, writing
$t=b^\mathsf Tc$ gives

$$
b^\mathsf T\delta_cb
=2t(\mathbf1^\mathsf Tb-t)
=-2t(t+1)\leq0.
\tag{3.3}
$$

The Hamming matrix is the sum of its column cut matrices. Equations
(3.2)--(3.3) force every summand to vanish. Thus, for every column $c$
and every vertex $v$,

$$
z^\mathsf Tc+c_v\in\{0,-1\}.
\tag{3.4}
$$

A nonconstant binary column contains both values zero and one.
Intersecting the restrictions from those two types of rows yields

$$
z^\mathsf Tc=-1.
\tag{3.5}
$$

Let $B$ be the binary incidence matrix after deleting constant columns,
and let $w=B\mathbf1$ be its row-weight vector. Equation (3.5) gives
$B^\mathsf Tz=-\mathbf1_N$, hence $w^\mathsf Tz=-N$.
The Hamming matrix is

$$
Q=w\mathbf1^\mathsf T+\mathbf1w^\mathsf T-2BB^\mathsf T.
$$

Multiplication by $z$, using (3.1), gives

$$
Qz=-2w-N\mathbf1+2B\mathbf1=-N\mathbf1.
$$

On the other hand, $Q=2qD$ and $Dz=-4\mathbf1$, so
$Qz=-8q\mathbf1$. Therefore $N=8q$.
If $w=k\mathbf1$, then $-N=w^\mathsf Tz=-2k$, giving $k=4q$.
$\square$

#### Consequences and scope

Writing $R=2B-\mathbf1\mathbf1^\mathsf T$ for the sign matrix gives, even
without constant weight,

$$
RR^\mathsf T=N J-2Q=4qM.
\tag{3.6}
$$

Hence $M$ must be positive semidefinite and $\operatorname{rank}M\leq8q$.
Under constant weight, every row of $R$ is balanced, so

$$
\operatorname{rank}M\leq8q-1.
\tag{3.7}
$$

The distinction between binary activity size and constant-weight rank is
essential: (3.1) already controls $N$ for arbitrary binary realizations;
the balance condition is needed only for $k=4q$ and the strengthened rank
bound.

For the double-fork tree $D_t$ with centers $c_0,\ldots,c_t$, two leaves at
each end, and even $t$, take $z_{c_i}=2(-1)^i$ and give all four leaves
coefficient $-1$. Then (3.1) holds. Every activity reduced Johnson
realization of an even $D_t$ consequently has $(N,k)=(8q,4q)$.
For odd $t$ the analogous kernel relation has sum zero, so Lemma 3.1
does not give this activity-size conclusion. The exact feasibility
spectrum for both parities is proved in Part II, Theorem IS1, and the odd resource region is characterized in Part III; it must not be confused with a claim that
all odd-$t$ representations have $N=8q$.

### 4. A general orientation obstruction

Fix a root vertex. An unoriented nontrivial cut has a unique binary column
whose root entry is zero. Write these normalized columns as
$c_1,\ldots,c_m$, and let $C$ be the matrix of their nonroot entries.
In a binary representation let $a_j$ count coordinates oriented as $c_j$
and $b_j$ count coordinates oriented as $\mathbf1-c_j$.

The distance equations depend on the total multiplicities
$w_j=a_j+b_j$. Equality of every row weight to the root row weight is
exactly

$$
C(a-b)=0.
\tag{4.1}
$$

Suppose the metric equations and necessary tight-cut restrictions force
one unique total multiplicity vector $w=q\lambda$, with $\lambda_j\ge0$
for every cut, where the supported
columns of $C$ have full column rank. Equation (4.1) then forces
$a_j=b_j=q\lambda_j/2$ on every supported cut. Conversely those
multiplicities give a constant-weight realization whenever they are
nonnegative integers.

Thus, under these hypotheses, the integer scale spectrum is exactly

$$
\{q\in\mathbb Z_{>0}:q\lambda_j\in2\mathbb Z_{\ge0}
\text{ for every supported }j\}.
\tag{4.2}
$$

This is an exact orientation statement, not an assertion that a
particular already chosen ordinary cube embedding cannot be made
constant weight. It quantifies over every binary representation because
the cut support and multiplicities have first been forced.

Sections 5--6 give two complete applications with $\lambda_j=1$.

### 5. The two small trees and their exhaustive cut tables

Use the vertex labels and ordered edges

$$
\begin{aligned}
S(1,2,4):\quad
E&=((0,1),(0,2),(2,3),(0,4),(4,5),(5,6),(6,7)),\\
S(1,2,5):\quad
E&=((0,1),(0,2),(2,3),(0,4),(4,5),(5,6),(6,7),(7,8)).
\end{aligned}
\tag{5.1}
$$

The root is 0. A bit string in the tables lists $c_1,\ldots,c_{n-1}$
in vertex order; the omitted root bit is zero. Edge numbers in a table
are one-based positions in (5.1).

#### 5.1 Why every coordinate flips a matching

For any length-two tree path $u-v-w$, its Hamming distances satisfy

$$
Q_{uw}=Q_{uv}+Q_{vw}=4q.
$$

Coordinatewise triangle inequality is an equality in the sum, hence in
every coordinate separately. A binary coordinate cannot change on both
edges of this path. Therefore its flipped tree edges form a matching.

A tree cut is uniquely determined by its root bit and its set of flipped
edges. Consequently all root-normalized nonconstant columns can be
exhausted either by all nonempty matchings or by all binary words of
length $n-1$ followed by this matching test. There are 30 nonempty
matching cuts for $S(1,2,4)$ and 49 for $S(1,2,5)$.

#### 5.2 The affine tree $S(1,2,5)$

Take

$$
z=(6,-3,-4,2,-5,4,-3,2,-1).
\tag{5.2}
$$

Direct multiplication gives $Mz=0$ and $\mathbf1^\mathsf Tz=-2$.
Lemma 3.1 forces every nonconstant coordinate to satisfy
$z^\mathsf Tc=-1$. Of the 49 matching cuts, exactly the following eight
meet that restriction.

| Cut | Bits on vertices 1--8 | Flipped edge numbers | $z^\mathsf Tc$ | Total multiplicity divided by $q$ |
|---|---|---|---:|---:|
| $c_1$ | 10100000 | 1, 3 | -1 | 1 |
| $c_2$ | 00011000 | 4, 6 | -1 | 1 |
| $c_3$ | 01101100 | 2, 5, 7 | -1 | 1 |
| $c_4$ | 00000110 | 6, 8 | -1 | 1 |
| $c_5$ | 00000001 | 8 | -1 | 1 |
| $c_6$ | 01100011 | 2, 7 | -1 | 1 |
| $c_7$ | 10001111 | 1, 5 | -1 | 1 |
| $c_8$ | 00111111 | 3, 4 | -1 | 1 |

The last column is established by the distance equations in Section 6,
not assumed in the cut enumeration.

#### 5.3 The finite tree $S(1,2,4)$

Delete the final coordinate of (5.2), giving

$$
b=(6,-3,-4,2,-5,4,-3,2).
\tag{5.3}
$$

Here $\mathbf1^\mathsf Tb=-1$, $Mb=e_7$, and therefore

$$
b^\mathsf TDb=2-b^\mathsf TMb=2-b_7=0.
\tag{5.4}
$$

The same integer-cut equality (3.3) forces
$b^\mathsf Tc\in\{0,-1\}$ for every coordinate.
This condition is invariant under complementing $c$ because
$\mathbf1^\mathsf Tb=-1$.
Exactly nine of the 30 matching cuts meet it:

| Cut | Bits on vertices 1--7 | Flipped edge numbers | $b^\mathsf Tc$ | Total multiplicity divided by $q$ |
|---|---|---|---:|---:|
| $c_1$ | 1010000 | 1, 3 | -1 | 1 |
| $c_2$ | 0001100 | 4, 6 | -1 | 1 |
| $c_3$ | 1010110 | 1, 3, 5, 7 | 0 | 0 |
| $c_4$ | 0110110 | 2, 5, 7 | -1 | 1 |
| $c_5$ | 1000001 | 1, 7 | -1 | 0 |
| $c_6$ | 0110001 | 2, 7 | 0 | 1 |
| $c_7$ | 0000011 | 6 | -1 | 1 |
| $c_8$ | 1000111 | 1, 5 | 0 | 1 |
| $c_9$ | 0011111 | 3, 4 | 0 | 1 |

The two displayed zero multiplicities will follow from linear equations,
not from an additional unproved exclusion rule.

#### 5.4 Completeness is a finite exact certificate

For either table, the full enumeration is the following finite procedure.
For each integer mask $1\leq m<2^{n-1}$, set $c_0=0$ and
$c_v=(m\mathbin{\mathrm{div}}2^{v-1})\bmod2$. Retain it if its flipped
edges have pairwise disjoint endpoints and the stated hypermetric
condition holds. This scans every normalized nonconstant binary column
once, so there is no completeness assumption about a solver's search.

The retained masks, in the displayed order, are

$$
\begin{array}{c|l}
S(1,2,4)&5,24,53,54,65,70,96,113,124,\\
S(1,2,5)&5,24,54,96,128,198,241,252.
\end{array}
\tag{5.5}
$$

The companion standard-library verifier exhausts all 127 and 255
nonconstant normalized columns and checks (5.5) with integer arithmetic.
The short bounds, explicit bit strings, and exact predicates also make
this an independently reproducible finite proof.

### 6. Exact multiplicities, orientation parity, and host resources

For a table with $m$ candidate cuts, form the distance coefficient matrix
$L$ with rows indexed by pairs $u< v$ and columns by the cuts:

$$
L_{uv,j}=|c_j(u)-c_j(v)|.
$$

Its nonnegative integer total multiplicities satisfy

$$
Lw=2q(D_{uv})_{u< v}.
\tag{6.1}
$$

#### 6.1 $S(1,2,5)$

The eight row pairs

$$
(0,1),(0,2),(0,3),(1,3),(0,4),(0,5),(0,6),(0,8)
\tag{6.2}
$$

give the square submatrix, with columns in the table order,

$$
L_5=
\begin{pmatrix}
1&0&0&0&0&0&1&0\\
0&0&1&0&0&1&0&0\\
1&0&1&0&0&1&0&1\\
0&0&1&0&0&1&1&1\\
0&1&0&0&0&0&0&1\\
0&1&1&0&0&0&1&1\\
0&0&1&1&0&0&1&1\\
0&0&0&0&1&1&1&1
\end{pmatrix},
\qquad \det L_5=-2.
\tag{6.3}
$$

The all-ones vector satisfies all 36 distance equations for $q=1$.
The nonzero determinant therefore proves that (6.1) has the unique
solution $w=q\mathbf1_8$ for every $q$.

Let $C_5$ have row $v$ equal to the eight cut bits at vertex $v$,
for $v=1,\ldots,8$. The displayed table determines it completely,
and direct exact calculation gives

$$
\det C_5=2.
\tag{6.4}
$$

Equation (4.1) now gives $a=b$, so every supported cut occurs
$q/2$ times in each orientation. These multiplicities are integers
exactly when $q$ is even.

#### 6.2 $S(1,2,4)$

The nine row pairs

$$
(0,1),(0,2),(0,3),(1,3),(0,4),
(0,5),(1,5),(3,5),(0,6)
\tag{6.5}
$$

give

$$
L_4=
\begin{pmatrix}
1&0&1&0&1&0&0&1&0\\
0&0&0&1&0&1&0&0&0\\
1&0&1&1&0&1&0&0&1\\
0&0&0&1&1&1&0&1&1\\
0&1&0&0&0&0&0&0&1\\
0&1&1&1&0&0&0&1&1\\
1&1&0&1&1&0&0&0&1\\
1&1&0&0&0&1&0&1&0\\
0&0&1&1&0&0&1&1&1
\end{pmatrix},
\qquad \det L_4=8.
\tag{6.6}
$$

The vector

$$
\lambda=(1,1,0,1,0,1,1,1,1)
\tag{6.7}
$$

satisfies all 28 equations at $q=1$. Thus $w=q\lambda$ is the unique
solution. In particular cuts 3 and 5 cannot occur in any representation.

Delete columns 3 and 5 from the normalized cut matrix and retain rows
$1,\ldots,7$. The resulting square matrix $C_4$ has

$$
\det C_4=2.
\tag{6.8}
$$

Once again (4.1) forces $q/2$ copies of each of the seven supported cuts
in each orientation. Therefore $q$ is even.

#### Theorem 6.3: complete spectra and representations

For $T=S(1,2,4)$ or $S(1,2,5)$,

$$
\{q\in\mathbb Z_{>0}:qD_T\text{ has a Johnson realization}\}
=2\mathbb Z_{>0}.
\tag{6.9}
$$

Necessity was proved above for arbitrary constant-weight binary representations, without
assuming a particular ordinary cube embedding. For sufficiency at even
$q$, take $q/2$ copies of each supported normalized cut and $q/2$ copies
of its complement. Each complementary pair contributes one unit to
every row weight, and the distance equations give the required
Hamming matrix $2qD_T$.

After activity reduction, every constant-weight realization has the
same coordinate multiset up to permutation: each supported cut occurs
equally often in its two orientations. Consequently

$$
\begin{array}{c|c|c|c}
T&\text{allowed }q&N&k\\ \hline
S(1,2,4)&q\in2\mathbb Z_{>0}&7q&7q/2\\
S(1,2,5)&q\in2\mathbb Z_{>0}&8q&4q
\end{array}
\tag{6.10}
$$

Allowing constant coordinates, the exact host conditions for $J(N,k)$
are therefore

$$
\begin{aligned}
S(1,2,4):&\quad q\in2\mathbb Z_{>0},\quad
           k\geq7q/2,\quad N-k\geq7q/2,\\
S(1,2,5):&\quad q\in2\mathbb Z_{>0},\quad
           k\geq4q,\quad N-k\geq4q.
\end{aligned}
\tag{6.11}
$$

Padding with common and unused coordinates proves sufficiency for every
host satisfying these inequalities. Necessity follows by deleting such
coordinates and applying the forced activity sizes in (6.10).

### 7. Verification artifacts and attribution boundaries

The companion files are:

- scaled_small_e_exact.py: a Python standard-library verifier; no MILP
  solver or floating-point linear algebra is used.
- scaled_small_e_exact.json: both complete tables, hypermetric vectors,
  exact distance minors, orientation matrices, determinants, and explicit
  $q=2$ set certificates.

The verifier checks all 127 or 255 normalized nonconstant columns,
all 28 or 36 pair-distance equations, and the four nonzero determinants.
For the constructive certificates it checks all pairs again directly
from literal sets. The general-$q$ deduction is the symbolic argument
in Sections 4 and 6; finite numerical tests are not substituted for it.

The affine $E_8$ eight-cut ordinary cube representation is classical
[DL1997, Lemma 17.1.16, printed p. 260]. General cocktail-party and
Hadamard connections are also classical; see Part II, Sections 2 and 10. This note claims neither the ordinary
construction nor those connections as new. The conclusion here is the exhaustive orientation necessity and its
use alongside the integer-null-relation mechanism. 

# Unit-scale representations

Parts G and T concern unit-scale induced representations. The distinct integer-scale problem is treated in Parts I--IV above.

# Part G. Complete classification and resources

## 1. Exact claim and distinction from pointwise Johnson optima

For a finite simple connected graph $G$, write

$$
 d^*_G(x,y)=\min\{d_G(x,y),2\}.
$$

A **diameter-two Johnson realization** assigns distinct $k$-element sets $S_v\subseteq U$, for one finite universe and one common integer $k$, such that

$$
 |S_u\setminus S_v|=d^*_G(u,v).
$$

Thus edges have represented distance one and all distinct nonedges have represented distance two. This is an exact constant-weight realization, with no adjustable scale. For general graphs, it must not be conflated with $\Lambda(G)=1$: the independently optimized pairwise distances of a general graph can exceed two. On trees the baseline Proposition T1 already proves $\delta_T=d^*_T$, so the distinction disappears there.

Define four finite graphs:

* $P$: the Petersen graph (ten vertices).
* $W$: a five-cycle on cyclic vertices $0,1,2,3,4$, with one private leaf attached to each of $0,1,3$ (eight vertices).
* $S$: the three-armed spider with arm lengths $1,3,3$ (eight vertices).
* $B$: the double-star with two leaves at each center, with its central edge subdivided once (seven vertices).

**Theorem G1 (complete connected triangle-free classification).** A finite simple connected triangle-free graph has a diameter-two Johnson realization if and only if it is a path, a cycle, a star, or a connected induced subgraph of one of $P,W,S,B$. Cycles here have at least four vertices, and the singleton is included among paths. Every realizable connected triangle-free graph that has a vertex of degree at least three and is not a star has at most ten vertices.

The theorem is proved below without relying on enumeration. All of the bounded exceptional graphs have a realization in $J(8,4)$, by adding always-present and never-present padding where necessary. The count ten is attained by $P$.

## 2. Degree obstruction

Let a vertex $r$ of degree $q$ have representing set $S_0$. Because its neighbors are pairwise nonadjacent in a triangle-free graph, write their sets as

$$
 S_{n_i}=S_0-a_i+b_i\qquad(1\le i\le q),
$$

where the $a_i\in S_0$ are distinct and the $b_i\notin S_0$ are distinct. Indeed, two equal deleted symbols or two equal added symbols would make the corresponding distinct neighbors adjacent, or would make their sets equal. Hence all $2q$ displayed symbols are different.

If $v\notin\{r,n_1,\ldots,n_q\}$, let

$$
 X=S_0\setminus S_v,\quad Y=S_v\setminus S_0,\quad |X|=|Y|=2.
$$

Direct counting gives

$$
 d_J(S_v,S_{n_i})=3-\mathbf1_{a_i\in X}-\mathbf1_{b_i\in Y}.
 \tag{G2.1}
$$

The left side is one if $v\sim n_i$, and two otherwise. Therefore

$$
 \mathbf1_{a_i\in X}+\mathbf1_{b_i\in Y}
 =1+\mathbf1_{v\sim n_i}.
 \tag{G2.2}
$$

The sum of the left sides over $i$ is at most four. If a connected triangle-free graph is not a star centered at $r$, it has a vertex $v$ at graph distance exactly two from $r$. For that vertex the sum on the right is at least $q+1$. Consequently $q\le3$.

**Corollary G2.** Every realizable connected triangle-free graph is a star or has maximum degree at most three. A connected graph of maximum degree at most two is a path or a cycle. Thus only the case of a non-star graph with a degree-three vertex remains.

This is stronger in scope than the old double-star argument: it uses the triangle-free hypothesis but does not use acyclicity, the tree pointwise formula, or an assumption that all Johnson representations have diameter two.

## 3. Complete normal form at a degree-three vertex

Fix a degree-three vertex $r$ and its three neighbors $n_1,n_2,n_3$. Put

$$
 C=S_0\setminus\{a_1,a_2,a_3\}.
$$

The root and first layer are

$$
 R=C\cup\{a_1,a_2,a_3\},\qquad
 N_i=C\cup\{b_i\}\cup\{a_j:j\ne i\}.
$$

For any other vertex $v$, equations (G2.1)--(G2.2) show that $v$ is adjacent to at most one of the three $n_i$: two such adjacencies would require at least five occupied exchange symbols, whereas $|X|+|Y|=4$.

### 3.1 Vertices with one first-layer neighbor

Suppose $v\sim n_i$. Then $a_i\in X$, $b_i\in Y$, and the other two neighbor pairs contribute one symbol each. Exactly one of their deleted symbols and one of their added symbols must be chosen. Thus, for exactly one $k\ne i$,

$$
 U_{ik}=C\cup\{b_i,a_k,b_k\}.
 \tag{G3.1}
$$

These are six distinct sets, so at most six such vertices occur. Vertex $U_{ik}$ is adjacent to $n_i$ and to no other vertex of the rooted claw.

### 3.2 Vertices with no first-layer neighbor

Now each of the three pairs contributes exactly one exchange symbol. The fourth exchange symbol lies outside the six $a_i,b_i$. There are precisely two forms:

$$
 A_{k,z}=C\cup\{a_k,b_k,z\},
 \qquad z\notin S_0\cup\{b_1,b_2,b_3\},
 \tag{G3.2}
$$

or

$$
 B_{k,w}=(C\setminus\{w\})
 \cup\bigcup_{j\ne k}\{a_j,b_j\},
 \qquad w\in C.
 \tag{G3.3}
$$

Every vertex outside the root, its neighbors, and the six $U$-types has one of these forms. The forms were obtained directly from all four exchange slots; no rank or universe bound has been assumed.

### 3.3 Exact distance table

Let $h$ be the third index distinct from $i,k$. The relevant distances are:

| Pair | Distance |
| --- | --- |
| $U_{ik},A_{\ell,z}$, $\ell=k$ | 1 |
| $U_{ik},A_{\ell,z}$, $\ell=i$ | 2 |
| $U_{ik},A_{\ell,z}$, $\ell=h$ | 3; forbidden |
| $U_{ik},B_{\ell,w}$, $\ell=h$ | 1 |
| $U_{ik},B_{\ell,w}$, $\ell=i$ | 2 |
| $U_{ik},B_{\ell,w}$, $\ell=k$ | 3; forbidden |
| $A_{k,z},B_{\ell,w}$, $k=\ell$ | 4; forbidden |
| $A_{k,z},B_{\ell,w}$, $k\ne\ell$ | 2 |
| $A_{k,z},A_{k,z'}$, $z\ne z'$ | 1 |
| $A_{k,z},A_{\ell,z'}$, $k\ne\ell,\ z=z'$ | 2 |
| $A_{k,z},A_{\ell,z'}$, $k\ne\ell,\ z\ne z'$ | 3; forbidden |

The last three lines hold dually for $B$, replacing the $z$'s with the $w$'s. For distinct $U$-sets, distance one occurs exactly when they have the same second index or their ordered indices are reversals; otherwise the distance is two. In particular, all pairs of $U$-sets have distance at most two.

These assertions follow by the displayed sets. For example $A_{k,z}\cap B_{\ell,w}$ has size $|C|-1$ if $k=\ell$, and $|C|+1$ otherwise, while every represented set has size $|C|+3$. This proves the distances four and two, including the case $|C|=1$. The $B$-type is absent when $C=\varnothing$.

### 3.4 Exterior multiplicities and compression

For a fixed $k$, there is at most one $A_{k,z}$. Otherwise two different such vertices are adjacent and have exactly the same possible $U$-neighbors, determined only by $k$. They have no edges to the rooted claw, to an $A$-vertex of another index, or to any $B$-vertex. If one of their shared $U$-neighbors is present, there is a triangle. If none is present, their connected component cannot meet the root. Both alternatives contradict the hypotheses. Three such vertices also directly form a triangle. The same proof applies to $B$-vertices.

An $A_k$ and $B_k$ cannot both occur because they would have distance four. Exterior vertices of different types or different indices have no edges between them, by the distance table. Thus every exterior vertex has at least one $U$-neighbor. Whenever there are two distinct $A$-indices, their $z$'s must be equal; with one $A$-index simply rename its extra symbol $z$. Likewise all present $B$-vertices can use one common core symbol $w$.

It follows that every such graph admits the same realization after replacing $C$ by a singleton $\{w\}$, keeping the six symbols $a_i,b_i$, and replacing all exterior added symbols by one $z$. The entire graph therefore lies in a fixed sixteen-set template in $J(8,4)$: the four claw sets, six $U$'s, three $A$'s and three $B$'s. Pairs of template sets at distance three or four cannot be simultaneously selected.

This is a preservation of all set distances in the given graph, not only of edges. In the absence of $B$-vertices, the common core may instead be removed completely, giving rank three.

## 4. Classification of the exterior cases without enumeration

Complementing all sets interchanges the two exterior kinds. More explicitly, in the eight-symbol compressed universe, complementation followed by

$$
 a_i' = b_i,\quad b_i'=a_i,\quad w'=z,\quad z'=w
$$

fixes the roles of root and first layer, sends $A_k$ to $B'_k$, and sends $U_{ik}$ to $U'_{ih}$, where $h$ is the third index. We can therefore interchange $A$ and $B$ when convenient.

### Case I: no exterior vertices

The four claw vertices and all six $U$-vertices form the Petersen graph. One explicit description is that the $U$-vertices form the cycle

$$
 U_{12},U_{21},U_{31},U_{13},U_{23},U_{32},U_{12},
$$

each $n_i$ is adjacent to $r$ and the two $U$'s with first index $i$, and there are no further edges. This is the usual cubic ten-vertex Petersen graph (it also supplies a definition independent of the name). Thus any selection in this case is an induced subgraph of $P$.

### Case II: exactly one exterior vertex

By the symmetry choose it to be $A_1$. The only allowed $U$'s are

$$
 U_{12},U_{13},U_{21},U_{31}.
$$

Their induced graph is the path

$$
 U_{12}-U_{21}-U_{31}-U_{13}.
$$

Vertex $A_1$ is adjacent to the two middle vertices $U_{21},U_{31}$. Both cannot be present, since that would make a triangle; at least one must be present by connectedness. Interchanging indices two and three, take $U_{21}$ present and $U_{31}$ absent. Including both optional $U_{12},U_{13}$ yields $W$: the cycle is

$$
 r-n_1-U_{12}-U_{21}-n_2-r,
$$

with leaves $n_3,U_{13},A_1$ attached to $r,n_1,U_{21}$, respectively. The three cyclic attachment positions are $0,1,3$. Every permitted selection in Case II is an induced subgraph of $W$.

### Case III: two exterior vertices of the same kind

By symmetry and permutation take $A_1,A_2$. The only allowed $U$'s are $U_{12}$ and $U_{21}$. Connectedness forces both: they are respectively the only $U$-neighbors of $A_2$ and $A_1$. The graph is again $W$, now with exterior leaves attached to the adjacent middle vertices of the five-cycle and the remaining leaf at $r$. A third $A$-index would forbid every $U$, hence is impossible. A $B$-vertex would have to be $B_3$; it is adjacent to both $U_{12}$ and $U_{21}$, which are adjacent to each other, producing a triangle. Therefore two same-kind exterior vertices exclude every additional exterior vertex.

### Case IV: two exterior vertices of different kinds

Their indices must differ. Permute them to $A_1,B_2$. The only allowed $U$'s are

$$
 U_{13},U_{21},U_{31}.
$$

The $U$-edges form $U_{13}-U_{31}-U_{21}$. Vertex $A_1$ is adjacent to $U_{21},U_{31}$, and $B_2$ to $U_{13},U_{31}$.

If $U_{31}$ is selected, each endpoint is excluded by one of these triangles. The resulting graph is $B$: the path $r-n_3-U_{31}$ connects two degree-three vertices, with leaves $n_1,n_2$ at $r$ and $A_1,B_2$ at $U_{31}$.

If $U_{31}$ is absent, connectedness forces both $U_{13}$ and $U_{21}$. The resulting graph is $S$: its three root arms are

$$
 r-n_3,\quad r-n_1-U_{13}-B_2,\quad
 r-n_2-U_{21}-A_1.
$$

Any third exterior vertex creates a pair of the same kind and reduces to the impossibility established in Case III. These cases are exhaustive and prove the necessity in Theorem G1.

## 5. Explicit realizations and sufficiency

Paths have the rank-two representation $v_i\mapsto\{i,i+1\}$. For an $n$-cycle, $n\ge4$, take these pairs modulo $n$. In each case edges have one common symbol and nonedges are disjoint, so all required distances are exact. A star with $q$ leaves has center $\{a_1,\ldots,a_q\}$ and leaf $i$ obtained by replacing $a_i$ with a fresh $b_i$; distinct leaves have distance two. The singleton is immediate.

For the four finite graphs, use $a_1,a_2,a_3,b_1,b_2,b_3,w,z$ as distinct ground symbols and the formulas of Section 3. Select:

| Graph | Sets in addition to $R,N_1,N_2,N_3$ |
| --- | --- |
| $P$ | all six $U_{ik}$ |
| $W$ | $U_{12},U_{13},U_{21},A_1$ |
| $S$ | $U_{13},U_{21},A_1,B_2$ |
| $B$ | $U_{31},A_1,B_2$ |

All selected pairs have distance one or two exactly as specified by their graph; this follows from the same table, so sufficiency does not depend on the diagnostic program. Taking a connected induced subgraph preserves the edge/nonedge pattern and the exact distance-one/two requirements. This completes Theorem G1.

## 6. Exact simultaneous rank and corank regions

For a connected non-star triangle-free graph $G$ with a degree-three vertex, assume it is among the graphs of Theorem G1. Let $\mathcal P$ be the class of connected induced subgraphs of $P$, and $\mathcal W$ the class of connected induced subgraphs of $W$. These classes may overlap. Define three exclusive types:

1. $G\in\mathcal P$.
2. $G\notin\mathcal P$ and $G\in\mathcal W$.
3. $G\notin\mathcal P\cup\mathcal W$.

**Theorem G3 (all ambient parameters for branching exceptions).** For integer host parameters $N,k$, a diameter-two realization in $J(N,k)$ exists exactly under the following conditions:

| Type | Necessary and sufficient inequalities |
| --- | --- |
| 1 | $k\ge3, N-k\ge3$ |
| 2 | $k\ge3, N-k\ge3, N\ge7$ |
| 3 | $k\ge4, N-k\ge4$ |

**Proof of necessity.** The root claw forces three distinct deleted and three distinct added symbols, so every representation has rank and corank at least three. If both are exactly three, there is no extra core or exterior symbol, so all vertices are among the claw and six $U$'s, and $G\in\mathcal P$. Thus Type 2 requires at least seven ground symbols. If the rank is three, $C=\varnothing$, so no $B$-type exists; Section 4 places $G$ in $\mathcal P\cup\mathcal W$. Complementation gives the same conclusion if the corank is three. Hence Type 3 requires both to be at least four.

**Proof of sufficiency.** Graph $P$ has the displayed representation with the common $w$ removed, in $J(6,3)$. Graph $W$ has the displayed representation with the common $w$ removed, in $J(7,3)$; complementation gives $J(7,4)$. These suffice for Types 1 and 2, with independent always-present and never-present padding. Type 3 is covered by the $J(8,4)$ representations of $S$ and $B$. For Type 2, if $k=3$, choose the $(3,4)$ rank/corank base; otherwise choose $(4,3)$. The stated inequalities make both padding counts nonnegative. This proves the entire feasible region, not only a minimum rank or minimum ground-set size. ∎

For trees, $S(1,3,3)$ and $B$ are Type 3, so simultaneous attainment of all pointwise minima requires rank at least four and corank at least four, despite their ordinary induced Johnson rank being three by the inherited contact-rank theorem. A rank-three representation therefore cannot achieve their best simultaneous distance factor. This resource separation is an exact obstruction, not a numerical observation.

## 7. Recognition and bounded certificates

Theorem G1 yields a direct recognition algorithm on connected triangle-free input. Check whether the graph is a path, cycle or star. If none applies, a positive instance must have maximum degree three and at most ten vertices, and it must be an induced subgraph of one of four fixed finite graphs. The latter check is a constant-size calculation; alternatively assign the sixteen template types and verify the displayed integer distance table. A positive certificate is an explicit set representation, with at most eight ground symbols in the non-family case.

Reading the input and checking degrees/connectivity takes $O(|V|+|E|)$. Under the triangle-free promise this gives linear time, with a fixed finite residual test. Without the promise, triangle-freeness is an additional validation task and no claim is made here that the same classification applies.

**Corollary G4 (bounded negative certificates).** Every connected triangle-free graph without a diameter-two Johnson realization has a connected induced subgraph on at most ten vertices without such a realization.

If a negative input has maximum degree at least four, choose a vertex $r$ of degree at least four. Because the graph is not a star, there is a vertex $v$ at distance two from $r$. Retain $r$, four of its neighbors including one adjacent to $v$, and $v$. This is a connected induced subgraph on six vertices, and the four-slot argument of Section 2 proves it has no required realization. This argument remains valid if $v$ is adjacent to more than one retained neighbor.

Otherwise a negative input has maximum degree three and a degree-three vertex $r$; maximum degree at most two would have made it a path or a cycle. If its order is at most ten, use the whole graph. If its order exceeds ten, start with the induced rooted claw on $r$ and all three neighbors. Repeatedly add any vertex adjacent to the current set until eleven vertices have been selected. Connectedness makes each step possible. Call the resulting connected induced graph $H$.

There is a vertex $v$ outside this claw for which $H-v$ remains connected. To see this, contract the claw to one vertex, choose a spanning tree of the connected quotient, and choose a leaf other than its contracted-claw vertex. This leaf corresponds to a single vertex $v$ of $H$; deleting it leaves the other quotient vertices connected, and expanding the connected claw preserves connectedness. The graph $H-v$ still contains the full induced claw at $r$, has ten vertices, and has maximum degree at most three.

If $H-v$ were realizable, Theorem G1 would force it to be the Petersen graph: it is not a path, cycle or star, and the other three mother graphs have fewer than ten vertices. Every vertex of this Petersen graph has degree three. Connectedness of $H$ forces $v$ to have a neighbor in $H-v$, whose degree in $H$ would then be at least four, a contradiction. Thus $H-v$ is a negative certificate of order ten. A realization of the original graph restricts to every induced subgraph with its exact edge/nonedge distances, so this certificate proves nonrealizability of the original graph. The constant ten is an upper bound; optimality is not claimed.

The complete classification is therefore a structural bound independent of rank and universe size, not merely exhaustive search in a conveniently chosen small host.


# Part T. Trees, minimal obstructions, and exact factors

## 1. Definitions and theorem

An induced Johnson representation of a finite graph $G$ maps vertices injectively to $k$-subsets of a finite universe $U$, with an edge exactly when $d_\phi(x,y)=|\phi(x)\setminus\phi(y)|=1$. Its rank is $k$, corank is $|U|-k$.

For a tree $T$, the inherited NS2012 construction gives
$$
\delta_T(x,y)=\min\{d_T(x,y),2\}.
$$
A representation simultaneously attains all pairwise minima if and only if every nonedge has represented distance two. Equivalently its entire image has Johnson diameter at most two.

Write $S(a,b,c)$ for the tripod with one vertex of degree three and three arms of positive edge lengths $a,b,c$. Let $D=D_{2,2}$ be the double-star with two adjacent degree-three centers and two pendant vertices at each center. Let $B$ be obtained from $D$ by subdividing its central edge once. Let $E$ be obtained from $D$ by subdividing one pendant edge once. The letter $E$ here denotes a seven-vertex tree, not an edge set.

**Theorem 1 (all finite trees).** A finite nonempty tree has a simultaneous pairwise-optimal induced Johnson representation if and only if it is

1. a path;
2. a star; or
3. a connected induced subtree of one of
   $$
   S(1,3,3),\quad S(2,2,2),\quad D,\quad B.
   $$

Equivalently, it contains none of the following four trees as an induced subtree:
$$
D_{3,1},\qquad S(1,1,4),\qquad S(2,2,3),\qquad E.
$$
All four obstructions are minimal for connected induced subtrees.

In particular a compatible tree that is neither a path nor a star has at most eight vertices. There are precisely nine compatible isomorphism types with maximum degree three:
$$
K_{1,3},\,S(1,1,2),\,S(1,1,3),\,S(1,2,2),\,S(1,2,3),\,S(1,3,3),\,S(2,2,2),\,D,\,B.
$$
The overlap with the general star class is intentional.

The proof below does not depend on finite enumeration.

## 2. Root normalization

Suppose $T$ has a simultaneous-optimal representation and is not a star. The inherited double-star obstruction implies $\Delta(T)\le3$: a degree-at-least-four vertex in a nonstar tree, together with a neighbor that has a further neighbor and three other neighbors, induces $D_{3,1}$.

If $\Delta(T)\le2$, the tree is a path. Otherwise choose a degree-three vertex $o$, with neighbors $n_0,n_1,n_2$. The incident-edge disjoint-support lemma gives six distinct symbols
$$
a_0,a_1,a_2\in\phi(o),\qquad b_0,b_1,b_2\notin\phi(o),
$$
and a set $C$ disjoint from them, such that
$$
\phi(o)=C\cup\{a_0,a_1,a_2\},\qquad
\phi(n_i)=\phi(o)-a_i+b_i.
$$
Thus $k=|C|+3$, and the corank is at least three.

Every vertex other than $o,n_0,n_1,n_2$ is a nonneighbor of $o$, so it has the form
$$
\phi(v)=(\phi(o)\setminus R_v)\cup Z_v,\qquad |R_v|=|Z_v|=2,
$$
where $R_v\subseteq\phi(o)$ and $Z_v\cap\phi(o)=\varnothing$. Direct comparison gives
$$
d_\phi(v,n_i)=3-\mathbf1_{\{a_i\in R_v\}}-\mathbf1_{\{b_i\in Z_v\}}.\tag{1}
$$

### Vertices at graph distance two

A vertex at distance two from $o$ has exactly one neighbor $n_i$ among the three $n$'s. Equation (1) therefore requires both $a_i\in R_v,b_i\in Z_v$, and exactly one selected symbol from each of the other two pairs. The four available slots are exhausted. Balance of the two deletions and additions then forces precisely one of the forms
$$
U_{i,k}=C\cup\{b_i,a_k,b_k\},\qquad i\ne k,\tag{2}
$$
where the unique neighbor of $U_{i,k}$ in the first layer is $n_i$.

There are exactly six possible second-layer vertices.

### Vertices farther from the root

A vertex not adjacent to any $n_i$ must select exactly one symbol from each of the three pairs in (1). Its fourth changed symbol lies outside the six displayed symbols. The two possible balances give
$$
A_{\ell,z}=C\cup\{a_\ell,b_\ell,z\},\qquad
z\notin C\cup\{a_i,b_i:0\le i\le2\},\tag{3}
$$
or
$$
B_{\ell,w}=(C\setminus\{w\})\cup
\{a_i,b_i:i\ne\ell\},\qquad w\in C.\tag{4}
$$
No other forms are possible. In particular $A$-vertices require an additional outside symbol, while $B$-vertices require a common root symbol.

## 3. Exact local distance rules

All the following identities are obtained by counting set intersections in (2)–(4).

For two different second-layer vertices:

- $U_{i,k}$ and $U_{j,k}$, with $i\ne j$, have distance one;
- $U_{i,k}$ and $U_{k,i}$ have distance one;
- all other distinct pairs of $U$'s have distance two.

The first two types cannot occur together in a tree: their unique root paths already connect them without the extra edge, so adding that edge gives a cycle.

For a second-layer and a farther vertex:
$$
d(U_{i,k},A_{\ell,z})=
\begin{cases}
1&\ell=k,\\
2&\ell=i,\\
3&\ell\notin\{i,k\},
\end{cases}\tag{5}
$$
and
$$
d(U_{i,k},B_{\ell,w})=
\begin{cases}
3&\ell=k,\\
2&\ell=i,\\
1&\ell\notin\{i,k\}.
\end{cases}\tag{6}
$$

For farther vertices:

- Within the same $A_\ell$ type, different outside symbols give distance one.
- For different $A$ indices, distance is two exactly when their outside symbols agree, and otherwise is three.
- Within the same $B_\ell$ type, different deleted common symbols give distance one.
- For different $B$ indices, distance is two exactly when their deleted common symbols agree, and otherwise is three.
- $A_\ell$ and $B_\ell$ have distance four.
- $A_\ell$ and $B_m$ with $\ell\ne m$ have distance two.

Consequently different farther types have no edges in a valid diameter-two family. Two distinct vertices of the same farther type have exactly the same neighbors in the second layer. Connectivity would require at least one such neighbor, producing a triangle with their mutual edge. Thus a tree contains at most one vertex of each farther type. A farther vertex must have at least one second-layer neighbor for connectivity, and it cannot have two: the second-layer vertices already have a path between them through the first layer and root, so two such edges produce a cycle. Hence every farther vertex is a leaf at graph distance exactly three.

This also proves directly that a degree-three vertex of such a tree has no vertex at distance four or more.

## 4. Complete classification by second-layer arcs

Represent $U_{i,k}$ by the directed arc $i\to k$ on the three-element index set. The distance rules imply:

- no two arcs have the same target;
- no two arcs form a directed two-cycle.

Thus there are at most three arcs. If there are three, they form a directed three-cycle. Indeed all three targets occur once. If some vertex had outdegree two, the remaining arc would have to point back to that vertex from one of its targets, making a two-cycle. Therefore all outdegrees are one.

We can now list all possibilities up to index permutation.

### Three arcs

Take $U_{0,1},U_{1,2},U_{2,0}$. No $A_\ell$ is compatible with all three by (5): the intersections of the three allowed two-index sets is empty. No $B_\ell$ is compatible with all three by (6): all targets occur. The tree is exactly $S(2,2,2)$.

### Two arcs with the same source

Take $U_{0,1},U_{0,2}$. The only $A$-index compatible with both is $0$, but $A_0$ is adjacent to neither. The only compatible $B$-index is also $0$, again adjacent to neither. Connectivity excludes them. The tree is exactly $D_{2,2}$.

### Two arcs forming a directed path

Take $U_{0,1},U_{1,2}$. The only possible connected farther vertices are $A_1$ and $B_0$. The former is adjacent only to $U_{0,1}$, the latter only to $U_{1,2}$. Their indices differ, so they may occur together. Thus the tree is one of $S(1,2,2),S(1,2,3),S(1,3,3)$, according as zero, one or both farther vertices occur.

These exhaust the two-arc possibilities: distinct sources and targets on three indices, excluding a two-cycle, necessarily give a directed path.

### One arc

Take $U_{0,1}$. The only connected allowed farther vertices are $A_1$ and $B_2$. They may coexist. With zero, one or both, the tree is respectively $S(1,1,2)$, $S(1,1,3)$, or $B$, the central subdivision of $D_{2,2}$.

### No arcs

There can be no farther vertices by connectivity. The tree is $K_{1,3}$.

This proves necessity and the nine-type list in Theorem 1.

## 5. Explicit attainment and exact ambient resource regions

The preceding formulas directly construct all the nine types. Every table row uses the root and its three neighbors, together with the listed additional vertices. All unspecified common symbols or outside symbols are absent.

| Tree | Second layer | Farther vertices | Base host |
|---|---|---|---|
| $K_{1,3}$ | none | none | $J(6,3)$ |
| $S(1,1,2)$ | $U_{0,1}$ | none | $J(6,3)$ |
| $S(1,2,2)$ | $U_{0,1},U_{1,2}$ | none | $J(6,3)$ |
| $S(2,2,2)$ | $U_{0,1},U_{1,2},U_{2,0}$ | none | $J(6,3)$ |
| $D_{2,2}$ | $U_{0,1},U_{0,2}$ | none | $J(6,3)$ |
| $S(1,1,3)$ | $U_{0,1}$ | $A_{1,z}$ | $J(7,3)$ |
| $S(1,2,3)$ | $U_{0,1},U_{1,2}$ | $A_{1,z}$ | $J(7,3)$ |
| $S(1,3,3)$ | $U_{0,1},U_{1,2}$ | $A_{1,z},B_{0,w}$ | $J(8,4)$ |
| $B$ | $U_{0,1}$ | $A_{1,z},B_{2,w}$ | $J(8,4)$ |

For rows with no $B$, set $C=\varnothing$; for rows with $B$, set $C=\{w\}$. The symbols $a_0,a_1,a_2,b_0,b_1,b_2,w,z$ are pairwise distinct whenever present. Equations (5)–(6) and the remaining distance rules verify every pair, not just intended edges.

A path $v_0,\ldots,v_m$ is represented by $\{i,i+1\}$, $0\le i\le m$. A star with $m$ leaves is represented by root $\{a_1,\ldots,a_m\}$ and leaf $i$ obtained by replacing $a_i$ by its own distinct $b_i$. Both have all nonedge distances two. Restrictions preserve the property. This proves sufficiency of Theorem 1.

**Theorem 2 (exact resources for branching compatible trees).** In this subsection only, $q=N-k$ denotes corank. The necessary and sufficient ambient conditions are:

| Types | Exact conditions |
|---|---|
| $K_{1,3}, S(1,1,2), S(1,2,2), S(2,2,2), D_{2,2}$ | $k\ge3,\ q\ge3$ |
| $S(1,1,3), S(1,2,3)$ | $k\ge3,\ q\ge3,\ N\ge7$ |
| $S(1,3,3), B$ | $k\ge4,\ q\ge4$ |
| General star $K_{1,m}$ | $k\ge m,\ q\ge m$ |

The conditions refer specifically to simultaneous-optimal representations, and the table does not claim the full fixed-host resource region for arbitrary paths.

**Necessity.** Three incident edges force three distinct removals and three distinct additions, hence $k,q\ge3$. A farther vertex of $A$-type requires a seventh symbol and $q\ge4$; a $B$-type requires $k\ge4$. The two intermediate types have exactly one such vertex at their unique degree-three root, so $k+q\ge7$ is necessary. The two largest types force one $A$ and one $B$: for $S(1,3,3)$ use its unique branch vertex, while for $B$ use either of its two degree-three vertices, each giving the one-arc/two-farther-vertex configuration. Thus both rank and corank must be at least four. The star bound is the same disjoint-support argument at its center.

**Sufficiency.** The base hosts above attain the bounds. Complementing every set interchanges rank and corank, so the two intermediate types also occur in $J(7,4)$. For any target $k,q$ satisfying their conditions, choose $J(7,3)$ if $q\ge4$, and $J(7,4)$ otherwise. Add common symbols to increase rank while leaving corank unchanged, and unused symbols to increase corank while leaving rank unchanged. These padding operations preserve all represented distances. They also give all allowed parameters in the other rows and for stars.

## 6. Four forbidden induced subtrees and minimality

The necessity proof implies that none of $D_{3,1},S(1,1,4),S(2,2,3),E$ is compatible: the first is the inherited double-star obstruction; the second violates the depth-three property; the last two are absent from the exact rooted classification.

Here is a purely tree-theoretic proof that avoiding these four obstructions is sufficient.

If a nonstar has a degree-four-or-higher vertex, it contains $D_{3,1}$, as noted above. Thus a tree avoiding this obstruction is either a star or subcubic. If it has no degree-three vertex it is a path.

Avoidance of $S(1,1,4)$ says that every degree-three vertex has eccentricity at most three: a path of length four from such a vertex and its two other incident edges induce that tripod.

If there are two degree-three vertices $u,v$, their distance is at most two, since otherwise a neighbor of $v$ off the $u$-$v$ path is at distance at least four from $u$.

- If $u,v$ are adjacent, their four off-central neighbors give $D_{2,2}$. Any vertex beyond those six would extend one of its pendant branches, producing $E$. Thus the entire tree is $D_{2,2}$.
- If $u,v$ have distance two, each of their off-central neighbors must be a leaf: extending one gives a vertex at distance four from the other center. The middle vertex cannot have a third neighbor, since it would then form an adjacent pair of degree-three vertices in a tree larger than $D_{2,2}$, already excluded. Thus the tree is precisely $B$.

This argument also excludes three or more degree-three vertices.

If there is exactly one degree-three vertex, the tree is $S(a,b,c)$ with $1\le a\le b\le c$. Avoidance of $S(1,1,4)$ gives $c\le3$. If $c=3$, avoidance of $S(2,2,3)$ forces $a=1$. Hence the tree is a subtree of $S(2,2,2)$ or $S(1,3,3)$.

To check minimality, it suffices to delete one leaf from each forbidden tree: every resulting connected induced subtree lies in the admissible list. Repeating leaf deletion gives every proper connected induced subtree. For $D_{3,1}$, deleting the lone leaf at the degree-two center leaves a star, and deleting one of the other leaves leaves $D_{2,1}$. For $S(1,1,4)$, deleting a short leaf gives a path and shortening the long arm gives $S(1,1,3)$. For $S(2,2,3)$, shortening a length-two arm gives $S(1,2,3)$, and shortening the length-three arm gives $S(2,2,2)$. For $E$, deleting a leaf gives $D_{2,2}$, $S(1,1,3)$, or $S(1,2,2)$.

## 7. Exact simultaneous factor for every subcubic tree

**Corollary 3.** For every finite subcubic tree with at least two vertices,
$$
\Lambda(T)=
\begin{cases}
1,&T\text{ avoids the four forbidden induced subtrees},\\
3/2,&\text{otherwise}.
\end{cases}
$$

**Proof.** A tree of maximum degree at most three has an induced rank-three Johnson representation, by the inherited tree case $j(T)=\Delta(T)$ of the median contact-rank theorem (or the following elementary proper-edge-color construction). Every distance in a rank-three Johnson host is at most three. Tree nonedge pointwise minima are two, so this yields $\Lambda\le3/2$. If simultaneous attainment is impossible, every representation has some nonedge distance at least three, since distances are integers; its factor is at least $3/2$. Theorem 1 decides the remaining case. The ratio statement excludes the singleton, as in the retained definition.

For completeness, properly color the edges of a tree by at most three colors. For each color delete its edges and label the remaining connected components. Map a vertex to the three tagged component labels, one for each color. Each edge changes one coordinate; for a nonedge, the first two edges of its unique path have different colors, and removing either color separates its endpoints. Thus nonedges differ in at least two coordinates. This is the inherited Hamming construction specialized to a tree and gives an induced rank-three representation. Unused colors contribute common padding. ∎

**Corollary 4 (rank/accuracy tradeoff with unrestricted alphabet).** For a branching subcubic tree, no induced representation exists at rank below three. At rank exactly three:

- the factor is $3/2$ for $S(1,3,3)$, $B$, and every incompatible tree;
- all other compatible branching types attain factor one.

For every rank at least four, the optimum factor is one exactly for the compatible trees, and $3/2$ otherwise. Common padding supplies the higher-rank realizations.

Thus $S(1,3,3)$ and $B$ are exactly the branching trees for which increasing rank from three to four strictly improves the optimal simultaneous factor. Their original minimum induced Johnson rank is three, while their minimum simultaneously optimal rank is four. The same statement holds for corank by complementing all representing sets.


# Part C. An exact separation from ordinary binary realization

**Proposition C1.** There is a finite tree whose truncated metric has a binary
realization at Hamming scale two but no constant-weight realization at that same
scale. Specifically let $T=S(1,1,4)$ have vertices $0,\ldots,6$ and edges
$$
01,\quad 02,\quad 03,\quad 34,\quad 45,\quad 56.
$$
The following seven-bit words realize $2\min\{d_T,2\}$:

| Vertex | Binary word |
| --- | --- |
| 0 | 0000000 |
| 1 | 1000010 |
| 2 | 0011000 |
| 3 | 0100001 |
| 4 | 0110011 |
| 5 | 0010111 |
| 6 | 0001111 |

**Proof.** Direct coordinate comparison gives the distance matrix
$$
\begin{pmatrix}
0&2&2&2&4&4&4\\
2&0&4&4&4&4&4\\
2&4&0&4&4&4&4\\
2&4&4&0&2&4&4\\
4&4&4&2&0&2&4\\
4&4&4&4&2&0&2\\
4&4&4&4&4&2&0
\end{pmatrix}.
$$
These are exactly the required distances. The four-obstruction theorem in
Part T excludes $T$ from every unit-scale Johnson realization of its truncated metric,
regardless of rank, dimension, or the particular binary realization used.
Consequently the obstruction is stronger than failure to complement the
coordinates of one fixed embedding. $\square$

Ordinary binary realizability of this example follows already by restriction of
the classical $S(1,2,5)$ cut certificate in [DL1997, Lemma 17.1.16]. The displayed
seven-bit certificate is an independently constructed finite witness; it is not
claimed to introduce that classical phenomenon or to minimize binary dimension.
The new comparison is the impossibility of equal weight established for every
Johnson host by the structural theorem.

# Part V. Verification scope and limitations

The proofs in Parts G and T use symbolic distance identities and a complete
analysis of the possible types. Finite computations are additional diagnostics:
the sixteen-set template has 4,096 rooted subsets, of which 130 satisfy all
distance, triangle-free, and connectivity conditions, yielding 18 unrooted
isomorphism types and four maximal graphs. A separate tree-template calculation
gives nine branching tree types. Independent tree generation through order
thirteen checks 2,288 nonisomorphic trees against the four obstructions; fourteen
single-leaf deletions verify minimality of the obstructions. None of these
finite ranges replaces the proof for arbitrary finite graphs.

The tree ratio is defined only for graphs with at least two vertices, consistently
with Appendix R. The singleton is included in the representation classification,
but no empty-maximum convention is added to the ratio definition. Fixed-host
resources for arbitrary paths and cycles are not claimed here. Disconnected
graphs and graphs containing triangles are outside the classification in Parts G and T.
The scope of Parts G and T does not include general induced Johnson realization, arbitrary truncated thresholds, or approximate embeddings. Parts I--IV treat the specific positive-integer scales of the truncated tree metric; they do not classify arbitrary scaled graph metrics.

# New references

[DL1997] M. Deza and M. Laurent. *Geometry of Cuts and Metrics*. Springer, 1997.
DOI: [10.1007/978-3-642-04295-9](https://doi.org/10.1007/978-3-642-04295-9).
Theorem 17.1.13, Lemma 17.1.16, and Section 24.4. The original
Assouad--Delorme papers were not directly available; attribution here follows
the book's theorem statements and proofs.

[C2017] V. Chepoi. *Distance-Preserving Subgraphs of Johnson Graphs*.
Combinatorica 37 (2017), 1039--1055.
DOI: [10.1007/s00493-016-3421-y](https://doi.org/10.1007/s00493-016-3421-y).
[Author version](https://arxiv.org/abs/1503.04047).

[P2018] D. Pálvölgyi. *Weak embeddings of posets to the Boolean lattice*.
Discrete Mathematics & Theoretical Computer Science 20(1) (2018), article 7.
DOI: [10.23638/DMTCS-20-1-7](https://doi.org/10.23638/DMTCS-20-1-7).
Theorem 7. This is also [Palvolgyi2018] in the retained references below.

# Appendix R. Cubical lifting, symbol reuse and simultaneous optima

This appendix develops induced Johnson rank, symbol reuse, and incompatible pointwise optima. Its local Parts I--IV contain the cubical lifting theorem, the three-layer representation classification, the tree benchmark, and verification examples. Statements in this appendix use its local numbering. Parts G and T give the complete unit-scale classification and tree compatibility criterion; Part E gives the all-tree asymptotic extremum. Other general resource optimizations remain outside the stated results.

## Abstract

Induced Johnson representations preserve adjacency but can compress graph distances and reuse ground symbols. We study three different resources: set rank, ground-set size, and the loss incurred when one representation must serve every vertex pair. For a finite connected triangle-free graph whose filled-square complex is simply connected, we prove a rank-preserving lift from every induced Johnson representation to an induced Hamming representation. For every finite median graph $G$, this yields
$$
j(G)=\operatorname{Cdim}(G)=\chi(\mathcal C(G)),
$$
where $\mathcal C(G)$ is the full hyperplane contact graph, including osculation.

For the order-ideal graph of $A_r\oplus B_s\oplus C_t$, a three-layer ordinal sum of nonempty antichains, we classify all representations through two partial matchings. A one-element middle layer forbids alternating cycles; a larger middle layer permits them. With $c=s+\max(r,t)$, the complete ambient feasibility condition is $k\ge c$, $N-k\ge c$, with the sole extra constraint $N\ge2c+1$ when $s=1$ and $r=t$. We also determine every pointwise minimum Johnson distance.

The pointwise minima need not form a metric: their triangle-inequality defect has no universal finite multiplicative bound, even on these finite median graphs. For $G_m=G(2m,1,m)$, we determine the exact best simultaneous realization factor
$$
\inf_\phi\max_{x\ne y}\frac{d_\phi(x,y)}{\delta_{G_m}(x,y)}
=\frac{1+\lfloor(4m+1)/3\rfloor}{2}.
$$
The optimum is attained at both minimum rank and minimum ground-set size. A supplementary double-star classification shows that simultaneous incompatibility can also occur when the pointwise optimum is a genuine metric: for the double-star with $p,q\ge1$ private leaves at its two centers, the best factor is one if $\max(p,q)\le2$, and $3/2$ otherwise. The underlying all-tree pointwise formula is explicitly attributed as a direct consequence of old constructions. The arguments distinguish the new necessary-condition bridge and symbol-reuse analysis from inherited Hamming-labeling, cubical-geometry, and Johnson-snake results. This is a written research manuscript with exact finite diagnostics; it makes no claim of Lean verification, external peer review, or certified global priority.

## 1. Origin, question, and contribution boundaries

Appendix O proves the Cartesian-product decomposition, a quadratic-size universal-distance witness, the minimum-rank formula for order-ideal graphs, and the height-two criterion for rigidity of every representation. Appendix R.A below lists these statements for reference. The present appendix develops the additional representation and simultaneous-distance questions.

The general ground-set question for order-ideal graphs motivates the distinction between three optimizations. First minimize the cardinality of every representing set, allowing the alphabet to grow. Next minimize the alphabet, allowing the rank to vary. Finally compare the optimum for each pair of vertices, chosen separately, with the best performance of one representation on all pairs. These quantities can respond differently to symbol reuse.

The pointwise convention follows Naimi and Shaw [NS2012, §3]: the minimum over representations is taken separately for each pair before the maximum over pairs. Their Proposition 7 already supplies the upper construction for Cartesian products. Their question about unbounded JIS diameter is genuine, but this paper does not claim historical first resolution: Pálvölgyi [Palvolgyi2018, Observation 15] contains an earlier related distance-preservation assertion, with an ambiguity between weak and induced embeddings that must be considered in any priority claim.

The Hamming side also has substantial prior structure. Klavžar and Peterin [KP2005, Theorem 3.3] characterize induced Hamming embeddings by edge labels, and Milanič, Muršič and Mydlarz [MMM2017, Theorem 4 and Lemma 10] give minimum-dimension and cut-vertex tools. In particular, the Hamming rank of three glued cubes is not claimed new. The Johnson lower-bound bridge treats all representations, including ground-symbol reuse; the three-layer analysis then determines joint rank/corank feasibility and distances that Hamming rank alone does not determine.

The covering viewpoint behind the transport is also established. Chen, Ghorbani and Wong [CGW2013, §4.4] partition ordered distinct-symbol tuples by their underlying sets, with a unique adjacent lift into each adjacent fiber and Johnson quotient adjacency. Yin, Feng, Zhou and Guo [YFZG2021] explicitly identify the arrangement graph as a normal cover of the Johnson graph in their official abstract; that source was accessible here only at abstract and metadata level. We do not claim the cover or generic path lifting as new. Part I verifies the square relations and the preservation of inducedness under the stated hypotheses. Likewise, decomposing a partial permutation into paths and cycles is standard [CGW2013, §2.1]; Part II uses that tool to classify all allowed Johnson symbol-sharing patterns of the specified graphs.

General ground-set optimization is not solved here. For a chain poset its ideal graph is a path, and fixed-rank ground optimization is an inverse Johnson-snake problem, already connected to simplicial-complex diameter in [CriadoSantos2017]. The 2026 results [PRS2026; GPRS2026] give much stronger fixed-rank results than the elementary prefix construction. We use none of those inherited path bounds as a new theorem.

For trees, the pointwise formula in Part III follows directly from the cycle and leaf-extension constructions of [NS2012, Propositions 4-5]; it is a benchmark rather than an independently new method. A Johnson family of diameter at most two is a $(k-2)$-intersecting family. The complete intersection theorem [AK1997] addresses the maximum cardinality and extremal structure of such families for fixed ambient parameters. Here the compatibility question instead fixes an induced graph and its exact adjacency pattern while allowing the host to vary; that cardinality theorem alone does not decide the double-star threshold.

### Reading route

Part I proves the general lifting and median-rank theorems. Part II gives a self-contained classification and optimization for three layers. Part III separates metricity from simultaneous realizability using trees. Part IV explains the numerical checks and novelty boundaries. Readers mainly interested in the distinction between pairwise and simultaneous optima may start with Part II, §§4-6, followed by the double-star theorem in Part III.

## Appendix R — Part I. Rank and cubical contact colourings

### M1. Definitions and inherited cubical facts

Write J(U,k) for the graph of the k-element subsets of a finite set U, adjacent when their set difference has size one. Let j(G) be the minimum k for an induced embedding of G into some J(U,k), with U unrestricted. Let Cdim(G) be the minimum number of factors in a Cartesian product of finite complete graphs into which G embeds as an induced subgraph. Set either parameter to infinity if its corresponding representation does not exist. We allow a one-vertex factor, which can always be deleted. This is the minimum Cartesian dimension, not the different maximum-irreducible parameter sometimes called Hdim.

A median graph is a graph in which the three pairwise intervals of every triple of vertices have a unique common vertex. We use the following standard median-graph structure, from Chepoi [Chepoi2000, Theorem 6.1 and §6.2] and Bénéteau et al. [BCCTV2020, §3 of the full version]:

1. The graph is bipartite. Its edges are partitioned into hyperplanes: two edges belong to the same hyperplane exactly when they can be joined by a succession of opposite edges in squares.
2. Removing the edges of one hyperplane separates the graph into two convex halfspaces. A geodesic crosses each hyperplane at most once. Consequently every hyperplane crossed by a geodesic separates its endpoints.
3. The square complex obtained by filling every four-cycle is simply connected. Equivalently, walks with the same endpoints are related by insertion/deletion of backtracks and replacements of two adjacent sides of a square by the other two sides. This also follows from the standard CAT(0) cubical realization of median graphs; cells of dimension at least three do not change the fundamental group of the two-skeleton.

The contact graph C(G) has one vertex for each hyperplane. Two distinct hyperplanes are adjacent if some edge of one and some edge of the other share a vertex. This includes crossing and osculating hyperplanes. The empty contact graph of a singleton has chromatic number zero.

### M2. The local transport lemma

**Lemma M2.1 (square transport).** In an induced four-cycle of a Johnson graph, orient two opposite edges in the same direction around the corresponding square coordinate. Their ordered removed/added symbol pairs agree. The two edges leaving any fixed corner have disjoint two-symbol supports.

**Proof.** Let X and Y be the opposite k-sets. They are distinct and nonadjacent but have a common neighbour, hence |X\Y|=2. Write X=D∪{a1,a2}, Y=D∪{b1,b2}, with the four displayed symbols distinct and outside D. If W is a common neighbour, then

$$
2(k-1)=|W\cap X|+|W\cap Y|\le k+|W\cap D|.
$$

It follows that D⊆W. The other two symbols of W are one a and one b. The two common neighbours used by the induced square are nonadjacent, so they choose complementary a indices and complementary b indices. Reading the four edges proves both assertions. The argument includes k=2; k<2 has no induced square. ∎

For an oriented edge xy of an induced Johnson representation S, define the **transport bijection** τ_xy:S(x)→S(y): it fixes S(x)∩S(y) and sends the unique removed symbol to the unique added symbol. The reverse edge gives the inverse bijection. Lemma M2.1 says that the two length-two transports across an induced square agree: the two disjoint replacements commute.

**Lemma M2.2 (global labelled transport).** Suppose G is triangle-free and its filled-square complex is simply connected. For every induced Johnson representation of rank k, choose a bijection from {1,…,k} to S(o) at one vertex o. Transporting these k labels along any walk from o to v yields a well-defined bijection t_v:{1,…,k}→S(v), independent of the walk.

**Proof.** Backtracks have identity transport. Every four-cycle in a triangle-free graph is induced, and the induced representation preserves this property, so square replacements preserve transport by Lemma M2.1. The walk-equivalence assumption therefore proves independence. The transports are bijections, so each t_v is a bijection. ∎

The assertion is about transported labels, not about permanently assigning a colour to each ground symbol. The same ground symbol can carry different transported labels at different vertices. No global fixed-colour assumption on symbols is used.

### M3. A Johnson-to-Hamming lifting theorem

**Theorem M3.1 (rank-preserving lift).** If G is triangle-free and its filled-square complex is simply connected, then

$$
j(G)=\operatorname{Cdim}(G).
$$

The equality uses the infinity convention: a representation of either kind exists if and only if one of the other kind exists, and their minimum ranks then agree. More precisely, every given rank-k induced Johnson representation has an induced Hamming representation with k coordinates, obtained by transporting labels as above. The square-complex hypothesis alone does not assert representability; K2,3 is an example where both parameters are infinite.

**Proof.** Define h(v)=(t_v(1),…,t_v(k)). These tuples lie in U^k. If xy is an edge, exactly the label carried by the removed symbol changes its coordinate, so h(x),h(y) are Hamming-adjacent. If h(x)=h(y), their underlying sets agree, and injectivity of S gives x=y. If two distinct tuples differ in exactly one coordinate, their underlying k-sets also differ in exactly one symbol: all common coordinates agree and the coordinate values in each individual tuple are distinct. Inducedness of S then gives xy∈E(G). Thus h is induced and Cdim(G)≤k.

Conversely, an induced Hamming representation h(v)=(h_1(v),…,h_q(v)) gives the rank-q Johnson representation S(v)={(i,h_i(v)):1≤i≤q}. Coordinates use disjoint tagged alphabets, so the Johnson distance is exactly the Hamming distance. This direction holds for every graph. Taking minima proves the claim. ∎

This is a lifting statement for the given representation. It neither preserves the original ground-set size nor asserts that every graph with an induced Johnson representation has one in a Hamming graph of the same rank. For instance, an induced C5 occurs at rank two in a Johnson graph, while C5 has no induced Hamming representation: in an induced cycle consecutive edges must change different coordinates, each used coordinate must occur at least twice, and a five-cycle cannot satisfy these two requirements (the only possible multiplicity pattern is 3+2, which forces consecutive occurrences of the more frequent coordinate).

### M4. Exact rank of every finite median graph

**Theorem M4.1 (contact-rank identity).** For every finite connected median graph,

$$
j(G)=\operatorname{Cdim}(G)=\chi(\mathcal C(G)).
$$

In particular, if G has an induced representation in J(U,k), then both k and |U|-k are at least χ(C(G)).

**Proof: lower bound.** Start with a rank-k Johnson representation and the transported labels of Lemma M2.2. Label an edge by the transported label of its moving symbol. Opposite sides of a square have the same label: the other replacement has disjoint support and therefore does not move that label. The label is constant on each hyperplane by the definition of the edge equivalence classes.

Distinct incident edges have different labels. Indeed, orient them away from their common vertex x. Their other endpoints y,z are distinct and nonadjacent, since G is bipartite. If both edges removed the same symbol, S(y),S(z) would differ by one symbol (or would coincide), contradicting inducedness and injectivity. Their removed symbols in S(x) are therefore different and carry different transported labels. Thus this is a proper k-colouring of C(G), and χ(C(G))≤k.

**Proof: upper bound.** Properly colour the hyperplanes by {1,…,q}, q=χ(C(G)). For each colour i, remove all edges whose hyperplane has colour i, and let K_i(v) be the connected component of v in the resulting graph. Map v to the q-tuple (K_1(v),…,K_q(v)). An edge of colour i keeps every component coordinate except i unchanged. Its endpoints are separated by its own hyperplane, whose entire edge class has been removed, so its ith coordinates differ.

For two vertices at graph distance at least two, choose a geodesic. Its first two edges belong to distinct hyperplanes, because a geodesic never repeats a hyperplane. These edges meet, so their two hyperplanes have different colours i,j. Both hyperplanes separate the endpoints by the median halfspace property. Removing all edges of colour i still removes the entire first separating hyperplane, so the endpoints lie in different ith components; the same argument applies to j. Hence their tuples differ in at least two coordinates. An edge already differs in one coordinate, so the map is injective and induced. It is a Hamming representation in q coordinates. Theorem M3.1, or the tagged-alphabet construction directly, completes the equality.

Finally U\S(v) is an induced Johnson representation of rank |U|-k. Applying the lower bound to it proves the corank assertion. ∎

**Effective content.** Given a contact colouring, the upper construction needs only connected components of explicitly deleted edge sets. Given an actual Johnson representation, breadth-first transport reconstructs the colouring; checking transport on every edge verifies it. The theorem reduces rank minimization to contact-graph colouring; it does not assert that finding a minimum colouring is polynomial-time.

### M5. Relation to the inherited order-ideal result

For a finite poset P, its order-ideal graph G_P is median. Its hyperplanes are the elements of P. Two elements have incident edges exactly when they are incomparable or form a cover relation. For incomparable p,q, take the ideal of their strict predecessors and use the two addition edges. For a cover p⋖q, take the ideal consisting of all strict predecessors of q, and use deletion of p and addition of q. Conversely, two simultaneous additions or deletions correspond to incomparable elements; simultaneous deletion of p and addition of q implies either incomparability or p⋖q, because an intermediate element would prevent p from being maximal or q from being addable.

Thus C(G_P) is the cover-incomparability graph. If Q is the order on P obtained by retaining precisely the strict non-cover comparabilities, C(G_P) is the incomparability graph of Q. A proper colouring is a partition into Q-chains, and Dilworth's theorem gives χ(C(G_P))=width(Q). Theorem M4.1 recovers the formula j(G_P)=width(Q) proved in Appendix O, with a proof that applies to arbitrary median graphs rather than only distributive lattices.

The rank formula for the particular three-block family below also follows from the earlier Hamming cut-vertex theorem. Its use here is a deduction and comparison, not a claim that the Hamming formula itself is new. The later ground-set and pointwise-distance theorems require the separate symbol-reuse analysis.

### M6. Inherited bounded-degree consequences and precise scope

By Chepoi [Chepoi2012, Proposition 1], for every positive integer R there is a finite median graph of maximum degree eight whose contact graph has chromatic number at least R. Theorem M4.1 therefore gives finite median graphs of maximum degree eight with arbitrarily large j(G), and every Johnson host for such a graph requires at least 2j(G) ground symbols. This transfers an existing construction; the construction and its contact-chromatic growth are not new results of this continuation. No uncorrected two-dimensional colour bound is used. In particular, the 2026 correction to Chepoi-Hagen's earlier contact-colouring theorem requires an extra no-five-cycle link/crossing hypothesis for its first theorem.

The proof above is independent of any such numerical bound or example. The exact ground-set optimization for all median graphs, and a general formula for their pointwise minimum Johnson distances, are not claimed solved here.


## Appendix R — Part II. Three layers and symbol reuse

### 0. Scope and notation

For positive integers `r,s,t`, let

$$
P=A_r\oplus B_s\oplus C_t
$$

be the ordinal sum of antichains of the indicated sizes. Thus every element in an earlier layer is below every element in a later layer, and no two distinct elements of the same layer are comparable. Its order-ideal graph `G(r,s,t)` is a chain of three cubes: `Q_r`, `Q_s`, `Q_t`, consecutive cubes sharing just the indicated antipodal corner. Write its vertices as

$$
a(I)\quad(I\subseteq[r]),\qquad
b(J)\quad(J\subseteq[s]),\qquad
c(K)\quad(K\subseteq[t]),
$$

with `a([r])=b(∅)` and `b([s])=c(∅)`.

A representation is an injective map of the vertices to the `k`-subsets of an `N`-element universe, with adjacency if and only if the sets differ by one deletion and one addition. Its distance is

$$
d_\phi(x,y)=|\phi(x)\setminus\phi(y)|.
$$

The pointwise optimum is `δ(x,y)=min_φ d_φ(x,y)`, over all finite induced Johnson representations and all ambient parameters. The representation attaining this minimum may depend on the pair. The JIS diameter is `D_JIS=max_{x,y}δ(x,y)`. Set

$$
M=r+s+t,\qquad m=\min(r,t),\qquad c=s+\max(r,t)=M-m.
$$

The ground set is allowed to contain symbols never used by any image; adding them is the ordinary inclusion into a larger Johnson graph. Adding a symbol to every image raises the rank by one. Neither operation changes distances or inducedness.

### 1. Two local lemmas

**Lemma 1 (induced-cube labels).** In any induced Johnson representation of `Q_d`, every forward edge in the same cube direction has the same ordered replacement label. The `d` two-symbol supports are pairwise disjoint. Consequently the representation is a common constant set together with one selected symbol from each of `d` independent pairs, and it preserves every Hamming distance.

**Proof.** In an induced square, the two same-direction opposite edges have the same ordered label; the two directions have disjoint supports. This is the four-cycle lemma in Appendix O, Section 2, and also follows directly by writing the two opposite sets as `D∪{p,q}` and `D∪{u,v}`. Propagate a direction through the cube's squares to the origin. At the origin, the `d` far endpoints of its edges are pairwise nonadjacent. Two such edges cannot delete the same symbol or add the same symbol, since their far endpoints would then be adjacent (or equal). Deleted and added symbols lie on opposite sides of the origin set and so cannot overlap crosswise. Hence the supports are pairwise disjoint. Following any coordinate path gives the asserted representation and distance formula. The argument covers `d=1` without squares. ∎

**Lemma 2 (nonadjacent two-step supports).** If two edges from a common vertex have distinct, nonadjacent far endpoints, their ordered replacement supports are disjoint.

**Proof.** Write the two far sets as `X-p+q` and `X-u+v`. If `p=u`, their distance is one unless `q=v`, in which case they coincide. Both possibilities are excluded. The same applies to `q=v`; cross overlaps are impossible because `p,u∈X` and `q,v∉X`. ∎

### 2. Complete normal form

Apply Lemma 1 separately to the three cubes. Name their forward labels

$$
A_i:a_i\longmapsto b_i,\qquad
B_j:x_j\longmapsto y_j,\qquad
C_\ell:p_\ell\longmapsto q_\ell.
$$

Within each layer all supports are disjoint. At the first junction every reverse `A_i` edge and every forward `B_j` edge have nonadjacent far endpoints. At the second junction the same holds for reverse `B_j` and forward `C_ℓ`. Lemma 2 proves that **every B support is disjoint from every A or C support**.

At the start of the C cube, each `b_i` is present and each `a_i` is absent. Therefore any overlap of a C label with an A label is of one of exactly two forms:

$$
p_\ell=b_{\alpha(\ell)},\qquad
q_\ell=a_{\beta(\ell)}.
$$

Here `α` and `β` are partial injections from `[t]` to `[r]`. An undefined value of `α` means a fresh deletion symbol `p_ℓ`; an undefined value of `β` means a fresh addition symbol `q_ℓ`. All fresh symbols are distinct, and none belongs to any other layer support. Symbols outside all supports are constant on the whole connected graph and can be divided into always-present and never-present padding.

Conversely, choose any such partial injections. Use disjoint A pairs, disjoint B pairs, and the stipulated fresh C symbols. The initial set consists of

$$
\{a_1,\dots,a_r\}\cup\{x_1,\dots,x_s\}
\cup\{p_\ell:\alpha(\ell)\text{ is undefined}\}.
$$

Executing the subset of replacements specified by an ideal defines all three cubes. Every operation is legal and all images have the same cardinality. Every pair within one cube or in consecutive cubes has exactly its graph distance, because the corresponding supports are disjoint. In particular, the only remaining possible false edges are between the A cube and the C cube.

Let `H` be the two-edge-coloured multigraph with the A pairs and C pairs as its edges. Treat the A edge as `b_i--a_i` and the C edge as `p_ℓ--q_ℓ`, so both go from a symbol present at the start of C to one absent there. The two colours are matchings. Hence each component is an alternating path or an alternating even cycle; a common A/C pair is a two-edge cycle with parallel coloured edges. Equivalently, a cycle exists precisely when the partial injection

$$
\alpha(\ell)\longmapsto\beta(\ell)
$$

on A indices has a directed cycle (only terms with both values defined are included).

**Normal-form theorem.** Up to relabelling ground symbols and adding constant padding, every induced Johnson representation of `G(r,s,t)` is obtained by the construction above, with the following exact legality condition:

* if `s≥2`, there is no additional condition on `α,β`;
* if `s=1`, `H` must contain no alternating cycle.

**Proof of the final condition.** Fix an A vertex `a(I)` and C vertex `c(K)`. Put `E=[r]\I`. After suppressing the independent B symbols, the A vertex is obtained from the common reference state (A complete) by reversing the A edges in `E`, whereas the C vertex is obtained by applying the C edges in `K`. These two residual sets coincide exactly when their deleted endpoint sets coincide and their added endpoint sets coincide. At every used symbol this means one selected A edge and one selected C edge are incident; therefore their selected edges are a nonempty union of alternating cycles, unless `E=K=∅`.

The full A and C images differ in all `s` independent B coordinates. When `s≥2`, their distance is already at least two, so they can create neither collisions nor false edges. When `s=1`, a residual equality gives distance one. The equality with `E=K=∅` is exactly the genuine B edge; every other residual equality is a false edge. Thus legality is precisely the absence of alternating cycles. Conversely, every alternating cycle supplies a nonempty choice of `E,K` and hence a false edge. This proves necessity and sufficiency. ∎

This is a classification of **all** representations, not merely of the chain-prefix construction in Appendix O.

### 3. Full ambient feasibility region

Let `u=|dom α|`, `v=|dom β|`. In the support-only normal form the initial rank and corank are

$$
k_0=M-u,\qquad N_0-k_0=M-v.
$$

Indeed the initial set has `r+s` A/B source symbols and `t-u` fresh C source symbols. Its complement among the active symbols has `r+s` A/B target symbols and `t-v` fresh C targets. Thus `u,v≤m` imply `k_0≥c` and `N_0-k_0≥c`. Constant padding only increases these two quantities independently.

**Theorem R.A (all ambient parameters).** For integers `N,k`, `G(r,s,t)` has an induced representation in `J(N,k)` if and only if

$$
k\ge c,\qquad N-k\ge c,
$$

except that when `s=1` and `r=t`, one must additionally have

$$
N\ge2c+1.
$$

Consequently the minimum universe size is

$$
N_{\min}=2(s+\max(r,t))+\mathbf 1_{\{s=1,\ r=t\}}.
$$

**Necessity.** The rank and corank bounds follow above. In the exceptional case `r=t=m`, equality `N=2c` forces no padding and `u=v=m`. Every vertex of `H` then has one A edge and one C edge. The finite nonempty graph is a union of alternating cycles, which is forbidden when `s=1`.

**Sufficiency and precise padding.**

1. Suppose `s≥2`. Match every endpoint in the smaller layer to the corresponding opposite endpoint in the larger layer. This gives `u=v=m`; cycles are permitted. The base embedding has `(k_0,N_0-k_0)=(c,c)`.
2. Suppose `s=1` and `r>t`. Index from zero. Set `α(j)=j` and `β(j)=j+1` for `0≤j< t`. The requirement `r≥t+1` ensures these are defined A indices. Its alternating graph is a path through `t+1` A edges and the `t` C edges, together with the remaining isolated A edges. It has no cycle and `u=v=t`, so again its rank and corank are `(c,c)`. The case `t>r` follows by reversing the three-cube chain, which is a graph isomorphism `G(r,1,t)≅G(t,1,r)` and does not change any ambient parameter.
3. Suppose `s=1` and `r=t=m`. Set `α(j)=j` for all `0≤j< m`; set `β(j)=j+1` for `j< m-1`, leaving `β(m-1)` undefined. This is one alternating path, with `u=m`, `v=m-1`; its rank and corank are `(c,c+1)`. Taking set complements in its `2c+1`-element universe gives `(c+1,c)`.

In cases 1-2, add `k-c` always-present symbols and `N-k-c` never-present symbols. In case 3, if `k=c`, start with `(c,c+1)`; otherwise start with `(c+1,c)`. The displayed inequalities ensure the required two padding counts are nonnegative. This proves the entire feasible region, not only its minimum. ∎

#### Classification at the minimum universe

The normal form also classifies all optimal active embeddings under ground relabelling and independent coordinate permutations of the three cubes (preserving their indicated junctions).

* For `s≥2,r=t=m`, the alternating graph is a disjoint union of cycles. Its multiset of half-cycle lengths is an integer partition of `m`; every such partition occurs, including one-element parts (parallel A/C pairs).
* For `s≥2,r>t`, there are exactly `r-t` alternating paths, each with one more A than C edge, and any number of alternating cycles. If a path has `q` C edges it has `q+1` A edges; a cycle has equally many of each. The multiset of these component sizes, with the C counts summing to `t`, gives exactly the optimal forms. Reverse the roles when `t>r`.
* For `s=1,r≠t`, the previous description holds with no cycles. Thus the smaller-layer count is distributed among `|r-t|` alternating majority-colour paths.
* For `s=1,r=t=m`, the optimal universe has one extra symbol and the alternating graph is a single path with `m` edges of each colour. Its two orientations correspond to the ranks `c` and `c+1`; they are interchanged by complementation.

For example, in the nonexceptional cases optimality forces `u=v=m` and no padding. If `r>t`, every C endpoint then lies in an A edge. Every path consequently starts and ends with an A edge, while each cycle has balanced colour counts. The edge-count difference forces exactly `r-t` paths. In the exceptional case optimality forces `(u,v)=(m,m-1)` or the reverse; the graph has `2m` edges, `2m+1` vertices, and no cycles, hence it has exactly one component. These observations prove the classification statements.

### 4. All pointwise minimum distances

For a fixed normal form put `E=[r]\I`, and define

$$
u_{E,K}=|\{\ell\in K:\alpha(\ell)\in E\}|,
\qquad
v_{E,K}=|\{\ell\in K:\beta(\ell)\in E\}|.
$$

Undefined values do not count. Writing `a=|E|` and `b=|K|`, comparison of the two residual deletion sets and the two residual addition sets gives the exact formula

$$
d_\phi(a(I),c(K))=s+a+b-u_{E,K}-v_{E,K}.\tag{4.1}
$$

The independent B coordinates contribute `s`; the residual symmetric difference has size `2(a+b-u-v)`. This derivation remains valid in the presence of padding, which cancels from every distance.

**Theorem R.B (pointwise optimum).** Pairs in one cube or in two consecutive cubes have the same distance in every representation:

$$
\begin{aligned}
\delta(a(I),a(I'))&=|I\triangle I'|,\\
\delta(b(J),b(J'))&=|J\triangle J'|,\\
\delta(c(K),c(K'))&=|K\triangle K'|,\\
\delta(a(I),b(J))&=r-|I|+|J|,\\
\delta(b(J),c(K))&=s-|J|+|K|.
\end{aligned}
$$

For the remaining pairs, with `a=r-|I|` and `b=|K|`,

$$
\delta(a(I),c(K))=
\begin{cases}
2,&s=1,\ a=b>0,\\
s+|a-b|,&\text{otherwise}.
\end{cases}\tag{4.2}
$$

**Proof.** The first five statements follow from disjoint supports and Lemma 1. For (4.2), both selected overlap counts in (4.1) are at most `min(a,b)`, giving `s+|a-b|`. If `s=1,a=b>0`, reaching both maxima would give a nonempty union of alternating cycles on the selected edges, which is forbidden. Thus one overlap is lost and the lower bound improves from one to two.

For attainability, build the selected A/C edges first and assign all unselected coordinates completely fresh symbols. If `s≥2`, match both endpoint sets of the smaller selected layer fully into the larger; this gives `u=v=min(a,b)`. If `s=1,a≠b`, use alternating majority-colour paths, as in the sufficiency proof of Theorem R.A, to achieve the same two overlap counts without cycles. If `s=1,a=b>0`, use one even alternating path with overlap counts `(a,a-1)`; the distance is two. If `a=b=0`, the pair consists of the two opposite junctions of the B cube. They are adjacent exactly when `s=1`. This proves every case and also shows that each minimum is actually attained. ∎

**Corollary.** `D_JIS(G(r,s,t))=c=s+max(r,t)`, equal here to the minimum Johnson rank.

**Proof.** The consecutive-cube pairs include distances `r+s` and `s+t`, so `D_JIS≥c`. Every within/consecutive-cube distance is at most `c`. The remaining distances are bounded by `s+max(r,t)`; the exceptional value two is also at most `c`, since all layer sizes are positive. ∎

Theorem R.B does **not** supply one representation simultaneously attaining all pairs. The next result shows this distinction is essential.

### 5. Unbounded failure of every constant triangle inequality

Take `G_m=G(2m,1,m)` with `m≥3`. Partition the A coordinates into disjoint `E_1,E_2`, each of size `m`, and let `z=c([m])`. Set `x_i=a([2m]\E_i)`. Theorem R.B gives

$$
\delta(x_1,x_2)=2m,\qquad
\delta(x_1,z)=\delta(x_2,z)=2.
$$

Thus

$$
\frac{\delta(x_1,x_2)}{\delta(x_1,z)+\delta(z,x_2)}=\frac m2\to\infty.
$$

The pointwise-minimum JIS distance is therefore not a metric and does not satisfy a quasi-triangle inequality with any universal finite multiplicative constant, even on this explicit family of finite median graphs. In particular no one embedding attains all pointwise minima on these examples. This conclusion concerns `δ`, not the Johnson distance of any fixed embedding, which remains a genuine metric.

### 6. Exact optimum simultaneous realization factor

For any finite JIS graph with at least two vertices define

$$
\Lambda(G)=\inf_\phi\ \max_{x\ne y}
\frac{d_\phi(x,y)}{\delta_G(x,y)},
$$

with unrestricted finite Johnson hosts. All denominators are positive. Every ratio is at least one.

**Theorem R.C.** For `G_m=G(2m,1,m)` and every integer `m≥1`,

$$
\boxed{\Lambda(G_m)=\frac{1+\lfloor(4m+1)/3\rfloor}{2}.}
$$

The infimum is attained by an embedding with the **minimum universe size `4m+2` and minimum rank `2m+1`**.

**Universal lower bound.** In any normal form, the `b` selected C labels involve at most `2b` A coordinates in their supports. Hence, whenever `a+2b≤2m`, choose `a` other A coordinates as `E`. In (4.1) both overlaps vanish, so the represented distance of this cross-layer pair is `1+a+b`.

First choose `a=b=floor(2m/3)`. When this integer is positive, Theorem R.B gives denominator two, so

$$
\Lambda\ge\lfloor2m/3\rfloor+\tfrac12.
$$

Second choose `b=floor((2m-1)/3)` and `a=b+1`. The inequality `a+2b≤2m` holds and the denominator is again two, giving

$$
\Lambda\ge\lfloor(2m-1)/3\rfloor+1.
$$

For `m=1` the second lower bound is one. For the three residues of `m` modulo three, the maximum of the applicable bounds is exactly `(1+floor((4m+1)/3))/2`.

**Attaining embedding.** Use A labels `a_i→b_i`, `1≤i≤2m`, and an independent B label. Set

$$
C_j:b_j\longmapsto a_{m+j},\qquad 1\le j\le m.
$$

The A/C graph consists of `m` disjoint alternating paths of type A-C-A, so the embedding is legal. It has rank and corank `2m+1` and universe size `4m+2`, which Theorem R.A proves optimal.

For a cross-layer pair of sizes `(a,b)`, the selected C labels touch exactly `2b` distinct A coordinates. Therefore at least `max(0,a+2b-2m)` of them lie in `E`, and

$$
d_\phi\le1+a+b-\max(0,a+2b-2m)
=1+\min(a+b,2m-b).\tag{6.1}
$$

Write `q=floor((4m+1)/3)` and `L=(1+q)/2`. Pairs in one or consecutive cubes have factor one. The cross-layer pair of `δ=1` is the genuine B edge and also has factor one. If a cross-layer pair has `δ=2`, either `a=b>0` or `|a-b|=1`. Consequently (6.1) implies

$$
d_\phi\le1+\min(2b+1,2m-b)\le1+q,
$$

because the minimum is at most the weighted average

$$
\frac{(2b+1)+2(2m-b)}3=\frac{4m+1}3
$$

and is an integer. Its ratio is at most `L`. Finally, if `δ≥3`, every represented distance is at most the rank `2m+1`, and

$$
\frac{d_\phi}{\delta}\le\frac{2m+1}3\le L.
$$

The last inequality follows directly by considering `m` modulo three (or from `q≥(4m-1)/3`). This proves the upper bound matching the universal lower bound. ∎



## Appendix R — Part III. Trees and simultaneous compatibility

### 1. Definitions and attribution

For a finite JIS graph `G`, an induced Johnson representation `φ` assigns distinct equal-size finite sets to vertices, with adjacency equivalent to distance one, where

$$
d_\phi(u,v)=|\phi(u)\setminus\phi(v)|.
$$

Define the pointwise optimum `δ_G` for every pair of vertices, including the one-vertex case. Define the joint ratio `Λ(G)` only when `|V(G)|≥2`:

$$
\delta_G(u,v)=\min_\phi d_\phi(u,v),\qquad
\Lambda(G)=\inf_\phi\max_{u\ne v}\frac{d_\phi(u,v)}{\delta_G(u,v)}.
$$

The host, rank, and ground-set size are unrestricted finite choices. Ratios are only formed for distinct vertices. A minimum for one pair need not use the same representation as another pair.

**Historical attribution.** The tree formula below is a direct consequence of Naimi-Shaw, *Induced subgraphs of Johnson graphs*, Involve 5 (2012), printed p. 29, Proposition 4 and the degree-one construction in Proposition 5. Their cycle representation uses consecutive two-element sets. Their leaf-extension construction pads every old image by one common new symbol and replaces that symbol by another new symbol for the added leaf, preserving every old pair distance. These ingredients already imply the tree benchmark. Neither the benchmark nor leaf extension is claimed as a new research tool.

Primary source: [Naimi--Shaw published text](https://msp.org/involve/2012/5-1/involve-v5-n1-p04-p.pdf), printed p. 29, Propositions 4-5.

### 2. Tree pointwise benchmark: explicit extension for any designated pair

**Proposition T1 (direct old-construction consequence).** For every finite nonempty tree `T` and all vertices `x,y`,

$$
\delta_T(x,y)=\min\{d_T(x,y),2\}.
$$

**Proof.** The lower bound is immediate: identical vertices have distance zero, adjacent vertices have distance one, and distinct nonadjacent vertices have distance at least two in every induced representation.

For the upper bound fix the unique `x-y` path

$$
p_0=x,p_1,\dots,p_\ell=y.
$$

Give `p_i` the consecutive pair `{i,i+1}`. Distinct consecutive vertices intersect in one symbol, and nonconsecutive vertices have disjoint pairs. Thus the path is induced and its Johnson distance is `min(|i-j|,2)`.

Here is a direct expression for extending this representation to the whole tree; it is equivalent to repeated distance-preserving leaf extension. Let `F` be the set of edges outside the chosen path. Give each `e∈F` its own new symbol pair `e^0,e^1`, disjoint from all other pairs and the path symbols. For any tree vertex `v`, let `p_{i(v)}` be the unique point at which the path from `v` first meets the chosen path, and let `B(v)⊆F` be the off-path edges on that connecting path. Define

$$
S_v=\{i(v),i(v)+1\}
\cup\{e^1:e\in B(v)\}
\cup\{e^0:e\in F\setminus B(v)\}.
$$

Every set has size `2+|F|`. Direct comparison of the disjoint symbol blocks gives

$$
|S_u\setminus S_v|
=\min\{|i(u)-i(v)|,2\}+|B(u)\triangle B(v)|.\tag{T1}
$$

The unique-path property of a tree gives

$$
d_T(u,v)=|i(u)-i(v)|+|B(u)\triangle B(v)|.
$$

For nonnegative integers `a,b`, the quantities `min(a,2)+b` and `a+b` are zero simultaneously and are one simultaneously. Thus the images are distinct and adjacency is preserved in both directions. For the designated pair `x,y`, both off-path edge sets are empty, so its distance is `min(ℓ,2)`. This also covers `x=y` by taking a single-vertex path. ∎

**Observation.** Unlike the three-cube counterexample, the function `δ_T` on a tree is a genuine metric: truncating a nonnegative metric at two preserves its triangle inequality. Nevertheless, the following family need not admit a single Johnson representation attaining it on all pairs.

### 3. Complete double-star compatibility threshold

For positive integers `p,q`, define the double-star `D_{p,q}` to have adjacent centers `s,t`, private leaves `l_1,…,l_p` adjacent only to `s`, and private leaves `r_1,…,r_q` adjacent only to `t`. Here “private” is in the specified double-star graph; the centers and leaves have no additional edges. Its ordinary diameter is three.

**Theorem T2.** For every `p,q≥1`,

$$
\boxed{\Lambda(D_{p,q})=
\begin{cases}
1,&\max(p,q)\le2,\\[2mm]
\tfrac32,&\max(p,q)\ge3.
\end{cases}}
$$

The value one is attained by restrictions of an explicit `J(6,3)` representation of `D_{2,2}`. In the second case, **every** induced Johnson representation has worst joint-to-pointwise ratio exactly `3/2`.

#### 3.1 Normalization of every representation

Fix any representation of common rank `k`. Write its central edge as

$$
S_s=S,\qquad S_t=T=(S\setminus\{a\})\cup\{b\},
\qquad a\in S,\ b\notin S.
$$

Write the leaf labels as

$$
S_{l_i}=S-c_i+d_i,\qquad
S_{r_j}=T-e_j+f_j.
$$

At center `s`, the far endpoints of the central edge and each private leaf edge are nonadjacent. Likewise the two distinct leaf endpoints are nonadjacent. The elementary disjoint-support lemma in Part II, §1 therefore gives

$$
c_i\in S\setminus\{a\},\qquad
d_i\notin S\cup\{b\},
$$

with the `c_i` distinct and the `d_i` distinct. Apply the same lemma at center `t`, whose reverse central edge is `b→a`, to get

$$
e_j\in S\setminus\{a\},\qquad
f_j\notin S\cup\{b\},
$$

with the `e_j` distinct and the `f_j` distinct. These restrictions are necessary in every ambient universe and at every rank, including arbitrary common padding.

Now compare a left and right leaf. The right set omits `a` and `e_j`, while the left set omits `c_i`; the new symbols are outside the base. Consequently

$$
d_\phi(l_i,r_j)
=3-\mathbf1_{\{c_i=e_j\}}-\mathbf1_{\{d_i=f_j\}}.\tag{T2}
$$

The two equalities **cannot both hold** in a valid representation: that would make two nonadjacent leaves have Johnson distance one. Thus a cross-leaf pair has distance two if and only if exactly one equality holds, and distance three if neither holds.

The equality pairs `c_i=e_j` form a matching in the complete bipartite graph on the left and right leaf indices, since each list is injective. The pairs `d_i=f_j` form another matching. In a valid representation these matchings are disjoint. Requiring every cross-leaf distance to be two is therefore exactly the requirement that two disjoint matchings cover every edge of `K_{p,q}`.

#### 3.2 Lower bound and impossibility

If `max(p,q)≥3`, a vertex on the opposite side of `K_{p,q}` has degree at least three. Two matchings can cover at most two of its incident edges. Some cross-leaf pair thus has neither equality in (T2), and its represented distance is three.

Proposition T1 gives `δ(l_i,r_j)=2`, so the worst ratio in any representation is at least `3/2`. Conversely, in any graph embedding every ambient distance is no larger than the length of a graph path joining the vertices: apply the triangle inequality along edges. Every pair in a double-star has graph distance at most three. Edges have ratio one, and all nonedges have pointwise optimum two by T1. Hence every representation has worst ratio at most `3/2`. This proves the second case, including the stronger universal statement.

#### 3.3 Attainment and all small boundaries

For `D_{2,2}`, use the following three-subsets of `{1,2,3,4,5,6}`:

| Vertex | Image |
|---|---|
| `s` | `{1,2,3}` |
| `t` | `{2,3,4}` |
| `l_1` | `{1,3,5}` |
| `l_2` | `{1,2,6}` |
| `r_1` | `{3,4,6}` |
| `r_2` | `{2,4,5}` |

All required edges have distance one. All other pairs have intersection of size one and therefore distance two. Equivalently, the deleted-symbol matching uses corresponding leaf indices and the added-symbol matching uses the transposed indices, covering all four edges of `K_{2,2}` exactly once.

Restrict this same embedding to the chosen private leaves to obtain `D_{1,1}`, `D_{1,2}`, and `D_{2,1}`. Every remaining pair still has its pointwise optimum; no extrapolation at the boundary is needed. A ratio below one is impossible by definition of `δ`. This proves the first case. ∎

### 4. Consequence and actual scope

The double-star theorem shows that simultaneous incompatibility can occur even when the pointwise optimum **does** satisfy the triangle inequality. The obstruction is representational: a common Johnson representation must satisfy a two-matching condition that the pairwise metric alone does not encode.

A direct induced-subgraph consequence is that any tree containing an induced `D_{1,3}` has `Λ≥3/2`, since T1 gives the same nonedge pointwise distances in the full tree and the restricted double-star. In particular this holds for every non-star tree with a vertex of degree at least four: choose a neighbor with a further neighbor, and three other neighbors of the high-degree vertex. A tree has no cross edges among the selected vertices, so they induce `D_{3,1}`.

The double-star argument alone does not characterize all trees with `Λ=1`; Part T provides that complete criterion. The exact value of `Λ` on an arbitrary tree is still not determined, while Part E gives the sharp worst-case asymptotic law. The all-tree pointwise benchmark is inherited; this subsection establishes the exact double-star threshold.



## Appendix R — Part IV. Verification, boundaries, and product/order-ideal results

### V1. Exact reproducible diagnostics

The accompanying programs use integers, finite sets, and exact rational arithmetic. They are counterexample-oriented checks of the proofs, not finite substitutes for the general arguments.

The median checker examines every nonempty induced subset of $Q_3$, every nonempty induced subset of $J(5,2)$, 600 deterministically seeded subsets of $J(6,3)$, and three Cartesian grids. It independently tests the median property from graph distances, reconstructs square-equivalence classes and their contact graph, finds an exact coloring, and checks the component-coordinate embedding. For actual Johnson subsets it propagates labels across all graph edges and checks the absence of transport inconsistency. The nontrivial transport around an induced $C_5$ is detected as a boundary case. In total, 446 qualifying median cases and 2,915 pair comparisons pass.

The three-layer checker builds actual image sets for all pairs of partial injections for $1\le r,t\le3$ and $s\in\{1,2\}$. It checks injectivity and every ideal-graph adjacency directly from sets. Among 3,194 models, 2,618 are legal and 576 are correctly rejected by the cycle criterion. It checks 6,388 rank/corank equalities, 140,444 cross-distance identities, 392 pointwise minima, and 18 ground-set/diameter instances. For the simultaneous factor it independently minimizes exact ratios over the finite normal forms for $m=1,2$, and checks the explicit optimal construction for $m=1,\ldots,5$ against every pair.

The finite normal forms include all sharing patterns at those layer sizes; unused and common-symbol padding does not affect distances and cannot improve ground minima. A separate tree checker covers all 1,442 labelled trees through six vertices, 29,273 designated pairs including diagonals, and 428,007 pair comparisons for both inducedness and the explicit distance formula. Its double-star portion checks 56,868 normal forms for $1\le p,q\le4$, of which 37,348 are legal and 19,520 correctly rejected, with 2,415,964 pair comparisons and sixteen exact factor optima. The programs test only the stated finite ranges. Written proofs establish the parameter-uniform statements. Script hashes and full outputs accompany this manuscript.

### V2. Three concrete examples

For $r=s=t=1$, the graph is a four-vertex path. It needs five ground symbols and has the rank-two representation
$$
\{1,2\}\longrightarrow\{2,3\}\longrightarrow\{3,4\}\longrightarrow\{4,5\}.
$$
Four symbols would force an alternating cycle and an unwanted adjacency.

For $r=s=t=2$, the minimum rank is four and the minimum ground size is eight. Three squares can be represented consecutively by
$$
\begin{aligned}
A:&\quad1256,\ 2356,\ 1456,\ 3456,\\
B:&\quad3456,\ 3467,\ 3458,\ 3478,\\
C:&\quad3478,\ 1478,\ 2378,\ 1278.
\end{aligned}
$$
Each digit string denotes a set. In each row the order is the empty subset, the first singleton, the second singleton, and the full subset; it is not a four-step path. Adjacent rows share their junction. There are ten distinct vertices. The first and last sets have Johnson distance two, although the original graph distance is six.

For $m=2$, use A replacements $1\to5,2\to6,3\to7,4\to8$, the B replacement $9\to10$, and C replacements $5\to3,6\to4$, starting at $\{1,2,3,4,9\}$. The resulting twenty-vertex graph is represented at minimum rank five and minimum ground size ten. Its best simultaneous factor is exactly two. The pair $x=a(\{1,3\})$, $z=c(\{1\})$ has pointwise optimum two but distance four in this particular optimal simultaneous representation. Another representation attains two for that pair; Theorem R.C proves that no representation attains all pointwise minima at once.

### V3. Precise novelty and scope limits

The cubical structure facts, contact-graph terminology, Hamming edge-label criteria, cut-vertex minimum-dimension formula, and bounded-degree high-chromatic constructions are inherited and cited. The general lifting argument isolates a possible Johnson-specific bridge, but this manuscript does not claim that standard graph-covering or label-transport ideas were invented here. The three-layer results add a complete symbol-sharing legality criterion, all ambient parameters, all pointwise distances, and an exact simultaneous-factor optimization for an explicit unbounded family. The double-star supplement adds an exact compatibility threshold showing that metricity of the pointwise optimum is insufficient. The all-tree pointwise formula and distance-preserving leaf extension are direct consequences of [NS2012], not separate new tools.

The source search did not identify an equivalent complete statement for these combined conclusions. This is a bounded novelty finding, not a global priority certificate. The earlier Johnson-distance assertion in [Palvolgyi2018] is explicitly recorded, and the unrestricted two-dimensional contact bound from the older [ChepoiHagen2013] version is not used: the 2026 correction adds a no-five-cycle hypothesis for links or the crossing graph. Newer preprints, including [DaviesPetyt2026], are treated as preprints with their own scope, not as unpublished work of this continuation.

Open problems include finding minimum ground sets for arbitrary median graphs, characterizing all their Johnson representations, and determining pointwise distances beyond the three-layer family and trees. The reduction to contact-graph coloring leaves the general complexity of finding an optimal coloring outside the scope of this appendix. The exact simultaneous factor for general $G(r,s,t)$, rather than the subfamily $G(2m,1,m)$, remains outside the claims. The classification of all trees with factor one is proved in Part T.

### Appendix R.A. Product, witness and order-ideal statements

The following statements are proved in Appendix O. For a finite nonempty representable graph define $\delta_G(x,y)$ as above and $D_{\rm JIS}(G)=\max\delta_G(x,y)$.

1. For finite connected JIS graphs $G,H$, every induced representation of $G\square H$ splits its active symbols into disjoint factor sets. Consequently
   $$
   \delta_{G\square H}((g,h),(g',h'))=\delta_G(g,g')+\delta_H(h,h'),
   $$
   and the JIS diameters add.
2. For every integer $d\ge1$, the graph $L_d$ of Appendix O has $1+d+d(d-1)/2$ vertices and a specified pair at Johnson distance $d$ in every induced representation. Its minimum rank is $d$ and minimum ground size is $2d$. The graph consists of the prefix subsets of $[d]$ and the subsets $\{1,\ldots,t\}\cup\{j\}$ for $0\le t\le j-2$.
3. For the order-ideal graph of a finite nonempty poset $P$, let $Q$ retain exactly the strict comparabilities of $P$ with a nonempty open interval. The minimum rank is $\operatorname{width}(Q)$, attained by a chain-prefix representation on $|P|+\operatorname{width}(Q)$ symbols. This ground count is a construction bound, not a claimed universal optimum.
4. Every induced Johnson representation of that ideal graph preserves all graph distances if and only if $P$ has height at most two. In that case the minimum ground size is $2|P|$.

The complete proofs of these four statements are in Appendix O. The singleton rank-zero convention is the one used in the mathematical parameter definitions.

### References

[NS2012] R. Naimi and J. Shaw. *Induced subgraphs of Johnson graphs*. Involve 5(1) (2012), 25-37. DOI: [10.2140/involve.2012.5.25](https://doi.org/10.2140/involve.2012.5.25). [Published text](https://msp.org/involve/2012/5-1/involve-v5-n1-p04-p.pdf).

[AK1997] R. Ahlswede and L. H. Khachatrian. *The Complete Intersection Theorem for Systems of Finite Sets*. European Journal of Combinatorics 18(2) (1997), 125-136. DOI: [10.1006/eujc.1995.0092](https://doi.org/10.1006/eujc.1995.0092). [Author-hosted published text](https://www.math.uni-bielefeld.de/ahlswede/homepage/public/122.pdf).

[KP2005] S. Klavžar and I. Peterin. *Characterizing subgraphs of Hamming graphs*. Journal of Graph Theory (2005). DOI: [10.1002/jgt.20084](https://doi.org/10.1002/jgt.20084). [Author text](https://mp.feri.um.si/osebne/peterin/clanki/JGT5672.pdf).

[MMM2017] M. Milanič, P. Muršič and M. Mydlarz. *Induced Embeddings into Hamming Graphs*. MFCS 2017, LIPIcs 83, 28:1-28:15. DOI: [10.4230/LIPIcs.MFCS.2017.28](https://doi.org/10.4230/LIPIcs.MFCS.2017.28).

[CGW2013] B. F. Chen, E. Ghorbani and K. B. Wong. *Cyclic decomposition of k-permutations and eigenvalues of the arrangement graphs*. Electronic Journal of Combinatorics 20(4) (2013), #P22, 1-18. DOI: [10.37236/3711](https://doi.org/10.37236/3711). [Published text](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i4p22/pdf/), §§2.1 and 4.4.

[YFZG2021] F.-G. Yin, Y.-Q. Feng, J.-X. Zhou and Y.-H. Guo. *The symmetry property of (n,k)-arrangement graph*. Journal of Graph Theory 98(2) (2021), 234-254. DOI: [10.1002/jgt.22690](https://doi.org/10.1002/jgt.22690). Official abstract and metadata consulted; the full text was not available to this review.

[Chepoi2000] V. Chepoi. *Graphs of Some CAT(0) Complexes*. Advances in Applied Mathematics 24 (2000), 125-179. DOI: [10.1006/aama.1999.0677](https://doi.org/10.1006/aama.1999.0677). [Author-hosted published text](https://pageperso.lis-lab.fr/~victor.chepoi/cat0.pdf), Theorem 6.1 and §6.2.

[BCCTV2020] L. Bénéteau, J. Chalopin, V. Chepoi and Y. Vaxès. *Medians in Median Graphs and Their Cube Complexes in Linear Time*. ICALP 2020, LIPIcs 168, 10:1-10:17. DOI: [10.4230/LIPIcs.ICALP.2020.10](https://doi.org/10.4230/LIPIcs.ICALP.2020.10). Full version [arXiv:1907.10398](https://arxiv.org/abs/1907.10398), §3.

[Chepoi2012] V. Chepoi. *Nice Labeling Problem for Event Structures: A Counterexample*. SIAM Journal on Computing 41(4) (2012), 715-727. DOI: [10.1137/110837760](https://doi.org/10.1137/110837760). [Published text](https://pageperso.lis-lab.fr/~victor.chepoi/83776.pdf), §3 and Proposition 1.

[ChepoiHagen2013] V. Chepoi and M. F. Hagen. *On embeddings of CAT(0) cube complexes into products of trees via colouring their hyperplanes*. Journal of Combinatorial Theory, Series B (2013). DOI: [10.1016/j.jctb.2013.04.003](https://doi.org/10.1016/j.jctb.2013.04.003). Use the [2026 corrected version](https://arxiv.org/html/1107.0863v4), including Appendix Theorem A; corrigendum DOI: [10.1016/j.jctb.2026.04.001](https://doi.org/10.1016/j.jctb.2026.04.001).

[DaviesPetyt2026] J. Davies and H. Petyt. *CAT(0) square complexes that do not embed into finite products of trees*. [arXiv:2609.17285v1](https://arxiv.org/abs/2609.17285v1) (2026), preprint.

[Palvolgyi2018] D. Pálvölgyi. *Weak embeddings of posets to the Boolean lattice*. Discrete Mathematics & Theoretical Computer Science 20(1) (2018), article 7. DOI: [10.23638/DMTCS-20-1-7](https://doi.org/10.23638/DMTCS-20-1-7). [Published text](https://dmtcs.episciences.org/articles/4232/download), §6 and Observation 15.

[CriadoSantos2017] F. Criado and F. Santos. *The Maximum Diameter of Pure Simplicial Complexes and Pseudo-manifolds*. Discrete & Computational Geometry 58 (2017), 643-649. DOI: [10.1007/s00454-017-9888-5](https://doi.org/10.1007/s00454-017-9888-5).

[PRS2026] O. Parczyk, S. Rathke and T. Szabó. *The Maximum Diameter of 2-Dimensional Simplicial Complexes*. Discrete & Computational Geometry 76 (2026), 1687-1724. DOI: [10.1007/s00454-026-00844-8](https://doi.org/10.1007/s00454-026-00844-8), Theorem 1.1.

[GPRS2026] S. Glock, O. Parczyk, S. Rathke and T. Szabó. *The maximum diameter of d-dimensional simplicial complexes*. [arXiv:2602.20890](https://arxiv.org/abs/2602.20890) (2026), Theorem 1.1; preprint.

[Dilworth1950] R. P. Dilworth. *A Decomposition Theorem for Partially Ordered Sets*. Annals of Mathematics 51(1) (1950), 161-166. DOI: [10.2307/1969503](https://doi.org/10.2307/1969503).

[BC2008] B. Brešar, M. Changat, S. Klavžar, M. Kovše, J. Mathews and A. Mathews. *Cover-Incomparability Graphs of Posets*. Order (2008). DOI: [10.1007/s11083-008-9097-1](https://doi.org/10.1007/s11083-008-9097-1).


# Appendix O. Cartesian products, rigid witnesses and order ideals

The following original-language text supplies the complete retained proofs of the initial Cartesian-product, rigid-witness, and order-ideal theorems. Its pointwise JIS diameter is distinct from the common-representation diameter defined at the start of this manuscript.

## Johnson 诱导表示的直径、乘积与序理想图最小秩

### 摘要

Johnson 图的诱导表示只要求保留邻接关系。它允许两个原图中距离很远的顶点，在环境 Johnson 图中相距很近。Naimi 与 Shaw 在 2012 年询问，是否存在一类图，使任何诱导表示都必须保留任意大的环境距离。本文给出肯定答案。对每个 $d\ge1$，构造一个有 $1+d+d(d-1)/2$ 个顶点的连通图，其一对指定顶点在每个诱导 Johnson 表示中都恰相距 $d$。进一步证明，两个连通图的笛卡尔乘积在任何诱导 Johnson 表示中都按因子分解，诱导表示直径因此可加。对序理想图，本文证明最小表示秩等于从原偏序去掉覆盖关系后所得偏序的宽度，并给出多项式时间可求的最优标记规则。每个诱导表示都保距的充要条件是原偏序高度至多为二。

### 1　定义与结论

设 $G$ 为非空有限简单图。诱导 Johnson 表示 $\mathcal S$ 把每个顶点 $x$ 映到有限地面集 $U$ 的一个 $k$ 元子集 $S_x$，不同顶点的集合彼此不同，且原图中 $x,y$ 相邻当且仅当 $S_x,S_y$ 相差一次替换。记地面大小为 $t=|U|$，用 $J(t,k)$ 表示这个 Johnson 图，称 $k$ 为表示的秩。环境距离即 $|S_x\backslash S_y|$，等于把一个集合变到另一个所需的最少替换次数。对于有这种表示的图，定义
$$
 \delta_G(x,y)=\min_{\mathcal S}\lvert S_x\backslash S_y\rvert,\qquad
 D_{\mathrm{JIS}}(G)=\max_{x,y}\delta_G(x,y).
$$
这里的 $D_{\mathrm{JIS}}$ 是 Naimi 与 Shaw 第 3 节提出的直径。对每一对顶点，极小值可以使用各自的表示。因为可用表示非空、距离为非负整数，所以极小值可以达到。

设 $G\square H$ 为两个图的笛卡尔乘积。其顶点为有序对，每条边只沿一个因子移动一步，另一因子坐标保持不变。

**定理一。** 对有限连通且具有诱导 Johnson 表示的 $G,H$，任意一对乘积顶点满足
$$
 \delta_{G\square H}\big((g,h),(g',h')\big)
   =\delta_G(g,g')+\delta_H(h,h').
$$
从而 $D_{\mathrm{JIS}}(G\square H)=D_{\mathrm{JIS}}(G)+D_{\mathrm{JIS}}(H)$。

**定理二。** 对每个整数 $d\ge1$，存在一个有 $1+d+d(d-1)/2$ 个顶点的连通图 $L_d$，其两指定顶点在每个诱导 Johnson 表示中都相距 $d$。其 $D_{\mathrm{JIS}}$ 与最小表示集合基数都等于 $d$，最小地面集大小为 $2d$。

第 5 节给出定理三和定理四，分别确定序理想图的最小秩及所有诱导表示均保距的分界。三类结果共同使用下面的局部替换引理。

### 2　诱导四环上的替换

给 Johnson 图的有向边赋予一个有序标签 $(a,b)$，表示从起点集删去 $a$ 并加入 $b$。同一诱导四环上同向走的对边具有完全相同的标签，分别从同一顶点出发的两条相邻边，其标签中的四个元素互异。

证明如下。选诱导四环的两个对角集合 $X,Y$。它们不相邻且有公共邻居，所以只能相差两次替换。写
$$
 X=C\cup\{a_1,a_2\},\qquad Y=C\cup\{b_1,b_2\},
$$
其中四个列出的元素互异，且不在 $C$ 内。任一公共邻居 $W$ 必须包含 $C$，因为
$$
 2(k-1)=\lvert W\cap X\rvert+\lvert W\cap Y\rvert
 \le k+\lvert W\cap C\rvert.
$$
余下两点分别从两组中选一。四环的另外两顶点彼此不相邻，它们选择的两个下标必须分别不同。重标号后可写为 $C\cup\{a_1,b_1\}$ 与 $C\cup\{a_2,b_2\}$。四条边依次进行删除 $a_2$ 加入 $b_1$，或删除 $a_1$ 加入 $b_2$，直接得到标签性质。这里对边的方向从 $X$ 指向 $Y$ 的同一坐标方向。

### 3　笛卡尔乘积的任意表示

固定一个 $G\square H$ 的诱导 Johnson 表示。对 $G$ 中任意一个有向边 $g\to g'$，在 $H$ 的每个纤维中看边 $(g,h)\to(g',h)$。当 $h$ 沿 $H$ 的一条边改变时，两个因子的边给出一个诱导四环。第 2 节表明两条同向的 $G$ 边标签相同。$H$ 连通，所以原 $G$ 边的标签对所有 $h$ 固定。同理，每条 $H$ 边的标签对所有 $g$ 固定。

记 $U_G$ 为所有 $G$ 边的标签出现过的地面元素，$U_H$ 为对应的 $H$ 元素。任取一个 $G$ 边和一个 $H$ 边，它们总能形成一个诱导四环，因而两条边的标签元素互异。遍历所有边对得到 $U_G\cap U_H=\varnothing$。

固定 $g_0,h_0$。乘积中的任意边均保持 $U_G\cup U_H$ 外的元素不变。乘积连通，因此每个表示集合含有同一组外部元素 $C$。考虑集合在 $U_G$ 上的部分。沿只动 $H$ 坐标的路径，这一部分不变，故只依赖 $g$，记为 $A_g$。同理，在 $U_H$ 上的部分为 $B_h$。于是每个集合分解为互不相交的三部分
$$
 S_{g,h}=C\cup A_g\cup B_h.
$$
沿 $G$ 边在 $U_G$ 内用一次替换，故所有 $A_g$ 同基数。固定 $h_0$ 后，其余部分均相同，因此 $A_g$ 不同，并且两者相差一次替换当且仅当 $g,g'$ 相邻。故 $\{A_g\}$ 是 $G$ 的诱导 Johnson 表示。同理 $\{B_h\}$ 是 $H$ 的表示。若某个因子只有一个顶点，其活动部分为空，可为该单点加入一个公共新元素，距离仍为零。

由分解得
$$
 \lvert S_{g,h}\backslash S_{g',h'}\rvert
 =\lvert A_g\backslash A_{g'}\rvert+\lvert B_h\backslash B_{h'}\rvert
 \ge\delta_G(g,g')+\delta_H(h,h').
$$
反向界取两个因子的极小表示，把地面集重标号为互不相交，再在乘积顶点使用两个集合的并。Naimi–Shaw 命题 7 已给出这种乘积构造。它在各坐标上的差值相加，所以得到所需上界。最后对两个因子的顶点对独立取最大值，完成定理一。

特别地，$d$ 维立方图是 $d$ 个 $K_2$ 的笛卡尔乘积，故其诱导表示直径为 $d$。由于每个 $K_2$ 表示中的端点距离都为一，反复使用分解表明，任何诱导 Johnson 表示都保持其全部 Hamming 距离。

### 4　只有二次个顶点的例子

把 $d$ 维立方图的顶点标作 $[d]$ 的子集，两集合恰在相差一项时相邻。令 $P_t=\{1,\ldots,t\}$，其中 $0\le t\le d$。定义 $L_d$ 为该立方图在以下点集上导出的子图。

- 所有 $P_0,\ldots,P_d$。
- 所有 $P_t\cup\{j\}$，其中 $1\le j\le d$ 且 $0\le t\le j-2$。

每个第二类顶点的最大元素 $j$ 唯一确定，去掉它即得 $P_t$，所以它们互异。它们都不是前缀，并且都与一个前缀相邻。图因此连通且具有定理所称的顶点数。用 $d$ 对互不相交的符号，在第 $j$ 对中按顶点是否含 $j$ 选择一个符号。这个标准立方图表示给出 $L_d$ 的诱导 Johnson 表示，且其全部环境距离至多为 $d$。

固定 $L_d$ 的任意诱导 Johnson 表示。空集的 $d$ 个单点邻居在原图中两两不相邻。记空集到单点 $\{j\}$ 的标签为 $(a_j,b_j)$。两个这样的标签若删去同一个元素，则单点邻居的两个表示集合在替换后的另一个元素上不同，因而相邻。若加入同一个元素，也同样相邻。因此所有 $a_j$ 互异，所有 $b_j$ 互异。每个 $a_j$ 出现在空集的表示内，每个 $b_j$ 在其表示外，故这 $d$ 个标签的元素支撑彼此不交。

对固定的 $j$，考虑 $0\le t\le j-2$ 时由
$$
 P_t,\quad P_{t+1},\quad P_{t+1}\cup\{j\},\quad P_t\cup\{j\}
$$
构成的四环。它的四点都属于 $L_d$，其中在 $t=j-2$ 时第三个点是 $P_j$。两条对角线都改动两个坐标，所以四环是诱导的。沿这些四环使用第 2 节，从空集邻边开始，将 $(a_j,b_j)$ 一直传到 $P_{j-1}\to P_j$。$j=1$ 时它本身就是空集邻边。

因此从 $P_0$ 沿前缀路径到 $P_d$，始终执行这 $d$ 个具有互不相交支撑的替换。起点与终点集恰相差 $d$ 次替换。它们的环境距离在每个表示中都是 $d$。实际上，前缀路径上的标签决定所有前缀的表示，令第 $j$ 个替换执行当且仅当顶点含有 $j$。每个第二类顶点的表示则由其前缀及已传递的第 $j$ 个替换确定。因此所有顶点的表示均保留立方图坐标间的环境距离。每个表示至少用到 $d$ 个起始删除元素与 $d$ 个不同的加入元素。结合标准表示，得到所称直径、集合基数和地面集大小的最小值，并回答 Naimi 与 Shaw 的无界性问题。

### 5　序理想图的最小秩与距离刚性

令 $P$ 为有限非空偏序，$G_P$ 的顶点为 $P$ 的序理想，即对 $P$ 的次序向下封闭的子集。两个理想恰差一个元素时相邻。令 $p\lessdot_P q$ 表示 $q$ 覆盖 $p$，即 $p<_Pq$ 且两者之间没有中介元素。在 $P$ 的同一地面上定义偏序 $Q$，其严格关系为
$$
 p<_Q q
 \ \quad\Longleftrightarrow\quad
 \text{存在 }z\text{ 使 }p<_P z<_P q .
$$
若 $p<_Q q<_Q r$，夹在 $p,q$ 之间的元素也夹在 $p,r$ 之间，故 $<_Q$ 传递。记 $n=|P|$，$c=\operatorname{width}(Q)$。宽度是反链的最大基数。

**定理三。** $G_P$ 的诱导 Johnson 表示的最小秩是 $c$。宽度为 $c$ 时存在使用 $n+c$ 个地面元素的秩 $c$ 表示。给定 $P$ 的关系表，可以在多项式时间求出最小秩及该表示的标签规则。

**定理四。** $G_P$ 的每个诱导 Johnson 表示都保持所有图内距离，当且仅当 $P$ 的高度至多为二。此时最小地面大小为 $2n$。若 $P$ 含三元链，定理三的最优秩表示会严格压缩空理想与全理想的距离。

这里的图内距离等于 $|I\triangle J|$。每一步只改一个元素，故有下界。反向先按极大元顺序把 $I\setminus J$ 删去，再按极小元顺序把 $J\setminus I$ 加入，所有中间集合均为理想。特别地，空理想到全理想的图内距离等于 $n$。

#### 5.1　固定替换与秩下界

固定一个秩为 $k$ 的诱导 Johnson 表示，沿用第 2 节的有向边标签。若在理想 $I$ 中可以加入 $p$，则 $I$ 已包含 $p$ 的全部严格前驱，且不含 $p$ 及其后继。把 $I$ 中不属于这些前驱的元素按极大元顺序删除，即可到达仅含全部严格前驱的理想。设其中一步删去 $u$。删除前后的两个理想，以及这两个理想各自加入 $p$ 后的理想，构成一个诱导四环。两条对角线均改变两个元素，第 2 节于是表明两条同向 $p$ 边的标签相同。沿路径逐步比较可知，在整个理想图上加入 $p$ 始终使用同一有序替换。

再看任意两条共端边，从共同顶点向外定向。两条边的远端都与共端差一个元素，因此彼此不同且不相邻。如果两个标签从共端集合删去同一符号，远端集合只差一次替换。若加入同一符号，也得到同样矛盾。从共端集合出发，被删符号在集合内，被加符号在集合外，交叉重合也不可能。因此这两个标签的两符号支撑不交。

给空理想表示中的 $k$ 个符号分别赋一个颜色。沿 $P$ 的任意线性扩张加入各元素，每步把被删符号的颜色移交给加入的新符号，并用同一颜色给该步加入的偏序元素着色。相邻的不可比元素能互换次序。它们在互换前的同一理想上都可加入，其替换支撑不交，故这两步的顺序既不改变赋给两元素的颜色，也不改变两步后各在场符号的颜色。任意两个线性扩张可经这类相邻互换相连。事实上可以依目标扩张的次序把每个元素向前移至指定位置，每个被越过的元素都与它不可比。因此每个 $p$ 的颜色与所选扩张无关。

不可比的 $p,q$ 均可加入以两者严格前驱的并组成的理想，故其颜色不同。若 $p\lessdot_P q$，先列出 $q$ 的全部严格前驱中除 $p$ 外的元素。这些元素组成理想，因为 $p$ 是 $q$ 的严格前驱中的极大元。随后可以先加入 $p$，再加入 $q$。从这两步之间的理想看，删 $p$ 与加 $q$ 的两替换支撑不交，故加入 $p$ 时获得该颜色的符号不会在下一步移交给 $q$。因此覆盖对的颜色也不同。

每个颜色类的任意两元素于是可按 $Q$ 比较，故是 $Q$ 的一条链。一个 $Q$ 的反链每种颜色至多出现一次，因此 $k\ge c$。从已有术语看，此处着色的图是 $P$ 的覆盖–不可比图，其边恰为覆盖对及不可比对，也就是 $Q$ 的不可比图。证明所建立的是任意 Johnson 表示向这个着色的转换。

#### 5.2　最优表示与计算

由 Dilworth 定理，把 $Q$ 分成 $c$ 条链。对长度为 $s$ 的每条链备 $s+1$ 个独有符号，编号 $0,\ldots,s$。由于每条 $Q$-链也是一条 $P$-链，理想在其中恰取一个前缀。给每个理想从各链选择与前缀长度对应的一个符号，得到秩 $c$、地面大小 $n+c$ 的表示。

各链前缀合起来确定理想，所以标记单射。只增删一个偏序元素时，恰有一条链的符号发生替换。反向设两个理想的标签只在一条链上不同。若这条链的两段前缀长度相差至少二，取变化段中相邻的链元 $x,y$，使 $x<_Q y$。存在 $x<_Pz<_Py$。因为 $x,y$ 在这条链上相邻，而任何该链上的元素都与它们按 $P$ 的顺序排列，$z$ 必在另一条链。较大的理想前缀包含 $y$，相应理想必须包含 $z$。较小前缀不含 $x$，相应理想也不能包含 $z$。这与其他链前缀完全相同矛盾。因此前缀长度恰差一，两个理想在原图中相邻，诱导性得证。

给定 $P$ 的关系表，可以枚举中介得到 $Q$。构造二分图，两侧各复制一份 $P$，左侧 $p$ 连右侧 $q$ 当且仅当 $p<_Qq$。求最大匹配后，把匹配边当作 $Q$ 上的后继指针。每个元素至多有一个前驱和一个后继，严格次序排除环，故得到若干链。若匹配大小为 $M$，所得链数为 $n-M$。任意链分割的各链相邻项又给出大小为 $n$ 减链数的匹配，所以这是最少链分割。对指定理想只须计算各链前缀长度。这个多项式时间结论适用于求秩、输出链分割和给定理想的编码。显式列出全部理想及标签可能需要指数规模输出。

#### 5.3　距离分界与地面大小

若 $P$ 的高度至多为二，其不同元素要么不可比，要么构成覆盖对。第 5.1 节分别给出了两种情况下让两次替换共端的理想，其中覆盖对使用从中间理想出发的删除及加入。因此对应的 $n$ 个替换的两符号支撑两两不交。任一理想从空理想沿逐步加入路径获得，每个元素恰在它属于该理想时执行一次自己的替换。于是任意理想对 $I,J$ 的环境距离为 $|I\triangle J|$。这些支撑已经使用 $2n$ 个不同符号，而第 5.2 节在此时有 $c=n$，恰以 $2n$ 个符号达到。

若 $P$ 含三元链，则 $Q$ 至少有一对可比元素，因而 $c< n$。对第 5.2 节的秩 $c$ 表示，空理想与全理想在每一条非空链上恰选择两个不同符号，距离为 $c$，小于图内距离 $n$。例如三元链的 $P$ 宽度为一，只有两端在 $Q$ 中可比，所以 $Q$ 宽度为二。其四顶点理想路径可在秩二中诱导实现，端点距离从三降至二。一般高度的最小地面大小仍未求出，$n+c$ 是定理三的显式构造规模。

### 6　近邻工作与结论范围

Naimi 与 Shaw 在第 3 节逐点对取环境距离的极小值，再对点对取最大值，询问这种直径是否无界。命题 7 已用不交地面集构造笛卡尔乘积表示，第 3 节的上界沿用该构造。命题 8 已用非邻接两点的共同邻域分析 Johnson 表示。本文明确写出四环的边标签传播，并据此建立任意连通乘积表示的因子分解、极小距离的匹配下界及 $L_d$ 的二次规模见证。[Naimi–Shaw，命题 7–8、第 3 节](https://msp.org/involve/2012/5-1/involve-v5-n1-p04-p.pdf)

Chepoi 研究 Johnson 宿主中的等距可实现性。这里的点对极小距离允许从全部诱导表示中选取，且定理四刻画何时每个表示都保距。Malik 与 Ali 关于奇数三角链及局部图结构的结果是可表示性构造或判据。本文使用的 $L_d$ 是超立方图的所列诱导子图。[Chepoi](https://arxiv.org/abs/1503.04047) · [Malik–Ali 三角链论文](https://www.m-hikari.com/ijcms/ijcms-2012/5-8-2012/aliIJCMS5-8-2012.pdf) · [Malik–Ali 识别规则论文](https://www.m-hikari.com/imf/imf-2012/9-12-2012/aliIMF9-12-2012.pdf)

Cheng §2.1 回顾 Cheng 与 Suzuki 以原偏序 $P$ 的链分割构造有限分配格覆盖图的整数格等距嵌入。其 Theorem 3 所述等距整数格维数由 $\operatorname{width}(P)$ 决定，本稿的诱导 Johnson 最小秩由 $\operatorname{width}(Q)$ 决定，三元链已区分两参数。链前缀编码和最小链分割是已知方法。Klavžar 与 Peterin 给出诱导 Hamming 表示的边标刻画，Milanič、Muršič 与 Mydlarz 进一步研究其最小维数及复杂性。第 5.2 节的每链一个符号的构造也对应 Hamming 坐标，但任意 Johnson 表示可在不同替换中复用地面符号，所需的 Johnson 秩下界由第 5.1 节从任意表示直接推出。覆盖–不可比图采用 Brešar 等在《Cover-incomparability graphs of posets》§1–2 引入的定义。定向比对的这些正文中，未发现把去掉覆盖关系后所得偏序的宽度识别为任意诱导 Johnson 表示最小秩的同一结论。[Cheng，§2.1、Theorem 3](https://bpb-us-w2.wpmucdn.com/sites.uwm.edu/dist/8/773/files/2020/07/join-journal.pdf) · [Klavžar–Peterin](https://mp.feri.um.si/osebne/peterin/clanki/JGT5672.pdf) · [Milanič–Muršič–Mydlarz，§3](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2017.28) · [Brešar 等，覆盖–不可比图原文](https://users.fmf.uni-lj.si/klavzar/preprints/GTP4.pdf)

### 7　核验材料

小地面四环、$L_d$ 见证和点对距离的有限复算用于检查构造与边界。序理想图亦有有限检查。全文结论依据以上书面证明；本稿不声称已完成全文机器形式化验证。