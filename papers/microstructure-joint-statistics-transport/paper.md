# Joint local and cluster statistics do not determine effective conductivity

## Fixed-volume periodic constructions and a contrast–connection-width minimax law

**Research manuscript, frozen version 2 — 29 November 2026.**

Produced by a collaborative multi-model research system. This is a theoretical research manuscript, not an experimental report or an externally peer-reviewed publication.

## Abstract

We consider the information about effective electrical or thermal conductivity supplied by the complete distribution of a bounded observation window, the full directional two-point phase probabilities, and the full two-point cluster functions of both phases. We construct planar periodic two-phase media for which all these data agree exactly, while the effective conductivity tensors have parametrically different magnitudes in every direction. The period and phase fraction are fixed. A common conducting grid has half-width $\eta>0$; the remaining conducting channels retain a positive width independent of $\eta$. For phase conductivities $1$ and $\kappa$, the two tensors satisfy $K_-\preceq625[1+(\kappa-1)\eta]I$ and $K_+\succeq(\kappa/128)I$. Both conducting phases are connected in the infinite plane. An algebraic complementation of three tile types preserves every directed tile-pair count, while their arrangements change finite conducting clusters into crossing paths. The common thin grid removes the difference in global connectivity without removing the capacity difference. Over the class with the specified conducting-grid certificate, the minimax Thompson loss from the joint descriptor is $\tfrac12\log(\kappa/[1+(\kappa-1)\eta/2])$, up to a universal additive constant. The result concerns exact information, positive finite contrasts and full tensors, including randomized estimators. A full-period lineal-path measurement distinguishes the examples with a contrast-independent gap. No isotropic-tensor assumption is made.

## 1. Scientific question and relation to earlier work

Microstructure descriptions are often designed to retain information useful for predicting material properties. Pair statistics can be geometrically nonunique; cluster functions retain additional connectedness information; complete window distributions retain all local image information at a prescribed scale. These are different information objects.

The foundational cluster-descriptor work of Jiao, Stillinger and Torquato [1] investigates the usefulness of connectedness-sensitive information. Exact pair-statistics degeneracy and constructive extensions are developed in [2,3], and the quantitative degeneracy landscape is studied in [4]. Fernández and Fritzen [3] already compare effective conductivity tensors of pair-equivalent structures numerically, reporting differences of about 16% in their examples. We do not claim that different conductivity at the same pair statistics is new. Complete window distributions are used in the microstructure state-space proposal [5]. Recent finite enumerations [6] and conductivity-prediction experiments [7] also caution against treating a selected descriptor as universally complete.

Our question is a precise, independently formulated version of this property-information problem: does the combination of all local-window information and both full two-point cluster functions control effective conductivity uniformly in material contrast, and what quantitative connecting-channel information changes that conclusion? No cited author is asserted to have posed the exact theorem below. None of those papers is claimed to assert a universal uniqueness theorem that our result contradicts.

The contribution is the simultaneous satisfaction of the exact descriptor constraints, the continuous positive-conductivity construction, and matching quantitative bounds. The two-point decision argument is standard once the material construction is available. Our novelty search is finite; it does not certify worldwide priority.

## 2. Definitions and main statements

Let $Q=[-2,14)^2$, of area $256$. All media have period $16$ in both coordinates. Write $\langle f\rangle=|Q|^{-1}\int_Q f(x)\,dx$. A conducting phase $H$ is an open periodic set with a null-area boundary. The other open phase is $\operatorname{int}(\mathbb R^2\setminus H)$; values on interfaces do not affect the integrals. Set

$$
\chi=\mathbf1_H,\qquad a_{\kappa,\chi}=1+(\kappa-1)\chi,\qquad\kappa\ge1.
$$

The effective tensor is specified by the periodic cell formula

$$
e^T K_{\kappa,\chi}e
 =\inf_{u\in H^1_{\rm per}(Q)}
   \left\langle a_{\kappa,\chi}|e+\nabla u|^2\right\rangle. \tag{2.1}
$$

An additive constant in $u$ is immaterial. This uses the standard scalar periodic cell framework [8, Section 3]. Section 7 recalls the variational facts used below.

For $0<\rho\le1/2$, let $W_\rho=[-\rho,\rho]^2$. The complete window law is the law, in $L^1(W_\rho)$, of

$$
w\longmapsto\chi(U+w),\qquad U\ \hbox{uniform on }Q. \tag{2.2}
$$

It records orientation but does not record the absolute location of a window. It is much more information than a finite list of local moments.

For phases $i,j\in\{0,1\}$, write

$$
S_{ij}(z)=\langle\chi_i(x)\chi_j(x+z)\rangle,\qquad z\in\mathbb R^2, \tag{2.3}
$$

where $\chi_1=\chi$ and $\chi_0=1-\chi$ almost everywhere. Define

$$
C_i(z)=|Q|^{-1}\int_Q
 \mathbf1\{x,x+z\text{ lie in the same open phase-}i
              \text{ component of the infinite periodic medium}\}\,dx. \tag{2.4}
$$

These are infinite-cover component functions. In particular, a bounded component and its nonzero period translate are different components. A finite torus component label is not a substitute for (2.4). Open components are countable, so the integrands are measurable.

The joint observation is

$$
{\cal O}_\rho(\chi)=
 \bigl({\cal L}_\rho(\chi),(S_{ij}(z))_{i,j,z},(C_i(z))_{i,z}\bigr). \tag{2.5}
$$

All displacements are included, with their directions.

The square grid of half-width $\eta$ is

$$
G_\eta=\{x:\operatorname{dist}(x_1,2+4\mathbb Z)<\eta
             \ \hbox{or}\
             \operatorname{dist}(x_2,2+4\mathbb Z)<\eta\}. \tag{2.6}
$$

Its area fraction is $\eta-\eta^2/4\le\eta$.

**Theorem 2.1 (joint-descriptor transport separation).**
There is a fixed $f_0\in(0,1)$ such that, for every

$$
0<\eta\le1/1024,\quad \kappa\ge1,\quad0<\rho\le1/2,
$$

there are open periodic phases $H_-(\eta),H_+(\eta)$, both containing $G_\eta$, with the following properties.

1. Both have phase fraction $f_0$.
2. Both are connected in the infinite plane.
3. Their joint observations (2.5) are exactly equal.
4. Their effective tensors satisfy

$$
\begin{aligned}
 I&\preceq K_-\preceq625[1+(\kappa-1)\eta]I,\\
 (\kappa/128)I&\preceq K_+\preceq\kappa I. \tag{2.7}
\end{aligned}
$$

All principal tubes use the same unique radius $r(\eta)\in[3/32,1/8]$, nonincreasing and 32-Lipschitz in $\eta$. The grid width, rather than the principal-tube width, is the small geometric parameter.

The theorem does not say that the two tensors are scalar matrices. The inequalities hold in every direction without that assumption.

For positive definite matrices, use the Thompson order distance [9]

$$
d_T(A,B)=\inf\{t\ge0:e^{-t}A\preceq B\preceq e^t A\}. \tag{2.8}
$$

It measures the worst logarithmic multiplicative error in quadratic forms.

Let ${\cal A}_\eta$ consist of all open, period-$16$ phases with null-area boundary, phase fraction $f_0$, and $G_\eta\subset H$. The grid inclusion is an explicit geometric prior. It is not inferred merely from connectedness. Define the exact-observation minimax expected loss

$$
{\cal R}_{\kappa,\eta,\rho}
 =\inf_{\widehat K}\sup_{\chi\in{\cal A}_\eta}
       {\mathbb E}\,d_T(\widehat K({\cal O}_\rho(\chi),Z),K_{\kappa,\chi}), \tag{2.9}
$$

where the estimator may depend on the known $\kappa,\eta,\rho,f_0$, and $Z$ is auxiliary randomness independent of the specimen. Deterministic estimators are included. For each observation the output is a measurable random matrix in $\mathrm{Sym}_{++}(2)$, the symmetric positive definite cone.

**Theorem 2.2 (matching loss with a grid certificate).**
For $0<\eta\le1/1024$, $\kappa\ge1$, and $0<\rho\le1/2$, set $L=1+(\kappa-1)\eta/2$. Then

$$
\boxed{\
 \max\{0,\tfrac12\log(\kappa/L)-\log400\}
 \le {\cal R}_{\kappa,\eta,\rho}
 \le \tfrac12\log(\kappa/L).\ } \tag{2.10}
$$

The additive constant is uniform in all three parameters. This is not an exact risk formula. Equivalently, the risk is $\tfrac12\log(\kappa/(1+\kappa\eta))+O(1)$, uniformly in the stated ranges.

## 3. Three conducting templates

Tile centers are $4(i,j)$, $i,j\in\mathbb Z$, and a tile is a translate of $T=[-2,2]^2$. Its ports are
$N=(0,2)$, $E=(2,0)$, $S=(0,-2)$, $W=(-2,0)$.

The NE bend is the polygonal path

$$
N\to(0,1)\to(1,0)\to E.
$$

The other three bends NW, SE and SW are its coordinate reflections. Template A consists of NE and SW. Template B consists of NW and SE. Template J consists of the four straight segments joining the ports to the origin.

For $1/16\le r\le1/8$, the high phase in a tile is the open $r$-neighborhood of its centerlines, clipped to the tile. Matching port neighborhoods agree across edges. We then add $G_\eta$. The resulting global high phase is open; interfaces are finite unions of line segments and circular arcs per period and have area zero.

All three templates agree outside

$$
C=[-9/8,9/8]^2.
$$

Indeed, their noncommon centerline pieces lie in $[-1,1]^2$, and $r\le1/8$. Thus the common boundary collar has width at least $7/8$. Adding the same grid preserves this property.

**Lemma 3.1 (separation of distinct centerline components).**
In any A/B/J tiling, distinct global centerline components have distance at least $\sqrt2$.

*Proof.*
Within one A or B tile, the two bends have minimum distance $\sqrt2$; J has only one component. For side-adjacent tiles, two local pieces using the shared port are connected. Otherwise, after placing the left center at zero and the right center at $(4,0)$, either the left piece does not use E and lies in $x_1\le0$, or the right piece does not use W and lies in $x_1\ge4$. The other tile has respectively $x_1\ge2$ or $x_1\le2$, giving distance at least $2$. The remaining side directions follow by reflection. Every centerline in a centered tile lies in $|x_1|+|x_2|\le2$. Diagonally adjacent tiles are therefore separated by at least $2\sqrt2$, using projection on the diagonal. Nonadjacent tile boxes are separated by at least $4$ in one coordinate. These cases exhaust the possibilities. $\square$

The shapes are physical open tubes of positive width. No point contact, zero-width conducting line, or change of conductivity on a null set is used to create transport.

## 4. Balanced complementation and pair statistics

Work first on the tile group $D=(\mathbb Z/4\mathbb Z)^2$. Let
$q_\epsilon(t)=\mathbf1\{t_1+t_2=\epsilon\pmod2\}$.
For a binary mask $m$ satisfying

$$
\sum_D q_0m=\sum_D q_1m=4, \tag{4.1}
$$

assign the tile indicators

$$
J=m,\quad A=q_0(1-m),\quad B=q_1(1-m).
$$

For the complementary mask $1-m$, these become

$$
J'=1-m,\quad A'=q_0m,\quad B'=q_1m.
$$

Both tilings have $4$ A tiles, $4$ B tiles and $8$ J tiles.

**Lemma 4.1 (all directed tile-pair counts).**
For any two colors $p,q\in\{A,B,J\}$ and any $s\in D$,

$$
\sum_{t\in D}\mathbf1_p(t)\mathbf1_q(t+s)
 =
 \sum_{t\in D}\mathbf1_{p'}(t)\mathbf1_{q'}(t+s). \tag{4.2}
$$


*Proof.*
Put $Q_\epsilon(s)=\sum_{q_\epsilon(t)=1}m(t)m(t+s)$.
Translation by $s$ either preserves or exchanges the two parity classes; hence
$\sum q_\epsilon(t)m(t+s)=4$.
For two non-J colors, incompatible parities give zero on both sides. In the compatible case their original count is
$8-4-4+Q_\epsilon(s)=Q_\epsilon(s)$, the complementary count.
For a non-J color followed by J, both counts are $4-Q_\epsilon(s)$. Reverse the displacement for the opposite ordering.
Finally, the JJ count after complementation is
$16-8-8+\sum m(t)m(t+s)$, equal to its original value.
These cases cover all nine ordered color pairs. $\square$

**Lemma 4.2 (continuous all-displacement phase statistics).**
Any two tile assignments with equal directed color-pair counts have the same continuous $S_{ij}(z)$, for the same $r,\eta$, at every $z\in\mathbb R^2$.

*Proof.*
Write a point as $x=4t+\xi$, $\xi\in[-2,2)^2$.
For a fixed real displacement $z$, partition the $\xi$-tile into finitely many measurable pieces on which
$\xi+z=\xi'+4s$, with $\xi'\in[-2,2)^2$ and the same integer $s$.
On each piece the integral of $\chi(x)\chi(x+z)$ is a sum over the two template names, whose coefficients are exactly the ordered tile-pair counts at $s\bmod4$. The template product integral depends on $r,\eta,\xi,z$, but not on the arrangement. Equation (4.2) makes the sums identical. The one-point fractions agree, and the other $S_{ij}$ follow by replacing a phase indicator by one minus that indicator. Null interfaces do not change the integrals. $\square$

This lemma concerns directional correlations at all real displacements, not a radial average.

**Lemma 4.3 (complete window law).**
Assignments with the same counts of A, B and J have the same complete window law for $0<\rho\le1/2$.

*Proof.*
Condition on the center's relative position $\xi\in[-2,2)^2$. A window centered in this tile cannot reach the variable core of another tile: the latter is at least $7/8$ away from the tile boundary, while $\rho\le1/2$. Outside the current tile's core, all values are given by a common field of period $4$. The entire window is therefore a measurable function of $\xi$ and the current tile type, independent of every other tile label. A uniformly selected period cell chooses each type with the same frequencies in the two assignments. This yields equality of the distributions of whole windows, not just equality of selected test functions. $\square$

The same argument covers all measurable local features of the window and every finite joint phase event whose points lie inside it. It does not cover position-registered collections of windows.

## 5. The two masks and the infinite components

The low-layout J mask $m_-$, listed in rows $j=0,1,2,3$ and columns $i=0,1,2,3$, is

$$
m_-=
 \begin{pmatrix}
 1&1&1&0\\
 1&1&1&0\\
 1&1&0&0\\
 0&0&0&0
 \end{pmatrix},\qquad m_+=1-m_-. \tag{5.1}
$$

Each parity class contains four ones. In row-major binary indexing these masks are $887$ and $64648$. A one denotes J; a zero denotes A at even parity and B at odd parity.

Before adding the grid, the low-layout centerlines consist of translates by $16\mathbb Z^2$ of two finite connected sets $\Gamma_0,\Gamma_1$. The following table gives a complete certificate. An entry lists the tile column and its included local piece; the tile center is $4(i,j)$.

| Component | Tile row $j$ | Included pieces $(i,\text{piece})$ |
|---|---:|---|
| $\Gamma_0$ | $-1$ | $(-1,NE),(0,NW),(1,NE),(2,NW)$ |
| $\Gamma_0$ | $0$ | $(-1,SE),(0,J),(1,J),(2,J),(3,NW)$ |
| $\Gamma_0$ | $1$ | $(-1,NE),(0,J),(1,J),(2,J),(3,SW)$ |
| $\Gamma_0$ | $2$ | $(-1,SE),(0,J),(1,J),(2,SW)$ |
| $\Gamma_0$ | $3$ | $(0,SE),(1,SW)$ |
| $\Gamma_1$ | $2$ | $(2,NE),(3,NW)$ |
| $\Gamma_1$ | $3$ | $(2,SE),(3,SW)$ |

**Lemma 5.1 (finite-component certificate).**
The table and its period translates exhaust the low centerlines, without connecting distinct listed components. Moreover,

$$
\Gamma_0\subset[-4,12]^2,\quad c_0=(4,4),\qquad
 \Gamma_1\subset[8,12]^2,\quad c_1=(10,10). \tag{5.2}
$$


*Proof.*
Each bend has its named two ports and each J has all four. Check shared ports in the displayed integer coordinates. For each displayed port, the same physical point is the opposing port of another displayed piece in the same component. Each row can be followed to the next through these ports; all pieces in each listed component are connected. Modulo $4$, $\Gamma_0$ accounts for $56$ ports and $\Gamma_1$ for $8$, exactly once among the $64$ ports of the sixteen tiles. The local pieces agree with (5.1) and the parity rule. Thus no port or piece is missing, and none can connect to a different translate. Lemma 3.1 also prevents unplanned intersections between distinct components. The extrema in (5.2) follow directly by adding the local coordinates of the paths to their listed tile centers. $\square$

The certificate is also checked using integer arithmetic in the accompanying program. The proof is the finite table and port matching, not an unreported numerical topology calculation.

In the high layout, every tile in row $j=3$ and column $i=3$ is J. Its tube set therefore contains the entire horizontal bands around $x_2=12+16\mathbb Z$ and vertical bands around $x_1=12+16\mathbb Z$, each of half-width $r$. These direct channels will provide the tensor lower bound.

**Lemma 5.2 (connected high phase and confined low phase).**
After adding any grid with $\eta>0$, the high phase of either layout is connected in the infinite plane. Every low-phase component is confined to one tile interior.

*Proof.*
The grid is connected. Every local bend and every spoke touches a tile-edge midpoint and its tube has a nonempty open intersection with the grid. Thus every high-phase piece belongs to the grid component. The high grid covers all tile boundaries with positive width, so a low-phase path cannot leave its tile. $\square$

**Lemma 5.3 (both cluster functions).**
For the two layouts, $C_1(z)$ and $C_0(z)$ agree for every real displacement.

*Proof.*
By Lemma 5.2, $C_1=S_{11}$, and Lemma 4.2 applies.
For the low phase, let $E_{t,\alpha}$ be the open low components in a tile of type $t$. They are the same shapes whenever the tile type is the same. The low cluster integral is

$$
C_0(z)=\frac1{256}
 \sum_{t\in\{A,B,J\}} n_t
 \sum_\alpha\int_{\mathbb R^2}
       \mathbf1_{E_{t,\alpha}}(\xi)
       \mathbf1_{E_{t,\alpha}}(\xi+z)\,d\xi, \tag{5.3}
$$

where $n_A=n_B=4,n_J=8$, and each shape is embedded in one tile. Equality follows from the equal counts. Formula (5.3) uses the same lifted component at both points. In particular $C_0(z)=0$ if $|z|_\infty\ge4$, apart from immaterial endpoint boundaries; it is not computed by reducing $z$ modulo the period. $\square$

This also proves equality of the number-weighted distribution per period, modulo translation, of finite low-phase component shapes, and of their finite-point same-component correlations.

## 6. Fixing one phase fraction for all parameters

Let $V(r,\eta)$ be the mean high-phase area fraction with four A, four B and eight J tiles, including the grid. Because the templates are locally determined, this quantity is independent of their arrangement. Define

$$
f_0=V(1/8,0). \tag{6.1}
$$

The finite-width templates occupy positive area and leave open regions, so $0< f_0<1$.

**Lemma 6.1 (fixed-fraction radius).**
For every $0<\eta\le1/1024$, there is $r(\eta)\in[1/16,1/8]$ with $V(r(\eta),\eta)=f_0$.

*Proof.*
In each template the common east stub contains all points
$3/2< x_1<2,\ 1/16<|x_2|<1/8$ when $r=1/8$, and none of them when $r=1/16$. Other centerline pieces do not cover this rectangle. Its area divided by $16$ is $1/256$. Hence

$$
V(1/8,0)-V(1/16,0)\ge1/256.
$$

Adding the grid changes an area fraction by at most $\eta$. Therefore

$$
V(1/16,\eta)\le f_0-3/1024< f_0,\qquad
 V(1/8,\eta)\ge f_0.
$$

The area of a finite union of distance tubes varies continuously with $r>0$: the distance level sets here are finite unions of line segments and circular arcs and have area zero, so dominated convergence applies. The intermediate value theorem completes the proof. $\square$

The same chosen radius is used in both layouts. Neither the phase fraction nor the main-tube lower width depends on contrast.


**Lemma 6.2 (unique stable main-channel width).**
Extend $r(0)=1/8$. The fixed-fraction radius is unique, nonincreasing and 32-Lipschitz on $[0,1/1024]$. In particular,

$$
r(\eta)\ge1/8-32\eta\ge3/32. \tag{6.2}
$$


*Proof.*
For $1/16\le r_1< r_2\le1/8$, use the east-stub subrectangle
$3/2< x_1<7/4,\ r_1<|x_2|< r_2$. It stays outside the grid for every permitted $\eta$, and is covered only after increasing the radius. Thus

$$
V(r_2,\eta)-V(r_1,\eta)\ge(r_2-r_1)/32. \tag{6.3}
$$

This proves strict monotonicity and uniqueness. Increasing $\eta$ increases $V$, so the compensating radius is nonincreasing. At fixed $r$, the increase in $V$ from $\eta_1$ to $\eta_2$ is at most $\eta_2-\eta_1$: the added grid has this maximum fraction, since its fraction $\eta-\eta^2/4$ has derivative at most one. Apply (6.3) at $\eta_2$ to $r(\eta_2)\le r(\eta_1)$; the fixed-volume equations yield
$r(\eta_1)-r(\eta_2)\le32(\eta_2-\eta_1)$.
Comparison with $\eta=0$ proves (6.2). $\square$

## 7. Variational transport certificates

For periodic gradients, $\langle\nabla u\rangle=0$. The bounds $1\le a\le\kappa$ give

$$
I\preceq K\preceq\kappa I. \tag{7.1}
$$

The lower bound follows from
$\langle|e+\nabla u|^2\rangle=|e|^2+\langle|\nabla u|^2\rangle$;
the upper bound uses $u=0$.

A periodic vector field $j$ with distributional divergence zero satisfies
$\langle j\cdot\nabla u\rangle=0$. Weighted Cauchy--Schwarz gives

$$
e^TKe\ge
 \frac{(e\cdot\langle j\rangle)^2}
      {\langle |j|^2/a\rangle}, \tag{7.2}
$$

whenever the denominator is positive. We use only horizontal fields depending on the vertical coordinate and vertical fields depending on the horizontal coordinate. Their orthogonality to gradients follows directly by integration over full periodic coordinate lines; it extends from smooth to $H^1$ functions by density.

For completeness, (2.1) is a quadratic form. The zero-mean periodic gradient space is closed in the weighted $L^2$ space, by the periodic Poincare inequality and $1\le a\le\kappa$. Orthogonal projection of each constant vector field onto that space gives the minimizing gradient. The squared distance is a positive quadratic form in $e$, yielding a symmetric positive definite matrix. These standard Hilbert-space facts are used only to identify a tensor; the displayed energy bounds hold directly for the infimum.

**Lemma 7.1 (low-layout upper bound).**
For the phase constructed with $r\le1/8$,

$$
K_-\preceq625[1+(\kappa-1)\eta]I. \tag{7.3}
$$


*Proof.*
For each component $\Gamma_i+16n$, use anchor $c_i+16n$ and define a Lipschitz cutoff $\psi_{i,n}$ equal to $1$ at distance at most $r$ from that centerline, decreasing linearly to $0$ over an additional distance $1/2$. Its gradient is bounded by $2$. Lemma 3.1 makes the supports disjoint because their radii are at most $5/8$ and $5/4<\sqrt2$. On a support, the anchor distance is at most $8\sqrt2+5/8<12$, by (5.2).

For a unit vector $e$, set

$$
u_e(x)=-\sum_{i,n} e\cdot(x-c_i-16n)\,\psi_{i,n}(x). \tag{7.4}
$$

The sum is locally finite with disjoint supports, and it is period-$16$. The macroscopic gradient $e+\nabla u_e$ vanishes on every original high tube. Elsewhere

$$
|e+\nabla u_e|
 \le |e|(1-\psi)+|e\cdot(x-c_i-16n)|\,|\nabla\psi|
 \le1+12\cdot2=25.
$$

Only the added grid can have both high conductivity and nonzero trial gradient. Its fraction is at most $\eta$. The normalized energy is at most
$25^2[1+(\kappa-1)\eta]$.
Taking the infimum, and then scaling $e$, proves (7.3). $\square$

**Lemma 7.2 (high-layout tensor lower bound).**

$$
K_+\succeq(\kappa r/8)I\succeq(\kappa/128)I. \tag{7.5}
$$


*Proof.*
Let $H_r$ and $V_r$ be the full horizontal and vertical bands identified after Lemma 5.1. Each has fraction $p=r/8$. For $e=(e_1,e_2)$, take

$$
j_e=(e_1\mathbf1_{H_r},e_2\mathbf1_{V_r}).
$$

It is divergence-free, supported in the high phase, and
$\langle j_e\rangle=pe$, $\langle|j_e|^2\rangle=p|e|^2$.
The intersection of the bands creates no cross term because the two vector components are orthogonal. Formula (7.2) gives $\kappa p|e|^2$. $\square$

**Lemma 7.3 (general grid guarantee).**
Every medium in ${\cal A}_\eta$ satisfies

$$
K\succeq L I,\qquad L=1+(\kappa-1)\eta/2. \tag{7.6}
$$


*Proof.*
For an arbitrary corrector put $v=e+\nabla u$. The full-domain energy satisfies
$\langle|v|^2\rangle\ge|e|^2$.
The horizontal and vertical strips of $G_\eta$ each occupy fraction $p=\eta/2$. Use the field
$j=(e_1\mathbf1_{H_\eta},e_2\mathbf1_{V_\eta})$
on those strips. It is divergence-free, supported on $G_\eta$, and
$\langle j\rangle=pe,\ \langle|j|^2\rangle=p|e|^2$.
Cauchy--Schwarz restricted to $G_\eta$ gives

$$
(p|e|^2)^2
 =|\langle j\cdot v\rangle|^2
 \le p|e|^2\,\langle\mathbf1_{G_\eta}|v|^2\rangle.
$$

For $e=0$ the desired bound is immediate; otherwise cancellation gives a restricted-energy lower bound $p|e|^2$. Since
$a\ge1+(\kappa-1)\mathbf1_{G_\eta}$, the two bounds add for the same corrector:

$$
\langle a|v|^2\rangle\ge[1+(\kappa-1)p]|e|^2.
$$

Taking the infimum proves (7.6). $\square$

Lemmas 4.1--7.2 prove Theorem 2.1.

## 8. Prediction bounds and an additional separating observation

### 8.1. The minimax bound

The order definition of $d_T$ immediately gives its triangle inequality: compose two pairs of multiplicative Loewner inequalities and then take infima. Symmetry follows by reversing the inequalities. If $B\succeq qA$, then $d_T(A,B)\ge\log q$ whenever $q\ge1$, by testing the necessary inequality $B\preceq e^tA$ on a nonzero vector.

For the upper bound in Theorem 2.2, use the constant tensor

$$
\widehat K_*=\sqrt{\kappa L}\,I. \tag{8.1}
$$

Since $1\le L\le\kappa$, Lemma 7.3 and $K\preceq\kappa I$ imply
$d_T(\widehat K_*,K)\le\tfrac12\log(\kappa/L)$.

The two constructed media have exactly the same observation. Even for a randomized estimator, its output has the same distribution at the two media. Couple the two outputs by using the same auxiliary variable $Z$. The triangle inequality holds for every realization, so

$$
\max\{{\mathbb E}d_T(\widehat K,K_-),
          {\mathbb E}d_T(\widehat K,K_+)\}
 \ge\tfrac12d_T(K_-,K_+). \tag{8.2}
$$

The conclusion also holds if an expected loss is infinite. Their Loewner bounds give

$$
K_+\succeq
 \frac{\kappa}{128\cdot625[1+(\kappa-1)\eta]}\,K_-.
$$

Here $1+(\kappa-1)\eta=2L-1\le2L$ and
$2\cdot128\cdot625=160000=400^2$.
If $\kappa/L>400^2$, the distance lower bound therefore gives
$\tfrac12\log(\kappa/L)-\log400$; otherwise the asserted lower bound is zero and follows from nonnegativity. Taking the supremum over specimens and then the infimum over estimators proves (2.10). No commutation of the two tensors is used. Finally,
$(1+\kappa\eta)/2\le L\le1+\kappa\eta$ for the stated $\eta$, which proves the equivalent parameter scaling.

### 8.2. A lineal-path observation that separates this pair

Equality of the joint observation does not mean that no extra measurement can distinguish the examples. Define the full-period horizontal lineal-path probability

$$
P_\chi(16)
 =\Pr\{[U,U+16e_1]\subset H\},\qquad U\text{ uniform on }Q. \tag{8.3}
$$

The whole closed segment must lie in the open high phase. The event is measurable: its distance to the closed complement is positive precisely when this compact segment is contained in $H$. Boundary heights have measure zero in the calculation below.

**Proposition 8.1 (exact additional-observation gap).**
For the two constructed media,

$$
P_-(16)=\eta/2,\qquad
 P_+(16)=\eta/2+r(\eta)/8,\qquad
 P_+(16)-P_-(16)\ge3/256. \tag{8.4}
$$

The same formulas hold for vertical segments. Thus an observation of this single probability with absolute error strictly below $3/512$ distinguishes this pair, using threshold $\eta/2+3/512$.

*Proof.*
Periodicity means that a segment of length $16$ tests the entire horizontal periodic line; its starting horizontal coordinate does not matter. Every height in a horizontal grid strip succeeds, giving probability $\eta/2$.

Consider a height outside those strips, with local tile coordinate $y\in(-2,2)$. An A or B tile always leaves a gap at that height. If $|y|\le1/2$, its point $(0,y)$ has distance at least $1/(2\sqrt2)>r$ from either bend. If $|y|>1/2$, the point $(3/2,y)$ has distance at least $1/2>r$ from every bend. These points are outside the vertical grid as well. A J tile fills its entire horizontal interval exactly when $|y|< r$; if $|y|\ge r$, the point $(3/2,y)$ is uncovered.

Consequently a successful non-grid height must belong to an all-J row, within distance $r$ of its center. The low layout has no all-J row. The high layout has exactly one, of width $2r$ in a period of length $16$, disjoint from the horizontal grid strips. This proves the two equalities. Lemma 6.2 gives $r/8\ge3/256$. The columns have the same all-J counts, so the vertical proof is identical. The error guarantee follows because the threshold lies halfway between the lower value and the minimum possible upper value. $\square$

This is a sufficient distinction for this exhibited pair. It is not a proof that adding one lineal-path value identifies conductivity on the whole class. The lineal-path descriptor is established [10], and comparisons of lineal statistics and transport in same-pair-statistics Debye media already exist [11]. The result here is its exact separation of this pair with the stronger joint descriptor held fixed.

## 9. Interpretation, scale and limitations

At $\eta=1/(1024\kappa)$, the two tensor scales differ by order $\kappa$, and the logarithmic prediction loss grows as $\tfrac12\log\kappa+O(1)$. For fixed positive $\eta$, increasing $\kappa$ instead encounters a connection-capacity scale: the upper loss stays bounded in terms of $\eta$. The bottleneck regime changes when $\kappa\eta$ has order one.

The normalized period is fixed. For any physical observation half-width $R>0$, rescale lengths by $2R$, so that $R$ corresponds to $\rho=1/2$. The period then becomes $32R$; conductivity tensors are unchanged by uniform spatial rescaling in the cell formula. This does not assert failure of identification when an unbounded observation window is applied to a single fixed bounded-period specimen.

The complete window law includes every local image statistic at the specified scale. It does not include registered window locations or their spatial arrangement. It also does not include all global correlations of order three and above, or the global lineal-path function. No result about all possible morphological descriptors is claimed.

The grid hypothesis is a positive-capacity certificate for a specific material class. Mere global connectedness does not supply it. The construction has positive finite phase conductivities at every stated parameter value, and its grid has positive width. Letting $\eta$ depend on contrast is a genuine change of geometry and is explicitly part of the high-contrast family.

The constants are deliberately conservative. Some moderate parameters make the displayed lower risk bound zero. The result is a uniform theoretical obstruction with a matching parameter dependence, not an engineering error bar for a particular specimen. The present proof is two-dimensional scalar conduction; it makes no claim about three-dimensional elasticity, nonlinear transport, experimental validation, or isotropic random media.

## 10. Verification and reproducibility

The accompanying dependency-free JavaScript code checks the 144 directed color-pair/lag equalities for the exhibited pair, all 4,900 parity-balanced masks and their 705,600 pair/lag identities, the 64-port infinite-lift closure certificate, and exact rational squared distances between the finite centerline components and relevant translates. Bounding boxes exclude further translates. It also verifies the crossing high-layout bands.

These finite checks are supplementary. Continuous equality at every real displacement, the complete window laws, fixed phase fraction and the energy estimates are proved above. No finite pixel calculation is used as a replacement for these arguments. No finite-element conductivity values or Lean-checked theorem is claimed. The analytic refinement from version 1 changes the cutoff extension to $1/2$, its energy constant to $625$, and the general grid bound to $1+(\kappa-1)\eta/2$; the finite combinatorial certificate is unchanged.

## References

1. Y. Jiao, F. H. Stillinger and S. Torquato, *A superior descriptor of random textures and its predictive capacity*, PNAS **106** (2009), 17634–17639. DOI: [10.1073/pnas.0905919106](https://doi.org/10.1073/pnas.0905919106). Full text inspected.
2. Y. Jiao, F. H. Stillinger and S. Torquato, *Geometrical ambiguity of pair statistics. II. Heterogeneous media*, Physical Review E **82** (2010), 011106. DOI: [10.1103/PhysRevE.82.011106](https://doi.org/10.1103/PhysRevE.82.011106). Author manuscript inspected by the literature reviewer.
3. M. Fernández and F. Fritzen, *On the generation of periodic discrete structures with identical two-point correlation*, Proceedings of the Royal Society A **476** (2020), 20200568. DOI: [10.1098/rspa.2020.0568](https://doi.org/10.1098/rspa.2020.0568). Open article inspected.
4. C. J. Gommes, Y. Jiao and S. Torquato, *Density of States for a Specified Correlation Function and the Energy Landscape*, Physical Review Letters **108** (2012), 080601. DOI: [10.1103/PhysRevLett.108.080601](https://doi.org/10.1103/PhysRevLett.108.080601). Published metadata and accepted manuscript inspected.
5. D. Miley, E. Suwandi, B. Schweinhart and J. K. Mason, *Microstructure classification and the polycrystalline microstructure state space*, Acta Materialia **296** (2025), 121219. DOI: [10.1016/j.actamat.2025.121219](https://doi.org/10.1016/j.actamat.2025.121219). Published metadata and author manuscript inspected; the author manuscript has the earlier title *A Metric on the Polycrystalline Microstructure State Space*.
6. E. R. Cluff et al., *Quantifying Degeneracy in Two-Point Statistics for Small Two-Phase Composite Structures*, Journal of Composites Science **10** (2026), 119. DOI: [10.3390/jcs10030119](https://doi.org/10.3390/jcs10030119). Full article inspected. Its periodic component-label convention must not be silently identified with our infinite-cover definition.
7. K. Shah, P. Acar and G. D. Seidel, *Data-driven machine learning model for predicting multi-functional properties of CNT-polymer nanocomposites using conductivity-informed correlation functions*, Computational Materials Science **273** (2026), 114959. DOI: [10.1016/j.commatsci.2026.114959](https://doi.org/10.1016/j.commatsci.2026.114959). Published metadata and accessible abstract inspected; full text not obtained.
8. J. Vondřejc, J. Zeman and I. Marek, *An FFT-based Galerkin method for homogenization of periodic media*, Computers & Mathematics with Applications **68** (2014), 156–173. DOI: [10.1016/j.camwa.2014.05.014](https://doi.org/10.1016/j.camwa.2014.05.014); author source: [arXiv:1311.0089](https://arxiv.org/abs/1311.0089). Metadata, abstract and the relevant cell-problem sections were inspected during the development review. The standard variational framework is background; the energy arguments used here are given in Section 7.
9. A. C. Thompson, *On certain contraction mappings in a partially ordered vector space*, Proceedings of the American Mathematical Society **14** (1963), 438–443. DOI: [10.1090/S0002-9939-1963-0149237-7](https://doi.org/10.1090/S0002-9939-1963-0149237-7). The order metric is standard; the elementary properties required here are proved in Section 8.
10. B. Lu and S. Torquato, *Lineal-path function for random heterogeneous materials*, Physical Review A **45** (1992), 922–929. DOI: [10.1103/PhysRevA.45.922](https://doi.org/10.1103/PhysRevA.45.922). Official metadata and abstract inspected; this is the standard descriptor definition.
11. M. Skolnick and S. Torquato, *Understanding degeneracy of two-point correlation functions via Debye random media*, Physical Review E **104** (2021), 045306. DOI: [10.1103/PhysRevE.104.045306](https://doi.org/10.1103/PhysRevE.104.045306); author source: [arXiv:2107.12856](https://arxiv.org/abs/2107.12856). Author manuscript and the relevant lineal-path and transport sections inspected during secondary literature review.
