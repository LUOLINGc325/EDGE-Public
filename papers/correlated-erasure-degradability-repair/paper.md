# Exact reconstruction and quantum repair of flagged subsystem channels

## Abstract

An input-independent classical flag may select which subsystem of a quantum input is delivered. We study both coordinate erasures with arbitrary local dimensions and a larger class in which each branch extracts a subsystem in its own Clifford frame. The latter branches need not belong to a common tensor-coordinate decomposition. We prove three distinct optimization results. First, the minimum diamond error under arbitrary receiver postprocessing is an exact free-output-flag linear program. For prime-dimensional Clifford factors, its reconstruction coefficient is determined by the full intersection dimension of the associated Pauli spaces, including degenerate intersections carrying classical information. Second, on a complement-closed factor library, the nearest genuinely degradable member of the same family has an explicit distance and construction. The sharp uniform full-diamond repair coefficient changes from the coordinate-erasure coefficient at most two thirds to one for qubit factor libraries. Third, distance to the entire set of antidegradable CPTP channels reduces to a rational second-order-cone problem whose blocks have order two. This last result permits noisy quantum repairs outside the original extraction family. Its geometric parameter is the cross symplectic rank between two branches, and it includes odd-rank configurations absent from common-coordinate erasures.

The proofs give actual trace-preserving channel constructions, lower bounds against arbitrary CPTP competitors, and equality in the reference-assisted diamond norm. We also solve the prescribed-flag variant by optimal transport, obtain sharp comparisons with family-restricted repair, and give a complete three-regime example. Existing coordinate-postprocessing results and the original family-repair theorem are retained with their original scope and attribution. These are finite one-use statements; they do not resolve the inverse approximate-degradability problem for arbitrary channels, determine quantum capacities, or assert global priority.

## 1. Questions, prior results, and three different feasible sets

Approximate degradability measures how well the environment of a channel can be simulated from its receiver output. Sutter, Scholz, Winter, and Renner asked whether small simulation error forces proximity to a genuinely degradable channel [Sutter17, Section 6 and Appendix A]. The implication is a question about changing the channel itself. It must be distinguished from finding a decoder on the original receiver output. It must also be distinguished from the antidegradable problem: antidegradable channels are precisely self-compatible channels, whereas degradable channels do not have this symmetric-broadcast description [HeinosaariMiyadera17].

We use a fixed finite input space A and a fixed direct-sum output B throughout each optimization. Our three problems are:

| Quantity | Candidate object | Allowed change |
|---|---|---|
| δ(p,ν) | A receiver CPTP map D on B | Postprocess the given channel F_p to approximate F_ν |
| g_+(p) | A law r with F_r degradable | Change flag probabilities within the same exact subsystem-extraction family |
| η(p) | Any antidegradable CPTP map M:A→B | Change both flag probabilities and the quantum channel in each block |

All three displayed quantities use half diamond distance. We write ε(p)=2δ(p,p^c) for the full-diamond approximate-degradability error. A fourth, explicitly constrained quantity η_flag(p) requires the repaired antidegradable channel to have flag probabilities p on every input. A statement about one row of this table is never transferred to another without proof.

The starting coordinate-erasure manuscript already proved an exact receiver-postprocessing LP, stochastic-order classification, and the same-family repair identity D_+(p)/2. A concurrent private manuscript independently contains the coordinate LP, its dual, the order criterion, and further asymptotic results [Concurrent]. These overlapping statements remain background here and are not counted as new exclusive contributions. The present strengthening extends exact simulation and degradable-family repair to noncommon Clifford factor libraries, and derives a different full-CPTP antidegradable geometry with explicit optimization and attainment. Appendix A maps the earlier coordinate results to their complete proofs and retained scope in the present manuscript.

For readers with a background in finite-dimensional quantum information, Sections 2–6 develop reconstruction and family repair; Sections 7–10 develop unrestricted antidegradable approximation and its calibrated variant. Section 11 compares the two repair geometries, and Section 12 gives an exact example in all parameter regimes. A completely positive trace-preserving map (CPTP map) represents a quantum channel. The diamond norm includes an arbitrary reference system, so every exact optimization below is a worst-case, reference-assisted statement.

The mathematical ingredients have substantial prior literature. General postprocessing deficiency is treated by Jenčová [Jencova21]. Covariant compatibility and finite Weyl-channel compatibility have exact kernel criteria [Haapasalo19]. Stabilizer overlaps and flat projection-sandwich spectra are established techniques [AudenaertPlenio05]. Asymmetric universal cloning and its channel-norm optimization are also known [Fiurasek05, Hashagen17]. Our claims concern the explicit conjunction for the stated extraction models: exact branch coefficients, exact reduced optimizations, physical attainment, and sharp repair consequences. None of the general ingredients is claimed as new.

## 2. Models, normalization, and exact Pauli frames

### 2.1 Coordinate erasures

Let I={1,…,n} be nonempty, let A_i=C^{d_i} with integers d_i≥2, and set


$$
A=\bigotimes_{i\in I}A_i,\qquad A_S=\bigotimes_{i\in S}A_i,
 \qquad d_S=\prod_{i\in S}d_i,\qquad B=\bigoplus_{S\subseteq I} A_S.
$$


Empty tensor products have dimension one. Tensor orders are fixed. For a probability law p on 2^I,


$$
\mathcal E_p(\rho)=\bigoplus_{S\subseteq I}p_S\operatorname{Tr}_{I\setminus S}\rho.
 \tag{2.1}
$$


No independence among coordinates is assumed. Flags are accurate and accessible, probabilities do not depend on the input, and retained systems have no additional noise. An input may be entangled across coordinates and with an arbitrary reference. A dimension-one coordinate must be removed or equivalent labels merged before applying the information-order interpretation.

### 2.2 Clifford factor libraries

Let ℓ be prime, A=(C^ℓ)^{⊗n}, and let W=F_ℓ^{2n} have its standard nondegenerate alternating form ω. A branch j consists of a nondegenerate symplectic subspace V_j⊆W of dimension 2k_j, together with an actual Clifford unitary U_j that identifies its Pauli algebra with the first k_j output qudits. Write K_j for the retained Hilbert space and L_j for its discarded complement. Define


$$
\Phi_j(\rho)=\operatorname{Tr}_{L_j}(U_j\rho U_j^*),
 \quad B=\bigoplus_{j\in J}K_j,
 \quad \mathcal F_p(\rho)=\bigoplus_{j\in J}p_j\Phi_j(\rho).
 \tag{2.2}
$$


Here J is a finite nonempty label set, 0≤k_j≤n, and p is a probability law. The distinct frames U_j need not derive from a common coordinate decomposition. In the general simulation and antidegradable theorems, labels may repeat the same factor; their frames and physical output labels are still specified. Whenever a factor-inclusion **poset** and p^c are used below, we impose the following additional assumptions: labels are distinct nondegenerate subspaces; the library contains 0 and W; it is closed under V↦V^⊥; and its chosen complementary frames are compatible up to specified output unitaries. The poset results are not stated for an unspecified duplicate-label involution.

A Weyl label alone does not fix its scalar phase, especially at ℓ=2. We define all Bell stabilizers through the actual frame. If W_a is the chosen retained Weyl representative, its input pullback is


$$
T_j(a)=U_j^*(W_a\otimes I_{L_j})U_j.
 \tag{2.3}
$$


The paired operator $\overline{T_j(a)}_R\otimes W_a$ on the reference and retained output fixes the branch Bell state. Its multiplication phases cancel, so these paired operators form a genuine commuting stabilizer group. For an arbitrary full input Weyl operator T, Clifford conjugation factorizes U_j T U_j^* into retained and discarded Weyl operators, up to scalar phase. Thus


$$
\Phi_j(T\rho T^*)=\pi_j(T)\Phi_j(\rho)\pi_j(T)^*.
 \tag{2.4}
$$


Only these conjugation actions after dephasing the output flags are used. We do not require a phase-consistent linear representation across different direct-sum blocks. This is enough for every finite twirl in the proof.

The coordinate model with prime equal local dimension is a special case, but the heterogeneous coordinate model is retained separately. A statement depending on symplectic linear algebra over F_ℓ is not silently extended to composite local dimensions.

### 2.3 Norms, Choi states, and complementary channels

For a channel difference the diamond norm is the supremum of the trace norm of its output over density matrices on A and arbitrary finite-dimensional references. All upper bounds here hold for every such reference; all lower bounds use the normalized maximally entangled state on R≅A and A. Write


$$
J_\Psi=(\operatorname{id}_R\otimes\Psi)(|\Omega_A\rangle\langle\Omega_A|),
 \quad |\Omega_A\rangle=(\dim A)^{-1/2}\sum_x|x,x\rangle.
$$


For CPTP Ψ, J_Ψ is positive, has trace one, and has reference marginal τ_R=I_R/dim A. Conversely these conditions characterize normalized Choi states of channels. For branch j, let P_j be the support projection of J_{Φ_j}. It is a Bell projection on the retained factor tensored with identity on the discarded reference, in the conjugate U_j frame. Its rank is dim L_j and J_{Φ_j}=P_j/dim L_j.

For fixed branch maps, orthogonal flags give the exact identity


$$
\tfrac12\|\mathcal F_p-\mathcal F_r\|_\diamond
 =\operatorname{TV}(p,r)=\tfrac12\sum_j|p_j-r_j|.
 \tag{2.5}
$$


Indeed every branch on every reference-assisted input is positive of trace one, so the trace norm of the block difference is exactly the sum of the absolute coefficients. The identical proof applies to E_p.

On a complement-closed distinct factor library, a Stinespring isometry is the orthogonal-flag sum $\sum_V\sqrt{p_V}|V\rangle_B|V\rangle_E U_V$, with its retained and discarded factors placed on the two sides. Trace over either side removes all cross-flag terms. Relabeling the environment block V by V^⊥ and applying the specified frame identifications gives F_{p^c}, where p^c_V=p_{V^⊥}. For coordinates the same argument gives p^c_S=p_{I\setminus S}. Zero-probability branches cause no exception.

## 3. Exact branch reconstruction and receiver postprocessing

Define


$$
\delta(p,\nu)=\tfrac12\min_{D\;\mathrm{CPTP}}
 \|\mathcal F_\nu-D\circ\mathcal F_p\|_\diamond.
 \tag{3.1}
$$


The source and target use the given finite flag library. The proof also works for separately specified finite source and target libraries with the same input. For coordinates define δ by replacing F with E.

### 3.1 Reconstruction coefficients, including degenerate intersections

**Theorem 3.1 (exact branch coefficient).** For Clifford source V and target Z, set


$$
a(V,Z)=\ell^{\dim(V\cap Z)-\dim Z}.
 \tag{3.2}
$$


For any CP branch D from the source output to the target output, let σ=(id_R⊗D)(J_{Φ_V}). Then


$$
\operatorname{Tr}(P_Z\sigma)\le a(V,Z)\operatorname{Tr}\sigma.
 \tag{3.3}
$$


Equality is attained by the CPTP reinsert-and-extract map


$$
R_V(x)=U_V^*(x\otimes\tau_{L_V})U_V,
 \qquad D_{V\to Z}=\Phi_Z\circ R_V.
 \tag{3.4}
$$


Its composite with Φ_V is a uniform target Pauli-error mixture with identity weight a(V,Z). The coordinate coefficient and map are


$$
a(S,T)=d_{T\setminus S}^{-2},
 \qquad D_{S\to T}(x)=\operatorname{Tr}_{S\setminus T}(x)\otimes\tau_{T\setminus S},
 \tag{3.5}
$$


with the tensor factors placed in their fixed order.

**Proof for Clifford factors.** The source Choi state is invariant under reference-only conjugation by every Pauli in V^⊥: in its own frame these act on a maximally mixed discarded reference. This invariance survives every CP map on the accessible output, including trace-nonincreasing maps whose output probability depends on the input.

Expand the target projection as the average of its phase-consistent paired stabilizers from (2.3). Averaging its reference side over V^⊥ removes the stabilizer labeled z∈Z unless ω(h,z)=0 for every h∈V^⊥. Nondegeneracy of W makes this condition z∈V. Hence, with K=V∩Z,


$$
\mathbb E_{h\in V^\perp}\overline{W_h}P_Z\overline{W_h}^*
 =\ell^{-\dim Z}\sum_{z\in K}G_Z(z)
 =a(V,Z)R_K,
 \tag{3.6}
$$


where R_K is the average of a commuting finite unitary group and therefore an orthogonal projection. Taking the trace against invariant positive σ proves (3.3).

For attainment consider the Heisenberg action of (3.4). On a target Weyl observable whose pullback label is z∈Z, reinsertion followed by source extraction retains that observable exactly if z∈V, and kills it otherwise: the trace of every nonidentity complementary Weyl is zero. Thus the composite agrees on the Weyl basis with


$$
D_{V\to Z}\Phi_V=\mathcal E^Z_K\Phi_Z,
 \qquad \mathcal E^Z_K(x)=\frac1{|K^{\perp_Z}|}
 \sum_{h\in K^{\perp_Z}}W_hxW_h^*.
 \tag{3.7}
$$


Indeed Z is nondegenerate, so the annihilator inside Z has dimension dim Z−dim K, and its twirl fixes exactly the span of labels K. This argument uses paired physical frames, so it preserves any scalar phases of shared observables. Every map in (3.4) is manifestly CPTP. Among the |K^{⊥_Z}| distinct target Pauli errors in (3.7), only the identity has nonzero trace; the others give Bell supports orthogonal to P_Z. Its identity probability is exactly a(V,Z), proving equality.

K can be symplectically degenerate. The algebra it spans then has a commutative part; it need not be an ordinary tensor factor. Neither (3.6) nor (3.7) assumes otherwise. This is the reason that a one-direction loss, with coefficient ℓ^{-1}, is possible.

For coordinates, the missing reference R_{T\setminus S} is independent and maximally mixed. Tracing its maximally entangled test projection gives I/d_{T\setminus S}², and bounding the remaining Bell projection by identity yields (3.3) with (3.5). Inserting the maximally mixed state is the product Weyl twirl on the missing coordinates. The matrix-unit calculation $d^{-2}\sum_{u,v}X^uZ^v M(X^uZ^v)^*=\operatorname{Tr}(M)I/d$ proves the identity for every integer d; it also proves orthogonality of the nonidentity error components. This completes both models. ∎

### 3.2 Exact free-flag LP and quantum attainment

**Theorem 3.2 (arbitrary-CPTP receiver optimum).** With the appropriate coefficient from Theorem 3.1,


$$
\delta(p,\nu)=1-\max_{w,z}\sum_jz_j,
 \tag{3.8}
$$


where


$$
w_{ij}\ge0,\quad\sum_jw_{ij}=p_i,\qquad
 0\le z_j\le\nu_j,\quad z_j\le\sum_i a(i,j)w_{ij}.
 \tag{3.9}
$$


There are no prescribed target column sums. An optimal decoder first reads the source flag, routes i to j with probability w_{ij}/p_i, and applies the CPTP map of Theorem 3.1. On zero-probability input blocks choose any channel.

**Proof.** Dephase the output flag of an arbitrary decoder; this fixes the target and cannot increase its distance. Its i→j CP branches D_{j|i} satisfy that their sum is trace preserving. On the maximally mixed source output define


$$
w_{ij}=p_i\operatorname{Tr}D_{j|i}(\tau_{K_i}),
 \quad m_j=\sum_iw_{ij},\quad x_j=\sum_i a(i,j)w_{ij}.
$$


This defines only probabilities for the chosen test, without assuming that the original decoder has input-independent flags. The Bell acceptance mass t_j satisfies t_j≤x_j by (3.3). Measuring each flag and its correct Bell support yields target probabilities (ν_j,0) and candidate probabilities (t_j,m_j−t_j). Their total variation distance is


$$
\tfrac12\sum_j\bigl(|\nu_j-t_j|+m_j-t_j\bigr)
 =1-\sum_j\min(\nu_j,t_j)
 \ge1-\sum_j\min(\nu_j,x_j).
 \tag{3.10}
$$


Measurement contracts trace distance, and the Bell input is a legitimate diamond test, proving the lower bound.

For the stated route, (3.7) gives in every output flag a nonnegative mixture of the target extraction followed by target Pauli errors. The correct component has mass x_j, and the other components total m_j−x_j. Each error component is itself a CPTP map from A to the chosen output block. For every reference-assisted input, the triangle inequality therefore gives full diamond error at most $\sum_j(|\nu_j-x_j|+m_j-x_j)$. On the Bell input the nonidentity components have mutually orthogonal Bell supports, and the bound is attained. Thus the error is exactly the last quantity in (3.10). Compactness of the row-simplex product guarantees an optimizer; setting z_j=min(ν_j,x_j) proves (3.8). ∎

**Corollary 3.3 (exact dual).** Finite LP duality gives


$$
\delta(p,\nu)=\max_{0\le y_j\le1}
 \left(\sum_j\nu_j y_j-\sum_i p_i\max_j a(i,j)y_j\right).
 \tag{3.11}
$$


For completeness, multipliers λ_j,v_j≥0 on the two upper bounds for z_j and u_i on row equalities give λ_j+v_j≥1 and u_i≥a(i,j)λ_j. Truncating λ_j at one never worsens the minimizing success dual. Then v_j=1−λ_j and u_i=max_j a(i,j)λ_j suffice. Subtract the resulting minimum success from one. Both primal and dual are feasible and the primal is bounded, so finite LP strong duality applies.

## 4. Stochastic order and exact defects

This section uses either the full coordinate subset poset or a finite library of distinct nondegenerate factors, ordered by inclusion. Complement closure is not needed until Section 5. An upward set U contains every library element larger than any of its elements. Put


$$
h(p,\nu)=\max_{U\;\mathrm{upward}}[\nu(U)-p(U)].
 \tag{4.1}
$$


**Lemma 4.1 (finite flow).** A maximum subcoupling with row capacities p, column capacities ν, and legal support j⊆i has mass 1−h(p,ν). Equivalently the least illegal mass among complete couplings is h.

**Proof.** A legal edge entering an upward set must originate there, so every complete coupling has illegal mass at least ν(U)−p(U). In the bipartite flow network put capacities p_i from the source, ν_j into the sink, and capacity 2 on every legal middle edge. A minimum cut never uses a middle edge because total mass is one. Its missing flow is $\max_A[\nu(A)-p(\uparrow A)]$, which is at most h since ν(A)≤ν(↑A). Taking A upward gives equality. The finite max-flow/min-cut theorem works for real capacities [FordFulkerson56]. Residual row and column marginals each have mass h; for h>0 their product divided by h completes the subcoupling. No additional legal mass is possible by maximality. If h=0 no completion is needed. ∎

**Theorem 4.2 (zero-error order).** The following are equivalent: δ(p,ν)=0; there is a complete coupling supported on j⊆i; and h(p,ν)=0.

**Proof.** A legal coupling gives exact extraction. Conversely, success one in (3.8) forces $1=\sum z_j\le\sum a(i,j)w_{ij}\le\sum w_{ij}=1$. Since a=1 exactly on legal pairs, every positive route is legal. The inequalities z_j≤ν_j and the total sums force z=ν; the route columns then also equal ν. Lemma 4.1 proves the remaining equivalence. ∎

**Theorem 4.3 (sharp defect comparison).** Suppose at least one illegal pair exists. Let a_max and a_min be the largest and smallest reconstruction coefficients on illegal pairs. Then


$$
(1-a_{\max})h(p,\nu)\le\delta(p,\nu)
 \le(1-a_{\min})h(p,\nu).
 \tag{4.2}
$$


For arbitrary laws on the specified library both constants are exact. In the coordinate model this gives


$$
(1-d_{\min}^{-2})h\le\delta\le(1-d_I^{-2})h.
 \tag{4.3}
$$


For Clifford factors, writing Δ(i,j)=dim V_j−dim(V_i∩V_j), it gives the exact library constants 1−ℓ^{-Δ_min} and 1−ℓ^{-Δ_max}, and in particular


$$
(1-\ell^{-1})h\le\delta\le(1-\ell^{-2n})h.
 \tag{4.4}
$$


**Proof.** An optimal coupling in Lemma 4.1 can be used as a feasible route. Its column sums ν make clipping unnecessary; only its illegal mass incurs loss, at most 1−a_min. For the lower bound choose U attaining h and set y_j=a_max+(1−a_max)1_U(j). If i∈U, the self-pair realizes max_j a(i,j)y_j=1. If i∉U, an edge to U is illegal and contributes at most a_max; an edge outside U contributes at most a_max as well, and the self-pair attains that bound. Substitute in (3.11). Finally put point masses on a source and target attaining an extremal illegal coefficient. Their defect is one and their exact error is 1−a, proving sharpness. If no illegal pairs exist, h and δ are identically zero and no extremal constant is required. ∎

## 5. Constructive nearest degradable-family repair

Assume the complement-closed distinct library of Section 2.2, including 0 and W; use the full subset lattice for coordinates. Define


$$
D_+(p)=h(p,p^c),\qquad D_-(p)=h(p^c,p).
$$


**Theorem 5.1 (exact family distances).** F_p is degradable exactly when D_+(p)=0 and antidegradable exactly when D_-(p)=0. Moreover


$$
g_+(p):=\min_{r:F_r\;\mathrm{degradable}}\operatorname{TV}(p,r)=D_+(p)/2,
 \quad
 g_-(p):=\min_{r:F_r\;\mathrm{antidegradable}}\operatorname{TV}(p,r)=D_-(p)/2.
 \tag{5.1}
$$


These are also half-diamond distances within the family. An optimal r is explicitly computable from a maximum legal subcoupling.

**Proof.** The complementary-channel formula and Theorem 4.2 give the classifications. In a maximum inclusion subcoupling from p to p^c, relabel a target as R^⊥. The resulting array γ has both marginals bounded by p and mass 1−D_+. Its legal relation is R^⊥⊆V, equivalently V^⊥⊆R, so transposition preserves legality. Replace γ by (γ+γ^T)/2 and denote its common marginal by a≤p. Set b=p−a, with total mass D_+, and define


$$
r=p-\tfrac12b+\tfrac{D_+}2\delta_W,
 \quad
 \Gamma_{VR}=\gamma_{VR}+\tfrac12b_V1_{R=W}+\tfrac12 1_{V=W}b_R.
 \tag{5.2}
$$


This Γ is a probability self-coupling with marginals r, and every edge is legal because W^⊥=0. Hence r is degradable. Also b_W=0: if b_W>0, adding mass at the legal pair (W,W) would contradict maximality of γ. Thus exactly D_+/2 mass is moved to W, so TV(p,r)=D_+/2. The construction includes D_+=0.

For any upward U, the coefficients of p^c(U)−p(U), regarded as a linear function of p, lie in {−1,0,1}. Its change is bounded by 2TV(p,r). For degradable r the value is nonpositive. Choosing U attaining D_+(p) proves the lower bound D_+(p)≤2TV(p,r).

Apply the result to p^c and then take complements to obtain the antidegradable statement. This operation is a permutation of the probability coordinates and preserves TV; it moves half the residual mass to 0. This proof does not assert that taking complements preserves diamond distance for arbitrary channels. Equation (2.5) supplies exactly the family-distance identity needed here. ∎

**Theorem 5.2 (dimension-independent inverse bound in the stated family).** Let ε(p)=2δ(p,p^c). The constructed degradable law satisfies


$$
\|F_p-F_r\|_\diamond=D_+(p)
 \le\frac{\varepsilon(p)}{2(1-\ell^{-1})}
 \tag{5.3}
$$


for Clifford factors. For coordinates,


$$
\|E_p-E_r\|_\diamond=D_+(p)
 \le\frac{\varepsilon(p)}{2(1-d_{\min}^{-2})}
 \le\tfrac23\varepsilon(p).
 \tag{5.4}
$$


**Proof.** Combine (5.1), (2.5), and the lower bounds (4.3)–(4.4). An externally supplied upper bound on ε(p) can replace it on the right. ∎

The coordinate coefficient is sharp even for fixed local dimensions: let one minimum-dimension coordinate have retention s < 1/2 and let all other coordinates always be retained. Then D_+=1−2s and δ(p,p^c)=(1−d_min^{-2})(1−2s), by Theorem 3.2 or the lower witness in Theorem 4.3 and its matching route. Equation (5.1) forces full family-repair distance D_+. With d_min=2 the ratio is two thirds. The expanded Clifford coefficient is sharp as a uniform statement over such libraries, by Section 6. For n=1 only the zero and full nondegenerate factors exist; (5.4), not the weaker coefficient in (5.3), is the sharp bound.

These are quantitative results in structured subclasses of the inverse problem in [Sutter17]. They furnish an upper bound for distance to the full degradable set because a constructed family member is a valid candidate there; they do not establish equality or optimality over that larger set.

**Proposition 5.3 (deterministic calibration stability).** For either model,


$$
|\delta(p,\nu)-\delta(\widehat p,\widehat\nu)|
 \le\operatorname{TV}(p,\widehat p)+\operatorname{TV}(\nu,\widehat\nu).
 \tag{5.5}
$$


Both family-distance functions g_± are 1-Lipschitz in TV. In particular an estimate TV(p,p̂)≤a gives $\max(0,g_\pm(\widehat p)-a)\le g_\pm(p)\le\min(1/2,g_\pm(\widehat p)+a)$.

**Proof.** For fixed D use the triangle inequality, CPTP contractivity, and (2.5); take the infimum and exchange the two pairs of laws. Distance to any fixed nonempty set is 1-Lipschitz; (5.1) also gives g_±≤1/2. No sampling-complexity statement follows from this deterministic inequality. ∎

## 6. A sharp noncommon-factor example and retained diagnostics

### 6.1 One missing Pauli direction changes the optimal repair constant

On two ℓ-dimensional qudits let


$$
V=\operatorname{span}\{X_1,Z_1\},\qquad
 Z=\operatorname{span}\{X_1X_2,Z_2\}.
 \tag{6.1}
$$


These denote Pauli labels and their linear spans over F_ℓ; both subspaces are nondegenerate of dimension two. To fix the physical frame explicitly, use X|a⟩=|a+1⟩ and Z|a⟩=exp(2πia/ℓ)|a⟩, and let C|a,b⟩=|a+b,b⟩ with arithmetic modulo ℓ. Apply U=C* and retain the second qudit. Then U*X₂U=X₁X₂ and U*Z₂U=Z₂, as required. For qubits C is CNOT with control 2 and target 1 and C*=C. A swap of output tensor order identifies this retained second factor with the first-factor convention of Section 2.2.

Include V,Z,V^⊥,Z^⊥,0,W and set p_V=p_Z=1/2. None of the two positive source factors contains either positive complementary target, so D_+=1. Own-complement intersections have dimension zero, while dim(V∩Z^⊥)=dim(Z∩V^⊥)=1. The reconstruction matrix from positive source to positive target is therefore


$$
\begin{pmatrix}\ell^{-2}&\ell^{-1}\\\ell^{-1}&\ell^{-2}\end{pmatrix}.
 \tag{6.2}
$$


Every route has correct mass at most ℓ^{-1}; routing the two half-masses across the off-diagonal entries attains it, and neither target cap of 1/2 is active. Thus


$$
\delta(p,p^c)=1-\ell^{-1},\quad
 \varepsilon(p)=2(1-\ell^{-1}),\quad
 \min_{r:F_r\;\mathrm{degradable}}\|F_p-F_r\|_\diamond=1.
 \tag{6.3}
$$


This proves sharpness of (5.3) over the stated class. For any fixed n≥2 it can be embedded by adding all remaining qudit factors to both positive source factors; their complements remain the two factors inside the first two qudits, and the cross intersection dimensions remain one. Close the resulting library under complements and add 0,W. The same calculation applies. This is not a claim that every specified library attains the uniform coefficient.

For qubits the optimal uniform family-repair coefficient is one. The change from two thirds has a concrete origin: an intersection can preserve one classical Pauli direction while losing its noncommuting partner. A common-coordinate subsystem intersection always loses whole qudits and therefore has a reconstruction penalty in even powers of ℓ. The two models have different operational geometry.

The cross symplectic rank of V and Z in (6.1) is one. Later sections show that the same equal-mixture channel has unrestricted half-diamond antidegradable distance $(1-\ell^{-1/2})/2$. This is a different optimization from (6.3).

### 6.2 A fixed-column constraint changes the receiver problem

For two qubits let the source always erase everything and let the target retain {1} and {1,2} with probabilities 1/2 each. If the decoder assigns masses u,v to those two labels, correct mass is at most min(1/2,u/4)+min(1/2,v/16)≤1/4. Assigning all mass to {1} attains it, so δ=3/4. Requiring target column sums instead yields success 5/32 and error 27/32. This inherited example [Concurrent, Original] explains why (3.9) has free columns. The prescribed-flag *channel repair* problem in Section 10 has a different, explicitly imposed constraint and does not justify changing (3.9).

### 6.3 Identical favorable marginal retention rates do not determine degradability

For three qubits take p_{\{i\}}=1/5 for each i and p_I=2/5. Every one-coordinate retention rate is 3/5. The upward set of subsets of size at least two gives D_+≥1/5. The symmetric covering subcoupling γ_{I,{i}}=γ_{{i},I}=2/15 has mass 4/5, proving D_+=1/5. Equation (5.2) gives the nearest degradable law r_I=1/2 and r_{\{i\}}=1/6, at half-diamond distance 1/10.

The full-retention source mass can be divided equally among the three complementary two-element targets. From each singleton source route 2/15 to the empty target and 1/15 to a different two-element target containing that singleton, choosing a cyclic assignment so each target receives one such contribution. Each remaining route misses one qubit. Its total error is (3/4)(1/5)=3/20, matching (4.3). By contrast, independent erasures with all retention rates 3/5 are degradable: independently retain each surviving qubit with probability 2/3 to obtain the complementary law. These inherited conclusions remain intact [Original].

## 7. Distance to the unrestricted antidegradable set

### 7.1 Models and the repaired-channel class

Let $A$ be the fixed input Hilbert space, $D=\dim A$, and let


$$
B=\bigoplus_{j\in\mathcal J}B_j
$$


be the fixed flagged output space. The target channel is


$$
\mathcal F_p(\rho)=\bigoplus_{j\in\mathcal J}p_j\Phi_j(\rho),
\qquad p_j\ge0,\qquad\sum_jp_j=1.
\tag{7.1}
$$


Each branch is a subsystem extraction. We consider the following two models.

In the **coordinate model**, $A=\bigotimes_{i\in I}A_i$, $\dim A_i=d_i\ge2$, the flags are subsets $S\subseteq I$, $B_S=A_S$, and $\Phi_S=\operatorname{Tr}_{I\setminus S}$. We use the notation $\mathcal E_p$ and $d_S=\prod_{i\in S}d_i$, with $d_\varnothing=1$, for this model.

In the **Clifford factor model**, $A=(\mathbb C^\ell)^{\otimes n}$, where $\ell$ is prime. A branch $j$ is specified by an actual Clifford unitary $U_j$ and a retained subsystem of $k_j$ qudits:


$$
\Phi_j(\rho)=\operatorname{Tr}_{E_j}(U_j\rho U_j^*).
\tag{7.2}
$$


Its input factor corresponds to a nondegenerate symplectic subspace $V_j$ of $\mathsf W=\mathbb F_\ell^{2n}$, of dimension $2k_j$. The case $k_j=0$ is allowed. Different flags may describe the same factor or the same extraction in different output frames. The unrestricted-distance results in Sections 7–10 do not require a complement-closed library or distinct factors. The family-repair comparisons in Section 11 explicitly impose the additional assumptions inherited from Part I.

Let $\operatorname{Anti}(A,B)$ denote all antidegradable CPTP maps from $A$ to this same $B$. Define


$$
\eta(p)=\frac12\min_{\mathcal N\in\operatorname{Anti}(A,B)}
\|\mathcal F_p-\mathcal N\|_\diamond.
\tag{7.3}
$$


The candidate $\mathcal N$ is allowed to add noise inside a flag block, change flag probabilities, and use arbitrary quantum operations. It need not be an extraction channel. Nor is it required to be a receiver postprocessing of $\mathcal F_p$: it is a new channel on the same original input. These distinctions separate (7.3) from both the receiver-simulation problem of Part I and the closest member of the original extraction family.

### 7.2 Symmetric broadcasting is an exact characterization

We use normalized Choi operators. Write $R\cong A$, $\tau_R=I_R/D$, and


$$
J_{\mathcal N}=(\operatorname{id}_R\otimes\mathcal N)(\Phi_{RA}),
$$


where $\Phi_{RA}$ is the normalized maximally entangled state.

**Lemma 7.1.** A channel $\mathcal N:A\to B$ is antidegradable if and only if it has a channel extension $\mathcal M:A\to B\otimes B'$, with $B'\cong B$, whose two marginals both equal $\mathcal N$. The extension can be chosen invariant under exchanging $B,B'$.

**Proof.** If $\mathcal N=\mathcal D\circ\mathcal N^c$, retain the receiver of an isometric dilation of $\mathcal N$ and apply $\mathcal D$ to its environment. The resulting joint channel has the required two marginals. Averaging it with the output-exchanged channel gives exchange invariance.

Conversely, dilate a joint extension $\mathcal M$ isometrically, treating its second receiver and its remaining environment as an environment for its first marginal $\mathcal N$. The uniqueness relation between Stinespring dilations expresses the second receiver as a channel applied to a complementary output of $\mathcal N$. Its marginal is $\mathcal N$, proving antidegradability. This argument is finite dimensional and does not depend on minimality of a chosen dilation. $\square$

This is the standard link between channel compatibility, symmetric extensions, and antidegradability [HeinosaariMiyadera17, Haapasalo19]. In Choi form the extensions constitute the compact convex set


$$
\mathfrak B=\{K\ge0:\operatorname{Tr}_{BB'}K=\tau_R,
\quad K=\mathsf{Swap}_{BB'}K\mathsf{Swap}_{BB'}^*\}.
\tag{7.4}
$$


It is nonempty, for example by preparing two copies of a fixed output state. The image under a marginal map is compact. The minimum in (7.3) is therefore attained.

### 7.3 A finite covariance average with exact trace preservation

First dephase the flag registers in both receivers of a joint extension. The target is already flag diagonal, so this operation cannot increase the marginal diamond distance. We may consequently work with joint flag blocks $(i,j)$.

In the coordinate model, use the finite product of the local generalized Weyl label groups. In the Clifford model, use the full $n$-qudit Pauli label group. For each input Weyl or Pauli $W_g$, branch covariance has the form


$$
\Phi_j(W_g\rho W_g^*)
=W_{j,g}\Phi_j(\rho)W_{j,g}^*.
\tag{7.5}
$$


For a Clifford extraction, this follows by writing $U_jW_gU_j^*$ as a retained Pauli times an environment Pauli, including its actual scalar phase. The phase disappears in conjugation.

Average a joint Choi block by conjugation with


$$
\overline{W_g}_R\otimes W_{i,g}\otimes W_{j,g}.
\tag{7.6}
$$


This construction uses conjugation on the already flag-dephased algebra. It does not require the direct sum of arbitrarily phased branch operators to be a genuine linear representation. On each fixed flag block, the scalar Pauli phases cancel, so the conjugations form the required finite group action. The average preserves positivity and output-exchange symmetry. Averaging an entire extension cannot increase its distance to the covariant target, by convexity and unitary invariance of the diamond norm.

A separate sufficiency fact will be crucial. If $L\ge0$ is **any** operator in one joint flag block and $m=\operatorname{Tr}L$, then its average $\mathcal T_{ij}(L)$ satisfies


$$
\operatorname{Tr}_{B_iB_j'}\mathcal T_{ij}(L)=m\tau_R.
\tag{7.7}
$$


Indeed, tracing the outputs reduces (7.6) to the full irreducible Weyl or Pauli average on $R$, which sends an operator $X$ to $\operatorname{Tr}(X)I_R/D$. Thus positive joint blocks whose masses sum to one become the Choi operator of a genuine trace-preserving joint channel after this finite average. Positivity and Bell overlaps alone would not imply trace preservation; equation (7.7) supplies the missing condition.

### 7.4 An exact diamond formula from Pauli-error mixtures

Let $P_j$ be the support projection of $J_{\Phi_j}$. Its rank is $D/\dim B_j$, and


$$
J_{\Phi_j}=\frac{P_j}{D/\dim B_j}.
\tag{7.8}
$$


For an averaged marginal channel, denote its $j$-th Choi block by $J_j$, its block mass by $m_j=\operatorname{Tr}J_j$, and its correct Bell mass by $a_j=\operatorname{Tr}(P_jJ_j)$.

**Lemma 7.2.** Every averaged marginal admits a decomposition


$$
\mathcal N=\sum_{j,\alpha}b_{j\alpha}\Lambda_{j\alpha},
\qquad b_{j\alpha}\ge0,
\quad\sum_{j,\alpha}b_{j\alpha}=1,
\tag{7.9}
$$


where $\Lambda_{j\alpha}$ is the CPTP map $\Phi_j$, followed by an output Weyl or Pauli error $\alpha$ and embedded in flag $j$. The zero error satisfies $\Lambda_{j0}=\Phi_j$ in that flag, $a_j=b_{j0}$, and $m_j=\sum_\alpha b_{j\alpha}$. Consequently,


$$
\frac12\|\mathcal F_p-\mathcal N\|_\diamond
=1-\sum_j\min(p_j,a_j).
\tag{7.10}
$$


**Proof.** In branch $j$'s coordinate frame, the covariance average acts as the full Weyl or Pauli average on the retained reference-output pairs and as the full average on the discarded reference. The latter makes the discarded reference maximally mixed and removes its correlations. The former makes the retained reference-output state diagonal in its generalized Bell basis. Therefore


$$
J_j=\sum_\alpha b_{j\alpha}
(\operatorname{id}_R\otimes\operatorname{Ad}_{W_{j,\alpha}})
J_{\Phi_j}
$$


with nonnegative coefficients. Injectivity of the Choi correspondence gives (7.9). Each summand is an actual CPTP map into the fixed flagged output, so no unknown channel norm remains.

For every reference-assisted input state, the triangle inequality gives


$$
\|\mathcal F_p-\mathcal N\|_\diamond
\le\sum_j|p_j-a_j|+\sum_{j,\alpha\ne0}b_{j\alpha}
=2\left[1-\sum_j\min(p_j,a_j)\right].
$$


For the maximally entangled test input, different flag blocks and different retained Bell sectors are orthogonal. The trace norm of the Choi difference is exactly the same right-hand side. This supplies the matching lower bound and proves (7.10) for the full diamond norm, including arbitrary external reference systems. $\square$

The proof uses only a finite error-channel mixture and a matching probe. It does not assume that an arbitrary Choi lower bound is a diamond equality.

## 8. Overlap geometry of the two Bell projections

In joint flag block $(i,j)$, use the **same full input reference** $R$ and two different physical receivers. Write $P=P_i\otimes I_{B_j'}$ and $Q=I_{B_i}\otimes P_j$, with the factors placed in their natural order. Their overlap controls how much correct quantum information can simultaneously reach the two receivers.

### 8.1 Coordinate subsets

**Lemma 8.1.** For coordinate subsets $S,T\subseteq I$, put $c_{ST}=d_{S\cap T}^{-1}$. For all $u,v\ge0$,


$$
\lambda_{\max}(uP+vQ)
=\frac{u+v+\sqrt{(u-v)^2+4c_{ST}^2uv}}2.
\tag{8.1}
$$


**Proof.** The exclusive-coordinate Bell projectors on $S\setminus T$ and $T\setminus S$ commute with both $P,Q$. On their simultaneous eigenvalue-one sector, the problem reduces to the common subsystem $C=S\cap T$, of dimension $d_C$. On the other sectors the largest eigenvalue is at most $u$, $v$, or zero, which are all bounded by the right side of (8.1).

Suppose $C\ne\varnothing$, and put $d=d_C$. For an orthonormal basis ${|a\rangle}_{a=1}^d$, define


$$
e_a=|\Phi\rangle_{R_CB_C}|a\rangle_{B_C'},
\qquad
f_a=|\Phi\rangle_{R_CB_C'}|a\rangle_{B_C}.
$$


Direct contraction gives


$$
\langle e_a,e_b\rangle=\langle f_a,f_b\rangle=\delta_{ab},
\quad\langle e_a,f_b\rangle=\frac{\delta_{ab}}d,
\quad Pf_a=d^{-1}e_a,
\quad Qe_a=d^{-1}f_a.
$$


The spaces $\operatorname{span}\{e_a,f_a\}$ are mutually orthogonal two-dimensional principal-angle planes. On each plane the two rank-one projections have overlap cosine $c=1/d$; the rest of the space is killed by both common-subsystem projections. The nonzero eigenvalues of $uP+vQ$ solve


$$
\lambda^2-(u+v)\lambda+(1-c^2)uv=0,
$$


giving (8.1). If $C=\varnothing$, the two projections commute and have a common vector, namely the product of the exclusive Bell states. Their maximum is $u+v$, again equal to (8.1) with $c=1$. $\square$

This calculation is a subsystem version of the weighted two-receiver cloning geometry [Hashagen17]. The following lemma identifies the different geometry created by noncommuting Clifford factors.

### 8.2 Clifford factors and cross symplectic rank

For Clifford branches define


$$
r_{ij}=\operatorname{rank}_{\mathbb F_\ell}
\bigl(\omega|_{V_i\times V_j}\bigr),
\qquad
\mu_{ij}=\ell^{-r_{ij}},
\qquad c_{ij}=\sqrt{\mu_{ij}}.
\tag{8.2}
$$


The rank is symmetric in $i,j$, since the two pairing matrices are negatives of transposes. On the diagonal, $r_{jj}=2k_j$, so $c_{jj}=\ell^{-k_j}$.

**Lemma 8.2.** The nonzero eigenvalues of $PQP$ are all $\mu_{ij}$. In particular $\|PQ\|=c_{ij}$, and (8.1) holds with $c_{ij}$ in place of the coordinate-overlap coefficient.

**Proof.** Fix the actual Clifford frames, including their Pauli phases. The Bell support projector for branch $i$ is the average of a commuting stabilizer group


$$
G_i(v)=\overline{W_i(v)}_R\otimes\widetilde W_i(v)_{B_i},
\qquad v\in V_i.
$$


Here the input and output Paulis are obtained by transporting the canonical Bell stabilizers through the fixed Clifford frame. Thus these operators form a genuine commuting representation of the additive labels in $V_i$. This prescription is relevant for qubits: multiplying arbitrary Hermitian Pauli representatives while dropping signs would not define the required stabilizer projector. The analogous group $G_j(w)$ acts on its own output and on the same reference.

Only the reference contributes to the cross commutation phase. It is the phase determined by $-\omega(v,w)$. Let


$$
K=V_j\cap V_i^\perp,
\qquad \dim K=2k_j-r_{ij}.
$$


If $w\notin K$, some $i$-stabilizer has a nontrivial commutation phase with $G_j(w)$. Since $P$ projects onto its eigenvalue-one space, $PG_j(w)P=0$. If $w\in K$, the operators commute. Therefore


$$
PQP=\ell^{-2k_j}\sum_{w\in K}PG_j(w)
=\ell^{-r_{ij}}PR_K,
\qquad
R_K=\ell^{-\dim K}\sum_{w\in K}G_j(w).
\tag{8.3}
$$


The operator $R_K$ is a projection commuting with $P$.

The projection $PR_K$ is nonzero. Indeed, expand its trace as the average of the traces of $G_i(v)G_j(w)$. A nonzero $v$ has a nonidentity Pauli on output $i$, and a nonzero $w$ has one on output $j$. These output systems are distinct and the frame maps are injective. Consequently the product can be scalar identity only for $v=w=0$; all other terms have zero trace. The identity term has positive trace. This also excludes an unnoticed negative-identity stabilizer conflict.

Equation (8.3) proves the eigenvalue assertion. When $r_{ij}=0$, $P,Q$ commute and have a common vector. Otherwise choose a unit vector $e\in\operatorname{ran}(PR_K)$, set $c=\sqrt{\mu_{ij}}$, and define $f=Qe/c$. Then


$$
\|f\|=1,
\quad\langle e,f\rangle=c,
\quad Pf=ce,
\quad Qe=cf.
\tag{8.4}
$$


This gives a principal-angle plane with cosine $c$. All other principal angles have cosine $c$ or zero by (8.3); their weighted eigenvalues cannot exceed the larger root in (8.1). The plane in (8.4) attains it. $\square$

The proof uses stabilizer algebra in the standard sense [AudenaertPlenio05], but the relevant invariant is the **rank of the cross symplectic pairing**, not the dimension of $V_i\cap V_j$. The latter controls receiver reconstruction in Part I; it answers a different question. For coordinate factors the cross rank is twice the number of shared prime-dimensional coordinates. General Clifford factors can have odd cross rank, producing $c=\ell^{-1/2}$, for example. Replacing the shared reference by two independent references would incorrectly erase this obstruction.

## 9. An exact rational SOCP and its physical realization

### 9.1 Dual formula

For $0 < c\le1$, define


$$
g_c(u,v)=\frac{u+v+\sqrt{(u-v)^2+4c^2uv}}4,
\qquad u,v\ge0.
\tag{9.1}
$$


Use $c_{ST}=d_{S\cap T}^{-1}$ in the coordinate model and (8.2) in the Clifford model.

**Theorem 9.1.** In either model,


$$
\boxed{
\eta(p)=\max_{0\le y_j\le1}
\left\{\sum_jp_jy_j-\max_{i,j}g_{c_{ij}}(y_i,y_j)\right\}.}
\tag{9.2}
$$


Both the original channel minimum and this maximum are attained.

**Proof.** Let $\mathcal A$ be the set of correct Bell-mass vectors $a$ of averaged symmetric broadcast extensions. It is compact and convex. For $y\ge0$, its support function is


$$
H(y)=\max_{a\in\mathcal A}\sum_jy_ja_j
=\frac12\max_{i,j}\lambda_{\max}(y_iP+y_jQ)
=\max_{i,j}g_{c_{ij}}(y_i,y_j).
\tag{9.3}
$$


For the first equality on the second line, distribute the total unit mass among joint flag blocks. Every block state has weighted acceptance at most its top eigenvalue. Conversely, choose a maximizing state in a maximizing block, apply the finite average (7.6), and average the two output orders. Equation (7.7) makes the result a valid TP symmetric extension, and the two accepted masses have the indicated average. Thus the spectral upper bound is physically attainable, not merely a relaxation of the Choi constraints.

For every $a$,


$$
1-\sum_j\min(p_j,a_j)
=\sum_j(p_j-a_j)_+
=\max_{0\le y\le1}(p-a)\cdot y.
$$


The finite-dimensional compact convex minimax theorem exchanges the minimum over $\mathcal A$ and maximum over the cube. Equations (7.10) and (9.3) give (9.2). Continuity and compactness give attainment. $\square$

### 9.2 Rational matrices, including odd Clifford cross rank

The square root $c=\sqrt\mu$ need not be rational. Nevertheless all conic coefficients can be rational. For $0 < \mu < 1$, set


$$
G_\mu=\begin{pmatrix}1&\mu\\\mu&\mu\end{pmatrix},
\quad
A_\mu=\begin{pmatrix}1&\mu\\\mu&\mu^2\end{pmatrix},
\quad
B_\mu=\mu\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\tag{9.4}
$$


Then


$$
t\ge g_{\sqrt\mu}(u,v)
\quad\Longleftrightarrow\quad
2tG_\mu-uA_\mu-vB_\mu\succeq0.
\tag{9.5}
$$


To verify this equivalence, take the two columns $E=[e,cf]$ from (8.4). They satisfy $E^*E=G_\mu$, $E^*PE=A_\mu$, and $E^*QE=B_\mu$. Since $\det G_\mu=\mu(1-\mu)>0$, the columns are a basis of the principal-angle plane. Congruence therefore translates the operator bound $uP+vQ\preceq2tI$ on this plane exactly into (9.5). The plane attains the largest eigenvalue. When $\mu=1$, use instead the scalar condition $2t\ge u+v$.

Thus (9.2) is the maximization of $p\cdot y-t$, with $0\le y\le1$, under these order-two PSD or scalar inequalities. A real symmetric matrix $\left(\begin{smallmatrix}a&b\\b&d\end{smallmatrix}\right)$ is PSD exactly when


$$
\|(2b,a-d)\|_2\le a+d,
$$


so this is a second-order-cone program. In the coordinate model $\mu=d_{S\cap T}^{-2}$; in the Clifford model $\mu=\ell^{-r_{ij}}$. Both are rational. Rational input data do not imply a rational optimal value or a rational optimizer, but no uncertified approximation of the cone coefficients is necessary.

### 9.3 Constructive primal and the TP lift

Choose an ordering of the flags and use unordered pairs $i\le j$. For $\mu_{ij} < 1$, introduce a real symmetric $2\times2$ variable $X_{ij}\succeq0$, and define


$$
m_{ij}=\operatorname{Tr}(G_{\mu_{ij}}X_{ij}),
\quad l_{ij}=\operatorname{Tr}(A_{\mu_{ij}}X_{ij}),
\quad r_{ij}'=\operatorname{Tr}(B_{\mu_{ij}}X_{ij}).
$$


The prime on $r_{ij}'$ distinguishes this right acceptance from the symplectic rank $r_{ij}$. If $\mu_{ij}=1$, use a scalar $w_{ij}\ge0$ and set $m_{ij}=l_{ij}=r_{ij}'=w_{ij}$. Put


$$
a_u=\frac12\sum_{i\le j}
\left(\mathbf1_{u=i}l_{ij}+\mathbf1_{u=j}r_{ij}'\right).
\tag{9.6}
$$


The exact primal is


$$
\begin{aligned}
\text{maximize }&\sum_u z_u,\\
&0\le z_u\le p_u,\qquad z_u\le a_u,\\
&\sum_{i\le j}m_{ij}=1,
\qquad X_{ij}\succeq0,\quad w_{ij}\ge0.
\end{aligned}
\tag{9.7}
$$


Its optimum is $1-\eta(p)$.

Every feasible point defines a physical channel. For $\mu < 1$, form the positive, possibly unnormalized block state $EX_{ij}E^*$. For $\mu=1$, use a common unit vector of the two projections with weight $w_{ij}$. Place it in joint flag block $(i,j)$, apply the finite covariance average, and then average it with its output-exchanged copy. Sum over all pairs. The resulting operator is positive, exchange invariant, and, by (7.7), has reference marginal $\tau_R$. It is therefore the normalized Choi operator of a TP symmetric broadcast channel. Formula (9.6) is exactly its marginal Bell-mass vector, including the diagonal case $i=j$.

For completeness, this compression loses no optimum. For every nonnegative $y$, the principal-angle plane already attains the full-space spectral maximum in (9.3). Hence the feasible vectors represented by (9.7) have the same nonnegative support function as the full quantum feasible set. Applying the same compact minimax argument to the clipped success functional gives the same optimum. We do not assert that every pair of Bell expectations of an arbitrary full-dimensional state is literally represented by a single principal-angle plane; reproducing the relevant nonnegative support function is the precise sufficiency statement.

The primal feasible set is compact: the total mass bounds every scalar block; for each matrix block $G_\mu$ is positive definite, so its mass bounds $X_{ij}$. The $z_u$ are bounded by $p_u$. Feasibility follows by choosing any one normalized block and $z=0$. An optimal compressed construction consequently exists. Complex compressed matrices are unnecessary: taking their real parts preserves all traces against the real matrices in (9.4) and preserves PSD as a real symmetric matrix.

### 9.4 Positive-support compression and exact certificates

Let $J=\{j:p_j>0\}$ and $m=|J|$. Replace every dual coordinate outside $J$ by zero. This leaves $p\cdot y$ unchanged and cannot increase $H(y)$, since $g_c$ is coordinatewise nondecreasing. A pair with one zero coordinate contributes $g_c(y,0)=y/2$; the corresponding positive flag's diagonal pair contributes


$$
g_{c_{jj}}(y_j,y_j)=\frac{1+c_{jj}}2y_j\ge\frac12y_j.
$$


Pairs with two zero coordinates contribute zero. Therefore the maximum in (9.2) reduces exactly to pairs inside $J$.

The reduced problem has $m+1$ scalar dual variables and $m(m+1)/2$ constraints, each of order at most two. The primal using only these flags has the same support function, so a nearest channel exists that introduces no new flags. Its flag probabilities need not equal the original $p$. This is a conic-description-size statement in the explicitly listed positive support and exact coefficient bit lengths; it is not a bound on the size of a physical implementation or on an exponentially listed family of all masks.

For a Clifford library supplied by symplectic bases of its $m$ positive-support factors, form each cross-pairing matrix from those bases and the ambient symplectic matrix, and compute its rank by finite-field elimination. All pair ranks can be obtained in $O(m^2n^3)$ operations over $\mathbb F_\ell$. Since $0\le r_{ij}\le2n$, the rational overlap coefficients $\mu_{ij}=\ell^{-r_{ij}}$ and the entries in (9.4) have bit length $O(n\log\ell)$; the probability data retain their separately supplied bit lengths. These are bounds for constructing the exact conic description. They do not assert a strongly polynomial algorithm for solving it, an exact rational optimum, or a bounded-size physical circuit.

Finite rational certificates can be checked without trusting a floating-point optimizer. A rational $2\times2$ PSD claim is verified by its diagonal entries and determinant. Primal certificates additionally require mass normalization and the clipping inequalities in (9.7). Dual certificates require $0\le y\le1$ and every matrix or scalar constraint. Equal rational primal and dual objectives certify the exact value. When an optimum is algebraic, exact symbolic certificates or rigorous bounds are appropriate; an unqualified decimal output is not an exact certificate.

## 10. Prescribed flag probabilities give an exact transport problem

Suppose the repaired channel must preserve the calibration of the classical flag on **every** input:


$$
\operatorname{Tr}(\Pi_j\mathcal N(\rho))=p_j
\quad\text{for every density matrix }\rho,
\tag{10.1}
$$


where $\Pi_j$ projects onto output block $j$. Let $\eta_{\mathrm{flag}}(p)$ be the minimum in (7.3) under (10.1). This remains optimization over arbitrary antidegradable CPTP channels. It does not constrain the conditional quantum channel within a flag.

**Theorem 10.1.** In both models,


$$
\boxed{
\eta_{\mathrm{flag}}(p)
=\min_{\gamma\in\operatorname{Couplings}(p,p)}
\frac12\sum_{i,j}\gamma_{ij}(1-c_{ij}).}
\tag{10.2}
$$


The coupling can be chosen symmetric. Equivalently,


$$
\eta_{\mathrm{flag}}(p)
=\max_{z\in\mathbb R^{\mathcal J}}2\sum_i p_i z_i,
\qquad z_i+z_j\le\frac{1-c_{ij}}2\quad\text{for all }i,j.
\tag{10.3}
$$


The diagonal constraints are included, and the potentials $z_i$ are unrestricted real numbers.

**Proof.** Covariance averaging preserves (10.1). For an averaged candidate, its flag masses are $p_j$, so $a_j\le p_j$ and (7.10) becomes $1-\sum_j a_j$. In a symmetric broadcast extension, the joint flag probabilities on the maximally mixed input form a symmetric coupling $\gamma$ of $p$ with itself. On a block of mass $\gamma_{ij}$, the average of the two accepted Bell masses is bounded by


$$
\frac{\gamma_{ij}}2\lambda_{\max}(P+Q)
=\frac{1+c_{ij}}2\gamma_{ij}.
$$


This proves the lower bound in (10.2).

For attainability, take a symmetric coupling. On each pair use a normalized maximal-eigenvalue state of $P+Q$, apply the finite covariance average, and symmetrize the two output orders. In a nontrivial principal-angle plane the state proportional to $e+f$ has equal acceptance $(1+c_{ij})/2$ at the two outputs; for $c_{ij}=1$, use a common vector. Weight the resulting blocks by the coupling masses. The construction in Section 9 gives a TP symmetric extension. Moreover each joint block has reference marginal its mass times $\tau_R$, so the branch probabilities equal the prescribed masses on every input. Its marginal satisfies (10.1), and (7.10) gives precisely the transport cost.

The cost is symmetric. Replacing any coupling by its transpose average preserves the marginals and cost. Ordinary finite transport duality gives two potentials $u_i,v_j$ with $u_i+v_j\le(1-c_{ij})/2$. Averaging this feasible pair with its transpose and setting $z=(u+v)/2$ gives (10.3) with the same objective. Conversely, a one-potential solution supplies a feasible two-potential solution. $\square$

Thus $\eta(p)\le\eta_{\mathrm{flag}}(p)$, but equality need not hold. The fixed marginals in (10.2) are the explicit physical calibration requirement (10.1). They must not be inserted into the unrelated receiver-postprocessing LP of Part I, whose output flags are free.

## 11. Sharp comparison with family-preserving antidegradable repair

### 11.1 Coordinate erasures

For coordinate laws, write $p^c_S=p_{I\setminus S}$ and


$$
D_-(p)=\max_{U\text{ upward closed}}[p(U)-p^c(U)].
\tag{11.1}
$$


The finite matching and family-repair theorem of Part I, applied in the opposite direction, gives the closest antidegradable erasure law at TV distance $D_-/2$. In contrast, unrestricted repair satisfies


$$
\boxed{
\left(1-\frac1{d_{\min}}\right)\frac{D_-}2
\le\eta(p)\le
\left(1-\frac1{d_I}\right)\frac{D_-}2.}
\tag{11.2}
$$


Both constants are sharp for the specified fixed coordinate dimensions.

**Lower bound.** Choose an upward set $U$ attaining $D_-$, put $\kappa=d_{\min}^{-1}$, $c_0=(1+\kappa)/2$, and define


$$
f_S=\mathbf1_U(S)-\mathbf1_U(S^c),
\qquad y_S=c_0+\frac{1-\kappa}2f_S.
$$


Then $\kappa\le y_S\le1$ and $p\cdot y=c_0+(1-\kappa)D_-/2$. If $S\cap T=\varnothing$, upward closure and $T\subseteq S^c$, $S\subseteq T^c$ give $f_S+f_T\le0$, hence $g_1(y_S,y_T)\le c_0$. Otherwise $c_{ST}\le\kappa$, and monotonicity gives $g_{c_{ST}}(y_S,y_T)\le g_\kappa(1,1)=c_0$. The dual (9.2) proves the lower bound.

**Upper bound.** A maximum symmetric self-subcoupling of $p$, supported on disjoint subset pairs, has mass $1-D_-$. Let its marginal be $a\le p$ and put $b=p-a$, of total mass $D_-$. Send each disjoint pair to the two receivers exactly. For residual mass $b_S$, use a symmetric two-output cloner of the composite $d_S$-dimensional subsystem, with both flags $S$. The principal-angle construction gives accepted probability $(1+1/d_S)/2$ at each receiver. The resulting antidegradable marginal preserves the flag law $p$ and has exact distance


$$
\frac12\sum_S b_S(1-d_S^{-1})
\le\left(1-d_I^{-1}\right)\frac{D_-}2.
\tag{11.3}
$$


It need not minimize the unrestricted or calibrated distance; cross-flag cloning can improve it.

For sharpness and later use, an ordinary $d$-dimensional erasure channel with retention $s$ has


$$
\eta_d(s)=(2s-1)_+\frac{d-1}{2d}.
\tag{11.4}
$$


For $s>1/2$, a dual certificate assigns weight one to the retained flag and $1/d$ to the erased flag. Its support value is $(1+1/d)/2$. A matching construction mixes the threshold erasure channel, with weight $2(1-s)$, and a symmetric $d$-dimensional cloning marginal, with weight $2s-1$. For $s\le1/2$, the erasure channel is itself antidegradable. Applying (11.4) to the entire input as one block attains the upper coefficient in (11.2). Applying it only to a minimum-dimensional coordinate, while always discarding the other coordinates, attains the lower coefficient. The ordinary erasure and cloning ingredients are special cases to be compared with the existing distance and cloning literature, not independent claims of priority.

### 11.2 Complement-closed Clifford factor libraries

For this subsection assume the distinct-factor, complement-compatible library of Part I: it is indexed by distinct nondegenerate $V\subseteq\mathsf W$, is closed under $V\mapsto V^\perp$, contains $0,\mathsf W$, and its paired frames identify the complementary branch channels. Put


$$
D_-(p)=\max_{U\text{ upward closed}}[p(U)-p^c(U)],
\qquad p^c_V=p_{V^\perp}.
$$


Then


$$
\boxed{
(1-\ell^{-1/2})\frac{D_-}2
\le\eta(p)\le
(1-\ell^{-n})\frac{D_-}2.}
\tag{11.5}
$$


For every fixed prime $\ell$ and $n\ge2$, both constants are attained in this class. The lower coefficient remains valid but is not sharp for $n=1$.

**Proof.** The lower-bound argument above applies with $f_V=\mathbf1_U(V)-\mathbf1_U(V^\perp)$ and $\kappa=\ell^{-1/2}$. If the cross rank is zero, then $V,Z$ are symplectically orthogonal, so $Z\subseteq V^\perp$, $V\subseteq Z^\perp$, and $f_V+f_Z\le0$. If the cross rank is positive, it is at least one, and $c_{VZ}\le\ell^{-1/2}$. These are exactly the two estimates required in the proof of (11.2).

For the upper bound use a maximal symmetric self-subcoupling supported on orthogonal factor pairs, of mass $1-D_-$. Such a pair can be delivered jointly without error. Its two input matrix algebras commute and are nondegenerate factors; their multiplication map embeds their tensor product as a matrix factor of the input. Equivalently, concatenate their orthogonal symplectic frames and extend them to a full frame. On each residual factor $V$, clone its $\ell^{k_V}$-dimensional subsystem symmetrically. This gives distance


$$
\frac12\sum_V b_V(1-\ell^{-k_V})
\le(1-\ell^{-n})D_-/2.
$$


For lower sharpness take the two-qudit factors


$$
V=\operatorname{span}\{X_1,Z_1\},
\qquad Z=\operatorname{span}\{X_1X_2,Z_2\},
$$


with probabilities $1/2,1/2$. Their cross rank is one, their diagonal ranks are two, and no positive-mass pair is orthogonal. Hence $D_-=1$. Dual weights one on these two flags give $H=(1+\ell^{-1/2})/2$, attained by the symmetric principal-angle state in their cross block. Thus $\eta=(1-\ell^{-1/2})/2$. For $n>2$, keep these same small factors and discard all extra qudits in both positive branches. This preserves the ranks and the equality. It is different from the embedding used to establish sharpness of the degradable stability coefficient in Part I.

The all-or-nothing law on $0,\mathsf W$ is an ordinary erasure channel of dimension $\ell^n$; (11.4) gives upper sharpness. When $n=1$, the only nondegenerate factors are $0,\mathsf W$, so cross rank one cannot occur. In that case the exact coefficient is $1-\ell^{-1}$ multiplying $D_-/2$, rather than the smaller lower coefficient displayed in (11.5). $\square$

## 12. A complete three-qubit phase diagram and exact diagnostics

Take three qubits and only the two positive coordinate masks


$$
A=\{1,2\},\qquad B=\{2,3\},\qquad p_A=r,\quad p_B=1-r.
$$


Interchanging qubits 1 and 3 interchanges the two flags, so assume $1/2\le r\le1$. All positive modes contain qubit 2; the disjoint self-subcoupling has zero mass, and $D_-=1$. The nearest antidegradable erasure-family member is consequently at half-diamond distance $1/2$. Here


$$
c_{AA}=c_{BB}=\frac14,\qquad c_{AB}=\frac12.
$$


### 12.1 The exact unrestricted value

**Theorem 12.1.** The unrestricted distance is


$$
\eta(r)=
\begin{cases}
\dfrac14,&\dfrac12\le r\le\dfrac58,\\[4pt]
\dfrac{4r+1-2\sqrt{6(1-r)(2r-1)}}8,
&\dfrac58\le r\le\dfrac57,\\[6pt]
\dfrac{3r}8,&\dfrac57\le r\le1.
\end{cases}
\tag{12.1}
$$


**Proof of the dual optimization.** Positive-support compression leaves two dual weights $u,v$. The objective is


$$
ru+(1-r)v-max\{5u/8,5v/8,g_{1/2}(u,v)\}.
$$


The maximum term is symmetric in $u,v$. If $u < v$, exchanging them increases or preserves the linear term by $(2r-1)(v-u)\ge0$. Thus an optimum may have $u\ge v$. The feasible choice $u=v=1$ gives value $1/4>0$. Homogeneity implies that any positive optimum with $u < 1$ improves when scaled until $u=1$. Therefore it suffices to maximize, over $0\le x\le1$,


$$
\phi_r(x)=r+(1-r)x-\max\{5/8,g(x)\},
\qquad
g(x)=\frac{1+x+\sqrt{x^2-x+1}}4.
\tag{12.2}
$$


The unique crossing $g(x)=5/8$ is $x_0=5/8$. The objective is nondecreasing up to $x_0$, and thereafter its derivative is $1-r-g'(x)$, where


$$
g'(x)=\frac14+\frac{2x-1}{8\sqrt{x^2-x+1}},
\qquad
g''(x)=\frac3{16(x^2-x+1)^{3/2}}>0.
$$


At the two ends, $g'(x_0)=2/7$ and $g'(1)=3/8$. If $r\le5/8$, the maximum is at $x=1$. If $r\ge5/7$, it is at $x=x_0$. Between these values it is at the unique solution of $g'(x)=1-r$. With $k=3-4r$, this solution is


$$
x_* =\frac12+\frac{\sqrt3\,k}{2\sqrt{1-k^2}}.
$$


Substitution gives the middle expression of (12.1), using $1-k^2=8(1-r)(2r-1)$. The formulas coincide at both junctions. This proves the dual values; explicit attaining channels follow below. $\square$

### 12.2 Attaining channels in all three regimes

In the cross block let $e,f$ be the unit principal-angle vectors with $\langle e,f\rangle=1/2$. For $h\ge0$, the normalized state proportional to $e+hf$ has left and right accepted probabilities


$$
U(h)=\frac{(1+h/2)^2}{1+h+h^2},
\qquad
V(h)=\frac{(h+1/2)^2}{1+h+h^2}.
\tag{12.3}
$$


In the **scaled rational basis** $E=[e,(1/2)f]$ of Section 9 its matrix is


$$
X_{AB}(h)=\frac1{1+h+h^2}
\begin{pmatrix}1&2h\\2h&4h^2\end{pmatrix}.
\tag{12.4}
$$


Its mass is one. After covariance and output-swap averaging, the marginal flags have probabilities $1/2,1/2$, and their correct Bell masses are $U(h)/2,V(h)/2$.

On the plateau take only this cross block with $h=1$. Both correct masses are $3/8$, at most their target probabilities for $r\le5/8$. Success is $3/4$, and the matching dual certificate is $(y_A,y_B,t)=(1,1,3/4)$.

On the middle branch take only the cross block with


$$
h=\frac{\sqrt{6(1-r)/(2r-1)}-1}{2},
\qquad \frac12\le h\le1.
\tag{12.5}
$$


Then $V(h)/2=1-r$, while $U(h)/2\le r$. The exact error is $r-U(h)/2$. A matching dual is


$$
y_A=1,\qquad
y_B=\frac{h(h+2)}{2h+1},\qquad
t=\frac12+\frac h4.
\tag{12.6}
$$


The cross state is a maximal eigenvector of $P+y_BQ$, with eigenvalue $2t=1+h/2$. Thus the primal equality is exact and does not rest on numerical stationarity.

On the linear branch put $w=7(1-r)/2$. Use cross mass $w$ with $h=1/2$, where $(U,V)=(25/28,4/7)$. Use the remaining mass $1-w$ in the same-flag block $(A,A)$, with a symmetric cloner of the four-dimensional subsystem $A$. In the scaled bases the matrices are


$$
X_{AB}=\frac{4w}7\begin{pmatrix}1&1\\1&1\end{pmatrix},
\qquad
X_{AA}=\frac{2(1-w)}5\begin{pmatrix}1&4\\4&16\end{pmatrix}.
\tag{12.7}
$$


Their combined correct masses are


$$
a_B=\frac w2\frac47=1-r,
\qquad
a_A=(1-w)\frac58+\frac w2\frac{25}{28}=\frac{5r}8.
$$


The error is $3r/8$, with dual $(y_A,y_B,t)=(1,5/8,5/8)$. The constructions agree at the endpoints. Their TP and antidegradability follow from the proved lift in Section 9, including the shared full input reference.

### 12.3 Exact rational diagnostics

An interior middle-branch certificate has


$$
h=\frac23,
\quad r=\frac{103}{152},
\quad X_{AB}=\frac1{19}\begin{pmatrix}9&12\\12&16\end{pmatrix},
\quad z_A=\frac8{19},\quad z_B=\frac{49}{152},
$$



$$
y_A=1,\quad y_B=\frac{16}{21},\quad t=\frac23,
\qquad \eta=\frac{39}{152}.
\tag{12.8}
$$


All matrix entries, coefficients, clipping inequalities, and primal-dual objective values are rational. In particular $\operatorname{Tr}(G_{1/4}X_{AB})=1$, and its two accepted probabilities before output averaging are $16/19$ and $49/76$. The matrix has determinant zero and nonnegative diagonal entries. The active cross dual matrix also has determinant zero; the two diagonal pair constraints are satisfied. This is an exact finite certificate of one interior point, while Theorem 12.1 supplies the proof for the continuum.

Useful exact boundary checks are


$$
\eta(1/2)=\eta(5/8)=1/4,
\qquad \eta(5/7)=15/56,
\qquad \eta(4/5)=3/10,
\qquad \eta(1)=3/8.
$$


These are algebraic diagnostics of the displayed formulas, not statements about an unreported numerical computation.

### 12.4 The exact price of keeping the flag calibration

For this pair the transport costs are $3/8$ on the diagonal and $1/4$ off the diagonal. A symmetric coupling is specified by $\gamma_{AB}=\gamma_{BA}=s$, with $0\le s\le1-r$. Its cost is $3/8-s/4$, minimized at $s=1-r$. Hence


$$
\eta_{\mathrm{flag}}(r)=\frac18+\frac r4.
\tag{12.9}
$$


Comparison with (12.1) gives strict inequality $\eta(r) < \eta_{\mathrm{flag}}(r)$ for every $1/2 < r < 1$, with equality at the endpoints. For example, at $r=3/5$, the unrestricted, calibrated, and erasure-family distances are respectively


$$
\frac14,\qquad\frac{11}{40},\qquad\frac12.
$$


The optimal free-flag construction has marginal flags $(1/2,1/2)$ on the plateau and middle branches. On the linear branch they are $((7r-3)/4,7(1-r)/4)$. It introduces no new modes but usually changes their probabilities. A comparison that fixes flags without saying so would therefore compute a different optimization problem.

## 13. Scope, known tools, and distinctions between the two repair questions

The results concern finite input-independent flagged extraction channels. In the coordinate model retained coordinates are noiseless before repair. In the Clifford model every branch is an exact factor extraction in its fixed Clifford frame. The unrestricted antidegradable comparison channels are more general, but the target family itself is not an arbitrary noisy or non-Clifford channel family. The proofs permit arbitrary input entanglement and arbitrary reference systems, and the infima range over all CPTP candidates with the stated fixed input and output spaces.

Several established ingredients are used explicitly: channel compatibility and symmetric extensions [HeinosaariMiyadera17, Haapasalo19], weighted quantum cloning geometry [Hashagen17], finite stabilizer algebra [AudenaertPlenio05], and quantum channel comparison [Jencova21]. Finite Weyl averaging, two-projection spectral decomposition, elementary conic duality, and finite transport duality are not presented as new mathematical tools. The substantive statements here are the exact geometry and constructive optimization for the specified complete target families, including noncommuting factor libraries, together with the sharp comparisons and calibrated-versus-free separation. The comparison with prior frameworks and the limits of available source evidence are stated in Appendix C.

The original approximate-degradability converse discussed by [Sutter17] must remain distinct from the antidegradable problem. In fact, if an arbitrary channel satisfies $\|\mathcal N-\mathcal D\mathcal N^c\|_\diamond\le\varepsilon$, then


$$
\frac12(\mathcal N+\mathcal D\mathcal N^c)
$$


has a symmetric broadcast extension obtained from a dilation and output-exchange averaging. It is an antidegradable channel at full diamond distance at most $\varepsilon/2$ from $\mathcal N$. This elementary construction is not a new general converse. It also does not prove the corresponding claim for degradable channels, whose set does not have the same convex symmetric-extension description.

Accordingly, Part I's constructive degradable repair is explicitly a nearest-member statement inside a complement-closed extraction family, with its proved comparison to the approximation error. Part II's exact distance permits all antidegradable CPTP channels. Taking complementary channels does not preserve diamond distance, so neither statement can be converted into an unrestricted nearest-degradable formula by a relabeling.

Finally, these are finite one-use channel results. They do not by themselves establish a quantum-capacity formula, an optimal encoder, a temporal-memory theorem, or an asymptotic coding exponent. The conic description is small relative to an explicitly listed positive support; it is not an assertion that an exponentially large unknown pattern law can be learned from a few marginals. The explicit examples show why receiver simulation, family-preserving repair, unrestricted repair, and calibrated repair require separate definitions and separate certificates.

## Appendix A. Relationship to the earlier coordinate results

The coordinate conclusions of the earlier manuscript [Original] remain valid with their stated hypotheses. The table locates their complete proofs here. A broader factor-library statement does not remove a coordinate theorem’s assumptions or turn a family-distance equality into an unrestricted one.

| Original statement | Retained statement in this manuscript |
|---|---|
| Complemented erasure law | Section 2.3, including heterogeneous dimensions and zero masses |
| Exact arbitrary-receiver LP | Theorem 3.2 with coordinate coefficient (3.5); free target columns |
| Weyl averaging and all-reference attainment | Theorem 3.1 and proof of Theorem 3.2 |
| Exact LP dual | Corollary 3.3 |
| Finite inclusion subcoupling defect | Lemma 4.1 |
| Exact inclusion-order classification | Theorem 4.2 |
| Sharp quantum-error versus order-defect constants | Theorem 4.3, especially (4.3) and point-mass sharpness |
| Exact label-distance identity | Equation (2.5) |
| Nearest degradable erasure law D_+/2 | Theorem 5.1 with explicit symmetric covering coupling |
| Sharp dimension-independent inverse bound | Equation (5.4) and the one-coordinate sharpness proof |
| Nearest antidegradable erasure law D_-/2 | Theorem 5.1 by a probability-coordinate complement permutation |
| Calibration Lipschitz estimates | Proposition 5.3 |
| Free-column counterexample 3/4 versus 27/32 | Section 6.2 |
| Three-qubit correlated law with D_+=1/5 and δ=3/20 | Section 6.3 |
| Complexity and scope qualifications | Sections 9 and 13, together with the coordinate qualifications in Section 2.1 |

The coordinate LP, dual, zero-error order, and free-column example also appear in concurrent work [Concurrent]. Their proofs are included for completeness and as foundations of the repair results, without an exclusive originality claim. Current literature-access qualifications are stated in Appendix C.

## Appendix B. Reproducibility and the evidentiary level of computations

The universal theorems are supported by the proofs above. Accompanying programs provide finite, reproducible checks; they are not substitutes for those proofs, machine formalizations of them, or independent solutions of a generic quantum SDP.

The matrix program constructs Bell projectors from entries with one full reference and two physical outputs. It checks 420 weighted spectral problems, with largest matrix dimension 512, and constructs 24 actual symmetric broadcast Choi states, with largest dimension 864. It checks positivity, trace normalization, the maximally mixed reference marginal, equal receiver marginals, and a nonnegative Weyl-error decomposition. The maximum weighted-eigenvalue discrepancy was 1.11×10^{-15}; the maximum reference-marginal discrepancy was 1.11×10^{-16}; and the maximum discrepancy between direct Choi half trace distance and the acceptance formula was 6.66×10^{-16}. Tiny negative eigenvalues of order 10^{-16} are reported as floating-point residuals, not exact positivity certificates.

A separate program builds actual two- and three-qubit Clifford extraction Kraus operators and reinsertion channels from H, S, and CNOT gates. It checks 49 source/target pairs, including degenerate intersections of dimension one. Reconstruction-score discrepancies were at most 3.00×10^{-15}; the complete reconstructed Choi state and its predicted Pauli mixture differed entrywise by at most 3.61×10^{-16}. In 25 joint-output pairs, the cross ranks include 1 and 3; 75 weighted spectral checks have maximum discrepancy 2.22×10^{-15}. The full gate lists, Pauli labels, ranks, and spectra are retained in the result JSON.

A third calculation compares feasible mixtures of a 129-point grid of asymmetric-cloning atoms with a continuous reduced dual for 55 fixed-seed laws. The largest gap was 1.96×10^{-6}. Both sides use the manuscript's reduced formulas, and the primal is restricted to a finite grid. This is a useful optimization consistency test, not an independent all-channel SDP verification.

The standard-library Fraction checker verifies exact primal and dual certificates for the two two-qubit laws below. Flag order is ∅,{1},{2},{1,2}; all entries are half-diamond distances.

| Law p | η(p), all antidegradable CPTP maps | η_flag(p), prescribed flag law | g_-(p), erasure family |
|---|---:|---:|---:|
| (3/20,3/10,3/20,2/5) | 1/10 | 9/80 | 1/5 |
| (0,1/4,0,3/4) | 9/32 | 5/16 | 1/2 |

For the first row an unrestricted dual certificate is y=(1/2,1,1/2,1), t=3/4. A physical primal mixes joint flag pairs (∅,{1,2}), ({1},{2}), and ({1},{1,2}) with masses 3/10,3/10,2/5; the last pair clones its shared qubit symmetrically. The marginal flag law is (3/20,7/20,3/20,7/20), and correct masses are (3/20,3/10,3/20,3/10).

For the second row use a 7/8 mass on ({1},{1,2}) with cloning amplitudes 1:2 and a 1/8 mass on the full/full symmetric cloner. The cross-pair acceptance probabilities are 4/7 and 25/28. Correct masses are (0,1/4,0,15/32), and y=(0,5/8,0,1), t=5/8 is the matching unrestricted dual. For the fixed-flag optima, z=(-3,1,-1,3)/16 is a transport dual potential, checked against all ordered label pairs together with exact primal couplings. The family defects are independently evaluated by enumerating upward sets.

The checker establishes exact finite algebra and equality of certificate objectives. Interpreting those objectives as all-channel distances uses the proved reduction and lift. No numerical routine establishes global originality, the general theorem, or a Lean proof. Exact environment versions, commands, seeds, file hashes, and complete outputs are in REPRODUCTION.md, requirements.txt, code/, and results/.

## Appendix C. Literature comparison and access boundaries

The relation to [Sutter17] is an explicitly restricted inverse theorem for the extraction families of Section 2. That paper does not state the exact Clifford-library subproblem in our notation. Its general arbitrary-CPTP inverse question remains outside our conclusions. The 2026 correction [SutterCorrection26] is recorded; no capacity bound from the original paper or correction is used.

[Haapasalo19] provides general covariant joint-channel results, phase-space homomorphism criteria for complete positivity, constructive positive-kernel compatibility, and exact finite-dimensional examples. The comparisons here use its complete author manuscript. We do not distinguish our result by saying that earlier work lacks arbitrary CPTP attainability or covers only equal input/output spaces. The specific additional result here is elimination of the flagged extraction distance into rank-dependent two-dimensional cones, together with the free-flag reconstruction LP and family inverse theorem. The finite Weyl positive-kernel criterion in that source is indexed by the full phase space; our size bound is instead in the explicitly supplied positive flag support, after symplectic preprocessing.

Structural characterizations of individual non-adaptive Clifford channels are prior [YashinElovenkova25], including stabilizer Choi and Clifford dilation descriptions and a normal form built from preparations, discarding, identity, and complete dephasing. The present target is an arbitrary flagged mixture of factor extractions in possibly incompatible input frames, and the new assertions concern its quantitative reconstruction and unrestricted antidegradable approximation, not a new classification of Clifford channels.

Optimal local cloning tradeoffs, weighted Bell-operator spectra, and clone quality in diamond norm are prior [Fiurasek05, Kay09, Hashagen17]. Consequently the ordinary-erasure and same-factor cloning corollaries are checks of the framework, not stand-alone originality claims. General distance lower bounds to antidegradable sets [ShirokovBulinski19], channel compatibility/marginal correspondences [HaapasaloEtAl21, GirardEtAl21], and general algebra-valued compatibility [Kuramochi18] are also prior context. The proof supplies the exact metric optimization for this structured target family rather than claiming a new generic nearest-free-channel problem.

The current abstract of [Churilov26] describes exact classical reductions of finite-group random-unitary postprocessing and conditional-expectation distances. Its full text could not be retrieved in this session. Its model differs in the available abstract, but neither complete equivalence nor complete disjointness has been established. Likewise the current full texts of [AhmedSmith26] and [AlhejjiEtAl26] were unavailable for the present comparison; only their original indexed abstracts were available. No theorem here depends on an unverified statement from those texts. The accessible November preprint [CastroLandoltEtAl26] concerns encoded erasure recovery and asymptotic fidelity, a different feasible set and objective from this one-use, fixed-input distance problem.

The complete concurrent manuscript [Concurrent] covers common-coordinate simulation and substantial repeated-use and asymptotic extensions. Those results are not claimed as new here. The present manuscript develops the different factor-library and unrestricted-repair questions specified in Sections 1–2; the comparison does not establish global priority.

## References

[Sutter17] D. Sutter, V. B. Scholz, A. Winter, and R. Renner. *Approximate Degradable Quantum Channels*. IEEE Transactions on Information Theory 63(12), 7832–7844 (2017). [DOI:10.1109/TIT.2017.2754268](https://doi.org/10.1109/TIT.2017.2754268). Author version: [arXiv:1412.0980v3](https://arxiv.org/abs/1412.0980v3).

[SutterCorrection26] D. Sutter, V. B. Scholz, A. Winter, and R. Renner. *Corrections to “Approximate Degradable Quantum Channels”*. IEEE Transactions on Information Theory 72(4), 2602–2603 (2026). [DOI:10.1109/TIT.2025.3646986](https://doi.org/10.1109/TIT.2025.3646986). Primary metadata checked; no capacity result used.

[Jencova21] A. Jenčová. *A General Theory of Comparison of Quantum Channels (and Beyond)*. IEEE Transactions on Information Theory 67(6), 3945–3964 (2021). [DOI:10.1109/TIT.2021.3070120](https://doi.org/10.1109/TIT.2021.3070120). [arXiv:2002.04240v2](https://arxiv.org/abs/2002.04240v2).

[HeinosaariMiyadera17] T. Heinosaari and T. Miyadera. *Incompatibility of quantum channels*. Journal of Physics A: Mathematical and Theoretical 50, 135302 (2017). [DOI:10.1088/1751-8121/aa5f6b](https://doi.org/10.1088/1751-8121/aa5f6b). [arXiv:1608.01794](https://arxiv.org/abs/1608.01794).

[Haapasalo19] E. Haapasalo. *Compatibility of covariant quantum channels with emphasis on Weyl symmetry*. Annales Henri Poincaré 20, 3163–3195 (2019). [DOI:10.1007/s00023-019-00827-x](https://doi.org/10.1007/s00023-019-00827-x). [arXiv:1901.06113v1](https://arxiv.org/abs/1901.06113v1).

[AudenaertPlenio05] K. M. R. Audenaert and M. B. Plenio. *Entanglement on mixed stabilizer states: normal forms and reduction procedures*. New Journal of Physics 7, 170 (2005). [DOI:10.1088/1367-2630/7/1/170](https://doi.org/10.1088/1367-2630/7/1/170). [arXiv:quant-ph/0505036v2](https://arxiv.org/abs/quant-ph/0505036v2).

[Fiurasek05] J. Fiurášek, R. Filip, and N. J. Cerf. *Highly asymmetric quantum cloning in arbitrary dimension*. Quantum Information and Computation 5(7), 583–592 (2005). [Publisher PDF](https://www.rintonpress.com/xqic5/qic-5-7/583-592.pdf).

[Kay09] A. Kay, D. Kaszlikowski, and R. Ramanathan. *Optimal Cloning and Singlet Monogamy*. Physical Review Letters 103, 050501 (2009). [DOI:10.1103/PhysRevLett.103.050501](https://doi.org/10.1103/PhysRevLett.103.050501). [arXiv:0901.3626](https://arxiv.org/abs/0901.3626).

[Hashagen17] A.-L. Hashagen. *Universal asymmetric quantum cloning revisited*. Quantum Information and Computation 17(9–10), 747–778 (2017). [DOI:10.26421/QIC17.9-10-2](https://doi.org/10.26421/QIC17.9-10-2). [arXiv:1607.03723v2](https://arxiv.org/abs/1607.03723v2).

[FordFulkerson56] L. R. Ford Jr. and D. R. Fulkerson. *Maximal Flow Through a Network*. Canadian Journal of Mathematics 8, 399–404 (1956). [DOI:10.4153/CJM-1956-045-5](https://doi.org/10.4153/CJM-1956-045-5).

[ShirokovBulinski19] M. E. Shirokov and A. V. Bulinski. *Lower bounds on distances between a given quantum channel and certain classes of channels*. Journal of Mathematical Sciences 241(2), 237–244 (2019). [DOI:10.1007/s10958-019-04419-2](https://doi.org/10.1007/s10958-019-04419-2). Author version: [arXiv:1705.04223](https://arxiv.org/abs/1705.04223).

[HaapasaloEtAl21] E. Haapasalo, T. Kraft, N. Miklin, and R. Uola. *Quantum marginal problem and incompatibility*. Quantum 5, 476 (2021). [DOI:10.22331/q-2021-06-15-476](https://doi.org/10.22331/q-2021-06-15-476).

[GirardEtAl21] M. Girard, M. Plávala, and J. Sikora. *Jordan products of quantum channels and their compatibility*. Nature Communications 12, 2129 (2021). [DOI:10.1038/s41467-021-22275-0](https://doi.org/10.1038/s41467-021-22275-0). Author version: [arXiv:2009.03279](https://arxiv.org/abs/2009.03279).

[Kuramochi18] Y. Kuramochi. *Quantum incompatibility of channels with general outcome operator algebras*. Journal of Mathematical Physics 59, 042203 (2018). [arXiv:1708.00150v2](https://arxiv.org/abs/1708.00150v2).

[KianvashEtAl22] F. Kianvash, M. Fanizza, and V. Giovannetti. *Bounding the quantum capacity with flagged extensions*. Quantum 6, 647 (2022). [DOI:10.22331/q-2022-02-09-647](https://doi.org/10.22331/q-2022-02-09-647).

[SmithWu25] G. Smith and P. Wu. *Additivity of quantum capacities in simple non-degradable quantum channels*. IEEE Transactions on Information Theory 71(8) (2025). [DOI:10.1109/TIT.2025.3583936](https://doi.org/10.1109/TIT.2025.3583936). [arXiv:2409.03927v4](https://arxiv.org/abs/2409.03927v4).

[Churilov26] M. V. Churilov. *Maximal Classicalization of Finite-Group Quantum Reference-Frame Noise*. [arXiv:2607.12968](https://arxiv.org/abs/2607.12968) (2026). Indexed original abstract checked; full text unavailable in this continuation.

[AhmedSmith26] R. G. Ahmed and G. Smith. *Distributed Monogamy of Entanglement limits Quantum Channel Simulation*. [arXiv:2607.08591](https://arxiv.org/abs/2607.08591) (2026). Current full text unavailable in this continuation.

[AlhejjiEtAl26] M. A. Alhejji, N. Lordi, O. Baraskar, A. Shlosberg, and E. Knill. *Constraints on Recovering Quantum Information after Erasure*. [arXiv:2607.17319](https://arxiv.org/abs/2607.17319) (2026). Current full text unavailable in this continuation.

[CastroLandoltEtAl26] C. Castro-Landolt, R. G. Ahmed, and G. Smith. *Optimal fidelity over zero-capacity erasure channels*. [arXiv:2611.30902v1](https://arxiv.org/abs/2611.30902v1) (November 2026).

[YashinElovenkova25] V. I. Yashin and M. A. Elovenkova. *Characterization of non-adaptive Clifford channels*. Quantum Information Processing 24, 99 (2025). [DOI:10.1007/s11128-025-04682-0](https://doi.org/10.1007/s11128-025-04682-0). Author version: [arXiv:2311.06133v4](https://arxiv.org/abs/2311.06133v4).

[Original] *Exact Simulation and Degradable Repair of Correlated Quantum Erasure Channels*. Unpublished research manuscript, 28 November 2026; original title in Chinese. The coordinate results used here are reproduced with proofs in Sections 2–6.

[Concurrent] *Exact Postprocessing of Correlated Quantum Erasure Channels*. Concurrent unpublished research manuscript, November 2026. Contains the common-coordinate receiver LP, order criterion, and further repeated-use results; no external peer-review status is asserted.
