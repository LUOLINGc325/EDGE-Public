---
title: "Exact capacities of universal finite-alphabet streams"
subtitle: "Finite-channel transport, type recycling, and the value of auxiliary randomness"
date: "26 November 2026"
fontsize: 10pt
geometry: margin=25mm
colorlinks: true
---

# Abstract

A universal converter must transform an unknown iid source \(P\) into an exact iid target \(Q(P)\) by one causal rule. We give a transport-generation principle for every known finite stochastic channel with a bounded source-independent random input arity of mean \(\kappa>0\). Compressing the arities into their total and recycling source type orderings yields a deterministic converter with asymptotic input cost \(\max\{\kappa,H(Q(P))/H(P)\}\) per output, with no free randomness. Its expected throughput converges uniformly on compact subsets of the open source simplex. This determines the exact entropy capacity for all doubly stochastic finite channels and for any bounded-input factory mixed with sufficiently much known uniform noise, including convex nonlinear Bernoulli targets.

For a separate positive-coefficient class \(f(p)=p^aH(1-p)\), we determine both the capacity with a free independent tape, \(p/[af(p)]\), and the deterministic capacity, \(\min\{p/[af(p)],h(p)/h(f(p))\}\), under explicit generating-function and endpoint conditions. Fractional powers have a strict gap between the two resource models. We also identify the forbidden region of negative-binomial power transports. Capacity throughout is measured at deterministic input budgets; output length need not be an output stopping time. Classical channel simulation, negative-binomial couplings, type extraction, interval sampling, and entropy identities supply the ingredients. The contribution is the generated parameter-independent transport and its sharp complete randomness accounting for finitely released streams with unknown nonconstant target laws.

# 1. Question, model, and main conclusions

## 1.1 Exact streams at a fixed input budget

Let \(X_1,X_2,\ldots\) be independent \(\operatorname{Ber}(p)\) variables. A deterministic causal converter is a sequence of parameter-independent maps
\[
G_n:\{0,1\}^n\longrightarrow\{0,1\}^{\lt \infty}
\]
such that \(G_n(x_1^n)\) is a prefix of \(G_{n+1}(x_1^{n+1})\). Write \(O_n=|G_n(X_1^n)|\). For every \(p\in(0,1)\), we require \(O_n\to\infty\) almost surely and the resulting infinite output sequence \(Y\) to have law \(\operatorname{Ber}(f(p))^{\otimes\mathbb N}\). Outputs are irrevocable. Arbitrary memory, buffering, recycling, and batches are allowed.

In the randomized model \(G_n\) also uses a measurable tape \(U\), independent of the entire input and having a fixed law independent of \(p\). That tape is free. There is no computational or memory charge in either model. In particular, a theorem about arbitrary fixed real coefficients is a theorem about maps, not an assertion that noncomputable constants have finite executable descriptions. Rational \(a\), together with an effectively supplied rational coefficient sequence for \(H\), admits an exact arithmetic implementation; this includes the pure-power and finite-polynomial examples.

For an admissible converter \(A\), define
\[
r_A^+(p)=\limsup_{n\to\infty}\frac{\mathbb E_p O_n}{n}.
\]
Let \(C_f^{\mathrm{det}}(p)\) and \(C_f^{\mathrm{free}}(p)\) be the suprema of this quantity over the deterministic and randomized classes. The converter must be correct on the whole open interval even though its performance is evaluated at a fixed \(p\). An output prefix selected at input time \(n\) need not be a stopping time for the output filtration. We never apply an output stopping-time identity to that prefix.

Put
\[
h(t)=-t\log t-(1-t)\log(1-t),\qquad
d(s\Vert t)=s\log\frac st+(1-s)\log\frac{1-s}{1-t}.
\]
Unsubscripted logarithms are natural; \(h_2=h/\log2\).

## 1.2 A coefficient certificate

**Definition 1 (admissible coefficient class).** A function \(f:(0,1)\to(0,1)\) has a certificate \((a,H)\) if:

1. \(0\lt a\le1\), and \(H(x)=\sum_{r\ge0}h_rx^r\) has \(h_r\ge0\), \(h_0=1\), and is finite for \(0\le x\lt 1\);
2. \(f(p)=p^aH(1-p)\), and \(g(x)=1-f(1-x)\) is a probability generating function supported on the positive integers;
3. \(\lim_{q\downarrow0}\log f(q)/\log q=a\).

These are sufficient structural conditions, not a characterization of all possible targets. The generating-function condition implies \(f(p)\to0\) as \(p\downarrow0\) and \(f(p)\to1\) as \(p\uparrow1\).

**Theorem 1 (two exact capacities).** If \(f\) has a certificate \((a,H)\), then for every \(p\in(0,1)\),
\[
\boxed{
C_f^{\mathrm{free}}(p)=\frac{p}{af(p)},\qquad
C_f^{\mathrm{det}}(p)=
\min\left\{\frac{p}{af(p)},\frac{h(p)}{h(f(p))}\right\}.}
\tag{1}
\]
In each resource model there is one converter, independent of \(p\), for which \(O_n/n\) and \(\mathbb E_p O_n/n\) converge to the corresponding value at every \(p\).

**Corollary 1 (fractional powers).** For \(0\lt a\lt 1\),
\[
\boxed{
C_{p^a}^{\mathrm{det}}(p)=\frac{h(p)}{h(p^a)}
\lt \frac{p^{1-a}}a=C_{p^a}^{\mathrm{free}}(p).}
\tag{2}
\]
The optimal randomized rate of independently restarting a single-output factory is \(p^{1-a}\). The optimal general randomized stream is faster by the exact factor \(1/a\), unbounded as \(a\downarrow0\).

The no-auxiliary statement is a positive entropy-efficiency result for a full continuum of unknown-parameter targets. It does not imply that entropy efficiency is possible for every Bernoulli factory. In particular, the compact-interval square problem discussed in Section 9 remains distinct.

One non-power family covered by Theorem 1 is
\[
f_{a,c}(p)=p^a[1+c(1-p)],\qquad 0\lt a\le1,\quad 0\le c\le a.
\tag{3}
\]
Here \(H(x)=1+cx\). If \(\pi_k=[x^k](1-(1-x)^a)\), then
\[
[x]g=a-c,\qquad [x^k]g=\pi_k+c\pi_{k-1}\quad(k\ge2).
\]
These coefficients are nonnegative and sum to one. At \(c=a\) the linear coefficient vanishes, which is permitted. Formula (1) applies without modifying the construction.

## 1.3 What is inherited and what is established here

The single-output power-series factory and its cost are prior work [2]. The boundary negative-binomial power transport is already implied by the classical restaurant/Yule coupling in [3,4]. The equal-parameter shape-reduction boundary and uniqueness from completeness are also prior facts [5]. Composing shape reduction from \(N\) to \(aM\) with the boundary power transport gives existence throughout the feasible region \(N\ge aM\); that entire sufficiency direction is a classical consequence. Elias type extraction and entropy-efficient interval simulation are classical, with modern universal-generation and randomness-recycling treatments in [6,7]. Information-conversion converses are not introduced here [8].

The stopped-experiment result combines parameter-bearing counts with their ancillary ordering. It gives matching capacities with and without a free tape, attainment at deterministic input budgets, and an exact gap from every independently restarted single-output factory. The negative-binomial classification adds a forbidden-region statement while retaining the classical sufficiency direction.

The broader result in Section 8 begins with explicit finite channels and a known bounded arity law, and constructs the required multivariate coefficient kernel. A block of \(M\) outputs needs only a sublinear seed to choose its total arity. Its primary inputs simultaneously transmit the unknown source law and supply approximately \(\kappa M H(P)\) bits of natural-log entropy through their conditional orderings. Only the positive target-entropy deficit is replenished. The resulting input cost is the maximum of the primary sampling cost and the entropy cost. This yields exact capacities beyond the stopped-power structure, including all doubly stochastic channels and an explicit noise regularization of every bounded-input factory.

These operational claims require finite causal release and full input accounting. A common measurable factor for different unknown sources and varying targets is already supplied by classical nonergodic factor theory [17,18]; that quantifier alone is not a novelty claim.

# 2. Converses that respect a selected output prefix

## 2.1 Endpoint constraints for every causal converter

**Lemma 1 (pathwise resource bound).** For every converter for a function in Definition 1, with or without a free tape, almost surely at every finite input horizon,
\[
a\,\#1(Y_1^{O_n})\le\#1(X_1^n),\qquad
\#0(Y_1^{O_n})\le\#0(X_1^n),\qquad
aO_n\le n.
\tag{4}
\]

*Proof.* Fix an input word \(x\), an emitted word \(y\), and a positive-measure tape set on which \(G_n(x,U)=y\). Write its tape probability as \(c>0\), and let \(s,z,u,v\) be the respective input-one, input-zero, output-one and output-zero counts. Exactness and event inclusion give, for every \(q\in(0,1)\),
\[
cq^s(1-q)^z\le f(q)^u(1-f(q))^v.
\tag{5}
\]
At zero, the logarithmic-order condition forces \(s\ge au\). At one, let \(d_0\ge1\) be the smallest index with positive coefficient in \(g\). Such an index exists because \(g\) is a probability generating function. Then \(1-f(q)=g(1-q)\sim g_{d_0}(1-q)^{d_0}\), so \(z\ge d_0v\ge v\). Since \(a\le1\), \(au+av\le s+z=n\). There are countably many input words, output words and horizons. All zero-measure fibers can therefore be removed at once. The deterministic case is the same argument with \(c=1\). \(\square\)

Both the complete input sequence and the complete output sequence obey the ordinary strong law. Evaluating their count ratios along \(O_n\to\infty\) in (4) yields
\[
\limsup_n\frac{O_n}{n}\le\frac{p}{af(p)}\quad\text{almost surely}.
\]
The uniform deterministic bound \(O_n/n\le1/a\) transfers this inequality to the limsup of expectations, by applying Fatou's lemma to \(1/a-O_n/n\). Thus
\[
C_f^{\mathrm{free}}(p)\le\frac{p}{af(p)}.
\tag{6}
\]
This is also the \(q\downarrow0\) limit of the standard two-parameter KL bound. The direct proof explains why neither renewal assumptions nor a stopping-time property for \(O_n\) are needed.

## 2.2 Entropy without a free tape

**Lemma 2 (deterministic entropy bound).** Every deterministic converter in Definition 1 satisfies
\[
h(f(p))\,\mathbb E_p O_n
\le nh(p)+2\left|\log\frac{1-f(p)}{f(p)}\right|
\sqrt{\lfloor n/a\rfloor f(p)(1-f(p))}.
\tag{7}
\]
Consequently \(C_f^{\mathrm{det}}(p)\le h(p)/h(f(p))\).

*Proof.* Set \(t=f(p)\), \(K=\lfloor n/a\rfloor\), and \(T_n=(O_n,Y_1^{O_n})\). This is a deterministic function of \(X_1^n\), so \(H(T_n)\le nh(p)\). For every possible transcript \((m,y)\), its probability is at most \(t^{\#1(y)}(1-t)^{\#0(y)}\), by event inclusion in the corresponding output cylinder. Hence
\[
H(T_n)\ge h(t)\mathbb E O_n+
\log\frac{1-t}{t}\,
\mathbb E\left[\sum_{j=1}^{O_n}(Y_j-t)\right].
\]
The absolute value of the final selected sum is at most the maximum of the absolute partial sums through deterministic time \(K\). The \(L^2\) martingale maximal inequality bounds the expectation of that maximum by \(2\sqrt{Kt(1-t)}\). This proves (7). Dividing by \(n\) gives the result. No conditional iid law given \(O_n\), and no optional-stopping assertion about \(O_n\), has been used. \(\square\)

# 3. Transport between stopped Bernoulli experiments

For an integer \(M\ge1\), choose \(N=\lceil aM\rceil\), put \(\delta=N-aM\), and define
\[
C_z=\binom{N+z-1}{z},\qquad B_j=\binom{M+j-1}{j},\qquad
A_{zj}=[x^z](1-x)^{-\delta}H(x)^M g(x)^j.
\tag{8}
\]
All these coefficients are nonnegative, and \(A_{zj}=0\) for \(j>z\). Formal multiplication gives
\[
\begin{aligned}
\sum_{j\ge0}B_j(1-x)^{-\delta}H(x)^M g(x)^j
&=(1-x)^{-\delta}H(x)^M(1-g(x))^{-M}\\
&=(1-x)^{-N}.
\end{aligned}
\]
Only finitely many \(j\) contribute to any fixed coefficient, so
\[
\sum_{j=0}^z B_jA_{zj}=C_z,\qquad
Q_z(j):=\frac{B_jA_{zj}}{C_z}
\tag{9}
\]
defines a finite probability vector independent of \(p\).

Read input coins through the \(N\)th success and let \(Z\) be the observed number of zeros. Then
\[
\Pr_p(Z=z)=C_zp^N(1-p)^z.
\]
Given \(Z=z\), draw \(J\) with law \(Q_z\), then choose uniformly a word with \(M\) ones and \(J\) zeros whose final bit is one. There are \(B_J\) such words. For each particular eligible word \(y\) containing \(j\) zeros,
\[
\begin{aligned}
\Pr_p(Y^{\mathrm{block}}=y)
&=\sum_{z\ge j}C_zp^N(1-p)^z\frac{A_{zj}}{C_z}\\
&=p^Np^{-\delta}H(1-p)^M g(1-p)^j\\
&=f(p)^M(1-f(p))^j.
\end{aligned}
\tag{10}
\]
The evaluation is justified by nonnegative series. This is the complete stopped-word distribution of an iid target stream through its \(M\)th one, not merely a correct single-coordinate marginal.

Disjoint stopped input segments and fresh independent tapes produce independent blocks. For any deterministic sequence \(M_1,M_2,\ldots\), compare with an actual iid target stream cut after its first \(M_1\) successes, its next \(M_2\) successes, and so forth. Those blocks have exactly the independent laws in (10). Concatenation therefore yields the entire iid target stream. Output length need not be independent of output content.

Write \(L_M=N+Z\) for the input length and \(R_M=M+J\) for the output length. The marginals give
\[
\begin{gathered}
\mathbb E L_M=N/p,\quad \operatorname{Var}L_M=N(1-p)/p^2,\\
\mathbb E R_M=M/f(p),\quad
\operatorname{Var}R_M=M(1-f(p))/f(p)^2.
\end{gathered}
\tag{11}
\]
The joint law also has the crucial support property
\[
aR_M=a(M+J)\le N+Z=L_M.
\tag{12}
\]

For \(H=1\), the count kernel has a particularly simple urn implementation. Starting at \(J_0=0\), for each of the \(z\) observed zeros increment \(J_t\) with probability
\[
\frac{a(M+J_t)}{N+t}.
\tag{13}
\]
This lies in \([0,1]\). Differentiating \((1-x)^{-\delta}[1-(1-x)^a]^j\) gives the recursion
\[
Q_{z+1}(j)=\left(1-\frac{a(M+j)}{N+z}\right)Q_z(j)
+\frac{a(M+j-1)}{N+z}Q_z(j-1),
\]
which verifies (13). At \(\delta=0\) this is the classical two-parameter restaurant block-count chain, with discount \(a\) and strength \(N\). We use that established structure; we do not claim a new urn distribution.

# 4. Randomized capacity and exact batching advantage

## 4.1 One optimizer for every real \(a\)

Use \(M_b=b\), \(N_b=\lceil ab\rceil\) in successive blocks. Let \(S_B\) and \(T_B\) be the cumulative input and output lengths after block \(B\). The independent block marginals in (11) imply, for each fixed \(p\),
\[
\begin{gathered}
\mathbb E S_B/B^2\to a/(2p),\qquad
\mathbb E T_B/B^2\to1/(2f(p)),\\
\operatorname{Var}S_B+\operatorname{Var}T_B=O_p(B^2).
\end{gathered}
\]
Chebyshev's inequality at deviation \(\varepsilon B^2\) has summable bound \(O_{p,\varepsilon}(B^{-2})\). Borel--Cantelli, followed by a countable sequence of \(\varepsilon\)'s, gives the two cumulative limits almost surely. In particular \(S_{B+1}/S_B\to1\). Emit a block only when its input segment is complete. For \(S_B\le n\lt S_{B+1}\) the output count is \(T_B\), so squeezing between these two input endpoints gives
\[
O_n/n\longrightarrow p/[af(p)]\quad\text{almost surely}.
\]
Summing (12) over completed blocks gives \(O_n/n\le1/a\), hence the same convergence in expectation. Together with (6), this proves the randomized part of Theorem 1. Each block is finite almost surely; its exactness does not depend on a limiting approximation.

When \(a=N/M\) is rational, repeating one boundary block already attains the optimum. The increasing-block construction also covers irrational \(a\) with a single converter. All probability-one and moment assertions are for each fixed \(p\); no common probability space or common null set across an uncountable parameter set is claimed.

## 4.2 The best single-output restart rate

**Proposition 1.** Suppose \(f(p)\to0\) at zero and \(g(x)=1-f(1-x)\) is a positive-integer probability generating function. Among single-output factories valid throughout \((0,1)\), with free independent randomness, the minimum expected input cost is \(f(p)/p\). Independent identically distributed restarts have optimal throughput \(p/f(p)\).

*Proof.* A finite terminal input word with no ones cannot return one on a positive-measure tape set: its probability would stay positive as \(p\downarrow0\), while the probability of output one tends to zero. Thus the number of input ones through the stopping time \(\tau\) is at least the output \(Y\). For finite mean \(\tau\), Tonelli's theorem and independence of \(X_i\) from the past event \(\{\tau\ge i\}\) give
\[
p\mathbb E_p\tau
=\sum_{i\ge1}\mathbb E_p[X_i\mathbf1_{\{\tau\ge i\}}]
\ge\mathbb E_pY=f(p).
\]
The lower bound is automatic if the mean is infinite.

For attainment, draw an independent \(K\) with generating function \(g\), then read inputs until the first one or until \(K\) zeros have appeared. Return one in the first case. This classical cutoff-OR factory has success probability \(1-g(1-p)=f(p)\) and cost
\[
\sum_{r\ge0}(1-p)^r\Pr(K>r)=\frac{1-g(1-p)}p=\frac{f(p)}p.
\]
This construction is covered by the power-series factory and complementation in [2]. The renewal strong law yields restart rate \(1/\mathbb E\tau\). Every such factory consumes at least one input almost surely, because both endpoint output probabilities vanish at the appropriate endpoint. Hence the normalized count is bounded by one and its expected rate has the same limit. If \(\mathbb E\tau=\infty\), truncating the iid cycle lengths shows that the rate is zero, again both almost surely and in expectation. \(\square\)

For Definition 1 with \(a\lt 1\), division of the optimal rates proves the factor \(1/a\) in Corollary 1. The comparison is with all independently restarted single-output factories, not merely one implementation. It does not impose a restart condition on the arbitrary streams in the converse.

# 5. Recovering the randomness inside the input type

The randomized block has used only the zero count \(Z\). Given \(Z=z\), however, the stopped input word is uniformly distributed among \(C_z\) possibilities, independently of \(p\). Its lexicographic rank \(I\in\{0,\ldots,C_z-1\}\) is therefore an exact internal uniform source. This section shows how to use it before reading any fresh randomness.

## 5.1 Finite-uniform interval sampling

**Lemma 3.** Let \(q\) be a distribution on a finite ordered set, and let \(I\) be uniform on \(\{0,\ldots,C-1\}\). There is an exact sampler using \(I\) and independent fair bits, whose number \(T\) of additional fair bits satisfies
\[
\mathbb E[T\mid Y=y]\le
\left(\log_2\frac1{Cq(y)}\right)_++4
\tag{14}
\]
for \(q(y)>0\). If there are at most \(K\) positive atoms, then
\[
\Pr(T>t)\le\min\{1,\,2K/(C2^t)\},\qquad t=0,1,\ldots.
\tag{15}
\]

*Proof.* Let the additional bits describe a uniform \(V\in[0,1)\) and set \(U=(I+V)/C\), uniform on \([0,1)\). Partition that interval into consecutive intervals of lengths \(q(y)\). After \(t\) fair bits, the unresolved interval for \(U\) is a regular-grid cell of length \(1/(C2^t)\). Stop as soon as it is contained in one target interval. Conditional on \(Y=y\), \(U\) is uniform on the target interval. Failure to stop means \(U\) lies within one grid-cell length of an endpoint, giving conditional tail at most \(\min\{1,2/(C2^tq(y))\}\). Summing that geometric tail proves (14), including the integer-rounding slack. Summing boundary-cell lengths over the \(K\) intervals proves (15). Boundaries have measure zero, so termination is almost sure and inverse-CDF sampling is exact. Strict containment can be used without changing the conclusion. \(\square\)

Apply this lemma given \(Z=z\), with \(C=C_z\) and conditional law
\[
q_z(y)=A_{zj}/C_z
\tag{16}
\]
for every output word ending at its \(M\)th one with \(j\) zeros. Since \(Q_z(j)=B_jq_z(y)\),
\[
\begin{aligned}
\mathbb E[T\mid Z=z]
&\le
\mathbb E[(\log_2 B_J-\log_2 C_z)_+\mid Z=z]\\
&\quad+H_2(J\mid Z=z)+4.
\end{aligned}
\tag{17}
\]
Indeed \(-\log_2Q_z(j)\ge0\), and \((u+v)_+\le u_++v\) for \(v\ge0\). The conditional distribution is retained in (17); no independence of \(J\) and \(Z\) is assumed.

There are at most
\[
K_z=\sum_{j=0}^z B_j=\binom{z+M}{M}\le2^{z+M}
\]
possible output words. Equation (15) therefore gives
\[
\Pr(T>z+M+2+t\mid Z=z)\le2^{-t},
\qquad
\mathbb E[T^2\mid Z=z]\le C(z+M+1)^2
\tag{18}
\]
for an absolute \(C\).

## 5.2 The asymptotic fair-bit deficit

For fixed \(p\), write \(f=f(p)\). The negative-binomial marginals of the exact block satisfy
\[
Z/M\to a(1-p)/p,\qquad J/M\to(1-f)/f
\tag{19}
\]
in \(L^2\), since \(N/M\to a\). Marginal convergence to constants implies joint convergence to those constants under the actual coupling, by a union bound.

The binomial type bounds
\[
\frac{\exp(nh(k/n))}{n+1}\le\binom nk\le\exp(nh(k/n))
\]
then imply
\[
\frac{\log C_Z}{M}\to\frac{a h(p)}p,\qquad
\frac{\log B_J}{M}\to\frac{h(f)}f
\tag{20}
\]
in probability. These variables are uniformly integrable: \(\log C_Z\le(N+Z)\log2\), \(\log B_J\le(M+J)\log2\le(M+Z)\log2\), and the bounds divided by \(M\) have uniformly bounded second moments. Thus
\[
\frac1M\mathbb E[(\log B_J-\log C_Z)_+]
\longrightarrow
\left(\frac{h(f)}f-\frac{a h(p)}p\right)_+.
\tag{21}
\]
Also
\[
H_2(J\mid Z)\le\mathbb E\log_2(Z+1)
\le\log_2(\mathbb EZ+1)=O_p(\log M).
\]
Using (17)--(18), we obtain
\[
\limsup_{M\to\infty}\frac{\mathbb ET}{M}
\le\frac1{\log2}
\left(\frac{h(f)}f-\frac{a h(p)}p\right)_+,\qquad
\mathbb ET^2=O_p(M^2).
\tag{22}
\]

Equation (22) is the central accounting step. The source type rank already supplies the entropy of its ordering; only the positive deficit and a sublinear count-description cost require new bits. Extracting all input entropy first would discard the count carrying the unknown parameter, and would not implement this conditional transformation.

# 6. An entirely deterministic converter

## 6.1 Exact extraction from fresh input batches

We include the precise interface needed from the classical Elias extractor [6].

**Lemma 4.** Let \(L\ge2\). From \(L\) independent \(p\)-coins one can deterministically produce a binary word \(W\), of length \(R\le L\), uniform conditionally on \(R\), with
\[
\mu_L:=\mathbb E_pR\ge Lh_2(p)-\log_2(L+1)-4.
\tag{23}
\]
Independent input batches yield a concatenated iid fair-bit sequence independent of the entire sequence of lengths \(R_1,R_2,\ldots\).

*Proof.* Let \(S\) be the input-one count. Given \(S\), the rank is uniform among \(C=\binom LS\) words. Write \(C\) as a sum of distinct powers \(2^k\); partition the ranks into sets of those sizes and output the \(k\)-bit rank within the selected set. The word is uniform conditionally on \(S,R=k\), hence conditionally on \(R=k\). With \(m=\lfloor\log_2C\rfloor\),
\[
\log_2C-\mathbb E[R\mid S]
\le\sum_{j\ge0}2^{-j}(j+1)=4.
\]
The entropy identity
\(\mathbb E\log_2\binom LS=Lh_2(p)-H_2(S)\), with \(H_2(S)\le\log_2(L+1)\), proves (23). For independent batches, conditioning on the entire length sequence leaves independent uniform words of those lengths. Their concatenation has the iid fair-bit law for every such sequence with infinite total length. For \(L\ge2\), the probability of positive output length is positive at every interior \(p\), so total length is infinite almost surely. This also proves independence from the length sequence. \(\square\)

In a block of target size \(M\), after collecting the \(N\)-success base word, generate any fair bits requested by Lemma 3 using fresh extractor batches of length
\[
\ell_M=\max\{2,\lfloor\sqrt M\rfloor\}.
\]
Discard the unused bits of the last extractor batch at the outer block boundary.

## 6.2 The random demand and its input cost

The bit demand \(T\) depends on the base word and on the fair-bit contents. By Lemma 4 it is independent of the extractor length sequence \((R_i)\), which is also independent of the base word. It need not be independent of the fair-bit contents.

For deterministic \(t\ge1\), put \(\tau_t=\min\{k:\sum_{i=1}^kR_i\ge t\}\), and \(\tau_0=0\). The \(R_i\)'s are iid, bounded by \(\ell_M\), and have positive mean. Comparison with the time for \(t\) positive-length batches proves finite expectation. Expanding the nonnegative stopping sum gives
\[
\mu_{\ell_M}\mathbb E\tau_t
=\mathbb E\sum_{i=1}^{\tau_t}R_i\lt t+\ell_M.
\]
Conditioning on \(T\) is legitimate because of its independence from the length sequence. If \(E_M=\ell_M\tau_T\) is the number of additional input coins, then
\[
\mathbb EE_M\le
\frac{\ell_M}{\mu_{\ell_M}}(\mathbb ET+\ell_M).
\tag{24}
\]
By (23), \(\ell_M/\mu_{\ell_M}\to1/h_2(p)\). Combining this with (22) and \(\ell_M=o(M)\) gives
\[
\limsup_M\frac{\mathbb EE_M}{M}
\le\left(\frac{h(f)}{f h(p)}-\frac ap\right)_+.
\tag{25}
\]

We will also need a second moment, not merely the mean. For all sufficiently large \(\ell\), \(\mu_\ell\ge c_p\ell>0\). Since \(R_i\le\ell\),
\(\Pr(R_i\ge c_p\ell/2)\ge c_p/2\). To obtain \(t\) bits it suffices to see \(\lceil2t/(c_p\ell)\rceil\) such successful batches. A negative-binomial trial-count bound gives
\[
\mathbb E\tau_t^2\le C_p((t/\ell)^2+1).
\]
Independence from \(T\) and (22) consequently imply
\[
\mathbb EE_M^2\le C_p(\mathbb ET^2+\ell_M^2)=O_p(M^2).
\tag{26}
\]
The finitely many smaller batch lengths can be absorbed into the constant because each has positive probability of producing a fair bit.

## 6.3 Exact total cost

The complete deterministic block consumes \(D_M=N+Z+E_M\) inputs and emits \(R_M=M+J\) outputs. Its distribution remains exactly (10). All its choices are now functions of input bits; no external random tape remains. Each endpoint is an input stopping time: the base stops at its \(N\)th one, and extraction stops at the boundary of the first completed batch supplying the requested bits. More explicitly, the event \(\{\tau_T\le k\}\) means that the interval sampler can already terminate using the fair bits actually visible in the first \(k\) completed batches. The infinite fair stream is a coupling for the proof, not future input available to the algorithm.

From (25)--(26),
\[
\limsup_M\frac{\mathbb ED_M}{M}
\le c(p):=\max\left\{\frac ap,\frac{h(f)}{f h(p)}\right\},
\qquad \mathbb ED_M^2=O_p(M^2).
\tag{27}
\]
There are matching lower bounds on the mean. First \(\mathbb ED_M\ge N/p\). Second, the entropy of the complete input stopping word is \(\mathbb ED_Mh(p)\). To verify the identity, each terminal word has exactly its product Bernoulli probability; summing its negative log likelihood is the same as summing bounded log-likelihood increments against the past-measurable events \(\{D_M\ge i\}\). The finite mean established above permits the summation. The exact output-word law (10) has entropy \(M h(f)/f\). Because that output word is a deterministic function of the input stopping word,
\[
\mathbb ED_Mh(p)\ge M h(f)/f.
\]
Therefore
\[
\frac{\mathbb ED_M}{M}\longrightarrow c(p).
\tag{28}
\]
The original support restriction \(J\le Z\) is preserved, so
\[
aR_M\le N+Z\le D_M.
\tag{29}
\]

Repeating a fixed \(M\) block gives a deterministic exact iid stream with rate \((M/f)/\mathbb ED_M\), both almost surely and in expectation. Letting \(M\to\infty\) already proves the capacity supremum in (1). The next argument proves actual attainment by one algorithm.

## 6.4 One algorithm attaining both active constraints

Use \(M_b=b\), \(N_b=\lceil ab\rceil\), \(\ell_b=\max\{2,\lfloor\sqrt b\rfloor\}\) for successive independent outer blocks, discarding surplus fair bits at every boundary. The iid input strong Markov property at the complete block boundaries gives independence between different block pairs \((D_b,R_b)\). Their distributions need not be identical.

Let \(S_B=\sum_{b\le B}D_b\) and \(T_B=\sum_{b\le B}R_b\). Equation (28) and weighted Cesaro summation yield
\[
\mathbb ES_B/B^2\to c(p)/2,\qquad
\mathbb ET_B/B^2\to1/(2f).
\tag{30}
\]
For the centered input partial sums \(U_j=\sum_{b\le j}(D_b-\mathbb ED_b)\), (27) and the maximal inequality for independent centered variables give
\[
\Pr\!\left(\max_{j\le2^{k+1}}|U_j|>\varepsilon2^{2k}\right)
\le\frac{C_p2^{3k+3}}{\varepsilon^2 2^{4k}}
=O_{p,\varepsilon}(2^{-k}).
\]
This is summable. Borel--Cantelli and a countable sequence of \(\varepsilon\)'s imply \(U_B/B^2\to0\) almost surely. The output cumulative variance is \(O_p(B^2)\) by its negative-binomial marginals, so direct Chebyshev and Borel--Cantelli give its corresponding limit. Thus
\[
S_B/B^2\to c(p)/2,\qquad T_B/B^2\to1/(2f)
\quad\text{almost surely}.
\]
Again \(S_{B+1}/S_B\to1\). At \(S_B\le n\lt S_{B+1}\), emit only the \(T_B\) completed outputs. Squeezing gives
\[
\frac{O_n}{n}\longrightarrow\frac1{fc(p)}
=\min\left\{\frac{p}{af(p)},\frac{h(p)}{h(f(p))}\right\}
\quad\text{almost surely}.
\]
Equation (29) gives \(O_n/n\le1/a\), so dominated convergence establishes the expected-rate limit. Lemmas 1 and 2 supply the converse. This completes Theorem 1.

## 6.5 Which bound is active for a fractional power?

For \(f(p)=p^a\) and \(0\lt a\lt 1\), put \(t=-\log p\) and
\[
F(t)=\frac{h(e^{-t})}{e^{-t}}
=t+(e^t-1)[-\log(1-e^{-t})].
\]
It extends continuously with \(F(0)=0\). For \(t>0\),
\[
F''(t)=e^t\left[-\log(1-e^{-t})-\frac1{e^t-1}\right]\lt 0,
\]
using \(-\log(1-u)\lt u/(1-u)\). Strict concavity gives \(F(at)>aF(t)\), or
\[
\frac{h(p^a)}{p^a}>a\frac{h(p)}p.
\]
Thus the entropy branch in (1) is strictly smaller than the free-tape branch, proving (2). For example, at \(p=a=1/2\), the free-tape rate is \(\sqrt2\), the best single-output restart rate is \(1/\sqrt2\), and the deterministic stream rate is \(h(1/2)/h(1/\sqrt2)\), approximately \(1.146\). Output rates above one are allowed; exact entropy accounting concerns entropy per symbol.

# 7. Classification of negative-binomial power kernels

For real \(r>0\), use the failures parameterization
\[
\Pr\{\operatorname{NB}(r,p)=z\}=\frac{(r)_z}{z!}p^r(1-p)^z,
\]
where \((r)_z=r(r+1)\cdots(r+z-1)\) and \((r)_0=1\). Real shapes are allowed for this statistical-experiment statement; the stopped Bernoulli implementation requires integer success counts.

**Theorem 2 (feasible region and uniqueness).** Fix \(N,M,\alpha>0\). A parameter-independent stochastic kernel
\[
\operatorname{NB}(N,p)\longmapsto\operatorname{NB}(M,p^\alpha)
\]
valid for all \(p\) in an interval with nonempty interior exists if and only if
\[
0\lt \alpha\le1,\qquad N\ge\alpha M.
\tag{31}
\]
When it exists, the count kernel is unique, triangular, and valid throughout \((0,1)\):
\[
Q_{zj}=
\frac{(M)_j/j!}{(N)_z/z!}
[x^z](1-x)^{-(N-\alpha M)}[1-(1-x)^\alpha]^j.
\tag{32}
\]

*Proof.* Put \(x=1-p\), \(\delta=N-\alpha M\), \(g_\alpha(x)=1-(1-x)^\alpha\). Every candidate kernel must satisfy, for each \(j\),
\[
\sum_{z\ge0}\frac{(N)_z}{z!}Q_{zj}x^z
=\frac{(M)_j}{j!}(1-x)^{-\delta}g_\alpha(x)^j.
\tag{33}
\]
The left side is analytic for \(|x|\lt 1\): its coefficients are bounded in absolute value by \((N)_z/z!\), a polynomial-growth sequence. The right side is analytic there with the usual binomial branch. Equality on a real interval therefore forces equality of every coefficient, yielding (32) and uniqueness.

For \(j=0\), the coefficient at \(x\) forces \(\delta/N=Q_{1,0}\ge0\). If \(\alpha>1\), then
\[
g_\alpha(x)=\alpha x+\frac{\alpha(1-\alpha)}2x^2+O(x^3),
\]
and the coefficient of \(x^{j+1}\) in \((1-x)^{-\delta}g_\alpha(x)^j\) is
\[
\alpha^j\left(\delta+\frac{j(1-\alpha)}2\right).
\tag{34}
\]
It is negative for sufficiently large \(j\), impossible for a stochastic kernel.

Conversely, for \(0\lt \alpha\le1\) and \(\delta\ge0\), both series in (32) have nonnegative coefficients and \(g_\alpha(0)=0\). Thus \(Q_{zj}\ge0\) and \(Q_{zj}=0\) for \(j>z\). Row normalization follows by taking coefficients in
\[
\sum_{j\ge0}\frac{(M)_j}{j!}(1-x)^{-\delta}g_\alpha(x)^j
=(1-x)^{-N}.
\]
Evaluating (33) on \(0\lt x\lt 1\) proves the required target distribution. \(\square\)

At \(\alpha=1\), (32) is the known beta-binomial shape-reduction kernel [5]. At \(N=\alpha M\), its existence follows from the known restaurant/Yule coupling [3,4]. The composition
\[
\operatorname{NB}(N,p)\longmapsto\operatorname{NB}(\alpha M,p)
\longmapsto\operatorname{NB}(M,p^\alpha)
\]
already proves existence for every feasible pair of shapes. Thus the entire sufficiency direction, including its slack region, is inherited. The increment in the classification concerns the forbidden region for the nonlinear reparametrization, its interval quantifier, and the operational exclusion below; neither the feasible-region construction nor the completeness method is claimed as new.

An algorithm that stops at the \(N\)th input one and uses the entire stopped input word plus arbitrary independent randomness to produce an exact target word stopped at its \(M\)th one reduces to a count kernel: conditionally on \(Z\), the input ordering is uniform and independent of \(p\). Therefore Theorem 2 rules out this entire strategy for \(\alpha>1\), even on a compact promise interval. This class allows unbounded failure counts and arbitrary count-dependent randomization. The exclusion does not apply to all causal streaming strategies.

# 8. Generating transports from finite channels

The preceding stopped experiments are special. A different construction generates a suitable transport directly from any known finite channel with a bounded, source-independent random number of arguments. It provides multivariate examples with no endpoint power structure.

## 8.1 Statement and scope

Let the source alphabet be \(\mathcal D=\{1,\ldots,d\}\), \(d\ge2\), and let \(P\) range over its open probability simplex \(\Delta_d^\circ\). Let the target alphabet be \(\mathcal E=\{1,\ldots,e\}\). Fix a law \(\pi\) on \(\{0,\ldots,k\}\), \(k\ge1\), and stochastic channels \(W_r(j\mid x_1,\ldots,x_r)\), \(r=0,\ldots,k\), all independent of \(P\). The number \(r\) is chosen before seeing the corresponding source symbols. Put
\[
\kappa=\sum_{r=0}^k r\pi_r>0,\qquad
Q_j(P)=\sum_{r=0}^k\pi_r\sum_{x\in\mathcal D^r}
W_r(j\mid x)\prod_{\ell=1}^rP_{x_\ell}.
\tag{B1}
\]
Remove target symbols that are identically impossible, and assume at least two remain. Each remaining \(Q_j\) is then positive throughout \(\Delta_d^\circ\). Write \(\mathsf H(P)=-\sum_iP_i\log P_i\), and define causal converters and deterministic capacity as in Section 1, with the finite alphabets replacing the binary ones.

**Theorem 3 (bounded-arity transfer).** There is one deterministic causal converter, independent of \(P\), with exact iid output law \(Q(P)^{\otimes\mathbb N}\), such that, for every \(P\in\Delta_d^\circ\),
\[
\frac{O_n}{n}\longrightarrow r(P):=
\min\left\{\frac1\kappa,\frac{\mathsf H(P)}{\mathsf H(Q(P))}\right\}
\quad\hbox{almost surely}.
\tag{B2}
\]
Its expected rate converges uniformly on every compact subset \(K\subset\Delta_d^\circ\):
\[
\lim_{n\to\infty}\sup_{P\in K}
\left|\frac{\mathbb E_PO_n}{n}-r(P)\right|=0.
\tag{B3}
\]
In general \(r(P)\) is an attainable lower bound on capacity. At every \(P\) for which \(\mathsf H(Q(P))\ge\kappa\mathsf H(P)\), it is the exact deterministic capacity.

The elementary randomized realization of (B1) is inherited; bounded Bernoulli factories and their Bernstein coefficient characterization are treated in [14]. The assertion here concerns the removal of *all* auxiliary randomness at the stated cost, using one finite causal rule for the whole unknown source family. No general equality with \(1/\kappa\) is claimed when that branch is active. The hypothesis that the arity is independent of the observed source values is substantive.

## 8.2 The coefficient kernel

Introduce indeterminates \(z=(z_1,\ldots,z_d)\) and the known polynomials
\[
F_j(z)=\sum_{r=0}^k\pi_r\sum_{x\in\mathcal D^r}
W_r(j\mid x)\prod_{\ell=1}^r z_{x_\ell},\qquad
\Phi(t)=\sum_{r=0}^k\pi_rt^r .
\]
They have nonnegative coefficients and satisfy
\[
\sum_{j=1}^eF_j(z)=\Phi(z_1+\cdots+z_d).
\tag{B4}
\]
For a block of \(M\) target symbols, select the total arity \(S_M\), the sum of \(M\) independent \(\pi\)-distributed variables. Its distribution
\[
a_M(s)=[t^s]\Phi(t)^M,\qquad 0\le s\le kM,
\tag{B5}
\]
is known without \(P\). Given \(S_M=s\), read \(s\) fresh source symbols. Let \(u=(u_1,\ldots,u_d)\), \(|u|=s\), be their count vector, and let \(C_u=s!/\prod_i u_i!\). Their word is conditionally uniform on its \(C_u\) arrangements, independently of \(P\). The empty word has \(C_0=1\).

For a particular target word \(y\in\mathcal E^M\), set
\[
A_{u,y}=[z^u]\prod_{\ell=1}^M F_{y_\ell}(z),\qquad
q_u(y)=\frac{A_{u,y}}{a_M(|u|)C_u}.
\tag{B6}
\]
Only rows with \(a_M(|u|)>0\) can occur. Identity (B4) gives
\[
\sum_y A_{u,y}=[z^u]\Phi(z_1+\cdots+z_d)^M
=a_M(|u|)C_u,
\]
so (B6) is a finite, parameter-independent probability vector. Moreover,
\[
\Pr_P(Y^{\rm block}=y)
=\sum_u a_M(|u|)C_uP^u q_u(y)
=\prod_{\ell=1}^M F_{y_\ell}(P)
=\prod_{\ell=1}^M Q_{y_\ell}(P).
\tag{B7}
\]
This is an exact product law at every block size.

The product in (B6) depends on \(y\) only through its target count vector \(v\). Thus, conditionally on \(u,v\), its ordering is uniform among \(B_v=M!/\prod_jv_j!\) words. If \(Q_u(v)\) denotes the conditional target-type probability, then \(q_u(y)=Q_u(v)/B_v\). Both uniform orderings needed for recycling have therefore been derived from the given channels. They were not assumed as an additional transport hypothesis.

## 8.3 Generating the total arity from source inputs

There are at most \(kM+1\) possible totals. A fair-bit interval sampler for (B5) has bit demand \(T_0\) satisfying
\[
\Pr(T_0>t)\le \min\{1,2(kM+1)2^{-t}\}.
\]
Consequently \(\mathbb ET_0=O(\log(M+1))\) and \(\mathbb ET_0^2=O(\log^2(M+1))\). It is unnecessary to generate \(M\) separate arities.

Produce these seed bits from fresh source pairs. Reject equal pairs and return the orientation of the first unequal pair. With
\(\rho(P)=1-\sum_iP_i^2>0\), one bit costs \(L_0\sim2\operatorname{Geom}(\rho(P))\) source symbols, and
\[
\Pr_P(L_0=2r,\text{bit}=b)
=(1-\rho(P))^{r-1}\rho(P)/2
\quad(b=0,1).
\]
The bit is fair and independent of its cost. Successive pairs of returned bits and costs are independent. Thus the entire bit-content sequence is independent of the entire cost sequence, while \(T_0\) depends only on the bit contents. The seed input cost \(B_M\) has
\[
\mathbb E_PB_M=O_P(\log(M+1)),\qquad
\mathbb E_PB_M^2=O_P(\log^2(M+1)).
\tag{B8}
\]
Indeed its second moment is
\(\operatorname{Var}(L_0)\mathbb ET_0+(\mathbb EL_0)^2\mathbb ET_0^2\).
This phase ends at a genuine input stopping time. The remaining source tail is iid \(P\), independent of the whole seed transcript, including \(S_M\). This supplies exactly the independent primary word required in (B6). Independence between \(B_M\) and \(S_M\) is neither asserted nor needed.

## 8.4 The entropy deficit and its cost

Use the rank \(I\) of the primary source word as the initial uniform integer of size \(C_u\) in the interval sampler of Lemma 3, with target distribution \(q_u\). Let \(T\) be its extra fair-bit demand. The proof of that lemma applies to every finite alphabet and gives
\[
\mathbb E[T\mid u]\le
\mathbb E[(\log_2B_V-\log_2C_u)_+\mid u]
+H_2(V\mid u)+4.
\tag{B9}
\]
The number of target types is at most \((M+1)^e\), so the conditional entropy term is \(O_e(\log(M+1))\). Summing the at most \(e^M\) target-interval boundary cells also gives
\[
\Pr(T>t\mid u)\le
\min\{1,2e^M/(C_u2^t)\},\qquad
\mathbb E_PT^2=O_e(M^2).
\tag{B10}
\]
This second-moment bound is uniform over all possible input types and all \(P\).

The primary count vector \(U\), given \(S_M=s\), is multinomial \((s,P)\). Since \(S_M/M\to\kappa\) in \(L^2\), \(U_i/M\to\kappa P_i\). By (B7), the target counts satisfy \(V_j/M\to Q_j(P)\). These marginal convergences imply joint convergence to the constant vectors under the actual coupling. Multinomial type bounds yield
\[
\frac{\log C_U}{M}\to\kappa\mathsf H(P),\qquad
\frac{\log B_V}{M}\to\mathsf H(Q(P))
\quad\hbox{in probability}.
\tag{B11}
\]
For example, \(\log C_u\) differs from \(s\mathsf H(u/s)\) by at most \(d\log(s+1)\), with the empty-word value zero. The deterministic bounds
\[
0\le\frac{\log C_U}{M}\le k\log d,\qquad
0\le\frac{\log B_V}{M}\le\log e
\]
imply convergence of the expected positive difference. Hence
\[
\limsup_M\frac{\mathbb E_PT}{M}
\le\frac{[\mathsf H(Q(P))-\kappa\mathsf H(P)]_+}{\log2}.
\tag{B12}
\]

Charge these fair bits to further fresh source symbols. The finite-alphabet Elias construction ranks an \(L\)-symbol word within its multinomial type and partitions that rank set into distinct binary-size blocks. If \(R\) is the returned bit length, then \(R\le L\log_2d\), its word is uniform conditionally on \(R\), and
\[
\mu_L:=\mathbb E_PR
\ge L H_2(P)-d\log_2(L+1)-4.
\tag{B13}
\]
To see the bound, the conditional source entropy is
\(L H_2(P)-H_2(\text{source type})\), the type entropy is at most
\(d\log_2(L+1)\), and the binary partition loses at most four bits. These are the same type-extraction ingredients as in Lemma 4 and [6,13].

Choose \(L=\max\{2,\lfloor\sqrt M\rfloor\}\). For independent extraction batches, conditioning on their entire length sequence leaves their concatenated contents iid fair. The length sequence is therefore independent of the entire fair-content sequence and of the earlier seed and primary word. In particular it is independent of the random demand \(T\), although \(T\) depends on the contents. For deterministic \(t\), let \(\tau_t\) be the first batch count whose cumulative bit length reaches \(t\), and set \(\tau_0=0\). Bounded overshoot and the stopping-sum identity give
\[
\mu_L\mathbb E_P\tau_t\le t+L\log_2d.
\]
Thus the extra input count \(E_M=L\tau_T\) obeys
\[
\mathbb E_PE_M\le \frac L{\mu_L}
(\mathbb E_PT+L\log_2d),\qquad
\limsup_M\frac{\mathbb E_PE_M}{M}
\le\frac{[\mathsf H(Q(P))-\kappa\mathsf H(P)]_+}{\mathsf H(P)}.
\tag{B14}
\]

For large \(L\), (B13) gives \(\mu_L\ge c_PL\) with \(c_P>0\). Since \(R\le L\log_2d\), the event \(R\ge c_PL/2\) has a probability bounded away from zero. Waiting for \(\lceil2t/(c_PL)\rceil\) such batches dominates \(\tau_t\) by a negative-binomial trial count. It follows that
\[
\mathbb E_P\tau_t^2\le C_P[(t/L)^2+1],\qquad
\mathbb E_PE_M^2\le C_P(\mathbb E_PT^2+L^2)=O_P(M^2).
\tag{B15}
\]
The finitely many smaller lengths can be included by enlarging \(C_P\).

Discard surplus bits at the last batch. The event
\(\{\tau_T\le j\}=\{T\le R_1+\cdots+R_j\}\)
is exactly that the sampler has halted after the already observed batches; it is measurable at that input time. No unobserved bits are used. Therefore
\[
D_M=B_M+S_M+E_M
\]
is a genuine input stopping time, and the output is a deterministic function of its terminal source word. The construction terminates almost surely.

Equations (B8)--(B15) prove
\[
\limsup_M\frac{\mathbb E_PD_M}{M}
\le c(P):=\max\left\{\kappa,
\frac{\mathsf H(Q(P))}{\mathsf H(P)}\right\},\qquad
\mathbb E_PD_M^2=O_P(M^2).
\tag{B16}
\]
Conversely \(D_M\ge S_M\) gives \(\mathbb E_PD_M\ge\kappa M\). The terminal source word has entropy \(\mathbb E_PD_M\,\mathsf H(P)\): expand its negative product log-likelihood and use the past-measurable events \(\{D_M\ge i\}\). Finite mean has already been established. Its deterministic output has entropy \(M\mathsf H(Q(P))\), so data processing gives the other lower bound. Consequently
\[
\frac{\mathbb E_PD_M}{M}\longrightarrow c(P).
\tag{B17}
\]
Every source input, including the seed and extraction overshoot, is accounted for.

## 8.5 A single stream and deterministic budgets

Use blocks of deterministic output sizes \(M_b=b\), discarding extraction leftovers at their boundaries. Fresh source tails at the complete stopping times make the block pairs independent, and (B7) gives the independent product law for their target blocks.

Possible zero arity requires care before defining an infinite concatenation. Fix the reference source \(P_*=(1/d,\ldots,1/d)\) and put
\[
q_*=\max_jQ_j(P_*)\lt1,\qquad
C_*=\frac{\log d}{-\log q_*}.
\]
For a terminal word \(x\) of a single block with input length \(D\) and output length \(M\), exactness at \(P_*\) gives
\(d^{-D}\le q_*^M\), because its input cylinder lies in the corresponding target-word event. Thus \(M\le C_*D\). Blocks cannot accumulate infinitely at a finite input horizon. The infinite iid stream is well-defined, and the same cylinder argument for any finite input word proves
\[
O_n\le C_*n
\quad\hbox{on every finite input word}.
\tag{B18}
\]
Null paths on which an interval boundary never resolves simply keep the current block unfinished.

Let \(A_B=\sum_{b\le B}D_b\) and \(T_B=B(B+1)/2\). Equation (B17) gives \(\mathbb E_PA_B/B^2\to c(P)/2\). Independent block variances sum to \(O_P(B^3)\). The maximal inequality used in Section 6 yields
\[
\Pr_P\!\left\{\max_{j\le2^{r+1}}
|A_j-\mathbb E_PA_j|>\varepsilon2^{2r}\right\}
\le C_{P,\varepsilon}2^{-r}.
\]
Borel--Cantelli and dyadic interpolation imply \(A_B/B^2\to c(P)/2\) almost surely. Squeezing the output count between adjacent completed blocks proves (B2). Bound (B18) also gives convergence of expectations.

For an arbitrary deterministic exact converter for the same family, (B18) still follows from the reference-source cylinder argument. At source \(P\), its transcript entropy is at most \(n\mathsf H(P)\), while each transcript probability is at most its iid target-prefix probability. Applying the \(L^2\) maximal inequality to the centered target log-likelihood partial sums through \(\lfloor C_*n\rfloor\) gives
\[
\mathsf H(Q(P))\,\mathbb E_PO_n
\le n\mathsf H(P)+
2\sqrt{\lfloor C_*n\rfloor
\operatorname{Var}_{Q(P)}[-\log Q_Y(P)]}.
\tag{B19}
\]
As in Lemma 2, this uses no output stopping-time assumption. It proves the entropy capacity upper bound and the equality assertion in Theorem 3.

## 8.6 Uniformity on compact source sets

Fix a compact \(K\subset\Delta_d^\circ\). The continuous functions
\(\mathsf H(P)\) and \(\rho(P)\) have positive minima on \(K\).
The count variances used in (B11) are bounded by constants times \(M\), uniformly over \(P\). The entropy function is uniformly continuous on each finite closed simplex. Together with \(S_M\le kM\) and the type-size error \(O(\log(M+1))\), this proves that both convergences in (B11) hold uniformly in probability on \(K\). Their boundedness then makes the expectation limit for the positive difference uniform as well.

The seed constants in (B8) are uniform because \(\rho\) is bounded below. The extracted fair word and its length form a deterministic function of the input batch, so \(\mu_L\le L H_2(P)\). Together with (B13), this implies \(L/\mu_L\to1/H_2(P)\) uniformly on \(K\). The success probability in the proof of (B15) is likewise uniformly positive for all sufficiently large \(L\); for each remaining \(L\ge2\), positive bit production has a positive minimum probability on \(K\), and finitely many constants suffice. Thus
\[
\sup_{P\in K}\left|\frac{\mathbb E_PD_M}{M}-c(P)\right|\to0,
\qquad
\sup_{P\in K}\mathbb E_PD_M^2\le C_KM^2.
\tag{B20}
\]
The matching lower bounds for (B17) are exact, so a uniform upper error suffices.

Weighted averaging gives \(\mathbb E_PA_B/B^2\to c(P)/2\) uniformly, and
\(\operatorname{Var}_P(A_B)\le C_KB^3\). The continuous \(c(P)\) lies in a fixed compact subinterval of \((0,\infty)\). For \(0\lt\eta\lt\min_K c\), choose integers
\[
B_-(P,n)=\left\lfloor\sqrt{\frac{2n}{c(P)+\eta}}\right\rfloor,\qquad
B_+(P,n)=\left\lceil\sqrt{\frac{2n}{c(P)-\eta}}\right\rceil.
\]
These indices are used only in the proof, not by the converter. The uniform mean limits leave gaps proportional to \(n\) between \(n\) and the two expected input totals. Chebyshev's inequality and the \(O_K(B^3)\) variance bound show, uniformly on \(K\), that
\[
\Pr_P\{A_{B_-}\le n\lt A_{B_+}\}\longrightarrow1.
\]
On this event \(T_{B_-}\le O_n\le T_{B_+}\). Divide by \(n\), use (B18) on the complementary event, and then let \(\eta\downarrow0\). This proves (B3).

## 8.7 Sharp applications outside the stopped-power class

**Corollary 2 (entropy-increasing finite channels).** For a fixed stochastic matrix \(W\), one deterministic converter from iid \(P\) to iid \(PW\) attains
\(\min\{1,\mathsf H(P)/\mathsf H(PW)\}\).
At each \(P\) with \(\mathsf H(PW)\ge\mathsf H(P)\), this is the exact entropy capacity. In particular, if \(W\) is a \(d\)-by-\(d\) doubly stochastic matrix, then
\[
\boxed{C_{P\mapsto PW}^{\rm det}(P)
=\frac{\mathsf H(P)}{\mathsf H(PW)}}
\quad(P\in\Delta_d^\circ).
\tag{B21}
\]
One converter attains this capacity uniformly in expected rate on compact subsets.

*Proof.* Take deterministic arity one. For a doubly stochastic \(W\), concavity of \(\phi(t)=-t\log t\) and the column sums give
\(\phi((PW)_j)\ge\sum_iW_{ij}\phi(P_i)\).
Summing and using the row sums proves \(\mathsf H(PW)\ge\mathsf H(P)\). Apply Theorem 3. \(\square\)

For example, half the identity plus half a cyclic permutation on three symbols gives
\[
Q(P)=\big((P_1+P_3)/2,(P_2+P_1)/2,(P_3+P_2)/2\big).
\]
Both independent source parameters and the target law remain unknown. Permutation channels and constant uniform targets include classical special cases; the corollary concerns the whole specified family.

**Corollary 3 (noise-regularized bounded factories).** Let \(R(P)\) be the output law of any known stochastic channel from \(\mathcal D^k\) to \(\mathcal E\), and put
\[
Q_\theta(P)=(1-\theta)U_e+\theta R(P),\qquad
0\lt\theta\le\frac{\log e}{k\log d+\log e}.
\tag{B22}
\]
Then, throughout \(\Delta_d^\circ\),
\[
\boxed{C_{Q_\theta}^{\rm det}(P)
=\frac{\mathsf H(P)}{\mathsf H(Q_\theta(P))}.}
\tag{B23}
\]
The capacity is attained by one converter with the compact-uniform property (B3).

*Proof.* Choose arity zero and a uniform target with probability \(1-\theta\), and arity \(k\) with channel \(R\) with probability \(\theta\). Then \(\kappa=\theta k\). Concavity gives
\(\mathsf H(Q_\theta(P))\ge(1-\theta)\log e\),
whereas \(\mathsf H(P)\le\log d\). Condition (B22) makes the entropy branch active everywhere. Theorem 3 applies. A randomized factory using at most \(k\) inputs is included by padding to \(k\) and averaging its known auxiliary randomness. \(\square\)

The displayed noise threshold is sufficient; optimality of that threshold is not asserted. For binary input and output, take the two-input AND channel and \(\theta=1/4\). This gives
\[
f(p)=\frac38+\frac14p^2,\qquad
C_f^{\rm det}(p)=\frac{h(p)}{h(3/8+p^2/4)}.
\tag{B24}
\]
It is a convex, nonconstant target with both endpoint values interior. Moreover
\(1-f(1-x)=3/8+x/2-x^2/4\)
has a negative quadratic coefficient. Hence this example lies outside Definition 1 and its positive-coefficient scaled variants. The general construction is not restricted to concave Bernoulli targets or to one unknown parameter.


# 9. The original entropy question and global power capacities

Nacu and Peres [1, Section 8, Question 2] ask about expected output rate on a closed interior interval, with uniform approximation to the entropy ratio over that interval, and identify the square map as a test case. Corollary 1 supplies fractional-power targets with a pointwise entropy-ratio limit; no uniform finite-horizon claim is made for that construction here. Theorem 3 additionally gives uniform convergence of expected throughput on compact parameter sets. Thus Corollaries 2 and 3 give the stated uniform entropy efficiency for their specified families, including nonconstant nonlinear targets such as (B24). These are positive classes, not a complete capacity classification for all analytic factories.

The square target is different. The two-parameter information bound for arbitrary exact streams is
\[
r^+(p)\le\inf_{q\in J:\,f(q)\ne f(p)}
\frac{d(p\Vert q)}{d(f(p)\Vert f(q))}.
\tag{35}
\]
For completeness, the standard fixed-block converse [8] applies by completing the observed \(n\)-input prefix with an independent \(q\)-tail until a fixed \(m\)-output target is available. Under \(q\) this is exact; under \(p\) the hybrid and original outputs agree whenever \(O_n\ge m\). Absolute continuity of the finite prefix ensures almost-sure completion. The strong-converse bound controls this event and gives an exponentially decaying far tail, which transfers the bound to expected output counts. This is a comparison channel for a chosen \(q\), not an algorithm supplied the unknown bias. The general converse is inherited, rather than claimed as an independent theorem here.

For an integer \(k\ge2\), the entire KL ratio \(d(p\Vert q)/d(p^k\Vert q^k)\) decreases strictly in \(q\), after continuous extension at \(q=p\). To verify this, the ratio of derivatives is
\[
\frac{(d/dq)d(p\Vert q)}{(d/dq)d(p^k\Vert q^k)}
=\frac{\sum_{j=0}^{k-1}q^j}
{k\sum_{j=0}^{k-1}p^{k-1-j}q^j}.
\tag{36}
\]
The coefficient ratios in this quotient decrease with \(j\), so its derivative is negative by expansion of the cross product. The original divergence ratio is the weighted average of (36) between \(p\) and \(q\), with the positive signed derivative weight. Its derivative is negative on both sides of \(p\).

Consequently for \(J=[1/3,2/3]\), \(p=1/2\), and \(f(p)=p^2\),
\[
\frac23\le C_J^{\mathrm{det}}(1/2)
\le C_J^{\mathrm{free}}(1/2)
\le\frac{d(1/2\Vert2/3)}{d(1/4\Vert4/9)}
=0.7249310286598346\ldots.
\tag{37}
\]
The lower bound is the classical short-circuit AND converter: inspect a second input only when the first is one. Its expected cost is \(1+p\). Theorem 2 excludes a fixed-success-count batch route toward closing (37), but does not close the interval. No exact compact-square capacity is asserted.

Since \(h(1/2)/h(1/4)>1\), while the upper bound in (37) is smaller than one, the general entropy-efficiency assertion in the original question has a negative answer on this compact interval. In fact, even the free-tape class cannot reach that entropy ratio at its midpoint. This inherited information obstruction does not determine the exact compact-square capacity. It must be distinguished from the sharp positive classes established in Sections 1--8.

For completeness, the same inherited converse also settles the original full-domain integer-power sharpness problem.

**Corollary 4 (global integer powers).** For every integer \(k\ge2\), when correctness is required throughout \(p\in(0,1)\),
\[
\boxed{
C_{p^k}^{\rm det}(p)=C_{p^k}^{\rm free}(p)
=\frac{1-p}{1-p^k}
=\frac1{1+p+\cdots+p^{k-1}}.}
\tag{38}
\]
One deterministic converter attains this value almost surely and in expected output count at each fixed \(p\).

*Proof.* Take \(q\uparrow1\) in (35), now for the full-domain parameter set. The leading logarithmic terms give
\[
\lim_{q\uparrow1}
\frac{d(p\Vert q)}{d(p^k\Vert q^k)}
=\frac{1-p}{1-p^k},
\]
because \(1-q^k\sim k(1-q)\). This bounds every causal converter, including those with a free tape. For the lower bound, read inputs until either the first zero or \(k\) successive ones, output their AND, and restart on fresh input. Each output is exactly \(\operatorname{Ber}(p^k)\), independent of the previous outputs. Each cycle uses between one and \(k\) inputs, with mean
\(\sum_{j=0}^{k-1}p^j\).
The ordinary renewal law gives the almost-sure throughput equal to the reciprocal mean. Since \(O_n\le n\), bounded convergence gives the same expected throughput. \(\square\)

The KL converse and this short-circuit construction are prior ingredients. Their consequence (38) is included to retain the global power result; it is not counted as a new transport principle.

# 10. Position relative to prior work and limits

Several different universality notions must be separated. Universal random-number generation [6] maps unknown finite-memory sources to constant uniform outputs and supplies the type-extraction ingredient. Universal finitary coding [9] permits a single map for a class of source distributions, with a fixed target and entropy margin. Older one-sided finitary coding already exists [10]. More broadly, the nonergodic factor theorem of Kieffer and Rahe [17], stated and developed in [18, p.2 and Section 5], supplies one measurable map for varying source measures and corresponding varying Bernoulli targets. That statement does not provide the finite causal release and expected input budgets required here. The original text of [17] was not acquired; our description follows the explicit theorem in [18].

Randomness-conserving protocols [13] already use deterministic prefix-monotone stream transducers, read only consumed inputs, allow finite output batches, and approach optimal entropy efficiency. Their general conversion setting assumes known distribution parameters, but their Section 4.4 explicitly gives an unknown-source-to-known-uniform-target subfamily that does not require the input distribution. Thus neither causality, multiple outputs, source universality for a constant target, nor entropy-efficient deterministic conversion alone is a new feature. Here the same maps must work for the continuum of unknown biases and their corresponding unknown nonconstant target biases.

Recent online randomness recycling [7] receives a known target distribution at each round and uses fair coins. Its real-probability and countable-support extension [19] further strengthens that conditional-sampling ingredient. Neither supplies the particular unknown-parameter transport from a given source channel. Conversely, a classical negative-binomial coupling alone leaves the cost of the target word orderings unaccounted for. Equations (17)--(28) and (B8)--(B17) account for both roles of the original source.

Bounded-input Bernoulli factories themselves are classical: [14, Propositions 2.1--2.2] gives their Bernstein coefficient construction and characterization with known auxiliary random variables. Universal delay-limited simulation [15] includes batches and variable request schedules, while retaining the source law as the target and receiving an independent random key. Fidelity-constrained universal simulation [16] allows different output laws and includes uniform contamination; its displayed contamination construction mixes whole blocks, and its simulator receives an unrestricted key. These are substantive antecedents. Theorem 3 instead supplies an exact product target, a generated source-independent conditional kernel, and a proof charging all randomization to the consumed unknown-source inputs.

The entropy identity for a terminal source word and entropy-ratio approximation for known source and target laws are already explicit in [20, Theorems 1--2]. Residual-randomness recycling in multiple-output Bernoulli factories also predates this work: the current author-maintained exposition [21, Multiple-Output Bernoulli Factory] describes a rational/Bernstein block procedure inspired by a thinning construction communicated by Peres. It does not claim optimal throughput. The new assertion is not the recycling idea or the entropy identity alone, but the finite-channel transport, its complete maximum-cost formula, and the resulting unknown-source exact capacities. The private communication cited in [21] was not independently available.

Large-sample experiment comparison [11] gives broad conditions for finite parameter families in fixed-block and catalytic settings. Exact sequential comparison [12] likewise has a finite parameter set in its stated model. Refining a finite grid of biases does not automatically give one exactly correct interval algorithm: calibration constants and the finite linear systems vary with that grid. Those results provide important benchmarks and converses, but no continuum passage is assumed in this paper.

The certified class in Definition 1 is deliberately explicit. Endpoint exponent alone is not an achievability theorem. Theorem 3 uses a different explicit hypothesis: the bounded input arity is selected independently of source values. A general adaptive factory has a parameter-dependent stopping-length law, so its total cannot be sampled in advance by (B5). Conditioning on that stopping length also need not leave a uniform source ordering. Truncating a fast factory would require an exact continuation and controlled remainder costs; no such general reduction is proved.

The results do not characterize arbitrary analytic factories, do not solve proper-interval power capacities above exponent one, and impose no computational, memory, or delay bounds. Theorem 1 is pointwise in \(p\); Theorem 3 additionally has compact-uniform expected convergence. Endpoint constants may diverge. Arbitrary fixed real coefficients define mathematical maps. Rational finite channel and arity probabilities in Theorem 3 give finite polynomial kernels and effective exact interval comparisons, hence an executable description without an unknown-parameter oracle.

The proofs are mathematical proofs supplemented by finite arithmetic diagnostics. They are not machine-checked formal proofs or external peer review. The literature comparison records identified antecedents and model distinctions; it does not certify exhaustive priority.

# 11. Reproducibility

The accompanying standard-library Python script evaluates truncated power series with exact rational arithmetic and independently constructs the pure-power kernel by the urn recursion. It checks 126 pure-power parameter triples through failure count 24, corresponding to 3,150 rows and 40,950 entries; all rows are nonnegative, normalized, and identical under the two constructions. It checks another 63 non-power coefficient cases and explicit negative-coefficient witnesses in both forbidden regions. It also recomputes the numerical KL bound in (37).

A second standard-library script compares the finite-channel coefficient kernel with direct enumeration of arity layouts, ordered source chunks, and channel outcomes. It covers the noisy-square example through \(M=5\), a ternary cyclic doubly stochastic channel through \(M=4\), and a distinct random-arity \(0,1,2\) example through \(M=4\), including \(M=0\). It checks 221 kernel rows, 4,291 entries, 1,207 target-type groups, and 52,257 positive enumeration paths. For 64 rational-source/block cases, each implementation checks 860 complete target-word probabilities against the exact iid product law. All discrepancies are exactly zero. Zero arity, zero total input, row normalization, type uniformity, and independence of the total-arity law from \(P\) are included.

The finite checks diagnose arithmetic and implementation mistakes. The coefficient identities, asymptotic arguments, and impossibility assertions are justified by the proofs above, not extrapolated from the checked range.

# References

[1] Ş. Nacu and Y. Peres, *Fast simulation of new coins from old*, Annals of Applied Probability **15**(1A), 93--115 (2005). DOI: [10.1214/105051604000000549](https://doi.org/10.1214/105051604000000549).

[2] L. Mendo, *An asymptotically optimal Bernoulli factory for certain functions that can be expressed as power series*, Stochastic Processes and their Applications **129**(11), 4366--4384 (2019). DOI: [10.1016/j.spa.2018.11.017](https://doi.org/10.1016/j.spa.2018.11.017).

[3] J. Pitman, *Combinatorial Stochastic Processes*, Lecture Notes in Mathematics **1875**, Springer (2006), Theorem 3.2 and Section 3.4. [Author text](https://www.stat.berkeley.edu/~aldous/206-Exch/Papers/pitman_CSP.pdf).

[4] M. Giordano, P. De Blasi, and M. Ruggiero, *A reversible allelic partition process and Pitman sampling formula*, ALEA **17**, 375--388 (2020), Section 2. DOI: [10.30757/ALEA.v17-15](https://doi.org/10.30757/ALEA.v17-15).

[5] D. Basu and C. A. B. Pereira, *A Note on Blackwell Sufficiency and a Skibinsky Characterization of Distributions*, Sankhya A **45**(1), 99--104 (1983); reprinted in *Selected Works of Debabrata Basu*, 385--390 (2011). Reprint DOI: [10.1007/978-1-4419-5825-9_33](https://doi.org/10.1007/978-1-4419-5825-9_33).

[6] G. Seroussi and M. J. Weinberger, *Optimal Algorithms for Universal Random Number Generation From Finite Memory Sources*, IEEE Transactions on Information Theory **61**(3), 1277--1297 (2015). DOI: [10.1109/TIT.2014.2386860](https://doi.org/10.1109/TIT.2014.2386860).

[7] T. L. Draper and F. A. Saad, *Efficient Online Random Sampling via Randomness Recycling*, Proceedings of the 2026 ACM-SIAM Symposium on Discrete Algorithms, 2473--2511 (2026). DOI: [10.1137/1.9781611978971.89](https://doi.org/10.1137/1.9781611978971.89).

[8] X. Wang and M. M. Wilde, *Resource theory of asymmetric distinguishability*, Physical Review Research **1**, 033170 (2019), Appendix J.2. DOI: [10.1103/PhysRevResearch.1.033170](https://doi.org/10.1103/PhysRevResearch.1.033170).

[9] N. J. A. Harvey, A. E. Holroyd, Y. Peres, and D. Romik, *Universal finitary codes with exponential tails*, Proceedings of the London Mathematical Society **94**, 475--496 (2007). DOI: [10.1112/plms/pdl018](https://doi.org/10.1112/plms/pdl018).

[10] A. del Junco, *Finitary codes between one-sided Bernoulli shifts*, Ergodic Theory and Dynamical Systems **1**(3), 285--301 (1981). DOI: [10.1017/S0143385700001267](https://doi.org/10.1017/S0143385700001267).

[11] M. U. Farooq, T. Fritz, E. Haapasalo, and M. Tomamichel, *Matrix Majorization in Large Samples*, IEEE Transactions on Information Theory **70**(5), 3118--3144 (2024). DOI: [10.1109/TIT.2024.3352088](https://doi.org/10.1109/TIT.2024.3352088).

[12] Z. Li and T. Liu, *Ranking Experiments under Sequential Sampling*, arXiv:2608.19897v3 (3 November 2026), preprint. [Author-hosted version](https://economics.yale.edu/sites/default/files/2026-11/2608.19897v3.pdf).

[13] D. Kozen and M. Soloviev, *Coalgebraic Tools for Randomness-Conserving Protocols*, Journal of Logical and Algebraic Methods in Programming **125**, 100734 (2022). DOI: [10.1016/j.jlamp.2021.100734](https://doi.org/10.1016/j.jlamp.2021.100734).

[14] V. Goyal and K. Sigman, *On simulating a class of Bernstein polynomials*, ACM Transactions on Modeling and Computer Simulation **22**(2), Article 12, 1--5 (2012). DOI: [10.1145/2133390.2133396](https://doi.org/10.1145/2133390.2133396). [Author text](https://www.columbia.edu/~vg2277/simulate_bernstein.pdf).

[15] N. Merhav, G. Seroussi, and M. J. Weinberger, *Universal Delay-Limited Simulation*, IEEE Transactions on Information Theory **54**(12), 5525--5533 (2008). [Author text](https://www.ee.technion.ac.il/people/merhav/papers/p93.pdf).

[16] N. Merhav and M. J. Weinberger, *Universal Simulation With Fidelity Criteria*, IEEE Transactions on Information Theory **55**(1), 292--302 (2009). DOI: [10.1109/TIT.2008.2008130](https://doi.org/10.1109/TIT.2008.2008130).

[17] J. C. Kieffer and M. Rahe, *Selecting Universal Partitions in Ergodic Theory*, Annals of Probability **9**(4), 705--709 (1981). DOI: [10.1214/aop/1176994379](https://doi.org/10.1214/aop/1176994379). The theorem is consulted through [18].

[18] B. Seward, *Positive entropy actions of countable groups factor onto Bernoulli shifts*, Journal of the American Mathematical Society **33**(1), 57--101 (2020). DOI: [10.1090/jams/931](https://doi.org/10.1090/jams/931). [Author text](https://mathweb.ucsd.edu/~bseward/Files/sinai.pdf).

[19] T. L. Draper, D. G. Harris, and F. A. Saad, *Online Random Sampling with Real Probabilities*, arXiv:2607.13828v1 (15 July 2026), preprint. [Author preprint](https://arxiv.org/pdf/2607.13828).

[20] D. Romik, *Sharp entropy bounds for discrete statistical simulation*, Statistics & Probability Letters **42**(3), 219--227 (1999). DOI: [10.1016/S0167-7152(98)00174-6](https://doi.org/10.1016/S0167-7152(98)00174-6). [Author text](https://danromik.com/resources/papers/entropy.pdf).

[21] P. Occil, *Supplemental Notes for Bernoulli Factory Algorithms*, section Multiple-Output Bernoulli Factory, author-maintained technical notes, version dated 23 November 2026, accessed 26 November 2026. [Online text](https://peteroupc.github.io/bernsupp.html#multiple-output-bernoulli-factory).
