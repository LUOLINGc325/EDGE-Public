# Contention resolution under limited independence: representable matroids, exact information values, and learning

## Abstract

We study offline contention resolution when activation indicators have limited independence and the selection rule may know only their marginals. For every finite real- or complex-representable matroid and every marginal vector \(x\) in its independence polytope, we construct one monotone feasible kernel, independent of the joint activation law, that guarantees

\[
\Pr(i\text{ selected})\ge \frac{x_i}{2-x_i}
\]

simultaneously for every law with those marginals and pairwise nonpositive correlations. In particular, the exact universal balance over real- or complex-representable matroids under pairwise independence is \(1/2\), both with full knowledge of the law and with marginal information alone. The proof combines radial isotropic normalization with determinant-weighted sampling on each realized active set; a finite compactness argument gives one common kernel at boundary marginal vectors.

For uniform capacity \(k\), we give exact values in three information regimes. The full-law optimum under either pairwise or three-wise independence is \(c_k=1-[k+b(b+1)]/[2k(2b+1)]\), where \(b=\lceil\sqrt{k}\rceil-1\). For pairwise independence we also prove a sharp quadratic marginal refinement. Under pairwise independence and marginal information alone, the optimum is \(\beta_k=1-k/(4k-2)\). Under three-wise independence and the same information restriction, the optimum is \(\alpha_k=1-L_k\), where \(L_k\) is an explicit rational linear program on \(2k\) count values. We prove \(\alpha_k>\beta_k\) exactly for \(k\ge4\), and \(\alpha_k=1-1/(2\sqrt{k})+O(k^{-1})\). Matching upper bounds use actual finite three-wise-independent laws sharing the entire marginal vector.

For a finite hidden-label family of pairwise-independent laws, we determine the exact minimax balance after every number of whole-set training samples. The high-rank sparse-sampling limit is \(\min\{1,5/4-e^{-c}/2\}\), with \(c=Nk/n\) in an explicitly ordered limit. A general two-orbit reduction and a finite binomial-moment computation give an implementable optimal learner. Exact local constants transfer to capacitated compatibility networks, while an explicit laminar instance prevents a lossless transfer to arbitrary nested capacities. All results concern feasible kernels on finite sets; no online guarantee or polynomial-time implementation of the general boundary normalization is asserted.

## 1. Models, notation, and quantifier order

Let \(E\) be a finite labeled ground set and let \(\mathcal F\subseteq2^E\) be a downward-closed family of feasible sets. An activation law \(D\) is a probability distribution on \(2^E\), with marginal vector \(x_i=\Pr_D(i\in R)\). An offline rule is a stochastic kernel \(K(I\mid R)\) supported on feasible subsets \(I\subseteq R\). Its randomness is internal and independent of the activation experiment. A balance \(c\) means \(\Pr_{D,K}(i\in I)\ge cx_i\) for every coordinate, including those of zero marginal probability. Uniform capacity \(k\) means \(\mathcal F=\{I:|I|\le k\}\) and \(\sum_i x_i\le k\). A matroid is represented over a field when its independent sets are exactly the linearly independent subsets of a supplied finite vector configuration over that field.

Pairwise independence means \(\Pr(i,j\in R)=x_ix_j\) for distinct coordinates. More generally, \(r\)-wise independence means that every subfamily of at most \(r\) binary indicators has its product distribution. Matching all-active probabilities for every such subfamily implies all binary-cell identities by inclusion-exclusion. Pairwise nonpositive correlation is the weaker condition \(\Pr(i,j\in R)\le x_ix_j\).

In the **known-law model**, the quantifiers are \(\forall D\,\exists K_D\). In the **marginal-only model**, they are \(\forall x\,\exists K_x\,\forall D\) compatible with \(x\). In the **learning model**, the rule additionally observes \(N\) iid complete activation sets from one fixed unknown law, then an independent test set from that same law. Unless stated otherwise, a learning guarantee averages over training, testing, and internal randomness. It does not assert that a high-probability event of training samples yields a uniformly good conditional kernel.

The general matroid theorem uses a real or complex representation. It does not assert the same result over arbitrary finite fields. The uniform information theorems and their learning experiments use only the capacity constraint. Numerical or exact finite checks accompany the proofs as error detection; they do not establish statements quantified over all finite ground sets.

## 2. Results and their relationship

The represented-matroid result supplies a structural guarantee across an entire representation class. The uniform results then resolve the more refined dependence on rank and information inside a special class. The three-wise marginal-only theorem and the sampling theorem describe two different ways of reducing the cost of unknown dependence: strengthening the activation assumption, and observing repeated whole sets.

| Result | Feasibility and information | Exact conclusion | Proof location |
|---|---|---|---|
| RC.1–RC.2 | Real/complex matroid; one marginal-only kernel; pairwise nonpositive correlation | Coordinate guarantee \(x_i/(2-x_i)\); sharp universal PI constant \(1/2\) | Part I |
| T1–T2 | Uniform capacity; known pairwise-independent law | \(c_kx_i+t_kx_i^2\), sharp \(c_k\) and \(t_k\) | Part II |
| T3 | Uniform capacity; known three-wise-independent law | Same universal constant \(c_k\) | Part III |
| T4 | Uniform capacity; one kernel for every PI law with the same marginals | \(\beta_kx_i+x_i^2/(4k-2)\), sharp intercept and slope | Part IV |
| T5 | Same-marginal PI family; iid whole-set samples | Quantitative finite-sample impossibility | Part V |
| A1–A2 | Uniform capacity; one kernel for every three-wise law with the same marginals | Exact finite LP value \(\alpha_k\); strict improvement for \(k\ge4\) | Part VI |
| Theorems 1–4 and Corollary 5 of Part VII | Known hidden-label family; unknown label | Exact finite-sample all-coordinate minimax and its scaling limit | Part VII |
| ST.2–ST.5 | Capacitated compatibility networks and nested capacities | Exact class constants from local profiles; finite laminar obstruction | Part VIII |
| Demand-learning theorem | Arbitrary uniform activation law; feasible demand and known marginals | Explicit priority-mixture learner; training-average approximation | Part IX |

Here \(t_k=1/[2(2b+1)]\), \(b^2< k\le(b+1)^2\). The theorem labels T1–T5 identify the results summarized in this table. Equation numbers are local to each named part; references within a part use its local equation numbers. Appendix A gives a second finite-policy proof of the operational selection bridge. Appendix B records the simultaneous-capacity intersection guarantee, which differs from routing a request to one of several alternative resources.

For clarity, the principal exact information comparison is

| Uniform capacity, all finite marginal vectors | Pairwise independent | Three-wise independent |
|---|---|---|
| Full joint law available | \(c_k\) | \(c_k\) |
| Only marginals available, one common kernel | \(\beta_k\) | \(\alpha_k\) |

Thus strengthening pairwise to three-wise independence leaves the universal full-law constant unchanged but changes the marginal-only asymptotic loss from a nonzero constant to order \(k^{-1/2}\). For unrestricted PI laws the exact optimal sample complexity is not determined here. The sharp positive learning theorem in Part VII is confined to its explicitly specified finite family; its upper obstruction also applies to a learner required to handle every PI law.

## 3. Prior work and precise contribution boundaries

Gupta, Hu, Kehne and Levin [G] prove PI contention-resolution guarantees for uniform, laminar, graphic, cographic, transversal and regular matroids. Their uniform offline guarantee is \(1-O(k^{-1/3})\); their paper also proves online results and studies rank-one higher independence. Our all-rank exact uniform values refine that offline guarantee. Theorem RC.1 extends constant offline PI selectability to every real- or complex-representable matroid, using one kernel for all compatible activation laws. This theorem does not inherit the online guarantees of [G].

Dughmi, Kalayci and Patel [DKP] prove vanishing general-matroid PI guarantees by constructions on full linear matroids over finite fields, and obtain positive results using a partition property. Their finite-field obstruction is essential when interpreting the scope of RC.1: a real or complex representation is a substantive hypothesis. We do not describe RC.1 as a solution of an explicitly numbered real-representability conjecture in [DKP], nor as a general-matroid theorem.

The closest recent structural construction is Aminian, Niazadeh and Nuti [ANN, version 3, Section 2 and Theorem 10.4]. They use prescribed-marginal tilted Rayleigh and determinantal base measures to obtain a \(1/2\)-selectable stationary online scheme for weakly Rayleigh matroids, including all complex-representable matroids. Their activation model is a product distribution. In RC.1 the activation law can have arbitrary higher-order dependence subject only to pairwise nonpositive correlations; determinant sampling is applied to the realized active restriction. The conditional reciprocal estimate in RC.7–RC.9 is the step that makes this weaker activation hypothesis sufficient. The online and offline conclusions are different, and neither theorem is claimed to subsume the other.

Radial isotropic position is classical. Barthe [B] established the underlying geometric criterion, and Franks [FR, Section 10.3, Theorem 10.10] states the corresponding real/complex vector formulation, with exact normalization at relative-interior base points and approximate normalization at general base points. The finite exponential-family proof in Part I is included to handle lower-dimensional base polytopes and complex vectors without importing unstated hypotheses. Cauchy–Binet, determinant marginals, and the isotropic normalization itself are background ingredients, not separate novelty claims.

Dughmi [D] gives the expected-rank characterization behind the operational bridge and prior-independent and finite-sample obstructions. Discrete moment methods, including extremal stop-loss laws, are also established: see Courtois and Denuit [CD] and Ramachandra [R]. The connection between limited independence and finite moment constraints is standard. The specific contribution in Part VI is the exact reciprocal-loss cutoff, the all-capacity heterogeneous guarantee, and the finite same-marginal planting argument that proves an upper bound against every common kernel. Gravin and Wang [GW] already show a two-to-three-wise robustness transition in Bayesian mechanism design; the transition here is for per-coordinate offline contention and its exact minimax value.

Learning contention-resolution schemes is not new. Chekuri, Vondrak and Zenklusen [CVZ] establish sampling and optimization machinery for CRS construction; Bansal and Cohen [BC] study correlated rank-one allocation and additive learning guarantees. Feldman, Svensson and Zenklusen [FSZ] and Dughmi, Livanos and Nuti [DLN] study sample-based online selection in product activation models with unknown marginals. Our learning experiment has known marginals and unknown dependence in whole-set samples. Part VII calculates the exact finite-family minimax by a two-orbit posterior reduction and binomial-moment diagonalization; Part IX is explicitly a consequence of the classical multiplicative-weights method [AHK]. Its logarithmic sample gap for all PI laws remains open.

Independent routing for transversal constraints and local-intersection arguments for laminar constraints already appear in [G, Sections 6 and 4]. Part VIII transfers the exact information-dependent uniform constants through that routing construction and supplies an actual finite counterexample to a stronger lossless nested-capacity claim. It does not count the routing or union-bound technique as a new decomposition theorem. These comparisons identify the verified near neighbors; they do not certify universal priority beyond the literature examined.

# Part I. A sharp one-half theorem for real and complex vector matroids

## 1. Statement and scope

Let \(M=(E,\mathcal I)\) be a finite matroid represented by vectors \((v_i)_{i\in E}\) over \(\mathbb R\) or \(\mathbb C\). Write

\[
 P(M)=\operatorname{conv}\{\mathbf1_I:I\in\mathcal I\}.
\]

An offline contention-resolution kernel takes an active set \(R\subseteq E\) and returns an independent set \(I\subseteq R\). The algorithm may use independent internal randomness.

**Theorem RC.1 (distribution-oblivious vector-matroid CRS).** For every \(x\in P(M)\) there is one kernel \(K_{M,v,x}\), depending only on \(x\) and the representation, with the following simultaneous guarantee. For every law of \(R\) satisfying

\[
 \Pr(i\in R)=x_i,\qquad
 \Pr(i,j\in R)\le x_ix_j \quad(i\ne j),
\]

its output obeys

\[
 \boxed{\Pr(i\in I)\ge\frac{x_i}{2-x_i}\qquad(i\in E).}
\tag{RC.1}
\]

In particular, pairwise independent activations admit a \(1/2\)-balanced marginal-only offline CRS. The output can always have size \(r_M(R)\). The kernel is monotone in the standard coordinate sense: if \(i\in S\subseteq T\), its probability of including \(i\) on input \(S\) is at least its probability of including \(i\) on input \(T\).

**Theorem RC.2 (sharp universal class constant).** The supremal universal balance over all finite real-representable matroids, all \(x\in P(M)\), and all pairwise independent activation laws is exactly \(1/2\). The same holds for complex-representable matroids. This assertion is valid both when the law is known and when only its marginals are known.

The nonlinear coordinate improvement in (RC.1) is a guarantee; its pointwise optimality is not asserted. Neither theorem concerns representability over arbitrary finite fields. In particular, the finite-field examples of Dughmi--Kalayci--Patel do not contradict this statement.

The proof uses elementary linear algebra, finite-dimensional compactness, and matroid basis extension. Radial isotropic normalization [B, FR] and determinant-weighted sampling [LY] are classical. Their combination with the conditional reciprocal estimate below gives the guarantee for arbitrary pairwise nonpositively correlated input laws.

## 2. A finite proof of radial isotropic normalization

This section handles disconnected matroids, coloops, and lower-dimensional base polytopes without a full-dimensionality assumption.

Remove loops, whose activation marginals are necessarily zero. Restrict the ambient vector space to the span of the remaining vectors, identify it with \(\mathbb F^r\), where \(\mathbb F\in\{\mathbb R,\mathbb C\}\), and let \(V\) have columns \(v_i\). Every remaining vector is nonzero. If \(r=0\), the desired kernel returns the empty set, so assume \(r>0\).

Let \(\mathcal B\) be the set of bases and

\[
 B(M)=\operatorname{conv}\{\mathbf1_B:B\in\mathcal B\}.
\]

**Lemma RC.3 (radial isotropy at a relative-interior base point).** If \(y\in\operatorname{relint} B(M)\), there is an invertible linear map \(T\) such that the unit vectors

\[
 u_i=\frac{Tv_i}{\|Tv_i\|}
\]

satisfy

\[
 \sum_i y_i u_i u_i^*=I_r.
\tag{RC.2}
\]

Here \(^*\) means transpose over \(\mathbb R\) and conjugate transpose over \(\mathbb C\).

**Proof.** For \(B\in\mathcal B\), put \(a_B=|\det V_B|^2>0\). Define

\[
 L=\operatorname{span}\{\mathbf1_B-\mathbf1_C:B,C\in\mathcal B\},
\]

the direction space of the affine hull of the base polytope. Consider the continuous, differentiable convex function

\[
 F(t)=\log\!\sum_{B\in\mathcal B}a_Be^{\langle t,\mathbf1_B\rangle}
       -\langle t,y\rangle\qquad(t\in L).
\tag{RC.3}
\]

If \(L\ne\{0\}\), relative interior gives a number \(\delta>0\) such that \(y+\delta h\in B(M)\) for every \(h\in L\) of norm one. Consequently

\[
 \max_B\langle h,\mathbf1_B-y\rangle\ge\delta.
\]

With \(a_{\min}=\min_B a_B>0\), this implies

\[
 F(t)\ge\log a_{\min}+\delta\|t\| \quad(t\in L).
\]

Thus \(F\) is coercive on \(L\) and attains a minimum \(t^*\). Its ambient gradient is the difference between a convex combination of base indicators and \(y\), and therefore belongs to \(L\). The first-order optimality condition on \(L\) forces that gradient to be zero. The same conclusion holds when \(L=\{0\}\), since all base indicators then coincide with \(y\).

Write \(w_i=e^{t_i^*}>0\) and

\[
 H=\sum_i w_i v_i v_i^*.
\]

The vectors span, so \(H\) is positive definite. By the real or complex Cauchy--Binet formula,

\[
 \det H=\sum_{B\in\mathcal B}|\det V_B|^2\prod_{i\in B}w_i.
\]

Differentiating its logarithm with respect to \(t_i\), the zero-gradient condition is

\[
 y_i=w_i v_i^*H^{-1}v_i.
\tag{RC.4}
\]

Set \(T=H^{-1/2}\). Since \(v_i\ne0\), \(\|Tv_i\|>0\). Equation (RC.4) gives

\[
 y_i u_i u_i^*
 =w_iH^{-1/2}v_iv_i^*H^{-1/2}.
\]

Summing yields (RC.2). No connectedness or dimension assumption beyond restriction to the span was used. In particular, a coloop has \(y_i=1\), and is handled by the same identities. \(\square\)

**Lemma RC.4 (normalization for arbitrary independent-set marginals).** For every \(x\in P(M)\) and every \(0<\varepsilon<1\), there are unit vectors \((u_i^\varepsilon)\) representing the same matroid as \((v_i)\) and satisfying

\[
 W_\varepsilon:=\sum_i x_i u_i^\varepsilon(u_i^\varepsilon)^*
      \preceq \frac{1}{1-\varepsilon}I_r.
\tag{RC.5}
\]

**Proof.** Express \(x\) as a convex combination of independent-set indicators. Extend each independent set in this expression to a basis and take the same convex combination. The resulting \(b\in B(M)\) satisfies \(b\ge x\) coordinatewise.

Choose \(b^\circ\in\operatorname{relint} B(M)\), for example the uniform average of all base indicators. This average is in relative interior: if a supporting linear functional attains its maximum at a positive average of every vertex, it attains its maximum at every vertex, so the supporting face is the whole polytope. Let

\[
 y^\varepsilon=(1-\varepsilon)b+\varepsilon b^\circ.
\]

It lies in relative interior and satisfies \(y_i^\varepsilon\ge(1-\varepsilon)x_i\). Apply Lemma RC.3. Because each \(u_i^\varepsilon(u_i^\varepsilon)^*\) is positive semidefinite,

\[
 \sum_i x_i u_i^\varepsilon(u_i^\varepsilon)^*
 \preceq\frac1{1-\varepsilon}
       \sum_i y_i^\varepsilon u_i^\varepsilon(u_i^\varepsilon)^*
 =\frac1{1-\varepsilon}I_r.
\]

An invertible common linear transformation followed by nonzero column rescaling preserves every linear dependence, so the vectors represent exactly the original matroid. \(\square\)

## 3. A distribution-oblivious volume-basis kernel

Fix any unit-vector representation \((u_i)\), and for \(R\subseteq E\) let

\[
 M_R=\sum_{j\in R}u_ju_j^*,\qquad q_R=\operatorname{rank}M_R.
\]

If \(q_R=0\), return the empty set. Otherwise, among all sets \(B\subseteq R\) of size \(q_R\), choose \(B\) with probabilities proportional to

\[
 \det(U_B^*U_B).
\tag{RC.6}
\]

A set receives positive probability exactly when it is a basis of the span of the active vectors. This is a valid feasible kernel and always selects \(q_R=r_M(R)\) elements. We call it volume-basis sampling only to name this explicit determinant distribution; no external sampling theorem is required.

**Lemma RC.5 (inclusion probability and reciprocal lower bound).** For \(i\in R\), the kernel (RC.6) includes \(i\) with probability

\[
 \ell_i(R)=u_i^*M_R^+u_i
       \ge\frac1{u_i^*M_Ru_i}
       =\frac1{1+\sum_{j\in R\setminus\{i\}}|u_i^*u_j|^2}.
\tag{RC.7}
\]

**Proof.** Choose an orthonormal basis of the range of \(M_R\), and write \(a_j\in\mathbb F^{q_R}\) for the coordinates of \(u_j\) in that basis. Set \(A=\sum_{j\in R}a_ja_j^*\), which is positive definite. Cauchy--Binet gives the normalizing constant

\[
 \det A=\sum_{\substack{B\subseteq R\\|B|=q_R}}|\det(a_j)_{j\in B}|^2
       =\sum_{\substack{B\subseteq R\\|B|=q_R}}\det(U_B^*U_B).
\]

Multiply the summand \(a_i a_i^*\) in \(A\) by a scalar \(z\) and differentiate the determinant at \(z=1\). On the Cauchy--Binet side this sums the weights of exactly those bases containing \(i\); on the matrix side it equals \(\det(A)a_i^*A^{-1}a_i\). Dividing by the normalizer proves

\[
 \ell_i(R)=a_i^*A^{-1}a_i=u_i^*M_R^+u_i.
\]

Because \(u_i\) belongs to the range of \(M_R\), and has norm one, Cauchy--Schwarz on that range gives

\[
 1=|\langle M_R^{1/2}u_i,M_R^{+1/2}u_i\rangle|^2
  \le(u_i^*M_Ru_i)(u_i^*M_R^+u_i).
\]

Finally \(\|u_i\|^4=1\), which isolates the \(j=i\) term in the denominator. \(\square\)

**Lemma RC.6 (monotonicity of the kernel).** For \(i\in S\subseteq T\), \(\ell_i(S)\ge\ell_i(T)\).

**Proof.** For a positive semidefinite matrix \(A\) and a vector \(u\) in its range,

\[
 u^*A^+u=\sup_{z\in\mathbb F^r}
       \{2\operatorname{Re}(u^*z)-z^*Az\}.
\]

This identity follows by completing the square on the range of \(A\); components in its null space contribute zero. Since \(M_T\succeq M_S\), the expression inside this supremum is pointwise no larger for \(T\) than for \(S\). The claim follows. \(\square\)

## 4. Proof of the universal theorem

Use Lemma RC.4 to select the vectors \(u_i^\varepsilon\) and apply the corresponding volume-basis kernel \(K_\varepsilon\). This choice uses \(M,v,x,\varepsilon\), and does not use the activation law.

For \(x_i>0\), pairwise nonpositive correlation gives

\[
 \mathbb E[\mathbf1_{\{j\in R\}}\mid i\in R]
 =\frac{\Pr(i,j\in R)}{x_i}\le x_j\qquad(j\ne i).
\]

Consequently, writing \(u_i=u_i^\varepsilon\),

\[
\begin{aligned}
 \mathbb E[u_i^*M_Ru_i\mid i\in R]
 &\le1+\sum_{j\ne i}x_j|u_i^*u_j|^2\\
 &=1-x_i+u_i^*W_\varepsilon u_i\\
 &\le1-x_i+\frac1{1-\varepsilon}.
\end{aligned}
\tag{RC.8}
\]

The reciprocal function is convex on positive numbers. Lemma RC.5 and Jensen's inequality therefore imply

\[
 \Pr_{K_\varepsilon}(i\in I\mid i\in R)
 \ge\mathbb E\!\left[\frac1{u_i^*M_Ru_i}\middle|i\in R\right]
 \ge\frac1{1-x_i+(1-\varepsilon)^{-1}}.
\tag{RC.9}
\]

The same unconditional assertion is trivial when \(x_i=0\).

To obtain an exact kernel at the boundary, take any sequence \(\varepsilon_m\downarrow0\). For each of the finitely many active sets \(R\), the distribution of the output of \(K_{\varepsilon_m}\) lies in the probability simplex over the bases of \(M|R\). The finite product of these simplices is compact. Hence one subsequence of the *whole collection of kernel probabilities* converges to a kernel \(K\). Every output in its support remains a basis of \(M|R\).

For each activation law \(D\), each coordinate's unconditional inclusion probability is a finite linear combination of these kernel probabilities. It therefore converges. Equation (RC.9) holds for every compatible law \(D\), with the same \(K_{\varepsilon_m}\), and passing to the limit yields

\[
 \Pr_{D,K}(i\in I)\ge\frac{x_i}{2-x_i}.
\]

The chosen subsequence and its limit depended only on the original sequence of kernels, hence only on the representation and \(x\). No law-dependent choice and no uncountable diagonal argument are involved. The monotonicity inequalities from Lemma RC.6 are closed, finite linear inequalities in the kernel probabilities, so they also survive the limit. This proves Theorem RC.1, including its stated monotonicity. \(\square\)

This monotonicity is not being used to infer any submodular rounding conclusion under dependent activation; such a conclusion would require its own argument.

## 5. Sharpness of the universal balance

For each \(n\ge2\), take the rank-one uniform matroid on \(n\) elements, represented over \(\mathbb R\) by \(n\) copies of the nonzero vector \(1\), and set \(x_i=1/n\). Define the following exchangeable activation law:

\[
 \Pr(|R|=2)=\frac{n-1}{2n},\qquad
 \Pr(|R|=1)=\frac1n,\qquad
 \Pr(|R|=0)=\frac{n-1}{2n},
\tag{RC.10}
\]

and conditionally on its size choose a uniform subset. Its count has

\[
 \mathbb E|R|=1,\qquad
 \mathbb E[|R|(|R|-1)]=\frac{n-1}{n}.
\]

Thus every marginal equals \(1/n\), and for distinct \(i,j\),

\[
 \Pr(i,j\in R)=\frac{(n-1)/n}{n(n-1)}=\frac1{n^2}=x_ix_j.
\]

Bernoulli marginals and pair inclusion determine all four cells of each pair, so this is pairwise independence, not merely a matching covariance statement.

Any feasible output has at most one member and is empty when \(R\) is empty. Hence

\[
 \mathbb E|I|\le\Pr(R\ne\varnothing)=\frac{n+1}{2n}.
\]

A \(c\)-balanced output would have \(\mathbb E|I|\ge c\sum_i x_i=c\). Letting \(n\to\infty\) proves that no uniform \(c>1/2\) is possible, even with full knowledge of this joint law. Theorem RC.1 gives the matching \(1/2\). Real representations are also complex representations, so the same lower and upper bounds apply to both classes. This proves Theorem RC.2. \(\square\)

## 6. Useful explicit form and algorithmic limits

The proof also yields a directly checkable spectral certificate. If a unit-vector representation satisfies

\[
 \sum_i x_i u_i u_i^*\preceq\rho I,
\]

then its volume-basis kernel guarantees

\[
 \Pr(i\in I)\ge\frac{x_i}{1+\rho-x_i}
\tag{RC.11}
\]

for every law with the displayed marginals and pairwise nonpositive correlations. The certificate and the kernel are both distribution-oblivious. The denominator is positive whenever \(x_i>0\), since the spectral inequality implies \(\rho\ge x_i\).

For general boundary points, any fixed \(\varepsilon>0\) in the proof produces an explicit finite description through a convex minimizer and determinant weights, with the quantitative guarantee (RC.9). For example its universal conditional balance is at least

\[
 \frac{1-\varepsilon}{2-\varepsilon}.
\]

At a relative-interior base point one can take \(\varepsilon=0\) directly. An independent-set vector dominated by a relative-interior base point also permits exact \(\rho=1\) without a limiting argument.

No polynomial bit-complexity bound is claimed here. The enumeration of all bases used to prove existence can be exponential, the normalization can become ill-conditioned near boundary faces, and the compactness proof of an exact boundary kernel is nonconstructive. Approximate normalization and efficient determinant sampling are separate algorithmic questions. The theorem is an information-model and existence result with an explicit interior kernel.

# Part II. The known-law frontier and its construction

## 1. Parameters and statements

Fix an integer rank k >= 1. Let b be the unique nonnegative integer with

    b^2 < k <= (b+1)^2.

Thus b = ceil(sqrt(k))-1. Set

    t_k = 1 / [2(2b+1)],
    delta_k = [k+b(b+1)] / [2k(2b+1)],
    c_k = 1-delta_k.

The alternative b=floor(sqrt(k)) gives the same c_k at square k, but gives a smaller t_k there. The lower adjacent interval is needed for the best affine marginal correction. In particular k=1 has b=0, c_1=t_1=1/2.

Let E be a finite ground set and D a known probability distribution on its subsets. Write x_i=P(i in R), and suppose sum_i x_i <= k and the indicators are pairwise independent. Then an offline randomized rule can satisfy simultaneously

    pi_D(R) subset R, |pi_D(R)| <= k,
    P(i in pi_D(R)) >= c_k*x_i + t_k*x_i^2   for every i in E.       (1)

The statement also holds under the weaker assumption

    P(i,j in R) <= x_i*x_j for all distinct i,j,                  (2)

because that is the only dependence inequality used. This is pairwise nonpositive covariance, not an assumption of full negative association.

The intercept c_k is the largest universal balance constant. With this intercept fixed, t_k is the largest universal coefficient in a guarantee of the form (1). Both sharpness claims have finite pairwise-independent witness families below.

## 2. The scalar moment lemma

Let S be a finitely supported nonnegative integer-valued random variable. Write

    mu = E S,  q >= 0,  v = E (S-mu)^2.

Suppose 0 <= mu <= k and v <= mu-q. Then

    E (S-k)_+ <= delta_k*mu - t_k*q,                            (3)

or, equivalently,

    E min(S,k) >= c_k*mu + t_k*q.                              (4)

The finite-support assumption is sufficient for the application and avoids any integrability issue. Only the finite-support formulation is used or asserted here.

### 2.1 The lattice majorant (valid also when b=0)

For every integer z,

    z_+ <= (z+b)(z+b+1) / [2(2b+1)].                        (5)

If z<=0, the right side is nonnegative because the product of consecutive integers is nonnegative. If z>=0, the difference between the numerator and 2(2b+1)z is (z-b)(z-b-1), again a product of consecutive integers. Equality occurs at z in {-b-1,-b,b,b+1}, with repeated points merged when b=0.

### 2.2 A unified two-regime proof

The proof includes k=1 without a separate argument.

Write

    d = k-mu >= 0,
    V = mu-q >= v >= 0,
    h = 2b+1 > 0,
    A = b(b+1)/k,
    t = 1/(2h).

The desired upper bound is t*(V+A*mu). We have A<=b< h/2. Indeed it is trivial if b=0; otherwise the integer inequality b^2< k gives k>=b^2+1>=b+1.

**Near-capacity regime d<=h/2.** Taking the expectation in (5), with z=S-k, gives

    E(S-k)_+ <= t*[v+d^2-h*d+b(b+1)]
                <= t*[V+d^2-h*d+b(b+1)].

Since mu=k-d, the difference between the last bracket and V+A*mu is exactly

    d^2-h*d+b(b+1)-A*(k-d) = d*(d-h+A).

This is nonpositive: d>=0, d<=h/2 and A<=h/2. Thus the target bound holds.

**Below-capacity regime d>=h/2.** Here d>0. For every real s,

    4d(s-k)_+ <= (s-mu)^2.                                 (6)

For s<=k this is square nonnegativity. For s>=k, subtracting the left side gives (s-k-d)^2. Taking expectations and using d>=h/2 gives

    E(S-k)_+ <= v/(4d) <= V/(4d)
                <= V/(2h) = t*V <= t*(V+A*mu).

This completes (3). No division by mu, no nonzero-marginal hypothesis and no limiting argument enter the upper bound. In particular mu=0 and k=1 are included.

## 3. Heterogeneous Bernoulli counts

For A subset E put S_A=|R intersection A|, mu_A=sum_{i in A} x_i and q_A=sum_{i in A} x_i^2. Pairwise independence gives the exact identity

    Var(S_A) = mu_A - q_A.

Under (2) it gives the inequality Var(S_A)<=mu_A-q_A. Since mu_A<=k, the scalar lemma proves

    E min(|R intersection A|,k)
      >= sum_{i in A} [c_k*x_i+t_k*x_i^2]                    (11)

for EVERY A, including the empty set and subsets consisting entirely of zero-marginal elements. This is the required all-subsets statement, not just a bound for the whole ground set.

Notice that delta_k>=t_k, so c_k+t_k*x_i<=1 whenever 0<=x_i<=1. Thus the proposed elementwise demand never exceeds its availability.

## 4. Operational bridge by a finite flow network

This section gives a self-contained specialization of the established rank characterization (Dughmi, ICALP 2020, Theorem 3.6). It is not claimed as a new general duality theorem.

The parameters obey 0< t_k and 1/2≤c_k≤1: writing B=b(b+1), the bound B/k≤b gives delta_k≤(b+1)/(2(2b+1))≤1/2. Thus every demand is nonnegative.

Enumerate the positive-probability outcomes as R_1,...,R_m with masses p_j. Put d_i=c_k*x_i+t_k*x_i^2. Construct a network with source s, an element node for each i, an outcome node for each j, and sink z:

- s -> i has capacity d_i;
- i -> j exists when i in R_j and has capacity p_j;
- j -> z has capacity k*p_j.

Fix the elements A placed on the source side of a cut. Each outcome node can independently be placed on whichever side is cheaper; its minimum contribution is p_j*min(k,|R_j intersection A|). Hence the minimum cut with this element set is

    sum_{i not in A} d_i + sum_j p_j min(k,|R_j intersection A|).

By (11), every cut is at least sum_i d_i. The source capacities total exactly this amount, so max-flow/min-cut supplies a flow saturating every source-to-element edge. Write its element-outcome flow as f_ij. Then

    0<=f_ij<=p_j,     sum_i f_ij<=k p_j,     sum_j f_ij=d_i.

Conditional on outcome R_j define y_ij=f_ij/p_j. This is a vector in [0,1]^{R_j} with sum_i y_ij<=k. The rounding lemma in the next section gives a genuine distribution on subsets of R_j of size at most k with coordinate marginals y_ij. Composing the outcome and conditional rounding yields (1), with equality in its unconditional marginals.

For arbitrary real masses this is a finite real-capacity existence argument. For explicit rational support, all capacities and the resulting flow can be chosen rational, so the construction below is exactly implementable.

## 5. Finite rounding with at most |R_j|+1 conditional outcomes

Here is an explicit uniform-matroid rounding construction; a scalar inequality alone would not furnish a CRS.

Order the available elements and let y_1,...,y_r be their desired conditional marginals. Form cumulative sums s_0=0, s_i=sum_{h<=i} y_h, so s_r<=k. Place the half-open intervals [s_{i-1},s_i) consecutively on the real line.

For u in [0,1), select element i exactly when [s_{i-1},s_i) contains u+z for some integer z. Each interval has length at most one, so contains at most one such point. The union is [0,s_r); it contains at most ceil(s_r)<=k of these points. Thus every selected set is feasible.

The set of u selecting i is the interval [s_{i-1},s_i) projected modulo one, whose total length is y_i. One may avoid continuous randomness entirely: partition [0,1] at the fractional parts of s_0,...,s_r, take one interior representative from each positive-length piece, and give its fixed selected set the weight equal to that piece's length. There are at most r+1 pieces. These finite weights sum to one and give every coordinate marginal exactly y_i. Endpoints have no assigned positive mass.

For rational y_i choose a common denominator Q and write cumulative integer endpoints c_i=Q*s_i. Use breakpoints {0,Q} union {c_i mod Q}. For each adjacent pair a< a', choose integer residue u=a and assign weight (a'-a)/Q. Select i iff some integer z satisfies c_{i-1}<=u+zQ< c_i. This representation does not enumerate Q residues; it has O(r) breakpoints even when Q is large.

### Computational model

The delivered implementation takes an explicitly listed finite support with rational masses, an integer capacity and labeled elements. It represents all numbers as exact integer fractions, uses a finite max-flow construction, and materializes the finite conditional kernels by the rational cyclic procedure above. This is an explicit-support, exact-arithmetic model; the support may be exponentially large in |E|. No sampling-oracle or polynomial-in-|E| implementation for a succinct unknown distribution is asserted. The mathematical construction gives a valid kernel for arbitrary real masses; the Python program is separately exercised by exact finite tests and is not claimed to be a verified compiler extraction.

## 6. Finite sharpness witnesses, including the optimal affine slope

Let ell>=2 be an integer, set n=ell*k^2 and p=k/n, and use the same b as above. Let

    v = k-1/ell,
    theta = (v-b^2)/(2b+1).

Because k-b^2 is a positive integer and ell>=2, 0< theta<1. (The upper inequality follows from v< k<=(b+1)^2.) Define a centered integer random variable D0 with symmetric masses

    P(D0=+b)=P(D0=-b)=(1-theta)/2,
    P(D0=+(b+1))=P(D0=-(b+1))=theta/2.

When b=0, the two masses at zero are added. Put S=k+D0. Its possible values are nonnegative and at most k+b+1<=n. Its mean is k and its variance is v. Conditional on S=s, choose R uniformly from the s-subsets of [n]. The inclusion probabilities satisfy

    P(i in R)=E S/n=k/n=p,
    P(i,j in R)=E[S(S-1)]/[n(n-1)]
              =[k^2-k+v]/[n(n-1)]
              =[k^2-1/ell]/[n(n-1)]=p^2.

Thus the actual finite indicators are pairwise independent. All four cardinality points are equality points of the lattice majorant, and

    E(S-k)_+ = [v+b(b+1)]/[2(2b+1)]
               = k*delta_k - t_k*k^2/n.

Consequently

    E min(S,k)/k = c_k+t_k*k/n.                             (12)

Every feasible rule has E|I|<=E min(S,k). If every element had conditional inclusion probability at least c, then E|I|>=c*np=c*k. Therefore its best balance is at most the right side of (12). Selecting a uniformly random min(S,k)-subset of R achieves that balance by exchangeability, so (12) is the exact optimum for this finite family.

As ell tends to infinity, k/n tends to zero. Thus no universal intercept larger than c_k is possible. Moreover if a universal guarantee c_k*x_i+t*x_i^2 held with t>t_k, its total required selected size on ANY of these finite witnesses would strictly exceed E min(S,k). Thus t_k is the largest possible slope at the optimal intercept c_k, with a finite exact obstruction for every larger slope.

The family proves sharpness by a sequence for the intercept; it does not claim that a finite instance attains c_k itself. Indeed (1) already implies every finite instance with a nonzero marginal has best balance strictly greater than c_k, since there are finitely many positive x_i.


# Part III. Three-wise independence

Let `k>=1` and let `b>=0` satisfy `b^2< k<=(b+1)^2`. Write

\[
a=b+1,\quad h=2b+1,\quad B=b(b+1),\quad
t_k=1/(2h),\quad c_k=1-(k+B)/(2kh).
\]

For every integer `n>=8k^2`, define rational numbers

\[
L=n-k,\quad v=k(1-k/n),\quad
\gamma=v(1-2k/n),
\]

\[
\eta=\frac{\gamma}{L(L^2-a^2)},\quad
u=\frac{v-b^2-\eta(L^2-b^2)}{h},\quad
\delta=\frac{\eta L}{2a}.
\tag{A1}
\]

Define a five-label count law for `T=S-k` by

| Offset | Weight |
|---|---:|
| `-b` | `(1-eta-u)/2` |
| `+b` | `(1-eta-u)/2` |
| `-a` | `u/2+delta` |
| `+a` | `u/2-delta` |
| `L` | `eta` |

When `b=0` the first two labels describe one atom. Conditional on `S`, choose
a uniformly random `S`-subset of `[n]`.

## A. Validity of every weight

We have `a<=k` and `L=n-k>=7k`. Hence `L>a`, all denominators are positive,
all count points are in `[0,n]`, and `0< gamma<=k`. Moreover

\[
L^2-a^2\ge L^2/2,\qquad
0<\eta\le 2k/L^3<1.
\tag{A2}
\]

The first inequality follows from `a<=k<=L/7`, which is stronger than needed.
Since `k-b^2>=1` and `k^2/n<=1/8`,

\[
v-b^2\ge 7/8,
\qquad \eta L^2\le 2k/L\le2/7.
\]

Therefore

\[
u h=v-b^2-\eta(L^2-b^2)\ge 7/8-2/7=33/56>1/2.
\tag{A3}
\]

The inner weight is nonnegative because

\[
h(1-\eta-u)=a^2-v+\eta(L^2-a^2)>0.
\tag{A4}
\]

To bound the outer positive-side weight, observe

\[
2h\eta L\le 4hk/L^2\le4h/(49k)
\le8a/(49k)\le a.
\]

Thus `eta L/a<=1/(2h)<=u`, so `u/2-delta>=0`. The other outer weight is
positive. The five weights sum to one. This verifies a finite probability
law without any appeal to asymptotic positivity.

## B. Exact first three moments and three-wise independence

Direct calculation gives

\[
\mathbb ET=-2a\delta+\eta L=0,
\]

\[
\mathbb ET^2=(1-\eta-u)b^2+ua^2+\eta L^2=v,
\]

\[
\mathbb ET^3=-2a^3\delta+\eta L^3
=\eta L(L^2-a^2)=\gamma.
\tag{A5}
\]

Consequently

\[
\mathbb ES=k,\quad
\mathbb E(S)_2=(n)_2(k/n)^2,\quad
\mathbb E(S)_3=(n)_3(k/n)^3,
\tag{A6}
\]

where `(s)_r=s(s-1)...(s-r+1)`. For the last equality, expand

\[
\mathbb E(S)_3
=k(k-1)(k-2)+(3k-3)v+\gamma
=k^3(1-3/n+2/n^2).
\]

Uniform-layer sampling is exchangeable, so the probability that any specified
`r` distinct coordinates all equal one is `E(S)_r/(n)_r` for `r=1,2,3`.
Equation (A6) therefore gives `(k/n)^r`. For a specified binary pattern on
at most three coordinates, inclusion-exclusion over its zero coordinates
gives the full product probability. Hence the actual indicator family is
three-wise independent, not merely pairwise independent.

## C. Exact optimal balance and finite approximation error

By exchangeability, uniform truncation is an optimal balanced offline rule,
as established in Part II, Section 6. Its overflow is

\[
\begin{aligned}
\mathbb E T_+
&=\frac{(1-\eta-u)b+ua}{2}-a\delta+\eta L\\
&=\frac{v+B-\eta(L-b)(L-a)}{2h}\\
&=\frac{v+B-\gamma(L-b)/(L(L+a))}{2h}.
\end{aligned}
\tag{A7}
\]

Thus the exact optimal balance is

\[
c^{(3)}_{k,n}
=c_k+t_k\frac{k}{n}
+\frac{t_k\gamma(L-b)}{kL(L+a)}.
\tag{A8}
\]

All terms in the correction are nonnegative. Since `gamma<=k`, `L-b<=L+a`,
and `L=n-k>=n/2`,

\[
0< c^{(3)}_{k,n}-c_k
\le t_k\frac{k}{n}+\frac{t_k}{L}
\le t_k\frac{k+2}{n}.
\tag{A9}
\]

For any positive proposed improvement over `c_k`, choosing an integer
`n>=8k^2` large enough in (A9) gives an explicit finite three-wise-independent
counterexample. Conversely the PI lower-bound theorem applies automatically
to every three-wise-independent law. Therefore, by Theorem T1, the universal three-wise constant
is exactly the same `c_k` for every rank.

The result does not assert that the best affine marginal correction for the
three-wise class equals `t_k`; the construction proves equality of the
worst-rank baseline only.

## D. Rank-one literature boundary

For `k=1`, `b=0`, `a=1`, simplification gives `eta=1/n^3` and

\[
\begin{aligned}
\Pr(S=0)&=(n^3-2n^2+3n-2)/(2n^3),\\
\Pr(S=1)&=(2n-2)/n^2,\\
\Pr(S=2)&=(n-1)^2/(2n^2),\\
\Pr(S=n)&=1/n^3.
\end{aligned}
\]

This is exactly Gupta–Hu–Kehne–Levin's existing rank-one three-wise hard
instance. Novelty, if verified, concerns the all-rank extension and its
connection to the exact rank-dependent constant, not the tail-atom technique.


Courtois–Denuit [CD, §3, Proposition 3.2] already studies third-moment discrete stop-loss extremizers with a distant endpoint atom. This proof uses that classical moment perspective; its all-rank contention-resolution conclusion is the claim under consideration.

# Part IV. The exact value of marginal information

## 1. Model and quantifier order

Fix rank k>=1. For a finite labeled ground set E and vector x in [0,1]^E with sum x_i<=k, let PI(x) be all distributions on subsets of E whose inclusion indicators are pairwise independent and have exactly the marginal vector x.

A marginal-only offline rule is a stochastic kernel K_x(I|R), supported on I subset R with |I|<=k, which can use E, k, x and the observed R. It does not receive the joint law D or independent samples from D. Its random bits are independent of D and R except through its input. It is one fixed kernel for all laws in PI(x).

The universal constant beta_k is defined by the quantifier order

    for every finite E and x with sum x_i<=k,
    there exists ONE feasible kernel K_x,
    for EVERY D in PI(x),
    for EVERY i in E:
      P_{D,K_x}(i selected) >= beta_k*x_i.                  (M)

Zero marginals are interpreted through this unconditional inequality. For x_i>0 it is equivalent to the conditional survival guarantee. The order exists K_x before for all D is essential. In the known-law problem the kernel is allowed to depend on D; interchanging these quantifiers is a different problem.

## 2. Exact coefficient and a sharp marginal correction

Define

    v_k = 1/(4k-2),
    beta_k = 1-k/(4k-2) = 3/4 - 1/(8k-4).

Then beta_k is the largest possible coefficient in (M). Moreover a single rule, independent even of x, guarantees

    P(i selected) >= beta_k*x_i + v_k*x_i^2.                (13)

At the fixed optimal intercept beta_k, the coefficient v_k is best possible among universal affine conditional bounds beta_k+v*x_i. The upper guarantee continues to hold under pairwise nonpositive covariance; the matching impossibility family is exactly pairwise independent.

## 3. Achievability: uniform truncation

Given R, retain all of it if |R|<=k and otherwise choose a uniformly random k-subset. Thus for every i in R,

    P(i selected | R) = f_k(|R|),
    f_k(s) = min(1,k/s), s>=1.

For every positive integer s,

    f_k(s) >= 1-(s-1)/(4k-2).                               (14)

For s<=k this follows from s-1>=0. For s>=k, multiply by the positive number s(4k-2): the difference is

    s(s-1)-(4k-2)(s-k) = (s-2k)(s-2k+1) >= 0,

a product of consecutive integers. Besides s=1, equality is attained at s=2k-1 and s=2k whenever applicable.

For x_i>0, pairwise independence gives

    E[|R|-1 | i in R] = sum_{j!=i} x_j <= k-x_i.

Taking the conditional expectation of (14) yields

    P(i selected | i active) >= 1-(k-x_i)/(4k-2)
                               = beta_k+v_k*x_i.

Multiplying by x_i proves (13); x_i=0 is immediate. The proof only needs P(i,j active)<=x_i*x_j, which proves the stated extension.

Equivalently, the finite cyclic rounding construction in Part II applied to the vector y_i=f_k(|R|) gives a kernel with at most |R|+1 outcomes and exactly these same inclusion marginals. The latter is convenient for exact finite verification and is the implementation checked in the reference implementation.

## 4. A family of pairwise-independent laws with identical marginals

Let n>=2k(k+1) be an integer and take E=[n]. Define

    p=k/n,
    m=(n-1)p=k-p,
    r=2k-1,
    alpha=m/r,
    theta=k(n-2k)/(n-k)=k(1-2p)/(1-p).

For each label i in [n], define an indexed family member D_i as follows; the laws need not be distinct when k=1. First let the special indicator B_i be Bernoulli(p). Conditional on B_i, choose a common-element count T:

    B_i=1:  T=0 with probability 1-alpha,
            T=r with probability alpha.

    B_i=0:  T=0 with probability w_0,
            T=k with probability w_k,
            T=k+1 with probability w_{k+1},

where

    w_k     = m(k-theta)/k,
    w_{k+1} = m(theta-k+1)/(k+1),
    w_0     = 1-w_k-w_{k+1}.

Given T=t, choose a uniformly random t-subset of [n]\{i}. Include i exactly when B_i=1. This defines an actual finite distribution on subsets; the following moment computations refer to this distribution, not an assumed abstract count law.

### 4.1 All probabilities are valid

Because p<=1/[2(k+1)], we have p<1 and 0<=alpha<=1. The three probabilities in the B_i=0 branch can equivalently be written

    w_k     = m*p/(1-p),
    w_{k+1} = m*[1-(k+1)p]/[(k+1)(1-p)],
    w_0     = [1-kp]/[(k+1)(1-p)].                         (15)

Their numerators and denominators are nonnegative/positive, and their sum is one. The requested cardinalities 0,r,k,k+1 are all at most n-1. These observations cover k=1 as well.

### 4.2 First and second moments

Both conditional count laws have the same mean:

    E[T|B_i=1]=alpha*r=m,
    E[T|B_i=0]=k*w_k+(k+1)*w_{k+1}=m.                      (16)

Their factorial second moments are

    E[T(T-1)|B_i=1]=m(r-1)=m(2k-2),
    E[T(T-1)|B_i=0]=m*theta.                               (17)

For a fixed common element j, symmetry and (16) give

    P(j active | B_i=b)=m/(n-1)=p, b in {0,1}.

Thus j has marginal p and is independent of B_i. For two distinct common elements j,l, uniform sampling at a fixed cardinality and (17) give

    P(j,l active)
      = m[p(2k-2)+(1-p)theta]/[(n-1)(n-2)]
      = m(n-2)p/[(n-1)(n-2)] = p^2.                        (18)

The central equality follows from

    p(2k-2)+(1-p)theta = k-2p = (n-2)p.

Every D_i therefore belongs to the SAME class PI(x) with x=(p,...,p), and its total load is np=k. The special label can change the higher-order dependence structure while leaving every marginal and pairwise probability fixed; at k=1 all family members coincide.

## 5. The same-kernel impossibility argument

Fix an arbitrary feasible stochastic kernel K_x for the vector x=(p,...,p). Define

    y_i(R)=P_{K_x}(i selected | input R).

These numbers are fixed before an adversarial D_i is selected. They obey

    0<=y_i(R)<=1,  y_i(R)=0 if i not in R,
    sum_{i in R} y_i(R)<=k.                                (19)

Let g_i be the conditional survival probability of the special item i when R is drawn from D_i. Conditional on i being active, R is its singleton with probability 1-alpha, and is a uniformly random 2k-subset containing i with probability alpha. Hence, writing C=binom(n-1,2k-1),

    g_i=(1-alpha)y_i({i})
         + (alpha/C) sum_{R: |R|=2k, i in R} y_i(R).        (20)

Average (20) over special labels and use y_i({i})<=1:

    (1/n)sum_i g_i
      <= 1-alpha + alpha/(n*C)
           * sum_{R: |R|=2k} sum_{i in R} y_i(R)
      <= 1-alpha + alpha*k*binom(n,2k)/(n*C)
       = 1-alpha/2
       = beta_k + p/(4k-2).                                (21)

The binomial identity n*binom(n-1,2k-1)=2k*binom(n,2k) is the only counting identity used. Therefore for this one fixed K_x there exists at least one special label i such that

    P_{D_i,K_x}(i selected | i active)
       <= beta_k+v_k*p.                                   (22)

**This is not a mixture-of-laws argument.** We do not replace the D_i by their average and do not let the algorithm choose a different kernel for each law. We have proved exactly

    for every single K_x, there exists i such that (22) holds for D_i.

Since all D_i have the same x, the algorithm cannot evade the conclusion by using the supplied marginal vector to identify the special label.

## 6. Sharpness consequences

The uniform truncation rule attains g_i=1-alpha/2 on each law D_i for its special item: it retains the singleton with probability one and any member of a 2k-set with probability one-half. Its general guarantee (13) also bounds every nonspecial element. Thus the exact value of this finite family game is

    sup_K min_{i,j} P_{D_i,K}(j selected | j active)
        = beta_k+v_k*p.                                   (23)

The lower side in (23) is supplied by uniform truncation, and the upper side by choosing j=i in (22).

In fact the same exact finite value holds over the entire class of pairwise-independent laws with this common marginal vector. Define PI_n(p) to consist of every law on subsets of [n] with marginals p and pairwise independence. Since the lower bound (13) holds for every member of PI_n(p), while each D_i is a member, we obtain

    sup_K inf_{D in PI_n(p)} min_j
        P_{D,K}(j selected | j active)
      = beta_k+v_k*p,    p=k/n, n>=2k(k+1).                (24)

The kernel in (24) is one fixed feasible kernel for the supplied vector (p,...,p). Uniform truncation attains the supremum. Equation (24) is an exact finite information-constrained minimax theorem, in addition to the universal asymptotic obstruction.

Let n tend through integers satisfying n>=2k(k+1). Then p=k/n tends to zero. For every c>beta_k choose a finite such n with beta_k+v_k*k/n< c. Equation (22) rules out a c-guarantee, proving that beta_k is the universal optimum.

Likewise, at the fixed intercept beta_k, a proposed affine coefficient v>v_k would require survival at least beta_k+v*p for EVERY item under EVERY D_i. This is contradicted by (22) at any of these finite n. Therefore v_k is the best coefficient in (13).

## 7. Comparison with the known-joint-law optimum

The first theory block gives

    c_k=1-[k+b(b+1)]/[2k(2b+1)],  b=ceil(sqrt(k))-1,

when the rule knows D. This second block gives

    beta_k=1-k/(4k-2)

when it knows x but not D. For example:

| k | known law c_k | known marginals beta_k |
|---|---:|---:|
| 1 | 1/2 | 1/2 |
| 2 | 2/3 | 2/3 |
| 3 | 13/18 | 7/10 |
| 4 | 3/4 | 5/7 |
| 9 | 5/6 | 25/34 |
| 16 | 7/8 | 23/31 |

The constants agree at ranks one and two and separate for every k>=3. To see the latter without a delicate asymptotic argument, k=3 follows from the table. For k>=4 the exact formula gives c_k>=3/4, whereas beta_k<3/4. For b>=2, the inequality c_k>=3/4 follows from 2b(b+1)<=(2b-1)k and k>=b^2+1; the remaining k=4 case is equality. The known-law coefficient tends to one: for b>=1, b(b+1)/k<=(b+1)/b<=2, so 0<=1-c_k<=3/[2(2b+1)], and b tends to infinity with k. The explicit formula beta_k=3/4-1/(8k-4) tends to 3/4. These all-rank comparisons and limits are included in the formal scope.


# Part V. A lower bound for learning the dependence structure

## 1. Learning model and the exact quantifier order

Fix integers `k>=1`, `n>=2k(k+1)`, and `N>=0`. Put

\[
p=k/n>0,\qquad \nu_k=1/(4k-2),\qquad
\beta_k=1-k/(4k-2).
\]

The learner knows the labeled set `[n]`, the rank `k`, the marginal vector
`x=(p,...,p)`, and the sample count `N`. It may also know the entire family
of candidate laws described below, but is not told which family member is
the actual law. The learner receives `N` independent complete active sets

\[
Z=(R_1,\ldots,R_N)\sim D^{\otimes N}.
\]

It then sees a fresh independent test set `R~D` and returns `I subset R` with
`|I|<=k`. Randomized training, random internal state, and randomized test-time
selection are all allowed. Averaging internal randomness gives one finite
kernel

\[
K(I\mid z,R),\qquad z\in(2^{[n]})^N,\ R,I\in2^{[n]},
\tag{S1}
\]

which is fixed before the true law is chosen and is supported on feasible
`I`. This finite-kernel model places no computational restriction on the
learner and allows arbitrary real transition probabilities.

For a law `D_i` and its special label `i`, define its training-averaged
conditional retention by

\[
g_i(K)=\Pr_{Z\sim D_i^N,\ R\sim D_i,\ K}
       (i\in I\mid i\in R).
\tag{S2}
\]

Here the training and test sets are independent. The theorem proves

\[
\boxed{\quad
\text{for every ONE learner }K,\ \text{there exists }i\in[n]
\text{ such that }
g_i(K)\le\beta_k+\nu_kp+2Np.
\quad}
\tag{S3}
\]

The adversarial law is the single fixed `D_i` selected in this statement;
it does not change between the training and test phases.

## 2. The genuine finite PI family

Write

\[
m=(n-1)p,\quad r=2k-1,\quad \alpha=m/r,
\]

\[
w_k=\frac{mp}{1-p},\qquad
w_{k+1}=\frac{m[1-(k+1)p]}{(k+1)(1-p)},\qquad
w_0=\frac{1-kp}{(k+1)(1-p)}.
\tag{S4}
\]

For each label `i`, let `Q_i` choose a count in `{0,k,k+1}` with probabilities
`w_0,w_k,w_{k+1}`, then choose that many elements uniformly from `[n]\{i}`.
Let `H_i` choose `{i}` with probability `1-alpha`, and otherwise a uniformly
random `2k`-subset containing `i`. Define

\[
D_i=(1-p)Q_i+pH_i.
\tag{S5}
\]

The support of `Q_i` excludes `i`, and that of `H_i` includes `i`. Hence
`H_i` is exactly the conditional test law `D_i( . | i in R)`.

For completeness, this is the same actual PI family as in Part IV.
Since `p<=1/[2(k+1)]`, all weights are nonnegative, `0<=alpha<=1`, and the
three weights in (S4) sum to one. All requested counts are at most `n-1`.
Both branches have expected number of common elements equal to `m`. Thus
each common element has probability `m/(n-1)=p` in each branch and is
independent of the special indicator. If

\[
\theta=k(1-2p)/(1-p),
\]

the common-count factorial second moments in the `H_i` and `Q_i` branches
are respectively `m(2k-2)` and `m theta`. Their mixture is

\[
m[p(2k-2)+(1-p)\theta]=m(n-2)p.
\]

Dividing by `(n-1)(n-2)` gives `p^2` for every pair of distinct common
indicators. The special/common pairs also have joint probability `p^2`.
For binary indicators these `11` probabilities and the marginals determine
all four cells, so every `D_i` is pairwise independent with the same vector
`x=(p,...,p)` and total load `k`.

## 3. A common comparison law and its exact distances

Define `Q` on the **whole** set `[n]`: choose the same count weights
`w_0,w_k,w_{k+1}` as in (S4), and then a uniform subset of that size from
`[n]`. The comparison law `Q` need not be PI, need not have marginals `p`,
and is not asserted to be an admissible test law. It is used only to compare
training distributions.

For laws `P,Q` on a finite set, use

\[
\operatorname{TV}(P,Q)=\tfrac12\sum_\omega|P(\omega)-Q(\omega)|
=\sum_\omega(P(\omega)-Q(\omega))_+.
\tag{S6}
\]

### Lemma S1: excluding one label without changing the count weights

\[
\operatorname{TV}(Q_i,Q)=m/n.
\tag{S7}
\]

**Proof.** For a fixed count `s< n`, the uniform `s`-subset of `[n]` includes
`i` with probability `s/n`. The uniform `s`-subset avoiding `i` has zero
mass on that event, and its probability at every subset avoiding `i` is
at least the corresponding whole-ground-set layer probability. Its TV
distance from that layer is therefore exactly `s/n`. Distinct count layers
have disjoint supports, so weighted addition gives

\[
\operatorname{TV}(Q_i,Q)=\sum_s w_s\frac{s}{n}
=\frac{kw_k+(k+1)w_{k+1}}n=\frac mn.
\]

This argument preserves the weights `w_s` separately on every layer.
In particular, `Q_i` is generally **not** the ordinary conditional law
`Q( . | i absent)`, whose count weights would instead be proportional to
`w_s(1-s/n)`. QED.

The supports of `Q_i` and `H_i` are disjoint, so (S5) gives
`TV(D_i,Q_i)=p`. The triangle inequality and (S7) imply

\[
\operatorname{TV}(D_i,Q)\le p+m/n\le2p.
\tag{S8}
\]

The bound is independent of `i`. A more precise formula is also available.

### Lemma S2: exact distance to the common law

\[
\delta_{k,n}:=\operatorname{TV}(D_i,Q)=
\begin{cases}
p/2,& k=1,\\
p+w_{k+1}/n,& k\ge2.
\end{cases}
\tag{S9}
\]

**Proof for `k>=2`.** The `H_i` count layers `{1,2k}` are disjoint from
the `Q` layers `{0,k,k+1}`, so their total positive mass in `D_i-Q` is `p`.
On a `Q_i` set of size `s` avoiding `i`,

\[
Q(R)=(1-s/n)Q_i(R),\quad
D_i(R)-Q(R)=(s/n-p)Q_i(R).
\]

This is negative at `s=0`, zero at `s=k`, and positive at `s=k+1`, with
total positive mass `w_{k+1}/n`. On sets containing `i` in the `Q` layers,
the difference is nonpositive. Summing positive mass proves the second line.

For `k=1`, the weights are `w_0=1/2`, `w_1=p`, `w_2=1/2-p` with `p=1/n`.
Each `D_i` is in fact the same exchangeable law: empty-set mass `(1-p)/2`,
mass `p^2` at each singleton, and mass `p^2` at each pair. Relative to `Q`,
the singleton masses agree, the empty mass decreases by `p/2`, and the
combined pair mass increases by `p/2`. This gives the first line. QED.

For `k>=2`, (S9) in particular gives the improvement

\[
\delta_{k,n}\le (k+1)/n\le2k/n=2p.
\tag{S10}
\]

## 4. Products and bounded statistical decisions

Two elementary finite-probability facts will be used.

**Bounded-function inequality.** If `0<=f<=1`, then

\[
\left|\sum fP-\sum fQ\right|\le\operatorname{TV}(P,Q).
\tag{S11}
\]

To see this, split the signed difference into its positive and negative
parts, both of total mass TV. Multiplication by a number in `[0,1]` cannot
increase either one-sided sum.

**Product inequality.** For every integer `N>=0`,

\[
\operatorname{TV}(P^{\otimes N},Q^{\otimes N})
\le1-[1-\operatorname{TV}(P,Q)]^N
\le N\operatorname{TV}(P,Q).
\tag{S12}
\]

For a finite law, `1-TV(P,Q)=sum min(P,Q)`. At every tuple,
`min(product P,product Q)>=product min(P,Q)`. Summing this pointwise
inequality proves the first bound in (S12). The second is the elementary
Bernoulli inequality `(1-delta)^N>=1-N delta`, valid for `0<=delta<=1`.
When `N=0`, both product laws are the point mass on the empty tuple, and the
bound gives zero, as required.

Combining (S9) and (S12), put

\[
\Delta_N=1-(1-\delta_{k,n})^N.
\]

Then every training distribution satisfies

\[
\operatorname{TV}(D_i^N,Q^N)\le\Delta_N
\le N\delta_{k,n}\le2Np.
\tag{S13}
\]

## 5. Replacing only the training distribution

For the one fixed learner kernel (S1), let

\[
y_j(z,R)=\sum_{I:j\in I}K(I\mid z,R).
\]

For every `(z,R)`, `0<=y_j<=1`, `y_j=0` outside `R`, and
`sum_j y_j(z,R)<=k`. For each possible special label, define

\[
f_i(z)=\sum_R H_i(R)y_i(z,R)\in[0,1].
\tag{S14}
\]

Because training and test sets are independent, conditioning the test set
on `i active` leaves the training law unchanged. Therefore

\[
g_i(K)=\sum_z D_i^N(z)f_i(z).
\tag{S15}
\]

Let

\[
\widetilde g_i=\sum_z Q^N(z)f_i(z).
\]

Equations (S11) and (S13) yield

\[
g_i(K)\le\widetilde g_i+\Delta_N.
\tag{S16}
\]

There is **no division by `p`** in this replacement error. The test law
`H_i` was already conditioned before defining the bounded function `f_i`,
and it is independent of the training sample. Replacing the whole joint
train/test law and subsequently dividing an unconditional error by `p`
would give an unnecessarily weak bound and is not the argument here.

Under the common training law `Q^N`, the averaged coordinate kernel

\[
\overline y_j(R)=\sum_z Q^N(z)y_j(z,R)
\tag{S17}
\]

is one fixed feasible kernel's coordinate vector for every potential law
`D_i`: it obeys the same coordinate and capacity inequalities. The learner
still receives exactly the same supplied vector `x`, even though `Q` is an
auxiliary law with different marginals. No admissibility of `Q` is required.

## 6. Finite double count and the theorem

Conditional on the special item being active under `D_i`, the test set is
`{i}` with probability `1-alpha`, and a uniform `2k`-subset containing `i`
with probability `alpha`. Hence, with `C=binom(n-1,2k-1)`,

\[
\widetilde g_i=(1-\alpha)\overline y_i(\{i\})
+\frac\alpha C\sum_{R:|R|=2k,\ i\in R}\overline y_i(R).
\]

Averaging over `i` and applying the capacity bound gives

\[
\begin{aligned}
\frac1n\sum_i\widetilde g_i
&\le1-\alpha+\frac\alpha{nC}
  \sum_{R:|R|=2k}\sum_{i\in R}\overline y_i(R)\\
&\le1-\alpha+\frac{\alpha k\binom n{2k}}{n\binom{n-1}{2k-1}}\\
&=1-\alpha/2=\beta_k+\nu_kp.
\end{aligned}
\tag{S18}
\]

Using (S16), at least one label `i` therefore satisfies the stronger form

\[
\boxed{
g_i(K)\le\beta_k+\nu_kp+
\big[1-(1-\delta_{k,n})^N\big]
\le\beta_k+\nu_kp+N\delta_{k,n}
\le\beta_k+\nu_kp+2Np.}
\tag{S19}
\]

This proves (S3). If the displayed right-hand side exceeds one the bound
is simply noninformative; it remains valid. Taking its minimum with one
gives an equivalent bounded statement.

## 7. Necessary sample complexity

Let `epsilon>0`. Suppose a learner promises conditional retention at least `beta_k+epsilon`
for every element under every admissible law with the supplied marginal
vector. In particular the guarantee holds for the special label of every
`D_i`. Equation (S19) implies

\[
\epsilon\le\nu_kp+2Np.
\]

Consequently the following finite necessary condition holds:

\[
N\ge\max\!\left\{0,\frac{n\epsilon}{2k}
-\frac1{2(4k-2)}\right\}.
\tag{S20}
\]

If desired, the right side can be rounded upward because `N` is an integer.
When `nu_k p<=epsilon/2`, this simplifies to

\[
N\ge\frac{n\epsilon}{4k}.
\tag{S21}
\]

Thus `Omega(n epsilon/k)` independent full-set training samples are necessary
in this range. The stronger distance in (S9) also gives

\[
N\ge (\epsilon-\nu_kp)/\delta_{k,n}
\quad\text{when }\epsilon>\nu_kp,
\tag{S22}
\]

but (S20)–(S21) are the stated simple all-rank consequences. These are only
necessary conditions; no matching algorithm is asserted, and an unattainable
target does not become attainable merely by meeting them.

For fixed `k` and fixed finite `N`, taking arbitrarily large finite `n` in
(S19) shows that no improvement over `beta_k` can be guaranteed uniformly
over all ground-set sizes using just those `N` samples. More generally, if
`k` is fixed and `N(n)=o(n/k)`, a fixed positive improvement over `beta_k`
is impossible along this family. Uniform truncation already guarantees
`beta_k`, so this is an exact statement about dimension-independent finite
sample budgets.

For `k=1` the family has an additional degeneracy: all `D_i` are identical.
One can therefore average training under that common actual law and apply
(S18) directly, obtaining `g_i<=beta_1+nu_1p` for some label with **no**
training penalty, for every `N`. The nontrivial known-law versus
known-marginal asymptotic separation starts at rank three; the sample lower
bound above remains a correct statement for every rank.


## Scope of the learning result

The complete training sets are independent of each other and of the test set, and all come from one fixed unknown law. The guarantee is averaged over training and internal randomness. It does not assert failure on most datasets, a matching sufficient sample count, or an adaptive-query lower bound. No comparison law used in the proof is asserted to belong to the adversarial PI class.

# Part VI. Exact marginal-information values under three-wise independence

## 1. The model and finite formula

Let k>=1 be an integer. An activation vector on a finite labeled set E has known marginals x_i in [0,1], with sum_i x_i<=k, and is three-wise independent. A rule may use E,k,x and the complete realized active set R, but receives neither the joint law nor training samples. The same rule must serve every compatible three-wise independent law. Define alpha_k as the supremum of universal constants c such that for every E,x there is one feasible kernel K_x with

    Pr_{D,K_x}(i selected)>=c x_i

for every compatible D and every i. This includes zero marginals. Define

    d_k(y)=max(0,1-k/(y+1)),       y in {0,1,2,...},
    M_k=2k-1,

and the rational linear program

    L_k = max sum_{y=0}^{M_k} q_y d_k(y)
    subject to q_y>=0, sum_y q_y=1,
               sum_y y q_y=k,
               sum_y y^2 q_y<=k^2+k.                         (A1)

**Theorem A1 (exact all-capacity marginal-only information value).**
For every integer k>=1,

    alpha_k=1-L_k.                                           (A2)

Uniform truncation, which keeps a uniformly chosen min(k,|R|)-subset, attains the lower guarantee for every heterogeneous marginal vector simultaneously. For every eta>0 there are an integer n, the single marginal vector x_i=k/n, and n genuine three-wise independent laws on subsets of [n] such that no common feasible kernel attains alpha_k+eta on all coordinates of all those laws. The obstruction laws can be chosen rational. Thus (A2) is an exact universal value, not an assertion that its infimum is attained by a finite fixed instance.

The LP has 2k variables and an optimal distribution with at most three positive masses. Its value is rational and can be computed using O(k^3) rational arithmetic operations by enumerating supports. This bound counts arithmetic operations; for k<=|E| it is polynomial in ground-set size. The value formula itself does not require accessing the activation law.

**Theorem A2 (the independence threshold for marginal-only information).**
With beta_k=1-k/(4k-2),

    alpha_1=1/2, alpha_2=2/3, alpha_3=7/10,
    alpha_k>beta_k for every k>=4,
    alpha_k=1-1/(2 sqrt(k))+O(1/k) as k tends to infinity.    (A3)

Consequently pairwise independence permits an asymptotic marginal-only ceiling of 3/4, whereas three-wise independence permits a guarantee tending to one, with sharp leading loss coefficient 1/2. This is a statement about offline per-coordinate fair selection under known marginals. It is not a first general claim that moving from pairwise to three-wise independence changes robustness: such transitions in Bayesian mechanism design have precedents, including Gravin and Wang (FOCS 2024).

## 2. Why a finite LP controls every count

**Lemma A3 (finite cutoff for the reciprocal stop-loss problem).**
For any finitely supported nonnegative integer-valued Y with EY=k and Var(Y)<=k,

    E d_k(Y)<=L_k.                                         (A4)

For k=1, concavity of y/(y+1) gives E d_1(Y)<=1/2, attained by Y=1, which is feasible in (A1). For k=2, the integer inequality d_2(y)<=y/6 proves E d_2(Y)<=1/3, attained by Y=2. These inequalities also follow directly from (y-1)^2>=0 and (y-2)(y-3)>=0, respectively, after multiplying by the positive denominator where needed.

Suppose k>=3. The finite primal (A1) is feasible and compact. Its dual has an optimal quadratic

    Q(y)=A y^2+B y+C,  A>=0,
    Q(y)>=d_k(y) for y=0,...,M_k,                          (A5)

with dual value A(k^2+k)+Bk+C=L_k. This is ordinary finite-dimensional linear-program duality, not an asserted infinite moment duality.

The distribution on {0,k+1} having masses 1/(k+1),k/(k+1) is feasible and has objective 2k/((k+1)(k+2))>1/(k+1). Any feasible distribution supported only on {k,...,M_k} must be the point mass at k and has objective 1/(k+1). Therefore an optimal primal has positive mass at some a in {0,...,k-1}. Complementary slackness gives Q(a)=0.

If A=0, write Q(y)=B(y-a). Since Q(a+1)>=0, B>=0, and Q(y)/y=B(1-a/y) is nondecreasing for y>0. If A>0, factor Q(y)=A(y-a)(y-r) with a real second root r. The inequality Q(a+1)>=0 implies r<=a+1, including when a+1=k. Hence ar<=a(a+1)<=k(k-1), and

    (Q(y)/y)'=A(1-ar/y^2)>0 for y>=M_k.

On the other hand, d_k(y)/y=(y+1-k)/(y(y+1)) is nonincreasing on the real interval y>=M_k: its derivative has numerator -y^2+2(k-1)y+(k-1), which is negative at M_k and decreases thereafter. Since Q(M_k)>=d_k(M_k), these two monotonicity statements give Q(y)>=d_k(y) for every real y>=M_k. Together with (A5), the quadratic is a majorant at every nonnegative integer. Taking expectations now proves (A4), because A>=0 and EY^2<=k^2+k. This also proves that the finite cutoff does not lose an extremizer.

**Lemma A4 (padding a smaller conditional mean).**
If Y is a finite nonnegative integer-valued variable with EY=mu<=k and Var(Y)<=mu, then E d_k(Y)<=L_k.

Choose independently Z=floor(k-mu)+B, where B is Bernoulli with mean equal to the fractional part of k-mu. Then Z>=0, E(Y+Z)=k and Var(Y+Z)<=mu+(k-mu)=k. Since d_k is nondecreasing, d_k(Y)<=d_k(Y+Z) pointwise. Apply Lemma A3. The padding is only a proof device; the selection rule does not add fictitious requests.

## 3. Universal lower guarantee and its full quantifiers

For an active coordinate i with x_i>0, let Y_i=|R\{i}| conditional on i being active. Three-wise independence implies

    E Y_i=sum_{j!=i}x_j=mu_i,
    Var(Y_i)=sum_{j!=i}x_j(1-x_j)<=mu_i<=k.

Indeed every two other indicators remain independent with their original marginals after conditioning on i. Uniform truncation has conditional retention 1-d_k(Y_i). Lemma A4 proves a conditional guarantee at least 1-L_k. Multiplication by x_i establishes the unconditional guarantee in Theorem A1. Coordinates with x_i=0 satisfy it automatically. The argument uses neither permutation symmetry nor homogeneous marginals. It also extends to laws whose conditional other-coordinate means are at most the corresponding marginal sums and whose conditional variances are at most those means, provided those two conditions hold for each active coordinate.

## 4. Completing a variance budget without changing the limiting loss

The sharpness construction needs exact first and second factorial moments, while (A1) allows a variance inequality. The following elementary device closes that distinction.

**Lemma A5 (finite second-moment completion).**
Let Q be a finite integer-valued law with mean k and second moment m2<=k^2+k. If equality holds, no alteration is required. Otherwise choose an integer H>max(k+1,m2/k). Put

    b=(k^2+k-m2)/(H^2-H*m2/k),
    a=b(H/k-1),
    Q_H=(1-a-b)Q+a delta_0+b delta_H.                       (A6)

The coefficients are nonnegative: a,b>0 and

    a+b=(k^2+k-m2)/(kH-m2)<1.

Direct calculation gives E_QH Y=k and E_QH Y^2=k^2+k. Moreover a+b tends to zero as H tends to infinity. Since 0<=d_k<=1, E_QH d_k tends to E_Q d_k. Rational Q gives rational Q_H. This is a finite-support construction for each chosen H, not an atom at infinity.

A convenient interior moment law H_k is supported on {0,k,2k+1}, with respective masses

    1/(2k+1),  k/(k+1),  k/((2k+1)(k+1)).                 (A7)

These positive masses sum to one, have mean k and second factorial moment k^2. Mixing any exact-moment law from (A6) with an arbitrarily small positive amount of H_k preserves the exact moments and ensures strictly positive masses at the three interpolation nodes 0,k,2k+1.

## 5. Genuine finite three-wise laws with identical marginals

Fix a finite rational law Q with

    EY=k, E[Y(Y-1)]=k^2,

and positive masses at 0,k,2k+1. Such laws approach the objective L_k by Lemma A5 and (A7). For n tending to infinity put p=k/n. Adjust only these three masses so as to obtain Q_n satisfying

    sum_y Q_n(y)=1,
    E_Qn Y=(n-1)p,
    E_Qn[Y(Y-1)]=(n-1)(n-2)p^2.                           (A8)

The coefficient matrix with columns (1,y,y(y-1)) at y=0,k,2k+1 has determinant k(2k+1)(k+1), which is nonzero. The right-hand side converges to (1,k,k^2); therefore the three adjustments tend to zero, Q_n converges coordinatewise to Q, and every Q_n is nonnegative for all sufficiently large n. The support is fixed and lies below n-1 eventually. All quantities are rational.

Let B_n be the Binomial(n-1,p) count law. At each point y in the fixed support of Q_n,

    B_n(y) -> exp(-k) k^y/y! >0,

whereas p Q_n(y)->0. Thus

    B_n(y)-p Q_n(y)>=0                                   (A9)

at every y for all sufficiently large n; off that support the inequality is immediate. This verifies the probability signs point by point. For a completely finite implementation, increase n until (A8) has nonnegative masses, n exceeds the fixed support, and the rational inequalities (A9) all pass. The convergence proof establishes termination. One may also use the elementary bound B_n(y)>=k^y/(2^y y!4^k) whenever n is sufficiently large compared with k and the support, giving a finite computable threshold. No polynomial bound in k for the size of a near-extremal witness is asserted.

For every distinguished label j in [n], define an actual activation law D_j as follows:

* With probability p activate j; independently choose Y according to Q_n and then choose a uniformly random Y-subset of the other n-1 labels.
* With probability 1-p do not activate j; choose the other-label count according to (B_n-p Q_n)/(1-p), then a uniform subset of that size.

The second count law is a probability law by (A9), since its total mass is one. The unconditional activation law on the other n-1 coordinates is exactly the independent Bernoulli(p) product law. Triples not containing j are consequently independent. A pair or triple containing j has all-active probability p times, respectively, E_Qn Y/(n-1) or E_Qn(Y)_2/(n-1)_2, which by (A8) is p^2 or p^3. All coordinate marginals equal p. Inclusion-exclusion then supplies every binary zero/one cell for sets of at most three coordinates. Thus D_j is genuinely three-wise independent, and all n laws have precisely the same fully known marginal vector and total load k.

Now consider any one feasible kernel K used for all D_j. At a fixed active set R, write z_i(R) for its conditional probability of selecting i. Then 0<=z_i(R)<=1 and sum_{i in R}z_i(R)<=min(k,|R|). Averaging the distinguished-coordinate conditional retention over j gives

    (1/n) sum_j Pr_Dj,K(j selected | j active)
      = sum_{s>=1} Q_n(s-1) [1/(n C(n-1,s-1))]
                           sum_{|R|=s} sum_{j in R}z_j(R)
      <= sum_{s>=1}Q_n(s-1) min(1,k/s)
      = 1-E_Qn d_k(Y).                                    (A10)

The equality uses n C(n-1,s-1)=s C(n,s). Hence at least one distinguished coordinate has conditional retention no larger than the right side. Choosing Q near an optimizer of (A1), then n sufficiently large, proves the upper bound alpha_k<=1-L_k. This completes Theorem A1 without exchanging the kernel and distribution quantifiers.

## 6. Threshold, asymptotics, and exact computation

The integer linear bound

    d_k(y)<=y/(4k-2)                                      (A11)

is the established pairwise marginal-only bound. For k>=2, its equality points are y=0,2k-2,2k-1 (with repetitions removed). At mean k, equality in expectation requires support in this set. Its second moment is at least k(2k-2), so its variance is at least k(k-2). For k>=4 this exceeds k, and the compact finite LP cannot achieve equality. Therefore L_k< k/(4k-2), or alpha_k>beta_k. At k=1 and k=2 the point masses at k achieve the respective bounds. At k=3 the masses 1/4,3/4 at 0,4 have mean 3, variance 3 and loss 3/10. This proves the exact threshold assertions.

For the asymptotic upper bound on L_k, set Z=Y-k. Since EZ=0 and EZ^2<=k, E Z_+=E|Z|/2<=sqrt(k)/2. On the integer lattice,

    d_k(Y)<=Z_+/k+1/k,

which follows directly for Z<=-1, Z=0 and Z>=1 by multiplying by the positive denominator k+Z+1. Thus L_k<=1/(2 sqrt(k))+1/k. For the reverse inequality, put m=floor(sqrt(k)) and take Y=k-m,k+m with equal probabilities. This is feasible in (A1) whenever k>=2 (for k=2, m=1); its loss is (m+1)/(2(k+m+1)). This equals 1/(2 sqrt(k))+O(1/k). The finitely many small k do not affect the limit, proving (A3).

For exact computation, enumerate every single support point and every two-point support in {0,...,M_k}, enforcing the mean and second-moment inequality. If an optimal extreme point has the second-moment constraint slack it has at most two support points. If it binds, it has at most three. For an ordered triple a< b< c, the unique candidate masses for the binding case are

    q_a=[k^2+k-(b+c)k+bc]/[(a-b)(a-c)],
    q_b=[k^2+k-(a+c)k+ac]/[(b-a)(b-c)],
    q_c=[k^2+k-(a+b)k+ab]/[(c-a)(c-b)].                    (A12)

Discard negative masses and evaluate the objective exactly; include two- and one-point candidates to cover degeneracy. There are O(k^3) candidates. Their rational numerators and denominators have O(log k) bits up to a constant number of products, so ordinary exact rational arithmetic gives an explicit bit-complexity bound polynomial in k. Independently, a primal distribution and quadratic dual can be checked entirely with rational arithmetic. For an all-integer tail certificate, expand (y+1)Q(y)-(y+1-k) around y=M_k and verify nonnegative polynomial coefficients; when this sufficient test is used it is recorded separately from the general cutoff proof above.

## 7. A reusable conditional-moment planting theorem

**Theorem A6 (finite conditional-law realization).**
Fix an integer r>=2, a distinguished Bernoulli marginal a in (0,1), a finite other-coordinate product law P with marginals x, and any (r-1)-wise independent law Q with those same marginals. Suppose a Q(T)<=P(T) for each other-coordinate active set T. Define

    D(T union {j})=a Q(T),
    D(T)=P(T)-a Q(T).                                    (A13)

Then D is a genuine r-wise independent law with distinguished marginal a and other marginals x. The unconditional law outside j is exactly P. The proof is normalization and the same inclusion-exclusion argument used after (A9). Conversely, every law with product marginal P outside j and conditional law Q given j active necessarily has (A13); the domination condition is therefore necessary as well as sufficient within this class.

For the sparse homogeneous regime a=k/n, suppose a finite count law Q has factorial moments E(Y)_ell=k^ell for ell=1,...,r-1 and has strictly positive masses at r distinct interpolation nodes. Perturb those r masses to the finite binomial targets (n-1)_ell(k/n)^ell, including normalization ell=0. The factorial Vandermonde matrix is nonsingular. For all sufficiently large n the masses stay nonnegative, their fixed support is dominated by B_n/(k/n), and the construction realizes finite r-wise independent laws with identical marginals. Thus every such finite Poisson-moment count law furnishes an operational upper bound on the marginal-only r-wise CRS value through E min(1,k/(Y+1)).

The positivity-at-nodes hypothesis can be enforced without affecting a limiting objective: mix with any finite interior law having the same first r-1 Poisson factorial moments. Such a law exists. To see this, truncate a Poisson(k) distribution beyond an integer H, then restore normalization and the first r-1 factorial moments by adjusting its masses at 0,...,r-1. The discarded tail moments tend to zero, so these adjustments tend to zero and all r original strictly positive masses remain positive for H sufficiently large. All other retained masses stay nonnegative. A rational interior solution exists because the equalities have rational coefficients and right-hand sides; approximate the free positive masses rationally and solve for the r interpolation masses, retaining their strict positivity. No upper bound for arbitrary heterogeneous r-wise laws with r>=4 is inferred from this realization theorem alone.

This theorem concerns exact finite probability laws and information quantifiers. Classical truncated moment duality, exchangeable count constructions, and the special-label method are established tools. The new contribution claimed here is their complete realization in the same-known-marginal information model and the exact all-rank three-wise value in Theorem A1.

## 8. Boundaries

The results are offline. They do not assert an online OCRS guarantee, an exact higher-than-three-wise universal constant, polynomially small extremal support size uniformly in precision, or universal sample complexity. The three-wise information value concerns a universal infimum over all finite ground sets; every displayed sharpness law remains finite. The known-law pairwise/three-wise constant c_k from Parts II–III remains unchanged. General matroid and laminar constraints require separate arguments; Part VIII states a network transfer and a laminar counterexample with their own scopes.

# Part VII. Exact finite-sample contention resolution for hidden-label experiments

## 1. A general finite statistical-selection experiment

Fix integers `n>k>=1` and `0< p<1`. There is an unknown distinguished label `i in [n]`. Under law `D_i`, the active set is generated as follows:

* with probability `1-p`, choose an integer `S` with a known law `q` on `{0,...,n-1}`, and then a uniformly random `S`-subset of `[n]\{i}`;
* with probability `p`, choose an integer `T` with a known law `h` on `{1,...,n}`, and then a uniformly random `T`-subset containing `i`.

Assume

\[
 E_q S=E_h(T-1)=(n-1)p.                     \tag{1.1}
\]

Thus every label has marginal `p`, in every `D_i`. No independence assumption is needed for the general theorem. A sufficient and necessary additional condition for pairwise independence of the ordinary labels is

\[
(1-p)E_q[S(S-1)]+pE_h[(T-1)(T-2)]
  =(n-1)(n-2)p^2.                         \tag{1.2}
\]

Special/ordinary pairs already have joint mass `p^2` by (1.1). Hence (1.1) and (1.2) imply genuine binary pairwise independence, including every cell of each pair.

The learner knows the entire family, including `p,q,h`, but not `i`. It receives `N` iid whole-set samples `Z=(R_1,...,R_N)` from one fixed `D_i`, followed by an independent test set `R` from the same law. An arbitrary randomized learner returns a subset of `R` of size at most `k`. Define its balance as

\[
 b(K)=\min_{i,j\in[n]}\Pr_{D_i^N,D_i,K}(j\text{ selected})/p,
 \qquad V_N=\sup_K b(K).                  \tag{1.3}
\]

Training randomness is averaged. This is not a high-probability guarantee about the learned kernel conditional on its training data. Define the expected available capacity

\[
 \tau=(1-p)E_q\min(k,S)+pE_h\min(k,T),
 \qquad A=\tau/(np).                    \tag{1.4}
\]

Every learner has balance at most `A`. Indeed, under any fixed `D_i`, the sum of its unconditional selection probabilities is at most `tau`, while all `n` marginal probabilities equal `p`.

### Theorem 1. Exact two-orbit minimax reduction

Consider a uniform prior on the hidden label. In the *special-test experiment*, draw `i` uniformly, draw `Z~D_i^N`, and independently draw the test set from the conditional law `H_i=D_i(.|i active)`. Let `w_i(z)=D_i^N(z)` (any common positive normalization may be used). Given an observed `(z,R)`, the posterior mass of a possible special label `j in R` is

\[
 \pi_j(z,R)=\frac{w_j(z)}{\sum_{a\in R}w_a(z)}.       \tag{1.5}
\]

The denominator is positive almost surely in this experiment. Put `m(R)=min(k,|R|)`. Let `G_N^+` be the expected sum of the `m(R)` largest posterior masses among labels in `R`, and `G_N^-` the expected sum of the `m(R)` smallest. Then

\[
\boxed{V_N=\min\left\{G_N^+,\ A,
       \frac{\tau-pG_N^-}{(n-1)p}\right\}.}         \tag{1.6}
\]

An optimal learner is a mixture of two feasible permutation-equivariant rules: select the `m(R)` largest or the `m(R)` smallest weights `w_j(z)` among active labels, with uniformly randomized ties. This does not require identifying the hidden label.

**Proof.** Formula (1.5) follows because, for `|R|=t` and every `j in R`,
`H_j(R)=h_t/binom(n-1,t-1)` is the same number; labels outside `R` have zero special-test likelihood. This proves that the top-weight rule maximizes average special-label retention, and the bottom-weight rule minimizes it among full-utilization rules. Uniform tie randomization makes both rules equivariant under all label permutations.

For an equivariant full-utilization rule, write `g` for the special label's conditional retention. All special labels have this same `g`, and, for each fixed hidden label, all `n-1` ordinary labels have the same retention `u`. Counting all selected labels gives the exact identity

\[
 pg+(n-1)pu=\tau,
 \qquad u=(\tau-pg)/((n-1)p).                      \tag{1.7}
\]

The two extreme rules attain `g=G_N^-` and `g=G_N^+`; their mixtures attain every intervening `g`. The increasing function `g` and decreasing affine function in (1.7) cross at `g=A`. Maximizing their minimum over this interval gives (1.6): if `A` lies inside the interval, mix to obtain `g=u=A`; if the interval lies below `A`, use its right endpoint; if it lies above `A`, use its left endpoint.

For completeness, no nonequivariant or non-full-utilization learner can do better. Its worst retention is bounded by its average special retention, hence by `G_N^+`. It is bounded by the total-capacity bound `A`. Finally, its worst retention is bounded by the average ordinary retention under the uniform hidden-label prior. Adding arbitrary active labels to fill capacity cannot decrease any ordinary retention. Among full-utilization rules, maximizing average ordinary retention is equivalent, by total expectation, to minimizing average special retention, whose value is `G_N^-`. Thus the third upper bound in (1.6) also holds for every learner. The explicit equivariant mixture attains the common upper bound. QED.

The usual symmetrization can alternatively be made explicit: choose a uniform random permutation, relabel all training/test sets, apply the proposed kernel, then undo the permutation. Each resulting orbit-averaged coordinate guarantee is at least the original worst coordinate guarantee. Formula (1.6) does not silently exchange a maximum with an expectation.

## 2. Recognizable count layers and a closed finite formula

Assume, in addition, that the *total-size* supports of `q` and `h` are disjoint:

\[
 q_s h_s=0\quad\hbox{for every }s,                 \tag{2.1}
\]

where `q_n=h_0=0`. Thus the size of a training set tells us whether its hidden label is absent or present. Define the compatible-label set

\[
C(z)=\bigcap_{t:|R_t|\in\operatorname{supp}(q)}([n]\setminus R_t)
       \ \cap\!
       \bigcap_{t:|R_t|\in\operatorname{supp}(h)}R_t.       \tag{2.2}
\]

The empty intersection is `[n]`. Under `D_i`, label `i` always belongs to `C`. All labels in `C` have exactly the same likelihood and all others have zero likelihood: each sample contributes the same count-dependent factor for every compatible label. Thus the special-test posterior is uniform on `C(z) intersect R`.

Write falling factorials `(a)_l=a(a-1)...(a-l+1)`, with `(a)_0=1`. For `1<=l<=n-1`, define

\[
a_l=(1-p)\sum_{s=0}^{n-1}q_s
          \frac{\binom{n-1-l}{s}}{\binom{n-1}{s}}
       +p\sum_{t=1}^{n}h_t\frac{(t-1)_l}{(n-1)_l},
\qquad a_0=1.                                    \tag{2.3}
\]

Binomial coefficients with an impossible lower index are zero. All summands are probabilities. For any `l` specified alternatives to the true label, `a_l` is the probability that **one** training sample leaves every one of these alternatives compatible. Consequently `a_l^N` is the survival probability after `N` samples.

Conditional on a positive test size `T=t`, let `B=|(C intersect R)\{i}|`, so `0<=B<=t-1`. Then

\[
 E\binom{B}{l}=\binom{t-1}{l}a_l^N,
 \quad 0\le l\le t-1.                             \tag{2.4}
\]

Indeed, every `l`-subset of the `t-1` other labels in the independent uniform test set survives the training with probability `a_l^N`. The exact distribution is

\[
P_{t,N}(b)=\binom{t-1}{b}
 \sum_{l=0}^{t-1-b}(-1)^l\binom{t-1-b}{l}a_{b+l}^N.
                                                               \tag{2.5}
\]

This is ordinary finite binomial inversion of (2.4); equivalently, expand
`E z^B=sum_l E binom(B,l)(z-1)^l` and extract the coefficient of `z^b`.
The expression is nonnegative because it equals the distribution of the actual compatible-set intersection. At `N=0`, every `a_l^0` is interpreted as one, including when `a_l=0`; it gives `B=t-1` as required.

### Corollary 2. Exact rational minimax computation

Under (2.1), the quantities in Theorem 1 are

\[
 G_N^+=\sum_t h_t\sum_{b=0}^{t-1}P_{t,N}(b)
                         \min\{1,k/(b+1)\},                    \tag{2.6}
\]

\[
 G_N^-=\sum_t h_t\sum_{b=0}^{t-1}P_{t,N}(b)
               \frac{(\min(k,t)-t+b+1)_+}{b+1}.                 \tag{2.7}
\]

The top rule first chooses compatible active labels, uniformly if there are too many, then fills remaining slots from other active labels. The bottom rule does the reverse. Formula (2.7) counts the number of compatible labels forced into a full output after all `t-b-1` incompatible active labels have been used. These formulas, (2.3), (2.5), and (1.6) give the exact finite value. For rational count laws, they involve only rational arithmetic; there is no asymptotic or floating-point premise.

The sample update is the set intersection (2.2), requiring `O(Nn)` elementary label operations; a test decision requires `O(n)` operations. The finite expression uses polynomially many terms in `n` and exact rational exponentiation. The bit length can grow linearly in `N` and the input bit size, so this is not a strongly polynomial claim independent of `N`'s encoding.

### An independent hypergeometric evaluation

There is a second exact algorithm which does not use binomial inversion. Conditional on the true label, let `c=|C|` and `u=c-1`. A negative sample of size `s` changes `u` to

\[
 u-H,\qquad H\sim\operatorname{Hypergeom}(n-1,u,s),
                                                               \tag{2.8}
\]

and a positive sample of total size `t` changes it to

\[
 H,\qquad H\sim\operatorname{Hypergeom}(n-1,u,t-1).               \tag{2.9}
\]

Mix these transitions with weights `(1-p)q_s` and `p h_t`, starting from `u=n-1`. Conditional on the final `u` and test size `t`, the variable `B` is hypergeometric with parameters `(n-1,u,t-1)`. This yields (2.6) and (2.7) by an ordinary finite Markov chain. The eigenfunction relation behind (2.4) is

\[
 E\left[\binom{U_{r+1}}l\mid U_r=u\right]
    =a_l\binom ul.                                            \tag{2.10}
\]

For each specified `l`-subset of the `u` current alternatives, the next sample retains it with probability `a_l`. Thus the binomial-moment formula is an exact spectral computation for a real finite chain, not a surrogate independent-survival model.

## 3. Applying the theorem to the same-marginal PI family

Fix `k>=2`, `n>=2k(k+1)`, `p=k/n`, `m=(n-1)p`, and `r=2k-1`. Define

\[
 \alpha=m/r,\quad
 w_k=mp/(1-p),\quad
 w_{k+1}=\frac{m[1-(k+1)p]}{(k+1)(1-p)},\quad
 w_0=\frac{1-kp}{(k+1)(1-p)}.                    \tag{3.1}
\]

Take `q` on `{0,k,k+1}` with these weights, and `h_1=1-alpha`, `h_{2k}=alpha`. The layers are disjoint when `k>=2`. Parts IV–V prove positivity, normalization, and (1.1)–(1.2), so these are genuine PI distributions with exactly the same known marginals. Their construction is not new here. The rank-one case has overlapping layers and a degenerate identical-family interpretation; it is excluded from the closed calculation below rather than silently put through (2.1).

For `1<=l<=r`, equation (2.3) becomes

\[
 a_l=(1-p)\left[w_0+w_k\frac{\binom{n-1-l}{k}}{\binom{n-1}{k}}
        +w_{k+1}\frac{\binom{n-1-l}{k+1}}{\binom{n-1}{k+1}}\right]
       +p\alpha\frac{(r)_l}{(n-1)_l}.                         \tag{3.2}
\]

Put

\[
 \tau=(1-p)k(w_k+w_{k+1})+p[1-\alpha+\alpha k],
 \qquad A_{k,n}=\tau/k.                                      \tag{3.3}
\]

### Theorem 3. Exact finite-sample frontier of the PI family

The best possible common conditional retention over **every hidden law and every label** is

\[
\boxed{V_{k,n,N}=\min\{G_{k,n,N},A_{k,n}\},}                  \tag{3.4}
\]

where

\[
G_{k,n,N}=1-\alpha
 \sum_{l=k}^{2k-1}(-1)^{l-k}
 \frac{\binom{2k-1}l\binom{l-1}{k-1}}{l+1}\,a_l^N.          \tag{3.5}
\]

The learner is the compatible-first rule, mixed with uniform truncation when needed to make the special and ordinary retention probabilities equal. In particular, (3.4) is an exact minimax theorem for the announced finite family, and not merely an upper bound on the special label or a statement about an infeasible coordinate vector.

**Proof.** Given an overloaded test, put `B=|C intersect R|-1`. The loss of the top rule is
`h_k(B)=(1-k/(B+1))_+`; singleton tests incur zero loss. Thus
`G=1-alpha E h_k(B)`. The Newton expansion of this loss is

\[
 h_k(b)=\sum_{l=k}^{b}(-1)^{l-k}
                \frac{\binom{l-1}{k-1}}{l+1}\binom bl.       \tag{3.6}
\]

To verify it, the forward difference at zero is
`sum_{j=k}^l(-1)^(l-j)binom(l,j)(1-k/(j+1))`.
Using the two alternating-binomial identities
`sum_{j=k}^l(-1)^(l-j)binom(l,j)=(-1)^(l-k)binom(l-1,k-1)`
and
`sum_{j=k}^l(-1)^(l-j)binom(l,j)/(j+1)
 =(-1)^(l-k)binom(l,k)/(l+1)`,
its value is
`(-1)^(l-k)[binom(l-1,k-1)-k binom(l,k)/(l+1)]
 =(-1)^(l-k)binom(l-1,k-1)/(l+1)`.
The differences of orders below `k` are zero. This proves (3.6).
Taking expectations and using (2.4) proves (3.5).

Uniform truncation has special-label retention `g_0=1-alpha/2`. Direct algebra gives

\[
A_{k,n}-g_0=
\frac{(k-1)(n-1)(2k^2+kn+2k-2n)}
 {2n^2(k+1)(2k-1)}\ge0.                                    \tag{3.7}
\]

The numerator is nonnegative for `k>=2`. Since a learner can ignore the samples, `G_N^-<=g_0<=A`; hence the third upper bound in (1.6) is at least `A`. This reduces (1.6) to (3.4).

More explicitly, if `G<=A`, use the top rule: by (1.7) every ordinary label then has retention at least `A`, and every special label has retention `G`. If `G>A`, mix top rule and uniform truncation with top-rule probability `(A-g_0)/(G-g_0)`. The special retention is exactly `A`, and (1.7) makes all ordinary retentions exactly `A`. If both endpoints coincide, use either rule. All mixing coefficients lie in `[0,1]`. QED.

At zero samples, (3.5) gives `G_0=1-alpha/2=beta_k+nu_k p`, recovering the exact unknown-law family obstruction in Part IV. As `N` increases, `G_N` is nondecreasing: each compatible set shrinks, so the compatible-first special inclusion probability cannot decrease on any coupled sample sequence.

### Finite exact attainment of this family's known-law optimum

For every fixed admissible `k,n`, `a_l<1` for `l>=1`: the positive singleton observation has probability `p(1-alpha)>0` and eliminates every alternative. Thus `G_N` tends to one. Also `A<1` because positive mass lies in the empty active set and in an overloaded set. Therefore there is a finite integer

\[
 N^*_{k,n}=\min\{N:G_{k,n,N}\ge A_{k,n}\}                   \tag{3.8}
\]

after which the exact all-coordinate balance equals `A`, the optimal full-law value of this family. The full-law value follows by taking the same mixture with a rule that knows and always prioritizes the special label. This statement concerns a known finite candidate family; it does not assert exact learnability of an arbitrary unknown PI law from finitely many samples.

## 4. Exact sparse-sampling scaling limit

Fix `k>=2`, let `n` tend to infinity through admissible integers, and let `N=N(n)` satisfy `Np=Nk/n -> c>=0`. For fixed `l>=1`, expansion of (3.2) gives

\[
a_l=1-(l+1)p+O_k(p^2),\qquad a_l^N\longrightarrow e^{-(l+1)c}.
                                                               \tag{4.1}
\]

To check the expansion without an uncontrolled approximation, for fixed `s,l` the ratio
`binom(n-1-l,s)/binom(n-1,s)=1-ls/(n-1)+O_{k,l}(n^-2)` is a finite product of `s` factors. Its `q`-average is `1-lp+O_k(p^2)` by `E_q S=m`. Multiplication by `1-p` contributes the additional `-p`. The positive term in (3.2) is `O_k(p^2)` for `l>=1`. Taking logarithms yields (4.1); if `c=0`, the same conclusion follows from `N(1-a_l)->0`.

Set `q=exp(-c)`, let `B_k~Binomial(2k-1,q)`, and write

\[
 F_k(c)=1-\frac{k}{2k-1}\,q\,
       E\left(1-\frac{k}{1+B_k}\right)_+.                   \tag{4.2}
\]

### Theorem 4. Limiting minimax curve

\[
\boxed{\lim_{n\to\infty}V_{k,n,N(n)}
       =\min\left\{F_k(c),\frac{k}{k+1}\right\}.}            \tag{4.3}
\]

**Proof.** We have `alpha->k/(2k-1)` and `A_{k,n}->k/(k+1)`. Substitute (4.1) in the finite sum (3.5), and use the Newton expansion (3.6) and the binomial moments `E binom(B_k,l)=binom(2k-1,l)q^l`. This gives (4.2) and then (4.3). QED.

The factor `q` in (4.2) records the probability of no training sample containing the hidden label in this scaling limit. Even on that event, ordinary samples eliminate alternatives. Their surviving fraction is `q`, giving the binomial variable in (4.2). A mere positive-signal detection calculation would miss this negative information and would not produce the exact curve.

An equivalent finite expression, useful for stable numerical evaluation, is

\[
 qE\left(1-\frac{k}{1+B_k}\right)_+
   =q\Pr(B_k\ge k)-\frac12\Pr(C_k\ge k+1),
 \qquad C_k\sim\operatorname{Binomial}(2k,q).                \tag{4.4}
\]

This follows from
`binom(2k-1,b)/(b+1)=binom(2k,b+1)/(2k)` and the binomial probabilities. It is an identity, not a tail approximation.

### Corollary 5. High-rank transition and an all-PI impossibility

Taking the further limit `k->infinity` after the limit in Theorem 4 gives

\[
\boxed{\lim_{k\to\infty}\lim_{n\to\infty}V_{k,n,\lfloor cn/k\rfloor}
 =\min\{1,\tfrac54-\tfrac12 e^{-c}\}.}                     \tag{4.5}
\]

In particular the limiting curve reaches one at `c=log 2`; below this scale the unavoidable limiting loss is `e^{-c}/2-1/4`.

**Proof.** If `q>1/2`, the binomial law of large numbers gives
`(1-k/(1+B_k))_+ -> 1-1/(2q)` in probability; boundedness gives convergence of expectations. If `q<1/2`, the positive part tends to zero. If `q=1/2`, `B_k/k->1` and the same bounded argument again gives zero. Since `k/(2k-1)->1/2` and the ceiling `k/(k+1)->1`, (4.5) follows. QED.

The order of limits is explicit. No growing-rank uniform remainder estimate or simultaneous `k,n` theorem is being asserted. Because every law in this family is PI, (3.4), (4.3), and (4.5) are upper bounds on the balance of a learner required to work for **all** PI laws with the supplied equal marginals. They are achieved only for the known hidden-label family. The logarithmic gap in the sufficient sample bound in Part IX for unrestricted PI laws remains open.

For a fixed limiting target `gamma in (3/4,1)`, the iterated-limit necessary sample coefficient is

\[
 c\ge-\log(5/2-2\gamma).                                  \tag{4.6}
\]

A balance tending to one requires a coefficient at least `log 2` in this iterated regime. This is sharper than the linear-TV obstruction in Part V, while making no global sample-optimality claim.

# Part VIII. Capacitated compatibility networks and a laminar obstruction

Independent routing is the established construction of [G, Section 6]. The conclusions here concern the exact local information profiles and the finite nested-capacity obstruction.

## 1. Finite model

Let I be a finite set of requests, J a finite nonempty set of resources, and E a subset of I times J. Resource j has a positive integer capacity k_j. A feasible output consists of selected requests S and a map a:S→J with (i,a(i)) in E and at most k_j selected requests mapped to j. Each request uses exactly one compatible resource when selected. This is a model of alternative resources, not a model in which one request simultaneously consumes several resources.

The finite activation law D is a law of R⊆I. Put x_i=P(i∈R). Assume a feasible nonnegative flow f=(f_ij) exists with

    f_ij=0 outside E,   Σ_j f_ij=x_i,   Σ_i f_ij≤k_j.               (ST.1)

This condition is equivalent to x belonging to the convex hull of feasible request-incidence vectors. To see the direction needed here directly, write x as a convex combination of feasible assignments and average their assignment matrices. Conversely the standard bipartite-flow network has integral capacities for indicator inputs, and its projection describes the assignment polytope. For rational x a feasible f can be found by one rational max-flow computation; the theorem can also take f as part of its input.

Choose independent random labels Y_i, independent also of R, with

    P(Y_i=j)=f_ij/x_i  when x_i>0.

The label of a zero-marginal request is irrelevant and may be omitted. Define

    R_j={i∈R:Y_i=j}.

Each active request is routed to exactly one resource. Its routed indicator Z_ij=1_{i∈R_j} has marginal f_ij.

**Lemma ST.1 (preservation of limited independence).** If the original distinct-request indicators are q-wise independent, then for each j their routed indicators are q-wise independent, with the exact routed marginals f_ij. If the original indicators only have pairwise nonpositive covariances, each routed family has that property too.

**Proof.** For distinct i_1,...,i_t, t≤q,

    E Π_l Z_{i_l,j} = E Π_l 1_{i_l∈R} · Π_l P(Y_{i_l}=j)
                    = Π_l x_{i_l} · Π_l f_{i_l,j}/x_{i_l}
                    = Π_l f_{i_l,j}.

If one involved marginal is zero, both sides vanish. Factorization of inclusion probabilities for every subcollection gives every binary cell probability by inclusion–exclusion, hence full q-wise independence. Replacing equality at t=2 by the assumed inequality proves the last claim. No independence between different resources is required. ∎

## 2. Exact known-law and marginal-only guarantees

Use the constants c_k,t_k,beta_k,nu_k from Parts II and IV:

    c_k=1−[k+b(b+1)]/[2k(2b+1)],   t_k=1/[2(2b+1)],
    b=ceil(sqrt(k))−1,
    beta_k=1−k/(4k−2),   nu_k=1/(4k−2).

**Theorem ST.2 (sharp capacity-profile transfer).** For every finite compatibility network, every feasible flow (ST.1), and every pairwise-independent activation law:

(a) If D is known, a feasible randomized assignment exists with

    P(i selected) ≥ Σ_j [c_{k_j} f_ij+t_{k_j} f_ij²].             (ST.2)

The same assertion holds under pairwise nonpositive covariances.

(b) If only x is known, one randomized assignment kernel depending on x,E,k and f, but not on D, works simultaneously for all PI laws with that x and satisfies

    P(i selected) ≥ Σ_j [beta_{k_j} f_ij+nu_{k_j} f_ij²].         (ST.3)

(c) Fix any nonempty finite capacity list (k_j) and allow arbitrary finite request sets and compatibility graphs. The exact universal balance constants over this class are

    c_* = min_j c_{k_j}       in the known-law PI model,
    beta_* = min_j beta_{k_j} in the marginal-only PI model.     (ST.4)

The known-law constant remains c_* if the activation laws are required to be three-wise independent.

**Proof.** By Lemma ST.1, the marginal load at resource j is at most k_j and its routed indicators satisfy the required independence condition. In (a), apply the uniform known-law theorem in Part II to the induced finite law of R_j. Denote its local output by S_j. In (b), choose a uniformly random min(k_j,|R_j|)-subset, which is exactly the marginal-only kernel in Part IV. Local randomization can be independent between resources. Define the global output as the disjoint union of the S_j and assign members of S_j to j. Feasibility follows because R_j are disjoint and |S_j|≤k_j. For each i the selection events {i∈S_j} are mutually exclusive, so their probabilities add and give (ST.2) and (ST.3). This argument does not condition on the entire vector of routing labels before applying the uniform theorem: it applies that theorem to each induced unconditional routed law, whose marginals and independence were explicitly proved. This distinction avoids assuming independence properties after arbitrary conditioning.

Discarding the quadratic terms gives the two lower bounds in (ST.4). For each upper bound choose a resource j_* attaining the respective minimum and connect every request only to that resource. Leave the other resources unused. Then every global rule is a capacity-k_{j_*} uniform rule. The finite sharpness families in Parts II–IV therefore rule out every larger universal constant. For known-law three-wise activation use the three-wise sharpness family in Part III at j_*, while the pairwise lower bound continues to apply. All sharpness witnesses are actual finite subset laws; no limit law on an infinite ground set is used as an instance. ∎

**Remarks.**

1. The topology may have arbitrary overlap among compatibility neighborhoods. A request can be matched to any one of these resources; this is different from the overlapping simultaneous-capacity constraints in Appendix B.
2. The exact statement is a minimax theorem over all networks with a fixed capacity profile. It does not claim that a particular network's optimum equals c_* or beta_*. A fully connected network can be strictly easier.
3. The flow-dependent quadratic demands are certified lower bounds, not a characterization of the full attainable demand region. For d_i=|{j:f_ij>0}|, Cauchy–Schwarz yields the optional bound Σ_j t_{k_j}f_ij²≥(min_j t_{k_j})x_i²/d_i. No sharpness of this network-specific correction is asserted.
4. Known-law implementation inherits the explicit-support computational model of Part II. The marginal-only algorithm needs only a feasible flow, independent categorical routing and uniform truncation, and is polynomial in the explicitly given graph and input bit representation. Neither result asserts a polynomial algorithm for a succinct exponentially large joint-law description.

## 3. General local-profile and sample transfer

The preceding proof is not specific to c_k or beta_k.

**Theorem ST.3 (local-profile transfer).** Suppose a family of local kernels for capacity k and q-wise-independent input with marginal vector z guarantees, for every coordinate i,

    P(i selected)≥ z_i h_k(z_i),                               (ST.5)

where the information supplied to the local kernel is explicitly specified. If the corresponding information can be supplied for each routed law, the compatibility network admits a global kernel satisfying

    P(i selected)≥ Σ_j f_ij h_{k_j}(f_ij).                      (ST.6)

If each local kernel only needs routed marginals, the global kernel only needs x, the compatibility graph, capacities and f. If each uniform capacity k has exact universal marginal-only constant a_k under q-wise independence, then the network class with fixed capacity profile has exact universal constant min_j a_{k_j}.

**Proof.** Lemma ST.1 and the disjoint union argument prove the lower bound. For the exact class constant, embed a finite nearly sharp uniform instance in a single resource minimizing a_{k_j}, exactly as in Theorem ST.2. ∎

Applying Theorem A1 of Part VI gives the exact three-wise marginal-only compatibility-network constant min_j alpha_{k_j}. This implication does not assume monotonicity of alpha_k.

**Theorem ST.4 (sample reuse without a resource-count penalty in expectation).** Suppose a local learning algorithm for capacity k, known marginal vector z, and N iid samples from its unknown q-wise-independent activation law outputs a random feasible test kernel. Suppose its guarantees are stated in expectation over training and its own randomization as

    E_training P_test(i selected | trained kernel)≥G_{k,N,i}(z).

From N iid full-network activation samples, one can implement all local algorithms and obtain simultaneously

    E_training P_test(i selected | trained global kernel)
       ≥ Σ_j G_{k_j,N,i}(f_{·j}).                              (ST.7)

The number of full-network activation samples is N, not N|J|. The training data used at different resources need not be independent.

**Proof.** Independently route every request in each training sample with fresh categorical coins of probabilities f_ij/x_i. The routed samples at any fixed resource are iid draws from that resource's induced law. Independently route the test realization with fresh coins; it is independent of all training data. Supply the N routed samples and the known vector f_{·j} to the j-th local learner. Each local expectation guarantee is therefore valid. The outputs are feasible and disjoint on every test realization; linearity of expectation and addition of the mutually exclusive per-request routing events give (ST.7). Cross-resource dependence does not appear in this calculation. No simultaneous high-probability guarantee is asserted; obtaining one from local confidence statements is a separate step. ∎

## 4. A finite laminar obstruction to preserving the best local constant

The compatibility theorem cannot be extended by simply replacing alternative resources by simultaneous nested capacity constraints.

Fix an integer N≥16. Partition 5N requests into five groups B_1,...,B_5, each of size N. Each group has capacity 2 and their union has capacity 3. This is a depth-two laminar matroid. Every request will have marginal

    p=3/(5N).

Generate R by one of four disjoint types. In types A, B and C, choose one of the five groups uniformly and then choose a uniform subset of the indicated size inside that group. In type D, choose one request uniformly and independently from each of the five groups.

| Type | Activation counts across groups | Probability |
|---|---|---|
| A | a permutation of (1,0,0,0,0) | a_N=19/50−3/(10N) |
| B | a permutation of (3,0,0,0,0) | b_N=11/50+9/(10N) |
| C | a permutation of (4,0,0,0,0) | c_N=1/25−3/(5N) |
| D | (1,1,1,1,1) | d_N=9/25 |

**Theorem ST.5 (exact finite loss caused by a nested capacity).** The law above is a genuine finite pairwise-independent law with all marginals p and feasible marginal load. Its best possible balance, even when the full joint law is known, is exactly

    gamma_N=33/50+1/(10N).                                    (ST.8)

For N>15, gamma_N<2/3. In particular N=30 yields gamma_30=199/300<2/3. The best local baseline among its defining capacities is min(c_2,c_3)=2/3; thus applying that minimum to an arbitrary laminar family is false.

**Proof.** All four probabilities are nonnegative for N≥15, and their sum is one. They therefore define an actual finite law by the specified subset sampling. The construction is invariant under permuting groups and under independent permutations inside each group, so all 5N request marginals are equal. Its expected count is

    E|R| = a_N+3b_N+4c_N+5d_N =3,

hence each marginal is p. Each group has expected count 3/5≤2, and the union has expected count 3, so the marginal vector satisfies every capacity constraint.

Let C_j=|R∩B_j|. For a fixed group,

    E[C_j(C_j−1)] = (6b_N+12c_N)/5
                  = (9/25)(1−1/N).

For two distinct requests in that group, symmetry gives joint inclusion probability

    E[C_j(C_j−1)]/[N(N−1)] =9/(25N²)=p².

For different groups j and l, both have positive counts simultaneously only in type D; therefore

    E[C_j C_l]=d_N=9/25,

and any specified cross-group pair has inclusion probability d_N/N²=p². These pairwise inclusion probabilities, together with the marginals, imply all four binary cells factor and establish genuine pairwise independence.

The maximum feasible cardinality is 1,2,2,3 respectively in types A,B,C,D. Consequently

    E rank(R) = a_N+2b_N+2c_N+3d_N =99/50+3/(10N).

If a kernel had balance gamma, its expected selected cardinality would be at least gamma Σ_i p=3gamma. The rank upper bound therefore gives gamma≤gamma_N. Equality is attained by retaining the singleton in A, a uniform two-subset in B and C, and a uniform three-subset in D. The entire resulting kernel is invariant under the transitive action on all requests and attains the maximum cardinality in every outcome. Every request thus has the same selection probability E rank(R)/(5N), and its conditional selection probability is gamma_N. ∎

The construction is not three-wise independent and is not claimed to be. It disproves a natural lossless PI laminar extension, not the local-union guarantee in Appendix B. Nor does it determine the worst-case value over all laminar matroids.

# Part IX. Learning feasible rules from whole-set samples

## 1. Purpose and prior work

Parts II–V determine what is achievable with the joint law and prove a sample obstruction when that law is unknown. This part gives a positive learning guarantee: whole-set iid samples and the known marginal vector suffice to learn an explicit mixture of priority rules approaching any specified feasible positive demand vector. For the sharp PI demand vector, the sample count is proportional to the inverse of the smallest positive marginal, up to a logarithm of the number of coordinates and the usual squared error dependence.

The method is a direct application of the classical multiplicative-weights potential argument [AHK]. Chekuri, Vondrak and Zenklusen [CVZ, Section 4.2, Theorem 4.3 and Appendix C] already construct near-optimal contention-resolution schemes from weighted independent-set optimization, sampling and LP duality. Their product-distribution setting permits the conditional-sampling factorization in Proposition C.1. Here the input consists of unconditional samples of the entire correlated active set. We state the corresponding explicit dependence on the smallest positive marginal and implement every output as a distribution over actual priority rules. This is an operational consequence of the manuscript and established learning methods, not a separate foundational novelty claim.

## 2. A general demand-learning theorem

Fix a finite ground set E, an integer capacity k>=1, and an unknown law D on subsets of E. Its marginals x_i=Pr(i in R) are known. Let E_+={i:x_i>0} and m=|E_+|. Zero-marginal coordinates can be omitted: they never occur under D and their required demand is zero. If m<=k, selecting every active positive-marginal coordinate already meets any demand below x and needs no training. Thus consider m>k, in particular m>=2.

Suppose the learner is given positive numbers d_i<=x_i for i in E_+, and that D admits a feasible randomized rule with selection probabilities at least d_i simultaneously. The learner is not given that rule or D. Define

\[
d_*=\min_{i\in E_+}d_i,\qquad
L=\max_{i\in E_+}\frac{x_i}{d_i^2}.
\]

Given N>=1 iid training sets R_1,...,R_N drawn from D, and a step size 0< eta<=d_*/2, the algorithm below constructs a feasible kernel K_Z, where Z is the training vector, such that for every i in E_+,

\[
\mathbb E_Z\Pr_{R,K_Z}(i\text{ is selected})
\ \ge\
d_i\left(1-\frac{\log m}{\eta N}-\eta L\right).
\tag{L1}
\]

The test set R is an independent fresh draw from the same D. This is an expectation over training, test and the output kernel's randomness. It is not a claim that every training outcome, or even one high-probability training event, simultaneously attains the displayed bound.

The algorithm depends only on the known d, k and the training sets. The proof uses feasibility of d; it does not supply that feasibility to the algorithm as an oracle. Consequently the same learner works for every D for which that demand is feasible.

## 3. Exact algorithm

Initialize u_1(i)=1 for each i in E_+. At each round t=1,...,N:

1. Before observing R_t, form a total order sigma_t of E_+ by decreasing u_t(i)/d_i, with ties broken by a fixed label order. Save this order.
2. Read R_t and select the first min(k,|R_t intersect E_+|) active elements in sigma_t. Call that selected set I_t, and put Y_t(i)=1{i in I_t}.
3. Update
\[
u_{t+1}(i)=u_t(i)\left(1-\eta\,\frac{Y_t(i)}{d_i}\right).
\tag{L2}
\]

The update factor belongs to [1/2,1], so all weights remain strictly positive.

To process a fresh test set R, draw J uniformly from {1,...,N}, independently of the training and test data, and output the first k active elements according to the saved order sigma_J. For every fixed training vector this is an actual finite stochastic kernel: each row is the equally weighted mixture of N deterministic feasible outputs. Coincident outputs simply receive their combined mass.

Only the orders computed **before** their own training observations are saved. Saving an order formed after observing R_t would invalidate the conditional-expectation step below.

## 4. Proof of the general theorem

Write W_t=sum_i u_t(i), alpha_t(i)=u_t(i)/W_t, and g_t(i)=Y_t(i)/d_i. Let F_(t-1) denote all preceding training sets. The weights and sigma_t are measurable with respect to F_(t-1), and R_t is independent of F_(t-1).

For fixed weights, the priority rule maximizes sum_i alpha_t(i)1{i in I}/d_i among all feasible subsets I of any realized R. If K_D is any feasible witness for the demand vector, pointwise maximality and then expectation give

\[
\mathbb E\!\left[\sum_i\alpha_t(i)g_t(i)\mid
\mathcal F_{t-1}\right]
\ge
\sum_i\frac{\alpha_t(i)}{d_i}
\Pr_{D,K_D}(i\text{ is selected})
\ge1.
\tag{L3}
\]

No knowledge of K_D is used in forming sigma_t. In addition, since I_t is contained in R_t, for each fixed comparison coordinate i,

\[
\mathbb E[g_t(i)^2\mid\mathcal F_{t-1}]
=
\frac{\Pr(i\in I_t\mid\mathcal F_{t-1})}{d_i^2}
\le\frac{x_i}{d_i^2}\le L.
\tag{L4}
\]

The second-order term here is a bound for the comparison coordinate, not an incorrectly substituted weighted second moment.

The update gives exactly
W_(t+1)/W_t=1-eta sum_i alpha_t(i)g_t(i).
Because 0<=eta g_t(i)<=1/2, this ratio is positive. The inequality log(1-z)<=-z yields

\[
\log(W_{N+1}/m)
\le-\eta\sum_{t=1}^N\sum_i\alpha_t(i)g_t(i).
\tag{L5}
\]

For 0<=z<=1/2 we also have log(1-z)>=-z-z^2. Indeed the derivative of log(1-z)+z+z^2 is z(1-2z)/(1-z)>=0 and its value at zero is zero. Since W_(N+1)>=u_(N+1)(i), we obtain

\[
\log(W_{N+1}/m)
\ge-\eta\sum_{t=1}^Ng_t(i)
-\eta^2\sum_{t=1}^Ng_t(i)^2-\log m.
\tag{L6}
\]

Combining (L5) and (L6), dividing by eta, and taking expectations proves

\[
N\le
\mathbb E\sum_{t=1}^Ng_t(i)
+\eta NL+\frac{\log m}{\eta}.
\tag{L7}
\]

Finally let pi_t denote the deterministic priority rule saved in round t. Since it is fixed before R_t and a fresh test set has the same law independently of all training,

\[
\mathbb E_Z\Pr_{R,K_Z}(i\text{ is selected})
=
\frac1N\sum_{t=1}^N
\mathbb E_Z\Pr_R(i\in\pi_t(R))
=
\frac1N\sum_{t=1}^N\mathbb E[Y_t(i)].
\tag{L8}
\]

Multiplying (L7), after rearrangement, by d_i/N proves (L1). This also checks that the learned object is the operational kernel claimed in the theorem, not an unrelated vector satisfying constraints.

For each fixed training vector, K_Z is monotone under deletion of active competitors: if i is retained under a saved priority order, deleting other active items cannot cause i to be rejected. Mixtures preserve this property. No further claim about submodular objectives under correlated activation is inferred here.

## 5. Consequence for the sharp PI guarantee

Assume D is pairwise independent, sum_i x_i<=k, and define c=c_k, t=t_k as in Part II. The same conclusion holds under pairwise nonpositive covariances. Take

\[
d_i=cx_i+t x_i^2,\qquad
p_*=\min_{x_i>0}x_i.
\]

The main theorem supplies feasibility of d for every admissible D. The explicit coefficient formula gives c>=1/2 and c+t<=1, so 0< d_i<=x_i and d_i>=c p_* on E_+. In particular,

\[
L\le \frac{1}{c^2p_*}.
\]

For any 0< epsilon<=1 choose eta=c^2 p_* epsilon/2. Then eta<=d_*/2. If

\[
N\ge\frac{4\log m}{c^2p_*\epsilon^2},
\tag{L9}
\]

(L1) implies the simultaneous unconditional bounds

\[
\mathbb E_Z\Pr_{R,K_Z}(i\text{ is selected})
\ge(1-\epsilon)\bigl(c_kx_i+t_kx_i^2\bigr)
\quad\text{for all }i.
\tag{L10}
\]

For x_i=0, (L10) holds with both sides zero. If m<=k, the earlier zero-training rule applies.

A fully rational choice of a sufficient sample budget replaces log m in (L9) by H=ceil(log_2 m), an integer computable from m. For m>=2, H>=log m. Rational x and epsilon then give rational d, eta and all update factors. No transcendental-number oracle is required.

For equal marginals p=k/n, the sufficient sample count is

\[
N\ge\frac{4n\log n}{c_k^2k\epsilon^2}.
\tag{L11}
\]

This compares with the necessary order n/k in Part V for a fixed improvement over the unknown-law baseline. The logarithm and the error dependence are not claimed optimal.

More explicitly, for any fixed k>=3 put gamma_k=c_k-beta_k>0. Choosing epsilon=gamma_k/2 suffices for a conditional retention guarantee at least beta_k+gamma_k/2, because c_k+t_k p<=1. The sufficient bound becomes

\[
N\ge\frac{16n\log n}{c_k^2k\gamma_k^2}.
\tag{L12}
\]

For n>=2k(k+1), the sample lower bound in Part V gives the necessary condition

\[
N\ge\max\left\{0,\frac{n\gamma_k}{4k}
-\frac{1}{2(4k-2)}\right\}.
\tag{L13}
\]

Thus, for fixed k>=3 and this fixed intermediate target, the dimension dependence is bounded between order n/k and order (n/k) log n. This statement leaves a logarithmic gap; it is not an exact minimax sample-complexity theorem. The rank-one and rank-two equality c_k=beta_k does not support a positive-gap assertion.

## 6. Representation and computational cost

The learning procedure stores at most N orders of m positive-marginal labels. Sorting each order costs O(m log m) comparisons and the weight updates require O(m) arithmetic operations per round. Training therefore uses O(Nm log m) arithmetic/comparison operations, with O(Nm) labels stored. A test draw chooses one order and scans it, selecting at most k active labels.

For rational inputs, each weight is a product of at most N rational factors 1-eta/d_i. If all such factors and d_i have numerator and denominator bit lengths at most B, the unreduced products have O(NB) bit length. Comparisons can be performed by integer cross multiplication. Hence the procedure has exact rational implementation with bit complexity polynomial in N, m and B. This is not a claim of strongly polynomial bit complexity independent of the input probabilities. In particular, when p_* is exponentially small in its bit encoding, the stated sample budget can be exponentially large in that encoding.

The sample law need not have explicit finite-support input of polynomial size. The algorithm receives whole-set draws and known marginals. This differs from the exact flow implementation in Part II for an explicitly supplied rational support.

## 7. Scope and remaining questions

This theorem gives an expected guarantee with iid training and a fresh independent test set, known exact marginals, and offline access to each whole active set. It does not supply a high-probability learned-kernel guarantee, an online-arrival theorem, a bound for estimated marginals, or a sample count independent of positive-marginal scale. Removing the logarithmic gap, obtaining sharp dependence on accuracy, and reducing marginal-knowledge requirements remain open within this part.

# Appendix A. A direct finite-policy proof of the selection bridge

This appendix proves the same selection-existence implication used in Part II. It is an alternative proof using finite convex hulls; it does not alter the demand, probability model, or conclusion, and it does not replace the separate cyclic-rounding statement in Part II, Section 5.

Let D be any probability law on subsets of a finite E, let k be a nonnegative integer, and let d_i≥0. Suppose that for every A⊆E,

\[
\sum_{i\in A}d_i\le\mathbb E_D\min\{k,|R\cap A|\}. \tag{B1}
\]

A deterministic feasible policy g assigns to each R a particular g(R)⊆R of cardinality at most k. There are finitely many such policies, and the always-empty policy is one of them. Its selected vector is

\[
v_g(i)=\sum_R D(R)\mathbf1\{i\in g(R)\}.
\]

Let C be the convex hull of all v_g. It is a nonempty compact convex subset of the finite-dimensional real coordinate space. We first prove d∈C and then extract an actual kernel.

## A.1 One policy simultaneously saturates all prefixes

Fix any distinct-element list (e_1,…,e_m), and let A_j={e_1,…,e_j}. On input R, scan this list and keep its first k activated elements. Call this policy g. For every j,

\[
|g(R)\cap A_j|=\min\{k,|R\cap A_j|\}. \tag{B2}
\]

Indeed, if the prefix contains at least k active elements, all k chosen elements occur in that prefix. If it contains fewer than k, every active element of the prefix is chosen before the scan continues outside it. The reasoning also covers j=0 and k=0. Averaging (B2), and applying (B1), gives

\[
\sum_{i\in A_j}(v_g(i)-d_i)\ge0 \qquad(0\le j\le m). \tag{B3}
\]

## A.2 Every signed linear functional is dominated

For arbitrary real weights w_i, list precisely the elements with w_i>0 in nonincreasing weight order; ties may be broken arbitrarily. If this list is empty, use the empty policy. Then Σ_i w_i d_i≤0=Σ_i w_i v_g(i), since d_i≥0.

Otherwise write a_j=w_(e_j)>0 and D_j=Σ_(h≤j)(v_g(e_h)−d_(e_h)). Equation (B3) gives D_j≥0. Finite summation by parts gives the identity

\[
\sum_{j=1}^m a_j(v_g(e_j)-d_{e_j})
=a_mD_m+\sum_{j=1}^{m-1}(a_j-a_{j+1})D_j\ge0. \tag{B4}
\]

Every term on the right is nonnegative. Outside the list, the policy never selects an element, while w_i d_i≤0. Consequently

\[
\sum_i w_i d_i\le\sum_i w_i v_g(i). \tag{B5}
\]

If d were outside C, strict separation of a point from a closed convex set in finite dimension would give real coefficients w_i with Σ_i w_i d_i>Σ_i w_i z_i for every z∈C. This contradicts (B5), since its v_g belongs to C. Thus d∈C. This is an application of the standard proved separation theorem; no additional target-existence assumption is being introduced.

## A.3 The convex weights define a genuine kernel

Membership in the finite convex hull supplies policies g_1,…,g_M and nonnegative weights λ_1,…,λ_M summing to one, such that d=Σ_h λ_h v_(g_h). Define

\[
K(I\mid R)=\sum_{h=1}^M\lambda_h\mathbf1\{g_h(R)=I\}. \tag{B6}
\]

Each mass is nonnegative. For each R, summing over I gives Σ_h λ_h=1, because every policy has exactly one output. If I is not a feasible subset of R, every indicator in (B6) is zero. Finally finite sum exchange gives

\[
\begin{aligned}
\Pr_{D,K}(i\in I)
&=\sum_R D(R)\sum_I K(I\mid R)\mathbf1\{i\in I\}\\
&=\sum_h\lambda_h\sum_R D(R)\mathbf1\{i\in g_h(R)\}\\
&=\sum_h\lambda_hv_{g_h}(i)=d_i.
\end{aligned} \tag{B7}
\]

Operationally one samples a policy according to λ, independently of R, and applies it. The construction never divides by D(R), so it is defined also on zero-probability input sets. This proves actual finite randomized selection with the exact demands in (B1).

# Appendix B. Intersecting local capacity rules

Let \((B_j)\) be a finite family of subsets of a finite request set. Block \(B_j\) has capacity \(k_j\ge1\), with \(\sum_{i\in B_j}x_i\le k_j\). Assume pairwise independence within each block; the coupling across blocks is arbitrary. Suppose the joint law on each individual block is available. Put \(g_{j,i}=c_{k_j}+t_{k_j}x_i\) for \(i\in B_j\). Then there is an offline kernel satisfying all capacities and

\[
\Pr(i\text{ selected})\ge x_i\max\left\{0,1-\sum_{j:i\in B_j}(1-g_{j,i})\right\}.
\tag{O1}
\]

Requests in no block may be retained. To prove (O1), apply the known-law uniform rule separately to each activated block, and retain an active request only if every block containing it retains it. Each output therefore satisfies every capacity. Conditional on \(i\) being active, its rejection probability in block \(j\) is at most \(1-g_{j,i}\). The union bound proves the result without requiring conditional independence between the local rejections. A zero marginal makes the inequality trivial.

For disjoint blocks the guarantee is the original quadratic marginal guarantee in each block. Over all finite disjoint-block systems with a fixed capacity list, the exact universal known-law intercept is \(\min_j c_{k_j}\). The lower bound follows by discarding the nonnegative marginal correction. For the upper bound, embed a finite nearly sharp uniform instance in a block attaining this minimum and set all other marginals to zero.

If only block marginals are available, the same proof works with \(g_{j,i}=\beta_{k_j}+x_i/(4k_j-2)\). If each block is three-wise independent, Part VI gives the further marginal-only choice \(g_{j,i}=\alpha_{k_j}\). The intersection construction and rejection union bound are established techniques [G, Section 4]. The displayed consequences use the corresponding exact uniform constants. Sharpness is asserted for the disjoint-block intercept only; the overlapping-block union bound need not be sharp.

# Computational evidence and remaining questions

The companion exact-arithmetic programs check actual finite laws, complete binary-cell constraints, feasible selection kernels, and rational primal–dual certificates. For the represented-matroid construction, the programs check determinant inclusion probabilities, spectral inequalities, monotonicity, and rational dual bounds against all PI laws on several small real and complex configurations. For the three-wise information theorem, they check finite moment optimizers, global dual certificates, and finite genuine three-wise witnesses. The exact hidden-label formula is independently evaluated through both binomial inversion and a hypergeometric Markov chain. Floating-point optimization is used only as a diagnostic or to propose a certificate subsequently checked exactly. The proofs in the paper establish the universal statements.

Several questions remain open within this work. An efficient algorithm with a controlled bit-complexity bound for the exact boundary kernel in RC.1 is not proved. Neither an online robust represented-matroid guarantee nor an extension to all finite-field matroids is obtained. The universal three-wise value is exact, but no corresponding all-rank exact value for four-wise or higher independence is claimed. The sample theorem is exact for the specified hidden-label family; the logarithmic and accuracy dependence in the general PI upper sample bound remains unresolved. The nested-capacity example rules out a proposed lossless transfer without determining the sharp value for all laminar matroids. No implication for submodular optimization under dependent input is inferred solely from coordinate monotonicity.

# References

[G] Anupam Gupta, Jinqiao Hu, Gregory Kehne and Roie Levin. *Pairwise-independent contention resolution*. Mathematical Programming 216, 295–338 (2026), published online 10 July 2025. Definition 2.3, Theorem 3.1, and Appendix A. [Publisher full text](https://link.springer.com/article/10.1007/s10107-025-02253-w). [arXiv:2406.15876](https://arxiv.org/abs/2406.15876).

[D] Shaddin Dughmi. *The Outer Limits of Contention Resolution on Matroids and Connections to the Secretary Problem*. ICALP 2020, LIPIcs 168, Article 42. Theorem 3.6 and §3.5, especially Theorem 3.18 and Lemma 3.20. [Official full text](https://drops.dagstuhl.de/storage/00lipics/lipics-vol168-icalp2020/LIPIcs.ICALP.2020.42/LIPIcs.ICALP.2020.42.pdf).

[CD] Cindy Courtois and Michel Denuit. *Moment Bounds on Discrete Expected Stop-Loss Transforms, with Applications*. Methodology and Computing in Applied Probability (2009). DOI: [10.1007/s11009-007-9048-0](https://doi.org/10.1007/s11009-007-9048-0). The propositions cited here can be inspected in the authors' official 2006 working paper, Propositions 2.2 and 3.2: [UCLouvain full text](https://sites.uclouvain.be/IAP-Stat-Phase-V-VI/ISBApub/Actu/2006-11-WP-Courtois_Denuit.pdf).

[R] Arjun Kodagehalli Ramachandra. *Towards Tightness with Pairwise Independence, Extremal Dependence and Robust Satisficing Using Linear and Conic Duality*. PhD thesis, Singapore University of Technology and Design / National University of Singapore, 2021. Theorem 7 and Appendix A. [Author-hosted complete thesis](https://www.arjunramachandra.com/_files/ugd/fca0b4_83f077f73bcb4773a187b76459bc4cac.pdf).

[F] Hu Fu, Pinyan Lu, Zhihao Gavin Tang, Abner Turkieltaub, Hongxun Wu, Jinzhao Wu and Qianfan Zhang. *Oblivious Online Contention Resolution Schemes*. SOSA 2022. [arXiv:2111.10607](https://arxiv.org/abs/2111.10607).

[DLN] Shaddin Dughmi, Vasilis Livanos and Pranav Nuti. *Optimal Contention Resolution from Samples*. arXiv:2611.08673v1, 5 November 2026. The activation and sampling model uses product distributions; it is distinct from the PI same-marginal information model considered here. [Primary source](https://arxiv.org/abs/2611.08673).

[DKP] Shaddin Dughmi, Yusuf Hakan Kalayci and Neel Patel. *Limitations of Stochastic Selection Problems with Pairwise Independent Priors*. STOC 2024, 479–490. DOI: [10.1145/3618260.3649718](https://doi.org/10.1145/3618260.3649718). [Author full text](https://arxiv.org/pdf/2310.05240). The hard vector representations are over finite fields.

[ANN] Mohammad Reza Aminian, Rad Niazadeh and Pranav Nuti. *Stationary Online Contention Resolution Schemes: Theory and Applications to Bayesian Online Resource Allocation*. arXiv:2603.21532v3, 6 October 2026. [Author full text](https://arxiv.org/html/2603.21532v3). Section 2, Definition 10.3, Theorem 10.4 and Section 14.5.

[B] Franck Barthe. *On a reverse form of the Brascamp–Lieb inequality*. Inventiones Mathematicae 134 (1998), 335–361. DOI: [10.1007/s002220050267](https://doi.org/10.1007/s002220050267). [Author full text](https://arxiv.org/pdf/math/9705210).

[FR] Cole Franks. *Operator Scaling with Specified Marginals*. [arXiv:1801.01412v2](https://arxiv.org/pdf/1801.01412v2), Section 6.3, Theorem 75. In the [longer author manuscript](https://sites.math.rutgers.edu/~wcf17/images/site_OSWSM_arxiv_ver3.pdf), the corresponding result is Section 10.3, Theorem 10.10. These locators refer to different versions.

[LY] Russell Lyons. *Determinantal probability measures*. Publications Mathematiques de l'IHES 98 (2003), 167–212. DOI: [10.1007/s10240-003-0016-0](https://doi.org/10.1007/s10240-003-0016-0). [Primary full text](https://numdam.org/item/10.1007/s10240-003-0016-0.pdf). Section 5, Theorem 5.1.

[GW] Nick Gravin and Zhiqi Wang. *On Robustness to k-Wise Independence of Optimal Bayesian Mechanisms*. FOCS 2024, 1275–1293. [Author full text](https://zhiqi-wang.github.io/assets/pdf/pairwise_robust.pdf). Theorems 3.1–3.2.

[FSZ] Moran Feldman, Ola Svensson and Rico Zenklusen. *Nearly Tight Sample Complexity for Matroid Online Contention Resolution*. SODA 2026, 4692–4711. DOI: [10.1137/1.9781611978971.171](https://doi.org/10.1137/1.9781611978971.171). [Author full text](https://arxiv.org/pdf/2507.09507).

[BC] Nikhil Bansal and Ilan Reuven Cohen. *Contention Resolution, Matrix Scaling and Fair Allocation*. WAOA 2021, LNCS 12982 (2022), 252–274. DOI: [10.1007/978-3-030-92702-8_16](https://doi.org/10.1007/978-3-030-92702-8_16). [Author full text](https://ilanrcohen.netlify.app/pdfs/Contention.pdf).

[AHK] Sanjeev Arora, Elad Hazan and Satyen Kale. *The Multiplicative Weights Update Method: a Meta-Algorithm and Applications*. Theory of Computing 8 (2012), 121–164. DOI: [10.4086/toc.2012.v008a006](https://doi.org/10.4086/toc.2012.v008a006). [Official full text](https://www.theoryofcomputing.org/articles/v008a006/v008a006.pdf), Section 2.

[CVZ] Chandra Chekuri, Jan Vondrak and Rico Zenklusen. *Submodular Function Maximization via the Multilinear Relaxation and Contention Resolution Schemes*. SIAM Journal on Computing 43 (2014), 1831–1879. DOI: [10.1137/110839655](https://doi.org/10.1137/110839655). [Author full text](https://arxiv.org/pdf/1105.4593), Section 4.2 and Appendix C.
