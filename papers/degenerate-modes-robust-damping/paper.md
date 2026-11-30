# Arbitrarily degenerate slow modes admit robust damping enhancement

## Abstract

We construct connected undirected weighted networks whose smallest positive Laplacian eigenvalue has any prescribed multiplicity, yet a fixed assignment of three positive nodal damping values beats every homogeneous damping choice. For each integer $m\ge2$, the network has $3m$ nodes, smallest positive Laplacian eigenvalue $1$ of multiplicity $m-1$, and optimal homogeneous decay rate $1$. Its heterogeneous transverse spectral abscissa is strictly below $-9/8$. The improvement therefore exceeds $12.5\%$ independently of the multiplicity. Explicit rational Lyapunov matrices strengthen the spectral statement: in the Euclidean quotient by constant position, the solution norm is at most $176e^{-9t/8}$ times its initial norm, for all $m$ and all $t\ge0$. The same estimate survives arbitrary, independently chosen, constant nodal damping errors of absolute size at most $2^{-18}$. All edge weights and damping coefficients are positive, weighted degrees are uniformly bounded, and exactly one structural zero eigenvalue is removed. For $m\ge3$, the family disproves the necessary-simplicity clause of Conjecture 1 in the supplementary material of Montanari, Zanin and Motter, *Science* 393, 1241–1249 (2026). It does not address their other theorems or establish a general characterization of optimal damping.

## 1. Problem, conventions and scope

Consider a real second-order network


$$
\ddot x+B\dot x+Lx=0,\qquad
J(L,B)=\begin{pmatrix}0&I\\-L&-B\end{pmatrix},                 \tag{1.1}
$$


where $L$ is the Laplacian of a connected undirected weighted graph and $B$ is a positive diagonal matrix in the node coordinates. The state is $(x,v)$ with $v=\dot x$. This is a normalized linear model relevant to damping design in networked mechanical and electrical systems. We make no claim about a particular experimental device, nonlinear operating region, or unequal inertia model.

The neutral state $(\mathbf1,0)$ represents constant position. We measure stability after quotienting only this one-dimensional invariant subspace. Write $\Lambda(L,B)$ for the largest real part of the remaining eigenvalues, counting algebraic multiplicities. In particular, the definition does not discard additional zero roots if they occur for a special damping choice. Positive decay rate means $-\Lambda(L,B)>0$.

The comparison class is homogeneous damping $B=\beta I$, $\beta\ge0$. Damping is not constrained by a fixed sum or a fixed expenditure. For the nominal comparison, every common upper bound $M\ge15/2$ contains both our damping assignment and the homogeneous optimum. Thus the strict advantage also holds over such a bounded feasible box; it does not rely on an unbounded optimum. The quotient generator depends continuously on the damping entries, so its finite-dimensional spectral abscissa is continuous and attains a minimum on that compact box. A bound of $8$ also contains all the perturbed coefficients considered below.

The specific external question is the necessary-simplicity clause of [1, Supplement S4, Conjecture 1, equation (S63)]. That clause asserts that strict improvement over the optimum homogeneous damping requires the smallest nonzero Laplacian eigenvalue to have algebraic multiplicity one. Our contribution is an explicit family violating that condition at arbitrarily large multiplicities, together with a dimension-independent perturbation and transient estimate. The original article's broader framework of stability enhancement by heterogeneity is not contradicted.

Throughout, $\|\cdot\|_2$ is the Euclidean norm or its induced operator norm. Matrix inequalities between symmetric real matrices refer to quadratic forms. All times and coefficients are dimensionless.

## 2. A connected graph family with prescribed slow multiplicity

### 2.1. Nodes, edges and damping

Fix an integer $m\ge2$. The nodes are


$$
A_1,\ldots,A_m,\quad B_1,\ldots,B_m,\quad H_1,\ldots,H_m.
$$


The letter $B_i$ labels a node; the matrix $B$ always denotes damping. There are no self-loops. The following are all the edges, with symmetric weights:

| Edge | Index range | Weight |
|---|---|---:|
| $A_iB_i$ | $1\le i\le m$ | $5/4$ |
| $A_iH_j$ | $1\le i,j\le m$ | $3/(8m)$ |
| $B_iH_j$ | $1\le i,j\le m$ | $9/(4m)$ |
| $H_iH_j$ | $1\le i\lt j\le m$ | $5/m$ |

Every listed weight is strictly positive. Every cell node is connected to every hub, so the graph is connected. Absent edges have weight zero. In particular, this is not a graph with a strictly positive edge between every pair of nodes.

The damping values are


$$
b_A=\frac{47}{32},\qquad b_B=\frac{199}{64},\qquad
b_H=\frac{15}{2},\qquad
B_m=\operatorname{diag}(b_AI_m,b_BI_m,b_HI_m).                \tag{2.1}
$$


Define


$$
P_m=\frac1m\mathbf1_m\mathbf1_m^T,\quad
K=\begin{pmatrix}13/8&-5/4\\-5/4&7/2\end{pmatrix},\quad
k=\begin{pmatrix}3/8\\9/4\end{pmatrix},\quad \sigma=21/8.
$$


The Laplacian, in the displayed node ordering, is


$$
L_m=\begin{pmatrix}
\frac{13}{8}I_m&-\frac54 I_m&-\frac38P_m\\
-\frac54I_m&\frac72I_m&-\frac94P_m\\
-\frac38P_m&-\frac94P_m&\frac{61}{8}I_m-5P_m
\end{pmatrix}.                                               \tag{2.2}
$$


The weighted degrees are $13/8$, $7/2$ and $21/8+5(m-1)/m\lt 61/8$. Both weighted degrees and damping values remain bounded as $m$ grows. The number of edges is quadratic in $m$; no assertion of sparse or local connectivity is intended.

### 2.2. Simultaneous block decomposition

Let $e=\mathbf1_m/\sqrt m$. Complete $e$ to an orthonormal basis of $\mathbb R^m$. Because $P_me=e$ and $P_m$ vanishes on $e^\perp$, applying the same basis change to each node class reduces (2.2) to a three-dimensional uniform block and $m-1$ equal contrast blocks.

On the uniform block, displacement vectors have the form $(ae,be,he)$ and the matrix is


$$
L_3=\begin{pmatrix}
13/8&-5/4&-3/8\\
-5/4&7/2&-9/4\\
-3/8&-9/4&21/8
\end{pmatrix}.                                                \tag{2.3}
$$


On each contrast direction $u\in e^\perp$, the cell coordinates $(au,bu,0)$ have stiffness $K$, while $(0,0,hu)$ has scalar stiffness $61/8$. The damping matrix is scalar within each node class, so it preserves exactly the same decomposition. Consequently the second-order dynamics split orthogonally into one six-dimensional uniform system, $m-1$ four-dimensional cell systems and $m-1$ two-dimensional hub systems.

There are no hidden factors of $m$: the uniform vectors are normalized by $\sqrt m$ in all three groups. For example, the cross block $-(3/8)P_m$ sends $he$ to $-(3/8)he$.

**Proposition 2.1 (exact Laplacian spectrum).** The algebraic spectrum of $L_m$ is


$$
\{0,9/4,11/2\}\;\cup\;
\{1^{[m-1]},(33/8)^{[m-1]},(61/8)^{[m-1]}\}.                 \tag{2.4}
$$


Here $a^{[r]}$ denotes multiplicity $r$. In particular, zero is simple and the smallest positive eigenvalue is $1$ with multiplicity $m-1$.

*Proof.* The decomposition above is orthogonal and exhausts $3+3(m-1)=3m$ dimensions. Direct determinants give


$$
\det(zI_2-K)=(z-1)(z-33/8),\qquad
\det(zI_3-L_3)=z(z-9/4)(z-11/2).
$$


The remaining scalar block is $61/8$. Every displayed nonzero eigenvalue is greater than or equal to $1$, and only the $K$ blocks contain $1$. This proves all multiplicities. $\square$

## 3. The exact global homogeneous benchmark

**Proposition 3.1 (homogeneous optimum).** For every $m\ge2$ and $\beta\ge0$,


$$
\Lambda(L_m,\beta I)
=-\frac\beta2+\sqrt{\max\{\beta^2/4-1,0\}}\ge-1.             \tag{3.1}
$$


Equality holds if and only if $\beta=2$. Thus the optimum homogeneous spectral decay rate is exactly $1$.

*Proof.* Orthogonal diagonalization of $L_m$ reduces the homogeneous quadratic pencil to scalar factors $z^2+\beta z+\lambda$. The constant mode contributes $0$ and $-\beta$; only its structural zero is removed. For a positive $\lambda$, the largest real part of the two roots is


$$
-\beta/2+\sqrt{\max\{\beta^2/4-\lambda,0\}}.
$$


This quantity is nonincreasing in $\lambda$. By Proposition 2.1 it is largest at $\lambda=1$, and it is at least $-\beta/2\ge-\beta$, so it dominates the retained constant-velocity root as well. This proves (3.1), including $\beta=0$.

For $0\le\beta\le2$, (3.1) equals $-\beta/2$ and is minimized at $2$. For $\beta>2$, rationalizing gives


$$
-\frac\beta2+\sqrt{\beta^2/4-1}
=-\frac{1}{\beta/2+\sqrt{\beta^2/4-1}}>-1.
$$


Therefore the global minimum is $-1$, attained only at $2$. $\square$

## 4. Removing precisely the structural zero

The four-dimensional cell and two-dimensional hub generators are


$$
C_4=\begin{pmatrix}0&I_2\\-K&-\operatorname{diag}(b_A,b_B)\end{pmatrix},
\qquad
C_2=\begin{pmatrix}0&1\\-61/8&-15/2\end{pmatrix}.             \tag{4.1}
$$


For the uniform block, let $(a,b,h)$ be positions and $(v_A,v_B,v_H)$ velocities. Set $q_1=a-h$, $q_2=b-h$, retaining all three velocities. In coordinates $(q_1,q_2,v_A,v_B,v_H)$ the quotient generator is


$$
Q_5=\begin{pmatrix}
0&0&1&0&-1\\
0&0&0&1&-1\\
-13/8&5/4&-47/32&0&0\\
5/4&-7/2&0&-199/64&0\\
3/8&9/4&0&0&-15/2
\end{pmatrix}.                                               \tag{4.2}
$$


Adding $h$ back makes an invertible coordinate change on the six-dimensional uniform system, with $\dot h=v_H$. The transformed matrix is block triangular with diagonal blocks $0$ and $Q_5$. We have removed constant position, not mean velocity.

Direct characteristic polynomials are


$$
\begin{aligned}
q_4(z)&=z^4+\frac{293}{64}z^3+\frac{19849}{2048}z^2
              +\frac{5219}{512}z+\frac{33}{8},\\
q_5(z)&=z^5+\frac{773}{64}z^4+\frac{95545}{2048}z^3
              +\frac{388711}{4096}z^2
              +\frac{1651725}{16384}z+\frac{25509}{512},\\
q_2(z)&=z^2+\frac{15}{2}z+\frac{61}{8}.
\end{aligned}                                                \tag{4.3}
$$


They are respectively the characteristic polynomials of $C_4,Q_5,C_2$. It follows that


$$
\det(zI_{6m}-J(L_m,B_m))
=zq_5(z)\bigl(q_4(z)q_2(z)\bigr)^{m-1}.                     \tag{4.4}
$$


All three constant coefficients in (4.3) are nonzero. Hence the zero root of the unperturbed network is exactly simple. The next section also proves stability directly, without relying on a floating-point root calculation or a high-degree root criterion.

## 5. Small exact Lyapunov certificates

Set $\gamma=9/8$ and, for $T\in\{C_4,Q_5,C_2\}$, write $A_T=T+\gamma I$. The following rational matrices provide the certificates:


$$
P_4=\frac1{16}\begin{pmatrix}
14305&72606&37928&36425\\
72606&425570&215750&213847\\
37928&215750&110358&108317\\
36425&213847&108317&107769
\end{pmatrix},                                                \tag{5.1}
$$



$$
P_5=\frac1{16}\begin{pmatrix}
1929&-782&661&-850&-112\\
-782&5057&2525&2067&-720\\
661&2525&1945&719&-491\\
-850&2067&719&1045&-232\\
-112&-720&-491&-232&132
\end{pmatrix},                                                \tag{5.2}
$$



$$
P_2=\frac1{16}\begin{pmatrix}334&50\\50&9\end{pmatrix}.      \tag{5.3}
$$


Define $S_j=-(A_T^TP_j+P_jA_T)$ for the corresponding block. Exact multiplication yields


$$
S_4=\frac1{1024}\begin{pmatrix}
1104&-64&-48&39\\
-64&1376&84&1\\
-48&84&968&33\\
39&1&33&910
\end{pmatrix},                                                \tag{5.4}
$$



$$
S_5=\frac1{1024}\begin{pmatrix}
1088&-24&38&42&104\\
-24&1168&-42&5&-16\\
38&-42&972&-69&-58\\
42&5&-69&854&-152\\
104&-16&-58&-152&1216
\end{pmatrix},                                                \tag{5.5}
$$



$$
S_2=\frac1{128}\begin{pmatrix}88&-23\\-23&118\end{pmatrix}.  \tag{5.6}
$$


The smallest diagonal-dominance margins of $S_4,S_5,S_2$ are, respectively,


$$
\frac{803}{1024},\qquad\frac{293}{512},\qquad\frac{65}{128}.
                                                                  \tag{5.7}
$$


For a real symmetric matrix $S$, the inequality $2|x_ix_j|\le x_i^2+x_j^2$ proves


$$
x^TSx\ge\sum_i\left(S_{ii}-\sum_{j\ne i}|S_{ij}|\right)x_i^2.
                                                                  \tag{5.8}
$$


Thus (5.7) gives explicit positive lower bounds, rather than just numerical eigenvalue evidence.

For quantitative conditioning, put


$$
\widehat P_4=P_4/128,\qquad\widehat P_5=P_5,\qquad
\widehat P_2=P_2.
$$


The leading principal minors of $\widehat P_j-I/16$ are as follows; each entry is strictly positive:

| Block | Leading principal minors of $\widehat P_j-I/16$ |
|---|---|
| $4$ | $14177/2048$; $379929999/2097152$; $6244340107/536870912$; $1163723192459/2199023255552$ |
| $5$ | $241/2$; $2284111/64$; $162403615/1024$; $27955372969/65536$; $16165092459/1048576$ |
| $2$ | $333/16$; $41/64$ |

Successive symmetric elimination gives an $LDL^T$ factorization whose diagonal entries are ratios of consecutive leading principal minors. Positivity of these ratios proves positive definiteness; this also gives a direct proof of the finite-matrix criterion used here. The traces are


$$
\operatorname{tr}\widehat P_4=329001/1024,
\quad\operatorname{tr}\widehat P_5=2527/4,
\quad\operatorname{tr}\widehat P_2=343/16.
$$


A positive definite matrix has largest eigenvalue at most its trace. We have therefore established, using only rational calculations,


$$
\frac1{16}I\le\widehat P_j\le640I,
\qquad
-(A_T^T\widehat P_j+\widehat P_jA_T)
\ge\frac{803}{131072}I                                      \tag{5.9}
$$


for all three blocks. For the $5$- and $2$-dimensional blocks the lower dissipation bounds in (5.7) are larger than the common lower bound in (5.9).

**Lemma 5.1 (finite certificate implies spectral decay).** If $P>0$ and
$-((T+\gamma I)^TP+P(T+\gamma I))>0$, then every complex eigenvalue of the real matrix $T$ has real part strictly less than $-\gamma$.

*Proof.* For $Tw=\lambda w$, $w\ne0$, extend the quadratic forms to complex vectors. Real positive definiteness implies $w^*Pw>0$ by writing $w=u+iv$. Multiplying the displayed Lyapunov inequality by $w^*$ and $w$ gives


$$
-2(\operatorname{Re}\lambda+\gamma)w^*Pw>0.
$$


Therefore $\operatorname{Re}\lambda\lt  -\gamma$. $\square$

**Theorem 5.2 (unbounded slow multiplicity).** For every integer $m\ge2$, the graph (2.2) and the positive diagonal damping (2.1) satisfy


$$
\Lambda(L_m,B_m)\lt -9/8,
\qquad \min_{\beta\ge0}\Lambda(L_m,\beta I)=-1.               \tag{5.10}
$$


The smallest positive Laplacian eigenvalue has multiplicity $m-1$. Hence for every integer $r\ge2$, choosing $m=r+1$ gives a connected positive-edge-weight counterexample to the necessary-simplicity clause, with rate improvement strictly greater than $12.5\%$.

*Proof.* Apply Lemma 5.1 to all three blocks using (5.9), and then use (4.4). Proposition 3.1 supplies the global homogeneous benchmark and Proposition 2.1 supplies the exact multiplicity. $\square$

## 6. A dimension-independent bound under independent nodal errors

Spectral information alone need not control transient amplification uniformly with dimension. We now give a bound on the actual quotient flow and preserve it when the symmetry of the damping assignment is broken.

Define the Euclidean quotient norm by


$$
\|(x,v)\|_{\mathrm q}^2
=\left\|x-\frac{\mathbf1^Tx}{3m}\mathbf1\right\|_2^2+\|v\|_2^2.
                                                                  \tag{6.1}
$$


This seminorm on full states is the norm on states modulo $(\mathbf1,0)$. It retains all velocity components, including mean velocity.

**Theorem 6.1 (uniform robust decay).** Fix $m\ge2$ and let


$$
\widetilde B=B_m+\operatorname{diag}(\delta_1,\ldots,\delta_{3m}),
\qquad |\delta_i|\le 2^{-18}\quad\text{for every }i.          \tag{6.2}
$$


The errors are arbitrary independent real constants; they need not be equal within any node class. All diagonal entries of $\widetilde B$ are positive. The structural zero of $J(L_m,\widetilde B)$ remains exactly simple, all other eigenvalues have real part strictly below $-9/8$, and every solution satisfies


$$
\|(x(t),v(t))\|_{\mathrm q}
\le176e^{-9t/8}\|(x(0),v(0))\|_{\mathrm q},\qquad t\ge0.    \tag{6.3}
$$


The constants $2^{-18}$ and $176$ are independent of $m$.

*Proof.* Use the orthogonal group decomposition from Section 2 for both position and velocity, then remove the uniform constant position using the two relative coordinates in Section 4. Call the resulting coordinate vector $y\in\mathbb R^{6m-1}$. The unperturbed quotient generator $T_m$ is the direct sum of one $Q_5$, $m-1$ copies of $C_4$ and $m-1$ copies of $C_2$.

Take $\mathcal P_m$ to be the direct sum of the correspondingly scaled matrices $\widehat P_5,\widehat P_4,\widehat P_2$. Unlike a trace estimate on the full matrix, a direct-sum operator bound uses the maximum of the block bounds. Hence (5.9) gives


$$
\frac1{16}I\le\mathcal P_m\le640I,
\quad
-((T_m+\gamma I)^T\mathcal P_m+\mathcal P_m(T_m+\gamma I))
\ge\frac{803}{131072}I.                                    \tag{6.4}
$$


The damping perturbation acts only from velocity to acceleration. The velocity coordinates have undergone an orthogonal change only; taking relative position coordinates neither changes this perturbation nor introduces position columns. Thus the perturbation $E_m$ of the quotient generator satisfies


$$
\|E_m\|_2\le\max_i|\delta_i|\le2^{-18}.                    \tag{6.5}
$$


This step does not assume that perturbed damping preserves the block decomposition. It may couple all the contrast and uniform velocity modes.

For every $y$, Cauchy–Schwarz and (6.4) imply


$$
|y^T(E_m^T\mathcal P_m+\mathcal P_m E_m)y|
\le2\|\mathcal P_m\|_2\|E_m\|_2\|y\|_2^2
\le\frac{640}{131072}\|y\|_2^2.
$$


Consequently,


$$
-((T_m+E_m+\gamma I)^T\mathcal P_m
 +\mathcal P_m(T_m+E_m+\gamma I))
\ge\frac{163}{131072}I>0.                                  \tag{6.6}
$$


Lemma 5.1 proves strict spectral decay on the quotient. The constant-position line is still invariant and neutral because $L_m\mathbf1=0$. Restoring its coordinate makes the full matrix triangular with diagonal blocks $0$ and the now stable quotient generator. Therefore the full zero eigenvalue is exactly simple, even under (6.2).

For the transient estimate let $V(y)=y^T\mathcal P_my$. Equation (6.6) implies $\dot V\le-2\gamma V$. Integrating the differential inequality yields


$$
\|y(t)\|_2\le\sqrt{10240}\,e^{-\gamma t}\|y(0)\|_2.       \tag{6.7}
$$


It remains to relate the coordinates to the Euclidean quotient norm. All contrast coordinates are orthonormal, as are all velocities. In the uniform position block the centered position represented by $(q_1,q_2)$ has squared norm


$$
\begin{pmatrix}q_1&q_2\end{pmatrix}
\begin{pmatrix}2/3&-1/3\\-1/3&2/3\end{pmatrix}
\begin{pmatrix}q_1\\q_2\end{pmatrix}.
$$


The two eigenvalues of this metric are $1/3$ and $1$. Therefore


$$
\|(x,v)\|_{\mathrm q}\le\|y\|_2
\le\sqrt3\,\|(x,v)\|_{\mathrm q}.
$$


Combining this with (6.7) gives the constant $\sqrt{30720}\lt 176$, proving (6.3). Positivity of perturbed damping follows from $2^{-18}\lt 47/32$, the smallest unperturbed damping. $\square$

The error radius is a conservative absolute tolerance of approximately $3.815\times10^{-6}$. It is not an optimized engineering tolerance. Likewise, $176$ is an explicit upper bound, not the measured peak of the transient response. The theorem allows amplification before decay and does not assert a contraction with prefactor one.

## 7. What multiplicity does and does not protect

The construction separates repeated stiffness eigenvalues from a protected joint mode of stiffness and damping.

**Proposition 7.1 (a common slow mode is an obstruction).** Let a connected symmetric Laplacian $L$ have smallest positive eigenvalue $\lambda_2=s^2>0$, and let $B\ge0$ be symmetric. If there is a nonzero real vector $u$ satisfying


$$
Lu=s^2u,\qquad Bu=\beta u
$$


for some $\beta\ge0$, then $\Lambda(L,B)\ge-s$. In particular, that damping cannot beat the homogeneous optimum $-s$.

*Proof.* The two-dimensional state space spanned by $(u,0)$ and $(0,u)$ is invariant under $J(L,B)$. Its characteristic equation is $z^2+\beta z+s^2=0$. The largest root real part is at least $-s$, by the scalar calculation used in Proposition 3.1 after scaling by $s$. These roots cannot be structural zero because $s>0$. For a connected symmetric Laplacian with smallest positive eigenvalue $s^2$, the same homogeneous calculation gives optimum $-s$. $\square$

In the present family the slow eigenspace is


$$
\mathcal E_1=\{(2u,u,0):u\in\mathbb R^m,\ \mathbf1^Tu=0\}.
                                                                  \tag{7.1}
$$


Indeed $K(2,1)^T=(2,1)^T$, while the other eigenvector $(1,-2)^T$ has eigenvalue $33/8$. Orthogonal projection of $B_m(2u,u,0)$ onto the fast cell eigenspace is


$$
\frac{2(b_A-b_B)}5\,(u,-2u,0).                              \tag{7.2}
$$


Since $b_A\ne b_B$, this map has rank $m-1$. Every slow direction is mixed into a complementary cell direction, although the slow Laplacian eigenvalue remains exactly repeated. Formula (7.2) explains how this family avoids the common-mode obstruction. Absence of a common eigenvector is not asserted to be sufficient for enhancement in an arbitrary graph.

## 8. Interpretation, limitations and reproducibility

The family establishes a uniform failure of a proposed necessary spectral condition: increasing the slow multiplicity neither eliminates the strict gain nor shrinks the proven decay and error constants. It also supplies an explicit route from a fixed collection of small rational certificates to arbitrarily large connected networks. The qualitative advantage of nonproportional or heterogeneous damping is established prior knowledge; that general phenomenon is not claimed as new here. In particular, [3] studies heterogeneous damping enhancement in power networks, [4] develops symmetry-based decompositions for heterogeneous swing dynamics, and [5] studies optimal spectral decay over general symmetric damping matrices. Neither block decomposition nor the Lyapunov inequality is claimed as a new mathematical method. The contribution is the explicit combination of arbitrary slow multiplicity, a fixed positive nodal damping pattern, and uniform guarantees within the stated graph class.

The best homogeneous damping is $2$ at every node, whereas the construction's average damping is $773/192\approx4.026$. Consequently the result is not an equal-total-damping or equal-cost comparison. The error bound concerns damping only, with fixed exact edge weights. We have not proved an edge-uncertainty theorem, a general classification of enhancing damping, minimal node count, or global optimality of the displayed heterogeneous assignment. The construction uses many weak edges as $m$ grows. Application to sparse physical systems or nonlinear basins of attraction requires additional analysis.

All displayed identities and matrix inequalities can be checked using rational arithmetic. The reproduction script constructs the three generators, recomputes their characteristic polynomials, verifies each Lyapunov identity, performs exact symmetric elimination, and checks the numerical constants in (6.6). A separate symbolic calculation of shifted Hurwitz determinants supplies a cross-check of the unperturbed spectral assertion; the proofs in Sections 5 and 6 do not require that additional calculation. Numerical eigenvalues and example trajectories serve only as illustrations.

This is a theoretical research manuscript, not an externally peer-reviewed publication. Its finite certificates have not, by themselves, been checked by a proof assistant. The novelty statement is bounded by the source search described in the accompanying audit; it is not a certification of worldwide priority. Reference [2] is a nearby general damping-optimization preprint whose abstract was accessible but whose full text was not obtained in this audit. We do not infer detailed restrictions or exclusion of overlap from that abstract.

## References

[1] A. N. Montanari, P. Zanin and A. E. Motter. *Disorder-promoted stability*. **Science** 393(6817), 1241–1249 (2026). DOI: [10.1126/science.aeg3946](https://doi.org/10.1126/science.aeg3946). Author version: [arXiv:2609.25226v1](https://arxiv.org/html/2609.25226v1). Target: Supplement S4, Conjecture 1, equation (S63); model: main-text equation (4).

[2] M. Arnold, O. Gendelman and V. Zharnitsky. *Maximal Multiplicity Method for Optimal Damping Problem*. [arXiv:2609.25736](https://arxiv.org/abs/2609.25736) (2026). Abstract-level comparison only; full-text coverage remains incomplete.

[3] F. Molnar, T. Nishikawa and A. E. Motter. *Asymmetry underlies stability in power grids*. **Nature Communications** 12, 1457 (2021). DOI: [10.1038/s41467-021-21290-5](https://doi.org/10.1038/s41467-021-21290-5). Author correction: **Nature Communications** 15, 8201 (2024), DOI: [10.1038/s41467-024-52495-z](https://doi.org/10.1038/s41467-024-52495-z). The correction concerns the rounding of damping parameters in a figure; no rounded parameter from that example is used here.

[4] K. Bhatta, A. Nazerian and F. Sorrentino. *Supermodal Decomposition of the Linear Swing Equation for Multilayer Networks*. **IEEE Access** 10, 72658–72670 (2022). DOI: [10.1109/ACCESS.2022.3188392](https://doi.org/10.1109/ACCESS.2022.3188392).

[5] P. Freitas and P. Lancaster. *On the Optimal Value of the Spectral Abscissa for a System of Linear Oscillators*. **SIAM Journal on Matrix Analysis and Applications** 21(1), 195–208 (1999). DOI: [10.1137/S0895479897331850](https://doi.org/10.1137/S0895479897331850). Publisher abstract and bibliographic record checked; detailed full-text comparison is not claimed.
