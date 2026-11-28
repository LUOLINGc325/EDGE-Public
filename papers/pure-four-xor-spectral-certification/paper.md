# Robust certification hardness for complete four-XOR with near-quadratic equal-weight candidates

## Abstract

For a four-element constraint, square the probability that a common random threshold makes its XOR odd. We study whether a supplied candidate preserves the sum of these energies within factors three quarters and five quarters for every continuous assignment. The reference consists of every four-set, each at weight one, and hence depends only on the dimension. We construct a deterministic constant-gap reduction from bounded-degree Max-Cut: the low-cut case satisfies the upper inequality with a fixed inward margin, whereas the high-cut case has a three-valued rational witness exceeding it by a fixed relative amount. The candidate weights are positive and polynomially bounded. A separate, self-contained Bernoulli sampling theorem converts this reduction into a bounded-error randomized promise reduction whose candidate is a simple four-uniform hypergraph with O(N^2 log N) constraints, all carrying the same rational weight determined only by N. The reduction therefore places the entire instance-specific information in a near-quadratic support pattern. The proof combines a one-variable three-anchor double well, density-preserving replication with variance synchronization, and a full-space lower bound for every sorting-order Gram matrix. The sparse theorem implies that a BPP promise checker would put NP in BPP; deterministic coNP-completeness is asserted only for the dense exact language and the previously established deterministic restrictions. Earlier fixed-arity classification and complete-source inverse-polynomial-gap results are retained with their proofs in the appendices.

## 1. Model, statements, and relation to prior work

### 1.1 Energy and certification

For four distinct labels e, sort their coordinate values as t_1 <= t_2 <= t_3 <= t_4 and define

\[
s_e(x)=(t_2-t_1)+(t_4-t_3),\qquad q_e(x)=s_e(x)^2.
\]

For a nonnegative rational weighted family D, put Q_D(x)=sum_e w_e q_e(x). The complete reference C_N contains every four-subset of [N] at weight one. Its vertex list is explicit, so the dimension is part of the ordinary input size. Repeated supports are merged; a simple candidate has no repeated four-set. Distinct labels may have equal coordinate values. On the unit cube, s_e is the probability that a common uniform threshold leaves an odd number of the four coordinates above it. On all of R^N it is the length of the same parity-one set of thresholds. This set has finite length because the arity is even. The energy is translation invariant and homogeneous of degree two, so a universal inequality on the cube is equivalent to the corresponding inequality on all real vectors: translate a nonconstant vector by its minimum and divide by its range; constant vectors have zero energy.

The exact certification language accepts precisely when

\[
\frac34 Q_{C_N}(x)\le Q_D(x)\le\frac54 Q_{C_N}(x)
\quad\text{for all }x\in\mathbb R^N. \tag{CERT}
\]

For a fixed gamma>0 its gap version distinguishes this valid case from a candidate that still satisfies the lower inequality universally but has an x with Q_{C_N}(x)>0 and Q_D(x)>=(5/4+gamma)Q_{C_N}(x). Outside these two promised sets, a checker may answer arbitrarily. All complexity statements below use binary rational encodings and bounded polynomial bit time. In particular, the stochastic sparse reduction does not silently become a deterministic reduction.

### 1.2 Main results

**Theorem A (deterministic complete-source constant gap).** There exist fixed positive rational constants delta and eta=delta/64, and a deterministic polynomial-time transformation from simple degree-1-to-3 Max-Cut gap instances to N=4n labels, such that the source is C_N and the candidate A has weights 1<=w_e<=N and total weight at most N^4. Low-cut inputs satisfy

\[
Q_{C_N}\le Q_A\le(5/4-\eta)Q_{C_N}\quad\text{on all of }\mathbb R^N.
\]

High-cut inputs have an explicit witness in {0,1/2,1}^N with Q_{C_N}>0 and Q_A>=(5/4+delta)Q_{C_N}; the lower inequality Q_A>=Q_{C_N} holds on this branch as well. Consequently the exact complete-source language is coNP-complete, and its dense constant-gap promise has a deterministic hardness reduction. The word explicit here means that the witness can be obtained from a high cut; finding that cut is not part of the reduction algorithm.

**Theorem B (near-quadratic support with a dimension-only common weight).** There are fixed rational constants epsilon>0 and gamma=delta/2>0 and an explicitly computable rational-valued function omega_N such that the following promise problem has no BPP algorithm unless NP is contained in BPP. The input is a simple four-uniform support S on [N], with

\[
|S|\le\left\lceil\frac{276480}{\epsilon^2}Nq_N\right\rceil
=O(N^2\log N),\qquad
q_N=N\lceil\log_2N\rceil+4N+\lceil\log_2 2000\rceil,
\]

and every retained constraint has the common weight

\[
\omega_N=\frac{\epsilon^2N^3}{138240(1+\epsilon)q_N}.
\]

It is promised that either (CERT) holds, or that the universal lower inequality holds and some x has Q_{C_N}(x)>0 and Q_D(x)>=(5/4+gamma)Q_{C_N}(x). A bounded-error randomized polynomial-time reduction produces the proper promise branch with probability at least 0.997 on every source instance. Every output respects the displayed support cap and common-weight syntax. On unsuccessful random choices, the output may lie outside the promise. The constant in the support bound is large; no practical sampling threshold is asserted.

Thus, on the hard family, N and the support pattern determine the entire candidate. Source weights, irregular retained weights, duplicate constraints, and a vanishing violation margin are all unnecessary. Common weight does not mean unit weight. The proof does not show deterministic hardness for this near-quadratic restriction or hardness on outputs of a prescribed sparsifier of C_N. The sampler used in the reduction approximates the intermediate weighted A, which encodes the source graph, rather than always approximating C_N.

**Theorem C (sampling with a complete positive background).** If a rationally weighted complete four-uniform instance has 1<=w_e<=N and sum_e w_e<=N^4, then, for fixed rational 0< epsilon<=1 and 0< rho<1/4 and all N for which tau_N>=N, independent sampling with probabilities p_e=w_e/tau_N and common retained weight

\[
\tau_N=\frac{\epsilon^2N^3}
 {138240\,[N\lceil\log_2N\rceil+4N+\lceil\log_2(2/\rho)\rceil]}
\]

gives a simultaneous (1 plus or minus epsilon) approximation on all real assignments with probability at least 1-rho. Enforcing a support cap of ceil(2N^4/tau_N) and implementing rational coins with a fixed bit budget gives overall success probability at least 1-3rho. The algorithm is polynomial in the explicit input length and produces O(epsilon^{-2}N^2 log N) distinct supports for fixed rho. The complete positive background is a substantive hypothesis.

### 1.3 Reading guide and the density issue

The reference has Theta(N^4) constraints. An additive hard signal of order N, or even a polynomial signal with a shrinking coefficient, becomes a negligible relative deviation after it is placed inside this reference. Section 2 gives each of n logical variables three independent anchor slots. Replicating each anchor slot n times creates n^3 different constraints for that variable, so the signal has order n^4 while each negative coefficient stays bounded. Three complete anchor families charge deviations from synchronization. Section 3 additionally relates the resulting negative slack to the entire reference energy. Section 4 then uses all sorting orders to sample the dense candidate without losing its fixed relative separation. No enumeration of these orders is performed by the algorithm; they occur only in a probability union bound. Section 5 draws the precise complexity consequences. Appendices A and B retain the earlier results in their original mathematical scope; their numbering is local to each appendix.

### 1.4 Prior work and the scope of the contribution

Khanna, Putterman, and Sudan introduced the spectral CSP energy used here and gave randomized near-quadratic spectral sparsifier constructions for field-affine predicates, including XOR [KPS-SPECTRAL25]. Their work motivates efficient certification, but checking arbitrary candidates and constructing candidates with special certificates are different problems. The present theorems establish an obstruction for the former. They do not settle every form of certifiable construction.

The code sparsification theory of [KPS-SODA24] and the efficient construction and classifications of [KPS-STOC25] already supply the general existence and construction direction. The redundancy characterization of [BG-STOC25] concerns combinatorial CSP sparsification. We do not claim a new general near-quadratic existence theorem or a new predicate classification from the sampling argument. The new role of the special sampler is to transfer a robust continuous hardness reduction to a simple support with a predetermined common weight. Its proof uses ordinary scalar concentration and nets once the model-specific Gram lower bound is established.

There are prior hardness results for related certification tasks. Goranci and Raecke show coNP-hardness for verifying a supplied cut vertex-sparsifier even for a fixed symmetric star source [GR-WAOA17]. Thus a symmetric reference alone is not a new general complexity principle. Grigorescu and Moayyedi study one-sided code sparsifier optimization and relate discrete candidate conditions to nearest-codeword constraints [GM-STACS26]. Those conditions do not directly establish the all-real soundness required here. Thin-tree verification has exact coNP-completeness results [M-THIN25]; the inspected text does not give this continuous fixed-gap four-XOR theorem. Hypergraph Laplacian theory [CLTZ-JACM18] concerns another nonlinear energy and provides spectral/optimization context, not an identical reduction.

The precise contribution is the conjunction of a complete unit-weight reference, a fixed relative promise gap, continuous soundness, near-quadratic simple support, and one retained weight determined only by dimension, with the randomized qualification in Theorem B. The analytic mechanism for retaining density is the unary three-anchor identity and its all-real synchronization bound. This is stronger than the retained deterministic O(N^{3+zeta}) complete-source theorem of Appendix B, whose gap decreases with dimension. The earlier all-arity results of Appendix A have variable weighted sources and remain separate statements.

The literature comparison is bounded by the material actually accessed. The published KPS spectral article and relevant author manuscript sections of KPS-STOC25, the Chuzhoy-Khanna Max-Cut source, the Goranci-Raecke theorem, and the STACS paper were inspected at their stated interfaces. For [KPS-SODA24] the present comparison uses the official abstract and publication metadata. The recent preprints [KPS-UNIFIED26] and [BKMT26] were accessible here only through abstracts or indexed excerpts; they are contextual and are not proof dependencies or evidence of global priority. No statement of worldwide novelty or external acceptance follows from these checks.

## 2. A density-preserving constant-gap construction

### 2.0 The fixed-gap source

Fix rational 0< beta< alpha<=1 for an established NP-hard subcubic Max-Cut gap:
\[
\operatorname{MaxCut}(G)\ge\alpha m
\quad\hbox{versus}\quad
\operatorname{MaxCut}(G)\le\beta m,
\]
where every vertex has degree 1, 2, or 3. Write n=|V|, m=|E|, g=alpha-beta, so n/2<=m<=3n/2, and set t=(alpha+beta)m/2. Pad by disjoint copies so that n>=6.

The source promise is Theorem 5.1 of Chuzhoy and Khanna [CK-JACM09], using the bounded-degree hardness of Alimonti and Kann [AK-TCS00]. The cited theorem gives a high fraction gamma_0 and a strictly smaller low fraction (1-epsilon_0)gamma_0 for graphs of degree 1 through 3. Choose fixed rational beta and alpha strictly between those fractions, in increasing order. Every promised input of that source remains promised at these weaker rational thresholds. No numerical PCP gap is assumed here. Disjoint copies of an input graph preserve cut density and all degrees, and enforce n>=6 or any other fixed minimum size. The construction remains deterministic and polynomial in the source input length.

### 2.1 A unary double well and root Lipschitzness

For real a,c,x let r=|a-c|, b0=(a+c)/2 and e=dist(x,{a,c}). Sorting the four entries on the four intervals cut out by the endpoints and midpoint gives the exact identity
\[
\sqrt{q_4(x,a,b_0,c)}=r/2+e,
\qquad
q_4(x,a,b_0,c)-r^2/4=re+e^2.                 \tag{DW}
\]
This includes a=c and holds throughout the real line. It uses only one logical variable and three anchor positions.

Changing one entry alters threshold parity only on the interval between its old and new values. Therefore, for four-tuples z,z',
\[
|\sqrt{q_4(z)}-\sqrt{q_4(z')}|
\le\sum_j|z_j-z'_j|=:\Delta,
\]
\[
|q_4(z)-q_4(z')|\le2\sqrt{q_4(z')}\Delta+\Delta^2. \tag{L}
\]
For arbitrary real tuples, the parity-one threshold set is a finite union of intervals. Changing one coordinate changes its indicator only between the old and new coordinate values, so the same argument applies on the entire real line. In particular, the bound applies to all group means and to unsorted real assignments.

### 2.2 Ideal anchors: quantitative all-real soundness

Choose fixed rational constants
\[
M=8,\qquad K=1+M+M^2+M^2/g,\qquad c_0=g/8.
\]
For logical coordinates x1,...,xn and anchors a,b,c put
\[
h=b-(a+c)/2,\quad r=|a-c|,\quad
e_i=\operatorname{dist}(x_i,\{a,c\}),\quad E=\sum_i e_i^2,
\quad R=r^2+h^2+E/n.
\]
Define
\[
\begin{split}
H_{\rm id}={}&\sum_{ij\in E(G)}(x_i-x_j)^2-tr^2\\
&-M\sum_i(q_4(x_i,a,b,c)-r^2/4)-Kn(2b-a-c)^2.       \tag{I}
\end{split}
\]

Round xi to a nearest endpoint zi. Expanding squared graph differences and counting degrees yields
\[
\sum_{ij}(x_i-x_j)^2
\le \operatorname{MaxCut}(G)r^2+6r\sum_i e_i+6E.
\]
The cross error per edge is bounded by 2r(ei+ej), and squared error by 2(ei^2+ej^2). Thus in the low-cut case, with b replaced by b0 and without the midpoint penalty, (DW) gives
\[
-gmr^2/2-2r\sum_i e_i-2E\le-gnr^2/4-2E.
\]
The change of b0 to b has absolute cost at most
\[
Mn r|h|+2M|h|\sum_i e_i+Mn h^2.
\]
Use
\[
Mn r|h|\le(gn/8)r^2+(2M^2n/g)h^2,\qquad
2M|h|\sum_i e_i\le E+M^2nh^2.
\]
Since (2b-a-c)^2=4h^2, the chosen K gives
\[
H_{\rm id}
\le-(g/8)nr^2-E-(4K-M-M^2-2M^2/g)nh^2
\le-c_0 nR.                                      \tag{I-}
\]
The bracket is at least one, and c0<=1.

In the high-cut case choose a cut indicator for x, and a=0,b=1/2,c=1. The double-well and midpoint penalties vanish, hence
\[
H_{\rm id}\ge gm/2\ge gn/4.                       \tag{I+}
\]

### 2.3 Replicated anchors, with all four labels distinct

Take three disjoint groups A,B,C of n labels, disjoint from the n logical labels, giving N=4n. Put b2=binom(n,2), b3=binom(n,3). Define
\[
\begin{split}
G_*&=\frac{n^3}{b_2}
 \sum_{ij\in E(G)}\sum_{\{p,q\}\subset B}q_4(x_i,x_j,p,q),\\
T_*&=\sum_i\sum_{u\in A,v\in B,w\in C}q_4(x_i,u,v,w),\\
R_*&=\frac n{b_2}
 \sum_{u\in A,w\in C,\{p,q\}\subset B}q_4(u,w,p,q),\\
U_A&=\frac{n^2}{b_3}
 \sum_{u\in A,\{p,q,s\}\subset B}q_4(u,p,q,s),\\
U_C&=\frac{n^2}{b_3}
 \sum_{w\in C,\{p,q,s\}\subset B}q_4(w,p,q,s).
\end{split}                                                    \tag{F}
\]
All B subsets in these sums have the indicated size, with distinct labels. The groups are disjoint, so every q has four distinct labels.

On group-constant assignments a,b,c these five forms equal respectively
\[
n^3\sum_{ij}(x_i-x_j)^2,\quad n^3\sum_iq_4(x_i,a,b,c),
\quad n^3r^2,\quad n^3(a-b)^2,\quad n^3(c-b)^2.
\]
Set
\[
F_{\rm base}=G_*-MT_*+((M/4+K)n-t)R_*-2Kn(U_A+U_C). \tag{B}
\]
Its group-constant restriction is n^3 H_id, because
\[
2(a-b)^2+2(c-b)^2-(a-c)^2=(2b-a-c)^2.
\]
The R_* coefficient is positive: M/4=2 and t<=3n/2.

### 2.4 A complete-four-XOR variance bound

For a real n-vector z with mean zbar, let Vz=(1/n)sum_i(zi-zbar)^2. For n>=6,
\[
Q_{C_n}(z)\ge(n^4/360)V_z.                         \tag{S}
\]

Proof: On five sorted values, the terms deleting the minimum and maximum have root energies given by the two alternating sums of their four gaps. Those sums add to the diameter. Therefore the sum of all five four-XOR energies is at least half the squared diameter. The squared diameter is at least one tenth of the sum of ten pairwise squared distances. Sum over five-subsets: each four-set occurs n-4 times and each pair binom(n-2,3) times. This gives
\[
Q_{C_n}(z)\ge\frac{(n-2)(n-3)}{120}\sum_{i< j}(z_i-z_j)^2
=\frac{n^2(n-2)(n-3)}{120}V_z.
\]
Since (n-2)(n-3)>=n^2/3 for n>=6, (S) follows.

### 2.5 Perturbation away from synchronized anchors

Let a,b,c be the three group means for an arbitrary assignment. Define R as in Section 2.2 and V=V_A+V_B+V_C, where each V_group is its mean squared deviation from its own mean.

The averages in (F) sample B labels without replacement. Every sampled coordinate nevertheless has the uniform marginal distribution. Only marginals and Cauchy–Schwarz are used; independence of distinct samples is not assumed.

With Delta the sum of absolute anchor deviations in one term, (L) bounds its averaged difference by
\[
2s_0\sqrt{\mathbb E\Delta^2}+\mathbb E\Delta^2,
\]
where s0 is its root at the means. The resulting bounds, after division by n^3, are:

| Component | Root at means | Bound on E Delta^2 | Bound on total difference/n^3 |
|---|---|---|---|
| G_* | abs(xi-xj), per edge | 4V | n(18 sqrt(RV)+6V) |
| T_* | <=r/2+abs(h)+ei | 3V | n(9 sqrt(RV)+3V) |
| R_* | r | 8V | 6 sqrt(RV)+8V |
| U_A or U_C | <=r/2+abs(h) | 12V | 11 sqrt(RV)+12V |

Details: For G_* use
\[
\sum_{ij}|x_i-x_j|\le mr+3\sum_i e_i
\le n(3r/2+3\sqrt{E/n}),
\]
and m<=3n/2. For T_*, the sum of the stated roots is at most (5n/2)sqrt(R), and 5sqrt(3)<9. For R_*, group multiplicities 1,2,1 bound E Delta^2 by 8V, and 4sqrt(2)<6. For U_A,U_C, multiplicities 1,3 give 12V, and 3sqrt(12)<11.

Since the R_* coefficient is at most (M/4+K)n, these imply
\[
|F_{\rm base}-n^3H_{\rm id}|
\le n^4(A_0\sqrt{RV}+B_0V),                        \tag{P}
\]
where
\[
A_0=110+50K,\qquad B_0=50+56K.
\]
Indeed the exact crude coefficients before rounding up are
\[
18+9M+6(M/4+K)+44K=102+50K,
\]
\[
6+3M+8(M/4+K)+48K=46+56K.
\]

Choose
\[
S=360\left(B_0+\frac{A_0^2}{2c_0}+1\right),\qquad
F=F_{\rm base}-S(Q_{C_A}+Q_{C_B}+Q_{C_C}),          \tag{H}
\]
where C_A denotes the complete unit-weight four-XOR family within A, and similarly for B,C.

In the low-cut case (I-), (P), (S), and
\[
A_0\sqrt{RV}\le(c_0/2)R+(A_0^2/(2c_0))V
\]
give
\[
F\le-(c_0/2)n^4R-n^4V\le0.                        \tag{NO}
\]
This includes coincident means, zero variance, logical values outside the mean-endpoint interval, and all real assignments.

For a high cut set group A to zero, B to 1/2, C to one, and use the Boolean cut coordinates. All synchronizer energies vanish, and
\[
F=n^3H_{\rm id}\ge(g/4)n^4.                       \tag{YES}
\]

### 2.6 Uniform negative coefficient bound and complete source

The support types in (H) are disjoint:

* two logical labels plus two B labels: positive graph coefficient;
* one logical, one A, one B, one C: coefficient -M;
* one A, one C, two B: positive coefficient;
* one A and three B, or one C and three B: negative coefficient;
* four within a single anchor group: coefficient -S.

Each negative mixed-anchor coefficient has absolute magnitude
\[
2Kn\frac{n^2}{\binom n3}
=12K\frac{n^2}{(n-1)(n-2)}\le24K\quad(n\ge6).
\]
Thus all negative coefficients are bounded in absolute value by the dimension-independent rational
\[
L=\max\{M,24K,S\}.
\]
Positive graph coefficients are n^3/binom(n,2)=2n^2/(n-1)=O(n); the other positive type is O(1).

Set
\[
\lambda=1/(4L),\qquad Q_D=(5/4)Q_{C_N}+\lambda F.
\]
Every candidate weight is at least 5/4-lambda L=1. Consequently Q_D>=Q_C universally, regardless of the graph promise. On low-cut graphs the upper bound follows from (NO). On a high-cut witness, each q<=1 and
\[
0< Q_{C_N}\le\binom{4n}4\le(4n)^4/24.
\]
The positivity follows already from one A-label at zero and three C-labels at one. Therefore
\[
\frac{Q_D}{Q_{C_N}}
\ge\frac54+\lambda\frac{(g/4)n^4}{(4n)^4/24}
=\frac54+\frac{3\lambda g}{128}.
\]
One can take the absolute rational
\[
\boxed{\delta=3\lambda g/128>0.}
\]
There are O(n^4) explicit constraints and O(log n) variable-dependent bits per rational coefficient. All constants are fixed once the source gap is fixed.

## 3. A fixed inward margin on the valid branch

Use the variables and constants of Section 2: N=4n, c0=g/8, R=r²+h²+E/n, and V the three within-group mean squared deviations. The proof establishes
\[
F\le-(c_0/2)n^4R-n^4V
\le-(c_0/2)n^4(R+V).
\]
For any four values z and any real center a, common-threshold root Lipschitzness relative to the constant tuple (a,a,a,a) gives
\[
q_4(z)\le\left(\sum_{j=1}^4|z_j-a|\right)^2
\le4\sum_{j=1}^4(z_j-a)^2.
\]
Summing over all four-sets,
\[
Q_{C_N}\le4\binom{N-1}{3}\sum_{v=1}^N(x_v-a)^2.
\]
Take a to be the A-group mean. For each logical xi, choose a nearest endpoint zi in {a,c}. Then
\[
(x_i-a)^2\le2r^2+2e_i^2.
\]
The A-group sum is n V_A. The B-group sum is n((b-a)^2+V_B), with
\[
(b-a)^2=((c-a)/2+h)^2\le r^2/2+2h^2.
\]
The C-group sum is n(r^2+V_C). Altogether,
\[
\sum_v(x_v-a)^2
\le n\left(\frac72r^2+2h^2+2E/n+V\right)
\le n(4R+V).
\]
Since binom(4n-1,3)<=(4n)^3/6,
\[
Q_{C_N}\le\frac{128}{3}n^4(4R+V)
\le\frac{512}{3}n^4(R+V).
\]
Consequently every low-cut instance satisfies
\[
F\le-\frac{3c_0}{1024}Q_{C_N}.
\]
For D0=(5/4)C_N+lambda F, the universal bounds improve to
\[
Q_{C_N}\le Q_{D_0}\le(5/4-\eta)Q_{C_N},
\quad
\eta=\frac{3\lambda c_0}{1024}
=\frac{3\lambda g}{8192}.
\]
The earlier high-cut excess was delta=3lambda g/128, so eta=delta/64.

## 4. A simple sampler with a dimension-only common weight

### 4.1 Statement

Let `C_N` be the complete unit-weight four-uniform source on `N >= 6` labels. For four values in increasing order, let

\[
q_4(a,b,c,d)=(b-a+d-c)^2.
\]

Let `A` be a rationally weighted complete four-uniform instance satisfying

\[
w_e\ge1,\qquad \max_e w_e\le N,\qquad
W:=\sum_e w_e\le N^4.                                      \tag{1}
\]

Fix rational `0 < epsilon <= 1`, `0 < rho < 1/4`, and put

\[
q_N=N\lceil\log_2N\rceil+4N+
       \lceil\log_2(2/\rho)\rceil,
\qquad
\tau_N=\frac{\epsilon^2N^3}{138240q_N}.                      \tag{2}
\]

Assume `tau_N >= N`. Independently retain each four-set with probability

\[
p_e=w_e/\tau_N.                                             \tag{3}
\]

Every retained four-set receives the same weight `tau_N`. With probability at least `1-rho`, the resulting energy `Q_T` satisfies

\[
(1-\epsilon)Q_A(x)\le Q_T(x)\le(1+\epsilon)Q_A(x)
\quad\text{for every }x\in\mathbb R^N.                       \tag{4}
\]

With another failure probability at most `rho`, the retained support has size at most

\[
\left\lceil\frac{2N^4}{\tau_N}\right\rceil
=\left\lceil\frac{276480}{\epsilon^2}Nq_N\right\rceil
=O_\rho(\epsilon^{-2}N^2\log N).                            \tag{5}
\]

An implementation using only rational arithmetic and a bounded number of unbiased random bits loses at most another `rho` in success probability. If the input weights have polynomial bit length, its running time and output bit length are polynomial. On every run, the algorithm can enforce (5) by returning an empty support on overflow or random-bit sampling failure. The good-event probability is at least `1-3rho`.

The output support is a simple four-uniform hypergraph: every four-set is considered once, so no duplicate constraints arise. Its common weight is exactly the same rational `tau_N` for all inputs of the same dimension.

### 4.2 Uniform lower bound on every sorting-cone matrix

Fix a permutation `pi` of the labels. For each four-set `e`, put `v_e^pi` equal to `(-1,+1,-1,+1)` on the four labels in their order under `pi`, and zero elsewhere. Let

\[
A_C^\pi=\sum_{|e|=4}v_e^\pi(v_e^\pi)^\top,
\qquad
A_A^\pi=\sum_{|e|=4}w_ev_e^\pi(v_e^\pi)^\top.                \tag{6}
\]

On the cone where `x` is ordered by `pi`, these matrices represent `Q_C` and `Q_A`. The matrix inequalities in this section hold on all of `R^N`, whether or not `x` lies in that cone.

Consider five labels in their `pi` order, and write their coordinate values as `z_1,...,z_5`. These values need not be ordered numerically. Let `l_j` be the alternating linear form on the four labels left after deleting label `j`. Explicitly,

\[
\begin{array}{ll}
\ell_1=-z_2+z_3-z_4+z_5,&
\ell_2=-z_1+z_3-z_4+z_5,\\
\ell_3=-z_1+z_2-z_4+z_5,&
\ell_4=-z_1+z_2-z_3+z_5,\\
\ell_5=-z_1+z_2-z_3+z_4.&
\end{array}
\]

Their successive differences are, in order,

\[
z_1-z_2,\quad z_3-z_2,\quad z_3-z_4,\quad z_5-z_4.
\]

Consequently,

\[
\sum_{j=1}^4(z_{j+1}-z_j)^2
=\sum_{j=1}^4(\ell_j-\ell_{j+1})^2
\le4\sum_{j=1}^5\ell_j^2.                                  \tag{7}
\]

Each of the ten pair differences is a sum of at most four adjacent differences. Cauchy--Schwarz therefore gives the intentionally loose bound

\[
\sum_{i< j}(z_i-z_j)^2
\le40\sum_{j=1}^4(z_{j+1}-z_j)^2
\le160\sum_{j=1}^5\ell_j^2.                                \tag{8}
\]

Sum (8) over all five-subsets. Each four-set occurs `N-4` times, and each pair occurs `binom(N-2,3)` times. Thus, with `L_K` the complete-graph Laplacian,

\[
A_C^\pi\succeq\frac{(N-2)(N-3)}{960}L_K
\succeq\frac{N^3}{2880}P,                                  \tag{9}
\]

where `P` is the orthogonal projector onto `H=1^perp`. The last inequality follows from `L_K=NP` and `(N-2)(N-3)>=N^2/3` for `N>=6`.

Since every `w_e>=1`,

\[
A_A^\pi\succeq A_C^\pi\succeq(N^3/2880)P.                  \tag{10}
\]

Both matrices annihilate the all-ones vector and are positive definite on `H`. Also `||v_e^pi||^2=4`.

### 4.3 Scalar concentration, nets, and all permutations

Fix `pi`, restrict to `H`, and abbreviate `A=A_A^pi`. Define

\[
\widehat A=\sum_e\xi_e\tau_Nv_e^\pi(v_e^\pi)^\top,
\qquad
B=A^{-1/2}\widehat AA^{-1/2}-I_H.                           \tag{11}
\]

For a fixed unit vector `u` in `H`, write

\[
a_e=\tau_N(u^\top A^{-1/2}v_e^\pi)^2.
\]

Then `a_e>=0`,

\[
a_e\le R:=\frac{11520\tau_N}{N^3}
             =\frac{\epsilon^2}{12q_N},
\qquad
\sum_ep_ea_e=1.                                             \tag{12}
\]

Thus `u^top B u=sum_e (xi_e-p_e)a_e`; its independent centered summands have absolute value at most `R`, and their total variance is at most

\[
\sum_ep_e(1-p_e)a_e^2\le R\sum_ep_ea_e=R.                   \tag{13}
\]

For completeness, the exponential-series estimate

\[
\log\mathbb E e^{\theta X}
\le\frac{\theta^2\mathbb E X^2}
        {2(1-|\theta|R/3)}
\quad (\mathbb EX=0,\ |X|\le R,\ |\theta|R<3)
\]

follows from `k!>=2*3^(k-2)` for `k>=2`. Multiply these bounds for independent summands and optimize at `theta=t/[R(1+t/3)]`. Applying the same estimate to their negatives gives

\[
\Pr\{|u^\top Bu|>t\}
\le2\exp\left(-\frac{t^2}{2(R+Rt/3)}\right)
\le2e^{-t^2/(3R)}\quad(0< t\le1).                            \tag{14}
\]

At `t=epsilon/2`, this is at most `2exp(-q_N)` by (12).

The unit sphere of a `d`-dimensional Euclidean space has a `1/4`-net of size at most `9^d`: take a maximal separated set and compare the volumes of disjoint radius-`1/8` balls with the radius-`9/8` ball. If a symmetric matrix `B` obeys `|u^top Bu|<=epsilon/2` on that net, then `||B||<=epsilon`. Indeed, choose a unit extremal eigenvector `z` and a net point `u` within `1/4`; the difference between their quadratic values has magnitude at most `2||z-u|| ||B||<=||B||/2`.

Use such a net on `H` for each permutation. The nets may depend on the deterministic matrix `A_A^pi`; they are used only in the proof and need not be constructed. The union bound over at most `N!9^(N-1)` net points gives failure probability at most

\[
2N!9^{N-1}e^{-q_N}\le\rho.                                \tag{15}
\]

The final inequality follows directly from (2), since `ln(N!)<=N ln N`, `ln9<4`, and `log_2 t>=ln t` for `t>=1`.

Off this failure event,

\[
(1-\epsilon)A_A^\pi\preceq\widehat A^\pi
\preceq(1+\epsilon)A_A^\pi
\quad\text{for every permutation }\pi.                    \tag{16}
\]

Every real vector belongs to at least one sorting cone. Ties cause no problem: within equal-coordinate groups, any order gives the same alternating value. Equation (16) therefore implies (4) simultaneously for all real vectors.

### 4.4 Support size and a bounded bit implementation

Let `Z=sum_e xi_e` and `B_0=N^4/tau_N`. Then `E Z=W/tau_N<=B_0`. Independence gives

\[
\mathbb E2^Z=\prod_e(1+p_e)\le e^{B_0},
\qquad
\Pr\{Z>2B_0\}\le e^{-(2\ln2-1)B_0}\le e^{-B_0/3}.          \tag{17}
\]

Here `B_0=138240Nq_N/epsilon^2>=3ln(1/rho)`, so the last bound is at most `rho`. Enforce the deterministic output cap `ceil(2B_0)`.

All quantities in (2)-(3) are rational and have polynomial bit length. Computing `ceil(log_2 N)` and `ceil(log_2(2/rho))` requires only integer comparisons or bit lengths, not floating-point logarithms.

To implement an exact Bernoulli probability `p=a/b`, draw `k=ceil(log_2 b)` fresh unbiased bits as an integer `Y` in `[0,2^k)`. Reject and retry when `Y>=b`; otherwise retain the four-set if and only if `Y< a`. Each rejection probability is less than `1/2` (and is zero for power-of-two denominators). After

\[
T=\lceil\log_2(\binom N4/\rho)\rceil                       \tag{18}
\]

attempts for a four-set, abort the entire run and return empty support if none was accepted. The union bound gives abort probability at most `rho`. Couple this finite algorithm with the ideal algorithm that retries indefinitely: until an abort they produce exactly the same independent Bernoulli samples. The coupling, rather than a conditional-independence assertion after truncation, justifies combining the three error bounds.

The zero and one probabilities can be handled without random bits. Rational denominators obtained by summing or dividing polynomial-bit input numbers still have polynomial bit length in the explicit input size. The sampler performs `binom(N,4)` iterations, each with polynomially many bit operations and at most `T` draws. It never computes a matrix square root or any net; those are exclusively proof devices.

### 4.5 Checking the constant-gap gadget's weight assumptions

This section uses the definitions of Section 2: `N=4n`, `n>=6`, `M=8`, `K>=1`, `L>=24K`, `lambda=1/(4L)`, and

\[
Q_A=(5/4)Q_{C_N}+\lambda F.
\]

The disjoint negative support types give `w_e>=1`. Also `lambda<=1/(96K)`.

The positive graph coefficient on one four-set is

\[
\frac{n^3}{\binom n2}=\frac{2n^2}{n-1}\le(12/5)n.
\]

Its final weight is at most `5/4+n/40<=n` for `n>=6`. The other positive coefficient is bounded by

\[
\frac{n}{\binom n2}((K+2)n-t)\le(12/5)(K+2).
\]

Its final weight is at most `5/4+3/40=53/40<=n`. All remaining weights are at most `5/4`. Hence `max w_e<=n<=N`.

The total positive graph contribution to the coefficient sum of `F` is `mn^3<=(3/2)n^4`; the other positive type contributes at most `(K+2)n^4`. Discarding negative contributions yields

\[
W\le(5/4)\binom N4+\lambda(K+7/2)n^4
\le\left(\frac5{96}+\frac3{16384}\right)N^4
< N^4.                                                       \tag{19}
\]

Thus all of (1) hold without a dimension-dependent loss. The constants in these crude weight bounds do not depend on the source Max-Cut gap.

For each fixed rational `epsilon>0`, `tau_N/N` tends to infinity. Before applying the gap construction, replace its subcubic graph by sufficiently many disjoint copies until `N=4n>=24` and the rational comparison `tau_N>=N` passes. Disjoint copies preserve maximum degree and both cut-density promises. A doubling loop suffices. There is a fixed threshold depending only on `epsilon,rho` above which it always passes, so the output dimension is at most a fixed multiple of the input dimension. This is a deterministic polynomial-time padding step.

### 4.6 Consequence for sparse certification and its exact complexity status

Suppose the dense constant-gap construction has the universal lower bound `Q_A>=Q_C`, and distinguishes

\[
Q_A\le(5/4)Q_C\quad\text{universally}
\]

from a witness `x_*` with

\[
Q_A(x_*)\ge(5/4+\delta)Q_C(x_*)>0,
\]

for an absolute positive rational `delta`. Choose once and for all a rational

\[
0<\epsilon\le\min\left\{\frac18,
       \frac{\delta}{4(5/4+\delta)}\right\}.                 \tag{20}
\]

Apply the sampler and divide all retained weights by `1+epsilon`. The final common weight is

\[
\boxed{\omega_N=\frac{\epsilon^2N^3}
                       {138240(1+\epsilon)q_N}},           \tag{21}
\]

which depends only on `N` and the fixed constants. On the good event, the low-cut case obeys

\[
\frac34Q_C\le\frac{1-\epsilon}{1+\epsilon}Q_A
\le Q_D\le Q_A\le\frac54Q_C.                               \tag{22}
\]

In the high-cut case the same universal lower bound holds and

\[
Q_D(x_*)/Q_C(x_*)
\ge(1-2\epsilon)(5/4+\delta)
\ge5/4+\delta/2.                                            \tag{23}
\]

The candidate has `O(N^2 log N)` distinct supports at the dimension-only common weight (21). For example, `rho=1/1000` gives a reduction success probability at least `0.997`. The source remains the complete unit-weight four-XOR family. **The candidate common weight is not one**; exact unit candidate weights would not have the energy scale required by a near-quadratic subfamily.

This is a polynomial-time bounded-error randomized promise reduction. A BPP algorithm deciding the resulting constant-gap certification promise, even when restricted to this equal-weight family, would imply `NP subseteq BPP` by composition and ordinary amplification, as detailed in Section 5.1. The statement does not establish deterministic many-one coNP-hardness or deterministic coNP-completeness of the near-quadratic restriction. Section 5.1 gives the exact coNP membership argument separately.

No claim is made that the sampler covers arbitrary weighted four-XOR instances: the complete positive background in (1) is essential to the uniform matrix lower bound used here. The prior general spectral CSP sparsification theorem remains useful context, but is not a black box needed in this proof.

## 5. Consequences, certificates, and boundaries

### 5.1 Exact membership and the direction of the reduction

For completeness, the exact four-XOR certification problem is in coNP, including when the source is C_N and the candidate is sparse. If a side of (CERT) fails, choose a sorting permutation for a strict violating vector. On that sorting cone the signed difference is a rational homogeneous quadratic form in the successive coordinate gaps. Even arity allows translation so that the first coordinate is zero. Scale the remaining nonnegative gaps to sum to one. A positive value is attained somewhere on this compact simplex.

Take a maximizer and its positive-coordinate support I. The facewise first-order equations are A_I y=lambda 1 and 1^T y=1, where lambda=y^T A_I y>0. For any other solution (z,mu) of these equations with z>=0, symmetry gives y^T A_I z=mu and z^T A_I y=lambda, so mu=lambda. The nonnegative solution set is a nonempty bounded rational polytope; the scalar is bounded by the maximum absolute coefficient of A_I. At a vertex, a full-rank set of active rational equations gives polynomial-bit coordinates by Cramer's rule. Input denominators can be cleared with polynomially many bits, and the determinant bound is polynomial in the dimension and coefficient bit size. This rational point still has the same positive objective. Cumulative gaps and the recorded permutation give a polynomial-bit violating assignment. Exact rational sorting and summation verify it in polynomial time. If the source C_N is specified by N, its O(N^4) terms are still polynomial in the explicit vertex-list length. Empty and constant assignments cause no exception because no strict violation occurs there.

The deterministic source-gap reduction maps high cuts to invalid candidates and low cuts to valid candidates. Composing an NP-hard promise reduction with it yields NP-hardness of the complement of the exact language, hence coNP-hardness of the language. Together with the preceding certificate proof, this proves the coNP-completeness assertion in Theorem A. The stochastic transformation of Section 4 instead yields a randomized promise reduction. An alleged BPP checker on that sparse promise can be amplified to small error and composed with the construction. The total error is at most the construction failure probability plus the amplified checker error, even though unsuccessful constructions may fall outside the promise. Standard amplification then decides the source promise in BPP. Its deterministic NP-hardness implies NP is contained in BPP. No deterministic many-one classification of the near-quadratic restriction is obtained by this argument.

### 5.2 Why a common scaling weight is necessary

Suppose a candidate consists of unit-weight four-sets and satisfies Q_D(x)>=(3/4)Q_{C_N}(x) for every Boolean assignment x in {0,1}^N. For an independent uniform Boolean assignment, every distinct four-set has odd parity with probability 1/2 and its energy is exactly that parity. Taking expectations gives |S|/2 >= (3/4) binom(N,4)/2. Thus

\[
|S|\ge\frac34\binom N4.
\]

More generally, every nonnegative weighted candidate satisfying this Boolean lower inequality has total weight at least (3/4) binom(N,4). Indeed the same expectation calculation gives E[Q_D]=sum_e w_e/2 and E[Q_{C_N}]=binom(N,4)/2, so taking expectations of this Boolean lower inequality proves the claim.

Unit candidate weights therefore cannot give a near-quadratic valid subfamily of this complete unit-weight source. The common weight omega_N in Theorem B is a genuine rescaling, of order epsilon^2 N^2/log N for fixed rho. It removes irregular weight encoding without asserting an impossible unit-weight sparsifier. The lower bound is about this specific complete reference and does not exclude unit-weight results for other normalization models.

### 5.3 A deterministic constant-gap half-support corollary

The deterministic downward approximant of Appendix B satisfies (15/17)Q_{C_v}<=Q_{B_v}<=Q_{C_v} and uses O(v^3 log(2v)) constraints. Add a disjoint block U of 100n labels to the 4n-label construction of Section 2. On N=104n labels, let C_rest contain every four-set not wholly in U and define

\[
Q_{D_{\rm half}}=\frac54(Q_{C_{\rm rest}}+Q_{B_{|U|}})+\lambda F.
\]

All negative coefficients of F are in the hard core; their magnitudes after scaling are at most 1/4. Every retained weight is positive. Pointwise, lambda F>=-Q_{C_N}/4 and Q_{C_rest}+Q_{B_{|U|}}>=(15/17)Q_{C_N}. Hence Q_{D_half}>=(29/34)Q_{C_N}>=(3/4)Q_{C_N}. On low-cut graphs F<=0 and the downward approximation gives the upper inequality. At a high-cut witness put all U coordinates at zero, so the energies of C_U and B_|U| vanish. The excess numerator is at least lambda g n^4/4, while Q_{C_N}<=N^4/24 and is positive. The resulting relative gap is at least delta(4/104)^4, a fixed positive constant.

The fraction of constraints in C_rest tends to 1-(100/104)^4<0.15. The all-U approximant has o(N^4) supports. For all sufficiently large n, at most half the complete source support is retained; disjoint-copy padding of the source graph enforces that fixed threshold in polynomial time. This is a deterministic constant-gap reduction with genuine deletion, but the support remains Theta(N^4). It is a separate statement from Theorem B.

## 6. Exact diagnostics and limits of the evidence

The analytic proofs above address all real assignments, including coincident endpoints, tied coordinate orders, logical coordinates outside the interval of the anchor means, and the zero-energy subspace. Finite diagnostics serve to detect algebraic and normalization errors. Exact integer and rational arithmetic checks include 729 double-well cases, 10,000 root-Lipschitz cases, 4,096 six-coordinate synchronization cases, 3,125 fixed-order full-space Gram cases, 200 anchor normalization checks, 600 low-cut expression probes, and an explicit high-cut witness. The source ratios 7/8 and 3/4 used for two small diagnostic graphs are merely test parameters, not a claimed numerical PCP hardness threshold.

Separate sampling diagnostics cover 3,125 unordered five-coordinate identities, 6,250 local Gram inequalities, 85 exact positive principal minors for dimensions 5 through 14, 480 sorting-cone energy comparisons including ties and negative values, 30 exhaustive Bernoulli expectation checks, and 1,024 scaling checks. These tests do not execute the asymptotically padded hardness reduction at its extremely large fixed threshold, and they do not replace the concentration or complexity proofs. The proofs give a polynomial-time bit algorithm and explicit rational bounds; the experiments claim only the finite checks just listed.

The fixed gap constants are deliberately conservative. The arguments do not optimize epsilon or its hidden support constant. They do not derandomize the near-quadratic reduction, supply a classification of general predicates, establish hardness for every certificate system, or rule out efficient checks on a suitably designed constructor's output. Such distinctions are essential to comparing this result with existing positive sparsification algorithms.

## References for the main text

- [KPS-SPECTRAL25] S. Khanna, A. Putterman, M. Sudan. *A Theory of Spectral CSP Sparsification*. ICALP 2025, Article 107. DOI: [10.4230/LIPIcs.ICALP.2025.107](https://doi.org/10.4230/LIPIcs.ICALP.2025.107). The published text supplies the energy definition and the constructive comparison.
- [KPS-STOC25] S. Khanna, A. Putterman, M. Sudan. *Efficient Algorithms and New Characterizations for CSP Sparsification*. STOC 2025, 407–416. DOI: [10.1145/3717823.3718205](https://doi.org/10.1145/3717823.3718205). Relevant algorithm sections were inspected in the [author manuscript](https://arxiv.org/html/2404.06327v2).
- [KPS-SODA24] S. Khanna, A. Putterman, M. Sudan. *Code Sparsification and its Applications*. SODA 2024, 5145–5168. DOI: [10.1137/1.9781611977912.185](https://doi.org/10.1137/1.9781611977912.185). Comparison here is limited to the official abstract and metadata.
- [BG-STOC25] J. Brakensiek, V. Guruswami. *Redundancy Is All You Need*. STOC 2025. DOI: [10.1145/3717823.3718212](https://doi.org/10.1145/3717823.3718212). Combinatorial sparsification characterization; not a proof dependency.
- [CK-JACM09] J. Chuzhoy, S. Khanna. *Polynomial Flow-Cut Gaps and Hardness of Directed Cut Problems*. Journal of the ACM 56(2), Article 6, 6:1–6:28, 2009. DOI: [10.1145/1502793.1502795](https://doi.org/10.1145/1502793.1502795). Section 5, Theorem 5.1 of the [December 2008 author final manuscript](https://cjulia.ttic.edu/papers/dir-multicut-journal.pdf) supplies the degree-1-to-3 fixed-gap Max-Cut interface.
- [AK-TCS00] P. Alimonti, V. Kann. *Some APX-completeness results for cubic graphs*. Theoretical Computer Science 237(1–2), 123–134, 2000. DOI: [10.1016/S0304-3975(98)00158-3](https://doi.org/10.1016/S0304-3975(98)00158-3). Earlier bounded-degree Max-Cut hardness underlying the cited interface.
- [GM-STACS26] E. Grigorescu, A. Moayyedi. *On the Hardness of the One-Sided Code Sparsifier Problem*. STACS 2026, Article 47. DOI: [10.4230/LIPIcs.STACS.2026.47](https://doi.org/10.4230/LIPIcs.STACS.2026.47).
- [GR-WAOA17] G. Goranci, H. Raecke. *Vertex Sparsification in Trees*. WAOA 2016 revised selected papers, LNCS 10138, 2017. DOI: [10.1007/978-3-319-51741-4_9](https://doi.org/10.1007/978-3-319-51741-4_9). Theorem 5.3 is the fixed-star supplied-candidate checking comparison.
- [CLTZ-JACM18] T.-H. H. Chan, A. Louis, Z. G. Tang, C. Zhang. *Spectral Properties of Hypergraph Laplacian and Approximation Algorithms*. Journal of the ACM 65(3), Article 15, 2018. DOI: [10.1145/3178123](https://doi.org/10.1145/3178123).
- [M-THIN25] A. Moayyedi. *Thin Tree Verification is coNP-Complete*. [arXiv:2512.25043](https://arxiv.org/abs/2512.25043). Preprint; exact verification comparison.
- [KPS-UNIFIED26] S. Khanna, A. Putterman, M. Sudan. *A Unified Theory of Sparsification*. [arXiv:2607.16126](https://arxiv.org/abs/2607.16126). Only abstract/indexed material was available for this comparison.
- [BKMT26] A. Basu, P. Kothari, R. Meka, S. Tudose. *Optimal Sparsifiers for Abelian Cayley Graphs*. [arXiv:2607.08261](https://arxiv.org/abs/2607.08261). Only abstract/indexed material was available for this comparison; no theorem from this preprint is assumed.


# Appendix A. Fixed-arity classification and the original weighted-source results

The following complete proofs retain the earlier mathematical statements, including their quantitative gaps and the limitation of the light-padding half-support result. They are written in Chinese, with their original local theorem and equation numbers. Main-text claims about fixed complete sources are separate and do not retroactively change these hypotheses.

### 摘要

给定两个正有理权重的 XOR 约束系统，能否在多项式时间内判断它们对所有连续赋值的阈值谱能量都相差不超过四分之一？本文给出全部固定正整数元数的认证复杂性二分：一元与二元属于 P，每个固定元数 \(r\ge3\) 的纯 XOR 认证均为 coNP-complete。失败实例总有编码长度为输入长度多项式的有理反例。困难性可以保持每条约束的标签互异、同支撑正权和两种固定权重比；区别全域有效与额外相对违反至少 \(1/2{,}000{,}000\) 的实例仍然困难。

另一种包装使候选支持恰好是源支持的一半，并保持固定相对灰区 \(1/5{,}000{,}000\)。这是真实的约束数减少，但删掉的是有统一能量上界的轻权补入项；本文不把这一构造解读成删除大量能量、无权源或特定稀疏化算法输出上的困难性。

核心论证是对全连续域有效的互补端点罚项、奇偶不同的辅助变量同步器以及定量纯元数提升。奇数分支需要固定零锚点并控制绝对位置；有理证书证明使用含首间距的排序单纯形。全部固定元数共用同一间隙来源和精确常数控制。

本附录第1—8节给出纯四元结果的完整证明，第9—18节给出全部固定元数的结论。此处的源权重可随实例变化；本附录不提供一般布尔谓词分类，也不排除特殊构造附带高效充分证书。

### 1. 问题、已有工作与贡献边界

Khanna、Putterman、Sudan 的谱 CSP 定义对阈值舍入后约束满足概率取平方，再按非负权重求和 [KPS25]。对于 XOR，这个定义把图的平方差能量推广到更高元约束。原文摘要及 §1.1.1 把对给定候选作通用认证与谱方法的可用性联系起来。

已有一般共正性判定困难 [MK87]、有理二次规划的 NP 成员性 [V90]，以及 MAX-CUT 的归约与间隙困难理论 [GJS76, TSSW00, H01]。这些结论本身并不说明受严格约束的四元 XOR 能量能够实现相同困难。本文所保留的增量是这样的实现，并同时保持纯四元、不同变量标签、同支撑正权、固定误差和固定违反间隙。短有理证书与 PCP 来源在本文中是基础工具，不计作新的通用理论。

2026 年的统一稀疏化预印本 [KPS26] 的可得摘要讨论以非冗余度为基础的结构性刻画；此处不以未取得的完整证明排除本稿范围的已有结果。另一个更直接的计算近邻是单侧线性码稀疏化 [GM26]：该文证明最小支撑优化困难，Theorem 5 还把给定集合的离散厚度认证与最近码字条件等价。因而不能将本稿称为首个稀疏化计算困难结果。离散码条件本身没有给出连续平方阈值能量的 NO 可靠性；第 8 节的五变量例子显式分离这两类条件。本文的新证明必须补上这一连续控制，并保持固定四元结构和固定相对间隙。

本文使用的近邻核查未发现上述工作已给出同一通用认证定理，不把有限查新写成全球首创认证。对 [MK87]、[V90] 实际取得的是出版社摘要；二者不承担本稿证明中的任何缺失步骤。

#### 定义 1（谱能量与认证语言）

对偶数大小的互异变量标签集合 \(e\)，将该集合上的实数值排序为
\(t_1\le\cdots\le t_{2r}\)，定义
\[
 s_e(x)=\sum_{j=1}^{r}(t_{2j}-t_{2j-1}),\qquad q_e(x)=s_e(x)^2.
\]
排序中出现相同数值不影响定义。四个标签不同不要求这四个坐标的数值不同。

加权实例 \(C=(V,E,w)\) 的能量为
\[
 Q_C(x)=\sum_{e\in E} w_e q_e(x),\qquad w_e\in\mathbb Q_{\ge0}.
\]
权重和变量编号采用二进制编码；删除零权项并合并重复支撑。若只编码最大标签而未显式列出变量表，先将出现于约束的活动标签压缩为连续编号，未出现的标签可统一赋零；活动变量数不超过约束数的四倍。本文认证语言 \(\mathrm{VERIFY}_4\) 的有效输入为两个纯四元实例，接受条件为
\[
 \frac34 Q_C(x)\le Q_D(x)\le\frac54 Q_C(x)
 \quad\text{对所有 }x\in[0,1]^V. \tag{1}
\]
一般输入可用两者支撑的并集表示；困难性在正权、同支撑子类已经成立。输入不含严格压缩支撑的附加承诺。

#### 引理 2（定义桥与不变性）

在 \([0,1]^V\) 上，\(q_e\) 等于共同均匀阈值舍入后 XOR 为奇数的概率平方。对于偶数元约束，全部实数上的 \(q_e\) 在共同平移下不变，在数值乘以实数 \(c\) 后乘以 \(c^2\)，并且在布尔赋值上等于奇偶谓词值。

证明：阈值使奇偶为奇数的区间恰为交替的相邻排序区间，其总长度是 \(s_e\)。共同平移保持间距；正缩放按比例改变长度，负缩放只反转排序。布尔值仅有 0、1，故长度为 0 或 1。证毕。

#### 定理 3（精确认证与二元边界）

\(\mathrm{VERIFY}_4\) 是 coNP-complete，即使额外限定：

1. 每个约束恰含四个不同变量标签；
2. 两个实例支撑相同，所有权重严格为正；
3. 每个支撑上的权重比 \(w_D/w_C\) 属于 \(\{3/4,7/4\}\)；
4. 下侧不等式在全部赋值上自动成立。

归约增加至 \(2n+7\) 个变量，使用 \(O(n+m)\) 个约束和多项式编码长度的权重，其中 \(n,m\) 是源图的顶点数、边数。相应的纯 2-XOR 认证在多项式时间内可解。本定理只比较二元与四元；第9—18节进一步处理全部固定 XOR 元数，仍不声称所有布尔谓词的分类。

#### 定理 4（固定灰区）

取固定有理数 \(\gamma_0=1/2{,}000{,}000\)。在定理 3 的全部结构限制下，仍难以区别以下两个承诺集合：

- VALID：式 (1) 对所有赋值成立；
- INVALID：存在 \(x\) 满足 \(Q_C(x)>0\) 且
  \(Q_D(x)\ge(5/4+\gamma_0)Q_C(x)\)。

存在从一个 NP-hard 间隙问题到 INVALID／VALID 的多项式映射。因此，一个对这两个集合都正确的确定性多项式判别器将推出 \(P=NP\)。间隙内的其他输入可任意回答。本文不声称 \(\gamma_0\) 最优，也不排除允许更大灰区的算法。

### 2. 对全部连续赋值有效的端点约束

#### 引理 5（互补端点罚项）

对任意实数 \(x,y,a,b\)，令
\[
 P(x,y;a,b)=q_4(x,y,a,b)+(x+y-a-b)^2,
\]
\[
 E(x,y;a,b)=\min\{(x-a)^2+(y-b)^2,\ (x-b)^2+(y-a)^2\}.
\]
则 \(P\ge2E\)，且 \(P=0\) 当且仅当 \((x,y)=(a,b)\) 或 \((b,a)\)。

证明：由对称性可设 \(x\le y,\ a\le b\)。单调匹配最小化平方距离，故
\(E=(x-a)^2+(y-b)^2\)。区间 \(I=[x,y]\)、\(J=[a,b]\) 的对称差长度恰为
\(s_4(x,y,a,b)\)。它至少是两区间长度差的绝对值。因此
\[
 q_4(x,y,a,b)\ge\big((y-x)-(b-a)\big)^2.
\]
另一方面，
\[
 2E=(x+y-a-b)^2+\big((y-x)-(b-a)\big)^2.
\]
两式相加即得不等式；零点由 \(E=0\) 与直接代入确定。此证包括区间分离、包含、交叠、端点相等以及 \(a=b\)。证毕。

#### 恒等式 6（二元展开）

\[
 (x+y-a-b)^2=(x-a)^2+(x-b)^2+(y-a)^2+(y-b)^2
 -(x-y)^2-(a-b)^2. \tag{2}
\]
这是展开平方得到的恒等式。故 \(P\) 可写为一个四元项与六个带符号二元项。带符号仅用于中间表达式，最终两个实例的权重都为正。

### 3. 从精确 MAX-CUT 到连续能量符号

取简单无权图 \(G\)，具有 \(n\) 个顶点、\(m\ge1\) 条边和最大度
\(\Delta\ge1\)。取整数 \(1\le K\le m\)，记最大割大小为 \(c(G)\)。
每个顶点引入 \(x_i,y_i\)，另引入两个公共端点 \(a,b\)。令
\[
 M=\Delta(4m+1)+1,
\]
\[
 H=\sum_{\{i,j\}\in E(G)}(x_i-x_j)^2
 -(K-\tfrac12)(a-b)^2-M\sum_i P(x_i,y_i;a,b). \tag{3}
\]

#### 引理 7（连续可靠性与布尔见证）

若 \(c(G)\le K-1\)，则对全部实数赋值，
\[
 H\le-\tfrac14 d^2-2E_{\rm err},\qquad d=|a-b|, \tag{4}
\]
其中 \(E_{\rm err}\) 为各对 \((x_i,y_i)\) 到最近互补端点对的平方误差之和。
若 \(c(G)\ge K\)，则存在布尔赋值使 \(H\ge1/2\)。

证明：对每对坐标选择最近的互补端点对 \((v_i,v_i')\)，相等时任取一个；
记 \(e_i=x_i-v_i,\ f_i=y_i-v_i'\)。即使 \(a=b\)，此选择及所有不等式仍有效。
取 \(\tau=1/(4m)\)，逐边使用 Young 不等式：
\[
 {\cal E}_G(x)\le(1+\tau){\cal E}_G(v)
 +(1+\tau^{-1}){\cal E}_G(e).
\]
端点向量给出 \({\cal E}_G(v)\le c(G)d^2\)，且
\({\cal E}_G(e)\le2\Delta\sum_i e_i^2\)。引理 5 给出
\(\sum P_i\ge2\sum(e_i^2+f_i^2)\)。
在 NO 情形，端点项系数至多
\[
 (1+\tau)(K-1)-(K-\tfrac12)
 =-\tfrac12+\frac{K-1}{4m}\le-\tfrac14.
\]
\(e_i^2\) 的系数至多
\(2\Delta(4m+1)-2M=-2\)，\(f_i^2\) 的系数至多 \(-2\)。
这证明式 (4)。在 YES 情形取 \(a=0,b=1\)，\(x_i\) 为一份至少含 \(K\)
条边的割的指示值，\(y_i=1-x_i\)。全部罚项为零，得到 \(H\ge1/2\)。证毕。

### 4. 五变量同步与纯四元转换

在式 (3) 中使用式 (2)，聚合相同二元项，写其系数为 \(h_{uv}\)，并令
\[
 W=\sum_{\{u,v\}}|h_{uv}|.
\]
引入五个新标签 \(z_1,\ldots,z_5\)，定义
\[
 J(z)=\sum_{j=1}^5q_{\{z_1,\ldots,z_5\}\setminus\{z_j\}}(z). \tag{5}
\]

#### 引理 8（同步强度与替换误差）

令 \(u=|z_1-z_2|\)，则
\[
 J\ge\tfrac12\operatorname{diam}(z)^2\ge\tfrac14u^2. \tag{6}
\]
对任意两个原坐标 \(v,w\)，
\[
 \left|\sqrt{q_4(v,w,z_1,z_2)}-|v-w|\right|\le u,
\]
\[
 |q_4(v,w,z_1,z_2)-(v-w)^2|
 \le2|v-w|u+u^2. \tag{7}
\]

证明：排序五个辅助值后记四个非负间距为 \(g_1,\ldots,g_4\)。
删除最大值和删除最小值的两项分别为
\((g_1+g_3)^2\)、\((g_2+g_4)^2\)，其和至少为总直径平方的一半。
式 (7) 的第一式来自两区间对称差长度与任一区间长度之差不超过另一区间长度。
第二式用两非负数平方差因式分解。证毕。

将每个二元项 \((v-w)^2\) 替换为 \(q_4(v,w,z_1,z_2)\)，保持原四元项，
所得带符号纯四元表达式记为 \(\widetilde H\)。令
\(R=d^2+E_{\rm err}\)。每个原坐标都有一个在 \(\{a,b\}\) 中的舍入值，故
\[
 |v-w|^2\le3R.
\]
结合式 (7) 与 Cauchy–Schwarz，
\[
 |\widetilde H-H|
 \le2\sqrt3 W\sqrt R\,u+Wu^2
 \le R/8+(24W^2+W)u^2. \tag{8}
\]

#### 引理 9（纯四元实现）

取 \(N=96W^2+4W\)，并令
\[
 H_4=\widetilde H-NJ. \tag{9}
\]
在原图 NO 情形，\(H_4\le-R/8\le0\) 对所有实数赋值成立；在 YES 情形，
存在布尔赋值使 \(H_4\ge1/2\)。

证明：NO 情形由式 (4)、(6)、(8) 立即得到，实际还保留
\(-d^2/8-15E_{\rm err}/8\)。YES 情形采用引理 7 的布尔赋值，
并将所有辅助值设为零。此时 \(J=0\)，每个替换项精确等于原二元项，
所以 \(H_4=H\ge1/2\)。证毕。

每条替换约束含两个互异原标签和两个互异新标签；原四元罚项含
\(x_i,y_i,a,b\)；同步约束是五标签的四元子集。因此没有重复标签。
输出变量数为 \(2n+7\)，约束数不超过 \(m+7n+6\)。
\(W,N\) 为可用精确有理运算计算的多项式位长数。

### 5. 从带符号表达式到正权实例

聚合 \(H_4\) 的同支撑项并删除零项，记
\[
 H_4=\sum_e h_e q_e,\qquad U=\sum_e|h_e|q_e.
\]
定义最终两个实例：
\[
 Q_C=2U,\qquad Q_D=\tfrac54Q_C+H_4. \tag{10}
\]

#### 引理 10（正权与下侧承诺）

两实例支撑相同，权重严格为正，权重比只取 \(3/4\) 或 \(7/4\)。
对全部赋值，\(Q_D\ge(3/4)Q_C\)，而
\[
 Q_D\le\tfrac54Q_C\quad\Longleftrightarrow\quad H_4\le0.
\]

证明：每项源权重是 \(2|h_e|\)，目标权重是
\((5/2)|h_e|+h_e\)。当 \(h_e\) 为正、负时分别得到两个规定比值。
又因 \(-U\le H_4\le U\)，下侧不等式成立。上侧等价式由定义直接得到。
所有权重可同时乘以共同分母变成正整数，判定不变。证毕。

引理 7、9、10 给出 MAX-CUT 的 YES 到认证失败、NO 到认证成功的多项式归约。
标准简单无权 MAX-CUT 的 NP-completeness [GJS76] 因而给出定理 3 的 coNP-hardness。
这一步没有在连续问题中假定赋值只能取布尔值。

#### 推论 11（精确归约中的显式间隙）

令 \(B_0=2m+7nM\)。在引理 9 的 YES 见证处，
\[
 \frac{Q_D}{Q_C}\ge\frac54+\frac1{4B_0}.
\]
证明：不含辅助同步项时的系数绝对值和至多 \(B_0\)，布尔能量均不超过 1，
同步项全为零，所以 \(Q_C\le2B_0\)。由 \(H_4\ge1/2\) 得结论；
该正值也排除了 \(Q_C=0\)。此间隙是显式逆多项式量。证毕。

### 6. 为什么失败一定有短有理数证书

#### 引理 12（有理二次型的严格正见证）

给定有理对称矩阵 \(A\)，若某个非负、坐标和为 1 的向量 \(y\)
满足 \(y^\mathsf TAy>0\)，则存在具有相同性状的有理向量，其分子分母位长
由矩阵输入长度的多项式控制。

证明：在紧单纯形上取二次型的最大点 \(y^*\)，其值正。
令 \(S\) 为正坐标支撑。面内一阶条件给出
\(A_{SS}y^*_S=\lambda{\bf1}\)，且 \(\lambda>0\)。
考察有理多面体
\[
 {\cal P}=\{(v,\ell):v\ge0,\ {\bf1}^{\mathsf T}v=1,\
 A_{SS}v=\ell{\bf1}\}.
\]
它非空且有界，因为 \(v\) 属于单纯形，\(\ell\) 是某一行矩阵元素的凸组合。
任意两个可行点满足
\[
 \ell=v'^\mathsf TA_{SS}v=v^\mathsf TA_{SS}v'=\ell',
\]
所以全部可行点的末坐标都等于同一个正数 \(\lambda\)，并且
\(v^\mathsf TA_{SS}v=\lambda>0\)。
取该有界有理多面体的一个顶点。清分母后，取定义该顶点的满秩等式与活跃约束，
用 Cramer 法则及行列式乘积界，得到坐标分子分母的多项式位长界。
将 \(S\) 外坐标补零即可。这里没有要求矩阵可逆或最优点唯一。证毕。

#### 定理 13（认证补语言属于 NP）

式 (1) 任一侧失败，都存在位长为原输入长度多项式的有理违反赋值。

证明：取相应的正违反量 \(f\)。它是平移不变、二次齐次的分段有理二次函数。
若违反点为常向量则全部能量为零，矛盾。因此可将其平移缩放到最小值 0、
最大值 1。固定该点的一个全局排序 \(\pi\)，用非负相邻间距
\[
 y_j=x_{\pi(j+1)}-x_{\pi(j)},\qquad \sum_jy_j=1
\]
表示这个闭排序区域。每项四元能量在此区域都是固定线性式的平方，
所以 \(f=y^\mathsf TAy\)，其中 \(A\) 的位长为输入长度的多项式。
应用引理 12，取累计间距并逆置换，即得短有理违反赋值。
验证者直接排序四元值、精确计算能量并比较有理数，运行时间为多项式。
相同值和零间距允许，闭排序区域保证还原后仍使用正确分段表达。证毕。

结合第 5 节即得定理 3 的 coNP-completeness。
引理 12 是本文所需严格正号版本的自含证明，并不把一般二次规划复杂性当作新发现。

#### 命题 14（二元认证的多项式算法）

纯二元能量是 \(x^\mathsf TL_Cx\)，其中 \(L_C\) 为有理加权 Laplacian。
式 (1) 等价于两个有理对称矩阵
\[
 L_D-\tfrac34L_C,\qquad \tfrac54L_C-L_D
\]
均为半正定。因为它们消去常向量，任何实数违反向量都能平移、正缩放进立方体。
半正定性可通过精确有理对称消元在多项式时间内判定：正对角枢轴取 Schur 补，
负对角立即拒绝，零对角但该行存在非零项则有负的二阶主子式，零行删去。
分数消元的位长受子行列式界控制。故二元问题属于 P。证毕。

### 7. 固定灰区：排除仅由精确边界造成的困难

#### 引理 15（所用经典 MAX-CUT 间隙）

存在固定有理数 \(T\in[9,61]\)，使正有理权图的以下承诺区别为 NP-hard：
\[
 c(G)\ge\alpha m \quad\text{与}\quad c(G)\le\beta m,
 \qquad \alpha=\frac{71}{8T},\quad \beta=\frac{69}{8T}, \tag{11}
\]
其中 \(m\) 为总边权。可先统一缩放使最小正边权至少为 1，并删除孤点，
从而 \(m\ge1,\ n\le2m\)。

来源与推导：Håstad 的 MAX-E3-LIN2 间隙定理 [H01, Theorem 5.4 及证明]
在固定参数下给出可满足权重比例至少 \(7/8\) 与至多 \(5/8\) 的困难区别；
证明中的更强 NO 界可放宽为此值。Trevisan 等的 [TSSW00, Lemmas 4.2–4.3]
提供严格 8-gadget 和 9-gadget。所谓严格，指原约束满足、违反时，
辅助变量优化值分别为 \(k,k-1\)。

在 PC0 的 8-gadget 上增加一条独立的权 1 边；PC1 的 9-gadget 依原引理
是原 8-gadget 增加一条权 1 边并释放旧固定顶点。因此这两种新 gadget
总权均为同一固定 \(T\)，最优值都为满足时 9、违反时 8。
各辅助块在固定原变量后独立优化；所有固定零顶点可合并为一个顶点，
再利用全局割互补去掉“固定为零”的限制 [TSSW00, Proposition 4.1]。
于是按源约束权重组合后，两个最优割比例分别至少
\((8+7/8)/T\)、至多 \((8+5/8)/T\)，即式 (11)。

公开 PC0 gadget 至多 16 个顶点、每条非零边权为 \(1/2\)，所以
\(T\le\binom{16}{2}/2+1=61\)；最优值为 9 保证 \(T\ge9\)。
\(T\) 是由该有限公开 gadget 指定的常数，不是输入中隐藏的自由参数。
这里使用所引 PCP 定理及明确有限 gadget 的既有结论，不将它们计为新的证明成果。

#### 引理 16（按度设置罚项）

对式 (11) 的图，记加权度数为 \(d_i\)，令
\[
 g=\alpha-\beta=\frac1{4T}\ge\frac1{244},\quad
 \tau=\frac{g}{4\beta}=\frac1{138},\quad
 M_i=139d_i+1,\quad t=\frac{\alpha+\beta}{2}m.
\]
以
\[
 H={\cal E}_G(x)-t(a-b)^2-\sum_iM_iP_i \tag{12}
\]
替代式 (3)。在 NO 情形，
\[
 H\le-\frac{g m}{4}d^2-2E_{\rm err}\le-\frac{R}{976}. \tag{13}
\]
在 YES 情形，布尔端点见证满足 \(H\ge m/488\)。

证明：逐边 Young 不等式给
\({\cal E}_G(e)\le2\sum_i d_i e_i^2\)。
\(M_i\) 恰抵消此误差并保留 \(-2E_{\rm err}\)；
端点项系数是
\(((1+\tau)\beta-(\alpha+\beta)/2)m=-g m/4\)。
其余由 \(m\ge1\) 和 \(g\ge1/244\) 得到。YES 见证令全部 \(P_i=0\)，
其割能量超过 \(t\) 至少 \(g m/2\)。证毕。

#### 引理 17（保留固定相对违反）

对式 (12) 的二元系数绝对和仍记为 \(W\)。
沿第 4 节作纯四元替换，但使用
\[
 N=23424W^2+4W. \tag{14}
\]
NO 情形的 \(H_4\) 在全域非正。YES 情形在辅助变量全相等的布尔见证处，
\[
 H_4\ge m/488,\qquad Q_C\le3924m. \tag{15}
\]

证明：取 \(c_0=1/976\)，式 (8) 的 Young 参数改为 \(c_0/2\)，得到
\[
 |\widetilde H-H|\le(c_0/2)R+(6W^2/c_0+W)u^2.
\]
式 (14) 配合 \(J\ge u^2/4\) 抵消后一项，所以
\(H_4\le-c_0R/2\)。
YES 见证中 \(J=0\)，不会把巨大的同步权重带入源能量分母。
非同步部分的系数绝对和满足
\[
 B\le m+t+7\sum_iM_i
 \le2m+7(278m+n)\le1962m.
\]
这里 \(t\le m\) 来自 \(T\ge9\)，而 \(n\le2m\) 来自引理 15 的缩放。
布尔项均至多为 1，故 \(Q_C\le2B\le3924m\)。证毕。

将式 (15) 代入式 (10)，有
\[
 \frac{Q_D}{Q_C}\ge\frac54+\frac1{488\cdot3924}
 =\frac54+\frac1{1{,}914{,}912}
 >\frac54+\frac1{2{,}000{,}000}.
\]
这证明定理 4。加权源图上数值权重不必由源图的位长多项式控制；
所需且已经保证的是输出的编码位长为多项式。对于第 3 节的无权图归约，
数值大小本身也为多项式。

### 8. 解释、复核与适用限制

#### 例 18（布尔认证不能代替连续认证）

取五个变量上的全部五个四元子集，记 \(e_+=\{1,2,4,5\}\)，并令
\[
 H=q_{e_+}-\sum_{e\ne e_+}q_e,\qquad
 Q_C=2\sum_e q_e,\qquad Q_D=\tfrac54Q_C+H.
\]
这仍是同支撑正权、权重比属于 \(\{3/4,7/4\}\) 的纯四元实例对。
在任意布尔赋值下，五个四元 XOR 输出的总奇偶为偶数，因为每个输入位出现四次。
若正系数项为 1，至少还有一个负系数项为 1；若它为 0，结论直接成立。
因此全部布尔赋值都满足 \(H\le0\)，下侧不等式也由引理 10 自动成立。

然而在 \(x=(1,0,2/3,0,0)\) 处，
\[
 (q_{1234},q_{1235},q_{1245},q_{1345},q_{2345})
   =\tfrac19(1,1,9,1,4).
\]
于是 \(H=2/9,\ Q_C=32/9\)，且
\[
 Q_D/Q_C=21/16>5/4.
\]
这个例子不否认离散源问题可以通过额外归约用于本问题；它排除的是直接把
“对全部布尔赋值有效”认作“对全部连续赋值有效”。第 2—4 节的罚项与同步器
正是为后一个全量词结论建立可靠性。

这个结果刻画的是检查任意给定候选的最坏情况困难。谱稀疏化的存在性、
随机多项式构造、特殊输出上的充分证明，以及在更宽灰区内判别，都是不同的问题。
固定灰区的困难也不能扩写成“任何近似认证都不可能”。复杂性障碍使用标准
\(P\ne NP\) 的算法解释；coNP-completeness 本身是归约和证书的无条件分类结果。

本文的连续可靠性不是由有限网格推断。网格、精确算术和两种实现只用于寻找错误，
一般结论由引理 5—17 的全量词证明承担。相等端点、坐标并列、零间距、
四标签同数值、零源能量、聚合后零系数和同步权重对比值分母的影响均已在证明中处理。


### 9. 结论与输入模型

**定义19（全元数 XOR 阈值谱能量）。**
对 \(r\ge1\) 个不同变量标签的约束 \(e\)，在 \(x\in[0,1]^V\) 上令
\[
 s_e(x)=\int_0^1
 \mathbf1\!\left[\bigoplus_{v\in e}\mathbf1[x_v\ge\theta]=1\right]\,d\theta,
 \qquad q_e(x)=s_e(x)^2.
\]
每个加权实例的能量为 \(Q_C=\sum_e w_e q_e\)，权重为二进制编码的非负有理数；
合并重复支撑并删除零权。变量标签互异不要求坐标数值互异。
谱认证仍指
\[
 \tfrac34Q_C(x)\le Q_D(x)\le\tfrac54Q_C(x)
 \quad\text{对所有 }x\in[0,1]^V. \tag{S1}
\]

**定理20（固定元数的完整二分）。**
对于每个固定整数 \(r\ge1\)，上述纯 \(r\)-XOR 认证在 \(r=1,2\) 时属于 P，
在每个 \(r\ge3\) 时为 coNP-complete。困难性可同时保持：

1. 每条约束恰有 \(r\) 个不同标签；
2. \(C,D\) 同支撑且权重严格为正；
3. 每条权重比属于 \(\{3/4,7/4\}\)；
4. 下侧不等式在全部赋值上自动成立。

此外，所有固定 \(r\ge3\) 可使用同一个常数
\(\gamma_0=1/2{,}000{,}000\)，得到 VALID 与存在正源能量见证使
\(Q_D\ge(5/4+\gamma_0)Q_C\) 的 INVALID 之间的承诺困难性。
这里的常数不随 \(r\) 改变。

**定理21（候选严格保留一半支撑）。**
对于每个固定 \(r\ge3\)，认证仍然 coNP-complete，即使
\[
 |\operatorname{supp} C|=2|\operatorname{supp}D|,\qquad
 \operatorname{supp}D\subsetneq\operatorname{supp}C.
\]
两个实例的每个非零权重均为正，保留约束上的比值仅为
\(\{1,3/2\}\)，删除约束上的比值为 \(0\)，下侧不等式仍全域成立。
固定额外相对违反可以取 \(\gamma_1=1/5{,}000{,}000\)。

定理21 的权重比限制与定理20 不同，不能仍称为
\(\{3/4,7/4\}\) 的同支撑结论。它研究给定候选的认证，不是寻找最小支撑的优化问题。

### 10. 所有元数的排序公式

**引理22（奇偶排序公式）。**
将一个约束的非负数值排序为 \(t_1\le\cdots\le t_r\)。共同阈值的奇偶区间给出
\[
 s_r(t)=
 \begin{cases}
 (t_2-t_1)+(t_4-t_3)+\cdots+(t_r-t_{r-1}),&r\text{ 偶},\\
 t_1+(t_3-t_2)+(t_5-t_4)+\cdots+(t_r-t_{r-1}),&r\text{ 奇}.
 \end{cases} \tag{S2}
\]
在立方体上这正是定义中的概率。奇数元数的第一段区间从 \(0\) 开始，不能遗漏。

偶数公式可以在全部实数上解释为阈值取于整条实轴时的奇偶区间总长度，
具有平移不变性。奇数公式仅在非负域使用，并在 \([0,\infty)\) 上作长度解释；
它不具有共同平移不变性。二者在各自定义域上均非负，按正数缩放时一次齐次。

对偶数元约束，\(s_r\le\max t-\min t\)；在非负域，对任意元数有
\(s_r\le\max t\)。这些界直接来自互不相交的阈值区间。

### 11. 直接使用原始混合能量

后续提升始终从本节的原始混合能量出发，**不从已经加入巨大同步罚项的四元表达式再次提升**。
否则系数总质量和见证分母的分析可能被不必要地放大。

#### 11.1 偶数目标元数的混合 \(\{2,4\}\) 表达式

**引理23（偶数分支原始表达式与坐标控制）。**
沿用原稿的端点罚项
\[
 P_4(x,y;a,b)=q_4(x,y,a,b)+(x+y-a-b)^2
 \ge2\min\{(x-a)^2+(y-b)^2,(x-b)^2+(y-a)^2\}. \tag{S3}
\]
该不等式对全部实数成立。其证明是：先按 \(x\le y,a\le b\) 排序，
两区间对称差长度至少为长度差绝对值，再用
\[
 2[(x-a)^2+(y-b)^2]
 =(x+y-a-b)^2+[(y-x)-(b-a)]^2.
\]
零点恰为两个互补端点对。平方项展开为四个正二元平方和两个负二元平方。

取图 \(G\) 的变量 \(x_i,y_i\) 及锚点 \(a,b\)，定义
\[
 H={\cal E}_G(x)-t(a-b)^2-\sum_iM_iP_4(x_i,y_i;a,b). \tag{S4}
\]
展开并聚合后仅包含二元和四元能量。设到最近互补端点对的总平方误差为
\(E_{\rm err}\)，\(d=|a-b|\)，\(R=d^2+E_{\rm err}\)。

对于两个不同原变量标签对应的坐标 \(v,w\)，其舍入值都在 \(\{a,b\}\) 内，所以
\[
 |v-w|^2\le3(d^2+\operatorname{err}(v)^2+\operatorname{err}(w)^2)\le3R. \tag{S5}
\]
锚点误差按零处理；若两标签相同，则左边为零，所需界直接成立。
因此每个原二元或四元项均有
\[
 \sqrt{q_e}\le\sqrt{3R}. \tag{S6}
\]

#### 11.2 奇数目标元数的混合 \(\{1,2,3\}\) 表达式

**引理24（奇数分支零锚点表达式）。**
从一开始固定 \(b=0\)，不把它保留为自由变量，并限制原坐标 \(a,x_i,y_i\ge0\)。
此时 \(q_4(x,y,a,0)=q_3(x,y,a)\)，故
\[
 P_3(x,y;a)=q_3(x,y,a)+(x+y-a)^2
 \ge2\min\{(x-a)^2+y^2,\ x^2+(y-a)^2\}. \tag{S7}
\]
这里由 (S3) 代入 \(b=0\) 得到全非负域结论，不是仅布尔结论。
其精确展开为
\[
 P_3=q_3(x,y,a)+q_2(x,a)+q_2(y,a)-q_2(x,y)
       +q_1(x)+q_1(y)-q_1(a). \tag{S8}
\]
每个罚项仍只有七个单位绝对系数项。

定义
\[
 H={\cal E}_G(x)-t a^2-\sum_iM_iP_3(x_i,y_i;a). \tag{S9}
\]
令 \(R=a^2+E_{\rm err}\)，其中每对 \((x_i,y_i)\) 舍入至
\((0,a)\) 或 \((a,0)\)。任何原坐标 \(v\) 满足
\(v^2\le2(a^2+\operatorname{err}(v)^2)\le2R\)。
由 (S2)，全部原一元、二元、三元项均满足 (S6)。
YES 端点见证使用 \(a=1\)、\(x_i\) 为割指示值、\(y_i=1-x_i\)，
此时所有 \(P_3\) 为零。

#### 11.3 两种源图参数共同使用的连续余量

**引理25（两个源承诺的连续余量与系数总质量）。**

**精确来源。** 对简单无权图，记边数 \(m\ge1\)、最大度 \(\Delta\ge1\)，
\(1\le K\le m\)。取
\[
 t=K-\tfrac12,\qquad M_i=M=\Delta(4m+1)+1.
\]
若最大割 \(c(G)\le K-1\)，逐边 Young 不等式取 \(\tau=1/(4m)\) 得
\[
 {\cal E}_G(x)\le(1+\tau)c(G)d^2+
       2(1+\tau^{-1})\Delta\sum_i e_i^2.
\]
用 (S3) 或 (S7) 抵消误差后，偶数分支和奇数分支分别以
\(d=|a-b|\) 和 \(d=a\) 满足
\[
 H\le-\tfrac14d^2-2E_{\rm err}\le-\tfrac14R. \tag{S10}
\]
若 \(c(G)\ge K\)，上述布尔端点见证使 \(H\ge1/2\)。

**固定间隙来源。** 原稿引理15由 Håstad [H01, Theorem5.4及证明] 和
Trevisan等 [TSSW00, Proposition4.1及Lemmas4.2–4.3] 得到固定有理常数
\(T\in[9,61]\) 的正有理权图承诺
\[
 c(G)\ge\alpha m\quad\hbox{或}\quad c(G)\le\beta m,\qquad
 \alpha=\frac{71}{8T},\quad\beta=\frac{69}{8T}. \tag{S11}
\]
此处 \(m\) 是总边权；平行边先合并，最小正边权统一缩放到至少1并删除孤点。
于是 \(m\ge1,n\le2m\)。外部来源只使用这一已经在原稿推导的具体承诺，
不声称本文件重新证明 PCP。

令
\[
 g=\alpha-\beta=\frac1{4T}\ge\frac1{244},\quad
 \tau=\frac g{4\beta}=\frac1{138},\quad
 M_i=139d_i+1,\quad t=\frac{\alpha+\beta}{2}m,
\]
其中 \(d_i\) 为加权度。加权图误差能量不超过 \(2\sum_i d_ie_i^2\)；
逐边 Young 后各 \(M_i\) 抵消该项并留下 \(-2E_{\rm err}\)。
因此两种分支均满足
\[
 H\le-\frac{gm}{4}d^2-2E_{\rm err}\le-\frac{R}{976}
 \quad\text{（低割情形）}, \tag{S12}
\]
而高割情形存在布尔端点见证使
\[
 H\ge\frac{gm}{2}\ge\frac m{488}. \tag{S13}
\]
原始 signed 系数绝对和 \(B\) 满足
\[
 B\le m+t+7\sum_iM_i
 \le2m+7(278m+n)\le1962m. \tag{S14}
\]
对于精确无权来源，相应界是 \(B\le B_0=2m+7nM\)。

### 12. 所有元数的同步器

**定义26（全删一同步器）。**
增加 \(r+1\) 个不同新标签 \(z_1,\ldots,z_{r+1}\)，定义
\[
 J_r(z)=\sum_{j=1}^{r+1}q_{[r+1]\setminus\{j\}}(z). \tag{S15}
\]

**引理27（偶数同步）。** 若 \(r\) 偶，则在全部实数上
\[
 J_r\ge\tfrac12\operatorname{diam}(z)^2.
\]
证明：排序后记 \(r\) 个相邻间距为 \(g_1,\ldots,g_r\ge0\)。
删除最大、最小值两项的根能量分别为奇数编号间距之和与偶数编号间距之和。
两者之和为总直径，平方和至少为总直径平方的一半。
所以 \(J_r=0\) 恰好当所有 dummy 数值相同。

**引理28（奇数零点同步）。** 若 \(r\) 奇且所有 \(z_j\ge0\)，则
\[
 J_r\ge\tfrac12\max_j z_j^2.
\]
证明：设排序值为 \(t_1\le\cdots\le t_{r+1}\)。
删最大和删最小两项的根能量分别为
\[
 A=t_1-t_2+t_3-\cdots+t_r,\qquad
 B=t_2-t_3+t_4-\cdots+t_{r+1}.
\]
二者非负，且 \(A+B=t_1+t_{r+1}\ge t_{r+1}\)。
故 \(A^2+B^2\ge t_{r+1}^2/2\)。
因此在非负域 \(J_r=0\) 恰好当全部 dummy 为零。

奇数同步控制的是绝对位置，不能以仅控制直径的偶数论证替代：
奇数元约束在全部数值同为非零常数时能量一般不为零。

### 13. 通用定量 padding 提升

#### 13.1 单项误差

**引理29（单项阈值扰动界）。**
在偶数分支，目标 \(r\ge4\) 偶，旧项元数 \(k\in\{2,4\}\)。
给旧支撑补上固定选择的 \(r-k\) 个不同 dummy；所补个数为偶数。
令 \(u=\operatorname{diam}(z)\)。在 dummy 最小值以下，所补位全部为1但总奇偶为0；
在最大值以上全部为0。因此新旧阈值奇偶只可能在长度不超过 \(u\) 的区间内不同。

在奇数分支，目标 \(r\ge3\) 奇，旧项元数 \(k\in\{1,2,3\}\)。
令 \(u=\max_jz_j\)。对阈值 \(\theta>u\)，所补 dummy 全部为零；
非负域阈值只从0起算，故新旧奇偶只可能在 \([0,u]\) 内不同。

两种情况均得到
\[
 |\sqrt{q_{e,\mathrm{pad}}}-\sqrt{q_e}|\le u,\qquad
 |q_{e,\mathrm{pad}}-q_e|\le2\sqrt{q_e}\,u+u^2. \tag{S16}
\]
若所补个数为零，误差当然为零，仍满足该界。
所有 dummy 置零时，padding 对全部旧项精确恢复其能量。

#### 13.2 signed 表达式的提升

**引理30（通用定量纯元数提升）。**
将原始混合表达式的所有同支撑项聚合，写为
\(H=\sum_e h_eq_e\)，并设
\[
 W=\sum_e|h_e|.
\]
这里包括全部原一/二/三元项或二/四元项，**不是只取二元系数**。
记逐项 padding 后的表达式为 \(\widetilde H_r\)。
由 (S6)、(S16)，
\[
 |\widetilde H_r-H|
 \le2\sqrt3W\sqrt R\,u+Wu^2
 \le\frac c2R+\left(\frac{6W^2}{c}+W\right)u^2
 \quad(c>0). \tag{S17}
\]
设
\[
 N=4\left(\frac{6W^2}{c}+W\right),\qquad H_r=\widetilde H_r-NJ_r. \tag{S18}
\]
两种同步器都蕴含 \(J_r\ge u^2/4\)，所以只要原 NO 界是 \(H\le-cR\)，就有
\[
 H_r\le-\frac c2R\le0. \tag{S19}
\]
在原 YES 布尔见证处将所有 dummy 设零，则 \(J_r=0\) 且 \(H_r=H\)。
这就是定量通用提升引理；其新增条件与误差参数全部显式列出。

精确来源取 \(c=1/4\)，得到 \(N=96W^2+4W\)；
固定间隙来源取 \(c=1/976\)，得到 \(N=23424W^2+4W\)。
因为直接从原始混合表达式提升，(S14) 没有混入同步系数。

#### 13.3 标签、规模和编码

**引理31（支撑注入、精确计数与位长）。**
padding 仅使用与旧标签不交的新标签，每个支撑内均无重复。
不同旧支撑在 padding 后仍不同：其旧标签交集恰好就是该旧支撑。
同步支撑仅含 dummy，不能与任何 padding 旧项碰撞。

偶数分支变量数是 \(2n+r+3\)，奇数分支是 \(2n+r+2\)。
下面给出精确支撑计数，用于严格半支撑构造。
令 \(\ell\) 为源图不同边的数量，\(m\) 仍为总边权（无权时 \(\ell=m\)）。

展开 (S4) 后，二元项包括：

- \(\ell\) 个图边平方，系数为边权；
- \(4n\) 个 \(x_i/a,x_i/b,y_i/a,y_i/b\) 平方，系数为 \(-M_i\)；
- \(n\) 个 \(x_i/y_i\) 平方，系数为 \(M_i\)；
- 一个 \(a/b\) 平方，系数为 \(\sum_iM_i-t\)。

另有 \(n\) 个四元项，系数 \(-M_i\)。
故二元项数 \(L_2=\ell+5n+1\)，旧项总数为 \(\ell+6n+1\)。

展开 (S9) 后，二元项数 \(L_2=\ell+3n\)；此外有 \(2n+1\) 个一元项
及 \(n\) 个三元项，旧项总数仍为 \(\ell+6n+1\)。
两种来源均满足边权至少1、\(M_i\ge1\)、\(\sum_iM_i-t\ge1\)，
因而这些项全部非零且上述计数无隐藏取消。
精确来源由 \(M\ge4m+2,t\le m\) 得到；加权来源由
\(\sum M_i=278m+n,t\le m\) 得到。

加上 \(r+1\) 个同步项后，
\[
 S:=|\operatorname{supp}H_r|=\ell+6n+r+2. \tag{S20}
\]
\(W\ge1\)，两种 \(c\) 的选择保证 \(N\ge1\)。

对固定 \(r\)，约束与变量数量均为 \(O(n+\ell)\)，权重编码位长为输入长度多项式。
明确列出每个 \(r\)-支撑需要 \(O(r)\) 个标签，所以当 \(r\) 也作为参数时，
构造规模是 \(O(r(n+\ell+r))\) 个标签条目，运行时间为
\(\operatorname{poly}(L+r)\)，其中 \(L\) 为源编码长度。
这里没有声称仅以二进制编码的巨大 \(r\) 的 \(\log r\) 时间就能输出 \(r\) 个标签。
定理20/21 的复杂性分类逐个固定 \(r\) 陈述；其数值间隙常数统一不依赖 \(r\)。

### 14. 同支撑困难与统一固定间隙

**命题32（同支撑正权包装与统一固定间隙）。**
聚合 \(H_r=\sum_e h_eq_e\) 后设
\[
 U=\sum_e|h_e|q_e,\qquad Q_C=2U,\qquad Q_D=\tfrac54Q_C+H_r. \tag{S21}
\]
源权为 \(2|h_e|\)，目标权为 \((5/2)|h_e|+h_e\)，严格为正，
比值为 \(3/4\) 或 \(7/4\)。
由于 \(-U\le H_r\le U\)，下侧不等式自动成立；
上侧等价于 \(H_r\le0\)。

由 (S10)、(S19) 和布尔 YES 见证，精确 MAX-CUT 的 NO 映到认证有效，
YES 映到认证失败。这对每个固定 \(r\ge3\) 都给出 coNP-hardness。
标准简单无权 MAX-CUT 的 NP-completeness 来源仍为 [GJS76]。
空边图、\(K\le0\)、\(K>m\) 等可直接判定的源分支，可分别映至固定有效/无效实例；
这里可用本构造作用于三角形、\(K=3\) 或单边图、\(K=1\) 的固定输入取得这些实例，
或先将来源语言限制为上述已保持 NP-hardness 的非平凡分支。归约实现必须显式处理这些边界。

对固定间隙来源，YES 见证使全部同步项为零，每个 padding 旧项是0或1。
因此 \(U\le B\le1962m\)，而 \(H_r\ge m/488\)。特别地 \(U>0\)，且
\[
 \frac{Q_D}{Q_C}
 \ge\frac54+\frac1{488\cdot3924}
 >\frac54+\frac1{2{,}000{,}000}. \tag{S22}
\]
没有出现 \(r+1\) 倍同步权重，因为它们在同一个见证处的能量严格等于零。

### 15. 真正减少一半支撑的候选

#### 15.1 足够多的不同新约束

**引理33（半支撑扩展所需的互异约束）。**
对每个旧二元支撑 \(\{v,w\}\)，在 \(r+1\) 个 dummy 中选择任意
\(r-2\) 个补齐。选择数为
\(\binom{r+1}{r-2}=\binom{r+1}{3}\)，其中一个已经用于原提升。
故每个旧二元项提供
\[
 a_r=\binom{r+1}{3}-1\ge r\qquad(r\ge3)
\]
个新支撑。不同旧二元项或不同 dummy 子集产生不同约束。
这些新支撑有恰好两个旧标签，因此不与旧一/三/四元项的 padding、
同步项或原固定二元 padding 重合。

因为两种分支都有 \(L_2\ge\ell+3n\)，且 \(\ell\ge1,n\ge2\)，
\[
 a_rL_2\ge r(\ell+3n)\ge\ell+6n+r+2=S.
\]
最后一个不等式的差至少为
\((r-1)+2(3r-6)-r-2=6r-15>0\)。
故可以按确定性词典顺序选取恰好 \(S\) 条互异新约束。
对固定 \(r\) 的枚举规模线性于 \(L_2\)；一般显式参数 \(r\) 时最多
\(O(r^3L_2)\) 个候选，仍为 \(\operatorname{poly}(L+r)\)。

令
\[
 E_{\rm pad}=\frac1S\sum_{\text{所选新约束 }e}q_e. \tag{S23}
\]

#### 15.2 全域能量控制

**引理34（新增约束的全域能量控制）。**
对一个新约束，记同一旧二元支撑的原固定 padding 能量为 \(q_{\rm cur}\)。
由 (S16) 对两种 padding 分别使用，
\[
 q_{\rm extra}\le2(v-w)^2+2u^2
 \le4q_{\rm cur}+6u^2
 \le4q_{\rm cur}+12J_r. \tag{S24}
\]
原二元系数绝对值至少1，且 \(N\ge1\)；该二元 padding 支撑和同步支撑互不相同，
故 \(U\ge q_{\rm cur}+J_r\)。因此
\[
 q_{\rm extra}\le12(q_{\rm cur}+J_r)\le12U,\qquad
 0\le E_{\rm pad}\le12U. \tag{S25}
\]
这里不能把 \(q_{\rm cur}\le U\) 和 \(J_r\le U\) 分别相加来声称系数12；
实际使用的是共同的 \(q_{\rm cur}+J_r\le U\)。

在 YES 布尔端点见证且全部 dummy 为零时，每个新项精确等于
\((v-w)^2\in\{0,1\}\)，所以
\[
 E_{\rm pad}\le1. \tag{S26}
\]

#### 15.3 正权实例、认证与相对间隙

**命题35（严格半支撑包装与统一固定间隙）。**
取固定 \(\delta=1/10000\)，定义
\[
 Q_C^{\rm half}=4U+\delta E_{\rm pad},\qquad
 Q_D^{\rm half}=5U+H_r. \tag{S27}
\]
源支撑包含原 \(S\) 项及新增的 \(S\) 项，目标恰好只保留原 \(S\) 项。
源新增权重为 \(\delta/S>0\)。
原支撑上的源权 \(4|h_e|\)、目标权 \(5|h_e|+h_e\) 都为正，
其比值在 \(h_e<0\) 时为1、\(h_e>0\) 时为3/2。
所以目标是一个真实删除一半互异约束并对保留项不降权的候选。

下侧在全域成立，因为
\[
 Q_D^{\rm half}-\tfrac34Q_C^{\rm half}
 =2U+H_r-\tfrac34\delta E_{\rm pad}
 \ge(1-9\delta)U\ge0. \tag{S28}
\]
NO 情形中
\[
 Q_D^{\rm half}-\tfrac54Q_C^{\rm half}
 =H_r-\tfrac54\delta E_{\rm pad}\le0. \tag{S29}
\]
精确来源的 YES 见证则使右端至少
\(1/2-1/8000>0\)，得到半支撑版本的 coNP-hardness。

固定间隙来源的 YES 见证满足
\[
 Q_D^{\rm half}-\tfrac54Q_C^{\rm half}
 \ge\frac m{488}-\frac1{8000}\ge\frac m{600}, \tag{S30}
\]
其中用了 \(m\ge1\)。
同时
\[
 0< Q_C^{\rm half}\le4B+\delta\le7849m.
\]
所以
\[
 \frac{Q_D^{\rm half}}{Q_C^{\rm half}}
 \ge\frac54+\frac1{600\cdot7849}
 =\frac54+\frac1{4{,}709{,}400}
 >\frac54+\frac1{5{,}000{,}000}. \tag{S31}
\]
新增 \(\delta/S\) 的分母位长为 \(O(\log S)\)，不破坏多项式编码界。

### 16. 奇偶统一的 coNP 成员性

**引理36（全元数的多项式位长有理反例）。**
奇数元数不平移不变，故不能直接沿用原四元稿“最小值移到0”的论证。
下面使用同样适用于奇偶两类的 leading-gap 表示。

无活动变量的空输入能量恒零，直接有效；以下仅讨论活动变量非空的情形。
若某一侧认证失败，则相应 signed 差 \(f(x)>0\)。
全部坐标为零时 \(f=0\)，所以 \(t=\max_i x_i>0\)。
只作正缩放 \(x/t\)，便可假定最大坐标为1，仍在非负立方体内且 \(f>0\)。

取一个全局排序 \(\pi\)，定义
\[
 y_1=x_{\pi(1)},\qquad
 y_j=x_{\pi(j)}-x_{\pi(j-1)}\ (2\le j\le N).
\]
则 \(y\ge0,\sum_jy_j=1\)。对每个约束，某个全局阈值区间是否满足奇偶
仅取决于排序，因而存在 \(a_{e,\pi}\in\{0,1\}^{N}\) 使
\[
 s_e(x)=a_{e,\pi}^{\mathsf T}y,\qquad
 f(x)=y^{\mathsf T}Ay
\]
且 \(A\) 是有理对称矩阵。奇数元数的 leading-gap 系数为1，偶数为0；
相等坐标只产生零间距，闭排序区域上的公式仍有效。

为完整说明短证书：在单纯形上取二次型的严格正最大点，令 \(S\) 为其正坐标支撑。
面内一阶条件给 \(A_{SS}v=\lambda\mathbf1,\ \sum v=1\)。
考虑 \(v\ge0\) 且满足该系统的有理系数多面体。
它非空、有界；对任意两可行点，矩阵对称性给
\(v'^{\mathsf T}Av=\lambda=\lambda'\)，所以全部可行点的目标值是同一正数。
选取一个基本可行点，清分母并对满秩活跃系统使用 Cramer 法则，
得到分子分母多项式位长的有理点。补零、累计间距及逆置换便得短有理违反赋值。

活动变量数不超过输入中实际列出的标签条目总数；矩阵元素是输入有理权的有限和，
其编码长度为输入长度多项式。验证者只需排序每条约束的有理坐标并精确计算能量。
因此，固定 \(r\) 的补语言在 NP；若允许显式列出的元数随输入变化，该成员性论证仍成立。
只编码一个巨大最大标签不增加维数，未出现标签可压缩并赋零。

此论证同时适用于同支撑与半支撑实例，不借助额外的未证实数证书假设。
结合前述困难归约，定理20/21 的 coNP-completeness 部分得到证明。

### 17. 一元与二元可解侧

**命题37（一元可解侧）。**
一元能量 \(q_{\{v\}}(x)=x_v^2\)。合并权重后，认证当且仅当对每个活动坐标
\[
 \tfrac34w_C(v)\le w_D(v)\le\tfrac54w_C(v).
\]
必要性取唯一该坐标为1，其余为0；充分性逐项乘以非负 \(x_v^2\) 后相加。
有理数比较即可在多项式时间内判定。

二元能量是图 Laplacian 二次型。认证等价于
\(L_D-\tfrac34L_C\) 和 \(\tfrac54L_C-L_D\) 均半正定。
它们消去常向量，任何实数负向量可平移、正缩放进立方体，故等价确实是双向。
精确有理对称消元处理正枢轴Schur补、负对角、零行和零对角非零行；
中间数位由子行列式界控制，给出多项式时间。
该算法与本附录命题14一致。

### 18. 本附录结果的范围与边界

上述结果把“纯2可解、纯4困难”扩为整个固定正整数元数XOR族的二分。
奇数分支必须新增固定零锚点的一/二/三元表达式、控制绝对位置的同步器，
并修正小证书的 leading-gap 参数化。通用 padding 引理统一了奇偶分析且保留同一间隙。


然而，所用分析仍主要是原端点罚项、阈值区间扰动、Young估计和同步罚项的短推广。
它不构成一般布尔谓词或场仿射谓词的分类，也没有给出新的PCP理论、
新型近似算法或一般非凸优化框架。

定理21 确实消除了“候选必须同支撑”的语法限制，并保持四元原目标作为 \(r=4\) 子例。
但它是轻权 padding。删除部分总权为 \(\delta\)，且其能量满足
\[
 \frac{\delta E_{\rm pad}}{4U}\le3\delta=0.0003\quad(U>0).
\]
因此，删除的半数支撑在每个赋值处贡献至多基准 \(4U\) 的0.03%能量。
保留项本身承载了原困难的重赋权；本构造没有证明删除大量能量、近最优压缩、
无权源实例或更受限权重模型的认证困难。
事实上保留原项但不改其 \(4|h_e|\) 权重时，删除造成的相对能量损失已被上述界统一控制。

本附录的结论包括固定元数分类、奇数分支的连续语义、
通用提升引理，以及在相同固定元数与标签约束下严格半支撑的稳健嵌入。

### 参考文献

- [KPS25] S. Khanna, A. Putterman, M. Sudan. A Theory of Spectral CSP Sparsification. ICALP 2025. DOI: [10.4230/LIPIcs.ICALP.2025.107](https://doi.org/10.4230/LIPIcs.ICALP.2025.107). [作者完整版](https://arxiv.org/html/2504.16206v1)。核查定义、认证动机及 XOR 能量展开。
- [KPS26] S. Khanna, A. Putterman, M. Sudan. A Unified Theory of Sparsification. [arXiv:2607.16126v1](https://arxiv.org/html/2607.16126v1)。本次仅取得摘要和索引片段；不是本稿证明依赖。
- [TSSW00] L. Trevisan, G. B. Sorkin, M. Sudan, D. P. Williamson. Gadgets, Approximation, and Linear Programming. SIAM Journal on Computing 29(6), 2074–2097, 2000. DOI: [10.1137/S0097539797328847](https://doi.org/10.1137/S0097539797328847). [作者全文](https://people.csail.mit.edu/madhu/papers/1996/gadgets-journ.pdf)。使用 Proposition 4.1、Lemmas 4.2–4.3 及 Figure 4.1 的明确有限结构。
- [H01] J. Håstad. Some Optimal Inapproximability Results. Journal of the ACM 48(4), 798–859, 2001. DOI: [10.1145/502090.502098](https://doi.org/10.1145/502090.502098). [作者全文](https://people.kth.se/~johanh/optimalinap.pdf)。使用 Theorem 5.4 及证明的固定 MAX-E3-LIN2 间隙；作者 PDF 日期为 2002，期刊元数据为 2001。
- [MK87] K. G. Murty, S. N. Kabadi. Some NP-complete Problems in Quadratic and Nonlinear Programming. Mathematical Programming 39, 117–129, 1987. DOI: [10.1007/BF02592948](https://link.springer.com/article/10.1007/BF02592948)。仅核对出版社摘要；通用共正性背景，不承担本文严格有理证书证明。
- [V90] S. A. Vavasis. Quadratic Programming Is in NP. Information Processing Letters 36(2), 73–77, 1990. DOI: [10.1016/0020-0190(90)90100-C](https://doi.org/10.1016/0020-0190(90)90100-C)。仅核对出版社摘要；本文引理 12 独立证明所需的严格正见证版本。
- [GJS76] M. R. Garey, D. S. Johnson, L. Stockmeyer. Some Simplified NP-Complete Graph Problems. Theoretical Computer Science 1(3), 237–267, 1976. DOI: [10.1016/0304-3975(76)90059-1](https://doi.org/10.1016/0304-3975(76)90059-1). [原论文扫描件](https://www.acs.uwinnipeg.ca/ychen2/journalpapers/Garey-Johnson-2maxsat.pdf)。使用简单无权 MAX-CUT 的标准 NP-completeness；本稿不重证通用复杂性基础。
- [GM26] E. Grigorescu, A. Moayyedi. On the Hardness of the One-Sided Code Sparsifier Problem. STACS 2026. DOI: [10.4230/LIPIcs.STACS.2026.47](https://doi.org/10.4230/LIPIcs.STACS.2026.47). [官方全文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol364-stacs2026/html/LIPIcs.STACS.2026.47/LIPIcs.STACS.2026.47.html)。核查问题定义、Theorems 1–5、§2 的候选认证等价和 §3 的优化归约；定位用近邻，不作为本文连续归约的前提。


# Appendix B. Deterministic complete-source certification at near-cubic support

This appendix retains the complete proof of the earlier deterministic O(N^{3+zeta}) theorem and the downward approximant used in Section 5.3. Its theorem has an inverse-polynomial relative gap and permits varying retained weights. The near-quadratic support, fixed gap, and dimension-only common weight belong to the main-text randomized theorem. The final scope paragraph below refers only to the earlier theorem proved in this appendix.

For each four-element set \(e\) and assignment \(x\in[0,1]^N\), let \(q_e(x)\) be the square of the probability that a uniform common threshold in \([0,1]\) puts an odd number of the entries indexed by \(e\) above threshold. For any nonnegative rational weighted collection \(D\) of distinct four-sets write \(Q_D=\sum_{e\in D}w_D(e)q_e\). The source \(C_N\) contains every four-set at weight one. The vertex list is part of the input.

**Theorem.** Given \(D\), deciding whether
\[
 \tfrac34 Q_{C_N}(x)\le Q_D(x)\le \tfrac54 Q_{C_N}(x)
       \qquad\text{for all }x\in[0,1]^N
 \tag{1}
\]
is coNP-complete. For every fixed \(\zeta>0\), hardness holds on candidates with \(O(N^{3+\zeta})\) constraints, at most half the source support, and with the lower inequality promised. In negative instances produced by the reduction an upper violation can be witnessed by a Boolean assignment with relative margin at least \(N^{-c}\) for an absolute constant \(c\) after a fixed adjustment of constants. All candidate weights on their support are strictly positive rationals.

The conclusion fixes the previously variable source to the complete unit-weight system, while still allowing real assignments in the decision problem. The proof combines a signed 4-XOR objective, an explicit sparsifier on an auxiliary vertex block, and padding that leaves the signed witness unchanged.

### A signed objective for simple Max Cut

For sorted endpoints, write \(q_4(x,y,a,b)\) for the square of the length of the symmetric difference of the intervals with endpoints \(x,y\) and \(a,b\). This is the threshold expression because the parity of each endpoint pair is one inside its interval. Set
\[
 P(x,y;a,b)=q_4(x,y,a,b)+(x+y-a-b)^2.
\]
If \(E\) is the smallest squared Euclidean distance of \((x,y)\) to \((a,b)\) or \((b,a)\), then \(P\ge2E\). Indeed after sorting the pairs, the monotone matching minimizes squared distance, and the symmetric-difference length is at least the absolute difference of the two interval lengths. Squaring and adding the squared sum difference gives \(2E\). Also \(P=0\) at either matching of the endpoints.

Given a simple graph with \(m\ge1\) edges, maximum degree \(d\), and target cut size \(1\le L\le m\), introduce two labels \(x_i,y_i\) per vertex and two labels \(a,b\). Use the old signed construction
\[
 H=\sum_{ij\in E(G)}(x_i-x_j)^2
   -(L-\tfrac12)(a-b)^2
   -[d(4m+1)+1]\sum_i P(x_i,y_i;a,b).
\]
If the maximum cut has size at most \(L-1\), round each pair to its nearest complementary endpoint pair, with squared errors totaling \(E_0\). Put \(r=|a-b|\). The graph energy of the rounded \(x\)-entries is at most \((L-1)r^2\). For errors \(u_i\) in the \(x\)-entries the graph energy is at most \(2d\sum_i u_i^2\). Applying \((u+v)^2\le (1+t)u^2+(1+1/t)v^2\) with \(t=1/(4m)\) on each edge gives \(H\le-r^2/4-2E_0\). If the graph has a cut of size at least \(L\), use \(a=0,b=1\), the indicator of that cut as \(x_i\), and \(y_i=1-x_i\). All penalties vanish and \(H\ge1/2\).

To convert the signed expression to uniform arity, expand each squared sum difference using
\[
 (x+y-a-b)^2
  =(x-a)^2+(x-b)^2+(y-a)^2+(y-b)^2-(x-y)^2-(a-b)^2.
\]
Write \(W\) for the sum of the absolute coefficients of the resulting signed two-label terms after collecting identical pairs. Introduce five fresh labels \(z_1,\ldots,z_5\) and replace each two-label square \((u-v)^2\) by \(q_4(u,v,z_1,z_2)\). Call the resulting expression \(\widetilde H\). Let \(J\) be the sum of \(q_4\) over all five four-sets of the fresh labels. Deleting the minimum and maximum in their sorted order yields \(J\ge \operatorname{diam}(z)^2/2\). Indeed those two parity lengths are the sums of the alternating gaps and their squares sum to at least half the square of the sum of all four gaps.

Let \(s=|z_1-z_2|\) and \(R=r^2+E_0\). For any original labels \(u,v\), \(|u-v|\le\sqrt{3R}\), by rounding each to \(a\) or \(b\) and applying Cauchy–Schwarz to the difference. The symmetric-difference length used in the replacement differs from \(|u-v|\) by at most \(s\). Therefore
\[
 |\widetilde H-H|\le 2\sqrt{3R}Ws+Ws^2
       \le R/8+(24W^2+W)s^2.
\]
Define \(H_4=\widetilde H-(96W^2+4W)J\). In the small-cut case \(H_4\le0\) on every real assignment. In the large-cut case choose the same Boolean cut assignment as above and set all fresh labels to zero. The replacement squares are then exact and \(J=0\), so \(H_4\ge1/2\). Every term of \(H_4\) has four distinct labels, and the number of labels, the absolute coefficient sizes, and their encoding lengths are polynomial in the input graph size. Simple unweighted Max Cut is NP-complete. [Garey–Johnson–Stockmeyer, Theoretical Computer Science](https://doi.org/10.1016/0304-3975(76)90059-1)

### A downward approximant on a complete block

We need a deterministic polynomial-time construction, on any \(v\)-vertex set, of nonnegative rational weights \(B_v\) supported on \(O(v^3\log(2v))\) four-sets and satisfying
\[
 \tfrac{15}{17}Q_{C_v}\le Q_{B_v}\le Q_{C_v}.
 \tag{2}
\]
Here is the earlier link construction in the fixed precision needed for (2). Use the complete system directly for \(v < 8\). Otherwise for two labels \(u,z\) consider their link matrix on the remaining labels, with entries given by the weights of four-sets containing the pair, and diagonal zero. The complete-source matrix is \(J-I\), where \(J\) now denotes the all-ones matrix. Suppose that each link differs from \(J-I\) in operator norm by at most \(\epsilon v/32\), with \(\epsilon=1/16\).

For disjoint sets \(A,F\) of labels, let \(B\) be their complement. The common odd-parity crossing weight for \(A,F\) is the sum over \(u\in A,z\in F\) of the induced link weight in \(B\), plus one third of each induced link weight in \(A\setminus\{u\}\) and \(F\setminus\{z\}\). Indeed the three possible edge multiplicities in \(A,B,F\) are \((1,2,1),(3,0,1),(1,0,3)\), and the last two are marked three times. When both sets are nonempty, the complete-source weight in each bracket is at least \(v^2/64\). To check this, put \(a=|A|-1, b=|B|, f=|F|-1\), so \(m'=a+b+f=v-2\). The bracket is \(\binom b2+(\binom a2+\binom f2)/3\ge (m'^2/3-m')/6\ge v^2/64\) for \(v\ge8\). The norm condition bounds the error in an induced weight on \(U\) by \(\epsilon v|U|/64\). The sum of sizes in one bracket with its weights is at most \(v\), so every crossing weight is approximated within relative \(\epsilon\). Crossings with an empty side have weight zero. For any sorted \(x\), expand its squared threshold measure over pairs of successive coordinate gaps. Two thresholds use nested sets \(S\subseteq T\). Parity in \(S\) and \(T\) equals parity in \(S\) and the complement of \(T\), since all edges are even. Thus each coefficient is one of the crossing weights just controlled. All gap multipliers are nonnegative; their expansion gives the same approximation to \(Q_{C_v}\).

Choose a binary vector space of size \(M\) between \(v\) and \(2v\), and assign distinct vectors as labels. With a rational probability mass \(\mu\) on the group, use weight \(M\mu(u+z+y+w)\) on four distinct labels. In each link the corresponding full group matrix (including its diagonal) is diagonalized by the characters. After subtraction of the all-ones matrix its norm is at most \(M\rho\) when each nontrivial character has \(\mu\)-expectation of absolute value at most \(\rho=\epsilon/128\). Restricting to the required label submatrix and erasing its diagonal costs at most \(2M\rho\le\epsilon v/32\).

Such a law can be made uniform on a multiset of \(r=O(\log(2M))\) group elements by deterministic conditional expectations. At a partial sequence \(s_1,\ldots,s_j\), keep
\[
 \sum_{\chi\ne1}\sum_{\sigma\in\{-1,1\}}
      \prod_{i=1}^{j}(1+\sigma(\rho/2)\chi(s_i))
\]
at most its initial value \(2(M-1)\), by trying every group element and choosing a minimum for the next step. The average of the next potential equals its current value. If a character has absolute empirical mean at least \(\rho\), its term with the matching sign has logarithm at least \(r\rho^2/4\), since \(\log(1+x)\ge x-x^2\) for \(|x|\le1/2\). Taking the integer \(r\) large enough by a fixed constant times \(\lceil\log_2(2M)\rceil\) excludes this. Rational products have polynomial bit lengths. Each triple has at most \(r\) possible fourth labels of positive weight, so the support satisfies the stated size bound. Finally divide all constructed weights by \(1+\epsilon\); the resulting relative lower factor is \(15/17\), proving (2).

### Complete source and sparse candidate

Let \(V_0\) consist of the labels of \(H_4=\sum_e h_e q_e\). Add a disjoint auxiliary block \(U\) so that the total number of labels is \(N\), to be chosen polynomially in \(|V_0|\). Among the terms of \(C_N\), let \(C_U\) denote the complete subcollection wholly in \(U\) and \(C_{\rm rest}\) all other terms. Apply (2) on \(U\). Choose \(\lambda=[4(1+\max_e |h_e|)]^{-1}\) and form the single candidate
\[
 Q_D=\tfrac54(Q_{C_{\rm rest}}+Q_{B_{|U|}})+\lambda H_4 .
 \tag{3}
\]
Every negative correction in the last term belongs to the first subcollection, where the unperturbed weight is \(5/4\). Each perturbation has magnitude at most \(1/4\), so every present weight is positive. Moreover \(\lambda H_4\ge-Q_{C_N}/4\) pointwise because all the threshold terms are nonnegative and the source has weight one for every constraint. By (2),
\[
 Q_D\ge\left(\tfrac54\,\tfrac{15}{17}-\tfrac14\right)Q_{C_N}
       \ge\tfrac34 Q_{C_N}.
\]
If the given cut target is impossible, \(H_4\le0\) universally and \(Q_{B_{|U|}}\le Q_{C_U}\), so the upper inequality in (1) holds. If the target is possible, use the Boolean witness for \(H_4\) and put every new coordinate in \(U\) at zero. Both terms on \(U\) vanish, so (3) exceeds \(5Q_{C_N}/4\) by at least \(\lambda/2\). The denominator \(Q_{C_N}\) is positive there and at most \(\binom N4\). The coefficients \(h_e\) in the explicit gadget grow at most as a fixed polynomial in \(|V_0|\), so the relative violation is inverse polynomial in \(N\).

The number of four-sets touching \(V_0\) is at most \(|V_0|\binom{N-1}{3}\). Choose \(N\) at least \(|V_0|^j\) for a fixed integer \(j > \max(1,1/\zeta)\), and large enough by a fixed multiplier to give strictly less than half the complete support for every produced instance. This is possible because \(|V_0|/N\to0\) and \(\log(2N)/N\to0\). Counting this layer and the auxiliary support gives \(O(N^{3+\zeta})\) constraints. Enumerating that layer, constructing the auxiliary block, and computing the rational weights all take polynomial bit time for each fixed \(\zeta>0\). This yields the claimed reduction even with the promised lower inequality.

### Short certificates and context

For any failure of (1), choose the violated side and a permutation sorting the witness assignment. In this order the difference of the two energies is a rational homogeneous quadratic form \(s^\top A s\) of the successive coordinate gaps \(s\ge0\). This follows from the expansion over nested sets, or from parity length being linear on a sorted region. A positive value can be scaled to the simplex \(\sum_i s_i=1\). On this simplex, take a maximizer and let \(I\) be its positive support. Its gradient is constant along the active-coordinate constraints: \(A_I s_I=\nu {\bf1}\), where \(\nu>0\) is the maximum value. All solutions of \(A_I u=\lambda{\bf1}\), \({\bf1}^\top u=1\) have the same \(\lambda=\nu\), by multiplying against the maximizer and using symmetry. Among the nonnegative solutions choose a vertex of the bounded rational polytope in \((u,\lambda)\); boundedness of \(\lambda=u^\top A_Iu\) follows from the simplex bound. Cramer's rule gives a polynomial-bit witness \(u\) with the same positive value. A verifier can check the order, rational gaps, and sign by exact arithmetic. Thus the complement is in NP.

General spectral CSP sparsification already gives smaller near-quadratic *constructions* for field-affine predicates. The preceding link result gives a polynomial sufficient verifier with a cubic support requirement. The present reduction addresses exact verification for arbitrary supplied weighted candidates when the reference is complete and unweighted. The new step is to sparsify an auxiliary block downward so its approximation cannot cancel the exact violation, even though the source is forced to be complete. The endpoint gadget and the sufficient link construction are prior ingredients. Hardness at the near-quadratic support scale, fixed relative violation, and restrictions on candidate weights such as unit weights are outside this theorem. Grigorescu and Moayyedi address a discrete one-sided code sparsification optimization problem and its approximation hardness. [Khanna–Putterman–Sudan, ICALP 2025](https://doi.org/10.4230/LIPIcs.ICALP.2025.107) [Grigorescu–Moayyedi, STACS 2026](https://doi.org/10.4230/LIPIcs.STACS.2026.47)

