# Correlated sources in heralded entanglement swapping: exact limits and indistinguishable record statistics

## Abstract

Tomography of each individual link does not specify correlations between entanglement sources. We determine exactly what identical isotropic link marginals certify about a heralded repeater chain with an otherwise unrestricted joint source. For $n\ge2$ links of local dimension $d\ge2$ and one fixed complete Bell record, the entire success-probability and target-fidelity region reduces to two positive-semidefinite matrices of order $n$ and two nonnegative scalars, with explicit physical realizations. Its sharp conditional-fidelity boundary is a degree-$n$ polynomial on a specified branch. The necessary and sufficient entanglement threshold tolerates per-link infidelity asymptotic to $(1-1/d)(d^2-1)d^{-2n}$ at fixed $d$. We then prove an information obstruction for every predetermined set of accepted Bell records. A correlated source and an independent source can have exactly the same complete Bell-diagonal link marginals and the same entire distribution of measurement records, while every accepted corrected output of the correlated source is separable. If the acceptance probability $q_A$ satisfies $nq_A\to0$, all local fidelities and the independent-source conditional fidelity tend to one; this includes $q_A\sim n^{-2}$ and therefore does not require exponentially rare acceptance. In that regime the two global sources also approach each other in trace distance, although their accepted outputs become asymptotically distinguishable. For the common-isotropic fixed-record problem, standard independent Bell dephasing restores the sharp entanglement tolerance $(1-1/d)/n$, without assuming independent classical errors. The measurements are ideal and trusted throughout. General accepted sets need not retain identical isotropic marginals, and no nonvanishing-rate impossibility, untrusted-measurement certification, or key-rate theorem is claimed.

## 1. Question, contribution, and relation to prior work

An entanglement-swapping calculation is often started from a tensor product of calibrated link states. That tensor-product premise is stronger than knowing each link's complete density matrix. The difference matters when a record is selected and the output is normalized by its probability. We ask a fully specified inverse question: among all joint source states compatible with the calibrated marginals, what conditional endpoint states can an ideal, trusted swapping measurement produce?

Davies, Avis, and Wehner [1] study twirled approximations for repeater chains that start from a tensor product of link states. Their postselected bounds, including a symmetry-reduced semidefinite relaxation, concern that independent-input problem. We do not solve its remaining tight optimization problem. Source-independent measurement certification is also not new: Bancal, Sangouard, and Sekatski [2] use joint-input certification in a device-independent treatment of deterministic, partial, and probabilistic Bell measurements, whereas Renou, Kaniewski, and Brunner [3] use a distinct independent-source assumption. Our information and trust models differ from both: the measurement is known exactly, the given input data are local marginals, and the target is a sharp worst-case output statement.

Symmetry reduction of isotropic marginal problems is established technology [4]. Bell dephasing and randomized conversion of coherent noise to Pauli noise are likewise established [5,6]. Our proposed mathematical contribution is the specific necessary-and-sufficient feasible region, its exact polynomial boundary and physical extremizers, the resulting exponential-versus-inverse-linear tolerances in the fixed-record model, and the exact indistinguishability construction for arbitrary predetermined acceptance sets. The latter matches the entire classical record law and complete local input matrices, with a separation at inverse-polynomial acceptance probability. We do not claim invention of symmetry reduction, twirling, the union bound, or the general observation that postselection amplifies model uncertainty.

The recent preprint titled *Limitations of Error Model Approximations in Quantum Network Simulation* [7] is an especially relevant comparison. Its full text was obtained and checked, including Section IV.2 and Appendix B. It analyzes independent noisy Bell inputs, record-dependent coherent accumulation, and approximation errors in repeater protocols. Our optimization instead fixes the complete local marginals and ranges over arbitrary compatible joint sources. Finite screening remains limited; no claim of global priority or complete exclusion of equivalent prior results is made. The references below state the versions used for comparison.

Alimuddin et al. [8] characterize LU-deterministic swapping for pure product inputs and analyze arbitrary global convex contamination. Their general-noise statement assumes a positive-weight ideal global component and bounds the output trace distance averaged over records. Complete one-link marginals do not imply that decomposition. Theorem 7.2 instead matches those marginals and the entire record law while distinguishing normalized accepted outputs; its good unconditioned output is consistent with an outcome-averaged robustness bound.

Source correlations and additional experimental information are established questions in network nonlocality [9,10]. Plávala [9] uses freely chosen routing and duplicated sources, with a single source model required to explain all choices. Our quantifiers are different: for every predetermined acceptance set, a source may depend on that set. The construction does not defeat secretly randomized choices made after preparation or rule out augmented routing experiments.

The results are theoretical statements about the specified finite-dimensional model. They do not establish achievable key rates, device-independent security, optimality among all LOCC preprocessing protocols, or a way to prepare the adversarial correlated sources under additional locality constraints. They require ideal projective Bell measurements and exact calibration data. The conic regions can incorporate interval constraints on the listed observables, but no finite-sample statistical calibration theorem is claimed here.

## 2. Physical model and notation

Fix integers $n\ge2$ and $d\ge2$, and put

$$
D=d^2,\qquad G=(\mathbb Z/d\mathbb Z)^2,\qquad M=D^{n-1},\qquad q=M^{-1}.
$$

The $j$-th elementary link consists of systems $A_j$ and $B_j$, each isomorphic to $\mathbb C^d$. Write

$$
|\Phi\rangle=d^{-1/2}\sum_{a=0}^{d-1}|a,a\rangle,\quad
P=|\Phi\rangle\langle\Phi|,\quad
\omega_d(F)=FP+\frac{1-F}{D-1}(I_D-P),\quad 0\le F\le1.
$$

The joint source state $\rho$ is an arbitrary density operator on the tensor product of all $2n$ systems. Unless explicitly stated otherwise, each complete link marginal is exactly $\omega_d(F)$. Section 7.2 explicitly allows heterogeneous Bell-diagonal link marginals and general predetermined acceptance sets. In particular, no tensor-product or source-separability assumption is imposed. For $d=2$ this isotropic family is locally unitarily equivalent to the commonly named Werner family; we use the isotropic convention consistently in all dimensions.

At each internal node the systems $B_j$ and $A_{j+1}$ are measured in a standard Weyl Bell basis. We select the record in which every result is $|\Phi\rangle$. Any other one fixed record is equivalent by a sequence of bilateral Weyl transformations $U_j\otimes\overline{U_j}$ on the elementary links, together with the specified endpoint correction. Each bilateral transformation preserves the entire isotropic link marginal. Choose $U_1=I$ and choose each successive $U_{j+1}$ so that its relative Weyl operator with $U_j$ maps the $j$-th selected Bell vector to $|\Phi\rangle$; the remaining endpoint Weyl is exactly the known correction. This gives a bijection between compatible source states for the two fixed records. The selected contraction is

$$
K=\left(\bigotimes_{j=1}^{n-1}\langle\Phi|_{B_jA_{j+1}}\right)\otimes I_{A_1B_n}.
$$

Tensor factors in this expression are placed in their physical locations. Because the contracted systems are disjoint, $KK^*=I_D$. Define

$$
Q=K^*K,\qquad R=K^*PK,\qquad
p=\operatorname{tr}(\rho Q),\qquad t=\operatorname{tr}(\rho R).
$$

Thus $Q$ and $R$ are orthogonal projections of ranks $D$ and 1, respectively, with $R\le Q$. When $p>0$, the accepted endpoint state is $K\rho K^*/p$ and its target Bell fidelity is $f=t/p$. No conditional state or conditional fidelity is assigned when $p=0$.

Let $P_j$ denote $P$ acting on link $j$ and identity elsewhere, and define the average local fidelity observable

$$
H=\frac1n\sum_{j=1}^nP_j.
$$

The common-marginal condition implies $\operatorname{tr}(\rho H)=F$. The lower bounds below actually remain valid under the weaker assumption $\operatorname{tr}(\rho H)\ge F$; sharpness is proved in the stronger class with every complete marginal equal to $\omega_d(F)$.

## 3. Bell-string representation and finite counting

Choose Weyl matrices $U_g$, $g\in G$, so that $U_gU_h$ is a scalar of unit modulus times $U_{g+h}$, and set $|B_g\rangle=\operatorname{vec}(U_g)/\sqrt d$, with the vectorization convention fixed by

$$
(I\otimes\langle\Phi|\otimes I)
\bigl(|B_g\rangle\otimes|B_h\rangle\bigr)
=d^{-1}\zeta(g,h)|B_{g+h}\rangle,
\qquad |\zeta(g,h)|=1.
$$

This identity follows by contracting the shared matrix indices; it also verifies the normalization. Iteration gives $K$ of any Bell product as $\sqrt q$ times the Bell state indexed by the sum of its labels, times a unit phase. Absorb that phase into the corresponding orthonormal input basis vector. This is a choice of coordinates, not an additional physically performed gate.

For each $r$ in $G$, let $\mathcal H_r$ be the span of the phase-adjusted Bell strings whose sum is $r$. Its dimension is $M$, and the spaces $\mathcal H_r$ are mutually orthogonal. If $u_r$ is the normalized uniform vector in that adjusted basis, then

$$
Q|_{\mathcal H_r}=|u_r\rangle\langle u_r|,\qquad
R|_{\mathcal H_0}=|u_0\rangle\langle u_0|,\qquad
R|_{\mathcal H_r}=0\ (r\ne0).
$$

$H$ is diagonal in this basis. A string with exactly $k$ nonzero labels has eigenvalue $h_k=1-k/n$. Let $N_{0k}$ be the number of such strings with sum zero and $N_{1k}$ the number with one specified nonzero sum. Then

$$
N_{0k}=\binom nk\frac{(D-1)^k+(D-1)(-1)^k}{D},\qquad
N_{1k}=\binom nk\frac{(D-1)^k-(-1)^k}{D}. \tag{3.1}
$$

**Proof of (3.1).** For an ordered sequence of $k$ nonzero group elements, let $a_k$ and $b_k$ count sums zero and one fixed nonzero element. The value for a nonzero sum is independent of that element by induction: convolution with the uniform nonzero-label indicator preserves this two-valued property. The recurrences are

$$
a_0=1,\ b_0=0,\qquad
a_{k+1}=(D-1)b_k,\quad b_{k+1}=a_k+(D-2)b_k.
$$

Their sum $a_k+(D-1)b_k$ equals $(D-1)^k$ and their difference $a_k-b_k$ equals $(-1)^k$. Solving and choosing the $k$ nonzero positions proves the formulas. In particular, both sector counts sum to $M$. The active weights are

$$
J_0=\{0,2,3,\ldots,n\},\qquad J_1=\{1,2,\ldots,n\}.
$$

Each set has $n$ elements. All displayed active counts are positive because $D\ge4$. For $k\ge2$ one also has $N_{0k}>1$, and $N_{11}=n>1$.

For sector $r=0$ take $k\in J_0$, and for $r\ne0$ take $k\in J_1$. Define $v_{k,r}$ as the normalized uniform vector among weight-$k$ strings of total label $r$. Let

$$
A_0=\operatorname{diag}(h_k:k\in J_0),\qquad
A_1=\operatorname{diag}(h_k:k\in J_1),
$$

$$
(u_0)_k=\sqrt{N_{0k}/M},\qquad
(u_1)_k=\sqrt{N_{1k}/M}.
$$

The notation $u_0,u_1$ also denotes these coordinate vectors in the active subspaces. Their norms are one. The remaining vectors in each weight layer are orthogonal to its uniform vector. $Q$ and $R$ vanish on those remaining subspaces, while $H$ there still has eigenvalue $h_k$.

One elementary marginal fact will be used repeatedly. Distinct Bell strings in a fixed-sum sector cannot differ in only one coordinate. Therefore every off-diagonal matrix element within that sector has zero partial trace onto a single link. A state supported on a fixed-sum sector has Bell-diagonal single-link marginals. Uniform weight-$k$ diagonal data in the zero sector give each link ideal probability $1-k/n$ and equal probabilities for its nonzero Bell labels. The same statement holds for uniform weight-$k$ data averaged equally over all nonzero sectors. The position statement follows by permutation of coordinates; equality of the nonzero-label counts follows from (3.1) applied to the remaining coordinates. Cross terms between different weight layers also have zero single-link partial trace. These observations concern arbitrary $n$ and arbitrary $d$, not just qubits.

## 4. Complete success-probability and fidelity region

**Theorem 4.1 (exact common-marginal conic region).** A triple $(F,p,t)$ arises from a physical density operator with every link marginal $\omega_d(F)$ if and only if there exist real symmetric positive-semidefinite matrices $Y$ and $X$ of order $n$ and nonnegative real numbers $z_0,z_1$ such that

$$
\operatorname{tr}Y+\operatorname{tr}X+z_0+z_1=1, \tag{4.1}
$$

$$
F=\operatorname{tr}(A_0Y)+\operatorname{tr}(A_1X)
       +(1-1/n)z_1, \tag{4.2}
$$

$$
t=u_0^TYu_0,\qquad p=t+u_1^TXu_1. \tag{4.3}
$$

Every feasible point has a realization whose conditional endpoint state, whenever $p>0$, is exactly $\omega_d(t/p)$. The order of the two PSD matrices is $n$, independent of the local dimension $d$; their coefficients retain their exact dependence on $d$ and $n$. This is a statement about representation size, not constant bit complexity or a numerical-conditioning guarantee.

**Proof, necessity.** Pinch $\rho$ into the total-label sectors and then into each active subspace and its orthogonal complement. All four observables $I,H,Q,R$ are block diagonal with respect to these decompositions, so their expectations are unchanged. Let $Y$ be the active compression in the zero sector. Identify the active subspaces of the nonzero sectors by their weight labels, and let $X$ be the sum of those positive compressions. Their trace and contributions to $H,Q,R$ have precisely the forms displayed above.

Let $z$ be the total trace in the discarded subspaces, and let $w$ be their contribution to $H$. No discarded subspace has weight zero. Consequently $0\le w\le(1-1/n)z$. Set $z_1=w/(1-1/n)$ and $z_0=z-z_1$. This gives (4.1)-(4.3). The compressions may initially be complex Hermitian. Since the coefficient matrices and vectors are real, taking entrywise real parts preserves their expectations and yields real symmetric PSD matrices: for every real vector $x$, $x^T\operatorname{Re}(Y)x=x^*Yx\ge0$. This proves necessity in the stated real form.

**Proof, sufficiency.** Embed $Y$ in the zero-sector basis $(v_{k,0})_{k\in J_0}$ and embed $X/(D-1)$ in each nonzero-sector basis $(v_{k,r})_{k\in J_1}$. Their sum is positive. For the $z_0$ mass use the normalized projector onto the weight-$n$, zero-sector subspace orthogonal to $v_{n,0}$; it exists because $N_{0n}>1$. It has $H$-expectation zero and $Q$-expectation zero. Its diagonal is uniform over that weight layer. For the $z_1$ mass average, over $r\ne0$, the normalized projector onto the weight-one subspace in $\mathcal H_r$ orthogonal to $v_{1,r}$. Its dimension in each sector is $n-1>0$. It has $H$-expectation $1-1/n$ and $Q$-expectation zero. The sum of these four positive contributions has trace one and the required expectations.

The marginal fact at the end of Section 3 shows that every link marginal is exactly $\omega_d(F)$, including its off-diagonal entries. The accepted zero-sector output is $tP$. Each of the $D-1$ nonzero sectors contributes the same accepted weight $(p-t)/(D-1)$ to its own Bell state. Thus $K\rho K^*=tP+(p-t)(I_D-P)/(D-1)$, proving the endpoint-state claim and sufficiency.

The region is compact and convex before dividing by $p$. For any fixed feasible $F$ and $p>0$, minimizing and maximizing $t$ are exact semidefinite optimization problems; all intermediate $t$ values are physically attainable. Interval constraints on $F,p,t$ can be imposed directly on this region. The theorem does not require the actual input to possess the symmetries of the constructed representative.

### 4.1 Two unequal link marginals

For $n=2$ an analogous reduction keeps the two fidelities separately. It is smaller and requires no symmetry between the two links.

**Theorem 4.2 (two-link heterogeneous region).** For $d\ge2$, the complete feasible quadruples $(F_1,F_2,p,t)$, with exact link marginals $\omega_d(F_1)$ and $\omega_d(F_2)$, are exactly the solutions of

$$
Y\succeq0\ (2\times2),\quad X\succeq0\ (3\times3),\quad z\ge0,
\quad\operatorname{tr}Y+\operatorname{tr}X+z=1,
$$

$$
F_1=Y_{00}+X_{00},\quad F_2=Y_{00}+X_{11},\quad
t=a^TYa,\quad p=t+b^TXb,
$$

$$
a=\frac{(1,\sqrt{D-1})^T}{\sqrt D},\qquad
b=\frac{(1,1,\sqrt{D-2})^T}{\sqrt D}.
$$

Again there is a realization with accepted output $\omega_d(t/p)$.

**Proof.** In the zero sector, keep the zero-label coordinate and the uniform vector over the other $D-1$ coordinates. In sector $r\ne0$, keep the first-link-zero coordinate, the second-link-zero coordinate, and the uniform vector over the remaining $D-2$ coordinates. All omitted subspaces are annihilated by both local fidelity projectors and by $Q,R$, so their trace is a single $z$. This proves necessity by positive compression. For sufficiency put $Y$ in the zero sector and $X/(D-1)$ in every nonzero sector. Put the $z$ mass in the zero-sector nonzero-coordinate subspace perpendicular to its uniform vector, with density $z/(D-2)$ times that orthogonal projector. In a fixed-sum sector different first-link labels have different second-link labels, so all local coherences vanish under the partial trace. Each nonzero label of the first marginal has probability $\bigl(Y_{11}+X_{11}+X_{22}+z\bigr)/(D-1)=(1-F_1)/(D-1)$; the corresponding second-marginal expression interchanges $X_{00}$ and $X_{11}$. This proves the exact marginals and the output claim.

## 5. The sharp conditional-fidelity boundary

### 5.1 Spectral certificate

For $h_1\lt F\lt 1$, define
$$
 S_0(F)=\sum_k\frac{N_{0k}/M}{h_k-F},\qquad
 S_1(F)=\sum_k\frac{N_{1k}/M}{F-h_k}. \tag{5.1}
$$
The missing $k=1$ term in $S_0$ is omitted, so $S_0(h_1)$ is well defined. We have
$$
 S_0(h_1)=\frac nM\left(1-\sum_{k\ge2}\frac{N_{0k}}{k-1}\right)\lt 0, \tag{5.2}
$$
because $N_{02}\ge3$. Also $S_0(F)\to+\infty$ as $F\uparrow1$, and
$$
 S_0'(F)=\sum_k\frac{N_{0k}/M}{(h_k-F)^2}>0.
$$
Consequently there is a unique
$$
 \mu=\mu_{n,D}\in(h_1,1)
 \quad\text{such that}\quad S_0(\mu)=0. \tag{5.3}
$$
On $(\mu,1)$, both $S_0,S_1$ are positive. Set
$$
 a=1/S_0(F),\quad b=1/S_1(F),\quad
 \lambda=a+b,\quad
 \gamma_{n,D}(F)=\frac{b}{a+b}=\frac{S_0(F)}{S_0(F)+S_1(F)}. \tag{5.4}
$$

**Theorem 5.1 (sharp conditional fidelity).** If every elementary link has marginal $\omega_d(F)$ and $p>0$, then for $\mu\lt F\lt 1$,
$$
 f\ge \gamma_{n,D}(F). \tag{5.5}
$$
For each such $F$, an explicitly constructible global state with all of the exact marginals $\omega_d(F)$ attains equality. Its conditional output is precisely the isotropic state $\omega_d(\gamma_{n,D}(F))$.

**Proof of the bound.** In the zero-total sector, $H$ has unique largest eigenvalue $1$, and every other eigenvalue is at most $h_2\lt h_1\lt F$. The vector
$(H-FI)^{-1}u_0$ is an eigenvector of
$H-a|u_0\rangle\langle u_0|$ with eigenvalue $F$, by (5.1) and $aS_0=1$. A subtraction of a positive rank-one operator cannot increase any eigenvalue; thus this matrix has at most one eigenvalue greater than $h_2$. Its exhibited eigenvalue $F$ is therefore the largest.

In a nonzero-total sector, every eigenvalue of $H$ is at most $h_1\lt F$. The vector $(FI-H)^{-1}u_r$ is an eigenvector of $H+b|u_r\rangle\langle u_r|$ with eigenvalue $F$. On the codimension-one subspace orthogonal to $u_r$, the Rayleigh quotient is at most $h_1$; the min-max characterization therefore gives at most one eigenvalue above $h_1$. Again the exhibited eigenvalue is the largest. Unused directions in each weight class are included in these arguments.

Combining sectors yields the exact operator certificate
$$
 H-\lambda(R-\gamma_{n,D}(F)Q)\le FI. \tag{5.6}
$$
Taking its expectation in $\rho$, using $\operatorname{tr}(\rho H)=F$, and dividing by $\lambda p>0$ proves (5.5). More generally, the same bound holds whenever the average local Bell fidelity is at least $F$; exact isotropic marginals are needed for the sharpness statement, not for the inequality. $\square$

### 5.2 Exact equality states and complete local marginals

For $\mu\lt F\lt 1$, let
$$
 T_0=\sum_k\frac{N_{0k}/M}{(h_k-F)^2},\qquad
 T_1=\sum_k\frac{N_{1k}/M}{(F-h_k)^2}.
$$
Define normalized vectors
$$
 |G_F\rangle=T_0^{-1/2}(H-FI)^{-1}u_0,
 \qquad
 |B_{F,r}\rangle=T_1^{-1/2}(FI-H)^{-1}u_r\quad(r\ne0). \tag{5.7}
$$
They are the equality eigenvectors used above. Their mean local fidelities and success probabilities are
$$
 m_0=F+\frac{S_0}{T_0},\qquad
 q_0=\frac{S_0^2}{T_0},
 \qquad
 m_1=F-\frac{S_1}{T_1},\qquad
 q_1=\frac{S_1^2}{T_1}. \tag{5.8}
$$
In particular $m_1\lt F\lt m_0$. Set
$$
 \theta=\frac{F-m_1}{m_0-m_1}
 =\frac{S_1T_0}{S_0T_1+S_1T_0}\in(0,1),
$$
and take
$$
 \rho_F^*=\theta |G_F\rangle\langle G_F|
 +\frac{1-\theta}{D-1}\sum_{r\ne0}|B_{F,r}\rangle\langle B_{F,r}|. \tag{5.9}
$$

We verify the complete marginal condition, rather than only its scalar fidelity. A state supported in one total-label sector has Bell-diagonal one-link marginals: a partial trace can retain a matrix element between two Bell strings only if all the other labels agree, in which case the fixed total forces the remaining label to agree as well. The squared amplitudes of $G_F$, and of each $B_{F,r}$, depend only on the string weight. Hence all positions have the same zero-label probability, equal to the expectation of $H$.

Within the zero-total sector, each fixed nonzero label at a given position has the same diagonal weight: the remaining labels must have sum equal to its negative, and (3.1) gives the same count for every nonzero sum. For the nonzero sectors the corresponding assertion holds after averaging uniformly over $r\ne0$. Indeed, for a fixed nonzero label $a$, summing over $r\ne0$ counts all remaining sums except $-a$, and the excluded count is independent of the nonzero choice of $a$. This also holds separately for each weight. Thus the one-link marginals of the first component in (5.9) are $\omega_d(m_0)$, and those of the averaged second component are $\omega_d(m_1)$. Since $\theta m_0+(1-\theta)m_1=F$, every link has marginal exactly $\omega_d(F)$.

The contraction identity of Section 3 maps the zero-total component to the target Bell vector and each nonzero component to its indicated nonzero Bell vector. Consequently the conditional output is isotropic. The achieved success and target probabilities are
$$
 p_*=
 \frac{S_0S_1(S_0+S_1)}{S_0T_1+S_1T_0}>0,
 \qquad
 t_*=
 \frac{S_1S_0^2}{S_0T_1+S_1T_0}. \tag{5.10}
$$
Their ratio equals $\gamma_{n,D}(F)$. This completes sharpness, including nonzero yield and the complete local-state constraints.

### 5.3 Polynomial expression and the correct root

Put $\delta=n(1-F)$. For $F>h_1$, we have $0\lt \delta\lt 1$. Define
$$
 T(\delta)=\sum_{k=0}^n\frac{(-1)^k\binom nk}{\delta-k}
 =\frac{n!}{\delta\prod_{j=1}^n(j-\delta)}>0. \tag{5.11}
$$
The partial-fraction identity follows by comparing residues and the value at infinity. By (3.1),
$$
 S_0+S_1=\frac nM T(\delta),
$$
while
$$
 S_0=\frac{n}{MD}\left[
 \sum_{k=0}^n\frac{\binom nk(D-1)^k}{\delta-k}
 +(D-1)T(\delta)\right].
$$
Let $A(\delta)$ denote the first sum in brackets. The ratio $A/T$ is a polynomial of degree at most $n$. At every integer $k\in\{0,\dots,n\}$, its value, computed as a residue ratio, is $(1-D)^k$. Newton interpolation therefore gives
$$
 \frac{A(\delta)}{T(\delta)}
 =\sum_{j=0}^n(-D)^j\binom\delta j.
$$
It follows that
$$
 \boxed{\quad
 \gamma_{n,D}(F)=g_{n,D}(\delta)
 :=\frac{D-1+\sum_{j=0}^n(-D)^j\binom\delta j}{D}.
 \quad} \tag{5.12}
$$
Equivalently, on $0\lt \delta\lt 1$,
$$
 g_{n,D}(\delta)
 =1-\sum_{j=1}^n
 \frac{D^{j-1}}{j!}\,\delta\prod_{k=1}^{j-1}(k-\delta). \tag{5.13}
$$
The empty product for $j=1$ is one.

Let $\delta_0=n(1-\mu)$. It is the unique zero of $g_{n,D}$ in the open interval $(0,1)$, because $T>0$ there and $S_0$ has exactly one zero. The polynomial also vanishes at the endpoint $\delta=1$; that endpoint zero results from a pole of $T$, and is not a zero of $S_0(h_1)$. In particular, one must not select $\delta=1$ as the spectral threshold.

The threshold obeys the useful bound
$$
 0\lt \delta_0\le
 \frac{2}{1+\binom n2(D-1)}\lt 1. \tag{5.14}
$$
The upper bound is attained when $n=2$. Indeed, at $\delta_0$, equation $S_0=0$ reads
$$
 \frac1{\delta_0}=\sum_{k\ge2}\frac{N_{0k}}{k-\delta_0}
 \ge\frac{N_{02}}{2-\delta_0}.
$$

The bound is strictly increasing in $F\in(\mu,1)$. This follows directly from (5.4): $S_0'>0$, $S_1'\lt 0$, and both sums are positive. Its limits are zero as $F\downarrow\mu$ and one as $F\uparrow1$. It is not necessary, and would in general be incorrect, to assert that the entire polynomial is monotone throughout $0\lt \delta\lt 1$.

For $n=2$,
$$
 g_{2,D}(\delta)=(1-\delta)(1-D\delta/2),
 \qquad \mu=1-1/D,
$$
so (5.12) reduces to
$$
 \gamma_{2,D}(F)=(2F-1)(DF-D+1). \tag{5.15}
$$
For two qubit links, $D=4$, this is $(2F-1)(4F-3)$, with threshold $\mu=3/4$.

### 5.4 Zero fidelity and the critical nonattainment

Define the normalized vector
$$
 |G_{\rm dark}\rangle=
 T_0(\mu)^{-1/2}(H-\mu I)^{-1}u_0. \tag{5.16}
$$
All denominators are nonzero because $h_1\lt \mu\lt 1$. The equation $S_0(\mu)=0$ gives
$\langle u_0,G_{\rm dark}\rangle=0$. Hence this vector has zero success probability, and its mean local fidelity is $\mu$. The same marginal-counting argument used above proves that each complete one-link marginal is $\omega_d(\mu)$.

For $r\ne0$, let $L_r=v_{n,r}$, the normalized uniform vector on strings with every link label nonzero and total $r$. Such strings exist because
$$
 N_{1n}=\frac{(D-1)^n-(-1)^n}{D}>0.
$$
Set
$$
 L=\frac1{D-1}\sum_{r\ne0}|L_r\rangle\langle L_r|. \tag{5.17}
$$
All its local marginals equal $\omega_d(0)$, its target probability is zero, and its success probability is $N_{1n}/M>0$. Its conditional output is $\omega_d(0)$.

For every $0\le F\lt \mu$, the state
$$
 \frac F\mu |G_{\rm dark}\rangle\langle G_{\rm dark}|
 +(1-F/\mu)L \tag{5.18}
$$
has all marginals $\omega_d(F)$, positive success probability, and zero conditional target fidelity.

At $F=\mu$, zero conditional fidelity is impossible with positive success probability. To prove this, first consider $H$ compressed to $u_0^\perp$ inside the zero-total sector. Its largest eigenvalue is $\mu$, with one-dimensional eigenspace spanned by $G_{\rm dark}$. The upper bound follows, for example, by restricting the zero-sector inequality in (5.6) to $u_0^\perp$ and letting $F\downarrow\mu$. The vector (5.16) attains the bound. Uniqueness follows from the eigenvalue equation: if $x\perp u_0$ is a compressed eigenvector with eigenvalue $\mu$, then $(H-\mu I)x$ is proportional to $u_0$, and $H-\mu I$ is invertible.

In every nonzero-total sector, $H\le h_1I\lt \mu I$. If a positive density operator satisfies $\operatorname{tr}(\rho R)=0$, its support is contained in $\ker R$. Equality $\operatorname{tr}(\rho H)=\mu$ then forces its support into the sole maximum eigenspace just described, so it is $|G_{\rm dark}\rangle\langle G_{\rm dark}|$ and has zero success probability. This contradiction proves nonattainment.

Nevertheless, zero is the infimum at the exact marginals $\omega_d(\mu)$. For $x>\mu$, mix the attaining state $\rho_x^*$ from (5.9) with $L$, using weights $\mu/x$ and $1-\mu/x$. The resulting marginals are exactly $\omega_d(\mu)$; success is positive; and its conditional fidelity is at most $\gamma_{n,D}(x)$. Let $x\downarrow\mu$. Each output in this sequence is isotropic.

### 5.5 The complete attainable interval

Conditional fidelity one is attainable at every $F\in[0,1]$. Indeed,
$$
 N_{0n}=\frac{(D-1)^n+(D-1)(-1)^n}{D}>0.
$$
Mix, with weights $F$ and $1-F$, the all-zero Bell product state and the uniform incoherent mixture of weight-$n$, zero-total Bell strings. Their link marginals are respectively $\omega_d(1)$ and $\omega_d(0)$. Every string has total zero, so the selected record has probability $1/M$ and its conditional endpoint state is the target Bell state. This also proves attainability at the endpoints $F=0,1$.

At $F=1$, the compatible global state is unique. Indeed, for each link projector $P_j$, positivity and $\operatorname{tr}(\rho P_j)=1$ imply
$$
\bigl\|(I-P_j)\rho^{1/2}\bigr\|_{\mathrm{HS}}^2
=\operatorname{tr}\bigl(\rho(I-P_j)\bigr)=0.
$$
Thus the support of $\rho$ lies in the range of every $P_j$. These commuting projectors act on separate links, and their common range is the one-dimensional span of $|\Phi\rangle^{\otimes n}$. The trace-one condition therefore forces $\rho=P^{\otimes n}$. Its selected-record probability is $1/M$ and its conditional fidelity is one, which establishes the singleton case at $F=1$ in (5.19).

Mixtures of any two states with the same complete local marginals preserve those marginals. Their conditional fidelity, with both success probabilities positive, varies continuously through the interval between the two endpoint ratios. Combining this fact with the lower-bound constructions gives the exact sets
$$
 \boxed{
 \mathcal F_{n,d}(F)=
 \begin{cases}
 [0,1],&0\le F\lt \mu,\\
 (0,1],&F=\mu,\\
 [\gamma_{n,D}(F),1],&\mu\lt F\lt 1,\\
 \{1\},&F=1.
 \end{cases}}
 \tag{5.19}
$$
At $F=\mu$, given any desired $f>0$, first choose a member of the approximating sequence with fidelity below $f$, then mix it with a fidelity-one state with the same local marginals. This proves attainability of every positive value, not merely the existence of the infimum.

## 6. Closed two-link boundary

For $n=2$, the high-fidelity branch is

$$
\gamma_{2,D}(F)=(2F-1)(DF-D+1),\qquad 1-1/D\lt F\le1.
$$

The exact zero threshold is $\mu=1-1/D$. The endpoint nonattainment and low-fidelity intervals remain as in Section 5. Direct substitution into the equality-state formulas gives the positive success probability

$$
p_*(F)=\frac{(DF-D+1)(2DF-D+2)}{DF(4DF-3D+2)}. \tag{6.1}
$$

All denominators are positive in the displayed range. At $F=1$ the expression is $1/D$, the ideal selected-record probability. To verify (6.1) without a numerical optimizer, use

$$
S_0=\frac{DF-D+1}{DF(1-F)},\qquad
S_1=\frac{2DF-D+2}{DF(2F-1)},\qquad
T_0=S_0',\quad T_1=-S_1'
$$

in (5.10) and cancel factors; the endpoint $F=1$ is handled by its direct ideal state. The isotropic output of the attaining state has fidelity $\gamma_{2,D}(F)$.

For $d=2$ and $F=9/10$, these formulas give

$$
\gamma_{2,4}(9/10)=12/25,\qquad p_*(9/10)=13/66.
$$

The independent isotropic source instead has fidelity $F^2+(1-F)^2/3=61/75$. Arbitrarily correlated sources that are already diagonal in the product Bell basis have sharp lower fidelity $2F-1=4/5$, as follows from Theorem 8.3. These are three different source classes. The smaller unrestricted value does not imply that every coherent source is entangled across the partition between elementary links; no such structural claim is needed.

## 7. Input tomography and record statistics do not certify independence

### 7.1 Identical isotropic marginals and one specified record

The preceding optimum minimizes over all positive success probabilities. The following construction shows that the uncertainty is not removed by checking that the probability of the selected record equals its independent-source prediction.

**Theorem 7.1 (identical local tomography and identical selected-record rate).** For all $n\ge2$, $d\ge2$, let $q=D^{1-n}$ and

$$
F_{\mathrm{match}}=1-2(1-1/D)q.
$$

There is a joint source with every complete link marginal $\omega_d(F_{\mathrm{match}})$, selected-record probability exactly $q$, and accepted output $\omega_d(0)$. The independent source with precisely the same link marginals also has selected-record probability $q$, but its accepted fidelity is

$$
f_{\mathrm{ind}}=\frac{1+(D-1)(1-2q)^n}{D}. \tag{7.1}
$$

For fixed $d$, $F_{\mathrm{match}}$ and $f_{\mathrm{ind}}$ both tend to one as $n$ tends to infinity, whereas the first source always gives a separable accepted output. The selected-record probability $q$ itself tends to zero exponentially.

**Proof.** Put $|I\rangle=|\Phi\rangle^{\otimes n}$, and define $|\chi_r\rangle=K^*|B_r\rangle$. Since $KK^*=I_D$, these $D$ vectors are orthonormal. Each is a tensor product of the internal selected Bell states and one endpoint Bell state. Every original link has its two systems paired with systems outside that link, so each $\chi_r$ has original-link marginal $I_D/D$. The Bell-string expansion also shows

$$
\langle\chi_0|I\rangle=\sqrt q,\qquad
\langle\chi_r|I\rangle=0\quad(r\ne0),
$$

$$
\operatorname{tr}_{\ne j}|I\rangle\langle\chi_0|=\sqrt q\,P
\quad\text{for every original link }j. \tag{7.2}
$$

For completeness, in the partial trace in (7.2) every other ket Bell label is zero. The only surviving bra Bell string has the same other labels; its total label is zero, so its remaining label is also zero. Its coefficient in $\chi_0$ is $\sqrt q$. This proves the entire matrix identity, not just its trace.

Set

$$
|\psi\rangle=\frac{|I\rangle-\sqrt q|\chi_0\rangle}{\sqrt{1-q}},
\qquad
\rho_{\mathrm{match}}=(1-q)|\psi\rangle\langle\psi|
  +\frac q{D-1}\sum_{r\ne0}|\chi_r\rangle\langle\chi_r|. \tag{7.3}
$$

Here $q\lt 1$. The vector $\psi$ is normalized and $K|\psi\rangle=0$, and (7.3) is a positive trace-one operator. Equations (7.2) and the $\chi_r$ marginals give, for every link,

$$
(\rho_{\mathrm{match}})_j=(1-2q)P+\frac{2q}{D}I_D
=\omega_d(F_{\mathrm{match}}).
$$

On applying $K$ to (7.3),

$$
K\rho_{\mathrm{match}}K^*=q\frac{I_D-P}{D-1}.
$$

This proves the exact probability and accepted state. The separability of $\omega_d(0)$ is established in Lemma 8.1 below.

For the independent comparison, the Bell-label law on each link is $(1-2q)\delta_0+2q\,u_G$, where $u_G$ is uniform on $G$. Each Bell string has selected-record probability $q$. Conditional on that record, labels add, and convolution with $u_G$ is absorbing. The $n$-fold convolution is $(1-2q)^n\delta_0+[1-(1-2q)^n]u_G$, which proves (7.1). Finally,

$$
0\le1-f_{\mathrm{ind}}\le2(1-1/D)nq\longrightarrow0.
$$

No independence is inferred for $\rho_{\mathrm{match}}$. The construction is allowed to use arbitrary global quantum correlations; we make no claim that it can be generated by sources sharing only a classical random variable.

For the smallest pair $n=2$, $d=2$, the independent output is itself separable: $q=1/4$, $F_{\mathrm{match}}=5/8$, and $f_{\mathrm{ind}}=7/16$. The theorem is not stated as entanglement-versus-separability for every finite parameter. For $n\ge3$, Bernoulli's inequality gives $(1-2q)^n\ge1-2n/4^{n-1}\ge5/8>1/(d+1)$, so the independent output is entangled. For $n=2$, $d\ge3$, $(1-2/d^2)^2\ge49/81>1/(d+1)$, with the same conclusion.

### 7.2 Arbitrary accepted sets and the full record distribution

The previous theorem keeps the stronger symmetry of identical isotropic marginals. A different construction removes the single-record restriction. Here the complete link marginals may be different Bell-diagonal states; they are matched exactly between the correlated and independent sources.

Let $\mathcal S$ be the set of all $M=D^{n-1}$ complete Bell records. Write $K_s$ for the contraction of record $s$, $Q_s=K_s^*K_s$, and $L_s=C_sK_s$ for its known corrected contraction. The correction $C_s$ can be chosen to act only on the last endpoint $B_n$, with a scalar phase chosen so that

$$
L_s|I\rangle=M^{-1/2}|\Phi\rangle,
\qquad |I\rangle=|\Phi\rangle^{\otimes n}.
$$

The internal Bell measurement is complete: the $Q_s$ are mutually orthogonal projections and $\sum_s Q_s=I$. The Weyl contraction identity of Section 3 gives

$$
L_s|B_{a_1}\rangle\cdots|B_{a_n}\rangle
=M^{-1/2}\zeta_s(a_1,\ldots,a_n)|B_{a_1+\cdots+a_n}\rangle,
\qquad |\zeta_s|=1. \tag{7.4}
$$

In particular, $Q_s$ preserves each total-label sector. Equation (7.4) follows by inserting the measured Weyl matrices in the same index contraction: their labels contribute a known additive offset, canceled by $C_s$; their commutations change only the scalar phase. It holds for arbitrary $d$, without requiring $d$ to be prime.

**Theorem 7.2 (indistinguishable input tomography and full record law).** For every nonempty, predetermined subset $A\subseteq\mathcal S$, put $q_A=|A|/M$. There are Bell-diagonal link states $\tau_1,\ldots,\tau_n$ and a joint source $\rho_A$ such that:

1. The complete link marginals of $\rho_A$ are exactly $\tau_j$, and $\operatorname{tr}(P\tau_j)\ge1-2q_A$ for every $j$.
2. Every complete record, accepted or rejected, has probability exactly $1/M$ under both $\rho_A$ and the independent source $\bigotimes_j\tau_j$. Thus their entire classical record distributions, as well as their complete local input states, agree.
3. Under $\rho_A$, each accepted record has corrected output $\omega_d(0)$, whereas each rejected record has corrected output $P$. In particular the output conditioned on acceptance is separable and has zero target fidelity.
4. Under $\bigotimes_j\tau_j$, the corrected output is independent of the record, and its target fidelity is at least $1-2nq_A$.

The acceptance probability is exactly $q_A$ for both sources. The statement gives a source for each fixed acceptance rule; it does not assert one source that defeats all rules simultaneously.

**Proof.** Set $Q_A=\sum_{s\in A}Q_s$. Since every record of $|I\rangle$ has probability $1/M$,

$$
\langle I|Q_A|I\rangle=q_A,
\quad |\chi_A\rangle=\frac{Q_A|I\rangle}{\sqrt{q_A}},
\quad |\psi_A\rangle=(I-Q_A)|I\rangle.
$$

The vector $\chi_A$ is normalized, while $\|\psi_A\|^2=1-q_A$. Let $W_r$ be a Weyl unitary on the first endpoint $A_1$ that maps $|\Phi\rangle$ to the Bell state indexed by $r$, up to phase. It commutes with every internal projection and with the correction on $B_n$. Define

$$
\rho_A=|\psi_A\rangle\langle\psi_A|
 +\frac{q_A}{D-1}\sum_{r\ne0}
 W_r|\chi_A\rangle\langle\chi_A|W_r^*. \tag{7.5}
$$

This is positive and has trace $(1-q_A)+q_A=1$, including when $A=\mathcal S$ and $\psi_A=0$. Orthogonality of the record projections gives, for $s\in A$,

$$
L_s\psi_A=0,\qquad L_s\chi_A=\frac{|\Phi\rangle}{\sqrt{Mq_A}}.
$$

Thus $L_s\rho_A L_s^*=M^{-1}\omega_d(0)$. For $s\notin A$ one instead has $L_s\chi_A=0$ and $L_s\psi_A=M^{-1/2}|\Phi\rangle$, so $L_s\rho_A L_s^*=M^{-1}P$. This proves the entire record distribution and the stated conditional outputs. Separability follows from Lemma 8.1.

It remains to establish the complete local states and a genuine independent comparison with those same states. Write $\sigma_j$ for the $j$-th link marginal of $|\chi_A\rangle\langle\chi_A|$. Since every $Q_s$ preserves total label, $\chi_A$ is supported in the zero-label sector. The marginal observation of Section 3 therefore makes every $\sigma_j$ Bell diagonal. Moreover,

$$
\operatorname{tr}_{\ne j}\bigl(|I\rangle\langle Q_AI|\bigr)=q_AP. \tag{7.6}
$$

Indeed, in the Bell-string expansion of $Q_A|I\rangle$ the partial trace against the all-zero ket can retain only a string that is zero at every other position. Its total label is zero, so the retained position must also be zero. The coefficient is $\langle I|Q_A|I\rangle=q_A$, proving (7.6) as a matrix identity. Expansion of $|\psi_A\rangle\langle\psi_A|$ now gives the complete link marginals

$$
\tau_j=(1-2q_A)P+2q_A\sigma_j\quad(j\ne1), \tag{7.7}
$$

$$
\tau_1=(1-2q_A)P+q_A\sigma_1
 +\frac{q_A}{D-1}\sum_{r\ne0}W_r\sigma_1W_r^*. \tag{7.8}
$$

In (7.8), $W_r$ acts on the first half of the first link. Weyl conjugation permutes its Bell basis. These are Bell-diagonal density matrices because they are actual marginals of the positive trace-one operator (7.5); when $q_A>1/2$, positivity is not inferred by treating the displayed coefficients as a convex mixture. Each target overlap is at least $1-2q_A$, since the remaining terms in (7.7)-(7.8) are positive. This lower bound is allowed to be vacuous for large $q_A$.

The independent comparison $\rho_{\mathrm{ind}}=\bigotimes_j\tau_j$ is a mixture of product Bell strings. By (7.4) each string has probability $1/M$ for each record, and its corrected output projector depends only on the sum of its labels. Hence the full record law is uniform and the corrected state is the same for every record, including after conditioning on $A$. Put $F_j=\operatorname{tr}(P\tau_j)$. The all-zero string contributes $\prod_j F_j$ to its zero-output-label probability, and other strings can only increase it. Therefore

$$
f_{\mathrm{ind}}\ge\prod_{j=1}^n F_j
\ge 1-\sum_{j=1}^n(1-F_j)
\ge1-2nq_A. \tag{7.9}
$$

The middle inequality holds for all $F_j\in[0,1]$, including when its right-hand side is negative. This completes every claim.

**Corollary 7.3 (polynomial-rate failure of local-input certification).** Fix $d\ge2$. For any sequence of nonempty acceptance sets with $nq_{A_n}\to0$, the construction has every local fidelity tending to one and an independent-source conditional fidelity tending to one, but its own conditional output is always the separable state $\omega_d(0)$. The exact local matrices and the entire distribution of measurement records agree between the two sources.

For example, choose any $A_n$ with

$$
|A_n|=\left\lfloor\frac{D^{n-1}}{n^2}\right\rfloor.
$$

This is nonzero for all $n\ge2$, and $q_{A_n}\sim n^{-2}$ because $n^2D^{1-n}\to0$. Every local fidelity is at least $1-2/n^2$ and the independent conditional fidelity is at least $1-2/n$. Thus the separation does not require an exponentially small acceptance probability. It does not claim a nonvanishing-rate separation: the acceptance probability still tends to zero.

A common class of partial acceptance rules is also included. If each internal station accepts a prescribed set of $b$ Bell results, with fixed $1\le b\lt D$, their Cartesian-product acceptance set has $q_A=(b/D)^{n-1}$ and satisfies the corollary. This is a statement about the ideal partial Bell instrument described here, not a model of detector loss or an implementation claim for a particular optical apparatus.

The theorem permits heterogeneous Bell-diagonal marginals for a general $A$. It does not extend the exact common-isotropic conic region or polynomial optimum of Sections 4-5 to arbitrary acceptance sets. Nor does it cover acceptance sets secretly randomized after the source is fixed. If all records are accepted, (7.5) still defines a valid source and gives the claimed record law, but the near-perfect local-fidelity limit of Corollary 7.3 does not apply.

Here individual-link tomography means the complete reduced density matrix of each separate link. It does not include joint statistics from informationally complete measurements across different links; such additional data can distinguish the two global sources.

**Corollary 7.4 (globally close sources and separated accepted outputs).** Define trace distance by $T(\rho,\sigma)=\tfrac12\|\rho-\sigma\|_1$. The sources of Theorem 7.2 satisfy

$$
T(\rho_A,|I\rangle\langle I|)
=\frac{q_A+\sqrt{4q_A-3q_A^2}}2,
\tag{7.10}
$$

$$
T(\rho_A,\rho_{\mathrm{ind}})
\le\frac{q_A+\sqrt{4q_A-3q_A^2}}2+2nq_A.
\tag{7.11}
$$

If $nq_A\to0$, this global distance tends to zero, while the trace distance of the two accepted outputs tends to one. For the choice $q_A\sim n^{-2}$ in Corollary 7.3, the right-hand side of (7.11) is $O(n^{-1})$.

**Proof.** When $0\lt q_A\lt 1$, the vectors $u=\chi_A$ and $v=\psi_A/\sqrt{1-q_A}$ are orthonormal and $|I\rangle=\sqrt{q_A}u+\sqrt{1-q_A}v$. The $D-1$ vectors $W_ru$, $r\ne0$, are normalized, lie in distinct nonzero total-label sectors, and are orthogonal to $u,v$. On the span of $u,v$, the difference $\rho_A-|I\rangle\langle I|$ is

$$
\begin{pmatrix}
-q_A&-\sqrt{q_A(1-q_A)}\\
-\sqrt{q_A(1-q_A)}&0
\end{pmatrix}.
$$

Its eigenvalues have opposite signs and absolute sum $\sqrt{4q_A-3q_A^2}$. The other nonzero eigenvalues of the difference are positive with total sum $q_A$, proving (7.10). At $q_A=1$, the two states have orthogonal support and (7.10) follows directly. The independent comparator is Bell diagonal in the product basis, so

$$
T(\rho_{\mathrm{ind}},|I\rangle\langle I|)
=1-\prod_j F_j\le2nq_A.
$$

The triangle inequality proves (7.11). The independent accepted state is Bell diagonal and has target mass $f_{\mathrm{ind}}$, whereas $\omega_d(0)$ has target mass zero. Their trace distance is at least $f_{\mathrm{ind}}\ge1-2nq_A$: in that common diagonal basis, the total absolute difference on all nontarget entries is at least the absolute difference of their sums, which equals $f_{\mathrm{ind}}$. Trace distance is also at most one. This proves the asserted limit.

This is an explicit conditional amplification result under exact equality of the specified calibration data. No optimal trace-distance modulus or optimal general independence test is asserted. The unconditioned corrected output of $\rho_A$ is $(1-q_A)P+q_A\omega_d(0)$, so its unconditioned fidelity tends to one in the same regime.

## 8. Exact entanglement certification and the role of dephasing

### 8.1 A self-contained isotropic separability criterion

**Lemma 8.1.** The state $\omega_d(f)$ is separable if and only if $0\le f\le1/d$. Every separable state $\sigma$ satisfies $\operatorname{tr}(P\sigma)\le1/d$.

**Proof.** For a normalized product vector $a\otimes b$,

$$
|\langle\Phi|a\otimes b\rangle|^2
=d^{-1}\left|\sum_j a_jb_j\right|^2\le d^{-1}
$$

by Cauchy-Schwarz. Convexity gives the statement for separable states and proves nonseparability when $f>1/d$.

For the converse, the following finite ensemble avoids any appeal to Haar integration. Include the $d$ standard basis vectors $e_j$ with weight $1/[d(d+1)]$ each, and all $4^d$ vectors $u=(i^{a_1},\ldots,i^{a_d})/\sqrt d$, $a_j\in\{0,1,2,3\}$, with weight $d/[(d+1)4^d]$ each. Call these weights $w_u$. Their sum is one. Averaging the independent fourth-root phases gives

$$
\sum_u w_u|u\rangle\langle u|=I_d/d,
$$

$$
\sum_u w_u|u\rangle\langle u|\otimes
 |\overline u\rangle\langle\overline u|
=\frac{I_D+dP}{d(d+1)}=\omega_d(1/d). \tag{8.1}
$$

To verify the second identity directly, a flat-phase matrix element survives exactly when its positive and negative phase indices pair. The flat-phase part equals $\bigl[I_D+dP-\sum_j|j,j\rangle\langle j,j|\bigr]/d^2$. The standard-basis part cancels the subtracted diagonal terms with the displayed weights. This establishes (8.1) entry by entry. Similarly,

$$
\sum_u w_u |u\rangle\langle u|\otimes
 \frac{I_d-|\overline u\rangle\langle\overline u|}{d-1}
=\frac{I_D-P}{D-1}=\omega_d(0). \tag{8.2}
$$

Every summand is a product of two positive trace-one operators. Thus both endpoint states in (8.1)-(8.2) are separable, and convex combinations give every $f\in[0,1/d]$. This also proves the boundary cases.

Let $\gamma_{n,D}(F)$ denote the sharp infimum in Theorem 5.1 and Section 5.5, and let $\mu_{n,D}$ be its zero-threshold parameter. Since the positive branch increases continuously from zero to one, there is a unique

$$
F_{\mathrm{ent}}(n,d)\in(\mu_{n,D},1)
\quad\text{such that}\quad
\gamma_{n,D}(F_{\mathrm{ent}})=1/d. \tag{8.3}
$$

**Corollary 8.2 (necessary and sufficient common-marginal guarantee).** Every compatible joint source has an entangled accepted endpoint state whenever the specified record has positive probability if and only if $F>F_{\mathrm{ent}}(n,d)$.

**Proof.** Above the threshold, the sharp lower bound and Lemma 8.1 certify every output. At and below the threshold, the constructions in Theorem 5.1 realize an isotropic accepted state with fidelity at most $1/d$. At $F=\mu$ the zero infimum is not attained, but a strictly positive fidelity less than $1/d$ is attainable, so this endpoint also fails a universal guarantee. Thus the statement concerns actual separability of a feasible output, not merely failure of one witness.

For two links, Section 6 gives

$$
F_{\mathrm{ent}}(2,d)
=\frac{3d^2-2+\sqrt{(d^2-2)^2+8d}}{4d^2}.
$$

In particular $F_{\mathrm{ent}}(2,2)=(5+\sqrt5)/8$. Local fidelities $F=9/10$ are below this threshold: the sharp example has conditional fidelity $12/25$ and is separable, with success probability $13/66$. These statements refer to the fixed Bell record and arbitrary compatible source correlations.

### 8.2 Independent Bell dephasing and its exact minimax guarantee

Apply the standard Bell pinching channel on each elementary link,

$$
\mathcal D(\sigma)=\sum_{g\in G}|B_g\rangle\langle B_g|\sigma
 |B_g\rangle\langle B_g|,
$$

using the product channel $\mathcal D^{\otimes n}$ on the joint source. This preserves every Bell-diagonal link marginal but need not remove correlations between the resulting classical Bell labels. It can be implemented by independently sampling bilateral Weyl operations on the links and averaging over their seeds. The guarantee below is for this CPTP averaged channel, conditioned only on the specified Bell record; it is not a guarantee after conditioning again on the individual dephasing seeds. Independent fresh seeds across links matter.

**Theorem 8.3 (sharp dephased bound).** For every $n\ge2$, $d\ge2$ and $0\le F\le1$, after this dephasing every complete Bell record has probability $q=D^{1-n}$. The smallest possible conditional target fidelity among all sources with exact common marginal $\omega_d(F)$ is

$$
\gamma^{\mathrm{diag}}_n(F)=\max\{0,1-n(1-F)\}. \tag{8.4}
$$

The lower value is attained with an isotropic accepted output. Consequently the necessary and sufficient guarantee of output entanglement in this dephased class is

$$
F>1-\frac{1-1/d}{n}. \tag{8.5}
$$

**Proof.** The dephased source is a probability distribution on Bell strings, with arbitrary dependencies. Every particular string has probability $q$ for the selected record, so conditioning does not reweight this distribution. Its output is indexed by the sum of the labels. The event that every label is zero implies a zero output label; the union bound therefore gives probability at least $1-n(1-F)$, and positivity gives (8.4).

To attain the bound for $F\ge1-1/n$, assign probability $1-n(1-F)$ to the all-zero string and probability $(1-F)/(D-1)$ to each string with one specified nonzero label at one specified position. Each link has exactly the required marginal, and the nonzero output labels are uniform.

For $F\le1-1/n$, use a mixture of two uniform laws. The first is uniform over the single-error strings, giving local fidelity $1-1/n$. The second is uniform over all strings with every label nonzero and with total label nonzero, giving local fidelity zero. The latter set is nonempty by (3.1); its local nonzero labels and its output nonzero labels are uniform by the same two-valued counting argument. Both laws have output fidelity zero, so their mixture attains every $F$ in the stated interval with isotropic output $\omega_d(0)$. Equation (8.5) now follows from Lemma 8.1, with strict inequality at the separable boundary.

The dephasing operation and the union-bound proof are standard. The content relevant to this paper is their exact attainable guarantee under the same complete marginal information, compared with the unrestricted sharp boundary. No optimality among all possible LOCC preprocessing channels is asserted.

## 9. The fixed-dimension large-chain limit

The exact polynomial yields a sharp asymptotic scale for every fixed target output fidelity, not just entanglement. Put

$$
B_n=\sum_{j=1}^n\frac{D^{j-1}}j,\qquad
H_{n-1}=\sum_{k=1}^{n-1}\frac1k.
$$

For $0\le\delta\lt 1$, the polynomial of Section 5 satisfies

$$
1-g_{n,D}(\delta)
=\delta\sum_{j=1}^n\frac{D^{j-1}}j
 \prod_{k=1}^{j-1}(1-\delta/k). \tag{9.1}
$$

The empty product is one. Since all factors lie in $[0,1]$, their product is at most one and at least $1-\delta H_{n-1}$. Thus

$$
\delta B_n(1-\delta H_{n-1})
\le1-g_{n,D}(\delta)\le\delta B_n. \tag{9.2}
$$

Fix $c\in(0,1]$. Let $\delta_c$ be the unique point on the high-fidelity branch where $g_{n,D}(\delta_c)=1-c$; for $c=1$ it is the zero endpoint $\delta_0$. For sufficiently large $n$, (9.2), evaluated at $c/B_n$ and $2c/B_n$, and the strict monotonicity on the branch show

$$
\frac c{B_n}\le\delta_c\le\frac{2c}{B_n}.
$$

One can justify the upper endpoint without assuming it lies on the positive branch: if the zero root precedes $2c/B_n$ the claim is immediate for $c=1$, and the intermediate-value point for $c\lt1$ precedes that root; otherwise monotonicity applies up to $2c/B_n$. In both cases (9.2) supplies the requisite crossing. Substituting the bound for $\delta_c$ back into (9.2) yields

$$
\delta_c=\frac c{B_n}\left(1+O(H_{n-1}/B_n)\right). \tag{9.3}
$$

For fixed $D$,

$$
\frac{nB_n}{D^n}
=\sum_{k=0}^{n-1}\frac{n}{n-k}D^{-k-1}
\longrightarrow\frac1{D-1}. \tag{9.4}
$$

To prove the limit, split the sum at $n/2$. On the first part $n/(n-k)\le2$, so dominated geometric summation applies and each fixed $k$ tends to its limiting term. The remaining tail is at most $n$ times a geometric tail beginning at $n/2$, and tends to zero. In particular $H_{n-1}/B_n$ tends to zero. Combining (9.3)-(9.4) gives

$$
\frac{\delta_c}{n}\sim c(D-1)D^{-n}. \tag{9.5}
$$

**Corollary 9.1 (sharp exponential tolerance).** At fixed $d$, the largest common per-link infidelity below which the selected nonzero-probability output is universally guaranteed to be entangled satisfies

$$
1-F_{\mathrm{ent}}(n,d)
\sim(1-1/d)(d^2-1)d^{-2n}. \tag{9.6}
$$

Without dephasing the necessary and sufficient tolerance is exponentially small in $n$. After independent Bell dephasing it is exactly $(1-1/d)/n$. These are worst-case guarantees over different permitted source classes, not typical-noise predictions. The comparison fixes a single complete Bell record and does not assert a favorable throughput for that acceptance rule.

## 10. Interpretation, verification, and limitations

The exact region separates three pieces of information that a calibrated repeater model can conflate: complete local link states, correlations between different links, and the success record used to condition the output. Theorem 7.1 shows that even checking the probability of a specified record does not determine its output from local tomography. Theorem 7.2 strengthens this information obstruction to every predetermined acceptance set while matching the entire record distribution, and Corollary 7.3 establishes an inverse-polynomial-rate family. The latter uses potentially heterogeneous Bell-diagonal local states; the common-isotropic sharp optimization and this broader indistinguishability theorem are distinct results. Theorems 5.1 and 8.3 quantify the best possible guarantees before and after a standard dephasing intervention. The conic region also permits exact optimization when the actual positive success rate is fixed; the closed polynomial bound instead minimizes over all positive rates.

All constructions are physical density matrices, not probability tables substituted for coherent input states. The necessary direction of the conic reduction applies to every compatible input, while sufficiency explicitly restores the entire local density matrices. A statement about a low Bell overlap becomes a statement about a separable feasible output only because the constructions produce isotropic output states and Lemma 8.1 proves their separability.

The model leaves open the sharp feasible region and universal guarantee for general accepted sets, useful near-ideal counterexamples at nonvanishing acceptance rate, nonideal Bell instruments, sharp optimization for heterogeneous marginals beyond two links, constraints on source preparation or source separability, and finite-sample certification. The arbitrary-set indistinguishability construction does not solve these optimization problems or provide a near-ideal impossibility theorem for the all-record corrected protocol. The full two-link heterogeneous region is included, but it does not supply a theorem for arbitrary heterogeneous long chains. The result is also not a claim that dephasing improves every individual input: it improves the sharp guaranteed floor in the specified uncertainty class.

The accompanying computations check exact rational-polynomial identities, count Bell strings directly, compare compressed operators against their spectra, reconstruct finite physical source states, take actual partial traces, and compare independent Bell contractions with their formulas. Floating-point checks do not replace the all-parameter proofs. This manuscript has not been checked by the Lean kernel.

## References and checked source versions

1. B. Davies, G. Avis, and S. Wehner, *On the accuracy of twirled approximations in repeater chains*, arXiv:2509.16689v1 (2025). https://arxiv.org/html/2509.16689v1 . Full author text checked, including independent-input assumptions and postselected bounds. No journal publication status is inferred.
2. J.-D. Bancal, N. Sangouard, and P. Sekatski, *Noise-Resistant Device-Independent Certification of Bell State Measurements*, Physical Review Letters **121**, 250506 (2018), DOI: https://doi.org/10.1103/PhysRevLett.121.250506 . Author version arXiv:1807.04941v1 checked for technical comparison; publisher metadata checked separately. The full-input certification route does not require source independence.
3. M.-O. Renou, J. Kaniewski, and N. Brunner, *Self-Testing Entangled Measurements in Quantum Networks*, Physical Review Letters **121**, 250507 (2018), DOI: https://doi.org/10.1103/PhysRevLett.121.250507 . Author preprint arXiv:1807.04956v2 and official metadata checked; the later preprint is not asserted byte-identical to the publication.
4. P. D. Johnson and L. Viola, *Compatible quantum correlations: Extension problems for Werner and isotropic states*, Physical Review A **88**, 032323 (2013), DOI: https://doi.org/10.1103/PhysRevA.88.032323 . Author version arXiv:1305.1342v3 checked for overlapping-marginal compatibility and symmetry methods.
5. J. J. Wallman and J. Emerson, *Noise tailoring for scalable quantum computation via randomized compiling*, Physical Review A **94**, 052325 (2016), DOI: https://doi.org/10.1103/PhysRevA.94.052325 . Author version arXiv:1512.01098v3 checked for the distinction between coherent noise and tailored Pauli noise, including spatial correlations.
6. A. Winick et al., *Concepts and conditions for error suppression through randomized compiling*, arXiv:2212.07500v1 (2022). https://arxiv.org/abs/2212.07500 . The author preprint was checked for its treatment of non-Markovian errors and the conditions on randomization; no unverified journal metadata is used.
7. J. Freund, J. Miguel-Ramiro, J. Wallnoefer, and W. Duer, *Limitations of Error Model Approximations in Quantum Network Simulation*, arXiv:2607.00998v1 (2026). https://arxiv.org/html/2607.00998v1 . Full author text checked, especially Section IV.2 and Appendix B; its independent-input examples and record-dependent approximation failures are acknowledged explicitly.

8. M. Alimuddin, J. Kim, A. Acín, and L. Zambrano, *Entanglement-swapping measurements for deterministic entanglement distribution*, Quantum Science and Technology **11**, 045024 (2026), DOI: https://doi.org/10.1088/2058-9565/ae9b3e . Author version arXiv:2601.08581v2 checked, especially Section IV and Appendix XIII.0.2; journal metadata read on the official arXiv record. The publisher text was not obtained.
9. M. Plávala, *Randomized routing: ruling out classical networks without trusting source independence*, arXiv:2611.20866v1 (2026). https://arxiv.org/pdf/2611.20866v1 . Official full text checked, especially Definition 1, Propositions 1-3, and Appendix A; no journal publication is asserted.
10. I. Šupić, J.-D. Bancal, and N. Brunner, *Quantum nonlocality in networks can be demonstrated with an arbitrarily small level of independence between the sources*, Physical Review Letters **125**, 240403 (2020), DOI: https://doi.org/10.1103/PhysRevLett.125.240403 . Author version arXiv:2007.12950v1 checked for the partially correlated classical-source model; its quantum experiments use independent sources.

All mathematical claims labeled as theorems in this paper are proved above rather than imported from numerical optimization. External references establish context and prior attribution, not a substitute for the stated proofs. Finite literature screening does not certify global originality or external peer review.
