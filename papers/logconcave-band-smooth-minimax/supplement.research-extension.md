---
title: "Explicit log-concave density bands with rotated curvature adaptation and precision budgets"
lang: en
---

# Abstract

We construct finite-sample honest density bands for every fixed dimension using observed masses of a central box and translated outer boxes. A single explicit affine slope optimizes both certificate endpoints on the entire central box. A finite, parameter-free multiscale library adapts to an unknown rotated local flat subspace: if the log density has r curved coordinates after an unknown orthogonal change of variables, its interior simultaneous width is O_P((log n/n)^(2/(r+4))); on an affine neighborhood it is O_P(n^(−1/2)). Fixed structured truths give matching information orders, including the logarithmic factor for r≥1. A bin-count construction yields the sharp isotropic observation-resolution frontier in every fixed dimension. For arbitrary nested precision quotas and all predictable fresh-sample precision schedules, an exact minimum-maximum formula characterizes the width; hard precision costs give matching lower bounds for all such adaptive schedules and stopping rules. The one-dimensional spacing-relaxation theorem, outward scalar construction and binned-data theorem are included with their full proofs. The procedures are constructive but the full direction library has a large dimension-dependent polynomial size. Global support-boundary risks and arbitrary communication encoders are outside the claims.

# A reader's guide

A density confidence band is a pair of curves or surfaces intended to contain the unknown density at every point of a target region. Its coverage requirement is simultaneous. A band can therefore be valid for an entire shape class while becoming narrower at distributions with additional local structure. Throughout this paper, log-concavity supplies the coverage class; smoothness, positive interior buffers and flat directions determine the width.

The central geometric step uses probabilities of finitely many translated boxes. Concavity transports information from outer boxes to all points of a central box. Because the boxes have the same shape, their exponential integrals contain one common factor. An explicit affine slope then optimizes both bounds simultaneously. This removes an unknown local slope from the width analysis and makes a multiscale collection of the certificates directly evaluable from empirical counts.

The structural result concerns a fixed locally flat subspace after an unknown rotation. For example, on an interior neighborhood a density proportional to \(e^{-(v^\top x)^2}\) has one curved direction, even when every coordinate of \(v\) is nonzero. The procedure searches directions without receiving \(v\), and its width has the one-dimensional smooth order. The theorem requires the neighborhood representation in (M22); the rank of the Hessian at a single point does not suffice.

When observations are bin labels, narrow perturbations with zero mass in each coarse cell are invisible to that resolution. This gives both the bin-width floor and the lower bounds for an entire adaptive observation record. The precision results assume a fixed common origin, nested grids, and resolution selected before each fresh draw. The hard-budget results use the positive dyadic menu specified in Section H5.

## Main notation

| Symbol | Meaning |
| --- | --- |
| \(f,\varphi\) | The true density and its log density |
| \(\alpha\) | The simultaneous coverage error; lower bounds assume \(0\lt\alpha\lt1/2\) |
| \(I,J\) | The compact target and a positive interior neighborhood with a fixed buffer |
| \(\mathcal W_n(I)\) | Supremum of the positive-part density-band width; empty bands do not count as coverage |
| \(d,r\) | Fixed ambient dimension and the number of locally curved directions in (M22) |
| \(c_i,d_0\) | Certified lower outer-box masses and an upper central-box mass |
| \(b^*,W^*\) | The explicit common optimizing slope and exponential-integral factor in (M6) |
| \(h_j,N_j\) | A resolution and the number of observations at least as fine as that resolution |
| \(R_{\boldsymbol n,\boldsymbol h,d}\) | The exact minimum-maximum width order in (M37) |
| \(B,c(h)\) | The pathwise observation budget and the declared precision cost |

The matrix \(A\) in Sections 11–15 is an invertible template shape; the function \(A(t)\) in the univariate comparison is an affine line. Equation labels with prefix M refer to the multivariate theory, while H labels refer to the detailed allocation proofs. Constants may depend on fixed dimension and the explicitly stated local bounds.

## Proof structure and boundaries

| Results | Main step | Scope |
| --- | --- | --- |
| Theorems 1–2 and 5 | Five-block comparison for the original spacing relaxation; fixed-Gaussian mixture lower bound | Original univariate relaxation, with separate U/V constraints |
| Theorems 8–10 | Outward scalar certificates and observable bin-mass constraints | Rational-input computation and binned statistical inference are distinct statements |
| Theorems M1–M2 | Common optimizing slope and simultaneous binomial calibration | Finite-sample coverage over all log-concave densities in fixed dimension |
| Theorems M3–M5 | Rotated thin boxes, fixed-level spending and structured fixed-truth alternatives | Interior curvature-dimension adaptation and its matching orders |
| Theorem M6 | Observable aligned boxes and zero-cell-mass alternatives | Isotropic bins; its logarithmic lower bound requires a target containing a cube |
| (M37)–(M40), Section 17 | Predictable pooling and a common simulator for the complete transcript | Nested precision channels and the stated hard-budget menu |

The matching lower bounds establish orders at specified fixed truths. They do not establish optimal width at every individual density. The full direction library is finite but grows as a large dimension-dependent polynomial; the results provide no practical high-dimensional or uniform bit-complexity guarantee.

# Contributions and reading order

Sections 1–8 give the exact and binned univariate results with complete proofs. Sections 11–14 give the new observable translated-box certificate, its common optimizer, one finite honest multivariate procedure, unknown-rotation curvature adaptation and matching lower bounds. Section 15 proves the multivariate binned theorem and the precision-allocation and cost consequences. Section 16 compares the strongest neighboring mechanisms. Section 17 supplies the detailed predictable-transcript and allocation proofs. All smoothness and low-complexity assumptions concern width, while coverage holds throughout the stated full log-concave class.


# Univariate overview

We determine the smooth interior width of log-concave density confidence bands when observations are exact or available only as bin indices. For exact data, the original order-statistic spacing relaxation of Walther, Ali, Shen and Boyd has supremum width \(O_P((\log n/n)^{2/5})\) under local \(C^2\) regularity of the true log density. A certified outward construction preserves this rate and reduces its knot calculations to monotone scalar problems. Any band honest over a fixed strictly curved class must have at least this order at one fixed Gaussian truth. With only equal-width bins of width \(h\), a band based on multiscale bin counts is honest over all univariate log-concave densities and has width \(O_P((\log n/n)^{2/5}\vee h^2)\) under the same local smoothness. Both terms are necessary at the same Gaussian. On locally log-affine regions the binned construction retains a near-parametric rate as \(h\to 0\).

# 1. Model and exact-sample results

Let \(X_1,\ldots,X_n\) be independent with a log-concave density \(f\) on \(\mathbb R\), represented by its upper semicontinuous version. Write \(\varphi=\log f\) on the positive interior of its support. Fix a confidence error \(\alpha\in(0,1)\). The exact-observation band in Sections 2–5 is the construction of Walther–Ali–Shen–Boyd [WASB], equations (4)–(9) and Section 2.4, with **all** the design points in their equation (4). Its coordinate optimization is global.

We allow the feasible set to be empty. In that event the reported confidence set is empty and its positive-part width is defined to be zero. This convention records infeasibility; it does not report a successful confidence statement. On a nonempty feasible set use the extended-real lower and upper endpoints. The empty branch may be represented by the reversed density pair \([1,0]\) at every point. Thus

\[
\mathcal W_n(I)=\sup_{x\in I}[\widehat u_n(x)-\widehat l_n(x)]_+
\tag{1.1}
\]

is the width of the density band. No assertion that the feasible set is nonempty with probability tending to one is needed.

**Theorem 1 (smooth width of the original relaxation).** Suppose \(J\) is an open interval inside the positive support of \(f\), \(\varphi\in C^2(J)\), and \(I\) is a compact interval contained in \(J\). Then

\[
\mathcal W_n(I)=O_P\!\left\{(\log n/n)^{2/5}\right\}.
\tag{1.2}
\]

The original finite-sample simultaneous coverage, at least \(1-\alpha\), is retained. The upper-rate constants can be chosen uniformly when fixed nested compact neighborhoods of \(I\) have common bounds

\[
0\lt m_0\le f\le M_0,\qquad |\varphi'|\le G,
\qquad -K\le\varphi''\le0,
\tag{1.3}
\]

and the neighborhood margins are bounded below by a positive constant. The common positive lower bound is required on an outer compact buffer as well, so that the inner buffer has a uniform positive probability margin on both sides.

**Theorem 2 (matching honest-band lower bound).** Let \(I\) be a nondegenerate compact interval and \(0\lt \alpha\lt 1/2\). There is a constant \(c_I\gt 0\) such that every sequence of measurable bands honest at level \(1-\alpha\) over the fixed class of positive \(C^2\) densities satisfying

\[
-5/2\le (\log f)''\le-3/2\quad\text{on }\mathbb R
\tag{1.4}
\]

obeys, at the single fixed density \(f_0(x)=\pi^{-1/2}e^{-x^2}\),

\[
\liminf_{n\to\infty}P_{f_0}^n\!\left\{
\mathcal W_n(I)\ge c_I(\log n/n)^{2/5}\right\}
\ge1-2\alpha.
\tag{1.5}
\]

Honesty over all log-concave densities implies the required honesty over this subclass. The lower bound concerns simultaneous bands, not pointwise intervals. It does not preclude faster widths at log-affine densities.

The central exact-sample conclusion of this section is (1.2) for the **original finite-dimensional outer relaxation**. The rate exponent and the spatial-mixture lower-bound method are established statistical ideas. Our deterministic proof develops the supporting-line and concavity mechanism used in [WASB, Appendix 7.2, Lemma 2], with an explicit local affine-defect budget and shrinking intervals. We do not claim that mechanism, the construction of the confidence band, or the known log-affine rate as new.

The \(C^2\) result treats the smooth second-order regime of the published conjecture. Theorem 2 applies even at an analytic Gaussian truth. Section 7 gives an outward-certified scalar construction for exact observations. Section 8 treats observations available only as bin counts and quantifies the loss of spatial resolution. The analysis uses fixed interior intervals and fixed confidence levels.

# 2. The original finite-dimensional constraints

Set

\[
N=n+1,\quad s=\lceil\log_2\log n\rceil,\quad q=2^s,
\quad m=\lfloor(n-1)/q\rfloor+1,
\quad x_i=X_{(1+(i-1)q)}.
\tag{2.1}
\]

We work with sufficiently large \(n\) that the following scales exist. Define

\[
B_{\max}=\lfloor\log_2(n/8)\rfloor-s,\quad
r_B=q2^B,\quad n_B=\lfloor(n-1)/r_B\rfloor,
\quad p_B=r_B/N.
\tag{2.2}
\]

At scale \(B\), the original blocks are

\[
\mathcal I_B=\{[x_{1+(v-1)2^B},x_{1+v2^B}]:1\le v\le n_B\}.
\tag{2.3}
\]

Let

\[
H_n=\sum_{B=0}^{B_{\max}}\frac1{B+2},\qquad
\delta_B=\frac{\alpha}{2(B+2)n_BH_n}.
\tag{2.4}
\]

The lower and upper mass bounds \(c_B,d_B\) are the \(\delta_B\) and \(1-\delta_B\) quantiles of \(\operatorname{Beta}(r_B,N-r_B)\). These are the source's exact beta quantiles, not concentration-bound replacements.

For real vectors \(\ell=(\ell_1,\ldots,\ell_m)\) and \(g=(g_2,\ldots,g_{m-1})\), require

\[
\ell_j\le\ell_i+g_i(x_j-x_i),
\qquad 2\le i\le m-1,\ j\in\{i-1,i+1\}.
\tag{2.5}
\]

Put \(h_i=x_{i+1}-x_i\), \(s_i=(\ell_{i+1}-\ell_i)/h_i\). Let \(\psi\) be the piecewise affine interpolant of the \(\ell_i\). Define the exact cell integrals

\[
L_i=\int_{x_i}^{x_{i+1}}e^{\ell_i+s_i(t-x_i)}\,dt.
\tag{2.6}
\]

On interior cells the source uses

\[
U_i=\int_{x_i}^{x_{i+1}}
e^{\ell_{i+1}+g_{i+1}(t-x_{i+1})}\,dt\quad(i\le m-2),
\tag{2.7}
\]

\[
V_i=\int_{x_i}^{x_{i+1}}
e^{\ell_i+g_i(t-x_i)}\,dt\quad(i\ge2).
\tag{2.8}
\]

At the two exceptional cells, \(U_{m-1}\) uses the left support at \(x_{m-1}\), and \(V_1\) uses the right support at \(x_2\). These conventions are part of the original construction and remain in force. Every integral equals the source's formula using \(E(z)=\int_0^1e^{zt}\,dt\).

For each \([x_j,x_k]\in\mathcal I_B\), impose the three separate constraints

\[
c_B\le\sum_{i=j}^{k-1}U_i,\qquad
c_B\le\sum_{i=j}^{k-1}V_i,\qquad
\sum_{i=j}^{k-1}L_i\le d_B.
\tag{2.9}
\]

Write \(\mathcal V_n\) for this real-vector feasible set. There is no normalization constraint on \(e^\psi\). This is exactly the vector optimization specified by (5)–(9) of [WASB]. If one additionally requires that the nodal values extend to a normalized density, the resulting set is smaller and the width upper bound still applies.

For a nonempty set define the global coordinate endpoints

\[
a_i=\inf_{(\ell,g)\in\mathcal V_n}\ell_i,
\qquad b_i=\sup_{(\ell,g)\in\mathcal V_n}\ell_i.
\tag{2.10}
\]

These endpoints may lie in \(a_i\in[-\infty,\infty)\) and \(b_i\in(-\infty,\infty]\); local finiteness is a proved high-probability property, not an assumption. We neither assume that these extrema are attained nor that the vector \((a_i)_i\) is itself feasible. On interior cells the original lower log band is the linear interpolation of the \(a_i\). Its upper log band is

\[
\widehat b(t)=\min\{b_i+S_i^-(t-x_i),
b_{i+1}+S_{i+1}^+(t-x_{i+1})\},
\tag{2.11}
\]

where

\[
S_i^-=\min_{j\lt i}\frac{b_i-a_j}{x_i-x_j},\qquad
S_i^+=\max_{j\gt i}\frac{a_j-b_i}{x_j-x_i}.
\tag{2.12}
\]

At the data boundaries use the one-sided extrapolants of [WASB, Section 2.4]; the lower log band is \(-\infty\) outside the design range. The density band is \(\widehat l=e^{\widehat a}\), \(\widehat u=e^{\widehat b}\). Only the interior formula (2.11) is needed for (1.2). Knot values are assigned directly. On an open cell a lower interpolant with an endpoint \(-\infty\) is \(-\infty\). Upper extrapolants can equivalently be written \((1+t)b_i-ta_j\), with \(t\gt 0\), or their right-sided counterpart. These forms have no undefined subtraction of opposite infinities: an infinite \(b_i\) or \(-a_j\) gives \(+\infty\). The infimum over an empty family is \(+\infty\).

All subsequent upper bounds are deterministic on the stated sample events. Measurability can be made explicit. On the open set of strictly ordered data the finite constraint graph is Borel, since its functions are continuous. Projecting this graph with a coordinate inequality gives analytic sets, so its extrema and nonemptiness event have universally measurable versions. Interpolations and finite extrapolation envelopes preserve universal measurability. Their supremum on a compact interval is a countable supremum over a fixed dense rational set together with the finitely many knots and interval endpoints, using piecewise continuity on open cells. Thus completed-probability interpretations are available; outer-probability bounds hold without choosing versions. Data ties have probability zero in the assumed density model and are assigned the uninformative band.

**Coverage.** For a true log-concave density, choose a supergradient of \(\varphi\) at each interior knot. Its nodal values satisfy (2.5), and its true cell masses lie between \(L_i\) and both appropriate supporting-line upper integrals. The probability content of every scale-\(B\) block is \(\operatorname{Beta}(r_B,N-r_B)\). The union bound gives probability at least

\[
1-\sum_B2n_B\delta_B=1-\alpha
\tag{2.13}
\]

that all true block masses lie between \(c_B,d_B\). On that event the true nodal vector is feasible. Concavity places the true log density above the interpolated lower endpoints and below every valid extrapolant in (2.11)–(2.12). This proves simultaneous coverage, including under the empty-set convention.

# 3. A deterministic affine-comparison bound

This section concerns arbitrary deterministic grids and real feasible vectors. Its usefulness is that a feasible candidate may have very large curvature or highly unequal spacings.

**Lemma 3 (ordered slopes).** Under (2.5),

\[
s_{i-1}\ge g_i\ge s_i,\qquad
g_i\ge g_{i+1}.
\tag{3.1}
\]

Consequently \(\psi\) is concave. For any affine \(A(t)=a+bt\), the residual \(u(t)=\psi(t)-A(t)\) is concave and \(g_i-b\) is nonincreasing.

*Proof.* Divide the two inequalities in (2.5) by the positive adjacent lengths, reversing the inequality for the negative left displacement. This gives the first pair. Inserting \(s_i\) between \(g_i\) and \(g_{i+1}\) gives the second. Nonincreasing consecutive slopes characterize concavity of a continuous piecewise affine function. \(\square\)

An **interior block** is \(B=[x_j,x_k]\) with \(2\le j\lt k\le m-1\). Write

\[
W(B)=\int_Be^{A(t)}\,dt\gt 0.
\tag{3.2}
\]

**Lemma 4 (a usable block contains a high node).** Suppose the two original lower constraints on an interior block have a positive bound \(c\). If the block does not satisfy \(g_j\gt b\gt g_k\), it has a node \(x_v\) such that

\[
u(x_v)\ge\log\{c/W(B)\}.
\tag{3.3}
\]

Among any two ordered blocks with disjoint interiors, at most one satisfies \(g_j\gt b\gt g_k\).

*Proof.* If \(g_k\ge b\), then every right supporting-line integrand on the block is at most \(e^{A(t)+M_B}\), where \(M_B=\max_{j\le v\le k}u(x_v)\): indeed

\[
\ell_{i+1}+g_{i+1}(t-x_{i+1})-A(t)
=u(x_{i+1})+(g_{i+1}-b)(t-x_{i+1})\le M_B.
\]

Thus \(c\le\sum U_i\le e^{M_B}W(B)\). If instead \(g_j\le b\), use \(t-x_i\ge0\) and the left supporting lines to obtain \(c\le\sum V_i\le e^{M_B}W(B)\). These cases cover failure of \(g_j\gt b\gt g_k\), including equalities. Taking logarithms proves (3.3).

For ordered blocks with \(k\le j'\), two strict crossings would give \(b\gt g_k\ge g_{j'}\gt b\), a contradiction. \(\square\)

**Theorem 5 (five-block comparison).** Fix a point \(x\) in the grid range, \(h\gt 0\), and an affine \(A\). Choose two ordered interior blocks in each of

\[
[x-8h,x-2h],\qquad [x+2h,x+8h],
\tag{3.4}
\]

with disjoint interiors on each side. Let their positive lower bounds be \(c_D\). Choose an interior central block \(C\subset[x-h,x+h]\) having the original upper bound \(L(C)=\sum_C L_i\le d_C\), where \(d_C\gt 0\). Set

\[
\lambda=\min_D\log\{c_D/W(D)\},\qquad
\nu=\log\{d_C/W(C)\}.
\tag{3.5}
\]

Then every vector obeying these constraints satisfies

\[
\boxed{\lambda\le\psi(x)-A(x)\le2\nu-\lambda.}
\tag{3.6}
\]

*Proof.* Lemma 4 selects one high node on each side, say \(y_-\le x-2h\) and \(y_+\ge x+2h\), with \(u(y_\pm)\ge\lambda\). The chosen block can depend on the candidate vector; the minimum in (3.5) is over all four fixed blocks, so the bound is uniform over vectors. Concavity gives \(u(x)\ge\lambda\).

For \(t\in C\) to the left of \(x\), write \(t=(1-\theta)x+\theta y_-\), where \(0\le\theta\le1/2\). Then

\[
u(t)\ge(1-\theta)u(x)+\theta\lambda
\ge\{u(x)+\lambda\}/2.
\tag{3.7}
\]

Use \(y_+\) on the right. Integration over \(C\) now gives

\[
d_C\ge\int_Ce^{\psi(t)}dt
\ge e^{\{u(x)+\lambda\}/2}W(C).
\]

Taking logarithms proves (3.6). The central block need not be symmetric about \(x\), and \(x\) need not be a grid node. \(\square\)

**Two restrictions that matter.** The proof uses interior blocks, so it never applies a right-support formula to the exceptional last cell or a left-support formula to the exceptional first cell. Nor does it replace (2.9) by \(c\le\sum\min(U_i,V_i)\). The latter replacement is false. For six equally spaced nodes take

\[
\ell=(-2M,-M,0,0,0,-M),\quad (g_2,g_3,g_4,g_5)=(M,M,0,-M),\quad M\gt 0.
\]

On the original dyadic block \([x_3,x_5]\), \(U=(1,E(M))\), \(V=(E(M),1)\), and \(L=(1,1)\). The two original lower constraints can hold for \(2\lt c\le1+E(M)\), although \(\sum\min(U_i,V_i)=2\lt c\). This refutes the local substitution, not full feasibility under every scale constraint. It is a crossing block; Lemma 4 avoids it.

**Corollary 6 (local affine-defect oracle).** Let \(\varphi\) be a true concave log density on \([x-8h,x+8h]\), and choose a supporting affine function \(A\) with \(A(x)=\varphi(x)\). Define

\[
\omega_f(x,h;A)=\sup_{|t-x|\le8h}\{A(t)-\varphi(t)\}.
\tag{3.8}
\]

Suppose the four flanking bounds obey \(c_D\ge(1-\varepsilon)P_f(D)\), the central bound obeys \(d_C\le(1+\varepsilon)P_f(C)\), and \(0\le\varepsilon\le1/2\). Every feasible vector then obeys

\[
\log(1-\varepsilon)-\omega_f
\le\psi(x)-\varphi(x)
\le2\log(1+\varepsilon)-\log(1-\varepsilon)+\omega_f.
\tag{3.9}
\]

Its pointwise log diameter is at most

\[
2\log\frac{1+\varepsilon}{1-\varepsilon}+2\omega_f,
\tag{3.10}
\]

and \(|\psi(x)-\varphi(x)|\le4\varepsilon+\omega_f\).

*Proof.* The supporting-line property gives \(e^{-\omega_f}W(D)\le P_f(D)\le W(D)\). Therefore \(\lambda\ge\log(1-\varepsilon)-\omega_f\) and \(\nu\le\log(1+\varepsilon)\). Apply (3.6), then use \(\log(1+\varepsilon)\le\varepsilon\) and \(-\log(1-\varepsilon)\le2\varepsilon\). \(\square\)

For \(-K\le\varphi''\le0\), its tangent has

\[
\omega_f(x,h)\le32Kh^2.
\tag{3.11}
\]

Only the **true** log density appears in this curvature condition.

# 4. Simultaneous control of the exact beta constraints

**Lemma 7 (a sufficient beta concentration bound).** If \(Z\sim\operatorname{Beta}(r,N-r)\), \(1\le r\lt N\), \(p=r/N\), \(t\ge1\), and \(N\ge64t\), then

\[
P\{|Z-p|\gt D(p,t)\}\le4e^{-t},\qquad
D(p,t)=8\sqrt{pt/N}+8t/N.
\tag{4.1}
\]

*Proof.* Represent \(Z=S_r/S_N\), where \(S_j\) sums \(j\) independent mean-one exponential variables. For an integer \(j\), its centered logarithmic moment generating function is

\[
\log E e^{\lambda(S_j-j)}=j\{-\log(1-\lambda)-\lambda\}.
\]

For \(0\le\lambda\lt 1\), the expression in braces is at most \(\lambda^2/[2(1-\lambda)]\); this follows by comparing power-series coefficients. The corresponding negative-\(\lambda\) bound is at most \(\lambda^2/2\). The Chernoff argument gives, in particular, the looser convenient bound

\[
P\{|S_j-j|\gt 2\sqrt{jt}+2t\}\le2e^{-t}.
\tag{4.2}
\]

Apply it to \(j=r,N\). On the joint event \(S_N\ge N/2\), since \(2\sqrt{t/N}+2t/N\le9/32\). Therefore

\[
\left|\frac{S_r}{S_N}-p\right|
\le\frac2N\{2\sqrt{rt}+2t+p(2\sqrt{Nt}+2t)\}
\le8\sqrt{pt/N}+8t/N,
\]

where \(p\le\sqrt p\). The union bound proves (4.1). No independence of \(S_r\) and \(S_N\) was used. \(\square\)

Fix \(0\lt \eta\lt 1\) and put

\[
T_B=\log\frac{8(B+2)n_BH_n}{\alpha\eta},\qquad
D_B=8\sqrt{p_BT_B/N}+8T_B/N.
\tag{4.3}
\]

For all sufficiently large \(n\), Lemma 7 applies at every scale. Since \(4e^{-T_B}=\eta\delta_B\le\delta_B\), continuity of the beta distribution implies

\[
c_B\ge p_B-D_B,\qquad d_B\le p_B+D_B.
\tag{4.4}
\]

For the true spacings it also implies a simultaneous event \(\mathcal E_{n,\eta}\), of probability at least \(1-\alpha\eta/2\), on which

\[
|P_f(D)-p_B|\le D_B
\quad\text{for all }B\text{ and }D\in\mathcal I_B.
\tag{4.5}
\]

Indeed, summing \(4n_Be^{-T_B}\) gives \(\alpha\eta/2\). Whenever \(D_B\le p_B/8\), define

\[
\varepsilon_B=4D_B/p_B\le1/2.
\tag{4.6}
\]

Then (4.4)–(4.5) give simultaneously

\[
c_B\ge(1-\varepsilon_B)P_f(D),\qquad
d_B\le(1+\varepsilon_B)P_f(D).
\tag{4.7}
\]

For example, \((p_B+D_B)/(p_B-D_B)\le1+4D_B/p_B\). This event is distinct from the coverage event: it does not require the true density to satisfy all exact confidence constraints.

# 5. Grid geometry, upper rate and continuous extension

## 5.1. The truncated last block

Choose a compact \(J_0\) inside \(J\), containing a fixed neighborhood of \(I\), with \(f\ge m_0\gt 0\) on \(J_0\). At scale \(B\) the last endpoint is \(X_{(e_B)}\), where \(e_B=1+n_Br_B\). It need not equal \(x_m\). Its missing-tail rank

\[
R_B=N-e_B=n-n_Br_B\in\{1,\ldots,r_B\}
\]

gives

\[
1-F(X_{(e_B)})\sim\operatorname{Beta}(R_B,N-R_B),
\quad E[1-F(X_{(e_B)})]\le p_B.
\tag{5.1}
\]

Also \(E F(X_{(1)})=1/N\). Thus for any deterministic scale sequence with \(p_B\to0\), Markov's inequality proves that its partition covers \(J_0\) with probability tending to one.

For an oracle simultaneous over several scales, choose \(p_*\gt 0\) below one quarter of both tail probabilities at the endpoints of \(J_0\). Beta variance is at most \(1/[4(N+1)]\); hence each scale with \(p_B\le p_*\) fails to have tail mass below \(2p_*\) with probability at most \(1/[4(N+1)p_*^2]\). A union over \(O(\log n)\) scales still tends to zero. The left extreme is handled by \(P(F(X_{(1)})\gt 2p_*)=(1-2p_*)^n\).

## 5.2. Selecting the five actual blocks

For an admissible scale put

\[
h_B=16p_B/m_0.
\tag{5.2}
\]

Suppose its partition covers \([x-9h_B,x+9h_B]\subset J_0\), (4.5) holds, and \(D_B\le p_B/8\). A block intersecting \([x-8h_B,x+8h_B]\) cannot have an endpoint outside \([x-9h_B,x+9h_B]\): it would contain an interval of length \(h_B\) with probability at least \(m_0h_B=16p_B\), contradicting its probability at most \(9p_B/8\). Consequently its physical length is at most

\[
\frac{9p_B}{8m_0}\lt h_B/8.
\tag{5.3}
\]

The block containing \(x\) is therefore a permissible central block. Each of the four windows

\[
[x-7h_B,x-6h_B],\ [x-4h_B,x-3h_B],
\ [x+3h_B,x+4h_B],\ [x+6h_B,x+7h_B]
\tag{5.4}
\]

contains a whole partition block: the first partition endpoint after its left edge is within one maximal block length, and the next endpoint is within two. All five blocks are strictly interior, satisfy the original constraints, and meet Theorem 5. This argument applies simultaneously to every \(x\) whose buffered window lies in \(J_0\).

Combining Corollary 6 with (4.7) proves the explicit oracle

\[
|\psi(x)-\varphi(x)|
\le\inf_{B\ \mathrm{admissible}}
\{4\varepsilon_B+\omega_f(x,h_B;A_x)\}.
\tag{5.5}
\]

The same sample event works for all feasible candidates and all admissible scales. The affine reference and scale in this bound are analytical choices; the band itself is unchanged.

## 5.3. Smooth rate at all local knots

Let \(a_n=(\log n/n)^{1/5}\). For large \(n\), dyadic scales include a deterministic \(B_n\) with

\[
p_{B_n}\in[m_0a_n/16,m_0a_n/8).
\tag{5.6}
\]

This follows because their smallest mass is \(\Theta(\log n/n)\), their largest mass is bounded below by a positive constant, and successive masses double. Thus \(h_{B_n}\asymp a_n\), \(T_{B_n}=O(\log n)\), and

\[
\varepsilon_{B_n}
=O\!\left(\sqrt{\frac{\log n}{na_n}}+
\frac{\log n}{na_n}\right)=O(a_n^2).
\tag{5.7}
\]

In particular the admissibility inequality \(D_B\le p_B/8\) eventually holds. The partition covers the required fixed neighborhood with probability tending to one by (5.1). Its physical window fits inside \(J_0\) uniformly over a smaller compact buffer \(J_1\) around \(I\). On \(\mathcal E_{n,\eta}\), (3.11) and (5.5) give

\[
\sup_{x\in J_1}|\psi(x)-\varphi(x)|\le C_\eta a_n^2
\quad\text{for every feasible candidate.}
\tag{5.8}
\]

Letting \(\eta\) be arbitrarily small gives the asserted stochastic order. Neither the event that the truth is feasible nor a smoothness assumption on a candidate was used.

The finest-grid mass bound \(p_0+D_0=O(\log n/n)\), together with \(f\ge m_0\) on a buffer, similarly gives the maximum local mesh

\[
\Delta_n=O_P(\log n/n)=o_P(a_n^2).
\tag{5.9}
\]

A finest cell meeting \(J_1\) cannot leave its fixed buffer for large \(n\), because crossing that buffer would require a fixed positive probability mass.

## 5.4. Passing to the published continuous band

On a nonempty feasible set, take infima and suprema in (5.8). For every local knot,

\[
|a_i-\varphi(x_i)|\le E_n,\qquad
|b_i-\varphi(x_i)|\le E_n,
\quad E_n=C_\eta a_n^2.
\tag{5.10}
\]

No common extremizing vector is needed. The lower log interpolation satisfies

\[
\widehat a(t)\ge\varphi(t)-E_n-K\Delta_n^2/8.
\tag{5.11}
\]

To bound the upper formula, choose a fixed \(d\gt 0\) small enough that for all knots in the relevant cells there are knots \(x_j\lt x_i\) at distance between \(d\) and \(2d\), inside \(J_1\). Such knots exist once \(\Delta_n\lt d/2\). One allowed term in the minimum defining \(S_i^-\) gives

\[
S_i^-\le G+2E_n/d.
\]

For \(t\in[x_i,x_{i+1}]\), (2.11) is no larger than its left extrapolant, so

\[
\widehat b(t)\le\varphi(t)+E_n+2G\Delta_n+2E_n\Delta_n/d.
\tag{5.12}
\]

The finitely many local endpoint quantities involved are finite by (5.10). Remote terms in the original minimum can only decrease this upper bound. For a nonempty feasible set, the extension covers every feasible concave polygon, so the lower log band does not exceed the upper log band in the interval considered. Since \(f\) is bounded there, exponentiating (5.11)–(5.12) gives

\[
\sup_{t\in I}(\widehat u(t)-\widehat l(t))
\le C\{E_n+\Delta_n\}=O_P(a_n^2).
\]

An empty band has zero positive-part width by definition. This proves Theorem 1.

If one restricts \(\mathcal V_n\) further, each \(a_i\) increases and each \(b_i\) decreases. Every upper extrapolant in (2.11) is nondecreasing in all the \(b_i\) it uses and nonincreasing in all the \(a_j\) it uses. The upper band therefore decreases, and the lower interpolation increases. The larger vector relaxation is sufficient to bound the density-normalized interpretation as well.

## 5.5. Adaptation consequences and their scope

If the supporting-line defect is bounded by \(C|t-x|^\beta\) uniformly locally, with \(1\lt \beta\le2\), (5.5) gives the upper rate

\[
O_P\!\left\{(\log n/n)^{\beta/(2\beta+1)}\right\}
\tag{5.13}
\]

by taking \(h\asymp(\log n/n)^{1/(2\beta+1)}\). We make no matching-lower-bound claim for every such class.

If \(\varphi\) is affine on a fixed neighborhood, take an admissible fixed-order positive mass scale. Then \(n_B=O(1)\), \(B=\Theta(\log n)\), and \(H_n=\Theta(\log\log n)\). Hence \(T_B=O(\log\log n)\) and the same oracle gives \(O_P(\sqrt{\log\log n/n})\). This recovers the adaptation already proved in [WASB]; it is an internal consistency check, not another new theorem claim.

# 6. A direct matching lower bound

We prove Theorem 2 with explicit perturbations. The method also shows why an analytic true density alone cannot force a faster rate for a band required to be honest over a larger shape-constrained class.

## 6.1. A compactly supported zero-mass bump

Define

\[
\zeta(u)=
\begin{cases}
(1-4u^2)^3(1-36u^2),&|u|\le1/2,\\
0,&|u|\gt 1/2.
\end{cases}
\tag{6.1}
\]

This is \(C^2(\mathbb R)\), since the polynomial has a third-order zero at either endpoint. Direct polynomial integration gives

\[
\zeta(0)=1,\qquad \int\zeta=0,\qquad
B_\zeta:=\int\zeta^2=\frac{65536}{255255}.
\tag{6.2}
\]

Its expansion is \(2304u^8-1792u^6+480u^4-48u^2+1\). Safe bounds are

\[
B_0=\|\zeta\|_\infty=1,\quad
B_1=\|\zeta'\|_\infty\le96,\quad
B_2=\|\zeta''\|_\infty\le3456.
\tag{6.3}
\]

For the first bound put \(z=4u^2\in[0,1]\): \((1-z)^3(1-9z)\) has maximum 1 and minimum \(-16/27\). The derivatives factor as

\[
\zeta'(u)=96u(2u-1)^2(2u+1)^2(12u^2-1),
\]

\[
\zeta''(u)=96(2u-1)(2u+1)(336u^4-56u^2+1).
\]

The displayed coarse derivative bounds follow on \(|u|\le1/2\). The accompanying rational certificate independently verifies the identities, endpoint matching, integrals and safe bounds. It is a certificate for these polynomial facts, not a proof of the statistical theorem.

## 6.2. Fixed smooth strictly concave class

Choose \(I_0=[a_0,b_0]\subset\operatorname{int}I\), with length \(\ell\gt 0\), and put

\[
R=\max(|a_0|,|b_0|),\quad
m_* =\inf_{I_0}f_0\gt 0,\quad
C_1=B_1+2RB_0,
\quad C_2=B_2+4RB_1+(2+4R^2)B_0.
\]

Fix a positive amplitude

\[
A\le\min\{m_*/(2B_0),\ m_*/(8C_2),\ m_*/(4C_1)\}.
\tag{6.4}
\]

For \(0\lt h\le1\), let \(M=\lfloor\ell/h\rfloor\), take centers \(t_j=a_0+(j-1/2)h\), and define

\[
f_j(x)=f_0(x)+Ah^2\zeta((x-t_j)/h),\qquad 1\le j\le M.
\tag{6.5}
\]

The perturbations have disjoint interiors of support. By (6.2), every \(f_j\) integrates to exactly one; no normalization correction changes it elsewhere.

On a perturbation support write \(f_j=f_0(1+v_j)\). Since \(f_0^{-1}=\sqrt\pi e^{x^2}\), differentiating gives

\[
\|v_j\|_\infty\le AB_0/m_*,\quad
\|v_j'\|_\infty\le AC_1/m_*,\quad
\|v_j''\|_\infty\le AC_2/m_*.
\tag{6.6}
\]

The factors of \(h\) in the last two derivatives are at most one. Thus \(1+v_j\ge1/2\), and

\[
|\{\log(1+v_j)\}''|
\le2\|v_j''\|_\infty+4\|v_j'\|_\infty^2\le1/2.
\]

It follows that \(-5/2\le(\log f_j)''\le-3/2\). Outside the bump, the curvature is exactly \(-2\). The matching derivatives at support endpoints make each density globally positive and \(C^2\). All alternatives and \(f_0\) belong to the one fixed class (1.4), independently of \(n\) and \(h\). At the own center,

\[
f_j(t_j)-f_0(t_j)=Ah^2.
\tag{6.7}
\]

## 6.3. Mixture indistinguishability

Let \(P_j\) have density \(f_j\) and let

\[
Q_n=M^{-1}\sum_{j=1}^MP_j^{\otimes n}.
\tag{6.8}
\]

One common index is selected for the entire sample. This is not the product of the one-observation mixture.

Zero mass and disjoint support imply, for \(j\ne k\),

\[
\int\frac{f_jf_k}{f_0}=1.
\tag{6.9}
\]

For a diagonal term put

\[
V_j=\int\frac{(f_j-f_0)^2}{f_0}
\le\frac{A^2B_\zeta}{m_*}h^5=:C_0h^5.
\tag{6.10}
\]

Expanding the square of the sample-mixture likelihood ratio gives the exact identity and bound

\[
\chi^2(Q_n,P_0^{\otimes n})
=\frac1{M^2}\sum_{j=1}^M\{(1+V_j)^n-1\}
\le\frac{e^{nC_0h^5}-1}{M}.
\tag{6.11}
\]

Choose \(h=h_n=(\gamma\log n/n)^{1/5}\) with \(C_0\gamma\lt 1/5\), for example \(\gamma=(20C_0)^{-1}\). Then \(M\asymp h_n^{-1}\) and (6.11) tends to zero. Cauchy–Schwarz yields

\[
\|Q_n-P_0^{\otimes n}\|_{\rm TV}
\le\tfrac12\sqrt{\chi^2(Q_n,P_0^{\otimes n})}=o(1).
\tag{6.12}
\]

## 6.4. From honesty to width at the fixed truth

Let \(A_0\) be the event that the band covers \(f_0\) throughout \(I\); let \(A_j\) be the corresponding event for \(f_j\), and \(A=\bigcup_{j=1}^M A_j\). Honesty gives \(P_0^n(A_0)\ge1-\alpha\) and

\[
Q_n(A)\ge M^{-1}\sum_jP_j^n(A_j)\ge1-\alpha.
\]

Consequently

\[
P_0^n(A_0\cap A)\ge1-2\alpha-\|Q_n-P_0^n\|_{\rm TV}.
\tag{6.13}
\]

On this event the band contains \(f_0\) and at least one \(f_j\), so its width at \(t_j\) is at least \(Ah_n^2\). In particular the finite-sample inequality is

\[
P_0^n\{\mathcal W_n(I)\ge Ah_n^2\}
\ge1-2\alpha-\frac12
\sqrt{\frac{e^{nC_0h_n^5}-1}{\lfloor\ell/h_n\rfloor}}.
\tag{6.14}
\]

Taking \(c_I=A\gamma^{2/5}\) proves Theorem 2. The proof works for empty bands as well: an empty band belongs to none of the coverage events used in (6.13).

# 7. A globally certified scalar construction

The original global extrema remain the object of Theorem 1. We now construct a second band which contains those extrema at the knots, retains their smooth rate, and needs only monotone scalar equations. Its endpoints need not equal the original extrema. The new result is an outward certificate for the original relaxation, rather than a convergence theorem for its nonconvex numerical solver.

## 7.1. One root optimizes both endpoints

The outer radius \(8h\) in Theorem 5 was used only to bound the approximation defect. Its proof remains valid with any fixed outer radius \(Rh\), \(R\ge2\). Here use the stricter separation

\[
D_{L,1},D_{L,2}\subset[x-12h,x-3h],\quad
D_{R,1},D_{R,2}\subset[x+3h,x+12h],\quad C\subset[x-h,x+h].
\tag{7.1}
\]

Blocks on each side are ordered with disjoint interiors; all five are interior original blocks. Define

\[
W_D(b)=\int_D e^{b(t-x)}\,dt,\quad
\lambda_L(b)=\min_{D\text{ left}}\log\frac{c_D}{W_D(b)},\quad
\lambda_R(b)=\min_{D\text{ right}}\log\frac{c_D}{W_D(b)},
\tag{7.2}
\]

\[
\lambda(b)=\min\{\lambda_L(b),\lambda_R(b)\},\quad
\nu(b)=\log\frac{d_C}{W_C(b)},\quad F(b)=2\nu(b)-\lambda(b).
\tag{7.3}
\]

These functions are finite and continuous for real \(b\). Theorem 5 with \(A(t)=b(t-x)\) gives, for every feasible vector and every \(b\),

\[
\lambda(b)\le\psi(x)\le F(b).
\tag{7.4}
\]

**Theorem 8 (common scalar optimizer and finite certificates).** The function \(H=\lambda_L-\lambda_R\) has a unique zero \(b_*\), which uniquely maximizes \(\lambda\) and uniquely minimizes \(F\) globally. For \(\Delta=b_2-b_1\ge0\),

\[
6h\Delta\le H(b_2)-H(b_1)\le24h\Delta.
\tag{7.5}
\]

If \(b_-\le b_*\le b_+\), set

\[
\begin{split}
L_{\mathrm{cert}}&=\max\{\lambda_L(b_-),\lambda_R(b_+)\},\\
U_{\mathrm{cert}}&=\min\{2\nu(b_-)-\lambda_L(b_-),
                         2\nu(b_+)-\lambda_R(b_+)\}.
\end{split}
\tag{7.6}
\]

Then

\[
L_{\mathrm{cert}}\le\lambda(b_*)\le\psi(x)
 \le F(b_*)\le U_{\mathrm{cert}},
\tag{7.7}
\]

and, for \(w=b_+-b_-\),

\[
0\le\lambda(b_*)-L_{\mathrm{cert}}\le12hw,\qquad
0\le U_{\mathrm{cert}}-F(b_*)\le14hw.
\tag{7.8}
\]

*Proof.* Differentiation under the integral on a finite interval \(D=[a,d]\) gives

\[
\frac{d}{db}\log W_D(b)
=\frac{\int_D(t-x)e^{b(t-x)}\,dt}{\int_D e^{b(t-x)}\,dt}
\in[a-x,d-x].
\tag{7.9}
\]

Each left constituent of \(\lambda_L\) has increments in \([3h\Delta,12h\Delta]\), and each right constituent of \(\lambda_R\) has increments in \([-12h\Delta,-3h\Delta]\). A minimum of functions with common increment bounds inherits those bounds: use a minimizing index at \(b_1\) for the upper inequality and one at \(b_2\) for the lower inequality. This proves (7.5), including at active-block switches. The continuous function \(H\) is strictly increasing, tends to opposite infinities, and has exactly one zero.

Before the zero, \(\lambda=\lambda_L\) strictly increases; afterward, \(\lambda=\lambda_R\) strictly decreases. Put \(F_L=2\nu-\lambda_L\), \(F_R=2\nu-\lambda_R\). Each is the maximum over its two blocks of

\[
2\log d_C-\log c_D+\log W_D-2\log W_C.
\]

By (7.9), left constituents have increments in \([-14h\Delta,-h\Delta]\), and right constituents have increments in \([h\Delta,14h\Delta]\). Their maxima inherit these bounds. Since \(F=\max(F_L,F_R)\) and \(F_L-F_R=-H\), the same crossing uniquely minimizes \(F\). Branch monotonicity proves (7.7), and the Lipschitz bounds prove (7.8). No differentiability of a minimum envelope is required. \(\square\)

If \(M\ge |H(0)|\), an explicit starting bracket is

\[
[-M/(6h),M/(6h)].
\tag{7.10}
\]

If a certified midpoint evaluation gives \(H(b_m)\in[L,U]\) with \(L\le0\le U\), strong monotonicity gives the replacement bracket

\[
[b_m-U/(6h),\,b_m-L/(6h)]
\tag{7.11}
\]

intersected with the old bracket. Otherwise use ordinary sign bisection. Refined interval precision makes (7.11) arbitrarily short even at an exact root, so equality causes no infinite sign-decision loop. For log-endpoint error at most \(\rho\gt 0\), make \(14hw\) and endpoint evaluation errors at most suitable fractions of \(\rho\). Bisection uses \(O(1+\log(1+M/\rho))\) arithmetic queries with refined accuracy. This is not a uniform bit complexity bound for arbitrary rational data.

There is also a robust fallback: any finite set of slopes \(\mathcal B\) yields valid endpoints

\[
\max_{b\in\mathcal B}\lambda(b),\qquad
\min_{b\in\mathcal B}F(b).
\tag{7.12}
\]

Thus premature termination can preserve validity while explicitly declining the requested tightness certificate.

## 7.2. An observable multiscale rule

For each knot \(x_i\) and original scale \(B\), select its containing block \(C=D_v\), using the right block at an internal partition endpoint and the last block at the final endpoint. Skip the scale if the knot lies outside its completed partition. Set

\[
h=2|D_v|,\qquad
(D_{L,1},D_{L,2},D_{R,1},D_{R,2})
=(D_{v-16},D_{v-8},D_{v+8},D_{v+16}).
\tag{7.13}
\]

Use the scale only if all five blocks exist, are interior, and satisfy the observed geometric checks (7.1). This rule uses no unknown curvature, density lower bound or tuning bandwidth. Compute the certified endpoints of Theorem 8 at each usable scale. Let \(\widetilde a_i\) be the maximum lower log endpoint and \(\widetilde b_i\) the minimum upper log endpoint over usable scales. If none is usable, set \((\widetilde a_i,\widetilde b_i)=(-\infty,+\infty)\).

These intervals contain every coordinate projection of \(\mathcal V_n\). If any nodal interval is reversed, report an empty certificate band; this detects incompatibility and is never a coverage success. Otherwise apply (2.11)–(2.12) to the new endpoints. Use lower density zero and upper density \(+\infty\) outside the grid when a finite one-sided certificate is unavailable. At any point where the extended endpoints cross, the set-valued interval is empty with positive-part width zero. On the beta-coverage event all nodal and continuous intervals contain the truth, so no crossing occurs.

**Theorem 9 (honesty, width and computational reduction).** This band has simultaneous coverage at least \(1-\alpha\) for all univariate log-concave densities. Under Theorem 1's assumptions, its compact-interior supremum width is

\[
O_P\{(\log n/n)^{2/5}\}.
\tag{7.14}
\]

This holds for exact root endpoints and outward numerical endpoints with additional log errors at most \(\rho_n=n^{-1}\). On a log-affine neighborhood the width is \(O_P(\sqrt{\log\log n/n})\). With all source knots, there are at most

\[
m(B_{\max}+1)=O(n)
\tag{7.15}
\]

scalar root problems, following sorting and \(O(\log n)\) beta-quantile calibrations. This does not count their bit cost or the full continuous envelope: direct evaluation on a requested cell may inspect \(O(m)\) supporting slopes.

*Proof.* Every scale certificate contains all original feasible nodal values. Intersecting data-dependent usable scales preserves this because all original mass constraints are simultaneously valid on the same event (2.13). Concavity proves continuous coverage. No further multiplicity allocation is needed.

For the width, choose a deterministic dyadic scale \(p_B\asymp a_n=(\log n/n)^{1/5}\). On \(\mathcal E_{n,\eta}\), block masses equal \(p_B(1+o(1))\) uniformly, since \(D_B/p_B\to0\). The completed partition covers a fixed compact buffer around \(I\) with probability tending to one. Positive density on a larger buffer ensures that all 33 blocks \(v-16,\ldots,v+16\), for every central block meeting the smaller buffer, lie in that larger buffer eventually. Their total probability is at most \(34(p_B+D_B)\), whereas exiting would cross a fixed positive-probability interval. Their total physical length is therefore \(O(p_B)\), uniformly.

Uniform continuity and positivity of \(f\) imply that their average densities are \(f(x_i)(1+o(1))\), uniformly. Dividing comparable masses by these averages gives

\[
|D_{v+j}|/|D_v|=1+o(1),\qquad |j|\le16.
\tag{7.16}
\]

Ratios in \([7/8,9/8]\) suffice for the checks. The nearest flank is at least seven intervening block lengths from an edge of \(C\), so its distance is at least \(7(7/8)|C|\gt 6|C|=3h\). The farthest endpoint is at most \(17(9/8)|C|\lt 24|C|=12h\) away. Also \(C\subset[x_i-h,x_i+h]\). Thus the rule is usable simultaneously at all buffered knots.

Here \(h\asymp p_B\). Evaluate (7.4) at the true tangent slope. Because the reference \(b(t-x_i)\) has intercept zero, translating Corollary 6 by \(\varphi(x_i)\), with outer radius \(12h\), gives

\[
\lambda(b_*)\ge\varphi(x_i)-E_n,\qquad
F(b_*)\le\varphi(x_i)+E_n,\qquad
E_n=4\varepsilon_B+72Kh^2=O(a_n^2).
\tag{7.17}
\]

Optimization improves the respective one-sided tangent bounds. We do not claim that an optimized endpoint lies on the correct side of the truth off the coverage event. Intersecting other scales keeps the lower inequality for \(\widetilde a_i\) and the upper inequality for \(\widetilde b_i\); outward numerical error adds at most \(\rho_n=o(a_n^2)\). These one-sided inequalities suffice for Section 5's continuous argument: the lower interpolation is at least \(\varphi-E_n-O(\Delta^2)\), while a chosen upper extrapolant is at most \(\varphi+E_n+O(\Delta)+O(E_n\Delta)\), where \(\Delta=O_P(\log n/n)\). A globally empty band has width zero; otherwise the same bound controls positive-part widths at crossed intervals. This proves (7.14).

On a log-affine neighborhood, select a sufficiently small fixed positive-mass scale. Density variation across its 33-block window can then be made uniformly small on a compact buffer. Mass relative errors tend to zero, so length ratios eventually belong to \([7/8,9/8]\); convergence to one is not claimed at a fixed scale. The affine defect is zero and Section 5 gives \(\varepsilon_B=O(\sqrt{\log\log n/n})\). Finally, \(q=\Theta(\log n)\), \(m=O(n/\log n)\), and \(B_{\max}+1=O(\log n)\), proving (7.15). \(\square\)

Theorem 2 applies to this new honest band, providing a matching order benchmark at the strictly curved Gaussian truth.

## 7.3. Outward arithmetic and its boundary

For rational \(z\in[0,1]\) and integer beta parameters, exact rational bisection is possible through

\[
P\{\operatorname{Beta}(r,N-r)\le z\}
=\sum_{k=r}^{N-1}\binom{N-1}{k}z^k(1-z)^{N-1-k}.
\tag{7.18}
\]

Using \(0\lt \underline c_B\le c_B\) and \(\overline d_B\ge d_B\) preserves coverage and the enclosure of the original relaxation. Refine an initially zero lower enclosure until it is positive, or skip that scale with an uninformative certificate; zero is never passed to a logarithm or denominator. Absolute quantile error at most \(n^{-3}\) is negligible in the rate proof: on its selected scale \(c_B,d_B\asymp p_B\), so the added relative error is \(O(n^{-3}/p_B)\). Since \(p_B\ge q/N=\Theta(\log n/n)\), this is at most \(O(n^{-2}/\log n)\).

Certified interval evaluation of \(W_D\), logarithms and the root bracket gives (7.7). At zero slope \(W_D(0)=|D|\); otherwise use its exponential difference formula with outward bounds and adaptive precision. No floating-point sign is treated as a certificate. At any chosen slope, a lower enclosure of \(\min_D c_D/W_D(b)\) provides a density lower bound, and an upper enclosure of

\[
\frac{\{d_C/W_C(b)\}^2}{\min_D c_D/W_D(b)}
\tag{7.19}
\]

provides a density upper bound. Rational exponential series with proved tail majorants and convergent logarithm series supply such enclosures.

The reference implementation accepts exact rational knots and certifies those supplied values. It is not a statistical justification for silently rounding continuous observations; interval-valued observation uncertainty would require additional enclosure logic. The mathematical real-sample theorem and the executable rational-input certificate are distinct statements. The reference implementation prioritizes auditability. Naive evaluation of (7.18) is not claimed to be fast for large \(n\); the \(O(n)\) count is only for the number of scalar problems. The code documentation and results distinguish its supported local solver, calibration and stencil functions from full-band rendering or performance benchmarks. If a stopping limit is reached before the requested error is certified, it is reported explicitly: (7.12) can retain validity, but an unmet tolerance cannot establish the numerical-rate claim.

Two flanking blocks per side matter for this relaxation because one can straddle the reference slope. For an ideal set of genuine densities, averaging actual interval masses already supplies a high point from one block per side. The distinctive computational claim is therefore the certified reduction for the larger separate-\(U/V\) relaxation together with its optimal rate, not bisection alone.


# 8. Honest bands from bin counts

In this section the observation is only the bin index of each sample. The bins are half-open intervals of common width \(h\gt 0\) with a known common origin. Take a nondegenerate compact interval \(I\) in the interior of a fixed bounded measurement interval \(J\). Write \(\mathcal W_{n,h}(I)\) for the positive-part supremum width as in (1.1), with width zero on an empty band.

**Theorem 10 (optimal bin resolution and affine adaptation).** For each \(n\ge1\), \(h\gt 0\) and fixed \(0\lt \alpha\lt 1\), there is a band based only on bin counts with simultaneous coverage at least \(1-\alpha\) on \(I\) for every univariate log-concave density. If \(h=h_n\to0\) and the true log density is \(C^2\) on a neighborhood of \(I\) in the interior of its support, then

\[
\mathcal W_{n,h}(I)=O_P\!\left( (\log n/n)^{2/5}\vee h^2\right).
\tag{8.1}
\]

The uniform upper-rate assumptions may be taken as in (1.3) on compact buffers within \(J\). If the true log density is affine on a neighborhood of \(I\), the same band has width \(O_P(\sqrt{\log n/n})\) for every such sequence \(h_n\). Conversely, for \(0\lt \alpha\lt 1/2\) and \(h=h_n\to0\), any measurable band based on bin counts and honest over (1.4) has, at the same fixed Gaussian \(f_0\) as in Theorem 2,

\[
\liminf_{n\to\infty} P_{f_0}^n\!\left\{
\mathcal W_{n,h}(I)\ge c_I\big((\log n/n)^{2/5}\vee h^2\big)
\right\}\ge1-2\alpha
\tag{8.2}
\]

for a positive constant \(c_I\). The lower bound permits asymptotic uniform honesty. In the curved class, the order from exact observations is therefore retained for \(h=O((\log n/n)^{1/5})\).

## 8.1. The feasible band and simultaneous mass comparisons

Let \(H_0=h\max\{1,\lceil1/(nh)\rceil\}\). For each \(H=2^jH_0\), \(j\ge0\), \(H\le |J|\), take all whole half-open bins of width \(H\) aligned to the known origin and contained in \(J\). Each is a union of observed bins. Write \(M\) for the number of these intervals. Since \(H_0\ge1/n\), summing the number \(\le |J|/(2^jH_0)\) per layer gives \(M\le 2|J|n\). If \(M=0\), use no constraints. Otherwise set \(t=\log(2Mn/\alpha)\). For each coarse bin, let \(\widehat p\) be its observed sample frequency. A candidate density passes when every coarse bin's mass \(p\) satisfies

\[
 |\widehat p-p|\le \sqrt{2pt/n}+2t/(3n).
\tag{8.3}
\]

The endpoints at each point are the infimum and supremum over passing log-concave densities, using their upper semicontinuous versions. An empty feasible set reports the reversed pair \([1,0]\) and width zero. For fixed \(n,h,J\) all endpoints and simultaneous events are measurable: the finite count vector takes finitely many values and each value determines a fixed band. The definition uses finite data and inequalities. Computing the extrema over all log-concave densities is a separate optimization problem.

Bernstein's inequality for the binomial count and the union bound show that the true density passes with probability at least \(1-\alpha/n\). On that same event, write \(p\) for a true mass and \(q\) for any passing mass in the same bin. With \(a=t/n\) and \(u=|p-q|\), the two instances of (8.3), \(q\le p+u\), and subadditivity of the square root give

\[
 u\le2\sqrt{2pa}+\sqrt{2au}+4a/3
 \le 2\sqrt{2pa}+u/2+7a/3.
\]

It follows that \(u\le4\sqrt{2pa}+14a/3\). In a region where the true density is bounded above and bounded away from zero, each length-\(H\) bin has \(p\asymp H\). When \(nH/t\) is sufficiently large, all these masses are strictly positive, \(q/p\in[1/2,3/2]\), and

\[
 |\log(q/p)|\le C\sqrt{t/(nH)}.
\tag{8.4}
\]

## 8.2. A local affine bound and the upper rates

Fix \(x\in I\) and a scale \(H\) with \(x\) in coarse bin \(i\). Require bins \(i-5,\ldots,i+3\) to lie wholly in a buffered region inside \(J\) where the true density has positive finite bounds. For any passing candidate \(g\), its positive masses in the outside bins \(i-5\) and \(i+3\) place the three bins \(i-4,i-2,i+2\) in the interior of its support. On those bins \(g/f\) is continuous and the weighted mean with weight \(f\) is the ratio of the bin masses. In the closures of these three bins choose points \(y_1,y_2,y_3\) realizing these ratios. Each falls in \([x-5H,x+3H]\); \(y_1\lt y_2\lt x\lt y_3\), \(y_2-y_1\ge H\), and \(x-y_2\le3H\).

Let \(L\) be affine and suppose \(|\log f-L|\le D\) on \([x-5H,x+3H]\). By (8.4), all three \(|\log g(y_j)-L(y_j)|\) are at most \(E=D+C\sqrt{t/(nH)}\). The chord between \(y_2,y_3\) bounds \(\log g(x)\) below by \(L(x)-E\). The secant through \(y_1,y_2\) extended to \(x\) bounds it above by \(L(x)+7E\), since the absolute sum of the affine coefficients is \(1+2(x-y_2)/(y_2-y_1)\le7\). Thus all feasible values at \(x\) have log width at most \(8E\). The bound holds for every allowed scale and line, which are choices in the proof.

For the \(C^2\) claim take the true tangent at \(x\) and use the curvature bound to get \(D\le C'H^2\). Choose the first scale \(H\ge(\log n/n)^{1/5}\), taking \(H=H_0\) if it already exceeds the threshold. Since \(H_0\le h+1/n\), the selected scale satisfies \(H\asymp h\vee(\log n/n)^{1/5}\). For sufficiently large \(n\) it fits the local buffer simultaneously for all \(x\), and since \(t=O(\log n)\), (8.4) applies. Exponentiating the bounds costs only a fixed factor because the true density is bounded on the buffer and \(E\to0\). This proves (8.1).

In an affine region, choose a fixed positive \(H_*\) small enough that every \(H\in[H_*,2H_*]\) fits each buffer. Since \(H_0\to0\), such a coarse scale exists for all sufficiently large \(n\). Here \(D=0\), hence the rate is \(\sqrt{\log n/n}\), even if the fine bins are larger than \((\log n/n)^{1/5}\). The same feasibility and honesty conditions apply.

## 8.3. Bin indistinguishability and the lower rate

Choose a whole bin of width \(h\) contained in a fixed nondegenerate compact interval inside \(I\), with center \(x_h\). Such a bin exists for all sufficiently small \(h\), with no requirement on the relative grid offset. Use (6.1) to set \(f_1(x)=f_0(x)+A h^2\zeta((x-x_h)/h)\). Choose \(A\gt 0\) uniformly small using the positive lower bound for \(f_0\) on this compact interval as in (6.4)–(6.6). Then \(f_1\) is a density in (1.4). All bin probabilities match exactly: the perturbation is supported in the chosen bin and integrates to zero there. The two models therefore give the same observations at every sample size. The value at the center differs by \(A h^2\), so the intersection of the two coverage events forces \(\mathcal W_{n,h}(I)\ge A h^2\), with probability at least \(1-2\alpha\) under finite-sample honesty and with the same liminf under uniform asymptotic honesty.

Any binned procedure is also an exact-sample procedure after deterministically binning its inputs. Theorem 2 therefore forces the order \((\log n/n)^{2/5}\) at the same \(f_0\). Choose the smaller of the two constants. On indices where the bin term dominates, apply the bin indistinguishability bound. On the other indices, apply Theorem 2. This gives (8.2) on the entire sequence.

A check for the secant factor in §8.2 sets \(H=1,i=0\) and uses the closed ranges \(x\in[0,1],y_1\in[-4,-3],y_2\in[-2,-1]\). On the step-\(1/8\) grid the largest sum of absolute coefficients is 7 at \((1,-3,-2)\), in agreement with the analytic estimate.

# 9. Verification and computational scope

The exact-data proof includes the finite-grid affine comparison, beta-spacing calibration and continuous extension, and the honest-band lower bound. The binned proof uses a different observation channel and a finite family of observable constraints. Its feasible density optimization is defined by pointwise infima and suprema, with no implementation guarantee.

The standard-library rational bump certificate verifies the identities, safe derivative bounds and normalization used in both lower bounds. The exact-rational scalar code supplies outward arithmetic for the original random-grid relaxation at rational knots. Its use of rational arithmetic certifies supplied inputs, whereas Section 8 models statistical uncertainty from losing the precise observations. The exact-source penalty convex–concave routine produces critical points; its output requires a global bounding certificate to inherit the theorem.

# 10. Literature boundary

[WASB] proves finite-sample coverage and near-parametric adaptation on log-affine pieces, and explicitly proposes the smooth-width question. Its Appendix 7.2 supplies the closest proof mechanism. General multiscale shape-constrained confidence bands, including Dümbgen [D03], provide important methodological predecessors; they do not, by themselves, analyze the particular random-grid outer relaxation (2.5)–(2.9). Lewis and coauthors [LFRXS] study score estimation and score confidence bands under shape constraints; the target and confidence construction differ from the density band analyzed here.

The censored-data method of Dümbgen, Rufibach and Schuhmacher [DRS] includes fixed bins in its observation model, characterizes log-concave maximum-likelihood estimators and studies their consistency. Section 8 instead bounds simultaneous confidence widths by inverting observable multiscale bin-mass constraints and proves the exact sample-versus-bin resolution transition at a common Gaussian truth. Its proof attributes the mass concentration and secant geometry to standard Bernstein and concavity arguments. The literature comparison includes the original authors' 2026 JSM abstract, whose scope is the log-affine result. The binned result treats deterministic, equal-width bins and the exact-sample scalar implementation treats rational knots; these are distinct procedures.

## References

- **[WASB]** G. Walther, A. Ali, X. Shen and S. Boyd. *Confidence Bands for a Log-Concave Density*. Journal of Computational and Graphical Statistics 31(4), 1426–1438 (2022). DOI: [10.1080/10618600.2022.2076688](https://doi.org/10.1080/10618600.2022.2076688). [Author-hosted final PDF](https://web.stanford.edu/~boyd/papers/pdf/conf_bands_log_concave.pdf). [arXiv:2011.03668v3, including proof appendix](https://arxiv.org/abs/2011.03668v3).
- **[D03]** L. Dümbgen. *Optimal confidence bands for shape-restricted curves*. Bernoulli 9(3), 423–449 (2003). DOI: [10.3150/bj/1065444812](https://doi.org/10.3150/bj/1065444812). [Corrected reprint, arXiv:1312.6466](https://arxiv.org/abs/1312.6466).
- **[LFRXS]** R. M. Lewis, O. Y. Feng, H. W. J. Reeve, M. Xu and R. J. Samworth. *Learning the score under shape constraints*. [arXiv:2512.14624v1](https://arxiv.org/abs/2512.14624v1), 2025. The checked score-band construction is in Section 3.1.
- **[JSM26]** G. Walther. *Finite sample confidence bands for a log-concave density*. JSM 2026, 3 August 2026. [Official abstract](https://ww2.amstat.org/meetings/jsm/2026/onlineprogram/abstract.cfm?sid=5395&tid=5396).
- **[DRS]** L. Dümbgen, K. Rufibach and D. Schuhmacher. *Maximum-Likelihood Estimation of a Log-Concave Density Based on Censored Data*. The model includes binned observations in §1, MLE existence is Theorem 2.1, and §5 addresses consistency. [arXiv:1311.6403v3](https://arxiv.org/abs/1311.6403).


# 11. Observable mass certificates in arbitrary dimension

We now construct a different confidence procedure for densities on
\(\mathbb R^d\), where \(d\) is any fixed positive integer. It does not compute
the extrema of the original univariate separate-\(U/V\) relaxation. Sections
1--8, including that precise original problem and its proved results, remain
part of the present work.

Probability-to-density localization by concavity is established methodology.
In particular, Schuhmacher, Hüsler and Dümbgen [SHD11, Lemma 4.1] bound a
log-concave density throughout a simplex using its mass and the masses of
reflected simplices. The result below supplies a different, translation-based
certificate. Its additional property is an explicitly removable affine tilt:
one slope simultaneously optimizes both endpoints at every point of the
central box. This property will make local flat directions usable without
knowing either their orientation or the true slope.

## 11.1. A fixed robust simplex

Put \(K=[-1,1]^d\), \(L=4(2d+1)\), and
\[
 v_0=-L{\bf1},\qquad v_i=L e_i\quad(1\le i\le d),\qquad
 V=\operatorname{conv}\{v_0,\ldots,v_d\}.
 \tag{M1}
\]
Then \(\sum_{i=0}^d v_i=0\) and \(4K\subset V\). To check the containment
directly, for \(w\in4K\) use the barycentric coordinates
\[
 \lambda_0={1-L^{-1}\sum_jw_j\over d+1},\qquad
 \lambda_i=w_i/L+\lambda_0.
 \tag{M2}
\]
They sum to one and represent \(w\). Their lower bounds are positive:
\(\lambda_0\ge(1-4d/L)/(d+1)\) and
\(\lambda_i\ge\{1-4(2d-1)/L\}/(d+1)\).

Fix an invertible real \(d\)-by-\(d\) matrix \(A\) and a center \(z\).
The central and outer boxes are
\[
 C=z+AK,\qquad B_i=z+A(v_i+K),\quad 0\le i\le d.
 \tag{M3}
\]
Closed or half-open boundary conventions make no probabilistic difference
for densities. Set
\[
 J(t)=\int_K e^{t^\top u}\,du
     =\prod_{j=1}^d{2\sinh(t_j)\over t_j},
 \tag{M4}
\]
where the factor at \(t_j=0\) is two.

**Theorem M1 (a simultaneous optimized mass certificate).**
Suppose \(g\) is a log-concave Lebesgue density,
\[
 P_g(B_i)\ge c_i\gt 0,\qquad P_g(C)\le d_0,\qquad d_0\gt 0.
 \tag{M5}
\]
Define
\[
 \kappa={1\over d+1}\sum_{i=0}^d\log c_i,\quad
 t_i^*={\log c_i-\kappa\over L}\ (1\le i\le d),\quad
 b^*=A^{-\top}t^*,\quad W^*=|\det A|J(t^*).
 \tag{M6}
\]
For every \(x\in C\), simultaneously,
\[
 \boxed{\quad
 {e^{\kappa+b^{*\top}(x-z)}\over W^*}
 \ \le g(x)\le\
 {d_0^2e^{-\kappa+b^{*\top}(x-z)}\over W^*}.
 \quad}
 \tag{M7}
\]
Among the affine-tilt certificates defined below, \(b^*\) is the unique
maximizer of each lower log endpoint and the unique minimizer of each upper
log endpoint, for every \(x\in C\). This is optimization of the displayed
certificate family; it is not an assertion that (M7) equals the extrema over
all normalized log-concave densities satisfying (M5).

*Proof.* It suffices first to work in the coordinates \(y=A^{-1}(x-z)\).
For an arbitrary slope \(b\), put \(t=A^\top b\),
\[
 W(b)=|\det A|J(t),\qquad
 m(b)=\min_{0\le i\le d}\{\log c_i-t^\top v_i\}.
\]
In each \(B_i\), integration against \(e^{b^\top(u-z)}\) gives, for every
\(\varepsilon\gt 0\), a point \(y_i\in v_i+K\) where
\[
 \log g(z+Ay_i)-b^\top Ay_i
 \ge m(b)-\log W(b)-\varepsilon=:\lambda_\varepsilon.
 \tag{M8}
\]
The selected points have positive density. They may depend on \(g\) and \(b\).
For any vector \(q\),
\[
 \max_i q^\top y_i
 \ge \max_i q^\top v_i-\|q\|_1
 \ge3\|q\|_1 .
\]
The support-function characterization of inclusion of compact convex sets
therefore gives \(3K\subset\operatorname{conv}\{y_i\}\).
The concave function
\(u(y)=\log g(z+Ay)-b^\top Ay\) is at least
\(\lambda_\varepsilon\) throughout this convex hull.
For \(s,y\in K\), \(2y-s\in3K\). Concavity at
\(y=\tfrac12s+\tfrac12(2y-s)\) yields
\[
 u(y)\ge\tfrac12u(s)+\tfrac12\lambda_\varepsilon.
\]
Integrating on the central box and using (M5) gives
\[
 \lambda_\varepsilon\le u(s)
 \le 2\log\{d_0/W(b)\}-\lambda_\varepsilon.
\]
Let \(\varepsilon\downarrow0\). Thus the lower and upper log certificates
at \(x=z+As\) are
\[
 l_b(x)=b^\top(x-z)+m(b)-\log W(b),\qquad
 u_b(x)=b^\top(x-z)+2\log d_0-m(b)-\log W(b).
 \tag{M9}
\]
Positive outer masses ensure that the whole central box lies in the interior
of the positive support, so these inequalities are meaningful throughout it.

Formula (M6) implies
\(\log c_i-t^{*\top}v_i=\kappa\) for every \(i\), including \(i=0\).
Consequently for \(q=A^\top(b-b^*)\),
\[
 m(b)=\kappa-h_V(q),\qquad h_V(q)=\max_iq^\top v_i\ge4\|q\|_1.
 \tag{M10}
\]
Because \(u\in K\) in the integral defining \(J\),
\[
 |\log J(t^*+q)-\log J(t^*)|\le\|q\|_1.
 \tag{M11}
\]
For every \(s\in K\), (M9)--(M11) therefore give
\[
 l_{b^*}(x)-l_b(x)\ge2\|q\|_1,\qquad
 u_b(x)-u_{b^*}(x)\ge2\|q\|_1.
 \tag{M12}
\]
Invertibility of \(A\) makes both inequalities strict for \(b\ne b^*\).
Substituting \(b^*\) proves (M7) and the simultaneous optimality. \(\square\)

The geometry and the constants of this certificate are explicit, but no
claim of globally sharp numerical constants is made. When the true density
is log-affine on the union of the boxes, and the masses are known exactly,
\(d_0=P_g(C)=(\prod_iP_g(B_i))^{1/(d+1)}\). In that case (M7) collapses
to the true density throughout \(C\). Thus the affine nuisance produces
no residual deterministic width.

## 11.2. A deterministic affine-defect inequality

For the union \(S=C\cup\bigcup_iB_i\), suppose an affine function
\(a(y)=a_0+b^\top(y-z)\) satisfies
\[
 \sup_{y\in S}|\log f(y)-a(y)|\le D.
 \tag{M13}
\]
Suppose also, for \(0\le\epsilon\le1/2\),
\[
 c_i\ge(1-\epsilon)P_f(B_i),\qquad
 d_0\le(1+\epsilon)P_f(C).
 \tag{M14}
\]
No containment of the true mass in these numerical bounds is needed for
the following width calculation. Evaluate (M9) at the slope of \(a\).
Its lower endpoint is at least
\(a(x)-D+\log(1-\epsilon)\), and its upper endpoint is at most
\(a(x)+3D+2\log(1+\epsilon)-\log(1-\epsilon)\).
Optimality in Theorem M1 then gives
\[
 u_{b^*}(x)-l_{b^*}(x)
 \le4D+2\log{1+\epsilon\over1-\epsilon}
 \le4D+8\epsilon,\qquad x\in C.
 \tag{M15}
\]
If an upper endpoint is below a lower endpoint the positive-part width is
zero. When \(D+\epsilon\) is small and \(f\) is bounded above on \(S\),
exponentiation bounds the density width by \(C_f(D+\epsilon)\).
This is the local oracle used below. It permits any affine comparison
function, selected only in the proof, and makes no smoothness assumption
on the other log-concave densities covered by the certificate.

# 12. One explicit honest procedure for every fixed dimension

Fix a known box \(\Omega=[-R,R]^d\), with integer \(R\ge1\), and
a target compact set \(I\subset\operatorname{int}\Omega\). Width results
assume a positive buffer around \(I\); honesty does not. Observations are
iid exact samples \(X_1,\ldots,X_n\). A band is honest when it contains
the upper semicontinuous density at every target point with probability
at least \(1-\alpha\), for every log-concave Lebesgue density on
\(\mathbb R^d\).

## 12.1. Finite template libraries with fixed error spending

For each integer \(\ell\ge0\), form the following finite deterministic
library \(\mathcal T_\ell\):

- centers \(z\in2^{-\ell}\mathbb Z^d\cap\Omega\);
- matrices \(Q\) with entries in \(2^{-\ell}\mathbb Z\cap[-1,1]\) and
  singular values in \([1/2,2]\);
- side scales \(h_j\in\{1,2^{-1},\ldots,2^{-\ell}\}\) and
  \(A=Q\operatorname{diag}(h_1,\ldots,h_d)\);
- only templates whose central and outer boxes (M3) lie in \(\Omega\).

Duplicate templates may be retained. Write \(N_\ell=|\mathcal T_\ell|\).
For fixed \(d,R\),
\[
 N_\ell\le C_{d,R}\,2^{\ell(d^2+d)}(\ell+1)^d.
 \tag{M16}
\]
Use levels \(0\le\ell\le\ell_n=\lceil\log_2(n+1)\rceil\). For each
of the \(d+2\) box probabilities of each template at level \(\ell\), use
\[
 t_\ell=\log{2(d+2)\max(1,N_\ell)(\ell+1)(\ell+2)\over\alpha}.
 \tag{M17}
\]
For an empirical box frequency \(\widehat p\), let \(c(\widehat p,t)\)
and \(d(\widehat p,t)\) be the smallest and largest \(p\in[0,1]\) satisfying
\[
 |\widehat p-p|\le\sqrt{2pt/n}+{2t\over3n}.
 \tag{M18}
\]
These endpoints are explicit. With \(a=\sqrt{2t/n}\), \(b=2t/(3n)\),
\[
 c=\left({\sqrt{a^2+4(\widehat p-b)_+}-a\over2}\right)^2,\quad
 d=\min\left\{1,\left({a+\sqrt{a^2+4(\widehat p+b)}\over2}\right)^2\right\}.
 \tag{M19}
\]
If all \(d+1\) outer lower bounds are positive, use (M7) on the central
box; otherwise that template supplies \([0,+\infty]\).
At a point take the maximum of all applicable lower bounds and the
minimum of all applicable upper bounds, with defaults \(0,+\infty\).
Intersected endpoints may be reversed, in which case the local band is
empty and its positive-part width is zero. This does not count as coverage.

**Theorem M2 (finite-sample honesty and constructive evaluation).**
The preceding finite procedure has simultaneous coverage at least
\(1-\alpha\) on \(\mathbb R^d\), using the uninformative defaults where
no template applies, for every log-concave density. It requires no
unknown smoothness, curvature rank, orientation, or slope.
Each informative template is evaluated by its \(d+2\) empirical counts,
the explicit mass endpoints (M19), a matrix inverse, and (M4),(M6),(M7).
There is no density optimization in its definition.

*Proof.* Bernstein's inequality gives failure probability at most
\(2e^{-t_\ell}\) for each true mass in (M18). The union bound, including
all levels if desired, gives total failure at most
\[
 \sum_{\ell=0}^\infty
 { \alpha\over(\ell+1)(\ell+2)}=\alpha.
\]
On the common event, Theorem M1 applies to every informative template.
Their finite intersection still contains the true density at every point.
All operations and sets are measurable: template membership is Borel,
the count vector takes finitely many values, and each vector specifies
finitely many continuous exponential-affine pieces on fixed boxes.
The finite library can be enumerated without unknown parameters, and
(M16) proves polynomial size for fixed \(d\). \(\square\)

The exponent of this polynomial grows quadratically with \(d\).
Enumeration is a constructive existence result, not a practical large-data
or high-dimensional implementation claim. A predeclared smaller library
retains honesty but inherits only the approximation capabilities it
actually contains. Finite-precision implementations must round mass
endpoints and all subsequent computations outward; unrounded floating
point diagnostics do not constitute numerical coverage certification.

## 12.2. Concentration and the local oracle

Let \(p\) be a true box mass and \(p'\) a mass satisfying (M18).
If the empirical frequency is also within the Bernstein bound at the
true \(p\), the elementary calculation in Section 8.1 gives
\[
 |p'-p|\le4\sqrt{2pt/n}+{14t\over3n}.
 \tag{M20}
\]
For a probability-\(1-\eta\) width analysis, apply Bernstein simultaneously
to the finite boxes needed at a selected level, replacing \(t\) on the
true side by
\(s_\ell=\log\{2(d+2)\max(1,N_\ell)/\eta\}\).
The same proof bounds (M20) by a fixed constant times
\(\sqrt{p(t_\ell+s_\ell)/n}+(t_\ell+s_\ell)/n\).
Hence, when the minimum true mass \(p_{\min}\) satisfies
\(np_{\min}\gg t_\ell+s_\ell\), (M14) holds with
\[
 \epsilon\le C\left\{
 \sqrt{{t_\ell+s_\ell\over np_{\min}}}
 +{t_\ell+s_\ell\over np_{\min}}\right\}.
 \tag{M21}
\]
Combining (M15) and (M21) is a width oracle for every selected template.
It is valid without choosing the template from the data: the actual
band already intersects the entire library. A proof may choose a
different useful template at each target point.

# 13. Unknown rotated curvature dimension and affine adaptation

The dimension in the next theorem is a genuine local structural dimension,
not the rank of one Hessian matrix at one point.

**Theorem M3 (one band adapts to an unknown rotated flat subspace).**
Let \(I\) be compact with positive distance from the boundary of an open
neighborhood \(J\subset\Omega\). Suppose \(f\) is positive on \(J\),
its log density is \(C^2\) there, and on a fixed larger compact buffer
one has \(0\lt m\le f\le M\), \(\|\nabla\log f\|\le G\).
Suppose on \(J\)
\[
 \log f(x)=a+b^\top x+\psi(U^\top x),
 \quad U^\top U=I_r,\quad
 \|\nabla^2\psi\|_{\mathrm{op}}\le K,
 \tag{M22}
\]
for some \(r\in\{1,\ldots,d\}\), an unknown \(d\)-by-\(r\) matrix \(U\),
and unknown \(a,b,\psi\). The same procedure of Theorem M2, which uses
none of these quantities, satisfies
\[
 \mathcal W_n(I)=
 O_P\!\left\{(\log n/n)^{2/(r+4)}\right\}.
 \tag{M23}
\]
Constants are uniform when the displayed local bounds and buffer margins
are fixed. If \(\log f\) is affine on \(J\), the same band satisfies the
stronger parametric bound
\[
 \mathcal W_n(I)=O_P(n^{-1/2}).
 \tag{M24}
\]
Taking \(r=d\) covers any local \(C^2\) log density with bounded Hessian.
The conclusions concern fixed interior sets, not the global loss or
the boundary of the density's support.

*Proof of (M23).* Complete \(U\) to an orthogonal matrix \(O\).
At level \(\ell_n\), choose \(Q_n\) by rounding each entry of \(O\)
to the nearest allowed grid entry. Its operator error is at most
\(d2^{-\ell_n}\), so its singular values lie in \([1/2,2]\) for large
\(n\), and it is in the library. Take the first \(r\) side scales
within a factor two of
\[
 h=(\log n/n)^{1/(r+4)},
 \tag{M25}
\]
and the other \(d-r\) side scales equal to a fixed small dyadic
\(h_0\gt 0\). Choose \(h_0\) using only the buffer margin in this proof,
small enough that all boxes of every selected template fit in \(J\).
For each \(x\in I\), choose a nearest level-\(\ell_n\) grid center
\(z\). Since its distance from \(x\) is \(O(n^{-1})\) and the smallest
side scale is comparable to \(h\), \(x\in z+A_nK\) for large \(n\).

On the union of this template's boxes,
\[
 \|U^\top(y-x)\|\le C_{d,L}(h+h_0/n+n^{-1})\le C h.
 \tag{M26}
\]
Taylor's theorem for \(\psi\) therefore bounds the absolute defect
from the tangent to \(\log f\) at \(x\) by \(D\le CKh^2\).
The affine part \(a+b^\top x\) cancels exactly; no estimation of \(b\)
is used in this bound. The determinant and the density bounds yield
\[
 p_{\min}\asymp |\det A_n|
 \asymp h^r h_0^{d-r}.
 \tag{M27}
\]
At the selected level, \(t_{\ell_n}+s_{\ell_n}=O(\log n)\).
Equation (M21) gives
\(\epsilon=O\{\sqrt{\log n/(nh^r)}\}=O(h^2)\).
The oracle (M15) holds simultaneously for all target points, because
the concentration event covers all boxes at that level.
Exponentiating on the uniformly bounded buffer proves (M23).

*Proof of (M24).* Use \(Q=I_d\), a fixed sufficiently small dyadic
side scale in every direction, and a fixed fine dyadic center grid.
A finite collection of templates at one fixed level covers \(I\),
with all outer boxes in \(J\). Their true masses are bounded below
by a positive constant. Their calibration constants \(t_\ell\)
are fixed independently of \(n\), because (M17) spends error over
the countable library rather than dividing the whole error equally
over the growing active library. For this fixed finite collection,
the empirical errors and the endpoint errors in (M19) are
\(O_P(n^{-1/2})\). Here \(D=0\) exactly in (M13).
Equations (M15),(M21), or their fixed-family binomial versions,
give (M24) uniformly on \(I\). Other templates only narrow the
intersection. \(\square\)

**Corollary M4 (approximate rotated structure).**
If the right-hand side of (M22) approximates \(\log f\) uniformly on
the fixed buffer within \(\delta\), with the same bounds for \(\psi\),
the proof gives
\[
 \mathcal W_n(I)=
 O_P\!\left\{\delta+(\log n/n)^{2/(r+4)}\right\}.
 \tag{M28}
\]
This is meaningful for triangular families with \(\delta=\delta_n\to0\)
and uniform local constants. A fixed positive \(\delta\) yields only
a corresponding nonvanishing bound. The approximation is used in
the proof, not as an input or an assumption needed for coverage.

The theorem differs from adaptation to a coordinate subset.
For example, inside the positive support let
\[
 f_v(x)=c\exp\{-(v^\top x)^2\}
 {\bf1}_{\{U_\perp^\top x\in[-2,2]^{d-1}\}},
 \tag{M29}
\]
where \(v\) is a unit vector with every coordinate nonzero and
\([v,U_\perp]\) is orthogonal. This is a normalized log-concave
Lebesgue density and has one curved direction on every interior
buffer. In the given coordinates, the Hessian of its log density is
\(-2vv^\top\);
it cannot have an affine-plus-function-of-a-proper-coordinate-subset
representation, since every diagonal Hessian entry is nonzero.
Theorem M3 nevertheless gives the one-dimensional curvature rate.
This is a strict inclusion of model scopes. It is not a lower
bound for every possible coordinate-based algorithm or a claim
about the performance of the white-noise bands of [DMS26] under a
different experiment.

A pointwise rank condition would be insufficient: the Hessian of
\(-\sum_jx_j^4\) vanishes at the origin, but this function is not
affine on any neighborhood. We do not replace (M22) by that weaker
condition, estimate the true rank, or claim dimension-free constants.

# 14. Matching information bounds at fixed structured truths

Put \(g_r(u)=\pi^{-r/2}e^{-\|u\|^2}\) and, for \(1\le r\le d\),
\[
 f_{0,r}(u,w)=g_r(u)\,4^{-(d-r)}
 {\bf1}_{[-2,2]^{d-r}}(w),\qquad I=[-1,1]^d.
 \tag{M30}
\]
For \(r=d\) omit the second factor. Let \(\mathcal F_r\) contain all
such product densities with \(g_r\) replaced by any positive \(C^2\)
density \(g\) on \(\mathbb R^r\) satisfying
\[
 -\tfrac52 I_r\preceq\nabla^2\log g\preceq-\tfrac32 I_r.
 \tag{M31}
\]
This is a fixed subclass of the full log-concave model.

**Theorem M5 (fixed-truth simultaneous-band lower bounds).**
For \(0\lt \alpha\lt 1/2\), every sequence of bands honest over the full
log-concave model, or merely over \(\mathcal F_r\), satisfies
\[
 \liminf_{n\to\infty}P_{f_{0,r}}^n
 \left\{\mathcal W_n(I)\ge
 c_{d,r}(\log n/n)^{2/(r+4)}\right\}\ge1-2\alpha
 \quad(1\le r\le d).
 \tag{M32}
\]
Uniform asymptotic honesty gives the same conclusion.
For the uniform density \(f_{0,0}=4^{-d}{\bf1}_{[-2,2]^d}\), for
every \(\eta\gt 0\) there is \(c_{d,\alpha,\eta}\gt 0\) such that every
band honest over all log-concave densities satisfies
\[
 \liminf_{n\to\infty}P_{f_{0,0}}^n
 \{\mathcal W_n(I)\ge c_{d,\alpha,\eta}n^{-1/2}\}
 \ge1-2\alpha-\eta.
 \tag{M33}
\]
Thus (M23) has its exact logarithmic order at these fixed rank-\(r\)
truths for \(r\ge1\), and (M24) is parametric-order optimal.

*Proof for \(r\ge1\).* Use the \(C^2\) zero-mass bump
\(\zeta\) in (6.1), and put
\(Z_r(u)=\prod_{j=1}^r\zeta(u_j)\).
It is supported on \([-\tfrac12,\tfrac12]^r\), has integral zero,
equals one at the origin, and its value and derivatives through
order two match zero on the boundary. Pack \(M\asymp h^{-r}\)
disjoint translates of \(h[-\tfrac12,\tfrac12]^r\) inside
\([-\tfrac12,\tfrac12]^r\), with centers \(a_j\). Define
\[
 g_j(u)=g_r(u)+A_0h^2 Z_r((u-a_j)/h).
 \tag{M34}
\]
There is a fixed \(A_0\gt 0\), independent of \(h\le h_0\) and the
center, such that all these are positive normalized densities
satisfying (M31). Here are the analytic details. On the common
compact buffer \(g_r\) has a positive minimum and its reciprocal
has bounded derivatives through order two. Writing
\(v_j=(g_j-g_r)/g_r\), the product and quotient rules give
\[
 \|v_j\|_\infty\le C A_0h^2,\quad
 \|\nabla v_j\|_\infty\le C A_0h,\quad
 \|\nabla^2v_j\|_{\mathrm{op},\infty}\le C A_0.
\]
Choose \(A_0\) so that \(\|v_j\|\le1/2\) and
\[
 \left\|{\nabla^2v_j\over1+v_j}
       -{\nabla v_j\nabla v_j^\top\over(1+v_j)^2}\right\|_{\mathrm{op}}
 \le1/2.
\]
The logarithmic Hessian differs from \(-2I_r\) by the displayed
matrix. Boundary matching and zero mass establish the other claims.
This proves the membership in one fixed class, rather than a
sample-size-dependent smoothness class.

The alternatives \(f_j=g_j\otimes\operatorname{Unif}([-2,2]^{d-r})\)
have exactly the same likelihood calculations as the \(r\)-dimensional
active marginals. Disjointness and zero mass give
\[
 \int {g_jg_k\over g_r}=1\ (j\ne k),\qquad
 \int{(g_j-g_r)^2\over g_r}\le C A_0^2h^{r+4}.
\]
For the sample-level mixture \(Q_n=M^{-1}\sum_jP_{f_j}^{\otimes n}\),
\[
 \chi^2(Q_n,P_{f_{0,r}}^{\otimes n})
 \le{\exp(C A_0^2nh^{r+4})-1\over M}.
 \tag{M35}
\]
Choose \(h=(\gamma\log n/n)^{1/(r+4)}\) with
\(C A_0^2\gamma\lt r/(r+4)\). Then (M35) tends to zero.
The event that the band covers at least one alternative has mixture
probability at least \(1-\alpha\), hence null probability at least
\(1-\alpha-o(1)\). Intersect it with null coverage. At the center
of whichever alternative is covered, at flat coordinate zero, the
density separation is \(4^{-(d-r)}A_0h^2\). This proves (M32).
Empty or locally reversed bands belong to none of the relevant
coverage intersections.

*Proof for \(r=0\).* On the same cube consider the log-affine
exponential-tilt family \(f_\theta(x)\propto e^{\theta x_1}\).
Its normalizing integral is smooth near zero, the derivative of
the density at \(x=(1,0,\ldots,0)\) at zero is \(4^{-d}\), and
the one-observation KL divergence from \(f_0\) is at most
\(C\theta^2\). For \(\theta=c/\sqrt n\), Pinsker's inequality
bounds the total variation of the two \(n\)-sample experiments
by \(C'c\). Choose \(c\gt 0\) so that this is at most \(\eta\).
Null and alternative coverage then force width at least
\(c'c/\sqrt n\) with probability at least \(1-2\alpha-\eta\).
The derivative and KL bounds hold uniformly for small \(\theta\);
therefore the assertion holds for all sufficiently large \(n\).
\(\square\)

# 15. Multivariate bins and precision-allocation experiments

## 15.1. Isotropic binning

Suppose only the axis-aligned cubic cell of side \(h\gt 0\), with a
known origin, containing each observation is available. The result
here is for fixed dimension and isotropic bins. Arbitrary rotated
flat-subspace adaptation from these cell codes is not asserted.

**Theorem M6 (a constructive multivariate bin-count band).**
For every \(n,h\), there is an explicitly evaluated band based only
on the cell codes, honest over every \(d\)-dimensional log-concave
density. On a fixed compact interior set, under uniformly bounded
local \(C^2\) log-density derivatives and positive finite density
bounds, for \(h=h_n\to0\),
\[
 \mathcal W_{n,h}(I)=
 O_P\left\{(\log n/n)^{2/(d+4)}\vee h^2\right\}.
 \tag{M36}
\]
For the lower assertion, assume in addition that the target set
\(I\) contains a nondegenerate closed cube. At the fixed
\(d\)-dimensional Gaussian the same order is then necessary
for every honest band, with limiting probability at least
\(1-2\alpha\), when \(0\lt \alpha\lt 1/2\).
On a fixed log-affine neighborhood the upper width is \(O_P(n^{-1/2})\).

*Construction and upper proof.* Put
\(H_0=h\max\{1,\lceil1/(nh)\rceil\}\). Thus \(1/n\le H_0\le h+1/n\).
If \(H_0\gt 1\), use the uninformative band. Otherwise let
\(s_{\max}=2^JH_0\in[1/2,1]\), and use scales
\(s_k=s_{\max}2^{-k}\), \(0\le k\le J\).
At scale \(k\) choose centers on the lattice
\(o+s_k\mathbb Z^d\), where \(o\) is the observed grid origin,
and use \(A=s_k I_d\). Keep only templates inside \(\Omega\).
All their boxes have boundaries aligned to the observed fine grid:
\(s_k/h\) and the entries of \(v_i\) are integers. Their counts
are therefore observable exactly. There are at most
\(C_{d,R}2^{kd}\) templates at scale \(k\).
Use the mass intervals and the error allocation (M17), with \(k\)
and this scale's count replacing \(\ell,N_\ell\).
The proof of Theorem M2 gives finite-sample honesty unchanged.

For a width bound choose the smallest available scale at least
\((\log n/n)^{1/(d+4)}\), or the finest scale if it is already larger.
Its side is comparable to
\(h\vee(\log n/n)^{1/(d+4)}\). Nearest lattice centers put every
target point in a central box; for large \(n\) all its outer boxes
fit in the local buffer. Taylor's theorem gives \(D\le Cs_k^2\).
The minimum box probability is comparable to \(s_k^d\);
its calibration and simultaneous concentration logarithms are
\(O(\log n)\). Equations (M15),(M21) prove (M36).
For a log-affine truth choose a scale with a fixed bounded index
large enough that all relevant boxes fit the buffer. Its sizes
are uniformly bounded away from zero and there are uniformly
finitely many boxes covering \(I\). The error allocation and its log threshold remain uniformly bounded,
so both calibrated mass errors and empirical mass fluctuations are
\(O_P(n^{-1/2})\), while \(D=0\).
This proves the last upper assertion even though the grids vary
with \(n\).

*Lower proof.* Fix a nondegenerate closed cube \(I_0\subset I\) and
pack the product bumps (M34) inside its interior. The fixed standard
\(d\)-dimensional Gaussian has a positive minimum on \(I_0\), and
both it and its reciprocal have bounded derivatives through order two
there. The quotient estimates used for (M34) therefore allow one fixed
small amplitude, depending on \(I_0\), while retaining the same global
log-curvature bounds. Packing \(M\asymp\delta^{-d}\) bumps of side
\(\delta\) in this cube and repeating (M35) proves the exact-observation
order \((\log n/n)^{2/(d+4)}\) at this same Gaussian on the actual
target \(I\). This localizes the proof of (M32); it does not rescale or
replace the truth. Applying the deterministic bin map transfers that
lower bound to the cell-code experiment.
For the additional term put one bump (M34) of side \(\rho h\)
inside a complete fine cell contained in the target interior,
where \(\rho\gt 0\) is fixed and small. Its integral is zero in that
cell, so every bin probability is unchanged exactly at every
sample size. Null and alternative coverage force width at least
\(c h^2\) with probability at least \(1-2\alpha\).
Both lower mechanisms use the same Gaussian and the same fixed
strongly curved class. Apply the bin argument on indices where
\(h^2\) is the larger term and the exact-sample argument on the
other indices. This proves the full-sequence lower assertion.
\(\square\)

The affine statement improves the logarithmic overhead of the
particular calibration retained in Section 8; it does not alter
that earlier construction or retroactively change its theorem.

## 15.2. Consequence for arbitrary nested precision quotas

The next section proves the full adaptive-transcript argument in
one dimension. Theorem M6 supplies the multivariate upper ingredient. Here is the resulting \(d\)-dimensional statement.
Let \(h_0\gt \cdots\gt h_L\ge0\) be nested isotropic cubic grids with common
origin, where zero denotes an exact observation. Before each fresh iid
draw the policy selects its resolution from past observations and
independent randomization; it eventually fills deterministic quotas
\(n_j\). Put \(N_j=\sum_{k\ge j}n_k\) and
\[
 r_{m,d}=\{\log(e+m)/(1+m)\}^{2/(d+4)}.
\]
Assume the grid widths are bounded by a fixed small constant and
\(R_{\boldsymbol n,\boldsymbol h,d}\to0\).
Then the sharp smooth interior confidence-width order, including
all such predictable schedules, is
\[
 \boxed{\quad
 R_{\boldsymbol n,\boldsymbol h,d}
   =\min_j\{h_j^2\vee r_{N_j,d}\}
   =r_{N_0,d}\vee
      \max_j\{h_j^2\wedge r_{N_{j+1},d}\},
 \quad N_{L+1}=0.
 \tag{M37}
\]
The upper procedure is honest over all log-concave densities and its
width bound holds on any fixed compact target with the stated local buffer.
For the lower assertion, assume that \(I\) contains a nondegenerate
closed cube. At the same fixed \(d\)-dimensional Gaussian, every honest procedure
has width at least a constant times (M37) with limiting probability
at least \(1-2\alpha\).

For the cost assertions, use the fixed dyadic resolution menu
\(h_j=h_*2^{-j}\), \(j\ge0\), and the hard-budget model of
Section H5, with \(c(h_j)\ge c_0\gt 0\). Unlike the quota model,
these budget experiments admit only positive dyadic resolutions;
\(h=0\) is not in their menu. The target for lower bounds
again contains a nondegenerate closed cube. For precision costs
\(c(h)\asymp h^{-\gamma}\), \(\gamma\ge0\), and a hard
pathwise total budget \(B\), all predictable precision
choices and stopping rules satisfy the sharp lower order
\[
 (\log B/B)^{2/(d+4+\gamma)}.
 \tag{M38}
\]
A deterministic sample size at a single suitable dyadic resolution
attains this order; the menu guarantees an available scale within a factor
two of the balancing scale. If \(c(h)\asymp1+\log(1/h)\), replace it by
\[
 \{(\log B)^2/B\}^{2/(d+4)}.
 \tag{M39}
\]

*Proof of the multivariate transfer.* For the upper bound, predictably
pool all samples at least as fine as a fixed minimizing level and
coarsen to that level. The iid-selection argument in Section H3.1
uses only independence of fresh draws and is dimension independent.
Apply Theorem M6, or Theorem M3 with \(r=d\) for exact data.
The min--max identity is algebraic.

For each cutoff level, place disjoint product bumps (M34) wholly
inside its cubic cells. A packing \(M\ge c\delta^{-d}\) exists
uniformly in grid offsets when \(\delta\le h_j/4\): complete
cells in a fixed target subcube provide it when \(h_j\) is small;
for larger \(h_j\) remove \(\delta\)-strips around the finitely
many grid hyperplanes before packing. Every coarser law is
exactly common to the entire alternative family.
The simulator of Section H3.4 thus uses at most \(N_{j+1}\)
exact \(d\)-dimensional samples, with common auxiliary randomness.
Its sample-mixture chi-square bound is
\[
 \{\exp(Cm\delta^{d+4})-1\}/M.
 \tag{M40}
\]
Take \(\delta=\rho\min\{h_j,\sqrt{r_{m,d}}\}\), with a sufficiently
small constant \(\rho\). The following bound is uniform over all
\(m\ge0\), including bounded or oscillating sample counts. Put
\(p=d+4\) and \(L_m=\log(e+m)\). Since
\(\delta\le\rho\{L_m/(1+m)\}^{1/p}\),
\(\log(1+m)\ge L_m-1\), and \(\log L_m\le L_m/2\), the choice
\(\rho\le e^{-1/p}\) gives
\[
 \log(1/\delta)\ge L_m/(2p),\qquad
 m\delta^p\le 2p\rho^p\log(1/\delta).
\]
Choose \(\rho\le1/4\) still smaller so that
\(2pC\rho^p\le d/2\), where \(C\) is the constant in (M40).
With \(M\ge c\delta^{-d}\), (M40) is then at most
\(c^{-1}\delta^{d/2}\), and the transcript total variation is at most
\((2\sqrt c)^{-1}\delta^{d/4}\). For \(m=0\), the chi-square
divergence is exactly zero. Total variation therefore tends to zero
whenever the selected obstruction tends to zero. Choose in each experiment a cutoff
attaining the algebraic maximum in (M37), or the total-sample
term. This proves the lower bound even when the number of
resolutions grows.

For (M38), set \(a_B=(\log B/B)^{1/(d+4+\gamma)}\) and use
bumps of side \(\rho a_B\) hidden in a grid cell of side
comparable to \(a_B\). Every finer request costs at least
\(c a_B^{-\gamma}\), so a hard-budget transcript can be
simulated with at most \(CBa_B^\gamma\) exact draws.
Then \(m(\rho a_B)^{d+4}\le C\rho^{d+4}\log B\).
Equation (M40), the packing, and the coverage intersection prove
the lower bound. A single resolution with
\(m=\lfloor B/c(h)\rfloor\) proves the upper bound by M6.
For logarithmic cost take
\(a_B=\{(\log B)^2/B\}^{1/(d+4)}\); now at most \(CB/\log B\)
fine draws are affordable and the same calculation applies.
\(\square\)

These are precision-code experiments, not arbitrary communication
protocols. In particular, grid offsets cannot be chosen adaptively,
the current sample cannot be inspected before its precision is
chosen, and an old sample cannot later be refined. No lower bound
over arbitrary binary encoders, random dithering or within-sample
interaction is inferred from (M37)--(M39).

# 16. Comparison with the strongest neighboring mechanisms

The following differences delimit the new conclusions.

1. **SHD11, especially Lemma 4.1.** Observable regional masses already
   imply a continuous log-density envelope, using a central simplex
   and its vertex-reflected simplices. We use translated copies of
   one symmetric set so that their exponential moments share exactly
   one factor. Equalizing the \(d+1\) adjusted log masses removes the
   unknown tilt by (M6), and the support-function margin (M12) proves
   that this one slope optimizes both endpoints on the whole central
   box. The subsequent oracle and finite statistical procedure are
   proved here; neither the general localization idea nor concavity
   interpolation is claimed as new.

2. **DMS26, Definition 3, Theorems 6 and 8, and Remark 1.** Their
   Gaussian white-noise procedures already provide finite-sample
   honest multidimensional shape bands, smoothness adaptation,
   coordinate-subset intrinsic dimension adaptation, and local
   low-complexity rates. We do not claim these abstract principles
   or the rate exponents. The present experiment is iid sampling
   from a log-concave density. The finite library searches arbitrary
   rotations, proving (M23) for the genuinely larger local model
   (M22), including (M29); (M30)--(M35) give its matching fixed-truth
   confidence-band lower orders. This does not convert white noise
   into iid density data by an unproved equivalence.

3. **FGKS21, Annals of Statistics.** Its oracle inequalities establish
   adaptation of multivariate log-concave maximum likelihood to
   polyhedral log-affine structure under global loss, with the main
   polyhedral result in dimensions two and three. Our conclusions
   concern simultaneous confidence widths on fixed interior sets in
   every fixed dimension. We neither compare those distinct loss
   metrics numerically nor solve global support-boundary estimation.
   Exact affine recovery by ideal masses and fixed-library error
   spending yield the parametric interior statement (M24).

4. **PR19 and CLX13, Annals of Statistics.** Local adaptation and
   local-optimality benchmarks for honest inference have substantial
   precedents. PR19 imposes locally self-similar density classes;
   CLX13 studies local benchmarks for shape-restricted pointwise
   intervals. Coverage here holds over the whole log-concave class,
   while approximation, curvature and flat-subspace assumptions
   appear only in the width bounds. This is simultaneous-band
   inference and not a first general solution of honest adaptation.

5. **Censoring and communication results.** Existing censored
   log-concave maximum-likelihood work includes binned data.
   Acharya, Canonne, Singh and Tyagi [ACST21] study density estimation
   over Besov classes with per-sample bit limits and lower bounds
   allowing general interactive encoders. Our allocation formula applies to
   known nested resolution channels with fresh-sample predictable
   selection. Its lower proof depends on exact equality of all
   coarse laws and a common simulator for the complete transcript.
   The distinction between this experiment and arbitrary interactive
   encoders is essential.

The new bounds give rates up to constants, not sharp efficiency
constants. All dimension and buffer dependence is retained.
The full orientation library has a large polynomial enumeration
cost. The finite diagnostics accompanying this text check geometry,
identities and selected numerical instances; general validity rests
on the written proofs. No claim of external peer review, worldwide
priority or complete machine-checked formalization is made.

## Additional references

- **[SHD11]** D. Schuhmacher, A. Hüsler and L. Dümbgen.
  Multivariate log-concave distributions as a nearly parametric model.
  Statistics & Risk Modeling 28(3), 277--295 (2011).
  DOI: https://doi.org/10.1524/stnd.2011.1073.
- **[DMS26]** A. Datta, S. Mukherjee and B. Sen.
  Optimal confidence bands for shape-restricted regression in multidimensions.
  Bernoulli 32(4), 2916--2943 (2026).
  DOI: https://doi.org/10.3150/26-BEJ1973.
  The detailed theorem comparison uses the explicitly identified
  preprint arXiv:2401.12753v1; formal publication metadata is separately
  verified. Differences between versions have not been silently assumed absent.
- **[FGKS21]** O. Y. Feng, A. Guntuboyina, A. K. H. Kim and R. J. Samworth.
  Adaptation in multivariate log-concave density estimation.
  Annals of Statistics 49(1), 129--153 (2021).
  DOI: https://doi.org/10.1214/20-AOS1950.
- **[PR19]** T. Patschkowski and A. Rohde.
  Locally adaptive confidence bands.
  Annals of Statistics 47(1), 349--381 (2019).
  DOI: https://doi.org/10.1214/18-AOS1690.
- **[CLX13]** T. T. Cai, M. G. Low and Y. Xia.
  Adaptive confidence intervals for regression functions under shape constraints.
  Annals of Statistics 41(2), 722--750 (2013).
  DOI: https://doi.org/10.1214/12-AOS1068.
- **[ACST21]** J. Acharya, C. L. Canonne, A. V. Singh and H. Tyagi.
  Optimal rates for nonparametric density estimation under communication constraints.
  Advances in Neural Information Processing Systems 34 (2021).
  [Official proceedings paper](https://proceedings.neurips.cc/paper/2021/file/e1021d43911ca2c1845910d84f40aeae-Paper.pdf).
  The comparison uses this conference paper; it does not rely on an unread expanded journal proof.


# 17. Detailed heterogeneous-resolution and adaptive-budget proofs

## H2. The statistical model

Throughout this section set
\[
 r_m=r_{m,1}=\{\log(e+m)/(1+m)\}^{2/5},\qquad m\ge0,
\]
so that \(r_0=1\).

Fix nondegenerate compact intervals I strictly inside J. For upper bounds,
assume f is log-concave and its log density is C² on a fixed neighborhood of J,
with fixed positive lower and finite upper density bounds and a fixed curvature
bound there. As in Theorem 10, all band procedures remain honest over
the entire univariate log-concave class; these local conditions are used only to
bound their width.

For lower bounds let f_0(x)=π^(−1/2) exp(−x²) be the fixed Gaussian and use the fixed class

\[
 \mathcal F_* =\{f\gt 0: f\in C^2(\mathbb R),\ \int f=1,
            \ -5/2\le (\log f)''\le-3/2\}.
\tag{H2.1}
\]

Choose a fixed common grid origin. In experiment row N the resolutions are

\[
 0\le h_L\lt \cdots\lt h_1\lt h_0\le h_*,\qquad h_*\le1/4,
\tag{H2.2}
\]

with each positive coarse grid a coarsening of every finer grid. Thus
h_j/h_k is an integer for j < k with h_k > 0. The optional value h_L=0 means exact
observations. Allow L and all h_j to depend on N. Only finitely many levels
receive nonzero quota in each row. At resolution h > 0 one observes the unique
half-open bin containing X. A fixed bounded measurement interval can instead
be used with two overflow symbols, provided its endpoints align with the
grids and contain J; all local conclusions and proofs are unchanged.

Let n_j be deterministic nonnegative integer quotas, with

\[
 N_j=\sum_{k=j}^L n_k,\quad N_0=N,\quad N_{L+1}=0.
\tag{H2.3}
\]

A policy chooses a resolution using the past transcript and independent
randomization, then receives the bin code of a fresh iid draw, and ultimately
uses exactly n_j observations at level j. It need not use the levels in a
predetermined order. Define

\[
 R=\min_{0\le j\le L}\{h_j^2\vee r_{N_j}\}.
\tag{H2.4}
\]

Zero-quota duplicate levels can be removed; retaining them does not affect
the proof. The scientific asymptotic regime is R→0.

A band is honest at level 1−α over a class if the probability it contains f
simultaneously on I is at least 1−α for every f in that class. Empty bands are
allowed but cannot count as coverage. Its positive-part supremum width on I
is denoted W. The lower theorem also permits uniform asymptotic honesty.

## H3. Sharp allocation theorem

**Theorem A (heterogeneous-resolution confidence-width frontier).**
Fix 0 < α < 1/2. For every quota array and every predictable scheduling policy above,
there is a band based on its observed transcript that is honest over all
log-concave densities and satisfies

\[
 W=O_P(R)
\tag{H3.1}
\]

under the local C² assumptions, uniformly when their constants are fixed.
Conversely, there is c_I > 0 independent of the quota array, grid offsets,
number of levels, and scheduling policy such that, whenever R→0, every sequence
of bands honest over (H2.1) satisfies at the same fixed Gaussian

\[
 \liminf P_{f_0}\{W\ge c_I R\}\ge1-2\alpha.
\tag{H3.2}
\]

The lower probability is for the full adaptive transcript. The result therefore
allows all predictable scheduling policies with the stated hard quotas.

### H3.1. The upper bound and predictable pooling

Choose deterministically a minimizer j_* in (H2.4), using only the known grid
widths and quotas. Every observation made at k≥j_* can be coarsened exactly to
the h_{j_*} grid. List those N_{j_*} coarsened observations in their order of
appearance. They form an iid sample from the h_{j_*}-binned law of f.

Here is a direct verification of that last assertion. Include all random coins
in the past filtration before the next observation. If τ is the next selected
time, the event {τ=t} is measurable before X_t is drawn. For a bounded test
function q and any event A determined by the previously selected values,

\[
 E[1_A q(X_\tau)]
 =\sum_t E[1_A1_{\{\tau=t\}}q(X_t)]
 = E_fq(X)\sum_t P(A\cap\{\tau=t\})
 =P(A)E_fq(X).
\]

The required selected time is finite because the quota is filled by the fixed
last observation. Induction proves independence of the selected values. Applying
the common coarsening map preserves independence. This is predictable selection,
not postselection based on the currently observed X.

Apply the bin-count band of Theorem 10 to that pooled sample, or the exact-sample band of Theorem 1 if h_{j_*}=0. Its coverage is at least 1−α. Since R→0 implies
N_{j_*}→∞ and h_{j_*}→0, the uniform local theorem applies along this
array and gives (H3.1). No multiplicity allocation across resolutions is needed:
j_* is fixed by the observation design and not selected from the measured data.

### H3.2. A useful exact minimax identity

Put a_j=h_j² and b_j=r_{N_j}. Then a_j is decreasing, b_j is increasing,
b_{L+1}=1, and a_j≤1. One has the exact identity

\[
 \min_j(a_j\vee b_j)
 =b_0\vee\max_{0\le j\le L}(a_j\wedge b_{j+1}).
\tag{H3.3}
\]

For every k and j, if k≤j then a_j≤a_k, and if k > j then b_{j+1}≤b_k.
Thus the right-hand side is no greater than a_k∨b_k for every k. Conversely,
let S be the right-hand side and choose the first j with a_j≤S; it exists because
the j=L summand is a_L. If j=0, both a_0,b_0≤S. If j > 0, a_{j−1} > S while
a_{j−1}∧b_j≤S, which forces b_j≤S. Hence the left-hand side is at most S.

The first term in (H3.3) is the exact-sample information floor. The jth other
term is the obstruction created by a coarse resolution h_j combined with only
N_{j+1} more informative observations. This identity is what makes the lower
bound match the upper bound for every allocation, rather than only for examples.

### H3.3. Uniform zero-cell-mass alternatives

There is a fixed C² compactly supported function ζ with support [−1/2,1/2],
ζ(0)=1, ∫ζ=0, and ζ,ζ′,ζ″ vanishing at both boundary points. For example the
construction in Section 6 uses

\[
 \zeta(u)=(1-4u^2)^3(1-36u^2)1_{|u|\le1/2}.
\tag{H3.4}
\]

Fix a compact interval I_0 in the interior of I. There are positive constants
A,c,C,δ_0 depending only on I_0 such that for all 0 < δ≤δ_0 and for centers z in
I_0 the functions

\[
 f_z(x)=f_0(x)+A\delta^2\zeta((x-z)/\delta)
\tag{H3.5}
\]

belong to (H2.1), provided their supports stay in I. They are exactly normalized.
To verify the curvature claim, set u=(f_z−f_0)/f_0 on a common compact buffer.
The positive lower bound and bounded first two derivatives of f_0 there imply
|u|≤CAδ², |u′|≤CAδ, |u″|≤CA. For A small and δ≤δ_0,

\[
 |(\log(1+u))''|
 \le |u''|/(1-|u|)+|u'|^2/(1-|u|)^2\le1/2.
\]

Outside the bump the Gaussian is unchanged; boundary derivative vanishing gives
global C² matching. These bounds are uniform over all allowed centers.

For any positive grid width h and 0 < δ≤h/4, one can pack M≥c/δ disjoint bumps
of width δ inside individual h-grid cells and inside I, for all small δ.
One proof partitions I_0 into h-grid cells and fills the portions away from
cell boundaries by intervals of length δ separated by intervals of length δ.
If h≤|I_0|/8, whole cells covering a fixed fraction of I_0 exist, each supports
at least a fixed constant times h/δ bumps, and summing gives c/δ. If
h > |I_0|/8, at most a fixed number of cell boundaries meet I_0; remove their
2δ-neighborhoods and pack the remainder. This proves a uniform c, even for
row-dependent offsets and widths.

Each such perturbation has zero mass in every h-grid cell, and hence in every
coarser aligned grid. Coarse observations are exactly identically distributed
under all f_z and f_0; this is exact equality, not a small-divergence estimate.

### H3.4. Adaptive-transcript reduction to the informative samples

Fix a cutoff j and take the alternatives (H3.5) supported within the h_j cells.
For levels k≤j the observation law is common to the null and every alternative.
For levels k > j its law is a deterministic function of an exact draw from f.

Simulate the policy sequentially using an iid sequence of at most N_{j+1}
exact observations from f, plus independent random variables. At a coarse
request draw its code from the common Gaussian binned distribution using the
extra randomness. At a fine request consume the next exact observation and
apply the requested bin map. Use the same policy rule on the simulated past.
The conditional law at every stage is the original one, so the complete output
transcript has exactly the original distribution. The simulator is the same
Markov kernel for all alternatives and the null. In particular,

\[
 \operatorname{TV}\left(\frac1M\sum_zP_{f_z}^{\rm transcript},
                    P_{f_0}^{\rm transcript}\right)
 \le\operatorname{TV}\left(\frac1M\sum_zP_{f_z}^{m},P_{f_0}^{m}\right),
 \qquad m=N_{j+1}.
\tag{H3.6}
\]

The same argument works when only a deterministic upper bound m on fine
requests is known: supply m exact observations and leave unused ones unread.
This upper-bound version is used in the budget theorem below.

### H3.5. Mixture calculation and honesty

For disjoint perturbations z≠z′,

\[
 \int \frac{f_zf_{z'}}{f_0}=1,
 \qquad
 \int\frac{(f_z-f_0)^2}{f_0}\le C A^2\delta^5.
\]

Therefore for m exact observations,

\[
 \chi^2\left(\frac1M\sum_zP_{f_z}^{m},P_{f_0}^{m}\right)
 \le\frac{\exp(CA^2m\delta^5)-1}{M}.
\tag{H3.7}
\]

Take

\[
 \delta=\rho\min(h_j,\sqrt{r_m})
\tag{H3.8}
\]

with a sufficiently small fixed ρ≤1/4. Whenever the right-hand side tends to
zero, (H3.7) tends to zero uniformly in m and h_j. For completeness, for m→∞,
δ≤ρ{log(e+m)/(1+m)}^{1/5} gives mδ⁵≤ρ⁵log(e+m) and
log(1/δ)≥c log(e+m) for a universal c > 0 and all large m. Reducing ρ makes
CA²mδ⁵≤(1/2)log(1/δ). Since M≥c/δ, (H3.7) is then O(δ^{1/2}). On bounded
m subsequences mδ⁵→0 and the same conclusion follows directly. These two
arguments establish the assertion on every sequence.

At the center of each bump, |f_z−f_0|=Aδ². Let C_0 be the event that the band
contains f_0 on I and C_z the event it contains f_z. Under the mixture,
P(∪_z C_z)≥1−α. By (H3.6)–(H3.7), under the null that union has probability
at least 1−α−o(1). Its intersection with C_0 has probability at least
1−2α−o(1), and on the intersection W≥Aδ². Thus the jth term in (H3.3)
forces the lower width order min(h_j²,r_{N_{j+1}}).

The b_0 term follows from the same bump mixture with m=N and no cell
restriction, because the complete transcript is a Markov kernel of N exact
observations. In each row choose a term attaining the maximum in (H3.3).
Its constants do not depend on j or the number of levels. Its bump scale tends
to zero when R→0. This proves (H3.2) on the entire sequence, including when the
maximizing term varies with N. Uniform asymptotic honesty only adds o(1) to
the coverage errors used above.

## H4. Two-resolution formula and its regimes

**Corollary B (many coarse samples and few exact samples).**
With n observations in bins of width h and m exact observations, in any
predictable order with these hard quotas, the sharp smooth interior width is

\[
 R_{n,m,h}
 =r_{n+m}\vee(h^2\wedge r_m)
 =r_m\wedge(h^2\vee r_{n+m}).
\tag{H4.1}
\]

The theorem applies whenever R_{n,m,h}→0. The same fixed Gaussian realizes the
lower bound. There are three regimes:

1. If h²≤r_{n+m}, all observations can be pooled at the useful smooth scale and
   the exact-sample order for n+m observations is retained.
2. If r_{n+m} < h² < r_m, the resolution floor h² is decisive: the fine sample is
   too small to distinguish perturbations hidden within a coarse cell.
3. If r_m≤h², the exact subsample dictates the rate; increasing n alone cannot
   improve its order.

The boundary for fine data to break the h² plateau is
m h⁵ of order log(1/h), up to constants in the usual regime h→0. This is not
obtained by assigning an arbitrary fractional effective sample count to every
coarse observation. The coarse channel has exactly zero information against
the lower alternatives at subcell scales.

## H5. All-policy costs: one resolution attains the minimax order

Use the fixed dyadic menu h_j=h_*2^{−j}, j≥0, common origin, and optional
clipped overflow bins outside a fixed measurement interval. All available
resolutions are positive; the exact-observation option in H2 is not available
in this budget experiment. Let c(h_j)≥c_0 > 0
be a known nondecreasing cost as resolution improves. A policy may use any
predictable sequence of resolutions, may stop adaptively, and must satisfy the
hard pathwise bound

\[
 \sum_{t\le\tau}c(H_t)\le B.
\tag{H5.1}
\]

The policy does not observe X_t before choosing H_t. There is no hard quota
assumption now. The cost is a declared observation-precision cost. It is not
asserted to equal the cost of every possible distributed communication protocol.

**Theorem C (polynomial precision costs).** Suppose for all sufficiently fine
levels c_1h^{−γ}≤c(h)≤c_2h^{−γ}, with fixed γ≥0. Among all policies (H5.1)
and all honest log-concave bands, the sharp smooth interior order is

\[
 R_B=\left(\frac{\log B}{B}\right)^{2/(5+\gamma)}.
\tag{H5.2}
\]

A fixed single resolution and deterministic sample size attain the upper
bound. Every predictable policy satisfying (H5.1) obeys the same lower bound
at the fixed Gaussian, with limiting lower probability at least 1−2α.

*Upper proof.* Choose a dyadic h within a factor two of
a_B=(log B/B)^{1/(5+γ)} and take m=floor(B/c(h)) observations at that
resolution. Then m is of order B a_B^γ, log m is of order log B, and
r_m and h² are both of order a_B². The bin-count band gives (H5.2) with
finite-sample honesty. The unused budget is harmless.

*Lower proof.* Choose j with h_j∈[a_B,2a_B). Put disjoint zero-mass bumps
of width δ=ρa_B inside h_j cells. Every coarse request k≤j is completely
uninformative about the bump index. Every fine request costs at least
c(h_{j+1})≥c′a_B^{−γ}; hence every sample path contains at most

\[
 m_B\le C B a_B^\gamma
\]

fine requests. The full adaptive transcript is a common Markov kernel of
m_B exact observations by Section H3.4. Since
m_Bδ⁵≤Cρ⁵ B a_B^{5+γ}=Cρ⁵log B and M≥c/δ, choosing ρ small in the
mixture bound (H3.7) makes its total variation tend to zero. The null/alternative
coverage intersection forces width at least Aρ²a_B² with probability
1−2α−o(1). This covers data-dependent stopping and resolution choices.
The case γ=0 follows by the same argument or by the exact-observation lower
bound for at most B/c_0 samples. ∎

**Theorem D (logarithmic precision costs).** If

\[
 c_1\{1+\log(h_*/h)\}\le c(h)\le
 c_2\{1+\log(h_*/h)\},
\tag{H5.3}
\]

the corresponding sharp order is

\[
 R_B=\left(\frac{(\log B)^2}{B}\right)^{2/5}.
\tag{H5.4}
\]

*Proof.* For the upper bound choose
a_B=((log B)²/B)^{1/5}, h comparable to a_B, and m=floor(B/c(h)).
Then m is of order B/log B, and r_m∨h² is of order a_B².
For the lower bound take h_j comparable to a_B and bumps of width ρa_B.
Every fine request costs at least c′log B, so m_B≤CB/log B. Consequently
m_B(ρa_B)⁵≤Cρ⁵log B. The same mixture calculation and honesty argument
give (H5.4). ∎

For a bounded measurement range and two overflow symbols, the fixed-length
binary code for a grid cell has length comparable to 1+log(1/h). Thus (H5.4)
applies to that specific resolution-code measurement architecture. It must not
be advertised as a lower bound over arbitrary one-bit interval queries,
randomized encoders, free data-dependent silence, or adaptive within-sample
refinement: those are different statistical experiments.

