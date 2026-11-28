# Exact local distribution constraints: sharp zero-error coding and Rényi critical geometry

Research manuscript · 27 November 2026

## Abstract

We determine finite-length Rényi entropy and strict zero-error coding optima under exact local distribution constraints on finite-state paths. For every fixed primitive graph and every stationary positive edge flow in a fixed compact interior, a constant-length extension turns every majorization-feasible path law into an exactly decodable stochastic encoding of any finite source. The extension preserves the entire original prefix law and its terminal state, while every new edge position has exactly the prescribed distribution. It uses two return loops whose equality reveals one binary refinement without changing either loop marginal. Consequently majorization feasibility and deterministic zero-error coding differ by a uniformly bounded delay, and the optimal length for \(M\) uniform messages is

\[
m_G(U_M\Vert Q)=\frac{\log M+\frac12\log(1+\sigma^2(Q)\log M)}{h(Q)}+O(1).
\]

The bound is uniform as the information variance tends to zero at the Parry flow. We retain and prove the matching entropy law \(nh(Q)-\frac12\log(1+n\sigma^2(Q))+O(1)\), its one-site specializations, stationary extrema, and finite-state ergodic realizations. A path-valued block lift extends the finite-path law to every strongly connected graph, including periodic graphs. For several closed components, exact Rényi power sums and a matching coding bottleneck formula remain uniform when component weights vanish; deterministic components yield explicit obstructions to unbounded message counts.

We also determine the exact \(n^{-1/2}\)-scale constant for open paths. Its joint endpoint–Gaussian moment problem is recovered with every finite-length edge marginal exact, using a length-independent uniform-density repair bound in terms of the square-sum marginal error. At order infinity the limit reduces to a finite endpoint transport optimization and one scalar inversion. The endpoint and Gaussian costs need not add: a three-state graph has a positive-radius flat critical ellipsoid, whereas a second graph has no plateau and a distinct onset coefficient. The graph, conditional positive-flow bounds, and Rényi order remain fixed; no efficiency bound or full-sequence distribution-preserving security is asserted. Classical alias transport, type counting, Perron theory, entropy-rate principles, and Gaussian moment optimization are credited.

## Overview and dependencies

The operational contribution is Theorem C4.1 and Corollary C4.2 in Section 11: a fixed extension suffices for every admissible prefix and every finite source, not only for a specially chosen entropy optimizer. Theorem C5.1 then gives a matching finite-block optimum across all positive flows in the fixed compact family. Every output edge is constrained separately, and the decoder observes the output alone; private encoder randomness is unrestricted. The result is not inferred from a large entropy value without constructing a decoding partition.

Sections 1–7 give the one-site law, its coding interpretation, and exact Gaussian and finite-binary results. Sections 8–10 give the primitive overlapping-constraint law and stationary consequences; Appendices A–B supply all their construction and converse proofs. Section 11 adds exact-local aggregation and distinguishes the full Markov-output model. Section 12 treats periodic and reducible support. Sections 13–14 present the cyclic critical profile and central endpoint constant, followed by the noncentral joint law in Section 15. The symbol families C, P/D, K, E, and O distinguish the displayed equations and results in Sections 11–15. All logarithms are natural; path length counts edges.

The literature comparison is relative to information theory. Rényi rate suprema [3], distribution-matching prefactors [2,4], majorized alias transport [7], and full-law steganographic coding [14–16] are established predecessors. The claimed advances are the exact local constraints, general prefix-preserving constant delay, uniform matching finite-block bounds, component boundary quantifiers, and joint open-path critical geometry. Reference [12] is compared at theorem level using its official indexed full text; source-version limits remain in the bibliography.

## 1. Problem, results, and relation to earlier work

All logarithms in this manuscript are natural. Write \([k]=\{1,\ldots,k\}\), where \(k\ge2\), and let

\[
\mathcal Q_{k,\delta}=\left\{q\in\mathbb R^k:q_i\ge\delta,
\ \sum_{i=1}^kq_i=1\right\},\qquad 0\lt \delta\le1/k.
\tag{1.1}
\]

For a probability law \(\pi\) on \([k]^n\), its coordinate marginals need not be independent. Define

\[
\Gamma_n(q)=\{\pi:\mathbb P_\pi(Y_j=i)=q_i
\text{ for all }i\in[k],\ j\in[n]\}.
\tag{1.2}
\]

For \(0\lt \alpha\lt \infty\), \(\alpha\ne1\), set

\[
H_\alpha(\pi)=\frac1{1-\alpha}\log\sum_y\pi(y)^\alpha,
\quad H_1(\pi)=-\sum_y\pi(y)\log\pi(y),
\quad H_\infty(\pi)=-\log\max_y\pi(y).
\tag{1.3}
\]

As usual, \(0\log0=0\). The optimization quantities are

\[
H_\alpha^*(n,q)=\max_{\pi\in\Gamma_n(q)}H_\alpha(\pi),
\qquad t_n(q)=\min_{\pi\in\Gamma_n(q)}\max_y\pi(y).
\tag{1.4}
\]

They are attained: the feasible set is a nonempty compact polytope, contains \(q^{\otimes n}\), and the objectives are continuous. In particular \(H_\infty^*=-\log t_n\). For a single-letter target, write

\[
c_i=-\log q_i,\qquad H(q)=\sum_iq_ic_i,
\qquad V(q)=\sum_iq_i\bigl(c_i-H(q)\bigr)^2.
\tag{1.5}
\]

### Theorem 1.1. Uniform exact-marginal entropy law

For every fixed \(k\ge2\), \(0\lt \delta\le1/k\), and \(1\lt \alpha\le\infty\), there is a finite constant \(C_{k,\delta,\alpha}\) such that

\[
\left|H_\alpha^*(n,q)-nH(q)
+\frac12\log\bigl(1+nV(q)\bigr)\right|
\le C_{k,\delta,\alpha}
\tag{1.6}
\]

for every integer \(n\ge1\) and every \(q\in\mathcal Q_{k,\delta}\). Equivalently at order infinity, there are positive finite constants \(A_{k,\delta},B_{k,\delta}\) such that

\[
A_{k,\delta}\sqrt{1+nV(q)}\,e^{-nH(q)}
\le t_n(q)\le
B_{k,\delta}\sqrt{1+nV(q)}\,e^{-nH(q)}.
\tag{1.7}
\]

The same coupling proves the lower entropy bound in (1.6) for every \(\alpha>1\). The converse constant may depend on \(\alpha\). No constant in (1.6) or (1.7) depends on \(q\), \(n\), or the speed at which \(q\) tends to the uniform target.

For fixed nonuniform \(q\), the theorem gives \(H_\alpha^*(n,q)=nH(q)-\tfrac12\log n+O_{q,\alpha}(1)\). At the uniform target \(u=(1/k,\ldots,1/k)\), the exact answer is \(n\log k\) for every positive order, attained by the uniform law on all words. Formula (1.6) covers both situations and intermediate sequences without interchanging two separately nonuniform limits.

The operational model follows [1]. A source \(X\sim P\) is mapped by a stochastic encoder to \(Y^m\), with \(Y_j\sim q\) for every \(j\), and a deterministic decoder satisfies \(f(Y^m)=X\) almost surely. Let \(m^*(P\Vert q)\) be the smallest such length, allowing arbitrary dependence among the output coordinates. There is no condition that the whole output law approach \(q^{\otimes m}\). Write \(U_M\) for a uniform source on \(M\) symbols.

### Theorem 1.2. Uniform zero-error coding law

For every fixed \(k\ge2\) and \(0\lt \delta\le1/k\),

\[
m^*(U_M\Vert q)
=\frac{\log M+\tfrac12\log\bigl(1+V(q)\log M\bigr)}{H(q)}
+O_{k,\delta}(1)
\tag{1.8}
\]

uniformly over all integers \(M\ge2\) and all \(q\in\mathcal Q_{k,\delta}\). For every source law \(P\) supported on at most \(M\) symbols, the right side of (1.8), with a sufficiently large positive constant, is also an upper bound for \(m^*(P\Vert q)\).

In particular, for each fixed nonuniform positive \(q\),

\[
m^*(U_M\Vert q)
=\frac{\log M}{H(q)}+
\frac{\log\log M}{2H(q)}+O_q(1).
\tag{1.9}
\]

Theorem 1.2 concerns exact deterministic recovery from a stochastic encoding. Majorization is an intermediate tool, not a substitute for that recovery requirement.

### 1.1. Existing results and the precise increment

Li, Chen, and Asoodeh [1, Theorem 3 and Corollary 1] establish a source-coding upper remainder of order \((\log M)^{2/3}\) and identify the uniform-source first-order rate. Their Remark 2 gives the corresponding maximum-min-entropy first-order limit. Those proved bounds leave the sharper finite-length and target-uniform problem studied here; we do not attribute an explicit conjecture with the quantifiers of Theorem 1.1 to that paper. We use their Lemma 3 for the exact aggregation step in Section 4.

For one-to-one fixed-length distribution matching, Kramer [2] already proves a half-logarithmic divergence law on general finite alphabets. His large-deviation prefactor explicitly contains the reciprocal standard deviation of self-information. The earlier binary analysis of Schulte and Geiger [4] also contains finite bounds displaying the near-uniform transition scale. These works therefore preclude any claim that the half-logarithm, the variance prefactor, or that scale is new. Their fixed-parameter statements do not provide the all-\((n,q)\) exact-marginal theorem above.

Bunte and Lapidoth [3] characterize maximum Rényi entropy rates for stationary processes under support and cost constraints. Their first-order distinction between orders above and below one is an important precedent; our finite-alphabet, exact-vector-marginal setting requires a bounded remainder uniform through the degenerating variance. We do not claim to subsume their continuous-alphabet or covariance-constrained results.

The maximum Rényi coupling optimization itself has already been defined and studied by Ajjanagadde and Polyanskiy [8, Definitions 4–5]. The opposite minimum-entropy extremum and its algorithmic approximation are studied in [7]. Neither optimization object is claimed as a new definition here.

The Gaussian endpoint in Section 5 has a classical geometric interpretation. Koshevoy and Mosler [5, Definition 1.1 and Section 6, Example 3] define bounded-density mean regions and explicitly compute the Gaussian radius. Thus the inverse-Mills expression at \(\alpha=\infty\) is the established Gaussian zonoid formula. Finite-order density optimization and continuity also belong to the established convex moment framework; see [6]. Their use below is credited as a tool and an application. For the one-site model, the principal contribution is the uniform finite-length theorem with exact coordinate marginals and its coding consequence (1.8). Sections 8–9 extend the finite-length principle to overlapping exact local constraints on primitive graphs and establish the corresponding stationary extrema. Neither part asserts a new general theory of density duality.

## 2. A uniform converse for every feasible coupling

For this section fix \(q\in\mathcal Q_{k,\delta}\), put \(\mu=nH(q)\), \(\sigma^2=V(q)\), and let

\[
S(y)=\sum_{j=1}^nc_{y_j},\qquad
\kappa=\sqrt{1+n\sigma^2}.
\tag{2.1}
\]

Under the reference law \(q^{\otimes n}\), \(S\) is a sum of independent bounded variables. Under every \(\pi\in\Gamma_n(q)\), independence is unnecessary for the identity

\[
\mathbb E_\pi S=\mu.
\tag{2.2}
\]

### Lemma 2.1. Uniform interval concentration

There exists \(K_{k,\delta}\lt \infty\) such that

\[
\sup_{b\in\mathbb R}
\mathbb P_{q^{\otimes n}}\{S\in[b,b+1)\}
\le\frac{K_{k,\delta}}{\kappa}
\tag{2.3}
\]

for all \(n\ge1\) and \(q\in\mathcal Q_{k,\delta}\).

**Proof.** If \(\sigma=0\), then \(\kappa=1\) and the assertion follows from the bound by one. Otherwise let \(X=c_Y-H(q)\), \(Y\sim q\). Since every probability is at least \(\delta\),

\[
\max_i|c_i-H(q)|\le\sigma/\sqrt\delta,
\qquad
\mathbb E|X|^3\le\sigma^3/\sqrt\delta.
\tag{2.4}
\]

The classical Berry–Esseen inequality applied to the independent reference variables bounds the Kolmogorov distance of \((S-\mu)/(\sigma\sqrt n)\) from a standard normal by \(C_{\mathrm{BE}}/\sqrt{\delta n}\). Its normal probability on an interval of length \(1/(\sigma\sqrt n)\) is at most \(1/(\sqrt{2\pi n}\sigma)\). The sum of this quantity and twice the Kolmogorov bound is an upper bound for (2.3), including endpoints by taking one-sided limits. Since \(0\le c_i\le\log(1/\delta)\), \(\sigma\) is uniformly bounded. When \(\sigma\sqrt n\ge1\), the resulting upper bound is at most \(C_{k,\delta}/(\sigma\sqrt n)\). When \(\sigma\sqrt n\lt 1\), use one instead. Both are at most a suitable constant divided by \(\sqrt{1+n\sigma^2}\). This argument does not assume a nonlattice score distribution. ∎

### Lemma 2.2. Hinge counting bound

For every fixed real \(\beta>0\), there is \(K_{k,\delta,\beta}\lt \infty\) such that

\[
\sum_{y\in[k]^n}(\mu+1-S(y))_+^\beta
\le K_{k,\delta,\beta}\frac{e^\mu}{\kappa}.
\tag{2.5}
\]

**Proof.** For each word, \(q^{\otimes n}(y)=e^{-S(y)}\). Therefore the left side equals

\[
e^\mu\mathbb E_{q^{\otimes n}}
\left[e^{S-\mu}(\mu+1-S)_+^\beta\right].
\tag{2.6}
\]

Partition \(\{S\le\mu+1\}\) into the half-open unit intervals
\((\mu-j,\mu+1-j]\), \(j=0,1,\ldots\). On the \(j\)-th interval the bracketed expression is at most \(e^{1-j}(j+1)^\beta\). The same concentration bound as (2.3) holds for this endpoint convention. Summing the convergent series \(\sum_{j\ge0}e^{1-j}(j+1)^\beta\) proves (2.5). The zero of the hinge at \(S=\mu+1\) causes no exception. ∎

### Proposition 2.3. Entropy upper bound

For every fixed \(1\lt \alpha\le\infty\),

\[
H_\alpha^*(n,q)\le\mu-\log\kappa+C_{k,\delta,\alpha}.
\tag{2.7}
\]

**Proof.** Put \(a(y)=(\mu+1-S(y))_+\). By (2.2) and \(x_+\ge x\),

\[
\sum_y\pi(y)a(y)\ge1
\tag{2.8}
\]

for every feasible \(\pi\). If \(\alpha=\infty\), (2.5) with \(\beta=1\) gives
\(1\le\|\pi\|_\infty K e^\mu/\kappa\), hence the lower bound on \(t_n\) in (1.7). For finite \(\alpha>1\), let \(\beta=\alpha/(\alpha-1)\). Hölder's inequality in the counting measure gives

\[
1\le\left(\sum_y\pi(y)^\alpha\right)^{1/\alpha}
\left(\sum_ya(y)^\beta\right)^{1/\beta}.
\tag{2.9}
\]

Using (2.5), raising to the power \(\alpha\), and taking logarithms yields
\(H_\alpha(\pi)\le\mu-\log\kappa+\log K\). This holds for every coupling and proves (2.7). ∎

## 3. Exact marginals from randomized integer types

The converse used one score constraint implied by all the marginal constraints. Achievability must satisfy the whole vector of marginal constraints. The following construction does so before assigning probabilities to words.

Let \(E=\{z\in\mathbb R^k:\sum_i z_i=0\}\), of dimension \(d=k-1\), equipped with its Euclidean volume. Let \(v\) be the orthogonal projection of \(c\) onto \(E\), and put \(L=\|v\|\).

### Lemma 3.1. Variance and projected score

For all \(q\in\mathcal Q_{k,\delta}\),

\[
\delta L^2\le V(q)\le L^2.
\tag{3.1}
\]

**Proof.** Weighted variance is \(\min_a\sum_iq_i(c_i-a)^2\). The lower bound follows by replacing each weight by \(\delta\) and minimizing the unweighted sum. The minimizing unweighted residual is exactly \(v\). For the upper bound, evaluate the weighted sum at \(a=k^{-1}\sum_i c_i\), and use \(q_i\le1\). ∎

Define the centrally symmetric set

\[
A_{n,q}=\{z\in E:\|z\|\le\sqrt n,\ |c\cdot z|\le1\}.
\tag{3.2}
\]

It has positive \(d\)-dimensional volume even when \(L=0\).

### Lemma 3.2. Uniform slab volume

There is a positive constant \(a_k\) such that

\[
\operatorname{vol}_E(A_{n,q})
\ge a_k\frac{n^{d/2}}{\max\{1,L\sqrt n\}}
\ge a_k'\frac{n^{d/2}}{\sqrt{1+nV(q)}}
\tag{3.3}
\]

with \(a_k'>0\) allowed to depend also on \(\delta\).

**Proof.** For \(L=0\), the set is the whole radius-\(\sqrt n\) ball. For \(L>0\), rotate \(E\) so that its first coordinate is in the direction \(v/L\). After scaling by \(\sqrt n\), the set is a unit ball with \(|z_1|\le1/(L\sqrt n)\). If this width is at least one, use the entire ball. Otherwise integrate its cross-sections over \(|z_1|\le\min\{1/(L\sqrt n),1/2\}\). The remaining cross-sectional radius is at least \(\sqrt3/2\), giving a lower volume proportional to \(1/(L\sqrt n)\). For \(d=1\), this is simply the length of an interval, and the same bound holds. The second inequality follows from (3.1) and comparison of \(\max\{1,x\}\) with \(\sqrt{1+x^2}\). ∎

### Lemma 3.3. Unbiased rounding with fixed total

For any vector \(x\in[0,\infty)^k\) with integer total \(n\), there is a random integer vector \(N\) with nonnegative entries such that

\[
\sum_iN_i=n,\qquad \mathbb E N_i=x_i,
\qquad |N_i-x_i|\lt 1\quad\text{for every }i.
\tag{3.4}
\]

**Proof.** Set \(s_0=0\), \(s_j=\sum_{i\le j}x_i\), and let \(U\) be uniform on \([0,1)\). Put

\[
N_j=\lfloor s_j+U\rfloor-\lfloor s_{j-1}+U\rfloor.
\tag{3.5}
\]

Monotonicity of the floor gives nonnegativity; telescoping gives total \(n\). For every real \(s\), \(\mathbb E\lfloor s+U\rfloor=s\), giving the means. The difference between two floor errors, each in \((-1,0]\), has absolute value less than one. ∎

Choose \(n\ge N_0(k,\delta)\) large enough that \(n\delta-\sqrt n\ge0\) and all types constructed below lie in \(\{p_i\ge\delta/2\}\). Let \(Z\) be uniform on \(A_{n,q}\), set \(x=nq+Z\), and apply (3.5), using an independent \(U\). The symmetry of \(A_{n,q}\) gives \(\mathbb EZ=0\). Hence

\[
\mathbb E N=nq,
\qquad \|N-nq\|\le\sqrt n+\sqrt k,
\qquad |c\cdot(N-nq)|\le1+k\log(1/\delta).
\tag{3.6}
\]

The first relation is an exact identity, with no rationality assumption on \(q\).

### Lemma 3.4. Type probabilities and type sizes

For every type \(\nu\) that can occur in this construction,

\[
\mathbb P\{N=\nu\}
\le C_{k,\delta}\kappa\,n^{-d/2},
\qquad
|T_\nu|=\frac{n!}{\prod_i\nu_i!}
\ge b_{k,\delta}e^{nH(q)}n^{-d/2}.
\tag{3.7}
\]

**Proof.** If \(N=\nu\), (3.4) implies that \(Z\) is in the translate of the coordinate box \((-1,1)^k\) centered at \(\nu-nq\). Its intersection with \(E\) has volume at most that of a \(d\)-ball of radius \(\sqrt k\). This is independent of \(n,q,\nu\) and of the rounding variable. Divide by (3.3) to obtain the first bound.

For the second bound put \(p=\nu/n\). Relation (3.6) implies \(\|p-q\|=O_k(n^{-1/2})\), while \(p_i\ge\delta/2\) for the chosen \(N_0\). Taylor's formula for entropy on this compact set, whose Hessian is \(-\operatorname{diag}(1/p_i)\), gives

\[
nH(p)=nH(q)+c\cdot(\nu-nq)+O_{k,\delta}(1).
\tag{3.8}
\]

The linear term is bounded by (3.6); the constant component of the entropy gradient disappears because the coordinates sum to zero. Thus \(nH(p)\ge nH(q)-C_{k,\delta}\). Uniform upper and lower Stirling bounds for the factorials, with \(p_i\ge\delta/2\), imply
\(|T_\nu|\ge b'_{k,\delta}n^{-d/2}e^{nH(p)}\), proving (3.7). All constants here are independent of \(q\), including at \(q=u\). ∎

### Proposition 3.5. A uniformly bounded atom with exact marginals

Conditional on \(N=\nu\), choose \(Y^n\) uniformly from its type class \(T_\nu\). The resulting law \(\pi\) belongs to \(\Gamma_n(q)\) and satisfies

\[
\max_y\pi(y)\le B_{k,\delta}\kappa e^{-nH(q)}
\tag{3.9}
\]

for all \(n\ge1\), after increasing \(B_{k,\delta}\) if necessary.

**Proof.** Given a type, all coordinates are exchangeable and
\(\mathbb P\{Y_j=i\mid N\}=N_i/n\). Taking expectations and using (3.6) proves every required marginal equality. A word of type \(\nu\) has probability \(\mathbb P\{N=\nu\}/|T_\nu|\); (3.7) proves (3.9) for \(n\ge N_0\). For the finitely many remaining lengths, use the independent product law, whose largest atom is at most one. Since \(\kappa\ge1\) and \(e^{nH(q)}\le k^{N_0}\), enlarging \(B\) to at least \(k^{N_0}\) gives (3.9) for those lengths uniformly in \(q\). ∎

**Proof of Theorem 1.1.** Proposition 3.5 gives the upper bound on \(t_n\) in (1.7); Proposition 2.3 gives the lower bound. For finite \(\alpha>1\), the elementary bound \(\sum_y\pi(y)^\alpha\le\|\pi\|_\infty^{\alpha-1}\sum_y\pi(y)\) implies \(H_\alpha(\pi)\ge H_\infty(\pi)\). Apply it to the constructed coupling and combine with (2.7). This proves (1.6) and completes the proof. ∎

## 4. From atom caps to zero-error coding

For finite probability vectors, \(R\preceq P\) means that their decreasingly rearranged cumulative sums satisfy the majorization inequalities, padding by zero as needed. An atom cap \(\max R\le1/M\) implies \(R\preceq U_M\): for a partial sum of length at most \(M\), use the cap; for larger lengths, use total mass one. Also \(U_M\preceq P\) for every law \(P\) supported on at most \(M\) atoms.

Majorization alone does not supply a deterministic map taking \(R\) to \(P\). The following explicitly attributed result closes that gap.

### Lemma 4.1. Existing aggregation repair [1, Lemma 3]

If \(P\) is finite and \(R\in\Gamma_m(q)\) satisfies \(R\preceq P\), then

\[
m^*(P\Vert q)\le m+C(q),\qquad
C(q)=\max\left\{\left\lceil\frac{1}{2(1-\max_iq_i)}\right\rceil,2\right\}.
\tag{4.1}
\]

This is a cited theorem, not a new claim of this manuscript. Its proof in [1] uses the majorized alias construction associated with [7] and couples additional symbols to realize the necessary binary variable. The bound applies to the strict stochastic-encoder, deterministic-decoder model specified in Section 1. For \(q\in\mathcal Q_{k,\delta}\), it gives the uniform bound

\[
C(q)\le C_{k,\delta}^{\mathrm{agg}}
=\max\left\{\left\lceil\frac1{2(k-1)\delta}\right\rceil,2\right\}.
\tag{4.2}
\]

### Lemma 4.2. Uniform inversion of the cap bound

Let \(L=\log M\), \(s=V(q)\), and

\[
T(M,q)=\frac{L+\tfrac12\log(1+sL)}{H(q)}.
\tag{4.3}
\]

There is a finite \(D_{k,\delta}\) such that every source of support at most \(M\) has a code of length at most \(T(M,q)+D_{k,\delta}\), and every uniform-source code has length at least \(T(M,q)-D_{k,\delta}\).

**Proof of the upper bound.** Compactness and nondegeneracy give constants

\[
0\lt h_0\le H(q)\le\log k,\qquad 0\le s\le s_0\lt \infty
\tag{4.4}
\]

depending only on \(k,\delta\). For a constant \(D\ge0\) to be chosen, take

\[
m=\left\lceil\frac{L+\tfrac12\log(1+sL)+D}{H(q)}\right\rceil.
\tag{4.5}
\]

Since \(L\ge\log2\), \(\log(1+sL)\le s_0L\), and (4.4) holds, there is a constant \(a_{k,\delta}\) such that \(m\le a_{k,\delta}(L+D+1)\). Consequently

\[
\frac{1+ms}{1+sL}\le b_{k,\delta}(1+D)
\tag{4.6}
\]

uniformly in \(L,q\): the \(Ls\) term is bounded by its denominator and \(s\le s_0\). The upper atom estimate in (1.7) yields

\[
M t_m(q)
\le B_{k,\delta}e^{-D}
\sqrt{\frac{1+ms}{1+sL}}
\le B_{k,\delta}\sqrt{b_{k,\delta}(1+D)}\,e^{-D}.
\tag{4.7}
\]

Choose a fixed sufficiently large \(D\) so that the last expression is at most one. The cap implies \(R\preceq U_M\preceq P\). Lemma 4.1 gives a code after at most \(C_{k,\delta}^{\mathrm{agg}}\) extra symbols. Equation (4.5), the rounding error, and (4.4) show that this length is at most \(T(M,q)+D'_{k,\delta}\). No constant chosen in this argument depends on \(M\) or on the target.

**Proof of the lower bound.** In a zero-error code for \(U_M\), a word with positive probability belongs to exactly one decoding cell, whose total mass is \(1/M\). Hence every word has probability at most \(1/M\). If the length is \(m\), (1.7) implies

\[
mH(q)\ge L+\tfrac12\log(1+ms)+\log A_{k,\delta}.
\tag{4.8}
\]

Independently, the deterministic decoder and Shannon subadditivity give
\(L=H(X)\le H(Y^m)\le mH(q)\), and therefore \(m\ge L/\log k\). It follows that

\[
1+ms\ge\min\{1,1/\log k\}(1+sL).
\tag{4.9}
\]

Substitute (4.9) in (4.8) and divide by \(H(q)\ge h_0\). The resulting lower bound is \(T(M,q)-D''_{k,\delta}\). ∎

**Proof of Theorem 1.2.** Lemma 4.2 proves (1.8) and the claimed support-size upper bound. For a fixed nonuniform \(q\), \(V(q)>0\), so \(\log(1+V(q)\log M)=\log\log M+O_q(1)\), proving (1.9). At the uniform target, \(V(q)=0\) and (1.8) has a bounded remainder around \(\log M/\log k\). A single-symbol source has length zero and is outside the \(M\ge2\) asymptotic notation only by convention. ∎

## 5. The Gaussian critical window

We identify the limiting entropy loss when the common marginal approaches the uniform distribution at the central limit scale. The limit depends on the displacement through its Euclidean length and changes at Rényi order one. The proof combines Gaussian moment optimization with a finite-dimensional correction that preserves every marginal exactly. All logarithms in this section are natural.

**Theorem 5.1 (Critical-window limit).** Fix an integer \(k\ge2\), let \(u=(1/k,\ldots,1/k)\), and put

\[
V=\left\{x\in\mathbb R^k:\sum_{i=1}^k x_i=0\right\}.
\]

Suppose \(h_n\in V\) and \(h_n\to h\). Set \(q_n=u+h_n/\sqrt n\), which is a probability vector for all sufficiently large \(n\), and \(r=\sqrt k\,\|h\|\). Let \(H_\alpha^*(n,q_n)\) be the largest Rényi entropy among laws on \([k]^n\) having marginal \(q_n\) in every coordinate. For each fixed \(0\lt \alpha\le\infty\),

\[
\lim_{n\to\infty}\bigl(n\log k-H_\alpha^*(n,q_n)\bigr)
=
\begin{cases}
0,&0\lt \alpha\lt 1,\\
r^2/2,&\alpha=1,\\
G_\alpha(r),&1\lt \alpha\le\infty.
\end{cases}
\tag{5.1}
\]

Here \(G_\alpha(0)=0\). For \(1\lt \alpha\lt \infty\) and \(r>0\), write \(p=(\alpha-1)^{-1}\) and

\[
M_s(a)=\int_0^\infty t^s\phi(t-a)\,dt,\qquad s>-1.
\]

For \(s>0\), this is \(\mathbb E(Z+a)_+^s\) with \(Z\sim N(0,1)\). There is a unique \(a\in\mathbb R\) satisfying

\[
r=\frac{M_{p+1}(a)}{M_p(a)}-a,
\qquad
G_\alpha(r)=\frac1{\alpha-1}
\log\frac{M_{p+1}(a)}{M_p(a)^\alpha}.
\tag{5.2}
\]

At infinity order, the unique solution of \(r=\phi(a)/\Phi(a)\) gives

\[
G_\infty(r)=-\log\Phi(a),
\tag{5.3}
\]

where \(\phi\) and \(\Phi\) are the standard normal density and distribution function.

The scalar Gaussian optimization used below is a conventional convex moment problem. Its finite-order optimizer is a truncated power of an affine function. At infinity order, the problem is exactly the reciprocal-zonoid-depth problem; the Gaussian formula (5.3) is the formula in [5, Section 6, Example 3], after a change of parameter. We include the optimization argument to fix the normalization and then prove the passage to the discrete coupling problem.

The order \(\alpha\) is held fixed as \(n\) increases. In particular, the assertion does not interchange the limits \(n\to\infty\) and \(\alpha\to1\). The sequence \(h_n\) may change direction, and no rationality condition is imposed on \(q_n\). Although the limiting optimizer uses only one Gaussian projection, the recovery argument below corrects all \(k-1\) independent mean coordinates. This distinction is necessary for the prescribed vector of marginals.

**Lemma 5.2 (Type reduction and Gaussian reference limit).** Let \(d=k-1\), identify \(V\) with \(\mathbb R^d\) through an orthonormal basis, and under \(U_n=u^{\otimes n}\) define

\[
W_n=\sqrt{\frac{k}{n}}\sum_{j=1}^n(e_{Y_j}-u),
\qquad \mu_n=\mathcal L_{U_n}(W_n),
\qquad m_n=\sqrt k\,h_n.
\tag{5.4}
\]

For \(1\lt \alpha\lt \infty\), the entropy deficit in (5.1) equals

\[
\frac1{\alpha-1}\log
\inf\left\{\int f^\alpha\,d\mu_n:
f\ge0,\ \int f\,d\mu_n=1,\ \int xf(x)\,d\mu_n(x)=m_n\right\}.
\tag{5.5}
\]

At infinity order, replace the expression inside the logarithm by the infimum of \(\|f\|_{L^\infty(\mu_n)}\), and omit the prefactor. Moreover, \(\mu_n\Rightarrow\gamma_d=N(0,I_d)\), and every fixed polynomial moment of \(\mu_n\) is uniformly integrable.

*Proof.* For a coupling \(P\), let \(L=dP/dU_n\). Directly from the entropy definition,

\[
n\log k-H_\alpha(P)=\frac1{\alpha-1}\log\mathbb E_{U_n}L^\alpha,
\]

with the corresponding infinity-order expression \(\log\|L\|_\infty\). Averaging \(L\) over coordinate permutations cannot increase either objective. The resulting density depends only on the type, hence only on \(W_n\), and its mean constraint is \(\mathbb E_PW_n=m_n\).

Conversely, a feasible \(f\) in (5.5) defines the exchangeable law \(dP=f(W_n)dU_n\). If \(\bar q\) is its common marginal, then

\[
\sqrt{kn}(\bar q-u)=\mathbb E_PW_n=m_n,
\]

so \(\bar q=q_n\) in every coordinate. Thus the full vector of marginal constraints, rather than merely its average, is recovered. Finally, \(W_n\) has covariance \(I_V\), and the multivariate central limit theorem applies. Hoeffding bounds for its coordinates give \(\sup_n\Pr(\|W_n\|>t)\le C_k e^{-c_k t^2}\), which implies the asserted uniform integrability. ∎

**Lemma 5.3 (Gaussian moment minimizers).** Let \(m\in\mathbb R^d\), \(r=\|m\|\), and consider nonnegative densities \(g\) relative to \(\gamma_d\) satisfying \(\int g=1\) and \(\int xg(x)=m\). Their minimum Rényi divergence from \(\gamma_d\) is \(G_\alpha(r)\) for \(1\lt \alpha\le\infty\). If \(r>0\) and \(e=m/r\), the minimizers are

\[
g_*(x)=\frac{(e\cdot x+a)_+^p}{M_p(a)}
\quad(1\lt \alpha\lt \infty),
\qquad
g_*(x)=\frac{\mathbf1_{\{e\cdot x>-a\}}}{\Phi(a)}
\quad(\alpha=\infty).
\tag{5.6}
\]

For \(r=0\), the minimizer is \(g_*\equiv1\).

*Proof.* Conditional expectation given \(Z=e\cdot X\) decreases the norm or cap and preserves the scalar mean. Conversely, a function of \(Z\) has zero perpendicular mean. The vector problem therefore reduces to \(\mathbb Eg=1\), \(\mathbb E[Zg]=r\).

Indeed, under the Gaussian reference law the perpendicular component is independent of \(Z\) and has mean zero. Conditional expectation first gives a lower bound by the scalar optimization; lifting a scalar optimizer back to \(\mathbb R^d\) attains that bound. Thus the reduction does not discard any of the prescribed vector constraints.

For finite order, integration by parts gives \(M_{p+1}=aM_p+pM_{p-1}\). Consequently the mean in (5.2) is positive, and its derivative is

\[
p\left(1-\frac{M_{p+1}M_{p-1}}{M_p^2}\right)\lt 0
\]

by strict Cauchy–Schwarz. This mean tends to infinity as \(a\to-\infty\), since the tilted variable exceeds \(-a\), and tends to zero as \(a\to\infty\), by polynomial domination. This proves existence and uniqueness of the parameter.

The identities remain valid when \(p\lt 1\): the exponent \(p-1\) is greater than \(-1\), so the boundary singularity is integrable. One may differentiate the representation \(M_p(a)=\int_0^\infty t^p\phi(t-a)\,dt\) and then integrate by parts. As \(a\to\infty\), the normalized positive-part power converges to one with an integrable polynomial bound, also justifying convergence of its first moment.

Set \(\beta=\alpha/(\alpha-1)=p+1\). The elementary convex-duality inequality

\[
v^\alpha\ge tv-(\alpha-1)\alpha^{-\beta}(t_+)^\beta,
\qquad v\ge0,
\tag{5.7}
\]

applied with \(t(z)=\alpha M_p(a)^{1-\alpha}(z+a)\), gives a lower bound depending only on mass and mean. Equality holds at the first density in (5.6), whose power integral is \(M_{p+1}/M_p^\alpha\).

At infinity order, any feasible density with cap \(C\) satisfies

\[
r+a=\mathbb E[(Z+a)g(Z)]\le C\mathbb E(Z+a)_+.
\]

When \(r=\phi(a)/\Phi(a)\), the last expectation is \((r+a)\Phi(a)\), so \(C\ge1/\Phi(a)\). The second density in (5.6) attains this bound. The ratio \(R(a)=\phi(a)/\Phi(a)\) has derivative \(R'(a)=-R(a)(a+R(a))\lt 0\); here \(a+R(a)\) is the positive conditional mean of \(Z+a\) given \(Z>-a\). The standard Gaussian tail integral, or integration by parts in that integral, gives limits infinity and zero at the two ends of the real line. For zero mean, Jensen's inequality, or the mass constraint for the cap, gives the minimum at \(g\equiv1\). No finite parameter \(a\) is required in that case. ∎

**Lemma 5.4 (Exact correction of the Gaussian density).** Let \(m_n\to m\), let \(\mu_n\) be as in Lemma 5.2, and let \(g_*\) be the appropriate Gaussian optimizer. For all sufficiently large \(n\), there exist nonnegative \(f_n\) with exactly mass one and mean \(m_n\) such that

\[
\int f_n^\alpha d\mu_n\longrightarrow\int g_*^\alpha d\gamma_d
\quad(1\lt \alpha\lt \infty),
\qquad
\limsup_n\|f_n\|_\infty\le\|g_*\|_\infty
\quad(\alpha=\infty).
\tag{5.8}
\]

*Proof.* For finite order, both \(g_*^\alpha\) and \(\|x\|g_*(x)\) have growth at most \(C(1+\|x\|^\beta)\). Lemma 5.2 therefore gives convergence of their integrals, together with

\[
\int(1,x)g_*(x)d\mu_n(x)\longrightarrow(1,m).
\tag{5.9}
\]

At infinity order, the threshold hyperplane has Gaussian measure zero; weak convergence and first-moment uniform integrability again give (5.9). For \(m=0\), simply use \(g_*=1\).

These convergence statements concern the reference measures only. They do not assume convergence of discrete minimizers. For the first-moment integral, truncate to a fixed ball, apply weak convergence there, and then let the radius increase using uniform integrability. The same argument treats the finite-order objective. Possible atoms of \(\mu_n\) on the threshold cause no difficulty, because the discontinuity set is null for the limiting Gaussian law.

Choose \(d+1\) disjoint small balls \(B_0,\ldots,B_d\) with closures inside the region where \(g_*>0\). Their centers may be chosen affinely independent and their radii sufficiently small that their conditional Gaussian means remain affinely independent. Hence

\[
A=\left[\int_{B_j}(1,x)d\gamma_d(x)\right]_{j=0}^d
\]

is invertible. Indeed, dividing each column by its positive Gaussian mass gives columns \((1,\bar x_j)\), where the \(\bar x_j\) are the conditional means. Their affine independence is exactly the rank condition; geometric centers alone would not suffice. Since the boundaries have Gaussian measure zero, the analogous matrices \(A_n\) for \(\mu_n\) converge to \(A\). Define

\[
b_n=(1,m_n)-\int(1,x)g_*d\mu_n,
\qquad c_n=A_n^{-1}b_n\longrightarrow0,
\]

\[
f_n=g_*+\sum_{j=0}^d(c_n)_j\mathbf1_{B_j}.
\tag{5.10}
\]

The mass and all mean coordinates are now exact. The baseline density has a positive lower bound on these balls, so the signed corrections preserve nonnegativity for large \(n\). Moreover,

\[
\|f_n-g_*\|_{L^\alpha(\mu_n)}\le\sum_j|(c_n)_j|=o(1),
\]

which proves the finite-order assertion by Minkowski's inequality. At infinity order the cap increases by at most the same \(o(1)\); preservation of the original cap at every finite \(n\) is not needed. Lemma 5.2 lifts these corrected densities to laws with every marginal exactly \(q_n\). ∎

**Proposition 5.5 (Convergence above order one).** The limit in Theorem 5.1 holds for each fixed \(1\lt \alpha\le\infty\).

*Proof.* Lemma 5.4 supplies the upper limit. For the lower limit, suppose first that \(r>0\), fix \(e=m/r\), and use the Gaussian parameter \(a\). Applying (5.7) to any feasible \(f\) gives

\[
\int f^\alpha d\mu_n
\ge\alpha M_p(a)^{1-\alpha}(e\cdot m_n+a)
-(\alpha-1)M_p(a)^{-\alpha}
\mathbb E(e\cdot W_n+a)_+^\beta.
\tag{5.11}
\]

The right side converges to \(M_{p+1}(a)/M_p(a)^\alpha\). This follows directly from Lemma 5.2 and uses a fixed affine dual function; no convergence of discrete optimizing multipliers is needed. At infinity order, every feasible cap \(C_n\) satisfies

\[
C_n\ge\frac{e\cdot m_n+a}{\mathbb E(e\cdot W_n+a)_+}
\longrightarrow\frac1{\Phi(a)}.
\tag{5.12}
\]

If \(r=0\), Jensen's inequality bounds every power integral below by one, and mass one bounds every cap below by one. Taking logarithms completes the proof. ∎

*Proof of Theorem 5.1.* Proposition 5.5 proves the assertion above order one. At Shannon order, subadditivity and the product law give \(H_1^*(n,q_n)=nH(q_n)\). Taylor expansion at the interior point \(u\) yields

\[
nD(q_n\|u)\longrightarrow\frac{k}{2}\|h\|^2=\frac{r^2}{2}.
\]

For \(0\lt \alpha\lt 1\), choose \(B>2k\sup_n\|h_n\|_\infty\), with \(B>0\). For large \(n\), set

\[
\varepsilon_n=B/\sqrt n,\qquad v_n=u+h_n/B,
\qquad P_n=(1-\varepsilon_n)U_n+\varepsilon_n v_n^{\otimes n}.
\tag{5.13}
\]

Each marginal is exactly \(u+\varepsilon_n h_n/B=q_n\). Its density \(L_n\) relative to \(U_n\) is at least \(1-\varepsilon_n\), while concavity gives \(\mathbb E L_n^\alpha\le1\). Therefore

\[
0\le n\log k-H_\alpha^*(n,q_n)
\le-\frac{\alpha}{1-\alpha}\log(1-\varepsilon_n)\longrightarrow0.
\]

The mixing weight vanishes, while the auxiliary marginal remains at a bounded displacement from \(u\). Their product produces precisely the required displacement of order \(n^{-1/2}\). The lower bound on \(L_n\) controls every fixed order below one without any estimate on the large values of that density. This construction also accommodates changing directions of \(h_n\), and completes all cases. ∎

## 6. An exact finite binary formula and a finite-profile extension

### Theorem 6.1. Binary optimum

Let \(n\ge1\) and \(0\lt q\lt 1/2\) denote the probability of the symbol one. Define

\[
C_j=\binom nj,\quad B_j=\sum_{i=0}^j C_i,
\quad W_j=\sum_{i=0}^j iC_i,
\quad j_* =\min\{j:W_j/B_j\ge nq\}.
\tag{6.1}
\]

Then \(1\le j_*\le n\), \(j_*>nq\), and

\[
t_n(q)=\frac{j_*-nq}{j_*B_{j_*-1}-W_{j_*-1}}.
\tag{6.2}
\]

An optimal law assigns this probability to each word of weight below \(j_*\), assigns \(\theta t_n(q)\) to each word of weight \(j_*\), and assigns zero to all other words, where

\[
\theta=\frac{nq B_{j_*-1}-W_{j_*-1}}
{C_{j_*}(j_*-nq)}\in(0,1].
\tag{6.3}
\]

At \(q=1/2\), \(t_n=2^{-n}\). For \(q>1/2\), replace \(q\) by \(1-q\). At \(q=0\) or \(1\), \(t_n=1\).

**Proof.** Since \(W_0/B_0=0\) and \(W_n/B_n=n/2\), the cutoff exists and is positive. The average of the weights up to a positive \(j\) is strictly below \(j\), so \(j_*>nq\). Minimality gives

\[
W_{j_*-1}\lt nq B_{j_*-1},\qquad W_{j_*}\ge nq B_{j_*}.
\tag{6.4}
\]

These inequalities give \(0\lt \theta\le1\), and the denominator in (6.2) is positive. Direct substitution shows that the proposed masses have total one and total mean weight \(nq\). The law is coordinate-exchangeable, so its individual marginals are all \(q\). Its largest atom is exactly (6.2).

For the converse, every feasible law has mean weight \(nq\), whether or not it is exchangeable. The hinge \(a(y)=(j_*-|y|)_+\) therefore has expectation at least \(j_*-nq\). Summing it over the binary words gives exactly \(j_*B_{j_*-1}-W_{j_*-1}\). Thus every feasible maximum atom is at least (6.2), proving optimality. Complementing every bit handles \(q>1/2\). A uniform distribution on all words is optimal at \(q=1/2\), while at \(q=0,1\) the marginal constraints force a single word. ∎

This finite characterization is the familiar capped-mass threshold structure specialized to the binary coupling. Its role here is to provide an independently checkable finite benchmark, rather than a separate claim of a new optimization principle.

### Theorem 6.2. A fixed finite family of marginal profiles

Fix \(r\ge1\), alphabet sizes \(k_g\ge2\), and strictly positive probability vectors \(q^{(g)}\) for \(1\le g\le r\). Consider groups of lengths \(n_g\ge1\), total \(n=\sum_gn_g\), satisfying \(n_g/n\ge\eta>0\). Each coordinate in group \(g\) must have exactly marginal \(q^{(g)}\), while dependence within and across groups is arbitrary. If at least one \(q^{(g)}\) is nonuniform, then for each fixed \(1\lt \alpha\le\infty\), the maximum entropy is

\[
\sum_g n_gH(q^{(g)})-\frac12\log n+O(1),
\tag{6.5}
\]

where the constant may depend on \(r,(k_g),(q^{(g)}),\eta,\alpha\), but not on the group lengths. If all profiles are uniform, the exact answer is \(\sum_g n_g\log k_g\).

**Proof.** Set \(\mu=\sum_gn_gH(q^{(g)})\). Under the independent product reference, the total score has variance \(s_n^2=\sum_gn_gV(q^{(g)})\). In the nonuniform case, the fixed profiles and positive length fractions give \(s_n^2\asymp n\). The sum of third absolute centered moments is \(O(n)\). The Berry–Esseen inequality for independent, not necessarily identically distributed summands therefore gives a unit-interval concentration bound \(O(n^{-1/2})\). Equations (2.6)–(2.9), now with the sum of group scores, give the upper entropy bound in (6.5) for every feasible law.

For achievability, put \(D=\sum_g(k_g-1)\) and let

\[
F=\left\{(z^{(g)})_g:
\sum_i z_i^{(g)}=0\ \text{for every }g,
\quad\sum_g c^{(g)}\cdot z^{(g)}=0\right\},
\quad c_i^{(g)}=-\log q_i^{(g)}.
\tag{6.6}
\]

At least one profile is nonuniform, so the last constraint is a nonzero linear functional on the product of the group tangent spaces. Thus \(\dim F=D-1\). Take \(Z\) uniform on its radius-\(\sqrt n\) ball, with the zero-dimensional case interpreted as the point mass at zero. For large \(n\), all coordinates of \(n_gq^{(g)}+Z^{(g)}\) are nonnegative because \(n_g\ge\eta n\). Round each group using Lemma 3.3. The resulting integer counts have the exact means \(n_gq^{(g)}\), and their global score differs from \(\mu\) by at most a constant.

The same box-volume argument as in Lemma 3.4 bounds each joint type probability by \(C n^{-(D-1)/2}\). In dimension zero this bound reads simply one. Taylor's formula within each group gives a quadratic error bounded by a constant times
\(\sum_g\|N^{(g)}-n_gq^{(g)}\|^2/n_g=O(1)\). The sum of linear errors is bounded by the score constraint in (6.6) and the fixed rounding errors; it need not be bounded separately in each group. Multiplying the group Stirling estimates consequently gives a product type-class size at least
\(c e^\mu\prod_g n_g^{-(k_g-1)/2}\ge c'e^\mu n^{-D/2}\).

Uniform sampling inside each product type class has all specified marginals and largest atom at most \(C\sqrt n e^{-\mu}\). This gives the lower entropy bound. Finitely many smaller lengths are absorbed in the constant. If all profiles are uniform, the product of their uniform laws is uniform on the full product alphabet and attains its largest possible entropy. ∎

Only one half-logarithm occurs in (6.5), since the construction uses one global score constraint. The number of profiles is fixed and all their proportions have a positive lower bound. This statement does not extend the uniformity of Theorem 1.1 to arbitrary heterogeneous triangular arrays.

## 7. One-site finite verification and scope

The binary formula can be checked without solving a reduced or symmetrized optimization problem. A supplied ordinary Python program constructs the full linear program with one variable for every binary word, an additional cap variable, a normalization constraint, and a separate marginal constraint for each coordinate. It also implements the cutoff formula using exact rational arithmetic and a stable logarithmic variant for large \(n\).

The recorded execution gives the following results.

| Check | Scope | Outcome |
|---|---|---|
| Exact rational feasibility | 191 cases, including uniform and degenerate targets and cutoff equality points | Every mass, mean, coordinate marginal, cap and support check passed |
| Full word-level linear program | 69 cases with \(n\le8\), no imposed exchangeability | All optimal values agreed with (6.2); maximum absolute difference \(1.56\times10^{-14}\) |
| LP equality constraints | Same 69 cases | Maximum residual \(3.27\times10^{-14}\) |
| Logarithmic implementation | 27 comparisons against rational calculations | Maximum logarithmic difference \(8.0\times10^{-14}\) |
| Binary critical window | 54 cases, six offsets, \(n\) up to 25,000 | Consistent with the Gaussian cap limit |
| Fixed-target remainder | 60 cases, six targets, \(n\) up to 25,000 | Bounded behavior on the tested grid |

For example, let \(q_n=1/2-\eta/\sqrt n\). Theorem 5.1 gives

\[
2^n t_n(q_n)\longrightarrow\Phi(a)^{-1},
\qquad \phi(a)/\Phi(a)=2\eta
\tag{7.1}
\]

for \(\eta>0\), with limit one when \(\eta=0\). At \(n=25{,}000\), the relative errors for \(\eta=0.1,0.25,0.5,1,2\) were respectively approximately \(2.07\times10^{-6}\), \(5.23\times10^{-6}\), \(1.42\times10^{-5}\), \(5.85\times10^{-5}\), and \(6.60\times10^{-4}\). These are finite diagnostics, not proofs of a limit or certified bounds for untested parameters. Exact rational checks establish only their stated finite identities. No numerical experiment is used in the proofs of Theorems 1.1, 1.2, 5.1, or 6.2.

The main uniform constants depend on the alphabet size and on a positive lower bound on all target probabilities. No uniform assertion is made as that lower bound tends to zero, as the alphabet grows, or as the Rényi order approaches one. A fixed target with zero probabilities can be reduced to its positive support, but this observation does not give a uniform boundary theorem. On a one-symbol support there is no positive-rate code for more than one message.

The exact critical limit is for a fixed order and a bounded local offset \(h_n\to h\); it is not an expansion uniform in unbounded offsets. Theorem 1.1 provides a separate bounded-error statement across arbitrary target sequences in the compact interior. The coding theorem gives a support-size upper bound for general source laws; it does not identify the second-order optimum for every nonuniform iid source. The construction proves existence and an explicit sampling description, without a polynomial-time encoder or a finite-precision implementation guarantee for arbitrary real marginals.

This manuscript supplies written mathematical proofs and finite reproducibility checks. It has not undergone external peer review and does not include machine-checked formal proofs. Source availability and the precise scope of literature verification are recorded with the bibliography.

## 8. Exact overlapping constraints on finite-state paths

The preceding one-site model permits arbitrary dependence but constrains only individual coordinates. We now impose a full adjacent-pair law at every position, together with hard path restrictions. This also handles any fixed finite memory through an allowed-word graph.

Let \(G=(\mathsf V,\mathsf E)\) be a fixed directed graph with primitive \(0\)-\(1\) adjacency matrix \(A\). Loops are allowed and parallel edges are absent. Fix \(\delta>0\) such that
\[
\mathcal F_{G,\delta}=
\left\{Q\in\mathbb R^{\mathsf E}:
Q_e\ge\delta,\quad\sum_eQ_e=1,\quad
\sum_jQ_{ij}=\sum_jQ_{ji}\ \text{for every }i\right\}
\tag{8.1}
\]
is nonempty. Put
\[
\pi_i=\sum_jQ_{ij},\quad P_{ij}=Q_{ij}/\pi_i,\quad
c_{ij}=-\log P_{ij},\quad h(Q)=\sum_eQ_ec_e.
\tag{8.2}
\]
Coordinates outside \(\mathsf E\) are zero, and logarithms of those coordinates are never used. Let \(\Gamma^G_n(Q)\) consist of all laws on legal paths \(X_0,\ldots,X_n\) whose adjacent-pair law is exactly \(Q\) at each of the \(n\) positions. The whole law need not be Markov, mixing, or stationary. Define
\[
J_{\alpha,n}(Q)=\max_{\nu\in\Gamma^G_n(Q)}H_\alpha(\nu),
\qquad
t^G_n(Q)=\min_{\nu\in\Gamma^G_n(Q)}\|\nu\|_\infty.
\tag{8.3}
\]
These extrema exist: the feasible set is a nonempty compact polytope, since it contains the stationary Markov path law associated with \(Q\).

The relevant variance includes temporal correlations. Under that reference chain, let
\[
\sigma^2(Q)=\lim_{n\to\infty}\frac1n
\operatorname{Var}\!\left(\sum_{t=1}^n c_{X_{t-1}X_t}\right).
\tag{8.4}
\]
Appendix B proves existence of the limit, its uniform geometric control, and its zero set.

### Theorem 8.1. Uniform entropy law under exact local constraints

For every fixed \(G,\delta\) as above and every fixed \(1\lt\alpha\le\infty\),
\[
J_{\alpha,n}(Q)
=nh(Q)-\frac12\log\!\bigl(1+n\sigma^2(Q)\bigr)
+O_{G,\delta,\alpha}(1)
\tag{8.5}
\]
simultaneously for every \(n\ge1\) and \(Q\in\mathcal F_{G,\delta}\). In particular there are positive finite constants \(a_{G,\delta},b_{G,\delta}\) such that
\[
a_{G,\delta}\sqrt{1+n\sigma^2(Q)}e^{-nh(Q)}
\le t^G_n(Q)\le
b_{G,\delta}\sqrt{1+n\sigma^2(Q)}e^{-nh(Q)}.
\tag{8.6}
\]
The same achievable law works for every order above one. For every sufficiently large \(n\), uniformly in \(Q\), it can be chosen cyclic, with \(X_n=X_0\), and invariant under rotations of its first \(n\) coordinates.

The variance is zero exactly at the stationary Parry flow on \(G\), provided that flow is in the stated parameter set. Equivalently, if \(r>0\) is a right Perron vector of \(A\) and \(\rho=\rho(A)\), the zero-variance kernel is
\[
P^*_{ij}=\frac{A_{ij}r_j}{\rho r_i}.
\tag{8.7}
\]
At this target \(h(Q^*)=\log\rho\), and (8.5) has no growing logarithmic penalty. The constants in (8.5) remain uniform along arbitrary sequences approaching this target.

**Proof.** Appendix A, Proposition A.1, constructs the asserted cyclic law and its cap for all sufficiently large lengths. It preserves the entire flow vector by unbiased rounding in the integer circulation lattice, and preserves each position's pair law by rotation symmetry. Its small-length fallback is a stationary Markov path law, so it covers every \(n\ge1\) without claiming short-length cyclic feasibility.

Appendix B, Theorem B.1, proves for every feasible law the upper bound
\(H(\pi)+nh(Q)-\frac12\log(1+n\sigma^2(Q))+C_{G,\delta,\alpha}\).
Since \(H(\pi)\le\log|\mathsf V|\), this is the other side of (8.5). The cap version follows at infinity. The variance characterization and (8.7) are proved in Appendix B.4. For the single-vertex single-loop graph, the only law is deterministic and all entropies, \(h\), and \(\sigma^2\) are zero. \(\square\)

The new constraint is more than an expected total transition count: every adjacent position has the whole specified joint law. Cyclic paths are a device for achievability, not a restriction in the optimization or the converse. In particular, their optimum need not equal the open-path optimum at a finite length.

## 8.1. Relation to established finite-state tools

The cyclic Markov type enumeration and its tree factors are established combinatorics [9]. Appendix A supplies a proof with indexed-word conventions to handle periodic words explicitly. The uniform probability input is a quantitative Berry–Esseen theorem [10]; Appendix B verifies its Banach-algebra contraction hypotheses for the edge chain and removes vertex coboundaries before standardizing. Parry kernels [11] and the Perron formula for the entropy rate of a specified Markov chain [13] are prior results.

Bunte and Lapidoth [3] cover both finite and continuous alphabets and multiple one-site costs. Their stationary-block argument does not directly preserve overlapping pair constraints across block boundaries; their discussion distinguishes such constraints from marginal ones. Section 9 supplies an exact loop-and-bridge construction on a fixed graph, with ergodic finite-state realizations and a quantitative rate bound. Stationarization itself is not a new principle.

Diedolo and Kramer [12, Section II-B and Theorem 1] optimize divergence for invertible fixed-to-fixed maps with uniform codebooks and identify high-target-probability codebooks. Their Theorem 2 transfers iid divergence scaling to invertible transforms of iid innovations. These results establish a half-logarithmic memory-model precedent; they do not supply our every-position exact edge constraints, arbitrary-source prefix-preserving constant delay, or bounds uniform through dynamical-variance degeneracy. This comparison uses the official indexed full text; no claim of first discovering a half-logarithm is made.

### Proposition 8.2. Shannon and below-one finite-path optima

 For every \(n\ge1\),
\[
J_{1,n}(Q)=H(\pi)+nh(Q).
\tag{8.8}
\]
For each fixed \(0\lt \alpha\lt 1\),
\[
J_{\alpha,n}(Q)=n\log\rho+O_{G,\delta,\alpha}(1)
\tag{8.9}
\]
uniformly over \(n\ge1\) and \(Q\in\mathcal F_{G,\delta}\).

**Proof.** The chain rule and conditioning give
\[
H(X_0^n)\le H(X_0)+\sum_{t=1}^n H(X_t\mid X_{t-1})
=H(\pi)+nh(Q).
\]
The stationary Markov law attains this equality.

For the below-one assertion, the number of legal open paths is
\(\mathbf1^T A^n\mathbf1\le C_G\rho^n\), by Perron–Frobenius (or its positive right eigenvector). Every entropy is at most the logarithm of support size, proving the upper bound.

Let \(P^*\) be the Parry kernel and let \(r>0\) be a right Perron vector of \(A\). Its stationary path law obeys
\[
R^*_n(x_0^n)=\pi^*_{x_0}\rho^{-n}\frac{r_{x_n}}{r_{x_0}},
\tag{8.10}
\]
so all positive-order entropies of this law equal \(n\log\rho+O_G(1)\), uniformly in \(n\); one can use its upper atom bound for the lower entropy estimate and the legal-path support bound for the upper estimate. Choose \(\varepsilon=\delta/4\) and let
\[
\widetilde Q=\frac{Q-\varepsilon Q^*}{1-\varepsilon}.
\tag{8.11}
\]
This is a positive normalized stationary flow; its coordinates are at least \((\delta-\varepsilon)/(1-\varepsilon)\ge\delta/2\). The stationary Markov path law \(\widetilde R_n\) associated with \(\widetilde Q\) is feasible at every length. The mixture \(\nu_n=\varepsilon R^*_n+(1-\varepsilon)\widetilde R_n\) has adjacent-pair law exactly \(Q\) at every position. Since \(0\lt \alpha\lt 1\),
\[
\sum_x\nu_n(x)^\alpha\ge\varepsilon^\alpha\sum_xR^*_n(x)^\alpha,
\qquad H_\alpha(\nu_n)\ge H_\alpha(R^*_n)
+\frac{\alpha}{1-\alpha}\log\varepsilon.
\tag{8.12}
\]
This proves the lower bound, uniformly for all lengths. For the single-loop graph all assertions are exact with value zero. \(\square\)

No uniformity in \(\alpha\) as it approaches one is asserted. The jump between the optimal rates \(h(Q)\) and \(\log\rho\) is the familiar high-order versus low-order distinction; this proposition verifies it under overlapping exact local constraints and hard graph support.

## 9. Stationary extrema and ergodic finite-state realizations

For a stationary finite-alphabet process \(Z=(Z_t)_{t\in\mathbb Z}\), write
\[
h_\alpha(Z)=\lim_{N\to\infty}N^{-1}H_\alpha(Z_0^N)
\tag{9.1}
\]
when the limit exists. Let \(\mathcal S_G(Q)\) contain the stationary legal-path processes whose adjacent-pair law is \(Q\). No Markov condition is imposed. Let \(\mathcal E_G(Q)\) be its ergodic subclass.

### Proposition 9.1. Quantitative ergodic realization

 There are \(C=C(G,\delta)\) and \(n_0=n_0(G,\delta)\) such that for every \(n\ge n_0\) and \(Q\in\mathcal F_{G,\delta}\), an ergodic finite-state hidden Markov process \(Z^{(n,Q)}\in\mathcal E_G(Q)\) has Rényi rates for every fixed \(1\lt \alpha\le\infty\), and
\[
h_\alpha(Z^{(n,Q)})\ge h_\infty(Z^{(n,Q)})
\ge
\frac{nh(Q)-\frac12\log(1+n\sigma^2(Q))-C}{n+1}.
\tag{9.2}
\]
The hidden state space can grow rapidly with \(n\); no efficient encoder or polynomial state bound is asserted.

**Construction, stationarity, and exact pair laws.** Take a cyclic \(n\)-edge law \(\nu=\nu_{n,Q}\) from the cyclic construction, with maximal atom
\[
t\le C_0\sqrt{1+n\sigma^2(Q)}e^{-nh(Q)}.
\]
Write \(L=n+1\). A loop is an indexed path \(w=(w_0,\ldots,w_n)\) with \(w_n=w_0\). Let \(\mathcal W_i\) be the loops of positive \(\nu\)-probability rooted at \(i\). The root law is \(\pi\), so every \(\mathcal W_i\) is nonempty. Conditional on the root being \(i\), let \(R_i(w)=\nu(w)/\pi_i\). Then
\[
\max_w R_i(w)\le t/\pi_i\le t/\delta.
\tag{9.3}
\]
Use the finite hidden state space
\[
\mathsf H=\{(w,p):\nu(w)>0,\quad p=0,\ldots,n\},
\]
and emit the vertex \(w_p\) from state \((w,p)\). For \(p\lt n\), move deterministically to \((w,p+1)\). From \((w,n)\), with root \(i=w_0\), move to \((w',0)\), with root \(j=w'_0\), with probability
\[
K\bigl((w,n),(w',0)\bigr)=P_{ij}R_j(w').
\tag{9.3a}
\]
The emitted transition at this last step is the bridge edge \(i\to j\). Thus each frame consists of an \(n\)-edge loop followed by one bridge, and the boundary-root chain has kernel \(P\).

The hidden chain has stationary law
\[
\zeta(w,p)=\frac{\nu(w)}{L}.
\tag{9.3b}
\]
At phases \(p>0\), invariance follows from the unique predecessor phase. At a state \((w',0)\) rooted at \(j\), the incoming mass is
\[
\frac1L\sum_i\sum_{w\in\mathcal W_i}\nu(w)P_{ij}R_j(w')
=\frac{\pi_jR_j(w')}{L}
=\zeta(w',0).
\]
Start the two-sided hidden chain with this stationary law. Its phase is uniform on \(0,\ldots,n\), and the loop has law \(\nu\) conditional on any phase. Every internal loop edge therefore has law \(Q\), while a bridge has law \(\pi_iP_{ij}=Q_{ij}\). The emitted process is stationary with the required exact pair law.

Every hidden state communicates with every other: finish the current loop, follow a positive \(P\)-path of roots, and select the prescribed positive-probability loop at the destination. The hidden chain is irreducible, so its stationary shift is ergodic even though the phase clock can make it periodic. The emitted vertex process, being a factor, is ergodic and is a finite-state hidden Markov process.

**Aligned finite-order power sums.** Conditional on time zero having phase zero, let \(p_b\) be the law of the emitted path through \(b\) complete frames, containing \(bL\) edges. The known frame boundaries make its decomposition into loops \(w_a\) and bridges \(i_a\to i_{a+1}\) unique, including when vertices or loops repeat. Its probability is exactly
\[
\pi_{i_0}\prod_{a=0}^{b-1}R_{i_a}(w_a)P_{i_ai_{a+1}}.
\tag{9.4}
\]
An unobserved loop choice at the final boundary sums to one, so there is no additional terminal factor. The largest atom in (9.4) is at most \((t/\delta)^b\).

For any fixed finite \(\alpha>1\), put
\[
s_i(\alpha)=\sum_{w\in\mathcal W_i}R_i(w)^\alpha,\qquad
B_\alpha(i,j)=s_i(\alpha)P_{ij}^{\alpha}.
\tag{9.5}
\]
Summing the \(\alpha\)-power of (9.4), first over loops and then over boundary roots, gives
\[
Z_{\alpha,b}^{\mathrm{al}}
:=\sum_xp_b(x)^\alpha
=(\pi_i^\alpha)_i^T B_\alpha^b\mathbf1.
\tag{9.5a}
\]
Every \(s_i(\alpha)>0\), so \(B_\alpha\) has the primitive support \(A\). Let \(\Lambda_\alpha=\rho(B_\alpha)>0\). Perron–Frobenius gives constants \(0\lt c_\alpha\le C_\alpha\lt \infty\), for this fixed construction, such that
\[
c_\alpha\Lambda_\alpha^b
\le Z_{\alpha,b}^{\mathrm{al}}
\le C_\alpha\Lambda_\alpha^b
\qquad(b\ge1).
\]
Consequently the aligned entropy rate exists and equals
\[
\lim_{b\to\infty}\frac{H_\alpha(p_b)}{bL}
=\frac{\log\Lambda_\alpha}{(1-\alpha)L}.
\tag{9.5b}
\]

**Aligned maximum atoms.** Set \(m_i=\max_{w\in\mathcal W_i}R_i(w)>0\) and \(W_{ij}=m_iP_{ij}\) on \(E\). Maximizing (9.4) first over loops gives
\[
M_b^{\mathrm{al}}:=\max_xp_b(x)
=\max_{i_0\to\cdots\to i_b}
\pi_{i_0}\prod_{a=0}^{b-1}W_{i_ai_{a+1}}.
\tag{9.5c}
\]
Let
\[
\tau=\max_{C\text{ directed simple cycle}}
\left(\prod_{ij\in C}W_{ij}\right)^{1/|C|}>0,
\]
where a self-loop is a cycle of length one. Every closed walk decomposes into simple cycles, and its weight is at most \(\tau\) raised to its length. Erasing cycles from any walk of length \(b\) leaves a simple path of at most \(|V|-1\) edges. There are finitely many such paths, so their weights divided by the corresponding powers of \(\tau\) are bounded. This proves \(M_b^{\mathrm{al}}\le C_\infty\tau^b\).

Conversely, choose a cycle attaining \(\tau\), start at one of its vertices, repeat it, and finish with a partial traversal to obtain exactly \(b\) edges. The initial stationary mass and the finitely many possible partial-cycle factors are positive. Hence, with constants independent of \(b\),
\[
0\lt c_\infty\tau^b\le M_b^{\mathrm{al}}\le C_\infty\tau^b,
\qquad
\lim_{b\to\infty}\frac{H_\infty(p_b)}{bL}
=-\frac{\log\tau}{L}.
\tag{9.5d}
\]
The bounds hold for every \(b\ge1\), so this is an actual limit.

**Boundary trimming and unknown phase.** If a random variable \(Y\) takes at most \(M\) values, then for every \(1\lt \alpha\le\infty\),
\[
H_\alpha(X)\le H_\alpha(X,Y)
\le H_\alpha(X)+\log M.
\tag{9.5e}
\]
For finite \(\alpha>1\), this follows by summing the fiberwise bounds
\[
M^{1-\alpha}p_X(x)^\alpha
\le\sum_y p_{XY}(x,y)^\alpha
\le p_X(x)^\alpha.
\]
At infinity use
\(\max_{x,y}p_{XY}(x,y)\le\max_xp_X(x)\le M\max_{x,y}p_{XY}(x,y)\).

Let \(q_{p,N}\) be the law of \(Z_0^N\) conditional on the initial phase being \(p\in\{0,\ldots,L-1\}\). For sufficiently large \(N\), trim this window to its first and last frame boundaries. At most \(2L-2\) vertices are removed, leaving \(b\) complete frames with \(bL=N+O(L)\). Their marginal law is exactly \(p_b\): conditional only on phase, the root at the first retained boundary has law \(\pi\), and subsequent loop and bridge choices have the prescribed conditional laws. By (9.5e), the entropy changes by at most \((2L-2)\log|V|\). Thus every phase-conditioned window law has the rate in (9.5b), or in (9.5d) at infinity.

The stationary window law is \(q_N=L^{-1}\sum_{p=0}^{L-1}q_{p,N}\). For finite \(\alpha>1\), put \(Z_{p,N}=\sum_xq_{p,N}(x)^\alpha\). Convexity and superadditivity of \(x\mapsto x^\alpha\) give the explicit bounds
\[
L^{-\alpha}\sum_pZ_{p,N}
\le\sum_xq_N(x)^\alpha
\le L^{-1}\sum_pZ_{p,N}.
\tag{9.5f}
\]
For infinity, with \(M_{p,N}=\max_xq_{p,N}(x)\),
\[
L^{-1}\max_pM_{p,N}
\le\max_xq_N(x)
\le L^{-1}\sum_pM_{p,N}.
\tag{9.5g}
\]
All terms in either finite collection have the same exponential rate. These inequalities prove the existence of the stationary output rates and identify them as
\[
h_\alpha(Z^{(n,Q)})
=\frac{\log\Lambda_\alpha}{(1-\alpha)L}
\quad(1\lt \alpha\lt \infty),
\qquad
h_\infty(Z^{(n,Q)})=-\frac{\log\tau}{L}.
\]
Here \(n\) and \(Q\) are fixed while \(N\to\infty\); the boundary and phase constants may depend on them.

Finally, the maximal-atom bound following (9.4) implies
\[
h_\infty(Z^{(n,Q)})\ge-\frac{\log(t/\delta)}{n+1}.
\]
Substituting the cap bound proves (9.2), with \(C\) chosen at least \(\log(C_0/\delta)\). Rényi monotonicity and the rate existence just established give \(h_\alpha\ge h_\infty\) for the remaining orders. \(\square\)

The bridge is essential: concatenating only loops while fixing their common boundary vertex would generally produce a nonergodic mixture. The single Markov bridge makes the boundary state communicate while preserving the exact pair law at every phase.

## 9.1. The stationary extrema and their attainment

### Theorem 9.2. Stationary extrema and attainment

 For every positive stationary edge flow \(Q\) on a fixed primitive graph and every fixed \(1\lt \alpha\le\infty\),
\[
\sup_{\substack{Z\in\mathcal E_G(Q)\\h_\alpha(Z)\ {\mathrm{exists}}}}
h_\alpha(Z)
=
\sup_{\substack{Z\in\mathcal S_G(Q)\\h_\alpha(Z)\ {\mathrm{exists}}}}
h_\alpha(Z)
=h(Q).
\tag{9.6}
\]
The supremum over stationary processes is attained if and only if \(Q=Q^*\), the Parry edge flow. At that flow the unique attaining stationary law is the Parry Markov law, which is ergodic.

For \(0\lt \alpha\lt 1\),
\[
\sup_{\substack{Z\in\mathcal S_G(Q)\\h_\alpha(Z)\ {\mathrm{exists}}}}
h_\alpha(Z)=\log\rho.
\tag{9.7}
\]
This value is attained by a stationary mixture. No assertion of ergodic attainment or an ergodic supremum is made for this below-one clause. At order one the maximum \(h(Q)\) is attained by the stationary Markov law.

**Proof above one.** Every feasible stationary process has Shannon entropy rate at most \(h(Q)\), by conditioning on the preceding vertex. Rényi monotonicity gives the same upper bound for every existing above-one rate. Proposition 9.1 supplies the lower bound, since \(\log(1+n\sigma^2)/n\to0\). A particular \(Q\) is covered by choosing any fixed positive \(\delta\le\min_eQ_e\).

Suppose some stationary process attains \(h_\alpha=h(Q)\). Its Shannon rate must also equal \(h(Q)\). The decreasing sequence
\[
H(Z_0\mid Z_{-j},\ldots,Z_{-1}),\qquad j=1,2,\ldots
\]
starts at \(h(Q)\) and converges to the Shannon rate. Hence every term equals \(h(Q)\). Equality in conditional-entropy monotonicity forces conditional independence of \(Z_0\) from every finite remote past given \(Z_{-1}\). The process is therefore the stationary Markov chain \(P\).

For a finite order \(\alpha>1\), let \(\lambda_\alpha\) and \(r^{(\alpha)}>0\) be the Perron eigenvalue and right vector of the matrix with entries \(P_{ij}^{\alpha}\) on \(E\). Its Markov Rényi rate is the classical matrix expression [13]
\[
h_\alpha(P)=\frac{\log\lambda_\alpha}{1-\alpha}.
\tag{9.8}
\]
The expression follows directly by summing the \(\alpha\)-powers of path probabilities and applying Perron–Frobenius; it is not a new formula. Define the stochastic kernel
\[
\widehat P_{ij}
=\frac{P_{ij}^{\alpha}r^{(\alpha)}_j}
{\lambda_\alpha r^{(\alpha)}_i}.
\]
Stationarity cancels the logarithmic eigenvector terms, giving
\[
\sum_{ij}Q_{ij}\log\frac{P_{ij}}{\widehat P_{ij}}
=(\alpha-1)h(Q)+\log\lambda_\alpha\ge0.
\tag{9.9}
\]
Equality holds exactly when \(P=\widehat P\), by nonnegativity and the equality condition of relative entropy in each row. In that case \(-\log P_{ij}\) is a constant plus a vertex coboundary. The zero-variance characterization proves that \(P\) is the Parry kernel. Conversely its path probabilities are \(\rho^{-n}\) times uniformly bounded positive endpoint factors, so all its positive-order entropy rates equal \(\log\rho=h(Q^*)\). For the infinity order, a non-Parry chain obeys \(h_\infty(P)\le h_2(P)\lt h(Q)\); thus it cannot attain the bound either.

**Proof below one.** Legal-path support size gives an upper rate \(\log\rho\). Choose \(0\lt \varepsilon\lt \min_eQ_e/2\) and let
\(\widetilde Q=(Q-\varepsilon Q^*)/(1-\varepsilon)\).
It is a positive stationary flow. Mix, once at the process level, the stationary Parry Markov process with weight \(\varepsilon\) and the stationary Markov process associated with \(\widetilde Q\) with weight \(1-\varepsilon\). The resulting stationary process has adjacent-pair law exactly \(Q\). Its finite-path power sums are at least \(\varepsilon^\alpha\) times those of the Parry chain. Therefore its lower Rényi rate is at least \(\log\rho\), while the support upper bound proves that the rate exists and equals \(\log\rho\). The mixture can be nonergodic, as explicitly allowed in (9.7). The order-one assertion follows from the Markov law and the chain-rule upper bound. \(\square\)

## 9.2. Fixed finite-memory constraints and hard symbolic restrictions

Take vertices to be words of length \(r\ge1\) over a fixed finite alphabet, and edges to be allowed words of length \(r+1\), joining their length-\(r\) prefix and suffix. For a fixed primitive allowed-word graph, a positive compatible \((r+1)\)-word distribution \(Q\) is exactly a stationary edge flow. A legal graph path with \(n\) edges is in bijection with a symbol word of length \(n+r\): retain the initial length-\(r\) vertex and append the final symbol at each transition. Thus the finite-path theorem applies with entropy rate
\(H_Q(X_{r+1}\mid X_1^r)\) and the corresponding asymptotic information variance. It enforces the full \((r+1)\)-word law at every starting position, not just expected aggregate frequencies. The same bijection transfers the stationary and ergodic statements.

The graph and \(r\) are fixed. This representation does not assert uniformity for growing memory or varying graphs. The one-site theorem in Section 1 supplies the separate \(r=0\) case. Section 11 proves the exact zero-error coding conversion for overlapping constraints. Section 12 treats periodic graphs and fixed unions of closed components, allowing component weights to vanish while retaining a positive lower bound on each conditional flow.

## 10. Finite-state diagnostics and remaining scope

An independent finite computation uses the full open-path linear program: one probability variable for every legal path, a common atom cap, normalization, and the entire pair-law constraint separately at each position. Neither a Markov property nor cyclic symmetry is imposed on this optimization. Three primitive graphs are tested: the full binary graph, the golden-mean graph, and the sparse ternary graph with adjacency matrix
\[
\begin{pmatrix}1&1&0\\0&1&1\\1&0&0\end{pmatrix}.
\]
Each graph has four rational positive stationary targets, its Parry target, and three mixtures approaching that target, for 24 flows in total.

| Check | Scope | Recorded outcome |
|---|---|---|
| Full open-path cap optimization | 240 linear programs, 24 flows and lengths 1–10 | All feasible; each position has its own pair constraints |
| Cyclic comparison | 192 type-density and 192 full cyclic-path linear programs | Each method has 154 feasible and 38 infeasible instances; feasible objectives agree within \(4.45\times10^{-16}\) |
| Open versus cyclic optimum | The 154 feasible comparisons | 152 cyclic optima exceed the open optimum by more than \(10^{-7}\) |
| Exact cyclic type count | 133 admissible types and 836 legal indexed words, lengths 1–8 | Integer formula and enumeration agree in every case |
| Feasible linear-program residuals | All three optimization families | Equality residual at most \(2.03\times10^{-14}\); primal–dual objective gap at most \(2.23\times10^{-16}\) |
| Poisson variance computation | All 24 target flows | Equation residual at most \(2.23\times10^{-16}\) |

The cyclic comparison is deliberately separate. For example, the full binary Parry target at length eight has open optimum \(1/512\), while the cyclic optimum is \(1/256\). For some short lengths the cyclic constraints are infeasible although the open Markov law remains feasible. Thus the cyclic construction proves a bound, not exact finite-length optimality, and its common large-length threshold is necessary.

A separate exact-arithmetic enumeration checks 710 cyclic types across five graphs, including the single-loop case and a primitive graph without loops. It covers 17,393 indexed words, including 249 periodic words, and verifies the type count, root multiplicities, and position marginals. These are finite checks of the counting conventions in Appendix A.

The golden-mean Parry example in Appendix B.4 has exactly zero asymptotic variance and strictly positive one-edge variance. Direct algebra, rather than numerical rounding to zero, establishes this distinction. The numerical Poisson result is approximately \(2.45\times10^{-33}\), whereas the one-edge variance is approximately \(0.128006\). A separately summed covariance series through lag 4096 agrees with the Poisson computation to \(5.00\times10^{-16}\) on the tested flows; no certified infinite-series tail bound is inferred from that agreement.

The ratio
\[
\frac{t_n^G(Q)}{\sqrt{1+n\sigma^2(Q)}e^{-nh(Q)}}
\]
ranges from approximately 0.326 to 1.515 over the 240 open-path instances. This finite range does not prove a uniform bound or an asymptotic statement. The proofs of Sections 8–9 and Appendices A–B do not use these computations.

The primitive-graph results of Sections 8–9 keep the graph, memory length, positive edge-flow lower bound, and Rényi order fixed. The stationary constructions give existence and actual entropy-rate limits, but no mixing guarantee or polynomial bound on hidden-state complexity. Sections 11–12 give exact zero-error coding and extend the finite-path law to periodic and reducible support. Sections 13–15 determine critical-window constants for cyclic and open paths. The complete results still do not assert uniformity for growing graphs or memory, vanishing positive within-component edge probabilities, or orders approaching one, and do not provide polynomial-time encoders.

## 11. Constant-delay exact-local coding

The uniform entropy estimates of Theorem 8.1 and Appendices A–B are the inputs to a prefix-preserving exact aggregation theorem and matching operational bounds.

### C1. Model and retained input

Let \(G=(V,E)\) be a fixed finite directed graph with primitive zero-one adjacency
matrix, with at least two vertices. Let \(\mathcal F_{G,\delta}\) be the nonempty
compact set of normalized stationary flows \(Q_e\ge\delta>0\) on all allowed
edges. Put \(\pi_i=\sum_jQ_{ij}\), \(P_{ij}=Q_{ij}/\pi_i\),
\(h(Q)=-\sum_eQ_e\log P_e\), and let \(\sigma^2(Q)\) be the stationary Markov
asymptotic variance of this information score.

A legal \(n\)-edge path is \(Y=(Y_0,\ldots,Y_n)\). Its law belongs to
\(\Gamma_n^G(Q)\) when each ordered pair \((Y_{t-1},Y_t)\) has exactly law \(Q\).
Theorem 8.1 and Appendices A–B prove
\[
a\sqrt{1+n\sigma^2(Q)}e^{-nh(Q)}
\le \inf_{\nu\in\Gamma_n^G(Q)}\|\nu\|_\infty
\le b\sqrt{1+n\sigma^2(Q)}e^{-nh(Q)}.                 \tag{C1}
\]
The constants are uniform in \(Q\in\mathcal F_{G,\delta}\) and \(n\ge1\).
For all sufficiently large \(n\), the upper-bound law can be chosen supported
on \(Y_n=Y_0\) and invariant under cyclic rotation. This cyclic exact-feasibility
statement, not merely an unconstrained entropy estimate, is used below.

For a finite source law \(p\), an exact-local zero-error code of length \(n\ge1\)
is a coupling \((X,Z)\), with \(X\sim p\), \(Z\in\Gamma_n^G(Q)\), and a deterministic
map \(d\) such that \(d(Z)=X\) almost surely. Arbitrary private encoder randomness
is allowed; the decoder has no shared random seed. The entire output law is
not required to be the stationary Markov law. Let \(m_G(p\Vert Q)\) be the
smallest such length. Write \(r\preceq p\) for ordinary probability majorization,
with zero padding as necessary.

### C2. A two-coordinate, exactly invisible binary tag

**Lemma C2.1 (Zero-diagonal self-coupling).**
If a finite probability law \(r\) satisfies \(\max_a r_a\le1/2\), there is a
coupling \(K\) of \(r\) with itself such that \(K(a,a)=0\) for every \(a\).

**Proof.** Partition the unit circle into half-open consecutive arcs \(I_a\)
of lengths \(r_a\). For uniform \(U\) on the circle take \(A\) to be the label
of \(U\), and \(A'\) the label of \(U+1/2\) modulo one. Both coordinates have
law \(r\). An arc of length at most one half has zero-measure intersection
with its half-turn translate, including at length exactly one half. Thus
\[
K(a,b)=\operatorname{Leb}\{u\in I_a:u+1/2\pmod1\in I_b\}
\]
has the required marginals and zero diagonal. Zero-mass arcs are simply
omitted. This argument applies to arbitrary real probabilities. \(\square\)

**Lemma C2.2 (Binary tag with two unchanged marginals).**
For every binary random variable \(B\), with any bias or any correlation with
other variables, one can conditionally generate \((A,A')\) so that each
coordinate has law \(r\) even conditional on \(B\), and
\[
B=\mathbf1_{\{A\ne A'\}}\quad\text{almost surely}.                 \tag{C2}
\]
The generation kernel can depend on an additional finite state \(i\), using
a corresponding law \(r_i\) with the same cap condition.

**Proof.** Given \(B=0\), sample the diagonal pair \((A,A)\) with \(A\sim r\).
Given \(B=1\), sample \(K\) from Lemma C2.1. In both cases each marginal is \(r\),
while the two supports are disjoint. Use these kernels conditional on the
specified state and bit, irrespective of any other variables. Deterministic
bits cause no exception. \(\square\)

This preserves the two individual-coordinate distributions, not their joint
distribution. In the path application it preserves each loop distribution,
and hence every edge within each loop. It is not a claim of security against
an observer of the whole two-loop output.

### C3. A bounded supply of rooted loops

**Lemma C3.1 (Uniform diffuse exact loop family).**
There is an integer \(T=T(G,\delta)\) and, for every
\(Q\in\mathcal F_{G,\delta}\), a law \(\lambda_Q\) on \(T\)-edge closed legal
paths such that every edge position has law \(Q\), the root has law \(\pi\),
and the conditional law
\[
r_{Q,i}(w)=\lambda_Q(w)/\pi_i,\qquad w_0=w_T=i,
\]
has maximum atom at most \(1/2\) for every \(i\).

**Proof.** There is at least one branching vertex in a nontrivial primitive
graph: an irreducible graph with every outdegree one is a directed cycle,
which is primitive only when it has one vertex. Therefore \(h(Q)>0\) for
every positive flow under consideration. Continuity and compactness give
\(h(Q)\ge h_0>0\). Also \(\pi_i\ge\delta\) and
\(\sigma^2(Q)\le s_0\lt \infty\), by the uniform variance estimate in Appendix B.
Choose \(T\) above the common cyclic-construction threshold so large that
\[
b\sqrt{1+Ts_0}e^{-Th_0}\le\delta/2.
\]
Use the cyclic upper-bound law in (C1). Its root marginal is \(\pi\), since
the first pair has law \(Q\). Dividing its atom bound by \(\pi_i\ge\delta\)
gives the asserted conditional cap. \(\square\)

The family is an existence construction with a finite alphabet of rooted
loops. It does not assert a polynomial state count, an efficient real-arithmetic
encoder, or constants uniform in a growing graph or a vanishing \(\delta\).

### C4. Prefix-preserving aggregation with constant delay

We use the following established finite majorization fact from Cheuk Ting Li,
“Efficient Approximate Minimum Entropy Coupling of Multiple Probability
Distributions,” IEEE Transactions on Information Theory 67(8), 5259--5268
(2021), DOI 10.1109/TIT.2021.3076986. In the inspected arXiv:2006.07955v2
it is Lemma 10. If \(r\preceq p\), there is a coupling \((X,Y)\) with
laws \(p,r\), respectively, for which \(X\mid Y=y\) has at most two possible
values. Indeed, the cited lower-triangular stochastic transport has at most
one positive off-diagonal entry in each row. Equivalently one can introduce
a binary \(B\) so that \(X=f(Y,B)\). This alias fact is an attributed input,
not a new majorization theorem.

**Theorem C4.1 (Exact-local majorization-to-aggregation).**
For the fixed \(G,\delta\) above, put \(D=2T(G,\delta)\).
For every \(Q\in\mathcal F_{G,\delta}\), every \(n\ge1\), every
\(\nu\in\Gamma_n^G(Q)\), and every finite source law \(p\) satisfying
\(\nu\preceq p\), there is an exact-local zero-error code of length \(n+D\).
Its first \(n\) edges have the entire original law \(\nu\), and its terminal
vertex equals the terminal vertex of that prefix almost surely.

More generally, the same conclusion holds for any given coupling \((X,Y,B)\)
such that \(Y\sim\nu\), \(B\) is binary, and \(X=f(Y,B)\): the construction
preserves the whole joint law of \((X,Y)\).

**Proof.** First obtain the binary-ambiguity coupling by the attributed
majorized alias lemma; for the more general statement it is given.
Condition on \(I=Y_n=i\) and \(B=b\). Apply Lemma C2.2 to the rooted-loop
alphabet with marginal \(r_{Q,i}\), generating loops \(W,W'\) of length \(T\).
For \(b=0\) they are equal; for \(b=1\) they are different. Append the two
loops to \(Y\), omitting their repeated initial vertex in the concatenation.
The resulting \(Z\) is a legal \((n+2T)\)-edge path and ends at \(Y_n\).
The prefix \((X,Y)\) was not modified.

For either loop, for every internal edge index \(t\in\{1,\ldots,T\}\),
and every allowed edge \(e\), its unconditional edge probability is
\[
\begin{aligned}
\Pr\{(W_{t-1},W_t)=e\}
&=\sum_{i,b}\Pr\{I=i,B=b\}\,
       r_{Q,i}\{(w_{t-1},w_t)=e\}\\
&=\sum_i\pi_i r_{Q,i}\{(w_{t-1},w_t)=e\}=Q_e.       \tag{C3}
\end{aligned}
\]
The first equality holds even if \(I,B,Y,X\) are correlated, because each loop
has exactly \(r_{Q,i}\) conditional on \(I=i,B=b\). There is no missing
boundary edge: each loop begins at the terminal vertex of the preceding
piece, and its first edge is one of those in (C3). Prefix edges retain law
\(Q\). Thus all edge positions satisfy the original exact constraint.

The decoder splits \(Z\) at the known positions \(n,n+T,n+2T\), recovers
\(Y,W,W'\), evaluates \(b=\mathbf1_{\{W\ne W'\}}\), and outputs \(f(Y,b)\).
Equation (C2) gives zero error. Finite coupling disintegration defines the
stochastic encoder given \(X=x\) for every positive source probability;
zero-probability source letters may be assigned arbitrary kernels.
No decoder randomness is used. \(\square\)

For the uniform source \(U_M\), the alias input can be removed altogether.
If \(\max_y\nu_y\le1/M\), partition \([0,1)\) consecutively into intervals
of lengths \(\nu_y\) and into \(M\) intervals of length \(1/M\).
A uniform point selects \(Y\) and a uniform message \(X\). Each first interval
meets at most two of the latter intervals up to endpoints of measure zero,
so one bit identifies \(X\) given \(Y\). The preceding proof then applies.

**Corollary C4.2 (All-source equivalence within bounded delay).**
Let \(m_G^{\rm maj}(p\Vert Q)\) be the least \(n\ge1\) for which some
\(\nu\in\Gamma_n^G(Q)\) satisfies \(\nu\preceq p\). Then, for every finite
source law \(p\),
\[
m_G^{\rm maj}(p\Vert Q)\le m_G(p\Vert Q)
\le m_G^{\rm maj}(p\Vert Q)+D.                         \tag{C3a}
\]
Both minima are finite. The constant \(D\) depends only on \(G,\delta\), not
on the source, its smallest probability, its support size, or its entropy.

**Proof.** A deterministic map groups output atoms into source atoms. For
any \(k\), the \(k\) largest output atoms belong to at most \(k\) source
groups, so their total mass is no larger than that of the \(k\) largest
source atoms. This proves the necessary majorization and the first
inequality. Theorem C4.1 proves the second. Finiteness follows by taking
a sufficiently long capped law with cap at most \(1/M\), where \(M\) is
the finite source support size; for \(M=1\) any one-edge feasible law works.
\(\square\)

### C5. The matching operational optimum

**Theorem C5.1 (Uniform finite-block exact-local coding law).**
For every fixed nontrivial primitive \(G\) and every admissible \(\delta>0\),
\[
m_G(U_M\Vert Q)
=\frac{\log M+\frac12\log(1+\sigma^2(Q)\log M)}{h(Q)}
  +O_{G,\delta}(1)                                      \tag{C4}
\]
uniformly over integers \(M\ge2\) and flows \(Q\in\mathcal F_{G,\delta}\).
Every source \(p\) supported on at most \(M\) letters satisfies the upper
bound in (C4), with the same uniform additive constant.

**Proof: upper bound.** Write \(L=\log M\), \(s=\sigma^2(Q)\), and choose
\[
n=\left\lceil
 \frac{L+\frac12\log(1+sL)+A}{h(Q)}
\right\rceil .
\]
Since \(h(Q)\ge h_0>0\), \(s\le s_0\), and \(L\ge\log2\), there are constants
\(c_1,c_2\) depending only on \(G,\delta\) such that
\[
n\le c_1(L+A+1),\qquad
\frac{1+ns}{1+sL}\le c_2(1+A).
\]
By the upper bound in (C1), a feasible \(\nu\) exists with
\[
M\|\nu\|_\infty
\le b e^{-A}\sqrt{\frac{1+ns}{1+sL}}
\le b\sqrt{c_2(1+A)}e^{-A}.
\]
Fix \(A\) large enough that the right side is at most one. Then
\(\nu\preceq U_M\preceq p\) for every source with support size at most \(M\).
Theorem C4.1 adds only \(D\) edges. Ceiling and \(A/h(Q)\) are uniformly
bounded, proving the upper statement.

**Proof: lower bound.** In a zero-error code for \(U_M\), each output path
belongs to one deterministic decoding cell of total probability \(1/M\).
Consequently its atom is at most \(1/M\). For any feasible length \(n\),
(C1) implies
\[
nh(Q)\ge L+\tfrac12\log(1+ns)+\log a.                 \tag{C5}
\]
Independently, deterministic decoding and the Shannon chain rule give
\[
L\le H(Z_0^n)\le H(\pi)+nh(Q)\le\log|V|+n\log|V|.
\]
It follows that
\[
1+sL\le 1+s_0\log|V|+ns\log|V|\le C_G(1+ns)
\]
for a positive constant depending only on \(G,\delta\). Insert this inequality
in (C5), then divide by \(h(Q)\ge h_0\), to obtain the lower side of (C4).
\(\square\)

For every fixed non-Parry target,
\[
m_G(U_M\Vert Q)=\frac{\log M}{h(Q)}
 +\frac{\log\log M}{2h(Q)}+O_{G,Q}(1).
\]
At the Parry target the logarithmic penalty vanishes. The uniform statement
(C4) includes arbitrary target sequences approaching it. These are coding
statements with a deterministic exact decoder, not merely entropy identities.

**Corollary C5.2 (Fixed-length message capacity).**
Let \(K_n(Q)\) be the largest integer \(M\) for which the exact-local
uniform-message code exists at length \(n\ge1\). Then
\[
\log K_n(Q)
=nh(Q)-\tfrac12\log(1+n\sigma^2(Q))+O_{G,\delta}(1).    \tag{C6}
\]

**Proof.** The upper bound follows from the atom-cap converse. For
\(n>D\) apply Theorem C4.1 to a near-optimal cap law on \(n-D\) edges and
\(M=\lfloor1/\|\nu\|_\infty\rfloor\). For all sufficiently large \(n\),
uniformly in \(Q\), this floor loses at most \(\log2\), since the reciprocal
cap tends to infinity uniformly. The fixed shift changes \(nh(Q)\) by a
bounded quantity and changes \(\log(1+ns)\) by a bounded quantity.
The finitely many smaller lengths have uniform bounded discrepancies and
admit the one-message code. If padding is needed, append one ordinary
\(P\)-transition at a time; the last-vertex law is \(\pi\), so every appended
edge has law \(Q\), and the original prefix decoder still works. \(\square\)

### C6. Why exact local constraints differ operationally from a full Markov law

Let \(R_{Q,n}\) be the stationary Markov path law with transition \(P\).
Define the minimum directed-cycle information average
\[
\beta(Q)=\min_{C\ {\rm directed\ simple\ cycle}}
          \frac1{|C|}\sum_{e\in C}-\log P_e.            \tag{C7}
\]
Self-loops are included as cycles.

**Proposition C6.1 (Full-law obstruction and its strictness).**
Uniformly for \(Q\in\mathcal F_{G,\delta}\),
\[
H_\infty(R_{Q,n})=n\beta(Q)+O_{G,\delta}(1).            \tag{C8}
\]
Any fixed-length zero-error uniform-message code with no shared randomness,
whose message is a deterministic function of the output alone and whose
entire output law is exactly this stationary Markov law, must satisfy
\(\log M\le n\beta(Q)+O_{G,\delta}(1)\).
Moreover \(h(Q)\ge\beta(Q)\), with equality exactly at the Parry flow.
There are constants \(0\lt c\le C\lt \infty\), depending only on \(G,\delta\), such that
\[
c\,\sigma(Q)\le h(Q)-\beta(Q)\le C\,\sigma(Q).           \tag{C9}
\]

**Proof of (C8).** For a path \(x_0^n\), its negative log probability is
\(-\log\pi_{x_0}+\sum_{t=1}^n c_{x_{t-1}x_t}\), where \(c_e=-\log P_e\).
Erase directed simple cycles from a minimizing walk. At most \(|V|-1\) edges
remain. Each erased cycle has average cost at least \(\beta(Q)\), and all
edge and initial costs are uniformly bounded on the compact positive-flow
set. This bounds the minimum cost below by \(n\beta-O_{G,\delta}(1)\).
Repeating a minimizing simple cycle, with an arbitrary initial vertex on it
and its final partial traversal, bounds the minimum above by
\(n\beta+O_{G,\delta}(1)\). The source-atom argument in Theorem C5.1 gives
the necessary coding bound. No achievability claim for this fully prescribed
Markov output law is made.

**Proof of (C9) and strictness.** Let
\[
\mathcal T=\{z\in\mathbb R^E:\ \sum_ez_e=0,\quad
             {\rm out}_i(z)={\rm in}_i(z)\text{ for all }i\},
\]
and let \(v\) be the Euclidean projection of the score vector \(c\) onto
\(\mathcal T\). Every normalized nonnegative stationary flow is a convex
combination of normalized directed-cycle flows. Indeed, repeatedly subtract
the minimum edge mass around a positive directed cycle; at least one edge
vanishes at each subtraction, and positive conserved flow always contains
such a cycle. Recording the subtracted cycle lengths gives weights summing
to the original total flow mass. Hence \(\beta(Q)\) is the minimum of
\(q\cdot c\) over that flow polytope.

Differences of two normalized stationary flows belong to \(\mathcal T\).
If \(v\ne0\), the vector \(Q-\delta v/\|v\|_2\) is a nonnegative normalized
stationary flow: its total and divergence are unchanged, and each coordinate
decreases by at most \(\delta\). It follows that
\[
\delta\|v\|_2\le h(Q)-\beta(Q)
\le \sqrt2\,\|v\|_2,                                  \tag{C10}
\]
where the upper bound uses the Euclidean diameter \(\sqrt2\) of the
probability simplex. For \(v=0\), the difference is zero. Appendix B.3 proves
\(\delta\|v\|_2^2\le\sigma^2(Q)\le C_0\|v\|_2^2\);
combining this with (C10) gives (C9). Finally, that appendix proves that
\(\sigma^2(Q)=0\) precisely for the Parry flow. \(\square\)

The operational gain is therefore explicit. Preserving only the specified
local distributions permits the sharp fixed-message rate \(h(Q)\), whereas
preserving the entire stationary Markov law imposes an upper rate
\(\beta(Q)\lt h(Q)\) away from the Parry flow. This comparison does not assert
that variable-payload or expected-rate steganographic constructions are
subject to the same fixed-message requirement.

### C7. Scope and source positioning

The exact-local entropy theorem, cyclic feasibility, and variance
geometry are retained inputs. Li's finite majorized alias lemma is explicitly
credited. The new mechanism is a pair of rooted loops with a recoverable
binary equality tag: it preserves an arbitrary admissible prefix and every
new edge distribution while using a fixed number of additional edges.
This turns an entropy existence theorem into the matching, uniform,
fixed-length zero-error coding laws (C4) and (C6).

Ryabko and Ryabko, “Constructing Perfect Steganographic Systems,” Information
and Computation 209(9), 1223--1230 (2011), DOI 10.1016/j.ic.2011.06.004, already
give exact full-law preservation for fixed-order Markov cover sources and
an expected-payload rate approaching Shannon entropy. Their payload per
block is variable; the fixed-\(M\), deterministic-blocklength optimization
here is different. Schroeder de Witt et al., “Perfectly Secure Steganography
Using Minimum Entropy Coupling,” ICLR 2023, establish the coupling/MEC
viewpoint for full-law steganography. Neither that viewpoint nor Markov
steganography as a subject is claimed new here. Our two-loop joint law is
deliberately message-dependent and is constrained only locally.

No efficiency bound, full-sequence stealth, vanishing-\(\delta\) uniformity,
growing-memory uniformity, or second-order theorem for every nonuniform iid
source is claimed. The trivial single-loop graph has no positive-rate
uniform-message code and is excluded explicitly.

Wang and Moulin [14] give a capacity and error-exponent theory for perfectly secure steganography, using shared random permutations and asymptotically vanishing error. Here the decoder has no shared random seed, the message count and block length are fixed, and every specified adjacent-pair distribution is exact. Theorem C4.1 additionally preserves any admissible prefix law with a constant extension, and Theorem C5.1 matches the optimum with a remainder uniform through zero information variance. These are different operational requirements; no claim of full-law steganographic security is made. The alias input is [7, Lemma 10 in arXiv v2], while the full-law and variable-payload precedents discussed above are [15–16].

## 12. Periodic constraints and communicating-class bottlenecks

### 12.1. The extension and its scope

The primitive assumption can be removed without losing the bounded remainder or exact individual edge marginals. A further extension to several closed communicating classes has a different answer: high-order entropy and uniform-message coding are controlled by a component bottleneck, rather than by the average conditional Shannon entropy. The estimates below are uniform even when the masses of entire components tend to zero; the conditional flows inside the components stay in a fixed compact interior. This is a boundary regime that is not included in a global positive-edge lower bound.

Fix a finite directed graph without parallel edges. Every path has indexed vertices and a specified starting position. Its length is the number of edges. For a positive normalized stationary edge flow \(q\), put

\[
 \pi_i=\sum_jq_{ij},\qquad P_{ij}=q_{ij}/\pi_i,
 \qquad h(q)=-\sum_{ij}q_{ij}\log P_{ij}.
\]

Write \(J_{\alpha,n}(q)\) for the maximum Rényi entropy of an \(n\)-edge legal path law whose edge distribution is exactly \(q\) at every position, and \(t_n(q)\) for the minimum possible largest atom. These optimizations allow arbitrary dependence, including non-Markov laws. The variance parameter is

\[
 \sigma^2(q)=\lim_{n\to\infty}n^{-1}
 \operatorname{Var}_{\pi,P}\!\left(\sum_{u=1}^n -\log P_{X_{u-1}X_u}\right).
\tag{P.1}
\]

Existence, including periodic chains, is proved below. Throughout, the graph and \(1\lt \alpha\le\infty\) are fixed. No uniformity for growing graph size or decreasing positive *conditional* edge probabilities is asserted.

### 12.2. Strongly connected graphs of arbitrary period

#### Theorem P.1. Periodic exact-local entropy law

Let \(G\) be any fixed strongly connected finite directed graph, and fix \(\delta>0\). For all positive normalized stationary flows \(q\) on \(G\) with \(q_e\ge\delta\), all integers \(n\ge1\), and fixed \(1\lt \alpha\le\infty\),

\[
 J_{\alpha,n}(q)
 =nh(q)-\frac12\log(1+n\sigma^2(q))+O_{G,\delta,\alpha}(1),
\tag{P.2}
\]

and there are positive finite constants \(a,b\), depending only on \(G,\delta\), such that

\[
 a\sqrt{1+n\sigma^2(q)}e^{-nh(q)}
 \le t_n(q)\le
 b\sqrt{1+n\sigma^2(q)}e^{-nh(q)}.
\tag{P.3}
\]

If the period is \(d\), the achievable law can be taken cyclic at every sufficiently large length divisible by \(d\), uniformly over \(q\). No cyclic feasibility at other lengths is claimed. The variance vanishes exactly at the Parry flow on \(G\).

For a deterministic directed cycle of length \(d\), the exact answers are \(J_{\alpha,n}=\log d\) and \(t_n=1/d\) for every \(n\ge1\). Thus (P.2) includes this case as a bounded constant, but the positive-rate coding conclusions below exclude it.

#### 12.2.1. A primitive graph which retains every distinct block path

Let \(V_0,\ldots,V_{d-1}\) be the cyclic vertex classes, with all edges going from \(V_s\) to \(V_{s+1\pmod d}\). Stationarity gives \(\pi(V_s)=1/d\). Fix \(V_0\). Let \(\mathcal W\) be the finite set of **actual \(d\)-edge paths**

\[
 w=(w_0,\ldots,w_d),\qquad w_0,w_d\in V_0.
\]

Two distinct paths with the same endpoints are distinct members of \(\mathcal W\). Define a zero-one graph \(\mathcal B\) with vertex set \(\mathcal W\), putting an edge \(w\to w'\) exactly when \(w_d=w'_0\). This avoids the loss of multiplicity that would result from treating \(A^d\) as a zero-one matrix.

The graph \(\mathcal B\) is primitive. Indeed, the period decomposition implies that \(A^d\) restricted to \(V_0\) is primitive. For all sufficiently large integers \(r\), every endpoint of a block can be connected to every starting point of another block by a walk of length \(rd\). Inserting the corresponding \(r\) block vertices gives a walk in \(\mathcal B\) of every sufficiently large length between every ordered pair of block vertices. This is precisely primitivity.

The reference chain on \(\mathcal B\) has stationary vertex law and transition kernel

\[
 R(w)=d\pi_{w_0}\prod_{t=1}^dP_{w_{t-1}w_t},
 \qquad
 K(w,w')=\mathbf1_{\{w_d=w'_0\}}
              \prod_{t=1}^dP_{w'_{t-1}w'_t}.
\tag{P.4}
\]

To check invariance, sum \(R(w)\) over blocks ending at \(i\in V_0\). The answer is \(d\pi_i\), by stationarity of the original chain after \(d\) steps. Multiplication by the probability of the prescribed next block gives \(R(w')\). Set

\[
 q^{\mathcal B}(w,w')=R(w)K(w,w').
\]

Since \(\pi_i\ge\delta\) and every allowed \(P_{ij}\ge\delta\), every allowed block edge has

\[
 q^{\mathcal B}(w,w')\ge d\delta^{2d+1}>0.
\tag{P.5}
\]

This bound depends only on the original fixed graph and \(\delta\). The entire compact family therefore fits the primitive theorem on one fixed genuine zero-one graph.

The block-chain entropy and variance satisfy

\[
 h(q^{\mathcal B})=d h(q),\qquad
 \sigma^2(q^{\mathcal B})=d\sigma^2(q).
\tag{P.6}
\]

For the entropy identity, \(-\log K(w,w')\) is the sum of the \(d\) original edge scores in \(w'\). Starting with the law \(d\pi\) restricted to \(V_0\), each block passes through all \(d\) cyclic classes, giving the sum \(d\sum_e q_e(-\log P_e)\).

For the variance identity and existence of (P.1), first use the primitive block chain to obtain a limit for \(md\) original edges conditional on starting in \(V_0\). The difference between that block score and the sum of \(m-1\) block transition scores is a bounded first-block term. The variance of the latter is \(O(m)\), so a bounded summand changes variance divided by \(m\) by \(o(1)\). Starting in another phase can be coupled by shifting the stationary trajectory by at most \(d-1\) positions; the two length-\(md\) score sums differ by a uniformly bounded pair of boundary segments. Their means both equal \(mdh(q)\), because each such window visits every class equally often. The normalized variance limit is therefore the same in every phase. Mixing the \(d\) phases proves (P.1) on lengths \(md\). Finally, adding fewer than \(d\) edges changes the score by a bounded amount, which proves the limit for all lengths. This also proves (P.6). Compactness and the primitive block variance bound give a common finite bound on \(\sigma^2(q)\).

#### 12.2.2. Exact cyclic achievability

Apply the primitive cyclic construction to \(\mathcal B,q^{\mathcal B}\) at a large block length \(m\). It gives a law on indexed block cycles

\[
 W_0,\ldots,W_{m-1},W_m=W_0
\]

with every adjacent block-pair law exactly \(q^{\mathcal B}\), and cap at most

\[
 C\sqrt{1+m\sigma^2(q^{\mathcal B})}\,e^{-mh(q^{\mathcal B})}.
\tag{P.7}
\]

Concatenating the first \(m\) blocks gives an indexed \(md\)-edge original cycle rooted in \(V_0\). Concatenation is injective: its block boundaries are known, and each block was retained as a complete path. Every block has law \(R\). At a fixed offset inside a block, the edge law is the original stationary flow conditioned on the appropriate cyclic class, namely \(dq_e\) on that class and zero elsewhere.

Independently rotate this original cycle by a uniform number \(S\in\{0,\ldots,d-1\}\) of edges. Each position now has edge law exactly \(q\). The phase of the starting vertex identifies \(S\), and reversing that rotation recovers the original indexed block cycle. Consequently the \(d\) rotated supports are disjoint, their map is injective, the largest atom is (P.7) divided by \(d\), and every Rényi entropy increases by \(\log d\). Using (P.6) proves the required lower entropy and upper cap bounds at these lengths.

For arbitrary sufficiently large \(n=md+r\), \(0\le r\lt d\), append \(r\) ordinary \(P\)-transitions to this cyclic prefix. The final root of the cyclic prefix has marginal \(\pi\), so every appended edge has law \(q\). Appending coordinates cannot increase the largest atom or decrease Rényi entropy. The difference \(rh(q)\) is uniformly bounded and

\[
 \log(1+md\sigma^2)\le\log(1+n\sigma^2).
\]

This gives the same bounds at every large \(n\). A stationary Markov path law handles the finitely many smaller lengths, with a uniform enlargement of the constants.

#### 12.2.3. Converse for all open-path laws

The preceding block construction imposed more block constraints for achievability. The converse does **not** impose those extra constraints on the optimized law.

Under the stationary original Markov reference, let

\[
 S_n=-\log\pi_{X_0}+\sum_{t=1}^n-\log P_{X_{t-1}X_t}.
\]

Conditional on an initial phase, its first \(md\) edges form a stationary block chain. More precisely, if \(n=md+r\), its self-information differs from that of the first \(m\) block vertices by \(\log d\) and the score of the last \(r\) edges. The absolute value of this difference is uniformly bounded by a constant depending only on \(G,\delta\). The primitive self-information anti-concentration bound on \(\mathcal B\), applied to intervals enlarged by that bounded amount, therefore gives

\[
 \sup_a\Pr\{S_n\in[a,a+1]\}
 \le \frac{C_{G,\delta}}{\sqrt{1+n\sigma^2(q)}}.
\tag{P.8}
\]

For large \(n\), \((m-1)d\) is a fixed positive fraction of \(n\), which justifies the denominator after (P.6). The remaining finitely many lengths use the bound by one and the common upper bound on \(\sigma^2\). Averaging over the finite phase set leaves (P.8) unchanged except for its constant.

Every feasible **arbitrary** path law \(\nu\) satisfies

\[
 \mathbb E_\nu S_n=H(\pi)+nh(q)=:\mu_n,
\tag{P.9}
\]

because each edge law and the initial vertex law are fixed. Under the Markov reference a path has probability \(e^{-S_n}\). Partitioning \(\{S_n\le\mu_n+1\}\) into unit score intervals and using (P.8) gives, for each fixed \(\beta>0\),

\[
 \sum_{x_0^n}(\mu_n+1-S_n(x_0^n))_+^\beta
 \le C_{\beta,G,\delta}
       \frac{e^{\mu_n}}{\sqrt{1+n\sigma^2(q)}}.
\tag{P.10}
\]

The hinge has expectation at least one by (P.9). Hölder's inequality with \(\beta=\alpha/(\alpha-1)\), or the cap inequality with \(\beta=1\), now proves the upper entropy and lower cap bounds. Since \(H(\pi)\le\log|V|\), it is absorbed in the bounded remainder. Thus the block lift is only a tool for reference anti-concentration; no unproved block marginal identity is used for an arbitrary competitor.

#### 12.2.4. Zero variance and deterministic cycles

For any irreducible finite chain, including a periodic one, \(I-P\) is invertible on the stationary-mean-zero vectors. For a centered edge score \(g_{ij}=-\log P_{ij}-h(q)\), solve

\[
 (I-P)b(i)=\sum_jP_{ij}g_{ij}.
\]

Then \(g_{ij}+b_j-b_i\) is a martingale increment. Its stationary second moment is the limit in (P.1), since the remaining telescoping term is bounded. If that moment is zero, positivity forces

\[
 -\log P_{ij}=h(q)+b_i-b_j
\]

on every allowed edge. Hence \(P_{ij}=e^{-h(q)}A_{ij}r_j/r_i\), with \(r_i=e^{b_i}>0\). The row sums imply \(Ar=e^{h(q)}r\); irreducibility identifies \(e^{h(q)}=\rho(A)\) and \(P\) as the Parry kernel. Conversely, the Parry score telescopes, so its variance is zero. This completes Theorem P.1.

If every vertex has one outgoing edge, strong connectivity makes the graph a deterministic directed cycle. Conservation forces the unique normalized flow to have mass \(1/d\) on each edge. At each length there are exactly \(d\) feasible paths, one from each starting vertex, and exact edge marginals force all their probabilities to be \(1/d\). This gives the exact formulas stated in the theorem.

### 12.3. Several communicating classes: exact decomposition

Let \(G_1,\ldots,G_s\) be fixed disjoint strongly connected graphs. In component \(c\), choose a normalized stationary flow \(q_c\) with every allowed coordinate at least \(\delta_c>0\). Choose weights \(w_c\ge0\), \(\sum_c w_c=1\), and impose the overall flow

\[
 Q|_{E_c}=w_cq_c.
\tag{D.1}
\]

Components with zero weight are omitted. Every feasible path remains in one component. Its component label has probability \(w_c\), and conditioning on that label leaves exact edge marginals \(q_c\) at every position. Conversely, mixing arbitrary feasible component laws with these weights gives every overall feasible law.

This setting covers the support of any stationary finite edge flow. Indeed, if every edge in its support has positive flow, the directed acyclic graph of strongly connected components cannot have an edge between components: a source component has zero incoming mass, hence zero outgoing mass by conservation; remove it and repeat. Zero-flow edges occur with probability zero at every position and can be deleted. Vertices of zero marginal mass are likewise irrelevant for \(n\ge1\).

#### Theorem D.1. Exact component identity and uniform bounded remainder

For \(1\lt \alpha\lt \infty\),

\[
 J_{\alpha,n}(Q)
 =-\frac1{\alpha-1}
   \log\sum_{c=1}^s w_c^\alpha
              \exp\{-(\alpha-1)J_{\alpha,n}(q_c)\},
\tag{D.2}
\]

and

\[
 t_n(Q)=\max_c w_ct_n(q_c).
\tag{D.3}
\]

Define

\[
 B_c(n)=nh(q_c)-\frac12\log(1+n\sigma^2(q_c)).
\]

Uniformly in every \(n\ge1\), all admissible conditional flows, and **all** component weights, including weights arbitrarily close to zero,

\[
 J_{\alpha,n}(Q)
 =-\frac1{\alpha-1}\log
    \sum_c w_c^\alpha e^{-(\alpha-1)B_c(n)}+O(1),
 \quad 1\lt \alpha\lt \infty,
\tag{D.4}
\]

\[
 J_{\infty,n}(Q)
 =\min_{c:w_c>0}\{B_c(n)-\log w_c\}+O(1).
\tag{D.5}
\]

The constants depend on the fixed component graphs, their conditional lower bounds, and the fixed order, but not on the weights. In particular no lower bound on the global positive coordinates \(w_cq_{c,e}\) is needed.

**Proof.** Write every feasible law as a disjoint mixture \(\nu=\bigoplus_c w_c\nu_c\). The power sum is exactly \(\sum_cw_c^\alpha\sum_x\nu_c(x)^\alpha\); its summands can be minimized independently. This proves (D.2). The smallest achievable maximum of the component maxima is the maximum of their separate minima, proving (D.3). Theorem P.1 bounds each difference \(J_{\alpha,n}(q_c)-B_c(n)\) by a common constant \(C\). Multiplying each summand in (D.4) by a factor between \(e^{-(\alpha-1)C}\) and \(e^{(\alpha-1)C}\) proves an error at most \(C\), irrespective of the weights. The cap case is identical after a maximum. ∎

For fixed strictly positive weights and fixed conditional flows, the above-one entropy rate is therefore

\[
 \lim_{n\to\infty}\frac1nJ_{\alpha,n}(Q)=\min_c h(q_c),
 \qquad 1\lt \alpha\le\infty.
\tag{D.6}
\]

In contrast, Shannon's exact optimum is

\[
 J_{1,n}(Q)=H(w)+\sum_cw_cH(\pi_c)+n\sum_cw_ch(q_c).
\tag{D.7}
\]

Thus substituting the global average entropy into the irreducible high-order formula is generally false.

#### Corollary D.2. Exponentially rare components

Suppose the conditional flows \(q_{c,n}\) converge to \(q_c\) within their compact interiors and

\[
 -n^{-1}\log w_{c,n}\longrightarrow\kappa_c\in[0,\infty]
\]

for each component, interpreting zero weight as \(+\infty\). Then

\[
 \lim_{n\to\infty}n^{-1}J_{\alpha,n}(Q_n)
 =\min_c\left\{h(q_c)+\frac{\alpha}{\alpha-1}\kappa_c\right\},
 \quad1\lt \alpha\lt \infty,
\tag{D.8}
\]

and the infinity-order limit is \(\min_c\{h(q_c)+\kappa_c\}\). At least one \(\kappa_c\) is zero. These follow directly from the finite sum in (D.4) and the common \(O(\log n)\) correction. A component of lower conditional entropy remains a bottleneck until its probability decays past the order-dependent exponential threshold.

For fixed conditional flows, suppose more precisely

\[
 w_{c,n}=a_cn^{-\beta_c}e^{-n\kappa_c}(1+o(1)),\qquad a_c>0.
\]

Put \(a_\alpha=\alpha/(\alpha-1)\), or \(a_\infty=1\),

\[
 r_c=h(q_c)+a_\alpha\kappa_c,\quad
 \ell_c=a_\alpha\beta_c-\tfrac12\mathbf1_{\{\sigma^2(q_c)>0\}},
 \quad r_* =\min_c r_c,\quad
 \ell_* =\min_{c:r_c=r_*}\ell_c.
\]

Then the corresponding high-order optimum obeys the sharper competition law

\[
 J_{\alpha,n}(Q_n)=nr_*+\ell_*\log n+O(1).
\tag{D.9}
\]

The expansion is assumed for the actual normalized weights; no unaccounted normalization factor is discarded. To prove (D.9), insert the weight expansion into (D.4) or (D.5). Terms with \(r_c>r_*\) are exponentially smaller, and among the remaining terms those with \(\ell_c>\ell_*\) are polynomially smaller. The retained finite sum changes the logarithm by only \(O(1)\).

### 12.4. Uniform-message zero-error coding on several components

We use Theorem C4.1 from Section 11. Its proof needs only a fixed-length cyclic law whose root-conditional loop laws have cap at most one half. The binary tag from two return loops then preserves the prefix and every edge distribution. The same argument applies to a finite union of components once a common loop length has been chosen.

Suppose every \(G_c\) has positive entropy, equivalently is not a deterministic directed cycle. On each compact conditional-flow family, \(h(q_c)\) has a positive common lower bound. Theorem P.1 gives cyclic laws at all sufficiently large multiples of each period whose rooted conditional cap is at most \(1/2\). Choose one sufficiently large common multiple \(T\) of all periods. The root-conditional loop law does not depend on the weight \(w_c\): conditioning on a root in component \(c\) cancels that weight. Thus the same overhead bound works uniformly even as component weights vanish.

Let \(m_G^*(U_M\Vert Q)\) be the minimum number of edges in an exactly decoded stochastic code for \(M\ge2\) uniform messages, under the exact edge law \(Q\) at every position. Set \(L=\log M\) and

\[
 T(M,Q)=\max_{c:w_c>0}
 \frac{L+\log w_c+\tfrac12\log(1+L\sigma^2(q_c))}{h(q_c)}.
\tag{D.10}
\]

#### Theorem D.3. Component-uniform sharp coding law

Under the positive-entropy assumption in the previous paragraph,

\[
 m_G^*(U_M\Vert Q)=T(M,Q)+O(1)
\tag{D.11}
\]

uniformly in \(M\ge2\), the conditional flows in the fixed compact interiors, and every component weight vector. The right side with a sufficiently large positive constant is also an upper bound for every source law supported on at most \(M\) symbols, using Theorem C4.1. The assertion is an existence result with unrestricted dependence; it does not claim an efficient encoder or preservation of the full Markov path law.

**Proof of the lower bound.** In a zero-error uniform-message code every output word belongs to a message cell of mass \(1/M\), hence has probability at most \(1/M\). Equations (D.3) and (P.3) imply, for every positive component,

\[
 nh(q_c)\ge L+\log w_c+\tfrac12\log(1+n\sigma^2(q_c))+\log a.
\tag{D.12}
\]

At least one component has \(w_c\ge1/s\). Since \(h(q_c)\le H_0:=\max_c\log|V_c|\), (D.12) for that component gives \(n\ge (L-\log s+\log a)/H_0\). For all sufficiently large \(L\), this is \(n\ge cL\) with a fixed \(c>0\). Consequently

\[
 \log(1+n\sigma^2(q_c))\ge
 \log(1+L\sigma^2(q_c))-C_0
\]

simultaneously for every component, including zero variance. Inserting this into (D.12) and using the common positive lower bound on \(h(q_c)\) proves \(n\ge T(M,Q)-C_1\). The bounded interval of smaller \(L\ge\log2\) is absorbed by increasing \(C_1\); \(T(M,Q)\) is uniformly bounded above there.

**Proof of the upper bound.** Set \(n=\lceil\max\{0,T(M,Q)\}+D\rceil\). Uniform positive lower and finite upper bounds on component entropies and variances give \(n\le C(L+D+1)\). For every component, the upper cap bound yields

\[
 Mw_ct_n(q_c)
 \le b e^{-D h(q_c)}
 \sqrt{\frac{1+n\sigma^2(q_c)}{1+L\sigma^2(q_c)}}
 \le C'\sqrt{D+1}e^{-D h_0}.
\tag{D.13}
\]

Choose one constant \(D\) making the final quantity at most one. The component-wise minimizing laws then give an overall feasible law with cap at most \(1/M\), by (D.3). The fixed-overhead conversion gives an actual exactly decoded code, with overhead independent of the weights. Finally, \(T(M,Q)\) is bounded below by a constant because some weight is at least \(1/s\). Replacing \(\max\{0,T\}\) by \(T\) therefore changes the answer by a bounded amount. This proves (D.11). The same capped law is majorized by every source supported on at most \(M\) atoms, so Theorem C4.1 gives the stated upper bound. ∎

### 12.5. Deterministic components are an actual obstruction

If a component is a directed cycle of length \(d_c\), exact edge marginals force each of its \(d_c\) full paths to have probability \(w_c/d_c\), independently of length. Thus a uniform-message zero-error code necessarily satisfies

\[
 M\le d_c/w_c.
\tag{D.14}
\]

For a wholly deterministic single cycle, the sharper exact condition is \(M\mid d_c\): a deterministic decoder partitions \(d_c\) equal atoms into \(M\) equal cells. More generally every source probability must be an integer multiple of \(1/d_c\) in that single-cycle model. This shows why a cap bound alone cannot be promoted to an unrestricted aggregation theorem in the deterministic case.

For example, take one isolated self-loop with mass \(w\in(0,1)\) and a disjoint complete binary graph with the remaining mass and its uniform edge flow. The global conditional Shannon entropy is \((1-w)\log2>0\). Nevertheless, one output word has fixed mass \(w\) at every length, so no uniform-message code with \(M>1/w\) exists. A claimed positive strict-zero-error rate based on the average conditional entropy would be false. The positive-entropy assumption in Theorem D.3 is therefore substantive.

### 12.6. Exact periodic and rare-component examples

#### 12.6.1. A period-two graph with an exact open-path cap

Consider the graph with edges \(0\to1,0\to2,1\to0,2\to0\). Prescribe

\[
 q_{01}=q_{10}=p/2,\qquad
 q_{02}=q_{20}=(1-p)/2,\qquad 0\lt p\lt 1.
\]

The two cyclic classes are \(\{0\}\) and \(\{1,2\}\), each of stationary mass \(1/2\). For an open path of even length \(2m\), conditional on starting at \(0\) there are \(m\) leaf choices, each with marginal \((p,1-p)\); conditional on starting at a leaf there are \(m+1\) such choices. Conversely, any coupling of the corresponding leaf variables gives the required conditional edge marginals. If \(t_m^{\rm site}(p)\) denotes the one-site binary optimum from Sections 1–10 and Appendices A–B, this gives the exact identity

\[
 t^G_{2m}(q)=\tfrac12\max\{t_m^{\rm site}(p),t_{m+1}^{\rm site}(p)\}
           =\tfrac12 t_m^{\rm site}(p).
\tag{D.15a}
\]

The last equality holds because extending a feasible coupling by an independent coordinate cannot increase its largest atom. The corresponding cyclic path optimum is also \(\tfrac12t_m^{\rm site}(p)\): each phase contains exactly \(m\) distinct leaf variables after the endpoint identity is imposed. The finite-order open-path optimum is exactly the disjoint-mixture power-sum of the one-site \(m\)- and \((m+1)\)-coordinate optima with weights \(1/2,1/2\).

The Markov reference gives

\[
 h(q)=\tfrac12H(p,1-p),\qquad
 \sigma^2(q)=\tfrac12V(p,1-p).
\]

Indeed the scores on the leaf-to-zero edges vanish, and the scores on successive zero-to-leaf edges are independent one-site self-information variables. This supplies an exact nonprimitive check of the period factors, the number of retained path choices, and the unchanged half-logarithmic coefficient. It is a check and illustration; Theorem P.1 proves the arbitrary strongly connected case.

#### 12.6.2. A fully explicit rare-component transition

Let the two components be complete directed graphs on two and four vertices, including loops, with their uniform flows. Each \(n\)-edge component has a uniform optimal law on \(2^{n+1}\) or \(4^{n+1}\) paths. Thus, for every \(1\lt \alpha\lt \infty\), the exact finite-length answer is

\[
 J_{\alpha,n}
 =-\frac1{\alpha-1}\log\left[
 w_n^\alpha2^{-(n+1)(\alpha-1)}+
 (1-w_n)^\alpha4^{-(n+1)(\alpha-1)}\right].
\tag{D.15}
\]

With \(w_n=e^{-\kappa n}/(1+e^{-\kappa n})\), \(\kappa\ge0\), its rate is

\[
 \min\left\{\log2+\frac{\alpha}{\alpha-1}\kappa,\ \log4\right\}.
\]

At infinity the rate is \(\min\{\log2+\kappa,\log4\}\). The crossover thresholds are \((\alpha-1)\log2/\alpha\) and \(\log2\), respectively. Formula (D.15) is an exact check of the component optimization and signs; the value of the general extension lies in Theorems P.1, D.1, and D.3, rather than in this example alone.

### 12.7. What this adds and what it does not claim

- The block lift retains all distinct paths with repeated endpoints, handles every period, and proves a converse for the unrestricted original edge-marginal model.
- The multi-component formulas are uniform at boundaries where whole component masses vanish. They exhibit rates and logarithmic corrections that differ from substituting a global Shannon average into the primitive theorem.
- Combining the uniform cap estimates with the return-loop aggregation mechanism of Theorem C4.1 gives a sharp exact-decoding law for arbitrary finite unions of positive-entropy communicating classes.
- The deterministic-component obstruction is explicit; no positive-rate claim or aggregation repair is made there.
- The conditional edge-flow interiors and the component graphs are fixed. Varying within-component support, increasing memory, and efficient encoding remain outside these results. The separate noncentral open-path constant is treated in Section 15.

The finite-state Perron and period-decomposition tools are standard. The primitive exact-marginal entropy and anti-concentration inputs are inherited from Sections 1–10 and Appendices A–B; the disjoint-support Rényi sum is an elementary identity. The new combined statements, uniform quantifiers, exact edge-preserving block construction, and coding boundary must be assessed on those actual contributions, without claiming these basic inputs as new.

Finite diagnostics for this section used 60 unrestricted open/cyclic full-path linear programs on the period-two example, 18 unrestricted component-mixture linear programs, and five independent Poisson-equation variance computations. They agreed with the displayed identities to floating-point precision, with zero failed checks. They are finite checks of the formulas and implementation, not proofs of the uniform statements.

## 13. The exact cyclic Rényi critical profile

For a fixed primitive graph, the optimum Rényi entropy on cyclic paths with exact adjacent-pair marginals has an explicit constant term in a neighborhood of the Parry flow of scale \(n^{-1/2}\). The constant is a Gaussian Rényi projection with one mean constraint. This extends the one-site critical calculation to overlapping edges on cycles.

### Statement

Let \(A\) be a primitive zero-one adjacency matrix, \(E\) its allowed directed edges, \(\rho\) its Perron root, and \(Q_*\) its Parry stationary edge flow. Use the Euclidean inner product on edge coordinates and let
\[
L=\{u\in\mathbb R^E:\ \sum_e u_e=0,\quad\sum_j u_{ij}=\sum_j u_{ji}\ \text{for every }i\}.
\]
Let \(\Sigma\) be the asymptotic covariance of the empirical edge counts of the Parry chain, as an operator on \(L\). For \(h_n\in L\) tending to \(h\), prescribe \(Q_n=Q_*+h_n/\sqrt n\) at every position of an indexed length-\(n\) cycle. Write \(J^{\mathrm{cyc}}_{\alpha,n}(Q_n)\) for the supremum over laws on these cycles of the usual order-\(\alpha\) Rényi entropy. For each fixed \(1\lt \alpha\leq\infty\), the constraint is feasible for all sufficiently large \(n\) and
\[
n\log\rho-J^{\mathrm{cyc}}_{\alpha,n}(Q_n)\longrightarrow
F_\alpha\bigl((h^T\Sigma^{-1}h)^{1/2}\bigr).
\tag{K1}
\]
The inverse is on \(L\) and the argument is zero if \(h=0\). Equivalently,
\[
J^{\mathrm{cyc}}_{\alpha,n}(Q_n)=n h(Q_n)+\frac12h^T\Sigma^{-1}h-F_\alpha\bigl((h^T\Sigma^{-1}h)^{1/2}\bigr)+o(1),
\tag{K2}
\]
where \(h(Q_n)\) on the right denotes the conditional Shannon entropy of the stationary flow.

Here \(F_\alpha(0)=0\). For \(r>0\) and finite \(\alpha\), write \(p=1/(\alpha-1)\), \(m_j(t)=\mathbb E(Z-t)_+^j\) for \(Z\sim N(0,1)\), and solve \(r=t+m_{p+1}(t)/m_p(t)\). Then
\[
F_\alpha(r)=\frac{\log m_{p+1}(t)-\alpha\log m_p(t)}{\alpha-1}.
\tag{K3}
\]
For \(\alpha=\infty\), solve \(r=\phi(t)/(1-\Phi(t))\); the answer is \(-\log(1-\Phi(t))\). The theorem concerns the exact cycle model. The two endpoints of open paths do not have cyclic symmetry. Sections 14–15 give their distinct constant terms.

### Proof

**Gaussian fluctuation of uniform cycles.** Write \(\widehat Q_n\) for the empirical edge frequencies on a cycle and \(S_n=\sqrt n(\widehat Q_n-Q_*)\). Under the uniform law \(U_n\) on indexed cycles this lies in \(L\). Put \(A(\theta)_{ij}=A_{ij}e^{\theta_{ij}}\), and denote its Perron root by \(\rho(\theta)\) for real \(\theta\) near zero. The number of cycles is \(Z_n=\operatorname{tr} A^n\), and for every fixed real \(u\),
\[
\mathbb E_{U_n}e^{u^TS_n}=e^{-\sqrt n u^TQ_*}\frac{\operatorname{tr} A(u/\sqrt n)^n}{\operatorname{tr}A^n}.
\tag{K4}
\]
Primitivity gives a uniform spectral gap near zero, so \(\operatorname{tr}A(\theta)^n=\rho(\theta)^n(1+O(c^n))\) with \(c\lt 1\) there. The simple Perron root is analytic and the left-right eigenvector formula gives \(\nabla\log\rho(0)=Q_*\).

For completeness, the Hessian is the Parry additive covariance. For an edge observable \(f\), subtract its Parry mean and call the centered edge observable \(g\). Write \(P\) for the Parry transition matrix and \(b_i=\sum_jP_{ij}g_{ij}\). Solve \((I-P)d=b\) with stationary mean zero. Then \(g_{ij}+d_j-d_i\) is a martingale increment under the chain. Its second moment is the asymptotic variance of the sum of \(g\), since the telescoping remainder is bounded. On the other hand, \(P_{ij}e^{sg_{ij}}\) is similar, up to a scalar factor, to the corresponding tilted adjacency. Differentiate its positive right eigenvector at zero, normalized to have stationary average one. The first derivative of the eigenvalue is zero and that of the eigenvector is \(d\). Thus the second derivative of the logarithm of its Perron root is \(\mathbb E g_{ij}^2+2\mathbb E[g_{ij}d_j]\). This equals \(\mathbb E(g_{ij}+d_j-d_i)^2\), because \(\mathbb E(d_j-d_i)^2=2\mathbb E[g_{ij}d_i]\) by stationarity and the Poisson equation. Zero variance forces \(f\) to be a constant plus a vertex coboundary on every allowed edge; these vectors are orthogonal to \(L\). Hence the covariance is positive definite on \(L\), unless \(L=\{0\}\), in which case all of (K1) is immediate from (K4) with \(u=0\).

Taylor expansion in (K4) proves \(S_n\Rightarrow N(0,\Sigma)\) on \(L\), and bounded exponential moments of \(\|S_n\|\) at any fixed positive exponent. The latter follows by applying (K4) to the finitely many sign vectors in a fixed coordinate basis of \(L\) and using \(\|x\|\leq\sum_j|x_j|\). Consequently integrals of polynomially bounded functions continuous off Gaussian null sets converge. Also \(\log Z_n=n\log\rho+o(1)\).

**Reduction to one mean constraint.** If a law on cycles has density \(a\) with respect to \(U_n\), the entropy identity is \(H_\alpha=\log Z_n-D_\alpha(aU_n\Vert U_n)\). The exact edge constraints imply \(\mathbb E a=1\) and \(\mathbb E a S_n=h_n\). Conditional expectation of \(a\) given \(S_n\) preserves these moments and decreases the \(L^\alpha\) norm. Conversely, a nonnegative density depending on \(S_n\) and satisfying the two moments defines a rotation-invariant law, so each edge marginal is \(Q_n\). Thus it suffices to minimize \(\mathbb E a^\alpha\), or the essential supremum at \(\alpha=\infty\), for probabilities on the law of \(S_n\) with the stated mean.

**Gaussian optimizer and lower limits.** Suppose first \(h\ne0\), set \(r=\sqrt{h^T\Sigma^{-1}h}\) and \(v=\Sigma^{-1}h/r\). For \(S\sim N(0,\Sigma)\), \(Z=v^TS\) is standard normal and \(\mathbb E[S\mid Z]=\Sigma v Z\). For finite \(\alpha\), the density \(a_*=(Z-t)_+^p/m_p(t)\) has mean \(h\) when \(t\) solves (K3). The tilted scalar mean is continuous and strictly increases from zero to infinity with \(t\). For \(t_1\lt t_2\), the ratio of the two unnormalized weights is nondecreasing in \(Z\), and strictly increasing above \(t_2\). This gives strict increase of their means by integrating the covariance of two increasing functions. At \(t\to-\infty\) the weight normalized by \(|t|^p\) tends to one with a polynomial dominating function, giving zero. At \(t\to+\infty\) the mean exceeds \(t\). The limit at order infinity is justified separately by the same scalar monotonicity for tail conditioning and the ordinary inverse Mills formula.

For any feasible \(a\geq0\) under the cycle law, the tangent inequality for \(x^\alpha\) gives
\[
\mathbb E a^\alpha\geq \frac{\alpha}{m_p(t)^{\alpha-1}}(v^Th_n-t)-(\alpha-1)\mathbb E a_*(v^TS_n)^\alpha ,
\tag{K5}
\]
where the notation in the last term evaluates the scalar density formula at \(v^TS_n\). This uses \((Z-t)_+\geq Z-t\) against a nonnegative density. The limit of (K5) is exactly the Gaussian moment of \(a_*^\alpha\), because the optimizer vanishes below its threshold. At order infinity, use \(a_*=(1-\Phi(t))^{-1}\boldsymbol1\{Z\geq t\}\). Every feasible \(a\) obeys \(v^Th_n-t\leq\|a\|_\infty\mathbb E(v^TS_n-t)_+\). The limiting quotient is \((1-\Phi(t))^{-1}\), by direct integration. At \(h=0\), Jensen gives the lower bound one on the norm, and the Gaussian density one attains it.

**Exact feasible upper limits.** Choose \(\dim(L)+1\) small disjoint balls with affinely independent centers inside the open set where \(a_*>0\). Choose continuous nonnegative bumps \(b_i\), bounded by one and supported in these balls, having positive Gaussian mass. The columns \(\mathbb E[(1,S)b_i(S)]\) are linearly independent if the balls are sufficiently small, since after normalizing by the masses they are close to the chosen centers with leading coordinate one. The corresponding matrices for \(S_n\) converge and are invertible for all large \(n\). Correct the density by \(a_n=a_*(S_n)+\sum_i c_{n,i}b_i(S_n)\), where the coefficients solve the exact linear moment equations \(\mathbb E[(1,S_n)a_n]=(1,h_n)\). The coefficients tend to zero by moment convergence, also for the threshold indicator, whose boundary has Gaussian mass zero. The Gaussian formula has a positive minimum on the union of the bump supports, so \(a_n\geq0\) eventually. Its Rényi norm converges from above to the Gaussian optimum, using polynomial moment convergence at finite order and the sup norm bound at infinity. This proves exact feasible achievability and (K1).

**Shannon centering.** Tilting the adjacency by \(\theta\) and converting it to a stochastic matrix via its right Perron vector gives a stationary flow \(Q(\theta)\). For any stationary flow \(Q\), relative entropy within each row gives \(h(Q)+\theta^TQ\leq\log\rho(\theta)\), with equality at \(Q(\theta)\); the vertex terms telescope by flow conservation. The equality flow is the gradient of the log Perron root. Inverting this gradient on the tangent space near zero, possible by positive definiteness of \(\Sigma\), gives the second-order expansion \(h(Q_*+u)=\log\rho-u^T\Sigma^{-1}u/2+o(\|u\|^2)\). Substitute \(u=h_n/\sqrt n\) for (K2). \(\square\)

### Relation to prior work

The one-site version and Gaussian density duality were already used in Section 5. The additional result uses the trace distribution on uniform primitive-graph cycles, its covariance on the circulation tangent space, and bounded corrections that keep the full edge marginals exact. Established Rényi entropy-rate suprema do not specify this finite-block constant, and cyclic type counting provides feasible constructions without optimizing its critical correction. [Entropy-rate extrema](https://doi.org/10.1109/TIT.2016.2521364) · [Markov type enumeration](https://doi.org/10.1109/TIT.2004.830765) · [Parry chains](https://doi.org/10.1090/S0002-9947-1964-0161372-1)

## 14. The central open-path endpoint contribution

We compute the constant term for open paths with the Parry edge law imposed exactly at every position. The constant is a finite transport optimum on their two endpoints.

Let \(A\) be a primitive zero-one matrix, \(\rho\) its Perron value, and \(l,r>0\) left and right eigenvectors normalized by \(l^Tr=1\). The Parry chain has transition \(P_{ab}=A_{ab}r_b/(\rho r_a)\), stationary marginal \(\pi_a=l_a r_a\), and edge law \(Q_{ab}=\pi_aP_{ab}\). For a length-\(n\) open path, require that each ordered edge has exactly the law \(Q\). Write \(J_{\alpha,n}^{\rm open}\) for the maximum Rényi entropy of such paths, for \(1\lt \alpha\le\infty\). Let \(\Pi(\pi,\pi)\) be all couplings of the two endpoint marginals.

**Theorem.** For \(1\lt \alpha\lt \infty\),
\[
 n\log\rho-J_{\alpha,n}^{\rm open}
 \longrightarrow
 \frac1{\alpha-1}\log\min_{R\in\Pi(\pi,\pi)}
       \sum_{i,j} R_{ij}^{\alpha}(r_i l_j)^{1-\alpha}.
\tag{E1}
\]
For \(\alpha=\infty\), replace the right side by
\[
\log\min_{R\in\Pi(\pi,\pi)}\max_{i,j}\frac{R_{ij}}{r_i l_j}
=\log\max_{\substack{I,J\ne\varnothing}}
 \frac{(\pi(I)+\pi(J)-1)_+}{(\sum_{i\in I}r_i)(\sum_{j\in J}l_j)} .
\tag{E2}
\]

**Proof.** There are \((A^n)_{ij}\) paths with endpoints \((i,j)\). For any given probability \(R_{ij}\) assigned to this class, convexity of the power or the sup norm says its optimum is uniform on the class. The exact individual edge law forces both endpoint marginals \(\pi\). Thus optimizing over those couplings while omitting other edges yields a lower bound for the entropy deficit. After rescaling \(A^n\) by \(\rho^n\), those positive entries converge uniformly to \(r_i l_j\). Compactness of the transport polytope and continuity of the finite objectives prove the asserted lower limits.

To show the reverse limit, fix any coupling \(R\), and use the law \(M_n\) that draws these endpoints and is uniform on paths between them. For an allowed edge at position \(k\), its conditional probability at endpoints \(i,j\) is
\[
 \frac{(A^{k-1})_{ia} A_{ab}(A^{n-k})_{bj}}{(A^n)_{ij}}.
\]
The Perron approximation to the long suffix for \(k\le n/2\) turns this expression into the Parry-chain probability of that edge given start \(i\), with an absolute error \(O(\zeta^{n/2})\) for some \(0\lt \zeta\lt 1\), uniformly in all indices and positions. Here the short prefix scaled by \(\rho^{k-1}\) is bounded. For \(k>n/2\), apply the same comparison to the long prefix and use the reversed stationary Parry chain conditional on the end \(j\). Averaging with \(R\), whose endpoint laws are both \(\pi\), shows that every edge marginal \(Q_k(M_n)\) differs from \(Q\) by \(O(\zeta^{n/2})\).

The errors can be repaired exactly even at order infinity. Let \(\epsilon_n=\zeta^{n/4}\), and set
\[
 Q'_k=Q+\frac{1-\epsilon_n}{\epsilon_n}(Q-Q_k(M_n)).
\]
These arrays are nonnegative for large \(n\), since every allowed edge of \(Q\) is strictly positive and all other edges were zero. They sum to one, and successive endpoint marginals agree because this agreement holds both for \(Q\) and for the list of edge marginals of \(M_n\). Thus they are edge marginals of an inhomogeneous Markov law \(N_n\): take the initial row marginal at \(k=1\) and divide each edge matrix by its row marginal. Each such transition and the initial law has ratio \(1+O(\zeta^{n/4})\) to its Parry counterpart, uniformly on allowed configurations. Since \(n\zeta^{n/4}\to0\), the path-density ratios to the Parry law are bounded uniformly. The Parry probability of an individual path is \(\rho^{-n}l_i r_j\) at endpoints \(i,j\). Hence \(\sup_{\rm path}\rho^n N_n({\rm path})=O(1)\).

The mixture \((1-\epsilon_n)M_n+\epsilon_n N_n\) now has exactly the specified edge law simultaneously. For the rescaled counting measure on paths assigning mass \(\rho^{-n}\) to a path, its density differs from the density of \(M_n\) in \(L^\alpha\) by \(O(\epsilon_n)\) for all orders including infinity. Indeed both densities are bounded uniformly and that measure's total mass is bounded by the Perron approximation. The Rényi objective of \(M_n\) is exactly its endpoint expression with \((A^n)_{ij}/\rho^n\) in place of \(r_i l_j\). Choosing a minimizing \(R\) completes the matching upper limits. Finally, the first formula in (E2) is a transport network with edge capacities \(M r_i l_j\) between the two vertex sets. The max-flow min-cut inequalities for all row subsets \(I\) and column subsets \(J\) are \(\pi(I)+\pi(J)-1\le M r(I)l(J)\). This gives the second formula. \(\square\)

For a regular graph with a common number of incoming and outgoing edges, \(\pi\) is uniform and \(r_i l_j=1/N\). Formula (E1) yields the deficit \(-\log N\), attained by the uniform open law. More generally the endpoint coupling can improve over independent Parry endpoints. The result is the exact central Parry flow for open paths, including order infinity. Section 13 determines the cyclic \(n^{-1/2}\)-scale Gaussian term. The next section controls the edge-by-edge correction at a nonzero critical deviation and determines the joint endpoint–Gaussian limit. [Parry](https://doi.org/10.1090/S0002-9947-1964-0161372-1) · [Rényi entropy rate extrema](https://doi.org/10.1109/TIT.2016.2521364)

## 15. The joint open-path endpoint–Gaussian critical law

We determine the exact critical-window constant for maximum Rényi entropy on
open paths with a prescribed edge distribution at every position. An exact
correction lemma repairs all positionwise edge marginals with a perturbation
that tends to zero in the uniform norm. The resulting limit couples endpoint
transport to Gaussian fluctuations; it generally differs from the sum of
the central endpoint constant and the cyclic Gaussian constant. An explicit
primitive three-state graph has a nontrivial flat critical window at order
infinity, while the golden-mean graph has a different critical onset coefficient
from the cyclic model.

### 15.1. Setting and the precise limit

Let A be a primitive zero-one matrix on a finite vertex set V. Write E for its
allowed edges, \(\rho\) for its Perron root, and \(l,r>0\) for left and right Perron
vectors, normalized by \(l^\top r=1\). Put

\[
 P^*_{ij}=A_{ij}r_j/(\rho r_i),\qquad
 \pi_i=l_i r_i,\qquad Q^*_{ij}=\pi_iP^*_{ij},\qquad B_{ij}=r_i l_j.
 \tag{O1}
\]

All endpoint pairs are used in B, whether or not their direct edge is allowed.
For large n every endpoint pair is linked by an n-edge path. Let

\[
 L=\{u\in\mathbb R^E:\ \sum_eu_e=0,
          \ \sum_j u_{ij}=\sum_j u_{ji}\text{ for every }i\}.
 \tag{O2}
\]

Let \(\Sigma\) be the asymptotic covariance of the Parry edge counts, restricted to
L. It is positive definite on L. Indeed, a zero-variance edge observable is a
constant plus a vertex coboundary, and these form \(L^\perp\). This is also the Hessian
of \(\log\rho((A_{ij}e^{\theta_{ij}})_{ij})\) restricted to L. These identities were proved in
the cyclic critical-window calculation. The single-loop graph has \(L=\{0\}\) and is interpreted
separately; its statements below are immediate.

For \(h_n\in L\text{ with }h_n\to h\), prescribe

\[
 Q_n=Q^*+h_n/\sqrt n.
 \tag{O3}
\]

For all large n this is a strictly positive stationary flow on E. Define
\(J^{\mathrm{open}}_{\alpha,n}(Q_n)\) as the maximum Rényi entropy on legal paths
\((X_0,\ldots,X_n)\), with the entire edge law \(Q_n\) at each position, without assuming
the resulting law is Markov. The target vertex law is
\(\pi_{n,i}=\sum_jQ_{n,ij}\).

Use the finite, usually unnormalized measure

\[
 \nu(\{(i,j)\}\times dz)=B_{ij}\,\gamma_\Sigma(dz)
 \quad\text{on }V^2\times L.
 \tag{O4}
\]

For a function \(f=(f_{ij})\ge0\) require

\[
 \sum_j B_{ij}\int f_{ij}\,d\gamma_\Sigma=\pi_i,
 \quad
 \sum_i B_{ij}\int f_{ij}\,d\gamma_\Sigma=\pi_j,
 \quad
 \sum_{ij}B_{ij}\int zf_{ij}(z)\,d\gamma_\Sigma=h.
 \tag{O5}
\]

The first two constraints imply total mass one. Put

\[
 V_\alpha(h)=\inf_{(O5)}\sum_{ij}B_{ij}\int f_{ij}^\alpha\,d\gamma_\Sigma,
 \quad 1\lt \alpha\lt \infty,
 \qquad
 C(h)=\inf_{(O5)}\max_{ij}\|f_{ij}\|_\infty.
 \tag{O6}
\]

These numbers are strictly positive and finite. For example choose endpoint
mass \(\pi_i\pi_j\) and a bounded Gaussian density with mean h; its cap can be
finite for every fixed h. The finite-order infimum is attained by weak
compactness in \(L^\alpha\). The cap infimum is attained by weak-star compactness
of a bounded \(L^\infty\) ball; Gaussian integrability keeps the moment
constraints weak-star continuous.

**Theorem O1 (joint endpoint–Gaussian law).** For every fixed order
\(1\lt \alpha\lt \infty\),

\[
 n\log\rho-J^{\mathrm{open}}_{\alpha,n}(Q_n)
 \longrightarrow\frac{1}{\alpha-1}\log V_\alpha(h).
 \tag{O7}
\]

At order infinity the limit is \(\log C(h)\). Every edge constraint is exact at
every finite n in the recovery sequence. No rationality condition on \(h_n\) or
\(Q_n\) is used. The result holds for arbitrary convergent \(h_n\), with n the number
of edges, and fixes both graph and Rényi order before taking \(n\to\infty\).

Whitening and conditional expectation show that these quantities depend on h
only through

\[
 s=(h^T\Sigma^{-1}h)^{1/2}.
 \tag{O8}
\]

The endpoint factor still depends on the entire graph. In (O5)--(O6) one may
replace z by a standard scalar normal Z and the last constraint by
\(\sum_{ij}B_{ij}\mathbb E[Zf_{ij}(Z)]=s\). To see this, first rotate in whitened coordinates so
that the target mean is \((s,0,\ldots,0)\), and condition every density on the first
coordinate. Convexity decreases its power integral or cap. The other mean
coordinates become zero, as required. Conversely a scalar density lifts with
zero perpendicular means. At s=0 the same argument allows constants in z and
recovers exactly the central transport problem from the central open-path calculation.

The proof of O1 follows in Subsections 15.2–15.5. Subsection 15.6 gives a finite-dimensional description of the limit. Subsections 15.7–15.8 prove nonadditivity and an explicit flat window.

### 15.2. A dimension-free exact local-marginal correction

The following lemma is useful beyond the critical-window problem. Fix a finite
stationary Markov reference P on paths of length n, with positive stationary
vertex probabilities \(\pi\) and strictly positive probabilities \(Q_{ij}\) on every
allowed edge. The transition graph need not be primitive for this lemma.
Write \(p_{\min}=\min(\min_i\pi_i,\min_{ij\in E}Q_{ij})>0\).

Let M and T be any two probability laws on the same legal paths. Only the
one- and two-coordinate marginals of T will be used. Let

\[
 \Delta_0(i)=T(X_0=i)-M(X_0=i),\quad
 \Delta_k(i,j)=T(X_{k-1}=i,X_k=j)-M(X_{k-1}=i,X_k=j),
\]
\[
 \epsilon^2=\sum_i\frac{\Delta_0(i)^2}{\pi_i}
       +\sum_{k=1}^n\sum_{ij\in E}\frac{\Delta_k(i,j)^2}{Q_{ij}}.
 \tag{O9}
\]

**Lemma O2 (uniform-density repair).** There is a constant K depending only on
\(p_{\min}\) such that one can find a real function u on the path space with

\[
 \mathbb E_Pu=0,\quad\|u\|_\infty\le K\epsilon,
 \quad
 \mathbb E_P[u1_{X_0=i}]=\Delta_0(i),\quad
 \mathbb E_P[u1_{(X_{k-1},X_k)=(i,j)}]=\Delta_k(i,j).
 \tag{O10}
\]

In particular, if \(dM/dP\ge\eta>0\) and \(K\epsilon\le\eta\), the probability law
\(dM+u\,dP\) is nonnegative and has exactly all the prescribed marginals of T.
K is independent of n and of the number of constraints. This conclusion is
not the generally false claim that an arbitrary marginal error has an
\(O(\max_k\text{error}_k)\) correction: the control is the square-sum in (O9).

**Proof.** Consider the vector space A_n of functions on legal paths of the
form

\[
 S=g_0(X_0)+\sum_{k=1}^n g_k(X_{k-1},X_k).
\]

Define \(\Lambda(S)=\mathbb E_T S-\mathbb E_M S\). This is a well-defined functional on functions,
regardless of redundant representations, because T and M are genuine path
laws. In particular \(\Lambda(1)=0\).

The Doob decomposition of S under P can be written

\[
 S-E_PS=D_0(X_0)+\sum_{k=1}^nD_k(X_{k-1},X_k),
 \quad E_PD_0=0,\quad E_P[D_k\mid X_0,...,X_{k-1}]=0.
 \tag{O11}
\]

For clarity, let \(b_k(x)\) be the expected sum of the summands strictly after
time k, conditional on \(X_k=x\). Then \(D_k\) equals
\(g_k(X_{k-1},X_k)+b_k(X_k)\)
\(-\mathbb E[g_k(X_{k-1},X_k)+b_k(X_k)\mid X_{k-1}]\), and \(D_0\) is the centered initial
term plus b_0. Thus every \(D_k\) depends on exactly one adjacent pair, not the
full previous trajectory. Orthogonality gives

\[
 \operatorname{Var}_P S=E_PD_0^2+\sum_kE_PD_k^2.
 \tag{O12}
\]

Stationarity and the positive minimal atom imply
\(\|D_k\|_\infty^2\le p_{\min}^{-1}\mathbb E D_k^2\), including k=0. Conditional
Hoeffding's elementary exponential bound therefore gives

\[
 E_P\exp(t(S-E_PS))
 \le \exp\{t^2\operatorname{Var}_P(S)/(2p_{\min})\}.
 \tag{O13}
\]

This follows by successively conditioning, since the bounds on each \(D_k\)
are deterministic. Integrating the corresponding Gaussian tail bound yields
\(\mathbb E|S-\mathbb E S|^4\le K_4\operatorname{Var}(S)^2\), with K_4 depending only on \(p_{\min}\). Interpolation
between \(L^1\), \(L^2\), and \(L^4\) yields

\[
 \sqrt{\operatorname{Var}_P S}
 \le\sqrt{K_4}\,E_P|S-E_PS|
 \le2\sqrt{K_4}\,E_P|S|.
 \tag{O14}
\]

Apply \(\Lambda\) to (O11). Weighted Cauchy--Schwarz, using precisely the errors
in (O9), gives

\[
 |\Lambda(S)|\le\epsilon
  (E_PD_0^2+\sum_kE_PD_k^2)^{1/2}
 \le2\sqrt{K_4}\epsilon\,\|S\|_{L^1(P)}.
 \tag{O15}
\]

Finite-dimensional Hahn--Banach extends \(\Lambda\) from A_n to all functions
on the finite path space with the same \(L^1\) operator norm. The dual of this
weighted finite-dimensional \(L^1\) space is \(L^\infty(P)\); write the extension
as \(\mathbb E_P[uS]\). Evaluating it on 1 and on every indicator in A_n proves (O10).
The positivity and exact-marginal statements now follow directly. ∎

The lemma also explains why a naive mixture with a small inhomogeneous
Markov correction is unnecessary. That mixture may have an exponentially
large path cap, whereas (O10) repairs the entire vector in a uniform norm.

### 15.3. Smooth endpoint-weighted fluctuation laws

Let N_e(x) count occurrences of edge e along a path and Pi_L be Euclidean
projection onto L. Define

\[
 S_n=\Pi_L(N-nQ^*)/\sqrt n.
 \tag{O16}
\]

The projection is needed on open paths: the unprojected count vector has
divergence determined by its two endpoints. Let \(\mu_n\) give mass \(\rho^{-n}\) to
each legal n-edge path. Then

\[
 \mu_n\{X_0=i,X_n=j\}=(A^n)_{ij}/\rho^n\to B_{ij}.
 \tag{O17}
\]

The joint image of \(\mu_n\) under (X_0,X_n,\(S_n\)) converges weakly to \(\nu\) in (O4),
and has uniformly bounded exponential moments of every fixed order in \(S_n\).
This follows from the tilted matrix formula

\[
 \int_{\{i,j\}}e^{t\cdot S_n}\,d\mu_n
 =e^{-\sqrt n t\cdot Q^*}
       [A(t/\sqrt n)^n]_{ij}/\rho^n,\qquad t\in L,
 \tag{O18}
\]

where \(A(\theta)_{ij}=A_{ij}e^{\theta_{ij}}\). Perron expansion and the analytic Taylor
expansion of \(\log\rho(\theta)\) give \(B_{ij}\exp(t^\top\Sigma t/2)\) in the limit. Bounds
for the finitely many sign vectors in a basis of L imply exponential bounds
for \(\|S_n\|\). Uniformity here concerns fixed t and fixed graph, not growing
t without restriction.

**Lemma O3 (all-position marginal expansion).** Suppose each \(F_{ij}\) is a
strictly positive function on L of the form a positive constant plus a
smooth compactly supported function. Suppose F satisfies (O5), with h fixed.
Define the probability law

\[
 dM_n=Z_n^{-1}F_{X_0X_n}(S_n)d\mu_n,
 \quad Z_n=\int F_{X_0X_n}(S_n)d\mu_n.
 \tag{O19}
\]

Let \(m_n=\lceil c\log n\rceil\), with c sufficiently large depending only on A. Then

\[
 Z_n=1+O(n^{-1/2}),\qquad
 M_n(X_0=i)=\pi_i+O(n^{-1/2}),
 \tag{O20}
\]

uniformly over k and allowed e,

\[
 M_n(e\text{ at }k)=Q_e^*+O(n^{-1/2}),
 \tag{O21}
\]

and whenever \(m_n\le k\le n-m_n\),

\[
 M_n(e\text{ at }k)=Q_e^*+h_e/\sqrt n+O(n^{-1}).
 \tag{O22}
\]

The constants may depend on the chosen smooth F. The same conclusions hold
if a positive constant is replaced by the endpoint-dependent Parry density
\(l_i r_j\), since this is just a positive constant in z for each endpoint pair.

**Proof, including the uniformity in position.** We spell out the relevant
matrix expansions because an ordinary CLT alone does not imply (O22).
Choose coordinates on L. For a smooth compactly supported function f, its
Fourier transform is rapidly decreasing. Each expectation is the integral
of its Fourier transform against (O18) at t replaced by it. Constants are
handled directly by the same formulas at t=0. Let lambda(theta), r(theta),
l(theta) be the analytic simple Perron eigenvalue and normalized analytic
eigenvectors near zero, continued to a complex neighborhood. Uniformly in
that neighborhood,

\[
 A(\theta)^a=\lambda(\theta)^a
   \{r(\theta)l(\theta)^T+R_a(\theta)\},
 \quad\|R_a(\theta)\|\le K\tau^a,\quad0\lt \tau\lt 1.
 \tag{O23}
\]

At \(\theta=it/\sqrt n\), centering and Taylor expansion give

\[
 e^{-i\sqrt n t\cdot Q^*}
  (\lambda(it/\sqrt n)/\rho)^n
 =e^{-t^T\Sigma t/2}
  \{1+O((|t|+|t|^3)/\sqrt n)+O(n^{-1}\operatorname{poly}(|t|))\}.
 \tag{O24}
\]

Here and below such estimates can first be used on \(|t|\le n^{1/12}\).
Positive definiteness of \(\Sigma\) yields an integrable \(\exp(-c|t|^2)\) bound
there after reducing the fixed complex neighborhood. On its complement,
rapid Fourier decay and the elementary bound on the absolute value of a
finite-measure characteristic function make the contribution \(O(n^{-N})\)
for any desired fixed N, by choosing sufficiently many integrations by
parts. The same holds with an inserted edge indicator. This justifies
termwise integration and the stated \(O(n^{-1/2})\) and \(O(n^{-1})\) remainders.

For an edge e=(a,b) at position k, the tilted entry is exactly

\[
 [A(\theta)^{k-1}]_{ia}\,A(\theta)_{ab}
          [A(\theta)^{n-k}]_{bj}.
 \tag{O25}
\]

If both \(k-1\text{ and }n-k\) are at least \(m_n-1\), insert (O23) on both sides.
The result is \(\lambda(\theta)^n B_{ij}(\theta)Q_e(\theta)\), up to a relative
\(O(\tau^{m_n-1})\) remainder, where

\[
 B_{ij}(\theta)=r_i(\theta)l_j(\theta),\qquad
 Q_{ab}(\theta)=l_a(\theta)A(\theta)_{ab}r_b(\theta)/\lambda(\theta).
\]

Because \(Q(\theta)=\nabla\log\lambda(\theta)\),

\[
 Q_e(\theta)=Q_e^*+(\Sigma\theta)_e+O(|\theta|^2).
 \tag{O26}
\]

In (O26) theta belongs to L and \(\Sigma\) is viewed as the full covariance
operator with range in L. The mass term Q_e^* is exactly Q_e^* Z_n, up to
the exponentially small spectral remainder. Fourier inversion and Gaussian
integration by parts identify the first-order remainder as

\[
 n^{-1/2}\sum_{ij}B_{ij}
  \int(\Sigma\nabla F_{ij})_e\,d\gamma_\Sigma
 =n^{-1/2}\sum_{ij}B_{ij}\int z_e F_{ij}(z)\,d\gamma_\Sigma
 =h_e/\sqrt n.
 \tag{O27}
\]

Choose c with \(\tau^{m_n-1}=O(n^{-2})\). Dividing by Z_n proves (O22).

For \(k\le n/2\) only the suffix is necessarily long. Introduce the analytic
stochastic normalization

\[
 P(\theta)_{ab}=A(\theta)_{ab}r_b(\theta)
                  /(\lambda(\theta)r_a(\theta)).
\]

Formula (O25), with the long suffix replaced by its Perron term, becomes

\[
 \lambda(\theta)^n B_{ij}(\theta)
      [P(\theta)^{k-1}]_{ia}P(\theta)_{ab}.
 \tag{O28}
\]

The powers \(P(\theta)^a\) are uniformly bounded and uniformly Lipschitz in
theta, independently of a. Indeed their spectral decomposition is a
stationary projection plus an exponentially decaying remainder; the
derivative of the remainder is bounded by \(K(a+1)\tau^a\). At \(\theta=0\) the
Fourier integral of (O28), to leading order, is

\[
 \sum_i\left(\sum_j B_{ij}\int F_{ij}\,d\gamma_\Sigma\right)
       [(P^*)^{k-1}]_{ia}P^*_{ab}
 =\sum_i\pi_i[(P^*)^{k-1}]_{ia}P^*_{ab}=Q^*_{ab}.
 \tag{O29}
\]

All differences in the factors of (O28) cost \(O(n^{-1/2})\) after Fourier
integration, uniformly in k. This proves (O21) for the first half. For the
second half use the reversed Parry chain and the column condition in (O5).
The endpoint assertion (O20) follows directly from (O18), as does the
normalizer assertion. ∎

Technical note: the \(O(|t|^3/\sqrt n)\) expansion in (O24) must not be integrated
over all t without truncation. The Fourier cutoff and rapid-decay argument
are part of the proof. One may also use a smaller \(n^\epsilon\) cutoff; the
precise exponent 1/12 has no significance.

### 15.4. Smooth strictly positive feasible approximants

**Lemma O4.** For every feasible density in (O5) of finite objective and
every \(\epsilon\)>0 there is a feasible F satisfying the hypotheses of O3 with
objective within \(\epsilon\) of the infimum in (O6). At infinity the assertion
means \(\max_{ij}\|F_{ij}\|_\infty\le C(h)+\epsilon\).

**Proof.** First construct a bounded feasible density with a strictly
positive lower bound in every endpoint cell. Choose endpoint masses
\(R_{ij}=\pi_i\pi_j\). A Gaussian density with a prescribed finite mean h can be
chosen bounded and positive below: mix a small amount of density one with
a suitable halfspace-conditioned density whose mean compensates the
mixture. For h=0 use density one. Rotational symmetry gives the specified
vector direction. Multiplying the scalar density by \(R_{ij}/B_{ij}\) gives the
required endpoint conditions and mean. Call this density g.

Mix an arbitrarily small positive amount of g into an optimizer or a
near-minimizer. The result remains exactly feasible and has a fixed positive
lower bound. Its \(L^\alpha\) norm or cap differs arbitrarily little from the
optimum by the triangle inequality or convexity of the cap.

Next approximate this density by constants plus smooth compactly supported
functions. At finite \(\alpha\) use truncation and ordinary smoothing in \(L^\alpha\)
of the Gaussian measure. The Gaussian coordinate functions belong to the dual
\(L^\beta\) space, so all required moments converge. At infinity use bounded
smoothing and cutoff to a fixed positive constant. The cap increases by
an arbitrarily small amount, and mass and first moments converge by bounded
convergence and Gaussian tail integrability. The positive lower bound can
be retained throughout.

Finally correct the finitely many remaining endpoint and Gaussian mean
errors by smooth bumps. There are \(2|V|-1\) independent row and column mass
constraints and \(\dim L\) independent mean constraints. Their indicator and
affine coordinate functions are linearly independent on \(V^2\times L\) after
removing one redundant column constraint. Hence finitely many evaluation
vectors span this space. Choose small smooth bumps about these evaluation
points. Their moment matrix is invertible when their supports are small
enough. Solve that fixed linear system for the small discrepancies. The
correction coefficients tend to zero, so positivity and the near-optimal
norm or cap are preserved. The corrections are compactly supported smooth
functions. ∎

### 15.5. Proof of the joint critical law

For any legal path probability P_n, its density f_n relative to \(\mu_n\) satisfies

\[
 n\log\rho-H_\alpha(P_n)
  ={1\over\alpha-1}\log\int f_n^\alpha\,d\mu_n,
 \qquad
 n\log\rho-H_\infty(P_n)=\log\|f_n\|_\infty.
 \tag{O30}
\]

The exact edge constraints imply endpoint marginals \(\pi_n\) and mean
\(\mathbb E_{P_n}S_n=h_n\). By conditional expectation given the endpoints and \(S_n\),
the power norm or cap can only decrease. Thus the original optimization is
bounded below by the finite-dimensional moment problem for the joint image
of \(\mu_n\). Its constraint vector tends to \((\pi,\pi,h)\), and that reference
measure tends to \(\nu\) by (O18).

For completeness this gives the correct lower limit without any assumed
convergence of optimal multipliers. At finite \(\alpha\), a bounded sequence of
power objectives is uniformly integrable against bounded tests by Hölder;
the exponential-moment control of \(\mu_n\) also gives uniform integrability of
the weighted first moments. Along a weakly convergent subsequence of the
induced probability measures, the limiting measure has the required
endpoint masses and mean. The convex variational formula

\[
 \int f^\alpha d\nu
 =\sup_{g\in C_b}\left\{\alpha\int g\,dP
                -(\alpha-1)\int(g_+)^{\alpha/(\alpha-1)}d\nu\right\}
 \tag{O31}
\]

shows absolute continuity and lower semicontinuity of the power integral.
Here one may first take compactly supported continuous g and then increase
the truncation; finite endpoint cells cause no issue. Consequently the
liminf objective is at least \(V_\alpha(h)\). If the objectives are unbounded
the assertion is immediate. At infinity, a bounded sequence of caps gives
\(P_n\le C_n\mu_n\). Weak limits preserve this inequality, and uniform Gaussian
tails preserve the mean; hence the limiting cap is at least C(h).

For the upper limit choose a smooth strictly positive F from O4. Apply O3
to M_n in (O19) and let T_n be the stationary Markov law with edge flow \(Q_n\).
For the reference P in O2 take the stationary Parry path law. Its density
relative to \(\mu_n\) is exactly

\[
 dP/d\mu_n=l_{X_0}r_{X_n}.
 \tag{O32}
\]

Since F is uniformly positive and bounded, M_n/P is bounded below by a
positive \(\eta\), independently of sufficiently large n. The mismatch \(\epsilon_n\)
in (O9) tends to zero. More explicitly, (O20)--(O22) give

\[
 \epsilon_n^2
 \le K_F\{(\log n)/n+\|h_n-h\|^2+n^{-1}\}.
 \tag{O33}
\]

There are \(O(\log n)\) boundary positions with \(O(n^{-1/2})\) error, and \(n-O(\log n)\)
bulk positions with error \((h_n-h)/\sqrt n+O(n^{-1})\). The initial error is
\(O(n^{-1/2})\); all reference edge and vertex probabilities have fixed positive
lower bounds. This proves (O33).

Lemma O2 supplies u_n with uniform norm \(O(\epsilon_n)\), and

\[
 d\widetilde M_n=dM_n+u_n\,dP
 \tag{O34}
\]

is nonnegative for large n and has every edge law exactly \(Q_n\). Relative to
\(\mu_n\) its density differs from that of M_n by at most
\(\max_{ij}(l_i r_j)\|u_n\|_\infty=o(1)\). The total mass of \(\mu_n\) is bounded by
(O17), so this also gives an o(1) error in every fixed \(L^\alpha\) norm. By
(O18)--(O20), the objective of M_n converges to that of F. Let the
approximation tolerance in O4 decrease after taking \(n\to\infty\). This
proves the matching upper limit and O1. The construction of T_n is only
used to define consistent target moments; it is not mixed into the final
law and its possibly large path cap is irrelevant. ∎

### 15.6. Finite-dimensional descriptions

Write s as in (O8), and use scalar \(Z\sim N(0,1)\).

For finite \(\alpha\) let \(\beta=\alpha/(\alpha-1)\). The limiting power optimum is
the concave dual maximum

\[
 V_\alpha(s)=\max_{a,b,c}\left\{
  \sum_i\pi_i a_i+\sum_j\pi_j b_j+cs
  -(\alpha-1)\alpha^{-\beta}
       \sum_{ij}B_{ij}E(a_i+b_j+cZ)_+^\beta\right\}.
 \tag{O35}
\]

There is the harmless gauge \(a_i\mapsto a_i+t,\ b_j\mapsto b_j-t\). At a maximizer,
the unique primal density is

\[
 f_{ij}(z)=\alpha^{-1/(\alpha-1)}
              (a_i+b_j+cz)_+^{1/(\alpha-1)}.
 \tag{O36}
\]

To justify dual attainment, the attainable vector of positive row and column
masses and a finite mean has an open neighborhood in the affine hyperplane
of equal total row and column mass. The power value is convex and finite
on that neighborhood: positive endpoint masses and Gaussian exponential
tilts produce finite power integrals for all nearby vectors. Its supporting
hyperplane gives Lagrange multipliers. The scalar convex conjugate of
\(x^\alpha\text{ on }x\ge0\) is \((\alpha-1)\alpha^{-\beta}(t_+)^\beta\), yielding (O35).
Strict convexity gives the unique primal density. These facts are classical
finite-moment convex duality; their application identifies this graph limit,
not a new general duality theorem.

For order infinity put \(I(u)=\phi(\Phi^{-1}(u))\) for \(0\lt u\lt 1\) and \(I(0)=I(1)=0\).
It is strictly concave and symmetric. Let \(\Pi(\pi,\pi)\) be the endpoint transport
polytope and

\[
 C_0=\min_{R\in\Pi(\pi,\pi)}\max_{ij}{R_{ij}\over B_{ij}}
     =\max_{I_0,J_0\ne\varnothing}
        { (\pi(I_0)+\pi(J_0)-1)_+
          \over r(I_0)l(J_0)}.
 \tag{O37}
\]

The max-flow expression is the central result of Section 14, with vertex subsets
I_0,J_0 distinguished from the scalar function I. For \(C\ge C_0\) define

\[
 M(C)=\max_{\substack{R\in\Pi(\pi,\pi)\\0\le R_{ij}\le C B_{ij}}}
          C\sum_{ij}B_{ij}
              I\left({R_{ij}\over C B_{ij}}\right).
 \tag{O38}
\]

**Theorem O5 (exact cap profile).**

\[
 C(s)=\min\{C\ge C_0:s\le M(C)\}.
 \tag{O39}
\]

M is continuous on \([C_0,\infty)\), strictly increasing there, and unbounded.
Thus \(C(s)=C_0\) for \(0\le s\le M(C_0)\), and for larger s its value is the unique
solution \(M(C)=s\). This is a finite-dimensional concave maximization plus
a scalar monotone inversion, even though the original problem has one
constraint per edge per position.

**Proof.** Fix a cap C and endpoint masses R. In a cell with reference
weight B, mass R and density between zero and C, the maximal normal first
moment is achieved by filling the upper Gaussian tail, and equals

\[
 C B\phi\left(\Phi^{-1}(R/(CB))\right).
\]

This follows directly from the threshold comparison
\(\mathbb E[(Z-t)(f-C\mathbf1_{\{Z>t\}})]\le0\) with the threshold chosen for the prescribed mass.
The reflected tail minimizes the first moment. Interpolating the two
densities gives every intermediate mean without increasing the cap or
changing mass. Independent cell choices and then maximization over R
give exactly (O38)--(O39).

Right continuity at \(C_0\), and at every \(C>C_0\), follows by retaining a
maximizing coupling at the limiting cap for one inequality and by compactness
of the transport polytope for the reverse inequality. For left continuity,
fix \(C>C_0\), a maximizing coupling \(R_C\) at cap \(C\), and any coupling
\(R_0\) feasible at cap \(C_0\). For \(C_0\lt C'\lt C\), set

\[
 t={C'-C_0\over C-C_0},\qquad
 R'=tR_C+(1-t)R_0.
\]

The row and column constraints are preserved and
\(R'_{ij}\le[tC+(1-t)C_0]B_{ij}=C'B_{ij}\). Thus \(R'\) is feasible at
\(C'\), and \(R'\to R_C\) as \(C'\uparrow C\). Continuity of the objective
in both the positive cap and the coupling gives
\(\liminf_{C'\uparrow C}M(C')\ge M(C)\). The reverse inequality follows
from inclusion of the sets of admissible capped densities, or directly from
the moment characterization above. This proves left continuity throughout
\((C_0,\infty)\); only right continuity is required at \(C_0\).

For fixed positive R, the function
\(CBI(R/(CB))\) is strictly increasing once \(C\ge R/B\): its derivative for
interior ratios is \(B[I(u)-uI'(u)]>0\), by the elementary Gaussian Mills
inequality, and its value rises from zero at u=1. Therefore keeping an
optimizer R fixed proves strict increase of M as C increases. At least one
cell has positive R. Finally any fixed positive coupling R gives
\(M(C)\to\infty\), since \(I(u)\sim u\sqrt{2\log(1/u)}\) as u down to zero. ∎

**Corollary O6 (exact plateau criterion).** The plateau radius M(C_0) is
zero if and only if the capped endpoint transport polytope at C_0 consists
of a single matrix and every entry of that matrix is either zero or
\(C_0B_{ij}\).

Indeed \(I(u)>0\) precisely for \(0\lt u\lt 1\). Hence \(M(C_0)=0\) precisely when every
feasible matrix has only entries at these extremes. If two different such
matrices were feasible, their midpoint would have an interior entry.
Conversely a single all-extreme matrix gives zero. This criterion is
finite and exact; graph irregularity alone does not imply a plateau.

### 15.7. Constant outdegree graphs: an explicit flat critical window

Suppose every row of A has exactly d ones. Then \(\rho=d,\ r=\mathbf1,\ l=\pi\), where
\(\pi\) is the stationary law of A/d. Thus \(B_{ij}=\pi_j\). Row capacities imply
\(C_0\ge\max_i\pi_i\). The independent endpoint coupling \(R_{ij}=\pi_i\pi_j\) attains
this bound, so \(C_0=\pi_{\max}\).

Moreover for each fixed row i, Jensen's inequality for the strictly concave
I gives

\[
 \sum_j\pi_j I(R_{ij}/(C\pi_j))
 \le I\left(\sum_jR_{ij}/C\right)=I(\pi_i/C).
\]

Equality holds simultaneously for \(R_{ij}=\pi_i\pi_j\), which also has the
required column sums. Consequently

\[
 M(C)=C\sum_i I(\pi_i/C),\qquad C\ge\pi_{\max}.
 \tag{O40}
\]

If \(\pi\) is nonuniform, at least one \(\pi_i\) is strictly between zero and \(\pi_{\max}\),
so the plateau radius is strictly positive. If \(\pi\) is uniform the radius is
zero and \(C(s)=e^{G_\infty(s)}/|V|\), with the usual scalar Gaussian cap
profile \(G_\infty\). This special equality does not extend to nonuniform \(\pi\).

**Explicit example.** Take

\[
 A=\begin{pmatrix}1&1&0\\1&0&1\\1&1&0\end{pmatrix}.
 \tag{O41}
\]

The graph is strongly connected and has a self-loop, so is primitive. Its
outdegree is two and direct solution of \(\pi\) A=2pi gives

\[
 \pi=(1/2,1/3,1/6),\qquad C_0=1/2,\qquad
 M(C_0)=I(1/3)=\phi(\Phi^{-1}(1/3))>0.
 \tag{O42}
\]

For every sequence \(h_n\to h\) in its circulation tangent space with

\[
 (h^T\Sigma^{-1}h)^{1/2}\le\phi(\Phi^{-1}(1/3)),
\]

the exact open-path min-entropy optimum satisfies

\[
 J^{\mathrm{open}}_{\infty,n}(Q^*+h_n/\sqrt n)
     =n\log2+\log2+o(1).
 \tag{O43}
\]

The central constant persists throughout a full, positive-radius ellipsoid
of critical perturbations. In contrast, the cyclic optimum has deficit
\(G_\infty(s)>0\) for every \(s>0\). Thus neither copying the cyclic constant nor
adding the central open-path constant to it gives the open-path answer.

The ellipsoid can be written without computing a covariance matrix. On the
circulation tangent space, differentiation of the conditional entropy gives

\[
 h^T\Sigma^{-1}h
  =\sum_{e\in E}{h_e^2\over Q_e^*}
      -\sum_i{(\sum_jh_{ij})^2\over\pi_i}.
 \tag{O42a}
\]

This is the inverse-Hessian identity from the cyclic proof in Section 13, or follows
by differentiating the entropy--Perron duality twice. For the explicit graph,
list the allowed edges as (11,12,21,23,31,32) and set

\[
 h=(-2x-3y-2z,\ x+y,\ x,\ y+z,\ y,\ z).
\]

These are exactly all stationary tangent vectors. Their squared radius is

\[
 s^2=21x^2+42xy+18xz+41y^2+26yz+17z^2.
 \tag{O42b}
\]

The symmetric matrix has leading principal minors 21, 420, and 5184, so is
positive definite. Thus the nontrivial flat region in (O43) is the explicit
ellipsoid defined by the right side of (O42b) being at most
[phi(Phi^{-1}(1/3))]^2. No numerical estimate is needed for its positivity.

All local laws in (O43) remain exactly specified. The plateau is an
asymptotic constant-term statement; it does not say the finite-n optimum
is exactly unchanged or that deviations larger than n^{-1/2} are free.

### 15.8. Golden-mean graph: no plateau but strictly different onset

This example is included to delimit the plateau criterion and to give a
second explicit consequence. Set

\[
 A=\begin{pmatrix}1&1\\1&0\end{pmatrix},\quad
 \varphi=(1+\sqrt5)/2,\quad D=\varphi^2+1.
\]

Choose \(r=(\varphi,1),\ l=r/D\). Then

\[
 B=D^{-1}\begin{pmatrix}\varphi^2&\varphi\\\varphi&1\end{pmatrix},
 \qquad \pi=(\varphi^2/D,1/D).
 \tag{O44}
\]

The cut \(I_0=J_0=\{1\}\) in (O37) gives \(C_0\ge1/\varphi\). Equality is attained
by the transpose stationary edge matrix \(R_{ij}=C_0B_{ij}A_{ji}\). This is the
unique capped coupling at C_0: the cut forces \(R_{11}=C_0B_{11}\text{ and }R_{22}=0\),
after which the other entries are fixed and also saturated. Therefore
\(M(C_0)=0\), despite the graph's nonuniform Perron data.

Every coupling can be parametrized by \(u=R_{22}\):

\[
 R_{11}=2\pi_1-1+u,\quad R_{12}=R_{21}=\pi_2-u,\quad R_{22}=u.
\]

At \(C=C_0+\delta\) and for all sufficiently small \(\delta>0\) the cap constraints
are exactly \(0\le u\le\delta B_{11}\). The Gaussian boundary asymptotic
\(I(x)\sim x\sqrt{2\log(1/x)},\ I(1-x)=I(x)\), implies, uniformly over this interval,

\[
 M(C_0+\delta)
   \sim K\delta\sqrt{2\log(1/\delta)},\qquad
 K=3B_{11}+2B_{12}.
 \tag{O45}
\]

Here the four small masses that contribute are
\(\delta B_{11}-u,\ \delta B_{12}+u,\ \delta B_{12}+u,\ u\). Their sum is
\(\delta(B_{11}+2B_{12})+2u\), maximized at \(u=\delta B_{11}\). Uniformity of the displayed
asymptotic follows by splitting a coefficient a in \(x=a\delta\) into
\(a\ge\eta\text{ and }a\lt \eta\), using the usual tail asymptotic on the first set and
then sending \(\eta\) down to zero; \(x\sqrt{\log(1/x)}\) is uniformly controlled
on the second set. This also covers exact zero masses.

Monotone inversion in (O39) and log expansion therefore yield

\[
 \log C(s)-\log C_0
   \sim (5-2\sqrt5)\,{s\over\sqrt{2\log(1/s)}}
       \qquad(s\downarrow0).
 \tag{O46}
\]

Indeed \(1/(C_0K)=5-2\sqrt5\). The cyclic scalar profile has the same scale
but coefficient one, since \(G_\infty(s)\sim s/\sqrt{2\log(1/s)}\). Thus even
when the plateau radius is zero, the endpoint transport can change the
leading critical onset coefficient strictly. The two successive limits
are \(n\to\infty\) at each fixed h, followed by \(s\to0\); no uniform diagonal
limit in shrinking \(s=s_n\) is claimed here.

### 15.9. Scope and attribution

The preceding results supply the uniform bounded-remainder law, the cyclic
Gaussian profile, and the exact central endpoint transport constant. The
Gaussian truncated-power optimization, bounded-density mean regions, and
finite transport cap formula use established convex duality and max-flow
principles. The new theorem is their joint, nonfactorizing open-path limit
under all exact positionwise edge laws, made feasible by O2--O4. The explicit
plateau (O43) and the golden-mean onset (O46) are consequences of this joint
limit and cannot be deduced by adding the two earlier constants.

The graph, positive Parry flow, and Rényi order in the critical-limit theorem
of this section are fixed. This critical-limit theorem does not cover growing
memory, reducible or periodic supports, vanishing allowed-edge probabilities,
or \(\alpha\) tending to one with \(n\). The exact correction uses
finite-dimensional duality and proves existence; it is not a polynomial
algorithm on the exponentially large path space. Sections 11–12 separately
establish exact zero-error coding under their stated graph and positive-entropy
conditions. Efficient encoding and state complexity bounds remain outside
the scope of the paper.

## Appendix A. Exact adjacent marginals from cyclic types

Let \(G=(V,E)\) be a fixed finite directed graph with a primitive \(0\)-\(1\) adjacency matrix. Self-loops are allowed, and parallel edges are absent. Write \(v=|V|\), \(m=|E|\), and assume \(d=m-v>0\). Fix \(\delta>0\) such that the following set is nonempty:

\[
\mathcal F_{G,\delta}
=\left\{Q\in\mathbb R^E:
Q_e\ge\delta,\quad \sum_eQ_e=1,\quad
\sum_{j:ij\in E}Q_{ij}=\sum_{j:ji\in E}Q_{ji}\ \ (i\in V)\right\}.
\tag{A.1}
\]

For \(Q\in\mathcal F_{G,\delta}\), define

\[
\pi_i=\sum_jQ_{ij},\qquad
P_{ij}=Q_{ij}/\pi_i\quad(ij\in E),\qquad
c_{ij}=-\log P_{ij},\qquad
h(Q)=\sum_{ij\in E}Q_{ij}c_{ij}.
\tag{A.2}
\]

All logarithms are natural. Let \(\Gamma^G_n(Q)\) be the distributions on legal paths \((X_0,\ldots,X_n)\) such that

\[
\mathbb P\{(X_{t-1},X_t)=(i,j)\}=Q_{ij}
\quad\text{for every }t\in\{1,\ldots,n\},\ ij\in E.
\tag{A.3}
\]

Let \(\sigma^2(Q)\) be the asymptotic variance per transition of the edge score \(c\) under the stationary Markov chain \((\pi,P)\).

**Proposition A.1.** There are finite constants \(C=C(G,\delta)>0\) and \(n_0=n_0(G,\delta)\) such that, for every \(Q\in\mathcal F_{G,\delta}\) and every integer \(n\ge1\), there is a law \(\nu_{n,Q}\in\Gamma^G_n(Q)\) satisfying

\[
\|\nu_{n,Q}\|_\infty
\le C\sqrt{1+n\sigma^2(Q)}\,e^{-nh(Q)}.
\tag{A.4}
\]

For every \(n\ge n_0\), the law can be chosen to satisfy \(X_n=X_0\) surely and to be invariant under cyclic shifts of its first \(n\) coordinates. Thus the same construction supplies a cyclic law with exact target \(Q\), for every sufficiently large length and for every real-valued target in the compact interior (A.1).

Consequently, the same law gives, simultaneously for all \(1\lt \alpha\le\infty\),

\[
\max_{\nu\in\Gamma^G_n(Q)}H_\alpha(\nu)
\ge nh(Q)-\tfrac12\log(1+n\sigma^2(Q))-C'(G,\delta).
\tag{A.5}
\]

Proposition A.1 gives the achievability estimate with exact adjacent marginals. The matching converse is developed in Appendix B. The cyclic Markov type enumeration used below is classical [9].

### A.1. The circulation lattice and a total-one integer anchor

Let \(\partial:\mathbb R^E\to\mathbb R^V\) denote the incidence map with

\[
(\partial z)_i=\sum_jz_{ij}-\sum_jz_{ji}.
\]

Set

\[
E_0=\{z:\partial z=0,\ \mathbf1^Tz=0\},\qquad
E_n=\{x:\partial x=0,\ \mathbf1^Tx=n\},\qquad
\Lambda=E_0\cap\mathbb Z^E.
\tag{A.6}
\]

Because the graph is strongly connected, \(\ker\partial^T\) consists of the constant vertex functions: the equation \(a_i-a_j=0\) on every directed edge forces equality along directed paths. Hence \(\operatorname{rank}\partial=v-1\). The total-mass functional does not vanish on \(\ker\partial\), since a directed cycle is a circulation with positive total. Therefore \(\dim E_0=m-v=d\).

The equations defining \(E_0\) have integer coefficients. Gaussian elimination over the rationals gives a rational basis, and clearing denominators gives \(d\) linearly independent elements of \(\Lambda\). Thus \(\Lambda\) is a full-rank lattice in \(E_0\). Fix a lattice basis \(\lambda_1,\ldots,\lambda_d\), and let

\[
W u=\sum_{a=1}^du_a\lambda_a,\qquad
R_G=\sum_{a=1}^d\|\lambda_a\|_2,\qquad
J_G=\sqrt{\det(W^TW)}.
\tag{A.7}
\]

Only a real basis consisting of integer circulations is actually required; replacing \(\Lambda\) by the full-rank sublattice generated by such a basis would give the same argument with different graph-dependent constants.

There is an integer circulation \(b\) with total mass one. Indeed, choose \(k\) with \(A^k>0\). Strong connectivity implies that every column of \(A\) has a positive entry, so \(A^{k+1}=A^kA>0\). At a fixed vertex there are closed walks of lengths \(k\) and \(k+1\). If their edge-count vectors are \(b_k\) and \(b_{k+1}\), then

\[
b=b_{k+1}-b_k\in\mathbb Z^E,\qquad
\partial b=0,\qquad \mathbf1^Tb=1.
\tag{A.8}
\]

The circulation \(b\) may have negative coordinates. Equivalently, the gcd-one cycle-length condition and a Bezout combination produce such a signed circulation. For every integer \(n\),

\[
E_n=nb+E_0,\qquad E_n\cap\mathbb Z^E=nb+\Lambda.
\tag{A.9}
\]

**Lemma A.1 (Unbiased rounding within the affine circulation space).**

For every \(x\in E_n\), there is an integer circulation \(N\in E_n\cap\mathbb Z^E\) such that

\[
\mathbb E[N\mid x]=x,\qquad \|N-x\|_2\le R_G.
\tag{A.10}
\]

Moreover, if a random \(X\in E_n\) has density at most \(M\) with respect to Euclidean \(d\)-volume, applying this rounding conditionally gives

\[
\sup_{N_*}\mathbb P\{N=N_*\}\le 2^dJ_G M.
\tag{A.11}
\]

**Proof.** Write \(x=nb+Wu\). Independently over \(a\), let

\[
K_a=\lfloor u_a\rfloor+B_a,
\qquad
\mathbb P\{B_a=1\mid x\}=u_a-\lfloor u_a\rfloor,
\qquad N=nb+WK.
\tag{A.12}
\]

Then \(\mathbb E[K_a\mid x]=u_a\), every output lies in \(nb+\Lambda\), and \(|K_a-u_a|\le1\). These facts prove (A.10). Whenever \(N=N_*\) can occur, \(x\) lies in the translate \(N_*+W[-1,1]^d\), whose Euclidean volume is \(2^dJ_G\). Integrating the conditional probability of this output, which is at most one, over that set gives (A.11). This reasoning remains valid at integer coordinates and at cell boundaries. ∎

Nonnegativity is imposed after this affine rounding lemma, by keeping the inputs and outputs a uniform distance inside the positive orthant.

### A.2. A symmetric slab and its rounded count distribution

Let \(\ell=\operatorname{Proj}_{E_0}c\) and \(L=\|\ell\|_2\). Since \(c\cdot z=\ell\cdot z\) for \(z\in E_0\), define

\[
\mathcal A_{n,Q}
=\{z\in E_0:\|z\|_2\le\sqrt n,\ |c\cdot z|\le1\}.
\tag{A.13}
\]

This is a compact, centrally symmetric set of positive \(d\)-dimensional volume, including when \(L=0\).

**Lemma A.2 (Slab-volume bound).**

There is \(a_d>0\) such that

\[
\operatorname{vol}_{E_0}(\mathcal A_{n,Q})
\ge a_d\frac{n^{d/2}}{\sqrt{1+nL^2}}.
\tag{A.14}
\]

**Proof.** If \(L=0\), use the full radius-\(\sqrt n\) ball. Otherwise choose an orthonormal coordinate system with first axis \(\ell/L\). The slab contains the product of the interval

\[
|z_1|\le \min\{\sqrt{n/2},1/L\}
\]

and the \((d-1)\)-ball of radius \(\sqrt{n/2}\). Its volume is

\[
2\,\operatorname{vol}(B_{d-1})\,(n/2)^{(d-1)/2}
\min\{\sqrt{n/2},1/L\}.
\]

Use \(\min\{1/\sqrt2,1/a\}\ge(1/\sqrt2)(1+a^2)^{-1/2}\) with \(a=\sqrt nL\). For \(d=1\), take \(\operatorname{vol}(B_0)=1\); the same calculation is an interval-length bound. ∎

Choose a fixed integer \(n_0\) so that

\[
n_0\ge \max\{1,16/\delta^2,4R_G/\delta\}.
\tag{A.15}
\]

For \(n\ge n_0\), draw \(Z\) uniformly from \(\mathcal A_{n,Q}\), put \(X=nQ+Z\in E_n\), and apply Lemma A.1. The resulting random integer count vector \(N\) satisfies

\[
\begin{aligned}
&\partial N=0,\qquad \mathbf1^TN=n,
\qquad \mathbb EN=nQ,\\
&\|N-nQ\|_2\le\sqrt n+R_G,\\
&N_e\ge n\delta-\sqrt n-R_G\ge n\delta/2>0
\quad(e\in E).
\end{aligned}
\tag{A.16}
\]

The mean identity is exact because the slab is centrally symmetric and the rounding is unbiased conditionally. No rationality restriction is imposed on \(Q\). Every count vector that occurs is positive on the whole strongly connected graph, hence has a connected Eulerian support.

As \(P_{ij}\ge Q_{ij}\ge\delta\),

\[
0\le c_e\le\log(1/\delta),\qquad
|c\cdot(N-nQ)|
\le1+\sqrt m\log(1/\delta)R_G=:B_{G,\delta}.
\tag{A.17}
\]

Combining (A.11) with (A.14) gives the count-atom bound

\[
\sup_{N_*}\mathbb P\{N=N_*\}
\le C_G\sqrt{1+nL^2}\,n^{-d/2}.
\tag{A.18}
\]

The constant does not depend on the location or orientation of the slab, the target, or the length.

### A.3. Exact indexed cyclic type counting, including periodic words

Let \(N\in\mathbb Z_{>0}^E\) be balanced with total \(n\), and put \(N_i=\sum_jN_{ij}\). Define

\[
T_N=\left\{(x_0,\ldots,x_{n-1})\in V^n:
\sum_{t=0}^{n-1}\mathbf1\{(x_t,x_{t+1\bmod n})=e\}=N_e
\ \ (e\in E)\right\}.
\tag{A.19}
\]

The elements of \(T_N\) are indexed words. They are not equivalence classes under rotation. A periodic word occurs once as its actual coordinate sequence; two shifts that give the same sequence are not counted twice.

For a root \(r\), let \(\mathcal T_r(G)\) denote the directed spanning trees oriented toward \(r\): every vertex other than \(r\) has one outgoing tree edge, and following these edges leads to \(r\). Define

\[
\tau_r(N)=\sum_{T\in\mathcal T_r(G)}\prod_{e\in T}N_e.
\tag{A.20}
\]

This is the number of such trees in the multigraph with \(N_e\) separately labeled copies of edge \(e\). Loops never belong to a spanning tree.

The enumeration is classical [9, Section 2.2, Theorem 1(i), equation (13), and Section 3.2.1]. The proof below specifies the labeled-edge multiplicities and the convention for indexed periodic words.

**Lemma A.3 (Exact cyclic type formula).**

For balanced \(N\) with strongly connected support, \(\tau_r(N)\) is independent of \(r\). Writing its common value as \(\tau(N)\),

\[
|T_N(r)|
=N_r\tau_r(N)\frac{\prod_i(N_i-1)!}{\prod_eN_e!},
\qquad
|T_N|=n\tau(N)\frac{\prod_i(N_i-1)!}{\prod_eN_e!},
\tag{A.21}
\]

where \(T_N(r)=\{x\in T_N:x_0=r\}\).

**Proof of the rooted formula.** Temporarily distinguish every copy of every edge. Consider an Euler edge sequence starting and ending at \(r\). For each vertex \(i\ne r\), mark its last departing edge. These marked edges form a tree oriented toward \(r\). Indeed, if a marked edge leads from \(i\) to another non-root vertex \(j\), the final departure time from \(j\) is strictly later than the final departure time from \(i\). Therefore the marked edges cannot contain a directed cycle, and repeatedly following them ends at the sole vertex with no marked outgoing edge, namely \(r\).

Conversely, choose a labeled tree toward \(r\). At each \(i\ne r\), order all outgoing edges with its chosen tree edge last; at \(r\), order all outgoing edges freely. Start at \(r\) and repeatedly take the next unused outgoing edge in the prescribed local order. A walk starting at \(r\) cannot become stuck at a vertex other than \(r\), by equality of its total in- and out-degrees. If it stops at \(r\) before using all edges, the unused edges form a balanced multigraph. Let \(U\) be the vertices having unused outgoing edges. The root is not in \(U\). For any \(i\in U\), its last, tree edge remains unused. Its head has an unused incoming edge, hence an unused outgoing edge by balance, and also lies in \(U\). Following tree edges then forces \(r\in U\), a contradiction. Thus the prescribed orders reconstruct an Euler sequence, and this is a bijection.

The number of labeled sequences is consequently

\[
\tau_r(N)\,N_r!\prod_{i\ne r}(N_i-1)!
=N_r\tau_r(N)\prod_i(N_i-1)!.
\tag{A.22}
\]

Each indexed vertex word starting at \(r\) has exactly \(\prod_eN_e!\) labeled lifts: independently assign the distinct labels of an edge to its occurrence positions in the word. This statement is unchanged for periodic words and for loops. Dividing (A.22) by this number proves the rooted formula.

**Equality of the tree counts and summation over roots.** Rotation permutes \(T_N\). Each word has exactly \(N_r\) coordinates equal to \(r\), so

\[
n|T_N(r)|=N_r|T_N|.
\tag{A.23}
\]

The rooted formula and (A.23), after cancelling the positive common factors, show that \(\tau_r(N)\) is the same for every root. Summing the rooted formula over \(r\) gives the second identity in (A.21). In particular, no division by an orbit size or by a presumed number of distinct rotations occurs. ∎

The directed matrix-tree theorem alternatively identifies \(\tau_r(N)\) with the principal cofactor of

\[
\mathcal L(N)=\operatorname{diag}(N_i)-[N_{ij}].
\]

For a balanced strongly connected multigraph, both row and column sums vanish and the rank is \(v-1\); its adjugate is a scalar multiple of \(\mathbf1\mathbf1^T\), also showing that all principal cofactors agree. The proof above does not need the determinant identity: the tree polynomial (A.20) already supplies all needed bounds.

**Periodic example.** With two vertices and \(N_{01}=N_{10}=2\), \(N_{00}=N_{11}=0\), the indexed words are exactly \(0101\) and \(1010\). Here \(n=4\), \(\tau=2\), and (A.21) gives \(4\cdot2/(2!\,2!)=2\). Treating every word as having four distinct rotations would be incorrect, whereas (A.21) is exact.

**Lemma A.4 (Uniform size of positive cyclic types).**

For every fixed \(\varepsilon>0\), there are positive finite constants \(a_{G,\varepsilon}\) and \(b_{G,\varepsilon}\) such that, whenever \(N\) is balanced, positive, of total \(n\), and \(p_e=N_e/n\ge\varepsilon\),

\[
a_{G,\varepsilon}n^{-d/2}e^{nh(p)}
\le |T_N|\le
b_{G,\varepsilon}n^{-d/2}e^{nh(p)}.
\tag{A.24}
\]

**Proof.** Write \(p_i=\sum_jp_{ij}\). Every spanning tree contains \(v-1\) edges, so \(\tau(N)=n^{v-1}\tau(p)\). Fix any tree toward a root; its existence follows from strong connectivity. Its product is at least \(\varepsilon^{v-1}\), while the sum of all tree products is at most the number of trees of the fixed graph. Hence \(\tau(p)\) is bounded above and below by positive constants. The same holds for \(p_i\) and \(p_e\) on the stated compact set.

Uniform Stirling bounds in (A.21) give, more explicitly,

\[
|T_N|
=(2\pi)^{-d/2} n^{-d/2} e^{nh(p)}
\frac{\tau(p)}{\sqrt{\prod_i p_i\prod_e p_e}}
\exp(O_{G,\varepsilon}(1/n)).
\tag{A.25}
\]

The power of \(n\) follows because the factorial ratio contributes \(n^{-(v+m)/2}\), and \(n\tau(N)\) contributes \(n^v\), leaving \(n^{(v-m)/2}=n^{-d/2}\). The exponential term follows from

\[
\sum_iN_i\log N_i-\sum_eN_e\log N_e=nh(p).
\]

The compact bounds on the displayed prefactor prove (A.24). ∎

### A.4. Entropy stability inside the rounded slab

Extend conditional entropy to positive edge vectors by

\[
\mathfrak h(x)=-\sum_ex_e\log x_e+\sum_i x_i\log x_i,
\qquad x_i=\sum_jx_{ij}.
\tag{A.26}
\]

On normalized vectors, this is \(h\), and

\[
\nabla\mathfrak h(Q)_e=-\log(Q_e/\pi_{\operatorname{tail}(e)})=c_e.
\tag{A.27}
\]

For every direction \(u\),

\[
D^2\mathfrak h(x)[u,u]
=-\sum_e\frac{u_e^2}{x_e}
 +\sum_i\frac{(\sum_ju_{ij})^2}{x_i}
\ge-\frac2\delta\|u\|_2^2
\tag{A.28}
\]

whenever \(x_e\ge\delta/2\). Every point on the line segment from \(Q\) to \(p=N/n\) has this lower coordinate bound by (A.16). Taylor's formula, (A.16), and (A.17) therefore imply

\[
\begin{aligned}
nh(N/n)
&\ge nh(Q)+c\cdot(N-nQ)
-\frac{\|N-nQ\|_2^2}{\delta n}\\
&\ge nh(Q)-B_{G,\delta}-\frac{(1+R_G)^2}{\delta}.
\end{aligned}
\tag{A.29}
\]

Combining this with Lemma A.4 at \(\varepsilon=\delta/2\), every count vector that the construction can output satisfies

\[
|T_N|\ge a'_{G,\delta}n^{-d/2}e^{nh(Q)}.
\tag{A.30}
\]

The score restriction controls the first-order entropy term, and the radius restriction bounds the second-order loss. Neither argument divides by \(L\) or assumes nonzero variance.

### A.5. Exact pair marginals and the maximal atom

Conditional on the rounded \(N\), choose \((X_0,\ldots,X_{n-1})\) uniformly from \(T_N\), and append \(X_n=X_0\).

For each fixed \(N\), rotation preserves \(T_N\) and its uniform law. Thus the probability of a fixed edge at a given position is independent of the position. Summing over all \(n\) positions and using the prescribed count gives

\[
\mathbb P\{(X_t,X_{t+1\bmod n})=e\mid N\}=N_e/n.
\tag{A.31}
\]

Taking expectations and using \(\mathbb EN=nQ\) proves every equality (A.3), including the final edge of the lifted path. This is full vector feasibility at each position, with no later correction or approximate marginal argument.

The map that appends the initial vertex is injective. Every output path has a unique cyclic edge-count vector, so (A.18) and (A.30) yield

\[
\|\nu_{n,Q}\|_\infty
\le C_{G,\delta}\sqrt{1+nL^2}\,e^{-nh(Q)}
\qquad(n\ge n_0).
\tag{A.32}
\]

The following comparison expresses (A.32) in terms of the asymptotic variance.

**Lemma A.5 (The variance comparison needed for achievability).**

For the stationary Markov chain above,

\[
\sigma^2(Q)\ge\delta L^2.
\tag{A.33}
\]

**Proof.** Put \(f_i=\sum_jP_{ij}(c_{ij}-h(Q))\). Then \(\pi^Tf=0\). Irreducibility implies that \(I-P\) has right kernel spanned by \(\mathbf1\), and left kernel spanned by \(\pi\), so the Poisson equation

\[
u-Pu=f
\tag{A.34}
\]

has a solution. Define

\[
a_{ij}=c_{ij}-h(Q)+u_j-u_i.
\tag{A.35}
\]

Its conditional mean given the tail vertex is zero. Therefore \(a(X_{t-1},X_t)\) are stationary martingale differences, with pairwise zero covariances and common second moment \(\sum_eQ_ea_e^2\). Moreover,

\[
\sum_{t=1}^n(c(X_{t-1},X_t)-h(Q))
=\sum_{t=1}^na(X_{t-1},X_t)+u(X_0)-u(X_n).
\tag{A.36}
\]

The last term is bounded for each fixed \(Q\). Its variance divided by \(n\), and its covariance with the martingale sum divided by \(n\), tend to zero; for the covariance use Cauchy–Schwarz and the \(O(n)\) variance of that sum. Hence

\[
\sigma^2(Q)=\sum_eQ_ea_e^2.
\tag{A.37}
\]

For every \(z\in E_0\), the constant term and the vertex coboundary have zero inner product with \(z\). Thus \(\operatorname{Proj}_{E_0}a=\operatorname{Proj}_{E_0}c=\ell\), and

\[
\sigma^2(Q)\ge\delta\|a\|_2^2\ge\delta\|\ell\|_2^2.
\]

No uniform bound on the chosen Poisson solution is needed for this one-sided comparison. ∎

Since nonemptiness of (A.1) implies \(\delta\le1\), (A.33) gives

\[
\sqrt{1+nL^2}\le\delta^{-1/2}\sqrt{1+n\sigma^2(Q)}.
\tag{A.38}
\]

Equations (A.32) and (A.38) prove (A.4) for \(n\ge n_0\).

For \(1\le n\lt n_0\), take the stationary Markov path law \(\pi_{x_0}\prod_{t=1}^nP_{x_{t-1}x_t}\), which satisfies (A.3) exactly. Its largest atom is at most one. Conditional entropy obeys \(h(Q)\le\log v\), while \(\sqrt{1+n\sigma^2(Q)}\ge1\). Consequently a uniform enlargement of the constant in (A.4) to at least \(v^{n_0}\) covers these finitely many lengths. Closure of the path is not asserted in this small-length fallback; some primitive graphs have no short closed walks at all.

Finally, for \(\alpha>1\),

\[
\sum_x\nu(x)^\alpha\le\|\nu\|_\infty^{\alpha-1},
\qquad H_\alpha(\nu)\ge H_\infty(\nu).
\]

This proves (A.5) for every stated order, using one law and a constant independent of the order. ∎

### A.6. Degenerate cases and the maximum-entropy chain

If \(\sigma^2(Q)=0\), Lemma A.5 forces \(L=0\). The slab is the full ball; all volume, rounding, and type-size bounds remain valid. The atom estimate is then \(C_{G,\delta}e^{-nh(Q)}\), without a length-dependent logarithmic loss.

For the Parry chain [11], let \(r>0\) be a right Perron vector of \(A\), with eigenvalue \(\rho\), and write

\[
P^*_{ij}=\frac{r_j}{\rho r_i}\quad(ij\in E).
\]

Its score is \(c^*_{ij}=\log\rho+\log r_i-\log r_j\), which is a constant plus a vertex coboundary. It annihilates \(E_0\), and its centered path sums telescope. Thus \(L=0\), \(\sigma^2=0\), and \(h(Q^*)=\log\rho\). Whenever the stationary Parry edge flow belongs to (A.1), the construction applies directly at that target.

If \(d=0\), strong connectivity and \(m=v\) force every vertex to have exactly one outgoing edge, so the graph is a single directed cycle. Primitivity then forces \(v=1\), with one self-loop. There is one legal path of each length, \(Q=1\), and \(h=\sigma^2=H_\alpha^*=0\). The positive-dimensional slab argument is unnecessary in this case. If primitivity is removed, a directed cycle of length greater than one illustrates why a total-one integer circulation need not exist and why closed-path feasibility cannot be demanded at every sufficiently large length.

## Appendix B. Uniform Markov converse and variance degeneracy

All logarithms are natural.

### B.1. Model and result

Let \(G=(V,E)\) have primitive \(0\)-\(1\) adjacency matrix \(A\), with no parallel edges; loops are allowed. Write \(k=|V|\), \(m=|E|\). Fix \(\delta>0\), and suppose the set

\[
\mathcal F_{G,\delta}=
\left\{Q\in\mathbb R^E:
 Q_e\ge\delta,\quad \sum_eQ_e=1,\quad
 \sum_jQ_{ij}=\sum_jQ_{ji}\text{ for every }i\right\}
\tag{B.1.1}
\]

is nonempty. Coordinates outside \(E\) are understood to be zero. For \(Q\in\mathcal F_{G,\delta}\), put

\[
\pi_i=\sum_jQ_{ij},\qquad
P_{ij}=Q_{ij}/\pi_i\quad ((i,j)\in E),\qquad
c_{ij}=-\log P_{ij},\qquad h=\sum_{ij}Q_{ij}c_{ij}.
\tag{B.1.2}
\]

Then \(\pi P=\pi\), and \(\pi_i\ge\delta\), \(P_{ij}\ge\delta\) on allowed edges. Thus \(0\le c_e\le\ell_\delta:=\log(1/\delta)\).

Let \(\Omega_n\) be the allowed paths \(x_0\ldots x_n\). Let \(\Gamma_n(Q)\) be all laws \(\nu\) on these paths satisfying

\[
\mathbb P_\nu\{(X_{t-1},X_t)=e\}=Q_e,
\qquad e\in E,\quad 1\le t\le n.
\tag{B.1.3}
\]

There is no Markov or mixing requirement on \(\nu\). The stationary Markov law

\[
R_{n,Q}(x_0^n)=\pi_{x_0}\prod_{t=1}^nP_{x_{t-1}x_t}
\tag{B.1.4}
\]

belongs to \(\Gamma_n(Q)\). Define the asymptotic variance under this reference chain by

\[
\sigma^2(Q)=\lim_{n\to\infty}\frac1n
\operatorname{Var}_{R_{n,Q}}
 \left(\sum_{t=1}^nc_{X_{t-1}X_t}\right).
\tag{B.1.5}
\]

Existence of the limit is proved below.

**Theorem B.1.** For every fixed \(1\lt \alpha\le\infty\), there is a finite constant \(C_{G,\delta,\alpha}\) such that, simultaneously for every \(n\ge1\) and \(Q\in\mathcal F_{G,\delta}\),

\[
\max_{\nu\in\Gamma_n(Q)}H_\alpha(\nu)
\le H(\pi)+nh(Q)
 -\frac12\log\bigl(1+n\sigma^2(Q)\bigr)
 +C_{G,\delta,\alpha}.
\tag{B.1.6}
\]

Since \(H(\pi)\le\log k\), this gives the converse with leading term \(nh(Q)\). The constants remain uniform as \(\sigma^2(Q)\to0\), including arbitrary target sequences \(Q=Q_n\).

If the graph is a single vertex with its loop, its only path law has \(Q=P=1\), \(h=\sigma^2=0\), and \(H_\alpha=0\); the conclusion is exact. For the remaining proof assume \(m\ge2\).

### B.2. The correct projected score

Let \(B:\mathbb R^E\to\mathbb R^V\) be the incidence map

\[
(Bz)_i=\sum_jz_{ij}-\sum_jz_{ji},
\]

and define the tangent space of normalized stationary flows by

\[
E_0=\ker B\cap\mathbf1^\perp,
\qquad
v=\operatorname{proj}_{E_0}c,
\qquad L=\|v\|_2.
\tag{B.2.1}
\]

Euclidean orthogonality gives

\[
E_0^\perp=\operatorname{span}\{\mathbf1\}+\operatorname{im}B^T,
\qquad
c_{ij}=a+b_i-b_j+v_{ij}.
\tag{B.2.2}
\]

Fix the additive ambiguity in \(b\) by \(\sum_i b_i=0\). The decomposition is unique: \(B^T\) has kernel consisting of constants because the graph is strongly connected, and \(\mathbf1\notin\operatorname{im}B^T\), as summing \(1=b_i-b_j\) around a directed cycle would be impossible. The inverse of this fixed finite-dimensional linear map is bounded. Consequently, for a constant \(C_G^{\mathrm{dec}}\),

\[
|a|+\|b\|_\infty
\le C_G^{\mathrm{dec}}\|c\|_2
\le C_G^{\mathrm{dec}}\sqrt m\,\ell_\delta.
\tag{B.2.3}
\]

This is an endpoint bound, not a bound by \(L\). It is important not to assert \(b=O(L)\): a nonconstant coboundary can remain when \(L=0\).

Since \(BQ=0\),

\[
h=a+\bar v,\qquad \bar v:=\sum_eQ_ev_e.
\tag{B.2.4}
\]

### B.3. Asymptotic variance versus \(L^2\)

Choose once and for all \(r\ge1\) such that \(A^r\) is strictly positive. Then

\[
(P^r)_{ij}\ge\delta^r\quad\text{for all }i,j.
\tag{B.3.1}
\]

Put \(\beta_0=\min\{k\delta^r,1/2\}\). The kernel \(P^r\) minorizes \(\beta_0\) times the uniform distribution. Therefore

\[
\operatorname{osc}(P^t f)
\le (1-\beta_0)^{\lfloor t/r\rfloor}\operatorname{osc}(f).
\tag{B.3.2}
\]

For \(\pi(f)=0\), the same estimate and stationarity imply

\[
\|P^tf\|_\infty
\le2(1-\beta_0)^{\lfloor t/r\rfloor}\|f\|_\infty.
\tag{B.3.3}
\]

Define

\[
g_i=\sum_jP_{ij}v_{ij}-\bar v.
\tag{B.3.4}
\]

Then \(\pi(g)=0\), \(\|g\|_\infty\le2L\), and the uniformly convergent series

\[
u=\sum_{t\ge0}P^tg
\tag{B.3.5}
\]

solves \((I-P)u=g\), \(\pi(u)=0\), with

\[
\|u\|_\infty\le\frac{2r}{\beta_0}\|g\|_\infty
\le\frac{4r}{\beta_0}L.
\tag{B.3.6}
\]

Set

\[
d_{ij}=v_{ij}-\bar v+u_j-u_i.
\tag{B.3.7}
\]

Its conditional mean given the current vertex is zero:

\[
\sum_jP_{ij}d_{ij}=g_i+(Pu)_i-u_i=0.
\]

Thus \(M_n=\sum_{t=1}^nd_{X_{t-1}X_t}\) is a sum of orthogonal martingale differences under the stationary reference chain, and

\[
\mathbb E_R M_n^2=n\sum_eQ_ed_e^2,
\qquad
\sum_{t=1}^n(v_{X_{t-1}X_t}-\bar v)
=M_n+u_{X_0}-u_{X_n}.
\tag{B.3.8}
\]

The endpoint term is bounded. Its variance is bounded and its covariance with \(M_n\) is \(O(\sqrt n)\) by Cauchy–Schwarz. Dividing by \(n\) proves existence of the variance limit for \(v\). Equation (B.2.2) adds only another bounded endpoint term, so it proves existence of (B.1.5) as well, with

\[
\boxed{\ \sigma^2(Q)=\sum_eQ_ed_e^2.\ }
\tag{B.3.9}
\]

The vector \(d-v=-\bar v\mathbf1-B^Tu\) lies in \(E_0^\perp\). Hence \(\operatorname{proj}_{E_0}d=v\), and

\[
\sum_eQ_ed_e^2\ge\delta\|d\|_2^2\ge\delta\|v\|_2^2.
\tag{B.3.10}
\]

For the reverse direction, (B.3.6) gives

\[
\|d\|_\infty
\le 2L+2\|u\|_\infty
\le\left(2+\frac{8r}{\beta_0}\right)L.
\tag{B.3.11}
\]

Consequently

\[
\boxed{\quad
\delta L^2\le\sigma^2(Q)\le C_{G,\delta}^{\mathrm{var}}L^2,
\qquad
C_{G,\delta}^{\mathrm{var}}
=\left(2+\frac{8r}{\beta_0}\right)^2.
\quad}
\tag{B.3.12}
\]

The displayed constant is deliberately crude. No optimization of its dependence on graph size or \(\delta\) is required here.

### B.4. Zero variance is exactly the Parry chain

By (B.3.12), \(\sigma^2(Q)=0\) if and only if \(v=0\). In that event

\[
-\log P_{ij}=a+b_i-b_j.
\tag{B.4.1}
\]

Let \(r_i^*=e^{b_i}>0\). The row-sum condition becomes

\[
Ar^*=e^a r^*.
\]

Perron–Frobenius therefore gives \(e^a=\rho(A)\), and

\[
\boxed{\quad
P_{ij}=P_{ij}^*:=\frac{A_{ij}r_j^*}{\rho(A)r_i^*}.
\quad}
\tag{B.4.2}
\]

Conversely, (B.4.2) makes \(c_{ij}=\log\rho(A)+\log r_i^*-\log r_j^*\), so \(v=0\) and \(\sigma^2=0\). This is the classical Parry transition kernel [11]. If positive left and right Perron vectors are normalized by \((l^*)^Tr^*=1\), its stationary vertex and edge laws are

\[
\pi_i^*=l_i^*r_i^*,
\qquad
Q_{ij}^*=\frac{l_i^*A_{ij}r_j^*}{\rho(A)}.
\tag{B.4.3}
\]

In particular, there is only one zero-variance stationary flow on the fixed graph; it belongs to the present parameter set precisely when all its edge masses are at least \(\delta\). At that flow,

\[
h(Q^*)=\log\rho(A).
\tag{B.4.4}
\]

For completeness, the equality case also follows from the exact relative-entropy identity

\[
\log\rho(A)-h(Q)
=\sum_i\pi_i D\bigl(P_{i\bullet}\,\|\,P^*_{i\bullet}\bigr),
\tag{B.4.5}
\]

because the Perron-vector logarithms telescope against a stationary flow. Thus \(h(Q)\le\log\rho(A)\), with equality exactly at the Parry flow. These are the classical entropy-maximizing properties of the Parry chain [11].

#### Example: zero asymptotic variance with nonconstant edge information

For \(A=\begin{pmatrix}1&1\\1&0\end{pmatrix}\), let \(\varphi=(1+\sqrt5)/2\). The Parry kernel is

\[
P^*=\begin{pmatrix}\varphi^{-1}&\varphi^{-2}\\1&0\end{pmatrix}.
\]

The three allowed edge scores are \(\log\varphi,2\log\varphi,0\), yet their additive asymptotic variance is zero. Their one-edge stationary variance is

\[
\operatorname{Var}_{Q^*}(c_e)
=\frac{2(\log\varphi)^2}{\varphi^2+1}>0.
\]

Thus substituting one-edge variance for \(\sigma^2(Q)\) would give an incorrect transition scale, even on a two-vertex primitive graph.

### B.5. A contraction norm for the edge chain

Let \(Y_t=(X_{t-1},X_t)\), so the stationary edge chain has state space \(E\), stationary law \(Q\), and kernel

\[
K_{(i,j),(a,b)}=\mathbf1_{\{j=a\}}P_{ab}.
\tag{B.5.1}
\]

Put \(s=r+1\), \(\eta=\delta^s\). For all \(e=(i,j)\), \(f=(a,b)\),

\[
(K^s)_{e,f}=(P^r)_{j,a}P_{ab}\ge\eta.
\tag{B.5.2}
\]

Ordinary uniform ergodicity follows. To meet the stronger one-step contraction hypothesis in the cited theorem, use the following explicit construction.

For distinct \(e,f\), run two independent \(K\)-chains \(U_t,V_t\) with \((U_0,V_0)=(e,f)\), and let

\[
T=\inf\{t\ge0:U_t=V_t\},
\qquad q(e,f)=\mathbb E_{e,f}T,
\qquad q(e,e)=0.
\tag{B.5.3}
\]

Choose any fixed edge \(e_\circ\). From every pair of initial states, the probability that both independent chains are at \(e_\circ\) after \(s\) steps is at least \(\eta^2\). This event implies a meeting by that time. Iterating conditionally on survival yields

\[
\mathbb P(T>js)\le(1-\eta^2)^j,
\qquad
1\le q(e,f)\le D:=s\eta^{-2}\quad(e\ne f).
\tag{B.5.4}
\]

The first-step equation for the stopped pair chain is

\[
\sum_{e',f'}K_{e,e'}K_{f,f'}q(e',f')=q(e,f)-1
\quad(e\ne f).
\tag{B.5.5}
\]

For complex functions on \(E\), define

\[
J(f)=\max_{e\ne f'}\frac{|f(e)-f(f')|}{q(e,f')},
\qquad
\|f\|_*=\|f\|_\infty+J(f).
\tag{B.5.6}
\]

No triangle inequality for \(q\) is needed. Directly from (B.5.4),

\[
\|f\|_\infty\le\|f\|_*\le3\|f\|_\infty,
\qquad \|\mathbf1\|_*=1.
\tag{B.5.7}
\]

The product difference identity gives

\[
J(fg)\le\|f\|_\infty J(g)+\|g\|_\infty J(f),
\qquad
\|fg\|_*\le\|f\|_*\|g\|_*.
\tag{B.5.8}
\]

This is therefore a Banach algebra norm on the finite-dimensional complex function space. Using the independent one-step coupling and (B.5.5), for distinct states,

\[
|Kf(e)-Kf(f')|
\le J(f)\,[q(e,f')-1]
\le(1-D^{-1})J(f)q(e,f').
\]

Hence

\[
J(Kf)\le(1-D^{-1})J(f),\qquad
\|Kf\|_\infty\le\|f\|_\infty,
\qquad \|K\|_*=1.
\tag{B.5.9}
\]

If \(Q(f)=0\), then

\[
|f(e)|=\left|\sum_{f'}Q_{f'}[f(e)-f(f')]\right|
\le D J(f).
\]

It follows that

\[
\|Kf\|_*
\le\|f\|_*-D^{-1}J(f)
\le(1-\gamma)\|f\|_*\quad\text{on }\ker Q,
\qquad
\gamma:=\frac1{D(D+1)}.
\tag{B.5.10}
\]

The norm and contraction bounds required in [10] therefore hold. The norm itself may depend on \(Q\), but its equivalence constants and its contraction gap are uniform in \(Q\). The only primitive graph with one edge was already handled in Appendix B.1.

### B.6. Uniform Berry–Esseen bound after removing coboundaries

We use the quantitative statement in the publicly available arXiv:1703.09623v3 version of [10, Standing Assumptions 2.1 and 2.3, Theorem C]: for a Markov operator that has norm one and contracts its stationary mean-zero hyperplane by \(1-\gamma\) in a Banach algebra norm dominating the supremum norm, with \(\|1\|=1\), the standardized additive sum has Kolmogorov error at most

\[
\frac{(148+285\gamma^{-1}+123\gamma^{-2})
\max\{\|\widetilde f\|,\|\widetilde f\|^3\}}{\sqrt n},
\qquad
\widetilde f=\frac{f-Q(f)}{\sigma(f)},
\tag{B.6.1}
\]

for every \(n\ge1\) when \(\sigma^2(f)>0\). The initial distribution is arbitrary. Here \(\sigma^2(f)\) is the additive asymptotic variance. The version cited here formulates its spectral assumption as one-step contraction on the stationary mean-zero hyperplane.

Apply this theorem to the edge chain and \(f=v\), not to the unprojected edge score \(c\). Finite-chain exponential mixing makes the covariance series absolutely summable; its value equals the variance limit (B.3.9), so the normalization in (B.6.1) is exactly \(\sigma(Q)\). If \(\sigma(Q)>0\), then

\[
\left\|\frac{v-\bar v}{\sigma(Q)}\right\|_*
\le3\frac{\|v-\bar v\|_\infty}{\sigma(Q)}
\le\frac{6L}{\sigma(Q)}
\le\frac6{\sqrt\delta}.
\tag{B.6.2}
\]

Thus, with \(\Phi\) the standard normal distribution function,

\[
\sup_x\left|
\mathbb P_R\left\{
\frac{\sum_{t=1}^n(v_{Y_t}-\bar v)}{\sigma(Q)\sqrt n}\le x
\right\}-\Phi(x)\right|
\le\frac{B_{G,\delta}}{\sqrt n},
\tag{B.6.3}
\]

where, for example,

\[
B_{G,\delta}
=(148+285\gamma^{-1}+123\gamma^{-2})(6/\sqrt\delta)^3.
\tag{B.6.4}
\]

The first \(n\) edge states of a stationary \(K\)-chain have the edge distribution of \(R_{n,Q}\); stationarity removes any indexing difference between summing states \(0,\ldots,n-1\) and \(1,\ldots,n\).

Removing the coboundary before standardizing is essential. The norm of \((c-h)/\sigma(Q)\) can diverge when the target approaches a nonuniform Parry chain; the norm in (B.6.2) cannot.

### B.7. Uniform concentration on intervals of fixed length

The reference self-information is

\[
S(x_0^n)=-\log R_{n,Q}(x_0^n)
=nh+\sum_{t=1}^n(v_{Y_t}-\bar v)+W(x_0,x_n),
\tag{B.7.1}
\]

where

\[
W(x_0,x_n)=-\log\pi_{x_0}+b_{x_0}-b_{x_n}.
\]

By (B.2.3), uniformly in \(Q\),

\[
|W|\le J_0:=\ell_\delta+2C_G^{\mathrm{dec}}\sqrt m\,\ell_\delta.
\tag{B.7.2}
\]

For \(\sigma(Q)>0\), the event \(S\in[a,a+1]\) forces the sum in (B.7.1) into an interval of length \(1+2J_0\). Equation (B.6.3) and the normal density bound therefore imply

\[
\sup_a\mathbb P_R\{S\in[a,a+1]\}
\le\frac{1+2J_0}{\sqrt{2\pi n}\,\sigma(Q)}
 +\frac{2B_{G,\delta}}{\sqrt n}.
\tag{B.7.3}
\]

All open or closed endpoint conventions obey the same estimate, by continuity of the normal distribution function. From (B.3.12),

\[
\sigma(Q)\le\Sigma_0:=\sqrt{C_{G,\delta}^{\mathrm{var}}m}\,\ell_\delta.
\]

Consequently the right side of (B.7.3) is at most \(C_0/[\sigma(Q)\sqrt n]\), with \(C_0\) depending only on \(G,\delta\). Combining this with the bound by one, and treating \(\sigma(Q)=0\) by the bound by one directly, proves

\[
\boxed{\quad
\sup_a\mathbb P_{R_{n,Q}}\{S\in[a,a+1]\}
\le\frac{K_{G,\delta}}{\sqrt{1+n\sigma^2(Q)}}.
\quad}
\tag{B.7.4}
\]

For example, \(K_{G,\delta}=\sqrt2\max\{1,C_0\}\) suffices. This is an anticoncentration estimate; it does not assume a nonlattice score, a lattice span bounded away from zero, or variance bounded away from zero.

### B.8. Hinge counting and every feasible law

Put

\[
\mu=H(\pi)+nh(Q),\qquad
\kappa=\sqrt{1+n\sigma^2(Q)}.
\]

Every feasible \(\nu\) has \(X_0\sim\pi\), and every edge position has law \(Q\). Therefore, without any independence,

\[
\mathbb E_\nu S=\mu.
\tag{B.8.1}
\]

For every fixed \(\beta>0\), (B.7.4) gives

\[
\begin{aligned}
\sum_{x_0^n\in\Omega_n}(\mu+1-S(x_0^n))_+^\beta
&=e^\mu\mathbb E_R
 \left[e^{S-\mu}(\mu+1-S)_+^\beta\right]\\
&\le K_{G,\delta,\beta}\frac{e^\mu}{\kappa}.
\end{aligned}
\tag{B.8.2}
\]

Indeed, partition \(\{S\le\mu+1\}\) into \((\mu-j,\mu+1-j]\), \(j\ge0\). On the \(j\)-th interval the bracketed function is at most \(e^{1-j}(j+1)^\beta\). The resulting numerical series converges. The change from reference expectation to counting measure is exact because \(R=e^{-S}\) on every allowed path.

Let \(a(x)=(\mu+1-S(x))_+\). Equation (B.8.1) gives \(\sum_x\nu(x)a(x)\ge1\). At order infinity,

\[
1\le\|\nu\|_\infty\sum_xa(x)
\le\|\nu\|_\infty K_{G,\delta,1}\frac{e^\mu}{\kappa},
\]

which proves the desired upper bound on \(H_\infty(\nu)\). For \(1\lt \alpha\lt \infty\), set \(\beta=\alpha/(\alpha-1)\). Hölder in counting measure yields

\[
1\le\left(\sum_x\nu(x)^\alpha\right)^{1/\alpha}
\left(\sum_xa(x)^\beta\right)^{1/\beta}.
\tag{B.8.3}
\]

Substituting (B.8.2), taking logarithms, and using \(\alpha/\beta=\alpha-1\) gives

\[
H_\alpha(\nu)\le\mu-\log\kappa+\log K_{G,\delta,\beta}.
\tag{B.8.4}
\]

This proves (B.1.6) for all feasible path laws and all stated orders.

## References


[1] Cheuk Ting Li, Jun Chen, and Shahab Asoodeh, “Lossless Source Coding with Marginal Distribution Constraint,” arXiv:2611.07156v1 [cs.IT], 4 November 2026. [Official record](https://arxiv.org/abs/2611.07156v1). [Full-text copy examined](https://arxiv.cnoctave.top/pdf/2611.07156).

The full text examined for [1] was a third-party mirror identifying the manuscript as v1. The official record was used to check bibliographic metadata. No comparison with official PDF bytes, or assertion that v1 is the latest version, is made.

[2] Gerhard Kramer, “Divergence Scaling for Distribution Matching,” in *2021 IEEE International Symposium on Information Theory (ISIT)*, pp. 1159–1163, 2021. DOI: [10.1109/ISIT45174.2021.9517945](https://doi.org/10.1109/ISIT45174.2021.9517945). [arXiv:2105.00406v1](https://arxiv.org/abs/2105.00406v1); [preprint full text](https://arxiv.org/pdf/2105.00406).

[3] Christoph Bunte and Amos Lapidoth, “Maximum Rényi Entropy Rate,” *IEEE Transactions on Information Theory*, vol. 62, no. 3, pp. 1193–1205, March 2016. DOI: [10.1109/TIT.2016.2521364](https://doi.org/10.1109/TIT.2016.2521364). [Published author-hosted full text](https://www.isiweb.ee.ethz.ch/papers/docu/buch-alap-2016-1.pdf); [arXiv:1501.00539](https://arxiv.org/abs/1501.00539).

[4] Patrick Schulte and Bernhard C. Geiger, “Divergence Scaling of Fixed-Length, Binary-Output, One-to-One Distribution Matching,” in *2017 IEEE International Symposium on Information Theory (ISIT)*, pp. 3075–3079, 2017. DOI: [10.1109/ISIT.2017.8007095](https://doi.org/10.1109/ISIT.2017.8007095). [arXiv:1701.07371v3](https://arxiv.org/abs/1701.07371v3); [preprint full text](https://arxiv.org/pdf/1701.07371).

[5] Gleb Koshevoy and Karl Mosler, “Zonoid trimming for multivariate distributions,” *The Annals of Statistics*, vol. 25, no. 5, pp. 1998–2017, 1997. DOI: [10.1214/aos/1069362382](https://doi.org/10.1214/aos/1069362382). [Published author-hosted full text](https://wisostat.uni-koeln.de/sites/dep_econometrics/pdf_publikationen/1997_KoshevoyM97.pdf).

[6] Ilya Molchanov and Riccardo Turin, “Convex bodies generated by sublinear expectations of random vectors,” *Advances in Applied Mathematics*, vol. 131, article 102251, October 2021. DOI: [10.1016/j.aam.2021.102251](https://doi.org/10.1016/j.aam.2021.102251). [arXiv:2006.02186v2](https://arxiv.org/abs/2006.02186v2); [preprint full text](https://arxiv.org/pdf/2006.02186).

[7] Cheuk Ting Li, “Efficient Approximate Minimum Entropy Coupling of Multiple Probability Distributions,” *IEEE Transactions on Information Theory*, vol. 67, no. 8, pp. 5259–5268, August 2021. DOI: [10.1109/TIT.2021.3076986](https://doi.org/10.1109/TIT.2021.3076986). [arXiv:2006.07955v2](https://arxiv.org/abs/2006.07955v2); [preprint full text](https://arxiv.org/pdf/2006.07955).

The inspected full-text version of [7] is arXiv v2. Its majorization/alias result is Lemma 10 on PDF page 6. Reference [1] cites the published article's Lemma 1. These version-specific locators should not be interchanged without checking the relevant text.

[8] Ganesh Ajjanagadde and Yury Polyanskiy, “Adder MAC and estimates for Rényi entropy,” in *2015 53rd Annual Allerton Conference on Communication, Control, and Computing (Allerton)*, pp. 434–441, 2015. DOI: [10.1109/ALLERTON.2015.7447036](https://doi.org/10.1109/ALLERTON.2015.7447036). [Author-hosted full text](https://gajjanag.github.io/doc/allerton15_renyi.pdf); [MIT institutional record](https://hdl.handle.net/1721.1/111668).

The full-text basis for [2], [4], [6], and [7] is the specified preprint; their published bibliographic records are cited without asserting identity of PDF bytes.

[9] Philippe Jacquet and Wojciech Szpankowski, “Markov Types and Minimax Redundancy for Markov Sources,” *IEEE Transactions on Information Theory*, vol. 50, no. 7, pp. 1393–1402, July 2004. DOI: [10.1109/TIT.2004.830765](https://doi.org/10.1109/TIT.2004.830765). [Author manuscript dated 27 March 2004](https://www.cs.purdue.edu/homes/spa/papers/red-f-markov.pdf).

[10] Benoît R. Kloeckner, “Effective Berry–Esseen and concentration bounds for Markov chains with a spectral gap,” *The Annals of Applied Probability*, vol. 29, no. 3, pp. 1778–1807, 2019. DOI: [10.1214/18-AAP1438](https://doi.org/10.1214/18-AAP1438). The inspected version is [arXiv:1703.09623v3](https://arxiv.org/abs/1703.09623v3), 30 October 2018, entitled “Effective limit theorems for Markov chains with a spectral gap”; [versioned full text](https://arxiv.org/html/1703.09623v3).

[11] William Parry, “Intrinsic Markov chains,” *Transactions of the American Mathematical Society*, vol. 112, no. 1, pp. 55–66, 1964. DOI: [10.1090/S0002-9947-1964-0161372-1](https://doi.org/10.1090/S0002-9947-1964-0161372-1). [Original publisher record](https://www.ams.org/journals/tran/1964-112-01/S0002-9947-1964-0161372-1/). The original full text was not obtained; this is a bibliographic attribution, with the needed identities proved here.

[12] Francesca Diedolo and Gerhard Kramer, “Divergence-Minimizing Distribution Matching for Parallel Channels and Channels with Memory,” arXiv:2609.34779, submitted 28 September 2026. [Official record](https://arxiv.org/abs/2609.34779); [requested v1](https://arxiv.org/abs/2609.34779v1). Official indexed full text, including Sections II–III and Theorems 1–2, was inspected on 27 November 2026; official PDF bytes and version parity were not checked.

[13] Ziad Rached, Fady Alajaji, and L. Lorne Campbell, “Rényi’s Divergence and Entropy Rates for Finite Alphabet Markov Sources,” *IEEE Transactions on Information Theory*, vol. 47, no. 4, pp. 1553–1561, May 2001. DOI: [10.1109/18.923736](https://doi.org/10.1109/18.923736). [Published author-hosted full text](https://fady-alajaji.github.io/Journal/it01-renyi.pdf); [IEEE record](https://ieeexplore.ieee.org/document/923736/).

The locators for [9] refer to the dated author manuscript. Those for [10] refer to the identified arXiv version; its Theorem C is the Berry–Esseen statement. Reference [13] was inspected in the author's copy of the published article. Source access is not inferred merely from a bibliographic citation.

[14] Ying Wang and Pierre Moulin, “Perfectly Secure Steganography: Capacity, Error Exponents, and Code Constructions,” *IEEE Transactions on Information Theory*, vol. 54, no. 6, pp. 2706–2722, 2008. DOI: [10.1109/TIT.2008.921684](https://doi.org/10.1109/TIT.2008.921684). [Inspected author preprint arXiv:cs/0702161v3](https://arxiv.org/pdf/cs/0702161), 25 December 2007; [publication metadata](https://experts.illinois.edu/en/publications/perfectly-secure-steganography-capacity-error-exponents-and-code-/). The comparison uses Definitions 1–3 and 6, Proposition 1, and Sections VI and X of that preprint.

[15] Boris Ryabko and Daniil Ryabko, “Constructing Perfect Steganographic Systems,” *Information and Computation*, vol. 209, no. 9, pp. 1223–1230, 2011. DOI: [10.1016/j.ic.2011.06.004](https://doi.org/10.1016/j.ic.2011.06.004). [Inspected author preprint arXiv:0809.1593v2](https://arxiv.org/pdf/0809.1593), 11 July 2011. Theorem 1 and Definition 1 use an expected variable-payload performance criterion with exact full-law preservation.

[16] Christian Schroeder de Witt, Samuel Sokota, J. Zico Kolter, Jakob Foerster, and Martin Strohmeier, “Perfectly Secure Steganography Using Minimum Entropy Coupling,” *International Conference on Learning Representations (ICLR)*, 2023. [Official conference record](https://openreview.net/forum?id=HQ67mj5rJdR); [inspected author preprint arXiv:2210.14889v4](https://arxiv.org/pdf/2210.14889), 30 October 2023. The coupling and minimum-entropy-coupling characterization is an established methodological precedent. The conference record is not assigned a fabricated journal DOI.
