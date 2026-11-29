# Finite-Scenario Obstructions and Exact Certificates for Robust DC Power-Flow Feasibility

**Wen Weixiang**  
Research draft, 29 November 2026  
Prepared with a collaborative multi-model research system.

## Abstract

We study whether robust positive-voltage DC power-flow feasibility can be represented by finitely many fixed line-conductance scenarios. For connected load networks of arbitrary size, allowing feeds at only a nonempty subset of nodes, we associate each scenario with a distinguished generalized eigenvalue. When the largest fed-source voltage is less than twice the smallest, this eigenvalue identifies the unique common-voltage demand at which that scenario admits no positive equal-load increment. Every exact finite scenario representation must cover the entire distinguished spectral range. An infinite range therefore precludes such a representation, including for uncertainty families with several lines and samples chosen anywhere in the family. For one uncertain edge the spectral pair is either constant on the whole positive conductance axis or has a strictly decreasing eigenvalue; a nonzero eigenvector difference at one conductance distinguishes the second case. With positive feeds at every node, any prescribed edge of any connected topology can realize the obstruction with source voltages arbitrarily close to equality. On specified common-voltage boundary rays we prove a fixed-network optimal error law \(\Theta(m^{-2})\), controlling all positive-voltage solution branches. In the two-load circuit we also derive an exact full-region certificate consisting of two endpoint feasibility tests and one conditional conic inequality. For unit feeders and sources \(1\pm\delta\) on conductance interval \([1,2]\), a sharper bound is uniformly \(\Theta(\delta^4m^{-2})\), \(0\mathrel{<}\delta\le1/4\). The rates concern the defined ray families, not global Hausdorff error. All claims are proved in the stated models; no formal verification or external peer review is claimed.

**Keywords:** DC power flow; constant-power loads; robust feasibility; generalized eigenvalues; scenario approximation; finite certificates.

## 1. Introduction

A constant-power load draws increasing current as its voltage decreases. The resulting DC power-flow equations are nonlinear even when every line is a linear resistor. Their feasible demand region has a useful convex structure, but uncertainty in a line conductance creates an additional question: can robust feasibility be certified by solving only finitely many fixed deterministic scenarios?

The distinction between a finite-scenario representation and a finite algebraic certificate is central here. A finite-scenario representation uses a fixed set of parameter values, chosen independently of the demand, and intersects their deterministic feasible regions. A finite algebraic certificate may instead contain an inequality obtained by eliminating the uncertain parameter. We identify a general-network obstruction to the former and, for two loads, an exact finite certificate of the latter kind. The two-load example also establishes minimality in load count under continuous compact uncertainty.

The deterministic geometry of DC power flow, its support description, and its relation to voltage stability are established in Jeeninga, De Persis, and van der Schaft [1,2]. In particular, Perron vectors, M-matrices, and singular power-flow Jacobians already underpin that theory [1, Proposition 3.1, Corollary 3.4, and Lemma 3.6]. Jeeninga [3] studies conductance uncertainty and Braess-type phenomena on general networks, using rank-one line updates and deriving topology-dependent and topology-independent consequences under stated source assumptions [3, Theorems 3.3 and 3.7]. Section 5 of that paper asks whether its robust feasibility intersection can always be reduced to a finite intersection. Its Remark 3.9 also discusses the effect of small source-voltage differences. We address the finite-intersection question without attributing the established matrix tools, rank-one updates, or general-network Braess phenomenon to the present work.

Other robustness questions have different quantifiers and uncertainty objects. Jeeninga [4, Theorems 4.1 and 4.2] studies demand perturbations in weighted norm balls and distance to infeasibility for a fixed network. Liu et al. [7, Section III] use generalized eigenvalue optimization and sufficient conditions to construct robust feasibility and stability approximations for optimal power flow with uncertain loading. Here the uncertain quantity is a line conductance, and the exact representation question concerns the intersection of original scenario regions. Discretization error for semi-infinite optimization also has an established theory: Still [8] relates rates to mesh size, minimizer order, and boundary sampling. Our quantitative contribution verifies two-sided bounds for a specified DC power-flow ray metric, with explicit fixed-network constants and control of all voltage branches; it does not claim that quadratic discretization error is a new general principle.

The main structural result is a necessary spectral-covering condition for arbitrary scenario families on connected load networks, including networks with zero feed conductances at some nodes. Under a source-ratio condition that keeps the witnesses nonnegative, every scenario has exactly one zero-margin point on the common-voltage power curve. A finite exact scenario family must contain all distinguished spectral values of the uncertainty family. For a single varying edge, we prove a global constant-or-strictly-decreasing dichotomy. With positive feeds at every node, explicit source choices arbitrarily close to equality activate any prescribed edge on every positive conductance interval. A coordinate slice with nonconstant spectrum also obstructs arbitrary finite sampling of an entire multiline conductance box; samples need not lie on the slice.

The two-load results complement that general obstruction. For unit feeders, every \(0\mathrel{<}a\mathrel{<}b\mathrel{<}2a\) and every nondegenerate positive conductance interval prohibit a fixed finite scenario representation. For arbitrary positive feeders and sources, the entire nonnegative robust region nevertheless has a two-endpoint-plus-conditional-conic certificate. Finally, we prove an optimal \(\Theta(m^{-2})\) false-acceptance law on specified boundary rays for a fixed general network with an active uncertain edge. A special two-load family admits the additional, jointly uniform source-mismatch factor \(\delta^4\). The general-network constants are not claimed uniform as source mismatch, grounding, or spectral gaps degenerate.

Section 2 supplies the deterministic tools for two loads. Section 3 proves the two-load obstruction and load-count minimality. Sections 4 and 5 eliminate conductance uncertainty in that model. Sections 6 and 7 establish its quantitative rates. Section 8 proves the general-network spectral obstruction and constructions, and Section 9 proves the fixed-network sampling law. Section 10 discusses scope and verification. All feasibility inequalities include their boundary, and all voltage solutions are strictly positive. A solution may depend on its scenario; no selected branch is required to be dynamically stable.

## 2. Circuit model and deterministic tools

### 2.1. Definitions

There are two load nodes. Node 1 is connected through conductance \(\alpha\mathrel{>}0\) to a fixed-voltage source \(a/\alpha\mathrel{>}0\), and node 2 is connected through conductance \(\beta\mathrel{>}0\) to a fixed-voltage source \(b/\beta\mathrel{>}0\). A line of uncertain conductance \(g\mathrel{>}0\) joins the load nodes. Thus \(a,b\mathrel{>}0\) are source-current coefficients; they equal the source voltages only when \(\alpha=\beta=1\). For load voltages \(v=(x,y)\mathrel{>}0\), the delivered powers are

\[
P_g(x,y)=\left(x[a-(\alpha+g)x+gy],\;
y[b-(\beta+g)y+gx]\right).
\tag{2.1}
\]

Vector inequalities are componentwise. Define

\[
A_g=\begin{pmatrix}\alpha+g&-g\\-g&\beta+g\end{pmatrix},\qquad
c_0=(a,b)^T,
\]

\[
F_g=\{p\in\mathbb R_{\ge0}^2:\exists v\mathrel{>}0,\ P_g(v)=p\},
\qquad
K_g=\{q\in\mathbb R^2:\exists v\mathrel{>}0,\ q\le P_g(v)\}.
\tag{2.2}
\]

The set \(K_g\) is an auxiliary downward-closed set; its definition allows signed vectors. For \(G=[\ell,u]\), where \(0\mathrel{<}\ell\mathrel{<}u\), let

\[
R_G=\bigcap_{g\in G}F_g,\qquad
F_S=\bigcap_{g\in S}F_g\quad(\varnothing\ne S\subseteq G).
\tag{2.3}
\]

The order of quantifiers in robust feasibility is \(\forall g\in G\,\exists v_g\mathrel{>}0\). The voltages may depend on \(g\).

### Lemma 2.1. Positive supersolutions certify nonnegative feasibility

For every \(g\mathrel{>}0\) and every \(p\ge0\),

\[
p\in F_g\quad\Longleftrightarrow\quad p\in K_g.
\tag{2.4}
\]

**Proof.** The forward implication is immediate. Conversely, let \(w\mathrel{>}0\) satisfy \(p\le P_g(w)\). Componentwise division gives
\(A_gw+p/w\le c_0\), where division is componentwise. The determinant of \(A_g\) is \(\alpha\beta+(\alpha+\beta)g\mathrel{>}0\), and its inverse has strictly positive entries. Consequently

\[
w\le A_g^{-1}(c_0-p/w)\le A_g^{-1}c_0=:V.
\]

For \(v\in[w,V]\), define \(T(v)=A_g^{-1}(c_0-p/v)\). Since \(p\ge0\), the map \(T\) is order preserving on this interval. We have \(T(w)\ge w\) and \(T(V)\le V\); therefore \(T\) maps \([w,V]\) into itself. The sequence \(v^{(0)}=w\), \(v^{(n+1)}=T(v^{(n)})\) is increasing and bounded above by \(V\). Its componentwise limit \(v^*\ge w\mathrel{>}0\) satisfies \(T(v^*)=v^*\) by continuity. Multiplication by \(A_g\) and by the respective voltage components gives \(P_g(v^*)=p\). The argument permits either component of \(p\) to vanish. It does not establish the same equivalence for signed demands. \(\square\)

### Lemma 2.2. Geometry of the downward set

For every \(g\mathrel{>}0\), the set \(K_g\) is nonempty, closed, convex, and downward closed.

**Proof.** Nonemptiness and downward closure follow from the definition. For convexity, take \(q\le P_g(v)\), \(q'\le P_g(v')\), and \(0\le\theta\le1\). Set

\[
w_i=\sqrt{\theta v_i^2+(1-\theta)(v_i')^2}\mathrel{>}0.
\]

The root-mean-square inequality gives \(w_i\ge\theta v_i+(1-\theta)v_i'\), and Cauchy's inequality gives
\(w_1w_2\ge\theta v_1v_2+(1-\theta)v_1'v_2'\).
The negative diagonal quadratic terms in (2.1) are linear in \(w_i^2\). Since the linear and off-diagonal coefficients are positive, these two inequalities imply
\(P_g(w)\ge\theta P_g(v)+(1-\theta)P_g(v')\ge\theta q+(1-\theta)q'\).

To prove closure, let \(q^{(n)}\to q\) and choose witnesses \(v^{(n)}\mathrel{>}0\). Their coordinates are bounded because

\[
q_1^{(n)}+q_2^{(n)}
\le av_1^{(n)}+bv_2^{(n)}-\alpha(v_1^{(n)})^2
-\beta(v_2^{(n)})^2-g(v_1^{(n)}-v_2^{(n)})^2,
\]

whose right side tends to \(-\infty\) as \(\|v^{(n)}\|\to\infty\). Passing to a subsequence yields \(v^{(n)}\to v\ge0\) with \(q\le P_g(v)\). If \(v\mathrel{>}0\), this is a witness. If \(v_1=0\mathrel{<}v_2\), then \(q_1\le0\); replace \(v_1\) by a sufficiently small \(\varepsilon\mathrel{>}0\). Its power becomes positive, while the second power increases by \(g\varepsilon v_2\). The case \(v_2=0\mathrel{<}v_1\) is identical. If \(v=0\), then \(q\le0\), and sufficiently small equal positive voltages have both powers positive. In every case \(q\) has a strictly positive witness. \(\square\)

### Lemma 2.3. Exact support representation

For \(r\mathrel{>}0\), put

\[
Q_g(r)=\begin{pmatrix}
\alpha+g&-g(1+r)/2\\
-g(1+r)/2&r(\beta+g)
\end{pmatrix},\qquad
D_g(r)=\det Q_g(r)
=r\alpha\beta+r(\alpha+\beta)g-\frac{g^2(r-1)^2}{4}.
\tag{2.5}
\]

If \(D_g(r)\mathrel{>}0\), then

\[
v_g(r)=\frac12Q_g(r)^{-1}(a,rb)^T\mathrel{>}0,
\qquad
h_g(r)=\frac{r[(\beta+g)a^2+g(1+r)ab+r(\alpha+g)b^2]}{4D_g(r)}.
\tag{2.6}
\]

If \(D_g(r)\le0\), define \(h_g(r)=+\infty\). Then \(h_g(r)\) is the support of \(K_g\) in direction \((1,r)\), and

\[
q\in K_g\quad\Longleftrightarrow\quad
q_1+rq_2\le h_g(r)\quad\hbox{for every }r\mathrel{>}0.
\tag{2.7}
\]

**Proof.** For \(v=(x,y)\),

\[
(1,r)\cdot P_g(v)=(a,rb)\cdot v-v^TQ_g(r)v.
\tag{2.8}
\]

The matrix \(Q_g(r)\) is positive definite precisely when \(D_g(r)\mathrel{>}0\). Its inverse then has strictly positive entries. Completing the square gives the unique maximum at \(v_g(r)\mathrel{>}0\) and the value (2.6). Because the normal has positive entries, downward closure does not change this support.

If \(D_g(r)\le0\), take
\(w=(g(1+r)/(2(\alpha+g)),1)\mathrel{>}0\). Direct calculation gives
\(w^TQ_g(r)w=D_g(r)/(\alpha+g)\le0\).
Along \(v=tw\), \(t\mathrel{>}0\), the expression in (2.8) tends to \(+\infty\), whether the quadratic coefficient is negative or zero, since its linear coefficient is positive. Hence the support is infinite. A nonnegative normal with one zero coordinate also has infinite support: hold its weighted voltage fixed and send the other voltage to infinity. A normal with a negative coordinate has infinite support by downward closure. Every nonzero normal with finite support is therefore a positive multiple of \((1,r)\) for some \(r\mathrel{>}0\). Separation of a point from the nonempty closed convex set in Lemma 2.2 proves (2.7). \(\square\)

Throughout the paper, \(Q_g(r)\) denotes the quadratic-form matrix. The negative Hessian of (2.8) is \(2Q_g(r)\), so \(\det(2Q_g(r))=4D_g(r)\). This normalization matters in the quantitative estimates below.

## 3. No fixed finite scenario family

For this section only, assume unit feeders \(\alpha=\beta=1\) and source voltages satisfying \(0\mathrel{<}a\mathrel{<}b\mathrel{<}2a\). Define

\[
m_0=\frac{a+b}{2},\qquad \delta_0=\frac{b-a}{2},
\qquad 0\mathrel{<}t\mathrel{<}\delta_0,
\]

\[
z(t)=\frac{m_0+t}{2},\qquad
p(t)=\bigl(z(t)(a-z(t)),\ z(t)(b-z(t))\bigr),
\]

\[
s(t)=\frac{\delta_0^2-t^2}{t(m_0+t)},\qquad
r(t)=\frac{\delta_0+t}{\delta_0-t}\mathrel{>}1.
\tag{3.1}
\]

### Lemma 3.1. A common feasible demand for every conductance

The vector \(p(t)\) is strictly positive and is realized by the same voltage \((z(t),z(t))\) for every \(g\mathrel{>}0\). The map \(t\mapsto s(t)\) is a strictly decreasing bijection from \((0,\delta_0)\) onto \((0,\infty)\).

**Proof.** Equal voltages carry no current through the uncertain line, so (2.1) directly gives \(P_g(z,z)=p(t)\). Moreover \(0\mathrel{<}z\mathrel{<}b/2\mathrel{<}a\), because \(t\mathrel{<}\delta_0\) and \(b\mathrel{<}2a\). Hence both powers are positive. The numerator of \(s(t)\) is strictly decreasing and positive on the interval, and its denominator is strictly increasing and positive. Their quotient is strictly decreasing. Its limits at zero and \(\delta_0\) are \(+\infty\) and zero, respectively. Continuity proves bijectivity. \(\square\)

### Lemma 3.2. A different uniquely active conductance at every demand

For each \(t\in(0,\delta_0)\), the demand \(p(t)\) is a boundary point of \(F_{s(t)}\). It is an interior point of \(F_g\) in \(\mathbb R^2\) for every \(g\mathrel{>}0\) with \(g\ne s(t)\). At the active conductance, \((1,r(t))\) is a supporting normal.

**Proof.** Abbreviate \(z=z(t)\), \(s=s(t)\), and \(r=r(t)\). Put
\(A=a-2z=-\delta_0-t\), \(B=b-2z=\delta_0-t\). The power-flow Jacobian at equal voltages is

\[
J_g=\begin{pmatrix}A-zg&zg\\zg&B-zg\end{pmatrix},
\qquad
\det J_g=AB-zg(A+B)=2zt(g-s).
\tag{3.2}
\]

When \(g\ne s\), this determinant is nonzero. The inverse function theorem gives an open neighborhood of \(p(t)\) in the image of a positive-voltage neighborhood. Since \(p(t)\mathrel{>}0\), the image neighborhood can be reduced to lie in the positive demand quadrant. Thus \(p(t)\in\operatorname{int}F_g\).

At \(g=s\), direct substitution gives \(J_s(1,r)^T=0\). Consequently the gradient of \((1,r)\cdot P_s\) vanishes at \((z,z)\), or equivalently
\(2Q_s(r)(z,z)^T=(a,rb)^T\mathrel{>}0\).
The diagonal entries of \(Q_s(r)\) are positive and its off-diagonal entries are negative. More generally, a symmetric matrix \(\left(\begin{smallmatrix}d_1&-c\\-c&d_2\end{smallmatrix}\right)\), with \(d_1,d_2,c\mathrel{>}0\), that sends a strictly positive vector to a strictly positive vector satisfies \(d_1d_2\mathrel{>}c^2\): multiply \(d_1v_1\mathrel{>}cv_2\) and \(d_2v_2\mathrel{>}cv_1\). Thus \(Q_s(r)\) is positive definite. Completing the square now yields the global identity

\[
(1,r)\cdot P_s(v)
=(1,r)\cdot p(t)-(v-z\mathbf1)^TQ_s(r)(v-z\mathbf1)
\le(1,r)\cdot p(t),
\tag{3.3}
\]

where \(\mathbf1=(1,1)^T\). In particular \(p(t)+\eta\mathbf1\notin F_s\) for every \(\eta\mathrel{>}0\). Since \(p(t)\in F_s\), it is a boundary point with the stated supporting normal. \(\square\)

### Theorem 3.3. Finite-scenario impossibility

Let \(\alpha=\beta=1\), \(0\mathrel{<}a\mathrel{<}b\mathrel{<}2a\), and \(G=[\ell,u]\) with \(0\mathrel{<}\ell\mathrel{<}u\). For every nonempty finite set \(S\subset G\),

\[
R_G\subsetneq F_S.
\tag{3.4}
\]

The same conclusion holds for a finite list with repetitions. The finite scenarios may depend on the circuit and on \(G\), but no such list represents the full robust region.

**Proof.** Choose \(s_*\in(\ell,u)\setminus S\). Lemma 3.1 gives a unique \(t\) with \(s(t)=s_*\). Lemma 3.2 makes \(p(t)\) interior to each \(F_g\), \(g\in S\). A finite intersection of these open neighborhoods contains a ball about \(p(t)\), and therefore contains \(p(t)+\eta\mathbf1\) for some \(\eta\mathrel{>}0\). Equation (3.3) excludes this demand from \(F_{s_*}\), hence from \(R_G\). The reverse inclusion \(R_G\subseteq F_S\) is immediate. Repetitions do not change an intersection. \(\square\)

This argument identifies a geometrically precise obstruction: each interior conductance removes demands arbitrarily close to a robust boundary point that every other individual conductance accepts locally. It does not assert that the common equal-voltage solution is on a stable branch away from its active conductance; the inverse function theorem only establishes local surjectivity there.

### Proposition 3.4. Minimality in the number of loads

Let a one-load circuit have power equation
\(P_\omega(v)=v(b_\omega-a_\omega v)\), \(v\mathrel{>}0\), where the uncertainty set \(\Omega\) is nonempty and compact and \(a_\omega,b_\omega\mathrel{>}0\) are continuous. Its nonnegative robust feasible region is the feasible region of a single scenario.

**Proof.** Completing the square shows that the image of the positive half-line is
\(( -\infty,b_\omega^2/(4a_\omega)]\): its maximum occurs at the positive voltage \(b_\omega/(2a_\omega)\), and every smaller real value occurs at a positive root. Thus the nonnegative feasible interval is
\([0,b_\omega^2/(4a_\omega)]\). The continuous positive capacity \(b_\omega^2/(4a_\omega)\) attains a minimum at some \(\omega_*\in\Omega\). Intersecting all intervals gives exactly the interval at \(\omega_*\). \(\square\)

Theorem 3.3 and Proposition 3.4 establish minimality in load count within this continuous compact uncertainty setting. They do not establish minimality in total network nodes, source count, or topology.

## 4. Eliminating the uncertain conductance

We return to arbitrary \(\alpha,\beta,a,b\mathrel{>}0\). First order the sources so that

\[
\kappa=\alpha b-\beta a\mathrel{>}0,\qquad
r_0=\frac{\beta a}{\alpha b}\in(0,1).
\tag{4.1}
\]

The inequality \(\kappa\mathrel{>}0\) means that the second source voltage \(b/\beta\) exceeds the first, \(a/\alpha\). The equal-source case and reverse ordering are treated in Theorem 5.2.

### Lemma 4.1. Complete classification of support minima

For fixed \(r\mathrel{>}0\), the extended-valued function \(g\mapsto h_g(r)\), as defined in Lemma 2.3, has the following behavior on its finite domain:

| Normal range | Behavior as conductance increases |
|:--|:--|
| \(0\mathrel{<}r\le r_0\) | Strictly increasing |
| \(r_0\mathrel{<}r\mathrel{<}1\) | Strictly decreasing, then strictly increasing, with unique minimum at \(g_2(r)\) |
| \(r=1\) | Strictly decreasing |
| \(r\mathrel{>}1\) | Strictly decreasing, then strictly increasing, with unique minimum at \(g_1(r)\) |

Here

\[
g_1(r)=\frac{2r\kappa}{(r-1)(a+rb)}\quad(r\mathrel{>}1),
\qquad
g_2(r)=\frac{2(\beta a-\alpha br)}{(r-1)(a+b)}\quad(r_0\mathrel{<}r\mathrel{<}1).
\tag{4.2}
\]

Both displayed minimizers belong to the positive-definite domain. At them,

\[
h_{g_1(r)}(r)=\frac{(a+rb)^2}{4(\alpha+\beta r)},\qquad
v_{g_1(r)}(r)=\frac{a+rb}{2(\alpha+\beta r)}(1,1)^T,
\tag{4.3}
\]

\[
h_{g_2(r)}(r)=\frac{r(a+b)^2}{4(\alpha r+\beta)},\qquad
v_{g_2(r)}(r)=\frac{a+b}{2(\alpha r+\beta)}(r,1)^T.
\tag{4.4}
\]

Consequently, over any \([\ell,u]\), every finite minimum is attained at an endpoint or at one of the stated stationary conductances lying in that interval.

**Proof.** The polynomial \(D_g(r)\) in \(g\) is positive at zero. For \(r\ne1\) it has negative quadratic coefficient and exactly one positive root; hence its positive domain is an interval starting at zero. As its right endpoint is approached, the numerator of (2.6) stays positive and \(h_g(r)\to+\infty\). For \(r=1\), \(D_g(1)\mathrel{>}0\) for every \(g\mathrel{>}0\).

Within the finite domain, differentiate the quadratic maximum (2.8). Its derivative with respect to the maximizing voltage vanishes, so only the explicit \(g\)-derivative remains. With \(v=v_g(r)\),

\[
\frac{d}{dg}h_g(r)=-v^T\frac{dQ_g(r)}{dg}v
=-(v_1-v_2)(v_1-rv_2).
\tag{4.5}
\]

Inversion of the two-by-two matrix gives

\[
v_1-v_2=\frac{-2r\kappa+g(r-1)(a+rb)}{4D_g(r)},
\tag{4.6}
\]

\[
v_1-rv_2
=\frac{r\{2(\beta a-\alpha br)+g(1-r)(a+b)\}}{4D_g(r)}.
\tag{4.7}
\]

For \(0\mathrel{<}r\le r_0\), the first numerator is negative and the second positive, so (4.5) is positive. For \(r_0\mathrel{<}r\mathrel{<}1\), the first remains negative, while the second changes from negative to positive exactly at \(g_2(r)\). For \(r\mathrel{>}1\), the second is negative, while the first changes from negative to positive exactly at \(g_1(r)\). When \(r=1\), both factors equal a nonzero negative quantity, giving a strictly negative derivative.

It remains to ensure that these sign changes occur before the support becomes infinite. Substitution of \(g_1(r)\) and the positive voltage in (4.3) gives
\(Q_g(r)v=(a,rb)^T/2\mathrel{>}0\). The same substitution using (4.4) gives that identity at \(g_2(r)\). The two-by-two determinant argument in Lemma 3.2 therefore proves positive definiteness in both cases. The support values follow either from (2.8) or from the fact that its maximum is half the linear term. This proves the table. If all of \([\ell,u]\) lies outside the positive-definite domain, its support values are all infinite and that normal imposes no condition. Otherwise the table and divergence at the finite-domain boundary prove the final assertion. \(\square\)

### Lemma 4.2. Normal intervals for interior stationary conductances

Define

\[
\rho_1(g)=
\frac{2\kappa+g(b-a)+\sqrt{[2\kappa+g(b-a)]^2+4abg^2}}{2bg},
\tag{4.8}
\]

\[
\rho_2(g)=\frac{g(a+b)+2\beta a}{g(a+b)+2\alpha b},
\tag{4.9}
\]

and set

\[
I_1=[\rho_1(u),\rho_1(\ell)]=[L,U],\qquad
I_2=[\rho_2(\ell),\rho_2(u)].
\tag{4.10}
\]

Then \(1\mathrel{<}L\mathrel{<}U\), and \(I_2\subset(r_0,1)\). The conductance \(g_1(r)\) belongs to \([\ell,u]\) precisely for \(r\in I_1\); likewise \(g_2(r)\in[\ell,u]\) precisely for \(r\in I_2\).

**Proof.** Differentiating \(g_1\) shows that its derivative has the sign of \(-a-br^2\). Its limits as \(r\downarrow1\) and \(r\to\infty\) are \(+\infty\) and zero. It is therefore a strictly decreasing bijection from \((1,\infty)\) onto \((0,\infty)\). Solving its defining quadratic for the unique positive root gives (4.8), which is greater than one. Similarly,
\(g_2'(r)=2\kappa/[(a+b)(r-1)^2]\mathrel{>}0\), and its limits at \(r_0\) and one are zero and \(+\infty\). Solving its linear-fractional equation gives (4.9). Taking inverse images of the conductance interval proves the claims. \(\square\)

## 5. An exact certificate for the full nonnegative robust region

For \(p\in\mathbb R^2\), introduce the two quadratic polynomials

\[
B_1(r;p)=(a+br)^2-4(\alpha+\beta r)(p_1+rp_2),
\tag{5.1}
\]

\[
B_2(r;p)=r(a+b)^2-4(\alpha r+\beta)(p_1+rp_2).
\tag{5.2}
\]

The notation \(B_i\) is distinct from the quadratic-form matrix \(Q_g\).

### Theorem 5.1. Exact envelope description for downward sets

Assume \(\kappa\mathrel{>}0\). For every \(p\in\mathbb R^2\),

\[
p\in\bigcap_{g\in[\ell,u]}K_g
\quad\Longleftrightarrow\quad
\begin{cases}
p\in K_\ell\cap K_u,\\
B_1(r;p)\ge0&\text{for every }r\in I_1,\\
B_2(r;p)\ge0&\text{for every }r\in I_2.
\end{cases}
\tag{5.3}
\]

**Proof.** By (2.7), the left side means
\(p_1+rp_2\le h_g(r)\) for every \(g\in[\ell,u]\) and every \(r\mathrel{>}0\). Interchange these universal quantifiers. For each fixed normal, Lemma 4.1 says that the least finite right side comes from an endpoint or from a stationary conductance. The endpoint conditions are exactly membership in \(K_\ell\cap K_u\). By Lemma 4.2, the first stationary case occurs exactly for \(r\in I_1\), where (4.3) gives (5.1); its denominator \(4(\alpha+\beta r)\) is strictly positive. The second case similarly gives (5.2) on \(I_2\). Normals for which every support is infinite impose no condition. These arguments prove necessity and sufficiency, including stationary conductances equal to interval endpoints. \(\square\)

The proof minimizes the *individual* support values after interchanging universal quantifiers. It does not use, or imply, an identity between the support of an intersection and the pointwise minimum of its members' support functions. Such an identity is false in general.

### Theorem 5.2. Two endpoint problems and one conditional conic inequality

Let \(\alpha,\beta,a,b\mathrel{>}0\), \(0\mathrel{<}\ell\mathrel{<}u\), and \(p\ge0\).

If \(\kappa=\alpha b-\beta a\mathrel{>}0\), define \(L,U\) by (4.10) and

\[
c=b^2-4\beta p_2,\qquad
e=2ab-4(\alpha p_2+\beta p_1),\qquad
f=a^2-4\alpha p_1.
\tag{5.4}
\]

Then \(p\in R_{[\ell,u]}\) if and only if:

1. \(p\in F_\ell\cap F_u\); and
2. whenever \(c\mathrel{>}0\) and \(L\mathrel{<}-e/(2c)\mathrel{<}U\),

\[
(\alpha p_2-\beta p_1)^2+\kappa(bp_1-ap_2)\le0.
\tag{5.5}
\]

If the condition preceding (5.5) is false, the two endpoint tests suffice for that demand. If \(\kappa=0\), robust feasibility is exactly \(p\in F_\ell\). If \(\kappa\mathrel{<}0\), interchange the two load nodes, equivalently replace \((\alpha,\beta,a,b,p_1,p_2)\) by \((\beta,\alpha,b,a,p_2,p_1)\), and apply the positive-\(\kappa\) case.

**Proof.** First let \(\kappa\mathrel{>}0\). By Lemma 2.1 and Theorem 5.1, robust feasibility is equivalent to the two endpoint conditions and both polynomial tests. The coefficient of \(r^2\) in \(B_2\) is \(-4\alpha p_2\le0\). Thus \(B_2\) is concave, possibly linear, and its minimum on \(I_2\) occurs at an endpoint. At \(r=\rho_2(\ell)\) and \(r=\rho_2(u)\), these inequalities are already implied by the corresponding endpoint membership, by (4.4). This eliminates the entire second stationary branch, including the zero-load case \(p_2=0\).

The remaining polynomial is
\(B_1(r;p)=cr^2+er+f\). Its values at \(L\) and \(U\) are likewise implied by endpoint membership through (4.3). If \(c\le0\), its minimum on \([L,U]\) occurs at an endpoint. If \(c\mathrel{>}0\) but its vertex is outside \((L,U)\), an endpoint is again a minimizer. If its vertex lies strictly inside the interval, the only additional condition is
\(f-e^2/(4c)\ge0\). Expansion gives

\[
e^2-4cf
=16\bigl[(\alpha p_2-\beta p_1)^2+\kappa(bp_1-ap_2)\bigr],
\tag{5.6}
\]

so this condition is exactly (5.5). A vertex at either endpoint has already been checked. This covers all signs of \(c\), zero demand components, and equality in the feasibility inequalities.

If \(\kappa=0\), formulas (4.6) and (4.7) show that \(h_g(r)\) is strictly increasing on its finite domain when \(r\ne1\), and constant when \(r=1\). Its extension by \(+\infty\) is nondecreasing as well. Therefore (2.7) gives \(K_\ell\subseteq K_g\) for every \(g\ge\ell\); Lemma 2.1 proves the claimed reduction to the lower endpoint. Interchanging nodes when \(\kappa\mathrel{<}0\) preserves the circuit equations, nonnegativity, and the uncertainty interval, while reversing the sign of \(\kappa\). \(\square\)

The conic condition is an exact statement about the entire nonnegative robust region of the model, not only about the boundary construction in Section 3. In contrast, (5.3) describes downward sets for arbitrary signed vectors; the exact-feasibility equivalence and the removal of \(B_2\) must not be extended to negative loads without additional arguments.

### Proposition 5.3. Finite exact endpoint tests

For \(p\ge0\) and a fixed \(g\mathrel{>}0\), define

\[
E_g(r)=r[(\beta+g)a^2+g(1+r)ab+r(\alpha+g)b^2]
-4(p_1+rp_2)D_g(r).
\tag{5.7}
\]

Then \(p\in F_g\) if and only if \(E_g(r)\ge0\) at every positive real critical point of \(E_g\). There are at most two such critical points. Thus Theorem 5.2 is a finite algebraic certificate with no conductance grid.

**Proof.** Lemmas 2.1 and 2.3 require \(p_1+rp_2\le h_g(r)\) exactly on the domain \(D_g(r)\mathrel{>}0\). Multiplying by \(4D_g(r)\mathrel{>}0\) there gives \(E_g(r)\ge0\). If \(D_g(r)\le0\), the first term of (5.7) is strictly positive and its second term is nonnegative, because \(p\ge0\). Therefore \(E_g(r)\mathrel{>}0\) automatically outside the finite-support domain, and feasibility is equivalent to \(E_g(r)\ge0\) for every \(r\mathrel{>}0\).

Writing \(C_g=\alpha\beta+(\alpha+\beta)g\), the coefficients are

\[
\begin{aligned}
[r^3]E_g&=g^2p_2,\\
[r^2]E_g&=(\alpha+g)b^2+gab-4p_2C_g+g^2(p_1-2p_2),\\
[r]E_g&=(\beta+g)a^2+gab-4p_1C_g+g^2(p_2-2p_1),\\
[1]E_g&=g^2p_1.
\end{aligned}
\tag{5.8}
\]

In particular \(E_g(0)\ge0\). If \(p_2\mathrel{>}0\), the cubic leading coefficient is positive. If \(p_2=0\), its quadratic coefficient is \((\alpha+g)b^2+gab+g^2p_1\mathrel{>}0\). In both cases \(E_g(r)\to+\infty\) as \(r\to+\infty\). Any negative value on the positive half-line would consequently produce a negative interior minimum, which is a positive critical point. Conversely, nonnegativity on the half-line implies nonnegativity at those points. The derivative has degree at most two. \(\square\)

For rational circuit parameters and rational demands, the critical points and the endpoints in (4.10) are rational or quadratic algebraic numbers. The certificate can therefore be evaluated exactly with fixed-degree algebraic operations. We make no claim here about an optimal bit-complexity bound.

### Example 5.4. An explicit robust region and an endpoint counterexample

Take

\[
\alpha=\beta=a=1,\quad b=\frac32,\quad
G=\left[\frac4{21},\frac12\right].
\tag{5.9}
\]

Equations (4.8) and (4.9) give \(I_1=[2,4]\) and
\(I_2=[52/73,13/17]\). The remaining quadratic is

\[
B_1(r;p)=\left(\frac94-4p_2\right)r^2
+(3-4p_1-4p_2)r+1-4p_1.
\tag{5.10}
\]

Thus, after checking the two endpoint problems, one checks

\[
4(p_2-p_1)^2+3p_1-2p_2\le0
\tag{5.11}
\]

only when \(c=9/4-4p_2\mathrel{>}0\) and the vertex
\(-(3-4p_1-4p_2)/(2c)\) belongs to \((2,4)\). The extra boundary arc is

\[
p(z)=\bigl(z(1-z),z(3/2-z)\bigr),\qquad
\frac23\le z\le\frac7{10}.
\tag{5.12}
\]

Indeed \(p_2-p_1=z/2\), which makes (5.11) an equality. Its uniquely active conductance and supporting normal ratio are

\[
s(z)=\frac{(1-2z)(3/2-2z)}{z(5/2-4z)},\qquad
r(z)=\frac{2z-1}{3/2-2z}.
\tag{5.13}
\]

For a concrete rational example choose \(z=11/16\), so \(s=3/11\),
\(r=3\), and \(p=(55/256,143/256)\). The perturbed demand
\(q=p+(1/200000)\mathbf1\) passes the two endpoint feasibility tests but fails robust feasibility. To see the endpoint statement without numerical root finding, Lemma 6.2 below permits every increment up to \(|g-s|^2/800\). At \(g=4/21\) and \(g=1/2\), the distances are \(19/231\) and \(5/22\), respectively; both squared distances divided by 800 exceed \(1/200000\). At \(g=s\), the supporting linear functional exceeds its maximum by \(4/200000=1/50000\). Equivalently, the left side of (5.11) increases from zero to \(1/200000\mathrel{>}0\). This separates the exact algebraic certificate from an endpoint-only scenario rule.

## 6. The number of scenarios and boundary-ray false acceptance

We use the fixed circuit (5.9). Let
\(Z=[2/3,7/10]\), and use \(p(z),s(z),r(z)\) from (5.12) and (5.13). The map \(s:Z\to G\) is a decreasing bijection, with \(s(2/3)=1/2\) and \(s(7/10)=4/21\); this also follows from Lemma 3.1. Direct differentiation gives

\[
s'(z)=-\frac{40z^2-48z+15}{z^2(8z-5)^2}\mathrel{<}0,
\tag{6.1}
\]

since the numerator has negative discriminant and positive leading coefficient. The ratios satisfy \(2\le r(z)\le4\).

### Lemma 6.1. Exact quadratic support defect

For every \(z\in Z\) and \(g\in G\), abbreviate \(s=s(z)\), \(r=r(z)\). Then \(Q_g(r)\) is positive definite and

\[
h_g(r)-(1,r)\cdot p(z)
=\frac{z^2(r-1)^2(1+r)}{4D_g(r)}(g-s)^2.
\tag{6.2}
\]

**Proof.** Here
\(4D_g(r)=4r+8rg-(r-1)^2g^2\). On the stated ranges,
\(8r-(r-1)^2g\ge16-9/2\mathrel{>}0\), so

\[
4D_g(r)\ge4r\ge8.
\tag{6.3}
\]

The weighted power has value \((1,r)\cdot p(z)\) at \((z,z)\). By (3.2), its gradient there is
\(b_*=z(g-s)(r-1)(1,-1)^T\). Its exact expansion at that point is therefore
\((1,r)\cdot p(z)+b_*^Tw-w^TQ_g(r)w\).
Since the global maximizing voltage in Lemma 2.3 is positive, the support increment is exactly \(b_*^TQ_g(r)^{-1}b_*/4\). Matrix inversion gives
\((1,-1)Q_g(r)^{-1}(1,-1)^T=(1+r)/D_g(r)\), proving (6.2). \(\square\)

### Lemma 6.2. Two-sided bounds on feasible equal increments

For every \(z\in Z\) and \(g\in G\), put \(d_g=|g-s(z)|\). Then

\[
0\le\eta\le\frac{d_g^2}{800}
\quad\Longrightarrow\quad p(z)+\eta\mathbf1\in F_g,
\tag{6.4}
\]

and

\[
p(z)+\eta\mathbf1\in F_g,\quad\eta\ge0
\quad\Longrightarrow\quad \eta\le d_g^2.
\tag{6.5}
\]

In particular, the robust feasible increment on every one of these rays is exactly zero.

**Proof.** The support inequality and (6.2) give

\[
\eta\le\frac{z^2(r-1)^2}{4D_g(r)}d_g^2\le d_g^2,
\]

because \(z^2(r-1)^2\le441/100\mathrel{<}8\) and (6.3) holds. This proves the upper bound globally over all positive-voltage solutions, and gives zero increment at \(g=s(z)\).

For the lower bound, the case \(g=s(z)\) is realized by \((z,z)\). Suppose \(g\ne s(z)\). Write \(A=1-2z\), \(B=3/2-2z\), and \(J=DP_g(z,z)\). By (3.2),

\[
\det J=z(A+B)(s-g),\qquad
J^{-1}\mathbf1=\frac{(B-2zg,A-2zg)^T}{\det J}.
\tag{6.6}
\]

On the given ranges, \(|z(A+B)|\ge1/9\), and both numerator components in (6.6) have absolute value at most \(11/10\). Hence, for \(w=J^{-1}\mathbf1\),
\(\|w\|_\infty\le10/d_g\).
Set \(h=d_g^2/400\) and \(v=z\mathbf1+hw\). The shift has norm at most
\(d_g/40\le13/1680\), so \(v\mathrel{>}0\). The exact quadratic expansion of each component of (2.1) gives

\[
P_g(v)\ge p(z)+\left(h-(1+2g)h^2\|w\|_\infty^2\right)\mathbf1
\ge p(z)+\left(h-2h^2\|w\|_\infty^2\right)\mathbf1.
\]

The coefficient on the right is at least
\(d_g^2/400-200d_g^2/160000=d_g^2/800\).
Thus \(v\) is a positive supersolution for every demand in (6.4). Those demands are nonnegative, so Lemma 2.1 turns each supersolution into an exact positive-voltage solution. The zero robust threshold follows because the equal-voltage demand is feasible for every \(g\), whereas its positive increments are excluded at \(s(z)\). \(\square\)

For a nonempty finite \(S\subset G\), define its covering radius

\[
\rho_G(S)=\max_{s\in G}\min_{g\in S}|s-g|
\tag{6.7}
\]

and its error on the specified boundary-ray family by

\[
\mathcal E(S)=\sup\{\eta\ge0:\exists z\in Z,
\ p(z)+\eta\mathbf1\in F_S\}.
\tag{6.8}
\]

Since the robust threshold is zero on each ray, this quantity measures the largest false-accepted equal increment within this family. Its definition makes no assertion about directions other than \(\mathbf1\), points outside the family, or the Hausdorff distance between full regions.

### Theorem 6.3. Order-sharp scenario-count law

For every nonempty finite \(S\subset G\),

\[
\frac{\rho_G(S)^2}{800}\le\mathcal E(S)\le\rho_G(S)^2.
\tag{6.9}
\]

Let \(\Delta=u-\ell=13/42\). For every integer \(m\ge1\),

\[
\frac{\Delta^2}{3200m^2}
\le\inf_{\substack{S\subset G\\1\le|S|\le m}}\mathcal E(S)
\le\frac{\Delta^2}{4m^2}.
\tag{6.10}
\]

**Proof.** If \(p(z)+\eta\mathbf1\) is feasible at every scenario, (6.5) implies
\(\eta\le\min_{g\in S}|s(z)-g|^2\le\rho_G(S)^2\).
Taking the supremum proves the upper bound. For the lower bound, choose \(s_*\in G\) attaining the maximum in (6.7), which exists by continuity and compactness. There is a unique \(z_*\in Z\) with \(s(z_*)=s_*\). Set \(\eta=\rho_G(S)^2/800\). Then \(\eta\le|g-s_*|^2/800\) for every \(g\in S\), and (6.4) proves simultaneous feasibility at all sampled scenarios.

An interval of length \(\Delta\) covered by \(|S|\) intervals of radius \(\rho_G(S)\) satisfies \(\Delta\le2|S|\rho_G(S)\). Thus \(\rho_G(S)\ge\Delta/(2m)\) when \(|S|\le m\). Conversely, the \(m\) midpoints of equal-length cells have covering radius exactly \(\Delta/(2m)\). Combining these two facts with (6.9) gives (6.10). \(\square\)

The exponent two is sharp in this error measure, while the displayed constants are not claimed optimal. The midpoint construction is optimal for interval covering; (6.9) does not establish that it exactly minimizes \(\mathcal E\). In particular, the result is stronger than the qualitative statement that an omitted scenario matters, but more restricted than a global approximation theorem for the full feasible region.

## 7. A uniform law for small source-voltage mismatch

The previous interval and sources were fixed together. We now keep the conductance interval fixed and allow the sources to approach equality. Take unit feeders and

\[
a=1-\delta,\qquad b=1+\delta,\qquad
0\mathrel{<}\delta\le\frac14,\qquad G_0=[1,2].
\tag{7.1}
\]

For each \(s\in G_0\), let \(t_s\mathrel{>}0\) be the unique positive root of

\[
(1+s)t_s^2+st_s=\delta^2,
\tag{7.2}
\]

and put

\[
z_s=\frac{1+t_s}{2},\qquad
p_s=\bigl(z_s(1-\delta-z_s),\ z_s(1+\delta-z_s)\bigr).
\tag{7.3}
\]

The root exists and is unique because the left side of (7.2) is strictly increasing from zero on the nonnegative half-line. It satisfies

\[
\frac{\delta^2}{3}\le t_s\le\delta^2\le\frac1{16}.
\tag{7.4}
\]

Indeed, (7.2) first gives \(t_s\le\delta^2/s\le\delta^2\); consequently
\(s+(1+s)t_s\le2+3/16\mathrel{<}3\), which proves the lower bound. In particular \(z_s\le17/32\mathrel{<}3/4\le1-\delta\), so \(p_s\mathrel{>}0\). Equal voltages \((z_s,z_s)\) realize \(p_s\) at every conductance.

### Lemma 7.1. An exact identity controlling all voltage branches

Fix \(s,g\in[1,2]\), abbreviate \(t=t_s\), \(z=z_s\), and define

\[
A_0=t+g(1+t),\qquad B_0=2(1+g),\qquad k=1+2g,
\]

\[
L_0=-t+\frac{\delta^2}{A_0}
=\frac{(s-g)(1+t)t}{A_0}.
\tag{7.5}
\]

If \(P_g(x,y)=p_s+\eta\mathbf1\) with \(x,y\mathrel{>}0\) and \(\eta\ge0\), write
\(x=u-w\), \(y=u+w\), and \(h=u-z\). Then \(u\mathrel{>}1/3\),
\(A_0+B_0h\mathrel{>}0\), and

\[
w=\frac{\delta h}{A_0+B_0h},\qquad
\eta=L_0h-K(h)h^2,
\tag{7.6}
\]

where

\[
K(h)=1+\frac{\delta^2B_0}{A_0(A_0+B_0h)}
+\frac{k\delta^2}{(A_0+B_0h)^2}\ge1.
\tag{7.7}
\]

Conversely, if \(A_0+B_0h\mathrel{>}0\) and the voltages defined by \(u=z+h\) and (7.6) are positive, they deliver exactly the common increment in (7.6).

**Proof.** Substitution of \(x=u-w,y=u+w\) into (2.1) gives

\[
P_1+P_2=2u(1-u)+2\delta w-2kw^2,
\tag{7.8}
\]

\[
P_2-P_1=2\delta u+2w[1-2(1+g)u].
\tag{7.9}
\]

The target sum is at least \(2z(1-z)=(1-t^2)/2\ge255/512\). If \(0\mathrel{<}u\le1/3\), completing the square in \(w\) bounds (7.8) by

\[
\frac49+\frac{\delta^2}{2k}
\le\frac49+\frac1{96}
=\frac{131}{288}\mathrel{<}\frac{255}{512},
\]

a contradiction. Thus \(u\mathrel{>}1/3\). Since \(g\ge1\),
\(2(1+g)u-1\mathrel{>}1/3\mathrel{>}0\), and this expression equals \(A_0+B_0h\).
The target difference is \(2\delta z\). Subtracting it in (7.9) and solving for \(w\) gives the first identity (7.6).

Subtract the target's base sum from (7.8) and divide by two. Since \(2z=1+t\), this gives

\[
\eta=-th-h^2+\frac{\delta^2h}{A_0+B_0h}
-\frac{k\delta^2h^2}{(A_0+B_0h)^2}.
\]

Using
\(1/(A_0+B_0h)=1/A_0-B_0h/[A_0(A_0+B_0h)]\)
gives (7.6) and (7.7). Equation (7.2) supplies the second expression in (7.5). The denominators are positive, so \(K(h)\ge1\). Conversely the same identities reconstruct both the required sum and difference, hence each power component, whenever the constructed voltages are positive. \(\square\)

### Lemma 7.2. Uniform fourth-power bounds

For every \(0\mathrel{<}\delta\le1/4\) and every \(s,g\in[1,2]\),

\[
0\le\eta\le\frac{\delta^4|g-s|^2}{648}
\quad\Longrightarrow\quad p_s+\eta\mathbf1\in F_g,
\tag{7.10}
\]

where \(F_g\) is formed from the circuit (7.1). Conversely,

\[
p_s+\eta\mathbf1\in F_g,\quad\eta\ge0
\quad\Longrightarrow\quad\eta\le\delta^4|g-s|^2.
\tag{7.11}
\]

**Proof.** From (7.4),
\(1\le A_0\le35/16\mathrel{<}3\). Equation (7.5) therefore implies

\[
\frac{\delta^2|s-g|}{9}
\le |L_0|\le\frac{17}{16}\delta^2|s-g|.
\tag{7.12}
\]

For any feasible nonnegative increment, Lemma 7.1 yields

\[
\eta=L_0h-K(h)h^2\le L_0h-h^2
\le\frac{L_0^2}{4}
\le\frac{289}{1024}\delta^4|s-g|^2
\le\delta^4|s-g|^2.
\tag{7.13}
\]

The restriction \(u\mathrel{>}1/3\) was derived from every positive-voltage solution, so this upper bound cannot be evaded by another solution branch.

For the lower bound, set \(h=L_0/4\). Because \(|s-g|\le1\) and \(\delta^2\le1/16\),

\[
|h|\le\frac{17}{1024},\qquad
A_0+B_0h\ge1-6\frac{17}{1024}
=\frac{461}{512}\mathrel{>}\frac9{10}.
\tag{7.14}
\]

Use the converse construction in Lemma 7.1. Its voltages are strictly positive, since

\[
u=z+h\ge\frac{495}{1024},\qquad
|w|\le\frac{(1/4)(17/1024)}{9/10}
=\frac{85}{18432}\mathrel{<}u.
\tag{7.15}
\]

The same bounds give

\[
K(h)\le1+\frac{(1/16)6}{9/10}
+\frac{5/16}{(9/10)^2}
=1+\frac5{12}+\frac{125}{324}
=\frac{146}{81}\mathrel{<}2.
\tag{7.16}
\]

The delivered increment thus satisfies

\[
\eta(h)=\frac{L_0^2}{4}-K(h)\frac{L_0^2}{16}
\ge\frac{L_0^2}{8}
\ge\frac{\delta^4|s-g|^2}{648}.
\tag{7.17}
\]

Replace \(h\) by \(\theta h\) for \(0\le\theta\le1\). The denominator and positivity bounds (7.14) and (7.15) continue to hold. The resulting common increment is continuous in \(\theta\), starts at zero, and ends at least at the lower bound in (7.17). The intermediate value theorem supplies every increment in (7.10). If \(g=s\), both bounds are zero and the equal-voltage solution realizes it. \(\square\)

For nonempty finite \(S\subset[1,2]\), define

\[
\mathcal E_\delta(S)=\sup\{\eta\ge0:\exists s\in[1,2],
\ p_s+\eta\mathbf1\in F_S\},
\qquad
\rho_0(S)=\max_{s\in[1,2]}\min_{g\in S}|s-g|.
\tag{7.18}
\]

As in Section 6, every base demand is robust feasible, and (7.11) at \(g=s\) excludes every positive increment from robustness. Hence (7.18) measures false acceptance on exactly this family.

### Theorem 7.3. Joint mismatch and scenario-count law

Uniformly for \(0\mathrel{<}\delta\le1/4\) and nonempty finite \(S\subset[1,2]\),

\[
\frac{\delta^4\rho_0(S)^2}{648}
\le\mathcal E_\delta(S)\le\delta^4\rho_0(S)^2.
\tag{7.19}
\]

Consequently, uniformly for \(0\mathrel{<}\delta\le1/4\) and integers \(m\ge1\),

\[
\frac{\delta^4}{2592m^2}
\le\inf_{\substack{S\subset[1,2]\\1\le|S|\le m}}
\mathcal E_\delta(S)
\le\frac{\delta^4}{4m^2}.
\tag{7.20}
\]

**Proof.** For every accepted increment on the ray indexed by \(s\), (7.11) at each sampled conductance gives
\(\eta\le\delta^4\min_{g\in S}|g-s|^2\).
Taking the supremum gives the upper bound (7.19). Choose \(s_*\) attaining \(\rho_0(S)\). The demand
\(p_{s_*}+\delta^4\rho_0(S)^2\mathbf1/648\)
is feasible at every \(g\in S\) by (7.10), proving the lower bound. The interval has length one. The covering argument used in Theorem 6.3 gives \(\rho_0(S)\ge1/(2m)\) for \(|S|\le m\), and \(m\) equally spaced cell midpoints attain this radius. Substitution yields (7.20). \(\square\)

Thus the order is jointly \(\Theta(\delta^4m^{-2})\) with constants independent of both parameters on the stated domain. Here \(2\delta\) is the source-voltage difference in the chosen normalization. At \(\delta=0\), equation (7.2) gives \(t_s=0\), and all base demands collapse to \((1/4,1/4)\); Theorem 5.2 gives exact reduction to one endpoint. The uniform estimates explain how the finite-scenario obstruction weakens toward that limit, without claiming a global fourth-power law for the whole feasible region.

## 8. A spectral obstruction on general load networks

We now allow any number \(n\ge2\) of load nodes and feeds at only some of them. The matrix and deterministic support ideas are established background [1,2]. Their role here is to identify a scalar label that every finite exact scenario representation must cover. This requirement applies to arbitrary uncertainty families, including families with several uncertain lines.

### 8.1. General network model

Let \(k_i\ge0\), \(\sum_i k_i\mathrel{>}0\), and \(I_f=\{i:k_i\mathrel{>}0\}\). At each fed node \(i\in I_f\), prescribe a source voltage \(V_i\mathrel{>}0\), and set \(c_i=k_iV_i\); set \(c_i=0\) at unfed nodes. No source voltage is assigned or used at an unfed node. Write

\[
K=\operatorname{diag}(k),\qquad C=\operatorname{diag}(c),\qquad
A_\theta=K+L_\theta,\qquad B_\theta=2K+L_\theta.
\tag{8.1}
\]

Here \(\Theta\) is a nonempty scenario set, and each \(L_\theta\) is the weighted Laplacian of a connected undirected load graph on the same nodes. Edge weights are nonnegative, and connectivity refers to positive-weight edges. The data \(K,c\) are common to all scenarios. The network's power map and nonnegative feasible sets are

\[
P_\theta(v)=\operatorname{diag}(v)(c-A_\theta v),\qquad
F_\theta=\{p\in\mathbb R_{\ge0}^n:\exists v\in\mathbb R_{\mathrel{>}0}^n,
\ P_\theta(v)=p\},\qquad R_\Theta=\bigcap_{\theta\in\Theta}F_\theta.
\tag{8.2}
\]

The new notation agrees with the two-load model when \(K=\operatorname{diag}(\alpha,\beta)\) and \(c=(a,b)^T\). The circuit equations immediately give a scenario-independent curve

\[
p(z)=z(c-zk),\qquad P_\theta(z\mathbf1)=p(z),
\tag{8.3}
\]

because \(L_\theta\mathbf1=0\). Throughout Sections 8 and 9 assume

\[
V_-:=\min_{i\in I_f}V_i\mathrel{>}0,\qquad
V_+:=\max_{i\in I_f}V_i\mathrel{<}2V_-.
\tag{8.4}
\]

For \(0\mathrel{<}z\mathrel{<}V_-\), the demands in (8.3) are positive at fed nodes and zero at unfed nodes. More generally \(p(z)\ge0\) for \(0\mathrel{<}z\le V_-\). A finite scenario representation means equality of \(R_\Theta\) with \(\bigcap_{\sigma\in S}F_\sigma\) for one fixed finite \(S\subseteq\Theta\), valid for the whole nonnegative demand domain. The empty intersection, when used, is the nonnegative orthant.

### Lemma 8.1. Grounding and the supersolution bridge

For any connected load Laplacian \(L\) and any scalar \(a\mathrel{>}0\), the matrix \(aK+L\) is positive definite and its inverse is entrywise strictly positive. In particular, for every scenario, if \(q\ge0\) and \(w\mathrel{>}0\) satisfy \(P_\theta(w)\ge q\), then \(q\in F_\theta\).

**Proof.** With graph weights \(w_{ij}=w_{ji}\ge0\),

\[
x^T(aK+L)x=a\sum_i k_ix_i^2+
\sum_{i\mathrel{<}j}w_{ij}(x_i-x_j)^2.
\tag{8.5}
\]

If this is zero, connectivity forces all coordinates equal, and at least one positive \(k_i\) forces their common value to be zero. Hence the matrix is positive definite. To prove positivity of its inverse, let \((aK+L)x=f\ge0\). If \(x\) had a negative minimum at node \(i\), the identity
\(f_i=ak_ix_i+\sum_jw_{ij}(x_i-x_j)\)
would be a sum of nonpositive terms. Nonnegativity of \(f_i\) forces every term to vanish, including \(k_i=0\) and equality of the value at each neighbor. Connectivity propagates the negative minimum to a fed node, where the grounding term is strictly negative, a contradiction. Thus \(x\ge0\). If \(f\ne0\) and some \(x_i=0\), its equation forces every neighbor to vanish; propagation gives \(x=0\), a contradiction. Applying this argument to each coordinate vector proves strict positivity of the inverse.

For the supersolution statement, put \(A=A_\theta\) and \(V^{\mathrm{oc}}=A^{-1}c\mathrel{>}0\). Dividing the power inequality by the positive coordinates of \(w\) gives \(Aw+q/w\le c\). The map
\(T(v)=A^{-1}(c-q/v)\)
is order preserving on \([w,V^{\mathrm{oc}}]\), satisfies \(T(w)\ge w\), and satisfies \(T(V^{\mathrm{oc}})\le V^{\mathrm{oc}}\). It therefore maps that interval into itself. Iteration from \(w\) is increasing and bounded; its limit \(v\ge w\mathrel{>}0\) is a fixed point by continuity and solves \(P_\theta(v)=q\). This argument permits zero components in both \(q\) and \(c\); it makes no assertion for demands with negative components. \(\square\)

### Lemma 8.2. The distinguished positive generalized eigenpair

For each scenario define

\[
z_\theta=\max_{x\ne0}\frac{x^TCx}{x^TB_\theta x}.
\tag{8.6}
\]

This number is positive. There is a unique vector \(\lambda_\theta\mathrel{>}0\), normalized by \(\mathbf1^T\lambda_\theta=1\), with

\[
C\lambda_\theta=z_\theta B_\theta\lambda_\theta,\qquad
J_\theta:=C-z_\theta B_\theta\preceq0,
\qquad\ker J_\theta=\operatorname{span}\{\lambda_\theta\}.
\tag{8.7}
\]

Every strictly positive generalized eigenvector of \((C,B_\theta)\) corresponds to \(z_\theta\). Moreover

\[
z_\theta=
\frac{\sum_{i\in I_f}k_iV_i\lambda_{\theta,i}}
{2\sum_{i\in I_f}k_i\lambda_{\theta,i}}
\in[V_-/2,V_+/2]\subset(0,V_-).
\tag{8.8}
\]

The normalized pair depends continuously on the graph weights and fed-node source voltages wherever the limiting load graph is connected and the same nonempty feed set is retained.

**Proof.** Lemma 8.1 makes \(B_\theta\) positive definite. The quotient in (8.6) is continuous on the unit sphere, hence attains a finite maximum; since \(C\) is nonnegative and nonzero, this maximum is positive. Replacing a maximizing vector by its coordinatewise absolute value leaves its numerator unchanged and cannot increase its denominator, by the graph energy formula. Thus a nonnegative maximizer exists. Differentiation of the quotient gives its generalized eigen-equation. If a coordinate of this nonnegative eigenvector vanished, the equation at that node would force every positive-weight neighbor to vanish. Connectivity would then make the whole vector zero. The maximizer is therefore strictly positive.

The variational inequality proves \(J_\theta\preceq0\). If \(x\in\ker J_\theta\), subtract \(t\lambda_\theta\), where \(t=\min_i x_i/\lambda_{\theta,i}\). The resulting kernel vector is nonnegative and has a zero coordinate. Zero propagation forces it to vanish, proving that the kernel is one-dimensional. If another \(\gamma\mathrel{>}0\) satisfies \(C\gamma=sB_\theta\gamma\), its Rayleigh quotient gives \(s\mathrel{>}0\); symmetry gives
\((z_\theta-s)\gamma^TB_\theta\lambda_\theta=0\).
The scalar \(\gamma^TB_\theta\lambda_\theta=\gamma^TC\lambda_\theta/z_\theta\) is strictly positive, so \(s=z_\theta\). This also establishes normalized uniqueness.

Multiplying the eigen-equation by \(\mathbf1^T\) and using \(\mathbf1^TB_\theta=2k^T\) proves (8.8). To prove continuity along a convergent sequence of admissible data, the ratio in (8.8) bounds the eigenvalues above and away from zero near the limiting data. The normalized nonnegative eigenvectors lie in the compact simplex. Every subsequential limit satisfies the limiting generalized eigen-equation and has sum one. Zero propagation in the limiting connected graph makes the limit strictly positive, and uniqueness identifies the limiting pair. Hence the full sequence converges. \(\square\)

The maximum Rayleigh quotient formulation remains valid when \(C\) is singular. If every node is fed, it is equivalently
\(z_\theta=1/\lambda_{\min}(C^{-1/2}B_\theta C^{-1/2})\).
The latter expression is not used for zero-feed nodes.

### Theorem 8.3. Exactly one zero-margin common-voltage demand per scenario

For a scenario \(\theta\), define

\[
Q_\theta=\frac12\left[
\operatorname{diag}(\lambda_\theta)A_\theta
+A_\theta\operatorname{diag}(\lambda_\theta)\right].
\tag{8.9}
\]

This matrix is positive definite, and for every \(v\in\mathbb R^n\),

\[
\lambda_\theta^TP_\theta(v)
=\lambda_\theta^Tp(z_\theta)
-(v-z_\theta\mathbf1)^TQ_\theta(v-z_\theta\mathbf1).
\tag{8.10}
\]

For any \(z\mathrel{>}0\) satisfying \(p(z)\ge0\), let

\[
\mu_\theta(z)=\sup\{\eta\ge0:p(z)+\eta\mathbf1\in F_\theta\}.
\tag{8.11}
\]

Then

\[
\mu_\theta(z)=0\quad\Longleftrightarrow\quad z=z_\theta.
\tag{8.12}
\]

If \(z\ne z_\theta\), some \(\varepsilon\mathrel{>}0\) makes every increment \(0\le\eta\le\varepsilon\) feasible in (8.11). The demand \(p(z_\theta)\) is robust feasible, but every strictly positive increment is excluded by scenario \(\theta\).

**Proof.** The set in (8.11) contains zero by (8.3). It is bounded: for any feasible increment, square completion in total power gives
\(n\eta\le\mathbf1^TP_\theta(v)=c^Tv-v^TA_\theta v\le c^TA_\theta^{-1}c/4\),
where \(p(z)\ge0\) was used in the first inequality. Thus its supremum is a finite nonnegative real number.

Because \(A_\theta\mathbf1=k\), equation (8.7) gives
\(2z_\theta Q_\theta\mathbf1=\operatorname{diag}(\lambda_\theta)c\).
If \(w_{ij}\) are the scenario's edge weights, direct expansion therefore yields

\[
x^TQ_\theta x=
\sum_{i\mathrel{<}j}\frac{w_{ij}(\lambda_{\theta,i}+\lambda_{\theta,j})}{2}(x_i-x_j)^2
+\sum_i\frac{c_i\lambda_{\theta,i}}{2z_\theta}x_i^2.
\tag{8.13}
\]

Connectivity forces all coordinates of a vector with zero energy to coincide, and at least one positive grounding coefficient forces that common value to be zero. Thus \(Q_\theta\) is positive definite even with zero feeds. The quadratic identity
\(\lambda_\theta^TP_\theta(v)=(\operatorname{diag}(\lambda_\theta)c)^Tv-v^TQ_\theta v\)
and square completion now prove (8.10). Equation (8.3) and (8.8) show that \(p(z_\theta)\ge0\) is realized at every scenario. Adding \(\eta\mathbf1\) raises its weighted power by \(\eta\) under the chosen normalization, so (8.10) excludes every \(\eta\mathrel{>}0\) in scenario \(\theta\). This proves the forward assertion at the distinguished voltage and controls all positive-voltage solutions.

It remains to prove a positive margin at every other admissible \(z\), including values where the Jacobian might have another zero eigenvalue. At common voltage its Jacobian and exact expansion are

\[
J_\theta(z)=C-zB_\theta,\qquad
P_\theta(z\mathbf1+hw)
=p(z)+hJ_\theta(z)w-h^2\operatorname{diag}(w)A_\theta w.
\tag{8.14}
\]

If \(z\mathrel{>}z_\theta\), then
\(J_\theta(z)\preceq-(z-z_\theta)B_\theta\prec0\).
It is invertible, and \(w=J_\theta(z)^{-1}\mathbf1\) gives \(J_\theta(z)w=\mathbf1\mathrel{>}0\).
If \(z\mathrel{<}z_\theta\), then
\(\lambda_\theta^TJ_\theta(z)\lambda_\theta=(z_\theta-z)\lambda_\theta^TB_\theta\lambda_\theta\mathrel{>}0\).
Thus the largest ordinary eigenvalue \(\nu\) of the symmetric matrix \(J_\theta(z)\) is positive. Its off-diagonal entries are nonnegative, with a connected graph. A unit vector maximizing its ordinary Rayleigh quotient may be replaced by its absolute value without decreasing that quotient. The resulting nonnegative eigenvector is strictly positive by zero propagation. It supplies \(w\mathrel{>}0\) with \(J_\theta(z)w=\nu w\mathrel{>}0\).

In either case set \(r=J_\theta(z)w\mathrel{>}0\), \(r_* =\min_i r_i\mathrel{>}0\), and \(M=\max_i|w_i(A_\theta w)_i|\). Choose \(h\mathrel{>}0\) sufficiently small that \(z\mathbf1+hw\mathrel{>}0\) and, if \(M\mathrel{>}0\), \(hM\le r_*/2\). Equation (8.14) implies
\(P_\theta(z\mathbf1+hw)\ge p(z)+(hr_*/2)\mathbf1\).
Every \(p(z)+\eta\mathbf1\), \(0\le\eta\le hr_*/2\), is nonnegative and has this positive supersolution. Lemma 8.1 proves exact feasibility, giving the required positive margin. \(\square\)

The zero-margin statement is stronger than asserting that one common-voltage Jacobian is singular. Other singular generalized eigenvalues below \(z_\theta\) do not create additional zero-margin points. With zero feeds, the base demand can lie on a face of the nonnegative orthant; the proof constructs positive demand increments and does not infer interiority from that base point.

### Theorem 8.4. Necessary spectral covering for exact finite scenarios

For an arbitrary scenario family satisfying (8.1)–(8.4), let \(S\subseteq\Theta\) be finite. If
\(R_\Theta=\bigcap_{\sigma\in S}F_\sigma\), then necessarily

\[
\{z_\theta:\theta\in\Theta\}\subseteq
\{z_\sigma:\sigma\in S\}.
\tag{8.15}
\]

If this inclusion fails, the two domains differ at a strictly positive demand. In particular, an infinite distinguished spectral range precludes every finite original-scenario representation. A range with more than \(m\) values precludes every exact representation using at most \(m\) scenarios.

**Proof.** Choose \(\theta_*\) with \(z_{\theta_*}\ne z_\sigma\) for every \(\sigma\in S\), and let \(p_*=p(z_{\theta_*})\). This is nonnegative and robust feasible by Theorem 8.3. The same theorem gives an \(\varepsilon_\sigma\mathrel{>}0\) for each sampled scenario such that \(p_*+\eta\mathbf1\in F_\sigma\) for every \(0\le\eta\le\varepsilon_\sigma\). For nonempty \(S\), choose a positive \(\eta\) no larger than their finite minimum. For empty \(S\), choose any positive \(\eta\). Then \(p_*+\eta\mathbf1\) is a strictly positive demand accepted by all sampled scenarios, while (8.10) at \(\theta_*\) excludes it from robustness. This proves (8.15) and the stated cardinality consequences. \(\square\)

No continuity, compactness, or finite-dimensional parameterization of \(\Theta\) was used. The condition is necessary, not sufficient: a constant distinguished spectral value makes this particular obstruction silent and does not establish finite representability of the whole robust region.

### Theorem 8.5. A single-edge constant-or-strictly-decreasing dichotomy

Let \(\xi=e_i-e_j\), \(i\ne j\), and

\[
L_g=L_0+g\xi\xi^T,\qquad g\mathrel{>}0,
\tag{8.16}
\]

where \(L_0\) is a nonnegative weighted Laplacian and the graph of \(L_0+\xi\xi^T\) is connected. Write \(z_g,\lambda_g\) for the pair in Lemma 8.2 and \(\vartheta_g=\xi^T\lambda_g\). Exactly one of the following alternatives holds:

1. Some \(g_0\mathrel{>}0\) satisfies \(\vartheta_{g_0}=0\). Then \(z_g=z_{g_0}\), \(\lambda_g=\lambda_{g_0}\), and \(\vartheta_g=0\) for every \(g\mathrel{>}0\).
2. The value \(\vartheta_g\) is nonzero for every \(g\mathrel{>}0\). Then \(z_g\) is continuously differentiable and strictly decreasing on \((0,\infty)\). On every nondegenerate compact positive conductance interval, no finite original-scenario set represents the full nonnegative robust region.

In the second alternative, \(C-z_gB_h\) is invertible for every \(h\ne g\). For either alternative,

\[
z_h-z_g=-\frac{z_hz_g(h-g)\vartheta_h\vartheta_g}
{\lambda_h^TC\lambda_g},\qquad
z'_g=-\frac{z_g^2\vartheta_g^2}{\lambda_g^TC\lambda_g}.
\tag{8.17}
\]

**Proof.** If \(\vartheta_{g_0}=0\), then
\(B_h\lambda_{g_0}=B_{g_0}\lambda_{g_0}+(h-g_0)\xi\vartheta_{g_0}=B_{g_0}\lambda_{g_0}\)
for every \(h\mathrel{>}0\). The same positive pair solves every generalized eigen-equation, and normalized uniqueness in Lemma 8.2 proves the first alternative. If this never occurs, every \(\vartheta_g\) is nonzero.

In the latter case let \((C-z_gB_h)x=0\) for \(h\ne g\). Because
\(C-z_gB_h=J_g-z_g(h-g)\xi\xi^T\), multiplication by \(\lambda_g^T\) gives \(\xi^Tx=0\). Thus \(J_gx=0\), making \(x\) a multiple of \(\lambda_g\). Taking its inner product with \(\xi\) forces that multiple to be zero. The matrix is therefore invertible.

The Rayleigh quotient (8.6) is nonincreasing as conductance increases: its numerator is nonnegative, while its denominator increases by \((h-g)(\xi^Tx)^2\) for \(h\mathrel{>}g\). Thus \(z_h\le z_g\). Equality would make \(C-z_gB_h\) singular, contrary to the preceding paragraph. Hence the decrease is strict. By Lemma 8.2 it is continuous, so its range on every nondegenerate positive interval is infinite. Theorem 8.4 proves the asserted obstruction.

For the identities, write \(T=\lambda_h^TC\lambda_g\mathrel{>}0\). Symmetry of the two generalized eigen-equations gives
\(T=z_g\lambda_h^TB_g\lambda_g=z_h\lambda_h^TB_h\lambda_g\).
Substituting \(B_h=B_g+(h-g)\xi\xi^T\) and rearranging proves the first identity in (8.17). Divide by \(h-g\) and let \(h\to g\); continuity of the normalized pair gives the displayed derivative. Its expression is continuous because the denominator is positive, proving continuous differentiability. In the second alternative, \(\vartheta_g\) has a constant sign by continuity, and both \(|\vartheta_g|\) and \(-z'_g\) have positive minima on each compact positive interval. \(\square\)

Thus one nonzero eigenvector difference checks the nonconstant alternative for the entire positive conductance axis. Equal fed-source voltages give the constant pair \(z=V/2\), \(\lambda=\mathbf1/n\). Neither this example nor the constant alternative is used to infer a sufficient condition for a finite representation of a general network's entire robust region.

### Proposition 8.6. Any prescribed edge can be active with arbitrarily close source voltages

Fix any connected weighted anchor graph, any prescribed edge \(\{i,j\}\) with anchor conductance \(g_0\mathrel{>}0\), any strictly positive feed vector \(k\), and any \(z_0\mathrel{>}0\). Keep the other edge weights fixed. Let \(w_{rs}\) be the anchor weights, and define

\[
\mathcal D=\frac{\sum_{r\ne i}w_{ir}}{k_i}\mathrel{>}0,
\qquad
\mathcal M=\max_{r\ne i}\frac{w_{ri}}{k_r}\mathrel{>}0.
\]

For \(\varepsilon\mathrel{>}0\), set

\[
\lambda^0=\mathbf1+\varepsilon e_i,\qquad
c_r=z_0\frac{(B_{g_0}\lambda^0)_r}{\lambda_r^0},\qquad
V_r=\frac{c_r}{k_r}.
\tag{8.18}
\]

If \(0\mathrel{<}\varepsilon\mathrel{<}2/(\mathcal D+2\mathcal M)\), these source voltages are positive, satisfy (8.4), and place the specified edge family in Theorem 8.5's nonconstant alternative. For every prescribed \(0\mathrel{<}\chi\mathrel{<}1\), the stronger bound

\[
0\mathrel{<}\varepsilon\mathrel{<}
\frac{2\chi}{\mathcal D+(1+\chi)\mathcal M}
\tag{8.19}
\]

ensures \(V_+/V_-\mathrel{<}1+\chi\). For these fixed source data, finite-scenario impossibility holds on every nondegenerate positive interval for the prescribed edge.

**Proof.** Since \(B_{g_0}\mathbf1=2k\), evaluation of (8.18) gives

\[
V_i=2z_0+\frac{z_0\varepsilon\mathcal D}{1+\varepsilon},\qquad
V_r=2z_0-z_0\varepsilon\frac{w_{ri}}{k_r}\quad(r\ne i).
\tag{8.20}
\]

Hence \(V_+=V_i\) and \(V_-=z_0(2-\varepsilon\mathcal M)\). The first bound on \(\varepsilon\) implies \(\varepsilon\mathcal M\mathrel{<}1\), ensuring positivity, and
\(\varepsilon\mathcal D/(1+\varepsilon)+2\varepsilon\mathcal M\le\varepsilon(\mathcal D+2\mathcal M)\mathrel{<}2\),
which proves \(V_+\mathrel{<}2V_-\). The stronger bound (8.19) similarly yields
\(V_+/V_-\le(2+\varepsilon\mathcal D)/(2-\varepsilon\mathcal M)\mathrel{<}1+\chi\).
By construction, \(C\lambda^0=z_0B_{g_0}\lambda^0\), with both \(c\) and \(\lambda^0\) strictly positive. Lemma 8.2 identifies this as the distinguished pair up to normalization. Its difference across the prescribed edge is \((e_i-e_j)^T\lambda^0=\varepsilon\ne0\), so Theorem 8.5 applies on the whole positive axis. Finally (8.20) converges to the equal-source vector \(2z_0\mathbf1\) as \(\varepsilon\downarrow0\). \(\square\)

### Proposition 8.7. One source choice can activate all edges separately

Fix a connected weighted anchor graph \(L_*\), strictly positive feeds, and \(z_0\mathrel{>}0\). Choose a nonnegative vector \(r\) with pairwise distinct entries, and put

\[
H=\max_i\frac{|(L_*r)_i|}{k_i}\mathrel{>}0,\qquad
\lambda^0=\mathbf1+\varepsilon r,\qquad
c_i=z_0\frac{((2K+L_*)\lambda^0)_i}{\lambda_i^0}.
\tag{8.21}
\]

For any \(0\mathrel{<}\chi\mathrel{<}1\), choosing
\(0\mathrel{<}\varepsilon\mathrel{<}2\chi/[(2+\chi)H]\)
gives positive source voltages with \(V_+/V_-\mathrel{<}1+\chi\). With this one source choice, varying any edge individually over positive conductances, while all other weights stay at their anchor values, satisfies the nonconstant alternative of Theorem 8.5.

**Proof.** Connectivity gives \(\ker L_* =\operatorname{span}\{\mathbf1\}\). Since \(r\) is nonconstant, \(L_*r\ne0\), proving \(H\mathrel{>}0\). The construction gives

\[
V_i=2z_0+
\frac{z_0\varepsilon(L_*r)_i}{k_i(1+\varepsilon r_i)},\qquad
|V_i-2z_0|\le z_0\varepsilon H.
\tag{8.22}
\]

The stipulated bound on \(\varepsilon\) ensures positivity and
\(V_+/V_-\le(2+\varepsilon H)/(2-\varepsilon H)\mathrel{<}1+\chi\).
At the anchor, \((z_0,\lambda^0)\) is the positive distinguished pair up to normalization. For every edge \(\{i,j\}\), its vector difference is \(\varepsilon(r_i-r_j)\ne0\). Applying Theorem 8.5 separately to each edge proves the result. \(\square\)

These constructions are not confined to isolated source vectors. Lemma 8.2 and the strict inequalities show that nonzero anchor eigenvector differences and the source-ratio bound persist in sufficiently small neighborhoods of the source vector. There are finitely many edges, so in Proposition 8.7 a single neighborhood can preserve all their differences simultaneously. Such nonempty open sets can be chosen arbitrarily close to equal-source operation. The construction requires positive feeds at every node; Theorems 8.3–8.5 do not.

### Corollary 8.8. Several uncertain lines and unrestricted finite samples

Let \(\Theta=\prod_{e\in E}[\ell_e,u_e]\) be a box of edge conductances on a fixed connected load topology, with \(0\mathrel{<}\ell_e\le u_e\). Suppose some coordinate interval is nondegenerate and its corresponding edge eigenvector difference is nonzero at one point of an admissible coordinate slice. Then no finite subset of the whole box represents \(R_\Theta\). The candidate samples may lie anywhere in the box, not only on that slice.

For every such prescribed box with at least one nondegenerate coordinate, positive feeds at all nodes, and every \(0\mathrel{<}\chi\mathrel{<}1\), there exist source voltages with \(V_+/V_-\mathrel{<}1+\chi\) for which this whole-box obstruction holds.

**Proof.** Hold all coordinates except the indicated edge at their slice values. By Theorem 8.5 the distinguished eigenvalue varies strictly along its nondegenerate interval. The spectral range of the whole box is therefore infinite. Theorem 8.4 excludes every finite subset of that box without any restriction on where its samples lie. For the constructive assertion, choose an anchor in the box and apply Proposition 8.7. Every anchor edge difference is nonzero, so any nondegenerate coordinate interval provides the required slice. \(\square\)

The sources in this corollary are chosen for the prescribed box through an anchor within it. We do not assert that a source vector chosen at an external anchor activates every possible box simultaneously. We also do not derive a multivariate sampling rate from this qualitative result.

### Example 8.9. A three-load rational certificate

Consider a path of three load nodes with unit feeds, fixed edge conductance \(g_{23}=1\), uncertain \(g=g_{12}\in[1/2,3/2]\), and source voltages

\[
c=\left(\frac{23}{11},\frac{19}{10},2\right)^T,\qquad
p=\left(\frac{12}{11},\frac9{10},1\right)^T.
\tag{8.23}
\]

At the anchor \(s=1\), the common voltage is \(z_s=1\), and a positive supporting normal before normalization is
\(\widehat\lambda=(11/10,1,1)^T\). The associated quadratic-form matrix is

\[
\widehat Q=\begin{pmatrix}
11/5&-21/20&0\\
-21/20&3&-1\\
0&-1&2
\end{pmatrix}.
\tag{8.24}
\]

Its leading principal minors are \(11/5\), \(2199/400\), and \(1759/200\), so it is positive definite. Directly, \(2\widehat Q\mathbf1=\operatorname{diag}(\widehat\lambda)c\). Thus square completion gives
\(\widehat\lambda^TP_1(v)\le\widehat\lambda^Tp\)
for every real voltage vector.

Set \(\eta=1/20000000\) and \(h=2\eta=1/10000000\). The demand \(q=p+\eta\mathbf1\) is feasible at both interval endpoints. An exact certificate is \(v_g=\mathbf1+hu_g\), where \(u_g=DP_g(\mathbf1)^{-1}\mathbf1\). Direct matrix multiplication gives:

| \(g\) | \(u_g\) | \(\operatorname{diag}(u_g)A_gu_g\) |
|:--|:--|:--|
| \(1/2\) | \((352,290,289)^T\) | \((134816,75400,83232)^T\) |
| \(3/2\) | \((-1012,-950,-951)^T\) | \((1118260,813200,905352)^T\) |

The voltages are positive because \(1-1012h\mathrel{>}0\). The exact expansion
\(P_g(v_g)=p+h\mathbf1-h^2\operatorname{diag}(u_g)A_gu_g\)
and \(1118260h\mathrel{<}1/2\) imply \(P_g(v_g)\ge p+(h/2)\mathbf1=q\). Lemma 8.1 proves exact endpoint feasibility. At \(g=1\), however,
\(\widehat\lambda^T(q-p)=31/200000000\mathrel{>}0\),
contradicting the global support inequality. This is a strictly positive three-load witness separating endpoint acceptance from robustness, with all arithmetic specified independently of numerical root solving.

## 9. General-network sampling along the common-voltage rays

This section fixes the feed data and varies one specified load-to-load edge. Use the network notation of Section 8, with

\[
L_g=L_0+g\xi\xi^T,\qquad \xi=e_i-e_j,\qquad
G=[g_-,g_+]\subset(0,\infty),\qquad
\Delta_G=g_+-g_-\mathrel{>}0.
\tag{9.1}
\]

The full load graph is connected for \(g\in G\); the fixed graph of \(L_0\) need not be connected, so the variable edge may be a bridge. At least one node is fed, \(k\ge0\), and the positive source voltages at fed nodes satisfy \(V_+\mathrel{<}2V_-\). Normalize the principal vectors by \(\mathbf1^T\lambda_s=1\), and write

\[
C\lambda_s=z_sB_s\lambda_s,\qquad
v_s=z_s\mathbf1,\qquad
p_s=z_s(c-z_sk),\qquad J_s=C-z_sB_s,
\qquad \vartheta_s=\xi^T\lambda_s.
\tag{9.2}
\]

We assume \(\vartheta_{s_0}\ne0\) at one \(s_0\in G\). Theorem 8.5 makes this equivalent to \(\vartheta_s\ne0\) throughout \(G\). These assumptions permit zero entries of \(k,c\), and hence zero baseline demands at unfed nodes. They do not impose dynamical stability, current limits, or voltage limits.

### Lemma 9.1. Exact inverse residue and a uniform bound

For fixed \(s\in G\), the Jacobian at \(v_s\) in scenario \(g\) is

\[
J_g(v_s)=J_s-z_s(g-s)\xi\xi^T.
\tag{9.3}
\]

It is invertible whenever \(g\ne s\). Let \(J_s^\dagger\) denote the symmetric inverse on \(\lambda_s^\perp\), extended by zero on its kernel, and define

\[
y_s=J_s^\dagger\left(\mathbf1-\frac{\xi}{\vartheta_s}\right),\qquad
w_s=y_s-\frac{\xi^Ty_s}{\vartheta_s}\lambda_s.
\tag{9.4}
\]

Then

\[
J_g(v_s)^{-1}\mathbf1
=w_s-\frac{\lambda_s}{z_s\vartheta_s^2(g-s)}.
\tag{9.5}
\]

In particular there is a specified finite constant \(M_G\) such that

\[
|g-s|\,\|J_g(v_s)^{-1}\mathbf1\|_\infty\le M_G
\quad(s,g\in G,\ g\ne s).
\tag{9.6}
\]

**Proof.** The quadratic map in (8.2) gives (9.3) directly. If \(J_g(v_s)x=0\), multiply by \(\lambda_s^T\). Since \(z_s\mathrel{>}0\), \(g-s\ne0\), and \(\vartheta_s\ne0\), the result forces \(\xi^Tx=0\). It follows that \(J_sx=0\), so \(x\) is a multiple of \(\lambda_s\) by Lemma 8.2. The same nonzero \(\vartheta_s\) then forces \(x=0\).

For the equation \(J_g(v_s)x=\mathbf1\), the same multiplication gives
\(\xi^Tx=-1/[z_s(g-s)\vartheta_s]\). Substitution into (9.3) yields
\(J_sx=\mathbf1-\xi/\vartheta_s\), whose right side is orthogonal to \(\lambda_s\) because \(\lambda_s^T\mathbf1=1\). Thus \(x=y_s+t\lambda_s\). Solving for \(t\) from the preceding scalar identity gives (9.5).

For explicit constants, set

\[
z_* =\min_{s\in G}z_s\mathrel{>}0,\qquad
z^*=\max_{s\in G}z_s,\qquad
\vartheta_* =\min_{s\in G}|\vartheta_s|\mathrel{>}0,\qquad
\vartheta^*=\max_{s\in G}|\vartheta_s|\le1,
\tag{9.7}
\]

\[
\gamma_* =\min_{s\in G}\lambda_2(-J_s)\mathrel{>}0.
\tag{9.8}
\]

The eigenvalues of \(-J_s\) are ordered increasingly; the first is zero and the second is positive. Simplicity of the kernel, continuity, and compactness justify all positive minima. With Euclidean and maximum vector norms, define

\[
Y_G=\frac{\sqrt n+\sqrt2/\vartheta_*}{\gamma_*},\qquad
M_G=\frac1{z_*\vartheta_*^2}
+\Delta_GY_G\left(1+\frac{\sqrt2}{\vartheta_*}\right).
\tag{9.9}
\]

The normalization gives \(\|\lambda_s\|_2,\|\lambda_s\|_\infty\le1\), and \(\|\xi\|_2=\sqrt2\). Also \(\|J_s^\dagger\|_2\le1/\gamma_*\). Consequently \(\|y_s\|_2\le Y_G\) and \(\|w_s\|_\infty\le Y_G(1+\sqrt2/\vartheta_*)\). Multiplying (9.5) by \(|g-s|\le\Delta_G\) proves (9.6) with (9.9). \(\square\)

### Proposition 9.2. A uniform lower feasibility margin

Let \(\|\cdot\|_\infty\) also denote the induced maximum row-sum matrix norm, and define

\[
A_* =\max_{g\in G}\|A_g\|_\infty\mathrel{>}0,\qquad
\tau_G=\min\left\{\frac1{2A_*M_G^2},\frac{z_*}{2M_G\Delta_G}\right\},
\qquad c_{\mathrm{low}}=\frac{\tau_G}{2}\mathrel{>}0.
\tag{9.10}
\]

For all \(s,g\in G\),

\[
0\le\eta\le c_{\mathrm{low}}|g-s|^2
\quad\Longrightarrow\quad p_s+\eta\mathbf1\in F_g.
\tag{9.11}
\]

**Proof.** If \(g=s\), the only allowed increment is zero and the common-voltage realization suffices. Otherwise let \(d=g-s\),
\(x=J_g(v_s)^{-1}\mathbf1\), \(t=\tau_Gd^2\), and \(u=v_s+tx\). By (9.6),
\(\|tx\|_\infty\le\tau_GM_G|d|\le z_*/2\); hence \(u\ge(z_*/2)\mathbf1\mathrel{>}0\). The exact quadratic expansion is

\[
P_g(v_s+tx)=p_s+t\mathbf1-t^2\operatorname{diag}(x)A_gx.
\tag{9.12}
\]

Each coordinate of the last term has absolute value at most
\(t^2A_*\|x\|_\infty^2\le\tau_G^2A_*M_G^2d^2\le(\tau_G/2)d^2\).
Therefore \(P_g(u)\ge p_s+c_{\mathrm{low}}d^2\mathbf1\ge p_s+\eta\mathbf1\). The target is nonnegative, including at unfed nodes, so Lemma 8.1 gives an exact positive-voltage solution. For a positive increment all its demand coordinates are strictly positive. \(\square\)

The graph gives \(A_*\) without a feasibility search. If \(d_a^0\) is node \(a\)'s weighted degree in \(L_0\), then

\[
A_* =\max_a\left[k_a+2d_a^0+2g_+\mathbf1_{\{a=i\text{ or }a=j\}}\right].
\tag{9.13}
\]

### Proposition 9.3. A uniform upper margin controlling every solution

Define

\[
Q_g(\lambda)=\frac12\left[\operatorname{diag}(\lambda)A_g
+A_g\operatorname{diag}(\lambda)\right],\qquad
q_* =\min_{s\in G}\lambda_{\min}(Q_s(\lambda_s))\mathrel{>}0,
\tag{9.14}
\]

\[
\varepsilon_G=\min\{\Delta_G,q_*/4\}\mathrel{>}0,\qquad
B_{\mathrm{pow}}=\frac{c^TA_{g_-}^{-1}c}{4n}\mathrel{>}0,
\]

\[
C_G=\max\left\{
\frac{(z^*)^2(\vartheta^*)^2}{q_*},\;
\frac{B_{\mathrm{pow}}}{\varepsilon_G^2}
\right\}\mathrel{<}\infty.
\tag{9.15}
\]

For all \(s,g\in G\) and all \(\eta\ge0\),

\[
p_s+\eta\mathbf1\in F_g
\quad\Longrightarrow\quad\eta\le C_G|g-s|^2.
\tag{9.16}
\]

**Proof.** Theorem 8.3 proves \(Q_s(\lambda_s)\) positive definite, including with zero feeds, by its connected weighted graph energy and nonzero grounding terms. Continuity and compactness therefore give the positive number \(q_*\). For fixed \(s\),

\[
Q_g(\lambda_s)=Q_s(\lambda_s)+(g-s)R_s,\qquad
R_s=\frac12\left[\operatorname{diag}(\lambda_s)\xi\xi^T
+\xi\xi^T\operatorname{diag}(\lambda_s)\right],
\quad\|R_s\|_2\le2.
\tag{9.17}
\]

Thus \(Q_g(\lambda_s)\succeq(q_*/2)I\) whenever \(|g-s|\le\varepsilon_G\). The gradient of \(\lambda_s^TP_g\) at \(v_s\) is

\[
r_{g,s}=J_g(v_s)^T\lambda_s
=-z_s(g-s)\vartheta_s\xi.
\tag{9.18}
\]

The quadratic expansion and square completion over all real voltages give

\[
\sup_{v\in\mathbb R^n}\lambda_s^TP_g(v)
=\lambda_s^Tp_s+\frac14r_{g,s}^TQ_g(\lambda_s)^{-1}r_{g,s}.
\tag{9.19}
\]

Any positive-voltage realization of \(p_s+\eta\mathbf1\) must obey this unrestricted upper bound. Since \(\lambda_s^T\mathbf1=1\), \(\|\xi\|_2^2=2\), and \(\|Q_g(\lambda_s)^{-1}\|_2\le2/q_*\), it follows that

\[
\eta\le\frac{(z^*)^2(\vartheta^*)^2}{q_*}|g-s|^2
\quad\text{when }|g-s|\le\varepsilon_G.
\tag{9.20}
\]

In particular the diagonal \(g=s\) excludes all positive increments. This argument controls every positive-voltage solution, rather than only a local solution branch.

For more distant scenario pairs, \(Q_g(\lambda_s)\) need not remain positive definite. Instead, complete the square in total power:

\[
\mathbf1^TP_g(v)=c^Tv-v^TA_gv
\le\frac14c^TA_g^{-1}c
\le\frac14c^TA_{g_-}^{-1}c.
\tag{9.21}
\]

The last inequality follows from \(A_g=A_{g_-}+(g-g_-)\xi\xi^T\succeq A_{g_-}\succ0\); for example, conjugate by \(A_{g_-}^{-1/2}\) and invert the resulting positive matrix. Since \(p_s\ge0\), feasibility gives \(\eta\le B_{\mathrm{pow}}\). If \(|g-s|\ge\varepsilon_G\), this implies
\(\eta\le(B_{\mathrm{pow}}/\varepsilon_G^2)|g-s|^2\).
Combining this with (9.20) proves (9.16), including both the diagonal and the boundary between the two estimates. \(\square\)

### Theorem 9.4. General-network optimal scenario-count order

Set \(c_G=\min\{c_{\mathrm{low}},C_G\}\mathrel{>}0\). For every nonempty finite \(S\subset G\), define

\[
\rho_G(S)=\max_{s\in G}\min_{g\in S}|s-g|,
\qquad
\mathcal E_G(S)=\sup\{\eta\ge0:\exists s\in G,
\ p_s+\eta\mathbf1\in F_g\text{ for every }g\in S\}.
\tag{9.22}
\]

Then

\[
c_G\rho_G(S)^2\le\mathcal E_G(S)\le C_G\rho_G(S)^2.
\tag{9.23}
\]

For every integer \(m\ge1\),

\[
\frac{c_G\Delta_G^2}{4m^2}
\le\inf_{\substack{S\subset G\\1\le|S|\le m}}\mathcal E_G(S)
\le\frac{C_G\Delta_G^2}{4m^2}.
\tag{9.24}
\]

**Proof.** The map \(s\mapsto\min_{g\in S}|s-g|\) is continuous and has a maximizer \(s_*\) on the compact interval. Proposition 9.2 makes
\(p_{s_*}+c_G\rho_G(S)^2\mathbf1\)
feasible at every scenario in \(S\), proving the lower bound (9.23). Conversely, Proposition 9.3 applied to every \(g\in S\) bounds any accepted increment based at \(p_s\) by
\(C_G\min_{g\in S}|s-g|^2\le C_G\rho_G(S)^2\). Taking the supremum proves the upper bound.

To cover an interval of length \(\Delta_G\) by at most \(m\) radius-\(\rho\) intervals requires \(2m\rho\ge\Delta_G\). The scenario set consisting of the \(m\) equally spaced cell midpoints has radius exactly \(\Delta_G/(2m)\). Substitution into (9.23) proves (9.24). \(\square\)

All constants have been specified by fixed network data and extrema of continuous finite-dimensional spectral quantities on \(G\). They do not depend on the sampling set or its size. They may deteriorate as grounding, a spectral gap, or the edge contrast \(\vartheta_*\) tends to zero. The theorem therefore establishes a fixed-network \(\Theta(m^{-2})\) law, without asserting a source-mismatch rate uniform across networks. The separate \(\delta^4\) law in Theorem 7.3 retains its stated two-load assumptions.

Every \(p_s\) is robust feasible, while Proposition 9.3 at \(g=s\) excludes every positive increment. Thus (9.22) is a false-acceptance measure precisely on the specified common-voltage rays. With zero feeds the base demand lies on a coordinate face, and we have constructed positive increments directly instead of calling that base demand an interior point of the nonnegative feasible set. No Hausdorff estimate for the full feasible regions follows from (9.24).

If both interval endpoints must be sampled, the optimal covering radius with at most \(m\ge2\) scenarios is \(\Delta_G/[2(m-1)]\): the largest gap between successive ordered samples is at least \(\Delta_G/(m-1)\), and an equally spaced endpoint grid attains equality. Equation (9.23) gives the corresponding bounds with \(m\) replaced by \(m-1\). This is a distinct sampling convention.

## 10. Interpretation, reproducibility, and limitations

The exact certificate and finite-scenario obstruction address different mathematical questions. Theorem 8.4 requires every exact scenario family to cover the distinguished spectral range; Theorem 8.5 makes that range infinite for an active uncertain edge. In the two-load circuit, Theorem 5.2 eliminates the uncertain parameter analytically, leaving a demand-dependent decision about whether a conic inequality is active. The resulting envelope constraint need not come from any fixed scenario. Thus finite algebraic certification can coexist with failure of every fixed finite original-scenario representation.

The two stationary branches have different roles. Equal load voltages produce the active envelope that survives in the nonnegative robust region. The branch with \(v_1=rv_2\) is present in the support minimization, but its quadratic test is concave in the normal ratio for nonnegative demands. Its endpoint values therefore imply the entire test. Removing this branch uses demand nonnegativity, rather than a stability selection or an informal claim that it is physically irrelevant.

The common-voltage construction gives the general results a specific geometric meaning. Each scenario has one distinguished zero-margin parameter on a power curve shared by all scenarios. Theorem 8.3 proves that every other admissible parameter on that curve has a positive equal-increment margin, even if its Jacobian has a different zero eigenvalue. This is why covering spectral values is necessary, and why selecting finitely many points elsewhere in a multiline box cannot remove the obstruction created by a nonconstant coordinate slice. The result remains a necessary condition; a constant spectrum does not settle the exact representation question for other parts of the robust boundary.

The quantitative statements are deliberately formulated on specified rays. They provide explicit false-accepted demand increments and control those same increments from above. They neither estimate every possible error direction nor identify a Hausdorff distance between \(F_S\) and \(R_G\). In Section 9 the first-order pole of the cross-scenario Jacobian inverse yields a quadratic lower margin through an exact supersolution. A local uniform support bound and a global total-power bound jointly control every voltage solution from above. The constants depend on the fixed network and interval, and can deteriorate when the edge eigenvector difference, grounding, or spectral gaps become small. The jointly uniform fourth-power source-mismatch factor in Theorem 7.3 belongs to its special two-load family. It is not a consequence of the general-network constants.

The accompanying calculations can be reproduced from the circuit equations. Symbolic checks of the support identities, conductance derivatives, stationary substitutions, conic discriminant, endpoint cubic, transformed identity (7.6), and inverse residue (9.5) are useful safeguards against algebraic transcription errors. The rational certificates in Examples 5.4 and 8.9 can be checked directly. Numerical comparisons between the two-load certificate and positive-root power-flow solves, or spectral checks on larger graphs, test implementation consistency. Such finite checks do not establish continuum claims or replace the proofs. The manuscript does not claim formal verification, completion of a proof-assistant development, or external peer review.

The exact conic certificate covers two loads, positive feeds to fixed-voltage sources, and one uncertain line. The general spectral results allow arbitrary connected load graphs and any nonempty feed placement, but impose (8.4) to keep the common-voltage witnesses nonnegative. The arbitrary-topology source constructions require a positive feed at every node. The general sampling theorem additionally requires one active uncertain edge and a fixed compact positive interval. Extending the finite algebraic certificate to larger graphs, establishing sufficient conditions for finite representations when the spectral obstruction vanishes, and obtaining full-region geometric error estimates require further arguments. No statement here concerns transient converter stability or additional operational limits.

The literature comparison is also limited by source availability. Later studies concern bidirectional traction-system power flow [5] and microgrids with distributed control [6]. Only their official abstracts and bibliographic records were available for this draft. The discussion of the general discretization background in [8] likewise uses its publisher's abstract, rather than importing an unread technical theorem. These records identify related questions but do not establish absence of overlap in full technical results. No exhaustive priority claim is made from a negative search result.

## References

[1] M. Jeeninga, C. De Persis, and A. van der Schaft, “DC Power Grids With Constant-Power Loads—Part I: A Full Characterization of Power Flow Feasibility, Long-Term Voltage Stability, and Their Correspondence,” *IEEE Transactions on Automatic Control*, vol. 68, no. 1, pp. 2–17, 2023. DOI: [10.1109/TAC.2022.3157076](https://doi.org/10.1109/TAC.2022.3157076). Author preprint: [arXiv:2010.01076](https://arxiv.org/abs/2010.01076).

[2] M. Jeeninga, C. De Persis, and A. van der Schaft, “DC Power Grids With Constant-Power Loads—Part II: Nonnegative Power Demands, Conditions for Feasibility, and High-Voltage Solutions,” *IEEE Transactions on Automatic Control*, vol. 68, no. 1, pp. 18–30, 2023. DOI: [10.1109/TAC.2022.3176808](https://doi.org/10.1109/TAC.2022.3176808). Author preprint: [arXiv:2011.09333](https://arxiv.org/abs/2011.09333).

[3] M. Jeeninga, “Braess' paradox for power flow feasibility and parametric uncertainties in DC power grids with constant-power loads,” *Systems & Control Letters*, vol. 161, article 105146, 2022. DOI: [10.1016/j.sysconle.2022.105146](https://doi.org/10.1016/j.sysconle.2022.105146). Author manuscript: [jeeninga2022a.pdf](https://markjeeninga.github.io/preprints/jeeninga2022a.pdf).

[4] M. Jeeninga, “On the Distance to Infeasibility in DC Power Grids with Constant-Power Loads,” in *2024 European Control Conference (ECC)*, 2024. DOI: [10.23919/ECC64448.2024.10591053](https://doi.org/10.23919/ECC64448.2024.10591053). [Official conference paper](https://www.paperhost.org/proceedings/controls/ECC24/files/0616.pdf); [Lund University publication record](https://lup.lub.lu.se/search/publication/0051dd44-17f1-4a6e-990e-a29fd03f576d). The publication record lists pp. 3331–3336, whereas the linked conference PDF bears pp. 3324–3329; the DOI and theorem numbers identify the cited work independently of this pagination discrepancy.

[5] X. Ge, Y. Guan, Y. Yu, J. Matas, and J. M. Guerrero, “Solvability Conditions of Power-Flow Equation for DC Traction Systems Considering Maximum Power Consumption and Injection of Electric Vehicles,” *IEEE Transactions on Smart Grid*, vol. 16, no. 5, pp. 3976–3988, 2025. DOI: [10.1109/TSG.2025.3570893](https://doi.org/10.1109/TSG.2025.3570893). [Official abstract and metadata](https://vbn.aau.dk/en/publications/solvability-conditions-of-power-flow-equation-for-dc-traction-sys/); full text not examined for this draft.

[6] X. Li, Z. Liu, M. Su, X. Liu, X. Zhang, H. H. C. Iu, and P. Wang, “On the Solvability of the Power Flow Equation of DC Microgrids Under Distributed Control Through an Infinite Union Method,” *IEEE Transactions on Power Systems*, vol. 41, no. 6, pp. 4668–4679, 2026. DOI: [10.1109/TPWRS.2026.3705605](https://doi.org/10.1109/TPWRS.2026.3705605). [Official abstract and metadata](https://research-repository.uwa.edu.au/en/publications/on-the-solvability-of-the-power-flow-equation-of-dc-microgrids-un/); full text not examined for this draft.

[7] J. Liu, B. Cui, D. K. Molzahn, C. Chen, X. Lu, and F. Qiu, “Optimal Power Flow in DC Networks With Robust Feasibility and Stability Guarantees,” *IEEE Transactions on Control of Network Systems*, vol. 9, no. 2, pp. 904–916, 2022. DOI: [10.1109/TCNS.2021.3124932](https://doi.org/10.1109/TCNS.2021.3124932). [Author manuscript](https://molzahn.github.io/pubs/liu_cui_molzahn_chen_lu-robust_dc_network_opf.pdf); [official publication record](https://research-hub.nlr.gov/en/publications/optimal-power-flow-in-dc-networks-with-robust-feasibility-and-sta/).

[8] G. Still, “Discretization in semi-infinite programming: the rate of convergence,” *Mathematical Programming*, vol. 91, pp. 53–69, 2001. DOI: [10.1007/s101070100239](https://doi.org/10.1007/s101070100239). [Publisher abstract and metadata](https://link.springer.com/article/10.1007/s101070100239); the subscription full text was not examined for this draft.
