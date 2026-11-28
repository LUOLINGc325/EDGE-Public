# Exact growing quantum marginals and collective resource obstructions

**Wen Weixiang · Research manuscript · 27 November 2026**

**Verification scope.** This manuscript contains analytic proofs and a finite exact-arithmetic certificate. Numerical diagnostics are identified separately. It does not claim proof-assistant verification or external peer review.

## Abstract

Exact local quantum states can coexist with globally optimal conversion reliability while collective resource constraints prevent exactness at a larger local scale. For arbitrary finite-dimensional input $\rho$ and positive-definite target and reference states $\sigma,\gamma$, a strict decrease of $D(\cdot\Vert\gamma)$ permits exact target-product reduced density matrices on every overlapping region of size $k_n=o(n)$ without changing either optimal $n$-speed trace-distance error exponent. No commutation assumption is imposed. A uniform operator-dominated approximation, a tensor-product covariance decomposition in a weighted operator inner product, and convex repair yield an explicit same-blocklength comparison against the unrestricted optimum. A separate one-body argument retains a constant factor, and a positive linear locality fraction is achievable with a stated possible exponent loss. We then derive a collective square-observable bound with an exact growing-order exponent. In one fixed rational binary-reference example it excludes a locality proportion that passes the entire earlier family of individually optimized regional-type exponent tests. At $n=1536$, $k=256$, every averaged regional type is separately attainable, yet their simultaneous identities are impossible; the certificate uses exact integer arithmetic. The same noncommuting qubit example has every single specified full quantum region attainable and every sublinear family attainable at optimal reliability, but no common output for all the stated macroscopic regions. The original rank-sensitive majorization theorem, its classical reference extension, and the complete separate-type exponent calculations are retained with their proofs. The work concerns reference-preserving stochastic or CPTP maps; it does not claim thermal-operation implementation, an optimal macroscopic locality threshold, or a new formula for unconstrained conversion exponents.

## 1. Problem, scope and prior work

Wilming [1, Section 3, first open problem] asks whether many copies of an input can majorize an output that both has exactly prescribed one-body marginals and is globally close to the target product. His exact catalytic entropy theorem, separate marginal feasibility result, and typicality/interior arguments are already established. Theorem T1 answers the simultaneous question with an explicit comparison against the true unrestricted optimum at the **same** blocklength, including rank-deficient targets. We do not claim a new proof of the catalytic entropy conjecture.

The strengthened question asks how large a subsystem can have exactly the target-product statistics while the entire resource-feasible output remains globally accurate. Theorems T2–T4 and Corollaries C4–C5 control all overlapping subsets of size up to $k$, in a single output, with all $n,k$ dependence explicit. They preserve the optimum error exponents for every $k_n=o(n)$ and give a sufficient positive linear fraction with exponential accuracy. Proposition P5 places this attainability beside an exact-global obstruction in the same nonuniform Gibbs-reference example. These statements concern subsystem size and global statistical accuracy, without a constraint on the operation's spatial locality.

Approximate-majorization distance is established in [2]. Exact system/catalyst marginals with small correlations occur in Müller [7, Theorem 3] with an adjustable auxiliary distribution, and in relative-majorization results of Rethinasamy–Wilde [3]. Neither result gives our fixed, catalyst-free input and same-$n$ optimum comparison. Reviews and finite-size results [4,5,8] describe catalytic and multicopy resource costs. The recent equivalence theorem [6] concerns approximate individual marginals and a conversion rate or catalytic resource; its definitions do not impose all-overlapping exact growing-region products and globally optimal error.

High-order moment repair is itself established: O'Donnell–Zhao [9] prove a strong Fourier-weight bound using mixing and linear-programming duality, and Rubinfeld–Xie [10] treat nonuniform finite product spaces. Our repair must additionally remain inside the resource-feasible set from a fixed input and compare with its true optimum. Unconstrained reliability scales are also known in the dichotomy framework [11]. The claimed increment is their preservation under these simultaneous exact constraints, not the underlying unconstrained exponent calculation. We compare these results and large-sample matrix majorization [12] in Section 15. The references specify inspected versions; the comparison with the newest marginal-asymptotic preprint [6] is limited by the available text, so no exhaustive priority claim is made.

The constants depend on the fixed states and may be conservative. Sections 2–15 retain the majorization and classical-reference theorems; the former constructs diagonal, separable witnesses. Sections 16–17 retain the precise separate-type limitations. Section 18 proves exact growing density-matrix marginals for fully noncommuting reference-preserving CPTP maps. Its repaired optimum is not asserted to be separable or generated by a measurement-preparation channel. Section 19 gives a collective obstruction and a strict finite and asymptotic separation from the separate tests. All logarithms are natural. None of these statements asserts realization by energy-conserving thermal operations.

## 2. Definitions and the main theorem

### Definition D1. Majorization, distance and the two errors

For probability vectors of the same finite length, write $p\succeq x$ when the sum of the $j$ largest coordinates of $p$ is at least the corresponding sum for $x$, for every $j$. Both vectors have total mass one. For density matrices the relation applies to their spectra, with zero eigenvalues included. Equivalently, the second state is a finite convex combination of unitary conjugates of the first.

Let $D(a,b)=\tfrac12\|a-b\|_1$, using the trace norm for matrices and the ordinary vector norm for distributions. Fix states $\rho,\sigma$ on $\mathbb C^d$. For $n\ge1$, define

$$
\begin{aligned}
\delta_n&=\min\{D(\omega,\sigma^{\otimes n}):\rho^{\otimes n}\succeq\omega\},\\
\eta_n&=\inf\{D(\omega,\sigma^{\otimes n}):\rho^{\otimes n}\succeq\omega,
\ \omega_i=\sigma\text{ for }1\le i\le n\}.
\end{aligned} \tag{2.1}
$$

The first minimum is over all density matrices on the original space $(\mathbb C^d)^{\otimes n}$. Set $\eta_n=+\infty$ when its feasible set is empty; otherwise its infimum is attained by compactness. The same convention will be used for classical distributions.

### Definition D2. Explicit spectral constants

Assume

$$
\Delta=H(\sigma)-H(\rho)>0,
\qquad s=\operatorname{rank}\rho\le r=\operatorname{rank}\sigma. \tag{2.2}
$$

Then $r\ge2$. Let $q\in(0,1)^r$ be the positive spectrum of $\sigma$, and let $p\in[0,1]^r$ be the spectrum of $\rho$, padded with zeros. Define

$$
\alpha=\frac{\Delta}{2H(q)},\quad q_{\min}=\min_iq_i,
\quad r_0=\alpha q_{\min},\quad b=\frac{r_0}{2},
\quad v^{(i)}=(1-\alpha)q+\alpha e_i\quad(1\le i\le r). \tag{2.3}
$$

Here $0< \alpha\le1/2$. For a distribution $u$, let

$$
R(u)=\log\frac{\max_{j:u_j>0}u_j}{\min_{j:u_j>0}u_j}.
$$

For $H(v)>H(p)$, put $g=H(v)-H(p)$ and

$$
c(p,v)=\min\left\{\frac g3,\frac{2g^2}{9R(p)^2},\frac{2g^2}{9R(v)^2}\right\}, \tag{2.4}
$$

where a fraction with zero $R$ is $+\infty$. Finally set

$$
c_* = \min_{1\le i\le r}c(p,v^{(i)}),\qquad
N=\max\left\{1,\left\lceil\frac{\log(8/r_0)}{c_*}\right\rceil\right\},
\qquad C=1+\frac1b=1+\frac{4H(q)}{\Delta q_{\min}}. \tag{2.5}
$$

These are finite constants determined by the two spectra; the proof below verifies $c_*>0$. They are conservative certificates, not optimal thresholds or constants.

### Theorem T1. Optimal-error comparison with exact marginals

Under (2.2), for every integer $n\ge N$,

$$
\boxed{\quad
\delta_n\le\eta_n\le
\frac{(b+1)\delta_n}{b+\delta_n}
\le C\delta_n.
\quad} \tag{2.6}
$$

There is a witness to the middle upper bound that is permutation invariant, supported on $(\operatorname{supp}\sigma)^{\otimes n}$, and diagonal in a product eigenbasis of $\sigma$. In particular it is a separable quantum state. The benchmark $\delta_n$ remains the unrestricted ambient minimum in (2.1). If $\delta_n=0$, then $\eta_n=0$.

### Corollary C1. Exponential global approximation

With $c_0=c(p,q)>0$,

$$
\delta_n\le\min\{1,4e^{-c_0n}\}\quad(n\ge1),
\qquad \eta_n\le 4Ce^{-c_0n}\quad(n\ge N). \tag{2.7}
$$

Thus every single-system state is exact while the entire output approaches the independent target product exponentially.

### Corollary C2. Preservation of optimal asymptotic error scales

Use $-\log0=+\infty$. For any positive sequence $a_n\to\infty$, the lower limits and the upper limits of

$$
\frac{-\log\eta_n}{a_n}\quad\text{and}\quad
\frac{-\log\delta_n}{a_n}
$$

are equal. In particular the two optimal lower and upper reliability exponents, with $a_n=n$, coincide. This is an equality of error scales, not a calculation of their common value.

### Corollary C3. Vanishing total correlation

Choose a witness $\omega_n$ from Theorem T1 and write $t_n=D(\omega_n,\sigma^{\otimes n})$. Its total correlation is

$$
I_n=D_{\rm rel}(\omega_n\|\sigma^{\otimes n})
=nH(\sigma)-H(\omega_n).
$$

For every sufficiently large $n$,

$$
0\le I_n\le nt_n\log r+h_2(t_n)\longrightarrow0, \tag{2.8}
$$

where $h_2(t)=-t\log t-(1-t)\log(1-t)$. In fact $I_n=O(n e^{-c_0n})$. This concerns correlations among output copies; it does not assert that a catalyst in a reversible catalytic implementation has vanishing mutual information.

## 3. The ambient optimum and its support

We give details to prevent support reduction from changing the optimization problem. The following distance formula is the result of [2, Proposition 5], with its full $\ell_1$ distance divided by two. We supply an elementary polytope proof for reproducibility.

### Lemma L1. Majorization distance and support preservation

Let $p,q\in\mathbb R^m$ be probability vectors and write

$$
P_k=\sum_{j=1}^kp_j^\downarrow,\qquad Q_k=\sum_{j=1}^kq_j^\downarrow,
\qquad P_0=Q_0=0.
$$

Then

$$
\min_{p\succeq x}D(x,q)=\max_{0\le k\le m}(Q_k-P_k). \tag{3.1}
$$

If $q$ has support $S$ and $\operatorname{rank}p\le |S|$, an optimizer may be chosen supported on $S$. The optimum is unchanged upon deleting the common zero tail of the sorted spectra.

**Proof.** Put $f(A)=P_{|A|}$ for $A\subseteq[m]$. Decreasing increments of $P_k$ imply that $f$ is submodular. A nonnegative unit-mass vector $x$ is majorized by $p$ exactly when $x(A)\le f(A)$ for every $A$.

For any such $x$, $D(x,q)\ge q(A)-x(A)\ge q(A)-f(A)$. Maximizing over all $A$ gives the right side of (3.1), denoted by $\delta$.

To attain it, maximize $\sum_i z_i$ subject to $0\le z_i\le q_i$ and $z(A)\le f(A)$ for all $A$. This compact set is nonempty. For each coordinate with $z_i< q_i$, some constraint containing $i$ is tight: otherwise finitely many positive slacks allow an increase in that coordinate. Unions of tight sets are tight, since modularity of $z$ and submodularity of $f$ force equality in

$$
z(A\cup B)+z(A\cap B)\le f(A\cup B)+f(A\cap B)\le f(A)+f(B).
$$

Let $A_0$ be the union of tight sets chosen for unsaturated coordinates; the empty union is allowed. Every coordinate outside $A_0$ equals its $q_i$ cap. Hence

$$
\sum_i z_i=f(A_0)+q(A_0^c)=1-[q(A_0)-f(A_0)]\ge1-\delta.
$$

Conversely every feasible $z$ has total mass at most $f(A)+q(A^c)$ for each $A$, so its mass is exactly $1-\delta$.

Extend $z$ coordinatewise to a vector $x\ge z$ satisfying all $x(A)\le f(A)$, and maximizing total mass. The admissible set is compact. If its mass were less than $f([m])=1$, every coordinate would again belong to a tight set. Their union would be all of $[m]$, contradicting that strict inequality. Thus $x$ is a majorized probability vector. Since $\sum_i\min(x_i,q_i)\ge\sum_i z_i=1-\delta$, it has $D(x,q)\le\delta$.

For the support statement, run the same argument on the ground set $S$. Its rank function has $f(S)=P_{|S|}=1$. Since $q(A)=q(A\cap S)$ and $f$ is nondecreasing, no set outside $S$ has a greater deficit than its intersection with $S$. The same optimum is attained within $S$. Equivalently, sorted prefixes beyond $|S|$ have both sums equal to one. ∎

### Lemma L2. Quantum reduction and symmetrization

For each $n$, the ambient quantum minimum $\delta_n$ equals the classical minimum for the spectra $p^{\otimes n},q^{\otimes n}$, padded in dimension $d^n$. Under the rank condition, it has an optimizer supported on the target support, diagonal in the target product eigenbasis, and invariant under permutations of the $n$ tensor factors.

**Proof.** Dephase an arbitrary feasible state in a product eigenbasis of $\sigma$. Dephasing is a finite random-unitary channel, preserves feasibility by transitivity of majorization, fixes $\sigma^{\otimes n}$, and contracts trace distance. Conversely, a probability vector majorized by the input spectrum can be realized as a diagonal state in that basis. Lemma L1 shows that restricting this classical minimum to the target support costs nothing, since $s^n\le r^n$. Average a resulting optimizer over factor permutations. The feasible majorization set is convex and invariant under unitary conjugation; the target product is invariant. Convexity of distance shows that the average has no larger error, so it is still an optimizer. All its one-body marginals coincide. ∎

## 4. An explicit typicality estimate

### Lemma L3. Finite-spectrum exponential approximation

For distributions $p,v$ on a fixed finite alphabet with $H(v)>H(p)$, the unconstrained majorization error obeys

$$
\min_{p^{\otimes n}\succeq x}D(x,v^{\otimes n})
\le\min\{1,4e^{-c(p,v)n}\}\quad(n\ge1). \tag{4.1}
$$

Zero entries are omitted when forming self-information random variables and their ranges.

**Proof.** Put $g=H(v)-H(p)$, $a=H(p)+g/3$, $b'=H(p)+2g/3$, and $K=\lceil e^{na}\rceil$. Since $a< H(v)\le\log m$, $K\le m^n$. The $p$-probability of strings whose self-information is at most $na$ is at least

$$
1-\epsilon_p,\qquad
\epsilon_p=\exp[-2ng^2/(9R(p)^2)],
$$

with $\epsilon_p=0$ if $R(p)=0$. This typical set has at most $e^{na}$ members, so the largest $K$ entries of $p^{\otimes n}$ carry at least $1-\epsilon_p$ mass. Similarly, the $v$-mass of strings with self-information below $nb'$ is at most $\epsilon_v=\exp[-2ng^2/(9R(v)^2)]$, or zero for $R(v)=0$. Thus the largest $K$ entries of $v^{\otimes n}$ have total mass at most

$$
\epsilon_v+Ke^{-nb'}\le\epsilon_v+2e^{-ng/3}.
$$

For every prefix of length at most $K$, its positive Lorenz deficit is bounded by this last quantity. For longer prefixes, the deficit is at most $\epsilon_p$. Formula (3.1) proves (4.1).

For completeness, the concentration estimate used here follows from the classical bounded-variable exponential argument. If $Z\in[A,B]$, the second derivative of $\log\mathbb E e^{tZ}$ is a variance under exponential tilting and is at most $(B-A)^2/4$. Integrating twice gives $\mathbb E e^{t(Z-\mathbb EZ)}\le e^{t^2(B-A)^2/8}$. Apply Markov's inequality to a sum of independent copies and optimize $t$. This gives both tails $e^{-2nu^2/(B-A)^2}$; a constant variable has zero tail at every strictly positive deviation. Here the random variables are $-\log p_X$ and $-\log v_Y$. ∎

This estimate is a self-contained, conservative instance of standard typicality. It is not an additional novelty claim. It does not replace the optimal $\delta_n$ in the comparison theorem.

## 5. A marginal interior radius independent of blocklength

### Definition D3. The symmetric feasible set and marginal map

On the alphabet $[r]^n$, let $\mathcal K_n$ be the compact convex set of distributions majorized by $p^{\otimes n}$ and invariant under factor permutations. Let $M_nx$ be the common one-body marginal, equivalently the average of all the one-body marginals. The map $M_n$ is linear and contracts total variation. For zero-sum vectors use the norm $\|u\|_{\rm TV}=\tfrac12\sum_i|u_i|$.

### Lemma L4. Stability of a convex interior ball

In a finite-dimensional normed affine space, suppose a simplex $S=\operatorname{conv}(v_1,\ldots,v_m)$ contains the closed ball $q+B(r_0)$. If $\|a_i-v_i\|\le\epsilon\le r_0$ for every vertex, then

$$
q+B(r_0-\epsilon)\subseteq\operatorname{conv}(a_1,\ldots,a_m). \tag{5.1}
$$

**Proof.** Work in the parallel vector space. For every linear functional $\ell$, the support function of the perturbed hull is at least that of $S$ minus $\epsilon\|\ell\|_*$, hence at least $\ell(q)+(r_0-\epsilon)\|\ell\|_*$. A point of the indicated ball outside the compact convex hull would be strictly separated by a linear functional, contradicting this support-function inequality. ∎

### Lemma L5. Uniform feasible marginal ball

For the constants in Definition D2 and every $n\ge N$,

$$
q+B_{\rm TV}(b)\subseteq M_n(\mathcal K_n). \tag{5.2}
$$

**Proof.** Entropy concavity gives

$$
H(v^{(i)})\ge(1-\alpha)H(q)=H(p)+\Delta/2.
$$

All the $v^{(i)}$ have full support, so each $c(p,v^{(i)})$ in (2.4) is positive. Their simplex is

$$
\operatorname{conv}\{v^{(i)}\}=(1-\alpha)q+\alpha\mathcal P_r,
$$

where $\mathcal P_r$ is the probability simplex. If $\sum_i u_i=0$ and $\|u\|_{\rm TV}\le r_0=\alpha q_{\min}$, then $u_i\ge-\alpha q_i$ for every $i$. Consequently $q+u$ lies in this simplex. It therefore contains the TV ball of radius $r_0$ centered at $q$, relative to the affine hyperplane of total mass one.

For each $i,n$, Lemma L3 supplies a feasible approximation to $(v^{(i)})^{\otimes n}$ at distance at most $4e^{-c_*n}$. Symmetrize it and call its marginal $a_{i,n}$. Marginal contraction gives $\|a_{i,n}-v^{(i)}\|_{\rm TV}\le4e^{-c_*n}\le r_0/2$ for $n\ge N$. The convex hull of these marginals is contained in $M_n(\mathcal K_n)$. Lemma L4 yields (5.2). This uses the same $n$ for every vertex and every comparison, with a fixed radius $b$. ∎

## 6. Repairing an optimal global approximation

### Lemma L6. Quantitative convex marginal repair

Let $K$ be a convex set of probability states, $M$ a linear contraction into a normed affine space, and $z$ a target state with $Mz=q$. Suppose $q+B(b)\subseteq M(K)$, $b>0$. For every $x\in K$ with $D(x,z)=\epsilon\le1$, there is $x'\in K$ with $Mx'=q$ and

$$
D(x',z)\le\frac{(b+1)\epsilon}{b+\epsilon}. \tag{6.1}
$$

**Proof.** Let $e=\|Mx-q\|\le\epsilon$. If $e=0$, take $x'=x$; the claimed upper bound is at least $\epsilon$, since $\epsilon\le1$. If $e>0$, choose $y\in K$ such that

$$
My=q-\frac b e(Mx-q).
$$

This point lies in the assumed marginal ball. Define

$$
x'=\frac{b}{b+e}x+\frac{e}{b+e}y. \tag{6.2}
$$

Then $Mx'=q$, and the diameter bound $D(y,z)\le1$ implies

$$
D(x',z)\le\frac{b\epsilon+e}{b+e}.
$$

For $0\le\epsilon\le1$, this expression is nondecreasing in $e\ge0$; substituting $e\le\epsilon$ proves (6.1). ∎

**Proof of Theorem T1.** Lemma L2 supplies an optimizer $x\in\mathcal K_n$ with error exactly $\delta_n$, after identifying diagonal states with distributions on the target support. Lemma L5 gives the ball required by Lemma L6. Apply it to $M_n$, $z=q^{\otimes n}$, and $\epsilon=\delta_n$. The repaired distribution is still in $\mathcal K_n$, and all its marginals are $q$. Embed it diagonally in the product eigenbasis of $\sigma$. The resulting state is an admissible witness for $\eta_n$, with the upper bound (2.6). The lower bound follows by inclusion of feasible sets. For $\delta_n=0$, the product itself is feasible, has exact marginals, and requires no correction. The construction never compresses an arbitrary ambient optimizer using a nonunital projection: equality of the two minima was first established in Lemmas L1–L2. ∎

**Proofs of C1–C3.** C1 follows by applying Lemma L3 to $p,q$, and then Theorem T1. If $\delta_n>0$, (2.6) gives

$$
-\log\delta_n-\log C\le-\log\eta_n\le-\log\delta_n.
$$

If one of these errors is zero, both are zero for $n\ge N$. Division by any $a_n\to\infty$, including subsequences containing zeros, proves C2 in the extended real sense.

For C3, diagonal support and exact marginals give $D_{\rm rel}(\omega_n\|q^{\otimes n})=nH(q)-H(\omega_n)\ge0$. The classical entropy-continuity bound on $r^n$ points is $|H(u)-H(v)|\le h_2(t)+t\log(r^n-1)$, for $t=D(u,v)\le1-1/r^n$. It follows, for example, from a maximal coupling: the disagreement indicator has entropy at most $h_2(t)$, and conditioned on disagreement there are at most $r^n-1$ possible distinct values. Our exponentially small $t_n$ eventually lies in that range. This proves (2.8). For sufficiently large $n$, $t_n\le A e^{-c_0n}< 1/2$, with $A=4C$; monotonicity of $h_2$ on $[0,1/2]$ and $h_2(u)\le u\log(1/u)+u$ yield $I_n=O(n e^{-c_0n})$. No entropy-continuity estimate is applied at an invalid large-error endpoint. ∎

## 7. Rank, entropy and zero-error boundaries

The feasibility criterion itself is prior work [1]. We record its boundary logic and the stronger all-large-blocklength consequence of our construction.

### Proposition P1. Complete finite-copy feasibility classification

There is a finite $n\ge1$ for which the exact-marginal feasible set in (2.1) is nonempty if and only if either

1. $\rho$ and $\sigma$ are isospectral; or
2. $H(\rho)< H(\sigma)$ and $\operatorname{rank}\rho\le\operatorname{rank}\sigma$.

In the first case $\delta_n=\eta_n=0$ for every $n$. In the second case Theorem T1 supplies feasible states for every $n\ge N$. In all other cases $\eta_n=+\infty$ for every $n$.

**Proof.** Dephase any exact-marginal feasible state in the target product eigenbasis. Its classical marginals are $q$, so zero marginal entries force its support to lie in the product of the support of $q$. Its support size is at most $r^n$. Majorization cannot decrease support size: if a majorized output had fewer than $s^n$ positive entries, its corresponding prefix sum would be one while the input prefix sum would be less than one. Thus $s\le r$.

Schur concavity and entropy subadditivity give

$$
nH(\rho)\le H(\omega)\le\sum_{i=1}^nH(\omega_i)=nH(\sigma).
$$

If the entropies are equal, equality in subadditivity forces $\omega=\sigma^{\otimes n}$. In the dephased formulation this follows directly from zero relative entropy to the product. Strict Schur concavity then forces the input and output tensor spectra to coincide. For every positive integer $k$,

$$
\left(\sum_i p_i^k\right)^n=\left(\sum_i q_i^k\right)^n,
$$

so their one-copy power sums coincide. The first $d$ power sums determine a multiset of $d$ real eigenvalues by Newton's identities; hence the states are isospectral. Conversely, a one-copy unitary equivalence makes the product exactly attainable at every $n$, while the strict-entropy case follows from T1. ∎

### Proposition P2. Blocklength-zero errors remain exactly zero

For any pair of states and any $n\ge1$, $\delta_n=0$ if and only if $\eta_n=0$, if and only if $\rho^{\otimes n}\succeq\sigma^{\otimes n}$.

**Proof.** Compactness gives an attaining zero-distance state, which must be the product. Its marginals are exact. The reverse direction is immediate. ∎

## 8. An exact finite-copy separation

### Proposition P3. A two-copy factor-two example

Take $p=(1/2,1/2,0)$ and $q=(3/5,1/5,1/5)$. Then

$$
H(q)-H(p)=\frac15\log\frac{3125}{864}>0,
\quad \delta_1=\frac1{10},\quad\eta_1=+\infty,
\quad\delta_2=\frac{11}{100},\quad\eta_2=\frac{11}{50}. \tag{8.1}
$$

Moreover $\delta_n\ge(3/5)^n-(1/2)^n>0$ for every $n$. The same statements hold after embedding both distributions in dimension four with a zero last coordinate, making the target rank deficient in its ambient space.

**Proof.** The entropy gap follows by multiplying by five and exponentiating. Since $p^{\otimes n}$ is uniform on $2^n$ points, majorization by it is equivalent to every output probability being at most $2^{-n}$. The largest product-target probability gives the displayed positive lower bound. At $n=1$, the prefix-deficit formula gives $1/10$, while an exact single marginal would equal the unattainable $q$.

At $n=2$, $q\otimes q$ has one entry $9/25$, four entries $3/25$, and four entries $1/25$. Its largest prefix deficit against the four-point uniform law is $9/25-1/4=11/100$. The following symmetric matrix is a feasible exact-marginal coupling:

$$
X=\begin{pmatrix}
1/4&7/40&7/40\\
7/40&1/80&1/80\\
7/40&1/80&1/80
\end{pmatrix}. \tag{8.2}
$$

Its row and column sums are $q$, its largest entry is $1/4$, and its TV distance from $q\otimes q$ is $11/50$.

For any exact-marginal coupling $Y$ with $Y_{11}=a\le1/4$, the sum of its differences from $q\otimes q$ over row 1 off the diagonal is $9/25-a\ge11/100$. The same is true over column 1 off the diagonal. These two sets are disjoint, so the total positive difference is at least $11/50$. This lower bounds TV and proves optimality. In the quantum problem dephasing preserves both marginals and feasibility and cannot increase distance, so the classical lower bound applies to all states. Support preservation proves the padded assertion. ∎

This example verifies a nontrivial finite-blocklength price for exact marginals. It does **not** prove that the best eventual comparison constant must be at least two; our explicit $N$ can be much larger than two. The exact rational script accompanying this proposition checks all entries, marginals, prefix deficits, and variation distances. Such finite checks do not substitute for T1.

## 9. One-body consequences and implementation

Theorem T1 gives more than one exponentially accurate construction: it controls the cost of exact marginals relative to the best feasible approximation at each sufficiently large $n$. Any improvement in the unconstrained error bound therefore transfers with a fixed multiplicative loss. Conversely, unconstrained lower bounds remain lower bounds for the exact problem. This is why the comparison, rather than a particular typicality exponent, is the central statement.

The construction is finite-dimensional and existentially constructive. The auxiliary distributions can be selected by finite convex optimization over a majorization polytope, symmetrized, and mixed using (6.2). The state space has $r^n$ words. We make no polynomial-complexity, small-randomness, laboratory-implementation, or catalyst-dimension claim.

The explicit $C$ and $N$ deteriorate near a vanishing entropy gap or a vanishing positive target eigenvalue. This is compatible with the exact infeasibility boundaries in Proposition P1. The comparison is not asserted at all small blocklengths. The output being separable does not impose any locality restriction on the random-unitary operation that prepares it.

The retained theorem includes support reduction, concentration, finite-copy separation, zero errors and correlation bounds. These mathematical statements concern the full hypotheses given above; no proof-assistant verification or external peer review is asserted.

## 10. A quantitative ball for all overlapping marginals

### Definition D4. Higher-order exactness and a dominated-target interface

For $1\le k\le n$, let $\eta_{n,k}$ be the infimum in (2.1) with the stronger requirement

$$
\omega_S=\sigma^{\otimes |S|}\quad\text{for every }S\subseteq[n],\quad 1\le |S|\le k. \tag{10.1}
$$

The convention for an empty feasible set is still $+\infty$, and $\eta_{n,1}=\eta_n$. All subsets, including overlapping ones, refer to a **single** output state. We will construct symmetric diagonal witnesses, so their common $k$-coordinate law determines every smaller marginal.

For the next two lemmas fix $q>0$ on $[r]$, $Q=q^{\otimes n}$, and a nonempty compact convex set $K_n$ of symmetric probability laws on $[r]^n$. Let $M_{n,k}$ take the first $k$ coordinates. Assume the following interface at this particular $n$: every symmetric probability law $Z$ with $0\le Z\le2Q$ has an $x\in K_n$ with $D(x,Z)\le\varepsilon_n$. Inequalities between laws are coordinatewise. We will verify this interface separately for majorization and Gibbs-preserving maps.

### Lemma L7. Variance retained by a symmetric subset average

Let $X_1,\ldots,X_n$ be independent with law $q$, and let $f:[r]^k\to\mathbb R$ be symmetric. Write $\mu=\mathbb E f(X_1,\ldots,X_k)$, $a=\max f-\min f$, and

$$
U_f(X)=\binom nk^{-1}\sum_{|S|=k}f(X_S),
\qquad \lambda_{n,k}=\frac{q_{\min}^{2k}}{\binom nk}.
\tag{10.2}
$$

Then $\mathbb E U_f=\mu$ and

$$
\operatorname{Var}(U_f)\ge\frac{\operatorname{Var}(f)}{\binom nk}
\ge\lambda_{n,k}a^2. \tag{10.3}
$$

**Proof.** We give the finite product-space decomposition explicitly. For $J\subseteq[k]$, put

$$
h_J(X_J)=\sum_{L\subseteq J}(-1)^{|J|-|L|}\mathbb E[f(X_1,\ldots,X_k)\mid X_L].
$$

Here conditioning on the empty set means expectation. Inclusion-exclusion gives $f=\sum_{J\subseteq[k]}h_J$. For nonempty $J$, integrating any one coordinate in $J$ makes $h_J$ zero: terms with and without that coordinate cancel. Independence therefore makes different $h_J$ orthogonal in $L^2(q^{\otimes k})$. Symmetry identifies kernels with the same cardinality as a common symmetric function $h_j$, and $h_\varnothing=\mu$.

Every fixed $j$-subset of $[n]$ occurs in $\binom{n-j}{k-j}$ of the $k$-subsets. Applying the same orthogonality after averaging consequently gives

$$
\begin{aligned}
\operatorname{Var}(f)&=\sum_{j=1}^k\binom kj\|h_j\|_2^2,\\
\operatorname{Var}(U_f)&=\sum_{j=1}^k
\frac{\binom kj^2}{\binom nj}\|h_j\|_2^2.
\end{aligned} \tag{10.4}
$$

The identity $\binom nk\binom kj=\binom nj\binom{n-j}{k-j}$ shows that each coefficient ratio is at least $1/\binom nk$. This proves the first inequality. If $a>0$, choose distinct words attaining the maximum and minimum of $f$. Each has $q^{\otimes k}$ probability at least $q_{\min}^k$. The two ordered terms for this pair in the identity $\operatorname{Var}(f)=\tfrac12\sum_{x,y}q^{\otimes k}(x)q^{\otimes k}(y)(f(x)-f(y))^2$ already contribute at least $q_{\min}^{2k}a^2$. When $a=0$ the claim is immediate. ∎

The decomposition and orthogonality are standard U-statistic/product-space tools. Low-order coefficient repair by mixtures, including nonuniform product measures, is established in [9,10]. The role of (10.3) here is to certify an interior radius **inside a fixed resource-feasible marginal image** with every dependence on $n,k$ visible.

### Lemma L8. Dominated approximation implies a feasible marginal ball

Under the interface in D4, if $\varepsilon_n\le\lambda_{n,k}/2$, then

$$
q^{\otimes k}+B_{\rm sym,TV}(b_{n,k})\subseteq M_{n,k}(K_n),
\qquad b_{n,k}=\frac{q_{\min}^{2k}}{2\binom nk}. \tag{10.5}
$$

The ball consists of symmetric trace-zero perturbations of TV norm at most $b_{n,k}$; it is relative to the affine space of symmetric unit-mass real vectors.

**Proof.** Every linear functional on this affine space has a symmetric representative $f$. Its dual norm on the trace-zero TV space is $\operatorname{osc}(f)=a$: the upper bound follows from the positive and negative parts of a signed vector, and equality follows by placing unit positive and negative mass uniformly on a maximizing and a minimizing permutation orbit. If $f$ is constant its support-function inequality is automatic. Otherwise define

$$
Z_f(x)=Q(x)\left(1+\frac{U_f(x)-\mu}{a}\right). \tag{10.6}
$$

Since $U_f$ and $\mu$ lie between $\min f$ and $\max f$, this is a symmetric normalized probability law with $0\le Z_f\le2Q$. Symmetry and averaging show

$$
\mathbb E_{M_{n,k}Z_f}f
=\mathbb E_{Z_f}U_f
=\mu+\frac{\operatorname{Var}_Q(U_f)}a
\ge\mu+\lambda_{n,k}a.
$$

Choose its feasible approximant $x_f\in K_n$. Marginal TV contraction bounds the loss of the displayed functional by $\varepsilon_n a$. Thus the support function of the compact convex image $M_{n,k}(K_n)$ is at least $\mu+(\lambda_{n,k}-\varepsilon_n)a$ in every direction. This dominates the support function of the ball with that radius centered at $q^{\otimes k}$. Finite-dimensional separation gives ball containment, hence (10.5). This argument establishes compatibility of all the marginal requirements rather than correcting subsets separately. ∎

## 11. Growing exact marginals under majorization

### Lemma L9. Uniform approximation of dominated targets

Under D2, put $c_0=c(p,q)$. For every normalized law $Z\le Bq^{\otimes n}$, $B\ge1$, there exists $x\preceq p^{\otimes n}$ on the same $r^n$ points with

$$
D(x,Z)\le\min\{1,4B e^{-c_0n}\}. \tag{11.1}
$$

If $Z$ is symmetric, $x$ may be symmetric as well.

**Proof.** Use the $K=\lceil e^{na}\rceil$, source tail and target tail from the proof of L3, now for $p,q$. Write $P_j,Q_j,Z_j$ for sorted prefix sums. The previous bounds give $P_K\ge1-\epsilon_p$ and $Q_K\le\epsilon_q+2e^{-n\Delta/3}$, where both tails are bounded by $e^{-c_0n}$. Coordinatewise domination implies $Z_j\le BQ_j$ for every $j$, by maximizing sums over subsets. For $j\le K$ the deficit $Z_j-P_j$ is at most $BQ_K\le3B e^{-c_0n}$; for $j>K$ it is at most $1-P_K\le e^{-c_0n}$. L1 supplies the optimizer and the stated conservative bound. The same argument covers $K=r^n$, when the second range is empty. Permutation averaging preserves majorization and cannot increase distance to symmetric $Z$. ∎

### Theorem T2. Same-blocklength comparison for all exact subsets

Under D2, let $1\le k\le n$. If

$$
16e^{-c_0n}\binom nk q_{\min}^{-2k}\le1, \tag{11.2}
$$

then the original ambient optimum $\delta_n$ obeys

$$
\delta_n\le\eta_{n,k}\le
\frac{(b_{n,k}+1)\delta_n}{b_{n,k}+\delta_n}
\le\left(1+2\binom nk q_{\min}^{-2k}\right)\delta_n. \tag{11.3}
$$

There is a symmetric, separable witness supported on $(\operatorname{supp}\sigma)^{\otimes n}$ with every marginal in (10.1) exact. At every $n,k$, including outside (11.2), $\delta_n=0$ if and only if $\eta_{n,k}=0$.

**Proof.** Take the symmetric majorization set $\mathcal K_n$ of Section 5. Lemma L9 with $B=2$ verifies the interface with $\varepsilon_n=8e^{-c_0n}$; (11.2) is exactly the sufficient condition in L8. Lemma L2 supplies a member of $\mathcal K_n$ at distance precisely the original ambient $\delta_n$. Apply L6 with $M=M_{n,k}$ and the ball (10.5). The resulting exact $k$-marginal, symmetry and marginalization give (10.1) simultaneously. The diagonal embedding and support arguments are the same as in T1. The lower bound is inclusion of feasible sets. At zero error compactness forces the product, which already satisfies every subset constraint. ∎

For $k=1$, the fixed radius in T1 is stronger than the radius in (10.5); in particular, the all-speed conclusion C2 is retained. The new comparison is designed for increasing $k$.

## 12. A nonuniform Gibbs-preserving reference

### Definition D5. Classical reference-preserving conversion

Fix probability vectors $g,q>0$ on $[r]$, $r\ge2$, and an arbitrary probability vector $p$, possibly with zeros. A permitted $n$-copy map is a column-stochastic matrix $T$ on $[r]^n$ satisfying $Tg^{\otimes n}=g^{\otimes n}$. Define

$$
\begin{aligned}
\delta_n^g&=\min_{Tg^{\otimes n}=g^{\otimes n}}D(Tp^{\otimes n},q^{\otimes n}),\\
\eta_{n,k}^g&=\inf_{\substack{Tg^{\otimes n}=g^{\otimes n}\\
(Tp^{\otimes n})_S=q^{\otimes|S|}\ (1\le |S|\le k)}}
D(Tp^{\otimes n},q^{\otimes n}).
\end{aligned} \tag{12.1}
$$

All optimizations here are over column-stochastic $T$; an empty constrained set again has value $+\infty$. The feasible output set is compact and convex. Permuting output coordinates preserves $g^{\otimes n}$ and hence feasibility; averaging gives a symmetric optimizer for $\delta_n^g$.

Write $D_g(u)=\sum_{i:u_i>0}u_i\log(u_i/g_i)$ and suppose

$$
G=D_g(p)-D_g(q)>0. \tag{12.2}
$$

Let $R_g(u)$ be the range of $\log(u_i/g_i)$ on the positive support of $u$, and define

$$
c_g(p,q)=\min\left\{\frac G3,
\frac{2G^2}{9R_g(p)^2},\frac{2G^2}{9R_g(q)^2}\right\},
\qquad N_0=\max\{1,\lceil\log4/c_g(p,q)\rceil\}. \tag{12.3}
$$

A zero range gives $+\infty$ for its fraction as before. The positive finite exponent is a sufficient rate, not a formula for the optimum. This is a classical model, also describing states and stochastic preparation channels diagonal in a fixed energy basis. It makes no claim about arbitrary noncommuting targets or implementation by energy-conserving thermal operations.

### Lemma L10. Reference-preserving approximation of every dominated target

For $n\ge N_0$ and any probability law $Z\le2q^{\otimes n}$, there is a permitted $T$ such that

$$
D(Tp^{\otimes n},Z)\le3e^{-c_g(p,q)n}. \tag{12.4}
$$

**Proof.** Put $P=p^{\otimes n}$, $Q=q^{\otimes n}$, $G_n=g^{\otimes n}$, $d_p=D_g(p)$, $d_q=D_g(q)$, $a=d_p-G/3$ and $b'=d_q+G/3$. Here $a>0$ and $a-b'=G/3$. Define events

$$
A=\{x:P(x)>0,\ \log(P(x)/G_n(x))\ge na\},
\qquad B=\{x:\log(Q(x)/G_n(x))\le nb'\}.
$$

The finite bounded-variable concentration argument already proved in Section 4, applied to the log likelihood ratios under $p$ and $q$, gives $P(A^c)\le\epsilon_p$ and $Q(B^c)\le\epsilon_q$, with $\epsilon_p,\epsilon_q\le e^{-cn}$, $c=c_g(p,q)$. If a range is zero its corresponding tail is exactly zero. Set $s=G_n(A)$. The definition of $A$ gives $s\le e^{-na}< 1$.

Now $m=Z(B)\ge1-2\epsilon_q\ge1/2$. The normalized restriction $\tau=Z\mathbf1_B/m$ satisfies

$$
\tau\le4e^{nb'}G_n,
\qquad s\tau\le4e^{-nG/3}G_n\le G_n.
$$

The last inequality uses $n\ge N_0$ and $c\le G/3$. Consequently

$$
\nu=\frac{G_n-s\tau}{1-s}
\tag{12.5}
$$

is a nonnegative normalized law. Define every column of $T$ indexed by $A$ to be $\tau$, and every other column to be $\nu$. This is column-stochastic and satisfies $TG_n=s\tau+(1-s)\nu=G_n$ exactly. Also $TP=P(A)\tau+P(A^c)\nu$, so

$$
D(TP,Z)\le D(TP,\tau)+D(\tau,Z)
\le\epsilon_p+Z(B^c)\le3e^{-cn}.
$$

This proves the claim without an auxiliary catalyst, output-size change, or approximate reference preservation. ∎

### Theorem T3. Higher-order exactness with a nonuniform reference

Under D5, put $c=c_g(p,q)$. For $n\ge N_0$,

$$
\delta_n^g\le3e^{-cn}. \tag{12.6}
$$

If also $1\le k\le n$ and

$$
6e^{-cn}\binom nk q_{\min}^{-2k}\le1, \tag{12.7}
$$

then

$$
\delta_n^g\le\eta_{n,k}^g\le
\frac{(b_{n,k}+1)\delta_n^g}{b_{n,k}+\delta_n^g}
\le\left(1+2\binom nk q_{\min}^{-2k}\right)\delta_n^g. \tag{12.8}
$$

A single symmetric permitted output realizes the upper bound with every required overlapping subset exact. At all $n,k$, $\delta_n^g=0$ if and only if $\eta_{n,k}^g=0$.

**Proof.** Apply L10 to $Z=Q$ for (12.6). The symmetric feasible output set verifies the interface of D4: approximate any symmetric $Z$ using L10 and average the output over permutations. Equations (12.7), L8 and L6 then prove (12.8), starting from a true optimal feasible symmetric output. Convex mixing of permitted stochastic maps is permitted, so the repair remains feasible. Symmetry gives all overlapping marginals, and compactness proves the zero-error assertion as in T2. ∎

### Theorem T4. A fixed-multiple one-body comparison in the GP model

Under D5, put $L=\log(1/g_{\min})$, $\alpha_g=G/(2L)$, $r_g=\alpha_g q_{\min}$ and $\bar b_g=r_g/2$. For $v^{(i)}=(1-\alpha_g)q+\alpha_g e_i$ let

$$
\bar c_g=\min_i c_g(p,v^{(i)}),\qquad
N_g=\max\{1,\lceil\log(6/r_g)/\bar c_g\rceil\},\qquad
C_g=1+\frac{4L}{Gq_{\min}}.
\tag{12.9}
$$

Then $\bar c_g>0$ and, for every $n\ge N_g$,

$$
\delta_n^g\le\eta_{n,1}^g\le
\frac{(1+\bar b_g)\delta_n^g}{\bar b_g+\delta_n^g}
\le C_g\delta_n^g. \tag{12.10}
$$

Consequently C2's equality of lower and upper error scales for **every** positive $a_n\to\infty$ holds for the GP one-body problem as well.

**Proof.** Since $0< G\le D_g(p)\le L$, $0< \alpha_g\le1/2$ and each $v^{(i)}$ is full support. Convexity of relative entropy and $D_g(e_i)=\log(1/g_i)\le L$ give

$$
D_g(v^{(i)})\le (1-\alpha_g)D_g(q)+\alpha_g L
\le D_g(q)+G/2< D_g(p).
$$

All exponents in (12.9) are positive. The simplex generated by these $v^{(i)}$ contains the one-body TV ball of radius $r_g$ around $q$, as in L5. Since $r_g\le1/4$, the chosen $N_g$ exceeds every threshold $\log4/c_g(p,v^{(i)})$. Lemma L10 applied to each $(v^{(i)})^{\otimes n}$ gives feasible symmetric approximants with marginal errors at most $3e^{-\bar c_gn}\le r_g/2$. L4 leaves a ball of radius $\bar b_g$ in the feasible one-body image. L6 now gives (12.10), and the zero-error/logarithm argument from C2 applies verbatim. ∎

## 13. Sublinear regions and a positive linear fraction

The following consequences hold in both models. To state the constants once, write $(\delta_n^{\rm R},\eta_{n,k}^{\rm R})$ for the two errors in the selected model and use

| Model | $c$ | $A$ | $A_0$ | $N_{\rm R}$ |
|---|---|---|---|---|
| Majorization under D2 | $c(p,q)$ | $8$ | $4$ | $1$ |
| Gibbs-preserving under D5 | $c_g(p,q)$ | $3$ | $3$ | $N_0$ |

Thus the dominated-target error is at most $Ae^{-cn}$, and the unrestricted optimum is at most $A_0e^{-cn}$ for $n\ge N_{\rm R}$. Put $\ell=\log(1/q_{\min})$ and

$$
L_{n,k}=\log\binom nk+2k\ell.
\tag{13.1}
$$

### Corollary C4. Optimal reliability survives every sublinear exact region

For every integer sequence $1\le k_n\le n$ with $k_n=o(n)$, the exact constraints are feasible for all sufficiently large $n$, and

$$
\begin{aligned}
\liminf_{n\to\infty}\frac{-\log\eta_{n,k_n}^{\rm R}}n
&=\liminf_{n\to\infty}\frac{-\log\delta_n^{\rm R}}n,\\
\limsup_{n\to\infty}\frac{-\log\eta_{n,k_n}^{\rm R}}n
&=\limsup_{n\to\infty}\frac{-\log\delta_n^{\rm R}}n.
\end{aligned} \tag{13.2}
$$

The convention $-\log0=+\infty$ is retained. For every $0< c'< c$ there are exact-subset witnesses with global error $O(e^{-c'n})$ and total correlation $O(ne^{-c'n})$. All statements concern a fixed pair of states/distributions and an arbitrary specified sequence $k_n=o(n)$.

**Proof.** The binomial bound $\log\binom nk\le nh_2(k/n)$ implies $L_{n,k_n}=o(n)$, because $h_2(t)\to0$ as $t\to0$. For $0< k< n$ the binomial bound follows by taking the single $k$ term in the expansion of $(t+(1-t))^n=1$ at $t=k/n$; endpoints follow directly. Thus $2Ae^{-cn+L_{n,k_n}}\le1$ eventually. T2 or T3 applies, and $1+2e^{L_{n,k}}\le3e^{L_{n,k}}$ gives

$$
\delta_n^{\rm R}\le\eta_{n,k_n}^{\rm R}
\le3e^{L_{n,k_n}}\delta_n^{\rm R}.
$$

At positive errors the normalized logarithms differ by at most $(\log3+L_{n,k_n})/n\to0$. At zeros both are zero. Sandwiching in the extended reals proves (13.2). Combining the same bound with $\delta_n^{\rm R}\le A_0e^{-cn}$ gives the stated global rate. The witnesses have exact one-body marginals, so the entropy-continuity argument of C3 bounds their total correlation with respect to $q^{\otimes n}$ by $nt\log r+h_2(t)=O(ne^{-c'n})$. ∎

This asserts preservation at speed $n$. For general increasing $k_n$ it does not assert C2's stronger statement at every slower speed; the loss $L_{n,k_n}$ need not be negligible compared with such a speed.

### Corollary C5. An explicit macroscopic exact region with exponential global accuracy

Choose $0< \theta\le1/2$ with $\gamma(\theta)=h_2(\theta)+2\theta\ell< c$. A computable choice valid for every admitted fixed pair is

$$
\theta_0=\min\left\{\frac14,\frac{c^2}{64(1+\ell)^2}\right\}>0.
\tag{13.3}
$$

Set $k_n=\lfloor\theta n\rfloor$ and

$$
N_\theta=\max\left\{N_{\rm R},\lceil1/\theta\rceil,
\left\lceil\frac{\log(2A)}{c-\gamma(\theta)}\right\rceil\right\}.
\tag{13.4}
$$

For every $n\ge N_\theta$, a single permitted output has all subset marginals of size at most $k_n$ exactly equal to the target product, while

$$
\eta_{n,k_n}^{\rm R}\le3e^{\gamma(\theta)n}\delta_n^{\rm R}
\le3A_0e^{-[c-\gamma(\theta)]n}. \tag{13.5}
$$

Its total correlation is $O(ne^{-[c-\gamma(\theta)]n})$. For the explicit choice (13.3), $\gamma(\theta_0)\le c/4$, so the certified decay rate is at least $3c/4$.

**Proof.** Since $k_n/n\le\theta\le1/2$, monotonicity of $h_2$ on that interval gives $L_{n,k_n}\le n\gamma(\theta)$. Equation (13.4) ensures $k_n\ge1$ and the sufficient condition $2Ae^{-cn+L_{n,k_n}}\le1$. The comparison and the entropy bound follow as before.

To verify the explicit choice, for $0< \theta\le1$ one has $-\theta\log\theta\le(2/e)\sqrt\theta$ and $-(1-\theta)\log(1-\theta)\le\theta$. Hence $h_2(\theta)\le2\sqrt\theta$ and $\gamma(\theta)\le2(1+\ell)\sqrt\theta$. The definition of $\theta_0$ gives $\sqrt{\theta_0}\le c/[8(1+\ell)]$, including when the minimum is $1/4$. This proves $\gamma(\theta_0)\le c/4$. ∎

The loss of a possible $\gamma(\theta)$ in the exponent is explicit. Neither the best achievable positive fraction nor equality of optimum exponents for a fixed positive fraction is claimed.

## 14. A global obstruction visible only at larger scales

### Proposition P4. A necessary maximum-relative-entropy locality bound

In D5 define $D_\infty(u\|g)=\log\max_i u_i/g_i$. Any permitted output with even one exact $k$-coordinate product marginal must obey

$$
kD_\infty(q\|g)\le nD_\infty(p\|g). \tag{14.1}
$$

**Proof.** Put $R_p=\max_i p_i/g_i$. Coordinatewise $p^{\otimes n}\le R_p^n g^{\otimes n}$. Positivity and exact reference preservation imply $Tp^{\otimes n}\le R_p^n g^{\otimes n}$. Marginalizing onto the specified $k$ coordinates yields $q^{\otimes k}\le R_p^n g^{\otimes k}$. Maximizing the likelihood ratio gives $(\max_i q_i/g_i)^k\le R_p^n$, and taking logarithms proves (14.1). ∎

This is an application of the established maximum-relative-entropy monotonicity and product additivity [3, Appendix A]. The contribution of the next example is its coexistence with the positive attainability and optimal-reliability statements in the same nonuniform-reference model, not a new resource monotone or a sharp threshold.

### Proposition P5. One instance separates exact local products from every exact global product

Take

$$
p=(1/2,1/2,0),\qquad q=(3/5,1/5,1/5),\qquad
g=(17/50,33/100,33/100). \tag{14.2}
$$

Then

$$
\begin{aligned}
D_g(p)-D_g(q)
&=\frac15\log\frac{3125}{864}+\frac1{10}\log\frac{34}{33}>0,\\
\max_i\frac{p_i}{g_i}&=\frac{50}{33}< \frac{30}{17}=\max_i\frac{q_i}{g_i}.
\end{aligned} \tag{14.3}
$$

For every $n\ge1$,

$$
\delta_n^g\ge(3/5)^n-(17/33)^n>0,
\qquad \eta_{n,n}^g=+\infty. \tag{14.4}
$$

Every feasible exact $k$-marginal must satisfy

$$
\frac kn\le\frac{\log(50/33)}{\log(30/17)}< 1. \tag{14.5}
$$

Nevertheless, for this **same** triple, every sequence $k_n=o(n)$ admits all-overlapping exact product marginals at the unrestricted optimal $n$-speed error exponents. The positive constant $\theta_0$ from (13.3) also admits all subsets of size at most $\lfloor\theta_0n\rfloor$ exactly, with exponentially small global error and total correlation for all sufficiently large $n$.

**Proof.** The KL gap is the entropy gap in P3 plus $\tfrac1{10}\log(34/33)$; both terms are positive rational logarithms. Direct ratios give (14.3). For any permitted output $Y$, the coordinatewise domination in P4 bounds its probability of the word $(1,\ldots,1)$ by $(50/33)^n(17/50)^n=(17/33)^n$. The target puts mass $(3/5)^n$ there, giving the positive TV lower bound. Exact global equality is impossible, and an exact $n$-coordinate marginal would be that very product, so its feasible set is empty. Equations (14.1) and (14.3) give (14.5). The positive KL gap and full support of $g,q$ meet D5, so C4 and C5 give the final assertions with no change of instance. ∎

There is also a small exact witness for the same instance, without relying on the asymptotic thresholds. At $n=3$, let $t(x)$ count occurrences of the first symbol in $x\in[3]^3$, and set

$$
W(x)=\begin{cases}
1/8,&t(x)=3,\\
47/400,&t(x)=2,\\
1/800,&t(x)=1,\\
31/1600,&t(x)=0.
\end{cases} \tag{14.6}
$$

This law has all three overlapping two-body marginals exactly $q^{\otimes2}$ and $D(W,q^{\otimes3})=91/250$. It is feasible under both majorization by $p^{\otimes3}$ and the same GP reference $g^{\otimes3}$. This is an explicit feasible witness, not a claim of optimality.

**Verification of the finite witness.** The four multiplicities are $1,6,12,8$, so the total mass is one. Summing the third coordinate gives $1/8+2(47/400)=9/25$ for a pair of first symbols, $47/400+2(1/800)=3/25$ for a mixed pair, and $1/800+2(31/1600)=1/25$ for a pair with neither symbol first. Symmetry gives every pair marginal. The largest entry is $1/8$, so majorization by the uniform eight-point input holds. Summing positive differences from $q^{\otimes3}$ gives $91/250$.

For GP feasibility take $A=\{1,2\}^3$, $s=g^{\otimes3}(A)=300763/1000000$, and $\nu=(g^{\otimes3}-sW)/(1-s)$. Directly comparing the four types gives $\min_x[g^{\otimes3}(x)-sW(x)]=13669/8000000>0$, attained at the all-first-symbol word. Thus $\nu$ is a probability law. Define columns of $T$ to be $W$ on $A$ and $\nu$ off $A$. Then $Tg^{\otimes3}=g^{\otimes3}$, and $p^{\otimes3}(A)=1$ gives $Tp^{\otimes3}=W$. Every equality and positivity assertion here is also checked by the accompanying exact-fraction certificate. ∎

### Corollary C6. Exact observable statistics on every allowed region

For any witness above with exact subset products up to size $k$, every quantum measurement supported on at most $k$ output systems has exactly its target-product outcome distribution; in the classical GP model this applies to measurements of the diagonal output state. If $H_n=\sum_{i=1}^n h_i$ is an additive one-body observable, every moment $\operatorname{Tr}(\omega H_n^j)$ for $0\le j\le k$ equals the target-product moment.

**Proof.** A measurement's probabilities depend only on the reduced state on its support. Expanding $H_n^j$ gives products of $j$ one-body factors, each supported on at most $j$ distinct sites; every term has the target expectation. Repeated indices do not enlarge its support. ∎

For a fixed Hamiltonian with $g_i=e^{-\beta E_i}/Z$, $\beta>0$, the identity $D_g(u)=\beta F_\beta(u)+\log Z$, with $F_\beta(u)=\sum_i u_iE_i-H(u)/\beta$, identifies (12.2) with a strict free-energy decrease. Thus the example gives exact target statistics on growing local regions and optimal global reliability despite an obstruction to the exact entire product. The word “local” describes subsystem size only: no spatial geometry, finite-depth circuit, local generator, or energy-conserving implementation is supplied.

## 15. Retained classical conclusions and their limits

The fixed-multiple one-body theorem T1 and all of its original support, entropy, rank, zero-error and finite-copy statements remain intact. The strengthened result is T2–T4 with C4–C6 and P4–P5: exact product laws on all overlapping sublinear subsets preserve the true same-blocklength optimal reliability, a computable positive linear fraction remains possible with an explicit rate loss, and both conclusions extend to a fixed nonuniform reference under Gibbs-preserving stochastic maps. The nonuniform example has an exact-global obstruction at every blocklength and a strict upper bound on the allowed exact-region proportion. Our sufficient lower proportion and this necessary upper proportion need not coincide.

The proof combines established ingredients in a specific resource-constrained way. O'Donnell–Zhao [9, Theorem 1] gives the strong Boolean repair bound $e^k\sqrt{\sum_{1\le|S|\le k}\widehat\varphi(S)^2}$, with convex mixing and LP duality; using only its weaker simplified dimension-dependent corollary would understate prior work. Rubinfeld–Xie [10] already treat nonuniform product spaces. Their unconstrained repair sets do not require the repaired law to be reachable from this fixed $p^{\otimes n}$ while preserving $g^{\otimes n}$. The bridge supplied here is a uniform dominated-target approximation and the quantitative interior ball of that resource-feasible marginal image. The comparison starts from a true optimizer and keeps the same $n$ throughout.

Optimal unconstrained conversion rates in small, moderate and large deviations are established in the dichotomy framework [11], including matching classical bounds. We claim preservation under the new exact constraints, not a new formula for those unconstrained exponents. Matrix-majorization large-sample results [12] impose families of Renyi conditions or change the single-copy target before taking tensor powers; those quantifiers differ from the strict-KL, exact-true-marginal statement here. The elementary maximum-divergence obstruction is explicitly credited to the standard toolkit [3]. Source-specific inspection and limitations remain in the evidence dossier.

The constants deteriorate as gaps or positive target probabilities vanish. Section 18 closes the fully noncommuting, positive-definite-reference and positive-definite-target extension. Rank-deficient noncommuting targets, optimal locality fractions, exponent equality at a fixed positive fraction, efficient implementation and thermal-operation realizability remain outside the proved scope. Section 19 supplies a strict joint obstruction but no matching achievability at its threshold.

## 16. An overlap obstruction under a reference cap

In a reference-conditioned input model, the largest average probability of an all-marked cylinder at a positive fraction of sites has an exact asymptotic exponent. It can rule out a common output even when each one of these marginals is attainable on its own.

### 16.1 Input and theorem

Use the classical reference-preserving maps and higher-order exactness of Sections 10–14. The preceding analysis is the later stage manuscript's C4–C5 and P4, which address all overlapping sublinear regions, give a sufficient positive fraction, and give the maximum-likelihood necessary inequality for one region.

Let \(g\) be a full-support finite-alphabet reference, \(A\) a set of letters with \(0< g(A)< 1\), and \(p=g(\cdot\mid A)\). Write \(d=-\log g(A)\). Let \(B\) be a marked set of letters with \(v=g(B)\in(0,1)\), and suppose \(0< d< -\log v\). Let \(k=\lfloor\theta n\rfloor\) for \(0< \theta< 1\), and let \(M_{n,k}\) be the largest average (over all \(k\)-subsets) probability that every site in that subset is marked, among outputs of channels taking \(g^{\otimes n}\) to itself and \(p^{\otimes n}\) to the output law. If \(r_*>v\) solves \(D_{\rm bin}(r_*\|v)=d\), and \(\theta_c=(r_*-v)/(1-v)\), then
\[
 \lim_{n\to\infty}\frac{\log M_{n,k}}n
 =\begin{cases}
 r_* h_2(\theta/r_*)-h_2(\theta), & 0< \theta\le\theta_c,\\
 d+\theta\log v, & \theta_c\le\theta< 1 .
 \end{cases}
\tag{1}
\]
Here \(D_{\rm bin}\) is binary relative entropy and \(h_2\) is binary entropy with natural logarithms. If \(q(B)>0\) and \(\theta\log q(B)\) exceeds the right side of (1), then a common output with all \(k\)-site marginals equal to \(q^{\otimes k}\) is impossible for all sufficiently large \(n\).

In particular, with the first symbol marked, take
\[
 p=(0,1),\qquad g=(1/5,4/5),\qquad q=(9/20,11/20),
 \qquad\theta=1/4 .
\tag{2}
\]
The relative entropy decreases strictly, and for every fixed \(k\)-subset its exact target marginal can be attained. For sufficiently large \(n\), no single permitted output attains those targets on all \(k\)-subsets.

### 16.2 Proof

**Exact output cap.** The permitted outputs are precisely the probability laws \(x\) with \(x\le e^{nd} g^{\otimes n}\) coordinatewise. Necessity follows by applying the positive reference-preserving kernel to \(p^{\otimes n}\le e^{nd}g^{\otimes n}\). For sufficiency, let \(\pi=g(A)^n=e^{-nd}\) and send every input point in \(A^n\) to \(x\). Send every other point to \((g^{\otimes n}-\pi x)/(1-\pi)\), which is a probability law by the cap. The kernel preserves the reference and sends \(p^{\otimes n}\) to \(x\).

Let \(S\) count marked symbols in the output word, and \(\pi_n(s)=\Pr(\operatorname{Bin}(n,v)=s)\). The set of feasible count laws \(a_s=\Pr_x(S=s)\) is given by \(\sum_s a_s=1\) and \(0\le a_s\le e^{nd}\pi_n(s)\). For sufficiency, on each count layer assign the mass \(a_s\) according to the conditional reference distribution, which respects the pointwise cap. For an output word with \(s\) marks, averaging over the \(k\)-subsets gives probability \(\binom{s}{k}/\binom nk\), with this ratio zero for \(s< k\). Therefore
\[
 M_{n,k}=\max_{a}\sum_{s\ge k}a_s\frac{\binom{s}{k}}{\binom nk}.
\tag{3}
\]

**Asymptotic count-layer optimization.** For a given \(s\), the maximal feasible single-layer mass is \(b_s=\min(1,e^{nd}\pi_n(s))\), because the full cap totals \(e^{nd}>1\) and any remaining probability can be placed in the other layers. Thus the maximum of \(b_s\binom{s}{k}/\binom nk\) bounds (3) below, and \((n+1)\) times this maximum bounds (3) above. Standard elementary type bounds, uniform in the binary count, give
\[
 \log\pi_n(s)=-nD_{\rm bin}(s/n\|v)+O(\log(n+1)),\quad
 \log\binom{s}{k}=s h_2(k/s)+O(\log(n+1)).
\]
For the binomial coefficient these bounds follow by considering the probability of the most likely type at parameter \(k/s\), which lies between \(1/(s+1)\) and one. They imply the same bounds for \(\pi_n(s)\) after adjusting the parameter to \(v\). Taking a maximum over the count mesh, then using continuity on \([\theta,1]\) (including \(s=k\)), yields the exponent
\[
 \max_{\theta\le z\le1}\left[c_\theta(z)+\min(0,d-D_{\rm bin}(z\|v))\right],
 \qquad c_\theta(z)=z h_2(\theta/z)-h_2(\theta).
\tag{4}
\]

The function \(c_\theta\) increases on \([\theta,1]\). Up to \(r_*\) the objective in (4) is therefore at most \(c_\theta(r_*)\) whenever this interval is nonempty. For \(z\ge r_*\) the objective is \(c_\theta(z)+d-D_{\rm bin}(z\|v)\). Its derivative on the interior is \(\log(v(1-z)/[(1-v)(z-\theta)])\), positive before \(z_\theta=\theta+(1-\theta)v\) and negative after. If \(z_\theta< r_*\) the maximum is at \(r_*\). Otherwise the maximum is at \(z_\theta\), where \(c_\theta(z_\theta)-D_{\rm bin}(z_\theta\|v)=\theta\log v\), by substitution. These two cases give (1). If all \(k\)-marginals equal \(q^{\otimes k}\), the average in (3) is \(q(B)^k\), proving the necessary exponent inequality.

**Strict separation in (2).** Here \(d=\log(5/4)=D_{\rm bin}(1/2\|1/5)\), so \(r_*=1/2\), \(\theta_c=3/8\). The target first-coordinate probability \(9/20\) lies between \(1/5\) and \(1/2\), so \(D(q\|g)< d=D(p\|g)\). Its maximum likelihood ratio is \(9/4\), and
\[
 \tfrac14\log(9/4)< \log(5/4)
\]
since \(9/4< (5/4)^4\). For any selected \(k\)-subset, put \(q^{\otimes k}\) there and \(g^{\otimes(n-k)}\) outside. This output satisfies the cap and attains that subset's constraint by the exact output characterization. The first branch of (1) at \(\theta=1/4\) equals \(\tfrac34\log(3/4)\), which is strictly less than \(\tfrac14\log(9/20)\) because \((3/4)^3< 9/20\). Thus the common all-subset requirement is eventually impossible. For \(n\) divisible by four, the finite type bounds used in (4) give \(M_{n,n/4}\le(n+1)^2(3/4)^{3n/4}\). At \(n=1024\) the exact integer inequality \(16^{256}>15^{256}1025^2\) makes this strictly smaller than \((9/20)^{n/4}\), and the comparison propagates to the next multiples of four because \(((n+5)/(n+1))^2< 16/15\). \(\square\)

### 16.3 Literature boundary

Maximum-relative-entropy monotonicity, the finite relative-majorization order, and elementary binary type estimates are established. The added calculation optimizes a single average of overlapping cylinders under the full reference cap. Its exponent can be strictly sharper than testing one cylinder, and the example separates individual and simultaneous exactness at a fixed positive fraction. The result is an obstruction and an exact exponent for the chosen observable. It leaves the complete feasibility threshold for all product-moment identities open. [Rethinasamy–Wilde](https://doi.org/10.1103/PhysRevResearch.2.033455) · [Rubinfeld–Xie](https://doi.org/10.1002/rsa.20423) · [Wilming](https://doi.org/10.22331/q-2022-11-10-858)

## 17. All region-type exponents under a reference cap

Let \(g\) have full support on a finite alphabet and let the input be \(p=g(\cdot\mid A)\) for a subset of reference mass \(e^{-d}\in(0,1)\). The outputs from \(n\) copies under a classical reference-preserving map are precisely the laws \(x\le e^{nd}g^{\otimes n}\) pointwise. At a region of \(k=\lfloor\theta n\rfloor\) sites, \(0< \theta< 1\), prescribe an empirical type \(v_k\to v\). Let \(M_n(v_k)\) be the largest, over these outputs, probability of observing that type on a uniformly selected \(k\)-subset.

**Result.** The exact exponent is
\[
 \lim_n \frac1n\log M_n(v_k)
 =-\theta D(v\Vert g)+\max_{w\in\Delta}
    \{\min(d,D(\theta v+(1-\theta)w\Vert g))-(1-\theta)D(w\Vert g)\}.
\tag{1}
\]
Thus all-overlap exact product \(q^{\otimes k}\) requires every type's exponent \(-\theta D(v\Vert q)\) to be at most (1). In the binary reference-conditioned example with the input conditioned on the unmarked symbol, this family of type tests gives no stronger inequality than the all-marked event if \(g(1)< q(1)\) and \(D(q\Vert g)< d< -\log g(1)\).

**Proof of (1).** Necessity of the cap follows by positivity from \(p^{\otimes n}\le e^{nd}g^{\otimes n}\). For sufficiency put \(\pi=e^{-nd}\), send every input in \(A^n\) to \(x\), and send all other inputs to \((g^{\otimes n}-\pi x)/(1-\pi)\). This is a stochastic map preserving the reference. For each global type \(u\), its probability can be any specified mass up to \(e^{nd}\) times its reference mass, with the sole additional common constraint that all masses sum to one. This follows by allocating the selected mass according to the conditional reference law on the type class.

For a word of type \(u\), the conditional probability that a uniformly sampled region has type \(v_k\) is
\[
 H_n(v_k\mid u)=
  \frac{\prod_i\binom{nu_i}{k(v_k)_i}}{\binom nk}.
\]
It is zero unless \(u=(k/n)v_k+(1-k/n)w_n\) for a type \(w_n\) of the complement. If \(\pi_n(u)\) is its reference probability, then \(\min(1,e^{nd}\pi_n(u))\) is the maximal feasible mass on that class, because all class caps sum to at least one. Maximizing the product of this mass and \(H_n\) yields a lower bound on \(M_n\); multiplying it by the number of types gives the upper bound. The number of types is polynomial in \(n\).

At exponential scale the reference mass has exponent \(-D(u\Vert g)\) and the hypergeometric term has exponent
\[
 -\theta D(v\Vert u)-(1-\theta)D(w\Vert u)
 =-\theta D(v\Vert g)-(1-\theta)D(w\Vert g)+D(u\Vert g).
\]
Both formulas follow from binomial and multinomial type bounds with uniform logarithmic errors, including zero counts, or direct entropy expansions of the displayed binomial coefficients. The last expression is continuous in \(v,w\) for full-support \(g\). Every limiting \(w\) can be approximated by complement types while retaining the prescribed \(v_k\) exactly. Taking the supremum thus gives (1). Applying the same type estimate under \(q^{\otimes k}\) gives the necessary inequalities for every \(v\) with finite \(D(v\Vert q)\).

**Binary obstruction to strengthening by interior types.** Write \(g=g(1)\), \(q=q(1)>g\), and \(d=-\log(1-g)\). Let \(r_*>g\) satisfy \(D(r_*\Vert g)=d\), which exists by \(d< -\log g\). Then \(g< q< r_*\). For \(v\le r_*\), choose \(w=v\) in (1); because \(D(v\Vert g)\le d\) on that interval, the exponent is zero, and such a type can impose no restriction. For \(v>r_*\), put \(u_0=\theta v+(1-\theta)g\). If \(u_0\ge r_*\), the maximum in (1) is attained at \(w=g\) and equals \(d-\theta D(v\Vert g)\), since the right side cannot exceed this value. If \(u_0< r_*\), the optimum is at \(u=r_*\), with \(w=(r_*-\theta v)/(1-\theta)\). To see this, on the branch \(u\le r_*\) the derivative in \(u\) of the hypergeometric exponent is \(D'_g(u)-D'_g(w)>0\) since \(u< v\) and \(u>w\). On \(u\ge r_*\) the expression is \(d-\theta D(v\Vert g)-(1-\theta)D(w\Vert g)\) and decreases as \(u\) increases from \(r_*\) because there \(w>g\).

Subtract this maximum exponent from the target exponent. In the first case \(u_0\ge r_*\) the difference is the increasing linear function \(\theta[D(v\Vert g)-D(v\Vert q)]-d\). In the other case it is
\[
 \theta[D(v\Vert g)-D(v\Vert q)]+(1-\theta)D(w\Vert g)-d.
\]
This is convex in \(v\), and its derivative agrees with that of the linear expression at \(u_0=r_*\), where \(w=g\). Hence the difference is convex on \([r_*,1]\), with value at \(r_*\) at most zero and maximum at an endpoint. If the all-marked event \(v=1\) passes, all interior type bounds also pass. This proves the stated obstruction. It concerns single-type tests; combinations of many moment constraints on the same law may still strengthen the feasibility bound. \(\square\)

The earlier all-marked cylinder bound is the corner \(v\) of (1). The present criterion handles arbitrary region types and identifies why the direct full-type extension cannot strengthen the pinned binary counterexample. The exact simultaneous feasibility threshold remains open. [Rethinasamy–Wilde](https://doi.org/10.1103/PhysRevResearch.2.033455) · [Rubinfeld–Xie](https://doi.org/10.1002/rsa.20423)

## 18. Exact growing marginals for fully noncommuting quantum channels

### 18.1 Precise new scope and prior-work deduction

Sections 2–15 prove the one-body fixed-factor comparison, growing-subset comparison, and sublinear reliability preservation for majorization and for **classical/energy-diagonal** reference-preserving maps. Those sections do not address a noncommuting nonuniform reference. The extension in this section works with arbitrary finite-dimensional quantum input, target, and reference, which need not commute. Every specified reduced **density matrix**, including its coherences, is exact.

The unconstrained strict-relative-entropy criterion and exponentially accurate quantum dichotomy conversion are prior work. In particular, Buscemi–Sutter–Tomamichel, *An information-theoretic treatment of quantum dichotomies*, Quantum 3, 209 (2019), DOI [10.22331/q-2019-12-09-209](https://doi.org/10.22331/q-2019-12-09-209), [Theorem 3.4 and Section 5 of arXiv:1907.08539v4](https://arxiv.org/html/1907.08539v4), already treat noncommuting pairs and test-and-prepare channels. Those results are not claimed here as new. The additional claim is simultaneous exact all-overlapping growing quantum marginals with an explicit comparison against the true same-blocklength unconstrained optimum.

The only imported testing inequality below is the standard Audenaert trace inequality: for positive operators $A,B$ and $0 < s < 1$,

$$
\operatorname{Tr}(A^sB^{1-s})
\ge
\frac{\operatorname{Tr}A+\operatorname{Tr}B-\lVert A-B\rVert_1}{2}.
$$

See Audenaert et al., *Discriminating States: The Quantum Chernoff Bound*, Physical Review Letters 98, 160501 (2007), DOI [10.1103/PhysRevLett.98.160501](https://doi.org/10.1103/PhysRevLett.98.160501), [Theorem 1, arXiv:quant-ph/0610027](https://arxiv.org/pdf/quant-ph/0610027). All further estimates specific to the exact-marginal interface are derived below. Pinching, Schatten-norm convexity, trace-distance contraction, and the tensor product inner-product decomposition are standard tools.

### 18.2 Definitions and constants

Let $\rho$ be any state on $\mathbb C^d$, and let $\sigma$ and $\gamma$ be positive definite states on $\mathbb C^d$, where $d\ge2$. No pairwise commutation is assumed. Set

$$
\begin{gathered}
G=D(\rho\Vert\gamma)-D(\sigma\Vert\gamma)>0,\\
Q_n=\sigma^{\otimes n},\qquad
\Gamma_n=\gamma^{\otimes n},\qquad
m=\lambda_{\min}(\sigma)>0.
\end{gathered}
$$

All logarithms are natural. Throughout this section, **symmetric** means invariant under every permutation of the tensor factors: an operator $X$ on $n$ copies is symmetric when $U_\pi XU_\pi^*=X$ for every permutation $\pi$ of $[n]$. This does not require $X$ to be supported on the bosonic symmetric subspace.

A permitted channel is a CPTP map $\Phi_n$ on the original $n$-copy Hilbert space satisfying $\Phi_n(\Gamma_n)=\Gamma_n$ exactly. Define

$$
\begin{aligned}
\delta_n^Q
&=\min_{\Phi_n:\,\Phi_n(\Gamma_n)=\Gamma_n}
D_{\mathrm{tr}}\!\left(\Phi_n(\rho^{\otimes n}),Q_n\right),\\
\eta_{n,k}^Q
&=\inf_{\substack{\Phi_n:\,\Phi_n(\Gamma_n)=\Gamma_n\\
\omega=\Phi_n(\rho^{\otimes n}),\;
\omega_S=\sigma^{\otimes|S|}\;(1\le|S|\le k)}}
D_{\mathrm{tr}}(\omega,Q_n).
\end{aligned}
$$

The second optimization imposes the displayed marginal condition for every $S\subseteq[n]$ with $1\le|S|\le k$. Empty constrained sets have value $+\infty$. The set of permitted channels is compact in its Choi representation, so every nonempty minimum is attained. Here $D_{\mathrm{tr}}(X,Y)=\tfrac12\lVert X-Y\rVert_1$. The benchmark is the optimum over **all** reference-preserving quantum channels, with no measurement-preparation restriction.

Write

$$
\begin{aligned}
D_s^P(\rho\Vert\gamma)
&=\frac{\log\operatorname{Tr}(\rho^s\gamma^{1-s})}{s-1},
&&0 < s < 1,\\
D_t^S(\sigma\Vert\gamma)
&=\frac{1}{t-1}
\log\operatorname{Tr}\!\left[
\left(\gamma^{\frac{1-t}{2t}}\sigma
\gamma^{\frac{1-t}{2t}}\right)^t\right],
&&t>1.
\end{aligned}
$$

These are the Petz and sandwiched Rényi divergences, respectively. Their finite-dimensional limits at order one are $D$. Put

$$
u=D(\sigma\Vert\gamma)+\frac G3,\qquad
v=D(\sigma\Vert\gamma)+\frac{2G}{3},\qquad
h=v-u=\frac G3.
$$

Choose $s\in(0,1)$ and $t\in(1,2]$ satisfying

$$
D_s^P(\rho\Vert\gamma)>v,
\qquad D_t^S(\sigma\Vert\gamma) < u.
$$

Such choices exist by continuity at one and can be found on the dyadic grids $s=1-2^{-j}$ and $t=1+2^{-j}$. Define

$$
\begin{aligned}
c_P&=(1-s)\bigl(D_s^P(\rho\Vert\gamma)-v\bigr)>0,\\
c_Q&=(t-1)\bigl(u-D_t^S(\sigma\Vert\gamma)\bigr)>0,\\
c&=\min\{c_P,c_Q/2\}>0,\\
N_0&=\left\lceil
\max\left\{1,\frac{\log4}{c_Q},
\frac{4(d-1)^2}{h^2},\frac{2\log4}{h}\right\}
\right\rceil.
\end{aligned}
$$

The finite constants are conservative and are not asserted to equal the optimal conversion exponent.

### 18.3 Uniform quantum approximation of all dominated targets

#### Theorem Q1: the operator-dominated interface

For every $n\ge N_0$ and every density matrix $Z$ on the same $n$-copy space satisfying $0\le Z\le2Q_n$ in Löwner order, there is a reference-preserving CPTP map $\Phi_{n,Z}$ with

$$
D_{\mathrm{tr}}\!\left(\Phi_{n,Z}(\rho^{\otimes n}),Z\right)
\le3e^{-cn}.
$$

The constants are independent of $Z$. The map may be chosen to be a two-outcome measurement-preparation channel. If $Z$ is invariant under permutations of the copies, the output can also be made permutation invariant.

#### Proof

**Source test.** Let $A_n$ be the spectral projection onto the positive part of $\rho^{\otimes n}-e^{nv}\Gamma_n$. Put

$$
\alpha_n=\operatorname{Tr}\!\left[\rho^{\otimes n}(I-A_n)\right],
\qquad
\beta_n=\operatorname{Tr}(\Gamma_nA_n).
$$

The Audenaert inequality and the exact Helstrom identity give

$$
\alpha_n+e^{nv}\beta_n
\le
\operatorname{Tr}\!\left[
(\rho^{\otimes n})^s(e^{nv}\Gamma_n)^{1-s}\right]
=e^{-nc_P}.
$$

In particular, $\alpha_n\le e^{-nc_P}$. Independently, positivity of the tested difference gives

$$
e^{nv}\beta_n\le\operatorname{Tr}(\rho^{\otimes n}A_n)\le1,
$$

hence $\beta_n\le e^{-nv} < 1$. This argument allows $\rho$ to be rank deficient. For the present $n$, $\alpha_n < 1$, so $A_n$ is nonzero; since $\Gamma_n$ is positive definite, $\beta_n>0$.

**Target cutoff without dephasing the target.** Let $\mathcal P_n$ be pinching in the spectral eigenspaces of $\Gamma_n$, let $w_n$ be its number of distinct eigenvalues, and put $\overline Q_n=\mathcal P_n(Q_n)$. There are at most $(n+1)^{d-1}$ tensor-product eigenvalue types, so $w_n\le(n+1)^{d-1}$. The pinching inequality is

$$
Q_n\le w_n\overline Q_n.
$$

For completeness, write a vector $x$ as $\sum_jx_j$ over the pinching blocks. Then

$$
\begin{aligned}
\langle x,Q_nx\rangle
&=\left\lVert\sum_jQ_n^{1/2}x_j\right\rVert^2\\
&\le w_n\sum_j\lVert Q_n^{1/2}x_j\rVert^2
=w_n\langle x,\overline Q_nx\rangle.
\end{aligned}
$$

This proves the operator inequality directly.

Since $\overline Q_n$ and $\Gamma_n$ commute, define their joint spectral projection

$$
B_n=\mathbf1\{\overline Q_n\le e^{nu}\Gamma_n\}.
$$

Put

$$
C_n=\Gamma_n^{\frac{1-t}{2t}}Q_n\Gamma_n^{\frac{1-t}{2t}}.
$$

Pinching is an average of $w_n$ unitary conjugations commuting with $\Gamma_n$. Convexity and unitary invariance of the Schatten $t$ norm therefore give

$$
\operatorname{Tr}(\overline Q_n^{\,t}\Gamma_n^{1-t})
=\lVert\mathcal P_n(C_n)\rVert_t^t
\le\lVert C_n\rVert_t^t
=e^{(t-1)nD_t^S(\sigma\Vert\gamma)}.
$$

On the complement of $B_n$, the commuting likelihood ratio exceeds $e^{nu}$. Markov's inequality in that joint eigenbasis yields

$$
\operatorname{Tr}\!\left[\overline Q_n(I-B_n)\right]
\le e^{-nc_Q}.
$$

Because $B_n$ is fixed by $\mathcal P_n$ and $Z\le2Q_n$,

$$
\begin{aligned}
\varepsilon_n
&:=\operatorname{Tr}\!\left[Z(I-B_n)\right]\\
&\le2\operatorname{Tr}\!\left[Q_n(I-B_n)\right]
=2\operatorname{Tr}\!\left[\overline Q_n(I-B_n)\right]\\
&\le2e^{-nc_Q}\le\frac12.
\end{aligned}
$$

Normalize the compression by setting $\tau_n=B_nZB_n/(1-\varepsilon_n)$. We have

$$
\tau_n\le4w_ne^{nu}\Gamma_n.
$$

Indeed, $Z\le2Q_n\le2w_n\overline Q_n$; compression by $B_n$ bounds the latter by $2w_ne^{nu}\Gamma_n$, and normalization costs at most two. The target $Z$ itself was **not** pinched. Thus the argument does not discard its coherence between reference eigenspaces retained by $B_n$.

The normalized compression has trace distance at most $\sqrt{\varepsilon_n}$ from $Z$. To see this without a commutation assumption, purify $Z$, apply $B_n$ to the system of that purification, and normalize. The overlap of the two purifications is $\sqrt{1-\varepsilon_n}$; their pure-state trace distance is $\sqrt{\varepsilon_n}$, and partial trace is contractive.

**Exact reference repair.** Since $\log(n+1)\le\sqrt n$ for $n\ge1$, the stated $N_0$ gives

$$
4w_ne^{-nh}\le4(n+1)^{d-1}e^{-nh}\le1.
$$

Consequently, $\beta_n\tau_n\le\Gamma_n$. Set

$$
\nu_n=\frac{\Gamma_n-\beta_n\tau_n}{1-\beta_n}.
$$

This is a state. Define

$$
\Phi_{n,Z}(X)
=\operatorname{Tr}(A_nX)\tau_n
+\operatorname{Tr}\!\left[(I-A_n)X\right]\nu_n.
$$

The formula is a CPTP measurement-preparation map, and $\Phi_{n,Z}(\Gamma_n)=\Gamma_n$ exactly. Also,

$$
\Phi_{n,Z}(\rho^{\otimes n})
=(1-\alpha_n)\tau_n+\alpha_n\nu_n.
$$

Therefore

$$
\begin{aligned}
D_{\mathrm{tr}}\!\left(\Phi_{n,Z}(\rho^{\otimes n}),Z\right)
&\le\alpha_n+\sqrt{\varepsilon_n}\\
&\le e^{-nc_P}+\sqrt2\,e^{-nc_Q/2}
\le3e^{-nc}.
\end{aligned}
$$

If $Z$ is symmetric, average the output over all tensor-factor permutations. This is another allowed channel because every permutation fixes $\Gamma_n$, and averaging cannot increase its distance to symmetric $Z$. This completes the proof.

### 18.4 A quantum marginal-image ball

Let $K_n$ be any nonempty compact convex set of symmetric states on $(\mathbb C^d)^{\otimes n}$. Assume every symmetric state $Z$ with $0\le Z\le2Q_n$ has an $x\in K_n$ with $D_{\mathrm{tr}}(x,Z)\le\varepsilon$. Let $M_{n,k}$ be partial trace onto the first $k$ coordinates. Work in the real affine space of symmetric trace-one Hermitian matrices on $(\mathbb C^d)^{\otimes k}$.

#### Lemma Q2: the tensor-product covariance estimate

For symmetric Hermitian $F$ on $k$ copies, define

$$
\mu=\operatorname{Tr}(\sigma^{\otimes k}F),
\qquad
a=\lambda_{\max}(F)-\lambda_{\min}(F),
\qquad
U_F=\binom nk^{-1}\sum_{|S|=k}F_S,
$$

where $F_S$ embeds $F$ in $S$ and identities elsewhere. Then

$$
V_{\sigma^{\otimes n}}(U_F)
\ge\frac{V_{\sigma^{\otimes k}}(F)}{\binom nk}
\ge\frac{m^ka^2}{2\binom nk},
$$

where

$$
V_R(H)=\operatorname{Tr}\!\left[
R^{1/2}\bigl(H-\operatorname{Tr}(RH)I\bigr)
R^{1/2}\bigl(H-\operatorname{Tr}(RH)I\bigr)\right].
$$

#### Proof

On one-copy Hermitian matrices use the real inner product

$$
\langle A,B\rangle_\sigma
=\operatorname{Tr}(\sigma^{1/2}A\sigma^{1/2}B).
$$

It is positive definite because $\sigma>0$. Select a real orthonormal basis with first basis vector $I$; the remaining basis vectors have $\operatorname{Tr}(\sigma A)=0$. Tensor products are orthonormal for the corresponding product-state inner product.

Decompose $F$ by the set $J$ of coordinates whose basis vectors are nonidentity. Distinct sets $J$ are orthogonal. Permutation symmetry identifies the component on each size-$j$ subset as a common symmetric kernel $h_j$. The same counting as the finite Hoeffding decomposition gives exactly

$$
\begin{aligned}
V_{\sigma^{\otimes k}}(F)
&=\sum_{j=1}^k\binom kj
\lVert h_j\rVert_{\sigma^{\otimes j}}^2,\\
V_{\sigma^{\otimes n}}(U_F)
&=\sum_{j=1}^k\frac{\binom kj^2}{\binom nj}
\lVert h_j\rVert_{\sigma^{\otimes j}}^2.
\end{aligned}
$$

The identity

$$
\binom nk\binom kj=\binom nj\binom{n-j}{k-j}
$$

shows that the second coefficient divided by the first is at least $1/\binom nk$. This proves the first inequality.

For $H=F-\mu I$, expand the KMS quadratic form in an eigenbasis of $\sigma^{\otimes k}$. Every weight $\sqrt{\lambda_i\lambda_j}$ is at least $m^k$, so

$$
V_{\sigma^{\otimes k}}(F)\ge m^k\operatorname{Tr}H^2.
$$

The two extreme eigenvalues of $F$ imply

$$
\operatorname{Tr}H^2
\ge\bigl(\lambda_{\max}(F)-\mu\bigr)^2
+\bigl(\lambda_{\min}(F)-\mu\bigr)^2
\ge\frac{a^2}{2}.
$$

This proves the second inequality. No commutation of $F$ and $\sigma^{\otimes k}$ is used.

#### Lemma Q3: exact quantum image radius

Set

$$
\lambda_{n,k}=\frac{m^k}{2\binom nk}.
$$

If $\varepsilon\le\lambda_{n,k}/2$, then

$$
\sigma^{\otimes k}+B_{\mathrm{sym,tr}}(b_{n,k})
\subseteq M_{n,k}(K_n),
\qquad
b_{n,k}=\frac{m^k}{4\binom nk}.
$$

Here $B_{\mathrm{sym,tr}}$ is the trace-zero symmetric Hermitian ball measured in one-half trace norm. In particular, every member of the indicated ball is a valid density matrix.

#### Proof

For nonconstant $F$ construct

$$
Z_F=Q_n^{1/2}\left[I+\frac{U_F-\mu I}{a}\right]Q_n^{1/2}.
$$

Since the spectrum of $U_F$ and its mean lie between the spectral extremes of $F$, the bracket lies between zero and $2I$. Thus $Z_F$ is a normalized symmetric state satisfying $0\le Z_F\le2Q_n$. Direct multiplication gives

$$
\operatorname{Tr}(Z_FU_F)
=\mu+\frac{V_{Q_n}(U_F)}a
\ge\mu+\lambda_{n,k}a.
$$

Symmetry identifies $\operatorname{Tr}(Z_FU_F)$ with $\operatorname{Tr}(M_{n,k}(Z_F)F)$. Approximating $Z_F$ by $x_F\in K_n$ loses at most $\varepsilon a$ in this expectation, by trace-distance duality. Thus every support functional of $M_{n,k}(K_n)$ is at least $\mu+(\lambda_{n,k}-\varepsilon)a$.

The dual norm of trace-zero Hermitian perturbations under one-half trace norm is precisely the spectral oscillation $a$. This remains true in the symmetric subspace: average the top and bottom eigenstates of symmetric $F$ over permutations; they remain supported in disjoint extreme eigenspaces and attain the same norm. Finite-dimensional separation now gives the ball inclusion. The ball contains only states because it is contained in the image of states. Positivity also follows independently from $2b_{n,k}\le m^k$.

### 18.5 Same-blocklength quantum reliability comparison

#### Theorem Q4: exact growing quantum marginals

Under the hypotheses of Section 18.2, if $n\ge N_0$, $1\le k\le n$, and

$$
12e^{-cn}\binom nk m^{-k}\le1,
$$

then

$$
\delta_n^Q\le\eta_{n,k}^Q
\le\frac{(1+b_{n,k})\delta_n^Q}{b_{n,k}+\delta_n^Q}
\le\left(1+4\binom nk m^{-k}\right)\delta_n^Q.
$$

One symmetric output satisfies all overlapping subsystem constraints simultaneously. At every $n,k$, without the displayed sufficient condition, $\delta_n^Q=0$ if and only if $\eta_{n,k}^Q=0$.

#### Proof

Let $K_n$ be the symmetric outputs of all reference-preserving channels. It is compact and convex. Any unconstrained optimal output can be symmetrized by postcomposing its channel with permutation averaging; this fixes $\Gamma_n$ and does not increase error to $Q_n$. Therefore $K_n$ contains an output $x$ attaining the original unrestricted optimum $\delta_n^Q$. Theorem Q1 verifies the dominated interface with $\varepsilon=3e^{-cn}$, and the displayed condition is exactly $\varepsilon\le\lambda_{n,k}/2$.

Apply Lemma Q3. Let

$$
e=D_{\mathrm{tr}}(M_{n,k}x,\sigma^{\otimes k})\le\delta_n^Q.
$$

If $e=0$, there is no repair. If $e>0$, choose $y\in K_n$ with marginal

$$
\sigma^{\otimes k}
+\frac{b_{n,k}}e\bigl(\sigma^{\otimes k}-M_{n,k}x\bigr).
$$

The convex combination

$$
x'=\frac{b_{n,k}}{b_{n,k}+e}x
+\frac e{b_{n,k}+e}y
$$

has the exact $k$-copy target marginal, hence by symmetry and partial trace has every smaller overlapping target marginal. With $b=b_{n,k}$ and $\delta=\delta_n^Q$, its distance to $Q_n$ is at most

$$
\frac{b\delta+e}{b+e}
\le\frac{(b+1)\delta}{b+\delta},
$$

because $\delta\le1$ and $e\le\delta$. Mixtures of the preparing channels still preserve $\Gamma_n$. The lower bound follows by inclusion of feasible sets. At zero error, the attaining output is $Q_n$ itself and already has every marginal exact; the converse is immediate.

#### Corollary Q5: sublinear quantum locality costs no $n$-speed exponent

For every sequence $1\le k_n\le n$ with $k_n=o(n)$, the constrained problem is eventually feasible, and the lower and upper limits of

$$
\frac{-\log\eta_{n,k_n}^Q}{n}
\qquad\text{and}\qquad
\frac{-\log\delta_n^Q}{n}
$$

are equal, with $-\log0=+\infty$. There are exact-marginal witnesses with global trace distance $O(e^{-c'n})$ and total correlation $O(ne^{-c'n})$ for every $c' < c$.

Indeed,

$$
\log\binom n{k_n}+k_n\log(1/m)=o(n).
$$

The comparison factor is at most

$$
5\exp\!\left(\log\binom n{k_n}+k_n\log(1/m)\right),
$$

while Q1 with $Z=Q_n$ gives $\delta_n^Q\le3e^{-cn}$. This proves the exponent claim by sandwiching, including zero subsequences. Exact one-body marginals imply

$$
I(\omega_n)=D(\omega_n\Vert\sigma^{\otimes n})
=nH(\sigma)-H(\omega_n).
$$

Let $t_n=D_{\mathrm{tr}}(\omega_n,Q_n)$. Audenaert's sharp entropy continuity theorem [20, Theorem 1], applied in dimension $d^n$ and converted from base-two logarithms to natural logarithms, gives

$$
I(\omega_n)\le nt_n\log d+h_2(t_n),
\qquad
h_2(t)=-t\log t-(1-t)\log(1-t).
$$

This yields the stated decay.

#### Corollary Q6: a positive fraction of exact quantum marginals

Let $\ell=\log(1/m)$. For any $0 < \theta\le1/2$ with

$$
\gamma(\theta)=h_2(\theta)+\theta\ell < c,
$$

set $k_n=\lfloor\theta n\rfloor$. For all sufficiently large $n$,

$$
\eta_{n,k_n}^Q
\le5e^{n\gamma(\theta)}\delta_n^Q
\le15e^{-n[c-\gamma(\theta)]}.
$$

An explicit valid choice is

$$
\theta_0=\min\left\{\frac14,
\frac{c^2}{64(1+\ell)^2}\right\},
$$

for which $\gamma(\theta_0)\le c/4$. A sufficient starting $n$ is

$$
\max\left\{N_0,\left\lceil\frac1\theta\right\rceil,
\left\lceil\frac{\log12}{c-\gamma(\theta)}\right\rceil\right\}.
$$

The proof uses $\binom nk\le e^{nh_2(k/n)}$ and $h_2(\theta)\le2\sqrt\theta$. This is a sufficient fraction with an explicit possible exponent loss. Neither the optimal positive fraction nor exponent equality at a fixed positive fraction is asserted.

### 18.6 A blocklength-independent quantum one-body factor

The $k=1$ estimate in Q4 is polynomial in $n$. As in the original classical result, a separate fixed-dimensional interior argument improves it to a fixed factor for fully noncommuting channels.

Let

$$
D_0=d^2-1,
\qquad
L=\log(2/m)+\log\!\left(1/\lambda_{\min}(\gamma)\right).
$$

Choose any Hilbert–Schmidt orthonormal real basis $F_1,\ldots,F_{D_0}$ of trace-zero Hermitian matrices, and set

$$
\begin{gathered}
a=\min\left\{\frac m2,\frac{G}{2\sqrt d\,L}\right\},
\qquad
\tau_{j,\pm}=\sigma\pm aF_j,\\
r_0=\frac{a}{2\sqrt{D_0}},
\qquad b_0=\frac{r_0}{2}.
\end{gathered}
$$

Each $\tau_{j,\pm}$ is positive definite because $\lVert F_j\rVert_{\mathrm{op}}\le1$. Along its line segment, the derivative of $D(\tau\Vert\gamma)$ is $\operatorname{Tr}[F_j(\log\tau-\log\gamma)]$; its absolute value is at most $\sqrt d\,L$ since every intermediate state has minimum eigenvalue at least $m/2$. Hence

$$
D(\tau_{j,\pm}\Vert\gamma)
\le D(\sigma\Vert\gamma)+\frac G2
< D(\rho\Vert\gamma).
$$

Apply Q1 separately to this finite list of target states. It supplies constants $c_*>0$ and $N_*$ so that every $\tau_{j,\pm}^{\otimes n}$ has a feasible symmetric approximant at distance at most $3e^{-c_*n}$ for all $n\ge N_*$. The convex hull of the $2D_0$ one-body targets contains the trace-distance ball of radius $r_0$ around $\sigma$: for

$$
X=\sum_jx_jF_j,
\qquad\operatorname{Tr}X=0,
\qquad\frac12\lVert X\rVert_1\le r_0,
$$

one has

$$
\sum_j|x_j|
\le\sqrt{D_0}\lVert X\rVert_2
\le\sqrt{D_0}\lVert X\rVert_1
\le a.
$$

For

$$
n\ge\max\left\{N_*,
\left\lceil\frac{\log(6/r_0)}{c_*}\right\rceil\right\},
$$

the feasible approximating marginals displace each vertex by at most $r_0/2$. Support-function separation leaves a ball of radius $b_0$ in the feasible one-body image. The same convex repair therefore proves

$$
\delta_n^Q\le\eta_{n,1}^Q
\le\frac{(1+b_0)\delta_n^Q}{b_0+\delta_n^Q}
\le\left(1+\frac{4\sqrt{D_0}}a\right)\delta_n^Q.
$$

Consequently, the lower and upper limits of the normalized negative logarithms of the errors agree for **every** positive speed tending to infinity in the one-body quantum problem. The constants depend on the fixed triple, not on $n$.

### 18.7 A coherent rational example unified with the joint-moment obstruction

Take

$$
\gamma=\begin{pmatrix}1/5&0\\0&4/5\end{pmatrix},
\qquad
\rho=\lvert1\rangle\langle1\rvert,
\qquad
\sigma=\frac1{20}\begin{pmatrix}9&1\\1&11\end{pmatrix},
$$

where $\lvert1\rangle$ denotes the second standard basis vector. The target is full rank, with eigenvalues $1/2\pm1/(10\sqrt2)$, and does not commute with $\gamma$. The source relative entropy is $D(\rho\Vert\gamma)=\log(5/4)$. Exactly,

$$
D(\sigma\Vert\gamma)
=\log5-\frac{21}{10}\log2+D(\sigma\Vert I/2).
$$

A scalar spectral Jensen bound gives

$$
D(\sigma\Vert I/2)
\le\log\!\left(2\operatorname{Tr}\sigma^2\right)
=\log(51/50).
$$

Hence

$$
G\ge\frac{\log2}{10}-\log(51/50)>0,
$$

where strict positivity follows from the exact integer inequality $51^{10} < 2\cdot50^{10}$. No floating-point entropy calculation is used. Thus Q1–Q6 and the fixed-factor one-body comparison apply to this same triple.

The likelihood-cap matrix is

$$
\gamma^{-1/2}\sigma\gamma^{-1/2}
=\begin{pmatrix}9/4&1/8\\1/8&11/16\end{pmatrix},
$$

with largest eigenvalue

$$
R=\frac{47+\sqrt{641}}{32}\in(9/4,5/2).
$$

Since $\rho\le(5/4)\gamma$, every permitted output satisfies $\omega\le(5/4)^n\Gamma_n$. In this particular example, the converse also holds for every normalized $\omega$ obeying that cap: test the singleton input word $\lvert1\rangle^{\otimes n}$, whose reference probability is $(4/5)^n$, prepare $\omega$ on acceptance, and prepare

$$
\frac{\Gamma_n-(4/5)^n\omega}{1-(4/5)^n}
$$

on rejection. This is a CPTP reference-preserving map and takes $\rho^{\otimes n}$ to $\omega$ exactly.

For $n\ge6$, every **one specified** nonempty region $S$ of size $k=\lfloor n/6\rfloor$ can have its full coherent target density matrix exactly: the witness with $\sigma$ on each tensor factor in $S$ and $\gamma$ on every factor in $S^c$ obeys the cap because

$$
R^k < (5/2)^k\le(5/4)^n.
$$

It is individually feasible for every such $S$. The same law need not work for two different choices of $S$.

A general cap argument nevertheless requires $R^k\le(5/4)^n$ if any single $k$-region target is exact. This provides the necessary upper fraction $\log(5/4)/\log R$; it is not asserted to be the simultaneous-marginal threshold.

For a global error lower bound, use the rank-one projector on the all-first-symbol word. Its target probability is $(9/20)^n$, while the cap limits every allowed output probability to $[(5/4)(1/5)]^n=(1/4)^n$. Thus

$$
\delta_n^Q\ge(9/20)^n-(1/4)^n>0
\qquad\text{for every }n.
$$

The joint-moment construction in Section 19 applies to this same coherent target because it uses the diagonal observable $A=\operatorname{diag}(2,-1/2)$, for which

$$
\operatorname{Tr}(\gamma A)=0,
\qquad\operatorname{Tr}(\gamma A^2)=1,
\qquad\operatorname{Tr}(\sigma A)=\frac58,
\qquad\operatorname{Tr}(\sigma A^2)=\frac{31}{16}.
$$

For $n=1536$, $k=256$ and $m=128$, the one overlap term $j=32$ already gives the exact integer contradiction

$$
\binom{128}{32}\binom{1408}{96}31^{32}2^{2368}>5^{1344}.
$$

This exact inequality is included in the finite certificate of Section 19; it is separate from the analytic quantum attainability proof.

The unified example therefore separates: (i) exact full quantum density matrices on every sublinear region at optimal $n$-speed reliability; (ii) exactness on one arbitrarily specified macroscopic region; (iii) infeasibility of simultaneous exactness on all regions at the chosen positive fraction. Global exact conversion is impossible at every blocklength. The input is energy diagonal and the target coherent; the permitted channels are Gibbs-preserving CPTP maps, not thermal operations or time-translation-covariant maps.

### 18.8 Entropic boundary and limitations

For any exact-one-body output $\omega$, the exact identity

$$
D(\omega\Vert\gamma^{\otimes n})
=nD(\sigma\Vert\gamma)+I(\omega)
$$

and relative-entropy data processing imply $D(\rho\Vert\gamma)\ge D(\sigma\Vert\gamma)$. Therefore a negative gap rules out exact-one-body feasibility at every $n$. At equal relative entropies, exact-one-body feasibility forces $I(\omega)=0$ and hence $\omega=\sigma^{\otimes n}$: no correlated repair can help. This is a boundary consequence of established relative-entropy properties, not a claimed new characterization of exact quantum dichotomy convertibility.

The full-rank target and reference assumptions are essential to the quantitative inner-ball proof presented here. This manuscript does not prove a rank-deficient noncommuting-target extension, an optimal macroscopic locality threshold, the exact reliability exponent at positive locality fraction, efficient implementation, catalyst complexity, or thermal-operation realizability. The parameter $c$ certifies an exponentially small dominated-target approximation; it is not a newly calculated optimal quantum dichotomy exponent. The scope is the precise fixed-resource exact-marginal comparison stated above.

## 19. Collective resource obstructions invisible to every regional type test

### J1. A joint square witness for arbitrary quantum reference states

Let $\gamma$ be a full-rank state on a finite-dimensional space, let $\rho,\sigma$ be states on that space, and let $d\ge0$ satisfy $\rho\le e^d\gamma$ in operator order. Every CPTP map preserving $\Gamma=\gamma^{\otimes n}$ sends $\rho^{\otimes n}$ to a state $\Omega\le e^{nd}\Gamma$. This follows directly from positivity of the map; no commutation hypothesis is used.

Let $A$ be Hermitian with $\operatorname{Tr}(\gamma A)=0$ and $\operatorname{Tr}(\gamma A^2)=1$, and put

\[
a=\operatorname{Tr}(\sigma A),\qquad b=\operatorname{Tr}(\sigma A^2).
\]

For $1\le m\le n/2$ define the Hermitian operator

\[
H_{n,m}=\binom nm^{-1/2}\sum_{|S|=m} A_S,
\qquad A_S=\bigotimes_{i=1}^n B_i,\quad B_i=A\ (i\in S),\ B_i=I\ (i\notin S).
\tag{J1}
\]

If every marginal of $\Omega$ on at most $2m$ systems is exactly the corresponding tensor power of $\sigma$, then necessarily

\[
R_{n,m}(a,b):=\sum_{j=0}^{m}\binom mj\binom{n-m}{m-j}
 b^j a^{2(m-j)}\ \le\ e^{nd}.
\tag{J2}
\]

**Proof.** The operators $A_S$ commute with one another because their local nonidentity factors are the same operator $A$. Each $A_SA_T$ is supported on $S\cup T$, of size at most $2m$. Consequently exact marginals determine its expectation, even if $\sigma$ and $\gamma$ do not commute. At a site in $S\cap T$ the expectation under $\sigma$ is $b$; at a site in the symmetric difference it is $a$. For fixed $S$, the number of $T$ with overlap $j$ is $\binom mj\binom{n-m}{m-j}$, giving

\[
\operatorname{Tr}(\sigma^{\otimes n}H_{n,m}^2)=R_{n,m}(a,b).
\]

Under $\Gamma$ the terms with $S\ne T$ vanish, because some site contributes $\operatorname{Tr}(\gamma A)=0$; the $\binom nm$ diagonal terms each have expectation one. Thus $\operatorname{Tr}(\Gamma H_{n,m}^2)=1$. Since $H_{n,m}^2$ is positive, the output cap and exact marginal identity give

\[
R_{n,m}(a,b)=\operatorname{Tr}(\Omega H_{n,m}^2)\le e^{nd}.
\]

This proves (J2). Positivity of $H_{n,m}^2$, rather than positivity of its coefficients in a regional-type basis, is the source of the joint test. $\square$

When $\gamma$ and $A$ are diagonal, (J1) is a normalized elementary symmetric/Krawtchouk polynomial in independent centered coordinates. Squared orthogonal polynomials and moment-matrix bounds with bounded density are established tools [15,17]; the present result evaluates this particular joint resource witness and its growing-order consequence. It is not a claim to invent the square-moment method.

### J2. Exact exponential rate of this witness

Suppose $a\ne0$ and $b>0$, and let $m_n/n\to t\in(0,1/2]$. With $h(x)=-x\log x-(1-x)\log(1-x)$ and $h(0)=h(1)=0$,

\[
\lim_{n\to\infty}\frac1n\log R_{n,m_n}(a,b)
=\Phi(t;a,b):=\max_{0\le z\le t}
\left\{t h(z/t)+(1-t)h((t-z)/(1-t))
+z\log b+(t-z)\log a^2\right\}.
\tag{J3}
\]

If $a=0$ and $b>0$, the exact value is $R_{n,m}=b^m$ and the rate is $t\log b$. An integer sequence of exact marginal orders $1\le k_n\le n$, with $k_n/n\to\theta>0$, is impossible eventually whenever $\Phi(\theta/2;a,b)>d$: apply J1 with $m_n=\lfloor k_n/2\rfloor$, using the stated separate formula when $a=0$.

**Proof.** Every term in (J2) is nonnegative. The largest term is bounded above by the sum, and the sum is at most $m+1$ times that term. For integers $0\le v\le u$, the uniform type bounds

\[
(u+1)^{-1}e^{u h(v/u)}\le\binom uv\le e^{u h(v/u)}
\]

follow from the binomial theorem at parameter $v/u$ and the fact that $v$ is a binomial mode. The logarithmic errors are $O(\log(n+1))$ uniformly over $j$, including endpoints. Apply these bounds to both binomial coefficients, divide by $n$, and use continuity and approximation of each real $z$ by $j/n$. This gives (J3). If $a=0$, only $j=m$ survives. A positive difference between the limit and $d$ implies the finite contradiction for all sufficiently large $n$. $\square$

For $b>a^2>0$ the maximizer is unique in $(0,t)$, except for endpoint degeneracies not used below. It is the smaller root of

\[
b(t-z)^2=a^2 z(1-2t+z).
\tag{J4}
\]

Indeed differentiation gives $\log\bigl(b(t-z)^2/[a^2z(1-2t+z)]\bigr)$, whose derivative is strictly negative on the interior. Thus (J3) is an explicitly computable scalar expression, not an unresolved optimization over output states. It is a necessary bound, not a characterization of the full feasibility threshold.

### J3. A fixed rational instance that passes all separate type-rate tests

Take binary reference $g(1)=1/5$, target $q(1)=9/20$, and input concentrated on the unmarked symbol. Then $d=\log(5/4)$, and the feasible classical outputs are exactly the probability laws $x\le e^{nd}g^{\otimes n}$. The converse uses the channel that sends the all-unmarked input word to $x$ and every other input word to

\[
\frac{g^{\otimes n}-(4/5)^n x}{1-(4/5)^n}.
\]

For $A=(5X-1)/2$ one has

\[
a=5/8,\quad b=31/16,\quad a^2=25/64.
\tag{J5}
\]

At $\theta=1/6$, the joint witness rate is strictly larger than $d$. To prove this without floating point, put $t=1/12$ and $z=1/48$ in (J3). Direct simplification gives

\[
48\{F(1/12,1/48)-d\}=\log B,
\qquad B=\frac{31\,2^{170}\,11^{44}}{3^6\,41^{41}\,5^{42}}>\frac43>1.
\tag{J6}
\]

Here $F$ is the expression maximized in (J3). The integer inequality in (J6) is independently recomputed by the exact certificate program. Consequently the witness excludes every sequence $k_n/n\to1/6$, while the complete preceding family of individual regional-type rate inequalities permits this proportion.

For clarity, the last comparison uses the previously proved all-type result in Section 17, not merely one selected type. In this instance $D_{\rm bin}(1/2\Vert1/5)=d$ and $g(1)< q(1)< 1/2$. That result proves that all separate regional-type exponent inequalities follow from the all-marked one. At $\theta=1/6$ its strict slack is

\[
\frac12 h(1/3)-h(1/6)-\frac16\log(9/20)
=\frac16\log\frac{15625}{15552}>0.
\tag{J7}
\]

Thus the new witness gives information that no member of that entire separate-type family gives. It does not solve the exact joint threshold. Standard moment methods are inherited; this strict separation between the explicit complete type family and a simultaneous resource obstruction is the new conclusion.

### J4. Finite certificate: every regional type separately attainable, but no joint output

The separation is not only at exponential-rate level. Set

\[
n=1536,\qquad k=256,\qquad m=128.
\tag{J8}
\]

For a word let $S$ be its number of marked coordinates. Under the reference-conditioned input the feasible count laws $u_s$ satisfy

\[
\sum_{s=0}^{n}u_s=1,\qquad 0\le u_s\le c_s:=\binom ns4^{-s}.
\tag{J9}
\]

A count law satisfying (J9) lifts to a feasible word law by choosing each count layer uniformly. Define the averaged regional-type observable

\[
T_j(x)=\binom nk^{-1}\#\{U\subseteq[n]:|U|=k,\ \sum_{i\in U}x_i=j\}.
\]

On count layer $s$ it equals

\[
H_j(s)=\frac{\binom sj\binom{n-s}{k-j}}{\binom nk}
=\binom kj\frac{\binom{n-k}{s-j}}{\binom ns}.
\tag{J10}
\]

The target expectation is $t_j=\binom kj(9/20)^j(11/20)^{k-j}$. For every $j=0,\ldots,k$ there exists a feasible output $x^{(j)}$ with $\mathbb E T_j=t_j$. Nevertheless no feasible output can satisfy all these $k+1$ equalities simultaneously. A fortiori no feasible output has all $k$-site marginals exactly $q^{\otimes k}$.

**Proof of individual attainability.** The ratio $c_{s+1}/c_s=(n-s)/(4(s+1))$ decreases with $s$, so $c_s$ is unimodal. The exact integer inequality

\[
\binom{1536}{765}>4^{765}
\tag{J11}
\]

and $c_0=1$ show $c_s\ge1$ for $0\le s\le765$. Hence every deterministic count layer in this interval is feasible.

For $1\le j\le127$ choose $s=6j$. Put $v=j/k$. Then

\[
\frac{H_j(6j)}{\binom kj v^j(1-v)^{k-j}}
=\frac{\Pr\{\operatorname{Bin}(5k,v)=5j\}}
 {\Pr\{\operatorname{Bin}(6k,v)=6j\}}\ge1.
\tag{J12}
\]

The numerator is the largest point probability of $\operatorname{Bin}(5k,v)$, because $5j$ is a mode. Convolution with an independent $\operatorname{Bin}(k,v)$ cannot increase the largest point probability. This proves (J12). The likelihood at $v=j/k$ is at least its value at $q(1)$, so $H_j(6j)\ge t_j$.

For $128\le j\le256$ choose $s=765$. Set $r_j=H_j(765)/t_j$. Its ratio

\[
r_{j+1}/r_j=\frac{765-j}{516+j}\frac{11}{9}
\tag{J13}
\]

decreases with $j$. Thus $\log r_j$ is concave, and its minimum on this interval is at an endpoint. The two exact integer inequalities

\[
20^{256}\binom{1280}{765-j}
>\binom{1536}{765}\,9^j11^{256-j},
\qquad j=128,256,
\tag{J14}
\]

prove $r_j>1$ throughout the interval. Since $H_j(0)=0$ for all $j\ge1$, mixing the feasible count layer $0$ with the selected layer $s$ using weight $t_j/H_j(s)$ gives $\mathbb E T_j=t_j$ exactly.

For $j=0$, the layer $0$ has $H_0(0)=1$. On layer $765$,

\[
H_0(765)=\prod_{i=0}^{255}\frac{771-i}{1536-i}
\le(771/1536)^{256}< (11/20)^{256}=t_0.
\]

A mixture of layers $0$ and $765$ therefore gives the remaining exact target value.

**Proof of simultaneous impossibility.** In the binary case $H_{n,m}^2$ is a symmetric polynomial of degree at most $2m=k$ in the bits. Every symmetric multilinear polynomial of degree at most $k$ is a linear combination of the factorial-count statistics $\binom S\ell$, $0\le\ell\le k$; this follows by grouping monomials by their degree. Also the $k+1$ functions $H_j(S)$ span this polynomial space: their expectations give the entire $k$-coordinate count distribution, and its factorial moments satisfy

\[
\sum_{j=0}^k\binom j\ell H_j(S)
=\binom k\ell\frac{\binom S\ell}{\binom n\ell},\qquad 0\le\ell\le k,
\]

with all coefficients nonzero on the diagonal. Therefore the $k+1$ simultaneous type expectation identities imply $\mathbb E H_{n,m}^2=R_{n,m}$, even without assuming the output is symmetric.

The following final integer comparison is exact:

\[
4^{1536}\sum_{j=0}^{128}
\binom{128}{j}\binom{1408}{128-j}124^j25^{128-j}
>5^{1536}64^{128}.
\tag{J15}
\]

It is precisely $R_{1536,128}>(5/4)^{1536}$. This contradicts J1. The verifier checks (J6), (J11), both instances of (J14), and (J15) using arbitrary-precision integers, and separately checks all 257 individual tests. No floating-point optimizer, tolerance or numerical linear program is used in the certificate. $\square$

### J5. The same obstruction in a genuinely noncommuting quantum example

Take

\[
\gamma=\begin{pmatrix}1/5&0\\0&4/5\end{pmatrix},\quad
\rho=\begin{pmatrix}0&0\\0&1\end{pmatrix},\quad
\sigma=\frac1{20}\begin{pmatrix}9&1\\1&11\end{pmatrix}.
\tag{J16}
\]

Then $\sigma$ and $\gamma$ do not commute, both are full rank, and $D(\rho\Vert\gamma)=\log(5/4)$. The eigenvalues of $\sigma$ are $1/2\pm1/(10\sqrt2)$. Jensen's inequality gives

\[
D(\sigma\Vert I/2)\le\log(2\operatorname{Tr}\sigma^2)=\log(51/50).
\]

Consequently

\[
D(\sigma\Vert\gamma)
\le\log5-\frac{21}{10}\log2+\log(51/50)
< \log(5/4),
\tag{J17}
\]

where the last inequality is exactly $51^{10}< 2\cdot50^{10}$. Thus the noncommuting attainability theorem applies to every sublinear sequence of exact marginal sizes and to its stated sufficient positive fractions.

The generalized maximum eigenvalue is

\[
L=\|\gamma^{-1/2}\sigma\gamma^{-1/2}\|_\infty
=\frac{47+\sqrt{641}}{32},\qquad \frac94< L< \frac52.
\tag{J18}
\]

For this pure reference eigenstate input, the feasible quantum outputs are exactly states $\Omega\le(5/4)^n\gamma^{\otimes n}$. Necessity is positivity. For sufficiency measure the two-outcome projective test onto the all-unmarked input vector: prepare $\Omega$ on that outcome and

\[
\frac{\gamma^{\otimes n}-(4/5)^n\Omega}{1-(4/5)^n}
\]

otherwise. This is CPTP, preserves $\gamma^{\otimes n}$ and sends $\rho^{\otimes n}$ to $\Omega$.

If $n=6k$ with $k\ge1$, every fixed region $U$ of size $k$ has an individually feasible exact marginal $\sigma^{\otimes k}$: prepare $\Omega_U=\sigma_U^{\otimes k}\otimes\gamma_{U^c}^{\otimes(n-k)}$. Indeed $L^k< (5/2)^k< (5/4)^n$, using $5/2< (5/4)^6$. At $n=1536$ and $k=256$, no single feasible output has all these marginals, by J1 and (J15) applied to $A=\operatorname{diag}(2,-1/2)$. Moreover the diagonal feasible states from J4 separately realize every averaged count-type target of this $\sigma$. Thus both the full single-region tests and the complete separate measured-type family miss the joint contradiction.

Finally every $n\ge1$ has strictly positive unconstrained trace-distance error:

\[
\delta_n^Q\ge(9/20)^n-(1/4)^n>0.
\tag{J19}
\]

Apply the all-marked rank-one measurement to $\sigma^{\otimes n}$ and any output bounded by $(5/4)^n\gamma^{\otimes n}$. This shows that sublinear exact quantum locality and exponentially accurate global conversion coexist with exact global impossibility, whereas a fixed larger proportion has a collective obstruction in the very same fixed noncommuting instance. The result concerns unrestricted reference-preserving CPTP maps; it does not assert an implementation by energy-conserving thermal operations or spatially local dynamics.

### 19.6 Inherited methods and unresolved boundary

The algebra of symmetric product polynomials, squared-polynomial moment tests, bounded-density moment matrices, finite-dimensional positive-map order, method of types and binary moment LPs are credited existing tools. The new closed statements are the explicitly evaluated growing-order resource witness, its exact rate, its strict comparison with the entire earlier regional-type family, the finite individual-versus-joint certificate, and their coexistence with the new noncommuting locality theorem in one instance. No matching achievability at the square-witness threshold, optimality among all positive polynomial witnesses, or exact positive-fraction feasibility threshold is asserted.

## 20. Positioning of the new joint and quantum conclusions

The fully quantum unconstrained entropy-gap criterion, testing construction, and exponentially accurate conversion are established in [13]. Exact catalyst marginals with small correlations already occur in [7,18]. The new statement is exactness of every overlapping growing output region, including coherences, with comparison to the unrestricted optimum at the same blocklength and without an additional input catalyst. The joint obstruction employs the established square-moment methods of [15,17]; the new calculated content is equations (J2)–(J7) and the finite simultaneous-versus-individual theorem J4. The newer finite Bernoulli moment analysis [16] optimizes a single extremal event and has no cap by a different reference distribution in its displayed LP. These distinctions do not establish exhaustive priority. The positive- and negative-fraction bounds leave a gap, and that exact joint threshold remains open.

## References

[1] H. Wilming, **Correlations in typicality and an affirmative solution to the exact catalytic entropy conjecture**, *Quantum* **6**, 858 (2022). DOI: [10.22331/q-2022-11-10-858](https://doi.org/10.22331/q-2022-11-10-858). Inspected preprint: [arXiv:2205.08915v2](https://arxiv.org/abs/2205.08915v2), especially Section 3 and Lemmas 4–6.

[2] M. Horodecki, J. Oppenheim and C. Sparaciari, **Extremal distributions under approximate majorization**, *Journal of Physics A: Mathematical and Theoretical* **51**, 305301 (2018). DOI: [10.1088/1751-8121/aac87c](https://doi.org/10.1088/1751-8121/aac87c). The inspected [arXiv:1706.05264v1](https://arxiv.org/abs/1706.05264v1) is titled *Approximate Majorization*; Proposition 5 uses full $\ell_1$ distance.

[3] S. Rethinasamy and M. M. Wilde, **Relative entropy and catalytic relative majorization**, *Physical Review Research* **2**, 033455 (2020). DOI: [10.1103/PhysRevResearch.2.033455](https://doi.org/10.1103/PhysRevResearch.2.033455).

[4] P. Lipka-Bartosik, H. Wilming and N. H. Y. Ng, **Catalysis in quantum information theory**, *Reviews of Modern Physics* **96**, 025005 (2024). DOI: [10.1103/RevModPhys.96.025005](https://doi.org/10.1103/RevModPhys.96.025005). [arXiv:2306.00798](https://arxiv.org/abs/2306.00798).

[5] P. Lipka-Bartosik and K. Korzekwa, **Finite-size catalysis in quantum resource theories**, *Physical Review A* **111**, 022440 (2025). DOI: [10.1103/PhysRevA.111.022440](https://doi.org/10.1103/PhysRevA.111.022440). Inspected [arXiv:2405.08914v2](https://arxiv.org/abs/2405.08914v2), revised 24 March 2026.

[6] J. Ao, A. Philip and A. Streltsov, **Equivalence of Correlated Catalytic and Marginal Asymptotic Transformations in Quantum Resource Theories**, [arXiv:2611.06573v1](https://arxiv.org/abs/2611.06573v1) (2026), Definitions 3–5, Theorem 2 and Corollary 4.

[7] M. P. Müller, **Correlating Thermal Machines and the Second Law at the Nanoscale**, *Physical Review X* **8**, 041051 (2018). DOI: [10.1103/PhysRevX.8.041051](https://doi.org/10.1103/PhysRevX.8.041051), especially Theorem 3.

[8] P. Boes, N. H. Y. Ng and H. Wilming, **Variance of Relative Surprisal as Single-Shot Quantifier**, *PRX Quantum* **3**, 010325 (2022). DOI: [10.1103/PRXQuantum.3.010325](https://doi.org/10.1103/PRXQuantum.3.010325), especially Result 1, Eq. (3) and Box 3.

[9] R. O'Donnell and Y. Zhao, **On Closeness to k-Wise Uniformity**, *APPROX/RANDOM 2018*, LIPIcs **116**, 54:1–54:19 (2018). DOI: [10.4230/LIPIcs.APPROX-RANDOM.2018.54](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2018.54), Theorem 1 and Section 2.1.

[10] R. Rubinfeld and N. Xie, **Robust characterizations of k-wise independence over product spaces and related testing results**, *Random Structures & Algorithms* **43**(3), 265–312 (2013). DOI: [10.1002/rsa.20423](https://doi.org/10.1002/rsa.20423). Inspected [author manuscript](https://people.csail.mit.edu/ronitt/papers/RX13.pdf), Theorem 1.2 and Section 5.

[11] P. Lipka-Bartosik, C. T. Chubb, J. M. Renes, M. Tomamichel and K. Korzekwa, **Quantum dichotomies and coherent thermodynamics beyond first-order asymptotics**, *PRX Quantum* **5**, 020335 (2024). DOI: [10.1103/PRXQuantum.5.020335](https://doi.org/10.1103/PRXQuantum.5.020335). Inspected [arXiv:2303.05524v3](https://arxiv.org/html/2303.05524v3), especially Theorem 5 and Section III.2.

[12] F. Verhagen, M. Tomamichel and E. Haapasalo, **Matrix Majorization in Large Samples with Varying Support Restrictions**, *IEEE Transactions on Information Theory* **71**(9), 6517–6545 (2025). DOI: [10.1109/TIT.2025.3585062](https://doi.org/10.1109/TIT.2025.3585062). Inspected [arXiv:2407.16581v2](https://arxiv.org/html/2407.16581v2), Theorem 27 and Corollary 28.

[13] F. Buscemi, D. Sutter and M. Tomamichel, **An information-theoretic treatment of quantum dichotomies**, *Quantum* **3**, 209 (2019). DOI: [10.22331/q-2019-12-09-209](https://doi.org/10.22331/q-2019-12-09-209). Inspected full text: [arXiv:1907.08539v4](https://arxiv.org/html/1907.08539v4), Theorem 3.4 and Section 5.

[14] K. M. R. Audenaert et al., **Discriminating States: The Quantum Chernoff Bound**, *Physical Review Letters* **98**, 160501 (2007). DOI: [10.1103/PhysRevLett.98.160501](https://doi.org/10.1103/PhysRevLett.98.160501). [Author manuscript](https://arxiv.org/pdf/quant-ph/0610027), Theorem 1.

[15] R. Peled, A. Yadin and A. Yehudayoff, **The Maximal Probability that k-wise Independent Bits are All 1**, *Random Structures & Algorithms* **38**, 502–525 (2011). DOI: [10.1002/rsa.20329](https://doi.org/10.1002/rsa.20329). [Author manuscript](https://arxiv.org/pdf/0801.0059), especially Appendix A. Squared Krawtchouk polynomials and Christoffel-kernel moment tools are credited prior work.

[16] D. Berend, P. A. Ernst, A. Kontorovich and R. Kumar, **Exact Expressions for the Maximal Probability that all k-wise Independent Bits are 1**, *Journal of Theoretical Probability* **39**, article 58 (2026). DOI: [10.1007/s10959-026-01487-4](https://doi.org/10.1007/s10959-026-01487-4). Official full text, Section 3.2, equations (28)–(29), inspected; the exchangeable factorial-moment LP is inherited.

[17] J. B. Lasserre, **The moment problem with bounded density**, [arXiv:math/0607463v2](https://arxiv.org/pdf/math/0607463) (2007 revision). DOI: [10.48550/arXiv.math/0607463](https://doi.org/10.48550/arXiv.math/0607463). Full text inspected. Bounded-density square-moment inequalities and matrix constraints are inherited, rather than claimed as a new framework.

[18] N. Shiraishi and T. Sagawa, **Quantum Thermodynamics of Correlated-Catalytic State Conversion at Small Scale**, *Physical Review Letters* **126**, 150502 (2021), DOI: [10.1103/PhysRevLett.126.150502](https://doi.org/10.1103/PhysRevLett.126.150502); Erratum, **128**, 089901 (2022), DOI: [10.1103/PhysRevLett.128.089901](https://doi.org/10.1103/PhysRevLett.128.089901). Corrected [author PDF](https://arxiv.org/pdf/2010.11036) and official erratum inspected. The general dichotomy catalyst theorem includes the corrected support condition.

[19] H. Tajima and R. Takagi, **Gibbs-Preserving Operations Requiring Infinite Amount of Quantum Coherence**, *Physical Review Letters* **134**, 170201 (2025). DOI: [10.1103/PhysRevLett.134.170201](https://doi.org/10.1103/PhysRevLett.134.170201). Official abstract and metadata inspected; used only to delimit implementation claims, not as an uninspected theorem-level premise.

[20] K. M. R. Audenaert, **A sharp continuity estimate for the von Neumann entropy**, *Journal of Physics A: Mathematical and Theoretical* **40**, 8127–8136 (2007). DOI: [10.1088/1751-8113/40/28/S18](https://doi.org/10.1088/1751-8113/40/28/S18). Author manuscript, titled *A Sharp Fannes-type Inequality for the von Neumann Entropy*: [arXiv:quant-ph/0610146](https://arxiv.org/pdf/quant-ph/0610146), Theorem 1. The bound is converted from binary to natural logarithms.
