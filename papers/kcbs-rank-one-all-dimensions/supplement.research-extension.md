# Sharp disturbance costs for pentagon contextuality and quadratic classical limits for exclusivity graphs

## Abstract

Five orthogonal projections with cyclic exclusivity obey a sharp, dimension-independent relation between their KCBS score and their commutator energy on the actual input state. Writing \(S=\sum_iP_i\), \(K=\sum_i[P_i,P_{i+2}]^*[P_i,P_{i+2}]\), and \(r=(\sqrt5-1)/2\), we prove the operator inequalities \(\frac12S(S-I)^2(S-2I)\preceq rK\) and \(S-2I\preceq rK\). The coefficient \(r\) is optimal in both inequalities. A qutrit attains the first bound, while an explicit six-dimensional rank-two family approaching a commuting configuration proves sharpness of the second. For every state, the positive score excess \(v\) satisfies \(v+\frac12((2+v)^2+1)v^2\le r\operatorname{Tr}(\rho K)\). The energy equals one half of a sum of five repeat-measurement disagreement probabilities for binary Lüders instruments. An exact deficit identity controls score variance and the noncritical Fourier components of the commutator profile. Separately, for every fixed finite exclusivity graph, we prove a dimension-independent \(O(\epsilon^2+\eta)\) upper bound on every nonnegative integral weighted score, where \(\epsilon\) bounds all commutators and \(\eta\) bounds edge products. This yields one classical independent-set model approximating all vertex probabilities at the same rate. Explicit examples show that the quadratic and linear exponents cannot be improved uniformly over graphs. The arbitrary-rank maximum-crossing-product conjecture is not resolved.

## 1. Question, contribution, and relation to previous work

The KCBS pentagon is a basic setting in which quantum probabilities exceed the bound of a classical assignment to mutually exclusive events [KCBS]. An exclusivity graph records which pairs cannot both occur. In the graph formulation, nonnegative weighted classical scores are bounded by weighted independence numbers [CSW]. These bounds describe the classical endpoint. They do not by themselves quantify how much measurement incompatibility a given excess requires.

We address this quantitative question in two complementary ways. The pentagon admits an exact operator identity with a five-dimensional positive coefficient matrix. It determines the best universal coefficient relating the score excess to the sum of squared chord commutators. The identity also gives a nonlinear bound on the actual state, with a direct repeat-measurement interpretation. For a general fixed graph, a different argument shows that the first-order change of a maximum classical score cancels: commuting approximation alone gives an error of order \(\epsilon\), but projection geometry and balanced components of maximum independent sets improve the score error to order \(\epsilon^2\).

**Principal contribution.** For arbitrary-rank exclusive pentagons, the exact optimal universal constant in \(S-2I\preceq\gamma K\) is \((\sqrt5-1)/2\); the stronger quartic operator inequality has the same optimal constant, and its state-dependent consequence bounds an explicitly specified Lüders repeat-measurement cost. For every fixed finite exclusivity graph, a separate cancellation theorem gives a uniform quadratic approach of all vertex probabilities to the classical stable-set polytope under small commutators.

The algebraic techniques themselves have substantial precedents. Liang, Spekkens, and Wiseman use Fourier combinations in odd-cycle positivity arguments [LSW]. Saha, Santos, and Augusiak give sum-of-squares decompositions and self-testing statements for modified sequential noncontextuality witnesses [SSA]. Bharti and collaborators derive robust self-testing from noncontextuality inequalities [BHARTI]. Gao and collaborators define mutual eigenspace disturbance (MED), including the same state-dependent sum of squared projector commutators used here, and relate it to measurement disturbance [GAO]. Squared commutators also occur in geometric contextuality measures [GG]. Our claim concerns the sharp coupling of the ordinary exclusive-projector pentagon score to that existing energy, together with the general-graph cancellation theorem; the energy measure and its operational interpretation are not claimed as new.

Operational interpretations need equally careful separation. Compatibility loopholes for sequential tests are studied by Gühne and collaborators [GUHNE]; Navoni, Genoni, and Smirne quantify contextuality through invasive stochastic transformations [NGS]. Our repeat-measurement formula concerns binary projection-valued Lüders instruments. It is not an arbitrary-instrument characterization of contextuality. Its use assumes the projection and exclusivity model stated below.

Wu proves a crossing-product inequality for rank-one qutrit pentagons and conjectures its arbitrary-rank extension [WU, Theorem 10 and Conjecture 2]. The inherited all-dimension rank-one theorem and its local strengthening are preserved with full proofs in Appendix R, together with their approximate-exclusivity transfer. The present energy inequalities use different data and do not prove or disprove that conjecture. Wu also constructs a common sequential distribution and bounds contextual behavior by schedule-dependent distances [WU, Lemma 1 and Theorem 5]; our graph theorem instead controls vertex probabilities at a quadratic rate in the maximum commutator norm. The relevant sections and appendices of the full preprint were inspected. All new mathematical proofs below are self-contained.

### Reading guide and notation

Sections 2–5 give the exact pentagon theorem, two distinct sharpness mechanisms, and its operational and stability consequences. Section 6 treats imperfect pentagon exclusivity. Sections 7–9 establish the general graph theorem, a common classical probability approximation, and matching exponent examples. The appendices retain the earlier rank-one conclusions and give finite algebraic certificates.

An orthogonal projection satisfies \(P=P^*=P^2\). The symbol \(\preceq\) denotes the order on bounded self-adjoint operators, and \(\|\cdot\|\) is operator norm. The Hilbert space may be any complex Hilbert space; a state \(\rho\) is a positive trace-class operator of trace one. The examples are finite-dimensional and real. Pentagon subscripts are modulo five. Graphs are finite, simple, and undirected. A classical independent-set model means a probability distribution on independent sets, with its vertex inclusion probabilities; no sequential joint statistics are implicit in that term.

## 2. Exact pentagon identity and sharp upper bounds

Assume
\[
P_iP_{i+1}=0,\qquad
S=\sum_{i=0}^4P_i,\qquad C_i=[P_i,P_{i+2}],\qquad
K=\sum_{i=0}^4C_i^*C_i.
\tag{2.1}
\]
Ranks may differ and zero projections are allowed. Set
\[
r=\frac{\sqrt5-1}{2},\quad
f(s)=\frac12s(s-1)^2(s-2),\quad
h(s)=\frac12(s^2+1)(s-2)^2.
\tag{2.2}
\]
The scalar identity \(f(s)=s-2+h(s)\) will distinguish the quartic and linear bounds.

### Theorem 2.1. Universal pentagon energy law

Under (2.1),
\[
\boxed{f(S)\preceq rK,\qquad S-2I\preceq rK.}
\tag{2.3}
\]
In each inequality the constant \(r\) cannot be decreased, even when the class is restricted to finite-dimensional real projections. Sharpness of the quartic inequality already occurs for rank one in dimension three; sharpness of the linear inequality is approached by rank two in dimension six.

**Proof of the upper bounds.** Let \(A\) be the adjacency matrix of the ordinary five-cycle on the *commutator labels*, and let \(J\) be the all-ones matrix. For every real \(\gamma\), the exact identity is
\[
\gamma K-f(S)=\sum_{i,j=0}^4(M_\gamma)_{ij}C_i^*C_j,
\qquad M_\gamma=(\gamma+1)I_5+A-\tfrac12J.
\tag{2.4}
\]
Equivalently, with \(T=\sum_iC_i\),
\[
f(S)=\tfrac12T^*T-K-
\sum_i(C_i^*C_{i+1}+C_{i+1}^*C_i).
\tag{2.5}
\]
This is a polynomial identity using only idempotency and adjacent zero products. A finite coefficient derivation is provided in Appendix C, including the words that remain when zero products are relaxed. It can also be checked directly by expanding \(2f(S)=S^4-4S^3+5S^2-2S\), deleting adjacent repetitions, and deleting every word containing a cyclic neighbor pair. No commutation of nonneighboring projections is used.

The Fourier vectors on five labels diagonalize \(M_\gamma\). Its eigenvalues are
\[
\gamma+\tfrac12\quad(1),\qquad
\gamma+\tfrac{1+\sqrt5}{2}\quad(2),\qquad
\gamma-r\quad(2).
\tag{2.6}
\]
The multiplicities are in parentheses. In particular \(M_r\succeq0\), so the right side of (2.4) is positive: factor \(M_r=L^*L\) and group it as \(\sum_a(\sum_iL_{ai}C_i)^*(\sum_jL_{aj}C_j)\). This proves the quartic bound. Since \(h(S)\succeq0\), subtracting it gives the linear bound. Both arguments are valid for bounded operators in arbitrary dimension. The sharpness assertions are proved in Section 4. \(\square\)

There is a particularly short explicit sum of three squares. Put
\[
X=\sum_i\cos(2\pi i/5)C_i,\qquad
Y=\sum_i\sin(2\pi i/5)C_i.
\]
The Fourier eigenvalues give
\[
rK-f(S)=\frac1{2\sqrt5}T^*T+
\frac2{\sqrt5}(X^*X+Y^*Y).
\tag{2.7}
\]
The kernel consists precisely of label frequencies two and three. This concrete form will explain the sharp rank-two family and the stability estimate.

## 3. Every-state bound and a measurable disturbance cost

### Theorem 3.1. Nonlinear actual-state law

For every density operator, set
\[
s=\operatorname{Tr}(\rho S),\quad v=(s-2)_+,\quad
k=\operatorname{Tr}(\rho K),\quad
g(v)=v+\tfrac12((2+v)^2+1)v^2.
\]
Then
\[
\boxed{g(v)\le rk.}
\tag{3.1}
\]
The constant \(r\) is optimal. In particular,
\[
g(v)\le r\sum_i\|C_i\|^2\le5r\epsilon^2,
\qquad \epsilon=\max_i\|C_i\|.
\tag{3.2}
\]
No optimality claim is made for the last coefficient \(5r\).

**Proof.** If \(s\le2\), the left side of (3.1) is zero. Suppose \(s\ge2\). For every \(x\ge0\), the exact Taylor remainder is
\[
h(x)-h(s)-h'(s)(x-s)=(x-s)^2q_s(x),
\tag{3.3}
\]
where
\[
q_s(x)=\tfrac12x^2+(s-2)x+\tfrac12(3s^2-8s+5)
\ge m(s):=\tfrac12(3s^2-8s+5)\ge\tfrac12.
\tag{3.4}
\]
The inequalities use \(x\ge0\), \(s\ge2\), and the fact that \(m\) is increasing on this range with \(m(2)=1/2\). Apply the spectral calculus to (3.3) and average in \(\rho\); the linear term has expectation zero. Thus \(\operatorname{Tr}\rho h(S)\ge h(s)\). Taking expectations in (2.3) gives \(s-2+h(s)\le rk\), which is (3.1). The norm bounds follow from \(C_i^*C_i\preceq\|C_i\|^2I\). This proof uses scalar spectral positivity, not operator convexity. Equality and optimality are shown in Section 4.1. \(\square\)

### Proposition 3.2. Lüders repeat-measurement expression

Perform the binary projective measurements \(P,Q,P\) in sequence, with Lüders state updates and both outcomes of each measurement retained. Let \(d_\rho(P,Q)\) be the probability that the first and last outcomes differ. Then
\[
d_\rho(P,Q)=2\operatorname{Tr}\rho[P,Q]^*[P,Q].
\tag{3.5}
\]
Consequently, for an exclusive pentagon,
\[
\boxed{g(v)\le\frac r2\sum_i d_\rho(P_i,P_{i+2}).}
\tag{3.6}
\]

**Proof.** Write \(P_1=P,P_0=I-P\) and \(Q_1=Q,Q_0=I-Q\). The sequential Born rule gives
\[
d_\rho(P,Q)=\sum_{a,b=0}^1
\operatorname{Tr}\rho P_aQ_bP_{1-a}Q_bP_a.
\]
For each \(a\), the two middle outcomes give equal operators because \(P_aP_{1-a}=0\). In the block decomposition defined by \(P\),
\[
[P,Q]^*[P,Q]=PQ(I-P)QP+(I-P)QPQ(I-P).
\]
Summing proves (3.5), and then (3.1) proves (3.6). \(\square\)

All five disagreement probabilities use the same input state as the KCBS score. For example, a certified positive score excess \(v\), within the stated projection and exclusivity model, forces the total repeat-disagreement probability to be at least \(2g(v)/r\). This requires no optimization over input states. Exact exclusivity and the Lüders implementation are assumptions; (3.6) is not a device-independent test or a claim for arbitrary instruments. The general operator-norm hypotheses used later cannot in general be certified from one input state.

For the binary spectral resolutions \(\{P,I-P\}\) and \(\{Q,I-Q\}\), Gao et al.'s state-dependent formula [GAO, Eqs. (9)–(10)] is
\[
\operatorname{MED}_\rho^2=\tfrac12\sum_{a,b}
\operatorname{Tr}\rho[P_a,Q_b]^*[P_a,Q_b]
=2\operatorname{Tr}\rho[P,Q]^*[P,Q]=d_\rho(P,Q).
\tag{3.7}
\]
Their Appendix D also gives a repeat-measurement implementation for a maximally mixed input. Proposition 3.2 supplies the elementary binary, arbitrary-input identity used here. The contribution of (3.6) is the sharp contextuality cost of this previously studied disturbance, not the introduction of a new incompatibility measure or of the repeat-measurement protocol.

## 4. Two sharpness mechanisms

### 4.1. Finite-violation saturation in a qutrit

Put \(u=\sqrt r\) and choose the unit vectors
\[
v_0=(1,0,0)^T,\quad v_1=(0,0,1)^T,\quad
v_2=(r,u,0)^T,\quad v_3=(r,-ru,r)^T,\quad v_4=(0,u,r)^T.
\tag{4.1}
\]
The relation \(r^2+r=1\) shows that consecutive vectors are orthogonal and every chord inner product is \(r\). With \(P_i=v_iv_i^*\), define
\[
\psi=\frac{\sum_i v_i}{\sqrt{5\sqrt5}}.
\]
The Gram row sums are \(1+2r=\sqrt5\). Therefore \(\|\psi\|=1\), \(S\psi=\sqrt5\psi\), and \(\langle v_i,\psi\rangle=5^{-1/4}\). In particular,
\[
C_i\psi=r5^{-1/4}(v_i-v_{i+2}),\qquad
k=\sum_i\|C_i\psi\|^2=2\sqrt5\,r^4.
\tag{4.2}
\]
Since \(\sqrt5-2=r^3\) and \(\sqrt5-1=2r\),
\[
f(\sqrt5)=2\sqrt5\,r^5=rk.
\tag{4.3}
\]
Thus the quartic and nonlinear state inequalities are attained and their coefficient is optimal. The same example also attains the inherited rank-one crossing-product bound. It does not alone prove optimality of the linear energy coefficient, because the positive correction \(h(\sqrt5)\) is nonzero.

### 4.2. Optimal linear coefficient near a commuting rank-two configuration

Let \(e_0,\ldots,e_5\) be the standard basis in \(\mathbb R^6\). For \(x\ge0\), define the two-column matrices
\[
\begin{aligned}
F_0&=[e_0,e_1],& F_1&=[e_2,e_3],\\
F_2&=[e_0+x^2e_4,\;x^2e_1+e_5],\\
F_3&=[-x^3e_0-e_1+x^2e_2+xe_4+x^2e_5,\;-x^2e_1+e_3+x^4e_5],\\
F_4&=[-e_2+xe_4,\;-e_2-x^4e_3+e_5],
\end{aligned}
\tag{4.4}
\]
and
\[
P_i(x)=F_i(F_i^TF_i)^{-1}F_i^T.
\tag{4.5}
\]
All columns remain independent, including at zero. In \(F_3\), only the second column has an \(e_3\) component, while the first has a nonzero \(e_1\) component; in \(F_4\), only the second has an \(e_5\) component. The other cases are immediate. Direct dot products give \(F_i^TF_{i+1}=0\), so every neighboring projection product is exactly zero. Each Gram determinant is one at zero, and all projections are analytic near zero. At zero they commute and \(S(0)=2I\) on \(\operatorname{span}(e_0,e_1,e_2,e_3,e_5)\), while \(S(0)e_4=0\).

For a fixed real \(c\), use the unnormalized vector
\[
\psi_x=xe_0-cx^2e_2+e_3+cx^3e_4-cx^2e_5,
\quad \|\psi_x\|^2=1+x^2+2c^2x^4+c^2x^6.
\tag{4.6}
\]
The two-by-two Gram inverse formula in (4.5) gives

| \(i\) | \(\langle\psi_x,P_i\psi_x\rangle\), through degree six |
|---|---|
| 0 | \(x^2\), exactly |
| 1 | \(1+c^2x^4\), exactly |
| 2 | \(x^2+c^2x^4+(2c-1)x^6+O(x^8)\) |
| 3 | \(1+x^6+O(x^8)\) |
| 4 | \(2c^2x^4+2cx^6+O(x^8)\) |

For a direct way to reproduce the nonconstant entries, rescale the second column of \(F_2\) by \(x^{-2}\), the first of \(F_3\) by \(x^{-2}\), and the first of \(F_4\) by \(x^{-1}\), for \(x>0\). These operations leave the projections unchanged. The respective Gram matrices and inner-product columns are
\[
\begin{aligned}
G_2&=\operatorname{diag}(1+x^4,1+x^{-4}),&h_2&=(x+cx^5,-c)^T,\\
G_3&=\begin{pmatrix}x^2+2+x^{-2}+x^{-4}&1+x^4\\1+x^4&1+x^4+x^8\end{pmatrix},
&h_3&=(-(1+c)x^2,1-cx^6)^T,\\
G_4&=\begin{pmatrix}1+x^{-2}&x^{-1}\\x^{-1}&2+x^8\end{pmatrix},
&h_4&=(cx(1+x^2),-x^4)^T.
\end{aligned}
\tag{4.7}
\]
Each table entry is \(h_i^TG_i^{-1}h_i\). Analyticity and the remainder estimates follow from the unscaled polynomial frames (4.4), so the inverse powers in this computational convenience introduce no singular-limit assumption. The absence of odd powers also follows directly from \(P_i(-x)=UP_i(x)U\) and \(\psi_{-x}=U\psi_x\), where \(U=\operatorname{diag}(-1,1,1,1,-1,1)\); every scalar expectation in the table is therefore an even analytic function.

Subtracting twice (4.6) from the sum of the table gives
\[
N_x:=\langle\psi_x,(S-2I)\psi_x\rangle
=2c(2-c)x^6+O(x^8).
\tag{4.8}
\]
Applying the same two-by-two inverse formula twice gives
\[
x^{-3}(C_i\psi_x)_{i=0}^4
\longrightarrow(-1,1,-c,0,c)^T\otimes e_4.
\tag{4.9}
\]
It follows that
\[
D_x:=\langle\psi_x,K\psi_x\rangle
=2(1+c^2)x^6+o(x^6).
\tag{4.10}
\]
All lower-order commutator coefficients vanish; the five leading coefficients in (4.9), not a numerical eigenvalue calculation, are the required check.

There is also an interpretation directly through (2.4). To cubic order,
\[
\begin{aligned}
P_0\psi_x&=xe_0,&P_1\psi_x&=e_3-cx^2e_2,\\
P_2\psi_x&=xe_0-cx^2e_5+x^3e_4+O(x^4),\\
P_3\psi_x&=e_3-x^3e_4+O(x^4),\\
P_4\psi_x&=-cx^2(e_2+e_5)+2cx^3e_4+O(x^4).
\end{aligned}
\tag{4.11}
\]
Consequently \((S-2I)\psi_x=O(x^4)\) and \(\langle\psi_x,h(S)\psi_x\rangle=O(x^8)\), since \(\|S\|\le5\). For \(c=r\), the vector \(a=(-1,1,-r,0,r)^T\) has sum zero and satisfies \(Aa=-(1+r)a\), hence \(M_ra=0\). Equation (4.9), with its analytic \(O(x^4)\) remainder before division, then makes the positive form in (2.4) of order \(x^8\). This explains why the linear inequality is approached even though the quartic correction is usually positive.

Taking \(c=r\) in (4.8)–(4.10), and using \(r^2+r=1\), gives
\[
\lim_{x\downarrow0}\frac{N_x}{D_x}
=\frac{r(2-r)}{1+r^2}=r.
\tag{4.12}
\]
The denominator is positive for all sufficiently small positive \(x\). Thus every \(\gamma\lt r\) fails on some member of this family. Normalizing \(\psi_x\) leaves the quotient unchanged. This completes the proof of sharpness in Theorem 2.1.

### 4.3. An exact finite obstruction to the coefficient one half

For an illustration without a limiting parameter, let
\[
A_0=\operatorname{diag}(18/5,1/5),\quad
D_0=\begin{pmatrix}3/5&2/5\\9/5&8/5\end{pmatrix}.
\]
Use the block-column frames
\[
F_0=\begin{pmatrix}I\\0\\0\end{pmatrix},\quad
F_1=\begin{pmatrix}0\\I\\0\end{pmatrix},\quad
F_2=\begin{pmatrix}I\\0\\A_0\end{pmatrix},\quad
F_3=\begin{pmatrix}-A_0^TD_0\\I\\D_0\end{pmatrix},\quad
F_4=\begin{pmatrix}0\\-D_0^T\\I\end{pmatrix}.
\tag{4.13}
\]
They have full column rank and exact neighboring orthogonality. Define the projections by (4.5) and set \(w=(-3,22,5,-19,-7,2)^T\). Rational matrix multiplication yields
\[
w^T(\tfrac12K-S+2I)w
=-\frac{2299802334597654887595251063}
{2546998207188607780283943384}\lt 0.
\tag{4.14}
\]
The reproducibility material includes all rational entries and an exact checker. This example only refutes the proposed energy coefficient \(1/2\); it is not a counterexample to the different crossing-product conjecture.

## 5. Exact deficit and the extent of rigidity

Suppose \(s=\operatorname{Tr}\rho S\ge2\), and put \(\Delta=rk-f(s)\). Combining (2.4) with the exact remainder (3.3) gives
\[
\Delta=\operatorname{Tr}\rho(S-sI)^2q_s(S)
+\sum_{i,j}(M_r)_{ij}\operatorname{Tr}\rho C_i^*C_j.
\tag{5.1}
\]
Both terms are nonnegative. Therefore
\[
\operatorname{Var}_\rho(S)\le\frac{\Delta}{m(s)}.
\tag{5.2}
\]
Let \(W=(C_i\rho^{1/2})_{i=0}^4\) in the direct sum of five Hilbert–Schmidt spaces. The projection onto the kernel of \(M_r\) has entries
\[
(\Pi_{\mathrm{crit}})_{ij}=\frac25\cos\frac{4\pi(i-j)}5.
\]
The smallest nonzero eigenvalue in (2.6) is \(\sqrt5/2\). Thus
\[
\|(I-\Pi_{\mathrm{crit}})W\|_{\mathrm{HS}}^2
\le\frac{2\Delta}{\sqrt5}.
\tag{5.3}
\]
At zero deficit, the state is supported in the \(s\)-eigenspace of \(S\) and the commutator profile has only the two critical Fourier frequencies. Near zero deficit, (5.2)–(5.3) give quantitative versions of these statements. They do not imply that the individual projections are close, under an extraction map, to one unique qutrit realization. Such measurement self-testing would require a separate theorem.

## 6. Imperfect pentagon exclusivity

Assume only that the five operators are orthogonal projections, and let
\[
\eta=\max_i\|P_iP_{i+1}\|.
\]
Keep the definitions of \(S,C_i,K,f,g\). Then
\[
f(S)\preceq rK+180\eta I,
\qquad g((\operatorname{Tr}\rho S-2)_+)
\le r\operatorname{Tr}\rho K+180\eta.
\tag{6.1}
\]

**Proof.** Expand the residual
\[
R_E=f(S)-\tfrac12T^*T+K+
\sum_i(C_i^*C_{i+1}+C_{i+1}^*C_i)
\tag{6.2}
\]
using idempotency alone. There are 60 reduced words of length three with total absolute coefficient 30, and 270 of length four with total absolute coefficient 150. Each has at least one neighboring consecutive factor. Appendix C gives the coefficient accounting and a finite exact certificate. Every such word has norm at most \(\eta\), since all other factors are contractions. Hence \(\|R_E\|\le180\eta\). The positive coefficient matrix \(M_r\) does not depend on exclusivity, so (6.2) and (2.6) imply the first inequality. The state argument of Section 3 gives the second when \(s\ge2\); when \(s\le2\) it is immediate. \(\square\)

The coefficient 180 is explicit and is not claimed sharp. A linear allowance in \(\eta\) cannot in general be replaced by \(o(\eta)\) while retaining a quadratic commutator budget, as the example in Section 9 shows. With imperfect exclusivity, \(\operatorname{Tr}\rho S-2\) is a spectral excess above the exact classical threshold; without a suitable experimental model it is not automatically an operational violation of the exact-exclusive noncontextuality inequality.

## 7. A quadratic bound for every fixed exclusivity graph

Let \(G\) be a graph on \(n\ge2\) vertices, with nonnegative integral weights \(w_i\), not all zero. Define
\[
W=\sum_iw_i,\qquad b=\alpha(G,w)=\max_{A\text{ independent}}\sum_{i\in A}w_i,
\qquad S_w=\sum_iw_iP_i.
\tag{7.1}
\]
Let \(m\) be the number of independent sets of weight \(b\), including their possible zero-weight vertices. For arbitrary orthogonal projections put
\[
\epsilon=\max_{i,j}\|[P_i,P_j]\|,\qquad
\eta=\max_{ij\in E(G)}\|P_iP_j\|,\qquad
c_n=3^{n-1}-1,\quad\delta=c_n\epsilon.
\tag{7.2}
\]
Use \(\eta=0\) for an edgeless graph. The constants depend on the fixed graph and weights, not on dimension or ranks. Graphs with one vertex give a multiple of a single projection and have zero excess; the empty graph on no vertices has only the empty probability vector. These trivial cases supplement the stated \(n\ge2\) theorem.

### Theorem 7.1. Weighted quadratic classical limit

If \(\delta\le1/(4W)\) and \(\eta\le1/2\), then
\[
\boxed{S_w\preceq
\left[b+m(n-1)W\eta+
\bigl(m(n-1)W+2W^2\bigr)\delta^2\right]I.}
\tag{7.3}
\]
In particular, exact edge exclusivity gives a uniform quadratic score excess in the maximum commutator norm.

The proof has two parts. A standard pinching and spectral-rounding construction gives nearby commuting projections at linear distance. The improvement to a quadratic *score* error comes from the relation between maximum independent sets; a norm-distance estimate on its own would not give (7.3).

### Lemma 7.2. Simultaneous commuting approximation

If \(c_n\epsilon\le1/4\), there are commuting orthogonal projections \(R_1,\ldots,R_n\) with
\[
\|P_i-R_i\|\le(3^{i-1}-1)\epsilon\le\delta.
\tag{7.4}
\]

**Proof.** For a projection \(R\), let
\[
\mathcal E_R(X)=RXR+(I-R)X(I-R).
\]
For self-adjoint \(X\), the off-diagonal block matrix gives
\[
\|X-\mathcal E_R(X)\|=\|[X,R]\|\le\|X\|.
\tag{7.5}
\]
In particular \(\|[P,D]\|\le\|D\|\) for every projection \(P\) and self-adjoint \(D\); the constant here is one.

Set \(R_1=P_1\). Given commuting \(R_1,\ldots,R_k\), pinch
\[
A=\mathcal E_{R_1}\cdots\mathcal E_{R_k}(P_{k+1}).
\]
The pinching maps commute, are norm contractions, and commute with taking a commutator with any other \(R_j\). Telescoping and (7.5) give
\[
\begin{aligned}
a:=\|A-P_{k+1}\|
&\le\sum_{j=1}^k\|[P_{k+1},R_j]\|\\
&\le k\epsilon+\sum_{j=1}^k\|P_j-R_j\|
\le\tfrac12(3^k-1)\epsilon.
\end{aligned}
\tag{7.6}
\]
The last equality in the coefficient sum is
\(k+\sum_{j=1}^k(3^{j-1}-1)=(3^k-1)/2\).
The positive contraction \(A\) has spectrum in \([0,a]\cup[1-a,1]\): a real point at distance greater than \(a\) from \(\{0,1\}\) is outside its spectrum by the resolvent identity and Neumann series for the projection \(P_{k+1}\). Since \(a\le1/8\), the spectral projection
\[
R_{k+1}=\mathbf1_{[1/2,\infty)}(A)
\]
is well defined, commutes with all earlier \(R_j\), and is within \(a\) of \(A\). Hence it is within \(2a\) of \(P_{k+1}\), proving the induction. The construction also includes \(\epsilon=0\). \(\square\)

Almost commuting projections and their approximation have a substantial literature; for two projections, Loring gives a more precise optimal-displacement analysis [LORING]. We use the elementary finite-family construction above with nonoptimal constants. The new ingredient needed for (7.3) is the following score cancellation.

### Proof of Theorem 7.1

If \(W=1\), the weighted sum is a single projection, \(b=1\), and the assertion is immediate. Assume \(W\ge2\), and choose \(R_i\) by Lemma 7.2. For an edge, the commuting product \(R_iR_j\) is a projection and
\[
\|R_iR_j\|\le\eta+2\delta
\le\tfrac12+\tfrac1{2W}\le\tfrac34.
\tag{7.7}
\]
A projection of norm less than one is zero. Thus the rounded projections retain every graph edge exactly.

For every vertex subset \(A\), define the joint projection
\[
E_A=\prod_{i\in A}R_i\prod_{i\notin A}(I-R_i).
\tag{7.8}
\]
These projections are mutually orthogonal and sum to \(I\). Nonindependent sets give zero projections by (7.7). Consequently
\[
S_0:=\sum_iw_iR_i=\sum_Aw(A)E_A\preceq bI,
\quad \|S_w-S_0\|\le W\delta.
\tag{7.9}
\]
Let \(Q\) be the sum of the sectors with \(w(A)=b\). Integral weights give
\[
(I-Q)S_0(I-Q)\preceq(b-1)(I-Q).
\tag{7.10}
\]
It is not necessary that any particular maximum independent set have a nonzero joint sector.

We next bound the \(Q\)-block to second order. For two maximum-weight independent sets \(A,B\), write
\[
D_i=P_i-R_i,\qquad X_i=E_AP_iE_B.
\]
When \(A\ne B\) and \(i\) belongs to neither set, use \(P_i^2=P_i\) and
\(\|P_iE_A\|,\|P_iE_B\|\le\delta\) to obtain \(\|X_i\|\le\delta^2\). When \(i\) belongs to both, use \(E_AE_B=0\) to write \(X_i=-E_A(I-P_i)E_B\), and then apply the same argument to \(I-P_i\). Thus same-membership blocks have norm at most \(\delta^2\). For \(A=B\), the corresponding estimate on the deviation from \(w(A)E_A\) is \(W\delta^2\).

Consider the bipartite graph induced on \(A\mathbin\triangle B\), with sides \(A\setminus B\) and \(B\setminus A\). Every connected component has equal total weight on its two sides. Indeed, exchanging the two sides of one component in \(A\) preserves independence: an edge to another differing vertex would put it in that component, and a common vertex cannot be adjacent to either side. Maximality of \(A\) gives one weight inequality, and maximality of \(B\) gives the reverse inequality. This includes isolated vertices, which must have zero weight in such a component.

For an edge \(ij\) in this bipartite graph, with \(i\in A\setminus B\) and \(j\in B\setminus A\), expand \(P_iP_j=(R_i+D_i)(R_j+D_j)\) between \(E_A,E_B\). The membership bits give the exact relation
\[
E_AP_iP_jE_B=X_i+X_j+E_AD_iD_jE_B.
\tag{7.11}
\]
Hence
\[
\|X_i+X_j\|\le\eta+\delta^2.
\tag{7.12}
\]
Choose a rooted spanning tree in each component. Along a path of length \(\ell\), each block equals the root block with alternating sign plus an error of norm at most \(\ell(\eta+\delta^2)\). The weighted root terms cancel because the two sides have equal weight. Paths have length at most \(n-1\). Combining the differing-membership and same-membership estimates yields, for every pair of maximum sets,
\[
\|E_A(S_w-bI)E_B\|\le(n-1)W(\eta+\delta^2).
\tag{7.13}
\]
This also includes \(A=B\), since \(n\ge2\). A matrix of at most \(m\) operator blocks in each direction, each of norm at most \(a\), has norm at most \(ma\); apply Cauchy–Schwarz to the vector of norms of its components. Therefore
\[
Q(S_w-bI)Q\preceq BQ,\qquad
B=m(n-1)W(\eta+\delta^2).
\tag{7.14}
\]

On the complementary sector, (7.9)–(7.10) imply
\[
(I-Q)(S_w-bI)(I-Q)\preceq-\tfrac34(I-Q).
\tag{7.15}
\]
The off-diagonal block has norm at most \(W\delta\). For a unit vector \(z=x+y\) with \(x=Qz\), \(y=(I-Q)z\), its quadratic form is thus bounded by
\[
B\|x\|^2+2W\delta\|x\|\|y\|-\tfrac34\|y\|^2
\le(B+2W^2\delta^2)\|x\|^2
\le B+2W^2\delta^2.
\tag{7.16}
\]
Here \(2ab\le2a^2+b^2/2\) leaves a nonpositive remainder in \(\|y\|^2\). The estimates remain valid if \(Q=0\) or \(Q=I\). Substituting (7.14) proves (7.3). \(\square\)

The weighted balance in (7.11)–(7.14) is the essential cancellation: the leading couplings between maximum classical sectors have opposite signs on the two sides of every component, and their total coefficients match. The proof applies without a rank bound or a finite-dimensional Hilbert-space assumption.

## 8. Global bounds and one classical probability model

For \(W\ge2\), put
\[
B=m(n-1)W,\quad A=B+2W^2,\quad
C_\epsilon=\max(A,16W^3)c_n^2,\quad
C_\eta=\max(B,2W).
\tag{8.1}
\]
Then, without smallness assumptions,
\[
S_w\preceq[b+C_\epsilon\epsilon^2+C_\eta\eta]I.
\tag{8.2}
\]
In the local regime this is Theorem 7.1. If \(c_n\epsilon>1/(4W)\), the first error term already exceeds \(W\), while \(\|S_w\|\le W\). If \(\eta>1/2\), the second error term does the same. These alternatives cover the complement of the local regime. For \(W=1\), take both constants zero because the score is a single projection. The constants in (8.1) are deliberately simple and nonoptimal; the pentagon law (3.2) is much more informative for that graph.

Let \(\operatorname{STAB}(G)\) be the convex hull of incidence vectors of independent sets. It is a full-dimensional rational polytope, since it contains zero and all coordinate unit vectors. It is closed under coordinatewise decrease: from a random independent set, independently discard included vertices with suitable probabilities to reduce their individual marginals. Apart from the coordinate lower bounds, its facets can therefore be written
\[
w^a\cdot p\le b_a
\tag{8.3}
\]
with nonnegative integral \(w^a\ne0\), and \(b_a=\alpha(G,w^a)\ge1\). To justify the sign assertion, if a supporting normal had a negative coordinate, every maximizer would have that coordinate zero, since decreasing it would otherwise improve the objective. A facet with such a normal must consequently be the corresponding coordinate lower facet. Rationality then allows positive scaling of every other facet normal to integral coordinates.

### Corollary 8.1. A common classical approximation

For each upper facet choose the constants (8.1), with zero constants when its weight sum is one, and put
\[
z=\max_a\frac{C_\epsilon(a)\epsilon^2+C_\eta(a)\eta}{b_a}.
\tag{8.4}
\]
For every state, let \(p_i=\operatorname{Tr}\rho P_i\). Then
\[
q=\frac p{1+z}\in\operatorname{STAB}(G),\qquad
0\le p_i-q_i\le z,
\quad \|p-q\|_\infty\le z.
\tag{8.5}
\]
Indeed (8.2) implies \(w^a\cdot p\le b_a(1+z)\) for every facet, and \(p\ge0\). Thus \(q\) satisfies the complete facet description. The error estimate uses \(p_i\le1\) and \(z/(1+z)\le z\). Membership in the convex hull supplies one probability distribution on independent sets representing all entries of \(q\).

For each fixed graph, (8.4) is \(O_G(\epsilon^2+\eta)\). Under exact exclusivity, the distance of the vertex probability vector from a classical independent-set model is therefore quadratic in the maximum commutator norm, uniformly over all states, ranks, and dimensions. This is a statement about the vertex probabilities; no claim is made that the same distribution reproduces arbitrary sequential correlations. The number of facets and the constants may be large, so the result is a structural rate theorem rather than an efficient general facet-enumeration algorithm.

## 9. Why the error exponents cannot generally improve

### 9.1. Quadratic commutator scaling

For a pentagon in \(\mathbb R^3\), let \(a>0\) and set
\[
v_0=e_1,\quad v_1=e_2,\quad
v_2=\frac{e_1+ae_3}{\sqrt{1+a^2}},\quad
v_4=\frac{e_2+ae_3}{\sqrt{1+a^2}},\quad
v_3=\frac{-ae_1-ae_2+e_3}{\sqrt{1+2a^2}}.
\tag{9.1}
\]
All successive inner products vanish. For \(P_i=v_iv_i^*\) and \(\psi=(e_1+e_2)/\sqrt2\), direct scalar products yield
\[
\langle\psi,S\psi\rangle-2
=-1+\frac1{1+a^2}+\frac{2a^2}{1+2a^2}
=\frac{a^2}{(1+a^2)(1+2a^2)}.
\tag{9.2}
\]
At \(a=0\) every pair of projections commutes. Each projection differs from its limit by \(O(a)\), so \(\epsilon=O(a)\). Conversely the rank-one commutator formula gives
\[
\|[P_0,P_2]\|=\frac a{1+a^2}.
\tag{9.3}
\]
Thus \(\epsilon\) is bounded above and below by positive multiples of \(a\) for small \(a\). No estimate replacing \(O_G(\epsilon^2)\) by \(o(\epsilon^2)\) can hold throughout the class of exclusivity graphs. For the probability distance, any \(q\in\operatorname{STAB}(C_5)\) has \(\sum_iq_i\le2\); therefore \(\|p-q\|_\infty\ge(\sum_i p_i-2)/5\), which is also of order \(\epsilon^2\). This establishes exponent optimality for both score and probability approximation. It is not a claim that every graph has a violating family.

### 9.2. Linear exclusivity error

The inherited rank-one example from Appendix R takes
\[
v_0=v_2=e_1,\quad v_1=v_3=u_\eta
=\eta e_1+\sqrt{1-\eta^2}\,e_2,\quad v_4=e_3,
\qquad 0\lt \eta\lt 1.
\tag{9.4}
\]
Neighboring product norms are at most \(\eta\), and all commutator norms are \(O(\eta)\). The sum of projections is
\(2P_{e_1}+2P_{u_\eta}+P_{e_3}\), with largest eigenvalue \(2+2\eta\). Thus the excess is linear in \(\eta\), while a quadratic commutator term is \(O(\eta^2)\). A uniform \(o(\eta)\) replacement in the joint bound is impossible. The same sum argument as above gives a linear lower bound on the distance of the top-state vertex probabilities from \(\operatorname{STAB}(C_5)\). This example is retained from the earlier approximate-exclusivity analysis; its use here shows the necessity of the exponent in the more general theorem.

## 10. Interpretation and open questions

The two sharp pentagon statements concern different regimes. At a finite contextuality excess, a rank-one qutrit saturates the nonlinear energy law. At the commuting limit, a rank-two family attains the optimal linear coefficient asymptotically. Their common coefficient follows from the same critical Fourier sector of the exact commutator identity. The general graph proof identifies a separate mechanism: weighted maximum independent sets force cancellation of the leading score perturbation, even though the projections themselves generally move at linear order.

Several natural stronger assertions remain outside these results. We do not determine the complete attainable boundary of the pair \((v,k)\), prove the optimal norm-budget constant in (3.2), or classify all equality cases. The stability bound controls the score and commutator profile but does not establish measurement self-testing. General POVMs, arbitrary instruments, and graphs with a varying number of vertices require additional analysis. The explicit error constants for imperfect exclusivity and for general graphs are not optimized. Finally, the arbitrary-rank maximum-crossing-product conjecture remains open; its all-dimension rank-one sector and local selection theorem are preserved in Appendix R.

## 11. Reproducibility

The mathematical arguments are analytic. The accompanying exact programs provide reproducible algebraic checks, not numerical evidence in place of a proof:

- `code/check_pentagon_identity.py` expands the noncommutative residual using rational coefficients, certifies the exact identity, and records all approximate-exclusivity error words in `results/pentagon_word_certificate.json`.
- `research/theory/verify_quartic_identity.py` independently reduces the exact polynomial identity using the projection and exclusivity relations.
- `research/attack/certify_sharp_family.py` checks the rank-two polynomial frames, neighboring orthogonality, Taylor coefficients, and the critical Fourier vector using exact symbolic arithmetic.
- `research/theory/verify_sharp_family_independently.py` independently recomputes the sharp-family coefficients with frames nonsingular at zero.
- `research/attack/certify_half_counterexample.py` verifies (4.14) with rational matrix arithmetic.

The two word checkers require Python's standard library; the matrix and Taylor checkers also require SymPy. They are run with `python3` on the listed path from the accompanying source package. No random search is needed to reproduce any asserted result. The formulas (4.4)–(4.12) and Appendix C suffice to reproduce the two main algebraic checks by hand. The certificates are not a proof-assistant kernel validation.

## References

**[KCBS]** A. A. Klyachko, M. A. Can, S. Binicioğlu, and A. S. Shumovsky, “Simple Test for Hidden Variables in Spin-1 Systems,” *Physical Review Letters* **101**, 020403 (2008). [DOI: 10.1103/PhysRevLett.101.020403](https://doi.org/10.1103/PhysRevLett.101.020403). [Author manuscript](https://arxiv.org/abs/0706.0126).

**[CSW]** A. Cabello, S. Severini, and A. Winter, “Graph-Theoretic Approach to Quantum Correlations,” *Physical Review Letters* **112**, 040401 (2014). [DOI: 10.1103/PhysRevLett.112.040401](https://doi.org/10.1103/PhysRevLett.112.040401). [Author manuscript](https://arxiv.org/pdf/1401.7081).

**[GAO]** N. Gao, D. Li, A. Mishra, J. Yan, K. Simonov, and G. Chiribella, “Measuring Incompatibility and Clustering Quantum Observables with a Quantum Switch,” *Physical Review Letters* **130**, 170201 (2023). [DOI: 10.1103/PhysRevLett.130.170201](https://doi.org/10.1103/PhysRevLett.130.170201). [Author manuscript, Eqs. (5), (9)–(10) and Appendix D](https://arxiv.org/pdf/2208.06210).

**[BHARTI]** K. Bharti, M. Ray, A. Varvitsiotis, N. A. Warsi, A. Cabello, and L.-C. Kwek, “Robust Self-Testing of Quantum Systems via Noncontextuality Inequalities,” *Physical Review Letters* **122**, 250403 (2019). [DOI: 10.1103/PhysRevLett.122.250403](https://doi.org/10.1103/PhysRevLett.122.250403). [Author manuscript](https://arxiv.org/pdf/1812.07265).

**[SSA]** D. Saha, R. Santos, and R. Augusiak, “Sum-of-squares decompositions for a family of noncontextuality inequalities and self-testing of quantum devices,” *Quantum* **4**, 302 (2020). [DOI: 10.22331/q-2020-08-03-302](https://doi.org/10.22331/q-2020-08-03-302). [Corrected author version, v3](https://arxiv.org/pdf/2002.12216).

**[LSW]** Y.-C. Liang, R. W. Spekkens, and H. M. Wiseman, “Specker's parable of the overprotective seer: A road to contextuality, nonlocality and complementarity,” *Physics Reports* **506**, 1–39 (2011). [DOI: 10.1016/j.physrep.2011.05.001](https://doi.org/10.1016/j.physrep.2011.05.001). [Author version with erratum; Appendix C](https://arxiv.org/pdf/1010.1273).

**[GG]** A. C. Günhan and Z. Gedik, “Information-theoretic and operational measures of quantum contextuality,” *Journal of Physics A: Mathematical and Theoretical* **59**, 195302 (2026). [DOI: 10.1088/1751-8121/ae67c0](https://doi.org/10.1088/1751-8121/ae67c0). [Institutional full text](https://research.sabanciuniv.edu/id/eprint/54127/1/Information-theoretic.pdf).

**[GUHNE]** O. Gühne, M. Kleinmann, A. Cabello, J.-Å. Larsson, G. Kirchmair, F. Zähringer, R. Gerritsma, and C. F. Roos, “Compatibility and noncontextuality for sequential measurements,” *Physical Review A* **81**, 022121 (2010). [DOI: 10.1103/PhysRevA.81.022121](https://doi.org/10.1103/PhysRevA.81.022121). [Author manuscript](https://arxiv.org/pdf/0912.4846).

**[NGS]** A. Navoni, M. G. Genoni, and A. Smirne, “Quantum contextuality from measurement invasiveness,” *Physical Review A* **113**, 042204 (2026). [DOI: 10.1103/hn92-4lcq](https://doi.org/10.1103/hn92-4lcq).

**[LORING]** T. A. Loring, “Principal angles and approximation for quaternionic projections,” *Annals of Functional Analysis* **5**(2), 176–187 (2014). [DOI: 10.15352/afa/1396833512](https://doi.org/10.15352/afa/1396833512). [Full text](https://www.maths.tcd.ie/EMIS/journals/AFA/v5n2/AFA-tex_v5_n2_a14.pdf).

**[WU]** S. Wu, “Measurement-order dependence bounds uncertainty, contextuality, steering, and Bell nonlocality,” arXiv:2611.24604v1 (18 November 2026). [Full text](https://arxiv.org/html/2611.24604v1). The relevant comparisons are Lemma 1, Theorem 5, Theorem 10, Proposition 3, Conjecture 2, and Appendices E–F. This is a preprint, not a refereed journal benchmark.

# Appendix R. Preserved rank-one results and their robust extension

The results in this appendix are inherited from earlier versions of the
rank-one study and are reproduced with complete proofs. They are distinct from
the new arbitrary-rank commutator-energy theorems in the main text. In particular,
the arbitrary-rank maximum-crossing-product conjecture is not asserted here.

The KCBS noncontextual probability bound is two for five cyclically exclusive
projectors (Klyachko, Can, Binicioğlu, and Shumovsky, 2008). Wu (2026, Theorem 10
and Conjecture 2) proved the crossing-product estimate for rank-one qutrit
projectors and proposed extensions in dimension and rank. The inherited theorem
below removes the dimension restriction for rank-one projectors and proves a
stronger local selection rule. The complex five-cycle proof includes singular
Gram matrices, zero overlaps and unit overlaps. The perturbation results at the
end preserve their separate scope for imperfect exclusivity.

Throughout this appendix, the norm is the operator norm, the star denotes the
conjugate transpose, and positive semidefiniteness is denoted by a nonnegative
matrix-order sign. Inner products are conjugate-linear in the first argument.
Pentagon indices are interpreted modulo five.

## R.1. Inherited rank-one crossing-product theorem


For orthogonal projectors \(P,Q\), define
\[
\mathcal T(P,Q):=\|[P,Q]\|.
\tag{R.2.1}
\]
This is the quantity in the source conjecture. Its known measurement-order interpretation from Wu (2026, Theorem 1) motivates the terminology; the proof here uses the operator-norm definition (R.2.1) directly. The rank-one proof below uses no optimization over Lüders records.

### Lemma R.1. Rank-one commutator score

If \(P=vv^*\) and \(Q=ww^*\) for unit vectors \(v,w\), and
\(z=|\langle v,w\rangle|^2\), then
\[
\mathcal T(P,Q)=\sqrt{z(1-z)}.
\tag{R.2.2}
\]

**Proof.**
Choose the phase of \(w\) so that \(\langle v,w\rangle=c\geq0\). This does not change \(Q\). If \(0\lt c\lt 1\), write
\(w=cv+\sqrt{1-c^2}\,e\), with \(e\) a unit vector orthogonal to \(v\). On their two-dimensional span the commutator is
\[
[P,Q]=
\begin{pmatrix}
0&c\sqrt{1-c^2}\\
-c\sqrt{1-c^2}&0
\end{pmatrix},
\]
and it vanishes on the orthogonal complement. Its norm is
\(c\sqrt{1-c^2}\). The cases \(c=0\) and \(c=1\) give zero directly. Since \(z=c^2\), formula (R.2.2) follows. \(\square\)

### Theorem R.2. Rank-one pentagon bound in every finite dimension

Let \(v_0,\ldots,v_4\in\mathbb C^d\) be unit vectors satisfying
\(\langle v_i,v_{i+1}\rangle=0\), and let \(P_i=v_iv_i^*\). Then
\[
\boxed{
\lambda_{\max}\!\left(\sum_{i=0}^{4}P_i\right)-2
\leq
\max_i\mathcal T(P_i,P_{i+2})\,
             \mathcal T(P_{i+1},P_{i+3}).
}
\tag{R.2.4}
\]
Consequently the same right-hand side bounds
\(\operatorname{Tr}(\rho\sum_iP_i)-2\) for every density matrix \(\rho\).

The pairs \((i,i+2)\) and \((i+1,i+3)\) are crossing diagonals of the original pentagon. The proof of Theorem R.2 follows from the matrix theorem below.

## R.2. The local complex five-cycle theorem

Let \(H\) be a Hermitian \(5\times5\) matrix with zero diagonal and support contained in a five-cycle. Write its cyclic edge entries as \(h_0,\ldots,h_4\), so that
\[
H_{j,j+1}=h_j,\qquad H_{j+1,j}=\overline{h_j}.
\]
Let \(a_j=|h_j|\). If \(I+H\succeq0\), its \(2\times2\) principal minors give \(0\leq a_j\leq1\).

### Theorem R.3. A locally smallest edge selects a sufficient pair

Assume \(I+H\succeq0\). If
\[
a_j\leq a_{j-1}\quad\hbox{and}\quad a_j\leq a_{j+1},
\tag{R.3.1}
\]
then
\[
H\preceq
\left[
1+
a_{j-1}a_{j+1}
\sqrt{(1-a_{j-1}^2)(1-a_{j+1}^2)}
\right]I.
\tag{R.3.2}
\]
In particular,
\[
\lambda_{\max}(H)-1
\leq
\max_j
a_ja_{j+2}\sqrt{(1-a_j^2)(1-a_{j+2}^2)}.
\tag{R.3.3}
\]

The two edges adjoining the locally smallest edge are disjoint. Existence of at least one such edge follows by selecting a globally smallest \(a_j\). Condition (R.3.1) uses overlap magnitudes, rather than the order scores, which need not be monotone in those magnitudes.

We first establish the scalar inequality used in its proof.

## R.3. Complete scalar proof

### Lemma R.4

Let \(x,z\in[0,1]\), and set
\[
k=(1-x)(1-z),\qquad u=\sqrt{xzk}.
\]
For \(0\leq y\leq\min(x,z,k)\), define
\[
F(y)=
k\left[(1-y)u(u+2)+(1-y)^2+y(x+z)\right]-y.
\tag{R.4.1}
\]
Then \(F(y)\geq0\).

**Proof.**
If \(k=0\), then \(u=y=0\), and the assertion is immediate. Assume \(k>0\). Let \(r=\min(x,z,k)\). The identity
\[
F(y)-F(r)
=(r-y)
\left[
1+k\{u(u+2)+2-x-z-y-r\}
\right]
\tag{R.4.2}
\]
shows that \(F(y)\geq F(r)\). Indeed,
\(y,r\leq k\leq1-x,1-z\), whence
\(x+z+y+r\leq2\). It therefore suffices to consider the three possible choices of \(r\).

**Case A: \(k\leq x,z\).**
Using \(x+z=1+xz-k\) and \(u^2=xzk\), we obtain
\[
F(k)=k(u+1)\,[2u-k(u+1)].
\tag{R.4.3}
\]
Put \(q=xz\). The inequality \((x-k)(z-k)\geq0\) gives
\[
q(1-k)\geq k(1-2k).
\tag{R.4.4}
\]
Also
\[
k=(1-x)(1-z)\leq(1-k)^2,
\]
so \(k^2-3k+1\geq0\). The assumptions exclude \(k=1\). Consequently
\[
\begin{aligned}
q(2-k)^2-k
&\geq
\frac{k\{(1-2k)(2-k)^2-(1-k)\}}{1-k}\\
&=
\frac{k(3-2k)(k^2-3k+1)}{1-k}
\geq0.
\end{aligned}
\tag{R.4.5}
\]
Multiplication by \(k\), followed by taking nonnegative square roots, gives
\[
u(2-k)\geq k.
\]
This is exactly \(2u\geq k(u+1)\). Equation (R.4.3) proves \(F(k)\geq0\).

**Case B: \(x\leq z,k\).**
If \(x=0\), then \(u=0\) and \(F(x)=k\geq0\). Suppose \(x>0\), and put
\[
p=1-x,\qquad s=1-z.
\]
The domain becomes
\[
0\lt p\lt 1,\qquad \frac{x}{p}\leq s\leq p.
\tag{R.4.6}
\]
Here
\[
k=ps,\qquad u=\sqrt{xp\,s(1-s)}.
\]
The relation \(s\geq x/p\geq x\) and \(s\leq p\) give
\[
u^2-x^2p^2=xp(s-x)(p-s)\geq0,
\]
so \(u\geq xp\). Put \(\ell=x/p\) and \(B=2-3p+2p^2\). Expanding \(F(x)\) and then using the nonnegative coefficient of \(u\) yields
\[
\begin{aligned}
F(x)
&=ps\left[B+x(p^2-1)s-p^2xs^2+2pu\right]-x\\
&\geq g(s),
\end{aligned}
\tag{R.4.7}
\]
where
\[
g(s)=ps\left[B+x(p^2-1)s-p^2xs^2+2p^2x\right]-x.
\]
The exact difference factorization is
\[
\begin{aligned}
g(s)-g(\ell)
=p(s-\ell)\bigl[&B+x(p^2-1)(s+\ell)\\
&-p^2x(s^2+s\ell+\ell^2)+2p^2x\bigr].
\end{aligned}
\tag{R.4.8}
\]
Both \(s\) and \(\ell\) lie in \([0,p]\). Because \(p^2-1\leq0\), the bracket in (R.4.8) is bounded below by
\[
B+2px(p^2-1)-3p^4x+2p^2x=R(p)+2p^2x,
\]
where
\[
R(p)=3p^5-5p^4+2p^3+4p^2-5p+2.
\]
This lower bound is nonnegative: \(x\geq0\), and
\[
\begin{aligned}
R(p)={}&2(1-p)^5+5p(1-p)^4+4p^2(1-p)^3\\
&+4p^3(1-p)^2+p^4(1-p)+p^5\geq0.
\end{aligned}
\tag{R.4.9}
\]
Since \(s\geq\ell\), equation (R.4.8) proves \(g(s)\geq g(\ell)\). Finally,
\[
g(\ell)=\frac{x^2(p^2+p-1)}p\geq0,
\tag{R.4.10}
\]
because \(\ell\leq p\) is equivalent to \(x\leq p^2\), or \(p^2+p-1\geq0\). Thus \(F(x)\geq0\), using only polynomial identities and nonnegative square roots.

**Case C: \(z\leq x,k\).**
This is Case B with \(x\) and \(z\) exchanged. All possibilities for \(r\) have been covered. Together with (R.4.2), they establish the lemma. \(\square\)

## R.4. Complete matrix proof

Relabel the cycle so that the locally smallest edge is the middle edge of a path on the first four vertices. The matrix has the form
\[
H=
\begin{pmatrix}
0&\alpha&0&0&\varepsilon\\
\overline\alpha&0&\beta&0&0\\
0&\overline\beta&0&\gamma&0\\
0&0&\overline\gamma&0&\delta\\
\overline\varepsilon&0&0&\overline\delta&0
\end{pmatrix},
\qquad
|\beta|\leq|\alpha|,|\gamma|.
\tag{R.5.1}
\]
All five entries may be complex. No simultaneous choice of their phases is required.

We first assume \(I+H\succ0\). Let \(P\) be the leading \(4\times4\) path matrix, and set
\[
x=|\alpha|^2,\quad y=|\beta|^2,\quad z=|\gamma|^2,
\quad q=\alpha\beta\gamma.
\]
Define
\[
k=(1-x)(1-z),\quad D=k-y,\quad
u=\sqrt{xzk},\quad L=1+u.
\tag{R.5.2}
\]
Positivity of the \(2\times2\), \(3\times3\), and \(4\times4\) principal submatrices gives
\[
0\leq x,y,z\lt 1,\qquad
x+y\lt 1,\quad y+z\lt 1,\quad D>0.
\tag{R.5.3}
\]
Together with the local-minimum assumption, these imply
\(0\leq y\leq\min(x,z,k)\).

Let
\[
J=\operatorname{diag}(1,-1,1,-1).
\]
Because \(P\) is supported on a path,
\[
I-P=J(I+P)J\succ0.
\]
Consequently
\[
LI-P=(I-P)+uI\succ0.
\tag{R.5.4}
\]
Its determinant is
\[
D_L=L^4-(x+y+z)L^2+xz>0.
\tag{R.5.5}
\]

### R.4.1. Endpoint inverse blocks

Let \(B\) and \(C\) be the submatrices on the first and fourth coordinates of \((I+P)^{-1}\) and \((LI-P)^{-1}\), respectively. Cofactor expansion gives
\[
B=
\frac1D
\begin{pmatrix}
1-y-z&-q\\
-\overline q&1-x-y
\end{pmatrix},
\tag{R.5.6}
\]
and
\[
C=
\frac1{D_L}
\begin{pmatrix}
L(L^2-y-z)&q\\
\overline q&L(L^2-x-y)
\end{pmatrix}.
\tag{R.5.7}
\]
We will prove
\[
M:=LB-C\succeq0.
\tag{R.5.8}
\]

Both diagonal entries of \(M\) are nonnegative. For the first, clearing the positive denominator \(DD_L\) gives
\[
\begin{aligned}
DD_L M_{11}
&=
L\bigl[(1-y-z)D_L-(L^2-y-z)D\bigr]\\
&=
L(L^2-1)
\bigl[(L^2-y-z)(1-y-z)+xy\bigr]
\geq0.
\end{aligned}
\tag{R.5.9}
\]
The second is obtained by exchanging \(x\) and \(z\).

For completeness, the determinant computation can be checked entirely by the following polynomial identity. Put
\[
U=(1-y-z)D_L-(L^2-y-z)D,
\]
\[
W=(1-x-y)D_L-(L^2-x-y)D.
\]
Then
\[
L^2UW-xyz(LD_L+D)^2=(L+1)^2DD_L\,N,
\tag{R.5.10}
\]
where
\[
N=
u^2\left[(1-y)u(u+2)+(1-y)^2+y(x+z)\right]-xyz.
\tag{R.5.11}
\]
The identity uses only \(L=1+u\). Since \(|q|^2=xyz\), it follows that
\[
\det M=\frac{(L+1)^2N}{DD_L}.
\tag{R.5.12}
\]
Using \(u^2=xzk\), equation (R.5.11) becomes
\[
N=xz\,F(y).
\]
Lemma R.4 therefore gives \(\det M\geq0\). A Hermitian \(2\times2\) matrix with nonnegative diagonal entries and nonnegative determinant is positive semidefinite. This proves (R.5.8), including the case \(u=0\).

### R.4.2. The two Schur complements

Write \(w=(\varepsilon,\delta)^T\); its entries may have arbitrary complex phases. Since the fifth vertex couples only to the endpoints of the path, the Schur complement of \(I+P\) in \(I+H\) gives
\[
w^*Bw\leq1.
\tag{R.5.13}
\]
Equation (R.5.8) now yields
\[
w^*Cw\leq Lw^*Bw\leq L.
\tag{R.5.14}
\]
By (R.5.4), the leading block \(LI-P\) is positive definite. Taking its Schur complement in \(LI-H\), equation (R.5.14) is precisely
\[
LI-H\succeq0.
\]
This proves (R.3.2) under the positive-definite assumption.

These Schur-complement steps use the elementary identity, valid for \(K\succ0\),
\[
\begin{aligned}
\begin{pmatrix}v\\t\end{pmatrix}^{\!*}
\begin{pmatrix}K&r\\r^*&s\end{pmatrix}
\begin{pmatrix}v\\t\end{pmatrix}
&=
(v+K^{-1}rt)^*K(v+K^{-1}rt)\\
&\quad +(s-r^*K^{-1}r)|t|^2.
\end{aligned}
\tag{R.5.15}
\]
Thus the argument is valid over \(\mathbb C\), without any restriction on the phase around the cycle.

### R.4.3. Semidefinite and zero-overlap boundaries

For a general \(I+H\succeq0\), choose \(0\lt t\lt 1\). Then
\[
I+tH=(1-t)I+t(I+H)\succ0.
\]
Multiplication of every edge magnitude by \(t\) preserves the local-minimum condition. The result already proved gives
\[
tH\preceq
\left[
1+t^2\sqrt{xz(1-t^2x)(1-t^2z)}
\right]I.
\tag{R.5.16}
\]
The radicands are nonnegative because \(x,z\leq1\). Letting \(t\) increase to one proves (R.3.2): for each vector, the corresponding quadratic-form inequality passes to the limit by continuity. This includes singular Gram matrices, zero edges, unit-modulus overlaps, and the case where the desired right-hand side above one vanishes. No inverse at a singular endpoint is used. Finally, choose a globally smallest edge to obtain (R.3.3). \(\square\)

## R.5. Gram correspondence and all finite dimensions

Let \(V\) be the matrix with columns \(v_0,\ldots,v_4\). Then
\[
\sum_iP_i=VV^*,\qquad G=V^*V\succeq0.
\]
The diagonal of \(G\) is one, and cyclic exclusivity makes its entries at \((i,i+1)\) zero.

Reorder the columns in the order
\[
(0,2,4,1,3).
\tag{R.6.1}
\]
In this order the Gram matrix is \(I+H\), where \(H\) is supported on a five-cycle. The five edge labels, expressed as original chord indices \(i\) for the pair \((i,i+2)\), are
\[
(0,2,4,1,3).
\tag{R.6.2}
\]
Two disjoint edges of this cycle are exactly two crossing chords of the original pentagon. Therefore the maximum in (R.3.3) equals the right-hand side of (R.2.4), by Lemma R.1.

The positive eigenvalues of \(VV^*\) and \(V^*V\) coincide. One can see this directly: for an eigenvector of \(V^*V\) with eigenvalue \(\lambda>0\), multiplication by \(V\) gives a nonzero eigenvector of \(VV^*\) with the same eigenvalue, and conversely by \(V^*\). Since \(G\) has trace five, its largest eigenvalue is positive. Hence
\[
\lambda_{\max}\!\left(\sum_iP_i\right)
=\lambda_{\max}(G)
=1+\lambda_{\max}(H).
\]
Combining this identity with (R.3.3) proves Theorem R.2. The bound for every state follows from the variational characterization of the largest eigenvalue. \(\square\)

The argument also retains the stronger local conclusion. In the ordering (R.6.1), any edge whose overlap magnitude is no greater than both neighboring edge magnitudes selects the two flanking edges. Their single score product bounds the violation, without taking the maximum over all five crossing pairs.

## R.6. Exact qutrit attainment

Let
\[
r=\frac{\sqrt5-1}{2},\qquad s=\sqrt r.
\]
The identities \(r^2+r=1\) and \(r^3=2r-1\) will be used repeatedly. In \(\mathbb R^3\subset\mathbb C^3\), define
\[
\begin{aligned}
v_0&=(1,0,0)^T,&
v_1&=(0,0,1)^T,\\
v_2&=(r,s,0)^T,&
v_3&=(r,-rs,r)^T,\\
v_4&=(0,s,r)^T.
\end{aligned}
\tag{R.7.1}
\]
Each vector has norm one. For \(v_3\), this follows from
\(2r^2+r^3=1\); the other norm identities use \(r^2+r=1\).
Successive vectors are orthogonal, and every chord overlap is \(r\).

In the order (R.6.1), the Gram matrix is
\[
G=I+rA(C_5),
\]
where \(A(C_5)\) is the ordinary adjacency matrix of the five-cycle. All row sums equal \(1+2r=\sqrt5\), so the all-ones vector is an eigenvector with this eigenvalue. It is also the largest eigenvalue: since the entries of \(G\) are nonnegative and symmetric, for every complex vector \(c\),
\[
c^*Gc
\leq\sum_{i,j}G_{ij}|c_i||c_j|
\leq\frac12\sum_{i,j}G_{ij}(|c_i|^2+|c_j|^2)
=\sqrt5\,\|c\|^2.
\]
Thus the maximal violation is \(\sqrt5-2=r^3\).

All chord scores have square
\[
r^2(1-r^2)=r^3=\sqrt5-2.
\]
Every crossing-pair product therefore equals the violation, proving exact attainment of (R.2.4) and of the local bound (R.3.2). An input state attaining the violation is the normalized sum of the five vectors:
\[
\psi=\frac{\sum_i v_i}{\sqrt{5\sqrt5}}.
\]
The Gram row-sum identity verifies both its normalization and
\((\sum_iP_i)\psi=\sqrt5\,\psi\).

Appending zero coordinates gives equality examples in every dimension \(d\geq3\). This construction establishes sharpness; no uniqueness classification of equality cases is claimed.


## R.7. Inherited robust rank-one extension

### Theorem R.5. Explicit bound for imperfect exclusivity


Let \(v_0,\ldots,v_4\) be unit vectors in any finite-dimensional complex Hilbert
space. Put \(P_i=v_iv_i^*\), \(G_{ij}=\langle v_i,v_j\rangle\), and let \(E\)
be the Hermitian matrix which agrees with \(G\) exactly at neighboring cyclic
positions \((i,i+1)\) and \((i+1,i)\), and is zero elsewhere. Choose
\(\delta\geq\|E\|\), put \(t=(1+\delta)^{-1}\), and write
\(a_i=|\langle v_i,v_{i+2}\rangle|\). Then

\[
\lambda_{\max}\!\left(\sum_iP_i\right)-2
\leq 2\delta+(1+\delta)
\max_i \left[t a_i\sqrt{1-t^2a_i^2}\right]
           \left[t a_{i+1}\sqrt{1-t^2a_{i+1}^2}\right].
\tag{R.S1}
\]

The same upper bound holds for \(\operatorname{Tr}(\rho\sum_iP_i)-2\) for every
density matrix \(\rho\). In particular, if
\(|\langle v_i,v_{i+1}\rangle|\leq\varepsilon\), one may use
\(\delta=2\varepsilon\). At \(\varepsilon=0\), formula (R.S1) reduces to
Theorem R.2. No real-vector or nonsingular-Gram assumption is imposed.
When \(\varepsilon>0\), the left-hand side is a spectral excess above two and does not by itself certify an experimental violation of the standard exact-exclusive KCBS noncontextual inequality.

**Proof.** The matrix
\[
G_0=\frac{G-E+\delta I}{1+\delta}
\]
is positive semidefinite because \(G\succeq0\) and \(\delta I-E\succeq0\).
Its diagonal is one and its neighboring entries vanish. It is therefore the
Gram matrix of five unit vectors with exact cyclic exclusivity. Its chord
magnitudes are \(t a_i\). Apply Theorem R.2 to this
Gram matrix. Since
\[
G=(1+\delta)G_0+E-\delta I\preceq(1+\delta)G_0,
\]
the variational characterization of the largest eigenvalue gives (R.S1).
The nonzero eigenvalues of the Gram matrix and the sum of projectors agree.
For any \(z\in\mathbb C^5\),
\[
|z^*Ez|\leq 2\varepsilon\sum_i|z_i||z_{i+1}|
\leq 2\varepsilon\sum_i|z_i|^2,
\]
where each index occurs twice in the last sum of pairwise inequalities.
Thus \(\|E\|\leq2\varepsilon\). The state bound follows from its unit trace.
This proof uses no inverse or limit at a singular matrix. \(\square\)

The stronger local conclusion of Theorem R.3 transfers as well: after
ordering the nonneighboring Gram entries as the five-cycle, any locally smallest
chord magnitude selects its two flanking edges. Replace the maximum in (R.S1) by
that selected product. Uniform scaling by \(t\) preserves the comparisons used
to select it. This is a rule about overlap magnitudes, not about their possibly
nonmonotone commutator scores.

### Theorem R.6. A linear additive obstruction is necessary

For every \(0\lt \varepsilon\lt 1\), there are five rank-one projectors in
\(\mathbb C^3\) for which every neighboring overlap has magnitude at most
\(\varepsilon\), every crossing product
\(\|[P_i,P_{i+2}]\|\,\|[P_{i+1},P_{i+3}]\|\) is zero, but
\[
\lambda_{\max}\!\left(\sum_iP_i\right)-2=2\varepsilon.
\tag{R.S2}
\]
Consequently an error term depending only on \(\varepsilon\), added to the
unmodified crossing-product bound, cannot be \(o(\varepsilon)\) uniformly.

**Proof.** In an orthonormal basis \(e_1,e_2,e_3\), set
\[
v_0=v_2=e_1,\quad
v_1=v_3=w=\varepsilon e_1+\sqrt{1-\varepsilon^2}\,e_2,
\quad v_4=e_3.
\]
The five neighboring overlap magnitudes are
\((\varepsilon,\varepsilon,\varepsilon,0,0)\). Chord projectors 0 and 2
coincide, as do 1 and 3; chords 2--4 and 4--1 are orthogonal. Thus only the
3--0 chord can have a nonzero commutator, so every product of consecutive chord
scores is zero. The sum is \(2P_{e_1}+2P_w+P_{e_3}\). The first two terms
have eigenvalues \(2(1+\varepsilon)\) and \(2(1-\varepsilon)\) on their
two-dimensional span; the third eigenvalue is one. This proves (R.S2), and zero
padding extends the example to all dimensions at least three. \(\square\)


## R.8. Scope and attribution

The inherited crossing-product and local-selection results concern exact cyclic
orthogonality and rank-one projectors in arbitrary finite complex dimension.
They do not prove the arbitrary-rank maximum-crossing-product conjecture, a
mere-neighbor-commutation theorem, or a longer-odd-cycle counterpart. The robust
rank-one extension supplies an explicit correction under approximate
orthogonality. Its constants are not claimed optimal; the obstruction family
proves necessity of a linear error order, not sharpness of that upper bound.
A positive spectral excess with imperfect exclusivity does not by itself certify
a violation of the standard exact-exclusive experimental noncontextual bound.
No uniqueness classification of equality configurations or closeness theorem
for imperfect projectors is asserted in this appendix.

The Gram representation, matrix perturbation principles and Schur-complement
identity are standard linear algebra. The inherited contribution is the stated
local scalar comparison, its all-dimensional rank-one application, and the
explicit perturbation bounds and obstruction with their proved quantifiers.

### Named references used in this appendix

- Klyachko, A. A., Can, M. A., Binicioğlu, S., and Shumovsky, A. S. (2008).
  “Simple Test for Hidden Variables in Spin-1 Systems.” *Physical Review Letters*
  **101**, 020403. [DOI:10.1103/PhysRevLett.101.020403](https://doi.org/10.1103/PhysRevLett.101.020403).
- Wu, S. (2026). “Measurement-order dependence bounds uncertainty, contextuality,
  steering, and Bell nonlocality.” arXiv:2611.24604v1, particularly Theorem 1,
  Section VI.2, Theorem 10, and Conjecture 2.
  [Source](https://arxiv.org/html/2611.24604v1).

# Appendix C. Exact word identity and imperfect-exclusivity residual

## C.1. Conventions and the identity to prove

All labels belong to \(\mathbb Z/5\mathbb Z\). Write \(abcd\) for the
ordered operator word \(P_aP_bP_cP_d\). Only adjacent equal letters are
collapsed, using \(P_a^2=P_a\); a **reduced word** has no consecutive equal
letters. There is no commutation rule and no cyclic permutation of the
letters inside a word.

Let

\[
S=\sum_iP_i,\quad C_i=P_iP_{i+2}-P_{i+2}P_i,\quad
T=\sum_iC_i,\quad K=\sum_iC_i^*C_i,
\]

\[
L=\sum_i(C_i^*C_{i+1}+C_{i+1}^*C_i),\qquad
f(s)=\frac12s(s-1)^2(s-2).
\]

Set \(B=\tfrac12T^*T-K-L\) and \(R=f(S)-B\). We prove that
\(R=0\) under the additional relations \(P_iP_{i+1}=0\). We also compute
\(R\) using idempotency alone, obtaining exactly 330 nonzero word
coefficients with coefficient absolute sum 180. The count below does not
require printing those 330 words or trusting a polynomial expansion program.

## C.2. Coefficients of the scalar polynomial

Expand

\[
f(S)=\frac12(S^4-4S^3+5S^2-2S).
\]

For any fixed reduced word of length \(m\), its coefficient in \(S^k\)
after idempotency reduction is
\(\binom{k-1}{m-1}\) if \(k\ge m\), and zero otherwise. Indeed an
unreduced word that reduces to it is obtained by replacing its \(m\)
letters with positive-length constant runs whose lengths sum to \(k\).
There are exactly that many compositions of \(k\). Thus the coefficient
depends only on \(m\):

| Reduced length \(m\) | Contribution from \(S^4/2\) | From \(-2S^3\) | From \(5S^2/2\) | From \(-S\) | Coefficient in \(f(S)\) |
|---|---:|---:|---:|---:|---:|
| 1 | \(1/2\) | \(-2\) | \(5/2\) | \(-1\) | \(0\) |
| 2 | \(3/2\) | \(-4\) | \(5/2\) | \(0\) | \(0\) |
| 3 | \(3/2\) | \(-2\) | \(0\) | \(0\) | \(-1/2\) |
| 4 | \(1/2\) | \(0\) | \(0\) | \(0\) | \(1/2\) |

There is no constant term. Consequently, before imposing edge-zero
relations,

\[
f(S)=-\frac12\sum_{w\in W_3}w+\frac12\sum_{w\in W_4}w,
\tag{C.1}
\]

where \(W_m\) is the set of all reduced words of length \(m\).
Here \(|W_3|=5\cdot4^2=80\) and \(|W_4|=5\cdot4^3=320\).

## C.3. A coefficient rule for the commutator side

Call an ordered pair \((a,b)\) a **chord** if \(b-a=\pm2\). Define its
sign and commutator label by

\[
\begin{array}{c|cc}
b-a & \epsilon(a,b) & \ell(a,b)\\ \hline
2 & +1 & a\\
-2 & -1 & b
\end{array}
\tag{C.2}
\]

Thus the monomial \(P_aP_b\) occurs in \(C_{\ell(a,b)}\) with coefficient
\(\epsilon(a,b)\), and in no other \(C_i\).

Because \(C_i^*=-C_i\),

\[
B=-\frac12\sum_{i,j}C_iC_j+\sum_iC_i^2
  +\sum_i(C_iC_{i+1}+C_{i+1}C_i).
\tag{C.3}
\]

For two commutator labels define

\[
q(i,j)=-\frac12+\mathbf1_{i=j}
                   +\mathbf1_{i-j=\pm1}.
\tag{C.4}
\]

It is \(+1/2\) if the labels are equal or adjacent, and \(-1/2\) if
their difference is \(\pm2\). A product of two directed chords therefore
has coefficient

\[
q(i,j)\epsilon\epsilon'.
\tag{C.5}
\]

More explicitly:

- For a reduced four-letter word \(abcd\), the coefficient in \(B\) is
  zero unless both outer pairs \((a,b)\) and \((c,d)\) are chords. If
  they are, it is (C.5) with their labels and signs.
- For a reduced three-letter word \(abc\), the only possible source is
  \((ab)(bc)=abbc\), whose middle equal letters collapse. Its coefficient
  is zero unless both \((a,b)\) and \((b,c)\) are chords; otherwise the
  same rule (C.5) applies.
- There are no words of reduced length one or two in \(B\). Each
  commutator monomial has two distinct letters, so multiplying two such
  monomials can collapse only the middle boundary, and only once.

For use in the tables, the separate contributions to (C.5) are

\[
\begin{array}{c|c}
\text{term} & \text{coefficient}\\ \hline
T^*T/2 & -\epsilon\epsilon'/2\\
-K & \mathbf1_{i=j}\epsilon\epsilon'\\
-L & \mathbf1_{i-j=\pm1}\epsilon\epsilon'
\end{array}
\tag{C.6}
\]

Equations (C.1), (C.2), and (C.6) suffice to check every entry below by hand.

## C.4. Seven orbit representatives prove the exact identity

Under edge-zero relations a reduced word survives only if each
consecutive label difference is \(\pm2\). There are
\(5\cdot2^2=20\) such three-letter words and
\(5\cdot2^3=40\) such four-letter words.

Use the group generated by **translation of every label**
\(a\mapsto a+t\) and **reversal of the complete ordered word**
\(a_1\cdots a_m\mapsto a_m\cdots a_1\). Translation leaves all four
polynomials \(f(S),T^*T/2,-K,-L\) unchanged. Reversal does too, because
each polynomial is self-adjoint and its word coefficients are real.
This is label translation, not cyclic rotation of operator factors.

The surviving words form exactly the following seven disjoint orbits:

| Representative word | Orbit size | \(f(S)\) | \(T^*T/2\) | \(-K\) | \(-L\) | Sum of last three columns |
|---|---:|---:|---:|---:|---:|---:|
| \(020\) | 5 | \(-1/2\) | \(1/2\) | \(-1\) | \(0\) | \(-1/2\) |
| \(030\) | 5 | \(-1/2\) | \(1/2\) | \(-1\) | \(0\) | \(-1/2\) |
| \(024\) | 10 | \(-1/2\) | \(-1/2\) | \(0\) | \(0\) | \(-1/2\) |
| \(0202\) | 10 | \(1/2\) | \(-1/2\) | \(1\) | \(0\) | \(1/2\) |
| \(0203\) | 10 | \(1/2\) | \(1/2\) | \(0\) | \(0\) | \(1/2\) |
| \(0302\) | 10 | \(1/2\) | \(1/2\) | \(0\) | \(0\) | \(1/2\) |
| \(0241\) | 10 | \(1/2\) | \(-1/2\) | \(0\) | \(1\) | \(1/2\) |

For example, \(0241=(02)(41)\) uses positive directed chords with labels
\(0\) and \(4\), so (C.6) gives \(-1/2,0,1\). The three-letter
word \(020\) comes from \((02)(20)\); the labels coincide and the signs
are opposite, giving \(1/2,-1,0\).

The orbit list is exhaustive without enumerating its 60 members. For a
word translated to start at zero, record each step as \(+\) for \(+2\)
or \(-\) for \(-2\). Reversal negates the steps and reverses their order.
For length three the step patterns split into
\(\{+-\},\{-+\},\{++,--\}\). For length four they split into
\(\{+-+,-+-\}\), \(\{+--,++-\}\),
\(\{-++,--+\}\), and \(\{+++,---\}\).
These are exactly the displayed orbits. Each normalized step pattern
has five distinct label translates.

One may further use the graph reflection \(a\mapsto-a\). It sends
\(C_i\mapsto-C_{-i-2}\), so all four polynomials remain invariant.
It merges the \(020,030\) orbits and the \(0203,0302\) orbits,
leaving five orbits of sizes \(10,10,10,20,10\). This additional symmetry
is optional; the seven-row table already proves the identity using only
label translation and word reversal.

Words of reduced length one or two have zero coefficient on both sides;
every other word contains an exclusive pair and vanishes. Therefore

\[
\boxed{f(S)=\frac12T^*T-K-L}
\]

under \(P_iP_{i+1}=0\), with no dimension or rank assumption used in
this algebraic calculation.

## C.5. The complete residual in three combinatorial classes

Now retain idempotency but do **not** impose edge-zero relations. Call a
pair a **cycle edge** if its label difference is \(\pm1\). Every distinct
pair is either a cycle edge or a chord.

### C.5.1 Three-letter residuals: 60 coefficients of \(-1/2\)

There are 80 reduced three-letter words. Exactly 20 have two chord
steps. For such a word:

- Opposite chord directions give equal commutator labels and sign
  product \(-1\), so (C.5) is \(-1/2\).
- Equal chord directions give labels differing by \(\pm2\) and sign
  product \(+1\), again giving \(-1/2\).

Thus all 20 cancel the coefficient in (C.1). The remaining
\(80-20=60\) have a cycle-edge step. Their \(B\) coefficient is zero,
and their residual coefficient is \(-1/2\). Their total absolute
coefficient sum is \(60/2=30\).

### C.5.2 Four-letter words with an outer cycle edge: 240 coefficients of \(+1/2\)

A reduced four-letter word has \(5\cdot4^3=320\) possibilities. Those
whose two outer steps are chords number
\(5\cdot2\cdot4\cdot2=80\). Hence exactly 240 have at least one
outer cycle edge. Their \(B\) coefficient is zero by (C.5), while their
\(f(S)\) coefficient is \(+1/2\). They contribute absolute sum 120.

### C.5.3 Outer chords and a middle cycle edge: 30 coefficients of \(+1\)

Among the remaining 80 four-letter words, 40 have all three steps
chords; the orbit table proves their residual is zero. The last 40
have chord outer steps and a cycle-edge middle step.

Translate their first letter to zero. The first and last step each
have two choices, \(2\) or \(3=-2\); the middle step has two choices,
\(1\) or \(4=-1\). The resulting eight cases are as follows. The two
labels and sign product in the table refer to the outer chords.

| Step triple modulo 5 | Normalized word | Labels \((i,j)\) | \(\epsilon\epsilon'\) | \(q(i,j)\) | Coefficient in \(B\) | Coefficient in \(R=f(S)-B\) |
|---|---|---|---:|---:|---:|---:|
| \((2,1,2)\) | \(0230\) | \((0,3)\) | \(+1\) | \(-1/2\) | \(-1/2\) | \(1\) |
| \((2,1,3)\) | \(0231\) | \((0,1)\) | \(-1\) | \(1/2\) | \(-1/2\) | \(1\) |
| \((2,4,2)\) | \(0213\) | \((0,1)\) | \(+1\) | \(1/2\) | \(1/2\) | \(0\) |
| \((2,4,3)\) | \(0214\) | \((0,4)\) | \(-1\) | \(1/2\) | \(-1/2\) | \(1\) |
| \((3,1,2)\) | \(0341\) | \((3,4)\) | \(-1\) | \(1/2\) | \(-1/2\) | \(1\) |
| \((3,1,3)\) | \(0342\) | \((3,2)\) | \(+1\) | \(1/2\) | \(1/2\) | \(0\) |
| \((3,4,2)\) | \(0324\) | \((3,2)\) | \(-1\) | \(1/2\) | \(-1/2\) | \(1\) |
| \((3,4,3)\) | \(0320\) | \((3,0)\) | \(+1\) | \(-1/2\) | \(-1/2\) | \(1\) |

Each row has five distinct label translates, and different normalized
rows cannot have a common translate. Thus six rows give \(6\cdot5=30\)
words with residual coefficient \(+1\); the other ten words cancel.

### C.5.4 An exact compact formula, count, and absolute sum

Let \(U_3\) be the reduced three-letter words with at least one
cycle-edge step, and let \(U_4\) be the reduced four-letter words with
at least one **outer** cycle-edge step. Let \(V_4\) consist of all
five label translates of each of

\[
0230,\quad0231,\quad0214,\quad0341,\quad0324,\quad0320.
\]

The preceding calculation proves the exact polynomial equality,
using only \(P_i^2=P_i\),

\[
\boxed{R=-\frac12\sum_{w\in U_3}w
             +\frac12\sum_{w\in U_4}w
             +\sum_{w\in V_4}w.}
\tag{C.7}
\]

These three supports are disjoint: the first has a different length,
and every member of \(V_4\) has two outer chords. In particular no
hidden cancellation remains in (C.7).

| Residual class | Number of distinct reduced words | Coefficient of each word | Absolute coefficient sum |
|---|---:|---:|---:|
| \(U_3\) | 60 | \(-1/2\) | 30 |
| \(U_4\) | 240 | \(+1/2\) | 120 |
| \(V_4\) | 30 | \(+1\) | 30 |
| Total | **330** | | **180** |

Thus there are 60 cubic residual words with absolute sum 30, and 270
quartic residual words with absolute sum 150, exactly as in the
machine-generated certificate. The proof of these totals is the
composition count and eight-case table above, not a numerical or
symbolic-computation assertion.

## C.6. Why the same calculation certifies the approximate-edge error

For orthogonal projections set

\[
\eta=\max_i\|P_iP_{i+1}\|.
\]

Every residual word in (C.7) contains a cycle-edge pair as consecutive
factors. If its direction is reversed, its norm is still at most
\(\eta\), since \(\|P_{i+1}P_i\|=\|(P_iP_{i+1})^*\|\).
All remaining projection factors are contractions. Thus every such
whole word has norm at most \(\eta\). Applying the triangle inequality
to (C.7) gives

\[
\boxed{\|R\|\le
\left(\frac{60}{2}+\frac{240}{2}+30\right)\eta=180\eta.}
\tag{C.8}
\]

The original expression \(R=f(S)-T^*T/2+K+L\) is self-adjoint, so
also \(-180\eta I\preceq R\preceq180\eta I\). For example, retaining
the notation \(M_\gamma=(\gamma+1)I+A_{C_5}-J/2\), the exact
idempotency-only relation is

\[
\gamma K-f(S)=\sum_{i,j}(M_\gamma)_{ij}C_i^*C_j-R.
\]

Consequently the already established positivity of \(M_r\), with
\(r=(\sqrt5-1)/2\), yields the stated robust correction
\(f(S)\preceq rK+180\eta I\). The number 180 is the absolute
coefficient bound certified here; this derivation makes no assertion
that it is the optimal robust constant.

## C.7. Reconciliation with the executable certificate

The existing program reduces only adjacent repeated letters, computes
\(R\), checks that every surviving word contains a cycle-edge pair,
and reports the word count and absolute coefficient sum. This note
derives each of those conclusions independently at the coefficient
level. The seven representative rows and the eight middle-edge rows
were additionally compared with that program using exact rational
arithmetic; every displayed coefficient agrees. No floating-point
matrix calculation is used anywhere in this certificate.
