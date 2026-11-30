# Global completeness and physical ambiguity of polarimetric interferometric invariants

## Abstract

We examine global separation of station-calibration orbits in finite polarimetric interferometry. With invertible cross-visibilities and a complete array, triangular advariants reduce the calibration problem to simultaneous complex matrix congruence. On the locus where their real Pauli coordinates span Minkowski four-space, every positively normalized Gram fiber contains exactly four congruence orbits. Two deterministic component labels give a complete repair. A stronger ambiguity survives every even closed-loop matrix product: simultaneous reversal of all nonzero-baseline visibilities. We construct smooth compactly supported positive matrix skies with the same zero-baseline coherency that realize this ambiguity on an open set. For arbitrary finite nonredundant real sampling sets, a finite convolution window gives exact positive-sky interpolation. A rank-changing physical orbit limit rules out every global continuous orbit separator on the invertible-data domain. With an additional positive Hermitian anchor, whitening yields a complete finite continuous descriptor at every rank. These results preserve the established generic continuous dimension while specifying the limits of global sufficiency.

## 1. Observation model and relation to previous work

Polarimetric visibilities are complex two-by-two matrices. Independent station Jones matrices act on their two ends. Calibration-invariant quantities are useful because uncertain station responses can otherwise dominate inference. Broderick and Pesce introduced matrix closure traces [1]. Samuel, Nityananda and Thyagarajan developed triangular advariants and a Minkowski-inner-product construction [2]; the graph extension in the inspected preprint of Kumar, Nityananda and Samuel retains that construction on graphs with odd cycles [3]. The relation of polarimetry to the Lorentz group is classical [4].

Our precise object is a finite complete station graph with vertices $0,\ldots,N-1$, $N\geq4$. For each $a\ne b$, let

$$
C_{ab}\in {\rm GL}(2,\mathbb C),\qquad C_{ba}=C_{ab}^{\dagger}.
 \tag{1}
$$

No autocorrelation is included in this observation space. The station action is

$$
C_{ab}\longmapsto G_a C_{ab}G_b^\dagger,\qquad
 G_a\in {\rm GL}(2,\mathbb C).
 \tag{2}
$$

Completeness below means equality of descriptors if and only if two entire data sets lie in the same orbit of (2). It does not mean functional independence, equality of generic dimensions, or uniqueness of a sky from finitely many Fourier samples.

The full-rank Gram construction of [2] identifies scalar invariants with inner products of four-dimensional Pauli vectors. Our correction concerns its global interpretation. The physical action is positive scaling times the proper, future-preserving Lorentz group, whereas Gram equality permits all four Lorentz components. The generic dimension count of [2] does not detect, and is compatible with, this finite ambiguity. The completeness accounting of [1, Section 3.2] includes an autocorrelation; the cross-correlation-only obstruction proved here does not directly contradict that different information set. The graph-preprint comparison refers specifically to arXiv:2407.00583v1, Section 3, not an independently inspected final publisher version.

**Contribution.** On the full-real-rank locus, normalized Minkowski Gram data have exactly four calibration orbits per fiber. An orientation label and a cone-orientation label restore completeness. Simultaneous sign reversal of every cross-visibility is invisible to every even-loop matrix product, yet is not a station calibration at full rank. Smooth strictly positive emitting skies with identical total coherency realize this ambiguity on an open set. At arbitrary finite nonredundant real frequencies, common compact support and fixed coherency can be preserved exactly. A physical nonclosed orbit prevents any continuous invariant family from separating all invertible-data orbits, while a labeled positive Hermitian anchor admits a continuous complete descriptor at every rank.

The mathematical ingredients of Gram isometries and spin representations are standard. The contribution is the exact measurement-model distinction, its positive-sky realization, and the resulting correction of global sufficiency. The term future refers only to the auxiliary Stokes/Minkowski cone, not reversal of astronomical time.

The proof route separates three questions. Sections 2–4 determine the exact algebraic orbits and the limitation of even loops. Sections 5–6 put the examples inside the positive-sky model. Sections 7–9 establish the global continuous obstruction, the anchored recovery theorem and the role of a fixed support prior.

## 2. Exact reduction to simultaneous congruence

Define $\widehat M=(M^\dagger)^{-1}$. It obeys

$$
\widehat{PQ}=\widehat P\,\widehat Q,\quad
 \widehat{\widehat M}=M,\quad
 \widehat{G_a C G_b^\dagger}
   =\widehat G_a\,\widehat C\,G_b^{-1}.
 \tag{3}
$$

The first identity follows by reversing the product once under the adjoint and once under inversion. Rooted triangular advariants are indexed in lexicographic order by $1\leq a\lt b\lt N$:

$$
A_{ab}=C_{0a}\widehat{C_{ab}}C_{b0}.
 \tag{4}
$$

They transform by $A_{ab}\mapsto G_0 A_{ab}G_0^\dagger$, since the intermediate factors in (3) cancel.

**Lemma 2.1 (orbit reduction).** Two data sets satisfying (1) are station-equivalent exactly when their ordered tuples (4) are simultaneously congruent by one member of ${\rm GL}(2,\mathbb C)$. Every tuple of invertible two-by-two matrices occurs.

**Proof.** Set $G_0=I$ and $G_a=(C_{0a}^\dagger)^{-1}$. Then all transformed $C_{0a}$ and $C_{a0}$ equal $I$. In this normalized representative,

$$
A_{ab}=\widehat{C_{ab}},\qquad C_{ab}=\widehat{A_{ab}}.
 \tag{5}
$$

Thus the advariant tuple uniquely specifies the normalized data, and every invertible tuple defines valid data by (5). A transformation preserving the normalized star has $G_a=\widehat G_0$ for every nonroot vertex, since $G_0G_a^\dagger=I$. Its internal edges transform by $\widehat G_0 C_{ab}G_0^{-1}$, whose hat is $G_0 A_{ab}G_0^\dagger$. This proves both directions. $\square$

Let

$$
\sigma_0=I,\quad
 \sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 \sigma_2=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
 \sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 \eta=\operatorname{diag}(1,-1,-1,-1).
 \tag{6}
$$

Every complex matrix has a unique expansion $A=z^\mu\sigma_\mu$. Writing $z=u+iv$, stack $u,v$ for each advariant into an ordered real matrix

$$
X=(u_1,v_1,\ldots,u_K,v_K)\in\mathbb R^{4\times m},
 \quad K=\binom{N-1}{2},\quad m=2K.
 \tag{7}
$$

Repeated Greek indices in this paragraph run from 0 to 3. The determinant identity is

$$
\det(z^\mu\sigma_\mu)=z^{\mathsf T}\eta z.
 \tag{8}
$$

It holds also for complex $z$, with a transpose rather than a conjugate transpose.

**Lemma 2.2 (exact acting group).** Simultaneous complex congruence acts on (7) precisely by

$$
X\longmapsto s L X,\qquad s>0,\quad L\in {\rm SO}^+(1,3).
 \tag{9}
$$

Here $L^{\mathsf T}\eta L=\eta$, $\det L=1$, and $L$ preserves the future timelike cone $\{x:x^{\mathsf T}\eta x>0,\ x_0>0\}$. The scale induced by $G$ is $s=|\det G|$.

**Proof.** Congruence maps Hermitian matrices to Hermitian matrices, and hence defines a real linear map $T_G$ on their real Pauli coefficients. It extends complex-linearly to all matrices, so the same map acts on both $u$ and $v$. Equation (8) and multiplicativity of determinant give $T_G^{\mathsf T}\eta T_G=|\det G|^2\eta$. Normalize by $s=|\det G|>0$ to obtain $L_G\in O(1,3)$. A Hermitian Pauli matrix is positive definite exactly when $x_0>|\boldsymbol x|$; congruence preserves this set, so $L_G$ preserves its future cone.

The group ${\rm GL}(2,\mathbb C)$ is path connected: polar decomposition writes $G=UP$, positive $P$ contracts to $I$ through $(1-t)P+tI$, and a unitary diagonalization contracts each unit-modulus eigenvalue to 1 through its phase. Since $\det L_G\in\{-1,1\}$ varies continuously and is 1 at $I$, it is 1 everywhere.

Conversely take $L\in{\rm SO}^+(1,3)$. Let $h=Le_0$, and let $H=h^\mu\sigma_\mu$. Then $H$ is positive definite and $\det H=1$. Its positive square root $P=H^{1/2}$ has determinant 1. The induced $L_P$ maps $e_0$ to $h$. Therefore $R=L_P^{-1}L$ fixes $e_0$. Orthogonality to $e_0$ implies $R=\operatorname{diag}(1,Q)$ with $Q\in SO(3)$. Every such $Q$ is rotation about a real unit axis $n$ through an angle $\theta$: it has an eigenvalue 1 because the remaining real eigenvalue of a real orthogonal odd-dimensional matrix with determinant 1 must be 1; restriction to the orthogonal plane is a two-dimensional rotation. For

$$
U=\cos(\theta/2)I-i\sin(\theta/2)\,n\cdot\sigma,
 \tag{10}
$$

the Pauli multiplication rule

$$
(a\cdot\sigma)(b\cdot\sigma)
 =(a\cdot b)I+i(a\times b)\cdot\sigma
 \tag{11}
$$

shows that $U$ is unitary of determinant 1 and conjugation induces Rodrigues' rotation $Q$. Consequently $PU$ induces $L$. Multiplication of $PU$ by $\sqrt{s}$ produces any required positive scale $s$. This proves surjectivity in (9), not merely an inclusion. $\square$

## 3. Four generic orbits and their exact completion

Assume from now through Section 5 that $\operatorname{rank}X=4$. Define the full Gram matrix and its positive normalization by

$$
H_X=X^{\mathsf T}\eta X,\quad r_X=\|H_X\|_{\rm F},\quad
 \Gamma_X=H_X/r_X.
 \tag{12}
$$

The Frobenius norm is the square root of the sum of squares of all real entries. Since $X$ is surjective onto $\mathbb R^4$, $H_X$ has rank 4 and $r_X>0$.

**Lemma 3.1 (Gram comparison).** If $X,Y$ have rank 4 and $\Gamma_X=\Gamma_Y$, there are unique $s>0$ and $L\in O(1,3)$ such that $Y=sLX$. In particular,

$$
s=\sqrt{r_Y/r_X}.
 \tag{13}
$$


**Proof.** Equality of normalized Grams yields $H_Y=s^2H_X$. Since $X$ is surjective, $X^{\mathsf T}\eta$ is injective, so $\ker H_X=\ker X$; likewise $\ker H_Y=\ker Y$. Define $L(Xc)=Yc/s$. The equality of kernels makes this a well-defined bijection of $\mathbb R^4$. For any coefficient vectors $c,d$,

$$
(LXc)^{\mathsf T}\eta(LXd)
 =s^{-2}c^{\mathsf T}H_Yd
 =c^{\mathsf T}H_Xd.
$$

Surjectivity proves $L^{\mathsf T}\eta L=\eta$. Formula (13) fixes the positive scale, and $X$ surjective fixes $L$. $\square$

**Theorem 3.2 (exact four-orbit fiber).** Within the space of invertible advariant tuples of real Pauli rank 4, every fiber of $\Gamma$ consists of exactly four simultaneous-congruence orbits, and hence of four station-calibration orbits. They are distinguished relative to any reference by determinant and cone orientation of the comparing Lorentz map.

**Proof.** By Lemmas 2.2 and 3.1 the required orbit set is $O(1,3)/SO^+(1,3)$. To make the fourfold assertion explicit, for $L\in O(1,3)$ define

$$
d(L)=\det L,\qquad t(L)=\operatorname{sgn}((Le_0)_0).
 \tag{14}
$$

A timelike vector cannot have zero time coordinate. The two timelike cones are connected (the future cone is convex), and their images cannot cross the null cone. Thus $t$ records the action on both cone components and is multiplicative under composition. Both $d,t$ take values in $\{-1,1\}$; their common kernel is $SO^+(1,3)$. All four pairs occur: use $I$, $P=\operatorname{diag}(1,1,-1,1)$, $-I$, and $-P$. These are pairwise different cosets.

Every representative remains an admissible tuple. Indeed a real Lorentz map acting on complex $z$ preserves the complex quadratic form (8), so it preserves each nonzero determinant; positive scaling multiplies it by $s^2$. No coset disappears because of invertibility. The uniqueness in Lemma 3.1 excludes extra identifications. $\square$

For a descriptor with no chosen reference, fix an enumeration of $\mathbb Q^4$. Choose the lexicographically first increasing four-column index set $J$ for which the principal submatrix $(\Gamma_X)_{J,J}$ has nonzero determinant. Such a set exists: a nonsingular four-column block $X_J$ satisfies

$$
\det(X_J^{\mathsf T}\eta X_J)=\det(\eta)\det(X_J)^2\ne0.
 \tag{15}
$$

Let $c$ be the first enumerated rational vector satisfying

$$
c^{\mathsf T}(\Gamma_X)_{J,J}c>0.
 \tag{16}
$$

The set of real vectors satisfying this strict inequality is nonempty and open, because $X_J$ is a bijection and $\eta$ has a positive direction. Density of rational vectors gives such a $c$. Put

$$
\omega_X=\operatorname{sgn}\det(X_J),\qquad
 \tau_X=\operatorname{sgn}((X_Jc)_0).
 \tag{17}
$$

Both signs are nonzero.

**Theorem 3.3 (deterministic completion).** The descriptor $(\Gamma_X,\omega_X,\tau_X)$ is a complete invariant for the full-rank station-calibration problem.

**Proof.** Under (9) the normalized Gram, $J$, and $c$ are unchanged. A proper $L$ preserves the determinant sign in (17). A future-preserving $L$ preserves the sign of the time coordinate of every timelike vector, including past-directed ones, so it preserves $\tau$. Conversely equal normalized Grams give $Y=sLX$. Equality of $\omega$ forces $\det L=1$; equality of $\tau$, evaluated on the same timelike vector $X_Jc$, forces $L$ to preserve the cones. Lemma 2.2 then gives the congruence. $\square$

The rational selector is an exact mathematical rule, not a stable numerical prescription. The selected basis can change. These signs label the four branches within a given Gram fiber; the theorem does not identify four connected components of the entire full-rank data space. On a local chart with a fixed nonsingular basis and a fixed strict timelike margin, the two signs can be evaluated without that discrete search. No quantitative noise bound is claimed.

## 4. An ambiguity of every even-loop matrix

For a closed walk $a_0,a_1,\ldots,a_{2\ell}=a_0$, with every consecutive pair distinct, define its alternating product

$$
P_{\mathcal W}(C)
 =C_{a_0a_1}\widehat{C_{a_1a_2}}
 C_{a_2a_3}\cdots\widehat{C_{a_{2\ell-1}a_0}}.
 \tag{18}
$$

Backtracking and repeated vertices are allowed; all factors are invertible. Under station gains this matrix changes by similarity at the root, so its trace is invariant. The full matrix itself is covariant, rather than a scalar invariant.

**Theorem 4.1 (all-even-product obstruction).** Let $C^-_{ab}=-C_{ab}$ for all $a\ne b$. Every product (18) is exactly equal for $C^-$ and $C$, in the same fixed matrix coordinates. If the advariants have real rank 4, the two entire visibility data sets are not station-equivalent.

**Proof.** Because $\widehat{-M}=-\widehat M$, each of the $2\ell$ factors contributes a minus sign, and these central signs multiply to 1. Each triangular advariant instead acquires three signs and becomes $-A_{ab}$. Its real coordinate matrix is $-X$. Full rank makes the comparing Lorentz map unique: it is $-I_4$ with scale 1. Although its determinant is $+1$, it interchanges future and past cones. It is excluded by Lemma 2.2. $\square$

This establishes ambiguity even if every even-loop matrix is retained, and therefore for every family of their traces or other functions. It is specific to cross-only walks. If an autocorrelation is used as a factor, that factor does not acquire a sign and the argument need not apply. Theorem 3.2 says that Gram data miss two component labels; Theorem 4.1 only requires that all even products miss the cone-orientation label. It does not assert that all even traces also miss spatial orientation.

An explicit four-station witness has $C_{01}=C_{02}=C_{03}=I$ and

$$
A_{12}=I+i\sigma_1,\qquad
 A_{13}=\sigma_2+2i\sigma_3,\qquad
 A_{23}=I,\qquad C_{ab}=\widehat{A_{ab}}\ (a,b>0).
 \tag{19}
$$

The three determinants are $2,3,1$, and the first four real columns are $e_0,e_1,e_2,2e_3$. Thus the rank is 4. The transpose operation on all advariants implements $P$ in Theorem 3.2; it reverses the $\sigma_2$ coordinate. Together with the simultaneous negative tuple this also supplies explicit representatives for all four Gram branches. For $N>4$, keep these entries and choose any additional invertible advariants; full rank is retained.

## 5. Positive-sky realization on a finite field

We use a planar monochromatic sky model. A brightness coherency $B:\mathbb R^2\to{\rm Herm}(2)$ is physically admissible when it is integrable and positive semidefinite pointwise. Its visibility is

$$
\widehat B(k)=\int_{\mathbb R^2}B(\theta)e^{-ik\cdot\theta}\,d\theta.
 \tag{20}
$$

A baseline between station positions $p_a,p_b$ samples $k=p_a-p_b$. The factor $2\pi$, often absorbed into observational coordinates, is fixed here by (20). Positivity of $B$ is equivalent to the usual Stokes intensity dominating its polarization magnitude. A compactly supported sky vanishes outside its emitting region; strict positivity below always means positive definite where its scalar envelope is positive.

Choose integer station positions whose nonzero unordered differences are distinct up to sign. For four stations, $(0,0),(1,0),(0,2),(3,5)$ suffice. Arbitrarily many nonredundant integer positions exist, for example $p_a=(2^a,0)$: equality of positive differences $2^b-2^a$ fixes $a$ by its exact power of two and then fixes $b$.

Let $\rho\geq0$ be a smooth compactly supported real bump on $\mathbb R$ with integral 1. Set

$$
h=\frac{1}{2\pi}{\bf1}_{[-\pi,\pi]}*\rho,\qquad
 W(\theta)=h(\theta_1)h(\theta_2).
 \tag{21}
$$

Then $W$ is smooth, nonnegative and compactly supported, has integral 1, and satisfies $\widehat W(n)=0$ for every nonzero integer vector $n$, while $\widehat W(0)=1$. To verify this, the transform of the normalized interval is $\sin(\pi t)/(\pi t)$, interpreted as 1 at 0. Convolution multiplies transforms and the two-dimensional product factorizes.

**Theorem 5.1 (strict positive-sky interpolation for integer arrays).** Given any finite tuple $D_{ab}$ with $D_{ba}=D_{ab}^\dagger$ on such an array, choose $\epsilon>0$ so that

$$
2\epsilon\sum_{a\lt b}\|D_{ab}\|_{\rm op}\lt 1.
 \tag{22}
$$

There are smooth compactly supported skies $B_+,B_-$, positive definite wherever $W>0$, with $\widehat B_\pm(0)=I$ and $\widehat B_\pm(p_a-p_b)=\pm\epsilon D_{ab}$.

**Proof.** Define

$$
B_\pm(\theta)=W(\theta)\left[I\pm\epsilon\sum_{a\lt b}
 \left(D_{ab}e^{i(p_a-p_b)\cdot\theta}
 +D_{ab}^\dagger e^{-i(p_a-p_b)\cdot\theta}\right)\right].
 \tag{23}
$$

The bracket is Hermitian. Its deviation from $I$ has operator norm at most the left side of (22), so its least eigenvalue is strictly positive. This proves positivity without a fully polarized boundary or negative intensity.

Write $k_{ab}=p_a-p_b$. Integrating (23), each nonconstant Fourier term vanishes by (21), giving total coherency $I$. For a sampled $k_{cd}$ with $c\lt d$, the constant term vanishes; the term with $k_{ab}=k_{cd}$ contributes $\pm\epsilon D_{cd}$; every other difference $k_{cd}-k_{ab}$ and every sum $k_{cd}+k_{ab}$ is a nonzero integer vector, hence contributes zero. Nonredundancy is exactly what excludes unwanted zero differences or sums. Reverse orientations follow from $\widehat B(-k)=\widehat B(k)^\dagger$. Smoothness and compact support follow from $W$. $\square$

**Corollary 5.2 (physical openness).** The all-even-product ambiguity of Theorem 4.1 occurs on an open set of finite cross-visibility tuples realized by skies in Theorem 5.1, with the same total coherency $I$. Every full-rank normalized-Gram fiber has representatives of all four congruence branches that are physically realized with this same total coherency.

**Proof.** Use the witness (19) for $D$ and then any sufficiently small perturbation. Invertibility of finitely many matrices, rank 4 of the continuous advariant-coordinate map, and the strict bound (22) are open conditions. Multiplying every visibility by positive $\epsilon$ multiplies every advariant by $\epsilon$, so it preserves full rank and normalized Gram data. Both signs in (23) consequently give the claimed physical ambiguity. For a general full-rank tuple, apply the four Lorentz representatives to its advariants, use (5) to obtain four finite visibility tuples, and choose a common sufficiently small $\epsilon$ satisfying (22) for all four. Their advariants are all scaled by that same positive number; their normalized Gram fibers and branch distinctions persist. $\square$

Angular support can be contracted by a factor $\delta>0$ using $B_\delta(\theta)=\delta^{-2}B(\theta/\delta)$ while replacing the station positions by $p_a/\delta$. This preserves all sampled visibilities and total coherency. It is a joint sky-array rescaling, not a claim of arbitrary support size for one fixed array.

The construction is an existence result for physically permitted skies. It does not assert that a particular observed source occupies these branches, and it does not establish an observational bias magnitude. Finitely many visibilities also leave ordinary Fourier imaging nonuniqueness, a separate issue from station-gain orbit separation.

## 6. Exact realization at arbitrary real baseline frequencies

The integer construction can be replaced by a finite annihilating window. This removes commensurability assumptions while retaining a fixed total coherency, common compact support and a uniform positivity margin.

**Lemma 6.1 (finite Fourier annihilation).** Let $k_1,\ldots,k_q\in\mathbb R^2$ be nonzero and satisfy $k_j\ne\pm k_l$ for distinct indices. Put

$$
E=\{0,\pm k_1,\ldots,\pm k_q\},\qquad
 \Delta=(E-E)\setminus\{0\}.
 \tag{24}
$$

There is a nonnegative real $W\in C_c^\infty(\mathbb R^2)$ with integral 1, with $\widehat W(\delta)=0$ for all $\delta\in\Delta$, and positive throughout the interior of its compact support.

**Proof.** Choose one representative $\nu$ from each pair $\{\nu,-\nu\}$ in $\Delta$, forming a finite set $D$. Set $v_\nu=\pi\nu/|\nu|^2$, and let $\mu_\nu$ be the uniform probability measure on the line segment $t v_\nu$, $-1\leq t\leq1$. Its transform is

$$
\widehat\mu_\nu(\xi)
 =\frac12\int_{-1}^1 e^{-it\xi\cdot v_\nu}\,dt
 =\operatorname{sinc}(\xi\cdot v_\nu),\qquad
 \operatorname{sinc}(0)=1.
 \tag{25}
$$

Because $\nu\cdot v_\nu=\pi$, this transform vanishes at $\pm\nu$. Choose a nonnegative normalized smooth bump $\rho$, positive on the open ball of radius $r>0$ and zero outside its closure. Let

$$
\mu=\mathop{*}_{\nu\in D}\mu_\nu,\qquad W=\rho*\mu.
 \tag{26}
$$

Integration against the finite product probability measure shows that $W\geq0$, $\int W=1$, and derivatives may be passed through the integral: $\partial^\alpha W=(\partial^\alpha\rho)*\mu$. The supports of all factors are compact. Fubini's theorem, applicable since these are finite measures with bounded compactly supported integrands, yields

$$
\widehat W(\xi)=\widehat\rho(\xi)
 \prod_{\nu\in D}\operatorname{sinc}(\xi\cdot v_\nu).
 \tag{27}
$$

Each $\delta\in\Delta$ meets one zero factor.

For completeness, the support is $K=Z+\overline B_r(0)$, where $Z=\sum_{\nu\in D}[-v_\nu,v_\nu]$. The integral representation of $W(x)$ vanishes outside $K$. If $x$ is interior to $K$, then $\operatorname{dist}(x,Z)\lt r$. Indeed, a point at distance $r>0$ has a nearest point in the compact convex set $Z$; the outward ray from that nearest point increases the distance, placing it on the boundary of the closed $r$-neighborhood. Choose $z=\sum t_\nu v_\nu$ with $|x-z|\lt r$, and move all coefficients slightly into $(-1,1)$, preserving this strict inequality. A positive-measure open set of such coefficients then makes $\rho(x-\sum t_\nu v_\nu)>0$, proving $W(x)>0$. The closure of the interior of this full-dimensional compact convex $K$ is $K$, so the support is exactly $K$. $\square$

**Theorem 6.2 (common positive skies for any nonredundant real array).** Fix a frequency list as in Lemma 6.1 and a Hermitian $Q\succ0$. For any complex matrices $D_1,\ldots,D_q$ satisfying

$$
\delta(D)=2\sum_{j=1}^q
   \|Q^{-1/2}D_jQ^{-1/2}\|_{\rm op}\lt 1,
 \tag{28}
$$

the sky

$$
B_D(x)=W(x)\left[Q+\sum_{j=1}^q
    \left(D_j e^{ik_j\cdot x}+D_j^\dagger e^{-ik_j\cdot x}\right)\right]
 \tag{29}
$$

is smooth and compactly supported, positive definite in the interior of the same support $K$, and satisfies

$$
\widehat B_D(0)=Q,\qquad
 \widehat B_D(k_j)=D_j,\qquad
 \widehat B_D(-k_j)=D_j^\dagger.
 \tag{30}
$$

Moreover,

$$
(1-\delta(D))W(x)Q\preceq B_D(x)
 \preceq(1+\delta(D))W(x)Q.
 \tag{31}
$$


**Proof.** Conjugate the bracket in (29) by $Q^{-1/2}$. Its departure from the identity is Hermitian and has operator norm bounded by (28), uniformly in $x$. Its eigenvalues lie between $1-\delta(D)$ and $1+\delta(D)$. Undo the conjugation and multiply by $W\geq0$ to obtain (31), positivity and exact common support.

Modulation gives

$$
\widehat B_D(\xi)=Q\widehat W(\xi)+
 \sum_j\left[D_j\widehat W(\xi-k_j)+D_j^\dagger\widehat W(\xi+k_j)\right].
 \tag{32}
$$

At zero, all shifted terms have nonzero arguments in $\Delta$, so they vanish. At $k_l$, only the term $D_l\widehat W(0)$ survives: all other arguments are nonzero differences of elements of $E$. The assumptions excluding zero or repeated frequencies up to sign are precisely what justify that last assertion. This proves (30); the negative frequencies also follow from Hermiticity. $\square$

Every bounded family of finite target tuples can be multiplied by one sufficiently small positive $\epsilon$ so that (28) holds uniformly. Thus an entire compact continuous data path can share $W,K,Q,\epsilon$. The map from the finitely many coefficients to $B_D$ is affine and continuous in every $C^j$ norm on the common compact support: differentiating (29) introduces finitely many fixed frequencies and derivatives of $W$. The open physical families of Corollary 5.2 consequently exist for every fixed finite nonredundant real array, after small common scaling.

For station baselines, additive triangle relations among the $k_j$ are allowed. They merely repeat elements of $\Delta$. Frequency nonredundancy is not linear independence. If two baselines coincide, their true sky visibilities must coincide; assigning arbitrary unequal targets there is outside the theorem.

The support depends on the frequencies. The construction gives the explicit, nonoptimal bound

$$
K\subseteq\overline B_R(0),\qquad
 R=r+\pi\sum_{\nu\in D}|\nu|^{-1}.
 \tag{33}
$$

Small frequency differences can enlarge this radius. Section 9 proves that unrestricted control of support size at fixed frequency is impossible even for a single sign-pair constraint.

## 7. A global obstruction to continuous orbit separation

Let $\mathcal D$ be the space of data satisfying (1), with the ordinary topology on their independent real and imaginary matrix entries. For a fixed nonredundant real array, let $\mathcal P_Q\subseteq\mathcal D$ contain the cross-data realized by smooth nonnegative compactly supported skies with total coherency $Q\succ0$. Although $\mathcal P_Q$ need not be preserved by arbitrary station gains, its equivalence relation is the restriction of (2). A function on this set is invariant when it agrees on any pair in the set that is station-equivalent.

Define

$$
M_t=\begin{pmatrix}2t&1\\1&0\end{pmatrix},\qquad
 \det M_t=-1,\qquad
 M_t^{-1}=\begin{pmatrix}0&1\\1&-2t\end{pmatrix}.
 \tag{34}
$$

For $0\leq t\leq1$, prescribe the advariant tuple

$$
\mathcal A(t)=(M_0,M_t,M_0)
 \tag{35}
$$

on four stations, and take all additional advariants equal to $M_0$ if $N>4$. Let $C(t)$ be the star-normalized link data from (5).

**Lemma 7.1 (an orbit with an inequivalent limit).** All $C(t)$ for $t>0$ are station-equivalent to $C(1)$, while $C(0)$ is inequivalent to $C(1)$. All components stay invertible and the path extends continuously to $t=0$.

**Proof.** For $s>0$, direct multiplication gives

$$
G_s M_a G_s^\dagger=M_{s^2a},
 \qquad G_s=\operatorname{diag}(s,s^{-1}).
 \tag{36}
$$

Taking $s=\sqrt t$ maps $\mathcal A(1)$ to $\mathcal A(t)$, since it also fixes $M_0$. Lemma 2.1 lifts this to station equivalence. In $\mathcal A(0)$ all entries are equal; in $\mathcal A(1)$ at least two entries differ. An invertible common congruence is injective on matrices, so it cannot change this equality pattern. The endpoint orbits are therefore distinct. Formula (34) makes every internal edge affine in $t$; the star edges are $I$. All edge determinants remain nonzero, including at the endpoint. $\square$

**Theorem 7.2 (physical nonseparation by any continuous invariant family).** For every fixed finite complete nonredundant real array with $N\geq4$ and every fixed $Q\succ0$, there are two distinct station-calibration orbits in $\mathcal P_Q$ that have equal values under every continuous invariant into a Hausdorff space. In particular, no collection of continuous real or complex invariants separates all such physical orbits.

**Proof.** The finite path $C(t)$, $0\leq t\leq1$, is uniformly bounded by (34). Choose one positive $\epsilon$ so that the target tuples $\epsilon C(t)$ all satisfy (28). Theorem 6.2 realizes the entire path in $\mathcal P_Q$ with one common smooth window and support. Multiplication of all links by the same positive $\epsilon$ commutes with (2), and its inverse preserves orbit equivalence. Thus the orbit statements of Lemma 7.1 still hold for the scaled path.

Let $f$ be any continuous invariant on $\mathcal P_Q$ with Hausdorff codomain. For every $t>0$, invariance gives $f(\epsilon C(t))=f(\epsilon C(1))$. Along any sequence $t_n\downarrow0$, continuity makes the same constant sequence converge to $f(\epsilon C(0))$. Uniqueness of limits in a Hausdorff space implies

$$
f(\epsilon C(0))=f(\epsilon C(1)).
 \tag{37}
$$

The endpoints are inequivalent. This proves the assertion for every such invariant simultaneously, including each member of an infinite family. $\square$

This path is not full rank: its real span drops from dimension two to one. It does not contradict the full-rank descriptor of Theorem 3.3 or make a claim about every compact full-rank chart. The comparing gains become unbounded as $t\downarrow0$; an imposed bound on their condition numbers changes the problem. The conclusion is stronger than failure of a particular polynomial list, but weaker than saying no discontinuous orbit descriptor exists.

A useful algebraic diagnostic is

$$
M_aM_b^{-1}
 =\begin{pmatrix}1&2(a-b)\\0&1\end{pmatrix}.
 \tag{38}
$$

Every product of such pairs has trace 2 and determinant 1. Equation (37), rather than finite checks of such words, is the reason that *all* continuous invariants fail on this pair.

## 8. Positive anchoring and complete invariants at every rank

Now enlarge the observed information to include a labeled positive Hermitian matrix $H$, transforming at the root by

$$
(H,A_1,\ldots,A_K)\longmapsto
 (G H G^\dagger,G A_1G^\dagger,\ldots,G A_KG^\dagger),
 \qquad H\succ0.
 \tag{39}
$$

A correctly modeled root autocorrelation is one possible anchor. The theorem needs its full matrix and transformation law. Merely knowing a scalar total intensity, or appending a trace of an unmodeled measurement, does not supply (39). This is a sufficient information condition, not a claim that this is the only possible way to resolve ambiguity.

Put

$$
B_j=H^{-1/2}A_jH^{-1/2}
 =\beta_{j0}I+\boldsymbol\beta_j\cdot\boldsymbol\sigma.
 \tag{40}
$$

Collect the real and imaginary spatial vectors into $V=(v_1,\ldots,v_{2K})\in\mathbb R^{3\times2K}$. The complex numbers $\beta_{j0}$ are retained separately.

**Lemma 8.1 (whitening).** The simultaneous-congruence problem (39) is exactly the unitary-similarity problem for the tuple $(B_j)$. The latter acts on $V$ by all of $SO(3)$, while leaving $\beta_{j0}$ fixed.

**Proof.** If a primed tuple is obtained by (39), set

$$
U=(H')^{-1/2}G H^{1/2}.
 \tag{41}
$$

Since $H'=GHG^\dagger$, $UU^\dagger=I$, so $U$ is unitary and $B'_j=UB_jU^\dagger$. Conversely, if this unitary similarity holds, $G=(H')^{1/2}UH^{-1/2}$ satisfies (39) for both the anchor and every tuple entry. A unitary phase cancels in conjugation; its determinant can be removed to obtain an $SU(2)$ representative. Formula (10) and its surjectivity proof show that this action on the spatial Pauli coordinates is precisely $SO(3)$. The scalar coefficients are half the traces and are unchanged. $\square$

**Lemma 8.2 (all-rank proper-rotation classification).** For ordered real three-vector tuples $V=(v_i)$ and $V'=(v'_i)$, a $Q_0\in SO(3)$ satisfying $v'_i=Q_0v_i$ for all $i$ exists if and only if

$$
v_i\cdot v_j=v'_i\cdot v'_j,\qquad
 \det[v_i,v_j,v_l]=\det[v'_i,v'_j,v'_l]
 \quad\hbox{for all indices}.
 \tag{42}
$$


**Proof.** Necessity follows from proper orthogonality. Equal Grams give a well-defined isometry between the spans, sending $\sum c_i v_i$ to $\sum c_i v'_i$: if the first sum is zero, the second has squared norm $c^{\mathsf T}(V')^{\mathsf T}V'c=c^{\mathsf T}V^{\mathsf T}Vc=0$. Orthonormal bases extend this span isometry to some $O\in O(3)$.

If the span has dimension 3, at least one triple determinant is nonzero. Equality of that triple and $v'_i=Ov_i$ force $\det O=1$. If the span has dimension less than 3 and $\det O=-1$, choose a unit vector $n$ perpendicular to the primed span. The reflection $S=I-2nn^{\mathsf T}$ fixes every $v'_i$, is orthogonal, and has determinant $-1$. Thus $Q_0=SO$ has determinant $+1$ and the same action on the tuple. If $\det O=1$, use $O$. This includes zero span and proves every rank case. $\square$

**Theorem 8.3 (continuous complete anchored descriptor).** On the entire domain $H\succ0$, with no rank restriction on the advariants, the finite descriptor

$$
\mathcal J(H,A)=
 \left((\beta_{j0})_j,\ (v_i\cdot v_j)_{i,j},\
                    (\det[v_i,v_j,v_l])_{i,j,l}\right)
 \tag{43}
$$

is continuous and complete for simultaneous congruence. Consequently it is complete for the enlarged station data with the root anchor.

**Proof.** Invariance and the equivalence between (43) and unitary similarity follow from Lemmas 8.1 and 8.2 and the surjectivity of the $SU(2)$ rotation map. The converse construction of $G$ in Lemma 8.1 then gives congruence of the original anchored tuples; Lemma 2.1 supplies the other station gains.

To verify continuity without a hidden spectral choice, for a positive two-by-two $H$ write $d=\sqrt{\det H}>0$. The explicit positive square root is

$$
H^{1/2}=\frac{H+dI}{\sqrt{\operatorname{tr}H+2d}}.
 \tag{44}
$$

Cayley-Hamilton gives its square as $H$; positivity follows because the numerator is positive and the denominator positive. The positive square root is unique by diagonalization. Formula (44), matrix inversion and the polynomial operations in (43) are continuous on $H\succ0$. Thus (43) is a finite continuous invariant, including at spatial rank changes. $\square$

The triple products are essential at rank three. At smaller rank they vanish, but an improper span isometry can be repaired on its orthogonal complement, which is why no missing orientation label remains there. For Hermitian traceless Pauli matrices $V_i=v_i\cdot\sigma$, identity (11) yields the directly evaluable relation

$$
\operatorname{tr}(V_iV_jV_l)=2i\det[v_i,v_j,v_l].
 \tag{45}
$$

The $V_i$ are obtained from the Hermitian and skew-Hermitian quadratures of (40). The descriptor is redundant and no minimal count or noise-optimal estimator is claimed.

The anchor removes a noncompact residual freedom by fixing a positive metric, leaving a compact rotation group. Its use changes the information available. Theorem 8.3 therefore does not repair the even-cross-loop family without additional information; it gives a precise sufficient recovery boundary. No assertion is made that practical autocorrelations are free of systematic error.

## 9. Limits imposed by a fixed field of view

**Proposition 9.1 (phase-half-plane obstruction).** Suppose two integrable positive-semidefinite skies $B_+,B_-$ are supported in a compact set $K_0$, have the same nonzero total coherency, and satisfy $\widehat B_+(k)=-\widehat B_-(k)$ at a nonzero frequency $k$. There cannot exist a real $\alpha$ such that $\cos(k\cdot x-\alpha)>0$ for all $x\in K_0$. In particular, such a sign pair cannot be supported in a ball of radius $R$ if $R|k|\lt \pi/2$.

**Proof.** The mean sky $A=(B_++B_-)/2$ is nonnegative, has positive integrated trace, and has $\widehat A(k)=0$. But compactness makes the stipulated cosine have a strictly positive minimum on $K_0$, and hence

$$
\operatorname{Re}\left(e^{i\alpha}\operatorname{tr}\widehat A(k)\right)
 =\int_{K_0}\cos(k\cdot x-\alpha)\operatorname{tr}A(x)\,dx>0,
 \tag{46}
$$

a contradiction. For a ball centered at $x_0$, take $\alpha=k\cdot x_0$ and use $|k\cdot(x-x_0)|\leq |k|R\lt \pi/2$. $\square$

The four-orbit theorem is an exact algebraic statement on the full-rank measurement space. Positive-sky interpolation shows that its branches cannot be dismissed solely by imposing Stokes positivity and fixed total coherency. Proposition 9.1 shows why a sufficiently tight support prior may still remove the particular global-sign ambiguity. The no-go theorem for continuous invariants concerns all invertible data and uses a rank-changing orbit limit; it is not a statement that all full-rank inference is unstable. The anchored theorem specifies a different, enlarged information set in which a finite continuous complete descriptor exists.

These distinctions have a direct methodological implication: enlarging a cross-only even-loop catalogue cannot by itself resolve the sign ambiguity, whereas a valid extra anchor or a sufficiently restrictive physical prior can change the question. No observed source has been reanalyzed here, and no numerical bias for black-hole images or magnetic-field estimates is inferred. The literature comparison is limited to the versions actually inspected. Neither the elementary group-theoretic tools nor the general principle of positivity-preserving Fourier construction is claimed as a new branch of mathematics.



## References

[1] A. E. Broderick and D. W. Pesce, “Closure Traces: Novel Calibration-insensitive Quantities for Radio Astronomy,” *The Astrophysical Journal* **904**, 126 (2020). DOI: [10.3847/1538-4357/abbd9d](https://doi.org/10.3847/1538-4357/abbd9d). Primary text: [arXiv:2010.00612v1](https://arxiv.org/abs/2010.00612v1).

[2] J. Samuel, R. Nityananda and N. Thyagarajan, “Invariants in Polarimetric Interferometry: A Non-Abelian Gauge Theory,” *Physical Review Letters* **128**, 091101 (2022). DOI: [10.1103/PhysRevLett.128.091101](https://doi.org/10.1103/PhysRevLett.128.091101). Inspected primary text: [arXiv:2108.11400v3](https://arxiv.org/abs/2108.11400v3).

[3] V. Kumar, R. Nityananda and J. Samuel, “Closure invariants for polarised radio interferometric observations: A graph theoretical approach,” *Journal of Astrophysics and Astronomy* **46**, 56 (2025). DOI: [10.1007/s12036-025-10081-9](https://doi.org/10.1007/s12036-025-10081-9). Inspected primary preprint: [arXiv:2407.00583v1](https://arxiv.org/abs/2407.00583v1).

[4] M. C. Britton, “Radio Astronomical Polarimetry and the Lorentz Group,” *The Astrophysical Journal* **532**, 1240–1244 (2000). DOI: [10.1086/308595](https://doi.org/10.1086/308595). Primary preprint: [astro-ph/9911101](https://arxiv.org/abs/astro-ph/9911101).
