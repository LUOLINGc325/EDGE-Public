# Exact spectral closure and generic indexability decisions for MAP age-of-incorrect-information control

## Abstract

Discounted observation control of a binary Markov source has a countably infinite information state: the last observed symbol and the elapsed observation age. Finite age truncation does not in general identify all optimal actions, especially at a critical observation fee. We prove an exact finite-representation theorem for a broader class of finite-reset age-drift arms whose costs and reset probabilities are eventually real exponential polynomials. A two-step zero test for a scalar Bellman recursion shows that each row has an optimal action selector that is eventually periodic with period at most two, including repeated roots, coefficient cancellations, and action ties. For algebraic input this gives a terminating exact policy-verification and optimization algorithm; rational input with rational spectral bases has rational optimal values. We also compute the complete fee interval on which any proposed finite-prefix, periodic-tail policy is optimal.

For binary MAP estimation, the theorem covers every irreducible transition matrix, every positive observation-success probability, every discount below one, every real fee, and deterministic alternation. For a mixing source there is a unique critical fee, algebraic and effectively computable for algebraic input, outside which all sufficiently old states use the same strict action. On compact fee intervals avoiding this point, only finitely many affine value pieces occur. Independently, an explicit age bound makes every older state's passive-optimal set strictly increasing with the fee. Combining these facts yields a finite, necessary-and-sufficient indexability decision on the explicitly testable class with no action tie in the remaining finite prefix at the critical fee. We prove that this decision domain contains an open dense full-measure subset of the four-dimensional physical parameter space, with decidable membership for algebraic input. The proof places critical ties inside countably many nonzero rational-polynomial zero sets. The exceptional critical-prefix tie surfaces are not fully classified.

The control and conditional decision theory also applies to any finite irreducible aperiodic reversible Markov source with a unique stationary MAP symbol. We give source-dependent sufficient conditions, complete indices for symmetric and identical-row sources, a fully certified all-fee indexable example with nonthreshold optimal policies, strict nonindexability even with perfectly reliable observations, and a four-parameter high-discount failure region. A rational two-mode example with a nonreal conjugate pair forces both strict actions in every arithmetic subsequence, showing that the general periodic-selector theorem cannot be extended to unrestricted nonreal spectra.

## 1. Model, conventions, and relation to earlier work

Let the information states be \((i,n)\), where \(i\in\{1,\ldots,m\}\) and \(n\geq1\). A passive action advances to \((i,n+1)\). An active action succeeds with probability \(s\in(0,1]\), independently of the physical process; on success the next state is \((j,1)\) with probability \(r_i(n)_j\). On failure it also advances to \((i,n+1)\). The vectors \(r_i(n)\) are probability vectors. Write \(\eta=1-s\) and \(\beta\in(0,1)\) for the discount. The passive cost is a bounded real number \(g_i(n)\), and the active cost is \(\eta g_i(n)+W\). The real number \(W\) is an activation fee. Subtracting \(W/(1-\beta)\) from every value converts it to an equal passivity subsidy without changing an optimal action.

The optimal discounted value is the unique bounded solution of

\[
V_i(n)=\min\{g_i(n)+\beta V_i(n+1),\
\eta g_i(n)+W+\beta\eta V_i(n+1)+\beta s r_i(n)\cdot v\},
\qquad v_j=V_j(1).                                      \tag{1}
\]

This follows from the usual discounted contraction on bounded sequences. Stationary deterministic optimal selectors exist. Our complete optimal-action convention includes passive at every tie. Define

\[
\Psi_i(n;W)=Q_1-Q_0
=W-sg_i(n)+\beta s\{r_i(n)\cdot v-V_i(n+1)\}.             \tag{2}
\]

Passive is optimal exactly when \(\Psi_i(n;W)\geq0\). Indexability means that these passive-optimal sets increase from the empty set to the whole state space as \(W\) increases. It does not assert optimality of a multi-arm Whittle policy.

For binary age of incorrect information (AoII), put

\[
P=\begin{pmatrix}1-p&p\\q&1-q\end{pmatrix},\quad
p,q\in(0,1],\quad r_i(n)=e_iP^n.                         \tag{3}
\]

A successful observation reveals the source in the current slot and sets its current AoII to zero. The source then moves according to \(P\). The estimator is MAP, with every tie resolved in favor of symbol 0. The scalar cost \(g_i(n)\) is expected consecutive mismatch age, not instantaneous error probability. These conventions are the reduced model in Zanni, Assaad, and Soleymani [ZA26]. That paper already gives the information-state reduction, regenerative linear systems, truncation bounds, and the sufficient condition \(\beta\leq1/(1+s)\); it explicitly warns that indexability can fail outside its sufficient regime. We do not claim to discover that general possibility.

Exact finite-prefix and stationary-tail methods also have substantial antecedents. Feinberg and Shwartz [FS94] treat finite MDPs with weighted positive discounted criteria, including optimal-action sets. Carmon and Shwartz [CS09] prove eventual stationarity for exponentially representable discounting. Their time coordinate is an external time, whereas here the age coordinate is restarted and the continuation values at all reset states are unknown and coupled. Their theorems and standard real-mode dominance are relevant ingredients, not new claims of this paper. The results below provide self-consistent closure for this age-reset model, allow polynomial factors from repeated roots, locate a common critical fee without assuming indexability, and turn that closure into a finite indexability decision on an explicitly testable open dense full-measure binary parameter class. A reversible finite-state application retains the full AoII history through a transient joint-moment system. The exact algorithm is not claimed to have polynomial complexity.

The discounted countable-state simplex method of Lee, Epelman, Romeijn, and Smith [LERS17] supplies an important broader algorithmic comparison: it has finite work per iteration and asymptotic value convergence. Our finite termination is restricted to the spectral reset class. Liu [L25] and Liu and Jia [LJ26] use first-crossing and regenerative representations for partially observable bandits; their spectral analysis and lookahead methods do not themselves supply the unrestricted optimal-selector theorem proved here. Niño-Mora and Pellitero García [NMP26] exhibit infinitely many affine fee pieces accumulating at a limit price in a particular threshold-indexable model. Thus the phenomenon of one accumulation price is not new by itself. The point here is its derivation for the present potentially nonindexable, erasure-affected control problem and its use in a finite decision theorem.

Liyanaarachchi, Ulukus, and Akar [LUA26] already connect reversible-source real spectra to finitely staged MAP estimation, and contrast it with oscillatory nonreal spectra, in a continuous-time freshness model. We do not claim that spectral observation as new. Cosandal, Ulukus, and Akar [CUA26] study general discrete-time MAP AoII with reliable observations, a bounded waiting-time SMDP for zero delay, and a belief-based numerical approach for unit delay. The reversible-source result below concerns the coupled optimal Bellman action selector with erasures, exact unbounded-age control, and fee decisions; it retains the joint AoII moments rather than only the MAP prediction path.

## 2. Scalar Bellman closure and the two-step zero test

Set

\[
h(x)=\min\{x,\eta x\},\quad
y_i(n)=g_i(n)+\beta V_i(n+1)-\beta r_i(n)\cdot v-W/s.
\]

The function \(h\) is increasing, positively homogeneous, and 1-Lipschitz; every secant slope lies in \([\eta,1]\). Direct substitution into (1) gives

\[
V_i(n)=\beta r_i(n)\cdot v+W/s+h(y_i(n)),\qquad
\Psi_i(n;W)=-s y_i(n),                                  \tag{4}
\]

\[
y_i(n)=f_i(n;W)+\beta h(y_i(n+1)),\quad
f_i(n;W)=g_i(n)+\beta[\beta r_i(n+1)-r_i(n)]\cdot v
                    -(1-\beta)W/s.                     \tag{5}
\]

For fixed \(v,W\), (5) is a scalar contraction in each row. This transformation does not assume that the reset vector is independent of age.

**Lemma 1 (two-step zero test).** Let \(f_n\) be any bounded real sequence and let \(y_n=f_n+\beta h(y_{n+1})\) be its unique bounded solution. Put

\[
d_n=f_n+\beta h(f_{n+1}).                               \tag{6}
\]

On either parity, if all sufficiently late \(d_n\) are nonnegative, the corresponding \(y_n\) are nonnegative. If these \(d_n\) are strictly positive, then \(y_n\geq d_n\gt 0\). The reversed statements hold for nonpositive and negative values. If \(d_n\) is identically zero on a parity tail, then \(y_n\) is identically zero on that parity tail.

*Proof.* On one parity the equation is

\[
y_n=T_n(y_{n+2}),\qquad
T_n(x)=f_n+\beta h(f_{n+1}+\beta h(x)).                  \tag{7}
\]

Each \(T_n\) is increasing and \(\beta^2\)-Lipschitz, with \(T_n(0)=d_n\). If \(d_n\geq0\), finite backward compositions starting at zero stay nonnegative. Since \(f\) is bounded, the infinite parity-tail operator is a contraction on bounded sequences, and these compositions converge to its unique fixed point. This proves nonnegativity. Substitution in (7) proves the strict inequality. Reversing the order proves the negative case. If every \(d_n=0\), the zero sequence is the unique bounded fixed point. The restriction to a tail is harmless: its future evolution does not use earlier indices. ∎

An **eventual real exponential polynomial** is a sequence that, after a specified finite prefix, is a finite sum

\[
u_n=\sum_{j=1}^J P_j(n)\lambda_j^n,                    \tag{8}
\]

where the \(\lambda_j\) are real and the \(P_j\) are real polynomials. We require the represented sequence to be bounded. Equal bases are combined. Bases 0 contribute only a finite exception, and are removed before reasoning about a tail. Bounded terms with base \(1\) or \(-1\) have no surviving positive polynomial degree after combination. The period-two splitting of (8) has nonnegative bases, so the largest surviving base and then the largest polynomial degree determine its eventual sign. A parity is either eventually strictly positive, eventually strictly negative, or identically zero.

**Theorem 2 (exact spectral tail closure).** If each component of \(r_i(n)\) and each \(g_i(n)\) is an eventual real exponential polynomial, then, at every real fee \(W\), the complete optimal-action set is eventually constant on each parity in each row. In particular there exists a stationary deterministic optimal selector with a finite prefix and a tail of period dividing two.

*Proof.* Fix the actual optimal reset vector \(v\). Formula (5) makes \(f_i(n;W)\) an eventual real exponential polynomial. Its two parity signs stabilize, possibly at zero. Consequently \(h(f_i(n+1;W))\) uses a fixed linear coefficient on each sufficiently late parity; at a zero input either coefficient gives zero. Thus each parity of (6) is again a real exponential polynomial. Its eventual strict sign or identical zero is decided by the first surviving ordered mode. Lemma 1 gives exactly the corresponding sign of \(y\). By (4), negative \(y\) permits only passive, positive \(y\) permits only active, and zero permits both actions. This proves the assertion about action sets and permits a period-two selector by choosing passive on a tied tail. No strict limiting Bellman gap is assumed. Equal-magnitude modes, repeated roots, and cancellations are covered by combining the exponential polynomials before taking their sign. ∎

The statement concerns the existence of a canonical selector and the eventual action sets. It does not say that every optimal selector is periodic: arbitrary choices between tied actions may be nonperiodic.

## 3. Effective exact optimization and complete policy-fee intervals

Here inputs have finite descriptions. In the algebraic version, the prefix data, spectral bases, polynomial coefficients, \(s,\beta,W\) are real algebraic numbers with exact arithmetic and order tests. The rational version uses rational data and rational spectral bases. The hypotheses that reset vectors are probabilities and the costs are bounded are part of the model; they can also be checked from the same finite sign tests when supplied in the indicated representation.

**Lemma 3 (effective tail sign and ratio extrema).** A real exponential polynomial with algebraic data has an effectively computable parity cutoff beyond which its sign is strict and fixed, or it is identically zero. One can decide its nonnegativity at every integer age. If \(a_k,b_k\) are exponential polynomials with nonnegative algebraic bases, then the extended-real supremum and infimum of \(-a_k/b_k\) over integer indices where \(b_k\) has either specified strict sign are effectively computable algebraic values or infinities.

*Proof.* After combining bases on a parity, let the dominant term be \(P(k)\lambda^k\), with leading coefficient \(c\neq0\) and degree \(d\). Choose an explicit integer cutoff making the lower-degree part of \(P(k)\) smaller in magnitude than \(|c|k^d/4\). For every smaller positive base \(\mu\), bound its polynomial by \(C k^D\). A computable cutoff makes
\(C k^{\max(D-d,0)}(\mu/\lambda)^k\) smaller than the remaining dominance margin for all subsequent \(k\). To certify the whole tail, first choose a cutoff where the successive-term ratio
\((1+1/k)^{\max(D-d,0)}\mu/\lambda\leq1\), then increase it until the bound is small enough. All comparisons are algebraic; existence follows from geometric decay. A zero dominant base is only a finite exception. Checking the finite prefix completes the sign decision.

Apply this procedure to \(b_k\). On its eventual strict-sign tail, the successive difference of \(-a_k/b_k\) has numerator
\(a_k b_{k+1}-a_{k+1}b_k\) and denominator \(b_kb_{k+1}\gt 0\). The numerator is another exponential polynomial, so the ratio is eventually monotone or constant. Its extended-real limit is obtained from the dominant bases and polynomial degrees of numerator and denominator. The extremum is therefore the appropriate limit or one of finitely many preceding values. Zeros of \(b_k\) are checked separately, or form an identical-zero tail. ∎

**Theorem 4 (terminating exact optimizer).** For the model of Theorem 2 with algebraic input, a terminating algorithm returns the exact optimal reset values, an exact finite-prefix/period-two optimal policy, and a finite representation of all optimal-action sets. The returned data are algebraic. With rational data and rational spectral bases they are rational.

*Proof and algorithm.* Enumerate common finite prefix lengths and every binary action choice on the prefixes and two tail phases of each row. Each candidate is a genuine stationary policy on all ages. Evaluate it by conditioning on the next successful observation. The resulting equations are

\[
v=A+Bv.                                                 \tag{9}
\]

Here \(B\) is a nonnegative discounted next-reset matrix. Its row sums are at most \(\beta\), since a next reset enters the value at least one discounted transition later. It follows that \(I-B\) is invertible. Prefix costs are finite sums. In a periodic tail, geometric-polynomial sums have denominators of the form \((1-c\lambda)^k\), with \(|c|\lt 1\); their values remain in the input algebraic field. Thus (9) can be solved exactly. This also proves boundedness and uniqueness of the evaluated policy value.

One now checks every prefix Bellman inequality. The evaluated tail values and gaps, on each parity, are exponential polynomials, so Lemma 3 checks every tail inequality, including equality. A candidate passing these checks satisfies (1) at all states and is globally optimal by contraction. Every candidate check terminates. Theorem 2 guarantees that at least one enumerated candidate passes, hence the search terminates. Once an optimal value is known, applying the same finite sign procedure to its gaps describes all optimal actions, including any finite exceptional ties and tied parities. ∎

For the binary two-mode case the evaluation can be made particularly short. Suppose \(n=N+2k+r\), \(r=0,1\), and a common mode is \(z^k\). Write \(\alpha_r=1-sa_r\), \(q_r=\beta\alpha_r\), and
\(b_r(k)=\alpha_r g_r(k)+Wa_r+\beta s a_r r_r(k)\cdot v\).
For each mode the value coefficients are exactly

\[
V_0[z]=\frac{b_0[z]+q_0b_1[z]}{1-q_0q_1z},\qquad
V_1[z]=\frac{b_1[z]+q_1z b_0[z]}{1-q_0q_1z}.             \tag{10}
\]

The factor \(z\) in the second numerator accounts for the next parity cycle. Equal roots are merged before testing signs. Root 0 affects only its first parity sample.

**Theorem 5 (exact optimality interval of a proposed policy).** For any finite-prefix/period-two policy in the algebraic spectral model, its set of fees at which it is globally optimal is an effectively computable closed interval, allowing the empty set, a singleton, and unbounded endpoints. Its finite endpoints are algebraic, and are rational for rational data and bases.

*Proof.* For a fixed policy, its value is affine in \(W\), because the transitions do not depend on the fee. Every directed Bellman inequality is \(a_x+b_xW\geq0\), with the direction chosen according to the proposed action. Their intersection is a closed interval. Prefix constraints are finite. On each tail parity, \(a_k,b_k\) are exponential polynomials with nonnegative bases. A constraint with \(b_k\gt 0\) is a lower fee bound and one with \(b_k\lt 0\) an upper fee bound. Lemma 3 computes the required suprema and infima. If \(b_k=0\), the constraint is checked directly. This yields exact endpoints, including limiting constraints approached but not attained at any finite age. The intersection is sufficient as well as necessary by Bellman verification. ∎

These are existence and termination results. Enumerating policies may be expensive, and no polynomial running-time, uniform small controller size, or efficiency for arbitrary algebraic input is asserted. In practice an approximate policy may propose a short candidate, but exact verification, rather than the approximation, establishes correctness.

## 4. Complete binary MAP model reduction, including boundaries

Write

\[
\rho=1-p-q,\quad \pi_0=q/(p+q),\quad \pi_1=p/(p+q),\quad
x_i(n)=\pi_0+(\mathbf1_{i=0}-\pi_0)\rho^n.              \tag{11}
\]

The MAP estimate is 0 exactly when \(x_i(n)\geq1/2\). If \(k_i(n)\) is the other state, direct propagation of the joint source/AoII moment gives

\[
g_i(0)=0,\qquad
g_i(n)=\min\{x_i(n),1-x_i(n)\}
       +P_{k_i(n-1),k_i(n)}g_i(n-1).                    \tag{12}
\]

At \(n=1\) the previous wrong-state choice does not matter because \(g_i(0)=0\). Equation (12) follows because the mismatch age is positive only in the wrong-source coordinate; a source transition carries that existing age to the next wrong coordinate, and the new mismatch probability contributes one additional unit. It preserves the full error-history cost.

If \(p\neq q\), then \(|\rho|\lt 1\), including the boundaries with exactly one of \(p,q\) equal to 1. There is a finite MAP-stabilization time. With stationary MAP state \(r\), wrong state \(k=1-r\), \(t=P_{kk}\lt 1\), and \(c_i=\mathbf1_{i=k}-\pi_k\), its tail is

\[
g_i(N+j)=L+A_i t^j+B_i\rho^j,\quad
L=\frac{\pi_k}{1-t},\quad
B_i=\frac{c_i\rho^{N+1}}{\rho-t},\quad
A_i=g_i(N)-L-B_i.                                      \tag{13}
\]

Take \(N\) so that the MAP state at \(N\) and every later time is \(r\). The denominator \(\rho-t\) is a negative transition probability and is nonzero. A sufficient exact stabilization test is
\(2|\mathbf1_{i=0}-\pi_0||\rho|^N\lt |2\pi_0-1|\) for both rows. Earlier equality is resolved by the prescribed tie convention and causes no problem. Formula (13) follows by substituting it in \(g_i(n+1)=t g_i(n)+\pi_k+c_i\rho^{n+1}\). At root 0 use the finite-exception convention; alternatively the identical-row formula below avoids division by \(\rho\) entirely.

If \(p=q=a\in(0,1)\), set \(\epsilon=\min(a,1-a)\), \(t=1-\epsilon\), and \(u=1-2\epsilon\). Both rows have the same cost

\[
g_n=\frac{1-2t^{n+1}+u^{n+1}}{2\epsilon}.               \tag{14}
\]

The MAP path is constant for \(a\lt 1/2\), alternates for \(a\gt 1/2\), and follows the fixed tie rule for \(a=1/2\). In each case the scalar recurrence is \(g_n=(1-u^n)/2+t g_{n-1}\), proving (14). If \(p+q=1\), with \(h_0=\min(p,q)\), the identical transition rows instead give

\[
g_n=\frac{h_0(1-h_0^n)}{1-h_0}.                         \tag{15}
\]

Finally \(p=q=1\) is deterministic alternation. After synchronization the source is perfectly predictable, so \(g_i(n)=0\) at every age. Actions depend only on the sign of \(W\), with a tie everywhere at zero.

These formulas establish boundedness in every case. For an asymmetric source, a computable bound is the maximum of the finite-prefix costs and \(g_i(N)+1/[2(1-t)]\). For (14) or (15), their finite limits bound the increasing costs. Together with (11), they prove all hypotheses of Theorems 2–5 for every binary parameter in (3). The deterministic case is also representable by two parity phases and is handled directly when convenient.

## 5. A unique critical fee and the location of all fee accumulations

Assume in this section that the source is mixing, so \(|\rho|\lt 1\). All binary cases above have a common cost limit \(L\) and common reset-vector limit \(\pi\). Define

\[
D(W)=\frac{1-\beta}{s}W-L+\beta(1-\beta)\pi\cdot v(W).
                                                               \tag{16}
\]

**Theorem 6 (single critical fee).** There is exactly one fee \(W_*\) with \(D(W_*)=0\). It is effectively computable and algebraic for algebraic binary data, and rational for rational binary data. For \(W\lt W_*\), every sufficiently old state in both rows is strictly active; for \(W\gt W_*\), every sufficiently old state is strictly passive. At \(W_*\), Theorem 2 gives the complete periodic tail action sets. On every compact fee interval avoiding \(W_*\), the optimal value is drawn from finitely many affine policy values. In particular, any finite accumulation point of optimal-policy fee breakpoints must be \(W_*\).

*Proof.* For \(W_2\gt W_1\), comparing a fixed policy at the two fees and then taking infima gives, at every state,

\[
0\leq V(W_2)-V(W_1)\leq\frac{W_2-W_1}{1-\beta}.         \tag{17}
\]

Thus \(D\) is continuous and increases by at least \((1-\beta)(W_2-W_1)/s\). If \(0\leq g\leq G\), its limit is positive infinity as \(W\to+\infty\), since values are then nonnegative. For \(W\to-\infty\), the all-active upper bound
\(v_j(W)\leq[W+\eta G]/(1-\beta)\) makes \(D(W)\to-\infty\). Hence it has exactly one zero.

In (5), the forcing converges to \(-D(W)\). The scalar solution therefore converges to the unique solution of \(y=-D(W)+\beta h(y)\):

\[
y_\infty(W)=
\begin{cases}
-D(W)/(1-\beta\eta),&D(W)\lt 0,\\
0,&D(W)=0,\\
-D(W)/(1-\beta),&D(W)\gt 0.
\end{cases}                                                \tag{18}
\]

For example, if the forcing remainder is \(\sum c_j(n)\lambda_j^n\), the Lipschitz recursion bounds the solution remainder by
\(\sum_{\ell\geq0}\beta^\ell|f(n+\ell)+D|\), which tends to zero. It does so uniformly on a compact fee interval because the reset values are uniformly bounded there. Away from the unique zero, (18) is uniformly bounded away from zero, giving one tail cutoff for the whole interval. There are only finitely many policies on the preceding finite ages; their values are affine in \(W\). At least one is globally optimal at every fee, proving the finite-piece assertion.

To compute \(W_*\) exactly, enumerate finite-prefix/period-two policies. For such a policy \(v^a(W)=A^a+B^aW\), and each coordinate of \(B^a\) is its nonnegative expected discounted activation count. Consequently the affine expression obtained by substituting \(v^a\) in (16) has strictly positive slope
\((1-\beta)(1/s+\beta\pi\cdot B^a)\). Compute its unique root and verify the candidate policy there by Theorem 4's finite verifier. Theorem 2 guarantees that some optimal policy at \(W_*\) appears in the enumeration; its root is \(W_*\). This proves termination and the algebraic/rational assertion. ∎

The theorem does not assert finitely many fee pieces globally. Even a monotone single-chain model can have infinitely many thresholds converging to \(W_*\).

## 6. Only finitely many ages can obstruct indexability

**Theorem 7 (uniform tail indexability).** Suppose that for all \(n\geq N\), both rows satisfy

\[
\beta r_i(n+1)_j\leq r_i(n)_j\quad\hbox{for every }j.    \tag{19}
\]

Then every state of age at least \(N\) has a strictly increasing action gap as a function of the real fee and exactly one tie fee. In particular,

\[
\Psi_i(n;W_2)-\Psi_i(n;W_1)\geq(1-\beta)(W_2-W_1)\gt 0
\quad(n\geq N).                                        \tag{20}
\]

For any mixing binary source a sufficient, effectively computable common cutoff is an integer \(N\geq1\) with

\[
|\rho|^N(1-\beta\rho)\pi_{\max}
\leq(1-\beta)\pi_{\min}.                                \tag{21}
\]

Thus failure of global indexability can only occur in the finite prefix \(n\lt N\).

*Proof.* By (17) and (19), the forcing in (5) decreases by at least \((1-\beta)(W_2-W_1)/s\) on the entire tail. Order preservation of the scalar contraction first gives \(y(W_2)\leq y(W_1)\) there; substituting this order once again in (5) gives the stated strict decrease. Equation (4) proves (20). Both actions occur at the extremes of the fee axis: all states are strictly passive when \(W\gt sG/(1-\beta)\), and strictly active when \(W\lt -\beta s\eta G/(1-\beta)\). These bounds follow by Bellman verification of the all-passive and all-active policies, respectively. Continuity and (20) give a unique root.

For binary transitions,
\(\beta r_i(n+1)_j-r_i(n)_j=-(1-\beta)\pi_j+(\beta\rho-1)(\mathbf1_{i=j}-\pi_j)\rho^n\).
Since \(|\mathbf1_{i=j}-\pi_j|\leq\pi_{\max}\), (21) implies (19) at all subsequent ages. Its left side tends to zero. ∎

This bound does not use the AoII cost formula; it applies to every bounded cost sequence with these reset probabilities. It is a sufficient age bound, not the smallest possible one.

**Theorem 8 (finite all-fee decision under an explicit nondegeneracy test).** Fix algebraic mixing binary data, compute \(W_*\), and choose \(N\) as in (21). Suppose

\[
\Psi_i(n;W_*)\neq0\quad\hbox{for }i=0,1,\ 1\leq n\lt N.  \tag{22}
\]

There is a terminating finite algorithm deciding whether this entire infinite-state arm is indexable across all real fees. It returns exact switching fees in the finite prefix when indexability holds, or an exact infinite-state fee-reversal certificate when it fails. Condition (22) itself is decidable by the pointwise exact optimizer. The deterministic alternating source is indexable directly and does not require (22).

*Proof with constructive bounds.* If the prefix is empty, Theorem 7 settles the question. Otherwise every gap is uniformly Lipschitz in the fee with constant

\[
K=1+\frac{\beta s}{1-\beta}.                            \tag{23}
\]

Indeed, each value increment in (17) lies between zero and \(\Delta W/(1-\beta)\); the difference of the two increments in (2) has magnitude at most that same bound. Let
\(\delta=\min_{i,n\lt N}|\Psi_i(n;W_*)|/(2K)\gt 0\).
The finite-prefix actions are strict and fixed throughout \([W_*-\delta,W_*+\delta]\). Choose finite rational or algebraic extreme fees below \(-\beta s\eta G/(1-\beta)\) and above \(sG/(1-\beta)\). Outside them the action sets are already known.

On each of the two intervening compact intervals outside the critical neighborhood, Theorem 6 gives a computable common tail cutoff. Explicitly, (17) bounds the reset values on the interval, (13)–(15) bound all decaying coefficients, and (16) is separated from zero by at least \((1-\beta)\delta/s\). Increase the cutoff until the geometric remainder bound used in the proof of (18) is less than half this quantity. Every optimal policy then has a forced constant tail. The problem is exactly the finite-prefix control problem with that tail evaluated as a discounted next-reset transition and cost; it is not an age-truncated approximation. A globally optimal policy of the original problem belongs to this restricted class at every fee.

Enumerate the finitely many prefix policies. Their values are affine, so all intersections, Bellman ties, and zeroes of finite-prefix affine gaps generate a finite exact fee partition. Equivalently one can use Theorem 5 to intersect each policy's optimality interval with the compact interval. At endpoints include all passive ties; on every open cell each relevant gap has a determined sign after splitting at its affine zero. Read the passive-membership truth values in increasing fee order for each of the finitely many states \(n\lt N\), adding the known central neighborhood and extreme intervals. The arm is indexable if and only if none of these truth values ever changes from true to false. Theorem 7 handles every other age. A failure gives two exact fees and a finite-prefix state, with complete infinite-tail policy certificates available from Theorem 4. This algorithm is finite and both implications are proved. ∎

Condition (22) is sufficient for the finite decision procedure, not necessary for indexability. The next theorem establishes the size and topology of an exactly testable decision domain. Simultaneous critical-prefix action ties outside separately solved classes remain a genuine gap in the original complete-classification program.

**Theorem 9 (an open dense full-measure decision class).** In the open
physical parameter domain \(\Omega=(0,1)^4\), with coordinates
\(\theta=(p,q,s,\beta)\), let \(U\) consist of parameters with \(p\neq q\),
no MAP tie at any finite information state, and an integer \(N\geq1\)
such that
\[
 |\rho|^N(1-\beta\rho)\pi_{\max}\lt (1-\beta)\pi_{\min},
 \qquad
 \Psi_i(n;W_*)\neq0\quad(i=0,1,\ 1\leq n\lt N).
\]
Then \(U\) is open, dense, and has full four-dimensional Lebesgue measure
in \(\Omega\). Membership in \(U\) is decidable for algebraic input. At
every algebraic point of \(U\), Theorem 8 gives a terminating
necessary-and-sufficient indexability decision across all real fees.
In particular, the set of rational points of \(U\) is dense in \(\Omega\).
No assertion about a probability distribution on finitely encoded inputs
is intended.

*Proof: algebraic exceptional sets.* First restrict to \(p\lt q\) or \(q\lt p\),
where the limiting cost is, respectively,
\[
 L=\frac{p}{q(p+q)}\quad\hbox{or}\quad L=\frac{q}{p(p+q)}.
\]
For any actual critical tie at a finite state \((i,n)\), select a
finite-prefix/period-two optimal policy at \(W_*\), supplied by Theorem 2.
Extend its common prefix cutoff \(M\) beyond both \(n\) and the two rows'
MAP stabilization times. Record the stationary majority, the two finite
MAP words, the two finite action prefixes, and the four tail actions.
There are only countably many such finite records.

Hold one record fixed. At every finite age before \(M\), posterior
coordinates \(e_iP^k\) are polynomials in \(p,q\). With the recorded MAP
word fixed, recurrence (12) makes \(g_i(k)\) a polynomial too. The tail
formula, geometric sums, and reset linear system make the policy value
\[
 v^a(W;\theta)=A^a(\theta)+B^a(\theta)W
\]
a rational function of the four parameters and the fee. Denominators
are nonzero on the record's physical validity domain. The policy need
not remain optimal when those parameters change. Its critical equation
has the rational root
\[
 W^a(\theta)=
 \frac{s\{L-\beta(1-\beta)\pi\cdot A^a\}}
 {(1-\beta)\{1+\beta s\pi\cdot B^a\}}.
\]
If it is optimal at the actual critical fee, uniqueness implies
\(W^a=W_*\). Its evaluated gap at \((i,n)\) is therefore a rational
function \(F_{a,i,n}(\theta)\).

This rational function is not identically zero. Algebraically set
\(\beta=0\), keeping the finite record and majority branch fixed. The
geometric discount denominators become 1 and the reset matrix becomes
the identity, so this specialization is nonsingular. It gives
\[
 W^a=sL,\qquad F_{a,i,n}(p,q,s,0)=s\{L-g_i(n)\}.
\]
The finite-age cost \(g_i(n)\) is a polynomial in \(p,q\), whereas \(L\)
cannot be one. For the first branch, along \(p=q/2\) as \(q\downarrow0\)
every polynomial remains bounded, but \(L=1/(3q)\) diverges; use the
symmetric path in the other branch. This is an algebraic identity test:
the recorded MAP word need not be physically valid on that auxiliary
path or at zero discount. Clearing denominators of \(F_{a,i,n}\) thus
gives a nonzero polynomial with rational coefficients. Every actual
critical tie belongs to the zero set of one such polynomial. Taking
the countable union over records, rows and finite ages proves that the
critical-tie set, away from \(p=q\), is Lebesgue null.

Likewise \(2(P^n)_{i0}-1\) is a nonzero polynomial for each fixed \(i,n\):
substituting \(p=q=0\) gives \(1\) or \(-1\). Thus all finite MAP ties
also form a null set. Outside these two countable unions and the plane
\(p=q\), there is no critical tie at any finite age and some strictly
feasible cutoff \(N\) exists by geometric decay. Such a parameter lies
in \(U\). A nonzero polynomial has a null zero set (by induction on
dimension and Fubini's theorem), so \(\Omega\setminus U\) is null.
This proves full measure and density, but openness still requires
continuity.

*Proof: local openness.* Fix \(\theta_0\in U\). In a sufficiently small
closed parameter box about it, \(p+q\) stays positive,
\(|\rho|\leq R\lt 1\), \(\beta\leq\bar\beta\lt 1\), and
\(|(q-p)/(p+q)|\geq d_0\gt 0\) with fixed sign. The formula
\[
 2x_i(n)-1=d+(\delta_i(0)-d)\rho^n,\qquad
 d=(q-p)/(p+q),\quad \delta_0(0)=1,\quad\delta_1(0)=-1
\]
gives a common finite MAP stabilization time, since
\(|\delta_i(0)-d|\leq2\). Before that time there are finitely many
strict posterior comparisons at \(\theta_0\); shrink the box to
preserve them. Hence the *entire* pair of infinite MAP words is fixed
on this neighborhood.

The posterior sequences are locally Lipschitz in the uniform norm:
use \(|x^n-y^n|\leq nR^{n-1}|x-y|\leq
|x-y|/(1-R)^2\) and (11). Every transition entry is bounded by some
\(\bar m\lt 1\) on the box, so (12) gives the common cost bound
\(G=1/[2(1-\bar m)]\). On the fixed finite MAP prefix, costs are
polynomials. On the common tail they obey
\(g^\theta(n)=r^\theta(n)_k+t_\theta g^\theta(n-1)\),
with \(t_\theta\leq\bar m\). For two parameter points this yields
\[
 |\Delta g(n)|\leq\bar m|\Delta g(n-1)|
       +\sup_{i,\ell}\|\Delta r_i(\ell)\|_1+G|\Delta t|.
\]
Iteration establishes uniform-norm local Lipschitz continuity of the
complete cost sequences, not merely pointwise continuity.

For completeness, write \(\Delta_g=\|g-g'\|_\infty\) and
\(\Delta_r=\sup_{i,n}\|r_i(n)-r'_i(n)\|_1\).
The active transition kernels differ in row \(\ell^1\) norm by at most
\(2|s-s'|+\Delta_r\). On a compact fee interval let \(M_V\) bound all
value norms. Comparing Bellman operators with common contraction
constant \(\bar\beta\) gives
\[
 \|V_{\theta,W}-V_{\theta',W'}\|_\infty
 \leq\frac{\Delta_g+G|s-s'|+|W-W'|
 +M_V|\beta-\beta'|+
 \bar\beta M_V(2|s-s'|+\Delta_r)}{1-\bar\beta}.
\]
Thus values, reset values and gaps are jointly continuous in parameter
and fee. The function \(D_\theta(W)\) is also jointly continuous and
has a locally uniform lower slope \(c_0\gt 0\) in \(W\). If
\(W_0=W_*(\theta_0)\), monotonicity implies
\[
 |W_*(\theta)-W_0|
 \leq |D_\theta(W_0)-D_{\theta_0}(W_0)|/c_0.
\]
The critical fee and every finite critical gap are consequently
continuous. The chosen strict cutoff inequality and its finitely many
nonzero prefix gaps remain valid nearby. The same \(N\) witnesses
membership there, proving that \(U\) is open.

*Proof: effective membership.* For algebraic input with \(p\neq q\),
find \(K\) with \(2|\rho|^K\lt |(q-p)/(p+q)|\). All later MAP comparisons
are strict, so only finitely many earlier ages need exact equality
tests. Then find the least \(N\) satisfying the strict cutoff
inequality and compute \(W_*\) and its finite prefix gaps exactly by
Theorems 4 and 6. This decides membership. Indeed feasible cutoffs form
an upper set of integers, and using a larger cutoff only adds gap
conditions: if any works, the least works; if the least fails, every
larger one fails. All searches terminate by the proved decay or exact
optimization theorem. Finally, every nonempty open subset of \(\Omega\)
meets the open dense set \(U\) in a nonempty open set, which contains
rational points. This proves the last assertion. ∎

The theorem resolves a generic, exactly testable decision problem. It
does not classify the exceptional critical-prefix tie surfaces, claim
that the exceptional set is a finite algebraic union, or give a uniform
complexity bound. Symmetric sources and other separately solved
boundary cases retain their stated scope.



**Corollary 10 (exact old-age indices and a failure semidecision).** For rational mixing binary data, every state covered by Theorem 7 has a rational unique tie fee and an exact, terminating index-computation algorithm. Global nonindexability, including a tie followed by a strict active action, is semidecidable for all rational binary data.

*Proof.* Away from \(W_*\), a local finite affine representation implies that an isolated zero of a gap is rational; at \(W_*\) rationality follows from Theorem 6. Strict increase in Theorem 7 excludes a zero interval. Enumerate rational fees and use the exact pointwise optimizer until the zero is found. This is a termination claim, not an efficiency prescription.

For a general failure, a state is passive at some \(W_1\) and strictly active at a larger \(W_2\). The second property persists on an open interval, so its fee can be taken rational. If the first is strict it also admits a rational witness. If it is only a tie, local finite affine structure makes either a rational tied interval or a rational isolated zero available, unless the fee is \(W_*\), which is already rational. Theorem 7 confines the witness state to a finite prefix. Enumerating rational fee pairs and this prefix with exact pointwise verification eventually finds the failure. No termination is asserted when the arm is indexable but outside Theorem 8. ∎

## 7. Additional complete sufficient regions and one-chain indices

For the general finite-reset model define

\[
\Xi=\sup_{i,n}\sum_j[\beta r_i(n+1)_j-r_i(n)_j]_+.
                                                               \tag{24}
\]

**Theorem 11 (source-dependent sufficient condition).** If

\[
\beta s\Xi\leq(1-\beta)^2,                              \tag{25}
\]

the whole arm is indexable for every bounded cost sequence. Strict inequality gives a unique tie fee at every state. For a binary source with \(\rho\geq0\),

\[
\Xi=\max(p,q)[\beta(1+\rho)-1]_+.                       \tag{26}
\]

For \(\rho=-r\lt 0\),

\[
\Xi=\max\{0,\ \beta[(1-p)^2+pq]-(1-p),\
\beta[(1-q)^2+pq]-(1-q),\
\pi_{\max}[\beta(1+r^3)-(1-r^2)]\}.                     \tag{27}
\]

*Proof.* Equation (17) bounds the forcing change in (5) by
\(-\kappa\Delta W\), where
\(\kappa=(1-\beta)/s-\beta\Xi/(1-\beta)\).
The scalar contraction preserves this order, proving nesting when \(\kappa\geq0\). When it is positive, the secant slope lower bound \(\eta\) further yields
\(y(W_2)-y(W_1)\leq-\kappa\Delta W/(1-\beta\eta)\), by iteration. Extreme-fee actions give a unique crossing. For a signed bounded cost sequence, translate all costs by a constant \(c\) to make \(g+c\geq0\) and replace the fee by \(W+sc\); both stage costs increase by \(c\), preserving all action sets and their nesting. For (26), a diagonal transition contribution is negative and an off-diagonal contribution is
\(\pi_j[-(1-\beta)+(1-\beta\rho)\rho^n]\), maximized at \(n=1\). For (27), positive diagonal terms can occur only at odd ages and are largest at 1; positive off-diagonal terms can occur only at even ages and are largest at 2. Substitution proves the formulas, also when \(r=1\). ∎

For example, \(p=1/10,q=3/20,s=7/10,\beta=4/5\) gives
\(\Xi=3/50\) and \(\beta s\Xi=21/625\lt 25/625\). It is therefore indexable, although the general condition \(\beta\leq10/17\) does not certify it. This is an enlargement relative to that stated sufficient condition, not a claim to dominate every published criterion.

For completeness, the symmetric and identical-row subclasses reduce to the scalar reset arm. If \(g_n\) is bounded, nonnegative and strictly increasing, put

\[
r=\beta\eta,\quad H_n=\sum_{k\geq0}r^k g_{n+k},\quad
A_n=\sum_{k=1}^{n-1}\beta^{k-1}g_k,\quad
d_n=1-r-s\beta^n\gt 0.
\]

**Theorem 12 (complete one-chain indices).** The exact index is

\[
I_n=s\left[(1-r)\frac{1-\beta^n}{1-\beta}H_n-\beta A_n\right],
                                                               \tag{28}
\]

and

\[
I_{n+1}-I_n=\frac{s d_{n+1}}{1-\beta}
              [(1-r)H_{n+1}-g_n]\gt 0.                    \tag{29}
\]

At age \(n\), passive is uniquely optimal for \(W\gt I_n\), active for \(W\lt I_n\), and both are optimal exactly at \(W=I_n\). This applies to every symmetric binary source in (14), including negative \(\rho\), and every identical-row source in (15), at every \(s,\beta\) in their full ranges.

*Proof.* Value iteration preserves nondecreasing sequences, so the optimal value is nondecreasing in age and the action gap is strictly decreasing in age. A globally optimal selector is a threshold. For threshold \(n\), evaluation at reset age 1 gives an affine value \(C_n+J_nW\), where

\[
C_n=\frac{(1-r)[A_n+\beta^{n-1}\eta H_n]}{d_n},\qquad
J_n=\frac{\beta^{n-1}}{d_n}.
\]

Its consecutive slopes satisfy
\(J_n-J_{n+1}=\beta^{n-1}(1-\beta)(1-r)/(d_nd_{n+1})\gt 0\).
Using \(H_n=g_n+rH_{n+1}\) and \(A_{n+1}=A_n+\beta^{n-1}g_n\), the consecutive affine intersection is (28); its difference is (29). The bracket in (29) is a positive weighted average of \(g_{n+1+k}-g_n\). Ordered intersections and slopes determine the lower envelope of all threshold lines by summing consecutive comparisons. The all-passive threshold is their limit. At an intersection the two adjacent thresholds differ at age \(n\), which is reached before either has activated; their equal reset values force an action tie there. Strict age monotonicity excludes another tied age. This proves all-state optimal-action statements, not just optimality at the reset.

For (14), costs in both label rows coincide and the invariant subspace of label-independent values is preserved by the Bellman contraction. Hence the optimal reset values coincide even at the prescribed MAP tie rule. For (15) the same reduction holds directly. Their costs are strictly increasing: the increments are \(t^{n+1}-u^{n+1}\gt 0\) in (14), and \(h_0^{n+1}\gt 0\) in (15). ∎

All sums in (28) are closed geometric expressions. The limiting index is
\(s[L/(1-\beta)-\sum_{k\geq1}\beta^kg_k]\); every finite index is strictly smaller, so all finite states are strictly passive at the limit itself. The deterministic alternating boundary has index zero everywhere and both actions at fee zero. Threshold-index and renewal-ratio reasoning are classical; these subfamilies are explicit complete consequences within the present model, not the principal novelty claim.

## 8. Reversible sources with any finite number of states

The spectral closure is not restricted to a two-symbol source. Consider
the same MAP-AoII observation model for an \(m\)-state transition matrix
\(P\), resolving a MAP tie by the smallest symbol, with an arbitrary positive observation-success probability and a
discount below one.

**Theorem 13 (reversible finite-state MAP-AoII).** Suppose \(P\) is finite,
irreducible, aperiodic, and reversible with respect to its stationary
distribution \(\pi\), and \(\pi\) has a unique largest coordinate. At every
real fee, the complete optimal-action sets in each observation row are
eventually periodic with period at most two. For algebraic input, exact
fixed-fee optimization and exact proposed-policy fee intervals terminate.
There is a unique algebraically computable critical fee, every possible
indexability obstruction lies in an effectively computable finite age
prefix, and the critical-prefix nondegeneracy test gives a finite all-fee
indexability decision. The full-measure parameter statement of Theorem 9
is asserted only for the binary family.

*Proof.* Let \(b_i(n)=e_iP^n\) and
\(u_{i,j}(n)=\mathbb E[A_n\mathbf1_{\{X_n=j\}}\mid X_0=i]\).
If \(a_i(n)\) is the MAP symbol, then the exact joint-moment recursion is
\[
 u_{i,j}(n+1)=\mathbf1_{\{j\neq a_i(n+1)\}}
 \bigl[(u_i(n)P)_j+b_i(n+1)_j\bigr].
\]
This formula accounts for the mismatch history, including changes of the
MAP estimate. Irreducibility and aperiodicity give \(b_i(n)\to\pi\);
uniqueness of the stationary maximizer \(r\) makes all rows' MAP paths
equal to \(r\) after a finite age. Let \(S\) be the other symbols and
\(K=P_{S,S}\). From that age onward,
\[
 b_i(n+1)=b_i(n)P,\qquad
 u_{i,S}(n+1)=u_{i,S}(n)K+b_i(n+1)_S.                  \tag{35}
\]
The cost is \(g_i(n)=u_{i,S}(n)\mathbf1\).

Reversibility makes \(P\) diagonally similar to a real symmetric matrix.
The same diagonal similarity restricted to \(S\) makes \(K\) symmetric.
Both spectra are therefore real. The matrix \(K\) is transient: in a
finite irreducible chain every state reaches \(r\), so some common finite
number of steps has a uniformly positive probability of absorption at
\(r\) from every state in \(S\). Hence a power of \(K\) has all row sums
strictly below one, and its spectral radius is below one. The augmented
row-vector recursion in (35) has block matrix
\[
 \begin{pmatrix}P&P_{:,S}\\0&K\end{pmatrix}.
\]
Its eigenvalues are those of \(P\) and \(K\), all real. Powers of a finite
matrix have real exponential-polynomial entries, with polynomial factors
at any repeated or overlapping eigenvalues. The moment sequence is
bounded because \(K\) is transient and the forcing is bounded. Thus all
cost and reset sequences satisfy Theorem 2; Theorems 4–5 apply with \(m\)
reset values, without changing the Bellman argument.

The common cost limit is
\[
 L=\pi_S(I-K)^{-1}\mathbf1,
\]
and the reset-vector limit is the strictly positive vector \(\pi\).
Equations (16)–(18) and their proofs use only these common limits,
bounded costs, and the scalar Bellman recursion; they therefore give the
unique critical fee and local finite affine structure here. With
algebraic input, a MAP stabilization age is effectively obtained by
applying Lemma 3 to every posterior difference \(b_{i,r}(n)-b_{i,j}(n)\).
The finite algebraic matrices also give the exact cost representation.
Each component
\(\beta b_{i,j}(n+1)-b_{i,j}(n)\) has negative limit
\(-(1-\beta)\pi_j\), so the same sign procedure computes a common age
beyond which (19) holds in every row and coordinate. Theorem 7's proof
then confines every fee reversal to a finite prefix. The proof of
Theorem 8, including the critical neighborhood, uniformly forced tails
on the remaining compact fee intervals, and finite policy enumeration,
applies with these \(m\) rows. This proves every assertion. ∎

For a concrete three-state family member, take
\[
 P=\begin{pmatrix}
 4/5&1/5&0\\
 1/3&1/2&1/6\\
 0&1/4&3/4
 \end{pmatrix},\qquad
 \pi=(1/2,3/10,1/5).
\]
Detailed balance holds on both nonzero edges, every diagonal entry is
positive, and the source is irreducible with unique stationary MAP symbol
0. The theorem supplies exact control for every \(s,\beta,W\) in their
stated ranges, using two coupled mismatch moments after MAP stabilization and limiting cost \(L=33/10\).
It does not replace this history cost by a one-step posterior error or a
linear belief reward.



## 9. Why unrestricted nonreal spectra invalidate periodic closure

**Theorem 14 (rational nonperiodic obstruction).** There is a one-reset arm with rational parameters and a rational order-two cost recurrence for which no optimal stationary selector is eventually periodic, of any period.

*Construction and proof.* Set \(s=1,\beta=1/2,W=1\), \(r(n)=1\), and

\[
z=(3+4\mathrm i)/10,\qquad g_n=1+\operatorname{Re}(z^n).
                                                               \tag{30}
\]

These costs are positive and rational. Their centered sequence obeys
\(c_{n+2}=(3/5)c_{n+1}-(1/4)c_n\), with \(c_0=1,c_1=3/10\).
Let \(y\) be the bounded solution of
\(y_n=\operatorname{Re}(z^n)+(1/2)\min(y_{n+1},0)\).
Writing \(|z|=1/2\), contraction and geometric summation give

\[
|y_n-\operatorname{Re}(z^n)|\leq\frac13(1/2)^n.          \tag{31}
\]

Indeed \(|y_n|\leq(1/2)^n/(1-1/4)\), and substitution yields (31). Since \(\operatorname{Re}z/(|z|)=3/5\gt 1/3\), \(y_1\gt 0\). Set \(V_n=2+\min(y_n,0)\). Then \(V_1=2\), and direct substitution into (1) gives precisely this value: the active value is \(1+(1/2)V_1=2\), while the passive value is \(2+y_n\). It is therefore the exact optimal value, with gap \(-y_n\).

Let \(z=(1/2)e^{\mathrm i\theta}\). The angle \(\theta/\pi\) is irrational. Otherwise \(2\cos\theta=6/5\) would be a rational algebraic integer, since it is the sum of a root of unity and its inverse, and hence an integer, a contradiction. Irrational rotation implies that on every arithmetic subsequence \(n=a+mk\), the cosine exceeds \(1/2\) infinitely often and is below \(-1/2\) infinitely often. Equation (31) forces \(y_n\gt 0\) and \(y_n\lt 0\), respectively. Thus each residue class contains infinitely many uniquely active and uniquely passive states. No eventually periodic selector of any period can be optimal. ∎

This is a counterexample to a universal extension of Theorem 2 to nonreal spectra. It is not a classification of every nonreal-spectrum arm. Many such arms do have simple optimal policies.

## 10. Exact infinite-state control and failure certificates

The pre-existing binary instance
\(p=17/25,q=17/20,s=7/10,\beta=99/100\), with fees \(3/5\) and \(13/20\), has active sets
\(\{(0,2),(0,3),(0,4)\}\) and \(\{(0,1),(0,2),(0,3)\}\), respectively. All other states are strictly passive. This inherited result establishes a strict fee reversal at \((0,1)\), not a complete failure-region classification. We retain its proof and exact rational certificate as a baseline.

**Proposition 15 (reliable observations can still fail indexability).** At

\[
p=14/25,\quad q=41/50,\quad s=1,\quad\beta=91/100,
\quad W_-=131/200,\quad W_+=67/100,                        \tag{32}
\]

the unique active sets are respectively \(\{(0,2)\}\) and \(\{(0,1),(0,2)\}\); every other information state is strictly passive. At \((0,1)\) the two gaps are

\[
\frac{716150297}{2401024542400}\gt 0,
\qquad
-\frac{3021466871}{1566829750000}\lt 0.
                                                               \tag{33}
\]

*Proof certificate.* Generate (11)–(13) with exact rational arithmetic, evaluate the two finite-prefix policies using (9)–(10), and check their eight prefix states (ages 1 through 4 in each row) and every parity-tail coefficient from age 5. The supplied certificate gives the full fractions, reset values, and each tail's finite dominance cutoff; all directed inequalities are strict. The verifier uses the sign method of Lemma 3 and returns a bounded Bellman solution, so contraction proves global optimality. The strict opposite signs in (33) prove failure of indexability. Observation losses are therefore not necessary for this failure mechanism. This does not contradict reliable-observation results for different, concave belief costs or average-cost models.

**Proposition 16 (a four-parameter high-discount failure region).** Every parameter point in

\[
p\in[6799/10000,6801/10000],\quad
q\in[8499/10000,8501/10000],\quad
s\in[6999/10000,7001/10000],\quad
\beta\in[99/100,1)                                     \tag{34}
\]

is nonindexable. At \(W_-=57/100\) its unique active set is
\(\{(0,2),(0,3),(0,4)\}\); at \(W_+=33/50\) it is
\(\{(0,1),(0,2),(0,3)\}\). All other ages in both rows are strictly passive.

*Proof certificate.* Subtract the common passive-tail pole \(L/(1-\beta)\) from the policy values before evaluating (9). The resulting two-reset rational system and Bellman gaps extend continuously to \(\beta=1\) as algebraic expressions, although the control theorem is used only for \(\beta\lt 1\). Divide \([99/100,1]\) into 100 rational subintervals. Outward exact Fraction interval arithmetic over each entire parameter box verifies the MAP prefix, MAP stabilization, reset-system denominators, every directed prefix inequality, and each bound \(C-|A|-|B|\gt 0\) for the complete tail. The certificate records all intervals and the positive margins; their union covers (34). No floating-point sign or finite-age approximation is used. Bellman contraction at every \(\beta\lt 1\) completes the proof. No average-cost conclusion at \(\beta=1\) is asserted.

In addition, with the old fixed \(p,q,s\) and old fees \(3/5,13/20\), exact rational Bernstein coefficients certify the same two policies throughout \(\beta\in[979/1000,1)\), using the algebraic endpoint 1 only to certify polynomial signs. These auxiliary interval computations and the inherited instance are distinct from a classification of all parameter points.

### A complete all-fee positive instance with nonthreshold policies

**Proposition 17 (indexable without an age-threshold optimizer).** The arm
\[
 (p,q,s,\beta)=(1/10,3/20,7/10,9/10)
\]
is indexable over all real fees. At \(W=13/10\), its unique active set is
\[
 \{(0,n):n\geq5\}\ \cup\
 \{(1,3),(1,4),(1,5),(1,6)\}\ \cup\ \{(1,n):n\geq8\}.
                                                               \tag{36}
\]
In particular, indexability does not force age-threshold optimal policies
in this model.

*Complete fee certificate.* Condition (21) holds strictly with \(N=6\).
Theorem 7 therefore handles both rows at every age at least 6, regardless
of the policy changes elsewhere. Exact evaluation of the all-passive
policy gives
\[
 W_*=\frac{462136969962222653}{45120000000000000},\qquad
 \delta=\frac{273266672884820104679}{674562048000000000000}.
                                                               \tag{37}
\]
The policy satisfies every Bellman inequality strictly at every finite
age when \(W=W_*\). Its critical equation is exactly zero. For each of the
ten states with \(n\lt 6\), its gap is at least
\(2[1+\beta s/(1-\beta)]\delta\).
The Lipschitz estimate (23) makes all ten states strictly passive on
\([W_*-\delta,W_*+\delta]\). The fixed all-passive policy has
fee-independent values, so every gap then increases exactly with the
fee; it is optimal for every \(W\geq W_*\).

The remaining half-line \((-\infty,W_*-\delta]\) is covered by 54
consecutive closed policy-fee intervals with exact rational endpoints.
The first has no lower endpoint; consecutive finite endpoints coincide
exactly, and the last upper endpoint exceeds \(W_*-\delta\). The largest
explicit policy prefix cutoff is 28. Every policy has a constant active
tail, whose *complete* Bellman inequalities, rather than a finite age
truncation, are certified. For each finite interval the program
\(\texttt{verify\_fee\_cover.py}\) checks the infinite-state inequalities
at both endpoints. Their affinity in the fee proves the whole interval.
For the first interval it also proves the directed fee slopes have the
sign required toward negative infinity.

At each of the 53 shared endpoints there is exactly one tied state,
the adjacent policies change just that state from active to passive,
and every other finite or infinite-tail state is strict. The certificate
checks membership at every endpoint as well as on the open cells. Thus
none of the ten prefix states can revert from passive to active.
Together with the critical neighborhood and Theorem 7 this proves
indexability on the entire fee axis and at every age. The resulting
prefix indices are displayed below as rounded decimals; the certificate
stores their exact fractions.

| Age \(n\) | \(I_0(n)\) | \(I_1(n)\) |
|---:|---:|---:|
| 1 | 0.111713588701 | 0.181023422539 |
| 2 | 0.367963159502 | 0.619206423124 |
| 3 | 0.758183672863 | 1.327394213708 |
| 4 | 1.254363126822 | 2.216646339173 |
| 5 | 1.828225512501 | 2.674434957984 |

Finally the policy (36) is directly verified with prefix cutoff 8 and
both tails active; all its gaps are strict. This proves the nonthreshold
assertion independently of the fee-cover search. ∎

This example is beyond both the original generic discount condition and
the sufficient condition (25):
\[
 \beta\gt \frac1{1+s}=\frac{10}{17},\qquad
 \Xi=\frac{69}{800},\qquad
 \beta s\Xi=\frac{4347}{80000}\gt \frac1{100}=(1-\beta)^2.
\]
It is also nonsymmetric and has distinct transition rows. Thus neither the
complete one-chain formulas nor the new sufficient inequality settle it.
The result is a proof for one exact source, accompanied by an exact
decision method with a proved open dense full-measure domain; it is not
a claimed full physical-parameter phase diagram.



## 11. Reproducibility and unresolved scope

The accompanying exact programs implement (10), solve the two-reset rational system, and store finite-prefix and complete-tail Bellman certificates. Targeted cases include a zero source eigenvalue, either one-sided boundary transition, reliable observations, a symmetric alternating source, deterministic alternation with ties, and deliberately invalid policies. The sign checker explicitly handles root zero, repeated bases, identical-zero tails, late sign changes, and a wrong limiting sign. The four-parameter box uses rational interval arithmetic; the fixed-parameter discount interval uses exact polynomial Bernstein coefficients. These are computational certificates supporting the stated inequalities, not proof-assistant formalization.

Theorems 2–5 solve the exact fixed-fee control problem throughout the stated binary parameter domain. Theorems 8–9 solve the all-fee indexability decision on an open dense full-measure, algebraically decidable class, with Theorems 11–12 covering additional parameters. Theorem 13 transfers the exact control theory and conditional decision method to reversible sources of any finite size. The original necessary-and-sufficient indexability classification on every exceptional critical-prefix tie surface remains open here. The full-measure statement concerns real parameters; exact algorithms require algebraic descriptions, and no input-distribution or complexity claim is inferred from measure alone. We also do not prove a sharp universal discount boundary, a polynomial complexity bound, an average-cost limit, optimal multi-arm scheduling, or an equivalence between nonreal spectrum and nonperiodicity. The manuscript is a research draft; it makes no claim of external peer review or global priority certification.

## References and reading scope

- [ZA26] M. Zanni, M. Assaad, T. Soleymani. *Age of Incorrect Information for Pull-Based State Estimation of General Markov Sources*. arXiv:2608.13248v1 (2026). [https://arxiv.org/abs/2608.13248](https://arxiv.org/abs/2608.13248). Model, reduced Bellman equation, Theorems 4–6, and appendices consulted.
- [FS94] E. A. Feinberg, A. Shwartz. *Markov Decision Models with Weighted Discounted Criteria*. Mathematics of Operations Research 19(1), 152–168 (1994). [https://doi.org/10.1287/moor.19.1.152](https://doi.org/10.1287/moor.19.1.152). Author manuscript, Theorems 3.8 and 3.13–3.14 and Algorithm 3.7 consulted.
- [CS09] Y. Carmon, A. Shwartz. *Markov decision processes with exponentially representable discounting*. Operations Research Letters 37(1), 51–55 (2009). [https://doi.org/10.1016/j.orl.2008.10.005](https://doi.org/10.1016/j.orl.2008.10.005). Full author manuscript consulted.
- [LERS17] I. Lee, M. A. Epelman, H. E. Romeijn, R. L. Smith. *Simplex Algorithm for Countable-State Discounted Markov Decision Processes*. Operations Research 65(4), 1029–1042 (2017). [https://doi.org/10.1287/opre.2017.1598](https://doi.org/10.1287/opre.2017.1598). Author manuscript, assumptions and convergence analysis consulted.
- [AM22] N. Akbarzadeh, A. Mahajan. *Conditions for indexability of restless bandits and an O(K^3) algorithm to compute Whittle index*. Advances in Applied Probability 54, 1164–1192 (2022). [https://doi.org/10.1017/apr.2021.61](https://doi.org/10.1017/apr.2021.61). Corrected author version used; corrigendum [https://doi.org/10.1017/apr.2022.77](https://doi.org/10.1017/apr.2022.77).
- [LZ10] K. Liu, Q. Zhao. *Indexability of Restless Bandit Problems and Optimality of Whittle's Index for Dynamic Multichannel Access*. IEEE Transactions on Information Theory 56(11), 5547–5567 (2010). [https://doi.org/10.1109/TIT.2010.2068950](https://doi.org/10.1109/TIT.2010.2068950).
- [CLS22] G. Chen, S. C. Liew, Y. Shao. *Uncertainty-of-Information Scheduling: A Restless Multiarmed Bandit Framework*. IEEE Transactions on Information Theory 68(9), 6151–6173 (2022). [https://doi.org/10.1109/TIT.2022.3177891](https://doi.org/10.1109/TIT.2022.3177891). Average-cost and concave-belief-cost scope distinguished from (1).
- [L25] K. Liu. *Relaxed Indexability and Index Policy for Partially Observable Restless Bandits*. Management Science 71(12), 10106–10121 (2025). [https://doi.org/10.1287/mnsc.2022.02831](https://doi.org/10.1287/mnsc.2022.02831). Main results and electronic-companion spectral first-crossing analysis consulted.
- [LJ26] K. Liu, Q. Jia. *From Relaxed Indexability to Exact Indexability: A t-Step Approach for Partially Observable Restless Bandits*. arXiv:2608.24167v3 (6 September 2026). [https://arxiv.org/abs/2608.24167v3](https://arxiv.org/abs/2608.24167v3). Theoretical lookahead and numerical stopping rules distinguished.
- [NMP26] J. Niño-Mora, Á. Pellitero García. *A belief-state restless bandit model for treatment adherence: Whittle indexability via partial conservation laws*. arXiv:2601.06976v2 (15 June 2026). [https://arxiv.org/abs/2601.06976](https://arxiv.org/abs/2601.06976). Discounted reset-belief price breakpoints and their accumulation results consulted in the 45-page second version, retrieved on 26 November 2026.

- [LUA26] S. Liyanaarachchi, S. Ulukus, N. Akar. *Multi-Stage Structured Estimators for Information Freshness*. arXiv:2601.18763v1 (26 January 2026). [https://arxiv.org/abs/2601.18763v1](https://arxiv.org/abs/2601.18763v1). Section III, Lemma 1 and the freshness/SMDP scope consulted.
- [CUA26] I. Cosandal, S. Ulukus, N. Akar. *Minimizing Age of Incorrect Information in Pull-Based Remote Estimation of a Markov Source*. arXiv:2610.22265v1 (15 October 2026). [https://arxiv.org/abs/2610.22265v1](https://arxiv.org/abs/2610.22265v1). Sections IV–VI, waiting-time cap and observation assumptions consulted.

The literature comparison is scoped to the identified primary materials. Failure to find an equivalent theorem is not an exhaustive novelty certificate. Classical contraction, weighted-discount structure, real-mode sign dominance, threshold indices, and regenerative elimination are explicitly credited above.
