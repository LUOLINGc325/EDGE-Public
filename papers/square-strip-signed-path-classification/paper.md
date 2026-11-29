# Exact strip classification and sharp rectangle bounds in square combinatorial metamaterials

*Research manuscript · 29 November 2026*

## Abstract

We characterize all infinitesimal modes confined, in their diagonal deformation component, to a finite-width strip of the square bimodal metamaterial studied by van Mastrigt, Coulais, and van Hecke. The orientation pattern is arbitrary and periodic along the strip; the surrounding regions deform in the counter-rotating-squares mode. After removing the upper background motion, an orientation-dependent sign transforms the diagonal amplitude into a quantity that is constant along each row. We prove that the full compatibility space is linearly isomorphic to a system of nearest-row equations with coefficients in \(\{-1,0,1\}\), including both strip boundaries. Each equation either vanishes, pins one row amplitude to zero, or links two amplitudes with a sign. The exact dimension is the number of connected row components that are not pinned by a boundary, a local singleton constraint, or inconsistent parallel signs. Explicit reconstruction proves sufficiency and physical periodicity without an additional transfer-product condition. The classification yields a linear-time compressed description of the mode space and an arbitrary-width sufficiency result for the exact-two-corner pairing subclass of the proposed strip design rules. Four-corner vertices are included algebraically without interpreting them as counterexamples to an ambiguous pairing convention.

For an arbitrary open m-column by n-row rectangle, the same plaquette identity gives a second complete parameterization: the transformed diagonal amplitude is the sum of one column potential and one row potential. After fixing their one-dimensional gauge, all corner constraints act on m+n-1 variables, and one additional scalar supplies the global counter-rotation. This yields a sharp angular-mode bound of m+n for every rectangular size.

## 1. Problem and relation to earlier work

The square bimodal building blocks were introduced by Bossart et al. [7], whose vertex model and two-by-two supercell analysis already exhibit several mode-growth families. They provide a concrete setting in which geometric orientations control a large family of compatible internal motions. Earlier work identified strip modes computationally [1]. A transfer construction subsequently reduced strip compatibility to a set of \(W\) amplitudes, proved design rules for widths \(W=1,2,3\), and proposed rules for general width [2]. The corresponding discussion remained in the author's 2024 thesis [3], Section 2.8.4, pp.53–54. The thesis, Appendix A4.1.2, and the 2025 publication, Appendix A.3, also give direct integer-matrix and exact rational nullspace methods for arbitrary configurations [3,4]. Exact linear algebra and reduction to W coordinates are therefore credited prior methods, rather than novelty claims of this paper.

Our question is the following: for an arbitrary orientation pattern of width \(W\) and horizontal period \(L\), what is the complete angular mode space when all cells outside the strip have zero diagonal-mode amplitude? We retain every face and corner compatibility equation, including corner equations where the strip meets its surroundings. We seek both a necessary-and-sufficient characterization and an explicit reconstruction of every solution.

Reduction to \(W\) independent coordinates is already part of the transfer approach in Ref. [2]. Our contribution is a different normal form for those coordinates: an exact signed path system on the rows, valid for all orientation patterns and all corner multiplicities. Its derivation identifies which constraints are redundant, which transmit an amplitude, and which force an entire connected group of rows to remain in the background mode.

Graph descriptions and parity-dependent rigidity are also established ideas in metamaterials. Liu, Sigalov, Coulais, and Shokef obtained chains, frustrated odd loops, and exact mode counts for a distinct triangular \(T_1/T_2\) model [5]. We do not claim these general graph principles as new. The model-specific content here is the identity that converts the square building blocks' angular equations into a row system, the complete embedded-strip correspondence, and the reconstruction that resolves the boundary and periodicity conditions.

### Reading guide and notation

The central step is the plaquette identity in Lemma 1. For an embedded strip, the upper CRS region makes the transformed diagonal field constant along each row; Theorem 1 reconstructs every compatible mode from those row values. Theorem 2 then reduces counting and diagonal support to signed path components. For an open rectangle, the same identity permits both row and column potentials; Theorem 4 reconstructs the full angular field and gives the sharp dimension bound.

| Symbol | Meaning |
|---|---|
| \(W,L\) | Strip width and physical horizontal period |
| \(m,n\) | Number of columns and rows of an open rectangle |
| \(\alpha,\beta\) | Local CRS and diagonal amplitudes |
| \(e,n(c),\tau\) | Orientation signs, with \(\tau=e\,n(c)\) |
| \(t=\tau\beta\) | Transformed diagonal amplitude |
| \(\rho_j\) | Constant transformed amplitude on strip row \(j\) |
| \(x_i,y_j,\gamma\) | Rectangle potentials and the CRS seed, with \(x_1=0\) |

The strip dimension fixes the upper CRS background. The open-rectangle dimension includes one global CRS direction. Neither angular space includes Euclidean rigid motions.

## 2. Angular model and embedded-strip boundary conditions

### 2.1. Cells, orientations, and local amplitudes

Let \(L,W\geq 1\). A strip has columns \(i\in\mathbb Z\) and rows \(j=1,\ldots,W\), with rows increasing downward. The orientation field satisfies

\[
c_{i+L,j}=c_{i,j},
\qquad
c_{i,j}\in\{\mathrm{NE},\mathrm{SE},\mathrm{SW},\mathrm{NW}\}.
\tag{1}
\]

We work with real amplitudes; all formulas also define a rational linear system. Introduce two orientation signs,

\[
e(c)=
\begin{cases}
1,&c\in\{\mathrm{NE},\mathrm{SE}\},\\
-1,&c\in\{\mathrm{NW},\mathrm{SW}\},
\end{cases}
\qquad
n(c)=
\begin{cases}
1,&c\in\{\mathrm{NE},\mathrm{NW}\},\\
-1,&c\in\{\mathrm{SE},\mathrm{SW}\},
\end{cases}
\tag{2}
\]

and write \(\tau(c)=e(c)n(c)\). Thus \(\tau=1\) for NE and SW, and \(\tau=-1\) for SE and NW.

Each cell has a counter-rotating-squares (CRS) amplitude \(\alpha_{i,j}\) and a diagonal amplitude \(\beta_{i,j}\). In a normalization of the local mode basis used in Ref. [2], its four face-angle variations are

\[
\begin{aligned}
u&=-\alpha+(1+2n)\beta,&
v&=-\alpha+(1-2n)\beta,\\
l&=\alpha+(1-2e)\beta,&
r&=\alpha+(1+2e)\beta.
\end{aligned}
\tag{3}
\]

The selected corner has diagonal-angle variation \(-4\beta\); the other three corner variations are zero. Equation (3) states the complete local linear model used in this paper. In particular, \(\beta=0\) is precisely the local CRS subspace. A cell can have nonzero \(\alpha\) while remaining a CRS cell.

For clarity, the diagonal basis vectors \((u,v,l,r)\) are

| Orientation | \(e\) | \(n\) | \(\tau\) | Diagonal basis |
|---|---:|---:|---:|---|
| NE | \(1\) | \(1\) | \(1\) | \((3,-1,-1,3)\) |
| SE | \(1\) | \(-1\) | \(-1\) | \((-1,3,-1,3)\) |
| SW | \(-1\) | \(-1\) | \(1\) | \((-1,3,3,-1)\) |
| NW | \(-1\) | \(1\) | \(-1\) | \((3,-1,3,-1)\) |

The common CRS basis is \((-1,-1,1,1)\).

### 2.2. Compatibility residuals

Horizontal and vertical face compatibility mean, respectively,

\[
H_{i,j}:=r_{i,j}+l_{i+1,j}=0,
\qquad
V_{i,j}:=v_{i,j}+u_{i,j+1}=0.
\tag{4}
\]

For the vertex between columns \(i,i+1\) and rows \(j,j+1\), let

\[
A=(i,j),\quad B=(i+1,j),\quad
C=(i,j+1),\quad D=(i+1,j+1).
\]

The diagonal compatibility residual, divided by the common factor \(-4\), is

\[
J_{i,j}
=\mathbf1_{\mathrm{SE}}(c_A)\beta_A
+\mathbf1_{\mathrm{SW}}(c_B)\beta_B
+\mathbf1_{\mathrm{NE}}(c_C)\beta_C
+\mathbf1_{\mathrm{NW}}(c_D)\beta_D.
\tag{5}
\]

The corner equation is \(J_{i,j}=0\). We impose this equation regardless of whether zero, one, two, three, or four cells select the vertex. In particular, no pairing assumption has entered the model.

### 2.3. The upper gauge and the lower CRS region

A strip is embedded between CRS regions. Introduce virtual rows \(j=0\) and \(j=W+1\), with

\[
\beta_{i,0}=\beta_{i,W+1}=0.
\tag{6}
\]

Any compatible CRS field alternates its \(\alpha\) amplitude between neighboring cells. The upper CRS background can therefore be removed by subtracting a compatible global CRS field. We fix the resulting representative by

\[
\alpha_{i,0}=0.
\tag{7}
\]

If physical periodicity excludes a nonzero upper background, this normalization is already automatic. Otherwise it is a choice of representative after removing that one background motion.

We require all \(H_{i,j}=0\) for \(0\leq j\leq W+1\), all \(V_{i,j}=0\) for \(0\leq j\leq W\), and all \(J_{i,j}=0\) for \(0\leq j\leq W\). Terms from a virtual row in (5) vanish. The virtual lower amplitude \(\alpha_{i,W+1}\) is not fixed in advance; compatibility determines it. Any compatible virtual CRS row extends to a CRS half-plane by alternating signs.

Thus the upper face condition is \(u_{i,1}=0\), while the lower face condition is

\[
v_{i,W}+v_{i+1,W}=0.
\tag{8}
\]

Both boundary corner equations are additional parts of the definition. These are embedded-strip conditions, not the free-boundary conditions of an isolated strip cut out of the material.

### 2.4. Physical horizontal periodicity

The mode space \(\mathcal M(C)\) consists of solutions of (3)–(7) that satisfy

\[
\alpha_{i+L,j}=\alpha_{i,j},
\qquad
\beta_{i+L,j}=\beta_{i,j}.
\tag{9}
\]

Equation (9) is periodicity of the physical local amplitudes. A checkerboard change of variables can change the apparent boundary sign; we address that distinction in Section 4.3.

The dimension of \(\mathcal M(C)\) counts internal angular modes after fixing the upper CRS background. It does not include Euclidean rigid motions, which are absent from these local angular variables, and it does not automatically add a global CRS mode.

## 3. A local identity and constancy along rows

### Lemma 1. Plaquette identity

For an arbitrary assignment of \(\alpha,\beta\) on a plaquette, define

\[
\begin{aligned}
Q_{i,j}={}&
(1+e_A-n_A)\beta_A
+(1-e_B-n_B)\beta_B\\
&+(1+e_C+n_C)\beta_C
+(1-e_D+n_D)\beta_D,
\end{aligned}
\tag{10}
\]

and let

\[
t_{i,j}:=\tau(c_{i,j})\beta_{i,j},
\qquad
\Delta t_{i,j}:=t_{i,j}-t_{i+1,j}-t_{i,j+1}+t_{i+1,j+1}.
\tag{11}
\]

Then the following identities hold without assuming compatibility:

\[
H_{i,j}+H_{i,j+1}+V_{i,j}+V_{i+1,j}=2Q_{i,j},
\tag{12}
\]

\[
Q_{i,j}-4J_{i,j}=\Delta t_{i,j}.
\tag{13}
\]

At a virtual row we set \(t=0\); the signs assigned to that row are immaterial because its \(\beta\) is zero.

**Proof.** Substitute (3) into the left side of (12). Each \(\alpha\) occurs once with a plus sign and once with a minus sign, so it cancels. The coefficient of \(\beta_A\), for example, is
\((1+2e_A)+(1-2n_A)=2(1+e_A-n_A)\).
The other three coefficients give (10).

For (13), use

\[
\begin{aligned}
4\mathbf1_{\mathrm{SE}}&=(1+e)(1-n),&
4\mathbf1_{\mathrm{SW}}&=(1-e)(1-n),\\
4\mathbf1_{\mathrm{NE}}&=(1+e)(1+n),&
4\mathbf1_{\mathrm{NW}}&=(1-e)(1+n).
\end{aligned}
\]

Subtracting four times (5) from (10) leaves the coefficients
\(\tau_A,-\tau_B,-\tau_C,\tau_D\), which are exactly those in (11). ∎

### Lemma 2. Row-amplitude normal form

Every compatible embedded-strip mode has a unique vector
\(\rho=(\rho_1,\ldots,\rho_W)\) such that

\[
t_{i,j}=\rho_j,
\qquad
\beta_{i,j}=\tau(c_{i,j})\rho_j.
\tag{14}
\]

**Proof.** Compatibility and (12) give \(Q=0\); the corner equations and (13) then give \(\Delta t=0\). In the top plaquette, \(t_{i,0}=t_{i+1,0}=0\), so
\(-t_{i,1}+t_{i+1,1}=0\). Therefore \(t\) is constant along row 1. If it is constant along row \(j\), the equation \(\Delta t_{i,j}=0\) makes it constant along row \(j+1\). Induction proves the statement. Since \(\tau^2=1\), (14) follows and the \(\rho_j\) are unique. ∎

This proof does not require a perfect matching or a restriction on the number of selected corners at a vertex. It also does not use a horizontal transfer matrix.

## 4. Complete correspondence and explicit reconstruction

### 4.1. The reduced row equations

Set \(\rho_0=\rho_{W+1}=0\). For \(1\leq j\leq W-1\), define

\[
\begin{aligned}
a_{i,j}
&=-\mathbf1_{\mathrm{SE}}(c_{i,j})
+\mathbf1_{\mathrm{SW}}(c_{i+1,j}),\\
b_{i,j}
&=\phantom{-}\mathbf1_{\mathrm{NE}}(c_{i,j+1})
-\mathbf1_{\mathrm{NW}}(c_{i+1,j+1}).
\end{aligned}
\tag{15}
\]

At the boundaries, use

\[
\begin{aligned}
a_{i,0}&=0,&
b_{i,0}&=\mathbf1_{\mathrm{NE}}(c_{i,1})
-\mathbf1_{\mathrm{NW}}(c_{i+1,1}),\\
a_{i,W}&=-\mathbf1_{\mathrm{SE}}(c_{i,W})
+\mathbf1_{\mathrm{SW}}(c_{i+1,W}),&
b_{i,W}&=0.
\end{aligned}
\tag{16}
\]

All coefficients belong to \(\{-1,0,1\}\). The row solution space is

\[
\mathcal R(C)=
\left\{
\rho\in\mathbb R^W:
a_{i,j}\rho_j+b_{i,j}\rho_{j+1}=0
\ \text{for }i\bmod L,\ 0\leq j\leq W
\right\}.
\tag{17}
\]

The zero coefficients in (16) make the notation involving \(\rho_0,\rho_{W+1}\) harmless.

### Theorem 1. Exact embedded-strip correspondence

For every orientation pattern \(C\), the map

\[
\Phi:\mathcal M(C)\longrightarrow\mathcal R(C),
\qquad
\Phi(\alpha,\beta)_j=\tau(c_{i,j})\beta_{i,j},
\tag{18}
\]

is a linear isomorphism. Its inverse is given by (14) and

\[
\alpha_{i,1}=(1+2n_{i,1})\beta_{i,1},
\tag{19}
\]

\[
\alpha_{i,j+1}
=-\alpha_{i,j}
+(1-2n_{i,j})\beta_{i,j}
+(1+2n_{i,j+1})\beta_{i,j+1}
\quad(1\leq j<W).
\tag{20}
\]

The lower virtual amplitude is

\[
\alpha_{i,W+1}
=-\alpha_{i,W}+(1-2n_{i,W})\beta_{i,W}
=v_{i,W}.
\tag{21}
\]

**Proof: necessity.** Lemma 2 makes (18) well-defined. Substitute (14) into the four terms of (5). The signs of \(\tau\) at SE, SW, NE, and NW are, respectively, \(-1,1,1,-1\). Thus \(J_{i,j}=0\) becomes exactly (15)–(17), including the top and bottom cases. Equations (19)–(21) are forced by the vertical face equations and the fixed upper row. Therefore a given \(\rho\) can correspond to at most one fixed-top mode.

**Proof: sufficiency.** Take any \(\rho\in\mathcal R(C)\). Define \(\beta\) by (14), \(\alpha\) by (19)–(21), and the upper virtual row by (6)–(7). These formulas satisfy every vertical face equation. Substitution into (5) gives \(J=0\) because \(\rho\) satisfies (17).

The transformed field \(t\) is constant along each row, including the two zero virtual rows; hence \(\Delta t=0\). Equation (13) now gives \(Q=0\) at every seam. With \(V=0\), identity (12) reduces to

\[
H_{i,j+1}=-H_{i,j}.
\tag{22}
\]

The upper virtual row has \(H_{i,0}=0\). Applying (22) for \(j=0,\ldots,W\) proves every horizontal face equation, including the lower virtual row. The latter is precisely the alternating lower CRS condition (8).

Finally, \(C\) and \(\beta\) are \(L\)-periodic. The columnwise recurrence (19)–(21), with the same zero initial value in every column, makes \(\alpha\) \(L\)-periodic as well. Thus the reconstruction belongs to \(\mathcal M(C)\). Both directions are linear and inverse to each other. ∎

The boundary corner equations are essential to this proof: the top corner equations initiate the horizontal compatibility induction, and the bottom equations make the reconstructed lower region a compatible CRS region. Dropping them changes the problem.

### 4.2. Closed reconstruction formulas

The recurrence also has a useful closed form:

\[
v_{i,j}
=-4\sum_{m=1}^{j}(-1)^{j-m}e_{i,m}\rho_m,
\qquad
u_{i,j}=-v_{i,j-1},
\tag{23}
\]

where \(v_{i,0}=0\). Consequently,

\[
\alpha_{i,j}
=(1+2n_{i,j})\tau_{i,j}\rho_j
-4\sum_{m=1}^{j-1}(-1)^{j-1-m}e_{i,m}\rho_m.
\tag{24}
\]

To verify (23), note from (3) that \(v-u=-4n\beta=-4e\rho\), and use \(u_{i,j}=-v_{i,j-1}\). Equation (24) follows from the formula for \(u\).

These formulas distinguish diagonal support from total displacement support. A mode with \(\rho_j=0\) on some rows can still have a nonzero CRS amplitude there. The strip localization condition concerns \(\beta\), as required by the embedded-CRS definition.

### 4.3. Period parity and the antiperiodic sector

Theorem 1 includes physical periodicity; there is no further transfer-product obstruction to test. The lower amplitude \(v_{i,W}\) is both \(L\)-periodic and alternating between neighboring columns. Therefore

\[
L\text{ odd}\quad\Longrightarrow\quad v_{i,W}=0.
\tag{25}
\]

For odd period, the normalized strip is thus matched to zero CRS amplitudes on both sides. Equation (25) is a consequence of the row equations and reconstruction, not an omitted extra constraint.

This is consistent with the periodic-strip alternatives in Eq. (6) of Ref. [2]: a nonzero lower boundary fixes the multiplier according to the parity of \(L\), whereas a zero lower boundary permits either multiplier to be tested. Our physically periodic odd-\(L\) modes lie in the zero-lower-boundary branch. Permission to test an antiperiodic branch is not an assertion that its kernel is nonzero.

For comparison, impose physical antiperiodicity on the local amplitudes while keeping the same periodic orientation pattern and fixed upper CRS gauge. Lemma 2 still holds on the infinite horizontal cover. But \(t_{i+L,j}=-t_{i,j}\) and row constancy imply \(\rho_j=-\rho_j\), so \(\rho=0\). The vertical recurrence then gives \(\alpha=0\). Hence the fixed-top embedded-strip space has no nonzero physically antiperiodic mode.

This statement does not remove the global CRS field from the unrestricted problem: that field belongs to horizontal multiplier \((-1)^L\). Nor should physical antiperiodicity be confused with a staggered coordinate convention. For example, if \(p_{i,j}=(-1)^{i+j}v_{i,j}\), a physically periodic mode satisfies

\[
p_{i+L,j}=(-1)^L p_{i,j}.
\tag{26}
\]

Thus odd-\(L\) physical periodicity appears as antiperiodicity in \(p\). The boundary multiplier must be translated before comparing implementations.

## 5. Signed row components and the exact dimension

An equation in (17) has one of three forms:

| Nonzero coefficients | Equivalent constraint |
|---|---|
| Neither | No constraint |
| Exactly one | One row amplitude is zero |
| Both | \(\rho_{j+1}=\sigma\rho_j\), with \(\sigma=-a_{i,j}/b_{i,j}\in\{-1,1\}\) |

The boundary equations only contribute pins. At an internal seam, multiple columns can impose multiple signed links between the same two rows.

For \(j=1,\ldots,W-1\), let \(S_j\subseteq\{-1,1\}\) be the set of link signs occurring at seam \(j\). Form an undirected graph \(G\) on the row vertices \(1,\ldots,W\), with edge \(\{j,j+1\}\) exactly when \(S_j\neq\varnothing\). Mark a row as pinned if any singleton equation sets its amplitude to zero. If \(S_j=\{-1,1\}\), mark both endpoint rows as pinned as well. A connected component is called live when it contains no marked row.

### Theorem 2. Dimension and canonical generators

Let \(d(C)\) be the number of live components of \(G\). Then

\[
\dim\mathcal M(C)=\dim\mathcal R(C)=d(C).
\tag{27}
\]

Each live component \(K=[r,s]\) has a canonical row generator, normalized by \(\rho_r=1\), with

\[
\rho_j=
\begin{cases}
\displaystyle\prod_{m=r}^{j-1}\sigma_m,&j\in[r,s],\\
0,&j\notin[r,s],
\end{cases}
\tag{28}
\]

where \(\sigma_m\) is the unique sign in \(S_m\) on that component. The empty product is one. Reconstruction by Theorem 1 gives a basis of the full fixed-top strip-mode space.

**Proof.** If two opposite signs occur at one seam, the equations
\(\rho_{j+1}=\rho_j\) and \(\rho_{j+1}=-\rho_j\) force both endpoints to zero over \(\mathbb R\). Every signed link transmits a zero amplitude, so any component with a pin is identically zero.

On a live component, each occupied seam has a single sign. Its underlying graph is a path, so choosing one endpoint amplitude determines every other amplitude uniquely by multiplication by these signs. There are no further independent equations: all singleton equations are outside the live component, zero equations impose nothing, and every link agrees with the unique seam sign. Hence the solution space on each live component is one-dimensional. Different components involve disjoint row variables and may be assigned independent amplitudes. Formula (28) realizes this direct sum, and Theorem 1 transfers it to \(\mathcal M(C)\). ∎

The relevant frustration here can occur through two contradictory constraints across the same seam. One need not posit a large geometric loop in the strip: the reduced system is a path with possible parallel signed edges.

### Corollary 2.1. Active rows and irreducibility

For any solution, a row is diagonally active at every cell if and only if \(\rho_j\neq0\). A generator associated with a live component is active precisely on that contiguous row interval and has \(|\beta_{i,j}|=1\) there.

A mode active on every strip row exists if and only if every connected component is live. The full width supports a single irreducible diagonal-support component if and only if the row graph is connected and live. If several live components are present, the mode space splits canonically into narrower strip modes, even when one linear combination is active on all rows.

**Proof.** The first assertion follows from \(\beta=\tau\rho\) and \(|\tau|=1\). For full activity, choose a nonzero amplitude on every live component; a pinned component makes full activity impossible. The component basis from Theorem 2 proves the decomposition statement. ∎

## 6. Pairing rules as a precisely stated corollary

We now specialize to a pairing convention with no ambiguity about vertex multiplicity.

**Exact-two-corner hypothesis.** In one horizontal period of the embedded strip, every vertex selected by at least one strip cell is selected by exactly two strip cells. Every cell's selected corner is included. Vertices with four selected corners are outside this hypothesis.

The two cells at a selected vertex can form a horizontal pair, a vertical pair, or a diagonal pair. Direct substitution in (15) gives

\[
\begin{array}{c|c}
\text{Pair geometry}&\text{Reduced equation}\\ \hline
\text{Horizontal}&0=0\\
\text{Vertical between rows }j,j+1&\rho_{j+1}=\rho_j\\
\text{Diagonal between rows }j,j+1&\rho_{j+1}=-\rho_j.
\end{array}
\tag{29}
\]

For example, a vertical SE/NE pair contributes
\(-\rho_j+\rho_{j+1}=0\), whereas a diagonal SE/NW pair contributes
\(-\rho_j-\rho_{j+1}=0\). The other orientations give the same two relations.

### Corollary 3. Arbitrary-width sufficiency in the exact-two-corner subclass

Assume the exact-two-corner hypothesis. Suppose each internal seam contains vertical pairs or diagonal pairs, but never both; horizontal pairs are unrestricted. Let \(q\) be the number of seams containing at least one nonhorizontal pair. Then

\[
\dim\mathcal M(C)=W-q.
\tag{30}
\]

Every connected interval of rows linked across occupied seams supports one irreducible strip generator. In particular, if all \(W-1\) seams are occupied, there is exactly one generator, and its diagonal amplitude is nonzero at every cell.

**Proof.** Exact pairing creates no singleton equation, including at the top and bottom boundaries. Equation (29) gives at most one link sign at each seam, so there are no pins or contradictory signs. Every component is therefore live. A path on \(W\) vertices with \(q\) edges has \(W-q\) components, and Theorem 2 applies. ∎

Within this explicit subclass, mixed vertical and diagonal pair types at one seam force the adjacent component to have zero amplitude. Thus the absence of mixed types is also necessary for full diagonal activity within the subclass. This statement concerns a specified pairing convention; it is not a new interpretation of every use of “linked” in Ref. [2].

### 6.1. Four-corner vertices and the scope of the corollary

If all four cells select the common vertex, then the upper orientations are SE and SW and the lower orientations are NE and NW. Equation (15) gives \(a=b=0\): the corner equation vanishes automatically after the row normal form is imposed. Such a vertex may be interpreted combinatorially as two horizontal pairings.

For example, with rows written from top to bottom,

\[
C=
\begin{pmatrix}
\mathrm{SE}&\mathrm{SE}&\mathrm{SE}&\mathrm{SW}\\
\mathrm{NE}&\mathrm{NE}&\mathrm{NE}&\mathrm{NW}
\end{pmatrix}
\tag{31}
\]

has the one-dimensional row space \(\rho_2=\rho_1\), even though one vertex has four selected corners. Its generator is nonzero in \(\beta\) on all eight cells.

This example lies outside the exact-two-corner corollary and inside Theorems 1–2. It is not presented as a counterexample to the published design rules: whether a four-corner vertex violates a verbal uniqueness-of-link condition depends on whether a pairing is required to be the entire incidence relation or may be chosen within it. The arbitrary-orientation theorem bypasses that ambiguity by retaining the original linear corner equation.

## 7. Computation, examples, and exact checks

### 7.1. Linear-time compressed classification

For each vertex in one period, compute \((a,b)\) from at most four orientation tests. Record singleton pins and the two possible link signs at the appropriate seam. Scan the rows to identify connected components, propagate pins, and assign the products of signs in (28).

There are \(L(W+1)\) corner equations. The entire preprocessing therefore uses \(O(LW)\) elementary operations and \(O(W)\) auxiliary storage beyond the input. Its output is a compressed linear parameterization: one scalar for each live component, one component label and sign for each row, and the reconstruction recurrence (19)–(21).

This complexity statement does not mean that all entries of all reconstructed basis vectors can be printed in \(O(LW)\) time. A chosen mode can be evaluated in \(O(LW)\) arithmetic operations. Explicitly emitting \(d\) full basis fields takes \(O(dLW)\) output-sized work. The dimension and compressed representation require no matrix diagonalization or dense nullspace calculation.

### 7.2. Simple diagnostic designs

For even \(L\), take every row to alternate NE and NW. All selected corners pair horizontally; every reduced equation vanishes. Thus all \(W\) row amplitudes are independent and \(\dim\mathcal M=W\). In a \(6\times6\) example, changing the cell in row 3, column 1 from NE to SE pins that row and reduces the dimension from six to five.

A strip consisting entirely of NE cells has zero fixed-top mode space: the top boundary pins row 1 and subsequent singleton equations pin the remaining rows. The four-corner example (31), in contrast, has one live two-row component. These examples distinguish independent rows, local pinning, and cancellation at a multiply occupied vertex.

![Figure 1. Exact strip classification in three orientation designs. Each marked corner denotes the cell orientation; colors denote live row components. The left and middle panels show six independent rows and the loss of one component after a single-cell change. The right panel is the four-corner example (31), with one live two-row component. These are orientation and component diagrams, not deformed geometries.](figures/strip-designs.png){width=100%}

### 7.3. Finite exact-arithmetic validation

As an implementation check, we assembled the original compatibility matrix directly in the \(2LW\) variables \((\alpha,\beta)\), rather than assembling only the reduced row equations. Exact integer elimination with greatest-common-divisor normalization compared its nullity with (27). Reconstructed generators were substituted into every original equation.

The strip validation record contains the following exhaustive sizes:

| Width \(W\) | Period \(L\) | Orientation patterns |
|---:|---:|---:|
| 1 | 1 | 4 |
| 1 | 2 | 16 |
| 1 | 3 | 64 |
| 1 | 4 | 256 |
| 2 | 1 | 16 |
| 2 | 2 | 256 |
| 2 | 3 | 4096 |
| 3 | 1 | 64 |

These are 4,772 exhaustive cases. A further 160 cases sampled larger strips, with 40 cases each at \((W,L)=(3,3),(4,4),(5,6),(6,7)\). All tested periodic nullities agreed with the row classification, and every reconstructed generator had exactly zero residual. An additional 836 antiperiodic cases had zero fixed-top nullity. The 256 local orientation quadruples were checked against the plaquette identity. Odd-period reconstructions also satisfied the zero lower amplitude asserted in (25).

The implementation record identifies Python 3.12.14, random seed 20261129, and the verification script SHA-256

\[
\texttt{4d609319fad93b48463789a76b63ad8bfdeb4e1cbc95cf6050eac6824fb07642}.
\]

The associated files are *verify_exact.py* and *exact-strip-initial.json*. These finite checks support the implementation and indexing conventions. They do not replace the proofs of Theorems 1 and 2, do not constitute a proof of a nonlinear mechanism, and do not by themselves establish equivalence to a separately implemented coordinate rigidity matrix.

## 8. Additive potentials on open rectangles

The row normal form in Lemma 2 uses a CRS region above the strip. The same local identity also yields a complete description when that boundary assumption is removed. This section considers an open rectangle of the same angular model. It is a separate boundary-value problem: there are no virtual CRS rows and no horizontal periodic identification.

The related kinematic-graph treatment and example-specific row counting in Ref. [8, Chapter 2] are also prior work. The additive solution of a zero mixed difference is an elementary discrete integrability fact. The result below concerns its exact relation to the full square-building-block compatibility kernel, including an explicit reconstruction of all CRS amplitudes and a sharp dimension bound.

### 8.1. Open-boundary model and reduced corner map

Let the rectangle have \(m\geq1\) columns and \(n\geq1\) rows, with arbitrary orientations \(c_{i,j}\), where \(1\leq i\leq m\) and \(1\leq j\leq n\). Use the local amplitudes, orientation signs, face residuals, and corner residuals of Eqs. (2)–(5). Define the open angular solution space \(\mathcal A_{\mathrm{open}}(C)\) by exactly the following constraints:

\[
\begin{array}{ll}
H_{i,j}=0,&1\leq i<m,\quad 1\leq j\leq n,\\
V_{i,j}=0,&1\leq i\leq m,\quad 1\leq j<n,\\
J_{i,j}=0,&1\leq i<m,\quad 1\leq j<n.
\end{array}
\tag{32}
\]

There are no additional equations at the external boundary. In particular, an external corner does not acquire a diagonal compatibility equation merely because two neighboring cells select that corner. These are the open-boundary conventions of Ref. [2, Appendix A], and they differ from the embedded-strip conditions.

Introduce the potential space

\[
\mathcal P_{m,n}
=
\{(x,y)\in\mathbb R^m\times\mathbb R^n:x_1=0\},
\qquad
\dim\mathcal P_{m,n}=m+n-1.
\tag{33}
\]

For a potential pair, prescribe

\[
t_{i,j}=x_i+y_j,
\qquad
\beta_{i,j}=\tau(c_{i,j})(x_i+y_j).
\tag{34}
\]

For an interior vertex, retain the notation
\(A=(i,j)\), \(B=(i+1,j)\), \(C'=(i,j+1)\), and \(D=(i+1,j+1)\). The label \(C'\) here denotes a cell, to distinguish it from the full orientation pattern \(C\). Define the four incidence indicators
\(\eta_A=\mathbf1_{\mathrm{SE}}(c_A)\),
\(\eta_B=\mathbf1_{\mathrm{SW}}(c_B)\),
\(\eta_{C'}=\mathbf1_{\mathrm{NE}}(c_{C'})\), and
\(\eta_D=\mathbf1_{\mathrm{NW}}(c_D)\).
The reduced corner map
\(R_C:\mathcal P_{m,n}\to\mathbb R^{(m-1)(n-1)}\) is

\[
\begin{aligned}
(R_C(x,y))_{i,j}
={}&-\eta_A(x_i+y_j)
+\eta_B(x_{i+1}+y_j)\\
&+\eta_{C'}(x_i+y_{j+1})
-\eta_D(x_{i+1}+y_{j+1}).
\end{aligned}
\tag{35}
\]

This is precisely the original corner residual \(J_{i,j}\) after substituting (34), because the orientation signs at SE, SW, NE, and NW are \(-1,+1,+1,-1\). Equivalently,

\[
\begin{aligned}
(R_C(x,y))_{i,j}
={}&(-\eta_A+\eta_{C'})x_i
+(\eta_B-\eta_D)x_{i+1}\\
&+(-\eta_A+\eta_B)y_j
+(\eta_{C'}-\eta_D)y_{j+1}.
\end{aligned}
\tag{36}
\]

With \(x_1\) omitted from the list of unknowns, \(R_C\) is an integer matrix with \(m+n-1\) columns. Each row has at most four nonzero coefficients, all in \(\{-1,0,1\}\). If \(m=1\) or \(n=1\), its target has dimension zero and \(R_C\) is the zero map.

### Theorem 4. Complete open-rectangle kernel parameterization

For every orientation pattern on an open \(m\)-column by \(n\)-row rectangle, there is a constructive linear isomorphism

\[
\mathcal A_{\mathrm{open}}(C)
\cong
\ker R_C\oplus\mathbb R.
\tag{37}
\]

The real scalar \(\gamma\) specifies \(\alpha_{1,1}\). Given
\((x,y)\in\ker R_C\) and \(\gamma\in\mathbb R\), first define \(\beta\) by (34), set \(\alpha_{1,1}=\gamma\), and reconstruct the first row horizontally:

\[
\begin{aligned}
\alpha_{i+1,1}
={}&-\alpha_{i,1}
-(1+2e_{i,1})\beta_{i,1}\\
&-(1-2e_{i+1,1})\beta_{i+1,1},
\qquad 1\leq i<m.
\end{aligned}
\tag{38}
\]

Then reconstruct down each column:

\[
\begin{aligned}
\alpha_{i,j+1}
={}&-\alpha_{i,j}
+(1-2n_{i,j})\beta_{i,j}\\
&+(1+2n_{i,j+1})\beta_{i,j+1},
\qquad 1\leq j<n.
\end{aligned}
\tag{39}
\]

Here \(n_{i,j}=n(c_{i,j})\) is the orientation sign of Eq. (2), while the unindexed \(n\) is the number of rows. In particular,

\[
\dim\mathcal A_{\mathrm{open}}(C)
=m+n-\operatorname{rank}R_C
\leq m+n.
\tag{40}
\]

This dimension includes the internal global CRS mode. It is the dimension of the angular compatibility space; no Euclidean rigid-body coordinates are present in its definition.

**Proof: the general mixed-difference solution.**
For any solution of (32), the plaquette identity (12) gives \(Q_{i,j}=0\), and (13), together with \(J_{i,j}=0\), gives \(\Delta t_{i,j}=0\) at every interior plaquette. Thus
\[
t_{i+1,j+1}-t_{i,j+1}
=t_{i+1,j}-t_{i,j}.
\]
Every horizontal difference is independent of the row. Summing these differences from column 1 to column \(i\) gives
\[
t_{i,j}-t_{1,j}=t_{i,1}-t_{1,1}.
\]
Consequently the unique normalized potentials are
\[
x_i=t_{i,1}-t_{1,1},
\qquad
y_j=t_{1,j}.
\]
They satisfy \(x_1=0\) and \(t_{i,j}=x_i+y_j\). Conversely, every field of the form \(x_i+y_j\) has zero mixed difference. Uniqueness follows because column \(i=1\) determines every \(y_j\), and then row \(j=1\) determines every \(x_i\). The same argument applies to a single row or a single column: the relevant differences or sums are simply empty.

**Proof: necessity and uniqueness of reconstruction.**
The preceding argument assigns a unique pair \((x,y)\in\mathcal P_{m,n}\) to every compatible angular field. Since \(\tau^2=1\), its diagonal amplitudes are given by (34). Substituting into the original corner equations gives \(R_C(x,y)=0\). Set \(\gamma=\alpha_{1,1}\).

The horizontal face equations in the first row are exactly (38), so they determine its remaining \(\alpha\) amplitudes successively. The vertical face equations are exactly (39), so they determine every later row. Hence a prescribed triple \((x,y,\gamma)\) has at most one compatible reconstruction.

**Proof: sufficiency.**
Take \((x,y)\in\ker R_C\) and arbitrary \(\gamma\). Equation (38) makes every first-row horizontal residual zero, and (39) makes every vertical residual zero. By definition of \(R_C\), all interior corner residuals are zero. The additive field \(t=x+y\) has \(\Delta t=0\), so (13) implies \(Q=0\).

For each adjacent column pair, (12) therefore gives
\[
H_{i,j+1}=-H_{i,j}.
\]
Starting with \(H_{i,1}=0\), induction makes every horizontal residual zero. All equations in (32) have now been satisfied. There are no further boundary or periodicity conditions to impose. Thus (38)–(39) produce a member of \(\mathcal A_{\mathrm{open}}(C)\).

Extraction and reconstruction are linear and inverse to each other, which proves (37). Finally, rank–nullity on the \(m+n-1\) dimensional potential space, followed by the independent scalar \(\gamma\), gives
\[
\dim\ker R_C+1
=(m+n-1)-\operatorname{rank}R_C+1,
\]
which is (40). ∎

For fixed potentials, changing \(\gamma\) changes only the compatible CRS background:

\[
\alpha_{i,j}(x,y,\gamma)
=\alpha_{i,j}(x,y,0)+(-1)^{i+j-2}\gamma,
\qquad
\beta_{i,j}(x,y,\gamma)=\beta_{i,j}(x,y,0).
\tag{41}
\]

This follows directly from the homogeneous forms of (38) and (39). The scalar in (37) therefore has a definite physical meaning inside the angular model: it generates the global counter-rotation with \(\beta=0\). It is not a translation or a rigid rotation of the full framework.

### 8.2. Single-row and single-column limits

When \(n=1\), the rectangle has no interior corner or vertical equations. Theorem 4 gives
\(\dim\mathcal A_{\mathrm{open}}=m+1\) for every orientation sequence. There are \(m\) freely specified diagonal amplitudes and one seed \(\alpha\); the \(m-1\) horizontal equations determine all other \(\alpha\) amplitudes.

When \(m=1\), the same reasoning with the vertical recurrence gives
\(\dim\mathcal A_{\mathrm{open}}=n+1\). For \(m=n=1\), the dimension is two, recovering the two local modes of one building block. No extra end or corner condition is inserted in any of these cases.

### Corollary 4.1. Sharpness for every rectangular size

For every \(m,n\geq1\), the upper bound in (40) is attained. The attaining two-by-two pattern belongs to the p4m family already listed in Ref. [7, Supplementary Table S2]; we use it as a sharpness certificate, rather than claim a new material design. One attaining family is the rectangular truncation of the repeated orientation patch

\[
\begin{pmatrix}
\mathrm{SE}&\mathrm{SW}\\
\mathrm{NE}&\mathrm{NW}
\end{pmatrix}.
\tag{42}
\]

Equivalently, choose \(e_{i,j}=(-1)^{i-1}\) and \(n_{i,j}=(-1)^j\), with indices beginning at one. Then \(R_C=0\) on the whole potential space and
\[
\dim\mathcal A_{\mathrm{open}}(C)=m+n.
\tag{43}
\]

**Proof.**
Consider an interior vertex with upper-left cell \((i,j)\). If both \(i\) and \(j\) are odd, all four adjacent cells select that vertex: their orientations are SE, SW, NE, and NW in the order \(A,B,C',D\). In every other parity case, none of the four cells selects it. Thus each interior vertex has zero or four selected corners.

At an empty vertex, \(J=0\) identically. At a four-corner vertex, substitution of \(\beta=\tau t\) gives
\[
J_{i,j}=-t_{i,j}+t_{i+1,j}+t_{i,j+1}-t_{i+1,j+1}
=-\Delta t_{i,j}=0
\]
for every additive potential. Hence every row of \(R_C\) is zero. Theorem 4 gives (43). This reasoning is local to interior vertices and survives arbitrary truncation of the patch, so neither even side lengths nor a complete number of two-by-two patches is required. If one side has length one, there are no interior vertices and the conclusion remains valid. ∎

### 8.3. Computation and scope of the new result

The reduced open-rectangle matrix has \(m+n-1\) columns rather than \(2mn\) original angular unknowns; one CRS scalar is handled separately. Its sparse rows can be constructed in \(O(mn)\) operations, and a chosen potential solution can be reconstructed into a full angular field in \(O(mn)\) operations. Unlike the strip case, the general reduced matrix is not asserted to be a signed path: computing its rank or a basis for its kernel remains a linear-algebra problem. The simple dimension bound and sharp family do not eliminate that problem for arbitrary orientations.

The same exact verifier also checked 4,484 exhaustive open-rectangle orientation patterns, 120 larger sampled rectangles, and six sizes of the sharp family. Original angular nullities agreed with the reduced-corner formula in every case; selected kernel generators were reconstructed and checked with exact arithmetic. These are implementation checks, not substitutes for the all-size proof.

Independent model checks are useful here because boundary conventions directly affect the count. A separately implemented coordinate model was compared with the angular equations in 376 finite cases using exact rational ranks; every angular dimension equaled the coordinate-kernel dimension after removing the three planar rigid-body modes. The authors' unmodified public construction code [6] was also evaluated for the repeated patch (42) at sizes \(2\times2\), \(4\times4\), \(6\times6\), and \(8\times8\), obtaining respectively \(4,8,12,16\) internal modes. Provenance, orientation conversion, exact matrices, and outputs are recorded in the accompanying *REPRODUCTION.md* and the exact-arithmetic data files.

These computations support the stated model interpretation and indexing, but are finite evidence. Theorem 4 is proved for the explicit angular system (32); it does not assert a separately proved general isomorphism with every coordinate rigidity matrix. The finite examples themselves are not presented as an original research contribution.

For a complete \(t\)-by-\(t\) repetition of patch (42), the rectangle has \(m=n=2t\), so the angular theorem gives the all-size count

\[
\dim\mathcal A_{\mathrm{open}}(C_t)=4t,\qquad t\geq1.
\tag{44}
\]

For square side length \(\ell=2t\), the exact count is \(2\ell\), agreeing with the leading square-system scaling in Ref. [7, Supplementary Table S2]. That leading growth and its pattern are credited prior results. The added conclusions here are the arbitrary-orientation potential-space theorem, the universal upper bound, and exact sharpness for every rectangular truncation.

This count already includes the global CRS mode. Its existence guarantees at least one mode at each size; it does not by itself force a positive intercept in an affine growth formula. Here the potential space contributes \(4t-1\) dimensions and the CRS scalar contributes one. The possibility that a CRS mode lies in the span of other displayed modes is already discussed in Ref. [8, p.24]. The dimension formula here keeps that accounting explicit; it is not a reason to count the CRS direction a second time.

Equation (44) is a statement about this family and these open angular boundary conditions. It should not be promoted into a classification of all linearly growing configurations or all two-dimensional mode families. Nor does the open-rectangle theorem imply the same dimension under a periodic identification, CRS embedding, or externally pinned boundary. Each such problem imposes its own additional conditions on the reconstructed fields. As in the strip analysis, the results concern infinitesimal compatibility and make no assertion about finite-amplitude motion, stiffness, stability, or buckling.


## 9. Scope and interpretation

The main result is an exact classification of a specified embedded-strip angular kernel. It makes no assumption of statistical disorder or of large width. Its generality is over all finite orientation patterns of the stated period, with all corner multiplicities retained.

The upper CRS normalization matters for mode counting. A compatible global CRS field can be restored separately in a boundary sector that admits it. Euclidean rigid motions are not represented among the angular variables and must not be added to this dimension count. Likewise, the graph generators localize the diagonal component; their CRS tails may extend outside the active interval.

The open-rectangle theorem covers every finite open array in the specified angular model, leaving the rank of a smaller sparse matrix to be determined for a general orientation pattern. It does not give a universal closed growth formula under repeated tiling, prove that every linearly growing mode family consists only of strips, or establish the class-C equivalence conjecture discussed in Refs. [1,2]. The signed-path reduction specifically uses the zero-diagonal upper region; the open-rectangle problem instead has both row and column potentials.

The analysis is infinitesimal. It does not establish finite-amplitude deployability, nonlinear compatibility, stability, buckling thresholds, or stiffness in a compliant realization. Those questions require additional geometric or energetic analysis. The physical interpretation uses the angular model of the source construction and the finite coordinate checks in Section 8.3. A general coordinate-to-angular kernel isomorphism is not claimed as a separately proved theorem here.

The square angular compatibility system therefore has two explicit normal forms. Full embedded-strip boundaries give a row system of signed links and pins, yielding a complete arbitrary-width classification and constructive sufficiency in the exact-two-corner pairing subclass. Open rectangular boundaries give an additive row-and-column potential system, yielding a complete kernel parameterization and the sharp bound of one angular mode per row plus one per column. Priority beyond the cited literature remains subject to the normal process of literature comparison and external review.

## References

1. R. van Mastrigt, M. Dijkstra, M. van Hecke, and C. Coulais, “Machine Learning of Implicit Combinatorial Rules in Mechanical Metamaterials,” *Physical Review Letters* **129**, 198003 (2022). DOI: [10.1103/PhysRevLett.129.198003](https://doi.org/10.1103/PhysRevLett.129.198003).

2. R. van Mastrigt, C. Coulais, and M. van Hecke, “Emergent Nonlocal Combinatorial Design Rules for Multimodal Metamaterials,” *Physical Review E* **108**, 065002 (2023). DOI: [10.1103/PhysRevE.108.065002](https://doi.org/10.1103/PhysRevE.108.065002). Preprint: [arXiv:2306.07834](https://arxiv.org/abs/2306.07834). The angular model, strip boundary conditions, transfer construction, and general-width conjecture are the points of departure.

3. R. van Mastrigt, *Searching for Structure: Uncovering Combinatorial Rules to Design Metamaterials*, Ph.D. thesis, University of Amsterdam (2024), ISBN 978-94-93391-19-2. [Official repository record](https://dare.uva.nl/id/948760a9-36e6-4d98-ae5a-711a3abbb407).

4. R. van Mastrigt et al., “Prospecting for Pluripotency in Metamaterial Design,” *Physical Review Research* **7**, 023299 (2025). DOI: [10.1103/PhysRevResearch.7.023299](https://doi.org/10.1103/PhysRevResearch.7.023299).

5. W. Liu, T. A. Sigalov, C. Coulais, and Y. Shokef, “Combinatorial Design of Floppy Modes and Frustrated Loops in Metamaterials,” *Physical Review Letters* **136**, 038202 (2026). DOI: [10.1103/nqgr-tfb1](https://doi.org/10.1103/nqgr-tfb1). Accessible preprint: [arXiv:2503.12867v3](https://arxiv.org/html/2503.12867v3).

6. *CombiMetaMaterial*, computational code accompanying the source construction. [Official repository](https://uva-hva.gitlab.host/published-projects/CombiMetaMaterial) and [GitHub mirror](https://github.com/Metadude1996/CombiMetaMaterial). The inspected source-file blob identities and checksums are recorded in SOURCES.json and the reproducibility materials.

7. A. Bossart, D. M. J. Dykstra, J. van der Laan, and C. Coulais, “Oligomodal Metamaterials with Multifunctional Mechanics,” *Proceedings of the National Academy of Sciences* **118**(21), e2018610118 (2021). DOI: [10.1073/pnas.2018610118](https://doi.org/10.1073/pnas.2018610118). [Published manuscript](https://pure.uva.nl/ws/files/76276703/pnas.2018610118.pdf) and [Supplementary Information](https://pure.uva.nl/ws/files/76276701/pnas.2018610118.sapp.pdf), especially Table S2 and its leading-term convention.

8. A. A. Bossart, *Nonlocally-resonant Metamaterials*, Ph.D. thesis No.10467, EPFL (2023). [Official full text](https://infoscience.epfl.ch/record/306777/files/EPFL_TH10467.pdf). Relevant material: Chapter 2, pp.13–26; line-mode spectral discussion, pp.32–33; Appendix B, pp.97–99.
