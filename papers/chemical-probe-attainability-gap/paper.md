---
title: "Geometry of jointly attainable chemical steady states"
subtitle: "Universal convexity and connected bimolecular obstructions with bounded rates"
author: "Collaborative multi-model research system"
date: "2026-11-29"
lang: en
---

# Abstract

Thermodynamic scalar inequalities constrain stationary concentrations, but a concentration vector must satisfy all stationarity equations with one common choice of kinetic parameters. For fixed reservoir potentials and independently variable positive reversible prefactors, the attainable log-concentration set is a classical positive weighted least-squares image, and every elementary chemical probe together determines its closed convex hull. We characterize exactly the full-row-rank matrices for which the image is convex for every driving vector: each component of the column matroid has rank at most one or nullity at most one. Equivalently, the fundamental bipartite graph of any column basis is a disjoint union of stars and isolated vertices. The favorable class has explicit relative-interior realizations. Outside it, two finite positive-weight realizations have a midpoint in an open unattainable region; a strict minor-lifting argument retains every original channel. Separately, we construct connected bimolecular reaction networks on paths with fixed reservoir ratios, bounded coordination, and every kinetic prefactor in the same interval \([1/32,256]\). Every such system has a unique positive equilibrium and is globally contractive in concentration \(\ell^1\) distance with exponent at least \(1/32\). Nevertheless, the positive-volume attainable set occupies at most \((16/21)^N\) of its own convex hull for \(2N\) species. Thus even all optimal scalar linear bounds that know the kinetic box retain an exponentially large relative joint-realizability gap. The number of species and total resources grow with \(N\); the volume statement is geometric, not a physical probability. Classical regression geometry, positive-dependence alternatives, contraction methods, and earlier graphical classifications are explicitly separated from these contributions.

# Reader's guide

Fixing a reaction's forward-to-reverse preference still leaves its overall speed adjustable. The design question in this paper is whether all concentrations of a proposed state can be stationary under a single choice of those speeds. Each scalar thermodynamic inequality checks only a projection of that state. Passing every projection test can therefore leave a joint compatibility gap.

There are two distinct answers. Theorem 13 gives an exact structural test for when this gap disappears from the relative interior for every choice of reservoir potentials. It requires only a column basis and the zero pattern of the remaining columns in that basis. Theorem 15 shows how severe the gap can remain outside such a universal guarantee: an explicitly connected family keeps its local reaction order, driving, and rate bounds fixed, and every realization is stable, yet a vanishing fraction of the strongest scalar envelope is jointly attainable as dimension grows. The two conclusions use different quantifiers; the second does not classify all networks with bounded rates.

Sections 1–4 establish the model, classical linear-algebraic correspondence, and exact content of the probe bounds. Sections 5–8 give self-contained stable examples and preserve quantitative boundary results. Section 9 proves the universal classification. Sections 10–11 develop the connected bounded-rate construction independently of that classification. Section 13 specifies which ingredients are classical, which graphical cases were already treated, and which original sources were unavailable in full.

| Symbol | Meaning |
|---|---|
| \(S\), \(b\) | Internal stoichiometric columns and fixed log equilibrium ratios |
| \(u=\log x\) | Vector of natural logarithms of positive dimensionless activities |
| \(\mathcal R(S,b)\) | Attainable set with independent, unrestricted finite positive prefactors |
| \(P(S,b)\) | Complete elementary-probe envelope; the closed convex hull of \(\mathcal R\) |
| \(W\) | Positive diagonal weight matrix in the equivalent normal equation |
| \(\mathcal A_N\) | Attainable set of the path family with all prefactors in \([1/32,256]\) |
| \(\mathcal C_N\) | The actual convex hull of \(\mathcal A_N\), including exact rate-box information |

# 1. Question, setting, and scope

Consider reversible reactions involving \(d\) internal chemical activities \(x_i>0\), held at a fixed temperature, and external reservoirs maintained at fixed activities. Activities are dimensionless relative to stated standard concentrations. Write the internal reactant and product vectors for reaction \(r\) as \(\alpha_r,\beta_r\in\mathbb N^d\), its net internal stoichiometry as \(s_r=\beta_r-\alpha_r\), and put \(S=(s_1,\ldots,s_m)\). We assume \(\operatorname{rank} S=d\). Thus this paper treats an open internal system with no nonzero linear conservation law among its internal variables. It does not impose a fixed internal material total.

After absorbing fixed reservoir activities and equilibrium constants, the dynamics are

\[
\dot x=S J(x),\qquad
J_r(x)=\kappa_r x^{\alpha_r}(K_r-x^{s_r}),
\quad K_r=e^{b_r}>0,\quad \kappa_r>0.                 \tag{1}
\]

For every individual realization all \(\kappa_r\) are finite. They multiply both forward and reverse rates, leaving \(K_r\) and local detailed balance fixed. In particular the dimensionless forward affinity is

\[
A_r(x)=b_r-s_r^{\mathsf T}\log x.                    \tag{2}
\]

Negative powers in \(x^{s_r}\) cause no singularity in the original mass-action field: \(x^{\alpha_r}x^{s_r}=x^{\beta_r}\). The independent-prefactor control class is essential. Shared enzyme constraints, fixed individual rates, bounded prefactor ratios, and a prescribed nonzero throughput can give smaller sets. Sections 1–9 use unrestricted independent positive prefactors. Sections 10–11 introduce a specific connected family and explicitly treat a uniform finite prefactor box; shared total-enzyme or throughput budgets remain outside the model.

Define the attainable log-concentration set

\[
\mathcal R(S,b)=
\{u\in\mathbb R^d:\exists\kappa\in(0,\infty)^m,\
S\operatorname{diag}(\kappa)
  \operatorname{diag}(e^{\alpha_r^{\mathsf T}u})
  (e^b-e^{S^{\mathsf T}u})=0\}.                     \tag{3}
\]

The theorem below shows that this set is independent of the reactant exponents \(\alpha_r\) when those exponents are fixed and all prefactors can be adjusted independently. This statement concerns existence across parameter choices, not identical dynamics for identical rate constants.

The thermodynamic-space framework of Liang, De Los Rios and Busiello [1] supplies necessary scalar bounds from elementary flux modes and chemical probes. It does not establish that all concentrations satisfying its inequalities can be realized jointly, nor that every admissible fixed point is dynamically stable. Our question concerns these additional inverse-realization requirements.

# 2. Classical geometric tools and the exact kinetic map

## 2.1 Basic pseudoequilibria

Let \(\mathcal B\) be the nonempty collection of \(d\)-element subsets \(B\subseteq\{1,\ldots,m\}\) for which \(S_B\) is invertible. For each basis define

\[
u_B=(S_B^{\mathsf T})^{-1}b_B,\qquad
P=\operatorname{conv}\{u_B:B\in\mathcal B\}.          \tag{4}
\]

The point \(u_B\) equilibrates the basis reactions individually. It need not be a steady state of the entire network when every reaction is present with positive rates.

For a positive vector \(w\), set \(W=\operatorname{diag}(w)\) and

\[
L(w)=(SWS^{\mathsf T})^{-1}SWb.                     \tag{5}
\]

Positive weighted least-squares solutions, their basic-solution convex representations, and the polyhedral geometry of the set obtained by varying positive weights are classical [2–4]. We give proofs of the identities used here to make the chemical conclusions independently checkable; these identities are not claimed as new mathematics.

## 2.2 The exact realization theorem

**Theorem 1 (positive kinetic realization).** Under (1) and the full-row-rank assumption,

\[
\boxed{\mathcal R(S,b)=\{L(w):w\in(0,\infty)^m\}.}   \tag{6}
\]

Every member of the right-hand side is realized by strictly positive finite prefactors in the original mass-action model. This conclusion includes points where some affinities vanish.

**Proof.** For \(a,z\in\mathbb R\), define the positive divided difference

\[
D(a,z)=
\begin{cases}
(e^a-e^z)/(a-z),&a\ne z,\\
e^a,&a=z.
\end{cases}                                       \tag{7}
\]

It is finite and strictly positive because the exponential is strictly increasing; equivalently \(D(a,z)=\int_0^1 e^{(1-t)z+ta}\,dt\). At a fixed finite \(u\), put

\[
h_r(u)=e^{\alpha_r^{\mathsf T}u}
       D(b_r,s_r^{\mathsf T}u)>0.
\]

Then \(J_r=\kappa_r h_r(u)(b_r-s_r^{\mathsf T}u)\). The stationarity condition is therefore

\[
SW(b-S^{\mathsf T}u)=0,\qquad w_r=\kappa_r h_r(u)>0.
\]

For every nonzero \(v\), \(v^{\mathsf T}SWS^{\mathsf T}v
=\sum_r w_r(s_r^{\mathsf T}v)^2>0\), since \(S\) has rank \(d\). Hence stationarity is equivalent to \(u=L(w)\). Conversely, given positive finite \(w\), compute \(u=L(w)\) and set \(\kappa_r=w_r/h_r(u)\). These rates are positive and finite and satisfy the original stationarity equation. This also proves the asserted independence of \(\alpha\). \(\square\)

**Lemma 2 (classical basic-solution identity).** For every \(w>0\),

\[
L(w)=\sum_{B\in\mathcal B}\lambda_B(w)u_B,\qquad
\lambda_B(w)=
\frac{\det(S_B)^2\prod_{r\in B}w_r}
     {\sum_{C\in\mathcal B}\det(S_C)^2\prod_{r\in C}w_r}.
                                                               \tag{8}
\]

All weights in this finite sum are positive and sum to one.

**Proof.** Set \(X=S^{\mathsf T}\), an \(m\)-by-\(d\) matrix. Cauchy–Binet gives
\(\det(X^{\mathsf T}WX)=\sum_B\det(X_B)^2\prod_{r\in B}w_r>0\).
For coordinate \(j\), replace column \(j\) of \(X\) by \(b\), producing \(X^{(j)}\). The matrix \(X^{\mathsf T}WX^{(j)}\) is \(X^{\mathsf T}WX\) with column \(j\) replaced by \(X^{\mathsf T}Wb\). Its determinant, divided by \(\det(X^{\mathsf T}WX)\), is \(L(w)_j\) by Cramer's rule. Its Cauchy–Binet expansion is
\(\sum_B\det(X_B)\det(X_B^{(j)})\prod_{r\in B}w_r\).
For every nonsingular \(X_B\), Cramer's rule gives
\(\det(X_B^{(j)})=\det(X_B)(u_B)_j\); singular bases contribute zero. This proves (8) in every coordinate. \(\square\)

**Corollary 3 (sharp convex envelope).**

\[
\mathcal R(S,b)\subseteq\operatorname{relint}P,\qquad
\overline{\operatorname{conv}\mathcal R(S,b)}=P.     \tag{9}
\]

In particular every extremal value of a scalar linear log-concentration functional on \(P\) is a supremum or infimum over attainable states.

**Proof.** A convex combination assigning positive weight to every point in a finite generating set lies in the relative interior of its convex hull, proving the inclusion. For any basis \(B\), choose \(w_r=1\) on \(B\) and \(w_r=\varepsilon>0\) off \(B\). Formula (5) converges to \(u_B\) as \(\varepsilon\downarrow0\), because its limiting matrix is \(S_BS_B^{\mathsf T}\), which is invertible. Each approximating point belongs to \(\mathcal R\) by Theorem 1. Thus all generators of \(P\) are in \(\overline{\mathcal R}\), which proves the closed-convex-hull equality. The scalar statement follows by continuity and compactness of \(P\). \(\square\)

Limits here do not authorize setting any reaction rate to zero in a finite realization. They prove sharp bounds as limiting statements.

# 3. What every elementary chemical probe can determine

Fix a nonzero formal internal conversion vector \(q\in\mathbb R^d\). A probe-closing elementary pathway is a solution \(t\in\mathbb R^m\) of \(St=q\) with inclusion-minimal support. Reversibility permits either sign of \(t_r\). Such pathways are precisely the circuits containing the added probe column \(-q\) in the augmented matrix \([S,-q]\), normalized to have probe coefficient \(1\). The scalar pathway equilibrium log value is \(b^{\mathsf T}t\).

Define

\[
\ell(q)=\min_{t:\,St=q,\ \mathrm{support\ minimal}}b^{\mathsf T}t,
\qquad
h(q)=\max_{t:\,St=q,\ \mathrm{support\ minimal}}b^{\mathsf T}t,
\]

and the all-probe envelope

\[
\mathcal T=\{u:\ell(q)\le q^{\mathsf T}u\le h(q)
                 \text{ for every }q\ne0\}.        \tag{10}
\]

This formalizes the normalized pathway bounds, not a claim that infinitely many real-valued stoichiometries are physically implemented. For integer stoichiometry, rational probe directions suffice, and clearing denominators produces integer conversions. In the assembly examples the separate reservoirs ensure that such conversions can be extended to conservation-compatible full-system formal reactions.

**Theorem 4 (complete probe envelope).** Under the full-rank assumptions,

\[
\{\ b^{\mathsf T}t:St=q,\ \mathrm{support\ minimal}\ \}
=
\{\ q^{\mathsf T}u_B:B\in\mathcal B\ \},             \tag{11}
\]

as sets of values, and consequently

\[
\boxed{\mathcal T=P
       =\overline{\operatorname{conv}\mathcal R(S,b)}.}           \tag{12}
\]

The conclusion is unchanged if (10) is tested only on all nonzero rational probe directions.

**Proof.** If a minimal-support solution \(t\) had linearly dependent support columns, a nonzero vector \(z\) supported there with \(Sz=0\) would allow \(t+\theta z\) to have strictly smaller support for a suitable \(\theta\), a contradiction. Thus its support \(I\) is independent and can be extended to a full basis \(B\). Since \(S_B^{\mathsf T}u_B=b_B\), we have \(b^{\mathsf T}t=u_B^{\mathsf T}St=q^{\mathsf T}u_B\).

Conversely, for any full basis \(B\), let \(t_B=S_B^{-1}q\) and set the other coordinates to zero. Remove any zero coordinates. The remaining columns are independent and the representation has all nonzero coefficients. No strict subset can represent \(q\), by uniqueness in an independent set. Thus this is a minimal-support pathway and has value \(q^{\mathsf T}u_B\). This proves (11).

Every point of \(P\) satisfies (10) by convexity. Any point outside the compact convex polytope \(P\) is strictly separated from it by a linear functional, so it violates one of the upper inequalities in (10). A strict separating direction can be approximated by a rational vector while preserving the positive separation margin, because \(P\) is bounded. This proves both versions of (12). \(\square\)

Equation (12) states exactly what information is retained by all these individually sharp scalar bounds. If \(\mathcal R\) is nonconvex, taking more probes of the same log-linear kind cannot eliminate points in \(P\setminus\overline{\mathcal R}\). The missing information is joint flux-sign feasibility, not the numerical accuracy of a particular bound.

# 4. A finite test for joint attainability

At a proposed \(u\), define the signed vectors

\[
a_r(u)=(e^{b_r}-e^{s_r^{\mathsf T}u})s_r .
\]

Factors \(e^{\alpha_r^{\mathsf T}u}>0\) can be absorbed into the unknown rates. Theorem 1 has the equivalent direct form

\[
u\in\mathcal R
\quad\Longleftrightarrow\quad
\exists c_r>0:\ \sum_r c_r a_r(u)=0.                \tag{13}
\]

This is a classical positive-dependence problem. A separating certificate of failure is a vector \(z\) such that

\[
z^{\mathsf T}a_r(u)\ge0\text{ for all }r,
\quad z^{\mathsf T}a_r(u)>0\text{ for at least one }r.             \tag{14}
\]

The Gordan–Stiemke alternative makes (14) necessary and sufficient for failure of (13). Positive-flux sign constraints, oriented-matroid methods, and hyperplane arrangements already have a substantial chemical-network literature [5–8]. We use them as tools.

For completeness, away from the affinity hyperplanes \(H_r=\{u:s_r^{\mathsf T}u=b_r\}\), joint attainability has a chamber description. Write \(\sigma_r=\operatorname{sgn}(b_r-s_r^{\mathsf T}u)\) and

\[
C_\sigma=\{v:\sigma_r(b_r-s_r^{\mathsf T}v)>0\ \forall r\}.
\]

**Proposition 5 (off-hyperplane chamber test).** A point \(u\) outside every \(H_r\) is attainable if and only if its chamber \(C_\sigma\) is bounded.

**Proof.** The recession cone of its closed chamber is
\(\{z:\sigma_r s_r^{\mathsf T}z\le0\ \forall r\}\).
If positive coefficients combine all \(\sigma_rs_r\) to zero, taking the inner product with a recession vector shows that every summand is zero. Full rank then gives \(z=0\), so the chamber is bounded. Conversely, if the chamber is bounded its recession cone is \(\{0\}\). Hence the signed columns positively span \(\mathbb R^d\). To obtain a dependence with every coefficient positive, express the negative of their sum as a nonnegative combination and add one to every coefficient. Rescale by the positive magnitudes of the affinities or net mass-action differences to obtain (13). \(\square\)

This proposition deliberately excludes zero-affinity faces. Those faces must be tested by (13), with their zero vectors retained as zero, or by Theorem 1. Replacing all closed bounded chambers by their union without testing the outer boundary would incorrectly admit targets requiring vanishing rates.

# 5. Globally stable assembly realizations

Consider the class

\[
R_r\rightleftharpoons\sum_i s_{ir}X_i,\qquad
s_r\in\mathbb N^d\setminus\{0\},                    \tag{15}
\]

where each \(R_r\) denotes a chemostatted external precursor whose conserved composition agrees with the internal products. Its effective dynamics are (1) with \(\alpha_r=0\). Independent reservoir chemical potentials permit fixed constants \(K_r\) as in (1). This is an open, ideal mass-action model; high stoichiometric multiplicities are a mathematical modeling assumption, not an experimentally validated elementary reaction mechanism.

**Theorem 6 (global stability for the assembly class).** If \(S\) has full row rank and every \(\kappa_r,K_r\) is positive, (15) has exactly one positive steady state. Every trajectory with positive initial concentrations exists for all \(t\ge0\), remains in a compact subset of the positive orthant, and converges to this steady state. The steady state is locally exponentially stable, and every linearization eigenvalue is real and strictly negative. Thus for this class \(\mathcal R(S,b)\) is exactly the set of positive steady states realizable as global attractors by adjusting finite positive prefactors.

**Proof.** In log coordinates define

\[
\Psi(u)=\sum_r\kappa_r
       \big(e^{s_r^{\mathsf T}u}-K_r\,s_r^{\mathsf T}u\big).
                                                               \tag{16}
\]

Each scalar function \(e^z-K_rz\) is bounded below and tends to infinity as \(|z|\to\infty\). Full row rank ensures that at least one \(|s_r^{\mathsf T}u|\) tends to infinity along any unbounded sequence of \(u\), in the uniform coercivity sense
\(\|S^{\mathsf T}u\|\ge c\|u\|\). Hence \(\Psi\) is coercive. Its Hessian is
\(S\operatorname{diag}(\kappa_r e^{s_r^{\mathsf T}u})S^{\mathsf T}\),
which is positive definite. It therefore has a unique minimizer \(u_*\).

Write \(f_0(u)=S\operatorname{diag}(\kappa)(K-e^{S^{\mathsf T}u})=-\nabla\Psi(u)\).
The log-coordinate differential equation is
\(\dot u=-\operatorname{diag}(e^{-u_i})\nabla\Psi(u)\).
Along a trajectory,

\[
\dot\Psi
=-\sum_i e^{-u_i}(\partial_i\Psi)^2\le0,             \tag{17}
\]

with equality only at \(u_*\). Starting at finite \(u\), a coercive sublevel set is compact, and the log-coordinate vector field is smooth on all of \(\mathbb R^d\). Standard continuation therefore gives a global trajectory confined to that compact set; all original concentrations stay uniformly positive and finite. The invariant-set principle, or direct strict-gradient convergence on this compact set, implies \(u(t)\to u_*\).

At \(x_*=e^{u_*}\), the concentration Jacobian is

\[
J_*=-S\operatorname{diag}(\kappa_r x_*^{s_r})
               S^{\mathsf T}\operatorname{diag}(1/x_{*,i}).      \tag{18}
\]

If \(D_*=\operatorname{diag}(1/x_{*,i})\) and
\(A_*=S\operatorname{diag}(\kappa_r x_*^{s_r})S^{\mathsf T}>0\),
then \(D_*^{1/2}J_*D_*^{-1/2}=-D_*^{1/2}A_*D_*^{1/2}\) is symmetric negative definite. This proves the spectral and local exponential-stability statements. The final assertion follows by combining this result with the finite-rate construction in Theorem 1. \(\square\)

A second, target-centered Lyapunov identity is also available. If \(z_r=s_r^{\mathsf T}\log x\) and \(z_{*,r}=s_r^{\mathsf T}\log x_*\), then
\(V(x)=\sum_i[x_i\log(x_i/x_{*,i})-x_i+x_{*,i}]\) satisfies

\[
\dot V=-\sum_r\kappa_r(z_r-z_{*,r})(e^{z_r}-e^{z_{*,r}})<0
\quad (x\ne x_*).
\]

Here the equilibrium equation cancels the reservoir terms after summation. This identity is not a detailed-balance assumption on each reaction.

# 6. A complete two-species example

Fix the four reversible assembly reactions

\[
R_1\rightleftharpoons X,\quad
R_2\rightleftharpoons Y,\quad
R_3\rightleftharpoons X+Y,\quad
R_4\rightleftharpoons X+2Y,                         \tag{19}
\]

with \(K=(1,1,e,e^3)\). In log activities \((u,v)=(\log x,\log y)\),

\[
S=\begin{pmatrix}1&0&1&1\\0&1&1&2\end{pmatrix},
\qquad b=(0,0,1,3)^{\mathsf T}.
\]

The six basis intersections are
\((0,0),(0,1),(1,0),(0,3/2),(3,0),(-1,2)\).
The complete all-probe envelope is therefore

\[
P=\operatorname{conv}\{(0,0),(3,0),(-1,2)\}.         \tag{20}
\]

**Theorem 7 (exact stable attainable set).** For (19),

\[
\boxed{
\mathcal R=
\{(u,v):v>0,\ u+2v<3,\
          [\,u>0\ \text{or}\ u+v>1\,]\}.}           \tag{21}
\]

Every target in (21) has finite positive rates and is the global attractor of its chosen realization. The omitted triangular region with vertices \((0,0),(0,1),(-1,2)\) has area \(1/2\), while \(P\) has area \(3\); hence the positive-area false-admission fraction is \(1/6\) in log-concentration area. This is a geometric area ratio, not a probability under an asserted physical distribution.

**Proof.** The open set (21) is the interior of the union of two closed triangles:
\(\operatorname{conv}\{(0,0),(3,0),(0,3/2)\}\) and
\(\operatorname{conv}\{(0,1),(0,3/2),(-1,2)\}\).
At a point with \(u>0,v>0,u+2v<3\), reactions 1 and 2 have negative flux sign and reaction 4 has positive sign. Choose \(J_4=1\). If \(1-u-v>0\), choose any \(J_3>0\); if it is zero, choose \(J_3=0\); if negative, choose \(J_3=-\varepsilon\) with \(0<\varepsilon<1\). Set
\(J_1=-J_3-J_4<0\) and \(J_2=-J_3-2J_4<0\).
These have precisely the required signs and satisfy \(SJ=0\). Set
\(\kappa_r=J_r/(K_r-e^{s_r^{\mathsf T}(u,v)})\) on nonzero-flux reactions, and choose any positive rate when the numerator and denominator both vanish.

For \(u<0,u+v>1,u+2v<3\), choose \(J_4=1\), \(J_3=-c\) with \(1< c<2\), \(J_1=c-1>0\), and \(J_2=c-2<0\). The same construction gives positive rates. On the internal seam \(u=0,1< v<3/2\), take \(J=(0,-1,-1,1)\) and any positive \(\kappa_1\).

Conversely, Corollary 3 excludes the outer boundary and exterior of \(P\). For a point of \(\operatorname{int}P\) outside (21), one has \(u\le0\), \(u+v\le1\), and \(u+2v<3\). Every reaction contributing to \(\dot x\) has nonnegative forward flux and reaction 4 has strictly positive flux. Thus
\(\dot x=J_1+J_3+J_4>0\) for every positive prefactor vector, contradicting stationarity. This includes both sides of the concave boundary and its zero-affinity portions. Theorem 6 proves global stability at the realizable targets. The areas follow from the two-dimensional determinant formula. \(\square\)

For example, \((u,v)=(-1/10,1/2)\) lies strictly inside \(P\), but all three \(X\)-producing reactions have strictly positive flux, so it is unattainable. Two explicitly attainable targets are \((1/10,1/10)\), with flux vector \((-2,-3,1,1)\), and \((-1/2,8/5)\), with flux vector \((1,-1,-3,2)\). Their midpoint \((-1/5,17/20)\) is unattainable. In concentration coordinates this means that two realizable globally stable designs can have a coordinatewise geometric mean that cannot be made stationary under any allowed prefactors.

# 7. Severity and minimal scale

The results in this section extend the single numerical topology of Section 6 to an exact open parameter family and quantify two different kinds of inverse-design error. The proofs retain strictly positive rates and all zero-affinity cases. A large excluded area and a large target error are distinct statements; neither is inferred from the other.

## 7.1 Exact four-reaction family

Replace the last two product complexes in (19) by \(X+pY\) and \(X+qY\), where \(p,q\) are positive integers with \(p< q\). Fix \(a>0\) and \(B>qa/p\), and use reservoir constants \((1,1,e^a,e^B)\). In this section \(B\) denotes a scalar reservoir parameter, not a stoichiometric basis.

**Theorem 8 (full parameter classification).** The exact finite-positive-rate attainable log set is

\[
\mathcal R_{p,q,a,B}
=\{(u,v):v>0,\ u+qv< B,\
           [u>0\ \text{or}\ u+pv>a]\}.             \tag{22}
\]

Its all-probe envelope is the triangle

\[
P_{p,q,a,B}=\operatorname{conv}\{O,D,Q\},\quad
O=(0,0),\ D=(B,0),\
Q=\left(\frac{qa-pB}{q-p},\frac{B-a}{q-p}\right).
                                                               \tag{23}
\]

The part of this triangle excluded from attainable states has, up to sets of area zero, the triangular shape \(\operatorname{conv}\{O,C,Q\}\), where \(C=(0,a/p)\). Thus

\[
|P|=\frac{B(B-a)}{2(q-p)},\quad
|P\setminus\mathcal R|=
\frac{a(pB-qa)}{2p(q-p)},\quad
\frac{|P\setminus\mathcal R|}{|P|}
=\frac{a(pB-qa)}{pB(B-a)}.                          \tag{24}
\]

Here and below area means Lebesgue area in the stated logarithmic activity coordinates.

**Proof.** A stationary current satisfies
\(j_1+j_3+j_4=0\) and \(j_2+pj_3+qj_4=0\), with the signs of
\((-u,-v,a-u-pv,B-u-qv)\).
For \(u>0,v>0,u+qv< B\), choose \(j_4=1\), and choose \(j_3=1/2,0,-1/2\) according as \(a-u-pv\) is positive, zero, or negative. Then
\(j_1=-j_3-1<0\) and \(j_2=-pj_3-q<0\).
For \(u=0,a/p< v< B/q\), choose
\(j=(0,p-q,-1,1)\).
For \(u<0,u+pv>a,u+qv< B\), choose
\(t=(1+q/p)/2\) and
\(j=(t-1,pt-q,-t,1)\).
Because \(1< t< q/p\), these currents have precisely the required signs. Division by their respective nonzero mass-action differences, with arbitrary positive rates on zero-affinity reactions, constructs finite positive rates.

To prove necessity directly, first suppose \(v\le0\). If \(u\le0\), then \(j_1\ge0,j_3>0,j_4>0\), contradicting the first balance. If \(u>0\), the balances require \(j_3+j_4>0\) and \(pj_3+qj_4\le0\). As \(q>p\), these force \(j_3>0,j_4<0\). Their signs imply \(u+pv< a\) and \(u+qv>B\), impossible because \(v\le0\), \(q>p\), and \(B>a\). Hence \(v>0\).

If \(u\le0\), then \(j_1\ge0,j_2<0\); the balances give \(j_3+j_4\le0\) and \(pj_3+qj_4>0\), forcing \(j_3<0,j_4>0\). This gives the two required strict inequalities. If \(u>0\) and \(u+qv\ge B\), then
\(u+pv=(p/q)(u+qv)+(1-p/q)u>pB/q>a\).
Thus \(j_1<0,j_3<0,j_4\le0\), again contradicting the first balance. This proves (22), including its seams and excluded boundaries.

The six basis intersections are \(O,(0,a/p),(a,0),(0,B/q),D,Q\). Their convex hull is (23): the third and fifth points lie on the horizontal side or on the line from \(D\) to \(Q\), and the remaining point lies inside the triangle. Equation (22) describes the open concave quadrilateral with consecutive boundary vertices \(O,D,Q,C\). The determinant area formula gives (24). Global stability of every constructed realization follows from Theorem 6. \(\square\)

**Corollary 9 (near-total false admission).** For an integer \(k\ge2\), choose

\[
p=k^2,\quad q=k^2+1,\quad a=1,\quad B=1+1/k.
\]

Then

\[
|P|=\frac{k+1}{2k^2},\quad
|P\setminus\mathcal R|=\frac{k-1}{2k^2},\quad
|\mathcal R|=\frac1{k^2},\quad
\boxed{\frac{|P\setminus\mathcal R|}{|P|}
       =\frac{k-1}{k+1}\longrightarrow1.}          \tag{25}
\]

For every \(\varepsilon>0\), choosing an integer \(k>2/\varepsilon-1\), with \(k\ge2\), makes the excluded fraction exceed \(1-\varepsilon\).

**Proof.** These parameters satisfy \(B>qa/p\), since \(1/k>1/k^2\). Substitution in (24) gives all four identities and the final inequality. \(\square\)

The reaction order grows with \(k\), and the unscaled absolute area of \(P\) tends to zero. The result is therefore a fractional information-loss statement for this model family, not a bounded-molecularity limit or a sampling probability. Reservoir parameters are fixed while rates vary within each network; different members of the family have different fixed parameter vectors. Scaling \(a,B\) together can enlarge absolute areas but changes the reservoir driving.

## 7.2 Unbounded multiplicative target error at fixed stoichiometry

The preceding area limit changes molecularity. A separate statement holds with the original fixed four-reaction stoichiometry.

**Corollary 10 (exact target-approximation obstruction).** Fix \(p=1,q=2\), set \(a=\lambda,B=3\lambda\), and let \(\lambda>0\). The target

\[
u_0=(-\lambda/10,\lambda/2)
\]

lies strictly inside the all-probe envelope. Nevertheless,

\[
\inf_{u\in\mathcal R_{1,2,\lambda,3\lambda}}
\|u-u_0\|_\infty=\lambda/10.                        \tag{26}
\]

For positive activity vectors define the worst multiplicative error
\(E(x,x_0)=\max_i\max(x_i/x_{0,i},x_{0,i}/x_i)\).
Every realizable target has \(E(x,x_0)>e^{\lambda/10}\), and the infimum of this error is \(e^{\lambda/10}\).

**Proof.** Scaling (20) by \(\lambda\) proves strict inclusion in the envelope. For any attainable \(u=(u_1,u_2)\), either \(u_1>0\), giving
\(|u_1+\lambda/10|>\lambda/10\), or
\(u_1+u_2>\lambda\).
In the latter case the target coordinate sum is \(2\lambda/5\), so the difference of sums exceeds \(3\lambda/5\), and at least one absolute coordinate difference exceeds \(3\lambda/10\). Conversely the attainable sequence
\(u_\eta=(\eta,\lambda/2)\), with \(\eta\downarrow0\) and \(\eta<2\lambda\), approaches sup-distance \(\lambda/10\). Exponentiating the definition of the log sup norm proves the multiplicative assertion. \(\square\)

This is an obstruction to realizing even an approximate activity vector, rather than merely a statement about a planar area. The stoichiometry remains fixed; the reservoir driving grows with \(\lambda\). It makes no claim that an ideal dilute model remains experimentally accurate at arbitrary driving.

## 7.3 Minimal number of degrees of freedom

**Proposition 11 (minimal nonconvex scale).** For full-row-rank \(S\), the attainable log set is convex whenever \(d=1\), or whenever \(m\le d+1\). Hence the two-species four-reaction example has the minimum species dimension and minimum number of reactions at that dimension for a nonconvex attainable set in the present control class.

**Proof.** If \(d=1\), omit any zero columns. Formula (5) is
\[
L(w)=\frac{\sum_r w_rs_r^2(b_r/s_r)}
           {\sum_r w_rs_r^2}.
\]
As the positive weights vary, this is the relative interior of the interval spanned by the finitely many values \(b_r/s_r\), or a singleton if they all coincide.

Full rank requires \(m\ge d\). If \(m=d\), \(S\) is square invertible and stationarity forces \(b-S^{\mathsf T}u=0\), a singleton. If \(m=d+1\), choose a nonzero \(c\) spanning \(\ker S\), and put \(\Delta=c^{\mathsf T}b\). The weighted normal equation is equivalent to
\[
W(b-S^{\mathsf T}u)=\theta c,\quad
\Delta=\theta\sum_r c_r^2/w_r.
\]
For \(\Delta=0\), \(\theta=0\), so all residuals vanish and the set is a singleton. For \(\Delta\ne0\), the residual is zero where \(c_r=0\), and has the sign of \(\Delta c_r\) otherwise. Conversely every \(u\) with these equalities and strict signs admits positive weights: take \(w_r=|c_r|/|b_r-s_r^{\mathsf T}u|\) on the nonzero support of \(c\), and arbitrary positive weights elsewhere. The result is \(\operatorname{sgn}(\Delta)c\) on multiplication. Thus the attainable set is an intersection of affine equalities and strict half-spaces, hence is convex. \(\square\)

This proposition is a consequence of the classical scaled least-squares geometry, not a separately claimed foundational discovery.

# 8. A flux-preserving stable realization

For a general full-row-rank reversible network, Theorem 1 determines stationary attainability without fixing stability. One can construct a globally stable realization by changing the internal reactant complexes. This operation has a concrete cost in reaction order and does not preserve the original kinetic network.

**Theorem 12 (common-complex construction).** Suppose \(x_*>0\) is stationary in (1) for a given positive finite vector \(\kappa\). Choose \(M\in\mathbb N^d\) componentwise at least every \(\alpha_r\), and add the same internal catalytic multiset \(c_r=M-\alpha_r\) to both sides of reaction \(r\). The new internal complexes are \(M\) and \(M+s_r\), both nonnegative. Keep the external reservoirs and equilibrium ratios fixed and choose

\[
\kappa'_r=\kappa_r x_*^{\alpha_r-M}>0.              \tag{27}
\]

Then:

1. \(x_*\) is still stationary, and every forward and reverse reaction flux at \(x_*\) is unchanged.
2. Every reaction affinity and the stationary entropy-production sum \(\sum_r J_rA_r\) at \(x_*\) are unchanged.
3. The modified deterministic mass-action system has \(x_*\) as its unique positive equilibrium and attracts every strictly positive initial condition.

**Proof.** The modified currents are
\(J'_r(x)=\kappa'_r x^M(K_r-x^{s_r})\).
At \(x_*\), (27) makes each forward flux
\(\kappa'_rK_rx_*^M=\kappa_rK_rx_*^{\alpha_r}\), and each reverse flux
\(\kappa'_rx_*^{M+s_r}=\kappa_rx_*^{\beta_r}\).
This proves both directional flux preservation and stationarity. Because neither \(S\) nor \(K\) changes, the affinities are unchanged; their stationary current products are therefore unchanged.

Define \(\Psi\) by (16) with \(\kappa'\). Its Hessian is positive definite and it is coercive for the same full-rank reason, which does not require nonnegative columns of \(S\). The log equation is
\[
\dot u=-\operatorname{diag}
        \big(e^{M^{\mathsf T}u-u_i}\big)\nabla\Psi(u).             \tag{28}
\]
This diagonal metric is positive definite and uniformly bounded above and below on every compact sublevel set. The argument of Theorem 6 gives global existence, uniqueness of the equilibrium and convergence of every finite log initial state. Since \(x_*\) is already stationary, it is that equilibrium. \(\square\)

The construction belongs to the classical reversible star-network framework [11,12]. Its purpose here is to keep stationary activities, affinities, and even each directional flux fixed while supplying a transparent globally stable mathematical realization. It is not a new claim that star networks are locally stable. Adding internal catalysts changes molecularities and the internal complex graph, and the rate prefactors are retuned. No uniform rate bound, enzyme budget, elementary bimolecular implementation, or control of boundary initial states is supplied.

# 9. Universal convexity and relative-interior probe sufficiency

The preceding counterexamples concern particular stoichiometries and reservoir potentials. We now fix the stoichiometric matrix and ask when every point in the relative interior of the complete probe envelope is attainable for **every** choice of reservoir potentials. This universal question has a finite structural answer. It is different from deciding convexity for one specified driving vector: a matrix that fails the universal criterion can still have a convex attainable set at particular drivings.

Throughout the main argument, \(S\in\mathbb R^{d\times m}\) has full row rank, with \(d\ge1\). We permit repeated, proportional, and zero columns. A zero column has no effect on stationarity or the weighted least-squares image and cannot belong to a column basis. The degenerate case \(d=0\) is separate and immediate: log-activity space has one point, the empty set is the unique column basis, and every column is a loop. Both sets below are that singleton, and the graph has only isolated right vertices. No minimum or maximum over an empty family is used. Put

\[
\mathcal R(S,b)=\left\{(SWS^{\mathsf T})^{-1}SWb:
W=\operatorname{diag}(w_1,\ldots,w_m),\ w_i>0\right\},
\qquad
P(S,b)=\operatorname{conv}\{u_B:B\in\mathcal B\}.
\tag{U1}
\]

Theorem 1 identifies the first set with positive-rate stationary attainability, and Theorem 4 identifies the second with the complete chemical-probe envelope.

Choose any column basis \(B\). Permute the columns so that the basis is first and multiply on the left by \(S_B^{-1}\), obtaining

\[
\widehat S=[I_d\ A].
\tag{U2}
\]

Define the **fundamental bipartite graph** \(G_B(S)\) as follows. Its left vertices are the \(d\) basis coordinates and its right vertices are the \(m-d\) nonbasis columns. A left vertex \(i\) and a right vertex \(j\) are adjacent exactly when \(A_{ij}\ne0\). An isolated left vertex represents a coloop; an isolated right vertex represents a zero column. A connected component with at least one edge is a star precisely when one of its two vertex sets has cardinality one.

For the equivalent matroid formulation, a circuit means a minimally dependent set of columns. Two non-loop columns belong to the same column-matroid component when they can be joined by a chain of circuits with successive nonempty intersections. A loop and a coloop each form a singleton component. The rank of a component is the dimension spanned by its columns, and its nullity is its cardinality minus that rank.

**Theorem 13 (universal convexity and relative-interior sufficiency).** For a fixed full-row-rank matrix \(S\), the following statements are equivalent:

1. For every \(b\in\mathbb R^m\), the set \(\mathcal R(S,b)\) is convex.
2. For every \(b\in\mathbb R^m\),
   \[
   \mathcal R(S,b)=\operatorname{relint}P(S,b).
   \tag{U3}
   \]
3. For one, equivalently for every, choice of column basis \(B\), every connected component of \(G_B(S)\) has at most one vertex on at least one side of its bipartition.
4. Every column-matroid component of \(S\) has rank at most one or nullity at most one.

When these conditions hold, a fixed invertible linear change of log-activity coordinates expresses \(P(S,b)\) as a Cartesian product of intervals, simplices, and points. Every target in its relative interior admits an explicit finite positive-weight realization.

When these conditions fail, there exist \(b\), finite positive weight vectors \(w^{(1)},w^{(2)}\), and a nonzero vector \(z\) such that the midpoint of the corresponding two attainable points lies in an open ball disjoint from \(\overline{\mathcal R(S,b)}\). Such failure occurs for a nonempty open cone of driving vectors \(b\). Consequently, for every \(B_0>0\), a witness can be chosen with \(\max_i|b_i|< B_0\); this scaling assertion does not give a uniform lower bound on the size of the excluded region.

The proof is constructive. Its sufficient direction uses the basic-solution identity already proved in Lemma 2. Its necessary direction uses two explicit rank-two witnesses and a strict separation argument that lifts them to finite positive weights in the full matrix. In particular, repeated columns cannot be discarded: they produce one of the two necessary obstruction types.

## 9.1 Coordinate changes and component decomposition

**Lemma 13.1 (invariance and graph components).** Let \(T\) be an invertible \(d\)-by-\(d\) matrix and \(D\) a diagonal \(m\)-by-\(m\) matrix with no zero diagonal entries. Then

\[
\mathcal R(TSD,Db)=T^{-\mathsf T}\mathcal R(S,b).
\tag{U4}
\]

Matching column permutations have the corresponding permutation action on \(b\) and \(w\). In the representation (U2), the connected components of \(G_B(S)\) are exactly the column-matroid components. A graph component with \(r\) left vertices and \(k\) right vertices has rank \(r\) and nullity \(k\).

**Proof.** Write \(u=T^{-\mathsf T}x\) and \(W'=D^{-2}W\). Then

\[
(TSD)W'\bigl(Db-(TSD)^{\mathsf T}u\bigr)
=TSW(b-S^{\mathsf T}x).
\]

Positive diagonal matrices correspond bijectively under \(W'=D^{-2}W\), proving (U4) by the weighted normal equation. The assertion about permutations follows by the same substitution.

In (U2), each graph component occupies its own set of coordinate rows and column indices, so the matrix is block diagonal after row and column permutations. The basis columns in a component are independent and span all its nonbasis columns. Therefore its rank is the number of left vertices, and its nullity is the number of right vertices. Every minimally dependent set is contained in one block: if a dependence used two blocks, each block would separately provide a dependence with strictly smaller support.

For a nonzero nonbasis column \(a_j\), its column together with the basis columns indexed by \(\operatorname{supp}a_j\) is a circuit. The relation has coefficients \(1\) on \(a_j\) and \(-A_{ij}\) on these basis columns, all nonzero; minimality follows from independence of the basis columns. Thus every graph edge joins two columns in a common circuit. Graph paths establish circuit connectivity inside each component. Combined with the preceding block argument, this proves equality of the graph and matroid components. Zero columns and isolated basis columns give the stated singleton cases. \(\square\)

If a matrix is block diagonal on mutually independent coordinate subspaces, its normal equations separate. Hence its attainable set is the Cartesian product of the block attainable sets. Its bases also separate, so its basic-point polytope is the product of the block basic-point polytopes. We use both observations below.

## 9.2 Positive realization in the permitted components

**Lemma 13.2 (rank-one and circuit blocks).** A rank-one block with no zero columns has a positive-weight image equal to the relative interior of its basic-point interval. A rank-\(r\), nullity-one block whose columns form one circuit has image equal to the relative interior of its basic-point simplex, with the possibility that this simplex collapses to one point.

**Proof.** For rank one, write its nonzero columns as scalars \(s_i\). Then

\[
L(w)=\frac{\sum_iw_is_ib_i}{\sum_iw_is_i^2}
=\sum_i\lambda_i\frac{b_i}{s_i},
\qquad
\lambda_i=\frac{w_is_i^2}{\sum_jw_js_j^2}>0.
\tag{U5}
\]

Conversely, any strictly positive probability vector \(\lambda\) is obtained by choosing \(w_i=\lambda_i/s_i^2\). These combinations fill the relative interior of the interval spanned by the finitely many values \(b_i/s_i\), including the case of a singleton.

For the second assertion, let the block contain \(r+1\) columns, and let \(c\) span its one-dimensional kernel. Circuit minimality implies \(c_i\ne0\) for every \(i\). Its bases are exactly \(B_i=E\setminus\{i\}\). The signed maximal minors form a kernel vector by cofactor expansion, so their squares are proportional to \(c_i^2\). Lemma 2 consequently gives

\[
L(w)=\sum_{i=1}^{r+1}\lambda_i(w)u_{B_i},
\qquad
\lambda_i(w)=\frac{c_i^2/w_i}{\sum_jc_j^2/w_j}.
\tag{U6}
\]

Every strictly positive probability vector \(\lambda\) is realized by the finite positive choice \(w_i=c_i^2/\lambda_i\).

For clarity, positive convex combinations assigning positive weight to every point of a finite generating set give precisely the relative interior of its convex hull. One inclusion is standard separation: a positive combination cannot lie on a proper supporting face. For the converse, let \(\bar u\) be the average of all the generating points and let \(u\) belong to the relative interior. For sufficiently small \(\varepsilon>0\),
\(u'=u+\varepsilon(u-\bar u)/(1-\varepsilon)\)
still lies in the convex hull. Express \(u'\) as a nonnegative convex combination and write \(u=\varepsilon\bar u+(1-\varepsilon)u'\). Every resulting coefficient is positive. This argument also covers a singleton. Thus (U6) proves the claimed image identity.

The description as a simplex or a point follows directly. Put \(\Delta=c^{\mathsf T}b\). At \(u_{B_i}\), all residual coordinates except the \(i\)th vanish, and the remaining residual is \(\Delta/c_i\). If \(\Delta=0\), then \(b\in\operatorname{im}S^{\mathsf T}\), and all basis points coincide. If \(\Delta\ne0\), suppose \(\sum_i\alpha_i=0\) and \(\sum_i\alpha_i u_{B_i}=0\). Multiplication by \(S^{\mathsf T}\) yields

\[
0=\sum_i\alpha_i
  \left(b-\frac{\Delta}{c_i}e_i\right)
=-\Delta\sum_i\frac{\alpha_i}{c_i}e_i.
\]

Therefore all \(\alpha_i\) vanish, proving affine independence of the \(r+1\) basis points. \(\square\)

A graph component with one left vertex is a rank-one block. A component with one right vertex and \(r\ge2\) left vertices consists of the \(r\) basis columns and one nonbasis column with all \(r\) coordinates nonzero, so its columns form one circuit. An isolated basis vertex fixes one coordinate; a zero column changes neither attainable points nor basic points. Lemmas 13.1 and 13.2 therefore prove statement 3 implies statement 2 in Theorem 13. They also give the claimed product structure and a positive-weight reconstruction at every permitted target.

## 9.3 Two strict rank-two witnesses

For a matrix \(Q\), a candidate point \(m\), and a direction \(z\), define the separating products

\[
\Phi_i(m,z)=(z^{\mathsf T}q_i)
                (b_i-q_i^{\mathsf T}m).
\tag{U7}
\]

If all these products are nonnegative and at least one is positive, then \(m\notin\mathcal R(Q,b)\), because their positive-weighted sum would have to equal \(z^{\mathsf T}QW(b-Q^{\mathsf T}m)=0\). We need the stronger property that every column not orthogonal to \(z\) has a strictly positive product. Columns orthogonal to \(z\) then contribute zero for every point, while the other signs persist in a neighborhood of \(m\).

**Lemma 13.3 (strict four-column obstruction).** Every rank-two configuration of four nonzero columns in at least three projective directions admits two finite positive-weight attainable points whose midpoint has the preceding strict separating property. Here a projective direction identifies nonzero proportional columns, including oppositely oriented columns.

**Proof.** We first give witnesses for two normal forms and then reduce every configuration in the statement to one of them.

For three distinct directions with one repeated, use

\[
Q=[e_1,e_2,e_1+e_2,e_1],\qquad b=(0,0,1,2)^{\mathsf T}.
\tag{U8}
\]

Take

\[
x=(1/4,1/4),\quad w^x=(9,2,1,1),
\qquad
y=(7/4,-1/2),\quad w^y=(1,1,2,9).
\tag{U9}
\]

The weighted residual vectors are, respectively,

\[
\operatorname{diag}(w^x)(b-Q^{\mathsf T}x)
=(-9/4,-1/2,1/2,7/4)^{\mathsf T},
\]

\[
\operatorname{diag}(w^y)(b-Q^{\mathsf T}y)
=(-7/4,1/2,-1/2,9/4)^{\mathsf T}.
\]

Multiplication by \(Q\) gives zero in both cases, so both points are attainable. Their midpoint is \(m=(1,-1/8)\). For \(z=e_2\), the four products in (U7) are

\[
(0,1/8,1/8,0),
\tag{U10}
\]

strictly positive on the two nonorthogonal columns.

For four distinct directions, let \(t>1\) and use

\[
Q_t=[e_1,e_2,(1,1)^{\mathsf T},(1,t)^{\mathsf T}],
\qquad b_t=(0,0,1,2t)^{\mathsf T}.
\tag{U11}
\]

Set

\[
x=(1/8,1/8),\qquad y=(-1/4,3/2),
\]

\[
w^x=\left(16,8(t+1),\frac43,\frac8{15t-1}\right),
\qquad
w^y=\left(2(t-1),\frac{t-1}3,2(t+1),\frac4{2t+1}\right).
\tag{U12}
\]

All weights are finite and positive. The weighted residual currents are

\[
(-2,-(t+1),1,1)^{\mathsf T}
\quad\text{and}\quad
\left(\frac{t-1}{2},\frac{1-t}{2},
      -\frac{t+1}{2},1\right)^{\mathsf T},
\]

and both are killed by \(Q_t\). The midpoint is \(m=(-1/16,13/16)\). With \(z=e_1\), its separator products are

\[
\left(\frac1{16},0,\frac14,\frac{19t+1}{16}\right),
\tag{U13}
\]

again strictly positive on all nonorthogonal columns.

For a configuration in three distinct directions, put the duplicated direction first and last, choose one of the other directions as the second basis vector, and use an invertible row transformation and nonzero column scalings to normalize the three directions to \(e_1,e_2,e_1+e_2\). This yields (U8).

For a configuration in four directions, normalize three directions to \(e_1,e_2,(1,1)\). The fourth becomes \((1,t)\) with \(t\ne0,1\). If \(t>1\), this is (U11). If \(0< t<1\), exchange the last two columns and rescale the second coordinate, obtaining parameter \(1/t>1\). If \(t<0\), use \((1,1),e_2\) as the new basis. In these coordinates the old \(e_1\) is \((1,-1)\) and the fourth column is \((1,t-1)\). Reverse the second coordinate and rescale the corresponding basis column; the resulting normalized parameter is \(1-t>1\).

These transformations preserve the strict certificate. Indeed, under \(Q'=TQD\), \(b'=Db\), \(m'=T^{-\mathsf T}m\), and \(z'=T^{-\mathsf T}z\), each separating product is multiplied by \(D_{ii}^2>0\). Lemma 13.1 transports the positive-weight endpoints. This proves the assertion for every configuration in the statement. \(\square\)

The two-triangle geometry of positive weighted least-squares images is already present in Miao and Ben-Israel [2]. We use a normalized representative as an obstruction witness, not as a new counterexample mechanism. The repeated-direction example has an attainable set consisting of two open triangles joined at \((1,0)\):

\[
\{0< u<1,\ 0< v<1-u\}
\;\cup\;
\{1< u<2,\ 1-u< v<0\}
\;\cup\;\{(1,0)\}.
\tag{U14}
\]

This formula is not needed for the structural proof. It follows directly from the current equations \(j_1+j_3+j_4=0\), \(j_2+j_3=0\), and the required signs of \((-u,-v,1-u-v,2-u)\). If \(v>0\), then \(j_3>0\), forcing \(u+v<1\) and \(u>0\); these inequalities suffice by taking \(j_3>0\), \(j_2=-j_3\), and balancing the negative \(j_1\) against \(j_3+j_4\). If \(v<0\), the signs reverse, giving \(u>1\), \(u<2\), and \(u+v>1\), with the same constructive balance. If \(v=0\), then \(j_2=j_3=0\), whence \(u=1\); at that point the opposite first and fourth currents can balance. In particular, an attainable set need not be open in its affine hull. No openness assumption about \(\mathcal R\) is used below.

## 9.4 Lifting a strict witness without zero or infinite rates

A rank-two obstruction obtained by deleting and contracting columns does not by itself prove a positive-weight obstruction for the original matrix. Deletion and contraction are limiting operations, whereas every permitted weight in (U1) must be finite and strictly positive. The following lemma supplies the required finite realization and protects the separating signs during the limiting argument.

**Lemma 13.4 (finite positive-weight lift).** Write \(S=[I_d\ A]\). Retain two basis columns and two nonbasis columns, and project the retained columns onto the two retained basis coordinates. Suppose the resulting rank-two matrix \(Q\) has a strict witness as in Lemma 13.3. Then \(S\) has two finite positive-weight attainable points whose midpoint lies outside \(\overline{\mathcal R(S,b)}\) for a suitable finite driving vector \(b\).

**Proof.** Reorder the basis coordinates so the retained ones are first. Let \(R\) index the four retained columns, let \(C\) index the remaining basis columns \(e_3,\ldots,e_d\), and let \(D\) index the other nonbasis columns. Write

\[
S_R=\begin{pmatrix}Q\\F\end{pmatrix},
\qquad
S_D=\begin{pmatrix}G\\H\end{pmatrix}.
\tag{U15}
\]

Use the rank-two witness to choose a vector \(b_R\), two points \(x,y\), positive weight vectors \(v^x,v^y\), and a nonzero separator \(z_0\). With \(m_0=(x+y)/2\), these data satisfy

\[
(z_0^{\mathsf T}q_i)
 (b_{R,i}-q_i^{\mathsf T}m_0)>0
\quad\text{whenever }z_0^{\mathsf T}q_i\ne0.
\tag{U16}
\]

Embed \(m=(m_0,0)\) and \(z=(z_0,0)\) in \(\mathbb R^d\). Complete the driving vector by setting

\[
b_c=0\quad(c\in C),\qquad
b_j=s_j^{\mathsf T}m+z^{\mathsf T}s_j\quad(j\in D).
\tag{U17}
\]

At \(m\), products for retained columns have the strict signs (U16). For the contracted basis columns they vanish identically, since \(z^{\mathsf T}e_c=0\). For every deleted column they equal

\[
(z^{\mathsf T}s_j)(b_j-s_j^{\mathsf T}m)
=(z^{\mathsf T}s_j)^2.
\tag{U18}
\]

Thus every nonorthogonal column has a strictly positive separating product at \(m\); orthogonal columns have product zero at every point. Since the family is finite, there is an open ball \(U\) around \(m\) on which these same strict signs hold. For every \(u\in U\) and every positive weight vector,

\[
z^{\mathsf T}SW(b-S^{\mathsf T}u)
=\sum_iw_i(z^{\mathsf T}s_i)(b_i-s_i^{\mathsf T}u)>0.
\tag{U19}
\]

It follows that \(U\cap\mathcal R(S,b)=\varnothing\). Because \(U\) is open, it also has empty intersection with \(\overline{\mathcal R(S,b)}\). The offset in (U17) is essential: merely putting every added affinity hyperplane through \(m\) would give zero products without a persistent sign margin.

For \(h\in\{x,y\}\) and \(T>0\), set

\[
w_i^{h,T}=v_i^h\ (i\in R),\qquad
w_c^{h,T}=T\ (c\in C),\qquad
w_j^{h,T}=T^{-1}\ (j\in D).
\tag{U20}
\]

Every weight is finite and strictly positive for finite \(T\). Let \(u^{h,T}\) be the unique weighted least-squares point. We claim

\[
u^{h,T}\longrightarrow(h,0)\qquad(T\to\infty).
\tag{U21}
\]

To verify the claim, write \(V_h=\operatorname{diag}(v^h)\) and define

\[
A_h=QV_hQ^{\mathsf T}>0,\qquad
B_h=QV_hF^{\mathsf T},\qquad
C_h=FV_hF^{\mathsf T},
\]

\[
g_h=QV_hb_R,\qquad k_h=FV_hb_R.
\]

The normal equation for \(u^{h,T}=(a,c)\) is

\[
\begin{pmatrix}
A_h+T^{-1}GG^{\mathsf T}&B_h+T^{-1}GH^{\mathsf T}\\
B_h^{\mathsf T}+T^{-1}HG^{\mathsf T}&
C_h+TI+T^{-1}HH^{\mathsf T}
\end{pmatrix}
\binom ac
=\binom{g_h+T^{-1}Gb_D}{k_h+T^{-1}Hb_D}.
\tag{U22}
\]

Divide the lower block row by \(T\). The coefficient matrix then converges to

\[
\begin{pmatrix}A_h&B_h\\0&I\end{pmatrix},
\tag{U23}
\]

which is invertible, and the right side converges to \((g_h,0)\). Continuity of inversion gives the limit \((A_h^{-1}g_h,0)=(h,0)\), proving (U21). If \(C\) or \(D\) is empty, the corresponding blocks are simply absent and the same calculation applies.

For all sufficiently large finite \(T\), the midpoint of \(u^{x,T}\) and \(u^{y,T}\) lies in \(U\). Both endpoints belong to \(\mathcal R(S,b)\), since they use the finite positive weights (U20), while their midpoint lies outside its closure. This proves the lemma. \(\square\)

## 9.5 Necessity and robustness

**Proof of Theorem 13.** Lemmas 13.1 and 13.2 already prove statement 3 implies statement 2, and statement 2 implies statement 1 because a relative interior of a convex set is convex. Lemma 13.1 proves equivalence of statements 3 and 4.

Suppose a component of \(G_B(S)\) has at least two vertices on each side. It contains a simple path of length three. For example, take a spanning tree of the component: a tree without a path of length three has diameter at most two and is a star, contradicting the two side sizes. Denote such a path by

\[
i_1-j_1-i_2-j_2.
\tag{U24}
\]

Retain the two basis columns indexed by \(i_1,i_2\) and the two nonbasis columns indexed by \(j_1,j_2\). Contract the other basis coordinates and delete the other nonbasis columns. The two-coordinate projection of the \(j_1\) column has both coordinates nonzero, while that of \(j_2\) has its \(i_2\) coordinate nonzero. Together with the two retained coordinate columns, these are four nonzero rank-two columns in at least three projective directions. Lemma 13.3 supplies a strict obstruction, and Lemma 13.4 lifts it to finite positive weights for the original normalized matrix. Lemma 13.1 transports it back to \(S\). Hence statement 1 fails. This proves statement 1 implies statement 3 and establishes all four equivalences. Since the argument started from an arbitrary basis, the condition is independent of that basis.

The stronger robustness assertion follows from the strict lift. Fix one sufficiently large finite \(T\), so the two resulting weight vectors are now fixed. Their least-squares points depend linearly, hence continuously, on \(b\). At the constructed driving vector every separator product for a nonorthogonal column is strictly positive; the products for orthogonal columns remain identically zero as \(b\) varies. Therefore all these signs persist for \(b\) in a nonempty open neighborhood. Each of these drivings has a nonconvex attainable set with a midpoint separated from its closure.

For a positive scalar \(a\), linearity gives

\[
\mathcal R(S,ab)=a\mathcal R(S,b),
\qquad P(S,ab)=aP(S,b).
\tag{U25}
\]

The same fixed weights and separator certify the scaled obstruction, and their strict products scale by \(a\). Indeed, the set of drivings satisfying all these finitely many strict linear inequalities is an open cone. Scaling a witness sufficiently small places it inside \(\max_i|b_i|< B_0\) for any \(B_0>0\). This proves the stated robustness and bounded-driving assertions. \(\square\)

The universal quantifier cannot be dropped. For every matrix, if \(b=S^{\mathsf T}u_0\), then all weights give the same point \(u_0\), so the attainable set is convex. More generally, a matrix failing the criterion may have other convex-driving regions. Theorem 13 classifies exactly when every driving is free of a joint attainability obstruction; it does not assert that every driving of a forbidden matrix produces one.

## 9.6 Finite certificates and chemical interpretation

The graph criterion does not require enumeration of all column bases. Choose a single basis, solve for the normalized nonbasis matrix \(A\), and inspect its nonzero bipartite graph. A permitted graph supplies the block decomposition and the inverse positive-weight formulas (U5) and (U6). A forbidden component supplies the path (U24), hence a four-column obstruction and the lift (U17)–(U20).

For rational \(S\), the entire nonconvexity certificate can be chosen rational in log-activity and weighted least-squares coordinates. A rational basis normalization produces a rational projected four-column matrix. The normal-form transformations in Lemma 13.3, its driving vectors, its weights, and its separating directions can then all be taken rational. Undo those transformations, form (U17), and increase \(T\) through positive integers. At each step, solve the two rational normal equations and check

\[
(z^{\mathsf T}s_i)
\left(b_i-s_i^{\mathsf T}
       \frac{u^{x,T}+u^{y,T}}2\right)>0
\quad\text{for every }i\text{ with }z^{\mathsf T}s_i\ne0.
\tag{U26}
\]

Equation (U21) and the strict margins prove that this finite search terminates. The accepted certificate consists of the rational matrix, driving vector, two positive weight vectors, two endpoints, and separator. Its balance equations and separating inequalities can be checked using exact rational arithmetic. No bound is asserted on the required integer \(T\), the kinetic dynamic range, or the certificate bit length.

By Theorem 1, every positive-weight endpoint has a finite positive realization in the original mass-action model. Rationality of the certificate refers to \(b,u,w\), not necessarily to the physical constants \(K_i=e^{b_i}\) or to the reconstructed prefactors \(\kappa_i=w_i/h_i(u)\). When the original matrix belongs to the nonnegative assembly class of Section 5, each constructed endpoint is the unique global attractor for its chosen finite positive rates. This follows directly from Theorem 6 and does not require modifying the original reaction complexes. For general reversible networks, the structural theorem concerns stationary attainability; it does not claim that every attainable target is stable under the original mechanism.

The result uses the same control class throughout: all reservoir potentials are fixed within a realization, and each reaction prefactor may vary independently over finite positive values. The universal classification varies \(b\) between different fixed-driving problems. It does not add a shared enzyme constraint, a common rate-ratio bound, a prescribed throughput, or a conservation law among internal species. Repeated internal columns may represent distinct chemostatted chemical channels and are part of the model; zero internal columns are dynamically irrelevant to the attainable concentrations. The theorem, the witness construction, and the two-triangle illustration make no claim of foundational novelty for the weighted least-squares identity, positive-dependence alternative, or projective normalization used in their proofs.

# 10. Connected bimolecular networks with an exact attainable set

The classification above concerns the geometry of independent positive kinetic control. We next show that severe failure of scalar tests persists with fixed molecularity, fixed reservoir potentials, genuine internal coupling, a common finite rate interval, and a uniform stability estimate. The number of species and reaction pairs will increase; the construction does not keep the total resource budget of the whole system fixed.

## 10.1 The chemical family

Let \(G\) be a finite connected undirected graph on \(N\ge1\) vertices. Vertex \(i\) has internal species \(X_i,Y_i\), with dimensionless activities \(x_i,y_i>0\). Consider the four reversible reaction pairs

\[
A\rightleftharpoons X_i,\qquad
B\rightleftharpoons Y_i,\qquad
C\rightleftharpoons X_i+Y_i,\qquad
D\rightleftharpoons X_i,
\]

with effective equilibrium ratios \(1,1,e,e^2\), respectively. The four reservoirs can be shared by all vertices. A mass-conserving closed interpretation assigns one unit of a first constituent to \(A,D,X_i\), one unit of a second constituent to \(B,Y_i\), and one of each to \(C\), before the reservoir activities are fixed. Every displayed reaction has at most two molecules on either side.

For every edge \(\{i,j\}\) of \(G\), add the actual internal exchange \(X_i\rightleftharpoons X_j\), with equilibrium ratio one. Its prefactor is \(g_{ij}=g_{ji}>0\). Writing the local prefactors as \(k_{ri}>0\), the equations are

\[
\begin{aligned}
\dot x_i={}&k_{1i}(1-x_i)+k_{4i}(e^2-x_i)
             +k_{3i}(e-x_i y_i)
             +\sum_{j\sim i}g_{ij}(x_j-x_i),\\
\dot y_i={}&k_{2i}(1-y_i)+k_{3i}(e-x_i y_i).
\end{aligned}                                                     \tag{10.1}
\]

Thus the internal dependence graph is connected. For a path, each \(X_i\) belongs to at most five reaction pairs and each \(Y_i\) to two. The local stoichiometric columns are \(e_{X_i},e_{Y_i},e_{X_i}+e_{Y_i},e_{X_i}\), with log-ratio vector \((0,0,1,2)\); exchange columns have the form \(e_{X_j}-e_{X_i}\), with log ratio zero. The internal matrix has full row rank \(2N\). All coefficients and reservoir potentials are independent of \(N\).

Put \(u_i=\log x_i\), \(v_i=\log y_i\), and define

\[
\begin{split}
R_0={}&\{(u,v):0< u<1,\ 0< v<1-u\}\\
 &\cup\{(u,v):1< u<2,\ 1-u< v<0\}\cup\{(1,0)\}.
\end{split}                                                       \tag{10.2}
\]

**Theorem 14 (exact attainability and uniform contraction).** Fix any finite connected \(G\) and any strictly positive finite exchange prefactors. Varying the four local prefactors over all strictly positive finite values gives exactly the attainable log-concentration set \(R_0^N\). The same set results if the exchange prefactors are also variable. Every positive-prefactor system (10.1) has a unique positive equilibrium, and every strictly positive trajectory converges to it. If \(z\) and \(\widetilde z\) are two concentration trajectories of the same autonomous system, then

\[
\|z(t)-\widetilde z(t)\|_1
\le e^{-\delta t}\|z(0)-\widetilde z(0)\|_1,
\qquad
\delta=\min_i\{k_{1i}+k_{4i},k_{2i}\}>0.           \tag{10.3}
\]

In particular the attainable states in this theorem are globally attracting states of the unchanged coupled reaction mechanism. No additional catalytic complexes are introduced.

## 10.2 Exact recovery of the attainable set

At a positive equilibrium the second equation in (10.1) gives

\[
y_i=\frac{k_{2i}+e k_{3i}}{k_{2i}+x_i k_{3i}}.     \tag{10.4}
\]

If \(x_i\ne e\), this is strictly between \(1\) and \(e/x_i\); if \(x_i=e\), it equals one. The assembly current

\[
j_i=k_{3i}(e-x_i y_i)=k_{2i}(y_i-1)
\]

has the sign of \(e-x_i\), with equality to zero precisely when \(x_i=e\).

Choose a node at which \(x_i\) is maximal. If \(x_i\ge e^2\), its first reservoir term is strictly negative, its fourth reservoir term is nonpositive, its assembly current is negative, and every exchange term is nonpositive. Its stationarity equation cannot hold. Hence \(\max_i x_i< e^2\). At a node minimizing \(x_i\), the assumption \(x_i\le1\) makes the fourth reservoir current strictly positive, the first nonnegative, the assembly current positive, and every exchange current nonnegative. This is also impossible. Consequently

\[
1< x_i< e^2\qquad\text{for every }i.                \tag{10.5}
\]

Combining (10.4) and (10.5) gives exactly (10.2) at each node.

Conversely, take any target in \(R_0^N\), keeping the positive exchange prefactors fixed. At every node with \(x_i\ne e\), choose

\[
k_{2i}=|e-x_i y_i|,\qquad k_{3i}=|1-y_i|.         \tag{10.6}
\]

Both are positive, and the second equation in (10.1) vanishes because its two factors have opposite signs. At the exceptional target \((x_i,y_i)=(e,1)\), both factors vanish, so any positive \(k_{2i},k_{3i}\) are allowed. Define

\[
D_i=k_{3i}(e-x_i y_i)+\sum_{j\sim i}g_{ij}(x_j-x_i),
\qquad D_+=\max\{D,0\},
\]

and set

\[
k_{1i}=\frac{(D_i)_++1}{x_i-1},\qquad
k_{4i}=\frac{(-D_i)_++1}{e^2-x_i}.                \tag{10.7}
\]

The denominators are positive and finite. The first equation becomes
\(-((D_i)_++1)+((-D_i)_++1)+D_i=0\), proving stationarity with strictly positive finite prefactors. The point \((1,0)\) in (10.2) is essential: it is an attainable zero-affinity seam even though it is not in the two-dimensional interior of the union of the two triangles. Thus one must not replace the attainable set by the ordinary interior of its closure.

## 10.3 Positive trajectories, contraction, and global attraction

The nonnegative orthant is invariant, with strictly positive vector-field components whenever a coordinate is zero. Let \(M(t)=\sum_i(x_i+y_i)\). Exchange terms cancel in its derivative, and

\[
\dot M\le C-\delta M,
\qquad
C=\sum_i(k_{1i}+e^2k_{4i}+k_{2i}+2e k_{3i}).       \tag{10.8}
\]

The terms discarded in this inequality are \(-2\sum_i k_{3i}x_i y_i\). Hence positive trajectories cannot blow up in finite time. On a bounded trajectory each coordinate satisfies an inequality \(\dot q\ge a-bq\) for positive constants \(a,b\), obtained by retaining its positive reservoir input and bounding the coefficients of its loss terms. A strictly positive trajectory therefore remains positive and eventually lies in a compact subset of the positive orthant.

For clarity, the contraction estimate follows directly from the full Jacobian. In its \(x_i\) column the diagonal entry is

\[
-(k_{1i}+k_{4i})-k_{3i}y_i-\sum_{j\sim i}g_{ij}.
\]

The off-diagonal entries are \(-k_{3i}y_i\) in the \(y_i\) row and \(g_{ij}\) in neighboring \(x_j\) rows. Diagonal plus the absolute off-diagonal column sum is exactly \(-(k_{1i}+k_{4i})\). The corresponding quantity in the \(y_i\) column is exactly \(-k_{2i}\). Thus the Jacobian has induced \(\ell^1\) logarithmic norm at most \(-\delta\) throughout the positive orthant. Equivalently, apply the mean-value equation to a difference of two trajectories and take the upper right derivative of its \(\ell^1\) norm; the same column sums give \(D^+\|z-\widetilde z\|_1\le-\delta\|z-\widetilde z\|_1\). Integration proves (10.3).

To establish equilibrium existence without presupposing it, choose \(M_0>C/\delta\). On the region \(\sum_i(x_i+y_i)\le M_0\), the coordinate lower inequalities used above hold with fixed constants. Choose positive lower coordinate bounds small enough that the vector field points strictly inward on each lower face and their sum is below \(M_0\). Together with the upper total-mass bound they define a nonempty compact convex positively invariant set \(K\). For every \(\tau>0\), the time-\(\tau\) flow on \(K\) is a strict contraction and has a unique fixed point. Its time-\(s\) images are also fixed points of that same map, by the semigroup identity. Uniqueness therefore makes its trajectory constant, producing an equilibrium. Estimate (10.3) proves uniqueness and convergence from every positive initial condition. This completes the proof of Theorem 14. \(\square\)

## 10.4 What the unrestricted scalar envelope retains

The five distinct local basis points are
\((0,0),(0,1),(1,0),(2,0),(2,-1)\). Their convex hull is the parallelogram

\[
P_0=\operatorname{conv}\{(0,0),(0,1),(2,0),(2,-1)\},
\qquad |P_0|=2.                                  \tag{10.9}
\]

The two open triangles in \(R_0\) each have area \(1/2\), so \(|R_0|=1\). By Theorem 4 and Theorem 14, the complete elementary-probe envelope of the connected system is

\[
P_{N,G}=\overline{\operatorname{conv}R_0^N}=P_0^N,
\qquad
\frac{|R_0^N|}{|P_0^N|}=2^{-N}.                  \tag{10.10}
\]

The exchange reactions do not remove this gap. This calculation alone permits arbitrary positive finite local rates. The next theorem imposes one common rate interval and compares against the strongest scalar bounds available even with knowledge of that interval.

# 11. Exponential failure under a fixed positive rate interval

## 11.1 The rate-aware scalar envelope

Take \(G\) to be the path on \(N\) vertices. All local and exchange prefactors are now restricted to

\[
\boxed{1/32\le k_{ri},g_{ij}\le256.}             \tag{11.1}
\]

Let \(\mathcal A_N\) be the set of log equilibria obtained within this box and \(\mathcal C_N=\operatorname{conv}\mathcal A_N\). Theorem 14 shows that every member of \(\mathcal A_N\) is globally attracting and that every system in the box contracts in concentration \(\ell^1\) distance at rate at least \(1/32\).

**Theorem 15 (connected uniform-rate-box scalar obstruction).** The sets \(\mathcal A_N\) and \(\mathcal C_N\) are compact, \(\mathcal C_N\) is full dimensional, and \(\mathcal A_N\) has positive \(2N\)-dimensional volume. The intersection of all valid closed linear scalar inequalities for the box-constrained family is exactly \(\mathcal C_N\), but

\[
\boxed{
\frac{\operatorname{vol}_{2N}(\mathcal A_N)}
     {\operatorname{vol}_{2N}(\mathcal C_N)}
\le\left(\frac{16}{21}\right)^N.}                \tag{11.2}
\]

Thus even the optimal rate-aware scalar envelope has unattainable relative log-volume at least \(1-(16/21)^N\). The number of species grows, while molecularity, local reservoir potentials, graph degree, the prefactor interval, and the contraction-rate lower bound remain fixed.

## 11.2 A fixed quadrilateral of realizable targets

Define four log-coordinate targets, in cyclic order, by

\[
v_1=(1/8,1/16),\quad v_2=(1/8,13/16),\quad
v_3=(15/8,-1/16),\quad v_4=(15/8,-13/16),
\]

and set \(V=\{v_1,v_2,v_3,v_4\}\), \(Q=\operatorname{conv}V\). All four lie strictly inside the corresponding triangles of \(R_0\). The first-coordinate width of \(Q\) is \(7/4\); both vertical sides have length \(3/4\). Hence

\[
|Q|=21/16>1=|R_0|.                              \tag{11.3}
\]

For any tuple in \(V^N\), prescribe all exchange prefactors to be one and use (10.6)--(10.7). We verify that every resulting local prefactor lies strictly inside (11.1), with bounds independent of the path length and the chosen tuple.

At these four points the values of \(u+v\) are \(3/16,15/16,29/16,17/16\). From \(e^t-1>t\) for \(t>0\) and \(1-e^{-t}\ge t/(1+t)\),

\[
1/16<|e-e^{u+v}|<8,
\qquad
1/17<|e^v-1|<2.                                 \tag{11.4}
\]

For the first lower bound, the exponent is separated from one by at least \(1/16\), and the smaller exponential factor is greater than one. For the second, \(|v|\ge1/16\); the negative values give the stated denominator 17. The upper bounds use \(0< u+v<2\), \(|v|<1\), \(e<3\) and \(e^2<8\). The last numerical inequality follows, for example, from the elementary series bound \(e<11/4\).

The assembly-current magnitude is therefore below 16. Since \(1< x_i< e^2<8\) and every path node has at most two neighbors, its total exchange load has magnitude below 14. Consequently \(|D_i|<30\). Both denominators in (10.7) exceed \(1/8\) and are below seven; for the upper endpoint use \(e^2-e^{15/8}=e^{15/8}(e^{1/8}-1)>1/8\). It follows that

\[
1/7< k_{1i},k_{4i}<248.                           \tag{11.5}
\]

Equations (11.4)--(11.5), together with exchange prefactors equal to one, prove \(V^N\subseteq\mathcal A_N\). No exchange reaction is removed, and no local prefactor approaches zero or infinity as \(N\) increases.

## 11.3 Positive attainable volume in the same box

The conclusion does not rely on a zero-volume attainable family. Around each \(v_j\) take the closed log-coordinate square of sup-radius \(\eta=1/1024\), and let \(U\) be their disjoint union. All four squares lie in their respective open triangles. On \(U\),

\[
0< u<2,\quad 0< u+v<2,\quad
1/17<|v|<1,\quad |u+v-1|>1/17.
\]

Thus (10.6) gives \(k_2>1/17\), \(k_3>1/18\), with the same upper bounds eight and two as before. The estimate \(|D_i|<30\) remains valid for any tuple in \(U^N\). The two denominators in (10.7) exceed \(127/1024\), since both \(u\) and \(2-u\) are at least this number. Therefore

\[
k_{1i},k_{4i}<31\cdot1024/127<256,
\]

with the unchanged lower bound \(1/7\). The same construction with fixed exchanges equal to one proves

\[
U^N\subseteq\mathcal A_N,
\qquad
\operatorname{vol}_{2N}(\mathcal A_N)
\ge(16\eta^2)^N=65536^{-N}>0.                    \tag{11.6}
\]

## 11.4 Compactness and the volume comparison

For fixed \(N\), every equilibrium belongs to the compact positive concentration box \([1,e^2]^N\times[e^{-1},e]^N\), by Theorem 14. The equilibrium equations define a closed subset of the product of this state box and the compact parameter box (11.1). Its projection onto state coordinates is compact, and the logarithm is continuous on that positive box. Hence \(\mathcal A_N\) is compact; so is its convex hull \(\mathcal C_N\). Finite-dimensional separation identifies this hull with the intersection of all valid closed linear scalar inequalities.

The identity \(\operatorname{conv}(V^N)=(\operatorname{conv}V)^N\) follows by expanding products of the four convex-combination weights at each coordinate. The inclusion already proved therefore gives

\[
Q^N\subseteq\mathcal C_N,
\qquad
\operatorname{vol}_{2N}(\mathcal C_N)\ge(21/16)^N.
\tag{11.7}
\]

Theorem 14 gives \(\mathcal A_N\subseteq R_0^N\), whose volume is one. Combining (11.6)--(11.7) proves Theorem 15. \(\square\)

## 11.5 Interpretation and limits

Equation (11.2) concerns all linear tests of the full log-concentration vector, including tests coupling different nodes and tests using the exact kinetic-box constraints. It therefore cannot be repaired by adding more linear scalar probes or by sharpening their separate extrema. It is not merely a comparison with the unconstrained pathway envelope \(P_0^N\).

The counterfamily has actual internal exchange, only uni- or bimolecular reactions, bounded coordination, fixed reservoir potentials, positive finite kinetic margins, and a uniform concentration-contraction exponent. At equilibrium all activities and individual reaction affinities are bounded independently of \(N\). These properties exclude growing molecularity, diverging local driving, singular rate choices, and instability as explanations of the exponential relative gap. The number of species and reactions and the total available kinetic resources do grow; no assertion is made under a fixed total-system enzyme or throughput budget.

Volume is measured in the displayed natural log coordinates. The fraction is a geometric measure of the gap, not an experimental target distribution, an error probability, a relaxation-time guarantee at a fixed dimension-independent absolute tolerance, or an entropy-production rate. The value \(16/21\) is a concrete certified factor rather than an optimal one. Weighted least-squares geometry, convex separation, column-sum contraction estimates, and product-volume identities remain classical tools; the conclusion here is the connected chemical family and its simultaneous quantitative restrictions.

# 12. Reproducible certificates and evidence scope

The universal statements are established by the written proofs. The accompanying symbolic and exact-rational checks are finite diagnostics of the constructions and formulas, not replacements for those proofs.

For the inherited four-reaction example in Section 6, the retained exact certificate checks all six basis intersections, 120 integer probe directions, five weighted least-squares identities, and sign feasibility at 7,081 rational targets. A separately authored earlier certificate checks all 81 formal sign patterns and 3,111 rational targets. These historical records are preserved with their original provenance and are not added together as independent statistical experiments. Twelve numerical ODE trajectories illustrate the assembly convergence theorem; the numerical tolerances and residuals are recorded separately.

For Section 9, fourteen exact or symbolic checks verify both rank-two endpoint balances and separating products, the circuit reconstruction formula, and a genuinely three-dimensional example with simultaneous contraction and deletion. In that example a finite value \(T=100\) already gives a strict certificate. This single value is not asserted to work for every matrix.

For Sections 10–11, 222 rational checks verify the polygon area \(21/16\), small-square margins, compensation identities, and Jacobian column cancellation. A separate floating-point diagnostic enumerates 84 local path configurations at the four polygon vertices and checks their realized rates and stationary residuals. It is explicitly classified as a numerical diagnostic. Exponential-function estimates, existence and uniqueness, compactness, and the all-\(N\) volume comparison rely on the analytic arguments.

![The one-module attainable set, an attainable-vertex polygon, and certified dimension-dependent fractions.](figures/connected_gap.png)

The two triangular components in the left panel include their common point \((1,0)\) but exclude their other boundaries. The polygon \(Q\) is contained in the convex hull of the rate-constrained attainable set; the figure does not assert that it is the exact finite-box hull. The right panel displays upper bounds on attainable log-volume fractions, with the finite-box bound distinguished from the exact unrestricted ratio.

# 13. Prior work, contribution boundaries, and interpretation

## 13.1 Classical regression and chemical feasibility

Positive-diagonal weighted regression geometry substantially predates the present chemical application. Gilstein and Leamer [13] describe the possible weighted regression estimates through bounded polyhedra of residual hyperplanes. Hanke and Neumann [4] study scaled projections. Miao and Ben-Israel [2] establish geometry for approximate solutions, including nonconvex examples with triangular pieces joined at a point. Ben-Tal and Teboulle [14] give the basic-solution convex-hull representation; the corresponding corank-one formulas are also present in Miao and Ben-Israel [15]. The weighted least-squares identity, its determinant coefficients, the mere existence of nonconvex images, and the two-triangle geometry are not new claims of this paper. Theorem 13 concerns the complete universal matrix classification, including both obstruction types and a strict finite-weight lifting argument.

Positive-dependence alternatives and reaction-sign compatibility are equally established [5–7]. Himeoka et al. [16, Supplementary Proposition S2] give a positive-control stationarity criterion, including the role of zero-affinity reactions, and study global catalytic controllability. Their time-dependent control problem is distinct from the image of positive equilibria under fixed autonomous parameters. Theorem 14 supplies global attraction within the original displayed family, without claiming a general stability theorem for every full-rank chemical network.

## 13.2 Relation to thermodynamic bounds and earlier graph results

Liang, De Los Rios and Busiello [1] derive necessary thermodynamic affinity and concentration bounds. Theorem 4 identifies the complete scalar envelope in the independent-prefactor model, while Theorem 13 determines when its relative interior is fully realizable for all drivings. Closed-envelope boundary points may still require limiting rates. No sufficiency theorem is attributed to [1], and none of its necessary inequalities is contradicted.

Earlier companion manuscripts [19,20] treat finite graph-incidence models: for simple graphs universal log-ratio convexity is equivalent to the cactus property, with a precise parallel-channel extension. The graphical specialization of Theorem 13 is therefore prior work within this research programme and is not counted as a fresh result. The present theorem treats every real full-row-rank column configuration, including nongraphical stoichiometries and arbitrary dependences. Its row-coordinate normalization and contraction/deletion argument are stated for that wider class. The chemical family of Sections 10–11 supplies a separate quantitative consequence even without using Theorem 13.

The cactus criterion of Pardo-Guerra, Thapa and Washburn [21] concerns equality of nonlinear and linear Hodge selectors on graphs. Shared cycle structure is not by itself a claim of identical quantifiers or an independent novelty certificate for stationary images. The comparison is limited to the available text and the distinct objects actually defined.

## 13.3 What the finite-box obstruction adds

Sections 6–8 retain the explicit four-reaction example, its parameter family, an unbounded multiplicative approximation obstruction under growing driving, the minimal nonconvex scale, and the common-complex stable modification. Their restrictions remain part of those statements: near-total area in that family increases reaction order, and the stable modification changes the mechanism.

Theorems 14–15 address a different regime. Their reactions stay uni- or bimolecular, the reservoirs remain fixed, the internal system is connected, and all local kinetic coefficients remain in one finite interval bounded away from zero. The same unchanged mechanism has a unique global attractor for every allowed parameter vector. The negative matrix-measure criterion used to prove this is classical; see Russo, di Bernardo and Sontag [17]. The new conclusion is the simultaneous persistence of an exponential scalar-envelope gap under these restrictions. The comparison uses \(\operatorname{conv}\mathcal A_N\), the strongest rate-aware linear envelope, rather than substituting an unrestricted thermodynamic polytope that need not be sharp after imposing the box.

Fleming and Thiele [18] explicitly acknowledge nonconvex kinetic feasible sets and develop conic-relaxation techniques with a consistency objective. Our result does not assert that nonlinear feasibility restoration or their complete method must fail; it concerns linear scalar tests alone. Likewise, [9] studies a different single-edge perturbation geometry, and enzyme costs [10] impose resource constraints beyond those in this model.

## 13.4 Access limits and scope

The author text of [2] and the full accessible texts of [1,16–18] were examined. For Gilstein–Leamer [13] and Hanke–Neumann [4], publisher abstracts and secondary reproductions were inspected but the original full texts could not be obtained. The official 2025 seminar abstract [8] announces bounded-chamber geometry for thermodynamically feasible currents; its full proof was not available. These access limits prevent an exhaustive priority claim, and no theorem here relies on an uninspected proof. The written arguments are self-contained apart from standard finite-dimensional linear algebra, convex separation, elementary ODE theory, and product-measure facts.

The model is ideal deterministic mass action with chemostatted reservoirs and independently adjustable reversible prefactors. It does not treat nonideal activities, stochastic finite populations, spatial gradients, shared enzyme budgets, fixed internal totals in the full-row-rank open system, or a prescribed nonzero throughput. The finite-box example bounds resources per reaction and increases system size; it does not maintain a fixed total-system resource budget. Its log-volume fraction is coordinate-specific geometric information, not a probability distribution of experimental targets. No experimental realization, external peer review, or machine-checked verification is claimed.

# References

[1] S. Liang, P. De Los Rios, D. M. Busiello, “Thermodynamic Space of Chemical Reaction Networks,” Physical Review X 16, 041026 (2026). DOI: 10.1103/g875-ldn5. Author full text: https://arxiv.org/html/2407.11498v4 . Official article: https://journals.aps.org/prx/abstract/10.1103/g875-ldn5 .

[2] J. Miao and A. Ben-Israel, “The geometry of basic, approximate, and minimum-norm solutions of linear equations,” Linear Algebra and its Applications 216, 25–41 (1995). DOI: 10.1016/0024-3795(93)00093-F. Author PDF: https://benisrael.net/LP-APPROX-1-2COL.pdf .

[3] A. Forsgren, “On Linear Least-Squares Problems with Diagonally Dominant Weight Matrices,” SIAM Journal on Matrix Analysis and Applications 17(4), 763–788 (1996). DOI: 10.1137/S0895479895284014. Publisher abstract and metadata verified: https://epubs.siam.org/doi/10.1137/S0895479895284014 . Full text was not obtained; the abstract records the convex-combination and finite-polytope results as prior knowledge.

[4] M. Hanke and M. Neumann, “The geometry of the set of scaled projections,” Linear Algebra and its Applications 190, 137–148 (1993). DOI: 10.1016/0024-3795(93)90223-B. Publisher abstract and the reference in [3] inspected; full text not obtained.

[5] D. A. Beard, E. Babson, E. Curtis, H. Qian, “Thermodynamic constraints for biochemical networks,” Journal of Theoretical Biology 228, 327–333 (2004). DOI: 10.1016/j.jtbi.2004.01.008.

[6] M. P. Gerstl, S. Müller, G. Regensburger, J. Zanghellini, “Flux tope analysis: studying the coordination of reaction directions in metabolic networks,” Bioinformatics 35(2), 266–273 (2019). DOI: 10.1093/bioinformatics/bty550. Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC6330010/ .

[7] P. Dague, “Metabolic Pathway Analysis in the Presence of Biological Constraints,” Computation 9(10), 111 (2021). DOI: 10.3390/computation9100111. Full text: https://www.mdpi.com/2079-3197/9/10/111 .

[8] V. Lecomte, joint work with S. Dal Cengio and D. Ropers, “Mapping thermodynamically feasible metabolic states,” LIPhy research seminar, 13 November 2025. Official abstract only: https://liphy.univ-grenoble-alpes.fr/en/actualites/mapping-thermodynamically-feasible-metabolic-states .

[9] R. Bebon and T. Speck, “Mutual Linearity Is a Generic Property of Steady-State Markov Networks,” Physical Review Letters 136, 137401 (2026), DOI: 10.1103/jcm3-57d8. Official metadata and abstract verified: https://journals.aps.org/prl/abstract/10.1103/jcm3-57d8 .

[10] E. Noor et al., “The Protein Cost of Metabolic Fluxes: Prediction from Enzymatic Rate Laws and Cost Minimization,” PLoS Computational Biology 12, e1005167 (2016). DOI: 10.1371/journal.pcbi.1005167.

[11] M. Feinberg, “Chemical Oscillations, Multiple Equilibria, and Reaction Network Structure,” in Dynamics and Modeling of Reactive Systems (Academic Press, 1980), especially Theorem 8.1, p. 128. Author-authorized open copy: https://zenodo.org/records/10632656 . The theorem states uniqueness, local asymptotic stability and exclusion of positive nontrivial periodic orbits for reversible star-like systems; we do not attribute a global-convergence assertion to that displayed theorem.

[12] M. Feinberg, Foundations of Chemical Reaction Network Theory (Springer, 2019). DOI: 10.1007/978-3-030-03858-8. The publisher-accessible discussion of star-like systems and exponential convex minimization appears in Chapter 13 and Appendix 13.B, https://link.springer.com/chapter/10.1007/978-3-030-03858-8_13 . The complete book was not obtained.

[13] C. Z. Gilstein and E. E. Leamer, “The Set of Weighted Regression Estimates,” Journal of the American Statistical Association 78(384), 942–948 (1983). DOI: 10.1080/01621459.1983.10477044. Publisher abstract: https://www.tandfonline.com/doi/abs/10.1080/01621459.1983.10477044 . Original full text not obtained.

[14] A. Ben-Tal and M. Teboulle, “A geometric property of the least squares solution of linear equations,” Linear Algebra and its Applications 139, 165–170 (1990). DOI: 10.1016/0024-3795(90)90395-S. Publisher and institutional abstracts checked; the determinant identity was also checked in a later author-accessible treatment.

[15] J. Miao and A. Ben-Israel, “On lp-approximate solutions of linear equations,” Linear Algebra and its Applications 199, 305–327 (1994). DOI: 10.1016/0024-3795(94)90355-7. Author full text: https://benisrael.net/LP-APPROX-2.pdf .

[16] Y. Himeoka, S. A. Horiguchi, N. Shiraishi, F. Xiao and T. J. Kobayashi, “Local stabilizability implies global controllability in catalytically-controlled reaction networks,” Communications Physics (2026). DOI: 10.1038/s42005-026-02727-z. Publisher: https://www.nature.com/articles/s42005-026-02727-z . Author text including supplementary material: https://arxiv.org/html/2505.06834v3 . The author version uses “reaction systems” in its title; its version identifier is retained because displayed dates differ.

[17] G. Russo, M. di Bernardo and E. D. Sontag, “Global Entrainment of Transcriptional Systems to Periodic Inputs,” PLoS Computational Biology 6(4), e1000739 (2010). DOI: 10.1371/journal.pcbi.1000739. Full text: https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1000739 .

[18] R. M. T. Fleming and I. Thiele, “Variational kinetics: elementary reaction kinetics via conic optimisation,” arXiv:2607.25217v2 (2026), preprint. Full author text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13484415/ . This is not used as evidence of journal peer review.

[19] Collaborative multi-model research system, “Graph topology and log-convex kinetic steady-state spaces: Joint realizability beyond homogeneous thermodynamic probe bounds,” unpublished companion research manuscript (2026). The simple-graph and parallel-channel classifications are treated as prior results, not new results of the present paper.

[20] W. Wen, with a collaborative multi-model research system, “Fixed-affinity stationary design: a cactus criterion, probe blind spots, and exact activity budgets,” unpublished companion research manuscript (2026). Used for within-programme comparison; not a claim of external publication or independent priority.

[21] S. Pardo-Guerra, A. Thapa and J. Washburn, “The Cactus Criterion: When Nonlinear Hodge Theory Reduces to Linear on Graphs,” arXiv:2604.17775 (2026), preprint. https://arxiv.org/abs/2604.17775 .
