# Sharp witness ranks and exponential certification separations beyond the stabilizer norm

## Abstract

The stabilizer norm exactly determines the positivity-free fidelity bound from complete Pauli confidence intervals. We show that it can fail exponentially as a predictor of the optimized physical bound. For every sufficiently large qubit count \(n\), two full-support unitary targets have exactly equal stabilizer norm, yet their first-order physical robustness costs differ by at least \(\Omega(2^{n/2}/n^{3/2})\). Their jointly optimized continuous measurement budgets differ by at least \(\Omega(2^n/n^4)\), simultaneously for every common fixed partition into compatible measurement settings in the simultaneous-coordinate confidence model. At the same explicit nonzero radius \(\rho_n=O(\sqrt n\,2^{-n/2})\), one target has a certified fidelity tending to one, while the other's physical confidence region contains a channel with target fidelity tending to zero. We also resolve two certificate-structure questions. Every system dimension \(d=2^n\ge4\) admits an exactly Gaussian-rational full-support target and positive uncertainty weights for which rank \(d\) is necessary and sufficient for an optimal normalized obstruction; the realization has explicit inverse-polynomial scales in \(d\) and a finite-radius lower-rank exclusion. At Clifford targets, an exact parity-cover reduction solves the dimension order of the global \(\ell_p\) certificate cost: it is \(\Theta_p((\log d)^{(1-p)/p})\) for \(0< p<1\), with an exact formula for \(p\ge1\). The equal-norm constructions are existence results near product structures; the sharp-rank construction uses unequal weights. None of the budget bounds is an unrestricted quantum-verification sample lower bound.

## 1. Questions, contributions and relation to prior results

A unitary target has a pure normalized Choi state. Pauli data specify a confidence region for the unknown channel, and a physical fidelity bound minimizes target overlap over positive Choi matrices in that region. Savadatti and Zhang [SZ] give the complete dual description, the local physicality obstruction, fixed-certificate allocation formulas and the joint nonconvex allocation question. General quantum-channel optimality certificates [CGW] and rank-constrained optimization methods [YSNG] supply wider background. We use these established formulations; a new duality principle is not claimed.

There are two separate optimization layers. In the local obstruction problem, the positive slack is normalized to a density matrix orthogonal to the target. Its rank measures the complexity of that particular certificate representation. In the joint allocation problem, the coefficients of a globally valid certificate and the resources spent on their confidence intervals are optimized together. A necessary slack rank is not, by itself, a lower bound on measurement number, circuit depth or runtime. Conversely a low-cost certificate need not belong to a chosen low-rank witness family.

The first main result, Theorem R, closes a realizability gap. An exposed support with a unique maximally mixed marginal can force rank \(d\) abstractly, and a preceding construction realizes this phenomenon for two qubits. But a Hermitian separating observable need not have coefficient signs compatible with the correlations of any unitary target. We prove an all-dimensional sign realization using a single rank-one Hamiltonian, a bounded rational perturbation and a rational Cayley transform. Every uncertainty coordinate is retained with positive weight. The lower-rank exclusion includes arbitrary output marginals and the complete local penalty. The proof also yields explicit finite noise and correlation scales. These scales establish mathematical robustness; their conservative magnitudes do not establish a practical laboratory benefit.

Theorems B1–B3 solve the dimension order of the global joint allocation problem at Clifford targets. A stabilizer twirl deletes coordinates and therefore works even for the nonconvex cost \(0< p<1\). The resulting optimization is exactly a weighted binary parity cover. An annihilating-syndrome argument proves a lower bound against all certificates; constant-rate codes give a matching upper bound. Thus the result is more than an allocation rule for a fixed certificate or a construction in a preferred ansatz. The change at \(p=1\) explains why equal-shot sensitivity and optimized shot allocation can give different conclusions about physicality gains.

Theorem C addresses the stronger question of what can happen at exactly the same stabilizer norm. A physical comparison channel that depolarizes one tensor factor gives a lower bound against every certificate. A Haar-concentration estimate supplies a target whose changed Pauli coordinates are small, so this low-fidelity comparison channel remains inside a small confidence box. Product targets supply short physical certificates and a continuously adjustable norm. An analytic finite-exception argument matches the norms exactly after making both targets full support. The result is an exponential separation in the global optimized cost, for all fixed compatible groupings at once, and a finite-radius distinction between an almost perfect guarantee and an almost orthogonal feasible channel. This strengthens the source's finite two-qubit equal-norm robustness separation in a different, asymptotic direction.

Existing stabilizer certification and verification already exploit positivity, commuting stabilizers and measurement design [KKL, PLM, DHZ]. Direct fidelity estimation has dimension-independent stabilizer-target schemes [FL]. Our budget theorems do not improve those unrestricted statements. They describe the global cost of the specified simultaneous-coordinate certificate class, whose fixed-certificate cost and joint optimization were posed in [SZ]. This distinction is necessary for both the Clifford affine-to-physical ratio and the equal-norm physical-to-physical ratio. The full-support neighborhood in Theorem B3 shrinks with dimension. Theorem C instead compares targets near different product structures and gives explicit physical feasible states and certificates; it still does not assert uniform robustness for every non-Clifford unitary or general optimal experimental sampling.

The one-qubit boundary in Section Q uses the classical spin-flip symmetry [Wootters]. Its equal-weight special case is already contained in [SZ, Proposition 13]. We extend it to arbitrary weighted cross observables and to incomplete finite cross data with local intervals containing zero. This supplies the low-dimensional boundary of the rank phenomenon, rather than an independent claim of a new symmetry principle.

### 1.1. What is new and what is retained

| Result | Status and precise role |
| --- | --- |
| Complete physical dual and obstruction criterion; fixed-certificate \(2/3\)-power allocation | Established in [SZ], used with attribution. |
| Existence of an optimal obstruction of rank at most \(d\); abstract exposed rank-\(d\) supports | Classical extreme-point method and preceding support construction; reproduced in Supplement S. |
| Exact two-qubit rank-four example, restricted pure and product-unitary blind regions | Preceding results; preserved with full proofs in Supplement S. |
| Finite-radius transfer including off-target slacks; positive-weight second-order positivity effects | Preceding extensions; full arguments retained in Supplement S, with the general tangent scope corrected in S.T4–S.T5. |
| All relative-interior Pauli boxes, including exact coordinates; exact failure of the ambient tangent slope | Corrected support-face expansion, an exact validity criterion, and a full-support counterexample in S.T4–S.T5. |
| Actual full-support, positive-weight rank-\(d\) realization for every \(d=2^n\ge4\), with explicit scales | New Theorem R and its finite-radius corollary. |
| Exact global parity-cover reduction; matching nonconvex cost order; exact convex regime | New Theorems B1 and B2. |
| Quantified nearby full-support allocation separation | New Theorem B3. |
| Exactly equal stabilizer norm with exponentially separated physical slopes and global budgets for every fixed compatible partition | New Theorem C. |
| Same finite Pauli-box radius with physical fidelity guarantees tending to one and zero | New Theorem C and the comparison-state lemma. |
| Weighted qubit rank-one optimum and finite-data redundancy | Boundary extension in Section Q; spin-flip mechanism and equal-weight case credited to prior work. |

Supplement S reproduces the preceding mathematical arguments to make the dependency chain inspectable. Repetition of a previous theorem is not counted as a new contribution. No conclusion here resolves [SZ, Conjecture 14], which asks for a positive equal-weight first-order gain at every full-support two-qubit target. That question remains open. Theorem C resolves the equal-norm joint-cost separation question for full-support targets in growing dimension, including all fixed compatible partitions. The global optimum for arbitrary non-Clifford targets and overlapping-setting covariance models remain outside the results.

### 1.2. Conventions and a proof guide

The output register precedes the reference register. We use row vectorization, so \(\phi_U=\operatorname{vec}(U)/\sqrt d=(I\otimes U^T)\phi_I\). The target Choi projector is \(C_U=|\phi_U\rangle\langle\phi_U|\). Hermitian Pauli matrices obey \(\operatorname{tr}(P_aP_b)=d\delta_{ab}\). The cross convention in Sections R and B is \(O_{ab}=P_a\otimes P_b^T\); the untransposed convention in Section Q and parts of Supplement S differs only by known coordinate signs. The target transfer coefficient is \(c_{ab}=d^{-1}\operatorname{tr}(U^*P_aUP_b)\). Full support means every nonidentity cross coefficient is nonzero. A physical Choi state is positive semidefinite, has trace one, and has reference marginal \(I/d\).

Theorem R proceeds through support geometry, coefficient calculation, physical sign realization, removal of zero correlations, and finite-radius transfer. Theorems B1–B3 can be read independently after the conventions: their lower bound uses only a syndrome annihilating \(m-1\) labels, while their upper bound uses an elementary random-code existence argument. Section C proves the equal-norm separation through a comparison-state bound, the attributed concentration input, product certificates and an exact level-matching argument. Section Q explains why a one-qubit witness can always be chosen pure. Supplement S contains the full inherited proofs and exact finite certificates. Throughout, an obstruction score is distinguished from the numerical improvement in a fidelity bound.

# R. Sharp physical witness rank in every qubit dimension

## R.1. Physical model and theorem

Let \(d=2^n \ge 4\), \(D=d^2\), and let \(P_a\), \(a=1,\ldots,N\), \(N=d^2-1\), be the standard nonidentity Hermitian tensor-product Paulis. Write

\[
 O_{ab}=P_a\otimes P_b^T,\qquad L_a=P_a\otimes I,
 \qquad \phi_U=\operatorname{vec}(U)/\sqrt d,
 \qquad C_U=|\phi_U\rangle\langle\phi_U|.
\]

Row vectorization and output-first register order are used. The actual target correlations are

\[
 c_{ab}(U)=\operatorname{tr}(C_UO_{ab})
 =d^{-1}\operatorname{tr}(U^*P_aUP_b).
\]

All \(c_{ab}(U)\) will be nonzero. For positive cross weights \(w_{ab}\) and positive local weights \(\ell_a\), set

\[
 G_U=\sum_{a,b>0}w_{ab}\operatorname{sign}(c_{ab}(U))O_{ab},
\]

\[
 F_U(Q)=\operatorname{tr}(G_UQ)
       -\sum_{a>0}\ell_a|\operatorname{tr}(L_aQ)|,
 \quad Q\succeq0,\quad\operatorname{tr}Q=1,\quad Q\phi_U=0.
\]

This is precisely the full weighted obstruction score, including its local-marginal penalty; it is not a fixed-marginal relaxation and is not itself the numerical fidelity improvement.

### Theorem R (all-qubit sharp rank realization)

For each \(d=2^n \ge 4\), define

\[
 c=\frac{d-2}{d-1},\qquad
 \varepsilon=\frac{c^2}{32d(d-1)},\qquad
 \alpha=1-\varepsilon.
\]

There exist a full-support unitary \(U\) and positive weights satisfying

\[
 \frac1{576d^6}\le w_{ab}\le1,
 \qquad \ell_a=1+\frac cd\le\frac54,
 \qquad W:=\sum_{a,b}w_{ab}+\sum_a\ell_a\le3d^2,
 \tag{R1}
\]

\[
 \sigma:=\min_{a,b}|c_{ab}(U)|\ge2^{-40}d^{-51},
 \tag{R2}
\]

such that

\[
 \sup_{\substack{Q\succeq0,\ \operatorname{tr}Q=1,\ Q\phi_U=0\\
                  \operatorname{rank}Q\le d-1}}F_U(Q)
 \le-\frac{3\varepsilon}{4},
 \tag{R3}
\]

while an explicit transported support state \(Q_U\) of rank \(d\) obeys

\[
 F_U(Q_U)\ge\frac{3\varepsilon}{4}\ge\frac1{96d^2}.
 \tag{R4}
\]

An optimal normalized obstruction exists with rank at most \(d\), so this family makes its necessary rank exactly \(d\). The weights are allowed to be unequal. The theorem does not settle the original equal-weight full-support conjecture.

The construction below specifies a finite rational grid for the Hamiltonian perturbation. Uniform sampling from that grid, followed by exact verification, gives a Las Vegas algorithm with expected polynomial cost in \(d\); exhaustive search is not asserted to have polynomial cost. This is a construction of the examples, not an algorithm for optimizing a rank-constrained certificate. The small time scale and all numerical lower bounds are deliberately conservative.

## R.2. Inherited support geometry, with a quantitative rank-(d-1) gap

Put \(\phi=\operatorname{vec}(I)/\sqrt d\) and \(\Pi=I-|\phi\rangle\langle\phi|\). Let

\[
 v_i=\frac{{\bf1}-e_i}{\sqrt{d-1}},\qquad
 A_i=|e_i\rangle\langle v_i|,\qquad a_i=\operatorname{vec}(A_i),
 \qquad P=\sum_{i=1}^d|a_i\rangle\langle a_i|.
\]

The \(a_i\) are orthonormal and target-orthogonal. The state \(Q_*=P/d\) has rank \(d\) and output marginal \(I/d\). For a matrix \(R\) supported on their span, the output marginal is

\[
 \mathcal L(R)=cR+(1-c)\operatorname{diag}R.
 \tag{R5}
\]

The support and marginal formulas are reproduced with proof in Supplement S, Appendix A. Define

\[
 K=P-\alpha\Pi,
 \qquad m=\frac cd(J-I).
\]

The cross-only gauge reproduced in that appendix gives a Hermitian \(G_0\) with both partial traces zero and

\[
 \Pi G_0\Pi=K+\Pi(m\otimes I)\Pi.
 \tag{R6}
\]

For a normalized \(Q\) supported on \(\phi^\perp\), write

\[
 \delta=1-\operatorname{tr}(PQ),\qquad
 \mu=\operatorname{Tr}_{\rm ref}Q,\qquad
 \zeta=\|\mu-I/d\|_1,\qquad p_a=\operatorname{tr}(P_a\mu).
\]

Because \(J-I\) is the sum of all nonidentity pure-X Paulis and
\(\mu-I/d=d^{-1}\sum_a p_aP_a\), one has \(\zeta\le\sum_a|p_a|\). Thus the complete-penalty score

\[
 F_0(Q)=\operatorname{tr}(G_0Q)
       -\left(1+\frac cd\right)\sum_a|p_a|
 \le\varepsilon-\delta-\zeta.
 \tag{R7}
\]

Equality with value \(\varepsilon\) holds at \(Q_*\).

If \(\operatorname{rank}Q\le d-1\), the compression \(PQP\), written as a \(d\times d\) coefficient matrix \(R\), has the same rank bound and trace \(1-\delta\). Cauchy--Schwarz on its at most \(d-1\) positive eigenvalues gives

\[
 \|R-I/d\|_F^2
 \ge\frac{(1-\delta)^2}{d(d-1)}+\frac{\delta^2}{d}.
\]

Gentle projection and partial-trace contractivity give

\[
 \|\mathcal L(R)-I/d\|_1\le2\sqrt\delta+\zeta.
\]

Since \(\mathcal L\) has smallest Hilbert--Schmidt singular value \(c\), it follows that

\[
 2\sqrt\delta+\zeta\ge A(1-\delta),
 \qquad A=\frac c{\sqrt{d(d-1)}}\le1.
 \tag{R8}
\]

If \(\delta \ge  A^2/16\), then \(\delta+\zeta \ge  A^2/16\). Otherwise

\[
 \zeta\ge A(1-A^2/16)-A/2\ge7A/16\ge A^2/16.
\]

Consequently \(\delta+\zeta \ge  A^2/16=2 \varepsilon\), and (R7) proves

\[
 \sup_{\operatorname{rank}Q\le d-1}F_0(Q)\le-\varepsilon,
 \qquad F_0(Q_*)=\varepsilon.
 \tag{R9}
\]

This derivation covers arbitrary output marginals; no local deviation has been discarded.

## R.3. Exact coefficient geometry of the gauge

Label a standard Pauli by \((x,z)\in\mathbb F_2^n\times\mathbb F_2^n\), writing

\[
 P(x,z)=i^{\sum_jx_jz_j}X^xZ^z.
\]

The exponent in this formula is the integer overlap count. Its parity decides whether the matrix is real or imaginary, but the full phase must be retained in products. Set \(P(0,0)=I\) and exclude that label from cross coordinates.

Write \(G_0=\sum_{a,b}g_{ab}O_{ab}\). A direct formula for the coefficients is

\[
 g_{ab}=(\alpha-1/d)\delta_{ab}
 +d^{-2}\operatorname{tr}(P O_{ab})
 -d^{-1}\operatorname{Re}\operatorname{tr}(mP_aP_b).
 \tag{R10}
\]

For completeness, one derivation starts from

\[
 G_0=P-\alpha I+(\alpha d^2-d)|\phi\rangle\langle\phi|
       +m\otimes I
       -\frac d2\left(
          |\operatorname{vec}m\rangle\langle\operatorname{vec}I|
         +|\operatorname{vec}I\rangle\langle\operatorname{vec}m|
        \right).
 \tag{R11}
\]

Its two partial traces are zero, and its compression is (R6). Contracting (R11) against \(O_{ab}\) gives (R10).

The complete nonzero coefficient pattern is:

1. If \(a=b\) is a nonidentity pure-Z Pauli, \(g_{aa}=\alpha-1/(d-1)\).
2. For every other diagonal coordinate, \(g_{aa}=\alpha-1/d\).
3. A nonzero off-diagonal coefficient requires \(a=(x,z)\), \(b=(y,z)\), \(x \ne  y\), and \((x+y)\cdot z=0\) in \(\mathbb F_2\). Equivalently the two Paulis commute and \(P_aP_b=s_{ab} X^{x+y}\), \(s_{ab}\in\{+1,-1\}\). Its sign is \(-s_{ab}\). Its magnitude is \(1/(d-1)\) if \(x=0\) (the output Pauli is pure Z), and \(c/d\) otherwise.
4. Every remaining off-diagonal coefficient is zero.

To check the only less immediate term in (R10), \(P\) has output-diagonal support, so \(\operatorname{tr}(P O_{ab})=0\) unless \(x=0\). For nonidentity \(a=Z^z\), averaging the reference Pauli over \(v_i\) shows that the only possibilities are \(b=a\), with contraction \(-d/(d-1)\), or a different real Pauli with the same \(z\), with contraction \(-2d s_{ab}/(d-1)\). These are exactly the entries stated above. The last term in (R10) is nonzero precisely when the commuting product is a nonidentity pure-X Pauli, and then it is \(-(c/d)s_{ab}\).

All diagonal coefficients are positive. The sum of absolute coefficients is exactly

\[
 C_0:=\sum_{a,b}|g_{ab}|
 =(d^2-1)\alpha+\frac{d^2}{2}-2d-1+\frac2d
 \le\frac32d^2.
 \tag{R12}
\]

Indeed the diagonal sum is \((d^2-1)\alpha-d\). There are
\((d-1)(d^2-4)/2\) ordered nonzero off-diagonal pairs, each with base magnitude \(c/d\), and \((d-1)(d-2)/2\) pairs receive the additional magnitude \(2/[d(d-1)]\) from the pure-Z output row. This gives (R12).

## R.4. Analytic physical sign realization

Let

\[
 w={\bf1}+e_0=(2,1,\ldots,1)^T,
 \quad \lambda=\|w\|^2=d+3,
 \quad v=w/\sqrt\lambda,
 \quad H_0=ww^T=\lambda|v\rangle\langle v|.
\]

For a Hamiltonian \(H\), the second-order transfer coefficient is

\[
 B_{ab}(H)=-\frac1{2d}\operatorname{tr}([H,[H,P_a]]P_b).
\]

For a commuting pair with \(P_aP_b=s_{ab} X^r\), \(r \ne 0\), rank one of \(H_0\) yields the exact identity

\[
 B_{ab}(H_0)=\frac{\lambda^2}{d}
      \left(p_ap_b-s_{ab}p_r\right),
 \qquad p_a=\langle v,P_av\rangle.
 \tag{R13}
\]

The expectations are particularly simple:

\[
 p_x=t:=\frac{d+2}{d+3}\quad\hbox{for every nonidentity pure X},
\]
\[
 p_z=u:=\frac3{d+3}\quad\hbox{for every nonidentity pure Z},
\]

and for \(x,z \ne 0\), \(p_{(x,z)}\) is zero if the overlap count is odd, and is
\((-1)^{(\sum_j x_jz_j)/2}v_0\), \(v_0=2/(d+3)\), if that count is even.

For the support pairs in Section R.3, the two overlap counts have the same parity. If \(z=0\), then \(s_{ab}=1\) and \(p_ap_b=t^2\). If \(z\ne 0\) and the parity is odd, both expectations vanish. If it is even, the phase in their product cancels \(s_{ab}\), and
\(s_{ab} p_ap_b\) is either \(u v_0\) (one Pauli is pure Z) or \(v_0^2\) (neither is pure Z). Therefore

\[
 t-s_{ab}p_ap_b
 \ge t-t^2=\frac{d+2}{(d+3)^2}>0.
\]

Here \(uv_0 \le t^2\) and \(v_0^2 \le t^2\) hold already for \(d\ge 2\). Combining with (R13) proves simultaneously for *every* nonzero off-diagonal gauge coefficient that

\[
 \operatorname{sign}B_{ab}(H_0)=\operatorname{sign}g_{ab},
 \qquad |B_{ab}(H_0)|\ge\frac{d+2}{d}>1.
 \tag{R14}
\]

This is the new all-dimensional realization mechanism. No random Hamiltonian search is used to choose the required signs.

## R.5. A bounded rational perturbation with all correlations present

The Hamiltonian \(H_0\) itself has some zero transfer coefficients. Those must be removed before the target satisfies full support. The strict margins in (R14) make this possible without changing any required sign.

There are

\[
 M_c=\frac{(d^2-1)(d^2-4)}4
\]

unordered distinct commuting nonidentity Pauli pairs. Let

\[
 L=2M_c+1,\qquad Q_0=16(d+3)NL,
 \qquad
 H=H_0+\sum_{a=1}^N\frac{u_a}{Q_0}P_a,
 \quad u_a\in\{1,\ldots,L\}.
 \tag{R15}
\]

All perturbations in this grid satisfy

\[
 \|H-H_0\|\le\frac1{16(d+3)}=:\delta_H,
 \qquad \|H\|\le d+4\le2d.
 \tag{R16}
\]

Every nonidentity Pauli coefficient of \(H\) is nonzero. Indeed an originally nonzero coefficient of \(H_0\) has magnitude at least \(2/d\), whereas the entire perturbation norm is less than \(1/d\); an originally zero coefficient becomes \(u_a/Q_0>0\). In either case its absolute value is at least \(1/Q_0\).

For each distinct commuting pair, \(B_{ab}(H)\) is a polynomial of total degree at most two in the grid variables. It is not the zero polynomial. One direct check is to choose a label \(p\) anticommuting with both \(a,b\), put \(q=p+a+b\), and use \(H=P_p+P_q\); the two labels \(p,q\) commute and yield \(B_{ab}=+4\) or \(-4\). Such \(p\) exists because the two independent symplectic linear constraints are consistent. Translating and rescaling the full Hamiltonian coefficient space as in (R15) does not make a nonzero polynomial identically zero.

A nonzero polynomial of total degree two vanishes at at most \(2 L^{N-1}\) points of this grid (the elementary finite-grid polynomial bound). The union of the \(M_c\) zero sets therefore has fewer than \(L^N\) points because \(L=2M_c+1\). Choose any grid point outside their union. This gives a rational \(H\) for which *all* commuting-pair quadratic coefficients are nonzero.

There is also an exact Las Vegas construction: draw the \(N\) integers independently and uniformly from \(\{1,\ldots,L\}\), evaluate all the required \(B_{ab}\), reject a draw if any is zero, and return the first accepted draw. The union bound gives success probability at least \(1-2M_c/L=1/L\) on every independent trial, so the expected number of trials is at most \(L=O(d^4)\), and termination has probability one. There is no false positive because each returned draw has been checked exactly. Uniform integers can be generated exactly by ordinary rejection sampling of unbiased bits, with expected fewer than two bit blocks per integer.

All entries of the integer numerator \(Q_0 H\) and all intermediate integer numerators needed for the degree-two trace tests have magnitude bounded by a fixed polynomial in \(d\); hence they have \(O(\log d)\) bits. A deliberately naive implementation evaluates \(O(d^4)\) tests using a constant number of dense \(d\times d\) matrix multiplications per test, for \(O(d^7)\) exact arithmetic operations per trial. Including the \(O(d^4)\) expected trials gives an upper bound \(O(d^{11}(\log d)^2)\) bit operations with schoolbook integer multiplication; data generation and the expected bit-sampling cost are smaller. Faster Pauli arithmetic is possible but is not required for this statement. This bit-operation bound concerns the exact search for the rational Hamiltonian. Forming the final Cayley matrix additionally requires an exact rational matrix inversion, whose cost is not included in this displayed bound. The stated search complexity is polynomial in Hilbert dimension \(d\), and therefore exponential in the qubit count \(n\). No worst-case polynomial stopping-time bound is asserted.

The required signs remain unchanged, because

\[
 |B_{ab}(H)-B_{ab}(H_0)|
 \le2\delta_H(\|H\|+\|H_0\|)
 \le\frac14+2\delta_H^2<\frac12.
\]

Let \(a_{\min}\) be the smallest absolute anticommuting-pair first-order coefficient and \(b_{\min}\) the smallest absolute distinct-commuting quadratic coefficient. The first-order identity \(A_{ab}=+2h_{a+b}\) or \(-2h_{a+b}\) and the Gaussian-rational entries of \(H\) show

\[
 a_{\min}\ge\frac2{Q_0},\qquad
 b_{\min}\ge\frac1{2dQ_0^2}.
 \tag{R17}
\]

The second inequality follows since a nonzero real numerator in
\(-\operatorname{tr}([H,[H,P_a]]P_b)/(2d)\) is an integer divided by \(2d Q_0^2\).
Also \(Q_0 \le 14d^7\), so

\[
 a_{\min}\ge\frac1{7d^7},\qquad
 b_{\min}\ge\frac1{392d^{15}}.
 \tag{R18}
\]

## R.6. Choosing the actual unitary and positive weights

Choose

\[
 t=2^{-15}d^{-18},\qquad
 U=(I-itH/2)^{-1}(I+itH/2).
 \tag{R19}
\]

This is an exactly Gaussian-rational unitary because \(H\) and \(t\) are rational. Hermiticity of \(H\) gives invertibility of \(I-itH/2\), unitarity, and \(\|U-I\|\le Mt\), where \(M\ge\|H\|\). Scalar spectral calculus and
\(|2 \arctan(x/2)-x|\le |x|^3/12\) also give

\[
 \|U-e^{itH}\|\le M^3t^3/12.
\]

Consequently each normalized transfer correlation differs from the exponential target's correlation by at most \(M^3t^3/6\). At \(Mt\le 1/5\), the exponential conjugation Taylor bounds have linear remainder at most \(4M^2t^2\) and quadratic remainder at most \((8/3)M^3t^3\). After adding the Cayley correction, these are at most \(5M^2t^2\) and \(3M^3t^3\). All transfer signs thus have their first nonzero Taylor signs whenever

\[
 t\le\min\{(5M)^{-1},a_{\min}/(10M^2),b_{\min}/(6M^3)\}.
\]

Using \(M=2d\) and (R18), the smallest lower bound on the right is
\(1/(18816 d^{18})\), larger than (R19). The diagonal correlations are at least \(1-5M^2t^2\ge 4/5>3/4\), anticommuting correlations have magnitude at least \(a_{\min} t/2\), and commuting off-diagonal correlations have magnitude at least \(b_{\min} t^2/2\). In particular

\[
 \sigma\ge\frac1{784\cdot2^{30}d^{51}}
           \ge2^{-40}d^{-51}.
\]

The diagonal gauge coefficients match the positive diagonal transfer signs, and (R14)--(R16) show every nonzero off-diagonal gauge coefficient matches its actual target transfer sign.

At each nonzero coefficient of \(G_0\), retain that coefficient. At every zero cross coordinate, insert

\[
 \xi\operatorname{sign}(c_{ab}(U)),\qquad
 \xi=\frac{\varepsilon}{8N^2}>0.
\]

The absolute values of these coefficients define \(w_{ab}\). Then \(G_U\) is the *actual* weighted sign operator of the constructed target, and all measured radii are strictly positive. Give every output-local coordinate weight \(\ell=1+c/d\).

Since \(\varepsilon \ge 1/(72d^2)\), every cross weight is at least
\(\xi \ge 1/(576d^6)\); every nonzero supported gauge coefficient is larger than this lower bound and at most one. Equation (R12) gives \(W\le 3d^2\). This proves (R1).

Let \(T=I\otimes U^T\). It sends \(\phi\) to \(\phi_U\) and preserves output marginals. The weighted score pullback satisfies

\[
 \|T^*G_UT-G_0\|
 \le N^2\xi+2C_0\|U-I\|
 \le\frac{\varepsilon}8+2C_0Mt
 \le\frac{\varepsilon}4.
 \tag{R20}
\]

For the last inequality use \(C_0\le 3d^2/2\), \(M\le 2d\), (R19), and
\(\varepsilon\ge 1/(72d^2)\). Equations (R9) and (R20), with the unchanged output-local penalty, prove (R3)--(R4) at \(Q_U=TQ_*T^*\).

Finally, compactness gives a maximizing normalized obstruction. Freeze its output marginal and maximize the remaining linear objective on that fiber. At an extreme point of rank \(r\), the marginal map on its Hermitian supported matrices must be injective, whence \(r^2\le d^2\). Thus a maximizing obstruction of rank at most \(d\) exists. As every smaller rank has negative score and (R4) is positive, the smallest rank among maximizing obstructions is exactly \(d\) in this family. This does not exclude other maximizing obstructions of larger rank. This final rank-reduction step is classical and inherited, not a separate novelty claim.

## R.7. Finite-radius consequences and scope

Let the experimental box center differ from the target by \(e_{ab},e_a\), with

\[
 |e_{ab}|\le\kappa\rho w_{ab},\qquad
 |e_a|\le\kappa\rho\ell_a.
\]

For a PSD dual slack \(S\) (not required to be target-orthogonal), the complete affine-box certificate is

\[
 B_{\rho,e}(S)=1-\operatorname{tr}(C_US)
 +\frac1D\left(\sum_{a,b}e_{ab}(c_{ab}-s_{ab})-\sum_ae_as_a\right)
 -\frac\rho D\left(\sum_{a,b}w_{ab}|c_{ab}-s_{ab}|+\sum_a\ell_a|s_a|\right),
\]

where \(s_{ab}=\operatorname{tr}(S O_{ab})\) and \(s_a=\operatorname{tr}(S L_a)\). \(B_{\rho,e}(0)\) is exactly the positivity-free linear bound.

The earlier finite-radius transfer theorem applies with
\(r=d-1\), \(\gamma_-=\gamma_+=3\varepsilon/4\), and
\(\bar\gamma=3 \varepsilon/4-\kappa W\). Its proof bounds arbitrary off-target slacks by compressing them to \(\phi_U^\perp\), controlling trace distance by \(2\sqrt{\operatorname{tr}(C_UQ)}\), and completing the square. It gives

\[
 \max_{\substack{S\succeq0\\\operatorname{rank}S\le d-1}}
 B_{\rho,e}(S)=B_{\rho,e}(0)
\]

provided

\[
 \rho\le\frac{D\bar\gamma}{(1+\kappa)^2W^2}.
\]

The rank-\(d\) slack \(S=\sigma Q_U\) improves the bound by at least
\(\rho \sigma \bar\gamma/D\). No rank restriction on the local marginal has been assumed.

For explicit dimension-uniform parameters, take

\[
 0\le\kappa\le2^{-10}d^{-4},\qquad
 0<\rho\le2^{-12}d^{-4}.
\]

Then \(\bar\gamma\ge 1/(192d^2)\), \((1+\kappa)^2\le 2\), and the radius condition holds because its right side is at least \(1/(3456d^4)\). Therefore

\[
 B_{\rho,e}(\sigma Q_U)-B_{\rho,e}(0)
 \ge2^{-48}\rho d^{-55}>0.
 \tag{R21}
\]

At the particular radius \(\rho=2^{-12} d^{-4}\), this lower bound is \(2^{-60} d^{-59}\). These constants establish finite inverse-polynomial robustness in Hilbert dimension; they do not claim a practical laboratory advantage.

### Optional statistical interpretation

There are \(K=N^2+N=d^2(d^2-1)< d^4\) measured coordinates. At the ideal target channel, measure each corresponding bounded Pauli outcome independently and use its empirical mean as the box center. With \(\rho=2^{-12} d^{-4}\), \(\kappa=2^{-10} d^{-4}\), the smallest permitted mean error is at least \(2^{-32} d^{-14}\), by (R1). Thus

\[
 m\ge 2^{65}d^{28}\log(2K/\delta)
\]

shots per coordinate suffice by the elementary Hoeffding bound and a union bound to put *all* centers within the above robust separation neighborhood with probability at least \(1-\delta\). The same event makes the stated boxes valid confidence intervals for the ideal channel. Total cost is at most \(K\) times the ceiling of this number, hence polynomial in \(d\) (and exponential in qubit count). The event then certifies the rank separation (R21) for the actual observed boxes.

This is merely a sufficient existence bound. It is neither an optimal sampling theorem nor a lower bound against general quantum-verification protocols. It is legitimate only under the stated target/noise-center condition; arbitrary unknown channels need not yield centers close to this particular target. The mathematical rank separation itself is deterministic and does not depend on this statistical interpretation.

## R.8. Checks, attribution, and remaining questions

The coefficient/sign construction was recomputed in exact Gaussian-integer arithmetic for \(d=4,8,16\). The number of required ordered off-diagonal pairs was \(18,210,1890\), respectively, and the minimum absolute required second-order coefficients were exactly \(3/2,5/4,9/8\), agreeing with \((d+2)/d\). Valid rational perturbations were actually constructed for all three dimensions; every nonidentity first-order coefficient and every commuting off-diagonal second-order coefficient was checked nonzero, and all displayed parameter bounds were checked using exact fractions. In dimensions four and eight the actual Cayley unitary was also constructed as a Gaussian-integer numerator over a common integer denominator. Exact unitarity, all \(225\) and \(3969\) actual nonzero cross correlations, all required coefficient signs and the explicit actual-correlation lower bound were checked. The denominator bit lengths were \(554\) and \(1496\); no floating-point matrix exponential or thresholding was used. The source is `verify_rank_realization.py` and its output is `rank_realization_checks.json`. These finite checks are diagnostics, not the proof for all dimensions.

The physical dual score and its relation to the local fidelity slope come from Savadatti and Zhang [SZ]. The rank-at-most-\(d\) extreme-point argument is classical. The support state and gauge are inherited from the preceding support construction reproduced in Supplement S. The new exact realization, uniform full-penalty lower-rank exclusion, dimension-dependent positive weights and inverse-polynomial physical parameters close the previous general-dimension realizability gap.

This theorem leaves the original equal-weight full-support conjecture, optimal noise/gain constants, deterministic polynomial-time construction of the generic perturbation, and experimentally efficient measurement allocation open. It does not assert that rank \(d\) is enough to obtain the *globally optimal finite-radius* SDP bound: it is enough to obtain a strict finite-radius improvement, and all smaller ranks are excluded in this family. The exact optimal-rank claim refers to the normalized local obstruction problem.

# Global joint allocation in the coordinate confidence model

## B.1. The quantity being optimized

Let \(d=2^n\), \(D=d^2=2^m\), and \(m=2n\), with \(n\ge1\). There is one independently sampled setting for each Pauli coordinate that is nonidentity on the output register. Thus the fixed measurement architecture has \(M=D(D-1)\) coordinates. Write \(O_i\) for these observables, including output-local observables. A target-tight physical certificate is a decomposition

\[
C_U=\sum_i y_iO_i+I\otimes\Lambda+S,
\qquad S\succeq0,\qquad S\phi_U=0,
\tag{B1}
\]

where \(\Lambda\) is Hermitian and the coefficients \(y_i\) are real. Define, for \(p>0\),

\[
\Gamma_p(U)=\inf_{(B1)}\left(\sum_i|y_i|^p\right)^{1/p}.
\tag{B2}
\]

This is a cost of globally valid physical certificates, not a restriction to a preselected family of slacks. Its statistical interpretation is particularly direct at \(p=2/3\). If coordinate \(i\) receives \(N_i\) samples, a simultaneous Hoeffding confidence region uses radii \(\kappa_M/\sqrt{N_i}\), where \(\kappa_M=\sqrt{2\log(2M/\delta)}\). At ideal centers, the certificate's loss is \(\kappa_M\sum_i|y_i|/\sqrt{N_i}\). Minimizing the continuous total budget subject to loss at most \(\epsilon\) gives

\[
N_{\mathrm{box}}(y,\epsilon,\delta)
=\frac{\kappa_M^2}{\epsilon^2}
 \left(\sum_i|y_i|^{2/3}\right)^3.
\tag{B3}
\]

Indeed the Lagrange equations give \(N_i\) proportional to \(|y_i|^{2/3}\), and substitution gives (B3); zero coefficients need no samples. Integer rounding and nonideal observed centers are outside this continuous ideal-centered identity. The fixed-certificate formula is due to Savadatti and Zhang [SZ, Section IX.3]; the question here is its global optimization over every decomposition (B1). The common confidence factor is kept fixed when comparing certificates in the same architecture.

The affine comparison \(\Gamma_{p,\mathrm{lin}}\) imposes \(S=0\). It is not the cost of every possible linear statistical estimator. In particular, direct fidelity estimation [FL] and pass/fail verification [PLM, DHZ] have different confidence constructions and cannot be subjected to a lower bound proved only for (B2).

## B.2. Exact reduction to a weighted binary cover

**Theorem B1 (global parity-cover representation).** At any Clifford target, every \(p>0\) satisfies

\[
\Gamma_p=
\min\left\{\left(\sum_{a\in\mathbb F_2^m\setminus\{0\}}y_a^p\right)^{1/p}:
y_a\ge0,\quad
\sum_{a:a\cdot x=1}y_a\ge\frac12
\text{ for all }x\ne0\right\}.
\tag{B4}
\]

The reduction includes all physical certificates in (B1), with arbitrary positive semidefinite slack and arbitrary reference gauge.

**Proof.** Clifford conjugation permutes the measured Pauli coordinates and changes some signs, without changing their absolute coefficient cost. It therefore suffices to consider the identity target. Let

\[
T_a=P_a\otimes P_a^T,\qquad a\in\mathbb F_2^m,
\qquad C_I=D^{-1}\sum_aT_a.
\]

The phases cancel between the two tensor factors, giving the abelian representation \(T_aT_b=T_{a+b}\). Its common eigenbasis is the Bell basis. After an invertible relabeling of the eigenvectors, \(T_a\) has eigenvalue \((-1)^{a\cdot x}\) on vector \(x\); the target corresponds to \(x=0\).

Average (B1) under conjugation by the group \(\{T_a\}\). The target, positivity and target orthogonality are preserved. The average deletes every measured Pauli coefficient outside this group and maps \(I\otimes\Lambda\) to a scalar multiple of the identity. Consequently the cost cannot increase for any \(p>0\): this assertion uses exact deletion of coordinates, not convexity of the nonconvex \(\ell_p\) expression.

Write the remaining certificate observable as
\(A=y_0I+\sum_{a\ne0}y_aT_a\). Target tightness gives \(y_0=1-\sum_{a\ne0}y_a\). On Bell vector \(x\ne0\), its eigenvalue is

\[
1-2\sum_{a:a\cdot x=1}y_a.
\]

Since \(C_I\) vanishes on these vectors, \(S=C_I-A\succeq0\) is equivalent to the inequalities in (B4). Replacing negative coefficients by zero preserves every inequality and decreases the cost; resetting \(y_0\) preserves target tightness. Conversely, every feasible nonnegative cover defines \(A\), hence a slack \(C_I-A\succeq0\) annihilating the target. This proves equality of the two optimization problems. The cover is nonempty, and its objective has bounded sublevel sets, so a minimum exists. \(\square\)

In coding language, a support of \(k\) binary columns with minimum nonzero syndrome weight \(h\) yields a feasible cover with weight \(1/(2h)\) on each column. Thus its cost is \(k^{1/p}/(2h)\) when the columns are distinct. Repeated columns can be merged; for \(0< p<1\), merging does not increase the objective. This correspondence concerns a global nonconvex coefficient cost. The stabilizer diagonalization and the use of stabilizer generators themselves are established techniques [KKL, DHZ].

## B.3. Matching dimension laws and the change at p=1

**Theorem B2 (global cost in every Clifford dimension).** For \(0< p<1\),

\[
\frac{(m-1)^{(1-p)/p}}
 {2p(1-p)^{(1-p)/p}}
\le\Gamma_p\le2(8m)^{(1-p)/p}.
\tag{B5}
\]

For \(p\ge1\),

\[
\Gamma_p=\frac{(D-1)^{1/p}}D.
\tag{B6}
\]

In particular, in the simultaneous-coordinate Hoeffding model,

\[
\frac{27}{16}(m-1)\le\Gamma_{2/3}^2\le32m,
\qquad
\Gamma_{2/3,\mathrm{lin}}^2=\frac{(D-1)^3}{D^2},
\tag{B7}
\]

and the affine-to-physical continuous budget ratio is \(\Theta(D/\log D)\).

**Proof of the lower bound.** Sort the nonnegative weights as \(y_1\ge\cdots\ge y_{D-1}\). Some nonzero syndrome annihilates the first \(m-1\) column labels. Its cover constraint implies that the remaining weights have total mass at least \(1/2\), so \(t=y_m>0\). Because \(p-1<0\), every positive tail weight satisfies \(y_j^p\ge y_jt^{p-1}\). Hence

\[
\sum_jy_j^p\ge(m-1)t^p+\frac12t^{p-1}.
\tag{B8}
\]

The right side is minimized at \(t=(1-p)/(2p(m-1))\); its minimum is
\(2^{-p}(m-1)^{1-p}/[p^p(1-p)^{1-p}]\). Taking the \(p\)-th root proves the lower bound in (B5). This bound is against all physical certificates because (B4) was an equality, not an ansatz restriction.

**Proof of the upper bound.** Select \(k=8m\) independent uniformly random columns in \(\mathbb F_2^m\). For any fixed nonzero \(x\), its syndrome weight has distribution \(\operatorname{Bin}(k,1/2)\). Hoeffding's inequality bounds the probability of weight below \(k/4\) by \(e^{-k/8}\). Thus

\[
\Pr\{\exists x\ne0:\text{syndrome weight}< k/4\}
\le(2^m-1)e^{-m}<1.
\tag{B9}
\]

A successful multiset therefore exists. Give every occurrence weight \(2/k\), discard zero columns, and merge repeated columns. Every cover constraint remains valid; for \(p<1\), merging decreases or preserves the sum of \(p\)-th powers. The cost is at most \([k(2/k)^p]^{1/p}=2k^{(1-p)/p}\), proving (B5). The argument is an existence proof accompanied by a finite search. Exhaustive syndrome verification takes time exponential in \(m\), or polynomial in \(D\); no efficient-in-qubit-count optimizer is claimed.

**Proof in the convex regime.** Sum all \(D-1\) cover constraints. Every nonzero column occurs in exactly \(D/2\) of them, yielding \(\sum_ay_a\ge(D-1)/D\). Jensen's inequality for \(p\ge1\) gives

\[
\sum_ay_a^p\ge(D-1)\left(\frac1D\right)^p.
\]

Uniform coefficients \(y_a=1/D\) attain the bound and every cover inequality at equality. For \(p>1\), strict convexity makes this optimizer unique. This proves (B6). With \(S=0\), orthogonality of the Pauli basis fixes all measured coefficients to \(1/D\) on the \(D-1\) nonidentity stabilizers, and to zero elsewhere, giving the affine expression in (B7). Substituting \(p=2/3\) into (B5) gives the two displayed constants. \(\square\)

At \(p=1\) the physical and affine optima coincide, even though they differ by an unbounded factor for every fixed \(p<1\). Equal-shot \(\ell_1\) sensitivity at a Clifford target can therefore miss the substantial improvement visible after joint allocation. This conclusion depends on the specified confidence model; it is compatible with dimension-independent direct fidelity estimation of stabilizer targets [FL].

## B.4. A separation on full-support neighborhoods

**Theorem B3 (nearby full-support targets).** If
\(\|U-I\|_{\mathrm{op}}\le1/(2D^{3/2})\), then

\[
\Gamma_{2/3}(U)^2\le256m,
\qquad
\Gamma_{2/3,\mathrm{lin}}(U)^2
\ge\frac{(D-1)^3}{4D^2}.
\tag{B10}
\]

Consequently the affine-to-physical budget ratio is at least
\((D-1)^3/(1024mD^2)\) throughout that ball. The ball contains an open dense subset of full-support targets, and the same assertion holds about any Clifford target after Clifford covariance.

**Proof.** Transport a code certificate from Theorem B2 by \(T=I\otimes U^T\), so \(T\phi_I=\phi_U\). For each selected stabilizer, its image has the same output Pauli and a traceless reference Pauli rotated by \(U\). It expands into at most \(D-1\) cross coordinates in this single output row. If \(\eta=\|U-I\|_{\mathrm{op}}\), the original diagonal coefficient has absolute value at most one, and each other coefficient has absolute value at most \(2\eta\). The latter follows from
\(\|U^*PU-P\|_{\mathrm{op}}\le2\eta\) and normalized trace duality. Distinct selected stabilizers have distinct output rows. Therefore, for \(p=2/3\),

\[
\sum_{a,b}|y_{ab}(U)|^p
\le\bigl[1+(D-2)(2\eta)^p\bigr]\sum_a y_a^p
\le2\sum_a y_a^p.
\tag{B11}
\]

Squaring the \(p\)-norm raises this factor to \(2/p=3\), and (B7) gives \(256m\). The transported slack is positive and target-orthogonal, so it is a valid member of the full optimization (B2).

For the affine certificate, the coefficients are uniquely \(R_{ab}(U)/D\), where \(R_{ab}=d^{-1}\operatorname{tr}(U^*P_aUP_b)\). The \(D-1\) diagonal transfer coefficients satisfy \(R_{aa}\ge1-2\eta\ge1/2\). Retaining just these terms in the cost gives the second bound in (B10).

Every transfer coefficient is a real-analytic function on the connected unitary group and is nonzero somewhere: Clifford conjugation can map any nonidentity Pauli to any other. A nonzero real-analytic function has a zero set of measure zero and empty interior. The finite union of these zero sets has the same properties; its complement is open, dense and of full Haar measure. Thus full support holds generically inside the stated ball. \(\square\)

The radius decreases as \(D^{-3/2}\). This theorem gives bounds, not an exact non-Clifford formula. It does not impose a useful lower bound on every nonzero correlation throughout the ball. The quantitative sign-realization construction in Theorem R serves that distinct purpose. The equal-norm separation is addressed separately in Section C. No lower bound for unrestricted quantum verification is asserted.

# C. Exponential separations at exactly equal stabilizer norm

The global certificate question in [SZ, Section IX.4] asks whether the stabilizer norm determines the optimized measurement cost. The following result answers this in the negative with a dimension-growing separation between full-support targets. It also gives a finite physical confidence-region distinction that does not depend on a statistical allocation formula.

Let \(d=2^n\), \(D=d^2\), and define

\[
s(U)=\|C_U\|_{\rm st}
=\frac{1+\sum_{a,b\ne0}|c_{ab}(U)|}{D}.
\tag{C7}
\]

For a fixed partition \(\mathcal G\) of the measured coordinates into compatible settings, write

\[
\Gamma_{\mathcal G}(U)=\inf_{(B1)}
\left[\sum_{G\in\mathcal G}
 \left(\sum_{i\in G}|y_i|\right)^{2/3}\right]^{3/2}.
\tag{C8}
\]

Singleton groups recover \(\Gamma_{2/3}\). This is the fixed-partition shared-setting functional of [SZ]; overlapping settings and covariance-sensitive estimators are different optimization problems. Let \(L_U(\rho)\) be the exact minimum fidelity over all physical channel Choi states in the ideal-centered box of common radius \(\rho\) on every output-nonidentity Pauli coordinate.

**Theorem C (equal norm, different physical certification).** For every \(n\ge32\), put

\[
k=\lfloor n/2\rfloor,\qquad q=2^k,\qquad
\mu_n=\frac{16\sqrt{\log q}}q,\qquad \rho_n=2\mu_n.
\tag{C9}
\]

There are two full-support unitary targets \(U_{\rm c},U_{\rm h}\) on \(n\) qubits with exactly equal stabilizer norm, such that

\[
s(U_{\rm c})=s(U_{\rm h}),\qquad
\Gamma_1(U_{\rm c})\le\frac{5n}{2},\qquad
\Gamma_1(U_{\rm h})\ge\frac{1-q^{-2}}{2\mu_n}.
\tag{C10}
\]

The same two targets work simultaneously for every common fixed compatible partition \(\mathcal G\), with

\[
\Gamma_{\mathcal G}(U_{\rm c})^2\le\frac{729n^3}{2},
\qquad
\Gamma_{\mathcal G}(U_{\rm h})^2
\ge\frac{(1-q^{-2})^2}{4\mu_n^2}.
\tag{C11}
\]

In particular their physical slope ratio is
\(\Omega(2^{n/2}/n^{3/2})\), and their optimized continuous budget ratio, in each such fixed architecture, is
\(\Omega(2^n/n^4)\). At the common finite radius \(\rho_n\),

\[
L_{U_{\rm c}}(\rho_n)\ge1-5n\mu_n>\frac34,
\qquad
L_{U_{\rm h}}(\rho_n)\le q^{-2}\le2^{-32}.
\tag{C12}
\]

As \(n\to\infty\), the first lower bound tends to one and the second upper bound tends to zero. Despite this difference, the positivity-free affine fidelity bounds of the two targets are identical for every \(\rho\):

\[
L_{\rm lin}(\rho)
=1-\rho\left(s(U_{\rm c})-\frac1D\right)
=1-\rho\left(s(U_{\rm h})-\frac1D\right).
\tag{C13}
\]

Here the slope interpretation of \(\Gamma_1\) uses the complete unit-weight, ideal-centered Pauli interface. The budget comparison retains the source's simultaneous-coordinate confidence construction. The finite-radius inequalities (C12) are statements about the full physical semidefinite problem itself.

## C.1. Proof strategy and dependencies

We use four ingredients, proved below. A physical comparison state lower-bounds the coefficient cost of every target-tight certificate. A concentration argument supplies a unitary on \(k\) qubits whose Pauli correlations are uniformly small. Tensoring it with an identity channel leaves a legal comparison channel that depolarizes only the first factor; this channel remains close in every measured coordinate after an arbitrarily small generic perturbation. On the other side, a product of one-qubit rotations has a short certificate from the sum of local target projectors, while its stabilizer norm ranges continuously over an interval covering the hard target's norm. A finite-exception argument then makes both targets full support while preserving exact equality of their norms.

The concentration inequality and the local-projector method are established ingredients. The conclusions specific to this construction are the exact level matching with full support, the simultaneous architecture-independent separation within the fixed-partition model, and the finite physical confidence-region distinction. The argument does not turn a numerical approximation of two norms into an equality.

## C.2. Completion of the theorem from the component lemmas

Let \(V\in U(q)\) satisfy the flatness lemma below, and set \(U_0=V\otimes I_{2^{n-k}}\). Its norm obeys
\(1< s(U_0)< q<(3/2)^n\). Take a nonempty full-support open neighborhood inside an arbitrarily small neighborhood of \(U_0\), with every target at distance at most \(\eta_{\rm h}\le\mu_n/2\). Continuity also permits this neighborhood to lie inside \(1< s(U)<(3/2)^n\). The comparison state from (C4) applies to every target in this neighborhood, so (C6) gives the hard side of (C10), and the state itself gives the hard side of (C12).

The exact matching lemma below chooses \(U_{\rm h}\) in this neighborhood and a full-support perturbation \(U_{\rm c}\) of a product rotation with the same value of \(s\). The perturbation on the cheap side can be chosen at most \(1/(2D^{3/2})\). Its certificate gives \(\Gamma_1(U_{\rm c})\le5n/2\) and \(\Gamma_{2/3}(U_{\rm c})^2\le729n^3/2\). Thus the cheap side of (C10) holds, and the same certificate yields
\(L_{U_{\rm c}}(\rho)\ge1-(5n/2)\rho\) for every \(\rho\ge0\).

For any nonnegative vector, grouping coordinates cannot increase its \(\ell_p\) expression when \(0< p<1\), while that expression is at least its \(\ell_1\) norm. Applied to the absolute coefficients of each individual certificate, this gives

\[
\sum_i|y_i|
\le\left[\sum_{G\in\mathcal G}
\left(\sum_{i\in G}|y_i|\right)^{2/3}\right]^{3/2}
\le\left(\sum_i|y_i|^{2/3}\right)^{3/2}.
\tag{C14}
\]

The hard lower bound therefore holds for every grouped certificate, and the single cheap certificate supplies the upper bound for every grouping. This proves (C11) simultaneously, without choosing new targets for different partitions. Since \(q^2\) is either \(2^n\) or \(2^{n-1}\), and \(\log q=\Theta(n)\), the claimed ratios follow from (C10)–(C11).

For the explicit nonvacuous inequality in (C12), it is enough to prove the weaker bound \(9n\mu_n<1/4\). On either parity subsequence, with \(n=2k\) or \(2k+1\), the quantity \(144n\sqrt{k\log2}/2^k\) decreases for \(k\ge16\): its successive ratio is at most \((1+1/k)^{3/2}/2<1\). Its largest value for \(n\ge32\) occurs at \(n=33\). Using \(\log2<7/10\) and \(\sqrt{16\log2}<27/8\) bounds that value by
\(16038/65536<1/4\). Thus \(1-5n\mu_n>3/4\), and \(q^{-2}\le2^{-32}\). Finally, the exact affine formula (C13) follows from independent coordinate minimization, or from [SZ]'s affine certificate formula. Equality of the stabilizer norms makes the two affine bounds identical. The complete dual formula identifies \(\Gamma_1\) with the first-order physical slope, as reproduced in Supplement S.W. \(\square\)

## C.3. Interpretation and limits

Theorem C shows that the stabilizer norm can fail by an exponentially growing factor as a predictor of optimized physical certification cost, even after restricting to full-support targets and fixing the same measurement grouping. The finite-radius statement is stronger than a difference in derivatives: the same scalar norm and the same per-coordinate error radius can accompany an almost perfect physical guarantee or a feasible channel of almost zero target fidelity.

The targets are existence constructions near different product structures. The exact norm equality is obtained analytically; no efficient deterministic synthesis algorithm or explicit uniformly conditioned high-dimensional matrix list is supplied. The arbitrary small perturbations guarantee full support but not a lower bound on every correlation in this theorem. The separate rank construction in Section R supplies such quantitative nonzero-correlation bounds for a different family. The radius in (C9) decreases with dimension, and the result concerns the specified complete Pauli information. It is not a lower bound against all direct fidelity estimators, randomized tests or overlapping-setting covariance designs.

The source's finite two-qubit equal-norm robustness separation [SZ, Section VI] is acknowledged as prior work. The new conclusions are the dimension-growing separation of the globally optimized costs, its persistence for every fixed compatible partition, and the near-one versus near-zero finite physical bounds. The original equal-weight full-support two-qubit positivity conjecture remains open.

## C.4. The comparison-state lemma

Let \(C_U\) be a unitary Choi projector on a system of dimension \(d\), let \(O_i\) run over all Paulis nonidentity on the output, and let \(\tau\) be any physical channel Choi state. Define

\[
\Delta(U,\tau)=\max_i|\operatorname{tr}[(C_U-\tau)O_i]|,
\qquad f(U,\tau)=\operatorname{tr}(C_U\tau).
\tag{C1}
\]

If \(\Delta>0\), then for every \(0< p\le1\),

\[
\Gamma_p(U)\ge\frac{1-f(U,\tau)}{\Delta(U,\tau)}.
\tag{C2}
\]

Indeed, for any target-tight certificate put \(A=C_U-S=\sum_i y_iO_i+I\otimes\Lambda\). Then \(\operatorname{tr}(C_UA)=1\) and \(\operatorname{tr}(\tau A)\le\operatorname{tr}(\tau C_U)=f\) because \(S\succeq0\). Both \(C_U\) and \(\tau\) have reference marginal \(I/d\), so the reference-gauge contribution cancels. Therefore

\[
1-f\le\sum_i y_i\operatorname{tr}[(C_U-\tau)O_i]
\le\Delta\sum_i|y_i|
\le\Delta\left(\sum_i|y_i|^p\right)^{1/p}.
\]

Taking the infimum gives (C2). If \(\Delta=0\), completeness of the output-nonidentity Pauli coordinates and equality of the reference marginal imply \(C_U=\tau\), hence \(f=1\); no positive-over-zero lower bound is asserted.

For \(\Delta>0\), the same comparison has a direct physical interpretation. Let \(L_U(\rho)\) be the minimum target fidelity among all physical Choi states with
\(|\operatorname{tr}[(X-C_U)O_i]|\le\rho\) for every measured coordinate. The convex mixture \(X_t=(1-t)C_U+t\tau\) is feasible whenever \(0\le t\le1\) and \(t\Delta\le\rho\). Consequently

\[
L_U(\rho)\le1-\min\{\rho/\Delta,1\}(1-f).
\tag{C3}
\]

In particular \(L_U(\rho)\le f\) whenever \(\rho\ge\Delta\). Conversely any target-tight coefficient vector gives \(L_U(\rho)\ge1-\rho\sum_i|y_i|\). These are deterministic statements about actual physical channels in the confidence region. They do not invoke the Hoeffding budget interpretation.

### C.4.1. A hard tensor factor and perturbation stability

Write \(d=qr\) and take a \(q\)-dimensional unitary \(V\) whose nonidentity Pauli transfer entries have magnitude at most \(\mu\). Set

\[
U_0=V\otimes I_r,\qquad
\tau=\frac{I_{q^2}}{q^2}\otimes C_{I_r},
\tag{C4}
\]

where tensor factors are regrouped into output-first order. The comparison state is the Choi state of a completely depolarizing channel on the first factor and the identity channel on the other. It is positive, normalized and trace preserving, and \(\|\tau\|_{\rm op}=q^{-2}\).

For a measured Pauli, separate its labels on the two factors. If both labels on the first factor are identity, the target and comparison expectations agree. If precisely one is nonidentity, both expectations are zero. If both are nonidentity, the comparison expectation is zero and the target expectation is a transfer entry of \(V\) times a number in \(\{0,\pm1\}\). Hence

\[
\Delta(U_0,\tau)\le\mu.
\tag{C5}
\]

For any unitary \(U\) with \(\|U-U_0\|_{\rm op}\le\eta\), the normalized target vectors are at Euclidean distance at most \(\eta\), and \(\|C_U-C_{U_0}\|_1\le2\eta\). It follows that

\[
\Delta(U,\tau)\le\mu+2\eta,
\qquad f(U,\tau)\le q^{-2},
\qquad
\Gamma_p(U)\ge\frac{1-q^{-2}}{\mu+2\eta}\quad(0< p\le1).
\tag{C6}
\]

If \(\eta\le\mu/2\), the common radius \(\rho=2\mu\) already contains \(\tau\), giving \(L_U(2\mu)\le q^{-2}\). This argument remains valid after the perturbation needed to obtain full support. The bound is not obtained by treating the maximum transfer entry of \(V\otimes I_r\) as small: that maximum can be one. It uses the difference from a physical comparison state, which cancels the unchanged tensor factor.

## C.5. A unitary with uniformly small nonidentity transfer entries

### C.H.1. Statement and conventions

Let \(q=2^k\), \(k\geq1\), and let \(P_0=I_q,P_1,\ldots,P_{q^2-1}\) be the Hermitian tensor-product Pauli basis. Thus

\[
P_a^*=P_a,\qquad P_a^2=I_q,\qquad
\operatorname{tr}(P_aP_b)=q\delta_{ab},\qquad
\operatorname{tr}P_a=0\quad(a\ne0).
\]

For \(V\in U(q)\), define

\[
R_{ab}(V)=\frac1q\operatorname{tr}(V^*P_aVP_b),
\quad a,b\ne0,
\qquad
\mu(V)=\max_{a,b\ne0}|R_{ab}(V)|.
\tag{H1}
\]

The full transfer matrix has the block form \(\widetilde R(V)=1\oplus R(V)\). In particular, its identity/nonidentity entries vanish necessarily. Here **full support** means that every entry of the nonidentity-to-nonidentity block \(R(V)\) is nonzero. Define the normalized stabilizer norm

\[
s(V)=\frac{1+\sum_{a,b\ne0}|R_{ab}(V)|}{q^2}.
\tag{H2}
\]

**Theorem H.** For every power of two \(q\geq2\), there is a unitary \(V\in U(q)\) such that

\[
0<|R_{ab}(V)|<\mu_q:=\frac{16\sqrt{\log q}}q
\quad\hbox{for every }a,b\ne0,
\tag{H3}
\]

and

\[
1< s(V)\leq
\frac{1+(q^2-1)^{3/2}}{q^2}< q.
\tag{H4}
\]

More precisely, a Haar-random \(V\) has both full support and \(\mu(V)<\mu_q\) with probability at least

\[
1-2q^{-4/3}>0.
\tag{H5}
\]

For \(q\geq128\), \(\mu_q<1/2\). Consequently, for every \(n\geq14\), the choices

\[
k=\lfloor n/2\rfloor,\qquad q=2^k,\qquad
r=2^{n-k},\qquad H_0=V\otimes I_r
\tag{H6}
\]

satisfy

\[
1< s(H_0)=s(V)< q<(3/2)^n,
\qquad \mu(V)<\frac12.
\tag{H7}
\]

The tensor-embedded \(H_0\) is not globally full-support. The bound \(\mu_q\) applies to the \(V\) block; it is not a bound on the maximum of every global nonidentity transfer coefficient. Section C.H.6 records the precise embedded coefficient structure needed for subsequent physical comparisons.

### C.H.2. Verified concentration input and its normalization

The required primary source is:

> E. S. Meckes and M. W. Meckes, *Spectral measures of powers of random matrices*, Electronic Communications in Probability **18** (2013), no. 78, 1–13, DOI [10.1214/ECP.v18-2551](https://doi.org/10.1214/ECP.v18-2551). Author preprint [arXiv:1210.2681v3](https://arxiv.org/pdf/1210.2681), Appendix, Theorem 15 and Corollary 17.

Corollary 17, specialized to one unitary group, gives the following statement. If \(F:U(q)\to\mathbb R\) is \(L\)-Lipschitz for the **unnormalized** Hilbert–Schmidt distance

\[
d_{\rm HS}(U,V)=\|U-V\|_{\rm HS},
\qquad \|A\|_{\rm HS}^2=\operatorname{tr}(A^*A),
\]

then, for Haar \(V\) and \(t>0\),

\[
\Pr\{F(V)-\mathbb EF(V)\geq t\}
\leq \exp\!\left(-\frac{qt^2}{12L^2}\right).
\tag{H8}
\]

The same estimate holds for the negative deviation. This is a statement on \(U(q)\), so no unsupported transfer of a curvature result from \(SU(q)\) is needed.

For completeness, its constants can be checked from Theorem 15. That theorem supplies logarithmic Sobolev constant \(C=6/q\) with the convention

\[
\operatorname{Ent}(g^2)
\leq2C\,\mathbb E|\nabla g|^2.
\]

Set \(g=e^{\lambda F/2}\) and \(M(\lambda)=\mathbb E e^{\lambda F}\). Since \(|\nabla F|\leq L\),

\[
\lambda M'(\lambda)-M(\lambda)\log M(\lambda)
\leq\frac{C\lambda^2L^2}{2}M(\lambda).
\]

For \(h=\log M\), this gives \((h(\lambda)/\lambda)'\leq CL^2/2\). Integrating from zero yields

\[
\log\mathbb E e^{\lambda(F-\mathbb EF)}
\leq\frac{CL^2\lambda^2}{2}.
\]

The Chernoff bound at \(\lambda=t/(CL^2)\) gives \(\exp[-t^2/(2CL^2)]\), which is (H8). Applying the same calculation to \(-F\) gives the other tail. Smoothness suffices for the functions used below, and they are bounded because \(U(q)\) is compact.

### C.H.3. The Pauli Lipschitz constant and the simultaneous tail

Fix \(a,b\ne0\). The function

\[
f_{ab}(V)=\frac1q\operatorname{tr}(V^*P_aVP_b)
\]

is real-valued: if \(A,B\) are Hermitian, then \(\overline{\operatorname{tr}(AB)}=\operatorname{tr}(BA)=\operatorname{tr}(AB)\).

Its Haar mean is zero. Indeed, \(T=\mathbb E[V^*P_aV]\) is unchanged by conjugation by any fixed unitary. Therefore \(T\) is scalar, and its trace is \(\operatorname{tr}P_a=0\), so \(T=0\).

For arbitrary \(U,V\in U(q)\), Hilbert–Schmidt Cauchy–Schwarz gives

\[
\begin{aligned}
|f_{ab}(U)-f_{ab}(V)|
&\leq \frac1q\|U^*P_aU-V^*P_aV\|_{\rm HS}
                   \|P_b\|_{\rm HS}\\
&\leq \frac1{\sqrt q}
 \big(\|(U^*-V^*)P_aU\|_{\rm HS}
      +\|V^*P_a(U-V)\|_{\rm HS}\big)\\
&\leq\frac2{\sqrt q}\|U-V\|_{\rm HS}.
\end{aligned}
\tag{H9}
\]

Here \(\|P_a\|_{\rm op}=1\) and \(\|P_b\|_{\rm HS}=\sqrt q\). Thus (H8), with \(L=2/\sqrt q\), yields

\[
\Pr\{|R_{ab}(V)|\geq t\}
\leq2\exp\!\left(-\frac{q^2t^2}{48}\right).
\tag{H10}
\]

There are \((q^2-1)^2\) ordered pairs of nonidentity Paulis. Independence among their coefficients is neither asserted nor needed. A union bound proves

\[
\Pr\{\mu(V)\geq t\}
\leq2(q^2-1)^2
         \exp\!\left(-\frac{q^2t^2}{48}\right).
\tag{H11}
\]

At \(t=\mu_q=16\sqrt{\log q}/q\),

\[
\Pr\{\mu(V)\geq\mu_q\}
\leq2(q^2-1)^2q^{-16/3}
\leq2q^{-4/3}<1
\qquad(q\geq2).
\tag{H12}
\]

This establishes a positive-probability event with strict upper bounds on all the coefficients. For small \(q\), the stated upper bound can exceed one, but the claim and probability bound remain valid. The asymptotic application uses \(q\geq128\).

### C.H.4. Full support has Haar probability one

Each \(f_{ab}\) is real analytic on the connected real-analytic manifold \(U(q)\). It is not identically zero: both \(P_a\) and \(P_b\) have eigenvalues \(+1\) and \(-1\), each with multiplicity \(q/2\). A unitary can map the corresponding eigenspaces so that \(V^*P_aV=P_b\), and then \(f_{ab}(V)=q^{-1}\operatorname{tr}P_b^2=1\).

A nonzero real-analytic function on a connected real-analytic manifold has a measure-zero zero set for any smooth positive volume density. One primary source for the Euclidean-chart statement is B. S. Mityagin, *The Zero Set of a Real Analytic Function*, [arXiv:1512.07276](https://arxiv.org/pdf/1512.07276), Proposition 0. The chart argument is also short enough to include here.

At any zero \(x\) of a nontrivial analytic function in a connected chart, some finite-order derivative is nonzero. Otherwise its convergent Taylor series would vanish near \(x\), and analytic continuation on the connected manifold would make the original function identically zero. Choose a nonzero derivative of minimal positive order, say \(\partial^\alpha f(x)\ne0\). With \(\alpha_j>0\), put \(\beta=\alpha-e_j\). Minimality gives \(\partial^\beta f(x)=0\), while \(\partial_j\partial^\beta f(x)\ne0\). Thus \(x\) lies in the regular zero locus of \(\partial^\beta f\). The implicit function theorem makes that locus locally a codimension-one graph, hence a null set. There are only countably many multi-indices and a countable cover by such neighborhoods. The zero set is null in each chart. A countable chart cover and the smooth Haar density give Haar nullity on \(U(q)\).

Consequently,

\[
\Pr\{\exists a,b\ne0:R_{ab}(V)=0\}=0.
\tag{H13}
\]

Intersecting this full-measure event with (H12) proves (H3) and (H5). It also shows that the desired matrices occupy a nonempty open subset of \(U(q)\): all the finitely many inequalities in (H3) are strict and their functions are continuous. No finite-dimensional numerical experiment is used as an existence proof.

### C.H.5. Stabilizer-norm bounds

Write \(N=q^2-1\). Conjugation by \(V\) is an orthogonal transformation of the real vector space of traceless Hermitian matrices, equipped with inner product \(q^{-1}\operatorname{tr}(AB)\). Hence \(R(V)\) is a real orthogonal \(N\)-by-\(N\) matrix and

\[
\sum_{a,b\ne0}R_{ab}(V)^2=N.
\]

Applying Cauchy–Schwarz to its \(N^2\) entries gives

\[
\sum_{a,b\ne0}|R_{ab}(V)|\leq N^{3/2}.
\]

Moreover,

\[
1+(q^2-1)^{3/2}
<1+q(q^2-1)=q^3-q+1< q^3
\qquad(q>1),
\]

which proves the upper bounds in (H4). This bound holds for every unitary, independently of concentration.

Every row has Euclidean norm one, so its \(\ell_1\) norm is at least one. If all entries in that row are nonzero and \(N>1\), its \(\ell_1\) norm is strictly greater than one, because

\[
\left(\sum_b|R_{ab}|\right)^2
=1+2\sum_{b< c}|R_{ab}R_{ac}|>1.
\]

Our full-support \(R(V)\) therefore has total \(\ell_1\) mass greater than \(N\), and \(s(V)>1\). No separate classification of Clifford unitaries is required for this strict inequality.

One optional bound is also available directly from (H3): since \(x^2\leq\mu(V)|x|\) entrywise,

\[
s(V)\geq\frac{1+N/\mu(V)}{q^2}
>\frac{1+N/\mu_q}{q^2}.
\tag{H14}
\]

The matching argument needs only \(1< s(V)< q\), so it need not rely on (H14).

#### C.H.5.1. The hard family has a nondegenerate interval of norm values

There is also a useful flexibility statement for exact norm matching: on every nonempty open set of full-support unitaries, the function \(s\) is nonconstant, and its image contains a nondegenerate interval. In particular, this applies to the open set described by (H3).

To prove it, take a sufficiently small connected open neighborhood \(B\) inside that set. All coefficient signs are constant on \(B\), say \(\epsilon_{ab}\in\{-1,1\}\), so

\[
q^2s(V)-1=F(V):=\sum_{a,b\ne0}\epsilon_{ab}R_{ab}(V)
\qquad(V\in B).
\tag{H16}
\]

If \(s\) were constant on \(B\), real-analytic continuation would make the analytic function \(F\) constant on all of the connected group \(U(q)\). Its Haar mean is zero by the mean calculation in Section C.H.3, so that constant would have to be zero. But on \(B\), \(F(V)=\sum_{a,b\ne0}|R_{ab}(V)|>0\), a contradiction. Hence \(s\) takes at least two values on \(B\). Its continuity and connectedness of \(B\) imply that its image contains the interval between them. This lemma allows a matching argument to avoid finitely many exceptional norm values without claiming that every prescribed norm level is generically full-support.

### C.H.6. Embedding, dimension threshold, and the precise scope of flatness

For any two unitary matrices \(A,B\), their full Pauli-transfer matrices tensorize, up to harmless ordering of basis elements:

\[
\widetilde R(A\otimes B)
=\widetilde R(A)\otimes\widetilde R(B).
\]

The entrywise \(\ell_1\) sum is multiplicative under a tensor product, as is the square of Hilbert-space dimension. Therefore the definition (H2), including the identity coefficient, gives

\[
s(A\otimes B)=s(A)s(B).
\]

Since \(\widetilde R(I_r)\) is an identity matrix of size \(r^2\), \(s(I_r)=r^2/r^2=1\). Thus \(s(H_0)=s(V)\). Also

\[
q=2^{\lfloor n/2\rfloor}\leq(\sqrt2)^n<(3/2)^n,
\]

where \(\sqrt2<3/2\) follows from \(2<9/4\).

The function \(x\mapsto\sqrt{\log x}/x\) is decreasing for \(x>\sqrt e\), and

\[
\mu_{128}
=\frac{\sqrt{7\log2}}8
<\frac{\sqrt7}8<\frac12.
\]

For every \(n\geq14\), \(q=2^{\lfloor n/2\rfloor}\geq128\), proving the threshold and (H7).

The exact embedded transfer coefficients, with \(a,b\) indexing the \(q\) subsystem and \(\alpha,\beta\) the \(r\) subsystem, are

\[
\widetilde R_{(a,\alpha),(b,\beta)}(H_0)
=\widetilde R_{ab}(V)\delta_{\alpha\beta}.
\tag{H15}
\]

Thus coefficients with \(a=b=0\), \(\alpha=\beta\ne0\) equal one. When \(a,b\ne0\), the coefficient magnitude is either zero or at most \(\mu(V)<\mu_q\). When exactly one of \(a,b\) is zero, the coefficient vanishes. These distinctions are necessary when constructing a comparison channel that depolarizes only the \(q\) subsystem: that comparison preserves the coefficients equal to one and changes only the flat nonidentity coefficients. This note does not claim that \(H_0\) has globally small maximum transfer coefficient or that it already has global full support.

The subsequent perturbation of \(H_0\) to a globally full-support unitary, preservation of a physical comparison state inside a finite Pauli box, and exact matching with the norm of a cheap target are separate arguments. The inputs supplied by this note are the strict bounds (H3), the open full-support event on \(U(q)\), the interval \(1< s(H_0)<(3/2)^n\), and the coefficient formula (H15).

## C.6. Product certificates and exact full-support norm matching

### C.E.1. The physical interface and the relevant costs

Let \(d=2^n\), \(D=d^2\), \(N=D-1\), and let \(P_0=I_d,P_1,\ldots,P_N\) be the Hermitian \(n\)-qubit Paulis. Put

\[
\phi_U=\operatorname{vec}(U)/\sqrt d,\qquad C_U=|\phi_U\rangle\langle\phi_U|,
\qquad O_{ab}=P_a\otimes P_b^{\mathsf T}.
\]

The measured coordinate set is exactly

\[
\mathcal I=\{(a,b):1\le a\le N,\ 0\le b\le N\}.
\tag{E1}
\]

It includes all output-local coordinates. Every physical Choi state satisfies

\[
X\succeq0,\qquad \operatorname{Tr}_{\rm out}X=I_d/d.
\]

Write

\[
R_{ab}(U)=\operatorname{tr}(C_U O_{ab})
=d^{-1}\operatorname{tr}(P_aUP_bU^\dagger),\qquad a,b>0.
\]

The Choi stabilizer norm is

\[
\mathfrak s(U)=\|C_U\|_{\rm st}
=\frac{1+\sum_{a,b>0}|R_{ab}(U)|}{D}.
\tag{E2}
\]

A target-tight physical certificate consists of a Hermitian operator

\[
A=\sum_{(a,b)\in\mathcal I}y_{ab}O_{ab}+I_d\otimes\Lambda,
\qquad C_U=A+S,
\qquad S\succeq0,\quad S\phi_U=0.
\tag{E3}
\]

For \(0< p\le1\), define

\[
\Gamma_p(U)=\inf_{\text{certificates }(E3)}
\left(\sum_{(a,b)\in\mathcal I}|y_{ab}|^p\right)^{1/p}.
\tag{E4}
\]

The quasi-norm in (E4) is not a norm when \(p<1\). For \(p=1\), (E4) is the physical robustness slope \(s_{\rm SDP}(U)\) in the complete coordinate interface. The affine certificate has \(S=0\), whose measured coefficients are uniquely determined, and therefore

\[
\Gamma_{1,\rm lin}(U)=s_{\rm wit}(U)=\mathfrak s(U)-1/D.
\tag{E5}
\]

These identifications are exactly the target-tight dual formulas in Savadatti–Zhang [SZ, Eqs. (16)–(21) and Theorem 2]. In particular, equal stabilizer norms at a common system dimension imply exactly equal affine robustness slopes.

For later use, every individual certificate (E3) gives the finite-radius bound

\[
L_U(\rho)\ge1-\rho\sum_{(a,b)\in\mathcal I}|y_{ab}|
\qquad(\rho\ge0),
\tag{E6}
\]

where \(L_U(\rho)\) is the minimum target fidelity over physical Choi states satisfying all the bounds

\[
|\operatorname{tr}(O_{ab}(X-C_U))|\le\rho.
\]

Indeed \(\operatorname{tr}(AC_U)=1\), the reference-local term has the same expectation on \(X\) and \(C_U\), and

\[
\operatorname{tr}(C_U X)\ge\operatorname{tr}(AX)
\ge1-\rho\sum|y_{ab}|.
\]

This argument is finite-radius and does not require a first-order approximation.

### C.E.2. An explicit low-cost certificate for product targets

**Proposition E1.** Let \(U_0=u_1\otimes\cdots\otimes u_n\), where every \(u_j\in U(2)\). There is a target-tight certificate with at most \(9n\) measured coefficients, each of magnitude at most \(1/4\). Consequently

\[
\Gamma_1(U_0)\le\frac{9n}{4},\qquad
\Gamma_{2/3}(U_0)^2\le\frac{729n^3}{16}.
\tag{E7}
\]

**Proof.** Temporarily order the Choi factors as the \(n\) output/reference pairs. Let \(C_j=C_{u_j}\) be the rank-one local Choi projector, with its extension by identities to all other pairs understood. These extensions commute. Define

\[
A_0=\sum_{j=1}^n C_j-(n-1)I_D.
\tag{E8}
\]

On a joint eigenspace with \(r\) local projectors failing, \(A_0\) has eigenvalue \(1-r\). The product target projector \(C_{U_0}\) has eigenvalue one at \(r=0\) and zero at every \(r\ge1\). Thus

\[
S_0=C_{U_0}-A_0\succeq0,
\qquad S_0\phi_{U_0}=0.
\]

Each local projector has the Pauli expansion

\[
C_j=\frac14\left(I_4+\sum_{a,b=1}^3R_{ab}(u_j)
\sigma_a\otimes\sigma_b^{\mathsf T}\right).
\tag{E9}
\]

Restoring output-first register order only permutes the tensor factors. The scalar coefficient of \(A_0\) is \(1-3n/4\), absorbed by taking \(\Lambda=(1-3n/4)I_d\). Its remaining coefficients are the \(9n\) entries \(R_{ab}(u_j)/4\) on observables supported on one output qubit and its corresponding reference qubit. They are all legitimate coordinates in (E1), and \(|R_{ab}|\le1\). Hence, for any \(0< p\le1\),

\[
\sum|y_{ab}|^p\le9n\,4^{-p}.
\tag{E10}
\]

For \(p=1\) this yields the first bound in (E7). For \(p=2/3\), cubing (E10) gives the second. This proves the proposition. \(\square\)

### C.E.3. Stability of the certificate costs under arbitrary small left perturbations

**Lemma E2.** Let \(A_0,S_0\) be a certificate for \(U_0\), and let \(V\in U(d)\) satisfy \(\|V-I_d\|_{\rm op}\le\delta\). Conjugation by \(V\otimes I_d\) produces a target-tight certificate for \(VU_0\). For \(0< p\le1\), its measured coefficients obey

\[
\sum|y'_{ab}|^p
\le\big[1+(D-2)(2\delta)^p\big]\sum|y_{ab}|^p.
\tag{E11}
\]

**Proof.** Conjugation preserves positivity and transports the target and the annihilation condition. It fixes the entire reference-local sector. Expand

\[
VP_aV^\dagger=\sum_{c=1}^N T_{ca}P_c,
\qquad T_{ca}=d^{-1}\operatorname{tr}(P_cVP_aV^\dagger).
\]

The identity coefficient is zero. The diagonal coefficient satisfies \(|T_{aa}|\le1\). For \(c\ne a\), orthogonality of the Paulis and

\[
\|VP_aV^\dagger-P_a\|_{\rm op}\le2\delta
\]

give \(|T_{ca}|\le2\delta\). Thus

\[
\sum_{c=1}^N|T_{ca}|^p\le1+(N-1)(2\delta)^p.
\]

The new coefficients are \(y'_{cb}=\sum_aT_{ca}y_{ab}\). Using \(|\sum_jz_j|^p\le\sum_j|z_j|^p\), which is valid for \(0< p\le1\), gives

\[
\sum_{c,b}|y'_{cb}|^p
\le\sum_{a,b}|y_{ab}|^p\sum_c|T_{ca}|^p.
\]

This is (E11). In particular, coefficient collisions after conjugation cannot invalidate the upper bound. \(\square\)

For a product target from Proposition E1, if

\[
\delta\le\frac1{2D^{3/2}},
\tag{E12}
\]

then both the \(p=1\) and \(p=2/3\) multiplicative factors in (E11) are at most two. It follows that

\[
\Gamma_1(VU_0)\le\frac{9n}{2},\qquad
\Gamma_{2/3}(VU_0)^2\le\frac{729n^3}{2}.
\tag{E13}
\]

The bounds are uniform over every choice of the local factors \(u_j\). The perturbation need not preserve product structure.

### C.E.4. A product path with an explicit stabilizer norm

Let

\[
u(\theta)=\exp\left[-\frac{i\theta}{2\sqrt3}(X+Y+Z)\right],
\qquad 0\le\theta\le\pi/3,
\qquad P_n(\theta)=u(\theta)^{\otimes n}.
\tag{E14}
\]

Here \(P_n(\theta)\) denotes this unitary path, not a Pauli label. Its endpoint at \(\theta=\pi/3\) is chosen to make the scalar norm monotone on the whole parameter interval.

**Lemma E3.** On the interval in (E14),

\[
\mathfrak s(u(\theta))=\frac12+\cos(\theta-\pi/3),
\qquad
\mathfrak s(P_n(\theta))=
\left[\frac12+\cos(\theta-\pi/3)\right]^n.
\tag{E15}
\]

Thus the product-path norm increases continuously and strictly from \(1\) to

\[
M_n=(3/2)^n.
\tag{E16}
\]

Before a global perturbation, every prescribed \(s\in[1,M_n]\) is obtained at the explicit parameter

\[
\theta(s)=\frac\pi3-\arccos\left(s^{1/n}-\frac12\right).
\tag{E17}
\]

**Proof.** Write \(c=\cos\theta\) and \(z=\sin\theta\). The \(3\times3\) Pauli transfer matrix of the local rotation has three diagonal entries

\[
\frac{1+2c}{3}
\]

and three entries of each off-diagonal type

\[
\frac{1-c}{3}+\frac z{\sqrt3},\qquad
\frac{1-c}{3}-\frac z{\sqrt3}.
\]

The sign assigned to each off-diagonal position depends on the orientation convention; the multiplicities and absolute values do not. For \(0<\theta\le\pi/3\), the diagonal and the first off-diagonal type are positive, and the second off-diagonal type is negative. The total absolute transfer weight is therefore

\[
1+2\cos\theta+2\sqrt3\sin\theta.
\]

Adding the identity expectation and dividing by four gives the first identity in (E15), also at \(\theta=0\) by continuity. Stabilizer norm is multiplicative on tensor products: all Pauli expectations factor, the absolute sums factor, and the normalization dimensions multiply. This gives the second identity. The derivative of the bracket is positive on \(0\le\theta<\pi/3\), and its endpoint values are \(1\) and \(3/2\). Solving for \(\theta\) gives (E17). \(\square\)

The explicit product certificate on this path has the sharper coefficient cost

\[
\sum|y_{ab}|=n\left[\mathfrak s(u(\theta))-\frac14\right]
\le\frac{5n}{4}.
\tag{E18}
\]

After a fixed left perturbation satisfying (E12), the same certificate construction therefore proves, uniformly in \(\theta\),

\[
\Gamma_1(VP_n(\theta))\le\frac{5n}{2},\qquad
\Gamma_{2/3}(VP_n(\theta))^2\le\frac{729n^3}{2}.
\tag{E19}
\]

Using the less sharp \(9n/2\) in place of \(5n/2\) is also valid.

### C.E.5. Analytic and scalar-norm facts needed for exact matching

**Lemma E4.** The following statements hold for \(n\ge1\).

1. Every unitary Choi state has \(1\le\mathfrak s(U)\le d\). If \(U\) has full cross-Pauli support, then \(\mathfrak s(U)>1\).
2. The full-support unitaries form an open dense subset of \(U(d)\).
3. On no nonempty open subset of full-support unitaries is \(\mathfrak s\) constant.
4. For any two unitaries,

\[
|\mathfrak s(U)-\mathfrak s(W)|
\le K_D\|U-W\|_{\rm op},\qquad
K_D=\frac{2(D-1)^2}{D}.
\tag{E20}
\]

**Proof of 1.** For a pure Choi state, Pauli orthogonality gives a sum of squared expectations equal to \(D\), including the identity expectation one. Each expectation has magnitude at most one. Hence the sum of absolute expectations is at least \(D\), proving the lower bound. There are \(D^2\) Pauli coordinates; Cauchy–Schwarz gives an absolute sum at most \(D^{3/2}\), proving the upper bound \(\sqrt D=d\).

For the strict statement, the cross transfer matrix \(R(U)\) is real orthogonal of size \(N=D-1\ge3\). If all its entries are nonzero, every entry has absolute value strictly less than one. Consequently

\[
\sum_{a,b>0}|R_{ab}|>\sum_{a,b>0}R_{ab}^2=N,
\]

so (E2) is strictly greater than one.

**Proof of 2.** Each cross coefficient \(R_{ab}\) is real analytic on the connected real-analytic manifold \(U(d)\). It is not identically zero: two nonidentity Hermitian Paulis have the same eigenvalue multiplicities, so some unitary conjugates \(P_b\) to \(P_a\), making \(R_{ab}=1\). A nonzero real-analytic function on a connected manifold has a zero set with empty interior. Its zero set is also closed. Removing the finite union of these zero sets leaves an open dense set.

**Proof of 3.** Suppose \(\mathfrak s\equiv\alpha\) on a nonempty full-support open set. Restrict to a smaller nonempty open set on which every cross coefficient has fixed sign \(\sigma_{ab}\). The function

\[
f_\sigma(U)=\frac{1+\sum_{a,b>0}\sigma_{ab}R_{ab}(U)}D
\tag{E21}
\]

is globally real analytic. It equals \(\alpha\) on an open set, and hence equals \(\alpha\) on all of connected \(U(d)\). Fix any \(U\), and average \(f_\sigma(P_jU)\) over all \(D=d^2\) Pauli labels \(j\), including the identity. The Pauli twirl satisfies

\[
\frac1D\sum_{j=0}^{D-1}P_jP_aP_j=0\qquad(a>0).
\tag{E22}
\]

Thus the average of every \(R_{ab}(P_jU)\) is zero and the average of (E21) is \(1/D\). Therefore \(\alpha=1/D\), contradicting \(\alpha\ge1\). This proves that the norm is not constant on any such open set. The argument uses a finite Pauli average; no Haar-measure assertion is required.

**Proof of 4.** For every \(a,b>0\),

\[
|R_{ab}(U)-R_{ab}(W)|\le2\|U-W\|_{\rm op},
\]

by writing the difference \(UP_bU^\dagger-WP_bW^\dagger\) as a sum of two terms. Summing over the \(N^2\) cross coordinates and dividing by \(D\) proves (E20). \(\square\)

The same assertions hold in \(SU(d)\): the coefficients and the norm are invariant under a scalar phase, and the Pauli multipliers in (E22) may each be multiplied by a scalar phase to have determinant one.

**Lemma E5 (Finite bad-parameter set).** Fix a full-support \(V\in U(d)\). Along the analytic path

\[
U_c(\theta)=VP_n(\theta),\qquad 0\le\theta\le\pi/3,
\tag{E23}
\]

the set \(Z_V\) of parameters for which the target fails full support is finite. More precisely,

\[
|Z_V|\le2n(D-1)^2.
\tag{E24}
\]

The associated exceptional norm-value set

\[
E_V=\{\mathfrak s(U_c(\theta)):\theta\in Z_V\}
\tag{E25}
\]

is finite. Every solution of \(\mathfrak s(U_c(\theta))=s\), for \(s\notin E_V\), is full support.

**Proof.** Every transfer entry of one local rotation is a linear combination of \(1,\cos\theta,\sin\theta\). Transfer entries of the \(n\)-fold product are products of at most \(n\) such expressions. Left multiplication by \(V\) takes fixed linear combinations of these product transfer entries. Consequently every \(R_{ab}(VP_n(\theta))\) is a real trigonometric polynomial of degree at most \(n\).

At \(\theta=0\) it equals \(R_{ab}(V)\ne0\), so no such polynomial vanishes identically. Multiplication by \(e^{in\theta}\) turns it into a nonzero polynomial in \(e^{i\theta}\) of degree at most \(2n\). On the interval \([0,\pi/3]\), distinct parameters give distinct points of the unit circle. Thus any one cross coefficient has at most \(2n\) zeros there. Taking the union over the \((D-1)^2\) cross coefficients proves (E24). The remaining assertions follow directly from the definition of \(E_V\). \(\square\)

### C.E.6. Exact matching inside an arbitrarily small prescribed hard-target neighborhood

**Theorem E6 (Exact full-support level matching).** Fix \(n\ge1\), and let \(\Omega\subseteq U(d)\) be a nonempty open set containing at least one unitary \(U_*\) with

\[
\mathfrak s(U_*)<(3/2)^n.
\tag{E26}
\]

For every prescribed \(\varepsilon>0\), there exist \(U_h\in\Omega\), a unitary \(V\), and \(\theta\in(0,\pi/3)\) such that

\[
\begin{gathered}
U_h\text{ and }U_c=VP_n(\theta)\text{ both have full support},\\
\mathfrak s(U_h)=\mathfrak s(U_c),\\
\|V-I_d\|_{\rm op}<\min\{\varepsilon,(2D^{3/2})^{-1}\},\\
\Gamma_1(U_c)\le5n/2,
\qquad \Gamma_{2/3}(U_c)^2\le729n^3/2.
\end{gathered}
\tag{E27}
\]

Every condition already valid throughout \(\Omega\) remains valid for \(U_h\).

**Proof.** By continuity and (E26), \(\Omega\cap\{\mathfrak s< M_n\}\) is a nonempty open set. By Lemma E4 it contains a full-support point. Choose a small connected coordinate ball

\[
\mathcal B\subseteq\Omega\cap\{\text{full support}\}\cap\{1<\mathfrak s< M_n\}.
\tag{E28}
\]

The coordinate ball can be taken path connected; for example, use a convex ball in a local exponential chart. Lemma E4 says \(\mathfrak s\) is not constant on \(\mathcal B\). Choose two points in this ball with norm values

\[
1< a< b< M_n.
\tag{E29}
\]

A continuous path in \(\mathcal B\) between these points shows that every value of \([a,b]\) is attained by a full-support target in \(\Omega\).

Choose a positive number \(\delta\) strictly smaller than

\[
\min\left\{\varepsilon,\frac1{2D^{3/2}},
\frac{a-1}{2K_D},\frac{M_n-b}{2K_D}\right\}.
\tag{E30}
\]

By the open density of full support, choose a full-support \(V\) with \(\|V-I_d\|_{\rm op}<\delta\). Consider (E23). The norm Lipschitz bound gives

\[
\mathfrak s(U_c(0))< a,
\qquad
\mathfrak s(U_c(\pi/3))>b.
\tag{E31}
\]

The exceptional set \(E_V\) in Lemma E5 is finite. Choose any

\[
s\in(a,b)\setminus E_V.
\tag{E32}
\]

There is \(U_h\in\mathcal B\) with \(\mathfrak s(U_h)=s\), by the preceding path argument. By (E31) and the intermediate value theorem, some \(\theta\in(0,\pi/3)\) satisfies \(\mathfrak s(U_c(\theta))=s\). Since \(s\notin E_V\), this target is full support. The perturbation bound and the two certificate costs follow from (E30) and (E19). \(\square\)

Theorem E6 does not assert that every prescribed scalar level intersects the full-support portion of one fixed perturbed path. The selected common level avoids all its bad values. Allowing the hard target to vary inside an arbitrarily small open neighborhood is exactly what makes this conclusion valid.

No compactness or density assertion is being made inside an individual level set. Both applications of the intermediate value theorem are on explicit continuous paths, and the full-support conclusion follows from excluding a finite set of scalar values.

# Q. The exact one-qubit boundary

The spin-flip symmetry is classical [Wootters]; the weighted and finite-data consequences below are stated with their precise scope.

## Q.1. Qubit spin-flip averaging

Let the system have dimension two, let \(C=|\phi_U\rangle\langle\phi_U|\) be the normalized Choi projector of an arbitrary unitary \(U\), and use output-first ordering. Define the antiunitary

\[
\Theta=(\sigma_y\otimes\sigma_y)K,
\]

where \(K\) is entrywise complex conjugation in the computational basis. Since \(\sigma_y\) is imaginary, \(\Theta^2=I\). For every nonidentity qubit Pauli \(\sigma_i\),

\[
\Theta(\sigma_i\otimes I)\Theta^{-1}
=-\sigma_i\otimes I,
\quad
\Theta(I\otimes\sigma_i)\Theta^{-1}
=-I\otimes\sigma_i,
\]

whereas every cross observable \(\sigma_i\otimes \sigma_j\) is fixed. The rank-one projector \(C\) is fixed too. One direct proof uses

\[
\sigma_y\overline U\sigma_y=(\det U)^{-1}U,
\qquad
(\sigma_y\otimes\sigma_y)\overline\Phi=-\Phi.
\]

The scalar phase disappears from the target projector. The averaging map

\[
\mathcal R(X)=\frac12(X+\Theta X\Theta^{-1})
\]

is real-linear on Hermitian matrices, trace preserving, and positive. Complete positivity of this averaging map is neither asserted nor required: it is a symmetrization of candidate Choi states, not an implemented quantum operation. It preserves every cross expectation and target fidelity, and sends both local Bloch vectors to zero.

## Q.2. Every weighted qubit obstruction has a rank-one optimum

Choose arbitrary real cross coefficients \(g_{ij}\) and arbitrary nonnegative local penalty weights \(\ell_i\). Put

\[
G=\sum_{i,j=1}^3g_{ij}\sigma_i\otimes\sigma_j,
\qquad
F(Q)=\operatorname{Tr}(GQ)-\sum_{i=1}^3\ell_i
 |\operatorname{Tr}[(\sigma_i\otimes I)Q]|.
\]

Maximize \(F\) over positive trace-one \(Q\) satisfying \(Q \phi_U=0\). Then

\[
\boxed{\max_QF(Q)
=\lambda_{\max}\!\left(G\big|_{\phi_U^\perp}\right),}
\]

and the maximum is attained at a rank-one projector with output marginal \(I/2\). The right-hand side denotes the Hermitian compression to the three-dimensional orthogonal complement. In particular the result is independent of all local penalty weights.

**Proof.** The complement is invariant under \(\Theta\), and the compression of \(G\) commutes with \(\Theta\). An antiunitary involution equips this complement with a real Hilbert-space form. The compression is real symmetric in an orthonormal basis of that form, so a normalized top eigenvector \(w\) can be chosen with \(\Theta w=w\). Each output-local Pauli is odd under \(\Theta\), hence its real expectation in \(w\) is its own negative and is zero. Thus \(Q=|w\rangle\langle w|\) is feasible and has score equal to the largest compressed eigenvalue. Conversely the nonnegative penalty cannot increase the expectation beyond that eigenvalue. This proves both the bound and attainment.

For the actual weighted Pauli interface take

\[
g_{ij}=w_{ij}\operatorname{sign}\operatorname{Tr}(CO_{ij}),
\qquad w_{ij}>0.
\]

At a full-support target the complete dual obstruction theorem identifies strict physicality gain with strict positivity of the displayed eigenvalue. Thus rank one is the sharp universal obstruction rank for a single qubit, even with arbitrary positive cross and local uncertainty weights. Rank one is sharp in the literal rank sense because normalized witnesses cannot have rank zero; this is not a separate substantive lower-bound construction.

### Explicit real 3-by-3 formula

Use the untransposed observables \(O_{ij}=\sigma_i\otimes \sigma_j\), set

\[
R_{ij}=\operatorname{Tr}(CO_{ij}),\qquad
A_{ij}=w_{ij}\operatorname{sign}(R_{ij}).
\]

In the orthonormal basis \(e_a=(\sigma_a\otimes I)\phi_U\), the compression is

\[
M_w=AR^T+RA^T-\langle A,R\rangle_F I_3.
\]

Indeed

\[
\sigma_a\sigma_i\sigma_b
=\delta_{ai}\sigma_b+\delta_{ib}\sigma_a-\delta_{ab}\sigma_i
+i\epsilon_{aib}I,
\]

and the last term has zero expectation against any reference-local Pauli of the maximally entangled target. This also directly shows that the compression is real symmetric. An output-local Pauli compresses to a purely imaginary antisymmetric matrix, hence has zero expectation at every real eigenvector. Setting all cross weights to one recovers [SZ, Proposition 13] exactly; that special case is credited as prior work.

## Q.3. Finite-data local-marginal redundancy for qubit targets

Fix arbitrary closed intervals for any chosen subset of cross Pauli expectations. Impose the trace-preserving reference marginal \(I/2\). For each measured output-local Pauli, suppose its allowed interval is closed and contains zero. The minimum target fidelity over physical Choi states satisfying these data is unchanged if every output-local measurement constraint is removed. An optimizer, whenever the feasible set is nonempty, can be chosen to have output marginal \(I/2\) as well.

**Proof.** Consider any feasible state after removing the local output constraints. Its spin-flip average \(R(X)\) remains positive, normalized, and trace preserving; keeps every cross expectation and the target fidelity; and sets every local output expectation to zero. Because every local interval contains zero, \(R(X)\) is feasible for the full set. This proves that removing those constraints cannot improve the fidelity minimum. The reverse inequality follows from set inclusion. Compactness gives attainment whenever feasible.

The statement permits noncentered cross intervals and incomplete cross measurements. It fails as stated if a local interval excludes zero. It is an identity of worst-case certification problems under the stated confidence region, not permission to discard arbitrary experimental evidence or a claim about optimal unrestricted verification protocols.

# References for the new results

[SZ] S. Savadatti and P. Zhang, *Beyond the Stabilizer Norm: Physicality and Resource Allocation in Pauli-Limited Quantum Certification*, arXiv:2611.27724v1 (2026). [Full text](https://arxiv.org/html/2611.27724v1). Preprint; the complete dual, one-qubit boundary, fixed-certificate allocation, and stated open problems are distinguished above from the new results.

[GMY] O. Gühne, Y. Mao and X.-D. Yu, *Geometry of Faithful Entanglement*, Physical Review Letters **126**, 140503 (2021). [DOI](https://doi.org/10.1103/PhysRevLett.126.140503). [Author manuscript](https://arxiv.org/pdf/2008.05961).

[YSNG] X.-D. Yu, T. Simnacher, H. C. Nguyen and O. Gühne, *Quantum-Inspired Hierarchy for Rank-Constrained Optimization*, PRX Quantum **3**, 010340 (2022). [DOI](https://doi.org/10.1103/PRXQuantum.3.010340). [Author manuscript](https://arxiv.org/pdf/2012.00554).

[CGW] B. Coutts, M. Girard and J. Watrous, *Certifying optimality for convex quantum channel optimization problems*, Quantum **5**, 448 (2021). [DOI](https://doi.org/10.22331/q-2021-05-01-448). [Full text](https://quantum-journal.org/papers/q-2021-05-01-448/pdf/).

[FL] S. T. Flammia and Y.-K. Liu, *Direct Fidelity Estimation from Few Pauli Measurements*, Physical Review Letters **106**, 230501 (2011). [DOI](https://doi.org/10.1103/PhysRevLett.106.230501). [Author manuscript](https://arxiv.org/pdf/1104.4695).

[PLM] S. Pallister, N. Linden and A. Montanaro, *Optimal Verification of Entangled States with Local Measurements*, Physical Review Letters **120**, 170502 (2018). [DOI](https://doi.org/10.1103/PhysRevLett.120.170502). [Author manuscript](https://arxiv.org/pdf/1709.03353).

[KKL] A. Kalev, A. Kyrillidis and N. M. Linke, *Validating and certifying stabilizer states*, Physical Review A **99**, 042337 (2019). [DOI](https://doi.org/10.1103/PhysRevA.99.042337). [Author-hosted full text](https://akyrillidis.github.io/pubs/Journals/stabilizer_states.pdf).

[DHZ] N. Dangniam, Y.-G. Han and H. Zhu, *Optimal verification of stabilizer states*, Physical Review Research **2**, 043323 (2020). [DOI](https://doi.org/10.1103/PhysRevResearch.2.043323). [Full text](https://journals.aps.org/prresearch/pdf/10.1103/PhysRevResearch.2.043323).

[Wootters] W. K. Wootters, *Entanglement of Formation of an Arbitrary State of Two Qubits*, Physical Review Letters **80**, 2245–2248 (1998). [DOI](https://doi.org/10.1103/PhysRevLett.80.2245). [Author manuscript](https://arxiv.org/pdf/quant-ph/9709029).

[MM] E. S. Meckes and M. W. Meckes, *Spectral measures of powers of random matrices*, Electronic Communications in Probability **18**, no. 78, 1–13 (2013). [DOI](https://doi.org/10.1214/ECP.v18-2551). [Author manuscript](https://arxiv.org/pdf/1210.2681). The concentration input is Corollary 17 with the unnormalized Hilbert–Schmidt metric; its constant is checked explicitly in Section C.H.2.

[MY] B. S. Mityagin, *The Zero Set of a Real Analytic Function*, arXiv:1512.07276. [Author manuscript](https://arxiv.org/pdf/1512.07276), Proposition 0. The chart argument needed here is reproduced in Section C.H.4.

The direct source and these published comparisons were consulted in their available full-text versions. Literature comparisons concern the explicit models and results identified in the text, not a claim of exhaustive priority certification. Additional references used only in the retained proofs are given within Supplement S.

# Supplement S. Retained results and complete proofs

Except for the explicit correction and extension in Sections S.T4–S.T5, the results in this supplement are inherited from preceding research. Their statements and proofs are reproduced to preserve the correct mathematical conclusions and their dependencies; repetition is not asserted as a new contribution. Sections S.W–S.B reproduce the weighted rank-four construction, the coordinate and product-unitary limitations, and their supporting geometry. Section S.F reproduces the finite-radius transfer, including slacks with target overlap. Section S.T preserves the tangent range criterion and the positive-weight second-order qubit example. It also corrects a false relative-interior-only ambient expansion: S.T4 proves the support-face formula on the full possibly degenerate class, while S.T5 gives an exact counterexample and verifies the corrected slope. Section S.C reproduces the companion near-Clifford positivity theorem and its proof, so the positive-gain assertion used in Section S.Q has no unpublished external proof dependency.

The Pauli certification formulation, the original completion criterion, the mixed-state dual obstruction, and the global full-support two-qubit conjecture are due to Savadatti and Zhang [1]. Classical ingredients are attributed in the text and references. The original equal-weight, full-support two-qubit conjecture remains open. No assertion of equal-weight rank-four necessity is made.

The letter namespaces W, Q, P, A, B, F, T, and C are all subordinate to Supplement S. Notation is defined separately where the preceding analyses use different letters for the same object. In particular, the Choi dimension is always the square of the system dimension, and a physical channel Choi state must not be confused with a dual obstruction density matrix.

## S.0. Conventions and prior work

The system dimension is d=2^n; the Choi space has dimension D=d^2. Output precedes reference, and row vectorization obeys

\[
\psi_U=\operatorname{vec}(U)/\sqrt d,\qquad
(A\otimes B^T)\operatorname{vec}(U)=\operatorname{vec}(AUB).
\]

We also write \(\phi_U=\psi_U\). A real scaled-unitary space has a real orthonormal basis \(F_j\) such that \(V(x)=\sum_jx_jF_j\) satisfies \(V(x)^*V(x)=V(x)V(x)^*=\|x\|^2I\) for every real \(x\). We use trace-zero such spaces. For a unit real coefficient vector, \(w=\operatorname{vec}(V(x)U)/\sqrt d\) is normalized and target-orthogonal, and its output marginal is \(I/d\); hence its projector cancels every traceless output-local term. A phase-coordinate space has \(F_j=e^{i\theta_j}P_{a_j}\). These definitions specify the full class of restricted tests studied here.

The nonidentity Hermitian n-qubit Paulis satisfy \(\operatorname{Tr}(P_aP_b)=d\delta_{ab}\). Full support means every cross expectation is nonzero; unitary Choi states still have zero local expectations. We use either \(P_a\otimes P_b\) or \(P_a\otimes P_b^T\) and state which is being used. If \(P_b^T=\tau_bP_b\), changing convention flips both the expectation and its operator coefficient. The operator, positive uncertainty weight, and physical problem are unchanged.

The family of real scaled-unitary spaces comes from classical Hurwitz–Radon and masking theory [2]. The relation between pure maximally entangled optimization and fixed-marginal SDP relaxations is already central to the comparison work *Geometry of Faithful Entanglement* [3]. Complete rank-constrained SDP hierarchies are also known [4]. Classical Choi extremality [5], stochastic channels with identity-orthogonal Kraus support [6], and extreme classical–quantum channels [7] are used as background. Nuclear-norm support methods for mixed-unitary gaps appear in [8]. None of these general mechanisms is claimed as an invention here. The retained results concern the sharp, sign-compatible physical realization, the uniform coordinate-blind mechanism, and the continuous product-class separation.

## S.W. Sharp rank four in the full weighted physical dual

The inherited weighted physical construction and its proof use the S.W namespace. The proof includes both the positive and negative sides of the rank separation.

### S.W1. Weighted physical interface and the exact obstruction score

Let `d=2^n`, `D=d^2`, and use output-first row vectorization. A physical Choi state is positive and has reference marginal `I/d`. Fix a unitary target `C_U=|phi_U>< phi_U|` with every cross-register Pauli expectation nonzero. Give the measured cross coordinates positive uncertainty radii `w_ab` and the output-local coordinates positive radii `ell_a`. The measurement box at radius rho is

\[
|\operatorname{Tr}[(P_a\otimes P_b)(X-C_U)]|
\le\rho w_{ab},\qquad
|\operatorname{Tr}[(P_a\otimes I)X]|\le\rho\ell_a.
\]

The same calculation can use the equivalent observable labels `P_a tensor P_b^T`. If `t_b=(-1)^(number of Y factors in P_b)`, both the coefficient and the target expectation change by `t_b`; the positive radius and the physical weighted operator are unchanged.

These are ordinary nonuniform measurement-error bounds. Their dual cost is the corresponding weighted coefficient l1 norm.

To specify the physical quantity, let \(L_{U,w}(\rho)\) be the minimum of \(\operatorname{Tr}(C_U X)\) over the above box, with \(X\succeq0\) and \(\operatorname{Tr}_{\rm out}X=I/d\). Define

\[
s_{\rm phys,w}(U)=\lim_{\rho\downarrow0}\frac{1-L_{U,w}(\rho)}{\rho},
\qquad s_{\rm lin,w}(U)=\frac1D\sum_{a,b\ne0}w_{ab}
\left|\operatorname{Tr}[(P_a\otimes P_b)C_U]\right|,
\qquad g_w(U)=s_{\rm lin,w}(U)-s_{\rm phys,w}(U).
\]

The second expression is the exact slope after removing positivity. The weighted version of the convex dual reduction in [1] expresses the first as the minimum, over \(S\succeq0\) with \(S\phi_U=0\), of

\[
\Phi_w(S)=\frac1D\left(\sum_{a,b\ne0}w_{ab}
\left|\operatorname{Tr}[(P_a\otimes P_b)(C_U-S)]\right|
+\sum_{a\ne0}\ell_a\left|\operatorname{Tr}[(P_a\otimes I)S]\right|\right).
\]

Positive weights make the cost coercive on this positive target-orthogonal cone: a zero-cost recession direction could contain only identity and reference-local components, but annihilating the full-Schmidt-rank vector \(\phi_U\) makes that direction zero. Thus the minimum is attained. This also identifies the normalization of the gain used below. Define

\[
G_w(U)=\sum_{a,b\ne0}
w_{ab}\operatorname{sign}\!\left(\operatorname{Tr}[(P_a\otimes P_b)C_U]\right)
P_a\otimes P_b.
\]

The variable X above is a physical channel Choi state with fixed reference marginal. The dual obstruction Q below is a different object: it has no prescribed marginal. For any normalized positive `Q` supported on `phi_U^perp`, define

\[
F_U(Q)=\operatorname{Tr}[G_w(U)Q]
-\sum_{a\ne0}\ell_a\left|
\operatorname{Tr}[(P_a\otimes I)Q]\right|.
\tag{S.W1.1}
\]

The weighted positivity gain is strictly positive if and only if some such Q has positive score. This is the weighted version of Savadatti--Zhang, arXiv:2611.27724v1, Theorem 4; it can also be checked directly. After reference-local coefficients are removed, the cost at a PSD slack `S` supported on `phi_U^perp` is the sum of weighted absolute cross coefficients of `C_U-S` plus weighted absolute output-local coefficients of S. Along `S=tQ`, its one-sided derivative at zero is `-F_U(Q)/D`. Full cross support makes those cross signs fixed for sufficiently small t, while the output-local terms contribute exactly their absolute-value penalty. A positive score therefore decreases the cost. Conversely, if any slack decreases this convex cost, its normalized direction has a strictly negative derivative at zero and hence positive score.

The score is an obstruction margin, **not** the numerical positivity gain. One optional gain bound is available: if `sigma=min_ab |Tr[(P_a tensor P_b)C_U]|>0` and `F_U(Q)=gamma>0`, then `t=sigma` keeps every cross coefficient on its original closed sign half-line, because every Pauli expectation of Q has magnitude at most one; a coefficient may reach zero but cannot cross it. Therefore

\[
g_w(U)\ge\frac{\sigma\gamma}{D}>0.
\tag{S.W1.2}
\]

This bound may be very small for the near-identity construction. No substantial numerical gain is inferred merely from a positive certificate.

### S.W2. Every full-support weighted problem has an optimal obstruction of rank at most d

The feasible density matrices supported on `phi_U^perp` form a compact convex set, and F is continuous. Choose an optimizer Q0 and freeze its output marginal `mu0=Tr_ref Q0`. On the compact convex fiber

\[
\{Q\succeq0:Q\phi_U=0,\quad\operatorname{Tr}_{\rm ref}Q=\mu_0\},
\]

the local penalty is constant. Maximizing the linear fixed-part score on this fiber therefore gives another global optimizer, which can be chosen to be an extreme point.

If that extreme point has rank r, the marginal map on Hermitian matrices supported on its range must be injective. Otherwise a nonzero Hermitian kernel direction H yields two feasible perturbations `Q +/- epsilon H` for sufficiently small epsilon. The source space has real dimension `r^2`; the Hermitian output-marginal space has dimension `d^2`. Thus `r<=d`.

This is a direct application of the classical Choi/extreme-channel rank mechanism. The substantive sharpness claim is the matching weighted physical example below: for two qubits d=4, every rank at most three fails while rank four succeeds.

### S.W3. The rational base construction at the identity target

Let now d=4. Write `phi=vec(I_4)/2`, `Pi=I-|phi>< phi|`, and

\[
v_i=\frac{\mathbf1-e_i}{\sqrt3},\qquad
A_i=|e_i\rangle\langle v_i|,\qquad
a_i=\operatorname{vec}(A_i),\quad 1\le i\le4.
\]

The a_i are orthonormal and target-orthogonal. Define

\[
P=\sum_{i=1}^4|a_i\rangle\langle a_i|,
\qquad Q_*=P/4,
\qquad K=P-\frac{223}{224}\Pi.
\tag{S.W3.1}
\]

Then Q* has rank four, output marginal `I/4`, and `Tr(KQ*)=1/224`. The entries of P are rational, since each term contains the denominator three and only zero/one real numerators.

The cross-only gauge construction in Section S.A4 below, gives a Hermitian G0 with zero partial traces and

\[
\Pi G_0\Pi=K+\Pi(m_0\otimes I)\Pi,
\qquad
m_0=\frac16(J-I)=\frac16(IX+XI+XX).
\tag{S.W3.2}
\]

To verify m0 directly, the output marginal of P is I, whereas its input marginal is `(I+2J)/3`. The two marginals of Pi agree. Their difference for K is `(2/3)(I-J)`. Since the corresponding marginal difference of `Pi(m tensor I)Pi` is `4m`, the correction is exactly `(J-I)/6`.

Assign all fifteen output-local weights the value

\[
\ell_a=7/6.
\tag{S.W3.3}
\]

For any density matrix Q supported on phi-perp, let

\[
\delta=1-\operatorname{Tr}(PQ),\quad
\mu=\operatorname{Tr}_{\rm ref}Q,\quad
\zeta=\|\mu-I/4\|_1,
\quad p_a=\operatorname{Tr}(P_a\mu).
\]

The Pauli expansion and the triangle inequality show

\[
\mu-I/4=\frac14\sum_{a\ne0}p_aP_a,
\qquad \zeta\le\sum_{a\ne0}|p_a|.
\tag{S.W3.4}
\]

Using (S.W3.2), the penalized base score obeys

\[
\begin{aligned}
F_0(Q)
&=\operatorname{Tr}(G_0Q)-\frac76\sum_a|p_a|\\
&=\frac1{224}-\delta
+\frac16(p_{IX}+p_{XI}+p_{XX})
-\frac76\sum_a|p_a|\\
&\le\frac1{224}-\delta-\sum_a|p_a|\\
&\le\frac1{224}-\delta-\zeta.
\end{aligned}
\tag{S.W3.5}
\]

For Q*, all local p_a vanish, so `F0(Q*)=1/224` exactly.

### S.W4. Uniform negative score for every rank at most three

Assume rank Q is at most three. Let `X=PQP`, identified with its four-by-four coefficient matrix R in the orthonormal a_i basis. Then `rank R<=3`, `Tr R=1-delta`, and

\[
\operatorname{Tr}_{\rm ref}X
=\frac23R+\frac13\operatorname{diag}R
=:\mathcal L(R).
\]

The gentle projection inequality gives \(\|Q-PQP\|_1\le2\sqrt\delta\): purify Q, project the purified vector, compute the rank-two difference norm \(\sqrt{4\delta-3\delta^2}\), and take a partial trace. Consequently partial-trace contractivity gives

\[
\|\mathcal L(R)-I/4\|_1
\le2\sqrt\delta+\zeta.
\]

The smallest Hilbert--Schmidt singular value of L is 2/3. Also, positivity, rank at most three, and trace `1-delta` give

\[
\|R-I/4\|_F^2
\ge\frac{(1-\delta)^2}{12}+\frac{\delta^2}{4}
\ge\frac{(1-\delta)^2}{12}.
\]

Consequently

\[
2\sqrt\delta+\zeta
\ge\frac{1-\delta}{3\sqrt3}.
\tag{S.W4.1}
\]

We now divide the interval for delta into two explicit ranges.

If `delta>=3/448`, equation (S.W3.5) yields

\[
F_0(Q)\le1/224-3/448=-1/448.
\]

If `delta<=3/448`, then `1/(3sqrt3)>19/100` and `2sqrt(3/448)<1/6`. Equation (S.W4.1) implies

\[
\zeta>
\frac{19}{100}\frac{445}{448}-\frac16
=\frac{593}{26880}>\frac1{64}.
\]

Thus in this second case

\[
F_0(Q)\le1/224-1/64=-5/448.
\]

Combining the two ranges proves

\[
\boxed{
\sup_{\substack{Q\succeq0,\ \operatorname{Tr}Q=1,\ Q\phi=0\\
\operatorname{rank}Q\le3}}F_0(Q)\le-1/448,
\qquad F_0(Q_*)=1/224.}
\tag{S.W4.2}
\]

The supremum includes witnesses with arbitrary output marginal. This is strictly stronger than excluding only completion-free pure vectors or balanced low-rank witnesses.

### S.W5. Transfer to an actual full-support target and positive Pauli weights

Let U be the explicit rational unitary in the next section, let `T=I tensor U^T`, and let G be its actual weighted sign-fixed Pauli operator. Assume the independently checkable facts

1. U is exactly unitary and all 225 cross expectations are nonzero;
2. every Pauli coefficient of G has the sign of the corresponding cross expectation of C_U;
3. every coefficient is nonzero, so all cross uncertainty weights are strictly positive;
4. the output-local weights remain 7/6;
5. the exact norm estimate gives

\[
\eta:=\|T^*GT-G_0\|_{\rm op}<1/896.
\tag{S.W5.1}
\]

Then the rank-four matrix `Q_U=T Q_* T^*` has target orthogonality, output marginal I/4, and

\[
F_U(Q_U)\ge1/224-\eta>3/896>0.
\tag{S.W5.2}
\]

For every normalized positive Q supported on phi_U-perp with rank at most three, its pullback `T^*QT` has the same rank and output marginal. Equation (S.W4.2) and (S.W5.1) therefore give

\[
F_U(Q)\le-1/448+\eta<-1/896<0.
\tag{S.W5.3}
\]

The full weighted Pauli obstruction needs rank at least four. Section S.W2 proves that rank four always suffices for an optimal obstruction in this dimension, so the upper bound is sharp.

For sign-compatible G obtained by keeping the nonzero coefficients of G0 and filling its zero cross coefficients with `epsilon sign(c_ab(U))`, one convenient sufficient estimate is

\[
\eta\le N_0\epsilon+2\|G_0\|_{\rm op}\|U-I\|_{\rm op}
\le N_0\epsilon+
\frac{4\,C_0\,\sum_a|h_a|}{q},
\tag{S.W5.4}
\]

where `C0` is the sum of absolute Pauli coefficients of G0 and

\[
U=(qI-iH)^{-1}(qI+iH),\quad
H=\sum_a h_aP_a.
\]

The second inequality uses `||G0||op<=C0` and `||U-I||op<=2||H||op/q<=2 sum|h_a|/q`; Hermiticity of H ensures `||(qI-iH)^{-1}||op<=1/q`. The fixed inputs are q=`100000000`, epsilon=`1/1000000`, and

\[
(h_1,\ldots,h_{15})=(12,1,17,12,19,9,9,-12,-7,15,-19,17,5,-8,-2),
\]

in the manuscript's fixed Pauli order. Their absolute sum is 164. The next section verifies the support, signs, and norm bound for these fixed inputs.


### S.W6. Explicit target, all weights, and exact realization

Let alpha=223/224 and let G_0 be the cross-only operator in S.W3.2. Use the transposed Pauli observables O_ab=P_a tensor P_b^T. Their label O distinguishes them from the scalar Taylor coefficients B_ab below. The 33 nonzero coefficients of G_0 are as follows. Every coefficient not listed is zero.

| Coordinates | Coefficient |
| --- | ---: |
| Diagonal a=b, a in {IZ, ZI, ZZ} | alpha−1/3 |
| Other twelve diagonal coordinates | alpha−1/4 |
| (IX,XI), (XI,IX), (IX,XX), (XX,IX) | −1/6 |
| (IY,XY), (XY,IY), (XI,XX), (XX,XI) | −1/6 |
| (YI,YX), (YX,YI), (YZ,ZY), (ZY,YZ) | −1/6 |
| (IZ,XZ), (ZI,ZX) | −1/3 |
| (XZ,IZ), (ZX,ZI) | −1/6 |
| (YY,ZZ) | 1/6 |
| (ZZ,YY) | 1/3 |

Direct Pauli expansion of the rational matrices S.W3.1–S.W3.2 gives this table. Its coefficient absolute sum is

\[
C_0=15\alpha-\frac12=\frac{3233}{224}.
\tag{S.W6.1}
\]

In the order IX,IY,IZ,XI,XX,XY,XZ,YI,YX,YY,YZ,ZI,ZX,ZY,ZZ, choose

\[
h=(12,1,17,12,19,9,9,-12,-7,15,-19,17,5,-8,-2),
\quad H=\sum_a h_aP_a,\quad q=10^8,
\quad U=(qI-iH)^{-1}(qI+iH).
\tag{S.W6.2}
\]

Hermiticity makes the inverse well-defined and U unitary. Also ||H||op≤164 and ||U−I||op≤328/q. A common phase may put U in SU(4) without changing its Choi projector or any result.

For an analytic sign check, let A and B be the first- and second-order transfer coefficients from Section S.Q. Every anticommuting entry has |A_ab|≥2, and all 45 unordered commuting-pair entries have |B_ab|≥16. The nine commuting pairs needed by the off-diagonal coefficient table have B values

| Pair | B value |
| --- | ---: |
| IX, XI | −728 |
| IX, XX | −648 |
| IY, XY | −1524 |
| IZ, XZ | −948 |
| XI, XX | −676 |
| YI, YX | −1252 |
| YY, ZZ | 1184 |
| YZ, ZY | −696 |
| ZI, ZX | −1248 |

These are exact double-commutator contractions, with all 45 unordered pairs listed in Section S.N. The first-order sign for the Cayley target is the same as for e^(2iH/q); commuting second-order signs are also the same. To see this without a floating-point approximation, spectral calculus gives

\[
\|U-e^{2iH/q}\|_{\rm op}\le\frac{2\|H\|^3}{3q^3}.
\tag{S.W6.3}
\]

The normalized trace of a product of unitary Paulis is bounded by one, so each correlation changes by at most twice S.W6.3. The exponential Taylor bound in Section S.Q then gives a quadratic remainder at most 24·164³/q³ and a linear remainder at most 17·164²/q². At the fixed q these are smaller than half the least retained quadratic and linear terms, respectively. Diagonal correlations remain positive; every off-diagonal correlation is nonzero. In particular

\[
\min_{a,b}|\operatorname{Tr}(O_{ab}C_U)|\ge32/q^2>0.
\tag{S.W6.4}
\]

The coefficient table and the nine signs above show that every nonzero coefficient of G_0 has the sign of its actual target correlation. The lower bounds above establish all 225 signs directly from the displayed Hamiltonian and the Cayley remainder estimate.

Set epsilon=10^−6. Keep each of the 33 nonzero G_0 coefficients. At each of its 192 zero cross coordinates insert epsilon times the corresponding target sign. Define the cross uncertainty radius to be the absolute value of this resulting coefficient. Set all fifteen output-local radii to 7/6. Thus **all 240 measured uncertainty radii are strictly positive**, and the constructed G is exactly the target-generated weighted fixed part, not an arbitrary objective.

The pullback error in S.W5.1 obeys

\[
e\le\frac{192}{10^6}+\frac{4(3233/224)164}{10^8}
=\frac{401353}{1400000000}<\frac1{896}.
\tag{S.W6.5}
\]

Equations S.W4.2–S.W5.3 now give the explicit physical separation

\[
\sup_{\operatorname{rank}Q\le3}F_U(Q)
\le-\frac{2723647}{1400000000}<0,
\qquad
F_U(T_UQ_*T_U^*)\ge\frac{835521}{200000000}>0.
\tag{S.W6.6}
\]

The supremum ranges over every positive trace-one Q supported on psi_U-perp, with no marginal constraint. This includes all pure witnesses and all rank-two and rank-three mixed witnesses with their complete local penalties. S.W2 proves that rank at most four suffices for a global maximizer, so four is the sharp worst-case universal rank bound in the two-qubit weighted model. This does not mean every instance requires rank four. The margins persist under sufficiently small perturbations of the target and positive weights inside the same sign chamber.

The construction is intended to prove necessity, not to provide a favorable experimental working point. The smallest correlations and the resulting guaranteed physical gain are very small. The finite descent bound follows from (S.W1.2) and the displayed support minimum; no large gain is inferred from the score alone. The original equal-weight conjecture remains unaffected.

## S.Q. Generic failure of every coordinate scaled-unitary certificate

The equal-weight operator is used throughout this part. Equation numbers have the S.Q prefix. G(0) and K(0) below always mean one-sided limits inside the indicated full-support sign chamber; they are not the sign operator evaluated at the support-deficient identity target.

### S.Q1. Conventions

Let \(d=2^n\), \(N=d^2-1\), and let \(P_a\), \(1\le a\le N\), be the nonidentity Hermitian tensor-product Pauli matrices, with \(\operatorname{tr}(P_aP_b)=d\delta_{ab}\). Write \(\epsilon_{ab}=1\) if \(P_a,P_b\) commute and \(-1\) if they anticommute, and \(\tau_b\in\{\pm1\}\) for \(P_b^T=\tau_bP_b\).

For real coefficients \(h_z\), set

\[
H=\sum_{z=1}^N h_zP_z,\qquad U(t)=e^{itH},\qquad
R_{ab}(t)=d^{-1}\operatorname{tr}(U(t)^\dagger P_aU(t)P_b).
\]

The untransposed-observable coefficients are \(c_{ab}(t)=\tau_bR_{ab}(t)\). For full-support \(U(t)\), put

\[
G(t)=\sum_{a,b>0}\tau_b\operatorname{sign}(R_{ab}(t))P_a\otimes P_b,
\quad e_a(t)=d^{-1/2}\operatorname{vec}(P_aU(t)),
\quad K_{ab}(t)=e_a(t)^\dagger G(t)e_b(t).
\]

Let

\[
A_{ab}=\frac{i}{d}\operatorname{tr}([P_a,H]P_b),\qquad
B_{ab}=-\frac1{2d}\operatorname{tr}([H,[H,P_a]]P_b).
\tag{S.Q1}
\]

Then \(R(t)=I+tA+t^2B+O(t^3)\), \(A^T=-A\), and \(B=A^2/2=B^T\). For distinct anticommuting labels \(a,b\), the only contributing Hamiltonian label is \(z=a+b\) in the binary Pauli labeling, and \(A_{ab}=\pm2h_z\). For distinct commuting labels, \(A_{ab}=0\).

Call \(H\) *generic for this theorem* when every \(h_z\ne0\) and every \(B_{ab}\ne0\) for distinct commuting \(a,b\). When \(n=1\), the latter condition is empty. This is an open, dense set of full Lebesgue measure: the coefficients are finitely many nonzero linear or quadratic polynomials. To see that each commuting-pair polynomial is nonzero, choose a Pauli label \(p\) anticommuting with both \(a,b\), and set \(q=p+a+b\). The two linear symplectic constraints have a solution because \(a,b\) are linearly independent. Then \(p,q\) commute, and \(H=P_p+P_q\) gives \(B_{ab}=\pm4\).

### S.Q2. The universal limiting compression

**Theorem S.Q1.** Let \(H\) be generic. For any real scaled-unitary space spanned by phase-decorated Pauli coordinates, choose a real-orthonormal coordinate basis \(F_j=e^{i\theta_j}P_{a_j}\), normalized in the Hilbert–Schmidt inner product divided by \(d\). Define

\[
(M_F(t))_{jk}=\operatorname{Re}\big(e^{-i\theta_j}K_{a_ja_k}(t)e^{i\theta_k}\big).
\]

Then, simultaneously over every such space,

\[
\lim_{t\downarrow0}M_F(t)=-I.
\tag{S.Q2}
\]

Consequently every test in this whole coordinate class is strictly negative for all sufficiently small positive \(t\).

**Proof.** Genericity makes the signs constant on some interval \(0< t< t_0\). They are positive on the diagonal, \(\operatorname{sign}A_{ab}\) for anticommuting pairs, and \(\operatorname{sign}B_{ab}\) for distinct commuting pairs. Decompose the constant sign operator into diagonal, anticommuting, and commuting parts.

The diagonal part is

\[
D=\sum_{a>0}\tau_aP_a\otimes P_a=d^2\rho_I-I,
\qquad \rho_I=|\operatorname{vec}I/\sqrt d\rangle\langle\operatorname{vec}I/\sqrt d|.
\]

Its restriction to \(\rho_I^\perp\) is \(-I\).

For the anticommuting part define \(\widehat H=\sum_z\operatorname{sign}(h_z)P_z\). Since \(A_{ab}(H)=\pm2h_{a+b}\),

\[
\operatorname{sign}A_{ab}(H)=\tfrac12A_{ab}(\widehat H).
\]

The Pauli expansion of \(\rho_{e^{it\widehat H}}\) gives

\[
G_{\rm anti}=\frac{d^2}{2}\left.\frac{d}{dt}\rho_{e^{it\widehat H}}\right|_{t=0}.
\tag{S.Q3}
\]

The derivative of this rank-one projection is a sum of scalar multiples of \(|\widehat H\rangle\!\rangle\langle\!\langle I|\) and its adjoint. Its compression to \(\rho_I^\perp\) is zero. This step depends on the actual first-order Pauli coefficients; arbitrary antisymmetric sign arrays would not suffice.

It remains to examine

\[
C=\sum_{x\ne y,\ \epsilon_{xy}=1}\tau_y\operatorname{sign}(B_{xy})P_x\otimes P_y.
\]

Its Pauli-coordinate compression is

\[
T_{ab}=\frac1d\sum_{x\ne y,\ \epsilon_{xy}=1}
\operatorname{sign}(B_{xy})\operatorname{tr}(P_aP_xP_bP_y).
\tag{S.Q4}
\]

Pairing \((x,y)\) with \((y,x)\), using \(B_{xy}=B_{yx}\), makes every entry real: the paired traces are complex conjugates. The diagonal vanishes because \(P_aP_xP_a=\pm P_x\), whose trace against \(P_y\) is zero for \(x\ne y\).

If \(a,b\) anticommute, a nonzero four-Pauli trace has binary labels \(a+x+b+y=0\). Because \(x,y\) commute whereas \(a,b\) anticommute, the phase of \(P_aP_xP_bP_y\) is \(\pm i\); its trace is purely imaginary. The paired contribution therefore vanishes. Thus \(T\) is real symmetric, with zero diagonal and entries supported only on distinct commuting \(a,b\).

The scaled-unitary condition on distinct phase coordinates is exactly: the phase difference is \(0\bmod\pi\) for anticommuting labels and \(\pi/2\bmod\pi\) for commuting labels. The first type has \(T_{ab}=0\); the second becomes purely imaginary after inserting the phases and vanishes on taking the real part. Hence the real compression of \(T\) is zero on every allowed coordinate frame, proving (S.Q2).

If a label is repeated with two real-independent phases, its space is \(\mathbb CP_a\), and no distinct label can coexist with it. In the orthonormal real basis \(P_a,iP_a\), the limiting compression is also \(-I_2\). Thus the statement covers repeated labels as well. \(\square\)

The same conclusion holds around any Clifford gate, and under Clifford multiplication on either side. Clifford conjugation permutes Pauli labels with signs, maps this coordinate class to itself, and unitarily transports the sign operator and its quadratic forms. This is only covariance, not a new Clifford classification.

### S.Q3. An explicit uniform radius for each generic Hamiltonian

Let \(M\ge\|H\|_{\rm op}>0\), and let

\[
a=\min_{\epsilon_{uv}=-1}|A_{uv}|>0,
\qquad
b=\min_{u\ne v,\ \epsilon_{uv}=1}|B_{uv}|>0.
\]

For \(n=1\), omit the \(b\)-dependent constraint. Define

\[
t_0=\min\left\{\frac1{4M},\frac{a}{8M^2},\frac{b}{8M^3}\right\}.
\tag{S.Q5}
\]

For \(0< t\le t_0\), all signs are as in Theorem S.Q1. Indeed the normalized Hilbert–Schmidt norm bounds the \(k\)-th conjugation coefficient by \((2Mt)^k/k!\). Since \(e^{2Mt}<2\), the linear remainder is at most \(4M^2t^2\), and the quadratic remainder at most \((8/3)M^3t^3\). Diagonal entries are at least \(1-4M^2t^2\ge3/4\); anticommuting entries have magnitude at least \(at/2\); commuting off-diagonal entries have magnitude at least \(bt^2/2\). These also prove full support.

The fixed sign operator has \(\|G\|_{\rm op}\le N^2\). Right multiplication by \(U(t)\) is unitary in normalized Hilbert–Schmidt norm, so the normalized real-coordinate isometry \(E(t)\) obeys \(\|E(t)-E(0)\|\le\|U(t)-I\|_{\rm op}\le Mt\). Therefore

\[
\|K(t)-K(0)\|_{\rm op}\le 2N^2Mt.
\tag{S.Q6}
\]

The same bound applies uniformly to every real phase-coordinate compression. For distinct labels the phase columns are a complex isometry; for a repeated label the map from the two real coordinates to P_a and iP_a is a real isometry, so the same quadratic-form estimate applies:

\[
M_F(t)\preceq(-1+2N^2Mt)I.
\tag{S.Q7}
\]

In particular \(t\le\min\{t_0,1/(4N^2M)\}\) forces every coordinate test to be at most \(-I/2\). No count or enumeration of the coordinate frames is used.

### S.Q4. A full-dimensional two-qubit cone with a positive noncoordinate witness

Use lexicographic labels \(IX,IY,IZ,XI,XX,XY,XZ,YI,YX,YY,YZ,ZI,ZX,ZY,ZZ\). Let

\[
H_0=\sum_{a=1}^{15}aP_a,
\qquad
\sum_{a=1}^{15}|h_a-a|\le\frac1{64},
\qquad H=\sum h_aP_a.
\tag{S.Q8}
\]

**Theorem S.Q2.** For every Hamiltonian (S.Q8) and every \(0< t\le10^{-5}\), \(U=e^{itH}\) is full support and satisfies

\[
\eta(U):=\min_{a,b}|c_{ab}(U)|\ge6t^2,
\qquad M_F(U)\preceq-\frac{383}{500}I\prec-\frac34 I
\tag{S.Q9}
\]

for every phase-coordinate scaled-unitary space \(F\). In contrast, for

\[
V=\frac{(X+Y+Z)\otimes(X+Y+Z)}3,
\qquad w=\frac{\operatorname{vec}(VU)}2,
\]

one has \(\|w\|=1\), \(w\perp\psi_U\), cancellation of every traceless output-local completion, and

\[
\langle w,G(U)w\rangle\ge\frac{7383}{500}>\frac{59}4.
\tag{S.Q10}
\]

**Proof.** The matrix \(H_0\) is

\[
\begin{pmatrix}
30&14-16i&11-19i&-5-15i\\
14+16i&-6&15-3i&-3+3i\\
11+19i&15+3i&-24&-12+12i\\
-5+15i&-3-3i&-12-12i&0
\end{pmatrix}.
\]

The leading principal minors of \(51I-H_0\) are \(21,745,9207,208881\); those of \(51I+H_0\) are \(81,3193,59847,1579761\). Sylvester's criterion gives \(\|H_0\|_{\rm op}<51\). Thus (S.Q8) gives \(\|H\|<52\).

At \(H_0\), direct exact Pauli multiplication gives \(\min_{\epsilon_{ab}=-1}|A_{ab}|=2\) and \(\min_{a\ne b,\epsilon_{ab}=1}|B_{ab}|=16\). The latter finite list comprises the 45 unordered commuting pairs displayed in Section S.N. Under \(\Delta=H-H_0\),

\[
|B_{ab}(H)-B_{ab}(H_0)|
\le 2\|\Delta\|_{\rm op}(\|H\|_{\rm op}+\|H_0\|_{\rm op})
<\frac{103}{32}.
\]

This follows by writing the difference of squared commutator superoperators as \(L_\Delta L_H+L_{H_0}L_\Delta\), in either consistent conjugation convention. Consequently all quadratic signs persist and their magnitude exceeds \(16-103/32=409/32>12\). Also every \(h_a\ge63/64\), so every anticommuting linear coefficient has magnitude at least \(63/32>1\). We may use \(M=52,a=1,b=12\) uniformly.

The chosen time interval is strictly inside (S.Q5). The support bounds of Section S.Q3 give \(\eta\ge\min\{3/4,t/2,6t^2\}=6t^2\). Equation (S.Q6) gives

\[
2\cdot15^2\cdot52\cdot10^{-5}=\frac{117}{500}<\frac14.
\]

This yields (S.Q9).

The whole cone has the same limiting sign operator. Restrict \(K(0)\) to the nine labels \(XX,XY,XZ,YX,YY,YZ,ZX,ZY,ZZ\). Exact multiplication gives

\[
\begin{pmatrix}
-1&0&0&0&2&2&0&2&2\\
0&-1&0&6&0&2&6&0&2\\
0&0&-1&6&6&0&6&6&0\\
0&6&6&-1&0&0&0&2&2\\
2&0&6&0&-1&0&6&0&2\\
2&2&0&0&0&-1&6&6&0\\
0&6&6&0&6&6&-1&0&0\\
2&0&6&2&0&6&0&-1&0\\
2&2&0&2&2&0&0&0&-1
\end{pmatrix}.
\]

Its entries sum to \(135\). The coefficient vector of \(V\) on these labels is \((1/3,\ldots,1/3)\), so the limiting Rayleigh quotient is exactly \(15\). Since \((X+Y+Z)^2=3I\), \(V\) is traceless unitary; it is a normalized cancellation witness for every \(U\). Applying (S.Q6) gives (S.Q10). \(\square\)

The coefficient ball has nonempty interior in all fifteen Hamiltonian variables, and positive times range over an interval. Thus this is a stable full-dimensional family, not an isolated rational example. Its positive-witness conclusion is compatible with the stronger preceding near-Clifford positivity theorem reproduced in Section S.C; the coordinate-certificate conclusion is uniform failure of every coordinate test on this family and, more generally, Theorem S.Q1.

**Physical gain corollary, using the attributed slope inequality.** The known cancellation-witness bound is \(g(U)\ge\eta(U)\langle w,G(U)w\rangle/d^2\). With \(d^2=16\), (S.Q9)–(S.Q10) imply

\[
g(U)>\frac{177}{32}t^2.
\tag{S.Q11}
\]

The slope inequality and its normalization follow from Section S.W, with all weights equal to one, using S=tQ up to the first sign crossing. The score \(59/4\) alone is not a gain bound; the support factor \(\eta/d^2\) is indispensable.

### S.Q5. Average-case failure under Gaussian Hamiltonians (n >= 2)

The deterministic result has a probabilistic consequence, with a direct proof that avoids unspecified small-ball theorems.

**Lemma S.Q3 (exact quadratic-coefficient law).** Fix \(n\ge2\), and let \(h_z\) be independent standard real Gaussian variables. For any distinct commuting Pauli labels \(a,b\),

\[
B_{ab}=4\sum_{j=1}^{m}\sigma_jX_jY_j,
\qquad m=\frac{d^2}{8},\quad \sigma_j\in\{\pm1\},
\tag{S.Q12}
\]

where the \(2m\) variables \(X_j,Y_j\) are distinct coefficients and hence independent standard Gaussians. In particular \(B_{ab}/4\) has characteristic function \((1+s^2)^{-m/2}\). For two qubits it is exactly a centered Laplace variable of scale one; hence \(B_{ab}\) has centered Laplace law of scale four. For all \(n\ge2\),

\[
\Pr(|B_{ab}|\le\varepsilon)\le\varepsilon/4.
\tag{S.Q13}
\]

**Proof.** Put \(z=a+b\). Only unordered Hamiltonian-label pairs \(\{p,p+z\}\), with \(p\) anticommuting with both \(a\) and \(b\), contribute. The two affine symplectic constraints give \(d^2/4\) labels, partitioned into \(m=d^2/8\) disjoint pairs. Within a pair the two Pauli matrices commute. Expanding the double commutator gives each pair's coefficient \(\pm4h_ph_{p+z}\). This proves (S.Q12).

The characteristic function of a product \(XY\) is \((1+s^2)^{-1/2}\), obtained by first conditioning on \(X\) and then evaluating a one-dimensional Gaussian integral. Products for disjoint pairs are independent, and each is symmetric, so the signs do not matter. For \(m=2\), the characteristic function is \((1+s^2)^{-1}\), the centered scale-one Laplace law. For larger \(m\), convolving that density with the remaining independent products preserves its density supremum \(1/2\). After scaling by four, the density supremum is at most \(1/8\), which gives (S.Q13). \(\square\)

Let \(C=N(d^2-4)/4\) be the number of unordered distinct commuting nonidentity Pauli pairs. For \(0< t<1\), define

\[
R_t=\sqrt{2\log(2N/t)},\quad L_t=NR_t,
\quad p(t)=\min\{1,\ t+4N\sqrt{2/\pi}\,L_t^2t+2C L_t^3t\}.
\tag{S.Q14}
\]

**Theorem S.Q4 (vanishing detection probability).** Whenever \(t\le1/(4N^2L_t)\), the probability that every coordinate test has compression at most \(-I/2\), and that \(U(t)\) has full support, is at least \(1-p(t)\). Thus the detection probability of the **union of every allowed coordinate test**, even if all are run, is

\[
O_d\big(t(\log(1/t))^{3/2}\big)\longrightarrow0.
\tag{S.Q15}
\]

**Proof.** The Gaussian tail bound and a union bound give \(\Pr(\max_z|h_z|>R_t)\le t\). On its complement, \(\|H\|\le L_t\). Exclude also the events

\[
\min_z|h_z|\le4L_t^2t,
\qquad
\min_{a< b,\epsilon_{ab}=1}|B_{ab}|\le8L_t^3t.
\]

The first exclusion costs at most \(4N\sqrt{2/\pi}L_t^2t\), since a standard Gaussian density is bounded by \(1/\sqrt{2\pi}\). By (S.Q13), the second costs at most \(2CL_t^3t\). No independence between these events is needed. Outside all exclusions, \(a>8L_t^2t\) and \(b>8L_t^3t\), so (S.Q5) and (S.Q7) apply with \(M=L_t\). The stated extra condition gives the \(-I/2\) margin. Finally \(L_t=O_d(\sqrt{\log(1/t)})\), yielding (S.Q15). \(\square\)

For n >= 2, if the near-Clifford theorem reproduced in Section S.C is additionally invoked and \(tL_t<1/(2d^3N)\), the same good event has \(g(U(t))>0\). Consequently, the probability of **positive physical gain but simultaneous failure of every coordinate certificate** tends to one with the explicit error bound (S.Q14). The positivity theorem and the test-failure theorem were separate preceding results; both are reproduced here with their respective proofs.


## S.P. Failure of the continuous product-unitary family

Equations in this section use the S.P namespace.

### S.P1. Statement

Use the same fifteen lexicographic two-qubit labels, indexed by \(a=1,\ldots,15\). Define the exact rational Hamiltonian

\[
\overline H=\sum_{a=1}^{15}\overline h_aP_a,\qquad
\overline h_a=\begin{cases}a,&P_a\text{ has one identity factor},\\a/8,&P_a\text{ has no identity factor}.\end{cases}
\tag{S.P1}
\]

Consider every Hamiltonian \(H=\sum h_aP_a\) with

\[
\sum_a|h_a-\overline h_a|\le\frac1{4096},
\qquad 0< t\le10^{-7},\qquad U=e^{itH}.
\tag{S.P2}
\]

**Theorem S.P1.** Every target in (S.P2) is full support. Every trace-zero product unitary \(V=A\otimes B\), with \(A,B\in U(2)\), has

\[
\left\langle\frac{\operatorname{vec}(VU)}2,
G(U)\frac{\operatorname{vec}(VU)}2\right\rangle
\le-\frac{99811}{100000}<-\frac{99}{100}.
\tag{S.P3}
\]

This covers the entire continuous set of these witnesses, and hence every convex mixture of their rank-one witness matrices. All phase-Pauli coordinate tests also fail by the universal theorem.

Nevertheless, the fixed witness

\[
V_* =\frac{(IX+XY+XZ)(XI+YX+ZX)}3
\tag{S.P4}
\]

is trace-zero unitary and satisfies

\[
\left\langle\frac{\operatorname{vec}(V_*U)}2,
G(U)\frac{\operatorname{vec}(V_*U)}2\right\rangle
\ge\frac{2298299}{900000}>\frac52.
\tag{S.P5}
\]

It follows from (S.P3)–(S.P5) that \(V_*\) is not a product unitary in the physical tensor decomposition. The six Paulis in (S.P4) form two mutually commuting anticommuting triples, so the witness is a product of directions in a different two-qubit tensor decomposition. No assertion that this larger class is complete is made.

### S.P2. Limiting product score

Let \(K(0)\) and \(S_{ab}\) denote the limiting compression and transfer-sign array. As proved in Section S.Q, \(K(0)\) is real symmetric, its diagonal is \(-1\), and its off-diagonal entries vanish on anticommuting labels. The anticommuting-sign contribution to the entire target-orthogonal compression vanishes.

For a unit Bloch vector \(x\), conjugation by \(x\cdot\sigma\) sends \(\sigma_i\) to \(\sum_k(2x_ix_k-\delta_{ik})\sigma_k\). Thus for

\[
V=(x\cdot\sigma)\otimes(y\cdot\sigma),\qquad \|x\|=\|y\|=1,
\]

the diagonal sign-operator contribution is \(-1\), and the only possible remaining terms come from two-body commuting label pairs with both indices different. Explicitly,

\[
\langle\operatorname{vec}(V)/2,G(0)\operatorname{vec}(V)/2\rangle
=-1+8\sum_{i< k,\ j< l}
\big(S_{ij,kl}+S_{il,kj}\big)x_ix_ky_jy_l.
\tag{S.P6}
\]

Here \(ij\) abbreviates \(\sigma_i\otimes\sigma_j\), and \(i,j,k,l\in\{X,Y,Z\}\). This formula follows either by direct conjugation or from the Pauli trace identity; it does not rely on numerical optimization over Bloch vectors.

For the Hamiltonian (S.P1), the nine sign sums in (S.P6) are all zero. The following exact quadratic coefficients establish this:

| First pair | Second pair | \(B\) on first pair | \(B\) on second pair |
| --- | --- | ---: | ---: |
| XX, YY | XY, YX | \(1179/8\) | \(-1127/8\) |
| XX, YZ | XZ, YX | \(-1473/16\) | \(1591/16\) |
| XY, YZ | XZ, YY | \(419/8\) | \(-351/8\) |
| XX, ZY | XY, ZX | \(-729/8\) | \(803/8\) |
| XX, ZZ | XZ, ZX | \(1115/16\) | \(-949/16\) |
| XY, ZZ | XZ, ZY | \(-207/8\) | \(301/8\) |
| YX, ZY | YY, ZX | \(449/8\) | \(-321/8\) |
| YX, ZZ | YZ, ZX | \(-369/16\) | \(647/16\) |
| YY, ZZ | YZ, ZY | \(205/8\) | \(-53/8\) |

Consequently the limiting score is **exactly \(-1\) for every pair of Bloch directions**.

Now consider every trace-zero product unitary \(A\otimes B\). Its trace condition says \(\operatorname{tr}A\operatorname{tr}B=0\). Suppose without loss of generality \(\operatorname{tr}A=0\). Up to irrelevant phases,

\[
A=x\cdot\sigma,\qquad B=\cos\theta\,I+i\sin\theta\,y\cdot\sigma.
\]

The coefficient vectors of \(A\otimes I\) and \(A\otimes(y\cdot\sigma)\) are real. Their cross term in the real matrix \(K(0)\) vanishes because the two vectors carry a relative factor \(i\). The first vector has limiting score \(-1\), since its three Pauli coordinates anticommute; the second has limiting score \(-1\) by (S.P6). Their combination therefore also has score \(-1\). The case \(\operatorname{tr}B=0\) is identical. This proves the whole continuous product-class boundary at the limit.

### S.P3. The rescue witness

Within each triple in (S.P4), the three Pauli matrices anticommute. Every matrix in the first triple commutes with every matrix in the second. Hence the numerator in (S.P4) is Hermitian and its square is \(9I\). Its Pauli expansion is

\[
3V_*=IY+IZ+XX+YI+YY-YZ+ZI-ZY+ZZ,
\tag{S.P7}
\]

so it is also traceless. A direct exact contraction with the limiting sign operator gives

\[
\langle\operatorname{vec}(V_*)/2,G(0)\operatorname{vec}(V_*)/2\rangle=\frac{23}{9}.
\tag{S.P8}
\]

Section S.N gives the full integer limiting compression. Together with the coefficient vector in (S.P7), it verifies (S.P8) by exact matrix multiplication.

### S.P4. Uniformity over the Hamiltonian ball and time interval

For (S.P1), the sum of absolute Pauli coefficients is \(165/4\), so \(\|\overline H\|\le165/4\). The ball (S.P2) therefore has \(\|H\|<42\). Exact multiplication gives

\[
\min_{a,b\text{ anticommute}}|A_{ab}(\overline H)|=\frac54,
\quad
\min_{a\ne b\text{ commute}}|B_{ab}(\overline H)|=\frac14.
\]

The perturbation bound from Section S.Q gives

\[
|B_{ab}(H)-B_{ab}(\overline H)|
\le 2\cdot\frac1{4096}\left(42+\frac{165}4\right)
=\frac{333}{8192}.
\]

Thus all quadratic signs persist and every magnitude exceeds
\(1/4-333/8192=1715/8192>1/5\). Every anticommuting linear magnitude exceeds \(5/4-2/4096>1\). We may use the uniform values

\[
M=42,\qquad a=1,\qquad b=1/5.
\]

The interval \(0< t\le10^{-7}\) is strictly inside the Taylor sign-stability radius (S.Q5) of Section S.Q. It follows that all targets are full support, with

\[
\eta(U)\ge t^2/10.
\]

For every normalized trace-zero matrix direction, the same fixed-sign perturbation estimate bounds the change of score by

\[
2\cdot15^2\cdot42\cdot10^{-7}=\frac{189}{100000}.
\]

Subtracting this from (S.P8), and adding it to the exact product score \(-1\), gives (S.P3) and (S.P5). This estimate is independent of the product-unitary parameters, so the assertion holds simultaneously over the whole continuous product class.

Using the previously attributed cancellation-witness gain inequality, these targets also obey

\[
g(U)>\frac{t^2}{64}.
\]

Again, the factor \(\eta/d^2\) is essential; the positive Rayleigh score alone is not the gain.


## S.A. Explicit support geometry and the cross-only gauge

### S.A1. The exact convex object and the original-problem boundary

Let `d >= 2`, let `phi = vec(I_d)/sqrt(d)` with row vectorization, and let `Pi = I - |phi>< phi|`. On `H_0 = phi^perp`, define

\[
\mathcal D_d=\{Q\succeq0: Q\phi=0,\quad
\operatorname{Tr}_{\rm ref}Q=I_d/d\}.
\]

Every element automatically has trace one. This is precisely the set of normalized positive witnesses which annihilate every output-local traceless completion `m tensor I`. It is not the entire bounded-completion dual set in Savadatti--Zhang, Theorem 4: their general dual permits a nonzero output marginal deviation and subtracts an absolute-value completion penalty. The restriction here is stronger and has zero completion penalty.

For a target `U`, transport by `T_U = I tensor U^T`. Then `T_U phi = phi_U`, the output partial trace is unchanged, and the corresponding witness body is `D_d(U)=T_U D_d T_U^*`. Thus all statements below hold for every target after this transport, including full-support targets. Compatibility with the signs of an actual weighted target is a separate requirement, verified in Section S.W.

A rank-one member is exactly

\[
Q_V=|\operatorname{vec}V\rangle\langle\operatorname{vec}V|/d,
\qquad V V^*=V^*V=I_d,\qquad\operatorname{Tr}V=0.
\]

Proof: write a normalized vector as `vec(V)/sqrt(d)`. Target orthogonality is `Tr V=0`; the marginal condition is `VV*=I`. A square matrix satisfying the latter is unitary. In particular, every vector in every completion-free real scaled-unitary space is included in this rank-one class. Any failure for the entire rank-one class defeats every choice of such real spaces, including continuously rotated and noncoordinate ones.


### S.A2. A fully explicit rank-d exposed witness in the orthogonal face

Assume `d >= 3`. Let `e_i` be the standard basis, let `1=sum_i e_i`, and define

\[
v_i=\frac{\mathbf1-e_i}{\sqrt{d-1}},\qquad
A_i=|e_i\rangle\langle v_i|,\qquad
a_i=\operatorname{vec}(A_i),\quad 1\le i\le d.
\]

The vectors `a_i` are orthonormal, each `A_i` has zero trace, and `sum_i A_i A_i^*=I`. Set

\[
\mathcal S=\operatorname{span}_{\mathbb C}\{a_1,\ldots,a_d\},
\quad P_{\mathcal S}=\sum_i|a_i\rangle\langle a_i|,
\quad Q_* = P_{\mathcal S}/d.
\tag{S.A2.1}
\]

Then `Q_* in D_d`, with rank `d`. Moreover it is the **unique** member of `D_d` supported on `S`, and consequently the unique maximizer of `Tr(P_S Q)` over `D_d`, whose value is one.

Proof: let `R=(R_ij)` be the coefficient matrix of an operator supported on `S`. Since

\[
\langle v_j,v_i\rangle=
\begin{cases}1,&i=j,\\c=(d-2)/(d-1),&i\ne j,\end{cases}
\]

its output marginal is

\[
\mathcal L(R)=cR+(1-c)\operatorname{diag}R.
\tag{S.A2.2}
\]

As `c>0`, the condition `L(R)=I/d` forces `R=I/d`. Finally, `Tr(P_S Q)<=1` for every density matrix, with equality only when supported on `S`.

Equivalently, `A_i A_j^*=< v_i,v_j>|i>< j|` are all nonzero and linearly independent, so the same extremality follows from Choi's criterion. The orthogonality-to-target requirement is already verified by the zero diagonals of the `A_i`.

Every matrix in `S` has the form `diag(z)(J-I)/sqrt(d-1)`. Its row Gram matrix has off-diagonal entries `c z_i conjugate(z_j)`. It cannot be a nonzero scalar multiple of a unitary: unitarity would force all row norms to be the same positive number, while those off-diagonal entries could not vanish. This is an immediate qualitative obstruction to pure completion-free witnesses.

### S.A3. Exact best overlap of every tracezero unitary

The qualitative obstruction admits an exact formula:

\[
\boxed{\max_{V\text{ unitary},\ \operatorname{Tr}V=0}
\operatorname{Tr}(P_{\mathcal S}Q_V)
=\frac{4(d-1)}{d^2}.}
\tag{S.A3.1}
\]

The same maximum holds if the tracezero constraint is omitted.

**Upper bound.** First use duality of the operator and nuclear norms:

\[
\begin{aligned}
\max_{V\text{ unitary}}\|P_{\mathcal S}\operatorname{vec}V\|_2
&=\max_{A\in\mathcal S,\ \|A\|_F=1}
\max_{V\text{ unitary}}|\operatorname{Tr}(A^*V)|\\
&=\max_{A\in\mathcal S,\ \|A\|_F=1}\|A\|_*.
\end{aligned}
\]

Write `A=diag(z) B`, with `B=(J-I)/sqrt(d-1)` and `sum_i |z_i|^2=1`. Put `t_i=|z_i|^2`. Then

\[
f(t)=\|A\|_*=
\operatorname{Tr}\sqrt{B^*\operatorname{diag}(t)B}.
\]

The map `f` is concave in `t` by the operator concavity of square root, and is invariant under every coordinate permutation because `B` commutes with permutation matrices. Averaging `t` over all permutations yields

\[
f(t)\le f(1/d,\ldots,1/d)
=\frac{2(d-1)}{\sqrt{d(d-1)}}.
\]

Here `J-I` has singular values `d-1,1,...,1`. Square the bound and divide by `d` to obtain (S.A3.1).

**Tracezero attainment.** Choose unit-modulus numbers `z_i` with `sum_i z_i=0` (the d-th roots of unity suffice), let `D=diag(z_i)`, and put

\[
V=D(2J/d-I).
\tag{S.A3.2}
\]

The factor `2J/d-I` is a Hermitian unitary reflection. Its diagonal entries are `2/d-1`, so `Tr V=0`. Each off-diagonal entry in row i is `2z_i/d`, giving

\[
\frac1d\sum_i|\langle a_i,\operatorname{vec}V\rangle|^2
=\frac1d\sum_i\frac{4(d-1)}{d^2}
=\frac{4(d-1)}{d^2}.
\]

Thus for `d=4`, the mixed optimum is one and the exact pure optimum is `3/4`. For

\[
K=P_{\mathcal S}-\frac78\Pi,
\]

the rank-four witness gives `Tr(KQ_*)=1/8`, whereas **every** pure completion-free witness has value at most `-1/8`. This defeats all real scaled-unitary frame methods, regardless of coordinates or continuous rotations. The statement concerns this abstract objective, not by itself the Pauli-sign gradient at a particular target; Section S.W supplies the weighted physical realization separately.


### S.A4. Cross-only representation of every objective modulo invisible local corrections

This algebraic reduction places the abstract construction in the two-register correlation sector. Section S.W separately establishes sign-pattern realizability for its weighted physical instance.

For `K=Pi K Pi`, put

\[
L=\operatorname{Tr}_{\rm ref}K,\quad
R=\operatorname{Tr}_{\rm out}K,\quad
\Delta=L-R^T.
\]

The matrix Delta is Hermitian traceless. Direct vectorization gives, for Hermitian traceless m,

\[
\operatorname{Tr}_{\rm ref}\Pi(m\otimes I)\Pi
=(d-2/d)m,
\qquad
\bigl(\operatorname{Tr}_{\rm out}\Pi(m\otimes I)\Pi\bigr)^T
=-2m/d.
\]

Their difference is `dm`. Set `m=-Delta/d` and

\[
K'=K+\Pi(m\otimes I)\Pi,\qquad
B=\operatorname{Tr}_{\rm ref}K'.
\]

Then `Tr_out K'=B^T`, and `Tr(K'Q)=Tr(KQ)` for every Q in D_d. Define

\[
G=K'-\frac12\bigl(
|\operatorname{vec}B\rangle\langle\operatorname{vec}I|
+|\operatorname{vec}I\rangle\langle\operatorname{vec}B|
\bigr).
\tag{S.A4.1}
\]

Both partial traces of G vanish, and `Pi G Pi=K'`. Indeed the two added rank-one terms have output partial trace `2B` and input partial trace `2B^T`. Their compression vanishes since every term has one endpoint proportional to phi. Thus

\[
\operatorname{Tr}(GQ)=\operatorname{Tr}(KQ)
\quad\text{for all }Q\in\mathcal D_d.
\]

For `d=2^n`, G is therefore a real linear combination of only cross-register nonidentity Pauli products, with no local or identity component. The sharp rank obstruction and pure overlap separation survive this representation. Transport by `T_U` retains the zero partial traces and all bounds.

However, (S.A4.1) generally yields arbitrary real Pauli coefficients. The motivating fixed part has the very special coefficients `sign(c_ab(U))`, or in a weighted interface coefficients whose signs must agree with those correlations. This generic representation alone does not satisfy that condition; Section S.W establishes it for a specific positive-weight physical instance. The gauge alone is not a target-generated counterexample. The separate realization in Section S.W proves the weighted rank obstruction; neither construction settles the equal-weight Conjecture 14.


## S.B. Exact coverage of all pure cancellation witnesses in dimension four

Fix row vectorization and a unitary target \(U\in U(4)\). A normalized vector \(w\) cancels every output-local traceless Hermitian completion and is orthogonal to \(\psi_U\) if and only if \(w=\operatorname{vec}(VU)/2\) for a traceless unitary \(V\). Indeed write \(w=\operatorname{vec}(AU)/2\); the marginal condition gives \(AA^*=I\), and orthogonality gives \(\operatorname{Tr}A=0\).

### S.B1. One conjugacy family of six-dimensional frames covers all pure witnesses

Let

\[
\mathcal L_0=\{(x\cdot\sigma)\otimes I+iI\otimes(y\cdot\sigma):x,y\in\mathbb R^3\}.
\]

Every traceless unitary \(V\in U(4)\) belongs, up to a common phase, to \(W\mathcal L_0W^*\) for some \(W\in U(4)\). Conversely every element of every such space is traceless and scaled unitary. Consequently optimization over all conjugates of this real six-dimensional frame, including its real unit sphere, is exactly optimization over all pure cancellation witnesses. No finite collection of coordinate frames is asserted to suffice.

#### Proof

Write the eigenvalues of \(V\) as \(\lambda_1,\ldots,\lambda_4\) on the unit circle. In its characteristic polynomial, \(e_1=\operatorname{Tr}V=0\) and

\[
e_3=(\det V)\sum_j\lambda_j^{-1}
=(\det V)\overline{\operatorname{Tr}V}=0.
\]

Hence the characteristic polynomial is even. Its multiset of roots can therefore be ordered \((a,-a,b,-b)\), with \(|a|=|b|=1\). Choose \(\varphi,\theta\) so that \(a=e^{i(\varphi+\theta)}\) and \(b=e^{i(\varphi-\theta)}\). After permutation of eigenvectors the diagonal unitary is

\[
e^{i\varphi}\bigl(\cos\theta\,Z\otimes I+i\sin\theta\,I\otimes Z\bigr).
\]

Normal spectral decomposition supplies \(W\). Conversely, for \(L=(x\cdot\sigma)\otimes I+iI\otimes(y\cdot\sigma)\), the two Hermitian tensor summands commute and their squares are \(\|x\|^2I\) and \(\|y\|^2I\). Therefore

\[
L^*L=LL^*=(\|x\|^2+\|y\|^2)I,\qquad\operatorname{Tr}L=0.
\]

Conjugation preserves these identities. \(\square\)

### S.B2. Exact optimization identity

For any Hermitian fixed part \(G\), define \(e_j(W,U)=\operatorname{vec}(F_j(W)U)/2\) for the six generators \(F_j(W)=WF_jW^*\), and let \(E(W,U)\) collect these columns. Then

\[
\max_{\substack{\operatorname{Tr}V=0\\V^*V=I}}
\left\langle\frac{\operatorname{vec}(VU)}2,G\frac{\operatorname{vec}(VU)}2\right\rangle
=\max_{W\in U(4)}\lambda_{\max}\!\left(\operatorname{Re}[E(W,U)^*GE(W,U)]\right).
\]

Both maxima are attained by compactness. The real matrix restriction and common phase invariance are essential. This reduces the whole pure-witness problem to one continuous conjugacy family. It does not make the nonconvex W optimization a polynomial-time algorithm and does not replace mixed witnesses or the original bounded-completion KKT test.


## S.F. A rank gap for finite-uncertainty Pauli fidelity bounds

In Pauli-limited channel certification, a positive rank-one slope witness need not exist even when a mixed-state witness certifies an improvement. The previously constructed two-qubit example requires rank four in the local slope problem. Here the same example yields a rank-four separation at finite uncertainty, even if the observed center differs slightly from the target correlations. A rank-limited certificate is allowed to use positivity slacks with arbitrary overlap with the target.

### S.F1. Finite-radius certificate

Use \(d\) for the system dimension, \(D=d^2\), and \(C=|\phi\rangle\langle\phi|\) for the unitary target Choi state. Let \(O_i\) denote the nonidentity cross Pauli observables and \(L_a=P_a\otimes I\) the output-local ones. Put \(c_i=\operatorname{tr}(C O_i)\), all nonzero. Let \(w_i>0,\ell_a>0\) be the corresponding error weights. The center of the observed box is \(c_i+e_i\) for the cross data and \(e_a\) for the output-local data, with respective radii \(\rho w_i,\rho\ell_a\). The reference marginal is fixed to \(I/d\).

For a PSD slack \(S\), set \(s_i=\operatorname{tr}(S O_i)\) and \(s_a=\operatorname{tr}(S L_a)\). Orthogonality of the Pauli expansion gives the fidelity certificate
\[
\begin{aligned}
B_{\rho,e}(S)={}&
 1-\operatorname{tr}(CS)
 +D^{-1}\left(\sum_i e_i(c_i-s_i)-\sum_a e_a s_a\right)\\
&-\frac{\rho}{D}\left(\sum_i w_i|c_i-s_i|+\sum_a\ell_a|s_a|\right).
\end{aligned}
\tag{S.F1}
\]
Indeed the measured coefficients of \(C-S\) are \((c_i-s_i)/D,-s_a/D\); its remaining terms are fixed on the trace-preserving affine space. The box minimum of this linear form is (S.F1). Adding \(\operatorname{tr}(SX)\ge0\) yields the claimed bound for every physical feasible \(X\). Conversely, every dual PSD slack is covered by this parametrization, since the measured coefficients of \(C-S\) are unique. If \(|e_i|<\rho w_i,|e_a|<\rho\ell_a\), mixing the target with a sufficiently small positive multiple of \(I/D\) gives a strictly feasible positive definite state, so maximizing (S.F1) gives the physical minimum fidelity by SDP duality. With \(S=0\), (S.F1) is the exact positivity-free linear bound. Reference-local and identity coefficients are absorbed into the fixed affine term.

Put
\[
 G=\sum_i w_i\operatorname{sign}(c_i)O_i,\qquad
 F(Q)=\operatorname{tr}(GQ)-\sum_a\ell_a|\operatorname{tr}(L_aQ)|,\qquad
 W=\sum_iw_i+\sum_a\ell_a.
\]
Assume some \(r\ge1\) and \(\gamma_-,\gamma_+>0\) have the following properties:

1. \(F(Q)\le-\gamma_-\) for every rank-at-most-\(r\) density matrix supported on \(\phi^\perp\).
2. \(F(Q_+)\ge\gamma_+\) for some density matrix supported on \(\phi^\perp\).

Let \(\sigma=\min_i|c_i|\). For a uniform relative center error \(0\le\kappa<1\), assume \(|e_i|\le \kappa\rho w_i\), \(|e_a|\le\kappa\rho\ell_a\). Set \(\bar\gamma_\pm=\gamma_\pm-\kappa W\), and suppose these are positive.

**Theorem S.F1.** If
\[
 0<\rho\le \frac{D\bar\gamma_-}{(1+\kappa)^2 W^2},
\tag{S.F2}
\]
then \(\max_{S\succeq0,\ \operatorname{rank}S\le r}B_{\rho,e}(S)=B_{\rho,e}(0)\). The unrestricted bound exceeds \(B_{\rho,e}(0)\) by at least \(\rho\sigma\bar\gamma_+/D\), witnessed by the slack \(\sigma Q_+\).

### S.F2. Proof including slacks that overlap the target

For \(\rho>0\) define the centered score on all density matrices by
\[
 F_e(Q)=F(Q)-\rho^{-1}\left(\sum_i e_i\operatorname{tr}(O_iQ)+\sum_a e_a\operatorname{tr}(L_aQ)\right).
\]
The center assumption gives \(|F_e(Q)-F(Q)|\le\kappa W\) and a trace-norm Lipschitz constant at most \((1+\kappa)W\) for \(F_e\). Convexity of absolute value gives \(|c_i|-|c_i-s_i|\le\operatorname{sign}(c_i)s_i\). For \(S\ne0\), write \(Q=S/\operatorname{tr}S\) and \(a=\operatorname{tr}(CQ)\in[0,1]\). Thus
\[
 B_{\rho,e}(S)-B_{\rho,e}(0)
 \le \operatorname{tr}(S)\left[\frac{\rho}{D}F_e(Q)-a\right].
\tag{S.F3}
\]
At \(a<1\), the normalized target-orthogonal compression \(Q_\perp=(I-C)Q(I-C)/(1-a)\) has rank at most \(\operatorname{rank}Q\). Purify \(Q\), project the purification onto \(I-C\) and normalize. The absolute overlap with the original purification is \(\sqrt{1-a}\). The trace distance of the pure projectors is \(2\sqrt a\) by the two-dimensional eigenvalue formula. Partial trace gives \(\|Q-Q_\perp\|_1\le2\sqrt a\). For rank at most \(r\) it follows that
\[
 F_e(Q)\le-\bar\gamma_-+2(1+\kappa)W\sqrt a .
\tag{S.F4}
\]
For \(a=1\), (S.F4) follows from \(F_e(Q)\le(1+\kappa)W\) and \(\bar\gamma_-\le W\). The latter follows because the rank-one orthogonal set is nonempty and \(F(Q)\ge-W\) there. Combining (S.F3)–(S.F4), and completing the square in \(\sqrt a\), gives an upper bound
\[
 \operatorname{tr}(S)\left[-\frac{\rho}{D}\bar\gamma_-
                              +\left(\frac{\rho(1+\kappa)W}{D}\right)^2\right].
\]
This is nonpositive under (S.F2). For the unrestricted lower bound take \(S=\sigma Q_+\). Every coordinate \(c_i-s_i\) stays on the original closed sign half-line, since a Pauli expectation has magnitude at most one, and \(\operatorname{tr}(CS)=0\). Hence (S.F3) is an equality, and the difference is at least \(\rho\sigma\bar\gamma_+/D\).

### S.F3. Explicit two-qubit application and limits

Use the previously verified full-support Cayley target and uncertainty weights from the sharp weighted rank-four construction, Section S.W6. Its margins are
\[
 \gamma_-=\frac{2723647}{1400000000},\qquad
 \gamma_+=\frac{835521}{200000000},\qquad
 W=\frac{3233}{224}+\frac{192}{10^6}+\frac{105}{6},\qquad
 \sigma\ge\frac{32}{10^{16}}.
\]
Here \(D=16\), \(r=3\) and \(Q_+\) has rank four. With \(\kappa=10^{-5}\) and \(\rho\le 1/50000\), both \(\bar\gamma_\pm\) are positive and inequality (S.F2) holds, by rational arithmetic. Every dual fidelity certificate using a PSD slack of rank at most three gives at most the linear bound throughout this finite box regime. The rank-four slack improves that bound by at least \(\rho[32(\gamma_+-10^{-5}W)/(16\cdot10^{16})]\).

Savadatti–Zhang's Theorem 4 and Appendix B already give the local obstruction and the finite-radius dual, respectively. The transfer step bounds arbitrary finite-radius slacks that are not target-orthogonal, which the local obstruction does not constrain directly. The separation applies to an actual positive-weight two-qubit instance and to centers in a relative neighborhood. Its numerical gain lower bound is small. The equal-weight full-support conjecture and measurement cost for an experimentally useful gain remain open. [1, Theorem 4 and Appendix B]

## S.T. A second-order positivity gain in Pauli-box fidelity certification

Let $C=|\phi\rangle\langle\phi|$ be the normalized Choi state of a unitary, and impose the trace-preserving marginal on Choi states. All nonidentity output-local and cross Pauli coordinates are individually measured. After dividing each observation radius by a common small scale $\rho$, let $\mathcal B$ be the fixed box in the real affine tangent space of Hermitian perturbations $Y$ with zero trace-preserving marginal. Write the interval of each measured perturbation coordinate as $[l_i,u_i]$. Assume $l_i\lt0\lt u_i$ for every such coordinate. Equivalently, the origin is an interior point of the box in the full trace-preserving tangent space; this is stronger than relative interior in the affine hull of a possibly degenerate box. The physical fidelity minimum is
\[
 V(\rho)=\min\{\operatorname{tr}(C(C+\rho Y)):\ Y\in\mathcal B,\ C+\rho Y\succeq0\}.
\]
Write the blocks of $Y$ in $\mathbb C\phi\oplus\phi^\perp$ as
$\left(\begin{smallmatrix}a&z^\dagger\\z&B\end{smallmatrix}\right)$, and let
\[
 a_*=\min\{a:\ Y\in\mathcal B,\ B\succeq0\}.
\]

**Theorem S.T1.** One has $V(\rho)=1+\rho a_*+O(\rho^2)$ as $\rho\downarrow0$. The value is exactly $1+\rho a_*$ on some positive interval if and only if a tangent optimizer $Y$ satisfies $z\in\operatorname{ran}B$. There is a full-support single-qubit unitary target and a centered box with positive weights for which the tangent value is exactly the positivity-free value, while
\[
 V(\rho)-(1+\rho a_*)=\Theta(\rho^2).
\]
For this example a rank-one positivity slack yields an explicit gain of this order.

### S.T1. Schur complement and tangent error control

The box $\mathcal B$ is compact because the measured coordinates span the tangent space. Uniformly on it, $1+\rho a>0$ for all sufficiently small $\rho$. At those radii, positivity is equivalent to
\[
 B\succeq \frac{\rho}{1+\rho a}zz^\dagger.
 \tag{S.T1}
\]
In particular every physical perturbation is tangent-feasible, giving $V(\rho)\ge1+\rho a_*$. Choose a tangent optimizer $Y_*$ and an interior point $Y^\circ=t(I/D-C)$ for sufficiently small $t>0$, with $D$ the Choi space dimension. It has $B^\circ=(t/D)I_{\phi^\perp}$. The convex combination $(1-\lambda)Y_*+\lambda Y^\circ$ has $B\succeq\lambda(t/D)I$, and $z,a$ remain uniformly bounded. Taking $\lambda=O(\rho)$ with a sufficiently large fixed constant makes (S.T1) hold, proving the quadratic error bound.

At a fixed tangent optimizer, (S.T1) holds for all sufficiently small positive $\rho$ exactly when $z$ lies in the range of $B$: for such $z$, $zz^\dagger\preceq (z^\dagger B^+z)B$ using its pseudoinverse. Conversely (S.T1) implies the range condition by testing vectors in the kernel of $B$. If the minimum $V(\rho)$ attains exactly $1+\rho a_*$ at one sufficiently small positive radius, its optimizer is a tangent optimizer satisfying this range condition. These implications prove the equivalence.

### S.T2. Full-support physical example

Use qubit Paulis $\sigma_1,\sigma_2,\sigma_3$. Let $U=-i( \sigma_1+2\sigma_2+3\sigma_3)/\sqrt{14}$, which induces the spatial rotation $R=vv^{\mathsf T}/7-I_3$ with $v=(1,2,3)^{\mathsf T}$. Let $\phi=(U\otimes I)\Phi$ for the standard normalized maximally entangled vector, and define $\phi_j=(U\sigma_j\otimes I)\Phi$, $C_j=|\phi_j\rangle\langle\phi_j|$. The four vectors $\phi,\phi_1,\phi_2,\phi_3$ are orthonormal and maximally entangled. The cross Pauli coefficients $c_{ij}=\operatorname{tr}(C(\sigma_i\otimes\sigma_j))$ agree with the entries of $R$ up to the usual input transpose sign. Every one is nonzero and their minimum magnitude is $c_{\min}=2/7$.

Set
\[
 W=i(|\phi_3\rangle\langle\phi|-|\phi\rangle\langle\phi_3|),
 \qquad Y_*=\tfrac12(C_1+C_2)-C+\eta W,\qquad \eta=1/100.
\]
The operator $W$ is the derivative of the Choi state of $Ue^{it\sigma_3}$ at $t=0$. Thus it has both partial traces zero, as does $Y_*$. For each cross observable $O_{ij}=\sigma_i\otimes\sigma_j$, set a centered box radius $w_{ij}=-\operatorname{sign}(c_{ij})\operatorname{tr}(Y_* O_{ij})$. Conjugation by $\sigma_1$ or $\sigma_2$ leaves the corresponding input column unchanged and reverses the other two columns. The contribution of $\tfrac12(C_1+C_2)-C$ to a cross coordinate is therefore $-c_{ij}$ for $j=1,2$ and $-2c_{ij}$ for $j=3$. The change from $\eta W$ is at most $2\eta$ in magnitude since $\|W\|_1=2$. This proves every $w_{ij}>0$. Give the output-local coordinates centered radii one, completing $\mathcal B$.

The positivity-free bound is $1-\rho$, attained over the box at $Y_*$. Indeed the objective depends only on cross coordinates with nonzero coefficients of the respective signs, and each coordinate is at its minimizing endpoint there. Also $Y_*$ is tangent-feasible with $a=-1$ and $B$ supported on $\phi_1,\phi_2$, so $a_*=-1$. Every tangent optimizer has the same cross coordinates as $Y_*$. It can differ only by an output-local Hermitian operator. Such an operator has zero diagonal expectation at each $\phi_j$. Its $\phi_3,\phi$ matrix entry is real, because it is the normalized trace of the product of $\sigma_3$ with a Hermitian operator conjugated by $U$. Therefore the $\phi_3$ diagonal of $B$ is still zero while the imaginary part of the $\phi_3$ component of $z$ is still $\eta$. If $B$ is positive, its zero diagonal there puts $\phi_3$ in its kernel. The range condition fails for every tangent optimizer.

To obtain a rank-one finite-scale certificate, for $0<\rho<1/2$ set $t=\rho\eta/(1-\rho)$, $y=\phi_3+i t\phi$ and $S=(c_{\min}/4)|y\rangle\langle y|$. All output-local Pauli coefficients of $S$ are zero: the two diagonal terms are zero on the maximally entangled vectors, while the cross term is purely imaginary times a real matrix entry. Every cross coefficient of $S$ has magnitude at most $(c_{\min}/4)(1+t^2)< c_{\min}$. Hence the signed cross coefficients of $C-S$ still have the original signs, and $Y_*$ minimizes $\operatorname{tr}[(C-S)(C+\rho Y)]$ over the box. For every feasible Choi state this linear form is a lower fidelity bound, since $S\succeq0$. In the $\phi,\phi_3$ block,
\[
 \langle y,(C+\rho Y_*)y\rangle
 = t^2(1-\rho)-2\rho\eta t=-\frac{\rho^2\eta^2}{1-\rho}.
\]
The certificate is therefore
\[
 1-\rho+\frac{c_{\min}\eta^2}{4(1-\rho)}\rho^2.
\]
Together with the upper estimate this proves the strict quadratic increment.

### S.T3. Scope

The earlier weighted two-qubit construction separates ranks at first order, including physical off-target slacks. This example instead identifies a genuinely second-order correction and gives a direct finite-radius rank-one witness. The example uses positive nonuniform weights. The equal-weight full-support rank-separation and uniform experimental sampling performance are separate questions.

The nondegeneracy assumption above is used to place $t(I/D-C)$ in the box. A statement using only $0$ in the relative interior of the box in its own affine hull does not justify that step. For example, take the full-support qubit target of S.T2, let the perturbation interval of the $Z\otimes Z$ coordinate be $\{0\}$, and let every other measured perturbation interval be $[-1,1]$. The origin is in this eleven-dimensional box's relative interior, but $\operatorname{tr}[(Z\otimes Z)t(I/4-C)]=-2t/7\ne0$ for every $t>0$. Thus the chosen direction is infeasible. This observation alone identifies a limitation of that proof. Proposition S.TD1 below goes further: it gives a full-support target and a centered degenerate box for which the ambient tangent prediction has an exact nonzero first-order error. Thus a relative-interior-only formulation of the unconditional ambient expansion is false and is withdrawn. Theorem S.TF1 gives a valid replacement on the entire class of relative-interior boxes, including degenerate boxes, by using the physical support face. Corollary S.TF2 characterizes exactly when the ambient formula remains valid. Proposition S.TF3 preserves the original ambient range criterion without an interior assumption. The explicit positive-weight second-order example above is unchanged.

The underlying Pauli-box dual is from [1]; the positive-block and Schur-complement identities used above are standard, as in [10, Appendix A].

### S.T4. Reduction to the physical support face

The first-order problem for a degenerate measurement box must be posed on the smallest positive-semidefinite face containing its physical affine slice. This section gives a formula valid for every compact box whose origin is in its standard relative interior, including boxes with zero-width coordinates. It also characterizes exactly when the unreduced tangent formula remains correct. No positive-width assumption is added.

#### S.T4.1. Setting and the physical support subspace

Let \(d\ge1\) be an integer, let \(\mathcal H=\mathbb C^d\otimes\mathbb C^d\), let \(D=d^2\), and let
\[
C=|\phi\rangle\langle\phi|,\qquad \|\phi\|=1,\qquad
T(C)=I_d/d,\qquad T=\operatorname{Tr}_{\rm out}.
\tag{S.TF1}
\]
Thus \(C\) is the normalized Choi projector of a unitary target. Write
\[
\mathcal V=\{Y=Y^\dagger:T(Y)=0\}
\]
for the real trace-preserving tangent space. Let \(\mathcal B\) be a nonempty compact convex subset of \(\mathcal V\), and assume
\[
0\in\operatorname{relint}\mathcal B.
\tag{S.TF2}
\]
Relative interior in (S.TF2) has its usual meaning, relative to the affine hull of \(\mathcal B\). In particular, the hypothesis permits degenerate coordinate boxes. The theorem below applies to the complete Pauli-coordinate boxes as a special case; its proof only needs compactness, convexity, and (S.TF2).

Because \(0\in\mathcal B\), its affine hull is the linear space
\[
\mathcal L=\operatorname{span}_{\mathbb R}\mathcal B
=\operatorname{aff}\mathcal B\subseteq\mathcal V.
\tag{S.TF3}
\]
Define the compact physical affine slice
\[
\mathcal K=
\{X\succeq0:T(X)=I_d/d,\ X-C\in\mathcal L\}
\tag{S.TF4}
\]
and its joint support
\[
E=\operatorname{span}_{\mathbb C}
\{\operatorname{ran}X:X\in\mathcal K\}.
\tag{S.TF5}
\]
Let \(P\) be the orthogonal projector onto \(E\). Since \(C\in\mathcal K\), one has \(\phi\in E\). Put
\[
F=E\cap\phi^\perp,\qquad Q_F=P-C.
\tag{S.TF6}
\]
The operator \(Q_F\) is the orthogonal projector onto \(F\).

For a Hermitian \(Y=PYP\), define its blocks on
\(E=\mathbb C\phi\oplus F\) by
\[
a(Y)=\langle\phi,Y\phi\rangle,\qquad
z_F(Y)=Q_FY\phi,\qquad
B_F(Y)=Q_FYQ_F\big|_F.
\tag{S.TF7}
\]
Here \(a(Y)\) is real, \(z_F(Y)\in F\), and \(B_F(Y)\) is a Hermitian operator on \(F\). Define the reduced tangent feasible set and value by
\[
\begin{split}
\mathcal T_F
&=\{Y\in\mathcal B:Y=PYP,\ B_F(Y)\succeq0\},\\
a_E&=\min_{Y\in\mathcal T_F}a(Y).
\end{split}
\tag{S.TF8}
\]
The set \(\mathcal T_F\) is compact and contains zero, so the minimum in (S.TF8) is attained. In particular \(a_E\le0\).

The physical fidelity value at scale \(\rho\ge0\) is
\[
V(\rho)=
\min\{\operatorname{tr}(C(C+\rho Y)):
Y\in\mathcal B,\ C+\rho Y\succeq0\}.
\tag{S.TF9}
\]
For every \(\rho\), this minimum is attained: its feasible set is a closed subset of the compact set \(\mathcal B\), and it contains \(Y=0\).

#### S.T4.2. The general expansion and the exact-linearity criterion

**Theorem S.TF1 (Face-reduced tangent formula).**
Under (S.TF1)–(S.TF2), there exist finite \(K\ge0\) and \(\rho_0>0\) such that
\[
0\le
V(\rho)-(1+\rho a_E)
\le K\rho^2
\qquad(0\le\rho\le\rho_0).
\tag{S.TF10}
\]
Consequently
\[
V(\rho)=1+\rho a_E+O(\rho^2),\qquad
V'(0^+)=a_E.
\tag{S.TF11}
\]

The following conditions are equivalent:

1. There is \(\varepsilon>0\) such that
   \(V(\rho)=1+\rho a_E\) for every \(0\le\rho\le\varepsilon\).
2. There is at least one \(\rho>0\) such that
   \(V(\rho)=1+\rho a_E\).
3. Some minimizer \(Y_*\in\mathcal T_F\) of (S.TF8) satisfies
   \[
   z_F(Y_*)\in\operatorname{ran}B_F(Y_*).
   \tag{S.TF12}
   \]

If \(\dim E=1\), then \(a_E=0\) and \(V(\rho)=1\) for every \(\rho\ge0\); the range condition is automatic.

##### S.T4.2.1. Why the affine slice gives the correct face at every positive scale

First, \(\mathcal K\) is nonempty, convex, and compact. It contains \(C\). Its elements have trace one, since
\(\operatorname{tr}X=\operatorname{tr}T(X)=1\), and a positive matrix of trace one has bounded operator norm. The affine conditions in (S.TF4) are closed, and \(\mathcal L\) is a finite-dimensional, hence closed, subspace.

For \(\rho>0\), let
\[
\mathcal P_\rho=
\{X=C+\rho Y:Y\in\mathcal B,\ X\succeq0\}.
\]
The definition of \(\mathcal L\) gives the exact identity
\[
\mathcal P_\rho=\mathcal K\cap(C+\rho\mathcal B).
\tag{S.TF13}
\]
Thus every physical state used in (S.TF9) lies in \(\mathcal K\) and is supported on \(E\). Since \(C=PCP\), every feasible perturbation at a positive scale satisfies
\[
Y=PYP.
\tag{S.TF14}
\]
No assertion that every element of \(\mathcal K\) is feasible at every fixed radius is needed or made.

For completeness, (S.TF2) also implies
\[
\mathcal K=\bigcup_{\rho>0}\mathcal P_\rho.
\tag{S.TF15}
\]
Indeed there is a ball about zero in \(\mathcal L\) contained in \(\mathcal B\). For any \(X\in\mathcal K\), a sufficiently large \(\rho\) makes \((X-C)/\rho\) belong to that ball.

There is a state \(\bar X\in\mathcal K\) which is positive definite on \(E\). To see this without a general facial-reduction theorem, choose finitely many \(X_1,\ldots,X_m\in\mathcal K\) whose ranges span \(E\), and take their average. Such a finite selection exists because \(E\) is finite dimensional. For positive matrices,
\[
\ker\!\left(\sum_jX_j\right)=\bigcap_j\ker X_j.
\]
In fact, if a vector has zero quadratic form against their sum, its quadratic form against each positive summand is zero; a spectral decomposition then gives \(X_jv=0\) for every \(j\). Taking orthogonal complements shows that the range of their average is exactly \(E\). Hence \(\bar X\) is strictly positive on \(E\).

Choose \(t>0\) sufficiently small that
\[
\bar Y=t(\bar X-C)\in\operatorname{relint}\mathcal B.
\tag{S.TF16}
\]
This is a valid use of the standard relative-interior hypothesis: \(\bar X-C\in\mathcal L=\operatorname{aff}\mathcal B\), and a neighborhood of zero in this very subspace lies in \(\mathcal B\). One may also require \(t\le1/2\). The direction \(\bar Y\) has zero trace-preserving marginal and is supported on \(E\).

The support \(E\) is already attained by physical states at every fixed \(\rho>0\). For example, choose
\[
0\lt s\le\min\{\rho/2,1/(2t)\}.
\]
Then
\[
C+s\bar Y=(1-st)C+st\bar X
\]
is positive definite on \(E\), while \((s/\rho)\bar Y\in\mathcal B\) by convexity and \(0\in\mathcal B\). Hence this state belongs to \(\mathcal P_\rho\). In particular, passing from (S.TF4) to the joint support does not introduce directions which only appear at a positive threshold radius.

Equivalently, the positive cone
\[
\{X\succeq0:X=PXP\}
\]
is the minimal positive-semidefinite face containing \(\mathcal K\), and also the minimal such face containing every \(\mathcal P_\rho\) for \(\rho>0\). It is the face exposed by \(I-P\). The constructed \(\bar X\) is positive definite within its support. Any positive matrix supported on \(E\) is bounded above by a positive scalar multiple of \(\bar X\), which directly verifies this minimal-face assertion.

##### S.T4.2.2. The case of one-dimensional physical support

If \(\dim E=1\), then \(E=\mathbb C\phi\). Every state in \(\mathcal K\) has trace one and is supported on this line, so it equals \(C\). Thus \(V(\rho)=1\) at every scale.

Likewise, a Hermitian perturbation supported on this line is \(Y=\alpha C\). Since \(T(Y)=0\) and \(T(C)=I_d/d\), it must have \(\alpha=0\). Hence \(\mathcal T_F=\{0\}\), \(a_E=0\), and the range condition is \(0\in\{0\}\). The conclusions of Theorem S.TF1 follow in this case with \(K=0\).

##### S.T4.2.3. The lower bound and a quantitative quadratic upper bound

Assume now that \(\dim E\ge2\), so \(F\) is nonzero. The direction in (S.TF16) satisfies
\[
B_F(\bar Y)=t\,Q_F\bar XQ_F\big|_F\succ0.
\]
Choose \(\beta>0\) with
\[
B_F(\bar Y)\succeq\beta I_F.
\tag{S.TF17}
\]
Such a \(\beta\) exists because the compression of \(\bar X\) to the nonzero subspace \(F\) is positive definite. It can, for example, be \(t\) times the least eigenvalue of \(\bar X\) restricted to \(E\).

Every physical perturbation at a positive radius satisfies (S.TF14), and its compression to \(F\) is positive:
\[
Q_F(C+\rho Y)Q_F=\rho B_F(Y)\succeq0.
\]
It therefore belongs to \(\mathcal T_F\). Since
\[
\operatorname{tr}(C(C+\rho Y))=1+\rho a(Y),
\]
this proves the lower bound
\[
V(\rho)\ge1+\rho a_E
\tag{S.TF18}
\]
for every \(\rho\ge0\), not merely for small \(\rho\).

Let \(Y_*\) attain (S.TF8), and put
\[
M=\max\{1,\max_{Y\in\mathcal B}\|Y\|_{\rm op}\}.
\tag{S.TF19}
\]
For \(0\le\lambda\le1\), the perturbation
\[
Y_\lambda=(1-\lambda)Y_*+\lambda\bar Y
\]
belongs to \(\mathcal B\), is supported on \(E\), and obeys
\[
B_F(Y_\lambda)\succeq\lambda\beta I_F,\qquad
|a(Y_\lambda)|\le M,\qquad
\|z_F(Y_\lambda)\|\le M.
\tag{S.TF20}
\]

Relative to \(\mathbb C\phi\oplus F\), its candidate physical state has the block matrix
\[
\begin{pmatrix}
1+\rho a(Y_\lambda)&\rho z_F(Y_\lambda)^\dagger\\
\rho z_F(Y_\lambda)&\rho B_F(Y_\lambda)
\end{pmatrix},
\tag{S.TF21}
\]
with a zero block on \(E^\perp\). If \(\rho>0\) and \(1+\rho a(Y_\lambda)>0\), completing the square in the first scalar coordinate proves that (S.TF21) is positive semidefinite exactly when
\[
B_F(Y_\lambda)\succeq
\frac{\rho}{1+\rho a(Y_\lambda)}
z_F(Y_\lambda)z_F(Y_\lambda)^\dagger.
\tag{S.TF22}
\]

Choose
\[
\rho_0=\min\left\{\frac1{2M},\frac{\beta}{2M^2}\right\},
\qquad
\lambda=\frac{2M^2}{\beta}\rho
\quad(0<\rho\le\rho_0).
\tag{S.TF23}
\]
Then \(\lambda\in(0,1]\), the scalar diagonal in (S.TF21) is at least \(1/2\), and the right-hand side of (S.TF22) is bounded above by \(2\rho M^2I_F\). The left-hand side is bounded below by that same matrix, by (S.TF20). Thus \(Y_\lambda\) is physically feasible.

Writing \(\bar a=a(\bar Y)\), one obtains
\[
\begin{split}
V(\rho)
&\le1+\rho a(Y_\lambda)\\
&=1+\rho a_E+
\frac{2M^2}{\beta}(\bar a-a_E)\rho^2.
\end{split}
\tag{S.TF24}
\]
Here \(\bar a\ge a_E\), because \(\bar Y\in\mathcal T_F\). Thus (S.TF10) holds with the explicit finite constant
\[
K=\frac{2M^2}{\beta}(\bar a-a_E)
\le\frac{4M^3}{\beta}.
\tag{S.TF25}
\]
This proves the expansion and the derivative in (S.TF11).

##### S.T4.2.4. Exact linearity and the range condition

We record the required positive-block fact, including singular lower blocks. Let \(B\succeq0\) act on a finite-dimensional space, and let \(z\) be a vector. If \(z\in\operatorname{ran}B\), define the Moore–Penrose inverse by spectral inversion on the positive eigenspaces and zero on the kernel. Then
\[
zz^\dagger\preceq\kappa B,
\qquad
\kappa=z^\dagger B^+z\ge0.
\tag{S.TF26}
\]
Indeed \(z=B^{1/2}B^{+1/2}z\), and Cauchy–Schwarz applied to
\(\langle B^{+1/2}z,B^{1/2}v\rangle\) gives (S.TF26) after testing against every vector \(v\). This also covers \(B=0,z=0\), when \(\kappa=0\).

Conversely, if
\[
\begin{pmatrix}\alpha&\rho z^\dagger\\
\rho z&\rho B\end{pmatrix}\succeq0,
\qquad \rho>0,
\tag{S.TF27}
\]
then \(z\in\operatorname{ran}B\), even when \(\alpha=0\). For \(v\in\ker B\), the vector \((0,v)\) has zero quadratic form against the positive matrix. It is therefore in its kernel, giving \(z^\dagger v=0\). Hence \(z\perp\ker B=\operatorname{ran}(B)^\perp\).

Suppose condition 3 of Theorem S.TF1 holds, and abbreviate the blocks of its optimizer by \(a=a_E\), \(z\), and \(B\). By (S.TF26), \(zz^\dagger\preceq\kappa B\). For all sufficiently small \(\rho>0\), both
\[
1+\rho a\ge1/2,\qquad \rho\kappa\le1/2
\]
hold. Equation (S.TF22) then proves that the fixed perturbation \(Y_*\) is feasible. For example,
\[
0\le\rho\le\frac1{2(1+|a|+\kappa)}
\]
is sufficient. Together with (S.TF18), this gives condition 1, and condition 1 implies condition 2.

Finally, suppose condition 2 holds at a radius \(\rho>0\). Let \(Y_\rho\) attain (S.TF9). It lies in \(\mathcal T_F\), by (S.TF14) and compression positivity. Equality of the values implies \(a(Y_\rho)=a_E\). Applying (S.TF27) to its physical block gives
\[
z_F(Y_\rho)\in\operatorname{ran}B_F(Y_\rho).
\]
Thus condition 3 holds. This proves all the exact-linearity assertions.

#### S.T4.3. Exact characterization of the unreduced formula

Let \(Q=I-C\) be the projector onto the entire target-orthogonal space, and define the ambient tangent objects
\[
\begin{split}
z_A(Y)&=QY\phi,\qquad B_A(Y)=QYQ\big|_{\phi^\perp},\\
\mathcal T_A&=\{Y\in\mathcal B:B_A(Y)\succeq0\},\\
a_A&=\min_{Y\in\mathcal T_A}a(Y).
\end{split}
\tag{S.TF28}
\]
Again \(\mathcal T_A\) is compact and contains zero. This \(a_A\) is the unreduced tangent quantity previously denoted \(a_*\).

**Corollary S.TF2 (When the ambient expansion is valid).**
One always has \(a_E\ge a_A\). With the constants from Theorem S.TF1,
\[
\rho(a_E-a_A)
\le V(\rho)-(1+\rho a_A)
\le \rho(a_E-a_A)+K\rho^2
\quad(0\le\rho\le\rho_0).
\tag{S.TF29}
\]
The following three conditions are equivalent:

1. \(V(\rho)=1+\rho a_A+O(\rho^2)\) as \(\rho\downarrow0\).
2. \(a_E=a_A\).
3. At least one ambient tangent minimizer \(Y_A\in\mathcal T_A\) satisfies \(Y_A=PY_AP\).

If \(a_E>a_A\), the discrepancy from the ambient linear prediction is of order \(\Theta(\rho)\), with leading coefficient exactly \(a_E-a_A\).

**Proof.** If \(Y=PYP\), then relative to
\(\phi^\perp=F\oplus E^\perp\) its ambient lower block is
\[
B_A(Y)=B_F(Y)\oplus0.
\]
Hence \(\mathcal T_F\subseteq\mathcal T_A\), proving \(a_E\ge a_A\). Subtracting \(1+\rho a_A\) from (S.TF10) gives (S.TF29). If \(a_E=a_A\), the claimed ambient quadratic remainder follows. If \(a_E>a_A\), the lower bound in (S.TF29), divided by \(\rho^2\), diverges as \(\rho\downarrow0\), so such a remainder is impossible. The same two-sided bounds give the stated linear leading term.

If \(a_E=a_A\), any attained reduced minimizer is an ambient minimizer supported on \(E\). Conversely, an ambient minimizer supported on \(E\) has \(B_F\succeq0\), so it belongs to \(\mathcal T_F\). It forces \(a_E\le a_A\), and hence equality. This proves all equivalences.

This criterion is existential: equality of the tangent values requires at least one supported ambient optimizer, not that all ambient optimizers are supported on \(E\).

#### S.T4.4. The ambient exact-linearity criterion survives without an interior hypothesis

**Proposition S.TF3 (Unreduced range criterion).**
For any nonempty compact \(\mathcal B\subseteq\mathcal V\) containing zero, whether or not it is convex or has a relative-interior neighborhood, define \(V\), \(\mathcal T_A\), and \(a_A\) as in (S.TF9) and (S.TF28). The following are equivalent:

1. \(V(\rho)=1+\rho a_A\) on some interval \(0\le\rho\le\varepsilon\), with \(\varepsilon>0\).
2. \(V(\rho)=1+\rho a_A\) at at least one positive radius.
3. Some ambient tangent minimizer \(Y_A\) satisfies
   \[
   z_A(Y_A)\in\operatorname{ran}B_A(Y_A).
   \tag{S.TF30}
   \]

**Proof.** Every physically feasible perturbation has \(B_A\succeq0\), so \(V(\rho)\ge1+\rho a_A\). If condition 3 holds, (S.TF26) and the Schur-complement calculation on \(\mathbb C\phi\oplus\phi^\perp\) make the fixed \(Y_A\) physically feasible for every sufficiently small positive radius. This proves condition 1, which implies condition 2. Conversely, an optimizer attaining the equality in condition 2 is an ambient tangent minimizer, and (S.TF27) gives its range condition. Compactness and \(0\in\mathcal B\) ensure all minima used here exist.

When (S.TF2) also holds, the optimizer in condition 3 is automatically supported on \(E\): the Schur-complement argument produces \(C+\rho Y_A\in\mathcal K\) for some \(\rho>0\), and both this state and \(C\) are supported on \(E\). Thus no extra support assumption is hidden in (S.TF30).

Proposition S.TF3 separates two logically different assertions. The ambient range criterion for exact linearity is valid even for degenerate boxes. The unconditional identification of the first-order coefficient with \(a_A\) is the assertion requiring facial reduction or the equivalent condition in Corollary S.TF2.

#### S.T4.5. Recovery of the nondegenerate box and the second-order example

Suppose \(\mathcal B\) has interior relative to the entire space \(\mathcal V\). Then \(\mathcal L=\mathcal V\), so \(\mathcal K\) is the full set of physical trace-preserving Choi states. In particular,
\[
I_D/D\in\mathcal K,
\]
and therefore \(E=\mathcal H\). In this case \(P=I_D\), \(F=\phi^\perp\), \(\mathcal T_F=\mathcal T_A\), and \(a_E=a_A\). Theorem S.TF1 becomes the usual ambient expansion, with the admissible interior direction
\[
\bar Y=t(I_D/D-C).
\]

For the complete trace-preserving Pauli-coordinate interface, the measured coordinates form linear coordinates on \(\mathcal V\). A box whose coordinate widths are strictly positive and which contains zero in its relative interior therefore has interior in \(\mathcal V\). Thus the previously constructed centered positive-weight single-qubit example retains its ambient quadratic expansion, its exact-linearity obstruction, and its explicit rank-one finite-radius certificate.

More generally, it is enough that the affine slice \(\mathcal K\) contain any full-rank physical state. Then \(E=\mathcal H\), even if the box itself is degenerate in \(\mathcal V\). Full dimension of the coordinate box is sufficient, not necessary.

For a genuinely proper face, Corollary S.TF2 provides the complete alternative. If the reduced and ambient tangent optima differ, their difference contributes a linear error. If they agree, the ambient quadratic error estimate is restored. Exact linearity is then governed by the range criterion. In the absence of a range-compatible optimal perturbation, Theorem S.TF1 proves a strictly positive remainder bounded above by a quadratic term; it does not by itself assert a universal positive quadratic lower bound.

### S.T5. An exact full-support counterexample for a centered degenerate box

**Proposition S.TD1.**
There is a full-support single-qubit unitary target and a **centered** Pauli-coordinate box whose origin lies in its nine-dimensional relative interior, for which

\[
a_*=-\frac56,
\qquad
V(\rho)=1-\frac\rho6\quad(0\le\rho\le4).
\tag{S.TD1}
\]

Here \(a_*\) is exactly the ambient PSD tangent optimization used in the original S.T statement. Consequently,

\[
V(\rho)-(1+\rho a_*)=\frac23\rho,
\qquad 0\le\rho\le4.
\tag{S.TD2}
\]

In particular, the difference is not \(O(\rho^2)\) as \(\rho\downarrow0\). This is a counterexample to the asserted expansion, not just to one proposed proof step.

The minimal physical support face is exactly

\[
E=e_0^\perp=\operatorname{span}\{e_1,e_2,e_3\}.
\tag{S.TD3}
\]

When the tangent optimization is restricted to this face, its exact value is

\[
a_E=-\frac16.
\tag{S.TD4}
\]

Thus the face-restricted linear prediction agrees with the true physical value throughout the interval in (S.TD1).

The three diagonal cross coordinates have zero width. Every other measured coordinate has a strictly positive centered width. The example therefore distinguishes relative interior in the actual affine hull from interior in the full twelve-dimensional trace-preserving tangent space. It does not refute the expansion under an additional full-dimensional positive-width hypothesis, nor the positive-width quadratic-gain example in S.T2.

#### S.T5.2. Physical conventions and target

Use output-first row vectorization and the Hermitian qubit Paulis

\[
\sigma_1=X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
\sigma_2=Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
\sigma_3=Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]

Define the orthonormal magic basis

\[
e_0=\frac{\operatorname{vec}I_2}{\sqrt2},\qquad
e_j=\frac{\operatorname{vec}(-i\sigma_j)}{\sqrt2}\quad(j=1,2,3).
\]

All following four-by-four matrices are written in this basis. Put

\[
q=\frac{e_1+e_2+e_3}{\sqrt3},\qquad
U=-\frac{i(X+Y+Z)}{\sqrt3},\qquad C=|q\rangle\langle q|,
\]

\[
D_0=\frac13\sum_{j=1}^3|e_j\rangle\langle e_j|,
\qquad P_E=I-|e_0\rangle\langle e_0|.
\tag{S.TD5}
\]

The Pauli anticommutation relations give \((X+Y+Z)^2=3I_2\), so \(U\) is unitary and \(q=\operatorname{vec}U/\sqrt2\). Each \(e_j\) is also the normalized vectorization of a unitary. Hence \(C\) and \(D_0\) are positive trace-one Choi matrices and have both marginals \(I_2/2\). In particular \(D_0=P_E/3\) is strictly positive on \(E\).

Use the measured cross observables

\[
O_{ij}=\sigma_i\otimes\sigma_j^{\mathsf T},\qquad 1\le i,j\le3,
\]

and output-local observables \(L_i=\sigma_i\otimes I_2\). Define \(R_{ij}(A)=\operatorname{tr}(AO_{ij})\). The target transfer matrix is

\[
R(C)=
\begin{pmatrix}
-1/3&2/3&2/3\\
2/3&-1/3&2/3\\
2/3&2/3&-1/3
\end{pmatrix}.
\tag{S.TD6}
\]

Thus all nine cross coefficients are nonzero, and their minimum magnitude is \(1/3\). Output-local target coefficients are zero. The transpose convention is part of the definition; changing to untransposed input Paulis requires the usual fixed sign change in the corresponding coordinates.

#### S.T5.3. The centered box and its genuine relative interior

Let

\[
\mathcal T=\{Y=Y^*: \operatorname{Tr}_{\rm out}Y=0\}
\]

be the real trace-preserving tangent space. Its elements have trace zero. Define \(\mathcal B\subset\mathcal T\) by

\[
R_{11}(Y)=R_{22}(Y)=R_{33}(Y)=0,
\tag{S.TD7}
\]

\[
|R_{12}(Y)|,\ |R_{23}(Y)|,\ |R_{31}(Y)|\le\frac32,
\tag{S.TD8}
\]

\[
|R_{21}(Y)|,\ |R_{32}(Y)|,\ |R_{13}(Y)|\le\frac16,
\qquad |\operatorname{tr}(YL_i)|\le1\quad(i=1,2,3).
\tag{S.TD9}
\]

The ordered pairs \((1,2),(2,3),(3,1)\) are the wide coordinates; their reverses are the narrow coordinates. Every interval is centered, including the singleton diagonal intervals \(\{0\}\).

The twelve measured observables, consisting of nine cross and three output-local Paulis, are a real orthogonal basis of \(\mathcal T\), with Hilbert–Schmidt Gram matrix \(4I_{12}\). Therefore

\[
F:=\{Y\in\mathcal T:R_{11}(Y)=R_{22}(Y)=R_{33}(Y)=0\}
\]

has real dimension nine. The remaining nine intervals all have positive widths. More quantitatively, if \(Y\in F\) and \(\|Y\|_{\rm HS}<1/12\), then each measured expectation has absolute value at most \(2\|Y\|_{\rm HS}<1/6\). Thus the open Hilbert–Schmidt ball of radius \(1/12\) in \(F\) is contained in \(\mathcal B\).

It follows that

\[
\operatorname{aff}\mathcal B=\operatorname{span}\mathcal B=F,
\qquad 0\in\operatorname{relint}\mathcal B.
\tag{S.TD10}
\]

The box is compact because it is a bounded closed product in these independent coordinates. All twelve output-nonidentity Pauli coordinates are constrained; the three diagonal measurements happen to be exact.

For \(\rho\ge0\), the physical value is precisely

\[
V(\rho)=\min\{\operatorname{tr}(CX):X=C+\rho Y,\ Y\in\mathcal B,\ X\succeq0\}.
\tag{S.TD11}
\]

Every feasible \(X\) automatically has reference marginal \(I_2/2\) and trace one. The feasible set is nonempty because \(Y=0\) is allowed.

#### S.T5.4. Exact ambient tangent optimum

Define

\[
W=\frac13\sum_{j=1}^3
 (|e_0\rangle\langle e_j|+|e_j\rangle\langle e_0|),
\qquad
Y_* =\frac54(D_0-C)+W.
\tag{S.TD12}
\]

Explicitly,

\[
Y_*=\begin{pmatrix}
0&1/3&1/3&1/3\\
1/3&0&-5/12&-5/12\\
1/3&-5/12&0&-5/12\\
1/3&-5/12&-5/12&0
\end{pmatrix}.
\tag{S.TD13}
\]

Both partial traces of \(W\) vanish. For example, with the normalized vectorization convention, the reference partial trace of \(|e_0\rangle\langle e_j|\) is \((i\sigma_j)^{\mathsf T}/2\), and its adjoint contributes \((-i\sigma_j)^{\mathsf T}/2\). The output partial traces cancel in the same way. Since \(D_0-C\) has both partial traces zero, so does \(Y_*\); its local expectations are all zero.

Direct contraction with the actual Pauli observables gives

\[
R(Y_*)=
\begin{pmatrix}
0&-3/2&-1/6\\
-1/6&0&-3/2\\
-3/2&-1/6&0
\end{pmatrix}.
\tag{S.TD14}
\]

Thus \(Y_*\in\mathcal B\), and all six off-diagonal coordinates are at their minimizing endpoints.

Let \(Q=I-C\). Since \(W=(|e_0\rangle\langle q|+|q\rangle\langle e_0|)/\sqrt3\), one has

\[
QY_*Q=\frac5{12}(P_E-C)\succeq0,
\qquad
QY_*q=\frac{e_0}{\sqrt3},
\qquad
\operatorname{tr}(CY_*)=-\frac56.
\tag{S.TD15}
\]

Here \(P_E-C\) is an orthogonal rank-two projector, so positivity in (S.TD15) is exact. The component \(e_0/\sqrt3\) lies outside the range of \(QY_*Q\), whose kernel on \(q^\perp\) contains \(e_0\).

To show optimality, the target Pauli expansion is

\[
C=\frac14 I_4-\frac1{12}\sum_iO_{ii}
  +\frac16\sum_{i\ne j}O_{ij}.
\tag{S.TD16}
\]

For every \(Y\in\mathcal B\), the trace and diagonal terms vanish. Therefore

\[
\operatorname{tr}(CY)=\frac16\sum_{i\ne j}R_{ij}(Y)
\ge\frac16\left(3\cdot\left(-\frac32\right)
                   +3\cdot\left(-\frac16\right)\right)
=-\frac56.
\tag{S.TD17}
\]

The lower bound applies even without a tangent positivity constraint, while \(Y_*\) attains it and obeys \(QY_*Q\succeq0\). Consequently both the ambient tangent optimum and the positivity-free optimum over the box equal exactly \(-5/6\):

\[
\min_{Y\in\mathcal B,\ QYQ\succeq0}\operatorname{tr}(CY)
=\min_{Y\in\mathcal B}\operatorname{tr}(CY)=-\frac56.
\tag{S.TD18}
\]

#### S.T5.5. Every actual physical state is forced onto a smaller face

The following operator identity holds in the specified magic basis:

\[
O_{11}+O_{22}+O_{33}=4|e_0\rangle\langle e_0|-I_4.
\tag{S.TD19}
\]

For every feasible physical \(X\), equation (S.TD7) and the target values (S.TD6) give \(R_{ii}(X)=-1/3\). Taking the expectation of (S.TD19) yields

\[
-1=4\langle e_0,Xe_0\rangle-\operatorname{tr}X
  =4\langle e_0,Xe_0\rangle-1.
\]

Thus \(\langle e_0,Xe_0\rangle=0\). For a PSD matrix, a zero diagonal entry forces the corresponding row and column to vanish: positivity of each two-by-two principal minor gives \(|X_{0j}|^2\le X_{00}X_{jj}=0\). Hence

\[
Xe_0=0,\qquad X=P_EX P_E.
\tag{S.TD20}
\]

For every cyclic triple \((i,j,k)=(1,2,3),(2,3,1),(3,1,2)\), direct Pauli multiplication gives

\[
\begin{aligned}
O_{ij}&=|e_i\rangle\langle e_j|+|e_j\rangle\langle e_i|
       -|e_0\rangle\langle e_k|-|e_k\rangle\langle e_0|,\\
O_{ji}&=|e_i\rangle\langle e_j|+|e_j\rangle\langle e_i|
       +|e_0\rangle\langle e_k|+|e_k\rangle\langle e_0|.
\end{aligned}
\tag{S.TD21}
\]

Their difference is supported only between \(e_0\) and \(e_k\). Equation (S.TD20) therefore implies

\[
R_{ij}(X)=R_{ji}(X)\qquad(i\ne j).
\tag{S.TD22}
\]

No unitality assumption on a general feasible \(X\) was used. The conclusion follows from positivity, normalization and the three exact diagonal cross measurements.

#### S.T5.6. Exact physical value on the stated interval

Each reversed pair contains a narrow coordinate. From (S.TD9), (S.TD22) and the ideal center in (S.TD6),

\[
R_{12}(X),\ R_{23}(X),\ R_{31}(X)
\ge\frac23-\frac\rho6.
\tag{S.TD23}
\]

Combining the target expansion (S.TD16) with the diagonal constraints and pair symmetry gives

\[
\operatorname{tr}(CX)
=\frac{1+R_{12}(X)+R_{23}(X)+R_{31}(X)}3
\ge1-\frac\rho6.
\tag{S.TD24}
\]

To attain this lower bound, set

\[
Y_E=\frac14(D_0-C),\qquad
X_\rho=C+\rho Y_E
       =\left(1-\frac\rho4\right)C+\frac\rho4D_0.
\tag{S.TD25}
\]

For \(0\le\rho\le4\), \(X_\rho\) is a convex mixture of two physical Choi states, hence physical. All local expectations of \(Y_E\) vanish, its diagonal cross expectations are zero, and all six off-diagonal cross expectations equal \(-1/6\). Thus \(Y_E\in\mathcal B\), including both the wide and narrow bounds. Finally,

\[
\operatorname{tr}(CX_\rho)
=1-\frac\rho4+\frac\rho4\operatorname{tr}(CD_0)
=1-\frac\rho4+\frac\rho{12}
=1-\frac\rho6.
\]

This proves (S.TD1) for the entire interval \([0,4]\), with an explicit optimizer at every radius, including both endpoints. Equations (S.TD18) and (S.TD24)–(S.TD25) prove the exact linear discrepancy (S.TD2). Its ratio to \(\rho^2\) is \(2/(3\rho)\), which diverges as \(\rho\downarrow0\).

#### S.T5.7. Exact minimal physical face and its tangent optimum

Define the support space using the affine hull of the data, before imposing the bounded intervals:

\[
E_{\min}:=\operatorname{span}\left\{\operatorname{ran}X:
 X\succeq0,\ \operatorname{Tr}_{\rm out}X=I_2/2,
 X-C\in\operatorname{span}\mathcal B\right\}.
\tag{S.TD26}
\]

Because \(\operatorname{span}\mathcal B=F\), every state in (S.TD26) has the same three diagonal cross values as \(C\). Equations (S.TD19)–(S.TD20) imply \(\operatorname{ran}X\subseteq e_0^\perp\), so \(E_{\min}\subseteq E\).

Conversely, \(D_0\) is physical, its diagonal cross values are all \(-1/3\), and \(D_0-C\in F\). Its range is all of \(E\). It occurs in the set defining (S.TD26), and therefore

\[
E_{\min}=E=e_0^\perp.
\tag{S.TD27}
\]

In particular, this support computation uses \(D_0-C\in\operatorname{span}\mathcal B\), not the false assertion that \(D_0-C\) lies in the bounded narrow box.

Let \(Q_E=P_E-C\), and define the face-restricted tangent minimum by

\[
a_E=\min\{\operatorname{tr}(CY):Y\in\mathcal B,
          Y=P_EYP_E,\ Q_EYQ_E\succeq0\}.
\tag{S.TD28}
\]

For every face-supported \(Y\), the paired-coordinate symmetry (S.TD22) still holds, even if \(Y\) itself is not positive. The narrow bounds imply that each of the three common paired coordinates is at least \(-1/6\). Using trace zero and (S.TD16),

\[
\operatorname{tr}(CY)
=\frac{R_{12}(Y)+R_{23}(Y)+R_{31}(Y)}3
\ge-\frac16.
\tag{S.TD29}
\]

The candidate \(Y_E\) from (S.TD25) attains this value. It is supported on \(E\), and

\[
Q_EY_EQ_E=\frac1{12}Q_E\succeq0,
\qquad Q_EY_Eq=0,
\qquad\operatorname{tr}(CY_E)=-\frac16.
\tag{S.TD30}
\]

This proves (S.TD4). Its off-diagonal tangent block is zero, so the range condition is satisfied. The correct face prediction \(1+\rho a_E\) is exactly the physical value in (S.TD1).

## S.C. Uniform positivity gains near multi-qubit Clifford gates

This section reproduces the complete preceding near-Clifford argument used in Section S.Q. Its local positivity theorem is an inherited result.

### S.C1. Problem, contribution, and conventions

Savadatti and Zhang [1, Sections III--V] formulate Pauli-limited process certification as a robust semidefinite problem. Their Theorems 3 and 4 provide the exact subgradient-completion criterion and its minimax obstruction. Their Conjecture 14 asks whether every full-support two-qubit target has a strictly positive improvement from positivity. We use that formulation and attribute those existing criteria to [1].

The result reproduced here is a uniform, explicitly quantified local theorem around the Clifford group, valid for every $n\geq2$. Its proof controls every full sign array with positive diagonal at the identity, including arrays that need not arise from a unitary. This stronger algebraic statement removes the need to enumerate perturbation directions or determine their first nonzero Taylor coefficients. The subsequent passage from a completion obstruction to a physical certificate uses the existing minimax mechanism; a direct proof is included to make the normalization and quantitative bound explicit.

Let

$$
d=2^n,\qquad D=d^2,\qquad q=D-1.
\tag{S.C1.1}
$$

Choose the Hermitian Pauli representatives

$$
P_0=I_d,\quad P_1,\ldots,P_q\in\{I,X,Y,Z\}^{\otimes n}\setminus\{I_d\}.
\tag{S.C1.2}
$$

They satisfy $P_a^2=I_d$, $\operatorname{tr}P_a=0$ for $a>0$, and

$$
\operatorname{tr}(P_aP_b)=d\,\delta_{ab}.
\tag{S.C1.3}
$$

We use the explicit vectorization convention

$$
|A\rangle\!\rangle=\sum_{i,j=1}^{d}A_{ij}|i\rangle\otimes|j\rangle,
\qquad
(B\otimes C^{\mathsf T})|A\rangle\!\rangle=|BAC\rangle\!\rangle.
\tag{S.C1.4}
$$

For a unitary $U$, put

$$
u_U=\frac{|U\rangle\!\rangle}{\sqrt d},\qquad
C_U=u_Uu_U^{\dagger},\qquad
R_{ab}(U)=\frac1d\operatorname{tr}(P_aUP_bU^{\dagger}).
\tag{S.C1.5}
$$

Thus $R_{ab}(U)=\operatorname{tr}((P_a\otimes P_b^{\mathsf T})C_U)$ is an expectation value, rather than an expectation value divided by $D$. All these numbers are real. The phrase **full support** means

$$
R_{ab}(U)\ne0\quad\text{for every }1\leq a,b\leq q.
\tag{S.C1.6}
$$

It does not require nonzero local marginals: those vanish for a unitary Choi state. Define

$$
F(U)=\sum_{a,b=1}^{q}|R_{ab}(U)|,
\qquad
\eta(U)=\min_{1\leq a,b\leq q}|R_{ab}(U)|>0.
\tag{S.C1.7}
$$

The symbol $\eta$ always denotes this support minimum. We reserve $t$ for a spectral threshold and $\rho$ for distance to a Clifford gate.

#### S.C1.1. Certification objective

Let $s\geq0$ be a common uncertainty radius. The candidate normalized Choi matrices are

$$
\begin{split}
\mathcal X_U(s)=\{X:\;&X\succeq0,
\quad\operatorname{Tr}_{\mathrm{out}}X=I_d/d,\\
&\big|\operatorname{tr}((P_a\otimes P_b^{\mathsf T})(X-C_U))\big|\leq s
\quad(1\leq a\leq q,\ 0\leq b\leq q)\}.
\end{split}
\tag{S.C1.8}
$$

This is the complete output-nonidentity interface, with $Dq$ measured coordinates. In particular, the $q$ output-local coordinates $P_a\otimes I_d$ are included. Omitting them changes the problem.

Set

$$
L_U(s)=\min_{X\in\mathcal X_U(s)}\operatorname{tr}(C_UX),\qquad
s_{\mathrm{SDP}}(U)=-L_U'(0^+).
\tag{S.C1.9}
$$

The derivative exists: mixing feasible matrices proves that $L_U$ is convex in $s$, and the linear bounds below keep its right derivative at zero finite. The data at $s=0$, together with trace preservation, determine $C_U$, so $L_U(0)=1$.

Removing positivity gives the exact affine slope

$$
s_{\mathrm{wit}}(U)=\frac{F(U)}{D},\qquad
g(U)=s_{\mathrm{wit}}(U)-s_{\mathrm{SDP}}(U)\geq0.
\tag{S.C1.10}
$$

Indeed the $Dq$ measured Pauli coordinates form independent affine coordinates after trace preservation is imposed. The coefficient of $P_a\otimes P_b^{\mathsf T}$ in $C_U$ is $R_{ab}(U)/D$; all output-local coefficients of $C_U$ vanish. Minimizing the resulting linear functional over the measurement box gives $1-sF(U)/D$. Equation (S.C1.10) agrees with the baseline in [1, Theorem 2].

### S.C2. Main results

Let $\mathcal C_n$ denote the $n$-qubit Clifford group, with global phases identified, and define

$$
\rho(U)=\min_{C\in\mathcal C_n,\,\theta\in\mathbb R}
\|e^{i\theta}U-C\|_{\mathrm{op}}.
\tag{S.C2.1}
$$

The minimum is attained because the group modulo phase is finite. Global phase does not change $C_U$, $R(U)$, or the certification problem.

**Theorem S.C2.1 (Uniform local positivity gain).**
Let $n\geq2$, and let $U$ have full support. If

$$
\rho(U)<\frac{1}{2dD(D-1)},
\tag{S.C2.2}
$$

then

$$
g(U)>\frac{\eta(U)}{D}
\left(\frac1D-2d(D-1)\rho(U)\right)>0.
\tag{S.C2.3}
$$

More generally, at every uncertainty radius $s\geq0$,

$$
L_U(s)\geq
1-\frac{s}{D}\left[
F(U)-\eta(U)\left(\frac1D-2d(D-1)\rho(U)\right)
\right].
\tag{S.C2.4}
$$

At the closed half-radius,

$$
\rho(U)\leq\frac{1}{4dD(D-1)},
\quad\text{one has}\quad
g(U)>\frac{\eta(U)}{2D^2}.
\tag{S.C2.5}
$$

**Theorem S.C2.2 (Improved two-qubit constants).**
For $n=2$, hence $d=4$ and $D=16$, full support and

$$
\rho(U)<\frac1{1320}
\tag{S.C2.6}
$$

imply

$$
g(U)>\frac{\eta(U)}{16}
\left(\frac1{11}-120\rho(U)\right)>0.
\tag{S.C2.7}
$$

The corresponding finite-uncertainty inequality is

$$
L_U(s)\geq1-\frac{s}{16}
\left[F(U)-\eta(U)\left(\frac1{11}-120\rho(U)\right)\right].
\tag{S.C2.8}
$$

In particular,

$$
\rho(U)\leq\frac1{2640}
\quad\Longrightarrow\quad
g(U)>\frac{\eta(U)}{352}.
\tag{S.C2.9}
$$

These are sufficient radii; optimality is not claimed. The support factor $\eta(U)$ is essential. The spectral obstruction proved below has a uniform positive margin, whereas the physical gain may approach zero as a full-support target approaches a support-deficient Clifford gate.

Theorems S.C2.1 and S.C2.2 are local statements. They do not assert $g(U)>0$ for every full-support $U\in SU(4)$. Thus the original global Conjecture 14 of [1] is not resolved here.

### S.C3. Pauli sign operators at the identity

We first prove an algebraic result that is stronger than needed for unitary sign patterns. Let

$$
\sigma\in\{-1,1\}^{q\times q},\qquad \sigma_{aa}=1,
\tag{S.C3.1}
$$

with no other constraint. Set

$$
G_{\sigma}=\sum_{a,b=1}^{q}\sigma_{ab}P_a\otimes P_b^{\mathsf T}.
\tag{S.C3.2}
$$

Let

$$
e_0=\frac{|I_d\rangle\!\rangle}{\sqrt d},\qquad
e_a=\frac{|P_a\rangle\!\rangle}{\sqrt d},\qquad
E=(e_1,\ldots,e_q).
\tag{S.C3.3}
$$

The $D$ vectors $e_0,e_1,\ldots,e_q$ are orthonormal. Write

$$
M=E^{\dagger}G_{\sigma}E,\qquad
h=E^{\dagger}G_{\sigma}e_0=u+iw,
\qquad u,w\in\mathbb R^q.
\tag{S.C3.4}
$$

For $v\in[-1,1]^q$, define

$$
m(v)=\sum_{c=1}^{q}v_cP_c,\qquad
K_c(a,b)=\frac1d\operatorname{tr}(P_aP_cP_b),
\qquad
M_v=M+\sum_{c=1}^{q}v_cK_c.
\tag{S.C3.5}
$$

Thus $M_v$ is the compression of $G_{\sigma}+m(v)\otimes I_d$ to $e_0^\perp$.

#### S.C3.1. Exact block identities

**Lemma S.C3.1.**
The objects above satisfy the following identities and restrictions:

$$
\begin{gathered}
\langle e_0,G_{\sigma}e_0\rangle=q,\qquad
M_{aa}=-1,\qquad \operatorname{tr}M_v=-q,\\
M_{ab}\in2\mathbb Z+2i\mathbb Z\quad(a\ne b).
\end{gathered}
\tag{S.C3.6}
$$

and, with

$$
c_0=\frac D2-2,\qquad a_0=\frac D2,
\tag{S.C3.7}
$$

each $u_c$ is a sum of $c_0$ signs and each $w_c$ is a sum of $a_0$ signs. In particular,

$$
u_c,w_c\in2\mathbb Z,\qquad |u_c|\leq c_0,
\qquad |w_c|\leq a_0.
\tag{S.C3.8}
$$

For each pair $a\ne b$, exactly one $K_c(a,b)$ is nonzero. Its value is $\pm1$ when $P_a,P_b$ commute and $\pm i$ when they anticommute. Every diagonal entry of every $K_c$ is zero. Finally,

$$
\operatorname{tr}(MK_c)=-2u_c
\tag{S.C3.9}
$$

and

$$
\operatorname{tr}(M_v^2)
=q^3-2\|u\|_2^2-2\|w\|_2^2
+(D-2)\|v\|_2^2-4u\cdot v.
\tag{S.C3.10}
$$

**Proof.**
Equation (S.C1.4) gives

$$
M_{ab}=\frac1d\sum_{c,e=1}^{q}
\sigma_{ce}\operatorname{tr}(P_aP_cP_bP_e),\qquad
h_a=\frac1d\sum_{c,e=1}^{q}
\sigma_{ce}\operatorname{tr}(P_aP_cP_e).
\tag{S.C3.11}
$$

Only $c=e$ contributes to the $e_0,e_0$ entry, which is $q$. For $M_{aa}$, again only $c=e$ contributes, giving the sum of the signs in $P_aP_cP_a=\pm P_c$ over all nonidentity $P_c$. A nonidentity Pauli commutes with exactly $D/2$ of the $D$ Pauli labels and anticommutes with the other $D/2$. Excluding the identity removes one positive term, so the sum is $-1$.

For completeness, these counts follow from the nontrivial commutation character on the Pauli labels modulo phase. Multiplication by any label that anticommutes with $P_a$ bijects the commuting and anticommuting classes. Such a label exists because $P_a$ is nonidentity.

Fix $a\ne b$. Terms with $c=e$ in the first formula of (S.C3.11) vanish. Pair each remaining term $(c,e)$ with $(e,c)$. Commuting Pauli factors past one another changes a product only by a sign. The two normalized traces are therefore either both zero or Gaussian units that differ by a sign. Since both corresponding coefficients $\sigma_{ce},\sigma_{ec}$ are signs, their sum is in $2\mathbb Z+2i\mathbb Z$. This proves the even Gaussian-integer assertion without any symmetry assumption on $\sigma$.

For a fixed $a$, a term of $h_a$ is nonzero exactly when $P_cP_e$ is a phase multiple of $P_a$. The choices $c=0,a$ would require an excluded identity factor. Among the remaining choices, $D/2-2=c_0$ commute with $P_a$ and contribute real signs; $D/2=a_0$ anticommute and contribute imaginary signs. Their sums are $u_a$ and $w_a$. Both counts are even when $n\geq2$, proving (S.C3.8).

The same multiplication rule shows that, for $a\ne b$, the only nonzero $K_c(a,b)$ has the label of $P_aP_b$, modulo phase. The resulting value is real for a commuting pair and imaginary for an anticommuting pair. On the diagonal, $K_c(a,a)=\operatorname{tr}P_c/d=0$.

The local operator $m(v)\otimes I_d$, in the basis $(e_0,E)$, has the block form

$$
\begin{pmatrix}0&v^{\mathsf T}\\v&\sum_cv_cK_c\end{pmatrix}.
\tag{S.C3.12}
$$

Every term of $G_{\sigma}$ is traceless on its second register. Consequently $\operatorname{tr}(G_{\sigma}(P_c\otimes I_d))=0$. Taking this Hilbert--Schmidt inner product in the block basis proves (S.C3.9).

Pauli orthogonality yields

$$
\operatorname{tr}\big((G_{\sigma}+m(v)\otimes I_d)^2\big)
=Dq^2+D\|v\|_2^2.
\tag{S.C3.13}
$$

The same trace in block form is $q^2+2\|h+v\|_2^2+\operatorname{tr}(M_v^2)$. Subtracting and using $D-1=q$ gives (S.C3.10). The diagonal identities already proved give $\operatorname{tr}M_v=-q$. $\square$

#### S.C3.2. A trace-square bound

**Lemma S.C3.2.**
If a Hermitian $q\times q$ matrix $A$ has trace $-q$ and $\lambda_{\max}(A)\leq t$, where $t\geq0$, then

$$
\operatorname{tr}(A^2)
\leq q^2+q(q-1)(2t+t^2).
\tag{S.C3.14}
$$

**Proof.**
Write its eigenvalues as $\lambda_j=t-x_j$, where $x_j\geq0$. Their trace implies $\sum_jx_j=q(1+t)$. Since $\sum_jx_j^2\leq(\sum_jx_j)^2$, expansion gives (S.C3.14). Equivalently, the largest possible square sum occurs at the spectrum

$$
-q-(q-1)t,\quad t,\ldots,t.
\tag{S.C3.15}
$$

No lower eigenvalue bound is assumed. $\square$

#### S.C3.3. The uniform spectral obstruction

**Theorem S.C3.3 (Identity sign-array obstruction).**
For $n\geq2$, every sign array satisfying (S.C3.1) and every $v\in[-1,1]^q$ satisfy

$$
\lambda_{\max}(M_v)>\frac1D.
\tag{S.C3.16}
$$

For $n=2$, the stronger estimate is

$$
\lambda_{\max}(M_v)>\frac1{11}.
\tag{S.C3.17}
$$

**Proof.**
First set $t=1/D$, and suppose for contradiction that $tI_q-M_v\succeq0$. Completing the square in (S.C3.10) gives

$$
\begin{split}
\operatorname{tr}(M_v^2)
={}&q^3-\frac{2D}{D-2}\|u\|_2^2-2\|w\|_2^2\\
&+(D-2)\left\|v-\frac{2u}{D-2}\right\|_2^2.
\end{split}
\tag{S.C3.18}
$$

At the maximum magnitudes allowed in (S.C3.8), the first line of (S.C3.18), minus $q^2$, equals

$$
q^3-q^2-\frac{2D}{D-2}q c_0^2-2q a_0^2
=-\frac{4q}{D-2}.
\tag{S.C3.19}
$$

If at least one $u_c$ is not extremal, its even parity gives $|u_c|\leq c_0-2$. Dropping the nonnegative square in (S.C3.18) therefore yields

$$
\operatorname{tr}(M_v^2)-q^2
\geq A_D:=\frac{4(D^2-7D+1)}{D-2}.
\tag{S.C3.20}
$$

If instead a $w_c$ is not extremal, the corresponding lower bound is

$$
\frac{4(D^2-5D+5)}{D-2}\geq A_D.
\tag{S.C3.21}
$$

However, Lemma S.C3.2 bounds the same difference above by $q(q-1)(2/D+1/D^2)$. The gap is exactly

$$
\begin{split}
A_D-q(q-1)\left(\frac2D+\frac1{D^2}\right)
=\frac{(2D-1)(D^3-9D^2-8D-4)}{D^2(D-2)}>0.
\end{split}
\tag{S.C3.22}
$$

Here $D\geq16$, and the numerator's cubic factor can be written as

$$
D^3-9D^2-8D-4=(D-16)(D^2+7D+104)+1660.
\tag{S.C3.23}
$$

Thus a possible exception must satisfy

$$
|u_c|=c_0,\qquad |w_c|=a_0
\quad\text{for every }c.
\tag{S.C3.24}
$$

In particular, every $u_c$ is nonzero because $c_0\geq6$.

We now exclude this extremal case. All diagonal entries of $tI_q-M_v$ are $1+t$. Its $2\times2$ principal minors give

$$
|(M_v)_{ab}|\leq1+t\qquad(a\ne b).
\tag{S.C3.25}
$$

At each off-diagonal position, exactly one completion parameter contributes, in a real or imaginary unit direction. The component perpendicular to that direction is an even integer by Lemma S.C3.1. Because $t<1$, (S.C3.25) forces this unaffected component to vanish.

Write the affected component of $M_{ab}$, in the orientation of its $K_c(a,b)$, as an even integer $k_{ab}$. Thus

$$
(M_v)_{ab}=K_c(a,b)(k_{ab}+v_c).
\tag{S.C3.26}
$$

The bounds $|v_c|\leq1$ and (S.C3.25) imply $k_{ab}\in\{0,2,-2\}$. For a fixed $c$, equation (S.C3.9) ensures that at least one of its affected components is nonzero. A component $k_{ab}=2$ forces $v_c\leq-1+t$, while a component $k_{ab}=-2$ forces $v_c\geq1-t$. Both signs cannot occur for the same $c$, since $t<1$. We conclude that

$$
|v_c|\geq1-t\qquad\text{for every }c.
\tag{S.C3.27}
$$

For an anticommuting pair $P_a,P_b$, the factor $K_c(a,b)$ is imaginary. Equations (S.C3.26)--(S.C3.27) show that the corresponding entry of $M_v$ is pure imaginary with magnitude at least $1-t$. Indeed $k_{ab}=0$ gives $|v_c|\geq1-t$, while $k_{ab}=\pm2$ gives $|k_{ab}+v_c|\geq1$.

Take the three pairwise anticommuting Paulis

$$
X\otimes I_{2^{n-1}},\quad
Y\otimes I_{2^{n-1}},\quad
Z\otimes I_{2^{n-1}}.
\tag{S.C3.28}
$$

The associated $3\times3$ principal submatrix of $tI_q-M_v$ has diagonal $1+t$, and its off-diagonal entries are pure imaginary of magnitude at least $1-t$. The real part of their cyclic product is zero. Its determinant is therefore at most

$$
(1+t)^3-3(1+t)(1-t)^2
=(1+t)\big[(1+t)^2-3(1-t)^2\big]<0,
\tag{S.C3.29}
$$

since $t=1/D\leq1/16$. This contradicts positive semidefiniteness and proves (S.C3.16).

For two qubits, repeat the same proof with $D=16$, $q=15$, and $t=1/11$. The smaller nonextremal trace-square excess is $A_{16}=290/7$. Lemma S.C3.2 allows only

$$
15\cdot14\left(\frac2{11}+\frac1{121}\right)
=\frac{4830}{121},
\qquad
\frac{290}{7}-\frac{4830}{121}=\frac{1280}{847}>0.
\tag{S.C3.30}
$$

The extremal argument is unchanged. Its determinant bound becomes

$$
\frac{12}{11}\left[\left(\frac{12}{11}\right)^2
-3\left(\frac{10}{11}\right)^2\right]
=-\frac{1872}{1331}<0.
\tag{S.C3.31}
$$

This proves (S.C3.17). $\square$

The proof is finite-dimensional but not a finite enumeration: all $q^2-q$ off-diagonal signs and all continuous completion parameters are covered simultaneously.

### S.C4. Stability under unitary perturbations

For a full-support unitary $U$, let $\sigma_{ab}=\operatorname{sign}R_{ab}(U)$, and keep that sign array fixed in this section. Define the orthogonal error frame

$$
e_a(U)=\frac{|P_aU\rangle\!\rangle}{\sqrt d},\qquad
E_U=(e_1(U),\ldots,e_q(U)),
\tag{S.C4.1}
$$

whose columns form an orthonormal basis of $u_U^\perp$. The completion matrix is independent of $U$:

$$
\begin{split}
\langle e_a(U),(P_c\otimes I_d)e_b(U)\rangle
&=\frac1d\operatorname{tr}(U^{\dagger}P_aP_cP_bU)\\
&=K_c(a,b).
\end{split}
\tag{S.C4.2}
$$

Put

$$
\mathcal M_U(v)=E_U^{\dagger}G_{\sigma}E_U+\sum_cv_cK_c,
\qquad
\mathcal T(U)=\min_{v\in[-1,1]^q}\lambda_{\max}(\mathcal M_U(v)).
\tag{S.C4.3}
$$

The minimum exists by compactness. A positive $\mathcal T(U)$ excludes every negative-semidefinite completion in [1, Theorem 3]. We will also derive its quantitative physical consequence directly.

**Lemma S.C4.1.**
If $r=\|U-I_d\|_{\mathrm{op}}<1/2$, then the full-support sign array of $U$ has positive diagonal. Moreover,

$$
\|E_U-E_I\|_{\mathrm{op}}\leq r,
\tag{S.C4.4}
$$

and, for every fixed sign array,

$$
\|E_U^{\dagger}G_{\sigma}E_U-E_I^{\dagger}G_{\sigma}E_I\|_{\mathrm{op}}
\leq2dq\,r.
\tag{S.C4.5}
$$

**Proof.**
The identity

$$
UP_aU^{\dagger}-P_a
=(U-I_d)P_aU^{\dagger}+P_a(U^{\dagger}-I_d)
\tag{S.C4.6}
$$

implies $|R_{aa}(U)-1|\leq2r<1$, so $\sigma_{aa}=1$.

Right multiplication by $U-I_d$ has norm at most $r$ on Hilbert--Schmidt space. Applying it to the orthonormal Pauli frame proves (S.C4.4). Pauli orthogonality gives

$$
\|G_{\sigma}\|_{\mathrm{op}}\leq\|G_{\sigma}\|_F=dq.
\tag{S.C4.7}
$$

Insert and subtract $E_I^{\dagger}G_{\sigma}E_U$, use that both frames are isometries, and apply (S.C4.4) to obtain (S.C4.5). $\square$

Combining Lemma S.C4.1 with Theorem S.C3.3 and the variational eigenvalue bound gives

$$
\mathcal T(U)>\frac1D-2dq\,r
\tag{S.C4.8}
$$

for $n\geq2$ in the stated neighborhood. For two qubits,

$$
\mathcal T(U)>\frac1{11}-120r.
\tag{S.C4.9}
$$

The inequalities remain strict after minimizing over $v$: the minimum in (S.C4.3) is attained on the compact cube, and Theorem S.C3.3 is strict at every minimizing parameter. Lemma S.C5.1 may be applied with the actual value $\mathcal T(U)$, which yields the strict gain bounds stated in Section S.C2.

These estimates do not require the sign array of $U$ to remain constant along a chosen path from the identity. For each target, its own fixed array is compared with the identity compression, and Theorem S.C3.3 covers every such array.

Finally, multiplication of $U$ on the left by a Clifford gate permutes the output Pauli labels up to signs. It preserves the measurement box, trace preservation, positivity, $F(U)$, $\eta(U)$, and $g(U)$. A global phase also preserves all these objects. Therefore (S.C4.8)--(S.C4.9) apply with $r=\rho(U)$ after a minimizing Clifford and phase change. The radii in Section S.C2 are smaller than $1/2$, so the positive-diagonal requirement is satisfied.

### S.C5. From a spectral margin to a physical fidelity bound

This section makes the quantitative passage explicit. The minimax representation below is the mechanism of [1, Theorem 4], and uses only compact convex sets in finite dimension, as covered by Sion's theorem [9].

Let $\mathcal Z_U$ be the compact convex set of density matrices on the target-orthogonal subspace:

$$
\mathcal Z_U=\{Z\succeq0:\operatorname{tr}Z=1,\ Z u_U=0\}.
\tag{S.C5.1}
$$

For each $v$, the largest eigenvalue in (S.C4.3) is the maximum expectation of $G_{\sigma}+m(v)\otimes I_d$ over $\mathcal Z_U$. The objective is bilinear in $Z,v$, so minimax interchange yields

$$
\mathcal T(U)
=\max_{Z\in\mathcal Z_U}
\left[
\operatorname{tr}(G_{\sigma}Z)
-\sum_{a=1}^{q}|\operatorname{tr}((P_a\otimes I_d)Z)|
\right].
\tag{S.C5.2}
$$

The maximum is attained. The absolute-value penalty comes from minimizing each $v_a$ independently in $[-1,1]$.

**Lemma S.C5.1 (Quantitative gain from a completion margin).**
If $U$ has full support and $\mathcal T(U)\geq\kappa>0$, then for every $s\geq0$,

$$
L_U(s)\geq1-\frac{s}{D}[F(U)-\eta(U)\kappa],
\qquad
g(U)\geq\frac{\eta(U)\kappa}{D}.
\tag{S.C5.3}
$$

**Proof.**
Choose a maximizing $Z\in\mathcal Z_U$ in (S.C5.2), and abbreviate $\eta=\eta(U)$. Set

$$
W=C_U-\eta Z,
\qquad
z_{ab}=\operatorname{tr}((P_a\otimes P_b^{\mathsf T})Z).
\tag{S.C5.4}
$$

Because $Z$ is a density matrix and Pauli operators have norm one, every $|z_{ab}|\leq1$. For $a,b>0$, the coefficient of $P_a\otimes P_b^{\mathsf T}$ in $W$ is $(R_{ab}(U)-\eta z_{ab})/D$. The definition of $\eta$ ensures that this subtraction cannot cross the original sign, so

$$
|R_{ab}(U)-\eta z_{ab}|
=|R_{ab}(U)|-\eta\sigma_{ab}z_{ab}.
\tag{S.C5.5}
$$

The ideal output-local coefficients are zero; their contributions to the measured coefficient norm of $W$ are $\eta |z_{a0}|/D$. Hence the total absolute coefficient weight on measured coordinates equals

$$
\begin{split}
A(W)
&=\frac1D\left[
F(U)-\eta\operatorname{tr}(G_{\sigma}Z)
+\eta\sum_a|z_{a0}|\right]\\
&\leq\frac{F(U)-\eta\kappa}{D}.
\end{split}
\tag{S.C5.6}
$$

Take any $X\in\mathcal X_U(s)$. Since $X,Z\succeq0$,

$$
\operatorname{tr}(C_UX)
=\operatorname{tr}(WX)+\eta\operatorname{tr}(ZX)
\geq\operatorname{tr}(WX).
\tag{S.C5.7}
$$

The identity and reference-local coordinates of $X-C_U$ vanish by trace preservation. Applying the measurement bounds in (S.C1.8) to all remaining coordinates gives

$$
\operatorname{tr}(WX)
\geq\operatorname{tr}(WC_U)-sA(W)
=1-sA(W),
\tag{S.C5.8}
$$

where $\operatorname{tr}(ZC_U)=0$ was used. Combining (S.C5.6)--(S.C5.8) and minimizing over $X$ proves the finite-uncertainty inequality. Since $L_U(0)=1$, taking its right derivative proves $s_{\mathrm{SDP}}(U)\leq[F(U)-\eta\kappa]/D$, which gives the bound on $g(U)$. $\square$

Applying Lemma S.C5.1 to (S.C4.8) proves Theorem S.C2.1. Applying it to (S.C4.9) proves Theorem S.C2.2.

### S.C6. Scope, interpretation, and remaining question

The result covers all full-support targets in the stated operator-norm neighborhoods. It does not require a generic Hamiltonian perturbation, nonzero first derivatives, or nonzero quadratic coefficients. A target whose small Pauli coefficients begin at a higher perturbation order is covered as soon as those coefficients are nonzero and the distance bound holds. The algebraic obstruction is valid for all diagonal-positive full sign arrays, whether or not they are realizable by a unitary.

The restriction $n\geq2$ enters at a precise point. For one qubit, $D=4$ and $c_0=D/2-2=0$. The nonzero real coordinates needed to force all completion parameters toward the boundary are absent. The proof therefore makes no one-qubit claim, in agreement with the distinct one-qubit behavior analyzed in [1, Proposition 13].

The full-support condition is nonvacuous in every stated neighborhood. Each $R_{ab}$ is a real-analytic function on the connected manifold $SU(d)$ and is not identically zero: a Clifford mapping $P_b$ to $P_a$ up to sign makes its value $\pm1$, with an overall phase adjustment placing the unitary in $SU(d)$. The zero set of a nonzero real-analytic function has empty interior. The finite union of these closed zero sets also has empty interior, so full-support targets are dense and occur in every open Clifford neighborhood. This standard analytic observation is included only to establish nonvacuity.

The Clifford centers themselves are support deficient. Theorems S.C2.1 and S.C2.2 do not assign them positive gain. Likewise, the uniform lower bound for the spectral completion margin is not a uniform lower bound for $g(U)$. The factor $\eta(U)$ in (S.C2.3) and (S.C2.7) records the smallest available Pauli coefficient and can vanish along an approach to a Clifford gate.

No optimal neighborhood radius or optimal gain coefficient has been established. The norm estimate (S.C4.7) is deliberately elementary, and the trace-square thresholds in Theorem S.C3.3 are sufficient constants. The remaining global problem is to control arbitrary full-support two-qubit targets outside these neighborhoods, or to produce a fully certified counterexample. The present argument provides neither such a global proof nor such a counterexample.

The analytic results above do not depend on random sampling, floating-point optimization, or a finite list of sign patterns. Any accompanying numerical or exact-arithmetic checks serve reproducibility and error detection within their stated domains. 


## S.N. Complete exact arithmetic tables used in the retained constructions

These tables record the finite arithmetic premises of Sections S.W6, S.Q4, and S.P. They follow from the displayed Hamiltonians and the common identity

\[
B_{ab}(H)=-\frac18\operatorname{tr}\bigl((H^2P_a-2HP_aH+P_aH^2)P_b\bigr)
\quad(d=4).
\]

The three columns respectively use the Hamiltonian of (S.W6.2), the central Hamiltonian of (S.Q8), and the Hamiltonian of (S.P1). All entries are rational and every unordered distinct commuting pair is included. For an anticommuting pair the identity \(A_{ab}=\pm2h_{a+b}\) already gives the required linear coefficient and its minimum; no additional table is needed.

| Commuting pair | Weighted target | Coordinate cone | Product boundary |
| --- | ---: | ---: | ---: |
| IX, XI | -728 | -16 | -1/4 |
| IX, XX | -648 | -132 | -33/2 |
| IX, YI | -216 | 32 | 1/2 |
| IX, YX | 1232 | -212 | -53/2 |
| IX, ZI | -1224 | -16 | -1/4 |
| IX, ZX | 168 | -292 | -73/2 |
| IY, XI | -436 | 32 | 1/2 |
| IY, XY | -1524 | -104 | -13 |
| IY, YI | -332 | -64 | -1 |
| IY, YY | 1628 | -168 | -21 |
| IY, ZI | 1192 | 32 | 1/2 |
| IY, ZY | -104 | -232 | -29 |
| IZ, XI | -76 | -16 | -1/4 |
| IZ, XZ | -948 | -68 | -17/2 |
| IZ, YI | 788 | 32 | 1/2 |
| IZ, YZ | 276 | -116 | -29/2 |
| IZ, ZI | 1392 | -16 | -1/4 |
| IZ, ZZ | -208 | -164 | -41/2 |
| XI, XX | -676 | -912 | -114 |
| XI, XY | 1264 | -992 | -124 |
| XI, XZ | -776 | -1072 | -134 |
| XX, YY | 904 | 360 | 1179/8 |
| XX, YZ | -320 | 156 | -1473/16 |
| XX, ZY | 996 | 216 | -729/8 |
| XX, ZZ | 132 | 428 | 1115/16 |
| XY, YX | -16 | 56 | -1127/8 |
| XY, YZ | 1356 | 328 | 419/8 |
| XY, ZX | -1424 | 376 | 803/8 |
| XY, ZZ | 288 | 360 | -207/8 |
| XZ, YX | -1376 | 316 | 1591/16 |
| XZ, YY | -1500 | 216 | -351/8 |
| XZ, ZX | -104 | 236 | -949/16 |
| XZ, ZY | -648 | 392 | 301/8 |
| YI, YX | -1252 | -704 | -88 |
| YI, YY | 112 | -768 | -96 |
| YI, YZ | -296 | -832 | -104 |
| YX, ZY | 1116 | 568 | 449/8 |
| YX, ZZ | -428 | 540 | -369/16 |
| YY, ZX | -592 | 456 | -321/8 |
| YY, ZZ | 1184 | 632 | 205/8 |
| YZ, ZX | 104 | 572 | 647/16 |
| YZ, ZY | -696 | 584 | -53/8 |
| ZI, ZX | -1248 | -368 | -46 |
| ZI, ZY | 288 | -416 | -52 |
| ZI, ZZ | -1344 | -464 | -58 |

The three minimum absolute values are respectively \(16,16,1/4\), as used above.

For completeness, the product-boundary limiting compression \(K(0)\) in the order
\(IX,IY,IZ,XI,XX,XY,XZ,YI,YX,YY,YZ,ZI,ZX,ZY,ZZ\)
is the following real integer matrix. Its entries can be reconstructed directly from (S.Q4), with the signs in the last table column and diagonal contribution \(-I\).

\[
K(0)=\begin{pmatrix}
-1 & 0 & 0 & 2 & 2 & 0 & 0 & 6 & 2 & 0 & 0 & 2 & 2 & 0 & 0\\
0 & -1 & 0 & 6 & 0 & 2 & 0 & 2 & 0 & 2 & 0 & 6 & 0 & 2 & 0\\
0 & 0 & -1 & 2 & 0 & 0 & 2 & 6 & 0 & 0 & 2 & 2 & 0 & 0 & 2\\
2 & 6 & 2 & -1 & 2 & 2 & 2 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0\\
2 & 0 & 0 & 2 & -1 & 0 & 0 & 0 & 0 & -2 & -2 & 0 & 0 & -2 & -2\\
0 & 2 & 0 & 2 & 0 & -1 & 0 & 0 & 2 & 0 & -2 & 0 & 2 & 0 & -2\\
0 & 0 & 2 & 2 & 0 & 0 & -1 & 0 & 2 & 2 & 0 & 0 & 2 & 2 & 0\\
6 & 2 & 6 & 0 & 0 & 0 & 0 & -1 & 2 & 2 & 2 & 0 & 0 & 0 & 0\\
2 & 0 & 0 & 0 & 0 & 2 & 2 & 2 & -1 & 0 & 0 & 0 & 0 & -2 & -2\\
0 & 2 & 0 & 0 & -2 & 0 & 2 & 2 & 0 & -1 & 0 & 0 & 2 & 0 & -2\\
0 & 0 & 2 & 0 & -2 & -2 & 0 & 2 & 0 & 0 & -1 & 0 & 2 & 2 & 0\\
2 & 6 & 2 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & -1 & 2 & 2 & 2\\
2 & 0 & 0 & 0 & 0 & 2 & 2 & 0 & 0 & 2 & 2 & 2 & -1 & 0 & 0\\
0 & 2 & 0 & 0 & -2 & 0 & 2 & 0 & -2 & 0 & 2 & 2 & 0 & -1 & 0\\
0 & 0 & 2 & 0 & -2 & -2 & 0 & 0 & -2 & -2 & 0 & 2 & 0 & 0 & -1\\
\end{pmatrix}.
\]

The coefficient numerator of \(V_*\) is
\[
v=(0,1,1,0,1,0,0,1,0,1,-1,1,0,-1,1)^{\mathsf T}.
\]
Direct multiplication gives \(v^{\mathsf T}K(0)v=23\); since \(V_*\) has coefficient vector \(v/3\), its limiting score is \(23/9\), as in (S.P8).

The tables are finite arithmetic evaluations, not replacements for the universal proofs. The rank bounds, simultaneous statements over continuous witness families, generic-path theorem, probability bound, and near-Clifford positivity theorem follow from the written arguments above.

## S.L. Interpretation and boundaries of the retained results

Failure to find a pure or low-rank dual witness is not a valid inference of zero positivity gain, even when every such witness has been optimized. Increasing the number of coordinate frames cannot repair the generic near-Clifford failure, because Section S.Q covers the whole allowed class simultaneously. These are completeness constraints on certification methods.

The retained weighted two-qubit example establishes necessity of rank four in its stated positive-weight model. Its guaranteed gain is small. It does not establish equal-weight rank-four necessity, a faster global optimization algorithm, an optimal neighborhood radius, or a dimension-uniform probability bound. The second-order example concerns a different, single-qubit weighted instance. The near-Clifford theorem controls only the stated neighborhoods. None of these inherited conclusions settles the original global full-support two-qubit conjecture [1, Conjecture 14].

## S.R. References

1. S. Savadatti and P. Zhang, *Beyond the Stabilizer Norm: Physicality and Resource Allocation in Pauli-Limited Quantum Certification*, arXiv:2611.27724v1 (2026), [primary full text](https://arxiv.org/html/2611.27724v1). Theorems 3–4 supply the complete KKT and dual obstruction; Theorem 11 supplies the original clique test. The original Conjecture 14 remains open here.
2. H. Zhu, *Hiding and masking quantum information in complex and real quantum mechanics*, Physical Review Research **3**, 033176 (2021), [DOI 10.1103/PhysRevResearch.3.033176](https://doi.org/10.1103/PhysRevResearch.3.033176), [primary author manuscript](https://arxiv.org/html/2010.07843v2). Hurwitz–Radon and masking structure is prior art.
3. O. Gühne, Y. Mao, and X.-D. Yu, *Geometry of Faithful Entanglement*, Physical Review Letters **126**, 140503 (2021), published 9 April 2021, [DOI 10.1103/PhysRevLett.126.140503](https://doi.org/10.1103/PhysRevLett.126.140503), [author manuscript](https://arxiv.org/pdf/2008.05961). Observations 1–3 and Eqs. (9)–(12) provide the structural comparison used in Section S.0.
4. X.-D. Yu, T. Simnacher, H. C. Nguyen, and O. Gühne, *Quantum-Inspired Hierarchy for Rank-Constrained Optimization*, PRX Quantum **3**, 010340 (2022), [DOI 10.1103/PRXQuantum.3.010340](https://doi.org/10.1103/PRXQuantum.3.010340), [author manuscript](https://arxiv.org/abs/2012.00554). General complete rank-constrained hierarchies are not new here.
5. M.-D. Choi, *Completely positive linear maps on complex matrices*, Linear Algebra and its Applications **10**(3), 285–290 (1975), [DOI 10.1016/0024-3795(75)90075-0](https://doi.org/10.1016/0024-3795(75)90075-0). The injectivity/extreme-rank mechanism is classical.
6. M. A. Graydon, J. Skanes-Norman, and J. J. Wallman, *Designing Stochastic Channels*, arXiv:2201.07156 (2022), [primary manuscript](https://arxiv.org/pdf/2201.07156). Identity-orthogonal error-channel structure and low-dimensional distinctions are credited.
7. M. Horodecki, P. W. Shor, and M. B. Ruskai, *Entanglement Breaking Channels*, Reviews in Mathematical Physics **15**, 629–641 (2003), [DOI 10.1142/S0129055X03001709](https://doi.org/10.1142/S0129055X03001709), [primary author manuscript](https://arxiv.org/abs/quant-ph/0302031). Theorem 5(B) covers the extreme classical–quantum mechanism underlying our support example after taking the adjoint.
8. N. Yu, R. Duan, and Q. Xu, *Bounds on the Distance Between a Unital Quantum Channel and the Convex Hull of Unitary Channels*, IEEE Transactions on Information Theory **63**(2), 1299–1310 (2017), [primary author manuscript](https://arxiv.org/abs/1201.1172). Kraus-support and nuclear-norm separation methods are prior art.
9. M. Sion, *On general minimax theorems*, Pacific Journal of Mathematics **8**(1), 171–176 (1958), [DOI 10.2140/pjm.1958.8.171](https://doi.org/10.2140/pjm.1958.8.171). Used for the compact finite-dimensional bilinear minimax interchange.
10. S. Boyd and L. Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), Appendix A, [author-hosted text](https://web.stanford.edu/~boyd/cvxbook/). Used for standard positive-block and Schur-complement identities.
