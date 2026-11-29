---
title: "Optimal passive exceptional points with prescribed complete loss spectra"
subtitle: "Exact all-order frontiers, reciprocal realizations, and necessary coupling topology"
date: "2026-11-29"
lang: en
---

# Abstract

We determine the largest highest-pole response of a passive full-order exceptional point when the entire loss eigenvalue list is prescribed. For dimension $n\ge2$, a nonuniform nonnegative loss spectrum with mean $\gamma$, and centered ordered eigenvalues $a_j=\mu_j-\gamma$, the optimum is
$$
\xi_*(a)=\left(\frac{L(a)}{n-1}\right)^{n-1},
$$
where $L(a)$ is the minimum of an explicit convex spectral-support problem over positive weighted Jacobi matrices and diagonal potentials. The minimum exists, has a unique optimizer after a trace normalization, and produces a matrix with exactly the prescribed loss spectrum; there is no relaxation gap. The optimal Hamiltonian is unique up to unitary equivalence. Its optimum can always be attained with independent diagonal losses, a real symmetric reciprocal coherent matrix, a common onsite frequency, and a connected bipartite coupling graph chosen by the construction. The frequency-scale response $\xi_*^{1/(n-1)}$ is strictly increasing under proper spectral majorization, and an explicit dual-gap estimate controls distance to the optimal unitary orbit. With simple independent losses fixed in a physical basis, these facts give a necessary and sufficient allowed-graph criterion and a computable response deficit for forbidden optimal couplings. A cosine-spaced loss family requires exactly $\lfloor n^2/4\rfloor$ coherent couplings at its optimum, so no tree architecture is optimal for $n\ge4$. Exact families also show that spectral endpoints alone do not determine the response beyond the trimer. For completeness, we retain the spectral-isolation bounds and simultaneous minimum-loss-rank realizations for fragmented and embedded exceptional points, together with their proofs. Schur product reduction, spectral majorization, model-operator methods, and simple-support convexification are established tools; the results here concern their exact complete-loss-spectrum solution and its resource and architectural consequences. All strengths use a fixed Hilbert norm and do not assert a sensing-precision or signal-to-noise advantage.

# Reading guide

The physical question is how much exceptional-point response remains possible when every loss eigenvalue is fixed. The total amount of loss and the number of loss channels do not answer this question. The main theorem gives an exact optimization rule at each complete spectrum, constructs every optimal design up to the stated unitary equivalence, and explains which coupling restrictions prevent optimality.

The proof has three stages. First, Schur coordinates turn the highest pole coefficient into a product along one path. Second, a convex problem over positive Jacobi matrices balances this product while recovering the exact original loss spectrum. Third, uniqueness and reversal symmetry convert that optimizer into independent losses and reciprocal couplings; a fixed physical loss basis then exposes the cost of missing couplings. Near-optimality controls distance to the optimal orbit, not tolerance to arbitrary fabrication errors.

| Notation | Meaning |
|---|---|
| $H=K-i\Gamma$ | Passive effective Hamiltonian, Hermitian coherent part, and positive semidefinite loss matrix |
| $\lambda_j,m_j,P_j$ | Distinct spectral point, largest Jordan-chain length there, and algebraic spectral projection in Sections 2–11 |
| $\mu_j,\gamma,a_j$ | Ordered loss eigenvalues, their mean, and their centered values in Sections 12–18 |
| $n,m=n-1$ | Full exceptional-point order and highest nilpotent power |
| $\xi, q=\xi_*^{1/m}$ | Highest-pole coefficient norm and the frequency scale of its optimum |
| $B_*,A_*$ | Minimizing Jacobi support matrix and recovered centered-loss optimizer |
| $\|\cdot\|,\|\cdot\|_F$ | Operator norm and Frobenius norm for the fixed Hilbert inner product |

Readers interested in the complete-loss-spectrum result can begin with Section 12, then follow Sections 13–18 for implementation, resource ordering, stability, and topology. Sections 2–11 supply the broader spectral-isolation results and their full proofs. Section 19 distinguishes exact arguments from the finite numerical checks. The uniform loss spectrum is always an empty full-order-EP endpoint when $n\ge2$.

# 1. Introduction and relation to existing work

A finite passive effective Hamiltonian
$$
H=K-i\Gamma,\qquad K=K^*,\qquad \Gamma\succeq0,
$$
describes coherent coupling together with irreversible loss. At an exceptional point the resolvent has a higher-order pole. Its highest Laurent coefficient is one spectral response quantity that can be compared without choosing a particular perturbation direction or measurement port. Fixing the Hilbert norm is essential: an arbitrary nonunitary change of coordinates changes this quantity and is not a physical equivalence used in the optimization.

Wiersig proved the sharp passive bound at a full-dimensional exceptional point and identified rank-one loss as its equality condition [1]. That work already reduces the response to a product of adjacent loss-matrix entries in Schur coordinates. Its convention is $H=K-i\widehat\Gamma/2$, whereas we use $\widehat\Gamma=2\Gamma$. It also explains that loss rank alone does not determine a suboptimal response and identifies fragmented exceptional points as a further direction. Fragmented spectra and their bulk and edge realizations were studied by Bid and Schomerus [2].

The complete eigenvalue list of $\Gamma$ is a more restrictive resource than its trace or rank. At a full-order exceptional point with sole eigenvalue $\omega-i\gamma$, trace fixes $\operatorname{tr}\Gamma=n\gamma$, but it leaves many different loss spectra. It is therefore natural to ask three separate questions. What is the greatest response at each such spectrum? Can its optimizer be realized with reciprocal couplings and independent losses? How much does a prescribed interaction graph prevent that optimum? An existence result for an exceptional point, or an optimum obtained by concentrating all loss into one direction, does not answer these fixed-resource questions.

The main result, Theorem 12.1, solves the all-order fixed-spectrum optimization through a positive-Jacobi convex problem. It includes existence for every nonuniform spectrum, exact recovery of a same-spectrum maximizer, and uniqueness up to the stated coordinate equivalence. The positive first off-diagonal is important: it forces every relevant dual matrix to have simple spectrum, including at repeated or zero loss eigenvalues. Its support maximizer therefore lies on the original unitary orbit rather than only in its convex hull. We give the complete argument, including coercivity and the equality conditions.

The consequences address resource and architecture directly. Section 13 constructs a reciprocal independent-loss optimum on a connected bipartite graph. Section 14 proves strict majorization ordering and quantitative continuity of the response frontier. Section 15 gives an inverse stability statement: near-optimal response forces closeness to an optimal device orbit. This is not a statement that arbitrary manufacturing perturbations preserve the exceptional point. Section 16 fixes a simple diagonal loss matrix and characterizes exactly which allowed coupling graphs attain the optimum, with a quantitative deficit when required couplings are forbidden. Section 17 exhibits a loss family for which every optimum requires the complete bipartite graph and quadratically many couplings. Section 18 gives exact spectral families and an endpoint-only obstruction.

Several mathematical mechanisms used here are classical. Constrained von Neumann inequalities and model operators govern functions of contractions [3,4]. Rank-one imaginary-part inverse-spectral realizations are part of the Livšic tradition developed in [7]. Defect indices and finite Blaschke products supply the equality and saturation structures used in Sections 6–9 [5,8,9]. The three-mode variance step in Section 10 belongs to Bhatia–Davis [10]. Spectral orbitopes, their majorization descriptions, and exposed faces are established in [11], and algorithms for prescribed diagonal and spectrum appear in [16,17]. The stronger all-order results should not be described as the invention of these tools.

In particular, Chandrasekaran, Duff, Rodriguez and Shu [12] use a noncrossing condition to establish exact convexification for linear spectral inverse problems; simple-spectrum support uniqueness is already central there. Their stated coefficient-space condition does not directly apply to the entire diagonal multiplier space in the present problem, since that space contains nonzero repeated-spectrum matrices. The nonlinear path-product problem instead makes the relevant dual matrices positive Jacobi matrices. The distinction is a complete solution and its consequences for this specific loss-constrained optimization, not a new universal hidden-convexity principle. We also distinguish fixed-spectrum optimization from the separate compatibility problem for off-diagonal rectangular blocks of a Hermitian matrix [18].

Arbitrary high-order and reciprocal exceptional-point constructions already exist. Takata and coauthors [13] use nilpotence and induction in coupled-mode models. We do not claim high-order reciprocal existence alone as a contribution. Here the complete loss spectrum is arbitrary but prescribed, and the constructed reciprocal device attains its global response optimum. Conversely, the cosine family identifies architectures that cannot attain that same optimum, even if complex Hermitian coherent couplings are allowed.

Two physical comparisons help delimit the result. The three-level collective-dissipation model and exceptional nexus studied by Wang and coauthors [14] provide an experimental setting for reciprocal passive exceptional points. Their rank-one three-state mechanism is not an experimental validation of all prescribed loss spectra. The zero-index-material structures of Yan and coauthors [15] concern exceptional points of an open scattering matrix and specified output power. Such a scattering exceptional point is not automatically an exceptional point of the passive internal Hamiltonian optimized here. The distinction between a pole coefficient and an actual measured signal also matters in [13], while noise-limited sensing requires additional analysis [6].

Sections 2–11 retain the full proofs of the fragmented and embedded spectral-isolation results, the single-spectrum equality blocks, the minimum-rank counterfamily, and the exact trimer frontier. They provide the unrestricted spectral context and the previously solved fixed-spectrum case. Sections 12–18 establish the all-order resource optimization and the new stability and topology statements. The final sections report the scope of the computations and the boundaries of the theory.

# 2. Assumptions and the highest Laurent coefficient

Work on $\mathbb C^n$ with its standard inner product. For a matrix $H$, write
$$
K=\frac{H+H^*}{2},\qquad
\Gamma=\frac{i(H-H^*)}{2},\qquad
H=K-i\Gamma.
\tag{2.1}
$$
Passivity means $\Gamma\succeq0$. With this convention, the decay matrix in [1] is $\Gamma_{\mathrm{Wiersig}}=2\Gamma$.

If $Hx=\lambda x$ with $x\ne0$, then
$$
\langle x,\Gamma x\rangle
=-\operatorname{Im}\lambda\,\|x\|^2.
\tag{2.2}
$$
Thus every eigenvalue lies in the closed lower half-plane. In this manuscript we assume that all eigenvalues lie strictly below the real axis. Denote their distinct values by
$$
\lambda_1,\ldots,\lambda_s,
\qquad
\gamma_j=-\operatorname{Im}\lambda_j>0.
\tag{2.3}
$$
There are no lossless real spectral points in the statements below.

Let $E_j$ be the generalized eigenspace of $\lambda_j$. The primary decomposition is an algebraic direct sum
$$
\mathbb C^n=E_1\dotplus\cdots\dotplus E_s.
\tag{2.4}
$$
Let $P_j$ be the projection onto $E_j$ along the other primary subspaces. These projections commute with $H$, sum to $I$, and satisfy $P_jP_k=0$ when $j\ne k$. They are generally not orthogonal.

Write the Jordan-block sizes at $\lambda_j$ in decreasing order as
$$
s_{j,1}\ge\cdots\ge s_{j,g_j}\ge1,
\qquad m_j=s_{j,1}.
\tag{2.5}
$$
Here $g_j=\dim\ker(H-\lambda_j I)$ is the geometric multiplicity. The minimal polynomial is
$$
\mu_H(z)=\prod_{j=1}^s(z-\lambda_j)^{m_j}.
\tag{2.6}
$$
The degree $D=\sum_jm_j$ may be smaller than $n$.

For $z$ outside the spectrum, nilpotence on each primary subspace gives the exact finite expansion
$$
(zI-H)^{-1}
=\sum_{j=1}^s\sum_{\ell=0}^{m_j-1}
\frac{(H-\lambda_j I)^\ell P_j}{(z-\lambda_j)^{\ell+1}}.
\tag{2.7}
$$
Indeed, on $E_j$ the product of $z-\lambda_j$ minus the nilpotent restriction with the indicated finite geometric series is the identity. Equation (2.7) then follows from (2.4).

Define the highest pole coefficient and its strength by
$$
A_j=(H-\lambda_j I)^{m_j-1}P_j,
\qquad \xi_j=\|A_j\|.
\tag{2.8}
$$
This includes $m_j=1$, where $A_j=P_j$. If several maximal Jordan blocks occur at $\lambda_j$, the rank of $A_j$ is their number. No rank-one assumption is made in the upper bound.

# 3. A contractive rational factor

For $\mu$ in the open lower half-plane, let $\eta=-\operatorname{Im}\mu>0$ and define
$$
B_\mu(H)=(H-\mu I)(H-\overline\mu I)^{-1}.
\tag{3.1}
$$
The inverse exists by (2.2).

**Lemma 3.1 (half-plane contraction).** If $H$ is passive, then
$$
\|B_\mu(H)\|\le1,
\tag{3.2}
$$
and
$$
(H-\overline\mu I)^*
\bigl[I-B_\mu(H)^*B_\mu(H)\bigr]
(H-\overline\mu I)
=4\eta\Gamma.
\tag{3.3}
$$
In particular,
$$
\operatorname{rank}\bigl[I-B_\mu(H)^*B_\mu(H)\bigr]
=\operatorname{rank}\Gamma.
\tag{3.4}
$$

*Proof.* Put $R=H-\overline\mu I$ and $Q=H-\mu I$. By definition,
$$
R^*\bigl[I-B_\mu(H)^*B_\mu(H)\bigr]R
=R^*R-Q^*Q.
$$
Expanding the right-hand side gives
$$
R^*R-Q^*Q
=(\mu-\overline\mu)(H^*-H)
=(-2i\eta)(2i\Gamma)
=4\eta\Gamma.
$$
This proves (3.3). Congruence by the invertible matrix $R$ preserves positive semidefiniteness and rank. Hence $I-B_\mu(H)^*B_\mu(H)\succeq0$, which is equivalent to (3.2), and (3.4) follows. $\square$

All factors $B_\mu(H)$ commute with one another and with the spectral projections, because they are rational functions of $H$ with denominators invertible on its spectrum. The scalar factor $(z-\mu)/(z-\overline\mu)$ is a standard half-plane Blaschke factor. Lemma 3.1 is the finite-matrix form of the familiar Cayley-contraction correspondence; it is not a new operator-theory principle.

# 4. Sharp spectral-isolation bound

For $j\ne k$ define
$$
\rho_{jk}
=\left|\frac{\lambda_j-\lambda_k}
{\lambda_j-\overline{\lambda_k}}\right|.
\tag{4.1}
$$
Since $\lambda_j\ne\lambda_k$ and both points are strictly in the lower half-plane,
$$
0\lt \rho_{jk}\lt 1.
\tag{4.2}
$$
To check the strict upper bound, write $\lambda_j=\omega_j-i\gamma_j$ and observe
$$
|\lambda_j-\overline{\lambda_k}|^2
-|\lambda_j-\lambda_k|^2
=4\gamma_j\gamma_k>0.
\tag{4.3}
$$

Set
$$
\mathcal K_j
=(2\gamma_j)^{m_j-1}
\prod_{k\ne j}\rho_{jk}^{-m_k}.
\tag{4.4}
$$
An empty product equals one.

**Theorem 4.1 (highest-pole bound).** Under the assumptions in Section 2,
$$
\xi_j\le\mathcal K_j\qquad(1\le j\le s).
\tag{4.5}
$$

*Proof.* Fix $j$ and form
$$
F_j
=B_{\lambda_j}(H)^{m_j-1}
\prod_{k\ne j}B_{\lambda_k}(H)^{m_k}.
\tag{4.6}
$$
Each factor is a contraction by Lemma 3.1, so submultiplicativity gives $\|F_j\|\le1$.

If $\ell\ne j$, the factor $B_{\lambda_\ell}(H)^{m_\ell}$ annihilates $E_\ell$, because its numerator is $(H-\lambda_\ell I)^{m_\ell}$ and its denominator is invertible. Thus $F_j$ is zero on every primary subspace except $E_j$.

On $E_j$, write $N=(H-\lambda_j I)|_{E_j}$, so $N^{m_j}=0$. In any expression $N^{m_j-1}q(N)$, with $q$ rational and regular at zero, only the constant term of $q$ survives. This follows either from the finite Taylor expansion modulo $N^{m_j}$ or by polynomial division by $z^{m_j}$ after inverting the denominator modulo that polynomial. Applying this observation to (4.6) yields
$$
F_j=c_jA_j,
\tag{4.7}
$$
where
$$
c_j
=(\lambda_j-\overline{\lambda_j})^{-(m_j-1)}
\prod_{k\ne j}
\left(\frac{\lambda_j-\lambda_k}
{\lambda_j-\overline{\lambda_k}}\right)^{m_k}.
\tag{4.8}
$$
For $m_j=1$, the same argument simply evaluates the remaining factors on the eigenspace. Since $|c_j|=\mathcal K_j^{-1}$, (4.7) and $\|F_j\|\le1$ prove (4.5). $\square$

The theorem uses the full set of distinct spectral points and their maximal chain lengths. It does not assume that a target exceptional point is isolated from the rest by an orthogonal decomposition. The possibly nonorthogonal projection $P_j$ is already contained in (4.7).

If the entire spectrum consists of a single point $\lambda$ with maximal chain length $m$, then
$$
\|(H-\lambda I)^{m-1}\|\le(2\gamma)^{m-1}.
\tag{4.9}
$$
The dimension may exceed $m$, and multiple chains are allowed. When $m=n$, (4.9) is the full-order bound of [1] after translating the decay convention. For additional spectral points, the product in (4.4) records how their locations enter the bound. It can diverge when distinct spectral points approach one another; a collision changes the relevant primary decomposition and cannot be treated by simply setting the corresponding denominator to zero.

# 5. A cyclic rank-one realization

We first construct an extremizer that has one Jordan chain at every specified spectral point. The triangular rank-one imaginary-part form below is a classical Livšic construction; see [7]. We reproduce it with the lower-half-plane sign convention to establish the exact coefficient formula rather than claim a new realization theorem.

Let $z_1,\ldots,z_D$ be a list containing $m_j$ copies of each $\lambda_j$. Set
$$
v_\ell=\sqrt{-\operatorname{Im}z_\ell}>0.
\tag{5.1}
$$
Define the upper-triangular matrix $H_\star$ by
$$
(H_\star)_{\ell k}
=\begin{cases}
z_\ell,&\ell=k,\\
-2iv_\ell v_k,&\ell\lt k,\\
0,&\ell>k.
\end{cases}
\tag{5.2}
$$
Direct calculation gives
$$
\Gamma_\star=\frac{i(H_\star-H_\star^*)}{2}=vv^*.
\tag{5.3}
$$
Thus $H_\star$ is passive with one independent dissipative direction, and its algebraic eigenvalue multiplicities are exactly the prescribed $m_j$.

**Lemma 5.1 (eigenspace compression).** For a passive $H$ and an eigenvalue $\lambda$ with $\gamma=-\operatorname{Im}\lambda>0$, let $U$ be an isometric inclusion of the eigenspace $\ker(H-\lambda I)$. Then
$$
U^*\Gamma U=\gamma I.
\tag{5.4}
$$
Consequently,
$$
\dim\ker(H-\lambda I)\le\operatorname{rank}\Gamma.
\tag{5.5}
$$

*Proof.* If $x$ and $y$ are eigenvectors with the same eigenvalue, then
$$
\langle x,\Gamma y\rangle
=\frac i2\bigl(\langle x,Hy\rangle-\langle Hx,y\rangle\bigr)
=\gamma\langle x,y\rangle.
$$
This proves (5.4). Its right-hand side has full rank on the eigenspace, and compression cannot increase rank, giving (5.5). $\square$

Applied to (5.3), the lemma shows that every eigenspace of $H_\star$ is one-dimensional. Therefore, at $\lambda_j$, the whole algebraic multiplicity $m_j$ belongs to one Jordan chain. In particular, its minimal polynomial is precisely (2.6).

**Proposition 5.2 (simultaneous cyclic saturation).** The construction (5.2) satisfies
$$
\|A_j(H_\star)\|=\mathcal K_j
\qquad\text{for every }j.
\tag{5.6}
$$

*Proof.* Let $R(z)=(zI-H_\star)^{-1}$. Since $H_\star^*=H_\star+2ivv^*$, the matrix determinant lemma gives
$$
1-2iv^*R(z)v
=\frac{\det(zI-H_\star^*)}{\det(zI-H_\star)}
=\prod_{k=1}^s
\left(\frac{z-\overline{\lambda_k}}{z-\lambda_k}\right)^{m_k}.
\tag{5.7}
$$
This is first an identity away from the spectrum and then an identity of rational functions. At $z=\lambda_j$, the coefficient of $(z-\lambda_j)^{-m_j}$ in the right-hand side is
$$
d_j
=(\lambda_j-\overline{\lambda_j})^{m_j}
\prod_{k\ne j}
\left(\frac{\lambda_j-\overline{\lambda_k}}
{\lambda_j-\lambda_k}\right)^{m_k}.
\tag{5.8}
$$
The corresponding coefficient on the left is $-2iv^*A_jv$. Hence
$$
|v^*A_jv|
=\frac12(2\gamma_j)^{m_j}
\prod_{k\ne j}\rho_{jk}^{-m_k}.
\tag{5.9}
$$
Because there is one Jordan chain at $\lambda_j$, the matrix $A_j$ has rank one. Also,
$$
(H_\star-\lambda_j I)A_j=0,
\qquad
A_j(H_\star-\lambda_j I)=0.
\tag{5.10}
$$
Choose unit vectors $r_j$ spanning $\operatorname{ran}A_j$ and $l_j$ spanning $\operatorname{ran}A_j^*$. By (5.10), they satisfy
$$
H_\star r_j=\lambda_jr_j,
\qquad H_\star^*l_j=\overline{\lambda_j}l_j.
\tag{5.11}
$$
The eigenvector identity (2.2), or its direct left-eigenvector version, gives
$$
|v^*r_j|^2=|v^*l_j|^2=\gamma_j.
\tag{5.12}
$$
Writing $A_j=\xi_je^{i\theta_j}r_jl_j^*$ now yields
$$
|v^*A_jv|=\gamma_j\xi_j.
\tag{5.13}
$$
Combine (5.9) and (5.13), and divide by $\gamma_j>0$, to obtain (5.6). $\square$

The proof of simultaneous saturation is specific to the explicit finite realization. It does not claim that all equality cases for arbitrary embedded spectra have been classified.

# 6. Every Jordan profile at the minimum loss rank

Fix arbitrary distinct lower-half-plane points $\lambda_j$ and arbitrary finite partitions $(s_{j,1},\ldots,s_{j,g_j})$ as in (2.5). Define
$$
q=\max_jg_j.
\tag{6.1}
$$

**Theorem 6.1 (simultaneous realization).** There exists a passive matrix with exactly these eigenvalues and Jordan blocks such that
$$
\operatorname{rank}\Gamma=q,
\qquad
\xi_j=\mathcal K_j\quad\text{for every }j.
\tag{6.2}
$$
Every passive realization of the same profile satisfies $\operatorname{rank}\Gamma\ge q$.

*Proof.* The lower bound follows by applying Lemma 5.1 at each spectral point.

For the construction, make layers indexed by $\ell=1,\ldots,q$. In layer $\ell$, include $s_{j,\ell}$ copies of $\lambda_j$ whenever $g_j\ge\ell$. Each layer is nonempty, since at least one spectral point has $q$ blocks. Apply (5.2) to the eigenvalue list of each layer, obtaining a passive matrix $H_\ell$ with rank-one decay. By Lemma 5.1, each spectral point present in a layer has exactly one Jordan block, whose size is its multiplicity in that layer.

Take the orthogonal direct sum
$$
H=H_1\oplus\cdots\oplus H_q.
\tag{6.3}
$$
Its Jordan profile is exactly the prescribed one, and its decay matrix has rank $q$. The first layer contains one maximal block of size $m_j$ at every spectral point. By Proposition 5.2, its highest pole coefficient at $\lambda_j$ has norm $\mathcal K_j$.

Spectral projections and highest pole coefficients of an orthogonal direct sum are the corresponding block sums. Consequently the coefficient for (6.3) has norm at least $\mathcal K_j$, because its restriction to the first layer has that norm. The universal upper bound in Theorem 4.1 supplies the reverse inequality. Thus every equality in (6.2) holds simultaneously. $\square$

The numerical value $q$ of the minimum rank is an instance of the classical minimum-defect-rank principle [5], transported through Lemma 3.1. The proof is reproduced to make the passive realization and simultaneous response attainment explicit. It should not be counted as an independently new minimum-rank theorem.

For a single spectral point, $q$ is the number of Jordan chains. A fragmented exceptional point with more than one chain therefore cannot have a globally rank-one decay matrix. It can nevertheless attain the same order-$m$ bound (4.9) as a single maximal chain. Global rank-one decay and maximum response are thus different conditions once fragmentation is allowed.

# 7. A loss-rank count of exact saturation

The product in (4.6) contains $D-1$ contraction factors, where $D=\sum_jm_j$. Their defect ranks are all $r=\operatorname{rank}\Gamma$. This gives more than a bound on the largest singular value.

**Lemma 7.1 (product defect).** For contractions $T_1,\ldots,T_L$ with $\operatorname{rank}(I-T_k^*T_k)\le r$, their product $T=T_1\cdots T_L$ satisfies
$$
\operatorname{rank}(I-T^*T)\le Lr.
\tag{7.1}
$$

*Proof.* For two factors,
$$
I-(AB)^*(AB)=(I-B^*B)+B^*(I-A^*A)B.
\tag{7.2}
$$
Both summands are positive semidefinite. Rank subadditivity and the fact that a congruence does not increase rank prove the two-factor inequality. Induction proves (7.1). For an empty product, $T=I$ and its defect has rank zero. $\square$

This is the elementary finite-dimensional defect estimate underlying results such as [9]. It is not a new general rank inequality.

**Theorem 7.2 (forced singular-value saturation).** For every spectral point, the normalized coefficient $A_j/\mathcal K_j$ has at least
$$
\max\{0,n-(D-1)r\}
\tag{7.3}
$$
singular values exactly equal to one. In particular, if $n>(D-1)r$, every spectral sector satisfies $\xi_j=\mathcal K_j$.

*Proof.* By (4.7), $F_j=c_jA_j$ with $|c_j|=\mathcal K_j^{-1}$. Its factors satisfy Lemma 7.1 by (3.4). Therefore $I-F_j^*F_j$ has nullity at least $n-(D-1)r$. Since $F_j$ is a contraction, this nullity is exactly the multiplicity of its singular value one, which is unchanged by multiplication by a unit complex scalar. $\square$

The strict inequality $n>(D-1)r$ is sufficient, not necessary, for saturation. Nor is (7.3) asserted to be the best count for every fixed Jordan profile. For example, the construction in Theorem 6.1 can saturate even when the lower count in (7.3) is zero. When $D=1$, the only spectral point is semisimple, so $H=\lambda I$, $A=I$ and all $n$ singular values equal one, consistent with the empty-product case.

The cyclic realization in Section 5 has $n=D$ and $r=1$. Theorem 7.2 therefore gives a second proof of its simultaneous saturation, avoiding the determinant calculation. The determinant proof is retained because it also provides the scalar channel coefficient (5.8). The relation to classical norm-one results for finite Blaschke products [8,9] must be retained in assessing this consequence.

# 8. Equality blocks for a single spectral point

Suppose now that $H=\lambda I+N$, with $N^m=0$, $N^{m-1}\ne0$ and $m\ge2$. Write $\beta=2\gamma=-2\operatorname{Im}\lambda>0$ and set
$$
C=N(N-i\beta I)^{-1}.
\tag{8.1}
$$
Lemma 3.1 makes $C$ a contraction. Since it is $N$ times an invertible polynomial in $N$, it is nilpotent with the same Jordan-block sizes. Inverting (8.1) gives
$$
N=-i\beta C(I-C)^{-1},\qquad
N^{m-1}=(-i\beta)^{m-1}C^{m-1}.
\tag{8.2}
$$
The second identity holds because all terms of degree at least $m$ vanish.

Let $S_m$ denote the backward truncated shift on $\mathbb C^m$, so $S_me_0=0$ and $S_me_k=e_{k-1}$ for $1\le k\lt m$. Define
$$
H_{\mathrm{opt},m}
=\lambda I_m-i\beta S_m(I-S_m)^{-1}.
\tag{8.3}
$$
The sum $S_m(I-S_m)^{-1}=S_m+\cdots+S_m^{m-1}$ has all strictly upper-triangular entries equal to one. Therefore $H_{\mathrm{opt},m}$ is the single-point realization of Section 5, with decay rank one.

**Theorem 8.1 (complete single-point equality blocks).** Let
$$
q_*=\dim\ker\bigl[I-(C^{m-1})^*C^{m-1}\bigr].
\tag{8.4}
$$
There is an orthogonal decomposition such that
$$
H\simeq
\bigl(H_{\mathrm{opt},m}\otimes I_{q_*}\bigr)\oplus H_0,
\tag{8.5}
$$
where the residual block is passive, has no other spectral point, and satisfies
$$
\|(H_0-\lambda I)^{m-1}\|\lt \beta^{m-1}
\tag{8.6}
$$
if it is nonempty. In particular, equality in (4.9) holds exactly when an optimal order-$m$ block occurs as an orthogonal reducing summand. The number $q_*$ is precisely the multiplicity of the singular value $\beta^{m-1}$ of $N^{m-1}$.

*Proof.* Let $\Delta=(I-C^*C)^{1/2}$ and $\mathcal E=\operatorname{ran}\Delta$. Define
$$
Vx=(\Delta x,\Delta Cx,\ldots,\Delta C^{m-1}x)
\in\mathcal E^m.
\tag{8.7}
$$
Telescoping gives
$$
\|Vx\|^2
=\sum_{k=0}^{m-1}\bigl(\|C^kx\|^2-\|C^{k+1}x\|^2\bigr)
=\|x\|^2.
\tag{8.8}
$$
Thus $V$ is an isometry. With $S=S_m\otimes I_{\mathcal E}$,
$$
VC=SV.
\tag{8.9}
$$
Hence $\mathcal M=\operatorname{ran}V$ is invariant under $S$.

For a unit vector $x$, equality $\|C^{m-1}x\|=1$ is equivalent to $Vx$ being supported only in its last coordinate: $S^{m-1}$ discards every other coordinate and preserves the norm of that last one. Put
$$
\mathcal L=\{d\in\mathcal E:e_{m-1}\otimes d\in\mathcal M\}.
\tag{8.10}
$$
It has dimension $q_*$ by (8.4). Invariance under $S$ implies
$$
\mathbb C^m\otimes\mathcal L\subseteq\mathcal M.
\tag{8.11}
$$
This subspace reduces $S$, since both $S$ and $S^*$ preserve it. Its orthogonal complement in $\mathcal M$ is consequently invariant under the restriction and its adjoint. Transporting this decomposition through $V$ gives
$$
C\simeq (S_m\otimes I_{q_*})\oplus C_0.
\tag{8.12}
$$
If the nonempty residual satisfied $\|C_0^{m-1}\|=1$, finite-dimensional norm attainment would supply an additional last-coordinate vector in (8.10), contradicting its definition. Thus its norm is strictly less than one. Applying the rational inverse in (8.2) gives (8.5)–(8.6), and the singular-value count follows from the second identity in (8.2). $\square$

The isometry (8.7) is a finite defect-space realization of a nilpotent contraction. This proof is a specialization of classical contraction-model structure [3,8], not an invention of a new dilation theory. What it clarifies for the present response problem is that equality requires an optimal reducing component, not global rank-one decay.

For $m=1$, $H=\lambda I$ and $A=I$; there is no defective eigenvalue, and the corresponding decomposition is simply $n$ scalar blocks. This case is excluded from Theorem 8.1 only to avoid calling a semisimple point an exceptional point.

Combining Theorems 7.2 and 8.1 gives $q_*\ge\max\{0,n-(m-1)r\}$. If the profile consists of $g$ blocks all of size $m$, and the loss rank takes its minimum $r=g$, then $n=mg$ and $q_*=g$. Every maximal block must be optimal. Unequal partitions behave differently, as the next example shows.

# 9. Minimum loss rank does not determine the response

For $0\lt a\le1$, put $b=\sqrt{1-a^2}$ and define a matrix on the orthonormal basis $e_1,e_2,e_3,e_4$ by
$$
Ce_2=e_1,\qquad Ce_4=ae_2+be_3,\qquad
Ce_1=Ce_3=0.
\tag{9.1}
$$
The two nonzero columns are orthonormal, so
$$
C^*C=\operatorname{diag}(0,1,0,1),\qquad
\operatorname{rank}(I-C^*C)=2.
\tag{9.2}
$$
Also $C^2e_4=ae_1$, all other images under $C^2$ vanish, and $C^3=0$. Thus
$$
\operatorname{rank}C=2,\quad \operatorname{rank}C^2=1,\quad
\|C^2\|=a.
\tag{9.3}
$$
These ranks give Jordan type $(3,1)$ for every $a>0$.

Fix $\lambda=\omega-i\gamma$ with $\gamma>0$ and define
$$
H=\lambda I-2i\gamma C(I-C)^{-1}.
\tag{9.4}
$$
An expansion of (9.4) gives
$$
\Gamma
=\gamma (I-C)^{-*}(I-C^*C)(I-C)^{-1}\succeq0.
\tag{9.5}
$$
Here $X^{-*}=(X^{-1})^*$. To verify (9.5), multiply both sides by $(I-C)^*$ and $I-C$; the numerator is $\gamma(I-C^*C)$. This also follows by reversing the congruence in Lemma 3.1. Hence $\operatorname{rank}\Gamma=2$.

The invertible polynomial relation in (9.4) preserves every nilpotent power rank, so $H$ has the same profile $(3,1)$ at $\lambda$. Its minimum possible loss rank is two by Lemma 5.1. Nevertheless,
$$
\|(H-\lambda I)^2\|=(2\gamma)^2a.
\tag{9.6}
$$
Thus the normalized response fills the entire interval $(0,1]$ at fixed eigenvalue, dimension, Jordan profile, minimum decay rank and total decay trace $4\gamma$. The positive eigenvalues and eigenvectors of $\Gamma$ are allowed to vary. The endpoint $a=0$ is not in this profile: it changes the Jordan type to $(2,2)$ and the maximal pole order to two.

For a rational check, $a=3/5$, $b=4/5$ and $\gamma=1$ give $\xi=12/5$, compared with the unconstrained sharp value four. This is an algebraic counterexample to a rank-only prediction, not evidence about noisy measurement performance.

# 10. The exact trimer frontier with the loss spectrum fixed

We now constrain the positive spectrum of the decay matrix rather than only its rank. This is a different optimization problem from Theorem 6.1.

Fix numbers $\mu_1\ge\mu_2\ge\mu_3\ge0$ with positive mean
$$
\gamma=\frac{\mu_1+\mu_2+\mu_3}{3}>0,
\tag{10.1}
$$
and a real $\omega$. Consider all passive $3\times3$ matrices $H$ whose only eigenvalue is $\lambda=\omega-i\gamma$, whose nilpotent part has index three, and whose decay eigenvalues are exactly $\mu_1,\mu_2,\mu_3$.

**Theorem 10.1 (fixed-loss-spectrum frontier).** If the three loss eigenvalues are not all equal, this class is nonempty and
$$
\max_H\|(H-\lambda I)^2\|
=2(\mu_1-\gamma)(\gamma-\mu_3).
\tag{10.2}
$$
If all three equal $\gamma$, the class is empty: no full-order exceptional point is possible.

*Proof of the upper bound.* Take a unitary Schur form $U^*HU=\lambda I+T$, with $T$ strictly upper triangular. Set
$$
G=\frac{U^*\Gamma U}{\gamma}
=I+\frac{i}{2\gamma}(T-T^*),\qquad
x_k=\frac{\mu_k}{\gamma}.
\tag{10.3}
$$
The matrix $G$ is positive semidefinite, has every diagonal entry equal to one, and has eigenvalues $x_1\ge x_2\ge x_3\ge0$ summing to three. Since
$$
T^2=T_{12}T_{23}e_1e_3^*,\qquad
T_{jk}=-2i\gamma G_{jk}\quad(j\lt k),
$$
we have
$$
\|(H-\lambda I)^2\|=4\gamma^2|G_{12}G_{23}|.
\tag{10.4}
$$
The Hermitian matrix
$$
Q=(x_1I-G)(G-x_3I)
\tag{10.5}
$$
is positive semidefinite: its eigenvalues are $(x_1-x_k)(x_k-x_3)\ge0$. Its middle diagonal entry is
$$
Q_{22}=(x_1-1)(1-x_3)-|G_{12}|^2-|G_{23}|^2\ge0.
\tag{10.6}
$$
The arithmetic–geometric mean inequality therefore gives
$$
|G_{12}G_{23}|
\le\frac{|G_{12}|^2+|G_{23}|^2}{2}
\le\frac{(x_1-1)(1-x_3)}2.
\tag{10.7}
$$
Equations (10.4) and (10.7) prove (10.2)'s upper bound. Equation (10.6) is the matrix variance bound associated with Bhatia–Davis [10]. We use this known inequality and do not claim it as a new extremal principle.

*Proof of attainability.* Since the spectrum is nonuniform and its mean is one, $x_1>1>x_3$. Put
$$
p=\frac{(x_1-1)(1-x_3)}2>0,\qquad d=1-x_2,
$$
and define
$$
G_\star=
\begin{pmatrix}
1&\sqrt p&d\\
\sqrt p&1&\sqrt p\\
d&\sqrt p&1
\end{pmatrix}.
\tag{10.8}
$$
The antisymmetric vector $(1,0,-1)$ has eigenvalue $1-d=x_2$. On the span of $(e_1+e_3)/\sqrt2$ and $e_2$, the matrix is
$$
\begin{pmatrix}
2-x_2&\sqrt{2p}\\
\sqrt{2p}&1
\end{pmatrix}.
\tag{10.9}
$$
Its trace is $3-x_2=x_1+x_3$. Its determinant is $2-x_2-2p=x_1x_3$, because $x_1+x_2+x_3=3$. Its eigenvalues are therefore exactly $x_1,x_3$. Consequently $G_\star\succeq0$ and has the required full spectrum, including repeated or zero eigenvalues.

Let $\operatorname{up}(G_\star)$ denote its strictly upper-triangular part and take
$$
H_\star=\lambda I-2i\gamma\operatorname{up}(G_\star).
\tag{10.10}
$$
Its decay is $\Gamma_\star=\gamma G_\star$. Its shifted matrix is nilpotent, and the product of its first-superdiagonal entries is $-4\gamma^2p\ne0$. Thus it is a genuine full-order exceptional point, and (10.4) reaches $4\gamma^2p$, exactly the right-hand side of (10.2).

*The excluded endpoint.* If $\mu_1=\mu_2=\mu_3=\gamma$, then $\Gamma=\gamma I$. Hence $H=K-i\gamma I$ is normal. If its only eigenvalue is $\omega-i\gamma$, the Hermitian matrix $K$ has only eigenvalue $\omega$ and must equal $\omega I$. Thus $H=\lambda I$, with nilpotent part zero. The zero value produced by the expression in (10.2) is a limiting value, not an attained maximum over a full-order-EP class. $\square$

At fixed $\gamma$, rank-one loss $(3\gamma,0,0)$ gives the unrestricted value $4\gamma^2$. The spectrum $(2\gamma,\gamma,0)$ gives half that value. A rank-two spectrum $(5\gamma/2,\gamma/2,0)$ gives $3\gamma^2$ despite having the same rank and trace. These examples quantify why the full loss eigenvalues carry information that rank alone discards.

Equality in the upper-bound argument requires $|G_{12}|=|G_{23}|$ and $Q_{22}=0$. Because $Q\succeq0$, the latter is equivalent to $Qe_2=0$: the middle coordinate's spectral measure is supported on the extremal loss eigenspaces. The construction (10.8) meets these conditions. This argument supplies the criterion and an explicit attaining family. The all-order result in Section 12 subsequently identifies the entire optimal unitary-equivalence class.

The same maximum holds even for any prescribed Hermitian loss matrix $\Gamma_0$ with this spectrum, provided the coherent part $K$ is unrestricted. Indeed, choose a unitary $W$ with $W\Gamma_\star W^*=\Gamma_0$ and set $H=WH_\star W^*$. This preserves the eigenvalue, Jordan index and response norm. Thus fixing the loss orientation, including requiring a specified diagonal loss matrix, does not by itself lower the maximum. Additional restrictions on $K$ relative to a fixed basis or interaction graph can change the feasible class and are outside the theorem.

![Analytical response frontiers. Left: the normalized response in the fixed-profile, minimum-rank family (9.1)–(9.6); the point at zero changes the Jordan profile. Right: the exact trimer maximum in (10.2), normalized by $(2\gamma)^2$, over admissible ordered loss spectra of mean $\gamma$. The isotropic corner is an excluded full-order-EP endpoint.](figures/response_frontiers.png)

The figure plots the proved expressions rather than a fitted law. It is regenerated by the accompanying verification script.

# 11. Worked examples and interpretation

## 11.1 A second-order exceptional point with a spectator mode

Take $\lambda_1=-i$, $m_1=2$, and $\lambda_2=-2i$, $m_2=1$. The construction is
$$
H_\star=
\begin{pmatrix}
-i&-2i&-2i\sqrt2\\
0&-i&-2i\sqrt2\\
0&0&-2i
\end{pmatrix},
\qquad
\Gamma_\star=
\begin{pmatrix}1\\1\\\sqrt2\end{pmatrix}
\begin{pmatrix}1&1&\sqrt2\end{pmatrix}.
\tag{11.1}
$$
Here $\rho_{12}=1/3$. Theorem 4.1 gives $\mathcal K_1=2\cdot3=6$ and $\mathcal K_2=3^2=9$. Directly,
$$
A_1=
\begin{pmatrix}
0&-2i&4i\sqrt2\\
0&0&0\\
0&0&0
\end{pmatrix},
\qquad \|A_1\|=6.
\tag{11.2}
$$
The spectral projection at $-2i$ is
$$
P_2=
\begin{pmatrix}6\sqrt2\\2\sqrt2\\1\end{pmatrix}
\begin{pmatrix}0&0&1\end{pmatrix},
\qquad \|P_2\|=9.
\tag{11.3}
$$
Thus both sectors attain their bounds. The isolated single-point order-two value $2\gamma_1=2$ is not a valid universal bound for this embedded coefficient; its missing factor is supplied by the spectator's spectral location.

## 11.2 Fragmentation at one spectral point

For an integer $r\ge1$, let $U_r$ have every strictly upper-triangular entry equal to one and all other entries zero. Put
$$
H_r=(\omega-i\gamma)I_r-2i\gamma U_r.
\tag{11.4}
$$
Its decay matrix is $\gamma$ times the all-ones matrix, so its rank is one. Its nilpotent part has index $r$, because the product of its first-superdiagonal entries is nonzero. The direct sum $H_3\oplus H_2$ has Jordan profile $(3,2)$ at $\omega-i\gamma$, decay rank two, and highest order-three coefficient norm $(2\gamma)^2$. This realizes the minimum number of loss channels for that fragmented profile.

## 11.3 What is fixed and what can vary

The spectrum and complete Jordan profile are fixed in Theorem 6.1. The coherent matrix $K$, the orientation of the loss directions, and the positive eigenvalues of $\Gamma$ are not fixed. The construction does not impose reciprocal coupling, nearest-neighbour geometry, a specified material platform, or a fixed loss spectrum. Such additional restrictions define different optimization problems.

The quantity $\mathcal K_j$ has units of frequency to the power $m_j-1$, matching $A_j$. Spectral-separation factors $\rho_{jk}^{-m_k}$ are dimensionless. In a single-point model, $\operatorname{tr}\Gamma=n\gamma$ follows from the trace of $H$, but a prescribed trace does not fix the full loss spectrum or spatial structure.

The result is about the highest Laurent coefficient. Deriving a uniform finite-perturbation eigenvalue region, a noise-limited estimation error, or a quantum Fisher-information bound requires additional assumptions and further analysis. In particular, a larger spectral response coefficient is not by itself a demonstrated precision advantage; this distinction is central in the sensing literature [6].

# 12. The exact complete-loss-spectrum frontier at every order

Throughout this section let $n\ge2$, $m=n-1$, and
$$
\mu_1\ge\cdots\ge\mu_n\ge0,\qquad
\gamma=\frac1n\sum_{j=1}^n\mu_j>0,\qquad
a_j=\mu_j-\gamma.
\tag{12.1}
$$
Assume the loss spectrum is nonuniform. Thus $a=(a_1,\ldots,a_n)$ is decreasing, nonzero, and has sum zero. Fix $\omega\in\mathbb R$ and $\lambda=\omega-i\gamma$. Write $\operatorname{up}(A)$ and $\operatorname{low}(A)$ for the strictly upper and strictly lower triangular parts of a matrix. The notation $\|\cdot\|_F$ denotes Frobenius norm; an unadorned norm remains the operator norm.

For $w=(w_1,\ldots,w_m)$ with every $w_i>0$, let $J(w)$ be the real symmetric matrix with zero diagonal and first off-diagonal entries $w_i$. For $d\in\mathbb R^n$, put
$$
B(w,d)=J(w)+\operatorname{diag}d,\qquad
f_a(B)=\sum_{j=1}^n a_j\lambda_j(B),
\tag{12.2}
$$
where $\lambda_1(B)\ge\cdots\ge\lambda_n(B)$ are the eigenvalues of the Hermitian matrix $B$. Define
$$
L(a)=
\min_{\substack{w_i>0,\ \prod_{i=1}^m w_i\ge1\\
                 d\in\mathbb R^n,\ \sum_{i=1}^n d_i=0}}
f_a(B(w,d)).
\tag{12.3}
$$
The variables in this normalized dual problem can be taken dimensionless. Then $L(a)$ has units of frequency.

**Theorem 12.1 (all-order fixed-spectrum optimum).** For every nonuniform loss spectrum in (12.1), the full-order exceptional-point class is nonempty, and
$$
\boxed{\displaystyle
\max_{\substack{H=K-i\Gamma,\ K=K^*,\ \operatorname{spec}\Gamma=\{\mu_j\}\\
                (H-\lambda I)^n=0,\ (H-\lambda I)^{n-1}\ne0}}
\|(H-\lambda I)^m\|
=\left(\frac{L(a)}m\right)^m.}
\tag{12.4}
$$
The problem (12.3) is convex, its positive minimum is attained, and its minimizer $(w_*,d_*)$ is unique with the displayed trace normalization. The product constraint is active. Let $B_*=B(w_*,d_*)$, and choose its real orthonormal eigenvectors $u_j$ in decreasing eigenvalue order. Then
$$
A_*=\sum_{j=1}^n a_j u_j u_j^{\mathsf T}
\tag{12.5}
$$
has spectrum exactly $a$, zero diagonal, and strictly positive adjacent entries satisfying
$$
(w_*)_i(A_*)_{i,i+1}=\frac{L(a)}{2m}.
\tag{12.6}
$$
An attaining Hamiltonian is
$$
H_*=\lambda I-2i\operatorname{up}(A_*).
\tag{12.7}
$$
The canonical matrix $A_*$ is unique after adjacent phases are normalized, is real symmetric and invariant under coordinate reversal, and determines all maximizing Hamiltonians up to unitary equivalence.

If all loss values are equal, the full-order class is empty. The value zero used later at the centered spectrum $a=0$ is a continuous extension, not a maximum over this empty class.

## 12.1 Reduction to a same-spectrum path product

Take a unitary Schur form of any feasible Hamiltonian,
$$
U^*HU=\lambda I+T,
$$
where $T$ is strictly upper triangular. The loss matrix in these coordinates has every diagonal entry equal to $\gamma$. Therefore
$$
A=U^*\Gamma U-\gamma I=\frac{i}{2}(T-T^*)
\tag{12.8}
$$
is Hermitian with zero diagonal and spectrum $a$. Conversely, any such $A$ gives a passive matrix by $T=-2i\operatorname{up}(A)$, since its loss is $\gamma I+A$ and has exactly the prescribed nonnegative eigenvalues.

There is only one length-$m$ increasing path through all $n$ coordinates. Thus
$$
T^m=(-2i)^m\left(\prod_{i=1}^m A_{i,i+1}\right)e_1e_n^*,
\qquad
\xi(A):=\|T^m\|=2^m\prod_{i=1}^m|A_{i,i+1}|.
\tag{12.9}
$$
The nilpotency index is $n$ exactly when every adjacent entry is nonzero. Choose diagonal-unitary phases recursively along the path to make these entries positive real. This preserves the diagonal, the full spectrum, and the objective. Zero edges yield zero response and can be included when deriving an upper bound; the positive optimizer constructed below has no zero edge.

The reduction itself is already present in the full-order argument of [1]. The issue now is optimizing its overlapping path product while retaining the entire spectrum.

## 12.2 Spectral support and a unique simple-spectrum support point

For every Hermitian $B$,
$$
f_a(B)=\max_{\operatorname{spec}A=a}\operatorname{tr}(BA).
\tag{12.10}
$$
Here and below the product trace of Hermitian matrices is real. We include the equality argument needed later. Write a spectral decomposition in flag form,
$$
A=a_nI+\sum_{k=1}^{n-1}(a_k-a_{k+1})P_k,
\tag{12.11}
$$
where $P_k$ is a rank-$k$ orthogonal projector onto a top spectral flag. If the eigenvalues of $B$ are $\beta_1\ge\cdots\ge\beta_n$, then
$$
\operatorname{tr}(BP_k)\le\sum_{j=1}^k\beta_j.
\tag{12.12}
$$
In an eigenbasis of $B$, the diagonal entries of a rank-$k$ orthogonal projector lie in $[0,1]$ and sum to $k$. Their linear sum against the decreasing $\beta_j$ is maximized by filling the first $k$ entries. Applying this to (12.11) proves (12.10), and a common eigenbasis attains it.

If $B$ has simple spectrum, equality in (12.12) forces $P_k$ to be its top-$k$ spectral projector. Apply this at every $k$ with $a_k>a_{k+1}$. Those projectors uniquely determine $A$ through (12.11), even when $a$ has repeated entries. The unique maximizer of (12.10) is then
$$
A_B=\sum_j a_j u_j u_j^*.
\tag{12.13}
$$
This support structure is classical spectral convexity [11].

Every $B(w,d)$ with positive $w$ has simple spectrum. An eigenvector of a real symmetric tridiagonal matrix with nonzero first off-diagonal is determined recursively by its first coordinate. If that coordinate were zero, the first row and then all later rows would force the vector to vanish. Every eigenspace has dimension at most one; real symmetry makes the matrix diagonalizable.

Differentiating a simple eigenvalue, or differentiating its normalized eigenvector equation and taking an inner product, gives
$$
Df_a(B)[E]=\operatorname{tr}(A_BE),\qquad
\frac{\partial f_a}{\partial d_i}=(A_B)_{ii},\qquad
\frac{\partial f_a}{\partial w_i}=2(A_B)_{i,i+1}.
\tag{12.14}
$$
At a real symmetric Jacobi matrix the eigenvectors and $A_B$ in these formulas are real.

## 12.3 Convexity, coercivity, and active normalization

Equation (12.10) shows that $f_a$ is a maximum of linear functions and therefore convex. The constraint on $w$ is
$$
-\sum_{i=1}^m\log w_i\le0,
$$
which is convex on the positive orthant. The remaining trace condition is affine. Thus (12.3) is a convex problem in its original variables $(w,d)$.

Set
$$
\alpha_k=\sum_{j=1}^k a_j\quad(1\le k\lt n),\qquad
\alpha_{\min}=\min_{1\le k\lt n}\alpha_k.
\tag{12.15}
$$
Every proper top partial sum is strictly positive. Indeed, monotonicity and zero total sum first give nonnegativity. If a proper top sum vanished, the means of the top and bottom blocks would both be zero, while every top entry is at least every bottom entry. Equality of these means forces every entry to be equal, contradicting nonuniformity.

For any trace-zero Hermitian $B$, summation by parts yields
$$
f_a(B)
=\sum_{k=1}^{n-1}\alpha_k(\beta_k-\beta_{k+1})
\ge\alpha_{\min}(\beta_1-\beta_n)
\ge\frac{\alpha_{\min}}{\sqrt n}\|B\|_F.
\tag{12.16}
$$
Zero lies between the extreme eigenvalues, so every $|\beta_j|$ is at most their range, proving the last inequality.

The feasible set is nonempty: take $w_i=1$ and $d_i=0$. A bounded objective sublevel bounds $\|B\|_F$ by (12.16), and hence bounds all weights and diagonal potentials. Since their product is at least one, each positive weight is also bounded away from zero on that sublevel. A minimizing sequence therefore has a feasible convergent subsequence. A feasible $B$ is nonzero, so (12.16) gives $L(a)>0$.

At a minimum the product is one. If $\prod_iw_i>1$, scale both $w$ and $d$ by
$$
s=\left(\prod_iw_i\right)^{-1/m}\lt 1.
$$
The new product is one, the trace condition is retained, and homogeneity reduces the positive objective to $sf_a(B)$. This contradicts minimality.

## 12.4 Stationarity recovers an exact-spectrum maximizer

Let $(w_*,d_*)$ minimize (12.3), and form $A_*$ by (12.5). Vary the diagonal potentials in every direction whose coordinate sum is zero. Formula (12.14) forces every diagonal entry of $A_*$ to be the same. Their sum is $\sum_ja_j=0$, so every diagonal entry vanishes.

Next vary the logarithms of the positive weights while keeping their sum zero. The product remains one. Equation (12.14) forces
$$
2(w_*)_i(A_*)_{i,i+1}=c
\tag{12.17}
$$
for a common real number $c$. For $m=1$ there is only one such quantity, and the same following trace identity applies. Since $A_*$ is the support maximizer,
$$
L(a)=\operatorname{tr}(B_*A_*)
=2\sum_{i=1}^m(w_*)_i(A_*)_{i,i+1}=mc.
\tag{12.18}
$$
Thus $c=L(a)/m>0$, proving (12.6). The eigenvalues of $A_*$ are exactly $a$, rather than a vector majorized by $a$. Hence $\gamma I+A_*$ has exactly the prescribed nonnegative loss spectrum, and all adjacent entries are positive. The Hamiltonian (12.7) is a genuine full-order exceptional point, with
$$
\xi(A_*)=
2^m\prod_i\frac{L(a)}{2m(w_*)_i}
=\left(\frac{L(a)}m\right)^m.
\tag{12.19}
$$

## 12.5 Global upper bound and dual certificates

For an arbitrary zero-diagonal same-spectrum Hermitian $A$, make its adjacent entries $x_i\ge0$ by diagonal phases. At every dual-feasible $(w,d)$,
$$
2\sum_iw_ix_i=\operatorname{tr}(BA)\le f_a(B).
\tag{12.20}
$$
Weighted arithmetic–geometric mean then gives
$$
\prod_i x_i
\le\frac1{\prod_iw_i}
\left(\frac{f_a(B)}{2m}\right)^m.
\tag{12.21}
$$
At the minimizing weights the product is one. Equations (12.19)–(12.21) prove the exact optimum (12.4).

The same calculation gives an upper certificate from any specified positive weights and diagonal potential; a same-spectrum zero-diagonal construction gives a lower certificate. Equality is obtained by the recovered optimizer. An approximate eigenvalue list or an optimizer success flag does not replace exact spectral feasibility or certified numerical enclosures.

## 12.6 Uniqueness, reversal symmetry, and the fixed-loss orbit

Let $A'$ be any global maximizer, with its adjacent entries normalized positive. Equality of its response with (12.19) forces equality in both (12.20) and (12.21) for $B_*$. It therefore attains the support maximum of the simple-spectrum matrix $B_*$. By Section 12.2 that point is unique: $A'=A_*$.

This proves uniqueness even among complex Hermitian matrices. Real symmetry follows from the Jacobi construction. If $Re_i=e_{n+1-i}$ is coordinate reversal, then $RA_*R$ has the same spectrum, zero diagonal, positive adjacent entries, and the same adjacent product. Uniqueness gives
$$
RA_*R=A_*.
\tag{12.22}
$$
Every maximizing Hamiltonian is unitarily equivalent to (12.7), since Schur reduction followed by path-phase normalization recovers precisely $A_*$ and thus precisely $-2i\operatorname{up}(A_*)$.

If a particular loss matrix $\Gamma_0$ is fixed, conjugate one optimizer to have this loss. Any other optimum with the same $\Gamma_0$ is obtained by a unitary commuting with $\Gamma_0$: unitary equivalence of the Hamiltonians also intertwines their anti-Hermitian parts. Conversely such conjugation preserves the loss and the optimum. Thus the fixed-loss optimizing family is one orbit under the unitary commutant of $\Gamma_0$. When its eigenvalues are simple and its ordered eigenbasis is fixed, this commutant consists exactly of diagonal phases.

The dual minimizer is also unique. Suppose two minimizing weight vectors differ. Their arithmetic midpoint has product strictly greater than one by strict concavity of the sum of logarithms, whereas convexity of $f_a$ makes its objective at most $L(a)$. Scaling this midpoint to product one would make the objective strictly less than $L(a)$, a contradiction. The weight vectors therefore agree. Each minimizing support gradient is the unique $A_*$. Since $A_*$ commutes with each dual matrix, it commutes with their diagonal difference. A diagonal matrix commuting with a matrix having every adjacent entry nonzero must have equal consecutive diagonal entries. The trace normalization then forces the difference to vanish. The minimizing $B_*$ is unique, and reflection gives $RB_*R=B_*$ as well.

Finally, if the loss spectrum is uniform, $\Gamma=\gamma I$ and $H=K-i\gamma I$ is normal. If its only eigenvalue is $\omega-i\gamma$, then the Hermitian $K$ equals $\omega I$. Such a matrix cannot be a full-order exceptional point for $n\ge2$. This completes the proof of Theorem 12.1. $\square$

# 13. A reciprocal realization with independent losses

The unrestricted Hermitian coherent part in Theorem 12.1 can be replaced, at the optimum, by a real symmetric reciprocal one after choosing an orthonormal loss eigenbasis. This is an existence statement for a graph selected by the construction.

**Theorem 13.1 (connected bipartite optimal realization).** Every nonuniform prescribed nonnegative loss spectrum admits a full-order response optimizer with diagonal loss, real symmetric coherent coupling, common coherent diagonal $\omega$, and a connected bipartite interaction graph. Its two parts have sizes $\lceil n/2\rceil$ and $\lfloor n/2\rfloor$, so it has at most $\lfloor n^2/4\rfloor$ coherent edges.

*Proof.* In the canonical coordinates of Section 12,
$$
\Gamma_*=\gamma I+A_*,
\qquad
K_*-\omega I=-i\bigl(\operatorname{up}(A_*)-\operatorname{low}(A_*)\bigr).
\tag{13.1}
$$
The first is real symmetric. The second is purely imaginary Hermitian. Reversal commutes with $\Gamma_*$ and anticommutes with $K_*-\omega I$ because it exchanges strictly upper and lower parts. Use a real orthogonal basis splitting the two eigenspaces of reversal, of dimensions $\lceil n/2\rceil$ and $\lfloor n/2\rfloor$, and then diagonalize the real symmetric loss inside each of those spaces. The loss becomes diagonal, and the coherent part has the form
$$
\begin{pmatrix}0&iC\\-iC^{\mathsf T}&0\end{pmatrix}
\tag{13.2}
$$
for a real matrix $C$. Multiplying one parity block by the constant phase $i$ converts (13.2) to a real symmetric matrix and leaves the diagonal loss unchanged. All coherent diagonal entries remain $\omega$.

Its interaction graph must be connected. If it were disconnected, both the coherent matrix and the diagonal loss would have a common nontrivial coordinate block decomposition. The Hamiltonian would be a direct sum of at least two nonempty blocks, each with sole eigenvalue $\lambda$. Its nilpotency index could then be no larger than the largest block dimension, which is less than $n$. This contradicts the attained full-order exceptional point. $\square$

This theorem does not assert feasibility or optimality on every prescribed graph. It also imposes no restriction on signs or upper bounds of the reciprocal couplings. Section 16 addresses allowed graphs when the independent loss matrix is fixed and has simple spectrum.

# 14. Strict spectral resource ordering

Define the frequency-scale response
$$
q(a)=\frac{L(a)}m=\xi_*(a)^{1/m}.
\tag{14.1}
$$
It is the $m$th root of a highest-pole strength, not a signal-to-noise ratio. When discussing centered spectra abstractly, use the cone of decreasing zero-sum vectors and extend $q(0)=0$.

For two decreasing zero-sum vectors, write $b\prec a$ when
$$
\sum_{j=1}^k b_j\le\sum_{j=1}^k a_j
\quad(1\le k\lt n).
\tag{14.2}
$$
This explicit convention avoids differing terminology for majorization.

**Theorem 14.1 (strict ordering, concavity, and continuity).** The function $q$ is positively homogeneous and concave on this ordered cone. If $b\prec a$ and $b\ne a$, then $q(b)\lt q(a)$. Adding the same uniform loss to all $\mu_j$ leaves $q$ unchanged. For nonzero $a,b$, let
$$
r_-=\min_{1\le k\lt n}
\frac{\sum_{j=1}^k b_j}{\sum_{j=1}^k a_j},
\qquad
r_+=\max_{1\le k\lt n}
\frac{\sum_{j=1}^k b_j}{\sum_{j=1}^k a_j}.
\tag{14.3}
$$
Then
$$
r_-q(a)\le q(b)\le r_+q(a).
\tag{14.4}
$$
In particular $q$ is continuous, including at its extended uniform endpoint.

*Proof.* The feasible dual set is independent of $a$, and its fixed-matrix objective $f_a(B)$ is linear in the ordered vector $a$. An infimum of linear functions is concave; homogeneity follows from the same expression. Centering the loss values explains invariance under added uniform loss.

To prove strictness directly, use the minimizing $B_*(a)$ and its strictly decreasing eigenvalues $\beta_j$. Summation by parts gives
$$
f_a(B_*)-f_b(B_*)
=\sum_{k=1}^{n-1}
\left(\sum_{j=1}^k a_j-\sum_{j=1}^k b_j\right)
(\beta_k-\beta_{k+1})>0.
\tag{14.5}
$$
Every term is nonnegative, and at least one is positive because $a\ne b$. For $b\ne0$, $L(b)\le f_b(B_*)\lt L(a)$. If $b=0$, the same strict conclusion follows from $L(a)>0$ and the extension $q(0)=0$.

The partial sums of every nonzero vector in the cone are positive by Section 12.3. Definition (14.3) therefore yields $r_-a\prec b\prec r_+a$. Homogeneity and monotonicity prove (14.4). As $b$ tends to a fixed nonzero $a$, both ratios tend to one, proving continuity there. At zero, every same-spectrum feasible $A$ satisfies $|A_{ij}|\le\|a\|_\infty$, so (12.9) gives $q(a)\le2\|a\|_\infty$. The extension is continuous at zero. $\square$

Spectral majorization and the convex hull of a unitary orbit are classical [11]. The theorem applies them to the exact response frontier and establishes strictness through the simple Jacobi support. Concentrating a fixed total loss increases the optimum whenever the two spectra are comparable by majorization. This conclusion is more discriminating than loss rank alone, but it does not totally order incomparable spectra.

# 15. Quantitative stability of fixed-spectrum optimal devices

Let $\beta_1>\cdots>\beta_n$ be the eigenvalues of the unique minimizing $B_*$. The prescribed centered loss values may repeat. Define
$$
c(a)=\min_{\{i:a_i>a_{i+1}\}}
\frac{\beta_i-\beta_{i+1}}{a_i-a_{i+1}}>0.
\tag{15.1}
$$
The index set is nonempty because the loss is nonuniform. No artificial gap is imposed between repeated loss eigenvalues.

**Theorem 15.1 (near-optimality forces operator closeness).** For every same-spectrum zero-diagonal Hermitian $A$, choose diagonal phases making the successive path entries nonnegative. In those coordinates,
$$
\|A-A_*\|_F^2
\le\frac{2m}{c(a)}
\left(q(a)-\xi(A)^{1/m}\right),
\qquad
\xi(A)=2^m\prod_{i=1}^m|A_{i,i+1}|.
\tag{15.2}
$$
Equivalently, for every feasible Hamiltonian $H$ there is a unitary $V$ such that
$$
\|H-VH_*V^*\|_F^2
\le\frac{4m}{c(a)}
\left(q(a)-\|(H-\lambda I)^m\|^{1/m}\right).
\tag{15.3}
$$

*Proof.* In their common eigenbasis, $B_*-c(a)A_*$ has eigenvalues $\beta_i-c(a)a_i$. These remain decreasing by (15.1), including across repeated loss values. The spectral-support identity therefore implies
$$
\operatorname{tr}\bigl[(B_*-cA_*)(A_*-A)\bigr]\ge0.
\tag{15.4}
$$
Since $A$ and $A_*$ have the same spectrum,
$$
\operatorname{tr}\bigl[A_*(A_*-A)\bigr]
=\frac12\|A-A_*\|_F^2.
$$
It follows that
$$
L(a)-\operatorname{tr}(B_*A)
\ge\frac12c(a)\|A-A_*\|_F^2.
\tag{15.5}
$$
The product-one weights and nonnegative adjacent entries give
$$
\operatorname{tr}(B_*A)
=2\sum_i(w_*)_iA_{i,i+1}
\ge m\,\xi(A)^{1/m}.
\tag{15.6}
$$
Combine this with $L=mq$ to obtain (15.2).

In common Schur and path-phase coordinates, the Hamiltonian difference is $-2i\operatorname{up}(A-A_*)$. The matrix before taking the upper part is Hermitian with zero diagonal, so
$$
\|-2i\operatorname{up}(A-A_*)\|_F^2
=2\|A-A_*\|_F^2.
$$
Undoing the unitary coordinates proves (15.3). If an edge is zero, phases can still make every nonzero edge nonnegative, and the argument applies with $\xi(A)=0$. $\square$

The coordinate choice in (15.3) is essential. This is closeness to an optimal unitary orbit at the same spectrum. It does not say that the same entries in an already prescribed laboratory basis are close without a conjugation, nor that an arbitrary perturbation preserves the exceptional point. The constant is explicit once the convex dual optimizer is known; no optimality claim is made for the constant itself.

# 16. Independent fixed losses and forbidden coherent couplings

Assume in this section that the prescribed loss spectrum is simple,
$$
\mu_1>\cdots>\mu_n\ge0,\qquad
\Gamma_0=\operatorname{diag}(\mu_1,\ldots,\mu_n).
\tag{16.1}
$$
Let $H_c=K_c-i\Gamma_0$ be one real reciprocal optimum from Theorem 13.1, in this ordered loss basis. Its coherent diagonal entries equal $\omega$. Put
$$
g=\min_i(\mu_i-\mu_{i+1})>0,\qquad
r=\|H_c-\lambda I\|,\qquad
C=1+\frac{2\sqrt2\,r}{g}.
\tag{16.2}
$$

An undirected allowed-edge graph $G$ permits a coherent entry on an edge to be zero, but requires both directions of each forbidden off-diagonal entry to vanish. Define
$$
\sigma_G^2=
2\sum_{\substack{i\lt j\\\{i,j\}\notin E(G)}}|(K_c)_{ij}|^2.
\tag{16.3}
$$
This quantity is independent of the diagonal phases used to represent the fixed-loss optimum.

**Theorem 16.1 (exact allowed-graph criterion and quantitative loss).** A graph $G$ can attain the unconstrained fixed-spectrum optimum at the fixed matrix $\Gamma_0$ if and only if it contains the off-diagonal support of $K_c$. Every feasible full-order exceptional point supported on $G$, even allowing complex Hermitian coherent couplings, satisfies
$$
\|(H-\lambda I)^m\|^{1/m}
\le q(a)-\frac{c(a)\sigma_G^2}{4mC^2}.
\tag{16.4}
$$
The assertion applies to each feasible exceptional point; it does not assert that every graph has one.

*Proof of the criterion.* Section 12.6 identifies every global optimum as a unitary conjugate of $H_c$. Keeping the same simple $\Gamma_0$ forces the conjugating unitary to commute with $\Gamma_0$, hence to be diagonal phase in this basis. Such conjugation preserves the zero pattern and magnitudes of every off-diagonal coherent entry. This proves necessity. If the support is allowed, $H_c$ itself proves sufficiency.

*Proof of the bound.* Apply (15.3) relative to $H_c$, and let
$$
\delta=\|H-UH_cU^*\|_F
$$
for the unitary supplied there. Taking an anti-Hermitian part is a contraction in Frobenius norm, so
$$
\|\Gamma_0-U\Gamma_0U^*\|_F\le\delta.
\tag{16.5}
$$
Multiply by $U$ to express the left side as the norm of $\Gamma_0U-U\Gamma_0$. Entrywise,
$$
g^2\sum_{i\ne j}|U_{ij}|^2
\le\sum_{i,j}(\mu_i-\mu_j)^2|U_{ij}|^2
\le\delta^2.
\tag{16.6}
$$

Choose a diagonal unitary $D$ whose $i$th entry is the phase of $U_{ii}$, choosing an arbitrary unit phase if that entry is zero. Since $(1-x)^2\le1-x^2$ for $0\le x\le1$ and each row of a unitary has squared norm one,
$$
\|U-D\|_F^2
\le2\sum_{i\ne j}|U_{ij}|^2
\le\frac{2\delta^2}{g^2}.
\tag{16.7}
$$
The scalar $\lambda I$ cancels in a difference of unitary conjugates. Applying the triangle inequality to $N_c=H_c-\lambda I$ yields
$$
\|H-DH_cD^*\|_F
\le\delta+2r\|U-D\|_F
\le C\delta.
\tag{16.8}
$$
On each forbidden edge, $H$ has zero off-diagonal entries because its loss is diagonal and that coherent coupling is forbidden. The two corresponding entries of $DH_cD^*$ retain magnitude $|(K_c)_{ij}|$. Hence the left side of (16.8) is at least $\sigma_G$. Combine
$$
\sigma_G^2\le C^2\delta^2
\le C^2\frac{4m}{c(a)}
\left(q(a)-\|(H-\lambda I)^m\|^{1/m}\right)
$$
to obtain (16.4). No small-$\delta$ assumption was used. $\square$

Repeated loss values give a larger unitary commutant. The orbit classification of Section 12.6 still holds, but rotations within repeated-loss eigenspaces can change individual coherent entries. The simple-spectrum support criterion and gap (16.4) are not asserted for that case.

# 17. A complete loss family requiring quadratically many couplings

Let
$$
\theta=\frac{\pi}{n+1},\qquad
t>0,\qquad
\gamma\ge2t\cos\theta,\qquad
\mu_j=\gamma+2t\cos(j\theta),\quad 1\le j\le n.
\tag{17.1}
$$
These loss values are distinct, nonnegative, and have mean $\gamma$. If $S$ is the upper shift, then $A_0=t(S+S^{\mathsf T})$ has centered eigenvalues $a_j=2t\cos(j\theta)$, with orthonormal eigenvectors
$$
v_j(\ell)=\sqrt{\frac2{n+1}}\sin(\ell j\theta).
\tag{17.2}
$$

**Theorem 17.1 (necessary complete bipartite architecture).** The exact response optimum for (17.1) is
$$
\xi_*=(2t)^{n-1}.
\tag{17.3}
$$
With the physical loss fixed diagonal, every global optimum has precisely $\lfloor n^2/4\rfloor$ nonzero coherent off-diagonal pairs. In the decreasing loss ordering these are exactly the pairs with $j+k$ odd. Their magnitudes are
$$
|(K_c)_{jk}|=
\frac{4t}{n+1}
\frac{\sin(j\theta)\sin(k\theta)}
{|\cos(j\theta)-\cos(k\theta)|},
\qquad j+k\ \text{odd}.
\tag{17.4}
$$
The support is the complete bipartite graph with part sizes $\lceil n/2\rceil$ and $\lfloor n/2\rfloor$. For $n\ge4$, no tree architecture attains this optimum, for any assignment of these distinct loss values to its vertices. A graph missing required edges obeys the explicit bound (16.4).

*Proof of the optimum and canonical equality.* Every zero-diagonal Hermitian matrix with this centered spectrum satisfies
$$
\sum_{i\lt j}|A_{ij}|^2
=\frac12\operatorname{tr}(A^2)
=(n-1)t^2.
\tag{17.5}
$$
Its adjacent squared entries are a subset of this sum. Arithmetic–geometric mean gives
$$
\prod_{i=1}^{n-1}|A_{i,i+1}|\le t^{n-1}.
\tag{17.6}
$$
Equality requires all nonadjacent entries to vanish and all adjacent magnitudes to equal $t$. After path phases are fixed this is exactly $A_0$. Its upper nilpotent part is $-2itS$, of index $n$, and its highest power has norm $(2t)^{n-1}$, proving (17.3).

*Proof of the physical support.* In the Schur coordinates the centered coherent matrix is $-it(S-S^{\mathsf T})$. Write $C_0=S-S^{\mathsf T}$. Direct multiplication gives
$$
[t(S+S^{\mathsf T}),C_0]
=-2t\operatorname{diag}(1,0,\ldots,0,-1).
\tag{17.7}
$$
The eigenvectors (17.2) obey $v_j(n)=(-1)^{j+1}v_j(1)$. In their basis, for $j\ne k$,
$$
(a_j-a_k)(\widehat C_0)_{jk}
=-2t\bigl(v_j(1)v_k(1)-v_j(n)v_k(n)\bigr).
\tag{17.8}
$$
The centered spectrum is simple. The right side is zero when $j+k$ is even. For odd $j+k$, division by $a_j-a_k=2t(\cos(j\theta)-\cos(k\theta))$ gives
$$
(\widehat C_0)_{jk}
=-\frac4{n+1}
\frac{\sin(j\theta)\sin(k\theta)}
{\cos(j\theta)-\cos(k\theta)}.
\tag{17.9}
$$
Multiplication by $-it$ proves (17.4). The numerators are all positive in the indicated range and the denominators are nonzero. The diagonal entries vanish because $\widehat C_0$ is real skew-symmetric. A constant phase on one parity class makes the coherent couplings real symmetric without changing the diagonal loss.

The fixed-loss classification shows that every other optimum preserves this support. There are $\lfloor n^2/4\rfloor$ opposite-parity pairs. For $n\ge4$ this exceeds $n-1$, and the complete bipartite graph contains a cycle, so it cannot fit inside a tree. Relabeling the distinct loss values cannot remove this obstruction. $\square$

For this family the minimizing dual is $B_*=S+S^{\mathsf T}$: all its weights are one and its diagonal is zero. Its ordered support maximizer is $A_0=tB_*$, and all weighted adjacent entries agree, so the upper bound and attainment conditions of Section 12 coincide. Consequently
$$
c(a)=\frac1t,\qquad r=2t,
\tag{17.10}
$$
making every constant in (16.4) explicit once the missing edges are specified. This is an architectural requirement for maximizing the stated coefficient; it is not a general sensing advantage of dense networks.

# 18. Exact spectral families and an endpoint-only obstruction

## 18.1 Two centered loss deviations at arbitrary order

**Theorem 18.1.** For $0\lt d\le\gamma$ and complete spectrum
$$
\left(\gamma+d,\underbrace{\gamma,\ldots,\gamma}_{n-2},\gamma-d\right),
\tag{18.1}
$$
the exact full-order maximum is
$$
\boxed{\displaystyle
\xi_*=\frac12\left(\frac{4d}{n-1}\right)^{n-1}.}
\tag{18.2}
$$

*Proof.* Every feasible centered matrix can be written
$$
A=d(uu^*-vv^*),\qquad
\|u\|=\|v\|=1,\qquad u^*v=0.
\tag{18.3}
$$
Zero diagonal gives $|u_i|^2=|v_i|^2=p_i$, with $\sum_ip_i=1$. Each adjacent entry therefore satisfies $|A_{i,i+1}|\le2d\sqrt{p_ip_{i+1}}$, so
$$
\prod_{i=1}^m|A_{i,i+1}|
\le(2d)^m\sqrt{p_1p_n}\prod_{i=2}^{n-1}p_i.
\tag{18.4}
$$
The endpoint exponents in the probability product are $1/2$, the interior exponents are one, and their total is $m$. Weighted arithmetic–geometric mean shows that its maximum is
$$
\frac1{2m^m},
\qquad
p_1^0=p_n^0=\frac1{2m},\qquad
p_i^0=\frac1m\quad(2\le i\le n-1).
\tag{18.5}
$$
For example, divide each $p_i$ by the normalized exponent $p_i^0$ and apply the weighted inequality $\prod_i(p_i/p_i^0)^{p_i^0}\le\sum_ip_i=1$; equality forces $p_i=p_i^0$. Multiplication of (18.4) by the additional factor $2^m$ in (12.9) gives (18.2).

To attain it, take $u_i=\sqrt{p_i^0}$ and $v_i=(-1)^{i-1}\sqrt{p_i^0}$. In a path, each parity class has total degree $m$, while $p_i^0$ is the degree of vertex $i$ divided by $2m$. Each parity therefore has total mass $1/2$, proving $u^*v=0$ for every $n$, including both parities and $n=2$. The adjacent entries are $2d\sqrt{p_i^0p_{i+1}^0}>0$. Equations (18.3) and (12.7) then give the exact prescribed loss spectrum and a genuine full-order exceptional point. $\square$

There is an exact deficit identity in this family. At positive response every $p_i$ is positive. Use diagonal phases to make $u_i=\sqrt{p_i}$, and write $v_i=e^{i\vartheta_i}\sqrt{p_i}$. Direct substitution gives
$$
\log\frac{\xi_*}{\xi}
=mD(p^0\Vert p)
-\sum_{i=1}^m
\log\left|\sin\frac{\vartheta_i-\vartheta_{i+1}}2\right|,
\tag{18.6}
$$
where
$$
D(p^0\Vert p)=\sum_i p_i^0\log\frac{p_i^0}{p_i}
$$
uses natural logarithms. Nonnegativity of $D$ follows from $\log x\le x-1$ after weighting by $p_i^0$, and all the remaining terms in (18.6) are nonnegative. Equality holds exactly at the weights (18.5) and alternating successive phases modulo $2\pi$, up to diagonal-unitary phases. For $0\lt \varepsilon\lt 1$ and $\xi/\xi_*\ge1-\varepsilon$,
$$
D(p^0\Vert p)\le-\frac{\log(1-\varepsilon)}m,
\qquad
\left|\sin\frac{\vartheta_i-\vartheta_{i+1}}2\right|
\ge1-\varepsilon
\quad\text{for every }i.
\tag{18.7}
$$
These are statements about spectral-vector weights and relative phases. Their operator consequence is supplied separately by Theorem 15.1.

## 18.2 A balanced four-mode loss spectrum

**Theorem 18.2.** For $0\lt d\le\gamma$ and spectrum
$$
(\gamma+d,\gamma+d,\gamma-d,\gamma-d),
\tag{18.8}
$$
the exact response maximum is
$$
\boxed{\displaystyle \xi_*=\frac{16d^3}{3\sqrt3}.}
\tag{18.9}
$$

*Proof.* Write $A=dW$, where $W$ is a zero-diagonal Hermitian involution. Put $x=|W_{12}|$, $y=|W_{23}|$, and $z=|W_{34}|$. The second and third diagonal entries of $W^2=I$ imply
$$
x^2+y^2\le1,\qquad y^2+z^2\le1.
\tag{18.10}
$$
Thus $xyz\le y(1-y^2)\le2/(3\sqrt3)$ for $0\le y\le1$. Equality is attained by
$$
W=
\begin{pmatrix}
0&\sqrt{2/3}&0&-\sqrt{1/3}\\
\sqrt{2/3}&0&\sqrt{1/3}&0\\
0&\sqrt{1/3}&0&\sqrt{2/3}\\
-\sqrt{1/3}&0&\sqrt{2/3}&0
\end{pmatrix}.
\tag{18.11}
$$
Its square is $I$ and its trace is zero, so its spectrum is $(1,1,-1,-1)$. All adjacent entries are nonzero. Multiplying their product bound by $8d^3$ proves (18.9), including attainment. $\square$

The loss lists $(2,2,0,0)$ and $(2,1,1,0)$ have the same minimum, maximum, and mean. Equations (18.2) and (18.9) give their respective exact optima as $16/(3\sqrt3)$ and $32/27$. Therefore spectral endpoints and mean do not determine the all-order optimum. The endpoint-based trimer formula of Section 10 is retained at its proved dimension and is not extrapolated.

# 19. Reproducibility and numerical scope

All universal statements above are proved analytically. The computations check formulas, implementations, equality constructions, and possible errors; they are not proofs of universal inequalities.

## 19.1 Retained spectral-isolation and trimer checks

The original accompanying program, code/verify_results.py in the case directory, recorded ten exact spectral/Jordan-profile examples, the rational $(3,1)$ counterexample at $a=3/5$, and eight exact trimer cases. The isotropic trimer was correctly treated as an excluded full-order endpoint. These checks covered passivity, loss rank, nilpotent and Jordan obligations, leading coefficients, semisimple sectors, fragmentation, multiple spectral points, and repeated loss values.

That archived run also used seed 20261128 for 200 trimer correlation matrices and 80 general passive matrices with simple spectra, the latter covering 280 target sectors. Its largest observed ratios to the relevant bounds were approximately $0.9999184$ and $0.8799326$, respectively. These are descriptions of that earlier recorded run, not claims of new universal guarantees. The figure in Section 10 plots the analytic expressions and is generated by the same program.

## 19.2 Complete-spectrum computations

The accompanying continuation programs are code/explore.py and code/check_structure.py, with detailed output in results/exploration.json and results/structure_checks.json. From their common directory they can be run as follows:

    python3 code/explore.py --mode full
    python3 code/check_structure.py

The first program implements three formulations. It minimizes the Jacobi support objective with an analytic eigenvector gradient, parametrizing product-one weights by zero-sum logarithms. It separately implements a zero-diagonal Schur–Horn-orbitope relaxation using Ky Fan constraints and SLSQP. Finally it searches the original fixed-spectrum real and complex unitary orbit, balancing diagonals by plane rotations and preserving the complete eigenvalue list directly. The reparametrized numerical routines are not themselves certificates of global minimization.

The saved full run uses seed 20261129 and reports NumPy 2.3.5, SciPy 1.17.0, and SymPy 1.14.0. It covers three trimer spectra and eleven four- or five-mode spectra, including zero, repeated, rank-one, and distinct positive losses. Two real and two complex unitary-orbit starting points are used for each higher-order spectrum. The best feasible complex-orbit values agree with the Jacobi candidates to about $10^{-12}$ relative error. Feasible real-orbit values show the same agreement. Both real attempts for $(2,2,0,0)$ had diagonal residual greater than $10^{-7}$ and were excluded from the best-feasible summary; the exact construction (18.11) supplies the independent feasibility proof for that case.

Several numerical difficulties are retained in the records. In particular, the orbitope SLSQP routine reports success for $(2,1,1,0)$ at response approximately $0.59371144$, strictly below the exact $32/27$. Its centered spectrum lies inside the majorization body. Other repeated-spectrum runs reach iteration limits, and some Jacobi BFGS runs issue precision-loss warnings despite small residuals. Neither a success flag nor a small feasibility residual is a substitute for a KKT or global-optimality certificate. These events are not discarded from the data.

The exact two-centered-deviation construction is checked symbolically for dimensions two through nine. The structural program separately records 81 exact Boolean checks for path constructions in dimensions two through ten, verifies sine-basis identities in those dimensions, and performs 30 finite stability trials across ten reference cases. Its report explicitly distinguishes symbolic checks from high-precision finite evaluations and numerical KKT reference points. The complete source and residual records allow independent replay.

At a general spectrum, (12.21) supplies an analytic dual upper certificate and a valid same-spectrum construction supplies a lower one. Turning arbitrary floating-point eigenvalue computations into certified bounds requires explicit enclosures and numerical-error control. No general bit-complexity claim or theorem-prover verification is made here.

# 20. Contribution boundaries and remaining questions

The complete-loss-spectrum result is an exact convex variational characterization for all finite orders, not an elementary closed formula for every spectrum. Its recovery theorem supplies a genuine same-spectrum optimum and its entire unitary-equivalence class. The explicit spectral families in Sections 17–18 have elementary exact formulas. Strict majorization distinguishes complete resource distributions, and the topology theorem gives precise consequences after the independent loss basis is fixed.

The Schur-to-path-product reduction is already explicit in [1]. Convex spectral orbitopes, majorization descriptions, Ky Fan inequalities, and the unique maximizing flag for a simple support spectrum are classical [11,16]. The hidden-convexity work [12] already uses simple-spectrum support in a broader framework of spectral inverse problems. The present proof does not claim a new general convexification mechanism. Its positive path structure guarantees simple spectrum at every relevant dual point and closes the particular fully constrained physical optimization, including exact realization, strict ordering, operator stability, and graph-dependent loss.

Existing reciprocal coupled-mode constructions [13] also prevent any claim that high-order reciprocal existence itself is new. The extra requirements here are arbitrary prescribed complete loss eigenvalues and their global coefficient optimum. The cosine family makes an additional distinction: a freely chosen connected bipartite realization exists, but a sparse prescribed graph can be provably insufficient. Coherent signs, maximum coupling strengths, fabrication ranges, fixed perturbation directions, readout ports, and noise spectra have not been constrained unless explicitly stated in the theorem.

The two physical comparisons [14,15] concern different experimental and scattering questions. They establish relevant settings, not realizations of all optimizing matrices in this work. In particular an open scattering-matrix exceptional point is not identified with an exceptional point of $H$ without a separate derivation. No result above establishes fixed-port gain, Fisher information, quantum advantage, fundamental sensing precision, or a material performance improvement.

The fragmented and embedded bounds in Sections 2–11 remain valid for their precise hypotheses. The exponents in the spectral-isolation product are the largest Jordan-chain lengths, its algebraic spectral projections need not be orthogonal, and all distinct spectral points remain strictly below the real axis. The minimum-loss-rank realization is an existence assertion, not a statement that every minimum-rank matrix maximizes response. The channel count is a sufficient lower bound, not a universal necessary-and-sufficient threshold. Their main model-operator and defect mechanisms are credited in [3–5,7–10].

The all-order optimization and topology conclusions of Sections 12–18 concern full-order exceptional points. They do not solve the complete fixed-loss-spectrum frontier for every fragmented Jordan profile or every set of distinct eigenvalues. The fixed-basis edge criterion and quantitative graph gap require simple loss eigenvalues; repeated losses permit extra rotations in their eigenspaces. The near-optimality theorem controls distance to an optimizing orbit and does not assert perturbation preservation of defectiveness.

The source comparison covers the directly relevant sections of [1,7,11–16] and the main construction theorems and concluding proof of the author version of [17]. The full proof comparison with [18] remains limited by the available source extraction. A failure to find an identical formula in these materials is not a global priority certificate. Infinite-dimensional generators, active gain, nonlinear saturation, time-dependent driving, and statistical measurement noise remain outside the present model.

# References

[1] J. Wiersig, “Rank-one loss maximizes the spectral response strength of passive full-order exceptional points,” *Physical Review Research* **8**, 043166 (2026). DOI: [10.1103/5451-5wd1](https://doi.org/10.1103/5451-5wd1). Published 17 November 2026. [Publisher full text](https://journals.aps.org/prresearch/pdf/10.1103/5451-5wd1).

[2] S. Bid and H. Schomerus, “Fragmented exceptional points and their bulk and edge realizations in lattice models,” *Physical Review B* **112**, 195433 (2025). DOI: [10.1103/jy2b-4hk5](https://doi.org/10.1103/jy2b-4hk5). [Author preprint](https://arxiv.org/abs/2507.22158).

[3] C. Badea and G. Cassier, “Constrained von Neumann inequalities,” *Advances in Mathematics* **166**, 260–297 (2002). DOI: [10.1006/aima.2001.2035](https://doi.org/10.1006/aima.2001.2035). [Author preprint](https://arxiv.org/abs/math/0501152).

[4] O. Szehr, “Eigenvalue estimates for the resolvent of a non-normal matrix,” *Journal of Spectral Theory* **4**, 783–813 (2014; publication date 6 January 2015). DOI: [10.4171/JST/86](https://doi.org/10.4171/JST/86). [Author full text](https://arxiv.org/pdf/1305.7208).

[5] H.-L. Gau and P. Y. Wu, “Companion matrices: reducibility, numerical ranges and similarity to contractions,” *Linear Algebra and its Applications* **383**, 127–142 (2004). DOI: [10.1016/j.laa.2003.11.027](https://doi.org/10.1016/j.laa.2003.11.027).

[6] H. Loughlin and V. Sudhir, “Exceptional-point sensors offer no fundamental signal-to-noise ratio enhancement,” *Physical Review Letters* **132**, 243601 (2024). DOI: [10.1103/PhysRevLett.132.243601](https://doi.org/10.1103/PhysRevLett.132.243601).

[7] Y. Arlinskii and E. Tsekanovskii, “Non-self-adjoint Jacobi matrices with a rank-one imaginary part,” *Journal of Functional Analysis* **241**, 383–438 (2006). DOI: [10.1016/j.jfa.2006.05.002](https://doi.org/10.1016/j.jfa.2006.05.002).

[8] H.-L. Gau and P. Y. Wu, “Finite Blaschke products of contractions,” *Linear Algebra and its Applications* **368**, 359–370 (2003). DOI: [10.1016/S0024-3795(02)00697-3](https://doi.org/10.1016/S0024-3795(02)00697-3).

[9] H.-L. Gau and P. Y. Wu, “Defect indices of powers of a contraction,” *Linear Algebra and its Applications* **432**, 2824–2833 (2010). DOI: [10.1016/j.laa.2009.12.024](https://doi.org/10.1016/j.laa.2009.12.024).

[10] R. Bhatia and C. Davis, “A better bound on the variance,” *The American Mathematical Monthly* **107**, 353–357 (2000). DOI: [10.1080/00029890.2000.12005203](https://doi.org/10.1080/00029890.2000.12005203).

[11] R. Sanyal, F. Sottile, and B. Sturmfels, “Orbitopes,” *Mathematika* **57**(2), 275–314 (2011). DOI: [10.1112/S002557931100132X](https://doi.org/10.1112/S002557931100132X). [Author version](https://arxiv.org/html/0911.5436v4).

[12] V. Chandrasekaran, T. Duff, J. I. Rodriguez, and K. Shu, “Lagrangian Dual Sections: A Topological Perspective on Hidden Convexity,” arXiv:2510.06112v3 (2025). [Author preprint](https://arxiv.org/pdf/2510.06112v3). The cited version is a preprint; no journal publication is asserted.

[13] K. Takata, A. Mock, M. Notomi, and A. Shinya, “Higher-order exceptional points unveiled by nilpotence and mathematical induction,” *Communications Physics* **9**, 274 (2026). DOI: [10.1038/s42005-026-02649-w](https://doi.org/10.1038/s42005-026-02649-w). [Author version](https://arxiv.org/html/2510.00623v2).

[14] C. Wang et al., “Exceptional nexus in Bose-Einstein condensates with collective dissipation,” *Physical Review Letters* **132**, 253401 (2024). DOI: [10.1103/PhysRevLett.132.253401](https://doi.org/10.1103/PhysRevLett.132.253401). [Author version](https://arxiv.org/html/2309.09625v2).

[15] D. Yan, A. S. Shalin, Y. Wang, Y. Lai, Y. Xu, Z. H. Hang, F. Cao, L. Gao, and J. Luo, “Ultrasensitive Higher-Order Exceptional Points via Non-Hermitian Zero-Index Materials,” *Physical Review Letters* **134**, 243802 (2025). DOI: [10.1103/18gg-gvzc](https://doi.org/10.1103/18gg-gvzc). [Author preprint](https://arxiv.org/pdf/2501.07974).

[16] I. S. Dhillon, R. W. Heath Jr., M. A. Sustik, and J. A. Tropp, “Generalized Finite Algorithms for Constructing Hermitian Matrices with Prescribed Diagonal and Spectrum,” *SIAM Journal on Matrix Analysis and Applications* **27**(1), 61–71 (2005). DOI: [10.1137/S0895479803438183](https://doi.org/10.1137/S0895479803438183). [Author manuscript](https://www.cs.utexas.edu/~inderjit/public_papers/hermitian_diag_eig.pdf).

[17] M. Fickus, D. G. Mixon, M. J. Poteet, and N. Strawn, “Constructing all self-adjoint matrices with prescribed spectrum and diagonal,” arXiv:1107.2173 (2011). [Author version](https://arxiv.org/pdf/1107.2173v1).

[18] C.-K. Li and Y.-T. Poon, “Off-diagonal Submatrices of a Hermitian Matrix,” *Proceedings of the American Mathematical Society* **132**(10), 2849–2856 (2004). [Author manuscript](https://cklixx.people.wm.edu/poon-9.pdf).

