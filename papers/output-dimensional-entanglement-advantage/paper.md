# Output-Dimensional Bounds and Quadratic Separations for Entanglement-Assisted Communication

**Research manuscript — 28 November 2026**


## Abstract

We prove that the advantage of entanglement assistance in finite-dimensional classical communication admits a bound depending only on the output space. For a quantum channel whose joint output support has dimension \(m\) and whose image has real affine dimension \(r\), we show that its maximum reference-output mutual information is at most \(16mr\) times its one-use Holevo information. Since \(r\le m^2-1\), this gives a uniform output-dimension bound independent of the input dimension and of the smallest nonzero eigenvalues of the channel outputs. The proof combines a determinant-maximizing state in the actual channel image, a binary-ensemble lower bound for the output Bogoliubov--Kubo--Mori quadratic radius, and a coordinate estimate for arbitrary ancillary amplification. All estimates are made on the effective output support, so singular ambient outputs require no spectral lower bound. Standard coding theorems convert the entropic inequality into the corresponding comparison of operational capacities. We also construct explicit entanglement-breaking channels with arbitrary prescribed output dimension \(m\ge2\), for which the ratio of the two entropy functionals converges to \(m^2-1\). Uniform two-sided finite-parameter estimates establish this limit without assuming exact optimality of a maximally entangled input. The optimal output-dimensional growth therefore lies between quadratic and cubic.

## 1. Introduction and main result

Entanglement shared between a sender and a receiver can increase the rate of classical communication through a noisy quantum channel. The extent of this increase depends on the channel. Wolff, Belzig, Christandl, Durhuus, and Tomamichel proved a uniform bound of order \(d^2/\log d\), where \(d\) is the input dimension, and asked whether a uniform bound can instead depend only on the output dimension [WBCDT25]. We establish such a bound.

The main theorem is formulated entirely in terms of finite-dimensional entropy functionals. Its operational interpretation uses established coding theorems and is separated from the proof. Section 7 supplies a complementary quadratic separation, with all new finite-matrix and entropy estimates proved in Sections 8 and 9. In particular, no additivity assumption for the unassisted Holevo information is made.

For a nonzero finite-dimensional complex Hilbert space \(A\), let \(\mathcal S(A)\) denote its density matrices. Let
\[
 T:\mathcal B(A)\longrightarrow\mathcal B(B)
\]
be a completely positive trace-preserving linear map. We use natural logarithms and put \(0\log0=0\). The entropy of a state is
\[
 S(\rho)=-\operatorname{Tr}\rho\log\rho.
\tag{1.1}
\]
Define its one-use Holevo information by
\[
 H(T)=\sup_{\{p_x,\rho_x\}_{x=1}^{N}}
 \left\{S\!\left(\sum_{x=1}^{N}p_xT(\rho_x)\right)
       -\sum_{x=1}^{N}p_xS(T(\rho_x))\right\},
\tag{1.2}
\]
where the supremum is over all finite ensembles of input states with \(p_x\ge0\) and \(\sum_xp_x=1\). Define
\[
 E(T)=\sup_{|\psi\rangle\in R\otimes A,\ \|\psi\|=1}
 I(R:B)_{(\operatorname{id}_R\otimes T)(|\psi\rangle\langle\psi|)},
 \qquad \dim R=\dim A,
\tag{1.3}
\]
where
\[
 I(R:B)_\omega=S(\omega_R)+S(\omega_B)-S(\omega_{RB}).
\tag{1.4}
\]
Both quantities in (1.2)--(1.3) are measured in nats. Larger finite reference systems do not enlarge (1.3), because a pure reference-input state has Schmidt rank at most \(\dim A\).

The **effective output space** is
\[
 U=\operatorname{span}\{\operatorname{ran}T(\rho):\rho\in\mathcal S(A)\},
 \qquad m=\dim U.
\tag{1.5}
\]
The real affine dimension of the channel image is
\[
 r=\dim_{\mathbb R}
 \operatorname{span}_{\mathbb R}
 \{T(\rho)-T(\eta):\rho,\eta\in\mathcal S(A)\}.
\tag{1.6}
\]
These differences are traceless Hermitian matrices on \(U\), so
\[
 0\le r\le m^2-1.
\tag{1.7}
\]

### Theorem 1.1. Output-dimension bound

For every finite-dimensional quantum channel,
\[
 \boxed{E(T)\le16mr\,H(T)\le16m(m^2-1)H(T).}
\tag{1.8}
\]
If \(r=0\), both entropy functionals vanish and (1.8) is read without taking any ratio. No lower bound on a nonzero output eigenvalue and no upper bound on \(\dim A\) are required.

The theorem supplies an affirmative answer to the output-dimension boundedness question in the stated finite-dimensional setting. It does not determine the optimal constant or dimension dependence.

### Corollary 1.2. Operational interpretation

Let \(C_E(T)\) and \(C(T)\) be the usual entanglement-assisted and unassisted classical capacities, in bits per channel use. The established coding identities and lower bound
\[
 C_E(T)=\frac{E(T)}{\log2},
 \qquad C(T)\ge\frac{H(T)}{\log2}
\tag{1.9}
\]
imply
\[
 C_E(T)\le16mr\,C(T)\le16m(m^2-1)C(T).
\tag{1.10}
\]
Equation (1.9) is imported from the entanglement-assisted coding theorem [BSST02] and the Holevo--Schumacher--Westmoreland theorem [SW97, Hol98]. These coding theorems are not reproved or claimed as new here; the new mathematical statement is (1.8).

### 1.1. Relation to earlier work

The cited input-dimension result [WBCDT25] also bounds the entanglement-assisted capacity by a multiple of the one-use Holevo information. Our argument uses the same classical entropy functionals but controls the ancillary amplification through the finite-dimensional output image. A second ingredient is necessary: a quadratic radius about a convenient output state does not automatically compare with the minimized relative-entropy information radius.

Belzig's thesis [Bel23, Chapter 4] previously obtained output-dimension estimates for substantial classes of channels, with an additional dependence on the minimum eigenvalue of a divergence center. Its discussion on page 132 identifies rank-changing limiting families as an unresolved case. Our bound removes that spectral parameter. The argument does not identify the determinant-maximizing center below with a relative-entropy minimizing center; a binary ensemble supplies the missing comparison directly.

## 2. Reduction to the effective support and an output center

All outputs can be regarded as matrices on \(U\). This changes neither entropy nor mutual information: it only removes zero eigenvalues. The channel applied to any matrix also has support in \(U\), because density matrices span the real vector space of Hermitian matrices, and Hermitian matrices complex-linearly span \(\mathcal B(A)\). We therefore assume for the rest of the proof that \(B=U\) and \(\dim B=m\).

### Lemma 2.1. A determinant-maximizing domination center

There is a state \(\sigma\in T(\mathcal S(A))\), positive definite on \(B\), such that
\[
 T(\rho)\le m\sigma\qquad(\rho\in\mathcal S(A)).
\tag{2.1}
\]

**Proof.** The channel image
\[
 \mathcal K=T(\mathcal S(A))
\]
is compact and convex. By the definition of \(U\), a finite collection \(\omega_1,\ldots,\omega_k\in\mathcal K\) has ranges spanning \(B\). Their average has trivial kernel: a vector in its kernel must lie in the kernel of every \(\omega_j\), and is therefore orthogonal to every range. Hence the average is positive definite.

The determinant, a continuous function on \(\mathcal K\), consequently attains a strictly positive maximum. Choose a maximizer \(\sigma\). It is positive definite, and also maximizes \(\log\det\) over the positive definite elements of \(\mathcal K\).

Fix \(\omega\in\mathcal K\). Since \(\sigma+t(\omega-\sigma)\in\mathcal K\) for \(0\le t\le1\), the right derivative of \(\log\det\) at \(t=0\) is nonpositive. The determinant derivative gives
\[
 0\ge\operatorname{Tr}\sigma^{-1}(\omega-\sigma)
 =\operatorname{Tr}(\sigma^{-1/2}\omega\sigma^{-1/2})-m.
\tag{2.2}
\]
The matrix \(\sigma^{-1/2}\omega\sigma^{-1/2}\) is positive semidefinite. Its largest eigenvalue is bounded by its trace, so it is at most \(mI\). Conjugating gives \(\omega\le m\sigma\). ∎

Fix this center throughout. Because it belongs to the channel image, an input state \(\eta_0\) satisfies
\[
 T(\eta_0)=\sigma.
\tag{2.3}
\]

## 3. Entropy Hessians on positive matrices

For a positive definite matrix \(P\), define the linear operator
\[
 \mathcal D_P(X)=\int_0^\infty
   (P+sI)^{-1}X(P+sI)^{-1}\,ds.
\tag{3.1}
\]
The integral converges in finite dimension. Near infinity its norm is bounded by a constant times \((1+s)^{-2}\); near zero \(P\) is invertible. For Hermitian \(X\), set
\[
 K_P(X)=\operatorname{Tr}X\mathcal D_P(X).
\tag{3.2}
\]
This is the Bogoliubov--Kubo--Mori quadratic form. These analytic tools are established: in particular, the upper relative-entropy comparison below is [WBCDT25, Eq. (7)]. We include proofs to specify all support and endpoint conventions. The new contribution is the output-image comparison assembled in Sections 2, 4, and 5, not the introduction of this Hessian.

### Lemma 3.1. Spectral representation and entropy differentiation

In an orthonormal eigenbasis \(P=\operatorname{diag}(p_a)\),
\[
 K_P(X)=\sum_{a,b}w(p_a,p_b)|X_{ab}|^2,
\tag{3.3}
\]
where
\[
 w(x,y)=\int_0^\infty\frac{ds}{(x+s)(y+s)}
 =\begin{cases}
  (\log x-\log y)/(x-y),&x\ne y,\\
  1/x,&x=y.
 \end{cases}
\tag{3.4}
\]
In particular, \(w\) is positive, decreasing in each argument, and satisfies \(w(cx,cy)=c^{-1}w(x,y)\) for \(c>0\). If \(P+tX>0\) on an interval, then
\[
 \frac{d}{dt}\operatorname{Tr}(P+tX)\log(P+tX)
 =\operatorname{Tr}X[\log(P+tX)+I]
\tag{3.5}
\]
and
\[
 \frac{d^2}{dt^2}\operatorname{Tr}(P+tX)\log(P+tX)
 =K_{P+tX}(X).
\tag{3.6}
\]

**Proof.** In the eigenbasis of \(P\), equation (3.1) multiplies entry \(X_{ab}\) by the integral in (3.4). Direct integration gives the stated divided difference, including its continuous value on the diagonal. Taking the trace in (3.2) and using \(X_{ba}=\overline{X_{ab}}\) gives (3.3). Positivity, coordinate monotonicity, and homogeneity follow directly from the integral.

The integral representation
\[
 \log P=\int_0^\infty\big[(1+s)^{-1}I-(P+sI)^{-1}\big]\,ds
\tag{3.7}
\]
and the inverse derivative show that the derivative of \(\log(P+tX)\) is \(\mathcal D_{P+tX}(X)\). On every compact subinterval of positive definiteness, the differentiated integrand has an integrable norm bound, justifying differentiation under the integral. The product rule for the trace then gives (3.5), because in an eigenbasis of \(Q=P+tX\),
\[
 \operatorname{Tr}Q\mathcal D_Q(X)=\operatorname{Tr}X.
\]
Differentiating (3.5) once more yields (3.6). ∎

### Lemma 3.2. Order and scaling

For positive definite \(P,Q\) and Hermitian \(X\),
\[
 P\le Q\quad\Longrightarrow\quad K_P(X)\ge K_Q(X),
\tag{3.8}
\]
and
\[
 K_{cP}(X)=c^{-1}K_P(X)\qquad(c>0).
\tag{3.9}
\]
Consequently,
\[
 0\lt Q\le cP\quad\Longrightarrow\quad K_Q(X)\ge c^{-1}K_P(X).
\tag{3.10}
\]

**Proof.** For a fixed \(s\ge0\), put \(A_s=(P+sI)^{-1}\) and \(B_s=(Q+sI)^{-1}\). The order reversal of matrix inversion gives \(A_s\ge B_s\ge0\). One has
\[
\begin{aligned}
 &\operatorname{Tr}(XA_sXA_s-XB_sXB_s)\\
 &\qquad=\operatorname{Tr}[X(A_s-B_s)XA_s]
          +\operatorname{Tr}[XB_sX(A_s-B_s)]\ge0.
\end{aligned}
\tag{3.11}
\]
Both terms are nonnegative: \(X(A_s-B_s)X\) and \(XB_sX\) are positive semidefinite, and the trace of the product of two positive semidefinite matrices is nonnegative. Integrating proves (3.8). Equation (3.9) follows by the substitution \(s=cu\) in (3.1), and (3.10) follows from (3.8)--(3.9). ∎

### Lemma 3.3. Relative entropy controlled by the Hessian

For a state \(\omega\ge0\) and a positive definite state \(P\), define
\[
 D(\omega\|P)=\operatorname{Tr}\omega\log\omega-\operatorname{Tr}\omega\log P.
\]
Then
\[
 0\le D(\omega\|P)\le K_P(\omega-P).
\tag{3.12}
\]

**Proof.** Put \(X=\omega-P\), so \(\operatorname{Tr}X=0\), and \(f(t)=\operatorname{Tr}(P+tX)\log(P+tX)\). First replace \(\omega\) by \(P+aX\), where \(0\lt a\lt 1\). Taylor's formula, using Lemma 3.1, gives
\[
 D(P+aX\|P)=\int_0^a(a-t)K_{P+tX}(X)\,dt.
\tag{3.13}
\]
The integrand is nonnegative. Moreover,
\[
 P+tX=(1-t)P+t\omega\ge(1-t)P,
\]
so Lemma 3.2 gives \(K_{P+tX}(X)\le(1-t)^{-1}K_P(X)\). Therefore
\[
 0\le D(P+aX\|P)
 \le K_P(X)\int_0^a\frac{a-t}{1-t}\,dt
 \le K_P(X).
\tag{3.14}
\]
As \(a\uparrow1\), continuity of \(x\log x\) at zero and boundedness of \(\log P\) give \(D(P+aX\|P)\to D(\omega\|P)\). This proves (3.12), including singular \(\omega\). ∎

## 4. From an output quadratic radius to Holevo information

Let
\[
 R_\sigma(Y)=\operatorname{Tr}(Y)\sigma,
 \qquad L=T-R_\sigma,
\tag{4.1}
\]
and define
\[
 \delta=\max_{\rho\in\mathcal S(A)}K_\sigma(L(\rho)).
\tag{4.2}
\]
The maximum exists and is finite because the state space is compact, \(L\) is linear, and \(\sigma\) is positive definite.

### Lemma 4.1. Binary-ensemble lower bound

For the center from Lemma 2.1,
\[
 H(T)\ge\frac{\delta}{8m}.
\tag{4.3}
\]

**Proof.** Fix any input state \(\rho\), write \(\omega=T(\rho)\), and let \(X=\omega-\sigma\). Along the segment \(\omega_t=\sigma+tX\), equations (2.1) and (2.3) give
\[
 0\lt \omega_t\le[(1-t)+tm]\sigma\le m\sigma
 \qquad(0\le t\lt 1).
\tag{4.4}
\]
If \(f(t)=\operatorname{Tr}\omega_t\log\omega_t\), Lemmas 3.1--3.2 imply
\[
 f''(t)\ge m^{-1}K_\sigma(X).
\tag{4.5}
\]
It follows that \(f(t)-t^2K_\sigma(X)/(2m)\) is convex on \([0,1)\). Continuity of entropy extends that convex function to \([0,1]\). Its midpoint inequality is
\[
 \frac{f(0)+f(1)}2-f(1/2)\ge\frac{K_\sigma(X)}{8m}.
\tag{4.6}
\]
The left side is exactly the Holevo information of the two-input ensemble
\[
 \{(1/2,\eta_0),(1/2,\rho)\},
\]
whose average output is \((\sigma+\omega)/2\). It is bounded above by \(H(T)\). Taking the maximum over \(\rho\) proves (4.3). ∎

This argument requires \(\sigma\) to be an output, not an optimal information-radius center. In particular, it does not use an unjustified comparison between \(H(T)\) and \(\sup_\rho D(T(\rho)\|\sigma)\) in the wrong direction.

## 5. A coordinate bound for ancillary amplification

Let
\[
 V=\operatorname{span}_{\mathbb R}\{L(\rho):\rho\in\mathcal S(A)\}.
\tag{5.1}
\]
Since \(\sigma=T(\eta_0)\), this is precisely the real difference span in (1.6), of dimension \(r\). It consists of traceless Hermitian matrices. Every \(L(Y)\), for \(Y\in\mathcal B(A)\), belongs to its complexification \(V_{\mathbb C}\).

Polarizing \(K_\sigma\) gives the real inner product
\[
 \langle X,Y\rangle_\sigma=\operatorname{Tr}X\mathcal D_\sigma(Y)
 \qquad(X,Y\text{ Hermitian}).
\tag{5.2}
\]
Its symmetry and positive definiteness follow from the positive spectral weights in (3.3). Choose an orthonormal basis \(H_1,\ldots,H_r\) of \(V\) for this inner product, and put
\[
 B_\alpha=\mathcal D_\sigma(H_\alpha),
 \qquad A_\alpha=L^*(B_\alpha).
\tag{5.3}
\]
Here \(L^*\) is the Hilbert--Schmidt adjoint, equivalently the trace adjoint on Hermitian inputs. Both \(B_\alpha\) and \(A_\alpha\) are Hermitian, because \(\mathcal D_\sigma\) and \(L^*\) preserve Hermiticity.

### Lemma 5.1. Coordinates and operator bounds

If \(\sigma=\operatorname{diag}(\mu_a)\), then for every \(Y\in V_{\mathbb C}\),
\[
 \sum_{a,b}w(\mu_a,\mu_b)|Y_{ab}|^2
 =\sum_{\alpha=1}^r|\operatorname{Tr}(B_\alpha Y)|^2.
\tag{5.4}
\]
Moreover,
\[
 \|A_\alpha\|_\infty^2\le\delta\qquad(1\le\alpha\le r).
\tag{5.5}
\]

**Proof.** For Hermitian \(Y\in V\), orthonormal expansion gives coefficient \(\langle H_\alpha,Y\rangle_\sigma=\operatorname{Tr}(B_\alpha Y)\), and Parseval's identity gives (5.4). For general \(Y=Y_1+iY_2\in V_{\mathbb C}\), with \(Y_1,Y_2\in V\), the Hermitian extension of the inner product gives the same identity with absolute squares. The cross terms cancel because the inner product on Hermitian pairs is real and symmetric.

Apply (5.4) to \(L(\rho)\). Using (4.2) and the adjoint relation yields
\[
 \sum_{\alpha=1}^r[\operatorname{Tr}(\rho A_\alpha)]^2\le\delta
 \qquad(\rho\in\mathcal S(A)).
\tag{5.6}
\]
For each fixed \(\alpha\), choose \(\rho\) to be a rank-one eigenprojection for an eigenvalue of \(A_\alpha\) of largest absolute value. The corresponding term in (5.6) is \(\|A_\alpha\|_\infty^2\), proving (5.5). ∎

The scalar estimate used next is also the comparison in [WBCDT25, Eq. (13)]; the subsequent output-coordinate summation is the new step.

### Lemma 5.2. Schmidt-weight comparison

For positive numbers \(u,v,x,y\),
\[
 uv\,w(ux,vy)\le\max(u,v)\,w(x,y)
 \le(u+v)w(x,y).
\tag{5.7}
\]

**Proof.** Let \(s=\min(u,v)>0\). Since \(ux\ge sx\) and \(vy\ge sy\), coordinate monotonicity and homogeneity give
\[
 w(ux,vy)\le w(sx,sy)=s^{-1}w(x,y).
\]
Multiplication by \(uv\) gives the first inequality, and \(\max(u,v)\le u+v\) gives the second. ∎

### Proposition 5.3. Dimension-free ancillary estimate

For every pure reference-input state \(\psi=|\psi\rangle\langle\psi|\), restrict the reference to the support of \(\rho_R=\operatorname{Tr}_A\psi\), and put
\[
 \tau=\rho_R\otimes\sigma,
 \qquad\Delta=(\operatorname{id}_R\otimes L)(\psi).
\tag{5.8}
\]
Then \(\tau>0\) on that restricted space and
\[
 K_\tau(\Delta)\le2r\delta.
\tag{5.9}
\]

**Proof.** Write the positive Schmidt coefficients as
\[
 |\psi\rangle=\sum_{i=1}^{n}\sqrt{\lambda_i}\,|i\rangle_R|v_i\rangle_A,
 \qquad\lambda_i>0,\qquad\sum_i\lambda_i=1.
\tag{5.10}
\]
The vectors \(v_i\) are orthonormal. The input dimension may exceed \(n\). Let \(P_A\) be the orthogonal projector onto their span, and \(\rho_A=\sum_i\lambda_i|v_i\rangle\langle v_i|\).

In the eigenbasis of \(\tau\), its eigenvalues are \(\lambda_i\mu_a\), and
\[
 \Delta_{ia,jb}=\sqrt{\lambda_i\lambda_j}
     [L(|v_i\rangle\langle v_j|)]_{ab}.
\tag{5.11}
\]
Use Lemma 5.2 in the spectral representation (3.3), then apply (5.4):
\[
\begin{aligned}
 K_\tau(\Delta)
 &\le\sum_{i,j}(\lambda_i+\lambda_j)
       \sum_{a,b}w(\mu_a,\mu_b)
         |[L(|v_i\rangle\langle v_j|)]_{ab}|^2\\
 &=\sum_{\alpha=1}^{r}\sum_{i,j}(\lambda_i+\lambda_j)
       |\langle v_j|A_\alpha|v_i\rangle|^2\\
 &=2\sum_{\alpha=1}^{r}\operatorname{Tr}
          (\rho_A A_\alpha P_A A_\alpha)\\
 &\le2\sum_{\alpha=1}^{r}\operatorname{Tr}(\rho_A A_\alpha^2)
 \le2r\delta.
\end{aligned}
\tag{5.12}
\]
The equality in the third line uses Hermiticity of \(A_\alpha\). The next inequality follows from \(P_A\le I\), which implies \(A_\alpha P_A A_\alpha\le A_\alpha^2\). The final inequality is (5.5) and \(\operatorname{Tr}\rho_A=1\). This also covers deficient Schmidt rank. ∎

The last estimate depends on the real dimension of the output difference span, rather than on the number of Schmidt coefficients. That is what makes a bound uniform in the input dimension possible.

## 6. Proof of Theorem 1.1

Fix a pure reference-input state \(\psi\) and write
\[
 \omega_{RB}=(\operatorname{id}_R\otimes T)(\psi).
\]
Its reference marginal is \(\rho_R\), since \(T\) is trace preserving. With \(\tau,\Delta\) from (5.8), one has \(\omega_{RB}-\tau=\Delta\). Lemma 3.3 and Proposition 5.3 therefore give
\[
 D(\omega_{RB}\|\rho_R\otimes\sigma)\le2r\delta.
\tag{6.1}
\]
By diagonalizing the tensor product in the second argument,
\[
 D(\omega_{RB}\|\rho_R\otimes\sigma)
 =I(R:B)_\omega+D(\omega_B\|\sigma).
\tag{6.2}
\]
The last relative entropy is nonnegative by Lemma 3.3. It follows that \(I(R:B)_\omega\le2r\delta\). Taking the supremum over \(\psi\) gives
\[
 E(T)\le2r\delta.
\tag{6.3}
\]
Combining (6.3) with Lemma 4.1 yields
\[
 E(T)\le16mr\,H(T).
\]
Equation (1.7) gives the remaining inequality in (1.8).

If \(r=0\), all channel outputs equal \(\sigma\). Since states span the matrix algebra, \(T=R_\sigma\). Then every ensemble has zero Holevo information and \((\operatorname{id}\otimes T)(\psi)=\rho_R\otimes\sigma\), so every reference-output mutual information also vanishes. Thus the theorem also holds in this case. ∎

## 7. An explicit quadratic separation

The next theorem shows that the output-dimensional enhancement need not be linear. For each integer \(m\ge2\), put

\[
 r=m^2-1,\qquad q=\lfloor r/2\rfloor,\qquad d=2^q.
\tag{7.1}
\]

Let \(F_1,\ldots,F_r\) be a real basis of the traceless Hermitian \(m\times m\) matrices, normalized by

\[
 \operatorname{Tr}(F_\alpha F_\beta)=\delta_{\alpha\beta}/m.
\tag{7.2}
\]

Let \(\Gamma_1,\ldots,\Gamma_r\) be the explicit \(d\times d\) Clifford matrices constructed in Lemma 8.1. For

\[
 0\lt \varepsilon\le\frac1{2r\sqrt m},
 \qquad t=\varepsilon\sqrt m,\qquad u=r\varepsilon\sqrt m,
\tag{7.3}
\]

define

\[
 T_\varepsilon(X)=\operatorname{Tr}(X)\frac{I_m}{m}
       +\varepsilon\sum_{\alpha=1}^r
             \operatorname{Tr}(\Gamma_\alpha X)F_\alpha.
\tag{7.4}
\]

### Theorem 7.1. Finite-parameter bounds and a quadratic limit

The map \(T_\varepsilon:M_d(\mathbb C)\to M_m(\mathbb C)\) is an entanglement-breaking quantum channel, with effective output dimension \(m\) and image affine dimension \(r=m^2-1\). It satisfies

\[
 \frac{\varepsilon^2}{2(1+t)}\le H(T_\varepsilon)
          \le\frac{\varepsilon^2}{2(1-t)},
\tag{7.5}
\]

\[
 \frac{r\varepsilon^2}{2(1+u)}\le E(T_\varepsilon)
          \le\frac{r\varepsilon^2}{2(1-u)}.
\tag{7.6}
\]

In particular \(H(T_\varepsilon)>0\), and

\[
 r\frac{1-t}{1+u}
 \le\frac{E(T_\varepsilon)}{H(T_\varepsilon)}
 \le r\frac{1+t}{1-u}.
\tag{7.7}
\]

For each fixed \(m\ge2\),

\[
 \boxed{\lim_{\varepsilon\downarrow0}
 \frac{E(T_\varepsilon)}{H(T_\varepsilon)}=m^2-1.}
\tag{7.8}
\]

The construction imposes no assertion that the maximally entangled input is exactly optimal for a nonzero \(\varepsilon\). Both capacities themselves vanish in the limit; (7.8) is a statement about their relative rate of vanishing. The limit is taken at fixed \(m\), within the completely positive interval (7.3).

### Corollary 7.2. Worst-case growth and operational interpretation

Let \(G(m)\) be the supremum of \(E(T)/H(T)\) over all finite-dimensional channels having effective output dimension \(m\), arbitrary finite input dimension, and \(H(T)>0\). For every \(m\ge2\),

\[
 m^2-1\le G(m)\le16m(m^2-1).
\tag{7.9}
\]

Thus no bound of order \(O(m)\) can hold uniformly over this class. For the particular family (7.4), the entanglement-breaking additivity theorem [Shor02], together with [SW97, Hol98], gives \(C(T_\varepsilon)=H(T_\varepsilon)/\log2\). Combining this existing identification with [BSST02] yields

\[
 \lim_{\varepsilon\downarrow0}
 \frac{C_E(T_\varepsilon)}{C(T_\varepsilon)}=m^2-1.
\tag{7.10}
\]

The operational supremum of \(C_E/C\), over channels with positive \(C\), is likewise between the bounds in (7.9). These operational statements use the cited coding and additivity theorems as external established results. Sections 8 and 9 prove all new finite-dimensional claims (7.4)--(7.9); they do not provide new proofs of those coding theorems.

## 8. Channel construction and its exact image

### Lemma 8.1. Explicit Clifford representation

Let

\[
 X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
 Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]

For \(1\le j\le q\), set

\[
 \Gamma_{2j-1}=Z^{\otimes(j-1)}\otimes X\otimes I^{\otimes(q-j)},
 \qquad
 \Gamma_{2j}=Z^{\otimes(j-1)}\otimes Y\otimes I^{\otimes(q-j)}.
\tag{8.1}
\]

If \(r=2q+1\), append \(\Gamma_{2q+1}=Z^{\otimes q}\). Then each \(\Gamma_\alpha\) is traceless and Hermitian, and

\[
 \Gamma_\alpha^2=I_d,\qquad
 \Gamma_\alpha\Gamma_\beta=-\Gamma_\beta\Gamma_\alpha\quad(\alpha\ne\beta),
 \qquad
 \operatorname{Tr}(\Gamma_\alpha\Gamma_\beta)=d\delta_{\alpha\beta}.
\tag{8.2}
\]

**Proof.** Since \(m\ge2\), one has \(r\ge3\) and \(q\ge1\), so the optional last matrix is also traceless. Hermiticity and the square identity follow factor by factor. In a pair with different first \(X\) or \(Y\) positions, the earlier such position meets \(Z\) in the other word, giving one anticommutation. All other positions commute. A same-position \(X,Y\) pair also anticommutes exactly once. The optional \(Z^{\otimes q}\) anticommutes with each other word at its unique \(X\) or \(Y\) position. Each word has a traceless factor, so its trace is zero. Finally trace cyclicity and anticommutation give zero trace for the product of distinct words, while the square identity gives trace \(d\) on the diagonal. ∎

An explicit output basis in (7.2) is available from matrix units: for \(1\le j\lt k\le m\), use

\[
 \frac{E_{jk}+E_{kj}}{\sqrt{2m}},\qquad
 \frac{i(E_{jk}-E_{kj})}{\sqrt{2m}},
\tag{8.3}
\]

and, for \(1\le\ell\le m-1\), use

\[
 \frac{\sum_{j=1}^{\ell}E_{jj}-\ell E_{\ell+1,\ell+1}}
      {\sqrt{m\ell(\ell+1)}}.
\tag{8.4}
\]

Multiplication of matrix units verifies (7.2); these \(m(m-1)+(m-1)=m^2-1\) orthogonal nonzero matrices form the required basis. No field extension of the quantum system is involved in this real basis choice.

### Lemma 8.2. The expectation ball

For \(a\in\mathbb R^r\), define \(G(a)=\sum_\alpha a_\alpha\Gamma_\alpha\). Then

\[
 G(a)^2=\|a\|_2^2I_d.
\tag{8.5}
\]

The set of vectors \((\operatorname{Tr}\rho\Gamma_\alpha)_{\alpha=1}^r\), as \(\rho\) ranges over all input states, is exactly the closed Euclidean unit ball.

**Proof.** Expanding the square and using (8.2) cancels every mixed term and proves (8.5). If \(a_\alpha=\operatorname{Tr}\rho\Gamma_\alpha\), then for each real unit vector \(v\),

\[
 |v\cdot a|=|\operatorname{Tr}\rho G(v)|
 \le\|G(v)\|_\infty=1.
\]

Euclidean duality gives \(\|a\|_2\le1\). Conversely, for \(\|a\|_2\le1\),

\[
 \rho_a=\frac{I_d+G(a)}d
\tag{8.6}
\]

is positive semidefinite, because every eigenvalue of \(G(a)\) lies in \([-1,1]\). It has trace one by tracelessness. Equation (8.2) yields \(\operatorname{Tr}(\rho_a\Gamma_\beta)=a_\beta\). ∎

Writing \(\sigma=I_m/m\) and \(F(a)=\sum_\alpha a_\alpha F_\alpha\), the image of (7.4) is consequently

\[
 \{\sigma+\varepsilon F(a):\|a\|_2\le1\}.
\tag{8.7}
\]

It has affine dimension \(r\), and contains the full-rank state \(\sigma\). Furthermore,

\[
 \operatorname{Tr}F(a)^2=\|a\|_2^2/m,
 \qquad \|F(a)\|_\infty\le\|a\|_2/\sqrt m.
\tag{8.8}
\]

### Lemma 8.3. A finite measure-and-prepare realization

The map (7.4) is completely positive, trace preserving, and entanglement breaking throughout (7.3).

**Proof.** Define effects and prepared states by

\[
 E_{\alpha,\pm}=\frac{I_d\pm\Gamma_\alpha}{2r},
 \qquad \sigma_{\alpha,\pm}=\frac{I_m}m\pm r\varepsilon F_\alpha.
\tag{8.9}
\]

The effects are positive semidefinite and sum to \(I_d\). Each prepared matrix has trace one; by (8.8) its least eigenvalue is at least \((1-u)/m>0\). Direct expansion gives, for every complex matrix \(X\),

\[
 T_\varepsilon(X)=\sum_{\alpha,\pm}
         \operatorname{Tr}(E_{\alpha,\pm}X)\sigma_{\alpha,\pm}.
\tag{8.10}
\]

For an arbitrary finite ancillary space \(R\) and a positive input \(W_{RA}\), applying this map to the second subsystem produces a sum of tensor products

\[
 (\operatorname{id}_R\otimes T_\varepsilon)(W)
   =\sum_{\alpha,\pm} W_{R,\alpha,\pm}\otimes\sigma_{\alpha,\pm},
\tag{8.11}
\]

where

\[
 W_{R,\alpha,\pm}=
 \operatorname{Tr}_A[(I_R\otimes E_{\alpha,\pm}^{1/2})
                     W(I_R\otimes E_{\alpha,\pm}^{1/2})]\ge0.
\]

Thus the map is completely positive, and the sum-of-effects identity proves trace preservation. If \(W\) is a state, the traces of the nonzero conditional matrices give convex weights summing to one, making (8.11) a separable state after their normalization. This is precisely the entanglement-breaking property. ∎

## 9. Two-sided entropy estimates

### Lemma 9.1. Entropy sandwich

Suppose \(\eta>0\) and \(\omega\) are density matrices and

\[
 (1-v)\eta\le\omega\le(1+v)\eta,\qquad 0\le v\lt 1.
\tag{9.1}
\]

Then

\[
 \frac{K_\eta(\omega-\eta)}{2(1+v)}
 \le D(\omega\|\eta)
 \le\frac{K_\eta(\omega-\eta)}{2(1-v)}.
\tag{9.2}
\]

**Proof.** Every point on the segment \(\eta+s(\omega-\eta)\), \(0\le s\le1\), lies between \((1-v)\eta\) and \((1+v)\eta\) and is positive definite. Taylor's integral formula (3.13) now applies at \(a=1\). Lemma 3.2 bounds the Hessian between \(K_\eta/(1+v)\) and \(K_\eta/(1-v)\). Integrating the weight \(1-s\) gives \(1/2\) and proves (9.2). ∎

### Proposition 9.2. The Holevo bounds

The two inequalities in (7.5) hold.

**Proof.** For an actual output \(\omega=\sigma+\varepsilon F(a)\), (8.8) gives

\[
 (1-t)\sigma\le\omega\le(1+t)\sigma,
 \qquad K_\sigma(\omega-\sigma)=\varepsilon^2\|a\|_2^2,
\tag{9.3}
\]

because \(\sigma=I_m/m\) and \(K_\sigma(X)=m\operatorname{Tr}X^2\). For any finite ensemble with outputs \(\omega_x\) and average \(\bar\omega\), direct expansion of the relative entropies gives

\[
 S(\bar\omega)-\sum_xp_xS(\omega_x)
   =\sum_xp_xD(\omega_x\|\sigma)-D(\bar\omega\|\sigma).
\tag{9.4}
\]

Apply Lemma 9.1 to each output, use \(\|a\|_2\le1\), and use nonnegativity of the last divergence to obtain the upper bound. For the lower bound, use the equally weighted actual inputs \(\rho_{e_1}\) and \(\rho_{-e_1}\) from (8.6). Their average output is \(\sigma\), and their two vectors have squared norm one. The lower half of (9.2), together with (9.4), proves the lower bound. ∎

### Proposition 9.3. The assisted lower bound

The first inequality in (7.6) holds.

**Proof.** For the normalized maximally entangled input \(d^{-1/2}\sum_{j=1}^d|j\rangle_R|j\rangle_A\), the output is

\[
 \omega_{RB}=\frac{I_{dm}}{dm}
      +\frac\varepsilon d\sum_{\alpha=1}^r\Gamma_\alpha^T\otimes F_\alpha.
\tag{9.5}
\]

Both marginals are maximally mixed. Set \(\eta=I_{dm}/(dm)\) and \(\Delta=\omega-\eta\). Transposition preserves the operator norm of these Hermitian matrices, so

\[
 \|\eta^{-1/2}\Delta\eta^{-1/2}\|_\infty
  \le m\varepsilon\sum_\alpha\|\Gamma_\alpha^T\|_\infty\|F_\alpha\|_\infty
  \le u.
\tag{9.6}
\]

Trace orthogonality in (7.2) and (8.2) gives

\[
 K_\eta(\Delta)=dm\operatorname{Tr}\Delta^2=r\varepsilon^2.
\tag{9.7}
\]

Because \(\eta=\omega_R\otimes\omega_B\), one has \(I(R:B)_\omega=D(\omega\|\eta)\). The lower half of (9.2) proves the required bound on the supremum \(E\). ∎

### Lemma 9.4. A symmetric Schmidt-weight estimate

For \(p,q>0\),

\[
 pq\,w(p,q)\le\frac{p+q}{2}.
\tag{9.8}
\]

**Proof.** The scalar fundamental theorem of calculus gives

\[
 w(p,q)=\int_0^1\frac{ds}{(1-s)p+sq}.
\]

The positive reciprocal function is convex, so its integrand is at most \((1-s)/p+s/q\). Multiplying the resulting integral bound by \(pq\) proves (9.8), including \(p=q\). ∎

### Proposition 9.5. The assisted upper bound for all inputs

The second inequality in (7.6) holds, uniformly over every input Schmidt spectrum.

**Proof.** Take an arbitrary pure reference-input state. Remove its zero Schmidt coefficients and write the positive coefficients as \(p_i\), its orthonormal input Schmidt vectors as \(v_i\), and its reference marginal as \(\rho_R\). Let \(P_A\) project onto the span of the \(v_i\). On this reference support set

\[
 \eta=\rho_R\otimes I_m/m,\qquad
 \Delta=(\operatorname{id}\otimes(T_\varepsilon-R_{I_m/m}))(\psi).
\tag{9.9}
\]

If \(G_\alpha=(\langle v_i|\Gamma_\alpha|v_j\rangle)_{ij}\) is the compression of \(\Gamma_\alpha\), a direct matrix-entry calculation gives

\[
 \eta^{-1/2}\Delta\eta^{-1/2}
   =m\varepsilon\sum_\alpha G_\alpha^T\otimes F_\alpha.
\tag{9.10}
\]

Each compression has operator norm at most one. Thus (9.6) holds with this \(\eta,\Delta\) as well. In particular the entropy sandwich with parameter \(u\lt 1\) applies, without any lower bound on the positive \(p_i\).

The eigenvalues of \(\eta\) are \(p_i/m\). Homogeneity of \(w\) and the output orthogonality (7.2) yield the exact expansion

\[
 K_\eta(\Delta)=\varepsilon^2\sum_{\alpha,i,j}
      p_ip_jw(p_i,p_j)|\langle v_j|\Gamma_\alpha|v_i\rangle|^2.
\tag{9.11}
\]

Use (9.8), Hermiticity, and \(P_A\le I\) to obtain

\[
\begin{aligned}
 K_\eta(\Delta)
 &\le\frac{\varepsilon^2}{2}
    \sum_{\alpha,i,j}(p_i+p_j)|\langle v_j|\Gamma_\alpha|v_i\rangle|^2\\
 &=\varepsilon^2\sum_\alpha
       \operatorname{Tr}(\rho_A\Gamma_\alpha P_A\Gamma_\alpha)\\
 &\le\varepsilon^2\sum_\alpha
       \operatorname{Tr}(\rho_A\Gamma_\alpha^2)=r\varepsilon^2.
\end{aligned}
\tag{9.12}
\]

The compression step is an inequality even when the input Schmidt span is proper. Finally (6.2) gives \(I(R:B)\le D(\omega_{RB}\|\eta)\). The upper half of (9.2) and (9.12) show that every pure input has mutual information at most \(r\varepsilon^2/[2(1-u)]\). Taking the supremum proves the proposition. ∎

**Completion of Theorem 7.1 and Corollary 7.2.** Lemmas 8.1--8.3 establish the channel and its image. Propositions 9.2, 9.3, and 9.5 establish (7.5)--(7.6), whose denominators are positive by (7.3). Division gives (7.7). At fixed \(m\), both \(t\) and \(u\) tend to zero as \(\varepsilon\downarrow0\); squeezing proves (7.8). The definition of a supremum, this sequence of admissible channels, and Theorem 1.1 give (7.9). Since \((m^2-1)/m\to\infty\), no uniform linear bound is possible. The already cited operational identifications give (7.10) and its supremum statement. ∎

## 10. Scope and remaining questions

The upper bound is uniform over all finite input dimensions at fixed effective output dimension. Unused ambient directions and rank-changing output families are covered by the support reduction and by choosing the center separately for each channel. The coefficient contains no spectral parameter. The construction gives a quadratic lower bound with finite-input channels for each fixed \(m\), but its input dimension \(2^{\lfloor(m^2-1)/2\rfloor}\) grows exponentially in \(m^2\). The two capacities approach zero together. A large relative advantage in this limit is not a positive absolute communication-rate guarantee.

The theorem concerns ideal memoryless finite-dimensional channels and unrestricted finite input ensembles; the assisted operational interpretation allows unlimited preshared entanglement. It makes no assertion for energy-constrained infinite-dimensional systems, channels with memory, finite-entanglement budgets, or an experimentally optimized hardware protocol.

The sharp output-dimensional order remains between quadratic and cubic. In the upper proof, the domination factor \(m\), the midpoint comparison, and the replacement of a coordinate sum by separate operator-norm bounds all leave slack. Improving them simultaneously is a distinct open problem. The lower construction excludes a universal linear order when arbitrary finite input dimensions are admitted; it does not determine the best order when input and output dimensions must be comparable.

The main new mathematical statements are the entropic bound (1.8), the explicit physical channel and finite estimates (7.4)--(7.7), the exact entropic limit (7.8), and the extremal comparison (7.9). Operational Corollaries 1.2 and 7.2 additionally invoke the established coding and additivity results listed in the references. These dependencies are explicit and are not assumptions about additivity of a general channel.

## References

**[Bel23]** P. Belzig. *Quantum communication and fault-tolerance*. Ph.D. thesis, University of Copenhagen (2023), Chapter 4, especially Theorem 4.4.2 and Section 4.5. [arXiv:2412.20736v1](https://arxiv.org/abs/2412.20736v1) (2024 deposit); [full PDF](https://arxiv.org/pdf/2412.20736).

**[BSST02]** C. H. Bennett, P. W. Shor, J. A. Smolin, and A. V. Thapliyal. Entanglement-assisted capacity of a quantum channel and the reverse Shannon theorem. *IEEE Transactions on Information Theory* **48**, 2637--2655 (2002). DOI: [10.1109/TIT.2002.802612](https://doi.org/10.1109/TIT.2002.802612). [arXiv:quant-ph/0106052v2](https://arxiv.org/abs/quant-ph/0106052v2).

**[Hol98]** A. S. Holevo. The capacity of the quantum channel with general signal states. *IEEE Transactions on Information Theory* **44**, 269--273 (1998). DOI: [10.1109/18.651037](https://doi.org/10.1109/18.651037).

**[Shor02]** P. W. Shor. Additivity of the Classical Capacity of Entanglement-Breaking Quantum Channels. *Journal of Mathematical Physics* **43**, 4334--4340 (2002). DOI: [10.1063/1.1498000](https://doi.org/10.1063/1.1498000). [arXiv:quant-ph/0201149v3](https://arxiv.org/abs/quant-ph/0201149v3).

**[SW97]** B. Schumacher and M. D. Westmoreland. Sending classical information via noisy quantum channels. *Physical Review A* **56**, 131--138 (1997). DOI: [10.1103/PhysRevA.56.131](https://doi.org/10.1103/PhysRevA.56.131).

**[WBCDT25]** L. H. Wolff, P. Belzig, M. Christandl, B. Durhuus, and M. Tomamichel. Fundamental Limit on the Power of Entanglement Assistance in Quantum Communication. *Physical Review Letters* **134**, 020802 (2025). DOI: [10.1103/PhysRevLett.134.020802](https://doi.org/10.1103/PhysRevLett.134.020802). [arXiv:2408.17290v3](https://arxiv.org/abs/2408.17290v3).
