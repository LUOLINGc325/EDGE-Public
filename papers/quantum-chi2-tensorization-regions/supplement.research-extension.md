# Sharp Regularization, Neutral Factors, and Scalar Criteria for Quantum Chi-Square Tensorization

## Abstract

We study exact tensorization of physical fixed-reference quantum chi-square contraction coefficients, with faithful input and output references throughout. We prove three structural results with distinct quantifiers. First, a channel that factors through a finite-dimensional block algebra with a central intermediate reference tensorizes with every other channel for every normalized symmetric monotone kernel. This includes every entanglement-breaking factor at every faithful reference and every channel whose input or output reference is maximally mixed; it gives an exact deletion rule in arbitrary products. Second, within the family of channels that erase finite classical flags and apply phase-covariant qubit branches with a common branch output reference, every tensorization failure at any finite copy number reduces to a pair of channels from input Hilbert spaces of dimension at most four to qubits. At most two flags and maximal one-way damping on each flag suffice. A criterion with six real log-odds parameters and at most seven explicit scalar comparisons per tuple is therefore necessary and sufficient for this entire family. Third, consider the geometric bridge
\[
\mathcal G_\theta\kappa(x)=x^{-(1-\theta)/2}\kappa(x)^\theta,
\qquad 0\le\theta\le1.
\]
The largest parameter interval guaranteeing tensorization uniformly over every base kernel and all finite-dimensional CPTP products is exactly \([0,1/3]\); every larger parameter has an explicit finite faithful qubit counterexample. We also derive a general identity-flag Loewner obstruction for arbitrary channels and an explicit conversion of each strict violation to physical states. A fixed \(4\to2\) channel excludes every mean-alpha parameter in \([0,1/11]\). Complete earlier results on interpolation, mixtures, reciprocal transfer, spectra, and the unflagged qubit classification are retained with their original scope and attribution. The unrestricted classification of all unregularized kernels remains open, as does the mean-alpha interval \((1/11,1/3)\).

## 1. Problem, conventions, and contribution map

All matrix algebras are finite dimensional. A channel is a completely positive trace-preserving (CPTP) map, and all specified input and output reference states are faithful. Input and output dimensions may differ. Let \(\mathcal K\) consist of positive operator-monotone-decreasing functions on \((0,\infty)\) satisfying
\[
\kappa(1)=1,\qquad x\kappa(x)=\kappa(x^{-1}).
\]
For a faithful state \(\sigma\), set \(L_\sigma(X)=\sigma X\), \(R_\sigma(X)=X\sigma\), and
\[
\Omega_\sigma^\kappa=R_\sigma^{-1}\kappa(L_\sigma R_\sigma^{-1}),\qquad
D_\kappa(\rho\Vert\sigma)=\operatorname{Tr}(\rho-\sigma)\Omega_\sigma^\kappa(\rho-\sigma).
\]
The fixed-reference coefficient is
\[
\eta_\kappa(E,\sigma)=\sup_{\rho\ne\sigma}
\frac{D_\kappa(E\rho\Vert E\sigma)}{D_\kappa(\rho\Vert\sigma)}.
\]
A one-dimensional input has coefficient zero. This coefficient is the squared induced norm of \(E\) on the real traceless Hermitian tangent space: every state difference belongs to that space, and every nonzero tangent \(H\) gives a positive state \(\sigma+\varepsilon H\) for sufficiently small nonzero real \(\varepsilon\), with the same homogeneous quotient. This representation and monotone-metric data processing are established tools [S1, S3, S4].

The general mathematical question is to characterize all \(\kappa\in\mathcal K\) for which
\[
\eta_\kappa\left(\bigotimes_{i=1}^n E_i,\bigotimes_{i=1}^n\sigma_i\right)
=\max_i\eta_\kappa(E_i,\sigma_i)
\]
for every nonempty finite family, \(n\ge1\), of CPTP maps and faithful input/output references. This formulation fixes the references; it does not optimize over them or introduce an arbitrary auxiliary system. The results below completely answer the uniform geometric-regularization question and the tensorization question for the full finite flagged phase-covariant qubit family. They also identify broad neutral channel-reference pairs for every kernel and a general necessary operator obstruction. The unrestricted kernel question keeps its original quantifiers.

| Result | Exact quantifiers and conclusion | Relationship to the other results |
|---|---|---|
| Neutral tensor factors, Theorem N1 | Every kernel in \(\mathcal K\): a central-reference factorization gives exact tensorization with any CPTP partner and an exact deletion rule in finite products | Includes all entanglement-breaking factors and tracial input/output references; the factorization is sufficient, with no converse claimed |
| Bounded witnesses, Theorem W7 | Throughout the finite flagged phase-covariant qubit family, every failure reduces to two maximal-damping binary flags with input Hilbert-space dimensions at most four | All branches within a factor share its output reference; unrestricted CPTP sufficiency is not asserted |
| Probability-free scalar criterion, Theorem B2 and Theorem W7 | For every tuple of six real log odds, at most seven explicit comparisons characterize the full flagged family | The comparisons remove flag probabilities, unbounded flags, copy number, and matrix dimension; they do not replace the universal six-real-variable quantifier by sampling |
| General identity-flag obstruction, Theorem L1 | A necessary Loewner inequality for arbitrary finite CPTP pairs; every strict failure gives finite physical channel and state witnesses | An operator obstruction, not a complete kernel criterion or a sufficiency theorem |
| Sharp uniform geometric regularization, Theorems G6 and G8 | Every base \(\kappa\in\mathcal K\), every finite CPTP product: the guaranteed bridge parameters are exactly \(0\le\theta\le1/3\) | The geometric bridge itself and its admissibility are prior [S3, Proposition 4.10]; the theorem concerns the best uniform physical SDPI guarantee and matching finite counterexamples |
| Scalar reformulation of an existing classification, Theorem Q2 | Every admissible kernel within all heterogeneous phase-covariant qubit products: tensorization iff \(g(x+y)\le g(x)+g(y)\) on \(\mathbb R\) | The full heterogeneous classification already appears as differential test (H) in [P0]; the present statement removes the explicit sign parameters. It is not a new channel-class classification |
| Existing qubit mean-alpha threshold recovered, Theorem Q3 | The entire heterogeneous phase-covariant qubit family tensorizes iff \(\alpha\ge\alpha_c=1/2-1/(2\sqrt{6\sqrt3-9})\) | Both the identical-damping and full heterogeneous results are already in [P0]; their complete earlier proofs are retained in Appendices A.5 and B.2 |
| Additional scalar applications, Section I.8 | All uniform mean-alpha mixtures on any interval \( [a,1/2] \), including the BKM reciprocal pair, tensorize within the full qubit family | Deduced here from the scalar form of the prior criterion; no unrestricted CPTP assertion is made |
| Flagged-channel obstruction, Parts II--III | A complete local and two-copy spectrum; one fixed \(4\to2\) CPTP channel and fixed references exclude every \(\alpha\in[0,1/11]\) | Strictly separates the classified qubit family from arbitrary finite-dimensional CPTP maps; no sharpness at \(1/11\) is asserted |
| Earlier positive and spectral results, Appendices A--B | Mean-alpha \(\alpha\in[1/3,1/2]\) for all CPTP products; Borel mixtures, reciprocal transfer, sharp fixed-midpoint envelopes, full qubit product spectra, the minimum-kernel witness, and its exact replacement-noise region | All mathematical statements and complete proofs are retained; these are foundations and are not presented as newly derived in Parts I--III |

The parameters \(\theta\) and \(\alpha\) have different meanings. The first is the bridge exponent applied to an arbitrary fixed base kernel. The second indexes \(\kappa_\alpha(x)=(x^{-\alpha}+x^{\alpha-1})/2\). The sharp uniform statement at \(\theta=1/3\) does not prove a sharp unrestricted mean-alpha transition at \(\alpha=1/3\).

### 1.1. Relation to prior work

Cao and Lu [S1, Theorem 1 and Lemma 12] prove arbitrary-channel tensorization at the geometric midpoint and develop the tangent-space and Petz framework. Cao [S2, Proposition 2, Corollary 3, and Section 4] gives a physical mean-alpha endpoint counterexample and failure near zero, while leaving its full transition open. These results supply context for, rather than claims of novelty in, the present constructions. Hiai, Kosaki, Petz and Ruskai [S3] establish the monotone-kernel representation and reciprocal operation. Their Proposition 4.10 already proves closure of \(\mathcal K\) under pointwise geometric bridges. We restate that closure only to make the proof self-contained.

The numerical value \(1/3\) also occurs in a different problem in [S3]. Example 4.13 and Theorems 6.3 and 6.6 concern bridges from the minimum kernel to an extreme resolvent kernel and a kernel-dependent threshold \(1/4\le\lambda_c(\nu)\le1/3\) for membership in \(\mathcal K^+\), meaning complete positivity of the metric superoperator. Our bridge starts at the geometric midpoint and its parameter is tested against physical fixed-reference contraction coefficients for all product channels. Neither complete positivity of a metric superoperator nor its failure is used to establish the SDPI statements here.

Complex interpolation, weighted time reversal, and the distinction between complex and Hermitian norms are existing methods. In particular, George and Tomamichel [S4, Lemmas 54 and 56, Theorem 61, Corollary 63, and Section V.C] treat complex power-weight correlations and physical midpoint tensorization. Their complex power norm is not automatically the symmetric mean-alpha physical norm. Related interpolation and recovery arguments appear in [S5, Proposition 5.4 and Corollary 5.5]. The new role of these tools in Part I is to interpolate every monotone endpoint on common orthogonal support sectors and to match the resulting uniform radius with explicit physical obstructions.

The public antecedent [P0] already contains the full heterogeneous differential criterion, the heterogeneous mean-alpha threshold, and the exact two-copy replacement-noise region of the minimum-kernel example. Appendix B reproduces the latter two components in full. Theorem Q2 is an equivalent scalar reformulation of that existing criterion, and Theorem Q3 is a second derivation of its existing threshold; neither is counted here as a newly classified channel family.

Raginsky [B1, Section 3.5, Theorem 3.9] provides a useful broader information-theoretic comparison: for finite classical channels and a fixed reference distribution, subadditivity and homogeneity of the relevant \(\Phi\)-entropy imply the product-maximum formula. The present quantum problem concerns noncommuting perturbations under a Hermitian constraint. Its arbitrary-kernel regularization theorem supplies a uniform sufficient mechanism, the scalar reformulation of the existing qubit criterion makes that family-specific classification directly testable, and its flagged example shows that even that exact qubit criterion does not settle the larger channel class. The classical theorem is a conceptual comparison, not an unproved implication for quantum metrics.

The surrounding literature also studies reference-optimized contraction coefficients [S7], entropy contraction and approximate factorization [S6], primitive-channel time iteration [S8], conditional and ordinary relative-entropy tensorization [S9], complete entropy contraction [S10], and hypercontractivity or logarithmic-Sobolev tensorization [S11]. Their divergences, reference conventions, or quantifiers differ from those fixed above. Tensorization of divergence values on pairs of product distributions [S12], matrix-valued tests of classical random variables [S13], and qubit-to-bosonic norm inequalities [S14] likewise do not identify the present class by their stated results.



The local-reference embedding used in Lemma G2 is already Cao--Lu [S1, Lemma 7(i), Eq. (18)]. Their Lemma 15, Eqs. (41)--(42), also supplies the underlying local/correlation orthogonal decomposition. These identities are restated with proofs to keep the applications self-contained; they are not counted as newly introduced mechanisms. The central-reference factorization theorem in Part IV uses this existing structure to control a correlation sector by the arbitrary partner's physical coefficient. Its entanglement-breaking corollary invokes only the established finite measure-and-prepare representation [S15, Theorems 2 and 4]. The exact hypotheses of the earlier QC theorem and the present result are compared in Section IV.5.

### 1.2. Organization and notation

Part I contains the sharp arbitrary-kernel regularization theorem, its converse, and a scalar reformulation of the existing heterogeneous phase-covariant qubit criterion. Part II derives the full flagged spectrum and a rational \(\alpha=1/12\) example, then Part III proves the stronger uniform exclusion through \(\alpha=1/11\). Part IV proves the neutral-factor theorem. Parts V and VI give the complete flagged-family reduction and scalar criterion. Part VII gives an arbitrary-channel operator obstruction. Appendix A retains the full positive, reciprocal, mixture, comparison, spectral, and restricted-threshold arguments. Appendix B retains the additional replacement-noise formula and heterogeneous differential classification already in [P0]. Labels G and Q belong to Part I; F denotes the initial flagged results, N the neutral-factor theorem, W the bounded-witness reduction, B the finite scalar test, and L the general operator obstruction. Numerical equation labels in the appendix are local to its named components. In Part I, \(H=\log h\); the retained mixture-envelope component uses its original notation \(H_\mu=h_\mu\), explicitly defined there.


## Part I. Sharp geometric regularization and a scalar form of the qubit classification

Write \(c_\kappa(a,b)=b^{-1}\kappa(a/b)\), so that in a reference eigenbasis \(\Omega_\sigma^\kappa(E_{ij})=c_\kappa(s_i,s_j)E_{ij}\), and put \(q_{\kappa,\sigma}(X)=\operatorname{Tr}X^*\Omega_\sigma^\kappa(X)\). In the following formulas \(r=\eta_{1/2}\) denotes the geometric-midpoint coefficient, namely the coefficient for \(\kappa_{1/2}(x)=x^{-1/2}\).

### I.1. Admissibility of geometric regularization

For \(\kappa\in\mathcal K\) and \(0\le\theta\le1\), define
\[
 \mathcal G_\theta\kappa(x)
 :=x^{-(1-\theta)/2}\kappa(x)^\theta.
 \tag{G1}
\]
Thus \(\mathcal G_0\kappa=x^{-1/2}\), \(\mathcal G_1\kappa=\kappa\), and in logarithmic coordinates
\[
 h_\kappa(t)=e^{t/2}\kappa(e^t),\qquad
 h_{\mathcal G_\theta\kappa}(t)=h_\kappa(t)^\theta.
 \tag{G2}
\]

**Lemma G1 (existing geometric-bridge closure, restated).** \(\mathcal G_\theta\kappa\in\mathcal K\). This is a special case of HKPR 2013, Proposition 4.10; the proof below is included for completeness and is not claimed as new.

**Proof.** Positivity, normalization and symmetry follow directly from (G1). To prove operator monotonicity, use the weighted matrix geometric mean
\[
 P\#_\theta Q=P^{1/2}(P^{-1/2}QP^{-1/2})^\theta P^{1/2}.
\]
Its joint monotonicity can be seen, for \(0\lt \theta\lt 1\), from the positive integral
\[
 P\#_\theta Q=\frac{\sin(\pi\theta)}\pi
 \int_0^\infty t^{\theta-1}(P^{-1}+tQ^{-1})^{-1}\,dt.
 \tag{G3}
\]
The formula follows by conjugating with \(P^{1/2}\) and applying the scalar beta integral to the spectral calculus of \(P^{-1/2}QP^{-1/2}\). Each integrand is jointly increasing in \(P,Q\), because inversion reverses operator order twice. The endpoints follow directly.

If \(A\le B\), then \(A^{-1/2}\ge B^{-1/2}\) and \(\kappa(A)\ge\kappa(B)\). Therefore
\[
 A^{-1/2}\#_\theta\kappa(A)
 \ge B^{-1/2}\#_\theta\kappa(B).
\]
Within each side the two matrices commute, so this is exactly
\((\mathcal G_\theta\kappa)(A)\ge(\mathcal G_\theta\kappa)(B)\). This use of the established weighted geometric mean is an admissibility argument, not an originality claim for matrix means. \(\square\)

### I.2. Metric-independent conditional projections

The following established compatibility [S1, Lemma 7(i), Eq. (18)] is the reason arbitrary monotone-metric endpoints can be used, even though their product metrics need not factor. The local/correlation decomposition is also present in [S1, Lemma 15, Eqs. (41)--(42)].

**Lemma G2.** For every \(\lambda\in\mathcal K\), faithful \(\sigma_1,\sigma_2\), and matrix \(A\),
\[
 \Omega_{\sigma_1\otimes\sigma_2}^{\lambda}(A\otimes\sigma_2)
 =\Omega_{\sigma_1}^{\lambda}(A)\otimes I.
 \tag{G4}
\]
Consequently the maps
\[
 P_1(X)=\sigma_1\otimes\operatorname{Tr}_1X,
 \qquad P_2(X)=\operatorname{Tr}_2X\otimes\sigma_2
 \tag{G5}
\]
are commuting orthogonal projections in the full complex Hilbert space with norm \(q_{\lambda,\sigma_1\otimes\sigma_2}^{1/2}\). The four reference/local/correlation sectors are orthogonal for every \(\lambda\):
\[
 \mathbb C\sigma_1\otimes\mathbb C\sigma_2,\quad
 V_1\otimes\mathbb C\sigma_2,\quad
 \mathbb C\sigma_1\otimes V_2,\quad V_1\otimes V_2,
 \quad V_i=\{X:\operatorname{Tr}X=0\}.
 \tag{G6}
\]
Every projection in (G5)--(G6) preserves Hermiticity.

**Proof.** Diagonalize the two references, with eigenvalues \(p_i,q_j\). A nonzero entry of \(A\otimes\sigma_2\) has the form \(A_{ik}q_j\) at \(((i,j),(k,j))\). Its metric multiplier is
\[
 c_\lambda(p_iq_j,p_kq_j)=q_j^{-1}c_\lambda(p_i,p_k).
\]
This proves (G4). If \(\operatorname{Tr}_2C=0\), then
\[
 \langle A\otimes\sigma_2,C\rangle_\lambda
 =\operatorname{Tr}(\Omega_{\sigma_1}^\lambda A)^*
        \operatorname{Tr}_2C=0.
\]
Thus the embedding onto the second-reference subspace is orthogonal to the kernel of the second partial trace; its projection is exactly \(P_2\). The first projection is identical with factors exchanged. They commute because both composites equal \(X\mapsto\sigma_1\otimes\sigma_2\operatorname{Tr}X\). This proves all claims. \(\square\)

The same argument applies to any number of factors. For every subset \(S\), the sector having a traceless factor at each index in \(S\) and a reference factor elsewhere is the range of a product of commuting orthogonal projections. All \(2^n\) sectors are mutually orthogonal for every monotone kernel. Product channels send each sector to its corresponding output sector.

**Lemma G3 (complexification).** The complex norm of a Hermiticity-preserving map between any of these invariant tangent sectors equals its norm on the real Hermitian part.

**Proof.** \(\Omega_\sigma^\lambda\) preserves Hermiticity and is self-adjoint for the Hilbert--Schmidt inner product. Therefore \(\operatorname{Tr}A\Omega_\sigma^\lambda(B)\) is real for Hermitian \(A,B\). Writing \(X=A+iB\) gives
\(q_\lambda(X)=q_\lambda(A)+q_\lambda(B)\), and the same equality holds after the map. The projections preserve Hermiticity, so both \(A,B\) remain in the sector. Taking suprema proves the statement. In particular, monotone-metric contraction extends from Hermitian tangent vectors to all complex tangent vectors. On the full space, the reference direction is orthogonal to the tangent space and is mapped isometrically to the output reference direction, so the full complex channel norm is also at most one. \(\square\)

### I.3. Interpolation with an arbitrary monotone endpoint

**Lemma G4.** Let \(T\) be a fixed linear map, and let \(W_0,W_1\) be commuting positive input metric operators and \(Z_0,Z_1\) commuting positive output metric operators. Set
\(W_\theta=W_0^{1-\theta}W_1^\theta\) and similarly \(Z_\theta\). If the squared norms of \(T\) at endpoints zero and one are at most \(u,v\), respectively, then the squared norm at \(\theta\) is at most \(u^{1-\theta}v^\theta\).

**Proof.** On the strip \(0\le\Re z\le1\) consider
\[
 F(z)=Z_0^{1/2}(Z_1Z_0^{-1})^{z/2}
       T(W_1W_0^{-1})^{-z/2}W_0^{-1/2}.
\]
At either boundary the imaginary powers are Hilbert--Schmidt unitaries on the two sides. The boundary norms are therefore bounded by \(\sqrt u\) and \(\sqrt v\). Finite dimension makes the family analytic and bounded on the strip. Apply the scalar three-lines theorem to \(\langle Y,F(z)X\rangle\), then take suprema. A zero endpoint norm means \(T=0\) and is handled directly. \(\square\)

For \(\lambda=\mathcal G_\theta\kappa\), the Schur coefficients satisfy
\[
 c_\lambda(a,b)=(ab)^{-(1-\theta)/2}c_\kappa(a,b)^\theta.
 \tag{G7}
\]
Thus the metric operators in Lemma G4 are exactly the midpoint metric and the arbitrary \(\kappa\)-metric. No tensor factorization is asserted for the latter.

**Theorem G5 (one-channel comparison).** If \(r=\eta_{1/2}(E,\sigma)\), then
\[
 r^{1+\theta}\le\eta_{\mathcal G_\theta\kappa}(E,\sigma)
 \le r^{1-\theta},\qquad 0\le\theta\le1,
 \tag{G8}
\]
with the upper endpoint at \(\theta=1\) understood as ordinary contraction and the case \(r=0\) treated separately (all coefficients then vanish).

**Proof.** The centering projection \(\Pi_\sigma(X)=X-\sigma\operatorname{Tr}X\) is orthogonal for every metric because \(\Omega_\sigma^\lambda(\sigma)=I\). For \(T=E\Pi_\sigma\), the midpoint squared norm is \(r\), and its \(\kappa\) squared norm is at most one by monotone-metric data processing and Lemma G3. Apply Lemma G4 for the upper bound.

Let \(\Gamma_\sigma(X)=\sigma^{1/2}X\sigma^{1/2}\), and let \(R=\Gamma_\sigma E^*\Gamma_{E\sigma}^{-1}\) be the ordinary Petz reverse. It is CPTP, sends \(E\sigma\) to \(\sigma\), and is the midpoint Hilbert adjoint. Thus \(RE\) has a nonzero traceless Hermitian eigenvector of eigenvalue \(r\) whenever \(r>0\). Applying that vector in the \(\mathcal G_\theta\kappa\) metric yields
\[
 r^2\le\eta_{\mathcal G_\theta\kappa}(RE,\sigma)
 \le\eta_{\mathcal G_\theta\kappa}(E,\sigma)
       \eta_{\mathcal G_\theta\kappa}(R,E\sigma)
 \le\eta_{\mathcal G_\theta\kappa}(E,\sigma)r^{1-\theta}.
\]
Divide by \(r^{1-\theta}\). If \(r=0\), the channel kills the entire trace-zero space, proving the separate assertion. \(\square\)

### I.4. The universal positive theorem

**Proposition G5a (sharpness of the comparison powers).** For each fixed \(r\in(0,1)\) and \(\theta\in[0,1]\), across all base kernels \(\kappa\in\mathcal K\) and finite-dimensional faithful channel-reference pairs having midpoint coefficient exactly \(r\),
\[
 \inf\eta_{\mathcal G_\theta\kappa}=r^{1+\theta},\qquad
 \sup\eta_{\mathcal G_\theta\kappa}=r^{1-\theta}.
 \tag{G8a}
\]
The equalities are for infimum and supremum; no finite-state attainment is asserted except where separately evident.

**Proof.** Theorem G5 gives the bounds. Choose the established maximal kernel \(\kappa_{\max}(x)=(1+x^{-1})/2\). For \(t\in\mathbb R\), let \(p=e^t/(1+e^t)\), \(q=1/(1+e^t)\), \(Z=p+r^2q\), and let amplitude damping have survival parameter \(r^2/Z\). Its output reference is \(\operatorname{diag}(p/Z,r^2q/Z)\). The midpoint coefficient is exactly \(r\), and the log odds shift is \(\Delta=-2\log r\). Its physical \(\mathcal G_\theta\kappa_{\max}\) coefficient is exactly
\[
 r\left(\frac{\cosh((t+\Delta)/2)}{\cosh(t/2)}\right)^\theta.
\]
The coherence dominates the diagonal value \(r^2\), since its value is at least \(r^{1+\theta}\). Let \(t\to-\infty\) and \(t\to+\infty\) to obtain the two endpoints. Every finite member is a faithful qubit instance. These channel families are those proved in Appendix A.3; the new assertion is their exact role for the arbitrary-kernel regularization powers. \(\square\)

The reciprocal operation commutes with regularization:
\( (\mathcal G_\theta\kappa)^\dagger=\mathcal G_\theta(\kappa^\dagger)\).
This follows directly from the scalar formulas. Consequently the previously established Petz transfer preserves this entire family.

**Theorem G6.** Fix any \(\kappa\in\mathcal K\), \(0\le\theta\lt 1\), and put \(\lambda=\mathcal G_\theta\kappa\), \(q=(1-\theta)/(1+\theta)\). For every nonempty finite family of \(n\ge1\) channels and faithful references, write \(a_i=\eta_\lambda(E_i,\sigma_i)\). Then
\[
 \max_i a_i\le
 \eta_\lambda\left(\bigotimes_iE_i,\bigotimes_i\sigma_i\right)
 \le
 \max\left\{\max_i a_i,
       \max_{|S|\ge2}\left(\prod_{i\in S}a_i\right)^q\right\}.
 \tag{G9}
\]
For \(n=1\), the maximum over subsets of cardinality at least two in (G9) is defined to be zero. In particular, for every \(\kappa\in\mathcal K\),
\[
 \boxed{\eta_{\mathcal G_\theta\kappa}
       \left(\bigotimes_iE_i,\bigotimes_i\sigma_i\right)
       =\max_i\eta_{\mathcal G_\theta\kappa}(E_i,\sigma_i),
       \qquad 0\le\theta\le\frac13.}
 \tag{G10}
\]

**Proof.** Decompose the full matrix space using Lemma G2 and remove the all-reference sector. Every singleton sector has exact coefficient \(a_i\). For a sector indexed by \(S\), \(|S|\ge2\), its midpoint squared norm is \(\prod_{i\in S}r_i\), where \(r_i\) are the midpoint coefficients: the midpoint metric factors and so does the channel. Its \(\kappa\)-endpoint norm is at most one, by data processing. To apply interpolation to a fixed operator on the entire spaces, compose the product channel with the sector projection; that projection is orthogonal for both endpoints and every intervening metric. Lemma G4 gives squared norm at most
\[
 \left(\prod_{i\in S}r_i\right)^{1-\theta}
 \le\left(\prod_{i\in S}a_i\right)^{(1-\theta)/(1+\theta)}
\]
by the lower bound in (G8). The orthogonal sector decomposition remains orthogonal at the output, proving (G9). Conversely, a Hermitian one-factor maximizer tensored with the other reference states realizes each \(a_i\).

If \(m=\max_i a_i\le1\) and \(\theta\le1/3\), then \(q\ge1/2\); every multi-factor term is at most \(m^{|S|q}\le m\). This proves (G10), including zero coefficients by continuity or the direct replacement-channel observation. \(\square\)

**Corollary G6a (positive mixtures).** Finite positive probability mixtures of kernels \(\mathcal G_{\theta_j}\kappa_j\), with arbitrary \(\kappa_j\in\mathcal K\) and \(0\le\theta_j\le\theta_0\le1/3\), also have universal fixed-reference tensorization. More generally they obey (G8)--(G9) with \(\theta_0\).

**Proof.** On each fixed sector the squared norms for the individual metrics are bounded by the common midpoint expression \((\prod r_i)^{1-\theta_0}\); integrating quadratic forms preserves this bound. The one-factor upper bound is similarly \(r^{1-\theta_0}\). Apply the Petz eigenvector argument in the mixture metric for the lower comparison. Lemma G2 remains valid for the mixture. The rest is the proof of Theorem G6. No tensor product of mixtures is substituted for a mixture of product metrics. \(\square\)

### I.5. Sharpness of the constant 1/3 over the entire kernel class

The threshold in (G10) cannot be increased uniformly over \(\kappa\). The failure is realized by two identical qubit amplitude-damping channels and a faithful diagonal reference; higher dimension, nonidentical factors and a limiting singular state are unnecessary.

For \(0\lt \nu\le1\), define the standard extreme monotone kernel and its reciprocal dual
\[
 k_\nu(x)=\frac{1+\nu}{2}\left(\frac1{x+\nu}+\frac1{1+\nu x}\right),
 \qquad k_\nu^\dagger(x)=\frac1{xk_\nu(x)}.
 \tag{G11}
\]
Both belong to \(\mathcal K\). The first follows directly from resolvent operator monotonicity; the reciprocal closure is part of the existing kernel theory and is also proved in Appendix A.2. Put
\[
 H_\nu(t)=\log h_{k_\nu^\dagger}(t)
 =\log(1+\nu^2+2\nu\cosh t)-2\log(1+\nu)
      -\log\cosh(t/2),
\]
\[
 f_\nu(t)=H_\nu'(t)
 =\frac{2\nu\sinh t}{1+\nu^2+2\nu\cosh t}
      -\frac12\tanh(t/2).
 \tag{G12}
\]

**Lemma G7.** \(|f_\nu(t)|\lt 1/2\) and \(|f_\nu'(t)|\le1\) for all finite \(t\).

**Proof.** The first inequality follows either from the general regularity lemma below or from differentiating the positive resolvent representation and its reciprocal. For the second, \(1+\nu^2+\nu e^t+\nu e^{-t}\) is the moment generating function, up to a positive constant, of a variable supported on \(\{-1,0,1\}\). Its logarithmic second derivative is the variance under exponential tilting, in \([0,1]\). Subtracting \(\tfrac14\operatorname{sech}^2(t/2)\) leaves a quantity in \([-1/4,1]\). \(\square\)

**Theorem G8 (explicit counterexamples for every \(\theta>1/3\)).** Fix \(1/3\lt \theta\le1\). Choose an integer
\[
 R>\max\left\{2,\frac{12\theta}{3\theta-1}\right\},
 \quad \nu=R^{-3},\quad t=2\log R,
 \quad m=\theta\left(\frac32-\frac6R\right)-\frac12>0,
 \quad \Delta=\frac{m}{10\theta}.
 \tag{G13}
\]
Let \(\lambda=\mathcal G_\theta k_\nu^\dagger\), set
\[
 p=\frac{R^2}{1+R^2},\quad q=\frac1{1+R^2},\quad
 \sigma=\operatorname{diag}(p,q),\quad
 \gamma=1-\frac{1+e^t}{1+e^{t+\Delta}},
\]
and let \(E_\gamma\) be amplitude damping with Kraus operators
\[
 K_0=\operatorname{diag}(1,\sqrt{1-\gamma}),\qquad
 K_1=\sqrt\gamma\,|0\rangle\langle1|.
\]
Then all references and outputs are faithful, \(0\lt \gamma\lt 1\), and
\[
 \eta_\lambda(E_\gamma^{\otimes2},\sigma^{\otimes2})
 >\eta_\lambda(E_\gamma,\sigma).
 \tag{G14}
\]
More precisely, the all-aligned two-copy coherence exceeds the exact local coefficient by a multiplicative factor at least \(\exp(m^2/(20\theta))>1\).

**Proof.** At the values in (G13), direct substitutions in (G12) give
\[
 f_\nu(t)
 =\frac{R^{-1}-R^{-5}}{1+R^{-6}+R^{-1}+R^{-5}}
     -\frac12+\frac1{R^2+1}
 \le-\frac12+\frac2R.
\]
Similarly,
\[
 f_\nu(2t)
 =\frac{R-R^{-7}}{1+R^{-6}+R+R^{-7}}
     -\frac12+\frac1{R^4+1}
 \ge\frac12-\frac2R.
\]
For the last bound note that the deficit of the first fraction from one is at most
\((1+R^{-6}+2R^{-7})/R\le2/R\) for \(R\ge2\). Thus
\(\theta[2f_\nu(2t)-f_\nu(t)]-1/2\ge m>0\).

The standard qubit block calculation gives the exact local coefficient
\[
 c=\exp(-\Delta/2)
       \exp\{\theta[H_\nu(t+\Delta)-H_\nu(t)]\}.
 \tag{G15}
\]
It dominates the diagonal coefficient \(e^{-\Delta}\), because \(|\theta f_\nu|\le1/2\). The all-aligned two-copy Hermitian coherence has quotient
\[
 c_2=\exp(-\Delta)
       \exp\{\theta[H_\nu(2t+2\Delta)-H_\nu(2t)]\}.
\]
The derivative of \(\log(c_2/c)\) with respect to its upper endpoint \(u\) is
\[
 D(u)=-\frac12+\theta[2f_\nu(2t+2u)-f_\nu(t+u)].
\]
We have \(D(0)\ge m\). Lemma G7 gives \(|D'(u)|\le5\theta\), so for \(0\le u\le\Delta=m/(10\theta)\), \(D(u)\ge m/2\). Integration yields
\(\log(c_2/c)\ge m\Delta/2=m^2/(20\theta)>0\).

The witness is physical. Let \(A=|00\rangle\langle11|+|11\rangle\langle00|\). Then
\(\rho=\sigma^{\otimes2}+(pq/2)A\) is a density matrix: only the corner \(2\times2\) block changes, and its determinant is \(3p^2q^2/4>0\). The homogeneous chi-square ratio of \(\rho-\sigma^{\otimes2}\) is exactly \(c_2\). This proves (G14) without a non-Hermitian witness or singular reference. \(\square\)

Together Theorems G6 and G8 prove that the largest parameter interval, uniform over all \(\kappa\in\mathcal K\), for universal tensorization of \(\mathcal G_\theta\kappa\) is exactly \([0,1/3]\). For a particular base kernel, a larger interval can still hold; the geometric midpoint base is a trivial example. The theorem is a sharp regularization result over the entire class, not a claim to decide every unregularized kernel individually.


**Combined sharp regularization theorem.** For every normalized symmetric operator-monotone-decreasing base kernel \(\kappa\in\mathcal K\), every parameter \(0\le\theta\le1/3\), and every finite family of finite-dimensional CPTP maps with faithful input and output reference states, the physical fixed-reference contraction coefficient for \(\mathcal G_\theta\kappa\) on the product equals the maximum of the local coefficients. Conversely, for every \(1/3\lt \theta\le1\), there is an explicitly specified base kernel in \(\mathcal K\) and a faithful qubit amplitude-damping channel-reference pair whose two identical copies have a strictly larger coefficient than the single copy. Thus \(1/3\) is the largest bridge parameter that can be guaranteed uniformly over all base kernels and all finite-dimensional CPTP products. The converse uses a finite faithful density-matrix witness and does not follow merely from separate sharpness of one-channel comparison bounds.

### I.6. A scalar reformulation of the heterogeneous qubit classification

The differential criterion (H) in [P0], reproduced in Appendix B.2, already classifies the full heterogeneous phase-covariant family. We give its equivalent scalar subadditivity form and a complete proof. This argument is independent of the general-channel sufficiency theorem and introduces no new channel-family classification.

For \(\kappa\in\mathcal K\), set
\[
 H(t)=\log(e^{t/2}\kappa(e^t)),\quad f(t)=H'(t),\quad
 A_\pm(t)=\frac12\mp f(t),\quad g(t)=\frac1{A_+(t)}.
 \tag{Q1}
\]

**Lemma Q1 (regularity).** \(H\) is smooth and even, \(f\) is odd, and \(-1/2\lt f(t)\lt 1/2\) for all finite \(t\).

**Proof.** Use the established integral representation (HKPR 2013, Theorems 2.3--2.4)
\[
 \kappa(x)=\int_{[0,1]}\frac{1+\nu}{2}
       \left(\frac1{x+\nu}+\frac1{1+\nu x}\right)d\mu(\nu).
 \tag{Q2}
\]
On every compact positive interval all derivatives may be passed through the integral. Each integrand has strictly negative derivative, while the derivative of \(x\) times that integrand is strictly positive. Integrating gives \(\kappa'(x)\lt 0\) and \(\kappa(x)+x\kappa'(x)>0\). Since
\(f(t)=1/2+e^t\kappa'(e^t)/\kappa(e^t)\), the inequalities follow. Symmetry gives evenness. \(\square\)

A phase-covariant qubit channel in its specified basis is
\[
 E(\operatorname{diag}v)=\operatorname{diag}(Mv),\quad
 M=\begin{pmatrix}u&v\\1-u&1-v\end{pmatrix},\qquad
 E(|0\rangle\langle1|)=z|0\rangle\langle1|.
\]
Complete positivity is equivalent to \(0\le u,v\le1\) and \(|z|^2\le u(1-v)\). For faithful diagonal references with log odds \(t,t'\), let
\[
 a=|z|^2\sqrt{pq/(p'q')},\qquad d=(u-v)^2pq/(p'q').
\]
The exact local coefficient is \(\max\{d,a\exp(H(t')-H(t))\}\). The full-spectrum theorem in Appendix A.4 gives the product coefficient as the maximum of the \(d_i\) and all coherence terms
\[
 \left(\prod_{i\in S}a_i\right)
 \exp\left\{H\left(\sum_{i\in S}\varepsilon_it_i'\right)
       -H\left(\sum_{i\in S}\varepsilon_it_i\right)\right\}.
 \tag{Q3}
\]
Its complete proof and all multiplicities are retained in Appendix A.4.

**Theorem Q2 (scalar reformulation of the differential criterion in [P0]).** For \(\kappa\in\mathcal K\), the following are equivalent:

1. Every finite product of arbitrary phase-covariant qubit channels, with arbitrary faithful diagonal references and faithful outputs, has exact fixed-reference \(\kappa\)-tensorization.
2. Every pair in that family has exact tensorization.
3. Every pair of amplitude-damping channels, with independently chosen damping parameters and faithful diagonal references, has exact tensorization.
4. The explicit scalar function in (Q1) is subadditive on the real line:
   \[
   g(x+y)\le g(x)+g(y)\qquad(x,y\in\mathbb R).
   \tag{Q4}
   \]

Every strict violation of (Q4) yields a finite two-qubit counterexample by the construction in the necessity proof. Thus (Q4) is also a necessary condition for tensorization for all finite-dimensional CPTP maps.


**Relation to the prior signed test.** In the notation of (Q1), the earlier condition (H) is
\[
\frac{A_s(x+y)}{A_s(x)}+\frac{A_t(x+y)}{A_t(y)}\ge1
\qquad(s,t\in\{+,-\}).
\]
For \(s=t=+\), this is exactly (Q4); the negative-sign case follows by reflection. Mixed signs satisfy the two-variable algebraic inequality proved below using only \(|f|\lt 1/2\). Thus the sign parameters in the prior criterion can be eliminated. Lemma Q1 verifies the strict finite-argument derivative hypothesis for the full class \(\mathcal K\).

**Proof of necessity.** Only \(3\Rightarrow4\) needs proof. If (Q4) fails at \(x,y\), put \(S=x+y\), so
\(A_+(S)[g(x)+g(y)]\lt 1\). For small \(s\ge0\), define \(x(s),y(s)\) by
\[
 x'(s)=g(x(s)),\quad y'(s)=g(y(s)),\quad x(0)=x,\ y(0)=y.
\]
Smoothness and positivity give finite solutions on a nonzero interval. Realize the positive log-odds shifts by amplitude damping. The local coherence costs are
\[
 \frac{x(s)-x}{2}-H(x(s))+H(x)=s,
\]
and identically for \(y\), so their exact local coefficients are both \(e^{-s}\). The aligned product coherence cost is
\[
 L(s)=\frac{x(s)-x+y(s)-y}{2}
       -H(x(s)+y(s))+H(S).
\]
Its derivative at zero is \(A_+(S)[g(x)+g(y)]\lt 1\). Hence \(L(s)\lt s\) for every sufficiently small positive \(s\), and the product coefficient is strictly larger than \(e^{-s}\). All references and output references are faithful, and a sufficiently small Hermitian corner perturbation gives a genuine state witness. No universal tensorization can therefore hold.

**Scalar inequality for sufficiency.** Suppose (Q4). For any finite \(t_i\in\mathbb R\), signs \(s_i\in\{+1,-1\}\), and \(T=\sum_i t_i\),
\[
 \sum_i\frac{A_{s_i}(T)}{A_{s_i}(t_i)}\ge1.
 \tag{Q5}
\]
If all signs agree, this is (Q4), iterated, or its reflection, since \(A_-^{-1}(t)=g(-t)\). If both signs occur, group their sums as \(X,Y\). Subadditivity first bounds the left side below by
\(A_+(X+Y)/A_+(X)+A_-(X+Y)/A_-(Y)\). Put \(u=f(X),v=f(Y),w=f(X+Y)\), and \(c=1/2\). Subtracting one and putting over the positive denominator \((c-u)(c+v)\) gives numerator
\[
 c^2+uv-w(u+v)\ge c^2+uv-c|u+v|\ge0.
\]
The last inequality is \((c-u)(c-v)\ge0\) when \(u+v\ge0\), and \((c+u)(c+v)\ge0\) otherwise. This proves (Q5).

**Finite-shift sufficiency for damping envelopes.** For arbitrary real initial and final log odds, put \(\delta_i=t_i'-t_i\). The maximal physically possible coherence prefactor at that shift is
\[
 a_i^{\max}=e^{-|\delta_i|/2}.
 \tag{Q6}
\]
Indeed, if \(p_i'\ge p_i\), then \(|z_i|^2\le u_i(1-v_i)\le1-v_i\le q_i'/q_i\); the reverse case uses \(|z_i|^2\le u_i\le p_i'/p_i\). Multiplying by \(\sqrt{p_iq_i/(p_i'q_i')}\) proves (Q6). Its bound is attained by one-way damping in the appropriate direction.

For these maximal channels define local loss
\[
 \ell_i=\frac{|\delta_i|}{2}-H(t_i')+H(t_i)\ge0.
\]
If one \(\ell_i=0\), the desired comparison is ordinary contraction. Otherwise let \(m=\min_i\ell_i>0\). Move every coordinate along its oriented interval, synchronizing its accumulated local loss to \(s\in[0,m]\). Thus, with \(s_i=\operatorname{sign}\delta_i\), its derivative is
\(dt_i/ds=s_i/A_{s_i}(t_i)\). The derivative of the joint coherence loss
\[
 L=\frac12\sum_i|t_i(s)-t_i(0)|
       -H\left(\sum_it_i(s)\right)+H\left(\sum_it_i(0)\right)
\]
is exactly the left side of (Q5), so \(L(m)\ge m\). Complete the remaining parts of the intervals one coordinate at a time. Their derivatives of \(L\) are \(A_{s_i}(\sum t_j)>0\), so the loss cannot decrease. At the final endpoints, \(L\ge\min_i\ell_i\). Equivalently, every aligned product coherence is at most the largest local coherence. Orientations in (Q3) are handled by replacing \(t_i,t_i'\) with \(\varepsilon_it_i,\varepsilon_it_i'\), using evenness of \(H\).

Finally, for an arbitrary phase-covariant channel write \(a_i=x_i a_i^{\max}\), \(0\le x_i\le1\). A coherence product acquires \(\prod_i x_i\). If \(j\) maximizes the local maximal-envelope coherence \(c_j\), then
\(\prod_i x_i\,c_j\le x_jc_j\le\max_i x_ic_i\). Thus the envelope comparison remains valid for all allowed coherences, including zero ones. The diagonal and spectator factors in the full spectrum cannot exceed \(\max_i d_i\). Equation (Q3) now proves the upper tensorization bound; local embeddings give equality. This proves \(4\Rightarrow1\), and the remaining implications are immediate. \(\square\)

### I.7. Recovery of the existing mean-alpha threshold and its reciprocal counterpart

For \(\kappa_\alpha(x)=(x^{-\alpha}+x^{\alpha-1})/2\), set \(b=1-2\alpha\in[0,1]\). Then
\(f(t)=(b/2)\tanh(bt/2)\) and
\(g(t)=2/[1-b\tanh(bt/2)]\).

**Theorem Q3 (existing heterogeneous threshold, recovered).** The equivalent conditions of Theorem Q2 hold precisely for
\[
 \alpha\in[\alpha_c,1/2],\qquad
 \alpha_c=\frac12-\frac1{2\sqrt{6\sqrt3-9}}.
 \tag{Q7}
\]
The same criterion holds for the reciprocal kernel \(2/(x^\alpha+x^{1-\alpha})\).

**Proof.** If \(b=0\), the scalar function is constant and the claim is immediate. Otherwise set \(x=\tanh(bt_1/2), y=\tanh(bt_2/2)\), \(s=x+y,p=xy\). Upon clearing positive denominators, (Q4) is equivalent to
\[
 D_b(s,p)=1+p-2bs+b^2(s^2-p-p^2)\ge0.
 \tag{Q8}
\]
For fixed \(s\in[-2,2]\), the allowed closed interval of \(p\) is \([|s|-1,s^2/4]\). The polynomial is concave in \(p\), so its minimum occurs at an endpoint. At \(p=|s|-1\), it equals \(s(1-b)^2\) for \(s\ge0\), and \((-s)(1+b)^2\) for \(s\le0\), both nonnegative. At \(p=s^2/4\), write \(x=y=z\); it factors as
\[
 (1-bz)(1+z^2)
 \left[1-b\frac{z(3-z^2)}{1+z^2}\right].
\]
The maximum of \(z(3-z^2)/(1+z^2)\) on \([-1,1]\) is \(M=\sqrt{6\sqrt3-9}\): its positive critical point satisfies \(z^2=2\sqrt3-3\), and direct differentiation establishes the maximum. Therefore (Q4) holds exactly when \(bM\le1\), which is (Q7). Strict failure already occurs at two identical log odds; the necessity construction gives a faithful finite counterexample. The reciprocal changes \(H\) to \(-H\), hence changes \(g(t)\) to \(g(-t)\), preserving subadditivity. \(\square\)

Both the number in (Q7) and its necessity and sufficiency for every heterogeneous phase-covariant qubit product were already established in [P0]. Their original complete arguments are retained in Appendices A.5 and B.2. The proof above recovers the same conclusion through the scalar subadditivity formulation and is not a new threshold result.

### I.8. Full-width uniform mixtures, including the BKM pair

For \(0\le a\lt 1/2\), let \(\mu\) be uniform on \([a,1/2]\). Its normalized logarithmic kernel is
\[
 h_a(t)=\frac{\sinh(\beta t)}{\beta t},\qquad\beta=1/2-a.
 \tag{Q9}
\]
These kernels, and their reciprocal duals, satisfy Theorem Q2 for every \(a\in[0,1/2]\), even when their mixing support extends below both \(1/3\) and \(\alpha_c\). This statement is for the full phase-covariant qubit family, not for arbitrary CPTP channels.

**Proof.** First take \(a=0\). Then
\[
 g_0(t)=\left[\frac1t-\frac1{e^t-1}\right]^{-1}
 =t+\frac{t^2}{e^t-1-t},\qquad g_0(0)=2.
 \tag{Q10}
\]
The derivative of \(f_0(t)=\tfrac12\coth(t/2)-1/t\) is positive, since \(|\sinh(t/2)|>|t/2|\) away from zero (and the limiting derivative is \(1/12\)). Hence \(g_0\) is increasing. If either of \(x,y\) is nonpositive, then \(x+y\le\max(x,y)\), so positivity and monotonicity imply subadditivity. If \(x,y>0\), write \(q(t)=t^2/(e^t-1-t)\). The positive series
\(q(t)^{-1}=\sum_{j\ge0}t^j/(j+2)!\) shows that \(q\) is decreasing on \((0,\infty)\). Thus \(q(x+y)\le q(x)+q(y)\), and (Q10) proves subadditivity.

For \(b=2\beta\in(0,1]\), \(f_a(t)=b f_0(bt)\), giving
\[
 g_a(t)=F_b(g_0(bt)),\qquad
 F_b(u)=\frac{u}{(1-b)u/2+b}.
\]
The function \(F_b\) is increasing and subadditive for positive arguments: \(F_b(u)/u\) is decreasing, so
\(F_b(u+v)=uF_b(u+v)/(u+v)+vF_b(u+v)/(u+v)\le F_b(u)+F_b(v)\). Compose this with the positive subadditive \(g_0\). The \(b=0\) limit is the geometric kernel. Reciprocal closure follows as in Theorem Q3. \(\square\)

At \(a=0\), the two scalar kernels are
\[
 \kappa(x)=\frac{x-1}{x\log x},\qquad
 \kappa^\dagger(x)=\frac{\log x}{x-1}.
\]
The second is the established Bogoliubov--Kubo--Mori kernel. Its name, scalar formula and monotone-metric interpretation are not claimed as new.



### I.9. A finite rational-square example of the sharpness mechanism

The converse can also be checked with a compact exact instance independent of the limiting estimates. Set \(\theta=1/2\), \(R=64\), \(\nu=64^{-3}\), \(t=2\log64\), and \(\Delta=2\log(51/50)\), using the kernel and damping formulas of Theorem G8. The reference probability, output probability, and survival probability are respectively
\[
p=\frac{4096}{4097},\qquad p'=\frac{2663424}{2664049},\qquad
1-\gamma=\frac{2560625}{2664049}.
\]
Writing \(c\) for the exact local coefficient and \(c_2\) for the attained aligned two-copy quotient gives
\[
c^2=\frac{54720553495828999442}{58033268843344504515},\qquad
c_2^2=\frac{418166232041482607840782378433600}{435570464043073224147089802535749},
\]
\[
c_2^2-c^2=
\frac{328273442394475077712751868140291799625567106}
{19168456556332823849669673222948831162989527605}>0.
\]
Both quotients are positive, so this rational-square inequality proves strict tensorization failure. Numerically, \(c\approx0.9710391140526228\) and \(c_2\approx0.9798176727147739\). The displayed rational equalities and explicit channel parameters provide an exact arithmetic certificate. The faithful state witness is the same corner perturbation used in Theorem G8.


## Part II. Flagged channels, complete spectra, and a rational obstruction

The construction in this part discards a finite classical flag and then applies a flag-dependent physical channel. The full generalized spectrum will distinguish its exact one-copy coefficient from an attained product quotient. It gives a strict obstruction beyond the threshold of the entire qubit family classified in Part I.

### II.1. A finite flagged family and its complete nonzero spectrum

Fix a mean-alpha kernel with 0≤α≤1/2 and write β=1/2−α and h(t)=cosh(βt). For each j in a finite set J, let w_j>0 sum to one, and let σ_j=diag(p_j,q_j)>0 have log odds t_j. Fix a faithful output τ=diag(p,q) with log odds T. Let A_j be the unidirectional amplitude-damping (or reverse-amplitude-damping) channel that maps σ_j to τ. Put

\[
a_j=e^{-|T-t_j|/2},\qquad d_j=a_j^2,
\qquad b_j=a_j\frac{h(T)}{h(t_j)}.
\]

The squared coherence coefficient of A_j is z_j², where

\[
z_j^2\sqrt{\frac{p_jq_j}{pq}}=a_j.
\]

Define a CPTP map from M_(2|J|) to M_2 by first discarding off-diagonal flag blocks, applying A_j to the j-th diagonal block, and summing the outputs:

\[
E(X)=\sum_j A_j(X_{jj}),\qquad
\sigma=\bigoplus_j w_j\sigma_j.
\]

It has faithful reference σ and E(σ)=τ. The direct-sum construction is an actual quantum channel, not an assumption that the kernel metric factors over tensor products. Define

\[
B=\sum_jw_jb_j,\qquad D=\sum_jw_jd_j,
\]

\[
R_+=h(2T)\sum_{j,k}\frac{w_jw_k a_ja_k}{h(t_j+t_k)},\qquad
R_-=\sum_{j,k}\frac{w_jw_k a_ja_k}{h(t_j-t_k)}.
\]

**Theorem F1 (exact spectrum).** The nonzero generalized eigenvalues of E on the real traceless Hermitian tangent space are D (once) and B (twice). Its local contraction coefficient is B. For E⊗E at σ⊗σ, the nonzero generalized spectrum is

\[
D\ (2),\quad D^2\ (1),\quad B\ (4),\quad BD\ (4),\quad R_+\ (2),\quad R_-\ (2),
\]

where parentheses denote multiplicity. Thus

\[
\eta_\alpha(E\otimes E,\sigma\otimes\sigma)=\max\{B,R_+,R_-\}.
\]

These multiplicities count the full output tangent rank, 15. For m=|J|, the other local (2m)²−1−3 and product (2m)^4−1−15 generalized eigenvalues are zero. All entries are positive in the stated family.

**Proof.** Write c(s,t)=(st)^−1/2 h(log(s/t)). In an eigenbasis of a faithful state, Ω multiplies E_rs by c(s_r,s_s). Since c(ws,wt)=c(s,t)/w, its inverse on a diagonal flag block is w times the inverse metric for σ_j. Every off-diagonal flag block is killed by E, and the diagonal input metric makes those blocks orthogonal to the retained blocks.

For a diagonal block perturbation decompose X_j=x_jσ_j+H_j with Tr H_j=0. The input metric makes its reference and tangent parts orthogonal, with squared norm (x_j²+q_(σ_j)(H_j))/w_j. The global trace-zero constraint is ∑x_j=0, so all reference-block perturbations cancel at the output. The diagonal tangent of A_j has one squared singular value d_j. The adjoint-map/row-norm calculation on the orthogonal direct sum therefore gives the diagonal squared singular value D=∑w_jd_j. On each of the real and imaginary coherence directions the same calculation gives B=∑w_j z_j² c(p,q)/c(p_j,q_j)=∑w_jb_j. As |(log h)'|≤1/2,

\[
\log b_j\ge-|T-t_j|=\log d_j,
\]

and hence B≥D. This proves the local coefficient.

For two copies, each pair of flag blocks has metric weight 1/(w_jw_k). In the aligned two-qubit coherence |00⟩⟨11| and its adjoint, the input squared inverse-metric row norm is ∑w_jw_k z_j²z_k²/c(p_jp_k,q_jq_k). Multiplying by the output metric c(p²,q²) gives exactly R_+. For the opposite coherence |01⟩⟨10| the same calculation uses c(p_jq_k,q_jp_k), giving R_-. Each complex coherence is two real tangent directions.

In a sector coherent on only the first output qubit, the second (diagonal) input metric factors as the classical Pearson metric because c(us,vs)=c(u,v)/s. The sum over independent flags factors. The second-factor reference direction gives B and its diagonal tangent gives BD, each twice. Interchanging the factors supplies the other B (twice) and BD (twice). On the purely diagonal sector the metric is classical Pearson, whose product nonconstant eigenvalues are D,D,D². These sectors have disjoint matrix-entry support and are orthogonal for both input and output quadratic forms. Their dimensions add to 15, and every other input direction is a null direction of the channel on the tangent quotient. This establishes the entire nonzero spectrum. Since 0&lt;D≤B≤1, the maximum simplifies as claimed. □

### II.2. A rational counterexample at α=1/12

Set

\[
\alpha=\frac1{12},\quad \beta=\frac5{12},\quad
r=\frac43,\quad x=r^{12},\quad w=\frac1{10},\quad
p=\frac{x}{1+x},\quad q=\frac1{1+x},\quad \lambda=\frac2{1+x}.
\]

There are two flags. The first has reference I₂/2, weight w, and ordinary amplitude damping with survival probability λ. The second has reference τ=diag(p,q), weight 1−w, and the identity channel. An explicit Kraus list for E:M₄→M₂ is

\[
K_0=\begin{pmatrix}1&0&0&0\\0&\sqrt\lambda&0&0\end{pmatrix},\quad
K_1=\begin{pmatrix}0&\sqrt{1-\lambda}&0&0\\0&0&0&0\end{pmatrix},\quad
K_2=\begin{pmatrix}0&0&1&0\\0&0&0&1\end{pmatrix}.
\]

Since ∑K_l†K_l=I₄, this is CPTP. Its faithful reference and faithful output are

\[
\sigma=\operatorname{diag}\left(\frac1{20},\frac1{20},\frac9{10}p,\frac9{10}q\right),
\qquad E(\sigma)=\tau.
\]

Let

\[
a=r^{-6},\quad h_1=\frac{r^5+r^{-5}}2,\quad h_2=\frac{r^{10}+r^{-10}}2.
\]

All of a,h₁,h₂ are rational. Theorem F1 gives

\[
B=\frac9{10}+\frac1{10}a h_1
 =\frac{78820347}{83886080},
\]

\[
R_+=\left(\frac9{10}\right)^2
 +\frac{18}{100}a\frac{h_2}{h_1}
 +\frac1{100}a^2h_2
 =\frac{3667295228909149109889}{3897109013489254400000}.
\]

Consequently

\[
\boxed{
\eta_{1/12}(E\otimes E,\sigma\otimes\sigma)
\ge R_+>B=\eta_{1/12}(E,\sigma),
}
\]

with the exact positive gap

\[
\boxed{
R_+-B=\frac{5525782297140149889}{3897109013489254400000}>0.
}
\]

The two remaining competitors satisfy D&lt;B and R_-&lt;B by exact rational arithmetic, so the product coefficient is exactly R_+. The gap is approximately 0.00141791832818 and the relative gap approximately 0.00150904702705; these decimals are not used to prove strictness.

This α lies strictly above the previously obtained identical-damping threshold

\[
\alpha_c=\frac12-\frac1{2\sqrt{6\sqrt3-9}}.
\]

Indeed α_c&lt;1/12 is equivalent to √3&lt;87/50, which follows after squaring from 7500&lt;7569. By Theorem Q3, every heterogeneous phase-covariant qubit product tensorizes at this value of alpha. The present example therefore strictly separates that entire channel family from general finite-dimensional CPTP tensorization. The direct rational counterexample does not depend on the proof of that classification.

### II.3. The same physical channel excludes every 0≤α≤1/12

Keep the Kraus operators and the reference σ of Section II.2 fixed, while varying α. Put T=12 log(4/3), a=(3/4)^6, w=1/10 and u=cosh((1/2−α)T). The same exact spectrum computation gives

\[
B_\alpha=1-w+wa u,\qquad
R_{+,\alpha}=(1-w)^2+2w(1-w)a\frac{2u^2-1}{u}+w^2a^2(2u^2-1).
\]

Their difference is

\[
G(u)=-w(1-w)+wa(3-4w)u-\frac{2w(1-w)a}{u}+2w^2a^2u^2-w^2a^2.
\]

For u≥1 its derivative is

\[
G'(u)=wa(3-4w)+\frac{2w(1-w)a}{u^2}+4w^2a^2u>0,
\]

because 0&lt;w=1/10&lt;3/4. As α decreases from 1/12 to zero, u increases. Section II.2 proves G(u)>0 at α=1/12 by exact rational arithmetic. Therefore this single fixed CPTP channel and fixed faithful reference violate tensorization for **every α in [0,1/12]**, including both endpoints. A faithful state witness for each α is obtained by replacing Ω in Section II.4 with the corresponding mean-alpha metric; the same positivity argument applies since h≥1. No nonconstructive limiting or dimension-growth argument is used.

### II.4. A faithful density-matrix witness

The tangent witness can be made into a state explicitly, without a continuity argument. Write Σ=σ⊗σ, let Y=|00⟩⟨11|+|11⟩⟨00| on the two-qubit output, and put

\[
H=(\Omega_\Sigma^{\kappa_{1/12}})^{-1}(E\otimes E)^*(Y),\qquad
\rho=\Sigma+\frac12H.
\]

The matrix H is Hermitian and traceless. It has only four disjoint off-diagonal pairs, one for each flag pair (j,k). The pair linking (j,0;k,0) to (j,1;k,1) has entry

\[
H_{jk}=\frac{z_jz_k w_jw_k\sqrt{p_jq_jp_kq_k}}{h(t_j+t_k)}.
\]

The geometric mean of the two corresponding diagonal entries of Σ is w_jw_k√(p_jq_jp_kq_k). Since 0&lt;z_j≤1 and h≥1, the off-diagonal entry of H/2 is at most one half that geometric mean. Every nontrivial 2×2 block of ρ therefore has determinant at least three quarters of the product of its positive diagonal entries. All remaining entries are positive diagonal entries. Thus ρ is faithful, Trρ=1 and ρ≠Σ.

Put S=∑_(j,k) w_jw_k z_j²z_k²/c(p_jp_k,q_jq_k)>0. Direct evaluation gives q_Σ(H)=2S and (E⊗E)(H)=S Y, whence

\[
\frac{D_{\kappa_{1/12}}((E\otimes E)\rho\Vert\tau\otimes\tau)}
 {D_{\kappa_{1/12}}(\rho\Vert\Sigma)}
 =c(p^2,q^2)S=R_+.
\]

The tensorization failure is therefore a ratio for an actual faithful input density matrix, not just a non-Hermitian or unconstrained spectral vector.

### II.5. A general sparse-flag necessary inequality

For a general admissible kernel set h(t)=e^(t/2)κ(e^t). Consider the same two-flag channel with low/reference t and output/reference T, and let a=e^(-|T−t|/2). Define

\[
e=a\frac{h(T)}{h(t)},\qquad
c=a\frac{h(2T)}{h(t+T)},\qquad
r_2=a^2\frac{h(2T)}{h(2t)}.
\]

Lemma Q1 gives \(|H'|\lt 1/2\) for \(H=\log h\), hence
\[
\log e=-\frac{|T-t|}{2}+H(T)-H(t)\ge-|T-t|=\log a^2.
\]
Thus \(e\ge a^2\) for every admissible kernel, and the amplitude branch's local maximum is its coherence. With low-flag probability w, the above direct-sum computation gives local B=1−w+we and aligned product R=(1−w)²+2w(1−w)c+w²r₂. Hence

\[
R-B=w(2c-1-e)+w^2(1-2c+r_2).
\]

If 2c>1+e, any sufficiently small positive rational w gives a genuine finite-dimensional counterexample. This is a non-tautological necessary scalar test for universal tensorization, using a 4→2 physical channel. The row-norm computation uses only the homogeneous scalar metric and therefore remains valid for every \(\kappa\in\mathcal K\). For a strict violation, the corresponding Hermitian tangent produces a faithful state \(\Sigma+\varepsilon H\) for sufficiently small positive \(\varepsilon\). The uniform choice \(\varepsilon=1/2\) in Section II.4 uses \(h\ge1\), which is available for mean-alpha kernels and is not assumed for a general admissible kernel.

For the exact example above, 2c−1−e=264049588249/9291431936000>0. No general sufficiency of this sparse-flag test is asserted.


### II.6. Exact verification and relation to the stronger interval

The explicit rational formulas above give the exact coefficient ordering and gap at \(\alpha=1/12\). A separate numerical generalized-eigenvalue calculation constructs the rectangular Kraus maps and all 15 local and 255 product input tangent directions; it checks the spectrum and the faithful state quotient directly. These numerical computations corroborate the exact formulas and are not premises of the proof. The interval \([0,1/12]\) is retained as a larger-gap example; Part III strengthens the exclusion to \([0,1/11]\).


## Part III. One fixed channel excludes every mean-alpha parameter in [0,1/11]

The following construction strengthens the interval from Part II while retaining the earlier example with its larger strict gap. The channel, its faithful reference, and its faithful output are fixed independently of alpha.

**Theorem F2 (one fixed finite channel excludes an interval).** There exist a fixed CPTP map \(E:M_4\to M_2\), a fixed faithful reference \(\sigma\), and a fixed faithful output \(\tau=E(\sigma)\), all given explicitly below, such that
\[
\eta_{\kappa_\alpha}(E\otimes E,\sigma\otimes\sigma)
>\eta_{\kappa_\alpha}(E,\sigma)
\qquad\text{for every }0\le\alpha\le1/11.
\]
For each parameter the strict product quotient is attained by an explicit faithful density matrix. Only the witness and the metric vary with alpha; the physical channel and references remain fixed.

**Proof.** The following parameter construction, exact endpoint inequality, and monotonicity argument establish the assertion.

### III.1. Explicit finite parameters

Let

\[
r=\frac{101}{100},\qquad R=\frac87,\qquad w=\frac1{10000},
\qquad t=22\log r,\quad T=22\log R.
\]

Define p₀=r²²/(1+r²²), q₀=1/(1+r²²), p₁=R²²/(1+R²²), q₁=1/(1+R²²), and λ=q₁/q₀. All four reference probabilities and λ are rational, strictly between zero and one. The channel E:M₄→M₂ has Kraus operators

\[
K_0=\begin{pmatrix}1&0&0&0\\0&\sqrt\lambda&0&0\end{pmatrix},\quad
K_1=\begin{pmatrix}0&\sqrt{1-\lambda}&0&0\\0&0&0&0\end{pmatrix},\quad
K_2=\begin{pmatrix}0&0&1&0\\0&0&0&1\end{pmatrix}.
\]

Its reference σ=diag(wp₀,wq₀,(1−w)p₁,(1−w)q₁) is faithful and E(σ)=τ=diag(p₁,q₁). The equality ∑K_l†K_l=I₄ proves complete positivity and trace preservation. The physical channel and both references in this section are fixed independently of α.

For β=1/2−α and a=(r/R)¹¹, define

\[
e_\beta=a\frac{\cosh(\beta T)}{\cosh(\beta t)},\quad
c_\beta=a\frac{\cosh(2\beta T)}{\cosh(\beta(T+t))},\quad
v_\beta=a^2\frac{\cosh(2\beta T)}{\cosh(2\beta t)}.
\]

Theorem F1 gives local coefficient

\[
B_\beta=1-w+we_\beta,
\]

and an attained product generalized eigenvalue

\[
P_\beta=(1-w)^2+2w(1-w)c_\beta+w^2v_\beta.
\]

Consequently the difference is

\[
G_\beta=P_\beta-B_\beta
=w(2c_\beta-1-e_\beta)-w^2(2c_\beta-1-v_\beta).
\tag{F11.1}
\]

### III.2. Exact endpoint verification

At α=1/11, β₀=9/22. For any positive rational z write H(z)=(z⁹+z⁻⁹)/2. Then

\[
e_{\beta_0}=a\frac{H(R)}{H(r)},\quad
c_{\beta_0}=a\frac{H(R^2)}{H(Rr)},\quad
v_{\beta_0}=a^2\frac{H(R^2)}{H(r^2)}
\]

are exact rational numbers. Direct integer arithmetic establishes

\[
2c_{\beta_0}-1-e_{\beta_0}>\frac3{10000},
\qquad 0\lt 2c_{\beta_0}-1-v_{\beta_0}\lt \frac{11}{100}.
\tag{F11.2}
\]

All expressions in (F11.2) are rational. Multiplying by their positive denominators reduces both inequalities to comparisons between integers. Substitution in (F11.1) proves the useful explicit lower bound

\[
\boxed{G_{\beta_0}>\frac{289}{10^{10}}>0.}
\tag{F11.3}
\]

The actual rational gap is approximately 2.9594430139746035×10⁻⁸. The local coefficient is approximately 0.9999463837628731 and P is approximately 0.9999464133573034. Those decimals are not used for the positive decision.

### III.3. Uniform monotonicity to α=0

The following auxiliary inequalities are rational and exact:

\[
R>r^{11},\qquad R^{36}>9,\qquad 0\lt w\lt \frac1{56}.
\tag{F11.4}
\]

The first gives T>11t>0. For β≥β₀, the second gives

\[
e^{4\beta T}\ge R^{36}>9,
\qquad \tanh(2\beta T)>\frac45.
\]

Because 0&lt;t&lt;T,

\[
\cosh(2\beta T)\cosh(\beta t)
-\cosh(\beta(T+t))\cosh(\beta T)
=\sinh(\beta T)\sinh(\beta(T-t))>0.
\]

Thus c_β≥e_β>0. Logarithmic differentiation also gives

\[
\frac{e_\beta'}{e_\beta}
=T\tanh(\beta T)-t\tanh(\beta t)\le T,
\]

\[
\frac{c_\beta'}{c_\beta}
=2T\tanh(2\beta T)-(T+t)\tanh(\beta(T+t))
>\frac35T-t>0.
\]

Finally v_β′>0, since x↦x tanh(βx) is strictly increasing on x>0. Differentiate (F11.1) in its expanded form:

\[
G_\beta'=w\{2(1-w)c_\beta'-e_\beta'\}+w^2v_\beta'.
\]

Using c_β≥e_β and T>11t,

\[
2(1-w)c_\beta'-e_\beta'
>e_\beta\left[2(1-w)\left(\frac35T-t\right)-T\right]
>e_\beta T\frac{1-56w}{55}>0.
\]

Hence G_β is strictly increasing for β∈[9/22,1/2]. Combining this with the exact endpoint gap proves

\[
\boxed{
\eta_{\kappa_\alpha}(E\otimes E,\sigma\otimes\sigma)
>\eta_{\kappa_\alpha}(E,\sigma)
\quad\text{for every }0\le\alpha\le\frac1{11}.
}
\]

A faithful density-matrix witness for each α is Σ+½(Ω_Σ^(κ_α))⁻¹(E⊗E)*Y, with Σ=σ⊗σ and Y=|00⟩⟨11|+h.c. The block determinant argument in Section II.4 applies unchanged because the mean-alpha h is at least one. This is an actual finite-dimensional state counterexample at each α.

### III.4. Scope

The same fixed channel, fixed reference and two copies suffice over the entire interval. Their α-dependent tangent witness is fully explicit. The mathematical classification of all admissible kernels remains unresolved, as does the universal mean-alpha region (1/11,1/3). No claim of sharpness at 1/11 is made. The numerical searches that suggested the parameters do not certify any larger region or nonexistence of counterexamples elsewhere.



## Part IV. Central-reference factorizations and neutral tensor factors

A channel-reference pair is called *neutral for tensorization* here if, when paired with any other finite-dimensional channel and faithful reference, its product coefficient equals the larger local coefficient. The following sufficient structural condition works for every kernel in \(\mathcal K\). It supplies an exact deletion rule in arbitrary products; it is not claimed to characterize every neutral pair.

### IV.1. Statement

Let κ be any normalized symmetric operator-monotone-decreasing kernel as defined in Section 1, and let q_{κ,σ}(X)=Tr X* Ω_σ^κ(X). All input and final output
references below are faithful, and η_κ is the physical coefficient on traceless
Hermitian matrices.

**Theorem N1 (a central intermediate reference removes a tensor factor).**
Suppose a channel E:M_d→M_e and its reference σ admit a factorization

\[
E=P\circ M,
\]

through the finite-dimensional block algebra

\[
\mathcal A=\bigoplus_{j=1}^r M_{d_j},
\]

where M:M_d→A and P:A→M_e are completely positive trace-preserving maps,
and

\[
M(\sigma)=\omega=\bigoplus_j\lambda_j I_{d_j},\qquad\lambda_j>0,\qquad\sum_j\lambda_jd_j=1.
\]

Then for every finite-dimensional channel F, faithful reference ρ and faithful
F(ρ),

\[
\eta_\kappa(E\otimes F,\sigma\otimes\rho)=\max\{\eta_\kappa(E,\sigma),\eta_\kappa(F,\rho)\}.\tag{N1}
\]

No comparison between κ and the midpoint kernel is assumed. The partner F is
arbitrary. Its dimension, reference and kernel-dependent local spectrum are
unrestricted.

In particular (N1) holds if E is any finite measure-and-prepare channel

\[
E(X)=\sum_j\operatorname{Tr}(M_jX)\rho_j,\qquad M_j\ge0,\qquad\sum_jM_j=I.\tag{N2}
\]

and hence for every entanglement-breaking channel. It also holds if either σ
or E(σ) is maximally mixed. More generally, it holds if the range of E commutes
with E(σ), because the commutant of E(σ) is a block algebra in which E(σ) is
central.

The factorization in Theorem N1 is a sufficient condition. No converse or
classification of all channels satisfying (N1) is claimed.

### IV.2. Metric facts, with proofs

Write c_κ(a,b)=b^{-1}κ(a/b). It is positive, symmetric, and homogeneous of
degree −1. In an eigenbasis of σ with eigenvalues s_i,

\[
q_{\kappa,\sigma}(X)=\sum_{i,j}c_\kappa(s_i,s_j)|X_{ij}|^2.\tag{N3}
\]

#### IV.2.1. Complexification

For Hermitian A,B, Tr A Ω_σ^κ(B) is real because Ω_σ^κ is self-adjoint and
preserves Hermiticity. Consequently

\[
q_{\kappa,\sigma}(A+iB)=q_{\kappa,\sigma}(A)+q_{\kappa,\sigma}(B).
\]

If X is complex and traceless, both its Hermitian real and imaginary parts
are traceless. Therefore a Hermiticity-preserving map F has the same squared
induced norm on the complex trace-zero space as on its Hermitian part:

\[
q_{\kappa,F\rho}(FX)\le\eta_\kappa(F,\rho)q_{\kappa,\rho}(X),\qquad\operatorname{Tr}X=0.\tag{N4}
\]

Ordinary monotone-metric data processing likewise extends from Hermitian
matrices to all complex matrices. For Hermitian matrices that are not
traceless, decompose X=ρ Tr X+X_0; the two terms are orthogonal because
Ω_ρ^κ(ρ)=I, and F preserves the reference direction and trace. Thus full-space
metric data processing follows from its physical tangent form.

#### IV.2.2. The exact reference/local/correlation decomposition

For product reference σ⊗ρ, homogeneity in (N3) gives

\[
\Omega_{\sigma\otimes\rho}^\kappa(A\otimes\rho)=\Omega_\sigma^\kappa(A)\otimes I,\qquad\Omega_{\sigma\otimes\rho}^\kappa(\sigma\otimes B)=I\otimes\Omega_\rho^\kappa(B).\tag{N5}
\]

For any Hermitian traceless H, put

\[
H_1=\operatorname{Tr}_2H,\qquad H_2=\operatorname{Tr}_1H,\qquad C=H-H_1\otimes\rho-\sigma\otimes H_2.
\]

Then Tr_1 C=Tr_2 C=0. The three terms

\[
H_1\otimes\rho,\qquad \sigma\otimes H_2,\qquad C.
\]

are mutually q_{κ,σ⊗ρ}-orthogonal, by (N5) and the two zero partial traces.
They remain orthogonal after E⊗F: trace preservation preserves the two zero
partial traces, and (N5) applies at Eσ⊗Fρ. Their single-factor norms agree
exactly with the corresponding local norms. In particular the product
coefficient is the maximum of the two exact singleton coefficients and the
coefficient on the correlation sector {C:Tr_1 C=Tr_2 C=0}.

The reference embedding and local/correlation decomposition are established
prior structure [S1, Lemma 7(i), Eq. (18), and Lemma 15, Eqs. (41)--(42)].
They are proved here to expose every step of this application.

#### IV.2.3. The central-reference conditional norm identity

View A as the block-diagonal algebra acting on ⊕_j C^{d_j}. If
ω=⊕_j λ_j I_{d_j}, write any Y∈A⊗M_m as

\[
Y=\bigoplus_j\sum_{a,b=1}^{d_j}E_{ab}^{(j)}\otimes Y_{j,ab}.
\]

Equation (N3) gives the exact identity

\[
q_{\kappa,\omega\otimes\rho}(Y)=\sum_j\lambda_j^{-1}\sum_{a,b=1}^{d_j}q_{\kappa,\rho}(Y_{j,ab}).\tag{N6}
\]

Indeed, in each allowed first-factor block both first-factor reference
eigenvalues are λ_j, so the relevant multiplier is
c_κ(λ_j p,λ_j q)=λ_j^{-1}c_κ(p,q).

If Tr_2 Y=0, then every coefficient Y_{j,ab} is traceless. Applying (N4)
entry by entry in (N6) therefore gives

\[
q_{\kappa,\omega\otimes F\rho}((\operatorname{id}_{\mathcal A}\otimes F)Y)\le\eta_\kappa(F,\rho)q_{\kappa,\omega\otimes\rho}(Y).\tag{N7}
\]

There is no requirement that the individual Y_{j,ab} be Hermitian. This is
why the complexification step was included. For a classical A all d_j=1,
the blocks of a Hermitian Y are individually Hermitian and (N7) follows
directly from the physical local coefficient without complexification.

### IV.3. Proof of Theorem N1

Take C in the Hermitian correlation sector. Set

\[
Y=(M\otimes\operatorname{id})(C).
\]

Since M is trace preserving,

\[
\operatorname{Tr}_2Y=M(\operatorname{Tr}_2C)=0,\qquad\operatorname{Tr}_{\mathcal A}Y=\operatorname{Tr}_1C=0.
\]

Its reference is ω⊗ρ. Apply M first, F second, and P last. Data processing
for M⊗id and P⊗id, together with the improved middle estimate (N7), yields

\[
\begin{aligned}
q_{\kappa,E\sigma\otimes F\rho}((E\otimes F)C)
&\le q_{\kappa,\omega\otimes F\rho}((\operatorname{id}_{\mathcal A}\otimes F)Y)\\
&\le\eta_\kappa(F,\rho)q_{\kappa,\omega\otimes\rho}(Y)\\
&\le\eta_\kappa(F,\rho)q_{\kappa,\sigma\otimes\rho}(C).
\end{aligned}\tag{N8}
\]

Hence the correlation-sector coefficient is at most η_κ(F,ρ). Section IV.2.2
then bounds the full coefficient above by the right side of (N1). Each local
maximizer tensored with the other reference gives the reverse bound. If a
local tangent space has dimension zero or its coefficient is zero, the same
inequalities apply directly; no division by a coefficient occurs. This
proves (N1).

Although M and P were written as maps on a direct-sum algebra, all maps in
this proof can be realized as ordinary finite matrix CPTP maps. Embed A as
a block-diagonal algebra and extend P by composing with the completely
positive, trace-preserving block-pinning map. M already has block-diagonal
range. The central reference is positive definite on the retained blocks.
Thus every invocation of data processing concerns an actual finite channel.

### IV.4. Consequences

#### IV.4.1. Every measure-and-prepare channel, at every faithful reference

For (N2), use M(X)=⊕_j Tr(M_j X) and P(diag x)=Σ_j x_j ρ_j. The intermediate
algebra is classical, so its reference is automatically central. If M_j=0,
delete that outcome. For every remaining M_j and faithful σ,

\[
p_j=\operatorname{Tr}(M_j\sigma)>0.
\]

Thus the retained intermediate reference is faithful. The prepared states
ρ_j need not be faithful individually. Only the final reference
Eσ=Σ_j p_jρ_j must be faithful, as assumed throughout this paper.

The standard finite-dimensional entanglement-breaking/measure-and-prepare
equivalence [S15, Theorems 2 and 4] is the only external structural theorem needed to replace the
explicit formula (N2) by the name “entanglement-breaking.” The proof of (N1)
itself requires only the formula (N2).

#### IV.4.2. Input or output with a tracial reference

If σ=I_d/d, choose M=id and P=E. If Eσ=I_e/e, choose M=E and P=id. In both
cases the intermediate algebra is a full matrix algebra and its reference
is central. More generally if every E(X) commutes with Eσ, choose M=E with
codomain the commutant of Eσ and P the inclusion.

These cases can include channels that are not entanglement breaking. The
result is not merely a restatement of the classical-output case.

#### IV.4.3. Exact deletion from an arbitrary product

Let E_1,…,E_n have faithful product reference. Suppose each index in a set B
has a central-reference factorization as in Theorem N1; let R be its
complement. Iteratively regard the remaining tensor product as the arbitrary
partner F in (N1). If R is nonempty, then

\[
\eta_\kappa\left(\bigotimes_{i=1}^nE_i,\bigotimes_{i=1}^n\sigma_i\right)
=\max\left\{\max_{i\in B}\eta_\kappa(E_i,\sigma_i),
\eta_\kappa\left(\bigotimes_{i\in R}E_i,\bigotimes_{i\in R}\sigma_i\right)\right\}.\tag{N9}
\]

Here the inner maximum over an empty B is defined to be zero.

If all factors belong to B, their coefficient is exactly the maximum of
their local coefficients. In particular all but at most one factor being
entanglement breaking suffices for unrestricted κ tensorization.

Therefore every strict product violation must retain at least two factors
without this central-reference factorization. In particular at least two
factors must be non-entanglement-breaking, and neither their input nor their
output references can be maximally mixed. This is a necessary structural
condition on witnesses; it is not a kernel classification.



### IV.5. Scope and relationship to the earlier QC theorem

Cao--Lu [S1, Theorem 1(ii)] prove tensorization for QC factors under the additional kernel comparison \(\kappa(x)\ge x^{-1/2}\). Their reference embedding and orthogonal-sector arguments, identified above, are prior ingredients. Theorem N1 allows every admissible kernel, permits a measure-and-prepare factor rather than only a classical-output factor, and permits its partner to be arbitrary. The standard equivalence of finite-dimensional entanglement breaking and finite measure-and-prepare representation is used solely as prior structure [S15]. The explicit proof of (N1) applies directly to (N2) without depending on the terminology.

George--Tomamichel [S4, Corollary 63] give the arbitrary-channel result for the geometric midpoint; their introductory discussion of earlier entanglement-breaking work is not used as an exact all-kernel theorem statement. Hiai--Ruskai [S7, Section 5.2] concern reference-optimized QC/CQ contraction comparisons. These results have different hypotheses from (N1). No priority conclusion is inferred from the absence of another result in a bounded literature search.

Theorem N1 neither classifies all neutral channels nor decides all unregularized kernels. It implies that a strict tensorization violation must survive after all neutral factors are removed, leaving at least two non-entanglement-breaking factors with nontracial input and output references. The unrestricted mean-alpha interval remains the one stated in Section 2.


## Part V. A bounded-dimension witness principle for erased flags

This part treats channels that discard a finite classical flag and apply a phase-covariant qubit channel to each branch. All branches of one tensor factor share one faithful output reference; different factors may have different output references. The main theorem is uniform in the number of flags, the number of tensor factors, and their references. If tensorization fails anywhere in this family, it fails for two channels, each with input Hilbert-space dimension at most four and qubit output, using at most two flags and maximal one-way amplitude damping on every flag. This is a complete obstruction principle for the specified family. It does not assert that all unrestricted CPTP failures occur in that family.

### V.1. Exact channel family and scalar notation

Let \(\kappa\in\mathcal K\) be a normalized symmetric operator-monotone-decreasing kernel, and write

\[
h(t)=e^{t/2}\kappa(e^t),\qquad
c_\kappa(s,r)=(sr)^{-1/2}h(\log(s/r)).
\tag{W1}
\]

The physical coefficient is the squared induced norm on the real traceless Hermitian tangent space for the metric \(\Omega_\sigma^\kappa\). All matrix algebras and flag sets below are finite, and all input/output reference states are faithful.

For a real log odds \(t\), define

\[
p_t=\frac{e^t}{1+e^t},\qquad q_t=\frac1{1+e^t},\qquad
\sigma_t=\operatorname{diag}(p_t,q_t).
\]

An individual phase-covariant branch from \(\sigma_t\) to \(\sigma_T\) has the form

\[
A(\operatorname{diag}x)=\operatorname{diag}(Mx),\quad
M=\begin{pmatrix}u&v\\1-u&1-v\end{pmatrix},\qquad
A(|0\rangle\langle1|)=z|0\rangle\langle1|,
\tag{W2}
\]

where \(0\le u,v\le1\), \(|z|^2\le u(1-v)\), and
\(up_t+vq_t=p_T\). These conditions give a CPTP map with the required reference output. Different flags may use different \(u,v,z,t\).

For each tensor factor \(i\), choose a finite flag set \(J_i\), positive probabilities \(w_{ij}\), branch references \(\sigma_{t_{ij}}\), and branches \(A_{ij}\) all having the **same output reference within that factor**, \(\sigma_{T_i}\). Define

\[
E_i(X)=\sum_{j\in J_i}A_{ij}(X_{jj}),\qquad
\sigma_i=\bigoplus_{j\in J_i}w_{ij}\sigma_{t_{ij}}.
\tag{W3}
\]

Off-diagonal flag blocks are discarded. The numbers \(T_i\) are arbitrary and need not agree across tensor factors. Thus \(E_i:M_{2|J_i|}\to M_2\) is CPTP and \(E_i(\sigma_i)=\sigma_{T_i}\). This is the channel family considered throughout the theorem. The common-output condition concerns branches of one factor; it does not impose identical channels, identical inputs, or identical outputs across factors.

Set, for each branch,

\[
a_{ij}=|z_{ij}|^2\sqrt{\frac{p_{t_{ij}}q_{t_{ij}}}{p_{T_i}q_{T_i}}},
\quad
d_{ij}=(u_{ij}-v_{ij})^2
\frac{p_{t_{ij}}q_{t_{ij}}}{p_{T_i}q_{T_i}},
\quad
b_{ij}=a_{ij}\frac{h(T_i)}{h(t_{ij})},
\]

\[
B_i=\sum_jw_{ij}b_{ij},\qquad D_i=\sum_jw_{ij}d_{ij}.
\tag{W4}
\]

For a nonempty subset \(S\) of factors and signs \(\varepsilon_i\in\{-1,1\}\), define

\[
R_{S,\varepsilon}=
h\!\left(\sum_{i\in S}\varepsilon_iT_i\right)
\sum_{(j_i)_{i\in S}}
\frac{\displaystyle\prod_{i\in S}w_{ij_i}a_{ij_i}}
{h\!\left(\sum_{i\in S}\varepsilon_it_{ij_i}\right)}.
\tag{W5}
\]

Replacing all signs simultaneously by their negatives leaves this number unchanged.

#### Lemma W1: scalar bounds

The normalized logarithmic kernel is positive, continuous and even, with \(h(0)=1\), and

\[
e^{-|x-y|/2}\le\frac{h(x)}{h(y)}\le e^{|x-y|/2}.
\tag{W6}
\]

Every branch in (W2) satisfies

\[
0\le a\le A_T(t):=e^{-|T-t|/2},\qquad
0\le b\le1,\qquad0\le d\le1.
\tag{W7}
\]

**Proof.** Symmetry gives evenness of \(h\). The function \(\kappa(x)\) decreases, while \(x\kappa(x)=\kappa(x^{-1})\) increases. The two scalar monotonicities give (W6) directly; no derivative estimate is needed.

If \(p_T\ge p_t\), then \(q_T=(1-u)p_t+(1-v)q_t\ge(1-v)q_t\). Complete positivity therefore gives \(|z|^2\le1-v\le q_T/q_t\), which implies \(a\le e^{-(T-t)/2}\). If \(p_T\le p_t\), use \(p_T\ge up_t\) and \(|z|^2\le u\) instead. The bound on \(b\) now follows from (W6). Finally, \(d\) is the square of the correlation coefficient of the input and output binary random variables for the stochastic matrix \(M\), so it is at most one. \(\square\)

**Caution.** A general phase-covariant branch need not satisfy \(d\le b\). A dephasing branch with nontrivial population transmission is a simple counterexample. No such dominance is assumed for the general family (W3).

### V.2. Spectrum for arbitrary flag counts and tensor factors

#### Theorem W2: complete tangent spectrum

For one factor, the output-rank list of squared singular values on the Hermitian tangent space is

\[
D_i\quad\text{once},\qquad B_i\quad\text{twice}.
\]

For \(n\) factors, the output-rank list consists of:

1. \(\prod_{i\in Q}D_i\), once for every nonempty \(Q\subseteq\{1,\ldots,n\}\);
2. \(R_{S,\varepsilon}\prod_{i\in Q}D_i\), twice for each nonempty \(S\), each sign vector modulo simultaneous reversal, and each \(Q\subseteq S^c\).

Entries in this list may themselves be zero. It contains exactly \(4^n-1\) entries counting multiplicities. If \(N=\prod_i2|J_i|\), there are additionally \(N^2-4^n\) zero singular values. In particular,

\[
\eta_\kappa\!\left(\bigotimes_iE_i,\bigotimes_i\sigma_i\right)
=\max\left\{\max_iD_i,\ \max_{\varnothing\ne S,\varepsilon}R_{S,\varepsilon}\right\},
\qquad
\eta_\kappa(E_i,\sigma_i)=\max\{B_i,D_i\}.
\tag{W8}
\]

**Proof.** On a diagonal flag block, homogeneity gives
\(c_\kappa(ws,wr)=w^{-1}c_\kappa(s,r)\). Off-diagonal flag blocks are killed and are metric-orthogonal to the retained blocks. Decompose a diagonal input block as \(x_j\sigma_{t_j}+H_j\), with \(\operatorname{Tr}H_j=0\). Its metric norm squared is \((|x_j|^2+q_{\kappa,\sigma_{t_j}}(H_j))/w_j\). On the global tangent space \(\sum_jx_j=0\), so the reference-block contribution cancels at the output, since every branch maps its reference to the same output reference. The remaining row norm gives \(D_i\) on the population direction and \(B_i\) on each of the two real coherence directions.

For a nonempty coherent set \(S\), fix an orientation \(\varepsilon\). In the flag tuple \((j_i)\), the two input eigenvalues linked by this coherence have product \(\prod_{i\in S}p_{t_{ij_i}}q_{t_{ij_i}}\) and log ratio \(\sum_{i\in S}\varepsilon_it_{ij_i}\). The corresponding output pair has the analogous product and log ratio with \(T_i\). The squared inverse-metric row norm, multiplied by the output metric weight, is therefore

\[
c_\kappa(P_{\rm out},Q_{\rm out})
\sum_{(j_i)}
\frac{\prod_{i\in S}w_{ij_i}|z_{ij_i}|^2}
{c_\kappa(P_{(j_i)},Q_{(j_i)})}
=R_{S,\varepsilon}.
\]

Every spectator index is diagonal. The identity
\(c_\kappa(Ps,Qs)=c_\kappa(P,Q)/s\) factors its metric as a classical Pearson metric. The full classical map for a spectator factor has the reference singular value one and the tangent singular value squared \(D_i\). Thus all spectator eigenvalues are \(\prod_{i\in Q}D_i\), and multiplying gives the second list. The conjugate coherence pair supplies two real Hermitian directions with the same value; complex branch phases cancel in the row norm.

The purely diagonal sector is classical and gives the first list, with the all-reference eigenvalue removed. Different coherence patterns have disjoint entry support; the remaining spectator eigenvectors are Pearson-orthogonal. These observations prove orthogonality and exhaust the output tangent space. Its dimension count is

\[
(2^n-1)+\sum_{s=1}^n\binom ns\,2^{s-1}\,2\,2^{n-s}=4^n-1.
\]

All remaining input directions are null. Finally \(D_i\le1\), so spectator factors cannot increase a coherence value, and a product of population values is no larger than the largest factor. The singleton coherence values are exactly \(B_i\). This proves (W8). \(\square\)

### V.3. A controlled family that preserves every coherence and lowers local contraction

Let \(A^{\max}_{t\to T}\) be maximal one-way damping from \(\sigma_t\) to \(\sigma_T\). For \(T\ge t\), its Kraus operators are

\[
L_0=\operatorname{diag}(1,\sqrt{q_T/q_t}),\qquad
L_1=\sqrt{1-q_T/q_t}\,|0\rangle\langle1|.
\]

For \(T\le t\), use

\[
L_0=\operatorname{diag}(\sqrt{p_T/p_t},1),\qquad
L_1=\sqrt{1-p_T/p_t}\,|1\rangle\langle0|.
\]

At equality both prescriptions give the identity. This channel has coherence prefactor \(A_T(t)\) and population coefficient \(A_T(t)^2\).

For any \(0\le a\le A_T(t)\), put

\[
\nu=\sqrt{a/A_T(t)},\qquad
C_{t,T,a}=\nu A^{\max}_{t\to T}+(1-\nu)\mathcal R_T,
\qquad \mathcal R_T(X)=\operatorname{Tr}(X)\sigma_T.
\tag{W9}
\]

This is a convex mixture of genuine CPTP maps, with the required reference output. On a tangent vector, replacement contributes zero. Its coherence prefactor is exactly \(a\), while

\[
d(C_{t,T,a})=\nu^2 A_T(t)^2=aA_T(t)
\le a\frac{h(T)}{h(t)}=b(C_{t,T,a}).
\tag{W10}
\]

The inequality is (W6). Thus any flagged channel built from (W9) has local coefficient exactly \(B\).

Replacing every general branch in (W3) by (W9) with the same \(t,T,a\) leaves every \(B_i\) and every coherence number (W5) unchanged. It may change population coefficients, but the new local coefficient is \(B_i\le\max(B_i,D_i)\). Therefore a tensorization failure caused by a coherence value remains a strict failure after this replacement. Theorem W2 guarantees that every failure has such a coherent subset of at least two factors.

This is the justified passage from arbitrary phase-covariant branches to the controlled family. It does not assert \(d\le b\) for the original branches.

### V.4. Representing any group coherence by a single qubit channel

#### Lemma W3: a virtual qubit realization

For any nonempty group \(S\) of controlled flagged factors and orientation \(\varepsilon\), there is another controlled flagged channel \(V:M_{2m}\to M_2\) with

\[
\eta_\kappa(V,\sigma_V)=R_{S,\varepsilon}.
\tag{W11}
\]

For each group flag tuple, take

\[
T_V=\sum_{i\in S}\varepsilon_iT_i,\qquad
t_V=\sum_{i\in S}\varepsilon_it_{ij_i},\qquad
w_V=\prod_{i\in S}w_{ij_i},\qquad
a_V=\prod_{i\in S}a_{ij_i}.
\tag{W12}
\]

These parameters define the new channel via (W9). Moreover its aligned coherence with any additional controlled flagged factor equals the corresponding combined group coherence of the original factors.

**Proof.** The weights are positive and sum to one. The triangle inequality gives

\[
a_V\le\exp\!\left(-\frac12\sum_{i\in S}|T_i-t_{ij_i}|\right)
\le e^{-|T_V-t_V|/2}=A_{T_V}(t_V).
\]

Thus each new branch is physically realizable by (W9), with a finite faithful reference. Its local \(B\) is precisely (W5), while (W10) makes this its true local maximum. Pairing this channel with one more factor and substituting (W12) into (W5) gives the combined coherence identically, including its weights and denominator. The virtual input state need not equal an original product substate; it is a new explicitly defined finite faithful qubit reference with the stated log odds. \(\square\)

#### Corollary W4: arbitrary copy number reduces to a pair

If tensorization fails for a finite product in the family (W3), it fails for a pair of controlled flagged channels.

**Proof.** Select a violating coherent subset using Theorem W2, discard its spectator factors, and make the replacement (W9). Reflect individual bases if needed, so its selected orientation can be treated as aligned: \(t,T\mapsto -t,-T\) preserves the local quantities by evenness of \(h\).

Order these factors arbitrarily. Let \(R_k\) be their aligned prefix coherence and \(m=\max_iB_i\). The full prefix violates \(R_n>m\), whereas \(R_1=B_1\le m\). Choose the first \(k\ge2\) for which \(R_k>m\). The virtual channel representing the first \(k-1\) factors has coefficient \(R_{k-1}\le m\), and the next factor has coefficient \(B_k\le m\). Their product has an attained coherence quotient \(R_k>m\). It is therefore a strict pair counterexample. \(\square\)

### V.5. Two flags per factor suffice

#### Lemma W5: one-moment support compression

For a pair of controlled flagged channels, any strict aligned-coherence violation can be retained with at most two flag atoms in each factor, preserving each local coefficient exactly and not decreasing the violating coherence value.

**Proof.** Fix the second factor. If the first has atoms \((t_j,a_j)\), write their local values as \(b_j\) and their conditional product values against the fixed second factor as \(k_j\). Its weights satisfy

\[
w_j\ge0,\qquad\sum_jw_j=1,\qquad\sum_jw_jb_j=B_1,
\]

while the product value is the linear functional \(\sum_jw_jk_j\). If more than two weights are positive, the vectors \((1,b_j)\in\mathbb R^2\) on their support are linearly dependent. Choose a nonzero real vector \(v\) on that support with
\(\sum_jv_j=\sum_jv_jb_j=0\), and choose its sign so that \(\sum_jv_jk_j\ge0\). Since \(\sum_jv_j=0\), it has both positive and negative coordinates. Increase \(s\ge0\) in \(w+sv\) until the first weight reaches zero. This preserves normalization and \(B_1\), does not lower the objective, and reduces the support. Repeating terminates with at most two atoms.

Now fix the reduced first factor and apply the same argument to the second. Its coefficient \(B_2\) is likewise preserved and the product value again cannot decrease. All retained branches remain controlled channels. Strict violation is preserved. If the moment vectors have rank one, a single atom already suffices. \(\square\)

The two factors are optimized separately. This proof does not preserve identical factors and does not claim that a quadratic optimization in a common probability law always has a two-point maximizer. That distinction is essential.

### V.6. Removing every auxiliary attenuation

#### Lemma W6: probability reweighting

Any strict aligned-coherence violation for a pair of controlled flagged channels yields a strict violation for a pair using maximal one-way damping on every flag, without increasing either flag count.

**Proof.** For one of the channels set \(A_j=A_T(t_j)>0\) and

\[
C=\sum_j w_j\frac{a_j}{A_j}\le1.
\]

A violating pair has positive product coherence, so neither of its factors can have \(C=0\). Discard atoms with \(a_j=0\), and define

\[
\widetilde w_j=\frac{w_ja_j}{C A_j},\qquad
\widetilde a_j=A_j.
\tag{W13}
\]

The new weights are positive and sum to one. They define a faithful reference with the same retained branch references and output reference. If tildes denote the new maximal-damping channels, the scalar formulas give

\[
B_i=C_i\widetilde B_i,\qquad
R=C_1C_2\widetilde R.
\tag{W14}
\]

Since \(R>B_i\) for both \(i\) and \(0<C_i\le1\),

\[
\widetilde R>\frac{\widetilde B_1}{C_2}\ge\widetilde B_1,
\qquad
\widetilde R>\frac{\widetilde B_2}{C_1}\ge\widetilde B_2.
\]

Maximal damping itself satisfies (W10), so \(\widetilde B_i\) are the true local maxima. The resulting pair is still a strict physical counterexample. Zero atoms were deleted rather than retained with a nonfaithful reference. \(\square\)

### V.7. Complete scalar criterion and dimension bound

Define two explicit scalar functions

\[
b_T(x)=e^{-|T-x|/2}\frac{h(T)}{h(x)},\qquad
K_{T,U}(x,y)=e^{-(|T-x|+|U-y|)/2}\frac{h(T+U)}{h(x+y)}.
\tag{W15}
\]

For \(s,t\in[0,1]\), let \(w=(1-s,s)\), \(v=(1-t,t)\). Consider the test

\[
\sum_{j,k=0}^1w_jv_kK_{T,U}(x_j,y_k)
\le
\max\left\{\sum_{j=0}^1w_jb_T(x_j),\
             \sum_{k=0}^1v_kb_U(y_k)\right\}
\tag{W16}
\]

for every six real numbers \(T,U,x_0,x_1,y_0,y_1\) and every \(s,t\in[0,1]\).

#### Theorem W7: equivalent universal statements for the flagged family

For a fixed \(\kappa\in\mathcal K\), the following statements are equivalent:

1. Every finite product of channels in (W3), with arbitrary finite flag sets and arbitrary faithful factor references/output references, has exact fixed-reference \(\kappa\)-tensorization.
2. Every pair of maximal one-way damping channels with erased flags, at most two flags in each factor, has exact fixed-reference \(\kappa\)-tensorization.
3. The scalar inequality (W16) holds for all its indicated arguments.

Consequently, if statement 1 fails, there is a pair of genuine finite CPTP counterexamples

\[
E_1:M_{d_1}\to M_2,\qquad E_2:M_{d_2}\to M_2,
\qquad d_1,d_2\le4,
\tag{W17}
\]

with maximal one-way damping on each flag and faithful input/output reference states. The bound on each dimension and the number of tensor factors is independent of the original flag counts, the original copy number, and the kernel.

**Proof.** Statement 1 implies statement 2 because its channels are a subclass. If statement 1 fails, Theorem W2 and (W9) reduce the failure to controlled branches; Corollary W4 reduces the copy number to two; Lemma W5 reduces each flag support to at most two; and Lemma W6 removes attenuation. Therefore failure of statement 1 implies failure of statement 2, proving their equivalence.

For maximal damping, the true local coefficients are the two expectations of \(b\) in (W16). Their aligned product coherence is the expectation of \(K\). The only other two-factor nonlocal coherence is the opposite orientation, which is obtained by replacing \(U,y_0,y_1\) with \(-U,-y_0,-y_1\). These replacements are already included in the six-real-variable quantifier. Theorem W2 then identifies statement 2 exactly with (W16). Weights zero or one simply mean that a redundant flag is omitted. \(\square\)

The criterion uses finitely many scalar parameters and contains no channel norm or unbounded matrix dimension. It is necessary and sufficient for the flagged family defined in (W3), and it is consequently necessary for unrestricted CPTP tensorization. Sufficiency for arbitrary CPTP maps is not established.

The two factors in (W17) need not be identical. No assertion that identical-channel counterexamples suffice is made. The final maximal-damping channels may also have different output reference states.

#### Corollary W8: the flag weights can be eliminated

For each fixed six-tuple of log odds, write the left side of (W16) as a bilinear function \(R(s,t)\) and the two local values as affine functions \(B_1(s),B_2(t)\). The maximum of \(R-\max(B_1,B_2)\) is attained among the four corners, the endpoints of the segment \(B_1=B_2\) in the square, and at most one concave quadratic vertex on that segment. Degenerate slopes reduce to boundary tests.

Thus Theorem W7 has a version with only six real log-odds parameters and a finite algebraic list of inequalities in the kernel values. The full formulas and degeneracies are proved in Part VI, Lemma B1 and Sections VI.3--VI.4. This corollary uses that lemma; it is not based on numerical optimization of weights.

### V.8. Faithful density-matrix witnesses and rational physical data

The dimension bound concerns actual state counterexamples, not merely non-Hermitian test vectors. For any final pair from Theorem W7 with an aligned violation, let

\[
\Sigma=\sigma_1\otimes\sigma_2,\qquad
Y=|00\rangle\langle11|+|11\rangle\langle00|,
\qquad H=(\Omega_\Sigma^\kappa)^{-1}(E_1\otimes E_2)^*(Y).
\tag{W18}
\]

The matrix \(H\) is Hermitian and traceless. In each flag pair its only nonzero entries join the two corners. The ratio of the absolute off-diagonal entry of \(H\) to the geometric mean of the corresponding diagonal entries of \(\Sigma\) is

\[
\frac{|z_{1j}z_{2k}|}{h(x_j+y_k)}.
\]

Define the explicit finite number

\[
M=\max_{j,k}\frac{|z_{1j}z_{2k}|}{h(x_j+y_k)},\qquad
\delta=\frac1{2\max\{1,M\}},\qquad \rho=\Sigma+\delta H.
\tag{W19}
\]

Every modified \(2\times2\) corner block has determinant at least three quarters of the product of its positive diagonal entries. All other entries remain positive diagonal entries. Thus \(\rho\) is faithful, has trace one, and differs from \(\Sigma\). The inverse-metric row-norm calculation gives

\[
\frac{q_{\kappa,\sigma_{T_1}\otimes\sigma_{T_2}}((E_1\otimes E_2)H)}
     {q_{\kappa,\Sigma}(H)}
=R>\max(B_1,B_2).
\tag{W20}
\]

Homogeneity gives the same ratio for \(\rho-\Sigma\). Formula (W19) works for every admissible kernel, including kernels with \(h\lt 1\); the special \(\delta=1/2\) used for the mean-alpha examples is not assumed.

**Rational physical parameters.** A strict inequality (W16) persists under sufficiently small perturbations of its finite real parameters and probabilities. Rational input/output binary probabilities are dense among faithful binary distributions, and rational flag weights are dense among positive flag weights. Hence any failure has a witness with rational input/output reference probabilities and rational positive flag weights. The branch survival parameters are ratios of these rational probabilities; the explicit Kraus entries are therefore square roots of rational numbers, with zeros and ones. If one factor has a single flag, duplicating that flag with positive rational weights realizes it in dimension four without changing any coefficient.

This rational-density statement does not assert that an arbitrary kernel can be evaluated algorithmically, or that every resulting kernel value is algebraic. It gives an algebraic finite physical channel/reference witness. For a kernel with certified evaluation, strictness can subsequently be verified to sufficient accuracy; no floating sign test is used in the present existence proof.

### V.9. Continuous probability relaxations give no additional excluded kernels

One may replace finite flag distributions in the scalar formulas by arbitrary Borel probability measures on the real log-odds line. The integrals are well-defined: (W6) gives \(0\lt b_T(x)\le1\) and

\[
0\lt K_{T,U}(x,y)
\le\exp\!\left(-\frac{|T-x|+|U-y|}{2}
                  +\frac{|(T+U)-(x+y)|}{2}\right)\le1.
\]

The analogous bounds hold for any finite number of factors, and the integrands are continuous. If a product of such probability measures gives a strict scalar violation, first truncate each measure to a large compact interval, assigning the remaining small tail mass to a fixed point. The change in the bounded integrals tends to zero. Then partition the compact intervals finely and place each cell's mass at one point. Uniform continuity on the compact product makes the remaining integral errors tend to zero. A sufficiently accurate finite approximation retains the strict gap.

Applying Theorem W7 to this finite approximation yields the same two-factor, two-flag witness. Thus allowing continuous flag probability measures in the scalar search does not enlarge its excluded kernel class. This statement concerns the scalar relaxation; no infinite-dimensional operator-algebra theorem is being asserted.

### V.10. What is and is not settled

The result completely removes unbounded flag count and unbounded tensor-copy count from the obstruction problem for (W3). It includes all heterogeneous phase-covariant branches with arbitrary erased classical flags, not only the previously exhibited identical two-flag damping example. Every kernel excluded by its explicit scalar criterion has a finite faithful state witness in the fixed dimensions (W17).

The theorem does not prove that this flagged family detects every failure for arbitrary CPTP maps. Nor does it decide the remaining mean-alpha parameters, prove that a sparse-identity first-order test is sufficient, or establish that identical factors suffice. Those are separate unresolved questions. The general-CPTP positive results and earlier counterexamples remain as proved in Parts I--III and Appendix A.


## Part VI. Eliminating flag probabilities: at most seven scalar checks

Theorem W7 removes the unbounded copy number, flag count, and matrix dimension. This part removes both remaining flag probabilities. For each fixed tuple of six real log odds, at most seven explicit scalar comparisons decide the binary inequality. The universal condition still quantifies over all such six-tuples; no finite global sampling of the real parameters is asserted to certify a kernel.

### VI.1. Setting and relation to the finite-dimensional reduction

Let \(\kappa\in\mathcal K\), where \(\mathcal K\) is the class of normalized symmetric operator-monotone-decreasing kernels, and put
\[
h(t)=e^{t/2}\kappa(e^t).
\]
The function \(h\) is positive, smooth, even, and satisfies
\( |(\log h)'(t)|\lt 1/2\) at every finite real argument. The latter fact follows from the integral representation of \(\mathcal K\), as proved in Lemma Q1 in Section I.6 of this manuscript.

For each leg \(i=1,2\), fix an output log odds \(T_i\) and two input log odds \(t_{i0},t_{i1}\). All six quantities are finite real numbers. The faithful qubit probability vector at log odds \(t\) is
\[
s(t)=\left(\frac{e^t}{1+e^t},\frac1{1+e^t}\right).
\]
In each flag branch choose the one-way amplitude damping, in the appropriate population direction, that sends \(s(t_{ij})\) to \(s(T_i)\). Its maximal coherence prefactor and local physical coefficient are
\[
a_{ij}=e^{-|T_i-t_{ij}|/2},\qquad
e_{ij}=a_{ij}\frac{h(T_i)}{h(t_{ij})}.
\tag{B1}
\]
They obey \(0\lt e_{ij}\le1\), and the branch's population coefficient \(a_{ij}^2\) is at most \(e_{ij}\).

For the aligned double coherence define four scalar numbers
\[
r_{jk}=a_{1j}a_{2k}\frac{h(T_1+T_2)}{h(t_{1j}+t_{2k})},
\qquad j,k\in\{0,1\}.
\tag{B2}
\]
All \(r_{jk}\) lie in \((0,1]\), by the logarithmic derivative bound. The opposite coherence is already included by allowing arbitrary real parameters: simultaneously replace \(T_2,t_{20},t_{21}\) by their negatives, which leaves the local coefficients unchanged and produces the opposite orientation in (B2).

If the probabilities of flag one on the two legs are \(w,v\in[0,1]\), the exact local coefficients are
\[
B_1(w)=e_{10}+w(e_{11}-e_{10}),\qquad
B_2(v)=e_{20}+v(e_{21}-e_{20}).
\tag{B3}
\]
The aligned product eigenvalue is
\[
R(w,v)=r_{00}+(r_{10}-r_{00})w+(r_{01}-r_{00})v
 +(r_{11}-r_{10}-r_{01}+r_{00})wv.
\tag{B4}
\]
The full flagged spectrum implies that a two-copy violation exists exactly when one of the two orientations satisfies
\[
F(w,v):=R(w,v)-\max\{B_1(w),B_2(v)\}>0.
\tag{B5}
\]
Theorem W7 proves that every failure within arbitrary finite products of finite flagged phase-covariant qubit branches reduces to such a pair of binary, maximal-damping flags. The present note removes the remaining probability variables from that reduction. This is a classification within that entire flagged channel family, and a necessary scalar test for unrestricted CPTP tensorization; no sufficiency for arbitrary CPTP maps is asserted.

### VI.2. A seven-point maximization lemma

The following lemma is purely finite-dimensional and does not use a special property of \(h\).

**Lemma B1 (finite candidate set).** Let \(R\) be any real bilinear function on \([0,1]^2\), and let \(B_1,B_2\) be affine functions of their respective coordinates. The maximum of \(R-\max(B_1,B_2)\) is attained among the four corners, the intersections of the line \(B_1=B_2\) with the boundary of the square, and, if the restriction to that line is a strictly concave quadratic, its interior vertex. When both affine functions are nonconstant, there are at most seven candidates. Empty, singleton, horizontal, vertical, and whole-square equality sets are treated by the same statement with the degenerate conventions given below.

**Proof.** Split the square into the two closed polygons
\[
P_1=\{(w,v):B_1(w)\ge B_2(v)\},\qquad
P_2=\{(w,v):B_2(v)\ge B_1(w)\}.
\]
On \(P_i\), the objective is the bilinear function \(R-B_i\). Write the coefficient of \(wv\) as \(c\). If \(c\ne0\), its Hessian is
\(\left(\begin{smallmatrix}0&c\\c&0\end{smallmatrix}\right)\), which has eigenvalues \(c,-c\). At a stationary point in the interior of a two-dimensional polygon there is a direction of strict positive second derivative, so no local maximum is possible. A nonstationary interior point is not a maximum either. If \(c=0\), the function is affine, and a maximum is attained on the polygon boundary; the constant case has the same conclusion. Thus a global maximum is attained on the union of the two polygon boundaries.

On each part of an outer square edge separated by \(B_1=B_2\), the objective is affine, so it attains a maximum at an endpoint. These endpoints are square corners or intersections with the equality line. On the equality line both expressions agree, and the restriction is a quadratic in an affine line parameter. A convex or affine quadratic attains its maximum at an endpoint of the segment. A strictly concave quadratic additionally has at most one interior vertex. This proves the claimed list. If a polygon has empty interior, it is already contained in the stated boundaries. The degenerate affine cases follow either from the same argument or directly from the formulas below. \(\square\)

The lemma does not say that the balanced line alone is sufficient. Square corners must also be checked. In particular the pure-branch tensorization inequalities are part of the criterion.

### VI.3. Closed formulas with distinct local endpoint coefficients

Relabel the two flags on each leg, if necessary, so that
\[
\ell_1=e_{10}\lt e_{11}=u_1,\qquad
\ell_2=e_{20}\lt e_{21}=u_2.
\]
Put
\[
d_1=u_1-\ell_1>0,\quad d_2=u_2-\ell_2>0,
\quad A_1=r_{10}-r_{00},\quad A_2=r_{01}-r_{00},
\quad C=r_{11}-r_{10}-r_{01}+r_{00}.
\tag{B6}
\]
These quantities are explicit evaluations of the scalar kernel in (B1)--(B2).

First check the four corner inequalities
\[
\boxed{r_{jk}\le\max\{e_{1j},e_{2k}\}\quad(j,k\in\{0,1\}).}
\tag{B7}
\]
Next define the common local-coefficient interval
\[
I=[L,U],\qquad L=\max(\ell_1,\ell_2),\quad U=\min(u_1,u_2).
\tag{B8}
\]
If \(L>U\), there are no additional checks. If \(L\le U\), set
\[
\begin{aligned}
P(b)
={}&r_{00}+\frac{b-\ell_1}{d_1}A_1
       +\frac{b-\ell_2}{d_2}A_2
       +\frac{(b-\ell_1)(b-\ell_2)}{d_1d_2}C-b\\
={}&A b^2+B b+C_0,
\end{aligned}
\tag{B9}
\]
where
\[
\begin{aligned}
A&=\frac{C}{d_1d_2},\\
B&=\frac{A_1}{d_1}+\frac{A_2}{d_2}
       -\frac{(\ell_1+\ell_2)C}{d_1d_2}-1,\\
C_0&=r_{00}-\frac{\ell_1A_1}{d_1}
       -\frac{\ell_2A_2}{d_2}
       +\frac{\ell_1\ell_2C}{d_1d_2}.
\end{aligned}
\tag{B10}
\]
The remaining tests are exactly
\[
\boxed{P(L)\le0,\qquad P(U)\le0,}
\tag{B11}
\]
and, only when \(A\lt 0\) and \(b_*=-B/(2A)\in(L,U)\),
\[
\boxed{P(b_*)=C_0-\frac{B^2}{4A}\le0.}
\tag{B12}
\]
For a singleton interval only its single value is tested.

**Theorem B2 (probability-free binary criterion).** For the fixed six log-odds parameters, the aligned two-copy eigenvalue satisfies \(R(w,v)\le\max(B_1(w),B_2(v))\) for every flag probability pair if and only if (B7), (B11), and the applicable test (B12) hold. If \(I\) is empty, (B7) alone is equivalent. Thus there are at most seven scalar comparisons and no probability optimization remains.

**Proof.** The balance line is parameterized exactly by
\[
w=(b-\ell_1)/d_1,\qquad v=(b-\ell_2)/d_2,\qquad b\in I.
\]
Substituting in (B4)--(B5) gives (B9). The endpoints of this segment are the balance-line boundary intersections from Lemma B1. The second derivative of \(P\) is \(2A\), so the unique additional interior candidate is precisely the case listed in (B12). The corner values are (B7). Lemma B1 now proves necessity and sufficiency. \(\square\)

### VI.4. All degenerate cases

The flag labels may be chosen so that \(d_i=u_i-\ell_i\ge0\). The preceding formulas apply when both differences are positive.

If \(d_1=0\lt d_2\), keep (B7). If \(\ell_1\notin[\ell_2,u_2]\), no additional check is needed. Otherwise put
\[
v_*=(\ell_1-\ell_2)/d_2\in[0,1].
\]
The balance set is the horizontal segment \(\{(w,v_*):0\le w\le1\}\). On it the objective is affine in \(w\), so the only additional tests are
\[
R(0,v_*)\le\ell_1,\qquad R(1,v_*)\le\ell_1.
\tag{B13}
\]
For \(d_2=0\lt d_1\), interchange the two legs: if \(\ell_2\in[\ell_1,u_1]\), test the two endpoints of the vertical balance segment at \(w_*=(\ell_2-\ell_1)/d_1\). If \(d_1=d_2=0\), the maximum of the locals is constant and the objective is bilinear, so the four corners suffice. These statements include identical endpoint coefficients with different input odds or different cross-coherence numbers. No division by a zero endpoint difference is used.

### VI.5. Consequence for the complete flagged channel family

Combine Theorem B2 and its degenerate cases with Theorem W7. Then the following three statements are equivalent for a fixed kernel \(\kappa\in\mathcal K\):

1. Every finite product of channels that discard a finite flag and apply arbitrary phase-covariant qubit branches, with faithful block-diagonal input references and a common faithful qubit output reference on each leg, satisfies fixed-reference tensorization.
2. Every pair of binary maximal-amplitude-damping flagged channels satisfies tensorization.
3. For every six finite real parameters \((T_1,T_2,t_{10},t_{11},t_{20},t_{21})\), the at-most-seven explicit scalar tests in Sections VI.3--VI.4 hold.

The statement uses no contraction coefficient or supremum over channels inside condition 3. Its data are solely evaluations of \(h\), absolute values, exponentials, and finite arithmetic comparisons. A violating tuple supplies the flag weights through the appropriate corner, balance endpoint, or quadratic vertex formula. The two factors can each be taken from \(M_4\) to \(M_2\). The references need not coincide and the factors need not be identical; compressing them does not preserve identical factors in general.

**Physical boundary convention.** A weight zero means the unused flag is discarded, giving a faithful lower-dimensional channel-reference pair. Alternatively every strict violation on a boundary yields a faithful \(4\to2\) pair with both flag weights positive. Indeed, all branch coefficients and cross coefficients lie in \([0,1]\). From (B3)--(B4), for any two weight pairs,
\[
|F(w',v')-F(w,v)|\le2(|w'-w|+|v'-v|).
\tag{B14}
\]
If the violation gap is \(\delta=F(w,v)>0\), choose a rational \(0\lt \varepsilon\lt \delta/8\) and replace each coordinate \(x\) by \(\varepsilon+(1-2\varepsilon)x\). Each weight is now in \((0,1)\), moves by at most \(\varepsilon\), and retains a gap exceeding \(\delta/2\). Every finite log odds yields positive reference probabilities, so the four-dimensional references are faithful. The row-norm maximizer for the violating double-coherence sector is Hermitian and traceless; multiplying it by a sufficiently small positive scalar and adding it to the faithful product reference gives a faithful density matrix with the same quotient.

The derivative bounds in (B14) follow directly because \(\partial_wR\) is a convex combination of \(r_{10}-r_{00}\) and \(r_{11}-r_{01}\), both in \([-1,1]\), and similarly for \(v\). The max of the local coefficients changes by at most \(|w'-w|+|v'-v|\). Thus the dimension statement does not rely on an inadmissible zero eigenvalue in a reference state.

### VI.6. What the sparse identity test does and does not establish

For identity/active binary flags, let \(e_i\) be the active local coefficient, \(c_i\) the cross coefficient when only leg \(i\) is active, and \(k\) the coefficient when both are active. Define
\[
d_i=1-e_i,\quad l_i=1-c_i,\quad L=1-k,
\quad Q=l_1+l_2-L.
\]
For nonzero shifts the strict derivative bound gives \(d_i>0\). With active probabilities \(w,v\), the exact excess is
\[
F(w,v)=\min(wd_1,vd_2)-wl_1-vl_2+wvQ.
\tag{B15}
\]
Along the balanced small-probability path \(wd_1=vd_2=s\),
\[
F=s\left(1-\frac{l_1}{d_1}-\frac{l_2}{d_2}\right)
 +\frac{Q}{d_1d_2}s^2.
\tag{B16}
\]
Consequently
\[
\frac{1-c_1}{1-e_1}+\frac{1-c_2}{1-e_2}\ge1
\tag{B17}
\]
is necessary. It controls the first derivative at the identity corner. It does not itself inspect the finite balanced endpoint or the pure-active corner. Theorem B2 identifies precisely those additional candidates for the full binary problem. Without an additional argument using the kernel structure, the necessity of (B17) cannot be promoted to sufficiency by its first-order expansion alone. We establish neither sufficiency of the globally quantified sparse test nor an example of a kernel that satisfies it globally while failing the complete binary criterion.

For this identity/active family, the balance segment is parameterized by \(s\in[0,\min(d_1,d_2)]\). If \(Q\le0\), condition (B17) suffices for all weights: the linear part in the region \(wd_1\le vd_2\) is at most \(wd_1[1-l_1/d_1-l_2/d_2]\le0\), and the quadratic term is nonpositive; exchange the legs for the other region. If \(Q>0\), the balanced restriction is convex and there is no interior-vertex test; the finite balanced endpoint and the active/active corner must still be checked. This exact description separates the infinitesimal necessary condition from finite flag mixing.


## Part VII. An operator obstruction for arbitrary channels

The scalar classification in Parts V--VI is restricted to the precisely defined flagged qubit family. The following necessary inequality instead applies to arbitrary finite-dimensional channel-reference pairs. It acts on a common normalized output correlation space. A strict operator violation automatically yields finite CPTP identity-flag channels and a faithful density-matrix counterexample. The condition remains necessary rather than sufficient and does not remove the arbitrary-channel quantifier from the original kernel problem.

The reference embeddings and orthogonal sectors used in this argument are the established identities of [S1, Lemma 7(i), Eq. (18), and Lemma 15, Eqs. (41)--(42)]. The arbitrary-channel four-block Gram identity and the balanced obstruction below use these identities together with direct-sum inverse-metric homogeneity.

### VII.1. Normalized output Gram operators

Fix \(\kappa\in\mathcal K\) and write

\[
J_\sigma=(\Omega_\sigma^\kappa)^{-1}.
\]

For a channel \(E\) with faithful references \(\sigma\) and \(\tau=E\sigma\), define the normalized Gram operator on the output Hilbert--Schmidt space by

\[
K(E;\sigma)=(\Omega_\tau^\kappa)^{1/2}EJ_\sigma E^*(\Omega_\tau^\kappa)^{1/2}.\tag{L1}
\]

Here \(E^*\) denotes the Hilbert--Schmidt adjoint. All operators in (L1) act on
finite matrix spaces. Their square roots are positive Hilbert-space square
roots; they need not be completely positive maps.

The metric operators preserve Hermiticity, and physical contraction equals
complex trace-zero contraction. Writing X=A+iB with A,B Hermitian proves this:
both input and output squared metric norms split as the sum of the A and B
norms. Full-space contraction follows by adjoining the orthogonal reference
direction. Consequently

\[
0\le K(E;\sigma)\le I.
\]

Let \(v_\tau=\tau^{1/2}\), which has Hilbert--Schmidt norm one. Then \(K(E;\sigma)v_\tau=v_\tau\). On the orthogonal complement \(W_\tau=v_\tau^\perp\),

\[
\eta_\kappa(E,\sigma)=\lambda_{\max}\bigl(K(E;\sigma)|_{W_\tau}\bigr).\tag{L2}
\]

Indeed, \(T=(\Omega_\tau^\kappa)^{1/2}EJ_\sigma^{1/2}\) sends \(v_\sigma\) to \(v_\tau\), and \(T^*\) sends \(v_\tau\) to \(v_\sigma\). Its restriction to the orthogonal complements has squared norm equal
to (L2). If the output dimension is one, that complement is zero and the
coefficient is zero by convention. Such a factor cannot participate in a
strict tensorization violation and will be excluded from the construction.

### VII.2. Exact identity-flag dilution

For \(0\lt w\lt1\), take the input Hilbert space to be \(H_\tau\oplus H_\sigma\) and define

\[
E_w\!\left(\begin{pmatrix}A&B\\C&D\end{pmatrix}\right)=A+E(D),
\qquad\sigma_w=(1-w)\tau\oplus w\sigma.\tag{L3}
\]

This is a finite CPTP channel: it deletes off-diagonal flag blocks, applies
the identity on the first diagonal block, and E on the second. Its reference
σ_w is faithful and its output reference is τ.

Since c_κ(wa,wb)=w^{-1}c_κ(a,b), the inverse metric on a retained diagonal
flag block is w times the corresponding unweighted inverse metric. The
adjoint E_w* has only diagonal flag blocks. Therefore (L1) gives exactly

\[
K(E_w;\sigma_w)=(1-w)I+wK(E;\sigma).\tag{L4}
\]

Assume \(\dim H_\tau\ge2\), and put \(\delta_E=1-\eta_\kappa(E,\sigma)\). Equation (L2) then gives the exact
physical local coefficient

\[
\eta_\kappa(E_w,\sigma_w)=1-w\delta_E.\tag{L5}
\]

This formula does not merely upper-bound the coefficient; it is its full
largest tangent eigenvalue. Extra input directions are annihilated or have
the same nonzero singular spectrum described by (L4).

### VII.3. A common correlation space and four exact Gram blocks

Take arbitrary channel-reference pairs \(E:\sigma\mapsto\tau\) and \(F:\rho\mapsto\upsilon\), with faithful references and output dimensions at least two. Set \(\Gamma=\tau\otimes\upsilon\) and define

\[
\begin{aligned}
C_E&=K(E\otimes\operatorname{id};\sigma\otimes\upsilon),\\
C_F&=K(\operatorname{id}\otimes F;\tau\otimes\rho),\\
C_{EF}&=K(E\otimes F;\sigma\otimes\rho).
\end{aligned}\tag{L6}
\]

All three Gram operators act on the same output Hilbert–Schmidt space and
lie between zero and I.

The physical correlation sector consists of matrices H with both partial
traces zero. Write \(\mathcal C_\Gamma\) for its normalized output image:

\[
\mathcal C_\Gamma=(\Omega_\Gamma^\kappa)^{1/2}\{H:\operatorname{Tr}_1H=\operatorname{Tr}_2H=0\}.\tag{L7}
\]

The set in (L7) is a complex space; its Hermitian real part is the physical
sector. The operators in (L6) preserve \(\mathcal C_\Gamma\). To see this, the maps
X↦Tr_2 X⊗υ and X↦τ⊗Tr_1 X are orthogonal metric projections, by

\[
\Omega_{\tau\otimes\upsilon}^\kappa(A\otimes\upsilon)=\Omega_\tau^\kappa(A)\otimes I,
\qquad\Omega_{\tau\otimes\upsilon}^\kappa(\tau\otimes B)=I\otimes\Omega_\upsilon^\kappa(B).
\]

These commuting projections split the space into reference, two singleton,
and correlation sectors. Every product channel maps each input sector to
the matching output sector. After normalizing the metrics, its matrix is
block diagonal between those orthogonal sectors, so its output Gram operator
preserves every sector. This proves the assertion for (L6).

Apply the dilution (L3) to both channels, with weights w and v. The four
diagonal input flag blocks have references τ⊗υ, σ⊗υ, τ⊗ρ and σ⊗ρ, with
respective weights (1−w)(1−v), w(1−v), (1−w)v and wv. The same inverse-metric
homogeneity calculation as in (L4) gives the exact identity

\[
\begin{aligned}
K(E_w\otimes F_v;\sigma_w\otimes\rho_v)
&=(1-w)(1-v)I+w(1-v)C_E+(1-w)vC_F+wvC_{EF}\\
&=I-w(I-C_E)-v(I-C_F)+wvD.
\end{aligned}\tag{L8}
\]

where

\[
D=I-C_E-C_F+C_{EF}.\tag{L9}
\]

These are full output operators, not just expectation values on a selected
coherence direction. Their restrictions to \(\mathcal C_\Gamma\) obey the same identities.

### VII.4. The necessary Loewner inequality

**Theorem L1 (balanced identity-flag obstruction).** Suppose κ has universal
fixed-reference tensorization for every finite CPTP product. For every pair
E,F above with

\[
\delta_E=1-\eta_\kappa(E,\sigma)>0,\qquad\delta_F=1-\eta_\kappa(F,\rho)>0,
\]

the following operator inequality must hold on \(\mathcal C_\Gamma\):

\[
\frac{I-C_E}{\delta_E}+\frac{I-C_F}{\delta_F}\ge I.\tag{L10}
\]

Conversely, a strict failure of (L10) for one finite pair gives explicitly a
finite-dimensional, faithful, two-factor physical tensorization
counterexample through (L3). Here “conversely” refers only to converting a
strict failure of this necessary inequality into a counterexample; it does
not assert that (L10) for all pairs is sufficient for tensorization.

**Proof of necessity.** Set

\[
w=\frac{t}{\delta_E},\qquad v=\frac{t}{\delta_F},\qquad 0\lt t\lt \min(\delta_E,\delta_F).
\]

Equation (L5) makes both local coefficients exactly 1−t. Restrict (L8) to
\(\mathcal C_\Gamma\) and write

\[
L=\frac{I-C_E}{\delta_E}+\frac{I-C_F}{\delta_F}.
\]

Universal tensorization would imply

\[
I-tL+\frac{t^2D}{\delta_E\delta_F}\le(1-t)I.
\]

Divide the difference by t>0 and let t decrease to zero. Finite dimension
gives L≥I, proving (L10).

**Strict-failure construction.** If (L10) fails, choose a Hilbert–Schmidt unit
vector Z in \(\mathcal C_\Gamma\) such that

\[
\varepsilon=1-\langle Z,LZ\rangle>0.
\]

Z can be chosen Hermitian. All operators and sectors preserve Hermiticity,
and writing a complex violating vector as A+iB splits both the quadratic
form and norm; at least one nonzero Hermitian part retains a strict
violation after normalization. Since 0≤C_E,C_F,C_EF≤I, equation (L9) gives

\[
-2I\le D\le2I.
\]

Choose any positive t satisfying

\[
t\lt \min\{\delta_E,\delta_F,\varepsilon\delta_E\delta_F/2\}.\tag{L11}
\]

Such a finite t always exists, and it may be chosen rational. The two
channels and references (L3), with the balanced weights above, satisfy

\[
\begin{aligned}
\left\langle Z,\left[K(E_w\otimes F_v)-(1-t)I\right]Z\right\rangle
&=t\varepsilon+\frac{t^2\langle Z,DZ\rangle}{\delta_E\delta_F}\\
&\ge t\varepsilon-\frac{2t^2}{\delta_E\delta_F}>0.
\end{aligned}\tag{L12}
\]

Thus their product coefficient is strictly larger than both exact local
coefficients 1−t. All spaces are finite, all references are faithful, and
both maps are explicit CPTP direct-sum channels. This proves the claimed
counterexample mechanism.

If either original local coefficient is one, there is no possible strict
violation for that original pair because the product coefficient is at
most one. The positive-gap hypothesis is therefore natural for this
obstruction, and avoids division by zero.

### VII.5. Explicit physical tangent and faithful state

The output Gram violation in (L12) can be converted directly to a state
pair. Let A=E_w⊗F_v, let Σ=σ_w⊗ρ_v, and let K=K(A;Σ). With the Hermitian Z
from (L12), set

\[
H=J_\Sigma A^*(\Omega_\Gamma^\kappa)^{1/2}Z.\tag{L13}
\]

H is Hermitian. It is traceless because the centered normalized map has
adjoint carrying the normalized correlation space into the input
correlation space. Equivalently, with T=(Ω_Γ^κ)^{1/2} A J_Σ^{1/2},
T*v_Γ=v_Σ and Z⊥v_Γ imply
Tr H=⟨v_Σ,T*Z⟩=⟨Tv_Σ,Z⟩=⟨v_Γ,Z⟩=0.

Moreover

\[
q_{\kappa,\Sigma}(H)=\langle Z,KZ\rangle,\qquad q_{\kappa,\Gamma}(AH)=\langle Z,K^2Z\rangle.
\]

The first number is strictly positive by (L12). Hilbert-space
Cauchy–Schwarz, using ||Z||_2=1, yields

\[
\frac{q_{\kappa,\Gamma}(AH)}{q_{\kappa,\Sigma}(H)}=\frac{\langle Z,K^2Z\rangle}{\langle Z,KZ\rangle}\ge\langle Z,KZ\rangle>1-t.\tag{L14}
\]

Take any nonzero real s such that

\[
|s|\lt \|\Sigma^{-1/2}H\Sigma^{-1/2}\|_\infty^{-1}.
\]

Then ρ_test=Σ+sH is a faithful density matrix, distinct from Σ, and its
chi-square quotient equals (L14). This verifies the physical-state
requirement without relying on a complex-only witness.

### VII.6. Relation to the scalar sparse-flag condition

For an amplitude-damping leg from a qubit reference of log odds x to log
odds T, write

\[
h(t)=e^{t/2}\kappa(e^t),\qquad a=e^{-|T-x|/2},\qquad e=a\frac{h(T)}{h(x)}.
\]

Its exact physical local coefficient is e: its diagonal coefficient is
a²≤e by the standard |(log h)'|≤1/2 bound. For two identical legs, on the
aligned double-coherence vector the two lifted Gram operators in (L6) both
have eigenvalue

\[
c=a\frac{h(2T)}{h(x+T)}.
\]

Thus (L10) reduces on that vector to

\[
\frac{2(1-c)}{1-e}\ge1,
\]

or equivalently

\[
2c\le1+e.\tag{L15}
\]

This is exactly the scalar sparse-flag necessary inequality already proved in Section II.5. The present note extends the construction to
arbitrary channel dimensions and noncommuting Gram blocks. It should not
be described as a new derivation of the already recorded scalar condition.

### VII.7. Limits of the reduction

Condition (L10) still quantifies over arbitrary finite channel-reference pairs and therefore does not provide an all-kernel scalar classification. It
is a concrete operator obstruction: strict failure is testable in a finite
instance and automatically produces faithful physical channels and states.
It makes all identity-flag one-sided first-order tests available beyond
the diagonal qubit-coherence family.

The quadratic term D in (L8) prevents inferring a global converse merely by
reversing the t→0 argument. No claim that this term has a favorable sign is
made. A proof that (L10) for all pairs is sufficient, or a reduction of (L10)
to a scalar or Loewner kernel criterion depending only on \(\kappa\), remains open.


## 2. Consequences and open classification questions


Theorem N1 controls products by their channel structure independently of the choice of kernel: every central-reference factor can be removed while retaining its exact local coefficient in the final maximum. Hence a strict counterexample must retain at least two nonneutral factors; in particular at least two factors are non-entanglement-breaking and have nontracial input and output references. Theorem W7 addresses a different source of complexity. Within its full erased-flag family, no new excluded kernel can be obtained merely by increasing the flag count or the copy number: two binary maximal-damping flags already detect every failure. Theorem B2 makes this a scalar test without probability optimization. These statements do not require identifying the exact mean-alpha transition.

Theorem L1 supplies a necessary operator inequality beyond that flagged qubit family. Its exact four-block Gram identity and physical strict-failure construction apply to arbitrary input and output dimensions, but the theorem does not prove that satisfying the inequality for all channel pairs is sufficient. Likewise, no argument here reduces every unrestricted CPTP failure to the bounded witnesses of Theorem W7. These remain separate classification questions.

Theorems G6 and G8 completely determine the largest geometric-bridge parameter that works uniformly over the entire base class \(\mathcal K\): it is \(1/3\). The constructive converse is stronger than separate sharpness of the one-channel comparison envelopes, because it uses one admissible kernel and a single physical channel-reference pair whose two-copy quotient strictly exceeds its exact one-copy coefficient. Proposition G5a separately identifies the best one-channel powers at each fixed midpoint coefficient.

Theorem Q2 reformulates the prior differential classification [P0] as a scalar necessary condition for arbitrary-channel tensorization and a sufficient condition for the full specified qubit family. Parts II--III show that this distinction has mathematical content. In particular, \(\alpha_c\lt 1/12\lt 1/11\); mean-alpha kernels in \([1/12,1/11]\) satisfy the qubit-family criterion and nevertheless fail for a flagged channel. The sparse-flag inequality in Section II.5 is a second explicit necessary test. No claim is made that these two scalar tests together are sufficient for arbitrary CPTP maps.

| Classification question | Established answer | Remaining issue |
|---|---|---|
| Uniform bridge parameter for every base kernel and all finite CPTP products | Exactly \(0\le\theta\le1/3\) | Individual base kernels may tensorize for larger \(\theta\) |
| Every kernel within all heterogeneous phase-covariant qubit products | Prior classification [P0], equivalently the scalar condition (Q4) | The channel restriction is essential; the classification is retained rather than newly claimed |
| Mean-alpha kernels for unrestricted finite CPTP products | Failure throughout \([0,1/11]\); success throughout \([1/3,1/2]\) | Every parameter in \((1/11,1/3)\) remains undecided by these results |
| Channel-reference pairs with central-reference factorizations | Neutral for every kernel, with an exact product deletion rule | No classification of all neutral pairs is claimed |
| All finite erased-flag phase-covariant qubit products | Exactly the six-real-parameter scalar criterion of Parts V--VI; every failure has two \(4\to2\) witnesses | Branches within each factor share its output reference; this is not all CPTP maps |
| Arbitrary-channel identity-flag first variations | Necessary Loewner inequality with physical witnesses for strict failure | No global converse is established |
| Every unregularized kernel in \(\mathcal K\) for all finite CPTP products | Positive classes and constructive necessary obstructions | A full necessary-and-sufficient classification remains open |

The complete proofs below retain the earlier results used in this comparison. They also establish that reciprocal duality transfers both positive statements and counterexamples through actual Petz-reversed CPTP channels. There is no conclusion here about an optimized-reference coefficient, a coefficient with arbitrary side information, or a relative-entropy/capacity quantity beyond the stated fixed-reference chi-square problem.

## Appendix A. Complete positive, comparison, and spectral foundations

This appendix retains the complete mathematical arguments shared by the earlier manuscripts, including the public version [P0]. Its component labels distinguish the mean-alpha interpolation proof, reciprocal transfer, mixture theory, phase-covariant spectrum, identical-damping threshold, and minimum-kernel certificate. These proofs are included in full because the scalar and flagged results use their metric conventions and spectra. The identical-damping threshold and the larger heterogeneous-family conclusion were both established in [P0]; the latter original proof is retained in Appendix B.2 and is recovered by Theorem Q3. The unrestricted open mean-alpha interval in the present paper is \((1/11,1/3)\).

### A.1. Weighted interpolation and a universal mean-alpha interval

The argument below proves a positive interval and a quantitative product estimate. It does not classify the entire kernel class.

#### Weighted complex spaces

For a faithful density matrix \(\sigma\), let
\[
Q_{\alpha,\sigma}(X)
=\operatorname{Tr}X^\dagger\sigma^{-\alpha}X\sigma^{\alpha-1}
=\|\sigma^{-\alpha/2}X\sigma^{(\alpha-1)/2}\|_2^2,
\qquad0\le\alpha\le\tfrac12.
\]
Let \(V_\sigma=\{X:\operatorname{Tr}X=0\}\), a complex vector space (the notation records its metric). For \(\tau=E(\sigma)>0\), define
\[
\widehat\eta_\alpha(E,\sigma)
=\sup_{0\ne X\in V_\sigma}
\frac{Q_{\alpha,\tau}(E X)}{Q_{\alpha,\sigma}(X)}.
\]
On Hermitian matrices, \(Q_{\alpha,\sigma}\) is exactly the chi-square metric with kernel
\[
\kappa_\alpha(x)=\tfrac12(x^{-\alpha}+x^{\alpha-1}).
\]
Thus \(\eta_\alpha\le\widehat\eta_\alpha\). The equality is automatic at \(\alpha=1/2\): the weighted transformation and the channel preserve Hermiticity, and writing \(X=A+iB\) with Hermitian \(A,B\) splits both squared norms additively. The trace-zero condition splits in the same way.

The map
\[
\Pi_\sigma(X)=X-\sigma\operatorname{Tr}X
\]
is the orthogonal projection onto \(V_\sigma\) for **every** \(Q_{\alpha,\sigma}\). Indeed, \(\langle\sigma,X\rangle_{\alpha,\sigma}=\operatorname{Tr}X\) and \(Q_{\alpha,\sigma}(\sigma)=1\). Consequently the squared norm of \(T=E\Pi_\sigma\) on the full weighted complex spaces is exactly \(\widehat\eta_\alpha\).

#### Endpoint complex contraction

The endpoint \(\alpha=0\) is contractive on all complex matrices. To verify this directly, write the weighted representative of \(E\) on Hilbert--Schmidt space as
\[
T_0(X)=E(X\sigma^{1/2})\tau^{-1/2}.
\]
Its Hilbert--Schmidt adjoint is
\[
T_0^*(Y)=E^*(Y\tau^{-1/2})\sigma^{1/2}.
\]
The adjoint channel \(E^*\) is unital and completely positive, so the Schwarz inequality gives
\[
\begin{aligned}
\|T_0^*(Y)\|_2^2
&=\operatorname{Tr}\sigma
E^*(Y\tau^{-1/2})^\dagger E^*(Y\tau^{-1/2})\\
&\le\operatorname{Tr}\sigma
E^*(\tau^{-1/2}Y^\dagger Y\tau^{-1/2})\\
&=\operatorname{Tr}\tau\tau^{-1/2}Y^\dagger Y\tau^{-1/2}
=\|Y\|_2^2.
\end{aligned}
\]
Hence \(\|E\|_{Q_0\to Q_0}\le1\), and the orthogonal projection yields \(\|E\Pi_\sigma\|_{Q_0\to Q_0}\le1\).

#### Explicit complex interpolation

Put \(r=\eta_{1/2}(E,\sigma)\). Assume initially \(r>0\). On the strip \(0\le\Re z\le1\), define the analytic operator family on Hilbert--Schmidt matrices
\[
F(z)(X)=\tau^{-z/4}
T\bigl(\sigma^{z/4}X\sigma^{1/2-z/4}\bigr)
\tau^{z/4-1/2}.
\]
All matrix powers are defined spectrally; finite dimensionality and faithfulness make \(F\) analytic and uniformly bounded on the strip. On a vertical boundary, the imaginary powers multiply \(F(0)\), respectively \(F(1)\), on the left and right by Hilbert--Schmidt unitaries. Therefore
\[
\|F(it)\|\le1,\qquad
\|F(1+it)\|=\sqrt r
\quad(t\in\mathbb R).
\]
Applying the scalar three-lines theorem to \(\langle Y,F(z)X\rangle\) for unit Hilbert--Schmidt vectors gives
\[
\|F(2\alpha)\|\le r^\alpha,
\qquad
\widehat\eta_\alpha(E,\sigma)\le r^{2\alpha}.
\]
The case \(r=0\) means \(E\Pi_\sigma=0\), so all coefficients vanish and can be handled directly. At \(\alpha=0\), the displayed upper bound is interpreted as the endpoint contraction bound; the tensorization theorem below uses only \(\alpha\ge1/3\).

#### Petz reverse and the lower comparison

Let
\[
R(Y)=\sigma^{1/2}E^*(\tau^{-1/2}Y\tau^{-1/2})\sigma^{1/2}.
\]
It is CPTP, satisfies \(R(\tau)=\sigma\), and is the adjoint of \(E\) for the midpoint metric. Hence on trace-zero tangent spaces:

- \(\eta_{1/2}(R,\tau)=r\).
- \(RE\) is a positive self-adjoint operator for the midpoint inner product with largest eigenvalue \(r\).
- It has a nonzero traceless Hermitian eigenvector with eigenvalue \(r\): a complex eigenvector can be decomposed into Hermitian and anti-Hermitian parts, at least one of which is nonzero and remains an eigenvector.

Evaluating \(RE\) on that eigenvector in **any** mean-alpha metric gives
\[
r^2\le\eta_\alpha(RE,\sigma)
\le\eta_\alpha(E,\sigma)\eta_\alpha(R,\tau)
\le\eta_\alpha(E,\sigma)r^{2\alpha}.
\]
Thus
\[
\boxed{\quad
r^{2(1-\alpha)}\le\eta_\alpha(E,\sigma)
\le\widehat\eta_\alpha(E,\sigma)\le r^{2\alpha}.
\quad}
\]
The lower inequality is independent of diagonalization of \(E\) in the alpha metric; it uses a genuine eigenvector of \(RE\), which avoids a nonnormality gap.

#### Product decomposition and theorem

The full complex matrix space has the \(Q_\alpha\)-orthogonal decomposition
\[
\mathbb C\sigma_i\oplus V_{\sigma_i}.
\]
Because the unsymmetrized norm factors exactly,
\[
Q_{\alpha,\sigma_1\otimes\sigma_2}
=Q_{\alpha,\sigma_1}\otimes Q_{\alpha,\sigma_2}
\]
as Hilbert-space forms. The trace-zero space on the product therefore decomposes orthogonally as
\[
(V_{\sigma_1}\otimes\mathbb C\sigma_2)
\oplus(\mathbb C\sigma_1\otimes V_{\sigma_2})
\oplus(V_{\sigma_1}\otimes V_{\sigma_2}).
\]
All three projections preserve Hermiticity. For a Hermitian product tangent, the first two components have respective exact squared contraction constants \(\eta_1,\eta_2\), where \(\eta_i=\eta_\alpha(E_i,\sigma_i)\). The third component lies in the complex tensor product of trace-zero spaces, so its squared contraction is at most
\[
\widehat\eta_\alpha(E_1,\sigma_1)
\widehat\eta_\alpha(E_2,\sigma_2)
\le(r_1r_2)^{2\alpha}
\le(\eta_1\eta_2)^{\alpha/(1-\alpha)}.
\]
If \(m=\max(\eta_1,\eta_2)\), then for \(1/3\le\alpha\le1/2\),
\[
(\eta_1\eta_2)^{\alpha/(1-\alpha)}
\le m^{2\alpha/(1-\alpha)}\le m,
\]
since \(0\le m\le1\) and \(2\alpha/(1-\alpha)\ge1\). Orthogonality is preserved at the output because each channel maps its reference to the corresponding output reference and preserves trace. It follows that the total squared contraction is at most \(m\). Embedding a maximizing one-factor tangent as \(H_1\otimes\sigma_2\) or \(\sigma_1\otimes H_2\) proves the reverse inequality.

Therefore, for every finite-dimensional CPTP pair and faithful references and outputs,
\[
\boxed{\eta_{\kappa_\alpha}(E_1\otimes E_2,\sigma_1\otimes\sigma_2)
=\max_i\eta_{\kappa_\alpha}(E_i,\sigma_i),
\qquad\alpha\in[1/3,1/2].}
\]
Induction gives any finite number of factors.


#### Quantitative product estimate outside the positive interval

The same proof, before its final exponent comparison, gives for every $0\lt \alpha\le1/2$:
$$\max\{a,b\}\le\eta_\alpha(E_1\otimes E_2,\sigma_1\otimes\sigma_2)
\le\max\{a,b,(ab)^{\alpha/(1-\alpha)}\},$$
where $a,b$ are the two local physical coefficients. This inequality is an upper bound, not an assertion that its correlation term is attainable simultaneously with the local lower comparisons.


### A.2. Reciprocal transfer by the ordinary Petz reverse

#### Setting

Let \(E:M_d\to M_e\) be CPTP, let \(\sigma>0\) be a density matrix, and assume \(\tau=E(\sigma)>0\). All spaces are finite dimensional. For \(\kappa\in\mathcal K\), put
\[
c_\kappa(a,b)=\frac{\kappa(a/b)}b,
\qquad
\Omega^\kappa_\sigma(E_{ij})=c_\kappa(s_i,s_j)E_{ij}
\]
in an eigenbasis \(\sigma=\operatorname{diag}(s_i)\). The real tangent space is
\[
\mathsf H_0(d)=\{H\in M_d:H=H^\dagger,\operatorname{Tr}H=0\},
\]
with inner product \(\langle H,K\rangle_{\kappa,\sigma}=\operatorname{Tr}H\Omega^\kappa_\sigma(K)\). The contraction coefficient is
\[
\eta_\kappa(E,\sigma)=\|E:\mathsf H_0(d)\to\mathsf H_0(e)\|_{\kappa,\sigma\to\kappa,\tau}^2.
\]
If a tangent space is zero-dimensional, use the convention that its induced contraction coefficient is zero.

Define
\[
\kappa^\dagger(x)=\frac1{x\kappa(x)}=\frac1{\kappa(x^{-1})},
\qquad
\Gamma_\sigma(X)=\sigma^{1/2}X\sigma^{1/2},
\]
and the ordinary Petz reverse
\[
R_{E,\sigma}=\Gamma_\sigma E^*\Gamma_\tau^{-1}.
\]
The Petz reverse is CPTP: complete positivity is immediate from the formula, while
\[
\operatorname{Tr}R(Y)
=\operatorname{Tr}\tau^{-1/2}Y\tau^{-1/2}E(\sigma)
=\operatorname{Tr}Y.
\]
Also \(R(\tau)=\sigma\).

#### Lemma 1: admissibility and involution

If \(\kappa\in\mathcal K\), then \(\kappa^\dagger\in\mathcal K\), and \((\kappa^\dagger)^\dagger=\kappa\).

**Proof.** Positivity and normalization are immediate. For positive definite matrices \(A\le B\), inversion gives \(A^{-1}\ge B^{-1}\). Since \(\kappa\) is operator monotone decreasing,
\[
\kappa(A^{-1})\le\kappa(B^{-1}).
\]
Inverting once more yields
\[
[\kappa(A^{-1})]^{-1}\ge[\kappa(B^{-1})]^{-1}.
\]
Spectral functional calculus identifies these two sides with \(\kappa^\dagger(A)\) and \(\kappa^\dagger(B)\), so \(\kappa^\dagger\) is operator monotone decreasing. The symmetry relation is
\[
x\kappa^\dagger(x)=\frac1{\kappa(x)}
=\kappa^\dagger(x^{-1}).
\]
Finally the pointwise formula gives the involution. \(\square\)

This is an elementary verification of HKPR's existing reciprocal operation, included to make the transfer proof self-contained.

#### Lemma 2: a real tangent-space isometry

Set
\[
U_\sigma=\Gamma_\sigma\Omega^\kappa_\sigma.
\]
Then \(U_\sigma\) restricts to a bijective real-linear isometry
\[
(\mathsf H_0(d),\langle\cdot,\cdot\rangle_{\kappa,\sigma})
\longrightarrow
(\mathsf H_0(d),\langle\cdot,\cdot\rangle_{\kappa^\dagger,\sigma}).
\]

**Proof.** In a \(\sigma\)-eigenbasis, \(U_\sigma\) multiplies matrix entry \((i,j)\) by
\[
u_{ij}=\sqrt{s_is_j}\,c_\kappa(s_i,s_j).
\]
These numbers are positive, real, symmetric in \(i,j\), and \(u_{ii}=1\). Thus \(U_\sigma\) is invertible and preserves Hermiticity and trace. Its inverse has the same preservation properties. Furthermore,
\[
c_{\kappa^\dagger}(a,b)
=\frac1{ab\,c_\kappa(a,b)}.
\]
Consequently
\[
u_{ij}^2c_{\kappa^\dagger}(s_i,s_j)=c_\kappa(s_i,s_j),
\]
which proves the norm equality entry by entry and the inner-product equality by real polarization. Equivalently,
\[
U_\sigma^*\Omega^{\kappa^\dagger}_\sigma U_\sigma
=\Omega^\kappa_\sigma.
\]
Here the star denotes the Hilbert--Schmidt adjoint. In fact \(U_\sigma\) is Hilbert--Schmidt self-adjoint because it is a real Schur multiplier in this basis. \(\square\)

#### Theorem: exact coefficient transfer

Under the assumptions above,
\[
\boxed{
\eta_\kappa(E,\sigma)
=\eta_{\kappa^\dagger}(R_{E,\sigma},\tau).
}
\]

**Proof.** The adjoint of \(E\) in the \(\kappa\)-weighted Hilbert spaces is
\[
E^{\sharp,\kappa}
=(\Omega^\kappa_\sigma)^{-1}E^*\Omega^\kappa_\tau.
\]
It preserves Hermiticity because each factor does. It preserves trace as well: using \((\Omega^\kappa_\sigma)^{-1}(I)=\sigma\), self-adjointness of the weighting maps, and \(\Omega^\kappa_\tau(\tau)=I\),
\[
\begin{aligned}
\operatorname{Tr}E^{\sharp,\kappa}(Y)
&=\operatorname{Tr}\sigma E^*(\Omega^\kappa_\tau Y)\\
&=\operatorname{Tr}\tau\Omega^\kappa_\tau(Y)
=\operatorname{Tr}Y.
\end{aligned}
\]
It therefore maps \(\mathsf H_0(e)\) to \(\mathsf H_0(d)\), and its restriction is the real Hilbert adjoint of the restriction of \(E\). Complete positivity of \(E^{\sharp,\kappa}\) is neither assumed nor needed.

The maps \(\Gamma_\sigma\) and \(\Omega^\kappa_\sigma\) commute, as do their inverses, because they are Schur multipliers in the same basis. Direct cancellation gives
\[
\begin{aligned}
U_\sigma E^{\sharp,\kappa}U_\tau^{-1}
&=\Gamma_\sigma\Omega^\kappa_\sigma
(\Omega^\kappa_\sigma)^{-1}E^*\Omega^\kappa_\tau
(\Omega^\kappa_\tau)^{-1}\Gamma_\tau^{-1}\\
&=\Gamma_\sigma E^*\Gamma_\tau^{-1}
=R_{E,\sigma}.
\end{aligned}
\]
By Lemma 2, the two \(U\)-maps are isometries between the respective real tangent spaces. Therefore
\[
\begin{aligned}
\eta_\kappa(E,\sigma)^{1/2}
&=\|E\|_{\kappa,\sigma\to\kappa,\tau}
=\|E^{\sharp,\kappa}\|_{\kappa,\tau\to\kappa,\sigma}\\
&=\|R_{E,\sigma}\|_{\kappa^\dagger,\tau\to\kappa^\dagger,\sigma}
=\eta_{\kappa^\dagger}(R_{E,\sigma},\tau)^{1/2}.
\end{aligned}
\]
Squaring proves the claim. Equality of a Hilbert-space operator norm and its adjoint norm holds for rectangular operators, so no equality of input and output dimensions is needed. \(\square\)

#### Corollary: tensorization is invariant under reciprocal duality

For product channels and product references,
\[
R_{E_1\otimes E_2,\sigma_1\otimes\sigma_2}
=R_{E_1,\sigma_1}\otimes R_{E_2,\sigma_2}.
\]
This follows directly from the tensor factorization of \(\Gamma\) and of the Hilbert--Schmidt adjoint. Consequently \(\kappa\) has universal fixed-reference SDPI tensorization if and only if \(\kappa^\dagger\) does. Indeed, apply the coefficient identity to the product and to the two factors, then use tensorization for the reversed channels. The reverse implication follows by the involution.

The correspondence is physical in both directions: the Petz reverse of \((R_{E,\sigma},\tau)\) is \(E\). Explicitly,
\[
\Gamma_\tau R_{E,\sigma}^*\Gamma_\sigma^{-1}=E.
\]
Thus every counterexample for one kernel produces an actual CPTP counterexample for its reciprocal dual with exactly the same one-factor and product coefficients. In particular the known endpoint pair
\[
\frac{1+x^{-1}}2
\quad\longleftrightarrow\quad
\frac2{1+x}
\]
is covered, as is the prior-art Heinz/mean-alpha pairing
\[
\frac{x^{-\alpha}+x^{\alpha-1}}2
\quad\longleftrightarrow\quad
\frac2{x^\alpha+x^{1-\alpha}}.
\]


### A.3. Probability-mixture classes and exact fixed-midpoint envelopes

#### 2. The probability-mixture class

Let \(0\lt a_0\le1/2\), and let \(\mu\) be a Borel probability measure supported on \([a_0,1/2]\). Define
\[
\kappa_\mu(x)=\int_{[a_0,1/2]}\kappa_\alpha(x)\,d\mu(\alpha).
\tag{2.1}
\]
The main positive result will use \(a_0\ge1/3\).

##### Lemma 2.1: admissibility and the precise quadratic representation

The function \(\kappa_\mu\) belongs to \(\mathcal K\). For every faithful state \(\sigma\) and Hermitian \(H\),
\[
q_{\kappa_\mu,\sigma}(H)
=\int Q_{\alpha,\sigma}(H)\,d\mu(\alpha).
\tag{2.2}
\]

**Proof.** Each \(\kappa_\alpha\) is positive, normalized at one, symmetric in the sense \(x\kappa_\alpha(x)=\kappa_\alpha(x^{-1})\), and operator monotone decreasing. These properties pass to a probability integral. For the operator-order assertion, if \(A\le B\) are positive definite matrices, integrate \(\kappa_\alpha(A)\ge\kappa_\alpha(B)\); finite-dimensional spectral functional calculus commutes with the scalar integral. The metric operator depends linearly on \(\kappa\), giving (2.2). All integrands are continuous in \(\alpha\) on a compact interval and finite because \(\sigma\) is faithful. \(\square\)

##### Lemma 2.2: common midpoint comparison for mixtures

For every channel and faithful input/output pair, with \(r=\eta_{1/2}(E,\sigma)\),
\[
\boxed{\quad
r^{2(1-a_0)}\le\eta_{\kappa_\mu}(E,\sigma)\le r^{2a_0}.
\quad}
\tag{2.3}
\]

**Proof.** For a Hermitian trace-zero \(H\), the comparison lemma gives
\[
Q_{\alpha,\tau}(EH)
\le r^{2\alpha}Q_{\alpha,\sigma}(H)
\le r^{2a_0}Q_{\alpha,\sigma}(H),
\]
because \(r\in[0,1]\) and \(\alpha\ge a_0\). Integrating proves the upper bound. Apply this upper bound to the Petz reverse \(R\), whose midpoint coefficient is also \(r\). The Hermitian trace-zero eigenvector of \(RE\) with eigenvalue \(r\) can be evaluated in the mixture metric, so
\[
r^2\le\eta_{\kappa_\mu}(RE,\sigma)
\le\eta_{\kappa_\mu}(E,\sigma)\eta_{\kappa_\mu}(R,\tau)
\le\eta_{\kappa_\mu}(E,\sigma)r^{2a_0}.
\]
For \(r>0\), division gives the lower bound. The case \(r=0\) was handled above. \(\square\)

##### Theorem 2.3: mixture product bound and universal tensorization

Let \(E_i\) be finite-dimensional CPTP maps with faithful reference states \(\sigma_i\) and faithful output states \(\tau_i=E_i\sigma_i\). Put
\[
b_i=\eta_{\kappa_\mu}(E_i,\sigma_i).
\]
Then
\[
\max\{b_1,b_2\}
\le\eta_{\kappa_\mu}(E_1\otimes E_2,\sigma_1\otimes\sigma_2)
\le\max\left\{b_1,b_2,(b_1b_2)^{a_0/(1-a_0)}\right\}.
\tag{2.4}
\]
In particular, if \(a_0\ge1/3\),
\[
\boxed{\quad
\eta_{\kappa_\mu}(E_1\otimes E_2,\sigma_1\otimes\sigma_2)
=\max\{b_1,b_2\}.
\quad}
\tag{2.5}
\]
The same identity holds for every finite number of factors.

**Proof.** Let \(V_i=\{X:\operatorname{Tr}X=0\}\) as a complex vector space. For each \(\alpha\),
\[
M_{d_i}=\mathbb C\sigma_i\oplus V_i
\]
is an orthogonal decomposition in \(Q_{\alpha,\sigma_i}\). The unsymmetrized power metric factors:
\[
Q_{\alpha,\sigma_1\otimes\sigma_2}
=Q_{\alpha,\sigma_1}\otimes Q_{\alpha,\sigma_2}.
\tag{2.6}
\]
For a Hermitian trace-zero \(H\) on the product, set
\[
A=\operatorname{Tr}_2H,\quad B=\operatorname{Tr}_1H,\quad
C=H-A\otimes\sigma_2-\sigma_1\otimes B.
\]
The three summands are Hermitian; \(A,B\) are trace zero and both partial traces of \(C\) vanish. Thus \(C\in V_1\otimes V_2\). They are mutually orthogonal in every \(Q_\alpha\), hence also in the integrated mixture metric. The channels map these three subspaces to the corresponding three orthogonal output subspaces.

The first two components have exact squared contraction bounds \(b_1,b_2\). For the third, write \(r_i=\eta_{1/2}(E_i,\sigma_i)\). The complex tensor-product operator norm and the comparison lemma imply, for each \(\alpha\),
\[
\begin{aligned}
Q_{\alpha,\tau_1\otimes\tau_2}((E_1\otimes E_2)C)
&\le\widehat\eta_\alpha(E_1,\sigma_1)
\widehat\eta_\alpha(E_2,\sigma_2)
Q_{\alpha,\sigma_1\otimes\sigma_2}(C)\\
&\le(r_1r_2)^{2\alpha}
Q_{\alpha,\sigma_1\otimes\sigma_2}(C)\\
&\le(r_1r_2)^{2a_0}
Q_{\alpha,\sigma_1\otimes\sigma_2}(C).
\end{aligned}
\tag{2.7}
\]
Integrating gives the same bound for \(q_{\kappa_\mu}\). The integration uses the **same** \(\alpha\) on the two tensor factors:
\[
q_{\kappa_\mu,\sigma_1\otimes\sigma_2}(C)
=\int(Q_{\alpha,\sigma_1}\otimes Q_{\alpha,\sigma_2})(C)\,d\mu(\alpha).
\tag{2.8}
\]
It does **not** replace this by the tensor product of the two integrated forms. Such a replacement would generally be false and is not used.

By (2.3), \(r_i^{2(1-a_0)}\le b_i\), hence
\[
(r_1r_2)^{2a_0}\le(b_1b_2)^{a_0/(1-a_0)}.
\tag{2.9}
\]
Orthogonality yields the upper bound in (2.4). Its lower bound follows by embedding a one-factor Hermitian maximizer as \(A\otimes\sigma_2\) or \(\sigma_1\otimes B\). If \(m=\max(b_1,b_2)\) and \(a_0\ge1/3\), then
\[
(b_1b_2)^{a_0/(1-a_0)}
\le m^{2a_0/(1-a_0)}\le m,
\]
which proves (2.5). Induction proves the finite-product statement. \(\square\)

#### 3. Reciprocal-dual positive class

For an admissible kernel, define the existing reciprocal operation
\[
\kappa^\dagger(x)=\frac1{x\kappa(x)}.
\]
The independently proved real tangent-space transfer lemma is
\[
\eta_\kappa(E,\sigma)
=\eta_{\kappa^\dagger}(R_{E,\sigma},E\sigma).
\tag{3.1}
\]
It uses the isometry \(U_\sigma=\Gamma_\sigma\Omega^\kappa_\sigma\), which preserves Hermiticity and trace, and satisfies
\[
U_\sigma E^{\sharp,\kappa}U_\tau^{-1}
=\Gamma_\sigma E^*\Gamma_\tau^{-1}=R_{E,\sigma}.
\]
No identification of the unsymmetrized complex \(Q_\alpha\) norm with the symmetric complex \(\kappa\)-norm is involved. The admissibility and isometry proofs are given in the preceding reciprocal-transfer section.

##### Corollary 3.1

Every kernel
\[
\kappa_\mu^\dagger(x)
=\frac1{x\int\kappa_\alpha(x)\,d\mu(\alpha)},
\qquad\operatorname{supp}\mu\subseteq[1/3,1/2],
\tag{3.2}
\]
has universal fixed-reference tensorization. The common midpoint comparisons (2.3) and the product bound (2.4) also hold for \(\kappa_\mu^\dagger\).

**Proof.** The Petz reverse of a product pair is the product of the individual Petz reverses, and each reverse has the same midpoint coefficient as its forward channel. Apply (3.1) to the product and factors, then apply Theorem 2.3 and Lemma 2.2 to the reversed channels. \(\square\)

This is the reciprocal **of the mixture**; it is generally not the mixture of the reciprocal kernels.

#### 4. Explicit continuous example

Take the uniform probability distribution on \([1/3,1/2]\), with density six. Direct integration gives, for \(x\ne1\),
\[
\boxed{\quad
\overline\kappa(x)
=6\int_{1/3}^{1/2}\frac{x^{-\alpha}+x^{\alpha-1}}2\,d\alpha
=\frac{3(x^{-1/3}-x^{-2/3})}{\log x}.
\quad}
\tag{4.1}
\]
The continuous value at \(x=1\) is one. Its reciprocal dual is
\[
\boxed{\quad
\overline\kappa^\dagger(x)
=\frac{\log x}{3(x^{2/3}-x^{1/3})},\qquad
\overline\kappa^\dagger(1)=1.
\quad}
\tag{4.2}
\]
Both have universal fixed-reference tensorization by Theorem 2.3 and Corollary 3.1.

In logarithmic coordinates,
\[
\overline h(t)=e^{t/2}\overline\kappa(e^t)
=\frac{6\sinh(t/6)}t,\qquad
\overline h^\dagger(t)=\frac{t}{6\sinh(t/6)},
\tag{4.3}
\]
with continuous value one at zero. These formulas also make normalization and reciprocal pairing transparent. The claim is a tensorization property of these explicit kernels, not a claim that their scalar formulas were previously unknown.

#### 5. Physical channels with a prescribed midpoint coefficient

Fix \(r\in(0,1)\) and \(t\in\mathbb R\). Put
\[
p_t=\frac{e^t}{1+e^t},\quad q_t=\frac1{1+e^t},\quad
Z_t=p_t+r^2q_t,\quad \lambda_t=\frac{r^2}{Z_t},\quad
\Delta=-2\log r>0.
\tag{5.1}
\]
Because \(r^2\lt Z_t\lt 1\), the number \(\lambda_t\) belongs to \((r^2,1)\). Let \(E_t\) be the amplitude-damping CPTP map with Kraus operators
\[
K_{0,t}=\begin{pmatrix}1&0\\0&\sqrt{\lambda_t}\end{pmatrix},\qquad
K_{1,t}=\sqrt{1-\lambda_t}\,|0\rangle\langle1|.
\tag{5.2}
\]
For the faithful reference \(\sigma_t=\operatorname{diag}(p_t,q_t)\), its faithful output is
\[
\tau_t=E_t(\sigma_t)
=\operatorname{diag}\left(\frac{p_t}{Z_t},\frac{r^2q_t}{Z_t}\right).
\tag{5.3}
\]
Thus the log-odds shift is exactly
\[
\log\frac{p_t'}{q_t'}=t+\Delta.
\tag{5.4}
\]
The diagonal trace-zero squared contraction is \(r^2\), and the midpoint coherence squared contraction is \(r\). Therefore
\[
\boxed{\eta_{1/2}(E_t,\sigma_t)=r.}
\tag{5.5}
\]

The ordinary Petz reverse \(R_t=R_{E_t,\sigma_t}\) has the explicit Kraus operators
\[
L_{0,t}=\begin{pmatrix}\sqrt{Z_t}&0\\0&1\end{pmatrix},\qquad
L_{1,t}=\sqrt{1-Z_t}\,|1\rangle\langle0|.
\tag{5.6}
\]
For example, \(L_{j,t}=\sigma_t^{1/2}K_{j,t}^\dagger\tau_t^{-1/2}\). These Kraus operators satisfy \(\sum_jL_{j,t}^\dagger L_{j,t}=I\), and \(R_t(\tau_t)=\sigma_t\). Its diagonal and midpoint coherence contractions are again \(r^2\) and \(r\), so
\[
\boxed{\eta_{1/2}(R_t,\tau_t)=r.}
\tag{5.7}
\]
Every channel and reference in these sequences is finite dimensional and faithful; no singular reference is used at any finite \(t\).

#### 6. Exact mean-alpha coefficients, including the complex norm

Let \(0\le\alpha\le1/2\) and \(\beta=1/2-\alpha\). In the complex trace-zero space, the diagonal direction and the matrix units \(E_{01},E_{10}\) are mutually orthogonal for \(Q_\alpha\). Their squared contraction factors for \(E_t\) are respectively
\[
r^2,\qquad r^{2\alpha},\qquad r^{2(1-\alpha)}.
\tag{6.1}
\]
For example, the \(E_{01}\) factor is
\[
\lambda_t
\left(\frac{p_t'}{p_t}\right)^{-\alpha}
\left(\frac{q_t'}{q_t}\right)^{\alpha-1}
=\lambda_t Z_t r^{2\alpha-2}=r^{2\alpha}.
\]
For \(R_t\), the two coherence factors in (6.1) are exchanged. Hence the complex interpolation upper bound is attained exactly:
\[
\boxed{\widehat\eta_\alpha(E_t,\sigma_t)
=\widehat\eta_\alpha(R_t,\tau_t)=r^{2\alpha}.}
\tag{6.2}
\]

On the Hermitian trace-zero space, both real and imaginary coherences have the symmetric factor
\[
F_\alpha(t)=r\frac{\cosh(\beta(t+\Delta))}{\cosh(\beta t)}
\tag{6.3}
\]
for \(E_t\), while the reverse has
\[
G_\alpha(t)=r\frac{\cosh(\beta t)}{\cosh(\beta(t+\Delta))}
=\frac{r^2}{F_\alpha(t)}.
\tag{6.4}
\]
The elementary inequality
\[
e^{-\beta\Delta}\le
\frac{\cosh(\beta(t+\Delta))}{\cosh(\beta t)}
\le e^{\beta\Delta}
\]
shows both factors are at least \(r^{2(1-\alpha)}\ge r^2\). Thus these are the **actual single-channel maxima**, not merely coherence lower bounds:
\[
\boxed{\eta_\alpha(E_t,\sigma_t)=F_\alpha(t),\qquad
\eta_\alpha(R_t,\tau_t)=G_\alpha(t).}
\tag{6.5}
\]

For \(\alpha\lt 1/2\), \(F_\alpha(t)\) is strictly increasing in \(t\), as follows from
\[
F_\alpha(t)=r\bigl[\cosh(\beta\Delta)
+\tanh(\beta t)\sinh(\beta\Delta)\bigr].
\tag{6.6}
\]
In particular, as \(t\to+\infty\),
\[
F_\alpha(t)\longrightarrow r^{2\alpha},\qquad
G_\alpha(t)\longrightarrow r^{2(1-\alpha)}.
\tag{6.7}
\]

##### Exact convergence errors

Let \(u=e^{-2\beta t}\) and \(c=r^{4\beta}\). Then
\[
F_\alpha(t)=r^{2\alpha}\frac{1+cu}{1+u},\qquad
G_\alpha(t)=r^{2(1-\alpha)}\frac{1+u}{1+cu},
\tag{6.8}
\]
so
\[
r^{2\alpha}-F_\alpha(t)
=r^{2\alpha}(1-c)\frac{u}{1+u},
\tag{6.9}
\]
\[
G_\alpha(t)-r^{2(1-\alpha)}
=r^{2(1-\alpha)}(1-c)\frac{u}{1+cu}.
\tag{6.10}
\]
For fixed \(r\) and \(\alpha\lt 1/2\), the approach is therefore exponential at rate \(e^{-(1-2\alpha)t}\). At \(\alpha=1/2\), both coefficients equal \(r\) identically for every \(t\).

#### 7. Exact fixed-midpoint extremal envelopes

##### Theorem 7.1

Fix \(r\in(0,1)\) and \(0\le\alpha\le1/2\). Over all finite-dimensional CPTP maps \(E\) and faithful references \(\sigma,E\sigma\) satisfying \(\eta_{1/2}(E,\sigma)=r\),
\[
\boxed{
\inf\eta_\alpha(E,\sigma)=r^{2(1-\alpha)},\qquad
\sup\eta_\alpha(E,\sigma)=r^{2\alpha}.
}
\tag{7.1}
\]
The supremum and infimum are both approached by the qubit families in the subsection “Physical channels with a prescribed midpoint coefficient”. Moreover,
\[
\sup\widehat\eta_\alpha(E,\sigma)=r^{2\alpha},
\tag{7.2}
\]
and this complex supremum is attained by every \((E_t,\sigma_t)\) in that family.

**Proof.** The universal comparison lemma supplies the lower and upper envelopes. Equations (5.5), (5.7), and (6.7) give sequences with exactly the prescribed midpoint coefficient approaching each envelope. Equation (6.2) gives exact complex attainment. \(\square\)

Consequently neither exponent in the comparison lemma can be strengthened uniformly: an upper exponent larger than \(2\alpha\), or a lower exponent smaller than \(2(1-\alpha)\), would contradict (7.1) at any fixed \(0\lt r\lt 1\). This is a statement about the two **individual one-channel bounds**. It gives no assertion that the correlation-sector product estimate and both local comparisons attain equality in the same configuration. In particular it does not prove the universal tensorization cutoff is \(1/3\).

#### 8. Exact envelopes for a fixed mixture: essential support

This subsection proves, rather than assumes, when the mixture comparison exponents are optimal. Let
\[
a_*:=\operatorname*{ess\,inf}_{\alpha\sim\mu}\alpha,
\qquad b_*:=1/2-a_*.
\]
The essential infimum refers to the fixed measure \(\mu\); an arbitrarily chosen lower bound \(a_0\lt a_*\) does not give sharp exponents.

For the logarithmic kernel of the mixture,
\[
H_\mu(t)=e^{t/2}\kappa_\mu(e^t)
=\int\cosh((1/2-\alpha)t)\,d\mu(\alpha).
\tag{8.1}
\]
The same qubit block calculation gives the exact coefficients
\[
\eta_{\kappa_\mu}(E_t,\sigma_t)
=r\frac{H_\mu(t+\Delta)}{H_\mu(t)},\qquad
\eta_{\kappa_\mu}(R_t,\tau_t)
=r\frac{H_\mu(t)}{H_\mu(t+\Delta)}.
\tag{8.2}
\]
To verify they dominate the diagonal value \(r^2\), use
\(e^{-b_*\Delta}\le H_\mu(t+\Delta)/H_\mu(t)\le e^{b_*\Delta}\); both factors in (8.2) are at least \(r^{1+2b_*}=r^{2(1-a_*)}\ge r^2\).

##### Lemma 8.1: fixed-shift asymptotics of the mixture

For every fixed \(\Delta>0\),
\[
\lim_{t\to+\infty}\frac{H_\mu(t+\Delta)}{H_\mu(t)}
=e^{b_*\Delta}.
\tag{8.3}
\]

**Proof.** Push \(\mu\) forward under \(\beta=1/2-\alpha\), obtaining a probability measure \(\nu\) on \([0,b_*]\) with essential supremum \(b_*\). If \(b_*=0\), the claim is immediate. Otherwise introduce the tilted probability measure
\[
d\nu_t(\beta)=\frac{\cosh(\beta t)}{H_\mu(t)}d\nu(\beta).
\]
For \(0\lt \varepsilon\lt b_*\), the set \([b_*-\varepsilon/2,b_*]\) has mass \(m_\varepsilon>0\). For \(t\ge0\),
\[
\nu_t([0,b_*-\varepsilon])
\le\frac{2}{m_\varepsilon}e^{-\varepsilon t/2}\longrightarrow0.
\tag{8.4}
\]
Thus \(\nu_t\) concentrates at \(b_*\). The ratio in (8.3) equals
\[
\int\frac{\cosh(\beta(t+\Delta))}{\cosh(\beta t)}\,d\nu_t(\beta).
\]
The integrand is bounded by \(e^{b_*\Delta}\), and on any neighborhood \([b_*-\varepsilon,b_*]\) with \(\varepsilon\lt b_*\), it converges uniformly to \(e^{\beta\Delta}\). Combining this uniform convergence, (8.4), and continuity of \(e^{\beta\Delta}\), then letting \(\varepsilon\downarrow0\), proves (8.3). \(\square\)

##### Corollary 8.2

For a fixed mixture \(\mu\) with \(a_*>0\), the exact fixed-midpoint envelopes are
\[
\boxed{
\inf_{\eta_{1/2}=r}\eta_{\kappa_\mu}=r^{2(1-a_*)},\qquad
\sup_{\eta_{1/2}=r}\eta_{\kappa_\mu}=r^{2a_*}.
}
\tag{8.5}
\]
The same envelopes hold for its reciprocal dual. Indeed, (2.3) with \(a_0=a_*\) supplies the bounds, and (8.2)--(8.3) supply physical qubit sequences approaching them. Reciprocal-Petz transfer exchanges the forward and reverse sequences for the dual kernel.

For the explicit uniform mixture, \(a_*=1/3\), so these envelopes are \(r^{4/3}\) and \(r^{2/3}\). More quantitatively, for \(t>0\),
\[
\eta_{\overline\kappa}(E_t,\sigma_t)
=r^{2/3}\frac{t}{t+\Delta}
\frac{1-e^{-(t+\Delta)/3}}{1-e^{-t/3}},
\tag{8.6}
\]
and the reverse coefficient is \(r^2\) divided by (8.6). The continuous mixture approaches its upper and lower envelopes at order \(1/t\); this slower rate is compatible with the exponential rates for a single atom because the continuum has weight arbitrarily close to, but no atom at, its extremal exponent.


### A.4. Complete product spectrum for phase-covariant qubit channels

This section gives the complete generalized spectrum for a specified physical qubit channel family, for any admissible kernel.

#### Definitions

Let \(\kappa\in\mathcal K\), and put
\[
c_\kappa(u,v)=v^{-1}\kappa(u/v),\qquad
h(t)=e^{t/2}\kappa(e^t).
\]
Thus \(c_\kappa(u,v)=c_\kappa(v,u)\), \(c_\kappa(ru,rv)=r^{-1}c_\kappa(u,v)\), and \(h\) is even. For a faithful diagonal state \(\sigma=\operatorname{diag}(s_x)\), write
\[
\|H\|_{\kappa,\sigma}^2=\sum_{x,y}c_\kappa(s_x,s_y)|H_{xy}|^2.
\]
The fixed-reference contraction coefficient is the squared induced norm on the real vector space of traceless Hermitian matrices. This tangent-space characterization is prior art (Cao--Lu 2019, Lemma 10).

For each \(i=1,\dots,n\), assume a qubit CPTP map \(E_i\) acts as
\[
E_i(\operatorname{diag}v)=\operatorname{diag}(M_iv),\qquad
E_i(|0\rangle\langle1|)=z_i|0\rangle\langle1|,
\]
where \(M_i\) is a column-stochastic matrix. Hermiticity gives the conjugate action on \(|1\rangle\langle0|\). Let
\[
\sigma_i=\operatorname{diag}(p_i,q_i),\quad
E_i(\sigma_i)=\operatorname{diag}(p_i',q_i'),\quad
p_i,q_i,p_i',q_i'>0,
\]
and define
\[
t_i=\log(p_i/q_i),\quad t_i'=\log(p_i'/q_i'),\quad
a_i=|z_i|^2\sqrt{\frac{p_iq_i}{p_i'q_i'}},\quad
d_i=(M_{i,00}-M_{i,01})^2\frac{p_iq_i}{p_i'q_i'}.
\]
Both \(d_i\) and \(a_i\) belong to \([0,1]\): \(d_i\) is the binary classical chi-square coefficient; \(a_i\) is the offdiagonal Rayleigh quotient for the geometric kernel \(x^{-1/2}\), hence is bounded by metric data processing.

#### Theorem: full generalized spectrum

For a nonempty subset \(S\subseteq[n]\), let \(C=[n]\setminus S\). Choose \(\varepsilon\in\{-1,1\}^S\), identifying \(\varepsilon\) and \(-\varepsilon\). Define
\[
r_{S,\varepsilon}
=\left(\prod_{i\in S}a_i\right)
\frac{h(\sum_{i\in S}\varepsilon_it_i')}
{h(\sum_{i\in S}\varepsilon_it_i)}.
\]
The generalized spectrum of the output quadratic form relative to the input quadratic form on traceless Hermitian matrices is the following multiset:

1. In the diagonal sector: \(\prod_{j\in J}d_j\) for every nonempty \(J\subseteq[n]\), each once.
2. For each nonempty \(S\), each orientation \(\varepsilon\) modulo global sign, and each \(J\subseteq C\):
   \[
   r_{S,\varepsilon}\prod_{j\in J}d_j,
   \]
   each twice, for real and imaginary coherence.

Repeated numerical eigenvalues retain the indicated multiplicities. In particular,
\[
\eta_\kappa\!\left(\bigotimes_iE_i,\bigotimes_i\sigma_i\right)
=\max\left\{\max_i d_i,
\max_{\varnothing\ne S\subseteq[n],\,\varepsilon\in\{-1,1\}^S}
r_{S,\varepsilon}\right\}.
\]

##### Proof

**Binary classical block.** Let \(s_i=(p_i,q_i)^T\) and \(s_i'=M_is_i\). The input and output Pearson quadratic forms are \(v^TD_{s_i}^{-1}v\) and \(v^TM_i^TD_{s_i'}^{-1}M_iv\). The direction \(s_i\) has generalized eigenvalue one. Its input-metric orthogonal complement is \(\{v:\boldsymbol1^Tv=0\}\), which is also orthogonal to the output reference after applying \(M_i\). On this one-dimensional complement, \(v=(u,-u)^T\) gives the generalized eigenvalue \(d_i\). Tensoring these weighted classical matrices yields the eigenvalues \(\prod_{j\in J}d_j\); the empty subset is precisely the reference direction and is removed by the trace-zero constraint.

**Offdiagonal blocks.** Fix nonempty \(S\) and an orientation \(\varepsilon\) modulo global sign. Let \(u_i=0,v_i=1\) when \(\varepsilon_i=1\), and \(u_i=1,v_i=0\) when \(\varepsilon_i=-1\). A Hermitian matrix supported on this coherence block is
\[
H(w)=\sum_{x\in\{0,1\}^{C}}
\bigl[w_x|u_S,x\rangle\langle v_S,x|
+\overline{w_x}|v_S,x\rangle\langle u_S,x|\bigr],
\qquad w\in\mathbb C^{2^{|C|}}.
\]
It is automatically traceless. Put
\[
A=\prod_{i\in S}s_i(u_i),\quad B=\prod_{i\in S}s_i(v_i),\quad
s_C(x)=\prod_{j\in C}s_j(x_j).
\]
By homogeneity of \(c_\kappa\),
\[
\|H(w)\|_{\kappa,\otimes\sigma_i}^2
=2c_\kappa(A,B)\sum_x\frac{|w_x|^2}{s_C(x)}.
\]
The channel sends \(w\) to
\[
Z\left(\bigotimes_{j\in C}M_j\right)w,\qquad
Z=\prod_{i\in S}\begin{cases}z_i,&\varepsilon_i=1,\\\overline{z_i},&\varepsilon_i=-1.\end{cases}
\]
The output metric has the same expression with \(A',B',s_C'\). Consequently its generalized spectrum on this block is
\[
|Z|^2\frac{c_\kappa(A',B')}{c_\kappa(A,B)}
\prod_{j\in J}d_j,
\qquad J\subseteq C,
\]
each twice. Multiplication by the complex scalar \(Z\) merely rotates and scales the real and imaginary copies, so its phase cannot affect the spectrum. Since \(AB=\prod_{i\in S}p_iq_i\) and \(\log(A/B)=\sum_{i\in S}\varepsilon_it_i\), the prefactor equals \(r_{S,\varepsilon}\).

**Completeness.** Blocks are mutually orthogonal for both quadratic forms because they have disjoint matrix-entry support, and the channel preserves each support. For fixed \(S\ne\varnothing\), the total real dimension is
\[
2^{|S|-1}\cdot2\cdot2^{n-|S|}=2^n.
\]
Summing over nonempty \(S\) gives \(4^n-2^n\). Adding the diagonal trace-zero dimension \(2^n-1\) gives \(4^n-1\), exactly the entire real tangent-space dimension. Thus no generalized eigenvalues are omitted. Taking the maximum and using \(0\le d_j\le1\) proves the coefficient formula. \(\square\)

#### Identical factors

If all factors are identical, write \(a,d,t,t'\). For \(n=1\),
\[
\eta_\kappa(E,\sigma)=\max\{d,a h(t')/h(t)\}.
\]
For \(n\ge2\),
\[
\eta_\kappa(E^{\otimes n},\sigma^{\otimes n})
=\max\left\{d,a^2,\max_{1\le k\le n}a^k\frac{h(kt')}{h(kt)}\right\}.
\]
Indeed, a block with \(|S|=k\) and signed sum \(m=|\sum_{i\in S}\varepsilon_i|\) contributes \(a^kh(mt')/h(mt)\). For \(m\ge1\), parity forces \(k\ge m\), and \(a\le1\) shows this is dominated by the all-aligned block of size \(m\). For \(m=0\), the smallest admissible size is two and the largest value is \(a^2\). This argument also covers \(a=0\) without cancellation.

#### Amplitude damping specialization

Let \(\delta=1-\gamma\), \(M=\left(\begin{smallmatrix}1&\gamma\\0&\delta\end{smallmatrix}\right)\), and \(z=\sqrt\delta\). Then \(p'=p+\gamma q\), \(q'=\delta q\),
\[
a=\sqrt{\frac{\delta p}{p'}},\qquad d=\frac{\delta p}{p'}=a^2.
\]
Hence, for every \(n\ge1\),
\[
\eta_\kappa(E_\gamma^{\otimes n},\sigma^{\otimes n})
=\max\left\{d,\max_{1\le k\le n}d^{k/2}\frac{h(kt')}{h(kt)}\right\}.
\]
For \(\kappa(x)=(x^{-\alpha}+x^{\alpha-1})/2\), one has \(h(t)=\cosh((1/2-\alpha)t)\), giving the exact finite-copy coefficient for the entire mean-alpha family. This is stronger than a lower-bound witness, but is confined to the specified channel family.


### A.5. The sharp identical-amplitude-damping threshold

This component concerns the identical-amplitude-damping family. The established
midpoint theorem and Cao's endpoint construction are prior work. The proof below
establishes the restricted-family threshold; the earlier public result in Appendix B.2 and its scalar reformulation in
Theorem Q3 cover all heterogeneous phase-covariant qubit products.

#### 1. Parameters and the local spectrum

Let

\[
 \sigma_t=\operatorname{diag}(p,q),\qquad
 p=\frac{e^t}{1+e^t},\quad q=\frac1{1+e^t},\quad t\in\mathbb R.
\]

Amplitude damping with parameter \(0\lt \gamma\lt 1\) has Kraus matrices
\(K_0=\operatorname{diag}(1,\sqrt{1-\gamma})\) and
\(K_1=\sqrt\gamma\,|0\rangle\langle1|\). Its output is
\(\sigma_{t'}\), where

\[
q'=(1-\gamma)q,\qquad p'=1-q',\qquad t'>t.
\]

Conversely every finite real pair \(t\lt t'\) is realized by
\(\gamma=1-(1+e^t)/(1+e^{t'})\), so all references and outputs remain faithful.

For \(\alpha\in[0,1/2]\), put \(\beta=1/2-\alpha\). The metric weight is

\[
w_\alpha(a,b)=\frac{\kappa_\alpha(a/b)}{b}
 =(ab)^{-1/2}\cosh\!\left(\beta\log\frac ab\right).
\]

Write \(\Delta=t'-t>0\) and \(a=e^{-\Delta/2}\). The local diagonal
eigenvalue and the two equal transverse eigenvalues are

\[
d=(1-\gamma)^2\frac{pq}{p'q'}=e^{-\Delta}=a^2,
\qquad
r_1=(1-\gamma)\frac{w_\alpha(p',q')}{w_\alpha(p,q)}
=a\frac{\cosh(\beta t')}{\cosh(\beta t)}.
\]

Because \(|(\log\cosh(\beta x))'|\le\beta\le1/2\),
\(\log r_1\ge-\Delta\), hence \(r_1\ge d\). This proves the local SDPI
coefficient is exactly \(r_1\), including negative \(t\), zero \(t\),
and intervals crossing zero. Also \(r_1\le1\).

#### 2. Tensor sectors and the complete coefficient for n identical factors

Fix \(n\ge1\). Matrix units of a tensor product split according to the set
of positions where the row and column labels differ, and to their ordered
orientation in those positions. Let \(k\) be the number of differing
positions. Their orientations sum to an integer \(m\) with
\(|m|\le k\) and \(m\equiv k\pmod 2\).

For \(k\ge1\), amplitude damping multiplies all those coherent positions by
\((\sqrt{1-\gamma})^k\), and acts on the remaining diagonal positions by the
ordinary two-state stochastic transition. The product reference metric on
this sector factors as a scalar weight times the classical inverse-probability
metric on the spectator coordinates. Therefore the largest generalized
eigenvalue in the sector is

\[
r_{k,m}=a^k\frac{\cosh(\beta m t')}{\cosh(\beta m t)}.
\tag{1}
\]

More fully, the spectator eigenvalues multiply (1) by \(d^j\),
\(0\le j\le n-k\). The top spectator eigenvalue is one, attained by its
reference probability vector. A coherent sector and its transpose pair into
real and imaginary Hermitian sectors with the same eigenvalues; all such
matrices are traceless. Thus the maximum in (1) is attained by an admissible
Hermitian tangent, not only by a non-Hermitian matrix unit.

The purely diagonal sector is classical. Its nonconstant eigenvalues are
\(d^j\), \(1\le j\le n\), and its largest traceless value is \(d\).
No matrix-unit sector is omitted: each pair of binary words either agrees
everywhere, or has a unique nonempty difference set and orientation.

Set

\[
r_k=a^k\frac{\cosh(k\beta t')}{\cosh(k\beta t)}.
\tag{2}
\]

If \(|t'|\ge|t|\), the ratio \(\cosh(x|t'|)/\cosh(x|t|)\)
is nondecreasing for \(x\ge0\). To see this, differentiate its logarithm
and use that \(y\mapsto y\tanh(xy)\) is nondecreasing on \(y\ge0\).
Hence \(r_{k,m}\le r_k\).

If \(|t'|\lt |t|\), every ratio in (1) is at most one. Consequently every
\(k\ge2\) sector is at most \(a^k\le a^2=d\le r_1\); the \(k=1\)
sectors equal \(r_1\). This covers the entire negative-t and sign-crossing
range, including the possible balanced orientations \(m=0\).

It follows in both cases that

\[
\boxed{\eta_{\kappa_\alpha}(E_\gamma^{\otimes n},\sigma_t^{\otimes n})
 =\max_{1\le k\le n} r_k.}
\tag{3}
\]

For example, the value \(r_k\) is realized in the k coherent positions by
\(|0^k\rangle\langle1^k|+|1^k\rangle\langle0^k|\), tensored with reference
states in all other positions. Equation (3) describes this channel family
only. It does not assert the same formula for arbitrary kernel functions or
arbitrary channels.

#### 3. A one-variable criterion for activation of coherence order k

For \(k\ge2\), comparison with the local coefficient is

\[
\frac{r_k}{r_1}
=\frac{F_{k,\beta}(t')}{F_{k,\beta}(t)},\qquad
F_{k,\beta}(t)=e^{-(k-1)t/2}
\frac{\cosh(k\beta t)}{\cosh(\beta t)}.
\]

For \(\beta>0\),

\[
 (\log F_{k,\beta})'(t)
 =-\frac{k-1}{2}+\beta g_k(\beta t),\qquad
 g_k(u)=k\tanh(ku)-\tanh u.
\tag{4}
\]

The function \(g_k\) is odd. For \(u>0\), it has a unique maximum at the
unique positive solution \(u_k\) of

\[
\cosh(k u_k)=k\cosh u_k.
\tag{5}
\]

Indeed, \(g'_k(u)=k^2\operatorname{sech}^2(ku)-\operatorname{sech}^2u\).
The ratio \(\cosh(ku)/\cosh u\) increases strictly from one to infinity
for \(u>0\), because its logarithmic derivative \(g_k(u)>0\).
Thus the derivative changes sign exactly once. Define

\[
M_k=g_k(u_k),\qquad
\alpha_c(k)=\frac12-\frac{k-1}{2M_k}.
\tag{6}
\]

Since \(g_k(u)\to k-1\) at infinity and first decreases strictly after
its unique maximum, \(M_k>k-1\). Therefore \(0\lt \alpha_c(k)\lt 1/2\).

Equation (4) proves, with no asymptotic or numerical step:

- If \(\alpha\ge\alpha_c(k)\), then \(F_{k,\beta}\) is nonincreasing
  on the full real line, so \(r_k\le r_1\) for every \(t\lt t'\).
- If \(0\le\alpha\lt \alpha_c(k)\), then the derivative in (4) is positive
  at \(t=u_k/\beta\). A finite interval \(t\lt t'\) with
  \(F_{k,\beta}(t')>F_{k,\beta}(t)\) yields a faithful k-copy channel
  counterexample.
- At the equality threshold, the derivative only vanishes at an isolated
  point and never becomes positive. The threshold itself is not a failure.
- For \(\beta=0\), all \(r_k=a^k\), recovering the known midpoint result.

#### 4. The largest threshold is exactly the two-copy threshold

Extend \(k\) continuously to \(k>1\). Equation (5) has a smooth positive
solution since its u-derivative at the root is
\(k[\sinh(ku_k)-\sinh u_k]>0\). The envelope theorem applied to the
unique maximum of \(g_k\) gives

\[
\frac{d}{dk}\frac{M_k}{k-1}
=\frac{-\tanh(ku_k)+\tanh u_k+
 k(k-1)u_k\operatorname{sech}^2(ku_k)}{(k-1)^2}.
\]

At (5),

\[
\operatorname{sech}^2(ku_k)=\frac{\operatorname{sech}^2u_k}{k^2},
\quad
\tanh(ku_k)-\tanh u_k
=\frac{\operatorname{sech}^2u_k}{k}\sinh((k-1)u_k).
\]

Substitution yields the explicit strict sign:

\[
\boxed{
\frac{d}{dk}\frac{M_k}{k-1}
=\frac{\operatorname{sech}^2u_k}{k(k-1)^2}
\big((k-1)u_k-\sinh((k-1)u_k)\big)\lt 0.}
\tag{7}
\]

Thus \(\alpha_c(k)\) strictly decreases for \(k>1\). Also
\(k-1\lt M_k\lt k\) implies \(\alpha_c(k)\to0\).

For \(k=2\), set \(z=\tanh u\). Then

\[
 g_2(u)=\frac{z(3-z^2)}{1+z^2},\qquad
 \frac{d}{dz}\frac{z(3-z^2)}{1+z^2}
=\frac{3-6z^2-z^4}{(1+z^2)^2}.
\]

The unique positive critical point is \(z^2=2\sqrt3-3\), giving

\[
M_2=\sqrt{6\sqrt3-9},\qquad
\boxed{\alpha_c=\frac12-\frac1{2\sqrt{6\sqrt3-9}}.}
\tag{8}
\]

Combining (3), (6), and (7): for every \(n\ge2\), universal exact
tensorization within the identical-amplitude-damping/diagonal-reference
family holds if and only if \(\alpha\in[\alpha_c,1/2]\). For each
\(\alpha\lt \alpha_c\), two copies already furnish a counterexample;
additional copies do not enlarge the excluded alpha interval in this family.

#### 5. An explicit finite witness below the threshold

For \(0\le\alpha\lt \alpha_c\), let

\[
\beta=\frac12-\alpha,\quad
u_*=\operatorname{artanh}\sqrt{2\sqrt3-3},\quad
\varepsilon=\beta M_2-\frac12>0,
\quad t=\frac{u_*}{\beta},\quad
\delta=\frac{\varepsilon}{10\beta^2},\quad t'=t+\delta.
\]

The second derivative of \(\log F_{2,\beta}\) has absolute value at most
\(5\beta^2\), since it equals
\(\beta^2[4\operatorname{sech}^2(2\beta t)-\operatorname{sech}^2(\beta t)]\).
The first derivative is \(\varepsilon\) at \(t=u_*/\beta\), so it remains
at least \(\varepsilon/2\) throughout \([t,t']\). Therefore

\[
\log\frac{r_2}{r_1}
\ge\frac{\varepsilon^2}{20\beta^2}>0.
\]

Use \(\sigma_t\) and
\(\gamma=1-(1+e^t)/(1+e^{t'})\). This is an explicit pair of qubit
channels with faithful references and a certified strict Rayleigh gap.

To turn the tangent into an actual state, set
\(H=|00\rangle\langle11|+|11\rangle\langle00|\) and
\(\rho=\sigma_t^{\otimes2}+(pq/2)H\). The nontrivial 2-by-2 principal
block has diagonal entries \(p^2,q^2\) and determinant
\(3p^2q^2/4>0\); its other diagonal entries are \(pq>0\). Thus
\(\rho\) is a faithful density matrix different from the reference, and
its divergence ratio is exactly \(r_2>r_1\). For a k-coherence witness,
the same argument uses the perturbation coefficient \((pq)^{k/2}/2\).

#### 6. Endpoint amplification and scope

At \(\alpha=0\), for any fixed \(0\lt t\lt t'\), formula (2) simplifies to

\[
r_k=\frac{1+e^{-k t'}}{1+e^{-k t}}\longrightarrow1.
\]

For each finite \(k\), \(r_k\lt 1\), while the one-copy coefficient
\(r_1\lt 1\) stays fixed. Equation (3) hence implies the n-copy coefficient
converges to one. This need not mean \(r_k\) is monotone in \(k\); (3)
uses a maximum over all available coherence orders.

For \(\alpha>0\), the same positive t interval has
\(r_k\sim e^{-\alpha k(t'-t)}\), so these individual coherent sectors
decay. The maximum in (3) is attained at a finite coherence order over the
infinite-copy union. This fact does not imply universal tensorization for
arbitrary CPTP maps at those alpha values.

The corresponding reverse-amplitude SLD endpoint construction can also
approach one, but is a separate kernel/channel statement. Neither endpoint
behavior closes the full-K criterion.

### A.6. Exact minimal-kernel certificate

For $\kappa_{\min}(x)=2/(1+x)$, take
$$\sigma=\operatorname{diag}(9/10,1/10),\quad
K_0=\operatorname{diag}(\sqrt{8/9},1),\quad
K_1=\tfrac13|1\rangle\langle0|.$$
Then $\sum_jK_j^\dagger K_j=I$ and $E(\sigma)=\operatorname{diag}(4/5,1/5)$. The single-copy spectrum is $4/9,8/9,8/9$. The complete two-copy traceless Hermitian generalized spectrum is
$$16/81\ (1),\quad32/81\ (4),\quad4/9\ (4),\quad8/9\ (4),\quad1312/1377\ (2),$$
where parentheses give multiplicities. Thus the exact gap is $1312/1377-8/9=88/1377>0$. This follows either from the product-spectrum theorem or by an exact characteristic-polynomial calculation on the full tangent space. The witness is $|00\rangle\langle11|+|11\rangle\langle00|$; adding $(pq/2)$ times this witness to $\sigma^{\otimes2}$ gives a faithful density matrix because the nontrivial two-by-two determinant becomes $3p^2q^2/4>0$. This finite certificate does not establish general kernel necessity. A transfer from known endpoint examples through reciprocal recovery duality must be considered before claiming independent novelty.



## Appendix B. Additional results already established in the public antecedent

The following two components are reproduced from [P0], with complete arguments. They are earlier results, not additions to the primary claims of this paper. In Appendix B.2 only, the original notation \(f=\log h\) is retained; its derivative is the function denoted \(f\) in Part I. Lemma Q1 proves that the strict derivative hypothesis stated there is automatic for \(\kappa\in\mathcal K\). The reproduction stops before the earlier discussion of the open interval, which is updated in Section 2 of the present paper.

### B.1. Exact two-copy region under replacement noise

Keep the minimal-kernel channel, its input $\sigma$ and output $\tau=E(\sigma)$. Write $a=8/9$, $b=1312/1377$. Let $R(X)=\operatorname{Tr}(X)\tau$, $E_i=s_i E+(1-s_i)R$ with $0\le s_i\le1$. The exact coefficient of $E_1\otimes E_2$ at $\sigma^{\otimes2}$ is
$$
 \max\{a s_1^2,\ a s_2^2,\ b s_1^2s_2^2\}.
$$
On each tangent leg the replacement map vanishes, whereas on the reference it returns $\tau$. Thus the non-reference local directions in the phase-covariant spectrum acquire the factor $s_i^2$. In the original spectrum, the largest one-active-leg value is $a$ and the largest two-active-leg value is $b$. This proves the formula for the entire coefficient. In particular the selfadjoint double-coherence witness $|00\rangle\langle11|+|11\rangle\langle00|$ has both partial traces zero and attains the two-active-leg value for every choice of noise. Its reference-state perturbation from Appendix A.6 remains faithful. There is strict failure exactly when $\min_i s_i^2>153/164$, with the no-transmission endpoints included in the coefficient formula. For $s_i=1-t$ this means $0\le t\lt 1-\sqrt{153/164}$. The previous literature gives a mean-alpha parameter neighborhood of failure around an endpoint; the formula determines the replacement-noise region for this particular channel, reference and kernel. [Cao v2, Proposition 2 and Corollary 3](https://arxiv.org/pdf/2608.13204v2)

### B.2. Heterogeneous differential test for phase-covariant qubits

Let $\kappa$ be a normalized symmetric quantum monotone metric kernel as in the opening definitions. Set $h(t)=e^{t/2}\kappa(e^t)$, $f=\log h$, an even smooth function. Suppose $|f'|\lt 1/2$ at finite arguments. A non-strict global Lipschitz bound of $1/2$ follows already from monotonicity of $\kappa$ and the same property at the reciprocal argument. Consider all qubit channels preserving diagonal matrices in a choice of input and output eigenbases of their respective faithful references and sending $E_{01}$ to a complex scalar times $E_{01}$ in those bases. Either basis labeling may be reversed in the model. The finite terms below include the asymmetric case of different reference odds, different damping, additional dephasing, and opposite directions of population flow.

#### B.2.1. The differential criterion

Tensorization holds for *every finite list* of such channels and references if and only if, for all $x,y\in\mathbb R$ and independently chosen $s,t\in\{-1,1\}$,
$$
 \frac{1/2-s f'(x+y)}{1/2-s f'(x)}
 +\frac{1/2-t f'(x+y)}{1/2-t f'(y)}\ \ge1. \tag{H}
$$
Every strict failure yields a two-qubit counterexample made of arbitrarily weak amplitude dampings with faithful input and output references. Thus (H) is also necessary for tensorization over unrestricted finite quantum channels.

**Proof.** For a single leg with reference pairs $(p,q)$ and $(p',q')$, take $x=\log(p/q)$ and $x'=\log(p'/q')$. Its coherence factor is $A=a h(x')/h(x)$, with $a=|z|^2\sqrt{pq/(p'q')}$ and $z$ its coherence amplitude. Complete positivity gives $|z|^2\le M_{00}M_{11}$ from the two-by-two principal Choi block. Positivity of the column-stochastic $M$ gives $M_{00}\le\min(1,p'/p)$ and $M_{11}\le\min(1,q'/q)$. Since the two log mass ratios have opposite signs or are both zero, this gives $a\le e^{-|x'-x|/2}$. This maximum is attained for every pair $x,x'$ by amplitude damping toward the increasing-mass level; its diagonal contraction is $e^{-|x'-x|}$, no larger than $A$ by the Lipschitz bound. The two-copy coherence value for orientations fixed positive (other signs absorbed by flipping both odds of a leg) is $a_1a_2 h(x'+y')/h(x+y)$. This follows directly by applying the channel to the Hermitian double matrix unit. More generally a product coherence is given by the same expression with any subset of oriented legs. The complete qubit spectrum proved above shows all other multipliers on a coherence are classical diagonal contractions at most one; purely diagonal sectors tensorize in the classical sense.

For maximal-transmission legs define the positive loss along an oriented segment by
$$
 L(x,x')=|x'-x|/2-[f(x')-f(x)].
$$
The joint loss is $(|x'-x|+|y'-y|)/2-[f(x'+y')-f(x+y)]$. Parameterize the two paths so that each single-leg loss increases at unit rate, hence the speeds are $s/(1/2-s f'(x))$ and $t/(1/2-t f'(y))$. Strict finite-argument bounds justify the parameterization on every compact segment. While both move, the joint loss grows at exactly the left side of (H). Freeze the first leg to finish and move the other to its endpoint; in this remaining time the joint loss is nondecreasing by the Lipschitz bound. Thus the joint loss is at least the lesser single loss, including a trivial zero-length leg. Exponentiation bounds the joint coherence by the larger single coherence. Conversely, a strict violation persists on a short equal-loss path by continuity, giving exactly the claimed physical contradiction. If a leg transmits only a fraction $\nu_i\le1$ of its maximal $a_i$, multiply the joint bound by $\nu_1\nu_2$; it stays below $\max_i \nu_i A_i$ with $A_i$ the maximal-transmission value.

To induct, treat a group of legs as a virtual leg with initial and final odds the oriented sums and multiplicative coefficient $\prod a_i$. This is at most $e^{-|\sum\Delta_i|/2}$ by the triangle inequality, so the two-leg argument applies exactly as for an attenuated leg. Induction gives every subset bound. Embedding a maximizing single tangent tensored with the other references proves the matching lower bound for the whole product coefficient. No realizability assumption on the virtual leg's diagonal sector is needed.

#### B.2.2. The exact heterogeneous mean-alpha threshold

For $\kappa_\alpha(x)=(x^{-\alpha}+x^{\alpha-1})/2,\ 0\le\alpha\le1/2$, every such heterogeneous product tensorizes exactly iff
$$
 \alpha\ \ge\ \tfrac12-\frac1{2\sqrt{6\sqrt3-9}} .
$$
To prove this, $f(t)=\log\cosh(\beta t)$, $\beta=1/2-\alpha$, and put $b=2\beta$. The case $b=0$ is immediate. Since $f'$ is increasing, when $x,y\ge0$ both fractions in (H) are minimized with positive signs. When $x\ge0\ge y$, the worst signs are negative for the first and positive for the second; their sum is at least $2/(1+b)$, by replacing both denominators, after multiplication by 2, by $1+b$. Symmetry deals with the other signs of $x,y$. In the positive quadrant let $A=\tanh(\beta x), B=\tanh(\beta y)$. Clearing positive denominators with $\tanh(\beta(x+y))=(A+B)/(1+AB)$, (H) becomes
$$
 1+AB-2b(A+B)+b^2(A^2+B^2+AB-A^2B^2)\ge0.
$$
For fixed $m=(A+B)/2$, this polynomial is concave in $((A-B)/2)^2$, since its quadratic coefficient is $-b^2$. The lower endpoint is the diagonal, and the other endpoint has $A$ or $B$ zero or one. At $A=0$ the polynomial equals $(1-bB)^2$, at $A=1$ it equals $(1+B)(1-b)^2$. On the diagonal the condition is $b\max_{0\le A\le1}[4A/(1+A^2)-A]\le1$ by the original fractions. Setting the derivative to zero gives $A^2=-3+2\sqrt3$ and maximum $\sqrt{6\sqrt3-9}$. All finite-argument denominators are positive even at $b=1$. The boundary values $A=1$ or $B=1$ are used through continuity of the cleared polynomial. Thus heterogeneous and oppositely directed channels cannot lower the activation threshold below that detected by identical dampings, despite the unrestricted reference odds and transmissions.



## Exact and numerical verification

The strict inequalities in the explicit examples follow from the displayed analytic estimates or exact rational arithmetic. The regularization example has exact rational squares, and the two flagged examples have exact rational coefficients. The minimum-kernel example follows from its complete tangent spectrum. Generalized-eigenvalue computations use real traceless Hermitian bases; floating-point searches and diagonalizations serve only as diagnostics. The universal statements are established by the written proofs.

## References

- [S1] Yu Cao and Jianfeng Lu, *Tensorization of the strong data processing inequality for quantum chi-square divergences*, Quantum 3, 199 (2019). DOI: [10.22331/q-2019-10-28-199](https://doi.org/10.22331/q-2019-10-28-199). [Publisher full text](https://quantum-journal.org/papers/q-2019-10-28-199/pdf/).
- [S2] Yu Cao, *Counterexamples to the Tensorization Property of Strong Data Processing Inequalities for Quantum Divergences*, [arXiv:2608.13204v2](https://arxiv.org/abs/2608.13204v2), revised 28 October 2026. Proposition 2, Corollary 3, and Section 4.
- [S3] Fumio Hiai, Hideki Kosaki, Dénes Petz and Mary Beth Ruskai, *Families of completely positive maps associated with monotone metrics*, Linear Algebra and its Applications 439(7), 1749--1791 (2013). DOI: [10.1016/j.laa.2013.05.012](https://doi.org/10.1016/j.laa.2013.05.012). [arXiv:1212.1337v3](https://arxiv.org/abs/1212.1337v3). Theorems 2.3--2.4, Proposition 2.5, Examples 4.5 and 4.13, Proposition 4.10, and Theorems 6.3 and 6.6.
- [S4] Ian George and Marco Tomamichel, *A Unified Approach to Quantum Contraction and Correlation Coefficients*, [arXiv:2505.15281v3](https://arxiv.org/abs/2505.15281v3), revised 29 March 2026. Lemmas 54 and 56, Theorem 61, Corollary 63, and Section V.C.
- [S5] Christoph Hirche, Cambyse Rouzé and Daniel Stilck França, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, Quantum 6, 862 (2022). DOI: [10.22331/q-2022-11-28-862](https://doi.org/10.22331/q-2022-11-28-862). [arXiv:2011.05949v4](https://arxiv.org/abs/2011.05949v4). Proposition 5.4 and Corollary 5.5.
- [S6] Li Gao and Lijun Wang, *Quantum Entropy Contraction and Factorization from Hypercontractivity*, [arXiv:2609.20753v2](https://arxiv.org/abs/2609.20753v2), revised 5 October 2026.
- [S7] Fumio Hiai and Mary Beth Ruskai, *Contraction coefficients for noisy quantum channels*, Journal of Mathematical Physics (2016). DOI: [10.1063/1.4936215](https://doi.org/10.1063/1.4936215). [arXiv:1508.03551](https://arxiv.org/abs/1508.03551).
- [S8] Tan, Tomamichel and George, *Tight Contraction Rates for Primitive Channels under Quantum f-Divergences*, [arXiv:2605.06452v1](https://arxiv.org/abs/2605.06452v1), 7 May 2026.
- [S9] Christoph Hirche, Ian George, Theshani Nuradha and Mark M. Wilde, *Conditional contraction coefficients and their applications to quantum networks*, [arXiv:2608.27171v1](https://arxiv.org/abs/2608.27171v1), 27 August 2026. In addition to conditional coefficients, Proposition 6 and Corollaries 9--10 address ordinary fixed-reference relative-entropy tensorization.
- [S10] Li Gao and Lijun Wang, *Complete Entropy Contraction from Conditional Hyperboundedness*, [arXiv:2610.35863v1](https://arxiv.org/abs/2610.35863v1), 26 October 2026.
- [S11] Yangjing Dong, Li Gao, Fengning Ou, Penghui Yao and Haigang Zhou, *Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups*, [arXiv:2606.17729v3](https://arxiv.org/abs/2606.17729v3), 25 July 2026.
- [S12] Rodrigo Cruz, Flavio P. Calmon and Qian Yu, *A Complete Characterization of Tensorizable f-divergences*, [arXiv:2608.28556v1](https://arxiv.org/abs/2608.28556v1), 28 August 2026.
- [S13] Chenyu Wang and Amin Gohari, *Matrix Phi-Entropic Measures of Dependence*, [arXiv:2610.29576v1](https://arxiv.org/abs/2610.29576v1), 21 October 2026.
- [S14] Salman Beigi and Hami Mehrabi, *From Qubit Tensorization to Gaussian Optimizers in Bosonic Systems*, [arXiv:2610.28902v1](https://arxiv.org/abs/2610.28902v1), 20 October 2026.
- [B1] Maxim Raginsky, *Strong Data Processing Inequalities and Phi-Sobolev Inequalities for Discrete Channels*, IEEE Transactions on Information Theory 62(6), 3355--3389 (2016). DOI: [10.1109/TIT.2016.2549542](https://doi.org/10.1109/TIT.2016.2549542). [arXiv:1411.3575v4](https://arxiv.org/abs/1411.3575v4). Section 3.5, Theorem 3.9.

- [P0] *Interpolation, spectra, and exact phase-covariant tensorization for quantum chi-square contractions*, earlier public manuscript. [Public full text](https://github.com/LUOLINGc325/EDGE-Public/blob/4c499d8430de9a30aadcece5cc159c7e8a79447f/papers/quantum-chi2-tensorization-regions/paper.en.md). The heterogeneous differential criterion, its mean-alpha threshold, and the replacement-noise region are prior results of this manuscript.

- [S15] M. Horodecki, Peter W. Shor and Mary Beth Ruskai, *Entanglement Breaking Channels*, Reviews in Mathematical Physics 15, 629--641 (2003). DOI: [10.1142/S0129055X03001709](https://doi.org/10.1142/S0129055X03001709). [Official arXiv version quant-ph/0302031v2](https://arxiv.org/abs/quant-ph/0302031v2). Theorems 2 and 4 provide the finite measure-and-prepare equivalence; the arXiv record title is *General Entanglement Breaking Channels*.
