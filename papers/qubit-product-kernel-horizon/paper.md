---
title: "Product-kernel geometry and finite entanglement horizons in qubit repeater chains"
date: "28 November 2026"
lang: en
---

## Abstract

Consider a line of independently prepared, noisy two-qubit pairs, with one pair on each edge. Stations may use finite-round local operations, classical communication and postselection, with no lower bound on the positive success probability. We prove that an entangled link state can distribute nonzero endpoint entanglement at every finite length if and only if its kernel contains a nonzero product vector. Thus rank three contains both finite-horizon and unlimited-length resources. For heterogeneous links we give a computable, invertible-filter-invariant certificate: every accepted branch is separable when the product of the links' Hilbert-projective contraction coefficients is at most $1/3$. Each coefficient is expressed through the four spin-flip roots of the link state. The persistence direction uses one fixed Bell outcome and an exact coherence product, without a limiting filter. An explicit one-parameter family has identical ordinary spectrum, rank and concurrence on the two sides of the horizon dichotomy. The results distinguish nonzero entanglement from exact separability on rare branches; they do not assert a nonvanishing distribution rate, an exact minimum horizon, or a restriction on many-copy purification.

## 1. Problem, scope and prior results

A small average entanglement yield does not imply an absolute inability to produce an entangled pair. An upper bound that tends to zero with distance can still allow a positive, very rare, entangled output at each finite distance. This distinction is particularly relevant when postselection has no fixed minimum success probability.

The setting is a path with $n$ edges and $n+1$ stations. Edge $i$ carries one independently prepared two-qubit density operator $\rho_i$. An internal station owns one qubit from each neighboring edge. Stations can add finite-dimensional local ancillas, apply local instruments, communicate classical outcomes and select an accepted event of positive probability. No additional shared entanglement, quantum communication or second copy of an edge resource is available. Protocols have finitely many rounds; accepted events must define completely positive, trace-nonincreasing maps on the finite-dimensional input and output spaces. Instruments may have finite, countable or continuous outcome spaces. Section 6 first uses finite Kraus refinements and then explains why accepted-event sums, integrals and their limits obey the same certificate. Normalization is performed only after an accepted event has strictly positive total probability. We count **links**, so a path with $n$ links has $n-1$ swapping stations.

For identical links $\rho$, say that $\rho$ has *unlimited finite-length persistence* if, for every integer $n\geq1$, some allowed protocol produces an entangled pair of endpoint qubits with positive probability. The protocol and its probability may depend on $n$. A *finite horizon* means that all allowed accepted outputs are separable for every sufficiently large $n$. Neither definition requires a probability, concurrence or fidelity bounded below uniformly in $n$.

Trinh et al. [1] prove a universal finite horizon for full-rank qubit links and exhibit rank-two and rank-three families that persist at every finite length. Their extension to finite-round single-copy stochastic local operations and classical communication (SLOCC) is part of the prior result. Their lower-rank examples do not provide a state-by-state classification of all rank-three links. We answer that classification question and replace a full-rank noise floor by an invariant of the product geometry of the kernel.

There is substantial older overlap. Lami and Giovannetti [2, Theorem 4] classify infinite qubit indices with unitary or trace-preserving intermediate filters by the existence of a pure output. Their Section VI, including Corollary 11, already gives the exact probabilistic, multistage isotropic threshold and its heterogeneous product form. Their later work [3] classifies entanglement-saving powers. These are not results claimed here. The unbounded stochastic branch filters in our model are not the compact family of trace-preserving filters in [2, Theorem 4]. The proof below supplies a uniform separability certificate for those branches, including the rank-three states missed by a minimum-eigenvalue noise floor.

The projective metric and its contraction theorem are classical tools [4]. Local filtering normal forms are also established tools [5]; recent source-placement work uses strict-positive scaling in a related two-channel problem [6]. We include the scaling argument needed here, including its rank-deficient hypotheses. Gour and Sanders [7] bound average concurrence under general LOCC on mixed qubit chains. More recent work also treats tail probabilities for a positive concurrence threshold [8]. Those statements and the exact-zero boundary studied here answer different questions. Our bounded literature comparison has not established global priority beyond the sources and searches reported with this manuscript.

## 2. Main statements

Write $Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$ and define
$$
\widetilde\rho=(Y\otimes Y)\overline\rho(Y\otimes Y).
$$
Let $w_1\geq w_2\geq w_3\geq w_4\geq0$ be the eigenvalues of the positive matrix
$$
\bigl(\sqrt\rho\,\widetilde\rho\,\sqrt\rho\bigr)^{1/2}.
$$
These are equivalently the nonnegative square roots of the eigenvalues of $\rho\widetilde\rho$, including their multiplicities. Put $S=\sum_jw_j$. For an entangled two-qubit state, $S>0$, and define
$$
\kappa(\rho)=\frac{w_1+w_2-w_3-w_4}{S}.
\tag{2.1}
$$

**Theorem 2.1 (complete qubit persistence criterion).** Let $\rho$ be an entangled two-qubit density operator. The following statements are equivalent:

1. $\rho$ has unlimited finite-length persistence under the model of Section 1.
2. There exist nonzero vectors $x,y\in\mathbb C^2$ such that $x\otimes y\in\ker\rho$.
3. $\kappa(\rho)=1$.

If these conditions fail, $0<\kappa(\rho)<1$, and every accepted output from $n$ identical links is separable whenever
$$
3\kappa(\rho)^n\leq1.
\tag{2.2}
$$
In particular, $\lceil\log3/(-\log\kappa(\rho))\rceil$ is a sufficient link count for universal separability. It is an upper bound on the first universally separating length, not an exact horizon formula in general.

**Theorem 2.2 (heterogeneous branch certificate).** Let $\rho_1,\ldots,\rho_n$ be entangled two-qubit states supplied independently along a path. If
$$
3\prod_{i=1}^n\kappa(\rho_i)\leq1,
\tag{2.3}
$$
every positive-probability accepted endpoint state of every protocol in Section 1 is separable. Invertible local filtering of an individual link leaves its $\kappa$ unchanged. If any input link is separable, all endpoint outputs are separable independently of (2.3).

The sufficient threshold is best possible among certificates using only the list of scalar coefficients: for any prescribed $\kappa_i\in(1/3,1]$ with $\prod_i\kappa_i>1/3$, isotropic entangled links with those coefficients have an entangled standard Bell-swapping branch. This sharpness example and its isotropic threshold are prior results [2], used here to calibrate the general certificate.

**Theorem 2.3 (one fixed outcome suffices on the persistent side).** Suppose every entangled $\rho_i$ has a product vector in its kernel. Choose local unitary coordinates on each edge so that $|00\rangle\in\ker\rho_i$, and write
$$
\rho_i=\begin{pmatrix}
0&0&0&0\\
0&a_i&z_i&u_i\\
0&\overline z_i&b_i&v_i\\
0&\overline u_i&\overline v_i&c_i
\end{pmatrix}.
\tag{2.4}
$$
Then $a_i,b_i>0$ and $z_i\ne0$. At every internal station accept the same Bell outcome
$$
|\Psi^+\rangle=(|01\rangle+|10\rangle)/\sqrt2.
$$
The unnormalized endpoint state $\sigma_n$ satisfies
$$
|00\rangle\in\ker\sigma_n,\quad
(\sigma_n)_{01,10}=2^{1-n}\prod_i z_i,\quad
(\sigma_n)_{01,01}=2^{1-n}\prod_i a_i,\quad
(\sigma_n)_{10,10}=2^{1-n}\prod_i b_i.
\tag{2.5}
$$
Its probability $p_n=\operatorname{tr}\sigma_n$ is positive, and
$$
p_n\geq2^{1-n}\left(\prod_i a_i+\prod_i b_i\right)
\geq2^{2-n}\prod_i|z_i|>0.
\tag{2.6}
$$
The normalized state is entangled. With Wootters' concurrence $C$ [9],
$$
p_n C(\sigma_n/p_n)=4^{1-n}\prod_i C(\rho_i).
\tag{2.7}
$$
This is a yield identity for one chosen outcome record, not an optimum over accepted records or protocols.

**Theorem 2.4 (ordinary spectrum and concurrence do not decide the horizon).** For every $t\in(1/2,2/3)$ there exist two rank-three density operators with spectrum
$$
\{t,t/2,1-3t/2,0\}
$$
and concurrence $2t-1$, such that one has a finite horizon and the other has unlimited finite-length persistence. Thus even the complete ordinary spectrum together with concurrence is insufficient to decide the dichotomy.

## 3. Product kernels and an explicit persistent protocol

### 3.1. Entanglement in the product-kernel face

**Lemma 3.1.** A positive matrix of the form (2.4), without requiring trace one, is entangled exactly when $z\ne0$.

If $z\ne0$, its partial transpose on the second qubit has the principal submatrix
$$
\begin{pmatrix}0&z\\\overline z&c\end{pmatrix}
$$
on $|00\rangle,|11\rangle$. Its determinant is $-|z|^2<0$. A separable positive matrix has positive partial transpose, so the matrix is entangled.

For the converse, let $z=0$. If $a,b>0$, the Schur complement gives
$$
d=c-|u|^2/a-|v|^2/b\geq0.
$$
The matrix is the sum of projectors onto the three product vectors
$$
(\sqrt a\,|0\rangle+\overline u/\sqrt a\,|1\rangle)\otimes|1\rangle,
\quad
|1\rangle\otimes(\sqrt b\,|0\rangle+\overline v/\sqrt b\,|1\rangle),
\quad
\sqrt d\,|11\rangle.
$$
It is therefore separable. If $a=0$, positivity forces $u=z=0$, and the remaining matrix is supported on $|1\rangle\otimes\mathbb C^2$, a product subspace. If $b=0$, use the symmetric argument. This covers all zero-diagonal boundaries. Positivity also gives $|z|^2\leq ab$, so an entangled matrix in this face has $a,b>0$.

**Lemma 3.2 (low-rank kernel).** Every two-dimensional complex subspace of $\mathbb C^2\otimes\mathbb C^2$ contains a nonzero product vector. Consequently every entangled state of rank at most two satisfies condition 2 of Theorem 2.1.

Identify a vector with its $2\times2$ coefficient matrix. In the span of two linearly independent matrices $U,V$, the homogeneous polynomial $\det(sU+tV)$ has degree two. If it vanishes identically, either generator is a nonzero singular matrix. Otherwise it has a zero in the complex projective line. At such a zero, $sU+tV$ is nonzero by independence, and has rank one. Rank one of the coefficient matrix is exactly the product-vector condition. For rank-three states the one-dimensional kernel is instead either product or entangled; both possibilities occur.

### 3.2. Exact Bell contraction

For two matrices $\rho_{AB}$ and $\sigma_{CD}$ in the product-kernel face, define
$$
\mathcal B(\rho,\sigma)
=(I_A\otimes\langle\Psi^+|_{BC}\otimes I_D)
(\rho_{AB}\otimes\sigma_{CD})
(I_A\otimes|\Psi^+\rangle_{BC}\otimes I_D).
$$
For indices $a,d,a',d'\in\{0,1\}$, direct tensor contraction gives
$$
\begin{split}
\mathcal B_{ad,a'd'}=\tfrac12(&\rho_{a0,a'0}\sigma_{1d,1d'}
+\rho_{a0,a'1}\sigma_{1d,0d'}\\
&+\rho_{a1,a'0}\sigma_{0d,1d'}
+\rho_{a1,a'1}\sigma_{0d,0d'}).
\end{split}
\tag{3.1}
$$
It follows that $\mathcal B_{00,00}=0$, $\mathcal B_{01,10}=z_\rho z_\sigma/2$, $\mathcal B_{01,01}=a_\rho a_\sigma/2$ and $\mathcal B_{10,10}=b_\rho b_\sigma/2$. The matrix is positive, and a zero diagonal entry of a positive matrix forces its entire row and column to vanish. Hence this face is closed under $\mathcal B$.

Induction proves (2.5). The two positive diagonal entries give the first inequality of (2.6); $a_ib_i\geq|z_i|^2$ and the arithmetic-geometric mean inequality give the second. Lemma 3.1 proves entanglement for every finite $n$. All projections have operator norm one, so their unnormalized output trace is precisely the physical probability of this single complete outcome record. Both neighboring qubits at a station can be rotated independently when aligning the edge kernels, so heterogeneous kernel directions cause no compatibility constraint.

### 3.3. Concurrence and spin-flip roots on this face

**Lemma 3.3.** For (2.4), the characteristic polynomial of $\rho\widetilde\rho$ is
$$
\lambda^2\left[(\lambda-ab-|z|^2)^2-4ab|z|^2\right].
\tag{3.2}
$$
Its spin-flip roots are $\sqrt{ab}+|z|$, $\sqrt{ab}-|z|$, $0$, $0$.

To see the independence from $u,v,c$, retain the block order $(00;01,10;11)$. The first row and last column of $\rho\widetilde\rho$ vanish. It is block lower triangular, with diagonal blocks zero, the following $2\times2$ product, and zero:
$$
\begin{pmatrix}a&z\\\overline z&b\end{pmatrix}
\begin{pmatrix}b&z\\\overline z&a\end{pmatrix},
$$
whose trace is $2(ab+|z|^2)$ and determinant is $(ab-|z|^2)^2$. The two scalar zero blocks supply the factor $\lambda^2$. Expanding the middle block gives (3.2). The known concurrence formula [9] now gives $C(\rho)=2|z|$ for trace-one $\rho$. Its homogeneous version gives $p_n C(\sigma_n/p_n)=2|z_n|$, proving (2.7). In particular $S=2\sqrt{ab}>0$ and $\kappa=1$ on every entangled product-kernel face.

## 4. Strict positivity and finite local balancing

For a linear map $\Phi:M_2(\mathbb C)\to M_2(\mathbb C)$ use the unnormalized Choi convention
$$
J(\Phi)=(\operatorname{id}\otimes\Phi)(|\Omega\rangle\langle\Omega|),
\qquad |\Omega\rangle=|00\rangle+|11\rangle.
\tag{4.1}
$$
Every positive link matrix is $J(\Phi)$ for a completely positive map. Trace preservation is not assumed. A map is *strictly positive* if it sends every nonzero positive semidefinite input to a positive definite output.

**Lemma 4.1.** For $J(\Phi)=\rho$, strict positivity is equivalent to the absence of a nonzero product vector in $\ker\rho$.

Indeed,
$$
\langle y,\Phi(|x\rangle\langle x|)y\rangle
=\langle\overline x\otimes y,\rho(\overline x\otimes y)\rangle.
\tag{4.2}
$$
For a positive matrix, a zero quadratic form is equivalent to belonging to its kernel. Pure inputs establish both directions; a spectral decomposition handles arbitrary nonzero positive inputs.

Every entangled two-qubit state has positive definite marginals. Otherwise a rank-one marginal forces the state to be supported on a one-dimensional factor, hence separable. Therefore its Choi map satisfies
$$
\Phi(I)>0,\qquad \Phi^*(I)>0.
\tag{4.3}
$$
The first condition sends positive definite inputs to positive definite outputs; the second prevents a nonzero positive input from being mapped to zero. These properties will justify heterogeneous compositions.

**Lemma 4.2 (strict-positive balancing).** If a positive bipartite matrix $\rho$ has no product vector in its kernel, there are invertible local filters $A,B$ for which the normalized matrix
$$
\omega=\frac{(A\otimes B)\rho(A\otimes B)^\dagger}
{\operatorname{tr}((A\otimes B)\rho(A\otimes B)^\dagger)}
\tag{4.4}
$$
has both marginals equal to $I/2$. The corresponding Choi map, multiplied by the appropriate positive scalar, is unital and trace preserving. Full rank of $\rho$ is unnecessary.

Here is a finite-dimensional proof. Compactness of the two unit spheres gives
$$
\alpha=\min_{\|x\|=\|y\|=1}\langle x\otimes y,\rho(x\otimes y)\rangle>0.
$$
Minimize $f(X,Y)=\operatorname{tr}(\rho(X\otimes Y))$ over positive definite $X,Y$ with determinant one. Their spectral decompositions give
$$
f(X,Y)\geq\alpha\operatorname{tr}X\operatorname{tr}Y.
\tag{4.5}
$$
On a bounded sublevel, both traces are bounded because each trace is at least two. Each eigenvalue is then bounded above and bounded away from zero by the determinant constraint. The sublevel is compact and a minimum is attained. Set $A=X^{1/2}, B=Y^{1/2}$ at a minimizer and let $\omega_0=(A\otimes B)\rho(A\otimes B)^\dagger$.

For every traceless Hermitian $H$, the path $X(s)=X^{1/2}e^{sH}X^{1/2}$ stays in the determinant-one manifold. Its first variation is
$$
0=\left.\frac{d}{ds}f(X(s),Y)\right|_{s=0}
=\operatorname{tr}(H\operatorname{tr}_B\omega_0).
$$
Thus $\operatorname{tr}_B\omega_0$ is a scalar identity; the same holds for the other marginal. Both scalars equal $\operatorname{tr}\omega_0/2$. Normalizing proves the claim. This is the strict-positive case of the established filtering/scaling theory [5,6], with the required hypothesis displayed explicitly.

## 5. A filter-invariant contraction coefficient

For positive definite matrices define Hilbert's projective distance by
$$
d_H(X,Y)=\log\frac{M(X/Y)}{m(X/Y)},\quad
M(X/Y)=\inf\{b:X\leq bY\},\quad
m(X/Y)=\sup\{a:aY\leq X\}.
\tag{5.1}
$$
It is unchanged by multiplying either argument by a positive scalar. Equivalently it is the logarithm of the ratio of the largest and smallest eigenvalues of $Y^{-1/2}XY^{-1/2}$. It vanishes precisely on the same positive ray. For an interior-preserving positive map let
$$
\tau(\Phi)=\sup_{d_H(X,Y)>0}
\frac{d_H(\Phi(X),\Phi(Y))}{d_H(X,Y)}.
\tag{5.2}
$$
Order preservation gives $0\leq\tau\leq1$ and
$$
\tau(\Phi\circ\Psi)\leq\tau(\Phi)\tau(\Psi).
\tag{5.3}
$$
For an invertible matrix $K$, the map $\operatorname{Ad}_K:X\mapsto KXK^\dagger$ is an order isomorphism, so it is an isometry for $d_H$. Consequently pre- and post-composition by invertible single-Kraus filters leaves $\tau$ unchanged. These facts require no lower bound on a filter's physical success probability.

We use the classical Birkhoff-Hopf theorem in the form [4, Theorem 4]
$$
\tau(\Phi)=\tanh(\Delta(\Phi)/4),\qquad
\Delta(\Phi)=\sup_{X,Y>0}d_H(\Phi(X),\Phi(Y)).
\tag{5.4}
$$
An infinite diameter gives coefficient one. This theorem is an attributed mathematical input, not a new result of this paper.

**Lemma 5.1 (unital qubit coefficient).** If $T$ is positive, unital and trace preserving, its real Bloch matrix $M$ satisfies $T((I+r\cdot\sigma)/2)=(I+(Mr)\cdot\sigma)/2$. Then
$$
\tau(T)=\|M\|_{\mathrm{op}}.
\tag{5.5}
$$
Let $s=\|M\|_{\mathrm{op}}\leq1$. For $s<1$, every output Bloch vector has length at most $s$, and its distance to the center is at most $2\operatorname{arctanh}s$. The triangle inequality gives diameter at most $4\operatorname{arctanh}s$. Antipodal unit inputs in a maximizing singular direction give antipodal output vectors of lengths $s$; approaching those inputs from the interior attains that diameter in the supremum. Equation (5.4) proves (5.5). For $s=1$, the same limiting argument gives infinite diameter and coefficient one. The case $s=0$ is a constant-ray map and has coefficient zero.

**Lemma 5.2 (small coefficient forces separability).** A strictly positive completely positive qubit map $\Lambda$ with $\tau(\Lambda)\leq1/3$ has a separable Choi matrix.

Apply Lemma 4.2 to $J(\Lambda)$ and call the balanced unital, trace-preserving map $T$. Input and output invertible congruences preserve both Choi separability and $\tau$. By Lemma 5.1, all three singular values of its Bloch matrix are at most $\tau(\Lambda)$. Unitary input/output changes diagonalize that matrix with signed singular values $\lambda_1,\lambda_2,\lambda_3$. Its normalized Choi state is
$$
\omega=\tfrac14\left(I\otimes I+\sum_{j=1}^3\lambda_j\sigma_j^T\otimes\sigma_j\right).
$$
When $\sum_j|\lambda_j|\leq1$, this state is a convex combination of $I_4/4$ and the states
$$
\tfrac14(I\otimes I\pm\sigma_j^T\otimes\sigma_j).
$$
Each latter state is the equal mixture of two product eigenprojectors, and is separable. Since $\sum_j|\lambda_j|\leq3\tau(\Lambda)\leq1$, the desired conclusion follows, including equality. This is the familiar unital-qubit entanglement-breaking criterion [10, Theorem 4], for which only the sufficient direction is needed here.

**Lemma 5.3 (the spectral formula).** For every entangled two-qubit state $\rho$ with Choi map $\Phi$, $S>0$ and
$$
\tau(\Phi)=\kappa(\rho).
\tag{5.6}
$$
If the kernel contains a product vector, Lemma 3.3 gives $S>0$ and $\kappa=1$. Equation (4.2) gives a pure input with nonzero singular output; the output is nonzero by (4.3). Approaching this input from the interior, and comparing with the positive definite output of $I$, gives infinite projective diameter. Equation (5.4) therefore gives $\tau=1$.

Otherwise Lemma 4.2 applies. Local unitary rotations after balancing give a Bell-diagonal state with probabilities $p_1\geq p_2\geq p_3\geq p_4\geq0$. Its spin flip equals itself, and its spin-flip roots are the $p_j$. Invertible local filtering scales every spin-flip root by the same positive factor: if $L=A\otimes B$, then
$$
\widetilde L=\overline{\det A\det B}\,L^{-\dagger},\qquad
(L\rho L^\dagger)\widetilde{(L\rho L^\dagger)}
=|\det A\det B|^2 L(\rho\widetilde\rho)L^{-1}.
\tag{5.7}
$$
Normalizing a state divides its roots by its positive trace. Thus $p_j=w_j/S$, with $S>0$. The largest singular value of the Bell-diagonal Bloch matrix is
$$
\max_{\{i,j\}}|(p_i+p_j)-(1-p_i-p_j)|
=p_1+p_2-p_3-p_4.
$$
Equations (5.5) and filter invariance prove (5.6). Strict positivity makes the balanced output of every pure input positive definite. Compactness of the pure input sphere implies $\|M\|_{\mathrm{op}}<1$, so $\kappa<1$. An entangled state cannot have $\kappa\leq1/3$ by Lemma 5.2. This also shows that the logarithmic expression in Theorem 2.1 is well defined.

## 6. From arbitrary accepted protocols to a uniform certificate

### 6.1. Exact composition for a pure measurement record

Let an intermediate outcome vector be $|b\rangle=\sum_{j,k}B_{jk}|j\rangle|k\rangle$. Under convention (4.1), contracting two links against $\langle b|$ gives exactly
$$
J(\Phi_2\circ\operatorname{Ad}_{B^\dagger}\circ\Phi_1).
\tag{6.1}
$$
For verification, the $(a,d;a',d')$ entry of the contraction is
$$
\sum_{j,j',k,k'}(\rho_1)_{aj,a'j'}
(\rho_2)_{kd,k'd'}\overline{B_{jk}}B_{j'k'},
$$
which is the same entry of (6.1). There is no unreported normalization factor: the outcome vector's norm and the choice of unnormalized $|\Omega\rangle$ are already included. Iteration gives the entire path's unnormalized output Choi matrix. If $B$ is invertible, the inserted map is a projective isometry; if its rank is one, its measure-and-prepare form makes the total Choi matrix separable. A zero outcome contributes zero.

### 6.2. Finite-round branch refinement

Fix a complete classical transcript of a finite-round LOCC protocol. Conditioned on that transcript, its joint Kraus operator is a tensor product over the stations: later adaptive choices are already fixed by the transcript. Trace every internal station's residual output in a local orthonormal basis and refine every unobserved Kraus label. Each term is now a pure bra on the two incoming qubits at every internal station, together with one $2\times2$ Kraus matrix at each endpoint. Such terms are exactly (6.1) and its iterations, followed by endpoint filters.

A singular nonzero endpoint filter has rank one and makes the corresponding output separable. A rank-one internal bra factorizes across its two qubits and breaks the path, with the same consequence. In every other nonzero term all internal $B$ matrices and endpoint filters are invertible. Removing the endpoint filters does not change whether the term is separable. This branch refinement is the standard single-copy SLOCC reduction also used in [1]; we have stated it to fix its precise scope.

This argument does not require that a physically allowed instrument have only finitely many outcomes. The completely positive map of an accepted LOCC event is separable across the stations: after fixing transcripts, it is a positive sum or integral of product completely positive maps. In finite dimensions the cone of separable Choi matrices is closed. A trace-normalized section is the convex hull of the compact set of normalized product projectors, hence is compact; the full cone is closed as well. A convergent positive sum or a well-defined accepted-event integral therefore stays in this cone. Finite-dimensional convex geometry gives a finite conic representation by product projectors; reshaping each local factor gives a finite product-Kraus representation of the accepted map. Tracing the internal output spaces then gives exactly the pure bras and endpoint matrices above. Alternatively, once the certificate is proved for every refined term, its positive sums and integrals stay in the closed endpoint separable cone. Thus the certificate applies to all accepted events in Section 1 and to limits of their unnormalized outputs. The argument uses only a mathematical decomposition; it does not require the stations to implement or observe the extra refinement labels.


### 6.3. Proof of the heterogeneous certificate

For an invertible refined branch let
$$
\Lambda=\Phi_n\circ\operatorname{Ad}_{B_{n-1}^\dagger}\circ\cdots
\circ\operatorname{Ad}_{B_1^\dagger}\circ\Phi_1.
$$
Equations (5.3) and (5.6) give
$$
\tau(\Lambda)\leq\prod_i\kappa(\rho_i).
\tag{6.2}
$$
If (2.3) holds, at least one factor is strictly smaller than one. Its map is strictly positive by Lemmas 4.1 and 5.3. Before that map, nonzero positive inputs remain nonzero; after it, positive definite inputs remain positive definite, by (4.3). Invertible filters preserve both facts. Therefore the complete map $\Lambda$ is strictly positive even when other links have product kernels.

Now (6.2) and Lemma 5.2 make its Choi matrix separable. All refined terms, including the singular terms, are separable. Summing the terms of any accepted event and dividing by a positive total probability preserves separability. Shared classical randomness does not change this convexity argument. This proves Theorem 2.2.

If a link is separable, the initial global state is separable across the bipartition formed by cutting that edge. LOCC cannot create entanglement across that cut, proving the additional statement. Invertible-filter invariance follows from (5.6) or directly from (5.7).

Theorem 2.1 now follows. A product kernel gives Theorem 2.3 for every $n$. In its absence, Lemma 5.3 gives $\kappa<1$, so (2.2) eventually holds and no protocol has an entangled accepted output. The spin-flip characterization was established in the same lemma.

## 7. Exact comparisons and separating examples

### 7.1. Isotropic calibration, with prior attribution

For $\rho_q=q|\Phi^+\rangle\langle\Phi^+|+(1-q)I_4/4$, $q\in(1/3,1]$, the spin-flip roots are its Bell probabilities and $\kappa(\rho_q)=q$. Standard Bell swapping produces an isotropic endpoint state with parameter $Q=\prod_iq_i$. Its partial transpose has smallest eigenvalue $(1-3Q)/4$, so it is entangled exactly when $Q>1/3$. The all-protocol impossibility when $Q\leq1/3$ was already proved in [2, Section VI]. Our certificate specializes to that known exact result and cannot have its scalar threshold improved.

For comparison, the full-rank reduction in [1] uses $\lambda=4\lambda_{\min}(\rho)$ and $\eta=2(1-\lambda)/(2-\lambda)$. On $\rho_q$ it gives $\eta=2q/(1+q)>q$ for $q\in(0,1)$. The present invariant is tighter on this family and remains informative for rank-three states whose kernel is entangled, where the minimum-eigenvalue reduction has $\lambda=0$. This is a comparison of sufficient bounds, not a statement that (2.2) is generally optimal.

### 7.2. Proof of Theorem 2.4

Let $\rho_F(t)$ be Bell diagonal with probabilities
$$
(t,t/2,1-3t/2,0),\qquad 1/2< t<2/3.
$$
Its one-dimensional kernel is a Bell vector, hence contains no product vector. Equation (2.1) gives
$$
C(\rho_F)=2t-1,\qquad\kappa(\rho_F)=3t-1<1.
\tag{7.1}
$$
Let
$$
\rho_P(t)=\begin{pmatrix}
0&0&0&0\\
0&(1-t)/2&t-1/2&0\\
0&t-1/2&(1-t)/2&0\\
0&0&0&t
\end{pmatrix}.
\tag{7.2}
$$
The nonzero eigenvalues of its central block are $t/2$ and $1-3t/2$. Together with $t$ they give the same full ordinary spectrum as $\rho_F$. All three are positive in the stated open interval. Its kernel is $|00\rangle$, and Lemma 3.3 gives $C(\rho_P)=2t-1$. Theorems 2.1 and 2.3 give the two different behaviors. Every unitarily invariant function of the state, including purity and the spectral entropies, agrees between the pair; their marginals are not asserted to agree.

For the exact example $t=3/5$, both spectra are $(3/5,3/10,1/10,0)$ and both concurrences equal $1/5$. For $\rho_F$, $\kappa=4/5$ and
$$
3(4/5)^5=3072/3125<1,
$$
so five links already suffice for universal separability. For $\rho_P$, every finite link count has the explicit entangled branch (2.5). Five is a certified upper bound for the first state; no exact optimal horizon is claimed.

### 7.3. Closed-form ledger for the sparse persistent family

For a homogeneous state (2.4) with $u=v=0$, the same Bell contraction preserves those zeros. If its diagonal parameters are $a,b,c$ and coherence $z$, then
$$
p_n=2^{1-n}\left(a^n+b^n+c\sum_{j=0}^{n-1}a^{n-1-j}b^j\right).
\tag{7.3}
$$
To verify the recurrence, prepend one fresh link on the left of the $n$-link output. Its last diagonal entry obeys $c_{n+1}=(bc_n+ca_n)/2$, with $c_1=c$ and $a_n=2^{1-n}a^n$. Solving this recurrence gives (7.3). If $a=b$, (7.3) is
$$
p_n=2^{1-n}(2a^n+nca^{n-1}),\qquad
C(\sigma_n/p_n)=\frac{2|z|^n}{2a^n+nca^{n-1}}.
\tag{7.4}
$$
For (7.2), $a=(1-t)/2$ and $z=t-1/2$. These formulas expose the cost of persistence: both the selected probability and the selected concurrence can be extremely small. They do not establish a useful long-distance communication rate.

## 8. Interpretation and limitations

The exact dichotomy concerns kernel geometry. Rank one and rank two always contain a product direction in the kernel; rank four never does; rank three is split by whether its unique kernel direction is product or entangled. The two rank-three classes cannot be distinguished by the ordinary spectrum and concurrence together.

The invariant $\kappa$ has two roles. It equals one on the persistent class, and on the other class it provides an additive sufficient route budget $\sum_i-\log\kappa_i\geq\log3$. The product bound is independent of how small an accepted probability is. Its proof controls unnormalized positive maps, so it does not assume that filtering preserves trace. The coefficient is not an entanglement measure: a smaller concurrence need not mean a shorter certified or actual horizon.

The following boundaries are essential. Independent edge preparation is assumed. Correlated global resources, cycles with multiple paths, many copies per edge, quantum communication and error-corrected or purified repeater protocols are outside the theorem. The exact optimal finite horizon is not determined for every anisotropic state. The result is not a quantum-channel-capacity theorem, and it is not an experimental demonstration. Imperfect preparation can replace an ideal product-kernel state by a strictly positive one; exact infinite persistence is consequently not a robust positive-rate guarantee. Numerical checks are supplementary diagnostics, not proofs of universal quantifiers. The manuscript has not undergone external peer review.

## References

[1] X. D. Trinh, N. Pardave, A. Huang, X. Meng and N. Yu, *Full-Rank Noise Forbids Long-Range Entanglement Swapping*, arXiv:2609.11021v1 (2026). https://arxiv.org/abs/2609.11021 . Main Theorem 1, Corollary 2 and Supplemental Sections S1, S10-S12 were examined. This is a preprint.

[2] L. Lami and V. Giovannetti, *Entanglement-Breaking Indices*, Journal of Mathematical Physics **56**, 092201 (2015). https://doi.org/10.1063/1.4931482 . Author version arXiv:1411.2517v4; Theorems 4, 8, 10 and Corollary 11 distinguish the relevant filter classes.

[3] L. Lami and V. Giovannetti, *Entanglement-Saving Channels*, Journal of Mathematical Physics **57**, 032201 (2016). https://doi.org/10.1063/1.4942495 . Author version arXiv:1505.00461; unfiltered channel powers.

[4] D. Reeb, M. J. Kastoryano and M. M. Wolf, *Hilbert's projective metric in quantum information theory*, Journal of Mathematical Physics **52**, 082201 (2011). https://doi.org/10.1063/1.3615729 . Author version arXiv:1102.5170v2; Theorem 4 and qubit metric analysis.

[5] F. Verstraete, J. Dehaene and B. De Moor, *Local filtering operations on two qubits*, Physical Review A **64**, 010101(R) (2001). https://doi.org/10.1103/PhysRevA.64.010101 . Local filtering and normal-form background; the needed strict-positive existence proof is supplied in Section 4.

[6] S. Marquez Gonzalez, *Feasibility Ordering of Entanglement-Source Placement for Qubit Channels*, arXiv:2609.18803 (2026). https://arxiv.org/abs/2609.18803 . Strict-positive Sinkhorn scaling is a method precedent; the two-channel placement question differs from the present arbitrary-length classification.

[7] G. Gour and B. C. Sanders, *Remote Preparation and Distribution of Bipartite Entangled States*, Physical Review Letters **93**, 260501 (2004). https://doi.org/10.1103/PhysRevLett.93.260501 . Technical comparison uses the author full text arXiv:quant-ph/0410016v2, Theorem 1 and Corollary 1; the publisher full text was not available.

[8] P. Masajada, A. Philip and A. Streltsov, *Asymptotic Limits of Entanglement Transmission*, arXiv:2605.23443v2 (2026). https://arxiv.org/abs/2605.23443 . Theorem 1 gives a probability bound for a positive concurrence threshold; the complete supplementary proofs were not all re-audited here.

[9] W. K. Wootters, *Entanglement of Formation of an Arbitrary State of Two Qubits*, Physical Review Letters **80**, 2245-2248 (1998). https://doi.org/10.1103/PhysRevLett.80.2245 . The spin-flip concurrence formula is a cited input, not a new entanglement formula.

[10] M. B. Ruskai, *Qubit Entanglement Breaking Channels*, Reviews in Mathematical Physics **15**, 643-662 (2003). https://doi.org/10.1142/S0129055X03001710 . Author version arXiv:quant-ph/0302032v3, Theorem 4; the unital Bloch singular-value separability criterion is prior work.
