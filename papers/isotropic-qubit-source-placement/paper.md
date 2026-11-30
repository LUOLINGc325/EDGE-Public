# Task-dependent placement of entanglement sources

Sharp operational guarantees, lossless phase twirling, and exact optimization

# Abstract

The existence of surviving entanglement does not determine the best location of its source. We study a single use of two fixed qubit links, allowing an arbitrary two-qubit source state. When one link is depolarizing and the other is an arbitrary qubit channel, we prove a spectral majorization relation between the adjoint Bell operators of the three source placements. For raw fully entangled fraction, the forward endpoint strictly outperforms the junction precisely when the second channel is nonunital and the depolarizing link is nontrivial. For depolarization paired with any phase-covariant qubit channel, a determinant interpolation identity reduces global negativity optimization over all inputs to one scalar radical equation with an attaining source. In the amplitude-damping subfamily, an explicit critical curve completely determines the negativity-optimal placement. In its endpoint-advantage region, the sets of obtainable states are nevertheless incomparable even after deterministic local operations and classical communication: the endpoint wins a global negativity test, while a junction output exceeds the concurrence of every endpoint output. We further solve the joint source and deterministic-LOCC teleportation optimization for the complete phase-covariant class through two scalar algebraic problems, with a closed damping formula and an attaining one-way protocol. A saturable spectral contraction bound and an explicit neighbourhood of arbitrary CPTP channel pairs quantify stability. Exact rational examples and independently reconstructed positive-semidefinite certificates make the separations reproducible. These statements concern single-use source architectures, not asymptotic capacity, postselected success branches, or a reversal of the known feasibility-ordering theorem.


We additionally establish a sharp quantitative guarantee for an arbitrary unital qubit link paired with any second qubit channel. With $\Delta=F^*-1/2$, the forward endpoint obeys $\Delta_E\le2\Delta_M$, the reverse endpoint obeys $\Delta_R\le\Delta_M$, and the constant two against the better endpoint cannot be improved, even when both Choi matrices are positive definite. The forward negativity comparison has the same sharp constant. The sharpness family has vanishing absolute quantum advantages; the theorem concerns the worst relative loss. Separately, a phase-dependent determinant identity extends global alignment to all X-form completely positive qubit maps. After a specified unitary normalization, deleting the conjugate-coherence coefficient preserves all six globally optimized negativity and deterministic-LOCC singlet-fraction values for the three source placements. This class includes every unital and every generalized extreme qubit channel up to input and output unitaries. The new results use, and explicitly attribute, the existing Choi transfer, local filtering, and fixed-state/one-sided optimization theorems.

**Reading route.** Sections 1–9 and Appendices A–B provide the exact optimization and resource-set foundations. Appendix C proves the lossless twirling theorem, including arbitrary complex source phases and singular boundaries. Appendix D proves the operational guarantees, the global sharpness limits, and their strictly positive Choi perturbations. None of these statements is an arbitrary-pair channel formula, an asymptotic-capacity theorem, or a solution of the separate PPT-relaxation conjecture of [1].

# 1. Question, model, and contribution boundary

A line contains two prescribed qubit channels. A source can be at their junction or at either end. The junction is called the **midpoint** below only to match the source-placement literature; equal geometric lengths are not assumed. Each channel is used once, no operation is inserted between sequential links, and the source may prepare any two-qubit density operator. A channel means a completely positive trace-preserving linear map on complex two-by-two matrices.

Let


$$
\mathcal D_q(X)=qX+\frac{1-q}{2}\operatorname{Tr}(X)I,
\qquad 0\le q\le1,
\qquad a=\frac{1+q}{2},\quad b=\frac{1-q}{2}.
\tag{1}
$$


For a second channel $\Phi$, compare


$$
\mathcal M=\mathcal D_q\otimes\Phi,
\qquad
\mathcal E=\operatorname{id}\otimes(\Phi\circ\mathcal D_q),
\qquad
\mathcal R=\operatorname{id}\otimes(\mathcal D_q\circ\Phi).
\tag{2}
$$


Interchanging the output-party names in the reverse-endpoint description is immaterial. These are fixed mathematical channel maps; no reciprocity property of a physical link is inferred.

For a state $\rho$, use negativity, concurrence, and fully entangled fraction in the conventions


$$
N(\rho)=\frac{\|\rho^\Gamma\|_1-1}{2},
\qquad
f(\rho)=\max_{|\Omega\rangle\ \text{maximally entangled}}
\langle\Omega|\rho|\Omega\rangle.
\tag{3}
$$


Here $\Gamma$ transposes the second qubit in the computational basis. Concurrence is the convex roof of $2|u_{00}u_{11}-u_{01}u_{10}|$ on normalized pure states. Write $n_{\mathcal A}=\max_\rho N(\mathcal A(\rho))$ and $F_{\mathcal A}=\max_\rho f(\mathcal A(\rho))$. The latter is a **raw** fully entangled fraction: arbitrary output local unitaries are included in $f$, but general output filtering is not part of this definition. All source maxima include mixed states and arbitrary Schmidt bases.

Masajada, Fellous-Asiani and Streltsov [1] introduced this source-placement comparison, studied entanglement-annihilating channels and a PPT relaxation, and numerically identified useful input families. Gonzalez [2] proved the qualitative all-qubit implication: if an endpoint can preserve some entanglement, the midpoint can preserve some entanglement. We do not re-prove that result as a new contribution. The stronger Choi-input SDP inequality in [1, Numerical Conjecture 6] is also a different question and is not settled here.

Our contribution is the conjunction of a universal architecture-specific spectral law (Theorem 1), an exact quantitative global optimization theorem for a whole phase-covariant class (Theorem 2), a complete damping phase diagram (Theorem 4), and a two-way obstruction between **all-source attainable sets** under deterministic local postprocessing (Theorem 5). The known endpoint singlet-fraction theory [3], concurrence factorization [4], and negativity/concurrence order disagreement for individual states [5] are ingredients or precedents, not new claims. The zero/nonzero part of local-noise theory also has substantial prior literature [6,7,11]. Nonmaximal-source advantages under damping are also established [12]. Appendix A supplies joint source-and-TP-LOCC optimization; Appendix B quantifies spectral and generic-channel stability. The imported arbitrary-state LOCC optimization [9] remains a known ingredient.

# 2. Finite-dimensional preliminaries

Put $|\Omega\rangle=(|00\rangle+|11\rangle)/\sqrt2$ and $\omega=|\Omega\rangle\langle\Omega|$. The normalized Choi state is $J(\Lambda)=(\operatorname{id}\otimes\Lambda)(\omega)$. Its unnormalized version is $2J(\Lambda)$; the distinction matters in the independent SDP certificate. The adjoint is with respect to the Hilbert-Schmidt inner product. Matrix units are $E_{ij}=|i\rangle\langle j|$.

**Lemma 1 (one negative eigenvalue).** The partial transpose of a two-qubit state has at most one strictly negative eigenvalue. Consequently, for $n>0$, if $\det(\rho^\Gamma+nI)\ge0$, then $\rho^\Gamma+nI\succeq0$.

**Proof.** Every two-dimensional complex subspace of $\mathbb C^2\otimes\mathbb C^2$ contains a nonzero product vector. Identify vectors with two-by-two coefficient matrices. If either of two independent spanning matrices is singular, this is immediate. Otherwise the degree-two polynomial $\det(A+zB)$ has a complex root; the corresponding nonzero singular matrix has rank one. If two negative eigenvectors of $\rho^\Gamma$ existed, their span would contain a product vector $u\otimes v$ with negative expectation. But


$$
\langle u\otimes v|\rho^\Gamma|u\otimes v\rangle
=\langle u\otimes\bar v|\rho|u\otimes\bar v\rangle\ge0.
$$


For the second assertion, the other three eigenvalues become strictly positive after adding $nI$. A nonnegative determinant forces the remaining eigenvalue to be nonnegative. The condition $n>0$ is essential. $\square$

**Lemma 2 (source reduction for convex objectives).** Negativity and concurrence are convex and invariant under local unitaries. Their maxima after a fixed channel can be sought on pure source states.

**Proof.** Convexity of negativity follows from the triangle inequality for the trace norm; concurrence is a convex roof. If a mixed source is decomposed into pure sources, its output objective cannot exceed the largest value in that decomposition. Compactness and continuity give existence of the maxima. Local-unitary invariance follows respectively from the spectrum of the partial transpose and the determinant definition with its convex-roof extension. $\square$

We will also use the following known concurrence facts, with elementary proofs recorded to specify the exact dependency.

**Lemma 3 (homogeneous filtering and one-sided factorization [4]).** Extend concurrence homogeneously to positive operators. For any two-by-two matrices $A,B$,


$$
C((A\otimes B)\rho(A\otimes B)^\dagger)
=|\det A\det B|\,C(\rho).
\tag{4}
$$


For any qubit channel $\Lambda$ and pure normalized $\psi$,


$$
C((\operatorname{id}\otimes\Lambda)(\psi))
=C(J(\Lambda))C(\psi),
\qquad
\max_\rho C((\operatorname{id}\otimes\Lambda)(\rho))=C(J(\Lambda)).
\tag{5}
$$


**Proof.** For invertible filters, the correspondence between all pure decompositions before and after filtering is bijective, and each pure determinant is multiplied by $\det A\det B$. Taking infima gives (4). A singular local filter gives a product-supported output, of zero concurrence, so the same formula holds. Write any two-qubit pure state as $(A\otimes I)|\Omega\rangle$; normalization gives $C(\psi)=|\det A|$. The local filter commutes with the channel on the other qubit, proving the first identity in (5). Convexity, $C(\psi)\le1$, and the Bell input prove the maximum. This is the standard factorization law, included with attribution rather than claimed as a new result. $\square$

**Lemma 4 (monotone obstruction under deterministic local processing).** Negativity and concurrence cannot increase under a trace-preserving separable operation with two-qubit input and output, and in particular cannot increase under deterministic LOCC. The same inequalities hold in the closure of such operations.

**Proof.** Write a separable operation with product Kraus operators $A_i\otimes B_i$ satisfying
$\sum_i A_i^\dagger A_i\otimes B_i^\dagger B_i=I_4$.
Conjugating the map by partial transposition replaces each $B_i$ by $\bar B_i$ and gives another CPTP map. Trace-norm contraction on Hermitian operators follows from their positive and negative parts and the triangle inequality, proving the negativity assertion. For concurrence, convexity and (4) give an upper bound $C(\rho)\sum_i|\det A_i\det B_i|$. The two-by-two inequality $|\det A|\le\operatorname{Tr}(A^\dagger A)/2$ and the trace of the completeness relation show that this sum is at most one. Finite-round LOCC, including local ancillas subsequently discarded, has such a product-Kraus description. Continuity extends the bounds to its closure. This is deterministic processing; a normalized successful branch alone is not covered. $\square$

**Lemma 5 (one-coherence X states).** For a positive, trace-one matrix


$$
\rho=\begin{pmatrix}d_0&0&0&z\\0&d_1&0&0\\0&0&d_2&0\\\bar z&0&0&d_3\end{pmatrix},
\qquad
C(\rho)=2[|z|-\sqrt{d_1d_2}]_+.
\tag{6}
$$


**Proof.** For any pure decomposition, the triangle inequality for pure determinants, followed by Cauchy-Schwarz, gives the stated lower bound. A local phase makes $z\ge0$. If $z\ge\sqrt{d_1d_2}$ and $z>0$, replace $d_3$ by $z^2/d_0\le d_3$. The resulting unnormalized X matrix is the average of the four vectors with amplitudes
$(\sqrt{d_0},e^{i\theta}\sqrt{d_1},e^{-i\theta}\sqrt{d_2},z/\sqrt{d_0})$, with $\theta=0,\pi/2,\pi,3\pi/2$.
Their concurrence sum is $2(z-\sqrt{d_1d_2})$; the leftover diagonal part is separable. If $0< z\le\sqrt{d_1d_2}$, also replace $d_2$ by $z^2/d_1\le d_2$. The four corresponding vectors have determinant zero, and the remaining diagonal part is separable. The case $z=0$ is diagonal. These constructions attain the lower bound. $\square$

# 3. A universal spectral law for source placement

Define the normalized adjoint Bell operator


$$
A=(\operatorname{id}\otimes\Phi^*)(\omega).
\tag{7}
$$


It is positive with trace one and has $\operatorname{Tr}_A A=I/2$, because $\Phi^*$ is unital. Its other marginal is $\operatorname{Tr}_B A=\Phi(I)^T/2$. Thus, in a Pauli expansion,


$$
A=\frac14\left(I\otimes I+\mathbf v\cdot\boldsymbol\sigma\otimes I+
\sum_{i,j=1}^3T_{ij}\sigma_i\otimes\sigma_j\right),
\tag{8}
$$


where all coefficients are real and $\mathbf v=0$ exactly when $\Phi$ is unital.

**Theorem 1 (architecture majorization and exact strictness).** For every qubit CPTP map $\Phi$ and $0\le q\le1$, put


$$
H_E=(\operatorname{id}\otimes\mathcal D_q)(A),
\qquad H_M=qA+\frac{1-q}{4}I_4,
\qquad H_R=H_M.
\tag{9}
$$


Then $F_{\mathcal E}=\lambda_{\max}(H_E)$, $F_{\mathcal M}=\lambda_{\max}(H_M)$, and $F_{\mathcal R}=\lambda_{\max}(H_R)$. In decreasing order, the entire spectrum obeys


$$
\lambda(H_M)\prec\lambda(H_E).
\tag{10}
$$


For $0\le q<1$, $F_{\mathcal E}>F_{\mathcal M}=F_{\mathcal R}$ if and only if $\Phi$ is nonunital. If $q=1$, all three values coincide. Every maximum is attained by a top eigenvector of its operator in (9).

**Proof.** For a fixed Bell target, maximizing its output expectation over all source states is maximizing the expectation of its adjoint image, hence taking its largest eigenvalue. Every maximally entangled target is $(U\otimes I)\omega(U^\dagger\otimes I)$. In the endpoint cases this $U$ commutes with the identity link; in the midpoint case it passes through the depolarizing map by covariance. The resulting adjoint operators are unitarily conjugate, so optimizing the target adds no further eigenvalue optimization. Taking adjoints in the correct order gives (9); in the reverse case use $(\operatorname{id}\otimes\mathcal D_q)(\omega)=q\omega+(1-q)I_4/4$ and the unitality of $\Phi^*$.

Let $S(X)=(\sigma_y\otimes\sigma_y)\bar X(\sigma_y\otimes\sigma_y)$ be global spin flip. This is an antiunitary conjugation, so it preserves eigenvalues. It reverses each one-site Pauli coefficient and preserves each two-site coefficient. From (8),


$$
H_E=\frac14(I+\mathbf v\cdot\boldsymbol\sigma\otimes I+q\sum T_{ij}\sigma_i\otimes\sigma_j),
$$


and the decisive identity is


$$
H_M=\frac{1+q}{2}H_E+\frac{1-q}{2}S(H_E).
\tag{11}
$$


The variational characterization of the sum of the largest $k$ eigenvalues as $\max_P\operatorname{Tr}(PX)$ over rank-$k$ orthogonal projections makes that sum convex. Apply it to (11), whose summands have the same spectrum. All four eigenvalue sums agree at $k=4$ because the traces are one; this proves (10).

If $q<1$, both coefficients in (11) are positive. Equality of the largest eigenvalue requires a common top eigenvector of $H_E$ and $S(H_E)$, with the same eigenvalue. But


$$
H_E-S(H_E)=\frac12\mathbf v\cdot\boldsymbol\sigma\otimes I
\tag{12}
$$


is invertible whenever $\mathbf v\ne0$, since $(\mathbf v\cdot\boldsymbol\sigma)^2=|\mathbf v|^2I$. Equality is impossible in that case. If $\mathbf v=0$, the two operators are identical. $\square$

The majorization in (10) concerns adjoint objective operators, not all output states. Spin flip is used as a spectral identity; no implementation of an antiunitary channel is proposed. Only the largest-eigenvalue inequality has been shown to be strict; individual other Ky Fan inequalities need not be strict.

# 4. Exact global negativity for phase-covariant noise

After removal of an irrelevant phase, a phase-covariant qubit channel has the form


$$
\begin{aligned}
\Phi(E_{00})&=(1-\alpha)E_{00}+\alpha E_{11},\\
\Phi(E_{11})&=\beta E_{00}+(1-\beta)E_{11},\\
\Phi(E_{01})&=\kappa E_{01},\qquad \Phi(E_{10})=\kappa E_{10},
\end{aligned}
\tag{13}
$$


with


$$
0\le\alpha,\beta\le1,\qquad \kappa\ge0,
\qquad \kappa^2\le(1-\alpha)(1-\beta).
\tag{14}
$$


The last conditions are exactly positivity of its Choi matrix. They include biased thermal relaxation and additional dephasing; no Markov semigroup assumption is required.

Set


$$
r_0=a\alpha,\quad r_1=b(1-\beta),\quad
t_0=b(1-\alpha),\quad t_1=a\beta,\quad k=q\kappa,
$$



$$
h(n)=\sqrt{(n+r_0)(n+t_1)}+
\sqrt{(n+r_1)(n+t_0)},\qquad n\ge0.
\tag{15}
$$


**Theorem 2 (all-input negativity and attaining source).** For the entire parameter range (14),


$$
n_{\mathcal M}=\begin{cases}
0,&k\le h(0),\\
\text{the unique positive }n\text{ with }h(n)=k,&k>h(0).
\end{cases}
\tag{16}
$$


In the positive case, an optimal source is $|\psi_c\rangle=\sqrt{1-c}|00\rangle+\sqrt c|11\rangle$, where


$$
c=\frac{\sqrt{(n+r_0)(n+t_0)}}
{\sqrt{(n+r_0)(n+t_0)}+\sqrt{(n+r_1)(n+t_1)}}.
\tag{17}
$$


In particular, the exact zero-negativity frontier is


$$
q\kappa\le a\sqrt{\alpha\beta}
+b\sqrt{(1-\alpha)(1-\beta)}.
\tag{18}
$$


**Proof: reduction of every Schmidt basis.** By Lemma 2 it suffices to consider pure inputs. Write a pure vector as $u\otimes|0\rangle+v\otimes|1\rangle$. A unitary on the first qubit makes $v=z|1\rangle$, $z\ge0$; this preserves the output objective by depolarizing covariance. Remaining diagonal phases on the first and second qubits, and an overall phase, make the components of $u$ nonnegative. Phase covariance of (13) justifies the second-qubit phase. Thus every pure source is equivalent for negativity to


$$
x|00\rangle+y|10\rangle+z|11\rangle,
\qquad x,y,z\ge0,\quad x^2+y^2+z^2=1.
\tag{19}
$$


Put $c=z^2$, $w=y^2$, so $x^2=1-c-w$ and $0\le w\le1-c$. Define
$d_0=(1-\alpha)(1-c)+\beta c$ and $d_1=\alpha(1-c)+(1-\beta)c$.
The shifted partial transpose is the real symmetric matrix


$$
M=\begin{pmatrix}
n+q(1-\alpha)x^2+bd_0&b\kappa yz&q(1-\alpha)xy&0\\
b\kappa yz&n+q\alpha x^2+bd_1&q\kappa xz&q\alpha xy\\
q(1-\alpha)xy&q\kappa xz&n+q[(1-\alpha)y^2+\beta c]+bd_0&a\kappa yz\\
0&q\alpha xy&a\kappa yz&n+q[\alpha y^2+(1-\beta)c]+bd_1
\end{pmatrix}.
\tag{20}
$$


The determinant is quadratic in $w$. Its quadratic coefficient is


$$
C_2(c)=c^2[q^2\alpha\beta-a^2\kappa^2]
[q^2(1-\alpha)(1-\beta)-b^2\kappa^2].
\tag{21}
$$


For a checkable full identity, set


$$
\begin{aligned}
p_0&=a(1-\alpha)(1-c)+b\beta c,\\
p_1&=b\alpha(1-c)+a(1-\beta)c,\\
r(c)&=r_0(1-c)+r_1c,\quad t(c)=t_0(1-c)+t_1c,\\
D_0&=(n+p_0)(n+p_1)((n+r(c))(n+t(c))-k^2c(1-c)),\\
d&=d_0d_1-\kappa^2c(1-c),\\
D_P&=(n^2+an+a^2d)(n^2+bn+b^2d).
\end{aligned}
$$


Direct determinant expansion, equivalently multiplying both sides by $1-c$ and comparing polynomial coefficients, gives for $c<1$


$$
\det M=\frac{1-c-w}{1-c}D_0+
\frac{w}{1-c}D_P-C_2(c)w(1-c-w).
\tag{22}
$$


All ingredients of this identity are displayed; exact symbolic checking is supplied independently. When $c=1$, only $w=0$ is possible.

If $q\le1/3$, the map $T\circ\mathcal D_q$ is CP: its unnormalized Choi matrix is $q\,\mathrm{SWAP}+bI$ with smallest eigenvalue $b-q\ge0$. If $\kappa^2\le\alpha\beta$, the explicit Choi matrix of $T\circ\Phi$ is positive. Either case forces positive partial transpose and zero negativity, and also implies $k\le h(0)$ directly from (14).

In the remaining case $q>1/3$ and $\kappa^2>\alpha\beta$, one has $a\ge q>b$. The first bracket in (21) is negative; by (14) the second is nonnegative. Hence $C_2\le0$, so (22) bounds the determinant below by the chord of its two endpoint values. The endpoint $w=1-c$ is a product input. For $n>0$ its shifted output is positive definite. Therefore, a shift that works for every aligned input $w=0$ gives $\det M\ge0$ for every input. Lemma 1 then gives positivity of every shifted partial transpose. This is an all-input proof, not an inference from a parameter grid.

**Proof: exact scalar optimization.** For an aligned source, only the two-by-two block


$$
\begin{pmatrix}r(c)&k\sqrt{c(1-c)}\\k\sqrt{c(1-c)}&t(c)\end{pmatrix}
\tag{23}
$$


can be negative. A shift $n\ge0$ bounds all such blocks exactly when
$(n+r(c))(n+t(c))\ge k^2c(1-c)$ for every $c$. For $0< c<1$, division by $c(1-c)$ gives


$$
A_0\frac{1-c}{c}+A_1\frac{c}{1-c}
+(n+r_0)(n+t_1)+(n+r_1)(n+t_0),
$$


where $A_0=(n+r_0)(n+t_0)$ and $A_1=(n+r_1)(n+t_1)$. The elementary inequality $A_0/u+A_1u\ge2\sqrt{A_0A_1}$ shows that this minimum is $h(n)^2$. For $n>0$ equality occurs at (17). The function $h$ is continuous, strictly increasing and unbounded on $[0,\infty)$, which proves the unique positive branch, its attainment, and (18). If $k\le h(0)$, every positive shift is valid; taking $n\downarrow0$ proves zero negativity without using an invalid zero-shift determinant inference. $\square$

The frontier (18) may be obtainable from earlier entanglement-annihilation methods [6,7,11]. The quantitative content here is the global maximum and attaining source for every permitted parameter, supported by the interpolation mechanism. We do not claim the qualitative frontier alone as a wholly new result.

# 5. Endpoint optimization and exact damping formulas

For completeness, we establish the all-input endpoint optimization used below.

**Lemma 6 (phase-covariant endpoint optimum).** For the channel (13),


$$
\max_\rho N((\operatorname{id}\otimes\Phi)(\rho))
=\frac{[\kappa^2-\alpha\beta]_+}{\alpha+\beta+2\kappa},
\tag{24}
$$


with value zero when the denominator is zero. In the positive regime an attaining source has $c=(\alpha+\kappa)/(\alpha+\beta+2\kappa)$.

**Proof.** For a fixed marginal $\eta$ on the transmitted qubit, all its purifications are related by an isometry on the reference, so the output negativity has a well-defined value $g(\eta)$. It is concave in $\eta$. Indeed, for $\eta=\sum p_i\eta_i$, a local instrument on a purification of $\eta$ realizes the ensemble of purifications of $\eta_i$; on the support, its transposed Kraus matrices can be chosen as $K_i^T=\sqrt{p_i}\eta^{-1/2}\eta_i^{1/2}$. Their completeness follows from $\sum p_i\eta_i=\eta$, with a zero-probability complementary Kraus operator if necessary. The instrument commutes with the channel on the other qubit. Average negativity monotonicity, proved by applying trace-norm contraction to the instrument with its classical outcome retained, gives $g(\eta)\ge\sum p_i g(\eta_i)$.

Phase covariance makes $g(Z\eta Z)=g(\eta)$. Concavity therefore gives $g((\eta+Z\eta Z)/2)\ge g(\eta)$, so a diagonal marginal, hence an aligned Schmidt input, is optimal. Its possibly negative block has entries $\alpha(1-c),\beta c,\kappa\sqrt{c(1-c)}$. For a shift $n$, the determinant divided by $c(1-c)$ has minimum
$(\sqrt{n(n+\alpha+\beta)+\alpha\beta}+n)^2$ in the equivalent two-term minimization, or, more directly, the tangency condition is
$\kappa^2=\alpha\beta+n(\alpha+\beta+2\kappa)$.
This yields (24); substitution at the displayed $c$ makes the shifted determinant zero and makes it nonnegative for every $c$. The zero branch follows from $\kappa^2\le\alpha\beta$. $\square$

Now let $\Phi=\mathcal A_s$ be amplitude damping with survival probability $s\in[0,1]$ and Kraus operators


$$
A_0=\begin{pmatrix}1&0\\0&\sqrt s\end{pmatrix},\qquad
A_1=\begin{pmatrix}0&\sqrt{1-s}\\0&0\end{pmatrix}.
\tag{25}
$$


**Theorem 3 (three exact negativity optima).** Define $D=1-qs+2q\sqrt s$. Then


$$
n_E=\frac{[s(q^2-b+sab)]_+}{D},\qquad
n_R=\frac{[a(qs-b)]_+}{D},\qquad n_E\ge n_R.
\tag{26}
$$


If $q\le1/3$ or $s=0$, $n_M=0$. Otherwise set


$$
T=sa(q-b),\quad L=sa(q-bs),\quad B=q(1-s),
\quad S=BT+2bL,\quad G=T^2+bBT+b^2L.
$$


Then


$$
n_M=\frac{T^2}{S+2\sqrt{LG}},\qquad
c_M=\frac{T-Bn_M}{2L}\in(0,1/2].
\tag{27}
$$


In the positive endpoint branches, attaining excited-source probabilities are


$$
c_E=\frac{sb+q\sqrt s}{D},\qquad
c_R=\frac{b+q\sqrt s}{D}.
\tag{28}
$$


**Proof.** The forward composite has $(\alpha,\beta,\kappa)=(sb,1-sa,q\sqrt s)$; the reverse has $(b,a-qs,q\sqrt s)$. Lemma 6 gives (26) and (28). The numerator before positive parts differs by $ab(1-s)^2\ge0$, so the forward endpoint dominates the reverse for negativity.

For the midpoint, specialize Theorem 2 to $(\alpha,\beta,\kappa)=(0,1-s,\sqrt s)$. The shifted determinant of (23) is


$$
L c^2+(Bn-T)c+n(n+b).
\tag{29}
$$


In the positive regime $L,T>0$ and $T\le L$. Its optimal shift makes a double root:


$$
(T-Bn)^2=4L n(n+b),\qquad c=(T-Bn)/(2L).
\tag{30}
$$


Rationalizing the relevant root gives (27), using
$(BT+2bL)^2-4L(T^2+bBT+b^2L)=(B^2-4L)T^2$.
The formula avoids division by $B^2-4L$, which may vanish. Its positive denominator is strictly greater than $BT$ when $B>0$, so $T-Bn>0$; together with $T\le L$ this gives the stated source interval. At that source the shifted determinant vanishes, while at any other source it equals $L(c-c_M)^2$. The global theorem completes the proof. $\square$

At $q=1$, all three placements reduce to a single damping channel and
$n=s/(1-s+2\sqrt s)$. At $s=1$, all reduce to a depolarizing channel and
$n=[3q-1]_+/4$. These boundary statements include the zero cases.

# 6. A complete negativity source-location phase diagram

Put $r=\sqrt s$ and define


$$
\begin{aligned}
P(q,r)={}&4q^3(r-2)^2-4q^2(r^2-3r+2)\\
&+q(r^4-2r^2-4r+1)-(r^2-1)^2.
\end{aligned}
\tag{31}
$$


**Theorem 4 (unique monotone transition).** For every $0\le r<1$, the equation $P(q,r)=0$ has a unique root $q_c(r)\in(1/2,1)$. It is continuous and strictly increasing, with


$$
q_c(0)=0.5786490530\ldots,
\qquad 16q_c(0)^3-8q_c(0)^2+q_c(0)-1=0,
\qquad \lim_{r\uparrow1}q_c(r)=1.
\tag{32}
$$


For $0< s<1$ and $1/3< q<1$,


$$
\begin{array}{c|c}
q< q_c(\sqrt s)&n_M>n_E\ge n_R\\
q=q_c(\sqrt s)&n_M=n_E\ge n_R\\
q>q_c(\sqrt s)&n_E>n_M.
\end{array}
\tag{33}
$$


Thus the reverse endpoint is never the unique negativity-optimal placement. For $q\le1/3$ or $s=0$, all negativity values vanish. The equality boundaries $q=1$ and $s=1$ were given above.

**Proof.** A direct factorization at a positive forward value gives


$$
\begin{aligned}
&(T-Bn_E)^2-4Ln_E(n_E+b)\\
&\quad=\frac{r^4(q-1)(q+1)^2(r^2-1)^2}{16(1-qr^2+2qr)^2}P(q,r).
\end{aligned}
\tag{34}
$$


The factors follow by substituting (26), with no use of a numerical root. At equality of the positive optima, (30) therefore forces $P=0$.

On $q\ge1/3$,
$P_{qq}=8(r-2)[3q(r-2)-(r-1)]>0$.
Also


$$
P(1/3,r)=-\frac{2(r+1)^2(9r^2-18r+13)}{27}<0,
$$



$$
P(1/2,r)=-\frac{r^4-r^2+2r+1}{2}<0,
\qquad P(1,r)=8(1-r)>0.
$$


Strict convexity and these signs give exactly one root on $[1/3,1]$, lying above $1/2$. To see that it increases with $r$, let $Q=-P_r/4$. On $q\ge1/2$,


$$
Q(1/2,r)=\frac{(r+1)(2r^2-2r+1)}4>0,
$$



$$
Q_q(1/2,r)=1+\frac32r-r^3>0,
\qquad Q_{qq}=12q(2-r)-2(3-2r)>0.
$$


Hence $P_r<0$ there. The unique-root property proves strict monotonicity; compactness and continuity give continuity and the endpoint limit, since $P(q,1)=4q(q-1)(q+1)$.

Near $q=1/3$ with fixed $r\in(0,1)$, $n_E=0< n_M$. A sign change of $n_E-n_M$ in the interior requires equality of positive optima and hence the unique zero of $P$. Above that zero, (34) is strictly negative. Since (29) then has positive leading coefficient and positive constant term, it is strictly positive for every $c$ at the shift $n_E$. Its minimal valid shift is therefore smaller: $n_M< n_E$. Continuity gives equality at the zero and strict midpoint superiority below it. This also covers the interval in which the endpoint is entanglement breaking. $\square$

# 7. Deterministic resource sets are incomparable

Let $\mathscr S_M$ be all two-qubit states obtainable from any source via $\mathcal M$, followed by any deterministic separable operation. Define $\mathscr S_E$ similarly using either endpoint $\mathcal E$ or $\mathcal R$. These sets include the corresponding deterministic-LOCC attainable sets. The same notation may include closure in trace norm; all inequalities below are stable under that closure.

**Theorem 5 (all-source two-way noncontainment).** For every $0< s<1$ and $q_c(\sqrt s)< q<1$, there are raw outputs $\rho_E$ of the forward endpoint and $\rho_M$ of the midpoint such that


$$
\rho_E\notin\mathscr S_M,
\qquad \rho_M\notin\mathscr S_E.
\tag{35}
$$


In particular, neither architecture can simulate the other's entire obtainable-state set by arbitrary deterministic LOCC, even though both preserve entanglement.

**Proof.** Take an endpoint source attaining $n_E>n_M$. Lemma 4 shows that every midpoint output followed by any allowed operation still has negativity at most $n_M$. This excludes $\rho_E$.

For the opposite direction, Lemma 3 gives exact all-source endpoint concurrence bounds


$$
C_E=[q\sqrt s-\sqrt{bs(1-as)}]_+,
\quad C_R=[q\sqrt s-\sqrt{b(a-qs)}]_+\le C_E,
\tag{36}
$$


where $b(a-qs)-bs(1-as)=ab(1-s)^2\ge0$. In the present region $n_E>0$, so $C_E>0$. The midpoint Bell input gives the forward normalized Choi state because the depolarizing map equals its Kraus transpose. Its concurrence is $C_E$. For aligned input parameter $c$, Lemma 5 gives


$$
C_M(c)=2\left[q\sqrt{s c(1-c)}-
\sqrt{bs\,c[b+(q-as)c]}\right]_+.
\tag{37}
$$


The positive branch is active near $c=1/2$. If $h(c)=bs\,c[b+(q-as)c]$, then $h'(1/2)=abs(1-s)>0$, whereas the derivative of $q\sqrt{s c(1-c)}$ is zero there. Thus $C'_M(1/2)<0$. A sufficiently small decrease of $c$ gives a midpoint output with concurrence strictly greater than $C_E$, hence greater than the concurrence of every endpoint output. Lemma 4 excludes its production from either endpoint by deterministic processing. $\square$

This is stronger than showing that two chosen states have differently ordered measures. Each witness beats a **global bound over every source state and every allowed deterministic postprocessing** for the opposing architecture. Generic disagreement of negativity and concurrence on individual states was already studied in [5].

## 7.1 Exact instance and independently checkable margins

Take


$$
q=\frac45,\qquad s=\frac1{16}.
$$


Theorem 3 gives


$$
n_M=\frac{547-8\sqrt{2794}}{5460}
=0.0227350898965\ldots,
\qquad n_E=\frac{97}{3840}=0.0252604166667\ldots.
\tag{38}
$$


The endpoint source has excited probability $11/72$:


$$
|\psi_E\rangle=\sqrt{61/72}|00\rangle+\sqrt{11/72}|11\rangle.
$$


An especially simple global midpoint bound is $n_M<3/125$. At these parameters, $T=63/1600$, $L=1143/25600$, $B=3/4$, and substitution of $n=3/125$ into (30)'s left minus right side gives


$$
(T-Bn)^2-4Ln(n+b)=-\frac{119367}{1600000000}<0.
\tag{39}
$$


Together with the all-input determinant proof, this is an exact analytic certificate. A second, separately reconstructed rational PSD-dual certificate is supplied with the reproduction materials. Therefore


$$
n_E-\sup_{\rho\in\mathscr S_M}N(\rho)\ge\frac{121}{96000}>0.
$$


For the other direction use $|\psi_M\rangle=(\sqrt3|00\rangle+|11\rangle)/2$. Its output has diagonal $(447,1,183,9)/640$ and coherence $\sqrt3/20$. Hence


$$
C(\rho_M)=\frac{\sqrt3}{10}-\frac{\sqrt{183}}{320}
=0.1309308643242\ldots,
$$



$$
\sup_{\rho\in\mathscr S_E}C(\rho)
=\frac15-\frac{\sqrt{151}}{160}
=0.1231987142035\ldots.
\tag{40}
$$


The elementary bounds $\sqrt3>17/10$, $\sqrt{183}<14$, $\sqrt{151}>12$ prove
$C(\rho_M)>101/800>1/8>\sup_{\mathscr S_E}C$ without floating arithmetic. Tighter rational square bounds give a margin greater than $309/40000$. The reverse endpoint is entanglement breaking at this instance. The strict inequalities and the open region in Theorem 5 make this a stable parameter phenomenon, not an isolated equality accident.

# 8. Standard teleportation: a different exact ordering

For the same damping family, Theorem 1 and direct two-by-two eigenvalues give


$$
F_M=F_R=\frac{1+q+2qs}{4},
\qquad
F_E=\frac{1+qs+\sqrt{(1-s)^2+4q^2s}}4.
\tag{41}
$$


The midpoint optimum is attained by $(|00\rangle+\sqrt s|11\rangle)/\sqrt{1+s}$. The forward optimum is a top eigenvector of its displayed adjoint Bell block; the general theorem already proves global attainment. For $q<1,s<1$, $F_E>F_M$ by Theorem 1, or by the identity


$$
(1-s)^2+4q^2s-q^2(1+s)^2=(1-q^2)(1-s)^2>0.
$$


**Corollary 1 (exact standard-teleportation region).** For $0< s\le1$,


$$
F_E>\frac12\iff q>\frac{2-s}{4-s},
\qquad
F_M>\frac12\iff q>\frac1{1+2s}.
\tag{42}
$$


For $0< s<1$, the first threshold is strictly smaller. Thus the region


$$
\frac{2-s}{4-s}< q\le\frac1{1+2s}
$$


allows the endpoint to exceed the classical fidelity $2/3$ in the usual Bell-measurement teleportation scheme, while no midpoint source state can do so without further output processing. The relation between raw singlet fraction and this fidelity is $(2F+1)/3$ [3,8]. General deterministic LOCC can improve a fixed state's fully entangled fraction [9]; consequently this corollary is not a general LOCC no-go. Theorem 5 supplies the separate, stronger resource-set statement using genuine monotones.

# 9. Reproducibility, limitations, and mathematical status

The proofs above are finite-dimensional analytic arguments. Computation checks displayed polynomial identities, rational witness values, and a separate PSD certificate; it does not replace maximization over unexamined input states. The reproduction package distinguishes exploratory floating-point SDP searches from exact symbolic and rational acceptance checks. The key identity (22), its damping specialization, the phase factorization (34), and the witness comparisons have exact checkers.

For the rational SDP certificate, form the **unnormalized** Choi matrix $C$ of $\mathcal D_{4/5}\otimes\mathcal A_{1/16}$ in input-output order $AB|A'B'$, and let $H=C^{T_{B'}}$. Supplied rational matrices $P,Q\succ0$ satisfy
$H+(3/125)I=P+Q^{T_{A'B'}}$.
For every PPT trace-one $X$ across $AB|A'B'$, $\operatorname{Tr}(HX)\ge-3/125$. Pure input-output expectation pairs are feasible separable $X$ (with the input conjugated according to the Choi convention), so this certifies the same all-source negativity upper bound. Exact blockwise positive principal minors, not solver status, verify $P,Q$.

The paper does not make claims about experimental device performance, distillable rates, asymptotic channel capacities, repeated link uses, stochastic filtering conditioned on success, or extra shared entanglement. Standard teleportation and deterministic resource conversion are explicitly different tasks. Neither the known qualitative source-feasibility theorem [2] nor the remaining SDP conjecture of [1] is contradicted or resolved here.

The background sources available in full include the arXiv version of [1], the source-placement proof [2], and the factorization and endpoint works [3,4]. The final journal PDF of [1] was not available during this investigation; its publisher metadata and accessible preprint were checked separately. Literature novelty is therefore limited to the inspected sources and searches, not an unconditional claim of worldwide priority. This research manuscript has not undergone external peer review, and its results have not been formally verified in Lean.

# References

1. P. Masajada, M. Fellous-Asiani, A. Streltsov. *Optimizing entanglement distribution via noisy quantum channels*. Physical Review A **113**, 052414 (2026). DOI: [10.1103/hdzn-fwpj](https://doi.org/10.1103/hdzn-fwpj). Accessible preprint: [arXiv:2506.06089v1](https://arxiv.org/html/2506.06089v1).
2. S. A. Márquez González. *Feasibility Ordering of Entanglement-Source Placement for Qubit Channels*. [arXiv:2609.18803v1](https://arxiv.org/abs/2609.18803), 16 September 2026. Preprint, not represented here as a journal publication.
3. R. Pal, S. Bandyopadhyay, S. Ghosh. *Entanglement sharing through noisy qubit channels: One-shot optimal singlet fraction*. Physical Review A **90**, 052304 (2014). DOI: [10.1103/PhysRevA.90.052304](https://doi.org/10.1103/PhysRevA.90.052304). [arXiv:1401.1388](https://arxiv.org/abs/1401.1388).
4. T. Konrad, F. de Melo, M. Tiersch, C. Kasztelan, A. Aragão, A. Buchleitner. *Evolution equation for quantum entanglement*. Nature Physics **4**, 99-102 (2008). DOI: [10.1038/nphys885](https://doi.org/10.1038/nphys885). Preprint titled *A Factorization Law for Entanglement Decay*, [arXiv:0708.0180](https://arxiv.org/abs/0708.0180).
5. A. Miranowicz, A. Grudka. *Ordering two-qubit states with concurrence and negativity*. Physical Review A **70**, 032326 (2004). DOI: [10.1103/PhysRevA.70.032326](https://doi.org/10.1103/PhysRevA.70.032326).
6. S. N. Filippov, T. Rybár, M. Ziman. *Local two-qubit entanglement-annihilating channels*. Physical Review A **85**, 012303 (2012). DOI: [10.1103/PhysRevA.85.012303](https://doi.org/10.1103/PhysRevA.85.012303).
7. S. N. Filippov, M. Ziman. *Bipartite entanglement-annihilating maps: necessary and sufficient conditions*. Physical Review A **88**, 032316 (2013). DOI: [10.1103/PhysRevA.88.032316](https://doi.org/10.1103/PhysRevA.88.032316).
8. M. Horodecki, P. Horodecki, R. Horodecki. *General teleportation channel, singlet fraction, and quasidistillation*. Physical Review A **60**, 1888-1898 (1999). DOI: [10.1103/PhysRevA.60.1888](https://doi.org/10.1103/PhysRevA.60.1888).
9. F. Verstraete, H. Verschelde. *Optimal teleportation with a mixed state of two qubits*. Physical Review Letters **90**, 097901 (2003). DOI: [10.1103/PhysRevLett.90.097901](https://doi.org/10.1103/PhysRevLett.90.097901).
10. G. Vidal, R. F. Werner. *Computable measure of entanglement*. Physical Review A **65**, 032314 (2002). DOI: [10.1103/PhysRevA.65.032314](https://doi.org/10.1103/PhysRevA.65.032314).

11. S. N. Filippov, V. V. Frizen, D. V. Kolobova. *Ultimate entanglement robustness of two-qubit states against general local noises*. Physical Review A **97**, 012322 (2018). DOI: [10.1103/PhysRevA.97.012322](https://doi.org/10.1103/PhysRevA.97.012322). [arXiv:1708.08208](https://arxiv.org/abs/1708.08208). Official arXiv v2 full text was additionally inspected for the extensions in Appendix C; its general qualitative sufficiency argument is not a proof dependency of the new quantitative theorem.
12. A. Streltsov, R. Augusiak, M. Demianowicz, M. Lewenstein. *Progress towards a unified approach to entanglement distribution*. Physical Review A **92**, 012335 (2015). DOI: [10.1103/PhysRevA.92.012335](https://doi.org/10.1103/PhysRevA.92.012335). [Institutional full text](https://www.ippt.pan.pl/repository/open/o8934.pdf).

The mathematical appendices form part of this manuscript. Equations in Appendices A, B, C and D use the prefixes P, S, C and R, respectively, to distinguish them from Sections 1–9.

# Appendix A. Exact deterministic-LOCC teleportation optimization

## A.1 Operational objective and the two imported theorems

For a two-qubit state define


$$
f_*(\rho)=\sup_{\mathcal L\in\mathrm{TP\!\!\;LOCC}}
f(\mathcal L(\rho)),\qquad
F^*_{\mathcal A}=\max_\rho f_*(\mathcal A(\rho)).
\tag{P1}
$$


Here $f$ is fully entangled fraction. The optimal teleportation fidelity is $(2f_*+1)/3$. Preparing a fixed pure product state is allowed, so $f_*\ge 1/2$.

**Verstraete–Verschelde theorem [VV].** In two qubits,


$$
f_*(\rho)=\frac12-
\min_{X\in\mathcal K}\operatorname{Tr}(X\rho^\Gamma),
\quad
\mathcal K=\{X:0\preceq X\preceq I_4,
-I_4/2\preceq X^\Gamma\preceq I_4/2\}.
\tag{P2}
$$


When the improvement is positive an optimum has rank one. It is implemented by a filter on one party: upon success keep the filtered pair, and upon failure prepare a pure product pair with Bell overlap $1/2$. This is a deterministic one-way LOCC protocol. In particular, $f_*(\rho )>1/2$ exactly for entangled two-qubit states.

**Pal–Bandyopadhyay–Ghosh theorem [PBG].** For an arbitrary qubit channel $\Lambda$, optimizing the source and all deterministic output LOCC gives


$$
\max_\rho f_*[(\mathrm{id}\otimes\Lambda)(\rho)]
=\max\{1/2,\lambda_{\max}J(\Lambda)\}
=\max\{1/2,F_{\mathrm{id}\otimes\Lambda}\}.
\tag{P3}
$$


For a non-entanglement-breaking channel this optimum needs no output postprocessing. The separable case is completed by preparation of a product pair.

These two facts are prior results. [VV] full primary preprint was checked at [arXiv:quant-ph/0303007](https://arxiv.org/pdf/quant-ph/0303007), Theorem 2 and its SDP; final reference F. Verstraete and H. Verschelde, Phys. Rev. Lett. **90**, 097901 (2003), DOI [10.1103/PhysRevLett.90.097901](https://doi.org/10.1103/PhysRevLett.90.097901). [PBG] full primary preprint was checked at [arXiv:1401.1388v3](https://arxiv.org/pdf/1401.1388), Theorem 1 and Lemma 1; final reference R. Pal, S. Bandyopadhyay and S. Ghosh, Phys. Rev. A **90**, 052304 (2014), DOI [10.1103/PhysRevA.90.052304](https://doi.org/10.1103/PhysRevA.90.052304).

## A.2 The normalized-witness denominator is essential

For a positive, possibly unnormalized two-qubit operator $Y$, use homogeneous negativity


$$
\mathcal N(Y)=\frac{\|Y^\Gamma\|_1-\operatorname{Tr}Y}{2}
=[-\lambda_{\min}(Y^\Gamma)]_+.
\tag{P4}
$$


The final equality follows from the two-qubit one-negative-eigenvalue lemma, which is homogeneous and does not require trace one.

Write a nonzero rank-one VV witness as $X=t|\phi\rangle\langle\phi|$, where $\phi$ is normalized. Let


$$
\mu(\phi)=\lambda_{\max}(\operatorname{Tr}_B|\phi\rangle\langle\phi|).
$$


The four eigenvalues of $X^\Gamma$ are $t\mu$, $t(1-\mu )$ and $\pm t\sqrt{\mu(1-\mu)}$. Since $\mu \ge 1/2$, all VV constraints are equivalent to


$$
0\le t\le\frac1{2\mu(\phi)}.
\tag{P5}
$$


Indeed the displayed upper bound implies $t\le 1$, hence $X\le I$, and also implies the lower partial-transpose bound.

For any architecture $A$, exchange the two compact maximizations in (P2) and minimize over its source state. This gives


$$
F^*_{\mathcal A}-\frac12
=\max_{\phi\ \mathrm{pure}}
\frac{[-\lambda_{\min}(\mathcal A^*((|\phi\rangle\langle\phi|)^\Gamma))]_+}
{2\mu(\phi)}.
\tag{P6}
$$


Zero improvement is supplied by $X=0$. For a positive improvement, the maximizing source is a normalized minimum-eigenvalue eigenvector of the operator in (P6).

For the midpoint $M=D_q\otimes \Phi$, put $\widetilde\Phi^*=T\circ\Phi^*\circ T$, a completely positive map obtained by conjugating the Kraus operators of $\Phi ^*$. Because depolarization commutes with transposition,


$$
\mathcal M^*((|\phi\rangle\langle\phi|)^\Gamma)
=\big[(\mathcal D_q\otimes\widetilde\Phi^*)(|\phi\rangle\langle\phi|)\big]^\Gamma.
\tag{P7}
$$


Consequently, for arbitrary qubit $\Phi$,


$$
F^*_{\mathcal M}-\frac12
=\max_{\phi\ \mathrm{pure}}
\frac{\mathcal N[(\mathcal D_q\otimes\widetilde\Phi^*)(|\phi\rangle\langle\phi|)]}
{2\mu(\phi)}.
\tag{P8}
$$


For a phase-covariant channel after removal of its coherence phase, $T\circ \Phi ^*\circ T=\Phi ^*$. The adjoint is CP and unital but generally not trace preserving. Replacing its output by a normalized state would give a wrong objective. Omitting the factor $2\mu$ would also give a wrong objective.

## A.3 Pointwise alignment lemma for phase-covariant CP maps

This strengthening of the earlier determinant argument is what closes the global optimization gap in the processed objective.

Let $L$ be any phase-covariant CP map, without a trace-preservation assumption:


$$
L(E_{00})=pE_{00}+hE_{11},\quad
L(E_{11})=rE_{00}+tE_{11},\quad
L(E_{01})=\kappa E_{01},
\tag{P9}
$$


where $p,h,r,t\ge 0$, $\kappa \ge 0$, and $\kappa ^2\le pt$. Put $a=(1+q)/2$, $b=(1-q)/2$.

Covariance reduces a normalized pure input, up to output local unitaries, to


$$
|\phi(c,w)\rangle=\sqrt{1-c-w}|00\rangle+\sqrt w|10\rangle+\sqrt c|11\rangle,
\quad 0\le c\le1,\quad0\le w\le1-c.
\tag{P10}
$$


This reduction uses a unitary on the first qubit to put the second column of the coefficient matrix on the second basis vector; the remaining first-qubit phase and the phase-covariant second-qubit rotation make the three coefficients nonnegative. It preserves both the output partial-transpose spectrum and $\mu (\phi )$.

**Lemma P1 (pointwise improvement by alignment).** For every admissible $c,w$,


$$
\mathcal N[(D_q\otimes L)(\phi(c,w))]
\le\mathcal N[(D_q\otimes L)(\phi(c,0))].
\tag{P11}
$$


**Proof.** If $q\le 1/3$, then $T\circ D_q$ is CP; if $\kappa ^2\le hr$, then $T\circ L$ is CP. Either condition makes every output PPT, so (P11) is immediate. Suppose instead $q>1/3$ and $\kappa ^2>hr$.

Write $x=\sqrt{1-c-w}$, $y=\sqrt w$, $z=\sqrt c$, and

$P=p(1-c)+rc$, $Q=h(1-c)+tc$.

The shifted partial transpose is


$$
M_n(c,w)=
\begin{pmatrix}
n+qpx^2+bP&b\kappa yz&qpxy&0\\
b\kappa yz&n+qhx^2+bQ&q\kappa xz&qhxy\\
qpxy&q\kappa xz&n+q(py^2+rz^2)+bP&a\kappa yz\\
0&qhxy&a\kappa yz&n+q(hy^2+tz^2)+bQ
\end{pmatrix}.
\tag{P12}
$$


Its determinant is quadratic in $w$, with coefficient


$$
C_2(c)=c^2[q^2hr-a^2\kappa^2]
[q^2pt-b^2\kappa^2]\le0.
\tag{P13}
$$


The first bracket is negative since $a\ge q$ and $\kappa ^2>hr$; the second is nonnegative since $pt\ge \kappa ^2$ and $q>b$. This exact identity does not use $p+h=1$ or $r+t=1$.

For $c<1$, the full interpolation identity is


$$
\det M_n(c,w)=
\frac{1-c-w}{1-c}D_0(c,n)
+\frac{w}{1-c}D_P(c,n)
-C_2(c)w(1-c-w).
\tag{P14}
$$


For clarity, its endpoint expressions are explicit. Put


$$
\begin{aligned}
d_{00}&=ap(1-c)+brc,&d_{11}&=bh(1-c)+atc,\\
d_{01}&=ah(1-c)+btc,&d_{10}&=bp(1-c)+arc.
\end{aligned}
$$


Then


$$
D_0=(n+d_{00})(n+d_{11})
[(n+d_{01})(n+d_{10})-q^2\kappa^2c(1-c)].
\tag{P15}
$$


At the other endpoint the input is a product state. Let


$$
L_c=\begin{pmatrix}P&\kappa\sqrt{c(1-c)}\\
\kappa\sqrt{c(1-c)}&Q\end{pmatrix}\succeq0,
\quad\ell=\operatorname{Tr}L_c,\quad d=\det L_c\ge0.
$$


Its shifted determinant is


$$
D_P=(n^2+an\ell+a^2d)(n^2+bn\ell+b^2d)\ge0.
\tag{P16}
$$


Choose any $n>\mathcal N[(D_q\otimes L)(\phi (c,0))]$; in particular $n>0$. The aligned shifted output is PSD, so $D_0\ge 0$; (P13)–(P16) imply $\det M_n(c,w)\ge0$. Since a two-qubit positive operator has at most one negative eigenvalue after partial transposition, its other three eigenvalues become strictly positive under this shift. The determinant therefore implies $M_n(c,w)\ge 0$. Letting $n$ decrease to the aligned negativity proves (P11), including when that value is zero. At $c=1$ there is only $w=0$. ∎

Finally,


$$
\mu(\phi(c,w))=
\frac{1+\sqrt{1-4c(1-c-w)}}2
\ge\max(c,1-c)=\mu(\phi(c,0)).
\tag{P17}
$$


At each fixed $c,w$, (P11) bounds the numerator in (P8) above by its value at $w=0$, while (P17) bounds the positive denominator below by its value at $w=0$. The ratio is therefore no larger than its aligned value. Hence an aligned witness $\phi (c,0)$ is globally optimal for (P8).

## A.4 Exact all-source processed optimum for every phase-covariant channel

Take the channel parameters from the main manuscript:


$$
\Phi(E_{00})=(1-\alpha)E_{00}+\alpha E_{11},\quad
\Phi(E_{11})=\beta E_{00}+(1-\beta)E_{11},\quad
\Phi(E_{01})=\kappa E_{01},
$$


with $0\le \alpha ,\beta \le 1$, $\kappa \ge 0$, $\kappa ^2\le (1-\alpha )(1-\beta )$. Its adjoint has the form (P9) with

$p=1-\alpha$, $h=\beta$, $r=\alpha$, $t=1-\beta$.

Define


$$
u_0=a\beta,\quad u_1=b(1-\beta),\quad
v_0=b(1-\alpha),\quad v_1=a\alpha,\quad k=q\kappa,
$$



$$
A_0=u_0+v_0,\quad A_1=u_1+v_1,\quad
B_0=u_0-v_0,\quad B_1=u_1-v_1,
$$



$$
g_0(x)=\sqrt{(B_0+B_1x)^2+4k^2x}-A_0-A_1x,
$$



$$
g_1(x)=\sqrt{(B_1+B_0x)^2+4k^2x}-A_1-A_0x.
\tag{P18}
$$


**Theorem P2 (global scalar formula).** The exact all-source, all-deterministic-LOCC optimum is


$$
\boxed{F^*_{D_q\otimes\Phi}
=\frac12+\frac14\max\{0,\max_{0\le x\le1}g_0(x),
\max_{0\le x\le1}g_1(x)\}.}
\tag{P19}
$$


This is an exact one-dimensional algebraic optimization, with an attaining source and a deterministic one-way LOCC realization.

**Proof.** After Lemma P1, the negative eigenvalue comes only from the block


$$
\begin{pmatrix}
u_0(1-c)+u_1c&k\sqrt{c(1-c)}\\
k\sqrt{c(1-c)}&v_0(1-c)+v_1c
\end{pmatrix}.
$$


For $c\le 1/2$, substitute $x=c/(1-c)$ and divide its homogeneous negativity by $2(1-c)$ in (P8). The result is $[g_0(x)]_+/4$. For $c\ge 1/2$, substitute $x=(1-c)/c$ and obtain $[g_1(x)]_+/4$. This covers every $c$. Compactness gives a maximizer; the minimum-eigenvalue source in (P6) and the VV rank-one witness protocol attain it. ∎

The improvement is positive exactly when


$$
q\kappa>a\sqrt{\alpha\beta}
+b\sqrt{(1-\alpha)(1-\beta)}.
\tag{P20}
$$


This agrees with the earlier entanglement-feasibility frontier, as required by (P2). The positive magnitude in (P19), rather than only (P20), is the new processed-objective calculation.

In the positive regime the square-root terms are strictly concave on the open interval wherever they are differentiable. Indeed

$k^2+B_0B_1>ab[\alpha(1-\alpha)+\beta(1-\beta)+2\sqrt{\alpha\beta(1-\alpha)(1-\beta)}]\ge0$.

The second derivative of $\sqrt{(B_0+B_1x)^2+4k^2x}$ has numerator $-4k^2(k^2+B_0B_1)$. Thus each branch is evaluated from its endpoints and at most one interior stationary point. The stationary equation has the form

$B_1(B_0+B_1x)+2k^2=A_1\sqrt{(B_0+B_1x)^2+4k^2x}$

for the first branch, with the indices exchanged for the second. A squared quadratic equation is usable only while retaining this original sign equation. Formula (P19) remains valid at all degeneracies without branch-selection conventions.

### Finite exact quadratic certificate for the complete class

Formula (P19) also has a finite algebraic upper-certificate form, requiring no continuous optimization. For a proposed improvement $\eta \ge 0$, define


$$
\begin{aligned}
Q_0(x;\eta)&=(u_0+u_1x+2\eta)(v_0+v_1x+2\eta)-k^2x,\\
Q_1(x;\eta)&=(u_1+u_0x+2\eta)(v_1+v_0x+2\eta)-k^2x.
\end{aligned}
\tag{P19a}
$$


Then


$$
F^*_{D_q\otimes\Phi}\le\frac12+\eta
\iff Q_0(x;\eta)\ge0\ \text{and}\ Q_1(x;\eta)\ge0
\quad\text{for every }x\in[0,1].
\tag{P19b}
$$


This follows because each branch is half the negative part of the smallest eigenvalue of

$\begin{pmatrix}u_0+u_1x&k\sqrt x\\k\sqrt x&v_0+v_1x\end{pmatrix}$

or its index-reversed version. Adding $2\eta  I$ gives nonnegative diagonal entries; its positivity is equivalent to its determinant, exactly (P19a).

Write either polynomial as $A x^2+B x+C$; here its leading coefficient $A$ is nonnegative. Its nonnegativity on $[0,1]$ is equivalent to the finite conditions


$$
C\ge0,\qquad A+B+C\ge0,
$$



$$
\text{if }A>0\text{ and }-2A< B<0,
\quad 4AC-B^2\ge0.
\tag{P19c}
$$


If $A=0$, the endpoint conditions suffice. Vertex equalities $B=0$ or $B=-2A$ are covered by the endpoint conditions. Thus the exact optimum is the smallest $\eta \ge 0$ satisfying two finite quadratic-positivity tests. All their coefficients are polynomial in the channel parameters and $\eta$; in particular the certificate involves $\kappa ^2$ and no square roots. When the optimum is positive, at least one determinant is zero at an attaining endpoint or interior vertex. The corresponding rank-one VV witness and a minimum-eigenvalue source reconstruct a deterministic attaining protocol as in (P6).

## A.5 Closed formula for depolarization and amplitude damping

Let amplitude-damping survival be $s\in [0,1]$, so $\alpha =0$, $\beta =1-s$, $\kappa=\sqrt s$.

**Theorem P3 (closed deterministic operational optimum).** For $a=(1+q)/2$, $b=(1-q)/2$,


$$
F^*_{D_q\otimes A_s}=\frac12+\Delta(q,s),
$$



$$
\boxed{
\Delta(q,s)=
\begin{cases}
0,&q\le1/3\ \text{or}\ s=0,\\[2mm]
\displaystyle\frac{q+2qs-1}{4},
&q>1/3,\ s>0,\ as^2\ge b(1+s),\\[3mm]
\displaystyle
\frac{as(q-b)^2}
{2\big[q\sqrt{1-s}+\sqrt{b(q-bs)}\big]^2},
&q>1/3,\ s>0,\ as^2< b(1+s).
\end{cases}}
\tag{P21}
$$


The branches agree at $as^2=b(1+s)$. The final denominator is strictly positive throughout its assigned region. The formula includes $q=1$, giving $F^*=(1+s)/2$, and $s=1$, giving $F^*=(1+3q)/4$ for $q>1/3$.

### Proof of the reduction to a single branch

Put $A=bs$, $B=1-as$, $V=q-as$, $k=q\sqrt s$. The two functions in (P18) are


$$
g(x)=\sqrt{(A+Vx)^2+4k^2x}-A-Bx,
$$



$$
\widehat g(x)=\sqrt{(V+Ax)^2+4k^2x}-B-Ax.
\tag{P22}
$$


We claim $g(x)\ge \widehat g(x)$ on $[0,1]$. Let the two square roots be $f_1,f_0$. Since

$B-A=1-s$, $V-A=q-s$, $V+A=q(1-s)$,


$$
g-\widehat g=(1-s)(1-x)
\left[1-\frac{q(q-s)(1+x)}{f_1+f_0}\right].
\tag{P23}
$$


If $q\le s$, this is nonnegative. If $q>s$, then $V>A\ge 0$ and

$f_1+f_0 \ge  (A+V)(1+x)=q(1-s)(1+x) \ge  q(q-s)(1+x)$.

Thus it is again nonnegative. Values where a denominator vanishes follow by continuity, or directly from (P22). Therefore $\Delta=\max_{x\in[0,1]}[g(x)]_+/4$.

### Concavity, transition, and exact value

The zero cases in (P21) follow from entanglement breaking. Suppose $q>1/3$, $s>0$. If $q<1$, write


$$
P=2AV+4k^2,\qquad
g(x)=\sqrt{A^2+Px+V^2x^2}-A-Bx.
$$


Since


$$
k^2+AV=as(q-bs)>0,
$$


the square-root part is strictly concave. Direct differentiation gives


$$
g'(0)=\frac{2(q^2-b^2)}b>0,\qquad
g'(1)=\frac{2[as^2-b(1+s)]}{1+s}.
\tag{P24}
$$


Hence the maximizer is $x=1$ precisely when $as^2\ge b(1+s)$; otherwise it is the unique stationary point in $(0,1)$. At $x=1$,

$\sqrt{(A+V)^2+4k^2}=q(1+s)$

and $g(1)=q+2qs-1$, giving the middle branch.

For the interior case, one may eliminate the unique stationary point from


$$
P+2V^2x=2B\sqrt{A^2+Px+V^2x^2}.
\tag{P25}
$$


An alternative scalar derivation makes the simplification transparent. Consider the aligned source

$\sqrt{1-c}|00\rangle+\sqrt c|11\rangle$

and the filter $\operatorname{diag}(1,r)$ on the depolarizing output, followed by preparation of $|00\rangle$ on failure. The unconditional Bell-overlap improvement is


$$
\delta(c,r)=k r\sqrt{c(1-c)}
-\frac12\{bs c+r^2[b+Vc]\}.
\tag{P26}
$$


For fixed $r^2=x$, maximizing over $c$ gives exactly $g(x)/4$, as the largest eigenvalue of the two-by-two real matrix


$$
\frac12\begin{pmatrix}
-bx&k\sqrt x\\
k\sqrt x&-bs-a(1-s)x
\end{pmatrix}.
\tag{P27}
$$


At an interior optimum, maximizing over $r$ gives


$$
r=\frac{k\sqrt{c(1-c)}}{b+Vc},\quad
\delta(c,r)=\frac{sc}{2}
\frac{(q^2-b^2)-a(q-bs)c}{b+Vc}.
\tag{P28}
$$


Its stationary equation is


$$
b(q^2-b^2)-2ab(q-bs)c-aV(q-bs)c^2=0.
\tag{P29}
$$


Equations (P25) and (P27) ensure that this is the admissible interior filter optimum. Algebraic simplification of its value uses


$$
q^2(1-s)-b(q-bs)=(q-b)(q-as)=(q-b)V.
\tag{P30}
$$


Initially for $V\ne 0$ the result is


$$
\Delta=\frac{as}{2}
\left[\frac{q\sqrt{1-s}-\sqrt{b(q-bs)}}V\right]^2.
$$


Rationalizing with (P30) gives the final branch of (P21), which also remains valid at $V=0$. This establishes the closed value. If $q=1$, (P22) is increasing and the maximum is at $x=1$; equivalently use continuity or the one-link endpoint theorem. ∎

### A fully specified attaining deterministic protocol

In the no-filter branch take $x_*=1$. In the filtering branch take the unique solution $x_*\in (0,1)$ of (P25). Its existence and uniqueness follow from strict concavity and the endpoint derivative signs in (P24). Define


$$
S_* =\sqrt{(bs+(q-as)x_*)^2+4q^2s x_*},
\qquad
c_* =\frac12\left(1-\frac{bs+(q-as)x_*}{S_*}\right).
\tag{P31}
$$


The source prepares $\sqrt{1-c_*}|00\rangle+\sqrt{c_*}|11\rangle$. After the two links, the first party applies the success filter

$K_{\mathrm{success}}=\operatorname{diag}(1,\sqrt{x_*})$,

with failure Kraus operator $K_{\mathrm{failure}}=\operatorname{diag}(0,\sqrt{1-x_*})$. Success leaves the pair in place; on failure the outcome is communicated and both parties prepare $|00\rangle$. The resulting trace-preserving LOCC protocol has unconditional Bell overlap $1/2+g(x_*)/4$, so it attains (P21). For $x_*=1$, (P31) reduces to $c_*=s/(1+s)$ and there is no filtering step.

In the interior branch a direct expression for the source weight, if desired, is


$$
c_*=
\frac{\sqrt b\,(q-b)}
{\sqrt{q-bs}\,[q\sqrt{1-s}+\sqrt{b(q-bs)}]}.
\tag{P32}
$$


The corresponding filter is the $r$ in (P28), and lies in $(0,1)$ in this branch. The root-based construction (P25), (P31) is sufficient independently of this simplified expression.

## A.6 The processed operational ranking really changes

From the endpoint theorem (P3),


$$
F^*_{\mathcal E}=
\max\left\{\frac12,
\frac{1+qs+\sqrt{(1-s)^2+4q^2s}}4\right\},
$$



$$
F^*_{\mathcal R}=\max\left\{\frac12,
\frac{1+q+2qs}4\right\}.
\tag{P33}
$$


There is no universal processed-endpoint dominance. This follows already when the midpoint is non-EA but both endpoint composites are EB. The following witnesses give quantitative, fully deterministic examples.

### Example A: midpoint strictly beats both endpoints after all processing

Take $q=2/5$, $s=1/10$. The endpoint composites are EB, so


$$
F^*_{\mathcal E}=F^*_{\mathcal R}=\frac12.
$$


The exact midpoint optimum is


$$
F^*_{\mathcal M}=\frac12+
\frac7{20(255+24\sqrt{111})}
=0.500689172154304\ldots.
\tag{P34}
$$


A simpler explicit protocol already certifies a strict gap. Use the source


$$
|\psi\rangle=\frac3{\sqrt{10}}|00\rangle+
\frac1{\sqrt{10}}|11\rangle
$$


and success filter $\operatorname{diag}(1,r)$ on the depolarizing output, where


$$
r=\frac{40}{111\sqrt{10}},\qquad r^2=\frac{160}{12321}<1.
$$


On failure prepare $|00\rangle$ at the two parties. For the unfiltered midpoint state, the only coherence is

$z=3/(25\sqrt{10})$ and the two unwanted diagonal entries are $d_{01}=3/1000$, $d_{10}=333/1000$. Thus $r=z/d_{10}$, and the unconditional Bell-overlap improvement is


$$
zr-\frac{d_{01}+d_{10}r^2}{2}
=\frac12\left(\frac{z^2}{d_{10}}-d_{01}\right)
=\frac{49}{74000}>0.
\tag{P35}
$$


This strict result counts failures rather than conditioning them away.

### Example B: forward endpoint strictly beats the globally processed midpoint

Take the main manuscript's rational example $q=4/5$, $s=1/16$. Then


$$
F^*_{\mathcal M}
=\frac12+\frac{441}{20(1087+16\sqrt{1905})}
=0.512350582519861\ldots,
$$



$$
F^*_{\mathcal E}=
\frac{84+\sqrt{6649}}{320}
=0.517316876648702\ldots,
\qquad F^*_{\mathcal R}=\frac12.
\tag{P36}
$$


The strict endpoint advantage has an elementary exact certificate:


$$
\sqrt{1905}>43\Longrightarrow
F^*_{\mathcal M}-\tfrac12<\frac{441}{35500}<\frac1{64},
$$



$$
\sqrt{6649}>81\Longrightarrow
F^*_{\mathcal E}-\tfrac12>\frac1{64}.
\tag{P37}
$$


Hence the same parameter point already used for the negativity/concurrence obstruction also has a strict operational teleportation-fidelity advantage at the forward endpoint, even after optimizing every source and every deterministic midpoint LOCC protocol.


# Appendix B. Spectral stability and arbitrary-channel robustness

## B.1 Scope, placements, and norm conventions

Every source is an arbitrary density operator on two qubits, including mixed states. Each of two qubit CPTP channels is used once. For channels $E,F$, the three raw output maps are


$$
\mathcal M_{E,F}=E\otimes F,\qquad
\mathcal F_{E,F}=\mathrm{id}\otimes(F\circ E),\qquad
\mathcal R_{E,F}=\mathrm{id}\otimes(E\circ F).
\tag{S1}
$$


Forward and reverse name the composition orders in (S1). They do not identify an optimized physical direction unless a placement convention has separately been fixed.

The fully entangled fraction is optimized over the source and all output local-unitary Bell orientations. Sections B.2–B.5 concern raw-output scores; unrestricted deterministic LOCC is not included in that optimization. Sections B.6–B.8 establish monotone bounds and attainable-set comparisons with deterministic LOCC after transmission and two-qubit final outputs. Local ancillas are allowed as part of those local operations, but the source itself is two qubits and no additional nonlocal resource is supplied. Conditional success, postselection, multicopy rates, additional channel uses, and inter-channel interventions are outside these statements.

Throughout,


$$
N(\rho)=\frac{\|\rho^{T_B}\|_1-1}{2}.
$$


**Distances use the full trace norm and full diamond norm, with no factor of $1/2$.** The factor of $1/2$ in the definition of negativity is unrelated to this distance convention. Bell projectors and the four-dimensional Choi matrices below have trace one. The 16-dimensional SDP certificate uses an unnormalized product-channel Choi matrix, as specified in Section 9.

## B.2 Universal spectral identity on the full physical depolarizing range

Let


$$
D_q(X)=qX+(1-q)\operatorname{Tr}(X)I_2/2,
\qquad -\frac13\le q\le1,
\tag{S2}
$$


and let $\Phi$ be any qubit CPTP channel. The range in (S2) is exactly the CPTP range: its Pauli-mixture probabilities are $(1+3q)/4$ for the identity and $(1-q)/4$ for each of the three Pauli conjugations. Necessity follows from its normalized Choi eigenvalues, which are the same four numbers.

Write $B=|\Phi^+\rangle\langle\Phi^+|$, where $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$, and define


$$
A=(\mathrm{id}\otimes\Phi^*)B
 =\frac{I_4+V+T}{4},\quad
V=v\cdot\sigma\otimes I_2,\quad
T=\sum_{i,j=1}^3 t_{ij}\sigma_i\otimes\sigma_j.
\tag{S3}
$$


Here $A\ge0$, $\operatorname{Tr}A=1$, and its second marginal is $I_2/2$, since $\Phi^*$ is unital. Its first marginal is $\Phi(I_2)^T/2$. Thus $|v|$ is the Bloch-vector length of $\Phi(I_2/2)$, up to a transpose reflection, and


$$
v=0\quad\Longleftrightarrow\quad\Phi\text{ is unital}.
\tag{S4}
$$


The three adjoint Bell objective operators for the base pair $(D_q,\Phi)$ are


$$
H_F=\frac{I_4+V+qT}{4},\qquad
H_M=H_R=\frac{I_4+qV+qT}{4}.
\tag{S5}
$$


For example, the forward adjoint is $\mathrm{id}\otimes(D_q\circ\Phi^*)$. For the reverse identity use $(\mathrm{id}\otimes D_q)B=(D_q\otimes\mathrm{id})B$ and commute maps acting on distinct factors. These order checks matter because $\Phi$ need not commute with $D_q$.

Every maximally entangled target can be written $(U\otimes I)|\Phi^+\rangle$. At either endpoint, this conjugates the objective operator by $U$ on the noiseless qubit. At the midpoint it does the same because $D_q$ is unitarily covariant. Therefore the all-source, all-Bell-orientation maxima are exactly


$$
F_F=\lambda_{\max}(H_F),\quad
F_M=F_R=\lambda_{\max}(H_M).
\tag{S6}
$$


Let $\mathscr S(X)=(\sigma_y\otimes\sigma_y)\bar X(\sigma_y\otimes\sigma_y)$. This antiunitary conjugation preserves the spectrum, sends $V$ to $-V$, and preserves $T$. Set


$$
\alpha=\frac{1+q}{2},\qquad\beta=\frac{1-q}{2}.
$$


Then


$$
H_M=\alpha H_F+\beta\mathscr S(H_F),\qquad
H_F-\mathscr S(H_F)=V/2.
\tag{S7}
$$


This is a spectral proof device, not a claim that the spin flip is a physical channel. In the entire range $-1/3\le q\le1$, both weights are nonnegative. The Ky Fan variational principle applied to (S7) gives


$$
\lambda(H_M)\prec\lambda(H_F),\qquad
\lambda(H_R)=\lambda(H_M).
\tag{S8}
$$


For $q<1$, both weights are positive. If equality held for the largest eigenvalue, a common unit maximizing vector would have to be a top eigenvector, with the same top eigenvalue, of both isospectral terms in (S7). Their difference $V/2$ is invertible when $v\ne0$, which is impossible. Consequently


$$
F_F>F_M=F_R\quad\Longleftrightarrow\quad
q<1\text{ and }\Phi\text{ is nonunital}.
\tag{S9}
$$


At $q=1$, or for a unital $\Phi$, the objective operators coincide. Full spectral equality has exactly these same alternatives, as also follows from the purity identity below. There is no assertion that every nontrivial Ky Fan partial sum is strictly separated.

## B.3 Saturable quantitative contraction of both spectral extremes

The spectral identity (S7) yields a quantitative contraction. Suppose $w>0$, where


$$
\lambda=\lambda_{\max}(H_F),\qquad
w=\lambda_{\max}(H_F)-\lambda_{\min}(H_F),\qquad
k=\frac{(1-q^2)|v|^2}{16}.
\tag{S10}
$$


Define


$$
r=\frac{w-\sqrt{w^2-4k}}2
 =\frac{2k}{w+\sqrt{w^2-4k}}.
\tag{S11}
$$


The radicand is nonnegative. In fact, writing


$$
X=\lambda I_4-H_F,\qquad
Y=\lambda I_4-\mathscr S(H_F),\qquad
H=\alpha X+\beta Y=\lambda I_4-H_M,
$$


gives $0\le X,Y\le wI_4$, and $(X-Y)^2=|v|^2I_4/4$. The exact noncommutative variance identity is


$$
\alpha X^2+\beta Y^2
 =H^2+\alpha\beta(X-Y)^2=H^2+kI_4.
\tag{S12}
$$


Since $X^2\le wX$ and $Y^2\le wY$,


$$
H^2-wH+kI_4\le0.
\tag{S13}
$$


Apply (S13) to each eigenvector of $H$. Every eigenvalue $h$ obeys $h^2-wh+k\le0$; existence of those eigenvalues also proves the discriminant condition. Thus $rI_4\le H\le(w-r)I_4$, or equivalently


$$
\boxed{\begin{aligned}
\lambda_{\max}(H_F)-\lambda_{\max}(H_M)&\ge r,\\
\lambda_{\min}(H_M)-\lambda_{\min}(H_F)&\ge r,\\
\operatorname{spread}(H_M)&\le\sqrt{w^2-(1-q^2)|v|^2/4}.
\end{aligned}}
\tag{S14}
$$


In particular,


$$
F_F-F_M\ge r\ge\frac{k}{w}
 =\frac{(1-q^2)|v|^2}{16w}
 \ge\frac{(1-q^2)|v|^2}{16},
\tag{S15}
$$


because $H_F$ is a density matrix and $w\le1$. For $k>0$, the improvement $r>k/w$ is strict. If $w=0$, then $H_F=I_4/4$, its first marginal forces $v=0$, and all gaps are zero; use $r=0$ rather than divide by $w$.

### Saturation and equality information

The strengthened bound is attained, not just asymptotically approached. Take any replacement channel $\Phi(X)=\operatorname{Tr}(X)\tau$, with output Bloch length $u=|v|>0$. Then $T=0$,


$$
\operatorname{spec}(H_F)=\{(1+u)/4,(1+u)/4,(1-u)/4,(1-u)/4\},
$$


while $H_M$ has the same form with $u$ replaced by $|q|u$. Hence


$$
w=u/2,\qquad r=(1-|q|)u/4,
$$


and all three inequalities in (S14) are equalities. This establishes that (S14) is a saturable universal estimate. It does not claim that every feasible pair of independent parameters $(w,|v|)$ is realized by a saturating channel. At $q=0$, $H_F=(I_4+V)/4$ and $H_M=I_4/4$, so the same saturation holds for every $\Phi$.

For a general channel with $-1/3\le q<1$ and $w>0$, equality in the top-gap bound requires a unit vector $u_0$ satisfying


$$
Hu_0=ru_0,\quad X(wI_4-X)u_0=0,\quad Y(wI_4-Y)u_0=0.
\tag{S16}
$$


These conditions are also sufficient. Necessity follows because equality in (S13) on that vector makes both nonnegative summands $\alpha X(wI-X)$ and $\beta Y(wI-Y)$ vanish, with both weights strictly positive in the stated range. Thus a saturating vector lies in the extremal spectral subspaces of both $H_F$ and its spin flip. The analogous bottom-gap equality uses $Hu_0=(w-r)u_0$. At $q=1$ the gap bound is automatically an equality, and the condition on $Y$ is not implied. This is an algebraic equality criterion, not a complete structural classification of all saturating channels.

## B.4 Exact purity loss and physical boundaries

Taking the trace of the mixture variance identity yields


$$
\boxed{\operatorname{Tr}H_F^2-\operatorname{Tr}H_M^2
 =\alpha\beta\|H_F-\mathscr S(H_F)\|_2^2
 =\frac{(1-q^2)|v|^2}{4}.}
\tag{S17}
$$


Therefore the purity difference vanishes exactly for a unital $\Phi$ or $q=1$, throughout the physical interval $[-1/3,1]$. This also characterizes equality of the full spectra in (S8). The size of the purity loss is quadratic in the nonunital displacement; it does not require a preferred damping axis or a phase-covariance assumption.

The negative-depolarizing extension is mathematically valid but should not be advertised as a new entanglement-transmission regime. The normalized Choi matrix of $D_q$ is $qB+(1-q)I_4/4$; its partial transpose has eigenvalues $(1+q)/4$ three times and $(1-3q)/4$ once. For $-1/3\le q\le1/3$, it is PPT and hence separable, so $D_q$ is entanglement breaking by the two-qubit PPT theorem and the Choi characterization [R5,R6]. All three placements then have separable outputs. Strict inequality in (S9) compares raw Bell overlap, possibly below $1/2$; deterministic local replacement can change that score. The useful conclusion of the range extension is completeness of the spectral theorem, not a claim of positive quantum capacity or useful teleportation.

## B.5 Stability of raw fully entangled fraction for arbitrary nearby channel pairs

Let $E,F$ be arbitrary qubit CPTP channels and put


$$
\epsilon=\|E-D_q\|_\diamond+\|F-\Phi\|_\diamond.
\tag{S18}
$$


Telescoping the product map or either composition in (S1), and using the diamond norm one of a CPTP channel, shows that each of the three perturbed maps is within diamond distance $\epsilon$ of its base map. Thus every fixed-source output is within trace norm $\epsilon$.

For states $\rho,\sigma$ and any projector $P$, the difference $\rho-\sigma$ has trace zero, so $|\operatorname{Tr}P(\rho-\sigma)|\le\|\rho-\sigma\|_1/2$. Taking suprema over the same sources and Bell orientations preserves that bound. Each optimized fraction therefore changes by at most $\epsilon/2$. It follows that


$$
F_F(E,F)-F_M(E,F)\ge r-\epsilon,\qquad
F_F(E,F)-F_R(E,F)\ge r-\epsilon.
\tag{S19}
$$


In particular, the nonunital strict preference is stable whenever $\epsilon< r$, without requiring either perturbed channel to retain covariance. This does **not** extend the complete spectral majorization to nonsymmetric channel pairs: target Bell orientations need not produce unitarily equivalent adjoint operators there. Equation (S19) is only an optimized-score stability statement.

## B.6 State continuity lemmas needed for LOCC incomparability

### B.6.1 Negativity: a dimension-specific global Lipschitz bound

For any two-qubit states,


$$
|N(\rho)-N(\sigma)|
 \le\tfrac12\|(\rho-\sigma)^{T_B}\|_1
 \le\|\rho-\sigma\|_1.
\tag{S20}
$$


For the last step, $\|Z^{T_B}\|_1\le2\|Z^{T_B}\|_2=2\|Z\|_2\le2\|Z\|_1$ in dimension four. Convexity and LOCC monotonicity of negativity are established results [R3], not novel claims in this note.

### B.6.2 Concurrence: a local bound valid for arbitrary full-rank states

The following estimate uses the established Wootters formula [R1] and the standard Mirsky trace-norm singular-value inequality [R4]. These are external inputs, rather than formulas claimed as newly proved here.

For positive definite two-qubit density matrices, write $m_\rho=\lambda_{\min}(\rho)$ and $m_\sigma=\lambda_{\min}(\sigma)$. Then


$$
\boxed{|C(\rho)-C(\sigma)|
 \le\frac{2\|\rho-\sigma\|_1}{\sqrt{m_\rho}+\sqrt{m_\sigma}}.}
\tag{S21}
$$


**Derivation.** Let $S=\sigma_y\otimes\sigma_y$ and $K_\rho=\sqrt\rho\,S\sqrt{\bar\rho}$. Since


$$
K_\rho K_\rho^\dagger=\sqrt\rho\,\widetilde\rho\,\sqrt\rho,
$$


the descending singular values $s_i(K_\rho)$ are the four nonnegative quantities in Wootters' formula


$$
C(\rho)=\max\{0,s_1(K_\rho)-s_2(K_\rho)-s_3(K_\rho)-s_4(K_\rho)\}.
$$


The positive-part function is one-Lipschitz, and Mirsky's inequality gives


$$
|C(\rho)-C(\sigma)|
\le\sum_i|s_i(K_\rho)-s_i(K_\sigma)|
\le\|K_\rho-K_\sigma\|_1
\le2\|\sqrt\rho-\sqrt\sigma\|_2.
\tag{S22}
$$


The last inequality expands the difference into two terms and applies Schatten Hölder; each square root of a density matrix has Hilbert–Schmidt norm one. Set $Z=\sqrt\rho-\sqrt\sigma$. The exact Sylvester equation is


$$
\rho-\sigma=\sqrt\rho\,Z+Z\sqrt\sigma.
$$


Diagonalize the left and right square roots independently; in the corresponding Hilbert–Schmidt coordinates every coefficient is at least $\sqrt{m_\rho}+\sqrt{m_\sigma}$. Thus


$$
\|Z\|_2\le\frac{\|\rho-\sigma\|_2}{\sqrt{m_\rho}+\sqrt{m_\sigma}}
\le\frac{\|\rho-\sigma\|_1}{\sqrt{m_\rho}+\sqrt{m_\sigma}}.
$$


Combining this with (S22) proves (S21). The estimate is local and becomes uninformative as the minimum eigenvalues vanish. No global Lipschitz claim for concurrence at singular states is being made. The exact states needed below are full rank, so no square-root continuity estimate at the boundary is necessary.

### B.6.3 All-source concurrence optimum for either endpoint

For any qubit CPTP channel $\Lambda$, let $J_\Lambda=(\mathrm{id}\otimes\Lambda)B$. The established Konrad factorization law [R2, Eq. (8)] gives


$$
C[(\mathrm{id}\otimes\Lambda)(|\psi\rangle\langle\psi|)]
 =C(|\psi\rangle)C(J_\Lambda).
$$


Convexity extends the upper bound to every mixed source, and the Bell source attains it. Therefore


$$
\max_{\rho\text{ on }\mathbb C^2\otimes\mathbb C^2}
C[(\mathrm{id}\otimes\Lambda)(\rho)]=C(J_\Lambda).
\tag{S23}
$$


This applies separately to both composition orders. Concurrence is a convex-roof entanglement monotone; in particular it cannot increase under deterministic LOCC between two-qubit initial and final states. This can also be deduced from Wootters' strictly increasing relation between concurrence and entanglement of formation and LOCC monotonicity of the latter. Source optimization and deterministic output processing therefore cannot exceed the right side of (S23).

## B.7 Exact reference point and both composition orders

Use the base pair


$$
E_0=D_{4/5},\quad F_0=A_{1/16},\qquad
A_s(X)=\begin{pmatrix}X_{00}+(1-s)X_{11}&\sqrt sX_{01}\\
\sqrt sX_{10}&sX_{11}\end{pmatrix}.
\tag{S24}
$$


The analytic certificate in Section 7.1 and the independent rational certificate checked in the reproduction package establishes the **all-source** bound


$$
\max_\rho N[\mathcal M_{E_0,F_0}(\rho)]\le\frac3{125}.
\tag{S25}
$$


The positive-semidefinite decomposition in the parent case reproduction package, [rational_psd_certificate.json](reproduction/rational_psd_certificate.json), proves (S25). Its exact reconstruction is checked by [verify_psd_certificate.py](reproduction/verify_psd_certificate.py), with output [exact_psd_reconstruction.json](reproduction/exact_psd_reconstruction.json); the Choi normalization is specified in Section 9. No sampling assertion is substituted for (S25).

The fixed forward source


$$
|\psi_E\rangle=\sqrt{61/72}|00\rangle+\sqrt{11/72}|11\rangle
$$


has output negativity $97/3840$. Thus the reference negativity margin is


$$
g_N=\frac{97}{3840}-\frac3{125}=\frac{121}{96000}.
\tag{S26}
$$


The normalized forward and reverse Choi matrices are, in the computational basis,


$$
J_F=\frac1{320}\begin{pmatrix}
159&0&0&32\\0&1&0&0\\0&0&151&0\\32&0&0&9
\end{pmatrix},\qquad
J_R=\frac1{40}\begin{pmatrix}
18&0&0&4\\0&2&0&0\\0&0&17&0\\4&0&0&3
\end{pmatrix}.
\tag{S27}
$$


They have minimum eigenvalues $1/320$ and $1/20$, respectively. The partial transpose of $J_R$ has eigenvalues


$$
\operatorname{spec}(J_R^{T_B})=\{1/40,3/40,9/20,9/20\}.
\tag{S28}
$$


In particular the reverse channel lies strictly inside the PPT region, is entanglement breaking [R5,R6], and its all-source concurrence and negativity maxima are zero.

For the midpoint source


$$
|\psi_M\rangle=\frac{\sqrt3}{2}|00\rangle+\frac12|11\rangle,
$$


the output is


$$
\rho_M=\frac1{640}\begin{pmatrix}
447&0&0&32\sqrt3\\0&1&0&0\\0&0&183&0\\32\sqrt3&0&0&9
\end{pmatrix},\qquad \lambda_{\min}(\rho_M)=\frac1{640}.
\tag{S29}
$$


Applying Wootters' formula to these X states gives


$$
C_F=C(J_F)=\frac15-\frac{\sqrt{151}}{160},\qquad
C_M=C(\rho_M)=\frac{\sqrt3}{10}-\frac{\sqrt{183}}{320}.
\tag{S30}
$$


The gap has the certified rational lower bound


$$
g_C=C_M-C_F
 =\frac{32\sqrt3-\sqrt{183}-64+2\sqrt{151}}{320}
 >\frac{309}{40000}.
\tag{S31}
$$


Indeed $\sqrt3>433/250$, $\sqrt{183}<1691/125$, and $\sqrt{151}>1536/125$; each follows by squaring positive numbers. The minimum eigenvalues in (S27),(S29) can be checked without radicals: subtract the claimed singleton eigenvalue and check the remaining two-by-two block. Its determinant is respectively $240/320^2$, zero for the reverse block, and $496/640^2$, with nonnegative diagonal entries.

## B.8 Arbitrary-channel robustness theorem with an explicit radius

**Theorem.** Let $E,F$ be arbitrary qubit CPTP channels satisfying


$$
\epsilon=\|E-D_{4/5}\|_\diamond+
\|F-A_{1/16}\|_\diamond\le\frac1{6000}.
\tag{S32}
$$


Then the midpoint attainable set and the combined endpoint-choice attainable set are incomparable by inclusion. The latter set permits a choice of either endpoint before the run, classical randomization of that choice, and arbitrary deterministic LOCC after transmission. The forward-endpoint set alone is also incomparable with the midpoint set by the same two witnesses. No separate incomparability claim is made for the reverse endpoint, which remains entanglement breaking. The witnesses remain the two fixed sources above; no perturbed-source optimization is necessary.

The conclusion holds throughout the closed relative ball (S32) in the set of pairs of qubit CPTP channels, and therefore in a nonzero relative open neighbourhood. The channels in that neighbourhood need not be depolarizing, amplitude damping, phase covariant, unital, or simultaneously diagonalizable.

### B.8.1 Uniform control of every source and both endpoint orders

For every source $\rho$, telescoping gives


$$
\|\mathcal M_{E,F}(\rho)-\mathcal M_{E_0,F_0}(\rho)\|_1\le\epsilon.
\tag{S33}
$$


Both composite channels also satisfy


$$
\|F\circ E-F_0\circ E_0\|_\diamond\le\epsilon,
\qquad
\|E\circ F-E_0\circ F_0\|_\diamond\le\epsilon.
\tag{S34}
$$


Hence their normalized Choi states $J'_F,J'_R$ lie within trace norm $\epsilon$ of (S27). Every fixed endpoint witness output has the same trace-norm error bound. These are worst-case bounds, not average-source statements.

### B.8.2 Endpoint witness excluded from all midpoint outputs

By (S20), (S25), and (S26),


$$
N[\mathcal F_{E,F}(\psi_E)]
-\sup_\rho N[\mathcal M_{E,F}(\rho)]
\ge g_N-2\epsilon
\ge\frac{89}{96000}>0.
\tag{S35}
$$


Here $\psi_E$ abbreviates its rank-one projector. Negativity monotonicity preserves the midpoint upper bound under every deterministic LOCC protocol. The forward witness belongs to the endpoint attainable set and cannot belong to the midpoint attainable set.

### B.8.3 Midpoint concurrence excluded from the forward endpoint

Let $\rho'_M=\mathcal M_{E,F}(\psi_M)$. Weyl's inequality and $\|Z\|_{\mathrm{op}}\le\|Z\|_1$ yield


$$
\lambda_{\min}(\rho'_M)\ge\frac1{640}-\frac1{6000}
 =\frac{67}{48000},\qquad
\lambda_{\min}(J'_F)\ge\frac1{320}-\frac1{6000}
 =\frac{71}{24000}.
\tag{S36}
$$


Thus (S21) applies in all directions of perturbation. Elementary rational estimates give


$$
\frac2{\sqrt{1/640}+\sqrt{67/48000}}<\frac{1404}{53}<27,
$$



$$
\frac2{\sqrt{1/320}+\sqrt{71/24000}}<\frac{684}{37}<19.
\tag{S37}
$$


For example, the four square roots in order exceed $1/26,1/27,1/18,1/19$. It follows that


$$
C(\rho'_M)\ge C_M-27\epsilon,\qquad
\sup_\rho C[\mathcal F_{E,F}(\rho)]=C(J'_F)\le C_F+19\epsilon.
\tag{S38}
$$


Combining (S31),(S32),(S38), the concurrence margin is strictly larger than


$$
\frac{309}{40000}-\frac{46}{6000}=\frac7{120000}>0.
\tag{S39}
$$


The all-source supremum in (S38) uses (S23) for the actual perturbed composite channel, not only for the reference channel or a restricted Schmidt family.

### B.8.4 The reverse endpoint remains entanglement breaking

Partial transpose is a Hilbert–Schmidt isometry. Therefore


$$
\|(J'_R-J_R)^{T_B}\|_{\mathrm{op}}
 \le\|(J'_R-J_R)^{T_B}\|_2
 =\|J'_R-J_R\|_2\le\epsilon.
\tag{S40}
$$


Equations (S28),(S40) imply


$$
\lambda_{\min}((J'_R)^{T_B})\ge\frac1{40}-\epsilon
 \ge\frac{149}{6000}>0.
\tag{S41}
$$


The perturbed reverse Choi state remains PPT and hence separable; the reverse composite channel remains entanglement breaking [R5,R6]. Its concurrence and negativity maxima are exactly zero for all sources. Thus the midpoint concurrence witness also exceeds every reverse-endpoint output. The forward upper bound $C_F+19\epsilon$ is positive, so it bounds either endpoint and any classical mixture of them.

### B.8.5 Passing from monotone bounds to incomparable attainable sets

Let $\mathcal L_M(E,F)$ denote outputs obtained from any midpoint source followed by deterministic LOCC. Let $\mathcal L_{\mathrm{end}}(E,F)$ allow either endpoint source, deterministic LOCC, and classical randomization of the choices. Convexity and LOCC monotonicity of $N,C$ preserve the upper bounds just proved. Consequently


$$
\mathcal F_{E,F}(\psi_E)\in
\mathcal L_{\mathrm{end}}(E,F)\setminus\mathcal L_M(E,F),
$$



$$
\mathcal M_{E,F}(\psi_M)\in
\mathcal L_M(E,F)\setminus\mathcal L_{\mathrm{end}}(E,F).
\tag{S42}
$$


Continuity of the monotones also preserves the exclusion from closures of these sets if limiting deterministic protocols are admitted. This proves genuine set incomparability for this one-copy operational scope, rather than only a reversal of two raw numerical scores.

As one concrete admissible perturbation class, if $E=(1-\eta_1)D_{4/5}+\eta_1E_1$ and $F=(1-\eta_2)A_{1/16}+\eta_2F_1$ for arbitrary qubit CPTP $E_1,F_1$, then $\epsilon\le2(\eta_1+\eta_2)$. The sufficient condition $\eta_1+\eta_2\le1/12000$ follows. This conservative fraction is a certified mathematical tolerance, not an experimentally established error budget or an optimized radius.




- **[R1] W. K. Wootters**, “Entanglement of Formation of an Arbitrary State of Two Qubits,” *Physical Review Letters* **80**, 2245 (1998). [Primary arXiv full text](https://arxiv.org/pdf/quant-ph/9709029), Eq. (10), with the spin-flip definition and the relation to entanglement of formation. Full text retrieved. The concurrence formula is an established input.
- **[R2] T. Konrad et al.**, “A Factorization Law for Entanglement Decay,” [primary preprint arXiv:0708.0180](https://arxiv.org/pdf/0708.0180), Eqs. (8)–(9). Full text retrieved. The one-sided factorization and mixed-source bound are established inputs; (S23) is their immediate optimized-source consequence.
- **[R3] G. Vidal and R. F. Werner**, “A computable measure of entanglement,” [primary preprint quant-ph/0102117](https://arxiv.org/pdf/quant-ph/0102117), Section II and Proposition 3. Full text retrieved. Supplies negativity convexity and LOCC monotonicity.
- **[R4] S. Foucart**, “Concave Mirsky Inequality and Low-Rank Recovery,” *SIAM Journal on Matrix Analysis and Applications* **39** (2018), 99–103, [DOI 10.1137/16M1090004](https://doi.org/10.1137/16M1090004), [author-hosted full text](https://foucart.github.io/publi/Mirsky.pdf). Full text retrieved; the first page explicitly states the classical trace-norm singular-value inequality used in (S22). L. Mirsky's original “Symmetric gauge functions and unitarily invariant norms,” *Quarterly Journal of Mathematics* **11** (1960), 50–59, has [DOI 10.1093/qmath/11.1.50](https://doi.org/10.1093/qmath/11.1.50); only its bibliographic metadata was accessible, so the accessible author paper is the direct verification source here.
- **[R5] M. Horodecki, P. Horodecki, R. Horodecki**, “Separability of mixed states: necessary and sufficient conditions,” [primary preprint quant-ph/9605038](https://arxiv.org/pdf/quant-ph/9605038). Full text retrieved. Supplies PPT iff separable in dimensions $2\times2$.
- **[R6] M. Horodecki, P. W. Shor, M. B. Ruskai**, “Entanglement Breaking Channels,” [primary preprint quant-ph/0302031](https://arxiv.org/pdf/quant-ph/0302031), Theorem 4, especially equivalence B–C. Full text retrieved. Supplies the equivalence of entanglement breaking and separability of the normalized Choi state.

The rational witness data, spectral bounds and stability constants above are derived here or reconstructed in the explicitly linked reproduction files. They are not attributed to the external background sources.


# Appendix C. Lossless phase twirling for all X-form channels

## C.1. Result and contribution boundary

The phase-covariant alignment theorem in Appendix A extends to every completely positive qubit map whose Choi matrix has X form. The extension allows the previously absent conjugate-coherence coefficient. A shifted partial-transpose determinant remains quadratic in the source-misalignment variable, and its leading coefficient admits an exact phase-dependent factorization. A threshold-continuity argument proves the zero-negativity branch without importing a general entanglement-annihilation theorem.

The operational consequence is stronger than a larger list of solvable channels. After a specified unitary normalization, phase twirling removes the conjugate-coherence coefficient **without changing either the globally optimized output negativity or the globally optimized deterministic-LOCC singlet fraction**. This holds at the midpoint and at both endpoints, so the complete ordering of these three source placements is unchanged for both tasks. The optimized values reduce to the already solved phase-covariant formulas.

The unitary-equivalence class covered here contains every unital qubit channel and every generalized extreme qubit channel, as well as nonunital X channels of higher Choi rank. It does not contain every qubit channel. The result does not identify full reachable sets, other entanglement measures, channel capacities, or postselected-only objectives.

The qualitative entanglement-annihilation threshold is consistent with prior local-noise theory and is not claimed as a new zero/nonzero classification. The quantitative conclusion is the quantitative pointwise alignment, the exact preservation of two globally optimized tasks under twirling, and its extension across all three source placements. The general arbitrary-qubit SDP inequality of Masajada–Fellous-Asiani–Streltsov remains unresolved by this note.

## C.2. Conventions and exact class

Use computational-basis matrix units $E_{ij}=|i\rangle\langle j|$. All partial transposes $\Gamma$ act on the second qubit. Set


$$
D_q(X)=qX+b\operatorname{Tr}(X)I,\qquad
0\le q\le1,\quad a=(1+q)/2,\quad b=(1-q)/2.
\tag{C1}
$$


For a positive, possibly unnormalized, two-qubit operator $R$, define homogeneous negativity


$$
\mathcal N(R)=\frac{\|R^\Gamma\|_1-\operatorname{Tr}R}{2}.
\tag{C2}
$$


The symbol $\psi$ denotes either a normalized vector or its rank-one projector when the meaning is clear. No output of an adjoint map is renormalized.

An X-form CP map in the real nonnegative convention is


$$
\begin{aligned}
L(E_{00})&=pE_{00}+hE_{11},&
L(E_{11})&=rE_{00}+tE_{11},\\
L(E_{01})&=\kappa E_{01}+\ell E_{10},&
L(E_{10})&=\kappa E_{10}+\ell E_{01},
\end{aligned}
\tag{C3}
$$


with


$$
p,h,r,t,\kappa,\ell\ge0,\qquad
\kappa^2\le pt,\quad \ell^2\le hr.
\tag{C4}
$$


These are exactly the CP conditions, since the unnormalized Choi matrix is


$$
C_L=\begin{pmatrix}
p&0&0&\kappa\\
0&h&\ell&0\\
0&\ell&r&0\\
\kappa&0&0&t
\end{pmatrix}.
\tag{C5}
$$


There is no trace-preservation assumption until explicitly imposed. For a channel, additionally $p+h=r+t=1$. More generally, complex coherence coefficients can be made real and nonnegative by independent diagonal input and output unitaries: their phases change by two independent sums/differences of the input and output phases. The tasks considered below are invariant under these channel input/output unitary changes, because the source is arbitrary and output local unitaries are allowed.

Put


$$
P=\sqrt{pt},\qquad H=\sqrt{hr}.
\tag{C6}
$$


Conjugating the output of $L$ by the Pauli matrix $X$ replaces


$$
(p,h,r,t,\kappa,\ell)
\longmapsto(h,p,t,r,\ell,\kappa)
\tag{C7}
$$


and exchanges $P,H$, without changing any output negativity or the input parameters. We may therefore arrange


$$
P\ge H.
\tag{C8}
$$


This normalization does **not** itself assert $\kappa\ge\ell$. That inequality is only forced in the nonzero-negativity branch, where $\kappa>H\ge\ell$. For a channel, (C8) is equivalent to $p+t\ge1$, or nonnegative longitudinal Bloch multiplier. The choice of which coherence to delete depends on this normalization.

## C.3. Elementary spectral facts and source coordinates

**Lemma C1 (one possible negative eigenvalue).** The partial transpose of a positive two-qubit operator has at most one strictly negative eigenvalue. Hence


$$
\mathcal N(R)=[-\lambda_{\min}(R^\Gamma)]_+.
\tag{C9}
$$


If $n>0$, then $\det(R^\Gamma+nI)\ge0$ implies $R^\Gamma+nI\succeq0$.

**Proof.** Every two-dimensional complex subspace of $\mathbb C^2\otimes\mathbb C^2$ contains a nonzero product vector. Identify vectors with two-by-two coefficient matrices. If one of two independent spanning matrices is singular, the assertion is immediate. Otherwise $\det(A+zB)$, with nonzero quadratic coefficient $\det B$, has a complex root, giving a nonzero rank-one matrix. If the partial transpose had two negative eigenvectors, their span would contain a product vector $u\otimes v$ with strictly negative expectation, contradicting


$$
\langle u\otimes v|R^\Gamma|u\otimes v\rangle
=\langle u\otimes\bar v|R|u\otimes\bar v\rangle\ge0.
$$


For $n>0$, the other three eigenvalues of the shifted matrix are strictly positive, so its determinant controls the sign of the remaining eigenvalue. This also proves (C9). ∎

**Lemma C2 (triangular source coordinates).** Up to a unitary on the first qubit, every normalized pure two-qubit vector has the form


$$
v(c,w,\theta)=\sqrt{1-c-w}|00\rangle
+\sqrt w e^{i\theta}|10\rangle+\sqrt c|11\rangle,
\quad 0\le c\le1,\quad0\le w\le1-c.
\tag{C10}
$$


This first-qubit unitary preserves the output partial-transpose spectrum of $D_q\otimes L$, and it preserves the squared Schmidt coefficients of the input.

**Proof.** Apply a unitary to the two components of the second column of the input coefficient matrix, taking that column to $(0,\sqrt c)^T$. The remaining first-basis-vector phase makes the top-left entry real and nonnegative. The bottom-left entry retains an unrestricted phase $\theta$; no covariance of $L$ is assumed. A zero second column is covered by the same conclusion directly. Covariance of $D_q$ under every first-qubit unitary proves the spectral assertion. ∎

Write $\psi_c=v(c,0,0)$. The largest squared Schmidt coefficient in these coordinates is


$$
\mu(v(c,w,\theta))
=\frac{1+\sqrt{1-4c(1-c-w)}}2
\ge\max(c,1-c)=\mu(\psi_c).
\tag{C11}
$$


This follows from the determinant $c(1-c-w)$ of either reduced density matrix. Notice the direction of the inequality: alignment lowers the denominator used in the processed-fidelity witness formula.

## C.4. Exact shifted-determinant certificate

Fix $c,\theta$, let $x=\sqrt{1-c-w},\ y=\sqrt w,\ z=\sqrt c$, and write $u=e^{i\theta}$. Also put


$$
P_c=p(1-c)+rc,\qquad Q_c=h(1-c)+tc.
$$


The shifted partial transpose
$M_n=[(D_q\otimes L)(vv^\dagger)]^\Gamma+nI$ is exactly


$$
\begin{pmatrix}
n+qpx^2+bP_c&byz(\kappa/u+\ell u)&qpxy/u&q\ell xz\\
byz(\kappa u+\ell/u)&n+qhx^2+bQ_c&q\kappa xz&qhxy/u\\
qpxyu&q\kappa xz&n+q(py^2+rz^2)+bP_c&ayz(\kappa/u+\ell u)\\
q\ell xz&qhxyu&ayz(\kappa u+\ell/u)&n+q(hy^2+tz^2)+bQ_c
\end{pmatrix}.
\tag{C12}
$$


**Lemma C3 (quadratic identity).** Its determinant is a polynomial of degree at most two in $w$. The coefficient of $w^2$ is


$$
C_2(c,\theta)=c^2
\left[q^2hr-|a\kappa+b\ell e^{2i\theta}|^2\right]
\left[q^2pt-|b\kappa+a\ell e^{2i\theta}|^2\right].
\tag{C13}
$$


For $c<1$, set


$$
\begin{aligned}
d_{00}&=ap(1-c)+brc,&d_{11}&=bh(1-c)+atc,\\
d_{01}&=ah(1-c)+btc,&d_{10}&=bp(1-c)+arc.
\end{aligned}
\tag{C14}
$$


The endpoint at $w=0$ is


$$
\begin{aligned}
D_0={}&\left[(n+d_{00})(n+d_{11})-q^2\ell^2c(1-c)\right]\\
&\quad\cdot\left[(n+d_{01})(n+d_{10})-q^2\kappa^2c(1-c)\right].
\end{aligned}
\tag{C15}
$$


At $w=1-c$, the input is the product vector
$|1\rangle\otimes(\sqrt{1-c}e^{i\theta}|0\rangle+\sqrt c|1\rangle)$.
Let $L_c$ be the image under $L$ of its second-qubit projector. With


$$
\tau=\operatorname{Tr}L_c=P_c+Q_c,\quad
d=\det L_c=P_cQ_c-c(1-c)|\kappa e^{i\theta}+\ell e^{-i\theta}|^2\ge0,
$$


the endpoint determinant is


$$
D_P=(n^2+an\tau+a^2d)(n^2+bn\tau+b^2d)\ge0.
\tag{C16}
$$


The complete interpolation identity is


$$
\det M_n(c,w,\theta)
=\frac{1-c-w}{1-c}D_0+\frac{w}{1-c}D_P
-C_2(c,\theta)w(1-c-w).
\tag{C17}
$$


**Verification.** Expand (C12) as a determinant in the polynomial variables $x,y,z$ and Laurent variable $u$. Only even powers of $x,y,z$ survive. Substitute $x^2=1-c-w,y^2=w,z^2=c$, collect powers of $w$, and factor the quadratic coefficient. This gives (C13); $u^2+u^{-2}=2\cos(2\theta)$ gives its absolute-value form. The block decomposition at $w=0$ gives (C15). The product input at $w=1-c$ gives $D_q(|1\rangle\langle1|)\otimes L_c=\operatorname{diag}(b,a)\otimes L_c$, whose shifted determinant is (C16). A quadratic is determined by its leading coefficient and its two endpoint values, giving (C17). The accompanying symbolic certificate reconstructs the matrix from the map, verifies the even-power cancellation, and checks these identities exactly; no floating-point step is used. ∎

## C.5. Main alignment theorem, including the zero branch

**Theorem C4 (global pointwise alignment for X maps).** For every CP map (C3)–(C4), every $q\in[0,1]$, and every admissible $c,w,\theta$,


$$
\mathcal N[(D_q\otimes L)(v(c,w,\theta))]
\le\mathcal N[(D_q\otimes L)(\psi_c)].
\tag{C18}
$$


No strict positivity of the individual diagonal parameters, trace-preservation, unitality, or equality of the two transverse multipliers is required.

**Proof.** The output flip (C7) preserves both sides, so assume $P\ge H$.

**Case 1: $\kappa\le H$.** Then $T\circ L$ is CP: its two Choi-block conditions are $\kappa^2\le hr$ and $\ell^2\le pt$, and the latter follows from $\ell\le H\le P$. Thus every output of $D_q\otimes L$ is PPT and both sides of (C18) are zero.

**Case 2: $\kappa>H$.** Define


$$
q_c=\frac{P+H}{2\kappa+P-H}.
\tag{C19}
$$


Here $P\ge\kappa>H$, so $P>0$, the denominator is positive, and $1/3\le q_c<1$. First suppose $q>q_c$, equivalently


$$
q\kappa>bP+aH.
\tag{C20}
$$


By CP and (C20), for every phase $\theta$,


$$
\begin{aligned}
|a\kappa+b\ell e^{2i\theta}|
&\ge a\kappa-b\ell
\ge a\kappa-bH>qH,\\
|b\kappa+a\ell e^{2i\theta}|
&\le b\kappa+a\ell
\le bP+aH< q\kappa\le qP.
\end{aligned}
\tag{C21}
$$


The first strict inequality uses $a\kappa-bH-qH=a(\kappa-H)>0$. The first bracket of (C13) is negative and the second is positive. Consequently $C_2\le0$, also when $c=0$.

Choose $n>\mathcal N[(D_q\otimes L)(\psi_c)]$, so $n>0$. The aligned shifted partial transpose is positive definite, hence $D_0\ge0$; the product endpoint has $D_P\ge0$. Identity (C17) therefore gives $\det M_n\ge0$. Lemma C1 implies $M_n\succeq0$. Let $n$ decrease to the aligned negativity to obtain (C18) for $q>q_c$. At $c=1$ only $w=0$ is admissible, so no interpolation denominator is needed.

It remains to treat $q\le q_c$, without assuming an external all-source EA theorem. For every $q$, the even block of the aligned partial transpose is PSD, because


$$
d_{00}d_{11}\ge a^2pt\,c(1-c)
\ge q^2\ell^2c(1-c).
\tag{C22}
$$


Here $a\ge q$ and $\ell\le H\le P$. For the odd block, the arithmetic-geometric mean inequality gives


$$
\begin{aligned}
d_{01}d_{10}
&=ab\,hp(1-c)^2+ab\,rt c^2+(a^2hr+b^2pt)c(1-c)\\
&\ge(aH+bP)^2c(1-c).
\end{aligned}
\tag{C23}
$$


At $q=q_c$, equality $q_c\kappa=b_cP+a_cH$ therefore makes the aligned odd block PSD. Thus the aligned negativity is zero at $q_c$. Applying the already proved (C18) for $q>q_c$ and taking $q\downarrow q_c$ shows that **every** pure-source output at $q_c$ is PPT. Convexity gives the same assertion for mixed sources.

For $0\le q< q_c$,


$$
D_q=D_{q/q_c}\circ D_{q_c}.
\tag{C24}
$$


The additional local CP map on the first system preserves positivity after partial transposition on the second system. Hence all outputs are PPT for these $q$ as well. Both sides of (C18) are zero. This finishes the proof. ∎

**Boundary audit.** The proof uses no division by $p,h,r,t,P,H$. It covers rank-deficient maps and vanishing coherences directly. If $P=H$, CP forces $\kappa\le H$, so Case 1 applies. If $P=H=0$, both coherences vanish and again Case 1 applies. In Case 2, $q_c>0$, so (C24) is well defined. The point $q=1$ is included in (C20); $q=0$ is included in (C24). The endpoints $c=0,1$ are product states; the determinant proof also covers $c=0$ with $C_2=0$. The proof never infers positivity from an unshifted determinant at $n=0$.

**Corollary C5 (threshold, stated for comparison with prior theory).** In convention (C8), $D_q\otimes L$ sends every positive input to a PPT output exactly when


$$
q\kappa\le bP+aH.
\tag{C25}
$$


Without selecting the larger-product block, the symmetric statement is


$$
q\left(2\max(\kappa,\ell)+|P-H|\right)\le P+H.
\tag{C26}
$$


**Proof.** Sufficiency is contained in the proof of Theorem C4. For necessity in the only possible nontrivial case, $\kappa>H$, divide the odd-block determinant by $c(1-c)$, for $0< c<1$. Its diagonal product has infimum


$$
\inf_{0< c<1}\frac{d_{01}d_{10}}{c(1-c)}=(aH+bP)^2.
\tag{C27}
$$


Indeed, the remaining variable term is
$ab[hp(1-c)/c+rt c/(1-c)]$, with infimum $2abPH$. If both products are positive the minimum occurs at $c=\sqrt{hp}/(\sqrt{hp}+\sqrt{rt})$; if one product vanishes the infimum is approached at a boundary, and if $ab=0$ it is immediate. A strict violation of (C25) therefore gives a negative determinant for an interior aligned source. If $\kappa\le H$, (C25) holds automatically since $qH\le bP+aH$. Exchanging $(P,\kappa)$ with $(H,\ell)$ proves (C26). ∎

## C.6. Exact removal of conjugate coherence

Assume (C8). Define $L_0$ by deleting $\ell$ from (C3), leaving $p,h,r,t,\kappa$ unchanged. It remains CP by (C4). For a channel, this deletion is a physical phase twirl. With $U=\operatorname{diag}(1,i)$ and $\operatorname{Ad}_U(X)=UXU^\dagger$,


$$
\Phi_0=\frac12\left(\Phi+
\operatorname{Ad}_{U^\dagger}\circ\Phi\circ\operatorname{Ad}_{U}\right).
\tag{C28}
$$


The first term has coefficient $\ell$, the second $-\ell$; both have the same $\kappa$ and diagonal action. Thus a two-point average suffices. The continuous phase twirl gives the same map.

By (C22), the aligned partial transpose has no negative eigenvalue in its $\ell$-dependent even block. Its possible negative eigenvalue is entirely in the block


$$
B_L(c)=\begin{pmatrix}
A_L(c)&q\kappa\sqrt{c(1-c)}\\
q\kappa\sqrt{c(1-c)}&B_L^{\rm diag}(c)
\end{pmatrix},
\quad
\begin{cases}
A_L(c)=ah(1-c)+btc,\\
B_L^{\rm diag}(c)=bp(1-c)+arc.
\end{cases}
\tag{C29}
$$


Define


$$
\nu_{q,L}(c)=\frac12\left[
\sqrt{(A_L(c)-B_L^{\rm diag}(c))^2+4q^2\kappa^2c(1-c)}
-A_L(c)-B_L^{\rm diag}(c)\right]_+.
\tag{C30}
$$


It is independent of $\ell$.

**Theorem C6 (negativity is exactly preserved by twirling).** For every normalized two-qubit input state, optimized over all such states,


$$
\max_\rho\mathcal N[(D_q\otimes L)(\rho)]
=\max_{0\le c\le1}\nu_{q,L}(c)
=\max_\rho\mathcal N[(D_q\otimes L_0)(\rho)].
\tag{C31}
$$


**Proof.** Homogeneous negativity is convex, so a maximizing source can be pure. Lemma C2 and Theorem C4 reduce every pure source to an aligned source without decreasing the objective. Equations (C22), (C29) and (C30) evaluate its negativity. Both $L$ and $L_0$ have the same resulting function, proving the equality. Compactness gives attainment. ∎

The normalization (C8) is essential for deleting this particular coefficient. For example, the bit-flip unitary channel has $p=t=\kappa=0$, $h=r=\ell=1$, so $P< H$. Deleting $\ell$ in that frame makes the channel entanglement breaking, whereas the original $D_q\otimes\operatorname{Ad}_X$ has positive output negativity for $q>1/3$. The required output flip first turns this example into the identity channel, whose retained coefficient is $\kappa=1$. In the original frame with $P< H$, the equivalent prescription keeps $\ell$ and removes $\kappa$.

## C.7. Deterministic LOCC singlet fraction

For a two-qubit state $\rho$, let $f_*(\rho)$ be the supremum of its fully entangled fraction over all deterministic trace-preserving LOCC output protocols. For a channel $\mathcal A$ on two qubits set


$$
F^*_{\mathcal A}=\max_\rho f_*(\mathcal A(\rho)).
\tag{C32}
$$


The only external optimization ingredient here is the Verstraete–Verschelde theorem [S1, Theorem 2]:


$$
f_*(\rho)=\frac12-\min_X\operatorname{Tr}(X\rho^\Gamma),
\quad0\le X\le I,\quad-\frac I2\le X^\Gamma\le\frac I2.
\tag{C33}
$$


A positive improvement admits a rank-one optimum, attained by a local filter with a separable failure output. This is deterministic LOCC, with failure included in the average.

For completeness, the required all-source reduction follows algebraically. If $X=s|\phi\rangle\langle\phi|$ and $\phi$ is normalized, its constraints are precisely $0\le s\le1/(2\mu(\phi))$. Indeed the partial-transpose eigenvalues of $\phi$ are $\mu,1-\mu,\sqrt{\mu(1-\mu)},-\sqrt{\mu(1-\mu)}$, and $\mu\ge1/2$. Optimizing first over the source in (C33), then over $s$, gives


$$
F^*_{\mathcal A}-\frac12
=\max_{\phi\text{ pure}}
\frac{[-\lambda_{\min}(\mathcal A^*(\phi^\Gamma))]_+}{2\mu(\phi)}.
\tag{C34}
$$


For $\mathcal A=D_q\otimes\Phi$, put $\widetilde\Phi^*=T\circ\Phi^*\circ T$, which is CP. Then


$$
\mathcal A^*(\phi^\Gamma)
=[(D_q\otimes\widetilde\Phi^*)(\phi)]^\Gamma,
$$


and Lemma C1 yields


$$
F^*_{D_q\otimes\Phi}-\frac12
=\max_{\phi\text{ pure}}
\frac{\mathcal N[(D_q\otimes\widetilde\Phi^*)(\phi)]}{2\mu(\phi)}.
\tag{C35}
$$


For the real X convention, $\widetilde\Phi^*=\Phi^*$, whose parameters are


$$
(p,h,r,t,\kappa,\ell)_{\Phi^*}
=(p,r,h,t,\kappa,\ell)_\Phi.
\tag{C36}
$$


Thus $P,H$ and the choice of retained coherence do not change. The adjoint is generally not trace preserving, which is why the non-TP version of Theorem C4 is needed.

**Theorem C7 (processed singlet fraction is exactly preserved by twirling).** For every CPTP X channel normalized by (C8),


$$
\boxed{
F^*_{D_q\otimes\Phi}
=\frac12+\max_{0\le c\le1}
\frac{\nu_{q,\Phi^*}(c)}{2\max(c,1-c)}
=F^*_{D_q\otimes\Phi_0}.}
\tag{C37}
$$


**Proof.** Apply Lemma C2 to the pure witness in (C35). For every fixed $c,w,\theta$, Theorem C4 applied to the CP map $\Phi^*$ bounds the numerator by its value at the aligned witness $w=0$. Equation (C11) bounds the denominator below by its aligned value. The numerator is nonnegative and the denominator is positive, so the ratio cannot exceed its value at $w=0$. Alignment is therefore globally optimal over all witnesses. Equations (C30) and (C36) show that the aligned numerator is independent of $\ell$, establishing (C37). ∎

The scalar $c$ in (C37) parametrizes an optimal **dual witness**, not necessarily the same physical source as the $c$ maximizing negativity in (C31). An attaining source for (C37) is any normalized minimum-eigenvalue eigenvector of $(D_q\otimes\Phi)^*(\psi_c^\Gamma)$, for an attaining witness $c$ with positive improvement; the corresponding rank-one witness of weight $1/(2\max(c,1-c))$ yields the deterministic protocol from [S1]. Zero improvement is attained by preparing a product output. This distinguishes the source optimization from the witness optimization and supplies an actual attainment argument.

The result is also a finite algebraic certificate. For a proposed improvement bound $\delta\ge0$, (C37) is at most $1/2+\delta$ exactly when both quadratics


$$
\begin{aligned}
Q_0(x)&=(ar+btx+2\delta)(bp+ahx+2\delta)-q^2\kappa^2x,\\
Q_1(x)&=(arx+bt+2\delta)(bpx+ah+2\delta)-q^2\kappa^2x
\end{aligned}
\tag{C38}
$$


are nonnegative for every $x\in[0,1]$. These come from $x=c/(1-c)$ and $x=(1-c)/c$, respectively, applied to the adjoint block. The diagonal entries are already nonnegative, so the determinant conditions are exact. Each quadratic is checked at its endpoints and at its vertex when the vertex lies in the interval. These are the same two scalar-certificate problems as (P19a)–(P19c), now valid for the larger class without adding a conjugate-coherence parameter to the optimization.

## C.8. All three source placements are preserved

Write $n_{\mathcal A}=\max_\rho N(\mathcal A(\rho))$. For a channel $\Phi$, define


$$
\mathcal M_\Phi=D_q\otimes\Phi,\qquad
\mathcal E_\Phi=\operatorname{id}\otimes(\Phi\circ D_q),\qquad
\mathcal R_\Phi=\operatorname{id}\otimes(D_q\circ\Phi).
\tag{C39}
$$


**Corollary C8 (complete placement-task landscape).** Let $\Phi$ be a CPTP X channel in convention (C8), and $\Phi_0$ its twirl (C28). Then the six numbers


$$
(n_{\mathcal M_\Phi},n_{\mathcal E_\Phi},n_{\mathcal R_\Phi},
F^*_{\mathcal M_\Phi},F^*_{\mathcal E_\Phi},F^*_{\mathcal R_\Phi})
\tag{C40}
$$


are exactly equal to the same six numbers with $\Phi$ replaced by $\Phi_0$, for every $q\in[0,1]$. Hence every strict comparison, tie and optimal-placement region for these two tasks is preserved.

**Proof.** The midpoint claims are Theorems C6 and C7. In Bloch coordinates the channel has diagonal linear part and displacement along the third axis. Its third multiplier is
$\lambda_z=p+t-1=pt-hr\ge0$, using trace preservation. Either composition with $D_q$ is again an X channel and has third multiplier $q\lambda_z\ge0$; hence it remains in convention (C8). The phase twirl commutes with left or right composition by $D_q$, because $D_q$ commutes with all unitary conjugations. Apply Theorems C6 and C7 with the first depolarizing parameter equal to $1$, to the second channel $\Phi D_q$ or $D_q\Phi$. Their twirls are precisely $\Phi_0D_q$ and $D_q\Phi_0$. ∎

The same proof allows any extra depolarizing prefix and suffix:
$D_{q_0}\otimes(D_{q_2}\Phi D_{q_1})$, for $q_0,q_1,q_2\in[0,1]$. Its two optimized task values are unchanged when $\Phi$ is replaced by $\Phi_0$.

For an arbitrary unitary-equivalent representative $\Phi'=\operatorname{Ad}_U\Phi\operatorname{Ad}_V$, all three placements are task-equivalent to those of $\Phi$: the input unitaries are absorbed into the all-source optimization and the output unitaries into the local output invariance, using covariance of $D_q$ in the sequential cases. Thus the corollary applies to the full unitary-equivalence class, not only to channels already written in the displayed basis.

## C.9. Scope, prior work, and limitations

### C.9.1 Primary-source scope check

Ruskai–Szarek–Werner [S2, Theorem 4 and Eq. (17)] show that every generalized extreme qubit channel is unitarily equivalent to an affine Bloch map with diagonal linear part and only one displacement component. Their parameters can be written


$$
(\lambda_x,\lambda_y,\lambda_z)=(\cos u,\cos v,\cos u\cos v),
\qquad \tau_z=\sin u\sin v.
\tag{C41}
$$


Such a map has X-form Choi matrix. The matrix-unit parameters are


$$
\begin{aligned}
p&=(1+\tau_z+\lambda_z)/2,&h&=(1-\tau_z-\lambda_z)/2,\\
r&=(1+\tau_z-\lambda_z)/2,&t&=(1-\tau_z+\lambda_z)/2,\\
\kappa&=(\lambda_x+\lambda_y)/2,&\ell&=(\lambda_x-\lambda_y)/2,
\end{aligned}
\tag{C42}
$$


followed by the harmless coherence-phase normalization. Theorem 4's two equalities become saturation of the two Choi-block CP inequalities. This verifies the claimed coverage; it does not promote the theorem to arbitrary qubit channels. All unital qubit channels also admit a diagonal Bloch linear part under input/output unitaries, with zero displacement, so are covered.

Filippov–Frizen–Kolobova [S3, Proposition 1 and Section III] study qualitative entanglement survival and nonunital scaling. The threshold (C26) is consistent with that theory. The proof here is independent of their general sufficiency argument: it uses the explicit determinant identity, the limiting value $q_c$, and local depolarizing composition. Thus the pointwise quantitative theorem does not depend on interpreting the numerical check appearing in the general sufficiency discussion of their arXiv v2 proof.

### C.9.2 What has and has not been established

- Established in this note: a fully quantified pointwise negativity inequality for all pure sources of all X-form CP maps; a self-contained threshold argument including singular maps; exact global negativity and deterministic-LOCC fidelity invariance under the correctly oriented twirl; the endpoint extension; a scalar attaining formula and finite quadratic certificate.
- Imported and attributed: the arbitrary-state deterministic-LOCC fidelity optimization of [S1], and the classification used only for the coverage statement in [S2]. The qualitative threshold is treated as prior territory, regardless of the independent proof supplied here.
- Not established: universal unitary reduction of a general nonunital qubit channel to X form; an arbitrary-pair global formula; equality of reachable sets; monotonicity/equality for concurrence; equality of raw fully entangled fraction below the classical threshold; a capacity statement; or MFS Numerical Conjecture 6.
- Convex decomposition into generalized extreme channels does not by itself extend the equality to arbitrary channels: the constituent unitary frames may differ and optimization does not commute with mixing. No such extension is claimed.
- The word “lossless” refers exactly to the two optimized single-use task values and their placement comparisons. The channels before and after twirling are generally different physical maps.

## C.10. Reproducibility

The exact symbolic certificate is [xmap_certificate.py](reproduction/xmap_certificate.py). It independently constructs the linear map on all blocks of a pure projector, applies depolarization and partial transposition, and checks the determinant degree, (C13), (C15), (C16), and (C17). Its unit-circle phase is represented by a formal invertible variable $u$ with conjugate $u^{-1}$, so phase dependence is retained rather than sampled.

The numerical diagnostic is [xmap_diagnostic.py](reproduction/xmap_diagnostic.py). It samples general non-TP CP maps, both product orderings, complex source phases, the critical values and singular boundary maps. It checks pointwise negativity alignment and the witness-normalized inequality. It separately samples CPTP X channels and checks the independence of the optimized scalar tasks from the discarded coherence. These floating-point checks are diagnostics, not substitutes for the proof or independent review.

Run from the reproduction package root, which contains the `code/` and `results/` directories:

```bash
python3 code/xmap_certificate.py
python3 code/xmap_diagnostic.py
```

The exact and numerical outputs are supplied as [xmap_certificate.json](reproduction/xmap_certificate.json) and [xmap_diagnostic.json](reproduction/xmap_diagnostic.json), respectively.

## References and inspected versions

[S1] F. Verstraete and H. Verschelde, *Optimal Teleportation with a Mixed State of Two Qubits*, Physical Review Letters **90**, 097901 (2003). DOI: https://doi.org/10.1103/PhysRevLett.90.097901. Primary full text inspected: https://arxiv.org/pdf/quant-ph/0303007, v1, Theorem 2 and Eq. (2). Our negativity is half the normalization used in some statements of that paper; (C33) is written directly in its witness convention and (C35) is derived above.

[S2] M. B. Ruskai, S. Szarek and E. Werner, *An analysis of completely-positive trace-preserving maps on M2*, Linear Algebra and its Applications **347**, 159–187 (2002). DOI: https://doi.org/10.1016/S0024-3795(01)00547-X. Primary full text inspected: https://arxiv.org/pdf/quant-ph/0101003, v2, 3 November 2001, Theorem 4, Eq. (17), and the discussion of generalized extreme points. Used for the class-coverage claim only.

[S3] S. N. Filippov, V. V. Frizen and D. V. Kolobova, *Ultimate entanglement robustness of two-qubit states against general local noises*, Physical Review A **97**, 012322 (2018). DOI: https://doi.org/10.1103/PhysRevA.97.012322. Primary full text inspected: https://arxiv.org/pdf/1708.08208, v2, 21 January 2018, Proposition 1 and Section III. Used for prior-work positioning, not as a proof dependency of Theorems C4–C7.


# Appendix D. Sharp operational source-placement guarantees

## D.1. Precise scope and contribution boundary

For a unital qubit channel $\Lambda$ and an arbitrary qubit CPTP channel $\Phi$, compare


$$
\mathcal M=\Lambda\otimes\Phi,
\quad \mathcal E=\mathrm{id}\otimes(\Phi\circ\Lambda),
\quad \mathcal R=\mathrm{id}\otimes(\Lambda\circ\Phi).
$$


The first channel in the forward endpoint architecture is the unital one; the reverse endpoint reverses that order. Let


$$
F^*_{\mathcal A}=\sup_{\rho,\mathcal L\in\mathrm{TP\!\!\;LOCC}}
\langle\Omega|\mathcal L(\mathcal A(\rho))|\Omega\rangle,
\quad \Delta_{\mathcal A}=F^*_{\mathcal A}-\tfrac12,
\quad n_{\mathcal A}=\max_\rho N(\mathcal A(\rho)).
$$


All sources, all deterministic output LOCC, and every outcome are included. The teleportation fidelity advantage over the classical $2/3$ is $2\Delta/3$, so it has the same ratios as $\Delta$.

**Theorem (sharp source-placement guarantee).** For every such pair,


$$
\boxed{\Delta_{\mathcal E}\le 2\Delta_{\mathcal M},\qquad
n_{\mathcal E}\le 2n_{\mathcal M}.}
\tag{R1}
$$


Both constants are simultaneously sharp, even when $\Lambda$ is depolarizing and $\Phi$ is phase covariant, and even if both channels are required to have positive definite Choi matrices. When the left side is positive, its corresponding inequality is strict for every fixed pair; sharpness is a supremum, not a finite equality example. In contrast, concurrence satisfies the stronger classical-factorization consequence


$$
\max_\rho C(\mathcal E(\rho))\le\max_\rho C(\mathcal M(\rho)),
\tag{R2}
$$


with optimal constant one.

For every unital qubit $\Lambda$, the reverse endpoint obeys the stronger bound


$$
\boxed{\Delta_{\mathcal R}\le\Delta_{\mathcal M},\qquad
\max\{\Delta_{\mathcal E},\Delta_{\mathcal R}\}\le2\Delta_{\mathcal M}.}
\tag{R2a}
$$


The reverse constant one is sharp (take the unital channel to be the identity). Thus the midpoint achieves at least half of the better endpoint's teleportation advantage for every unital first link, with no isotropy or phase covariance assumption on the other link. No reverse-endpoint negativity or concurrence domination is asserted. In the isotropic subcase the additional retained baseline ordering $\Delta_R\le\Delta_E$ is available.

The proof of the upper guarantees uses established Choi vectorization, local filtering, and unital-qubit canonical form. In particular, MFS Proposition 1, Eqs. (8)–(11), already uses that canonical form and the Pauli channel's transfer across a Bell state to prove an entanglement-feasibility implication, allowing an intervening CP filter. Taking that filter to be the identity supplies the architecture-level Choi mechanism in Section D.2. These are not new tools or a newly discovered simulation identity. The quantitative conclusion is a quantitative all-source/all-deterministic-protocol comparison, reverse-endpoint operational domination, and a simultaneous sharp physical channel family with its exact limiting constants. This note does not settle MFS Numerical Conjecture 6, which compares a different Choi-input quantity with a PPT relaxation.

## D.2. A Choi state obtainable at the midpoint

For a Kraus representation $\Lambda(X)=\sum_iK_iXK_i^\dagger$, define the Kraus-transpose map


$$
\Lambda^\tau(X)=\sum_iK_i^TX\overline{K_i}
=T\circ\Lambda^*\circ T(X).
$$


This definition is representation independent. If $\Lambda$ is both TP and unital, so is $\Lambda^\tau$. Vectorization gives


$$
(\Lambda\otimes\Phi)(\omega)
 = (\mathrm{id}\otimes\Phi\Lambda^\tau)(\omega),
\quad \omega=|\Omega\rangle\langle\Omega|.
\tag{R3}
$$


Every unital qubit channel has a signed singular-value canonical form [RSW, Section 1.2, Eqs. (3)–(4)]
$\Lambda=\operatorname{Ad}_U\circ\Lambda_D\circ\operatorname{Ad}_V$,
where $U,V$ are unitaries and $\Lambda_D$ is a Pauli channel. This follows by taking a real signed SVD of its Bloch matrix, implementing the proper rotations by qubit unitaries, and using the Pauli-diagonal Choi eigenvalues. Transposition changes the sign of the $\sigma_y$ Kraus operator but not its CP map, hence $\Lambda_D^\tau=\Lambda_D$. Consequently


$$
\Lambda^\tau=\operatorname{Ad}_{V^T}\circ\Lambda_D\circ\operatorname{Ad}_{U^T}.
$$


Set $R=V^TU^\dagger$ and $S=V^\dagger U^T$. They satisfy


$$
\operatorname{Ad}_R\circ\Lambda\circ\operatorname{Ad}_S=\Lambda^\tau.
\tag{R4}
$$


The midpoint source prepares $(S\otimes I)|\Omega\rangle$, and its first receiver applies $R$. By (R3) and $(\Lambda^\tau)^\tau=\Lambda$, the output is exactly


$$
J(\Phi\Lambda)=(\mathrm{id}\otimes\Phi\Lambda)(\omega).
\tag{R5}
$$


The construction uses a maximally entangled source and a deterministic local unitary. It is valid for every unital qubit channel, including singular Bloch matrices and Pauli-channel boundary points. It does not claim that transposition itself is physically implemented.

### D.2.1 Reverse endpoint domination by an unprocessed midpoint source

Write $\Lambda=\operatorname{Ad}_U\circ\Lambda_D\circ\operatorname{Ad}_V$ as above, and put $\Gamma=\operatorname{Ad}_V\circ\Phi$. Let


$$
H=(\Lambda_D\otimes\Gamma^*)(\omega)
  =J(\Gamma^*\Lambda_D)
  =J((\Lambda_D\Gamma)^*).
\tag{R5a}
$$


Here the first equality used in vectorization is valid because both the Kraus transpose and the adjoint of the Pauli channel equal itself. The matrix $H$ is the adjoint observable for the fixed Bell target under the midpoint channel $\Lambda_D\otimes\Gamma$.

For every Hermiticity-preserving map $K$ on equal input and output dimension $d$, its normalized Choi matrix satisfies


$$
J(K^*)=\mathsf S\,J(K)^T\,\mathsf S,
\tag{R5b}
$$


where $\mathsf S$ swaps the factors and $T$ transposes the full matrix. Indeed, if $K_{ab,ij}=\langle a|K(|i\rangle\langle j|)|b\rangle$, then
$J(K^*)_{ia,jb}=\overline{K_{ij,ab}}/d=K_{ji,ba}/d$, exactly the right-hand matrix element. Thus the spectra of $J(K^*)$ and $J(K)$ agree; no positivity or TP assertion about $K^*$ is needed for this identity.

Choose a unit eigenvector $v$ of $H$ for its largest eigenvalue. At the original midpoint use source $(V^\dagger\otimes I)v$, then rotate the outputs by $U^\dagger\otimes V$. The resulting Bell overlap is


$$
\langle v,Hv\rangle
=\lambda_{\max}J(\Lambda_D\Gamma)
=\lambda_{\max}J(\Lambda\Phi).
\tag{R5c}
$$


The last equality holds because $\Lambda\Phi=\operatorname{Ad}_U\circ\Lambda_D\Gamma$, a unitary on the Choi output. The established PBG qubit-channel theorem gives
$F_R^*=\max\{1/2,\lambda_{\max}J(\Lambda\Phi)\}$. Consequently this midpoint pure source and local unitaries already achieve the reverse endpoint optimum whenever it exceeds $1/2$; the deterministic product fallback achieves $1/2$ otherwise. This proves the first inequality in (R2a). Combining it with the forward inequality in (R1) proves the better-endpoint guarantee.

This argument does not transfer an arbitrary reverse endpoint state or simulate its entanglement monotones. It compares the optimized operational Bell objective, using the previously proved PBG endpoint result.

## D.3. Deterministic simulation with a recorded failure branch

Let $\Psi$ be any qubit channel and let $|\psi\rangle$ be a normalized pure endpoint source. Write


$$
|\psi\rangle=(A\otimes I)|\Omega\rangle,
\qquad \operatorname{Tr}(A^\dagger A)=2.
$$


If $\mu\in[1/2,1]$ is the larger Schmidt probability of $\psi$, then $\|A\|_{\rm op}^2=2\mu$. On $J(\Psi)$, apply the local success operator


$$
K=\frac{A}{\sqrt{2\mu}},
\qquad K_{\rm fail}=(I-K^\dagger K)^{1/2}.
\tag{R6}
$$


Because $\operatorname{Tr}_BJ(\Psi)=I/2$, success has channel-independent probability (depending on the chosen source through its Schmidt coefficient)


$$
p=\operatorname{Tr}[(K^\dagger K\otimes I)J(\Psi)]
 =\frac{1}{2\mu}\ge\frac12.
\tag{R7}
$$


The normalized success state is exactly $(\mathrm{id}\otimes\Psi)(\psi)$. This follows by commuting the reference filter through the channel and using the probability in (R7). On failure, communicate that outcome and prepare a product pair with Bell overlap $1/2$. On success, execute any specified deterministic endpoint output protocol, including its own failure outcomes. If that endpoint protocol has overlap $1/2+\delta$, the complete midpoint protocol has unconditional overlap


$$
\tfrac12+p\delta.
\tag{R8}
$$


The success branch alone is not reported as a deterministic performance measure. Equation (R8) explicitly counts the failure branch.

Optimizing the source never requires a mixed source: for every fixed output protocol, its Bell expectation is linear in the source state, so a pure component performs at least as well as a mixture. Taking suprema over pure sources and protocols in (R8), and using (R5), proves the first inequality in (R1). The basic source-filter construction extends to dimension $d$, with $p=1/(d\mu)\ge1/d$, when the first link has the required unitary transpose equivalence. Only the qubit constant is proved sharp below.

For negativity, strong monotonicity of the instrument (R6) gives


$$
N(J(\Psi))\ge p\,N((\mathrm{id}\otimes\Psi)(\psi)).
\tag{R9}
$$


Since the Choi state in (R5) is a midpoint output, this gives $n_E\le2n_M$. More generally the same bound holds for a nonnegative, convex, strongly LOCC-monotone entanglement functional vanishing on separable states. No sharpness for every such functional is asserted.

If the endpoint optimum is positive, an attaining pure source is entangled, so $\mu<1$, and therefore $p>1/2$. For negativity, compactness gives attainment. For the two-qubit processed objective, the existing exact one-sided-channel optimization theorem gives attainment. Thus the corresponding inequality is strict for every fixed channel pair with a positive endpoint value.

Finally, the known concurrence factorization theorem gives $C((\mathrm{id}\otimes\Psi)(\psi))=C(J(\Psi))C(\psi)$, with equality at a Bell source. Hence the endpoint all-source maximum is $C(J(\Psi))$, which is already obtainable at the midpoint by (R5). This proves (R2). Identity first links show that one cannot improve its constant below one.

## D.4. Explicit CPTP family attaining the factor-two supremum

Fix constants $A>0$ and $C>2A$. For sufficiently small $\varepsilon>0$, put


$$
q_\varepsilon=1-A\varepsilon,
\quad \alpha_\varepsilon=1-\varepsilon,
\quad \beta_\varepsilon=\varepsilon-C\varepsilon^2,
\quad \kappa_\varepsilon^2=(1-\alpha_\varepsilon)(1-\beta_\varepsilon).
\tag{R10}
$$


Choose the nonnegative square root for $\kappa$. The phase-covariant channel is


$$
\Phi(E_{00})=(1-\alpha)E_{00}+\alpha E_{11},\quad
\Phi(E_{11})=\beta E_{00}+(1-\beta)E_{11},\quad
\Phi(E_{01})=\kappa E_{01}.
$$


For example $0<\varepsilon<\min\{1,1/C,2/(3A)\}$ ensures valid populations and $q>1/3$; taking a smaller bound if necessary ensures every later strict branch. Complete positivity holds exactly by the equality in (R10). The channel is non-entanglement-breaking since


$$
\kappa^2-\alpha\beta=1-\alpha-\beta=C\varepsilon^2>0.
\tag{R11}
$$


Take the first link to be $\mathcal D_{q_\varepsilon}$. Then


$$
\boxed{
\begin{aligned}
\Delta_E&=\tfrac12(C-2A)\varepsilon^2+O(\varepsilon^3),\\
\Delta_M&=\tfrac12(C-\sqrt{2AC})\varepsilon^2+o(\varepsilon^2),\\
n_E&=(C-2A)\varepsilon^2+o(\varepsilon^2),\\
n_M&=(C-\sqrt{2AC})\varepsilon^2+o(\varepsilon^2).
\end{aligned}}
\tag{R12}
$$


Every leading constant is strictly positive. It follows that both ratios converge to


$$
\frac{C-2A}{C-\sqrt{2AC}}
 =1+\sqrt{\frac{2A}{C}}.
\tag{R13}
$$


Letting $C\downarrow2A$ after $\varepsilon\downarrow0$ makes this limit arbitrarily close to two. For any proposed universal constant $K<2$, first choose $C>2A$ so that (R13) exceeds $K$, and then choose a sufficiently small positive $\varepsilon$. This supplies an actual CPTP counterexample to that smaller constant. Neither channel nor either positive resource value is replaced by its degenerate limit.

### D.4.1 Endpoint expansion

Let $a=(1+q)/2$, $b=(1-q)/2$, $k=q\kappa$, and use the notation of (P18)


$$
u_0=a\beta,\quad u_1=b(1-\beta),\quad
v_0=b(1-\alpha),\quad v_1=a\alpha,
$$


$$
A_0=u_0+v_0,\quad A_1=u_1+v_1,
\quad B_0=u_0-v_0,\quad B_1=u_1-v_1.
$$


The composite endpoint has population parameters $\alpha_E=A_1$, $\beta_E=A_0$ and coherence $k$. Direct substitution gives the exact polynomials


$$
\begin{aligned}
A_0&=\varepsilon-C\varepsilon^2+(AC/2)\varepsilon^3,\\
A_1&=1-\varepsilon+(AC/2)\varepsilon^3,\\
B_0&=\varepsilon-(C+A)\varepsilon^2+(AC/2)\varepsilon^3,\\
B_1&=-1+(1+A)\varepsilon-A\varepsilon^2+(AC/2)\varepsilon^3,\\
k^2&=(1-A\varepsilon)^2(\varepsilon-\varepsilon^2+C\varepsilon^3).
\end{aligned}
\tag{R14}
$$


In particular


$$
k^2-A_0A_1=(C-2A)\varepsilon^2+O(\varepsilon^3)>0.
\tag{R15}
$$


The one-sided results in Sections 5–6 and (P3) give


$$
\Delta_E=
\frac{\sqrt{(A_0-A_1)^2+4k^2}-A_0-A_1}{4}
=\frac{k^2-A_0A_1}
{\sqrt{(A_0-A_1)^2+4k^2}+A_0+A_1},
\tag{R16}
$$



$$
n_E=\frac{k^2-A_0A_1}{A_0+A_1+2k}.
\tag{R17}
$$


Their denominators tend respectively to two and one, proving the endpoint parts of (R12). Taylor expansion of (R16) gives the displayed $O(\varepsilon^3)$ error for $\Delta_E$.

### D.4.2 Global processed midpoint expansion

The complete phase-covariant all-source, all-deterministic-LOCC formula (P19) gives


$$
4\Delta_M=\max\{0,\max_{0\le x\le1}g_0(x),\max_{0\le x\le1}g_1(x)\},
$$


$$
g_0(x)=\sqrt{(B_0+B_1x)^2+4k^2x}-A_0-A_1x,
\quad g_1(x)=xg_0(1/x)\quad(x>0).
\tag{R18}
$$


Set $x=\varepsilon t$. For $t$ in any fixed compact subset of $(0,\infty)$, direct expansion of (R14), including one derivative, gives uniformly


$$
g_0(\varepsilon t)=\varepsilon^2h(t)+O(\varepsilon^3),
\qquad
g_0'(\varepsilon t)=\varepsilon h'(t)+O(\varepsilon^2),
\tag{R19}
$$


$$
h(t)=\frac{2Ct}{1+t}-A(1+t),
\quad h'(t)=\frac{2C}{(1+t)^2}-A.
\tag{R20}
$$


The errors are legitimate Taylor remainders: after extracting $\varepsilon$, the leading square-root argument is $(1+t)^2$, bounded away from zero on each such compact set. Its unique maximizer is


$$
t_* =\sqrt{2C/A}-1>1,
\qquad h(t_*)=2C-2\sqrt{2AC}>0.
\tag{R21}
$$


This local expansion identifies the **global** maximizer, not only a candidate. Indeed
$k^2+B_0B_1=C\varepsilon^2+O(\varepsilon^3)>0$, so $g_0$ is strictly concave for $x\ge0$: its square-root second derivative is


$$
-\frac{4k^2(k^2+B_0B_1)}{[(B_0+B_1x)^2+4k^2x]^{3/2}}<0.
\tag{R22}
$$


Choose any fixed $0< t_-< t_*< t_+$ sufficiently close to $t_*$. By (R19), the derivative is positive at $\varepsilon t_-$ and negative at $\varepsilon t_+$ for all sufficiently small $\varepsilon$. Strict concavity puts its unique global maximizer $x_\varepsilon$ between them. Repeating with arbitrarily close brackets gives


$$
x_\varepsilon/\varepsilon\longrightarrow t_*.
\tag{R23}
$$


In particular $x_\varepsilon<1$. Moreover, CP saturation and $\alpha+\beta=1-C\varepsilon^2$ give the exact value


$$
g_0(1)=-A\varepsilon+2C\varepsilon^2-2AC\varepsilon^3<0
\tag{R24}
$$


for small $\varepsilon$. Since $g_0$ decreases beyond $x_\varepsilon$, it is negative on $[1,\infty)$. Thus $g_1(x)=xg_0(1/x)<0$ for $0< x\le1$, and $g_1(0)=|B_1|-A_1\le0$. The second branch cannot improve the optimum. Equations (R19), (R21), and (R23) now prove the processed-midpoint part of (R12), with the full optimization domain covered.

#### D.4.2.1 The sharp family requires the processed operational objective

For the same family, even the all-source, all-Bell-target **raw** midpoint optimum is below $1/2$ for sufficiently small $\varepsilon$. To see this, depolarizing covariance makes all maximally entangled target choices spectrally equivalent in the adjoint variational problem, and $\Phi^*(I)=I$ gives


$$
F_M^{\mathrm{raw}}=q\lambda_{\max}J(\Phi^*)+(1-q)/4
=q\lambda_{\max}J(\Phi)+(1-q)/4.
\tag{R24a}
$$


The second equality is (R5b). CP saturation in (R10) gives a rank-one outer Choi block with eigenvalue $(2-\alpha-\beta)/2=(1+C\varepsilon^2)/2>1/2$; the other eigenvalues are $\alpha/2,\beta/2,0$. Hence


$$
F_M^{\mathrm{raw}}-\tfrac12
=\frac{-A\varepsilon+2C\varepsilon^2-2AC\varepsilon^3}{4}<0.
\tag{R24b}
$$


Nevertheless, (R12) gives $\Delta_M>0$ and $\Delta_E>0$. Deterministic filtering with all failure branches included therefore changes the operational verdict on these midpoint outputs. The factor-two sharpness is a comparison after complete allowed processing; raw Bell overlap cannot substitute for that objective. This distinction concerns standard one-copy average teleportation fidelity; it makes no claim about distillation rate or quantum capacity.

### D.4.3 Global midpoint negativity expansion

The all-input negativity formula of Theorem 2 determines $n_M$ as the positive root of


$$
\sqrt{(n+a\alpha)(n+a\beta)}
+\sqrt{(n+b(1-\beta))(n+b(1-\alpha))}=k.
\tag{R25}
$$


The left side is strictly increasing. At $n=d\varepsilon^2$, with $d$ in a fixed bounded nonnegative interval, it minus $k$, divided by $\varepsilon^{3/2}$, converges uniformly to


$$
\frac12\left[d+\sqrt{A(A+2d)}-(C-A)\right].
\tag{R26}
$$


To verify this, expand the first square root as
$\sqrt\varepsilon[1-(A+1+C)\varepsilon/2]+d\varepsilon^{3/2}/2+O(\varepsilon^{5/2})$,
the second as
$\varepsilon^{3/2}\sqrt{A(A+2d)}/2+O(\varepsilon^{5/2})$,
and $k=\sqrt\varepsilon[1-(A+1/2)\varepsilon]+O(\varepsilon^{5/2})$.

The expression in (R26) is strictly increasing, is negative at zero because $C>2A$, and has unique positive zero


$$
d_*=C-\sqrt{2AC}>0.
\tag{R27}
$$


Bracketing this zero by fixed positive $d_-< d_*< d_+$, uniform convergence and monotonicity of (R25) place its unique root between $d_-\varepsilon^2$ and $d_+\varepsilon^2$. Arbitrarily close brackets yield $n_M/\varepsilon^2\to d_*$, proving the remaining part of (R12).

### D.4.4 Sharpness persists for strictly positive Choi matrices

CP saturation in (R10) is only a convenient exact formula. Fix any $D>0$, keep $q,\alpha,\beta$ unchanged, and replace


$$
\kappa^2\quad\text{by}\quad
(1-\alpha)(1-\beta)-D\varepsilon^3.
\tag{R28}
$$


For sufficiently small positive $\varepsilon$, this is positive and the channel Choi matrix is positive definite: its outer block has positive diagonal entries and determinant $D\varepsilon^3/4>0$, while its other two eigenvalues are $\alpha/2,\beta/2>0$. The depolarizing Choi matrix is also positive definite since $0< q<1$. Thus both channels lie in the interior of the respective CPTP sets for every finite member of the perturbed family.

All four asymptotic formulas (R12), and hence their sharp ratios, remain unchanged. Indeed (R28) perturbs $k^2$ by $-D(1-A\varepsilon)^2\varepsilon^3$. The endpoint determinant's $\varepsilon^2$ coefficient in (R15) is unchanged. In the scaling $x=\varepsilon t$, the square-root argument in (R18) changes by $O(\varepsilon^4)$; the radical is of order $\varepsilon$, so this changes $g_0(\varepsilon t)$ by $O(\varepsilon^3)$ and its $x$-derivative by $O(\varepsilon^2)$, uniformly on the same compact $t$-sets. Its strict concavity coefficient retains the positive leading term $C\varepsilon^2$. Also $g_0(1)$ only decreases, preserving the exclusion of the other branch. Finally $k$ changes by $O(\varepsilon^{5/2})$, which vanishes after the $\varepsilon^{3/2}$ rescaling in (R26). The monotone-root brackets are therefore unchanged.

Consequently the factor two cannot be reduced even if the comparison is restricted to pairs of qubit channels with positive definite Choi matrices and to strictly positive endpoint and midpoint performance. The absolute advantages still vanish as the limiting constant approaches two.

## D.5. Reciprocal comparison has no finite universal constant

This direction follows from the feasibility and operational examples in Sections 6 and A.6; it is not an independent new contribution. Fix amplitude-damping survival $s=1/10$ and let


$$
q_0=(2-s)/(4-s)=19/39.
$$


At $q=q_0$, both endpoint quantum advantages vanish, whereas $\Delta_M>0$ because $q_0>1/3$ and $s>0$. For $q>q_0$ approaching $q_0$, $\Delta_E>0$ tends continuously to zero, and $\Delta_M$ tends to a positive number. Hence $\Delta_M/\Delta_E\to\infty$, even if the comparison is restricted to pairs for which both values are strictly positive. The same reasoning applies to negativity using the exact formulas in Sections 5–6. This establishes the asymmetry between a sharp universal factor-two endpoint-over-midpoint comparison and the absence of any finite reciprocal comparison.

## D.6. Evidence and caveats

- All sharpness statements concern the same single-use two-qubit model and deterministic final protocols. They do not establish asymptotic channel capacities, distillation rates, or a growing number of channel uses.
- The family (R10) approaches an entanglement-breaking constant-output channel while the depolarizing link approaches the identity; both absolute advantages tend to zero. A ratio near two is not a fixed positive absolute-performance advantage.
- The negativity and concurrence statements compare the specifically oriented forward endpoint. The teleportation statement compares both endpoints for every unital first link by (R2a); no corresponding reverse negativity/concurrence statement is made.
- The bounds use established quantum-information methods. The quantitative conclusions are the all-source operational comparisons and the explicit physical channel family proving the simultaneous sharp negativity and teleportation constants. The external-review and formal-verification status is stated in Section 9.
- Direct primary source inspection: MFS, arXiv:2506.06089v1, Section II/Propositions 1–5/Numerical Conjecture 6, at https://arxiv.org/html/2506.06089v1. Proposition 1 supplies the existing architecture mechanism; the inspected conjecture is not (R1). [RSW] M. B. Ruskai, S. Szarek, E. Werner, *An Analysis of Completely-Positive Trace-Preserving Maps on M₂*, Linear Algebra Appl. **347**, 159–187 (2002), DOI https://doi.org/10.1016/S0024-3795(01)00547-X; full primary preprint https://arxiv.org/pdf/quant-ph/0101003 inspected at Section 1.2, Eqs. (3)–(4). Standard local filtering background: Bennett–Bernstein–Popescu–Schumacher, Phys. Rev. A **53**, 2046 (1996), DOI https://doi.org/10.1103/PhysRevA.53.2046 (official publisher metadata inspected; the full published text was not inspected here). The PBG and VV theorems in Appendix A and the Konrad factorization law in Lemma 3 are established prior results.
- The reproducible program [operational_sharpness_check.py](reproduction/operational_sharpness_check.py) checks 15 exact symbolic coefficient identities and 15 cases at 100 decimal digits, including both processed branches, strict quadratic upper/lower tests from (P19b)–(P19c), the negativity root, and two interior-channel perturbations from (R28). The supplied [operational_sharpness_results.json](reproduction/operational_sharpness_results.json) records that these checks succeeded on 29 November 2026. Exploratory floating-point searches are not certificates, and no floating-point inference replaces (R19)–(R28).

Selected diagnostic values, with $A=1$:

| $C$ | $\varepsilon$ | $\Delta_E/\Delta_M$ | $n_E/n_M$ | Analytic common limit as $\varepsilon\to0$ |
|---:|---:|---:|---:|---:|
| 3 | $10^{-11}$ | 1.81649658090 | 1.81648509246 | 1.81649658093 |
| 2.25 | $10^{-11}$ | 1.94280904155 | 1.94279675424 | 1.94280904158 |
| 2.01 | $10^{-11}$ | 1.99750933607 | 1.99749670281 | 1.99750933611 |
| 2.0001 | $10^{-11}$ | 1.99997500090 | 1.99996235205 | 1.99997500094 |
| 2.000001 | $10^{-14}$ | 1.99999975000 | 1.99999935000 | 1.99999975000 |

The slower negativity convergence is compatible with the $2k=O(\sqrt\varepsilon)$ correction in (R17); it is not an inconsistency between the constants.


## D.7. An exact finite-instance certificate

Take $A=1$, $C=21/10$, and $\varepsilon=1/10000$ in (R10). These give the valid channel parameters


$$
q=\alpha=\frac{9999}{10000},\qquad
\beta=\frac{99979}{10^9},\qquad
\kappa^2=\frac{999900021}{10^{13}}.
$$


Using only rational arithmetic and the global formulas proved above, one obtains the strict enclosures


$$
\begin{aligned}
5009\cdot10^{-13}&<\Delta_E<5010\cdot10^{-13},&
2535\cdot10^{-13}&<\Delta_M<2536\cdot10^{-13},\\
9823\cdot10^{-13}&< n_E<9824\cdot10^{-13},&
5071\cdot10^{-13}&< n_M<5072\cdot10^{-13}.
\end{aligned}
$$


In particular $\Delta_E/\Delta_M>197/100$ and $n_E/n_M>193/100$. These are ratios of small positive advantages; they do not assert a macroscopic fidelity improvement.

Here is a finite certificate for the enclosures. With $D=k^2-A_0A_1$, the sign of
$D-2z(A_0+A_1)-4z^2$ gives the sign of $\Delta_E-z$ by squaring (R16), whose relevant sides are nonnegative. For a midpoint upper bound $z$, evaluate both quadratics (P19a) at the endpoints and, when interior, at the vertex. A lower bound follows by finding a negative first quadratic at $x=21/200000$. For the midpoint negativity define $A_n=(n+a\alpha)(n+a\beta)$ and $B_n=(n+b(1-\beta))(n+b(1-\alpha))$. The comparison of $\sqrt{A_n}+\sqrt{B_n}$ with $k$ is decided by the sign of $k^2-A_n-B_n$ and then, when nonnegative, by $(k^2-A_n-B_n)^2-4A_nB_n$. Monotonicity of (R25) turns the two signs into root enclosures. Finally, for endpoint negativity compare $D-n(A_0+A_1)$ with $2n\sqrt{k^2}$ and square only when the first quantity is nonnegative. All displayed rational inequalities are checked by the standard-library program [exact_ratio_certificate.py](reproduction/exact_ratio_certificate.py). Its [exact output](reproduction/exact_ratio_certificate.json) is a finite-instance certificate conditional on the analytic all-source theorems, separate from the high-precision diagnostic table.
