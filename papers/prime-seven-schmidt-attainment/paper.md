# Spectral control and exact attainment of nonlocal stabilizer entropy in odd Weyl systems

## Abstract

We study the fourth Weyl moment maximized over the full complex two-sided local-unitary orbit at a fixed Schmidt spectrum. For every finite odd abelian Weyl label group and every spectrum, we prove that a prescribed centered mixed-radix Schmidt placement approximates this continuous optimization within an absolute multiplicative factor. We also bound the optimum above and below by absolute multiples of a dyadic statistic of the ordered Schmidt probabilities, with constants independent of the group order, cyclic-factor decomposition and number of factors. Thus different odd Weyl models at the same spectrum have optimized entropies within an absolute additive constant. These estimates determine the largest optimized nonlocal stabilizer entropy as three times the logarithm of the logarithm of dimension, up to an absolute additive constant; identify normalized harmonic probabilities as asymptotic extremizers; and characterize divergence by a weak-rank concentration condition. They yield an entropy upper bound with a sharp leading coefficient of three.

The proofs adapt the known positive-projector method while supplying two additional odd-order rank inequalities, an integer-box comparison, and a rank-interval box lemma whose constants do not compound across group factors. Combining the result with established entanglement-conversion theorems gives a uniform equivalence between divergence of this optimized entropy and universal LOCC embezzlement. This equivalence cannot uniformly be transferred to native prime-qudit stabilizer fidelity: an explicit growing-prime family has fidelity entropy asymptotic to one-half the logarithm of dimension, while its optimized Renyi-2 entropy stays below log three and it fails to embezzle even one Bell pair with vanishing error.

In dimension seven, a separate exact coefficient certificate improves the all-spectrum approximation factor to eight thirds. We additionally prove exact global attainment for every subgroup-staircase spectrum over every finite odd abelian label group, and for full-dimensional open angular cones of simple cosine spectra in every odd prime dimension. An algebraic seven-dimensional cosine center has an explicit radial interval of exact attainment and a global quadratic orbit deficit. The original exact-attainment conjecture for every seven-dimensional spectrum remains open. The supporting results include the previously established one-outlier, one-sided, and local-optimality theorems, with their proofs and scope stated in the supplements.

## 1. Exact problem, model and normalization

For an odd cyclic dimension d and a coefficient matrix A, set

\[
F_d(A)=d^{-2}\sum_{a,b,c,e\in\mathbb Z_d}
\left|\sum_{j,k\in\mathbb Z_d} A_{jk}\overline{A_{j+a,k+c}}
e^{2\pi i(bj+ek)/d}\right|^4.
\]

Schmidt entries are nonnegative amplitudes, normalized by sum of their squares equal to one. Write

\[
\mathcal P_d(\lambda)=\max_{U,V\in U(d)}F_d(U\operatorname{diag}(\lambda)V^{\mathsf T}),
\qquad \mathcal M_d(\lambda)=-\log\mathcal P_d(\lambda),
\]

with natural logarithms. The diagonal restriction is

\[
H_d(f)=\sum_{u,v}\left(\sum_x f(x)f(x+u)f(x+v)f(x+u+v)\right)^2.
\]

The original unchanged question is whether

\[
\mathcal P_7(\lambda)=\max_{\pi\in S_7}H_7(\lambda_\pi)
\]

for every nonnegative normalized seven-dimensional spectrum. The right side includes all 5040 permutations; the left side includes arbitrary complex local unitaries. Scalar determinant corrections show that replacing U by SU changes no value. No theorem below silently narrows these quantifiers. Approximation results are stated as approximation results, and exact results retain their stated spectral scopes.

The cyclic model uses phase-space labels in Z_d squared. The more general subgroup theorem uses labels G times its character group, for finite odd abelian G. A tensor Pauli model on a different label group is not identified with a cyclic Weyl model merely because their Hilbert dimensions agree.

## 2. Results and their boundaries

| Theorem | Scope actually proved | Material limitation |
|---|---|---|
| All-odd-abelian universality | Every finite odd abelian G, every spectrum and every cyclic decomposition: H <= P <= 20^4 H and Q/48^4 <= H <= P <= C Q, with C < 153000000 | Constants are independent of group structure but are not sharp; even-order groups are not included |
| Model comparison | At the same spectrum, optimized entropies of any two odd groups of the same order differ by at most log(C times 48^4) | The models and exact optimized values need not coincide |
| Uniform spectral comparison | Every odd cyclic d, every nonnegative spectrum, full complex two-sided orbit: centered H <= P <= 10000 H | The universal constant is coarse and no exact equality follows |
| Full spectral scale | Q/20736 <= H <= P <= C Q, with C < 153000000 and Q=sum_k(2^k lambda_(2^k)^2)^4 | Q and the spectral-shell method have close binary-model precedents |
| Resource asymptotics | Supremum over all spectra equals 3 log log d + O(1); harmonic probabilities achieve the leading term after full local optimization | A family theorem across dimensions, not a limit within fixed d=7 |
| Entropy and concentration | In all odd groups, M <= 3 log(5+4S/log 2)+log 84934656; cyclic models have the smaller additive constant log 331776; coefficient 3 is sharp; M diverges iff max_r r lambda_r^2 tends to zero | No new many-body dynamical law is claimed |
| Operational meaning | M diverges iff a family universally embezzles under LOCC, uniformly over all odd groups; explicit finite-error bounds | Conversion-distance theorems and the prior qubit connection are attributed; no new protocol is claimed |
| Growing-prime separation | For flat rank floor(sqrt(p)), native fidelity entropy is asymptotic to (1/2) log p, while optimized Renyi-2 entropy is below log 3 and one-pair error is at least 1/8 | Does not contradict fixed-qubit equivalence; changing the stabilizer reference set changes the model |
| Seven-dimensional certificate | P <= (8/3) H_center for all spectra, including every boundary rank | 8/3 is optimal for the displayed rank-envelope certificate, not known to be the physical optimum |
| Subgroup-staircase exactness | Every finite odd abelian group, every nested subgroup chain, arbitrary nonnegative shell increments | In cyclic prime dimension this specializes to an inherited single larger outlier |
| Cosine cones | Every odd prime dimension, an open set of independent spectral directions approaching flatness, full global exact attainment | The angular radius is existential; the general seven-dimensional problem remains open |
| Explicit seven-dimensional center | Gaussian-integer cosine matrix; global orbit-distance gap and radial interval 0 < abs(t) <= 2^-64 for the original objective | Conservative scale; no claim of practical sharpness or full equality classification for two independent unitaries |

Supplements A--F provide the supporting exact-attainment results: one-outlier families, open tubes, quartic finite lifting, compression and local optimality, rank-deficient local equality, and near-flat one-outlier behavior. The all-spectrum estimates in Parts I, II and V provide quantitative control beyond those exact families. The original exact conjecture remains a separate open question.

## 3. Closest literature and limits of novelty claims

The motivating prime-dimensional conjecture is Busoni, Gargalionis, Wallace and White, *Analytic formulae for non-local nonstabiliserness in bipartite systems of qutrits and ququints*, Physical Review A 114, 042414 (2026), DOI [10.1103/jh55-rmc6](https://doi.org/10.1103/jh55-rmc6), [arXiv:2603.09155v2](https://arxiv.org/abs/2603.09155v2). Its prime-dimensional conjecture and numerical evidence do not constitute a theorem for all seven-dimensional spectra.

The strongest technical and conceptual comparator is Piotr Sierant, *Spectral geometry of nonlocal stabilizer entropy*, [arXiv:2609.13106v2](https://arxiv.org/html/2609.13106v2). Its binary tensor-Pauli results already include the four-copy positive-projector framework, twenty rank inequalities, exact dyadic staircases, a dimension-free spectral law, an additive approximation bound and a three-times-logarithmic entanglement-entropy upper bound. The statistic Q, spectral shells, and the broad relationship between optimized nonlocal resource and spectral geometry are therefore credited to this predecessor rather than claimed as new principles here. The new all-odd cyclic proof requires two further parity bounds and a uniform integer-box lower bound because cyclic intervals are not binary dyadic subgroups; its consequences are stated with that prior work credited. The odd-abelian subgroup theorem likewise states its arithmetic extension explicitly.

Sierant's earlier *Exact quantification of nonlocal magic*, [arXiv:2608.28563v2](https://arxiv.org/html/2608.28563v2), already relates nonlocal magic to embezzlement in the qubit setting and gives the prime-qudit stabilizer-fidelity formula. Zanoni, Theurer and Gour, *Complete Characterization of Entanglement Embezzlement*, Quantum 8, 1368 (2024), DOI [10.22331/q-2024-06-13-1368](https://doi.org/10.22331/q-2024-06-13-1368), supply the conversion-distance and rank-window theorems used in Part VI. We claim the uniform odd-group extension and the explicit growing-prime separation with their full qualifications, not the first magic--embezzlement connection or the first inequivalence between magic measures. The latter broad idea also has recent comparisons such as Shen, Yin and Zhang, *Magic Is in the Eye of the Measure*, arXiv:2611.08586; only its official abstract was available for the present comparison, so overlap beyond the abstract is not excluded.

Leone, Oliviero and Hamma, *Stabilizer Rényi Entropy*, Physical Review Letters 128, 050402 (2022), DOI [10.1103/PhysRevLett.128.050402](https://doi.org/10.1103/PhysRevLett.128.050402), introduced the resource considered here and related it to physical and computational questions. The present work concerns its optimization at fixed entanglement spectrum; it does not introduce the resource measure or a measurement protocol.

The complex Gram reduction is proved in Supplement D. Liu and Cui, arXiv:2609.01993, are credited for antecedents in the qubit model. Their full text was unavailable in the most recent source check, so the lemma-level comparison retains that qualification; the mathematical arguments used here are supplied in full. Standard character orthogonality, Weyl twirling, tensor positivity, matroid basis exchange, Birkhoff decomposition, Hölder inequalities and compactness are used as established tools. A bounded source search cannot certify worldwide priority.

## 4. Organization and verification scope

Parts I--VI contain the main arguments. Part I establishes cyclic spectral comparison and its rank inequalities; Part II sharpens the factor in dimension seven; Part III proves exact subgroup-staircase attainment; Part IV proves the cosine-cone theorem; Part V supplies constants uniform over all odd abelian groups; Part VI derives the operational consequences. The supplementary proofs are complete and may be read as separate supporting results. Equation and theorem numbers are local to their named part or supplement.

The statements for arbitrary groups and dimensions have analytic proofs. Finite exact arithmetic verifies the cube geometry, the seven-dimensional coefficient certificate, and the algebraic and Hessian identities. Finite diagnostic searches are not evidence for an unproved universal statement. Separate implementations of a finite calculation do not replace its mathematical specification. Source-access limits are stated where relevant. No worldwide-priority guarantee is inferred from the literature search.

The [reproduction guide](reproduction/REPRODUCTION.md) identifies each program, reference output, working directory and finite verification scope, including the supporting certificates used in Supplements A--F. All paths in the commands below are relative to the directory containing `paper.md`, unless another working directory is explicitly stated.

This manuscript supplies written proofs and specified finite certificates. It has not undergone external peer review, and no machine-checked proof of the complete manuscript is supplied.

---

# Part I. Uniform spectral control in odd cyclic dimension

## 1. Scope and main conclusions

Let d>=3 be any odd integer. The Hilbert space is C^d with the cyclic Weyl system indexed by Z_d^2, not a tensor product of qubit Pauli systems. Let lambda_1>=...>=lambda_d>=0 and sum lambda_i^2=1. Define

\[
\mathcal P_d(\lambda)=\max_{U,V\in U(d)}F_d(U\operatorname{diag}(\lambda)V^{\mathsf T}),\qquad
\mathcal M_d(\lambda)=-\log\mathcal P_d(\lambda).
\]

F_d is the normalized fourth Weyl moment defined in the introduction. The full complex local-unitary orbit and all Schmidt permutations are retained. Replacing U(d) by SU(d) changes no value. Let the centered label order be

\[
0,1,-1,2,-2,\ldots,(d-1)/2,-(d-1)/2,
\]

and place the decreasing amplitudes in that order, obtaining a function f_lambda on Z_d. Write

\[
H_d(f)=\sum_{u,v\in\mathbb Z_d}\left(\sum_x f(x)f(x+u)f(x+v)f(x+u+v)\right)^2.
\tag{1}
\]

For K=floor(log_2 d), define the spectral statistic

\[
Q_d(\lambda)=\sum_{k=0}^{K}\bigl(2^k\lambda_{2^k}^2\bigr)^4.
\tag{2}
\]

**Theorem A (uniform approximation and spectral law).** For every odd d>=3 and every such spectrum,

\[
H_d(f_\lambda)\le\mathcal P_d(\lambda)\le10^4H_d(f_\lambda),
\tag{3}
\]

and, independently,

\[
\frac{Q_d(\lambda)}{20736}\le H_d(f_\lambda)\le\mathcal P_d(\lambda)
\le C_*Q_d(\lambda),
\tag{4}
\]

where the absolute constant is

\[
C_* =\frac{17\,8!}
{(1-2^{-1/2})^2(1-2^{-1})^3(1-2^{-3/2})^2}<153000000.
\tag{5}
\]

The constants are proved upper bounds, not sharp physical gaps. In particular, the optimum over all Schmidt permutations lies between H_d(f_lambda) and P_d, and its logarithmic difference from the full local-unitary optimum is at most log(10^4). None of (3)--(5) asserts exact Schmidt attainment for every seven-dimensional spectrum.

**Theorem B (sharp growth and concentration criterion).** Let p_i=lambda_i^2, S(p)=-sum_i p_i log p_i, and use natural logarithms.

1. Uniformly over odd d, the largest possible nonlocal entropy satisfies
   \[
   \sup_\lambda\mathcal M_d(\lambda)=3\log\log d+O(1)
   \quad(d\longrightarrow\infty\text{ through odd integers}).
   \tag{6}
   \]
   The normalized harmonic spectrum p_i=1/(i H_d^{harm}), with H_d^{harm}=sum_{i=1}^d1/i, achieves this leading term on the full local-unitary orbit.
2. For every spectrum,
   \[
   \mathcal M_d(\lambda)\le
   3\log\left(5+\frac{4S(p)}{\log2}\right)+\log331776.
   \tag{7}
   \]
   The coefficient 3 of log S cannot be decreased in any bound with an additive constant independent of d and p.
3. Along any sequence of odd dimensions and normalized spectra,
   \[
   \mathcal M_d\to\infty
   \ \Longleftrightarrow\ Q_d\to0
   \ \Longleftrightarrow\ \max_{1\le r\le d}r p_r\to0.
   \tag{8}
   \]

These statements concern the resource after arbitrary local basis optimization. They do not infer a new operational task or a specific many-body dynamical law.

## 2. Attribution and the arithmetic obstruction

The exact two-sided-to-positive-orbit reduction is an inherited input. Sierant, arXiv:2609.13106v2, proves a four-copy projection framework, twenty rank bounds, a dyadic-rank theorem, and a dimension-free spectral approximation in the qubit tensor-Pauli setting. Those are the closest techniques and conclusions; neither the framework nor the use of spectral shells is claimed here as a new abstract idea. Standard finite character orthogonality, tensor positivity, the greedy basis algorithm, and Holder's inequality are used below.

The present setting has cyclic addition. Its cube forms have 58 bases over odd characteristic, including two determinant-two bases absent in characteristic two. Cyclic intervals are not dyadic subgroups. Thus the qubit exact rank count and its comparison theorem cannot simply be applied to this model. Sections 3--5 supply the missing two rank bounds and a uniform integer-box comparison; Section 6 proves the full spectral scale without assuming exact Schmidt alignment. These are actual all-spectrum consequences, separate from the inherited one-outlier curves and their small tubes.

## 3. Four-copy projection and all rank bounds

Choose symmetric Weyl operators W_g with W_g W_h=omega^{[g,h]/2}W_{g+h}, W_g*=W_-g. Division by two is in Z_d. Let

\[
\rho_g=W_g\otimes\overline{W_g}\otimes\overline{W_g}\otimes W_g,
\qquad P=\frac1{d^2}\sum_g\rho_g.
\tag{9}
\]

The multipliers cancel, so rho is an ordinary unitary representation of Z_d^2. Consequently P is an orthogonal projection. An orthonormal basis of its range is

\[
\Phi_{u,v}=d^{-1/2}\sum_x|x,x+u,x+v,x+u+v\rangle.
\tag{10}
\]

Each vector is fixed by all rho_g; their number is d^2, which equals Tr P by Weyl orthogonality. For a positive Hermitian N put A_N=N tensor bar(N) tensor bar(N) tensor N. Expansion of the two averages gives

\[
G_d(N)=\frac1{d^2}\sum_{g,h}|\operatorname{Tr}(W_gNW_hN)|^4
=d^2\operatorname{Tr}(P A_N P A_N).
\tag{11}
\]

The inherited Gram reduction identifies P_d(lambda) with max_U G_d(U diag(lambda) U*). Formula (11) also proves monotonicity: if 0<=N<=M, then A_N<=A_M by a telescoping tensor expansion, P A_N P<=P A_M P, and the trace of their squares is ordered. More generally Tr(P A P B) is nonnegative and monotone in each positive argument A,B.

Let A=P_1 tensor P_2 tensor P_3 tensor P_4 and B=Q_1 tensor Q_2 tensor Q_3 tensor Q_4 for arbitrary orthogonal projectors, of ranks r_i,s_i. Complex conjugates of projectors are included in this assertion. Set T=Tr(P A P B).

**Lemma 3.1 (twenty inherited-type bounds).** For i!=a,

\[
d^2T\le r_as_a\prod_{j\ne i,a}\min(r_j,s_j),
\tag{12}
\]

and for each i,

\[
d^2T\le s_i\prod_{j\ne i}r_j,
\qquad d^2T\le r_i\prod_{j\ne i}s_j.
\tag{13}
\]

*Proof.* Removing both projectors in factor i increases T. In the Weyl expansion their trace imposes h=-g. Each remaining factor is the nonnegative overlap of two projections after Weyl conjugation, bounded by min(r_j,s_j). Summing factor a exactly uses sum_g W_g Q_a W_g*=d s_a I, and gives (12); the prefactor before that sum is d^-3. Conjugate Weyl factors obey the identical identity.

From (10), directly fixing three coordinate equalities gives

\[
P R^{(i)}P=(\operatorname{Tr}R/d)P,\qquad \operatorname{Tr}_iP=I^{\otimes3}/d.
\tag{14}
\]

For (13), retain only Q_i in B and the other three P_j in A. Apply the first identity and then the second; exchange A,B for the other bound. This proof uses no binary label arithmetic. ∎

**Lemma 3.2 (the two odd-cyclic bounds).** In addition,

\[
d^2T\le r_1r_4s_2s_3,
\qquad d^2T\le r_2r_3s_1s_4.
\tag{15}
\]

*Proof.* Remove all factors except P_1,P_4 in A and Q_2,Q_3 in B. Regroup the two positive-Weyl copies as one subsystem and the two negative-Weyl copies as the other. On a pair, the bijection

\[
|x,y\rangle\mapsto |(x+y)/2,x-y\rangle
\tag{16}
\]

converts W_(a,b) tensor W_(a,b) into W_(a,2b) acting on the center coordinate, tensored with the identity on the relative coordinate. Since 2 is invertible, (a,2b) runs over the whole Weyl system. The average (9) therefore becomes the maximally entangled rank-one projection E on the two center coordinates, tensored with identities on the two relative coordinates.

For arbitrary operators X on the first center-relative pair and Y on the second, compression onto E satisfies

\[
\operatorname{Tr}[(E\otimes I) (X\otimes I)(E\otimes I)(I\otimes Y)]
=\frac{\operatorname{Tr}X\,\operatorname{Tr}Y}{d^2}.
\tag{17}
\]

Indeed its two compressed operators act separately on the relative coordinates: their nontrivial factors are Tr_center X/d and Tr_center Y/d. Their product trace factors. Taking X to be the coordinate transform of P_1 tensor P_4 and Y that of Q_2 tensor Q_3 proves the first bound, in fact equality after the removals. Exchange the sides for the second. ∎

## 4. The finite cube matrix

For z=(x,u,v,y), the eight forms are the rows of

\[
L=\begin{pmatrix}
1&0&0&0\\1&1&0&0\\1&0&1&0\\1&1&1&0\\
0&0&0&1\\0&1&0&1\\0&0&1&1\\0&1&1&1
\end{pmatrix}.
\tag{18}
\]

Assign sizes t=(r_1,r_2,r_3,r_4,s_1,s_2,s_3,s_4). The 70 four-row subsets have 12 zero determinants, 56 determinants of absolute value one, and two of absolute value two. The latter are {A_1,A_4,B_2,B_3} and {A_2,A_3,B_1,B_4}. The 56 others are exactly the eight cross bases and 48 choices generated by (12). Therefore (12)--(15) imply

\[
d^2T\le b(t):=\min_{B\text{ a four-row basis of }L}\prod_{e\in B}t_e.
\tag{19}
\]

All these bases are invertible modulo every odd d. No field structure of Z_d is needed. The following additional finite facts are independently checkable directly from the displayed integer matrix:

| number j of chosen rows | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| minimum rational rank | 1 | 2 | 3 | 3 | 4 | 4 | 4 | 4 |

For a unimodular basis B, every row of L B^-1 has sum of absolute coefficients at most 5; for either determinant-two basis that sum is at most 2 and twice every coefficient is integral. These statements involve only 70 four-by-four determinants and the 255 nonempty row subsets; the accompanying exact verifier enumerates them in rational arithmetic. The verification is a finite lemma certificate, not numerical evidence for an infinite theorem.

## 5. A common centered placement gives a uniform comparison

For 1<=r<=d let I_r be the first r labels of the centered order. It contains every integer z with |z|<=floor((r-1)/2), read modulo d. Let C(t) count z in Z_d^4 for which the e-th form in (18) lies in I_(t_e), for all eight e.

**Lemma 5.1.** C(t)>=10^-4 b(t).

*Proof.* Choose a basis B minimizing sum_(e in B) log t_e. If a row e has a nonzero coefficient at basis row b when expanded in B, the basis-exchange property gives t_b<=t_e; otherwise replacing b by e would reduce the weight. Let y_b denote the values of the basis forms.

If |det B|=1, choose each y_b independently among the integers

\[
|y_b|\le\left\lfloor\frac{t_b-1}{10}\right\rfloor.
\]

There are at least t_b/10 choices: for a positive integer r, 2 floor((r-1)/m)+1>=r/m when m>=1 is an integer. The inverse basis map is integral. Each other form has absolute value at most 5(t_e-1)/10=(t_e-1)/2, and hence belongs to I_(t_e).

If |det B|=2, instead choose y_b=2z_b with |z_b|<=floor((t_b-1)/8). The inverse map is again integral; each form has absolute value at most 4(t_e-1)/8. There are at least t_b/8 choices per coordinate. Distinct chosen basis tuples remain distinct modulo d, since their coordinates have absolute value less than d/2, and B is invertible modulo d. This gives C(t)>=b(t)/8^4 in the second case and >=b(t)/10^4 in the first. ∎

For the diagonal projections E_r onto I_r, expansion in (10) gives exactly

\[
d^2\operatorname{Tr}\left[P\Bigl(\bigotimes_iE_{r_i}\Bigr)P
\Bigl(\bigotimes_iE_{s_i}\Bigr)\right]=C(t).
\tag{20}
\]

This is just counting the two parallelograms with shared differences u,v; all matrices are diagonal, so the conjugations cause no change.

For a decreasing spectrum define delta_r=lambda_r-lambda_(r+1)>=0, with lambda_(d+1)=0. Every positive N with this spectrum is sum_r delta_r R_r for its nested spectral projections. Expand both fourfold tensor factors in (11). Each term is nonnegative, its coefficient is a product of eight delta's, and (19), Lemma 5.1 and (20) bound it by 10^4 times its value for the common centered projections E_r. Summation proves the upper bound in (3). The lower bound is an allowed diagonal point of the original orbit. ∎

## 6. The full spectral scale

### 6.1 Lower bound

For any integer interval B of length m in Z_d, with no wrap ambiguity for the construction below,

\[
H_d(1_B)\ge(m/3)^4.
\tag{21}
\]

After translation, restrict x,y,u,v independently to {0,...,floor((m-1)/3)}. Every one of the eight forms belongs to B and the tuples are distinct modulo d. There are ceil(m/3)^4 such tuples.

The centered spectrum contains the disjoint nonnegative pieces lambda_1 1_{0} and, for each 2<=k<=K, lambda_(2^k) 1_(B_k), where

\[
B_k=\{2^{k-2},\ldots,2^{k-1}-1\},\qquad |B_k|=2^{k-2}.
\]

Every positive label j in this interval has rank 2j<=2^k, so its amplitude is at least lambda_(2^k). The intervals are disjoint and lie inside the positive half of Z_d. Because (1) has nonnegative coefficients on nonnegative inputs, it is superadditive on a sum of such pieces. Thus

\[
H_d(f_\lambda)\ge\lambda_1^8+
\frac1{20736}\sum_{k=2}^K2^{4k}\lambda_{2^k}^8.
\tag{22}
\]

The missing k=1 term is at most 16 lambda_1^8; since 17<20736, (22) proves the first bound in (4). This also covers K=1 by an empty sum.

### 6.2 Multiscale upper bound

For ordered real weights a_(1)<=...<=a_(8) on the eight rows of L, the minimum basis weight is

\[
\min_B\sum_{e\in B}a_e
=4a_{(8)}-\sum_{j=1}^7\operatorname{rank}(S_j)(a_{(j+1)}-a_{(j)}),
\tag{23}
\]

where S_j consists of the j smallest-weight rows. This follows by taking the greedy minimum-weight basis: its intersection with every prefix has rank equal to the rank of the prefix. Tied weights cause no difficulty because their differences vanish. Combining (23) with the finite rank table gives

\[
\min_B\sum_{e\in B}a_e-\tfrac12\sum_ea_e
\le-\sum_{j=1}^7c_j(a_{(j+1)}-a_{(j)}),
\quad(c_1,...,c_7)=(\tfrac12,1,\tfrac32,1,\tfrac32,1,\tfrac12).
\tag{24}
\]

Let r_k=2^k for 0<=k<=K and r_(K+1)=d. Use the actual projections R_(r_k) and define coefficients a_0=lambda_1 and a_k=lambda_(2^(k-1)) for 1<=k<=K+1. Then

\[
N\preceq M:=\sum_{k=0}^{K+1}a_kR_{r_k}.
\tag{25}
\]

Indeed an eigenvalue with index i in (2^(k-1),2^k] is bounded by the single k-th summand; the last truncated block and i=1 are included. By (11), G(N)<=G(M). In the positive expansion of G(M), replace each actual rank r_k by its upper bound 2^k, which only increases (19). Put b_k=2^(k/2)a_k. Then

\[
\sum_k b_k^8=\lambda_1^8+16Q_d(\lambda)\le17Q_d(\lambda).
\tag{26}
\]

For any eight indices k_1,...,k_8, (19) and (24) bound the corresponding term by

\[
\left(\prod_{i=1}^8b_{k_i}\right)
2^{-\sum_{j=1}^7c_j(k_{(j+1)}-k_{(j)})}.
\tag{27}
\]

Sum over all index tuples by first ordering them; a factor of 8! overcounts ties safely. At fixed gaps g_j=k_(j+1)-k_(j)>=0, Holder's inequality applied to the sum over the first index gives

\[
\sum_m\prod_{i=1}^8 b_{m+g_1+\cdots+g_{i-1}}
\le\sum_k b_k^8,
\tag{28}
\]

where b is extended by zero outside its finite range. Each gap sum is the geometric series (1-2^-c_j)^-1. Equations (26)--(28) prove (4)--(5). No dimension-dependent factor occurs. ∎

## 7. Consequences for all spectra

Put w_k=2^k p_(2^k). The ordinary dyadic block bound gives sum_k w_k>=1. For the reverse bound, express the decreasing sequence p as a nonnegative combination of initial-interval indicators. An interval of length r contributes sum_(2^k<=r)2^k=2^(floor(log_2 r)+1)-1<=2r. Therefore

\[
1\le\sum_kw_k\le2.
\tag{29}
\]

Holder now gives Q=sum w_k^4>=1/(K+1)^3. Combining with (4),

\[
\mathcal M_d\le3\log(K+1)+\log20736.
\tag{30}
\]

For the normalized harmonic probabilities, every w_k=1/H_d^{harm}; hence Q=(K+1)/(H_d^{harm})^4. Equation (4), H_d^{harm}=log d+O(1), and K+1=(log d)/(log2)+O(1) give M_d=3 log log d+O(1). This proves (6) with both bounds on the full orbit.

For the entropy bound, monotonicity implies p_i<=1/i. Also, for k>=1,

\[
w_k\le2\sum_{i=2^{k-1}}^{2^k-1}p_i,
\qquad k\le1+\log_2i\quad\text{on this block}.
\]

Thus sum_k k w_k<=2+2S(p)/log2=:B. Let R=floor(2B). The mass at indices k>=R+1 is at most B/(R+1)<1/2, so at least half the mass is at 0<=k<=R, a set of at most 2B+1 indices. Holder gives

\[
Q\ge\frac1{16(2B+1)^3}=\frac1{16(5+4S(p)/\log2)^3}.
\tag{31}
\]

The first bound in (4) proves (7). For harmonic probabilities, integral comparison yields sum_(i<=d)(log i)/i=one-half (log d)^2+O(1), and therefore S(p)=one-half log d+log log d+O(1). Since M_d=3 log log d+O(1), the coefficient 3 is sharp.

Finally put m=max_r r p_r and a=max_k w_k. Dyadic containment gives a<=m<=2a. From (29),

\[
a^4\le Q\le2a^3.
\tag{32}
\]

Together with (4), these prove (8). The equivalent rank-weighted formula J=sum_i i^3 p_i^4 satisfies J<=8Q and Q<=17J by bounding each dyadic block from above and its preceding block from below. Hence M_d=-log J+O(1), uniformly in odd d and in the entire spectrum. The exact statistic Q, rather than a single entropy value, also distinguishes highly entangled spectra with bounded nonlocal resource from spectra with diverging resource. ∎

## 8. Computability and limitations

The centered surrogate uses sorting and the identity

\[
H_d(f)=d^{-1}\sum_{u,b}\left|\sum_xf(x)f(x+u)e^{2\pi ibx/d}\right|^4.
\]

It can therefore be evaluated with d length-d Fourier transforms; Q needs only the sorted spectrum. This is an exact mathematical evaluation formula, not a floating-point rounding guarantee. The integer lemmas and finite-dimension certificates are checked separately in exact arithmetic.

The seven-dimensional exact equality conjecture remains open. Equations (3) and (4) give uniform comparisons, not equality or a sharp universal additive gap. Even cyclic dimensions are excluded because (16) is not a bijection and determinant-two cube bases need not be invertible. The extension to other odd abelian phase-space label groups is proved separately in Part V. The asymptotic theorem is a family statement as odd d increases, and is not a claim of an asymptotic parameter within fixed d=7. The original seven-dimensional question and all valid previous conclusions are preserved alongside these new all-spectrum results.

---

# Part II. A certified factor in dimension seven

## 1. Exact statement

For a nonnegative spectrum, write its amplitudes in decreasing order as

\[
\mu_1\ge\mu_2\ge\cdots\ge\mu_7\ge0,\qquad
\delta_r=\mu_r-\mu_{r+1},\quad \mu_8=0.
\]

Put these values at the cyclic labels

\[
\sigma=(0,1,-1,2,-2,3,-3)=(0,1,6,2,5,3,4).
\]

The resulting diagonal amplitude vector is denoted by \(\mu^{\rm cen}\).
For the original functional \(F_7\), its restriction \(H_7\), and the full complex local-unitary orbit, the following holds:

\[
H_7(\mu^{\rm cen})\ \le\
\max_\pi H_7(\mu_\pi)\ \le\
\max_{U,V}F_7(U\operatorname{diag}(\mu)V^T)
\ \le\ \frac83 H_7(\mu^{\rm cen}).                 \tag{S1}
\]

No assumption of full support, a repeated eigenvalue, proximity to flatness, or a restricted local basis is made. The amplitudes need not be normalized, because all quantities are homogeneous of degree eight. For the zero spectrum every side is zero.

For normalized nonzero spectra, let \(M_{\rm NL}\) be the minimum SRE with natural logarithms, and let \(M_{\rm cen}\) and \(M_{\rm perm}\) be the SRE of the centered placement and the best computational placement. Then

\[
0\le M_{\rm perm}-M_{\rm NL}
\le M_{\rm cen}-M_{\rm NL}\le\log(8/3).           \tag{S2}
\]

The constant is approximately 0.9808292530 nats (1.4150375007 bits). It is the **optimal constant of the particular rank-envelope versus centered-polynomial certificate** below. It is not claimed to be the optimal physical approximation factor or a nonzero counterexample to exact attainment.

## 2. The rank envelope used by this module

For cube vertices \(e\in\{0,1\}^3\), let \(\ell_e=(1,e_1,e_2,e_3)\). Let \(\mathcal B\) consist of four-element vertex subsets for which the corresponding four by four integer matrix is nonsingular. There are 58 such bases: 56 have determinant \(\pm1\), and the two parity tetrahedra have determinant \(\pm2\).

For an ordered eight-tuple \(r=(r_e)\in\{1,\ldots,7\}^8\), define

\[
b(r)=\min_{B\in\mathcal B}\prod_{e\in B}r_e,
\qquad
\mathcal U_7(\delta)=
\sum_{r\in\{1,\ldots,7\}^8}b(r)\prod_e\delta_{r_e}.        \tag{S3}
\]

The general odd-Weyl rank lemma proved in the companion analytic module implies, for every positive Hermitian matrix \(N\) with this spectrum,

\[
G_7(N)\le\mathcal U_7(\delta).                           \tag{S4}
\]

For clarity, the required lemma includes both additional parity bounds; using the twenty binary-model bounds alone is not enough. In the ordering of two opposite cube faces, write \(r=(r_0,r_1,r_2,r_3)\) and \(s=(s_0,s_1,s_2,s_3)\). The rank bound \(b\) is also exactly the minimum of:

\[
 r_a s_a\prod_{j\notin\{i,a\}}\min(r_j,s_j)
 \quad(i\ne a),                                         \tag{S5}
\]

\[
 s_i\prod_{j\ne i}r_j,\qquad r_i\prod_{j\ne i}s_j
 \quad(i=0,1,2,3),                                      \tag{S6}
\]

and

\[
 r_0r_3s_1s_2,\qquad s_0s_3r_1r_2.                      \tag{S7}
\]

Expanding the two minima in each of the twelve expressions (S5) gives 48 rank products; (S6) contributes eight, for the 56 unimodular bases. The two products (S7) are precisely the parity bases. These identities are finite integer determinant statements, also checked by the supplied generator.

Equation (S4) follows by expanding \(N=\sum_r\delta_r P_r\) into its nested spectral projectors and applying the rank lemma to each term. Every expansion weight is nonnegative. No claim that an individual rank term attains its upper bound is needed.

## 3. The exact diagonal coefficients

Let \(I_r=\{\sigma_1,\ldots,\sigma_r\}\). For an ordered rank tuple set

\[
c(r)=\#\{(x,h_1,h_2,h_3)\in\mathbb Z_7^4:
 x+e_1h_1+e_2h_2+e_3h_3\in I_{r_e}\text{ for all }e\}.
                                                               \tag{S8}
\]

The nonnegative cube formula for the diagonal objective gives the exact identity

\[
H_7(\mu^{\rm cen})=\sum_r c(r)\prod_e\delta_{r_e}.        \tag{S9}
\]

Because the same increments occur at all eight vertices, terms whose rank tuples have the same multiset are the same polynomial monomial. For each nondecreasing tuple \(t=(t_1,\ldots,t_8)\), define

\[
B_t=\sum_{\operatorname{sort}(r)=t}b(r),\qquad
C_t=\sum_{\operatorname{sort}(r)=t}c(r).
\]

There are \(\binom{14}{8}=3003\) such monomials. The supplied exact certificate verifies

\[
\boxed{\quad 8C_t-3B_t\ge0\qquad\text{for all 3003 tuples }t.\quad}   \tag{S10}
\]

All quantities in this computation are integers. The sole zero slack is

\[
t=(4,4,4,4,4,4,4,4),\qquad B_t=256,\quad C_t=96.
\]

Every other one of the 3002 slacks is strictly positive. Thus

\[
\mathcal U_7(\delta)\le\frac83 H_7(\mu^{\rm cen})
\]

for every nonnegative increment vector. Together with (S4) and the inherited complex Gram reduction, this proves (S1).

For \(\delta_4>0\) and all other increments zero, the ratio of these two polynomials is exactly \(256/96=8/3\). This proves sharpness **for the polynomial comparison used here**. At that rank-four flat spectrum, the bound \(G_7(N)\le\mathcal U_7\) need not be sharp; no physical optimizer is inferred from the coefficient equality.

## 4. Reproducibility by two exact calculations

`global_theory/rank_basis_certificate.py` enumerates all 58 integer bases, constructs \(b(r)\) for all \(7^8=5,764,801\) ordered rank tuples, and counts the \(7^4=2401\) diagonal cubes. Eight prefix sums produce \(c(r)\), after which equal polynomial monomials are combined. The array types are sufficient by explicit bounds: individual products and cube counts are at most \(7^4=2401\), and aggregate sums fit in signed 64-bit integers. Aggregation uses integer `numpy.add.at`; no floating-point sum is used to establish the certificate.

`global_theory/verify_rank_basis_independent.py` does not use that prefix-sum construction. It groups the 2401 cube configurations into 140 multisets of entry thresholds and directly expands their eight products of tail sums in the seven formal variables. It also obtains \(b(r)\) from the 22 formulas (S5)--(S7), without using the 58 determinant products. The two mathematical formulas reproduce all 3003 coefficients and all slacks exactly. Both implementations were prepared with this proof; agreement is a reproducibility check, not external peer review.

Run the following commands from the directory containing `paper.md`:

```bash
OPENBLAS_NUM_THREADS=1 python3 -B global_theory/rank_basis_certificate.py
OPENBLAS_NUM_THREADS=1 python3 -B global_theory/verify_rank_basis_independent.py
```

The principal data file is `global_theory/rank_basis_centered.json`, SHA-256
`4a7b6f678bf90e17eac61418c8b5fd4fc70f45bf5e7c29dbfc9d160c914834b9`.
The exact verifier receipt is `global_theory/rank_basis_independent_result.json`.
Additional reversed and uncentered orders are diagnostics; the theorem uses only the displayed centered order. The uncentered order produces the weaker coefficient constant \(16/5\), which explains why placement is specified.

## 5. Instance-specific certificate and scope

One can retain the full polynomial upper bound rather than replace it by a constant. For every normalized spectrum,

\[
\max_\pi H_7(\mu_\pi)
\le \max_{U,V}F_7(U\operatorname{diag}(\mu)V^T)
\le\min\{1,\mathcal U_7(\delta)\}.
\]

If the amplitudes are rational, every term in this enclosure is rational before common normalization; hence it can be evaluated without optimizing a continuous local-unitary orbit. For nonrational data the analytic inequalities remain valid; a numerical evaluation is not itself an exact certificate unless supplied with a rigorously controlled enclosure.

This is an all-spectrum guarantee, including spectra with seven unrelated amplitudes and all boundary ranks. It is mathematically different from the earlier local spectral tubes. It nevertheless leaves exact global attainment and the optimal approximation constant open.

---

# Part III. Exact subgroup-staircase attainment

## 1. Setting and the global theorem

Let \(G\) be a finite abelian group of odd cardinality \(d\), written additively. Use its usual Weyl system on \(\mathbb C^G\), with displacement labels \(G\times\widehat G\). Thus translations act on \(G\), phases are characters of \(G\), and all local bases are allowed to vary through the full group \(U(d)\). The theorem covers a cyclic odd qudit \(G=\mathbb Z_d\), an odd-prime tensor system \(G=\mathbb F_p^n\), and products of odd-order cyclic factors. These are different Weyl models and are not identified merely because their Hilbert-space dimensions coincide.

For a coefficient matrix \(A\in\mathbb C^{G\times G}\), let

\[
F_G(A)=d^{-2}\sum_{a,c\in G}\sum_{\chi,\psi\in\widehat G}
\left|\sum_{j,k\in G}A_{jk}\overline{A_{j+a,k+c}}\chi(j)\psi(k)\right|^4.
\]

For a nonnegative vector \(\lambda\in\mathbb R_+^G\), character orthogonality gives its diagonal value

\[
H_G(\lambda)=F_G(\operatorname{diag}\lambda)
 =\sum_{x,h_1,h_2,h_3\in G}\prod_{e\in\{0,1\}^3}
 \lambda(x+e_1h_1+e_2h_2+e_3h_3).                    \tag{O1}
\]

Let

\[
H_0\subseteq H_1\subseteq\cdots\subseteq H_m\subseteq G
\]

be any nested chain of subgroups, and let \(c_0,\ldots,c_m\ge0\). Define the subgroup-staircase amplitudes by

\[
\lambda(x)=\sum_{j=0}^m c_j\mathbf1_{H_j}(x).        \tag{O2}
\]

No full-support assumption is imposed; neither \(H_0=\{0\}\) nor \(H_m=G\) is required. Zero coefficients, repeated subgroups and zero Schmidt amplitudes are harmless. For a physical state divide by \(\|\lambda\|_2\) when the vector is nonzero.

**Theorem O.** For every spectrum (O2),

\[
\boxed{\quad
\max_{U,V\in U(d)}F_G(U\operatorname{diag}(\lambda)V^T)
=H_G(\lambda)=\max_{\pi\in S_d}H_G(\lambda_\pi).
\quad}                                                    \tag{O3}
\]

The first maximum is over the full complex two-sided local-unitary orbit. It can equally be taken over \(SU(d)\), since scalar phase corrections have no effect on the objective. The assertion is not merely optimality within a subgroup-preserving basis class. No classification of all equality pairs \((U,V)\) is claimed.

In cyclic dimension seven the only subgroup chain has ranks 1 and 7, so this theorem supplies a shorter proof of the previously known single larger outlier family. That special case is inherited, not a new mathematical coverage claim. Its genuinely larger exact scope includes arbitrary nonnegative multistep amplitudes on proper subgroup chains in composite odd cyclic dimensions and odd tensor-Pauli systems.

## 2. Four-replica compression and the 58 rank bounds

The complex positive Gram-kernel reduction, which follows from the feature map \(z\mapsto z\otimes z\otimes\bar z\otimes\bar z\), gives

\[
\max_{U,V}F_G(U\operatorname{diag}(\lambda)V^T)
=\max_U G_G(U\operatorname{diag}(\lambda)U^*),
\]

where

\[
G_G(N)=d^{-2}\sum_{g,h\in G\times\widehat G}
 |\operatorname{Tr}(W_gNW_hN)|^4.
\tag{O4}
\]

This reduction is an inherited standard positive-kernel argument, not a new principle. It is valid for singular nonnegative \(N\).

Use the replica order with signs \((+,-,-,+)\). Then

\[
Q=d^{-2}\sum_g W_g\otimes\bar W_g\otimes\bar W_g\otimes W_g
\]

is an orthogonal projection. The Weyl multipliers cancel between the two positive and two conjugate factors, so this is the group average of an ordinary unitary representation. Its orthonormal basis is

\[
|\Phi_{u,v}\rangle=d^{-1/2}\sum_{x\in G}
 |x,x+v,x+u,x+u+v\rangle,\qquad u,v\in G.
\tag{O5}
\]

Indeed character summation enforces the parallelogram equation, translation averaging fixes the common shift, and the \(d^2\) displayed vectors are orthonormal. Set \(T(N)=N\otimes\bar N\otimes\bar N\otimes N\). Expanding the trace yields

\[
G_G(N)=d^2\operatorname{Tr}(Q T(N) Q T(N)).             \tag{O6}
\]

The rank lemma in the companion analytic module applies to arbitrary four projectors in each of the two arguments. In the two-face labeling of the cube, its right side is

\[
d^2\operatorname{Tr}(Q A Q B)
\le b(r):=\min_{B_0\in\mathcal B}\prod_{e\in B_0}r_e,
\tag{O7}
\]

where \(r_e\) are the eight ranks and \(\mathcal B\) consists of the 58 nonsingular four-vertex subsets of the Boolean cube rows \((1,e_1,e_2,e_3)\). Their determinants are \(\pm1\) or \(\pm2\). The 56 unimodular bases come from the twelve drop-one and eight cross inequalities; the two additional parity bases require odd order.

The odd-order step works on any \(G\), not just a prime field: the map

\[
(i,j)\longmapsto((i+j)/2,i-j)
\]

is a bijection of \(G^2\). On two replicas with the same Weyl sign, simultaneous Weyl translation acts only on the center coordinate; the relative coordinate is fixed. Thus the four-copy projector is a maximally entangled center projector tensored with identities on the two relative coordinates. Keeping projectors only in the two positive slots of \(A\) and the two negative slots of \(B\) gives the exact trace \(r_0r_3s_1s_2/d^2\), and exchanging signs gives the other parity bound. Positivity permits dropping the remaining projectors. All of these arguments use character orthogonality, not a vector-space structure over one prime.

## 3. A subgroup cube-counting lemma

This is the new arithmetic ingredient that makes every rank term exact for (O2).

Let \(K_e\) be eight subgroups from one chain in \(G\), and put \(r_e=|K_e|\). Define

\[
C(K)=\#\{z=(x,h_1,h_2,h_3)\in G^4:
 \ell_e z\in K_e\text{ for every }e\in\{0,1\}^3\},
\quad \ell_e=(1,e_1,e_2,e_3).
\]

**Lemma O1.**

\[
\boxed{\quad C(K)=\min_{B_0\in\mathcal B}\prod_{e\in B_0}|K_e|.\quad}
\tag{O8}
\]

**Proof.** Choose a nonsingular basis \(B_0\) minimizing the displayed rank product. Its row matrix \(L_{B_0}\) has determinant \(\pm1\) or \(\pm2\). As multiplication by two is an automorphism of every finite odd group, \(z\mapsto L_{B_0}z\) is a bijection of \(G^4\): use the integer adjugate and the inverse of multiplication by the determinant.

For any row \(e\notin B_0\), write over the rationals

\[
\ell_e=\sum_{b\in B_0}\alpha_{e,b}\ell_b.
\]

Each coefficient is an integer or half-integer by the same adjugate formula. If \(\alpha_{e,b}\ne0\), exchanging row \(b\) for \(e\) gives another nonsingular cube basis. Minimality of \(B_0\) then gives

\[
|K_b|\le|K_e|.
\]

Since all subgroups belong to one chain, this means \(K_b\subseteq K_e\). Integer multiplication preserves every subgroup. Division by two also preserves it: the restriction of multiplication by two is a bijection of the finite odd subgroup itself. Hence if the four basis values \(\ell_bz\) belong to their respective \(K_b\), every nonbasis row is a sum of elements of \(K_e\), and belongs to \(K_e\). Conversely, all eight constraints include the four basis constraints.

The full constraint set is therefore in bijection under \(L_{B_0}\) with the product \(\prod_{b\in B_0}K_b\). Its cardinality is \(\prod_{b\in B_0}|K_b|\), exactly the minimum in (O8). This proves the lemma. ∎

The proof does not require a prime-power group, a cyclic chain of any particular index, or independent minimizations at different primes. The same minimal basis controls the entire finite odd group. No conclusion of this form is asserted for even-order groups, because the parity determinants cease to be invertible there.

## 4. Proof of the global theorem

Let \(E_j\) denote the coordinate projection onto \(\mathbb C^{H_j}\). The diagonal matrix \(D\) in (O2) is

\[
D=\sum_j c_j E_j.
\]

After an arbitrary common unitary change of basis, \(N=UDU^*=\sum_j c_jP_j\), where \(P_j=UE_jU^*\) are orthogonal projections of ranks \(|H_j|\). Expand both fourth tensor factors in (O6). A term is specified by eight subgroup indices, one at each cube vertex; its coefficient is the product of eight nonnegative \(c_j\)'s. The rank lemma (O7) bounds its compressed trace by \(b(r)\).

For the coordinate projectors \(E_j\), the same term in the diagonal cube expansion (O1) is exactly the count \(C(K)\). Lemma O1 says \(C(K)=b(r)\). Thus every term separately is at most its coordinate-projector value, and the nonnegative coefficients can be summed:

\[
G_G(UDU^*)\le G_G(D)=H_G(\lambda).
\]

The inherited Gram reduction proves the first equality of (O3). Every computational permutation is one of the allowed local-unitary orbit points. It follows that none can exceed the displayed placement, while the placement itself is among them. This proves the second equality. ∎

## 5. An explicit exact polynomial and finite checks

For each eight-tuple of subgroup indices \(j_e\), let

\[
b(j)=\min_{B_0\in\mathcal B}\prod_{e\in B_0}|H_{j_e}|.
\]

Then the optimized, unnormalized fourth moment is the explicit polynomial

\[
\max_{U,V}F_G(UDV^T)=\sum_{(j_e)}b(j)\prod_e c_{j_e}.       \tag{O9}
\]

In particular, the polynomial depends on the subgroup ranks and coefficients, and not on additional details of the ambient odd group or subgroup embeddings. The normalization is

\[
\|\lambda\|_2^2=\sum_{i,j}c_i c_j\,|H_{\min(i,j)}|,
\]

so the physical optimum is (O9) divided by this quantity to the fourth power. This gives exact resource values on multilevel spectral families without a continuous local-unitary optimization.

`global_theory/verify_subgroup_staircases.py` checks (O8) by two finite formulas: direct enumeration of all \(|G|^4\) group cubes followed by threshold counts, and the 58 integer basis products. The examples include \(\mathbb Z_9\) with ranks \(1,3,9\), \(\mathbb Z_{15}\) with chains \((1,3,15)\) and \((1,5,15)\), and \(\mathbb F_3^2\) with ranks \((1,3,9)\). It verifies every ordered eight-tuple of levels in each example, not merely a few numerical coefficient choices. These finite checks supplement the universal analytic proof; they are not extrapolated to prove it.

## 6. Attribution and remaining boundaries

Sierant's qubit dyadic-staircase theorem (arXiv:2609.13106v2, Sections IV and Appendix A) is the closest source for the positive projector expansion and the twenty rank bounds. The present result uses the complex odd-Weyl model and its extra two parity bounds; the counting proof above works for arbitrary subgroup chains over every finite odd abelian group. The extension must not be described as inventing the positive expansion or as improving the qubit theorem in its own model.

For cyclic prime dimension seven, arbitrary multistep spectra are not subgroup staircases, and (O3) does not solve their exact optimization. The separate certified full-spectrum comparison supplies an approximation for them. General spectra outside the stated subgroup family, even-order analogues not covered by the cited qubit result, and all two-sided equality factors remain outside this theorem.

---

# Part IV. Cosine cones approaching flatness

The quartic expansion and full two-sided positive-Gram reduction are proved in Supplements C and D. Their hypotheses and normalization are used below.

## 1. Statement

Let `p` be an odd prime and let `W_g`, `g in F_p^2`, be symmetric cyclic Weyl operators with `W_g^*=W_{-g}`, `Tr(W_g)=p 1_{g=0}` and the usual symplectic product law. Define

\[
 K(X)=\sum_g|\operatorname{Tr}(W_gX)|^4,
 \qquad
 G(N)=p^{-2}\sum_{g,h}|\operatorname{Tr}(W_gNW_hN)|^4.
\]

Choose `c != 0` such that

\[
 \arg c\notin (\pi/p)\mathbb Z,
 \qquad \mu_j^0=c\omega^j+\bar c\omega^{-j},\quad
 \omega=e^{2\pi i/p},\quad 0\le j< p.
 \tag{1}
\]

The numbers `mu_j^0` are real, pairwise distinct and sum to zero. They are not a one-outlier spectrum. Let `D_mu=diag(mu)` in exactly the cyclic labeling of (1).

**Theorem 1 (a full-dimensional cone with a uniform radial interval).** There exist `epsilon>0` and `tau>0`, depending on `p,c`, such that, for every real vector `mu` satisfying

\[
 \sum_j\mu_j=0,\qquad \|\mu-\mu^0\|_2<\epsilon,
 \tag{2}
\]

and every `0<|t|< tau`, all entries of `1+t mu` are positive and

\[
 \max_{U\in U(p)}G\bigl(U(I+tD_\mu)U^*\bigr)
       =G(I+tD_\mu).
 \tag{3}
\]

All maximizers of this positive-Hermitian reduced problem are precisely the Clifford conjugates of `I+tD_mu`. Consequently, for

\[
 \lambda_j=\frac{1+t\mu_j}{\sqrt{p+t^2\|\mu\|_2^2}},
 \tag{4}
\]

the complete two-sided physical objective from the original problem satisfies

\[
 \max_{U,V\in SU(p)}F_p(UD_\lambda V^{\mathsf T})
      =H_p(\lambda)=\max_{\pi\in S_p}H_p(\lambda_\pi).
 \tag{5}
\]

The assertion includes every permutation on the right, every complex local unitary on the left, and an open set of independently varying spectral directions. It is not merely a local maximum on a single fixed orbit. Both constants are uniform as `t` approaches zero. One may additionally restrict (2) to the sphere `||mu||_2=||mu^0||_2`; this gives an open angular cap, and (4) with `t>0` gives a full-dimensional open cone approaching the flat normalized Schmidt vector. For `p=7`, this is an open set in the six-dimensional Schmidt simplex, containing only spectra with seven distinct amplitudes after shrinking `epsilon` if necessary.

The theorem does not state that all directions from flatness are covered. It supplies no radius uniform in `arg c` as an eigenvalue collision is approached. The positive-Hermitian equality classification is not a classification of every pair `(U,V)` saturating the preceding two-sided Gram inequality.

## 2. An exact quartic inequality and its complete equality set

For any traceless Hermitian `X`, put `s=Tr(X^2)`. Orthogonality gives

\[
 x_{-g}=\bar x_g,\quad x_0=0,\quad
 \sum_g|x_g|^2=ps,\qquad x_g=\operatorname{Tr}(W_gX).
\]

Since `p` is odd, partition the nonzero labels into pairs `{g,-g}` and put `a_r=|x_g|^2` for one representative of each pair. Then

\[
 \sum_ra_r=\frac{ps}{2},\qquad
 K(X)=2\sum_ra_r^2\le\frac{p^2s^2}{2}.
 \tag{6}
\]

The exact deficit is

\[
 \frac{p^2s^2}{2}-K(X)=4\sum_{r< q}a_ra_q.
 \tag{7}
\]

For `X != 0`, equality holds if and only if exactly one conjugate Weyl pair has a nonzero coefficient. Equivalently,

\[
 X=c'W_g+\bar c'W_{-g},\qquad g\ne0,
 \tag{8}
\]

for some `c' != 0`. This follows directly from (7) and the Weyl expansion; it requires no numerical optimization.

Every nonzero `W_g` in prime dimension has the simple spectrum consisting of all `p`th roots of unity: its `k`th trace vanishes for `1<=k< p`, since `kg != 0`, and `W_g^p=I`. Hence the spectrum of (8) is `c'omega^j+conj(c')omega^{-j}`. For (1),

\[
 s=2p|c|^2,\qquad
 \operatorname{Tr}(D_{\mu^0}^{\,p})=2p\operatorname{Re}(c^p).
 \tag{9}
\]

For the second identity, expand `(c omega^j+conj(c)omega^{-j})^p` and sum over `j`. The exponent `p-2k` is a multiple of the odd prime `p` only for `k=0,p`.

If (8) is isospectral with `D_mu0`, (9) implies

\[
 |c'|=|c|,
 \qquad \operatorname{Re}((c')^p)=\operatorname{Re}(c^p),
 \quad\text{thus}\quad
 c'=c\omega^k\ \text{or}\ c'=\bar c\omega^k
 \tag{10}
\]

for an integer `k`. Conversely these possibilities have the same spectrum. Every matrix in (8),(10) is a Clifford conjugate of `D_mu0`. Indeed, prime-dimensional Clifford conjugations send any nonzero Weyl label to any other, Weyl displacements supply `p`th-root phases, and parity sends a Weyl operator to its inverse. These facts can also be checked using the finite Fourier transform, quadratic phase gates and affine permutations: Fourier and quadratic phases generate the elementary `SL(2,F_p)` transformations, which are transitive on nonzero labels; displacements give the symplectic phase factors.

Thus the complete global maximizing set of `K` on the orbit of `D_mu0` is finite and consists exactly of its Clifford conjugates. There are no unexamined non-Clifford equality cases. The phase restriction in (1) gives a simple spectrum, because equality of two different cosine values would require `arg c` to be an integer multiple of `pi/p`. This ensures that each maximizing matrix corresponds to a single point of the flag manifold `U(p)/T^p`.

For a diagonal matrix, the same argument shows that the only maximizing placements of `mu0` are its affine cyclic permutations. These are all equivalent under Clifford conjugation. This observation is not used to omit other permutations from the final comparison.

## 3. Exact Hessian on the entire unitary orbit

**Lemma 2.** Let `Y` be any nonzero matrix of the form (8), with `s=Tr(Y^2)`. For any anti-Hermitian matrix `A`, set

\[
 X(u)=e^{uA}Ye^{-uA},\qquad V=[A,Y].
\]

Then

\[
 \left.\frac{d^2}{du^2}K(X(u))\right|_{u=0}
      =-2p^2s\|V\|_F^2.
 \tag{11}
\]

**Proof.** Write `r0` for the sole active Weyl pair of `Y`, and `M=ps/2`. Unitary conjugation preserves `s`, so the sum of pair energies is constantly `M`. Moreover, both active Weyl operators commute with `Y`, and cyclicity of trace yields

\[
 \operatorname{Tr}(W_{\pm g}[A,Y])
    =\operatorname{Tr}([Y,W_{\pm g}]A)=0.
\]

For every inactive pair, the corresponding energy along the path is

\[
 a_r(u)=u^2|\operatorname{Tr}(W_rV)|^2+O(u^3).
\]

Let `b(u)` be the sum of these inactive energies. Hermitian Weyl Parseval, the vanishing trace of `V`, and the vanishing active derivatives give

\[
 b(u)=\frac p2\|V\|_F^2u^2+O(u^3).
\]

Substitute `a_r0=M-b(u)` into `K=2 sum a_r^2`. The other squared pair energies are `O(u^4)`. Therefore

\[
 K(X(u))=2M^2-p^2s\|V\|_F^2u^2+O(u^3),
\]

which proves (11). All quantities are real; no restriction to real unitary perturbations has been made. ∎

For the simple spectrum in (1), choose the usual local flag coordinates `A` with zero diagonal in its eigenbasis. If

\[
 \gamma=\min_{j\ne k}|\mu_j^0-\mu_k^0|>0,
\]

then

\[
 \|[A,D_{\mu^0}]\|_F^2
   =\sum_{j\ne k}|A_{jk}|^2|\mu_j^0-\mu_k^0|^2
   \ge\gamma^2\|A\|_F^2.
 \tag{12}
\]

Consequently every global quartic maximizer is a strictly nondegenerate maximum on the whole flag manifold. Equations (11),(12), rather than compactness or continuity alone, are the needed control near the equality set.

## 4. A smooth objective at the flat spectrum

For traceless Hermitian `X`, the inherited exact identity is

\[
 G(I+tX)=p^4+12K(X)t^4+C_5(X)t^5+C_6(X)t^6
                         +C_7(X)t^7+C_8(X)t^8.
 \tag{13}
\]

The functions `C_j` are polynomials in the real and imaginary matrix entries; their formulas and full proof are in Supplement C. This identity is for the unnormalized matrix. The final physical normalization is independent of orientation and is applied only after maximization.

On the fixed compact flag manifold `M=U(p)/T^p`, define

\[
 \Phi(\mu,t,[U])=
 K(UD_\mu U^*)+\frac{t}{12}C_5(UD_\mu U^*)
 +\frac{t^2}{12}C_6(UD_\mu U^*)
 +\frac{t^3}{12}C_7(UD_\mu U^*)
 +\frac{t^4}{12}C_8(UD_\mu U^*).
 \tag{14}
\]

It is smooth jointly in all real parameters, including `t=0`, and equals `[G(I+tUD_muU*)-p^4]/(12t^4)` for `t != 0`. At `mu=mu0,t=0`, its entire global maximizing set is the finite Clifford set identified above.

We also need persistent stationarity, not just a nearby moving maximum. Both `K` and `G` are invariant under conjugation by every Weyl operator, and under Clifford conjugation, as follows by relabeling the Weyl sums and discarding scalar phases inside absolute values. A diagonal matrix is fixed by conjugation by `Z=diag(1,omega,...,omega^(p-1))`. Any invariant real smooth functional has a gradient at that matrix commuting with `Z`; since `Z` has simple spectrum, that gradient is diagonal. Every tangent `[A,D_mu]` has zero diagonal. Thus every diagonal placement is an exact stationary point on its unitary orbit. The same is true for each Clifford-conjugate placement.

This argument applies to (14) for every `mu` with zero sum and every `t`, including zero. Fix Clifford representatives `C_1,...,C_m` of the finite maximizing points at `(mu0,0)`. For all neighboring parameters, each `[C_j]` is therefore exactly stationary, and Clifford invariance gives

\[
 \Phi(\mu,t,[C_j])=\Phi(\mu,t,[I]).
 \tag{15}
\]

The centers remain fixed as parameters vary. This is the property that prevents a competing nearby maximum from shifting away from the computational placements.

## 5. Uniform local and remote control: proof of Theorem 1

Choose a small disjoint coordinate neighborhood about each of the finitely many points `[C_j]`, using `[C_j e^A]` with `A` anti-Hermitian and zero diagonal. By (11),(12), the Hessian at its center for `(mu0,0)` is bounded above by

\[
 -2p^2s\gamma^2\|A\|_F^2.
\]

Continuity of the Hessian, the finite number of centers, and restriction to a sufficiently small coordinate ball imply the following uniform assertion. There are a radius `r>0`, a parameter neighborhood of `mu0`, and a radial interval about `t=0` such that throughout each chart ball the coordinate Hessian of `Phi` is at most `-p^2s gamma^2` times the coordinate Euclidean metric. Persistent stationarity at `A=0` and Taylor's formula along `u A` therefore give, for every nonzero `A` in that ball,

\[
 \Phi(\mu,t,[C_j e^A])
 \le\Phi(\mu,t,[C_j])-\tfrac12p^2s\gamma^2\|A\|_F^2.
 \tag{16}
\]

Take smaller chart balls still covered by this inequality. The complement of their union in `M` is compact and contains no global maximizer of `Phi(mu0,0,.)`. Its maximum is therefore smaller by some `eta>0`. Uniform continuity on this fixed compact complement allows the parameter neighborhood and radial interval to be shrunk so that both the outside values and the center value differ from their base values by less than `eta/4`. Consequently the whole complement remains at least `eta/2` below a center value. Inside each chart ball (16) gives strict loss away from the center. This proves that the exact global maximizing set for every such `(mu,t)` is the same finite set `[C_j]`.

This compactness step is justified by the preceding complete equality classification and strict Hessian estimate. It does not infer global attainment merely from a numerical search, fixed-spectrum continuity, or local optimality.

Shrink `epsilon` once more so that all spectra in (2) remain simple and bounded. Shrink `tau` so that `|t|max_j|mu_j|<1/2` throughout the parameter set. The matrices `I+tD_mu` are then positive definite. For `t != 0`, maximization of (14) is exactly maximization of `G(I+tUD_muU*)`, since the factor `12t^4` is positive. Equations (3) and its reduced equality assertion follow.

The preserved Gram-kernel theorem equates this positive-Hermitian maximum with the full two-sided local-unitary maximum of `F`. Dividing by `(p+t^2||mu||_2^2)^4` gives the normalized physical functional. A permutation is a particular unitary orbit point, and the identity permutation achieves (3), so the comparison with every permutation in (5) follows automatically. Global phase and determinant corrections give the stated `SU(p)` convention. ∎

## 6. A completely explicit algebraic center in dimension seven

Let `S` be the cyclic shift matrix on seven coordinates and set

\[
 Y=(1+i)S+(1-i)S^*.
 \tag{17}
\]

This is a Hermitian Gaussian-integer matrix. Its seven eigenvalues, with the cyclic labeling used in the theorem, are

\[
 \mu_j^0=2\sqrt2\cos(\pi/4+2\pi j/7).
\]

They are the distinct real roots of

\[
 \boxed{x^7-14x^5+56x^3-56x-16.}
 \tag{18}
\]

Indeed the general characteristic polynomial of `cS+conj(c)S^*` is the monic polynomial determined by `2|c|^p T_p(x/(2|c|))-2 Re(c^p)`. Here `|c|^2=2`, `(1+i)^7=8-8i`, and the displayed formula follows from `2T_7(z)=128z^7-224z^5+112z^3-14z`. Direct integer characteristic-polynomial verification is supplied separately.

For this center,

\[
 s=28,\qquad K(Y)=19208,
 \qquad K''(Y;[A,Y])=-2744\|[A,Y]\|_F^2.
 \tag{19}
\]

Thus the theorem applies to a specified exact algebraic center and an actual open cone of general seven-distinct-amplitude directions. The constants `epsilon,tau` in this proof are existential; no numerical radius is claimed. The accompanying finite computations check the exact center and Hessian identities; they do not replace the uniform compactness proof or claim that finitely many tests cover every spectrum.

## 7. An explicit global quartic distance gap for the seven-dimensional center

The compactness proof above does not need a numerical radius. Nevertheless, its global localization input can be made completely quantitative for (17).

Let `M0` be the finite Clifford orbit of `Y` from (17). For every Hermitian `X` isospectral with `Y`,

\[
 \boxed{19208-K(X)\ge
       \frac{7}{4\cdot98^5}\operatorname{dist}_F(X,M_0)^2.}
 \tag{20}
\]

This is an exact lower bound, not a fitted numerical minimum. Its proof follows.

### 7.1 Arithmetic separation of nonaffine spectral placements

For a real diagonal vector `v` obtained by permuting `mu0`, its zero-frequency coefficient vanishes and the total conjugate-pair Fourier energy is

\[
 M=\frac{7\|v\|_2^2}{2}=98.
\]

Let `x_b=sum_j v_j omega^(bj)` for `b != 0`. If this placement is not affine cyclic, then

\[
 \Delta_b=98-|x_b|^2>0.
 \tag{21}
\]

Indeed equality would force all other Fourier pairs to vanish by Parseval. Then `v_j=c'omega^(bj)+conj(c')omega^(-bj)`. The spectral identities (9),(10), and the distinctness of the entries of `mu0`, force the placement to be affine. Conversely every affine placement is a single-mode vector.

Each `Delta_b` is an algebraic integer in the maximal real subfield of `Q(i,omega)=Q(zeta_28)`, which has degree six over `Q`. Under every embedding of this real field, `i` is replaced by `i` or `-i`, and `omega` by `omega^a` with `a in F_7^*`. The vector `mu0` is thereby permuted (complex conjugation of `c=1+i` just reverses its cyclic spectrum). In particular its zero sum and squared norm 28 are preserved. Complex conjugation commutes with these cyclotomic embeddings, so the image of `|x_b|^2` is still the squared modulus of the corresponding Fourier coefficient. Weyl Parseval therefore places each conjugate of `Delta_b` in `[0,98]`. Since (21) is nonzero and embeddings are injective, no conjugate is zero. Its field norm is a positive nonzero integer. Bounding the other five factors by 98 proves

\[
 \Delta_b\ge98^{-5}.
 \tag{22}
\]

Let `E_b` be the real two-dimensional subspace of vectors `c'omega^(bj)+conj(c')omega^(-bj)`. Orthogonal Fourier projection gives

\[
 \operatorname{dist}(v,E_b)^2
   =28-\frac{2}{7}|x_b|^2
   =\frac{2}{7}\Delta_b.
\]

Consequently every nonaffine permutation has distance at least

\[
 \beta=\sqrt{\frac{2}{7\cdot98^5}}
 \tag{23}
\]

from every such single-mode plane. The estimate covers all permutations; the affine orbit reduction in the finite verifier is only an independent check of the enumeration used in numerical diagnostics.

### 7.2 Spectral localization without a numerical eigenvalue argument

Choose the conjugate Weyl pair carrying the largest energy of `X`, and let `X0` be the orthogonal Hilbert--Schmidt projection of `X` onto its real single-mode plane. Put `r=||X-X0||_F` and `delta=19208-K(X)`. With `m` the largest pair energy, `sum a_r=M=98` and

\[
 \delta=2(M^2-\sum_ra_r^2)\ge2M(M-m)=686r^2.
 \tag{24}
\]

Conjugate by a Clifford so that `X0` is diagonal in the computational basis. Its eigenvalue vector `nu` belongs to a single-mode plane. There is a permutation `v` of `mu0` satisfying

\[
 \|\nu-v\|_2\le\|X-X_0\|_F=r.
 \tag{25}
\]

For completeness, (25) follows from diagonalizing both Hermitian matrices. The matrix of squared overlaps of their orthonormal eigenbases is doubly stochastic. Its Birkhoff decomposition shows that `Tr(XX0)` is a convex combination of permutation pairings of the eigenvalue vectors. At least one such pairing is no smaller than this average; subtracting twice the pairing from the sum of squared eigenvalue norms proves (25).

If `r< beta`, (23),(25) imply that `v` is an affine permutation. Its single-mode plane must also be the plane of `X0`: distinct real Fourier-pair planes are orthogonal, so membership in a different plane would give `||nu-v||_2 >= ||v||_2 = sqrt(28) > beta`, contrary to (25). Hence its diagonal matrix `Y1` belongs to `M0` and to the same single-mode plane as `X0`. Orthogonality of `X-X0` to that plane yields

\[
 \|X-Y_1\|_F^2=r^2+\|X_0-Y_1\|_F^2\le2r^2.
 \tag{26}
\]

Writing `rho=dist_F(X,M0)`, (24),(26) give `delta>=343 rho^2` in this case. If `r>=beta`, (24) gives `delta>=686 beta^2`. Every matrix in the orbit has Frobenius norm `sqrt(28)`, so `rho^2<=112`; therefore

\[
 \delta\ge\frac{686\beta^2}{112}\rho^2
   =\frac{7}{4\cdot98^5}\rho^2.
\]

The same weaker bound also holds when `r< beta`, proving (20). This argument uses exact spectral matching and an algebraic-integer separation bound; floating-point eigenvalues play no role.

## 8. A verified explicit radial interval for the original physical objective

For the specific seven-dimensional center (17), the radius in the radial parameter need not remain existential. Put

\[
 \kappa=\frac{7}{4\cdot98^5}=\frac1{5165261696}.
\]

**Theorem 3 (explicit finite-contrast certificate).** For every Hermitian `X` isospectral with (17), and every real `t` with `0<|t|<=2^-64`,

\[
 G(I+tY)-G(I+tX)
   \ge6\kappa t^4\operatorname{dist}_F(X,M_0)^2.
 \tag{27}
\]

All the matrices in (27) are positive definite. The inequality is for the original degree-eight objective, not only its asymptotic fourth-order coefficient. After division by `(7+28t^2)^4`, it gives the same exact normalized physical comparison. Furthermore there exists `epsilon>0` such that Theorem 1 holds for all independent zero-sum spectral perturbations in (2) with the **specified** uniform interval `0<|t|<=2^-64`.

### 8.1 A global quadratic estimate on every higher coefficient

We record an elementary spectral estimate. Let `P` be a real polynomial on traceless Hermitian matrices, invariant under Weyl conjugation, of homogeneous degree `j`. Suppose

\[
 |P(Z)|\le B\|Z\|_F^j
\]

on that real vector space. Its symmetric real multilinear polarization `L` satisfies

\[
 |L(Z_1,\ldots,Z_j)|\le\frac{j^j}{j!}B\prod_k\|Z_k\|_F.
 \tag{28}
\]

Indeed the real polarization identity writes `L` as `1/(2^j j!)` times the signed sum of `P(sum epsilon_k Z_k)` over the `2^j` signs. For unit vectors the argument has norm at most `j`; homogeneity gives (28). Thus, on the ball of radius `R`,

\[
 \|DP\|\le j\frac{j^j}{j!}BR^{j-1},\qquad
 \|D^2P\|\le j(j-1)\frac{j^j}{j!}BR^{j-2}.
 \tag{29}
\]

At `D_mu0`, invariance makes the gradient diagonal, as proved in Section 4. Write this gradient as `diag(g)`, choosing its trace-zero representative. If `X=U D_mu0 U^*` and `E=X-D_mu0`, then

\[
 \operatorname{Tr}(\operatorname{diag}(g)E)
   =\sum_{a,b}|U_{ab}|^2g_a(\mu_b^0-\mu_a^0),
\]

while the exact spectral variance identity is

\[
 \|E\|_F^2=\sum_{a,b}|U_{ab}|^2(\mu_a^0-\mu_b^0)^2.
\]

Since every nonzero eigenvalue difference is at least `gamma`,

\[
 |DP(D_{\mu^0})[E]|\le\frac{\|g\|_\infty}{\gamma}\|E\|_F^2.
 \tag{30}
\]

The segment joining the two isospectral matrices lies in the Frobenius ball of radius `sqrt(28)<6`. Taylor's formula, (29),(30), `R=6`, and the rigorous root separation `gamma>1/4` supplied by the rational isolating intervals of (18) therefore imply

\[
 |P(X)-P(D_{\mu^0})|
 \le A_j\|X-D_{\mu^0}\|_F^2,
\quad
 A_j=\frac j2\frac{j^j}{j!}B6^{j-2}(j+47).
 \tag{31}
\]

The same estimate holds relative to every point of `M0`, because the coefficients in (13) are also Clifford invariant. The use of a diagonal gradient and the exact spectral variance identity is essential: an unrestricted first-order Lipschitz estimate would not be sufficient near the maximizing set.

### 8.2 Exact constants and completion of the comparison

The inherited uniform coefficient estimates in (13), specialized to seven dimensions, permit the integer bounds

\[
 |C_5(Z)|\le172\|Z\|_F^5,\quad
 |C_6(Z)|\le88\|Z\|_F^6,\quad
 |C_7(Z)|\le14\|Z\|_F^7,\quad
 |C_8(Z)|\le\|Z\|_F^8.
 \tag{32}
\]

For example, use `147^(1/4)<7/2` and `sqrt(3)<7/4` in Supplement C's estimates; these choices round the first two constants upwards. The coefficient polynomials are real on Hermitian matrices. Their Weyl and Clifford invariance follows by comparing equal powers of `t` in the invariant polynomial `G(I+tZ)`.

Applying (31) gives the following exact rational constants:

\[
 A_5=125775000,\qquad A_6=\frac{5875296768}{5},
\]
\[
 A_7=\frac{16810159716}{5},\qquad
 A_8=\frac{29896998912}{7},\qquad
 S=\sum_{j=5}^8A_j=\frac{312685314948}{35}.
 \tag{33}
\]

For `rho=dist_F(X,M0)`, choose a closest matrix in the finite set. Combining (20),(31),(32) with (13), for `|t|<=1` one obtains

\[
 G(I+tY)-G(I+tX)
 \ge t^4(12\kappa-S|t|)\rho^2.
\]

The exact fraction

\[
 \frac{6\kappa}{S}
   =\frac{5}{38454797147680967424}>2^{-64}
 \tag{34}
\]

proves (27). Also `||X||op<=sqrt(28)<6`, so positivity follows immediately for this interval.

Finally divide (27) by `12t^4` and use the smooth definition (14). Uniformly for `|t|<=2^-64`, including `t=0`,

\[
 \Phi(\mu^0,t,[I])-\Phi(\mu^0,t,[U])
   \ge\frac\kappa2
      \operatorname{dist}_F(UD_{\mu^0}U^*,M_0)^2.
 \tag{35}
\]

At each finite maximizing point this implies a negative definite flag Hessian bounded above by `-kappa gamma^2` times the coordinate metric. The chart Hessians and their dependence on `mu,t` are continuous, and the closed interval `[-2^-64,2^-64]` is compact. The local strict-concavity and remote-gap argument of Section 5 can therefore be run uniformly over this entire interval. Persistent exact stationarity of the same Clifford centers continues to hold. It gives one positive `epsilon` valid for every `t` in the stated interval. This proves the final assertion of Theorem 3 without asserting a numerical angular radius.

## 9. Relation to one-outlier neighborhoods

The earlier open tubes were based on nonflat one-outlier centers and did not produce a radial interval uniform towards the flat spectrum. Here the base optimization is the leading orientation functional at the flat spectrum, with a completely different equality mechanism: concentration on one conjugate Weyl mode. The negative definite flag-manifold Hessian, together with exact persistent computational stationarity, turns it into an actual global theorem for the original degree-eight physical objective. It permits independent spectral splitting in an open angular cap and controls remote unitary competitors by a genuine global gap.

The general original seven-dimensional problem remains open outside the proved regions. The quartic universal bound, Weyl Parseval, the exact polynomial expansion, basic Clifford transformations, compactness, and elementary differential calculus are inherited or standard inputs; the claim of new mathematical content concerns their use in the open-cone global theorem and its reduced equality classification.

---

# Part V. Uniformity over all odd abelian groups

## 1. Statement and scope

Let \(G\) be any finite abelian group of odd cardinality \(d\ge3\). Its Weyl system acts on \(\mathbb C^G\) and is indexed by \(G\times\widehat G\). For a coefficient matrix \(A\), use the normalization

\[
F_G(A)=d^{-2}\sum_{a,c\in G}\sum_{\chi,\psi\in\widehat G}
\left|\sum_{j,k\in G}A_{jk}\overline{A_{j+a,k+c}}\chi(j)\psi(k)\right|^4.
\tag{U1}
\]

For decreasing Schmidt amplitudes \(\lambda_1\ge\cdots\ge\lambda_d\ge0\), with \(\sum_i\lambda_i^2=1\), define

\[
\mathcal P_G(\lambda)=\max_{U,V\in U(d)}
 F_G(U\operatorname{diag}(\lambda)V^T),\qquad
\mathcal M_G(\lambda)=-\log\mathcal P_G(\lambda).
\tag{U2}
\]

The maxima include arbitrary complex bases on both sides and all Schmidt permutations. Replacing \(U(d)\) by \(SU(d)\) does not change them. The diagonal value is

\[
H_G(f)=\sum_{x,u,v,y\in G}
f(x)f(x+u)f(x+v)f(x+u+v)
f(y)f(y+u)f(y+v)f(y+u+v).
\tag{U3}
\]

Fix any cyclic decomposition

\[
G=\mathbb Z_{n_1}\times\cdots\times\mathbb Z_{n_m},\qquad n_i\ge3\text{ odd}.
\tag{U4}
\]

Trivial factors may be discarded. In factor \(i\), order the labels as
\(0,1,-1,2,-2,\ldots,(n_i-1)/2,-(n_i-1)/2\). Order the product by mixed-radix digits with the first factor varying fastest. Place \(\lambda_1,\ldots,\lambda_d\) in this order, obtaining \(f_\lambda\). Different decompositions may give different placements; every such placement obeys the bounds below.

Put \(K=\lfloor\log_2d\rfloor\) and

\[
Q_d(\lambda)=\sum_{k=0}^K\bigl(2^k\lambda_{2^k}^2\bigr)^4,
\quad
C_* =\frac{17\,8!}{(1-2^{-1/2})^2(1-2^{-1})^3(1-2^{-3/2})^2}
<153000000.
\tag{U5}
\]

**Theorem U.** Uniformly in the group, its order, its number of cyclic factors, the decomposition (U4), and the entire Schmidt spectrum,

\[
\boxed{\quad
H_G(f_\lambda)\le\mathcal P_G(\lambda)
\le20^4 H_G(f_\lambda),\qquad20^4=160000,
\quad}
\tag{U6}
\]

and independently

\[
\boxed{\quad
\frac{Q_d(\lambda)}{48^4}\le H_G(f_\lambda)
\le\mathcal P_G(\lambda)\le C_*Q_d(\lambda),
\qquad48^4=5308416.
\quad}
\tag{U7}
\]

The two constants in (U6) and (U7) have different uses and are not asserted to be sharp. The cyclic theorem supplies better constants when \(m=1\). Exact seven-dimensional Schmidt attainment is not implied by either bound.

The new ingredient is a mixed-radix placement whose prefix cubes and arbitrary consecutive rank intervals have uniform size bounds. The positive-kernel reduction, four-copy method, finite cube matrix, and spectral upper-bound argument are inherited from the companion modules, with closest qubit antecedents in Sierant, arXiv:2609.13106v2. The argument below explicitly checks why no number-of-factors loss appears.

## 2. Group-independent analytic input

The complex positive Gram-kernel reduction gives

\[
\mathcal P_G(\lambda)=\max_U G_G(U\operatorname{diag}(\lambda)U^*),
\qquad
G_G(N)=d^{-2}\sum_{g,h}|\operatorname{Tr}(W_gNW_hN)|^4.
\tag{U8}
\]

With replica signs \((+,-,-,+)\), let

\[
P=d^{-2}\sum_g W_g\otimes\bar W_g\otimes\bar W_g\otimes W_g,
\quad A_N=N\otimes\bar N\otimes\bar N\otimes N.
\]

The Weyl multipliers cancel; \(P\) is an orthogonal projection, with orthonormal range basis

\[
\Phi_{u,v}=d^{-1/2}\sum_{x\in G}|x,x+u,x+v,x+u+v\rangle,
\qquad G_G(N)=d^2\operatorname{Tr}(P A_N P A_N).
\tag{U9}
\]

For arbitrary eight orthogonal projectors in \(A=\bigotimes_{i=1}^4R_i\) and \(B=\bigotimes_{i=1}^4S_i\), assign their ranks to the eight rows of

\[
L=\begin{pmatrix}
1&0&0&0\\1&1&0&0\\1&0&1&0\\1&1&1&0\\
0&0&0&1\\0&1&0&1\\0&0&1&1\\0&1&1&1
\end{pmatrix},
\quad z=(x,u,v,y).
\tag{U10}
\]

Write \(\mathcal B\) for its 58 nonsingular four-row subsets and
\(b(t)=\min_{B_0\in\mathcal B}\prod_{e\in B_0}t_e\). The rank bound is

\[
d^2\operatorname{Tr}(P A P B)\le b(t).
\tag{U11}
\]

The proof in Part I, Sections 3--4, and its group formulation in Part III, Section 2, use character orthogonality and invertibility of multiplication by two. They therefore apply to every group (U4). In particular, the map \((x,y)\mapsto((x+y)/2,x-y)\) is a bijection of \(G^2\). On two same-sign Weyl copies it makes the Weyl action act only on the center. The four-copy projection becomes a Bell projection on the center variables, tensored with identities on the relative variables. This proves both additional parity rank bounds on arbitrary odd \(G\), beyond the twenty drop-one and cross bounds.

The exact finite facts used below are:

* 56 bases of (U10) have determinant \(\pm1\); two have determinant \(\pm2\).
* For determinant \(\pm1\), all row coefficients in \(L L_{B_0}^{-1}\) are integral and every row has coefficient \(\ell^1\)-norm at most 5.
* For determinant \(\pm2\), twice all these coefficients are integral and every row has coefficient \(\ell^1\)-norm at most 2.
* The minimum ranks of sets of \(j=1,\ldots,8\) rows are \(1,2,3,3,4,4,4,4\).

These are properties of the fixed displayed integer matrix, certified by rational enumeration in `global_comparison/verify_cube_geometry.py`. Every basis map \(L_{B_0}:G^4\to G^4\) is a bijection: its integer adjugate reduces invertibility to multiplication by \(1\) or \(2\), both automorphisms of \(G\).

For a basis of minimum product weight, there is also the exchange implication

\[
\alpha_{e,b}\ne0\quad\Longrightarrow\quad t_b\le t_e,
\qquad \ell_e=\sum_{b\in B_0}\alpha_{e,b}\ell_b.
\tag{U12}
\]

Indeed replacing basis row \(b\) by \(e\) is nonsingular whenever \(\alpha_{e,b}\ne0\), and would otherwise decrease the basis product. This applies without restrictions on repeated ranks or ties.

## 3. Prefix cubes in mixed-radix order

Let \(H_j\) be the product of the first \(j\) factors, with later coordinates zero, and put \(h_j=|H_j|\), \(H_0=\{0\}\), \(h_0=1\). Let \(P_r\) be the first \(r\) labels in the order of Section 1.

For \(1\le r< d\), there is a unique \(j\) with

\[
h_{j-1}\le r< h_j.
\]

Set \(h=h_{j-1}\) and \(k=\lfloor r/h\rfloor\). The prefix contains

\[
H_{j-1}\times I_k\times\{0\}_{i>j},
\tag{U13}
\]

where \(I_k\) is the first \(k\) centered labels of factor \(j\). Its size \(hk\) is at least \(r/2\), since \(r< h(k+1)\le2hk\). We call \(j\) the active layer and \(k\) its active length. If \(r'\le r< d\), then its active layer is no larger; when both active layers agree, their active lengths are ordered as well. The full prefix \(P_d=G\) will be treated separately.

Let \(C_G(t)\) count \(z\in G^4\) for which every row value \(\ell_e z\) belongs to \(P_{t_e}\).

**Lemma U1.** For every \(t\in\{1,\ldots,d\}^8\),

\[
C_G(t)\ge20^{-4}b(t).
\tag{U14}
\]

**Proof.** Choose a minimum-product basis \(B_0\). We prescribe the four basis values independently and then invert the basis map.

Suppose first that \(|\det L_{B_0}|=1\). For a basis rank \(r< d\), with active parameters \(j,h,k\), choose a value \(y_b\) whose lower coordinates range over all \(H_{j-1}\), whose higher coordinates are zero, and whose active coordinate has an integer representative satisfying

\[
|y_{b,j}|\le\left\lfloor\frac{k-1}{10}\right\rfloor.
\tag{U15}
\]

There are at least \(hk/10\ge r/20\) choices. Here the elementary integer inequality
\(2\lfloor(k-1)/q\rfloor+1\ge k/q\) is used with \(q=10\). For \(r=d\), allow all \(G\), giving \(d\) choices.

Consider a target row with \(t_e< d\), active layer \(j_e\), and active length \(k_e\). By (U12), every basis row contributing to it has rank at most \(t_e\); in particular, none has rank \(d\). A contributor from a lower active layer lies entirely in the target's unrestricted subgroup \(H_{j_e-1}\). A contributor from the same layer has active length at most \(k_e\). All higher coordinates vanish. The active coordinate of the row value has an integer representative of absolute value at most

\[
5\frac{k_e-1}{10}=\frac{k_e-1}{2}.
\]

It therefore belongs to \(I_{k_e}\), and (U13) places the whole row value in \(P_{t_e}\). Targets of rank \(d\) impose no constraint. Each independent choice of the four basis values gives a distinct cube, hence the count is at least \(20^{-4}\prod_{b\in B_0}t_b\).

If \(|\det L_{B_0}|=2\), choose instead \(y_b=2z_b\), where \(z_b\) has unrestricted lower coordinates, zero higher coordinates, and

\[
|z_{b,j}|\le\left\lfloor\frac{k-1}{8}\right\rfloor.
\tag{U16}
\]

For rank \(d\), allow all \(z_b\in G\). Doubling is a bijection on \(G\) and on each subgroup, so no choices merge. The row value is \(\sum_b(2\alpha_{e,b})z_b\); these coefficients are integers with total absolute sum at most 4. Its active coordinate is therefore bounded by \(4(k_e-1)/8\), which again suffices. The number of choices per basis row is at least \(hk/8\ge r/16\). This gives the stronger bound \(16^{-4}b(t)\) in this case and proves (U14). ∎

To deduce (U6), write \(\delta_r=\lambda_r-\lambda_{r+1}\ge0\), with \(\lambda_{d+1}=0\). Every positive \(N\) with the prescribed eigenvalues has the expansion \(N=\sum_r\delta_rR_r\), using nested spectral projections of rank \(r\). Expand both fourfold tensor factors in (U9). Each coefficient is a nonnegative product of eight \(\delta\)'s, and (U11) bounds the corresponding compressed trace by \(b(t)\).

For coordinate projections onto \(P_r\), that same term is exactly the diagonal cube count \(C_G(t)\). This follows directly from the basis \(\Phi_{u,v}\) in (U9): the two parallelograms share \(u,v\) and have independent anchors \(x,y\). Lemma U1 permits termwise comparison and summation, giving \(G_G(N)\le20^4H_G(f_\lambda)\). The lower bound is the allowed diagonal point, and (U8) proves the full two-sided assertion.

## 4. A consecutive rank interval always contains a large group box

The following lemma is what prevents loss at every factor or every mixed-radix carry.

**Lemma U2.** Any interval of \(s\) consecutive positions in the mixed-radix order, \(1\le s\le d\), contains a set of the form

\[
B=a+\bigl(H_{j-1}\times J\times\{0\}_{i>j}\bigr),
\tag{U17}
\]

where \(J\) is an ordinary consecutive interval of integer representatives in factor \(j\), and

\[
|B|\ge s/8.
\tag{U18}
\]

**Proof.** Number positions from \(0\) to \(d-1\). For \(s=1\), take the given singleton, \(H_0\) and an interval of length one in the first factor.

For \(s\ge2\), choose the unique layer \(j\) with

\[
h=h_{j-1}\le s/2< h_j=n_jh.
\tag{U19}
\]

An aligned block of \(h\) positions runs through all the lower coordinates with fixed active and higher digits. An aligned parent block of length \(h_j\) fixes the higher digits and runs through all active digits. Since \(s\ge2h\), the position interval contains at least one complete \(h\)-block. Since \(s<2h_j\), it meets at most three parent blocks.

We first find a consecutive run of complete \(h\)-blocks inside one parent block whose total size is at least \(s/4\). If \(h\ge s/4\), any complete \(h\)-block suffices. Suppose \(h< s/4\). If the interval meets only one parent block, removing its two incomplete endpoint \(h\)-blocks discards less than \(2h\); the remaining consecutive complete blocks have size greater than \(s/2\). If it meets two parent blocks, one of the two pieces has length at least \(s/2\). This piece touches the boundary between the parents, so only its other end can lose a partial \(h\)-block. Its consecutive complete blocks have size greater than \(s/2-h>s/4\). If it meets three parent blocks, the middle parent is completely contained and has length \(h_j>s/2\). All three cases yield the desired run.

Within that run the active digit indices are consecutive, and the higher digits are fixed. Among these indices, either the even or the odd indices form a subset of at least half the run's indices. The centered labels at odd indices are \(1,2,3,\ldots\); those at even indices are \(0,-1,-2,\ldots\). Thus the chosen parity class gives an ordinary consecutive interval of active labels, in increasing or decreasing order. Keep all lower coordinates for each chosen active label. This is a box (U17), and its size is at least half of \(s/4\). ∎

The proof covers intervals crossing any number of lower-factor carries because an entire lower product is one block. It does not apply a separate loss for every factor.

**Lemma U3.** For every box (U17),

\[
H_G(\mathbf1_B)\ge(|B|/3)^4.
\tag{U20}
\]

**Proof.** Translation invariance removes the coset representative \(a\). Write \(h=|H_{j-1}|\) and \(L=|J|\). In each lower coordinate all four cube variables are free; the higher coordinates are forced by the fixed coset. Therefore

\[
H_G(\mathbf1_B)=h^4H_{\mathbb Z_{n_j}}(\mathbf1_J).
\]

Translate the ordinary interval to \(\{0,\ldots,L-1\}\). Restrict each of \(x,u,v,y\) to \(\{0,\ldots,\lfloor(L-1)/3\rfloor\}\). All eight row values lie in the interval; the resulting tuples remain distinct modulo \(n_j\). There are \(\lceil L/3\rceil^4\ge(L/3)^4\) of them. This proves (U20), including \(L=1\). ∎

It follows that every consecutive rank interval of length \(s\) contains a supported indicator with cube value at least \((s/24)^4\).

## 5. The uniform spectral scale

### 5.1 Lower bound

Use the singleton at rank 1, together with the disjoint rank blocks

\[
2^{k-1}+1,\ldots,2^k,\qquad1\le k\le K.
\]

The \(k\)-th block has length \(s_k=2^{k-1}\) and every amplitude on it is at least \(\lambda_{2^k}\). Lemmas U2--U3 give a contained box \(B_k\) with

\[
H_G(\mathbf1_{B_k})\ge(2^{k-1}/24)^4.
\]

These supports are disjoint. Their scaled indicators, together with \(\lambda_1\) at the first label, sum pointwise to at most \(f_\lambda\). Formula (U3) has nonnegative coefficients for nonnegative inputs, so it is monotone and superadditive on such a sum. Consequently

\[
H_G(f_\lambda)\ge\lambda_1^8+
\sum_{k=1}^K\lambda_{2^k}^8(2^{k-1}/24)^4
\ge\frac{Q_d(\lambda)}{48^4}.
\tag{U21}
\]

The singleton also handles the first nontrivial block, whose length is one; no small-rank shell is omitted.

### 5.2 Upper bound

The upper-bound proof of the cyclic theorem uses only (U11), the row-rank list after (U11), monotonicity for positive matrices, and a dyadic eigenvalue majorant. None depends on the additive structure of the label group. For completeness, its decisive steps are as follows.

For ordered real row weights \(a_{(1)}\le\cdots\le a_{(8)}\), the greedy minimum basis formula and the rank list give

\[
\min_{B_0}\sum_{e\in B_0}a_e-\tfrac12\sum_ea_e
\le-\sum_{j=1}^7c_j(a_{(j+1)}-a_{(j)}),
\quad(c_1,\ldots,c_7)=(\tfrac12,1,\tfrac32,1,\tfrac32,1,\tfrac12).
\tag{U22}
\]

Take ranks \(r_k=2^k\) for \(0\le k\le K\), \(r_{K+1}=d\), and coefficients \(a_0=\lambda_1\), \(a_k=\lambda_{2^{k-1}}\) for \(1\le k\le K+1\). The actual spectral projections give \(N\preceq\sum_k a_kR_{r_k}\). Tensor positivity and (U9) imply monotonicity of \(G_G\). In its expansion use (U11), with the upper rank estimates \(r_k\le2^k\), and put \(b_k=2^{k/2}a_k\). Then

\[
\sum_k b_k^8=\lambda_1^8+16Q_d(\lambda)\le17Q_d(\lambda).
\]

For any eight indices, (U22) bounds their term by
\(\prod_i b_{k_i}\) times \(2^{-\sum_jc_j(k_{(j+1)}-k_{(j)})}\). Order the indices, allowing a factor \(8!\). At fixed nonnegative gaps, Hölder bounds the sum over the smallest index by \(\sum_k b_k^8\). The seven gap sums are geometric, with product \(\prod_j(1-2^{-c_j})^{-1}\). This proves exactly \(\mathcal P_G\le C_*Q_d\), and completes (U7).

## 6. Uniform consequences and their limitations

All logarithms below are natural. Put \(p_i=\lambda_i^2\), \(w_k=2^kp_{2^k}\), and \(S(p)=-\sum_i p_i\log p_i\). These are properties of the spectrum alone.

**Corollary U4 (same-dimension group comparison).** If \(G\) and \(G'\) are any two finite odd abelian groups of the same order and the same Schmidt spectrum is used in their respective Weyl models, then

\[
|\mathcal M_G(\lambda)-\mathcal M_{G'}(\lambda)|
\le\log(C_*48^4).
\tag{U23}
\]

This follows by taking ratios in (U7). It is an absolute additive comparison, not an identification of the models or equality of their exact optimized moments.

**Corollary U5 (maximum resource and entropy law).** Uniformly over all finite odd abelian groups of order \(d\),

\[
\sup_\lambda\mathcal M_G(\lambda)=3\log\log d+O(1),
\tag{U24}
\]

with a constant independent of the number or sizes of the cyclic factors. Also,

\[
\mathcal M_G(\lambda)\le
3\log\left(5+\frac{4S(p)}{\log2}\right)+\log84934656,
\qquad84934656=16\cdot48^4.
\tag{U25}
\]

The coefficient 3 in front of \(\log S\) cannot be decreased if the additive constant must be independent of the group and spectrum.

**Proof.** The dyadic block estimates for a decreasing probability vector give
\(1\le\sum_k w_k\le2\). For the upper inequality, expand the decreasing vector as a nonnegative combination of initial-interval indicators and use \(\sum_{2^k\le r}2^k\le2r\). Thus Hölder gives \(Q_d\ge(K+1)^{-3}\), and (U7) yields
\(\mathcal M_G\le3\log(K+1)+\log48^4\).

For the harmonic probabilities \(p_i=(i A_d)^{-1}\), \(A_d=\sum_{i=1}^d1/i\), every \(w_k=A_d^{-1}\), so \(Q_d=(K+1)/A_d^4\). Since \(A_d=\log d+O(1)\), both sides of (U7) give \(\mathcal M_G=3\log\log d+O(1)\), uniformly in \(G\). This proves (U24).

For (U25), decreasing probabilities satisfy \(p_i\le1/i\). For \(k\ge1\),
\(w_k\le2\sum_{i=2^{k-1}}^{2^k-1}p_i\), and on that block \(k\le1+\log_2i\). Therefore \(\sum_k k w_k\le2+2S(p)/\log2=:B\). With \(R=\lfloor2B\rfloor\), the mass at \(k\ge R+1\) is less than \(1/2\). At least half the mass remains among at most \(2B+1\) indices, so

\[
Q_d\ge\frac1{16(2B+1)^3}
=\frac1{16(5+4S(p)/\log2)^3}.
\]

Combine with (U7). For harmonic probabilities, summing \((\log i)/i\) by integral comparison gives \(S(p)=\tfrac12\log d+\log\log d+O(1)\). Together with (U24) this proves sharpness of the coefficient. ∎

**Corollary U6 (concentration criterion).** For any sequence of finite odd abelian groups and normalized spectra, with no restriction on the group structures,

\[
\mathcal M_G\longrightarrow\infty
\quad\Longleftrightarrow\quad Q_d\longrightarrow0
\quad\Longleftrightarrow\quad\max_{1\le r\le d}r p_r\longrightarrow0.
\tag{U26}
\]

Indeed if \(a=\max_kw_k\) and \(m=\max_r r p_r\), dyadic containment gives \(a\le m\le2a\), while \(a^4\le Q_d\le2a^3\). The two-sided bound (U7) proves (U26).

The exact subgroup-staircase theorem remains in its separate module and has a stronger equality conclusion on its stated family. The current result controls every spectrum but does not replace inequalities by equality. Even-order Weyl groups are outside this proof because division by two and the parity basis inverses fail. No operational protocol or many-body dynamical claim is inferred solely from these moment inequalities.

## 7. Exact finite verification

`global_theory/verify_odd_abelian_universality.py` accompanies this proof. It checks the interval construction on every consecutive position interval in several cyclic and noncyclic product groups, including reversed factor orders and carry boundaries. It also checks the exact cube geometry, basis-exchange conditions, constructed prefix witnesses, and selected direct group-cube counts using integer and rational arithmetic. The output `global_theory/odd_abelian_universality_checks.json` records the finite scopes explicitly. These checks supplement Sections 3--5; they are not used to extrapolate an infinite statement from small examples.

The sources for the inherited analytic input are Part I, the complex Gram reduction in Supplement D, and the closest qubit source, Piotr Sierant, *Spectral geometry of nonlocal stabilizer entropy*, arXiv:2609.13106v2, Sections IV and Appendix A. The new arithmetic contribution here is the prefix construction and the rank-interval box lemma for arbitrary products of odd cyclic factors, with constants independent of their number.

---

# Part VI. Operational consequences and measure separation

## 1. Operational definitions and attributed inputs

For an ordered probability spectrum p_1 >= ... >= p_d >= 0, let |psi_p> have Schmidt amplitudes sqrt(p_i). Let G be any finite odd abelian group of order d and let M_G(p)=-log P_G(p) be the full local-unitary optimized stabilizer Renyi-2 entropy in its Weyl model. No change of phase-space group or zero padding is part of this definition.

For a fixed target maximally entangled qubit pair Phi_2, define the physical conversion error

\[
E(p)=\inf_{\Lambda\in\mathrm{LOCC}}
\tfrac12\|\Lambda(\psi_p)-\psi_p\otimes\Phi_2\|_1.
\tag{E1}
\]

Local ancillas and classical communication are allowed in this operational task. A sequence is universally embezzling under LOCC if the analogous error tends to zero for every fixed finite-dimensional bipartite target. This is an LOCC statement, not a claim that local unitaries alone suffice.

We use the following established conversion results of Zanoni, Theurer and Gour, *Complete Characterization of Entanglement Embezzlement*, Quantum 8, 1368 (2024), DOI [10.22331/q-2024-06-13-1368](https://doi.org/10.22331/q-2024-06-13-1368), [arXiv:2303.17749v3](https://arxiv.org/html/2303.17749v3), Lemma 3, Theorem 4 and Theorem 6. They concern sorted Schmidt **probabilities**. If R is the positive Schmidt rank, then

\[
\Delta(p)=\max_{1\le k\le R}
\left[\sum_{i=1}^k p_i-\sum_{i=1}^{\lfloor k/2\rfloor}p_i
-\frac{k-2\lfloor k/2\rfloor}{2}p_{\lfloor k/2\rfloor+1}\right]
\tag{E2}
\]

obeys

\[
\tfrac12\Delta(p)^2\le E(p)\le\sqrt{2\Delta(p)}.
\tag{E3}
\]

Their universal-embezzlement criterion is the vanishing of

\[
\eta(p)=\max_{1\le l\le\lceil R/2\rceil}\sum_{i=l}^{2l-1}p_i,
\tag{E4}
\]

with zero padding beyond R. Equations (E2)--(E4) are credited inputs, not new conversion theorems.

Sierant, *Exact quantification of nonlocal magic*, [arXiv:2608.28563v2](https://arxiv.org/html/2608.28563v2), already proves an operational equivalence for qubit stabilizer fidelity and nonlocal SRE, including finite-error bounds. Its supplementary Section S7 gives the fixed-prime stabilizer-fidelity formula. The new scope below is uniform over all odd abelian Weyl models, including sequences of growing prime onsite dimensions; it must not be advertised as the first relation between magic and embezzlement.

## 2. A model-independent spectral window and finite error bounds

Put

\[
m(p)=\max_{1\le r\le d}rp_r,
\quad w_k=2^kp_{2^k},\quad a=\max_k w_k,
\quad Q=\sum_{k=0}^{\lfloor\log_2d\rfloor}w_k^4.
\]

The following elementary comparisons hold:

\[
\eta\le m\le2\eta,\qquad a\le m\le2a,
\qquad a^4\le Q\le2a^3.
\tag{E5}
\]

For the first upper bound, every window in (E4) has l entries each at most p_l, so its sum is at most l p_l. Conversely, if r=2l is even, the window l,...,2l-1 contains l entries at least p_r; if r=2l-1 is odd, the window l,...,2l-1 contains l entries at least p_r. These choices are within the permitted range, and yield eta >= r p_r/2. The second comparison is dyadic containment. The last uses 1 <= sum_k w_k <= 2, proved by the layer-cake argument in the uniform spectral theorem.

For odd k=2l-1, the bracket in (E2) is the l-th window minus p_l/2 and thus lies between half that window and the whole window. For even k=2l it is sum_(i=l+1)^(2l) p_i, no larger than the l-th window by monotonicity. All relevant l are allowed in (E4). Therefore

\[
\eta/2\le\Delta\le\eta,
\qquad \eta^2/8\le E(p)\le\min\{1,\sqrt{2\eta}\}.
\tag{E6}
\]

Combining (E5) gives

\[
\eta^4/16\le Q\le16\eta^3.
\tag{E7}
\]

Let C_L=48^4=5308416 and let C_U=C_*<153000000 be the constants in the all-odd-abelian theorem. Its conclusion is Q/C_L <= P_G <= C_U Q. Hence

\[
\frac{\eta^4}{16C_L}\le e^{-M_G}\le16C_U\eta^3.
\tag{E8}
\]

**Theorem E (uniform operational comparison).** For every finite odd abelian G and every normalized spectrum,

\[
\frac18\left(\frac{e^{-M_G}}{16C_U}\right)^{2/3}
\le E(p)\le
\min\left\{1,\sqrt2\,(16C_L e^{-M_G})^{1/8}\right\}.
\tag{E9}
\]

In particular, for arbitrary sequences of odd groups G_n and pure states,

\[
M_{G_n}(p^{(n)})\longrightarrow\infty
\quad\Longleftrightarrow\quad
\{\psi_{p^{(n)}}\}\text{ universally embezzles under LOCC}.
\tag{E10}
\]

**Proof.** Solve (E8) for eta and insert the lower and upper results in (E6). All constants are independent of the group order, decomposition, and number of factors. The qualitative statement follows either from (E8) and the cited criterion (E4), or from (E9) and the cited equivalence between one-pair error and universal embezzlement. ∎

The constants are deliberately conservative. This theorem does not give an optimal conversion protocol, an exact error formula in terms of M_G, or monotonicity of M_G under arbitrary LOCC. Its contribution is a uniform operational meaning for the specified odd-Weyl optimized SRE across models.

## 3. Exact interval moments

Let d be odd and let 1 <= r <= d satisfy d > 2(r-1). Put I={0,1,...,r-1} in Z_d and f=r^(-1/2) 1_I. Then

\[
\boxed{\quad H_d(f)=\frac{r^2+2}{3r^2}.\quad}
\tag{E11}
\]

**Proof.** Whenever x,x+u,x+v lie in I, the relevant displacement representatives u,v lie in [-(r-1),r-1]. Their integer parallelogram fourth vertex is (x+u)+(x+v)-x, in [-(r-1),2(r-1)]. The assumption on d excludes a different modular lift of that vertex back into I. Thus the number of starting x for a fixed pair (u,v) is

\[
(r-|u|-|v|)_+.
\]

There is one pair with |u|+|v|=0 and 4s pairs with |u|+|v|=s for each positive s. Consequently

\[
H_d(1_I)=r^2+4\sum_{s=1}^{r-1}s(r-s)^2
=\frac{r^2(r^2+2)}3.
\]

The sum identity follows by expanding s(r-s)^2 and applying the elementary sums of s, s^2 and s^3. Homogeneity divides this count by r^4, proving (E11). ∎

## 4. A separation when the prime onsite dimension grows

For two prime-p qudits define the nonlocal stabilizer fidelity

\[
\mathfrak F_p(\lambda)=\max_{U,V}\max_{\phi\text{ a two-qudit stabilizer}}
|\langle\phi|(U\otimes V)|\psi_\lambda\rangle|^2,
\qquad D_p(\lambda)=-\log\mathfrak F_p(\lambda).
\]

The specialization of Sierant's fixed-prime formula to one qudit per party is

\[
\mathfrak F_p(\lambda)=
\max\left\{\lambda_1^2,\frac1p\left(\sum_i\lambda_i\right)^2\right\}.
\tag{E12}
\]

For completeness, the stabilizer-specific fact behind (E12) is immediate here. A pure two-qudit stabilizer density matrix is the group average of its p^2-element stabilizer. Partial tracing one party retains only stabilizers supported on the other. That local commuting subgroup has order 1 or p, so the reduced density matrix is either I/p or a rank-one projector. Thus every stabilizer Schmidt spectrum has rank p or 1. Both ranks are realized by a generalized Bell pair and a computational product state. Maximizing overlap at each fixed spectrum by the singular-value trace inequality gives the two expressions in (E12). This formula is an attributed known input, not part of the claimed new mathematics.

**Theorem F (no uniform equivalence with growing-prime stabilizer fidelity).** Along odd primes p, put r=floor(sqrt(p)) and take r equal nonzero Schmidt probabilities 1/r, followed by zeros. Then

\[
D_p=\log r=\tfrac12\log p+o(1),
\tag{E13}
\]

whereas

\[
0\le M_{\mathbb Z_p}\le
\log\frac{3r^2}{r^2+2}<\log3.
\tag{E14}
\]

This sequence is not universally embezzling under LOCC; its one-Bell-pair conversion error is bounded below by 1/8.

**Proof.** For the flat rank-r spectrum, (E12) gives max(1/r,r/p). Since r^2 <= p, this equals 1/r, proving (E13). The condition p>2(r-1) holds. The interval placement in (E11) is an admissible point of the full local-unitary orbit, so P >= (r^2+2)/(3r^2), proving the upper bound (E14). Nonnegativity follows from the standard fourth-moment normalization: each Weyl expectation has magnitude at most one, and their squared moduli sum to the total Hilbert dimension, so normalized purity cannot exceed one.

For conversion, p has rank r and p tensor (1/2,1/2) is flat of rank 2r. On the prescribed range 1 <= k <= R=r in (E2), the cumulative difference equals k/(2r) and is largest at k=r, so Delta=1/2 exactly. Equation (E3) yields E>=1/8. ∎

Thus there are no constants A,B, independent of the prime onsite dimension, such that D_p <= A M_(Z_p)+B for all spectra. Divergence of the native prime-p stabilizer-fidelity entropy also fails to characterize universal LOCC embezzlement when p grows. The odd-Weyl SRE criterion (E10) remains valid in that regime. These conclusions do not contradict fixed-qubit theorems or formulas whose constants may depend on a fixed prime. Zero padding these states into qubit registers changes the stabilizer reference set and is a different resource model.

## 5. Novelty boundary

Both ingredients behind (E10) have predecessors: the embezzlement window criterion is due to Zanoni--Theurer--Gour, and the connection between nonlocal magic and embezzlement is already established in the qubit setting by Sierant. Our extension uses the new group-uniform odd-Weyl theorem. Likewise (E12) is already known. The additional exact interval calculation and growing-prime family exhibit a limit of any group- and onsite-dimension-uniform identification of the two resource measures. They are concrete mathematical consequences, not a claim to introduce embezzlement, stabilizer fidelity or a new quantum protocol.

The seven-dimensional exact-attainment conjecture is neither proved nor refuted by this module. Its dimensional asymptotic sequence changes the onsite prime and cannot be substituted for a statement about a single fixed seven-dimensional orbit.

---

# Supplement A. Global one-smaller-outlier attainment

## 1. Exact scope

Use the cyclic Weyl fourth moment and normalization of the introduction and Supplement D. Let `d` be odd, `d >= 5`.
For every `0 <= a <= b`, `b > 0`, the complete two-sided local-unitary orbit of
the normalized Schmidt amplitudes

\[
 (a,b,\ldots,b)/\sqrt{a^2+(d-1)b^2}
\]

attains its fourth-moment maximum at a computational Schmidt placement. This
includes the singular endpoint `a=0`, all finite contrasts, and odd composite
cyclic dimensions. Combined with the inherited theorem for `a >= b`, it resolves
the entire one-outlier family in every odd cyclic dimension at least five.
The argument for `d>=7` is uniform and purely analytic. The additional case
`d=5` uses a separately reproducible exact rational PSD certificate with
blocks of size at most six. No statement is made here about `d=3`.

The maximum is the inherited polynomial, now justified also for negative
`delta=a-b`:

\[
\frac{\delta^8+8b\delta^7+28b^2\delta^6+56b^3\delta^5
 +(58+12d)b^4\delta^4+56db^5\delta^3+28d^2b^6\delta^2
 +8d^3b^7\delta+d^4b^8}{(a^2+(d-1)b^2)^4}.
\tag{N1}
\]

For `a< b`, every maximizer of the positive-matrix *reduced* problem has its
exceptional eigenvector a pure Weyl stabilizer. This does not classify every
pair attaining equality in the preceding two-sided Gram--Cauchy reduction.

## 2. Gram reduction and coefficient identities

The inherited positive-kernel reduction proves

\[
\max_{U,V}F(UDV^\dagger)=\max_U G(UDU^\dagger),\qquad
G(N)=d^{-2}\sum_{x,y}|\operatorname{Tr}(W_xNW_yN)|^4.
\tag{N2}
\]

It is enough to take `N=I-xR`, where `0< x<=1` and
`R=|u>< u|`, `||u||=1`. Write the symmetric Weyl convention as

\[
 W_gW_h=\omega^{[g,h]/2}W_{g+h},\qquad W_g^\dagger=W_{-g},
\quad \chi_g=\langle u,W_gu\rangle,
\quad r_g=|\chi_g|^2,
\quad S=\sum_g r_g^2,
\quad q=S/d.
\tag{N3}
\]

The reciprocal of two is in `Z_d`; it exists for every odd `d`. Throughout,
`cos(k[g,h]/2)` abbreviates `Re(omega^(k * 2^(-1) [g,h]))`; it never
means real-number division of an arbitrarily chosen residue by two.
Weyl orthogonality gives `sum r_g=d`, and `0<=r_g<=1`, so `0< q<=1`.
The exact expansion inherited from the positive-outlier proof is

\[
\begin{aligned}
G(I+tR)={}&d^4+8d^3t+28d^2t^2+56dt^3+(58+12S)t^4\\
 &+c_3t^5+c_2t^6+c_1t^7+q^2t^8 .
\end{aligned}
\tag{N4}
\]

At a stabilizer ray, `q=1`, `c_1=8`, `c_2=28`, `c_3=56`.
The inherited proof gives an upper bound on `c_2` which admits the following
stronger form. With
`z=g+h`, `A=chi_g chi_h`, `B=2 cos([g,h]/2) chi_z`, the sixth-degree
coefficient satisfies

\[
c_2\le {24\over d^2}\sum_{g,h}r_gr_hr_{g+h}
       +{4\over d}\sum_g r_g^3\le28q.
\tag{N5}
\]

The first inequality comes from
`2 Re((conj(A)B)^2)+4|A|^2|B|^2 <= 6|A|^2|B|^2`
and the `g+h=0` terms. For the second inequality, for each `g`,
Cauchy--Schwarz gives `sum_h r_h r_(g+h) <= sum_h r_h^2 = S`. Hence
`sum_(g,h) r_g r_h r_(g+h) <= d S`, while `sum_g r_g^3 <= S`
because `0<=r_g<=1`. Their contributions are at most `24S/d` and `4S/d`.
This strengthened even-coefficient estimate is essential below.

Only the odd coefficients obstruct substituting `t=-x` in the previous
coefficientwise positive-parameter argument. The new bounds below control
their *deficits* by `1-q`.

## 3. A quantum-channel identity for the seventh-degree coefficient

Define the density matrix

\[
 \sigma={1\over d}\sum_h r_hW_hRW_h^\dagger.
\tag{N6}
\]

The pure-state ambiguity function is self-dual under the symplectic Fourier
transform:

\[
 {1\over d}\sum_h r_h\omega^{[h,g]}=r_g.
\tag{N7}
\]

To verify (N7), expand `R` in the Weyl basis and compute
`Tr(R W_g R W_g^dagger)=r_g`; reversing the symplectic sign has no effect
because `r_-h=r_h`. Consequently

\[
 \operatorname{Tr}(\sigma W_g)=r_g\chi_g,
 \quad \sigma={1\over d}\sum_g r_g\chi_gW_{-g},
 \quad \langle u,\sigma u\rangle=q.
\tag{N8}
\]

The coefficient in (N4) is therefore exactly

\[
\begin{aligned}
c_1
 &= {8\over d^2}\sum_{g,h}r_gr_h\cos([g,h]/2)
       \operatorname{Re}(\chi_g\chi_h\overline{\chi_{g+h}})\\
 &=8\langle u,\sigma^2u\rangle
 \ge8q^2.
\end{aligned}
\tag{N9}
\]

For the equality in the second line, multiply the Weyl expansions in (N8)
and take the expectation in `u`. The sine part cancels under `g<->h`.
The last inequality is Cauchy--Schwarz applied to `sigma u` and `u`.
Thus

\[
 8-c_1\le8(1-q^2)\le16(1-q).
\tag{N10}
\]

## 4. The fifth-degree coefficient as a five-copy reflection correlation

Let

\[
 T=\sum_{g,h}\cos(3[g,h]/2)\,r_{g+h}
          \operatorname{Re}(\chi_g\chi_h\overline{\chi_{g+h}}).
\tag{N11}
\]

The exact identity is

\[
 c_3=48q+8T/d^2.
\tag{N12}
\]

Indeed the terms not containing the identity part of `Tr(W_g N W_h N)`
give
`32 d^(-2) sum cos^3([g,h]/2) r_(g+h) Re(chi_g chi_h conj(chi_(g+h)))`.
The remaining terms give `24S/d`. Use `cos^3 z=(3 cos z+cos 3z)/4` and
the projector identity

\[
 \sum_{g+h=z}\omega^{[g,h]/2}\chi_g\chi_h=d\chi_z
\tag{N13}
\]

from `R^2=R`. The `cos z` part contributes another `24S/d`, proving
(N12). These identities are valid also in odd composite cyclic dimensions.

On five copies define the real integer vectors

\[
 v=(1,0,1,-1,-1),\qquad w=(0,1,1,-1,-1)
\]

and the operators

\[
 Q_v={1\over d}\sum_{g\in\mathbb Z_d^2}\bigotimes_{i=1}^5W_{v_i g},
 \qquad Q_w={1\over d}\sum_g\bigotimes_iW_{w_i g}.
\tag{N14}
\]

Both are self-adjoint unitary involutions. In the computational basis indexed
by `z in Z_d^5`, summing over the phase coordinate of `g` shows exactly

\[
 Q_v|z\rangle
 =\left|z-2v\,{v\cdot z\over v\cdot v}\right\rangle,
 \qquad v\cdot v=w\cdot w=4.
\tag{N15}
\]

The denominator four is invertible for odd `d`. This directly proves the
involution and unitarity statements, without a prime-dimensional assumption.
Put `Psi=u^tensor5`. Then

\[
 \langle\Psi,Q_v\Psi\rangle=\langle\Psi,Q_w\Psi\rangle=q,
 \qquad \operatorname{Re}\langle\Psi,Q_vQ_w\Psi\rangle=T/d^2=:t_5.
\tag{N16}
\]

For the product, `v.dot(w)=3`; the five character factors are
`chi_g chi_h chi_(g+h) conj(chi_(g+h))^2`. Swapping `g,h` removes the
sine factor and simultaneous negation removes the imaginary remainder.
This yields precisely (N11).

For arbitrary unitary involutions with the same real expectation `q`, the
triangle inequality gives

\[
\begin{aligned}
 2(1-t_5)&=\|(Q_v-Q_w)\Psi\|^2\\
 &\le2\|(Q_v-I)\Psi\|^2+2\|(Q_w-I)\Psi\|^2
 =8(1-q).
\end{aligned}
\tag{N17}
\]

It follows in every odd dimension that

\[
 56-c_3\le80(1-q).
\tag{N18}
\]

## 5. Finite reflection inequalities

### 5.1 An independent sharp inequality in dimension seven

The main theorem below uses only the universal estimate (N17), together with
the strengthened even coefficient (N5). The following finite result is an
independent, strictly stronger reflection inequality; it is not needed to
cover dimension seven. On `Sym^5(C^7)`,

\[
 I-\frac{Q_vQ_w+Q_wQ_v}{2}
 \preceq {9\over4}(I-Q_v),
\tag{N19}
\]

where both sides are compressed to the symmetric subspace. Its interpretation
is an inequality of quadratic forms on symmetric vectors; `Q_v` itself need
not preserve that subspace. In particular `Psi=u^tensor5` is allowed, so
`1-t_5 <= (9/4)(1-q)` and

\[
 56-c_3\le66(1-q)\qquad(d=7).
\tag{N20}
\]

Here is a fully finite, exact certificate for (N19). Index the 462 symmetric
basis vectors by sorted five-tuples `alpha` over `Z_7`, and let `m_alpha` be
their orbit sizes under coordinate permutations. Let

\[
\begin{aligned}
 C_{\alpha\beta}&=\#\{z:\operatorname{sort}(z)=\alpha,
                 \operatorname{sort}(Q_vz)=\beta\},\\
 T_{\alpha\beta}&=\#\{z:\operatorname{sort}(z)=\alpha,
                 \operatorname{sort}(Q_vQ_wz)=\beta\}.
\end{aligned}
\tag{N21}
\]

The compressed matrices are `C_alpha,beta/sqrt(m_alpha m_beta)` and the
symmetric part of `T_alpha,beta/sqrt(m_alpha m_beta)`. Positive diagonal
congruence therefore converts four times (N19) into the integer PSD matrix

\[
 M=5\operatorname{diag}(m)-9C+2(T+T^{\mathsf T}).
\tag{N22}
\]

Both reflections preserve the coordinate sum and sum of squares modulo
seven. Thus `M` has 49 blocks, each of dimension 9 or 10. The verifier
`reproduction/verify_reflection_bound_exact.py` enumerates all `7^5=16807` strings, computes
the counts (N21), verifies all off-block entries vanish, computes rational
`L D L^T` factors of every block with all diagonal entries nonnegative, and
re-multiplies those factors to reproduce every integer entry exactly. The
result is `reproduction/reflection_bound_exact.json`: rank 357, nullity 105. This verifier
contains no floating-point operation. Its finite field, tensor order and
inequality are exactly the ones in (N19); it makes no extrapolation.

The constant `9/4` is sharp for this symmetric-subspace operator inequality
(not asserted sharp for product vectors `u^tensor5`). In the block with sum
and sum of squares both zero, use the sorted orbits

```
00000, 00124, 00356, 11255, 11336, 14466, 22334, 22566, 34455
```

and unnormalized orbit coefficients

```
0, 1, 3, 4, 0, 4, 4, 0, 0.
```

The quadratic form of `diag(m)-C` is 168, whereas that of
`diag(m)-(T+T^T)/2` is 378, giving their exact ratio `9/4`.

### 5.2 A certificate that extends attainment to dimension five

The same compressed inequality (N19), with the same valid coefficient
`9/4`, also holds on `Sym^5(C^5)`. The exact verifier
`reproduction/verify_reflection_bound_d5_exact.py` constructs the integer matrix (N22)
over all `5^5=3125` strings. It has dimension 126, and the sum/sum-of-squares
invariants split it into 25 blocks of sizes five or six. Exact rational
`L D L^T` reconstruction verifies every block is positive semidefinite, with
aggregate rank 96 and nullity 30. The complete factors and integer matrices
are in `reproduction/reflection_bound_d5_exact.json`. This finite proof gives

\[
 1-t_5\le {9\over4}(1-q),\qquad 56-c_3\le66(1-q)
 \quad(d=5).
\tag{N22a}
\]

Unlike the dimension-seven sharpening, (N22a) is needed for the additional
attainment result at dimension five. The coefficient `9/4` is only certified
as valid at dimension five; no sharpness is asserted there.

## 6. Global negative-outlier comparison and equality

For a stabilizer ray `s`, subtract (N4) at `u` from (N4) at `s` with `t=-x`:

\[
\begin{aligned}
 G(I-x|s\rangle\langle s|)-G(I-xR)
 =x^4\{&12d(1-q)-x(56-c_3)+x^2(28-c_2)\\
       &-x^3(8-c_1)+x^4(1-q^2)\}.
\end{aligned}
\tag{N23}
\]

Retaining the positive even-degree terms is decisive. The four coefficient
bounds have the directions required by their signs in (N23):

| Term | Bound used | Sign in the gap |
|---|---|---|
| `56-c_3` | `<=80(1-q)` by (N18) | multiplied by `-x` |
| `28-c_2` | `>=28(1-q)` by (N5) | multiplied by `+x^2` |
| `8-c_1` | `<=16(1-q)` by (N10) | multiplied by `-x^3` |
| `1-q^2` | `>=(1-q)` since `q>=0` | multiplied by `+x^4` |

Therefore, in every odd dimension,

\[
 G(I-x|s\rangle\langle s|)-G(I-xR)
 \ge x^4(1-q)\,[12d-80x+28x^2-16x^3+x^4].
\tag{N24}
\]

For `0<=x<=1`, the derivative of the bracket is
`-80+56x-48x^2+4x^3 <= -80+56+4 = -20`. Its minimum on that
interval is its endpoint value `12d-67`. Thus, for every odd `d>=7`,

\[
 G(I-x|s\rangle\langle s|)-G(I-xR)
 \ge(12d-67)x^4(1-q)\ge17x^4(1-q).
\tag{N25}
\]

This is a global bound over every complex ray `u`, including `x=1`; neither
compactness nor a perturbative radius nor a finite-dimensional PSD certificate
is used. Restoring `N=b(I-xR)` multiplies (N25) by `b^8`; normalizing the
Schmidt amplitudes subsequently divides it by
`[a^2+(d-1)b^2]^4`. Equivalently, the normalized gap is at least
`(12d-67)x^4(1-q)/[(1-x)^2+d-1]^4`. The Gram reduction (N2) then proves
the asserted complete-orbit maximum (N1).

For `d=5`, substitute (N22a) in the same four-line comparison. This gives

\[
\begin{aligned}
 G(I-x|s\rangle\langle s|)-G(I-xR)
 &\ge x^4(1-q)[60-66x+28x^2-16x^3+x^4]\\
 &\ge 7x^4(1-q).
\end{aligned}
\tag{N25a}
\]

Indeed the bracket has derivative at most `-66+56+4=-6` on `[0,1]` and
its endpoint value is seven. The same normalization and Gram reduction apply.

Finally `q=1` means each `r_g` is zero or one. The `d` labels with value one
share the eigenvector `u`, form an additive subgroup, and commute on that
eigenvector. They are an isotropic subgroup of order `d`; their joint
eigenspace has dimension one by the Weyl trace formula. Thus `u` is a pure
Weyl stabilizer. Conversely such a ray attains all coefficient bounds in
(N4). The positive gaps in (N25) and (N25a) prove the claimed reduced equality
classification whenever `a< b`. The case `a=b` is the maximally entangled
endpoint and is covered separately by the inherited normalization.

## 7. Exact resource profile on the smaller-outlier branch

Write `r=a/b` in `[0,1]`, and let `P_d(r)` denote the numerator of (N1)
with `b=1` and `delta=r-1`. The proved complete-orbit maximum is

\[
 F_{\max,d}(r)={P_d(r)\over(r^2+d-1)^4}.
\tag{N26}
\]

The minimum local-unitary-orbit stabilizer Renyi-2 entropy in the convention
used throughout this article is therefore `M_{2,nonlocal}(r)=-ln F_{max,d}(r)`.
Direct exact polynomial multiplication gives

\[
\begin{aligned}
 &(r^2+d-1)P_d^{\prime}(r)-8rP_d(r)\\
 &\quad=8(d-1)(r-1)((r-1)^2-d)\\
 &\qquad\quad\times[(d-3)^2+(5d-13)r+dr^2+3r^3+r^4].
\end{aligned}
\tag{N27}
\]

The denominator of `F_{max,d}^{prime}` is `(r^2+d-1)^5`. For `d>=5`
and `0<=r<1`, the two displayed factors `r-1` and `(r-1)^2-d` are
negative, and all terms of the final bracket are nonnegative with a positive
constant term. Thus the optimal fourth moment increases strictly with `r`,
and the nonlocal entropy decreases strictly. Its maximum over the entire
smaller-outlier branch occurs at the rank-deficient endpoint `a=0`:

\[
 \max_{0\le a\le b}M_{2,\mathrm{nonlocal}}
 =\ln{(d-1)^3\over d^3-7d^2+21d-23}.
\tag{N28}
\]

Here `P_d(0)=(d-1)(d^3-7d^2+21d-23)`; the optimal fourth moment is
`1/2` at `d=5` and `31/54` at `d=7`. In particular the seven-dimensional
maximum on this branch is exactly `ln(54/31)`. Expansion in `1/d` gives

\[
 \max_{0\le a\le b}M_{2,\mathrm{nonlocal}}
 ={4\over d}+{2\over d^2}-{32\over3d^3}+O(d^{-4}).
\tag{N29}
\]

This is a proved directional asymmetry within the one-outlier family:
the inherited larger-outlier branch has maximum nonlocal entropy tending to
`ln 8`, attained at `a/b=1+sqrt(d)`, whereas the smaller-outlier branch
maximum tends to zero. These are family-specific optima, not the maximum over
all Schmidt spectra. The identities (N27)--(N29) are checked independently
by `reproduction/verify_resource_identities.py`; the exact derivative identity, together
with its factor signs, supplies the monotonicity proof.

## 8. Consequences and boundaries

The new statements are a finite-contrast, all-parameter resolution of the
previously excluded *negative* one-outlier family, together with a quantitative
global gap and an exact sharp five-copy reflection-energy inequality in
dimension seven. The uniform analytic argument covers every odd cyclic
dimension at least seven; a 25-block exact certificate adds dimension five.
The seven-dimensional certificate is an independent sharpening of the
reflection-energy inequality, not an exception needed for the attainment
theorem. The exact entropy profile and endpoint optimizer are additional
consequences of the now globally justified polynomial.

The method does not compare arbitrary multi-outlier spectra. It does not
resolve Hypothesis 1 for every seven-dimensional Schmidt spectrum. The existing positive-outlier theorem,
Gram reduction and Weyl coefficient expansion retain their prior attribution.

`reproduction/check_coefficient_bridges.py` separately cross-checks the identities for 40
complex rays and 240 negative-parameter gaps using the original full Weyl
objective. This numerical diagnostic is not used in place of the algebraic
proof or the rational PSD certificate.

---

# Supplement B. Open spectral neighborhoods of exact attainment

## 1. Result in dimension seven

Let v=(2,1,1,1,1,1,1). For every nonnegative real vector lambda with

\[
\boxed{\|\lambda-v\|_2\le 2^{-42},}
\tag{1}
\]

the original cyclic-Weyl objective satisfies

\[
\boxed{
\max_{U,V\in U(7)}
 F_7\!\left(U\frac{\operatorname{diag}\lambda}{\|\lambda\|_2}V^\dagger\right)
 =\frac{\max_{\pi\in S_7}H_7(\lambda_\pi)}{\|\lambda\|_2^8}.
}
\tag{2}
\]

All seven amplitudes may vary independently, and they may be pairwise distinct. Thus (1), after normalization, contains a relatively open neighborhood in the full six-dimensional Schmidt simplex, centered at v/sqrt(10). For example it contains every normalized vector obtained from v+epsilon with ||epsilon||2<2^-42. The extremely conservative explicit radius is a sufficient rigorous bound, not an asserted optimal transition.

The positive Hermitian reduced maximizers are exactly Clifford conjugates of computational diagonal matrices whose placement maximizes H7. This classification is for the reduced Gram problem; no additional equality classification of arbitrary two-sided factor pairs is asserted.

## 2. The norm, derivative, and off-diagonal estimates

For an arbitrary complex matrix A define its physical homogeneous eighth-degree fourth-Weyl-moment functional Phi(A). For Hermitian A this agrees with G(A) in the inherited Gram reduction. Character orthogonality gives the cube expression

\[
\Phi(A)=\sum_{x,h_1,h_2,h_3\in\mathbb Z_7^2}
 \prod_{\epsilon\in\{0,1\}^3}
 \mathcal C^{|\epsilon|}A_{x+\epsilon_1h_1+
   \epsilon_2h_2+\epsilon_3h_3}.
\tag{3}
\]

Its one-coordinate diagonal restriction is H7. The mixed Gowers--Cauchy--Schwarz inequality and the elementary pure-state bound give

\[
\Phi(A)^{1/8}\le\|A\|_F,\qquad H_7(x)^{1/8}\le\|x\|_2,
\]

and the absolute value of a mixed cube form with eight arguments is bounded by the product of their Frobenius (or Euclidean) norms. H7 is globally convex on the real vector space, because it is the eighth power of a norm. These are inherited/standard facts, not newly claimed general inequalities.

Differentiating the eight factors gives, on a Euclidean ball of radius R,

\[
\|D H_7\|\le8R^7,\qquad
\|D^2 H_7\|\le56R^6,\qquad
\|D^3 H_7\|\le336R^5.
\tag{4}
\]

The same first-derivative bound holds for Phi, and therefore

\[
|\Phi(A)-\Phi(B)|\le8R^7\|A-B\|_F
\tag{5}
\]

when both matrices lie in the Frobenius ball of radius R; integrate along their segment. The coefficient factors in (4) are the numbers of ordered choices of differentiated slots. The mixed Gowers bound applies to each term, including complex directions when Phi is differentiated as a real function.

Write N=D+E, with D=diag(diag N) and E having zero diagonal. In the expansion of (3), a term with fewer than four E factors vanishes unless it has no E factors. To see this, the difference of the two coordinates of a cube vertex is an affine function of its three Boolean bits. If a direction coefficient is nonzero, the four opposite pairs in that direction each contain at most one zero. Consequently at least five vertices on the diagonal subgroup force all eight vertices to be diagonal. An E entry at a diagonal vertex is zero. This is valid with vertex multiplicities and in any cyclic dimension.

If ||D||F<=R and r=||E||F<=R, the mixed Gowers bound now proves

\[
\begin{split}
|G(N)-H_7(\operatorname{diag}N)|
&\le\sum_{k=4}^8\binom8k R^{8-k}r^k\\
&\le163R^4r^4.
\end{split}
\tag{6}
\]

This bound is independent of the number of cube monomials. It is much sharper than bounding all monomials separately and is uniform in the diagonal entries.

## 3. Exact strong convexity certificate at v

Direct differentiation of the 7^4=2401 scalar cube monomials gives H7(v)=7144,

\[
\nabla H_7(v)=(7744,6944,6944,6944,6944,6944,6944),
\tag{7}
\]

and Hessian

\[
J=\begin{pmatrix}
9152&5984&5984&5984&5984&5984&5984\\
5984&6992&5816&5800&5816&5800&6416\\
5984&5816&6992&5800&5816&6416&5800\\
5984&5800&5800&6992&6416&5816&5816\\
5984&5816&5816&6416&6992&5800&5800\\
5984&5800&6416&5816&5800&6992&5816\\
5984&6416&5800&5816&5800&5816&6992
\end{pmatrix}.
\tag{8}
\]

The leading principal minors of J-512I are, in order,

\[
8640,\ 20178944,\ 22988296192,\ 22242430877696,
\]
\[
2707108373987328,\ 315771836757442560,\
35259028928357990400.
\tag{9}
\]

All are strictly positive. Sylvester's criterion proves J>512I. This is an exact finite integer certificate, not a floating eigenvalue assertion. The companion verifier regenerates (7)--(9) from the cube definition rather than assuming the matrix. For a further independent check, its characteristic polynomial is

\[
(z-1792)^2(z-608)(z-560)^2
 (z^2-45792z+120479744).
\]

In particular the exact least eigenvalue is 560; only the weaker 512 certificate is needed below.

## 4. A uniform Bregman bound for every spectral permutation

Put rho=2^-12. Let x be within rho of v, and let y be within rho of any permutation of v. Then

\[
\boxed{
H_7(y)-H_7(x)-\nabla H_7(x)\cdot(y-x)
 \ge128\|y-x\|_2^2.}
\tag{10}
\]

All vectors along the paths used below have norm less than four. If y is within rho of v itself, its entire segment with x remains in that ball around v. By (4),

\[
D^2H_7\ge(512-336\cdot4^5\rho)I=428I
\]

on that ball. The integral Taylor remainder is at least 214||y-x||2^2, which proves (10).

Otherwise let w be the permutation of v with its exceptional coefficient in a different position. At (y,x)=(w,v), the Bregman difference is 800 by (7) and H7(w)=H7(v). Move x and y linearly from v,w to their final values. Along these paths ||y-x||2<2. The derivatives of the Bregman difference with respect to x and y are respectively

\[
-D^2H_7(x)(y-x),\qquad \nabla H_7(y)-\nabla H_7(x).
\]

Their norms are bounded by 112*4^6=458752 and 16*4^7=262144. Each argument moves by at most rho. The total change is at most

\[
(458752+262144)\rho=176.
\]

The final Bregman difference is consequently at least 624. Since ||y-x||2<2, it is at least 156||y-x||2^2, and hence satisfies (10). This argument treats all permutations, including the many permutations that coincide at the repeated base spectrum; no arbitrary ordering of the split background coefficients is imposed.

## 5. From Schur--Horn to an actual local spectral comparison

Suppose N is Hermitian, its eigenvalues lambda satisfy ||lambda-v||2<=rho, and ||N-diag(v)||F<=rho. Put x=diag N and E=N-diag x. Diagonalization expresses x as a doubly stochastic average of lambda. By the Birkhoff theorem there are permutations y_i=lambda_{pi_i} and nonnegative weights theta_i summing to one with x=sum theta_i y_i.

Apply (10) to each y_i and average. Linear terms cancel, and each H7(y_i) is bounded by max_pi H7(lambda_pi). The variance identity gives

\[
\max_\pi H_7(\lambda_\pi)-H_7(x)
 \ge128\left(\|\lambda\|_2^2-\|x\|_2^2\right)
 =128\|E\|_F^2.
\tag{11}
\]

Use (6), R=4, and ||E||F<=rho. Since 163*4^4*rho^2<1,

\[
\boxed{
\max_\pi H_7(\lambda_\pi)-G(N)
 \ge127\|E\|_F^2.}
\tag{12}
\]

Therefore every reduced maximizer in this matrix neighborhood is exactly diagonal, with an H-maximizing placement. Small off-diagonal changes cannot exploit the splitting of the formerly repeated background spectrum: the true spectral cost is quadratic while their direct cube contribution begins at degree four.

## 6. Global localization with an explicit radius

The inherited global positive one-outlier theorem proves, for every rank-one projection R=|u>< u|,

\[
H_7(v)-G(I+R)\ge12(7-S(u)),\qquad
S(u)=\sum_g|\langle u,W_gu\rangle|^4.
\tag{13}
\]

This follows directly from the nonnegative coefficient deficits: the coefficient of b^4 delta^4 alone is 12(7-S), with b=delta=1. The inherited single-column stabilizer estimate gives

\[
7-S(u)\ge3\gamma_7
 \operatorname{dist}_F(R,\mathcal S)^2,
\qquad \gamma_7=1-\cos(2\pi/7),
\tag{14}
\]

where S is the finite set of single-qudit stabilizer rank-one projectors. One may also rederive (14): among nonidentity Weyl labels some squared expectation is at least 1-(7-S)/6; a Weyl eigenbasis then has one outcome probability at least 1-(7-S)/(6 gamma7). Squared projector distance is twice one minus that probability.

Concavity of sin on [0,pi/2] gives gamma7=2 sin^2(pi/7)>=8/49. Combining (13)--(14),

\[
H_7(v)-G(I+R)\ge5\operatorname{dist}_F(R,\mathcal S)^2.
\tag{15}
\]

Now let ||lambda-v||2<=epsilon=2^-42 and let N=U diag(lambda) U^* be any global reduced maximizer. Define N0=U diag(v)U^*=I+R. Then ||N-N0||F<=epsilon. Both these matrices and the diagonal trials have norm less than four. Put L=8*4^7=2^17. Since G(N)>=H7(lambda), (5) gives

\[
H_7(v)-G(N_0)\le2L\epsilon.
\]

By (15), some stabilizer projector S has

\[
\|R-S\|_F\le\sqrt{2L\epsilon/5}=\rho/\sqrt5.
\]

A Clifford C sends S to |0><0|. Weyl invariance and the triangle inequality imply

\[
\|C^*NC-\operatorname{diag}v\|_F
 \le\epsilon+\rho/\sqrt5<\rho.
\tag{16}
\]

The local theorem (12) therefore applies to every global maximizer, after this exact Clifford conjugation. It must be diagonal in that Clifford basis and attain the largest computational placement value. Conversely every best computational placement is a permitted orbit point. This proves the reduced maximum and classification. The inherited Gram-kernel reduction gives the complete two-sided maximum (2). SU(7) instead of U(7) gives the same objective after harmless scalar phase corrections. ∎

## 7. General robust pinching principle

The proof is not specific to the integer point v. The following quantitative form records its transferable part.

Let D_j=diag(lambda0_{pi_j}) be the relevant winning diagonal placements of a base real spectrum lambda0, and let C be a finite family of unitary conjugation symmetries of G (global phases are identified). Define the **complete finite maximum set**

\[
\mathcal M_0=\{C D_j C^*: C\in\mathcal C,\ j\text{ relevant}\}.
\]

In the application below these are the full Clifford conjugates, including the nondiagonal stabilizer maxima. Suppose the following properties hold:

1. The reduced global maximizers at the base spectrum are exactly mathcal M0. Each point C D_j C^* is mapped by conjugation with C^* into its corresponding diagonal chart D_j, and this conjugation preserves G.
2. Writing V0 for their common **value** G(D_j), the quantitative gap is
   V0-G(N0)>=c0 dist_F(N0,mathcal M0)^2 for every N0 in the base spectral orbit, with c0>0. The distance is to the complete finite symmetry orbit mathcal M0, **not** merely to the diagonal placements {D_j}.
3. H is globally convex and its Hessian at the real vector diagonal of every relevant chart base D_j is at least mI, with m>0.

Let R>=max(1,||lambda0||2+1), and choose

\[
r=\min\{1/2,\ m/(4096R^5)\},\qquad
\alpha=mr/(8R),
\]
\[
\epsilon\le\min\{r/2,\ c_0r^2/(64R^7),\ 1/2\}.
\tag{17}
\]

Then every nonnegative spectrum within epsilon of lambda0 has exact global computational Schmidt attainment. The theorem applies in a full-dimensional spectral ball; background multiplicities at the base do not limit the directions of the perturbation.

For completeness, the local argument need not separately enumerate distant permutations. If x lies within r of a base diagonal vector and y is any allowed spectral permutation with norm at most R, set tau=r/(2R). Along the initial tau portion of the segment from x to y, the distance from the base is at most 2r. Bound (4) gives Hessian at least m/2 there. On the rest of the segment the Hessian remains nonnegative by global convexity. Thus the integral Taylor formula yields

\[
H(y)-H(x)-\nabla H(x)\cdot(y-x)
 \ge\frac m2(\tau-\tau^2/2)\|y-x\|_2^2
 \ge\alpha\|y-x\|_2^2.
\]

Birkhoff averaging again gives alpha||offdiag N||F^2. The quartic error is at most 163R^4 r^2||offdiag N||F^2, which is less than alpha/2 times that squared norm under the choice of r. The localization argument uses 2L epsilon with L=8R^7 and the second condition in (17) to put N0 within r/2 of some point C D_j C^* in the complete set mathcal M0. Conjugating by C^* then moves that point into the diagonal chart D_j without changing G or Frobenius distances. The perturbation from N0 to N contributes at most epsilon<=r/2. The preceding local comparison applies in this chart, proving the principle.

The general statement distinguishes the independent mathematical inputs: positive Hessian of the scalar restriction and a base spectral-orbit gap. It does not assume that ordinary local maximality at a fixed spectrum persists through repeated-eigenvalue splitting. That unjustified inference is replaced by the variance identity (11).

## 8. Uniform Hessian bounds along every nonflat one-outlier center

The quantitative principle applies along the whole one-outlier curve with positive background, not only at v. Write

\[
\lambda_0=(a,b,b,b,b,b,b),\quad b>0,\quad a\ge0,\quad
\delta=a-b\ne0.
\]

Then the following exact bounds hold:

\[
D^2H_7(\lambda_0)\succeq
\begin{cases}
 (336b^4\delta^2+48b^2\delta^4)I,&\delta>0,\\
 160b^4\delta^2 I,&-b\le\delta<0.
\end{cases}
\tag{18}
\]

A paper-level verification follows. The independent exact symbolic reconstruction is in [`reproduction/verify_hessian_bounds.py`](reproduction/verify_hessian_bounds.py), with its actually generated matrices, rational pivots and Bernstein coefficients in [`reproduction/hessian_bounds_exact.json`](reproduction/hessian_bounds_exact.json). These finite checks support the displayed identities; the parameter-uniform inference is explained here.

### 8.1 Exact reduction to five scalar modes and a two-dimensional block

Let t=delta/b. By homogeneity, D^2H7(lambda0)=b^6 J(t), where J(t)=D^2H7(1+t,1,...,1). An entirely finite formula for its entries is

\[
J_{ij}(t)=\sum_{z,h_1,h_2,h_3\in\mathbb Z_7}
 n_i\bigl(n_j-1_{i=j}\bigr)
 (1+t)^{n_0-1_{i=0}-1_{j=0}},
\tag{19}
\]

where n_k is the number, with multiplicity, of the eight affine cube vertices equal to k; terms with zero coefficient are omitted. Their remaining exponents are nonnegative. Thus (19) is an explicit polynomial identity obtained by differentiation, including when vertices coincide.

Order the six nonzero coordinates by (1,3,2,6,4,5), the powers of the primitive residue 3 modulo seven. Multiplicative invariance makes the background block a symmetric circulant with first row (u0,u1,u2,u3,u2,u1). Evaluating (19) gives

\[
\begin{aligned}
u_0&=2744+2352t+1368t^2+432t^3+96t^4,\\
u_1&=2744+2352t+696t^2+8t^3,\\
u_2&=2744+2352t+696t^2+24t^3,\\
u_3&=2744+2352t+1032t^2+240t^3+48t^4.
\end{aligned}
\tag{20}
\]

The exceptional diagonal entry, its common coupling to each background coordinate, and the background row sum are

\[
\begin{aligned}
A(t)&=2744+2352t+1704t^2+1120t^3+840t^4+336t^5+56t^6,\\
B(t)&=2744+2352t+696t^2+192t^3,\\
E(t)&=16464+14112t+5184t^2+736t^3+144t^4.
\end{aligned}
\tag{21}
\]

The nonconstant Fourier modes of the circulant have eigenvalues

\[
\begin{array}{ll}
t^2(336+224t+48t^2),&\text{multiplicity one},\\
t^2(336+176t+48t^2),&\text{multiplicity two},\\
t^2(1008+640t+144t^2),&\text{multiplicity two}.
\end{array}
\tag{22}
\]

The remaining block, in the exceptional coordinate and the normalized constant background vector, is

\[
\begin{pmatrix} A(t)&\sqrt6 B(t)\\ \sqrt6 B(t)&E(t)\end{pmatrix}.
\tag{23}
\]

Equations (19)--(23), or just their characteristic-polynomial identity, are exactly verified by the cited program. This reduction specifies the exact matrix under review; it is not a numerical sampling of t.

### 8.2 The entire positive-outlier half-line

For t>0 put m_+(t)=336t^2+48t^4. Each scalar in (22) is at least m_+(t). The upper-left entry A(t)-m_+(t) of (23) after subtraction is

\[
2744+2352t+1368t^2+1120t^3+792t^4+336t^5+56t^6>0.
\]

Its determinant is exactly

\[
\begin{split}
&\bigl(A(t)-m_+(t)\bigr)\bigl(E(t)-m_+(t)\bigr)-6B(t)^2\\
&\quad=128t^2\bigl(100842+196882t+227703t^2+170058t^3
 +79982t^4\\
&\hspace{45mm}{}+24294t^5+4647t^6+574t^7+42t^8\bigr)>0.
\end{split}
\tag{24}
\]

The two-by-two Sylvester criterion proves this block exceeds m_+(t)I. Combining with (22) and multiplying by b^6 proves the first bound of (18). The exact matrix-coefficient PSD proof in the cited certificate is an alternative check of the same conclusion.

### 8.3 The entire negative-outlier segment, including rank six

Put t=-x, 0< x<=1. Subtract 160x^2 from (22). After division by x^2, the three residual quadratics have Bernstein coefficients on [0,1]

\[
(176,64,0),\quad (176,88,48),\quad (848,528,352),
\tag{25}
\]

respectively. Here a degree-n coefficient vector (c0,...,cn) means the exact polynomial sum_i c_i binomial(n,i) x^i(1-x)^(n-i). All numbers in (25) are nonnegative, so all five scalar eigenvalues are at least 160x^2.

For the remaining block, A(-x)-160x^2 has degree-six Bernstein coefficients

\[
(2744,2352,30944/15,9104/5,8128/5,4432/3,1376),
\tag{26}
\]

all strictly positive. Define the polynomial

\[
P(x)=\frac{(A(-x)-160x^2)(E(-x)-160x^2)-6B(-x)^2}{x^2}.
\]

The numerator is divisible by x^2. The degree-eight Bernstein coefficients of P are exactly

\[
\left(16288384,12776064,\frac{72644448}7,
 \frac{60794144}7,\frac{37208512}5,
 \frac{45411840}7,\frac{40046848}7,5078272,4517888\right).
\tag{27}
\]

They are all strictly positive. For 0< x<=1, (26)--(27) imply that (23) minus 160x^2I is positive definite, by the same two-by-two criterion. Together with the scalar modes this proves J(-x)>=160x^2I. Restoring b^6 gives the second bound of (18), including x=1, a=0. At the excluded flat point x=0 the Hessian is degenerate; no positive uniform lower bound there is asserted. ∎

## 9. Explicit full-dimensional neighborhoods along the nonflat one-outlier curve

**Corollary.** Fix b>0 and a>=0 with a!=b, let delta=a-b, and put lambda0=(a,b,b,b,b,b,b). Define

\[
m=\begin{cases}
336b^4\delta^2+48b^2\delta^4,&\delta>0,\\
160b^4\delta^2,&-b\le\delta<0,
\end{cases}
\qquad
c_0=\begin{cases}
5b^4\delta^2,&\delta>0,\\
b^4\delta^2/8,&-b\le\delta<0.
\end{cases}
\tag{28}
\]

Take

\[
R=1+\sqrt{a^2+6b^2},\qquad
r=\min\left\{\frac12,\frac{m}{4096R^5}\right\},
\]
\[
\boxed{\epsilon=
\min\left\{\frac r2,\frac{c_0r^2}{64R^7},\frac12,
                 \frac{\sqrt{a^2+6b^2}}2\right\}>0.}
\tag{29}
\]

For **every nonnegative** lambda with ||lambda-lambda0||2<=epsilon, including arbitrary background splittings and repeated or distinct coefficients,

\[
\max_{U,V\in U(7)}F_7\!
 \left(U\frac{\operatorname{diag}\lambda}{\|\lambda\|_2}V^\dagger\right)
 =\frac{\max_{\pi\in S_7}H_7(\lambda_\pi)}{\|\lambda\|_2^8}.
\tag{30}
\]

The epsilon term involving ||lambda0||2 ensures lambda is nonzero. All radii in (29) are explicit positive functions of a,b. They need not be uniform as delta tends to zero or b tends to zero. Near the flat spectrum the Hessian and global-gap constants necessarily vanish in this argument.

**Proof and exact inherited inputs.** Section 8 gives the Hessian lower bound m in (28). The inherited positive-outlier theorem and the new negative-outlier theorem in Supplement A give a complete global value and the reduced equality classification at lambda0. Their quantitative gaps are, respectively,

\[
\begin{split}
G(bI+\delta S)-G(bI+\delta Q)
 &\ge12b^4\delta^4(7-\mathcal S(u)),\qquad &&\delta>0,\\
G(bI+\delta S)-G(bI+\delta Q)
 &\ge\frac27b^4\delta^4(7-\mathcal S(u)),
 &&-b\le\delta<0,
\end{split}
\tag{31}
\]

where Q=|u>< u|, S is a stabilizer projector, and mathcal S(u)=sum_g|< u,W_g u>|^4. The negative estimate is a conservative consequence of the cited theorem: its final analytic bound in dimension seven has the stronger coefficient 17/7 in place of 2/7. Keeping 2/7 preserves the explicit constants below without relying on a finite-dimensional five-copy certificate.

Let S be a nearest stabilizer projector. By (14) and gamma7>=8/49,

\[
7-\mathcal S(u)\ge\frac{24}{49}\|Q-S\|_F^2,
\quad
\|(bI+\delta Q)-(bI+\delta S)\|_F^2
 =\delta^2\|Q-S\|_F^2.
\]

Consequently (31) implies matrix-distance global gap constants

\[
\frac{288}{49}b^4\delta^2>5b^4\delta^2,
\qquad
\frac{48}{343}b^4\delta^2>\frac18b^4\delta^2,
\]

which justify both values of c0 in (28). The exact Clifford stabilizer orbit is finite in dimension seven and supplies the finite set of diagonal charts required in Section 7. All assumptions of the quantitative principle are therefore met, with no missing condition about background multiplicities. Its explicit localization and local Birkhoff comparison prove (30), and the inherited Gram reduction supplies the original two-sided orbit. ∎

**Boundary and equality scope.** When a>0, intersecting (29) with the strictly positive cone gives a genuine full-dimensional open neighborhood of a full-rank center; one may replace epsilon by min(epsilon,a/2,b/2) to have every vector in the ball strictly positive. When a=0, (29)--(30) are instead a **relative neighborhood in the nonnegative spectral cone** at the rank-six center. This includes full-rank vectors with a newly positive small coefficient and arbitrary splittings of the other six coefficients, but does not authorize negative Schmidt coefficients. After normalization the corresponding statement holds relative to the probability/amplitude simplex. The pure-product endpoint b=0 is not included in this corollary: its displayed Hessian lower bound is zero and it requires a separate argument.

As before, positive reduced maximizers are Clifford conjugates of H-maximizing diagonal placements. Nothing here asserts that every nearby placement has the same H value or classifies all equality pairs in the earlier Gram--Cauchy step.

## 10. Scope

The original claim for every seven-dimensional spectrum remains unproved by this note. The result establishes a genuine open region of otherwise arbitrary, full-support Schmidt spectra and classifies the positive reduced maximizers there. It neither assumes nor proves a global monotonicity of H under majorization. Instead, convexity supplies a *local quantitative* comparison tied to the exact spectral variance, and the known base global theorem localizes the optimization.

The constant 2^-42 is deliberately conservative. Enlarging it, extending a uniform neighborhood to the flat spectrum where the Hessian degenerates, or proving the entire arbitrary-spectrum assertion requires additional work. The full two-sided equality set is also not classified here. Historical one-outlier, one-sided, and local results retain their original attribution and are not counted as new consequences.

---

# Supplement C. Quartic obstruction and finite lifting

## 1. Definitions and the exact target

Let d >= 3 be odd. Use symmetric cyclic Weyl operators W_g, g in Z_d^2, with W_g^*=W_{-g}, Tr(W_g)=d 1_{g=0}, and W_g W_h=omega^{[g,h]/2} W_{g+h}; division by two is in Z_d. For a Hermitian X with Tr X=0 put

\[
s=\operatorname{Tr}X^2=\|X\|_F^2,\qquad
x_g=\operatorname{Tr}(W_gX),\qquad
K(X)=\sum_g|x_g|^4.
\]

Let its real eigenvalues be mu=(mu_0,...,mu_{d-1}), including multiplicities, and define

\[
B(\mu)=\max_{\pi\in S_d}K(\operatorname{diag}\mu_\pi).
\]

The global Gram-kernel reduction in Supplement D identifies the maximum over both local unitary factors with the maximum of

\[
G(N)=\frac1{d^2}\sum_{g,h}|\operatorname{Tr}(W_gNW_hN)|^4
\]

over the positive Hermitian spectral orbit. The identities below concern this same G, without changing the orbit or the set of competing permutations. For positive I+tX the normalized physical amplitude matrix is

\[
A_t=\frac{I+tX}{\sqrt{d+t^2s}}.
\]

Its Schmidt amplitudes are (1+t mu_j)/sqrt(d+t^2s); the positive condition is explicitly checked below.

## 2. The complete degree-eight expansion

Set

\[
q_g=\operatorname{Tr}(W_gXW_{-g}X),\qquad
L_{g,h}=\operatorname{Tr}((W_gW_h+W_hW_g)X),\qquad
Q_{g,h}=\operatorname{Tr}(W_gXW_hX),\qquad
r_{g,h}=\operatorname{Re}(\overline{L_{g,h}}Q_{g,h}).
\]

Each q_g is real. A prime on a double sum means h != -g. The following is exact for every real t:

\[
\boxed{G(I+tX)=d^4+12 K(X)t^4+C_5(X)t^5+C_6(X)t^6+C_7(X)t^7+C_8(X)t^8,}
\tag{1}
\]

where

\[
C_5=\frac4{d^2}\sum'|L|^2r,
\tag{2}
\]
\[
C_6=\frac4d\sum_gq_g^3+
 \frac1{d^2}\sum'(2|L|^2|Q|^2+4r^2),
\tag{3}
\]
\[
C_7=\frac4{d^2}\sum'|Q|^2r,
\qquad C_8=\frac1{d^2}\sum_{g,h}|Q_{g,h}|^4=G(X).
\tag{4}
\]

**Proof.** The unnormalized amplitude in G is

\[
\operatorname{Tr}(W_g(I+tX)W_h(I+tX))
 =d\,1_{h=-g}+tL_{g,h}+t^2Q_{g,h}.
\]

On h=-g, L=2 Tr X=0 and Q=q_g. Thus the contribution is d^-2 sum_g(d+t^2q_g)^4. Weyl twirling and the traceless condition give sum_g q_g=d(Tr X)^2=0. The Weyl expansion of X gives, up to an immaterial sign of the symplectic form,

\[
q_g=\frac1d\sum_k|x_k|^2\omega^{[g,k]}.
\]

Consequently sum_g q_g^2=sum_k|x_k|^4=K(X), by finite character orthogonality. The t^4 coefficient from h=-g is therefore 6K(X).

For h != -g, write k=g+h !=0. Then L_{g,h}=2 Re(omega^{[g,h]/2}) x_k. The nontrivial characters g -> omega^{[g,k]} and g -> omega^{2[g,k]} both sum to zero since d is odd and k !=0. Expanding cos^4 proves

\[
\sum_{g:g+h=k}|L_{g,h}|^4=6d^2|x_k|^4.
\]

This contributes the other 6K(X). Finally expand

\[
|L+tQ|^4=|L|^4+4t|L|^2r+
 t^2(2|L|^2|Q|^2+4r^2)+4t^3|Q|^2r+t^4|Q|^4.
\]

Collecting it with the diagonal powers proves (1)--(4). There are no terms of degrees one, two or three. The physical normalized functional nevertheless has a nonzero t^2 term through the normalization denominator (d+t^2s)^4. That denominator is identical for every orientation and every Schmidt permutation. ∎

## 3. Uniform coefficient bounds

Let h=||X||_F. The following inequalities hold:

\[
K(X)\le\frac{d^2h^4}{2},\qquad
\sum'|L|^4=6d^2K(X),\qquad
\sum_{g,h}|Q_{g,h}|^4\le d^2h^8.
\tag{5}
\]

For the first bound, x_0=0, x_{-g}=bar x_g, and every nonzero label is paired with a distinct negative because d is odd. Also sum_g|x_g|^2=d h^2. Writing one nonnegative value y for each conjugate pair gives K=2 sum y^2 <=2(sum y)^2=d^2h^4/2. For the last bound, |Q_{g,h}|<=h^2 by Hilbert--Schmidt Cauchy--Schwarz and

\[
\sum_{g,h}|Q_{g,h}|^2=d^2h^4.
\]

To see this identity, first sum over h using Weyl orthogonality, obtaining d||XW_gX||_F^2, and then sum over g using sum_g W_g X^2 W_g^*=d Tr(X^2)I.

Hölder's inequality in (2)--(4) now gives

\[
|C_5|\le4\,6^{3/4}K(X)^{3/4}h^2
 \le4(3d^2)^{3/4}h^5,
\tag{6}
\]
\[
|C_6|\le\frac{4h^2K(X)}d+6\sqrt6\,K(X)^{1/2}h^4
 \le(2+6\sqrt3)d\,h^6,
\tag{7}
\]
\[
|C_7|\le4\,6^{1/4}K(X)^{1/4}h^6
 \le4(3d^2)^{1/4}h^7,
\qquad 0\le C_8\le h^8.
\tag{8}
\]

In (7), the diagonal cubic term is bounded by (4/d) max_g|q_g| sum_gq_g^2 <=4h^2K/d; the off-diagonal term uses r^2<=|L|^2|Q|^2 and Hölder. Thus, for |t|h<=1,

\[
|G(I+tX)-d^4-12K(X)t^4|
 \le C_d |t|^5h^5,
\tag{9}
\]
\[
C_d=4(3d^2)^{3/4}+(2+6\sqrt3)d+4(3d^2)^{1/4}+1.
\]

These bounds are uniform over the entire Hermitian sphere and do not assume proximity to a stabilizer basis or a nondegenerate spectrum.

## 4. Strict finite lifting

**Theorem 1.** Suppose delta=K(X)-B(mu)>0, and choose any M>=||X||_F with M>0. For every

\[
0< t\le\min\{(2M)^{-1},\ 3\delta/(C_dM^5)\},
\tag{10}
\]

all eigenvalues of I+tX are at least 1/2 and

\[
F(A_t)-\max_{\pi\in S_d}H_d\!
 \left(\frac{1+t\mu_\pi}{\sqrt{d+t^2s}}\right)
 \ge\frac{6\delta t^4}{(d+t^2s)^4}>0.
\tag{11}
\]

Here F and H are exactly the inherited physical objective and its computational Schmidt restriction. Therefore one strict quartic spectral violation disproves the original Schmidt-attainment assertion on a full-rank family arbitrarily close to the flat Schmidt vector, using the full two-sided complex local-unitary orbit.

**Proof.** The inequality ||X||op<=||X||F<=M and tM<=1/2 proves positivity. For each permutation Y=diag(mu_pi), ||Y||F=||X||F and K(X)-K(Y)>=delta. Subtract (1) for X and Y and apply (9) twice:

\[
G(I+tX)-G(I+tY)\ge12\delta t^4-2C_d t^5M^5
 \ge6\delta t^4.
\]

Both normalizing denominators equal (d+t^2s)^4, by Tr X=Tr Y=0 and Tr X^2=Tr Y^2=s. Taking the maximum over **all** permutations proves (11). Since I+tX has these positive eigenvalues, its normalized matrix lies on the prescribed Schmidt orbit. If necessary, determinant corrections of its diagonalizing unitary affect only global phase, so the SU(d) convention makes no difference. ∎

For d=7, C_7<274: use 147^(1/4)<7/2 and sqrt(3)<7/4 in its displayed definition. A particularly simple rational admissible choice is

\[
\boxed{t=\min\{1/(2M),\ \delta/(100M^5)\}.}
\tag{12}
\]

Since 1/100<3/274, (10) and (11) follow. If X, mu, and M have rational real and imaginary parts as appropriate, t and the strictly positive lower bound in (11) are rational. There is no floating-point remainder or limiting-only conclusion in this construction.

## 5. Roots-of-unity-free exact quartic evaluation

For a matrix X, with cyclic indices and without assuming it is Hermitian, put

\[
c_a(j)=X_{j,j+a},\qquad
r_a(v)=\sum_j c_a(j)\overline{c_a(j+v)}.
\]

Finite Fourier orthogonality yields

\[
\boxed{K(X)=d\sum_{a,v}|r_a(v)|^2.}
\tag{13}
\]

Indeed, Tr(X W_{a,b}) is the Fourier transform in j of c_a(j), up to a unit scalar. The standard fourth-moment autocorrelation identity is sum_b|DFT(c)_b|^4=d sum_v|r(v)|^2. Summing over a proves (13).

For a real diagonal Y=diag(mu), this simplifies to

\[
K(Y)=d\sum_v\left(\sum_j\mu_j\mu_{j+v}\right)^2.
\tag{14}
\]

Accordingly every rational-complex Hermitian X with rational spectrum supplied by an exact rational-complex unitary conjugation can be compared to every diagonal permutation using rational arithmetic alone. A rational-complex unitary can be supplied by a Cayley transform of a rational-complex anti-Hermitian matrix, excluding eigenvalue -1 from that chart, or by a product of such transforms. The certificate must verify the exact spectral conjugation, Hermiticity, trace zero, all permutations, and delta>0; it cannot infer them from numerical eigenvalues.

The affine permutation group preserves (14), so in prime dimension d one may use exact orbit representatives only after documenting that they cover all permutations; using all d! permutations is equally valid.

## 6. What is proved and what remains

Proved: the full polynomial, uniform explicit coefficient bounds, strict finite lifting, and rational evaluation identities, with complete quantifiers. New conjecture to test: whether K(X)<=B(spec X) for all traceless Hermitian X in dimension seven. A positive answer to that quartic inequality alone does **not** prove full Schmidt attainment: it constrains the leading orientation term but says nothing sufficient about higher terms in tied cases or spectra far from flat. Conversely a single certified strict violation is sufficient to refute the original conjecture.

No strict violation is asserted by this note. The inherited one-outlier near-flat theorem is its rank-one perturbation special case at the level of the leading coefficient. The Gram reduction, finite Fourier orthogonality, Hölder, and the general perturbation method are credited as inherited or standard tools, not claimed as new abstract principles.

---

# Supplement D. Foundational exact-attainment and local results

## Supplement D.I. Complete global solution for one larger amplitude above a flat background

### Statement and attribution

Let d >= 3 be any odd integer. Use the cyclic Weyl operators on C^d and exactly the fourth-moment normalization of the original case. For a >= b >= 0, a > 0, consider Schmidt amplitudes (a,b,...,b), normalized by s = a^2+(d-1)b^2. Put delta=a-b. The maximum over the complete local-unitary orbit is

\[
\frac{\delta^8+8b\delta^7+28b^2\delta^6+56b^3\delta^5
 +(58+12d)b^4\delta^4+56d b^5\delta^3
 +28d^2b^6\delta^2+8d^3b^7\delta+d^4b^8}{s^4}.
\]

Every computational-basis Schmidt alignment attains this maximum. No optimization is left in this formula. The statement covers the full U(d) x U(d) orbit, hence also SU(d) x SU(d), for this spectral family. It includes cyclic composite odd dimensions, but makes no claim for arbitrary spectra or even composite cyclic dimensions.

The Gram-kernel/Cauchy--Schwarz reduction below is an explicit complex-Weyl adaptation of Sierant, arXiv:2609.13106v2, Lemma 1. The qubit/XOR version of the one-exception-above-a-flat-floor family is already included in that paper's dyadic-staircase theorem. The new claimed scope is the cyclic odd-dimensional Weyl model; the general strategy and qubit predecessor are credited.

### 1. Complex Gram-kernel reduction

For a nonnegative diagonal amplitude matrix M, write the orbit as A=UMV^dagger, since conjugating the second physical local unitary does not change its range. Transpose and adjoint send the cyclic Weyl basis to itself up to phases. Consequently the objective can be written

\[
\Phi_M(U,V)=d^{-2}\sum_{x,y}\left|\operatorname{Tr}
 [(U^\dagger D_x U)M(V^\dagger D_y V)M]\right|^4.
\]

Put a_x=M^{1/2}U^dagger D_x U M^{1/2} and similarly b_y. Relabel x by -x when necessary to turn Tr(a_x b_y) into the complex Hilbert--Schmidt inner product < a_x,b_y>. The kernel |< a,b>|^4 is positive semidefinite: use the feature map a tensor a tensor bar(a) tensor bar(a). Therefore

\[
\Phi_M(U,V)=d^{-2}\langle S_U,S_V\rangle,
\quad S_U=\sum_x a_x^{\otimes2}\otimes\overline{a_x}^{\otimes2},
\]

with the ordinary complex tensor Hilbert space inner product. Cauchy--Schwarz gives Phi(U,V)^2 <= Phi(U,U)Phi(V,V). Thus the global maximum equals the maximum of Phi(U,U). Setting N=UMU^dagger reduces the complete problem to

\[
G(N)=d^{-2}\sum_{x,y}|\operatorname{Tr}(D_x N D_y N)|^4.
\]

All identities are finite and remain valid for singular M. For the present spectrum, N=bI+delta R, where R=|u>< u| is an arbitrary rank-one orthogonal projection.

### 2. Weyl notation

Write x=(a,b) in Z_d^2 and choose the symmetric displacement phase so that D_x^dagger=D_{-x}, D_xD_y=omega^{[x,y]/2}D_{x+y}. The sign of the symplectic form is immaterial. Division by two is valid because d is odd. Define

\[
e_x=\langle u,D_xu\rangle,\quad r_x=|e_x|^2,\quad q_x=|e_x|,
\quad S=\sum_x r_x^2.
\]

Then e_0=1, e_{-x}=bar(e_x), 0<=r_x<=1, sum_x r_x=d, and 1<=S<=d. The sum identity follows from Weyl orthogonality and Tr(R^2)=1. For z=x+y set

\[
A_{xy}=e_xe_y,\qquad
B_{xy}=2\operatorname{Re}(\omega^{2^{-1}[x,y]})e_z,\qquad
C_{xy}=d\,1_{z=0},
\]

where 2^{-1} is the inverse of 2 in Z_d. Below this real part is abbreviated as cos(phi_{xy}); it is not real-number division of an arbitrarily chosen residue by two. Then

\[
\operatorname{Tr}(D_xND_yN)=\delta^2 A_{xy}+b\delta B_{xy}+b^2 C_{xy}.
\]

On y=-x, A=r_x, B=2 and C=d, all real and nonnegative.

### 3. Coefficients of the eighth-degree polynomial

Write G(N)=sum_{k=0}^8 c_k b^k delta^{8-k}. Direct multiplication of (A+tB+t^2C)^2 and its conjugate gives the following coefficients and bounds.

#### k=0

\[
c_0=d^{-2}\sum_{x,y}|A_{xy}|^4=S^2/d^2\le1.
\]

#### k=1

\[
c_1=4d^{-2}\sum_{x,y}|A|^2\operatorname{Re}(\overline A B)
\le8d^{-2}\sum_{x,y}q_x^3q_y^3q_{x+y}\le8.
\]

For the final bound, with unnormalized counting measure on Z_d^2, Young and Cauchy--Schwarz give
sum (q^3*q^3)q <= ||q^3||_1 ||q^3||_2 ||q||_2 <= d sqrt(d) sqrt(d)=d^2.
Here q<=1 and sum q^2=d. Inverses in the convolution can be removed since q_{-x}=q_x.

#### k=2

The terms without C have coefficient
2 Re((bar(A)B)^2)+4|A|^2|B|^2 <=6|A|^2|B|^2.
The C contribution is supported on y=-x and equals 4d r_x^3. Hence

\[
c_2\le\frac{24}{d^2}\sum_{x,y}r_xr_yr_{x+y}
 +\frac4d\sum_xr_x^3\le24+4=28.
\]

The triple sum is at most (sum r)^2=d^2 because r<=1, while sum r^3<=d.

#### k=3

The C-free coefficient is 4|B|^2 Re(bar(A)B). The remaining terms are
4 Re(A^2 bar(B)bar(C))+8|A|^2 Re(B bar(C)); on y=-x their sum is 24d r_x^2. Therefore

\[
c_3\le\frac{32}{d^2}\sum_{x,y}q_xq_yq_{x+y}^3+\frac{24}{d}S\le56.
\]

Indeed, for each z, sum_x q_xq_{z-x}<=d, and sum_z q_z^3<=d.

#### k=4

The C-free term is |B|^4. For every nonzero z, the characters x -> omega^{[x,z]} and x -> omega^{2[x,z]} are nontrivial: otherwise z=0, because the symplectic pairing is nondegenerate and multiplication by two is invertible on Z_d^2. Expanding cos^4 gives

\[
\sum_x[\operatorname{Re}(\omega^{2^{-1}[x,z]})]^4=3d^2/8\quad(z\ne0).
\]

Thus d^{-2}sum |B|^4=16+6(S-1)=10+6S. The C terms on y=-x sum to 6d^2r_x^2+48dr_x. Consequently

\[
c_4=(10+6S)+(6S+48)=58+12S\le58+12d.
\]

This character argument is valid for every odd d, not only primes. Primitivity of a nonzero z is not needed; nontriviality of the indicated characters is sufficient.

#### k=5,6,7,8

Every term contains C, hence only y=-x contributes. Using A=r_x, B=2, C=d and sum r_x=d gives exactly

\[
c_5=56d,\quad c_6=28d^2,\quad c_7=8d^3,\quad c_8=d^4.
\]

Explicitly, the unnormalized summands are respectively 24d^2r_x+32d, 4d^3r_x+24d^2, 8d^3, and d^4; there are d^2 values of x and the overall divisor is d^2.

### 4. Attainment and conclusion

Take u to be a computational basis vector. Its Weyl expectations are supported on the d-element commuting subgroup of phase displacements, and on that subgroup have modulus one and consistent character phases. All preceding inequalities are then equalities: relevant convolution sums have d^2 terms, the cosines on products of supported labels equal one, and S=d. This gives exactly the stated coefficients. Since b and delta are nonnegative, their coefficientwise upper bounds combine without sign reversal. Normalize N by sqrt(s); the eighth-degree objective is divided by s^4.

This proves full-orbit Schmidt attainment for the stated family. If b=0 it reduces to the known product-state endpoint. If delta=0 it reduces to the known maximally entangled endpoint. The nontrivial assertion is their entire one-spike interpolation in every odd cyclic dimension. Negative delta (one smaller exceptional amplitude) is not included by this proof, because the odd powers reverse the coefficientwise comparison.

### 5. Equality within the reduced orbit

When b>0 and delta>0, equality forces c_4=58+12d and hence S=d. Since each r_x is in [0,1] and sum r_x=d, this means r_x is always zero or one. Whenever r_x=1, u is an eigenvector of D_x. The labels with this property form a subgroup H; its cardinality is d, and commutation on the common eigenvector forces H to be isotropic. Thus u is a pure Weyl stabilizer vector (a joint eigenvector of a maximal commuting Weyl subgroup). Conversely such u makes all coefficient bounds equalities. This classifies all equality cases N=bI+delta|u>< u| of the reduced single-unitary problem. It does not yet classify all pairs (U,V) satisfying equality in the Gram-kernel Cauchy--Schwarz step.

### 6. Exact resource maximum within the family

For b>0 put x=delta/b and Q(x)=x^2+2x+d. Write P_d(x) for the polynomial in the theorem, with b=1. The exact normalized optimum is f_d(x)=P_d(x)/Q(x)^4. A useful compact form is

\[
f_d(x)=1-4(d-1)t^2-8(d-1)t^3+2(d-1)(d-5)t^4,
\qquad t=\frac{x}{x^2+2x+d}.
\]

It also satisfies f_d(x)=f_d(d/x) for x>0. Direct differentiation gives the exact polynomial identity

\[
P_d'(x)Q(x)-4P_d(x)Q'(x)
=8x(x^2-d)(d-1)
 [d^2+dx^2+7dx+x^4+7x^3+15x^2].
\]

The bracket is positive for x>=0. Thus f_d strictly decreases on (0,sqrt(d)) and increases on (sqrt(d),infinity), with endpoint value 1. Its unique minimum occurs at

\[
\frac ab=1+\sqrt d,
\qquad
\min f_d=\frac{r^3+7r^2+27r+29}{8(r+1)^3},\quad r=\sqrt d.
\]

Equivalently the one-spike family's maximal nonlocal SRE2 is the negative natural logarithm of this explicit number. At that point the exceptional Schmidt probability is (1+d^{-1/2})/2. The minimum tends to 1/8 through odd dimensions, and its exact excess over 1/8 is (r^2+6r+7)/(2(r+1)^3); the maximal nonlocal entropy tends to log(8). For d=7 the optimal fourth moment is approximately 0.4332546539. This number concerns the entire orbit of the one-spike spectrum; it is unrelated to the non-affine-permutation value 433/2401 for a flat spectrum.

The derivative, compact expression, reciprocal identity and minimum are exact algebraic consequences of the proved formula. They do not solve the general maximum over all Schmidt spectra.

### Research boundary

The original conjecture for every seven-dimensional Schmidt spectrum remains open. This component theorem supplies an exact all-orbit family and a finite coefficient-comparison method.


## Supplement D.II. Compression, one-sided equality, and robust stabilizer certificates

### 1. Definitions and credited ingredients

For a possibly unnormalized vector \(g\in\mathbb C^m\), define

\[
\mathcal F_m(g)=\frac1m\sum_{a,b\in\mathbb Z_m}
 \left|\sum_j g_j\overline{g_{j+a}}e^{2\pi i bj/m}\right|^4.
\]

For \(A\in\mathbb C^{m\times n}\), let \(\mathcal F_{m,n}(A)\)
be the analogous tensor-product cyclic-Weyl fourth moment, with prefactor
\(1/(mn)\). These functionals are homogeneous of degree eight. For
\(\|A\|_F=1\), the latter is the physical pure-state objective of the
objective in the introduction.

For a nonnegative vector \(x\in\mathbb R_+^n\), write

\[
H_n(x)=\sum_{k,c,d,e\in\mathbb Z_n}
 \prod_{\epsilon\in\{0,1\}^3}
 x_{k+\epsilon_1c+\epsilon_2d+\epsilon_3e}
 =\mathcal F_n(x).
\tag{C1}
\]

In particular, when \(m=n\),
\(\mathcal F_{n,n}(\operatorname{diag}x)=H_n(x)\).

The mixed Gowers–Cauchy–Schwarz inequality and its Fubini slicing consequence
are existing results, not new methods claimed here. Precise primary
antecedents are:

- Eisner and Tao, *Large values of the Gowers–Host–Kra seminorms*,
  [arXiv:1012.3509v2](https://arxiv.org/pdf/1012.3509), Lemma 10.3,
  printed page 39, giving a product-group slicing inequality.
- Tao and Teräväinen, *Quantitative bounds for Gowers uniformity of the
  Möbius and von Mangoldt functions*, Journal of the European Mathematical
  Society 27 (2025), 1321–1384,
  [DOI 10.4171/JEMS/1404](https://doi.org/10.4171/JEMS/1404),
  [official full text](https://ems.press/content/serial-article-files/50199),
  equation (4.2) and Lemma 4.1 / equation (4.4). The finite additive-group
  formulation directly covers \(\mathbb Z_m\times\mathbb Z_n\).

The contribution asserted at the mathematical level below is the exact
cyclic-Weyl consequence, its deficit bound, and the one-sided equality and
stability consequences. The abstract inequality is used as an established result.

### 2. All-dimensional column compression

Let \(g_k=A_{:,k}\) be the columns and define

\[
q_k=\mathcal F_m(g_k)^{1/8},\qquad
\lambda_k=\|g_k\|_2.
\]

**Theorem C1.** For all positive integers \(m,n\) and every complex matrix
\(A\),

\[
\boxed{\quad
\mathcal F_{m,n}(A)\le H_n(q)\le H_n(\lambda).
\quad}
\tag{C2}
\]

Moreover,

\[
H_n(\lambda)-\mathcal F_{m,n}(A)
\ge\sum_k\bigl(\lambda_k^8-\mathcal F_m(g_k)\bigr).
\tag{C3}
\]

The same statements hold with rows and columns interchanged. Zero columns
are permitted, with \(q_k=\lambda_k=0\).

**Proof.** Character orthogonality gives the unnormalized cube identity

\[
\mathcal F_{m,n}(A)
=\sum_{x,h_1,h_2,h_3\in\mathbb Z_m\times\mathbb Z_n}
 \prod_{\epsilon\in\{0,1\}^3}
 \mathcal C^{|\epsilon|}A_{x+\epsilon_1h_1+
                                  \epsilon_2h_2+\epsilon_3h_3},
\tag{C4}
\]

where \(\mathcal C\) denotes complex conjugation. To see the signs directly,
write \(C_h(v)=\sum_x A_x\overline{A_{x+h}}
\overline{A_{x+v}}A_{x+h+v}\). Then
\(\mathcal F=\sum_{h,v}|C_h(v)|^2\); writing the base point in the second
factor as \(x+h_3\) gives precisely the alternating eight conjugations in
(C4).

Fix a column cube \((k,c,d,e)\). The inner row sum in (C4) is a mixed
Gowers cube of the eight column vectors
\(g_{k+\epsilon_1c+\epsilon_2d+\epsilon_3e}\). The mixed Gowers inequality
implies that its absolute value is at most the product of their
\(\mathcal F_m^{1/8}\) values. There is no residual dimension factor:
the normalized row \(U^3\)-norm is
\(m^{-1/2}\mathcal F_m^{1/8}\); multiplying eight such factors and then
undoing the row average over four variables cancels \(m^{-4}\).
Summing the resulting nonnegative bounds over all column cubes proves
the first inequality in (C2).

For a column \(g\), put \(s=\|g\|_2^2\). Every Weyl expectation has
squared modulus at most \(s^2\), and Weyl Parseval gives
\(\sum_{a,b}|t_{ab}(g)|^2=ms^2\). Hence

\[
\mathcal F_m(g)\le m^{-1}s^2\sum_{a,b}|t_{ab}(g)|^2
=s^4=\|g\|_2^8.
\]

Thus \(q_k\le\lambda_k\). The polynomial \(H_n\) has nonnegative
coefficients, proving the second inequality. Finally, among its cube
monomials are the \(n\) terms with all three directions zero, namely
\(x_k^8\). The other monomial differences between \(H_n(\lambda)\) and
\(H_n(q)\) are also nonnegative. Keeping just these \(n\) terms proves
(C3). The coefficient one in (C3) is best possible already for a matrix
with only one nonzero column. ∎

### 3. Complete one-sided local-unitary comparison

**Corollary C2.** For every dimension \(n\), every nonnegative Schmidt
vector \(\lambda\), and every unitary \(U\in U(n)\),

\[
\mathcal F_{n,n}(U\operatorname{diag}\lambda)\le H_n(\lambda),
\qquad
\mathcal F_{n,n}(\operatorname{diag}\lambda\,U^T)\le H_n(\lambda).
\tag{C5}
\]

Proof: the column norms of \(U\operatorname{diag}\lambda\) are exactly
\(\lambda\); use (C2), and transpose for the other case. This covers
arbitrary finite-distance complex one-sided basis changes, not only small
rotations or monomial matrices.

It does not close the two-sided conjecture. For
\(A=U\operatorname{diag}\lambda V^T\), the column norms are the square
roots of the diagonal of \(\overline V\operatorname{diag}(\lambda^2)V^T\).
This is generally a different vector. Majorization of its squared entries
does not provide the required monotonicity of \(H_n\), and no such
monotonicity is asserted.

### 4. One-sided equality for full-support prime-dimensional spectra

Let \(p\) be an odd prime. A single-qudit Clifford unitary is a unitary
normalizing the cyclic-Weyl group up to phases. The physical objective is
invariant under local Clifford operations.

**Theorem C3.** If \(\lambda_j>0\) for every \(j\), then

\[
\mathcal F_{p,p}(U\operatorname{diag}\lambda)=H_p(\lambda)
\quad\Longleftrightarrow\quad
U\text{ is a single-qudit Clifford, up to a global phase}.
\tag{C6}
\]

**Proof.** Let \(u_j=Ue_j\). Equality and (C3) force
\(\mathcal F_p(u_j)=1\) for every column.

Recall the elementary stabilizer equality characterization. For a normalized
pure vector \(u\), set \(r_w=|\langle u,W_wu\rangle|^2\). Then
\(\sum_w r_w=p\), \(0\le r_w\le1\), and
\(\mathcal F_p(u)=p^{-1}\sum_w r_w^2\). Equality at one is possible only
when all \(r_w\) are zero or one. There are then exactly \(p\) Weyl
labels of modulus one. Such labels share the eigenvector \(u\); their
symplectic commutators must vanish. In \(\mathbb F_p^2\) they form a
line, and \(u\) is one of its stabilizer eigenvectors. Conversely such
an eigenvector has \(\mathcal F_p=1\).

Stabilizer eigenvectors from distinct lines have squared inner product
\(1/p\). This follows, for example, by expanding their rank-one
projectors in the two Weyl lines: only the identity term survives in the
trace of their product. Hence orthogonal stabilizer vectors must lie in
the same stabilizer basis. The \(p\) orthonormal columns of \(U\) therefore
form one complete stabilizer basis, with arbitrary initial phases and
ordering. A Clifford \(C\) maps the computational basis to this basis,
so \(C^\dagger U\) is monomial.

After this left Clifford transformation, transpose the coefficient matrix
to use the column ordering as the row ordering. The full-support equality
classification in Theorem M2 of Supplement D.IV below says that the
remaining monomial has an affine permutation and a quadratic phase.
Both are Clifford operations in odd prime dimension. Thus \(U\) is
Clifford. The converse is immediate from Clifford invariance. ∎

The stabilizer equality and quadratic-phase structures are known. In
particular, Gross, *Hudson's theorem for finite-dimensional quantum
systems*, J. Math. Phys. 47, 122107 (2006),
[DOI 10.1063/1.2393152](https://doi.org/10.1063/1.2393152), Lemma 18,
contains the odd-dimensional full-support quadratic-phase characterization.
This note uses these facts in a one-sided Schmidt-orbit consequence; it
does not claim to originate the stabilizer structures themselves.

### 5. Elementary robust consequences

Define

\[
\gamma_p=1-\cos(2\pi/p),\qquad
K_p=\frac{p}{(p-1)\gamma_p}.
\]

**Lemma C4 (single-column stability).** For every normalized
\(u\in\mathbb C^p\), some stabilizer vector \(s\) satisfies

\[
|\langle s,u\rangle|^2\ge1-K_p\bigl(1-\mathcal F_p(u)\bigr).
\tag{C7}
\]

The right side may be negative, in which case the statement is simply
uninformative.

**Proof.** Put \(\epsilon=1-\mathcal F_p(u)\). Since the identity term
has \(r_0=1\),

\[
\sum_{w\ne0}r_w=p-1,\qquad
\sum_{w\ne0}r_w(1-r_w)=p\epsilon.
\]

Some nonidentity label therefore has
\(r_w\ge1-p\epsilon/(p-1)\). Its Weyl operator has a nondegenerate
eigenbasis with equally spaced \(p\)-th-root eigenvalues. If \(P_j\)
are the measurement probabilities in this stabilizer basis, then

\[
1-r_w=\sum_{j,k}P_jP_k\bigl(1-\cos(2\pi(j-k)/p)\bigr)
\ge\gamma_p\bigl(1-\sum_jP_j^2\bigr)
\ge\gamma_p(1-\max_jP_j).
\]

Choosing a maximizing eigenvector proves (C7). ∎

For \(U\operatorname{diag}\lambda\), let
\(\epsilon_j=1-\mathcal F_p(u_j)\) and
\(\Delta=H_p(\lambda)-\mathcal F_{p,p}(U\operatorname{diag}\lambda)\).
The exact deficit bound implies

\[
\sum_j\lambda_j^8\epsilon_j\le\Delta.
\tag{C8}
\]

Thus each nonzero column has a stabilizer approximation with squared
fidelity at least \(1-K_p\Delta/\lambda_j^8\). This is a direct
certificate; it does not require a numerical optimizer.

If \(m=\min_j\lambda_j>0\) and

\[
\Delta<\frac{m^8}{8pK_p},
\tag{C9}
\]

the chosen approximating stabilizers necessarily belong to a common
stabilizer basis and are pairwise distinct. To see this, choose their
phases so that
\(\|u_j-s_j\|_2\le\sqrt{2K_p\epsilon_j}\).
Their pairwise overlaps are at most
\(2\sqrt{2K_p\Delta/m^8}<1/\sqrt p\), because the \(u_j\) are orthogonal.
Different stabilizer bases have overlap \(1/\sqrt p\), while equal
stabilizer vectors have overlap one; both are ruled out. Consequently
there exist a Clifford \(C\) and a monomial unitary \(M\) for which

\[
\|U-CM\|_F^2\le2K_p\sum_j\epsilon_j
\le\frac{2K_p\Delta}{m^8}.
\tag{C10}
\]

This is proximity to a common stabilizer basis, with arbitrary column
phases and ordering. It does **not** assert that the approximating
monomial \(M\) is itself close to Clifford; controlling its phase and
permutation defects is an additional step. Exact zero deficit is covered
by Theorem C3.

### 6. Scope of the one-sided theorem

The arbitrary one-sided comparison, its exact full-support equality, and
the robust column consequences are proved by the displayed arguments.
Their main analytic input is the existing Gowers slicing inequality.
The full arbitrary-spectrum, two-sided unitary target has not been solved.
Neither a near-one-sided argument nor an iteration of one-sided changes
from a non-diagonal intermediate state closes that gap.

Finite arithmetic certificates retain their stated scope. The analytic claims of this supplement are proved above.


## Supplement D.III. Exact Gram reduction and strict local maximality

### 1. Scope and attribution

Let \(p\ge 3\) be an odd prime, let \(\lambda_j>0\), and let \(\sum_j\lambda_j^2=1\). Choose a permutation of these numbers that maximizes the computational-basis fourth-moment functional over *all* permutations. Then that diagonal state is a **strict local maximum on its complete two-sided local-unitary orbit, modulo global phase**, including when the Schmidt coefficients have degeneracies. In fact the proof works for every cyclic dimension \(p\ge2\).

This closes the earlier case note's open universal gradient-order test, and strengthens its semidefinite second-variation test into actual local maximality. It does not replace the remaining finite-distance global comparison. The complex tensor-feature reduction adapts the Cauchy--Schwarz construction of Liu--Cui, Appendix B, and Sierant, Lemma 1, from Hermitian qubit Paulis to an adjoint-closed complex Weyl basis. The convexity-and-transposition mechanism is already used in Liu--Cui, Appendix C; the strictness and phase-kernel calculation below are stated explicitly for the cyclic model. Gowers--Cauchy--Schwarz is a standard ingredient, not a new inequality.

Primary sources and access qualifications:

- Liu and Cui, *Entanglement, anti-flatness, and nonlocal nonstabilizerness*, arXiv:2609.01993v2, Appendices B--C: [primary text](https://arxiv.org/html/2609.01993v2).
- Sierant, *Spectral geometry of nonlocal stabilizer entropy*, arXiv:2609.13106v2, Lemma 1: [primary text](https://arxiv.org/html/2609.13106v2).
- The original cyclic-model target is Busoni et al., arXiv:2603.09155v2, Hypothesis 1: [primary text](https://arxiv.org/html/2603.09155v2).

These sources' qubit/XOR global results do not directly prove the cyclic prime-dimensional statement. The Liu--Cui full-text comparison was recorded in an earlier source check and could not be renewed in the most recent one; the proof used here is reproduced below.

### 2. Complex Weyl Gram reduction

Write \(D=\operatorname{diag}(\lambda)\), and let \(\mathcal W=\{W_x:x\in\mathbb Z_p^2\}\) be the usual Weyl unitary basis. It is closed under transpose and adjoint up to phases. Phases disappear inside a fourth absolute power. Consequently the physical objective, on writing a general coefficient matrix as \(A=UDV^\dagger\), is

\[
 F(UDV^\dagger)=\frac1{p^2}\sum_{x,y}
 \left|\operatorname{Tr}(U^\dagger W_xU D V^\dagger W_yV D)\right|^4.
 \tag{G1}
\]

This formula follows from \(\langle\operatorname{vec}(A), (P\otimes Q)\operatorname{vec}(A)\rangle=\operatorname{Tr}(A^\dagger P A Q^{\mathsf T})\), followed by relabeling \(Q^{\mathsf T}\). The use of \(V^\dagger\) instead of the original \(V^{\mathsf T}\) only conjugates the optimization variable.

Set \(a_x(U)=D^{1/2}U^\dagger W_x U D^{1/2}\) in the complex Hilbert space of matrices, with \(\langle a,b\rangle=\operatorname{Tr}(a^\dagger b)\). Adjoint closure relabels one index in (G1), giving

\[
 p^2 F(UDV^\dagger)=\sum_{x,y}|\langle a_x(U),a_y(V)\rangle|^4.
 \tag{G2}
\]

Use the genuine positive tensor kernel

\[
 \phi(a)=a\otimes\bar a\otimes a\otimes\bar a,
 \qquad \langle\phi(a),\phi(b)\rangle=|\langle a,b\rangle|^4.
\]

Here conjugation is in any fixed orthonormal coordinate basis. For \(T_U=\sum_x\phi(a_x(U))\), the functional equals \(p^{-2}\langle T_U,T_V\rangle\). Hilbert-space Cauchy--Schwarz therefore gives the exact pointwise inequality

\[
 F(UDV^\dagger)^2\le F(UDU^\dagger)F(VDV^\dagger).
 \tag{G3}
\]

Both diagonal pairs are allowed, so

\[
 \max_{U,V\in U(p)}F(UDV^\dagger)
 =\max_{U\in U(p)}F(UDU^\dagger).
 \tag{G4}
\]

The same maximum is obtained with (SU(p)): scalar phases convert each local unitary to determinant one and change (A) only by a global phase. This argument also applies to other finite unitary bases with the two closure properties; it is not restricted to Hermitian observables. It does not assert that the maximizing positive matrix is computationally diagonal.

### 3. The diagonal polynomial is strictly convex

For real, not necessarily nonnegative, \(f:\mathbb Z_p\to\mathbb R\), put

\[
 H(f)=\sum_{a,v}\left(\sum_j f_j f_{j+a} f_{j+v} f_{j+a+v}\right)^2.
 \tag{V1}
\]

On expanding the square and writing the second base point as (j+h),

\[
 H(f)=p^4\|f\|_{U^3(\mathbb Z_p)}^8.
 \tag{V2}
\]

For clarity, the norm uses uniform averages over (j,a,v,h), with conjugation at odd cube vertices in the complex version. Repeated Cauchy--Schwarz in the three cube directions gives

\[
 \left|\mathbb E_{j,h_1,h_2,h_3}
 \prod_{\omega\in\{0,1\}^3}\mathcal C^{|\omega|}
 f_\omega(j+\omega\cdot h)\right|
 \le\prod_\omega\|f_\omega\|_{U^3}.
 \tag{V3}
\]

One way to verify the repeated-Cauchy--Schwarz step is to group the vertices by one coordinate of \(\omega\), regard the average as an inner product of the two corresponding faces, and replace those faces by equal copies on the two resulting sides. Repeating this operation in each coordinate leaves eight equal-function cube averages, each with exponent (1/8). Expanding the cube average of (f+g) and applying (V3) to each of the (2^8) terms gives the triangle inequality for \(\|\cdot\|_{U^3}\). Positivity is strict for a nonzero function: in (V1), the (a=v=0) summand is \(\bigl(\sum_j|f_j|^4\bigr)^2>0\). Thus (V2) is the eighth power of a norm, up to a positive factor, and is convex.

There is a useful elementary upgrade to *strict* convexity. If equality in the convexity inequality held at an interior point of a nontrivial segment, a convex function would be affine on that segment. But \(t\mapsto H(f+t g)\), \(g\ne0\), is an eighth-degree real polynomial with positive leading coefficient (H(g)). It cannot agree with an affine function on an interval. Therefore (H) is strictly convex on its entire real vector space.

Let \(g_j=\partial_jH(\lambda)\), and suppose \(\lambda\) is a best permutation. If \(\lambda_j\ne\lambda_k\), strict convexity and the exchange \(\tau=(j\ k)\) imply

\[
 H(\tau\lambda)>H(\lambda)+\nabla H(\lambda)\cdot(\tau\lambda-\lambda),
\]

and hence

\[
 (g_j-g_k)(\lambda_j-\lambda_k)
 >H(\lambda)-H(\tau\lambda)\ge0.
 \tag{V4}
\]

If the two coefficients agree, the product is zero. In particular the earlier all-spectrum second-order test is always satisfied at a best permutation; it does not need a numerical scan. This conclusion holds also at rank-deficient spectra, although the strict local theorem below assumes full support.

### 4. Full tangent Hessian and its exact kernel

Let (K,L) be anti-Hermitian and \(A(t)=e^{tK}D e^{tL^{\mathsf T}}\). Write \(K_{jj}=i\kappa_j\), \(L_{jj}=i\ell_j\), and \(\theta_j=\kappa_j+\ell_j\). The diagonal tangent is \(i\lambda_j\theta_j\).

#### 4.1 Off-diagonal blocks

For zero-diagonal generators, the cyclic-Weyl support calculation in the earlier manuscript gives

\[
 F''(0)=\sum_{j< k}\{-\alpha_{jk}(|z|^2+|w|^2)+2\beta_{jk}\operatorname{Re}(zw)\},
 \tag{H1}
\]

where (z=K_{jk}), (w=L_{jk}), \(\alpha_{jk}=g_j\lambda_j+g_k\lambda_k\), and \(\beta_{jk}=g_j\lambda_k+g_k\lambda_j\). To check the model bridge directly: at (D), only the Weyl blocks with equal row and column shifts are nonzero; their weights depend on the sum of phase indices. Summing the unused phase index annihilates every off-diagonal contribution from the product of two first variations. What remains is \(\sum_jg_j\operatorname{Re}A''_{jj}(0)\). Expanding \(A''=K^2D+2KDL^{\mathsf T}+D(L^2)^{\mathsf T}\) gives (H1), without division by a Weyl coefficient.

Let \(u=z-\bar w\), \(v=z+\bar w\), \(s=\lambda_j+\lambda_k\), and \(d=\lambda_j-\lambda_k\). Then the block is

\[
 -\frac{(g_j+g_k)s}{2}|u|^2
 -\frac{(g_j-g_k)d}{2}|v|^2,
 \tag{H2}
\]

whereas the physical off-diagonal tangent satisfies

\[
 |A'_{jk}|^2+|A'_{kj}|^2
 =\frac{s^2|u|^2+d^2|v|^2}{2}.
 \tag{H3}
\]

Full support gives (g_j>0), since (H) has nonnegative coefficients and contains \(\lambda_j^8\). If \(d\ne0\), (V4) makes both terms of (H2) strictly negative unless (u=v=0). If (d=0), the only kernel is (u=0), which by (H3) has *zero physical tangent*. Thus repeated Schmidt coefficients create only the expected stabilizer gauge, not an additional physical zero mode.

#### 4.2 Phase directions

For a diagonal phase path set

\[
 w_{a,v}(j)=\lambda_j\lambda_{j+a}\lambda_{j+v}\lambda_{j+a+v},\qquad
 q_{a,v}(j)=\theta_j-\theta_{j+a}-\theta_{j+v}+\theta_{j+a+v}.
\]

The exact complex autocorrelation identity is

\[
 F(\operatorname{diag}(\lambda_j e^{it\theta_j}))
 =\sum_{a,v}\left|\sum_j w_{a,v}(j)e^{itq_{a,v}(j)}\right|^2.
\]

Therefore

\[
 F''_{\rm phase}(0)
 =-\sum_{a,v,j,k}w_{a,v}(j)w_{a,v}(k)
       [q_{a,v}(j)-q_{a,v}(k)]^2.
 \tag{H4}
\]

All weights are strictly positive. The single choice (a=v=1) shows that a phase zero mode must have \(\theta_j-2\theta_{j+1}+\theta_{j+2}\) constant in (j). Its sum is zero, so the constant is zero; periodicity then makes \(\theta\) constant. This is exactly the global-phase direction. No other phase zero mode survives.

Mixed diagonal/off-diagonal Hessian terms vanish. For example, conjugation \(A\mapsto ZAZ^\dagger\) fixes (D), preserves (F), fixes the diagonal tangent space, and assigns every off-diagonal entry a nontrivial cyclic character. Averaging over its (p) powers kills such a mixed term. Thus (H2) and (H4) together are the full Hessian, not merely a selected family of directions.

### 5. Strict local maximality and a computable certificate

Let \(m=\min_j\lambda_j>0\) and \(M=\max_j\lambda_j\). Define

\[
 \mu_{\rm off}=
 \min\left\{
 \frac{g_j+g_k}{\lambda_j+\lambda_k}:j< k;
 \quad\frac{g_j-g_k}{\lambda_j-\lambda_k}:j< k,\lambda_j\ne\lambda_k
 \right\}>0.
\]

The second family is omitted if the spectrum is completely flat. Fourier diagonalization of the cyclic second difference gives

\[
 \sum_j(\theta_j-2\theta_{j+1}+\theta_{j+2})^2
 \ge16\sin^4(\pi/p)\sum_j(\theta_j-\bar\theta)^2.
\]

From (H4), using only (a=v=1) and \(w_{1,1}(j)\ge m^4\),

\[
 -F''_{\rm phase}(0)
 \ge32p m^8\sin^4(\pi/p)\sum_j(\theta_j-\bar\theta)^2.
 \tag{L1}
\]

The squared projective diagonal tangent norm is the \(\lambda_j^2\)-weighted variance of \(\theta\), at most \(M^2\sum_j(\theta_j-\bar\theta)^2\). Consequently, with

\[
 \mu=\min\left\{\mu_{\rm off},
 \frac{32p m^8\sin^4(\pi/p)}{M^2}\right\}>0,
 \tag{L2}
\]

the Hessian satisfies \(F''(0)\le-\mu\|X\|_F^2\) for every physical tangent (X) orthogonal to global phase. A smooth unitary orbit modulo phase is a finite-dimensional homogeneous manifold, so the negative-definite Hessian proves strict local maximality. This is not an inference from negative semidefiniteness.

An explicit, conservative radius is available in a horizontal exponential chart. Impose

1. \(K_{jj}=L_{jj}=i\theta_j/2\), with \(\sum_j\theta_j=0\);
2. \(K_{jk}+\overline{L_{jk}}=0\) whenever \(\lambda_j=\lambda_k\).

These conditions remove precisely the vertical tangent and global-phase directions. Write \(r^2=\|K\|_F^2+\|L\|_F^2\) and

\[
 s_*^2=\min\left\{2m^2,
 \frac12\min_{\lambda_j\ne\lambda_k}(\lambda_j-\lambda_k)^2\right\},
 \tag{L3}
\]

again omitting the empty second family. Equations (H3) and the lower bound on weighted variance give \(\|X\|_F^2\ge s_*^2r^2\) for the projective tangent. On the normalized state orbit, each Weyl expectation has its (k)-th derivative bounded by \([2(\|K\|_{\rm op}+\|L\|_{\rm op})]^k\). Differentiating its fourth absolute power and summing the (p^4) terms gives

\[
 |F'''(t)|\le512p^2(\|K\|_{\rm op}+\|L\|_{\rm op})^3
 \le1024\sqrt2\,p^2 r^3.
 \tag{L4}
\]

Taylor's theorem on \(0\le t\le1\) now yields

\[
 F(e^KDe^{L^{\mathsf T}})
 \le H(\lambda)-\frac{\mu s_*^2}{4}r^2
 \quad\text{if}\quad
 0< r\le\frac{3\mu s_*^2}{2048\sqrt2\,p^2}.
 \tag{L5}
\]

Horizontal exponentials parameterize a neighborhood of the projective orbit by the inverse function theorem. Equation (L5) is a directly checkable sufficient displacement bound; no claim of an optimal or practically large radius is made. It is highly conservative near coincident coefficients or a zero coefficient.

### 6. Boundary and remaining task

Full support is material to the strict phase conclusion. For a diagonal vector supported on exactly two positions in an odd cyclic group, the fourth moment is

\[
 H(a,b,0,\ldots,0)=a^8+b^8+6a^4b^4,
\]

and it is independent of the relative phase of (a) and (b). Thus a blanket claim of strict local maximality modulo *only* global phase at all rank-deficient spectra would be false. The exchange sign condition (V4) still holds there, but boundary zero directions need a separate higher-order analysis.

The seven-dimensional original global question remains the comparison of finite-distance positive matrices \(UDU^\dagger\) with every computational placement. Neither (G4), the strict local theorem, nor the radius (L5) excludes another disconnected higher maximum.


## Supplement D.IV. Monomial comparison and exact seven-dimensional structure

### 1. Scope and normalization

Let p be an odd prime and let G = F_p². For a coefficient matrix A of squared
Frobenius norm one, use the original cyclic-Weyl objective

F(A) = p^(-2) sum_{a,b,c,d in F_p} |sum_{j,k} A_{jk}
                 conjugate(A_{j+a,k+c}) exp(2πi(bj+dk)/p)|⁴.

This is the same objective as the objective in the introduction. We examine
the whole monomial local-unitary class, including independent permutations
of both local bases and arbitrary continuous phases. After naming the row
order, every state in this class has the form

A_{j,f(j)} = λ_j φ_j,   λ_j >= 0,   sum_j λ_j² = 1,   |φ_j| = 1,

with all other entries zero and f a permutation of F_p. Its Schmidt
coefficients are exactly the λ_j, including zeros.

Set

w_j(a,v) = λ_j λ_{j+a} λ_{j+v} λ_{j+a+v},

H(λ) = sum_{a,v} (sum_j w_j(a,v))² = F(diag λ).

The Fourier/correlation representation itself is a standard ingredient
used throughout this article. The results below are the
global monomial comparison, its equality conditions, a sharp seven-dimensional
minimum-amplitude gap, and an elementary all-prime reciprocal-family formula.
Priority relative to the wider literature must be assessed separately.

### 2. Complex correlation identity

For h,v in G put

C_h(v) = sum_{x in G} A_x conjugate(A_{x+h})
                         conjugate(A_{x+v}) A_{x+h+v}.

Finite-character orthogonality gives

F(A) = sum_{h,v in G} |C_h(v)|².                         (M1)

Indeed, for each fixed h, write B_h(x)=A_x conjugate(A_{x+h}). Expanding
the fourth power of its Fourier transform and summing the characters gives
|G| times the squared autocorrelation norm of B_h. The prefactor 1/|G|
in F cancels this factor. Unlike a formula using C_h(v)², (M1) applies
without a reality assumption.

For unnormalized amplitudes w, divide the right-hand numerator by
(sum_j |w_j|²)^4. This is the convention used by the exact verifier.

### 3. Monomial comparison and an exact loss decomposition

For a,v in F_p and c,d in F_p define

J_{a,v;c,d} = {j:
  f(j+a)-f(j)=c,
  f(j+v)-f(j)=d,
  f(j+a+v)-f(j)=c+d}.

For fixed a,v these sets are disjoint; they need not exhaust F_p. Put

W_{c,d} = sum_{j in J_{a,v;c,d}} w_j(a,v),

z_j(a,v) = φ_j conjugate(φ_{j+a}) conjugate(φ_{j+v}) φ_{j+a+v},

W = sum_j w_j(a,v),   W_keep = sum_{c,d} W_{c,d},
W_lost = W-W_keep.

The graph support and (M1) give the exact formula

F(A) = sum_{a,v,c,d} |sum_{j in J_{a,v;c,d}} w_j(a,v) z_j(a,v)|².    (M2)

Consequently, for any total order on pairs (c,d), the loss H(λ)-F(A) is
the sum over a,v of the following three nonnegative quantities:

1. W_lost(2 W_keep + W_lost);
2. 2 sum_{(c,d)<(c',d')} W_{c,d} W_{c',d'};
3. (1/2) sum_{c,d} sum_{j,k in J_{a,v;c,d}}
       w_j(a,v) w_k(a,v) |z_j(a,v)-z_k(a,v)|².                 (M3)

To verify (M3), first subtract W_keep² from W²; next subtract
sum_{c,d} W_{c,d}² from W_keep²; finally use

(sum_j u_j)² - |sum_j u_j z_j|²
 = (1/2) sum_{j,k} u_j u_k |z_j-z_k|²,

valid for u_j>=0 and |z_j|=1. Thus no numerical or sign conjecture enters
the comparison.

**Theorem M1 (global monomial dominance).** For every λ, every permutation
f, and every phase vector φ,

F(A) <= H(λ).

In particular, the maximum over all monomial local unitaries at a fixed
Schmidt spectrum equals the largest computational-basis Schmidt value
over all permutations. This closes a finite-distance class, rather than
only a Hessian test. It does not include nonmonomial local unitaries.

### 4. Full-support equality classification

Assume λ_j>0 for all j.

**Theorem M2.** Equality F(A)=H(λ) holds if and only if

f(j)=u j+b, with u in F_p^× and b in F_p,

φ_j = φ_0 exp(2πi(r j+s j²)/p), with r,s in F_p.             (M4)

Proof of necessity for the support: in (M3) take a=1,v=0. Every j is
retained, and its bin is (f(j+1)-f(j),0). Every weight λ_j² λ_{j+1}²
is strictly positive. The second term in (M3) vanishes only when every
increment f(j+1)-f(j) has the same value u. Hence f(j)=u j+b, and
permutativity forces u≠0.

For affine f each fixed (a,v) has one bin containing all j. Equality in
the phase term for a=v=1 forces

φ_j conjugate(φ_{j+1})² φ_{j+2} = ζ

to be independent of j. Define δ_j=φ_{j+1}/φ_j. Then δ_{j+1}=ζ δ_j.
Cyclicity gives ζ^p=1. Also 1=product_j δ_j=δ_0^p ζ^{p(p-1)/2};
because p is odd and ζ^p=1, this implies δ_0^p=1. Therefore
φ_j=φ_0 δ_0^j ζ^{j(j-1)/2}, which is precisely (M4), using invertibility
of 2 modulo p.

Conversely, an affine support has one full bin for every (a,v), and a
quadratic phase has z_j(a,v) independent of j. All three terms in (M3)
vanish. This proves sufficiency.

For a fixed unordered full-support Schmidt spectrum, one must additionally
choose a row order λ maximizing H. Equations (M4) then describe every
maximizer within the monomial class. Zero coefficients may introduce
additional equalities and are excluded from this classification.

### 5. Exact non-affine seven-dimensional boundary

For a permutation f of F_7 let S_f={(j,f(j)):j in F_7} and define

T(f)=sum_{h,v in F_7²} |S_f ∩ (S_f-h) ∩ (S_f-v) ∩ (S_f-h-v)|².

Equivalently, T(f) counts the ordered affine cubes in its graph. A direct
count over all 7!=5040 permutations gives

| T(f) | Number of permutations |
| ---: | ---: |
| 2401 | 42 |
| 433 | 294 |
| 385 | 882 |
| 337 | 882 |
| 261 | 1764 |
| 241 | 588 |
| 205 | 588 |

The 42 permutations with T=2401 are exactly the affine permutations.
The 294 with T=433 are exactly

f(x)=c+a inv(x-b),  a≠0, b,c in F_7,                       (M5)

where inv(0)=0 and inv(x)=x^(-1) for x≠0. The verifier checks equality
of these sets, not merely their cardinalities.

This finite statement has two independently implemented checks in
`reproduction/verify_monomial.py`: all 5040 graphs are evaluated by four explicit cube
relations, while all 120 output-affine-normalized representatives are
evaluated by correlation bins. Output affine changes preserve graph-cube
counts; each orbit contains exactly 42 permutations. The two histograms
and all representative values agree.

**Theorem M3 (sharp minimum-amplitude gap).** Let p=7, m=min_j λ_j, and
suppose f is non-affine. Then, for arbitrary phases,

H(λ)-F(A) >= 1968 m^8.                                     (M6)

The constant 1968 is the largest possible universal constant of this form.
To prove the bound, first remove phases using the triangle inequality in
(M2). Expand H and the resulting graph expression into ordered pairs
of row indices in each (a,v). The graph expression retains a subset of
the nonnegative monomials in H. The number of omitted terms, counted with
multiplicity, is 7^4-T(f), at least 2401-433=1968. Each omitted product
has eight amplitude factors and is at least m^8. This proves (M6).

At λ_j=1/sqrt(7), φ_j=1, and any permutation (M5), equality holds in (M6).
Thus the constant cannot be increased.

For this uniform Schmidt spectrum, the exact maximal non-affine monomial
value is 433/2401, and its zero-phase support maximizers are precisely (M5).
This does not classify all phase vectors achieving that value on such a
support. Affine supports reach 1 with the phases in (M4).

An immediate structural test follows. If an arbitrary full-support monomial
state is within ε<1968 m^8 of the maximum computational Schmidt value,
then its support permutation must be affine. Once it is affine, its
remaining deficit is exactly the weighted second-difference phase variance
in the third term of (M3), plus any deficit caused by a suboptimal row order.

### 6. Reciprocal graphs in every odd prime dimension p>=5

Let f=inv and take λ_j=1/sqrt(p), φ_j=1. Write χ_p for the quadratic
character, with χ_p(0)=0.

**Theorem M4 (reciprocal-family formula).**

T(inv)=6p²+8p-13+16(p-1)χ_p(-3),

F(A)=T(inv)/p^4.                                           (M7)

Proof. The graph S consists of the origin together with xy=1. For a
nonzero shift h=(a,c), put B_h=S∩(S-h). If exactly one of a,c vanishes,
B_h is empty. If both are nonzero, set t=ac. Hyperbola-to-hyperbola
points in the intersection solve

c x²+ac x+a=0,

so their number is 1+χ_p(t(t-4)). Two further points, the origin and -h,
occur exactly when t=1. They are distinct from the quadratic-root points.
Thus

|B_h|=r(t)=1+χ_p(t(t-4))+2 1_{t=1}.                        (M8)

The possible sizes for p>=5 are 0,1,2,4. Their additive energies are
respectively 0,1,6,36. Only the last claim requires explanation: for r=4,
the four points are centrally symmetric about -h/2. The two vectors from
this center associated to 0,-h and to the two quadratic roots are linearly
independent. Otherwise a root would be a multiple z h, and the equations
z²=1 and 2z=-1 would force p=3. Hence B_h is an affine invertible image
of a two-by-two square, whose additive energy is 6²=36.

The h=0 contribution to T is the additive energy of S, namely

E(S)=sum_h |B_h|² = p²+(p-1)sum_{t≠0} r(t)².

For h≠0 the contribution is E(B_h). There are p-1 shifts for each nonzero
t. The character sum sum_t χ_p(t(t-4))=-1 follows by counting
u²-v²=4: it has p-1 solutions, while the same number is
p+sum_u χ_p(u²-4). Therefore there are (p-3)/2 values with character +1,
one nonzero zero-character value t=4, and (p-1)/2 values with character -1.

Without the two exceptional points at t=1, the sum of
r(t)²+E(B_h) over t≠0 would be 5p-13. If χ_p(-3)=+1, adding these
points changes a two-point energy contribution 4+6 into 16+36, a gain
of 42. If χ_p(-3)=-1, it changes 0 into 4+6, a gain of 10. In both cases
the gain is 26+16χ_p(-3). Thus

T=p²+(p-1)(5p+13+16χ_p(-3)),

which simplifies to (M7). The formula is proved for every p>=5, not
extrapolated from the finite checks. The verifier additionally evaluates
the graph formula directly at nine primes from 5 to 31.

### 7. Evidence and limitations

For the monomial certificate, run `python3 -B reproduction/verify_monomial.py`. It writes
`reproduction/monomial_certificate.json`, covering all 5040 seven-dimensional
permutations, both finite counting implementations, the exact maximizing
support sets, 1200 weighted Gaussian-integer phase checks, nine finite
reciprocal-family checks, and twelve direct-original-Weyl FFT diagnostics.
The latter are floating-point checks and are explicitly not certificates.

Theorems M1, M2 and M4 are analytic arguments. The finite classification
used by M3 is computationally assisted with transparent exhaustive integer
arithmetic. None is an assertion that the original supremum over arbitrary
SU(7)×SU(7) is attained in this monomial subclass. In particular, a full
Schmidt-attainment proof still needs to exclude genuinely nonmonomial local
bases.


## 4. Reproduction and evidence levels

The complete proofs are contained in Supplement D.I--D.IV. Their distinct computational checks are supplementary, with finite scope:

- `reproduction/verify_one_spike.py`: 12 exact integer-polynomial cases in dimensions 3,5,7,9, comprising 108 integer objective evaluations; four exact symbolic identities; 16 configurations with direct complex-Weyl diagnostics. The coefficient proof is universal; these evaluations are finite crosschecks.
- `reproduction/verify_local.py`: five exact Gaussian-integer Taylor comparisons of the original complex cube objective with the complete Hessian; 37 strict exchange checks. Degenerate gauge and rank-two phase-flatness fixtures guard the stated scope.
- `reproduction/verify_monomial.py`: all 5040 seven-dimensional permutations and 120 independent affine representatives; exact equality of maximizing-support sets; 1200 weighted Gaussian-integer phase checks; nine finite reciprocal-family comparisons; twelve floating original-Weyl diagnostics.

All three scripts use explicit acceptance failures rather than Python assertions that disappear under optimization. The listed finite computations supplement the analytic proofs; floating-point diagnostics are distinguished from exact integer identities.

## 5. Remaining exact-attainment problem

The unresolved comparison is the following. For a general seven-dimensional positive spectrum D, one must bound every positive matrix UDU^dagger by the largest computational placement value. The Gram reduction is exact but does not make the maximizing positive matrix diagonal. Column compression controls its diagonal squared-column norms, which can differ from the Schmidt spectrum. Strict local maxima cannot exclude a higher maximum at finite distance. The one-exception theorem covers a continuous family but does not include all spectra. No iteration of the one-sided theorem through a nondiagonal intermediate matrix is justified.

An exact resolution would require a valid all-spectrum equality proof or an exact counterexample above every Schmidt placement. Parts I, II and V supply quantitative inequalities without resolving this equality question.

---

# Supplement E. Local equality including rank-deficient spectra

For \(A\in\mathbb C^{d\times d}\), let \(F(A)\) be the cyclic-Weyl fourth moment
\[
F(A)=d^{-2}\sum_{a,b,c,e\in\mathbb Z_d}\left|\sum_{j,k}A_{jk}
  \overline{A_{j+a,k+c}}\,\omega^{bj+ek}\right|^4,\qquad \omega=e^{2\pi i/d}.
\]
Fix a nonnegative normalized Schmidt vector \(\lambda\) whose computational placement attains the best value among the permutations of that vector. Write \(H(\lambda)=F(\operatorname{diag}\lambda)\) and let \(S=\{j:\lambda_j>0\}\). For \(a,v\in\mathbb Z_d\), a base point \(j\) is active if the four positions \(j,j+a,j+v,j+a+v\) all belong to \(S\). Define
\[
 q_{a,v}(j;\theta)=\theta_j-\theta_{j+a}-\theta_{j+v}+\theta_{j+a+v}
\]
at active base points. The phase equality set \(\mathcal T_\lambda\) consists of diagonal matrices with entries \(\lambda_j e^{i\theta_j}\) such that, for every \(a,v\), \(q_{a,v}(j;\theta)\) is constant modulo \(2\pi\) over the active \(j\).

**Theorem.** For every cyclic dimension \(d\ge2\) and every such placement, there is an open neighborhood of \(\mathcal T_\lambda\) in the full two-sided local-unitary orbit and a constant \(c>0\) such that
\[
 H(\lambda)-F(A)\ \ge\ c\,\operatorname{dist}_{\mathrm F}(A,\mathcal T_\lambda)^2.
\tag{1}
\]
Every matrix in \(\mathcal T_\lambda\) is locally maximizing, and the local equality set is precisely \(\mathcal T_\lambda\). The result applies to rank-deficient spectra and identifies their complete local phase degeneracy.

## Phase equations and their Hessian

Writing \(f_j=\lambda_j e^{i\theta_j}\), character orthogonality gives \(F(\operatorname{diag} f)=\sum_{a,v}|\sum_j f_j\bar f_{j+a}\bar f_{j+v}f_{j+a+v}|^2\). Each summand attains its triangle upper bound exactly when all its active terms have the same phase. This gives the stated phase equations and shows that the diagonal equality set is a compact subgroup of the phase torus under identification by the phases. It is a finite union of translates of a subtorus, as seen by Smith normal form of the integer matrix of the relations \(q(j)-q(k)\).

At any equality phase the Hessian along a real phase perturbation \(\xi\) is
\[
 -\sum_{a,v}\sum_{\substack{j,k\\\mathrm{active}}}
    w_{a,v}(j)w_{a,v}(k)\,[q_{a,v}(j;\xi)-q_{a,v}(k;\xi)]^2,
\quad
 w_{a,v}(j)=\lambda_j\lambda_{j+a}\lambda_{j+v}\lambda_{j+a+v}>0.
\tag{2}
\]
The kernel of (2) is exactly the tangent to the phase equality set. Every diagonal physical tangent arises from a phase perturbation on \(S\). Diagonal entries with zero singular value never give a diagonal tangent.

## Off-diagonal transverse curvature

For any complex vector \(f\), write \(\mathcal H(f)=F(\operatorname{diag}f)\). Both \(F\) and \(\mathcal H\) have alternating-conjugation cube expansions, over \(\mathbb Z_d^2\) and \(\mathbb Z_d\) respectively, by character orthogonality. Any cube on \(\mathbb Z_d^2\) that is not entirely diagonal contains at least four off-diagonal vertices counted with multiplicity. In fact, the difference between its two coordinate labels is an affine function of the three cube bits. If any direction coefficient is nonzero, the four opposite pairs in that direction each have at least one nonzero difference. If all three coefficients vanish and the cube is not diagonal, all eight differences are nonzero. It follows that \(F(A)-\mathcal H(\operatorname{diag}A)\) is a sum of monomials of order at least four in the off-diagonal entries.

Let \(g_j=\partial_j H(\lambda)\) for the restriction of \(H=\mathcal H\) to real vectors. For completeness, \(H\) is a positive constant times the eighth power of the \(U^3(\mathbb Z_d)\)-norm, by the cube identity. The mixed Gowers inequality gives convexity. Strict convexity holds because the restriction to a nonconstant real affine line is an eighth-degree polynomial with positive leading coefficient, and equality in a convex chord would make the polynomial affine on an interval. Comparing the selected best placement to a transposition therefore gives
\[
 (g_j-g_k)(\lambda_j-\lambda_k)>0\quad\text{if }\lambda_j\ne\lambda_k.
\tag{3}
\]
Also \(g_j\ge0\) by the nonnegative cube coefficients, and \(g_j>0\) whenever \(\lambda_j>0\), from the monomial \(\lambda_j^8\).

At an equality phase \(f_j=\lambda_j e^{i\theta_j}\), the derivative of \(\mathcal H\) in coordinate \(j\in S\) is \(g_j\operatorname{Re}(e^{-i\theta_j}\delta f_j)\). Indeed every active cube monomial has phase zero at a phase equality point. Terms with a zero factor do not contribute in this coordinate. For \(j\notin S\), only monomials with exactly one zero factor can contribute. The triangle inequality bounds the norm of that real-linear derivative by \(g_j\), regardless of the phases of the other factors.

Use \(A(t)=E_\theta e^{tK}\operatorname{diag}(\lambda)e^{tL^{\mathsf T}}\), where \(E_\theta\) is the diagonal phase unitary (chosen arbitrarily on \(S^c\)) and \(K,L\) are anti-Hermitian with zero diagonals. The off-diagonal variables for \(j< k\) are \(z=K_{jk}\), \(w=L_{jk}\). The first diagonal derivative vanishes. Removing the factor \(e^{i\theta_j}\), the second diagonal derivative is
\[
 -\lambda_j\sum_{k\ne j}(|K_{jk}|^2+|L_{jk}|^2)
       +2\sum_{k\ne j}\lambda_k K_{jk}L_{jk}.
\]
All off-diagonal contributions to the Hessian are therefore given by the derivatives of \(\mathcal H\) just computed. For two supported indices the block is
\[
 -\tfrac12(g_j+g_k)(\lambda_j+\lambda_k)|z-\bar w|^2
 -\tfrac12(g_j-g_k)(\lambda_j-\lambda_k)|z+\bar w|^2 .
\tag{4}
\]
Its physical tangent norm squared is
\[
 \tfrac12(\lambda_j+\lambda_k)^2|z-\bar w|^2
 +\tfrac12(\lambda_j-\lambda_k)^2|z+\bar w|^2 .
\]
Thus (3)–(4) are strictly negative whenever that physical tangent is nonzero, also when the amplitudes agree. If \(\lambda_i>0,\lambda_j=0\), the supported derivative contributes \(-g_i\lambda_i(|z|^2+|w|^2)\). The unsupported derivative contributes at most \(2g_j\lambda_i|z||w|\). The total is bounded above by \(-\lambda_i(g_i-g_j)(|z|^2+|w|^2)\), strictly negative by (3) on the nonzero physical tangent. A zero-zero pair has no physical tangent. All bounds are independent of the equality phases.

Every equality phase is stationary on the whole orbit: the diagonal phase term is maximizing and the first off-diagonal variation vanishes. At such a point the mixed phase/off-diagonal Hessian blocks vanish, since conjugation by the cyclic clock \(Z\) preserves \(F\), fixes every diagonal matrix and averages every off-diagonal tangent to zero. Consequently the orbit Hessian is strictly negative on the normal spaces to the phase subtori. These normal bounds are uniform on the compact equality set. In a sufficiently small normal tubular neighborhood in the smooth unitary orbit, the second derivative along every unit normal geodesic is bounded above by a strictly negative constant, by continuity and compactness. Integrating twice from the stationary equality set gives a lower bound for the deficit by a positive constant times squared normal geodesic distance. Frobenius distance to the equality set is at most the length of this geodesic. This proves (1).

## Exact phase strata at dimension seven

The equality phases can be computed from the finite support alone. For every \(S\subseteq\mathbb Z_7\), \(S\ne\varnothing\), form one integer row for \(q_{a,v}(j)-q_{a,v}(j_0)\) for each active \(j\), choosing one active \(j_0\) for each pair of shifts. Smith factors \(b_i>1\) give discrete cyclic factors \(\mathbb Z/b_i\mathbb Z\); the free torus dimension is \(|S|\) minus the row rank. The following dimensions include the common global phase.

| Support size | Number of supports | Torus dimension | Discrete factors |
|---:|---:|---:|:---|
| 1 | 7 | 1 | none |
| 2 | 21 | 2 | none |
| 3 | 35 | 3 | none |
| 4 | 21 | 3 | none |
| 4 | 14 | 4 | none |
| 5 | 21 | 2 | \(\mathbb Z/7\mathbb Z\) |
| 6 | 7 | 1 | \((\mathbb Z/7\mathbb Z)^2\) |
| 7 | 1 | 1 | \((\mathbb Z/7\mathbb Z)^2\) |

The two size-four classes are the affine orbits of \(\{0,1,2,3\}\) and \(\{0,1,2,4\}\), respectively. The accompanying [phase-strata program](reproduction/check.py), with [exact output](reproduction/checks.json), enumerates each of the 127 nonempty supports and checks invariant factors both by Smith reduction and via lattice generators and determinantal divisors. In this table only supports belonging to best placements for a particular spectrum inherit the strict transverse orbit conclusion; the diagonal phase equations themselves hold at any placement.

Busoni et al. formulate the global cyclic-Weyl problem. Liu–Cui and Sierant provide related qubit results, and Supplement D establishes strict transverse Hessian control for full-support placements and observes a phase zero mode at rank two. The result above identifies the complete local equality set and the quadratic normal bound also at rank-deficient placements. It leaves open the global comparison with distant nondiagonal matrices for general seven-dimensional spectra. [Busoni et al., Hypothesis 1](https://arxiv.org/html/2603.09155v2) [Liu–Cui](https://arxiv.org/html/2609.01993v2) [Sierant](https://arxiv.org/html/2609.13106v2) [Eisner–Tao, mixed Gowers inequality](https://arxiv.org/pdf/1012.3509)

---

# Supplement F. Near-flat one-outlier attainment

## Abstract

The cyclic-Weyl fourth moment is conjectured to attain its fixed-Schmidt-spectrum maximum in computational Schmidt bases for odd prime local dimension. We prove this assertion when one Schmidt coefficient differs from the other \(d-1\) equal coefficients and the spectrum is sufficiently close to flat. A symmetric polar decomposition removes the nearby unitary part. The leading orientation-dependent term of the resulting optimization is the single-qudit Weyl fourth moment, whose maximizers are stabilizer states. Control of the remainder at those states gives exact global attainment for small nonzero changes in either direction.

## 1. Statement

Let \(d\) be an odd prime. For a \(d\) by \(d\) complex amplitude matrix \(A\) with \(\|A\|_{\mathrm F}=1\), use the Weyl operators \(W_g\), \(g\in\mathbb F_d^2\), and put
\[
 F(A)=d^{-2}\sum_{g,h\in\mathbb F_d^2}
      |\operatorname{tr}(A^\dagger W_g A W_h^\dagger)|^4 .
 \tag{1}
\]
Vectorization identifies this with the cyclic-Weyl fourth moment of a normalized bipartite state. Changing transpose and phase conventions for the second system only relabels the sum. The Schmidt coefficients are the singular values of \(A\).

**Theorem.** For each odd prime \(d\) there is \(\epsilon_d>0\) such that, for every real \(t\) with \(0<|t|<\epsilon_d\), the maximum of \(F\) over matrices with singular values
\[
 \frac{1+t}{\sqrt{d+2t+t^2}},
 \qquad\frac1{\sqrt{d+2t+t^2}}\quad(d-1\text{ times})
 \tag{2}
\]
is attained at \(A=(I+t|0\rangle\langle0|)/\sqrt{d+2t+t^2}\). All maximizers are local Clifford images of that state, up to phase. This includes either sign of the distinguished perturbation and applies in dimension seven.

## 2. Stabilizer maxima and a local polar reduction

For any pure bipartite state the sum of squared Weyl expectations is \(d^2\), by Hilbert–Schmidt orthogonality. Since each expectation has modulus at most one, \(F\le1\). Equality means exactly \(d^2\) labels have expectations of modulus one. For every such label the state is a unitary eigenvector, by equality in Cauchy–Schwarz. These labels form a subgroup, and the Weyl commutation law shows it is isotropic. In prime dimension it is a two-dimensional subspace of \(\mathbb F_d^4\). After rephasing its operators to fix the state, the group average is a rank-one projector: it projects onto the common fixed space and has trace one from the Weyl traces. This gives precisely the bipartite stabilizer states, a finite set up to phase.

If the state is maximally entangled, neither subsystem alone has a nonidentity Weyl expectation. Both coordinate projections of its stabilizer subspace are therefore bijective, so the subspace is the graph of an antisymplectic map. A local symplectic coordinate change sends that graph to the one for vectorized \(I/\sqrt d\). In prime dimension the symplectic coordinate changes are realized by the Fourier transform and quadratic phase gates: their elementary shear and interchange matrices generate \({\rm SL}(2,\mathbb F_d)\). A local Weyl displaces the remaining stabilizer character, since the symplectic pairing is nondegenerate. Therefore every maximally entangled equality state is local-Clifford equivalent to \(I/\sqrt d\). Local Clifford conjugations preserve the Weyl sum (1).

There is strict negative curvature at a stabilizer state in every pure-state direction modulo phase. In fact, write a nearby normalized vector with aligned phase as \(\psi=\sqrt{1-\|\eta\|^2}\psi_0+\eta\), with \(\eta\perp\psi_0\). For a stabilizer operator \(S\) rephased to fix \(\psi_0\), the expectation is \(1-\|\eta\|^2+\langle\eta,S\eta\rangle\). The group average of \(\langle\eta,S\eta\rangle\) is zero. The fourth powers for the other labels are \(O(\|\eta\|^4)\) in total, since their expectations vanish at \(\psi_0\). It follows that
\[
 F(\psi)=1-4\|\eta\|^2+O(\|\eta\|^4).
 \tag{3}
\]

A normalized matrix \(A\) close to \(I/\sqrt d\) has a symmetric polar form \(A=e^{K/2}P e^{K/2}\) with \(P\) positive definite close to \(I/\sqrt d\) and \(K\) anti-Hermitian close to zero. Indeed if \(A=UQ\) is its left polar form, take \(e^K=U\) near the identity and \(P=U^{1/2}Q U^{-1/2}\). Subtract the scalar part of \(K\) by a global phase. The function \(K\mapsto F(e^{K/2}P e^{K/2})\) is even on this real linear space, since \(F(A^\dagger)=F(A)\) by a cyclic trace and relabeling in (1). Thus its derivative at zero vanishes for every \(P\). At \(P=I/\sqrt d\), (3) gives a negative definite Hessian in trace-zero \(K\), whose physical tangent is \(K/\sqrt d\). By continuity of the Hessian there is a joint neighborhood in \(K,P\) where it stays negative definite. Integrating derivatives along the segment from \(0\) to \(K\) proves that \(F(A)\le F(P)\), strictly unless \(K=0\) after the phase removal. The Hermitian \(P\) has the same singular values as \(A\).

For the spectra (2), compactness places every global maximizer inside one of the local-Clifford translates of this neighborhood when \(|t|\) is small. Otherwise a sequence \(t\to0\) would have global maximizers bounded away from all these neighborhoods. Their subsequential limit is maximally entangled and has \(F=1\), since the diagonal trial in the theorem tends to \(I/\sqrt d\) and has \(F\to1\). This contradicts the equality classification. It follows that to decide the small-\(t\) global maximum it suffices to optimize positive matrices with the prescribed spectrum. They have the form
\[
 P=\frac{I+t|\xi\rangle\langle\xi|}{\sqrt{d+2t+t^2}}\qquad(\|\xi\|=1).
 \tag{4}
\]

## 3. Orientation-dependent terms

Write \(R=|\xi\rangle\langle\xi|\), \(z_g=\langle\xi,W_g\xi\rangle\), and \(s_g=|z_g|^2\). The vector \(s\) obeys \(s_0=1\), \(0\le s_g\le1\), and \(\sum_g s_g=d\). For (4), multiply (1) by the positive normalization \(d^2(d+2t+t^2)^4\), and denote the resulting polynomial by \(\Psi_t(\xi)\).

On the diagonal \(h=g\), the term of \(\Psi_t\) is \((d+2t+t^2s_g)^4\). In its sum over \(g\), all coefficients through degree three are independent of \(\xi\), and the first nonconstant term is \(6d^2 t^4\sum_g s_g^2\), up to a scalar term independent of \(\xi\).

For \(g\ne h\), the amplitude inside the fourth power is
\[
 t\operatorname{tr}\bigl[R(W_gW_h^\dagger+W_h^\dagger W_g)\bigr]
     +t^2 z_g\overline{z_h}.
\]
Writing \(k=g-h\ne0\), the modulus of the linear coefficient is
\(|z_k|\,|1+\omega^{[g,h]}|\) with \(\omega=e^{2\pi i/d}\), where the sign convention for the symplectic form is immaterial. With \(k\) fixed, the map \(g\mapsto[g,g-k]\) is surjective onto \(\mathbb F_d\), with \(d\) points in each fiber. Since \(d\) is odd, the sums of \(\cos(2\pi j/d)\) and \(\cos(4\pi j/d)\) vanish. Hence \(\sum_g|1+\omega^{[g,g-k]}|^4=6d^2\). Summing the degree-four term over nonzero \(k\) gives \(6d^2 t^4\sum_{k\ne0}s_k^2\). Thus
\[
 \Psi_t(\xi)=C(t)+12d^2 t^4\sum_g s_g^2+t^5 R_t(\xi)
 \tag{5}
\]
for a polynomial \(C(t)\) independent of \(\xi\). The remainder functions are smooth on the space of one-dimensional rays, with uniformly bounded first and second derivatives for \(t\) in any fixed compact interval about zero. This follows directly by expanding finitely many fourth powers.

## 4. Strictness despite the higher terms

Let \(\mathcal S\) be the finite set of single-qudit stabilizer rays. Since \(\sum s_g=d\), one has \(\sum s_g^2\le d\) with equality exactly when every \(s_g\) is zero or one. Equality forces some nonzero \(g\) with \(s_g=1\), so \(\xi\) is an eigenvector of \(W_g\). Each nonzero Weyl has simple spectrum in prime dimension: its nonidentity powers have zero trace, which forces each of its \(d\) possible eigenvalues to occur exactly once. Its eigenvectors are stabilizer states. Conversely each stabilizer state attains equality.

There is a fixed \(c_d>0\) with
\[
 d-\sum_g s_g^2\ \ge c_d\,\operatorname{dist}(\xi,\mathcal S)^2 ,
 \tag{6}
\]
where distance is measured between rank-one projectors in Frobenius norm. To verify the local bound at a stabilizer ray, choose a nontrivial Weyl of which it is an eigenvector. In that eigenbasis let \(p_j\) be the weights of \(\xi\), and let \(p_0\) be its weight on the stabilizer eigenvector. If \(\omega_j\) are the distinct eigenvalues, then
\[
 1-|\textstyle\sum_jp_j\omega_j|^2
   =\sum_{j,k}p_jp_k(1-\operatorname{Re}(\omega_j\bar\omega_k))
   \ge c\,p_0(1-p_0)
\]
for a positive constant \(c\). Near the ray the corresponding \(s_g\) is at least \(1/2\), so \(s_g(1-s_g)\), one term of the deficit, controls \(1-p_0\), and hence its squared projector distance. Compactness supplies the bound away from the finite equality set.

Every coefficient of \(\Psi_t\) is invariant under conjugating \(R\) by a Weyl operator, since (1) is locally Clifford-invariant. At a stabilizer ray, a nontrivial stabilizing Weyl acts on the tangent space without fixed vectors: its eigenvalue on the ray is distinct from all eigenvalues on the orthogonal complement. Invariance therefore forces the derivative of each coefficient to vanish there. This also applies to the remainder in (5). Uniform second-derivative bounds, and compactness away from the stabilizer rays, give
\[
 |R_t(\xi)-R_t(\xi_*)|\le C_d\operatorname{dist}(\xi,\mathcal S)^2
\]
for a nearest stabilizer ray \(\xi_*\). Stabilizer states have the same \(\Psi_t\) value, because the single-qudit Clifford group acts transitively on them. In (5), the positive leading coefficient and (6) therefore outweigh the remainder uniformly for small nonzero \(t\). The maximizing \(\xi\) are exactly the stabilizer rays. Together with the strict polar reduction and the global compactness argument this proves the theorem.

## References and scope

Busoni, Gargalionis, Wallace and White formulate the full computational Schmidt-attainment hypothesis and derive values for low-dimensional Schmidt placements, with numerical optimization evidence. The result here concerns a one-parameter full-rank family in every odd prime dimension. Arbitrary nearby perturbations with several distinct singular values require optimizing a more general Weyl coefficient expression. General seven-dimensional spectra remain outside the theorem.

- G. Busoni, J. Gargalionis, E. N. V. Wallace and M. J. White, *Analytic formulae for non-local nonstabiliserness in bipartite systems of qutrits and ququints*, Hypothesis 1 and §IV. [Public author text](https://arxiv.org/html/2603.09155v2)
- L. Leone, S. F. E. Oliviero and A. Hamma, *Stabilizer Rényi Entropy*. [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.128.050402)
- D. Gross, *Hudson’s theorem for finite-dimensional quantum systems*, Clifford and phase-space formalism in odd dimension. [Journal of Mathematical Physics](https://doi.org/10.1063/1.2393152)

---

# References

- **[R1]** G. Busoni, J. Gargalionis, E. N. V. Wallace, M. J. White. *Analytic formulas for nonlocal nonstabiliserness in bipartite systems of qutrits and ququints*. Physical Review A 114,042414 (2026). DOI [10.1103/jh55-rmc6](https://doi.org/10.1103/jh55-rmc6); [arXiv:2603.09155v2](https://arxiv.org/html/2603.09155v2). The original fixed target and Fourier formula.
- **[R2]** L.-Y.-N. Liu and J. Cui. *Entanglement, anti-flatness, and nonlocal nonstabilizerness: a unified perspective from entanglement spectrum*. [arXiv:2609.01993v2](https://arxiv.org/html/2609.01993v2). Qubit Gram reduction and local-optimality antecedents; no formal journal publication asserted.
- **[R3]** P. Sierant. *Spectral geometry of nonlocal stabilizer entropy*. [arXiv:2609.13106v2](https://arxiv.org/html/2609.13106v2). Qubit dyadic-staircase and low-rank global results, including the one-exception family; no formal journal publication asserted.
- **[R4]** D. Gross. *Hudson's theorem for finite-dimensional quantum systems*. Journal of Mathematical Physics 47,122107 (2006). DOI [10.1063/1.2393152](https://doi.org/10.1063/1.2393152); [author version](https://arxiv.org/abs/quant-ph/0602001). Stabilizer, affine-support and quadratic-phase structure.
- **[R5]** T. Eisner and T. Tao. *Large values of the Gowers–Host–Kra seminorms*. [arXiv:1012.3509v2](https://arxiv.org/abs/1012.3509). Mixed Gowers, slicing and extremizer antecedents; see Lemma10.3.
- **[R6]** T. Tao and J. Teräväinen. *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*. Journal of the European Mathematical Society 27 (2025),1321–1384. DOI [10.4171/JEMS/1404](https://doi.org/10.4171/JEMS/1404); [official full text](https://ems.press/content/serial-article-files/50199). Lemma4.1 is a direct finite-group slicing antecedent.
- **[R7]** L. Leone, S. F. E. Oliviero and A. Hamma. *Stabilizer Rényi Entropy*. Physical Review Letters 128,050402 (2022). DOI [10.1103/PhysRevLett.128.050402](https://doi.org/10.1103/PhysRevLett.128.050402); [author version](https://arxiv.org/html/2106.12587v5). Introduction of stabilizer Rényi entropy.
- **[R8]** Li, Yue and Tang. Cryptography and Communications 14 (2022),653–662. DOI [10.1007/s12095-021-00544-5](https://doi.org/10.1007/s12095-021-00544-5). Second-order zero-differential spectra of the inverse function; metadata/abstract inspected, full text unavailable for the present comparison.
- **[R9]** Jeong, Koo and Kwon. [arXiv:2405.16784v2](https://arxiv.org/pdf/2405.16784). Accessible nearby inverse-function differential-spectrum definitions and table; the statistic differs from the graph-cube second moment used here.

- **[R10]** P. Sierant. *Exact quantification of nonlocal magic*. [arXiv:2608.28563v2](https://arxiv.org/html/2608.28563v2). Prior qubit operational connection and prime-qudit stabilizer-fidelity formula; the models and the dimension dependence are distinguished in Part VI.
- **[R11]** E. Zanoni, T. Theurer and G. Gour. *Complete Characterization of Entanglement Embezzlement*. Quantum 8, 1368 (2024). DOI [10.22331/q-2024-06-13-1368](https://doi.org/10.22331/q-2024-06-13-1368); [author text](https://arxiv.org/html/2303.17749v3). Conversion distances and universal LOCC embezzlement criteria.
- **[R12]** Shen, Yin and Zhang. *Magic Is in the Eye of the Measure*. [arXiv:2611.08586](https://arxiv.org/abs/2611.08586). Official abstract only was available for the comparison; no claim about inaccessible full-text results is made.
