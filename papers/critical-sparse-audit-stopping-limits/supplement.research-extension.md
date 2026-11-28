---
title: "The exact confidence hierarchy and unequal recovery in critical sparse audits"
lang: en
---

## Abstract

Binary labels may be selectively hidden under a predictable probability limit. Hidden labels are independently audited with probability \(a\), and the observation distinguishes reports from audits. We derive the optimal worst-case expected number of raw rounds when false-alarm probability is controlled over the entire horizon and every alternative must alarm almost surely. At the contact boundary, fixed confidence gives \((1-\alpha)/(\rho a)\) to leading order, whereas vanishing \(\alpha=a^{\gamma+o(1)}\) produces audit-count steps. When the positive gap has scale \(\sqrt{a\log(1/a)}\), the limiting passage law has Poisson jumps and deterministic drift. We calculate its atoms, density and second moment, and identify a local minimax survival curve with Gaussian transitions at every positive atom. In a separate fixed-confidence regime with a gap of order \(\sqrt a\), a stopped likelihood power and a gated first-audit comparison give the exact interpolation between the no-report and report-information limits. The upper bounds hold for adaptive outcome and hiding laws. We further prove strict interior bounds at every finite critical confidence coefficient, together with convex continuous subsequential profiles. For known unequal recovery rates of hidden positives and negatives, we derive an exact fixed-confidence phase diagram. Continued absence of a recovered label can itself carry decisive information, producing a contact constant that depends on the ratio of the two recovery rates. A finite-experiment risk and cost certificate transfers this effect from an iid interpretation to the entire adaptive class. For every fixed critical confidence layer, we then identify a unique exact minimax profile, constructed recursively by one-dimensional quadratures. A finite conditional-risk envelope and a concave-conjugate inequality control every randomized testing rule, including arbitrary capital jumps. A multistage predictable capital rule attains the profile uniformly over the adaptive alternatives. The resulting universal hierarchy has increasing logarithmic degree at small coefficients and Gaussian, exponential, then stretched-exponential deficits at large coefficients; these endpoint statements concern the profiles after the sparse-audit limit.

## 1. Model and claims

Fix \(0< p< q<1\), and put \(\rho=q-p\). At round \(s\), a binary outcome has conditional success probability \(\theta_s\), given the full observed past and previous procedural randomization. Write \(h_{1s}\) and \(h_{0s}\) for the conditional probabilities of an initially hidden positive and negative. They satisfy
\[
 0\le h_{1s}\le\theta_s,\qquad
 0\le h_{0s}\le1-\theta_s,\qquad h_{1s}+h_{0s}\le\rho.
\]
Once the initial hiding decision has been made, a hidden label is independently and correctly recovered with probability \(a\in(0,1)\). The five observable categories are reported positive, reported negative, audited positive, audited negative, and still hidden. The null permits \(\theta_s\le p\) every round. The alternative permits \(\theta_s\ge q\) every round. The conditional reporting and outcome laws may depend on the observed history, within the given constraints. The reporter cannot use the current audit coin. The observed categories match [1, §7.1].

An alarm time \(\tau\) may take value \(\infty\), with \(\tau=0\) allowed using independent procedural randomization. A level-\(\alpha\), power-one rule alarms with probability at most \(\alpha\) under every null process and probability one under every alternative process. Its cost is the maximum in the sense of a supremum of \(\mathbb E_Q\tau\) over the alternative processes. Let \(T_a(\alpha)\) be the infimum of that cost over all such rules. The count is in raw rounds, including those without an observed label.

The sparse-audit study [1, Theorem 6] proved the \(a^{-1}\) order at fixed \(\alpha\), leaving the constant open in §10 and excluding a joint-limit conclusion in §7.2. We work at its critical boundary. The all-negative and all-positive hidden masses used at that boundary are feasible since \(\rho<\min(q,1-p)\).

**Theorem 1.** For \(\alpha\in(0,1)\) fixed,
\[
 \lim_{a\downarrow0}aT_a(\alpha)=\frac{1-\alpha}{\rho}.
 \qquad\text{(1)}
\]
If \(\alpha=\alpha(a)\to0\) with \(\log\alpha(a)/\log a\to0\), then the limit is \(1/\rho\). If
\(\log\alpha(a)/\log a\to\gamma>0\) and \(2\gamma\) is not an integer, then
\[
 \lim_{a\downarrow0}aT_a(\alpha(a))=\frac{\lceil2\gamma\rceil}{\rho}.
 \qquad\text{(2)}
\]
At a positive half-integer \(\gamma=m/2\), \(m\in\mathbb N\), the \(\liminf\) is at least \(m/\rho\), and the \(\limsup\) is at most \((m+1)/\rho\).

## 2. Two lower bounds

Let \(Q\) be the iid alternative with probability \(q\) and hidden masses \((\rho,0)\). The iid null with probability \(p\) and masses \((0,\rho)\) has identical probabilities for the three categories other than audited labels. The audit arrives with probability \(a\rho\) each round under \(Q\). Consequently any procedure has the same probability under this pair of alarming before the first audited label. Its null level bounds that probability by \(\alpha\). Under \(Q\), power one and predictable summation of audited-label indicators give
\[
 a\rho\,\mathbb E_Q\tau
 =\mathbb E_Q[\text{audited labels through }\tau]\ge1-\alpha.
 \qquad\text{(3)}
\]
This is the lower bound in [1, Theorem 6] specialized to criticality, including procedural randomization.

For smaller \(\alpha\), keep \(Q\) but change the iid null to \(P_a\) with probability \(p\) and masses \((\eta,\rho-\eta)\), where \(\eta=\sqrt a\) for sufficiently small \(a\). The two report probabilities are \(p,1-q\) under \(Q\) and \(p-\eta,1-q+\eta\) under \(P_a\). Both laws have still-hidden probability \((1-a)\rho\). Audited positives have probabilities \(a\rho,a\eta\), respectively. An audited negative is impossible under \(Q\). Thus the log likelihood along a \(Q\)-path of length \(t\) is
\[
 \Lambda_t=A_t\log(\rho/\eta)+\sum_{s=1}^t \xi_s,
\]
where \(A_t\) counts audited positives and \(\xi_s\) is the reported-category log likelihood, with value zero on an unreported observation. Under \(Q\), \(\xi_s\) is iid with absolute value at most \(C\eta\), mean \(O(\eta^2)\), and variance \(O(\eta^2)\). Indeed the two report contributions to its mean have first-order terms \(+\eta\) and \(-\eta\). For each fixed \(H>0\), the expected cumulative mean and the cumulative variance are bounded through \(\lfloor H/a\rfloor\). The \(L^2\) martingale maximal inequality therefore yields
\[
 \max_{t\le H/a}\left|\sum_{s=1}^t\xi_s\right|=O_{Q}(1),
\]
where \(O_Q(1)\) means bounded in probability as \(a\downarrow0\).

Let \(S_k\) be the time of the kth audited positive under \(Q\). For a fixed integer \(k\ge1\), suppose \(\gamma>(k-1)/2\). Take \(\varepsilon>0\) with \((k-1)/2+\varepsilon<\gamma\). On \(\{\tau< S_k,\,\tau\le H/a\}\), the audit count at \(\tau\) is at most \(k-1\). Apart from an event of \(Q\)-probability \(o(1)\), the likelihood ratio there is at most \(a^{-((k-1)/2+\varepsilon)}\), uniformly over procedures. Stopped change of measure on the event with this likelihood bound gives \(Q\)-probability at most \(\alpha(a)a^{-((k-1)/2+\varepsilon)}=o(1)\). This use of change of measure follows by summing over disjoint finite stopping times, including zero, and admitting the same independent procedure coins under both laws. Hence
\[
 Q(\tau< S_k,\ \tau\le H/a)=o(1).
\]
The time \(S_k\) is a sum of \(k\) geometric waiting times with success probability \(a\rho\), independently of the test's choice to stop observing. Therefore \(aS_k\) converges in distribution to the sum of \(k\) independent rate-\(\rho\) exponentials. Comparing the expectations of \(a\tau\) and \(aS_k\) truncated at \(H\) costs at most \(H Q(\tau< S_k,\tau\le H/a)\). First let \(a\downarrow0\) and then \(H\to\infty\). This proves
\[
 \liminf_{a\downarrow0}aT_a(\alpha(a))\ge k/\rho
 \quad\text{if}\quad \gamma>(k-1)/2 .
 \qquad\text{(4)}
\]
The \(o(1)\) bounds used for each fixed \(H\) are uniform in the test.

## 3. An adaptive upper bound

Let \(R_s\) indicate an originally reported positive, \(I_s\) indicate an audited positive, and write \(r_s=\mathbb E[R_s\mid\mathcal F_{s-1}]=\theta_s-h_{1s}\). Put
\[
 D_t=\sum_{s\le t}(R_s-p),\qquad
 M_t=\sum_{s\le t}(R_s-r_s),\qquad
 C_t=\sum_{s\le t}h_{1s}.
\]
Here \(M_t\) is a martingale with increments of absolute value at most one, \(D_t\) is observable, and \(C_t\) is used in the proof. Let \(N\) be a deterministic horizon, \(b>0\) a boundary, and \(k\) a positive integer. During rounds \(1,\ldots,N\), alarm as soon as \(D_t\ge b\), or after the kth audited positive observed on a round with \(D_{s-1}\ge-b\). If there is no alarm by \(N\), start a fresh fallback test. The fallback is the label-thinning rule of [1, Theorem 6], at level \(\beta\): use every audited label and independently use each originally reported label with probability \(a\). Multiplying Bernoulli likelihood factors for retained labels gives level \(\beta\) and conditional worst expected additional cost at most \(F/(a)\), where
\[
 F=\frac{\log(1/\beta)+\log(q/p)}{d(q\|p)} .
\]
The bound follows from the positive drift of the bounded log factors under the alternative. It holds after any foreground history, since the class constraints remain conditional.

Use the two-sided maximal Azuma inequality in the form
\[
 \epsilon:=2e^{-b^2/(2N)},\qquad
 \Pr\bigl(\max_{t\le N}|M_t|\ge b\bigr)\le\epsilon.
\]
Write \(G\) for the event \(\max_{t\le N}|M_t|< b\). In the analysis the raw process may be continued after an alarm; the foreground rule uses only its observed prefix.

### 3.1. Null level

Under any null process, \(r_s-p\le-h_{1s}\), so \(D_t\le M_t-C_t\). On \(G\), the report-only boundary is never reached. Every eligible audit round has \(C_{s-1}\le2b\). For the probability bound, count only audited positives on rounds with \(C_{s-1}\le2b\), using a predictable mask. This auxiliary count dominates the foreground gated count on \(G\). Its conditional occurrence probabilities \(u_s=a h_{1s}\mathbf1_{\{C_{s-1}\le2b\}}\) sum pathwise to at most \(u=a(2b+1)\), because \(C\) is nondecreasing with increments at most one.

For a predictable Bernoulli count with such a bound, its exponential with parameter \(\lambda>0\), divided by the product of the conditional moment factors \(1+(e^\lambda-1)u_s\), is a nonnegative martingale of mean one. The product is at most \(\exp[(e^\lambda-1)u]\). Markov's inequality, at \(\lambda=\log(k/u)\) when \(u< k\), then bounds the chance of \(k\) or more counts by \((eu/k)^k\). The whole rule has level at most
\[
 \epsilon+\left(\frac{ea(2b+1)}{k}\right)^k+\beta
 \qquad\text{when } a(2b+1)< k.
 \qquad\text{(5)}
\]
The fallback term is valid without a restriction on the chance of reaching it.

### 3.2. Expected foreground cost

Under any alternative process \(r_s\ge q-\rho=p\), so \(D_t\ge M_t\). On \(G\), the audit gate stays open throughout. Let \(S\le N\) be the first foreground alarm or \(N\) if no alarm occurs earlier. On \(G\) at most \(k\) audited positives are seen through \(S\). In all cases \(D_S\le b+1\) because the report increment is at most one and the test stops on its first threshold crossing. The alternative constraint \(\theta_s\ge q\) implies \(h_{1s}\ge\rho-(r_s-p)\). On \(G\) it follows that
\[
 C_S\ge \rho S-D_S+M_S\ge \rho S-2b-1.
\]
On \(G^c\) use \(C_S\ge0\) and the raw bound of \(N\) for the number of audits. By predictable summation \(\mathbb E A_S=a\mathbb E C_S\) for \(A_t=\sum_{s\le t}I_s\), since \(S\) is bounded. Combining these bounds gives
\[
 a\rho\,\mathbb E S
 \le k+a(2b+1)+(1+a\rho)N\epsilon .
 \qquad\text{(6)}
\]

### 3.3. Fallback cost

On \(G\) and no foreground alarm, \(A_N\le k-1\) and \(C_N\ge\rho N-2b\) by the same drift argument. For \(z\in(0,1)\),
\[
 Z_t=\frac{z^{A_t}}{\prod_{s\le t}[1-(1-z)a h_{1s}]}
\]
is a nonnegative martingale with expectation one. The denominator is at most \(\exp[-(1-z)a C_t]\). On the specified event, \(Z_N\ge z^{k-1}\exp[(1-z)a(\rho N-2b)]\). This yields
\[
 \Pr(\text{fallback})
 \le \epsilon+z^{-(k-1)}\exp[-(1-z)a(\rho N-2b)].
 \qquad\text{(7)}
\]
In particular the cost of the fallback, in \(a\)-scaled rounds, is at most \(F\) times this probability, uniformly over alternatives.

## 4. Taking the limits

With \(L=\log(1/a)\), put \(K=8/\rho\), \(N=\lceil KL/a\rceil\), and \(b=4\sqrt{K(k+2)}L/\sqrt a\). For each fixed \(k\), \(\epsilon=O(a^{4(k+2)})\) for sufficiently small \(a\). Also \(a(2b+1)=O(\sqrt a L)\). With \(z=1/2\) the exponential term in (7) is \(O(a^4)\). Thus the fallback contributes \(o(1)\) in scaled cost if \(\log(1/\beta)=O(L)\), and the foreground contributes at most \(k/\rho+o(1)\).

For \(\alpha(a)\to0\), \(\log\alpha(a)/\log a\to\gamma\), choose \(\beta=\alpha(a)/2\). If \(\gamma< k/2\), the first two terms in (5) are \(o(\alpha(a))\). This gives the upper bound \(k/\rho\). For \(0<\gamma\) outside positive half-integers, take \(k=\lceil2\gamma\rceil\) and combine with (4). At a half-integer \(\gamma=m/2\), use \(k=m+1\) for the upper bound and \(k=m\) in (4). For \(\gamma=0\) with \(\alpha(a)\to0\), use \(k=1\) and the lower bound (3).

At fixed \(\alpha\), use the level-\(\varepsilon_a\) test just constructed for \(\varepsilon_a=a^{1/4}\), whose worst expected scaled cost is at most \(1/\rho+o(1)\). For sufficiently small \(a\), alarm at time zero with independent probability \((\alpha-\varepsilon_a)/(1-\varepsilon_a)\), and otherwise run that test. The total level is at most \(\alpha\), power is one, and the cost is multiplied by \((1-\alpha)/(1-\varepsilon_a)\). Combine with (3) to obtain (1).

## 5. Approaching the contact boundary from either side

Keep \(p\) and \(\rho\) fixed and write \(q_a=p+\rho+\Delta_a\), with \(\Delta_a\to0\). Let \(T_a(\alpha;q_a)\) be the same minimax cost at this alternative threshold. Put \(s_0=1-p-\rho>0\) and \(L=\log(1/a)\).

**Theorem 2.** The following limits hold. In its moving-confidence assertions, \(\log\alpha(a)/\log a\to\gamma>0\).

1. If \(\Delta_a\le0\), then at fixed \(\alpha\in(0,1)\), \(aT_a(\alpha;q_a)\to(1-\alpha)/\rho\). For moving confidence put \(w_a=-\Delta_a+\sqrt a\) and suppose \(\log w_a/\log a\to\lambda\in[0,1/2]\). If \(\lambda>0\), \(\log\alpha(a)/\log a\to\gamma>0\), and \(\gamma/\lambda\) is nonintegral, then \(aT_a(\alpha(a);q_a)\to\lceil\gamma/\lambda\rceil/\rho\). If instead \(\lambda=0\), then \(aT_a(\alpha(a);q_a)\sim\log(1/\alpha(a))/[\rho\log(1/w_a)]\).
2. If \(0\le\Delta_a=o(\sqrt{aL})\), the moving-confidence result in Theorem 1 holds with \(q_a\). For \(0\le\Delta_a=o(\sqrt a)\), the fixed-\(\alpha\) result in Theorem 1 also holds with \(q_a\).
3. At a positive integer \(\gamma/\lambda=m\) in either staircase, the exponent specifies the adjacent bounds \(m/\rho\) and \((m+1)/\rho\). Both bounds are attained by some confidence sequences with that same exponent, for each given gap sequence in the stated regimes.

**Proof.** First take \(\Delta_a=-d\le0\). Under the least-favorable alternative used for the lower bounds, the \(Q\)-report probabilities are \(p-d,s_0+d\). A null at \(p\) with hidden masses \((d+\sqrt a,\rho-d-\sqrt a)\) offsets the reported probabilities by \(-\sqrt a,+\sqrt a\), preserving their sum and the still-hidden probability. For small enough \(a\), this is feasible. The bounded-horizon report log likelihood remains \(O_Q(1)\), by the same cancellation and maximal inequality as in Section 2. Each audited positive contributes exactly \(\log(\rho/w_a)\). The argument in (4) therefore applies when \(\gamma>(k-1)\lambda\). For the fixed-confidence lower bound a null with \(h_1=d\) instead makes the report probabilities identical, so (3) applies without change.

For the upper bound replace the audit gate by \(D_{s-1}\ge-b-d(s-1)\). The null estimate \(D_t\le M_t-C_t\) still holds, so the auxiliary predictable audit count can be masked at \(C_{s-1}\le2b+dN\). Its total hazard is at most \(a(2b+dN+1)\). Under the alternative \(D_t\ge M_t-dt\), so the gate stays open on \(G\). The bounds (6) and (7) follow with \(\rho-d\) in place of \(\rho\), since \(h_{1s}\ge \rho-d-(r_s-p)\). Taking \(K=16/\rho\) and otherwise using the scales in Section 4 gives a foreground level \(O((w_a L)^k)+O(a^{4(k+2)})\), and scaled cost \(k/\rho+o(1)\).

When \(\lambda=0\), set \(m_a=\log(1/w_a)\), so \(m_a\to\infty\) and \(m_a=o(L)\). The same iid pair has per-round relative entropy \(a\rho m_a+O(a)\), by the report mean bound and audit log factor. The stopped relative-entropy inequality proved below in Section 6 gives \(aT_a\ge(1+o(1))\log(1/\alpha)/(\rho m_a)\). For the reverse bound, fix \(\varepsilon>0\) and take \(k=\lceil(1+\varepsilon)\log(1/\alpha)/m_a\rceil\). Then \(k\to\infty\), \(k=o(L)\). Use \(N=\lceil K L/a\rceil\) with \(K=16/\rho\) and a boundary \(b=C L/\sqrt a\) with a fixed sufficiently large \(C\) so the maximal-martingale error is \(O(a^{\gamma+3})\). The null hazard in (5) is \(O(w_a L)\). Its ratio to \(k\) is \(O(w_a m_a)\), so the \(k\)-count contribution is at most \(\exp[-k(m_a-\log m_a-O(1))]=o(\alpha)\). Equation (6) gives scaled foreground cost at most \((k+o(1))/(\rho-d)\). In (7) the factor \(2^{k-1}=\exp(o(L))\) is offset by the exponential in \(a(\rho-d)N\), so the scaled fallback cost still vanishes at level \(\alpha/2\). Let \(\varepsilon\downarrow0\).

The fixed-confidence upper bound also works for \(d\to0\) arbitrarily slowly. Write \(L_w=\log(1/w_a)\), use \(k=1\) and replace \(L\) by \(L_w\) in the horizon and boundary. Then the null audit hazard is \(O(w_a L_w)\), and \(\epsilon=O(w_a^{4(k+2)})\). To control the audited count on \(G^c\), note that its conditional occurrence probabilities are bounded by \(a\rho\). For \(i< j\), \(\mathbb E[I_i I_j]\le(a\rho)^2\) by conditioning before round \(j\). Thus \(\mathbb E[A_N^2]\le a\rho N+(a\rho N)^2\). Cauchy–Schwarz gives \(\mathbb E[A_S\mathbf1_{G^c}]=O(L_w\sqrt\epsilon)=o(1)\), and the remaining error \(a(\rho-d)N\epsilon\) in (6) is \(o(1)\). Choose fallback level \(\sqrt{w_a}/2\). Its contribution to the scaled cost vanishes by (7), while the whole test has level at most \(\sqrt{w_a}\) for small \(a\). The time-zero randomization in Section 4 gives the claimed fixed-confidence upper bound.

For \(\Delta_a\ge0\) apply the original gate. The alternative estimates only improve, so all its upper bounds hold. For the moving-confidence lower bound use the null with \(h_1=\sqrt a\) and total initial hiding \(\rho\). The report probability displacements are now \(\pm(\Delta_a+\sqrt a)\). On \(H/a\) rounds the report log likelihood's cumulative mean is \(O((\Delta_a+\sqrt a)^2/a)=o(L)\). Its centered maximum is \(O_Q((\Delta_a+\sqrt a)/\sqrt a)\) by the same \(L^2\) maximal inequality. Audited positives still contribute \(\tfrac12 L+\log\rho\). This gives (4) at its original thresholds. If \(\Delta_a=o(\sqrt a)\) for fixed \(\alpha\), use \(h_1=0\) under the null. On histories before the first audit the report log likelihood is now \(o_Q(1)\), uniformly through \(n=\lfloor H/a\rfloor\). Stopped change of measure yields \(Q(\tau< S_1,\tau\le n)\le\alpha+o(1)\). The bounded-time compensator gives
\[
 a\rho\,\mathbb E_Q(\tau\wedge n)\ge
 1-Q(S_1>n)-\alpha-o(1).
\]
Let \(a\downarrow0\) and then \(H\to\infty\).

At \(\gamma=m\lambda\), take \(k=m\) in the lower bound and \(k=m+1\) in the upper bound. To show that the exponent alone does not select a limit, in the first regime use
\[
 \alpha_\pm(a)=w_a^m e^{\pm\sqrt L}.
\]
For \(\alpha_+\), the \(m\)-audit rule's false-alarm cost fits its level because \(e^{\sqrt L}/L^m\to\infty\). For \(\alpha_-\), apply the change-of-measure proof with \(k=m+1\), bounding the report contribution through \(H/a\) by \(\sqrt L/2\) with probability tending to one. This forces \(m+1\) audits to leading order. In the nonnegative-gap regime take \(w_a=\sqrt a\), keep \(\alpha_+\), and use \(\alpha_-=w_a^m e^{-r_a}\), with
\[
 r_a=\sqrt{L\bigl(1+(\Delta_a+\sqrt a)^2/a\bigr)}.
\]
Then \(r_a=o(L)\), \(r_a\to\infty\), and the bounded-horizon report contribution is \(o_Q(r_a)\) by the preceding mean and maximal estimates. The same likelihood argument applies. Taking \(\Delta_a=0\) in this construction also proves sharpness of the adjacent bounds in Theorem 1. \(\square\)

## 6. The logarithmic transition and the report-dominated regime

Let \(\Delta_a=d>0\) tend to zero and write
\[
 A=\tfrac12(1/p+1/s_0),\qquad
 J(d)=(p+d)\log(1+d/p)+(s_0-d)\log(1-d/s_0).
\]
Taylor expansion gives \(J(d)\sim A d^2\).

**Theorem 3.** If \(d/\sqrt{aL}\to c\in(0,\infty)\) and \(\log(1/\alpha(a))/L\to\gamma>0\), then
\[
 \lim_{a\downarrow0}aT_a(\alpha(a);q_a)
 =\int_0^\infty\Pr\!\left(Ac^2 t+\tfrac12 N_\rho(t)<\gamma\right)\,dt,
 \qquad\text{(8)}
\]
where \(N_\rho\) is a Poisson process of rate \(\rho\). In particular, for \(v=Ac^2\) the right-hand side is
\[
 \frac1\rho\sum_{j\in\mathbb Z,\ 0\le j<2\gamma}
 \left[1-e^{-x_j}\sum_{\ell=0}^j\frac{x_j^\ell}{\ell!}\right],
 \qquad x_j=\frac{\rho(\gamma-j/2)}v.
 \qquad\text{(9)}
\]
If instead \(d/\sqrt{aL}\to\infty\) and \(\alpha(a)\) is bounded away from one, then
\[
 \lim_{a\downarrow0}
 \frac{d^2T_a(\alpha(a);q_a)}{\log(1/\alpha(a))}
 =\frac1A.
 \qquad\text{(10)}
\]

**Proof of the upper bound in (8).** Use one likelihood factor per round, with values
\[
 1+d/p,\quad 1-d/s_0,\quad
 1+d(1/p+1/s_0)/a,\quad 1,\quad 1
\]
in order for reported positive, reported negative, audited positive, audited negative, and still hidden. In any null law the first two probabilities are bounded by \(r_1\le p-h_1\) and \(r_0\ge s_0+h_1\). Their contributions to the conditional factor mean minus one are at most \(-d(1/p+1/s_0)h_1\). The audited-positive factor contributes exactly the opposite amount. The product is therefore a nonnegative supermartingale. Stop when it reaches \(1/\alpha\). Under the alternative, finite mean and power one follow from the drift and tail bound below.

Let \(X_n\) be the sum of the report log factors, \(A_n\) the number of audited positives, and \(\ell_a=\log[1+d(1/p+1/s_0)/a]\). In each alternative law, the report probabilities satisfy \(r_1\ge p+d+(\rho-h_1)\) and \(r_0\le s_0-d\). The conditional mean of a report log increment is thus at least
\[
 J(d)+\log(1+d/p)(\rho-h_1).
 \qquad\text{(11)}
\]
Write \(M_n'\) for the report log sum minus its predictable mean. Its martingale differences are bounded in absolute value by a constant times \(d\). For each fixed \(t>0\), put \(n=\lfloor t/a\rfloor\). Azuma gives \(M_n'=o_P(L)\) uniformly over alternative processes, since \(nd^2=O(L)\). For example one may use a deterministic error window \(L^{3/4}\) whose bad probability tends to zero. On the surviving paths in this good event, \(X_n+\ell_a A_n<\log(1/\alpha)\). As \(\ell_a\ge0\) and \(J(d)>0\), (11) then implies
\[
 a\sum_{s\le n}(\rho-h_{1s})\le C_t a L/d=o(1).
 \qquad\text{(12)}
\]

We compare \(A_n\) with an ideal binomial count while preserving all adaptive laws. Enlarge each round by an independent auxiliary randomization. Given the actual audit indicator and its predictable probability \(a h_{1s}\), generate a uniform variable \(U_s\) on \([0,a h_{1s}]\) if the indicator is one and on \([a h_{1s},1]\) otherwise. Null-probability branches can be set arbitrarily. Conditional on the enlarged past, \(U_s\) is uniform on \([0,1]\), and \(\mathbf1_{\{U_s\le a\rho\}}\) forms an iid Bernoulli stream. The preceding auxiliary draws do not feed the policy or reporting mechanism. Conditional on the enlarged past the latter still uses the same original probabilities, because the draws were made from independent randomness based only on that past. The ideal indicator dominates the actual one, and the conditional probability of a difference is \(a(\rho-h_{1s})\). Mask differences on rounds where the cumulative preceding difference hazard exceeds the right-hand bound in (12). The masked cumulative hazard is at most that bound plus \(a\rho\) on every path. In the good survival event no differences were masked. Therefore, uniformly over alternatives, except on a set of probability \(o(1)\), survival implies that the two counts agree through \(n\).

Now \(nJ(d)/L\to vt\) with \(v=Ac^2\), and \(\ell_a/L\to1/2\). The binomial ideal count converges to a Poisson variable of mean \(\rho t\). The survival implication and (11) show, at every \(t>0\) with \(\gamma-vt\notin\{0,1/2,1,\ldots\}\), that
\[
 \limsup_{a\downarrow0}\ \sup_Q Q(a\tau>t)
 \ \le\ \Pr(vt+N_\rho(t)/2<\gamma).
\]
To integrate uniformly, fix \(H\) large enough that \(nJ(d)\ge2\log(1/\alpha)\) for \(n\ge H/a\) and all small \(a\). Survival at such times implies \(M_n'\le-nJ(d)/2\). Azuma bounds this probability by \(\exp(-c_1 n d^2)\) for some fixed \(c_1>0\). These bounds both give finite expectation for the rule and dominate the scaled tails by an integrable exponential on \([H,\infty)\), since \(d^2\) is at least a positive multiple of \(aL\). Integrating the uniform bounds yields the upper bound in (8).

**Proof of the lower bound in (8).** Use the iid \(Q\) with hidden masses \((\rho,0)\) and the iid null at \(p\) with hidden masses \((\sqrt a,\rho-\sqrt a)\). The \(Q\)-report probabilities are \(p+d,s_0-d\); the null counterparts are \(p-\sqrt a,s_0+\sqrt a\). At a fixed time \(n=\lfloor t/a\rfloor\), the count of audited positives under \(Q\) is binomial with parameter \(a\rho\). In its log likelihood relative to the null each audited positive contributes \(\log(\rho/\sqrt a)\sim L/2\). The report increments have mean \(J_*(a)\sim A d^2\), by Taylor expansion about the null's reported probabilities and \(d/\sqrt a\to\infty\). Their variance is \(O(d^2)\). The centered report sum, maximized over all earlier times up to \(n\), is \(o_Q(L)\) by the \(L^2\) maximal inequality. In particular \(J_*(a)\) is eventually positive. The audit count is nondecreasing, so at all times through \(n\) the log likelihood is at most \(nJ_*(a)+A_n\log(\rho/\sqrt a)+o_Q(L)\), with one common remainder. If the leading expression is less than \((\gamma-\eta)L\) for some fixed \(\eta>0\), any alarm through \(n\), outside the remainder event, has likelihood ratio at most \(e^{(\gamma-\eta/2)L}\). Stopped change of measure bounds the \(Q\)-probability of such an alarm by \(e^{(\gamma-\eta/2)L}\alpha(a)=o(1)\), uniformly over rules. Convergence of the binomial count, followed by \(\eta\downarrow0\), gives the matching lower bound on \(Q(a\tau>t)\) at the same nonboundary times. Nonnegative integration, or Fatou's lemma along arbitrary sequences of nearly minimizing rules, gives (8). Integrating each of the finitely many Poisson probabilities over \(0\le t<(\gamma-j/2)/v\) gives (9).

**Proof of (10).** For the upper bound use the two report factors alone, setting all other factors to one. They remain valid under the null, and the alternative log drift is at least \(J(d)\). The positive overshoot is at most \(\log(1+d/p)\). Predictable summation at bounded stopping times and then monotone convergence prove that the cost is at most \((\log(1/\alpha)+\log(1+d/p))/J(d)\).

For the lower bound change the preceding iid null's positive hidden mass to \(a\), keeping total hiding \(\rho\). The full relative entropy per round is the report relative-entropy contribution plus \(a\rho\log(\rho/a)\). The report contribution is asymptotic to \(A d^2\), since \(a=o(d)\). The latter audit term is \(O(aL)=o(d^2)\). With \(D_a\) the total per-round relative entropy, any power-one level-\(\alpha\) alarm satisfies \(D_a\,\mathbb E_Q\tau\ge\log(1/\alpha)\). Indeed, waiting only to \(\tau\wedge n\) makes the expected stopped log likelihood equal to \(D_a\mathbb E_Q(\tau\wedge n)\). Data processing onto the alarm event by \(n\) gives a binary relative-entropy lower bound. As \(n\to\infty\), the alternative alarm probability tends to one and the null probability remains at most \(\alpha\), yielding the inequality. This proves (10). \(\square\)

## 7. Atoms, Gaussian profiles, and local minimax survival

Throughout this section take the logarithmic transition regime of Theorem 3, \(d_a/\sqrt{aL}\to c>0\) and \(H/L\to\gamma>0\), with \(L=\log(1/a)\), \(H=\log(1/\alpha(a))\), and \(v=Ac^2\). Define \(\mathsf T=\inf\{t:vt+N_\rho(t)/2\ge\gamma\}\).

### 7.1. The law of the limiting passage time

For each integer \(0\le j<2\gamma\), let \(t_j=(\gamma-j/2)/v\). Then \(\mathsf T\) has mass \(e^{-\rho t_j}(\rho t_j)^j/j!\) at \(t_j\). At other times \(0< t<\gamma/v\), write \(k=\lceil2(\gamma-vt)\rceil\). Its density is \(\rho e^{-\rho t}(\rho t)^{k-1}/(k-1)!\). Its second moment is
\[
 \mathbb E\mathsf T^2
 =\frac{2}{\rho^2}\sum_{0\le j<2\gamma}(j+1)
 \left[1-e^{-\rho t_j}\sum_{\ell=0}^{j+1}
             \frac{(\rho t_j)^\ell}{\ell!}\right].
 \tag{13}
\]
The survival function is \(\Pr(N_\rho(t)<2(\gamma-vt))\), because the process is increasing. Differentiating its Poisson sum between adjacent \(t_j\) gives the density. Each \(t_j\) drops the \(j\)-th term of that sum and therefore carries exactly the stated mass. There is no mass at zero. Integrating \(2t\) against each of the summands \(\mathbf1_{\{0< t< t_j\}}e^{-\rho t}(\rho t)^j/j!\) gives (13). If \(0<\gamma\le1/2\), this reduces to the law of the minimum of an exponential variable of rate \(\rho\) and \(\gamma/v\).

### 7.2. The law near each positive atom

Let \(Q_*\) be the iid alternative with positive hidden mass \(\rho\) and no hidden negatives, for the current \(a,d_a\). Use \(J=J(d_a)\) and \(\ell_a=\log(1+d_a(1/p+1/s_0)/a)\) as in §6. The product test of that section first alarms when \(X_n+\ell_a A_n\ge H\), where \(A_n\) counts positive audits and \(X_n\) accumulates just the report log factors \(\log(1+d_a/p)\), \(\log(1-d_a/s_0)\). For \(0\le j<2\gamma\), define the exact center
\[
 t_{j,a}=a(H-j\ell_a)/J,\qquad
 n_{j,a}(z)=\left\lfloor(t_{j,a}+z/\sqrt L)/a\right\rfloor ,
 \tag{14}
\]
which is eventually positive for every fixed \(z\in\mathbb R\). Define
\[
 \mathcal S_a(n)
 =\inf_{\tau\text{ level }\alpha(a),\ \text{power one}}
       \sup_{Q\text{ admissible}} Q(\tau>n).
\]

**Theorem 4 (local minimax survival).** For each \(j,z\) as above, with \(N_j\sim\mathrm{Pois}(\rho t_j)\),
\[
 \lim_{a\downarrow0}\mathcal S_a(n_{j,a}(z))
 =\Pr(N_j< j)+\Pr(N_j=j)\Phi\!\left(-\frac{vz}{\sqrt{2v t_j}}\right).
 \tag{15}
\]
The product test attains this limit on the entire admissible alternative class at every such \(j,z\), and its local law under \(Q_*\) has the same limit. The exact centers in (14) matter because the first-order parameter limits impose no rates of convergence on the \(\sqrt L\) scale.

First analyze the product test under \(Q_*\). With \(n(t)=\lfloor t/a\rfloor\), write \(W_a(t)=(X_{n(t)}-n(t)J)/\sqrt L\). On any fixed bounded time interval its centered independent increments converge to \(\sqrt{2v}\) times standard Brownian motion by the triangular-array functional central limit theorem. The increments have size \(O(d_a/\sqrt L)\), and their variances sum to \(2vt+o(1)\) on \([0,t]\). Jointly \(A_{n(t)}\) converges to an independent rate-\(\rho\) Poisson process. To verify independence, test one step of the scaled centered report score and the audit indicator by fixed Fourier arguments \(w,u\). Their joint characteristic function minus the product of marginals is
\[
 (e^{iu}-1)a\rho
 \left[e^{-iwJ/\sqrt L}-\mathbb E e^{iw(\Delta X-J)/\sqrt L}\right].
\]
This follows from mutual exclusivity of a report and an audit. Its magnitude is \(O(a d_a/\sqrt L)=o(a)\). Products over \(O(1/a)\) steps therefore have the same factorized limit. Disjoint blocks have independent increments. Marginal tightness gives joint tightness in the product of the two path spaces, and the Brownian component has a continuous limit.

Put \(n=n_{j,a}(z)\). The deterministic-plus-count part \(D_k=kJ+\ell_a A_k\) is increasing. For \(a(n-k)\ge L^{-1/4}\) its deficit from \(D_n\) is at least \(J L^{-1/4}/a\), of order \(L^{3/4}\). This exceeds the tight report fluctuations of size \(\sqrt L\). For the remaining \(k\), the continuous Brownian limit gives a vanishing modulus in a window of width \(L^{-1/4}\). Consequently the running score maximum up to \(n\) equals \(X_n+\ell_a A_n+o_{Q_*}(\sqrt L)\). The terminal score minus \(H\), scaled by \(\sqrt L\), is
\[
 vz+o(1)+ W_a(an)+\frac{\ell_a}{\sqrt L}(A_n-j).
 \tag{16}
\]
Here \(a n\to t_j\) and \(\ell_a/L\to1/2\). Counts below \(j\) and above \(j\) force the limiting sign in opposite directions. The \(j\)-count branch has the Brownian limit with variance \(2v t_j\) independently of that count. There is no atom at the centered score threshold in that branch. Thus the terminal and running-max survival probabilities give (15) for the product test under \(Q_*\).

For a bound on **all** valid rules, take an iid null with hidden positive mass \(h=\sqrt a/L\) and hidden negative mass \(\rho-h\) at true probability \(p\). It is admissible for small \(a\) and dominates \(Q_*\) in absolute continuity on finite histories. Let \(\Lambda_k\) be the log likelihood of \(Q_*\) relative to this null. On \(Q_*\)-paths the report step corrections to \(X_k\) are \(-\log(1-h/p)\) and \(-\log(1+h/s_0)\). Their conditional mean under \(Q_*\) is \(O(d_a h+h^2)\) because the baseline linear terms cancel, and their variance is \(O(h^2)\). Summed to \(n=O(1/a)\) the deterministic mean is \(o(\sqrt L)\) and the centered maximum is \(O_P(h/\sqrt a)=o(\sqrt L)\). The audit correction per positive is \(\log(\rho/h)-\ell_a=O(\log L)\) and the count is \(O_P(1)\). Hence uniformly over \(k\le n\),
\[
 \max_{k\le n}|\Lambda_k-(X_k+\ell_a A_k)|=o_{Q_*}(\sqrt L).
 \tag{17}
\]
For any fixed \(\varepsilon>0\) and any legitimate rule, its probability of alarming through \(n\) on \(\{\max_{k\le n}\Lambda_k< H-\varepsilon\sqrt L\}\) is at most \(e^{-\varepsilon\sqrt L}\). Indeed enlarge to the event with the same constraint at the particular alarm time and change measure at each of its disjoint finite values, including zero. The new null probability is at most \(\alpha(a)=e^{-H}\). By (16)–(17) and the maximum approximation, all counts below \(j\) and the normal part below the shifted threshold at count \(j\) give a uniform lower bound on survival. Letting \(\varepsilon\downarrow0\) gives the right side of (15) as a lower bound.

For the uniform upper bound, over any adaptive alternative the report-positive probability satisfies \(r_1\ge p+d_a+(\rho-h_1)\), and \(r_0\le s_0-d_a\) for report negatives. Couple its record round by round to an iid \(Q_*\) record. First use their common mass \(a h_1\) for matched positive audits. On the remaining mass, normalize and couple the negative, zero, and positive report-score increments by their ordered quantiles. Removing equal zero-score mass preserves both tail inequalities, so the actual report increment is always at least the ideal one. Refine each zero score to its actual observation categories using their residual probabilities. Actual positive audits are matched and the predictable probability of an additional ideal positive audit is \(a(\rho-h_1)\). The ideal conditional law is the same at each step regardless of the enlarged history, hence iid. The auxiliary random draws do not change the actual predictable transition probabilities.

Along an actual path that survives through \(n\), the nonnegative audit score and the drift bound in (11) give control of the summed hazard. To spell this out, the report martingale at time \(n\) exceeds \(L^{3/4}\) in absolute value with probability \(o(1)\), uniformly, since its variance is \(O(n d_a^2)=O(L)\). On the complementary survival paths,
\[
 a\textstyle\sum_{s\le n}(\rho-h_{1s})
 \le b_a:=a(H+L^{3/4})/\log(1+d_a/p)=o(1).
\]
Count mismatches only until the preceding cumulative hazard exceeds \(b_a\). Their total counted predictable probability is at most \(b_a+a\rho\) pathwise, so no counted mismatch occurs except on an event of probability \(o(1)\). On the good survival paths every mismatch would be counted, and otherwise actual and ideal audit counts agree and the actual terminal score dominates the ideal one. Thus
\[
 \sup_Q Q(\tau_{\rm product}>n)
 \le Q_*(X_n+\ell_a A_n< H)+o(1).
\]
Applying (16) completes the proof of (15). This is a pointwise survival law at all indicated windows.

For \(p=s_0=\rho=1/3\), \(c=1/\sqrt3\) and \(\gamma=1\), we have \(v=1\). At \(z=0\), the two atom-window survival limits for \(j=0,1\) are \(e^{-1/3}/2\) and \(13e^{-1/6}/12\). For \(j=0\) and \(z=-1,0,1\), the values are \(e^{-1/3}\Phi(1/\sqrt2)\), \(e^{-1/3}/2\) and \(e^{-1/3}\Phi(-1/\sqrt2)\), respectively.

### 7.3. First-order rigidity of expected-optimal procedures

Let \(\widehat\tau_a\) be any legitimate family with \(a\sup_Q E_Q\widehat\tau_a\to E\mathsf T\). Under the same iid \(Q_*\), the laws of \(a\widehat\tau_a\) converge in \(1\)-Wasserstein distance to the law of \(\mathsf T\). The uniform tail lower bound from the proof of (8) applies to every such rule at all continuity points of the limiting law. Bounded means give tightness. Any weak subsequential limit is stochastically at least \(\mathsf T\) by the tail bound, first at common continuity points and then by right continuity. Nonnegative lower semicontinuity of the mean gives the reverse mean inequality, so equal means force identical laws. The same mean bounds and Fatou give convergence of first moments, hence \(1\)-Wasserstein convergence. For the specific product rule, the exponential late-time bound in §6 furthermore gives convergence of every fixed positive moment under \(Q_*\). The rigidity result for arbitrary optimal rules concerns first-order scale. Formula (15) identifies the locally minimax survival curves.

## 8. Fixed confidence on the square-root gap scale

Keep \(p,\rho\) fixed with \(s_0=1-p-\rho>0\) and the alternative threshold \(q_a=p+\rho+d_a\) as in §5. This section takes a fixed \(0<\alpha<1\) and \(d_a/\sqrt a\to c\in(0,\infty)\). Write
\[
 I=Ac^2,\qquad
 \kappa=\frac{1+\sqrt{1+4\rho/I}}2,\qquad A=\frac12(1/p+1/s_0).
\]

**Theorem 5 (fixed-confidence stopping cost).** In this regime,
\[
 \lim_{a\downarrow0}aT_a(\alpha;q_a)
 =\frac{1-\alpha^{\,1-1/\kappa}}{\rho}.
 \tag{18}
\]

### 8.1. A finite-sample lower bound by stopping a power of the likelihood ratio

Write \(d=d_a\), \(f_1=1+d/p\), and \(f_0=1-d/s_0\). For \(0< d< s_0\), let \(X_t\) again be the cumulative report-only log score with increments \(\log f_1,\log f_0,0\) for reported positive, reported negative, and all other outcomes, respectively. Take iid laws \(P_*,Q_*\) with the following observable probabilities:
\[
 \begin{array}{c|cc|ccc}
 &\text{reported positive}&\text{reported negative}&\text{audited positive}
 &\text{audited negative}&\text{still hidden}\\ \hline
 P_* &p&s_0&0&a\rho&(1-a)\rho\\
 Q_* &p+d&s_0-d&a\rho&0&(1-a)\rho .
 \end{array}
\]
Their true positive probabilities are \(p\) and \(q_a\), and both initially hide mass \(\rho\). Both are admissible. Let \(S\) be the first audit of either sign. There is a unique \(\kappa_a>1\) satisfying
\[
 p(f_1^{\kappa_a}-1)+s_0(f_0^{\kappa_a}-1)=a\rho.
 \tag{19}
\]
The left side is strictly convex, is zero at exponents 0 and 1, and is strictly increasing to infinity beyond 1. Taylor expansion of the left side at fixed exponent \(k\), divided by \(a\), converges uniformly on each compact \(k\)-interval to \(I k(k-1)\). The linear terms in \(d\) cancel, and \(d^3/a\to0\). Bracketing the root at two fixed exponents around \(\kappa\) proves \(\kappa_a\to\kappa\).

Under \(P_*\) the process \(M_t=\mathbf1_{\{t< S\}}e^{\kappa_a X_t}\) is a nonnegative mean-one martingale by (19). Bounded stopping followed by Fatou gives \(\mathbb E_{P_*}[e^{\kappa_a X_\tau}\mathbf1_{\{\tau< S\}}]\le1\) for any admissible alarm. On \(B=\{\tau< S\}\) the stopped likelihood ratio is \(e^{X_\tau}\), by summing the probability change on the disjoint finite values of \(\tau\), with any time-zero randomization included. Hölder's inequality and the null level give
\[
 Q_*(B)\le
 \big(\mathbb E_{P_*}[e^{\kappa_a X_\tau}\mathbf1_B]\big)^{1/\kappa_a}
 P_*(B)^{1-1/\kappa_a}\le\alpha^{\,1-1/\kappa_a}.
\]
Under \(Q_*\), the audit rate is \(a\rho\) at every round. Predictable summation through \(\tau\) gives \(a\rho\,\mathbb E_{Q_*}\tau\ge Q_*(S\le\tau)\), including the possibility of stopping at zero. Thus for every finite \(a\) with \(0< d< s_0\),
\[
 a T_a(\alpha;q_a)\ge (1-\alpha^{\,1-1/\kappa_a})/\rho.
 \tag{20}
\]

### 8.2. A report boundary and an audit gate

Choose fixed \(0<\alpha_0<\alpha\), \(0<\varepsilon<\alpha-\alpha_0\) and \(H_0>0\). Define \(N=\lfloor H_0/a\rfloor\), \(b=\log(1/\alpha_0)/\kappa_a\), \(w=a^{-2/3}\), and \(D_t=\sum_{s\le t}(R_s-p)\), where \(R_s\) marks a reported positive. The first phase stops at \(\nu=T_b\wedge S\wedge N\) with \(T_b=\inf\{t:X_t\ge b\}\). It alerts at a report crossing or on a positive first audit whose preceding history satisfies \(D_{S-1}\ge-w\). Other exits start a fresh fallback at level \(\varepsilon\), after the observed prefix. The report crossing and an audit cannot happen on the same round. A qualifying event at round \(N\) still triggers its prescribed alarm.

For any conditional null define nonnegative \(u=\rho-h_1-h_0\), \(y=p-\theta\), and \(v'=h_1\). Compared with the mean-one multiplier under \(P_*\), the conditional multiplier of \(M_t\) minus one on an alive path is
\[
 u[a+f_0^{\kappa_a}-1]-(y+v')(f_1^{\kappa_a}-f_0^{\kappa_a}).
\]
The first bracket is eventually nonpositive, because \(f_0^{\kappa_a}-1=-\kappa_a d/s_0+O(d^2)\) and \(d\asymp\sqrt a\). The second term is also nonpositive. Hence \(M_t\) is a nonnegative supermartingale uniformly over the null class, and the probability of a report crossing before the first audit is at most \(e^{-\kappa_a b}=\alpha_0\).

Let \(r_t=\mathbb E[R_t\mid\mathcal F_{t-1}]\) and \(U_t=\sum_{s\le t}(R_s-r_s)\). Doob's maximal inequality and bounded increments give \(\Pr(\max_{t\le N}|U_t|>w)\le4N/w^2=O_{H_0}(a^{1/3})\) on every admissible law. Under the null \(r_t-p\le-h_{1t}\), so on the good event the gate can open only while the previous cumulative hidden-positive mass is at most \(2w\). Count positive audits only on rounds satisfying that predictable condition. Their total conditional probability sum is at most \(a(2w+1)\) on every path. The gated false alarm probability is thus \(O_{H_0}(a^{1/3})\).

For the fallback retain each reported label independently with probability \(a\), and use every audited label. The conditional probabilities for observing a retained positive or negative are \(a\theta\) and \(a(1-\theta)\). A Bernoulli likelihood product with null \(p\) and alternative \(p+\rho\) is a null supermartingale. It stops at the first crossing of \(1/\varepsilon\), giving null level \(\varepsilon\) after any first-phase prefix. The conditional log drift under every alternative is at least \(a D_{\rm KL}(\mathrm{Ber}(p+\rho)\Vert\mathrm{Ber}(p))\), and the log overshoot is bounded by \(\log((p+\rho)/p)\). Bounded stopping and monotone convergence give a uniform conditional expected cost \(C_\varepsilon/a\) and power one. The whole rule has level at most \(\alpha_0+\varepsilon+O_{H_0}(a^{1/3})\le\alpha\) for small \(a\).

### 8.3. Uniform comparison and the exact ideal cost

For an arbitrary adaptive alternative let \(v_t=\rho-h_{1t}\ge h_{0t}\). Its positive report probability is at least \(p+d+v_t\) and its negative report probability is at most \(s_0-d\), so the log report drift is at least \(J(d)+v_t\log f_1\). The value \(J(d)\ge0\) is the relative entropy of the three-category report score under \(Q_*,P_*\). At \(\nu\) the score never exceeds \(b+\log f_1\). By bounded optional summation,
\[
 a \mathbb E\sum_{t\le\nu}v_t
 \le \frac{a(b+\log f_1)}{\log f_1}=O(\sqrt a).
 \tag{21}
\]
The report-positive drift of \(D_t\) is at least \(d\), so its gate fails with probability at most \(O_{H_0}(a^{1/3})\) through \(N\). Use the joint report/audit coupling of §7.2. It preserves the actual and ideal marginal laws, makes actual report increments at least ideal ones, gives ideal-only positive audits of conditional probability \(av_t\), and leaves actual negative audits of conditional probability at most \(av_t\). By (21) the probability of either mismatch through the actual \(\nu\) is \(O(\sqrt a)\). Without mismatch every earlier ideal audit also stops the actual first phase, and each earlier ideal report crossing has an actual score at least as high. Thus \(\nu\le\xi\wedge N\) there, where \(\xi\) denotes the ideal minimum of the report crossing and the first audit. Boundedness by \(N\) gives \(a\mathbb E\nu\le a\mathbb E_{Q_*}(\xi\wedge N)+H_0O(\sqrt a)\). Without mismatch or gate failure, fallback implies no ideal audit through \(N\), so its probability is at most \((1-a\rho)^N+O_{H_0}(a^{1/3}+\sqrt a)\).

Consider \(\xi=T_b\wedge S\) under each ideal iid law. These stopping times are almost surely finite because \(S\) is geometric. The martingale \(M_{t\wedge\xi}\) under \(P_*\) is bounded above by \(e^{\kappa_a(b+\log f_1)}\). On \(B_*=\{T_b< S\}\) the score at the report crossing lies in \([b,b+\log f_1]\). Thus optional stopping and the pre-audit change of measure give
\[
 \begin{split}
 e^{-\kappa_a(b+\log f_1)}&\le P_*(B_*)\le e^{-\kappa_a b},\\
 e^{b}P_*(B_*)&\le Q_*(B_*)\le e^{b+\log f_1}P_*(B_*).
 \end{split}
\]
Hence \(Q_*(B_*)\to\alpha_0^{\,1-1/\kappa}\). At \(\xi\) the total audit count is exactly the indicator of the complement of \(B_*\), so the predictable sum gives \(a\rho\,\mathbb E_{Q_*}\xi=1-Q_*(B_*)\).

Combine the first-phase comparison and the conditional fallback bound. For fixed \(\alpha_0,\varepsilon,H_0\), take \(a\downarrow0\), giving the upper limit \((1-\alpha_0^{1-1/\kappa})/\rho+C_\varepsilon e^{-\rho H_0}\). Let \(H_0\to\infty\), then \(\alpha_0\uparrow\alpha\) with \(\varepsilon<\alpha-\alpha_0\) at each choice. This matches (20) and proves (18). The argument uses only discrete stopped likelihoods and bounded first-phase comparisons.

For \(p=s_0=\rho=1/3\), \(d_a=\sqrt{a/18}\) gives \(I=\rho/2\) and \(\kappa_a=\kappa=2\), as is checked by substitution in (19). At \(\alpha=1/4\), the scaled limit and the finite-\(a\) lower bound both equal \(3/2\). As a function of \(c>0\), the constant in (18) tends to \((1-\alpha)/\rho\) as \(c\downarrow0\), and is asymptotic to \(\log(1/\alpha)/I\) as \(c\to\infty\). The former is the contact constant from Theorems 1 and 2. The latter agrees with the report-information scale at that endpoint.

## 9. Comparison with fixed-query auditing

[2] gives a closely related power frontier for a single frozen cohort. The available source is the complete recovered text of its pinned 54-page ICLR 2027 submission, including Appendices A–T, identified by the public OpenReview note \(\texttt{GbjWLX2uUE}\). The checked note has modification timestamp 2026-10-05 19:59:28 UTC. Its title, ID and full abstract agree with the recovered PDF text. The public academic corpus snapshot and precise extraction are listed below. The comparison below concerns the model, results and appendices specified here in the pinned submission. Other versions are outside the inspected evidence.

In [2, §2], all \(n\) labels have realized before a single prescribed deadline. The selection kernel reads the entire latent vector and commits a full report ledger with exactly \(b_n\) pending positions. Then a query policy chooses up to \(k\) distinct pending identities, without new reports. Its risk conditions refer to the latent order, or in §6 to terminal count tails and cumulative predictable risk. Its performance criterion is a randomized terminal test with worst-case power at size \(\delta\). Theorem 1 and Corollary 1 show a binomial Neyman–Pearson frontier and a truthful one-query effect at contact. Theorem 2 and Appendix P at a root-\(n\) offset combine a single Gaussian report-count statistic with the ROC of a fixed number of noisy queries. Theorems 3–4 compare alternate risk contracts and reliability envelopes under that same deadline and fixed query protocol.

In the present model the observed filtration receives new reports and independent Bernoulli audits on every raw round. The next law may depend on the previously observed history. The audit count is random and interleaved with the report sequence. The false-alarm event is a single event over an unbounded horizon, and every alternative must alarm almost surely. [2, Appendix F.4] pads a committed pending set to a supplied fixed upper bound, and Appendix P.1 pads unused queries to a fixed \(k\). Both preserve the terminal experiment. A bound at one terminal time might bound the chance of an alarm by that time after establishing an experiment comparison, but it supplies no common causal rule satisfying all alarm-time constraints. In particular the single Gaussian input of Theorem 2 cannot identify the running maximum in (15) or the expected cost of the first-audit race in (18). [2, §9] specifies the scope with fixed gap, positive size and query count, and leaves vanishing gap, vanishing size, growing query count and repeated error control open. The same high-level source distinction between native reports and audited outcomes motivates both experiments.

[3, Theorem 4 and §5] use targeted reward recovery to shrink a joint off-policy identification region and policy contrast width under common Markov reward completions. This estimand and its audit allocation differ from a false-alarm-constrained stopping time. [4, Appendix B.4] already uses previously known counts to adjust decision boundaries in finite-population auditing without replacement. Its time variable counts inspected items sampled from a fixed population. [5, §5.3] gives the classical exponential-martingale method for first passage of Brownian motion. The exponential root in (19) is its discrete killed-score counterpart. Theorem 5 also requires a finite-sample lower bound for all rules and a comparison to a single legal rule on the full adaptive family.


### 9.1. Relation of the additions to robust sequential testing

The complete earlier version of this work already contains the symmetric square-root law in Section 8 and the moving-confidence local survival law in Section 7. Those results are retained as the comparison baseline. The new unequal-recovery theorem and the strict finite-coefficient confidence bounds occupy different regimes and are proved in Appendices A and B.

Fauß, Zoubir and Poor [6] establish general minimax sequential-testing characterizations under distributional uncertainty, including adaptive least-favorable conditional models. We do not claim that robust Bellman verification or likelihood-power methods are new. The added content here is the explicit singular recovery-rate phase diagram with uniform validity and cost over the constrained adaptive observation class, and the full optimal continuation structure at every fixed critical confidence coefficient. Appendix E constructs its universal profiles and proves their exact discrete minimax interpretation. Ekström and Wang [7] study sequential testing with a state-dependent random horizon; killed diffusion roots are therefore used as an interpretation, not as a novelty claim. The finite discrete inequalities in Appendix A are needed to prove the stated composite adaptive minimax result. The contribution is assessed relative to the exact assumptions and theorem scopes of these sources.

Ramdas, Ruf, Larsson and Koolen [8, Theorem 18 and Section 6.3] give martingale representations of admissible anytime-valid procedures. Rudloff and Karatzas [9, Sections 2–4] develop convex duality for composite testing. Conditional-risk representation and Fenchel conjugacy are used here as established tools. The additions in Appendices D and E are the model-specific finite-experiment certificates, the global one-sided continuation induction at a singular audit scale, and the matching multistage rule over the full adaptive family. In particular, the recursive profiles and their endpoint laws are derived rather than inferred from a formal limiting control equation.

## 10. Expanded scope and reproducibility

Theorems 1–3 give the critical and neighboring mean stopping-time regimes. Theorem 4 determines the locally minimax survival curve for the moving-confidence transition and proves a first-order law for every expected-optimal family under an iid hard alternative. Theorem 5 gives a different, fixed-confidence constant on the square-root gap scale. Appendix A gives the unequal-recovery observation law, a general discounted-likelihood lower bound, finite adaptive upper certificates, and matching fixed-confidence constants. Appendix B proves strict interior confidence boundaries and the qualitative structure of subsequential minimax profiles at exact contact. Appendix C gives supporting fixed-confidence corollaries and the cost of discarding provenance in a stated feasible domain. Appendix D gives the exact first confidence-corner profile with all-rule finite-experiment lower certificates. Appendix E proves a unique recursive profile for every fixed confidence corner and derives its two endpoint laws. These additions preserve Theorems 1–5. A second-order expansion for the minimax expected stopping time in Theorem 3 remains open. Appendix D supplies a closed formula for the first coefficient corner; Appendix E closes every fixed higher corner by a unique recursive quadrature construction. The order of limits is fixed m and fixed positive finite coefficient followed by the sparse-audit limit; arbitrary joint variation of the coefficient or m is not asserted. The results retain the original fixed-\(a\) information theorem of [1].

The accompanying code checks exact rational foreground bounds and the transition expression (9). The formulas for the limiting variance and the atom examples are independently checkable directly. The binomial-to-Poisson, stopped-likelihood and uniform-error arguments are proved in the text. The exact checker and source records identify their input versions; finite algebra diagnostics for the unequal-recovery observation law are supplied separately. Diagnostics do not replace the written arguments or certify floating-point evaluations as exact inequalities.


## Appendix A. Unequal recovery rates and information in continued nonrecovery

### A.1. Model and notation

Fix `p>0`, `rho>0`, `p+rho<1`, and positive known constants `nu1,nu0`. Set

\[
 s=1-p-\rho,\qquad \lambda_P=\rho\nu_0,\qquad
 \lambda_Q=\rho\nu_1,\qquad \kappa=\nu_0-\nu_1.
\]

For `0< a<1/max(nu0,nu1)`, the five observation probabilities are

\[
 (\theta-h_1,\ 1-\theta-h_0,\ a\nu_1h_1,\ a\nu_0h_0,
       (1-a\nu_1)h_1+(1-a\nu_0)h_0).
 \tag{AR1.1}
\]

As before, `0<=h1<=theta`, `0<=h0<=1-theta`, and `h1+h0<=rho`. Under the null `theta<=p`; under the alternative `theta>=q=p+rho+d`, with `p< q<1`. Conditional parameters may adapt to all the observed history and prior procedural coins, but not the current recovery-channel randomization. The rates `nu1,nu0` are fixed channel parameters, not chosen by the reporter. Write `T_a^(nu)(alpha;q)` for the same infimum of worst expected raw-round cost among all level-alpha power-one stopping rules. Randomized time-zero decisions remain allowed.

### A.2. Main fixed-confidence phase diagram

Define

\[
 A=\frac12\left(\frac1p+\frac1s\right).
\]

For `v>=0`, put

\[
 \vartheta(v)=
 \frac{2\lambda_Q}
 {v+\lambda_P+\lambda_Q+
 \sqrt{(v+\lambda_P+\lambda_Q)^2-4\lambda_P\lambda_Q}}.
 \tag{AR2.1}
\]

This expression is well-defined, including `v=0`, and

\[
 \vartheta(0)=\min\{1,\lambda_Q/\lambda_P\}.
 \tag{AR2.2}
\]

#### Theorem 1: positive square-root gaps

For fixed `alpha in (0,1)` and any positive sequence with
`d_a/sqrt(a)->c in (0,infinity)`,

\[
 \boxed{\displaystyle
 aT_a^{(\nu)}(\alpha;p+\rho+d_a)
 \longrightarrow
 \frac{1-\alpha^{\vartheta(Ac^2)}}{\lambda_Q}.}
 \tag{AR2.3}
\]

The upper bound holds uniformly over every adaptive alternative in (AR1.1); the lower bound holds against every stopping rule. Unequal recovery rates change both the exponent and the waiting-time denominator. They cannot in general be absorbed into a single redefinition of the symmetric audit rate.

#### Theorem 2: contact and all vanishing negative gaps

For fixed `alpha in (0,1)`, either of the following assumptions implies

\[
 \boxed{\displaystyle
 aT_a^{(\nu)}(\alpha;p+\rho+d_a)
 \longrightarrow
 \frac{1-\alpha^{\min(1,\nu_1/\nu_0)}}{\rho\nu_1}:}
 \tag{AR2.4}
\]

* `d_a>=0` and `d_a=o(sqrt(a))`, including `d_a=0`;
* `d_a<=0` and `d_a->0`, at an arbitrary rate.

The assertions combine along mixed-sign sequences whenever their positive subsequence is `o(sqrt(a))` and their negative subsequence tends to zero. In particular a limit `d_a/sqrt(a)->c<=0` gives the constant in (AR2.4). No conclusion is made here for a nonvanishing negative gap.

#### The new phase

If `nu0>nu1`, an uninformative reported-label stream at contact still permits

\[
 \frac{1-\alpha^{\nu_1/\nu_0}}{\rho\nu_1}
     <\frac{1-\alpha}{\rho\nu_1}.
 \tag{AR2.5}
\]

The additional evidence is the continued absence of an audit: the null-side hidden negatives would be recovered faster. If `nu0<=nu1`, that absence cannot improve the fixed-confidence constant; time-zero randomization together with a vanishing-level one-positive-audit rule reaches `(1-alpha)/(rho nu1)`. Thus changing the direction of recovery asymmetry creates a genuine phase boundary even at zero report-information rate.

For example, with `p=1/5`, `rho=3/10`, `nu1=1`, `nu0=2`, and `alpha=1/20`, the contact constant is `(1-sqrt(1/20))/(3/10)`, about `2.58797734`, rather than the one-positive-audit randomized constant `19/6`, about `3.16666667`. These are exact expressions; the displayed decimals are only evaluations.

As `v->infinity`, `vartheta(v)~lambda_Q/v`, so the constant in (AR2.3) is asymptotic to `log(1/alpha)/v`. For equal rates, (AR2.1) reduces to the symmetric square-root transition after replacing the audit rate by `a nu1`.

### A.3. A general discounted-likelihood lower bound

The following lemma is useful beyond this particular channel.

#### Lemma 3: unequal killing rates

Let `P_i,Q_i>0` be the subprobabilities of common nonabsorbing observations in two iid experiments, with total masses `zP,zQ` in `(0,1)`. Call the first remaining observation an artificial killing time for this comparison. No actual absorption of the experiment or restriction on what a proposed test does thereafter is imposed. Let

\[
 f_i=Q_i/P_i.
\]

If some `r>1` satisfies

\[
 \sum_iP_i f_i^r=1,
 \tag{AR3.1}
\]

then every rule whose null probability of alarm is at most `alpha` has alternative mean cost at least

\[
 \frac{1-\alpha^{(r-1)/r}}{1-z_Q}.
 \tag{AR3.2}
\]

If instead every `f_i<=1`, the bound is `(1-alpha)/(1-zQ)`.

**Proof.** Generate an infinite hypothetical sequence of nonabsorbing observations with conditional laws `barP_i=P_i/zP` or `barQ_i=Q_i/zQ`, and generate the first absorbing time independently, geometric with success probability `1-zP` or `1-zQ`. Feed the hypothetical sequence and the original independent procedural coins to the rule and call the resulting stopping time `T`. The actual rule agrees with it before the first absorbing observation. Hence

\[
 E_{\bar P}[z_P^T;T<\infty]\le\alpha,
\]

while the alternative mean cost is at least

\[
 \frac{1-E_{\bar Q}[z_Q^T;T<\infty]}{1-z_Q}.
\]

Let `L_n=product_(j<=n) f_(Xj)` be the ratio of unnormalized nonabsorbing path probabilities. The *conditional* likelihood ratio is `(zP/zQ)^n L_n`, so, after summing over the disjoint events `T=n`,

\[
 E_{\bar Q}[z_Q^T;T<\infty]
   =E_{\bar P}[z_P^T L_T;T<\infty].
 \tag{AR3.3}
\]

This is the cancellation needed when killing rates differ. Condition (AR3.1) makes `zP^n L_n^r` a mean-one nonnegative martingale under `barP`. Optional sampling, Fatou and Hölder give

\[
 E_{\bar P}[z_P^T L_T;T<\infty]
 \le \left(E_{\bar P}[z_P^T;T<\infty]\right)^{(r-1)/r}
       \left(E_{\bar P}[z_P^TL_T^r;T<\infty]\right)^{1/r}
 \le\alpha^{(r-1)/r}.
\]

If `f_i<=1`, simply use `L_T<=1` in (AR3.3). Both arguments allow `T=0` and `T=infinity`. This proves the lemma. No composite validity, iid reduction for upper bounds, or optimal-stopping convergence is presumed. \(\square\)

#### A.3.1. Application for nonnegative gaps

For `d>=0`, use the admissible iid pair

\[
 P_0=(p,s,0,a\nu_0\rho,(1-a\nu_0)\rho),
\]
\[
 Q_0=(p+d,s-d,a\nu_1\rho,0,(1-a\nu_1)\rho).
 \tag{AR3.4}
\]

The three nonabsorbing ratios are

\[
 f_+=1+d/p,\quad f_-=1-d/s,\quad
 g=\frac{1-a\nu_1}{1-a\nu_0}.
\]

For `d>0` there is a unique `r>1` satisfying

\[
 \Phi_{a,d}(r):=p f_+^r+s f_-^r+\rho(1-a\nu_0)g^r=1.
 \tag{AR3.5}
\]

Indeed `Phi(1)=1-a lambdaQ<1`, strict convexity holds, and `f_+>1` forces divergence to infinity. Lemma 3 gives the exact finite bound

\[
 a\lambda_Q T_a^{(\nu)}(\alpha;q)
       \ge1-\alpha^{(r-1)/r}.
 \tag{AR3.6}
\]

When `d=0` and `nu0>nu1`, the root still exists and is explicit:

\[
 \frac{r-1}{r}
   =\frac{-\log(1-a\nu_1)}{-\log(1-a\nu_0)}.
 \tag{AR3.7}
\]

When `d=0` and `nu0<=nu1`, all three ratios are at most one and Lemma 3 gives the exact bound `a lambdaQ T >= 1-alpha`.

#### A.3.2. Application for negative gaps

Write `d=-D<0`. For all sufficiently small `D`, take the alternative with `theta=p+rho-D`, `h1=rho`, `h0=0`, and the null with `theta=p`, `h1=D`, `h0=rho-D`. Their report probabilities agree exactly, namely `(p-D,s+D)`. Both are admissible for `D<=min(p,rho)`; since `D->0`, this is no extra asymptotic restriction.

Set

\[
 \nu_P(D)=\nu_0+(\nu_1-\nu_0)D/\rho.
\]

The nonabsorbing hidden masses are `rho(1-a nuP(D))` under the null and `rho(1-a nu1)` under the alternative. The null now has some positive audits, but Lemma 3 uses only its probability of alarm **before the first audit**; its bound remains valid. If `nu0>nu1`, then `nuP(D)>nu1` for `D< rho`, and the root exponent is

\[
 \zeta_a(D)=
 \frac{-\log(1-a\nu_1)}{-\log(1-a\nu_P(D))}
       \longrightarrow \frac{\nu_1}{\nu_0}.
 \tag{AR3.8}
\]

If `nu0<=nu1`, all nonabsorbing ratios are at most one, giving `a lambdaQ T >=1-alpha`. This proves the requisite lower bounds on the entire vanishing negative side.

### A.4. Finite adaptive upper certificate with an artificial report tilt

The upper construction uses a positive tuning parameter `t in (0,s)`, which may differ from the actual report gap `d`. Define

\[
 f_+=1+t/p,\quad f_-=1-t/s,\quad
 g=\frac{1-a\nu_1}{1-a\nu_0}.
\]

Let `r>1` be the unique root of `Phi_(a,t)(r)=1`, put `k=r-1`, and define, for `j>0`,

\[
 D_j=f_+^j-f_-^j,\qquad G_j=D_j-a\kappa g^j,
\]

\[
 E_r=(1-a\nu_0)g^r-f_-^r,
 \qquad F_k=f_+^k-(1-a\nu_1)g^k.
 \tag{AR4.1}
\]

Assume `Gr>0`, `Er>=0`, `Gk>0`, `Fk>0`. Choose `0< beta< alpha`, let `alpha_f=alpha-beta`, and put

\[
 \eta=\max\left\{
 \frac{a\nu_1}{G_r},
 \left(\frac{a\nu_1}{F_k}\right)^{r/k},
 \left(\frac{a(\nu_1-\nu_0)_+}{G_k}\right)^{r/k}
 \right\}.
 \tag{AR4.2}
\]

The third entry is zero when `nu1<=nu0`. Require `0< eta< alpha_f`, and define

\[
 b=\frac{\log(1/\alpha_f)}r,
 \qquad \ell=b+\frac{\log\eta}r<0,
 \qquad u_+=\max\{\log f_+,\log g,0\},
\]

\[
 \xi=\frac{(t-d)_+D_k}{a\lambda_Q}<1,
 \qquad
 H=\frac{e^{k u_+}-\alpha_f^{k/r}}{\lambda_Q(1-\xi)}.
 \tag{AR4.3}
\]

The foreground score adds `log f_+` or `log f_-` on a reported label, and **adds `log g` on a still-hidden observation**. That third increment is the silent evidence. On any audit the score increment is zero. While `ell< X< b`, reject on an audited positive or an upper crossing; abort the foreground on an audited negative or a lower crossing. After an abort run the fallback below.

#### A.4.1. Null control

For `delta=p-theta>=0` and `m=rho-h1-h0>=0`, the non-audit coefficient of `V(X)=exp(r(X-b))` is exactly

\[
 C_r=1-\delta D_r-h_1G_r-mE_r.
 \tag{AR4.4}
\]

Use terminal value one on an audited-positive rejection, zero on an abort, and the untruncated value `V>=1` on an upper crossing. The positive-audit contribution is `a nu1 h1`. Since every live state satisfies `V>=eta>=a nu1/Gr`,

\[
 E[V_{n+1}\mid\mathcal F_n]
 \le V_n C_r+a\nu_1 h_1\le V_n.
\]

Nonnegative optional sampling gives foreground level at most `alpha_f` under every adaptive null.

#### A.4.2. Foreground expected cost

For `delta=theta-q>=0`, `m=rho-h1-h0>=0`, and `W(X)=exp(k(X-b))`, the non-audit coefficient is exactly

\[
 C_k=1+(d-t)D_k+\delta D_k+h_0G_k+mF_k.
 \tag{AR4.5}
\]

The term `(d-t)Dk` records the genuine mismatch between the artificial tilt and the actual alternative. It must not be omitted when `t!=d`.

Let `U=(1-W)/(a lambdaQ)`, keep this formula at non-audit boundary crossings, and use terminal zero for either audit. The total audit probability is

\[
 a(\nu_1h_1+\nu_0h_0)=a\lambda_Q-a\nu_1m+a\kappa h_0.
\]

Consequently, at every live state,

\[
 \begin{split}
 U-E[U_{n+1}\mid\mathcal F_n]
 =1+\frac{W(d-t)D_k+W\delta D_k
       +h_0(WG_k+a\kappa)+m(WF_k-a\nu_1)}{a\lambda_Q}.
 \end{split}
 \tag{AR4.6}
\]

The cutoff (AR4.2) makes the `h0` and `m` terms nonnegative. Since `W<=1` before termination, (AR4.6) is at least `1-xi`. The upper overshoot of `X` is at most `u_+`, so every terminal or live `U` is at least `-(exp(k u_+)-1)/(a lambdaQ)`. Summing through the bounded stopping time `S wedge n` and taking monotone limits gives

\[
 \sup_Q E_Q S\le H/a<\infty.
 \tag{AR4.7}
\]

This handles arbitrary total hiding rates and both signs of recovery-rate asymmetry.

#### A.4.3. Lower-boundary aborts

Put

\[
 D_{-1}=f_+^{-1}-f_-^{-1}<0,
\]
\[
 G_{-1}=D_{-1}-a\kappa g^{-1},\qquad
 F_{-1}=f_+^{-1}-(1-a\nu_1)g^{-1}
             =f_+^{-1}-(1-a\nu_0).
\]

Assume

\[
 G_{-1}\le0,\qquad F_{-1}\le0,\qquad
 (d-t)D_{-1}\le a\lambda_P.
 \tag{AR4.8}
\]

Use `exp(-X)` while no audit has occurred, and set it to zero at either audit; stop and freeze it at a report/hidden boundary crossing. Its conditional non-audit multiplier under an alternative is

\[
 1-a\lambda_P+(d-t)D_{-1}
       +\delta D_{-1}+h_0G_{-1}+mF_{-1}\le1.
 \tag{AR4.9}
\]

The killing convention is essential in general: without killing, the baseline multiplier can exceed one when `nu1>nu0`. Under (AR4.8) the stopped process is a nonnegative supermartingale, so

\[
 \sup_Q Q(\text{lower-boundary abort})\le e^\ell.
 \tag{AR4.10}
\]

#### A.4.4. Negative-audit aborts

Define

\[
 D_{\log}=\log f_+-\log f_-,
 \quad G_{\log}=D_{\log}-a\kappa\log g,
 \quad F_{\log}=\log f_+-(1-a\nu_1)\log g,
\]

\[
 \mu_0=(p+d)\log f_++(s-d)\log f_-
                     +\rho(1-a\nu_1)\log g.
 \tag{AR4.11}
\]

Assume `Glog>0` and `Flog>=0`. The score's conditional mean satisfies the exact identity

\[
 \mu=\mu_0+\delta D_{\log}+h_0G_{\log}+mF_{\log}
       \ge\mu_0+h_0G_{\log}.
 \tag{AR4.12}
\]

The baseline `mu0` may be negative; it cannot be silently discarded. Since increments are bounded for each finite experiment and (AR4.7) proves `E S< infinity`, predictable summation at `S` is valid. Every path has `X_S<=b+u_+`. Therefore

\[
 a\nu_0 E_Q\sum_{j\le S}h_{0j}
 \le \frac{a\nu_0}{G_{\log}}
        \left(b+u_++(-\mu_0)_+H/a\right)=:B_-.
 \tag{AR4.13}
\]

The left side is the probability of a negative-audit abort. Define

\[
 B=\min\{1,e^\ell+B_-\}.
 \tag{AR4.14}
\]

#### A.4.5. Fallback and the finite certificate

Let `nu_* = min(nu0,nu1)`. Retain each recovered positive independently with probability `nu_*/nu1`, each recovered negative with probability `nu_*/nu0`, and each originally reported label with probability `a nu_*`. A true label is retained with the same conditional probability `a nu_*` regardless of its value or initial reporting decision. Bernoulli likelihood factors `q/p` and `(1-q)/(1-p)` therefore give a conditional-valid level-beta fallback with mean at most

\[
 \frac{F_\beta}{a\nu_*},\qquad
 F_\beta=\frac{\log(1/\beta)+\log(q/p)}{d_{\rm Ber}(q\Vert p)}.
 \tag{AR4.15}
\]

The rule is power one under every adaptive alternative. Its total null rejection probability is at most `alpha_f+beta=alpha`, and the finite bound is

\[
 \boxed{\displaystyle
 aT_a^{(\nu)}(\alpha;q)
 \le H+(F_\beta/\nu_*)B.}
 \tag{AR4.16}
\]

All conditions (AR4.1)--(AR4.3), (AR4.8), and (AR4.11) are explicit scalar checks. The following asymptotic proofs verify them rather than treating them as additional model assumptions.

### A.5. Proof of the positive square-root transition

Take `t=d_a` and suppose `d_a/sqrt(a)->c>0`. For every bounded positive `z`,

\[
 \Phi_{a,d_a}(z)-1
 =a\{v z(z-1)+(z-1)\lambda_P-z\lambda_Q\}+o(a),
 \quad v=Ac^2.
 \tag{AR5.1}
\]

The report expansion contributes `A z(z-1)d_a^2`; the still-hidden term contributes `a[(z-1)lambdaP-z lambdaQ]`. The polynomial in braces is negative at one and has one root `r_c>1`. Strict convexity and bracketing imply `r_a->r_c`, `k_a->r_c-1>0`, with

\[
 v r_c(r_c-1)+(r_c-1)\lambda_P-r_c\lambda_Q=0.
 \tag{AR5.2}
\]

Writing `vartheta=(r_c-1)/r_c`, equation (AR5.2) becomes

\[
 \lambda_P\vartheta^2-(v+\lambda_P+\lambda_Q)\vartheta
                  +\lambda_Q=0.
\]

The smaller root is (AR2.1).

Since `d_a=Theta(sqrt(a))`,

\[
 G_r,G_k,F_k,E_r,G_{\log},F_{\log}=\Theta(\sqrt a)
\]

with positive leading constants, except that only nonnegativity of `Er` is needed. The `O(a)` changes caused by the unequal rates do not alter these signs. The inverse coefficients in (AR4.8) have negative leading order `sqrt(a)`, and their baseline condition is automatic because `t=d`. Also `xi=0` and

\[
 \eta=\Theta(\sqrt a),\quad
 \mu_0=O(a),\quad H=O(1),\quad B_-=O(\sqrt a),
\]

while `exp(ell)=alpha_f^(-1/r) eta^(1/r)` is bounded by a positive power of `a`. Choose `beta=a`. Then `F_beta=O(log(1/a))` and the fallback term in (AR4.16) vanishes. The overshoot `u_+=O(sqrt(a))` vanishes. Thus (AR4.16) has limiting upper bound `(1-alpha^vartheta)/lambdaQ`, exactly matching (AR3.6). This proves Theorem 1.

The argument is uniform when `alpha,c,nu0,nu1` range over compact subsets of their positive interiors, with `alpha` away from one and `c` away from zero. It does not claim such uniformity at the new zero-information phase boundary.

### A.6. Proof of the silent-evidence contact phase

Assume `nu0>nu1`. First consider either `d_a>=0` with `d_a=o(sqrt(a))`, or arbitrary `d_a<=0` with `d_a->0`. In fact the construction below gives the same upper bound for any `d_a->0`, though it need not be sharp for positive square-root or larger gaps.

Let

\[
 w_a=|d_a|+\sqrt a,
 \qquad t_a=\frac a{\sqrt{w_a}}.
 \tag{AR6.1}
\]

Then `w_a->0`, and

\[
 a=o(t_a),\quad t_a^2=o(a),\quad |d_a|t_a=o(a).
 \tag{AR6.2}
\]

Indeed `t_a/a=1/sqrt(w_a)->infinity`, `t_a^2/a=a/w_a<=sqrt(a)`, and `|d_a|t_a/a<=sqrt(w_a)`. Apply the upper certificate with this positive artificial report tilt.

The root expansion is now

\[
 \Phi_{a,t_a}(z)-1
   =a\{(z-1)\lambda_P-z\lambda_Q\}+o(a)
\]

uniformly for bounded `z`. Since `lambdaP>lambdaQ`, bracketing gives

\[
 r_a\to r_0=\frac{\lambda_P}{\lambda_P-\lambda_Q}>1,
 \qquad \frac{k_a}{r_a}\to\frac{\lambda_Q}{\lambda_P}.
 \tag{AR6.3}
\]

Because `t_a>>a`, all of `Gr,Gk,Fk,Er,Glog,Flog` have their positive order-`t_a` leading terms. Inverse slack coefficients have negative leading order `t_a`. The only nonautomatic inverse-baseline condition follows from

\[
 (d_a-t_a)D_{-1}
    \le O((|d_a|+t_a)t_a)=o(a)< a\lambda_P.
\]

Similarly

\[
 \xi_a=O((|d_a|+t_a)t_a/a)=o(1).
 \tag{AR6.4}
\]

The cutoff satisfies

\[
 \eta_a=\Theta(a/t_a)=\Theta(\sqrt{w_a})\to0.
 \tag{AR6.5}
\]

The other entries in the maximum have the strictly larger power `r/k>1`, so they do not change its order. Also

\[
 \mu_0=a(\lambda_P-\lambda_Q)+o(a)>0
\]

eventually: the report part has order `t_a^2+|d_a|t_a=o(a)`, and the hidden part is `a(lambdaP-lambdaQ)+o(a)`. Hence the negative baseline term in (AR4.13) vanishes, giving

\[
 B_-=O(a/t_a)=O(\sqrt{w_a}),\quad
 e^{\ell_a}=\alpha_f^{-1/r_a}\eta_a^{1/r_a}
                  =O(w_a^{\epsilon})
\]

for some fixed `epsilon>0`. Choose **`beta=w_a`**, for all sufficiently small `a` such that `w_a< alpha`. Then `F_beta=O(log(1/w_a))`, and the fallback contribution vanishes even when a negative gap tends to zero arbitrarily slowly. Using `beta=a` here would leave an unproved product with `log(1/a)`; the slower fallback level is needed.

Finally `u_+=O(t_a+a)->0`, and (AR4.16) gives

\[
 \limsup aT_a^{(\nu)}
 \le\frac{1-\alpha^{\lambda_Q/\lambda_P}}{\lambda_Q}.
\]

For nonnegative `d_a=o(sqrt(a))`, the lower root (AR3.5) converges to `r0`, or is explicit at `d=0`. For negative gaps, (AR3.8) gives the same limiting exponent. The matching lower bounds prove Theorem 2 when `nu0>nu1`.

The artificial report tilt has an essential purpose. At exactly zero gap, setting `t=0` makes the report coefficient difference `Dr` vanish. A null process with a small hidden-positive mass could then produce false positive audits without the old report potential paying for them. A tilt with `a<< t` supplies that payment, while `t^2+|d|t=o(a)` makes its alternative cost vanish. This is an additional robust-testing argument, not a relabelling of the iid deterministic waiting calculation.

### A.7. The nonsilent contact phase

Assume `nu0<=nu1`. For `d_a>=0`, `d_a=o(sqrt(a))`, and `d_a>0`, each fixed `R>1` has

\[
 \Phi_{a,d_a}(R)-1
 =a\{(R-1)\lambda_P-R\lambda_Q\}+o(a)<0.
\]

Thus its root tends to infinity and `(r-1)/r->1`. At `d=0`, Lemma 3 gives the same lower bound directly. Negative gaps use the aligned-report pair in Appendix A, Section 3.2 and again yield `1-alpha`.

For the upper bound, use the one-positive-audit gated foreground established in Sections 3--5 of the original symmetric-rate manuscript. That foreground depends only on originally reported positives and audited positives; it never uses an audited negative. Replacing its audit parameter by `a nu1` therefore preserves every predictable-hazard and drift calculation exactly. On the subcritical side its moving gate uses the actual deficit `D=-d`; on the nonnegative side its drift only improves. Its foreground has a vanishing null level, worst expected cost `(1+o(1))/(a nu1 rho)`, and a fallback probability that makes its logarithmic-level conditional continuation cost negligible.

The only change to its fallback is the equal-retention thinning construction in (AR4.15). Compared with a symmetric audit probability `a nu1`, its conditional mean is inflated by the fixed factor `nu1/min(nu0,nu1)`. The original vanishing fallback estimates remain vanishing after multiplication by this finite constant. Thus a level-`epsilon_a` power-one procedure with `epsilon_a->0` has worst mean `(1+o(1))/(a lambdaQ)`. Alarm independently at zero with probability `(alpha-epsilon_a)/(1-epsilon_a)` and otherwise run that rule. Its exact level is at most `alpha`, and its mean tends after scaling to `(1-alpha)/lambdaQ`. This matches the lower bounds and proves Theorem 2 in the remaining case.

This reuse is confined to an already proved foreground using the same two observable indicators. It does not pretend that negative labels can be recovered at the unavailable faster rate, nor does it infer the silent phase from that foreground.

### A.8. Scope, preservation, and interpretation

The asymmetric extension retains the original conditional cap and the entire adaptive policy class. The new observation law permits label-dependent recovery, and its extra hidden-category likelihood increment creates the contact phase at `nu0=nu1`. The two intensities enter separately in (AR2.1): unequal rates cannot be mimicked by one scalar audit rescaling except on the diagonal `nu0=nu1`.

An iid interpretation is Brownian report evidence plus deterministic silent evidence, killed at unequal null and alternative audit rates. Under the alternative, the no-audit log-likelihood drift is `v+lambdaP-lambdaQ`; its variance rate is `2v`. Under the null its drift is `-v+lambdaP-lambdaQ`. The root equation (AR5.2) is the killed passage equation. At `v=0` and `lambdaP>lambdaQ`, mere continued silence can reach the threshold; at `lambdaP<=lambdaQ`, silence drifts the wrong way or carries no evidence. The finite adaptive certificate, rather than that iid interpretation alone, establishes the minimax theorem.

The assertions do not solve the moving-confidence half-integer internal boundaries, nonvanishing negative gaps, unknown recovery rates, imperfect label correctness, or an adversary allowed to see current recovery randomness. Rates are positive, fixed and known; limits with a recovery rate tending to zero need another analysis. The finite upper certificate is sufficient, not asserted to be exact finite-a minimax equality. 

## Appendix B. Strict interior confidence boundaries and subsequential profiles

Here the recovery rates are equal to one and the gap is exactly zero: \(q=p+\rho\). Write \(s_0=1-p-\rho\) and \(I=1/p+1/s_0\). Consider \(\alpha_a=C a^{m/2}\), with integer \(m\ge1\) and \(0< C<\infty\). This appendix proves strict interior bounds and subsequential profile structure. Its own bounds do not identify a unique exact minimax profile. Appendices D and E subsequently identify the first profile and the complete fixed-m family.

### B.1. Main conclusions

**Theorem CB1 (strict interior at finite critical coefficients).**
Fix \(m\ge1\). For every \(0< C<\infty\),
\[
\boxed{
\frac m\rho
<
\liminf_{a\downarrow0}aT_a(Ca^{m/2})
\le
\limsup_{a\downarrow0}aT_a(Ca^{m/2})
\le U_m(C)
<
\frac{m+1}\rho .
}
\tag{CB1}
\]
The lower and upper strictness are uniform when \(C\) ranges over a fixed compact subinterval of \((0,\infty)\).

Here the explicit upper envelope is
\[
U_m(C)=\inf_{\kappa>0}U_m(C;\kappa),
\tag{CB2}
\]
where
\[
\begin{aligned}
v^2&=\frac{\kappa^2}{I},\\
\beta&=\frac{1+\sqrt{1+8\rho/v^2}}2>1,\\
h&=-\log(C\kappa^m),\\
Z_t&=vB_t-\frac{v^2}2t,\\
S_m&=\text{the \(m\)th event time of a rate-\(\rho\) Poisson process independent of \(B\)},\\
U_m(C;\kappa)
&=\frac{m+1-
\mathbb E\!\left[\min\{1,\exp(\beta(Z_{S_m}-h))\}\right]}{\rho}.
\end{aligned}
\tag{CB3}
\]
Every parameter in this bound is explicit. Evaluation uses a single gamma–Gaussian expectation, or the elementary gamma-difference representation in Appendix B, Section 6.

**Theorem CB2 (endpoint limits and continuous subsequential profiles).**
Define
\[
V_m^-(C)=\liminf_{a\downarrow0}aT_a(Ca^{m/2}),\qquad
V_m^+(C)=\limsup_{a\downarrow0}aT_a(Ca^{m/2}).
\]
Then
\[
\lim_{C\downarrow0}V_m^\pm(C)=\frac{m+1}{\rho},
\qquad
\lim_{C\to\infty}V_m^\pm(C)=\frac m\rho.
\tag{CB4}
\]
For any sequence \(a_n\downarrow0\), a subsequence of the functions
\[
C\longmapsto a_n T_{a_n}(Ca_n^{m/2})
\]
converges locally uniformly on \(0< C<\infty\). Every such limit \(V_m\) is convex, continuous and strictly decreasing, satisfies the strict inequalities in (CB1), and has the two endpoint limits in (CB4).

This is a rigorous interpolation statement without a claim that all subsequential profiles coincide. Appendices D and E identify a unique profile for every fixed m. This appendix by itself provides the stated bounds and subsequential conclusions, independently of that exact construction.

### B.2. The lower edge is unattainable for a finite coefficient

We first prove the strict lower inequality. The argument uses a family of local nulls and does not require uniform integrability of the stopped likelihood ratios.

#### B.2.1. The baseline alternative and an early-stopping lemma

Let \(Q_a\) be the iid admissible alternative whose five category probabilities are
\[
(p,\ s_0,\ a\rho,\ 0,\ (1-a)\rho).
\tag{CB5}
\]
Let \(A_t\) count audited positives and let \(S_j^{(a)}\) be their \(j\)th arrival time under this alternative. Thus
\[
aS_j^{(a)}\ \Rightarrow\ S_j,\qquad
\mathbb E[aS_j^{(a)}]=j/\rho.
\]
The family \(aS_j^{(a)}\) has uniformly bounded moments of every fixed positive integer order.

If \(\alpha_a\le C_+a^{m/2}\) for a fixed finite \(C_+\), then uniformly over level-\(\alpha_a\) procedures,
\[
Q_a\!\left(\tau< S_m^{(a)},\ \tau\le H/a\right)\longrightarrow0
\quad\text{for every fixed }H<\infty.
\tag{CB6}
\]
Indeed, use the iid null with positive hidden mass \(\sqrt a\) and total hidden mass \(\rho\), exactly as in main-text Section 2. Before the \(m\)th audited positive the audit log likelihood contributes at most
\[
\frac{m-1}{2}\log(1/a)+O(1).
\]
On every bounded \(a\)-time horizon the centered report contribution is tight and its mean remains bounded. Choose any \(\varepsilon\in(0,1/2)\). Outside an event of probability \(o(1)\), the stopped likelihood on the event in (CB6) is at most
\(a^{-((m-1)/2+\varepsilon)}\). Stopped change of measure bounds the remaining probability by
\(C_+a^{1/2-\varepsilon}\). This also accommodates alarm time zero and the same independent procedure coins under the two laws.

#### B.2.2. Equality of the lower cost would force stopping at the \(m\)th audit

Suppose, to obtain a contradiction, that there are \(a_n\downarrow0\), levels
\(\alpha_{a_n}\le C_+a_n^{m/2}\), and valid procedures whose worst-case scaled costs tend to \(m/\rho\). Choose \(Q_{a_n}\) as in (CB5), and abbreviate
\[
X_n=a_n\tau_n,\qquad Y_n=a_nS_m^{(a_n)}.
\]
By (CB6), for every fixed time horizon the probability of stopping before the mth audit tends to zero. Truncation against the uniformly integrable family \(Y_n\) therefore gives \(\liminf\mathbb E_{Q_{a_n}}X_n\ge m/\rho\), without assuming a confidence exponent exists. Together with the assumed worst-case upper bound, this implies
\[
\mathbb E_{Q_{a_n}}X_n\longrightarrow m/\rho.
\tag{CB7}
\]
For any fixed \(H>0\),
\[
\mathbb E[(Y_n-X_n)_+]
\le
H Q_{a_n}(\tau_n< S_m^{(a_n)},\,\tau_n\le H/a_n)
+\mathbb E[Y_n\mathbf1_{\{Y_n>H\}}].
\]
The first term tends to zero by (CB6). The second tends uniformly to zero as \(H\to\infty\), by the geometric-sum moment bound. Hence
\[
\mathbb E[(Y_n-X_n)_+]\to0.
\]
Together with (CB7) and \(\mathbb EY_n=m/\rho\), this gives
\[
\mathbb E|X_n-Y_n|\longrightarrow0.
\tag{CB8}
\]

Moreover,
\[
Q_{a_n}(A_{\tau_n}=m)\longrightarrow1.
\tag{CB9}
\]
For \(A_{\tau_n}< m\), use (CB6) and then let \(H\to\infty\).
For \(A_{\tau_n}\ge m+1\), for each \(\delta>0\),
\[
Q_{a_n}(A_{\tau_n}\ge m+1)
\le
Q_{a_n}(|X_n-Y_n|\ge\delta)
+
Q_{a_n}\!\left(a_n(S_{m+1}^{(a_n)}-S_m^{(a_n)})\le\delta\right).
\]
The first term vanishes; the second tends to \(1-e^{-\rho\delta}\). Let \(\delta\downarrow0\).

#### B.2.3. An arbitrarily strong local-null obstruction

Fix an arbitrary \(u>0\). For all sufficiently small \(a\), the iid null \(P_{a,u}\) with success probability \(p\) and hidden masses
\[
(u\sqrt a,\ \rho-u\sqrt a)
\]
is feasible. Its category probabilities are
\[
(p-u\sqrt a,\ s_0+u\sqrt a,\ au\sqrt a,\ a(\rho-u\sqrt a),\ (1-a)\rho).
\]
On a \(Q_a\)-path the log likelihood is
\[
\Lambda_t
=
A_t\log\frac{\rho}{u\sqrt a}
+
R_t^{a,u},
\tag{CB10}
\]
where each report increment of \(R^{a,u}\) is
\[
\log\frac p{p-u\sqrt a}
\quad\text{on a reported positive},\qquad
\log\frac{s_0}{s_0+u\sqrt a}
\quad\text{on a reported negative},
\]
and is zero otherwise.

A Taylor expansion gives its one-step mean
\[
\frac12 u^2I\,a+O(a^{3/2})
\]
and variance
\[
u^2I\,a+O(a^{3/2}).
\]
Its increments are \(O(\sqrt a)\). The report process and audit count therefore satisfy the joint functional convergence
\[
\left(
R_{\lfloor t/a\rfloor}^{a,u},\
A_{\lfloor t/a\rfloor}
\right)
\Rightarrow
\left(
u\sqrt I\,B_t+\frac12u^2It,\
N_\rho(t)
\right),
\tag{CB11}
\]
where the Brownian and Poisson processes are independent.

For completeness, independence follows directly by expanding the joint one-step characteristic function. The reported-label terms give the Gaussian exponent, the audited-positive term gives
\(\rho a(e^{iz}-1)\), and the cross term is \(o(a)\). The bounded report increments give tightness by their second and fourth moment bounds, while the rare iid Bernoulli count gives Poisson tightness. Thus the joint limit is a continuous Gaussian component independent of the Poisson component.

Because the first component has a continuous limit, (CB8), tightness of \(X_n,Y_n\), and (CB11) imply
\[
R_{\tau_n}^{a_n,u}
-
R_{S_m^{(a_n)}}^{a_n,u}
\ \xrightarrow{Q_{a_n}}\ 0,
\]
and consequently, together with (CB9),
\[
\left(R_{\tau_n}^{a_n,u},\,\mathbf1_{\{A_{\tau_n}=m\}}\right)
\Rightarrow
\left(u\sqrt I\,B_{S_m}+\frac12u^2IS_m,\ 1\right).
\tag{CB12}
\]

The level condition and stopped change of measure give
\[
\begin{aligned}
\frac{\alpha_a}{a^{m/2}}
&\ge
\frac{P_{a,u}(\tau<\infty)}{a^{m/2}}\\
&\ge
\left(\frac u\rho\right)^m
\mathbb E_{Q_a}\!\left[
e^{-R_\tau^{a,u}}\mathbf1_{\{A_\tau=m\}}
\right].
\end{aligned}
\tag{CB13}
\]
The second inequality retains only histories containing no audited negative; on those histories (CB10) gives the exact Radon–Nikodym derivative. Summing disjoint finite stopping-time events proves the formula without any optional-stopping integrability assumption.

Apply (CB12) to the bounded continuous truncations of the nonnegative exponential and then increase the truncation. This is the nonnegative Fatou/Portmanteau argument, not an assumption of uniform integrability. It yields
\[
C_+
\ge
\left(\frac u\rho\right)^m
\mathbb E\exp\!\left(
-u\sqrt I\,B_{S_m}-\frac12u^2IS_m
\right)
=
\left(\frac u\rho\right)^m.
\tag{CB14}
\]
The last equality holds because \(S_m\) is independent of \(B\): conditional on any \(S_m=t\), the displayed Brownian exponential has expectation one.

Choosing \(u>\rho C_+^{1/m}\) contradicts (CB14). This proves that no sequence of valid procedures at coefficients bounded above by \(C_+\) can have scaled worst cost tending to \(m/\rho\).

Together with the original non-strict lower bound, this proves the strict lower inequality in (CB1), including uniform strictness on compact coefficient intervals. The argument supplies a positive separation by contradiction; it does not provide a closed formula for that separation.

### B.3. A valid rare-audit e-process

Fix \(\kappa>0\) and sufficiently small \(a\). Use the factors
\[
g_a=
\left(
1+\frac{\kappa\sqrt a}{Ip},\
1-\frac{\kappa\sqrt a}{Is_0},\
1+\frac{\kappa}{\sqrt a},\
1,\
1
\right)
\tag{CB15}
\]
for reported positive, reported negative, audited positive, audited negative and still hidden, respectively. All factors are positive.

Under a null law, write \(h_1\) for the predictable positive hidden mass. The reported probabilities obey
\[
r_+\le p-h_1,\qquad r_-\ge s_0+h_1.
\]
The report contribution to the factor mean minus one is at most
\[
\frac{\kappa\sqrt a}{I}
\left(\frac{p-h_1}{p}-\frac{s_0+h_1}{s_0}\right)
=-\kappa\sqrt a\,h_1.
\]
The audited-positive contribution is exactly \(+\kappa\sqrt a\,h_1\). Thus the product
\[
E_t^{a,\kappa}=\prod_{s\le t}g_a(Y_s)
\]
is a nonnegative supermartingale under every null, with \(E_0=1\). Its crossing rule at height \(1/\zeta\) has false-alarm probability at most \(\zeta\), including arbitrary null adaptation.

For a requested \(\alpha_a=Ca^{m/2}\), allocate
\[
\varepsilon_a=\alpha_a a^{1/4}
\]
to the original \((m+1)\)-audit rule, and allocate
\(\alpha_a-\varepsilon_a\) to this e-process. Run the two rules in parallel and stop at the first alarm. The union bound gives level at most \(\alpha_a\).

The original rule is power one uniformly over alternatives, so the combined rule is also power one. Its cost is finite, independently of whether the e-process alone has power one.

### B.4. Why the e-process improvement is uniform over adaptive alternatives

There is no single-step stochastic dominance of the full factor distribution. In particular, reducing the hidden-positive mass can convert an audited positive into a reported positive, which lowers the factor. The proof handles precisely these downward conversions by a predictable hazard mask.

#### B.4.1. An explicit category coupling

For any alternative law at a given round, write
\[
x_s=\theta_s-q\ge0,\qquad
u_s=\rho-h_{1s}\ge0,\qquad
v_s=h_{0s}\in[0,u_s].
\]
Feasibility implies \(x_s+v_s\le s_0\). Its five category probabilities are
\[
(p+x_s+u_s,\ s_0-x_s-v_s,\ a(\rho-u_s),\
av_s,\ (1-a)(\rho-u_s+v_s)).
\tag{CB16}
\]

Construct an iid baseline record \(Y_s^0\) with probabilities (CB5), independent of earlier coupling randomness. Conditional on the actual past, modify the baseline record as follows, with fresh auxiliary uniforms.

- Of baseline reported-negative probability mass \(s_0\), send mass \(x_s\) to reported positive.
- Send another mass \(v_s\) of that same category to audited negative with fraction \(a\), and to still hidden with fraction \(1-a\).
- Of baseline audited-positive mass \(a\rho\), send mass \(au_s\) to reported positive.
- Of baseline still-hidden mass \((1-a)\rho\), send mass \((1-a)u_s\) to reported positive.
- Leave the remaining categories unchanged.

The resulting conditional distribution is exactly (CB16), so this recursively constructs the desired adaptive alternative. All transitions except
\[
\text{audited positive}\longrightarrow\text{reported positive}
\tag{CB17}
\]
weakly increase the factor in (CB15). Call (CB17) a mismatch. Its predictable probability is \(au_s\).

This coupling is an analysis of observable category laws. It does not allow the actual reporter to observe the current audit coin; the constructed actual law has exactly the prescribed category probabilities and conditional audit mechanism.

#### B.4.2. A surviving foreground path has negligible mismatch hazard

Let \(B_a\) denote the original \((m+1)\)-audit foreground-plus-fallback rule at level \(\varepsilon_a\). Use the original scales
\[
N_a=\lceil K\log(1/a)/a\rceil,\qquad
b_a=c_m\log(1/a)/\sqrt a,
\]
with the constants chosen as in main-text Section 4. The level allocation \(\varepsilon_a=Ca^{m/2+1/4}\) is admissible because
\(m/2+1/4<(m+1)/2\).

Let
\[
D_t=\sum_{s\le t}(R_s-p),\qquad
M_t=\sum_{s\le t}(R_s-r_s),\qquad
G_a=\{\max_{t\le N_a}|M_t|< b_a\}.
\]
The original maximal bound gives \(Q(G_a^c)=\epsilon_a\to0\) uniformly over alternatives, with \(\log(1/a)\epsilon_a\to0\). Also \(ab_a\to0\).

On \(G_a\), the audit gate remains open, since \(r_s-p=x_s+u_s\ge0\). If \(B_a>n\), for \(n\le N_a\), then its report boundary has not been crossed, so \(D_n< b_a\). Consequently
\[
\sum_{s\le n}u_s
\le
\sum_{s\le n}(x_s+u_s)
=D_n-M_n
<2b_a.
\tag{CB18}
\]
Retain a mismatch only on rounds with predictable indicator
\[
J_s=\mathbf1\!\left\{\sum_{j< s}u_j\le2b_a\right\}.
\]
Thus rounds after the preceding cumulative mass exceeds \(2b_a\) are discarded. The total predictable probability of retained mismatches is at most
\[
a(2b_a+\rho),
\tag{CB19}
\]
because \(0\le u_s\le\rho\). The union bound for a predictable count therefore gives probability at most (CB19) of any masked mismatch.

On \(G_a\cap\{B_a>n\}\), inequality (CB18) ensures that no mismatch through \(n\) was discarded by the mask. Thus except on a uniformly vanishing event, survival through \(n\) implies:

1. actual and baseline audited-positive counts agree through \(n\);
2. actual e-products are at least the corresponding baseline e-products at **every** earlier time;
3. the baseline audited-positive count at \(n\) is at most \(m\).

The complete Brownian report noise is retained in this comparison. It is not replaced by its drift.

#### B.4.3. The iid baseline limiting stopping rule

Under the iid baseline, write
\[
\log E_{\lfloor t/a\rfloor}^{a,\kappa}
=
W_a(t)
+
A_{\lfloor t/a\rfloor}
\log(1+\kappa/\sqrt a).
\]
A Taylor expansion of the report contribution gives
\[
(W_a(t),A_{\lfloor t/a\rfloor})
\Rightarrow
(Z_t,N_\rho(t)),\qquad
Z_t=vB_t-v^2t/2,\quad v^2=\kappa^2/I,
\tag{CB20}
\]
with independent Brownian and Poisson components, by the same joint characteristic-function and tightness argument as in (CB11). Also
\[
\log(1+\kappa/\sqrt a)=\frac12\log(1/a)+\log\kappa+o(1).
\]
The logarithmic crossing threshold is
\[
\log\frac1{\alpha_a-\varepsilon_a}
=
\frac m2\log(1/a)-\log C+o(1).
\]
On every bounded \(a\)-time horizon, the Brownian-order report process cannot supply a missing multiple of \(\frac12\log(1/a)\). Thus crossing before the \(m\)th audit has vanishing probability, and the \((m+1)\)st audit forces crossing apart from a vanishing event.

While the count is exactly \(m\), the limiting boundary is \(Z_t\ge h\), with \(h\) in (CB3). The relevant limiting stopping time is therefore
\[
\sigma_{m,\kappa}
=
\min\left\{
S_{m+1},\
\inf\{t\ge S_m:Z_t\ge h\}
\right\}.
\tag{CB21}
\]
Here a boundary already exceeded at \(S_m\) means immediate stopping at \(S_m\).

At a fixed time \(t>0\), split the limiting survival event into three cases. If \(N_\rho(t)< m\), a bounded report fluctuation cannot replace the missing audit, so the limiting rule survives. If \(N_\rho(t)>m\), the next audit forces stopping. If \(N_\rho(t)=m\), survival is equivalent to
\(\max_{S_m\le s\le t}Z_s< h\).
The Poisson process has no jump at a fixed deterministic time, and, conditional on its times with \(N_\rho(t)=m\), one has \(0< S_m< t\). The starting Gaussian value has a continuous density and is independent of subsequent Brownian increments, so this interval maximum has no atom at \(h\). Continuous report paths and alignment of the Poisson jump times therefore give the required survival convergence, without assuming the unrestricted first-passage map is everywhere continuous.

The boundary event has probability zero for every fixed deterministic observation time \(t>0\): conditional on the Poisson times, the Brownian starting value has a continuous distribution, and its subsequent maximum over a nontrivial interval has no atom at the prescribed boundary. Functional convergence therefore gives convergence of the corresponding baseline survival probabilities.

Combining this with (CB18)–(CB19), for the actual combined rule \(\tau_a\),
\[
\limsup_{a\downarrow0}\ \sup_Q Q(a\tau_a>t)
\le
\Pr(\sigma_{m,\kappa}>t)
\quad\text{for every }t>0.
\tag{CB22}
\]

#### B.4.4. Uniformly integrable scaled stopping times

It remains to justify integration uniformly over the adaptive alternative class. This follows from the original foreground rule, rather than an unproved integrability claim for the shortcut.

For \(n\le N_a\), on \(G_a\) and survival of \(B_a\), at most \(m\) audited positives have occurred and
\[
C_n=\sum_{s\le n}h_{1s}\ge\rho n-2b_a.
\]
The original \(z\)-count martingale with \(z=1/2\) implies
\[
\sup_Q Q(B_a>n)
\le
\epsilon_a+2^m\exp[-a(\rho n-2b_a)/2].
\tag{CB23}
\]
The bound holds for the raw process continued beyond any earlier shortcut alarm. Integrating it between \(H/a\) and \(N_a\) gives an upper bound
\[
o(1)+\frac{2^{m+1}}{\rho}e^{-\rho H/2+o(1)}
\]
on the corresponding scaled tail integral. Explicitly,
\[
\limsup_{a\downarrow0}\sup_Q\int_H^{aN_a}Q(aB_a>t)\,dt
\le\frac{2^{m+1}}\rho e^{-\rho H/2}.
\]
First take \(a\downarrow0\), then \(H\to\infty\). On compact coefficient intervals, the threshold \(h\) remains in a compact interval and the conditional Gaussian maximum has a continuous distribution; its distribution function is uniformly continuous there. This also makes the finite-time convergence and subsequent tail argument uniform in those coefficients.

At \(N_a\), the fallback probability is polynomially small by the original (7), while its conditional expected scaled cost is \(O(\log(1/\varepsilon_a))=O(\log(1/a))\). Its total scaled contribution therefore vanishes. Since \(\tau_a\le B_a\), these bounds prove the required uniform integrability.

Integrating (CB22) now yields
\[
\limsup_{a\downarrow0}aT_a(Ca^{m/2})
\le
\mathbb E\sigma_{m,\kappa}.
\tag{CB24}
\]
All bounds remain uniform for \(C\) in a fixed positive finite compact interval.

### B.5. Evaluation and strictness of the upper constant

Condition on \(Z_{S_m}=z\). The waiting time to the next Poisson event is an independent exponential \(E_\rho\), and the post-\(S_m\) Brownian increments are independent of the past. If \(z\ge h\), the additional time in (CB21) is zero.

For \(z< h\), let \(H_{h-z}\) be the hitting time of height \(h-z\) by a fresh copy of \(Z\). The positive root \(\beta\) in (CB3) satisfies
\[
\frac{v^2}{2}\beta(\beta-1)=\rho.
\]
The exponential martingale \(\exp(\beta Z_t-\rho t)\), stopped at \(H_x\wedge t\), gives
\[
\mathbb E e^{-\rho H_x}=e^{-\beta x}.
\tag{CB25}
\]
To see that no optional-stopping tail assumption is hidden here, on \(\{H_x>t\}\),
\(\exp(\beta Z_t-\rho t)\le e^{\beta x-\rho t}\to0\); the boundary contribution is bounded by \(e^{\beta x}\), so the stopped identity passes to the limit.

For any nonnegative possibly infinite \(H\) independent of \(E_\rho\),
\[
\mathbb E\min(E_\rho,H)
=
\frac{1-\mathbb E e^{-\rho H}}{\rho}.
\]
Using (CB25), then averaging over \(z\), proves exactly
\[
\mathbb E\sigma_{m,\kappa}=U_m(C;\kappa).
\]

The variable \(Z_{S_m}\) has a continuous distribution with full support on \(\mathbb R\), since \(S_m>0\) and its conditional distribution is nondegenerate Gaussian. For every finite \(h\), the expectation in (CB3) is strictly between zero and one. Thus
\[
m/\rho< U_m(C;\kappa)<(m+1)/\rho
\]
for every fixed \(C,\kappa>0\). The upper strictness in (CB1) follows by fixing any one \(\kappa\). For \(C\ge C_-\), its saving is at least the strictly positive saving at \(C_-\), which gives the uniform compact-coefficient separation.

The function \(\kappa\mapsto U_m(C;\kappa)\) is continuous. For \(\kappa\downarrow0\), \(h\to+\infty\) and its saving tends to zero. For \(\kappa\to\infty\), on a fixed realization with \(S_m>0\),
\[
Z_{S_m}-h
=
\frac{\kappa}{\sqrt I}B_{S_m}
-\frac{\kappa^2}{2I}S_m+\log C+m\log\kappa
\longrightarrow-\infty,
\]
so its saving again tends to zero by dominated convergence. Hence the infimum in (CB2) is attained at a finite positive \(\kappa\).

No claim is made that this restricted family is minimax optimal.

### B.6. Finite gamma representation and the first transition

Let \(\beta>1\) be as above. The distribution at the gamma time has the representation
\[
Z_{S_m}\overset d=G_+-G_-,
\tag{CB26}
\]
where \(G_+\) and \(G_-\) are independent gamma variables of common integer shape \(m\), with rates \(\beta\) and \(\beta-1\), respectively.

Indeed, for real \(\lambda\) near zero,
\[
\mathbb E e^{\lambda Z_{S_m}}
=
\left[
\frac{\rho}{\rho-\frac{v^2}{2}(\lambda^2-\lambda)}
\right]^m
=
\left[
\frac{\beta(\beta-1)}
{(\beta-\lambda)(\beta-1+\lambda)}
\right]^m,
\]
which is the product of the two gamma moment generating functions. This determines the distribution.

Thus (CB3) reduces to gamma integrals with integer shapes; ordinary finite incomplete-gamma sums suffice. For \(m=1\), put
\[
K_\beta=\frac{\beta(\beta-1)}{2\beta-1}.
\]
The density of \(Z_{S_1}\) is \(K_\beta e^{-\beta z}\) for \(z\ge0\), and
\(K_\beta e^{(\beta-1)z}\) for \(z<0\). The saving
\[
D_1(h,\beta)=\mathbb E\min\{1,e^{\beta(Z_{S_1}-h)}\}
\]
is explicitly
\[
D_1(h,\beta)=
\begin{cases}
K_\beta e^{-\beta h}
\left(h+\dfrac1\beta+\dfrac1{2\beta-1}\right),
&h\ge0,\\[2mm]
1-\dfrac{\beta^2}{(2\beta-1)^2}e^{(\beta-1)h},
&h<0.
\end{cases}
\tag{CB27}
\]
The two expressions agree at zero. The corresponding adaptive-valid upper bound is
\[
U_1(C;\kappa)=\frac{2-D_1(-\log(C\kappa),\beta)}{\rho}.
\tag{CB28}
\]
These formulas are consequences of the proof, not numerical evidence in place of it.

### B.7. Endpoint limits

#### B.7.1. A vanishing critical coefficient forces the next audit

Suppose \(a_n\downarrow0\) and
\[
\alpha_{a_n}/a_n^{m/2}\longrightarrow0.
\]
Then
\[
\liminf_n a_nT_{a_n}(\alpha_{a_n})\ge(m+1)/\rho.
\tag{CB29}
\]
No assumption on the rate at which the coefficient vanishes is needed.

Use \(P_{a,1}\) from Appendix B, Section 2. On
\(\{\tau< S_{m+1}^{(a)},\,\tau\le H/a\}\), the audit count is at most \(m\). For fixed \(K\), apart from the event that the report log likelihood maximum exceeds \(K\), the likelihood ratio is at most a constant times \(a^{-m/2}e^K\). Stopped change of measure bounds the alarm probability there by a constant times
\[
(\alpha_a/a^{m/2})e^K\to0.
\]
The report likelihood maxima are tight on every fixed horizon. Let \(K\to\infty\), then compare the truncated expectations with \(aS_{m+1}^{(a)}\), and finally let \(H\to\infty\). This proves (CB29).

For each fixed \(C>0\), the original \((m+1)\)-audit rule gives
\(V_m^+(C)\le(m+1)/\rho\). If either envelope had a limit below that value as \(C\downarrow0\), choosing \(C_n\downarrow0\) and then sufficiently small \(a_n\) along its defining subsequences would contradict (CB29). This gives the first pair of limits in (CB4).

#### B.7.2. An unbounded fixed coefficient approaches the lower plateau

For each fixed \(\kappa>0\), as \(C\to\infty\), \(h=-\log(C\kappa^m)\to-\infty\). Dominated convergence in (CB3) gives
\[
U_m(C;\kappa)\longrightarrow m/\rho.
\]
The original lower bound gives \(V_m^-(C)\ge m/\rho\) for every fixed \(C\). The upper bound (CB24) therefore proves the second pair of limits in (CB4).

### B.8. Continuous subsequential interpolation

For each \(a\), \(T_a(\alpha)\) is nonincreasing and convex in \(\alpha\). To prove convexity, independently select one of two power-one procedures at time zero, with probabilities \(\lambda\) and \(1-\lambda\). Its level is at most
\(\lambda\alpha_1+(1-\lambda)\alpha_2\); its worst expected cost is at most the same convex combination of the two worst costs. Approximation of each infimum proves convexity. The reporter may see the selected procedural branch: each component guarantee is uniform over the corresponding conditional adaptive law, so the inequality is unchanged.

Consequently
\[
f_a(C)=aT_a(Ca^{m/2})
\]
is convex and nonincreasing wherever \(Ca^{m/2}<1\). On every fixed positive finite compact interval, the original upper construction bounds \(f_a\) uniformly for all small \(a\), and nonnegativity bounds it below. Convexity on a slightly larger interval bounds all interior slopes uniformly. Hence the functions are locally equicontinuous and bounded. A diagonal compactness argument gives a locally uniform convergent subsequence along any \(a_n\downarrow0\).

Any limit \(V_m\) is convex, continuous and nonincreasing. Appendix B, Section 2 gives a uniform strict lower separation on every compact coefficient interval, and Appendix B, Section 5 gives a uniform strict upper separation. The endpoint conclusions follow by the diagonal argument in Appendix B, Section 7.

Finally, such a limit is strictly decreasing. If \(V_m(C_1)=V_m(C_2)\) for some \(C_1< C_2\), convexity forces all later slopes to be at least zero; nonincrease forces them to be at most zero. Thus \(V_m\) would be constant on \([C_1,\infty)\), contradicting
\[
V_m(C_1)>m/\rho,\qquad \lim_{C\to\infty}V_m(C)=m/\rho.
\]
This proves Theorem CB2.

### B.9. Relation of the bounds to the exact profiles

The arguments in this appendix establish an interior confidence layer and a robust quantitative upper family. The exact optimal continuation mechanism is supplied separately in Appendix E. For the bounds proved in this appendix:

- the scalar parameter \(\kappa\) is a restricted e-process family, not an asserted complete class;
- no equality \(V_m(C)=U_m(C)\) has been proved;
- uniqueness does not follow from these bounds alone; it is proved in Appendix E;
- the lower strictness is qualitative, obtained by compactness/contradiction, not a numerically certified gap.

Thus the stationary upper family is not identified with the exact minimax profile. The later exact result uses a different multistage feedback rule and an all-rule dual certificate.

## Appendix C. Uniform fixed-confidence equivalents and provenance costs

### C.1. Notation and inherited statements

Fix \(p,\rho>0\) with \(p+\rho<1\), write \(s=1-p-\rho\), and let
\(q=p+\rho+d\). The full observation retains the five categories of the original manuscript. The audit rate is \(a\), the per-round conditional hiding cap is \(\rho\), and the null and alternative thresholds are \(p,q\). Write \(T_a(\alpha;d)\) for the all-adaptive minimax expected raw-round stopping cost, with null ever-alarm probability at most \(\alpha\) and alternative power one. Put
\[
 A=\tfrac12(1/p+1/s),\quad b_\alpha=\log(1/\alpha),\qquad
 J(d)=(p+d)\log(1+d/p)+(s-d)\log(1-d/s).
\]
For positive \(d\), let \(r_a(d)>1\) solve
\[
 p(1+d/p)^r+s(1-d/s)^r+(1-a)\rho=1,
 \tag{U1}
\]
and put \(\vartheta_a=(r_a-1)/r_a\). The finite-experiment lower certificate is
\[
 T_a(\alpha;d)\ge R_a(\alpha,d)
 :=\frac{1-\alpha^{\vartheta_a}}{a\rho}.\tag{U2}
\]
The original manuscript's Theorems 1–2 already prove \(aT_a\to(1-\alpha)/\rho\) at \(d=0\), for every negative \(d\to0\), and for positive \(d=o(\sqrt a)\). They are retained and credited, rather than counted as new theorems of this continuation.

### C.2. Report-dominated onset at the sharp scale

**Proposition U.1.** If \(d\downarrow0\), \(a\downarrow0\), and \(d/\sqrt a\to\infty\), then, for every fixed \(0<\alpha<1\),
\[
 T_a(\alpha;d)\sim\frac{b_\alpha}{J(d)}
 \sim\frac{b_\alpha}{A d^2}.\tag{U3}
\]
The same conclusion is uniform over \(\alpha\) in a fixed compact subinterval of \((0,1)\).

**Proof.** For the upper bound use report factors \(f_+=1+d/p\), \(f_-=1-d/s\), and factor one on all three other categories. Under a null conditional law, the reported probabilities satisfy \(R_1\le p-h_1\), \(R_0\ge s+h_1\), and therefore the factor mean is at most one. Under any alternative conditional law,
\[
 \mathbb E[\log f(O_t)\mid\mathcal F_{t-1}]
 \ge J(d)>0.
\]
Stop the product at \(1/\alpha\). Its positive log overshoot is at most \(\log f_+\). Predictable summation at the stopped deterministic horizons gives
\[
 \sup_Q\mathbb E_Q\tau\le
 \frac{b_\alpha+\log f_+}{J(d)}.\tag{U4}
\]
In particular the stopping time is finite under every alternative and the rule has power one.

For the lower bound, let \(G(r)\) be the left side of (U1) minus one. Then \(G(1)=-a\rho\), \(G'(1)=J(d)\sim A d^2\), and \(G''(r)=O(d^2)\) uniformly for \(r\) in a fixed neighborhood of one. Convexity bounds the positive root displacement \(k=r_a-1\) from above by \(a\rho/J(d)\), which tends to zero. Taylor expansion at one now yields
\[
 k\sim a\rho/J(d),\qquad
 1-\alpha^{k/(1+k)}\sim b_\alpha k.
\]
Substitution into (U2) matches (U4). The expansions in \(b_\alpha\) are uniform on a compact confidence interval. \(\square\)

This improves the previous report-dominated sufficient condition \(d\gg\sqrt{a\log(1/a)}\) to the exact fixed-confidence onset \(d\gg\sqrt a\). It does not extend the result to arbitrarily vanishing confidence levels.

### C.3. A single equivalent for every path to contact

Define, for \(x>0\),
\[
 \Theta(x)=\frac{\sqrt{1+4\rho/(Ax^2)}-1}
 {\sqrt{1+4\rho/(Ax^2)}+1},\qquad
 H_a(\alpha,d)=\frac{1-\alpha^{\Theta(d/\sqrt a)}}{a\rho}
 \quad(d>0),\tag{U5}
\]
and define \(H_a(\alpha,d)=(1-\alpha)/(a\rho)\) for \(d\le0\).

**Theorem U.2 (uniform complete fixed-confidence crossover).** For every compact interval \(K\subset(0,1)\),
\[
 \lim_{\varepsilon\downarrow0}
 \sup_{\substack{0< a<\varepsilon,\ |d|<\varepsilon,\ \alpha\in K\\
 p< p+\rho+d<1}}
 \left|\frac{T_a(\alpha;d)}{H_a(\alpha,d)}-1\right|=0.\tag{U6}
\]
The supremum ranges over all relative rates of the two small parameters. No convergence of \(d/\sqrt a\) is required.

**Proof.** Suppose (U6) fails. Then there exist a sequence \(a_n\downarrow0\), a sequence \(d_n\to0\), confidence levels \(\alpha_n\in K\), and a fixed positive lower bound on the relative discrepancy. Pass to a subsequence on which \(\alpha_n\to\alpha_0\in K\) and the sign of \(d_n\) is fixed. For nonpositive gaps, the inherited critical and subcritical fixed-confidence theorem applies; monotonicity of \(T_a\) in \(\alpha\), followed by squeezing between \(\alpha_0-\delta\) and \(\alpha_0+\delta\), handles the varying confidence levels. The same argument applies to positive gaps with \(d_n/\sqrt{a_n}\to0\).

For positive gaps pass further to a subsequence on which \(d_n/\sqrt{a_n}\) converges in the compactified half-line \([0,\infty]\). At a finite positive limit \(c\), the finite-experiment upper and lower certificates give
\[
 a_n T_{a_n}(\alpha;d_n)\longrightarrow
 \frac{1-\alpha^{(r_c-1)/r_c}}{\rho},\quad
 r_c=\tfrac12\{1+\sqrt{1+4\rho/(Ac^2)}\}.
\]
The limit equals the positive limit of \(a_n H_{a_n}\); the same confidence squeeze is valid because the limiting function is continuous and strictly positive on \(K\). At limit zero, \(\Theta\to1\), giving the inherited constant. At limit infinity, Proposition U.1 applies, while
\[
 \Theta(d_n/\sqrt{a_n})\sim \frac{a_n\rho}{A d_n^2},\qquad
 H_{a_n}(\alpha_n,d_n)\sim\frac{b_{\alpha_n}}{A d_n^2}.
\]
Every subsequence possibility contradicts the discrepancy bound. \(\square\)

The use of the compactified ratio and the retained negative-gap theorem is essential: the assertion is a two-parameter uniform equivalent, not just a list of pointwise limits. It holds for fixed interior \(p,\rho\); no uniformity as these approach the boundary is asserted.

### C.4. Coarsened records: exact finite bounds and the full crossover ratio

Let \(T_a^{\mathrm{coarse}}(\alpha;d)\) refer to an analyst who sees only the final positive / negative / missing label, with absolutely no source flag, audit log, hidden-status snapshot, timing side channel, or equivalent side record. This is a different statistical experiment. Write
\[
 h_a=(1-a)\rho,\qquad s_a=1-p-h_a,\qquad
 g_a=q-p-h_a=d+a\rho.
\]

**Proposition U.3 (coarsened stopping bounds in the feasible near-contact domain).** Assume additionally \(q\ge\rho\), which holds eventually along every path \(d\to0\) considered here. If \(g_a\le0\), the composite null and alternative observation laws intersect and \(T_a^{\mathrm{coarse}}(\alpha;d)=\infty\) for \(\alpha<1\). If \(g_a>0\), define
\[
 J_a^{\mathrm{coarse}}(g_a)
 =(p+g_a)\log(1+g_a/p)
 +(s_a-g_a)\log(1-g_a/s_a).
\]
Then
\[
 \frac{b_\alpha}{J_a^{\mathrm{coarse}}(g_a)}
 \le T_a^{\mathrm{coarse}}(\alpha;d)
 \le\frac{b_\alpha+\log(1+g_a/p)}{J_a^{\mathrm{coarse}}(g_a)}.\tag{U7}
\]

**Proof.** The coarsened observation probabilities are
\((\theta-(1-a)h_1,1-\theta-(1-a)h_0,(1-a)(h_1+h_0))\).
If \(q-p\le(1-a)\rho\), the two hiding mechanisms \((h_1,h_0)=(0,(q-p)/(1-a))\) under \(p\) and \(((q-p)/(1-a),0)\) under \(q\) produce the same observation law. Their hiding masses are at most \(\rho\le q\) by the added domain assumption, and at most \(\rho<1-p\) by \(p+\rho<1\). Thus both label-availability constraints and the hiding cap hold. The extra domain assumption is necessary for this stated finite-parameter construction; without it, both the intersection claim and the saturated-pair lower bound can fail. An identical iid observed law cannot have both null alarm probability at most \(\alpha<1\) and alternative alarm probability one.

If \(g_a>0\), use the factor vector
\[
 (1+g_a/p,\ 1-g_a/s_a,\ 1).
\]
Its conditional mean under every null is at most one. Indeed, the positive observation probability is at most \(p-(1-a)h_1\), while the negative probability is at least \(s_a+(1-a)h_1\). Under every alternative the positive probability is at least \(p+g_a\), and the negative one is at most \(s_a-g_a\). Thus the conditional log drift is at least \(J_a^{\mathrm{coarse}}(g_a)>0\), proving the upper bound exactly as for (U4).

For the lower bound use the iid pair
\[
 P=(p,s_a,h_a),\qquad Q=(p+g_a,s_a-g_a,h_a).
\]
Both are feasible at the hypothesis endpoints: \(\rho<1-p\) permits all-negative hiding under \(P\), and the added condition \(\rho\le q\) permits all-positive hiding under \(Q\). Their one-round divergence is the displayed \(J_a^{\mathrm{coarse}}\). Stopped likelihood summation and data processing onto the event of alarm by a deterministic horizon, followed by its limit, yield \(J_a^{\mathrm{coarse}}\mathbb E_Q\tau\ge b_\alpha\). This is the standard argument already proved in the original manuscript, now applied at the moving boundary. \(\square\)

The coarsened family geometry and its likelihood argument are inherited from the earlier sparse-audit study. The new operational comparison below uses the sharp full-record constant, not a claim that the coarsened likelihood itself is novel.

**Corollary U.4 (exact operational price of discarding provenance).** Suppose \(a\downarrow0\), \(d\to0\), \(g_a>0\), and \(\alpha\) stays in a compact subinterval of \((0,1)\). Then
\[
 T_a^{\mathrm{coarse}}(\alpha;d)\sim
 \frac{b_\alpha}{A(d+a\rho)^2},\qquad
 \frac{T_a^{\mathrm{coarse}}(\alpha;d)}{T_a(\alpha;d)}
 \sim \frac{b_\alpha}{A(d+a\rho)^2 H_a(\alpha,d)}.\tag{U8}
\]
If \(d/\sqrt a\to c\in(0,\infty)\) and \(\alpha\to\alpha_0\in(0,1)\), set \(v=Ac^2\), \(r=(1+\sqrt{1+4\rho/v})/2\), \(\vartheta=(r-1)/r\). The ratio converges to
\[
 \Pi(c,\alpha_0)=\frac{\rho\log(1/\alpha_0)}{v(1-\alpha_0^\vartheta)}.\tag{U9}
\]
For every finite positive \(c\), this is strictly greater than one. It tends to one as \(c\to\infty\), and diverges as \(c\downarrow0\). At exact contact \(d=0\),
\[
 \frac{T_a^{\mathrm{coarse}}(\alpha;0)}{T_a(\alpha;0)}
 \sim\frac{\log(1/\alpha)}{A\rho(1-\alpha)}\,\frac1a.\tag{U10}
\]

**Proof.** Taylor expansion uniformly for interior \(p,s_a\) gives \(J_a^{\mathrm{coarse}}(g_a)\sim A g_a^2\); the overshoot in (U7) vanishes relative to \(b_\alpha\). Combine with (U6). In (U9), put \(t=\vartheta\log(1/\alpha_0)>0\). Since \(\rho/v=r(r-1)\), the ratio is \(r^2 t/(1-e^{-t})>1\). At infinity \(r\to1\), \(t\to0\), so the ratio tends to one; at zero its denominator remains finite while \(v\to0\). Formula (U10) follows by setting \(g_a=a\rho\) and using the inherited exact critical full-record cost. \(\square\)

### C.5. Mathematical and novelty limits

These corollaries assemble the inherited and refined fixed-confidence contact results under the original conditional-probability adversary. The symmetric square-root curve is the result of Section 8; the corollaries here assemble its neighboring regimes. They do not determine the half-integer moving-confidence constants, allow a reporter to foresee the current audit coin, replace a probability cap by a realized hidden-count cap, or prove a counterpart for noisy labels. The fixed-cohort neighboring submission has now been recovered at its pinned 54-page version; the source comparison is restricted to that version.


## Appendix D. Exact minimax law at the first confidence corner

Throughout this appendix, the recovery rate is equal for the two labels and \(q=p+\rho\). The full adaptive model and all procedural randomization from the main text are retained. Write \(s=1-p-\rho>0\) and \(I=1/p+1/s\). This theorem sharpens the m=1 case of Appendix B; its lower bound is for every valid testing rule.

### D.1. Exact theorem

Write
\[
R_1=e^{1/2}\int_1^\infty e^{-u^2/2}\,du
=\frac{1-\Phi(1)}{\phi(1)}.
\tag{K2}
\]
Define the function \(D:(0,\infty)\to(0,1)\) by
\[
D(t)=
\begin{cases}
\dfrac t2\bigl(1+R_1-\log t\bigr),&0< t\le1,\\[2mm]
1-\dfrac{e^{1/2}}2
\left[e^{-t^2/2}-t\displaystyle\int_t^\infty e^{-u^2/2}\,du\right],
&t\ge1.
\end{cases}
\tag{K3}
\]

**Theorem K (exact first confidence corner).**
If
\[
\frac{\alpha_a}{\sqrt a}\longrightarrow C\in(0,\infty),
\]
then
\[
\boxed{
\lim_{a\downarrow0}aT_a(\alpha_a)
=
\frac{2-D\!\left(C\sqrt{2\rho I}\right)}{\rho}.
}
\tag{K4}
\]
The infimum defining \(T_a\) ranges over every level-\(\alpha_a\), power-one procedure, and its cost remains the supremum over all admissible adaptive alternatives. In particular, (K4) is not a conclusion restricted to an e-process class, a diffusion class, iid alternatives, stationary report boundaries, or a fixed local-null control.

The limit is continuous, strictly decreasing and strictly convex as a function of \(C>0\). It lies strictly between \(1/\rho\) and \(2/\rho\). At
\[
C=\frac1{\sqrt{2\rho I}},
\]
its value is
\[
\frac{3-R_1}{2\rho}.
\tag{K5}
\]
The two pieces of the limiting profile match through their third derivatives at this coefficient. They describe the change from a proportional-capital betting rule to a saturated betting rule.

For the endpoint behavior, put \(z=C\sqrt{\rho I}\). Then
\[
\frac2\rho-\frac{2-D(\sqrt2 z)}{\rho}
=
\frac{z}{\rho\sqrt2}
\left[1+R_1+\log\frac1{\sqrt2 z}\right]
\quad\text{when }z\le1/\sqrt2,
\tag{K6}
\]
whereas
\[
\frac{2-D(\sqrt2 z)}{\rho}-\frac1\rho
\sim
\frac{e^{1/2}}{4\rho z^2}e^{-z^2}
\quad(z\to\infty).
\tag{K7}
\]
Thus the two plateau approaches have respectively a logarithmic coefficient correction and a Gaussian-small correction. These are consequences of the exact law, not independent assumptions.

### D.2. A bounded concave profile and its elementary differential identity

It is convenient to set
\[
f(z)=D(\sqrt2 z),\qquad
F(x)=f(x\sqrt{\rho I})=D(x\sqrt{2\rho I}).
\tag{K8}
\]
Extend \(f(0)=F(0)=0\). Let \(b=1/\sqrt2\). The explicit formula becomes
\[
f(z)=
\begin{cases}
\dfrac z{\sqrt2}
\left[1+R_1+\log\dfrac1{\sqrt2 z}\right],&0< z\le b,\\[2mm]
1-\dfrac{e^{1/2}}2
\left[e^{-z^2}-2z\displaystyle\int_z^\infty e^{-u^2}\,du\right],
&z\ge b.
\end{cases}
\tag{K9}
\]

Direct differentiation shows that \(f\) is \(C^3\) on \((0,\infty)\), increasing, strictly concave, and satisfies
\[
f(0)=0,\quad f(\infty)=1,\quad f'(0+)=\infty,\quad f'(\infty)=0.
\]
Its second derivative is
\[
f''(z)=
\begin{cases}
-1/(\sqrt2 z),&z\le b,\\
-e^{1/2-z^2},&z\ge b.
\end{cases}
\tag{K10}
\]
In particular \(f''<0\), and the following identity holds pointwise:
\[
f(z)-zf'(z)
=
\sup_{y\ge0}\left\{\frac{y^2}{2}f''(z)+\min(1,y)\right\}.
\tag{K11}
\]
The maximizer is
\[
y_*(z)=\min(1,\sqrt2 z).
\tag{K12}
\]
Indeed, the maximizing \(y\) below one is \(-1/f''(z)\); above one the reward is constant and negative quadratic curvature makes \(y=1\) best. Formula (K10) gives exactly (K12). Substituting into the two branches of (K9) proves (K11).

Equivalently, with \(x=z/\sqrt{\rho I}\),
\[
F(x)-xF'(x)
=
\sup_{y\ge0}
\left\{\frac{y^2}{2\rho I}F''(x)+\min(1,y)\right\}.
\tag{K13}
\]
This identity will be used as an explicitly verified algebraic identity, not as a formal PDE standing in for a minimax convergence proof.

### D.3. The absorbing e-process is valid for the entire null class

Fix a positive predictable number \(\kappa\) for one round. Use the factors
\[
\frac1{1-a\rho}
\left(
1+\frac{\kappa\sqrt a}{Ip},\
1-\frac{\kappa\sqrt a}{Is},\
\frac{\kappa}{\sqrt a},\
0,\
1
\right)
\tag{K14}
\]
on reported positive, reported negative, audited positive, audited negative, and still hidden, respectively.

Write the current null law as
\[
\theta=p-\delta,\qquad
h_1+h_0=\rho-m,\qquad
\delta,m\ge0.
\]
The conditional expectation of the numerator in (K14) is exactly
\[
1-a\rho-\kappa\sqrt a\,\delta
+m\left(a-\frac{\kappa\sqrt a}{Is}\right).
\tag{K15}
\]
Consequently, if
\[
\kappa\ge Is\sqrt a,\qquad
\kappa\sqrt a< Is,
\tag{K16}
\]
the factors are nonnegative and their conditional mean is at most one under every null law. The factor on an audited negative is absorbing zero.

This verification includes unused hiding budget \(m>0\), \(\theta< p\), arbitrary allocation between hidden positive and negative labels, and adaptive choices after each observed history. Predictable feedback in \(\kappa\) is therefore permitted as long as (K16) holds pathwise.

It is essential to retain the zero factor and the denominator \(1-a\rho\). Omitting them removes the \(+\rho t\) capital drift used below and produces a weaker bound.

### D.4. Every valid procedure has a bounded conditional-risk capital

We establish the lower bound for all procedures without assuming that they were built from e-processes.

#### D.4.1. Finite-horizon conditional risk

Fix any valid test and a deterministic horizon \(N\). At a history \(h\), let
\[
M^{N}(h)
=
\sup_{\text{admissible future null laws}}
P(\text{the test alarms by }N\mid h).
\tag{K17}
\]
If the test has already alarmed by time \(N\), set \(M^N(h)=1\). After time \(N\), keep \(M^N=\mathbf1_{\{\tau\le N\}}\) permanently; a later alarm does not change this finite-horizon capital. Thus \(0\le M^N\le1\), and the pre-randomization initial value obeys \(M^N_0\le\alpha\).

The conditional null set is rectangular: future constraints depend only on the current observed history and procedural randomness already available at that history. At each observation step it is a fixed compact polytope of five-category probabilities. Finite-horizon backward recursion therefore gives
\[
\mathbb E_P[M^N_{t+1}\mid\mathcal F_t]\le M^N_t
\tag{K18}
\]
under every null transition. Finite-history maximizing transitions can be selected from finitely many vertices of that polytope and pasted into an admissible adaptive null. Hence (K17)–(K18) follow directly from finite-horizon recursion, rather than from an unproved infinite-horizon measurable-selection assertion.

Fresh procedural coins are averaged over their actual independent distribution. A coin step is a mean-nonincreasing capital step before the next observation. One does not condition on a seed and assume that each seed separately has level \(\alpha\). The initial value in (K17) is before initial randomization; large capital on an unusual seed is paid for by its actual probability. Concavity in the potential argument below handles such seed and subsequent coin jumps.

This construction applies to a test with an unbounded stopping horizon because \(N\) is arbitrary; no supremum and limit in \(N\) will be interchanged without a bound uniform in \(N\).

#### D.4.2. The hard iid alternative and the first two audits

Use the iid admissible alternative \(Q_a\) with category probabilities
\[
(p,\ s,\ a\rho,\ 0,\ (1-a)\rho).
\tag{K19}
\]
Let \(S_1,S_2\) be its first and second audited-positive times. Under the iid null
\[
P_0=(p,\ s,\ 0,\ a\rho,\ (1-a)\rho),
\tag{K20}
\]
all observations before the first audited label have exactly the same law as under \(Q_a\), including procedure coins. Therefore
\[
Q_a(\tau< S_1)\le\alpha
\tag{K21}
\]
holds exactly.

At a history at \(S_1\), use \(P_0\) for all future transitions. This is an admissible future null regardless of how the current history was reached. Until the next audited label, it agrees exactly with future \(Q_a\) on every non-audit observation. Thus
\[
\mathbb E_{Q_a}M^N_{S_1}
\ge
Q_a(\tau\le N,\ \tau< S_2).
\tag{K22}
\]
Histories at which the test alarmed before \(S_1\) have \(M^N=1\) and are included correctly.

The audit compensator gives
\[
a\rho\,\mathbb E_{Q_a}\tau=\mathbb E_{Q_a}A_\tau.
\tag{K23}
\]
For a finite expected cost this follows from predictable summation; if the expectation is infinite, the lower bound is automatic. Since the test is power one, \(\tau<\infty\) almost surely under \(Q_a\). For any nonnegative integer \(A_\tau\),
\[
\mathbb E A_\tau
\ge
2-Q(A_\tau=0)-Q(A_\tau\le1).
\tag{K24}
\]
The two probabilities are \(Q(\tau< S_1)\) and \(Q(\tau< S_2)\), respectively.

#### D.4.3. A scalar capital problem

Let \(V_a(r)\) be the supremum of
\[
\mathbb E_{Q_a}M_{S_1}
\tag{K25}
\]
over all causal capital processes \(M\in[0,1]\) with deterministic pre-randomization initial budget at most \(r\), satisfying every conditional null-supermartingale inequality (K18), and allowing the actual independent procedural coins. One may insert coin steps between observations. The upper bound \(V_a(r)\le1\) and monotonicity in \(r\) are immediate.

Every \(M^N\) belongs to this class, after extension beyond \(N\) as described above. Hence (K21)–(K24), followed by \(N\to\infty\), yield the finite-\(a\) lower bound
\[
\boxed{
a\rho\,\mathbb E_{Q_a}\tau
\ge
2-\alpha-V_a(\alpha).
}
\tag{K26}
\]
The bound is uniform over all valid tests and independent of their stopping horizon. To prove the minimax lower half of (K4), it remains to show
\[
\limsup_{a\downarrow0}V_a(\sqrt a\,C_a)\le F(C)
\quad\text{if }C_a\to C\in(0,\infty).
\tag{K27}
\]

### D.5. Negligible normalized capital has negligible first-audit value

We first control the small-capital boundary needed for (K27):
\[
\lim_{\varepsilon\downarrow0}
\limsup_{a\downarrow0}
V_a(\varepsilon\sqrt a)=0.
\tag{K28}
\]

Given a feasible capital process \(M\), let \(S\) be the first audited label of either sign. If that label is positive, alarm with independent probability \(M_S\); if it is negative, or the coin fails, never alarm. Under \(Q_a\), \(S=S_1\), so the alarm probability is exactly the objective in (K25). Nonnegative optional sampling, proved by bounded stopping and Fatou, gives under every null
\[
P(\text{alarm})=
\mathbb E_P[M_S\mathbf1_{\{S<\infty,\ Y_S=\mathrm{AP}\}}]\le M_0.
\tag{K29}
\]
Power one is unnecessary for this auxiliary test. Abandoning it on an audited negative removes any ambiguity about the null audit clock.

Choose the fixed iid null with hidden masses \((\sqrt a,\rho-\sqrt a)\). Along a \(Q_a\)-history the log likelihood through time \(t\) is
\[
A_t\log(\rho/\sqrt a)+R_t^a,
\tag{K30}
\]
where the report log likelihood has mean and variance \(O(a)\) per round and bounded increments \(O(\sqrt a)\). On every horizon \(H/a\), its maximum is tight under \(Q_a\), uniformly as \(a\downarrow0\). This follows by subtracting the bounded cumulative mean and applying the \(L^2\) maximal inequality to the martingale component.

At the auxiliary alarm exactly one audited positive has occurred. On the event \(S_1\le H/a\) and \(\max_{t\le H/a}R_t^a\le K\), stopped change of measure and (K29) give
\[
Q_a(\text{alarm on this event})
\le
(M_0/\sqrt a)\rho e^K.
\]
The remaining terms are bounded by the report-maximal tail and
\(Q_a(S_1>H/a)\to e^{-\rho H}\). Consequently
\[
V_a(\varepsilon\sqrt a)
\le
\varepsilon\rho e^K
+Q_a\!\left(\max_{t\le H/a}R_t^a>K\right)
+Q_a(S_1>H/a).
\tag{K31}
\]
First choose \(H\) large, then \(K\) large, then \(\varepsilon\) small, and finally \(a\) small. This proves (K28). It also proves the sequential formulation \(V_{a_n}(r_n)\to0\) whenever \(a_n\downarrow0\) and \(r_n/\sqrt{a_n}\to0\).

### D.6. A finite-\(a\) supersolution that covers arbitrary capital jumps

The decisive lower-bound step is an exact Legendre inequality followed by a uniform expansion on a compact interval of current capital. It does not require the child capital jumps to be small, and it does not assume convergence of arbitrary testing strategies to a diffusion.

#### D.6.1. Concave conjugate

Define
\[
G(\ell)=\sup_{x\ge0}\{F(x)-\ell x\},\qquad \ell>0.
\tag{K32}
\]
Because \(F\) is strictly concave, \(F'(0+)=\infty\), and \(F'(\infty)=0\), the maximizer is unique and positive. At \(\ell=F'(x)\),
\[
G(\ell)=F(x)-xF'(x),\qquad
G'(\ell)=-x,\qquad
G''(\ell)=-1/F''(x)>0.
\tag{K33}
\]
These derivatives are continuous on every compact subinterval of \(0<\ell<\infty\).

Let
\[
\Psi_a(r)=F(r/\sqrt a).
\tag{K34}
\]
Fix \(0<\varepsilon< K<\infty\), and consider a current capital
\[
r=\sqrt a\,x,\qquad \varepsilon\le x\le K.
\]
Put \(\ell=F'(x)\) and choose
\[
w(x)=\min\left(\rho,-\frac{F''(x)}I\right),\qquad
u(x)=\frac{w(x)}{\ell},\qquad
h=\sqrt a\,u(x).
\tag{K35}
\]
For this fixed compact interval, \(u\) is bounded. Thus \(0\le h\le\min(p,\rho)\) for all sufficiently small \(a\). The iid one-step null
\[
P_h=(p-h,\ s+h,\ ah,\ a(\rho-h),\ (1-a)\rho)
\tag{K36}
\]
is feasible.

No bound on the original null's controls is imposed. We are selecting one lawful null transition to obtain a necessary inequality for a capital process that must work under every null. The boundedness of \(u\) is only a local consequence of current-capital localization.

#### D.6.2. Exact one-step inequality

Let \(r_+,r_-,r_A,r_{\bar A},r_H\in[0,1]\) be the next conditional capital values after the five categories. The relevant null constraint is
\[
(p-h)r_+ +(s+h)r_- +ah\,r_A
+a(\rho-h)r_{\bar A}+(1-a)\rho r_H
\le r.
\tag{K37}
\]
If fresh procedure coins are used after the category, first take their conditional means for this inequality. Jensen's inequality for the concave function \(\Psi_a\) upper-bounds the non-audit potential by the potential of that conditional mean; the audited-positive reward is linear. Thus it suffices to prove the displayed inequality for deterministic conditional child means, without restricting the actual coins.

Before the first audit, the one-step expected potential, with reward \(r_A\) on a first audited positive, is
\[
J=
p\Psi_a(r_+)+s\Psi_a(r_-)+(1-a)\rho\Psi_a(r_H)
+a\rho r_A.
\tag{K38}
\]
Apply (K37) with multiplier \(\lambda=\ell/\sqrt a\). Drop the nonpositive audited-negative term and use (K32) separately for each non-audit capital. Since \(0\le r_A\le1\), this gives the exact inequality
\[
\begin{aligned}
J\le{}&
\ell x
+pG\!\left(\ell(1-h/p)\right)
+sG\!\left(\ell(1+h/s)\right)\\
&+(1-a)\rho G(\ell)
+a(\rho-\ell u)_+ .
\end{aligned}
\tag{K39}
\]
The supremum in \(G\) ranges over all nonnegative scaled capital. Therefore (K39) already controls large child capital jumps and boundary-crossing actions. No Taylor expansion of a child capital value has been made.

#### D.6.3. Uniform expansion and cancellation

The first-order perturbations in the two report terms cancel. Equations (K33), \(h=u\sqrt a\), and uniform continuity of \(G''\) give, uniformly for \(x\in[\varepsilon,K]\),
\[
\begin{aligned}
J\le F(x)+a\bigg[
-\rho(F(x)-xF'(x))
-\frac{I(\ell u)^2}{2F''(x)}
+(\rho-\ell u)_+
\bigg]+o(a).
\end{aligned}
\tag{K40}
\]
The \(o(a)\) is uniform over every admissible vector of child capitals, including arbitrary jumps. The compact interval also keeps the arguments of \(G\) in a fixed positive finite interval, so the Taylor remainder is uniform.

For \(F''<0\),
\[
\inf_{w\ge0}
\left\{-\frac{Iw^2}{2F''}+(\rho-w)_+\right\}
=
\begin{cases}
-\dfrac{I\rho^2}{2F''},&F''\le-\rho I,\\[2mm]
\rho+\dfrac{F''}{2I},&F''\ge-\rho I.
\end{cases}
\tag{K41}
\]
Its minimizer is exactly (K35). Identity (K13) says that the right side of (K41) equals \(\rho(F-xF')\). Hence the bracket in (K40) is zero:
\[
J\le\Psi_a(r)+o(a)
\quad\text{uniformly for }\varepsilon\sqrt a\le r\le K\sqrt a.
\tag{K42}
\]
This is a genuine finite-\(a\) supersolution estimate for all feasible capital actions.

#### D.6.4. Localization and passage to the first audit

Stop a feasible capital process at the first of:

- the first audited positive \(S_1\);
- an exit of \(M/\sqrt a\) from \([\varepsilon,K]\), including a procedural coin jump.

At a coin step, concavity gives
\[
\mathbb E[\Psi_a(M_{\rm after})\mid\mathcal F_{\rm before}]
\le
\Psi_a(M_{\rm before}),
\]
so such steps add no error. At each raw observation before the stop, (K42) adds at most a uniform \(o(a)\).

The number of raw observations before localization is at most \(S_1\), and
\[
\mathbb E_{Q_a}S_1=\frac1{a\rho}.
\]
Bounded stopping and then dominated convergence therefore bound the accumulated error by \(o(a)/(a\rho)=o(1)\). At a first-audit exit the terminal quantity is \(M_{S_1}\); at a capital exit it is \(\Psi_a(M)\).

At a lower capital exit, the conditional value of all remaining first-audit rewards is at most \(V_a(\varepsilon\sqrt a)\), by the memoryless iid future under \(Q_a\) and the same null capital constraints. At an upper exit it is at most one, while \(\Psi_a(M)\ge F(K)\). It follows, uniformly over all capital processes with initial \(M_0\le\sqrt a\,C_a\) and \(C_a\) in the interior interval, that
\[
V_a(\sqrt a\,C_a)
\le
F(C_a)+o(1)+V_a(\varepsilon\sqrt a)+1-F(K).
\tag{K43}
\]
No infinite-horizon test recursion is being used: only the capital inequalities, the integrable geometric first-audit time, and the continuation supremum defining \(V_a\).

Take \(\limsup_{a\downarrow0}\), use \(C_a\to C\), then let \(\varepsilon\downarrow0\) and \(K\to\infty\). Equations (K28) and \(F(K)\to1\) prove (K27).

Finally (K26) and \(\alpha_a\to0\) imply
\[
\liminf_{a\downarrow0}aT_a(\alpha_a)
\ge
\frac{2-F(C)}{\rho}.
\tag{K44}
\]
This lower bound covers all procedural coins and all tests, including ones with unbounded horizons, large capital jumps, and no e-process representation supplied by the test designer.

### D.7. An explicit finite-\(a\) upper rule

#### D.7.1. Confidence allocation and the background rule

Put
\[
\varepsilon_a=\alpha_a a^{1/4},\qquad
\alpha_a^\circ=\alpha_a-\varepsilon_a,\qquad
C_a^\circ=\alpha_a^\circ/\sqrt a\to C.
\]
Allocate \(\varepsilon_a\) to the original manuscript's two-audit foreground-plus-fallback rule \(B_a\). The original construction applies because the confidence exponent is \(3/4<1\). It has foreground horizon and report boundary
\[
N_a=O(\log(1/a)/a),\qquad
b_a=O(\log(1/a)/\sqrt a).
\tag{K45}
\]
Its martingale bad probability can be taken polynomially small, and its scaled expected fallback cost is \(o(1)\), uniformly over alternatives. It provides power one and finite worst-case expected cost.

#### D.7.2. Predictable capital feedback and a first-audit coin

Start a nonnegative capital process at
\[
M_0=\alpha_a^\circ.
\]
Before its first audited positive, set \(x=M/\sqrt a\), let
\[
k_0=\sqrt{2\rho I},\qquad
\kappa_a(x)=\max\{a^{1/4},\,\min(k_0,1/x)\},
\tag{K46}
\]
with \(\kappa_a(0)=k_0\), and use (K14). For all small \(a\), the feedback is between \(a^{1/4}\) and \(k_0\), hence (K16) holds uniformly. The capital is a nonnegative supermartingale under every null, and an audited negative makes it zero.

At the first audited positive \(S_1\), alarm with independent probability
\[
r_a=\min(1,M_{S_1}).
\tag{K47}
\]
If this coin does not alarm, disable this shortcut and continue the background rule. The final alarm is the earliest of the shortcut and \(B_a\).

By bounded optional sampling and Fatou,
\[
P(\text{shortcut alarm})
=
\mathbb E_P[\min(1,M_{S_1})\mathbf1_{\{S_1<\infty\}}]
\le M_0=\alpha_a^\circ.
\]
The union bound with \(B_a\) gives level at most \(\alpha_a\). The background rule supplies power one under every alternative.

There is no assumption that \(M\le1\) in this upper construction. The truncation in (K47) pays for occasional larger capital without affecting validity.

### D.8. The baseline capital limit and its exact reward

Under \(Q_a\), ignore the first audited-positive capital jump for a moment and define a pre-audit capital process \(X^a\) that treats every audit category like the still-hidden category. Before the first audit it equals \(M/\sqrt a\).

Let
\[
y_a(x)=x\kappa_a(x)
=\max\{a^{1/4}x,\min(k_0x,1)\}.
\]
This function is nondecreasing and has a common Lipschitz bound \(k_0\) for all small \(a\). Its report updates are
\[
x\mapsto\frac{x+\sqrt a\,y_a(x)/(Ip)}{1-a\rho},
\qquad
x\mapsto\frac{x-\sqrt a\,y_a(x)/(Is)}{1-a\rho},
\tag{K48}
\]
and every other pre-audit update is \(x\mapsto x/(1-a\rho)\).

The report innovation has exact mean zero before normalization and conditional variance \(a y_a(x)^2/I\). The normalized process
\((1-a\rho)^nX^a_n\) is a nonnegative martingale. Since \(y_a(x)\le k_0x\), its second-moment recursion and the martingale maximal inequality give a uniform bound on
\[
\mathbb E\max_{n\le H/a}(X^a_n)^2
\]
for each fixed \(H\). Thus escape above any fixed large capital level has uniformly small probability, and escape into the clipping region \(x\ge a^{-1/4}\) has probability tending to zero on each fixed scaled horizon.

The conditional mean and variance, bounded-increment localization, and Taylor expansion of smooth compactly supported test functions give convergence to the unique Lipschitz-coefficient diffusion
\[
dX_t=\rho X_t\,dt+\frac{y(X_t)}{\sqrt I}\,dB_t,\qquad
y(x)=\min(k_0x,1),\qquad X_0=C.
\tag{K49}
\]
Here is the required joint version. Under \(Q_a\), the audited-positive count has per-round probability \(a\rho\); its cross contribution with the localized report martingale is \(o(a)\). The joint generator on smooth functions of capital and count converges to
\[
\mathcal L\varphi(x,j)
=
\rho x\varphi_x+\frac{y(x)^2}{2I}\varphi_{xx}
+\rho\bigl[\varphi(x,j+1)-\varphi(x,j)\bigr].
\]
The first two coefficients are globally Lipschitz with linear growth. The corresponding martingale problem is unique, so the limiting Poisson count is independent of the Brownian driver and of the diffusion before its first audit. In particular,
\[
(X^a_{S_1-},\,aS_1)\Rightarrow (X_S,S),
\tag{K50}
\]
where \(S\) is an independent rate-\(\rho\) exponential time. Convergence on finite horizons suffices; the tail probability of \(S_1>H/a\) tends to \(e^{-\rho H}\).

At its first audit the actual capital is
\[
M_{S_1}=\frac{y_a(X^a_{S_1-})}{1-a\rho}.
\]
The reward in (K47) is bounded and continuous in the limiting state. Thus
\[
\mathbb E_{Q_a}r_a
\longrightarrow
\mathbb E\,y(X_S).
\tag{K51}
\]

To evaluate this expectation, rescale time by \(\rho\) and capital by \(\sqrt{\rho I}\). The resulting process satisfies
\[
dZ_t=Z_t\,dt+y_*(Z_t)\,dW_t,\qquad
Z_0=C\sqrt{\rho I},
\]
and its observation time is an independent unit-rate exponential. The process remains positive: near zero it is geometric Brownian motion, and zero is an absorbing inaccessible boundary when started positively.

By (K11)–(K12), Itô's formula gives
\[
f(Z_0)
=
\mathbb E[e^{-T}f(Z_T)]
+
\mathbb E\int_0^T e^{-t}y_*(Z_t)\,dt.
\tag{K52}
\]
There is no hidden martingale integrability requirement: \(y_*f'\) is bounded, as is clear from (K9) near zero and infinity, and \(f\) is bounded. One may first localize away from zero and infinity, then pass by these bounds.

Letting \(T\to\infty\), the first term vanishes. Integration against the independent exponential time gives
\[
\mathbb E\,y(X_S)=F(C).
\tag{K53}
\]
This verifies the optimal-feedback reward exactly.

### D.9. Transfer of that reward to every adaptive alternative

The iid calculation alone would not be a minimax upper bound. We now transfer its stopping improvement uniformly to the full adaptive alternative class.

#### D.9.1. Observable category coupling

For a current alternative law put
\[
x_s=\theta_s-q\ge0,\qquad
u_s=\rho-h_{1s}\ge0,\qquad
v_s=h_{0s}\in[0,u_s].
\]
Its category probabilities are
\[
(p+x_s+u_s,\ s-x_s-v_s,\ a(\rho-u_s),\
av_s,\ (1-a)(\rho-u_s+v_s)).
\tag{K54}
\]
Starting from a fresh iid baseline category with probabilities (K19), the actual category can be generated by the following transfers of probability mass:

- reported negative to reported positive, mass \(x_s\);
- reported negative to audited negative and still hidden, masses \(av_s\) and \((1-a)v_s\);
- audited positive to reported positive, mass \(au_s\);
- still hidden to reported positive, mass \((1-a)u_s\).

All transfers are feasible because \(x_s+v_s\le s\) and \(0\le v_s\le u_s\le\rho\). Recursively this produces the prescribed actual adaptive law while the baseline categories remain iid.

For a fixed category, every capital-update map in (K14) with feedback (K46) is nondecreasing in current capital. Indeed, writing it in terms of \(x\) gives (K48), the still-hidden map \(x/(1-a\rho)\), the audited-positive map \(y_a(x)/[\sqrt a(1-a\rho)]\), and the zero map. The reported-negative update is nondecreasing because \(y_a\) has Lipschitz bound \(k_0\) and \(k_0\sqrt a< Is\).

For a fixed capital, all category transfers increase the capital factor except two:
\[
\text{audited positive}\to\text{reported positive},
\qquad
\text{reported negative}\to\text{audited negative}.
\tag{K55}
\]
Their total predictable probability is
\[
a(u_s+v_s)\le2au_s.
\tag{K56}
\]
The first-audit coin uses a common uniform variable in the actual and baseline records whenever their audit times agree. Since its probability is increasing in capital, an actual coin failure then implies the corresponding baseline coin failure.

This is not an assertion of unconditional category stochastic dominance. The two downward transfers in (K55) are handled by the following mask.

#### D.9.2. Surviving background paths have negligible downward-transfer hazard

Use the background rule's \(N_a,b_a\) and let
\[
D_n=\sum_{s\le n}(R_s-p),\qquad
M_n^{\rm rep}=\sum_{s\le n}(R_s-r_s),\qquad
G_a=\{\max_{n\le N_a}|M_n^{\rm rep}|< b_a\}.
\]
Its bad probability \(\epsilon_a\) is polynomially small uniformly over alternatives.

On \(G_a\), all audit gates of the background rule are open. If the combined rule is still alive at a time \(n\le N_a\), the background report boundary has not been reached, and
\[
\sum_{s\le n}u_s
\le
\sum_{s\le n}(x_s+u_s)
=D_n-M_n^{\rm rep}
<2b_a.
\tag{K57}
\]
Retain a downward-transfer indicator only on rounds with the predictable mask \(J_s=\mathbf1_{\{\sum_{j< s}u_j\le2b_a\}}\); discard it after this cumulative threshold has been exceeded. The total predictable hazard of the retained indicators over the whole foreground is at most
\[
2a(2b_a+\rho).
\tag{K58}
\]
Therefore the probability of at least one masked downward transfer is bounded by (K58). On a surviving path in \(G_a\), (K57) implies that no relevant downward transfer was omitted by the mask.

Let \(\sigma_a\) be the iid baseline rule that stops at its first audited positive if the baseline capital coin succeeds, and otherwise at its second audited positive. On the event \(G_a\) and no masked downward transfer, for every \(n\le N_a\),
\[
\{\text{actual combined rule survives through }n\}
\subseteq
\{\sigma_a>n\}.
\tag{K59}
\]
To verify this, survival means at most one actual audited positive. Absence of the first transfer in (K55) makes the baseline audit counts and first-audit times agree. Absence of the second transfer and monotonicity of the category update maps imply actual pre-audit capital is at least baseline capital. A failed actual shortcut coin therefore forces baseline failure. If there were already two baseline audits, the actual open-gate background rule would have stopped.

#### D.9.3. Expected costs

From (K59),
\[
\begin{aligned}
a\sup_Q\mathbb E_Q(\tau_a\wedge N_a)
&\le
a\mathbb E_{Q_a}(\sigma_a\wedge N_a)
+aN_a\left[\epsilon_a+2a(2b_a+\rho)\right]\\
&\le
a\mathbb E_{Q_a}\sigma_a+o(1).
\end{aligned}
\tag{K60}
\]
The error vanishes because \(aN_a=O(\log(1/a))\) and
\(ab_a=O(\sqrt a\log(1/a))\), so their product is
\(O(\sqrt a\log^2(1/a))\to0\). This directly controls expected cost; no unproved interchange of arbitrary adaptive hitting-time laws is used.

The waiting time from the first to the second baseline audit is independent of the first-audit history and coin, with mean \(1/(a\rho)\). Hence exactly
\[
a\mathbb E_{Q_a}\sigma_a
=
\frac{2-\mathbb E_{Q_a}r_a}{\rho}.
\tag{K61}
\]
Beyond \(N_a\), the combined rule costs no more than the background fallback. Its scaled expected contribution is \(o(1)\) by the original bounded-horizon construction, uniformly over alternatives.

Equations (K51), (K53), and (K60)–(K61) prove
\[
\limsup_{a\downarrow0}aT_a(\alpha_a)
\le
\frac{2-F(C)}{\rho}.
\tag{K62}
\]
Combining with (K44) proves Theorem K.

### D.10. Explicit checks on the exact profile

The piecewise formula is not a numerical fit. Its two branches result from the explicit identity (K11), the finite-\(a\) dual inequality (K39), and the realized feedback rule (K46).

At \(t=1\), both branches of \(D\) give \((1+R_1)/2\). Their first three derivatives agree:
\[
D'(1)=R_1/2,\qquad D''(1)=-1/2,\qquad D'''(1)=1/2.
\]
For \(t<1\), \(D^{(4)}(t)=-1/t^3\); for \(t>1\),
\[
D^{(4)}(t)=\tfrac12(1-t^2)e^{(1-t^2)/2}.
\]
Thus the fourth derivative has distinct one-sided limits at one.

The low-coefficient expression in (K6) is exact within its range. For the high-coefficient expansion, integration by parts gives
\[
\int_z^\infty e^{-u^2}\,du
=
\frac{e^{-z^2}}{2z}
\left(1-\frac1{2z^2}+O(z^{-4})\right).
\]
Substituting into (K9) proves
\[
1-f(z)\sim e^{1/2}e^{-z^2}/(4z^2),
\]
which is (K7).

### D.11. Scope of the closure

Theorem K identifies the exact first confidence-corner limit. The argument uses:

1. a conditional-risk capital for arbitrary tests, with fresh coins averaged correctly;
2. an exact finite-step concave-conjugate inequality controlling all child capital jumps;
3. compact current-capital localization, with a separately proved negligible-capital boundary;
4. one realizable adaptive-valid finite-\(a\) shortcut with an independent background guarantee;
5. a bounded reward diffusion calculation only for that explicit shortcut;
6. a masked category comparison that retains every adaptive alternative.

The full unrestricted null class is used in the upper rule's validity. The lower bound uses a necessary family of lawful null transitions; no global bound on null adaptation is added. The local parameter in (K35) is bounded only after localization, and this is sufficient to apply an exact constraint required of every test.

What is not proved here:

- an exact profile for \(m\ge2\) within this appendix; those profiles are proved in Appendix E;
- a second-order finite-\(a\) expansion of the minimax cost.

The broader original statements and their hypotheses are not replaced or narrowed by Theorem K.


## Appendix E. The exact hierarchy at every fixed confidence corner

This appendix retains the original symmetric recovery law at exactly zero report gap, the full adaptive null and alternative classes, all randomized causal tests, the power-one requirement, and worst-case expected raw rounds. Each integer \(m\) and the interior parameters \(p,\rho\) are fixed before \(a\downarrow0\). The endpoint laws concern the resulting profiles and are not claims about arbitrary joint paths \(C=C(a)\). Unequal recovery and moving report gaps remain the separate regimes treated elsewhere.

### E.1. Model and theorem

Let
\[
p>0,\qquad \rho>0,\qquad p+\rho<1,\qquad
s=1-p-\rho,\qquad I=\frac1p+\frac1s.
\tag{G1}
\]
In a round with conditional parameters \((\theta,h_1,h_0)\), the probabilities of reported positive, reported negative, audited positive, audited negative and still hidden are
\[
(\theta-h_1,\ 1-\theta-h_0,\ ah_1,\ ah_0,\
(1-a)(h_1+h_0)).
\tag{G2}
\]
The hiding constraints are \(h_i\ge0\), \(h_1\le\theta\), \(h_0\le1-\theta\), \(h_1+h_0\le\rho\). Null laws satisfy \(\theta\le p\) and alternative laws satisfy \(\theta\ge p+\rho\) conditionally at every round. They can adapt to the recorded history and to procedural randomization already revealed, subject to the original nonanticipation convention.

Let \(T_a(\alpha)\) be the infimum, over every level-\(\alpha\), power-one causal test, of its worst expected raw-round stopping time over these alternatives.

Set
\[
f_0(z)=\min(1,z),\qquad z\ge0.
\tag{G3}
\]
For \(m\ge1\), the function \(f_m\) is defined uniquely by the construction in Appendix E, Section 2. Equivalently, it is the bounded increasing strictly concave classical solution on \(z>0\) of
\[
f_m(z)-zf_m'(z)
=\sup_{w\ge0}\left\{\frac{w^2}{2}f_m''(z)+f_{m-1}(w)\right\},
\qquad
f_m(0)=0,\quad f_m(\infty)=1.
\tag{G4}
\]
The construction, existence, uniqueness and endpoint conditions are proved below; equation (G4) alone is not being used as an unproved characterization.

**Theorem G.** For every fixed integer \(m\ge1\), fixed interior pair \((p,\rho)\) satisfying (G1), and every confidence sequence with
\[
\frac{\alpha_a}{a^{m/2}}\longrightarrow C\in(0,\infty),
\]
\[
\boxed{\displaystyle
\lim_{a\downarrow0}aT_a(\alpha_a)
=\frac{m+1-f_m\!\left(C(\rho I)^{m/2}\right)}{\rho}.}
\tag{G5}
\]
The infimum is over all valid tests, not only e-processes or diffusion limits of a preselected class. The supremum retains all adaptive alternatives.

The coefficient-to-cost function is continuous, strictly decreasing and strictly convex. It lies strictly between \(m/\rho\) and \((m+1)/\rho\). The dimensionless functions \(f_m\) depend on neither \(p\) nor \(\rho\); these parameters enter only through the argument and the final time factor in (G5).

For later use define the functions in the original capital units:
\[
F_m(x)=f_m\!\left(x(\rho I)^{m/2}\right),\qquad
F_0(x)=\min(1,x).
\tag{G6}
\]
Their identity is
\[
F_m-xF_m'
=\sup_{y\ge0}
\left\{\frac{F_m''}{2\rho I}y^2+F_{m-1}(y)\right\}.
\tag{G7}
\]

### E.2. Construction and uniqueness of the dimensionless profiles

#### E.2.1. A scalar transform and quadratures

Given \(f=f_{m-1}\), put
\[
\Psi_f(A)=\sup_{y\ge0}\{f(y)-Ay^2/2\},\qquad A>0.
\tag{G8}
\]
For \(f_0\) this is explicit:
\[
\Psi_{f_0}(A)=
\begin{cases}
1/(2A),&A\ge1,\\
1-A/2,&0< A\le1.
\end{cases}
\tag{G9}
\]
For every later \(f\), it will be shown inductively that \(f'>0\), \(f''<0\), \(f(0)=0\), \(f(\infty)=1\). The maximizer in (G8) is the unique positive solution of
\[
f'(y)=Ay.
\tag{G10}
\]
Indeed \(f'(y)/y\) decreases strictly from infinity to zero. The objective is strictly concave and its derivative changes sign at that solution.

Consequently \(\Psi_f\) is continuous and strictly decreasing from one to zero as \(A\) runs from zero to infinity. Let
\[
H_f(g)=\frac1{\Psi_f^{-1}(g)},\qquad 0< g<1.
\tag{G11}
\]
Define
\[
x(g)=\left(2\int_0^gH_f(t)\,dt\right)^{1/2},\qquad
\ell(g)=\int_g^1\frac{dt}{x(t)},\qquad
f_m(x(g))=g+x(g)\ell(g).
\tag{G12}
\]
The improper integrals and the claimed range of \(x\) are justified next. These are recursive one-dimensional quadratures, not an unspecified nonlinear boundary-value problem.

#### E.2.2. The first profile

For (G9),
\[
H_{f_0}(g)=
\begin{cases}
2g,&g\le1/2,\\
[2(1-g)]^{-1},&g\ge1/2.
\end{cases}
\]
Therefore
\[
x(g)^2=
\begin{cases}
2g^2,&g\le1/2,\\
1/2-\log(2(1-g)),&g\ge1/2.
\end{cases}
\tag{G13}
\]
The resulting profile is exactly the first-corner function. With
\[
R_1=e^{1/2}\int_1^\infty e^{-u^2/2}\,du,
\]
it is
\[
f_1(z)=
\begin{cases}
\dfrac z{\sqrt2}\left[1+R_1+
\log\dfrac1{\sqrt2 z}\right],&z\le1/\sqrt2,\\[2mm]
1-\dfrac{e^{1/2}}2
\left[e^{-z^2}-2z\displaystyle\int_z^\infty e^{-u^2}\,du\right],
&z\ge1/\sqrt2.
\end{cases}
\tag{G14}
\]
It is \(C^3\), increasing and strictly concave on \((0,\infty)\), has limits zero and one, and has derivative limits infinity and zero. Its maximizing control in (G4) is
\[
w_1(z)=\min(1,\sqrt2 z).
\tag{G15}
\]
Thus the nonsmooth terminal function \(f_0\) is handled explicitly rather than inserted into a differentiation argument requiring a nonexistent second derivative at one.

#### E.2.3. An inductive parameterization

For \(m\ge2\), write \(L(y)=f_{m-1}'(y)>0\). The induction hypotheses give \(L'<0\) and
\[
g(y)=f_{m-1}(y)-\frac12yL(y),\qquad
g'(y)=\frac12[L(y)-yL'(y)]>0,
\tag{G16}
\]
\[
H_f(g(y))=\frac y{L(y)},\qquad
x(y)^2=\int_0^y t\left[1-\frac{tL'(t)}{L(t)}\right]dt.
\tag{G17}
\]
The endpoint identities \(yL(y)\to0\) hold at both zero and infinity. At zero use \(yL(y)\le f_{m-1}(y)\). At infinity use
\[
\frac y2L(y)\le f_{m-1}(y)-f_{m-1}(y/2)\longrightarrow0.
\]
It follows that \(g\) increases from zero to one.

The integral in (G17) is finite at zero. For a fixed sufficiently small \(y_0>0\), let \(c=L(y_0)>0\). On \(0< t\le y_0\),
\[
c\le L(t)\le1/t.
\]
Thus \(t^2\log L(t)\to0\) and integration by parts gives
\[
\begin{aligned}
x(y)^2
&=\frac{y^2}{2}-y^2\log L(y)
  +2\int_0^y t\log L(t)\,dt,\\
\frac{y^2}{2}
&\le x(y)^2
\le y^2[1-\log c+\log(1/y)]
\quad(0< y\le y_0).
\end{aligned}
\tag{G18}
\]
In particular \(x(y)\to0\) as \(y\downarrow0\). The integrand in (G17) is positive, so \(x\) is strictly increasing; its lower bound in (G18), which remains \(x(y)\ge y/\sqrt2\) for every \(y>0\), proves \(x(y)\to\infty\).

For every \(g>0\), \(\ell(g)<\infty\), because \(x(t)\ge x(g)\) for \(t\ge g\). Also \(\ell(g)\to0\) as \(g\uparrow1\). At zero use \(g'(y)\ge c/2\) and the upper bound in (G18) to obtain
\[
\ell(g(y))
\ge\frac c2\int_y^{y_0}
\frac{dt}{t\sqrt{1-\log c+\log(1/t)}}\longrightarrow\infty.
\tag{G19}
\]

Differentiating (G12) now gives
\[
f_m'(x(g))=\ell(g),\qquad
f_m''(x(g))=-\frac1{H_f(g)}<0.
\tag{G20}
\]
For the endpoint at zero, split the integral defining \(x(g)\ell(g)\) at any fixed \(d\in(0,1)\):
\[
x(g)\int_g^d\frac{dt}{x(t)}\le d-g,\qquad
x(g)\int_d^1\frac{dt}{x(t)}\longrightarrow0.
\]
Let \(g\downarrow0\) and then \(d\downarrow0\). This proves \(f_m(0)=0\). At infinity,
\[
0\le x(g)\ell(g)\le1-g,
\]
so \(f_m(x(g))\to1\). In particular \(0< f_m<1\).

Equations (G16)–(G20) imply \(f_m\in C^3((0,\infty))\), strict increase and strict concavity, and derivative limits infinity and zero. They also prove (G4), because
\[
f_m-xf_m'=g=\Psi_f(-f_m'').
\]
This closes the induction.

The maximizing control \(w_m\) is the inverse \(y=y(x)\) of (G17). It is positive, nondecreasing and locally Lipschitz on \((0,\infty)\), and
\[
0< w_m(x)\le\sqrt2 x.
\tag{G21}
\]
For \(m=1\), these properties follow from (G15). No unproved global Lipschitz bound on \(w_m\), \(m\ge2\), will be used.

#### E.2.4. Uniqueness

For a proposed classical increasing strictly concave solution \(f_m\), form its concave conjugate
\[
G(\ell)=\sup_{x\ge0}\{f_m(x)-\ell x\}.
\]
At an interior maximizer,
\[
G=f_m-xf_m',\qquad G'=-x,\qquad G''=-1/f_m''.
\]
Hence (G4) implies
\[
G''=H_f(G),\qquad G(0)=1,\quad G(\infty)=0.
\tag{G22}
\]
The convex decreasing function \(G\) has derivative tending to zero at its zero endpoint: otherwise nonnegativity and convergence to zero would be impossible. Multiplication of the differential equation by \(G'\) therefore yields
\[
(G')^2=2\int_0^G H_f(t)\,dt.
\]
The negative square root is forced by monotonicity. Integration from \(G=1\) recovers exactly (G12). A possible finite zero endpoint of \(G\) is ruled out by (G19), which makes the corresponding \(\ell\) infinite. This proves uniqueness in the stated classical concave class. No viscosity uniqueness assertion is needed.

### E.3. Physical-unit controls and a probabilistic identity

Put \(b=\rho I\), and define
\[
Y_r(x)=\frac{w_r(xb^{r/2})}{b^{(r-1)/2}},\qquad r\ge1.
\tag{G23}
\]
Then \(Y_r\) is the unique maximizer in (G7), is nondecreasing and locally Lipschitz, and
\[
0< Y_r(x)\le k_0x,\qquad k_0=\sqrt{2\rho I}.
\tag{G24}
\]

Consider
\[
dX_t=\rho X_t\,dt+\frac{Y_r(X_t)}{\sqrt I}\,dB_t,\qquad X_0=x>0.
\tag{G25}
\]
Local Lipschitz continuity and linear growth give a nonexplosive solution. Zero is not reached from a positive initial point in finite time: up to a lower or upper localization boundary, the logarithm satisfies
\[
d\log X_t=
\left(\rho-\frac{[Y_r(X_t)/X_t]^2}{2I}\right)dt
+\frac{Y_r(X_t)}{\sqrt I X_t}\,dB_t,
\]
whose drift and diffusion coefficients are bounded by (G24). A continuous finite-time log trajectory cannot run to minus infinity. This also permits removal of the lower localization.

Let \(E\) be an independent rate-\(\rho\) exponential variable. Applying Itô's formula and (G7) to \(e^{-\rho t}F_r(X_t)\) gives
\[
F_r(x)
=\mathbb E[e^{-\rho T}F_r(X_T)]
+\mathbb E\int_0^T \rho e^{-\rho t}
F_{r-1}(Y_r(X_t))\,dt.
\tag{G26}
\]
The formula may first be stopped on compact state intervals. Removal of localization uses boundedness of \(F_r\) and \(F_{r-1}\), not an assumed integrability estimate for their possibly large derivatives. The resulting local martingale has bounded value plus a bounded finite-time drift integral, and is a true martingale on every finite time interval.

Let \(T\to\infty\). Then
\[
\boxed{\quad F_r(x)=
\mathbb E\,F_{r-1}(Y_r(X_E)).\quad}
\tag{G27}
\]
Iterating (G27) over \(m\) independent exponential stages realizes \(F_m(x)\) as a bounded terminal reward \(F_0\). This only evaluates one explicit control. It is not a diffusion complete-class argument.

### E.4. Bounded capital representing an arbitrary valid test

Use the iid alternative
\[
Q_a=(p,s,a\rho,0,(1-a)\rho)
\tag{G28}
\]
and let \(S_j\) be its \(j\)th audited-positive time, with \(S_0=0\).

For a level-\(\alpha\) test and a finite deterministic horizon \(N\), its conditional future-null alarm probability envelope is
\[
M^N(h)=
\sup_{\text{admissible future null laws}}
P(\tau\le N\mid h),
\tag{G29}
\]
with value one once alarm has occurred by \(N\), and zero after \(N\) on other histories. It satisfies
\[
0\le M^N\le1,\qquad M^N_0\le\alpha,\qquad
\mathbb E_P[M^N_{n+1}\mid\mathcal F_n]\le M^N_n
\tag{G30}
\]
for every lawful null transition.

For completeness, finite-horizon recursion is legitimate here. At each observation step the conditional null probabilities form a fixed compact polytope. Maximization of a linear conditional expectation can be performed over its finitely many vertices. The resulting measurable maximum can be pasted history by history into a permissible null law. Fresh procedural coins are integrated against their actual independent kernels; they are not conditioned on as if each seed separately had level \(\alpha\). An initial or intervening coin step is therefore a mean-nonincreasing capital step. All coins between successive observations can be treated as one such kernel.

These assertions are finite-horizon statements. The subsequent bounds will be uniform in \(N\), before taking \(N\to\infty\).

Define, for \(u\ge0\),
\[
V_{a,r}(u)=
\sup_M \mathbb E_{Q_a}M_{S_r},
\tag{G31}
\]
where \(M\in[0,1]\) ranges over all causal processes satisfying every conditional null-supermartingale constraint, with deterministic pre-randomization initial value at most \(\min(1,u)\); independent coin kernels are allowed. Set
\[
V_{a,0}(u)=\min(1,u).
\tag{G32}
\]
Every \(V_{a,r}\) is nondecreasing and bounded by one. Under \(Q_a\), future categories after any history are iid with law (G28), so after a first audited positive the continuation value is at most \(V_{a,r-1}\) at the child capital.

The required statement is the following *one-sided* global approximation:
\[
\boxed{\displaystyle
\epsilon_{a,r}:=
\sup_{y\ge0}
\big[V_{a,r}(a^{r/2}y)-F_r(y)\big]_+
\longrightarrow0
\quad\text{for every fixed }r.}
\tag{G33}
\]
The proof below obtains (G33) by induction using only capital inequalities. It never derives it from the minimax cost theorem it will subsequently be used to prove.

### E.5. Two local-null boundary estimates

#### E.5.1. Vanishing scaled capital

For every fixed \(r\ge1\),
\[
\lim_{\delta\downarrow0}\limsup_{a\downarrow0}
V_{a,r}(\delta a^{r/2})=0.
\tag{G34}
\]
To see this, given any admissible capital \(M\), stop an auxiliary test at the first audited negative or the \(r\)th audited positive. Abandon on a negative; at the \(r\)th positive alarm with independent probability \(M_{S_r}\), otherwise abandon. Nonnegative optional sampling, first at bounded times and then by Fatou, gives null alarm probability at most \(M_0\). Under \(Q_a\), the alarm probability is exactly \(\mathbb E M_{S_r}\). Power one is not needed for this auxiliary test.

Choose the lawful iid null
\[
P_h=(p-h,s+h,ah,a(\rho-h),(1-a)\rho),
\qquad h=\sqrt a.
\tag{G35}
\]
For small \(a\), \(h<\min(p,\rho)\). Along a \(Q_a\) path its log likelihood ratio through time \(n\) is
\[
A_n\log(\rho/\sqrt a)+R_n^a.
\tag{G36}
\]
The report sum \(R_n^a\) has increments \(O(\sqrt a)\), conditional mean \(O(a)\) and conditional variance \(O(a)\). On \(n\le H/a\), its cumulative drift is bounded by a constant depending only on \(H\); the centered martingale has second moment bounded by another such constant. The maximal \(L^2\) inequality therefore makes \(\max_{n\le H/a}R_n^a\) tight uniformly in small \(a\).

Stopped change of measure at the auxiliary alarm gives
\[
V_{a,r}(\delta a^{r/2})
\le \delta\rho^r e^K
+Q_a\!\left(\max_{n\le H/a}R_n^a>K\right)
+Q_a(S_r>H/a).
\tag{G37}
\]
The last term tends to the tail at \(H\) of a rate-\(\rho\) gamma variable with shape \(r\). Choose \(H\) large, then \(K\) large, then \(\delta\) small. This proves (G34), uniformly over the entire capital class.

#### E.5.2. Too few audits before a valid alarm

For any fixed \(m\ge1\) and any bounded sequence \(C_a\),
\[
\sup_{\tau:\,\text{level}\le C_a a^{m/2}}
Q_a(\tau< S_m)\longrightarrow0.
\tag{G38}
\]
Use the same null (G35). On an alarm before \(S_m\), at most \(m-1\) positive audits have occurred. On the same truncated event as in (G37), its likelihood ratio is at most
\[
(\rho/\sqrt a)^{m-1}e^K.
\]
Its \(Q_a\) probability is consequently at most
\[
C_a\rho^{m-1}\sqrt a\,e^K
+Q_a\!\left(\max_{n\le H/a}R_n^a>K\right)
+Q_a(S_m>H/a).
\]
The same successive limits prove (G38). This bound includes time-zero coins and tests without power one.

### E.6. Finite-step dual bound and induction for every capital jump

The base case of (G33) is exact: \(V_{a,0}=F_0\).

Assume (G33) for \(r-1\), and fix \(0<\delta< K<\infty\). Define
\[
\mathcal G_j(\ell)=\sup_{x\ge0}\{F_j(x)-\ell x\},
\qquad
\Phi_{a,r}(u)=F_r(u/a^{r/2}).
\tag{G39}
\]
At a current capital \(u=a^{r/2}x\), \(\delta\le x\le K\), put
\[
\ell=F_r'(x),\qquad
A=-\frac{F_r''(x)}{\rho I}>0,\qquad
y=Y_r(x),\qquad
w=\rho Ay=-\frac{F_r''(x)y}{I},\qquad
v=\frac w\ell.
\tag{G40}
\]
These quantities are continuous and finite on the fixed compact interval; \(\ell\) is bounded away from zero there. Select the single lawful null transition (G35) with \(h=v\sqrt a\). This is feasible for all sufficiently small \(a\), uniformly on the compact interval.

Let \(u_+,u_-,u_A,u_{\bar A},u_H\in[0,1]\) be conditional child-capital means. They satisfy
\[
(p-h)u_+ +(s+h)u_- +ah\,u_A
+a(\rho-h)u_{\bar A}+(1-a)\rho u_H\le u.
\tag{G41}
\]
If there are fresh post-observation coins, Jensen's inequality first bounds the non-audit potential by its value at each child mean. On an audited positive use the induction hypothesis
\[
V_{a,r-1}(u_A)
\le F_{r-1}(u_A/a^{(r-1)/2})+\epsilon_{a,r-1},
\]
and again apply Jensen to the concave \(F_{r-1}\). Thus random child capital, including very large coin jumps, is fully covered by the deterministic-mean calculation that follows.

The expected one-step potential, with the continuation value paid at a first audited positive, obeys
\[
\begin{aligned}
J\le{}&
p\Phi_{a,r}(u_+)+s\Phi_{a,r}(u_-)
+(1-a)\rho\Phi_{a,r}(u_H)\\
&+a\rho F_{r-1}(u_A/a^{(r-1)/2})
+a\rho\epsilon_{a,r-1}.
\end{aligned}
\]
Multiply (G41) by \(\lambda=\ell/a^{r/2}\), discard the nonpositive audited-negative term, and use the conjugates separately for all remaining child values. The result is the *exact*, before Taylor expansion, inequality
\[
\begin{aligned}
J\le{}&\ell x
+p\mathcal G_r(\ell(1-h/p))
+s\mathcal G_r(\ell(1+h/s))\\
&+(1-a)\rho\mathcal G_r(\ell)
+a\rho\mathcal G_{r-1}(w/\rho)
+a\rho\epsilon_{a,r-1}.
\end{aligned}
\tag{G42}
\]
The supremum defining each conjugate ranges over all nonnegative scaled capital, so (G42) controls arbitrary child jumps without any small-jump assumption on a test.

At \(\ell=F_r'(x)\),
\[
\mathcal G_r(\ell)=F_r-xF_r',\qquad
\mathcal G_r''(\ell)=-1/F_r''(x).
\]
The report terms in (G42) have canceling first-order perturbations. Uniform continuity of \(\mathcal G_r''\) on the relevant compact set gives
\[
J\le F_r(x)+
a\left[-\rho\mathcal G_r(\ell)
-\frac{Iw^2}{2F_r''(x)}
+\rho\mathcal G_{r-1}(w/\rho)\right]
+a\rho\epsilon_{a,r-1}+o(a).
\tag{G43}
\]
The remainder is uniform over current \(x\in[\delta,K]\) and every feasible child-capital vector.

Here is the exact dual cancellation. For \(A>0\),
\[
\inf_{t\ge0}\left\{\frac{t^2}{2A}+\mathcal G_{r-1}(t)\right\}
=\sup_{y\ge0}\{F_{r-1}(y)-Ay^2/2\}.
\tag{G44}
\]
To verify it directly, the right-side maximizer has \(t=Ay\) in the concave superdifferential of \(F_{r-1}\) at \(y\). Therefore
\(\mathcal G_{r-1}(t)=F_{r-1}(y)-ty\), which gives equality. For any other \(t\), the conjugate inequality gives a lower bound equal to the right side plus \((t-Ay)^2/(2A)\). This includes \(F_0\)'s kink at one.

Apply (G44) with the \(A\) in (G40), and set \(t=w/\rho\). The optimizer in (G40) achieves the infimum. Equations (G7) and (G44) show that the bracket in (G43) is zero. Hence
\[
J\le \Phi_{a,r}(u)+a\rho\epsilon_{a,r-1}+o(a)
\quad\text{for }\delta a^{r/2}\le u\le Ka^{r/2}.
\tag{G45}
\]

Stop at the first audited positive or the first exit of \(M/a^{r/2}\) from \([\delta,K]\), including an exit caused by a coin. Concavity makes every pure coin step nonincreasing in the potential and adds no error. The number of observation steps before this localization is at most \(S_1\), whose mean under \(Q_a\) is \(1/(a\rho)\). Therefore the accumulated error in (G45) is at most
\[
\epsilon_{a,r-1}+o(1).
\]
Bounded stopping followed by dominated convergence justifies this estimate, because the terminal potential and terminal continuation value are bounded by one.

At a lower capital exit, the remaining value is at most \(V_{a,r}(\delta a^{r/2})\). At an upper exit it is at most one, while the potential is at least \(F_r(K)\). At a first-audit exit the continuation \(V_{a,r-1}\) has already been included. Thus, for \(x\in(\delta,K)\),
\[
\begin{aligned}
V_{a,r}(a^{r/2}x)
\le{}&F_r(x)+\epsilon_{a,r-1}+o(1)\\
&+V_{a,r}(\delta a^{r/2})+1-F_r(K),
\end{aligned}
\tag{G46}
\]
uniformly for \(x\) in any fixed interior compact interval.

First let \(a\downarrow0\), then \(\delta\downarrow0\) and \(K\to\infty\). The induction hypothesis, (G34), and the profile endpoints prove the local one-sided bound. It strengthens to (G33): on a fixed compact interval use a finite grid, monotonicity of \(V_{a,r}\), and continuity of \(F_r\); below a small grid endpoint use (G34); above a large endpoint use \(V_{a,r}\le1\) and \(F_r\to1\). This is a global upper-error estimate, not an assumed two-sided convergence.

The induction closes for every fixed \(r\), without referring to the desired stopping-time lower or upper bound.

### E.7. The stopping-time lower bound for all tests

Let \(\tau\) be any level-\(\alpha_a\), power-one test. Infinite expected cost already satisfies the desired lower bound, so suppose \(\mathbb E_{Q_a}\tau<\infty\).

The audited-positive compensator under (G28) gives
\[
a\rho\,\mathbb E_{Q_a}\tau=\mathbb E_{Q_a}A_\tau.
\tag{G47}
\]
For every nonnegative integer \(A\),
\[
\mathbb E A\ge m+1-\sum_{j=0}^{m}P(A\le j).
\tag{G48}
\]
By (G38), all terms with \(j< m\) are \(o(1)\), uniformly over valid tests.

To control the last term, condition on the history at \(S_m\) and use for the future the lawful iid null
\[
P_0=(p,s,0,a\rho,(1-a)\rho).
\tag{G49}
\]
Until the next audited label it agrees exactly with \(Q_a\) on every non-audit observation and procedural coin. Its conditional probability of alarm by \(N\) before that next audit is bounded above by the envelope \(M^N_{S_m}\). Histories that already alarmed by \(N\) have envelope value one and are included. Therefore
\[
Q_a(\tau\le N,\ \tau< S_{m+1})
\le \mathbb E_{Q_a}M^N_{S_m}
\le V_{a,m}(\alpha_a).
\tag{G50}
\]
Let \(N\to\infty\). Power one and monotone convergence yield the same bound for \(Q_a(\tau< S_{m+1})=Q_a(A_\tau\le m)\).

Combining (G33), (G47)–(G50), and
\(\alpha_a/a^{m/2}\to C\), gives
\[
a\rho\,\mathbb E_{Q_a}\tau
\ge m+1-F_m(C)-o(1).
\tag{G51}
\]
All errors are uniform over valid tests. The single iid law \(Q_a\) is an admissible alternative, so (G51) proves the minimax lower bound in (G5).

### E.8. A causal, null-valid multistage construction

#### E.8.1. A background rule

Allocate
\[
\varepsilon_a=\alpha_a a^{1/4},\qquad
\alpha_a^\circ=\alpha_a-\varepsilon_a
\tag{G52}
\]
to, respectively, a background rule and a shortcut.

Use the report-gated \((m+1)\)-audit foreground and fresh label-thinning fallback of main-text Sections 3–4, with total level at most \(\varepsilon_a\). This is available because its confidence exponent is \(m/2+1/4<(m+1)/2\). More explicitly, with \(L_a=\log(1/a)\), the original bounds permit
\[
N_a=O(L_a/a),\qquad b_a=O(L_a/\sqrt a),
\tag{G53}
\]
a report-martingale bad probability \(\eta_a\) polynomially small with an arbitrarily adequate fixed exponent, and a scaled expected fallback contribution \(o(1)\), uniformly over alternatives. The foreground null audit term is
\(O((\sqrt a L_a)^{m+1})=o(\varepsilon_a)\); half of the background budget can be reserved for the fallback. Its bounded log-factor drift gives a conditional mean \(O(L_a/a)\), while the foreground-survival bound is polynomially small. The rule is power one with finite worst expected cost.

These are direct uses of the original report-gate estimates with fixed audit count \(m+1\), not a new assumption about optimal tests.

#### E.8.2. Clipped controls

For each \(r=1,\ldots,m\) and fixed \(0<\delta< K<\infty\), define
\[
Y_r^{\delta,K}(x)=
\begin{cases}
[Y_r(\delta)/\delta]x,&x<\delta,\\
Y_r(x),&\delta\le x\le K,\\
Y_r(K),&x>K.
\end{cases}
\tag{G54}
\]
This is nondecreasing, globally Lipschitz, and bounded above by \(k_0x\). Let
\[
Y_{r,a}(x)=\max\{Y_r^{\delta,K}(x),a^{1/4}x\},
\qquad \kappa_{r,a}(x)=Y_{r,a}(x)/x
\tag{G55}
\]
for \(x>0\), using the limiting positive slope at zero. For all sufficiently small \(a\),
\[
a^{1/4}\le\kappa_{r,a}\le k_0,
\tag{G56}
\]
and the maps \(Y_{r,a}\) have a common Lipschitz bound depending only on the fixed clips and the finitely many stages.

#### E.8.3. Capital and terminal coin

Start a nonnegative capital at \(M_0=\alpha_a^\circ\). With \(r\) audited positives still needed before the shortcut, put \(x=M/a^{r/2}\) and use the following five factors:
\[
\frac1{1-a\rho}
\left(
1+\frac{\kappa_{r,a}(x)\sqrt a}{Ip},\
1-\frac{\kappa_{r,a}(x)\sqrt a}{Is},\
\frac{\kappa_{r,a}(x)}{\sqrt a},\
0,\
1
\right).
\tag{G57}
\]
On an audited positive reduce \(r\) by one. On an audited negative abandon the shortcut; equivalently its capital is absorbed at zero. At the \(m\)th audited positive alarm with independent probability
\[
R_a=\min(1,M_{S_m}).
\tag{G58}
\]
If that coin fails, disable the shortcut. The final test is the earlier alarm of this shortcut and the background rule.

To check validity over the entire null class, write \(\theta=p-d\) and \(h_1+h_0=\rho-e\), with \(d,e\ge0\). The conditional expectation of the numerator in (G57) is exactly
\[
1-a\rho-\kappa\sqrt a\,d+
e\left(a-\frac{\kappa\sqrt a}{Is}\right).
\tag{G59}
\]
Thus all factors are nonnegative and their mean is at most one whenever
\[
\kappa\ge Is\sqrt a,\qquad \kappa\sqrt a< Is.
\tag{G60}
\]
The bounds in (G56) guarantee (G60) for small \(a\), at every history. Consequently \(M\) is a nonnegative supermartingale under every adaptive null. Predictable feedback and changes of stage are allowed.

Optional sampling and Fatou yield shortcut level at most \(M_0=\alpha_a^\circ\); truncation in (G58) only reduces the risk. The union bound gives total level at most \(\alpha_a\), and the background rule gives power one under every alternative.

### E.9. Baseline reward convergence for the explicit shortcut

Under \(Q_a\), with \(r\) stages remaining and scaled capital \(x=M/a^{r/2}\), the report updates are
\[
x\mapsto\frac{x+\sqrt a\,Y_{r,a}(x)/(Ip)}{1-a\rho},
\qquad
x\mapsto\frac{x-\sqrt a\,Y_{r,a}(x)/(Is)}{1-a\rho}.
\tag{G61}
\]
Still hidden gives \(x/(1-a\rho)\). An audited positive changes stage to \(r-1\), and its capital in the next stage's units is
\[
x_{\rm next}=\frac{Y_{r,a}(x)}{1-a\rho}.
\tag{G62}
\]
This equation is the reason the factor \((\rho I)^{m/2}\) in (G5) depends on the stage count; the next stage's argument is not silently rescaled in the recursion.

For fixed clips, the conditional first two report moments and the audit probability imply the limiting generator, before absorption at \(r=0\),
\[
\begin{aligned}
\mathcal L\varphi(x,r)
={}&\rho x\varphi_x(x,r)
+\frac{[Y_r^{\delta,K}(x)]^2}{2I}\varphi_{xx}(x,r)\\
&+\rho\{\varphi(Y_r^{\delta,K}(x),r-1)-\varphi(x,r)\}.
\end{aligned}
\tag{G63}
\]
Here the report innovation before normalization has exact mean zero and variance \(aY_{r,a}(x)^2/I\). The next-stage jump has probability \(a\rho\); its correction \(1/(1-a\rho)\) vanishes in the limit. Cross terms between the audit count and localized report increments are \(o(a)\).

A direct localized martingale-problem argument justifies convergence for this explicit process. On bounded state intervals, Taylor expansion gives (G63) uniformly. The controls are globally Lipschitz with linear growth. A quadratic Lyapunov bound for the discrete chain, using \(Y_{r,a}\le k_0x\) and at most \(m\) stage jumps, bounds second moments and the upper-exit probability on each fixed scaled horizon. These bounds give tightness. Every subsequential limit solves (G63); its law is unique by interlacing the Lipschitz diffusions with an independent rate-\(\rho\) Poisson clock. Thus the whole chain converges. The limiting process, conditional on a stage start, follows (G25) with clipped \(Y\) for an independent exponential time, then resets to \(Y_r^{\delta,K}(X_E)\).

The terminal reward \(F_0\) is bounded and continuous. The scaled time of the \(m\)th audit has a gamma limit, so truncating at a fixed scaled horizon and then sending that horizon to infinity loses uniformly vanishing probability. It follows that
\[
\mathbb E_{Q_a}R_a
\longrightarrow F_m^{\delta,K}(C),
\tag{G64}
\]
where the right side is the terminal reward of these \(m\) clipped stages.

As \(\delta\downarrow0\) and \(K\to\infty\),
\[
F_m^{\delta,K}(C)\longrightarrow F_m(C).
\tag{G65}
\]
To verify this without a global Lipschitz assertion about the original feedback, couple clipped and original diffusions using the same Brownian paths and exponential clocks. They agree while the state remains in their common compact region. The original process is positive, nonexplosive and has only finitely many positive resets before termination. On any fixed time horizon its probability of leaving an expanding sequence of such compact regions tends to zero. Terminal rewards are bounded by one. Then remove the time horizon using the gamma tail. Equation (G27), iterated stage by stage, identifies the untruncated reward with \(F_m(C)\).

This order of limits suffices for the minimax upper bound. If a single family of tests is desired, choose clips by a slow diagonal sequence, with \(a\) small enough for every finite validity and monotonicity condition of that clip. No uniform-in-clip diffusion assertion is required.

### E.10. Transfer to every adaptive alternative

The preceding iid reward calculation must still be compared with the worst adaptive alternative. This step extends the observable-category coupling of the first-corner proof to the \(m\) stages.

Write at a current alternative history
\[
x_s=\theta_s-(p+\rho)\ge0,\qquad
u_s=\rho-h_{1s}\ge0,\qquad
v_s=h_{0s}\in[0,u_s].
\]
Its five probabilities are
\[
(p+x_s+u_s,\ s-x_s-v_s,\ a(\rho-u_s),\
av_s,\ (1-a)(\rho-u_s+v_s)).
\tag{G66}
\]
Starting with an iid baseline category of law \(Q_a\), generate this conditional law using the following probability transfers:

- reported negative to reported positive, mass \(x_s\);
- reported negative to audited negative, mass \(av_s\);
- reported negative to still hidden, mass \((1-a)v_s\);
- audited positive to reported positive, mass \(au_s\);
- still hidden to reported positive, mass \((1-a)u_s\).

They are feasible because \(x_s+v_s\le s\) and \(u_s\le\rho\). Recursion over histories gives the desired adaptive law while the baseline categories remain iid.

For fixed stage \(r\), every capital-update map in (G57) is nondecreasing in its incoming capital when \(a\) is small enough for the fixed clip. The reported-negative map is nondecreasing because the Lipschitz constant \(L_{\delta,K}\) of \(Y_{r,a}\) satisfies \(L_{\delta,K}\sqrt a< Is\); the other maps use the monotonicity of \(Y_{r,a}\) directly. All listed category transfers increase capital except the two designated downward transfers
\[
\mathrm{AP}\longrightarrow\mathrm{RP},
\qquad
\mathrm{RN}\longrightarrow\mathrm{AN},
\tag{G67}
\]
whose total conditional probability is
\[
a(u_s+v_s)\le2au_s.
\tag{G68}
\]
Absent the first transfer, actual and baseline audit counts and audit times agree. Absent the second as well, an actual surviving shortcut has capital at least as large as the baseline shortcut at every common stage. Use the same terminal uniform coin at the \(m\)th positive audit. Failure of the actual coin then implies failure of the baseline coin.

Let
\[
D_n=\sum_{s\le n}(R_s-p),\qquad
M_n^{\rm rep}=\sum_{s\le n}(R_s-r_s),\qquad
\mathcal E_a=\{\max_{n\le N_a}|M_n^{\rm rep}|< b_a\},
\]
where \(R_s\) is the reported-positive indicator and \(r_s\) its conditional mean. The background rule gives \(P(\mathcal E_a^c)\le\eta_a\). On \(\mathcal E_a\) its audit gates are open. On a path where the combined rule is still alive through \(n\le N_a\), its report boundary has not been crossed, and
\[
\sum_{s\le n}u_s
\le\sum_{s\le n}(x_s+u_s)
=D_n-M_n^{\rm rep}<2b_a.
\tag{G69}
\]

Define the predictable retained-event indicator
\[
J_s=\mathbf1\!\left\{\sum_{j< s}u_j\le2b_a\right\}.
\]
The bad event is that, at some foreground time \(s\le N_a\), \(J_s=1\) and either downward transfer in (G67) occurs. The sum of conditional probabilities of these retained transfers is at most
\[
2a(2b_a+\rho).
\tag{G70}
\]
On a surviving path in \(\mathcal E_a\), (G69) ensures that all relevant downward transfers are included by the mask.

Define the baseline comparison rule \(\sigma_a\): stop at \(S_m\) if the baseline terminal coin succeeds, and otherwise at \(S_{m+1}\). On \(\mathcal E_a\) and in the absence of any masked downward transfer, for every \(n\le N_a\),
\[
\{\text{actual combined rule survives through }n\}
\subseteq\{\sigma_a>n\}.
\tag{G71}
\]
Indeed audit times then agree on the surviving prefix. If \(m\) audits have occurred, actual capital dominates baseline capital and the failed actual terminal coin forces baseline failure. If \(m+1\) audits have occurred, the open-gate background rule has already stopped. These facts cover all stages; there is no assertion of unconditional stochastic dominance between category laws.

Integrating the survival comparison yields
\[
a\sup_Q\mathbb E_Q(\tau_a\wedge N_a)
\le a\mathbb E_{Q_a}\sigma_a
+aN_a[\eta_a+2a(2b_a+\rho)]
=a\mathbb E_{Q_a}\sigma_a+o(1).
\tag{G72}
\]
The error vanishes since \(aN_a=O(L_a)\), \(ab_a=O(\sqrt a L_a)\), and \(m,\delta,K\) are fixed. The scaled tail contribution beyond \(N_a\) is bounded by the background fallback contribution and is \(o(1)\) uniformly over all alternatives.

Finally, the waiting time from \(S_m\) to \(S_{m+1}\) is independent of the first \(m\) audit histories and the terminal coin, with mean \(1/(a\rho)\). Hence exactly
\[
a\mathbb E_{Q_a}\sigma_a
=\frac{m+1-\mathbb E_{Q_a}R_a}{\rho}.
\tag{G73}
\]
Use (G64), then (G65), in (G72)–(G73). This proves
\[
\limsup_{a\downarrow0}aT_a(\alpha_a)
\le\frac{m+1-F_m(C)}{\rho}.
\]
Together with (G51), it proves (G5).

### E.11. Endpoint geometry of the complete profile family

The following are sequential limits of the functions just constructed. They do not enlarge the joint-limit quantifiers in Theorem G.

#### E.11.1. Small coefficient: increasing logarithmic degree

For every fixed \(m\ge1\),
\[
\boxed{\displaystyle
f_m(z)\sim
\frac{z[\log(1/z)]^m}{2^{m/2}m!}
\quad(z\downarrow0).}
\tag{G74}
\]
The associated derivative statements are
\[
f_m'(z)\sim c_m[\log(1/z)]^m,\qquad
f_m''(z)\sim-\frac{m c_m}{z}[\log(1/z)]^{m-1},
\qquad c_m=\frac1{2^{m/2}m!}.
\tag{G75}
\]
For \(m=1\) these follow directly from (G14). Suppose they hold for \(m-1\). Then
\[
-y\frac{f_{m-1}''(y)}{f_{m-1}'(y)}
\sim\frac{m-1}{\log(1/y)}\longrightarrow0.
\]
Equation (G17) implies \(x(y)\sim y/\sqrt2\). Equation (G20) then gives
\[
f_m''(x)
=-\frac{f_{m-1}'(y(x))}{y(x)}
\sim-\frac{c_{m-1}}{\sqrt2 x}[\log(1/x)]^{m-1}.
\]
Integration first from \(x\) to a fixed small point and then from zero to \(x\) gives (G75) and (G74), with
\(c_m=c_{m-1}/(\sqrt2 m)\). Both integrations have elementary comparison proofs using \(1\pm\varepsilon\) bounds on the displayed asymptotic; \(\int_x^{x_0}t^{-1}[\log(1/t)]^{m-1}dt\sim[\log(1/x)]^m/m\), and \(\int_0^x[\log(1/t)]^m dt\sim x[\log(1/x)]^m\). The derivative ratio needed for the next induction step follows from the same formulas.

#### E.11.2. Large coefficient: Gaussian, exponential and stretched exponential tails

For every fixed \(m\ge1\),
\[
\boxed{\displaystyle
\log(1-f_m(z))
\sim -(m!)^{1/m}z^{2/m}
\quad(z\to\infty).}
\tag{G76}
\]
In particular, the first profile has a Gaussian-small deficit, the second an exponential-small deficit, and subsequent profiles have stretched-exponential deficits. These are different profile geometries, not simply a change in the number of required audits.

Here is a derivative-controlled proof. Let
\[
\beta_n=2/n,\qquad b_n=(n!)^{1/n}.
\]
The induction statements are
\[
-\log f_n'(y)\sim b_ny^{\beta_n},
\qquad
-y\frac{f_n''(y)}{f_n'(y)}
\sim b_n\beta_n y^{\beta_n}.
\tag{G77}
\]
For \(n=1\), \(f_1''(y)=-e^{1/2-y^2}\) at large \(y\), and
\[
f_1'(y)=e^{1/2}\int_y^\infty e^{-t^2}\,dt
\sim\frac{e^{1/2-y^2}}{2y},
\]
so (G77) holds.

Let \(m=n+1\). By (G17) and (G77),
\[
x(y)^2\sim
\frac{b_n\beta_n}{\beta_n+2}y^{\beta_n+2}
=\frac{b_n}{m}y^{2m/n}.
\tag{G78}
\]
Put \(h_m(x)=-f_m''(x)>0\). Its parameterization is
\[
h_m(x(y))=\frac{f_n'(y)}y.
\]
Differentiating (G17) produces the useful exact identity
\[
\frac{d}{dx}\log h_m(x)
=-\frac{2x}{y(x)^2}.
\tag{G79}
\]
Equations (G77)–(G79) imply
\[
-\log h_m(x)\sim b_m x^{\beta_m},\qquad
-\frac{h_m'(x)}{h_m(x)}
\sim b_m\beta_m x^{\beta_m-1},
\tag{G80}
\]
where
\[
b_m^m=m\,b_n^n=m!.
\]

Since \(f_m'(\infty)=0\),
\[
f_m'(x)=\int_x^\infty h_m(t)\,dt
\sim\frac{h_m(x)}{b_m\beta_m x^{\beta_m-1}}.
\tag{G81}
\]
This last tail estimate follows directly by differentiating its proposed denominator: if \(q(x)=b_m\beta_m x^{\beta_m-1}\), then
\[
\left(\frac{h_m(x)}{q(x)}\right)'
=\frac{h_m(x)}{q(x)}
\left(\frac{h_m'(x)}{h_m(x)}-\frac{\beta_m-1}{x}\right)
\sim-h_m(x).
\]
Both tails vanish, so integration comparison (or l'Hôpital's rule) proves (G81). It implies (G77) at index \(m\).

Applying the same tail argument once more to
\(1-f_m(x)=\int_x^\infty f_m'(t)\,dt\) gives a logarithm equivalent to \(-b_mx^{\beta_m}\). This proves (G76).

In physical coefficient units, (G76) says
\[
\log\!\left[
\rho\,\lim_{a\downarrow0}aT_a(Ca^{m/2})-m
\right]
\sim-\rho I(m!)^{1/m}C^{2/m}
\quad(C\to\infty),
\tag{G82}
\]
where the inner limit is taken first. Formula (G74) analogously describes the approach to the \((m+1)/\rho\) plateau as \(C\downarrow0\).

### E.12. What is proved, and what is not

The proof consists of three separate closures:

1. A unique recursive profile is constructed by finite-dimensional optimization and one-dimensional quadratures, including its analytic endpoints.
2. Every discrete valid test is bounded through a conditional-risk capital and an exact conjugate inequality; arbitrary coin and capital jumps are controlled before expansion. The global one-sided induction is obtained without assuming convergence of the full class of tests.
3. A concrete predictable multistage capital rule attains the profile, and a masked observable-category coupling transfers its expected-cost improvement to every adaptive alternative.

The hierarchy theorem holds separately for each fixed \(m\). It does not assert uniformity as \(m\to\infty\), finite-\(a\) exact minimax optimality, an unrestricted critical-coefficient sequence \(C(a)\), a positive or negative report gap, or label-dependent recovery rates. Those are separate questions.

The endpoint results (G74) and (G76) quantify additional structure of the exact family after the theorem's limit has been taken. Their proofs are included rather than inferred from numerical curves. No simulation, floating-point certificate or unproved diffusion complete-class statement is used in Theorem G.

## References


[1] *Sparse Audits under Adversarial Missingness: Sharp information asymptotics and the statistical cost of discarding provenance*. Predecessor research manuscript, 24 November 2026, §§7–8 and 10. The exact manuscript inspected has SHA-256 `d3e17f42c0151bd56fb8a8bce43d07c46f608a403668c7c6392048fd42d33b0c`; this citation identifies the inspected manuscript and does not assert formal journal publication.

[2] Anonymous ICLR 2027 submission 24926. *How Many More Labels Are Needed? Minimax Evaluation under Selective Labels*. OpenReview forum \(\texttt{GbjWLX2uUE}\). The pinned corpus revision is \(\texttt{4c9e09931a7814d7500630ffd064b74f1c01bcf3}\), with the original OpenReview note and complete 54-page PDF text. [OpenReview](https://openreview.net/forum?id=GbjWLX2uUE) · [Pinned note archive](https://huggingface.co/datasets/latkes/ai-research-index-iclr-openreview/blob/4c9e09931a7814d7500630ffd064b74f1c01bcf3/raw/iclr2027.jsonl) · [Pinned full-text archive](https://huggingface.co/datasets/latkes/ai-research-index-iclr-openreview/blob/4c9e09931a7814d7500630ffd064b74f1c01bcf3/extracted_text/iclr-2027/iclr-2027.jsonl)

[3] Anonymous ICLR 2027 submission. *Audited Partial Identification for Off-Policy Evaluation under Nonignorable Feedback*. OpenReview forum \(\texttt{MXy9kwESeo}\). The same corpus revision preserves its complete 47-page text. [OpenReview](https://openreview.net/forum?id=MXy9kwESeo) · [Pinned full-text archive](https://huggingface.co/datasets/latkes/ai-research-index-iclr-openreview/blob/4c9e09931a7814d7500630ffd064b74f1c01bcf3/extracted_text/iclr-2027/iclr-2027.jsonl)

[4] M. Kato and K. Nakagawa. *Sequential Audit Sampling for Finite Populations with Exact and Simulation-based Guarantee*. Appendix B.4. [arXiv:2604.06116v2](https://arxiv.org/pdf/2604.06116v2)

[5] S. Lalley. *Brownian Motion*. §5.3, Example 2 and Exercise 8. [Lecture notes](https://galton.uchicago.edu/~lalley/Courses/385/BrownianMotion.pdf#page=25)


[6] M. Fauß, A. M. Zoubir and H. V. Poor. *Minimax optimal sequential hypothesis tests for Markov processes*. Annals of Statistics 48(5), 2599–2621 (2020). [DOI](https://doi.org/10.1214/19-AOS1899). The author manuscript arXiv:1811.04286v2 supplies the full theorem comparison in Sections 2.3–2.4 and 5–7.

[7] E. Ekström and Y. Wang. *Stopping problems with an unknown state*. Journal of Applied Probability 61(2), 515–528 (2024). [DOI](https://doi.org/10.1017/jpr.2023.52). Comparison uses the author manuscript arXiv:2206.10973v1, especially Sections 5 and 7.


[8] A. Ramdas, J. Ruf, M. Larsson and W. M. Koolen. *Admissible anytime-valid sequential inference must rely on nonnegative martingales*. [arXiv:2009.03167v3](https://arxiv.org/abs/2009.03167v3). Theorem 18, Section 6.3 and Proposition 23. The cited version supplies the representation comparison.

[9] B. Rudloff and I. Karatzas. *Testing composite hypotheses via convex duality*. Bernoulli 16(4), 1224–1239 (2010). [DOI](https://doi.org/10.3150/10-BEJ249). The comparison uses Sections 2–4 of the 2008 [author manuscript](https://www.math.columbia.edu/~ik/RudKar.pdf); publication metadata refer to the journal article.
