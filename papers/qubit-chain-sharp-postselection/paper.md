# Sharp postselected entanglement horizons of heterogeneous qubit chains

## Abstract

Consider a path whose edges carry independent two-qubit mixed states, with one copy per edge. Internal parties may use arbitrary local instruments, finitely many rounds of adaptive classical communication, and positive-probability postselection. We prove an exact criterion for an entangled endpoint outcome: the sum of the three axiswise products of the links' normalized Lorentz spectral parameters must exceed one. For strictly positive maps the parameters are the absolute Bloch coefficients of a filtered bistochastic normal form. A pointwise singular-value estimate in the Klein hyperbolic metric, together with the isometric action of invertible filters and exterior-power bounds, proves necessity for every chain length. Axis alignment proves sufficiency. Spectral limits extend the result to arbitrary ranks, including boundary maps without a finite Pauli normal form and the exact threshold equality. The repeated-unital consequence identifies the stochastic-filter index with the previously known unitary-filter index. The theorem determines feasibility; it does not optimize success probability or communication rate.

## 1. Question, contribution and prior results

Swapping entanglement along noisy links has two different performance questions: how much entanglement is produced on average, and whether any entangled outcome remains possible. A positive upper bound on an average does not decide the latter question. We determine its exact boundary for arbitrarily long, heterogeneous paths in a specified single-copy model.

Lami and Giovannetti [1] introduced filtered entanglement-breaking indices. Their Theorem 3 computes the optimal unitary-filter index of a unital qubit channel; their Conjecture 1 asks whether unitary filters are optimal among all trace-preserving qubit filters. Theorem 8 settles a unital index-two case. Their Section VI also treats adaptive probabilistic filters and exactly solves depolarizing noise. Our repeated-unital consequence settles the whole unital subclass, including all finite indices, under the larger class of probabilistic completely positive filters. It does not settle the conjecture for general nonunital channels.

The two-link boundary is prior work. Filippov, Rybár and Ziman [2] studied entanglement-annihilating local channels. Filippov, Frizen and Kolobova [3] obtained the optimal two-qubit robustness criterion; Filippov's later account [4, Section II, Eq. (7)] states its two-spectrum product formula and explains its strictly positive, trace-decreasing extension through quantum Sinkhorn normalization. We do not count the case of two links, Sinkhorn normalization, or Lorentz normal forms [5] as contributions of this paper. The proposed increment is the arbitrary-length spectral bound, its sharp heterogeneous-chain consequence, and its application to the unital filtering problem.

Gour and Sanders [6, Corollary 1] bound average endpoint concurrence for an arbitrary mixed two-qubit chain by the product of the input concurrences. Our criterion identifies exactly when that average must be zero despite a positive concurrence-product upper bound. It does not replace their quantitative average bound. The recent abstract of Trinh et al. [7] establishes a finite horizon for full-rank links under adaptive postselection and gives rank-deficient surviving families. Our result gives an exact three-parameter threshold, including heterogeneous rank-deficient links. It does not claim the homogeneous product-kernel classification as a separate contribution. Only the original abstract of [7] was accessible during the literature check on 28 November 2026; its full proof was not inspected. La Piana and Müller-Hermes [8] study Lorentz-cone entanglement annihilation and breaking through operator-ideal norms. Their inspected results concern cone maps and tensor applications, rather than the arbitrary filtered path considered here. Priority claims are limited to this documented comparison.

## 2. Model, notation and the strict-chain theorem

Write $M_2=M_2(\mathbb C)$, $X^*$ for conjugate transpose, and $\operatorname{Ad}_A(X)=AXA^*$. A linear map $E:M_2\to M_2$ is completely positive (CP) when its Choi matrix

$$J(E)=\sum_{a,b=0}^1 |a\rangle\langle b|\otimes E(|a\rangle\langle b|)$$

is positive semidefinite. The maximally entangled vector in this convention is unnormalized. An edge state $\rho$ defines $E$ by $J(E)=\rho$, equivalently $E(X)=\operatorname{Tr}_1[(X^{\mathsf T}\otimes I)\rho]$. These maps need not preserve trace. For an arbitrary nonzero CP map, the physical link is $J(E)/\operatorname{Tr}J(E)$; positive rescaling of a link map does not affect any spectral ratio or feasibility statement below. A CP map is entanglement breaking (EB) precisely when its Choi matrix is separable. Zero matrices are included in the separable cone. For two qubits, separability is equivalent to positivity of partial transpose (PPT).

A map is **strictly positive** when it takes every nonzero positive semidefinite matrix to a positive definite matrix. This is weaker than positive definiteness of $J(E)$. Lemma 3 below gives invertible matrices $A,B$ and a Pauli channel $P$ such that

$$E=\operatorname{Ad}_A\circ P\circ\operatorname{Ad}_B,\qquad
P(I)=I,\quad P(\sigma_i)=t_i\sigma_i.$$

Arrange $s_i=|t_i|$ in decreasing order; $1>s_1\ge s_2\ge s_3\ge0$. These numbers are uniquely determined, as shown in Section 5. A positive scalar can be absorbed into $A$.

The physical resources are $m\ge1$ independent edge states on a path with $m+1$ laboratories. Each internal laboratory initially holds the adjacent halves of two edges. Local ancillas start without entanglement between laboratories. The endpoints retain one qubit each. Arbitrary local instruments and finitely many rounds of adaptive classical communication are allowed, but there are no additional entangled resources or quantum transmissions between laboratories. An outcome is successful only if its probability is strictly positive and its normalized endpoint state is entangled.

**Theorem 1 (strict-chain boundary).** For every finite list of strictly positive qubit CP maps $E_1,\ldots,E_m$, an entangled selected endpoint outcome exists if and only if

$$B=\sum_{i=1}^3\prod_{j=1}^m s_{ji}>1. \tag{1}$$

If $B\le1$, every positive-probability outcome of every allowed protocol is separable. More strongly, if $C=E_m\operatorname{Ad}_{F_{m-1}}E_{m-1}\cdots\operatorname{Ad}_{F_1}E_1$ with all $F_j$ invertible, and $\nu_1\ge\nu_2\ge\nu_3$ are the normal-form coefficients of $C$, then

$$\prod_{i=1}^k\nu_i\le\prod_{j=1}^m\prod_{i=1}^k s_{ji},\qquad k=1,2,3. \tag{2}$$

All products in this paper are finite. The theorem includes $m=1$, zero Bloch singular values, separable strict links and the threshold equality $B=1$.

## 3. From local protocols to filtered CP compositions

For a $2\times2$ matrix $F$, define a bra on adjacent edge halves by

$$b_F=\sum_{u,c=0}^1 F_{cu}\langle u|\otimes\langle c|.$$

Contraction of $J(E_1)_{AB}\otimes J(E_2)_{CD}$ with $b_F$ on $BC$ gives exactly

$$ (I\otimes b_F\otimes I)[J(E_1)\otimes J(E_2)]
(I\otimes b_F^*\otimes I)=J(E_2\circ\operatorname{Ad}_F\circ E_1). \tag{3}$$

To verify the convention, the $(a,r;b,s)$ matrix entry of the left side is

$$\sum_{u,v,c,d} [E_1(|a\rangle\langle b|)]_{uv}
F_{cu}\overline{F_{dv}}[E_2(|c\rangle\langle d|)]_{rs},$$

which is the corresponding Choi entry on the right. Iteration gives the composition in Theorem 1. A scalar multiple of any $b_F$ is a valid local measurement outcome: choose the scalar so that $b_F^*b_F\le I$, and complete the remaining effect to an instrument. Nonzero positive scalar rescaling does not change separability.

Fix a complete classical transcript of a finite-round LOCC protocol. Its Kraus action is a product of local operators, because classical adaptation fixes the choice of each local operator on that transcript. Operators at distinct laboratories commute. Tracing each internal laboratory's local outputs therefore leaves a positive effect on its four-dimensional initial input. Refine each such effect into rank-one terms. Refine endpoint maps into their $2\times2$ Kraus operators as well. Each refined contribution is (3), possibly with endpoint congruences. If all such contributions are separable, their sum is separable. Conversely, the chosen rank-one effects are themselves a valid simultaneous local protocol, so a non-EB composition proves physical achievability.

For instruments with continuously labeled classical outcomes, the same decomposition is understood as an integral of product Kraus contributions. The separable cone is closed and convex in finite dimension, so an integral of separable contributions, and any positive-probability coarse event formed from them, remains separable. The impossibility proof therefore does not depend on a finite outcome alphabet. Achievability below uses finite local instruments.

This reasoning covers local ancillas and arbitrary ordering of classical messages. Singular endpoint or intermediate Kraus matrices have rank at most one and cannot preserve endpoint entanglement across that cut. All other endpoint congruences preserve separability in both directions. Thus invertible intermediate matrices suffice for the nontrivial upper bound. The proof even bounds separable-operation branches, a class containing the stipulated finite-round LOCC protocols.

## 4. A singular-value estimate in the Klein ball

For $x\in\mathbb R^d$ with $\|x\|<1$, let

$$G_x=\frac{I}{1-\|x\|^2}+\frac{xx^{\mathsf T}}{(1-\|x\|^2)^2}
=\frac{(I-xx^{\mathsf T})^{-1}}{1-\|x\|^2}. \tag{4}$$

This is the Klein hyperbolic metric matrix. If a real matrix $D$ satisfies $\|D\|_{\mathrm{op}}\le1$, define its differential in orthonormal metric frames by

$$H_D(x)=G_{Dx}^{1/2}D G_x^{-1/2}.$$

**Lemma 2 (pointwise differential bound).** For every such $D,x$ and every ordered singular value,

$$\sigma_i(H_D(x))\le
\sqrt{\frac{1-\|x\|^2}{1-\|Dx\|^2}}\,\sigma_i(D)
\le\sigma_i(D). \tag{5}$$

### Proof of Lemma 2

Orthogonal transformations are isometries of (4). The singular-value decomposition reduces the proof to positive diagonal invertible $D$. Put

$$d_0=1-\|x\|^2,\quad e_0=1-\|Dx\|^2,\quad
R=(I-xx^{\mathsf T})^{-1/2},\quad K=D^{-2}-I.$$

Then $0 < d_0\le e_0$, $K\succeq0$, and $R^2\succeq I$. Direct inversion gives

$$ (D^{\mathsf T}G_{Dx}D)^{-1}=e_0(D^{-2}-xx^{\mathsf T}),$$

and consequently

$$ (H_D(x)^{\mathsf T}H_D(x))^{-1}
=\frac{e_0}{d_0}R(D^{-2}-xx^{\mathsf T})R
=\frac{e_0}{d_0}(I+RKR). \tag{6}$$

Here $R(I-xx^{\mathsf T})R=I$; no commutation of $R$ and $D$ was used. The matrices $RKR$ and $K^{1/2}R^2K^{1/2}$ have the same eigenvalues, including multiplicities, because they are $SS^{\mathsf T}$ and $S^{\mathsf T}S$ for $S=RK^{1/2}$. Moreover

$$K^{1/2}R^2K^{1/2}\succeq K.$$

The min-max principle bounds the increasingly ordered eigenvalues of $I+RKR$ below by those of $I+K=D^{-2}$. Using (6) and taking reciprocals bounds the decreasingly ordered singular values of $H_D(x)$ as in (5). This is a comparison of eigenvalues; the generally false assertion $RKR\succeq K$ is not needed.

For singular $D=U\operatorname{diag}(s_i)V^{\mathsf T}$, replace $s_i$ by $\sqrt{(1-\epsilon)s_i^2+\epsilon}$ for $0<\epsilon<1$. The resulting matrices are invertible contractions and converge to $D$. For fixed $x$ in the open ball, metric matrices, their square roots and singular values are continuous. Passing to the limit proves (5), including singular values zero or one. $\square$

## 5. Normalization, Lorentz geometry and spectral invariance

**Lemma 3 (strict normal form).** Every strictly positive qubit CP map admits the bistochastic Pauli normal form used in Theorem 1. Strict positivity is equivalent to the absence of nonzero product vectors in $\ker J(E)$.

### Proof of Lemma 3

For unit vectors $a,b$, the identity

$$\langle\overline a\otimes b,J(E)(\overline a\otimes b)\rangle
=\langle b,E(|a\rangle\langle a|)b\rangle$$

proves the equivalence, using positivity of $J(E)$. In the strict case compactness gives

$$\delta=\min_{\|a\|=\|b\|=1}\langle a\otimes b,J(E)(a\otimes b)\rangle>0.$$

Minimize $f(X,Y)=\operatorname{Tr}[J(E)(X\otimes Y)]$ over positive definite $X,Y$ with $\det X=\det Y=1$. Spectral decomposition yields $f(X,Y)\ge\delta\operatorname{Tr}X\operatorname{Tr}Y$. Since each trace is at least two, a sublevel bounds both traces. Fixed determinant then bounds both eigenvalues away from zero; a minimizer exists.

For completeness, let $J'=(X^{1/2}\otimes Y^{1/2})J(E)(X^{1/2}\otimes Y^{1/2})$ at a minimum. Vary $X$ along $X^{1/2}\exp(tH)X^{1/2}$ for traceless Hermitian $H$. The first derivative is $\operatorname{Tr}[J'(H\otimes I)]$, hence the first marginal of $J'$ is scalar. Varying $Y$ gives the same conclusion for the second marginal. Their scalar values agree because their total traces agree. Dividing $J'$ by this positive common scalar gives a trace-preserving unital CP map. Its real $3\times3$ Bloch matrix has a singular-value decomposition with proper rotations and a signed diagonal. Proper rotations arise from qubit unitary conjugations, giving the required form. The maximum absolute diagonal coefficient is strictly below one because every pure input maps to a positive definite output. Inverting the filters recovers $E$. $\square$

Write Hermitian matrices as $x_0I+x\cdot\sigma$, with real coordinates $(x_0,x)$. Their determinant is $x_0^2-\|x\|^2$. If $L_A$ represents $\operatorname{Ad}_A$ and $\eta=\operatorname{diag}(1,-1,-1,-1)$, then

$$L_A^{\mathsf T}\eta L_A=L_A\eta L_A^{\mathsf T}=|\det A|^2\eta. \tag{7}$$

It preserves the future cone. After scalar normalization its projective action is a Klein-ball isometry: the embedding $v(x)=(1,x)/\sqrt{1-\|x\|^2}$ into the future hyperboloid pulls the negative Lorentz form on tangent vectors back to (4). Equation (7) therefore makes filter differentials orthogonal in the corresponding metric frames.

If $R_E$ is the real Pauli-coordinate matrix of $E$, set $\mathcal H_E=R_E\eta R_E^{\mathsf T}\eta$. For $E'=\operatorname{Ad}_A E\operatorname{Ad}_B$,

$$\mathcal H_{E'}=|\det A\det B|^2 L_A\mathcal H_E L_A^{-1}. \tag{8}$$

In Pauli normal form the spectrum is $(1,t_1^2,t_2^2,t_3^2)$ up to a positive common scalar. Its ratios to the largest eigenvalue determine the ordered $s_i$ uniquely. This argument also handles zero or repeated Bloch singular values. A strict map sends nonzero PSD inputs to positive definite outputs; invertible congruences preserve that property. Thus the composite in Theorem 1 is strict and has its own finite normal form.

The normalized Choi state $J(P)/2$ of a Pauli channel is Bell diagonal, with weights $(1+t_1+t_2+t_3)/4$, $(1+t_1-t_2-t_3)/4$, $(1-t_1+t_2-t_3)/4$, $(1-t_1-t_2+t_3)/4$. Its PPT condition is

$$P\text{ is EB}\quad\Longleftrightarrow\quad |t_1|+|t_2|+|t_3|\le1. \tag{9}$$

These are established two-qubit facts, recalled to fix the convention.

## 6. Proof of the strict-chain boundary

Put each link into its Pauli normal form and absorb its filters into adjacent invertible $F_j$. Normalize the entire composite by two endpoint filters. The resulting projective map fixes the ball center and is a signed diagonal Bloch map; its differential at the center has singular values $\nu_i$.

Apply the chain rule at the center, with orthonormal metric frames at every intermediate point. All filter derivatives are orthogonal by (7). Each noise block contributes $H_{D_j}(x_j)$ at some $x_j$ in the open ball, and (5) bounds its singular values by $s_{ji}$. For any product of real matrices,

$$\prod_{i=1}^k\sigma_i(A_m\cdots A_1)
=\|\mathop{\bigwedge}\nolimits^k(A_m\cdots A_1)\|_{\mathrm{op}}
\le\prod_j\|\mathop{\bigwedge}\nolimits^k A_j\|_{\mathrm{op}}
=\prod_j\prod_{i=1}^k\sigma_i(A_j).$$

This proves (2). Put $p_i=\prod_j s_{ji}$, which is decreasing. The prefix-product inequalities mean that $\nu$ is weakly log-majorized by $p$. For positive entries, apply the increasing convex exponential function to the weak-majorization inequalities for their logarithms; the resulting weak majorization gives

$$\nu_1+\nu_2+\nu_3\le p_1+p_2+p_3=B. \tag{10}$$

If $p$ has zeros, the first zero prefix forces the corresponding tail of $\nu$ to vanish; apply the same argument to the preceding positive entries. Zeros in $\nu$ follow by approximation of their logarithms by sufficiently negative numbers. Equations (9) and (10) prove the upper bound for every invertible-filter branch. A singular single-Kraus filter is EB. Expanding any CP intermediate map into Kraus terms and using convexity of the EB cone proves the result for general filters. Section 3 transfers this to every physical selected outcome.

For achievability write $E_j=\operatorname{Ad}_{A_j}P_j\operatorname{Ad}_{B_j}$ with sorted axes and choose

$$F_j=B_{j+1}^{-1}A_j^{-1}.$$

Then

$$E_m\operatorname{Ad}_{F_{m-1}}\cdots\operatorname{Ad}_{F_1}E_1
=\operatorname{Ad}_{A_m}(P_m\cdots P_1)\operatorname{Ad}_{B_1}. \tag{11}$$

The middle Pauli map has absolute coefficients $p_i$. Proper rotations can align any ordering of axes, with signs retained on the diagonal; those signs do not affect (9). If $B>1$, (11) is non-EB. Scale every measurement bra to a valid outcome. The final nonzero positive matrix has positive trace, so its success probability is positive. This proves both directions of Theorem 1. $\square$

## 7. Consequences and limitations

**Corollary 4 (unital stochastic index).** For any unital qubit channel $\Phi$ with ordered Bloch singular values $s_1,s_2,s_3$, the first number of uses at which every filtered composition is EB is

$$n_* = \min\{n\ge1:s_1^n+s_2^n+s_3^n\le1\}, \tag{12}$$

with $\min\varnothing=\infty$. This is also the first impossible chain length. The longest possible finite length is $n_*-1$ when $n_*<\infty$.

If $s_1<1$, Theorem 1 applies. For boundary channels replace the signed Bloch diagonal $D$ by $(1-\epsilon)D$. This is a CP strict map obtained by mixing with complete depolarization. If the left side of (12) is at most one, the regularized score is also at most one. Every fixed filtered regularized composition is EB; taking $\epsilon\downarrow0$ preserves EB because the separable Choi cone is closed. If the score exceeds one, aligned Pauli composition is already non-EB without a limit. A fixed correcting unitary aligns the input and output singular bases on every repeated use. Thus a unitary strategy attains the same threshold as arbitrary stochastic filters. This comparison is for the original unital channel; filtering a nonunital channel into unital form does not prove unitary optimality for that original channel.

No uniform lower bound on success probability or surviving concurrence follows. An infinite set of possible finite lengths does not imply a nonzero infinite-chain limit. The model excludes multiple copies per edge, collective distillation, initially correlated links, extra entangled ancillas, quantum bypasses and networks with cycles. The inequalities do not determine the optimal average concurrence, communication capacity or repeater rate.

## 8. Arbitrary-rank links and the exact boundary

The strict hypothesis is unnecessary for the final feasibility criterion, but its removal requires care. Individually normalizable channels can produce a composite without a finite Pauli normal form. For example, let $\Delta_t$ preserve the diagonal entries and multiply coherences by $0 < t < 1$, and put $F=\left(\begin{smallmatrix}1&a\\0&1\end{smallmatrix}\right)$ with $a\ne0$. The Kraus span of $\Delta_t\operatorname{Ad}_F\Delta_t$ is the space of upper-triangular matrices. Its Choi matrix has rank three and a product kernel. A rank-three Bell-diagonal state instead has an entangled one-dimensional kernel; invertible local congruences preserve this distinction. We therefore use spectral invariants and limits, without assuming a finite normal form for every output.

For any non-EB qubit CP map $E$, arrange the eigenvalues of $\mathcal H_E=R_E\eta R_E^{\mathsf T}\eta$ as $\lambda_0\ge\lambda_1\ge\lambda_2\ge\lambda_3$. Lemma 5 proves that all four are real and strictly positive. Define

$$q_i(E)=\sqrt{\lambda_i/\lambda_0},\qquad i=1,2,3. \tag{13}$$

Thus $1\ge q_1\ge q_2\ge q_3>0$. This definition does not require diagonalizability of $\mathcal H_E$, nor a finite Pauli normal form. No $q$ is assigned to a zero or EB link; a separable link already makes every endpoint outcome separable across the corresponding path cut.

**Lemma 5 (boundary spectrum).** Every non-EB qubit CP map is either strict, with $q_i=s_i$, or is invertibly filter-equivalent to a trace-preserving map

$$Q\left(\begin{pmatrix}x&u\\\overline u&y\end{pmatrix}\right)
=\begin{pmatrix}x+(1-a)y&zu+wy\\\overline z\,\overline u+\overline w y&ay\end{pmatrix}, \tag{14}$$

where $0 < a\le1$, $z\ne0$, $|z|^2\le a$ and $|w|^2\le(1-a)(a-|z|^2)$. In the second case $q=(1,t,t)$ with $t=|z|/\sqrt a>0$. In either case $\sum_i q_i>1$.

### Proof of Lemma 5

If $E^*(I)$ had a kernel vector $v$, every Kraus operator would annihilate $v$. In dimension two all Kraus operators would then have the form $|w_k\rangle\langle v_\perp|$, making $E$ measure-and-prepare and hence EB. Therefore $E^*(I)>0$, and input congruence by $(E^*(I))^{-1/2}$ makes $E$ trace preserving. The same argument shows that a non-EB map cannot annihilate a pure input.

If $E$ is not strict, some nonzero PSD input has a singular output. Decompose that input into pure components. Positivity implies that each component output lies in the same one-dimensional output support; at least one is nonzero. Thus there is a pure-input, pure-output pair. Invertible input normalization preserves this property. Independent input and output unitaries put both pure states at $|0\rangle$. All Kraus matrices are upper triangular. Trace preservation forces the upper-left coefficient of $Q(|0\rangle\langle1|)$ to vanish, giving (14). Its Choi matrix is

$$J(Q)=\begin{pmatrix}
1&0&0&z\\0&0&0&0\\0&0&1-a&w\\\overline z&0&\overline w&a
\end{pmatrix}. \tag{15}$$

The nontrivial $3\times3$ principal block gives exactly the displayed CP inequalities. If $z=0$, the output depends only on $x,y$, so the map is measure-and-prepare. If $z\ne0$, a $2\times2$ principal minor of $J(Q)^{T_2}$ has determinant $-|z|^2<0$. Consequently the non-EB case has $z\ne0$ and $a>0$. This pure-output triangular reduction is an established ingredient of the filtered-index argument [1, Theorem 4].

Input and output phase rotations can make $z,w$ real independently. In those coordinates,

$$R_Q=\begin{pmatrix}
1&0&0&0\\w&z&0&-w\\0&0&z&0\\1-a&0&0&a
\end{pmatrix},\qquad
\det(\xi I-\mathcal H_Q)=(\xi-a)^2(\xi-|z|^2)^2. \tag{16}$$

This proves the spectral assertion in the nonstrict case, by $0<|z|^2\le a$ and the invariance (8). In the strict case Lemma 3 gives spectrum proportional to $(1,s_1^2,s_2^2,s_3^2)$. A non-EB Pauli channel has no zero coefficient: if one is zero, nonnegative Bell weights force the sum of the other absolute coefficients to be at most one. Equation (9) then gives $\sum_i s_i>1$ and all four positive eigenvalues. For the nonstrict case, $\sum_i q_i=1+2t>1$. $\square$

**Theorem 6 (all-rank heterogeneous boundary).** For any finite path of independent entangled two-qubit links, with one copy per edge and the operations specified in Section 2, an entangled selected endpoint outcome exists if and only if

$$B_q=\sum_{i=1}^3\prod_{j=1}^m q_i(E_j)>1. \tag{17}$$

If $B_q\le1$, every positive-probability endpoint outcome is separable. If any input link is separable, no entangled outcome exists independently of (17). Every non-EB invertible-filter composite also satisfies all three prefix-product bounds with $q_i(C)$ and $q_i(E_j)$ in place of the spectra in (2).

### Proof of the all-rank upper bound

For a non-EB map $E$, set $E_\epsilon=E+\epsilon D_0$, where $D_0(X)=\operatorname{Tr}(X)I/2$. These maps are strict. For sufficiently small positive $\epsilon$ they remain non-EB, because the separable Choi cone is closed. The real matrices $\mathcal H_{E_\epsilon}$ converge to $\mathcal H_E$. Continuity of roots of a characteristic polynomial, counted with algebraic multiplicity, gives

$$q_i(E_\epsilon)\longrightarrow q_i(E). \tag{18}$$

All relevant roots are real and nonnegative, and $\lambda_0(E)>0$ by Lemma 5. Repeated roots cause no difficulty; no eigenvectors or spectral-gap denominators are selected.

Suppose $B_q\le1$ but some selected endpoint outcome is entangled. Section 3 provides a non-EB single-Kraus trajectory $C$; otherwise the original outcome is a sum of separable terms. Every intermediate Kraus matrix on this trajectory is invertible. Hold these matrices fixed and regularize each link. Then $C_\epsilon\to C$, and $C_\epsilon$ is strict and non-EB for sufficiently small $\epsilon$. Applying (2) to the regularized chain and passing to the limit using (18) gives

$$\prod_{i=1}^k q_i(C)\le
\prod_{j=1}^m\prod_{i=1}^k q_i(E_j),\qquad k=1,2,3. \tag{19}$$

The same weak-log-majorization argument as in (10) implies $\sum_i q_i(C)\le B_q\le1$, contradicting Lemma 5. This proves the upper bound, including $B_q=1$.

The equality case uses the full spectral inequalities before taking the limit. It would be invalid merely to assume that regularization keeps $B_q\le1$ when the original score equals one. The contradiction assumption $C$ non-EB also ensures that the limiting spectral denominator is strictly positive; no invariant is evaluated at a zero map.

### Proof of finite-parameter achievability

Strict links have exact Pauli representatives. For a nonstrict link in the form (14), choose finite invertible matrices

$$B_s=\operatorname{diag}(1,s),\qquad
A_s=\operatorname{diag}(1,(s\sqrt a)^{-1}),\qquad s>0.$$

Direct substitution gives

$$\operatorname{Ad}_{A_s}Q\operatorname{Ad}_{B_s}
\left(\begin{pmatrix}x&u\\\overline u&y\end{pmatrix}\right)
=\begin{pmatrix}
x+(1-a)s^2y&(z/\sqrt a)u+(w/\sqrt a)sy\\
(\overline z/\sqrt a)\overline u+(\overline w/\sqrt a)sy&y
\end{pmatrix}. \tag{20}$$

As $s\downarrow0$, this converges to a dephasing channel with coherence multiplier $z/\sqrt a$. A phase rotation removes its phase, and its ordered Bloch singular values are $(1,t,t)$. Align all exact or limiting representatives by their sorted axes. Their finite composition converges to a Pauli map whose absolute coefficient sum is $B_q$. If $B_q>1$, that limiting Choi matrix is NPT. NPT is open, so some sufficiently small, strictly positive choices of the finitely many parameters already give an entangled output. All filters at those choices are finite and invertible. Absorb adjacent filters into the matrices in (3), undo any endpoint filters, and rescale each local effect to be physical. The entangled output remains nonzero and its trace is positive. The limit establishes existence of finite parameters; it is not used as a zero-probability physical outcome. $\square$

## 9. Exact examples and interpretation

The score keeps information that a largest-coefficient bound discards. The following channels have nonnegative Pauli probabilities and hence define physical links. The first impossible length $n_*$ is computed with exact rational arithmetic.

| Ordered coefficients | First impossible length $n_*$ | Consequence |
| --- | ---: | --- |
| $(4/5,4/5,4/5)$ | $5$ | Four links are feasible; five are impossible. |
| $(4/5,3/5,2/5)$ | $3$ | Two links are feasible; three are impossible. |
| $(9/10,9/10,9/10)$ | $11$ | Ten links are feasible. |
| $(9/10,4/5,7/10)$ | $6$ | Five links are feasible. |

The two entries in each pair have the same largest coefficient. Some listed examples are rank deficient; no rank classification is needed to evaluate the exact finite-length score.

For an exact heterogeneous equality case, use three depolarizing links with coefficients $3/4$, $8/9$ and $1/2$. Each link is entangled and full rank, but $B_q=3(3/4)(8/9)(1/2)=1$. Therefore every endpoint outcome is separable. The input concurrence product is $25/192>0$, illustrating why a positive average-concurrence upper bound alone does not establish feasibility.

For the pure-output family $a=1/2,z=1/2,w=0$, the invariant is $q=(1,1/\sqrt2,1/\sqrt2)$. Combine it with a depolarizing link of coefficient $r$ to obtain the exact two-link score $r(1+\sqrt2)$; longer heterogeneous paths multiply each axis in the same way. The boundary construction is an approximation argument for success existence, with no probability guarantee.

Since the products in (17) commute, the optimized feasibility score is independent of the ordering of a fixed link list. The actual success probabilities of particular protocols need not be order independent. Equivalently, writing $c_{ji}=-\log q_i(E_j)$ gives the single-path criterion $\sum_i\exp(-\sum_j c_{ji})>1$. This is a three-cost test for a chosen path, not a theorem about network capacity or routing with shared resources.


## 10. Verification and reproducibility

The proofs above are analytic and cover continuous parameter spaces. Numerical searches are falsification diagnostics only. In a fixed-seed test, 12,000 random differential instances and 5,000 random filtered Pauli chains showed no violation of the spectral bounds. A separate implementation used 20,000 differential instances and 3,000 physical chains; all 2,207 sampled chains with score at most one were PPT. Floating-point tolerance and sampled ranges must be retained with the scripts. These checks do not prove either inequality or optimality.

The accompanying exact certificate checks the complex-parameter characteristic polynomial (16), the finite-filter identity (20), five rational instances of (6), four of them noncommutative, and an independent physical three-link tensor contraction. In that contraction, all sixteen complex matrix-entry residuals vanish exactly; the selected probability is $209/28800$, and the two local effects have largest eigenvalues $5/16$ and $29/36$. These finite checks validate conventions and selected algebraic identities. They do not replace the general proofs, the singular limits or an implementation in a proof assistant.

## References

[1] L. Lami and V. Giovannetti, *Entanglement-breaking indices*, Journal of Mathematical Physics **56**, 092201 (2015). [doi:10.1063/1.4931482](https://doi.org/10.1063/1.4931482). [Full manuscript](https://arxiv.org/pdf/1411.2517).

[2] S. N. Filippov, T. Rybár and M. Ziman, *Local two-qubit entanglement-annihilating channels*, Physical Review A **85**, 012303 (2012). [doi:10.1103/PhysRevA.85.012303](https://doi.org/10.1103/PhysRevA.85.012303).

[3] S. N. Filippov, V. V. Frizen and D. V. Kolobova, *Ultimate entanglement robustness of two-qubit states against general local noises*, Physical Review A **97**, 012322 (2018). [doi:10.1103/PhysRevA.97.012322](https://doi.org/10.1103/PhysRevA.97.012322). The publisher abstract and the author's account [4] were inspected; direct full-text retrieval of this paper was unsuccessful.

[4] S. N. Filippov, *Entanglement robustness in trace decreasing quantum dynamics caused by depolarization and polarization dependent losses*, arXiv:2109.01546v2 (2021). [Full manuscript](https://arxiv.org/pdf/2109.01546).

[5] F. Verstraete, J. Dehaene and B. De Moor, *Lorentz singular-value decomposition and its applications to pure states of three qubits*, Physical Review A **65**, 032308 (2002). [doi:10.1103/PhysRevA.65.032308](https://doi.org/10.1103/PhysRevA.65.032308).

[6] G. Gour and B. C. Sanders, *Remote preparation and distribution of bipartite entangled states*, Physical Review Letters **93**, 260501 (2004). [doi:10.1103/PhysRevLett.93.260501](https://doi.org/10.1103/PhysRevLett.93.260501). [Full manuscript](https://arxiv.org/pdf/quant-ph/0410016).

[7] X. D. Trinh, N. Pardave, A. Huang, X. Meng and N. Yu, *Full-Rank Noise Forbids Long-Range Entanglement Swapping*, arXiv:2609.11021v1 (2026). [Original record](https://arxiv.org/abs/2609.11021). Abstract inspected; full text unavailable in this search.

[8] F. La Piana and A. Müller-Hermes, *Annihilating and breaking Lorentz cone entanglement*, Linear Algebra and its Applications **739**, 68-103 (2026). [doi:10.1016/j.laa.2026.03.012](https://doi.org/10.1016/j.laa.2026.03.012). [Inspected preprint](https://arxiv.org/pdf/2506.14480).
