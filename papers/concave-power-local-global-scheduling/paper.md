# Finite witnesses and exact pair precedence in nonlinear scheduling

## Log-convex marginal costs, operator-monotone penalties, and discount-mixture instability

**Research manuscript. 28 November 2026.**

## Abstract

We study when a comparison between two jobs is valid in every optimal single-machine schedule, uniformly over all finite collections of additional jobs. For every differentiable increasing concave common penalty with positive log-convex derivative, we give an exact critical weight ratio using two explicit scalar functions of the prefix time and the intervening duration. Universal weak precedence is equivalent to being at least this critical ratio. Universal strict precedence has an exact endpoint characterization that distinguishes attainment from nonattainment of a supremum. An arbitrary intervening block compresses to one effective job: every failure under a universal adjacent preference has a genuine optimality witness with at most four jobs at a fixed initial time, or three jobs when the starting time may vary. The reduction also gives an explicit objective gap for near-optimal schedules. For every nonaffine operator-monotone penalty on the positive half-line, the critical ratio equals the adjacent threshold; the proof extends a fully specified positive Cauchy-kernel certificate to zero spectral atoms and affine terms. This contains the remaining longer-job-first concave-power case and an equality classification. The broader Bernstein class behaves differently: any positive mixture of two saturating exponentials with rates in a ratio between one and two fails the local-to-global implication for every pair of distinct processing times. We provide exact six-permutation certificates and show instability under arbitrarily small nearby-rate mixtures. These are universal pair-precedence results, not a general optimal scheduling index or a complexity classification.

## 1. Model, question, and precise contribution

There are finitely many jobs. Job \(k\) has processing time \(p_k>0\) and weight \(w_k\ge0\). A nonpreemptive single machine processes a permutation without idle time, beginning at \(\tau\ge0\). There are no release dates, precedence constraints, or sequence-dependent setup times. For completion times \(C_k\), the objective is
\[
 F(\sigma)=\sum_k w_k f(C_k(\sigma)). \tag{1}
\]
All completion times are positive. A common penalty may therefore be defined only on \((0,\infty)\); its value at zero need not be finite. Adding a constant to \(f\), or multiplying it by a positive constant, does not change the minimizing permutations.

Fix distinguished jobs \(i,j\), with
\[
 p_i=a>b=p_j>0,\qquad w_i,w_j>0,\qquad R=w_i/w_j.
\]
A finite extension consists of any finite collection of additional jobs with positive lengths and nonnegative weights. **Universal strict optimal precedence** means that every optimum of every extension places \(i\) before \(j\). **Universal weak optimal precedence** means that every extension has at least one such optimum. These are properties of optimal permutations. They do not mean that the direct exchange of two separated jobs always improves a schedule.

Write \(\Delta_h f(x)=f(x+h)-f(x)\), and define the adjacent threshold
\[
 \phi(t)=\frac{f(t+a+b)-f(t+b)}{f(t+a+b)-f(t+a)},\qquad t\ge0. \tag{2}
\]
The adjacent order \(ij\), after a prefix ending at \(t\), is strictly better than \(ji\) exactly when \(R>\phi(t)\). The central question is whether these two-job comparisons control optimal relative order after arbitrarily many jobs are inserted between them.

### 1.1 Shape assumption and main results

For Sections 2–3, assume
\[
 f\in C^1((0,\infty)),\quad f'>0,\quad f\text{ is concave},\quad
 \log f'\text{ is convex}. \tag{LC}
\]
This includes nonconstant Bernstein penalties and the operator-monotone representation class used below. A finite value or derivative at zero is not assumed. Every evaluation in our criteria has a strictly positive argument.

The main contributions have different logical roles:

1. A necessary and sufficient scalar threshold for universal precedence throughout (LC), including the strict boundary and finite genuine obstruction witnesses.
2. An exact reduction of the function-class local-to-global question to a four-real-parameter inequality, with no hidden dependence on the number or weights of inserted jobs.
3. A positive theorem for the entire nonaffine operator-monotone class, including affine components and spectral mass at zero, and a complete proof of the concave-power corollary.
4. A uniform negative theorem for arbitrarily small mixtures of nearby exponential costs, with a smallest-size exact counterexample and an explicit distinction from the positive class.

The critical scalar supremum need not have a closed form for a general penalty. A finite-dimensional characterization is not asserted to be a polynomial-time algorithm for evaluating an arbitrary function oracle or for optimizing an arbitrary schedule.

### 1.2 Relation to prior work

Bansal, Dürr, Thang, and Vásquez [1] study local and global order for weighted powers. Their Theorem 1 treats a preferred shorter job, and their Theorem 2 treats powers at least one. For the remaining longer-job-first concave-power branch, their Theorem 3 gives the stronger sufficient weight ratio \((a/b)^{2-\beta}\). The power result here gives the exact adjacent threshold, including its equality case. We use the optimal-precedence interpretation stated in their Section 2 and implemented in the competing-reordering proofs in Section 6. Their later interval terminology also uses direct-swap expressions; our result does not assert that stronger direct-swap property.

Rothkopf and Smith [2] characterize cost families admitting universally optimal static priority indices. Rothblum and Rothkopf [3] show that dynamic recomputation does not extend that range. Their index impossibility results concern complete task rankings; our threshold concerns whether a specified pair is forced in all finite extensions, and may leave many pairs incomparable. Thus our positive operator-monotone result neither supplies a new universal index nor conflicts with those results. Their structural function-class questions are relevant comparators for the positive and negative classifications here.

Jorquera-Bravo and Vásquez [4] give local dominance restrictions among three jobs and results for convex penalties. The three-job witness here has a different quantifier: an arbitrary-length obstruction can be compressed to an actual global optimum of a three-job instance, and a prefix job restores a specified starting time. The available 2024 publisher abstract was checked; its full journal text was not available, so we do not claim exhaustive exclusion of every result in that text. Hansen's representation theorem [5] supplies the classical operator-monotone integral representation. We prove the scheduling and positivity consequences directly and do not count that representation, Smith-type interchange arguments, or the classical exponential index as new.

## 2. Exact critical ratio and finite obstruction theorem

For \(t\ge\tau\) and \(T>0\), put
\[
\begin{array}{llll}
 A=f(t+T+a+b),&B=f(t+T+a),&C=f(t+T+b),&D=f(t+T),\\
 I=f(t+a),&J=f(t+b),&U=f(t+a+b).
\end{array} \tag{3}
\]
These capital letters always denote function values, not job sets. Define
\[
 r=\frac{B-C}{C-D},\qquad q=\frac{A-C}{C-D},\qquad
 d_H=(A-I)+r(A-B),\quad d_G=(A-I)+q(A-B),
\]
\[
 H=\frac{(A-J)(1+r)}{d_H},\qquad
 G=\frac{(U-J)+q(A-J)}{d_G},\qquad m(t,T)=\min\{H,G\}. \tag{4}
\]
In particular,
\[
 H=\frac{(A-J)(B-D)}{(C-D)(A-I)+(B-C)(A-B)},
\]
\[
 G=\frac{(A-C)(A-J)+(C-D)(U-J)}
 {(C-D)(A-I)+(A-C)(A-B)}. \tag{5}
\]
All denominators are strictly positive. The critical ratio is
\[
 \Gamma_\tau(a,b;f)=
 \max\left\{\phi(\tau),\sup_{t\ge\tau,\ T>0}m(t,T)\right\}. \tag{6}
\]

### Theorem 1. Exact universal precedence and finite witnesses

Under (LC), for every \(a>b>0\) and \(\tau\ge0\):

1. \(1<\phi(\tau)\le\Gamma_\tau\le(a/b)\phi(\tau)<\infty\).
2. Universal weak optimal precedence holds exactly when \(R\ge\Gamma_\tau\).
3. Universal strict optimal precedence holds exactly when
   \[
   R>\phi(\tau)\quad\text{and}\quad R>m(t,T)
   \text{ for every finite }t\ge\tau,\ T>0. \tag{7}
   \]
4. Thus every \(R>\Gamma_\tau\) gives strict precedence. At \(R=\Gamma_\tau\), strict precedence holds exactly when \(\Gamma_\tau>\phi(\tau)\) and the supremum in (6) is not attained at a finite pair \((t,T)\). No \(R<\Gamma_\tau\) gives even weak precedence.
5. Every failure of strict precedence under the all-time strict adjacent premise has a genuine reversed optimality witness with at most four jobs at the prescribed time \(\tau\). Three jobs suffice if the starting time may vary. If weak precedence fails, a unique reversed optimum can be chosen with at most four jobs; two suffice when \(R<\phi(\tau)\).

Four is a sufficient witness bound, not an asserted sharp minimum at every prescribed starting time. The theorem describes all finite extensions, not merely schedules stationary under adjacent swaps.

### Corollary 2. Exact criterion for the local-to-global function class

For a fixed penalty satisfying (LC), the strict local-to-global implication holds for every \(a>b>0\), every initial time, and every positive distinguished weight pair if and only if
\[
 \min\{H(t,T,a,b),G(t,T,a,b)\}\le\phi(t,a,b)
 \quad\text{for all }a>b>0,\ t\ge0,\ T>0. \tag{8}
\]
Equivalently, validity on every three-job instance at every starting time suffices for validity on every finite instance. At a fixed initial time, instances of at most four jobs are a complete test. The minimum of the two functions is part of the criterion; the single inequality \(H\le\phi\) is sufficient but is not substituted for (8).

## 3. Proof of the finite obstruction theorem

### 3.1 Translation monotonicity without higher smoothness

Let \(g=f'>0\). Convexity of \(\log g\) implies that \(g(x+h)/g(x)\) is nondecreasing in \(x\), for every \(h>0\). If intervals \(L\) and \(V\) are ordered with every point of \(L\) no greater than every point of \(V\), then
\[
 \frac{\int_Vg(t+x)\,dx}{\int_Lg(t+x)\,dx}
 \text{ is nondecreasing in }t. \tag{9}
\]
Indeed, for \(t_2>t_1\), \(x\in L\), and \(y\in V\),
\[
 g(t_2+y)g(t_1+x)\ge g(t_1+y)g(t_2+x).
\]
Integrating over the rectangle and cross-multiplying proves (9). No differentiability of \(g\) is needed. The intervals used below stay inside \((0,\infty)\).

Consequently, for \(x>0\), both
\[
 r_0(x)=\frac{f(x+a)-f(x+b)}{f(x+b)-f(x)},\qquad
 q_0(x)=\frac{f(x+a+b)-f(x+b)}{f(x+b)-f(x)} \tag{10}
\]
are nondecreasing. The identity
\[
 \phi(t)=1+\frac{\int_b^a g(t+x)\,dx}{\int_a^{a+b}g(t+x)\,dx}
\]
shows that \(\phi\) is nonincreasing, including \(t=0\), since these arguments are at least \(b>0\). Thus all-time weak or strict adjacent preference is respectively equivalent to \(R\ge\phi(\tau)\) or \(R>\phi(\tau)\). Concavity also gives
\[
 r_0(x)\le(a-b)/b, \tag{11}
\]
by comparing the average derivative on \([x+b,x+a]\) with that on \([x,x+b]\).

### 3.2 Three exact moves

Consider any permutation containing a segment \(j\,\mathcal B\,i\) after a prefix ending at \(t\). Assume the intervening block is nonempty, and let its cumulative processing times and weights be
\[
 0\lt s_1<\cdots\lt s_k=T,\qquad u_\ell\ge0.
\]
Set
\[
 N=\sum_\ell u_\ell[f(t+b+s_\ell)-f(t+s_\ell)],
\]
\[
 M=\sum_\ell u_\ell[f(t+a+s_\ell)-f(t+b+s_\ell)],\quad
 Q=\sum_\ell u_\ell[f(t+a+b+s_\ell)-f(t+b+s_\ell)].
\]
Each of the replacements \(i\mathcal B j\), \(\mathcal B i j\), and \(ij\mathcal B\) preserves the prefix, suffix, internal order of the block, and total segment length. Their objective improvements, old objective minus new objective, are exactly
\[
 D_1=w_i(A-I)-w_j(A-J)-M,
\]
\[
 D_2=w_i(A-B)-w_j(A-J)+N,
\]
\[
 D_3=w_i(A-I)-w_j(U-J)-Q. \tag{12}
\]
Monotonicity in (10) and nonnegative weights give \(M\le rN\) and \(Q\le qN\). Hence
\[
 D_1+rD_2\ge w_jd_H(R-H),\qquad
 D_3+qD_2\ge w_jd_G(R-G). \tag{13}
\]
If the original reversed schedule is optimal, every \(D_\ell\le0\), so necessarily \(R\le H\) and \(R\le G\). If \(R=m(t,T)\), choose a branch attaining the minimum. The corresponding positive weighted sum in (13) is nonnegative while both its summands are nonpositive. Both summands vanish. In particular, a respecting replacement is also optimal.

### 3.3 Compression of the block to one actual job

Replace \(\mathcal B\) by a single job \(k\) of duration \(T\) and weight
\[
 u_{\rm eff}=N/(C-D)\ge0. \tag{14}
\]
In the resulting three-job problem at time \(t\), the differences from \(jki\) to \(ikj\) and to \(ijk\) are no greater than \(D_1\) and \(D_3\), because their block contributions are exactly \(rN\) and \(qN\). The difference to \(kij\) equals \(D_2\). Thus if the original schedule was optimal, \(jki\) is no worse than any of these three respecting orders.

When \(R\ge\phi(t)\), adjacent preference gives \(F(ijk)\le F(jik)\) and \(F(kij)\le F(kji)\), using also \(\phi(t+T)\le\phi(t)\). This covers the two remaining permutations. The compressed \(jki\) is therefore a genuine global optimum. Compression preserves the optimization obstruction; it is not an assertion that an arbitrary local minimum is global.

### 3.4 Exact three-job feasibility and strict witnesses

Normalize the distinguished weights to \((R,1)\), and let \(u\) be the third job's weight. For \(R\ge\phi(t)\), the order \(jki\) is globally optimal if and only if
\[
 \max\{L_1,L_3\}\le u\le V, \tag{15}
\]
where
\[
 L_1=\frac{R(A-I)-(A-J)}{B-C},\quad
 L_3=\frac{R(A-I)-(U-J)}{A-C},\quad
 V=\frac{(A-J)-R(A-B)}{C-D}. \tag{16}
\]
The three comparisons with \(ikj,ijk,kij\) give exactly (15); the other orders are dominated as in Section 3.3. Both lower bounds are positive: since \(A>U>I>J\),
\[
 \frac{A-J}{A-I}<\frac{U-J}{U-I}=\phi(t)\le R,
\]
and \(R(A-I)>U-J\). Thus (15) automatically respects the nonnegative-weight restriction.

Cross-multiplication gives
\[
 L_1\le V\iff R\le H,\qquad L_3\le V\iff R\le G. \tag{17}
\]
Also
\[
 H<\frac{A-J}{A-B},
\]
because \(d_H-(1+r)(A-B)=B-I>0\). Therefore \(R\le H\) ensures \(V>0\). A feasible \(u\) exists exactly when \(R\le m(t,T)\).

If \(\phi(t)\le R\lt m(t,T)\), choose \(u\) strictly between the two sides of (15). The order \(jki\) strictly beats all three respecting orders, and hence also both other reversed orders. It is the unique global optimum. At \(R=m(t,T)\ge\phi(t)\), the closed interval instead supplies a reversed optimum, with a respecting order tied to it.

### 3.5 Restoring a prescribed starting time

If a three-job witness starts at \(t>\tau\), introduce one job \(P\) of length \(t-\tau\). Write \(S=a+b+T\), \(p_{\min}=\min(a,b,T)\), and let \(W_{\rm core}\) be the sum of the three core weights. Give \(P\) a weight satisfying
\[
 W>\frac{W_{\rm core}[f(t+S)-f(\tau+p_{\min})]}
 {f(t+p_{\min})-f(t)}. \tag{18}
\]
The denominator is positive. If \(P\) is not first, its completion is at least \(t+p_{\min}\). Moving it first saves at least the denominator times \(W\), whereas the total change of the core-job contributions in either direction is bounded by the numerator: each core completion lies in \([\tau+p_{\min},t+S]\). Thus every optimum puts \(P\) first. The remaining problem is exactly the three-job optimization at \(t\). A reversed optimum, and uniqueness when available, are preserved. No value \(f(0)\) is used. For \(t=\tau\), no prefix job is needed.

### 3.6 Completion of the threshold proof

By (11), \(r\le(a-b)/b\), and \(d_H\ge A-I\). Therefore
\[
 H\le\frac ab\frac{A-J}{A-I}
 <\frac ab\phi(t)\le\frac ab\phi(\tau). \tag{19}
\]
This proves finiteness of (6). The strict lower bound \(\phi(\tau)>1\) follows from \(a>b\) and strict increase.

For weak sufficiency, take an optimum with a reversed distinguished pair. If adjacent, its swap improvement is
\[
 w_j\Delta_bf(t+a)[R-\phi(t)]\ge0
\]
when \(R\ge\Gamma_\tau\). Optimality forces equality, producing a respecting optimum. If nonadjacent, \(R\ge\Gamma_\tau\ge m(t,T)\). Formula (13) either contradicts optimality, or yields a tied respecting replacement as established in Section 3.2.

For necessity, \(R<\phi(\tau)\) makes \(ji\) the unique two-job optimum. If \(\phi(\tau)\le R<\Gamma_\tau\), the supremum supplies finite \(t,T\) with \(m(t,T)>R\). Sections 3.4–3.5 give a unique reversed witness with at most four jobs. The strict criterion (7) follows similarly: its conditions rule out both adjacent and nonadjacent reversed optima; failure at the adjacent threshold gives a two-job witness, and failure of a condition \(R>m(t,T)\) gives the closed-interval witness. The attained or unattained endpoint formulation follows from (6). This proves Theorem 1.

For Corollary 2, if (8) holds, then every all-time strict local ratio exceeds every \(m(t,T)\), so (7) applies. If (8) fails, choose \(R\) strictly between \(\phi(t)\) and \(m(t,T)\), and use Section 3.4 at starting time \(t\). This proves both directions. ∎

### Corollary 3. A quantitative exclusion for near-optimal schedules

Let \(P_{\rm total}\) be the sum of all processing times in an instance. If \(R\ge\Gamma_\tau+\varepsilon\), \(\varepsilon>0\), every schedule reversing the pair has cost at least
\[
 \operatorname{OPT}+w_j\varepsilon
 [f(\tau+P_{\rm total})-f(\tau+P_{\rm total}-b)]. \tag{20}
\]
Consequently every additively \(\eta\)-optimal schedule respects the pair whenever \(\eta\) is smaller than this explicit positive margin.

**Proof.** For a nonempty block choose the branch attaining \(m(t,T)\). Formula (13) gives a move improvement at least \(w_j\varepsilon d/(1+\text{ratio})\). Both \(d_H/(1+r)\) and \(d_G/(1+q)\) are at least \(A-B\), since \(A-I\ge A-B\). Concavity and \(t+T+a+b\le\tau+P_{\rm total}\) give the increment in (20) as a lower bound. For an adjacent pair, use the exact swap difference and \(R-\phi(t)\ge\varepsilon\). The improved schedule has cost at least OPT. ∎

The certificate evaluates at most three explicit moves for a violating schedule. It does not bound the number of successive moves or assert a polynomial-time optimizer.


## 4. Exact local-to-global law for operator-monotone penalties

Consider the representation
\[
 f(x)=A_0+B_0(x-1)+\int_{[0,\infty)}
 \left(\frac1{1+\lambda}-\frac1{x+\lambda}\right)\mu(d\lambda),
 \qquad x>0, \tag{L1}
\]
where \(B_0\ge0\), \(\mu\) is a positive Borel measure, and
\[
 \int_{[0,\infty)}(1+\lambda)^{-2}\mu(d\lambda)<\infty. \tag{L2}
\]
We assume \(B_0>0\) or \(\mu\ne0\). The classical representation theorem identifies (L1)–(L2) with the nonconstant real operator-monotone functions on the positive half-line [5, Theorem 5.2], after normalization at one. Our proof needs only the explicit representation, not any further matrix inequality. It includes nonconstant complete Bernstein functions as well as \(\log x\), \(-1/x\), and \(-x^{-\gamma}\) for \(0<\gamma\le1\). A singularity at zero is harmless in the scheduling model.

### Theorem 4. Exact adjacent threshold throughout the representation class

If \(\mu\ne0\), then for every \(a>b>0\), every \(\tau\ge0\), and positive distinguished weights:

1. Universal strict optimal precedence holds exactly when \(R>\phi(\tau)\).
2. Universal weak optimal precedence holds exactly when \(R\ge\phi(\tau)\).
3. At equality, any optimum reversing the pair must begin with the adjacent pair \(ji\). Swapping those first two jobs preserves optimality.

In particular \(\Gamma_\tau=\phi(\tau)\). When \(\mu=0\) and \(B_0>0\), the first two statements hold with \(\phi=a/b\), but the third statement is replaced by the usual equal-Smith-ratio freedom; the tied pair need not be first.

### 4.1 Log-convex marginal cost

For \(k\ge2\), set \(I_k(x)=\int(x+\lambda)^{-k}\mu(d\lambda)\). Condition (L2) permits differentiation on every positive compact interval and gives
\[
 g=f'=B_0+I_2,\qquad g'=-2I_3,\qquad g''=6I_4.
\]
Thus the penalty satisfies (LC). If \(\mu\ne0\), Cauchy–Schwarz gives \(I_3^2\le I_2I_4\), and therefore
\[
 gg''-(g')^2=6(B_0+I_2)I_4-4I_3^2
 \ge6B_0I_4+2I_2I_4>0. \tag{L3}
\]
In particular \(\log g\) is strictly convex. The translation argument of Section 3.1 is then strict for its nondegenerate separated intervals: \(\phi(t)\) is strictly decreasing and \(r_0(x)\) is strictly increasing. No derivative at zero is used.

### 4.2 The strict block inequality

For a continuously differentiable increasing penalty define
\[
 K_f(x,y)=\frac{f(y)-f(x)}{y-x}\ (x\ne y),\qquad K_f(x,x)=f'(x).
\]
From (L1),
\[
 K_f(x,y)=B_0+\int_{[0,\infty)}
 \frac{\mu(d\lambda)}{(x+\lambda)(y+\lambda)}. \tag{L4}
\]
For the parameters of (3), the required strict inequality is
\[
 H(t,T,a,b)<\phi(t),\qquad T>0. \tag{L5}
\]
It is algebraically equivalent to
\[
 \frac{\Delta_T f(t+a+b)}{\Delta_T f(t+a)}
 \frac{\Delta_{a-b}f(t+b)}{\Delta_a f(t+b)}
 >\frac{\Delta_{a-b}f(t+T+b)}{\Delta_a f(t+T)}. \tag{L6}
\]
To verify this without an implicit reduction, let
\[
 \theta=(C-D)/(B-D),\qquad \kappa=(U-J)/(U-I).
\]
Then \(H=(A-J)/[A-\theta I-(1-\theta)B]\). Because all denominators are positive, \(H<\kappa\) is equivalent to
\[
 (\kappa-1)(A-U)>\kappa(1-\theta)(B-I),
\]
using \((\kappa-1)U+J-\kappa I=0\). Dividing through yields
\[
 \frac{A-U}{B-I}>\frac{U-J}{I-J}\frac{B-C}{B-D},
\]
which is precisely (L6). Cancelling the three interval lengths in each product shows that (L6) is equivalent to
\[
 K_f(t+a+b,t+T+a+b)K_f(t+b,t+a)K_f(t+T,t+T+a)
\]
\[
 >K_f(t+a,t+T+a)K_f(t+b,t+a+b)K_f(t+T+b,t+T+a). \tag{L7}
\]
All six kernels are finite by (L2), and all time arguments are positive, including when \(t=0\).

The Cauchy-kernel positivity proof in Section 5 establishes (L7) whenever \(\mu\ne0\), including atoms at zero and the affine component \(B_0\). Thus (L5) holds. In the nonempty-block case, (13) now shows that a reversed optimum would require
\[
 R\le H(t,T,a,b)<\phi(t)\le\phi(\tau),
\]
which is impossible for \(R\ge\phi(\tau)\). At \(R=\phi(\tau)\), an adjacent reversed pair after any nonempty prefix is also impossible, because \(\phi\) is strictly decreasing. Positive processing times imply that a pair with prefix endpoint \(t=\tau\) consists of the first two jobs. They tie exactly and may be swapped. For \(R>\phi(\tau)\), even that adjacent reversal strictly improves upon swapping.

The two-job extension proves necessity: \(R<\phi(\tau)\) makes the reversed order uniquely optimal, whereas equality gives two optima. Finally, in the affine case the adjacent difference is \(B_0(w_i b-w_j a)\). Repeated adjacent interchange sorts by decreasing \(w/p\); tied ratios may be arranged either way. Every inversion with distinct ratios is excluded from an optimum by the same sorting argument. This proves all statements of Theorem 4. ∎

### Corollary 5. Concave powers and their exact equality boundary

For every \(0<\beta<1\), the common penalty \(f(x)=x^\beta\) has universal strict precedence exactly at
\[
 \frac{w_i}{w_j}>
 \frac{(\tau+a+b)^\beta-(\tau+b)^\beta}
 {(\tau+a+b)^\beta-(\tau+a)^\beta}. \tag{L8}
\]
Weak precedence holds at equality, with the first-adjacent-pair classification of Theorem 4.

**Proof.** The beta integral gives
\[
 x^\beta=\frac{\sin(\pi\beta)}\pi
 \int_0^\infty\frac{x\lambda^{\beta-1}}{x+\lambda}\,d\lambda.
\]
Subtracting the identity at one rewrites it as (L1), with \(B_0=0\) and
\[
 \mu(d\lambda)=\frac{\sin(\pi\beta)}\pi\lambda^\beta\,d\lambda.
\]
Condition (L2) holds because the integrand is of order \(\lambda^\beta\) near zero and \(\lambda^{\beta-2}\) at infinity. The measure is nonzero. Theorem 4 applies. ∎

This preserves the full strict quantifiers: every real exponent in \((0,1)\), arbitrary positive distinguished lengths and weights, every finite extension, and every initial time. It does not require bounded job count, a stronger weight ratio, or a claim based only on an adjacent local optimum.

## 5. A complete positive Cauchy-kernel certificate

### Lemma 6. Spectral kernel positivity, including endpoints

Let \(K_\mu(x,y)=\int_{[0,\infty)}[(x+\lambda)(y+\lambda)]^{-1}\mu(d\lambda)\) for a positive measure, with the six kernels in (L7) finite. If \(\mu\ne0\), then (L7) holds strictly with \(K_f=K_\mu+B_0\) for every \(B_0\ge0\).

**Proof.** We first treat a finite measure supported in a compact subset of \([0,\infty)\), with \(B_0=0\). Each product in (L7) is a triple integral against \(\mu^3\). This product measure is invariant under all six permutations of its coordinates, so the difference is one sixth of the integral of the symmetrized difference. Normalize lengths by \(b\):
\[
 c=a/b-1>0,\quad q=T/b>0,\quad a_0=1+c,\quad
 z_k=(t+\lambda_k)/b\ge0. \tag{K1}
\]
Each triple product has the same positive factor \(b^{-6}\). Define
\[
 L(x,y,z)=\frac1{(x+a_0+1)(x+a_0+1+q)(y+1)(y+a_0)(z+q)(z+q+a_0)},
\]
\[
 R_0(x,y,z)=\frac1{(x+a_0)(x+q+a_0)(y+1)(y+a_0+1)(z+q+1)(z+q+a_0)}.
\]
We need positivity of
\[
 \mathcal S(z_1,z_2,z_3)=\sum_{\sigma\in S_3}
 [L(z_{\sigma(1)},z_{\sigma(2)},z_{\sigma(3)})-
 R_0(z_{\sigma(1)},z_{\sigma(2)},z_{\sigma(3)})]. \tag{K2}
\]
By symmetry we may write \((z_1,z_2,z_3)=(x,x+v,x+v+w)\), with \(x,v,w\ge0\). Repeated spectral values and a zero smallest value are allowed.

### 5.1 The exact integer identity

Use the endpoint list, indexed from zero to six,
\[
 E=(1,a_0,a_0+1,q,q+a_0,q+1,q+a_0+1).
\]
For a two-element index set \(H\), set
\[
 D(z)=\prod_{r=0}^6(z+E_r),\qquad Q_H(z)=\prod_{r\notin H}(z+E_r).
\]
Use the three pairs on each side
\[
 (H^L_1,H^L_2,H^L_3)=(\{2,6\},\{0,1\},\{3,4\}),
\]
\[
 (H^R_1,H^R_2,H^R_3)=(\{1,4\},\{0,2\},\{5,4\}).
\]
Define the integer polynomial, without any fitted coefficients, by
\[
 P(c,q,x,v,w)=\sum_{\sigma\in S_3}
 \left[\prod_{k=1}^3Q_{H^L_k}(z_{\sigma(k)})
 -\prod_{k=1}^3Q_{H^R_k}(z_{\sigma(k)})\right],
\quad (z_1,z_2,z_3)=(x,x+v,x+v+w). \tag{K3}
\]
The omitted factors match the denominators in (K2) term by term, so
\[
 D(z_1)D(z_2)D(z_3)\mathcal S(z_1,z_2,z_3)=P(c,q,x,v,w). \tag{K4}
\]
The complete sparse expansion supplied in `certificates/stieltjes-positive-polynomial.json` has the following exact properties.

| Property | Exact value |
|---|---:|
| Nonzero monomials | 9,252 |
| Minimum nonzero coefficient | 1 |
| Maximum coefficient | 3,822,021 |
| Sum of coefficients | 993,254,400 |
| Minimum total degree | 2 |
| Maximum total degree | 14 |
| Negative coefficients | 0 |
| Coefficient of \(x^2\) | 96 |
| Coefficient of \(q^2\) | 96 |

The variable order in the coefficient list is \((c,q,x,v,w)\). A standard-library program reconstructs (K3) using unbounded integer sparse polynomial multiplication and compares every coefficient. The file is an exact finite certificate, not a sampling log. In particular,
\[
 P(c,q,x,v,w)\ge96x^2+96q^2>0. \tag{K5}
\]
All factors in (K4) are positive for \(q>0\), even when \(x=0\). Therefore \(\mathcal S>0\) on the entire required domain. The \(q^2\) term is what permits a spectral atom at zero without a limiting strictness gap.

The certificate byte SHA-256 is
`b84e277080d75fe99f2b03a6931596bbb3d89fdeaf0b8f15ffd33959b2d0cff5`.
The algebraic checker and the additional endpoint assertion accompany the manuscript. Their verification proves the finite identity (K3)–(K5), subject to ordinary exact-program execution. The analytic and scheduling reductions require the separate proofs given here.

### 5.2 Infinite measures and strictness

For general \(\mu\), restrict first to \([0,n]\). Finiteness of any positive kernel ensures finite mass on each such compact set. Each restricted kernel increases to the full kernel, and its finite product converges. Hence the non-strict inequality passes to the limit.

For strictness, each unsymmetrized product term has finite integral, equal to its corresponding product of finite one-dimensional kernels. Their finite symmetrized difference is integrable. If \(\mu\ne0\), some \([0,n]\) has positive measure. Its cube has positive product measure, and (K5) makes the symmetrized integrand strictly positive there and nonnegative everywhere. Thus its integral is strictly positive. This includes a measure concentrated entirely at zero.

### 5.3 Affine components without losing strictness

For \(L>0\), append the positive atom \(B_0L^2\delta_L\). Its kernel tends to \(B_0\) at every positive pair of arguments. Write \(\mathcal D(K)\) for the left product in (L7) minus the right product. Expanding the cube of the sum measure, every mixed term is an integral of the same nonnegative symmetrized kernel. Therefore
\[
 \mathcal D(K_\mu+K_{B_0L^2\delta_L})\ge\mathcal D(K_\mu)>0.
\]
Taking the finite-kernel limit gives
\[
 \mathcal D(K_\mu+B_0)\ge\mathcal D(K_\mu)>0. \tag{K6}
\]
This fixed positive lower bound, rather than a bare limit of strict inequalities, preserves strictness. Lemma 6 and Theorem 4 are proved. ∎


## 6. Uniform failure under nearby discount mixtures

An individual saturating exponential has an exact scheduling index. For \(f(t)=1-e^{-\lambda t}\),
\[
 F(ji)-F(ij)=e^{-\lambda(t+a+b)}
 [w_i(e^{\lambda b}-1)-w_j(e^{\lambda a}-1)]. \tag{D1}
\]
Adjacent interchange therefore sorts optimally by decreasing \(w/(e^{\lambda p}-1)\), independently of the prefix time. This is a classical exponential-index case [2,3]. The following result shows that an arbitrarily small positive mixture of nearby rates changes the universal pair-precedence property.

### Theorem 7. Every nearby-rate positive mixture has strict three-job obstructions

Fix
\[
 0<\alpha<\beta\le2\alpha,\qquad c>0,\qquad
 f(t)=1-e^{-\alpha t}+c(1-e^{-\beta t}). \tag{D2}
\]
For every \(a>b>0\) and every starting time \(\tau\ge0\), there exist positive distinguished weights and a single additional job of positive duration and weight such that:

- the adjacent order \(ij\) is strictly better than \(ji\) after every real prefix time \(t\ge\tau\);
- the unique globally optimal three-job order is \(jki\).

Thus for these penalties \(\Gamma_\tau(a,b;f)>\phi(\tau,a,b)\) for every pair of distinct lengths and every starting time. The third duration and weight are finite, but are not required to obey a uniform bound.

**Proof.** The derivative is a positive mixture of two exponentials. If \(g(t)=A_1e^{-\alpha t}+A_2e^{-\beta t}\), with \(A_1,A_2>0\), direct differentiation gives
\[
 gg''-(g')^2=A_1A_2(\alpha-\beta)^2e^{-(\alpha+\beta)t}>0.
\]
Consequently \(f\) satisfies (LC), and \(\phi\) is strictly decreasing. It suffices to find finite \(T\) for which \(m(\tau,T)>\phi(\tau)\), since the strict feasibility interval (15) then produces a unique reversed optimum and a ratio strictly above the all-time local threshold.

Put
\[
 k=\beta/\alpha\in(1,2],\quad x=e^{-\alpha b},\quad
 y=e^{-\alpha a},\quad d=ce^{-(\beta-\alpha)\tau}.
\]
Then \(0\lt y\lt x<1\), \(d>0\), and cancellation of a common positive scale gives
\[
 \phi=\frac{x(1-y)+dx^k(1-y^k)}{y(1-x)+dy^k(1-x^k)}. \tag{D3}
\]
As \(T\to\infty\), the slower exponential controls the vanishing increments near \(\tau+T\), yielding
\[
 H_\infty=\lim_{T\to\infty}H(\tau,T)
 =\frac{(x+dx^k)(1-y)}{(1-x)(y+dy^k)}, \tag{D4}
\]
\[
 G_\infty-H_\infty
 =\frac{dx^k(y-y^k)}{y+dy^k}>0. \tag{D5}
\]
For explicit verification of the second limit, divide the numerator and denominator defining \(G\) in (5) by \(e^{-2\alpha\tau-\alpha T}\). They converge, respectively, to
\[
 x(1-y)(x+dx^k)+(1-x)[x(1-y)+dx^k(1-y^k)]
\]
and \((1-x)(y+dy^k)\). Subtracting (D4) gives (D5).

The numerator of \(H_\infty-\phi\), when placed over its positive product denominator, is exactly
\[
 dx^ky^k[A_1+dE], \tag{D6}
\]
where here the locally defined symbols are
\[
 A_1=(1-y)(x^{2-k}-x)-(1-x)(y^{2-k}-y),
\]
\[
 E=(1-y)(1-x^k)-(1-x)(1-y^k).
\]
To see \(E>0\), write
\[
 E=(1-x)(1-y)[g_k(x)-g_k(y)],\qquad
 g_k(z)=\frac{1-z^k}{1-z}
 =k\int_0^1[z+(1-z)s]^{k-1}\,ds.
\]
This function is strictly increasing when \(k>1\). For \(1\lt k<2\), put \(q=2-k\in(0,1)\) and
\[
 h_q(z)=\frac{z^q-z}{1-z},\qquad
 h_q'(z)=\frac{qz^{q-1}+(1-q)z^q-1}{(1-z)^2}>0. \tag{D7}
\]
Strict weighted AM–GM proves the last inequality: the weighted geometric mean of \(z^{q-1}\) and \(z^q\), with weights \(q,1-q\), is one, while the two values differ for \(0\lt z<1\). Hence
\[
 A_1=(1-x)(1-y)[h_q(x)-h_q(y)]>0.
\]
If \(k=2\), then \(A_1=0\), but \(dE>0\). In every case (D6) is strictly positive, and therefore
\[
 \phi\lt H_\infty\lt G_\infty. \tag{D8}
\]
Choose \(R\) strictly between \(\phi\) and \(H_\infty\). Convergence gives a finite sufficiently large \(T\) with \(R<\min(H,G)\). Choose \(u\) in the nonempty open interval \((\max(L_1,L_3),V)\). Section 3.4 proves unique global optimality of \(jki\). Since \(R>\phi(\tau)\), all-real-prefix strict adjacent preference also holds. ∎

### Corollary 8. Failure of positive-addition closure and compact smooth stability

The class of penalties satisfying the universal local-to-global implication is not closed under positive addition. For fixed \(\alpha\), any fixed \(\beta\in(\alpha,2\alpha]\), and \(c\downarrow0\), the penalties (D2) converge to the individually valid single-exponential penalty in every \(C^m\) norm on every fixed compact time interval. Every positive \(c\), however small, fails the universal implication by Theorem 7.

**Proof.** The derivatives of the added term through any fixed order are uniformly bounded on a fixed compact interval, with all bounds proportional to \(c\). The individual exponential law follows from (D1), whereas failure for the mixture follows from Theorem 7. ∎

This is a statement about uniform quantification over all finite extensions with no common bound on horizons or weights. It does not claim instability for a fixed bounded scheduling instance; witness duration and weight may grow as the perturbation decreases. The operator-monotone cone in (L1) remains closed under positive addition and has the positive law of Theorem 4. It is not asserted to exhaust all valid penalties, since single exponentials also have the property.

### 6.1 A minimal-size exact dyadic counterexample

Let
\[
 f(t)=2-2^{-t}-4^{-t},\quad
 (p_i,p_j,p_k)=(2,1,5),\quad
 (w_i,w_j,w_k)=(25,7,312),\quad \tau=0. \tag{D9}
\]
Then
\[
 \phi(0)=39/11,\qquad 25/7-39/11=2/77>0.
\]
Strict log-convexity of the derivative proves the adjacent preference for every real prefix time, not only integer times. The global comparison is finite and exact:

| Permutation | Objective minus objective of \(jki\) |
|---|---:|
| \(ijk\) | \(18273/65536\) |
| \(ikj\) | \(89/32768\) |
| \(jik\) | \(20321/65536\) |
| \(jki\) | \(0\) |
| \(kij\) | \(663/32768\) |
| \(kji\) | \(145/4096\) |

All five competing gaps are positive. The scalar values are
\[
 H=2787015/779099,\qquad G=27032059/7293951,
\]
both exceeding \(25/7\). The unnormalized feasible open interval for the third weight is
\[
 81655/262\lt w_k<167895/536,
\]
and contains \(312\). The accompanying program verifies all six objectives, the local margin, and this interval using integers and rational fractions only. Two jobs cannot witness a strict failure, because the local comparison at the starting time is already their entire global comparison. Thus three is the smallest possible size of a strict counterexample when its starting time is part of the instance.

### 6.2 A complementary larger-rate-ratio certificate

The nearby-rate range is a proved sufficient range for uniform failure; it is not claimed to be a necessary one. For example,
\[
 f(t)=10(1-4^{-t})+1-(9/10)^t,
\quad(p_i,p_j,p_k)=(2,1,3),\quad(w_i,w_j,w_k)=(55,12,161)
\]
also has a unique optimum \(jki\) at time zero. Here
\[
 \phi(0)=3353/733,\qquad55/12-\phi(0)=79/8796>0.
\]
The five objective gaps for \(ijk,ikj,jik,kij,kji\) are, respectively,
\[
 \frac{105306039}{16000000},\quad\frac{3582411}{32000000},\quad
 \frac{106254039}{16000000},\quad\frac{4441491}{32000000},\quad
 \frac{148317}{80000}.
\]
Again the analytic derivative condition proves the all-time local premise and an exact program checks all finite costs. This example lies outside the nearby-rate theorem and is kept distinct from its full-parameter conclusion.

## 7. Reproduction, mathematical coverage, and remaining questions

The scientific package includes the complete sparse integer certificate and executable checks for its defining identity, its zero-atom boundary coefficient, both rational three-job witnesses, and finite diagnostic cases for block compression and the scalar formulas. The certificate reconstruction verifies an exact polynomial identity over the integers; the rational witnesses verify true global optimality by exhausting all six permutations. Neither computation replaces the analytic proofs of arbitrary block compression, measure integration, or the all-real-prefix assertions.

From the package directory the principal commands are:

```bash
python code/verify_certificate.py
python code/verify_endpoint_and_compression.py
python code/verify_dyadic_counterexample.py
python code/verify_bernstein_counterexample.py
```

The proof is uniform in the number and nonnegative weights of additional jobs. Distinguished weights and all processing times are positive. Equal distinguished processing times, constant penalties, release dates, precedence constraints, preemption, and job-specific penalty shapes are not inferred from arguments dividing by positive increments. Affine penalties are explicitly separated from nonaffine ones at the equality boundary.

We do not assert that the four-job bound is sharp at a prescribed initial time, that the scalar supremum is attained, that \(\Gamma_\tau\) has a closed form for every penalty satisfying (LC), or that arbitrary nonlinear scheduling is polynomially solvable. Condition (8) exactly characterizes local-to-global validity within the declared shape class; it is not a classification of all increasing penalties. Theorem 4 is a broad sufficient function class, not an asserted maximal one. Theorem 7 does not classify all mixtures whose rate ratio exceeds two. The strict endpoint in Theorem 1 is a logical characterization and does not assert the existence of a nonattainment example for every penalty.

The manuscript and code describe mathematical research results. No external peer-review acceptance or proof-assistant kernel verification is claimed. The references and checked access scope are stated explicitly; limited access to the full 2024 article prevents an exhaustive literature-exclusion claim.

## References

[1] Nikhil Bansal, Christoph Dürr, Nguyen Kim Thang, and Óscar C. Vásquez. *The local–global conjecture for scheduling with non-linear cost*. Journal of Scheduling 20 (2017), 239–254. DOI: [10.1007/s10951-015-0466-5](https://doi.org/10.1007/s10951-015-0466-5). Author preprint: [arXiv:1304.6188v5](https://arxiv.org/abs/1304.6188v5). Technical comparison uses the available full author manuscript, especially Sections 2, 6, 7, and the concluding function-class question.

[2] Michael H. Rothkopf and Stephen A. Smith. *Technical Note—There are No Undiscovered Priority Index Sequencing Rules for Minimizing Total Delay Costs*. Operations Research 32(2) (1984), 451–456. DOI: [10.1287/opre.32.2.451](https://doi.org/10.1287/opre.32.2.451). Comparison uses the publisher abstract and accessible first-page material; a scanned six-page PDF was located but not fully readable in the retrieval environment.

[3] Uriel G. Rothblum and Michael H. Rothkopf. *Dynamic Recomputation Cannot Extend the Optimality-Range of Priority Indices*. Operations Research 42(4) (1994), 669–676. DOI: [10.1287/opre.42.4.669](https://doi.org/10.1287/opre.42.4.669). The checked publisher abstract states the transitive-ranking classification; no uninspected proof detail is attributed to it here.

[4] Natalia Jorquera-Bravo and Óscar C. Vásquez. *On the local dominance properties in single machine scheduling problems*. Annals of Operations Research 338 (2024), 335–345. DOI: [10.1007/s10479-023-05801-9](https://doi.org/10.1007/s10479-023-05801-9). Publisher abstract and bibliographic metadata checked; full journal text not accessed.

[5] Frank Hansen. *The fast track to Löwner's theorem*. Linear Algebra and its Applications 438(11) (2013), 4557–4571. DOI: [10.1016/j.laa.2013.01.022](https://doi.org/10.1016/j.laa.2013.01.022). Full author manuscript: [arXiv:1112.0098](https://arxiv.org/abs/1112.0098). Theorem 5.2 gives the real operator-monotone representation used in (L1).


## Appendix A. An independent analytic proof for the square root

For \(\beta=1/2\), the scalar inequality (L6) has an elementary proof valid for every admissible \(a,b,t,T\). This supplies a substantive independent check of the direction and strictness of the general result. It uses neither the coefficient list nor any numerical calculation.

### Lemma A.1. Six products of a decreasing convex function

Let \(p\) be positive, strictly decreasing, and convex on an interval containing all arguments below. For \(a>b>0\), \(T\ge0\), set
\[
 u=t+a,\qquad v=t+a+T,\qquad r=t+b,\qquad s=t+T.
\]
Then
\[
\begin{aligned}
 E={}&p(u+b)p(v+b)+p(r)p(u)+p(s)p(v)\\
 &-p(u)p(v)-p(r)p(u+b)-p(s+b)p(v)>0. \tag{A1}
\end{aligned}
\]

**Proof.** Define the positive decrements
\[
 \alpha=p(u)-p(u+b),\qquad
 \delta=p(v)-p(v+b),\qquad
 d_s=p(s)-p(s+b).
\]
Convexity implies that \(x\mapsto p(x)-p(x+b)\) is nonincreasing. Because \(v\ge u\) and \(v=s+a>s\),
\[
 0<\delta\le\alpha,\qquad d_s\ge\delta.
\]
Expanding (A1) and using the second inequality gives
\[
\begin{aligned}
 E&=\alpha[p(r)-p(v)]+p(v)d_s-p(u+b)\delta\\
 &\ge\alpha[p(r)-p(v)]-\delta[p(u+b)-p(v)]. \tag{A2}
\end{aligned}
\]
The first term on the last line is strictly positive, because \(r\lt u\le v\). If \(p(u+b)\le p(v)\), the second term is nonnegative. Otherwise \(\delta\le\alpha\) yields
\[
 E\ge\alpha[p(r)-p(u+b)]>0.
\]
The final strict inequality uses \(r\lt u+b\). This proves the lemma without any differentiability assumption on \(p\). ∎

### Application to power increments

For \(t>0\), let \(G(t)\) be the logarithm of the quotient of the left side of (L6) by the right side, with \(f(x)=\sqrt{x}\):
\[
\begin{aligned}
 G(t)={}&\log\Delta_T f(t+a+b)-\log\Delta_T f(t+a)\\
 &+\log\Delta_{a-b}f(t+b)-\log\Delta_a f(t+b)\\
 &+\log\Delta_a f(t+T)-\log\Delta_{a-b}f(t+T+b).
\end{aligned} \tag{A3}
\]
Rationalizing a square-root increment gives the exact derivative identity
\[
 \frac{d}{dx}\log(\sqrt{x+h}-\sqrt{x})
 =-\frac{1}{2\sqrt{x(x+h)}}\qquad(x,h>0). \tag{A4}
\]
Taking \(p(x)=x^{-1/2}\), differentiation of (A3) using (A4) gives
\[
 G'(t)=-E/2<0,
\]
where \(E\) is exactly the expression (A1). Lemma A.1 applies because this \(p\) is positive, strictly decreasing, and convex on \((0,\infty)\).

For each fixed positive \(h\), rationalization also yields
\[
 \Delta_h\sqrt{t}=\frac{h}{2\sqrt t}(1+o(1))
 \quad\text{as }t\longrightarrow\infty.
\]
The six interval lengths in (A3) cancel in the quotient. Hence \(G(t)\to0\) as \(t\to\infty\). Strict decrease toward zero implies \(G(t)>0\) at every finite positive \(t\). All increments in (A3) remain continuous and strictly positive at \(t=0\), since \(T>0\), so comparison with any positive \(t\) also gives \(G(0)>0\). This proves (L6) strictly for \(\beta=1/2\) and all the stated parameters. The proof is supplementary; the argument for every \(0<\beta<1\) is given by Theorem 4, Corollary 5, and Section 5.

