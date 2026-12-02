# Fixed modal budgets for negative inertia: attainable bandwidth regions and exact noncommuting resource savings

## Abstract

For a finite positive-residue matrix response, endpoint sum rules control the total logarithmic measure of negative inertia but do not determine the internal modal resources needed to distribute that measure among channels. We characterize the complete bandwidth region at any prescribed upper bound on intrinsic modal order as a finite union of explicitly defined polytope projections. This follows from the classical real multiplicative Horn theorem and an exact spectral-event representation; every feasible point has a positive-residue realization within the prescribed budget. We then eliminate the optimization analytically in several families. For commuting residues and an isotropic endpoint, the oscillator translation of a classical minimum-preemption formula gives the minimum order attaining the trace-budget bound as \(d+k-\gcd(d,k)\). Noncommuting residues can require strictly fewer modes. An anisotropic family has minimum orders \(4m\) and \(5m\) in the unrestricted and commuting classes, respectively, and gives a 25% increase in logarithmic bandwidth at the same minimum budget. An isotropic family has exact unrestricted minimum \(mh^2\), versus commuting minimum \(m(h^2+h-2)\), for \(d=m(h^2-1)\) and \(k=mh\). In contrast, when \(d=2k-1\) and the budget is \(2k\), even noncommuting residues have capacity only \(3b/2\). A mechanically consistent extension with relative viscous damping gives a sharp matrix envelope, an all-order loss threshold, and an exact minimum-order bandwidth formula. The results concern finite generalized-coordinate responses and logarithmic negative-inertia measure; they do not assert a fabricated material, a homogenization theorem, or a general transmission-loss optimum.

## 1. Problem, contribution, and relation to the earlier manuscript

Let \(H>0\) be the high-frequency inertia and \(G\succeq H\) the static inertia. Whitening fixes
\[
A=H^{-1/2}GH^{-1/2}\succeq I_d.
\]
We study the real symmetric response
\[
F(x)=I_d+\sum_{p\in\mathcal P}\frac{pS_p}{p-x},\qquad
p>0,\quad S_p\succeq0,\quad\sum_pS_p=A-I_d. \tag{M1}
\]
Distinct poles are merged and zero residues are omitted. The intrinsic modal order is
\[
\nu(F)=\sum_{p\in\mathcal P}\operatorname{rank}S_p. \tag{M2}
\]
We reserve \(N\) for a budget: \(\nu(F)\le N\). In a construction explicitly stated to be minimal, its displayed internal dimension equals \(\nu(F)\). A nonminimal representation may contain dark coordinates and is not counted as extra intrinsic order.

At a positive frequency outside the finite pole and zero set, let
\[
n(\omega)=n_-(F(\omega^2)),\qquad
T_k(F)=\int_0^\infty\mathbf1_{\{n(\omega)\ge k\}}\,\frac{d\omega}{\omega},
\quad1\le k\le d. \tag{M3}
\]
Finite exceptional sets have measure zero. Thus an interval stated below may contain isolated poles; the objective is a total frequency measure, not an uninterrupted nonsingular operating band. Set \(q=\operatorname{rank}(A-I)\). Directions in \(\ker(A-I)\) are inactive: positivity of every residue shows that each residue annihilates those directions. Hence \(T_k=0\) for \(k>q\), and every nonzero response has \(\nu(F)\ge q\).

The earlier manuscript, *负惯性频宽的完整可达区域、饱和刚性与内部模态复杂度*, established the unrestricted endpoint region, saturation rigidity, quantitative deficits, and selected low-order examples. The present companion addresses a different unresolved constraint: the full finite-order feasible set and exact resource gaps between commuting and noncommuting responses. The required elementary identities are proved again below, so the new central results do not depend on an unpublished assertion left unstated.

The new mathematical claims are the budget-region theorem H2; the explicit optimum-versus-optimum separations (C14)-(C15) and (MO9); and the exact full-class codimension-one capacity (MO5). The scalar synthesis method, Schur inertia identity, interval-matrix integrality, and real multiplicative Horn theorem are classical inputs, with attribution retained. The commuting gcd formula (C7) is the oscillator translation of the classical minimum-preemption benchmark [R11]; its numerical law and scheduling mechanism are not claimed as new. Its complete positive-residue interpretation is needed to compare against the entire commuting class. The relative-damping results are supporting refinements, not a claim to have discovered that damping can destroy negative effective mass.

## 2. Elementary realization and bandwidth identities

### Lemma B1. Minimal positive realization and spectral counts

Factor each residue as \(S_p=V_p^TV_p\), with \(V_p\) having \(\operatorname{rank}S_p\) linearly independent rows. Stack \(C_p=\sqrt p\,V_p\) into an \(\nu\times d\) matrix \(C\), and let \(D>0\) be diagonal with pole \(p\) repeated \(\operatorname{rank}S_p\) times. Then
\[
F(x)=I+C^T(D-xI)^{-1}C,\quad
C^TD^{-1}C=A-I,\quad K=D+CC^T. \tag{B1}
\]
Every positive realization at a pole uses at least the rank of its residue, so the total dimension of a positive diagonal-pole realization is at least \(\nu\). This factorization attains it. Conversely any such \((D,C)\) gives a response (M1), whose intrinsic order is at most the number of rows of \(C\). Compressing the row space in each equal-pole block removes exactly its dark coordinates.

Write \(N_D(x)\) and \(N_K(x)\) for the numbers of eigenvalues strictly below \(x\). At regular \(x>0\),
\[
n_-(F(x))=N_D(x)-N_K(x),\qquad
\det F(x)=\frac{\det(K-xI)}{\det(D-xI)}. \tag{B2}
\]
For the first identity, calculate the inertia of
\[
\begin{pmatrix}D-xI&C\\C^T&-I\end{pmatrix}
\]
in two ways. Eliminating \(-I\) gives \(n_-(K-xI)+d\); eliminating \(D-xI\) gives \(n_-(D-xI)+n_-(-F(x))\). Since \(F(x)\) is nonsingular, the latter is \(N_D(x)+d-n_-(F(x))\). Equating gives (B2). The determinant identity follows from the same Schur complement or the matrix determinant lemma. Since \(K\succeq D\) and \(\operatorname{rank}(K-D)=q\), min-max interlacing gives \(0\le N_D-N_K\le q\).

### Lemma B2. The endpoint trace budget

If \(a_1,\ldots,a_d\) are the eigenvalues of \(A\), then
\[
\sum_{k=1}^dT_k=\int n(\omega)\,d\log\omega
=\frac12\log\det A=\sum_{i=1}^d\frac12\log a_i. \tag{B3}
\]
Indeed, (B2) expresses the integrand as a finite difference of spectral step functions. Integrating it between cutoffs outside both spectra gives \(\tfrac12\log(\det K/\det D)\). Sylvester's determinant identity and (B1) give \(\det K/\det D=\det(I+C^TD^{-1}C)=\det A\). The equality of the sum and integral uses the pointwise identity \(n=\sum_{k=1}^d\mathbf1_{n\ge k}\). In particular,
\[
T_k\le \frac{\log\det A}{2k}. \tag{B4}
\]
Equality in (B4) forces \(n=k\) almost everywhere on \(\{n\ge k\}\) and \(n=0\) almost everywhere elsewhere.

### Lemma B3. Scalar interval synthesis

For any strictly ordered \(0 < p_1 < z_1 < p_2 < z_2 < \cdots < p_m < z_m\),
\[
f(x)=\prod_{j=1}^m\frac{z_j-x}{p_j-x}
=1+\sum_{j=1}^m\frac{p_j\rho_j}{p_j-x},\qquad\rho_j>0. \tag{B5}
\]
To prove positivity, the coefficient of \((p_j-x)^{-1}\) is
\(\prod_\ell(z_\ell-p_j)/\prod_{\ell\ne j}(p_\ell-p_j)\). Both products have exactly \(j-1\) negative factors, so the coefficient is positive. Matching residues and the limit one at infinity proves the identity. The negative set consists exactly of \((p_j,z_j)\), and its logarithmic-frequency measure is
\(\tfrac12\log f(0)=\tfrac12\sum_j\log(z_j/p_j)\).
Thus any finite disjoint positive-length log-frequency intervals on one coordinate, with a positive gap between consecutive components, have a positive-residue realization with one mode per component. If intervals only touch, merge them first; no measure changes. Whenever an exact fragment count is used below, pieces on the same coordinate either have a positive intervening gap or form a single component.

The matrix is realizable by positive kinetic and spring energies in generalized coordinates. With rows \(v_\ell^T\) of \(D^{-1/2}C\), use
\[
\mathcal T=\frac12\bigl(|\dot u|^2+\sum_\ell\dot q_\ell^2\bigr),\qquad
\mathcal V=\frac12\sum_\ell p_\ell(q_\ell-v_\ell^Tu)^2.
\]
Harmonic elimination gives (M1). This is a generalized-coordinate network construction; no spatial embedding or long-wavelength homogenization is asserted. Positive-residue network synthesis and matrix Stieltjes realization already have a substantial literature [R3,R4].

## 3. Complete attainable region under a modal budget

### 3.1 Classical spectral input and explicit inequalities

For descending real vectors \(\alpha,\beta,\gamma\in\mathbb R^N\), let \(\mathcal H_N\) be the additive Horn cone. Here is a finite specification. For \(1\le r < N\), form triples of increasing \(r\)-subsets \(I,J,K\subset\{1,\ldots,N\}\) satisfying
\[
\sum_{i\in I}i+\sum_{j\in J}j=\sum_{k\in K}k+\frac{r(r+1)}2.
\]
For \(r=1\) retain all such triples. For \(r>1\), retain a triple precisely when, for every \(s < r\) and each previously retained triple \((F,G,H)\) of \(s\)-subsets of \(\{1,\ldots,r\}\),
\[
\sum_{f\in F}i_f+\sum_{g\in G}j_g
\le\sum_{h\in H}k_h+\frac{s(s+1)}2.
\]
Call the resulting set \(\mathcal T_r^N\). Then \((\alpha,\beta,\gamma)\in\mathcal H_N\) means
\[
\sum_i\gamma_i=\sum_i\alpha_i+\sum_i\beta_i,\qquad
\sum_{k\in K}\gamma_k\le\sum_{i\in I}\alpha_i+\sum_{j\in J}\beta_j
\quad((I,J,K)\in\mathcal T_r^N). \tag{H0}
\]

We use the classical real multiplicative Horn theorem: (H0) holds if and only if there are real matrices with singular-value lists \(e^\alpha,e^\beta,e^\gamma\), the third matrix being the product of the first two. Equivalently, there are real positive definite matrices \(D,G_0\) with half-log eigenvalue lists \(\alpha,\beta\), for which \(D^{1/2}G_0D^{1/2}\) has half-log eigenvalue list \(\gamma\). The equivalence follows by real singular-value decompositions and polar decomposition. The Horn inequalities, their sufficiency, and the real multiplicative equivalence are established results [R1,R2], not new theorems proved here. Scaling all three log lists by the same positive constant preserves (H0), so the half-log convention does not alter the theorem.

### Theorem H1. Spectral realization with an upper budget

Assume \(q>0\) and \(N\ge q\). Let \(\beta\in\mathbb R^N\) be the descending list of the \(q\) positive numbers \(\tfrac12\log a_i\), padded by \(N-q\) zeros. An ordered pair of positive spectra \((p_i)_{i=1}^N,(z_i)_{i=1}^N\) is realized by a possibly nonminimal pair (B1) at the specified endpoint \(A\) if and only if
\[
(\alpha,\beta,\gamma)\in\mathcal H_N,
\quad\alpha=\operatorname{sort}_{\downarrow}\!\bigl(\tfrac12\log p_i\bigr),
\quad\gamma=\operatorname{sort}_{\downarrow}\!\bigl(\tfrac12\log z_i\bigr). \tag{H1}
\]
The resulting response has intrinsic order at most \(N\).

**Proof.** In (B1), put \(B=D^{-1/2}C\). Then
\[
K=D^{1/2}(I+BB^T)D^{1/2},\qquad B^TB=A-I.
\]
The nonunit eigenvalues of \(I+BB^T\) are exactly the nonunit eigenvalues of \(A\); all remaining eigenvalues are one. Hence its half-log spectrum is \(\beta\), and the classical theorem proves necessity. A representation of smaller dimension may be padded by independent zero rows of \(C\), with arbitrary positive diagonal entries of \(D\); these add identical eigenvalues to \(D\) and \(K\).

Conversely, (H1) gives real positive definite \(D,G_0\) with the stated spectra, and \(K=D^{1/2}G_0D^{1/2}\) with the desired zero spectrum. Since \(\beta\ge0\), \(G_0-I\succeq0\), with rank \(q\). Its nonzero eigenvalues coincide with those of \(A-I\). Choosing orthonormal eigenvectors on the two spaces therefore produces an \(N\times d\) real matrix \(B\) satisfying
\[
BB^T=G_0-I,\qquad B^TB=A-I.
\]
Set \(C=D^{1/2}B\), then orthogonally diagonalize \(D\), changing the rows of \(C\) by the same transformation. Equation (B1) follows. Grouping equal poles and deleting dark directions can only decrease the intrinsic order. This proves sufficiency for the upper budget, with no assertion that every feasible spectral pair has intrinsic order exactly \(N\). \(\square\)

### Theorem H2. Finite polyhedral description of all bandwidth vectors

Fix \(A\succeq I_d\) and a nonnegative integer budget \(N\). If \(q=0\), the attainable set is the singleton zero vector. If \(N < q\), it is empty. Otherwise the set
\[
\mathcal R_N(A)=\{(T_1,\ldots,T_q): F\text{ satisfies (M1)},\ \nu(F)\le N\}
\]
is exactly the finite union defined as follows.

Enumerate all words of \(N\) pole events \(P\) and \(N\) zero events \(Z\), with running heights \(0\le h_j\le q\), a pole adding one and a zero subtracting one. For a word, let its chronological log-frequency events be
\[
e_1=0,\quad e_{j+1}=e_j+g_j,\quad g_j\ge0,\qquad 1\le j < 2N.
\]
Read the pole positions in reverse chronological order to obtain \(\alpha(g)\), and the zero positions in reverse order to obtain \(\gamma(g)\). Impose the linear conditions
\[
(\alpha(g),\beta,\gamma(g))\in\mathcal H_N. \tag{H2a}
\]
For each feasible gap vector set
\[
T_k=\sum_{j=1}^{2N-1}\mathbf1_{\{h_j\ge k\}}g_j,\qquad 1\le k\le q. \tag{H2b}
\]
Each word contributes the linear image of a polyhedron. These images are bounded polytopes. Their finite union is the exact region \(\mathcal R_N(A)\).

**Proof of necessity.** Use a dimension-\(N\) representation, padding if necessary. Sort the half-log spectra of \(D,K\) into events. At any positive-length gap, (B2) gives height \(n_-(F)\), between zero and \(q\). When several events coincide, order their zero-length substeps to stay in this range: choose a pole if the current height is zero, choose a zero if it is \(q\), and otherwise choose an available event. The initial and final heights of a tied cluster are already in the range, so this process cannot get stuck. Heights determine the sign-count integrals, giving (H2b). Translating every event to make the first zero leaves all bandwidths unchanged and preserves (H0), because each Horn inequality contains the same number of \(\alpha\) and \(\gamma\) entries. Theorem H1 gives (H2a).

**Proof of sufficiency.** A feasible word and gaps give finite real half-log spectra, hence positive spectra by exponentiation. Theorem H1 supplies a response within budget. Its spectral counts on every positive-length gap are exactly the word heights. Zero gaps contribute no measure. Thus (B2) gives (H2b), including repeated poles, common pole/zero eigenvalues, and dark coordinates.

**Polyhedral and attainment claims.** All constraints in (H2a) and all maps in (H2b) are linear, with integer coefficients and right-hand sides linear in \(\beta\). A linear projection of a polyhedron is a polyhedron, for example by finite Fourier-Motzkin elimination. The trace equality in (H0) is also
\[
\sum_j h_jg_j=\sum_i\beta_i.
\]
Therefore every output obeys \(T_k\ge0\) and \(\sum_kT_k=\sum_i\beta_i\); it is bounded. A bounded closed polyhedron is a compact polytope. There are finitely many words, so the union is compact, and every linear objective in the bandwidths attains its maximum. \(\square\)

### Corollary H3. Exact finite optimization and the meaning of minimum order

For a fixed budget, maximizing any linear combination of the \(T_k\) reduces to finitely many linear programs. When endpoint log lengths have the form \(\beta_i=b r_i\) with \(b>0\) and rational \(r_i\), and the objective coefficients are rational, the normalized programs have rational data. Their values admit exact rational primal-dual certificates. For arbitrary real endpoint data, the result is a finite mathematical characterization; it is not a claim of a terminating bit algorithm for uncomputable real inputs. No polynomial-time bound in \(N\) is asserted.

The minimum intrinsic order for a prescribed bandwidth vector is the least budget for which this finite system is feasible. Feasibility at that least budget cannot rely on dark coordinates that reduce the response below the budget: such a response would also be feasible at the smaller intrinsic order, contradicting minimality. The result does not give a universal closed formula for the minimum order.

For an isotropic endpoint \(A=\lambda I_d\) with \(\lambda>1\) and \(N\ge d\), \(\beta=b(1,\ldots,1,0,\ldots,0)\), where \(b=\tfrac12\log\lambda\) and there are \(d\) ones. Thus the entire attainable region scales by \(b\), and each normalized capacity for a rational-coefficient linear objective is rational (in particular, every coordinate capacity). The following sections prove explicit formulas and sharp separations without using the deep Horn input.

## 4. Complete commuting benchmarks

In this section A>I and every endpoint log length is positive. Commuting means that the merged whitened residues commute pairwise; they can then be simultaneously orthogonally diagonalized. The trace budget is (B3).

### 4.1 Scalar fragments count the commuting modal order exactly

If all \(S_p\) commute, simultaneous orthogonal diagonalization gives scalar responses

\[
f_i(x)=1+\sum_{p\in\mathcal P_i}\frac{p\rho_{ip}}{p-x},
\qquad \rho_{ip}>0.
\]

Let \(m_i=|\mathcal P_i|\). A diagonal residue has rank equal to the number of its positive diagonal entries, so

\[
N=\sum_i m_i.
\tag{C2}
\]

Because \(A>I\), every \(m_i\ge1\). For poles \(p_1 < \cdots < p_{m_i}\), the derivative of \(f_i\) is strictly positive on each pole-free interval. Immediately to the right of each pole it tends to \(-\infty\); immediately to the left of the next pole it tends to \(+\infty\). After the last pole it increases from \(-\infty\) to \(1\). Consequently there is exactly one simple zero \(z_j\) after each pole, with

\[
p_j < z_j < p_{j+1}\quad(j < m_i),\qquad p_{m_i} < z_{m_i}.
\]

The negative set of coordinate \(i\) is exactly the union of the \(m_i\) disjoint log-frequency intervals

\[
\left(\tfrac12\log p_j,\tfrac12\log z_j\right).
\]

Their total length is \(b_i\), either by the scalar case of (B3) or by the product factorization of \(f_i\). Thus the total number of scalar negative-interval fragments is exactly \(N\).

Conversely, finitely many disjoint open intervals on a coordinate, with total length \(b_i\), have a positive-residue scalar realization by Lemma B3. Equal poles on different coordinates are merged without reducing the sum of residue ranks: independent diagonal entries still contribute separate ranks.

### 4.2 An interval-cover decomposition lemma

#### Lemma C1: every interval k-cover can be split into k covers

Let \(I_1,\ldots,I_n\) be bounded open intervals of positive length. Let

\[
E=\left\{y:\sum_i\mathbf1_{I_i}(y)\ge k\right\}.
\]

There is a partition of the interval indices into \(k\) groups such that the union of the intervals in each group covers \(E\), except possibly for interval endpoints. Empty groups are allowed when \(E\) has zero measure.

**Proof.** Divide the line into elementary open cells at all interval endpoints, and keep only the cells in \(E\). Let \(B\) be the incidence matrix of these cells against the intervals. Every column has consecutive ones. Deleting cells outside \(E\) preserves this property: all retained cells between two cells lying in a fixed interval still lie in that interval.

First, a matrix with consecutive ones in every column is totally unimodular. To see this directly, take any square submatrix; it still has the property. Replace row \(j\) by original row \(j\) minus original row \(j-1\), leaving row 1 unchanged. This determinant-preserving transformation produces a matrix in which each column contains at most one \(+1\) and at most one \(-1\). Every square matrix of this last form has determinant \(0\) or \(\pm1\): expand a column with at most one nonzero and use induction, or, if every column has two opposite nonzeros, the sum of the rows is zero. Hence every square minor of \(B\) lies in \(\{0,1,-1\}\).

Suppose there are \(m\) colors still to choose and the remaining number of intervals through row \(r\) is \(d_r\ge m\). Choose one color by variables \(x_i\) satisfying

\[
1\le(Bx)_r\le d_r-m+1,\qquad 0\le x_i\le1.
\tag{C3}
\]

The fractional choice \(x_i=1/m\) is feasible: \(d_r/m\ge1\), and

\[
d_r/m\le d_r-m+1
\quad\Longleftrightarrow\quad
(m-1)(d_r-m)\ge0.
\]

The constraint matrix formed by \(B,-B,I,-I\) is totally unimodular: negating or duplicating rows and appending unit rows preserve total unimodularity. Its right-hand side is integral. The nonempty bounded polytope (C3) therefore has an integral vertex. For completeness, a vertex is determined by a full-rank square active constraint matrix; that integer matrix has determinant \(\pm1\), so Cramer's rule gives integer coordinates. The bounds make these coordinates \(0\) or \(1\).

The selected intervals cover every retained cell, while the upper bounds ensure that at least \(m-1\) intervals remain through every cell. Repeat, starting with \(m=k\). At the final step assign all remaining intervals to the last color. This partitions all intervals into \(k\) covers of \(E\). If there are no retained cells, any partition works. \(\square\)

The consecutive-ones and total-unimodularity argument is classical interval-matrix reasoning. The intended use here is its consequence for the oscillator modal constraint, rather than a claim of novelty for the integrality principle.

#### Lemma C2: the exact one-interval-per-coordinate capacity

For positive prescribed lengths \(\ell_1,\ldots,\ell_n\),

\[
\max_{|I_i|=\ell_i}
\left|\left\{y:\sum_i\mathbf1_{I_i}(y)\ge k\right\}\right|
=
\max_{\{G_1,\ldots,G_k\}\text{ a partition of }\{1,\ldots,n\}}
\min_{1\le j\le k}\sum_{i\in G_j}\ell_i.
\tag{C4}
\]

**Proof.** By Lemma C1, every placement admits a partition for which every group covers the set \(E\). Thus

\[
|E|\le\sum_{i\in G_j}\ell_i
\]

for every group, proving the upper bound. Conversely, fix a partition. Within each group concatenate its intervals consecutively, all groups starting at a common origin. At regular points a group contributes exactly one interval until its total length is exhausted. The set covered by all \(k\) groups has length exactly the minimum group total. Maximizing over the finite collection of partitions proves equality and attainment. \(\square\)

### 4.3 Exact commuting capacity at the minimum order

#### Theorem C3: arbitrary strictly positive endpoint lengths

For \(A>I\), among all commuting models with \(N\le d\),

\[
\max T_k
=\max_{\{G_1,\ldots,G_k\}\text{ a partition of }\{1,\ldots,d\}}
\min_j\sum_{i\in G_j}b_i.
\tag{C5}
\]

Indeed, (C2) and \(m_i\ge1\) force \(m_i=1\) for all coordinates and \(N=d\). Thus each coordinate supplies exactly one negative interval of length \(b_i\). Lemma C2 proves the result. Every placement is realized by one positive-residue mode on each coordinate, so this is an equality for the full stated oscillator class.

For \((b_1,b_2,b_3,b_4)=(t,1,1,1)b\), \(1\le t\le3\), and \(k=2\), the possible optimal partition types reduce to

\[
\{t\}\mid\{1,1,1\},\qquad
\{t,1\}\mid\{1,1\},\qquad
\{1\}\mid\{t,1,1\}.
\]

Their smaller totals are respectively \(t,2,1\). Therefore

\[
\boxed{\max_{\rm commuting,\,N\le4}T_2=\max\{2,t\}\,b.}
\tag{C6}
\]

In particular, **four intervals with lengths \((2,1,1,1)b\) have two-fold coverage at most \(2b\)**, regardless of their placement, and the bound is attained.

### 4.4 Complete isotropic commuting minimum-order theorem

The numerical law below corresponds to the classical minimum-preemption problem for equal jobs on parallel machines. Kumar, Lai, Posner, and Sinha [R11, Section IV, Lemma 4.2 and Theorem 4.1] establish the k-gcd minimum switching/preemption benchmark and a matching scheduling construction, reducing general counts to a residual range between k and 2k. Here one scalar coordinate is a job, a color is a machine, and each extra negative interval is a preemption. We supply the complete graph proof and positive-residue translation for the oscillator class. The gcd formula itself and its scheduling mechanism are used as established baseline structure, not as a new standalone law.

#### Theorem C4: exact minimum modal order for isotropic saturation

Let \(A=\lambda I_d\), \(\lambda>1\), \(b=\tfrac12\log\lambda\), and \(1\le k\le d\). Among all commuting positive-residue models, the minimum order that attains the trace-budget capacity

\[
T_k=L:=db/k
\]

is

\[
\boxed{N_{\rm comm,min}=d+k-\gcd(d,k).}
\tag{C7}
\]

**Lower bound.** Let a commuting model attain \(T_k=L\). Its scalar negative intervals have total length \(db=kL\). The pointwise inequality

\[
n(y)\ge k\mathbf1_{\{n(y)\ge k\}}
\]

has equal integrals, so \(n=k\) almost everywhere on \(E=\{n\ge k\}\) and \(n=0\) almost everywhere outside \(E\).

Apply Lemma C1 to all the scalar interval fragments. Every color covers \(E\), hence has total interval length at least \(L\). Since the sum of all color lengths is \(kL\), each color has total length exactly \(L\).

Form a bipartite graph whose left vertices are the \(d\) coordinates and whose right vertices are the \(k\) colors. Put an edge between a coordinate and a color precisely when one or more positive-length fragments from that coordinate have that color. Give the edge the sum of those lengths. Every left vertex has weighted degree \(b\), and every right vertex has weighted degree \(L=db/k\). There are no isolated vertices. If a connected component has \(m\) left vertices and \(r\) right vertices, equality of the total edge weight computed from either side gives

\[
mb=rL,\qquad km=dr.
\]

Write \(d=gd'\), \(k=gk'\), where \(g=\gcd(d,k)\) and \(\gcd(d',k')=1\). Then a component has \(m=d'q\), \(r=k'q\) for a positive integer \(q\). The sum of these \(q\)'s is \(g\), so the number \(c\) of components satisfies \(c\le g\).

Any finite graph with \(d+k\) vertices and \(c\) components has at least \(d+k-c\) edges. Each edge uses at least one distinct scalar fragment, so the number of edges is at most \(N\). Consequently

\[
N\ge d+k-c\ge d+k-g.
\]

This argument includes every commuting finite multi-pole model, irrespective of its interval ordering or repetitions of pole locations across coordinates.

**Attainment.** Place \(d\) consecutive jobs of length \(b\) on \([0,db)\), cut at the \(k-1\) internal row boundaries \(jL\), and project every row to \([0,L)\). Each job has length \(b\le L\), so its projected pieces do not overlap themselves in positive measure. Every regular point in \([0,L)\) is covered by exactly \(k\) distinct coordinate sets.

A cut \(jL\) is already a job boundary exactly when \(jd/k\) is an integer, equivalently when \(k'\) divides \(j\). Among \(1\le j\le k-1\), exactly \(g-1\) cuts align this way. The other \(k-g\) cuts split a job. Hence there are exactly

\[
d+(k-g)
\]

positive fragments. Scalar interval synthesis realizes them with that modal count. For \(d=k\), every cut aligns and the response has just \(d\) modes; for \(k=1\), there are no cuts and again \(N=d\). This proves (C7). \(\square\)

Equation (C7) is a commuting-class theorem. It is not a lower bound for arbitrary noncommuting residues. Section 6 gives an infinite family that strictly violates such an unrestricted reading.

## 5. Exact anisotropic noncommuting savings

### 5.1 A four-mode noncommuting family attaining the full budget

#### Theorem C5: the full parameter family

Let \(\lambda>1\), \(1\le t\le3\), and set

\[
b=\tfrac12\log\lambda,\qquad r=\lambda^{(t+1)/2},\qquad
\lambda\le r\le\lambda^2.
\]

Define

\[
D=\operatorname{diag}(1,1,\lambda,r),\qquad
u=(u_1,0,u_3,0)^T,
\]

where the square roots are nonnegative and

\[
u_1^2=\frac{(r-\lambda)(r-1)}{\lambda-1},\qquad
u_3^2=\frac{(\lambda^2-r)(r-\lambda)}{\lambda-1}.
\tag{C8}
\]

Both quantities are nonnegative. Put

\[
K=\lambda D+uu^T,\qquad v=D^{-1/2}u,\qquad
G=\lambda I+vv^T,
\]

and let

\[
U=(G-I)^{1/2},\qquad C=D^{1/2}U,
\qquad F(x)=I+C^T(D-xI)^{-1}C.
\tag{C9}
\]

Then this is an admissible positive-residue response satisfying

\[
\operatorname{spec}G=(\lambda^t,\lambda,\lambda,\lambda),\qquad
F(0)=G,\qquad N=4,
\]

and

\[
\boxed{T_1=T_2=\frac{t+3}{2}\,b,\qquad T_3=T_4=0.}
\tag{C10}
\]

Thus \(T_2\) attains its unrestricted trace-budget upper bound, already at the smallest possible modal order.

**Proof: the two spectral identities.** The \(\{e_1,e_3\}\) block of \(K\) is

\[
\begin{pmatrix}\lambda&0\\0&\lambda^2\end{pmatrix}
+\begin{pmatrix}u_1\\u_3\end{pmatrix}
 \begin{pmatrix}u_1&u_3\end{pmatrix}.
\]

The formulas (C8) give

\[
\lambda+\lambda^2+u_1^2+u_3^2=(1+\lambda)r,
\]

\[
\lambda^3+\lambda^2u_1^2+\lambda u_3^2=\lambda r^2.
\]

Therefore its two eigenvalues are \(r\) and \(\lambda r\). The other two eigenvalues, from \(e_2,e_4\), are \(\lambda\) and \(\lambda r\). Hence

\[
\operatorname{spec}D=(1,1,\lambda,r),\qquad
\operatorname{spec}K=(\lambda,r,\lambda r,\lambda r).
\tag{C11}
\]

Also

\[
\|v\|^2=u_1^2+u_3^2/\lambda=r^2/\lambda-\lambda.
\]

The rank-one formula for \(G\) gives three eigenvalues \(\lambda\) and one eigenvalue \(r^2/\lambda=\lambda^t\), including the coincident endpoint case \(t=1\).

**Proof: admissibility and exact modal count.** Since \(G>I\), \(U\) is invertible. Let \(P_p\) denote the spectral projection of \(D\) at the distinct pole \(p\). Then (C9) becomes

\[
F(x)=I+\sum_p\frac{p\,UP_pU}{p-x}.
\]

Every residue \(S_p=UP_pU\) is positive semidefinite, with

\[
\operatorname{rank}S_p=\operatorname{rank}P_p.
\]

Thus the sum of residue ranks is exactly 4, even when poles coincide. Moreover

\[
F(0)=I+U^2=G,
\]

and

\[
D+CC^T=D+D^{1/2}(G-I)D^{1/2}
=\lambda D+uu^T=K.
\]

The standard Schur-complement inertia identity therefore applies:

\[
n_-(F(x))=N_D(x)-N_K(x).
\]

The spectra (C11) show that this difference is 2 on

\[
1 < x < \lambda r
\]

apart from the finitely many exceptional points, and zero outside. The poles \(\lambda,r\) cancel corresponding spectral-count jumps; at \(t=1\) their coincident multiplicities do the same. Thus

\[
T_2=\tfrac12\log(\lambda r)
=\tfrac{t+3}{4}\log\lambda
=\tfrac{t+3}{2}b,
\]

proving (C10). The trace budget is \((t+3)b\), so no allowed model can have larger \(T_2\). Finally \(N\ge\operatorname{rank}(G-I)=4\) for every model, because \(G-I=\sum S_p\); hence order 4 is minimal. \(\square\)

One may also verify

\[
\det F(x)=\frac{(\lambda r-x)^2}{(1-x)^2}
\]

after algebraic cancellation. The positive sign of this determinant on regular points does not imply positive definiteness: the inertia is two negative eigenvalues throughout the stated interval.

Orthogonal conjugation places this response at any fixed endpoint with the same eigenvalue multiset. Therefore comparing (C6) with (C10) does compare models at an identical endpoint, not merely endpoints with different orientations.

### 5.2 Exact advantage and the five-mode commuting realization

For \(1 < t < 3\), combining (C6) and (C10) gives

\[
\frac{\max_{\rm all,\,N\le4}T_2}
     {\max_{\rm commuting,\,N\le4}T_2}
=\frac{t+3}{2\max\{2,t\}}>1.
\tag{C12}
\]

The ratio is maximized at \(t=2\), where it is \(5/4\). It equals one at the boundary parameters \(t=1,3\). The constructed residues must be noncommuting for every interior parameter: otherwise they would contradict the full commuting upper bound (C6).

For all \(1 < t < 3\), the minimum commuting order attaining the unrestricted value \(L=(t+3)b/2\) is exactly 5. Order at most 4 is excluded by (C6). For an explicit upper bound, first normalize lengths by \(b\), write \(\ell=(t+3)/2\), and prescribe the coordinate negative sets

\[
\begin{aligned}
E_1&=(0,t),\\
E_2&=(t,\ell)\ \cup\ (0,t+1-\ell),\\
E_3&=(t+1-\ell,t+2-\ell),\\
E_4&=(t+2-\ell,\ell).
\end{aligned}
\tag{C13}
\]

Every displayed interval has positive length for \(1 < t < 3\). The two pieces of \(E_2\) are disjoint. The four total coordinate lengths are \((t,1,1,1)\); the sets cover \((0,\ell)\) exactly twice, away from endpoints. Multiply all endpoints by \(b\) and apply scalar positive-residue synthesis. There are exactly five fragments and hence five modes. At \(t=1\) or \(t=3\), a split piece disappears and four modes suffice.

This makes two distinct exact comparisons:

* At the fixed minimum budget of four modes, the peak bandwidth improvement is 25%.
* At the common full-budget bandwidth target for \(1 < t < 3\), the minimum order falls from five commuting modes to four allowed modes, a 20% reduction relative to the commuting requirement.

These percentages concern intrinsic modal order and total logarithmic negative-inertia measure in the given finite lossless model.

### 5.3 The proposed lambda = 4 example, fully checked

Choose \(\lambda=4,t=2,r=8\). Then

\[
D=\operatorname{diag}(1,1,4,8),\qquad
u=(\sqrt{28/3},0,\sqrt{32/3},0)^T,
\]

and

\[
K=\begin{pmatrix}
40/3&0&8\sqrt{14}/3&0\\
0&4&0&0\\
8\sqrt{14}/3&0&80/3&0\\
0&0&0&32
\end{pmatrix}.
\]

Its spectrum is \((4,8,32,32)\), while \(G=4I+D^{-1/2}uu^TD^{-1/2}\) has spectrum \((16,4,4,4)\). The residues at poles \(1,4,8\) have ranks \(2,1,1\), respectively. The inertia-count difference is

| x interval | N_D(x) | N_K(x) | negative inertia |
| --- | ---: | ---: | ---: |
| \((0,1)\) | 0 | 0 | 0 |
| \((1,4)\) | 2 | 0 | 2 |
| \((4,8)\) | 3 | 1 | 2 |
| \((8,32)\) | 4 | 2 | 2 |
| \((32,\infty)\) | 4 | 4 | 0 |

The exact values are therefore

\[
T_{2,\rm all,N=4}=\tfrac12\log32=\tfrac52\log2,
\qquad
T_{2,\rm comm,N\le4}=2\log2.
\]

At this same endpoint and target \(\tfrac52\log2\), the exact minimum orders are 4 in the unrestricted class and 5 in the commuting class.

### 5.4 An infinite family with exact 25% bandwidth and 20% modal improvements

#### Theorem C6: block amplification with exact resource optimality

Let \(m\ge1\), \(d=4m\), \(k=2m\), and let the fixed endpoint have eigenvalues

\[
\lambda^2\text{ with multiplicity }m,
\qquad
\lambda\text{ with multiplicity }3m,
\qquad \lambda>1.
\]

With \(b=\tfrac12\log\lambda\),

\[
\boxed{
\max_{\rm all,\,N\le4m}T_{2m}=\tfrac52b,
\qquad
\max_{\rm commuting,\,N\le4m}T_{2m}=2b.
}
\tag{C14}
\]

The minimum orders achieving the common full-budget target \(T_{2m}=5b/2\) are exactly

\[
\boxed{N_{\rm all,min}=4m,\qquad N_{\rm comm,min}=5m.}
\tag{C15}
\]

**Unrestricted construction and optimality.** Take the orthogonal direct sum of \(m\) copies of Theorem C5 at \(t=2\), with identical pole scales. Every block contributes exactly two negative eigenvalues over the same log-frequency interval of length \(5b/2\), and zero elsewhere. Thus the total inertia is \(2m\) on that interval, with \(N=4m\). Merging equal poles adds ranks across the orthogonal blocks, so the modal count remains \(4m\). The total endpoint budget is \(5mb\); dividing by \(k=2m\) bounds \(T_{2m}\) by \(5b/2\). The endpoint-rank lower bound gives \(N\ge4m\).

**Commuting capacity at order \(4m\).** By Theorem C3 this is a partition problem with \(m\) lengths \(2b\) and \(3m\) lengths \(b\), divided into \(2m\) groups. Every group total is an integer multiple of \(b\). Its average is \(5b/2\), so the smallest group total is at most \(2b\). Equality is attained by taking \(m\) singleton groups containing one \(2b\) length and \(m\) groups containing three \(b\) lengths. This proves the second equality in (C14).

**Commuting lower bound for saturation.** Consider any commuting model attaining \(T_{2m}=5b/2\), with \(m_i\) fragments on coordinate \(i\), so \(N=\sum_i m_i\). Apply Lemma C1 to all fragments and to the set covered at least \(2m\) times. Every color covers a set of length \(5b/2\); all \(2m\) color totals sum to \(5mb\). Consequently every color total is exactly \(5b/2\).

Each color must contain at least one fragment whose length divided by \(b\) is not an integer; otherwise its sum would be an integer rather than \(5/2\). The number of noninteger-length fragments is therefore at least \(2m\).

A coordinate with \(m_i=1\) contributes no such fragment, because its entire length is either \(b\) or \(2b\). A coordinate with \(m_i\ge2\) contributes at most

\[
m_i\le2(m_i-1)
\]

noninteger-length fragments. Summing over all \(4m\) coordinates gives

\[
2m\le\#\{\text{noninteger-length fragments}\}
\le2\sum_i(m_i-1)=2(N-4m).
\]

Hence \(N\ge5m\). Finally take \(m\) orthogonal copies of the five-mode commuting response (C13) with \(t=2\), all at the same frequency scale. This attains \(T_{2m}=5b/2\) using exactly \(5m\) modes. Equations (C14)-(C15) follow. \(\square\)

This is an exact optimum-versus-optimum resource comparison for an infinite endpoint family. It does not assert that noncommuting responses always improve every endpoint or every modal budget.



![Exact resource comparisons for generalized-channel models. The first panel compares logarithmic bandwidth at the same budget; the other panels compare the minimum modal requirements at the same target.](figures/noncommuting_resource_comparison.png)

## 6. Isotropic budgets, obstruction, and exact minimum-order families

In this section N denotes the intrinsic modal order of a displayed minimal representation, except in explicit upper-budget statements and the converse spectral representation in Section 6.2. Every order bound therefore also applies when N is replaced by an allowed larger budget.

### 6.1 A universal fixed-order bound, including noncommuting residues

Assume the whitened endpoint is \(A=\lambda I_d\), \(\lambda>1\), and put
\(b=\frac12\log\lambda\). A minimal factorization of the positive residues writes
\[
 F(x)=I_d+(\lambda-1)U^TD(D-xI_N)^{-1}U,\qquad U^TU=I_d,
\]
where \(D>0\) is diagonal and each pole occurs with its merged residue rank.
Let \(P=UU^T\) and
\[
 K=D^{1/2}(I+(\lambda-1)P)D^{1/2}.
\]
Then \(D\preceq K\preceq\lambda D\). By (B2),
\[
 n_-(F(x))=N_D(x)-N_K(x)
 \le N_D(x)-N_{\lambda D}(x).
\]
In logarithmic frequency the right side is the overlap count of \(N\) intervals
of length \(b\). Sort their starting points and color interval indices modulo
\(k\). At each point, the active equal-length intervals form a consecutive block in this order. Every point in at least \(k\) intervals lies in the union of every color.
The smallest color has \(\lfloor N/k\rfloor\) intervals. Consequently
\[
 \boxed{T_k\le \lfloor N/k\rfloor b.} \tag{MO1}
\]
This is in addition to the trace bound \(T_k\le db/k\). If \(T_k=db/k\), then
\[
 \boxed{N\ge k\lceil d/k\rceil.} \tag{MO2}
\]
No commuting assumption was used.

### 6.2 Codimension one: elementary exact spectral description

Set \(N=d+1\). Write \(P=I-ww^T\), \(\|w\|=1\). Thus
\[
 K=\lambda D-vv^T,\qquad v=\sqrt{\lambda-1}\,D^{1/2}w.
\]
Let \(p_1\le\cdots\le p_N\) and \(z_1\le\cdots\le z_N\) be the spectra
of \(D\) and \(K\). Rank-one negative interlacing gives
\[
 z_i\le\lambda p_i,\qquad z_i\ge\lambda p_{i-1}\quad(i\ge2).
\]
The determinant identity gives \(\det K/\det D=\lambda^{N-1}\).
Writing \(a_i=\log_\lambda p_i\), \(c_i=\log_\lambda z_i\), one obtains
\[
 c_i=a_i+1-\delta_i,\quad \delta_i\ge0,\quad
 \sum_i\delta_i=1,\qquad
 a_i-a_{i-1}=\delta_i+g_i,\quad g_i\ge0\ (i\ge2). \tag{MO3}
\]
Conversely any positive spectra satisfying these interlacing inequalities and
the determinant ratio admit this rank-one representation in dimension N. This converse permits a nonminimal representation: the resulting intrinsic order is at most N, and equality requires the residue ranks at the distinct poles to sum to N. For example, D=I_N and a unit complementary vector give a single merged pole of rank N-1. Exact order is checked separately in the constructions below. Indeed standard
partial-fraction inverse rank-one synthesis gives
\(K=\lambda D-vv^T\). The matrix determinant lemma then yields
\[
 v^TD^{-1}v=\lambda-1,
\]
so the reconstructed \(w\) is unit. This argument can be made completely
elementary by the residue formula (MO6) in Section 6.4; no multiplicative Horn theorem
is needed for the constructions below.

At a regular \(y=\log_\lambda x\), the negative count is
\(\#\{a_i < y\}-\#\{c_i < y\}\). Its \(k\)-coverage set equals
\[
 E_k=\bigcup_{i=1}^{N-k+1}(a_{i+k-1},c_i), \tag{MO4}
\]
with empty intervals discarded. \(T_k=b\,|E_k|\).

### 6.3 An exact fixed-budget family: \(d=2k-1,\ N=2k\)

For every integer \(k\ge2\),
\[
 \boxed{\max_{N\le2k,\ d=2k-1}T_k=\frac32 b.} \tag{MO5}
\]
The maximum is over the entire positive-residue matrix class, including
noncommuting residues.

#### Upper bound

The only smaller possible modal order is \(N=2k-1=d\), whose value is at most
\(b\) by (MO1). For \(N=2k\), use (MO3). Put \(g=g_{k+1}\).
By (MO4), \(E_k\subset(a_k,c_{k+1})\), whence
\[
 |E_k|\le c_{k+1}-a_k=1+g.
\]
Before \(a_{k+1}\), at most the first \(k\) intervals can be active, so all of
them must be active. After \(c_k\), at least the first \(k\) have ended, so all
of the last \(k\) must have begun. Therefore
\[
 E_k\subset
 (a_k,c_1)\ \cup\ (a_{k+1},c_k)\ \cup\ (a_{2k},c_{k+1}).
\]
The sum of positive lengths of the two outer intervals is at most one:
\[
 (c_1-a_k)_+\le1-\sum_{i=1}^k\delta_i,\qquad
 (c_{k+1}-a_{2k})_+\le\sum_{i=1}^k\delta_i.
\]
The central length is at most \((1-g)_+\). Hence
\[
 |E_k|\le\min\{1+g,\;1+(1-g)_+\}\le\frac32.
\]
This proves the universal upper bound.

#### Attainment by a commuting model

Assign \(k-1\) scalar coordinates the negative log-frequency interval \([0,b]\),
another \(k-1\) coordinates the interval \([b/2,3b/2]\), and the last coordinate
the two intervals \([0,b/2]\cup[b,3b/2]\). Each coordinate has total length
\(b\), so the endpoint is \(\lambda I_{2k-1}\). There are \(2k\) scalar
interval factors. The negative counts on the three successive half-length
cells are \(k,\ 2k-2,\ k\).

Explicitly let \(t=\sqrt\lambda\). The last scalar response is
\[
 f(x)=\frac{(t-x)(t^3-x)}{(1-x)(t^2-x)}
 =1+\frac{\rho_1}{1-x}+\frac{t^2\rho_{t^2}}{t^2-x},
\]
where
\[
 \rho_1=\frac{t^3-1}{t+1}>0,\qquad
 \rho_{t^2}=\frac{t(t-1)}{t+1}>0,\qquad
 \rho_1+\rho_{t^2}=\lambda-1.
\]
For \(k\ge3\), the trace-optimal unrestricted value
\((2-1/k)b\) is strictly larger than \(3b/2\). Thus the extra first mode is
provably insufficient in this entire family, even with noncommutativity.

### 6.4 A sharply different family: saturation with one extra mode

Let \(h\ge2\), \(d=h^2-1\), \(k=h\), and \(N=h^2\). Put
\[
 \delta=1-\frac1h,\qquad L=h-\frac1h.
\]
Construct the spectrum of \(D\) using logarithms to base \(\lambda\):

* integer \(j=0,\ldots,h-1\), multiplicity \(h-j\);
* offset \(j+\delta\), \(j=0,\ldots,h-2\), multiplicity \(j+1\).

The multiplicities sum to \(h^2\). All poles are positive. Let
\[
 q_j=\lambda^j,\qquad \gamma_j=\lambda^{j-1/h},\qquad 1\le j\le h.
\]
There is strict interlacing
\[
 0 < \gamma_1 < q_1 < \gamma_2 < q_2 < \cdots < \gamma_h < q_h.
\]
Define
\[
 R(x)=\prod_{j=1}^h\frac{\gamma_j-x}{q_j-x}
     =1-\sum_{j=1}^h\frac{\beta_j}{q_j-x},\qquad
 \beta_j=-\frac{\prod_{\ell=1}^h(\gamma_\ell-q_j)}
                    {\prod_{\ell\ne j}(q_\ell-q_j)}>0. \tag{MO6}
\]
The sign follows directly from strict interlacing. Equality follows by
matching all simple residues and the limit one at infinity.

Choose one internal coordinate from each integer pole
\(p_j=q_j/\lambda=\lambda^{j-1}\). Let \(v\) be supported on those \(h\)
coordinates with \(v_j=\sqrt{\beta_j}\), and set
\[
 w_j=\frac{v_j}{\sqrt{(\lambda-1)p_j}},
\]
zero elsewhere. Since \(R(0)=\lambda^{-1}\),
\[
 \sum_j\frac{\beta_j}{q_j}=1-\lambda^{-1},\qquad
 \|w\|^2=\frac{\lambda}{\lambda-1}\sum_j\frac{\beta_j}{q_j}=1.
\]
Let \(U\) be any orthonormal basis matrix for \(w^\perp\) and define
\[
 S_p=(\lambda-1)U^TE_pU,\qquad
 F(x)=I_d+\sum_p\frac{pS_p}{p-x}. \tag{MO7}
\]
Here \(E_p\) projects onto the pole-\(p\) eigenspace of \(D\).
The residues are positive semidefinite and sum to \((\lambda-1)I_d\).
Because \(w\) has positive components in \(h\ge2\) distinct pole groups,
no pole eigenspace contains \(w\). Consequently
\(\operatorname{rank}S_p=\operatorname{rank}E_p\), so the intrinsic modal
order is exactly \(h^2\), rather than just an upper bound.

For this model
\[
 K=\lambda D-vv^T
   =D^{1/2}(I+(\lambda-1)UU^T)D^{1/2}.
\]
On the \(h\)-dimensional support of \(v\), the determinant lemma and (MO6)
replace \(q_1,\ldots,q_h\) by \(\gamma_1,\ldots,\gamma_h\). All other eigenvalues
of \(\lambda D\) remain. For the integer log-poles, the shift by one produces multiplicities h-j+1 at j=1,...,h; replacing one eigenvalue at each such location leaves multiplicities h-j at j=1,...,h-1. For offset log-poles, the shift produces multiplicity j at j+delta, j=1,...,h-1; the newly inserted gamma values add one at every j+delta, j=0,...,h-1. Thus the original offset multiplicities are restored except at the final location L, which has multiplicity h. Counting the resulting multiplicities gives:

* every pole of \(D\) except its \(h\) copies of \(1\) also occurs in \(K\),
  with exactly the same multiplicity;
* \(K\) instead has \(h\) copies of \(\lambda^L\).

Thus
\[
 \frac{\det(K-xI)}{\det(D-xI)}
   =\left(\frac{\lambda^L-x}{1-x}\right)^h,\qquad
 n_-(F(x))=
 \begin{cases}
 h,&1 < x < \lambda^L,\\
 0,&x < 1\ \text{or}\ x>\lambda^L,
 \end{cases} \tag{MO8}
\]
away from the finite pole/zero set. Therefore
\[
 T_h=Lb=\frac{h^2-1}{h}b=\frac{db}{h}.
\]
By (MO2), every saturating model has
\(N\ge h\lceil(h^2-1)/h\rceil=h^2\). We have proved the exact formula
\[
 \boxed{N_{\min}^{\rm all}(h^2-1,h)=h^2.} \tag{MO9}
\]

This falsifies \(N_{\min}^{\rm all}=d+k-\gcd(d,k)\) for every \(h\ge3\).
That formula remains correct for simultaneously diagonalizable whitened
residues, as proved in Theorem C4.
For this family its value is \(h^2+h-2\).

#### Scaled families

Take \(m\ge1\) direct summands of (MO7), sharing the same pole range and endpoint.
Then
\[
 d=m(h^2-1),\quad k=mh,\quad N=mh^2,\quad T_k=(h-1/h)b.
\]
For \(N < mh^2\), (MO1) gives \(T_k\le(h-1)b\), which is strictly smaller.
Consequently the all-model minimum is exactly \(mh^2\). The commuting minimum
is \(m(h^2+h-2)\). The relative reduction in the required internal modal budget
is \((h-2)/(h^2+h-2)\). It equals \(1/10\) for \(h=3\), and \(1/9\) for \(h=4\).
These are generalized-coordinate dimensions; they must not be described as a
three-dimensional local displacement material or an acoustic-decibel gain.

### 6.5 Fully exact \(d=8,\ k=3,\ N=9,\ \lambda=8\) certificate

Take
\[
 D=\operatorname{diag}(1,1,1,4,8,8,32,32,64).
\]
Let \(w\) be zero except in coordinates \(1,5,9\), with squared components
\[
 (w_1^2,w_5^2,w_9^2)=\frac1{1029}(124,270,635).
\]
These are positive and sum to one. Then
\[
 v=\sqrt7\,D^{1/2}w,\qquad
 (v_1^2,v_5^2,v_9^2)=
 \left(\frac{124}{147},\frac{720}{49},\frac{40640}{147}\right).
\]
The support block has diagonal \((8,64,512)\), and
\[
 1-\frac{124/147}{8-x}
   -\frac{720/49}{64-x}
   -\frac{40640/147}{512-x}
 =
 \frac{(4-x)(32-x)(256-x)}
      {(8-x)(64-x)(512-x)}. \tag{MO10}
\]
Thus
\[
 \operatorname{spec}K=(4,8,8,32,32,64,256,256,256).
\]
Set \(U\) to any orthonormal basis of \(w^\perp\subset\mathbb R^9\), and
\(S_p=7U^TE_pU\). The merged residue ranks at poles \(1,4,8,32,64\) are
\(3,1,2,2,1\), totaling nine. The response has \(F(0)=8I_8\), and exactly
three negative eigenvalues at every regular \(1 < x < 256\).
Hence \(T_1=T_2=T_3=\frac12\log256\), \(T_4=\cdots=T_8=0\).
This is the trace-optimal \(T_3=(8/3)b\).

The noncommutativity can be checked independently of the choice of \(U\).
If \(\alpha=w^TE_1w,\ \beta=w^TE_8w,\ \gamma=1-\alpha-\beta\), then
\[
 \|[S_1,S_8]\|_F^2
 =2\cdot7^4\alpha\beta\gamma
 =\frac{1574800}{16807}>0. \tag{MO11}
\]
Proof: write \(a=U^TE_1w,\ c=U^TE_8w\). The commutator is
\(7^2(ca^T-ac^T)\). Their squared norms are
\(\alpha(1-\alpha),\beta(1-\beta)\), and \(a^Tc=-\alpha\beta\).
The rank-two skew-symmetric norm identity gives (MO11).

Determinant pole-zero cancellation at \(4,8,32,64\) does not remove any
internal mode from the matrix realization: the merged residue ranks remain
\(3,1,2,2,1\). This distinction is essential to the example.

## 7. Relative viscous damping: a sharp envelope and minimum-coordinate bandwidth

We now add relative viscous dissipation to the positive mechanical realization and retain real driving frequencies. The scalar effective-inertia coefficient of a damped mass-in-mass oscillator is classical; see Frazier and Hussein [R8, Eq. (29)] and the complex-stiffness formulation of Wang, Wang, and Laude [R9, Eq. (21)]. In particular, the dissipative spring coefficient occurs in both the numerator and the denominator. The results below give its sharp matrix envelope for arbitrary positive semidefinite modal geometry, an exact damping threshold independent of the number of internal coordinates, and an exact bandwidth formula at the minimum coordinate count.

### 7.1. Mechanical realization and the damped objective

Work in the whitened host coordinates used to define \(A\). Let \(u\in\mathbb R^d\), let \(q_1,\ldots,q_N\in\mathbb R\) be scalar internal coordinates, and choose
\[
 p_\ell>0,\qquad \gamma_\ell>0,\qquad v_\ell\in\mathbb R^d,
 \qquad S_\ell=v_\ell v_\ell^T,\qquad
 \sum_{\ell=1}^N S_\ell=A-I.
\]
Write \(\mathcal D=\{(p_\ell,\gamma_\ell,v_\ell)\}_{\ell=1}^N\) for this realization. Its kinetic energy, potential energy, and Rayleigh dissipation function are
\[
 \mathcal T=\frac12\left(|\dot u|^2+\sum_{\ell=1}^N\dot q_\ell^2\right),
 \qquad
 \mathcal V=\frac12\sum_{\ell=1}^Np_\ell(q_\ell-v_\ell^Tu)^2,
 \qquad
 \mathcal R=\frac12\sum_{\ell=1}^N
       \gamma_\ell(\dot q_\ell-v_\ell^T\dot u)^2.
\]
Thus \(\mathcal T\) is positive definite and \(\mathcal V,\mathcal R\) are nonnegative. If an external force \(f\) acts on the host coordinates, the equations of motion are
\[
\begin{aligned}
 \ddot q_\ell+p_\ell(q_\ell-v_\ell^Tu)
       +\gamma_\ell(\dot q_\ell-v_\ell^T\dot u)&=0,\\
 \ddot u-\sum_{\ell=1}^Nv_\ell
   \bigl[p_\ell(q_\ell-v_\ell^Tu)
       +\gamma_\ell(\dot q_\ell-v_\ell^T\dot u)\bigr]&=f.
\end{aligned}
\]
They satisfy
\[
 \frac{d}{dt}(\mathcal T+\mathcal V)=f^T\dot u-2\mathcal R.
\]

Use the harmonic convention \(e^{-i\omega t}\), with \(\omega>0\), and put
\(\alpha_\ell=p_\ell-i\gamma_\ell\omega\). The internal equation gives
\[
 (\alpha_\ell-\omega^2)q_\ell=\alpha_\ell v_\ell^Tu,
 \qquad
 \alpha_\ell(q_\ell-v_\ell^Tu)=\omega^2q_\ell.
\]
Substitution in the host equation therefore yields \(f=-\omega^2F_{\mathcal D}(\omega)u\), where
\[
 F_{\mathcal D}(\omega)
   =I+\sum_{\ell=1}^N
      \frac{p_\ell-i\gamma_\ell\omega}
           {p_\ell-\omega^2-i\gamma_\ell\omega}\,S_\ell.
\]
The denominator is nonzero for every real \(\omega>0\). This response has
\[
 F_{\mathcal D}(0)=A,\qquad
 \lim_{\omega\to\infty}F_{\mathcal D}(\omega)=I,
 \qquad
 \operatorname{Im}F_{\mathcal D}(\omega)
 =\sum_{\ell=1}^N
   \frac{\gamma_\ell\omega^3}
        {(p_\ell-\omega^2)^2+\gamma_\ell^2\omega^2}\,S_\ell
 \succeq0.
\]
At zero damping it reduces to the lossless response \(F(\omega^2)\). Replacing its numerator by \(p_\ell\) would produce a different constitutive model.

The dimensionless damping parameter used here is
\[
 \delta_\ell=\frac{\gamma_\ell}{\sqrt{p_\ell}}
            =2\zeta_\ell,
 \qquad
 \zeta_\ell=\frac{\gamma_\ell}{2\sqrt{p_\ell}},
\]
where \(\zeta_\ell\) is the conventional isolated-oscillator damping ratio with the host held fixed. Throughout this section, \(N\) counts scalar internal coordinates in the displayed realization. It is not identified with a McMillan degree of a general damped rational matrix. In particular, the lossless minimal-modal-order interpretation from the preceding sections is not an additional assumption on the damped system.

Since \(F_{\mathcal D}\) is complex symmetric, its Hermitian part equals its entrywise real part. Define
\[
 R_{\mathcal D}(\omega)
   =\frac{F_{\mathcal D}(\omega)+F_{\mathcal D}(\omega)^*}{2},
 \qquad
 T_k^\eta(\mathcal D)
   =\int_0^\infty
       {\bf1}_{\{n_-(R_{\mathcal D}(\omega)+\eta I)\ge k\}}
       \frac{d\omega}{\omega},
 \qquad 1\le k\le d,\quad \eta\ge0.
\]
Thus \(T_k^\eta\) measures total logarithmic frequency coverage by at least \(k\) eigenvalues strictly below \(-\eta\). The margin \(\eta\) is expressed in units of the whitened host inertia. Both endpoints of \(R_{\mathcal D}+\eta I\) are positive definite, so this integral is finite. Its determinant is a rational function of \(\omega^2\), is positive at \(\omega=0\), and has no pole on the positive real axis. Consequently it has only finitely many positive zeros. Replacing strict threshold crossing by the weak inequality changes no logarithmic measure.

### 7.2. A sharp pointwise envelope for arbitrary coordinate count

**Proposition 7.1 (sharp matrix envelope).** Suppose every internal coordinate satisfies \(\delta_\ell\ge\delta>0\), and define
\[
 c(\delta)=
 \begin{cases}
 \displaystyle\frac{(1-\delta)^2}{\delta(2-\delta)},
       &0 < \delta < 1,\\[6pt]
 0,&\delta\ge1.
 \end{cases}
\]
For every \(\omega>0\),
\[
 R_{\mathcal D}(\omega)\succeq I-c(\delta)(A-I).
 \tag{P1}
\]
No commutativity assumption on the \(S_\ell\) is required. For \(0 < \delta < 1\), equality is attainable at any prescribed frequency \(\omega_*>0\), for every endpoint \(A\succeq I\), using \(\operatorname{rank}(A-I)\) scalar internal coordinates. For \(\delta\ge1\), the lower envelope \(I\) is approached at any prescribed positive frequency. If \(A\ne I\), it is not attained there by a realization with positive finite \(p_\ell\).

**Proof.** With \(y=\omega^2/p_\ell\) and \(\varepsilon=\delta_\ell\), the real scalar coefficient multiplying \(S_\ell\) is
\[
 q_\varepsilon(y)
  =\frac{1+(\varepsilon^2-1)y}
         {(1-y)^2+\varepsilon^2y},
 \qquad y>0.
\]
The denominator is strictly positive. For \(0 < \varepsilon < 1\), direct expansion gives the exact identity
\[
 q_\varepsilon(y)+c(\varepsilon)
  =\frac{\bigl((1-\varepsilon)y-1\bigr)^2}
         {\varepsilon(2-\varepsilon)
           \bigl((1-y)^2+\varepsilon^2y\bigr)}
  \ge0.
 \tag{P2}
\]
Equality holds exactly at \(y=(1-\varepsilon)^{-1}\). Also
\[
 c(\varepsilon)=\frac1{\varepsilon(2-\varepsilon)}-1
\]
is decreasing on \((0,1)\). For \(\varepsilon\ge1\), the numerator of \(q_\varepsilon\) is positive and hence \(q_\varepsilon(y)>0\). It follows in every case that \(\varepsilon\ge\delta\) implies \(q_\varepsilon(y)\ge-c(\delta)\). Multiplying these scalar inequalities by \(S_\ell\succeq0\) and summing proves (P1).

For sharpness when \(0 < \delta < 1\), choose a rank-one decomposition
\[
 A-I=\sum_{\ell=1}^{r}v_\ell v_\ell^T,
 \qquad r=\operatorname{rank}(A-I),
\]
and set, for every \(\ell\),
\[
 p_\ell=(1-\delta)\omega_*^2,\qquad
 \gamma_\ell=\delta\sqrt{p_\ell}.
\]
Then \(y_\ell=(1-\delta)^{-1}\), so every term attains equality in (P2) at \(\omega_*\). If \(\delta\ge1\), use the same rank-one decomposition, take a common \(p_\ell=t>0\), and set \(\gamma_\ell=\delta\sqrt t\). As \(t\downarrow0\), every \(y_\ell=\omega_*^2/t\) tends to infinity and \(q_\delta(y_\ell)\to0\), proving sharpness of the infimum \(I\). For finite positive parameters, each coefficient is strictly positive in this regime. Their positive semidefinite sum is nonzero whenever \(A-I\ne0\), so equality with \(I\) is impossible. \(\square\)

### 7.3. An exact damping threshold independent of coordinate count

**Proposition 7.2 (isotropic threshold).** Fix \(A=\lambda I\), \(\lambda>1\), a margin \(\eta\ge0\), and a common lower bound \(\delta_\ell\ge\delta>0\). Put
\[
 a=\frac{\lambda+\eta}{1+\eta}>1.
\]
For any \(1\le k\le d\), there exists a finite-coordinate realization with \(T_k^\eta>0\) if and only if
\[
 \delta < \delta_{\rm crit}(\lambda,\eta)
       :=1-\frac1{\sqrt a}
        =1-\sqrt{\frac{1+\eta}{\lambda+\eta}}.
 \tag{P3}
\]
Whenever this strict inequality holds, a realization with \(N=d\) and coincident resonances has all \(d\) eigenvalues below \(-\eta\) on an open frequency interval.

**Proof.** The matrix envelope gives
\[
 R_{\mathcal D}(\omega)+\eta I
 \succeq
 \bigl(1+\eta-(\lambda-1)c(\delta)\bigr)I.
\]
For \(\delta\ge1\), the right side is positive definite. For \(0 < \delta < 1\), negativity of its scalar coefficient is equivalent to
\[
 c(\delta)>\frac{1+\eta}{\lambda-1}=\frac1{a-1}.
\]
Using \(c(\delta)=1/[\delta(2-\delta)]-1\), this is equivalent to
\[
 \delta(2-\delta) < 1-\frac1a,
 \qquad\text{or}\qquad
 (1-\delta)^2>\frac1a,
\]
which is exactly (P3). At and above the critical damping, (P1) therefore rules out an eigenvalue strictly below \(-\eta\) at every positive frequency, independently of \(N\).

Conversely, assume (P3). Take \(v_\ell=\sqrt{\lambda-1}\,e_\ell\), \(\ell=1,\ldots,d\), and use the common parameters from the equality construction in Proposition 7.1. At the prescribed \(\omega_*\),
\[
 R_{\mathcal D}(\omega_*)
   =\bigl(1-(\lambda-1)c(\delta)\bigr)I
   \prec-\eta I.
\]
Continuity gives an open interval on which all \(d\) eigenvalues remain below the threshold. This interval has positive logarithmic measure and contributes to every \(T_k^\eta\). At \(\delta=\delta_{\rm crit}\), the same construction only touches \(-\eta I\); strict negative-threshold coverage is absent for every admissible realization. \(\square\)

The same envelope also gives a sharp anisotropic pointwise statement. For \(0 < \delta < 1\), at every frequency,
\[
 n_-(R_{\mathcal D}(\omega)+\eta I)
 \le
 \#\left\{j:\lambda_j(A)>
               1+\frac{1+\eta}{c(\delta)}\right\}.
\]
Indeed, negative index cannot increase when a real symmetric matrix is increased in Loewner order. The common-resonance equality construction in Proposition 7.1 attains this index at any prescribed frequency. Eigenvalues of \(A\) at the displayed boundary contribute zero eigenvalues to the envelope and are excluded by the strict threshold convention.

### 7.4. Exact bandwidth at the minimum coordinate count

For \(A=\lambda I\), the identity \(\sum_\ell v_\ell v_\ell^T=(\lambda-1)I\) forces \(N\ge d\). The next theorem therefore treats the minimum possible scalar-coordinate count.

**Theorem 7.3 (minimum-coordinate capacity).** Fix \(A=\lambda I\), \(\lambda>1\), \(\eta\ge0\), and \(\delta>0\). With \(a=(\lambda+\eta)/(1+\eta)\), define
\[
 W(a,\delta)=
 \begin{cases}
 \displaystyle\operatorname{arcosh}
       \left(\frac{a+1-a\delta^2}{2\sqrt a}\right),
       &0 < \delta < 1-a^{-1/2},\\[7pt]
 0,&\delta\ge1-a^{-1/2}.
 \end{cases}
\]
Then, for \(1\le k\le d\),
\[
 \max_{\substack{\mathcal D:\,A=\lambda I,\ N=d\\
                  \delta_\ell\ge\delta\ \text{for all }\ell}}
       T_k^\eta(\mathcal D)
    =\left\lfloor\frac dk\right\rfloor W(a,\delta).
 \tag{P4}
\]
The maximum is attained. Its value is unchanged if every damping parameter is required to equal \(\delta\).

**Proof.** Form the \(d\times d\) matrix \(V\) whose \(\ell\)-th row is \(v_\ell^T\). Since
\[
 V^TV=(\lambda-1)I,
\]
there is an orthogonal matrix \(O\) such that \(V=\sqrt{\lambda-1}\,O\). Consequently
\[
 F_{\mathcal D}(\omega)
 =O^T\operatorname{diag}\bigl(f_1(\omega),\ldots,f_d(\omega)\bigr)O,
 \qquad
 f_\ell(\omega)
 =1+(\lambda-1)
       \frac{1-i\delta_\ell\sqrt{y_\ell}}
            {1-y_\ell-i\delta_\ell\sqrt{y_\ell}},
 \qquad y_\ell=\frac{\omega^2}{p_\ell}.
\]
Thus the threshold index is the number of scalar entries with
\(\operatorname{Re}f_\ell+\eta < 0\).

For any \(\varepsilon>0\), define \(D_\varepsilon(y)=(1-y)^2+\varepsilon^2y\). Direct simplification gives
\[
 1+(a-1)q_\varepsilon(y)
   =\frac{P_{a,\varepsilon}(y)}{D_\varepsilon(y)},
 \qquad
 P_{a,\varepsilon}(y)
   =y^2+(a\varepsilon^2-a-1)y+a.
 \tag{P5}
\]
The left side is \((\operatorname{Re}f_\ell+\eta)/(1+\eta)\) when \(\varepsilon=\delta_\ell\) and \(y=y_\ell\). Since \(D_\varepsilon(y)>0\), the sign is determined by this quadratic.

Put \(B=a+1-a\varepsilon^2\). The quadratic \(y^2-By+a\), with \(a>0\), is negative for some \(y>0\) precisely when \(B>2\sqrt a\). Equivalently,
\[
 \varepsilon < 1-a^{-1/2}.
\]
In this case its two roots are positive and satisfy
\[
 y_\pm(a,\varepsilon)
   =\frac{B\pm\sqrt{B^2-4a}}2,
 \qquad
 y_-y_+=a.
\]
The scalar negative-threshold set is the interval
\[
 \sqrt{p_\ell y_-(a,\delta_\ell)}
        < \omega < 
 \sqrt{p_\ell y_+(a,\delta_\ell)}.
\]
Its length on the \(t=\log\omega\) axis is
\[
 \frac12\log\frac{y_+(a,\delta_\ell)}{y_-(a,\delta_\ell)}
   =\operatorname{arcosh}
       \left(\frac{a+1-a\delta_\ell^2}{2\sqrt a}\right)
   =W(a,\delta_\ell).
\]
At criticality the roots coincide, and above it the negative-threshold set is empty. The function \(W(a,\varepsilon)\) decreases on the interval where it is positive and is zero thereafter. Therefore every scalar interval has length at most \(W(a,\delta)\).

If \(W(a,\delta)=0\), Proposition 7.2 proves (P4). Suppose \(W:=W(a,\delta)>0\). Enlarge each nonempty scalar interval on the logarithmic axis to an interval of length \(W\), and replace an empty one by any interval of length \(W\). This cannot decrease the set covered by at least \(k\) intervals. Sort the left endpoints of the resulting \(d\) intervals as
\[
 s_1\le s_2\le\cdots\le s_d.
\]
Away from the finitely many endpoints, the active indices at a point \(t\) are precisely those satisfying \(t-W < s_i < t\), so they form a consecutive set. Color the ordered indices by their residues modulo \(k\). Any consecutive set of at least \(k\) indices contains every color. Choose a color having \(\lfloor d/k\rfloor\) indices. The set of points covered at least \(k\) times is contained in the union of the intervals of that color, and hence has measure at most \(\lfloor d/k\rfloor W\). This proves the upper bound even when the individual damping parameters exceed \(\delta\).

For attainment, take \(v_\ell=\sqrt{\lambda-1}\,e_\ell\) and set every \(\delta_\ell=\delta\). Write \(d=gk+r\), with \(g=\lfloor d/k\rfloor\) and \(0\le r < k\). Choose \(g\) pairwise disjoint logarithmic intervals of length \(W\), assigning \(k\) coordinates to each interval. If \(r>0\), assign the remaining \(r\) coordinates a further interval of length \(W\) disjoint from all the others. Every such placement is realized by positive parameters: to place the left endpoint at \(s_\ell\), set
\[
 p_\ell=\frac{e^{2s_\ell}}{y_-(a,\delta)},
 \qquad
 \gamma_\ell=\delta\sqrt{p_\ell}.
\]
Exactly the \(g\) groups of \(k\) coordinates contribute to the \(k\)-coverage set, whose total measure is \(gW\). This proves attainment with all damping parameters equal to their lower bound. \(\square\)

The continuous zero-damping extension is
\[
 W(a,0)=\frac12\log a.
\]
Thus (P4) recovers the lossless minimum-coordinate bandwidth after the negative-margin normalization \(a=(\lambda+\eta)/(1+\eta)\). For example, when \(\lambda=4\), \(\eta=0\), and \(\delta=1/4\),
\[
 \delta_{\rm crit}=\frac12,\qquad
 P_{4,1/4}(y)=y^2-\frac{19}{4}y+4,\qquad
 y_\pm=\frac{19\pm\sqrt{105}}8,
\]
\[
 W(4,1/4)=\operatorname{arcosh}\frac{19}{16},
 \qquad
 \frac{W(4,1/4)}{\log2}\approx0.8702143147.
\]
Here \(\delta=1/4\) means the conventional damping ratio is \(\zeta=1/8\); the critical conventional ratio is \(\zeta_{\rm crit}=1/4\).

The pointwise envelope (P1) and existence threshold (P3) apply to every finite scalar-coordinate count. The exact positive-damping bandwidth formula (P4) is restricted to \(N=d\). These conclusions concern the Hermitian part of the specified local constitutive response with independent relative-velocity dampers. They do not supply an exact bandwidth optimization for \(N>d\), or extend to general off-diagonal internal damping or frequency-dependent viscoelastic kernels.


![Exact minimum-coordinate bandwidth factor at lambda=4 and margin zero. The vanishing threshold applies to every finite coordinate count in the stated damping model.](figures/relative_damping_bandwidth.png)

## 8. Positioning, interpretation, and limits

### 8.1 What the resource separations establish

The central comparison holds the entire endpoint matrix fixed and compares optima over the full allowed classes. Commuting always refers to the merged residues after whitening. A scalar determinant, a selected diagonal ansatz, or an additional resonance in a nonminimal representation is not an adequate comparator.

The anisotropic family has \(4m\) generalized channels. At budget \(4m\), its optimum logarithmic measure rises from \(2b\) in the commuting class to \(5b/2\) in the unrestricted class. At the common target \(5b/2\), the exact required orders are \(5m\) and \(4m\). The isotropic family has \(d=m(h^2-1)\), \(k=mh\): the corresponding required orders are \(m(h^2+h-2)\) and \(mh^2\). For \(h=3\) the saving is 10%; for \(h=4\) it is \(1/9\). These are resource savings for realizations of a matrix response, not percentages of acoustic transmission loss or decibel improvement. Higher-dimensional generalized coordinates must not be described as a three-dimensional local displacement tensor.

The codimension-one family (MO5) provides a useful counterweight. With \(d=2k-1\), even the entire noncommuting class and one additional mode do not attain the trace bound for \(k\ge3\). Noncommutativity is therefore a resource whose benefit depends on the endpoint, threshold, and budget; it is not a universal improvement rule. The budget-region theorem captures these differences without presupposing that a diagonal synthesis is optimal.

### 8.2 Comparison with established work

| Established result | What is used or acknowledged here | Additional question answered here |
| --- | --- | --- |
| Additive and real multiplicative Horn theory [R1,R2] | Exact compatibility of three matrix spectra | Projection through all spectral event orders to the complete finite-budget inertia-bandwidth region, and explicit resource-optimal families |
| Equal-job minimum preemptions [R11] | The k-gcd splitting law underlying the commuting saturation formula is an established scheduling benchmark | Noncommuting responses can beat the full scalar/commuting benchmark at an identical endpoint, with exact lower and upper modal counts |
| Matrix Stieltjes theory and positive network synthesis [R3,R4] | Positive-residue representations and modal rank as a realization resource | Sharp capacity loss and minimum order at an identical endpoint and threshold |
| Matrix-oscillator scattering bounds [R5] | Matrix-valued oscillators and endpoint sum rules are established tools | A finite-dimensional constitutive sign-count objective with an intrinsic modal budget; no claim to subsume electromagnetic heat-transfer bounds |
| Acoustic causal sum rules [R6] | Static mass/stiffness constrain integrated scattering; finite resonators can shape a spectrum | Exact modal requirements for logarithmic negative-inertia measure; no claim that this measure equals extinction or transmission loss |
| Finite-resonator bandgap estimation [R7] | Resonator number already matters for actual host structures | Full-class fixed-endpoint comparison of all commuting responses and all positive-residue matrix responses |
| Damped local-resonance models [R8,R9] | The complex-spring numerator and loss-induced disappearance of negative effective mass are classical | A sharp all-order matrix envelope under a lower damping-ratio constraint, and an exact minimum-order bandwidth optimum |

These comparisons identify a mathematical increment, not an external peer-review decision or a proof of global priority. The literature search includes sources available through 30 November 2026. The separate novelty record also documents nearby 2026 results and distinguishes full-text checks from abstract-only checks. The flagship comparison papers [R5,R6] solve substantially different physical observables. The value of the present work must therefore be assessed on the importance and completeness of its own finite-resource problem, without inheriting prestige from a shared mathematical vocabulary.

### 8.3 Lossless margin and the physical meaning of the objective

For \(\eta\ge0\), the affine response
\[
F_\eta=\frac{F+\eta I}{1+\eta},\qquad
A_\eta=\frac{A+\eta I}{1+\eta}
\]
has the same modal order, scaled positive residues, and high-frequency endpoint \(I\). Thus every lossless theorem applies to the strict threshold \(F < -\eta I\) after replacing \(A\) by \(A_\eta\). This is an elementary consequence, not an independent main contribution.

For a homogeneous local one-dimensional generalized-channel continuum with stiffness \(c^2I\) and \(c>0\), the equation
\(c^2u''+\omega^2F(\omega^2)u=0\) decouples at each regular frequency in an orthogonal eigenbasis. An eigenvalue \(m_j < -\eta\) has exponential rate
\[
\kappa_j=(\omega/c)\sqrt{-m_j}>(\omega/c)\sqrt\eta.
\]
This follows by solving the scalar constant-coefficient differential equation. It interprets the negative-margin count as a count of spatially decaying channels in that local homogeneous model. It does not identify a finite-sample scattering matrix or prove that every microstructure realizes the constitutive law. For a dissipative response, the real-part threshold used in Section 7 is itself the specified objective; it is not substituted for a complete complex-wave attenuation calculation.

### 8.4 Remaining questions

The full noncommuting minimum-order problem is characterized by finite programs, but a closed formula for arbitrary \((A,N,k)\) has not been obtained. The positive-damping bandwidth problem for more than the minimum number of scalar internal coordinates also remains open. The damping extension does not cover arbitrary off-diagonal coupling in the damping matrix, frequency-dependent viscoelastic kernels, or nonlocal constitutive terms. No computational efficiency theorem, specimen design, experimental validation, or universal device-performance limit is claimed.

## 9. Reproducible evidence and the role of computation

The universal statements are established by the analytic arguments in this manuscript, using the explicitly identified classical spectral theorem only in Section 3. Supporting calculations are distributed with source code and exact outputs:

1. `mode_order_exact.py` checks the isotropic rank-one constructions for \(h=2,\ldots,10\) and the displayed \((d,k,N,\lambda)=(8,3,9,8)\) certificate using integers and rational fractions. It verifies residue weights, polynomial coefficients, full multiplicities, spectral-cell inertia, and the noncommutator norm.
2. `noncommuting_gap_certificate.py` checks the general two-by-two identities symbolically, the \(\lambda=4\) anisotropic example exactly, and the wrap fragment count for \(1\le k\le d\le30\).
3. `horn_capacity.py` constructs the recursive Horn inequalities and spectral-event linear programs. `certify_horn_lp.py` obtains candidate primal and dual solutions and checks them in exact rational arithmetic. The completed \((N,d,k)=(6,5,3)\) certificate covers all 131 bounded-height words and gives \(3/2\), agreeing with (MO5). Floating-point optimization supplies candidates; the certificate inequalities, equality of primal and dual values, and enumeration metadata are retained separately.
4. `check_physical_frontier.py` checks the damping square identity and selected exact values, and compares the response formula with direct mechanical elimination on finite numerical samples. Numerical samples test implementation consistency; they do not establish the all-order theorem.

Finite checks are not Lean proofs, and no statement in this manuscript is presented as proof-assistant verified. 

## References

[R1] W. Fulton, *Eigenvalues, invariant factors, highest weights, and Schubert calculus*, Bulletin of the American Mathematical Society **37**(3), 209-249 (2000). DOI: [10.1090/S0273-0979-00-00865-X](https://doi.org/10.1090/S0273-0979-00-00865-X). The Horn recursion, spectral inequalities, and product-spectrum statements are classical inputs. [Author-hosted text](https://math.univ-lyon1.fr/~ressayre/PDFs/fulton.pdf).

[R2] A. Alekseev, E. Meinrenken, and C. Woodward, *Linearization of Poisson actions and singular values of matrix products*, Annales de l'Institut Fourier **51**(6), 1691-1717 (2001). [arXiv:math/0012112](https://arxiv.org/abs/math/0012112). Theorem 4.2 includes the real-matrix form of the multiplicative/additive equivalence.

[R3] G. W. Milton and M. Putinar, *A theory of composites perspective on matrix valued Stieltjes functions*, Expositiones Mathematicae **41**(1), 186-201 (2023). DOI: [10.1016/j.exmath.2022.12.005](https://doi.org/10.1016/j.exmath.2022.12.005). [Author manuscript](https://arxiv.org/abs/2206.02926).

[R4] F. Guevara Vasquez, G. W. Milton, and D. Onofrei, *Complete characterization and synthesis of the response function of elastodynamic networks*, Journal of Elasticity **102**(1), 31-54 (2011). DOI: [10.1007/s10659-010-9260-y](https://doi.org/10.1007/s10659-010-9260-y). [Author text](https://www.math.utah.edu/~fguevara/pubs/Guevara_2011_CCS.pdf).

[R5] L. Zhang, F. Monticone, and O. D. Miller, *All electromagnetic scattering bodies are matrix-valued oscillators*, Nature Communications **14**, 7724 (2023). DOI: [10.1038/s41467-023-43221-2](https://doi.org/10.1038/s41467-023-43221-2). [Author text](https://millergroup.yale.edu/sites/default/files/files/2023_11-Zhang.pdf).

[R6] S. Qu, Z. Yu, E. Dong, M. Yang, and N. X. Fang, *Acoustic Analogy of Quantum Baldin Sum Rule for Optimal Causal Scattering*, Physical Review Letters **136**, 226902 (2026). DOI: [10.1103/dbs8-g68w](https://doi.org/10.1103/dbs8-g68w). [Publisher text](https://journals.aps.org/prl/pdf/10.1103/dbs8-g68w).

[R7] C. Sugino et al., *A General Theory for Bandgap Estimation in Locally Resonant Metastructures*, Journal of Sound and Vibration (2017). DOI: [10.1016/j.jsv.2017.06.004](https://doi.org/10.1016/j.jsv.2017.06.004). [Author manuscript](https://arxiv.org/abs/1612.03130).

[R8] M. J. Frazier and M. I. Hussein, *Generalized Bloch's theorem for viscous metamaterials: dispersion and effective properties based on frequencies and wavenumbers that are simultaneously complex*, Comptes Rendus Physique **17**, 565-577 (2016). DOI: [10.1016/j.crhy.2016.02.009](https://doi.org/10.1016/j.crhy.2016.02.009).

[R9] Y.-F. Wang, Y.-S. Wang, and V. Laude, *Wave propagation in two-dimensional viscoelastic metamaterials*, Physical Review B **92**, 104110 (2015). DOI: [10.1103/PhysRevB.92.104110](https://doi.org/10.1103/PhysRevB.92.104110). [Author text](https://members.femto-st.fr/sites/femto-st.fr.vincent-laude/files/content/wangPRB92_104110_2015.pdf).

[R10] A. Poltoratski, *The Krein spectral shift and rank one perturbations of spectra*, Algebra i Analiz **10**(5), 143-183 (1998); English translation, St. Petersburg Mathematical Journal **10**(5), 833-859 (1999). [arXiv:math/9601206](https://arxiv.org/abs/math/9601206). Rank-one inverse spectral-shift constructions are established background; the finite-resource comparisons above impose additional endpoint and order constraints.

[R11] S. Kumar, T. H. Lai, M. E. Posner, and P. Sinha, *Optimal sleep-wakeup algorithms for barriers of wireless sensors*, Proceedings of the 4th International Conference on Broadband Communications, Networks and Systems (BROADNETS), 327-336 (2007). DOI: [10.1109/BROADNETS.2007.4550452](https://doi.org/10.1109/BROADNETS.2007.4550452). [Author text](https://www.memphis.edu/cs/santosh-kumar/papers/barrier-sleep-wakeup.pdf). Section IV contains the equal-job switching/preemption lower bound, divisibility-component argument, and matching Stint construction.
