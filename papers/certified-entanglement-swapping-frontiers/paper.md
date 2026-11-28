---
title: "Fidelity certification for entanglement swapping"
subtitle: "Sharp conditional qubit laws and conservative Pauli bounds"
date: "28 November 2026"
lang: en-US
fontsize: 10pt
geometry: margin=22mm
colorlinks: true
linkcolor: MidnightBlue
urlcolor: MidnightBlue
toc: false
toc-depth: 2
---

# Abstract

Link fidelity is a compact description of a quantum resource, but it does not specify how errors combine or how conditioning changes their normalization. We study what can be guaranteed from such incomplete descriptions in ideal entanglement swapping. For independent binary Pauli blocks, we give an explicit physical reduction and exact finite extremum formula. Classical coding inequalities then yield a pointwise maximal conservative multiplicative calibration and a sharp one-sided bound on isotropic overestimation proportional to the sum of squared link infidelities. We identify the inherited coding content rather than treating its quantum reformulation as a new coding theorem. For a specified Bell outcome on two independent qubit links of the form $\rho_i=p\Phi+(1-p)\sigma_i$ with common fidelity $F$, we prove an attained two-variable formula for the worst conditional fidelity whenever $1/2\le(F-p)/(1-p)<1$; the perfect-input endpoint is immediate. Threshold certification reduces exactly to convex minimization, with no replacement of independent physical inputs by a larger semidefinite feasible set. For the unrestricted-fidelity resource class with no positive ideal floor, we prove the exact conditional lower endpoint for every independent qubit chain: the squared cosine of the total link trace angle, clipped at a right angle. A new normalized-product inequality controls arbitrary complex qubit filters, and explicit higher-dimensional counterexamples show why trace-preserving channel bounds alone do not imply this result. We also prove the orthogonal-residual boundary formula and provide an exact rational certificate for a representative interior instance. Statements about conditional fidelity retain the corresponding success probability and do not assert a communication-rate improvement.

# Introduction and statement map

In a quantum repeater, elementary entangled links are connected by Bell measurements. Two natural performance questions use different data. An averaged protocol retains every measurement outcome after its prescribed correction. A conditional protocol selects a particular measurement event. Even when both protocols begin with the same link fidelities, their endpoint guarantees need not agree, because the probability of a selected event can depend on the unobserved structure of the links.

Bowen and Bose [BB01] identify the Pauli channel implemented by standard teleportation from the Bell components of its resource. Davies, Avis and Wehner [DAW25] analyze the accuracy of twirled approximations in repeater chains, distinguishing averaged and postselected outputs. Their work motivates the two certification questions treated here. The latter problem also appears in Chapter 6 of Davies's doctoral dissertation [D26]. We use its physical assumptions explicitly: independent link states, ideal Bell measurements and known corrections. An average-state formula is never substituted for a conditional-state formula.

Our mathematical statements separate three kinds of content. The channel reduction and the character expansion are background tools supplied with proofs. The positive-bias envelope, its homogeneous Hamming saturation and the maximal scalar calibration follow from classical coding bounds, as explained in Section A.3; their operational implications are organized here for quantum certification. The principal candidate increments are the original-product-state conditional frontier of Theorem B3, its convex certification, and the dimension-specific normalized-filter and arbitrary-chain laws of Part C. The trace-preserving channel angle formula is already known [CDWE19]; Part C controls the different branch normalization and identifies its failure in every higher dimension. The literature comparison is bounded by the sources actually examined and is not a global priority certificate.

| Question | Exact statement | Scope |
|---|---|---|
| Which averaged fidelities are compatible with fixed link fidelities? | Theorem A2, finite vertex extrema | Any length; $m$-qubit blocks; every $F_i\in[0,1]$ |
| Which scalar calibration is conservative for every length? | Corollary A4 | Positive biases; direct consequence of classical coding bounds |
| How far can isotropic prediction overestimate? | Theorem A5 | One-sided bound with a sharp small-noise coefficient |
| What is the worst selected two-link fidelity? | Theorem B3 | Common $p,F$; $0\lt p<1$ and $1/2\le(F-p)/(1-p)<1$ |
| Can its value be globally certified and physically attained? | Theorem B3, Lemma B4 and Section B7 | A convex support problem and explicit matrix amplitudes |
| What does fidelity alone guarantee after a selected sequence of qubit swaps? | Theorem C4 | Every length, every $F_i\in[0,1]$, every fixed outcome word |
| Does the same angle law apply to larger selected blocks? | Proposition C5 | Explicit failure for each $d\ge3$ |
| What follows for probabilistic qubit operations? | Corollary C6 | Sharp normalized Choi fidelity bound for arbitrary nonzero CP maps |

The fidelity convention is the overlap with a fixed pure target, not its square root. In Part A, $Q=4^m$ is the number of Pauli labels, and $N$ is the number of elementary resources. In Part B, capital letters $M,N,D,E$ denote squared Euclidean norms of auxiliary vectors; this local reuse of $N$ is confined to Part B. The symbol $p$ in that part is a guaranteed operator floor: it asserts $\rho_i\ge p\Phi$ and is not inferable from the scalar fidelity $F$ alone.

All results concern the stated ideal mathematical instruments. The manuscript contains no experimental observations, no claim of an improved measured communication rate, and no completed machine-checked proof. It is a research manuscript that has not undergone external peer review.


![Exact frontier examples. Left: independent qubit links of fidelity 0.99; the averaged minimum is Theorem A8 and the selected-branch minimum is Theorem C4. These are separate operational guarantees, not rates. Right: the attained two-variable conditional objective of Theorem B3 for p = 0.3 and F = 0.9; the marker locates the rationally certified minimum.](figures/fidelity_frontiers.png){width=100%}

# A. Fidelity certification for non-postselected Pauli-block chains

We consider a chain of independent entangled resources, each shared between two $m$-qubit registers, with ideal Bell measurements and Pauli corrections. All measurement outcomes are retained and averaged. Only the overlap of each resource with a specified maximally entangled state is known. The resulting uncertainty concerns the distribution and coherence of the remaining Bell components, rather than the operation of the swapping apparatus. This setting separates two questions: which output fidelities are compatible with the measured link fidelities, and how accurately an isotropic replacement predicts them? The teleportation-to-Pauli-channel relation is classical [BB01], and Bell-diagonal exactness for non-postselected qubit repeater chains is established in [DAW25]. We give explicit conventions and proofs, then formulate their certification consequences. The Fourier and coding inequalities used below, including the homogeneous lower envelope and its Hamming saturation, have classical antecedents; they are not presented as new coding constructions.

## A.1. Physical reduction with explicit Pauli conventions

Put $d=2^m$, $Q=d^2$, and $G=\mathbb F_2^{2m}$, with $m\ge1$. For $g=(u,v)\in G$, choose the real unitary representative
\[
E_g=X^{u_1}Z^{v_1}\otimes\cdots\otimes X^{u_m}Z^{v_m}.
\]
These matrices need not be Hermitian. Their products equal the representative with label sum up to a real sign, and
\[
E_s^\dagger E_gE_s=\chi_s(g)E_g,
 \qquad
 \chi_s(g)=(-1)^{u_s\cdot v_g+v_s\cdot u_g}.
\]
The $Q$ functions $\chi_s$ are all characters of $G$. Define
\[
|\Phi\rangle=d^{-1/2}\sum_{j=0}^{d-1}|j,j\rangle,
 \qquad |\Phi_g\rangle=(I\otimes E_g)|\Phi\rangle.
\]
They form an orthonormal Bell basis. The resource $\rho_i$ has Bell weights $p_i(g)=\langle\Phi_g|\rho_i|\Phi_g\rangle$, and its specified fidelity is $F_i=p_i(0)$.

Here the binary bilinear form in the character exponent is nondegenerate: for every nonzero label $g$, some $s$ has $\chi_s(g)=-1$. Translation by such an $s$ pairs the positive and negative terms of a character sum. This proves that a nontrivial character sums to zero and that different characters are orthogonal. Orthogonality of the Bell basis follows independently from $\operatorname{tr}(E_g^\dagger E_h)=d\,\mathbf1_{g=h}$. These identities fix both the normalization and the distinction between a Pauli label and its matrix representative. All subsequent convolutions concern labels; only the teleportation calculation requires matrix phases.

**Theorem A1 (Pauli reduction of the averaged protocol).** Standard teleportation using resource $\rho$, Bell measurement in the basis $\{|\Phi_s\rangle\}$, and correction $E_s^\dagger$ on outcome $s$, implements
\[
\mathcal T_\rho(\sigma)
   =\sum_{g\in G}\langle\Phi_g|\rho|\Phi_g\rangle
       E_g\sigma E_g^\dagger.
\]
Consequently, sequential swapping through $N\ge1$ independent resources has output Bell weights
\[
q=p_1*\cdots*p_N,
 \qquad F_{\mathrm{out}}=q(0),
\]
where convolution uses addition in $G$. The resources need not be Bell diagonal.

*Proof.* Label the input register $C$, and the resource registers $A,B$. Direct contraction gives
\[
(\langle\Phi_s|_{CA}\otimes I_B)
 (|\psi\rangle_C\otimes|\Phi_g\rangle_{AB})
   =d^{-1}E_g\overline{E_s}|\psi\rangle_B
   =d^{-1}E_gE_s|\psi\rangle_B.
\]
The second equality uses the chosen real representatives. After correction the operator is $d^{-1}\chi_s(g)E_g$. Write
\(
\rho=\sum_{g,h}r_{gh}|\Phi_g\rangle\langle\Phi_h|.
\)
The unnormalized corrected map for outcome $s$ is therefore
\[
\Xi_s^\rho(\sigma)
  =d^{-2}\sum_{g,h}r_{gh}\chi_s(g)\chi_s(h)
                       E_g\sigma E_h^\dagger.
\]
Character orthogonality says
\[
Q^{-1}\sum_s\chi_s(g)\chi_s(h)=\mathbf1_{g=h}.
\]
Summing the outcome maps, and using $Q=d^2$, proves the channel formula. Linearity proves the same identity with an arbitrary reference register; no division by an outcome probability is involved.

Apply this channel to the right half of the first resource using the second resource. Conjugation by $I\otimes E_t$ shifts a Bell label by $t$, with a phase that cancels in the corresponding diagonal matrix element. The new Bell weight at $g$ is thus $\sum_t p_2(t)p_1(g+t)$. Induction gives the convolution formula. Independence supplies the tensor-product resource required at each channel application. The first resource may leave coherences in the final state, but these do not alter the asserted Bell weights. \(\square\)

This theorem concerns the specified sequential protocol. It does not assume that every adaptive correction arrangement in a more general network has the same higher-dimensional reduction. Correlated resources, discarded measurement outcomes, and nonideal measurement or correction maps require additional analysis.

Independence is imposed between resources, not between the individual qubits within a resource. Each block may have arbitrary internal correlations, and its two-register density operator may be mixed. The Bell weights are sufficient statistics for the averaged fidelity under this protocol, even when they are not sufficient to reconstruct the output density operator. In particular, replacing every resource by its Bell-diagonal part preserves the entire output Bell diagonal, but need not preserve every observable of the output.

## A.2. Exact finite extrema and the classical code representation

Let $m_Q(\mathbf F)$ and $M_Q(\mathbf F)$ denote the minimum and maximum output fidelity over all independent resources with the prescribed vector $\mathbf F=(F_1,\ldots,F_N)$. Throughout, an empty product is one.

**Theorem A2 (finite vertex formula).** For all $F_i\in[0,1]$, set $a_i=2F_i-1$. For a choice $\mathbf t=(t_1,\ldots,t_N)\in(G\setminus\{0\})^N$, define
\[
R(\mathbf F,\mathbf t)
 =\frac1Q\left[1+\sum_{s\ne0}
                  \prod_{i:\chi_s(t_i)=-1}a_i\right].
\tag{A.1}
\]
Then
\[
m_Q(\mathbf F)=\min_{\mathbf t}R(\mathbf F,\mathbf t),
 \qquad
 M_Q(\mathbf F)=\max_{\mathbf t}R(\mathbf F,\mathbf t).
\tag{A.2}
\]
Both endpoints are attained by Bell-diagonal resources with at most two nonzero Bell weights. Every fidelity between these endpoints is attainable.

*Proof.* Each admissible probability distribution has the representation
\[
p_i=F_i\delta_0+(1-F_i)\sum_{t\ne0}r_i(t)\delta_t,
 \qquad \sum_{t\ne0}r_i(t)=1,
\]
with arbitrary $r_i$ when $F_i=1$. Multilinearity of convolution expresses $q(0)$ as the convex combination
\[
q(0)=\sum_{\mathbf t}\left(\prod_i r_i(t_i)\right)
        R(\mathbf F,\mathbf t).
\]
At such a vertex, the Fourier coefficient of link $i$ at $s$ is one if $\chi_s(t_i)=1$, and $a_i$ otherwise. Fourier inversion at zero gives (A.1), including negative and zero $a_i$. Every vertex distribution is a physical Bell-diagonal state, proving both extrema. Finally, the product of the probability simplexes is compact and connected, and its continuous real image is a closed interval. \(\square\)

The underlying code is explicit. Form the binary matrix $H$ whose columns are $t_i$. If $x_i\in\{0,1\}$ records whether the nonidentity error occurred, the total label is zero exactly when $Hx=0$. Writing $\epsilon_i=1-F_i$, we obtain
\[
R(\mathbf F,\mathbf t)
  =\sum_{x\in\ker H}\prod_i F_i^{1-x_i}\epsilon_i^{x_i}.
\tag{A.3}
\]
For homogeneous links this is the usual weight-enumerator evaluation of the binary linear code $\ker H$: its no-error probability plus its undetected-error probability. At $N=Q-1$, taking every nonzero column once gives the Hamming parity-check matrix, whose dual is the simplex code. These are classical objects, not additional quantum assumptions.

This representation also identifies when the elementary product lower bound can be exact. The all-zero error word always contributes $\prod_iF_i$ to (A.3). If $N\le2m$, choose linearly independent columns, so that the kernel consists only of zero; the exact minimum is then $\prod_iF_i$ for every fidelity vector. If $N>2m$ and every $F_i$ lies strictly between zero and one, every possible matrix has a nonzero kernel word. That word has strictly positive probability, so every vertex return probability is strictly larger than the product. There are finitely many vertices, and their minimum is therefore strictly larger too. This dimension-dependent statement separates an information-theoretic obstruction from the high-fidelity inequalities below: it holds without requiring positive biases.

## A.3. Universal positive-bias bounds and their equality cases

Assume henceforth, unless stated otherwise, that $F_i\ge1/2$. Introduce
\[
A=\prod_i a_i,\qquad
 \kappa_Q=\frac{Q}{2(Q-1)},\qquad
 L_Q(\mathbf F)=\frac{1+(Q-1)A^{\kappa_Q}}Q.
\]

**Theorem A3 (universal envelope).** Every admissible chain satisfies
\[
L_Q(\mathbf F)\le F_{\mathrm{out}}
                 \le \frac{1+A}{2}.
\tag{A.4}
\]
The upper bound is the exact maximum for every fidelity vector. For homogeneous $F_i=F$, the lower bound is attained whenever $Q-1$ divides $N$. If $1/2\lt F<1$, that divisibility is also necessary for equality.

*Proof.* At a vertex in Theorem A2, put
\(
 z_s=\prod_{i:\chi_s(t_i)=-1}a_i
\)
for $s\ne0$. A nonzero $t_i$ has negative character value for exactly $Q/2$ characters. Therefore
\[
\prod_{s\ne0}z_s=A^{Q/2},
 \qquad \sum_{s\ne0}z_s\ge(Q-1)A^{\kappa_Q}
\]
by the arithmetic–geometric mean inequality. This applies also when a factor vanishes. Convex combination proves the lower bound for arbitrary links.

For the upper bound, let $r$ be the accumulated label distribution before adding a link $p_i$. Since $r(g)\le1-r(0)$ for $g\ne0$,
\[
(r*p_i)(0)
 \le F_ir(0)+\epsilon_i[1-r(0)]
 =a_ir(0)+\epsilon_i.
\]
Starting at $r=\delta_0$, induction using $a_i\ge0$ gives $(1+A)/2$. If every link has the same nonzero error label, return means even error parity, whose probability is exactly this expression.

For homogeneous links, assign each nonzero label to $N/(Q-1)$ links. Every nontrivial character then has exactly $NQ/[2(Q-1)]$ negative factors. All $z_s$ coincide, giving equality and an isotropic output. Conversely, assume $0\lt a=2F-1<1$ and equality is attained. The convex-combination representation implies that some vertex also attains equality. Arithmetic–geometric mean equality forces all negative-character counts $k_s$ to coincide. Let $n(g)$ count occurrences of label $g$, with $n(0)=0$. Its Fourier transform has $\widehat n(0)=N$ and $\widehat n(s)=N-2k_s$, constant for $s\ne0$. Fourier inversion at zero and then at $g\ne0$ gives $n(g)=N/(Q-1)$. These counts must be integers. \(\square\)

More explicitly, if the common nontrivial transform value is $u$, then $0=n(0)=[N+(Q-1)u]/Q$, so $u=-N/(Q-1)$. At a nonzero label the nontrivial characters sum to $-1$, giving $n(g)=(N-u)/Q=N/(Q-1)$. For $F=1/2$ or $F=1$, arithmetic–geometric mean equality can become degenerate, and the necessity of divisibility is deliberately restricted to the open interval. For $Q>4$ and lengths not divisible by $Q-1$, Theorem A2 remains exact but Theorem A3 alone does not solve the remaining discrete minimization.

The historical content of the lower bound deserves explicit identification. Kuznetsov, Swarts, Han Vinck and Ferreira [KSVF96, Introduction] recall Korzhik's Jensen bound
\[
P_{\mathrm{ue}}(C,p)\ge(M-1)p^{\bar d}(1-p)^{N-\bar d},
 \qquad \bar d=\frac{NM}{2(M-1)}.
\]
For full-row-rank $H$, its row-space code has $M=Q$, and
\(
 QR=\sum_{c\in\operatorname{row}H}a^{|c|}.
\)
Substitution $p=a/(1+a)$ gives precisely the homogeneous lower bound in (A.4). The repeated-character proof above also treats deficient rank. Hamming saturation and the underlying homogeneous inequality are consequently classical coding results in quantum-chain notation.

The heterogeneous bound likewise follows by subdivision. If every bias is one, the assertion is immediate. Otherwise, for positive $a_i$, choose integers $k_i(h)\ge0$ such that $hk_i(h)\to-\log a_i$ as $h\downarrow0$. Replace a vertex link by $k_i(h)$ links having common label $t_i$ and common bias $e^{-h}$, with zero copies interpreted as the identity distribution. Their convolution has bias $e^{-hk_i(h)}\to a_i$. The homogeneous inequality passes to the limit, and zero biases follow by continuity. Thus neither unequal link fidelities nor the scalar reformulation below supplies an independent coding mechanism.

## A.4. The largest conservative multiplicative calibration

An isotropic link has weight $F_i$ at zero and equal weight $\epsilon_i/(Q-1)$ elsewhere. Its nontrivial Fourier coefficients are
\[
b_i=1-c_Q\epsilon_i,
 \qquad c_Q=\frac{Q}{Q-1}=2\kappa_Q.
\]
With $B=\prod_i b_i$, its chain prediction is
\[
W_Q(\mathbf F)=\frac{1+(Q-1)B}{Q}.
\tag{A.5}
\]
For general $d$, “isotropic” denotes the $U\otimes\overline U$-invariant family. The term “Werner approximation” used for this replacement in qubit-network discussions should not identify the two different invariance classes in higher dimension.

**Corollary A4 (pointwise maximal scalar certificate).** Suppose $\phi:[1/2,1]\to[0,1]$ obeys
\[
\frac{1+(Q-1)\prod_i\phi(F_i)}Q\le F_{\mathrm{out}}
\tag{A.6}
\]
for every chain length and every admissible independent resource family. Then
\[
\phi(F)\le(2F-1)^{\kappa_Q}
 \quad\text{for every }F\in[1/2,1].
\tag{A.7}
\]
Equality throughout defines an admissible function, so it is the pointwise largest nonnegative multiplicative calibration.

*Proof.* Admissibility is Theorem A3. For necessity, fix $F$, choose $N=Q-1$, and assign each nonzero error label once. Equality in Theorem A3 and (A.6) give
\(
 \phi(F)^{Q-1}\le(2F-1)^{Q/2}.
\)
Taking the nonnegative root proves (A.7), including both endpoints. \(\square\)

This is a certification corollary of the sharp classical homogeneous bound. It requires validity at every length; it does not characterize optimal calibrations restricted to one prescribed length. Weighted arithmetic–geometric mean gives
\[
b_i=(1-\kappa_Q)+\kappa_Qa_i\ge a_i^{\kappa_Q},
\]
explaining why the isotropic scalar itself exceeds this conservative calibration.

## A.5. A sharp one-sided discrepancy estimate

**Theorem A5 (isotropic optimism).** If $0\le\epsilon_i\le\delta<1/2$, then
\[
W_Q-F_{\mathrm{out}}
 \le\frac{Q-1}{Q}\bigl(B-A^{\kappa_Q}\bigr)
 \le\frac{Q-2}{2(Q-1)}
       \frac{B\sum_i\epsilon_i^2}
            {(1-2\delta)(1-c_Q\delta)}.
\tag{A.8}
\]
The first inequality is attained by homogeneous balanced-label chains. The coefficient $(Q-2)/[2(Q-1)]$ is sharp in the leading small-infidelity term. The opposite discrepancy has exact supremum
\[
\sup(F_{\mathrm{out}}-W_Q)
 =\frac{1+A}{2}-W_Q.
\tag{A.9}
\]

*Proof.* The first inequality follows from Theorem A3. Define
\[
g_Q(t)=\log(1-c_Qt)-\kappa_Q\log(1-2t).
\]
Since $g_Q(0)=0$, direct differentiation yields
\[
g_Q'(t)=\frac{c_Q(2-c_Q)t}{(1-2t)(1-c_Qt)}\ge0.
\]
The denominator decreases on $[0,\delta]$, and hence
\[
D:=\sum_i g_Q(\epsilon_i)
 \le\frac{c_Q(2-c_Q)}{2(1-2\delta)(1-c_Q\delta)}
      \sum_i\epsilon_i^2.
\]
As $A^{\kappa_Q}=Be^{-D}$, the inequality $1-e^{-D}\le D$ proves the second bound, after simplifying its coefficient. For sharpness, keep $N=Q-1$, take every nonzero label once, and set every infidelity to $t\downarrow0$. Taylor expansion gives
\[
g_Q(t)=\tfrac12c_Q(2-c_Q)t^2+O(t^3),
\]
so the ratio of $W_Q-L_Q$ to $B\sum_i\epsilon_i^2$ tends to $(Q-2)/[2(Q-1)]$. Finally, the common-label construction attains the exact upper endpoint in Theorem A3, proving (A.9). \(\square\)

Equation (A.8) controls overestimation only; it is not an absolute-error estimate. For homogeneous infidelity it gives order $N\epsilon^2$ on that side, while the opposing side need not vanish under the same total-noise scaling. For qubits the leading coefficient is $1/3$; it approaches $1/2$ with growing block size. A bound uniform over all $m\ge1$ follows by replacing this coefficient by $1/2$ and the second denominator factor by $1-4\delta/3$. These statements are algebraic consequences of the lower envelope, with the explicit direction of error determining their operational interpretation.

## A.6. Many weak links and predetermined Clifford frames

**Corollary A6 (the isotropic limit is the lower endpoint).** Fix $Q$. Consider a sequence of finite chains, of possibly varying lengths, whose infidelities satisfy
\[
\max_i\epsilon_{n,i}\longrightarrow0,
 \qquad \sum_i\epsilon_{n,i}\longrightarrow\lambda<\infty.
\]
Then
\[
m_Q(\mathbf F_n),\ W_Q(\mathbf F_n)
 \longrightarrow\frac{1+(Q-1)e^{-c_Q\lambda}}Q,
 \qquad
 M_Q(\mathbf F_n)\longrightarrow\frac{1+e^{-2\lambda}}2.
\tag{A.10}
\]

*Proof.* The square sum is at most the maximum infidelity times the total infidelity, and therefore tends to zero. Uniform logarithmic expansion near zero gives $A_n\to e^{-2\lambda}$ and $B_n\to e^{-c_Q\lambda}$. Isotropic input links are admissible, so $L_Q\le m_Q\le W_Q$. The lower and upper expressions in this squeeze have the same limit. The exact maximum follows from Theorem A3. \(\square\)

For $\lambda>0$ the two limits are distinct. Set $x=e^{-2\lambda}\in(0,1)$. The difference is
\[
f(x)=\frac{1+x}{2}-\frac{1+(Q-1)x^{\kappa_Q}}Q.
\]
It satisfies $f(1)=0$ and $f'(x)=[1-x^{\kappa_Q-1}]/2<0$, proving positivity. Thus the isotropic approximation approaches the worst admissible fidelity, while its possible underestimation remains finite. No homogeneous-link assumption is needed. Moreover, (A.8) implies dimension-uniform convergence $W_Q-m_Q\to0$ whenever the square sum tends to zero and the maximum infidelity stays bounded away from $1/2$.

**Proposition A7 (frame invariance of uncertainty endpoints).** Predetermined compensated Clifford frames that act on link $i$ by a symplectic label permutation $S_i:G\to G$ leave $m_Q$, $M_Q$, and the preceding fidelity-only guarantees unchanged.

*Proof.* Such a frame replaces $p_i(g)$ by $p_i(S_i^{-1}g)$. Since $S_i$ fixes zero and permutes all other labels, it is a bijection of the complete probability simplex with prescribed $p_i(0)=F_i$. The product uncertainty set, and hence the range of the convolution objective, is unchanged. A common frame $S_i=S$ also preserves each individual return probability because $\sum_iSg_i=0$ exactly when $\sum_ig_i=0$. \(\square\)

Different frames can change the fidelity for known, fixed noise profiles. The proposition concerns the extrema over all profiles consistent with fidelity alone. Noise-dependent adaptive selection is a different information model and is not inferred from this symmetry.

## A.7. Exact qubit formulas and fidelity endpoints

For $Q=4$, index the three nonzero labels by $1,2,3$, choosing the nontrivial character indexed by $k$ to be positive on $\{0,k\}$. Formula (A.1) becomes
\[
R(\mathbf F,\mathbf t)
   =\frac14\left[1+\sum_{k=1}^3\prod_{i:t_i\ne k}a_i\right].
\tag{A.11}
\]
For positive $a_i$, put $w_i=-\log a_i$, $T=\sum_iw_i$, and $x_k=\sum_{i:t_i=k}w_i$. The exact minimum is the minimum over these discrete partitions of
\[
\frac14\left[1+e^{-T}(e^{x_1}+e^{x_2}+e^{x_3})\right].
\tag{A.12}
\]
The continuous relaxation has equal loads, but equality is available only when an actual partition realizes them.

In particular, the heterogeneous qubit lower bound $[1+3A^{2/3}]/4$ is attained precisely when the indices can be divided into three groups with equal total logarithmic weight. Strict convexity of the exponential proves necessity as well as sufficiency when every bias is positive. This distinction matters for interpretation: a smooth scalar lower bound need not itself be the exact lower endpoint of a particular calibrated chain. The finite optimization supplies the missing discrete information, while the scalar certificate deliberately discards it.

**Theorem A8 (homogeneous qubit minimum).** Let $F\in[1/2,1]$, $a=2F-1$, and $N=3q+r\ge1$, where $r\in\{0,1,2\}$. Then
\[
m_4(F,\ldots,F)
   =\frac{1+(3-r)a^{2q+r}+r a^{2q+r-1}}4.
\tag{A.13}
\]
The final term is omitted when $r=0$, and $0^0=1$ when an exponent vanishes. The maximum is $(1+a^N)/2$.

*Proof.* For $0\lt a<1$, let $n_k$ be the three group sizes. The quantity to minimize is $\sum_k a^{N-n_k}$. If two sizes satisfy $c\ge d+2$, moving one link from the larger group to the smaller reduces their contribution by
\[
(1-a)\left(a^{N-c}-a^{N-d-1}\right)>0.
\]
Repeated moves produce sizes differing by at most one: $r$ groups have size $q+1$, and $3-r$ have size $q$. Substitution gives (A.13). Continuity of the finite minimum extends it to $a=0,1$. The maximum was established in Theorem A3. \(\square\)

In particular, $m_1=F$, $m_2=F^2$, and $m_3=F^3+(1-F)^3$. At $F=1/2$, the minimum equals $1/2$ for $N=1$, and $1/4$ for $N\ge2$; at $F=1$ it equals one. For heterogeneous fidelities, exactly one zero bias, say $a_j=0$, gives
\[
m_4(\mathbf F)=\frac{1+\prod_{i\ne j}a_i}{4}.
\]
Indeed only the term $k=t_j$ can survive in (A.11), and assigning every other link outside that group minimizes its product. With at least two zero biases, assigning two of them distinct labels makes every nontrivial Fourier product vanish, and the minimum is $1/4$. Thus the logarithmic formulation is never needed at a zero endpoint. Below $F_i=1/2$, the finite signed formula (A.1) remains valid, but the positive-bias bounds are not asserted.

The restriction is substantive. For three qubit links with $F=1/10$ and three distinct error labels, return occurs if all three errors occur or none occurs, giving $F^3+(1-F)^3=73/100$. The expression $(1+a^3)/2$ would instead give $61/250$ and is therefore not an upper bound in that regime. The failure comes from signed Fourier factors, not from a failure of the physical reduction. Theorem A2 provides a uniform exact description across this transition without relying on monotonicity or logarithms.

## A.8. Exact robust qubit entanglement certification

**Theorem A9 (fidelity-only qubit entanglement guarantee).** For a qubit chain with every $F_i\ge1/2$, every admissible output is entangled if and only if
\[
m_4(\mathbf F)>\frac12.
\tag{A.14}
\]
For a homogeneous chain with $3\mid N$, this is equivalent to
\[
F>\frac{1+3^{-3/(2N)}}2.
\tag{A.15}
\]

*Proof.* A pure product state has overlap at most $1/2$ with a normalized two-qubit maximally entangled state, by Cauchy–Schwarz. Convexity gives the same bound for every separable state, proving sufficiency.

For necessity, choose a Bell-diagonal vertex minimizer. Every link has nonnegative Fourier coefficients: the nontrivial coefficient indexed by $k$ is $2[F_i+p_i(k)]-1\ge0$. The output Fourier coefficients are their products. Consequently, for $g\ne0$,
\[
q(0)-q(g)
   =\frac12\sum_{s:\chi_s(g)=-1}\widehat q(s)\ge0.
\]
If $m_4\le1/2$, all four output Bell weights are therefore at most $1/2$. The probability polytope defined by these inequalities has vertices consisting of two weights equal to $1/2$ and two equal to zero. To see this, any point with two coordinates strictly between zero and $1/2$ permits a nonzero mass transfer in both directions and is not extreme. Every equal mixture of two distinct Bell states is separable: local Pauli and Clifford transformations reduce it to the mixture of $\Phi_0$ and $\Phi_Z$, namely $(|00\rangle\langle00|+|11\rangle\langle11|)/2$. Convexity makes the chosen minimizer separable. It is an admissible output, disproving a universal entanglement guarantee. Finally, substitution of the balanced formula into (A.14) yields (A.15). \(\square\)

In the weak-link scaling of Corollary A6 with $Q=4$, the limiting lower endpoint crosses $1/2$ at $\lambda=(3/4)\log3$. Strictly below this value, sufficiently weak chains with that limiting total infidelity certify entanglement; strictly above it, separable admissible outputs exist eventually. At equality the limit alone does not settle the finite-chain inequality. In dimension $d>2$, the product-state argument still proves that $F_{\mathrm{out}}>1/d$ is sufficient for entanglement. The converse in Theorem A9 uses the special two-qubit Bell-diagonal separability polytope and is not claimed in higher dimension.

## A.9. Calibration uncertainty and exact evaluation

**Proposition A10 (stability under fidelity calibration).** For arbitrary fidelity vectors $\mathbf F,\mathbf H\in[0,1]^N$, both endpoints satisfy
\[
|m_Q(\mathbf F)-m_Q(\mathbf H)|,\ 
 |M_Q(\mathbf F)-M_Q(\mathbf H)|
 \le \min\left\{1,\sum_i|F_i-H_i|\right\}.
\tag{A.16}
\]
If the calibration intervals obey $[l_i,u_i]\subseteq[1/2,1]$, allowing all states and all fidelities within those intervals gives exactly the output-fidelity interval
\[
[m_Q(\mathbf l),M_Q(\mathbf u)].
\tag{A.17}
\]

*Proof.* Fix a vertex assignment and use independent uniform random variables to couple its error indicators at the two fidelity vectors. Indicator $i$ differs with probability $|F_i-H_i|$. Outside the union of these disagreement events, the total Pauli labels, and hence their return indicators, are identical. The union bound proves (A.16) for each vertex return probability. Taking minima or maxima over the same finite index set preserves a common Lipschitz bound. In the positive-bias region every product in (A.1) is nonnegative and nondecreasing in each fidelity. Therefore its minimum and maximum are also coordinatewise nondecreasing, giving the stated endpoints. The feasible set of link probabilities with $p_i(0)\in[l_i,u_i]$ is a product of compact convex sets. Connectedness supplies every intermediate value. \(\square\)

The finite formula is also a direct exact-arithmetic procedure when the fidelities are rational: enumerate $(Q-1)^N$ label assignments and evaluate their Fourier products, or compute their convolutions in $G$. For qubits with logarithmic weights that are integer multiples of a specified unit, a dynamic program can instead keep the first two group loads; the third is fixed by the accumulated total. These are concrete evaluation methods, without a claim of polynomial complexity in a general rational input encoding. In particular, replacing a weight by an exponentially small rational bias changes its bit representation and cannot be ignored in complexity comparisons. The mathematical certificates above remain independent of the algorithm chosen to evaluate a particular chain.


# B. An attained lower frontier for postselected swapping

The preceding analysis treats the average over Bell outcomes. Conditioning on one outcome changes the optimization because the normalization depends on the input states. We now determine an exact lower frontier for two independent qubit links with both a prescribed Bell fidelity and a prescribed positive Bell component. The result applies to all mixed input states in the stated class. Its reduction to two real variables is accompanied by an attaining quantum construction and a convex certificate. No relaxation from product inputs to separable or positive-partial-transpose inputs is used.

## B1. Model, normalization, and matrix amplitudes

Write
\[
|\Phi\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2},
\qquad \Phi=|\Phi\rangle\langle\Phi|.
\]
The registers are ordered \(A,R_1,R_2,B\). The two independent link states are
\[
\rho_1\otimes\rho_2,\qquad
\rho_k=p\Phi+(1-p)\sigma_k,\qquad
\operatorname{Tr}(\Phi\rho_k)=F.
\tag{B1}
\]
Here \(0\le p<1\), \(p\le F\le1\), and each \(\sigma_k\) is an arbitrary two-qubit density matrix. Thus \(p\) specifies an operator lower bound \(\rho_k\ge p\Phi\); it need not be the largest possible such coefficient. Set
\[
h=\frac{F-p}{1-p},\quad r=1-h,\quad
a=2pF-p^2,\quad b=2p-p^2,\quad c=(1-p)^2.
\tag{B2}
\]
The residual states satisfy \(\operatorname{Tr}(\Phi\sigma_k)=h\).

At the repeater, project \(R_1R_2\) onto \(\Phi\). Let \(q\) denote the probability of this outcome, and let \(f\) denote the fidelity of its normalized endpoint state to \(\Phi_{AB}\). The chosen outcome requires the identity Pauli correction. We work with this particular physical event throughout.

For a \(2\times2\) complex matrix \(A\), define row-index-first vectorization by
\[
|A\rangle\rangle=\sum_{i,j=0}^1 A_{ij}|i\rangle|j\rangle.
\]
It has squared norm \(\|A\|_F^2=\operatorname{Tr}(A^\dagger A)\), and
\(\langle\Phi|A\rangle\rangle=\operatorname{Tr}(A)/\sqrt2\).
If the residual states have amplitudes \(A\) and \(B\), contraction at the repeater gives
\[
(\langle\Phi|_{R_1R_2})
  (|A\rangle\rangle_{AR_1}\otimes|B\rangle\rangle_{R_2B})
=\frac{|AB\rangle\rangle_{AB}}{\sqrt2}.
\tag{B3}
\]
Consequently define
\[
U=|\operatorname{Tr}(AB)|^2,\qquad
V=2\|AB\|_F^2.
\tag{B4}
\]
The residual outcome probability is \(V/4\), and its unnormalized target weight is \(U/4\). Expanding (B1), each term containing one perfect Bell factor has success probability \(1/4\), with target weight \(h/4\); the term containing two perfect factors has target weight \(1/4\). Therefore
\[
q=\frac{b+cV}{4},\qquad
f=\frac{a+cU}{b+cV}.
\tag{B5}
\]
For mixed residual states, \(U\) and \(V\) denote the corresponding bilinear unnormalized weights. Formula (B5) remains valid. It is the contraction formula underlying the model studied in [DAW25, Lemma 5], with conventions fixed explicitly here.

## B2. Why pure residual components suffice

**Lemma B1 (fixed-fidelity pure reduction).** Suppose \(p>0\). The minimum of \(f\) over all independent mixed inputs satisfying (B1) is attained with both residual states pure.

**Proof.** Consider the compact convex set
\[
\mathcal K_h=\{\sigma\succeq0:
  \operatorname{Tr}\sigma=1,\ 
  \operatorname{Tr}(\Phi\sigma)=h\}.
\]
Every extreme point of this set has rank one. Indeed, if \(\sigma\) has support rank \(s\ge2\), the real vector space of Hermitian operators on that support has dimension \(s^2\). The two real homogeneous conditions
\(\operatorname{Tr}H=0\) and \(\operatorname{Tr}(\Phi H)=0\)
leave a nonzero supported perturbation \(H\). Since \(\sigma\) is strictly positive on its support, \(\sigma\pm\epsilon H\) remain positive semidefinite for sufficiently small positive \(\epsilon\). They are distinct elements of \(\mathcal K_h\) averaging to \(\sigma\), a contradiction.

The denominator in (B5) is at least \(b>0\). Hence a global minimizer exists. Hold its second factor fixed. The objective is linear-fractional in the first factor. If its minimum is \(\ell\), the affine functional “numerator minus \(\ell\) times denominator” is nonnegative on \(\mathcal K_h\), and its zero set is an exposed face. Choose an extreme point of that face, which is also an extreme point of \(\mathcal K_h\). This replaces the first residual state by a pure state without changing the global minimum. Repeat for the second factor. This argument uses two coordinatewise replacements of a global optimum; it does not assert convexity of the product-state domain. \(\square\)

We will also use the fixed-fidelity decomposition implied by this proof. Any member of \(\mathcal K_h\) is a finite convex combination of its rank-one members. One may obtain such a decomposition directly by moving along a supported perturbation in both directions until the support rank drops and iterating. This preserves the fidelity of every constituent and avoids an invalid appeal to a generic spectral decomposition, whose eigenvectors need not have fidelity \(h\).

## B3. A real invariant identity for general complex amplitudes

For pure residual states, multiply \(A\) and \(B\) by irrelevant scalar phases so that their traces equal \(\sqrt{2h}\). Using the conventional Hermitian Pauli matrices, write
\[
A=\frac{\sqrt h\,I+u\cdot\sigma}{\sqrt2},\qquad
B=\frac{\sqrt h\,I+v\cdot\sigma}{\sqrt2},
\qquad \|u\|^2=\|v\|^2=r.
\tag{B6}
\]
The dot and cross products appearing in Pauli multiplication are complex bilinear; vector norms are Hermitian. Introduce real vectors \(m,n,d,e\in\mathbb R^3\) through
\[
u=m+d+i(n+e),\qquad v=m-d+i(n-e).
\]
Let \(M=|m|^2,\ N=|n|^2,\ D=|d|^2,\ E=|e|^2\). Normalization gives
\[
M+N+D+E=r,\qquad m\cdot d+n\cdot e=0.
\tag{B7}
\]
Define
\[
T=2(h+M+E)-1,\quad
P=4(m\cdot n-d\cdot e)^2,\quad
Q=4(n\cdot d-m\cdot e)^2.
\]

**Lemma B2 (Pauli identity).** With the orientation \(\det(m,n,d)\),
\[
\begin{aligned}
U&=T^2+P,\\
V&=T^2+P+4(h+D+E)(M+N)-Q
       +16\sqrt h\,\det(m,n,d).                  
\end{aligned}
\tag{B8}
\]

**Proof.** Pauli multiplication gives
\[
AB=\tfrac12\{(h+u\cdot v)I+
[\sqrt h(u+v)+i\,u\times v]\cdot\sigma\}.
\]
The scalar \(h+u\cdot v\) has real part \(T\) and imaginary part
\(2(m\cdot n-d\cdot e)\), proving the first identity. Orthogonality of the Pauli matrices for the Frobenius product gives
\[
V=|h+u\cdot v|^2+
\|\sqrt h(u+v)+i\,u\times v\|^2.
\]
The complex Lagrange identity yields
\[
\|u\times v\|^2=r^2-|\bar u\cdot v|^2.
\]
Here \(\operatorname{Re}(\bar u\cdot v)=M+N-D-E\) and
\(\operatorname{Im}(\bar u\cdot v)=2(n\cdot d-m\cdot e)\).
Also \(\|u+v\|^2=4(M+N)\). Expanding the remaining cross term gives
\[
2\operatorname{Re}
\langle\sqrt h(u+v),\,i\,u\times v\rangle
=16\sqrt h\,\det(m,n,d).
\]
Combining these identities and using
\(r^2-(M+N-D-E)^2=4(M+N)(D+E)\)
proves (B8). No reality assumption on the original matrices has been made. \(\square\)

## B4. Removing the fourth squared norm

The main result uses the region
\[
\frac12\le h<1,\qquad 0\lt p<1,
\quad\text{equivalently}\quad
\frac{1+p}{2}\le F<1.
\tag{B9}
\]
For a trial value \(0\le\lambda\le1\), (B8), nonnegativity of \(P,Q\), and the determinant bound give
\[
U-\lambda V\ge
(1-\lambda)T^2
-4\lambda(h+D+E)(M+N)
-16\lambda\sqrt{hMND}.
\tag{B10}
\]
Transfer the entire quantity \(E\) into \(M\). Thus replace the four numbers by
\((M+E,N,D,0)\). Their sum remains \(r\), and \(T\) is unchanged. Moreover,
\[
\begin{aligned}
&(h+D)(M+N+E)-(h+D+E)(M+N)\\
&\hspace{20mm}=E[1-2(M+N)-E]\ge0,                 
\end{aligned}
\tag{B11}
\]
because \(M+N+E\le r\le1/2\). The determinant upper bound also increases:
\(\sqrt{(M+E)ND}\ge\sqrt{MND}\).
Hence this transfer can only decrease the right-hand side of (B10). The direction of the inequality is essential: it produces a valid lower support bound for every complex input.

The bound is attainable after the transfer. For any nonnegative \(M,N,D\) summing to \(r\), choose
\[
m=\sqrt M\,e_x,\quad n=\sqrt N\,e_y,\quad
d=\sqrt D\,e_z,\quad e=0.
\]
Then \(P=Q=0\), the determinant bound is an equality, and the amplitudes are
\[
\begin{aligned}
A&=\frac{\sqrt h\,I+\sqrt M\,\sigma_x
                 +i\sqrt N\,\sigma_y+\sqrt D\,\sigma_z}{\sqrt2},\\
B&=\frac{\sqrt h\,I+\sqrt M\,\sigma_x
                 +i\sqrt N\,\sigma_y-\sqrt D\,\sigma_z}{\sqrt2}.
\end{aligned}
\tag{B12}
\]
Both have Frobenius norm one and Bell fidelity \(h\). Thus the reduced domain consists entirely of physical candidates, including its boundary.

For clarity, these amplitudes may be written without Pauli notation:
\[
A=\frac1{\sqrt2}
\begin{pmatrix}
\sqrt h+\sqrt D&\sqrt M+\sqrt N\\
\sqrt M-\sqrt N&\sqrt h-\sqrt D
\end{pmatrix},\qquad
B=\frac1{\sqrt2}
\begin{pmatrix}
\sqrt h-\sqrt D&\sqrt M+\sqrt N\\
\sqrt M-\sqrt N&\sqrt h+\sqrt D
\end{pmatrix}.
\]
Their entries are real, although reality was obtained as a consequence of the extremal construction and was not imposed on competing inputs. Their squared norms equal \(h+M+N+D=1\), and their traces equal \(\sqrt{2h}\). Substitution into (B1) therefore produces two separate density matrices with exactly the required calibration data. This also shows that no entanglement or shared random variable between the two links is hidden in the attainment claim.

## B5. The exact attained formula

Define the triangle
\[
\Delta_r=\{(M,D):M\ge0,\ D\ge0,\ M+D\le r\}
\]
and functions
\[
\begin{aligned}
t(M)&=2(h+M)-1,\\
K(M,D)&=t(M)^2+4(h+D)(r-D)
              +16\sqrt{hMD(r-M-D)},\\
R(M,D)&=\frac{a+ct(M)^2}{b+cK(M,D)}.              
\end{aligned}
\tag{B13}
\]

**Theorem B3 (sharp postselected lower frontier).** Under (B9), the minimum conditional endpoint fidelity over all independent mixed inputs in (B1) is
\[
\boxed{\displaystyle f_{\min}(p,F)=
\min_{(M,D)\in\Delta_r}R(M,D).}
\tag{B14}
\]
Every minimizing pair is attained by (B12), with \(N=r-M-D\), and the corresponding success probability is
\[
q=\frac{b+cK(M,D)}4.
\tag{B15}
\]

**Proof.** The right-hand minimum exists because the triangle is compact and its denominator is at least \(b>0\). Denote it by \(\lambda\). It belongs to \([0,1]\): the numerator is nonnegative, \(b-a=2p(1-F)\ge0\), and \(K-t^2\ge0\).

For every pure residual input, (B10) and (B11) bound
\(a-\lambda b+c(U-\lambda V)\)
below by the same expression at an attainable reduced point. Every such reduced expression is nonnegative by the definition of \(\lambda\). Dividing by \(b+cV>0\) gives \(f\ge\lambda\). Lemma B1 extends the conclusion to the mixed-input optimum. Conversely, (B12) attains every value \(R(M,D)\), including its minimum. This proves both the bound and its sharpness. \(\square\)

The formula retains the normalization responsible for postselection. Replacing \(V\) by a separate universal upper bound would lose the coupling between success probability and target weight; (B14) keeps that coupling exactly.

## B6. Convexity and the unique scalar root

The ratio in (B13) need not be treated as an unconstrained nonlinear search. For \(0\le\lambda\le1\), put
\[
\begin{aligned}
J_\lambda(M,D)=a-\lambda b+c\{&
(1-\lambda)t(M)^2
-4\lambda(h+D)(r-D)\\
&-16\lambda\sqrt{hMD(r-M-D)}\}.                   
\end{aligned}
\tag{B16}
\]

**Lemma B4.** \(J_\lambda\) is convex on \(\Delta_r\), and strictly convex when \(0<\lambda<1\).

**Proof.** The function \(\phi(M,N,D)=\sqrt{MND}\) is concave on the plane \(M+N+D=r\). To verify this, take an interior point \(x=(M,N,D)\), a tangent direction \(v\) with \(\sum v_i=0\), and set \(w_i=v_i/x_i\). Its Hessian quadratic form is
\[
\frac{\phi(x)}4
\left[\left(\sum_iw_i\right)^2-2\sum_iw_i^2\right].
\]
The constraint is \(x\cdot w=0\). Projecting \((1,1,1)\) onto \(x^\perp\) and applying Cauchy–Schwarz gives
\[
\left(\sum_iw_i\right)^2
\le\left(3-\frac{(\sum_i x_i)^2}{\sum_i x_i^2}\right)
     \sum_iw_i^2
\le2\sum_iw_i^2.
\]
Concavity extends to the closed triangle by continuity. In (B16), the other non-affine terms contribute quadratic coefficients
\(4c(1-\lambda)M^2+4c\lambda D^2\).
They are nonnegative, and their Hessian is positive definite when \(0<\lambda<1\). Adding the convex function \(-16c\lambda\sqrt h\,\phi\) proves the claims. \(\square\)

**Corollary B5.** Let \(G(\lambda)=\min_{\Delta_r}J_\lambda\). It has a unique zero in \((0,1)\), equal to \(f_{\min}(p,F)\). At that zero, the minimizing pair \((M,D)\) is unique.

Indeed, \(G\) is continuous by compactness. If \(\lambda_2>\lambda_1\), evaluation at a minimizer for \(\lambda_1\) gives
\[
G(\lambda_2)\le G(\lambda_1)-b(\lambda_2-\lambda_1).
\]
Thus it is strictly decreasing. Furthermore, \(a\ge p^2>0\) implies \(G(0)>0\), whereas \(b-a=2p(1-F)>0\) implies \(G(1)<0\). The equivalence between its zero and the ratio minimum is immediate from the positive denominator. Strict convexity then gives uniqueness. The attaining quantum states can still differ by harmless rotational symmetries; uniqueness concerns the reduced parameters, not a selected laboratory frame.

The available slope bounds make the scalar certification quantitative. Every reduced pair has unit-Frobenius amplitude matrices, so
\(\|AB\|_F\le\|A\|_F\|B\|_F=1\), and therefore \(0\le K\le2\). The negative slopes of the affine functions whose minimum defines \(G\) lie between \(-b-2c\) and \(-b\). For \(\lambda_2>\lambda_1\), evaluating at the minimizers for both endpoints yields
\[
-(b+2c)(\lambda_2-\lambda_1)
\le G(\lambda_2)-G(\lambda_1)
\le-b(\lambda_2-\lambda_1).
\]
Thus a certified positive value of \(G\) excludes every smaller trial fidelity, and a certified negative value excludes every larger trial fidelity. The positive denominator provides an explicit conversion between a support-function error and an error in the final bound. This is a mathematical property of the original product-input problem, rather than a conclusion drawn from a solver's termination message.

## B7. A rational certificate for one nontrivial instance

For \(p=3/10\) and \(F=9/10\), the rigorous enclosure is
\[
0.694501162420\le f_{\min}(3/10,9/10)
\le0.694501162421.
\tag{B17}
\]
This interval has width \(10^{-12}\). The accompanying standard-library verifier uses exact rational arithmetic and outward square-root bounds obtained with integer square roots. It does not trust the convergence or error estimate of an optimization routine.

For the lower endpoint \(\lambda_L\), evaluate \(J_{\lambda_L}\) and its gradient at a strictly interior rational point \(x_0\). Convexity gives
\[
J_{\lambda_L}(x)\ge
J_{\lambda_L}(x_0)+\nabla J_{\lambda_L}(x_0)
                    \cdot(x-x_0).
\]
The minimum of this affine function over the triangle occurs at one of its three vertices. Rational interval arithmetic certifies a positive lower bound greater than \(7.0712522583\times10^{-13}\) at all three vertices. Hence \(G(\lambda_L)>0\). For the upper endpoint, the same rational point supplies an attainable ratio bounded above by
\(0.694501162420668186080885914\).
Its success probability is approximately \(0.2645689748928809358\), also enclosed outward by the verifier.

The certificate is a reproducible instance of Theorem B3. It supplements the analytic argument and does not replace it. In particular, finite numerical checks alone would not justify the reduction from arbitrary complex amplitudes.

The supporting-plane calculation is easy to reproduce directly. At an interior point, let \(N=r-M-D\) and \(s=\sqrt{hMND}>0\). Then
\[
\begin{aligned}
\partial_M J_\lambda
 &=c\left[4(1-\lambda)t
       -\frac{8\lambda hD(N-M)}s\right],\\
\partial_D J_\lambda
 &=c\left[-4\lambda(r-h-2D)
       -\frac{8\lambda hM(N-D)}s\right].
\end{aligned}
\]
All coefficients in these expressions are rational for rational data and a rational test point. Only one positive square root needs enclosure. Interval evaluation of the two derivatives and of the function value therefore yields a completely rational supporting plane with outward error control. Testing its lower endpoint at the vertices \((0,0),(r,0),(0,r)\) covers every feasible point, rather than just a numerical mesh. The same square-root enclosure gives the attainable upper bound through (B13). A point obtained by any exploratory method is acceptable because the certificate independently checks the inequalities it needs.

## B8. The zero-floor face

**Proposition B6.** With \(p=0\) and \(1/2\le F\le1\),
\[
f_{\min}(0,F)=(2F-1)^2.
\tag{B18}
\]
The minimum is attained with outcome probability \(1/4\).

**Proof.** Put \(h=F\), \(r=1-h\), and \(k=2h-1\ge0\). Apply the support reduction with \(\lambda=k^2\). For reduced variables, the desired unnormalized inequality has left side
\[
J=(1-k^2)(k+2M)^2-4k^2(h+D)(r-D)
          -16k^2\sqrt{hMD(r-M-D)}.
\]
Using \(1-k^2=4hr\), expand this exactly as
\[
J=16khrM+4k^3D+4(1-k^2)M^2+4k^2D^2
             -16k^2\sqrt{hMND},
\quad N=r-M-D.
\]
Since \(N\le r\),
\[
J\ge
(4\sqrt{khrM}-2k\sqrt{kD})^2
+4(1-k^2)M^2+4k^2D^2\ge0.
\tag{B19}
\]
Thus \(U\ge k^2V\) for every pure residual pair. Decompose mixed residuals into pure members of \(\mathcal K_h\) as in B2 and extend this bilinear unnormalized inequality termwise. This avoids dividing by a zero-probability constituent. Divide only for the actual selected outcome when its probability is positive.

Equality is achieved by
\[
A=B=(\sqrt h\,I+i\sqrt{1-h}\,\sigma_y)/\sqrt2.
\]
These normalized unitary multiples satisfy \(V=1\) and \(U=k^2\), including \(h=1/2\) and \(h=1\). Equation (B5) gives \(q=1/4\). \(\square\)

## B9. The orthogonal-residual face

**Proposition B7.** For \(p=F\), with \(0\le F\le1\),
\[
f_{\min}(F,F)=F^2.
\tag{B20}
\]

**Proof.** Treat \(F=1\) directly. Otherwise \(h=0\), so pure residual amplitudes are traceless:
\(A=(u\cdot\sigma)/\sqrt2\), \(B=(v\cdot\sigma)/\sqrt2\), with unit Hermitian vector norms. Pauli multiplication gives
\[
U=|u\cdot v|^2,\qquad
V=U+1-|\bar u\cdot v|^2\le U+1.
\]
Consequently, wherever the outcome has positive probability,
\[
f\ge
\frac{F^2+(1-F)^2U}{1+(1-F)^2U}\ge F^2.
\]
Mixed residuals follow either from B1 when \(F>0\) or from the unnormalized inequality when \(F=0\). Choose the orthogonal Pauli amplitudes
\(A=\sigma_x/\sqrt2\), \(B=\sigma_z/\sqrt2\).
Then \(U=0,V=1\), so equality holds and \(q=1/4\). \(\square\)

## B10. Scope and relation to the earlier bounds

The model (B1) and the distinction between conditional fidelity and success probability are inherited from [DAW25]. That work obtains a sharp upper fidelity bound in the equal-parameter model, an explicitly non-sharp analytic lower bound, and lower estimates from a PPT relaxation. Theorem B3 supplies an attained product-input lower frontier in the region (B9), together with a convex formulation and an explicit physical witness. Propositions B6 and B7 close two boundary faces directly.

The condition \(h\ge1/2\) concerns the residual component after subtracting \(p\Phi\); it is stronger than \(F\ge1/2\). Its use in (B11) is indispensable to the present proof. Neither the same two-variable formula nor the removal of \(E\) is asserted for the remaining region \(0\lt h<1/2\). Independent links, the specified Bell projection, and the prescribed operator floor are likewise part of the theorem. Correlated input links, imperfect measurement instruments, and optimization over arbitrary heralding operations are different problems.

In the original calibration variables, the interior theorem requires \(F\ge(1+p)/2\), or equivalently \(p\le2F-1\). This makes the excluded region visible even when the measured fidelity is high: a floor close to \(F\) leaves a residual state with small Bell overlap. The theorem therefore cannot be extended by inspecting \(F\) alone. The floor is part of the prescribed admissible-state set, and its interpretation must be kept fixed when comparing the exact frontier with any relaxed estimate based on the same data.

Within this scope, the bound is operational: any pair satisfying the stated calibration data has conditional fidelity at least (B14), and actual normalized link states attain equality with the success probability in (B15). Thus the lower frontier identifies exactly what those calibration data certify about the selected event, while retaining the normalization that a non-postselected calculation omits.


# C. A sharp conditional fidelity law for arbitrary independent qubit links

We now consider arbitrary independent two-qubit resources with prescribed Bell fidelities, without imposing a common ideal component. This is the $p=0$ resource class in the preceding contamination model. The fidelity after selecting a specified sequence of Bell-measurement outcomes differs from the averaged fidelity in Part A because the success probability is state dependent. Its exact lower endpoint nevertheless has a simple angular expression. The expression $\cos^2(\sum_i\arccos\sqrt{F_i})$ and its coherent unitary equality examples are established for trace-preserving channel composition [CDWE19, Corollary 2]. Here the central issue is the normalization of products of arbitrary nonunitary $2\times2$ amplitude matrices. We prove the requisite matrix inequality directly, including heterogeneous link fidelities below $1/2$.

## C.1. A determinant estimate

**Lemma C1.** Let $m,n,d,e\in\mathbb R^3$, and write
\[
M=|m|^2,\quad N_0=|n|^2,\quad D=|d|^2,\quad E=|e|^2,
 \qquad M+N_0+D+E=1.
\]
For real numbers $\ell,j$ with $\ell\ge|j|$,
\[
|\ell\det(m,n,d)+j\det(m,e,d)|
       \le\ell\sqrt{(M+E)(D+E)}.
\tag{C.1}
\]

*Proof.* The triangle and Hadamard inequalities bound the left side by
$\ell\sqrt{MD}(\sqrt{N_0}+\sqrt E)$. Put $x=M+D$. When $x=0$ the assertion is immediate. Otherwise,
\[
\begin{aligned}
 MD\bigl[(\sqrt{N_0}+\sqrt E)^2-1\bigr]
 &=MD[-x+2\sqrt{N_0E}]\\
 &\le MD\,\frac{N_0E}{x}\\
 &\le\frac{xN_0E}{4}
 \le xE+E^2.
 \end{aligned}
\]
The first inequality is $2\sqrt{N_0E}\le x+N_0E/x$, the second uses $MD\le x^2/4$, and the last uses $N_0\le1$. Adding $MD$ proves
$MD(\sqrt{N_0}+\sqrt E)^2\le(M+E)(D+E)$, as required. \(\square\)

## C.2. A trace-angle inequality for arbitrary qubit filters

For a nonzero complex $2\times2$ matrix, define its trace angle by
\[
\Theta(A)=\arccos\frac{|\operatorname{tr}A|}
                           {\sqrt2\,\|A\|_{\mathrm F}}
 \in[0,\pi/2].
\]
This is the angle of its normalized vectorization from the Bell target, with global phase removed.

**Theorem C2 (normalized-product angle bound).** If $A,B\ne0$ and
$\alpha=\Theta(A)$, $\beta=\Theta(B)$ satisfy $\alpha+\beta\le\pi/2$, then
\[
|\operatorname{tr}(AB)|^2
 \ge 2\cos^2(\alpha+\beta)\|AB\|_{\mathrm F}^2.
\tag{C.2}
\]
If $\alpha+\beta<\pi/2$, then $AB\ne0$. Whenever $AB\ne0$, (C.2) is equivalent to
$\Theta(AB)\le\alpha+\beta$. For every allowed pair of angles, equality is attained by normalized unitary matrices.

*Proof.* Scaling and global phases allow us to assume $\|A\|_{\mathrm F}=\|B\|_{\mathrm F}=1$ and nonnegative real traces. With the Hermitian Pauli vector $\sigma=(\sigma_x,\sigma_y,\sigma_z)$, write
\[
A=\frac{aI+s\,U\cdot\sigma}{\sqrt2},\qquad
 B=\frac{bI+t\,V\cdot\sigma}{\sqrt2},
\]
where
\[
a=\cos\alpha,\quad s=\sin\alpha,\qquad
 b=\cos\beta,\quad t=\sin\beta,\qquad
 \|U\|=\|V\|=1.
\]
If $s=0$ or $t=0$, one factor is proportional to the identity and the result follows directly. Otherwise the complex unit vectors are well defined. Decompose them as
\[
U=m+d+i(n+e),\qquad V=m-d+i(n-e),
\]
with real three-dimensional vectors. Their equal unit norms give
\[
M+N_0+D+E=1,\qquad m\cdot d+n\cdot e=0.
\tag{C.3}
\]
Introduce
\[
\begin{gathered}
 r=st,\quad c=ab,\quad k=c-r=\cos(\alpha+\beta)\ge0,\\
 \ell=at+bs=\sin(\alpha+\beta),\quad j=bs-at=\sin(\alpha-\beta),\\
 y=D+E,\quad Z=M+E,\\
 P=4(m\cdot n-d\cdot e)^2,\qquad
 Q_0=4(n\cdot d-m\cdot e)^2,\\
 V_0=\det(m,n,d),\qquad W_0=\det(m,e,d).
 \end{gathered}
\]
We have $\ell^2+k^2=1$ and $\ell^2-j^2=4cr\ge0$, so $\ell\ge|j|$.

For clarity, set
$\mathcal N=|\operatorname{tr}(AB)|^2$ and
$\mathcal D=2\|AB\|_{\mathrm F}^2$.
Pauli multiplication gives the exact identities
\[
\mathcal N=(k+2rZ)^2+r^2P,
\tag{C.4}
\]
\[
\mathcal D=\mathcal N+\ell^2(M+N_0)+j^2(D+E)
       +4r^2(M+N_0)(D+E)-r^2Q_0
       +8r(\ell V_0+jW_0).
\tag{C.5}
\]
We derive the terms to keep track of complex phases. The scalar and vector coefficients in $2AB$ are
\[
c+r\,U\cdot V,\qquad at\,V+bs\,U+ir\,U\times V.
\]
The scalar has real part $k+2rZ$ and imaginary part $2r(m\cdot n-d\cdot e)$, giving (C.4). The vector coefficient equals
\[
\ell(m+in)+j(d+ie)
    +2r(m\times e+n\times d)
    -2ir(m\times d-n\times e).
\]
By (C.3), the squared norm of its first two terms is
$\ell^2(M+N_0)+j^2(D+E)$. The squared norm of the remaining terms is
$4r^2[(M+N_0)(D+E)-(m\cdot e-n\cdot d)^2]$.
Their real cross term is $8r(\ell V_0+jW_0)$. Together these expressions prove (C.5).

Subtracting $k^2\mathcal D$ from $\mathcal N$, and using $c=k+r$ and $M+N_0=1-y$, gives
\[
\begin{aligned}
 \mathcal N-k^2\mathcal D
 ={}&4r\bigl[k^3y+k^2ry^2+\ell^2kZ+\ell^2rZ^2
                    -2k^2(\ell V_0+jW_0)\bigr]\\
    &+\ell^2r^2P+k^2r^2Q_0.
 \end{aligned}
\tag{C.6}
\]
Lemma C1 bounds the determinant expression by $\ell\sqrt{Zy}$. Therefore
\[
\begin{aligned}
 \mathcal N-k^2\mathcal D
 \ge{}&4r\left[
       k(k\sqrt y-\ell\sqrt Z)^2
       +r(k^2y^2+\ell^2Z^2)\right]\\
      &+\ell^2r^2P+k^2r^2Q_0
 \ge0.
 \end{aligned}
\tag{C.7}
\]
This proves (C.2). In particular, the argument does not require $\alpha$ and $\beta$ separately to be at most $\pi/4$.

If $\alpha+\beta<\pi/2$, Cauchy–Schwarz gives
$|c+rU\cdot V|\ge c-r=k>0$, so the product is nonzero independently of any division. At $k=0$, the unnormalized inequality remains valid even if $AB=0$. Finally, choose $U=V=i n_*$ for a real unit vector $n_*$. Then $m=d=e=0$, $n=n_*$, and every term on the right of (C.7) vanishes. The corresponding matrices are common-axis unitary rotations divided by $\sqrt2$, and attain equality. \(\square\)

The closest matrix-level predecessor is [CDWE19, Appendix A, Theorem 7], which bounds the trace of a product of real matrices after division by the product of their individual Frobenius norms. That denominator differs from the product-matrix norm in (C.2); ordinary norm submultiplicativity does not supply the required constant. The normalized Choi fidelity used below is likewise an existing process quantity [SF16, Section II, Eq. (2) in the author v1].

The normalization in (C.2) is essential. A selected branch of a quantum operation generally has a variable squared Frobenius norm, whereas trace-preserving channel composition fixes the relevant Choi normalization. Thus applying a channel-composition fidelity bound directly to an arbitrary selected filter would leave a denominator uncontrolled. Equations (C.4)–(C.7) supply that control in dimension two.

**Corollary C2a (interior equality rigidity).** Suppose $\alpha,\beta>0$ and $\alpha+\beta<\pi/2$. Equality in (C.2) holds if and only if there are nonzero complex scalars $c_A,c_B$ and a real unit vector $n_*$ such that
\[
A=c_A(\cos\alpha\,I+i\sin\alpha\,n_*\cdot\sigma),\qquad
B=c_B(\cos\beta\,I+i\sin\beta\,n_*\cdot\sigma).
\]

*Proof.* Apply the normalization and phase choice used in Theorem C2. Its parameters satisfy $r,k,\ell>0$. If the left side of (C.7) is zero, the nonnegative terms $4r^2k^2y^2$ and $4r^2\ell^2Z^2$ force $y=Z=0$. Since $y=D+E$ and $Z=M+E$, this implies $M=D=E=0$. Hence $m=d=e=0$, $|n|=1$, and $U=V=in$. Restoring the removed scalars gives the displayed form. Conversely these common-axis rotations attain equality by Theorem C2. The strict angle assumptions are essential: if one angle is zero, its factor is proportional to the identity and the other factor need not be unitary. \(\square\)


## C.3. Fixed-fidelity decomposition of mixed resources

Let $\Phi=|\Phi\rangle\langle\Phi|$ denote the projector onto
$|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2$.

**Lemma C3.** Every two-qubit density matrix in
\[
\mathcal K_F=\{\rho\ge0:\operatorname{tr}\rho=1,\
                              \operatorname{tr}(\Phi\rho)=F\}
\]
is a finite convex combination of pure states in the same set.

*Proof.* Suppose an extreme point $\rho$ had rank $R\ge2$. Hermitian operators supported on its range form a real vector space of dimension $R^2\ge4$. The conditions
$\operatorname{tr}X=\operatorname{tr}(\Phi X)=0$ impose at most two real linear constraints, so there is a nonzero supported solution $X$. The restriction of $\rho$ to its range is positive definite. Hence, for sufficiently small $\eta>0$, both $\rho+\eta X$ and $\rho-\eta X$ are positive and belong to $\mathcal K_F$, contradicting extremality. Thus every extreme point has rank one. Conversely, a rank-one member is extreme among all density matrices and therefore in $\mathcal K_F$. Finite-dimensional compact convexity now gives the asserted finite decomposition. \(\square\)

Each constituent in this decomposition has the prescribed fidelity $F$. An arbitrary spectral decomposition need not have this property and would not support the argument below.

## C.4. Exact conditional fidelity for a complete chain

Consider $N\ge1$ independent resource states $\rho_i$ with
$\operatorname{tr}(\Phi\rho_i)=F_i\in[0,1]$. At each step, perform an ideal Bell measurement on the two middle registers, condition on a specified outcome, and apply the standard correction on the right endpoint. Denote the unnormalized output for the complete specified outcome word by $\omega$, its probability by $q=\operatorname{tr}\omega$, and, when $q>0$, its conditional fidelity by
$f=\operatorname{tr}(\Phi\omega)/q$.

**Theorem C4 (sharp conditional chain envelope).** Define
\[
\theta_i=\arccos\sqrt{F_i},\qquad S=\sum_{i=1}^N\theta_i.
\]
For every fixed outcome word, the exact minimum conditional fidelity over all admissible independent resources with positive branch probability is
\[
f_{\min}(\mathbf F)=\cos^2\bigl(\min\{S,\pi/2\}\bigr).
\tag{C.8}
\]
The minimum is attained by pure maximally entangled resources, with
\[
q=4^{-(N-1)}.
\tag{C.9}
\]
If $S<\pi/2$, every admissible independent resource family has positive probability for the specified branch.

*Proof.* Use the row-vectorization convention
$\operatorname{vec}(A)=\sum_{i,j}A_{ij}|i,j\rangle$.
For a normalized pure input,
$\|A\|_{\mathrm F}=1$ and its Bell fidelity is $|\operatorname{tr}A|^2/2$.
Projection of the middle registers of
$\operatorname{vec}(A)\otimes\operatorname{vec}(B)$ onto $|\Phi\rangle$
gives $\operatorname{vec}(AB)/\sqrt2$. Thus the conditional fidelity is
$|\operatorname{tr}(AB)|^2/(2\|AB\|_{\mathrm F}^2)$.

To include other outcomes without changing the fidelity constraints, use the real Pauli representatives $E_s\in\{I,X,Z,XZ\}$. The Bell vector $(I\otimes E_s)|\Phi\rangle$ gives uncorrected matrix $AE_s^TB/\sqrt2$. Applying $E_s^\dagger$ on the right endpoint changes it to
\[
\frac{AE_s^TB\overline{E_s}}{\sqrt2}
   =\frac{A(E_s^\dagger B E_s)}{\sqrt2}.
\tag{C.10}
\]
The real convention ensures $E_s^T=E_s^\dagger$ and $\overline{E_s}=E_s$. Conjugation preserves both trace and Frobenius norm. Repeating (C.10) therefore reduces every fixed outcome word to a product of amplitude matrices with unchanged individual angles.

For pure inputs and $S<\pi/2$, Theorem C2 inductively gives
\[
\Theta(A_1\cdots A_j)\le\sum_{i=1}^j\theta_i.
\tag{C.11}
\]
Every product is nonzero by the strict part of that theorem. At $S=\pi/2$, the desired final lower bound is simply zero, so zero products cause no difficulty in the unnormalized inequality. For $S>\pi/2$ the same zero lower bound is immediate.

Apply Lemma C3 to every mixed resource. The tensor product of the resulting decompositions expands the unnormalized branch output as a nonnegative combination of pure-tuple outputs. The inequality
\[
\operatorname{tr}(\Phi\omega)\ge
       \cos^2(\min\{S,\pi/2\})\,\operatorname{tr}\omega
\tag{C.12}
\]
holds for each tuple and passes term by term to the mixture, including zero-probability constituents. Division is performed only when the total probability is positive. If $S<\pi/2$, all pure constituents have positive branch probability; hence so does the mixture.

It remains to prove attainment over the entire fidelity range. Take effective amplitude matrices
\[
A_i=U_i/\sqrt2,\qquad
 U_i=\cos\theta_i\,I+i\sin\theta_i\,n_i\cdot\sigma,
 \qquad |n_i|=1.
\tag{C.13}
\]
These are normalized maximally entangled input vectors with the required fidelities. If $S\le\pi/2$, choose a common axis. Their product has normalized trace angle $S$ and attains (C.8).

If $S\ge\pi/2$, align the axes until the accumulated angle $\gamma<\pi/2$ first reaches or crosses $\pi/2$ upon adding an angle $\theta$. When $\gamma=0$ and $\theta=\pi/2$, the new product is already traceless. Otherwise choose the new axis so that
\[
n_{\mathrm{old}}\cdot n_{\mathrm{new}}
    =\cot\gamma\,\cot\theta\in[0,1].
\tag{C.14}
\]
This makes the product's scalar coefficient
$\cos\gamma\cos\theta-\sin\gamma\sin\theta\,
n_{\mathrm{old}}\cdot n_{\mathrm{new}}$ vanish. The resulting special unitary matrix is traceless and hence equals $in\cdot\sigma$ for a real unit vector $n$. For every later factor, choose its axis perpendicular to the current $n$. Multiplication then preserves zero trace. The final conditional fidelity is zero.

All these choices are unitary. Consequently
$\|A_1\cdots A_N\|_{\mathrm F}^2=2^{1-N}$, and the $N-1$ Bell contractions give
$q=2^{-(N-1)}2^{1-N}=4^{-(N-1)}$.
For a specified outcome word, undo the conjugations in (C.10) in the input matrices to realize the same effective construction. This proves attainment, including $N=1$, when the word is empty and $q=1$. \(\square\)

The equality construction is permitted to depend on the specified outcome word; simultaneous attainment for every word is not claimed. No condition $F_i\ge1/2$ appears in Theorem C4. Its only nontrivial angular restriction is on the sum, and the formula covers the complementary region through a positive-probability zero-fidelity construction.

The result concerns alignment with one corrected Bell target. A maximally entangled state may have zero overlap with that target, as the attaining family explicitly demonstrates. Thus a low value of (C.8) is not a separability certificate. Likewise, positivity of $q$ does not establish a useful communication rate; (C.9) records the probability of the particular attaining branch. These distinctions are necessary when comparing conditional and non-postselected fidelity guarantees.

## C.5. Failure in every higher local dimension

The restriction to $2\times2$ amplitude matrices is substantive. The analogous conditional angle law fails already for two identical diagonal filters, with fidelities arbitrarily close to one.

**Proposition C5 (dimension obstruction).** For every integer $d\ge3$, there are normalized pure $d\times d$ resource states with identical Bell fidelities approaching one whose positive-probability maximally entangled measurement branch has fidelity strictly below
$\cos^2(2\arccos\sqrt F)=(2F-1)^2$.

*Proof.* Let $t>0$ and take
\[
A=B=\frac{\operatorname{diag}(1+t,1,\ldots,1)}
                  {\sqrt{d+2t+t^2}}.
\]
The fidelity of either normalized vectorization to
$|\Phi_d\rangle=d^{-1/2}\sum_j|j,j\rangle$ is
\[
F(t)=\frac{(d+t)^2}{d(d+2t+t^2)}.
\]
Conditioning the middle registers on $|\Phi_d\rangle$ yields amplitude $A^2/\sqrt d$, so
\[
f(t)=\frac{(d+2t+t^2)^2}
              {d(d+4t+6t^2+4t^3+t^4)},\qquad
 q(t)=\frac{d+4t+6t^2+4t^3+t^4}
              {d(d+2t+t^2)^2}>0.
\tag{C.15}
\]
Direct expansion gives
\[
\begin{aligned}
 F(t)&=1-\frac{d-1}{d^2}t^2
           +\frac{2(d-1)}{d^3}t^3+O(t^4),\\
 f(t)&=1-\frac{4(d-1)}{d^2}t^2
           -\frac{4(d-4)(d-1)}{d^3}t^3+O(t^4).
 \end{aligned}
\]
It follows that
\[
f(t)-(2F(t)-1)^2
   =-\frac{4(d-1)(d-2)}{d^3}t^3+O(t^4).
\tag{C.16}
\]
The cubic coefficient is negative for every $d\ge3$. For sufficiently small positive $t$, the proposed inequality therefore fails, although $F(t)>1/2$ and the angle sum is below $\pi/2$. \(\square\)

The counterexample family works on a dimension-independent interval: for every integer $d\ge3$ and every $0\lt t\le1/4$, the inputs in Proposition C5 strictly violate the proposed angle bound. To see this without relying only on the asymptotic sign, put
\[
D_t=d+2t+t^2,\qquad H_t=d+4t+6t^2+4t^3+t^4,
\]
\[
P_t=d-2-2t-t^2,\qquad
Q_t=4d^2+(d^2+10d)t+(2d+8)t^2-(d-4)t^3.
\]
Direct polynomial expansion gives the exact factorization
\[
f(t)-(2F(t)-1)^2
=-\frac{(d-1)t^3P_tQ_t}{d^2D_t^2H_t}.
\tag{C.16a}
\]
Here $P_t\ge7/16>0$. Also
\[
Q_t=4d^2-dt^3+(d^2+10d)t+(2d+8)t^2+4t^3
\ge4d^2-d/64>0.
\]
All denominator factors are positive. Moreover
\[
F(t)=1-\frac{(d-1)t^2}{dD_t}
\ge1-\frac{t^2}{d}\ge\frac{47}{48}>\frac12.
\]
Thus the violation lies in the nontrivial angular range throughout this explicit interval, and the same formula makes $F(t)\to1$ as $t\downarrow0$ transparent.


For an exact two-qubit-block example, choose $d=4$ and $t=1/5$. Then
\[
F=\frac{147}{148},\qquad
 f=\frac{4107}{4228},\qquad
 q=\frac{1057}{16428},
\]
while
\[
(2F-1)^2=\frac{5329}{5476},\qquad
 f-(2F-1)^2=-\frac{5135}{2894066}<0.
\]
The variable normalization of a selected filter thus prevents a direct dimension-independent extension of Theorem C2. In particular, the conditional result in this part and the arbitrary-block averaged results in Part A have different dimensional scopes.


## C.6. Completely positive qubit operations with variable success probability

The same argument has a direct process interpretation. Let $\mathcal E$ be a nonzero completely positive linear map on qubit matrices, with Kraus operators $K_j$. It need not preserve trace. Define
\[
J_{\mathcal E}=(\mathcal E\otimes\operatorname{id})(\Phi)
 =\frac12\sum_j|K_j\rangle\rangle\langle\langle K_j|,
\qquad
\widehat F(\mathcal E)
 =\frac{\operatorname{tr}(\Phi J_{\mathcal E})}
        {\operatorname{tr}J_{\mathcal E}}
 =\frac{\sum_j|\operatorname{tr}K_j|^2}
        {2\sum_j\|K_j\|_{\mathrm F}^2}.
\tag{C.17}
\]
This normalized Choi fidelity is independent of the Kraus representation and of a positive scalar rescaling of the map. For a trace-nonincreasing operation, $\operatorname{tr}J_{\mathcal E}$ is its success probability on the maximally mixed input. It is not asserted to be the same for every input. The normalized quantity is not a new definition; normalized Choi fidelities for quantum filters are explicit in [SF16, Section II, Eq. (2) in the author v1]. Such process fidelities are used for conditional operations, including the non-trace-preserving process characterization in [Z14, author manuscript supplementary text, Section IV, Eq. (S27)].

**Corollary C6 (normalized Choi composition).** For nonzero completely positive qubit maps $\mathcal E_1,\ldots,\mathcal E_N$, let
\[
S=\sum_i\arccos\sqrt{\widehat F(\mathcal E_i)}.
\]
Whenever the composition $\mathcal E_N\circ\cdots\circ\mathcal E_1$ is nonzero,
\[
\widehat F(\mathcal E_N\circ\cdots\circ\mathcal E_1)
 \ge\cos^2\bigl(\min\{S,\pi/2\}\bigr).
\tag{C.18}
\]
If $S<\pi/2$, the composition is necessarily nonzero. For every prescribed fidelity vector the bound is attained, even within the class of unitary channels. Thus it is also the sharp bound for trace-nonincreasing qubit operations.

*Proof.* Normalize each Choi matrix to a density matrix. Lemma C3 decomposes it into normalized pure vectors $|A_{ij}\rangle\rangle$, all with the same fidelity $\widehat F(\mathcal E_i)$. If $z_i=\operatorname{tr}J_{\mathcal E_i}$ and the decomposition weights are $w_{ij}$, the matrices
\[
L_{ij}=\sqrt{2z_iw_{ij}}\,A_{ij}
\]
form a Kraus representation of $\mathcal E_i$: their Choi matrix equals $J_{\mathcal E_i}$, and equality of Choi matrices is equality of the linear maps, as is seen by comparing the matrix-unit coefficients. Discard zero weights. Each nonzero normalized Kraus matrix therefore has trace angle $\arccos\sqrt{\widehat F(\mathcal E_i)}$.

The composition has Kraus matrices $L_{Nj_N}\cdots L_{1j_1}$. Theorem C2 gives the unnormalized trace inequality for every such product when $S<\pi/2$; summing it over all index tuples gives (C.18). At and beyond a right angle the claimed inequality is nonnegativity. When the sum is strict, every product of nonzero factors is nonzero by the same induction as in Theorem C4, so the composition cannot vanish. The unitary constructions of that theorem realize equality for all fidelity vectors. \(\square\)

This is an application of the normalized-filter theorem, rather than a separate source of mathematical novelty. It controls a normalized Choi quantity. Because an operation's success probability may depend on its input, no unconditional identification with an average of normalized output-state fidelities is made. The higher-dimensional examples in Proposition C5 are themselves valid trace-nonincreasing single-Kraus operations: their Frobenius norm is one, so their operator norm is at most one. Hence the dimension obstruction also applies to this process formulation.


# References

- **[SF16]** M. Sedlák and J. Fiurášek, “Generalized Hofmann quantum process fidelity bounds for quantum filters,” *Physical Review A* **93**, 042316 (2016). DOI: [10.1103/PhysRevA.93.042316](https://doi.org/10.1103/PhysRevA.93.042316). [Author manuscript, arXiv:1506.03659v1](https://arxiv.org/html/1506.03659v1). Its normalized Choi fidelity and probe-based certification bounds are prior definitions and results; they are not claimed here as new.

- **[Z14]** Y. P. Zhong, Z. L. Wang, J. M. Martinis, A. N. Cleland, A. N. Korotkov and H. Wang, “Reducing the impact of intrinsic dissipation in a superconducting circuit by quantum error detection,” *Nature Communications* **5**, 3135 (2014). DOI: [10.1038/ncomms4135](https://doi.org/10.1038/ncomms4135). [Institutional author manuscript](https://escholarship.org/content/qt5pc0m0z8/qt5pc0m0z8.pdf), whose preprint title differs slightly; the supplementary text's Section IV distinguishes normalized process fidelity from success-weighted state-fidelity averages. No experimental validation of the present bounds is asserted.

- **[BB01]** G. Bowen and S. Bose, “Teleportation as a Depolarizing Quantum Channel, Relative Entropy, and Classical Capacity,” *Physical Review Letters* **87**, 267901 (2001). DOI: [10.1103/PhysRevLett.87.267901](https://doi.org/10.1103/PhysRevLett.87.267901). Author manuscript: [arXiv:quant-ph/0107132](https://arxiv.org/abs/quant-ph/0107132).
- **[DAW25]** B. Davies, G. Avis and S. Wehner, “On the accuracy of twirled approximations in repeater chains,” [arXiv:2509.16689v1](https://arxiv.org/html/2509.16689v1). The results used for context concern non-postselected Bell-diagonal exactness and fidelity estimates; Theorem A1 gives the physical reduction used here directly.
- **[KSVF96]** A. Kuznetsov, F. Swarts, A. J. Han Vinck and H. C. Ferreira, “On the Undetected Error Probability of Linear Block Codes on Channels with Memory,” *IEEE Transactions on Information Theory* **42**(1), 303–309 (1996). [Institutional full text](https://www.uni-due.de/imperia/md/content/dc/kuznetsov-swarts-1996.pdf). Its Introduction attributes the stated Jensen lower bound to V. I. Korzhik, “Bounds on undetected error probability and optimum group codes in a channel with feedback,” *Radiotekhnika* **20**, 27–33 (1965).


- **[CDWE19]** A. Carignan-Dugas, J. J. Wallman and J. Emerson, “Bounding the average gate fidelity of composite channels using the unitarity,” *New Journal of Physics* **21**, 053016 (2019). DOI: [10.1088/1367-2630/ab1800](https://doi.org/10.1088/1367-2630/ab1800). [Author manuscript, arXiv:1610.05296v4](https://arxiv.org/pdf/1610.05296). Corollary 2 supplies the earlier trace-preserving channel angle law.

- **[D26]** B. J. Davies, *Performance analysis of near-term quantum networks*, doctoral dissertation, Delft University of Technology (2026), Chapter 6, especially Sections 6.4.3 and 6.7.4. DOI: [10.4233/uuid:b7675c52-3e30-457d-9774-c58e42e31b5d](https://doi.org/10.4233/uuid:b7675c52-3e30-457d-9774-c58e42e31b5d).
