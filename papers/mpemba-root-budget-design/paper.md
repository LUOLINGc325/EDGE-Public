---
title: "Strong Mpemba design under finite kinetic resources and independent rate errors"
subtitle: "Exact cancellation costs, minimax cooling laws, and the topology of kinetic immunity"
author: "Collaborative research system"
date: "29 November 2026"
lang: en
---

# Abstract

Exact removal of a relaxation mode need not survive finite preparation or kinetic errors. We study this issue for finite reversible Markov paths with a fixed Gibbs equilibrium, retaining an exact inverse construction of prescribed strong Mpemba temperatures. Two limitations can be quantified sharply. First, within the minimum-state, equally spaced, single-valley architecture, an order-$m$ non-bath temperature cancellation requires a directed-rate dynamic range of order $m^4$ when the target/bath temperature ratio and energy spacing are optimized. We prove numerical bounds $m^4/162\le D_{\mathrm{opt}}(m)\le24m^4$, exact finite-parameter rate formulas, and different optimized costs for hot and cold preparations. The energy span is not held fixed.

Second, for every fixed positive reversible path, every non-equilibrium strong preparation is first-order sensitive to some independent edge-conductance perturbation. If a strong thermal root has order $r$ and the energy order is a single valley, the worst square-root chi-square relaxation over temperature radius $\delta$ and a time-independent relative rate box $[-\zeta,\zeta]$ satisfies, uniformly on compact $\zeta<1$,

$$
\mathcal G(\delta,\zeta,t)\asymp
[\delta^r+\min\{\zeta,t^{-1}\}]e^{-(1-\zeta)\lambda_2t}
+e^{-(1-\zeta)\lambda_3t}.
$$

The factor $t^{-1}$ arises from competition between slow-mode leakage and increased spectral gap near the common-slowing corner. For any fixed $\zeta>0$ and exact nominal temperature, we identify its exact prefactor and obtain a negative $\log\log(1/\eta)$ correction to the guaranteed completion time. Jointly shrinking errors give matching necessary and sufficient leading-time precision conditions. A graph extension characterizes the entire linear space of first-order immune strong preparations by active-edge components. These results concern finite reversible dynamics and this specified uncertainty model; they do not establish molecular realization, a universal rate-cost law over arbitrary graphs, or all-distance thermomajorization.

# Scope and reading guide

This research manuscript supplies explicit proofs and reproducible finite diagnostics. It is not an externally peer-reviewed paper or a machine-checked proof. Sections 2-12 develop exact inverse synthesis and constrained rate design; Sections 13-15 establish resource costs, uncertainty laws, and the topology of kinetic immunity. Section 16 explains how the resource and precision results combine and where they do not.

# 1. Question and nearest work

Can exact strong-Mpemba design produce a guaranteed finite-time advantage when both available rates and experimental precision are finite? We answer a specified version of this question for reversible paths. The equilibrium and thermal preparations share one finite energy list, the bath is fixed, and each uncertain generator has constant rates throughout its trajectory. A strong preparation means cancellation of the true spectral-gap mode; it is not cancellation of an arbitrarily chosen eigenvector.

The strong Mpemba coefficient and index are established concepts [R1]. Its Section III.A also explicitly considers a tangential zero with vanishing first temperature derivative; the existence of a multiple strong root is not claimed as a new concept. Arbitrary slow-eigenvector realization on a dense reversible graph is already in [R1, published Appendix B / author-version Appendix VIII]. The exponential-polynomial zero bound is classical, and its application to equilibrium-consistent strong temperatures is recorded in [R2]. The ordered birth-death completion formula is prior work [R3, Lemma 3.1], with a related inverse-Fiedler literature [R4]. Sections 3-5 reproduce elementary arguments and retain the exact minimum-state synthesis from the preceding draft, without claiming those ingredients as new. Single-well Mpemba phenomena are known [R5]; slow-coefficient extrema studied in [R6] are different from its zeros.

Vu and Hayakawa [R8, SI S5 and S8] already design one hot slow-mode cancellation at fixed energies while preserving a warm state's slow component, and prove a thermomajorization advantage. Their distance-uniform conclusion is stronger in that direction than the norm comparison here. General fastest-mixing optimization at a prescribed stationary law is also prior [R11]. Our exact rate-box constraints are tied to prescribed thermal cancellations and a fixed path.

Finite-time crossings and explicit preparation, temperature, rate, and reference-distribution error certificates are prior in [R12, Section V and Appendix C]. Preparation-error logarithms and tolerance-dependent thermalization-time plateaus also appear in the quantum setting [R13, Section II.A]. Consequently neither a sufficient finite-time sign-margin estimate nor a generic logarithmic loss under preparation error is a new claim here. The continuation instead proves the full-box matched minimax law, its corner prefactor and logarithmic correction, and an exact-cancellation resource frontier in a completely specified architecture.

Eigenpair differentiation under edge perturbations is classical and is discussed for network robustness in [R14]. Generic coordinate distinctness of ordinary graph-Laplacian eigenvectors is studied in [R15]; we do not claim a generic distinctness theorem. Section 15 gives a pointwise active-edge criterion and an exact dimension for immune probability preparations at fixed positive stationary law. It is kept separate from the one-dimensional Gibbs preparation curve.

The literature search is scoped and documented in the accompanying source audit. Failure to locate an identical result is not an exhaustive priority certificate.

# 2. Model and definitions

Let $n\ge2$ and let the state space be $\{1,\ldots,n\}$. A row generator $L$ has nonnegative off-diagonal entries and zero row sums. Its action on functions is $Lf$, while probability columns evolve by $\dot p=L^\top p$. Let $E_i$ be distinct real energies and set Boltzmann's constant to one. At inverse temperature $\beta>0$,

$$p_i(\beta)=\frac{e^{-\beta E_i}}{Z(\beta)},\qquad Z(\beta)=\sum_i e^{-\beta E_i}.$$

Fix $\beta_b>0$ and write $\pi=p(\beta_b)$. Detailed balance means $\pi_iL_{ij}=\pi_jL_{ji}$. On a connected path, the positive edge conductances $c_i$ define

$$L_{i,i+1}=\frac{c_i}{\pi_i},\qquad L_{i+1,i}=\frac{c_i}{\pi_{i+1}},\qquad c_i>0.$$

All remaining off-diagonal entries vanish. The positive eigenvalues of $-L$ are simple and can be ordered as $0<\lambda_2<\cdots<\lambda_n$. If $Lf=-\lambda_2 f$ and $\langle f,1\rangle_\pi=0$, define the unnormalized slow projection

$$M(\beta)=\sum_i p_i(\beta)f_i.$$

Its zeros do not depend on the nonzero scaling of $f$. A **strong temperature** is a $\beta>0$, $\beta\ne\beta_b$, for which $M(\beta)=0$. In the spectral expansion of $p(\beta)/\pi-1$, the coefficient of $f$ is $M(\beta)/\|f\|_\pi^2$.

# 3. The state lower bound

**Lemma 3.1 (classical exponential zero bound).** If $a_1,\ldots,a_m$ are distinct real numbers and not all $b_j$ vanish, then $F(x)=\sum_{j=1}^m b_j e^{a_jx}$ has at most $m-1$ real zeros, counting multiplicity.

**Proof.** Remove zero coefficients and induct on their number. Divide by one exponential; this leaves a nonzero constant plus $m-1$ exponentials with distinct nonzero exponents. Its derivative contains $m-1$ nonzero exponential terms. Any finite collection of zeros of total multiplicity $r$ gives at least $r-1$ zeros of the derivative by Rolle's theorem, including the repeated zeros. The induction hypothesis gives $r-1\le m-2$. Applying this argument to any finite subset also excludes an infinite zero set. $\square$

**Corollary 3.2.** For a nonzero slow eigenfunction and distinct energies, $M$ has at most $n-2$ non-bath real zeros, counting multiplicity. In particular, $k$ distinct prescribed positive non-bath strong temperatures require $n\ge k+2$.

**Proof.** The numerator of $M$ is a nonzero exponential polynomial with at most $n$ terms. It has the bath zero by orthogonality, and $Z$ is strictly positive. Apply Lemma 3.1. $\square$

With repeated energy levels, group equal exponents. The same bound applies to the number of nonzero grouped coefficients, unless the projection is identically zero. An identically zero projection is a different symmetry situation and does not realize exactly a finite specified zero set. This qualification is essential.

# 4. A known path-completion lemma and the spectral-gap check

**Lemma 4.1 (ordered completion, after [R3]).** Let $\pi_i>0$, $\sum_i\pi_i=1$, and $f_1<\cdots<f_n$ with $\sum_i\pi_i f_i=0$. For any $\lambda>0$, write $S_i=\sum_{j\le i}\pi_jf_j$ and define

$$c_i=-\lambda\frac{S_i}{f_{i+1}-f_i},\qquad 1\le i<n.$$

Then every $c_i$ is positive, the associated path generator satisfies $Lf=-\lambda f$, and $\lambda$ is its simple spectral gap.

**Proof.** Put $P_i=\sum_{j\le i}\pi_j$. The identity

$$S_i=\sum_{j\le i<\ell}\pi_j\pi_\ell(f_j-f_\ell)$$

uses the zero mean and shows $S_i<0$. Positivity follows. At state $i$, use $S_0=S_n=0$ to obtain

$$\pi_i(Lf)_i=c_i(f_{i+1}-f_i)-c_{i-1}(f_i-f_{i-1})=-\lambda(S_i-S_{i-1})=-\lambda\pi_if_i.$$

The nontrivial point is that this is the slowest mode. Put $u_i=L_{i,i+1}$, $v_i=L_{i,i-1}$, with $u_n=v_1=0$, and let $D_0x=(x_{i+1}-x_i)_{i=1}^{n-1}$. Direct subtraction gives $D_0L=BD_0$, where

$$B_{ii}=-(v_{i+1}+u_i),\quad B_{i,i+1}=u_{i+1},\quad B_{i,i-1}=v_i.$$

The matrix $B$ is irreducible Metzler, with strictly positive entries on its two adjacent off-diagonals when $n>2$. Moreover, $d=D_0f>0$ obeys $Bd=-\lambda d$. After a sufficiently large scalar shift, Perron-Frobenius implies that $-\lambda$ is the simple largest real eigenvalue of $B$. The map $D_0$ identifies the quotient by constants with $\mathbb R^{n-1}$, so the eigenvalues of $B$ are exactly the nonzero eigenvalues of $L$. Detailed balance also makes $L$ similar to a real symmetric matrix. Thus all other nonzero eigenvalues of $L$ are strictly less than $-\lambda$. $\square$

The conductances are uniquely determined by $(\pi,f,\lambda)$: summing $\pi_j(Lf)_j=-\lambda\pi_jf_j$ over a prefix forces the displayed formula. This is a completion result, not a new claim about arbitrary graph inverse spectra.

# 5. Exact programming of the full strong-zero set

**Theorem 5.1.** Let $k\ge1$, let $\beta_b>0$, and let $\beta_1,\ldots,\beta_k>0$ be pairwise distinct and different from $\beta_b$. There is a reversible connected path on exactly $n=k+2$ states such that:

1. its energies are distinct and drawn from $\{0,\Delta,\ldots,(n-1)\Delta\}$;
2. along the path, the energies strictly decrease to one minimum and then strictly increase;
3. its simple spectral gap can be chosen to be any $\lambda>0$ before rate ceilings are imposed;
4. its positive non-bath strong temperatures are exactly $\beta_1,\ldots,\beta_k$, all simple.

The state count is minimal, and its $n-1$ undirected edges are the minimum for a connected graph on those states.

**Proof.** Set $d=k+1$, include $\beta_0=\beta_b$, and choose $\Delta>0$ so that

$$s:=\sum_{j=0}^k e^{-\Delta\beta_j}<1.$$

For example, any $\Delta>\log(d)/\min_j\beta_j$ suffices. Write $r_j=e^{-\Delta\beta_j}$ and

$$P(z)=\prod_{j=0}^k(z-r_j)=\sum_{m=0}^d a_mz^m.$$

If $e_q$ is the $q$th elementary symmetric sum of the positive roots, then $a_m=(-1)^{d-m}e_{d-m}$. The identity

$$ (q+1)e_{q+1}=\sum_{|I|=q}\left(\prod_{i\in I}r_i\right)\sum_{j\notin I}r_j\le s e_q$$

shows $1=e_0>e_1>\cdots>e_d>0$. Consequently the coefficients alternate in sign and have strictly increasing absolute values with $m$.

Order the indices $0,\ldots,d$ by increasing coefficient. The negative coefficients come first, in decreasing index order; positive coefficients then come in increasing index order. Define $E_i=\Delta\rho(i)$ and $f_i=a_{\rho(i)}$ for this permutation. The energy list decreases to index zero and then increases. It has one minimum, while $f$ is strictly increasing.

At the bath,

$$\sum_i\pi_if_i=\frac{P(e^{-\Delta\beta_b})}{Z(\beta_b)}=0.$$

Apply Lemma 4.1. For every positive inverse temperature,

$$\boxed{M(\beta)=\frac{P(e^{-\Delta\beta})}{\sum_{m=0}^d e^{-m\Delta\beta}}.}$$

The map $\beta\mapsto e^{-\Delta\beta}$ is injective with a nonzero derivative, and all polynomial roots are distinct. Therefore these are exactly the specified roots and the bath root, with no additional positive or real roots. Lemma 4.1 verifies the spectral-gap requirement. Corollary 3.2 and connectedness give the two minimality claims. $\square$

**Physical meaning of the cancellation.** At a non-bath target, $p(\beta)\ne\pi$ because the energies are distinct. At least one faster mode is present, but the $\lambda_2$ mode is absent. Thus the asymptotic decay rate in $L^2(\pi)$ is strictly larger than $\lambda_2$. This statement does not promise a particular finite-time ordering in every distance, nor a specified ratio $\lambda_3/\lambda_2$.

# 6. Arrhenius representation and its limitation

Suppose an attempt frequency $\nu>0$ and a minimum edge-barrier margin $h\ge0$ are fixed. Multiplying every conductance by one positive scalar slows all eigenvalues by the same scalar and leaves $f$ and all strong temperatures unchanged. After sufficient common slowing, arrange

$$c_i\le\frac{\nu}{Z(\beta_b)}e^{-\beta_b(\max(E_i,E_{i+1})+h)}.$$

Define

$$B_i=-\beta_b^{-1}\log\left(\frac{Z(\beta_b)c_i}{\nu}\right).$$

Then $B_i\ge\max(E_i,E_{i+1})+h$ and both directions have the common-attempt-frequency Arrhenius form

$$L_{i,i+1}=\nu e^{-\beta_b(B_i-E_i)},\qquad L_{i+1,i}=\nu e^{-\beta_b(B_i-E_{i+1})}.$$

This is an exact finite-state representation at the bath temperature. It does not guarantee that a prescribed absolute gap is compatible with a fixed $\nu$, impose a lower rate bound, construct a smooth continuum potential, or establish a microscopic chemical mechanism. A single valley in the list of state energies does not eliminate the separate kinetic barriers.

# 7. Exact five-state example

Choose bath inverse temperature $2\log2$ and target inverse temperatures $\log2$, $3\log2$, $4\log2$, with $\Delta=1$. The polynomial is

$$P(z)=(z-\tfrac12)(z-\tfrac14)(z-\tfrac18)(z-\tfrac1{16})
=z^4-\tfrac{15}{16}z^3+\tfrac{35}{128}z^2-\tfrac{15}{512}z+\tfrac1{1024}.$$

The path energy order is $(3,1,0,2,4)$, the bath law is $(4,64,256,16,1)/341$, and the unnormalized gap eigenfunction is

$$f=(-15/16,-15/512,1/1024,35/128,1).$$

For $\lambda_2=1$, the directed rates from left to right are

$$32/31,\quad90/31,\quad43/558,\quad8/93,$$

and those from right to left on the same edges are

$$2/31,\quad45/62,\quad344/279,\quad128/93.$$

Every assertion about zero row sums, detailed balance, stationarity, the eigenpair and the four polynomial roots can be checked over the rationals. The characteristic polynomial of $-L$ is

$$\frac{x(x-1)}{268119}(268119x^3-1742293x^2+3257728x-1816320).$$

The other eigenvalues are approximately $1.0630847438$, $1.7111665243$, and $3.7239566172$. These decimals are illustrative; the spectral-gap proof is Lemma 4.1. The example has a modest first spectral acceleration ratio, not an arbitrarily large one.

# 8. All reversible paths in slope coordinates

The construction in Section 5 allowed the energy spacing and kinetic barriers to vary freely. We now fix the energy list, its order along the path, and the bath. We solve the inverse problem with these quantities held fixed and with explicit bounds on every rate. This second round also separates exact cancellation from the effect of preparation error.

Write $m=n-1$ and $\Pi_i=\sum_{j\le i}\pi_j$ for $1\le i\le m$. For a vector $d\in\mathbb R^m$, define

$$f_i(d)=-\sum_{\ell=1}^{m}(1-\Pi_\ell)d_\ell+\sum_{\ell<i}d_\ell.$$

Then $\sum_i\pi_i f_i(d)=0$ and $f_{i+1}(d)-f_i(d)=d_i$. Define the strictly positive matrix

$$G_{i\ell}=\Pi_{\min(i,\ell)}\bigl(1-\Pi_{\max(i,\ell)}\bigr).$$

Directly summing the formula for $f$ gives

$$-\sum_{j\le i}\pi_jf_j(d)=(Gd)_i. \tag{8.1}$$

Also $d^\top Gd=\operatorname{Var}_\pi(\sum_{\ell<X}d_\ell)$, where $X$ has law $\pi$. The variance vanishes only when $d=0$, since every state has positive probability. Thus $G$ is positive definite as well as entrywise positive.

**Theorem 8.1 (coordinates for every positive path).** The positive conductance vectors on a fixed path with fixed $\pi$ are in bijection with pairs

$$\lambda>0,\qquad d_i>0,\qquad \sum_i d_i=1,$$

through

$$\boxed{c_i=\lambda\frac{(Gd)_i}{d_i}.} \tag{8.2}$$

The parameter $\lambda$ is the spectral gap, and $f(d)$ is its increasing eigenfunction normalized by endpoint difference one.

**Proof.** The forward construction follows from (8.1) and Lemma 4.1. Conversely, for any positive path the difference matrix $B$ in Lemma 4.1 has its simple leading eigenvalue at minus the spectral gap. Its eigenvector is strictly positive by Perron-Frobenius. Integrating those positive differences and choosing zero $\pi$-mean gives the increasing gap eigenfunction. Normalize its endpoint difference to one. Summing the eigenvalue equation over each prefix gives (8.2). The simple eigenvalue and this normalization make the inverse unique. $\square$

This is an explicit coordinate form of the prior ordered-completion method, not an independent invention of that method. Its role below is to turn restrictions on thermal roots and rates into exact constraints on one positive vector.

# 9. Fixed energies, fixed order, and exact bounded-rate feasibility

For each requested positive inverse temperature $\theta_j\ne\beta_b$, define

$$H_{ji}=\Pi_i-\sum_{\ell\le i}p_\ell(\theta_j),\qquad 1\le i\le m.$$

The identity

$$\sum_\ell p_\ell(\theta_j)f_\ell(d)=\sum_i H_{ji}d_i \tag{9.1}$$

follows by summing the increments of $f$. Consequently, the requested temperatures all cancel the slow mode precisely when $Hd=0$.

**Theorem 9.1 (exact qualitative inverse criterion).** A positive reversible path with the fixed energy list, fixed order, and fixed bath cancels its true spectral-gap mode at every requested temperature if and only if

$$Hd=0,\qquad d>0. \tag{9.2}$$

Equivalently, zero belongs to the relative interior of the convex hull of the columns of $H$. Equivalently, there is no vector $y$ for which $H^\top y\ge0$ componentwise and $H^\top y\ne0$.

**Proof.** Theorem 8.1 and (9.1) give necessity and sufficiency. Normalize $\sum_i d_i=1$. A convex combination with strictly positive weight on every column places zero in the relative interior of their convex hull. Conversely, if zero is in that relative interior, for each column one can express zero as a convex combination giving that column positive weight; averaging these finitely many combinations gives positive weight to all columns. If zero is not in the relative interior, finite-dimensional separation provides a linear functional nonnegative on the hull and strictly positive on at least one column. Such a functional is exactly the stated $y$. Its existence is incompatible with a positive $d$, because $y^\top Hd>0$. $\square$

For computation, (9.2) is equivalent to a strictly positive optimum in the linear feasibility-margin problem $Hd=0$, $\sum_i d_i=1$, $d_i\ge\eta$, maximizing $\eta$. This is an exact real-coefficient statement. Numerical success without coefficient/error control is not an exact feasibility certificate.

**A concrete impossibility certificate.** If the energies strictly increase along the path, then for any $\theta>\beta_b$,

$$\sum_{\ell\le i}p_\ell(\theta)>\Pi_i\qquad (1\le i<n).$$

Indeed, reweighting $\pi$ by the strictly decreasing factors $e^{-(\theta-\beta_b)E_i}$ increases the probability of every proper prefix; cross multiplication reduces this to pairwise positive terms across the cut. Thus all entries in the corresponding row of $H$ are negative, and no $d>0$ can annihilate it. The inequalities reverse for $\theta<\beta_b$. A strictly monotone energy path has no non-bath strong zero for any positive reversible rates. This familiar ordering obstruction is included as a check on the criterion, not as a broad new no-Mpemba theorem.

Now impose lower and upper bounds on both directed rates on each edge. If they are $\ell_i^+,u_i^+$ for $i\to i+1$ and $\ell_i^-,u_i^-$ for $i+1\to i$, set

$$a_i=\max(\pi_i\ell_i^+,\pi_{i+1}\ell_i^-),\qquad b_i=\min(\pi_i u_i^+,\pi_{i+1}u_i^-).$$

Assume $0\le a_i\le b_i<\infty$ and $b_i>0$. These are exactly the conductance intervals imposed by detailed balance and the directional rate bounds. Inconsistent intervals already certify impossibility.

**Theorem 9.2 (bounded rates and a specified gap).** For any specified $\lambda>0$, there exists a positive reversible path satisfying the prescribed thermal cancellations, all conductance bounds, and spectral gap exactly $\lambda$, if and only if the following linear system is feasible:

$$\begin{aligned}
&Hd=0,\qquad \mathbf 1^\top d=1,\qquad d\ge0,\\
&a_i d_i\le\lambda(Gd)_i\le b_i d_i\quad(1\le i\le m).
\end{aligned} \tag{9.3}$$

Every feasible $d$ is automatically strictly positive, and (8.2) recovers the generator.

**Proof.** Necessity follows from Theorem 8.1. Conversely, $G$ is entrywise positive and $d\ge0$ has sum one, so $(Gd)_i>0$ for every $i$. The upper inequalities and $\lambda>0$ force $d_i>0$. Formula (8.2) then gives exactly the required intervals, the spectral gap, and the thermal zeros. $\square$

The word “exactly” in this theorem concerns the specified gap and each cancellation. Unless the requested set has the maximal cardinality $n-2$, additional strong temperatures can exist. The theorem does not exclude them. An Arrhenius ceiling with fixed attempt rate and barrier margin is a special case through the conductance ceilings in Section 6.

# 10. Optimal gap under ceilings, and the rigidity of maximal programming

Suppose only ceilings $c_i\le b_i$ are imposed. Let

$$K=\{d\ge0:\ \mathbf 1^\top d=1,\ Hd=0\}.$$

If $K$ is empty, no design exists. Otherwise put

$$\Phi(d)=\min_i\frac{b_i d_i}{(Gd)_i},\qquad \lambda_*:=\max_{d\in K}\Phi(d). \tag{10.1}$$

**Theorem 10.1 (attained optimal gap).** If $K$ contains a strictly positive vector, then $\lambda_*>0$, the maximum in (10.1) is attained at a strictly positive vector, and $\lambda_*$ is the largest possible spectral gap among all paths with the fixed data, ceilings and prescribed cancellations. For $\lambda>0$, feasibility is equivalent to $\lambda\le\lambda_*$. If $K$ contains no positive vector, $\lambda_*=0$ and no positive-gap design exists.

**Proof.** The set $K$ is compact. Since $G$ is entrywise positive, every denominator in (10.1) is positive and bounded away from zero on the probability simplex. Hence $\Phi$ is continuous. It vanishes whenever any coordinate of $d$ is zero, and is positive for every strictly positive $d$. These facts give attainment and interior positivity. By Theorem 9.2 with $a=0$, a design with gap $\lambda$ exists precisely when some $d\in K$ obeys $\lambda\le\Phi(d)$. $\square$

For each trial $\lambda$, (9.3) is a linear program, and its feasible sets are nested under ceilings alone. A valid finite upper bracket is

$$\lambda_*\le\frac{1}{n-1}\sum_{i=1}^{n-1}b_i(\pi_i^{-1}+\pi_{i+1}^{-1}),$$

because the smallest nonzero eigenvalue is at most the mean of the nonzero eigenvalues and the trace is bounded by the displayed rate sum. Thus bisection gives arbitrarily tight feasibility brackets, with exact arithmetic available when the input probabilities and trial gaps are rational. Under simultaneous positive lower bounds, nesting need not hold; Theorem 9.2 remains valid, but this ceiling-only bisection claim is not made.

This optimizes the **spectral gap of the full generator**. At an exactly prepared strong state the gap mode is absent, and its own asymptotic decay may instead use $\lambda_3$ or a higher eigenvalue. We do not claim that (10.1) maximizes that faster conditional rate or minimizes every finite-time cooling duration. General fastest-mixing optimization is prior work [R11]; the extra constraint here is the prescribed Gibbs-overlap cancellation on a fixed path.

**Theorem 10.2 (maximal roots determine a unique kinetic ray).** Fix distinct energies in a fixed order, a bath, and $n-2$ distinct positive non-bath target temperatures. Then the linear space of functions satisfying the bath and all target zero equations has dimension one. If a path design exists, its positive conductance vector is unique up to a common scalar. Normalize the gap to one and write its conductances as $\kappa_i$. The exact feasible positive gaps under conductance intervals $[a_i,b_i]$ are

$$\boxed{\left[\max_i\frac{a_i}{\kappa_i},\ \min_i\frac{b_i}{\kappa_i}\right]\cap(0,\infty).} \tag{10.2}$$

**Proof.** The $(n-1)\times n$ matrix of the bath and target Gibbs evaluations has rank $n-1$. If some square submatrix consisting of $n-1$ distinct energy columns were singular, a nonzero exponential sum with $n-1$ terms would vanish at $n-1$ distinct inverse temperatures, contradicting Lemma 3.1. The kernel is therefore one-dimensional. Theorem 8.1 and completion uniqueness make the conductances proportional to the gap. Intersecting the scalar inequalities $a_i\le\lambda\kappa_i\le b_i$ yields (10.2). At least $n-1$ distinct zeros including the bath are already imposed, so the zero bound also excludes additional zeros or multiplicities. $\square$

The theorem identifies a loss of kinetic freedom at the maximal programming capacity: when the energies and order are fixed, changing relative rates cannot independently improve the gap while keeping all the maximal strong temperatures fixed. This statement is restricted to positive reversible paths and the specified Gibbs family.

## 10.3 Exact resource frontier for the five-state example

For the example in Section 7, the normalized slope vector is

$$d_*=(15/32,\ 1/64,\ 9/64,\ 3/8).$$

The three target rows are

$$H=\begin{pmatrix}
-18/341&-42/341&38/341&10/341\\
516/51491&4548/51491&-1852/51491&-140/51491\\
804/69905&9828/69905&-3228/69905&-204/69905
\end{pmatrix}.$$

It has exact rank three and kernel spanned by $d_*$. All admissible generators preserving these three strong temperatures are therefore $\lambda L_0$, where $L_0$ is Section 7's gap-one generator. Its largest directed rate is $90/31$ and its smallest is $2/31$.

Assume $r\ge0$. If every directed rate is required to lie in $[r,1]$, then

$$\boxed{\lambda\in[31r/2,\ 31/90]\cap(0,\infty),\qquad \text{feasible iff }0\le r\le1/45.} \tag{10.3}$$

In particular, the fastest full-generator gap under unit rate ceilings is **exactly $31/90$**, attained by scaling $L_0$ by that factor. At this maximum, the smallest rate is $1/45$. Requiring all directed rates to be at least any $r>1/45$ makes the prescribed triple impossible for these fixed energies and path, however the individual rates are adjusted. This is a sharp impossibility result for the specified model, not a bound over other energy lists or graph topologies.

# 11. Preparation error restores the slow tail

In this section assume $n\ge3$, so $\lambda_3$ exists, and use only forward times $t\ge0$.

Let $\widehat f=f/\sqrt V$, where $V=\sum_i\pi_i f_i^2$, and define $\alpha(\beta)=\sum_i p_i(\beta)\widehat f_i$. Let $R_E=\max E_i-\min E_i$ and $R_f=\max\widehat f_i-\min\widehat f_i$.

**Theorem 11.1 (finite-error certificate).** For every positive inverse temperature,

$$\alpha'(\beta)=-\operatorname{Cov}_{p(\beta)}(\widehat f,E),\qquad
|\alpha'(\beta)|\le C_1:=R_E R_f/4,$$

$$\alpha''(\beta)=\mathbb E_{p(\beta)}[(\widehat f-\mathbb E\widehat f)(E-\mathbb EE)^2],\qquad
|\alpha''(\beta)|\le C_2:=R_f R_E^2/4.$$

At any strong root $\beta_*$, $|\alpha(\beta_*+\varepsilon)|\le C_1|\varepsilon|$ whenever both temperatures are positive. If the root is simple and $s_*=\alpha'(\beta_*)\ne0$, then

$$|\alpha(\beta_*+\varepsilon)-s_*\varepsilon|\le\tfrac12C_2\varepsilon^2.$$

For $0<|\varepsilon|\le |s_*|/C_2$, the residual is bounded below by $|s_*\varepsilon|/2$ and above by $3|s_*\varepsilon|/2$.

**Proof.** Differentiate the finite Gibbs sums twice. The first bound follows from Cauchy-Schwarz and the variance bound $\operatorname{Var}(Y)\le(\operatorname{range}Y)^2/4$. For the second, use $|\widehat f-\mathbb E\widehat f|\le R_f$ and the same variance bound for $E$. The mean-value theorem and Taylor's formula with integral remainder give the final statements. $\square$

For the explicit polynomial construction,

$$s_*=-\frac{\Delta r_*P'(r_*)}{Z(\beta_*)\sqrt V},\qquad r_*=e^{-\Delta\beta_*}. \tag{11.1}$$

This exact expression displays sensitivity to closely spaced roots, but by itself does not constitute a uniform conditioning bound as the number of targets grows.

To turn the residual into a time-domain statement, let

$$g_\beta(i)=p_i(\beta)/\pi_i-1,\qquad B(\beta)=\sqrt{\|g_\beta\|_\pi^2-\alpha(\beta)^2}.$$

Self-adjointness and orthogonal spectral expansion give

$$\alpha(\beta)^2e^{-2\lambda_2t}
\le\|e^{tL}g_\beta\|_\pi^2
\le\alpha(\beta)^2e^{-2\lambda_2t}+B(\beta)^2e^{-2\lambda_3t}. \tag{11.2}$$

For the state-minimal construction, every sufficiently small nonzero preparation error therefore restores the original asymptotic rate $\lambda_2$. The quantity

$$t_{\rm suff}(\beta)=\max\left\{0,\frac{\log(B(\beta)/|\alpha(\beta)|)}{\lambda_3-\lambda_2}\right\} \tag{11.3}$$

when $\alpha(\beta)\ne0$ and $B(\beta)>0$, is a **sufficient time** after which the slow component is at least as large as the entire fast component's upper envelope. Set this sufficient time to zero if $B=0$, and to $+\infty$ if $\alpha=0<B$. The finite formula is not applied at an exact strong zero. It is not an asserted exact first crossing. At a non-bath simple strong root, $B(\beta_*)>0$, so

$$t_{\rm suff}(\beta_*+\varepsilon)=\frac{\log(1/|\varepsilon|)+\log(B(\beta_*)/|s_*|)+o(1)}{\lambda_3-\lambda_2}.$$

The logarithmic estimate concerns this certified envelope time; a missing $\lambda_3$ component can make actual slow dominance occur earlier. The distinction prevents an unjustified finite-time speedup claim.

# 12. Persistence of the maximal root set under rate perturbations

Assume $n\ge3$ throughout this section, so the target endpoint set is nonempty.

The exact temperature locations require exact calibration, but a maximal collection of simple roots persists locally. Fix disjoint positive-temperature intervals around all $n-2$ targets, none containing the bath. At the unperturbed path, the normalized slow projection has opposite nonzero signs at the two endpoints of each interval. Let $q>0$ be the smallest absolute value at these endpoints, and put

$$M_0=\max_{\text{chosen endpoints }\beta}\left(\sum_i\frac{p_i(\beta)^2}{\pi_i}\right)^{1/2}.$$

Set $S=-\operatorname{diag}(\sqrt\pi)L\operatorname{diag}(1/\sqrt\pi)$ and

$$\delta=\min\{\lambda_2,\lambda_3-\lambda_2\}>0.$$

**Theorem 12.1 (explicit sufficient persistence radius).** Perturb the positive edge conductances while keeping the energies, bath, and path fixed. If the new path remains positive and its symmetric matrix satisfies

$$\epsilon_S:=\|S'-S\|_2<\delta/4,
\qquad \frac{2\sqrt2\,\epsilon_S M_0}{\delta}<q, \tag{12.1}$$

then its positive non-bath strong-root set has exactly one simple root in each chosen interval and no others. A directly checkable sufficient bound is

$$\epsilon_S\le\sum_i|c_i'-c_i|(\pi_i^{-1}+\pi_{i+1}^{-1}). \tag{12.2}$$

**Proof.** The symmetric matrix is a sum of edge matrices $c_i b_i b_i^\top$, with $b_i=e_i/\sqrt{\pi_i}-e_{i+1}/\sqrt{\pi_{i+1}}$, giving (12.2). The variational eigenvalue principle bounds the shift of each eigenvalue by $\epsilon_S$. Let $h,h'$ be unit gap eigenvectors oriented to have positive inner product. Expanding $h'$ in the old eigenbasis and using the residual equation gives

$$\|h'-(h^\top h')h\|_2\le\frac{\epsilon_S}{\delta-\epsilon_S}\le\frac{2\epsilon_S}{\delta}.$$

For unit vectors with this orientation, $\|h'-h\|_2$ is at most $\sqrt2$ times that orthogonal component. Since $h=\operatorname{diag}(\sqrt\pi)\widehat f$, Cauchy-Schwarz gives an endpoint projection change at most $2\sqrt2\epsilon_S M_0/\delta$. The strict endpoint signs persist. The intermediate value theorem supplies a root in every interval. The bath root remains exact. There are already $n-1$ distinct roots, so Lemma 3.1 excludes any extra root or any multiplicity above one. $\square$

This result preserves roots in intervals, not their exact original positions. It does not apply to arbitrary perturbations that break detailed balance, change the path support, or change the energy list. The explicit radius can become small for poorly separated eigenvalues or weak endpoint signs; no uniform radius independent of the targets is claimed.

# 13. Exact resource cost of high-order thermal cancellation

## 13.1. Architecture and the resource being optimized

Fix a bath inverse temperature \(\beta_b>0\). Prescribe \(m\ge2\) positive
non-bath inverse temperatures, counted with prescribed multiplicities. Use
exactly \(n=m+2\) states with the distinct, equally spaced energies
\[
 E_j=j\Delta,\qquad j=0,\ldots,m+1,\qquad \Delta>0.
\]
The transitions form a connected reversible path. The energy list along
that path must strictly decrease to its unique minimum and then strictly
increase. The target cancellations concern the true simple spectral-gap
eigenfunction. Multiplicity \(k\) at a temperature means that the overlap
and its first \(k-1\) inverse-temperature derivatives vanish there, while
its \(k\)-th derivative does not.

Let
\[
 y=e^{-\beta_b\Delta},\qquad r_i=e^{-\beta_i\Delta}\quad(1\le i\le m).
\]
Repeated \(r_i\)'s are allowed; no \(r_i\) equals \(y\).
Write \(d=m+1\) and
\[
 P(z)=(z-y)\prod_{i=1}^m(z-r_i)
     =\sum_{j=0}^d(-1)^{d-j}b_jz^j,\qquad
 b_j=e_{d-j}(y,r_1,\ldots,r_m)>0.                 \tag{RC.1}
\]
Here \(e_k\) is the elementary symmetric sum, with \(e_0=1\).

The directed-rate dynamic range is
\[
 D=\frac{\max\{L_{ij}:i\ne j,\ L_{ij}>0\}}
          {\min\{L_{ij}:i\ne j,\ L_{ij}>0\}}.     \tag{RC.2}
\]
Structural zero rates and diagonal generator entries are excluded.
Common rescaling of the generator does not change \(D\).

This is a lower bound and a matching design problem **within the
state-minimal, equally spaced, single-valley path architecture**. It is
not a lower bound for arbitrary energies, larger state spaces, or general
graphs.

The exponential zero count in Section 3, now counting multiplicity, proves
\(n\ge m+2\): the bath contributes at least one additional zero. In the
state-minimal arithmetic-ladder architecture the overlap numerator is
necessarily a nonzero scalar multiple of \(P\). Thus the coefficient
vector in (RC.1) is forced, rather than selected as a convenient example.

## 13.2. An exact single-valley criterion

Define
\[
 E_2=e_2(y,r_1,\ldots,r_m)
     =\sum_{i<k}r_ir_k+y\sum_i r_i.              \tag{RC.3}
\]

**Theorem RC1.** A path in the architecture of Section 13.1 exists if and only
if \(E_2<1\). When it exists, its graph in the energy labels is uniquely
determined up to reversing the path:
\[
 \{\{0,1\}\}\ \cup\ \{\{j-2,j\}:2\le j\le m+1\}.   \tag{RC.4}
\]
Its conductances, and hence all its rates, are unique up to one common
positive factor.

**Proof.** The gap eigenfunction of a positive reversible path is
strictly monotone along that path, by the inverse-completion/converse
argument in Sections 3-12. We orient its sign so the highest
coefficient in (RC.1) is \(+1\).

For every \(s\ge0\) with \(s+2\le d\), expanding the product of elementary
symmetric sums gives
\[
 e_s e_2\ \ge\ \binom{s+2}{2}e_{s+2}.          \tag{RC.5}
\]
Every squarefree monomial of degree \(s+2\) appears
\(\binom{s+2}{2}\) times on the left; all remaining terms are nonnegative.
If \(E_2<1\), (RC.5) yields \(b_{j-2}<b_j\) for every \(j\ge2\).
The alternating coefficients can therefore be ordered increasingly:
negative coefficients in decreasing energy order, followed by positive
coefficients in increasing energy order. The resulting energy order is
one valley and has exactly the edges (RC.4). Apply the prior path-completion
lemma to the centered coefficient vector. It is centered at the bath
because \(P(y)=0\); the completion gives the actual spectral gap.

Conversely, if \(E_2=1\), the coefficients of \(z^d\) and \(z^{d-2}\)
are equal, so they cannot be entries of a strictly monotone gap
eigenfunction. If \(E_2>1\), both are positive and their increasing
coefficient order places energy \(d\Delta\) before energy
\((d-2)\Delta\). The minimum energy \(0\) occurs before the
highest-energy coefficient in this order: if \(d\) is odd its coefficient
is negative; if \(d\) is even its coefficient is \(e_d<1\), since every
root is in \((0,1)\). Thus the indicated decrease happens after the
minimum, contradicting a single valley. The necessity follows.
Strict coefficient ordering fixes the path, and prefix summation of the
eigenvalue equation fixes its conductances up to the spectral gap.
\(\square\)

The older condition \(\sum_i r_i+y<1\) is only sufficient. The exact
criterion here is (RC.3).

## 13.3. Every rate, exactly

Normalize the spectral gap to one. On the central edge \(1\to0\), let
the downhill rate be \(R_1\). For \(j\ge2\), let \(R_j\) be the downhill
rate from energy label \(j\) to \(j-2\). Then
\[
 R_1=Q:=
 \frac{\prod_{i=1}^m(1+y/r_i)}
      {1+y+\sum_{i=1}^m y/r_i},                \tag{RC.6}
\]
\[
 R_j=
 \frac{\displaystyle\sum_{\substack{\ell\ge j\\
                         \ell\equiv j\pmod2}} b_\ell y^{\ell-j}}
      {b_j-b_{j-2}},\qquad 2\le j\le m+1.     \tag{RC.7}
\]
The opposite rates are \(yR_1\) and \(y^2R_j\), respectively.
In particular,
\[
 R_{m+1}=B:=\frac1{1-E_2},\qquad
 R_m=\frac1{1-e_3/e_1}<\frac32.               \tag{RC.8}
\]
The \(e_3/e_1\) formula applies for \(m\ge2\).

**Proof.** Each side of a noncentral edge is a tail of one sign of the
eigenfunction. The prefix-completion formula is therefore its total
\(\pi_j|f_j|\) mass divided by the adjacent coefficient difference.
As \(\pi_j=y^j/Z\), this is exactly (RC.7). For the central edge the total
positive and negative masses are equal, since \(P(y)=0\). Their sum is
\[
 \sum_j b_jy^j=2y\prod_i(y+r_i),
\]
so either sign has mass \(y\prod_i(y+r_i)/Z\). Furthermore
\[
 b_0+b_1=\Bigl(\prod_i r_i\Bigr)
             \left(y+1+\sum_i y/r_i\right).
\]
Dividing the central conductance by \(\pi_1=y/Z\) gives (RC.6).
Detailed balance gives both opposite-rate formulas. At the two outside
leaves, (RC.7) has one term, proving (RC.8). Finally
\(e_1e_2\ge3e_3\) and \(E_2<1\), so \(e_3/e_1<1/3\).
\(\square\)

Define
\[
 R_{\max}=\max_{1\le j\le m+1}R_j,\qquad
 R_{\min}=\min\{yR_1,\ y^2R_2,\ldots,y^2R_{m+1}\}.
\]
These are the maximum and minimum of *all* positive directed rates,
because \(0<y<1\). The exact dynamic range is \(D=R_{\max}/R_{\min}\).

## 13.4. A universal finite-parameter resource formula

**Theorem RC2.** In the above architecture, for every \(m\ge2\),
\[
 \boxed{\quad
 \frac23y^{-2}\max\{Q,B\}\ \le D\
       \le12y^{-2}\max\{Q,B\}.
 \quad}                                                     \tag{RC.9}
\]
All constants in (RC.9) are numerical and independent of the roots.
Also
\[
 \max\{Q,B\}\le R_{\max}\le6\max\{Q,B\},\qquad
 \frac{y^2}{2}\le R_{\min}\le\frac{3y^2}{2}.                 \tag{RC.10}
\]

**Proof.** Put \(t_i=y/r_i\), \(x=\sum_i t_i\), and
\(S=\prod_i(1+t_i)\). After division by \(y\prod_i r_i\), the
weighted coefficients \(b_jy^j\) are the coefficients \(w_j\) of
\[
 W(z)=(1+z)\prod_{i=1}^m(1+t_i z).
\]
Thus \(w_0=1,\ w_1=1+x,\ w_2=x+e_2(t_1,\ldots,t_m)\).
Both parity sums equal \(S\), because \(W(1)=2S\) and \(W(-1)=0\).

The sequence \(w_j\) is positive and log-concave. One elementary proof
is induction under multiplication by \(1+tz\). For a positive
log-concave sequence \(a_j\), the new sequence \(a_j+ta_{j-1}\)
has log-concavity difference
\[
 (a_j^2-a_{j-1}a_{j+1})
 +t(a_ja_{j-1}-a_{j-2}a_{j+1})
 +t^2(a_{j-1}^2-a_{j-2}a_j)\ge0.
\]
The middle term is nonnegative by decreasing adjacent ratios.
Zero coefficients beyond the finite support cause no internal gap and
the boundary inequalities follow directly.

Consequently the two-step ratios \(w_{j+2}/w_j\) decrease with \(j\).
The parity-tail-to-point ratios
\[
 A_j=\sum_{h\ge0} w_{j+2h}/w_j
\]
are at most \(A_1=S/(1+x)\) on the odd parity and at most
\(A_2=(S-1)/(x+e_2(t))\) on the even parity \(j\ge2\).
In all cases \(A_2\le2A_1\): if \(x\ge1\), use
\((S-1)/S\le1\); if \(x<1\), use
\[
 1-\frac1S
 =1-\prod_i\left(1-\frac{t_i}{1+t_i}\right)
 \le\sum_i\frac{t_i}{1+t_i}\le x.
\]
Since \(A_1/Q=(1+x+y)/(1+x)\le2\), all these tail ratios are at
most \(4Q\).

For a non-top edge \(2\le j\le m\), equation (RC.5), with
\(s=d-j\ge1\), gives \(b_{j-2}/b_j\le E_2/3<1/3\).
Therefore (RC.7) is at most \(3A_j/2\le6Q\). The top edge is
exactly \(B\), proving the \(R_{\max}\) bounds.

For \(j\ge2\), the numerator in (RC.7) is at least \(b_j\), and
the denominator is below \(b_j\), so \(R_j\ge1\).
Also \(S\ge1+x\), whence \(R_1\ge1/(1+y)\ge1/2\).
It follows that every uphill rate is at least \(y^2/2\).
The uphill rate paired with the second outside leaf is \(y^2R_m\),
which is below \(3y^2/2\) by (RC.8). This proves the remaining bounds
in (RC.10). Dividing them proves (RC.9). \(\square\)

The denominator in (RC.6) is crucial. Omitting it gives the wrong cost
when only one of the dimensionless ratios is large. This theorem
controls the actual largest and smallest directed rates, rather than
only a single conductance or a representative edge.

Under unit directed-rate ceilings, the largest possible common
spectral-gap scaling at fixed roots is \(1/R_{\max}\), between
\(1/(6\max\{Q,B\})\) and \(1/\max\{Q,B\}\). This concerns the
full generator's gap, not the faster decay of an exactly strong state.

## 13.5. One target of order \(m\)

Now fix one target inverse temperature \(\beta_*\ne\beta_b\), with
order \(m\), and set
\[
 a=\frac{\beta_b}{\beta_*}>0,\quad a\ne1,\qquad
 q=e^{-\beta_*\Delta},\quad y=q^a.
\]
Then
\[
 P(z)=(z-q^a)(z-q)^m,\qquad
 E_2(q)=\binom m2q^2+mq^{a+1},                              \tag{RC.11}
\]
\[
 Q(q)=\frac{(1+q^{a-1})^m}{1+q^a+mq^{a-1}},
 \qquad B(q)=\frac1{1-E_2(q)}.                             \tag{RC.12}
\]
There is a unique \(q_c=q_c(a,m)\in(0,1)\) with \(E_2(q_c)=1\).
The admissible range is exactly \(0<q<q_c\).
For each such \(q\), let \(D(q;a,m)\) be the exact ratio from (RC.6)-(RC.7),
and define
\[
 D_m(a)=\inf_{0<q<q_c}D(q;a,m).                            \tag{RC.13}
\]

The polynomial has a simple bath root and an exactly \(m\)-fold target
root; dividing by the positive partition function and composing with
the locally invertible map \(\beta\mapsto e^{-\Delta\beta}\) preserves
these multiplicities. Thus this really is order-\(m\) temperature-error
cancellation with the minimum state count.

**Proposition RC3 (attainment and rate-box interpretation).** For every
fixed \(m\ge2\) and \(a>0,\ a\ne1\), the infimum in (RC.13) is attained at
an interior \(q\). A design of this architecture can place all positive
directed rates in \([\rho,1]\), for \(\rho>0\), if and only if
\[
 D_m(a)\le 1/\rho.                                         \tag{RC.14}
\]

**Proof.** \(D(q)\) is continuous inside its admissible interval.
It diverges as \(q\downarrow0\), since detailed balance on a
two-step energy edge gives \(D\ge y^{-2}=q^{-2a}\).
It diverges as \(q\uparrow q_c\), since \(R_{m+1}=B\to\infty\)
while \(R_{\min}\le3y^2/2\). Restricting to a compact subinterval
therefore yields an interior minimizer.
For any fixed \(q\), common scaling can fit the rates into the stated
box exactly when their maximum/minimum ratio is at most \(1/\rho\).
Attainment makes the threshold in (RC.14) non-strict. \(\square\)

This proves attainment only for fixed \(a,m\). No attainment assertion
is made below when the target/bath temperature ratio is also varied.

## 13.6. Hot preparations: a sharp polynomial resource law

In the direct-cooling regime, \(\beta_*<\beta_b\), so \(a>1\).
Define
\[
 \gamma(a)=2a\max\left\{1,\frac1{a-1}\right\}
          =\max\left\{2a,\frac{2a}{a-1}\right\}.             \tag{RC.15}
\]

**Theorem RC4.** For every fixed \(a>1\), there are positive constants
\(c_a,C_a\), independent of \(m\), such that for every integer \(m\ge2\),
\[
 \boxed{c_a m^{\gamma(a)}\le D_m(a)\le C_a m^{\gamma(a)}.}    \tag{RC.16}
\]
One explicit upper constant is \(C_a=12e\,4^{2a}\).
No uniformity as \(a\to1\) or \(a\to\infty\) is asserted in (RC.16).

**Proof: two independent lower obstructions.**
First, (RC.11) gives \(q^{-2}\ge\binom m2\), hence
\[
 D\ge q^{-2a}\ge4^{-a}m^{2a}.                              \tag{RC.17}
\]
Second, let \(t=q^{a-1}<1,\ x=mt\), and
\(p=2a/(a-1)\). Since \(\log(1+t)\ge t/2\) for \(0<t<1\),
Theorem RC2 yields
\[
 D\ge\frac23m^p\,
       \frac{e^{x/2}}{x^p(x+2)}.                           \tag{RC.18}
\]
The last factor has a strictly positive global minimum. For example
it is attained at
\(x_p=p+\sqrt{p^2+4p}\), as direct differentiation shows.
Equations (RC.17)-(RC.18) give the larger exponent in (RC.15).

**Matching construction.**
Put \(k=\max\{1,1/(a-1)\}\) and choose \(q=\tfrac14m^{-k}\).
Then \(mq\le1/4\), \(mq^{a-1}\le(1/4)^{a-1}<1\), and
\[
 E_2(q)\le \tfrac12(1/4)^2+(1/4)^{a+1}\le3/32.
\]
Consequently \(Q\le e\), \(B\le32/29<e\).
The upper estimate in (RC.9) gives
\(D\le12e\,4^{2a}m^{2ak}\), proving (RC.16). \(\square\)

The exponent is \(2a/(a-1)\) for \(1<a\le2\), and \(2a\) for
\(a\ge2\). It is minimized at \(a=2\), where it equals four.
This last statement concerns the displayed fixed-ratio exponents;
Section 13.8 supplies a separate uniform result allowing \(a\) to vary
with \(m\).

## 13.7. Cold preparations: a much larger resource cost

For an inverse Mpemba target, \(\beta_*>\beta_b\), so \(0<a<1\).
Let \(q_c\) be as in (RC.11), and define the explicit finite-parameter
quantity
\[
 F_m(a)=q_c^{-2a}
        \frac{(1+q_c^{a-1})^m}
             {1+q_c^a+mq_c^{a-1}}.                        \tag{RC.19}
\]

**Theorem RC5.** For every \(m\ge2\) and every \(0<a<1\),
\[
 \boxed{\frac23F_m(a)\le D_m(a)\le192F_m(a).}                \tag{RC.20}
\]
The constants in this finite-parameter comparison are uniform.
For every fixed \(a\in(0,1)\), it follows that
\[
 \log D_m(a)=(1-a)m\log m+O_a(m),                           \tag{RC.21}
\]
and more precisely
\[
 \log D_m(a)=(1-a)m\log(m/\sqrt2)+o_a(m).                   \tag{RC.22}
\]

**Proof of the lower bound.**
With \(t=q^{a-1}>1\) and \(y=q^a\),
\(Q=(1+t)^m/(1+y+mt)\) increases with \(t\) and decreases with \(y\).
Increasing \(q\) decreases \(t\) and increases \(y\).
Thus \(q^{-2a}Q(q)\) decreases with \(q\), and (RC.9) implies
the lower bound in (RC.20) upon taking the limit \(q\uparrow q_c\).
The divergent \(B\) at this endpoint does not invalidate this lower
bound or claim that the endpoint itself is feasible.

**Matching construction.**
Let \(\kappa=1-1/m\) and choose \(q_0=\kappa q_c\).
Since \(a+1<2\),
\[
 E_2(q_0)\le\kappa^{a+1},\qquad B(q_0)\le m.
\]
Also \(Q(q_0)\ge2^m/(m+2)\ge m/2\); the last inequality follows
from \(2^m\ge m(m+2)/2\), proved by induction from \(m=2\).
Therefore \(\max\{Q(q_0),B(q_0)\}\le2Q(q_0)\).

The ratio of \(q_0^{-2a}Q(q_0)\) to \(F_m(a)\) is at most
\[
 2\kappa^{-2a-m(1-a)}\le
 2\cdot 2^{2a}\cdot4^{1-a}=8.
\]
Here the numerator ratio
\((1+\kappa^{a-1}t_c)/(1+t_c)\) is at most
\(\kappa^{a-1}\); the remaining denominator ratio is at most two.
We used \(\kappa^{-1}\le2\) and \(\kappa^{-m}\le4\) for \(m\ge2\).
Equation (RC.9) now gives \(D(q_0)\le12\cdot2\cdot8F_m(a)\),
which is the upper bound in (RC.20).

For fixed \(a>0\), equation (RC.11) implies \(q_c\sim\sqrt2/m\):
the second term \(mq_c^{a+1}\) is \(O_a(m^{-a})\) and tends to zero.
For fixed \(a<1\), \(q_c^{a-1}\to\infty\). Taking logarithms in
(RC.19) gives (RC.22), because the two non-exponential factors contribute
only \(O_a(\log m)\), and
\(m\log(1+q_c^{1-a})=o_a(m)\).
The constant-factor bounds (RC.20) preserve this expansion.
\(\square\)

Thus the optimized direct and inverse costs are not of the same
polynomial order. This is an architecture-specific design statement;
it is not a general asymmetry theorem for every physical Mpemba system.

## 13.8. A uniform fourth-power lower bound, even with variable temperatures

**Theorem RC6.** For every \(m\ge2\), every admissible \(q\), and every
\(a>0,\ a\ne1\),
\[
 \boxed{D(q;a,m)\ge m^4/162.}                              \tag{RC.23}
\]
Conversely, the choice
\[
 a=2,\qquad q=1/m,\qquad y=1/m^2
\]
is admissible and satisfies
\[
 \boxed{D(q;2,m)\le24m^4.}                                 \tag{RC.24}
\]
Hence the least dynamic range when both energy spacing and target/bath
ratio may be chosen is \(\Theta(m^4)\), with numerical constants.
The lower bound allows \(a\) to depend on \(m\).

**Proof.** Put \(t=y/q>0\) and \(x=mt\), without assuming \(t<1\).
From (RC.11), \(q^{-2}\ge\binom m2\), and from (RC.9),
\[
 D\ge\frac23\binom m2m^2
       \frac{(1+x/m)^m}{x^2(x+2)}.                         \tag{RC.25}
\]
For \(m\ge3\), monotonicity of \((1+x/s)^s\) in \(s>0\) gives
\[
 (1+x/m)^m\ge(1+x/3)^3
       =\frac{(x+3)^3}{27}\ge\frac{x^2(x+2)}{27}.
\]
The monotonicity follows by differentiating its logarithm:
\(\log(1+u)-u/(1+u)>0\) for \(u>0\).
The last polynomial inequality has remainder
\(7x^2+27x+27>0\).
Thus (RC.25) is at least \(m^3(m-1)/81\ge m^4/162\).
For \(m=2\), the elementary \(D\ge1\) already gives (RC.23).

For the displayed construction,
\[
 E_2=\frac{m-1}{2m}+\frac1{m^2}\le\frac12,\qquad
 B\le2,\qquad
 Q=\frac{(1+1/m)^m}{2+1/m^2}\le e/2<2.
\]
Apply (RC.9) and \(y^{-2}=m^4\) to obtain (RC.24).
\(\square\)

In physical inverse-temperature units this construction uses
\(\beta_*=\beta_b/2\),
\(\Delta=2\log(m)/\beta_b\), and energy span
\[
 E_{\max}-E_{\min}=\frac{2(m+1)\log m}{\beta_b}.             \tag{RC.26}
\]
Thus the polynomial rate budget does not mean bounded energy span or
bounded equilibrium probability ratios. Equation (RC.26) is an explicit
cost of the construction.

## 13.9. Fixed dynamic-range budget: attainable cancellation order

Let a budget \(\mathcal R\ge1\) mean that all positive rates must fit
some common rescaling into \([1/\mathcal R,1]\).
The relevant maximum order is
\[
 M_a(\mathcal R)=\max\{m\ge2:D_m(a)\le\mathcal R\},
\]
when the set is nonempty. It is finite for all fixed \(a\ne1\).
For large budgets, Theorems RC4-RC5 imply
\[
 M_a(\mathcal R)=\Theta_a(\mathcal R^{1/\gamma(a)})
                  \quad(a>1),                            \tag{RC.27}
\]
\[
 M_a(\mathcal R)\sim
 \frac{\log\mathcal R}{(1-a)\log\log\mathcal R}
                  \quad(0<a<1).                          \tag{RC.28}
\]
These inversions do not require a separate monotonicity theorem for
\(D_m(a)\): the two-sided bounds hold for every sufficiently large
integer \(m\), giving both an admissible integer and an upper bound
on every admissible integer.

If the target/bath ratio is also free, the analogous maximum order is
\(\Theta(\mathcal R^{1/4})\) by Theorem RC6. More explicitly, every
admissible \(m\) obeys \(m\le(162\mathcal R)^{1/4}\), while the
construction works for every integer \(m\ge2\) with
\(24m^4\le\mathcal R\).

## 13.10. Boundary cases and claims not made

* \(a=1\) is excluded: the target then equals the bath and is not a
  non-bath strong temperature. Some algebraic expressions have limits
  there; those limits do not create a valid non-bath target.
* \(m=1\) has three states and can be handled directly by (RC.6)-(RC.7), but
  the uniform constants in Theorem RC2 use a distinct second outside
  leaf \(R_m\) and have only been claimed for \(m\ge2\).
* The direct-cooling exponent theorem fixes \(a\); it must not be
  substituted into a regime \(a=a_m\to1\). The separate uniform
  fourth-power theorem does cover all varying \(a_m\ne1\).
  The inverse-target logarithmic asymptotics and its budget inversion
  likewise fix \(a\in(0,1)\); only the finite-parameter comparison
  (RC.20), not those asymptotic expansions, is uniform as \(a\) varies.
* All rate bounds count positive directed rates. They do not bound
  arbitrary barrier fabrication costs, non-isothermal controls, or the
  smallest equilibrium mass.
* These are exact-cancellation resource laws. A claim about approximate
  order, perturbed generators, worst-case physical preparation, or
  finite-time reversal needs its own proof. Section 14 uses these laws only with its separately stated fixed-model hypotheses.
* The coefficients, path, and rates are forced by minimum state count
  and the arithmetic energy ladder. Extra states and nonuniform
  energies may evade the lower bounds and are not silently included.
* The numerical constants \(162,24\) are rigorous convenient constants,
  not an asserted optimal leading constant.


# 14. Minimax cooling with independent kinetic uncertainty

## 14.1. Definitions and conventions

Fix a path on \(n\ge3\) states, a strictly positive probability vector \(\pi\), and positive conductances \(c_1,\ldots,c_{n-1}\). Let

\[
 L_{i,i+1}=c_i/\pi_i,\qquad L_{i+1,i}=c_i/\pi_{i+1},
 \qquad L_{ii}=-\sum_{j\ne i}L_{ij}.
\]

Functions evolve by \(e^{tL}\). Set

\[
 S=-\operatorname{diag}(\sqrt\pi)L\operatorname{diag}(1/\sqrt\pi)
   =\sum_{i=1}^{n-1}c_i b_i b_i^\top,
 \qquad b_i=e_i/\sqrt{\pi_i}-e_{i+1}/\sqrt{\pi_{i+1}} .
\]

Write \(0=\lambda_1<\lambda_2<\cdots<\lambda_n\). Simplicity follows from the elementary Jacobi recurrence: an eigenvector's first coordinate determines every later coordinate, and its first coordinate cannot vanish; symmetry then excludes algebraic multiplicities. Choose a \(\pi\)-orthonormal eigenbasis \(f_j\) of \(-L\), with \(f_1=1\) and \(f_2\) strictly increasing. The latter is the path-completion/Perron fact already proved in the preceding sections. Put \(h_j=\sqrt\pi f_j\).

Let \(E_1,\ldots,E_n\) be distinct, let \(\pi=p(\beta_b)\) for \(\beta_b>0\), and let

\[
 p_i(\beta)=\frac{e^{-\beta E_i}}{Z(\beta)},\quad
 g_\beta=p(\beta)/\pi-1,\quad
 \alpha_j(\beta)=\langle g_\beta,f_j\rangle_\pi .
\]

Assume \(\beta_*>0\), \(\beta_*\ne\beta_b\), is a zero of \(\alpha_2\) of finite order \(r\ge1\):

\[
 \alpha_2(\beta_*+\varepsilon)=a_r\varepsilon^r+O(\varepsilon^{r+1}),
 \qquad a_r\ne0.                                                   \tag{FT.1}
\]

The norm in this note is the **square root of chi-square divergence**,

\[
 \|g\|_\pi=\left(\sum_i\pi_i g_i^2\right)^{1/2},
\]

not its square. All cooling tolerances \(\eta\) below refer to this norm. Conversion to a chi-square tolerance \(q\) means \(\eta=\sqrt q\).

For \(0\le\zeta<1\), the kinetic uncertainty is a set of **time-independent** conductances

\[
 c_i(\xi)=c_i(1+\xi_i),\qquad -\zeta\le\xi_i\le\zeta
 \quad\text{independently for every edge}.
\]

Write \(L_\xi,S_\xi,\lambda_j(\xi),f_j(\xi)\) for this generator and its ordered eigenpairs. The equilibrium \(\pi\) remains fixed. There is no time-dependent adversarial control and no perturbation of the bath law.

For a preparation radius \(\delta\) with \(\beta_*-\delta>0\), define

\[
 {\cal G}(\delta,\zeta,t)
   =\sup_{\substack{|\varepsilon|\le\delta\\|\xi_i|\le\zeta}}
       \|e^{tL_\xi}g_{\beta_*+\varepsilon}\|_\pi ,
 \qquad
 T(\delta,\zeta;\eta)=\inf\{t\ge0:{\cal G}(\delta,\zeta,t)\le\eta\}.
                                                                  \tag{FT.2}
\]

The uncertainty sets are compact. Every member is a strict contraction on mean-zero functions, with a common positive lower gap \((1-\zeta)\lambda_2\). Consequently \({\cal G}\) is continuous and strictly decreasing whenever it is positive, tends to zero, and its hitting time equals the supremum of the individual hitting times. To see the last statement, each individual sublevel set is a closed ray; their intersection begins at the supremum of their initial points. This justifies using a possibly different worst member at different observation times without changing the minimax cooling problem.

## 14.2. Independent conductance errors cannot be higher-order invisible

### Proposition FT1: exact derivative and nonvanishing

At the nominal strong preparation put

\[
 y=\sqrt\pi\,g_{\beta_*}.
\]

Then \(y\perp h_1,h_2\), and \(y\ne0\). There is a unique \(w\perp h_1,h_2\) satisfying

\[
 (S-\lambda_2 I)w=y .
\]

Let \(u=w/\sqrt\pi\), and orient nearby \(h_2(\xi)\) continuously from \(h_2\). For relative conductance coordinates,

\[
 D_i:=\left.\frac{\partial}{\partial\xi_i}
       \langle y,h_2(\xi)\rangle\right|_{\xi=0}
     =-c_i(f_{2,i+1}-f_{2,i})(u_{i+1}-u_i).                         \tag{FT.3}
\]

Moreover,

\[
 \sum_iD_i=0,\qquad
 \kappa:=\sum_i|D_i|>0.                                            \tag{FT.4}
\]

Thus a non-equilibrium strong state on a positive path cannot be simultaneously first-order insensitive to every independently perturbed edge.

**Proof.** Differentiate the normalized simple-eigenvector equation. Its component along \(h_j\), \(j\ne2\), is

\[
 h_j^\top\partial_{\xi_i}h_2
   =\frac{h_j^\top(c_i b_i b_i^\top)h_2}{\lambda_2-\lambda_j}.
\]

The \(j=1\) term vanishes because \(b_i^\top h_1=0\). Multiplying by the coefficients of \(y\) gives
\(-w^\top(c_i b_i b_i^\top)h_2\), which is (FT.3).
Summing yields \(-w^\top S h_2=-\lambda_2w^\top h_2=0\).
If all \(D_i=0\), strict monotonicity of \(f_2\) forces every difference of \(u\) to vanish. Hence \(w\) is proportional to \(h_1\). Its orthogonality gives \(w=0\), whence \(y=0\), a contradiction. \(\square\)

For a two-sided relative box, the first-order worst overlap is exactly
\(\kappa\zeta\). Even for the one-sided box \(-\zeta\le\xi_i\le0\), its first-order magnitude is exactly \(\kappa\zeta/2\): the positive and negative parts of \(D\) have equal sum \(\kappa/2\). The one-sided perturbation can only decrease the spectral gap. This observation gives lower bounds with the nominal gap without pretending the maximizing two-sided perturbation must lower the gap.

### Proposition FT2: an explicit lower bound under finite resources

Let \(f_2\) have unit \(\pi\)-norm. Then

\[
 \boxed{\quad
 \kappa\ \ge\
 \frac{4\lambda_2\pi_1\pi_n}{\lambda_n-\lambda_2}
       \|g_{\beta_*}\|_\pi\ >0 .
 \quad}                                                          \tag{FT.5}
\]

If \(0<a\le c_i\le b<\infty\) for every edge and
\(\pi_{\min}=\min_i\pi_i\), then also

\[
 \boxed{\quad
 \kappa\ \ge\
 \frac{8a\,\pi_1\pi_n\pi_{\min}}{(n-1)^2b}
       \|g_{\beta_*}\|_\pi .
 \quad}                                                          \tag{FT.6}
\]

**Proof.** Write \(F_i=\sum_{j\le i}\pi_jf_{2,j}<0\).
The eigenfunction flux formula gives
\(c_i\Delta f_{2,i}=-\lambda_2F_i\).
The cross-cut identity gives

\[
 -F_i
 =\sum_{j\le i<k}\pi_j\pi_k(f_{2,k}-f_{2,j})
 \ge \pi_1\pi_n\operatorname{range}(f_2)
 \ge2\pi_1\pi_n.
\]

The last inequality is the variance bound
\(1=\operatorname{Var}_\pi(f_2)\le\operatorname{range}(f_2)^2/4\).
Thus

\[
 \kappa=\lambda_2\sum_i(-F_i)|\Delta u_i|
 \ge2\lambda_2\pi_1\pi_n\sum_i|\Delta u_i|
 \ge4\lambda_2\pi_1\pi_n\|u\|_\pi .
\]

Here \(\pi^\top u=0\), so
\(2\|u\|_\pi\le\operatorname{range}(u)\le\sum_i|\Delta u_i|\).
On the subspace spanned by \(h_3,\ldots,h_n\),
\(\|(S-\lambda_2I)w\|\le(\lambda_n-\lambda_2)\|w\|\);
also \(\|w\|=\|u\|_\pi\) and \(\|y\|=\|g_{\beta_*}\|_\pi\).
This proves (FT.5).

For any mean-zero function \(v\),

\[
 \sum_i c_i(\Delta v_i)^2
 \ge \frac{a}{n-1}\operatorname{range}(v)^2
 \ge \frac{4a}{n-1}\|v\|_\pi^2 .
\]

Thus \(\lambda_2\ge4a/(n-1)\). Also
\(\lambda_n\le\operatorname{tr}S
 \le2(n-1)b/\pi_{\min}\).
Use \(\lambda_n-\lambda_2\le\lambda_n\) in (FT.5).
\(\square\)

The bound concerns a fixed non-equilibrium preparation. It is not uniform if that preparation is allowed to approach the bath, if the rate floor tends to zero, or if \(\pi_{\min}\) tends to zero. Those are genuine degeneracies, not hidden assumptions.

## 14.3. A single-valley energy path forces the first fast mode to be present

### Lemma FT3

Suppose the sequence of energies along the path strictly decreases to one minimum and then strictly increases. At every non-bath strong temperature,

\[
 \boxed{\alpha_3(\beta_*)\ne0.}                                    \tag{FT.7}
\]

In particular, the nominal strong state's exact asymptotic norm decay rate is \(\lambda_3\), independently of the multiplicity of its temperature zero.

**Self-contained finite-dimensional proof.**

First, the \(n\times3\) matrix \(A=[\,1\ f_2\ f_3\,]\) can be oriented so that every three-row minor is strictly positive. Consider the third additive compound of \(L\), indexed by increasing three-element subsets. Its off-diagonal entries are nonnegative: a nonzero term replaces one index by an adjacent unoccupied index, so no ordering transposition occurs. Its off-diagonal graph is connected (three indistinguishable particles on a path can be moved one at a time to any other ordered configuration). Hence for \(n>3\) it is irreducible Metzler. Its eigenvalues are
\(-\lambda_i-\lambda_j-\lambda_k\), \(i<j<k\); the unique largest is
\(-\lambda_1-\lambda_2-\lambda_3\).
The vector of three-row minors of \(A\) is an eigenvector for that eigenvalue, as follows by differentiating the exterior product of three eigenvectors. Perron-Frobenius makes all its entries strictly one-signed. For \(n=3\) there is only one nonzero determinant, so the conclusion is immediate. This proves the asserted orientation.

Next, a nonzero real vector \(v\) with at most two sign changes after deleting zeros cannot be \(\pi\)-orthogonal to all three columns of \(A\). With no sign changes, its inner product with \(1\) is nonzero. With one sign change, a suitable sign of \(f_2-f_{2,a}\), where \(a\) is the last nonzero position of the first sign block, has nonnegative pointwise product with \(v\) and strictly positive product on the second block.

With two sign changes, reverse \(v\) if necessary so its blocks are \(+,-,+\). Let \(a\) be the last nonzero position of the first block and \(b\) the last nonzero position of the second block. Define

\[
 q_i=\det\begin{pmatrix}
 1&f_{2,a}&f_{3,a}\\
 1&f_{2,b}&f_{3,b}\\
 1&f_{2,i}&f_{3,i}
 \end{pmatrix}.
\]

By the orientation of the three-row minors, \(q_i>0\) for \(i<a\),
\(q_i<0\) for \(a<i<b\), and \(q_i>0\) for \(i>b\);
\(q_a=q_b=0\).
Thus \(v_iq_i\ge0\) everywhere, and the third block makes the weighted sum strictly positive. But \(q\) is a linear combination of \(1,f_2,f_3\), contradiction.

Finally,

\[
 g_{\beta_*}(i)
 =\frac{Z(\beta_b)}{Z(\beta_*)}
      e^{-(\beta_*-\beta_b)E_i}-1
\]

is a strictly monotone function of \(E_i\). Along a single-valley energy path its signs have at most two changes. It is nonzero and orthogonal to \(1,f_2\), so it cannot also be orthogonal to \(f_3\). \(\square\)

Only this three-mode fact is needed below. No assertion that every higher coefficient is nonzero is used. For a general energy order, one must replace the theorem below by a statement involving the first active nominal fast mode and possible intermediate preparation orders; silently using \(\lambda_3\) would be incorrect.

## 14.4. Uniform minimax relaxation envelope

Assume (FT.1) and (FT.7). Fix an arbitrary \(\bar\zeta<1\). There exist \(\bar\delta>0\), \(t_0\ge1\), and constants \(0<C_-<C_+<\infty\), depending only on the nominal path, preparation family, and \(\bar\zeta\), such that the following theorem holds **uniformly** over

\[
 0\le\delta\le\bar\delta,\qquad
 0\le\zeta\le\bar\zeta,\qquad t\ge t_0.
\]

Write

\[
 \mu_\zeta=(1-\zeta)\lambda_2,\qquad
 \nu_\zeta=(1-\zeta)\lambda_3.
\]

### Theorem FT4

\[
 \boxed{
 C_-\left(
   [\,\delta^r+\min\{\zeta,t^{-1}\}\,]e^{-\mu_\zeta t}
      +e^{-\nu_\zeta t}\right)
 \le {\cal G}(\delta,\zeta,t)
 \le
 C_+\left(
   [\,\delta^r+\min\{\zeta,t^{-1}\}\,]e^{-\mu_\zeta t}
      +e^{-\nu_\zeta t}\right).
 }                                                               \tag{FT.8}
\]

The constants are not claimed dimension-uniform.

**Proof.**

Parameterize the box from its componentwise lower corner:

\[
 \xi_i=-\zeta+v_i,\qquad0\le v_i\le2\zeta,\qquad
 s=\sum_i v_i .
\]

At \(v=0\), \(L_\xi=(1-\zeta)L\); its eigenfunctions are exactly the nominal ones, and its eigenvalues are \((1-\zeta)\lambda_j\).

The Hellmann-Feynman identity gives

\[
 \frac{\partial\lambda_2(\xi)}{\partial v_i}
    =c_i\bigl(f_{2,i+1}(\xi)-f_{2,i}(\xi)\bigr)^2>0.                \tag{FT.9}
\]

The parameter set \(|\xi_i|\le\bar\zeta\) is compact and consists entirely of positive paths. The simple normalized increasing gap eigenfunction is continuous there. Therefore all the quantities in (FT.9) have a common positive lower bound \(m\) and a finite upper bound \(M\). Integrating along the segment from \(v=0\) gives

\[
 m s\le\lambda_2(\xi)-\mu_\zeta\le M s.                             \tag{FT.10}
\]

In particular, the lower corner is the **unique** minimizer of the spectral gap throughout the box. This strict property is special to positive paths; it is not inferred just from semidefinite monotonicity.

At the lower corner the slow overlap is
\(\alpha_2(\beta_*+\varepsilon)\).
Analytic simple-eigenvector perturbation and compactness give a uniform bound

\[
 |\alpha_2(\beta_*+\varepsilon;\xi)|
       \le C(\delta^r+s).                                         \tag{FT.11}
\]

All faster spectral components together have norm at most
\(B=\sup_{|\varepsilon|\le\bar\delta}\|g_{\beta_*+\varepsilon}\|_\pi\).
The form inequality
\(S_\xi\ge(1-\zeta)S\) gives
\(\lambda_3(\xi)\ge\nu_\zeta\).
Orthogonal expansion and the triangle inequality therefore imply

\[
 \|e^{tL_\xi}g_{\beta_*+\varepsilon}\|_\pi
 \le C(\delta^r+s)e^{-(\mu_\zeta+m s)t}+B e^{-\nu_\zeta t}.
\]

Since \(s\le2(n-1)\zeta\),

\[
 \sup_{0\le s\le2(n-1)\zeta}s e^{-m s t}
 \le \min\{2(n-1)\zeta,(em t)^{-1}\}
 \le C'\min\{\zeta,t^{-1}\}.
\]

This proves the upper bound.

For the temperature lower bound choose \(v=0\) and
\(\varepsilon=\delta\). Shrink \(\bar\delta\) if necessary so that
\(|\alpha_2(\beta_*+\delta)|\ge |a_r|\delta^r/2\).
It follows that

\[
 {\cal G}\ge c\,\delta^r e^{-\mu_\zeta t}.                           \tag{FT.12}
\]

For the kinetic lower bound choose one edge \(i\) with \(D_i\ne0\), whose existence is Proposition FT1, put \(\varepsilon=0\), and vary only \(v_i=q\). At the lower corner the derivative of the overlap with respect to this coordinate is \(D_i/(1-\zeta)\). Analyticity on the compact range \(0\le\zeta\le\bar\zeta\) gives constants \(q_0,c_0>0\) such that

\[
 |\alpha_2(\beta_*;-\zeta{\bf1}+q e_i)|\ge c_0 q
 \quad(0\le q\le q_0).
\]

Take \(q=\min\{\zeta,t^{-1}\}\) and \(t_0\ge q_0^{-1}\). This belongs to the permitted box. Equation (FT.10) gives an extra exponential cost at most \(e^{Mqt}\le e^M\), so

\[
 {\cal G}\ge c_0e^{-M}\min\{\zeta,t^{-1}\}e^{-\mu_\zeta t}.           \tag{FT.13}
\]

For the fast lower bound choose \(v=0,\varepsilon=0\). Its third spectral component gives

\[
 {\cal G}\ge|\alpha_3(\beta_*)|e^{-\nu_\zeta t}.                     \tag{FT.14}
\]

The maximum of these three lower bounds is at least one third their sum, with the smallest constant. This proves (FT.8). \(\square\)

### Interpretation that must accompany the theorem

The minimizing-gap corner has exact common slowing and hence preserves the strong cancellation. A worst noisy member cannot simply combine that smallest gap with a fixed nonzero slow overlap. Moving a distance \(s\) from the corner creates overlap of order \(s\) but also increases the gap by order \(s\). At long times the maximizing distance is order \(1/t\). The factor \(t^{-1}\) is therefore a minimax consequence of independently uncertain, fixed rates; it is not a new eigenvalue, a Jordan block, or nonreversible dynamics.

At \(\zeta=0\), the kinetic term is zero and the theorem reduces to the preparation-error envelope. At a fixed \(\zeta>0\), the long-time kinetic term is \(t^{-1}\). If \(\zeta t\ll1\), its scale is instead \(\zeta\). These regimes cannot be interchanged.

## 14.5. A uniform sharp cooling-time formula

Let \(\ell=\log(1/\eta)\). Set \(\log0=-\infty\), so a vanishing slow term is omitted from a maximum.

### Corollary FT5

Under the same assumptions,

\[
 \boxed{
 T(\delta,\zeta;\eta)
 =\max\left\{
       \frac{\ell}{\nu_\zeta},\
       \frac{\ell+\log[\,\delta^r+\min\{\zeta,\ell^{-1}\}\,]}
            {\mu_\zeta}
       \right\}+O(1)
 }                                                               \tag{FT.15}
\]

as \(\eta\downarrow0\), **uniformly** over
\(0\le\delta\le\bar\delta\), \(0\le\zeta\le\bar\zeta\).
The \(O(1)\) constant may depend on the fixed nominal model and on
\(\bar\zeta\), but not on \(\delta,\zeta,\eta\).

**Proof.** The fast lower bound and the uniform-gap upper bound imply
\(a\ell\le T\le b\ell\) for fixed positive constants \(a,b\), once
\(\ell\) is sufficiently large. Therefore
\(\delta^r+\min\{\zeta,T^{-1}\}\) differs from
\(\delta^r+\min\{\zeta,\ell^{-1}\}\) by multiplicative constants bounded above and below uniformly; this includes zeros. At the hitting time
\({\cal G}(\delta,\zeta,T)=\eta\).
Apply the two sides of (FT.8). The lower side bounds each exponential term above by a fixed multiple of \(\eta\); the upper side implies at least one of its two terms is at least a fixed multiple of \(\eta\). Taking logarithms gives the maximum in (FT.15) within fixed additive constants, since \(\mu_\zeta,\nu_\zeta\) stay bounded away from zero. \(\square\)

If \(\delta=\eta^a,\zeta=\eta^b\) with fixed \(a,b>0\), then

\[
 \boxed{
 \lim_{\eta\downarrow0}\frac{T(\eta^a,\eta^b;\eta)}{\log(1/\eta)}
 =\max\left\{\frac1{\lambda_3},
       \frac{[1-\min\{ra,b\}]_+}{\lambda_2}\right\}.
 }                                                               \tag{FT.16}
\]

Exact kinetic calibration \(\zeta=0\) is represented by \(b=\infty\).
The full nominal strong-state rate is retained if and only if

\[
 ra\ge1-\lambda_2/\lambda_3,\qquad
 b\ge1-\lambda_2/\lambda_3.                                        \tag{FT.17}
\]

These are matching necessary and sufficient conditions for the leading cooling-time coefficient, not just sufficient sign-margin bounds. Increasing the temperature-root multiplicity helps the first condition and does not help the second.

## 14.6. Exact fixed-noise prefactor and logarithmic correction

Assume exact nominal temperature preparation, \(\delta=0\), and fix **any**
\(0<\zeta<1\). Define

\[
 k_i=c_i(f_{2,i+1}-f_{2,i})^2>0,\qquad
 R=\max_i\frac{|D_i|}{k_i}>0 .
\]

### Theorem FT6

\[
 \boxed{
 \lim_{t\to\infty} t\,e^{(1-\zeta)\lambda_2t}
                    {\cal G}(0,\zeta,t)
 =\frac{R}{(1-\zeta)e}.
 }                                                               \tag{FT.18}
\]

Consequently,

\[
 \boxed{
 T(0,\zeta;\eta)
 =\frac{\ell-\log\ell+
             \log(\lambda_2R/e)+o(1)}
            {(1-\zeta)\lambda_2}.
 }                                                               \tag{FT.19}
\]

In particular the negative \(\log\log(1/\eta)\) term has coefficient
\(1/[(1-\zeta)\lambda_2]\), and the constant inside the logarithm is explicit.

**Proof.** Put \(a=1-\zeta>0\) and parameterize from the lower corner as before, with \(v_i\in[0,2\zeta]\). At \(v=0\),

\[
 \lambda_2(v)=a\lambda_2+k^\top v+O(\|v\|^2),\qquad
 \alpha_2(\beta_*;v)=a^{-1}D^\top v+O(\|v\|^2).                    \tag{FT.20}
\]

The first identity is Hellmann-Feynman: scaling the generator leaves the unit eigenfunction unchanged, so its derivative with respect to \(v_i\) remains \(k_i\). The second follows from (FT.3), because the reduced inverse at the scaled generator is \(a^{-1}\) times its nominal value.

The faster spectral contribution is uniformly at most
\(B e^{-a\lambda_3t}\), hence negligible after multiplication by
\(t e^{a\lambda_2t}\). For the slow term, the global bounds used in
(FT.10)-(FT.11) give

\[
 t\,|\alpha_2(v)|e^{-t(\lambda_2(v)-a\lambda_2)}
 \le C\,t s\,e^{-m t s},\qquad s=\sum_i v_i.
\]

Thus the part with \(ts\ge A\) is uniformly negligible as
\(A\to\infty\). On \(ts\le A\), set \(z=tv\). Taylor's formula (FT.20) converges uniformly on the compact simplex \(z\ge0,\sum z_i\le A\), giving the limit
\(a^{-1}|D^\top z|e^{-k^\top z}\).
For every fixed \(z\ge0\) the original box contains \(z/t\) when \(t\) is large, because \(\zeta>0\) is fixed. Therefore

\[
 \lim t e^{a\lambda_2t}{\cal G}
   =a^{-1}\sup_{z\ge0}|D^\top z|e^{-k^\top z}.
\]

For \(v=k^\top z\), one has
\(|D^\top z|\le Rv\), and equality is attainable by concentrating \(z\) on an edge maximizing \(|D_i|/k_i\). The scalar maximum of \(v e^{-v}\) is \(1/e\), attained at \(v=1\). This proves (FT.18).

Let \(C=R/(ae)\) and \(\mu=a\lambda_2\). Equation (FT.18) says
\(\eta=C T^{-1}e^{-\mu T}(1+o(1))\) at the hitting time.
Thus
\(\mu T+\log T=\ell+\log C+o(1)\).
Since \(T/\ell\to1/\mu\),
\(\log T=\log\ell-\log\mu+o(1)\), proving (FT.19).
\(\square\)

The fixed-\(\zeta\) limit is not a claim uniform as \(\zeta\to0\).
The uniform bridge is (FT.8) or (FT.15). In particular \(\zeta=0\) has
\(T(0,0;\eta)=\ell/\lambda_3+O(1)\), whereas every fixed nonzero independent rate-error box has leading coefficient
\(1/[(1-\zeta)\lambda_2]\). The two limits do not commute.

A maximizing sequence uses a single edge near the common-slowing corner:

\[
 \xi_j=-\zeta\ (j\ne i),\qquad
 \xi_i=-\zeta+\frac{1}{k_i t},
\]

where \(i\) maximizes \(|D_i|/k_i\).
This describes the worst member at a specified observation time. Each member has constant rates throughout its trajectory.

## 14.7. Operational finite-time reversal and exact budget scaling

For the direct-cooling comparison assume $\beta_*<\beta_b$. Choose a fixed warm preparation
\(\beta_*<\beta_c<\beta_b\) with \(\alpha_2(\beta_c)\ne0\).
Choose \(\delta\) small enough that all uncertain hot preparations satisfy
\(\beta_*+\varepsilon<\beta_c\). Their initial chi-square norm is strictly larger than the warm preparation's: indeed

\[
 1+\|g_\beta\|_\pi^2
 =\frac{Z(\beta_b)Z(2\beta-\beta_b)}{Z(\beta)^2},
\]

whose logarithmic derivative for \(\beta<\beta_b\) is
\(2(\mathbb E_\beta E-\mathbb E_{2\beta-\beta_b}E)<0\).

For sufficiently small fixed \(\delta,\zeta\), continuity and (FT.1),(FT.3) imply

\[
 A_h:=\max_{\varepsilon,\xi}|\alpha_2(\beta_*+\varepsilon;\xi)|
 < A_c:=\min_\xi|\alpha_2(\beta_c;\xi)|.
\]

Let \(B_h=\sup_{|\varepsilon|\le\delta}\|g_{\beta_*+\varepsilon}\|_\pi\) and
\(\Delta_*=\min_\xi[\lambda_3(\xi)-\lambda_2(\xi)]>0\).
Then for every fixed common generator in the box, and every allowed hot error, the hot state has smaller norm than the warm state at every

\[
 t>
 \frac{1}{2\Delta_*}
 \max\left\{0,\log\frac{B_h^2}{A_c^2-A_h^2}\right\}.                \tag{FT.21}
\]

This follows directly by comparing the slow coefficient and the fast spectral remainder. **The spectral sign-margin method itself is not claimed as new**; it is included only to connect the matched uncertainty law to an actual reversal of two thermal preparations. R12 already proves broad sufficient finite-time entropy crossings and preparation/generator-error certificates. The candidate new statements of this note are the unavoidable first-order kinetic derivative, the entire-box minimax envelope, the sharp corner prefactor and logarithmic correction, and their joint precision laws.

### Exact asymptotic comparison of guaranteed completion deadlines

For the same kinetic box define the warm state's worst-case envelope and deadline

\[
 {\cal G}_c(\zeta,t)=\sup_{|\xi_i|\le\zeta}
                  \|e^{tL_\xi}g_{\beta_c}\|_\pi,\qquad
 T_c(\zeta;\eta)=\inf\{t:{\cal G}_c(\zeta,t)\le\eta\}.
\]

For every fixed \(0\le\zeta<1\), the lower corner has its unchanged nonzero coefficient
\(\alpha_2(\beta_c)\), while every allowed generator has gap at least
\(\mu_\zeta\). Thus

\[
 |\alpha_2(\beta_c)|e^{-\mu_\zeta t}
 \le {\cal G}_c(\zeta,t)
 \le\|g_{\beta_c}\|_\pi e^{-\mu_\zeta t},
\qquad
 T_c(\zeta;\eta)=\frac{\ell}{\mu_\zeta}+O(1).
                                                                    \tag{FT.24}
\]

For any fixed \(0<\zeta<1\), Theorem FT6 then gives

\[
 \boxed{
 T_c(\zeta;\eta)-T(0,\zeta;\eta)
 =\frac{\log\ell}{\mu_\zeta}+O(1),\qquad
 \frac{T(0,\zeta;\eta)}{T_c(\zeta;\eta)}\longrightarrow1 .
 }                                                                  \tag{FT.25}
\]

This is a sharp, unbounded additive saving in the **guaranteed completion deadline** even though the leading multiplicative speedup disappears under every fixed nonzero independent rate-error box. It compares each preparation's worst-case deadline over the same uncertainty family; it does not assert that their worst members are identical, or that (FT.25) is a pointwise first-crossing formula for every member. A simultaneous, same-generator eventual reversal follows separately from (FT.21) when the box is sufficiently small.

For joint shrinking errors \(\delta=\eta^a,\zeta=\eta^b\), \(a,b>0\), continuity of the warm overlap at \(\xi=0\) and the eigenvalue bounds instead give the uniform ratio

\[
 \frac{T(\eta^a,\eta^b;\eta)}{T_c(\eta^b;\eta)}
 \longrightarrow
 \max\left\{\frac{\lambda_2}{\lambda_3},
                [1-\min\{ra,b\}]_+\right\}<1 .                      \tag{FT.26}
\]

The numerator covers all allowed hot preparation errors, whereas the warm temperature is fixed. No thermomajorization or all-distance ordering is inferred from this norm comparison.

When the nominal design is constrained to a kinetic ray
\(L^{(s)}=sL\), its relative-error family also scales exactly. Thus

\[
 {\cal G}^{(s)}(\delta,\zeta,t)
       ={\cal G}^{(1)}(\delta,\zeta,st),\qquad
 T^{(s)}(\delta,\zeta;\eta)=T^{(1)}(\delta,\zeta;\eta)/s.              \tag{FT.22}
\]

If the normalized directed rates are \(q_e>0\), with finite budgets \(0\le\ell_e\le u_e<\infty\) and \(u_e>0\), and every actual rate must lie in \([\ell_e,u_e]\), uniformly over the relative-error box, the exact feasible scalings are

\[
 \left[
 \max_e\frac{\ell_e}{(1-\zeta)q_e},\
 \min_e\frac{u_e}{(1+\zeta)q_e}
 \right]\cap(0,\infty).                                           \tag{FT.23}
\]

No nominal model exists if this interval is empty. Otherwise its upper endpoint minimizes every robust cooling time and every common-clock reversal deadline along the ray. Equation (FT.22) is an exact finite-parameter assertion, not only an asymptotic optimization. The preceding sections already proves kinetic-ray rigidity for maximal simple-root programming; Section 13.1 supplies the polynomial uniqueness argument for the confluent, minimum-state arithmetic-ladder designs; thus the same ray conclusion applies to them.

## 14.8. A four-state second-order root with nontrivial spectral acceleration

Take

\[
 E=(2,0,1,3),\quad
 \beta_b=\log2,\quad
 \beta_*=\log(5/3),\quad
 \pi=(2,8,4,1)/15,
\]

and the unnormalized increasing gap function

\[
 f=(-17/10,-9/50,24/25,1).
\]

Its Gibbs overlap numerator in \(z=e^{-\beta}\) is exactly

\[
 (z-\tfrac12)(z-\tfrac35)^2.
\]

The gap-one conductances and generator are

\[
 c=(17/114,\ 242/855,\ 5/3),
\]

\[
 L=
 \begin{pmatrix}
 -85/76&85/76&0&0\\
 85/304&-739/912&121/228&0\\
 0&121/114&-1667/228&25/4\\
 0&0&25&-25
 \end{pmatrix}.
\]

The two other positive eigenvalues are

\[
 \lambda_3=\frac{10105-5\sqrt{3261641}}{608}
             \simeq1.76808072143,\qquad
 \lambda_4=\frac{10105+5\sqrt{3261641}}{608}
             \simeq31.4720508575.
\]

The characteristic polynomial of \(-L\) is

\[
 \frac{x(x-1)}{23104}
      (23104x^2-767980x+1285625),
\]

and \(\|f\|_\pi^2=4469/6250\).
All these identities are rational/algebraic.
The largest directed rate is \(25\) and the smallest \(85/304\).
Scaling by \(1/25\) gives maximal rate one and minimal rate
\(17/1520\simeq0.0111842105\).
Thus second-order thermal protection need not force an acceleration ratio arbitrarily close to one in a fixed finite example. This does not prove a uniform spectral ratio as the root multiplicity or number of states increases.

For this example the phase boundary in (FT.17) is

\[
 2a\ge1-\lambda_2/\lambda_3,\qquad
 b\ge1-\lambda_2/\lambda_3,
\]

with \(1-\lambda_2/\lambda_3\simeq0.434415\).
No decimal is used as a proof or an exact interval certificate.

The exact prefactor parameter in (FT.18)–(FT.19) can also be obtained algebraically:

\[
 R=\max_i\frac{|D_i|}{k_i}
   =\frac{72371\sqrt{44690}}{26742496}
   \simeq0.572094551190327,
\]

with the maximum attained on the third edge. The reproducible script
`../code/verify_finite_time.py` checks twenty rational/algebraic identities
for this instance and writes `../results/finite_time_checks.json`.
The output includes the reduced resolvent, each \(D_i\) and \(k_i\),
and a finite-difference check of the sensitivity formula. At
\(\zeta=0.2\), the admissible constant-generator sequence from the proof
of FT6 gives a scaled-norm ratio to the proved limit of approximately
\(1.00000071\) at \(t=10^6\).
This last computation is an illustrative floating-point diagnostic,
not a proof or interval certificate for the supremum. The analytic
localization argument, not numerical optimization, establishes that supremum.


# 15. Topology and the exact space of first-order immune preparations

The path obstruction in Proposition FT1 is not true for every connected graph. This section gives its exact pointwise boundary. The preparations here are arbitrary positive probability vectors, and need not lie on a Gibbs curve with distinct energies.

## 15.1 Active-edge component theorem

Fix a connected undirected graph with positive edge conductances $c_e$, positive stationary law $\pi$, and a simple spectral gap $\lambda>0$. Define

$$S=\sum_e c_e b_e b_e^\top,\qquad
b_e=e_i/\sqrt{\pi_i}-e_j/\sqrt{\pi_j},\qquad s=\sqrt\pi.$$

Let $h\perp s$ be a Euclidean unit gap eigenvector and put $f_i=h_i/\sqrt{\pi_i}$. For a preparation $p$, write $y_i=(p_i-\pi_i)/\sqrt{\pi_i}$ and assume $h^\top y=0$. Let $R$ be the inverse of $S-\lambda I$ on $h^\perp$, extended by zero on $\operatorname{span}(h)$. Set $w=Ry$ and $u=w/\sqrt\pi$. Then $w\perp s,h$.

**Theorem G1.** Retain precisely those graph edges on which $f_i\ne f_j$, and let the resulting active-edge graph have $q$ connected components. The vector space of strong preparation deviations for which every independent conductance derivative of the slow overlap vanishes has dimension $q-1$. More explicitly, such a deviation is precisely

$$
y=(S-\lambda I)w,\qquad
w_i=\sqrt{\pi_i}\,t_a\quad(i\in C_a),\qquad
\sum_{a=1}^q\pi(C_a)t_a=0. \tag{G.1}
$$

If $q>1$, every nonzero direction in (G.1) gives strictly positive non-equilibrium strong preparations sufficiently near $\pi$. If $q=1$, no non-equilibrium first-order immune preparation exists.

**Proof.** For a continuous local orientation of the simple eigenvector, differentiation of the eigenpair and normalization gives

$$
\partial_{c_e}(h^\top y)
=-(b_e^\top h)(b_e^\top w)
=-(f_i-f_j)(u_i-u_j). \tag{G.2}
$$

This is the same classical reduced-resolvent formula as Proposition FT1, now on a graph. All derivatives vanish if and only if $u$ is constant on each active component. Sum the weighted eigenvalue equation over one such component. All internal edge fluxes cancel; every boundary edge is inactive and has zero $f$-flux. Since $\lambda>0$,

$$\sum_{i\in C_a}\pi_i f_i=0\qquad(1\le a\le q). \tag{G.3}$$

Consequently every componentwise-constant $u$ is automatically $\pi$-orthogonal to $f$. Orthogonality to the constant function imposes exactly the one nontrivial constraint in (G.1), since all component masses are positive. The space of admissible $w$ has dimension $q-1$. The map $S-\lambda I$ is invertible on the complement of $s,h$, so its image has the same dimension. For a nonzero image $y$, the vector $p=\pi+\varepsilon\sqrt\pi\,y$ has unit mass, is strong, and is strictly positive for sufficiently small nonzero $\varepsilon$. This proves all assertions. $\square$

This is first-order immunity, not invariance under finite perturbations. Because the active graph of a positive reversible path is connected, Theorem G1 recovers FT1. The quantitative path bound is FT2; no duplicate proof is needed here. No generic nonuniform-stationary-law extension of [R15] is assumed.

## 15.2 A four-state exception

Let $\pi=(1/4,1/4,1/4,1/4)$ and take a star with center $0$, leaves $1,2,3$, and jump rates $1,1,2$ in each direction. Thus its conductances are $1/4,1/4,1/2$, and

$$S=\begin{pmatrix}
4&-1&-1&-2\\
-1&1&0&0\\
-1&0&1&0\\
-2&0&0&2
\end{pmatrix}.$$

The positive eigenvalues are $1,(7-\sqrt{17})/2,(7+\sqrt{17})/2$, so the gap is simple and equals one. A normalized gap function is $f=(0,\sqrt2,-\sqrt2,0)$. Its active components are $\{0,1,2\}$ and $\{3\}$. Put

$$u=(1,1,1,-3),\quad w=u/2,\quad
y=(S-I)w=(7/2,-1/2,-1/2,-5/2).$$

Then

$$p=\pi+t(7/4,-1/4,-1/4,-5/4),\qquad 0<t<1/5,$$

is strictly positive, non-equilibrium, strong, and has all three independent edge derivatives zero. Direct substitution verifies each claim. This disproves a graph-wide version of path impossibility. Since uniform bath probabilities cannot arise from distinct Gibbs energies at positive inverse temperature, it is deliberately not presented as a distinct-energy thermal example.

# 16. Joint design implications and exact limitations

The resource and uncertainty theorems answer different optimization questions and can be combined only with their hypotheses kept visible.

* For each fixed minimum-state arithmetic-ladder design with a root of order $m$, Section 13 supplies its exact directed-rate range and unique kinetic ray. The robust actual-rate box in (FT.23) then determines the feasible clock scalings. Whenever the interval is nonempty, its upper endpoint minimizes every minimax cooling time along that ray, not only the spectral-gap approximation.
* For that fixed model, (FT.16)-(FT.17) give the exact leading precision requirements. With temperature radius $\eta^a$ and relative rate radius $\eta^b$, full nominal strong-state decay requires $ma\ge1-\lambda_2/\lambda_3$ and $b\ge1-\lambda_2/\lambda_3$. Thermal multiplicity improves only the first condition. The symbols $a,b$ in this sentence are precision exponents and are unrelated to the temperature ratio $a$ used in Section 13.
* A dynamic-range budget $\mathcal R$ bounds the possible order by $m\le(162\mathcal R)^{1/4}$ within the stated architecture, and every integer $m\ge2$ with $24m^4\le\mathcal R$ has an explicit realization when the temperature ratio is free. This is an exact-cancellation resource law. It is not an asymptotic uniform cooling claim as the number of states grows.
* The constants in the minimax envelope depend on the fixed model. Neither a uniform lower bound on $\lambda_3/\lambda_2-1$ nor a dimension-uniform preparation radius is proved for the growing-$m$ quartic construction. Thus one cannot optimize $m=m(\eta)$ inside (FT.16) without new estimates. The four-state example certifies nontrivial acceleration at one fixed order only.

For fixed nonzero kinetic uncertainty and exact nominal thermal preparation, the leading guaranteed completion-time ratio to a non-strong warm state tends to one, while the additive saving diverges as $[(1-\zeta)\lambda_2]^{-1}\log\log(1/\eta)$. This distinction prevents an exaggerated claim of surviving exponential acceleration. With both errors shrinking as positive powers of the cooling tolerance, the nontrivial ratio in (FT.26) is restored. A same-generator eventual norm reversal is separately proved by (FT.21).

# 17. Scope, evidence, and remaining scientific questions

The model is finite, isothermal, and reversible. The path order is an order of configuration states and need not be the increasing energy order. All kinetic uncertainty preserves the bath distribution and path support. Rates are uncertain but constant in time; there is no adversarial time-dependent control. The measured norm is the square root of chi-square divergence. No all-distance ordering, nonreversible extension, quantum extension, smooth-potential realization, or molecular experiment is claimed.

The resource lower bounds require simultaneously minimum state count, equally spaced energies, and a single-valley path. Extra states, irregular energies, or other graphs may change them. The quartic construction uses energy span $2(m+1)\log m/\beta_b$, which is unbounded. The constants $162$ and $24$ are convenient rigorous constants, not optimal leading constants. The hot/cold fixed-ratio asymptotics are not uniform when the target approaches the bath.

The exact calculations accompanying this manuscript check rational completion, all directed rates, boundary cases, and the two four-state examples. Floating-point diagnostics check independent spectral implementations and sensitivity identities. None of these finite checks proves a universally quantified theorem; those conclusions rest on the written arguments. A finite diagnostic check is not a machine-checked proof of the general mathematical claims.

Material open directions include resource lower bounds with nonuniform energies or additional states, a controlled-growing-dimension cooling theorem that keeps a nonzero spectral advantage, and kinetic-immunity constructions on the Gibbs curve for physically constrained nonpath graphs. These are not reclassified as solved by the present special-architecture results.

# References

- **[R1]** I. Klich, O. Raz, O. Hirschberg, M. Vucelja. *Mpemba Index and Anomalous Relaxation*. Physical Review X **9**, 021060 (2019). DOI: [10.1103/PhysRevX.9.021060](https://doi.org/10.1103/PhysRevX.9.021060). Full author version: [arXiv:1711.05829](https://arxiv.org/abs/1711.05829). Section III and published Appendix B, Theorem 1, Eqs. (B1)-(B2), p.021060-16; the inspected arXiv:1711.05829v3 author version numbers this section VIII.
- **[R2]** P. Emmerson. *Organizational Mechanics of Effective Cardinality Transitions* (2026), author preprint. [Zenodo record 21298061](https://zenodo.org/records/21298061). Lemma 7.2, Theorem 7.3 and Corollary 7.5. DOI: [10.5281/zenodo.21298061](https://doi.org/10.5281/zenodo.21298061). Independent journal peer review was not verified; this is not used as a flagship comparator.
- **[R3]** S. Petkov. *Observation cost of nonequilibrium in nonnormal networks: a matched exponent for an explicit four-state generator* (2026). [hexagon:2611.00661v1](https://hexagonmath.org/2611.00661v1). Lemma 3.1. Author preprint; no DOI verified.
- **[R4]** J. C.-H. Lin, M. N. Shirazi. *Inverse Fiedler vector problem of a graph*. Linear Algebra and its Applications **748**, 80-103 (2026). DOI: [10.1016/j.laa.2026.06.011](https://doi.org/10.1016/j.laa.2026.06.011). Author version: [arXiv:2410.09736](https://arxiv.org/abs/2410.09736).
- **[R5]** A. Biswas, R. Rajesh. *Mpemba effect for a Brownian particle trapped in a single well potential*. Physical Review E **108**, 024131 (2023). DOI: [10.1103/PhysRevE.108.024131](https://doi.org/10.1103/PhysRevE.108.024131). Publisher abstract checked; full text not used here.
- **[R6]** Y. Liu, T. V. Vu, R. Chetrite, F. van Wijland, H. Hayakawa. *Predicting the conditions for observing the Mpemba effect*. [arXiv:2606.03445v4](https://arxiv.org/html/2606.03445v4), 11 November 2026. Sections II.2 and IV.6. Its related short paper is [arXiv:2604.01543v5](https://arxiv.org/html/2604.01543v5).
- **[R7]** Z. Lu, O. Raz. *Nonequilibrium thermodynamics of the Markovian Mpemba effect and its inverse*. PNAS **114**, 5083-5088 (2017). DOI: [10.1073/pnas.1701264114](https://doi.org/10.1073/pnas.1701264114).
- **[R8]** T. V. Vu, H. Hayakawa. *Thermomajorization Mpemba Effect*. Physical Review Letters **134**, 107101 (2025). DOI: [10.1103/PhysRevLett.134.107101](https://doi.org/10.1103/PhysRevLett.134.107101). This addresses all monotone distance measures and unrestricted reversible design; its stronger distance-uniform conclusion is not claimed here.

- **[R11]** J. Sun, S. Boyd, L. Xiao, P. Diaconis. *The Fastest Mixing Markov Process on a Graph and a Connection to a Maximum Variance Unfolding Problem*. SIAM Review **48**(4), 681-699 (2006). DOI: [10.1137/S0036144504443821](https://doi.org/10.1137/S0036144504443821). Full author copy: [Stanford PDF](https://web.stanford.edu/~boyd/papers/pdf/fmmp.pdf). Section 6 includes arbitrary prescribed stationary laws.

- **[R12]** M. A. Taye. *Finite-time Mpemba crossings with imperfect preparation* (PDF subtitle: *in reversible Markov systems*). [arXiv:2610.41591v1](https://arxiv.org/abs/2610.41591v1), 30 October 2026. DOI: [10.48550/arXiv.2610.41591](https://doi.org/10.48550/arXiv.2610.41591). Section V and Appendix C. Full author PDF inspected; journal peer review not verified.


- **[R13]** M. Mackinnon, M. Paternostro. *Robustness of the quantum Mpemba effect against state-preparation errors*. New Journal of Physics **28**, 044507 (2026), published 13 April 2026. DOI: [10.1088/1367-2630/ae5840](https://doi.org/10.1088/1367-2630/ae5840). Author version: [arXiv:2511.14837v2](https://arxiv.org/abs/2511.14837v2). Section II.A, equations 24-27 and figures 3-4 inspected.
- **[R14]** S. Noschese, L. Reichel. *Sensitivity of Perron and Fiedler Eigenpairs to Structural Perturbations of a Network*. Numerical Linear Algebra with Applications **32**(5), e70041 (2025), first published 14 October 2025. DOI: [10.1002/nla.70041](https://doi.org/10.1002/nla.70041). Publisher full HTML inspected; eigenpair perturbation formulas are prior.
- **[R15]** S. Pineda Montoya, E. Gallego Gonzalez, J. Porras Barrera, J. H. Rua Munoz. *Laplacian Eigenvectors of Generically Weighted Graphs Have Pairwise Distinct Coordinates*. [arXiv:2611.21979](https://arxiv.org/abs/2611.21979), submitted 16 November 2026. Primary PDF definitions, Theorem 1.2 and Section 7.5 inspected by the independent source reviewer. This is a preprint about the ordinary weighted Laplacian; journal peer review and extension to every nonuniform stationary law are not asserted.
