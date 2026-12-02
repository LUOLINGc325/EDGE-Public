# Finite-copy Gaussian metrology: exact rank-one optimization, complete gain criteria and collective-block costs

## Abstract

Consider a smooth mixed one-mode Gaussian model at a fixed operating point, with doubled covariance $\mu I_2$, $\mu>1$, covariance derivative $H=H^{\mathsf T}$ and displacement derivative $v$. We optimize local Fisher information over fixed Gaussian measurements on finitely many identical copies, including arbitrary Gaussian ancillas. We prove the exact optimum for every rank-one covariance derivative, every displacement direction and every copy number. A compression inequality preserves the actual bright-mode mean information while bounding the remaining covariance information; the resulting one-mode problem has an explicit fixed-degree algebraic evaluation. For arbitrary $H$, including the still-unsolved full-rank nonaligned optimization problem, we give a complete criterion for whether a joint measurement strictly improves on separately optimized copies. Nonalignment always gives strict improvement; aligned models have an exact signal threshold with its equality case included. A rank-one family realizes every prescribed finite activation copy number. For aligned models and arbitrary-direction rank-one models, we also determine the exact optimum when joint measurements use blocks of at most $b$ copies, even with classical adaptation between blocks and no quantum memory. An explicit interior mixed-state family has $F_m=(2m-1)C_*$, proves sharpness of the known universal information multiplier $2$, and has the exact block law $F_{n,b}=C_*[2n-\lceil n/b\rceil]$. These results determine when collective Gaussian readout helps and the joint-copy resources it requires. They do not solve every full-rank nonaligned finite-copy optimum.

## 1. Questions, scope and relation to earlier work

### 1.1 The finite-data resource question

For independent quantum probes, unrestricted quantum Fisher information is additive. A measurement restriction can change the comparison: a joint Gaussian measurement can extract more information than separately optimized Gaussian measurements. The practical questions are whether this occurs at a specified finite sample size, what receiver attains the optimum, and how many probes must enter a joint receiver.

We retain the following unrestricted optimization question. For **every** real $\mu>1$, **every** real symmetric $2\times2$ matrix $H$, **every** $v\in\mathbb R^2$ and **every** integer $m\ge1$, determine the exact fixed-Gaussian optimum, an attaining apparatus, and its comparison with $m$ independently optimized copies. Our exact-value theorem closes all rank-one $H$, without a direction or temperature restriction. Our strict-gain theorem closes the comparison with independent copies for all $H$. The exact-value question for general full-rank, nonaligned tangents at weak and moderate signal remains open.

Throughout, “Gaussian measurement” means a parameter-independent Gaussian ancilla, a fixed Gaussian unitary, homodyne detection of any output subset, and arbitrary parameter-independent classical postprocessing. Ideal homodyne detection is included. Outcome-dependent feed-forward is excluded from this fixed global class. Section 6 separately defines a larger sequential class that permits classical adaptation **between** disjoint measured blocks, but no quantum memory between them.

### 1.2 What is inherited and what is established here

Navarro, Morelli, Sanz and Mehboudi [1] prove the separate displacement and covariance sector results, construct the passive displacement-concentration receiver and establish its asymptotic role. Their few-copy Gaussian optimization problem motivates this work. We reuse these ingredients and provide their needed finite-dimensional proofs below. The sector upper bound already implies the universal multiplier at most $2$; our contribution concerning that constant is its sharpness and exact collective-block cost, not the upper inequality.

The preceding mixed-model analysis [8] proves the exact finite-copy formula when $v$ is an eigenvector of $H$, as well as specified traceless, balanced, strong-signal and homodyne regimes. We reproduce the aligned proof because it is an input to the complete gain classification. The present rank-one theorem includes arbitrary nonaligned $v$ and follows from a different compression bound. Previous correct results and their exact scopes are retained; none is reclassified as a new theorem here.

The pure-state candidate [4] proves a full finite-copy concentration theorem and a nonalignment criterion at $\mu=1$. Its rotation argument is also present in the preceding mixed traceless analysis. We extend the decision to general mixed tangents, including nonzero trace and delayed aligned activation, and explicitly credit that mechanism. The one-mode phase-receiver branches of Oh et al. [2] and thermal covariance-receiver results [3] are related scalar precedents; increasing displacement by $\sqrt m$ alone is not a new finite-copy converse.

Wang and Zhou [5] give Gaussian-measurement no-go results for thermal-source quantum imaging, uniform over joint readout of copies. That work and the present one share the need for an upper bound over a complete apparatus class. Their imaging models and intensity/size scaling questions differ from our displaced one-mode finite-copy problem; we make no claim to improve their imaging scaling theorem. Nonidentical covariance-only mode advantages [6] likewise concern a different family from the identical copies used here. General Gaussian SLD and optimal-measurement conditions are available in [7]; they are not counted as new contributions of this paper.

The novelty statements are limited to the primary literature checked through 27 November 2026. The recent record [9] was identified, but its full text was not retrievable in the literature check; no theorem-level exclusion of it is claimed. No statement of worldwide priority or external peer review is implied.

### 1.3 Road map

Section 2 fixes conventions and proves the matrix formulation and the inherited aligned formula. Section 3 gives the new rank-one converse and an explicit algebraic receiver prescription. Section 4 resolves strict collective gain for arbitrary tangents. Section 5 solves the perpendicular rank-one family, including both detector transitions. Section 6 gives the adaptive block theorem and the sharp information multiplier. All universal claims follow from written inequalities; Section 7 describes only diagnostic computations.

## 2. Operational formulation and retained tools

### 2.1 Local normalization

Use $[q,p]=i$ and let $\Sigma$ denote twice the ordinary covariance, so the vacuum has $\Sigma=I_2$. At the operating point $\theta=0$, a fixed displacement and symplectic change of coordinates give

$$\Sigma_0=\mu I_2,\qquad \dot\Sigma_0=H=H^{\mathsf T},\qquad \dot d_0=v,\qquad \mu>1.$$

Write $D=\|v\|^2$, $p=1/\mu$ and $\alpha=\mu^2-1$. Arbitrary real $H$ and $v$ are locally physical: $\mu I_2+\theta H$ stays in the interior of the uncertainty region for a sufficiently small open interval about zero. We impose no isothermal or traceless constraint.

For $m$ identical copies, use grouped quadratures $(q_1,\ldots,q_m,p_1,\ldots,p_m)$ and

$$J_m=\begin{pmatrix}0&I_m\\-I_m&0\end{pmatrix},\qquad H_m=H\otimes I_m.$$

A real orthogonal interferometer on copy labels preserves $\mu I_{2m}$ and $H_m$, and concentrates the displacement derivative to

$$v_m=\sqrt m\,(v_q\eta,v_p\eta),\qquad \eta=(1,0,\ldots,0)^{\mathsf T}.$$

The first output is the bright mode. The other outputs have zero mean derivative but retain their covariance derivative. Let $F_m$ be the supremum of local Fisher information in the fixed Gaussian class; set $F_0=0$.

### 2.2 Compact precision domain

**Lemma 2.1 (operational precision).** Define

$$\mathcal K_m=\left\{K\in\mathbb R^{2m\times2m}: K=K^{\mathsf T},\quad0\preceq K\preceq\frac{\mu I_{2m}+iJ_m}{\alpha}\right\}.$$

Then

$$F_m=\max_{K\in\mathcal K_m}\mathcal F_m(K),\qquad
\mathcal F_m(K)=2v_m^{\mathsf T}Kv_m+\frac12\operatorname{tr}(KH_mKH_m).\tag{2.1}$$

Every positive-definite feasible $K$ is realized by a finite Gaussian seed. Every singular feasible $K$ is a limit of such precisions. In particular, $0\preceq K\preceq pI_{2m}$.

**Proof.** Write the raw commuting Gaussian outcomes as $Z=AR_{\rm sys}+BR_{\rm anc}$. Delete redundant deterministic coordinates, so their doubled covariance is $V=\mu AA^{\mathsf T}+N\succ0$, with $N=BTB^{\mathsf T}$. Commutativity and the ancilla uncertainty relation imply $N+iAJ_mA^{\mathsf T}\succeq0$; either sign is equivalent by conjugation. The ordinary Gaussian Fisher formula gives (2.1) with $K=A^{\mathsf T}V^{-1}A$. Classical postprocessing cannot increase it.

Since $\mu I-iJ_m\succ0$, the Schur complement gives

$$K\preceq(\mu I-iJ_m)^{-1}=\frac{\mu I+iJ_m}{\alpha}
\quad\Longleftrightarrow\quad V\succeq A(\mu I-iJ_m)A^{\mathsf T}.$$

This is precisely the noise uncertainty inequality. Conversely, a positive feasible $K$ yields $M=K^{-1}-\mu I$ with $M+iJ_m\succeq0$, so $M$ is a physical seed and realizes $K=(\mu I+M)^{-1}$. Physical finite covariances are positive definite: a real null vector of the real part of a positive uncertainty matrix would also annihilate its imaginary part, contradicting nondegeneracy of $J_m$. Thus $K\preceq pI$ for positive feasible $K$. Mixing any singular feasible $K$ with $I/(\mu+1)$ approximates it by positive feasible points and proves the same bound in the limit. The domain is compact and the objective continuous, proving the supremum statement. A singular compact optimizer is not, merely by this argument, a universally finite-apparatus realization. The exact optimizers constructed below are finite seeds or allowed homodynes. $\square$

**Lemma 2.2 (pure domination).** Pure Gaussian seeds and their limits suffice for upper bounds and suprema.

**Proof.** Williamson decomposition gives a physical seed $M=S\Lambda S^{\mathsf T}$ with $\Lambda\succeq I$. The pure seed $M_0=SS^{\mathsf T}\preceq M$ has $K_0=(\mu I+M_0)^{-1}\succeq K$. For $\Delta=K_0-K\succeq0$,

$$\mathcal F_m(K_0)-\mathcal F_m(K)=2v_m^{\mathsf T}\Delta v_m+
\frac12\operatorname{tr}\{\Delta H_m(K_0+K)H_m\}\ge0.\tag{2.2}$$

The last term is nonnegative even for indefinite $H_m$, since $H_m(K_0+K)H_m$ is positive semidefinite. Approximation and compactness extend the assertion to singular precisions. In one mode the pure closure consists of finite pure seeds and homodyne limits, so a one-mode optimum is attained by one of those measurements. $\square$

For a pure seed $M J_m M=J_m$, the ordinary eigenvalues of $K$ pair as

$$P(s)=\frac1{\mu+s},\qquad Q(s)=\frac{s}{\mu s+1},\qquad s\in[0,\infty].\tag{2.3}$$

The endpoints represent the two homodynes. This follows from the reciprocal ordinary eigenvalues of a positive symplectic matrix and its orthogonal symplectic spectral decomposition. Equivalently,

$$\alpha KJ_mK=\mu(KJ_m+J_mK)-J_m.\tag{2.4}$$

It can be verified directly from $J_mM=M^{-1}J_m$ and $K=(\mu I+M)^{-1}$. The mixed identity (2.4), rather than a pure-state affine identity, is used throughout.

### 2.3 Covariance additivity

Diagonalize $H=\operatorname{diag}(h_1,h_2)$ and define

$$C(s)=\frac12[h_1^2P(s)^2+h_2^2Q(s)^2],\qquad C_* =\max_{s\in[0,\infty]}C(s).\tag{2.5}$$

**Lemma 2.3.** The covariance-only optimum on $m$ identical copies equals $mC_*$. For every one-mode pure precision $A$,

$$C(A):=\tfrac12\operatorname{tr}(AHAH)\le\tfrac12\operatorname{tr}(A^2H^2)\le C_*.$$

**Proof.** For real symmetric $K,H_m$,

$$\frac12\operatorname{tr}(K^2H_m^2)-\frac12\operatorname{tr}(KH_mKH_m)
=\frac14\|[K,H_m]\|_F^2\ge0.\tag{2.6}$$

A positive pure precision has

$$K=O\operatorname{diag}(P_1,\ldots,P_m,Q_1,\ldots,Q_m)O^{\mathsf T},\qquad
O=\begin{pmatrix}X&-Y\\Y&X\end{pmatrix},$$

where $X+iY$ is unitary and $(P_j,Q_j)=(P(s_j),Q(s_j))$. Put $A_j=(h_1^2P_j^2+h_2^2Q_j^2)/2$ and $B_j=(h_1^2Q_j^2+h_2^2P_j^2)/2$. Expanding the first trace in (2.6) gives $\sum_{j,k}(A_jX_{kj}^2+B_jY_{kj}^2)$. Each column has total weight one and $\max(A_j,B_j)\le C_*$, using $s\mapsto1/s$ for $B_j$. The sum is at most $mC_*$. Lemma 2.2 extends the bound. A product of maximizing diagonal seeds or homodynes attains it. The one-mode inequality is the same argument at $m=1$. $\square$

### 2.4 The inherited aligned finite-copy theorem

Suppose $v\ne0$ is an eigenvector of $H$. Use its direction as the first coordinate and write $H=\operatorname{diag}(h_\parallel,h_\perp)$. In (2.5) use these two eigenvalues, and define

$$f(d)=\max_{s\in[0,\infty]}[2dP(s)+C(s)].$$

**Proposition 2.4 (aligned formula [8]).** For every $m\ge1$,

$$F_m=(m-1)C_*+f(mD).\tag{2.7}$$

**Proof.** In the preceding decomposition set $w_j=X_{1j}^2+Y_{1j}^2$ and $C_j=\max(A_j,B_j)$. Then $\sum_jw_j=1$. The mean term and (2.6) give

$$\mathcal F_m(K)\le\sum_j C_j(1-w_j)
+\sum_j[(2mDP_j+A_j)X_{1j}^2+(2mDQ_j+B_j)Y_{1j}^2].$$

The first sum is at most $(m-1)C_*$. Each coefficient in the second is at most $f(mD)$, again using $s\mapsto1/s$ for the $Q_j$ coefficient. Its weights sum to one. Pure domination gives the full-class converse. Concentrate the displacement, measure the bright mode with a maximizing scalar seed and every dark mode with a covariance maximizer; this attains the bound. $\square$

All positive scalar stationary points obey

$$h_\perp^2s(\mu+s)^3-h_\parallel^2(\mu s+1)^3
-2d(\mu+s)(\mu s+1)^3=0.\tag{2.8}$$

Compare both endpoints and every nonnegative admissible root; a vanishing derivative polynomial is treated as a constant objective. This fixed-degree representation will also make the gain criterion below effectively evaluable for algebraic data.

## 3. Exact rank-one optimization at arbitrary displacement angle

### 3.1 A compression preserving the bright mean

**Theorem 3.1 (rank-one finite-copy optimum).** Let $\mu>1$, $H=h ee^{\mathsf T}$ with $\|e\|=1$, $h\in\mathbb R$, and let $v\in\mathbb R^2$ be arbitrary. For every integer $m\ge1$,

$$F_m(\mu,H,v)=(m-1)\frac{h^2}{2\mu^2}+F_1(\mu,H,\sqrt m\,v).\tag{3.1}$$

An attaining receiver concentrates the displacement into one mode, uses an optimal one-mode Gaussian measurement there, and homodynes every remaining mode along $e$. No ancillary-mode, displacement-angle or mixedness restriction is imposed beyond the fixed Gaussian class.

**Proof.** Rotate so $e=(1,0)^{\mathsf T}$ and write

$$K=\begin{pmatrix}X&R\\R^{\mathsf T}&Z\end{pmatrix}\in\mathcal K_m.$$

Lemma 2.1 implies $0\preceq X\preceq pI_m$. Put $x=\eta^{\mathsf T}X\eta$. The smallest eigenvalue obeys $0\le\lambda_{\min}(X)\le x$. Bounding the other $m-1$ eigenvalues by $p$ gives the key inequality

$$\operatorname{tr}X^2\le(m-1)p^2+\lambda_{\min}(X)^2
\le(m-1)p^2+x^2.\tag{3.2}$$

Compress $K$ to the real symplectic plane spanned by $(\eta,0)$ and $(0,\eta)$, obtaining

$$A=\begin{pmatrix}\eta^{\mathsf T}X\eta&\eta^{\mathsf T}R\eta\\
\eta^{\mathsf T}R\eta&\eta^{\mathsf T}Z\eta\end{pmatrix}.$$

Compression of the two defining precision inequalities gives $A\in\mathcal K_1$, because compression of $J_m$ to this plane is $J_1$. It preserves the actual mean contribution: $v_m^{\mathsf T}Kv_m=m v^{\mathsf T}Av$. Since $H_m=h\operatorname{diag}(I_m,0)$, the covariance terms are respectively $h^2\operatorname{tr}X^2/2$ and $h^2x^2/2$. Thus (3.2) yields

$$\mathcal F_m(K)\le(m-1)\frac{h^2p^2}{2}
+2m v^{\mathsf T}Av+\frac{h^2x^2}{2}.$$

Maximizing the one-mode term proves the upper bound. The stated product measurement after concentration attains it. One-mode pure domination ensures its bright measurement is a finite seed or homodyne. The proof covers all feasible $K$, including mixed seeds and singular limits, without assuming a block structure for a global optimizer. $\square$

The rank-one property is decisive: the covariance information depends on the single positive block $X$ through $\operatorname{tr}X^2$. The actual two-dimensional compression is kept; no bound on a list of independently compressed eigenvalues is used.

### 3.2 Explicit scalar receiver prescription

For $v\ne0$, write $v=\sqrt D(u_1,u_2)$ in the $(e,e^\perp)$ basis, with $u_1^2+u_2^2=1$. Let $a=mD$. Every pure one-mode response or its homodyne limit has

$$A=\begin{pmatrix}x&r\\r&z\end{pmatrix},\quad 0\le x\le p,\quad
W=\mu-\alpha x,\quad z=\frac{1-\mu x-\alpha r^2}{W},\quad
|r|\le R(x):=\sqrt{x(p-x)}.\tag{3.3}$$

Indeed, (2.4) in two dimensions gives $\alpha\det A=\mu\operatorname{tr}A-1$, which solves for $z$; $\det A\ge0$ is equivalent to the displayed bound on $r$. Here $W\ge p>0$. Conversely, these relations give pure finite responses when $\det A>0$ and the homodyne eigenvalues $(p,0)$ when the determinant vanishes, so the parameterization covers the required closure.

The objective at fixed $x$ is

$$\Phi_a(x,r)=2a\left[u_1^2x+2u_1u_2r+
u_2^2\frac{1-\mu x-\alpha r^2}{W}\right]+\frac{h^2x^2}{2}.\tag{3.4}$$

If $u_2=0$, the $e$-homodyne simultaneously maximizes both sectors. Otherwise, for $a>0$, (3.4) is a strictly concave quadratic in $r$ and its maximizing value is

$$r_*(x)=\operatorname{clip}\left(\frac{u_1W}{\alpha u_2},[-R(x),R(x)]\right).\tag{3.5}$$

Hence (3.1) reduces the complete joint problem to $\max_{x\in[0,p]}\Phi_a(x,r_*(x))$. The endpoints cause no division by zero. If $v=0$, covariance additivity gives the answer directly; if $h=0$, the answer is $2mD/\mu$.

For nondegenerate inputs, this maximization has a finite, fixed-degree candidate procedure. The clipping boundaries are the roots in $[0,p]$ of

$$u_1^2(\mu-\alpha x)^2=\alpha^2u_2^2x(p-x).\tag{3.6}$$

On an unsaturated interval, substitution in (3.4) gives

$$2a\left[\frac{\mu u_1^2}{\alpha}+u_2^2\frac{1-\mu x}{\mu-\alpha x}\right]+\frac{h^2x^2}{2},$$

so every interior stationary point solves the cubic

$$h^2x(\mu-\alpha x)^2=2a u_2^2.\tag{3.7}$$

On a saturated interval the response is homodyne. Put $t=\tan\phi$, so $x=p/(1+t^2)$ and $r=pt/(1+t^2)$. Differentiation of its mean-plus-covariance information gives

$$2a(u_1+u_2t)(u_2-u_1t)(1+t^2)-h^2p\,t=0.\tag{3.8}$$

Compare $x=0,p$, all in-range clipping boundaries, all real stationary roots in their correct branches, and the projective point $t=\infty$. These include every maximizer of a continuous piecewise smooth function on a compact interval. One may instead include all real roots of (3.7) and all associated $x$ values from real roots of (3.8), then evaluate the clipped formula at each: extra evaluation points cannot exceed the true maximum and no maximizer is lost. Constant-objective degeneracies are handled separately. For rational or algebraic parameters, polynomial root isolation and algebraic comparison give an exact procedure of degree independent of $m$; arbitrary noncomputable real inputs carry no computability assertion.

## 4. Complete criterion for strict collective gain

**Theorem 4.1 (all mixed tangents, all finite copy numbers).** Fix $\mu>1$, real symmetric $H$, $v\in\mathbb R^2$ and $m\ge2$.

1. If $v=0$ or $H=0$, then $F_m=mF_1$.
2. If $v\ne0$ is not an eigenvector of $H$, then $F_m>mF_1$.
3. Suppose $v\ne0$ is an eigenvector of $H$. Use the notation of Proposition 2.4 and put $C_\parallel=h_\parallel^2/(2\mu^2)$. If $C_\parallel=C_*$, then $F_m=mF_1$. If $C_\parallel\lt C_*$, define

   $$\tau=\inf_{0\le s\lt \infty}\frac{C_*-C(s)}{2P(s)}.\tag{4.1}$$

   Then $0\le\tau\lt \infty$ and

   $$F_m>mF_1\quad\Longleftrightarrow\quad mD>\tau.\tag{4.2}$$

The equality $mD=\tau$ belongs to the no-gain region. The criterion does not require the unresolved exact value in the full-rank nonaligned case.

**Proof.** The zero-sector statements follow from Lemma 2.3 and the mean bound $2mD/\mu$, attained by a homodyne along $v$.

For nonalignment, choose a pure or homodyne one-mode total-information optimizer $A$. Concentration with $A$ on the bright mode gives

$$F_m-mF_1\ge(m-1)[C_*-C(A)].\tag{4.3}$$

We show $C(A)\lt C_*$. Otherwise equality holds in both one-mode inequalities in Lemma 2.3; (2.6) gives $[A,H]=0$. A matrix $H$ with a noneigenvector $v$ is nonscalar, so in its eigenbasis $A$ is diagonal and $v_1v_2\ne0$.

If $A$ has distinct eigenvalues $P,Q$, rotate the measurement through a small angle. At a covariance maximum the covariance derivative is zero, while the mean derivative is $4(P-Q)v_1v_2$, up to the choice of angle orientation. It is nonzero. One sign of rotation increases total information, contradicting optimality. If $A$ is scalar, purity forces $A=I/(\mu+1)$. Take a smooth two-sided pure squeezing path with squeezing axis along $v$. The covariance derivative again vanishes at its maximum, whereas the mean derivative is nonzero. This gives the same contradiction. Thus (4.3) is strict. The perturbation mechanism extends the earlier pure and mixed traceless arguments [4,8]; its use here needs no trace or temperature restriction.

For alignment with $C_\parallel=C_*$, the homodyne along $v$ attains both separate sector upper bounds, so $F_m=m[2D/\mu+C_*]=mF_1$.

Now assume $C_\parallel\lt C_*$. The quotient in (4.1) is nonnegative and finite at $s=0$, proving $0\le\tau\lt \infty$. Its definition, with the endpoint $s=\infty$ having zero mean response, gives

$$f(d)=C_*\quad\Longleftrightarrow\quad0\le d\le\tau.\tag{4.4}$$

For precision, $f(d)\ge f(0)=C_*$; if $d\le\tau$, all finite-seed objectives are at most $C_*$, as is the infinite endpoint; if $d>\tau$, some finite $s$ beats $C_*$.

Set $g(d)=f(d)-C_*$. It is convex, as a maximum of affine functions, and $g(0)=0$. Equation (2.7) gives

$$F_m-mF_1=g(mD)-m g(D)\ge0.\tag{4.5}$$

If $mD\le\tau$, both terms vanish. If $mD>\tau$ and equality held, take a maximizer $s_D$ of $f(D)$. Equality in the convex chord from $0$ to $mD$ forces that same affine function to maximize at both endpoints: the two endpoint gaps are nonnegative and their weighted sum is zero. It cannot be $s_D=\infty$, since $f(mD)>C_*$. It cannot be $s_D=0$, since $C_\parallel\lt C_*$. At a finite interior covariance maximizer $C'(s_D)=0$, but $P'(s_D)\lt 0$, so $[C(s)+2mDP(s)]'_{s=s_D}\lt 0$. Such a point cannot maximize $f(mD)$. This contradiction proves (4.2). $\square$

Thus covariance and displacement changes being simultaneously nonzero is necessary but insufficient for strict gain. Nonalignment suffices immediately, while aligned mixed models can have a genuine waiting period in copy number.

## 5. Exact activation and detector transitions

### 5.1 A locally physical family with arbitrary delay

Take

$$H=\operatorname{diag}(0,h),\qquad v=(\sqrt D,0),\qquad h\ne0,\ D>0.\tag{5.1}$$

The parameter changes the covariance of one quadrature and the mean of the conjugate quadrature. Here $C_*=h^2/(2\mu^2)$. This structural type already occurs in the loss examples of [1]; the precise activation, optimization and resource laws below are the assertions under study. The local path $\Sigma_\theta=\operatorname{diag}(\mu,\mu+h\theta)$, $d_\theta=(\sqrt D\,\theta,0)$ is physical on an open interval around zero for every $\mu>1$.

**Theorem 5.1 (exact activation).** For (5.1),

$$\tau=h^2\min\left\{\frac1{4\mu},\frac1{2\mu^3}\right\},\qquad
m_{\rm act}=\max\{2,\lfloor\tau/D\rfloor+1\}.\tag{5.2}$$

The latter is the first integer $m\ge2$ with strict gain. For any prescribed integer $k\ge2$, choosing $\tau/k\lt D\le\tau/(k-1)$ makes $k$ the first such copy number.

**Proof.** Use the covariance direction as the first coordinate of Section 3, and write $x$ for its precision. With perpendicular mean, (3.5) gives $r=0$ and the conjugate precision is

$$q(x)=\frac{1-\mu x}{\mu-\alpha x},\qquad 0\le x\le p.$$

A candidate $x\lt p$ beats the covariance homodyne exactly if

$$d>\frac{h^2(p^2-x^2)}{4q(x)}
=\frac{h^2}{4\mu}(p+x)(\mu-\alpha x).\tag{5.3}$$

The final factor is the concave quadratic $1+px-\alpha x^2$. Its infimum on $[0,p)$ is the smaller of the value $1$ at zero and the limit $2/\mu^2$ at $p$. This proves $f(d)=C_*$ exactly when $d\le\tau$, including the threshold if the infimum is only approached. Theorem 4.1 proves strict gain exactly when $mD>\tau$. The floor and prescribed-delay statements follow, including integer equality. $\square$

For general rank-one $H=h ee^{\mathsf T}$, Theorem 4.1 and (5.2) give a complete direction table: parallel $v$ never helps; two nonzero components along $e,e^\perp$ always give strict gain for $m\ge2$; perpendicular $v$ gives gain exactly above (5.2). The zero-sector cases remain additive.

### 5.2 Complete detector diagram for perpendicular tangents

Return to the ordering in (5.1), so $x$ now denotes the signal-quadrature precision. Define

$$d=\frac{mD}{h^2},\qquad
f_\mu(d)=\max_{0\le x\le1/\mu}\left[2dx+\frac{(1-\mu x)^2}{2(\mu-\alpha x)^2}\right].\tag{5.4}$$

Then

$$F_m=(m-1)\frac{h^2}{2\mu^2}+h^2 f_\mu(mD/h^2).\tag{5.5}$$

**Theorem 5.2 (all signals and mixednesses).** If $1\lt \mu\le\sqrt2$, then

$$f_\mu(d)=\max\left\{\frac1{2\mu^2},\frac{2d}{\mu}\right\}.\tag{5.6}$$

The covariance homodyne changes directly to the signal homodyne at $d=1/(4\mu)$; both are optimal at equality.

If $\mu>\sqrt2$, set

$$d_0=\frac1{2\mu^3},\qquad d_1=\frac{\mu^3}{16(\mu^2-1)}.$$

For $d\le d_0$ the covariance homodyne $x=0$ is optimal. For $d_0\lt d\lt d_1$, the unique $t\in(2/\mu,\mu)$ solving

$$2\alpha d t^3-\mu t+1=0\tag{5.7}$$

gives the optimal finite pure seed through $x=(\mu-t)/\alpha$. For $d\ge d_1$ the signal homodyne $x=1/\mu$ is optimal. At $d_0$ the finite branch meets $x=0$ continuously. At $d_1$ the finite seed $t=2/\mu$ and the signal homodyne are both optimal.

**Proof.** Write the objective in (5.4) as $G_d(x)$. Its derivatives are

$$G_d'(x)=2d-\frac{1-\mu x}{(\mu-\alpha x)^3},\qquad
G_d''(x)=\frac{3-2\mu^2+2\mu\alpha x}{(\mu-\alpha x)^4}.\tag{5.8}$$

The second derivative changes sign at most once, from negative to positive. Thus an interior maximum must lie on the branch $t=\mu-\alpha x>3/(2\mu)$, and its stationary equation is (5.7). At such a point an exact subtraction gives

$$G_d(x)-\frac{2d}{\mu}
=\frac{\mu t-1}{\alpha^2t^3}\frac\mu2
\left(t-\frac1\mu\right)\left(t-\frac2\mu\right).\tag{5.9}$$

It is competitive with the signal endpoint only if $t\ge2/\mu$. If $\mu\le\sqrt2$, that cannot occur at an interior maximum because $t\lt \mu$; comparing endpoints proves (5.6). If $\mu>\sqrt2$, the stationary signal

$$d(t)=\frac{\mu t-1}{2\alpha t^3}$$

is strictly decreasing on $[2/\mu,\mu]$, with endpoint values $d_1,d_0$. For $d\le d_0$, $G_d'(0)\le0$, and the possible interior maximum cannot beat the covariance endpoint; the signal endpoint is also lower. For $d_0\lt d\lt d_1$, the unique maximum starts with positive derivative at zero and beats the covariance endpoint, while (5.9) puts it above the signal endpoint. For $d>d_1$, any interior local maximum loses to the signal endpoint by (5.9), and the covariance endpoint is lower. The endpoint equalities follow from the same formulas. $\square$

For example, at $\mu=2$ the dimensionless thresholds are $d_0=1/16$ and $d_1=1/6$. There is a genuine interval of finite-seed optimal readout between the two homodynes. The assertion concerns the exact all-measurement optimum by (3.1) or (2.7), rather than a comparison of three selected apparatuses.

## 6. Exact collective-block resource laws

### 6.1 Adaptive protocols with a bound on joint copies

Consider either an aligned model of Proposition 2.4 or an arbitrary-direction rank-one model of Theorem 3.1. In the latter, set $u=v/\sqrt D$ for $D>0$ and

$$f(d)=\max_{A\in\mathcal K_1}[2d\,u^{\mathsf T}Au+C(A)].$$

In both cases $g(d)=f(d)-C_*$ is convex with $g(0)=0$, and

$$F_k=kC_*+g(kD)\quad(k\ge0).\tag{6.1}$$

When $D=0$ this is interpreted as $F_k=kC_*$. The continuous extension $k\mapsto kC_*+g(kD)$ is used only to prove a discrete partition inequality.

Fix positive integers $n,b$. A block protocol uses each of the $n$ independent input copies once. At each step, based on the previous classical record, it chooses at most $b$ unused copies and a fixed Gaussian measurement on that block. No quantum system or coherent transformation is retained between blocks, and unmeasured copies have not interacted with previous blocks. Final classical postprocessing is unrestricted. Apparatus choices are parameter-independent functions of the recorded outcomes. The total number of copies used is deterministically $n$; a final empty padded step carries zero information.

**Theorem 6.1 (sharp block bound).** Write $n=qb+r$ with integers $q\ge0$ and $0\le r\lt b$. The optimal local Fisher information in this adaptive block class is

$$F_{n,b}=qF_b+F_r.\tag{6.2}$$

**Proof.** Condition on the preceding record. The remaining probes are still independent copies of the model, and the chosen conditional apparatus is fixed at that record. A block of size $k$ therefore contributes conditional Fisher information at most $F_k$. Conditional score means vanish. The Fisher chain rule adds the expected conditional information, since different score increments have zero cross terms. Gaussian local densities have the required regularity; the uniform sector bounds give finite total information for at most $n$ steps. Recording choices cannot create additional parameter dependence beyond the outcomes from which they were selected. Discarding or processing the record can only reduce information.

For each realized sequence of sizes $(k_i)$, $\sum_i k_i=n$ and $0\le k_i\le b$. Convexity in (6.1) gives

$$\sum_i F_{k_i}\le qF_b+F_r.\tag{6.3}$$

To see this, take two nonextreme positive sizes $x\le y\lt b$ and transfer copies from $x$ to $y$ until either $x=0$ or $y=b$. For $0\le t\le\min(x,b-y)$, convexity makes $g((x-t)D)+g((y+t)D)$ nondecreasing; this follows from monotonicity of convex secant slopes, without differentiability. Repetition leaves only full blocks and at most one residual block. The linear $C_*$ terms do not change. Taking expectation proves the upper bound for adaptive partitions. A predetermined partition into $q$ blocks of size $b$ and one block of size $r$, with each optimal receiver, attains it. $\square$

Thus classical adaptation cannot replace the joint-copy resource in this class. The theorem says nothing about coherent quantum memory between blocks, reusing measured probes or optical circuit-layer depth.

For (5.1), if $bD\le\tau$, then every block $k\le b$ has $F_k=kC_*=kF_1$; no such protocol gains over independent readout, however large $n$ becomes. If $b\ge2$, $bD>\tau$ and $n$ is a positive multiple of $b$, optimal size-$b$ blocks give strict advantage. For $b=1$ every protocol remains separately optimized readout, so $F_{n,1}=nF_1$ at any signal strength. This is an exact activation resource threshold, rather than only a limit in total data size.

### 6.2 Sharpness of the universal information multiplier

For any nontrivial model let $M=2D/\mu$. The separate sector bounds imply

$$F_m\le m(M+C_*),\qquad F_1\ge\max(M,C_*),\qquad
\frac{F_m}{mF_1}\le2.\tag{6.4}$$

As emphasized in Section 1, (6.4) is a direct consequence of the known sector results [1], not a new inequality. Nontrivial means $H\ne0$ or $v\ne0$, ensuring $F_1>0$.

**Theorem 6.2 (sharp multiplier and exact cost).** Fix any $1\lt \mu\le\sqrt2$ and $h\ne0$, and take

$$H=\operatorname{diag}(0,h),\qquad v=(\sqrt D,0)^{\mathsf T},\qquad D=\frac{h^2}{4\mu}.$$

Then, for every $m\ge1$,

$$F_1=C_* =\frac{h^2}{2\mu^2},\qquad
F_m=(2m-1)C_*,\qquad \frac{F_m}{mF_1}=2-\frac1m.\tag{6.5}$$

Consequently the supremum of $F_m/(mF_1)$ over mixed one-mode models and finite copy numbers is exactly $2$. In this family the block optimum is

$$F_{n,b}=C_*\left[2n-\left\lceil\frac nb\right\rceil\right].\tag{6.6}$$

If $n$ is a positive multiple of $b$, the multiplier is exactly $2-1/b$. For $0\lt \epsilon\le1$, achieving multiplier at least $2-\epsilon$ in that setting is equivalent to $b\ge\lceil1/\epsilon\rceil$. For general finite $n$ the exact condition is $\lceil n/b\rceil/n\le\epsilon$.

**Proof.** Equation (5.6) at $d=m/(4\mu)$ gives $h^2f_\mu(d)=mC_*$, proving (6.5) through (5.5). A direct nonnegative rational certificate is also available. For $0\le x\le1/\mu$ and $q(x)=(1-\mu x)/(\mu-\alpha x)$,

$$\frac1{2\mu^2}-\frac{x}{2\mu}-\frac{q(x)^2}{2}
=\frac{x(1-\mu x)[\mu(2-\mu^2)+\alpha^2x]}
{2\mu^2(\mu-\alpha x)^2}\ge0.\tag{6.7}$$

This certifies the one-copy upper bound by $C_*$. Subtracting the amplified objective from the signal homodyne value adds the nonnegative term $(m-1)(1-\mu x)/(2\mu^2)$ to the left side of (6.7). Hence the bright maximum equals $mC_*$. All these are interior mixed models by the local path after (5.1). Letting finite integers $m$ tend to infinity proves sharpness of (6.4). Substituting (6.5) in (6.2), with $F_0=0$, gives (6.6). The integer cost statements follow immediately. $\square$

We do **not** assert that $2-1/m$ is a universal fixed-$m$ upper bound; it is the exact multiplier of the displayed family. The information comparison is against independently **optimized** Gaussian copies. A factor of two in Fisher information corresponds to a factor of one half in the usual asymptotic variance bound, not a one-hundred-percent error reduction.

### 6.3 A rational reference model

Take $\mu=5/4$, $H=\operatorname{diag}(0,1)$ and $v=(1/\sqrt5,0)^{\mathsf T}$, so $h=1$ and $D=1/5$. Then $C_*=8/25$ and $F_m=(2m-1)8/25$. For $n=12$ copies, exact block resources are:

| Maximum joint block size $b$ | Optimal information $F_{12,b}$ | Multiplier over $12F_1$ |
|---:|---:|---:|
| 1 | $96/25$ | $1$ |
| 2 | $144/25$ | $3/2$ |
| 3 | $160/25$ | $5/3$ |
| 4 | $168/25$ | $7/4$ |
| 6 | $176/25$ | $11/6$ |
| 12 | $184/25$ | $23/12$ |

No stochastic adaptation between blocks improves these values under the stated no-memory restriction. A target multiplier $1.9$ needs joint blocks of at least ten copies when the total count is a multiple of the chosen block size. These exact costs describe information extraction, not finite-sample unbiased-estimator attainability or a global Bayesian guarantee.

## 7. Reproducibility and boundaries

The derivations above are analytical. Supporting computations are finite diagnostics, with no claim that numerical search certifies universal optimality.

`code/check_gain_depth.py` verifies seven rational identities symbolically, including (5.8), (5.9) and (6.7). It compares the detector diagram with all stationary polynomial candidates at 298 scalar model points, checks 385 finite convex partition instances and 78 exact rational block enumerations, and evaluates the rational family in Section 6.3. The recorded maximum scalar discrepancy is about $7.11\times10^{-15}$; the partition discrepancy is about $8.89\times10^{-16}$.

`code/check_rank_one_b.py` checks 160 finite instances at $m=1,2,3,5$, including mixed precisions and homodyne limits. It tests (3.2), scalar feasibility, the full-information compression bound and the root candidate evaluation against an independent scalar grid. The minimum observed global-bound slack is positive; semidefinite residuals are within floating-point roundoff. The script does not replace the proof of Theorem 3.1. Both scripts have fixed seeds and save their complete reports beside the source or in `results/`.

The exact-value result has three important boundaries. First, rank-two nonaligned weak/moderate-signal models are not all solved, even though their strict-gain decision is solved. Second, no optimality statement covers nonidentical copies, parameter-dependent apparatus, feed-forward inside a joint block or coherent memory across blocks. Third, ideal homodyne is included by definition, while a generic singular precision is otherwise justified only as a limit; every receiver explicitly attaining our exact formulas is a finite one-mode seed or an allowed homodyne.

The earlier aligned, traceless, balanced and strong-signal results remain separate valid claims at their original scopes. Their full proofs and historical limitations are preserved in the predecessor manuscripts [8]. No full-paper proof-assistant verification is asserted. These are written mathematical results with explicit computational checks, not a claim of journal acceptance.

## References

[1] J. Navarro, S. Morelli, M. Sanz and M. Mehboudi, *On super additivity of Fisher information in fully Gaussian metrology*, arXiv:2512.20534v1 (2025). https://arxiv.org/html/2512.20534v1

[2] C. Oh et al., *Optimal Gaussian measurements for phase estimation in single-mode Gaussian metrology*, npj Quantum Information **5**, 10 (2019). DOI: https://doi.org/10.1038/s41534-019-0124-4. Author version: https://arxiv.org/abs/1805.08495

[3] M. F. B. Cenni, L. Lami, A. Acín and M. Mehboudi, *Thermometry of Gaussian quantum systems using Gaussian measurements*, Quantum **6**, 743 (2022). DOI: https://doi.org/10.22331/q-2022-06-23-743

[4] Anonymous candidate, *One bright mode is enough: exact finite-copy Gaussian Fisher information for pure single-mode models*, version 1.0.0-candidate (2026), unrefereed. https://www.evidencepress.org/releases/finite-copy-gaussian-metrology/ ; author-reported archival DOI: https://doi.org/10.5281/zenodo.23837733. Technical source inspected at commit `c8620b1d05a804a7753c74dd9cb80549d9b551ba` of `ipitchford/finite-copy-gaussian-metrology`.

[5] Y. Wang and S. Zhou, *Limitations of Gaussian Measurements in Quantum Imaging*, Physical Review Letters **135**, 120201 (2025). DOI: https://doi.org/10.1103/hnhp-jhr2. Author full text: https://arxiv.org/html/2503.06363v2

[6] J. Liu, Z. Wang and D. Ma, *Gaussian Fisher Information Is Superadditive*, arXiv:2610.02625v1 (2026). https://arxiv.org/abs/2610.02625

[7] C. Oh, C. Lee, L. Banchi, S.-Y. Lee, C. Rockstuhl and H. Jeong, *Optimal measurements for quantum fidelity between Gaussian states and its relevance to quantum metrology*, Physical Review A **100**, 012323 (2019). DOI: https://doi.org/10.1103/PhysRevA.100.012323. https://arxiv.org/abs/1901.02994

[8] *Mixed single-mode Gaussian metrology: finite-copy exact regions*, predecessor mathematical manuscripts: the original mixed-model manuscript, its strong-signal continuation, and its balanced-traceless continuation. Unpublished mathematical predecessors, used with the explicit scope attribution in Sections 1 and 2.

[9] Grzywa, Dolata and Bartkiewicz, *Homodyne versus heterodyne detection near Gaussian states: Fraction of the quantum Fisher information recovered*, arXiv:2610.38671v2 (2026). Located record: https://arxiv.org/abs/2610.38671. Full-text access was unavailable in the present literature check; it is not used as a proof input or a verified theorem-level novelty exclusion.
