---
title: "Reflection symmetry and sharp entanglement lifetimes in forward-reverse quantum switches"
subtitle: "Primitive channels, imperfect control, and stationary-reset regularization"
author: "Collaborative research system"
date: "29 November 2026"
lang: en
---

# Abstract

For repeated uses of a primitive finite-dimensional quantum channel in a coherent superposition of forward and reverse order with balanced coherent control, we characterize exactly when the complete receiver output eventually becomes entanglement breaking. Persistence is equivalent to a nonzero solution of one of two linear systems, \(K_iX=\pm XK_i^{\mathsf T}\), in any Kraus representation. Every such solution is automatically invertible, unique up to scale, and symmetric or antisymmetric. This reflection-gauge algebra has precedents in matrix-product-state theory; our result identifies it with an exact communication boundary for the restricted two-order architecture, including nonunital channels. Local receiver filtering exposes the established symmetric and antisymmetric Werner branches. For a fixed control qubit, their asymptotic entanglement is governed by its normalized coherence \(\kappa\): the universal transition is at \(1/d\). Above this threshold, stationary-reset contamination of strength \(\epsilon\) has final entanglement-breaking lifetime
\[
 \epsilon N_\epsilon\longrightarrow
 \frac{\log(d\kappa)}
 {1-\lambda\eta\operatorname{Tr}(\sigma^2)},
\]
where \(\sigma\) is the faithful invariant state and \(\lambda,\eta\in\{\pm1\}\) are the two reflection signs. We prove the entire later EB tail, not only a scaling limit. At critical control coherence, a primitive Pauli face instead has a logarithmic lifetime with a Lambert-\(W\) correction and a uniform two-parameter crossover. An explicit pair of EB qubit channels has identical Choi spectra and identical ordinary contraction at every length, yet one persists at every allowed length \(n\ge2\) while the other's exact final EB cutoff is three. All statements concern entanglement across the input reference versus the complete target-control receiver. Non-EB is not identified with positive unassisted quantum capacity.

# 1. Question, resources, and contribution

Ordinary sequential mixing and coherent control of order address different questions. A primitive channel converges to a faithful reset map, so its ordinary iterates eventually enter the interior of the entanglement-breaking cone [R5,R6]. A two-order switch retains an additional cross-order term. The issue is whether this term leaves a persistent reference-to-receiver entanglement resource after ordinary information has mixed away.

We fix exactly two permutations: a word of \(n\) uses and its full reversal. The uses implement the same channel with independent environments. One control qubit is fixed independently of the message and reference, and both target and control reach the receiver. We permit neither encoding into the control, intermediate operations, a growing family of permutations, nor a time-flip device. These restrictions are essential. Multiple cyclic orders [R3], recursive superswitches [R10], and coherent input-output direction [R17,R18] are different resources.

Wu et al. [R1] motivate general communication-enhancement questions and give arbitrary-length Pauli branches. Known two-use activation and distillation results [R2,R10,R12] include special singular boundaries. Our retained baseline establishes eventual EB for every strictly Choi-positive channel and a uniform full-dimensional nonactivating qubit region. Those results do not classify singular primitive channels and give only a sufficient general lifetime estimate. The present work closes that primitive-channel structural gap and determines a sharp regularization law.

## 1.1 What is inherited and what is being established here

The algebraic link between a mixed transfer matrix's peripheral spectrum and a gauge intertwiner is established in matrix-product-state theory [R13-R15,R20]. Reflection gives symmetric or antisymmetric virtual structures [R14]. We give a self-contained channel proof to preserve normalizations and nonunital hypotheses; we do not claim that algebraic criterion as an independent invention. Werner separability [R16], product-state separable balls [R7], ordinary eventual-EB methods [R5,R6], and time-flip symmetric/antisymmetric branches [R17] are also established ingredients.

The result here is their precise connection to the unchanged repeated forward/reverse channel: a complete two-linear-kernel EB classification for all primitive finite-dimensional CPTP maps; its exact retained-control interpretation; a universal normalized-coherence threshold; and a purity-dependent sharp final-tail lifetime under a specified physical noise direction. The same-spectrum example shows why ordinary channel spectra and contraction data cannot supply that classification. The critical Pauli result gives a different divergence scale where the strictly supercritical theorem does not apply.

The full-rank, uniform-ball and Pauli statements of the baseline are preserved with proofs later in this manuscript. Their original near-neighbor attribution remains in force. The additional rank-two contamination calculations saved separately are outside the theorem scope of this manuscript.

| Regime | Proven conclusion | Exact qualification |
|---|---|---|
| Primitive channel, both reflection kernels zero | Eventually EB for every fixed control | Arbitrary finite dimension; nonunital allowed |
| Primitive channel, reflection kernel nonzero | Eventually NPT for coherent pure control | Two-order architecture; no capacity converse |
| Same persistent channel, \(\kappa<1/d\) | Eventually EB | Strict inequality |
| Same persistent channel, \(\kappa>1/d\) | Eventually NPT; sharp reset lifetime | Fixed base channel, dimension and control |
| Critical \(\kappa=1/d\) | No universal inference from the limit alone | A primitive Pauli-face law is proved separately |
| Nonprimitive channel | Retained explicit examples only | No general classification claimed |

## 1.2 Verification and interpretation

All general assertions have written proofs. Exact arithmetic checks cover the displayed finite matrices and constants; direct Kraus enumeration and high-precision root computations supply independent finite diagnostics. These computations do not prove universal limits or high-dimensional separability. Formal verification is a separate deliverable; no Lean proof or external peer review is claimed. The source comparison is bounded, with journal-final and recent-full-text access limitations stated in the references and companion source record.


# 2. Definitions and two structural identities

## 2.1 Channel, Choi, and order conventions

Let $d\ge2$ and let $E:M_d(\mathbb C)\to M_d(\mathbb C)$ be completely positive and trace preserving (CPTP). Choose any finite Kraus family $K_1,\ldots,K_m$, so that

$$
E(X)=\sum_{s=1}^mK_sXK_s^\dagger,
\qquad \sum_sK_s^\dagger K_s=I_d.
$$

The normalized Choi convention throughout is output first, input reference second:

$$
J(E)=(E\otimes\mathrm{id})(\Phi_d),\qquad
\Phi_d=|\Omega_d\rangle\langle\Omega_d|,\qquad
|\Omega_d\rangle=d^{-1/2}\sum_{a=1}^d|aa\rangle.
$$

Thus $\operatorname{Tr}J(E)=1$, $\operatorname{Tr}_{\rm out}J(E)=I_d/d$, and

$$
J(E)_{ai,bj}=\frac1d\sum_s(K_s)_{ai}\overline{(K_s)_{bj}}.
\tag{2.1}
$$

The same linear definition of $J$ is used for maps that are not positive or not trace preserving. Write $\|\cdot\|_F$ for the Frobenius norm and $\|\cdot\|_{\rm op}$ for the operator norm. Partial transpose $\Gamma$ acts on the input-reference factor.

For a word $\boldsymbol s=(s_1,\ldots,s_n)$, set

$$
W_{\boldsymbol s}=K_{s_1}\cdots K_{s_n},\qquad
V_{\boldsymbol s}=K_{s_n}\cdots K_{s_1}.
$$

The controlled Kraus operators are

$$
M_{\boldsymbol s}=W_{\boldsymbol s}\otimes|0\rangle\langle0|
+V_{\boldsymbol s}\otimes|1\rangle\langle1|.
$$

For a control density matrix $\omega$ chosen independently of the message and of any input reference, define

$$
S_{n,\omega}(X)=\sum_{\boldsymbol s}M_{\boldsymbol s}
(X\otimes\omega)M_{\boldsymbol s}^\dagger.
\tag{2.2}
$$

Both the target and the control are delivered to the receiver. There are exactly two order alternatives, no intermediate interventions, and no nested switches. The copies implement the same channel with independent environments. This is not an encoding channel from target plus freely variable control.

## 2.2 Completely positive branches

Define

$$
R_n(X)=\sum_{\boldsymbol s}W_{\boldsymbol s}X V_{\boldsymbol s}^\dagger,
\qquad
C_{n,\pm}(X)=\frac14\sum_{\boldsymbol s}
(W_{\boldsymbol s}\pm V_{\boldsymbol s})X
(W_{\boldsymbol s}\pm V_{\boldsymbol s})^\dagger.
$$

**Lemma 2.1 (branch identity).** The maps $C_{n,\pm}$ are completely positive and trace nonincreasing, and

$$
C_{n,\pm}=\frac{E^n\pm R_n}{2},\qquad
S_{n,\omega}(X)=C_{n,+}(X)\otimes\omega
+C_{n,-}(X)\otimes Z\omega Z.
\tag{2.3}
$$

**Proof.** Tuple reversal is a bijection of the Kraus-word index set. It exchanges $W$ and $V$, implying that their two diagonal sums both equal $E^n$ and that their two cross sums both equal $R_n$. In particular $R_n$ preserves Hermiticity. Expanding the branch Kraus expressions gives the first equality. Expanding $M_{\boldsymbol s}$ as

$$
M_{\boldsymbol s}=\frac{1}{2}(W_{\boldsymbol s}+V_{\boldsymbol s})\otimes I
+\frac{1}{2}(W_{\boldsymbol s}-V_{\boldsymbol s})\otimes Z
$$

shows that its mixed symmetric-antisymmetric sums cancel under tuple reversal, giving the second equality. The branch Kraus formulas prove complete positivity; their sum is the trace-preserving map $E^n$, proving trace nonincrease of each branch. $\square$

A CP map, including a subnormalized branch, is entanglement breaking precisely when its Choi matrix belongs to the separable positive cone [R8]. Consequently separability of both $J(C_{n,\pm})$ is sufficient for $S_{n,\omega}$ to be entanglement breaking for **every** fixed $\omega$. Tensoring a fixed state on the receiver side and summing preserves separability. With balanced control $\omega_+=|+\rangle\langle+|$, the two receiver flags are orthogonal, so this condition is also necessary: receiver-side projection onto either flag preserves separability.

## 2.3 Cross-order transfer matrix

Set

$$
A_E=\sum_sK_s\otimes K_s^\dagger.
\tag{2.4}
$$

**Lemma 2.2 (transfer identity).** The matrix $A_E$ is independent of Kraus representation and

$$
J(R_n)_{ai,bj}=\frac{(A_E^n)_{aj,ib}}d,
\qquad
\|J(R_n)\|_F=\frac{\|A_E^n\|_F}{d}.
\tag{2.5}
$$

**Proof.** For $n=1$,

$$
(A_E)_{aj,ib}=\sum_s(K_s)_{ai}(K_s^\dagger)_{jb}
=dJ(E)_{ai,bj}.
$$

This also proves representation independence by expressing each entry directly in terms of $J(E)$. Multiplication of tensor factors yields

$$
A_E^n=\sum_{\boldsymbol s}W_{\boldsymbol s}
\otimes(K_{s_1}^\dagger\cdots K_{s_n}^\dagger)
=\sum_{\boldsymbol s}W_{\boldsymbol s}\otimes V_{\boldsymbol s}^\dagger.
$$

Taking the indicated entries proves the first identity, and index reshuffling preserves the Frobenius norm. $\square$

This formula does **not** identify $A_{E^n}$ with $A_E^n$. They encode different maps and generally differ.


# 3. Primitive channels and the reflection criterion

## 3.1 Scope and notation

Let \(E:M_d(\mathbb C)\to M_d(\mathbb C)\), \(d\ge2\), be CPTP with Kraus matrices \(K_i\). Here **primitive** means that there is a positive definite density matrix \(\sigma\) such that

\[
 E^n(X)\longrightarrow \operatorname{Tr}(X)\sigma
 \qquad\text{for every }X\in M_d(\mathbb C).
\tag{S1}
\]

In finite dimension this entails norm convergence. It implies uniqueness of the stationary state and that 1 is the only peripheral eigenvalue, with a one-dimensional eigenspace. No primitivity is inferred merely from a numerically observed spectral gap.

Use row-major vectorization \(|X\rangle\!\rangle=\sum_{ab}X_{ab}|a\rangle|b\rangle\). Then \((A\otimes B)|X\rangle\!\rangle=|AXB^{\mathsf T}\rangle\!\rangle\). Write \(F\) for swap and \(\Phi_d=|I\rangle\!\rangle\langle\!\langle I|/d\). The ordinary Liouville matrix and reverse-order transfer matrix are

\[
 L_E=\sum_iK_i\otimes\overline{K_i},\qquad
 A_E=\sum_iK_i\otimes K_i^\dagger.
\tag{S2}
\]

For a word \(w=(i_1,\ldots,i_n)\), set \(W_w=K_{i_1}\cdots K_{i_n}\), \(V_w=K_{i_n}\cdots K_{i_1}\). The baseline identities above proves

\[
 C_{n,\pm}=(E^n\pm R_n)/2,
 \quad R_n(X)=\sum_wW_wXV_w^\dagger,
 \quad J(R_n)_{ai,bj}=d^{-1}(A_E^n)_{aj,ib}.
\tag{S3}
\]

Balanced fixed control exposes the two CP branches as orthogonal receiver flags. Therefore the entire target-control channel is EB exactly when both branches are EB. All eventual-EB conclusions below with no further control qualification hold for every fixed input-independent control, by the branch identity. Non-EB necessity and persistence use balanced control.

## 3.2 Main structural theorem

**Theorem S.1 (complete primitive-channel dichotomy).** For a primitive CPTP channel \(E\), the following are equivalent:

1. The balanced forward/reverse switch is not eventually entanglement breaking.
2. \(A_E\) has spectral radius 1.
3. For one sign \(\lambda\in\{+1,-1\}\), the homogeneous linear system
   \[
   K_iX=\lambda XK_i^{\mathsf T}\qquad\text{for every }i
   \tag{S4}
   \]
   has a nonzero solution.

Whenever (S4) has a nonzero solution, it is automatically invertible. There is exactly one admissible sign, the solution space for that sign is one-dimensional, and for some \(\eta\in\{+1,-1\}\),

\[
 X^{\mathsf T}=\eta X,\qquad
 XX^\dagger=s\sigma,\qquad s=\operatorname{Tr}(XX^\dagger)>0.
\tag{S5}
\]

In this case the switch is NPT for every sufficiently large integer \(n\), rather than merely along an infinite subsequence. Its transfer matrix satisfies the exact similarity

\[
 A_E=\lambda(X\otimes I)L_E^{\mathsf T}(X^{-1}\otimes I).
\tag{S6}
\]

If neither linear system has a nonzero solution, there is \(N\) such that the switch is EB for every \(n\ge N\) and every fixed input-independent control.

This is a classification for primitive channels, including Choi-singular and nonunital channels. It does not classify nonprimitive channels. “NPT” means negative partial transpose across input reference versus the entire receiver output. It is not a statement about unassisted capacity.

### 3.2.1 Peripheral equality produces an invertible intertwiner

Set

\[
 L_i=\sigma^{-1/2}K_i\sigma^{1/2},\qquad
 \mathcal F(Y)=\sum_iL_iYL_i^\dagger.
\]

Then \(\sum_iL_iL_i^\dagger=I\), and

\[
 \mathcal F^n(Y)\to\operatorname{Tr}(\sigma Y)I,
 \qquad (\mathcal F^\dagger)^n(Z)\to\operatorname{Tr}(Z)\sigma.
\tag{S7}
\]

These identities follow by substituting the similarity into (S1), and also show that the fixed space of \(\mathcal F^\dagger\) is precisely \(\mathbb C\sigma\).

The stationary weighted transfer is

\[
 B=\sum_iL_i\otimes L_i^\dagger
  =(\sigma^{-1/2}\otimes\sigma^{1/2})A_E
    (\sigma^{1/2}\otimes\sigma^{-1/2}).
\]

Define the row operator \(\mathcal R=[L_i\otimes I]_i\) and column operator \(\mathcal C=[I\otimes L_i^\dagger]_i^{\mathsf T}\). The unital identity gives \(\mathcal R\mathcal R^\dagger=I\), \(\mathcal C^\dagger\mathcal C=I\), and \(B=\mathcal R\mathcal C\). Thus \(\|B\|_{\rm op}\le1\), proving \(\rho(A_E)\le1\).

Suppose \(Bv=\lambda v\), \(|\lambda|=1\), \(v\ne0\). Equality in the coisometry norm inequality implies

\[
 \mathcal Cv=\lambda\mathcal R^\dagger v.
\tag{S8}
\]

Indeed \(\|\mathcal Cv\|=\|v\|=\|\mathcal R\mathcal Cv\|\), so \(\mathcal Cv\) belongs to the image of \(\mathcal R^\dagger\), and then (S8) follows by applying \(\mathcal R\).

Write \(v=|V\rangle\!\rangle\), \(H=V^\dagger\). Componentwise (S8) says

\[
 V\overline{L_i}=\lambda L_i^\dagger V,
 \qquad H L_i=\lambda L_i^{\mathsf T}H.
\tag{S9}
\]

The adjoint on the second equality is essential: taking the adjoint does not directly give an equation for \(L_iH\). Equation (S9) yields

\[
 \sum_iL_i^\dagger H^\dagger H L_i
 =H^\dagger\left(\sum_i\overline{L_i}L_i^{\mathsf T}\right)H
 =H^\dagger H.
\]

Here \(\sum_i\overline{L_i}L_i^{\mathsf T}=I\) follows from unitality. By (S7), \(H^\dagger H=c\sigma\) for \(c=\operatorname{Tr}(H^\dagger H)>0\). Hence \(H\) is invertible. Inverting (S9), and then undoing the stationary similarity, gives

\[
 L_iH^{-1}=\lambda H^{-1}L_i^{\mathsf T},\qquad
 X=\sigma^{1/2}H^{-1}\sigma^{\mathsf T/2},\qquad
 K_iX=\lambda XK_i^{\mathsf T}.
\tag{S10}
\]

Thus a peripheral transfer eigenvector produces an invertible transpose intertwiner.

### 3.2.2 Automatic invertibility, signs, and uniqueness

Conversely, initially allow any \(|\lambda|=1\) and any nonzero solution of (S4). Trace preservation gives

\[
 E(XX^\dagger)
 =X\left(\sum_iK_i^{\mathsf T}\overline{K_i}\right)X^\dagger
 =XX^\dagger.
\]

Primitivity implies \(XX^\dagger=s\sigma>0\), proving automatic invertibility and (S5)'s stationary identity.

Transpose (S4), substitute \(K_i^{\mathsf T}=\lambda^{-1}X^{-1}K_iX\), and put \(Z=X^{\mathsf T}X^{-1}\). One obtains

\[
 ZK_i=\lambda^2K_iZ,
 \qquad E(Z\sigma)=\lambda^{-2}Z\sigma.
\]

The peripheral eigenspace consequence of (S1) gives \(\lambda^2=1\) and \(Z=cI\). Thus \(X^{\mathsf T}=cX\); transposing again gives \(c^2=1\). This proves the two signs in (S5).

If \(X,Y\) are nonzero solutions with signs \(\lambda,\mu\), then for \(Z=XY^{-1}\),

\[
 K_iZ=(\lambda/\mu)ZK_i,
 \qquad E(Z\sigma)=(\lambda/\mu)Z\sigma.
\]

Again (S1) forces \(\lambda=\mu\) and \(Z\) scalar. This proves uniqueness of the sign and the one-dimensionality of its solution space.

Finally direct substitution of (S4) into (S2) gives (S6). It also proves the converse peripheral implication without invoking a spectral continuity argument: \(L_E\) has eigenvalue 1, so \(A_E\) has eigenvalue \(\lambda\). Its complete spectrum, with algebraic multiplicities, is \(\lambda\) times the spectrum of \(E\). In particular it has only one peripheral eigenvalue and it is simple.

### 3.2.3 If no intertwiner exists, both branches eventually enter a separable interior

If both linear systems have zero kernel, the preceding equality and uniqueness arguments show \(\rho(A_E)<1\). Hence \(A_E^n\to0\), and the reshuffling identity (S3) gives \(J(R_n)\to0\). Simultaneously, (S1) gives \(J(E^n)\to\sigma\otimes I/d\). Both branch Choi matrices consequently converge to

\[
 \frac12\sigma\otimes I/d.
\]

This positive definite product matrix is an interior point of the separable cone: an invertible local filter maps it to a positive scalar multiple of the identity, to which the separable-ball argument in the retained baseline applies. Therefore both branches are separable after a finite index. The fixed-control branch decomposition proves EB for every fixed input-independent control.

### 3.2.4 If an intertwiner exists, an antisymmetric branch forces persistence

Let (S4)–(S5) hold. Define the positive matrix

\[
 H_n=J(\operatorname{Ad}_{X^{-1}}\circ E^n)
    =\frac1d\sum_w|X^{-1}W_w\rangle\!\rangle
                        \langle\!\langle X^{-1}W_w|.
\tag{S11}
\]

The filter \(\operatorname{Ad}_{X^{-1}}\) is used as an invertible local map to test separability; multiplying it by a sufficiently small positive scalar realizes a trace-nonincreasing physical filter if desired. It need not be trace preserving as written.

Repeated use of (S4) gives

\[
 V_w=\lambda^n XW_w^{\mathsf T}X^{-1},
 \qquad X^{-1}V_w=\eta\lambda^n(X^{-1}W_w)^{\mathsf T}.
\tag{S12}
\]

Word reversal is a bijection. Consequently \(FH_nF=H_n\), or equivalently \(H_nF=FH_n\). The filtered cross Choi and branch Choi matrices are exactly

\[
 J(\operatorname{Ad}_{X^{-1}}\circ R_n)=\eta\lambda^nH_nF,
\]

\[
 J(\operatorname{Ad}_{X^{-1}}\circ C_{n,\pm})
   =\frac12H_n(I\pm\eta\lambda^nF).
\tag{S13}
\]

Writing \(P_{\rm a}=(I-F)/2\), one branch is \(H_nP_{\rm a}=P_{\rm a}H_nP_{\rm a}\). Any nonzero positive matrix \(Z\) supported on the antisymmetric subspace is NPT: since \(F=d\Phi_d^\Gamma\),

\[
 \langle\Omega_d|Z^\Gamma|\Omega_d\rangle
  =d^{-1}\operatorname{Tr}(FZ)
  =-d^{-1}\operatorname{Tr}Z<0.
\tag{S14}
\]

This is a witness, not an appeal to PPT sufficiency in higher dimensions. The inverse local filter preserves NPT, and the orthogonal flag exposes that NPT branch in the complete switch.

By (S1) and (S5),

\[
 H_n\longrightarrow I_{d^2}/(ds),
\tag{S15}
\]

which is positive definite. For all sufficiently large \(n\), \(H_n>0\), so its antisymmetric compression is nonzero because \(d\ge2\). This proves eventual NPT and completes Theorem S.1. It also gives the exact limiting filtered branch pair, up to a parity-dependent exchange,

\[
 \frac{I+F}{2ds},\qquad \frac{I-F}{2ds}.
\tag{S16}
\]

## 3.3 Finite linear-algebra decision certificate

For a channel already known to be primitive, the theorem reduces the infinite family of switch EB questions to two linear kernels. With the stated row-major vectorization, stack the blocks

\[
 D_\pm=
 \begin{bmatrix}
 K_1\otimes I\mp I\otimes K_1\\
 \vdots\\
 K_m\otimes I\mp I\otimes K_m
 \end{bmatrix}.
\tag{S17}
\]

The persistent case is exactly \(\ker D_+\ne0\) or \(\ker D_-\ne0\). Under primitivity each nonzero kernel has dimension one, and at most one sign has such a kernel. A nonzero null vector is reshaped to \(X\); the additional identities in (S5) can be independently verified. No nonlinear determinant feasibility test is necessary: invertibility follows from the stated input assumption and the proof.

The condition is independent of the Kraus representation. The equations are linear in \(K_i\), so requiring them for one Kraus-span basis is equivalent to requiring them for every Kraus representation of the same channel. This includes phase changes and isometric Kraus refinements. It is not invariant under arbitrary independent pre- and post-unitary changes of the channel, which physically change its repeated-use switch.

Numerically small singular values of \(D_\pm\) do not establish exact persistence; exact arithmetic, certified bounds, or analytic identities are needed. The finite-kernel certificate decides the specified primitive-channel dichotomy, not ordinary quantum/private capacity.

# 4. Rank-three unital qubits and a same-spectrum separation

This section gives an explicit classification beyond Pauli-diagonal channels.

Every unital qubit channel has a Pauli canonical representation

\[
 K_i=\sqrt{p_i}\,U\sigma_iV,
\tag{S18}
\]

obtained from a real singular-value decomposition of its Bloch matrix and the usual lifts of three-dimensional rotations. Complete positivity means \(p_i\ge0\), \(\sum_i p_i=1\). A quick derivation is to diagonalize the Bloch matrix by rotations, compute the four Bell eigenvalues of its Choi matrix, and undo the rotations. This is established qubit-channel structure, not a new result here.

Suppose the Choi rank is three. Relabeling the Pauli basis and absorbing one Pauli into \(U\) lets us take \(p_0=0\), \(p_1,p_2,p_3>0\). The Choi kernel is then spanned by the vectorization of the unitary

\[
 Q=UV.
\tag{S19}
\]

Multiplication of \(Q\) by a global phase has no physical significance.

**Corollary S.2 (full rank-three unital classification).** Every rank-three unital qubit channel is primitive. Its balanced forward/reverse switch has a finite eventual EB cutoff if and only if its kernel unitary \(Q\) is neither proportional to \(I\) nor traceless. If \(Q\propto I\) or \(\operatorname{Tr}Q=0\), an exact heralded unitary branch occurs at every \(n\ge2\), with positive success probability converging to \(1/4\).

**Proof of primitivity.** In the representation with \(p_0=0\), the diagonal Bloch multipliers are \(2p_i-1\). All have modulus strictly less than one. Independent left and right rotations preserve the largest singular value, so the Bloch matrix \(T\) has \(\|T\|_{\rm op}<1\). Thus \(T^n\to0\), which is precisely (S1) with \(\sigma=I/2\).

**Proof of the transfer criterion.** Normalize the unitaries in (S18) to determinant one, which does not change the channel. Let \(|s\rangle\) be the singlet. The Pauli transfer \(A_p\) has singular value one only on \(\mathbb C|s\rangle\), where its eigenvalue is \(-1\); its remaining singular values are \(|1-2p_i|<1\). Moreover

\[
 A_E=(U\otimes V^\dagger)A_p(V\otimes U^\dagger).
\]

The one-dimensional right and left singular lines are respectively

\[
 v_{\rm r}=(V^\dagger\otimes U)|s\rangle
          =(Q^\dagger\otimes I)|s\rangle,
\quad
 v_{\rm l}=(U\otimes V^\dagger)|s\rangle
          =(Q\otimes I)|s\rangle,
\]

using the determinant-one singlet identity. Also \(A_Ev_{\rm r}=-v_{\rm l}\). A unit-modulus eigenvector of a contraction must lie in its unit singular line. Thus \(\rho(A_E)=1\) exactly when these two lines coincide, or \(Q^2\) is scalar. A determinant-one two-dimensional unitary has eigenvalues \(e^{\pm i\theta}\), so this occurs exactly when \(Q=\pm I\) or \(\operatorname{Tr}Q=0\). Theorem S.1 gives the eventual-EB alternatives.

**Every-length heralding for scalar kernel.** If \(Q\propto I\), all Kraus matrices are traceless. For two-dimensional matrices the linear adjugate \(\tau(M)=\operatorname{Tr}(M)I-M\) reverses products, and \(\tau(K_i)=-K_i\). Thus

\[
 V_w=(-1)^n\tau(W_w),\qquad
 W_w+(-1)^nV_w=\operatorname{Tr}(W_w)I.
\]

The sign \((-1)^n\) branch is an identity map with probability

\[
 u_n=\frac14\sum_w|\operatorname{Tr}(W_w)|^2
     =\langle\Omega_2|J(E^n)|\Omega_2\rangle\longrightarrow\frac14.
\tag{S20}
\]

The Kraus span is all traceless matrices. Products of two such matrices span \(M_2\), and multiplication by an invertible traceless matrix shows inductively that homogeneous words of every length \(n\ge2\) span \(M_2\). Consequently some word has nonzero trace and \(u_n>0\).

**Every-length heralding for traceless kernel.** A physical simultaneous conjugation rotates the traceless unitary kernel to \(Y\), up to a scalar. Orthogonality to \(Y\) makes every Kraus matrix complex symmetric. Then \(V_w=W_w^{\mathsf T}\), and \((W_w-V_w)/2\) is proportional to \(Y\). Hence the minus branch is exactly \(u_n\operatorname{Ad}_Y\), where

\[
 u_n=\frac14\sum_w|\operatorname{Tr}(Y^\dagger W_w)|^2
     =\langle\beta_Y|J(E^n)|\beta_Y\rangle\longrightarrow\frac14.
\tag{S21}
\]

Here the Kraus span is the full three-dimensional space of symmetric matrices, which contains \(I,X,Z\). Products of length two span \(M_2\), and padding by \(I\) shows that products of every length \(n\ge2\) do so. Therefore the antisymmetric coefficient is nonzero for some word, proving \(u_n>0\). Undoing the physical conjugation changes the heralded unitary correspondingly. Orthogonal balanced-control flags make this an exact heralded correction; arbitrary mixed controls require a separate analysis. \(\square\)

For either exceptional stratum, with \(s_0=\max_i|1-2p_i|<1\), the success probability satisfies \(|u_n-1/4|\le3s_0^n/4\) by the Bloch contraction estimate and the maximally entangled fidelity formula. The displayed numerical constant is a convenient bound, not asserted optimal.

### 4.1 Same Choi spectrum and ordinary mixing data, different exact lifetime

Let

\[
 E_0=(\operatorname{Ad}_X+\operatorname{Ad}_Y+\operatorname{Ad}_Z)/3,
 \quad W=(3I+4iZ)/5,
 \quad E=E_0\circ\operatorname{Ad}_W.
\tag{S24}
\]

Both channels are EB and primitive, both have Choi eigenvalues \((0,1/3,1/3,1/3)\), and both have all three Bloch singular values equal to \(1/3\). Their ordinary iterates contract Bloch-vector differences at exactly \(3^{-n}\). The original \(E_0\) has a nonzero heralded identity branch at every \(n\ge2\). The input-dressed channel \(E\), in contrast, has exact final EB lifetime **three**: its balanced switch is NPT at \(n=2\) and EB for every \(n\ge3\), with the latter EB conclusion holding for all fixed controls.

The unitary dressing is a change of the constituent channel before repetition. It is not a free receiver-side correction and cannot be removed from the word/reversal architecture by applying it once to the input or output of the completed switch.

Here is an exact certificate. Its transfer matrix is

\[
 A_E=(2F-W\otimes W^\dagger)/3,
\]

with eigenvalues \(1/3,1/3,(7+2\sqrt{481})/75,(7-2\sqrt{481})/75\). Its singular values are \(1,1/3,1/3,1/3\). At \(n=2\), the minus branch has a partial-transpose eigenvalue \(-7/225\). At \(n=3\), the two partial-transpose matrices, in the computational basis, are

\[
 B_+^\Gamma=\begin{pmatrix}
 7/54&0&0&0\\
 0&3223/16875&14497/843750-3284i/140625&0\\
 0&14497/843750+3284i/140625&3223/16875&0\\
 0&0&0&7/54
 \end{pmatrix},
\]

\[
 B_-^\Gamma=\begin{pmatrix}
 1/9&0&0&0\\
 0&128/1875&-7/225+8i/225&0\\
 0&-7/225-8i/225&128/1875&0\\
 0&0&0&1/9
 \end{pmatrix}.
\]

Their leading principal minors are respectively

\[
 7/54,\ 22561/911250,\ 94718071/20503125000,
 \ 663026497/1107168750000,
\]

and

\[
 1/9,\ 128/16875,\ 76831/284765625,
 \ 76831/2562890625.
\]

They are strictly positive, so both two-qubit branches are PPT and hence separable. For the infinite tail, the exact scalar identity

\[
 \|A_E^4\|_F^2=29623151692/533935546875<(59/250)^2
\tag{S25}
\]

and \(\|A_E\|_{\rm op}=1\) imply \(\|A_E^n\|_{\rm op}<59/250\) for every \(n\ge4\). Meanwhile

\[
 \|J(E^n)-I/4\|_F=\frac{\sqrt3}{2\,3^n}
 \le\frac{\sqrt3}{162}<\frac1{90}.
\]

For these four-by-four transfer matrices the dimension factor is explicit:
\[
 \|J(R_n)^\Gamma\|_{\rm op}
 \le\|J(R_n)^\Gamma\|_F
 =\frac{\|A_E^n\|_F}{2}
 \le\|A_E^n\|_{\rm op}.
\]
The last inequality is \(\|M\|_F\le2\|M\|_{\rm op}\) for a four-by-four matrix.
The transfer reshuffling and this partial-transpose norm bound then give

\[
 \lambda_{\min}(J(C_{n,\pm})^\Gamma)
 >\frac12\left(\frac14-\frac{59}{250}-\frac1{90}\right)
 =\frac{13}{9000}>0\quad(n\ge4).
\]

This proves the infinite tail without inferring it from finitely many matrix powers. The companion exact script also supplies the stronger matrix bound \(\|A_E^4\|_{\rm op}\le23/100\), but (S25) is sufficient for the theorem and is simpler to reproduce.


# 5. Control coherence, reflection, and reset-noise lifetimes

## 5.1 Exact reduction of a general fixed control

Write the fixed input-independent control as
\[
 \omega=\begin{pmatrix}a&z\\\bar z&b\end{pmatrix},
 \qquad a+b=1,\quad |z|^2\le ab.
\]
If \(ab=0\), positivity forces \(z=0\), and the switch is \(E^n\) with a fixed control flag. For \(ab>0\), define its normalized coherence
\[
 \kappa=\frac{|z|}{\sqrt{ab}}\in[0,1].
 \tag{C1}
\]
The phase of \(z\) is removable by a receiver-side diagonal unitary.

**Lemma C.1 (fixed-control reduction).** For an arbitrary constituent channel, the complete retained-control switch is EB if and only if both positive operators
\[
 B_{n,\pm}^{(\kappa)}
       =\frac{J(E^n)\pm\kappa J(R_n)}2
 \tag{C2}
\]
are separable. It is NPT if and only if at least one operator in (C2) is NPT.

**Proof.** Apply the invertible control filter
\(\operatorname{diag}(a^{-1/2},b^{-1/2})\), followed by the phase unitary. The two control matrices \(\omega,Z\omega Z\) in the branch identity become
\[
 \begin{pmatrix}1&\kappa\\\kappa&1\end{pmatrix},
 \qquad
 \begin{pmatrix}1&-\kappa\\-\kappa&1\end{pmatrix}.
\]
They have the orthogonal eigenvectors \(|+\rangle,|-\rangle\). The filtered Choi operator is therefore, up to a common positive factor, the flagged direct sum of (C2). Both blocks are positive because they are convex combinations of the original two CP branches. Invertible local filters and their inverses preserve the separable cone; receiver-side projection onto an orthogonal flag proves the converse direction. Partial transpose changes by invertible congruence under the same filters, and the flag blocks remain orthogonal, proving the NPT statement. \(\square\)

This is a criterion for EB and NPT. It does not assert a trace-preserving simulation or equality of capacities. The bias \(a/b\) can strongly affect the entanglement amount or the probability of physically applying a scaled filter. Every coherent pure control with \(ab>0\) has \(\kappa=1\), however small \(|z|\) is.

## 5.2 A separable interior around Werner operators

For swap \(F\) on \(\mathbb C^d\otimes\mathbb C^d\) and \(0\le r\le1\), the Werner operators satisfy
\[
 I+rF\text{ is separable},\qquad
 I-rF\text{ is separable}\ \Longleftrightarrow\ r\le1/d.
 \tag{C3}
\]
We recall a constructive proof and the strict interior needed for a finite lifetime. The \(U\otimes U\) average of an identical product vector is
\((I+F)/(d(d+1))\); the average of an orthonormal product pair is
\((I-F/d)/(d^2-1)\). These averages are separable. Their formulas follow by noting that the commutant of \(U\otimes U\) is spanned by \(I,F\), and fixing trace and swap expectation. Convex mixtures with \(I\) yield the positive ranges in (C3). For \(r>1/d\),
\[
 (I-rF)^\Gamma=I-rd\Phi_d
\]
has a negative expectation on \(|\Omega_d\rangle\). This is the established Werner separability criterion [R16], reproduced to fix the normalization.

For an explicit interior margin, use the established unnormalized separable ball \(I+H\) for Hermitian \(\|H\|_F\le1\) [R7]. If \(0\le r\le1/d-\delta\), then
\[
 I-rF=(1-dr)I+dr(I-F/d),\qquad
 I+rF=(1-r)I+r(I+F).
\]
Thus a Hermitian perturbation of Frobenius norm at most
\(\min\{d\delta,1-1/d\}\) preserves separability of either operator. This uniform margin is stronger than pointwise convergence to a PPT limit.

## 5.3 The universal control-coherence threshold

Let \(E\) be primitive and in the nonzero-intertwiner class of Theorem S.1. Write
\[
 K_iX=\lambda XK_i^{\mathsf T},\quad
 X^{\mathsf T}=\eta X,\quad
 XX^\dagger=s\sigma,\qquad \lambda,\eta\in\{+1,-1\}.
 \tag{C4}
\]
Here \(s=\operatorname{Tr}(XX^\dagger)>0\), and \(\sigma\) is the faithful invariant state. With
\[
 H_n=J(\operatorname{Ad}_{X^{-1}}\circ E^n),
\]
the exact word identities from (S13) are
\[
 FH_nF=H_n,\qquad
 J(\operatorname{Ad}_{X^{-1}}\circ R_n)
       =\eta\lambda^nH_nF,\qquad
 H_n\longrightarrow \frac{I}{ds}.
 \tag{C5}
\]
Consequently the pair (C2), after the same output filter, tends to
\[
 \frac{I\pm\eta\lambda^n\kappa F}{2ds}.
 \tag{C6}
\]
The parity sign only exchanges the two flags.

**Theorem C.2 (control-coherence transition).** For every primitive constituent channel in (C4), fixed control with \(ab>0\) obeys the following alternatives.

- If \(\kappa<1/d\), the switch is EB for all sufficiently large lengths.
- If \(\kappa>1/d\), it is NPT for all sufficiently large lengths.
- At \(\kappa=1/d\), the limiting pair is on a separable boundary; (C6) alone determines neither finite-time outcome.

If the two intertwiner systems of Theorem S.1 both have zero kernel, eventual EB holds for every fixed control.

**Proof.** Below the threshold, apply the uniform separable-interior margin to (C6). Above it, the minus Werner branch has limiting partial-transpose expectation
\((1-d\kappa)/(2ds)<0\) on \(|\Omega_d\rangle\); the strict inequality persists for all sufficiently large lengths. The convergence and the two branches handle both parities. The zero-kernel assertion is Theorem S.1's product-state interior argument. \(\square\)

The Werner endpoint is already present in depolarizing time-flip calculations [R17]. Here it follows from a necessary and sufficient reflection condition on the unchanged repeated constituent channel, including nonunital channels through a local filter. A time-flip device, an arbitrary transposition of an unknown channel, and intermediate unitary corrections are not supplied as resources. Environmental degradation of switch control has also been studied using thermal collisions after a two-slot switch [R22]. In that model the collision count is distinct from the constituent-channel word length studied here; control degradation by itself is not a new phenomenon claimed in this work.

## 5.4 A final-tail perturbation theorem

We first state a finite-dimensional perturbation result. Let \(E_\epsilon\), \(\epsilon\ge0\), be a twice continuously differentiable family of CPTP maps with primitive \(E_0=E\) in (C4). For small \(\epsilon\), suppose that the simple transfer eigenvalue \(z_\epsilon\) near \(\lambda\) satisfies
\[
 |z_\epsilon|=1-c\epsilon+O(\epsilon^2),\qquad c>0.
 \tag{C7}
\]
The ordinary primitive gap and the complementary transfer gap persist for sufficiently small \(\epsilon\). Their invariant states and spectral projectors vary continuously; denote the transfer projector by \(P_\epsilon\). Finite-dimensional isolated-eigenvalue perturbation [R19] gives
\[
 A_\epsilon^n=z_\epsilon^nP_\epsilon+Q_\epsilon^n,\qquad
 P_\epsilon=P_0+O(\epsilon),\qquad
 \|Q_\epsilon^n\|\le C\gamma^n
 \tag{C8}
\]
with one \(C<\infty\) and \(\gamma<1\) valid for all small \(\epsilon\). The ordinary mixing complement has the same kind of uniform bound. These estimates do not assume normality or diagonalizability: take a fixed contour enclosing the complementary spectrum strictly inside the unit disk and use the resolvent power formula and its uniform norm bound. The scalar near \(\lambda\) is real for real \(\epsilon\), because
\(A_\epsilon^\dagger=FA_\epsilon F\) makes the spectrum conjugation invariant, and there is only one eigenvalue in that small isolating disk. Its sign remains \(\lambda\).

For a fixed control define the **final EB lifetime**
\[
 N_\epsilon=\min\{N\ge2:\ S_{n,\omega}(E_\epsilon)
       \text{ is EB for every integer }n\ge N\}.
 \tag{C9}
\]
The definition allows nonmonotone behavior and earlier EB islands.

**Proposition C.3 (linear transfer splitting).** If (C7) holds and the fixed control satisfies \(\kappa>1/d\), then \(N_\epsilon\) exists for sufficiently small positive \(\epsilon\), and
\[
 \lim_{\epsilon\downarrow0}\epsilon N_\epsilon
       =\frac{\log(d\kappa)}c.
 \tag{C10}
\]

**Proof.** At lengths with \(\epsilon n\to t>0\), (C7)-(C8) give
\(z_\epsilon^n=\lambda^n e^{-ct+o(1)}\).
After the fixed receiver filters, the branch pair tends, up to interchange, to
\[
 \frac{I\pm\kappa e^{-ct}F}{2ds}.
 \tag{C11}
\]
The invariant center is allowed to move by \(O(\epsilon)\), which does not change this limit. Let \(t_*=\log(d\kappa)/c\). For \(0\lt t\lt t_*\), the negative partial-transpose expectation is strict. At \(n=\lfloor t/\epsilon\rfloor\), it follows that the switch is NPT for small \(\epsilon\). Thus \(\liminf\epsilon N_\epsilon\ge t_*\).

For the upper bound, fix \(t>t_*\). Choose a positive margin so that, for small \(\epsilon\), every \(n\ge t/\epsilon\) has
\(|z_\epsilon|^n\le1/(d\kappa)-\delta\).
The \(O(\epsilon)\) center and projector errors stay uniformly small on this tail; the complementary terms \(C\gamma^n\) vanish uniformly. Each branch is therefore in the uniform separable ball about its Werner center for every such \(n\). This proves existence and the corresponding upper limit. \(\square\)

The all-later argument is necessary. A pointwise boundary-separable limit would not imply that any finite tail is EB. Tangential perturbations with \(c=0\), nonprimitive base points, and joint limits of \(\kappa\) toward \(1/d\) are not covered by Proposition C.3.

## 5.5 The stationary-reset lifetime constant

For a fixed primitive persistent \(E\), consider noise toward its own invariant state:
\[
 T_\sigma(Y)=\operatorname{Tr}(Y)\sigma,\qquad
 E_\epsilon=(1-\epsilon)E+\epsilon T_\sigma.
 \tag{C12}
\]
For \(0<\epsilon<1\), \(J(E_\epsilon)>0\). The stationary state is exactly \(\sigma\), and the commuting-reset identity gives
\[
 E_\epsilon^n
  =T_\sigma+(1-\epsilon)^n(E^n-T_\sigma).
 \tag{C13}
\]
Ordinary mixing consequently has a uniform geometric rate inherited from \(E\).

The vector \(x=|X\rangle\!\rangle/\sqrt s\) is both a right and a left eigenvector of \(A_E\) at \(\lambda\). Directly,
\[
 A_E|X\rangle\!\rangle
 =\left|\sum_iK_iX\bar K_i\right\rangle\!\rangle
 =\lambda|X\rangle\!\rangle,
\]
and, using \(XK_i^{\mathsf T}=\lambda K_iX\),
\[
 A_E^\dagger|X\rangle\!\rangle
 =\left|\sum_iK_i^\dagger XK_i^{\mathsf T}\right\rangle\!\rangle
 =\lambda|X\rangle\!\rangle.
 \tag{C14}
\]
Thus its simple spectral projector is the orthogonal projector
\(P_0=|x\rangle\langle x|\), even when \(A_E\) is not normal. The reset transfer is
\[
 A_{T_\sigma}=(\sigma\otimes I)F.
\]
The derivative of the isolated eigenvalue is therefore
\[
 z'_0=\langle x,(A_{T_\sigma}-A_E)x\rangle
      =\eta\operatorname{Tr}(\sigma^2)-\lambda.
 \tag{C15}
\]
Indeed \(F|X\rangle\!\rangle=\eta|X\rangle\!\rangle\), while
\[
 s^{-1}\operatorname{Tr}(X^\dagger\sigma X)
 =s^{-1}\operatorname{Tr}(\sigma XX^\dagger)
 =\operatorname{Tr}(\sigma^2).
\]
It follows that (C7) holds with
\[
 c=1-\lambda\eta\operatorname{Tr}(\sigma^2)>0.
 \tag{C16}
\]
Strict positivity follows from \(d\ge2\) and the faithful density matrix \(\sigma\), whose purity is less than one.

**Theorem C.4 (sharp reset-noise law).** For a fixed primitive channel satisfying (C4), reset regularization (C12), and a fixed control with \(\kappa>1/d\),
\[
 \boxed{\ 
 \lim_{\epsilon\downarrow0}\epsilon N_\epsilon
   =\frac{\log(d\kappa)}
          {1-\lambda\eta\operatorname{Tr}(\sigma^2)}.\ }
 \tag{C17}
\]
If \(\kappa<1/d\), there are \(\epsilon_0>0\) and one finite \(N\) such that every \(0\le\epsilon\le\epsilon_0\) has an EB switch for every \(n\ge N\).

**Proof.** Equations (C13)-(C16) verify Proposition C.3. For the subcritical assertion, the weighted contraction keeps the isolated eigenvalue's modulus at most one, its projector remains close to \(P_0\), and the two complementary power bounds are uniform. The Werner coefficient is at most \(\kappa<1/d\) throughout the tail. Choose one sufficiently large \(N\) and then sufficiently small \(\epsilon_0\) so the uniform interior margin absorbs all errors. \(\square\)

The two signs \(\lambda\) and \(\eta\) have different meanings and cannot be conflated. The former is the peripheral transfer sign and the latter the transpose parity of its intertwiner. The coefficient uses their product. Stationary purity is an exact leading-order resource parameter here; the theorem does not claim the same coefficient for other regularizing directions.

## 5.6 Explicit nonunital and higher-dimensional instances

The nonunital qubit channel
\[
 K_1=\operatorname{diag}(3/5,5/13),\qquad
 K_2=\begin{pmatrix}0&12/13\\4/5&0\end{pmatrix}
\]
has \(X=\operatorname{diag}(12/13,4/5)\),
\(\lambda=\eta=1\), and
\(\sigma=\operatorname{diag}(225/394,169/394)\).
Its ordinary eigenvalues are
\[
 1,\quad -2079/4225,\quad63/65,\quad-33/65,
\]
so it is primitive. Its reset coefficient and lifetime are
\[
 c=\frac{38025}{77618},\qquad
 \lim_{\epsilon\downarrow0}\epsilon N_\epsilon
       =\frac{77618}{38025}\log(2\kappa),\qquad\kappa>1/2.
 \tag{C18}
\]
This example is not a Pauli channel in a shared input-output basis. The exposed qubit branch is generally a nonunitary invertible filter; deterministic correction is not asserted.

On a primitive Pauli face \(p=(0,p_1,p_2,p_3)\) with all \(p_i>0\), one may take
\(X=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\).
Then \(\lambda=\eta=-1\), \(\sigma=I/2\), and \(c=1/2\). Stationary reset places mass \(\epsilon/4\) in the missing identity component, giving
\[
 \epsilon N_\epsilon\longrightarrow2\log(2\kappa).
\]
This is distinct from the retained rank-two periodic endpoint, where the old even-length constant is \(\operatorname{arsinh}(1)\).

For a check of the other sign sector, take the established Werner-Holevo channel [R21] in dimension \(d\ge3\):
\[
 E(Y)=\frac{\operatorname{Tr}(Y)I-Y^{\mathsf T}}{d-1}.
 \tag{C19}
\]
Its antisymmetric Kraus matrices
\((|i\rangle\langle j|-|j\rangle\langle i|)/\sqrt{d-1}\), \(i\lt j\), give \(X=I\), \(\lambda=-1\), \(\eta=1\), and \(\sigma=I/d\).
Its nonstationary eigenvalues are \(\pm1/(d-1)\); it is primitive precisely in the dimensions used here. Therefore
\[
 \epsilon N_\epsilon\longrightarrow
     \frac{\log(d\kappa)}{1+1/d},\qquad \kappa>1/d.
 \tag{C20}
\]
The example channel is known. The statement verified here is its place in the reflection-controlled lifetime formula.

# 6. Critical control and a primitive Pauli face

For this section write
\[
 \omega=\begin{pmatrix}u&c\\\overline c&v\end{pmatrix},\qquad
 u,v\ge0,\quad u+v=1,\quad |c|^2\le uv,
 \qquad \kappa=\frac{|c|}{\sqrt{uv}}\quad(uv>0).
\]
The Bell coefficients \(r_{n,k}\), their sum \(t_n\), and the ordinary
convolution weights \(q_{n,k}\) are defined in Appendix P. The symbol
\(z=u-v\) introduced in Section 6.1 is a population difference, distinct
from Section 5's off-diagonal control entry.

**Corollary L.1 (complete fixed-control Pauli criterion).** For Pauli probabilities \(p\), let \(q_{n,k}=p^{*n}(k)\) be convolution on the Klein group. If \(uv>0\), then

\[
 \boxed{\quad S_{n,\omega}\text{ is EB}
 \iff 2q_{n,k}+\kappa|1-2p_k|^n\le1\quad(0\le k\le3).\quad}
 \tag{L.1}
\]

The same formula with \(\kappa=0\) covers incoherent controls, including the endpoints \(uv=0\).

**Proof.** In the filtered orthogonal flags the Bell weights are \((q_{n,k}\pm\kappa r_{n,k})/2\), and the flag traces are \((1\pm\kappa t_n)/2\). The two-qubit Bell separability condition and the Pauli identity \(|2r_{n,k}-t_n|=|1-2p_k|^n\) give (L.1). \(\square\)

In particular, every coherent *pure* control with both populations nonzero has \(\kappa=1\), although its entanglement amount and heralding probability can be arbitrarily small. Raw off-diagonal coherence \(|c|\) alone is not the relevant EB parameter.

## 6.1 Full-output negativity without filtering

Set \(z=u-v\), \(a_k=1/2-q_{n,k}\), and \(b_k=|1-2p_k|^n\). Up to permutation of the four Bell labels, the eight eigenvalues of the actual normalized switch Choi matrix after input partial transpose are

\[
 \boxed{\quad
 \frac{a_k\pm\sqrt{z^2a_k^2+|c|^2b_k^2}}2,
 \qquad 0\le k\le3.\quad}
 \tag{L.2}
\]

Consequently its negativity is exactly

\[
 \mathcal N(J(S_{n,\omega}))
 =\frac12\sum_{k=0}^3
 \left(\max\{|a_k|,\sqrt{z^2a_k^2+|c|^2b_k^2}\}-a_k\right).
 \tag{L.3}
\]

For the equatorial mixed control \(u=v=1/2\), \(c=\kappa/2\), this becomes

\[
 \frac14\sum_k\left[
 (2q_{n,k}-1+\kappa b_k)_+
 +(2q_{n,k}-1-\kappa b_k)_+\right].
 \tag{L.4}
\]

**Proof.** Before partial transpose the operator-valued Bell weights are

\[
 \Omega_k=q_{n,k}\operatorname{diag}(u,v)
          +r_{n,k}\begin{pmatrix}0&c\\\overline c&0\end{pmatrix}.
\]

The partial transpose of each Bell projector is \(I/2\) minus another Bell projector, with a fixed permutation of labels. Thus the blocks are

\[
 a_k\operatorname{diag}(u,v)
 +(t_n/2-r_{n,k})\begin{pmatrix}0&c\\\overline c&0\end{pmatrix}.
\]

Their trace is \(a_k\), and the squared difference of their eigenvalues is \(z^2a_k^2+|c|^2b_k^2\). Summing the negative parts gives (L.3). These are eigenvalue and negativity formulas, independent of any separability sufficiency assertion. \(\square\)

## 6.2 A primitive rank-three face: bounded, logarithmic, and inverse-noise lifetimes

Fix \(r_1,r_2,r_3>0\) with sum one, and consider

\[
 p_\epsilon=(\epsilon,(1-\epsilon)r_1,(1-\epsilon)r_2,(1-\epsilon)r_3),
 \qquad\epsilon\downarrow0.
 \tag{L.5}
\]

The boundary is a primitive Pauli channel. Define

\[
 \lambda_i(\epsilon)=2\epsilon+2(1-\epsilon)r_i-1,\quad
 \rho=\max_i|2r_i-1|\in[1/3,1),\quad
 c_0=-\log\rho>0,
\]

and let \(m\in\{1,2,3\}\) count the indices attaining \(\rho\). Let \(N_{\rm ev}(\epsilon,\kappa)\) and \(N_{\rm od}(\epsilon,\kappa)\) be the first integer of the specified parity, at least two, after which *all* integers of that parity are EB. This definition permits earlier EB islands and does not assume monotonicity in the full sequence.

**Theorem L.2.** For fixed \(\kappa\):

1. If \(0\le\kappa<1/2\), both cutoffs remain bounded as \(\epsilon\to0\).
2. If \(\kappa>1/2\), both obey
   \[
   \epsilon N_{\rm ev},\ \epsilon N_{\rm od}
   \longrightarrow\frac{\log(2\kappa)}2.
   \tag{L.6}
   \]
3. If \(\kappa=1/2\), the odd cutoff remains bounded, but
   \[
   \boxed{\quad N_{\rm ev}
   =\frac1{c_0}W\!\left(\frac{m c_0}{2\epsilon}\right)+O(1)
   =\frac{\log(1/\epsilon)-\log\log(1/\epsilon)
          +\log(m c_0/2)}{c_0}+O(1).\quad}
   \tag{L.7}
   \]
   Here \(W\) is the positive real Lambert function, defined by \(W(x)e^{W(x)}=x\). The bounded error includes the parity lattice rounding. A corresponding real root has error \(o(1)\) in the first expression.

These statements concern EB cutoffs; (L.6) is not an unassisted-capacity claim.

**Proof, uniform reduction.** All three ordinary Bloch eigenvalues stay uniformly inside \((-1,1)\), as do all three nonmissing transfer eigenvalues. Hence there are \(\theta<1\), \(N_0<\infty\), and \(\epsilon_0>0\), depending only on \(r\), such that the three conditions in (L.1) with \(k\ne0\) hold for every \(n\ge N_0\), every \(0\le\kappa\le1\), and every \(0<\epsilon\le\epsilon_0\). For example use

\[
 2q_{n,k}+\kappa|1-2p_k|^n
 \le\frac12+\frac32\theta^n+\theta^n.
\]

The sole remaining condition is exactly

\[
 \sum_{i=1}^3\lambda_i(\epsilon)^n
       +2\kappa(1-2\epsilon)^n\le1.
 \tag{L.8}
\]

On even integers, set \(S_\epsilon(x)=\sum_i|\lambda_i(\epsilon)|^x\). The real function

\[
 S_\epsilon(x)+2\kappa(1-2\epsilon)^x
\]

is strictly decreasing wherever it is used, tends to zero, and has a unique positive root of value one, denoted \(x_\epsilon\). Zero bases contribute zero for positive \(x\); they do not affect uniqueness. Whenever this root tends to infinity, the exact even cutoff, for small enough \(\epsilon\), is \(2\lceil x_\epsilon/2\rceil\).

For odd integers, choose \(\epsilon_0<\min_i r_i/(1+r_i)\). Then every pair of the three \(\lambda_i(\epsilon)\) has negative sum. There is at most one positive eigenvalue; if one exists, the absolute value of each negative eigenvalue is larger. Therefore \(\sum_i\lambda_i(\epsilon)^n<0\) for every positive odd \(n\). When \(\kappa\le1/2\), (L.8) is automatic for odd \(n\), so their cutoff is at most a fixed odd integer above \(N_0\).

If \(\kappa<1/2\), an additional fixed even cutoff makes \(S_\epsilon(n)<1-2\kappa\), proving boundedness. If \(\kappa>1/2\), at \(n\sim t/\epsilon\) the first term in (L.8) is uniformly exponentially small and the second tends to \(2\kappa e^{-2t}\). This has its unique crossing at \(t=\log(2\kappa)/2\). Uniform convergence on compact positive \(t\)-intervals, together with the monotone upper bound \(\sum_i|\lambda_i|^n+2\kappa(1-2\epsilon)^n\), excludes later revivals and proves (L.6).

At \(\kappa=1/2\), the even real root solves

\[
 S_\epsilon(x_\epsilon)=1-(1-2\epsilon)^{x_\epsilon}.
\]

It tends to infinity and \(\epsilon x_\epsilon\to0\): a fixed \(x\) leaves a positive limiting \(S\), whereas any fixed positive multiple of \(1/\epsilon\) is already below the threshold. Since \(\lambda_i(\epsilon)=\lambda_i(0)+O(\epsilon)\), this gives

\[
 S_\epsilon(x_\epsilon)=m e^{-c_0 x_\epsilon}(1+o(1)),\qquad
 1-(1-2\epsilon)^{x_\epsilon}=2\epsilon x_\epsilon(1+o(1)).
\]

Consequently \(\log x_\epsilon+c_0x_\epsilon=\log(m/(2\epsilon))+o(1)\). The derivative of the left side is at least \(c_0\), so its solution differs by \(o(1)\) from \(W(m c_0/(2\epsilon))/c_0\). Integer rounding gives (L.7). \(\square\)

At the singular point itself, for the equatorial control, the large-length negativity tends to \((2\kappa-1)_+/8\). For an arbitrary control with \(uv>0\), it tends to

\[
 \frac{\big(\sqrt{(u-v)^2+16|c|^2}-1\big)_+}{8}.
 \tag{L.9}
\]

At critical coherence, even lengths retain exponentially small entanglement at every sufficiently large finite length, while its limit is zero. Equation (L.7) quantifies how an arbitrarily small full-rank target perturbation terminates that critical tail.

## 6.3 A uniform crossover when the control approaches its critical coherence

Let \(\kappa_\epsilon=1/2+\delta_\epsilon\), where \(\delta_\epsilon\to0\), and retain (L.5). Define

\[
 \ell_\epsilon=-\log(1-2\epsilon),\qquad
 n_0(\epsilon)=\frac{\log(1+2\delta_\epsilon)}{\ell_\epsilon}.
\]

The number \(n_0\) is allowed to be negative. Then the real even root from the proof of Theorem L.2 has the uniform sequential asymptotic

\[
 \boxed{\quad
 x_\epsilon=n_0+\frac1{c_0}
 W\!\left(\frac{m c_0}{\ell_\epsilon}e^{-c_0n_0}\right)+o(1).
 \quad}
 \tag{L.10}
\]

The formula is valid along *every* sequence \(\epsilon\downarrow0\), \(\delta_\epsilon\to0\); it is not restricted to a fixed ratio of the two noises. The integer even cutoff is its parity rounding plus \(o(1)\) at the real-root level, or equivalently the right side plus \(O(1)\) at the integer level.

**Proof.** As before, \(x_\epsilon\to\infty\) and \(\epsilon x_\epsilon\to0\). The exact equation is

\[
 S_\epsilon(x_\epsilon)
 =1-e^{-\ell_\epsilon(x_\epsilon-n_0)}.
\]

Its right side is positive, and \(\ell_\epsilon(x_\epsilon-n_0)\to0\). Therefore

\[
 \ell_\epsilon(x_\epsilon-n_0)
       =m e^{-c_0x_\epsilon}(1+o(1)).
\]

Taking logarithms and using derivative
\(c_0+1/(x-n_0)\ge c_0\) shows that the root is within \(o(1)\) of the exact positive-domain solution of the last equation without its error factor. Solving that equation gives (L.10). \(\square\)

For example, a positive coherence excess much larger than \(\epsilon\log(1/\epsilon)\) recovers the inverse-noise clock \(n_0\); at exact criticality the logarithmic Lambert clock remains. A negative coherence excess whose magnitude is much larger than \(\epsilon\log(1/\epsilon)\) produces the different scale \(c_0^{-1}\log(m/(2|\delta_\epsilon|))\). These are consequences of the single formula and require no change of quantum architecture.


# Appendix A. Retained full-rank and uniform-neighborhood results

The original theorem and equation labels in this appendix are retained to keep the baseline proofs identifiable. Subsection labels use A.1.x and A.2.x. The local stationary condition number is written \(\kappa_\sigma=b/a\); it is distinct from the normalized control coherence used in the main text.

## A.1 Finite lifetime for every strictly positive Choi channel

**Theorem 3.1 (eventual entanglement breaking of the two-order switch).** Suppose $J(E)>0$. There is an explicitly bounded integer $N(E)$ such that $S_{n,\omega}$ is entanglement breaking for every integer $n\ge N(E)$ and every fixed input-independent control state $\omega$.

More precisely, let $\sigma$ be the invariant state constructed below and write

$$
j=\lambda_{\min}(J(E)),\quad
a=\lambda_{\min}(\sigma),\quad b=\lambda_{\max}(\sigma),\quad
\kappa_\sigma=b/a,
$$

$$
\delta=\frac{dj}{2b},\qquad r=1-\delta,\qquad
q=1-\delta(1-b).
\tag{3.1}
$$

All these quantities are well defined, $a>0$, $b<1$, and $0\lt r,q<1$. A sufficient certificate for a particular $n$ is

$$
2r^n+\kappa_\sigma q^n\le\frac ad.
\tag{3.2}
$$

In particular one may take

$$
N(E)=\max\left\{2,
\left\lceil\frac{\log(4d/a)}{-\log r}\right\rceil,
\left\lceil\frac{\log(2d\kappa_\sigma/a)}{-\log q}\right\rceil
\right\}.
\tag{3.3}
$$

This bound is sufficient and is not asserted to be optimal.

### A.1.1 Faithful invariant state and reset decomposition

The Choi reconstruction formula is

$$
E(X)=d\operatorname{Tr}_{\rm in}[J(E)(I\otimes X^{\mathsf T})].
$$

Positivity of $J(E)-jI$ implies $E(\rho)\ge djI$ for every density matrix $\rho$; equivalently use the positive sandwich with $I\otimes\sqrt{\rho^{\mathsf T}}$ before taking the partial trace. Since $\operatorname{Tr}J(E)=1$, $j\le1/d^2$.

Let $D(X)=\operatorname{Tr}(X)I_d/d$ and choose $\alpha=d^2j/2$. The residual

$$
G=\frac{E-\alpha D}{1-\alpha}
$$

is CPTP: its Choi numerator is at least $jI/2$, and its trace scales by $1-\alpha$. Here $0<\alpha\le1/2$. The trace-norm-convergent series

$$
\sigma=\alpha\sum_{k=0}^{\infty}(1-\alpha)^kG^k(I_d/d)
\tag{3.4}
$$

is a density matrix and satisfies $E(\sigma)=\sigma$ by shifting the series. Hence $\sigma\ge djI$. In particular $a>0$ and $b\le1-(d-1)a<1$. For uniqueness, on traceless Hermitian differences $E$ contracts the trace norm by at most $1-\alpha$, because $D$ vanishes and $G$ is a channel. This also gives a convergent construction of $\sigma$.

Define the reset map $T_\sigma(X)=\operatorname{Tr}(X)\sigma$. Its Choi matrix is $\sigma\otimes I_d/d$. With $\delta$ from (3.1),

$$
J(E)-\delta J(T_\sigma)\ge jI-\delta(b/d)I=jI/2.
$$

Thus

$$
E=\delta T_\sigma+(1-\delta)F
\tag{3.5}
$$

for a CPTP map $F$ satisfying $F(\sigma)=\sigma$. Since $j\le1/d^2$ and $b\ge1/d$, $0<\delta\le1/2$. Trace preservation and invariance give $FT_\sigma=T_\sigma F=T_\sigma$ and $T_\sigma^2=T_\sigma$. Therefore

$$
E^n=(1-r^n)T_\sigma+r^nF^n,
\qquad
\|J(E^n)-J(T_\sigma)\|_F\le2r^n.
\tag{3.6}
$$

The norm bound follows because both Choi matrices in the remaining difference are density matrices, each of Frobenius norm at most one. Reset decompositions and their use for ordinary eventual entanglement breaking are established methods [R5]. They do not yet bound the interference term.

### A.1.2 Stationary-state-weighted interference contraction

**Lemma 3.2.** Under the assumptions of Theorem 3.1,

$$
\|J(R_n)\|_F\le\kappa_\sigma q^n.
\tag{3.7}
$$

**Proof.** If a channel $H$ fixes $\sigma$ and has Kraus operators $H_s$, put $L_s=\sigma^{-1/2}H_s\sigma^{1/2}$. Then $\sum_sL_sL_s^\dagger=I$. Define

$$
B_H=\sum_sL_s\otimes L_s^\dagger
=T A_H T^{-1},\qquad T=\sigma^{-1/2}\otimes\sigma^{1/2}.
$$

The row-column factorization

$$
B_H=\begin{bmatrix}L_1\otimes I & \cdots & L_m\otimes I\end{bmatrix}
\begin{bmatrix}I\otimes L_1^\dagger\\ \vdots\\ I\otimes L_m^\dagger\end{bmatrix}
$$

has row norm and column norm both equal to one. Indeed their squared norms are the norms of $\sum_s L_sL_s^\dagger\otimes I$ and $I\otimes\sum_sL_sL_s^\dagger$, respectively. Thus $\|B_H\|_{\rm op}\le1$.

For $T_\sigma$, choose an eigenbasis $\sigma=\sum_a s_a|a\rangle\langle a|$ and Kraus operators $\sqrt{s_a}|a\rangle\langle b|$. The transformed operators are $\sqrt{s_b}|a\rangle\langle b|$, so

$$
B_{T_\sigma}=(I\otimes\sigma)\mathbb F,
\qquad \|B_{T_\sigma}\|_{\rm op}=b,
$$

where $\mathbb F$ is the swap matrix. The construction of $A$, and hence of $B$ for this fixed $\sigma$, is linear in the channel. Equation (3.5) and the row-column estimate for $F$ imply

$$
\|B_E\|_{\rm op}\le\delta b+(1-\delta)=q<1.
\tag{3.8}
$$

The condition number of $T$ is $\|T\|_{\rm op}\|T^{-1}\|_{\rm op}=b/a=\kappa_\sigma$. Consequently

$$
\|A_E^n\|_{\rm op}\le\kappa_\sigma q^n.
$$

Since $A_E^n$ is a $d^2$ by $d^2$ matrix, $\|A_E^n\|_F\le d\|A_E^n\|_{\rm op}$. Apply Lemma 2.2. $\square$

The use of a faithful stationary state is essential to this estimate: it converts a generally nonunital channel into a unital Kraus family for the row-column argument. The reset part then makes the contraction strict. Ordinary primitivity by itself does not supply this strict cross-order bound; Appendix P gives an explicit counterexample to that weakening.

### A.1.3 Entering a separable cone in finite time

Combining (2.3), (3.6), and (3.7) gives

$$
\left\|J(C_{n,\pm})-\frac12\sigma\otimes\frac{I_d}{d}\right\|_F
\le\frac{2r^n+\kappa_\sigma q^n}{2}.
\tag{3.9}
$$

Filter the output subsystem by $\sigma^{-1/2}$. The center becomes $I_{d^2}/(2d)$, and the Frobenius perturbation after filtering is at most

$$
\frac{2r^n+\kappa_\sigma q^n}{2a}.
$$

The unnormalized bipartite separable-ball theorem of Gurvits and Barnum [R7] states that a Hermitian matrix $I+H$ is separable whenever $\|H\|_F\le1$. Scaling it by $1/(2d)$ proves separability of both filtered branch Choi matrices under (3.2). Inverting a local filter preserves the separable cone. This local-filter argument is also the product-state-ball method of [R5, Lemma 2.2]. It applies in arbitrary $d$; no sufficiency of PPT is assumed here.

Lemma 2.1 now proves that $S_{n,\omega}$ is entanglement breaking for all fixed $\omega$. Each term of (3.2) is at most $a/(2d)$ when $n$ satisfies (3.3), proving Theorem 3.1. $\square$

### A.1.4 Genericity and the surviving order witness

**Corollary 3.3.** The class covered by Theorem 3.1 is relatively open, dense, and of full Lebesgue measure in the finite-dimensional CPTP body, with measure taken in the real affine space of trace-preserving Hermiticity-preserving maps.

**Proof.** Strict positive definiteness is open. Mixing any channel with $D$ by an arbitrarily small positive weight yields a strictly positive Choi matrix. Finally, singular Choi matrices lie in the zero set of the determinant polynomial restricted to the affine trace constraint. This polynomial is not identically zero, as shown by $J(D)=I_{d^2}/d^2$, so its zero set has Lebesgue measure zero. $\square$

The quantifiers are $\forall E$ in this class, $\exists N(E)$, $\forall n\ge N(E)$. They do not give a uniform cutoff over the class and do not alone refute a fixed-$n$ almost-everywhere statement. The retained uniform-neighborhood theorem supplies the separate fixed-$n$ result.

For balanced control define the order witness

$$
\mathcal P_n=\max_{\rho\ge0,\ \operatorname{Tr}\rho=1}
\operatorname{Tr}C_{n,-}(\rho)
=\frac{1-\min_\rho\operatorname{Tr}R_n(\rho)}2.
\tag{3.10}
$$

This is [R1, Eq. (2)] for the two opposite orders. It is not a probability assigned to an arbitrary $\omega$.

**Corollary 3.4.** Under Theorem 3.1,

$$
\left|\mathcal P_n-\frac12\right|
\le\frac{d\sqrt d}{2}\kappa_\sigma q^n.
\tag{3.11}
$$

**Proof.** Choi reconstruction, the Frobenius Cauchy-Schwarz inequality, and $\|\rho\|_F\le1$ give

$$
|\operatorname{Tr}R_n(\rho)|
=d\left|\operatorname{Tr}[J(R_n)(I\otimes\rho^{\mathsf T})]\right|
\le d\sqrt d\|J(R_n)\|_F.
$$

The bound holds uniformly over $\rho$, so it also bounds the minimum in (3.10). $\square$

Thus a macroscopic order-outcome probability can persist even after the entire effective channel is entanglement breaking.

## A.2 One full-dimensional qubit ball for every length

The general bound is intentionally conservative. A local argument gives a single explicit region for all $n\ge2$.

**Theorem 4.1 (uniform qubit neighbourhood).** Let $E$ be a qubit CPTP map satisfying

$$
\varepsilon=\left\|J(E)-\frac{I_4}{4}\right\|_F\le\frac1{40}.
\tag{4.1}
$$

Then $E$ and every $S_{n,\omega}$, for every $n\ge2$ and fixed input-independent $\omega$, are entanglement breaking. With balanced control,

$$
\mathcal P_n\ge\frac{109}{400}>0\qquad(n\ge2).
\tag{4.2}
$$

### A.2.1 Bounds for all lengths at least three

We first record estimates valid in dimension $d$. Let $\Delta=E-D$ and $\varepsilon=\|J(\Delta)\|_F$. Trace preservation implies $D\Delta=0$, while $D^2=D$. Induction gives

$$
E^n=D+\sum_{k=1}^{n-1}\Delta^kD+\Delta^n.
\tag{4.3}
$$

For the Hilbert-Schmidt matrix representation $L_\Delta$ of $\Delta$, Choi reshuffling gives $\|L_\Delta\|_F=d\varepsilon$. The matrix $L_D$ is the orthogonal projection onto the normalized vectorized identity, so $\|L_D\|_{\rm op}=1$. Apply the Frobenius product inequality to each term of (4.3) to obtain, when $d\varepsilon<1$,

$$
\|J(E^n)-J(D)\|_F
\le\varepsilon\sum_{k=0}^{n-1}(d\varepsilon)^k
\le\frac{\varepsilon}{1-d\varepsilon}.
\tag{4.4}
$$

In addition $A_D=\mathbb F/d$ and $A_E-A_D$ is an index reshuffling of $dJ(\Delta)$. Therefore

$$
\|A_E\|_{\rm op}\le\frac1d+d\varepsilon,
\qquad
\|J(R_n)\|_F\le(1/d+d\varepsilon)^n.
\tag{4.5}
$$

Take $d=2$ and (4.1). The two bounds become $1/38$ and $(11/20)^n$. Partial transpose preserves the Frobenius norm. By (2.3) and the bound of operator norm by Frobenius norm,

$$
\lambda_{\min}\big(J(C_{n,\pm})^\Gamma\big)
\ge\frac12\left(\frac14-\frac1{38}-\left(\frac{11}{20}\right)^n\right)
\ge\frac{8711}{304000}>0
\tag{4.6}
$$

for $n\ge3$. Each branch Choi matrix is positive by construction and acts on a $2\times2$ bipartition. The two-qubit PPT criterion [R9] therefore proves branch separability. We do not apply a PPT sufficiency assertion to the full $2\times4$ switch Choi state.

### A.2.2 A sharper calculation at length two

For $4\times4$ matrices indexed as in (2.1), define bilinear maps

$$
T(A,B)_{ai,bj}=2\sum_{k,l}A_{ak,bl}B_{ki,lj},
\qquad
V(A,B)_{ai,bj}=2\sum_{k,l}A_{ak,lj}B_{ki,bl}.
\tag{4.7}
$$

Direct substitution of Kraus entries gives $J(E^2)=T(J(E),J(E))$ and $J(R_2)=V(J(E),J(E))$. Each expression becomes twice an ordinary matrix product after reshuffling: for $T$, use row $(a,b)$, middle $(k,l)$, and column $(i,j)$; for $V$, use row $(a,j)$, middle $(k,l)$, and column $(i,b)$. Consequently

$$
\|T(A,B)\|_F,\ \|V(A,B)\|_F\le2\|A\|_F\|B\|_F.
$$

Write $J(E)=J_0+H$, $J_0=I_4/4$, and $\|J_0\|_F=1/2$. Expanding the two bilinear expressions around $J_0$ yields

$$
\|J(C_{2,\pm}(E))-J(C_{2,\pm}(D))\|_F
\le2\varepsilon+2\varepsilon^2\le\frac{41}{800}.
\tag{4.8}
$$

At $D$, $J(C_{2,\pm})=(I_4\pm\Phi_2)/8$. Since $\Phi_2^\Gamma=\mathbb F/2$, both partial transposes have minimum eigenvalue $1/16$. Thus

$$
\lambda_{\min}\big(J(C_{2,\pm}(E))^\Gamma\big)
\ge\frac1{16}-\frac{41}{800}=\frac9{800}>0.
\tag{4.9}
$$

The branch PPT criterion again proves the required separability.

### A.2.3 Witness and positive measure

The original channel is EB because

$$
\lambda_{\min}(J(E)^\Gamma)\ge\frac14-\varepsilon>0.
$$

For $n=2$, the maximally mixed input has minus probability $\operatorname{Tr}J(C_{2,-})$. Since $|\operatorname{Tr}X|\le2\|X\|_F$ on $4\times4$ matrices and $\operatorname{Tr}J(C_{2,-}(D))=3/8$,

$$
\mathcal P_2\ge\frac38-2\frac{41}{800}=\frac{109}{400}.
$$

For $n\ge3$, (4.5) instead gives

$$
\mathcal P_n\ge\frac{1-\operatorname{Tr}J(R_n)}2
\ge\frac{1-2(11/20)^n}{2}
\ge\frac{2669}{8000}>\frac{109}{400}.
$$

This proves Theorem 4.1. The strict ball in (4.1), within the affine partial-trace constraint, is an open ball in a real space of dimension $16-4=12$. Positivity of every Choi matrix in it follows from $\lambda_{\min}J(E)\ge1/4-\varepsilon>0$. It therefore has positive measure in the full qubit CPTP body, including nonunital directions. It is not merely a neighbourhood within the three-dimensional Pauli simplex. $\square$

### A.2.4 Exact noncentral example

For Pauli probabilities $p=(26,25,25,24)/100$, the Choi distance is $\sqrt2/100<1/40$. At $n=2$, the unnormalized Bell weights of the two branches are

$$
w_+=\frac{(2502,1300,1300,1248)}{10000},\qquad
w_-=\frac{(0,1200,1200,1250)}{10000}.
$$

Their total weights are $127/200$ and $73/200$, respectively. For a Bell-diagonal positive matrix with weights $w_k$, the partial-transpose eigenvalues are $\frac12\sum_jw_j-w_k$, up to permutation. Thus the two minimum eigenvalues are $673/10000$ and $23/400$, and $\mathcal P_2=73/200$. All of these values are checked by exact rational arithmetic in the companion certificate.

## A.3 Retained exact singular frontier and the role of full Choi rank

For a Pauli channel $E_p(X)=\sum_{k=0}^3p_k\sigma_kX\sigma_k$, let $q_{n,k}$ be the $n$-fold Klein-group convolution of $p$. Appendix P derives the following criterion from the transfer identity and the standard Bell-diagonal separability condition:

$$
S_{n,\omega_+}\text{ is EB}
\quad\Longleftrightarrow\quad
2q_{n,k}+|1-2p_k|^n\le1\quad(k=0,1,2,3).
\tag{5.1}
$$

The existing general Pauli branch formulas in [R1] are the direct background for this reduction; these branch formulas themselves are not claimed as a new result.

Consider

$$
p_\varepsilon=\left(\frac\varepsilon2,\frac{1-\varepsilon}2,
\frac{1-\varepsilon}2,\frac\varepsilon2\right),
\qquad0<\varepsilon<\frac12.
\tag{5.2}
$$

Every $E_{p_\varepsilon}$ is EB and has strictly positive Choi matrix. Put $u=1-2\varepsilon$, $v=1-\varepsilon$. For every odd $n$, $S_{n,\omega_+}$ is EB. For even $n\ge2$,

$$
S_{n,\omega_+}\text{ is EB}
\quad\Longleftrightarrow\quad u^n+2v^n\le1,
\tag{5.3}
$$

and the negativity of its normalized Choi state is exactly

$$
\mathcal N(J(S_{n,\omega_+}))
=\frac{\max\{0,u^n+2v^n-1\}}4.
\tag{5.4}
$$

Here $\mathcal N(\rho)=(\|\rho^\Gamma\|_1-1)/2$, with the reference transposed and the entire receiver output on the other side. Odd-$n$ negativity is zero.

Let $x_\varepsilon>0$ solve $u^{x_\varepsilon}+2v^{x_\varepsilon}=1$, and let $N_\varepsilon$ be the first positive even integer for which (5.3) holds. Then

$$
N_\varepsilon=2\left\lceil\frac{x_\varepsilon}{2}\right\rceil,
\qquad
\lim_{\varepsilon\downarrow0}\varepsilon N_\varepsilon
=\log(1+\sqrt2).
\tag{5.5}
$$

This is a frontier along the even subsequence. Since all odd lengths are already EB, the full sequence need not be monotone before its final EB regime. The first index after which **all** later lengths are EB can differ from $N_\varepsilon$ by one; this convention does not affect the limit.

At $\varepsilon=0$, with balanced control, every even-length switch is perfectly correctable by reading the two flags and applying a Pauli correction. The two-use perfect-activation mechanism is known [R12]. The exact continuation to positive $\varepsilon$ demonstrates the lack of a uniform finite cutoff over strictly positive Choi channels: arbitrarily close to this boundary, an even length can retain Choi entanglement for arbitrarily many uses.

Full Choi rank is a sufficient condition, not a necessary characterization. It cannot be replaced just by primitivity. The channel $p=(0,1/3,1/3,1/3)$ is primitive, yet with balanced control, for every $n\ge2$ one receiver flag gives an exact identity branch of probability $[1+3(-1/3)^n]/4>0$. Thus the switch is never EB. Appendix P proves the statement and distinguishes this heralded property from deterministic or unassisted communication capacity.

## A.4 Capacity implication and exact source boundary

For every EB channel $H$, $Q(H)=P(H)=I_c^{\rm opt}(H)=0$, where $Q$ and $P$ are unassisted quantum and private classical capacities and $I_c^{\rm opt}$ is the maximum single-use coherent information over all input density matrices. To recall the reasoning, use the rank-one Kraus form $A_k=|\psi_k\rangle\langle\phi_k|$ supplied by the EB characterization [R8], absorbing normalization into $\phi_k$. Measuring the environment's Kraus label and preparing $|\psi_k\rangle$ simulates the receiver. Hence $H$ is antidegradable. The same holds for every tensor power. Data processing makes every private-information difference and coherent-information value nonpositive; constant classical ensembles and pure quantum inputs give zero. No positive asymptotic private or quantum transmission rate results.

Under Theorem 4.1, $E^n$ is EB because $E$ is EB, and the switch is EB with the control retained. Thus for each $n\ge2$,

$$
\delta_f=f(S_{n,\omega_+})-f(E^n)=0,
\qquad
\mathcal P_n\ge109/400,
\quad f\in\{Q,P,I_c^{\rm opt}\}.
\tag{6.1}
$$

The same nonempty full-dimensional ball works for every such $n$. This disproves the **per-functional quantum/private strong reading** of the measure-zero exception statement in [R1, Conjecture 1], for the two opposite orders. The precise target is the inspected arXiv v1. We verified the official publication metadata for Physical Review A 111, 012605 (2025), but not the journal full text; no claim is made that its wording is identical.

Three distinctions prevent a broader conclusion. First, EB channels can carry classical information, so (6.1) does not refute a classical-capacity assertion. Second, a hashing expression evaluated at a fixed maximally mixed input may be negative and may increase while the input-optimized coherent information stays zero; the two quantities must not be identified. Third, a non-EB channel need not have positive unassisted quantum capacity. In particular (5.3)-(5.5) describe entanglement survival, without asserting $Q>0$ at every pre-threshold point.

# Appendix P. Retained exact Pauli criteria and a sharp even-copy entanglement frontier

## P.1. Architecture, normalization, and prior results

We use the main manuscript's convention

\[
J(\mathcal T)=(\mathcal T\otimes\operatorname{id})
 (|\Omega\rangle\langle\Omega|),\qquad
|\Omega\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2},
\tag{P.1}
\]

with the output subsystem written first. For a channel, this Choi matrix has trace one. Choi matrices of the completely positive branch maps below are generally unnormalized.

For clarity, we recall the architecture. A single channel \(\mathcal E\) with Kraus operators \(K_i\) is used \(n\ge2\) times. Only the order \((1,\ldots,n)\) and its complete reversal \((n,\ldots,1)\) are coherently superposed. For a word \(w=(i_1,\ldots,i_n)\), set

\[
F_w=K_{i_1}\cdots K_{i_n},\qquad
B_w=K_{i_n}\cdots K_{i_1}.
\]

The control state \(\omega\) is fixed independently of the message and of its reference system. The receiver retains the target and the control. Define

\[
\begin{aligned}
\mathcal C_{n,\pm}(X)
 &=\frac14\sum_w(F_w\pm B_w)X(F_w\pm B_w)^\dagger,\\
\mathcal R_n(X)&=\sum_w F_wXB_w^\dagger.
\end{aligned}
\tag{P.2}
\]

Reversal of the summation word gives the identities established in the main manuscript,

\[
\mathcal C_{n,\pm}
 =\frac{\mathcal E^n\pm\mathcal R_n}{2},\qquad
\mathcal S_{n,\omega}(X)
 =\mathcal C_{n,+}(X)\otimes\omega
  +\mathcal C_{n,-}(X)\otimes Z\omega Z.
\tag{P.3}
\]

For the balanced control \(\omega_+=|+\rangle\langle+|\), the flags in (P.3) are the orthogonal states \(|+\rangle\) and \(|-\rangle\). We abbreviate \(\mathcal S_{n,+}=\mathcal S_{n,\omega_+}\). Such a flagged channel is entanglement breaking (EB) exactly when both branch Choi matrices are separable: sufficiency follows by adjoining a receiver-side flag to each separable matrix, and necessity follows by locally projecting the output onto either flag. For a general fixed \(\omega\), separability of both branches remains sufficient; we do not assert necessity.

The two-copy branch decomposition and Pauli branch formulas are established results in the switch literature [R2]. Wu et al. already compute forward/reverse Pauli switch branches for arbitrary copy number in the retrieved arXiv version [R1]. We provide an explicit transfer-matrix derivation in the present normalization, then extract an exact separability condition and analyze its consequences. We do not present the underlying Pauli diagonalization, the existence of nonactivating channels, or the known two-copy perfect-activation examples as new results. The use of a growing set of cyclic orders or of recursive superswitches is outside the architecture (P.2); their capabilities are not constrained by this appendix [R3, R10].

## P.2. Diagonalizing the reverse-order transfer

Let

\[
\mathcal E_p(X)=\sum_{k=0}^3p_k\sigma_kX\sigma_k,
\qquad p_k\ge0,\qquad\sum_{k=0}^3p_k=1,
\tag{P.4}
\]

where \(\sigma_0=I\), \(\sigma_1=X\), \(\sigma_2=Y\), and \(\sigma_3=Z\). Write

\[
|\beta_k\rangle=(\sigma_k\otimes I)|\Omega\rangle,
\qquad \Pi_k=|\beta_k\rangle\langle\beta_k|.
\tag{P.5}
\]

The phase of \(|\beta_2\rangle\) is immaterial. In the usual Bell notation these projectors correspond to \(\Phi^+,\Psi^+,\Psi^-,\Phi^-\), respectively. In particular,

\[
J(\mathcal E_p)=\sum_{k=0}^3p_k\Pi_k.
\]

The reverse-order transfer operator is

\[
A_p=\sum_{k=0}^3 K_k\otimes K_k^\dagger
   =\sum_{k=0}^3p_k\sigma_k\otimes\sigma_k,
\qquad K_k=\sqrt{p_k}\sigma_k.
\tag{P.6}
\]

The three nontrivial tensor products in (P.6) commute and are diagonal in the Bell basis. Define

\[
\mu_0=2p_0-1,\qquad \mu_i=1-2p_i\quad(1\le i\le3).
\tag{P.7}
\]

The diagonalization is explicit:

| Bell projector | \(X\otimes X\) | \(Y\otimes Y\) | \(Z\otimes Z\) | Eigenvalue of \(A_p\) |
|---|---:|---:|---:|---|
| \(\Pi_0\), \(\Phi^+\) | \(+1\) | \(-1\) | \(+1\) | \(p_0+p_1-p_2+p_3=\mu_2\) |
| \(\Pi_1\), \(\Psi^+\) | \(+1\) | \(+1\) | \(-1\) | \(p_0+p_1+p_2-p_3=\mu_3\) |
| \(\Pi_2\), \(\Psi^-\) | \(-1\) | \(-1\) | \(-1\) | \(p_0-p_1-p_2-p_3=\mu_0\) |
| \(\Pi_3\), \(\Phi^-\) | \(-1\) | \(+1\) | \(+1\) | \(p_0-p_1+p_2+p_3=\mu_1\) |

Consequently,

\[
A_p^n=\mu_2^n\Pi_0+\mu_3^n\Pi_1
      +\mu_0^n\Pi_2+\mu_1^n\Pi_3.
\tag{P.8}
\]

To relate this operator to the physical cross term, use output indices \(a,b\) and input indices \(i,j\). The Choi definition and the expansion of \(A_p^n\) give

\[
\begin{aligned}
J(\mathcal R_n)_{a i,b j}
 &=\frac12\sum_w(F_w)_{a i}
                  \overline{(B_w)_{b j}}\\
 &=\frac12(A_p^n)_{a j,i b}.
\end{aligned}
\tag{P.9}
\]

Thus the required operation is a particular reshuffling of four indices, with a factor \(1/2\) from the normalized maximally entangled state. It is not partial transpose of \(A_p^n\).

For completeness, if \(\mathscr R\) denotes the reshuffling
\(\mathscr R(M)_{a i,b j}=M_{a j,i b}\), its action on the Bell-diagonal subspace is

\[
\frac12\mathscr R\!\left(\sum_{j=0}^3\alpha_j\Pi_j\right)
 =\sum_{k=0}^3 r_k\Pi_k,\qquad
\begin{pmatrix}r_0\\r_1\\r_2\\r_3\end{pmatrix}
 =\frac14
 \begin{pmatrix}
 1&1&1&1\\
 1&1&-1&-1\\
 -1&1&-1&1\\
 1&-1&-1&1
 \end{pmatrix}
 \begin{pmatrix}\alpha_0\\\alpha_1\\\alpha_2\\\alpha_3\end{pmatrix}.
\tag{P.10}
\]

Equation (P.10) follows by substituting the four projectors (P.5) into the component definition of \(\mathscr R\). Substituting the eigenvalues in (P.8) now yields

\[
J(\mathcal R_n)=\sum_{k=0}^3r_{n,k}\Pi_k,
\tag{P.11}
\]

where

\[
\begin{aligned}
r_{n,0}&=\frac{\mu_0^n+\mu_1^n+\mu_2^n+\mu_3^n}{4},\\
r_{n,i}&=\frac{-\mu_0^n-\mu_i^n+\mu_j^n+\mu_k^n}{4},
\quad \{i,j,k\}=\{1,2,3\}.
\end{aligned}
\tag{P.12}
\]

The coefficients in (P.12) may be negative, because \(\mathcal R_n\) need not be completely positive. Their sum is

\[
t_n=\operatorname{Tr}J(\mathcal R_n)
   =\frac{-\mu_0^n+\mu_1^n+\mu_2^n+\mu_3^n}{2}.
\tag{P.13}
\]

In particular,

\[
2r_{n,0}-t_n=\mu_0^n,\qquad
2r_{n,i}-t_n=-\mu_i^n\quad(1\le i\le3).
\tag{P.14}
\]

## P.3. Sequential convolution and an exact EB criterion

Modulo phases, the Pauli labels form the Klein four-group. Let \(q_{n,k}\) be the \(n\)-fold convolution of \(p\) on that group. Phases cancel in conjugation, so

\[
\mathcal E_p^n(X)=\sum_{k=0}^3q_{n,k}\sigma_kX\sigma_k,
\qquad J(\mathcal E_p^n)=\sum_{k=0}^3q_{n,k}\Pi_k.
\tag{P.15}
\]

An entirely explicit expression uses the Bloch eigenvalues

\[
\lambda_1=p_0+p_1-p_2-p_3,\quad
\lambda_2=p_0-p_1+p_2-p_3,\quad
\lambda_3=p_0-p_1-p_2+p_3.
\tag{P.16}
\]

Fourier inversion on the Klein group gives

\[
\begin{aligned}
q_{n,0}&=\frac{1+\lambda_1^n+\lambda_2^n+\lambda_3^n}{4},\\
q_{n,1}&=\frac{1+\lambda_1^n-\lambda_2^n-\lambda_3^n}{4},\\
q_{n,2}&=\frac{1-\lambda_1^n+\lambda_2^n-\lambda_3^n}{4},\\
q_{n,3}&=\frac{1-\lambda_1^n-\lambda_2^n+\lambda_3^n}{4}.
\end{aligned}
\tag{P.17}
\]

By (P.3), the nonnegative Bell coefficients of each branch are

\[
w_{n,k}^{\pm}=\frac{q_{n,k}\pm r_{n,k}}2,
\qquad
\sum_{k=0}^3w_{n,k}^{\pm}=\frac{1\pm t_n}{2}.
\tag{P.18}
\]

**Proposition P.1 (exact criterion at a given copy number).** For any probability vector \(p\) and any integer \(n\ge2\), the balanced-control channel \(\mathcal S_{n,+}\) is EB if and only if

\[
\boxed{\quad
2q_{n,k}+|1-2p_k|^n\le1
\quad\text{for every }k\in\{0,1,2,3\}.
\quad}
\tag{P.19}
\]

If (P.19) holds, \(\mathcal S_{n,\omega}\) is EB for every fixed control state \(\omega\).

**Proof.** For an unnormalized positive Bell-diagonal matrix \(W=\sum_kw_k\Pi_k\), the eigenvalues of its partial transpose are, up to permutation,

\[
\frac12\sum_jw_j-w_k\qquad(k=0,1,2,3).
\tag{P.20}
\]

This follows directly from the Pauli expansions of the four Bell projectors. In dimension \(2\otimes2\), positivity of the partial transpose is equivalent to separability [R9]; scaling proves the same statement for unnormalized matrices, including the zero matrix. Therefore both branches are separable precisely when

\[
2w_{n,k}^{+}\le\sum_jw_{n,j}^{+},\qquad
2w_{n,k}^{-}\le\sum_jw_{n,j}^{-}
\]

for all \(k\). After (P.18), these two inequalities are equivalent to

\[
2q_{n,k}-1\le t_n-2r_{n,k},\qquad
2q_{n,k}-1\le2r_{n,k}-t_n,
\]

or

\[
2q_{n,k}+|2r_{n,k}-t_n|\le1.
\]

Using (P.14) gives (P.19). The flag argument following (P.3) proves necessity and sufficiency for balanced control, and sufficiency for any fixed control. \(\square\)

The separability theorem is applied to each branch's two-qubit Choi matrix. It is not applied to the complete input-versus-output partition, whose receiver dimension is four.

Because a linear map with Choi matrix \(\sum_kr_k\Pi_k\) is \(X\mapsto\sum_kr_k\sigma_kX\sigma_k\), the trace \(\operatorname{Tr}\mathcal R_n(\rho)=t_n\) is independent of the density matrix \(\rho\). The order witness defined as the largest minus-flag probability in the balanced-control experiment [R1] is consequently

\[
P_n=\frac{1-t_n}{2}.
\tag{P.21}
\]

## P.4. An interior EB family with a sharp parity-dependent frontier

Consider

\[
p_\varepsilon=
\left(\frac\varepsilon2,\frac{1-\varepsilon}2,
      \frac{1-\varepsilon}2,\frac\varepsilon2\right),
\qquad 0<\varepsilon<\frac12.
\tag{P.22}
\]

Every probability in (P.22) is positive, so the constituent channel has strictly positive Choi matrix, with

\[
\lambda_{\min}J(\mathcal E_\varepsilon)=\varepsilon/2.
\tag{P.23}
\]

It is also EB: its largest Bell weight is \((1-\varepsilon)/2<1/2\). More directly, \(\mathcal E_\varepsilon\) completely dephases in the \(Z\) basis and then flips the resulting classical bit with probability \(1-\varepsilon\). All of its sequential powers are therefore EB.

Set

\[
a=1-2\varepsilon,\qquad b=1-\varepsilon.
\tag{P.24}
\]

Both \(a\) and \(b\) lie strictly between zero and one. For this family,

\[
(\lambda_1,\lambda_2,\lambda_3)=(0,0,-a),\qquad
(\mu_0,\mu_1,\mu_2,\mu_3)=(-b,\varepsilon,\varepsilon,b),
\tag{P.25}
\]

and

\[
q_{n,0}=q_{n,3}=\frac{1+(-a)^n}{4},\qquad
q_{n,1}=q_{n,2}=\frac{1-(-a)^n}{4}.
\tag{P.26}
\]

**Proposition P.2 (exact parity classification).** For (P.22), every odd-copy balanced-control switch is EB. For even \(n\ge2\),

\[
\mathcal S_{n,+}\text{ is EB}
\quad\Longleftrightarrow\quad
(1-2\varepsilon)^n+2(1-\varepsilon)^n\le1.
\tag{P.27}
\]

Whenever the balanced-control switch is EB, the switch with any fixed control state is EB.

**Proof.** Substitution into (P.19) leaves only two distinct conditions,

\[
(-a)^n+2b^n\le1,\qquad
-(-a)^n+2\varepsilon^n\le1.
\tag{P.28}
\]

For odd \(n\), the first condition is \(2b^n\le1+a^n\). It follows from \(b=(1+a)/2\) and the convexity of \(x\mapsto x^n\) on \([0,1]\). The second condition follows from

\[
a^n+2\varepsilon^n\le a+2\varepsilon=1.
\]

For even \(n\), the second condition in (P.28) is automatic, since
\(-a^n+2\varepsilon^n\le2\varepsilon^n\le1\). The first is exactly (P.27). Proposition P.1 completes the proof. \(\square\)

This classification is not a monotonicity statement in all integer copy numbers: entanglement is absent at every odd copy number. The threshold below concerns the even subsequence.

### P.4.1. Exact partial-transpose eigenvalue and negativity

For even \(n\), equations (P.12) and (P.25) give

\[
r_{n,0}=\frac{b^n+\varepsilon^n}{2},\qquad
r_{n,3}=\frac{\varepsilon^n-b^n}{2},\qquad
r_{n,1}=r_{n,2}=0,
\tag{P.29}
\]

so the branch weights are

\[
\begin{aligned}
w_{n,0}^{\pm}
 &=\frac{1+a^n\pm2b^n\pm2\varepsilon^n}{8},\\
w_{n,3}^{\pm}
 &=\frac{1+a^n\mp2b^n\pm2\varepsilon^n}{8},\\
w_{n,1}^{\pm}=w_{n,2}^{\pm}
 &=\frac{1-a^n}{8}.
\end{aligned}
\tag{P.30}
\]

The largest plus-branch weight is \(w_{n,0}^{+}\); the largest minus-branch weight is \(w_{n,3}^{-}\). Indeed, each exceeds the other weight with label \(0\) or \(3\) by \(b^n/2\), and its difference from \((1-a^n)/8\) is nonnegative. The branch traces are \((1\pm\varepsilon^n)/2\). Substitution into (P.20) proves that both branches have the same least partial-transpose eigenvalue,

\[
\boxed{\quad
\nu_n=\frac{1-a^n-2b^n}{8}.
\quad}
\tag{P.31}
\]

For a positive Bell-diagonal matrix, at most one of the four numbers in (P.20) can be negative: two weights strictly greater than half the total weight cannot coexist. Therefore each branch has precisely one negative eigenvalue when \(\nu_n<0\), and none when \(\nu_n\ge0\).

Let \(\Gamma\) be partial transpose on the input reference, and define the negativity of the complete normalized Choi state by

\[
\mathcal N(J)=\frac{\|J^\Gamma\|_1-1}{2}.
\]

The two flags remain orthogonal after \(\Gamma\). Their trace norms add, so (P.31) gives the exact expression

\[
\boxed{\quad
\mathcal N\!\left(J(\mathcal S_{n,+})\right)
=\begin{cases}
0,&n\text{ odd},\\[2mm]
\dfrac{\max\{0,a^n+2b^n-1\}}4,&n\text{ even}.
\end{cases}
\quad}
\tag{P.32}
\]

Equation (P.32) concerns entanglement across the input-reference versus complete receiver-output partition. In particular, a strictly positive value proves that the channel is not EB. It does not by itself establish positive unassisted quantum capacity or private capacity. On the EB side, the standard zero-capacity consequences do apply.

### P.4.2. Unique threshold and divergent even-copy lifetime

For each fixed \(\varepsilon\in(0,1/2)\), define

\[
f_\varepsilon(x)=(1-2\varepsilon)^x
                   +2(1-\varepsilon)^x\qquad(x\ge0).
\tag{P.33}
\]

This continuous function is strictly decreasing, satisfies \(f_\varepsilon(0)=3\), and tends to zero. Hence there is a unique real number \(x_\varepsilon>0\) such that

\[
f_\varepsilon(x_\varepsilon)=1.
\tag{P.34}
\]

The first EB even copy number is exactly

\[
n_{\mathrm{even}}(\varepsilon)
 =2\left\lceil\frac{x_\varepsilon}{2}\right\rceil.
\tag{P.35}
\]

Every even \(n\lt x_\varepsilon\) has strictly positive negativity; every even \(n\ge x_\varepsilon\) is EB. Equality at the threshold is included in the EB side. Since \(x_\varepsilon>0\), (P.35) is always at least two. For example, the two-copy switch is EB exactly when \(\varepsilon\ge1/3\), as follows by factoring

\[
f_\varepsilon(2)-1
 =6\varepsilon^2-8\varepsilon+2
 =2(3\varepsilon-1)(\varepsilon-1).
\]

**Proposition P.3 (sharp small-noise scale).** The real and integer thresholds obey

\[
\boxed{\quad
\lim_{\varepsilon\downarrow0}\varepsilon x_\varepsilon
 =\lim_{\varepsilon\downarrow0}
     \varepsilon n_{\mathrm{even}}(\varepsilon)
 =\log(1+\sqrt2).
\quad}
\tag{P.36}
\]

**Proof.** For every fixed \(t>0\),

\[
f_\varepsilon(t/\varepsilon)
 \longrightarrow e^{-2t}+2e^{-t}=:g(t).
\tag{P.37}
\]

The function \(g\) is strictly decreasing. Solving \(g(c)=1\) by setting \(y=e^{-c}\) gives \(y^2+2y-1=0\), whence \(y=\sqrt2-1\) and \(c=\log(1+\sqrt2)\). For any \(0\lt h\lt c\), one has \(g(c-h)>1>g(c+h)\). Equation (P.37) then implies, for sufficiently small \(\varepsilon\),

\[
f_\varepsilon((c-h)/\varepsilon)>1
 >f_\varepsilon((c+h)/\varepsilon).
\]

Monotonicity and (P.34) place \(\varepsilon x_\varepsilon\) between \(c-h\) and \(c+h\). This proves the first limit. Finally,

\[
0\le n_{\mathrm{even}}(\varepsilon)-x_\varepsilon<2
\]

proves the second. \(\square\)

Every member of (P.22) satisfies the main manuscript's full-Choi-rank hypothesis, yet the even-copy threshold is unbounded as that rank condition degenerates at \(\varepsilon=0\). Thus a universal finite cutoff cannot hold over the entire interior of the qubit channel set without quantitative control of distance to its boundary. In terms of the smallest Choi eigenvalue \(\eta_\varepsilon=\varepsilon/2\), (P.36) reads

\[
\eta_\varepsilon n_{\mathrm{even}}(\varepsilon)
 \longrightarrow \frac12\log(1+\sqrt2).
\tag{P.38}
\]

### P.4.3. The order witness and the singular boundary

Equations (P.13), (P.21), and (P.25) give

\[
\boxed{\quad
P_n=
\begin{cases}
\dfrac{1-b^n-\varepsilon^n}{2},&n\text{ odd},\\[2mm]
\dfrac{1-\varepsilon^n}{2},&n\text{ even}.
\end{cases}
\quad}
\tag{P.39}
\]

For \(0<\varepsilon<1/2\), both subsequences converge to \(1/2\), although (P.27) eventually holds and the complete switch becomes EB. Thus the order witness and the persistence of reference-to-receiver entanglement have different asymptotic behavior.

At the boundary \(\varepsilon=0\), the channel is

\[
\mathcal E_0(\rho)=\tfrac12X\rho X+\tfrac12Y\rho Y.
\tag{P.40}
\]

For every even \(n\), substitution into (P.18) yields

\[
\mathcal C_{n,+}(\rho)=\tfrac12\rho,\qquad
\mathcal C_{n,-}(\rho)=\tfrac12Z\rho Z.
\tag{P.41}
\]

With balanced control, the receiver measures the orthogonal flag and applies \(Z\) exactly when the minus flag occurs. This recovers the identity channel deterministically. The two-copy instance is the known perfect-activation channel of [R12]; (P.41) records its elementary all-even extension within the present formulas.

For odd \(n\), one instead has

\[
\mathcal C_{n,+}=\mathcal E_0,
\qquad \mathcal C_{n,-}=0,
\tag{P.42}
\]

so the switch is EB. The witness is \(P_n=1/2\) for even \(n\) and \(P_n=0\) for odd \(n\). The receiver correction in (P.41) uses orthogonal flags; it is not asserted for an arbitrary, possibly incoherent control state.

## P.5. A primitive rank-three counterexample to weakening the hypothesis

Ordinary convergence of \(\mathcal E^n\) to a faithful reset channel does not imply decay of the cross-order transfer. The following explicit boundary example isolates this distinction.

**Proposition P.4.** Let

\[
p_*=(0,1/3,1/3,1/3),\qquad
\mathcal E_*(\rho)=\tfrac13(X\rho X+Y\rho Y+Z\rho Z).
\tag{P.43}
\]

Then \(\mathcal E_*\) is primitive, is itself EB, and has Choi rank three. Nevertheless, for every \(n\ge2\), its balanced forward/reverse switch is not EB and contains a heralded identity branch of probability

\[
u_n=\frac{1+3(-1/3)^n}{4}>0.
\tag{P.44}
\]

**Proof.** The Bloch eigenvalues of \(\mathcal E_*\) are all \(-1/3\), so every state converges under iteration to \(I/2\), its unique fixed state. Equivalently, this is a primitive channel. Its Choi eigenvalues are \(0,1/3,1/3,1/3\); hence it has rank three and is EB by (P.20).

Let \(z_n=(-1/3)^n\). Equations (P.17) and (P.7) give

\[
q_{n,0}=u_n=\frac{1+3z_n}{4},\qquad
q_{n,i}=\frac{1-z_n}{4}\quad(1\le i\le3),
\]

and

\[
\mu_0=-1,\qquad \mu_1=\mu_2=\mu_3=1/3.
\tag{P.45}
\]

Substituting into (P.12) gives the exact relations

\[
r_{n,0}=(-1)^nq_{n,0},\qquad
r_{n,i}=-(-1)^nq_{n,i}\quad(1\le i\le3).
\tag{P.46}
\]

For even \(n\), the plus branch is \(u_n\operatorname{id}\), and its other three Bell weights vanish. For odd \(n\), the minus branch has exactly this form. The opposite branch in either parity is \((1-u_n)\mathcal E_*\). Thus one orthogonal output flag heralds an identity channel with probability \(u_n\), while the other branch is EB. For even \(n\ge2\), \(u_n>1/4\); for odd \(n\ge3\), \(u_n\ge2/9\). In particular, the identity branch is nonzero for every permitted \(n\), and its entangled Choi matrix precludes the complete switch from being EB. \(\square\)

The success probability in (P.44) tends to \(1/4\), and the complete Choi negativity is \(u_n/2\), tending to \(1/8\). The persistent transfer eigenvalue \(\mu_0=-1\) in (P.45) explains why the ordinary primitive-channel limit is insufficient. Ordinary eventual-EB theory concerns sequential powers [R5]; it does not by itself control this additional transfer operator.

The two-copy heralded-distillation mechanism for Pauli channels with a vanishing identity weight is already part of the established channel-distillation literature [R10]. Proposition P.4 is used here as an explicit hypothesis-boundary calculation, not as a claim that this mechanism was first discovered in the present work.

## P.6. Scope of the conclusions

Proposition P.1 is an exact finite-copy criterion for entanglement breaking with balanced control. The family (P.22) gives an exact negativity formula, a unique threshold on the even subsequence, and the asymptotic constant in (P.36). Proposition P.4 shows that replacing strict Choi positivity by ordinary primitivity invalidates the main eventual-switch conclusion.

All necessity statements concern the fixed balanced control that makes the two flags orthogonal. The EB sufficiency statements hold for every fixed message-independent control. The analysis neither uses nor permits an additional message-carrying input in the control. No conclusion is asserted for a growing number of coherent orders, recursive superswitches, or arbitrary controlled circuits. Non-EB on its own is not identified with positive unassisted quantum or private capacity.

The Pauli branch calculations have close prior sources [R1, R2], and the boundary activation mechanisms have known two-copy instances [R12, R10]. The general criterion and critical-family analysis are therefore retained as explicit mathematical results in an exploratory appendix, without a claim that the literature search has established their first occurrence or their independent publication significance.



# References

**[R1]** Z. Wu, J. Fullwood, Z. Ma, S. Zhou, Q. Zhao and G. Chiribella. *General Communication Enhancement via the Quantum Switch*. Inspected source: [arXiv:2407.02726v1](https://arxiv.org/html/2407.02726v1), 3 July 2024, main text and Appendix B. Publication metadata: *Physical Review A* **111**, 012605 (2025), [doi:10.1103/PhysRevA.111.012605](https://doi.org/10.1103/PhysRevA.111.012605). Published full-text wording not verified.

**[R2]** A. Mitra, H. Badhani and S. Ghosh. *Improvement in quantum communication using quantum switch*. *Physica Scripta* **98**, 045101 (2023), [doi:10.1088/1402-4896/acbcf7](https://doi.org/10.1088/1402-4896/acbcf7). Inspected [arXiv:2108.14001v6](https://arxiv.org/html/2108.14001v6), Eqs. (8)-(11) and completely useless channels.

**[R3]** G. Chiribella, M. Wilson and H. F. Chau. *Quantum and Classical Data Transmission through Completely Depolarizing Channels in a Superposition of Cyclic Orders*. *Physical Review Letters* **127**, 190502 (2021), [doi:10.1103/PhysRevLett.127.190502](https://doi.org/10.1103/PhysRevLett.127.190502). Inspected [arXiv:2005.00618v5](https://arxiv.org/pdf/2005.00618), including the two-order limitation and cyclic-order architecture.

**[R4]** M. Wilson and G. Chiribella. *A Diagrammatic Approach to Information Transmission in Generalised Switches*. *Electronic Proceedings in Theoretical Computer Science* **340**, 333-348 (2021), [doi:10.4204/EPTCS.340.17](https://doi.org/10.4204/EPTCS.340.17). Inspected [arXiv:2003.08224v3](https://arxiv.org/html/2003.08224v3).

**[R5]** E. P. Hanson, C. Rouzé and D. Stilck França. *Eventually Entanglement Breaking Markovian Dynamics: Structure and Characteristic Times*. *Annales Henri Poincaré* **21**, 1517-1571 (2020), [doi:10.1007/s00023-020-00906-4](https://doi.org/10.1007/s00023-020-00906-4). Inspected [publisher full text](https://link.springer.com/article/10.1007/s00023-020-00906-4), especially Lemma 2.2, Proposition 3.1 and Remark 8.

**[R6]** L. Lami and V. Giovannetti. *Entanglement-Saving Channels*. *Journal of Mathematical Physics* **57**, 032201 (2016), [doi:10.1063/1.4942495](https://doi.org/10.1063/1.4942495). Inspected [arXiv:1505.00461](https://arxiv.org/pdf/1505.00461), including Section V and the measure-zero discussion of ordinary entanglement-saving iterations.

**[R7]** L. Gurvits and H. Barnum. *Largest separable balls around the maximally mixed bipartite quantum state*. *Physical Review A* **66**, 062311 (2002), [doi:10.1103/PhysRevA.66.062311](https://doi.org/10.1103/PhysRevA.66.062311). Inspected [arXiv:quant-ph/0204159](https://arxiv.org/pdf/quant-ph/0204159), Theorem 1.

**[R8]** M. Horodecki, P. W. Shor and M. B. Ruskai. *Entanglement Breaking Channels*. *Reviews in Mathematical Physics* **15**, 629-641 (2003), [doi:10.1142/S0129055X03001709](https://doi.org/10.1142/S0129055X03001709). Inspected [arXiv:quant-ph/0302031v2](https://arxiv.org/pdf/quant-ph/0302031).

**[R9]** M. Horodecki, P. Horodecki and R. Horodecki. *Separability of mixed states: necessary and sufficient conditions*. *Physics Letters A* **223**, 1-8 (1996), [doi:10.1016/S0375-9601(96)00706-2](https://doi.org/10.1016/S0375-9601(96)00706-2). Inspected [arXiv:quant-ph/9605038v2](https://arxiv.org/pdf/quant-ph/9605038).

**[R10]** S. Kechrimparis, J. Moran and H. Kwon. *Probabilistic channel distillation via indefinite causal order*. *Physical Review Research* **7**, 043257 (2025), [doi:10.1103/mvrg-yj3l](https://doi.org/10.1103/mvrg-yj3l). Inspected [arXiv:2501.13696v1](https://arxiv.org/pdf/2501.13696). Its recursive superswitch resource is outside the present theorem.

**[R11]** M. Caleffi, K. Simonov and A. S. Cacciapuoti. *Beyond Shannon Limits: Quantum Communications through Quantum Paths*. *IEEE Journal on Selected Areas in Communications* **41**, 2707-2724 (2023), [doi:10.1109/JSAC.2023.3288263](https://doi.org/10.1109/JSAC.2023.3288263). Inspected [arXiv:1912.08575v2](https://arxiv.org/pdf/1912.08575), the Pauli-switch section; additional two-use background.

**[R12]** G. Chiribella, M. Banik, S. S. Bhattacharya, T. Guha, M. Alimuddin, A. Roy, S. Saha, S. Agrawal and G. Kar. *Indefinite causal order enables perfect quantum communication with zero capacity channels*. *New Journal of Physics* **23**, 033039 (2021), [doi:10.1088/1367-2630/abe7a0](https://doi.org/10.1088/1367-2630/abe7a0). [arXiv:1810.10457](https://arxiv.org/abs/1810.10457). Prior source for the two-use perfectly correctable boundary example.


**[R13]** V. Zauner, D. Draxler, L. Vanderstraeten, M. Degroote, J. Haegeman, M. M. Rams, V. Stojevic, N. Schuch and F. Verstraete. *Transfer matrices and excitations with matrix product states*. *New Journal of Physics* **17**, 053002 (2015). [doi:10.1088/1367-2630/17/5/053002](https://doi.org/10.1088/1367-2630/17/5/053002). Publisher Section 2.2 inspected for mixed-transfer gauge equivalence; no complete-paper access claim is needed.

**[R14]** F. Pollmann, A. M. Turner, E. Berg and M. Oshikawa. *Entanglement spectrum of a topological phase in one dimension*. *Physical Review B* **81**, 064439 (2010). [doi:10.1103/PhysRevB.81.064439](https://doi.org/10.1103/PhysRevB.81.064439). Inspected [arXiv:0910.1811v2](https://arxiv.org/pdf/0910.1811v2), Section IV.A, equations (10)-(12), for reflection phase and transpose parity.

**[R15]** J. I. Cirac, D. Pérez-García, N. Schuch and F. Verstraete. *Matrix product states and projected entangled pair states: Concepts, symmetries, theorems*. *Reviews of Modern Physics* **93**, 045003 (2021). [doi:10.1103/RevModPhys.93.045003](https://doi.org/10.1103/RevModPhys.93.045003). Inspected [arXiv:2011.12127v2](https://arxiv.org/pdf/2011.12127v2), Sections III.A.1 and IV.A.3.

**[R16]** R. F. Werner. *Quantum states with Einstein-Podolsky-Rosen correlations admitting a hidden-variable model*. *Physical Review A* **40**, 4277-4281 (1989). [doi:10.1103/PhysRevA.40.4277](https://doi.org/10.1103/PhysRevA.40.4277). The separability fact used here is also proved directly in Section 5; title and publication metadata were checked.

**[R17]** Z. Liu, M. Yang and G. Chiribella. *Quantum communication through devices with indefinite input-output direction*. *New Journal of Physics* **25**, 043017 (2023). [doi:10.1088/1367-2630/acc8f2](https://doi.org/10.1088/1367-2630/acc8f2). Inspected [published author-institution copy](https://api.repository.cam.ac.uk/server/api/core/bitstreams/6f1a0451-798a-4d69-88e5-b59cd89f9dbc/content), Section 3 and Appendix C.2, especially equations (C10)-(C13).

**[R18]** G. Chiribella and Z. Liu. *Quantum operations with indefinite time direction*. *Communications Physics* **5**, 190 (2022). [doi:10.1038/s42005-022-00967-3](https://doi.org/10.1038/s42005-022-00967-3). Inspected publisher excerpts for the time-flip definition and resource distinction; full supplementary proof not inspected.

**[R19]** T. Kato. *Perturbation Theory for Linear Operators*. Springer, 1995 reprint of the second edition (1976). [doi:10.1007/978-3-642-66282-9](https://doi.org/10.1007/978-3-642-66282-9). Standard isolated finite-matrix eigenvalue perturbation; the derivative and uniform complementary-power argument used here are explicitly supplied in Section 5.

**[R20]** D. Pérez-García, M. M. Wolf, M. Sanz, F. Verstraete and J. I. Cirac. *String Order and Symmetries in Quantum Spin Lattices*. *Physical Review Letters* **100**, 167202 (2008). [doi:10.1103/PhysRevLett.100.167202](https://doi.org/10.1103/PhysRevLett.100.167202). Inspected [arXiv:0802.0447v1](https://arxiv.org/pdf/0802.0447v1), Lemma 1, as a mixed-transfer symmetry precursor.


**[R21]** R. F. Werner and A. S. Holevo. *Counterexample to an additivity conjecture for output purity of quantum channels*. *Journal of Mathematical Physics* **43**, 4353-4357 (2002). [doi:10.1063/1.1498491](https://doi.org/10.1063/1.1498491). Inspected [arXiv:quant-ph/0203003v1](https://arxiv.org/pdf/quant-ph/0203003), Section II, equations (6)-(7), for the channel and antisymmetric Kraus representation; final journal text not independently inspected.

**[R22]** O. A. D. Molitor, A. H. A. Malavazi, R. D. Baldijao, A. C. Orthey Jr., I. L. Paiva and P. R. Dieguez. *Quantum switch instabilities with an open control*. *Communications Physics* **7**, 373 (2024). [doi:10.1038/s42005-024-01843-y](https://doi.org/10.1038/s42005-024-01843-y). Inspected the [published eleven-page PDF](https://d-nb.info/135543954X/34), equations (14)-(18): the repeated interaction is with the control environment after a two-slot switch.
