# Replication instability of quantum states over time

## Exact positivity lifespans, an entropy critical window, and statistical instability

Prepared by a collaborative multi-model research system. Research manuscript, 27 November 2026. Natural logarithms are used throughout. Written proofs and executable finite certificates are supplied; proof-assistant verification and external peer review are not claimed.

## Abstract

The canonical anticommutator assignment for a quantum process does not commute with independent replication: its global operator is the Hermitian part of an ordered tensor power. We classify exactly when this operator first loses positivity, including singular one-copy boundaries, and give an elementary, quantitative formula for its regularized trace norm. Entanglement-breaking qubit channels with strictly positive inputs and Choi matrices exhibit any prescribed finite first negative copy. These statements concern positivity and signed spectral mass, which we distinguish from signed entropy. For signed temporal mutual information, a separate construction supplies a fixed, strictly Choi-positive channel in dimension eight and a sequence of full-rank inputs converging to the maximally mixed state. Every member of this sequence has eventual negative exponential amplification with the same rate, whereas the limiting commuting process has positive additive information. A uniform discrete Laplace analysis determines the onset at the sum of a logarithm and three-halves of a double logarithm in the inverse perturbation scale, with an explicit critical profile. We establish a matched statistical consequence for an unknown-input binary promise: estimating this information per copy to fixed accuracy requires an exponential number of process uses at the critical copy count. Complete finite-copy entropy laws distinguish finite spectral-profile peaks from the logarithmic-edge mechanism of coherent erasure. The earlier coherent-erasure spectrum, endpoint statements, heterogeneous laws, and perturbation-window results are retained with their proofs.


## Reader guide and local notation

Parts A–D address different quantities. Part A classifies positivity and signed spectral mass for arbitrary normalized ordered operators. Parts B and C prove signed-entropy statements for the explicitly constructed family. Part D compares the latter functional with the distinguishability of the actual supplied quantum states. The statistical lower bound is proved directly for its stated access model.

| Symbol | Meaning and scope |
|---|---|
| $J(\mathcal E)$ | Input-partially-transposed Choi matrix; complete positivity is tested on $J^{\Gamma_A}$. |
| $X=(\rho\otimes I)J$, $H_n=\operatorname{Re}(X^{\otimes n})$ | Ordered process operator and its global replicated Hermitian part. |
| $K=\operatorname{Im}X$ in Part A | Hermitian matrix measuring the imaginary part of $X$. |
| Integer $K\ge3$ from Part B.7 onward | Input-family parameter; it is unrelated to the matrix $K$ in Part A. |
| $I_{K,n}$ | Signed temporal mutual information for the parameter-$K$ physical input at copy count $n$. |
| $J_{K,n}(\theta)$ in Part D | Scalar information per copy, $I_n/n$; it is unrelated to the Choi symbol. |
| $\theta\in\{0,1\}$ in Part D | Unknown input label; matrix phase angles elsewhere have their explicitly local meanings. |
| $m$ in Part D | Total independently supplied inputs, including all repetitions; $n$ specifies the functional being estimated. |

The original coherent-erasure results are proved in Appendix E, and the full-rank one-sector realization and finite perturbation window are proved in Appendix F. Their local equation numbers are retained to preserve the correspondence with the stated results. The qubit positivity example and the dimension-eight entropy example have different hypotheses, as specified in Section 2.

## 1. Problem, conventions, and main distinction

A density matrix and a completely positive trace-preserving map specify an ordinary physical experiment. The particular representation studied here is a Hermitian operator over its input and output, obtained by symmetrizing an ordered product. It need not itself be a positive density matrix. Its failure of positivity does not mean the channel ceases to be physical.

For a channel $\mathcal E:M_d\to M_m$ we use the input-partially-transposed Choi convention

\[
J(\mathcal E)=\sum_{i,j}|i\rangle\langle j|\otimes\mathcal E(|j\rangle\langle i|),
\qquad P=\rho\otimes I_m,\qquad X=PJ(\mathcal E).
\]

Thus $J$ is Hermitian with output partial trace $I_d$, and complete positivity means $J^{\Gamma_A}\ge0$, not necessarily $J\ge0$. Put

\[
H=\operatorname{Re}X=\tfrac12(X+X^*),\quad K=\operatorname{Im}X=\tfrac1{2i}(X-X^*),
\quad H_n=\operatorname{Re}(X^{\otimes n}).
\]

A fixed permutation groups the physical inputs and outputs in this last definition. Its two marginals are $\rho^{\otimes n}$ and $\mathcal E(\rho)^{\otimes n}$. For a Hermitian matrix $R$ let

\[
S_\pm(R)=-\operatorname{Tr}R\log|R|,\qquad 0\log0=0,
\qquad I_n=n\{S(\rho)+S(\mathcal E(\rho))\}-S_\pm(H_n).
\]

These are the temporal assignment and signed entropy in [S1,S2]. The critical distinction is

\[
H_2=H\otimes H-K\otimes K,
\]

which generally differs from $H\otimes H$. Signed entropy is additive on tensor products of Hermitian trace-one operators; the failure of extensivity below arises because the globally assigned operator is a different product. Appendix E proves the marginal and product identities directly.

Two questions must be separated. **Positivity stability** asks whether $H_n$ can remain a positive spatial state as $n$ increases. **Entropy stability** asks how its signed entropy, with its positive and negative contributions, behaves. A growing trace norm establishes neither a sign nor a leading asymptotic for signed entropy. Our general theorems answer the first question and a precise signed-mass question. Our entropy and statistical theorems use a distinct, explicitly constructed physical family.

## 2. Main conclusions and their scope

### 2.1 Universal replication laws

For every finite square matrix $X$ with $\operatorname{Tr}X=1$, Part A gives a complete first-negative-copy classification. When $H\ge0$ and $K$ annihilates its kernel, define on the support of $H$

\[
\theta=\arctan\|H^{-1/2}KH^{-1/2}\|_{\rm op}.
\]

For $K\ne0$, the first negative copy is exactly $\lfloor\pi/(2\theta)\rfloor+1$. If $K$ fails to annihilate the kernel, it is two; if $H$ is not positive semidefinite, it is one. All copies are positive semidefinite if and only if $X$ is positive semidefinite Hermitian. An explicit finite-constant norm comparison also proves

\[
\lim_{n\to\infty}\frac1n\log\|H_n\|_1=\log\|X\|_1,
\qquad \|X\|_1\ge\sqrt{1+\|K\|_1^2}.
\]

The lower bound is sharp and converts physical noncommutation into a quantitative signed-mass rate. It is uniform on a fixed trace-norm neighborhood whenever the imaginary part and norm have positive margins. Classical matrix phase congruences underlie the lifespan calculation [R1]; we claim their physical application and precise normalized boundary analysis, not a new matrix-phase formalism.

The strict-interior qubit example is especially explicit. For

\[
\rho_r=(I+r\sigma_x)/2,\quad
\mathcal E_a(Y)=\operatorname{Tr}(Y)I/2+a\operatorname{Tr}(\sigma_zY)\sigma_z/2,
\]

with $0<|a|,|r|<1$ and $a^2+r^2<1$, the one-copy operator is positive definite and the channel is entanglement-breaking with a positive-definite standard Choi matrix. Nevertheless it becomes negative at an explicitly known finite copy number. Any integer at least two occurs in the same qubit dimension. For $a=r=1/2$, the first negative copy is five, certified by rational polynomial signs. This shows that no uniform finite-copy stopping rule certifies positivity at all copies, even within this restricted physical class.

### 2.2 Entropy criticality in a different, fixed channel

Part B gives an exact entropy law for an orthogonal sum of finitely many rank-one sectors of real trace. If their traces and singular values are $b_i$ and $\sigma_i$, the whole nonlinear copy dependence is governed by

\[
g_j=\sum_i b_i(b_i/\sigma_i)^{2j},\qquad c_j=\frac1{j(2j+1)}.
\]

Finite peaks, unattained edges, and bounded profiles give different entropy regimes. The physical construction realizes both positive and negative rank-one sectors with a strictly positive standard Choi matrix and full-rank inputs. It includes a new finite-peak law with an exact finite-copy negative certificate.

A fixed dimension-eight channel then supports inputs $\rho_K\to\rho_0=I/8$, indexed by integers $K\ge3$, whose profile is

\[
g_{K,j}=1+\frac1{64}\left(2^{-j/K}-2^{-2j/K}\right),
\quad \max_jg_{K,j}=G=\frac{257}{256},
\quad \lambda=\log G.
\]

The maximum occurs at $j=K$. For every fixed finite $K$, $I_{K,n}$ has a negative exponential tail of rate $\lambda$. At the limiting input, $X_0=J/8$ is Hermitian, and $I_{0,n}=nI_0$ with $0.064< I_0<0.065$. The limiting $X_0$ has a negative eigenvalue: this is a commuting additive limit, not a positive classical spatial state. It must not be conflated with the positive one-copy qubit construction above.

Put $C=\sqrt{257\pi}/(4\log2)$. Part C proves uniformly in the critical window that, if

\[
n\lambda-\log K-\tfrac32\log\log K\longrightarrow s,
\]

then

\[
\frac{I_{K,n}}n\longrightarrow I_0-C\lambda^{3/2}e^s.
\]

The first negative copy obeys

\[
N_K=\frac{\log K+\tfrac32\log\log K+
\log[I_0/(C\lambda^{3/2})]}{\lambda}+O(1).
\]

The bounded remainder includes unavoidable integer rounding. In terms of $\delta_K=\|\rho_K-I/8\|_1$, the leading numerator is $2\log(1/\delta_K)+\tfrac32\log\log(1/\delta_K)$. This is a joint-limit theorem; it does not substitute a fixed-$K$ asymptotic into a changing-parameter regime.

### 2.3 Statistical meaning

Part D fixes this same channel and specifies a binary promise on an unknown input. A protocol receives independent realizations of either $\rho_0$ or $\rho_K$ and must estimate $I_n/n$ to fixed accuracy with probability at least $2/3$ under both alternatives. The process-use count is the total number of independent inputs consumed, including any repeated batches. At an appropriate critical copy count, the two target values have a fixed gap, while the one-use physical distributions differ only on the order of $K^{-1/2}$. A direct two-point argument yields a lower bound for every quantum protocol; a simple measurement of the fixed channel's output attains the same order. The cost is

\[
\Theta(K)=\Theta\!\left(\frac{e^{\lambda n}}{n^{3/2}}\right).
\]

The asymptotic concerns the unknown-input promise and this entropy functional. It is independent of any quasiprobability sampling prescription. When the input is supplied by its exact classical description, the estimation lower bound does not apply. It also says nothing about the cost of estimating an arbitrarily selected linear observable.

The same construction violates a natural operational continuity property for an intensive information quantity: physical $n$-copy experiments converge in distinguishability while their information per copy remains separated. This conclusion uses the entropy critical window, not the general signed-mass theorem alone.

## 3. Position relative to prior work

The original coherent-erasure channel, one-copy counterexamples, and minimal-dimensional violations are prior results [S4,S6]. The earlier complete-copy coherent-erasure analysis is retained in Appendix E, with its rank-one law, exact spectrum, endpoints, strict composition defects, heterogeneous product formula, dimension-growth statement and certified truncation bound. Appendix F retains the full-rank one-sector realization and finite ambient perturbation window. The present additions generalize the tensor question and establish a different entropy regime, its singular limit, and its statistical consequence.

Virtual quantum broadcasting [S5] characterizes the canonical map and its physical approximation. The no-practical-broadcasting results [R2,R3] concern universal unknown-input broadcasting maps and their decomposition overhead as the number of receivers grows. Our universal norm theorem instead fixes one ordered operator and replicates independent physical processes. Its signed-state decomposition interpretation minimizes over arbitrary spatial density matrices; it is not the same optimization as a uniform channel decomposition. Part D supplies a separate, fully stated unknown-input entropy-estimation problem, so its lower bound does not rely on equating those tasks.

The causal-compatibility work [R4,R5] asks when a positive bipartite state admits a temporal explanation. In particular, the Lyapunov integral, PPT compatibility result, and separable entanglement-breaking realization used in Part A are established in [R4]. We apply the replication laws to classify which of those already known compatible realizations retain spatial positivity at every copy. This is a question about a fixed realization under replication, not a new solution of the single-realization compatibility problem. The recent exact-test and complexity results [R6,R7] study a different set: the convex cone generated by temporal state–channel operators. At trace one, membership in that cone permits convex mixtures of temporal realizations and need not imply one single state–channel realization. Their membership and hierarchy results therefore do not identify the single-realization compatibility problem with the convexified one, and neither is the fixed-process replication question studied here.

Matrix phase congruences and Kronecker phase addition are prior matrix analysis [R1]. The recent virtual-representation framework [R8] compresses finite-$n$ Schatten norms of linear combinations of matrix tensor powers, a class which includes $H_n$. We distinguish its finite-$n$ computational question from the single-letter trace-norm rate proved here, and retain an explicit comparison of the accessible theorem statements and stated asymptotic limits. Bounded literature inspection supports the differences just described, not a claim of exhaustive priority certification.

The scientific boundary is precise. We do not prove that every noncommuting process has eventually negative temporal mutual information. We do not prove an ambient, fixed-radius, all-copy entropy-sign theorem around the earlier negative rank-one family. The all-copy ambient result in Part A concerns signed mass; the entropy robustness in Appendix F concerns a growing finite window; the new entropy critical window concerns the specified fixed-channel sequence. These are complementary results with different quantifiers.


## Part A. General replication theorems

### A.1. Complete positivity lifespan, including singular boundaries

#### Theorem A1 (first negative tensor power)

Define N(X) to be the least integer n>=1 such that H_n is not positive semidefinite, with N(X)=infinity if there is none.

1. If H is not positive semidefinite, N(X)=1.
2. Suppose H>=0. If K does not annihilate ker H, N(X)=2.
3. Suppose H>=0 and K ker H=0. Restrict to S=supp H and define

\[
T=(H|_S)^{-1/2}(K|_S)(H|_S)^{-1/2},\quad
\vartheta=\arctan\|T\|_{\rm op}\in[0,\pi/2).
\]

If K=0, N(X)=infinity. Otherwise

\[
N(X)=\left\lfloor\frac{\pi}{2\vartheta}\right\rfloor+1,
\qquad H_n\ge0\iff n\vartheta\le\pi/2.
\tag{A1}
\]

In particular, H_n>=0 for every n if and only if X itself is Hermitian positive semidefinite.

**Proof.** The first case is the definition. For the second case, suppose for contradiction that H_2=H tensor H-K tensor K>=0. Choose u in ker H with Ku!=0. We have

\[
\langle u\otimes u,H_2(u\otimes u)\rangle
=-\langle u,Ku\rangle^2\le0.
\]

Positivity forces equality. A positive semidefinite matrix annihilates any vector on which its quadratic form vanishes. Thus

\[
0=H_2(u\otimes u)=-Ku\otimes Ku,
\]

a contradiction. Hence H_2 is not positive semidefinite. Since its trace is one it has both positive and negative eigenvalues.

In the third case, Hermiticity of K gives the orthogonal decomposition X=X|_S direct-sum 0, so it suffices to work on S. There

\[
X=H^{1/2}(I+iT)H^{1/2}.
\tag{A2}
\]

Let the eigenvalues of T, with multiplicity, be t_1,...,t_r, and put theta_j=arctan(t_j). Tensoring (A2), diagonalizing T, and taking the real part show that H_n is congruent, by an invertible matrix, to a diagonal matrix whose entries are

\[
\left[\prod_{\ell=1}^n\sqrt{1+t_{j_\ell}^2}\right]
\cos\left(\sum_{\ell=1}^n\theta_{j_\ell}\right).
\tag{A3}
\]

If n vartheta<=pi/2, all these entries are nonnegative. If vartheta>0, let n_0=floor(pi/(2 vartheta))+1. An extremal eigenvalue has absolute phase vartheta. Its repeated tensor vector has phase of absolute value n_0 vartheta in (pi/2, pi/2+vartheta], a subset of (pi/2,pi). Its diagonal entry in (A3) is strictly negative. Therefore H_{n_0} is not positive semidefinite. All H_n with n>=n_0 fail positivity, because their partial trace is H_{n_0}. This proves (A1). When K=0, H_n=H tensor-power n is positive semidefinite for every n. Conversely each remaining case has a finite first negative power. QED.

The real trace-one condition is needed for monotonic persistence by partial trace and for the classification of all later n.

#### Theorem A2 (complete inertia when the support is invariant)

Under case 3 of A1, let d be the size of X and r=rank H. The numbers of positive, negative, and zero eigenvalues of H_n are exactly the counts of the signs in (A3), with d^n-r^n additional zeros. In multinomial form, for epsilon in {+,-,0}, the count in the supported part is

\[
\sum_{k_1+\cdots+k_r=n}
\frac{n!}{k_1!\cdots k_r!}
\mathbf 1\left\{\operatorname{sgn}
\cos\left(\sum_j k_j\theta_j\right)=\epsilon\right\}.
\tag{A4}
\]

**Proof.** All radial factors in (A3) are strictly positive. Sylvester's law of inertia preserves the number of each sign under the invertible congruence. The tensor of the zero summand supplies the remaining kernel. QED.

This determines signs and multiplicities, not the eigenvalue magnitudes. It must not be called a full spectral formula for general X.

#### Heterogeneous product extension

Suppose X_1,...,X_N have real trace one and positive-definite real parts. Let theta_j^- and theta_j^+ be the smallest and largest phase of H_j^{-1/2}K_jH_j^{-1/2}. Then

\[
\operatorname{Re}(X_1\otimes\cdots\otimes X_N)\ge0
\iff \sum_j\theta_j^-\ge-\pi/2
\text{ and }\sum_j\theta_j^+\le\pi/2.
\tag{A5}
\]

**Proof.** Sufficiency follows from the diagonal congruence. Since tr K_j=0 and H_j>0, the smallest and largest phase satisfy theta_j^-<=0<=theta_j^+. For necessity, consider just the phase sums formed by replacing smallest phases by largest phases one at a time. This finite sequence starts at a nonpositive number and ends at sum theta_j^+. Each increment is in [0,pi). If the endpoint exceeds pi/2, the first sum above pi/2 lies strictly below 3pi/2; its cosine is negative. The lower endpoint is treated with signs reversed. QED.

The phase-congruence and Kronecker-phase mechanism are established matrix analysis; see Section 3 and [R1]. The additional trace-one persistence argument yields the simple exact lifetime formula and treats the singular boundary.


### A.2. Universal signed-mass rate and fixed-neighborhood robustness

#### Theorem A3 (regularized trace norm)

For every finite matrix X with tr X=1,

\[
\lim_{n\to\infty}\frac1n\log\|H_n\|_1=\log\|X\|_1.
\tag{A6}
\]

If K=0, the finite-n equality is ||H_n||_1=||X||_1^n. If K!=0, choose the Hermitian contraction A=sign K, with sign 0=0, and set

\[
M=\|X\|_1,\quad b=\operatorname{tr}(AK)=\|K\|_1>0,
\quad a=\operatorname{tr}(AH)\in\mathbb R.
\]

Then for every n>=1,

\[
\frac{b}{b+|a|+1}M^{n-1}
\le\|H_n\|_1\le M^n.
\tag{A7}
\]

**Proof.** The upper bound follows from the triangle inequality and multiplicativity of trace norm. Put C_m=Im(X tensor-power m). The tensor expansion and partial trace identities give

\[
\operatorname{tr}_{\rm last} H_n=H_{n-1},
\qquad
\operatorname{tr}_{\rm last}[(I\otimes A)H_n]
=aH_{n-1}-bC_{n-1}.
\tag{A8}
\]

For any matrix Y and Hermitian contraction A, the weighted partial trace has trace norm at most ||Y||_1. Indeed the adjoint sends a test matrix D to D tensor A, whose operator norm is at most ||D||_op, and use trace/operator norm duality. This also proves ordinary partial-trace contractivity in the use here. Thus

\[
\|H_{n-1}\|_1\le\|H_n\|_1,
\qquad
\|C_{n-1}\|_1\le\frac{|a|+1}{b}\|H_n\|_1.
\]

Since X tensor-power(n-1)=H_{n-1}+i C_{n-1}, the triangle inequality gives (A7). Taking logarithms and dividing by n proves (A6). If K=0, tensor powers are Hermitian and ordinary trace-norm multiplicativity gives the stated equality. QED.

The quantity M is at least one, with equality exactly when X is positive semidefinite. For completeness, write X=U|X| using a unitary extension of the polar factor. Equality tr X=||X||_1=1 in the trace-norm duality implies U acts as identity on supp |X|, so X=|X|. Consequently every X that is not positive semidefinite has M>1.

Since tr H_n=1, its total negative spectral mass is

\[
\mathcal N(H_n)=\frac{\|H_n\|_1-1}{2}.
\tag{A9}
\]

For every X that is not positive semidefinite, (A6) also gives

\[
\lim_{n\to\infty}\frac1n\log\mathcal N(H_n)=\log M>0.
\tag{A10}
\]

#### Theorem A4 (an ambient neighborhood, with all-copy signed-mass control)

Fix X_0 of trace one with Im X_0!=0. Put A=sign(Im X_0), b_0=tr(A Im X_0)>0, and M_0=||X_0||_1>1. There exist a neighborhood U of X_0 in the trace-one affine space, constants c>0 and m>1, such that for all X in U and all n>=1,

\[
\|\operatorname{Re}(X^{\otimes n})\|_1\ge c m^{n-1},
\qquad
\mathcal N(\operatorname{Re}(X^{\otimes n}))
\ge\frac{c m^{n-1}-1}{2}.
\tag{A11}
\]

**Proof.** Use the same fixed A for the entire neighborhood. Continuity allows tr(A Im X)>=b_0/2, ||X||_1>=m=(M_0+1)/2>1, and |tr(A Re X)|<=B for a finite B. The proof of (A7) applies with this A. Since b/(b+B+1) is increasing in b>0, one may take c=(b_0/2)/(b_0/2+B+1). QED.

For physical pairs, the map (rho,E) to (rho tensor I)J(E) is continuous, so the preimage of U gives a physical neighborhood. If the reference state and standard Choi matrix are positive definite, the neighborhood may also preserve these physical interior conditions. This controls all copy numbers at a fixed perturbation, unlike the prior finite entropy window. The controlled functional is signed mass, not signed entropy.

#### Polar-duality proof and sharper finite-n bound

For a unitary polar extension X=U|X|, let z=tr(|X|U^{*2}). Duality with U^{* tensor n} gives

\[
\|H_n\|_1\ge\tfrac12|M^n+z^n|.
\tag{A12}
\]

If |z|< M, this yields (M^n-|z|^n)/2. If |z|=M, the support of |X| lies in an eigenspace of U^{*2} with eigenvalue exp(i phi). This eigenspace is U-invariant, and U on it is exp(-i phi/2) times a Hermitian involution. Because tr(U|X|)=1 is nonzero real, exp(-i phi/2) must be real; hence phi=0 modulo 2pi and z=M. In that case (A12) reaches the upper bound M^n for all n. This is an alternative proof of (A6) with no exceptional matrices left over. The elementary reconstruction proof (A8) is preferable for uniform perturbation bounds.


### A.3. Physical interpretation and a full-rank, entanglement-breaking qubit example

For a full-rank input rho, X=(rho tensor I)J is positive semidefinite if and only if

\[
[\rho\otimes I,J]=0\quad\text{and}\quad J\ge0.
\tag{A13}
\]

Indeed Hermiticity of X is precisely the commutation relation. Commuting with the positive-definite rho tensor I then makes positivity of the product equivalent to positivity of J. Thus a PPT Choi matrix alone is insufficient for positivity under independent global replication: the input must also commute with J.

If a channel has positive global canonical products for every full-rank input and every n, its J commutes with every rho tensor I. The commutant is I tensor M_output, so J=I tensor tau and the trace-preserving condition gives tr tau=1. Positivity gives tau>=0. These are precisely replacement channels E(Y)=tr(Y)tau. Conversely replacement channels plainly satisfy the condition. This is a universal-input classification, not a statement that every input of a non-replacement channel activates.

#### Explicit family

Let Pauli matrices be denoted by sigma_x, sigma_y, sigma_z, and choose 0<|a|<1, 0<|r|<1. Define

\[
\mathcal E_a(Y)=\tfrac12\operatorname{tr}(Y)I
+\tfrac a2\operatorname{tr}(\sigma_zY)\sigma_z,
\qquad \rho_r=\tfrac12(I+r\sigma_x).
\tag{A14}
\]

The channel measures the z basis and prepares (I+a sigma_z)/2 or (I-a sigma_z)/2. It is therefore entanglement-breaking. Its standard Choi matrix, equal to its input partial transpose, is

\[
J_a=\tfrac12(I\otimes I+a\sigma_z\otimes\sigma_z)>0.
\]

The input is also full rank. The one-copy canonical state and imaginary part are

\[
H=\tfrac14(I+r\sigma_x\otimes I+a\sigma_z\otimes\sigma_z),
\quad
K=-\tfrac{ar}{4}\sigma_y\otimes\sigma_z.
\tag{A15}
\]

The eigenvalues of H are (1 plus-or-minus sqrt(r^2+a^2))/4, each with multiplicity two. In particular, H>0 throughout r^2+a^2<1. Nevertheless K!=0, so the process eventually develops negative global canonical eigenvalues.

In the output z basis, X is the direct sum of two unitarily equivalent two-by-two blocks

\[
B_\pm=\tfrac14(I+r\sigma_x)(I\pm a\sigma_z).
\]

The determinant of either block is (1-r^2)(1-a^2)/16>0. Using the two-by-two identity ||B||_1^2=tr(BB^*)+2|det B| gives

\[
\|B_\pm\|_1=\tfrac12\sqrt{1+a^2r^2},
\qquad \|X\|_1=\sqrt{1+a^2r^2}.
\tag{A16}
\]

For r^2+a^2<1, the generalized phase matrix on either block has eigenvalues

\[
\pm\kappa,\quad \kappa=\frac{|ar|}{\sqrt{1-r^2-a^2}},
\qquad \vartheta=\arctan\kappa.
\tag{A17}
\]

To check this directly, use H_block=(I+r sigma_x plus-or-minus a sigma_z)/4 and K_block=minus-or-plus ar sigma_y/4. The trace of H_block^{-1}K_block is zero, while det K_block/det H_block= -a^2r^2/(1-r^2-a^2). Therefore the two real generalized eigenvalues are exactly plus-or-minus kappa.

The first negative copy number and asymptotic signed-mass exponent are consequently

\[
N(a,r)=\left\lfloor\frac\pi{2\arctan(|ar|/\sqrt{1-r^2-a^2})}\right\rfloor+1,
\qquad
\lim_n\frac1n\log\|H_n\|_1=\tfrac12\log(1+a^2r^2).
\tag{A18}
\]

The exact negative eigenvalue count is

\[
2^n\sum_{k=0}^n {n\choose k}
\mathbf1\{\cos((n-2k)\vartheta)<0\},
\tag{A19}
\]

with the same formula for positive and zero counts after replacing the sign test. This is an inertia formula; it is not the negative-mass magnitude.

At a=r=1/2, kappa^2=1/8. One has theta< pi/8 and
Re(1+i kappa)^5=1-10/8+5/64=-11/64<0. Hence N=5 exactly: H_1,...,H_4 are strictly positive and H_5 has a negative eigenvalue. Both state and standard Choi matrix remain positive definite, and the channel is entanglement-breaking.

For any fixed 0<|a|<1, as r tends to zero,

\[
N(a,r)\sim\frac{\pi\sqrt{1-a^2}}{2|ar|},
\qquad \log\|X\|_1=\tfrac12a^2r^2+O(r^4).
\tag{A20}
\]

Thus the onset copy scale and the exponential signed-mass rate have different small-coherence scalings. Adding any fixed amount of replacement noise short of complete replacement merely rescales a; it does not eliminate eventual activation when ar!=0. These claims concern the global canonical assignment. Local temporal constructions tensor differently and are not substituted for it.


### A.4. Exact state-specific quasiprobability normalization

For a Hermitian trace-one operator R, define

\[
\gamma(R)=\inf\left\{\sum_j|w_j|:
R=\sum_jw_j\sigma_j,\quad w_j\in\mathbb R,\quad
\sigma_j\ge0,\ \operatorname{tr}\sigma_j=1\right\}.
\tag{A21}
\]

Then gamma(R)=||R||_1. The triangle inequality gives the lower bound; the positive and negative spectral parts, normalized to states, attain it. The minimum total negative coefficient is (||R||_1-1)/2.

Applying (A6), the optimal signed-state normalization for H_n has exact regularized logarithmic rate log||X||_1. In the unrestricted signed-state representation model, this supplies a state-specific asymptotic cost, including the physical example (A14). Sampling a decomposition with probabilities proportional to |w_j| produces the familiar bounded unbiased estimator of magnitude at most gamma(R) for a bounded observable. This explains the usual gamma(R)^2 variance/normalization factor for that sampling scheme.

This is **not** a lower bound on all algorithms for estimating any chosen observable, and it is not the cost of simulating the entire broadcasting channel on unknown states. Nor is it a characterization of a decomposition constrained to local states, stabilizer states, or physically specified accessible channels. Such restrictions would define different optimization problems.


### A.5. Sharp commutator lower bound for the asymptotic rate

For every trace-one matrix X=H+iK,

\[
\|X\|_1\ge\sqrt{1+\|K\|_1^2}.
\tag{A22}
\]

**Proof.** Extend sign K arbitrarily on ker K to a Hermitian unitary A, so A^2=I and tr(AK)=||K||_1=:b. For every real t, U_t=cos(t)I-i sin(t)A is unitary. Trace-norm duality gives

\[
\|X\|_1\ge\operatorname{Re}\operatorname{tr}(U_tX)
=\cos t+b\sin t.
\]

The maximum over t is sqrt(1+b^2). This also handles K=0. QED.

For a physical process P=rho tensor I and X=PJ, one has K=[P,J]/(2i). Consequently

\[
\lim_{n\to\infty}\frac1n\log\|H_n\|_1
\ge\frac12\log\left(1+\frac{\|[P,J]\|_1^2}{4}\right).
\tag{A23}
\]

The bound is sharp as a function of the commutator trace norm. In the entanglement-breaking qubit family (A14), ||K||_1=|ar| and ||X||_1=sqrt(1+a^2r^2), attaining (A22) exactly throughout the stated parameter range. This makes noncommutation a quantitative cause of a strictly positive regularized signed-state cost, even when the one-copy canonical state is strictly positive and the channel is entanglement-breaking.


### A.6. Arbitrarily delayed activation in fixed qubit dimension

In (A14), choose r=a=s with 0< s<1/sqrt(2). Then (A17) implies

\[
\sin\vartheta=\frac{s^2}{1-s^2}.
\tag{A24}
\]

For every integer N>=2, take

\[
\vartheta_N=\frac\pi{2N-1},\qquad
s_N^2=\frac{\sin\vartheta_N}{1+\sin\vartheta_N}.
\tag{A25}
\]

Since 0< theta_N< pi/2, the state and Choi matrix are strictly positive and the one-copy canonical state is strictly positive. Moreover pi/(2 theta_N)=N-1/2, so (A1) gives first negative copy exactly N. All powers below N are strictly positive because n theta_N< pi/2. Thus positivity tests at any prescribed finite list of copy numbers cannot certify all-copy positivity, already for qubit input and output and entanglement-breaking channels.

The corresponding rate obeys

\[
\log\|X_N\|_1=\tfrac12\log(1+s_N^4)
\sim\frac{\pi^2}{8N^2}\qquad(N\to\infty).
\tag{A26}
\]

This follows from sin theta_N~theta_N and s_N^2~theta_N~pi/(2N). The statement is a failure of a uniform finite-copy stopping rule, not a failure of the explicit single-matrix commutation/positivity criterion (A13).


### A.7. An explicit fixed ambient neighborhood

Take X_0 from (A14) with a=r=1/2, and let X be any matrix of trace one satisfying ||X-X_0||_1<=1/100. This includes a fixed physical neighborhood after pulling back along the input/channel map. Write H=Re X, K=Im X, and set A=-sigma_y tensor sigma_z. Since A is Hermitian unitary and has operator norm one,

\[
\operatorname{tr}(A\operatorname{Im}X_0)=\tfrac14,
\quad\operatorname{tr}(A\operatorname{Re}X_0)=0,
\quad b:=\operatorname{tr}(AK)\ge\tfrac6{25},
\quad |a|:=|\operatorname{tr}(AH)|\le\tfrac1{100}.
\]

Here real and imaginary parts are contractions in trace norm, by the triangle inequality. The same inequality gives M=||X||_1>=sqrt(17)/4-1/100>1. The proof of (A7), with this fixed A, therefore yields the uniform bound

\[
\|\operatorname{Re}(X^{\otimes n})\|_1
\ge\frac{24}{125}
\left(\frac{\sqrt{17}}4-\frac1{100}\right)^{n-1}
\qquad(n\ge1).
\tag{A27}
\]

The coefficient is obtained from b/(b+|a|+1)>= (6/25)/(6/25+1/100+1)=24/125. Also

\[
\lambda_{\min}(H)\ge\frac{1-1/\sqrt2}{4}-\frac1{100}>0.
\tag{A28}
\]

Thus this entire ambient trace-one ball has a positive one-copy Hermitian part and exponential negative-mass amplification with a common rate lower bound. Equation (A27) controls signed mass for all n at fixed perturbation radius. It does not control the sign or leading order of signed entropy. Physical input/channel neighborhoods may be further restricted to preserve strict state and standard-Choi positivity without changing (A27).


### A.8. Replication of known temporally compatible states

The existence theorem in this subsection is prior work: Minjeong Song and Arthur J. Parzygnat, *Bipartite quantum states admitting a causal explanation*, AVS Quantum Science **7**, 045002 (2025), DOI [10.1116/5.0303300](https://doi.org/10.1116/5.0303300), author full text [arXiv:2507.14278v3](https://arxiv.org/html/2507.14278v3). Their Theorem III.1 proves that every separable state is temporally compatible; their Section III.2 gives a measure-and-prepare interpretation. The integral below is already their Proposition III.4, equation (23), after a change of integration variable; it reconstructs the compatible channel when the input marginal is faithful. The new application here is the classification and rate of its global independent replication.

Let R>=0 be a separable density matrix on A tensor B with faithful marginal rho=tr_B R>0, and put P=rho tensor I. The unique Hermitian solution of (PJ+JP)/2=R is

\[
J=2\int_0^\infty
(e^{-t\rho}\otimes I)R(e^{-t\rho}\otimes I)\,dt.
\tag{A29}
\]

**Proof and channel interpretation.** Faithfulness of rho ensures convergence. Differentiating the integrand and integrating gives (PJ+JP)/2=R. In an eigenbasis rho=diag(p_i), its operator blocks satisfy J_{ij}=2R_{ij}/(p_i+p_j), proving uniqueness. Each integrand is separable because a local filter preserves separability; integration preserves the closed separable cone. Furthermore

\[
\operatorname{tr}_B J
=2\int_0^\infty e^{-t\rho}\rho e^{-t\rho}\,dt=I.
\]

Its input partial transpose is likewise separable and positive, so it is the standard Choi matrix of a completely positive trace-preserving entanglement-breaking channel. With the input-transposed convention of this project, J is that channel's J matrix and X=PJ has Re X=R. QED.

The block formula also gives

\[
[P,J]=0\iff[P,R]=0.
\tag{A30}
\]

Because J is positive, the following three conditions are equivalent:

1. Every global replicated canonical state Re[(PJ) tensor-power n] is positive semidefinite.
2. Its regularized signed-state cost is zero: lim n^{-1} log||Re[(PJ) tensor-power n]||_1=0.
3. [rho tensor I,R]=0.

For any such R with [rho tensor I,R]!=0, the compatible process therefore has a finite first negative copy and a strictly positive exact signed-mass rate log||PJ||_1. If R>0, its precise first negative copy is given directly by (A1) with H=R and K=[P,J]/(2i). This converts the existing causal-compatibility construction into a classification of which of its realizations remain spatially positive under global replication. It does not say that the given physical channel becomes unphysical: complete positivity is unchanged, while the canonical state assignment changes sign.

If rho is nondegenerate, the zero-rate condition has the explicit form

\[
R=\sum_i p_i |i\rangle\langle i|\otimes\tau_i,
\quad \rho=\sum_i p_i |i\rangle\langle i|,
\tag{A31}
\]

where each tau_i is a density matrix. Thus the stable states are exactly those classical on A in rho's eigenbasis. With degenerate rho, (A30) permits arbitrary correlations within equal-eigenvalue blocks; no unconditional identification with zero quantum discord is made.

The interpretation is specifically the canonical state over time and its tomographically complete light-touch-observable correlations. A negative quadratic form of H_n must not be described as a negative probability of an ordinary physical sequential measurement. Also, while R>0 makes the integral J strictly positive, input partial transpose need not preserve strict positivity; strict positivity of the standard Choi matrix is guaranteed separately in the explicit qubit family, not for every separable R in (A29).

#### Extension from separable to PPT states

The same replication conclusion holds for every positive-partial-transpose (PPT) density matrix R with faithful input marginal. Indeed the integral (A29) always gives J>=0, and

\[
J^{T_A}=2\int_0^\infty
(e^{-t\rho^T}\otimes I)R^{T_A}
(e^{-t\rho^T}\otimes I)\,dt\ge0.
\tag{A32}
\]

Hence the compatible map is CPTP, and (A30) again characterizes zero rate and all-copy positivity. Entanglement breaking is no longer asserted. Existence of such a temporal realization for every PPT state is already Song--Parzygnat's Corollary III.12; the replication conclusion is the application of the new tensor results. More generally, every positive R with faithful marginal that is temporally compatible has its unique J given by (A29), and therefore obeys the same replication criterion, whether or not R is PPT.

## Part B. Multiple signed sectors and entropy profiles

### B.1. Exact law for an arbitrary finite rank-one block sum

For Hermitian `H`, use the signed entropy `S±(H)=-Tr(H log|H|)`, continuously extended at zero. Let

\[
 X\simeq\bigoplus_{i=1}^{m}B_i\oplus0,
 \qquad b_i=\operatorname{Tr}B_i\in\mathbb R,
 \qquad \sigma_i=\|B_i\|_1>0,
 \qquad \sum_i b_i=1,
\]

where each nonzero `B_i` has rank one and the direct sum is orthogonal. Scalar blocks, of either sign, are allowed. Set

\[
 q_i=(b_i/\sigma_i)^2\in[0,1],\quad
 g_j=\sum_i b_iq_i^j,\quad
 c_j=\frac1{j(2j+1)},\quad j\ge1.
\]

Then for every integer `n≥0`, with `H_0=[1]`,

\[
 \boxed{
 S_\pm(\operatorname{Herm}(X^{\otimes n}))
 =\log2-1-n\sum_i b_i\log\sigma_i
       +\frac12\sum_{j\ge1}c_jg_j^n .}
 \tag{1}
\]

The series is absolutely convergent for each fixed `n`. Moreover,

\[
 \boxed{\|\operatorname{Herm}(X^{\otimes n})\|_1
               =\left(\sum_i\sigma_i\right)^n.}
 \tag{2}
\]

For a physical process with `X=(ρ⊗I)J`, let `h=S(ρ)+S(E(ρ))`. Its global temporal information is therefore

\[
 \boxed{I_n=1-\log2+n\left[h+\sum_i b_i\log\sigma_i\right]
                    -\frac12\sum_{j\ge1}c_jg_j^n.}
 \tag{3}
\]

#### Proof

An ordered tensor word `w=(i_1,…,i_n)` remains rank one. Write `t_w=∏b_{i_r}` and `s_w=∏σ_{i_r}`. Its Hermitian part has nonzero eigenvalues among `(t_w+s_w)/2` and `(t_w-s_w)/2`. Its signed entropy is

\[
 t_w(\log2-1)-t_w\log s_w
        +\frac12\sum_{j\ge1}c_jt_w(t_w/s_w)^{2j}.
\]

This follows from the uniformly absolutely convergent scalar identity

\[
 (1+x)\log(1+x)-(1-x)\log(1-x)
       =2x-\sum_{j\ge1}c_jx^{2j+1},\quad |x|\le1.
\]

The identity covers zero trace and normal rank-one words. Summing over the finitely many words uses

\[
 \sum_wt_w=1,\qquad
 \sum_wt_w\log s_w=n\sum_i b_i\log\sigma_i,\qquad
 \sum_wt_w(t_w/s_w)^{2j}=g_j^n.
\]

This proves (1); `|g_j|≤Σ|b_i|` and `Σc_j<∞` prove absolute convergence. The absolute sum of each spectral pair is `s_w`, including the case in which one member vanishes, and summation gives (2). Subtracting from the additive marginal entropies gives (3). For `n=0`, `Σc_j=2(1−log2)` gives the asserted normalization.

The single-negative-block law follows by taking scalar masses of sum `A=1+β`, one block with `b=−β`, and `q=u`: then `g_j=A−βu^j`. Several nonnormal blocks permit competing signed contributions, which do not reduce to that one-block profile.

### B.2. Finite peaks and logarithmic edges are distinct asymptotic regimes

Assume in this section that every `g_j≥0`. This hypothesis holds in the physical example below. Put

\[
 A=\lim_{j\to\infty}g_j=\sum_{i:q_i=1}b_i,
 \qquad M=\sup_{j\ge1}g_j.
\]

#### Finite-peak theorem

If `M>max(A,1)`, let `J_*={j:g_j=M}` and `C_*=Σ_{j∈J_*}c_j`. Then `J_*` is finite and nonempty, and some `r< M` satisfies

\[
 I_n=-\frac{C_*}{2}M^n+O(r^n+n).
 \tag{4}
\]

In particular, all sufficiently large copy counts have negative temporal information, with a pure exponential leading term and no logarithmic divisor.

**Proof.** Since `g_j→A< M`, all maximizers lie in a finite prefix. Removing them leaves a sequence whose supremum is strictly below `M`; choose this supremum as `r`, increasing it slightly if necessary. All series coefficients are positive, so the remainder is at most `(Σc_j)r^n`. Equation (3) proves (4).

#### Edge theorem

Suppose `A>1`, every `g_j< A`, and, after combining equal `q_i∈(0,1)`, the largest `q` having nonzero combined coefficient has negative coefficient. Write

\[
 g_j=A-Kq^j+O(r^j),\quad K>0,\quad0\le r< q<1.
\]

Then

\[
 I_n\sim-\frac{-\log q}{4\log n}A^n.
 \tag{5}
\]

**Proof.** For all sufficiently large `j`, sandwich `A−g_j` between `(K/2)q^j` and `(3K/2)q^j`. The finitely many earlier terms are exponentially negligible because they are strictly below `A`. With `L_n=log n/(−log q)`, fix `0<ε<1`. Terms with `j≤(1−ε)L_n` have normalized powers bounded by `exp(−c n^ε)` apart from a fixed finite prefix, whereas powers with `j≥(1+ε)L_n` converge uniformly to one by `1−(1−x)^n≤nx`. The coefficient tail satisfies `Σ_{j≥m}c_j∼1/(2m)`. Sandwiching between the two tails and sending `ε↓0` gives `Σc_jg_j^n∼A^n(−log q)/(2log n)`. Equation (3) gives (5).

If `A>1` and finitely many indices attain `A` while no index exceeds it, those atoms instead give `I_n∼−(Σ_{g_j=A}c_j/2)A^n`; dominated convergence proves this because the remaining normalized terms are bounded by the summable sequence `c_j` and vanish individually. If `M≤1`, the entire nonlinear series is bounded and `I_n` is affine in `n` up to a bounded term. These statements classify the nonnegative-profile regimes; arbitrary signed profiles can additionally have parity effects and are not needed below.

### B.3. Physical realization of several signed rank-one sectors

The following realizes both signs inside full-rank input states and strictly positive standard Choi matrices.

Choose integers `k≥2`, `m≥1`, and dimension `d=2km`. Partition the input and output basis into matched groups `G_{r,ν}` of size `k`, with `1≤r≤m` and `ν∈{0,1}`. Denote the group projectors by `P_{r,ν}` and define

\[
 |\phi_{r,\nu}\rangle=k^{-1/2}\sum_{a\in G_{r,\nu}}|a,a\rangle,
 \quad\Phi_{r,\nu}=|\phi_{r,\nu}\rangle\langle\phi_{r,\nu}|,
 \quad C_r=|\phi_{r,0}\rangle\langle\phi_{r,1}|+
           |\phi_{r,1}\rangle\langle\phi_{r,0}|.
\]

Choose nonzero real `s_r`, put `c_r=(k−s_r)/(dk−1)`, and assume

\[
 c_r>0,\qquad kc_r>|s_r-c_r|,\qquad kc_r>|s_r|.
 \tag{6}
\]

Set

\[
 J=\sum_r\left[
 c_r(P_{r,0}+P_{r,1})\otimes I_d
 +(s_r-c_r)(\Phi_{r,0}+\Phi_{r,1})+s_rC_r\right].
 \tag{7}
\]

Then `J` is the input partial transpose of a positive-definite standard Choi matrix of a trace-preserving channel. For weights `w_r>0`, `Σw_r=1`, and `p_r∈(0,1)`, take

\[
 \rho=\sum_r\frac{w_r}{k}
            [p_rP_{r,0}+(1-p_r)P_{r,1}].
 \tag{8}
\]

This state is positive definite. In the orthogonal decomposition with distinguished two-dimensional spaces `E_r=span{φ_{r,0},φ_{r,1}}`, the operator `X=(ρ⊗I)J` has rank-one blocks

\[
 B_r=\frac{s_rw_r}{k}
       \begin{pmatrix}p_r&p_r\\1-p_r&1-p_r\end{pmatrix},
 \quad b_r=\frac{s_rw_r}{k},\quad
 q_r=\frac1{2[p_r^2+(1-p_r)^2]},
 \tag{9}
\]

and a positive diagonal complement. Its scalar mass is `A=1−Σ_rb_r`, so its entropy profile is

\[
 g_j=A+\sum_rb_rq_r^j.
 \tag{10}
\]

#### Verification of the physical claims

The output partial trace of the `r` summand in (7) is

\[
 [dc_r+(s_r-c_r)/k](P_{r,0}+P_{r,1})
       =P_{r,0}+P_{r,1}.
\]

The cross terms have zero output trace. Hence `Tr_out J=I_d` exactly. After input partial transpose, the same-group tensor spaces `G_{r,ν}⊗G_{r,ν}` carry `c_rI+(s_r−c_r)F/k`, where `F` is the swap. The paired cross-group spaces carry `c_rI+(s_r/k)F_cross`, where `F_cross` swaps `G_{r,0}⊗G_{r,1}` with `G_{r,1}⊗G_{r,0}`. These are orthogonal supports. All other ordered group pairs carry positive scalar `c_r`. Conditions (6) therefore make every Choi eigenvalue strictly positive.

Both `ρ⊗I` and `J` preserve every `E_r` and its orthogonal complement. On `E_r`, `J=s_r[[1,1],[1,1]]`, yielding (9). On the complement of `φ_{r,ν}` inside the input group sector there are `kd−1` positive scalar entries `c_rw_rp_{r,ν}/k`, where `p_{r,0}=p_r` and `p_{r,1}=1−p_r`. Their total for a fixed pair is `(kd−1)c_rw_r/k=w_r−b_r`. Summing proves (10).

This is an explicit family of channels in the strict physical interior, not an assertion that all nearby channels retain its exact block constraints.

### B.4. A full-rank eight-dimensional example with exact cancellation of the edge mass

Take `k=m=2`, so `d=8`, and label the pairs by `−,+`. Set

\[
 w_-=w_+=\frac12,\qquad
 s_-=-\frac1{16},\quad s_+=\frac1{16},\qquad
 p_-=\frac{1+\sqrt{2/3}}2,\quad p_+=\frac34.
 \tag{11}
\]

Then

\[
 c_-=\frac{11}{80},\quad c_+=\frac{31}{240},\quad
 b_-=-\frac1{64},\quad b_+=\frac1{64},\quad
 q_-=\frac35,\quad q_+=\frac45.
\]

The least standard Choi eigenvalue is exactly `3/80`, attained in a same-group sector of the negative pair. All input eigenvalues are strictly positive. The scalar complement has total mass exactly one, and

\[
 g_j=1+\frac1{64}\left[(4/5)^j-(3/5)^j\right].
 \tag{12}
\]

Put `d_j=(4/5)^j−(3/5)^j`. Its successive difference is

\[
 d_{j+1}-d_j=\frac15\left[2(3/5)^j-(4/5)^j\right].
\]

It is positive for `j=1,2` and negative for every `j≥3`, because `2−(4/3)^j` has those signs. Thus the unique maximum is `j=3`,

\[
 g_3=1+\frac{37}{8000}=\frac{8037}{8000}>1=A.
\]

The finite-peak theorem gives the exact leading law

\[
 \boxed{I_n\sim-\frac1{42}\left(\frac{8037}{8000}\right)^n.}
 \tag{13}
\]

The second-largest profile value is `g_2=g_4=1+7/1600=1607/1600`, so, with a constant depending only on the fixed process,

\[
 I_n=-\frac1{42}(8037/8000)^n
             +O((1607/1600)^n+n).
 \tag{14}
\]

This differs structurally from the old negative-block example: the total traces of the two nonnormal sectors cancel exactly, the limiting profile is only `A=1`, and the entire exponential divergence comes from a finite interior maximum. It cannot be inferred by substituting a changed parameter into the single-negative-block logarithmic edge theorem.

#### Positive one-copy and negative finite-copy certificates

For (11), exact rational interval arithmetic gives

\[
 \frac{63}{1000}< I_1<\frac{64}{1000}.
 \tag{15}
\]

The check below uses only integer arithmetic, rational arithmetic, a verified rational enclosure of square roots, and a Taylor remainder bound for logarithms; its floating display is not used in the inequalities. The exact single-copy expressions are: input eigenvalues `p/4,(1−p)/4`, each repeated twice per pair; output eigenvalues `2/15+(s−c)p/8` and `2/15+(s−c)(1−p)/8`, again repeated twice; complement eigenvalues `cp/4,c(1−p)/4`, each repeated fifteen times; and two distinguished eigenvalues `(b±σ)/2` per pair, where `σ_−=(1/64)√(5/3)` and `σ_+=(1/64)√(5/4)`.

For a finite negative-copy certificate, the coefficient of `n` in (3) is less than six. Indeed the marginal entropies total at most `2log8<6`, the scalar logarithmic contribution is nonpositive, and the two distinguished terms sum to

\[
 \frac1{64}\log(\sigma_+/\sigma_-)
       =\frac1{128}\log(3/4)<0.
\]

All `g_j>0`. Retaining only `j=3` in (3) therefore gives

\[
 I_{10000}<60001-\frac1{42}(8037/8000)^{10000}<0.
 \tag{16}
\]

The final inequality follows from the positive integer certificate

\[
 {10000\choose10}37^{10}-42\cdot60001\cdot8000^{10}
   =13188948479604960184594460639632673173123248901000>0,
\]

by retaining the tenth binomial term of `(1+37/8000)^10000`. This copy count is a certified witness, not a claim of earliest activation.

### B.5. Stability of the finite-peak mechanism in the stated physical family

The strict physical inequalities (6), strict positivity of the input, positive `I_1`, and the unique finite-profile maximum at `j=3` persist in a sufficiently small open neighborhood of the parameters (11) within the parameterized family (7)–(8). In that neighborhood,

\[
 I_n\sim-\frac1{42}g_3^n,
\]

with `g_3>1`, and negative information occurs for every sufficiently large copy count.

**Proof.** Choi eigenvalue and input eigenvalue continuity preserve strict positivity. The finite-dimensional continuity of `x log|x|` preserves the strict one-copy inequality. For the profile, restrict to a compact parameter neighborhood on which the finitely many `q_r` are bounded above by a common `q_bar<1` and the `b_r` are bounded. Then `|g_j−A|≤C q_bar^j` uniformly. The original gap `g_3−A>0` reduces the maximum search uniformly to a finite prefix. Continuity preserves the strict finite-prefix gaps and `g_3>1`. On a sufficiently small compact neighborhood there is a common positive separation from the other profile values, and (4) applies uniformly. This proves the assertion.

The neighborhood here is relative to the exact finite-block physical family. It is not an ambient open ball among all input/channel pairs. General perturbations can remove the rank-one sectors or their orthogonal reducing spaces. Neither the physical-interior construction nor relative parameter stability solves the previously open ambient all-copy entropy-sign question.

### B.6. Exact arithmetic verifier for (15)–(16)

Run the following with standard Python 3. The proof of its logarithmic enclosure is the positive-term expansion `log x=2Σ_{j≥0}z^(2j+1)/(2j+1)`, `z=(x−1)/(x+1)`, after dyadic rescaling to `1≤x<2`. Its omitted tail is bounded above by `2z^(2N+1)/[(2N+1)(1−z²)]`. All arithmetic entering the two comparisons is rational.

```python
from fractions import Fraction as F
from math import isqrt, comb

class IV:
    def __init__(self, a, b=None):
        self.a, self.b = F(a), F(a if b is None else b)
    def __add__(self, other):
        other = asiv(other)
        return IV(self.a + other.a, self.b + other.b)
    __radd__ = __add__
    def __neg__(self):
        return IV(-self.b, -self.a)
    def __sub__(self, other):
        return self + -asiv(other)
    def __rsub__(self, other):
        return asiv(other) + -self
    def __mul__(self, other):
        other = asiv(other)
        z = [self.a*other.a, self.a*other.b,
             self.b*other.a, self.b*other.b]
        return IV(min(z), max(z))
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = asiv(other)
        if other.a <= 0 <= other.b:
            raise ValueError("zero divisor")
        return self * IV(1/other.b, 1/other.a)

def asiv(x):
    return x if isinstance(x, IV) else IV(x)

def sqrti(q, bits=120):
    q, scale = F(q), 1 << bits
    k = isqrt(q.numerator*scale*scale // q.denominator)
    if not F(k*k, scale*scale) <= q <= F((k+1)**2, scale*scale):
        raise ValueError("square-root enclosure failed")
    return IV(F(k, scale), F(k+1, scale))

def log_rat(q, N=45):
    q, k = F(q), 0
    while q < 1:
        q *= 2
        k -= 1
    while q >= 2:
        q /= 2
        k += 1
    def series(z):
        value = 2*sum((z**(2*j+1)/F(2*j+1)
                       for j in range(N)), F(0))
        tail = 2*z**(2*N+1)/(F(2*N+1)*(1-z*z))
        return IV(value, value+tail)
    return series((q-1)/(q+1)) + k*series(F(1, 3))

def logiv(x):
    x = asiv(x)
    if x.a <= 0:
        raise ValueError("nonpositive logarithm")
    return IV(log_rat(x.a).a, log_rat(x.b).b)

def xlogabs(x):
    x = asiv(x)
    if x.a > 0:
        return x*logiv(x)
    if x.b < 0:
        return x*logiv(-x)
    raise ValueError("unexpected interval crossing zero")

a = F(1, 64)
p_minus = (1+sqrti(F(2, 3)))/2
Hrho, Hout, S = IV(0), IV(0), IV(0)
parameters = [
    (-F(1, 16), p_minus, a*sqrti(F(5, 3))),
    ( F(1, 16), IV(F(3, 4)), a*sqrti(F(5, 4)))
]
for s, p, sigma in parameters:
    c, b = (2-s)/15, s/4
    for z in [p, 1-p]:
        r, output = z/4, F(2, 15)+(s-c)*z/8
        Hrho -= 2*xlogabs(r)
        Hout -= 2*xlogabs(output)
        S -= 15*xlogabs(c*r)
    for eigenvalue in [(b+sigma)/2, (b-sigma)/2]:
        S -= xlogabs(eigenvalue)
I = Hrho+Hout-S
if not I.a > F(63, 1000):
    raise ValueError("positive-one-copy lower bound failed")
if not I.b < F(64, 1000):
    raise ValueError("one-copy upper bound failed")
margin = comb(10000, 10)*37**10 - 42*60001*8000**10
if margin <= 0:
    raise ValueError("negative-copy integer certificate failed")
print("PASS", float(I.a), float(I.b), margin)
```

Observed execution: `PASS`; enclosing interval width less than `4×10^−36`; integer margin as displayed above. The approximate information value is `0.063419058712483231329361273779…`.

### B.7. One fixed channel, arbitrarily late amplification near a commuting input

The channel (7) with the fixed parameters `d=8`, `s_−=−1/16`, and `s_+=1/16` admits every finite peak index from three onward, without changing the channel. Let an integer `K≥3` be given and set

\[
 q_K=2^{-1/K},\qquad
 p(q)=\frac{1+\sqrt{q^{-1}-1}}2,\qquad
 p_-=p(q_K^2),\quad p_+=p(q_K),\quad w_-=w_+=\frac12.
 \tag{17}
\]

Both `q_K` and `q_K²` belong to `(1/2,1)`, so the input `ρ_K` is strictly positive. The standard Choi matrix remains the same positive-definite matrix with least eigenvalue `3/80`. With `a=1/64`,

\[
 g_j^{(K)}=1+a(q_K^j-q_K^{2j}).
 \tag{18}
\]

The function `y(1−y)` on `(0,1)` has its unique maximum `1/4` at `y=1/2`. Because `q_K^K=1/2`, the unique profile maximum is attained exactly at `j=K`, with

\[
 G=1+a/4=257/256.
\]

Consequently, for every fixed integer `K≥3`,

\[
 \boxed{I_n(\rho_K,\mathcal E)
       \sim-\frac1{2K(2K+1)}G^n\qquad(n\to\infty).}
 \tag{19}
\]

Every such process eventually has negative information at all larger copy counts. The finite-peak asymptotic in (19) is for fixed `K`; its error estimates are not uniform as `K→∞`.

#### A positive additive limit

As `K→∞`, both `p_−,p_+→1/2`, and `ρ_K→ρ_∞=I_8/8`. At the limit, `X_∞=J/8` is Hermitian. Therefore its signed entropy is additive on tensor powers, and

\[
 I_n(\rho_\infty,\mathcal E)=nI_\infty.
 \tag{20}
\]

Here

\[
 I_\infty=\log8
 -4\left[\frac{29}{240}\log\frac{29}{240}
          +\frac{31}{240}\log\frac{31}{240}\right]
 +30\left[\frac{11}{640}\log\frac{11}{640}
          +\frac{31}{1920}\log\frac{31}{1920}\right].
 \tag{21}
\]

Indeed the output has eigenvalues `29/240` and `31/240`, each repeated four times. The scalar spectrum of `X_∞` consists of thirty copies of `11/640` and thirty copies of `31/1920`; the distinguished eigenvalues `−1/64` and `1/64` cancel in signed entropy. The same rational logarithm verifier certifies

\[
 64/1000< I_\infty<65/1000.
 \tag{22}
\]

To reproduce this certificate, append to the code in Part B.6:

```python
I_limit = (logiv(IV(8))
           - 4*(xlogabs(F(29, 240)) + xlogabs(F(31, 240)))
           + 30*(xlogabs(F(11, 640)) + xlogabs(F(31, 1920))))
if not I_limit.a > F(64, 1000):
    raise ValueError("additive-limit lower certificate failed")
if not I_limit.b < F(65, 1000):
    raise ValueError("additive-limit upper certificate failed")
print("ENDPOINT PASS", float(I_limit.a), float(I_limit.b))
```

Observed execution returned `ENDPOINT PASS`, with interval width less than `1.2×10^−44`; the approximate value is `0.064471223409525244077568902388…`.

For each fixed `n`, finite-dimensional continuity gives `I_n(ρ_K,E)→nI_∞>0`. Thus a single full-rank, strictly Choi-positive channel has inputs arbitrarily close to a commuting additive input for which the eventual negative-information exponent is the fixed positive number `log(257/256)`. At the limiting input the information is strictly positive and linear for every copy number. This is a discontinuity of the eventual exponential rate and a noncommutation of limits; it is not a discontinuity of any fixed-copy information.

#### Sharp leading activation delay

Let

\[
 N_K=\min\{n\ge1:I_n(\rho_K,\mathcal E)<0\}.
\]

Then

\[
 \boxed{\frac{N_K}{\log K}\longrightarrow\frac1{\log(257/256)}.}
 \tag{23}
\]

In particular `N_K→∞`, although the asymptotic exponential rate in (19) is constant. If `δ_K=||ρ_K−I_8/8||_1` uses the unhalved trace norm, then

\[
 \delta_K=\frac12\left[\sqrt{2^{2/K}-1}+\sqrt{2^{1/K}-1}\right]
 \sim\frac{\sqrt{\log2}(1+\sqrt2)}{2\sqrt K},
\]

and equivalently

\[
 \boxed{N_K\sim\frac2{\log(257/256)}\log(1/\delta_K).}
 \tag{24}
\]

**Proof of (23).** Write `L_K=h_K+Σ_i b_i logσ_i` for the affine coefficient in (3). The positive scalar entries, the marginals, and the two distinguished singular values converge continuously, giving `L_K→I_∞>0`. Since `Σc_j/2=1−log2`, the exact formula becomes

\[
 I_n(\rho_K,\mathcal E)
 =nL_K-\frac12\sum_{j\ge1}c_j\bigl[(g_j^{(K)})^n-1\bigr].
 \tag{25}
\]

All `g_j^{(K)}>1`. Thus the second forward difference of `I_n` is strictly negative, and `I_n/n` is strictly decreasing, as follows either by summing forward differences or directly from (25). In particular, after the first strictly negative value all later ones remain negative. The finite-peak law proves that `N_K` exists. For sufficiently large `K`, `I_1>0` by convergence to (22).

For `j≤K`, write `ℓ=log2`. From `e^{−ℓj/K}(1−e^{−ℓj/K})≤ℓj/K`,

\[
 0< g_j^{(K)}-1\le a\ell j/K,\qquad
 (g_j^{(K)})^n-1\le n(g_j^{(K)}-1)G^{n-1}.
\]

Using `c_j≤1/(2j²)` on this prefix and `Σ_{j>K}c_j≤1/(2K)` on the tail yields

\[
 \sum_{j\ge1}c_j[(g_j^{(K)})^n-1]
 \le\frac{na\ell(1+\log K)}{2K}G^{n-1}
        +\frac{G^n}{2K}.
 \tag{26}
\]

Fix `0<ε<1`. Uniformly over integers `1≤n≤(1−ε)log K/log G`, the right side divided by `n` is `O(K^{−ε}log K)=o(1)`. Since `L_K` is eventually bounded below by a positive constant, (25) is positive at every such `n`.

For the opposite direction define the continuous profile

\[
 F(x)=1+a(2^{-x}-2^{-2x}),\quad x>0.
\]

It has strict maximum `F(1)=G`. Choose a sufficiently small fixed `η∈(0,1/2)` so that `G_η=min_{|x−1|≤η}F(x)>1` and `(1+ε)log G_η/log G>1`. The interval `(1−η)K≤j≤(1+η)K` contains order `K` integers, each with `c_j` bounded below by a positive constant times `K^{−2}`. Therefore

\[
 \sum_{j\ge1}c_j[(g_j^{(K)})^n-1]
       \ge \frac{C_\eta}{K}(G_\eta^n-1).
 \tag{27}
\]

At `n=ceil((1+ε)log K/log G)`, the right side grows as a positive power of `K` and hence exceeds `2nL_K`, since `L_K` is bounded. Equation (25) is negative at this `n`. The two bounds sandwich `N_K/log K` between `(1−ε)/log G` and `(1+ε)/log G`, up to a vanishing rounding error. Letting `ε↓0` proves (23). The displayed exact trace distance follows by summing the four equal absolute deviations in each pair of input groups; its expansion proves (24).

This activation-delay theorem applies to the specified one-parameter sequence of full-rank inputs for one fixed channel. No assertion about all perturbation directions or a uniform fixed-`K` finite-peak expansion is made.

### B.8. Exact remaining boundary

Proved here: a complete multi-sector entropy formula, finite-peak and edge asymptotic regimes for nonnegative profiles, a full-rank/strict-Choi-positive physical realization of both signs, a pure exponential eight-dimensional activation example, all-copy sign stability in a relative parameter neighborhood, and a fixed-channel family with arbitrarily late activation, a discontinuous eventual exponential rate at a positive additive input, and a sharp leading logarithmic activation delay.

Not proved here: entropy-sign persistence in an arbitrary ambient neighborhood; a universal entropy asymptotic for unrestricted nonnormal physical `X`; optimal dimension or maximal entropy-divergence rate; an operational interpretation or a repair of signed temporal information. Resolving a nonnormal rank-one block's small full-rank perturbations requires a method beyond (1), because tensor words cease to have rank one. Any general trace-norm growth theorem is distinct from signed-entropy divergence and cannot fill that gap by itself.

## Part C. Uniform entropy critical window

Research derivation, 27 November 2026. This note concerns the fixed-channel family in the multi-sector entropy construction. It does not assert persistence of the entropy sign under every ambient perturbation.

### C.1. Exact starting point

Let K be an integer at least three, a=1/64, L=log 2, and q_K=exp(-L/K). In the eight-dimensional physical family with two opposite rank-one traces -a,+a, take q_-=q_K^2 and q_+=q_K. The scalar complement has mass one. The resulting exact profile is

\[
g_{K,j}=1+a(q_K^j-q_K^{2j}),\qquad
G=\max_{j\ge1}g_{K,j}=1+a/4=257/256,
\quad \lambda=\log G>0.
\]

The maximum is attained uniquely at j=K. Define c_j=1/[j(2j+1)]. The exact entropy formula can be written as

\[
I_{K,n}=n A_K-\frac12\sum_{j\ge1}c_j(g_{K,j}^n-1).
\tag{C1}
\]

Here A_K=S(rho_K)+S(E(rho_K))+sum_i b_i log sigma_i, with the scalar sectors included. The fixed channel is independent of K and rho_K tends to I/8. Thus A_K tends to the one-copy information I_0 at the commuting limit. The exact rational certificate in Part B.7 proves I_0>0. The contribution below uses that strict positivity, not a floating-point approximation.

### C.2. Discrete Laplace estimate with a singular coefficient tail

Put

\[
f(x)=e^{-Lx}-e^{-2Lx},\qquad
h(x)=\log(1+a f(x)),\qquad x>0.
\]

The function h has its unique global maximum at x=1. Direct differentiation gives

\[
h(1)=\lambda,\qquad h''(1)=-2L^2/257.
\tag{C2}
\]

**Lemma C1.** If K tends to infinity and n=n_K is an integer with n/log K tending to 1/lambda, then

\[
\sum_{j\ge1}c_j(g_{K,j}^n-1)
\sim \frac{\sqrt{257\pi}}{2L}\frac{G^n}{K\sqrt n}.
\tag{C3}
\]

**Proof.** Fix sufficiently small epsilon>0 and sufficiently large B>1 so that a L epsilon< lambda/2 and a exp(-LB)< lambda/2. Split the sum into j< epsilon K, epsilon K<=j<=BK, and j>BK.

For the first part, 0<=f(j/K)<=L j/K, and exp(t)-1<=t exp(t) for t>=0. Since c_j<=1/(2j^2), this part is at most

\[
\frac{aLn}{2K}e^{naL\epsilon}\sum_{j\le\epsilon K}\frac1j
=O\left(\frac{n\log K}{K}e^{naL\epsilon}\right).
\tag{C4}
\]

For the last part, f(j/K)<=exp(-Lj/K). Therefore it is at most

\[
\frac{an}{2}e^{na e^{-LB}}\sum_{j>BK}\frac{e^{-Lj/K}}{j^2}
=O\left(\frac nK e^{na e^{-LB}}\right).
\tag{C5}
\]

The constants in these estimates are independent of n,K in the stated regime. Each bound divided by G^n/(K sqrt n) tends to zero: the resulting ratio is a polynomial in n,log K times exp[-n(lambda-aL epsilon)] or exp[-n(lambda-a exp(-LB))].

In the middle interval, write x_j=j/K. Uniformly there,

\[
c_j=\frac1{2K^2x_j^2}(1+O(K^{-1})).
\]

The subtracted ones sum to O(K^{-1}), negligible relative to G^n/(K sqrt n). Define F_n(x)=x^{-2} exp[n(h(x)-lambda)] on [epsilon,B]. Its total variation is O(n+1), as h and h' and the weight and its derivative are bounded on this compact interval and h(x)<=lambda. A mesh-1/K Riemann sum therefore differs from its integral by O((n+1)/K). This error is o(n^{-1/2}), because n is asymptotic to a constant times log K.

For completeness, the local integral asymptotic follows directly from Taylor's theorem and dominated convergence. On a sufficiently small fixed interval around 1 there are positive constants c,C with -C(x-1)^2<=h(x)-lambda<=-c(x-1)^2. Substitute y=sqrt n(x-1). On each fixed y interval, n(h(1+y/sqrt n)-lambda) tends to h''(1)y^2/2 and the weight tends to one; the Gaussian upper bound controls the tails uniformly. Outside this interval, uniqueness of the maximum supplies a fixed strict exponential gap. Consequently

\[
\int_\epsilon^B F_n(x)\,dx
\sim\sqrt{\frac{2\pi}{n|h''(1)|}}
=\frac{\sqrt{257\pi}}{L\sqrt n}.
\]

Multiplying by G^n/(2K), and combining with (C4)--(C5), proves (C3). All estimates are uniform when n/log K stays in a sufficiently small fixed neighborhood of 1/lambda. QED.

### C.3. Critical profile and the second-order activation location

Write

\[
C=\frac{\sqrt{257\pi}}{4\log2},\qquad
s_{K,n}=n\lambda-\log K-\frac32\log\log K.
\]

**Theorem C2.** For every sequence of integers K>=3,n>=1 with K tending to infinity and s_{K,n} tending to a finite real s,

\[
\boxed{\frac{I_{K,n}}n\longrightarrow
I_0-C\lambda^{3/2}e^s.}
\tag{C6}
\]

If N_K is the least n with I_{K,n}<0, then

\[
\boxed{
N_K=\frac{\log K+\frac32\log\log K+
\log[I_0/(C\lambda^{3/2})]}{\lambda}+O(1).
}
\tag{C7}
\]

The O(1) includes unavoidable integer rounding. No claim of a non-oscillatory fractional part is made.

**Proof.** The hypothesis gives n/log K tending to 1/lambda and

\[
\frac{G^n}{K n^{3/2}}\longrightarrow\lambda^{3/2}e^s.
\]

Divide (C1) by n, apply (C3), and use A_K tending to I_0 to obtain (C6). The convergence is uniform when s_{K,n} ranges in a fixed compact interval, by the bounds in the lemma and the fact that A_K depends only on K.

For each fixed K, every g_{K,j}>1. If t>1, (t^n-1)/n is strictly increasing for integers n>=1, because it equals (t-1) times the average of 1,t,...,t^{n-1}. The series in (C1), with strictly positive coefficients, therefore makes I_{K,n}/n strictly decreasing. Its value at n=1 is positive for all sufficiently large K by convergence to I_0>0, while it eventually becomes negative by the finite-peak theorem. Hence its first negative index exists and is unique as a sign transition. Formula (C6) is positive below s_*=log[I_0/(C lambda^{3/2})] and negative above it. Choosing integer indices bracketing any two fixed offsets on either side of s_*, and using the uniform convergence and monotonicity, places N_K within a bounded number of integers of the location in (C7). QED.

The family approaches the same commuting process with

\[
\delta_K=\|\rho_K-I/8\|_1
\sim\frac{(1+\sqrt2)\sqrt{\log2}}{2\sqrt K}.
\]

Substitution into (C7) also yields the second-order physical-distance law

\[
N_K=\frac{2\log(1/\delta_K)+\frac32\log\log(1/\delta_K)}{\log(257/256)}+O(1).
\tag{C8}
\]

### C.4. Consequence and precise limitation

This is a joint small-perturbation/many-copy result, not a fixed-parameter asymptotic with the perturbation silently held constant. It resolves the leading and next logarithmic activation scales for an explicit fixed channel and an input family approaching a commuting reference. At the reference the information is exactly linear; at every finite K it is eventually negative with exponential base 257/256. The transition requires approximately log K copies rather than K copies, and the coefficient 3/2 in (C7) is a consequence of the Gaussian width of the finite profile maximum together with the linear marginal term. The analysis neither proves nor disproves negative-entropy amplification throughout an arbitrary ambient neighborhood of the original rank-one example.

## Part D. An estimation task and operational continuity

### A matching physical-sample complexity for detecting the entropy instability

Research note, 27 November 2026. This note uses the fixed eight-dimensional channel and the proved entropy critical window in Parts B and C. It proves a binary-promise estimation theorem with an explicit access model. The statistical inequalities are standard and are proved below in the commuting case; the claimed application is the separation between physical distinguishability and the normalized signed temporal information on this specific family.

### D.1. Physical access, unknown parameter, and resource count

The channel `E` is the fixed CPTP channel of the eight-dimensional construction, with `s_−=−1/16`, `s_+=1/16` and a positive-definite standard Choi matrix. Its classical description is known. Let `K≥3` be a known integer and let an unknown bit `θ∈{0,1}` determine the input:

\[
 \rho_{0,K}=\rho_0=I_8/8,\qquad \rho_{1,K}=\rho_K.
\]

The two candidate states, their common diagonal basis, `K`, and the target copy number `n` are known. Only the actual bit is unknown. One process sample supplies a fresh independent input `ρ_{θ,K}` for the known channel. The resource `m` is the total number of these independently supplied inputs/process calls, with a deterministic maximum of `m`; protocols that stop earlier can be padded. No classical label identifying `θ`, inaccessible purification, controlled state-preparation oracle, or state-reflection oracle is supplied.

The lower bound grants the algorithm the stronger resource of unrestricted access to all `m` input systems, arbitrary independent ancillas, coherent joint operations, the known channel, adaptive measurements and classical feedback, and an arbitrary final joint measurement. Thus it covers protocols that are allowed to observe only the channel outputs. Success is unconditional: discarded/postselected attempts count toward `m`, and any failure or abstention is included in the failure probability.

The upper bound will use only one application of `E` per independent input, followed by the same elementary output measurement on every sample. Classical computation of the two candidate functional values is not counted as a quantum/process sample. If the actual input's classical description is given, `θ` is already known and this statistical lower bound does not apply.

The target functional is

\[
 J_{K,n}(\theta)=\frac1n I_n(\rho_{\theta,K},\mathcal E).
 \tag{O1}
\]

An estimator must approximate (O1) to the stated fixed additive accuracy with probability at least `2/3` under each of the two possible inputs.

### D.2. Exact input divergences and fidelity

Write `L=log2` and

\[
 t_-^2=2^{2/K}-1,\qquad t_+^2=2^{1/K}-1,
 \qquad t_-,t_+>0.
\]

The eigenvalues of `ρ_K` are `(1+t_r)/8` and `(1−t_r)/8`, each repeated twice for `r∈{−,+}`. Since `K≥3`, both `t_r<1`. Measuring the common basis and forgetting the two duplicate labels gives the four-point distribution

\[
 P_K(r,\pm)=\frac{1\pm t_r}{4},\qquad
 P_0(r,\pm)=\frac14.
 \tag{O2}
\]

The duplicate labels have the same conditional distribution under both hypotheses and carry no additional information.

**Lemma O1 (exact commuting input divergences).** The exact chi-square divergence is

\[
 \boxed{\chi_K=\chi^2(P_K\Vert P_0)
 =\frac{t_-^2+t_+^2}{2}
 =\frac{2^{2/K}+2^{1/K}-2}{2}
 =\frac{3L}{2K}+O(K^{-2}).}
 \tag{O3}
\]

The quantum relative entropy, equal here to the classical one, is

\[
 \boxed{D(\rho_K\Vert\rho_0)
 =\frac14\sum_{r\in\{-,+\}}
 [(1+t_r)\log(1+t_r)+(1-t_r)\log(1-t_r)]
 =\frac{3L}{4K}+O(K^{-2}).}
 \tag{O4}
\]

In particular it is `Θ(1/K)`. A simple finite bound is

\[
 \frac{3L}{4K}\le D(\rho_K\Vert\rho_0)
 \le\log(1+\chi_K)\le\chi_K\le\frac{3L}{K},\quad K\ge3.
 \tag{O5}
\]

For clarity, define root fidelity as `f(ρ,σ)=||√ρ√σ||_1`; its square is sometimes called fidelity. Here it is exactly

\[
 \boxed{f_K=\frac14\sum_{r\in\{-,+\}}
          [\sqrt{1+t_r}+\sqrt{1-t_r}]
       =1-\frac{3L}{16K}+O(K^{-2}).}
 \tag{O6}
\]

Thus `f_K²=1−3L/(8K)+O(K^{-2})`, and root fidelity on `m` independent inputs is `f_K^m`.

**Derivation.** Formula (O3) follows by inserting (O2) into `Σ(P_K−P_0)²/P_0`. Formula (O4) is obtained by summing the four likelihood-ratio terms. The Taylor identity

\[
 (1+t)\log(1+t)+(1-t)\log(1-t)
   =\sum_{j\ge1}\frac{t^{2j}}{j(2j-1)}
   =t^2+O(t^4)
\]

gives the expansion and lower bound in (O5), using `e^x−1≥x`. Jensen's inequality under `P_K` gives `D≤log ΣP_K²/P_0=log(1+χ_K)`. For `K≥3`, both exponents in (O3) are at most `log2`, so `e^x−1≤2x` gives the last inequality. Formula (O6) is the direct diagonal expression for root fidelity, followed by `√(1+t)+√(1−t)=2−t²/4+O(t^4)`. Tensor multiplicativity follows by factoring the corresponding finite sum. No noncommutative approximation is used.

### D.3. A lower bound against all allowed adaptive quantum protocols

**Theorem O2 (arbitrary-protocol testing lower bound).** For `m` inputs let

\[
 d_{K,m}=\frac12\|\rho_K^{\otimes m}-\rho_0^{\otimes m}\|_1.
\]

Then

\[
 \boxed{d_{K,m}
 \le\frac12\sqrt{(1+\chi_K)^m-1}.}
 \tag{O7}
\]

Every physical protocol in Part D.1 has equal-prior average binary-testing success at most `(1+d_{K,m})/2`. In particular, success at least `2/3` under each hypothesis requires

\[
 \boxed{m\ge\frac{\log(13/9)}{\log(1+\chi_K)}
   =\left[\frac{2\log(13/9)}{3\log2}+o(1)\right]K.}
 \tag{O8}
\]

**Self-contained proof.** The two `m`-input states are diagonal in the same basis. Any final binary decision protocol defines an effect `0≤M≤I` on those inputs. The composition of known channels, adaptive instruments, ancillas independent of the hypothesis and the final decision remains linear and positive in the supplied state; the two decision effects sum to the identity. Consequently its output probabilities depend only on the diagonal entries `M_xx∈[0,1]` and can be obtained by a randomized classical rule applied to a draw from `P_θ^{⊗m}`. Such a rule cannot increase total variation: summing its kernel against the signed difference, or directly maximizing over `M_xx∈[0,1]`, bounds the difference in the probability of either decision by `TV(P_K^{⊗m},P_0^{⊗m})=d_{K,m}`. Averaging the two correct-decision probabilities gives the stated success bound. This is the commuting specialization of the Holevo–Helstrom theorem [O-S1].

If `Z=P_K/P_0`, then `E_{P_0}Z=1` and `E_{P_0}Z²=1+χ_K`. Independence gives

\[
 \chi^2(P_K^{\otimes m}\Vert P_0^{\otimes m})
       =(1+\chi_K)^m-1.
\]

Cauchy–Schwarz gives `TV(P,Q)=E_Q|P/Q−1|/2≤√χ²(P||Q)/2`, proving (O7). Both-hypothesis success `≥2/3` implies average success `≥2/3`, hence `d_{K,m}≥1/3`. Squaring (O7) yields `(1+χ_K)^m≥13/9`, which is (O8). This argument does not invoke a quasiprobability-overhead lower bound and does not require the physical protocol to measure the displayed basis.

For comparison, the usual classical Pinsker argument would sharpen the leading constant to `m≥2/[9D(ρ_K||ρ_0)]~8K/(27log2)`. That refinement is unnecessary for the matching order theorem; (O8) is the bound used below and has the complete elementary proof just given.

### D.4. Matching upper bound using only ordinary output measurements

**Theorem O3 (matching output-only testing upper bound).** The output eigenvalues in the negative pair of two-dimensional groups are

\[
 u_{-,0}=\frac{29}{240}-\frac{t_-}{80},\qquad
 u_{-,1}=\frac{29}{240}+\frac{t_-}{80},
\]

each repeated twice. These follow by substituting `s_−−c_−=−1/5` and `p_−=(1+t_-)/2` into the output formula of the physical construction. For `ρ_0`, take `t_-=0`.

Apply `E` once to each independent input. Measure whether the output lies in `G_{-,0}`, `G_{-,1}`, or their orthogonal complement. Record respectively `Y=−1,+1,0`. Then

\[
 E_0Y=0,\qquad E_1Y=\mu_K=t_-/20,\qquad -1\le Y\le1.
 \tag{O9}
\]

Use the decision rule `θ_hat=1` iff the sample average exceeds `μ_K/2`. A direct bounded-variable exponential estimate gives, under each hypothesis,

\[
 \Pr_\theta(\widehat\theta\ne\theta)
       \le \exp[-m\mu_K^2/8]
       =\exp[-m t_-^2/3200].
 \tag{O10}
\]

Thus it suffices to take

\[
 \boxed{m=\left\lceil\frac{3200\log3}{2^{2/K}-1}\right\rceil
       \le\left\lceil\frac{1600\log3}{\log2}\,K\right\rceil.}
 \tag{O11}
\]

For completeness, the elementary concentration fact behind (O10) is as follows. For a variable in an interval of length two, the second derivative of its log moment-generating function is the variance under an exponentially tilted distribution, at most one. Integrating twice from zero gives `log E exp[t(Y−EY)]≤t²/2`. Independence and exponential Markov then give `Pr(mean−EY≥r)≤exp(−mr²/2)`, and similarly for the lower tail. Use `r=μ_K/2`. This proves (O10) without requiring any asymptotic normal approximation. The same output measurement and threshold construction work for every `K≥3`.

Together, (O8) and (O11) establish `Θ(K)` samples for the two-point discrimination task, even though the lower bound permits general joint input measurements while the upper bound uses only separate output measurements. No optimal leading minimax constant is claimed.

### D.5. Constant-accuracy estimation of the normalized temporal information

**Theorem O4 (matching temporal-information estimation cost).** Let

\[
 G=257/256,\quad\lambda=\log G,\quad
 C=\frac{\sqrt{257\pi}}{4\log2},\quad I_0>0
\]

be the constants in the proved critical-window theorem. Along any sequence for which

\[
 s_{K,n}=n\lambda-\log K-\frac32\log\log K\longrightarrow s\in\mathbb R,
\]

that theorem gives

\[
 J_{K,n}(0)=I_0,\qquad
 J_{K,n}(1)\longrightarrow I_0-\Delta(s),\qquad
 \Delta(s)=C\lambda^{3/2}e^s>0.
 \tag{O12}
\]

Fix an accuracy `ε` strictly smaller than `Δ(s)/4`. For all sufficiently large `K`, an estimator accurate to `ε` with probability at least `2/3` under each hypothesis would distinguish the hypotheses with that success probability: assign its output to the closer of the two known candidate functional values. Thus (O8) is an estimation lower bound as well. Conversely, the output-only classifier of Part D.4, followed by reporting the corresponding candidate value to accuracy `ε/2`, supplies an estimator with success at least `2/3`. The explicit convergent entropy series allows the candidate values to be computed to that accuracy; this is a statement about process-sample cost, not classical arithmetic complexity.

Consequently, for fixed accuracy below the limiting gap and this stated binary promise,

\[
 \boxed{m_{\rm estimate}(K,n,\epsilon)=\Theta(K)
                =\Theta\!\left(\frac{e^{\lambda n}}{n^{3/2}}\right).}
 \tag{O13}
\]

The second equality uses `n~log K/λ` and the bounded critical phase. The constants may depend on the fixed accuracy and phase window, and no claim is made for larger errors that fail to separate the two candidate values. If one counts repetitions of a laboratory block containing `n` independently supplied inputs, the corresponding number of blocks is `Θ(K/n)=Θ(e^{λn}/n^{5/2})`; the primary cost convention throughout this note is the total elementary process calls `m`.

#### A uniform integer choice exhibiting a genuine sign-estimation problem

To avoid imposing a convergent fractional phase on integer `n`, set

\[
 s_+=\log\frac{2I_0}{C\lambda^{3/2}},\qquad
 n_K=\left\lceil\frac{\log K+\frac32\log\log K+s_+}{\lambda}\right\rceil.
 \tag{O14}
\]

Then `s_{K,n_K}∈[s_+,s_++λ)`. Uniformity of the critical-window estimate gives

\[
 J_{K,n_K}(0)=I_0,
 \qquad J_{K,n_K}(1)\le-I_0+o(1).
 \tag{O15}
\]

For all sufficiently large `K`, accuracy `I_0/4` distinguishes the signs and therefore requires `Ω(K)` calls. It is achieved with `O(K)` calls by the output classifier. One may instead take the explicit universal error `1/100`, because the exact rational certificate gives `I_0>64/1000`. Thus the lower bound applies to a fixed numerical accuracy and to separating a positive information rate from a negative one, rather than only to resolving a vanishing numerical difference.

### D.6. Operational closeness of the actual critical-size experiment

**Corollary O5 (failure of uniform operational continuity).** In the same critical regime `n=Θ(log K)`, (O7) gives

\[
 \boxed{d_{K,n}=O\left(\sqrt{\frac{\log K}{K}}\right)\longrightarrow0.}
 \tag{O16}
\]

This follows from `χ_K=O(1/K)` and `(1+χ_K)^n−1=O(n/K)`. Every allowed experiment on just the actual `n` supplied inputs has outcome distributions at total-variation distance at most this quantity, even with joint measurements and adaptive operations. Its optimal equal-prior sign-testing success is at most `1/2+O(√(log K/K))`, while (O12) or (O15) gives a constant separation of normalized signed temporal information.

There is therefore no modulus `ω(x)→0` that bounds these functional differences by `ω(d_{K,n})` uniformly over this family and the growing critical copy counts. This is a precise failure of uniform operational continuity for the normalized functional; it is compatible with continuity at every fixed finite dimension/copy number.

A concrete bounded-payoff consequence is also immediate. Fix, for each `K,n`, a common allowed set of protocols using at most the same `n` physical inputs and one common payoff function with values in `[0,1]`, independent of the unknown label `θ`. The difference of optimal expected payoffs under the two inputs is then at most `d_{K,n}`. Indeed for every fixed protocol, the same bounded payoff is integrated against its two outcome distributions, so the expectation changes by at most their total-variation distance; taking suprema over the common protocol set preserves the inequality. Hence `J_{K,n}` cannot equal such a task's optimal expected payoff, or an affine rescaling `a_{K,n}V_{K,n}(θ)+b_{K,n}` using the same coefficients for both hypotheses and with `sup_{K,n}|a_{K,n}|<∞`, on both candidates throughout this family. The affine offset cancels and the functional difference would be at most `|a_{K,n}|d_{K,n}→0`, contradicting the proved separation. The common payoff and coefficients may depend on the known pair `K,n`, but not on its unknown member `θ`. This statement does not exclude label-dependent payoffs, unbounded payoffs, more than `n` independent inputs, explicitly charged postselection, or other resource conventions. It is not a blanket impossibility theorem for all operational interpretations of temporal quantities.

There is also an unbounded-separation variant close above the critical window. Fix `b>3/2` and take

\[
 n_K=\left\lceil\frac{\log K+b\log\log K}{\lambda}\right\rceil.
\]

Still `n_K/log K→1/λ`, so the discrete Laplace lemma in Part C applies even though its centered phase now diverges. The affine coefficient stays bounded, whereas `G^{n_K}/(K n_K^{3/2})→∞`. Hence

\[
 \frac{I_{K,n_K}}{n_K}
 \sim-C\frac{G^{n_K}}{K n_K^{3/2}}\longrightarrow-\infty,
 \qquad d_{K,n_K}\longrightarrow0.
 \tag{O17}
\]

The commuting input's normalized value remains exactly `I_0`. Equation (O17) retains the actual integer-dependent factor `G^{n_K}`, and therefore does not silently discard the bounded lattice oscillation. Its magnitude is `Θ((log K)^{b−3/2})`. This is a stronger lack of uniform operational continuity, still restricted to the explicit family and the stated access model.

#### Finite consistency check

An independent direct construction of the 64-by-64 `J`, multiplication by `ρ_K⊗I`, and input partial trace were run for `K=3,10,100,10000`. The resulting output mean agreed with `t_−/20` within `10^−14`; the eight-eigenvalue chi-square sum agreed with (O3) within the same tolerance. The scaled relative entropy `K D` was respectively approximately `0.7034120, 0.5631992, 0.5238944, 0.5199004`, consistent with the proved limit `3log2/4`. These finite floating checks corroborate the formulas; the proofs and sample bounds above do not rely on them.

### D.7. Sources, inherited tools, and limits of the conclusion

- **[O-S1]** John Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018), Chapter 3, especially Theorem 3.4 (Holevo–Helstrom) and Proposition 3.5 (measurement distinguishability contraction). The author's university-hosted chapter was inspected: https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf . The adaptive-protocol lower bound above is given a self-contained proof for the commuting inputs used here. This standard testing principle is not claimed as a new theorem.
- **[O-S2]** Christopher A. Fuchs and Jeroen van de Graaf, *Cryptographic Distinguishability Measures for Quantum-Mechanical States*, **IEEE Transactions on Information Theory** 45(4), 1216–1227 (1999), DOI https://doi.org/10.1109/18.761271 . Inspected author version: https://arxiv.org/html/quant-ph/9712042v2 ; the publication metadata were checked against the author's university record at https://collaborate.umb.edu/en/publications/cryptographie-distinguishability-measures-for-quantum-mechanical-/ . The connection between physical distinguishability, fidelity and binary testing is established prior theory. Here the fidelity and chi-square formulas are evaluated directly for the new physical family.

The new result in this note is the explicitly matched sample complexity of the entropy-critical binary family, together with its separation from the operational distance of the actual critical-size experiment. The `Ω(K)` testing step itself is the standard two-point lower-bound method. It must not be described as a universal lower bound based on the trace norm of a signed representation, a quasiprobability decomposition cost, or a consequence that persists when the actual unknown-state label is supplied for free.

This result also does not settle the older question of negative-entropy amplification throughout every ambient perturbation neighborhood of a nonnormal rank-one process. It uses the particular fixed-channel input family whose complete entropy window has been proved.

## Appendix E. Complete coherent-erasure copy laws

The following exact statements and proofs retain the original coherent-erasure analysis. Section and equation numbers inside this appendix are local to Appendix E; its labels L01–L05, T01–T05 and P01–P04 are unchanged.

### E.2. Setting and the distinction between two products

All Hilbert spaces are finite-dimensional and complex. The symbol $X^*$ denotes the adjoint. For a Hermitian matrix $H$, define

$$
S(H)=-\sum_{\lambda\in\operatorname{spec}(H)}\lambda\log|\lambda|,
\qquad 0\log0=0,
$$

with multiplicities and natural logarithms. This definition also applies to blocks whose trace is not one. For a CPTP map $\mathcal E:M_d\to M_m$, use the input-first Jamiołkowski convention

$$
J(\mathcal E)=\sum_{i,j=0}^{d-1}|i\rangle\langle j|\otimes\mathcal E(|j\rangle\langle i|).
$$

The reversed matrix unit in the second factor is essential: this is the input partial transpose of the usual Choi matrix. For an input density matrix $\rho$, put

$$
X=(\rho\otimes I_m)J(\mathcal E),\qquad
R=\operatorname{Herm}(X)=\frac{X+X^*}{2},
$$

and

$$
I(\mathcal E,\rho)=S(\rho)+S(\mathcal E(\rho))-S(R).
$$

#### Lemma L01. Marginals and independent products

The matrix $R$ has trace one and marginals $\rho$ and $\mathcal E(\rho)$. For independent processes, a fixed permutation of tensor factors identifies the global matrix with $\operatorname{Herm}(X_1\otimes X_2)$. If $X_i=R_i+\mathrm i C_i$ with $R_i,C_i$ Hermitian, then

$$
R_{12}=R_1\otimes R_2-C_1\otimes C_2.
$$

For unit-trace Hermitian $H,K$, by contrast, $S(H\otimes K)=S(H)+S(K)$.

**Proof.** Trace preservation gives $\operatorname{Tr}_B J(\mathcal E)=I_d$, and hence $\operatorname{Tr}_B X=\rho$. Expanding matrix units gives $\operatorname{Tr}_A X=\mathcal E(\rho)$. The adjoint has the same two Hermitian marginals, which proves the first assertion. The matrix-unit definition of $J$ respects channel tensor products after reordering input and output factors. The same is true of $\rho\otimes I$, so the product of these two operators becomes $X_1\otimes X_2$. Expanding its Hermitian part proves the displayed identity. Finally, the eigenvalues of $H\otimes K$ are the products $\lambda\mu$. For nonzero factors, $\log|\lambda\mu|=\log|\lambda|+\log|\mu|$; zero terms contribute zero. Summation and the two unit-trace identities give entropy additivity. ∎

Thus an exponential law for the global construction does not contradict signed entropy additivity. It concerns a different Hermitian matrix.

### E.3. A general spectral mechanism

#### Lemma L02. Hermitian part of a rank-one matrix

Let $B$ have rank one, real trace $b$, and nonzero singular value $\sigma$. Then $|b|\le\sigma$. Apart from zeros, the eigenvalues of $\operatorname{Herm}(B)$ are

$$
\frac{b+\sigma}{2},\qquad \frac{b-\sigma}{2}.
$$

For $B^{\otimes k}$, replace $b,\sigma$ by $b^k,\sigma^k$.

**Proof.** Write $B=xy^*$. Cauchy–Schwarz gives $|\operatorname{tr}B|=|y^*x|\le\|x\|\|y\|=\sigma$. In an orthonormal basis beginning with $x/\|x\|$, its nonzero part has the form $\left(\begin{smallmatrix}b&z\\0&0\end{smallmatrix}\right)$, where $|z|^2=\sigma^2-b^2$. The characteristic equation of its Hermitian part is $\lambda^2-b\lambda-|z|^2/4=0$. If the span has dimension one, the zero eigenvalue is merely omitted. Tensor powers retain rank one, multiply the traces, and multiply the singular values, proving the last assertion. ∎

#### Lemma L03. A uniformly convergent entropy expansion

Let

$$
F(x)=(1+x)\log(1+x)-(1-x)\log(1-x),\qquad -1\le x\le1,
$$

with continuous endpoint values, and let $c_j=1/[j(2j+1)]$. Then

$$
F(x)=2x-\sum_{j\ge1}c_jx^{2j+1},\qquad
\sum_{j\ge1}c_j=2-2\log2=:W.
$$

The series is absolutely and uniformly convergent on $[-1,1]$. Its tails satisfy, for every integer $M\ge1$,

$$
\frac1{2M}\le\sum_{j\ge M}c_j\le\frac1{2M}+\frac1{2M^2}.
$$

**Proof.** On $(-1,1)$, differentiation gives $F'(x)=2+\log(1-x^2)$. Integrating the usual logarithmic series from zero gives the expansion. Since $c_j\le1/(2j^2)$, the Weierstrass test gives uniform absolute convergence, so the identity extends to the endpoints. Substituting $x=1$ yields the sum. Finally,
$1/[2j(j+1)]\le c_j\le1/(2j^2)$. The lower comparison telescopes; the upper comparison follows by bounding the decreasing tail of $x^{-2}$ by its first term plus its integral. ∎

#### Lemma L04. The logarithmic edge law

Fix $0< u<1$ and $0< b<1$, and set $q=-\log u$. Then

$$
\sum_{j\ge1}c_j(1-bu^j)^n\sim\frac{q}{2\log n}.
$$

More explicitly, write $z=nb$, $r=\log z/q$, and $m=\lfloor r\rfloor$. Whenever $m\ge2$,

$$
\left|\sum_{j\ge1}c_j(1-bu^j)^n-\frac{q}{2\log z}\right|
\le W e^{-\sqrt z}
+\frac{1+(2/e+1/2)/(1-u)}{m^2}.
$$

**Proof.** Compare the sum with $R_{m+1}=\sum_{j\ge m+1}c_j$. For $j\le m/2$, one has $zu^j\ge\sqrt z$, so $(1-bu^j)^n\le\exp(-zu^j)\le e^{-\sqrt z}$. This part is at most $W e^{-\sqrt z}$.

For $m/2< j\le m$, use $c_j\le2/m^2$ and $zu^j\ge\exp(q(m-j))$. Its contribution is at most

$$
\frac2{m^2}\sum_{k\ge0}e^{-e^{qk}}
\le\frac2{e m^2(1-u)},
$$

because $e^{qk}\ge1+qk$. For $j\ge m+1$, Bernoulli's inequality gives $0\le1-(1-bu^j)^n\le zu^j$. Since $r-m<1$, the difference between this tail and $R_{m+1}$ is at most $1/[2m^2(1-u)]$. Finally Lemma L03, together with $m\le r< m+1$, gives $|R_{m+1}-1/(2r)|\le1/m^2$. Combining the three bounds proves the explicit estimate. With fixed $b,u$, its right-hand side is $O((\log n)^{-2})$, and $\log(nb)/\log n\to1$. This proves the asymptotic. ∎

The explicit estimate is useful for checking the asymptotic without silently assuming uniformity as a channel parameter approaches an endpoint.

#### Theorem T01. Amplification from a negative-trace rank-one block

Suppose $X$ is unitarily similar to

$$
\operatorname{diag}(p_1,\ldots,p_r)\oplus B\oplus0,
$$

where $p_i\ge0$, $B$ has rank one and trace $-\beta<0$, its nonzero singular value is $\sigma>\beta$, and $\sum_i p_i=1+\beta=:A$. Define

$$
H_n=\operatorname{Herm}(X^{\otimes n}),\quad
u=\frac{\beta^2}{\sigma^2},\quad
h_p=\sum_i p_i\log p_i.
$$

Then, for every integer $n\ge0$, with $H_0=[1]$,

$$
S(H_n)=\log2-1-n(h_p-\beta\log\sigma)
+\frac12\sum_{j\ge1}c_j(A-\beta u^j)^n,
$$

and

$$
\|H_n\|_1=(A+\sigma)^n,
\qquad
S(H_n)\sim\frac{-\log u}{4\log n}A^n.
$$

**Proof.** Omit zero scalar blocks. A tensor word containing $k$ copies of $B$ and scalar factors whose product is $p$ contributes $p\operatorname{Herm}(B^{\otimes k})$. By Lemma L02, its two potentially nonzero eigenvalues are $p[(-\beta)^k\pm\sigma^k]/2$. For $k=0$, this means the single eigenvalue $p$, with the artificial zero omitted.

Set $x_k=(-\beta/\sigma)^k$. The signed entropy of the displayed pair is

$$
-p(-\beta)^k\bigl(\log p+k\log\sigma-\log2\bigr)
-\frac{p\sigma^k}{2}F(x_k).
$$

Summing over all tensor words gives three elementary identities:

$$
\sum p(-\beta)^k=1,\qquad
\sum p(-\beta)^k\log p=nh_p,\qquad
\sum k p(-\beta)^k=-n\beta.
$$

They follow by expanding $(A-\beta)^n=1$, or by marking one scalar position or one $B$ position. Hence the first part of the entropy sum is $\log2-nh_p+n\beta\log\sigma$. In the remaining part, Lemma L03 and the binomial theorem give

$$
\frac12\sum_{k=0}^n\binom nk A^{n-k}\sigma^kF(x_k)
=1-\frac12\sum_{j\ge1}c_j(A-\beta u^j)^n.
$$

The exchange of the infinite series with the finite $k$ sum is justified by uniform absolute convergence, including $x_0=1$. This proves the exact formula. Its series converges absolutely since every base lies between one and $A$.

Each spectral pair has absolute sum $p\sigma^k$. Summing this by the binomial theorem gives $(A+\sigma)^n$. For entropy, factor the series base as $A(1-bu^j)$, where $b=\beta/A\in(0,1)$. Lemma L04 gives the asymptotic of the series. The remaining affine function of $n$ is negligible relative to $A^n/\log n$, proving the final statement. ∎

This is an algebraic sufficient mechanism, not a classification of all physical processes. The strict inequality $\sigma>\beta$ matters. If equality holds, the negative-trace rank-one block is Hermitian, $X$ is Hermitian, and signed entropy is additive on its tensor powers. The strict-interior asymptotic cannot be extended to that boundary by substitution.

### E.4. Applying the mechanism to the coherent erasure channel

We use exactly the Kraus convention of [S4]. In the qutrit basis $|0\rangle,|1\rangle,|2\rangle$, let

$$
\begin{aligned}
K_1&=\frac{|1\rangle\langle0|}{\sqrt2}-\sqrt{1-t}\,|0\rangle\langle1|,\\
K_2&=\frac{|2\rangle\langle0|}{\sqrt2}-\sqrt{1-t}\,|0\rangle\langle2|,\\
K_3&=\sqrt t\,(|2\rangle\langle1|-|1\rangle\langle2|),
\end{aligned}
$$

and define $\mathcal E_t(Y)=\sum_{a=1}^3K_aYK_a^*$ for $0\le t\le1$. Put $P=|1\rangle\langle1|+|2\rangle\langle2|$ and $\rho=P/2$.

#### Lemma L05. Channel identities and common blocks

The map $\mathcal E_t$ is CPTP and $\mathcal E_t(\rho)=\operatorname{diag}(1-t,t/2,t/2)$. Set $Q=P\otimes I_3$ and $J_t=J(\mathcal E_t)$. They have the following common orthogonal block decomposition:

| Subspace | $J_t$ | $Q$ |
|---|---|---|
| $\operatorname{span}\{|12\rangle,|21\rangle,(|11\rangle-|22\rangle)/\sqrt2\}$ | $tI_3$ | $I_3$ |
| $\operatorname{span}\{|10\rangle,|20\rangle\}$ | $(1-t)I_2$ | $I_2$ |
| $\operatorname{span}\{|01\rangle,|02\rangle\}$ | $I_2/2$ | $0$ |
| $\operatorname{span}\{|00\rangle,(|11\rangle+|22\rangle)/\sqrt2\}$ | $\begin{pmatrix}0&-\sqrt{1-t}\\-\sqrt{1-t}&-t\end{pmatrix}$ | $\operatorname{diag}(0,1)$ |

**Proof.** The adjoint Kraus products are $\operatorname{diag}(1/2,1-t,0)$, $\operatorname{diag}(1/2,0,1-t)$, and $\operatorname{diag}(0,t,t)$. Their sum is the identity. Complete positivity follows from the Kraus representation, and evaluation on $\rho$ gives the output. For the blocks, the relevant images are

$$
\mathcal E_t(|0\rangle\langle0|)=P/2,\qquad
\mathcal E_t(|i\rangle\langle0|)=-\sqrt{(1-t)/2}\,|0\rangle\langle i|\quad(i=1,2),
$$

and, on the occupied subspace, $\mathcal E_t(Y)=(1-t)\operatorname{tr}(Y)|0\rangle\langle0|+tUYU^*$ with $U=|2\rangle\langle1|-|1\rangle\langle2|$. Substituting into the matrix-unit definition of $J_t$ gives the displayed blocks. The listed vectors are orthonormal and span all nine dimensions. The action of $Q$ follows from the input index. ∎

This calculation recovers the single-copy structure in [S4]; it is included to make the later tensor analysis self-contained.

#### Theorem T02. Complete nonzero spectrum for every copy number

For $0< t<1$, set $s=\sqrt{t^2-t+1}$ and let $R_n$ be the global state over time of $(\mathcal E_t^{\otimes n},\rho^{\otimes n})$. For $0\le k\le n$ and $0\le\ell\le n-k$, define

$$
b_{k,\ell}=t^\ell(1-t)^{n-k-\ell},\qquad
M_{k,\ell}=\binom nk\binom{n-k}{\ell}3^\ell2^{n-k-\ell}.
$$

Each such choice contributes the eigenvalues

$$
\lambda_{k,\ell,\pm}
=\frac{b_{k,\ell}}{2^{n+1}}\bigl((-t)^k\pm s^k\bigr)
$$

with block multiplicity $M_{k,\ell}$. At $k=0$ only the nonzero plus value is counted. For $k\ge1$, each corresponding $2^k$-dimensional block has the displayed pair and $2^k-2$ zero eigenvalues. All blocks containing a factor from the third row of Lemma L05 contribute only zeros. These rules specify the full spectrum, including its zero multiplicity.

**Proof.** After the tensor permutation in Lemma L01, $J_n=J_t^{\otimes n}$ and $\rho^{\otimes n}\otimes I=2^{-n}Q^{\otimes n}$. A factor on which $Q=0$ annihilates the whole block. Otherwise choose $k$ two-dimensional blocks, $\ell$ scalar $t$ blocks, and the remaining scalar $1-t$ blocks. Their multiplicity is $M_{k,\ell}$. On the two-dimensional factors, $Q^{\otimes k}$ is the rank-one projector onto $v=|1\rangle^{\otimes k}$. If $G$ is the bottom-right block of $J_t$, then

$$
\langle v,G^{\otimes k}v\rangle=(-t)^k,\qquad
\|G^{\otimes k}v\|=s^k.
$$

Lemma L02 applied to the rank-one product of this projector with $G^{\otimes k}$ gives the claimed pair after scaling by $b_{k,\ell}/2^n$. The rank and block dimensions give the zero counts. ∎

#### Theorem T03. Exact information and sharp exponential rate

For $0< t<1$, define

$$
u=\frac{t^2}{t^2-t+1},\quad
a_j=1+\frac t2(1-u^j),\quad
L=t\left(\log2+\frac12\log\frac ts\right),\quad
C=1-\log2.
$$

Then, for every $n\ge0$ with $I_0=0$,

$$
\boxed{I_n(t)=C+nL-\frac12\sum_{j\ge1}c_ja_j^n.}
$$

Moreover,

$$
\boxed{I_n(t)\sim-\frac{-\log u}{4\log n}\left(1+\frac t2\right)^n,}
\qquad
\|R_n\|_1=\left(\frac{2+t+s}{2}\right)^n.
$$

In particular $I_n(t)\to-\infty$, $I_n(t)/n\to-\infty$, and $(-I_n(t))^{1/n}\to1+t/2$ along the eventual negative tail.

**Proof.** By Lemma L05, $X=(\rho\otimes I)J_t$ consists of scalar values $t/2$ three times and $(1-t)/2$ twice, a zero block, and

$$
B=\begin{pmatrix}0&0\\-\sqrt{1-t}/2&-t/2\end{pmatrix}.
$$

Thus Theorem T01 applies with $\beta=t/2$, $\sigma=s/2$, and $A=1+t/2$. The scalar logarithmic sum is

$$
h_p=\frac{3t}{2}\log\frac t2+(1-t)\log\frac{1-t}{2}.
$$

The input entropy is $n\log2$ and the output entropy is $n[h(t)+t\log2]$, where $h(t)=-t\log t-(1-t)\log(1-t)$. Subtract the entropy formula of Theorem T01. The coefficient of $n$ simplifies as

$$
\log2+h(t)+t\log2+h_p-\frac t2\log\frac s2
=t\log2+\frac t2\log\frac ts=L.
$$

The constant is $C$, proving the exact formula. Theorem T01 gives both asymptotic and trace norm; the two marginal entropies are linear and therefore negligible for the leading exponential term. The three limits follow. ∎

#### Proposition P01. Endpoints

For every integer $n\ge1$, $I_n(0)=0$ and $I_n(1)=n\log2$. Both the exact finite-copy formula and the trace-norm formula extend continuously to these endpoints, taking $L(0)=0$ and $L(1)=\log2$.

**Proof.** At $t=0$, every block with $k\ge1$ in Theorem T02 contributes an opposite-sign pair, whose signed entropies cancel. The remaining nonzero eigenvalues are $2^{-n}$, with multiplicity $2^n$. Thus $S(R_n)=n\log2$; the output is pure, giving zero information. At $t=1$, the support-restricted matrix is Hermitian with eigenvalues $\pm2^{-n}$. Its trace is one, so its signed entropy is again $n\log2$. Both marginals have entropy $n\log2$, giving the stated information. Continuity of $x\log|x|$ and finite-dimensional eigenvalues proves the finite-copy continuation; directly, the series bases become one at both endpoints. The trace norm follows from the same blocks. ∎

The endpoint contrast is substantial: at $t=0$ the trace norm is $(3/2)^n$ while the information remains zero. Trace-norm growth alone does not establish entropy amplification.

### E.5. Composition defects and finite activation

#### Theorem T04. Strict composition defect and the sign sequence

Fix $0< t<1$. For positive integers $m,n$,

$$
I_{m+n}-I_m-I_n
=-\frac12\sum_{j\ge1}c_j(a_j^m-1)(a_j^n-1)<0.
$$

For $n\ge0$ and every integer $k\ge2$,

$$
\Delta^k I_n=-\frac12\sum_{j\ge1}c_ja_j^n(a_j-1)^k<0,
\qquad \Delta I_n=I_{n+1}-I_n.
$$

Consequently $I_n/n$ strictly decreases for $n\ge1$. Among positive copy numbers $n\ge1$, the positive terms, if any, form an initial segment; at most one term is zero; and all sufficiently late terms are negative. If $I_1\le0$, all $I_n$ with $n\ge2$ are strictly negative.

**Proof.** Subtract the exact series of Theorem T03 and use $C=\tfrac12\sum_jc_j$. This gives the composition identity. Finite differences may be taken term by term because the bases are uniformly bounded and the coefficients summable. Since $a_j>1$, every summand determining a difference of order at least two has the asserted strict sign. The first differences therefore strictly decrease. Their first $n$ terms average to $I_n/n$, because $I_0=0$; adding the next, smaller difference strictly lowers this average. The sign assertions follow from this monotonicity and the negative divergence in Theorem T03. ∎

The statement is about the sequence of copy numbers for a fixed parameter. It does not claim the earliest activation index in closed form.

#### Proposition P02. Positive one-copy information and negative thirty-copy information

For $t=1/2$, $I_1>0$ and $I_{30}<0$.

**Proof.** From the $n=1$ spectrum, direct cancellation of the marginal entropies gives

$$
I_1(t)=\frac t2\log(2t)+\lambda_+\log\lambda_++\lambda_-\log(-\lambda_-),
\qquad \lambda_\pm=\frac{-t\pm s}{4}.
$$

This is the one-copy formula already obtained in [S4]. At $t=1/2$, let $a=(\sqrt3-1)/8$ and $b=(\sqrt3+1)/8$. Then $I_1=a\log a-b\log b$. We have $0< a< b<1/e$: indeed $\sqrt3<7/4$ gives $b<11/32$, while $e<11/4$ gives $eb<121/128<1$. The bound on $e$ follows from its series, using $k!\ge2\cdot3^{k-2}$ for $k\ge2$, with strict inequality for $k\ge4$. Since $x\log x$ strictly decreases on $(0,1/e)$, $I_1>0$.

For this parameter, $u=1/3$, $a_1=7/6$, and $L=(\log2)/2-(\log3)/8<1/2$. Also $C<1$. Dropping all but the first positive series term yields

$$
I_{30}<16-\frac16\left(\frac76\right)^{30}<0.
$$

The last inequality is the integer certificate

$$
7^{30}-96\cdot6^{30}=1316243997501855729484753>0.
$$

No numerical approximation to an eigenvalue or a logarithm is required. ∎

### E.6. Finite products with different parameters

#### Theorem T05. Heterogeneous product formula

For a finite list $t_1,\ldots,t_n\in(0,1)$, use the channel $\bigotimes_{i=1}^n\mathcal E_{t_i}$ and input $\rho^{\otimes n}$. Define $s_i,u_i,L_i$ as in Theorem T03, and $a_{ij}=1+(t_i/2)(1-u_i^j)$. Its global temporal information and trace norm are

$$
I(t_1,\ldots,t_n)
=C+\sum_{i=1}^nL_i-\frac12\sum_{j\ge1}c_j\prod_{i=1}^na_{ij},
$$

$$
\|R(t_1,\ldots,t_n)\|_1
=\prod_{i=1}^n\frac{2+t_i+s_i}{2}.
$$

For two nonempty disjoint groups of parameters, the composition defect equals

$$
-\frac12\sum_{j\ge1}c_j
\left(\prod_{i\in G_1}a_{ij}-1\right)
\left(\prod_{i\in G_2}a_{ij}-1\right)<0.
$$

The finite formulas extend continuously to $t_i\in[0,1]$. In that extension, the defect is strict exactly when each group contains at least one interior parameter.

**Proof.** In factor $i$, write $\beta_i=t_i/2$, $\sigma_i=s_i/2$, and $A_i=1+\beta_i$. Select an arbitrary subset $K$ of rank-one blocks. Their tensor product has trace $\prod_{i\in K}(-\beta_i)$ and singular value $\prod_{i\in K}\sigma_i$. Lemma L02 and the expansion in Lemma L03 therefore apply just as in Theorem T01. The entropy contribution with power $2j+1$ now sums over subsets to

$$
\prod_{i=1}^n(A_i-\beta_i u_i^j)=\prod_{i=1}^na_{ij}.
$$

The linear logarithmic terms sum separately over $i$, because $A_i-\beta_i=1$ in every other position. Subtraction of the marginal entropies gives the first formula. Summing the absolute eigenvalue pairs instead replaces each negative trace by its singular value, yielding the trace norm. Subtracting the two group formulas and using $C=\tfrac12\sum_jc_j$ gives the defect. Continuity proves the endpoint extension. At an endpoint $a_{ij}=1$ for every $j$, whereas an interior parameter has $a_{ij}>1$ for every $j$, proving the strictness criterion. ∎

This is a finite-product identity. A sharp asymptotic for an arbitrary parameter sequence would require additional assumptions; none is asserted here.

### E.7. Scope in dimension and stable evaluation

#### Proposition P03. Achieved dimension growth

For fixed $t\in(0,1)$, let $D_n=3^n$ and $\alpha(t)=\log(1+t/2)/\log3$. Along these dimensions,

$$
I_n(t)\sim
-\frac{-\log u}{4}\,
\frac{D_n^{\alpha(t)}}{\log(\log D_n/\log3)}.
$$

The achieved exponents approach $\log(3/2)/\log3$ as $t\uparrow1$, but this limiting parameter has no negative amplification.

**Proof.** Substitute $n=\log D_n/\log3$ into Theorem T03. The assertion about exponents follows by continuity of $\log(1+t/2)$; Proposition P01 gives the different behavior at $t=1$. ∎

These are attained rates for this family, not optimal bounds over all dimension-$D$ channels. The input rank is $2^n$, and both input and output dimensions grow. No fixed-qutrit unboundedness claim follows. The leading law is for fixed interior $t$; it is not uniform as $t$ approaches either endpoint with $n$.

#### Proposition P04. Stable series evaluation with a truncation bound

Set $a=1+t/2$ and $b=t/(2+t)$. The normalized series can be evaluated as

$$
\sum_{j\ge1}c_j(1-bu^j)^n
=W-\sum_{j\ge1}c_j\bigl[1-(1-bu^j)^n\bigr].
$$

If the correction is truncated after $J\ge1$, the resulting information value $I_{n,J}$ underestimates $I_n$ and satisfies

$$
0\le I_n-I_{n,J}
\le\frac{a^nnb}{2}\,
\frac{u^{J+1}}{(J+1)(2J+3)(1-u)}.
$$

For the heterogeneous formula, replace the upper bound by

$$
\frac{\prod_i(1+t_i/2)}{2(J+1)(2J+3)}
\sum_i\frac{b_i u_i^{J+1}}{1-u_i},\qquad b_i=\frac{t_i}{2+t_i}.
$$

**Proof.** Lemma L03 gives the first identity. All correction terms are nonnegative, and $1-(1-bu^j)^n\le nbu^j$ by Bernoulli's inequality. Since $c_j$ decreases, its weighted tail is at most $c_{J+1}u^{J+1}/(1-u)$. The coefficient of the correction in $I_n$ is $a^n/2$, proving the bound and its direction. For heterogeneous products, use $1-\prod_i(1-x_i)\le\sum_i x_i$ for $x_i\in[0,1]$, and sum each geometric tail. ∎

The correction should be evaluated as $-\operatorname{expm1}(n\log(1-bu^j))$, using a stable `log1p` routine for the logarithm. At large copy numbers, directly summing signed spectral entropies in ordinary floating point can lose many digits. The exact trace norm explains the cancellation: its exponential base $(2+t+s)/2$ is larger than the information base $1+t/2$.

For orientation, high-precision evaluation gives the following values. They corroborate the proofs and are not used to establish them.

| $t$ | $n$ | $I_n(t)$, approximately |
|---:|---:|---:|
| $0.1122$ | $1$ | $-0.0590859989$ |
| $0.1122$ | $2$ | $-0.1191231011$ |
| $0.1122$ | $3$ | $-0.1801642616$ |
| $1/2$ | $1$ | $0.1480872392$ |
| $1/2$ | $10$ | $0.4288161123$ |
| $1/2$ | $30$ | $-98.9582175615$ |
| $1/2$ | $100$ | $-3.8858630258\times10^8$ |
| $0.9$ | $30$ | $-849.0992189223$ |

![Figure 1. Left: the globally constructed information for $t=1/2$ and the additive one-copy comparison, with a symmetric logarithmic vertical scale. Right: the normalized negative information approaching the proved leading coefficient for three fixed interior parameters. Values are illustrative high-precision evaluations; the proof is analytic.](figures/amplification.png)

The companion checks construct the original Kraus matrices and $J_t$ directly, verify the orthogonal block reduction symbolically, compare finite dense-matrix spectra with the series, and numerically compare spectra and traces at the rational-spectrum parameter $t=5/21$, where $s=19/21$. A series truncation bound does not by itself bound floating-point rounding. Full interval certification would additionally require outward-rounded arithmetic; the analytical sign certificate in Proposition P02 avoids that issue entirely.

## Appendix F. Full-rank realization and ambient finite windows

The next two constructions retain the earlier full-rank and finite-perturbation results. Their equation numbers are local to their respective subsections.

### F.1. Full-rank one-sector realization

Use the signed entropy \(S(R)=-\sum_i\lambda_i\log|\lambda_i|\) for a Hermitian matrix and \(0\log 0=0\). For a CPTP channel let \(J\) be its input-partially-transposed Choi matrix and set \(X=(\rho\otimes I)J\). The global temporal information on \(n\) independent copies is
\[
 I_n=n[S(\rho)+S(\mathcal E(\rho))]-S\bigl(\operatorname{Herm}(X^{\otimes n})\bigr).
\]
Here the Hermitian part is taken after forming the tensor product.

**Theorem.** For every \(k\ge2\) there is a family of channels on a \(2k\)-dimensional space with positive-definite standard Choi matrices, and full-rank inputs, for which
\[
 I_n\sim-\frac{-\log u}{4\log n}
              (1+\beta_0/k)^n,\qquad
 u=\frac{1}{2(p^2+(1-p)^2)}<1 .
\tag{1}
\]
Here \(p\in(0,1)\setminus\{1/2\}\) and \(0<\beta_0<(k-1)/(2k-1)\). In particular, full input rank and strict Choi positivity do not prevent all-copy exponential negative amplification. Already \(k=2\) yields a fixed full-rank process with positive one-copy information and negative information at sufficiently many copies.

### Construction in the physical interior

Split the input and output into two corresponding \(k\)-dimensional blocks, with projectors \(P_0,P_1\). For \(j=0,1\) let
\[
 |\phi_j\rangle=k^{-1/2}\sum_{a\text{ in block }j}|a,a\rangle,\quad
 \Phi_j=|\phi_j\rangle\langle\phi_j|,\quad
 C_{01}=|\phi_0\rangle\langle\phi_1|+|\phi_1\rangle\langle\phi_0|.
\]
For \(c=(k+\beta_0)/(2k^2-1)\), set
\[
 J=cI-(c+\beta_0)(\Phi_0+\Phi_1)-\beta_0 C_{01}.
\tag{2}
\]
Its output partial trace is \((2kc-(c+\beta_0)/k)I=I\), since the cross-block terms have zero output trace.

For complete positivity, inspect \(J^{\Gamma_A}\), where \(\Gamma_A\) is input transpose. On the two same-block tensor summands, \(\Phi_j^{\Gamma_A}\) is \(1/k\) times the swap. On the two cross-block summands \(C_{01}^{\Gamma_A}\) is \(1/k\) times the swap between them. These supports are orthogonal. Thus \(J^{\Gamma_A}\) has least eigenvalue \(c-(c+\beta_0)/k>0\) exactly under \(\beta_0<(k-1)/(2k-1)\). Equation (2) therefore gives a CPTP map strictly in the Choi-positive part of the trace-preserving affine space.

Set \(\rho=(p/k)P_0+((1-p)/k)P_1\). Its marginal at output is \(cI-(c+\beta_0)[pP_0+(1-p)P_1]/k^2\), which is also positive definite. Each basis block of \(\rho\otimes I\) leaves \(E=\operatorname{span}\{\phi_0,\phi_1\}\) and its orthogonal complement invariant. On \(E\) the product \(X=(\rho\otimes I)J\) equals
\[
 B=-\frac{\beta_0}{k}
   \begin{pmatrix}p&p\\1-p&1-p\end{pmatrix}.
\tag{3}
\]
It has rank one, trace \(-\beta_0/k\), and singular value
\(\sigma=(\beta_0/k)\sqrt{2(p^2+(1-p)^2)}>\beta_0/k\).
On the orthogonal complement \(X=c(\rho\otimes I)\) is positive definite. Its scalar eigenvalues have total mass \(1+\beta_0/k\).

### Transfer of the rank-one copy law

Write \(\beta=\beta_0/k\), \(A=1+\beta\), and \(p_j>0\) for the scalar entries on the complement. In a tensor word with \(k'\) rank-one blocks and scalar product \(p'\), the Hermitian part contributes the eigenvalues \(p'((-\beta)^{k'}\pm\sigma^{k'})/2\). This follows by representing the rank-one matrix in the span of its range and the range of its adjoint. For \(0\le x\le1\) the signed entropy contribution uses the identity
\[
 (1+x)\log(1+x)-(1-x)\log(1-x)
 =2x-\sum_{j\ge1}c_j x^{2j+1},\qquad c_j=\frac1{j(2j+1)},
\]
extended oddly. The binomial sum over the word gives the exact law from the earlier rank-one theorem,
\[
 I_n=1-\log 2+n\left[S(\rho)+S(\mathcal E(\rho))
                    +\sum_j p_j\log p_j-\beta\log\sigma\right]
                   -\frac12\sum_{j\ge1}c_j(A-\beta u^j)^n .
\tag{4}
\]
The bases approach \(A\) at rate \(u^j\). Comparing the terms of the normalized sum to a step at \(j=\log(n\beta/A)/(-\log u)\) gives its asymptotic \((-\log u)/(2\log n)\): the transition region has bounded width at each fixed error level, and \(\sum_{j\ge m}c_j\sim1/(2m)\). More directly, for any fixed \(0<\delta<1\), the terms with \(j\le(1-\delta)\log(n\beta/A)/(-\log u)\) are bounded by an exponentially small function of \(n^\delta\); above the \((1+\delta)\) threshold their factors uniformly tend to one by Bernoulli's inequality. The two tail sums bound the normalized sum and sending \(\delta\downarrow0\) yields (1). Thus this is a fixed full-rank process with an all-copy law, beyond finite-horizon continuity.

Take \(k=2,\ \beta_0=2/13,\ p=3/4\). Then \(c=4/13\), the least standard Choi eigenvalue is \(1/13\), the scalar entries are seven copies each of \(3/26\) and \(1/26\), \(\sigma=\sqrt5/26\), and \(u=4/5\). The output eigenvalues are two copies each of \(23/104,29/104\). The one-copy sign is positive by the explicit spectrum. The accompanying rational enclosure places it between \(0.19\) and \(0.20\). For a simple finite negative-copy certificate, bracket the linear bracket in (4) by \(4\), using \(S(\rho),S(\mathcal E(\rho))\le\log4\), \(\sum_jp_j\log p_j\le0\), \(\sigma>1/13\), and \(\log13<3\). The term \(j=1\) alone gives
\[
 I_{1000}\le 1+4000-\tfrac16(66/65)^{1000}<0,
\]
where \(\binom{1000}{10}/65^{10}>6(4001)\) certifies the last inequality.

### Minimum input dimension for this block mechanism

Suppose the state is full rank, the standard Choi matrix is positive definite, and \(X=B\oplus D\) in an orthogonal decomposition, with \(B\) a nonnormal \(2\times2\) rank-one block of negative trace and \(D\) positive definite Hermitian. Put \(P=\rho\otimes I\). The identity \(XP=PX^*\) makes the cross block of \(P\) solve \(BP_{12}=P_{12}D\). Since the spectra of \(B\) and \(D\) are disjoint, diagonalizing \(D\) shows \(P_{12}=0\). The restriction of \(P\) to the two-dimensional block cannot be scalar, as \(B=P J|_E\) would then be Hermitian. It therefore has two distinct eigenvalues of \(\rho\). Also \(J|_E=P_E^{-1}B\) is Hermitian of rank one and negative semidefinite: \(\operatorname{tr}(P_E J|_E)=\operatorname{tr} B<0\) with \(P_E>0\). Strict Choi positivity implies every unit product vector has strictly positive expectation against \(J\), by conjugation of the input factor under partial transpose. Each of the two eigenvectors of \(P_E\) must therefore lie in a \(\rho\)-eigenspace of input dimension at least two, since a one-dimensional input eigenspace only supplies product vectors. Hence input dimension is at least four, attained by this construction. This statement concerns the specified block form.

### Public comparisons and exact scope

The public one-copy counterexample work proves that negative values can persist for full-rank inputs and positive-definite Choi channels by finite-dimensional continuity. Such a result does not control the copy count with fixed perturbations. Equation (2) instead produces a continuous family in the physical interior whose exact algebraic structure gives (1) as \(n\) tends to infinity. The prior rank-one copy formula is used with attribution, and the specific physical realization and minimum dimension for this interior block mechanism are the contributions. The distinguished block constraint is exact, leaving open persistence under every perturbation in an ambient open neighborhood. Neither the sharp dimension-dependent worst-case rate over all channels nor an operational interpretation of the signed entropy is claimed. [Earlier public one-copy examples, Proposition 6.1](https://evidencepress.org/releases/negative-mutual-information-in-time/) [Wu et al., temporal mutual information](https://arxiv.org/html/2410.02137v1) [Parzygnat et al., virtual broadcasting](https://doi.org/10.1103/PhysRevLett.132.110203)

### F.2. Quantitative perturbation window

For a Hermitian matrix $R$ define the signed entropy $S_\pm(R)=-\sum_i\lambda_i\log|\lambda_i|$ with the continuous value at zero. A channel and input state define $X=(\rho\otimes I)J$, where $J$ is the input-partial transpose of the standard Choi matrix. The temporal information on $n$ independent copies is
\[
 I_n(X)=n[S(\rho)+S(\mathcal E(\rho))]
          -S_\pm(\operatorname{Herm}(X^{\otimes n})).
\]
All logarithms are natural and $\operatorname{Herm}(Y)=(Y+Y^\dagger)/2$.

Fix a full-rank process from the positive-Choi block construction with parameters $\beta>0$, $\sigma>\beta$ such that its distinguished block has rank one, trace $-\beta$, and singular value $\sigma$. All remaining blocks are positive scalar entries totaling $A=1+\beta$. Thus $M_0=\|X_0\|_1=A+\sigma$. The established copy law for this process gives constants $c_0>0$ and $n_0\ge2$ such that
\[
 I_n(X_0)\le-c_0\,A^n/\log n\qquad(n\ge n_0).
 \tag{1}
\]

**Result.** Write $\lambda=\log(M_0/A)>0$. For every $c>2$ there is $\delta_0>0$ such that for each $0<\delta<\delta_0$ and every physical process $X$ with $\|X-X_0\|_1\le\delta$, one has
\[
 I_n(X)\le-\frac{c_0}{2}\frac{A^n}{\log n},\qquad
 n_0\le n\le
  \left\lfloor\frac{\log(1/\delta)-c\log\log(1/\delta)}{\lambda}\right\rfloor.
 \tag{2}
\]
No exact block structure is required of the perturbed channel or input. If $I_1(X_0)>0$, then all sufficiently small such perturbations also have $I_1(X)>0$.

### A signed-entropy modulus

Let $U,V$ be Hermitian $N$ by $N$ matrices, $\|U\|_{\rm op},\|V\|_{\rm op}\le L$, with equal trace. If $\|U-V\|_1\le \varepsilon\le2LN$, then
\[
 |S_\pm(U)-S_\pm(V)|\le
       \varepsilon[2+\log(2LN/\varepsilon)] .
 \tag{3}
\]
For $f(x)=-x\log|x|$ on $[-1,1]$, and $s=|x-y|$, integration of its derivative on the interval between $x,y$ gives
\[
 |f(x)-f(y)|\le s[2+\log(2/s)].
\]
To see the bound, the integral of $-\log|t|$ over an interval of length $s$ is maximized by centering the interval at zero, where it is $s(1+\log(2/s))$. The integral of the constant part of the derivative is at most $s$. The statement extends across zero by continuity and local integrability. Order the eigenvalues of $U/L$ and $V/L$. The sum of their absolute coordinate differences is at most $\|U-V\|_1/L$ by the trace-norm eigenvalue perturbation inequality. Apply the scalar bound and Jensen's inequality, using the increasing concave function $s\mapsto s[2+\log(2/s)]$ over the range needed for the total. Rescaling contributes a multiple of the trace difference, which is zero. This proves (3). In particular (3) also bounds ordinary entropy differences for density matrices.

### Application to the physical tensors

Both physical marginals are partial traces of $X$, by the Choi identity and trace preservation:
$\operatorname{tr}_{\rm out}X=\rho$ and $\operatorname{tr}_{\rm in}X=\mathcal E(\rho)$. Partial trace contracts trace norm because its adjoint tensors by the identity, preserving operator norm. Therefore each marginal is within trace distance $\delta$ in the unhalved trace norm. Equation (3) with $L=1$ bounds the total marginal entropy change in $I_n$ by $2n\delta[2+\log(2d/\delta)]$.

Let $M=M_0+\delta$. The trace norm is multiplicative under tensor products, and the Hermitian part contracts it. The telescoping identity for tensor powers gives
\[
 \|\operatorname{Herm}(X^{\otimes n})-
           \operatorname{Herm}(X_0^{\otimes n})\|_1
       \le n\delta M^{n-1}.
\]
The two matrices have equal trace one, operator norm at most $M^n$, and dimension $(d^2)^n$. Applying (3) therefore bounds the signed entropy change by
\[
 n\delta M^{n-1}\left[2+\log\!\left(
              \frac{2M(d^2)^n}{n\delta}\right)\right].
 \tag{4}
\]
Take $H=\log(1/\delta)$. Uniformly for $n\le H/\lambda$, the sum of these bounds divided by $A^n/\log n$ is at most
\[
 C\,\delta(M_0/A)^n\,H^2\log H .
\]
Indeed $M/M_0=1+O(\delta)$, its $n$th power is bounded on this range, and the bracket in (4) is at most $C_1(n+H)$. At the upper endpoint of (2) the factor $\delta(M_0/A)^n$ is at most $H^{-c}$, and it is smaller at lower $n$. The displayed error tends to zero uniformly, proving (2) by (1). The positive one-copy assertion follows from (3) directly.

For the explicit dimension-four process with $\beta=1/13$, $\sigma=\sqrt5/26$, the leading window coefficient is $1/\log(1+\sqrt5/28)$. All compatible physical input/channel errors in a sufficiently small ordinary neighborhood are covered, since the map from the pair to $X$ is continuous. The proof gives a finite window growing logarithmically with the inverse perturbation. Its telescoping estimate includes the larger base $M_0>A$, so it gives no signed-entropy dominance for an arbitrary number of copies at a fixed nonzero perturbation. Establishing the fixed-neighborhood all-copy sign would require control of cancellations beyond trace-norm continuity.

### Comparison

Continuity of temporal information at one copy is known. The signed modulus provides an explicit joint error and copy-number estimate in the physical interior, rather than separate continuity neighborhoods for each fixed horizon. Sharp entropy continuity for positive states has different hypotheses; the estimate (3) derives the needed signed analogue directly.

- L. Mirsky, *Symmetric gauge functions and unitarily invariant norms*. [Quarterly Journal of Mathematics](https://doi.org/10.1093/qmath/11.1.50)
- K. M. R. Audenaert, *A sharp continuity estimate for the von Neumann entropy*. [Journal of Physics A](https://doi.org/10.1088/1751-8113/40/28/S18)
- J. Wu et al., original temporal mutual information setting. [Public author text](https://arxiv.org/html/2410.02137v1)

## Verification and limitations

The proofs, rather than finite numerical experiments, establish the quantified statements. The accompanying executable checks include rational sign and entropy enclosures, finite matrix diagnostics, and an exact statistical certificate. Floating-point matrix checks cover specified finite cases only. They are not formal proofs or a substitute for the uniform estimates. No external peer-review acceptance or Lean kernel verification is claimed.

The distinction between global grouped light-touch Lüders measurements and independently measured copies is essential [S7]. A grouped observable can cause collective disturbance; its correlation functional need not equal the product of independently collected single-copy correlations. All canonical-replication statements in this paper use the global Jordan assignment specified in Section 1.

A fixed ambient neighborhood with all-copy negative signed entropy remains an open question. The universal norm rate, strict-interior qubit activation, and fixed-channel entropy/statistical sequence do not resolve it by implication. Optimal information bounds over every channel of a prescribed dimension and a replacement temporal information measure are also outside the proved claims.

## References

**[S1]** James Fullwood and Arthur J. Parzygnat. *On Dynamical Measures of Quantum Information*. **Entropy** 27(4), 331 (2025). DOI: [10.3390/e27040331](https://doi.org/10.3390/e27040331). Source for the signed dynamical entropy, the anticommutator convention, and the original nonnegativity conjecture.

**[S2]** Zhen Wu, Arthur J. Parzygnat, Vlatko Vedral, and James Fullwood. *Quantum mutual information in time*. **New Journal of Physics** 27, 064504 (2025). DOI: [10.1088/1367-2630/adde7d](https://doi.org/10.1088/1367-2630/adde7d). [Inspected author version, arXiv:2410.02137v1](https://arxiv.org/html/2410.02137v1). Direct published comparison for the temporal information quantity and signed-entropy properties; the accessible author version supplies the full-text evidence used here.

**[S3]** James Fullwood and Boyu Yang. *On the entropy of a pseudo-density matrix*. [arXiv:2608.28946v1](https://arxiv.org/abs/2608.28946v1) (2026). Preprint. The qubit-input subadditivity result is background only; the proofs in the present manuscript do not require it.

**[S4]** Anonymous. *Negative mutual information in time in the smallest dimensions*. Evidence Press, version 0.1.0-candidate (2026). DOI: [10.5281/zenodo.24269629](https://doi.org/10.5281/zenodo.24269629). [Research release and evidence package](https://evidencepress.org/releases/negative-mutual-information-in-time/). The manuscript is dated 15 November 2026 and the release page 16 November 2026. This unrefereed source supplies the coherent erasure channel, its one-copy analysis, minimal-dimensional results, and the explicitly open many-copy question.

**[S5]** Arthur J. Parzygnat, James Fullwood, Francesco Buscemi, and Giulio Chiribella. *Virtual Quantum Broadcasting*. **Physical Review Letters** 132, 110203 (2024). DOI: [10.1103/PhysRevLett.132.110203](https://doi.org/10.1103/PhysRevLett.132.110203). Structural comparison for the canonical virtual broadcasting map and its connection with quantum states over time; not a prior result about the exponential entropy law proved here.

**[S6]** The Omega Institute. *Subadditivity of the entropy of quantum states over time*. Research dossier (2026). [Dossier and stated verification scope](https://www.trureturing.org/research/fullwood-parzygnat-2025-states-over-time-subadditivity/). Source of the earlier five-dimensional Werner–Holevo counterexample. It is cited for that prior result, not as a claim that the minimum-dimension problem remains open.

**[S7]** James Fullwood and Arthur J. Parzygnat. *Operator representation of spatiotemporal quantum correlations*. [arXiv:2405.17555v3](https://arxiv.org/html/2405.17555v3) (2026 version). Theorem 5.4 and Remark 2.7 specify the light-touch observable representation and the dependence of sequential correlations on the measurement instrument.


**[R1]** Dan Wang, Wei Chen, Sei Zhen Khong, and Li Qiu. *On the Phases of a Complex Matrix*. **Linear Algebra and its Applications** 593, 152–179 (2020). DOI: [10.1016/j.laa.2020.01.035](https://doi.org/10.1016/j.laa.2020.01.035). [Author manuscript](https://arxiv.org/pdf/1904.07211). Sectorial congruences and Kronecker-product phase addition are prior tools used in Part A.

**[R2]** Yunlong Xiao, Xiangjing Liu, and Zhenhuan Liu. *No Practical Quantum Broadcasting: Even Virtually*. **Physical Review Letters** 135, 090202 (2025). DOI: [10.1103/z2pr-zbwl](https://doi.org/10.1103/z2pr-zbwl). [Author manuscript](https://arxiv.org/pdf/2503.16380). This studies universal virtual-broadcasting maps and their operational overhead, a different task from the fixed-channel entropy promise in Part D.

**[R3]** Yunlong Xiao, Xiangjing Liu, and Zhenhuan Liu. *No practical quantum broadcasting: General framework*. **Physical Review Research** 7, 033194 (2025). DOI: [10.1103/8g6j-w7ld](https://doi.org/10.1103/8g6j-w7ld). [Publisher text](https://journals.aps.org/prresearch/pdf/10.1103/8g6j-w7ld). Sections V and VI specify the universal map and decomposition tasks used in our comparison.

**[R4]** Minjeong Song and Arthur J. Parzygnat. *Bipartite quantum states admitting a causal explanation*. **AVS Quantum Science** 7, 045002 (2025). DOI: [10.1116/5.0303300](https://doi.org/10.1116/5.0303300). [Inspected author text](https://arxiv.org/html/2507.14278v3). The Lyapunov construction in Proposition III.4 and Eq. (23), the separable realization in Theorem III.7, and the PPT statement in Corollary III.12 are prior results; Part A applies replication criteria to these known realizations.

**[R5]** Minjeong Song, Varun Narasimhachar, Bartosz Regula, Thomas J. Elliott, and Mile Gu. *Causal Classification of Spatiotemporal Quantum Correlations*. **Physical Review Letters** 133, 110202 (2024). DOI: [10.1103/PhysRevLett.133.110202](https://doi.org/10.1103/PhysRevLett.133.110202). [Accepted manuscript](https://pure.manchester.ac.uk/ws/portalfiles/portal/344891208/aam.pdf). This supplies the causal-compatibility context, not the entropy critical-window theorem.

**[R6]** Matt Hoogsteder-Riera. *The cone of states over time: exact tests and convergent two-sided hierarchies*. [arXiv:2611.18001v1](https://arxiv.org/abs/2611.18001v1) (2026), preprint. [Inspected author-hosted PDF](https://borowiecki.dev/pdf/2611.18001). The convex-cone membership and hierarchy question differs both from single-realization compatibility and from replication of a fixed process.

**[R7]** Matt Hoogsteder-Riera. *Membership in the cone of quantum states over time is NP-hard*. [arXiv:2610.34972v2](https://arxiv.org/abs/2610.34972v2) (2026), preprint. [Inspected author-hosted PDF](https://borowiecki.dev/pdf/2610.34972). The computational lower bound concerns membership in the convex cone generated by temporal realizations, rather than the single-realization generating set or our fixed-channel estimation family.

**[R8]** Martin Áron Juhász and Mihály Weiner. *Schatten norms and determinants of linear combinations of matrix tensor powers via virtual representations*. [arXiv:2609.04341v1](https://arxiv.org/abs/2609.04341v1) (3 September 2026), preprint. [Inspected complete author PDF](https://arxiv.org/pdf/2609.04341v1). Theorem 2.1, Corollary 2.3, Theorem 4.1 and Theorem 7.1 provide general finite-copy reductions which include the matrices studied here. Section 9 distinguishes this computational compression from a single-letter asymptotic formula. Our rate proof is an elementary auxiliary argument; the general representation-theoretic computation is not claimed as new.

**[R9]** L. Mirsky. *Symmetric gauge functions and unitarily invariant norms*. **The Quarterly Journal of Mathematics** 11(1), 50–59 (1960). DOI: [10.1093/qmath/11.1.50](https://doi.org/10.1093/qmath/11.1.50). Background for the eigenvalue perturbation inequality used in Appendix F.

**[R10]** Koenraad M. R. Audenaert. *A sharp continuity estimate for the von Neumann entropy*. **Journal of Physics A: Mathematical and Theoretical** 40, 8127–8136 (2007). DOI: [10.1088/1751-8113/40/28/S18](https://doi.org/10.1088/1751-8113/40/28/S18). A positive-state continuity comparison; Appendix F derives the signed modulus needed here directly.
