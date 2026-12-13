# Connected visible spectra and critical preparation robustness

## Research question and scope

We study finite, static,
reversible relaxation with a fixed equilibrium distribution and a fixed graph.
The resource is stationary mean jump activity, normalized to one. The initial
density is known only within a weighted Euclidean ball around a fixed interior
center. The generator may be chosen separately for every target precision.
All prescribed edges must be positive in an operational experiment; limits
of such designs may lose edges. This distinction is essential.

The first part develops the network criteria. The subsequent parts include the underlying results with their own numbering.


## Abstract

For an arbitrary finite connected graph, positive equilibrium and nonzero
interior preparation center, we prove that a preparation radius equal to a
fixed factor strictly greater than the target error gives an optimized
logarithmic arrival-time coefficient equal to the reciprocal of the supremal
visible spectral rate over connected supports. The theorem includes arbitrary
precision-dependent singular designs. Its central step is a uniform
semialgebraic lower bound relating forbidden low-mode overlap to the spectral
gap. For an edge dipole, equality with the nominal coefficient is equivalent
to connectivity of an explicit graph obtained by deleting one-sided endpoint
connections. For every bridge dipole we also settle the exact equality of
preparation radius and target error, and prove attainment of the connected
visible-rate optimum. For generic fixed centers the conclusion is stronger:
the absolute extra waiting time tends to zero at every fixed radius ratio.
The exceptional preparations lie on finitely many balanced graph-cut
hyperplanes. Exact double-star and four-cycle examples separate visible-mode
optimization from both fastest-gap design and exact eigenvector design. A
rate-linked, activity-one reversible three-state family has a third,
intermediate coefficient at exact radius equality, showing why that endpoint
requires separate hypotheses. These results concern the stated static,
finite-dimensional uncertainty model; they do not settle general temperature
preparation curves, nonreversible control, or arbitrary finite-precision
performance.

## 1. Common notation and main conclusions

For a finite connected simple graph \(G=(V,E)\), fix \(\pi_i>0\),
\(\sum_i\pi_i=1\), and \(h\ne0\) with
\(\sum_i\pi_i h_i=0\), \(1+h_i>0\). The physical center is
\(p_i=\pi_i(1+h_i)\). Let

\[
\mathcal H=L^2_0(\pi),\quad
\mathcal C=\{c\ge0:2\sum_{e\in E}c_e=1\},\quad
(L_cf)_i=\pi_i^{-1}\sum_j c_{ij}(f_i-f_j).
\]

The operational set \(\mathcal C_{\rm pos}\) has every prescribed edge
positive. The set \(\mathcal C_{\rm con}\) consists of closed designs
whose positive-edge support is connected; it may omit prescribed edges.
Write \(g(c)\) for the gap on \(\mathcal H\) and
\(\gamma_h(c)=\min\{\lambda:P_{\lambda,c}h\ne0\}\), including zero
when visible. Define

\[
\Gamma=\max_{c\in\mathcal C}\gamma_h(c),\qquad
\Gamma_{\rm con}=\sup_{c\in\mathcal C_{\rm con}}\gamma_h(c).
\]

For \(\delta\ge0\),

\[
R_\delta(c,t)=\sup_{u\in\mathcal H,\ \|u\|_\pi\le\delta}
\|e^{-tL_c}(h+u)\|_\pi,\qquad
T_\delta(\eta)=\inf_{c\in\mathcal C_{\rm pos}}
\inf\{t\ge0:R_\delta(c,t)\le\eta\}.
\]

All asymptotics fix the finite graph, equilibrium, nonzero center and stated
radius ratio before \(\eta\downarrow0\). The entire ball is physical for
sufficiently small \(\eta\). The repeated definitions in the proof parts
are identical; \(\mathcal C^\circ\) in Part B means
\(\mathcal C_{\rm pos}\). Section and equation numbers inside a proof
part refer to that part only.

| Label and proof location | Exact new conclusion | Scope and boundary |
|---|---|---|
| A, Theorem 3.1 | \(T_{\rho\eta}(\eta)/\log(1/\eta)\to1/\Gamma_{\rm con}\) | All finite graphs and fixed centers, \(\rho>1\); arbitrary target-dependent designs |
| A, Theorem 4.3 | \(\Gamma_{\rm con}=\Gamma_e\) iff the shared-neighbor repair graph is connected | Every edge dipole, every positive equilibrium, unrestricted activity simplex |
| A, Theorem 5.3 | A bridge dipole has coefficient \(1/\Gamma_e\) for \(\rho<1\), and \(1/\Gamma_{\rm con}\) for \(\rho\ge1\) | Both sides of the bridge may contain arbitrary cycles; connected optimum attained |
| B, Theorem N3 | \(T_{\rho\eta}(\eta)-T_0(\eta)\to0\) | Every fixed \(\rho\ge0\) if no graph bond has zero preparation imbalance |
| C | Exact \(\Gamma_{\rm con}=n^2/[2(9pq+5p+5q+1)]\) on uniform double stars | Includes all asymmetric positive conductances; can exceed the globally fastest full gap |
| B, Theorem N4 | A full-support four-cycle has visible rate \(170/157>g_*=1\) while no positive-rate h-eigen design exists | A rigorous witness, not a claim that \(170/157\) is the global visible optimum |
| D, Theorem E and (E16) | Exact equality can be a third regime | A specified one-parameter constrained family, not the unrestricted complete-graph simplex |

For edge \(uv\), the dipole is \(h=a(e_u/\pi_u-e_v/\pi_v)\) and
\(\Gamma_e=(\pi_u^{-1}+\pi_v^{-1})/2\). Its repair graph retains
\(uv\), all spectator-to-spectator edges, and the paired links from both
endpoints to their common neighbors. A single graph search decides whether
this graph is connected. For a general center, a bond is a nonempty proper
vertex set whose two induced sides are connected. Part B excludes the
hyperplanes \(\sum_{i\in S}\pi_i h_i=0\) for those bonds. This is an
open, dense, full-measure condition for fixed \(G,\pi\); the bounds are
not uniform as the center approaches the exceptional hyperplanes.

## 2. Dependence on earlier results


The nominal all-design theorem, finite Krylov certificate, subcritical
power-law uncertainty theorem, exact path-dipole laws, capped-path results,
complete-graph reset repair, eigenflow LP and small-support trace certificates
are inherited. None is counted as a new theorem here.

A central question is whether the structure of a general network decides the critical law.
Part A closes a general strictly-supercritical endpoint,
turns edge-dipole absence of a leading penalty into a topology criterion, and
settles the equality endpoint for every bridge. Part B addresses generic
preparations and shows that their absolute critical overhead vanishes.
Part C computes a genuinely multimode optimum on a nonpath family. These
results replace a path-versus-complete-graph dichotomy with a wider structural
classification. They do not prove that every remaining gap has disappeared.

The arbitrary-dimensional complete-graph relation between the best visible
rate and the best single-eigenvector rate remains unresolved. General
unrestricted-graph equality endpoints for arbitrary centers are not claimed.
The all-graph coefficient still contains a finite spectral optimization;
this paper does not supply a polynomial-time exact algorithm for every such
optimization. The general error ball is not silently replaced by a Gibbs
temperature curve or by a physical actuator's error manifold.

## 3. Mechanism and relation to established work

At \(\rho>1\), robust feasibility forces
\(g(c)t\ge\log\rho\). Near a disconnected design this only controls the
gap at order \(1/\log(1/\eta)\), so the earlier positive-gap compactness
argument does not close the endpoint. Part A proves that any attempted rate
above \(\Gamma_{\rm con}\) must have low-mode overlap at least a fixed
power of the gap. This contradicts the exponentially small overlap required
at the desired time. The compact semialgebraic power comparison is a classical
tool [S11]; the present contribution is the spectral-projector formulation
and its optimized robustness consequence, not a new inequality in real
algebraic geometry.

Fastest mixing under a rate budget [S1] supplies the gap-design background.
Initial-distribution-dependent mixing comparisons [S2] already warn that
changing the performance objective changes the optimal chain. Prescribed
Laplacian eigenvectors [S3] and invariant partition spaces [S10] are established
subjects. Spectral-mode cancellation in relaxation [S5] and its sensitivity
to preparation errors [S4] are also established. We do not claim the first
observation of slow-mode reactivation or of a target-dependent preparation
tolerance. Our claims concern full optimization over a specified static
design class, including singular target-dependent choices.

The results in [S6] and [S7] address different
objectives: Markovian thermal reachability with time-dependent elementary
controls, and thermomajorization of two relaxation trajectories. Their
theorems are not special cases of this weighted-Euclidean one-ball problem,
and this paper does not claim to solve their stated open directions. A bounded literature search is not a proof of worldwide priority.

## 4. Proof map and verification meaning

Part A establishes the all-graph endpoint, topology criterion and bridge
theorem, then states the finite-dimensional passive-system transfer.
Part B proves the balanced-cut characterization, uniform exclusion of
near-disconnected finite-time nominal optimizers, and vanishing absolute
overhead; it ends with an exact four-cycle witness. Part C gives an all-design
cyclic-space upper bound and an attaining double-star design. Part D proves
the intermediate equality coefficient and its reversible three-state
realization. The proofs are self-contained modulo the explicitly inherited
nominal-envelope theorem, elementary finite-dimensional spectral facts and
the attributed semialgebraic projection/power-comparison result.

Exact diagnostics verify finite identities and finite families. They cannot
certify a theorem quantified over all real parameters, literature priority,
or scientific value. No Lean proof or compiled theorem is asserted by this
mathematical manuscript.


## Part A. General-network critical laws

### 1. Model and two visible-rate constants

Let G=(V,E) be a finite connected simple graph with n>=2 vertices. Fix
pi_i>0 with sum_i pi_i=1, and a nonzero mean-zero density h satisfying h_i>-1.
The Hilbert space is H=L^2_0(pi), and Hnorm=||h||_pi. The compact activity-one
conductance class is

\[
 C=\{c\in[0,\infty)^E:2\sum_e c_e=1\},\qquad
 (L_cf)_i=\pi_i^{-1}\sum_{j:ij\in E}c_{ij}(f_i-f_j).
 \tag{1.1}
\]

The operational class C_pos has c_e>0 for every prescribed edge. The larger
class C_con consists of c in C whose positive-edge support is connected. Thus
C_pos is contained in C_con; C_con allows some prescribed edges to be zero,
but does not permit disconnected operation. Write g(c)>0 for the gap on H
exactly when c belongs to C_con.

Let gamma_h(c) be the smallest eigenvalue of L_c with nonzero h projection,
including zero if it is visible. Define

\[
 \Gamma=\max_{c\in C}\gamma_h(c),\qquad
 \Gamma_{\rm con}=\sup_{c\in C_{\rm con}}\gamma_h(c).
 \tag{1.2}
\]

Both are positive and finite. The first maximum and the nominal arrival law
are established in the baseline. The second supremum need not be attained;
the four-cycle example below illustrates this.

For delta>=0, set

\[
 R_\delta(c,t)=\sup_{u\in H,\ \|u\|_\pi\le\delta}
                  \|e^{-tL_c}(h+u)\|_\pi,
 \quad
 T_\delta(\eta)=\inf_{c\in C_{\rm pos}}\inf\{t\ge0:R_\delta(c,t)\le\eta\}.
 \tag{1.3}
\]

For delta=rho eta with rho fixed, the full ball is physical for all sufficiently
small eta because h_i>-1. Designs are static during an experiment but may
depend arbitrarily on eta. Throughout, ell=log(1/eta), and limits fix G, pi,
h and rho first.

### 2. A uniform polynomial overlap obstruction

We use the standard compact semialgebraic Lojasiewicz inequality: if A is a
compact semialgebraic set, f and g are continuous semialgebraic nonnegative
functions on A, and f=0 implies g=0, then g^N<=C f on A for some integer N>0
and C>0. A primary published statement is Theorem 1.1 of S. Basu and
A. Mohammad-Nezhad, *Improved effective Lojasiewicz inequality and applications*,
Forum of Mathematics, Sigma 12 (2024), e115, DOI 10.1017/fms.2024.66. Its
effective exponent improvements are not required or claimed here.

For transparency, only a weak polynomial bound is needed. It also follows
from Tarski-Seidenberg and an elementary one-variable argument: for s>0 let
mu(s)=min{f(x):x in A,g(x)>=s}, whenever the set is nonempty. It is positive,
bounded and semialgebraic. A quantifier-free formula for its graph has finitely
many nonzero defining polynomials. At each graph point at least one of these
polynomials must vanish, since otherwise their signs persist in a neighborhood
and would make the graph contain a two-dimensional open set. Their product
therefore gives a nonzero P(s,mu(s))=0. Remove the largest common power of the
second variable. Then P(s,0) is a nonzero polynomial, so |P(s,0)|>=a s^N for
small positive s after excluding its finitely many nonzero roots. Boundedness
of mu and of the other coefficients gives |P(s,0)|<=b mu(s). This proves
mu(s)>=a' s^N near zero. Compactness supplies the bound away from zero.
This explanation uses the standard semialgebraic projection theorem, not a
new claim about real algebraic geometry.

**Lemma 2.1 (overlap versus gap).** Fix r>Gamma_con. There are C_r>0 and an
integer N_r>0 such that for every c in C,

\[
 \big\|\mathbf 1_{[0,r)}(L_c)h\big\|_\pi^2
 \ \ge\ C_r\,g(c)^{N_r}.
 \tag{2.1}
\]

Here g(c)=0 on disconnected supports. The lemma bounds an entire low spectral
subspace, so eigenvalue crossings and multiplicities create no discontinuous
choice of eigenvector.

**Proof.** Pass to any fixed orthonormal coordinate system on H. The matrix
L(c) is affine in c, positive semidefinite and uniformly bounded on C. Consider
the compact semialgebraic set

\[
 A_r=\{(c,P):c\in C,\ P^T=P=P^2,\ PL=LP,\ PLP-rP\succeq0\}.
 \tag{2.2}
\]

Positive semidefiniteness can be expressed by principal minors. Set
f(c,P)=||(I-P)h||^2 and g(c,P)=lambda_min(L(c)). The latter is a continuous
semialgebraic function; for example its graph is specified by
L-gI positive semidefinite together with det(L-gI)=0. If f=0 and g>0, then
h lies in an invariant subspace with all eigenvalues at least r in a
connected-support design. This gives gamma_h(c)>=r>Gamma_con, a contradiction.
Thus f=0 implies g=0 on A_r. The compact semialgebraic inequality gives
f>=C_r g^{N_r}. For each c, choose P to be its spectral projector onto
eigenvalues at least r. It belongs to A_r and yields (2.1). QED.

### 3. Exact strictly supercritical endpoint on every graph

**Theorem 3.1 (all finite graphs, rho>1).** For every fixed rho>1,

\[
 \boxed{\displaystyle
 \lim_{\eta\downarrow0}\frac{T_{\rho\eta}(\eta)}{\log(1/\eta)}
       =\frac1{\Gamma_{\rm con}}.}
 \tag{3.1}
\]

This optimizes over all operational positive-edge designs, including those
whose rates and modal overlaps depend on eta without any imposed regularity.

**Upper bound.** Fix any c in C_con, with gamma=gamma_h(c)>0 and gap g>0.
Then

\[
 R_{\rho\eta}(c,t)\le Hnorm\,e^{-\gamma t}
                         +\rho\eta e^{-gt}.
 \tag{3.2}
\]

For any s>1/gamma, t=s ell makes both terms o(eta). If c has zero prescribed
edges, mix it with any fixed c_pos using weight eta^K, K>2. Duhamel's formula
and contraction give, uniformly on the preparation ball,

\[
 \|(e^{-tL_{c_\eta}}-e^{-tL_c})(h+u)\|_\pi
       \le C t\eta^K(Hnorm+\rho\eta)=o(\eta).
 \tag{3.3}
\]

This supplies an operational positive-edge design with the same coefficient.
Take gamma arbitrarily close to Gamma_con and then s down to its reciprocal.

**Lower bound.** Suppose c is operational and R_{rho eta}(c,t)<=eta. Opposite
perturbations along a gap eigenvector show

\[
 \rho\eta e^{-g(c)t}\le R_{\rho\eta}(c,t)\le\eta,
 \quad g(c)\ge\frac{\log\rho}{t}.
 \tag{3.4}
\]

The center itself also has residual at most eta. For any r>Gamma_con,

\[
 \|\mathbf1_{[0,r)}(L_c)h\|_\pi\le\eta e^{rt}.
 \tag{3.5}
\]

Combining with Lemma 2.1 gives the uniform finite-time obstruction

\[
 \eta e^{rt}\ge\sqrt{C_r}\left(\frac{\log\rho}{t}\right)^{N_r/2},
 \quad
 rt+\frac{N_r}{2}\log t
 \ge\ell+\frac{N_r}{2}\log\log\rho+\frac12\log C_r.
 \tag{3.6}
\]

The established upper bound ensures that near-minimizing feasible times are
O(ell); sequences with t/ell tending to infinity already satisfy the desired
lower bound. Divide (3.6) by ell. Its logarithmic correction vanishes, yielding
liminf t/ell>=1/r. Let r decrease to Gamma_con. QED.

**Why the new argument is needed.** At alpha<1 the old uncertainty bound
forces a positive gap at any finite-coefficient limit. Here it forces only a
gap of order at least 1/ell. Compactness alone does not suffice. Lemma 2.1
rules out an exponentially small forbidden low-mode overlap at a merely
logarithmically small gap. This is precisely the missing endpoint step.

**Corollary 3.2 (subpower overshoot).** The same limit holds for a varying
rho_eta>1 if

\[
 \log\rho_\eta=o(\ell),\qquad
 \log^+\!\frac1{\log\rho_\eta}=o(\ell).
 \tag{3.7}
\]

For example rho_eta=1+ell^{-k}, with fixed k>0, has the same coefficient.
The lower proof uses (3.6); the upper proof uses a fixed connected design and
log rho_eta=o(ell). No claim is made for rho_eta-1=eta^k or for rho_eta=1.

For comparison, the inherited nominal theorem and the elementary contraction
bound give, for every graph and every fixed 0<rho<1,

\[
 \lim_{\eta\downarrow0}T_{\rho\eta}(\eta)/\ell=1/\Gamma.
 \tag{3.8}
\]

To see the upper bound, use a closed nominal optimizer, t>(1/Gamma)ell, and
R<=||e^{-tL}h||+rho eta. There is a fixed spare fraction of eta; exponential
edge filling preserves it. The nominal lower bound supplies the reverse
inequality. Formula (3.8) is included to put the new upper-side endpoint in
context, not as a separate major contribution.

### 4. A graph-search criterion for edge dipoles

Fix an edge e={u,v}, orient it from u to v, and take

\[
 h=a(e_u/\pi_u-e_v/\pi_v),\qquad 0<a<\pi_v.
 \tag{4.1}
\]

Let W=V minus {u,v}, and let C_uv consist of the vertices in W adjacent to
both u and v. Define the **shared-neighbor repair graph** G_e to contain:

- the edge uv;
- every prescribed edge with both endpoints in W;
- both edges uw and vw for every w in C_uv.

It contains no edge from u or v to a neighbor of only one of them. Equivalently,
G_e is connected exactly when every component of the spectator graph G[W]
contains a common neighbor of u and v; the criterion is vacuous for W empty.

**Lemma 4.1 (nominal edge rate).** On every G containing uv,

\[
 \Gamma=\Gamma_e:=\frac12(\pi_u^{-1}+\pi_v^{-1}).
 \tag{4.2}
\]

When n>=3, its only maximizing closed design is c_e=1/2 and all other
conductances zero.

**Proof.** Let Hnorm^2=a^2(pi_u^{-1}+pi_v^{-1}). The Rayleigh mean of h is
sum_f c_f(h_i-h_j)^2/Hnorm^2. Its largest edge coefficient is uniquely on uv:
the other differences are zero, a/pi_u or a/pi_v, whereas the uv difference
is a(pi_u^{-1}+pi_v^{-1}). Thus gamma_h(c), which does not exceed this spectral
mean, is at most Gamma_e. The single-edge design makes h an exact eigenvector
of rate Gamma_e. Equality forces concentration on the uniquely largest edge.
QED.

**Lemma 4.2 (connected eigenrepair).** A design c in C_con with h as a
positive-rate eigenvector exists if and only if G_e is connected.

**Proof.** At any spectator w, the equation L_ch=lambda h=0 reads
c_wu/pi_u=c_wv/pi_v, with an absent edge interpreted as zero. Hence every
one-sided endpoint edge has zero conductance, so support(c) is contained in
G_e. Connected support therefore forces G_e connected.

Conversely suppose G_e connected. Give each spectator internal edge a positive
weight; give uv a positive weight; and, for each common neighbor w, set
c_uw=k_w pi_u and c_vw=k_w pi_v for any k_w>0. All spectator equations vanish.
At the endpoints the eigenvalue is

\[
 \lambda=c_{uv}(\pi_u^{-1}+\pi_v^{-1})+\sum_w k_w>0.
 \tag{4.3}
\]

The support is G_e and hence connected. Normalize all conductances to activity
one; the eigenvector relation and support are preserved. QED.

**Theorem 4.3 (exact topology criterion).** For every positive pi,

\[
 \boxed{\Gamma_{\rm con}=\Gamma_e
        \quad\Longleftrightarrow\quad G_e\text{ is connected}.}
 \tag{4.4}
\]

Consequently, for every fixed rho>1, the optimized leading time equals the
nominal value Gamma_e^{-1} precisely for those edges whose repair graph is
connected. When G_e is disconnected the leading coefficient is strictly
larger. The criterion itself is a finite graph-connectivity computation;
it does not require solving the full spectral optimization.

**Sufficiency.** Use Lemma 4.2 to choose a connected h-eigen design L_1.
Mix it with the single-edge optimum L_0. Every positive mixture is connected
and retains h as an exact eigenvector, with rate converging to Gamma_e as the
mixture weight tends to zero. This proves Gamma_con>=Gamma_e. The reverse
inequality follows from Lemma 4.1. For every fixed rho>0, including rho=1,
the fixed-mixture upper construction in Section 3 and the nominal lower bound
also give T_{rho eta}/ell -> Gamma_e^{-1}.

**Necessity.** Suppose Gamma_con=Gamma_e and choose c_k in C_con with
gamma_h(c_k)->Gamma_e. The Rayleigh mean also converges to its unique maximum,
so c_k converges to the single-edge design. Its Laplacian has exactly one
nonzero eigenvalue Gamma_e. By spectral continuity, for all sufficiently large
k there is exactly one eigenvalue near Gamma_e, while every other eigenvalue
on H is less than Gamma_e/2. Since gamma_h(c_k)>Gamma_e/2 eventually, h must
lie entirely in that one-dimensional top eigenspace. Thus c_k is a connected
h-eigen design, and Lemma 4.2 forces G_e connected. QED.

**Examples and limitations.** A triangle edge has connected G_e. More generally,
one can attach arbitrary spectator networks provided each spectator component
contains a common neighbor. This includes sparse graphs with many edges other
than uv that are bridges. Every edge in a triangle-free graph with n>=3 has
disconnected G_e, hence a strict upper-side critical penalty. This includes
cycles of length at least four, so the obstruction is not restricted to bridge
edges. The theorem does not yet decide rho=1 for every such nonbridge edge.

#### Four-cycle: a sharp example with an unattained connected supremum

Take uniform equilibrium on four vertices and edges uv, vx, xy, yu. For
0<b<1 set symmetric jump rates q_uv=q_xy=1-b and q_vx=q_yu=b. The stationary
activity is one. The eigenvalues are 0, 2b, 2-2b, 2. The edge dipole
h proportional to e_u-e_v lies in the two-dimensional antisymmetric space,
and has nonzero projections on both eigenvalues 2-2b and 2. Thus its visible
rate is 2-2b. The repair graph is disconnected, so h cannot be an eigenvector
of any connected design. Every such design has at least two visible
eigenvalues; their sum is at most tr L=4, hence gamma_h<=2. Therefore

\[
 \Gamma_e=4,\qquad\Gamma_{\rm con}=2,
 \quad
 \lim T_{\rho\eta}(\eta)/\ell=
 \begin{cases}1/4,&0<\rho<1,\\1/2,&\rho>1.\end{cases}
 \tag{4.5}
\]

No connected design attains gamma_h=2: if h has at least two distinct visible
eigenvalues, their sum is strictly greater than 2 gamma_h; if only one distinct
visible eigenvalue exists, h is an eigenvector, which is impossible. The
limit b->0 is disconnected. This example establishes why a supremum rather than a maximum is needed in (1.2).

### 5. The equality endpoint for every bridge-edge dipole

Assume uv is a bridge. Deleting it splits the vertices into A containing u
and B containing v. Put pi_A=sum_{i in A}pi_i, pi_B=1-pi_A, and

\[
 s=\mathbf1_A-\pi_A\mathbf1.
 \tag{5.1}
\]

For every connected-support design, c_e>0 and

\[
 L_cs=c_e(e_u/\pi_u-e_v/\pi_v),\qquad
 h=\frac a{c_e}L_cs.
 \tag{5.2}
\]

The two networks on either side can have arbitrary cycles, bottlenecks,
spectator symmetries or unequal equilibrium weights.

**Lemma 5.1 (disconnected limits force a small visible eigenvalue).** If
c_k belongs to C_con and converges to a disconnected c_0, then
gamma_h(c_k)->0. Moreover, after passing to a subsequence, either:

(i) there are eigenvalues lambda_k->0 whose unit eigenvectors have h overlap
bounded below by a positive constant; or

(ii) there are eigenvalues lambda_k->0 whose unit eigenvectors satisfy
|<h,f_k>_pi|>=K lambda_k for one fixed K>0.

**Proof.** If c_{0,e}=0, the endpoints u,v lie in different connected
components of support(c_0). The h mass on their components is respectively
a and -a. Therefore the projection of h onto ker L_{c_0} in H is nonzero.
The spectral projector of L_{c_k} onto the eigenvalues converging to zero
converges to this kernel projector. At least one normalized eigenvector in
that cluster has h overlap bounded away from zero. This is (i).

If c_{0,e}>0, u and v are in one component crossing the bridge. Because c_0
is disconnected, it has another component contained entirely in A or entirely
in B. On that component s is the nonzero constant pi_B or -pi_A. Thus the
projection of s onto ker L_{c_0} in H is nonzero. The same finite-dimensional
spectral-projector argument supplies a small-eigenvalue vector with
|<s,f_k>_pi|>=b>0. Equation (5.2), self-adjointness, and c_{k,e}<=1/2 give

\[
 |\langle h,f_k\rangle_\pi|
   =\frac a{c_{k,e}}\lambda_k|\langle s,f_k\rangle_\pi|
   \ge2ab\lambda_k.
 \tag{5.3}
\]

This is (ii). In both cases lambda_k is a positive visible eigenvalue tending
to zero, proving gamma_h(c_k)->0. QED.

**Corollary 5.2 (attainment and strict loss).** Gamma_con is attained by a
connected-support design. If n>=3 then 0<Gamma_con<Gamma_e.

**Proof.** Take a maximizing connected sequence. Its visible rates are
eventually bounded away from zero. Compactness and Lemma 5.1 force every
convergent subsequence limit to remain connected. The visible-rate function
is upper semicontinuous: an eigenvalue visible at a limit has a neighboring
spectral cluster with nonzero h projection for all nearby matrices, so it
bounds nearby visible rates from above up to an arbitrarily small error.
Alternatively the old finite Krylov positive-semidefinite certificate shows
that {gamma_h>=r} is closed. Thus the limit attains Gamma_con. Equality to
Gamma_e would force the single-edge design by Lemma 4.1, which is disconnected
when n>=3. QED.

**Theorem 5.3 (complete radius-ratio law for bridge dipoles).** For every
fixed rho>0,

\[
 \boxed{\displaystyle
 \lim_{\eta\downarrow0}\frac{T_{\rho\eta}(\eta)}{\ell}
 =\begin{cases}
  \Gamma_e^{-1},&0<\rho<1,\\
  \Gamma_{\rm con}^{-1},&\rho\ge1.
 \end{cases}}
 \tag{5.4}
\]

When n>=3 this is a strict jump, with the equality endpoint belonging to the
slower branch. Unlike the old path theorem, Gamma_con need not equal the
fastest spectral gap on an arbitrary network.

**Proof.** The subcritical case is (3.8); rho>1 is Theorem 3.1. The upper bound
at rho=1 follows from a connected optimizer and (3.2)-(3.3). It remains to
prove the lower bound at rho=1, and we give a proof that works for all rho>=1.

Take feasible operational designs c_k at eta_k->0 and times t_k with
t_k/ell_k bounded. Pass to c_k->c_0. Suppose c_0 is disconnected. In case (i)
of Lemma 5.1 the nominal residual alone gives
eta_k>=A e^{-lambda_k t_k}, hence t_k/ell_k->infinity, a contradiction.
In case (ii), choose a perturbation of length delta_k in the direction of
f_k with sign agreeing with its center overlap. Since delta_k>=eta_k,

\[
 \eta_k\ge R_{\delta_k}(c_k,t_k)
 \ge e^{-\lambda_k t_k}(\eta_k+K\lambda_k),
 \quad
 t_k\ge\frac1{\lambda_k}
           \log\left(1+\frac{K\lambda_k}{\eta_k}\right).
 \tag{5.5}
\]

For lambda_k->0 the right side divided by ell_k tends to infinity. One
elementary verification splits into lambda_k<=sqrt(eta_k), where
log(1+x)>=x/(1+x) gives a bound of order eta_k^{-1/2}, and
lambda_k>sqrt(eta_k), where the logarithm is at least ell_k/3 eventually and
division by lambda_k diverges. This contradicts bounded t_k/ell_k.

Thus c_0 is connected. Let gamma_0=gamma_h(c_0). A small isolated spectral
cluster around gamma_0 has h projection bounded away from zero and eigenvalues
at most gamma_0+epsilon for all large k. The nominal residual gives
liminf t_k/ell_k>=1/(gamma_0+epsilon). Let epsilon->0 and use
gamma_0<=Gamma_con. QED.

### 6. Finite-dimensional passive dissipative systems

The proof is not tied to graph coordinates. Let V be a finite-dimensional real
Hilbert space, let K be a compact semialgebraic subset of its positive
semidefinite self-adjoint operators, and let O be a nonempty operational subset
of K intersected with the positive definite operators. Assume O is dense in
that intersection. Fix h nonzero and define gamma_h(A) spectrally and

\[
 \Gamma_+=\sup_{A\in K,\ A>0}\gamma_h(A).
 \tag{6.1}
\]

With R_delta(A,t)=sup_{||u||<=delta}||exp(-tA)(h+u)|| and T computed over O,
for every fixed rho>1,

\[
 T_{\rho\eta}(\eta)/\log(1/\eta)\longrightarrow1/\Gamma_+.
 \tag{6.2}
\]

**Proof.** Lemma 2.1 applies verbatim with c replaced by A in K and gap
lambda_min(A). The lower argument (3.4)-(3.6) is unchanged. For the upper
bound, fix any positive definite A in K and t=s ell with
s>1/gamma_h(A). Its error is o(eta) by (3.2). Density provides an operational
A_eta arbitrarily close to A; choose it with ||A_eta-A||<=eta^K/(1+t), K>2.
The contraction/Duhamel bound is o(eta), so the same upper coefficient is
operationally feasible. Supremizing over A completes the proof. QED.

No convexity or common commuting repair is assumed. If O is dense in all K,
the displayed density condition follows automatically. The weaker condition
above is sufficient for the strictly supercritical theorem. This provides
a transfer principle for fixed polynomial design constraints or rate caps
once compactness, positive semidefiniteness and the operational density
condition have been separately verified. It does not assert that every
physical control system, nonreversible generator, or infinite-dimensional
dissipative system satisfies these hypotheses. In particular the edge graph
criterion in Section 4 is specific to the unrestricted graph conductance
simplex and is not silently extended to arbitrary caps.


## Part B. Balanced cuts and vanishing absolute overhead

### 1. Fixed model and inherited facts

Let \(G=(V,E)\) be a finite connected simple graph, \(n=|V|\ge2\), and
let \(\pi_i>0\), \(\sum_i\pi_i=1\). Work in

\[
 \mathcal H=\{f:\sum_i\pi_i f_i=0\},\qquad
 \langle f,g\rangle_\pi=\sum_i\pi_i f_i g_i.
\]

Fix \(h\in\mathcal H\setminus\{0\}\), put \(H=\|h\|_\pi\), and write

\[
 \mathcal C=\{c\in[0,\infty)^E:2\sum_e c_e=1\},\qquad
 \mathcal C^\circ=\{c\in\mathcal C:c_e>0\text{ for every }e\}.
\]

The reversible Laplacian is

\[
 (L_cf)_i=\pi_i^{-1}\sum_{j:\{i,j\}\in E}c_{ij}(f_i-f_j).
\]

Its gap on \(\mathcal H\) is \(g(c)\), equal to zero exactly when the
positive-conductance support is disconnected. Let

\[
 \gamma(c,h)=\min\{\lambda:P_{\lambda,c}h\ne0\},
 \qquad \Gamma=\max_{c\in\mathcal C}\gamma(c,h).
\]

Zero is included in this minimum. The baseline's compact visible-rate
theorem proves that \(\Gamma>0\) is attained and that the nominal envelope

\[
 E(t)=\min_{c\in\mathcal C}\|e^{-tL_c}h\|_\pi
      =\inf_{c\in\mathcal C^\circ}\|e^{-tL_c}h\|_\pi
\]

is continuous and strictly decreasing from \(H\) to zero. Its inverse
at \(0<\eta<H\) is the infimal nominal arrival time \(T_0(\eta)\), and

\[
 \frac{T_0(\eta)}{\log(1/\eta)}\longrightarrow\frac1\Gamma.
 \tag{1.1}
\]

For \(\delta\ge0\), set

\[
 R_\delta(c,t)=\sup_{u\in\mathcal H,\,\|u\|_\pi\le\delta}
       \|e^{-tL_c}(h+u)\|_\pi,
\]

and let \(T_\delta(\eta)\) be the infimum of feasible times using
\(c\in\mathcal C^\circ\). If the experiment is restricted to physical
probability distributions, assume \(1+h_i>0\) for every \(i\). Then every
fixed-ratio ball \(\delta=\rho\eta\) is physical for sufficiently small
\(\eta\). No thermodynamic implementation or nonlinear-dynamics assertion
is being made.

A **bond** means a proper nonempty set \(S\subset V\) such that both
induced graphs \(G[S]\) and \(G[V\setminus S]\) are connected. Define its
preparation imbalance by

\[
 b_h(S)=\sum_{i\in S}\pi_i h_i.
\]

Call the fixed preparation **bond-unbalanced** if \(b_h(S)\ne0\) for every
bond. This name is only shorthand for the displayed finite condition.

### 2. A precise characterization of disconnected visible designs

**Proposition N1.** The following are equivalent:

1. \(b_h(S)\ne0\) for every graph bond \(S\).
2. Every disconnected \(c\in\mathcal C\) has a nonzero kernel projection
   \(P_{0,c}h\ne0\).
3. Every disconnected \(c\in\mathcal C\) has \(\gamma(c,h)=0\).

**Proof.** The kernel of \(L_c\) consists of functions constant on each
connected component of its positive support. Consequently,

\[
 P_{0,c}h=0
 \quad\Longleftrightarrow\quad
 \sum_{i\in A}\pi_i h_i=0
 \text{ for every support component }A.
 \tag{2.1}
\]

Suppose a disconnected support satisfies (2.1). Contract its components
in the original allowed graph \(G\). The resulting quotient graph is
connected. Choose a spanning tree of this quotient and a leaf component
\(A\) of that tree. The set \(A\) is connected in \(G\), and its complement
is connected in \(G\): the other component sets are connected and the
spanning tree with the leaf removed supplies edges joining them. Thus
\(A\) is a graph bond, and (2.1) gives \(b_h(A)=0\). This proves \(1\Rightarrow2\).

Conversely, if a bond \(S\) is balanced, put positive conductances on
spanning trees of \(G[S]\) and \(G[V\setminus S]\), zero on every crossing
edge, and normalize total conductance to \(1/2\). This gives exactly two
support components, both of which are balanced because \(h\) is centered.
There is at least one internal edge to carry the activity: if both sides
were singletons, balance would force \(h=0\), which is excluded. Equation
(2.1) gives \(P_{0,c}h=0\). Thus \(2\Rightarrow1\). Finally \(2\Leftrightarrow3\)
follows from the definition of visible rate. Since \(h\ne0\), zero kernel
projection leaves a nonempty visible positive spectrum. QED.

**Corollary N1.1.** For a bond-unbalanced preparation, every maximizer of
\(\Gamma\) has connected support. In particular, if

\[
 \Gamma_{\rm con}=
 \sup_{c\in\mathcal C:\,g(c)>0}\gamma(c,h),
\]

then \(\Gamma_{\rm con}=\Gamma\), and the supremum on the left is attained.

**Proof.** The baseline supplies \(\Gamma>0\) and a maximizing point of the
compact class. Proposition N1 excludes all disconnected points from the
maximizing set. QED.

This does not require every prescribed edge to be positive at a maximizer.
Connected closed support and full prescribed support remain distinct.

### 3. The stronger finite-time compactness statement

**Lemma N2.** For a fixed bond-unbalanced \(h\), there exist constants
\(t_*>0\) and \(g_0>0\) such that **every** minimizer of \(E(t)\) has
\(g(c)\ge g_0\) whenever \(t\ge t_*\).

**Proof.** Choose one \(c^\dagger\in\mathcal C^\circ\), with gap
\(g_\dagger>0\). It supplies the uniform comparison

\[
 E(t)\le H e^{-g_\dagger t}.
 \tag{3.1}
\]

Let \(\mathcal D=\{c\in\mathcal C:g(c)=0\}\). This is compact. If it is
empty, take \(g_0=\min_{\mathcal C}g>0\), and there is nothing to prove.
Otherwise fix \(c^0\in\mathcal D\). Proposition N1 gives
\(a_0=\|P_{0,c^0}h\|_\pi>0\). Choose an isolated spectral neighborhood
of the zero eigenvalue of \(L_{c^0}\) small enough to lie below
\(g_\dagger/2\). The eigenvalues and the projector of this isolated cluster
depend continuously on \(c\), after the fixed conjugation by
\(\operatorname{diag}(\sqrt\pi)\). Thus there is a neighborhood
\(U_{c^0}\subset\mathcal C\) in which all eigenvalues in that cluster
are at most \(g_\dagger/2\) and the cluster projection of \(h\) has norm
at least \(a_0/2\). Orthogonality of spectral subspaces gives

\[
 \|e^{-tL_c}h\|_\pi\ge(a_0/2)e^{-g_\dagger t/2}
 \qquad(c\in U_{c^0},\ t\ge0).
 \tag{3.2}
\]

Finitely many of these neighborhoods cover the compact set \(\mathcal D\).
Let \(U\) be their union and \(a>0\) the minimum of their positive constants
\(a_0/2\). Every \(c\in U\) then obeys the lower bound
\(a e^{-g_\dagger t/2}\). Choose \(t_*\) so large that

\[
 a e^{-g_\dagger t/2}>H e^{-g_\dagger t}
 \quad(t\ge t_*).
\]

Equations (3.1)--(3.2) exclude \(U\) from the minimizing set for those
times. The complement \(K=\mathcal C\setminus U\) is compact and disjoint
from \(\mathcal D\), so continuity of the gap gives
\(g_0=\min_K g(c)>0\). Every minimizer lies in \(K\). QED.

The constants depend on the fixed \(G,\pi,h\). In particular, the lemma
does **not** give a uniform lower gap as \(h\) approaches a balanced-cut
hyperplane.

### 4. Vanishing absolute time overhead at the critical radius

**Theorem N3.** Let \(h\) be bond-unbalanced. For every fixed \(\rho\ge0\),

\[
 T_{\rho\eta}(\eta)-T_0(\eta)\longrightarrow0
 \qquad(\eta\downarrow0).
 \tag{4.1}
\]

More precisely, with the \(g_0\) from Lemma N2 and sufficiently small
\(\eta\),

\[
 0\le T_{\rho\eta}(\eta)-T_0(\eta)
 \le \frac1{g_0}
       \log\left(1+\rho e^{-g_0T_0(\eta)}\right).
 \tag{4.2}
\]

In particular, for every fixed \(\rho>0\), including \(\rho=1\),

\[
 \frac{T_{\rho\eta}(\eta)}{\log(1/\eta)}
 \longrightarrow\frac1\Gamma.
 \tag{4.3}
\]

**Proof.** Let \(t_\eta=T_0(\eta)\), so that \(E(t_\eta)=\eta\), and pick
any closed minimizer \(c_\eta\) at that time. For small enough \(\eta\),
\(t_\eta\ge t_*\); hence \(g(c_\eta)\ge g_0\). For \(s\ge0\),

\[
 \begin{split}
 R_{\rho\eta}(c_\eta,t_\eta+s)
 &\le e^{-g_0s}\|e^{-t_\eta L_{c_\eta}}h\|_\pi
       +\rho\eta e^{-g_0(t_\eta+s)}\\
 &\le\eta e^{-g_0s}(1+\rho e^{-g_0t_\eta}).
 \end{split}
 \tag{4.4}
\]

Set \(s=g_0^{-1}\log(1+\rho e^{-g_0t_\eta})\). The right side is
\(\eta\). For any extra time \(\varepsilon>0\), contraction by the positive
gap makes it strictly below \(\eta\). Approximate \(c_\eta\) by full-support
conductances, for example by mixing with \(c^\dagger\). For this fixed
\(\eta,s,\varepsilon\), continuity of the exponential and of the supremum
over the compact ball preserves strict feasibility under a sufficiently
small mixture. Letting \(\varepsilon\downarrow0\) proves the upper bound in
(4.2) for the original strictly positive-support infimum. The lower bound
holds because the uncertainty ball contains \(u=0\). Since
\(t_\eta\to\infty\), (4.1) follows. Equation (4.3) follows from the inherited
nominal theorem (1.1). QED.

An explicit polynomial upper bound follows without strengthening the
baseline nominal asymptotics. Every eigenvalue is at most

\[
 M=\frac12\max_{\{i,j\}\in E}(\pi_i^{-1}+\pi_j^{-1}),
\]

so \(T_0(\eta)\ge M^{-1}\log(H/\eta)\). From (4.2) and
\(\log(1+x)\le x\),

\[
 0\le T_{\rho\eta}(\eta)-T_0(\eta)
 \le \frac\rho{g_0}(\eta/H)^{g_0/M}.
 \tag{4.5}
\]

Neither \(g_0\) nor its exponent is claimed sharp. No assertion uniform in
\(h\), graph size, equilibrium, or unbounded \(\rho\) is made.

#### Genericity and a natural preparation class

For fixed \(G,\pi\), each equation \(b_h(S)=0\), with \(S\) a bond, is a
proper linear hyperplane in \(\mathcal H\). It is proper because
\(h=1_S-\pi(S)1\) is centered and gives
\(b_h(S)=\pi(S)(1-\pi(S))>0\). There are finitely many bonds. Therefore
bond-unbalanced preparations form an open dense subset of full Lebesgue
measure in \(\mathcal H\), and likewise relative to the interior physical
preparation region. Consequently a nonvanishing critical overhead, or a
strict critical leading-coefficient penalty, is possible only on this
finite union of balanced-bond hyperplanes. This is a necessary condition,
not a sufficient condition for a penalty.

For any vertex \(v\) and \(0<a<1\), the partially localized preparation

\[
 p=(1-a)\pi+a\delta_v,\qquad
 h_i=a(\mathbf1_{i=v}/\pi_v-1)
 \tag{4.6}
\]

is physical and has no balanced proper subset at all. If \(v\notin S\),
\(b_h(S)=-a\pi(S)<0\); if \(v\in S\ne V\),
\(b_h(S)=a(1-\pi(S))>0\). Thus Theorem N3 applies on **every** finite
connected graph to (4.6). This is a preparation statement, not a claim
about the energy or apparatus cost of producing that preparation.

### 5. A full-support exact multimode example on the four-cycle

Take \(G=C_4\), edges \(12,23,34,41\), \(\pi_i=1/4\), and

\[
 h=a(3,-1,-1,-1)^T,\qquad 0<a<1.
\]

This is (4.6) with \(v=1\). Choose the strictly positive conductances

\[
 (c_{12},c_{23},c_{34},c_{41})
   =\frac1{628}(50,5,134,125).
 \tag{5.1}
\]

They sum to \(314/628=1/2\), so stationary jump activity is exactly one.
The resulting weighted Laplacian is

\[
 L=\frac1{157}
 \begin{pmatrix}
 175&-50&0&-125\\
 -50&55&-5&0\\
 0&-5&139&-134\\
 -125&0&-134&259
 \end{pmatrix}=\frac M{157}.
 \tag{5.2}
\]

**Theorem N4.** This design has exact eigenvalues

\[
 0,\qquad\frac{58}{157},\qquad
 \frac{170}{157},\qquad\frac{400}{157}.
 \tag{5.3}
\]

Its center sees exactly the last two, hence

\[
 \gamma(L,h)=\frac{170}{157}>1=g_*(C_4).
 \tag{5.4}
\]

No activity-one design on this allowed graph, even in the closed class,
makes this \(h\) an eigenvector with positive eigenvalue. Thus the positive
\(h\)-eigenvector feasible set is empty; it is not assigned an arbitrary
numerical value of \(\Lambda\).

**Proof of spectrum and visibility.** The following integer vectors are
mutually orthogonal and form a basis:

\[
 \begin{array}{c|c}
 \text{vector}&\text{eigenvalue of }M\\\hline
 (1,1,1,1)&0\\
 f=(0,5,-3,-2)&58\\
 v=(5,-2,-4,1)&170\\
 w=(-19,3,-17,33)&400.
 \end{array}
\]

Every equality is checked by direct integer multiplication. Their squared
Euclidean norms are \(4,38,46,1748\), respectively. Moreover,

\[
 (3,-1,-1,-1)^T=\frac{10v-w}{23}.
 \tag{5.5}
\]

Thus the gap mode \(f\) is invisible, while both faster modes are visible.
In the weighted norm,

\[
 \|e^{-tL}h\|_\pi^2
   =\frac{a^2}{23}
       \left(50e^{-340t/157}+19e^{-800t/157}\right).
 \tag{5.6}
\]

This proves the claimed exact visible rate.

**Proof that the fastest possible gap is one.** For any allowed
activity-one conductances, the centered test vector
\(x=(1,0,-1,0)^T\) has norm squared \(\|x\|_\pi^2=1/2\).
Every allowed edge has squared difference exactly one. Hence

\[
 \frac{\langle x,L_cx\rangle_\pi}{\|x\|_\pi^2}
 =\frac{\sum_e c_e}{1/2}=1.
\]

The Rayleigh principle gives \(g(c)\le1\) for every design. The uniform
choice \(c_e=1/8\) gives the cycle Laplacian with jump rate \(1/2\), whose
eigenvalues are \(0,1,1,2\); thus \(g_*=1\).

**Proof that the positive eigenvector class is empty.** Vertex 3 has only
neighbors 2 and 4, where \(h\) has the same value \(-a\). Therefore
\((L_ch)_3=0\) for every choice of conductances. If \(L_ch=\lambda h\),
then \(0=-a\lambda\), so \(\lambda=0\). There is no positive eigenvalue
design, irrespective of support. QED.

#### Consequences, and limits of the calculation

The example is a nonpath, full-positive-support demonstration that optimal
visible relaxation need not be governed by the fastest gap or by any
single-eigenvector design. It gives rigorously

\[
 \Gamma_{\rm con}(C_4,\pi,h)=\Gamma(C_4,\pi,h)
    \ge170/157>g_*=1.
 \tag{5.7}
\]

Equality of the first two quantities follows from Corollary N1.1, not
from the numerical example. The lower bound \(170/157\) is **not claimed
to be the global optimum**. No numerical optimization result is used in
any theorem above.

For every fixed \(\rho>0\), Theorem N3 gives the exact optimized critical
coefficient \(1/\Gamma\le157/170<1\) and vanishing absolute critical
preparation overhead. Already the single fixed design (5.1) achieves
leading coefficient \(157/170\), because its center has visible rate
\(170/157\) while the radius contribution is bounded by
\(\rho\eta e^{-58t/157}=o(\eta)\) at that time scale. This is a concrete
multimode mechanism; strict eigenflow feasibility is not necessary.


## Part C. Exact optimization on uniform double stars

### Model and statement

Let the graph have adjacent central vertices u,v, p>=1 leaves attached only to u and q>=1 leaves attached only to v. Put n=p+q+2, pi_i=1/n, and h=a n(e_u-e_v), where 0<a<1/n. Reversible conductances have c_e>=0 and 2 sum_e c_e=1. Write gamma(c,h) for the least eigenvalue visible from h and Gamma_con for its supremum over connected-support designs.

Define

\[
D=9pq+5p+5q+1,\quad \mu=(2q-p+1)/n,\quad g_D=n^2/(2D).
\]

Then

\[
\Gamma_{\rm con}=g_D,\qquad \Gamma=n.
\]

The connected optimum is attained at the unique conductances making the four-level coordinate J below an eigenvector:

\[
c_{xu}=\frac{g_D(1+\mu)}n\quad(x\text{ a u-leaf}),\quad
c_{yv}=\frac{g_D(2-\mu)}n\quad(y\text{ a v-leaf}),\quad
c_{uv}=\frac{g_D(3pq+2p+2q+1)}{n^2}.
\]

The nonzero spectrum consists of

\[
g_D(1+\mu)\ (p-1\text{ times}),\quad
g_D(2-\mu)\ (q-1\text{ times}),\quad
g_D,\quad
g_D\frac{3pq+3p+3q+3}{n},\quad
g_D\frac{9pq+6p+6q+3}{n}.
\]

The two leaf-difference subspaces are orthogonal to h, even when an eigenvalue coincides with a visible one. If p>2q+1 or q>2p+1, the globally fastest full spectral gap g_* is strictly less than g_D. Thus the connected-visible optimum is genuinely different from fastest mixing, even on a tree. No positive-support design makes h an eigenvector, since every leaf has h=0 but a positive edge to a nonzero center.

Together with the bridge-dipole endpoint theorem in Part A, the exact critical family is

\[
\lim_{\eta\downarrow0} T_{\rho\eta}(\eta)/\log(1/\eta)=
\begin{cases}1/n,&0<\rho<1,\\2D/n^2,&\rho\ge1.\end{cases}
\]

This is a fixed-n statement with unit stationary activity. It does not impose an additional per-edge or total-exit-rate cap.

### Universal upper bound for the connected-visible rate

Let A be the u-side of the bridge, let s=1_A-pi(A), and let K_h(c) be the cyclic space generated by h. On every connected-support design, L is invertible on the mean-zero space and

\[
L_cs=(c_{uv}/a)h.
\]

The inverse of L restricted to this finite-dimensional space is a polynomial in L (Cayley-Hamilton with nonzero determinant). Consequently s=(c_{uv}/a)L_c^{-1}h belongs to K_h(c).

Give J the values -1 on the u-leaves, 0 at u, 1 at v, and 2 on the v-leaves. Its mean is mu and

\[
J-\mu=-3s+h/(an).
\]

Hence J-mu belongs to K_h(c), for every choice of the positive conductances, including completely asymmetric leaf weights. Every edge has squared J-difference one. Therefore

\[
\gamma(c,h)\le \frac{\langle J,L_cJ\rangle_\pi}
 {\operatorname{Var}_\pi(J)}
=\frac{1/2}{D/n^2}=g_D.
\]

No symmetrization of the design or unproved convexity of the visible-rate objective is used.

### Attaining the bound

All displayed conductances are positive. Direct substitution gives L_c(J-mu)=g_D(J-mu). Since all squared edge differences are one, its energy identity also gives sum c=g_D Var(J)=1/2, so the activity constraint holds exactly.

Permutations of the p left leaves and q right leaves preserve the generator. The orthogonal decomposition consists of the two within-side leaf-difference spaces and the four-dimensional space of vectors constant on each leaf group. h lies in the last space. On that space, divide the generator by g_D and use the ordered coordinates (left group,u,v,right group). With A=1+mu, B=2-mu, z=(3pq+2p+2q+1)/n, the matrix is

\[
M=\begin{pmatrix}
A&-A&0&0\\
-pA&pA+z&-z&0\\
0&-z&z+qB&-qB\\
0&0&-B&B
\end{pmatrix}.
\]

It is self-adjoint in the aggregate weights (p,1,1,q)/n. Direct determinant expansion yields

\[
\det(xI-M)=x(x-1)
\left(x-\frac{3pq+3p+3q+3}{n}\right)
\left(x-\frac{9pq+6p+6q+3}{n}\right).
\]

The last two roots exceed one for p,q>=1. Also <h,J>_pi=a(J_u-J_v)=-a is nonzero. Thus gamma(c,h)=g_D. The within-side leaf differences have exactly the rates and multiplicities listed above and zero h-projection. This proves attainment without invoking a numerical eigenvalue calculation.

The nominal optimum Gamma=n is the inherited edge-dipole maximum-gradient bound, attained in the closed class by placing conductance 1/2 on uv alone. It can alternatively be checked directly: H^2=2a^2n, every h-edge difference has magnitude at most 2an, so <h,Lh>/H^2<=n; the single-edge design makes h an eigenvector with eigenvalue n.

### Strict distinction from the fastest full gap

For every connected design the same J Rayleigh quotient is g_D, so g_*<=g_D. The gap is continuous on the compact closed conductance simplex and a positive connected design exists; its maximum is attained and positive.

If the maximum gap equalled g_D, equality in the Rayleigh variational principle would force L(J-mu)=g_D(J-mu). Every leaf equation fixes its incident conductance to the displayed one, and the u equation fixes the bridge. Thus the displayed design is the only possible gap maximizer at this value. If p>2q+1, then mu<0, p>=4, and the left leaf-difference rate g_D(1+mu) is positive but strictly less than g_D. If q>2p+1, the corresponding right rate g_D(2-mu) is strictly less. Either case contradicts gap=g_D. Compact attainment makes the inequality strict.

This proof does not give a formula for g_* in the asymmetric regime, and does not need one.

### A small exact witness

Take p=4,q=1,n=7. Then D=62, mu=-1/7 and g_D=49/124. The connected optimum has conductances 3/62 on each of four left edges, 15/124 on the right edge, and 23/124 on the bridge. The activity is exactly one. Its visible minimum is 49/124, while its full gap is 21/62=42/124, with multiplicity three. The global fastest full gap is strictly below 49/124 by the preceding argument. The critical coefficient is 124/49, and the nominal coefficient is 1/7. Their ratio is 124/7.

### Reuse and boundary

The new universal all-design bound uses the cut voltage inside the h-cyclic space. The attainment construction is a four-state weighted path after lumping and reuses elementary path/spectral ideas. This example is supporting evidence for the general connected-spectrum classification; it is not claimed as a new theory of graph symmetrization or fastest mixing. Its exact arithmetic check verifies formulas, spectrum and the small witness only; it does not replace the general written proof.


## Part D. A distinct equality regime under a rate constraint

### 1. A compact semialgebraic passive family

For 0<=epsilon<=1/10 put

\[
 A_\epsilon=\begin{pmatrix}\epsilon&\epsilon^2\\
                              \epsilon^2&1\end{pmatrix},
 \qquad h=(0,1)^T.
 \tag{E1}
\]

Only epsilon>0 is operational. This is a one-parameter constrained family;
the entries cannot be varied independently. It is compact and semialgebraic,
positive definite for positive epsilon, and has the operational family dense
in its closure. Define the Euclidean preparation-ball error and optimized
arrival time by

\[
 R_\delta(\epsilon,t)=\sup_{\|u\|\le\delta}
                  \|e^{-tA_\epsilon}(h+u)\|,
 \qquad
 T_\delta(\eta)=\inf_{0<\epsilon\le1/10}\inf\{t:R_\delta(\epsilon,t)\le\eta\}.
 \tag{E2}
\]

Write

\[
 \lambda_\pm(\epsilon)
 =\frac{1+\epsilon\pm\sqrt{(1-\epsilon)^2+4\epsilon^4}}2,
 \qquad
 g_* = \lambda_-(1/10)=\frac{55-\sqrt{2026}}{100}.
 \tag{E3}
\]

**Theorem E.** For each fixed rho>0,

\[
 \boxed{\displaystyle
 \lim_{\eta\downarrow0}\frac{T_{\rho\eta}(\eta)}{\log(1/\eta)}
 =\begin{cases}
  1,&0<\rho<1,\\
  3/2,&\rho=1,\\
  1/g_*,&\rho>1.
 \end{cases}}
 \tag{E4}
\]

In particular the equality endpoint is strictly between the two one-sided
values, since 0<g_*<1/10. The strict rho>1 hypothesis of the abstract passive
system theorem cannot be removed without another structural assumption.

### 2. Elementary spectral estimates

The determinant epsilon-epsilon^4 is positive for positive epsilon, and
the trace is 1+epsilon. The smaller eigenvalue is no larger than epsilon
by the Rayleigh quotient of the first coordinate. Using determinant divided
by the larger eigenvalue gives the useful estimates

\[
 \epsilon/2\le\lambda_-\le\epsilon,
 \qquad 1\le\lambda_+\le1+\epsilon.
 \tag{E5}
\]

Let a_epsilon be the magnitude of the h projection onto a unit slow
eigenvector, and b_epsilon its fast projection magnitude. A slow eigenvector
is proportional to (1,-z), where

\[
 z=\frac{\epsilon^2}{1-\lambda_-},\qquad
 a_\epsilon=\frac z{\sqrt{1+z^2}},\quad
 b_\epsilon=\frac1{\sqrt{1+z^2}}.
\]

Because lambda_-<=1/10,

\[
 \epsilon^2/2\le a_\epsilon\le2\epsilon^2,
 \qquad 1/2\le b_\epsilon\le1.
 \tag{E6}
\]

Both modes are visible for every positive epsilon. Furthermore

\[
 \lambda_-'(\epsilon)
 =\frac12\left[1+
  \frac{1-\epsilon-8\epsilon^3}{\sqrt{(1-\epsilon)^2+4\epsilon^4}}\right]
 >\frac12
 \tag{E7}
\]

on (0,1/10]. Thus its operational visible-rate supremum is g_*, attained at
epsilon=1/10. The closed nominal optimum is 1, attained at epsilon=0 where
the slow mode becomes exactly invisible.

### 3. Subcritical and strictly supercritical ratios

For rho<1, the closed epsilon=0 design has
R_{rho eta}(0,t)<=e^{-t}+rho eta. Take t=(1+zeta)ell, where ell=log(1/eta)
and zeta>0. The center residual is o(eta), leaving a fixed spare fraction of
eta. Taking epsilon=eta^K for K>2, the semigroup perturbation estimate
||exp(-tA_epsilon)-exp(-tA_0)||<=t||A_epsilon-A_0||=o(eta) supplies an
operational design. This proves the upper coefficient 1.

For the reverse inequality, any sequence with bounded t/ell has a convergent
epsilon subsequence. If its limit is positive, the slow h projection remains
bounded away from zero and forces a coefficient at least 1/lambda_->10. If
its limit is zero, b_epsilon is bounded below and lambda_+->1, giving
t/ell>=1-o(1). Thus the lower coefficient is at least 1.

For rho>1, a fixed epsilon=1/10 gives the upper coefficient 1/g_*. For any
feasible epsilon and t, the uncertainty term implies
lambda_- t>=log rho. By lambda_-<=epsilon,
epsilon>=log rho/t. The center's slow residual and (E6) then give

\[
 \eta\ge a_\epsilon e^{-\lambda_-t}
 \ge\frac12\left(\frac{\log\rho}{t}\right)^2e^{-g_*t}.
 \tag{E8}
\]

For t=O(ell), logarithms yield
g_*t>=ell-2log t+2log log rho-log2, so liminf t/ell>=1/g_*.
This also proves the supercritical part directly without the abstract
semialgebraic theorem.

### 4. Equality endpoint: upper bound

Fix zeta>0, set epsilon=eta^{1+zeta}, and take t=s ell with
2s>3+zeta. In the orthonormal eigenbasis every vector from the ball has
coordinate magnitudes at most eta, so

\[
 R_\eta(\epsilon,t)^2
 \le e^{-2\lambda_-t}(\eta+a_\epsilon)^2
       +e^{-2\lambda_+t}(\eta+b_\epsilon)^2.
 \tag{E9}
\]

Since epsilon t->0, (E5) gives for small eta
e^{-2lambda_- t}<=1-epsilon t/2. By (E6), the right side of (E9) is at most

\[
 \eta^2-\tfrac12\eta^2\epsilon t
    +4\eta\epsilon^2+4\epsilon^4
    +(1+\eta)^2e^{-2t}.
 \tag{E10}
\]

The three positive remainders, divided by eta^2 epsilon t, tend to zero:
they are bounded respectively by constants times eta^zeta/ell,
eta^{1+3zeta}/ell, and eta^{2s-3-zeta}/ell. Hence R_eta<=eta eventually.
Let zeta decrease to zero and s decrease to 3/2 to obtain limsup<=3/2.

### 5. Equality endpoint: lower bound

Consider any feasible sequence with eta->0 and t=O(ell). If epsilon has a
positive subsequential limit, the slow center residual as above forces a
coefficient greater than ten, so it suffices to consider epsilon->0.

Choose the perturbation entirely along the slow eigenvector with sign matching
the h projection. Feasibility implies

\[
 a_\epsilon\le\eta(e^{\lambda_-t}-1),\qquad
 \epsilon^2\le2\eta(e^{\epsilon t}-1).
 \tag{E11}
\]

Initially, epsilon->0 and t=O(ell) give epsilon t=o(ell). Therefore
epsilon^2<=2eta exp(o(ell))=eta^{1-o(1)}, whence epsilon t->0. Returning to
(E11) and using exp(x)-1<=2x at small x yields

\[
 \epsilon\le4\eta t.
 \tag{E12}
\]

For the same perturbation, retain the fast center coordinate and discard the
nonnegative extra slow center contribution. Then

\[
 b_\epsilon^2 e^{-2\lambda_+t}
 \le\eta^2(1-e^{-2\lambda_-t})
 \le2\eta^2\epsilon t
 \le8\eta^3t^2.
 \tag{E13}
\]

Since b_epsilon>=1/2,
2lambda_+t>=3ell-2log t-log32. With lambda_+->1 this gives
liminf t/ell>=3/2. It matches Section 4 and proves Theorem E. QED.

### 6. Realization by an activity-one reversible three-state rate curve

The mechanism is not confined to arbitrary passive matrices. It can be
embedded in a reversible Markov model while keeping the actuator constraint
explicit. Let pi=(1/3,1/3,1/3), let the allowed graph be K3, and allow only
the following linked symmetric jump rates for 0<epsilon<=1/10:

\[
 q_{12}=\frac{3-\epsilon}{2(1+\epsilon)},\qquad
 q_{13}=\frac{\epsilon+\sqrt3\epsilon^2}{1+\epsilon},\qquad
 q_{23}=\frac{\epsilon-\sqrt3\epsilon^2}{1+\epsilon}.
 \tag{E14}
\]

All rates are positive, their sum is 3/2, and hence their stationary mean
jump activity is (2/3)(3/2)=1. The family is compact after including epsilon=0
and is semialgebraic with algebraic coefficients. Choose the interior center
h=a(1,-1,0), with 0<a<1.

On the Euclidean symmetric-coordinate mean-zero space use the orthonormal
vectors s=(1,1,-2)/sqrt6 and f=(1,-1,0)/sqrt2. A direct calculation gives

\[
 L_\epsilon|_{\{s,f\}}
 =\frac3{1+\epsilon}
       \begin{pmatrix}\epsilon&\epsilon^2\\\epsilon^2&1\end{pmatrix}.
 \tag{E15}
\]

The transformed h has fast-coordinate magnitude a sqrt(2/3), a fixed positive
constant. All estimates above are unchanged in their exponents when this
constant replaces one. The fast eigenvalue tends to three. Moreover
lambda_-(epsilon)/(1+epsilon) is strictly increasing: by (E7) and
lambda_-<=epsilon its derivative has numerator greater than
(1+epsilon)/2-epsilon>0. Therefore the exact radius-ratio law within this
linked-rate family is

\[
 \boxed{\displaystyle
 \lim_{\eta\downarrow0}\frac{\widetilde T_{\rho\eta}(\eta)}{\ell}
 =\begin{cases}
  1/3,&0<\rho<1,\\
  1/2,&\rho=1,\\
  \displaystyle\frac{110}{3(55-\sqrt{2026})},&\rho>1.
 \end{cases}}
 \tag{E16}
\]

For the equality endpoint, the upper construction has epsilon->0 and scales
time by (1+epsilon)/3, so its coefficient is (3/2)/3. The lower proof similarly
replaces the limiting fast rate one by three. A subsequence with positive
epsilon limit has a slow rate at most 3g_*/(11/10), giving a coefficient much
larger than 1/2. The other branches follow from the same spectral calculation.

This is a theorem about an explicitly prescribed one-dimensional control
curve, not unrestricted activity-one K3 conductances. The complete-graph reset
repair is not an allowed operation unless it stays on the curve, and generally
does not. No claim is made that this actuator law describes a particular
chemical device. The example establishes a mathematical boundary: polynomial
rate constraints can make rho=1 a third asymptotic regime, even when every
operational chain is reversible and all three edges are positive.


## References and reading boundaries

The following are primary-source references. Access and selected-reading limits are part of the evidence; a linked paper is not represented as fully audited unless explicitly recorded.

**[S1]** Sun; Boyd; Xiao; Diaconis. *The Fastest Mixing Markov Process on a Graph and a Connection to a Maximum Variance Unfolding Problem*. SIAM Review 48(4), 681–699 (2006). DOI: [10.1137/S0036144504443821](https://doi.org/10.1137/S0036144504443821). [Primary material](https://stanford.edu/~boyd/papers/fmmp.html).

Reading: Abstract and §§1.1–1.2, pp. 681–683; model, budget and SDP formulation. Limit: No full proof audit in this literature review.

**[S2]** James Allen Fill; Jonas Kahn. *Comparison inequalities and fastest-mixing Markov chains*. Annals of Applied Probability 23(5) (2013). DOI: [10.1214/12-AAP886](https://doi.org/10.1214/12-AAP886). [Primary material](https://www.ams.jhu.edu/~fill/papers/comparison.pdf).

Reading: Abstract and introduction, pp. 1–3 of author PDF. Limit: No claim of equivalence to a shrinking preparation ball or continuous-time activity-budget problem.

**[S3]** Jephian C.-H. Lin; Mahsa N. Shirazi. *Inverse Fiedler vector problem of a graph*. Linear Algebra and Its Applications 748, 80–103 (2026). DOI: [10.1016/j.laa.2026.06.011](https://doi.org/10.1016/j.laa.2026.06.011). [Primary material](https://www.sciencedirect.com/science/article/abs/pii/S0024379526002624).

Reading: arXiv v1 introduction and concluding §5, with result scope checked against publisher abstract. Limit: Do not silently equate the preprint and final article; no final full-text audit. The general-graph outlook is not the exact current minimax question.

**[S4]** Matthew Mackinnon; Mauro Paternostro. *Robustness of the quantum Mpemba effect against state-preparation errors*. New Journal of Physics 28(4), 044507 (2026). DOI: [10.1088/1367-2630/ae5840](https://doi.org/10.1088/1367-2630/ae5840). [Primary material](https://doi.org/10.1088/1367-2630/ae5840).

Reading: Abstract, introduction, model, §II.1 error mechanism and equations (23)–(26), §II.2 overview, conclusion. Limit: The target theorem optimizes over a full budget-constrained static generator class. The paper does not state that exact problem. No complete proof or final publisher-PDF audit.

**[S5]** Federico Carollo; Antonio Lasanta; Igor Lesanovsky. *Exponentially Accelerated Approach to Stationarity in Markovian Open Quantum Systems through the Mpemba Effect*. Physical Review Letters 127, 060401 (2021). DOI: [10.1103/PhysRevLett.127.060401](https://doi.org/10.1103/PhysRevLett.127.060401). [Primary material](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.127.060401).

Reading: Abstract/introduction and pp. 2–3, equations (1)–(7), spectral-mode cancellation mechanism. Limit: Initial-state design differs from fixed-center generator design. No full simulation or supplementary-proof audit.

**[S6]** Kamil Korzekwa; Matteo Lostaglio. *Optimizing Thermalization*. Physical Review Letters 129, 040602 (2022). DOI: [10.1103/PhysRevLett.129.040602](https://doi.org/10.1103/PhysRevLett.129.040602). [Primary material](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.129.040602).

Reading: Published main text pp. 1–2, questions Q1–Q3, model P1–P3, Theorem 1 and surrounding construction statement. Limit: Allows time-dependent control and uses a different objective. No full proof/supplementary audit.

**[S7]** Tan Van Vu; Hisao Hayakawa. *Thermomajorization Mpemba Effect*. Physical Review Letters 134, 107101 (2025). DOI: [10.1103/PhysRevLett.134.107101](https://doi.org/10.1103/PhysRevLett.134.107101). [Primary material](https://doi.org/10.1103/PhysRevLett.134.107101).

Reading: Abstract, introduction, model and Discussion, especially the minimum-timescale outlook. Limit: Partial coverage of Results 2–5 and supplemental proofs.

**[S8]** Riccardo Travaglino; Michele Mazzoni; Pasquale Calabrese. *Monotonic probes of asymmetry and robustness of the quantum Mpemba effect*. arXiv:2611.34853v1, preprint. [Primary material](https://arxiv.org/abs/2611.34853).

Reading: Abstract/introduction, §5 model overview and conclusion. Limit: Does not support broad claims of first robustness theorem; not treated as direct same-scope overlap.


**[S10]** Domingos M. Cardoso; Charles Delorme; Paula Rama. *Laplacian eigenvectors and eigenvalues and almost equitable partitions*. European Journal of Combinatorics 28(3), 665–673 (2007). [Primary material](https://www.sciencedirect.com/science/article/pii/S0195669806000072).

Reading: Metadata and abstract-level relation to almost equitable partitions only. Limit: No full theorem text obtained, no DOI independently verified, no theorem-level exclusion certified. Secondary citations were discovery leads only.

**[S11]** Saugata Basu; Ali Mohammad-Nezhad. *Improved effective Łojasiewicz inequality and applications*. Forum of Mathematics, Sigma 12, e115 (2024). DOI: [10.1017/fms.2024.66](https://doi.org/10.1017/fms.2024.66). [Primary material](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/improved-effective-lojasiewicz-inequality-and-applications/022BF859F5714FDA8050F6DC1992E48B).

Reading: Abstract; Theorem 1.1; Theorem 2.2; Remark 2.7; §2.2 including Theorems 2.9/2.11 and Corollary 2.14. Limit: Theorem 1.1 is explicitly credited to prior classical theory. No uniform data-independent constant is claimed here.


---

## Background results and proofs

The following results retain their local notation and scope.

## Precision robustness can change the optimal thermalization design

### A path obstruction, a complete-graph repair, and exact spectral design certificates

Research manuscript, 29 November 2026. Written mathematical results and finite diagnostics; no external peer review or Lean verification is claimed.

### Abstract

We study the fastest static reversible finite-state relaxation with fixed equilibrium, prescribed graph and unit stationary jump activity. The initial density is known only within a weighted Euclidean ball, and every allowed edge must have a positive rate. The generator may depend arbitrarily on the target error. For an adjacent probability dipole on any finite path with positive equilibrium, we prove an exact discontinuity of the optimized logarithmic arrival-time coefficient when the preparation radius reaches the target error. Below that radius the nominal visible-rate optimum is recovered; at and above it the fastest spectral gap determines the coefficient. A uniform lower bound on the dipole's slow-mode overlap rules out all precision-dependent singular repairs. We also determine a boundary layer approaching the critical radius from below. On uniform paths the penalty grows cubically with the number of states under activity normalization, and still grows quadratically after every individual jump rate is capped by one. Complete graphs admit a commuting reset repair and have no such critical-radius jump. A directed-flow representation of exact eigenvector designs yields an explicit antitone transport algorithm and a certificate for the full nominal optimum, including every preparation on a uniform four-state complete graph. These results concern the stated static, reversible, full-ball problem; they do not establish a general law for Gibbs preparation curves, time-dependent control or arbitrary physical thermal systems.

## Part A. Question, results and contribution boundaries

### A.1 What is optimized

Fix a finite connected graph, a positive equilibrium distribution \(\pi\), and the mean-zero Hilbert space

\[
V=\{f:\sum_j\pi_j f_j=0\},\qquad
\langle f,g\rangle_\pi=\sum_j\pi_j f_jg_j.
\]

The density perturbation of an initial probability vector is \(h_j=p_j/\pi_j-1\). Reversible edge conductances \(c_{ij}=\pi_iq_{ij}=\pi_jq_{ji}\) define the positive Laplacian

\[
(L_cf)_i=\pi_i^{-1}\sum_jc_{ij}(f_i-f_j),\qquad
2\sum_{\{i,j\}}c_{ij}=1.
\]

This fixes stationary mean jump activity, not maximum exit rate or total physical apparatus cost. The density evolves as \(e^{-tL_c}h\). For a preparation radius \(\delta\), the worst error is

\[
R_\delta(c,t)=\sup_{u\in V,\,\|u\|_\pi\le\delta}
\|e^{-tL_c}(h+u)\|_\pi.
\]

The optimized arrival time \(T_\delta(\eta)\) is the infimum over all strictly positive allowed conductances and all times at which this error is at most \(\eta\). A different static generator may be chosen for each target. Compact zero-edge closures are used only to study infima and construct approximating positive designs. A disconnected closure point is never silently treated as an operational positive-edge design.

The earlier cumulative manuscript proves that the nominal coefficient is \(\Gamma^{-1}\), where \(\Gamma\) is the largest eigenvalue threshold visible from \(h\), optimized over that closed conductance set. It also treats shrinking balls for \(0\le\alpha<1\), exact three-state cases and natural preparation intervals. Those results are inherited, not new here. The unresolved critical question is whether an optimizer that disconnects unexcited modes can be repaired with tiny positive edges when uncertainty itself occupies the whole target-error budget.

### A.2 Exact path answer

On the path \(1,\ldots,n\), \(n\ge3\), take an adjacent mass dipole

\[
h=a(e_i/\pi_i-e_{i+1}/\pi_{i+1}),\qquad 0<a<\pi_{i+1}.
\]

Let \(J(j)=j\), \(g_*=[2\operatorname{Var}_\pi(J)]^{-1}\), and \(\Gamma_i=(\pi_i^{-1}+\pi_{i+1}^{-1})/2\). For every fixed \(\rho>0\), the exact answer is

\[
\lim_{\eta\downarrow0}\frac{T_{\rho\eta^\alpha}(\eta)}{\log(1/\eta)}
=\begin{cases}
g_*^{-1},&0\le\alpha<1,\text{ or }\alpha=1,\rho\ge1,\\
\Gamma_i^{-1},&\alpha>1,\text{ or }\alpha=1,0<\rho<1.
\end{cases}
\]

At \(\alpha=0\), the fixed preparation ball must remain inside the probability simplex. At positive \(\alpha\), that condition is automatic for sufficiently small \(\eta\). The threshold equality belongs to the slower branch. No choice of precision-dependent positive path rates removes that jump.

The proof supplies an operational obstruction. If \(g\) is the gap and \(f\) its unit increasing eigenfunction, then

\[
|\langle h,f\rangle_\pi|\ge K_i g,
\quad K_i=2a\min\left\{(1-P_i)\sqrt{\frac{\pi_1}{1-\pi_1}},
P_i\sqrt{\frac{\pi_n}{1-\pi_n}}\right\}>0,
\quad P_i=\sum_{j\le i}\pi_j.
\]

Consequently, for \(\delta\ge\eta\),

\[
\frac1{g_*}\log\frac{\delta+K_i g_*}{\eta}
\le T_\delta(\eta)
\le\frac1{g_*}\log\frac{\|h\|_\pi+\delta}{\eta}.
\]

The upper bound is used when its logarithm is nonnegative. The lower bound is uniform across the entire positive design class, including designs whose gap tends to zero. This quantitative uniformity is essential; nonzero overlap for each fixed chain alone would not establish the optimized result.

### A.3 What happens just below the threshold

For every fixed \(\kappa>0\), a radius \(\delta_\eta=\eta(1-\eta^\kappa)\) obeys

\[
\lim_{\eta\downarrow0}\frac{T_{\delta_\eta}(\eta)}{\log(1/\eta)}
=\min\left\{\frac{1+\kappa/2}{\Gamma_i},\frac1{g_*}\right\}.
\]

The factor one-half comes from the squared norm budget: the residual squared error available to the center is of order \(\eta^{2+\kappa}\). A singular design can exploit this reserve only by suppressing its gap to order \(\eta^{1+\kappa}\); the same leakage bound controls that tradeoff. Thus the boundary layer connects the fast nominal strategy to the fastest-gap strategy before the exact critical point is reached.

### A.4 The cost survives a microscopic rate cap

With uniform equilibrium, the uncapped path rates give \(\Gamma_i=n\) and \(g_*=6/(n^2-1)\). The critical-to-nominal time coefficient ratio is \(n(n^2-1)/6\). This comparison by itself permits individual rates to increase with \(n\).

To remove that explanation, restrict every path jump to \(q_j\le1\), keep activity one, take the endpoint dipole, and require \(n\ge4\). The optimal nominal rate becomes exactly two, while the fastest gap remains \(6/(n^2-1)\). The full phase law holds with these two constants, and the ratio is

\[
\frac{n^2-1}{3}.
\]

Every rate is at most one; on a path this also bounds every total exit rate by two. The boundary-layer coefficient is \(\min\{(1+\kappa/2)/2,(n^2-1)/6\}\). Each theorem first fixes \(n\) and then sends \(\eta\) to zero. Comparing the resulting coefficients as \(n\) varies is valid; a simultaneous uniform \(n,\eta\) scaling is not established.

### A.5 A structural contrast and an explicit design calculation

On a complete graph, the activity-one reset Laplacian is a scalar multiple of the identity on \(V\). It commutes with every reversible design. Mixing it into a nominal optimum restores every edge without creating a new visible slow component. Therefore the critical-radius coefficient remains \(\Gamma^{-1}\) for every positive equilibrium, every nonzero centered preparation and every fixed ratio \(\rho>0\).

This yields a sufficient design principle: a positive repair preserving the center's fast spectral subspace can retain the nominal critical coefficient; a uniform leakage obstruction can prevent it. These are proved mechanisms, not a necessary-and-sufficient classification of all sparse graphs.

There is also a computational result. Orient every unequal-preparation edge downhill in \(h\). All designs making \(h\) an exact eigenvector correspond to nonnegative flows with divergence \(\pi h\), and their largest possible eigenvalue is the reciprocal of twice a minimum linear flow cost. On a complete graph this becomes an antitone positive-to-negative transport problem, solvable in \(O(n\log n)\) arithmetic operations. A trace certificate proves that this restricted optimum is the full nominal optimum whenever it is at least \(n/2\) for uniform equilibrium. This includes every center supported on at most four vertices, hence all centers on \(K_4\). We do not assert equality between the flow optimum and the global visible-rate optimum in all dimensions.

Under the same uniform equilibrium, dipole, activity and individual-jump cap one, the complete graph has nominal rate \((n+6)/4\) and critical coefficient \(4/(n+6)\). Its ratio against the capped path's critical coefficient is \((n^2-1)(n+6)/24\). The complete graph has increasing degree and can have larger total exit rates; the statement does not impose an equal total-exit-rate cap across topologies.

### A.6 Existing knowledge and the candidate increment

Preparation errors restoring slow modes are already known. Mackinnon and Paternostro [LP08], in fixed open-system models, analyze sensitivity to imperfect preparation and an error tolerance proportional to the target threshold. Klich et al. [LP06] already discuss discontinuously accelerated relaxation. Neither the broad sensitivity phenomenon nor the first occurrence of a discontinuity is claimed here. The more specific candidate increment is the exact minimax coefficient after optimizing over every target-dependent static design under the stated graph and activity constraints, together with its boundary layer and bounded-rate obstruction.

Fastest spectral-gap design is established work [LP01, LP02]. Inverse Fiedler realization has a recent direct treatment [LP07]. Directed flow feasibility, cut conditions, rearrangement of Monge costs, min--max principles and reset mixing are standard tools. Their specific consequences for the present visible-rate and robust-design optimization are identified separately from the tools themselves.

The thermomajorization crossing problem in Vu and Hayakawa [LP05] compares two trajectories through all monotone measures. It is not the same as a single preparation ball reaching a weighted norm target. This manuscript does not claim to solve that published open problem. The bounded literature search has not located an original public statement of the exact problem solved here. A bounded negative search does not certify global priority.

### A.7 Reading route and proof map

Part B proves the uniform path obstruction and full power-law phase diagram, with self-contained Fiedler and fastest-gap arguments. Part C derives the stronger finite-time bound, boundary layer and bounded-rate extension. Part D gives the flow certificates, explicit complete-graph transport solution and critical repair. Part E records reproducibility and remaining mathematical questions. Part H reproduces the full previous cumulative manuscript: it supplies the earlier compact visible-rate theorem and preserves its other results without reclassifying them as new.

The new results are mathematical statements about static reversible Markov models. No claim is made about time-dependent or adaptive generators, experimental implementation, preparation energy cost, total variation for these new threshold formulas, nonlinear kinetics, or all natural Gibbs preparations. A proof of the full-ball result is not automatically a proof for a one-dimensional preparation curve.


## Part B. Complete path threshold theorem

### 1. Exact model and the result

Let \(n\ge3\), let the allowed graph be the path on vertices \(1,\ldots,n\),
and fix \(\pi_j>0\), \(\sum_j\pi_j=1\). On
\(V=L^2_0(\pi)\), with norm \(\|\cdot\|_\pi\), consider

\[
 (L_cf)_j=\frac1{\pi_j}\sum_{k:\,|j-k|=1}
                 c_{\min(j,k)}(f_j-f_k),\qquad
 c_j>0,\qquad 2\sum_{j=1}^{n-1}c_j=1.
\]

The closed class permits \(c_j=0\). Every design is static during one
experiment, but it may depend arbitrarily on the target precision.

Fix an edge \(i\in\{1,\ldots,n-1\}\) and \(a>0\), and set

\[
 h=a\left(\frac{e_i}{\pi_i}-\frac{e_{i+1}}{\pi_{i+1}}\right),
 \quad H=\|h\|_\pi
      =a\sqrt{\pi_i^{-1}+\pi_{i+1}^{-1}},
 \quad
 \Gamma_i=\frac{\pi_i^{-1}+\pi_{i+1}^{-1}}2.
\]

The center is a physical probability density provided \(a<\pi_{i+1}\).
For a radius \(\delta\), the entire preparation ball is physical if

\[
 \delta\sqrt{\frac{1-\pi_j}{\pi_j}}<1+h_j
 \qquad\text{for all }j.
\]

Define the same robust arrival-time infimum as in the prior manuscript:

\[
 R_\delta(c,t)=\sup_{\|u\|_\pi\le\delta}
                  \|e^{-tL_c}(h+u)\|_\pi,\qquad
 T_\delta(\eta)=\inf_{\substack{c_j>0\\2\sum c_j=1}}
                 \inf\{t\ge0:R_\delta(c,t)\le\eta\}.
\]

Write \(J(j)=j\), \(\mu=\sum_j\pi_jj\), and

\[
 \sigma^2=\operatorname{Var}_\pi(J)>0,\qquad
 g_*=\frac1{2\sigma^2}.
\]

**Theorem P1 (complete power-law preparation phase diagram).**
For fixed \(\rho>0\), \(\alpha\ge0\), and
\(\delta_\eta=\rho\eta^\alpha\), whenever the balls are physical,

\[
 \boxed{
 \lim_{\eta\downarrow0}
 \frac{T_{\delta_\eta}(\eta)}{\log(1/\eta)}
 =
 \begin{cases}
   g_*^{-1}, & 0\le\alpha<1,\\
   g_*^{-1}, & \alpha=1,\ \rho\ge1,\\
   \Gamma_i^{-1}, & \alpha=1,\ 0<\rho<1,\\
   \Gamma_i^{-1}, & \alpha>1.
 \end{cases}}
 \tag{P1}
\]

In particular the critical radius \(\delta=\eta\) belongs to the slow branch.
There is a genuine jump at radius-to-target ratio one. This holds for the
infimum over all strictly positive path conductances, including
precision-dependent and arbitrarily singular designs.

For uniform equilibrium, \(\Gamma_i=n\) and
\(g_*=6/(n^2-1)\); the ratio of the two leading times is

\[
 \frac{\Gamma_i}{g_*}=\frac{n(n^2-1)}6.
 \tag{P2}
\]

This is a statement about this specified static activity-normalized path
experiment, not an unrestricted speedup claim for arbitrary thermal systems.

The decisive general-path estimate is the following finite-time result.
Put \(P_j=\sum_{k\le j}\pi_k\) and

\[
 m_i=\min\left\{
       (1-P_i)\sqrt{\frac{\pi_1}{1-\pi_1}},
       P_i\sqrt{\frac{\pi_n}{1-\pi_n}}\right\}>0,
 \qquad k_i=2am_i.
 \tag{P3}
\]

**Theorem P2 (uniform obstruction at and above the target radius).**
For every \(\delta\ge\eta>0\), every feasible design and time satisfy

\[
 t\ge
 \frac1{g_*}\log\left(1+\frac{k_i g_*}{\eta}\right).
 \tag{P4}
\]

A matching leading-order upper bound is

\[
 T_\delta(\eta)\le
 \frac1{g_*}\log\frac{H+\delta}{\eta}
 \tag{P5}
\]

when the right side is nonnegative. Thus the lower bound is uniform in
the chosen conductances; it does not assume a fixed limiting gap.

The fastest-gap formula is treated here as an inherited optimization
ingredient with a self-contained proof. Its global novelty is not asserted.
The new candidate conclusion is the exact robust transition and the
uniform projection obstruction that prevents the nominal disconnected
optimizer from being recovered at the critical radius.

### 2. A quantitative monotone-cone lemma

For \(j=1,\ldots,n-1\), define the centered unit-jump step

\[
 w^{(j)}_k=
 \begin{cases}
  -(1-P_j), & k\le j,\\
  P_j, & k>j.
 \end{cases}
\]

Its norm is \(\sqrt{P_j(1-P_j)}\). Every centered nondecreasing vector
\(f\) has the unique decomposition

\[
 f=\sum_{j=1}^{n-1}d_jw^{(j)},\qquad
 d_j=f_{j+1}-f_j\ge0.
 \tag{P6}
\]

Define the prefix-deficit functional

\[
 D_i(f)=-\sum_{k\le i}\pi_kf_k.
\]

Direct calculation gives

\[
 D_i(w^{(j)})
 =P_{\min(i,j)}\bigl(1-P_{\max(i,j)}\bigr)>0.
 \tag{P7}
\]

For \(j\le i\),

\[
 \frac{D_i(w^{(j)})}{\|w^{(j)}\|_\pi}
 =(1-P_i)\sqrt{\frac{P_j}{1-P_j}},
\]

whose minimum over these indices is attained at \(j=1\). For \(j\ge i\),

\[
 \frac{D_i(w^{(j)})}{\|w^{(j)}\|_\pi}
 =P_i\sqrt{\frac{1-P_j}{P_j}},
\]

whose minimum is attained at \(j=n-1\). Therefore the minimum among all
the step ratios is exactly \(m_i\) from (P3). By linearity and the triangle
inequality,

\[
 D_i(f)
 \ge m_i\sum_jd_j\|w^{(j)}\|_\pi
 \ge m_i\|f\|_\pi.
 \tag{P8}
\]

Consequently every centered nondecreasing unit vector satisfies
\(D_i(f)\ge m_i\). The constant is sharp on the monotone cone, because
the endpoint step attaining the smaller expression in (P3), after
normalization, gives equality. No assertion is made that that step is
a Fiedler vector of a strictly positive path.

### 3. Strict monotonicity of the path Fiedler vector

This fact can be proved without invoking an unproved oscillation theorem.

Let \(B\) be the \((n-1)\)-by-\((n-1)\) Gram matrix of the centered steps:

\[
 B_{ij}=\langle w^{(i)},w^{(j)}\rangle_\pi
       =P_{\min(i,j)}(1-P_{\max(i,j)}).
 \tag{P9}
\]

It is positive definite because the steps form a basis of \(V\), and every
entry is strictly positive. For a vector \(f\in V\), write its increments
as \(d_i=f_{i+1}-f_i\). Then

\[
 \|f\|_\pi^2=d^TBd,\qquad
 \langle f,L_cf\rangle_\pi=\sum_ic_id_i^2.
 \tag{P10}
\]

If \(C=\operatorname{diag}(c_i)\), the nonzero eigenvalues of \(L_c\)
are therefore the generalized eigenvalues of \(Cd=gBd\), equivalently
the reciprocals of the eigenvalues of

\[
 M=C^{-1/2}BC^{-1/2}.
\]

The symmetric matrix \(M\) has strictly positive entries. Its largest
eigenvalue is simple and has an eigenvector with all entries strictly
positive: a maximizing Rayleigh vector can first be replaced by its
absolute values; equality in that replacement forces one sign, and the
eigenvalue equation then makes every coordinate strictly positive.
A second linearly independent maximizing vector would be orthogonal
to the first and hence change sign, contradicting the strict improvement
under absolute values.

It follows that the least positive eigenvalue \(g(c)\) of \(L_c\) is
simple, and an associated normalized eigenvector \(f_c\) can be chosen
with every increment strictly positive. Thus \(f_c\) is strictly increasing.

Summing \(L_cf_c=g(c)f_c\) over the first \(i\) states with weights \(\pi\)
gives the exact edge-flow identity

\[
 c_i(f_{c,i+1}-f_{c,i})=g(c)D_i(f_c).
 \tag{P11}
\]

By (P8), \(D_i(f_c)\ge m_i\). Since \(c_i\le1/2\), the dipole projection
satisfies

\[
 \begin{aligned}
 |\langle h,f_c\rangle_\pi|
 &=a(f_{c,i+1}-f_{c,i})\\
 &=a\,g(c)\frac{D_i(f_c)}{c_i}\\
 &\ge 2am_i g(c)=k_i g(c)>0.
 \end{aligned}
 \tag{P12}
\]

The inequality is valid for every positive conductance vector, not merely
those in a compact subset of the interior. In particular the dipole always
excites the slowest mode of every connected path design. The quantitative
factor \(g(c)\) is what makes the critical-radius argument uniform even
when the gap tends to zero.

### 4. Exact fastest-gap design on an arbitrary weighted path

For every conductance vector, the Rayleigh quotient of \(J-\mu\) is

\[
 \frac{\langle J-\mu,L_c(J-\mu)\rangle_\pi}{\sigma^2}
 =\frac{\sum_ic_i}{\sigma^2}=\frac1{2\sigma^2}.
\]

Therefore \(g(c)\le g_*\).

Define

\[
 D_i=D_i(J-\mu)
    =-\sum_{j\le i}\pi_j(j-\mu)
    =\sum_{j\le i<k}\pi_j\pi_k(k-j)>0,
 \quad c_i^*=g_*D_i.
 \tag{P13}
\]

The pair representation also gives

\[
 \sum_{i=1}^{n-1}D_i
 =\sum_{j<k}\pi_j\pi_k(k-j)^2=\sigma^2,
\]

so \(2\sum_ic_i^*=1\), and all allowed edges are positive.

For an arbitrary \(v\), the pair-variance identity and Cauchy--Schwarz
along the unique path between \(j\) and \(k\) give

\[
 \begin{aligned}
 \operatorname{Var}_\pi(v)
 &=\sum_{j<k}\pi_j\pi_k(v_k-v_j)^2\\
 &\le
 \sum_{j<k}\pi_j\pi_k(k-j)
                    \sum_{\ell=j}^{k-1}(v_{\ell+1}-v_\ell)^2\\
 &=\sum_{\ell=1}^{n-1}D_\ell(v_{\ell+1}-v_\ell)^2\\
 &=g_*^{-1}\langle v,L_{c^*}v\rangle_\pi.
 \end{aligned}
 \tag{P14}
\]

Thus \(g(c^*)\ge g_*\), proving equality. The linear vector is an actual
eigenvector by the flux identity, and its normalized version is

\[
 f_*=(J-\mu)/\sigma.
 \tag{P15}
\]

The maximizer is unique. Indeed, if another design has gap \(g_*\),
the Rayleigh quotient of \(J-\mu\) attains its least eigenvalue, so
\(L_c(J-\mu)=g_*(J-\mu)\). Summing over prefixes forces
\(c_i=g_*D_i=c_i^*\).

For \(\pi_j=1/n\),

\[
 \sigma^2=(n^2-1)/12,\quad
 g_*=\frac6{n^2-1},\quad
 c_i^*=\frac{3i(n-i)}{n(n^2-1)}.
 \tag{P16}
\]

### 5. The critical-radius obstruction: proof of (P4)

Take a strictly positive design and write \(g=g(c)>0\). Choose the
perturbation \(u\) equal to \(\delta f_c\) with the sign that agrees
with \(\langle h,f_c\rangle_\pi\). Its slow-mode output alone gives

\[
 R_\delta(c,t)
 \ge e^{-gt}\bigl(\delta+|\langle h,f_c\rangle_\pi|\bigr)
 \ge e^{-gt}(\delta+k_ig).
 \tag{P17}
\]

If \(R_\delta(c,t)\le\eta\) and \(\delta\ge\eta\), then

\[
 e^{gt}\ge1+\frac{k_ig}{\eta},\qquad
 t\ge\frac1g\log\left(1+\frac{k_ig}{\eta}\right).
\]

For \(A>0\), \(x\mapsto x^{-1}\log(1+Ax)\) decreases on \(x>0\):
its derivative has the sign of
\(Ax/(1+Ax)-\log(1+Ax)<0\). Since \(g\le g_*\), this proves (P4).

At the unique fastest-gap design, contraction gives

\[
 R_\delta(c^*,t)\le(H+\delta)e^{-g_*t},
\]

which proves (P5). For \(\delta_\eta=\rho\eta^\alpha\), the radius is
eventually at least \(\eta\) exactly in the first two branches of (P1).
It remains bounded for every \(\alpha\ge0\), so (P4)--(P5) give the
coefficient \(1/g_*\), including \(\alpha=0\) under its physical condition.

This argument explains the failure of the suggested extremely small
positive-edge repair at \(\delta=\eta\): every positive path design creates
a slow projection at least \(k_i g\), whereas the allowed reduction of an
already critical perturbation is only
\(\eta(e^{gt}-1)\). The two cannot be reconciled at a nominal-rate logarithmic
time by sending \(g\) to zero.

### 6. The nominal rate and the small-radius branches

The dipole Dirichlet energy is

\[
 \langle h,L_ch\rangle_\pi
 =\sum_jc_j(h_{j+1}-h_j)^2
 \le\frac12 a^2(\pi_i^{-1}+\pi_{i+1}^{-1})^2
 =\Gamma_iH^2.
 \tag{P18}
\]

The unique largest edge difference occurs on the chosen edge \(i\).
On adjacent edges, if they exist, the absolute differences are only
\(a/\pi_i\) or \(a/\pi_{i+1}\); all other differences vanish.

For the spectral measure of \(h/H\), Jensen's inequality yields

\[
 \|e^{-tL_c}h\|_\pi^2/H^2
 \ge
 \exp\left(-2t\frac{\langle h,L_ch\rangle_\pi}{H^2}\right)
 \ge e^{-2\Gamma_it}.
 \tag{P19}
\]

Consequently every robust feasible time satisfies

\[
 T_\delta(\eta)\ge\Gamma_i^{-1}\log(H/\eta)
 \qquad (\eta<H).
 \tag{P20}
\]

Now take the closed design \(c^0_i=1/2\), \(c^0_j=0\) for \(j\ne i\).
Its only nonzero eigenvalue is \(\Gamma_i\), and \(h\) is its eigenvector.
On \(h^\perp\cap V\) the semigroup is the identity. Thus

\[
 R_\delta(c^0,t)\le He^{-\Gamma_it}+\delta.
 \tag{P21}
\]

If \(0<\delta<\eta<H\), the closed design reaches the target by time

\[
 \Gamma_i^{-1}\log\frac{H}{\eta-\delta}.
 \tag{P22}
\]

At any slightly later time the inequality is strict. Mixing \(c^0\) with
any fixed positive path conductances, with sufficiently small weight chosen
at that finite time, yields a strictly positive design with the same strict
target bound by continuity. Hence (P22) is an upper bound for the original
infimum, even though its boundary design is inadmissible.

When \(\alpha>1\), \(\delta_\eta/\eta\to0\), so (P20)--(P22) show the
stronger relation

\[
 T_{\rho\eta^\alpha}(\eta)
 =\Gamma_i^{-1}\log(H/\eta)+o(1).
 \tag{P23}
\]

For \(\alpha=1\) and \(0<\rho<1\), the same bounds have equal leading
coefficient \(1/\Gamma_i\). This completes the proof of (P1).

The nominal optimum \(\Gamma_i\) is also the exact maximum visible rate
over the closed class: the smallest visible rate is no greater than the mean
Rayleigh quotient (P18), while \(c^0\) attains it. The strict uniqueness
of the largest edge difference makes \(c^0\) the unique closed design
with visible rate \(\Gamma_i\).

For \(n\ge3\), \(\Gamma_i>g_*\). A direct proof uses variance decomposition
for the partition \(\{i,i+1\}\) and its nonempty complement:

\[
 \sigma^2>
 \frac{\pi_i\pi_{i+1}}{\pi_i+\pi_{i+1}}
 =\frac1{2\Gamma_i}.
\]

To see strictness, partition into the selected pair and individual singleton
states in its nonempty complement. The within-pair contribution is the
displayed right side. The variance of the conditional means is strictly
positive: every complementary singleton lies outside \([i,i+1]\), whereas
the pair's conditional mean lies strictly inside it. Thus the slow and fast coefficients
are distinct for every positive equilibrium, not just the uniform case.

### 7. Three-state diagnostic example

For \(n=3\), \(\pi=(1/3,1/3,1/3)\), and
\(h=b(e_1-e_2)\) with \(0<b<1\), the parameter in the preceding theorem is
\(a=b/3\). Then

\[
 H=b\sqrt{2/3},\qquad \Gamma_1=3,\qquad g_*=3/4,
 \qquad m_1=1/(3\sqrt2),\qquad
 k_1=\frac{2b}{9\sqrt2}.
\]

The same lower-bound constant can equivalently be written
\(k_1=H/(3\sqrt3)\). A direct two-dimensional calculation reproduces it;
the proof above already supplies it uniformly.

Writing \(c_2=q\), \(c_1=1/2-q\), the two eigenvalues are

\[
 \lambda_\pm(q)=\frac32
 \pm3\sqrt{\frac14-\frac32q+3q^2}.
 \tag{P24}
\]

Every \(0<q<1/2\) has nonzero projection of \(h\) on the smaller mode.
The smaller rate has maximum \(3/4\) at \(q=1/4\). At \(q=0\), the center
excites only the eigenvalue \(3\).

Accordingly, the leading coefficient is \(4/3\) for
\(\delta_\eta\ge\eta\) in the power-law regimes, and \(1/3\) when
\(\alpha>1\) or when \(\alpha=1\) with \(\rho<1\).
In particular the radius-one critical endpoint has a fourfold cost jump.
This is an analytic counterexample to any unrestricted claim that the
general-graph endpoint always equals the nominal coefficient.

## Part C. Boundary layer and capped paths

### 1. Common model

Fix a path on n>=3 vertices, a strictly positive probability vector pi, and an edge i--(i+1). The weighted centered Hilbert space is V=L2_0(pi). Write

\[
h=a\left(\frac{e_i}{\pi_i}-\frac{e_{i+1}}{\pi_{i+1}}\right),\qquad
0<a<\pi_{i+1},\qquad H=\|h\|_\pi.
\]

The initial probability is p=pi+a(e_i-e_{i+1}); all sufficiently small full Hilbert balls around h remain physical. For a fixed-radius ball, impose the explicit coordinate condition delta sqrt((1-pi_j)/pi_j)<1+h_j for every j. Edge conductances are positive, sum to 1/2, and L=D^{-1}B diag(c) B^T. Thus the stationary mean jump activity is exactly one. The generator is static during each experiment, but may depend arbitrarily on the target eta. Define

\[
R_\delta(L,t)=\sup_{u\in V,\ \|u\|_\pi\le\delta}\|e^{-tL}(h+u)\|_\pi,
\qquad T_\delta(\eta)=\inf_{c>0,\,2\sum c=1}\inf\{t\ge0:R_\delta(L_c,t)\le\eta\}.
\]

Let J(j)=j, sigma^2=Var_pi(J), and

\[
g_*=(2\sigma^2)^{-1},\qquad
\Gamma_i=\tfrac12(\pi_i^{-1}+\pi_{i+1}^{-1}).
\]

The path's fastest gap is g_*; the largest nominal visible rate for this dipole is Gamma_i. The latter follows from the Rayleigh inequality gamma_h(L)<= <h,Lh>/H^2 and the fact that the dipole's largest edge difference is uniquely on edge i. Concentrating all conductance on that edge attains Gamma_i in the closure. Since n>=3, g_*<Gamma_i: if a gap maximizer achieved Gamma_i, both Rayleigh inequalities would force all conductance onto that edge, whose gap on V is zero.

### 2. Quantitative slow-mode leakage

Let f be the normalized increasing Fiedler eigenfunction of any positive path generator and g its gap. Put P_j=sum_{k<=j} pi_k. The step-function decomposition of a nondecreasing centered unit vector proves

\[
-\sum_{k\le i}\pi_k f_k\ge m_i,
\quad
m_i=\min\left\{(1-P_i)\sqrt{\frac{\pi_1}{1-\pi_1}},\
P_i\sqrt{\frac{\pi_n}{1-\pi_n}}\right\}>0.
\]

Summing the eigenvalue equation on the prefix gives

\[
c_i(f_{i+1}-f_i)=-g\sum_{k\le i}\pi_k f_k.
\]

Because c_i<=1/2,

\[
|\langle h,f\rangle_\pi|=a(f_{i+1}-f_i)\ge K_i g,
\qquad K_i=2a m_i>0.\tag{L}
\]

In particular a worst-case perturbation parallel to f yields, at every feasible arrival time,

\[
\delta+K_i g\le\eta e^{gt}.\tag{S}
\]

Part B supplies the self-contained derivation of the Fiedler and step lemmas. This inequality, not mere nonvanishing overlap for each fixed chain, is what controls precision-dependent designs.

### 3. Finite-time lower bound at and above the critical radius

If delta>=eta>0, then

\[
T_\delta(\eta)\ge \frac1{g_*}\log\frac{\delta+K_i g_*}{\eta}.\tag{F}
\]

Indeed, the function F(g)=log(delta+K_i g)-tg is concave on [0,g_*]. If t is strictly smaller than the right side, then F(g_*)>log eta and F(0)=log delta>=log eta. Concavity gives F(g)>log eta for every g in (0,g_*], contradicting (S). This handles delta=eta without replacing a strict positive gap by a disconnected zero gap. Conversely the fastest-gap path has

\[
T_\delta(\eta)\le \frac1{g_*}\log\frac{H+\delta}{\eta}
\]

when H+delta>eta. Consequently if delta_eta>=eta and delta_eta is bounded above and tends either to zero or to a fixed positive number, T_delta(eta)=g_*^{-1}log(1/eta)+O(1).

### 4. A subcritical boundary-layer law

**Theorem B.** Fix kappa>0 and set delta_eta=eta(1-eta^kappa), for 0<eta<1. Then

\[
\boxed{\lim_{\eta\downarrow0}\frac{T_{\delta_\eta}(\eta)}{\log(1/\eta)}
=\min\left\{\frac{1+\kappa/2}{\Gamma_i},\frac1{g_*}\right\}.}\tag{B}
\]

This is a boundary layer below the critical radius, not the power-radius model delta=rho eta^alpha: here alpha=1 and rho itself approaches one.

#### Upper bound

The fixed fastest-gap path gives the second branch. For the first branch use the closed single-edge generator L0. It sends h to xh, x=e^{-Gamma_i t}, and is the identity on the orthogonal complement of h in V. Maximizing over the fast-coordinate perturbation z and the remaining ball gives

\[
R_\delta(L_0,t)^2=\max_{|z|\le\delta}\{x^2(H+z)^2+\delta^2-z^2\}.
\]

When z_*=x^2H/(1-x^2)<=delta, the maximum is

\[
R_\delta(L_0,t)^2=\delta^2+\frac{H^2x^2}{1-x^2}.\tag{R}
\]

Take t=((1+kappa/2)/Gamma_i+epsilon)ell, ell=log(1/eta). Then x^2=eta^{2+kappa+2Gamma_i epsilon}, so the interior condition holds, and

\[
\eta^2-\delta_\eta^2=2\eta^{2+\kappa}-\eta^{2+2\kappa}
\]

dominates the excess term in (R). Moreover eta-R_delta(L0,t) is bounded below by a positive constant times eta^{1+kappa} for small eta. Mix L0 with a fixed positive activity-one path by weight eta^M, where M>1+kappa. Duhamel's formula for self-adjoint contraction semigroups bounds the change in R by C t eta^M(H+delta)=o(eta^{1+kappa}). This restores every permitted edge without changing the leading coefficient and proves the first upper bound.

#### Lower bound

For an infimum lower bound, choose feasible times at most an additive one above the infimum. It therefore suffices to consider an arbitrary feasible sequence eta_l down to zero with t_l/ell_l bounded, and pass to subsequences so that t_l/ell_l tends to s and L_l tends to L0. There is no restriction on how the design depends on eta.

If g(L0)>0, the leakage bound (L) implies a nonzero limiting center overlap at the slow mode; (S) gives s g(L0)>=1. Thus s>=1/g_*.

Suppose g_l tends to zero. From (S),

\[
K_i g_l\le\eta_l(e^{g_l t_l}-1)+(\eta_l-\delta_l)
\le\eta_l g_l t_l e^{g_l t_l}+\eta_l^{1+\kappa}.
\]

Since t_l=O(ell_l), g_l tends to zero, and eta_l t_l exp(g_l t_l) tends to zero, this implies

\[
g_l\le 2K_i^{-1}\eta_l^{1+\kappa}.\tag{G}
\]

Let gamma0 be the smallest eigenvalue of L0 visible from h. The case gamma0=0 is impossible for a finite s: a small isolated spectral cluster at zero has an h projection bounded away from zero and decays at only exp[-o(1)t_l]. If gamma0>0, choose an arbitrarily small isolated cluster around it. It has limiting h projection norm A0>0 and eigenvalues at most gamma0+epsilon. For large l this cluster is orthogonal to the Fiedler eigenfunction f_l. Choosing u_l=delta_l f_l with sign aligned to the center's Fiedler projection, and discarding the nonnegative cross term, gives

\[
(A_0/2)^2e^{-2(\gamma_0+\epsilon)t_l}
\le \eta_l^2-\delta_l^2 e^{-2g_l t_l}.
\]

By (G), the right side is

\[
\eta_l^2-\delta_l^2+O(\eta_l^2 g_l t_l)
=O(\eta_l^{2+\kappa}).
\]

Therefore s(gamma0+epsilon)>=1+kappa/2. Let epsilon decrease to zero. Since gamma0<=Gamma_i by the dipole Rayleigh bound, s>=(1+kappa/2)/Gamma_i. The two subsequence cases establish the lower bound in (B).

### 5. Microscopic rate cap: the divergence persists

Now restrict to uniform equilibrium, n>=4, the endpoint dipole i=1, and the additional constraint

\[
0<q_j=n c_j\le1\quad(j=1,\ldots,n-1),\qquad
\sum_{j=1}^{n-1}q_j=n/2.\tag{C}
\]

Every jump in either direction has rate at most one. The constraint set is nonempty. The fastest activity-constrained path remains feasible because

\[
q_j^*=\frac{3j(n-j)}{n^2-1}<1,
\qquad g_*^{\rm cap}=\frac6{n^2-1}.
\]

The nominal visible-rate optimum over the capped closure is exactly

\[
\Gamma^{\rm cap}=2.\tag{N}
\]

For attainability choose q1=1, q2=0, and q3=...=q_{n-1}=(n-2)/(2(n-3)). These satisfy the cap for n>=4 and the activity equality. The endpoint pair is an isolated two-state component, and h decays exactly at rate two. The spectator component carries the remaining activity but contains no center perturbation.

For the upper bound, any closed capped path whose component masses fail to balance h has visible rate zero. Otherwise vertices 1 and 2 belong to the same connected component, which is a path of some size m>=2. Its Fiedler eigenfunction is strictly increasing, so its projection on the endpoint dipole is nonzero. Thus the visible rate is that component's gap. Increasing each component edge to rate one increases its Laplacian in Loewner order. The unit-rate m-path gap is 2(1-cos(pi/m))<=2, with strict inequality for m>=3. Hence no capped closed design has visible rate above two. This proof does not incorrectly substitute the capped Rayleigh bound, which can be larger than two.

The leakage bound (L), the finite-time critical bound (F), and the compact spectral-cluster lower arguments survive the restriction. The fastest-gap design gives the required upper bound. For subcritical upper bounds, the above capped closed optimizer has h as a rate-two eigenvector and is a contraction on its orthogonal complement. Therefore its robust error is bounded above by the single-axis formula (R) with x=e^{-2t}. Convex mixing with the strictly interior capped fastest-gap design restores all edges while preserving the cap and activity. It follows that

\[
\boxed{\lim_{\eta\downarrow0}\frac{T^{\rm cap}_{\rho\eta^\alpha}(\eta)}{\log(1/\eta)}=
\begin{cases}
(n^2-1)/6,&0\le\alpha<1,\text{ or }\alpha=1,\rho\ge1,\\
1/2,&\alpha>1,\text{ or }\alpha=1,0<\rho<1.
\end{cases}}\tag{P}
\]

At alpha=0 the usual full-ball positivity restriction is retained. For the boundary layer,

\[
\boxed{\lim_{\eta\downarrow0}\frac{T^{\rm cap}_{\eta(1-\eta^\kappa)}(\eta)}{\log(1/\eta)}=
\min\{(1+\kappa/2)/2,(n^2-1)/6\}.}\tag{BC}
\]

In the lower proof of (BC), the limiting visible cluster is bounded by (N), not by a global eigenvalue bound. The relevant generators can have other eigenvalues above two.

The critical ratio between the robust and nominal coefficients is (n^2-1)/3. It is unbounded even though all microscopic jump rates are uniformly bounded by one. The uncapped uniform-path ratio is n(n^2-1)/6. These compare leading log-accuracy coefficients at fixed n before allowing n to vary; no unproved joint n--eta uniform limit is asserted.

## Part D. Flow design and complete-graph repair

### 1. Fixed model

Let G=(V,E) be a finite connected simple graph, let pi_i>0 sum to one, and let h be a nonzero pi-centered vector. Put b_i=pi_i h_i. Conductances c_e>=0 give

\[
 (L_ch)_i=\pi_i^{-1}\sum_{j:\{i,j\}\in E}c_{ij}(h_i-h_j),
 \qquad 2\sum_e c_e=1.
\]

The closed conductance simplex allows zero edges. Its interior requires c_e>0 for every prescribed edge. The historical manuscript in Part H defines gamma(c,h) as the smallest eigenvalue whose spectral projector does not annihilate h, including zero, and proves that the optimized high-precision nominal arrival coefficient is 1/Gamma, where Gamma=max_c gamma(c,h) over the closed simplex.

Write E_neq for edges whose h values differ, orient each from larger h to smaller h, and put d_e=h_tail-h_head>0. The oriented incidence B has +1 at the tail and -1 at the head. Equal-value edges are denoted E_eq. All directed graphs below are therefore acyclic, but their weak underlying graph may be disconnected.

### 2. Complete eigenflow description and exact restricted optimum

#### Theorem G1 (all h-eigen designs)

There is a closed activity-one design satisfying L_ch=lambda h for some lambda>0 if and only if

\[
 Bq=b,\qquad q_e\ge0\quad(e\in E_{\ne})                 \tag{G1}
\]

is feasible. When feasible, define

\[
 C_G(h)=\min\left\{\sum_{e\in E_{\ne}}q_e/d_e:
                     Bq=b,\ q\ge0\right\}.
\]

Then C_G(h)>0, the minimum is attained, and the largest h-eigenvalue in the closed activity-one class is exactly

\[
 \boxed{\Lambda_G(h)=\frac{1}{2C_G(h)}.}                 \tag{G2}
\]

Every minimizer q gives an optimizer by c_e=Lambda_G(h)q_e/d_e on E_neq and c_e=0 on E_eq. Conversely every h-eigen design has q_e=c_e d_e/lambda and satisfies

\[
 1=2\lambda\sum_{E_{\ne}}q_e/d_e+2\sum_{E_{=}}c_e,
\]

so lambda<=Lambda_G(h). Equal-h edges consume activity without helping the eigenvalue equation.

**Proof.** The displayed q substitution turns the equation diag(pi)L_ch=lambda b into Bq=b. Conversely a feasible q with finite positive cost C defines c_e=q_e/(2Cd_e), giving activity one and eigenvalue 1/(2C). A feasible cost is positive because b is nonzero. A minimizing sequence lies in a compact box: every coordinate satisfies q_e<=C_0 max_f d_f for any uniform upper bound C_0 on cost. Passing to a subsequence proves attainment. The last activity identity proves the upper bound and the stated optimizer. QED.

This is an exact optimum **within the h-eigenvector subclass**. In general it has not been shown to equal Gamma. The distinction is essential: gamma can arise from several visible eigenvalues.

#### Theorem G2 (strict support has an exact finite cut certificate)

A positive-support design with L_ch=lambda h, lambda>0, exists if and only if a solution of (G1) has q_e>0 for every unequal-h edge. Equivalently, for every vertex set S with no unequal-h directed edge leaving S,

\[
 b(S)\le0,\quad\text{and}\quad
 b(S)=0\Longleftrightarrow\text{no unequal-h edge enters S}. \tag{G3}
\]

The equivalence includes S=empty,V and unions of weak components. Thus it also requires zero b mass on each weak component of the unequal-h subgraph. Edges of equal h can be assigned any positive conductance before the overall activity normalization.

**Proof.** Summing Bq=b over a sink-closed S gives b(S)=-sum_(edges entering S)q_e. This proves necessity and exact strictness. Conversely let k(S) count incoming unequal-h edges. Since there are finitely many such S, choose epsilon>0 small enough that b(S)+epsilon k(S)<=0 for all of them; for k(S)=0 the condition gives b(S)=0. Set b'=b-epsilon B1. For sink-closed S, b'(S)=b(S)+epsilon k(S)<=0. The ordinary directed transshipment feasibility theorem gives q'>=0 with Bq'=b'. For completeness, this follows by adding a source with capacities b_i'^+, a sink with capacities b_i'^-, and large-capacity arcs on the directed graph: every cut that crosses a directed arc has enough capacity, while the remaining cuts are precisely the sink-closed sets and have capacity at least total positive supply. Then q=q'+epsilon1 is strictly positive. Convert q to conductances using Theorem G1, assign positive equal-h conductances, and rescale all conductances to activity one. QED.

If the strict condition holds, the supremum h-eigenvalue over the positive-support class equals Lambda_G(h): mix any closed optimizer with one strictly positive h-eigen design. The mixture keeps h as an exact eigenvector, its eigenvalue tends to Lambda_G(h), and every edge remains positive. Attainment at Lambda_G(h) requires a minimum-cost solution with all unequal-edge flows positive and no equal-h edges, because the latter necessarily waste positive activity; the zero-equal-edge case follows directly from the activity identity.

The finite cut family is an exact structural certificate; a polynomial-size flow/linear-program input suffices for computation. It is not necessary to enumerate all subsets in order to solve the optimization.

### 3. Complete graph: explicit antitone transportation formula

Let P={i:h_i>0}, N={j:h_j<0}, Z={k:h_k=0}. Write a_i=h_i>0 and z_j=-h_j>0, with supplies u_i=pi_i a_i, demands v_j=pi_j z_j, and common mass M=sum_P u_i=sum_N v_j>0.

#### Theorem G3 (complete-graph eigenvalue optimization)

For the complete graph,

\[
 C_{K_n}(h)=\min_{q_{ij}\ge0}
       \sum_{i\in P,j\in N}\frac{q_{ij}}{a_i+z_j},
 \quad\sum_jq_{ij}=u_i,\quad\sum_iq_{ij}=v_j.           \tag{G4}
\]

Sort the positive values a_i increasingly and the negative magnitudes z_j decreasingly. Greedily pair remaining supply with remaining demand in those orders. This antitone coupling attains (G4), so Lambda=1/(2C) is computable after sorting in O(n log n) arithmetic operations. There are at most |P|+|N|-1 nonzero paired edges, with fewer if cumulative masses coincide.

**Reduction proof.** Any nonnegative directed flow in the h-descending acyclic graph decomposes into paths from vertices of positive divergence to vertices of negative divergence. One obtains such a decomposition by adding a super-source and super-sink, or by successively following positive arcs. Every path starts at a positive h value and ends at a negative h value, although a positive-demand internal vertex may pass some flow onward. For a descending path with drops d_1,...,d_k, its unit-flow cost is sum 1/d_l, which is at least 1/(sum d_l). Replacing that path by the direct edge between its endpoints preserves all node divergences and does not increase cost. The replacement is strictly cheaper for k>=2. Summing the path replacements gives a direct positive-to-negative coupling and proves (G4). Conversely every such coupling is an allowed eigenflow.

**Optimal ordering proof.** The cost f(a,z)=1/(a+z) satisfies

\[
 f(a,z)+f(a',z')\ge f(a,z')+f(a',z)
 \quad(a\le a',\ z\le z'),                            \tag{G5}
\]

as follows by integrating its strictly positive mixed derivative 2/(a+z)^3 over the rectangle. Replacing equal small masses on the concordantly ordered pairs (a,z),(a',z') by (a,z'),(a',z) preserves marginals and weakly lowers cost. Successive such exchanges yield the antitone quantile coupling. A finite constructive proof fixes the least a row and greatest z column: if their required overlap is not already maximal, exchange mass from another positive entry in that row and another positive entry in that column into their intersection; (G5) does not increase cost. Remove the exhausted row or column and induct. This is exactly the stated greedy rule. QED.

The graph of the antitone coupling is sparse, but the positive-support complete-graph supremum remains the same because reset is a positive-support h-eigen design for every centered h.

#### Corollary G3.1 (universal rate two, with sharp support-mass refinement)

Let p_s=sum_(h_i!=0) pi_i. Then

\[
 \boxed{\Lambda_{K_n}(h)\ge2/p_s\ge2.}                \tag{G6}
\]

In particular Gamma>=2/p_s. The constant is attained when all nonzero h values are +a or -a and the total pi mass at each sign is p_s/2; for these centers the baseline maximum-gradient upper bound also gives Gamma=2/p_s.

**Proof.** Use the product coupling q_ij=u_i v_j/M in (G4). Since az/(a+z)<=(a+z)/4,

\[
 C\le\frac1M\sum_{i,j}\pi_i\pi_j\frac{a_i z_j}{a_i+z_j}
 \le\frac{1}{4M}\left[M\sum_N\pi_j+M\sum_P\pi_i\right]
 =p_s/4.
\]

If all nonzero magnitudes equal a, every allowed direct cost equals1/(2a) and M=ap_s/2, so C=p_s/4. The maximum edge drop is 2a and ||h||_pi^2=a^2p_s; the inherited Jensen/Rayleigh bound gives Gamma<=2/p_s. QED.

The refinement is sharp; there is no claim that every non-binary preparation has Gamma strictly larger than its eigenvector optimum.

### 4. Globally exact preparation class beyond three states

For uniform pi on n vertices, tr(L|_(1-perp))=n. If h is not an eigenvector, its cyclic visible subspace has dimension at least two. Thus

\[
 \gamma(c,h)\le n/2                                      \tag{G7}
\]

for every such design, even when the support is disconnected. To see this, choose two orthogonal eigenvectors with nonzero h projections in distinct eigenspaces. Both eigenvalues are at least gamma, so their sum is at least2gamma and at most tr L=n. The argument also permits multiplicities: if all nonzero h projections lie in a single repeated eigenspace, h itself is an eigenvector and belongs to the other case.

#### Theorem G4 (transport certificate for the unrestricted nominal optimum)

On the complete graph with uniform pi, if the computable Lambda from (G4) satisfies Lambda>=n/2, then

\[
 \boxed{\Gamma(K_n,\pi,h)=\Lambda_{K_n}(h).}           \tag{G8}
\]

This holds, in particular, whenever h has at most four nonzero coordinates. It therefore solves the full nominal design problem for every centered preparation on K_4, and for every at-most-four-supported centered preparation on K_n for arbitrary n.

**Proof.** Every h-eigen design has gamma<=Lambda by Theorem G1. Every non-h-eigen design has gamma<=n/2<=Lambda by (G7). An eigenflow optimizer attains gamma=Lambda in the closed class, proving equality. If h has m<=4 nonzero coordinates, p_s=m/n, so Corollary G3.1 gives Lambda>=2n/m>=n/2. QED.

Using the inherited all-generator coefficient theorem, the exact optimized nominal arrival coefficient in this class is 2C from the explicit antitone transportation computation. This optimizes over all generators, not merely the constructed sparse one. The general n-dimensional assertion Gamma=Lambda without the trace certificate remains unproved here and must not be inferred.

#### Nonuniform trace certificate

The same argument has a precise sufficient condition for nonuniform equilibrium. In symmetric coordinates, set v=sqrt(pi), H=v-perp, and let W be the compression of diag(pi) to H. Let omega_2 be the sum of its two smallest eigenvalues (n>=3). Activity equals tr(W L_sym|_H). If h excites at least two distinct eigenvalues, then

\[
 1\ge\gamma\sum_{k\ \mathrm{visible}}u_k^TWu_k
 \ge\gamma\omega_2,
\]

by the variational principle for the sum of the two least eigenvalues. Consequently Lambda>=1/omega_2 certifies Gamma=Lambda. The same statement works for an arbitrary graph provided its eigenflow is feasible; on a complete graph feasibility is automatic. This is a sufficient, not necessary, criterion. It is computable using one flow problem and the fixed matrix W.

#### Explicit four-state example

Take uniform pi, h proportional to (-3,-1,1,3), with proportionality in (0,1/3) for physical probabilities. The antitone coupling gives cost5/24 and Lambda=12/5. The conductances are

\[
 c_{13}=3/20,\quad c_{14}=1/5,\quad c_{24}=3/20,
\]

and all others zero. The corresponding Laplacian is

\[
 L=\begin{pmatrix}
 7/5&0&-3/5&-4/5\\
 0&3/5&0&-3/5\\
 -3/5&0&3/5&0\\
 -4/5&-3/5&0&7/5
 \end{pmatrix}.
\]

Its eigenvalues are0,2/5,6/5,12/5 and Lh=(12/5)h. Therefore Gamma=12/5 and the all-generator nominal time coefficient is5/12, compared with the fastest-gap coefficient3/4. Positive complete-graph support is obtained by reset mixing; the closed sparse design itself already has connected support but does not have every K4 edge.

### 5. A constructive sufficient criterion for critical-radius repair

Let c0 be a closed activity-one design with h eigenvalue lambda0>0. Suppose there is a positive-support activity-one design c1 with h eigenvalue lambda1>0. Let g1>0 be the gap of L1. For epsilon in (0,1), set L_epsilon=(1-epsilon)L0+epsilon L1. Then

\[
 L_\epsilon h=((1-\epsilon)\lambda_0+\epsilon\lambda_1)h,
 \qquad g(L_\epsilon)\ge\epsilon g_1.                  \tag{G9}
\]

The first statement uses the exact common eigenvector; the second is the quadratic-form bound L0>=0 and L1>=g1I on the centered space. This does not require the two full matrices to commute.

#### Theorem G5 (computable no-penalty endpoint criterion)

Fix rho>0 and delta_eta=rho eta. If lambda0=Gamma, the above assumptions imply

\[
 \lim_{\eta\downarrow0}
  T_{\rho\eta}(\eta)/\log(1/\eta)=1/\Gamma.             \tag{G10}
\]

In particular, Theorems G1--G2 give an algorithmic sufficient condition whenever the eigenflow optimum is independently certified as globally optimal (for instance G4 or the inherited maximal-gradient saturation condition).

**Proof.** The robust error is at least the nominal error, giving liminf>=1/Gamma by the inherited nominal theorem. For the upper bound, choose epsilon=K/log(1/eta) and t=(1/Gamma)log(1/eta)+C, with fixed positive constants K,C. The nominal error equals

\[
 H\exp\{-[(1-\epsilon)\Gamma+\epsilon\lambda_1]t\}
 \le H\eta\exp\{K(\Gamma-\lambda_1)/\Gamma-\Gamma C+o(1)\}.
\]

The uncertainty contribution is at most rho eta exp(-epsilon g1 t), which tends to rho eta exp(-Kg1/Gamma) relative to eta. Choose K so this coefficient is less than1/3, and then choose C so the nominal coefficient is less than1/3. The triangle inequality yields robust error below eta for small eta. The constructed design has every prescribed edge positive. QED.

This is an O(1)-above-leading upper construction, not an arbitrary-graph O(1) two-sided asymptotic claim.

#### Theorem G6 (complete graphs have no critical-radius jump)

For every positive pi, nonzero centered h, and rho>0 on K_n,

\[
 \lim_{\eta\downarrow0}
 T_{\rho\eta}(\eta)/\log(1/\eta)=1/\Gamma(K_n,\pi,h).  \tag{G11}
\]

Here Gamma need not be given by the eigenflow formula. Let L0 be any closed maximizer of the inherited nominal problem. Set S=1-sum pi_i^2. The activity-one reset generator is L_reset=(1/S)P_H and has conductances pi_i pi_j/S. It commutes with every reversible L0. Hence the mixture with weight epsilon keeps all L0 spectral subspaces and transforms every centered eigenvalue lambda to(1-epsilon)lambda+epsilon/S. In particular h has no newly created projection onto the slow/kernel modes of L0, its slowest visible rate is at least(1-epsilon)Gamma+epsilon/S, and its gap is at leastepsilon/S. The proof of G5 applies verbatim with lambda1=g1=1/S, using the spectral upper norm bound instead of an exact single eigenvector. QED.

The complete-graph no-jump theorem is a sharp structural contrast to the path preparation whose tiny positive connecting edge necessarily leaks the center into its slow mode. Complete connectivity is used because the commuting reset generator may otherwise introduce forbidden edges. No generic sparse-graph no-jump conclusion follows.

#### Theorem G7 (an exact complete-graph comparison with capped individual rates)

The commuting-reset proof remains valid in any closed convex conductance subclass containing the positive activity-one reset generator: mixing preserves that class and its positive support. In particular take uniform equilibrium on K_n, n>=2, individual symmetric jump rates 0<=q_ij<=1, and stationary activity one, equivalently sum_(i<j)q_ij=n/2. Let h=b(e_1-e_2), 0<b<1. Then

\[
 \Gamma^{\mathrm{cap}}_{K_n}(h)=\frac{n+6}{4},\qquad
 \lim_{\eta\downarrow0}
 \frac{T^{\mathrm{cap}}_{\rho\eta}(\eta)}{\log(1/\eta)}
 =\frac4{n+6}\quad\text{for every fixed }\rho>0.       \tag{G12}
\]

**Proof.** The Rayleigh quotient of h is

\[
 2q_{12}+\frac12\sum_{j\ge3}(q_{1j}+q_{2j})
 \le\frac32q_{12}+\frac n4\le\frac{n+6}{4}.
\]

The smallest visible rate gamma_h is bounded by this quotient; individual larger visible eigenvalues need not be. Set q_12=1, q_1j=q_2j=1/4 for j>=3, and all spectator-to-spectator rates zero. These rates obey the cap and their sum is1+(n-2)/2=n/2. They make h an exact eigenvector with eigenvalue2+(n-2)/4=(n+6)/4. Thus the closed optimum is exactly the stated value. The reset rates are q_ij=1/(n-1)<=1, so reset mixing remains inside the capped class and supplies the positive-support critical-radius upper bound. The nominal lower bound supplies the reverse coefficient. QED.

For n>=4, combining this with the separately proved capped-path critical coefficient (n^2-1)/6 gives an exact same-equilibrium, same-preparation, same stationary-activity and same individual-jump-cap topology comparison:

\[
 \frac{\text{capped path critical coefficient}}
      {\text{capped complete-graph critical coefficient}}
 =\frac{(n^2-1)(n+6)}{24}.
\]

This compares different allowed topologies; the complete graph has growing degree, so a cap on each individual jump rate does not uniformly cap the total exit rate of each state. It is not an identical-degree or identical-exit-rate comparison. The main capped-path discontinuity already exists within a single fixed path and does not rely on this cross-topology comparison.

### 6. Scope and unresolved issues

1. The classical inverse eigenvector and flow algorithms are not claimed invented here; see Lin--Shirazi (LAA748(2026), DOI10.1016/j.laa.2026.06.011) for the inverse Fiedler problem, and Sun--Boyd--Xiao--Diaconis (SIAM Review2006) for activity-constrained gap design.
2. G4's full-design conclusion rests on the explicit trace certificate. It must not be extended to arbitrary complete-graph h without a proof.
3. Failure of G2 only excludes an exact h-eigen positive repair; it does not by itself prove a robust endpoint jump. A multi-mode invariant repair might exist. The path lower-bound argument is separate.
4. G5 assumes that its closed eigenvalue lambda0 is globally Gamma. A merely favorable constructed rate cannot be silently renamed the global nominal optimum.
5. The new results concern static reversible generators, stationary mean activity one, and the specified L2(pi) norm. Preparation/control costs and thermomajorization crossing are outside these results.
6. Exploratory floating-point searches found no counterexample to complete-graph Gamma=Lambda for more general h, but this is not evidence of a proof and is not a theorem here. No such conjecture is needed by G1--G6.

## Part E. Reproducibility, limitations and references

### E.1 What the diagnostics verify

The accompanying Python programs test exact four-cycle identities, double-star spectra and graph criteria. They generate their output when run. Other numerical examples in the text are reported diagnostics. No floating-point check substitutes for a proof.

The optional additive-constant refinements retained in the research derivation are not promoted to new main theorems in this cumulative draft. No finite grid search is used to prove a global optimum. No statement here has been compiled in Lean.

### E.2 Remaining questions

The all-graph criterion for whether the critical coefficient equals the nominal coefficient is open within this research. The positive eigenflow cut condition is sufficient when a globally optimal eigenvector design is available, but its failure alone does not prove a jump. Arbitrary-center global visible-rate optimization beyond the trace-certificate regime remains unresolved. Extending the sharp path boundary layer to natural Gibbs curves or other uncertainty geometries requires new proofs. Simultaneous growing-system and improving-accuracy limits, total implementation cost, and time-varying controls are outside the present results.

### E.3 Primary references used in the new comparison

Author preprints are not silently identified with an unread final publication. Historical references remain with Part H.

**[LP01]** Jun Sun, Stephen Boyd, Lin Xiao, Persi Diaconis. *The Fastest Mixing Markov Process on a Graph and a Connection to a Maximum Variance Unfolding Problem*. SIAM Review, 2006. [doi:10.1137/S0036144504443821](https://doi.org/10.1137/S0036144504443821). Reading scope: Author metadata; PDF introduction and linear rate-cost formulation; selected §5.1 and §5.2 path result. Not all proofs or the nonuniform-equilibrium extension re-read.

**[LP02]** James Allen Fill, Jonas Kahn. *Comparison inequalities and fastest-mixing Markov chains*. The Annals of Applied Probability, 2013. [doi:10.1214/12-AAP886](https://doi.org/10.1214/12-AAP886). Reading scope: Abstract/introduction; §6 continuous-time remarks and §7 ladder-condition discussion through Theorem 7.1 statement. Not a complete proof audit.

**[LP03]** Sam Olesker-Taylor, Luca Zanetti. *Geometric bounds on the fastest mixing Markov chain*. Probability Theory and Related Fields, 2024. [doi:10.1007/s00440-023-01257-x](https://doi.org/10.1007/s00440-023-01257-x). Reading scope: Publisher metadata, abstract and introduction §§1.1–1.2 opening. Full article accessible; later proofs not re-read in this review.

**[LP04]** Kamil Korzekwa, Matteo Lostaglio. *Optimizing Thermalization*. Physical Review Letters, 2022. [doi:10.1103/PhysRevLett.129.040602](https://doi.org/10.1103/PhysRevLett.129.040602). Reading scope: Publisher abstract/metadata; author PDF introduction Q1–Q3, control model, Theorem 1 and generalized entropy-production setup, pp.1–3. Publisher full article was sign-in restricted; algorithm details not fully audited.

**[LP05]** Tan Van Vu, Hisao Hayakawa. *Thermomajorization Mpemba Effect*. Physical Review Letters, 2025. [doi:10.1103/PhysRevLett.134.107101](https://doi.org/10.1103/PhysRevLett.134.107101). Reading scope: Publisher metadata/abstract; author main text setup, Results 2–5 and conclusion/open question. Supplement proofs not independently read.

**[LP06]** Israel Klich, Oren Raz, Ori Hirschberg, Marija Vucelja. *Mpemba Index and Anomalous Relaxation*. Physical Review X, 2019. [doi:10.1103/PhysRevX.9.021060](https://doi.org/10.1103/PhysRevX.9.021060). Reading scope: Publisher abstract, bibliographic record and popular summary. This review did not re-read the full PRX proofs.

**[LP07]** Jephian C.-H. Lin, Mahsa N. Shirazi. *Inverse Fiedler vector problem of a graph*. Linear Algebra and its Applications, 2026. [doi:10.1016/j.laa.2026.06.011](https://doi.org/10.1016/j.laa.2026.06.011). Reading scope: Publisher indexed abstract/introduction and institutional journal metadata; author v1 introduction, Problem 1.1 and selected tree algorithms/Theorems 2.20, 2.24, 2.26. The final journal PDF was not consulted.

**[LP08]** Matthew Mackinnon, Mauro Paternostro. *Robustness of the quantum Mpemba effect against state-preparation errors*. New Journal of Physics, 2026. [doi:10.1088/1367-2630/ae5840](https://doi.org/10.1088/1367-2630/ae5840). Reading scope: Author v2 introduction, selected model definitions, complete §II.1 including Eqs.(23)–(29) and Figs.2–6, §II.2 and conclusions. Comparison is limited to the author version.

**[LP09]** Andreas Dechant. *Minimum entropy production, detailed balance and Wasserstein distance for continuous-time Markov processes*. Journal of Physics A: Mathematical and Theoretical, 2022. [doi:10.1088/1751-8121/ac4ac0](https://doi.org/10.1088/1751-8121/ac4ac0). Reading scope: Author arXiv abstract and bibliographic listing; publisher access blocked. No technical proof comparison from full text.

**[LP10]** Federico Carollo, Antonio Lasanta, Igor Lesanovsky. *Exponentially Accelerated Approach to Stationarity in Markovian Open Quantum Systems through the Mpemba Effect*. Physical Review Letters, 2021. [doi:10.1103/PhysRevLett.127.060401](https://doi.org/10.1103/PhysRevLett.127.060401). Reading scope: Publisher abstract and formal metadata; full paper sign-in restricted and not independently read here.

**[LP12]** Mauro Passacantando, Fabio Raciti. *A Complete Characterization of the Inverse Eigenvector Centrality Problem for Undirected Graphs*. arXiv preprint, 2026. [doi:10.48550/arXiv.2604.26796](https://doi.org/10.48550/arXiv.2604.26796). Reading scope: Primary arXiv abstract only; HTML full-text route disabled. No journal publication independently verified.


## Part H. Preparation precision and optimal activity allocation in reversible thermalization

Section numbers in this part are local. Parts B–D partially answer the general-graph critical endpoint problem. An all-graph classification remains open.


### Abstract

We optimize static reversible finite-state thermalization under a fixed
stationary mean jump activity, without prescribing a spectral gap. The objective
depends on both the desired accuracy and uncertainty in the initial preparation.
For a complete graph with uniform equilibrium we solve a positive-matrix
relaxation of the finite-time worst-case error over an eccentric Euclidean ball.
The underlying enclosing-ellipsoid root and axial geometry have prior art; our
claims concern the exact additional Markov realization conditions and their
consequences. A two-coordinate preparation attains the relaxation at every
positive deadline in the closed conductance class. Before an explicit critical
time the optimum is disconnected and gives only an infimum among fully positive
rates; afterwards it is positive and attained. For arbitrary preparations, a
simple sign parameter gives the necessary and sufficient realization deadline.
Inverting the exact error yields a preparation-precision phase law. A compact
spectral-projector certificate extends the leading high-precision coefficient
to arbitrary graphs for uncertainty radii proportional to a power of the target
error, with exponent strictly below one.

For a single prescribed preparation on an arbitrary connected graph, we prove
that optimizing the slowest visible spectral rate over the compact conductance
closure gives the exact leading arrival-time coefficient, including designs
that change with precision and approach a disconnected boundary. On complete
three-state graphs the rate has a closed form for arbitrary positive equilibrium.
Natural Gibbs preparation intervals then distinguish fixed uncertainty, which
forces the fastest-gap coefficient, from shrinking uncertainty, which admits
an exact three-state interpolation. A bound on every individual jump rate clips
the preparation advantage by an explicit scalar constraint. This separates a
genuine activity-budget effect from the unrestricted rare-state exit rates that
can make activity-only speed ratios unbounded. We also supply a maximum-gradient
flow certificate for sharp finite-time bounds and a monotone-path comparison.
These claims are mathematical research results with stated domains, rather than
a claim to solve a public thermomajorization-crossing problem. Earlier correct
fixed-gap results and their complete proofs are retained in Appendix H.

### 1. Question, contribution boundary, and prior work

The preceding version fixed both the stationary activity and a prescribed small
gap. This continuation removes the prescribed-gap constraint. We ask how a
static reversible generator should distribute a fixed activity budget when the
initial state, its uncertainty, and the target error are specified. For a positive
equilibrium vector \(\pi\), conductances satisfy

\[
 \pi_iq_{ij}=\pi_jq_{ji}=c_{ij},\qquad
 \sum_i\pi_i\sum_{j\ne i}q_{ij}=2\sum_{i<j}c_{ij}=1.
\]

The probability perturbation is \(h_i=p_i/\pi_i-1\), the positive Laplacian is
\(L=-Q\), and the principal error is \(\|e^{-tL}h\|_{L^2(\pi)}\).
Its square is the chi-square divergence. Changing a target for the norm into a
target for its square changes a leading logarithmic coefficient by a factor of
two; this distinction is maintained throughout.

Activity-budget spectral optimization is established in Sun, Boyd, Xiao, and
Diaconis [R01]. Dependence of the optimal design on initial state, time, and
error criterion also has precedents, including the ladder examples and
continuous-time discussion of Fill and Kahn [R02]. Average-rate normalization
and graph-geometric fastest-mixing bounds appear in Olesker-Taylor and Zanetti
[R03]. Recent kinetic-gating work [R04] optimizes finite-time relaxation under
bounded, time-dependent edge controls; its control class and budget differ from
the static linear-activity class studied here. We do not claim that these broad
questions or the distinction between a visible rate and the gap are new.

There is direct geometric prior art for the root used in Part I. The quadratic
form maximum over \(h+\delta B\) equals that over its centrally symmetric convex
hull \([-h,h]+\delta B\). Sholokhov [R05, Section III, equations (17)--(20)]
studies an outer ellipsoid for an ellipsoid plus a segment. In the spherical
case, its positive-root equation becomes

\[
 d x^2+k[(d-1)x-1]=0,\qquad k=H^2/\delta^2.
\]

The substitution \(z=k/x\) gives
\(\delta^2z^2=H^2[(d-1)z+d]\), exactly the root below. The root, the axial
shape, and the enclosing-ellipsoid viewpoint are therefore attributed to prior
work. We provide a self-contained optimization proof incorporating contraction,
then determine when its unique optimum is a valid activity-constrained Markov
semigroup. We do not infer an unrestricted all-ellipsoid theorem from the
parameterized argument of [R05]. The broader enclosing-ellipsoid setting is
also classical [R06--R08].

Slow-mode cancellation and anomalous relaxation are established subjects
[R10]. Imperfect probability and temperature preparation already appear in
fixed-generator finite-time crossing analysis [R15]. The more specific claims
here are optimization over all generators in the stated class, exact Markov
feasibility, and the coupled preparation/target-precision laws. The original
minimum thermomajorization-crossing timescale discussed by Vu and Hayakawa
[R09] concerns two trajectories and all thermal monotones. We have not proved
an equivalence with that problem and do not claim to solve it. The exact
static robust question here is formulated by this continuation; an equivalent
previously published open statement was not located in the bounded search.

#### 1.1 Main results and explicit limits

| Result | Exact domain | What remains outside the claim |
|:--|:--|:--|
| Finite-time worst-case optimum and its inverse | Complete graph, uniform equilibrium, full physical Euclidean ball; exact value for a two-coordinate center | No closed form for the early-time arbitrary-center case below its feasibility threshold |
| Necessary and sufficient Markov realization | Arbitrary center on the same complete uniform graph; sign parameter \(\kappa(h)\) | A failed relaxation is not a quantitative estimate of the constrained gap |
| High-precision robust coefficient | Any finite connected graph, positive equilibrium, \(\delta=\rho\eta^\alpha\), \(0\le\alpha<1\) | The general-graph endpoint \(\alpha=1\) and a polynomial-time algorithm are not asserted |
| Nominal visible-rate coefficient | Any finite connected graph and fixed nonstationary preparation | A general bounded additive remainder is not asserted |
| Natural Gibbs uncertainty and capped-rate law | Complete three-state graph, distinct energies, off-equilibrium preparation center; cap high enough to admit reset | Not an arbitrary-dimensional Gibbs control theorem or a preparation-cost accounting |
| Maximum-gradient flow and ordered paths | Stated graph/cut and monotonicity assumptions | Classical flow, gap, and monotonicity ingredients are not claimed as new |

These are distinct domains. In particular, the complete-graph center condition
for a maximum-gradient nominal bound is not the two-coordinate condition for
the robust determinant bound. A vector taking three values can satisfy the
former while failing the latter.

#### 1.2 Three interpretable consequences

For a uniform complete graph on \(n\ge3\) states and a two-coordinate center,
if the preparation uncertainty obeys \(\delta=\rho\eta^\alpha\), then

\[
 \lim_{\eta\downarrow0}\frac{T(\eta)}{\log(1/\eta)}
 =\frac{1+(n-2)(1-\alpha)_+}{n}.
\]

Fixed uncertainty forces the fastest-gap coefficient, while uncertainty that
shrinks at least as fast as the target permits the nominal directional
coefficient. The cost of producing that more accurate preparation is not
included in the activity budget.

For a complete three-state system, put
\(H^2=\sum_i\pi_i h_i^2\), \(B=\sum_i\pi_i^2h_i^2\),
\(S=1-\sum_i\pi_i^2\), and \(M=\max_{i<j}h_ih_j\). Then the nominal optimum is

\[
 \Gamma=\frac{H^2+M}{B+SM}.
\]

Writing \(a=B/H^2\), \(b=S-a\), and
\(R_{\max}=1+H^2/M\) with \(R_{\max}=\infty\) when \(M=0\), a Gibbs-temperature
interval of halfwidth \(\rho\eta^\alpha\) has the exact leading coefficient

\[
 a+b\max\{(1-\alpha)_+,R_{\max}^{-1}\}.
\]

If every jump rate is capped by \(K\), the corresponding coefficient becomes
\(\max\{a+b(1-\alpha)_+,\Gamma_K^{-1}\}\), where Part III gives an explicit
scalar formula for \(\Gamma_K\). Thus the unbounded speed ratio obtainable
from unrestricted rare-state rates is clipped under a fixed microscopic cap.
The numerical example with ratio \(253/32\) is an exact illustrative instance,
not empirical evidence or an experimental prediction.

### 2. Reading and verification conventions

The three main parts use local theorem and equation numbers. Appendix H keeps
the preceding version's local numbering and proofs; statements there about
then-unresolved questions or source access are historical.

Every optimization distinguishes the compact closure, which allows zero
conductances, from the original class with every allowed edge positive. An
infimum in the latter need not be attained. Preparations and equilibrium are
fixed before a target-precision limit, except for the explicitly parameterized
uncertainty sets. All probability-ball claims impose positivity of every
member; for nonuniform equilibrium the coordinate evaluation norm is
\(\sqrt{(1-\pi_i)/\pi_i}\).

Floating-point diagnostics check consistency. Global optimality requires proof.


### Part I. Exact finite-time activity allocation

Numbers in this part are local. The centered-ellipsoid geometry and its quadratic root are attributed to prior work; the Markov feasibility and activity-constrained conclusions are stated separately.

#### 1. Model and physical preparation condition

Let `n>=3`, `d=n-1`, and `pi_i=1/n`. Work in the real mean-zero Hilbert space

\[
 \mathcal H=\{x\in\mathbb R^n:\sum_i x_i=0\},\qquad
 \langle x,y\rangle_\pi=n^{-1}x^Ty.
\]

Let `h` be a nonzero preparation perturbation, `H=||h||_pi`, and let `delta>0`.
The preparation set is the entire fixed ball

\[
 \mathcal U(h,\delta)=\{h+u:u\in\mathcal H,\|u\|_\pi\le\delta\}.
\]

For physical probabilities, assume

\[
 \min_i(1+h_i)>\delta\sqrt{n-1}.                         \tag{1.1}
\]

Indeed the norm of coordinate evaluation on `H` is `sqrt(n-1)`, so every
member then gives a strictly positive probability vector `p_i=(1+h_i+u_i)/n`.
The analytic optimization formula itself holds without (1.1), but a physical
claim should retain it. In particular, for `h=a(e_1-e_2)`, it suffices that
`0<a<1` and `delta sqrt(n-1)<1-a`.

An allowed static reversible Laplacian is

\[
 L=n\sum_{i<j}c_{ij}(e_i-e_j)(e_i-e_j)^T,
 \qquad c_{ij}\ge0,\qquad 2\sum_{i<j}c_{ij}=1.           \tag{1.2}
\]

The closed class in (1.2) permits zero rates and disconnected supports. Its
interior, denoted `K^+`, has every `c_ij>0`. Every closed-class point is a limit
of points of `K^+`, by mixing its conductances with the positive uniform design.
For any allowed `L`,

\[
 \operatorname{tr}_{\mathcal H} L=n.                     \tag{1.3}
\]

The robust error and its fixed-time optimum are

\[
 R_\delta(L,t)=\sup_{\|u\|_\pi\le\delta}
                       \|e^{-tL}(h+u)\|_\pi,
 \qquad \mathcal R_{h,\delta}(t)=\min_{L\in\overline{K}}
                                         R_\delta(L,t). \tag{1.4}
\]

The corresponding infimum over `K^+` equals the closed-class minimum, for each
fixed `t`, by continuity and density. Equality of infima does not imply that an
interior minimizer exists.

#### 2. Universal positive-matrix relaxation

Fix `t>0` and write

\[
 A=e^{-2tL}|_{\mathcal H},\quad D=e^{-2nt}.
\]

Then `0<A<=I`, `det A=D`, and

\[
 R_\delta(L,t)^2=F(A):=sup_{\|u\|\le\delta}(h+u)^TA(h+u).
\]

Here and in the proof of this section, orthonormal coordinates for the
weighted Hilbert space are used, so `||h||=H`. Relaxing the Markov sign
conditions gives the compact class

\[
 \mathfrak A_D=\{A=A^T:0<A\le I,\det A=D\}.             \tag{2.1}
\]

Compactness follows because every eigenvalue is between `D` and `1`.

##### Lemma 2.1. Exact axial reduction and uniqueness

Every minimizer of `F` on (2.1) has the form

\[
 A=xP_h+y(I-P_h),\qquad xy^{d-1}=D,\qquad 0<x\le y\le1. \tag{2.2}
\]

For `H,delta,t>0`, the minimizing pair `(x,y)` is unique and `x<y`.

**Proof.** Choose an orthonormal basis with first vector `h/H` and write

\[
 A=\begin{pmatrix}a&v^T\\v&C\end{pmatrix},\qquad
 b=\frac{\operatorname{tr}C}{d-1}.
\]

For each `s in [-delta,delta]`, average the quadratic forms at the
`2(d-1)` perturbations

\[
 u=s(h/H)\ \mathbin{\pm}\sqrt{\delta^2-s^2}\,e_j,
 \qquad j=2,\dots,d.
\]

The cross terms cancel. Therefore

\[
 F(A)\ge \max_{|s|\le\delta}
       \{a(H+s)^2+b(\delta^2-s^2)\}=F(\operatorname{diag}(a,bI)).
                                                               \tag{2.3}
\]

The Schur complement and scalar arithmetic-geometric mean inequality give

\[
 D=\det C\,(a-v^TC^{-1}v)
       \le a\det C\le ab^{d-1}.                         \tag{2.4}
\]

Equality throughout (2.4) holds exactly when `v=0` and `C=bI`.
Let `z=(D/(ab^{d-1}))^(1/d)<=1`. The matrix
`z diag(a,bI)` belongs to (2.1), since `a,b<=1`, and its objective is
`z F(diag(a,bI))`. If (2.4) is strict this is strictly smaller than `F(A)`.
Thus every minimizer must already be axial as in (2.2), except possibly for
the asserted ordering of its eigenvalues.

If `x>=y`, the maximum is `x(H+delta)^2`, since the objective in `s` is
convex and the positive endpoint is larger. But `x>=D^(1/d)`. The isotropic
choice gives `D^(1/d)(H+delta)^2`, and increasing the ratio `r=y/x` slightly
above one decreases the objective, as computed below. Hence no minimizer has
`x>=y` when `t>0`, `H>0`, and `d>1`. The one-variable calculation below proves
uniqueness. This proof is equivalently obtainable by orthogonal averaging and
strict concavity of `log det`, but does not require a continuous group integral.
`QED`

#### 3. Closed scalar solution

Put

\[
 r=y/x,\qquad 1\le r\le e^{2nt},\qquad
 x=e^{-2nt/d}r^{-(d-1)/d},\quad y=e^{-2nt/d}r^{1/d}.     \tag{3.1}
\]

For fixed `r`, maximizing over the preparation ball gives

\[
 F(A)=e^{-2nt/d}\phi_d(r),                              \tag{3.2}
\]

where

\[
 \phi_d(r)=
 \begin{cases}
 (H+\delta)^2r^{-(d-1)/d},&1\le r\le1+H/\delta,\\
 r^{1/d}\left(\delta^2+H^2/(r-1)\right),&r\ge1+H/\delta.
 \end{cases}                                         \tag{3.3}
\]

To verify (3.3), maximize
`x(H+s)^2+y(delta^2-s^2)` over `|s|<=delta`. Its unconstrained maximum is at
`s=H/(r-1)`. The positive endpoint is used precisely when this exceeds `delta`.

Define the positive root

\[
 z_*=\frac{(d-1)H^2+
       \sqrt{(d-1)^2H^4+4dH^2\delta^2}}{2\delta^2},
 \qquad r_*=1+z_*.                                   \tag{3.4}
\]

Equivalently, `delta^2 z_*^2=H^2((d-1)z_*+d)`. One has `z_*>H/delta`.
On the second branch,

\[
 \phi_d'(r)=\frac{r^{1/d-1}}{d(r-1)^2}
 \left\{\delta^2(r-1)^2-H^2[(d-1)r+1]\right\}.         \tag{3.5}
\]

The brace is a quadratic with exactly one positive root in `r-1`; at
`r-1=H/delta` it equals `-(d-1)H^2(1+H/delta)<0`.
Thus `phi_d` decreases strictly up to `r_*` and increases strictly afterward.
The unique optimal ratio is

\[
 r_t=\min\{r_*,e^{2nt}\}.                             \tag{3.6}
\]

Set

\[
 t_c=\frac{\log r_*}{2n},\quad
 s_t=\frac{\log r_t}{2t}=\min\{n,nt_c/t\},\quad
 g_t=\frac{n-s_t}{d},\quad \lambda_t=g_t+s_t.          \tag{3.7}
\]

The unique relaxed generator is

\[
 L_t^*=g_tP_{\mathcal H}+s_tP_h,                       \tag{3.8}
\]

where `P_H=I-11^T/n`. In particular,
`lambda_t+(d-1)g_t=n`. All such statements concern a different optimal static
generator for each chosen deadline `t`; no time-dependent control is introduced.

#### 4. Pair preparations: complete exact finite-time optimum

Suppose `h=a(e_1-e_2)` with `a!=0`. Then

\[
 P_h=\tfrac12(e_1-e_2)(e_1-e_2)^T.
\]

Every off-diagonal entry of (3.8) is nonpositive. The realizing conductances are

\[
 c_{ij}=g_t/n^2\quad\text{if }\{i,j\}\ne\{1,2\},
 \qquad c_{12}=g_t/n^2+s_t/(2n).                       \tag{4.1}
\]

Their stationary activity is one. Consequently the relaxed bound is the
**exact global minimum over every allowed complete-graph generator**, rather
than merely over the displayed two-parameter family.

Let `t_0=log(1+H/delta)/(2n)`. Then `0<t_0<t_c`, and the exact error is

\[
 \mathcal R_{h,\delta}(t)=
 \begin{cases}
 (H+\delta)e^{-nt},&0\le t\le t_0,\\
 \sqrt{\delta^2+H^2/(e^{2nt}-1)},&t_0\le t\le t_c,\\
 \sqrt{\delta^2+H^2/z_*}\,
                   e^{-n(t-t_c)/d},&t\ge t_c.
 \end{cases}                                         \tag{4.2}
\]

The pieces agree at both endpoints. Their different mechanisms are explicit:

- Before `t_0`, the worst preparation error is aligned with the nominal pair.
- Between `t_0` and `t_c`, the nominal pair is still the only kinetically active
  edge of the optimum, but the worst preparation is tilted into a frozen mode.
- After `t_c`, a positive fraction of the activity is used to contract every
  transverse direction; the optimal conductance vector is strictly positive.

For `0<t<=t_c`, the unique closed-class optimizer has `g_t=0`, hence is a
single isolated pair and cannot be attained in the strictly positive class
when `n>=3`. The infimum over that class still equals (4.2). For `t>t_c`, (4.1)
is strictly positive and is the unique actual minimizer. At `t=0` every design
has the same objective `H+delta`, so uniqueness is not claimed there.

#### 5. Arbitrary preparations: exact attainability threshold

For arbitrary nonzero mean-zero `h`, define its shape parameter

\[
 \kappa(h)=n\max_{i\ne j}\frac{(h_i h_j)_+}{\sum_kh_k^2}.
                                                               \tag{5.1}
\]

The off-diagonal signs of the unique relaxed optimizer are valid exactly when

\[
 s_t\kappa(h)\le g_t
 \quad\Longleftrightarrow\quad
 s_t[1+d\kappa(h)]\le n.                              \tag{5.2}
\]

Therefore:

1. If `kappa=0`, the universal formula (4.2) is exact for every deadline.
   A nonzero mean-zero vector has `kappa=0` exactly when it has one positive
   coordinate, one negative coordinate, and all others zero; mean-zero then
   forces equal magnitudes. Thus these are precisely pair preparations.
2. If `kappa>0`, the universal relaxed bound is exact for the closed Markov
   class **if and only if**

   \[
    t\ge t_{\rm real}(h,\delta):=[1+d\kappa(h)]t_c.      \tag{5.3}
   \]

   At equality, at least one conductance is zero. For larger `t`, all rates
   are positive and the optimum is attained uniquely in `K^+`.
3. If `0<t<t_real` and `kappa>0`, the true closed-class minimum is strictly
   greater than the relaxed value. Indeed the compact Markov class has a
   minimizer, while equality would force the unique relaxed optimizer, whose
   off-diagonal signs then violate (5.2). This is a strict statement, but is
   not an explicit uniform numerical gap estimate.

The general candidate conductances after (5.3) are

\[
 c_{ij}=\frac{g_t}{n^2}
             -\frac{s_t h_i h_j}{n\sum_k h_k^2}.       \tag{5.4}
\]

They give an exact, explicit, eventually valid global design for every fixed
physical preparation and every fixed positive preparation-ball radius.
No prescribed spectral gap is part of the optimization.

One also has the uniform shape bound

\[
 0\le\kappa(h)\le(n-2)/2.                             \tag{5.5}
\]

For a pair `i!=j` with `a=h_i`, `b=h_j`, and `ab>0`, the mean-zero constraint
and Cauchy-Schwarz imply

\[
 \sum_k h_k^2\ge a^2+b^2+(a+b)^2/(n-2)
                 \ge\frac{2n}{n-2}ab.
\]

This proves (5.5). Equality is possible when the two displayed coordinates are
equal and the remaining `n-2` coordinates are all equal with the opposite sign.
Thus the realization delay is at most
`[1+(n-1)(n-2)/2] t_c`, and this shape factor cannot be improved uniformly.

##### Boundary cases

- `delta=0`: the relaxed exact nominal error is `H exp(-nt)`, uniquely produced
  in the relaxation by `L=nP_h`. It is Markov-realizable exactly for pair
  preparations. For non-pair preparations the finite-time relaxed bound is
  strict. The positive-radius late-time theorem should not be extended to
  `delta=0` by silently taking a finite threshold.
- `h=0`, `delta>0`: the exact robust optimum is `delta exp(-nt/d)` and for
  `t>0` the unique optimizer is the uniform complete-mixing design
  `L=(n/d)P_H`. At `t=0` every design has the same error `delta`.
- `n=2`: the only activity-one generator has positive eigenvalue `2`; the
  exact error is `(H+delta) exp(-2t)`. The transverse formulas require `d>1`.
- Other graph supports or nonuniform equilibria are not covered by the exact
  determinant theorem. For nonuniform equilibrium, activity no longer fixes
  this trace. A trace upper bound alone does not prove realizability.

#### 6. Complementary general-graph speed certificate

This section treats arbitrary positive equilibrium `pi` and a fixed connected
undirected graph `G=(V,E)`. Let `h!=0`, `sum pi_i h_i=0`,
`H^2=sum pi_i h_i^2`, and

\[
 D_G=\max_{\{i,j\}\in E}|h_i-h_j|>0,\qquad
 \gamma_0=D_G^2/(2H^2).
\]

For every reversible generator with `2 sum c_e=1`,

\[
 \|e^{-tL}h\|_\pi\ge H e^{-\gamma_0 t}\qquad(t\ge0).  \tag{6.1}
\]

**Proof.** Spectral Jensen gives

\[
 \|e^{-tL}h\|_\pi^2/H^2
 \ge \exp[-2t\langle h,Lh\rangle_\pi/H^2],
\]

and `sum_e c_e(h_i-h_j)^2<=D_G^2/2`. For `t>0`, equality in (6.1)
holds if and only if `Lh=gamma_0 h` and positive conductances occur only on
maximal-gradient edges. This includes reducible closed-class generators;
strict convexity of the exponential rules out an extra zero-eigenvalue component.
`QED`

Orient every maximal-gradient edge from higher to lower `h`, so its drop is
`D_G`. Let `B` have `+1` at an oriented tail and `-1` at its head, and let
`b_i=pi_i h_i`. Then equality in (6.1) is feasible in the closed activity class
if and only if the finite directed flow problem

\[
 Bq=b,\qquad q_e\ge0                                 \tag{6.2}
\]

is feasible. Given a solution, set

\[
 c_e=\gamma_0q_e/D_G
\]

on maximal-gradient edges and zero elsewhere. Multiplying (6.2) by `h^T`
gives `D_G sum q_e=H^2`, so the activity is exactly one. The Laplacian equation
is `K_c h=gamma_0 diag(pi)h`, as required. Conversely take
`q_e=c_e D_G/gamma_0` from an equality design.

The flow condition is equivalently the following finite cut certificate:
for every vertex set `S` with no maximal-gradient edge directed out of `S`,

\[
 \sum_{i\in S}\pi_i h_i\le0.                         \tag{6.3}
\]

Necessity follows by summing divergences. For sufficiency, introduce a source
with arcs of capacity `b_i^+`, sink arcs of capacity `b_i^-`, and capacity
`M=sum b_i^+` on every directed maximal-gradient edge. A source-side set `S`
with no outgoing maximal-gradient edge has cut capacity `M-b(S)>=M` by (6.3).
A set with at least one such outgoing edge has capacity at least
`2M-b(S)>=M`. The max-flow/min-cut theorem supplies total flow `M` and hence
(6.2). This use of the classical flow theorem is not a new optimization method.

If (6.2) is feasible, the infimal arrival time over strictly positive original
graph rates is exactly

\[
 \inf_{L\in K^+}\inf\{t:\|e^{-tL}h\|_\pi\le\eta\}
       =\gamma_0^{-1}\log(H/\eta),\qquad0<\eta<H.       \tag{6.4}
\]

For the upper bound, approximate an equality design by strictly positive
ones and use any time slightly greater than the right-hand side. An exact
interior optimizer exists only if every graph edge has maximal gradient and
the eigenflow can be chosen strictly positive on all edges. If (6.2) fails,
compactness gives a strict error gap in (6.1) at every fixed positive time,
and a strict arrival-time gap in (6.4) at every fixed `0<eta<H`.

##### Complete graph classification

For a complete graph, write `a=max h_i>0` and `b=-min h_i>0`. Its
maximal-gradient edges are precisely the complete bipartite edges between
the `a` and `-b` levels; all intermediate vertices are isolated in that graph.
Thus (6.2) is feasible if and only if

\[
                  h_i\in\{a,0,-b\}\quad\text{for every }i.       \tag{6.5}
\]

Sufficiency uses `M=a pi(h=a)=b pi(h=-b)` and the product flow
`q_ij=(pi_i a)(pi_j b)/M`. Then

\[
 H^2=(a+b)M,\quad\gamma_0=(a+b)/(2M),\quad
 c_{ij}=\frac{\pi_i a\,\pi_j b}{2M^2}.                \tag{6.6}
\]

This is a full exact equality/infimum classification for the initial-gradient
speed certificate, not a purported solution of arbitrary-preparation design.
For uniform equilibrium and a pair preparation it yields `gamma_0=n`, agreeing
with the zero-uncertainty limit of Sections 2–4.

### Part II. Preparation accuracy and optimal arrival time

Section and theorem numbers in this part are local. The complete-graph finite-time
notation $n$, $d=n-1$, $h$, $H$, $\delta$, $z_*$, $t_0$, and $t_c$ is that of
Part I. Throughout, a design is static during an experiment. Choosing a different
design for a different accuracy or deadline does not introduce time-dependent
control.

#### 1. Exact inversion for a two-state contrast

For $h=a(e_1-e_2)$ on the complete uniform graph, define
\[
 E_0=\sqrt{\delta(H+\delta)},\qquad
 E_c=\sqrt{\delta^2+H^2/z_*}.
\]
The positive-root equation in Part I gives
$\delta<E_c<E_0<H+\delta$.

**Theorem II.1 (all-accuracy optimal arrival time).** For $\delta>0$ and $\eta>0$,
the infimum of the robust arrival time over all strictly positive complete-graph
rates of stationary activity one is
\[
 T_\delta(\eta)=
 \begin{cases}
 0,&\eta\ge H+\delta,\\
 n^{-1}\log((H+\delta)/\eta),&E_0\le\eta<H+\delta,\\
 (2n)^{-1}\log\!\left(1+\dfrac{H^2}{\eta^2-\delta^2}\right),
     &E_c\le\eta\le E_0,\\
 t_c+\dfrac dn\log(E_c/\eta),&0<\eta\le E_c.
 \end{cases}                                                    \tag{II.1}
\]
For $\delta=0$ and $0<\eta<H$, it is $n^{-1}\log(H/\eta)$.

**Proof.** The three branches of the exact fixed-time error in Part I are
continuous and strictly decreasing, with values $E_0$ and $E_c$ at $t_0$ and
$t_c$. Solve each branch for its crossing of $\eta$. The middle branch is used
only when $\eta>\delta$, so its denominator is strictly positive. To justify
using the closed rate class, if the closed optimum at $t$ equals $\eta$, the
closed optimum at any $s>t$ is strictly smaller; a sufficiently close
positive-rate design also has error below $\eta$ at $s$. The infimum of original
arrival times therefore equals this inverse even when no original design attains
the closed optimizer. The zero-radius formula follows in the same manner.
$\square$

#### 2. A sharp preparation-precision law

Let $\rho>0$, $\alpha\ge0$, and $\delta_\eta=\rho\eta^\alpha$. At $\alpha=0$
choose $\rho\sqrt{n-1}<\min_i(1+h_i)$; at $\alpha>0$ this physical condition
holds for all sufficiently small $\eta$.

**Theorem II.2 (exact precision coefficient).** For the two-state contrast,
\[
 \lim_{\eta\downarrow0}
 \frac{T_{\delta_\eta}(\eta)}{\log(1/\eta)}
 =\frac{1+(n-2)(1-\alpha)_+}{n}.                            \tag{II.2}
\]

**Proof.** For $\alpha=0$, use the last branch of (II.1), where $t_c$ and $E_c$
are fixed. For $0<\alpha<1$, the defining equation implies
\[
 z_*=(d-1)H^2/\delta_\eta^2+O(1),\qquad
 t_c=\frac\alpha n\log(1/\eta)+O(1),\qquad
 E_c=\delta_\eta\sqrt{d/(d-1)}(1+O(\delta_\eta^2)).
\]
Thus $\eta<E_c$ eventually. Substitution in (II.1) gives coefficient
$[\alpha+d(1-\alpha)]/n$.
For $\alpha=1$, $\eta/E_c$ has a finite positive limit. Both the middle and
last branches give $n^{-1}\log(1/\eta)+O(1)$, including their boundary.
For $\alpha>1$, $\eta>E_c$ eventually. If the middle branch applies, its
logarithm is $\log(1+H^2/[\eta^2(1-o(1))])$; if the first nonzero branch
applies, it is $\log((H+o(\eta))/\eta)$. Either gives coefficient $1/n$.
This also covers the change between these branches at $\alpha=2$ without
an additional limiting assumption. $\square$

The classical fastest-gap design is $L_{\rm mix}=\frac n{n-1}P$, whose robust
arrival time is
\[
 T_{\rm mix}(\eta)=\frac dn\log((H+\delta_\eta)/\eta).
\]
Its asymptotic time ratio to the optimized design is consequently
\[
 \frac{d}{1+(d-1)(1-\alpha)_+}.                             \tag{II.3}
\]
For any fixed $\alpha<1$ this ratio is bounded as dimension grows. Matching
preparation error to target error, or making it smaller, permits the full
factor $n-1$. At fixed nonzero preparation uncertainty the leading coefficient
returns to the ordinary fastest-gap coefficient. The comparison charges only
stationary jump activity; the cost of preparing the state is not included.

#### 3. A general graph certificate for shrinking preparation balls

Now fix any finite connected graph, any positive equilibrium $\pi$, and a
nonzero centered density $h$ with $h_i>-1$. In the Hilbert space
$V=L^2_0(\pi)$, the generator is
\[
 L=\operatorname{diag}(\pi)^{-1}B\operatorname{diag}(c)B^T,
 \qquad c_e\ge0,\qquad 2\sum_e c_e=1.
\]
Let $\mathcal C$ be this closed conductance class. Preparations are
$p_i(u)=\pi_i(1+h_i+u_i)$, where $u\in V$ and $\|u\|_\pi\le\delta_\eta$.
To make the entire ball physical, require for every $i$
\[
 \delta_\eta\sqrt{\frac{1-\pi_i}{\pi_i}}<1+h_i.             \tag{II.4}
\]
This is the exact coordinate-functional bound on $V$. For $\alpha>0$ it
holds eventually. At $\alpha=0$ it is an explicit restriction on $\rho$;
the uniform-equilibrium condition of Part I is insufficient here.

Write $g(L)$ for the least eigenvalue on $V$, and
\[
 \gamma_h(L)=\min\{\lambda:P_\lambda h\ne0\},
\]
including a zero eigenvalue if it is excited. For $0\le\alpha<1$, set
\[
 \Theta_h(\alpha)=\min_{L\in\mathcal C,\,g(L)>0}
       \max\!\left\{\frac1{\gamma_h(L)},\frac{1-\alpha}{g(L)}\right\}.
                                                               \tag{II.5}
\]

**Theorem II.3 (optimized shrinking-ball exponent).** The minimum in (II.5)
exists, and the infimum over all positive-support designs satisfies
\[
 \frac{T_{\rho\eta^\alpha}(\eta)}{\log(1/\eta)}
       \longrightarrow\Theta_h(\alpha).                      \tag{II.6}
\]
An exact compact certificate for $r=1/\Theta_h(\alpha)$ maximizes $r$ over
$L\in\mathcal C$ and orthogonal projectors $Q$ on $V$ subject to
\[
 Q^2=Q=Q^*,\quad Qh=h,\quad QL=LQ,\quad
 L-rQ-(1-\alpha)r(I_V-Q)\succeq0.                            \tag{II.7}
\]

**Proof.** For a fixed $L$, choosing the spectral projector onto eigenvalues
at least $r$ proves equivalence of (II.7) to
$\gamma_h(L)\ge r$ and $g(L)\ge(1-\alpha)r$. Conversely, commutation in
(II.7) makes both subspaces invariant, and the asserted spectral inequalities
follow. A positive-support chain gives a feasible positive $r$. The class of
orthogonal projectors is compact, as is the conductance simplex; activity bounds
the operator norm and hence $r$. Thus the maximum exists, and its gap is
positive because $\alpha<1$.

For every $L$ and $t$,
\[
 \max\{\|e^{-tL}h\|_\pi,\delta_\eta e^{-tg(L)}\}
 \le R_{\delta_\eta}(L,t)
 \le\|e^{-tL}h\|_\pi+\delta_\eta e^{-tg(L)}.                 \tag{II.8}
\]
The second lower bound follows by taking opposite perturbations along a
normalized slow eigenvector: one of the two norms is at least the perturbation's
image norm. For an optimal certificate and
$t=(\Theta_h(\alpha)+\epsilon)\log(1/\eta)$, both terms on the right are
$o(\eta)$. Zero allowed edges can be repaired by mixing with a fixed positive
conductance vector with weight $\eta^K$, $K>2$. Duhamel's formula and contraction
bound the semigroup perturbation by $Ct\eta^K=o(\eta)$. This proves the upper
bound in the original positive-support class.

For the lower bound, consider any feasible near-optimal sequence with
$L_k\to L$ and $t_k/\log(1/\eta_k)\to s<\infty$. The lower bound in (II.8)
gives $sg(L)\ge1-\alpha$. If $\lambda$ is any excited eigenvalue of the limit,
its isolated small spectral cluster has a projection of $h$ bounded away from
zero for all large $k$. Its residual has norm at least
$c\exp[-t_k(\lambda+\epsilon)]$. Therefore $s\lambda\ge1$ after taking the
limits. In particular $s\gamma_h(L)\ge1$, so $s\ge\Theta_h(\alpha)$.
This argument accounts for rates and modal amplitudes depending on the
precision. $\square$

For rational fixed $\pi,h,\alpha$, (II.7) is a finite polynomial feasibility
condition in weighted coordinates; positive semidefiniteness may be expressed
by principal minors. It is generally nonconvex and carries no polynomial-time
claim. At $\alpha=0$, (II.5) is exactly $1/g_*$, the established fastest-gap
problem. At $\alpha=1$ the positive-gap compactness argument changes; no general
graph endpoint statement is inferred by multiplying an inverse zero gap by zero.
The explicit complete-graph theorem and the natural three-state family in Part
III treat their endpoints separately.

#### 4. An exact shape boundary for the universal leading coefficient

Return to the complete uniform graph, and retain the shape parameter of Part I,
\[
 \kappa(h)=\frac{n\max_{i\ne j}(h_ih_j)_+}{\sum_i h_i^2},
 \qquad\alpha_h=\frac1{1+\kappa(h)}.
\]

**Theorem II.4 (necessary and sufficient leading-rate realization).** For every
$0\le\alpha<1$,
\[
 \Theta_h(\alpha)\ge\frac{d-(d-1)\alpha}{n},                 \tag{II.9}
\]
and equality holds if and only if $\alpha\le\alpha_h$. Above $\alpha_h$ the
gap is strictly positive for the fixed $h$ and $\alpha$. Also
\[
 0\le\kappa(h)\le(n-2)/2,\qquad 2/n\le\alpha_h\le1.         \tag{II.10}
\]

**Proof.** At an optimal certificate (II.7), let $k=\operatorname{rank}Q\ge1$.
The fixed trace gives
\[
 n\ge r[k+(d-k)(1-\alpha)]
      \ge r[1+(d-1)(1-\alpha)].
\]
For $\alpha>0$, equality forces $k=1$ and equality in the positive semidefinite
trace bound. Thus necessarily
\[
 L=rP_h+(1-\alpha)r(P-P_h).
\]
Its off-diagonal entries have the required sign if and only if
\[
 \frac{1-\alpha}{n}\ge
        \frac{\alpha h_i h_j}{\sum_k h_k^2}\quad(i\ne j),
\]
which is exactly $\alpha\le\alpha_h$. This condition is also sufficient:
the displayed matrix has the correct trace, positive gap for $\alpha<1$, and
the required invariant directions. Any zero edge is approximated by mixing
with the reset chain, preserving the eigenvectors. For $\alpha=0$ the reset
chain achieves (II.9) for every $h$. When the sign condition fails, compact
attainment of (II.7) excludes a sequence attaining equality, proving strictness.
The sharp bound on $\kappa$ was proved in Part I by Cauchy--Schwarz on the
remaining $n-2$ coordinates. $\square$

The finite-time realization threshold in Part I and (II.9) are complementary.
The former determines exactly when a known positive-matrix optimum is a valid
Markov semigroup at a specified time. The latter identifies exactly which
shrinking preparation accuracies permit the trace-bound exponent. Neither
asserts an explicit solution for a general preparation before its finite-time
realization threshold, nor for every sparse graph.

### Part III. Visible rates and natural Gibbs uncertainty

Numbers in this part are local. All preparations, equilibria, and graphs are fixed before the precision limit unless a family is explicitly stated.

#### 1. Compact activity class and the visible spectral rate

Fix a connected simple graph G = (V,E), n >= 2, and pi_i > 0 with sum pi_i = 1.
Write D = diag(pi). For edge conductances c define

\[
 K_c=B\operatorname{diag}(c)B^T,\qquad L_c=D^{-1}K_c,
 \qquad \mathcal A(L_c)=2\sum_{e\in E}c_e.
\]

B is any oriented incidence matrix. The sign convention is that L is the
nonnegative, self-adjoint operator in L2(pi). Let

\[
 C^\circ=\{c_e>0:2\sum c_e=1\},\qquad
 C=\{c_e\ge0:2\sum c_e=1\}.
\]

The latter is the compact closure of the former. For h = p/pi - 1 != 0 let
H = ||h||_pi and define

\[
 E(t)=\inf_{c\in C^\circ}\|e^{-tL_c}h\|_\pi,
 \qquad
 T(\eta)=\inf_{c\in C^\circ}\inf\{t:\|e^{-tL_c}h\|_\pi\le\eta\}.
\]

For every c in C, including disconnected c, let

\[
 \gamma(c,h)=\min\{\lambda\in\operatorname{spec}(L_c):P_{\lambda,c}h\ne0\}.
\]

Zero is included: gamma = 0 if h has a nonzero component in the kernel.
Let

\[
 \Gamma(G,\pi,h)=\max_{c\in C}\gamma(c,h).
 \tag{1.1}
\]

##### Theorem 1 (all-generator high-precision coefficient)

The maximum in (1.1) exists, 0 < Gamma < infinity, and

\[
 \boxed{\lim_{t\to\infty}-\frac1t\log E(t)=\Gamma,\qquad
 \lim_{\eta\downarrow0}\frac{T(\eta)}{\log(1/\eta)}=\frac1\Gamma.}
 \tag{1.2}
\]

The optimization in (1.2) allows a different strictly positive-support
generator at every precision. The optimizer in (1.1) may be disconnected;
this does not assert attainment in the original class.

**Proof.** Conjugate by D^(1/2) to work with real symmetric matrices.
Continuity of the exponential and density of C^circ give, for every finite t,

\[
 E(t)=\min_{c\in C}\|e^{-tL_c}h\|_\pi.
 \tag{1.3}
\]

Every eigenvalue is bounded by

\[
 M=\frac12\max_{\{i,j\}\in E}(\pi_i^{-1}+\pi_j^{-1}),
\]

because trace L_c = sum_e c_e(pi_i^(-1)+pi_j^(-1)) <= M and L_c is
nonnegative. Thus H exp(-Mt) <= E(t). Any fixed c in C^circ supplies a
strictly positive gap and an exponentially decreasing upper bound.

The function gamma(c,h) is upper semicontinuous. Indeed, if c_k -> c, choose
an isolated eigenvalue cluster of L_c at gamma(c,h). Its projection of h is
nonzero. The cluster projections for L_(c_k) converge to that projection,
so at least one eigenvalue visible from h lies arbitrarily close to
gamma(c,h). Hence limsup gamma(c_k,h) <= gamma(c,h). Compactness gives a
maximizer c_star. The preceding positive-gap example gives Gamma > 0.

At c_star all visible eigenvalues are at least Gamma, so

\[
 E(t)\le H e^{-\Gamma t}.                                      \tag{1.4}
\]

For the reverse exponential inequality, take any sequence t_k -> infinity
and finite-time minimizers c_k in (1.3). After passing to a subsequence,
c_k -> c_bar. Let lambda = gamma(c_bar,h) <= Gamma, and let a > 0 be the
norm of the projection of h on the lambda eigenspace. For every sufficiently
small epsilon > 0, its isolated neighboring spectral cluster has projection
norm at least a/2 for large k, and eigenvalues at most lambda + epsilon.
Consequently

\[
 E(t_k)\ge(a/2)e^{-(\lambda+\varepsilon)t_k}
          \ge(a/2)e^{-(\Gamma+\varepsilon)t_k}.
\]

This proves the first limit, including generators that vary with t.

For completeness, E is continuous by uniform continuity on compact
time-conductance rectangles, strictly decreasing, starts at H, and tends
to zero. At any positive time its minimizing generator has a nonzero
positive-rate spectral component: a kernel-only residual would still equal
H, whereas any connected design gives a smaller norm. Evolving that same
minimizer for an additional positive time strictly reduces its norm. This
proves strict decrease. The inverse of E is T as an infimum: if E(t)=eta,
every s>t has E(s)<eta and a sufficiently close positive-support
approximation attains error below eta at s; no time below t is feasible.
Inverting the first limit yields the second. QED.

##### Warning about an unjustified strengthening

The theorem claims a leading coefficient, not automatically
T(eta) = Gamma^(-1) log(1/eta) + O(1) for an arbitrary singleton h.
An optimizing sequence can make modal amplitudes vanish with precision.
A uniform lower prefactor at the exact Gamma has not been proved here.
The natural full-span and monotone-path results below *do* supply uniform
prefactors and hence O(1) remainders.

##### Corollary 1.1 (error measures)

For total variation the coefficient in (1.2) remains 1/Gamma, since

\[
 \tfrac12\sqrt{\pi_{\min}}\|x\|_\pi
 \le\tfrac12\sum_i\pi_i|x_i|\le\tfrac12\|x\|_\pi.
\]

For a twice differentiable f-divergence with the uniformly positive and
finite curvature hypothesis of the previous manuscript, the coefficient is
1/(2 Gamma): the divergence is bounded above and below by positive constants
times ||x||_pi^2. These are metric-dependent coefficients for an error
tolerance eta; one must not confuse a norm tolerance with its square.

#### 2. A finite algebraic characterization

Let

\[
 V_c=[h,L_ch,\ldots,L_c^{n-2}h].
\]

All columns lie in the (n-1)-dimensional mean-zero space. By Cayley-Hamilton,
their span is the entire cyclic invariant space generated by h.

##### Proposition 2 (finite exact visible-rate certificate)

For every r >= 0,

\[
 \gamma(c,h)\ge r
 \quad\Longleftrightarrow\quad
 V_c^T D(L_c-rI)V_c\succeq0.                                  \tag{2.1}
\]

**Proof.** The matrix inequality is exactly positivity of L_c-rI on the
cyclic space. The eigenvalues of L_c restricted to that space are precisely
the eigenvalues with nonzero h projection, including zero when visible.
QED.

Therefore Gamma is the largest r for which c >= 0, 2 sum c = 1, and (2.1)
are jointly feasible. For rational/algebraic pi and h this is a compact
semialgebraic optimization, with a finite family of polynomial principal-minor
inequalities. The exact optimum is algebraic. The dependence of V_c on c
makes the program nonconvex. This statement is an exact finite description,
not a favorable complexity estimate.

#### 3. Complete three-state graph: an explicit all-generator answer

Take G = K3 and define

\[
 H^2=\sum_i\pi_i h_i^2,\quad
 M_h=\max_{i<j}h_ih_j,\quad
 S=1-\sum_i\pi_i^2,\quad
 B_h=\sum_i\pi_i^2h_i^2=\sum_i(p_i-\pi_i)^2.
\]

Weighted mean zero implies M_h >= 0; M_h = 0 precisely when one coordinate
of h vanishes. Put a = B_h/H^2 and b = S-a. Both a and b are positive:
they are the positive diagonal weights of the two orthogonal rank-one
projections on the centered two-dimensional space, in the activity trace.

##### Theorem 3 (three-state activity optimum)

\[
 \boxed{\Gamma(K_3,\pi,h)=\frac{H^2+M_h}{B_h+S M_h}.}          \tag{3.1}
\]

When M_h > 0 the maximizing limiting generator is connected with one
missing edge. When M_h = 0 it consists of the edge joining the two nonzero
coordinates of h and one isolated balanced state. Strict positivity on all
three edges gives the same infimum coefficient by Theorem 1.

**Proof.** Write Pi f = <f,1>_pi 1 and R = I-Pi. For any connected complete
graph generator with gap g, L >= gR on the weighted Hilbert space. Since

\[
 \mathcal A(L)=\operatorname{tr}(D\widetilde L),\qquad
 \widetilde L=D^{1/2}LD^{-1/2},
\]

and the trace against a positive D preserves positivity,
1 >= g trace(D R_tilde) = g S. Equality is attained by L = R/S, whose
off-diagonal rates are pi_j/S. Thus the classical activity-budget
fastest-mixing gap on the complete graph is

\[
 g_*=1/S.                                                     \tag{3.2}
\]

If h excites the gap, its visible rate is at most 1/S. If its visible rate
gamma is strictly greater than the gap, the centered space being
two-dimensional forces h to be the fast eigenvector. Hence

\[
 L=gR+(\gamma-g)P_h,
 \qquad P_h f=h\langle h,f\rangle_\pi/H^2,
\]

and, writing r = gamma/g >= 1, its off-diagonal rates are

\[
 Q_{ij}=g\pi_j\left[1-(r-1)h_ih_j/H^2\right].                \tag{3.3}
\]

For M_h>0 the Markov condition is exactly

\[
 r\le R_{\max}:=1+H^2/M_h;
\]

for M_h=0 there is no finite upper bound. Its activity is

\[
 1=a\gamma+bg=g(ar+b),\qquad
 \gamma=\frac r{ar+b}.                                       \tag{3.4}
\]

This is strictly increasing in r. Maximizing at R_max, or taking r to
infinity, gives (3.1). Since r>1 is feasible and b>0, the maximum is
strictly above 1/S, so the gap-visible class does not improve it.

Disconnected three-state limits either leave a visible kernel (rate zero)
or have h supported on the single nontrivial edge, which requires the
isolated coordinate h_i=0 and is exactly the M_h=0 case. This covers the
whole compact closure. QED.

The old manuscript already proved the three-state *ratio* bound R_max.
The new operation here is its complete activity-budget optimization and
its rigorous relation to eta-dependent optimal arrival times. This is an
increment from the preserved baseline, not an unrelated new ratio theorem.

#### 4. Common preparations: what a full span forces

Let U be a compact set of preparations and H_U = sup_(p in U)||h_p||_pi.
Assume span{h_p:p in U} is the entire mean-zero space. Define

\[
 \sigma_U=\min_{\substack{v\perp1\\\|v\|_\pi=1}}
              \sup_{p\in U}|\langle v,h_p\rangle_\pi|>0.
\]

Strict positivity follows from compactness of the unit sphere and the
spanning assumption. Let g_star = max_(c in C) g(c), where g(c) is the
smallest eigenvalue on the *whole* mean-zero space and is zero when the
support is disconnected.

##### Theorem 4 (uniform all-time sandwich)

For all t >= 0,

\[
 \boxed{\sigma_U e^{-g_*t}\le
 \inf_{c\in C^\circ}\sup_{p\in U}\|e^{-tL_c}h_p\|_\pi
 \le H_Ue^{-g_*t}.}                                         \tag{4.1}
\]

In particular the common optimal norm arrival time satisfies

\[
 T_U(\eta)=g_*^{-1}\log(1/\eta)+O(1).                        \tag{4.2}
\]

**Proof.** For each c choose a unit eigenvector v for g(c). There is a p
whose projection has magnitude at least sigma_U. Its residual norm is at
least sigma_U exp(-g(c)t) >= sigma_U exp(-g_star t). For the upper bound,
use a maximizing c for the continuous gap function on C and approximate
it by strictly positive conductances at the chosen finite time. The gap
maximum is positive because G is connected. The upper spectral contraction
bound is uniform over U. Invert the two exponential bounds. QED.

#### 5. Natural Gibbs intervals and a quantitative local span

Fix energies E_i, bath beta_b, and

\[
 p_{\beta,i}=e^{-\beta E_i}/Z(\beta),\qquad
 \pi=p_{\beta_b},\qquad h_\beta=p_\beta/\pi-1.
\]

##### Lemma 5.1 (exponential-polynomial zeros)

A nonzero sum of m exponentials with distinct real exponents has at most
m-1 real zeros counted with multiplicity.

**Proof.** Induct on m. Multiply by the exponential which cancels the first
exponent. Its derivative has at most m-1 exponential terms and therefore
at most m-2 zeros by induction. If the original function has k zeros counted
with multiplicity, Rolle's theorem applied between distinct zeros, together
with the reduction of each repeated zero's multiplicity by one under
differentiation, supplies at least k-1 derivative zeros. Thus k<=m-1.
If that derivative is identically zero, the original transformed function
is a nonzero constant and has no zeros. QED.

##### Theorem 5 (fixed Gibbs uncertainty removes all hidden energy directions)

If the n energies are distinct and I is any compact inverse-temperature
interval of positive length, the set {h_beta: beta in I} spans the whole
mean-zero space. Therefore its common optimized arrival time obeys (4.2),
for every fixed graph and every positive Gibbs bath.

**Proof.** If v has weighted mean zero and is orthogonal to every h_beta,
then

\[
 F_v(\beta)=\sum_i v_i e^{-\beta E_i}=0\quad(\beta\in I),
\]

because <v,h_beta>_pi = F_v(beta)/Z(beta). Lemma 5.1 implies v=0.
In fact n-1 distinct temperatures in I, all different from beta_b, already
suffice: those give n-1 roots of F_v, and the mean-zero condition gives
the additional root beta_b. This again forces F_v=0. QED.

**Degenerate energies.** With m distinct energy levels, the exact span has
dimension m-1 and consists of mean-zero functions constant within each
energy level. Its orthogonal complement consists of fluctuations whose
pi-weighted sum within *each* level is zero. Such within-level directions
can remain hidden from an entire Gibbs interval. Consequently distinctness
cannot simply be dropped from the full-span conclusion.

##### Lemma 5.2 (local derivative basis and smallest projection scale)

Assume distinct energies and beta_0 != beta_b. Set d=n-1 and

\[
 b_k=\frac1{k!}\frac{d^k}{d\beta^k}h_\beta\big|_{\beta=\beta_0},
 \qquad k=0,\ldots,d-1.
\]

These d vectors form a basis of the centered space. For sufficiently small
delta>0, uniformly over every linear operator T on that space,

\[
 c\max_{0\le k\le d-1}\delta^k\|Tb_k\|_\pi
 \le \sup_{|u|\le\delta}\|T h_{\beta_0+u}\|_\pi
 \le C\max_{0\le k\le d-1}\delta^k\|Tb_k\|_\pi.             \tag{5.1}
\]

Constants depend on the fixed energies, beta_0 and beta_b, not on T or
delta. In particular the sigma of the shrinking interval satisfies

\[
 \sigma_{[\beta_0-\delta,\beta_0+\delta]}
                \asymp\delta^{n-2}.                         \tag{5.2}
\]

**Proof of the basis statement.** If v is orthogonal to b_0,...,b_(d-1),
then F_v/Z has a zero of multiplicity at least d at beta_0. Since Z never
vanishes, so does F_v. Mean zero supplies its additional, distinct zero
at beta_b. This is at least n zeros for n distinct exponentials, impossible
unless v=0. Hence the basis is invertible.

**Proof of (5.1).** Express h_(beta_0+u) in the fixed b_k basis. Taylor's
formula in this basis gives coefficient functions

\[
 a_k(u)=u^k+O(u^d),\qquad 0\le k<d.
\]

Thus |a_k(u)|<=C delta^k for |u|<=delta, proving the upper estimate.
Choose d distinct fixed x_j in [-1,1]. The matrix with entries
a_k(delta x_j)/delta^k tends to the invertible Vandermonde matrix x_j^k.
Its inverses are uniformly bounded for small delta. Each vector
delta^k T b_k is consequently a uniformly bounded linear combination of
T h_(beta_0+delta x_j). This proves the lower estimate, for arbitrary T.

For (5.2), apply (5.1) to the functional T x = <v,x>. The invertible basis
gives max_k |<v,b_k>| >= c_0 for every unit v. For delta<=1 the lower
bound is c delta^(d-1). Choose a unit v orthogonal to b_0,...,b_(d-2)
to get the matching upper bound. QED.

At beta_0=beta_b, h_(beta_0)=0 instead; h'_beta,...,h_beta^(n-1) form the
basis and the smallest projection scale is delta^(n-1). This equilibrium-
centered case has a different initial-error scale and is not silently
included in the nonstationary-center theorem below.

#### 6. Complete three-state Gibbs uncertainty: exact precision phase law

Take K3, three distinct energies, beta_0 != beta_b, and choose a fixed
rho>0 small enough that [beta_0-rho,beta_0+rho] is a permitted compact
temperature interval. For alpha>=0 set

\[
 \delta_\eta=\rho\eta^\alpha,\qquad
 U_\eta=\{p_\beta:|\beta-\beta_0|\le\delta_\eta\}.
\]

The same static generator must serve every preparation in U_eta. The
activity is exactly one and all three edges are strictly positive, but the
generator can depend on eta. Let T_alpha(eta) be its optimal common norm
arrival time. Define H, M_h, S, B_h, a and b from h=h_(beta_0) as in Section 3,
and R_max = 1+H^2/M_h, with 1/R_max = 0 if M_h=0.

##### Theorem 6 (Markov-constrained natural-uncertainty phase law)

\[
 \boxed{\lim_{\eta\downarrow0}\frac{T_\alpha(\eta)}{\log(1/\eta)}
 =s(\alpha):=a+b\max\{(1-\alpha)_+,R_{\max}^{-1}\}.}        \tag{6.1}
\]

For alpha=0 this is S=1/g_star. For sufficiently accurate preparation it
is a+b/R_max=1/Gamma. The crossover exponent is

\[
 \alpha_c=1-R_{\max}^{-1}
 =\frac{H^2}{H^2+M_h},                                       \tag{6.2}
\]

including alpha_c=1 at a balanced coordinate.

**Uniform error equivalence.** For alpha>0 and small eta, Lemma 5.2 with
d=2 implies

\[
 \sup_{p\in U_\eta}\|T h_p\|_\pi
 \asymp\max\{\|Th\|_\pi,\delta_\eta\|T\|_{\pi\to\pi}\}.
 \tag{6.3}
\]

To check the operator-norm formulation, b_0=h and b_1=h'_beta form a
basis. Therefore ||T||<=C(||Th||+||Tb_1||); multiplying by delta<=1
and combining with (5.1) proves one direction. The reverse direction
follows from ||Tb_1||<=||T||||b_1|| and bounded ||h||. Constants are
independent of T, including highly ill-conditioned semigroups.

**Lower bound for 0<alpha<1.** Put q=1-alpha>0. Suppose a sequence of
positive-support designs reaches the target at t_eta with
t_eta/log(1/eta) -> s < infinity. Let c_eta -> c after taking a subsequence.
By (6.3),

\[
 e^{-g(c_\eta)t_\eta}\le C\eta^q,
 \qquad \|e^{-t_\eta L_{c_\eta}}h\|_\pi\le C\eta.
\]

Thus g(c)s>=q, so the limiting graph is connected. The isolated spectral-
cluster argument in Theorem 1 gives gamma(c,h)s>=1. If gamma=g then
s>=1/g>=S, which is no better than (6.1). Otherwise h is the fast
eigenvector and c has the form (3.3)-(3.4), with r in (1,R_max]. Therefore

\[
 s\ge\max\{1/\gamma,q/g\}
       =(ar+b)\max\{1/r,q\}.                                \tag{6.4}
\]

On 1<=r<=1/q this equals a+b/r and decreases; on r>=1/q it equals
q(ar+b) and increases. Its minimum over the Markov-feasible interval is
a+b max(q,1/R_max), proving the desired lower bound. All eta-dependent
modal cancellations have been accounted for by the compact-cluster step.

**Upper bound for 0<alpha<1.** Select
r=min(R_max,1/q), put g=1/(ar+b), gamma=r/(ar+b), and use the
Markov family (3.3). If r=R_max eliminates one edge, first replace r by
slightly smaller fixed positive-support values and pass to the limit.
For every epsilon>0, at t=(s(alpha)+epsilon)log(1/eta), both
||h||exp(-gamma t) and delta_eta exp(-g t) are o(eta). Equation (6.3)
then gives feasibility. Taking epsilon down to zero gives the upper bound.

**alpha=0.** The interval is fixed and nontrivial, so Theorems 4-5 give
coefficient 1/g_star=S, exactly (6.1).

**alpha>=1: lower bound.** The center preparation belongs to every U_eta,
so Theorems 1 and 3 force s>=1/Gamma.

**alpha>1: upper bound.** The perturbation norm is O(delta_eta)=o(eta),
uniformly over the interval. Choose positive-support center-eigenvector
designs with gamma approaching Gamma. They reach center error o(eta) at
t=(1/Gamma+epsilon)log(1/eta), and contraction controls the remainder.

**alpha=1: upper bound, including the disconnected optimum.** When
M_h>0 the optimizing limiting generator has positive gap. Positive-support
approximations with gamma arbitrarily close to Gamma and a fixed positive
gap make the uncertainty term o(eta). When M_h=0, set

\[
 \ell_\eta=\log(1/\eta),\qquad
 g_\eta=\ell_\eta^{-1/2},\qquad
 \gamma_\eta=(1-bg_\eta)/a.
\]

For sufficiently small eta, gamma_eta>g_eta>0 and (3.3) gives strictly
positive rates: same-sign nonzero h products do not occur in this case.
The center h remains an *exact* fast eigenvector. At
t=(a+epsilon)ell_eta its error is o(eta), while
delta_eta exp(-g_eta t)=rho eta exp(-(a+epsilon)sqrt(ell_eta))=o(eta).
This proves the critical endpoint without a false disconnected
finite-precision substitution. QED.

**Important limitation.** The alpha=1 construction relies on a feasible
family that preserves h as an exact eigenvector while reconnecting the
graph. An arbitrary graph need not admit such a family. A naive formula
using zero times an inverse zero gap can miss the competition between
center leakage and uncertainty at exactly delta=eta. No arbitrary-graph
alpha=1 theorem is asserted in this note.

##### 6.1 A uniform individual-rate cap: exact clipping of the phase law


We now additionally impose Q_ij <= K for
every i != j. Assume

\[
 K\ge \max_j\pi_j/S,
\]

so the reset generator R/S is feasible. The capped conductance set is a
compact polytope; mixing any of its points with reset preserves the cap
and gives strictly positive rates. Thus the compact-closure argument of
Theorem 1 remains valid for the capped class.

Write s=gamma-g>=0 for the fast/slow spectral separation, and retain
a=B_h/H^2, b=S-a. The budget and the directed rates are

\[
 g=(1-as)/S,\qquad
 \gamma=1/S+(1-a/S)s,
\]

\[
 Q_{ij}=\pi_j\left[1/S-sD_{ij}\right],\qquad
 D_{ij}=a/S+h_ih_j/H^2.
\]

Nonnegativity of all rates, including a possible zero-gap endpoint, is
equivalent to

\[
 0\le s\le s_{\rm sign}:=\frac1{a+S M_h/H^2}.
\]

If D_ij>=0, its rate only decreases from the feasible reset rate, so the
upper cap gives no further restriction. If D_ij<0, the cap is exactly

\[
 s\le s_{ij,K}:=
 \frac{K/\pi_j-1/S}{-D_{ij}}.
\]

Let s_max be the minimum of s_sign and these latter bounds, with the
minimum over an empty set omitted. Every bound is nonnegative. Then

\[
 \boxed{\Gamma_K=1/S+(1-a/S)s_{\max}.}                      \tag{6.5}
\]

**Proof of global optimality.** Any design whose initial state sees its
gap has visible rate <=1/S, which is attained by feasible reset. Every
strictly larger visible rate forces h to be the fast eigenvector, by the
same complete three-state classification used in Theorem 3. All such
designs are parametrized by s and the preceding interval lists every
positivity and cap constraint. Gamma(s) is strictly increasing because
a<S. Thus its largest feasible endpoint is the all-class optimum. The
disconnected endpoint, if feasible, is treated by the same balanced-state
classification. Positive-support approximation is obtained by mixing
with reset, and it preserves the eigendirection h. QED.

For the same natural shrinking Gibbs intervals as in Theorem 6, let
T_(alpha,K) be the capped optimal common arrival time. Then

\[
 \boxed{\lim_{\eta\downarrow0}
 \frac{T_{\alpha,K}(\eta)}{\log(1/\eta)}
 =\max\{a+b(1-\alpha)_+,\,1/\Gamma_K\}.}                   \tag{6.6}
\]

Indeed, the ratio r=gamma/g increases with s. Replace R_max in the
one-variable optimization (6.4) by the capped endpoint ratio R_K; then
1/Gamma_K=a+b/R_K. All lower bounds still hold. Reset mixing preserves
both the cap and exact central eigendirection, so all upper constructions
continue to work. If a zero-gap endpoint is present, the alpha=1 choice
g_eta=(log(1/eta))^(-1/2) is on the segment strictly below that endpoint
for small eta and still respects the cap. This verifies the critical
boundary rather than treating a fixed disconnected chain as feasible.

Finally, every real eigenvalue of a three-state generator with Q_ij<=K
is at most 3K. For a real nonconstant eigenvector f, choose its maximum
at i and minimum at j. Then

\[
 \lambda(f_i-f_j)=(Lf)_i-(Lf)_j
 \le K\sum_k(f_i-f_k)+K\sum_k(f_k-f_j)
 =3K(f_i-f_j).
\]

Consequently Gamma_K<=3K. Fixed K precludes the unbounded rare-state
rate in Section 7. Formula (6.5), rather than an uncapped limiting
construction, supplies the exact surviving advantage under this cap.

#### 7. An exact positive-temperature Gibbs example and an unbounded family

Use the preserved example

\[
 E=(0,\log(20/17),\log4),\quad \beta_0=1,\quad\beta_b=2,
\]

\[
 p=(340,289,85)/714,\quad \pi=(400,289,25)/714,
 \quad h=(-3/20,0,12/5).
\]

Exact arithmetic gives

\[
 H^2=3/14,\quad B_h=200/14161,\quad
 S=6325/12138,\quad
 a=400/6069,\quad b=325/714.
\]

The exact activity coefficients satisfy a+b=S. The central quantities,
calculated using exact rational arithmetic, are

\[
 \Gamma=6069/400,\qquad
 g_*=12138/6325,\qquad
 \Gamma/g_*=253/32=7.90625.                                  \tag{7.1}
\]

At exact central preparation the coefficient is a. For every fixed
nonzero temperature interval it is S. For delta=rho eta^alpha it is

\[
 s(\alpha)=a+b(1-\alpha)_+,
\]

because M_h=0. Squared-error or curved-divergence tolerances require the
corresponding factor-of-two change and a consistent reparameterization of
the uncertainty exponent; (6.1) itself is stated for a norm tolerance.

For an unbounded natural family, take 0<z<1 and

\[
 w=\frac{1+z^2}{1+z},\qquad
 E=(0,-\log w,-\log z),\qquad\beta_0=1,\quad\beta_b=2.
\]

Here 0<z<w<1, so all energies are distinct. The equality

\[
 1+w^2+z^2=w(1+w+z)
\]

implies that the middle-state probability agrees at beta=1 and beta=2.
Thus h has exactly one zero coordinate. Theorem 3 gives

\[
 \Gamma=\frac12(\pi_1^{-1}+\pi_3^{-1})
 =\frac{1+w^2+z^2}{2}(1+z^{-2}).                            \tag{7.2}
\]

As z decreases to zero, pi tends to (1/2,1/2,0), S tends to 1/2, and

\[
 \Gamma\sim z^{-2},\qquad g_*\to2,\qquad
 \Gamma/g_*\sim(2z^2)^{-1}\to\infty.                         \tag{7.3}
\]

Each fixed z has strictly positive probabilities and finite, positive
temperatures. The eta -> 0 limit is taken for fixed z; (7.3) is a
subsequent parameter limit, not a uniform joint-limit claim. This gain
uses the low stationary cost of a very large exit rate from a rare state.
It must not be advertised as persisting under an independent bound on
every individual rate or on control energy.

#### 8. Energy-ordered paths: a no-hidden-mode comparison

This section is an application of classical birth-and-death monotonicity
and spectral-gap design. It is included to identify the topology boundary
of the Gibbs example, not as a new monotonicity or fastest-path theorem.

Let G be the path 1--2--...--n. Assume h is strictly increasing and has
pi mean zero; the decreasing case follows by replacing h by -h. Write

\[
 m_i=\sum_{j\le i}\pi_j,\qquad
 d_i=-\sum_{j\le i}\pi_jh_j>0,\qquad
 b_h=\min_{1\le i<n}\frac{d_i}{\sqrt{m_i(1-m_i)}}>0.
\]

##### Lemma 8.1 (uniform visible gap on a path)

Every positive-conductance path generator has a normalized, strictly
increasing first nonconstant eigenfunction f, and

\[
 |\langle h,f\rangle_\pi|\ge b_h.
\]

Consequently for every such generator and every t>=0,

\[
 b_he^{-g(L)t}\le\|e^{-tL}h\|_\pi\le H e^{-g(L)t}.           \tag{8.1}
\]

**Proof.** Put z_i=f_(i+1)-f_i. The difference map is an isomorphism from
the centered space to R^(n-1). It intertwines L with the tridiagonal matrix

\[
 (Tz)_i=c_i(\pi_i^{-1}+\pi_{i+1}^{-1})z_i
 -\frac{c_{i-1}}{\pi_i}z_{i-1}
 -\frac{c_{i+1}}{\pi_{i+1}}z_{i+1}.
\]

For a sufficiently large scalar k, kI-T is nonnegative and irreducible.
Perron-Frobenius gives a strictly positive eigenvector for its largest
eigenvalue, equivalently the smallest eigenvalue of T. Since its spectrum
is the nonzero spectrum of L, the gap eigenfunction has all differences
strictly positive.

Write s_i=1_(j>i)-(1-m_i). Then f=sum_i z_i s_i, with z_i>0,
||s_i||_pi=sqrt(m_i(1-m_i)), and <h,s_i>_pi=d_i. Hence

\[
 \langle h,f\rangle_\pi
 =\sum_i z_i d_i
 \ge b_h\sum_i z_i\|s_i\|_\pi
 \ge b_h\|f\|_\pi=b_h.
\]

The spectral lower bound follows. QED.

##### Proposition 8.2 (the activity-budget fastest path)

Set mu=sum_i pi_i i and V=sum_i pi_i(i-mu)^2. Then

\[
 g_*^{\rm path}=\frac1{2V},\qquad
 c_i^*=g_*^{\rm path}\sum_{j\le i}\pi_j(\mu-j)>0.             \tag{8.2}
\]

**Proof.** The centered vector f_i=i-mu has squared norm V and every edge
difference equal to one. Its Rayleigh quotient is (sum c_i)/V=1/(2V),
so this bounds every gap above. Each partial sum in (8.2) is positive
because the pi-weighted mean of a proper prefix is strictly below mu.
Moreover sum_i sum_(j<=i) pi_j(mu-j)=V, so the activity is exactly one.
The divergence identity c_(i-1)^*-c_i^*=g_* pi_i(i-mu) gives Lf=g_*f.
Its positive edge differences show by the Perron argument that this
eigenvalue is the gap. QED.

For every strictly monotone preparation, (8.1)-(8.2) now imply

\[
 T_{\rm path}(\eta)=2V\log(1/\eta)+O(1).                    \tag{8.3}
\]

If the energies increase along the path, every Gibbs preparation at a
temperature different from the bath has a strictly monotone likelihood
ratio, so (8.3) applies. This provides the energy-ordered-path contrast to
the complete-graph hidden-mode design. It does not assert finite-tolerance
optimality of the same path generator for every preparation.

### References and access scope for the new results

The references below use the local numbering of this part.
Access on 29 November 2026 establishes only the explicitly recorded reading
scope. A preprint is identified as a preprint; metadata-only access is not a
claim to have audited the proofs. The historical appendix retains its own local
reference list.

- **[R01]** J. Sun, S. Boyd, L. Xiao, and P. Diaconis. *The Fastest Mixing Markov
  Process on a Graph and a Connection to a Maximum Variance Unfolding Problem*.
  SIAM Review 48(4), 681--699 (2006).
  [doi:10.1137/S0036144504443821](https://doi.org/10.1137/S0036144504443821).
  Author PDF and selected model, optimization, and nonuniform-equilibrium sections read.
- **[R02]** J. A. Fill and J. Kahn. *Comparison inequalities and fastest-mixing
  Markov chains*. Annals of Applied Probability 23(5), 1778--1816 (2013).
  [doi:10.1214/12-AAP886](https://doi.org/10.1214/12-AAP886).
  Primary full text accessed; comparison setup and Section 7 inspected.
- **[R03]** S. Olesker-Taylor and L. Zanetti. *Geometric bounds on the fastest
  mixing Markov chain*. Probability Theory and Related Fields 188, 1017--1062
  (2024). [doi:10.1007/s00440-023-01257-x](https://doi.org/10.1007/s00440-023-01257-x).
  Publisher metadata and selected full-text sections read.
- **[R04]** Y. Wang and Z. Lu. *Slow is fast: raising barriers to accelerate
  thermal relaxation*. arXiv:2607.11877, version 1 (2026).
  [Primary record](https://arxiv.org/abs/2607.11877).
  Preprint; indexed main text and relevant control model read.
- **[R05]** O. V. Sholokhov. *Stretch-Contract Operator in the Ellipsoidal
  Approximation of the Minkowski Sum of Convex Sets*. International Journal of
  Computing 21(1), 52--60 (2022).
  [doi:10.47839/ijc.21.1.2517](https://doi.org/10.47839/ijc.21.1.2517).
  Publisher PDF, Sections II--III and equations (17)--(20) inspected.
- **[R06]** O. V. Sholokhov. *Minimum-volume ellipsoidal approximation of the sum
  of two ellipsoids*. Cybernetics and Systems Analysis 47, 954--960 (2011).
  [doi:10.1007/s10559-011-9375-6](https://doi.org/10.1007/s10559-011-9375-6).
  Metadata and abstract only; full text not retrieved.
- **[R07]** E. A. Yildirim. *On the Minimum Volume Covering Ellipsoid of
  Ellipsoids*. SIAM Journal on Optimization 17(3), 621--641 (2006).
  [doi:10.1137/050622560](https://doi.org/10.1137/050622560).
  Metadata, abstract and introduction; not a full proof audit.
- **[R08]** A. Halder. *Smallest Ellipsoid Containing p-Sum of Ellipsoids With
  Application to Reachability Analysis*. IEEE Transactions on Automatic Control
  66(6), 2512--2525 (2021).
  [doi:10.1109/TAC.2020.3009036](https://doi.org/10.1109/TAC.2020.3009036).
  Primary arXiv version 7, abstract and introduction inspected.
- **[R09]** T. V. Vu and H. Hayakawa. *Thermomajorization Mpemba Effect*.
  Physical Review Letters 134, 107101 (2025).
  [doi:10.1103/PhysRevLett.134.107101](https://doi.org/10.1103/PhysRevLett.134.107101).
  Official metadata and author main text read; supplemental proofs not audited.
- **[R10]** I. Klich, O. Raz, O. Hirschberg, and M. Vucelja. *Mpemba Index and
  Anomalous Relaxation*. Physical Review X 9, 021060 (2019).
  [doi:10.1103/PhysRevX.9.021060](https://doi.org/10.1103/PhysRevX.9.021060).
  Official metadata, abstract, and public summary; full proofs not read in this round.
- **[R11]** S. Deng, L. Xu, Z. Ye, X. He, and J. Wang. *Autonomous Thermal
  Switching Outperforms the Frozen Optimum with Vanishing Correlations*.
  arXiv:2610.24589, version 1 (2026).
  [Primary record](https://arxiv.org/abs/2610.24589).
  Preprint; selected main-text and appendix sections read, not a complete audit.
- **[R12]** A. Sarkar, P. Chaki, P. Ghosh, and U. Sen. *Comparing physical
  quantities with finite-precision: beyond standard metrology and an
  illustration for cooling in quantum processes*. arXiv:2510.24484, version 1
  (2025). [Primary record](https://arxiv.org/abs/2510.24484).
  Metadata and abstract only.
- **[R13]** G. Gnecco, R. Morisi, and A. Bemporad. *Sparse Solutions to the Average
  Consensus Problem via Various Regularizations of the Fastest Mixing
  Markov-Chain Problem*. IEEE Transactions on Network Science and Engineering
  2(3), 97--111 (2015).
  [doi:10.1109/TNSE.2015.2479086](https://doi.org/10.1109/TNSE.2015.2479086).
  Author-hosted published PDF, abstract, introduction, and objective setup read.
- **[R14]** G. Teza, J. Bechhoefer, A. Lasanta, O. Raz, and M. Vucelja. *Speedups
  in nonequilibrium thermal relaxation: Mpemba and related effects*. Physics
  Reports 1164, 1--97 (2026).
  [doi:10.1016/j.physrep.2025.10.009](https://doi.org/10.1016/j.physrep.2025.10.009).
  Selected sections of author version 3 read for context and discovery, not as a
  substitute for unaccessed original proofs.
- **[R15]** M. Taye. *Finite-time Mpemba crossings with imperfect preparation*.
  arXiv:2610.41591, version 1 (2026).
  [Primary record](https://arxiv.org/abs/2610.41591).
  Preprint; indexed main text and preparation-uncertainty sections read, numerical
  certificate files not audited.


### Appendix H. Preserved earlier mathematical results

The following results use local labels and references. Open questions here refer to the scope of this appendix.

#### Part I. Fixed-activity laws for one preparation

##### 1. Model, normalizations, and exact optimization

Fix a connected simple undirected graph \(G=(V,E)\), \(n\ge2\), a strictly
positive probability vector \(\pi\), and a strictly positive probability vector
\(p\ne\pi\). Write \(h=p/\pi-1\), \(H=\|h\|_\pi\), and
\[
 \ell=\min_i p_i/\pi_i>0,\qquad u=\max_i p_i/\pi_i.
\]
For every allowed reversible positive Laplacian \(L\), its conductances are
\(c_{ij}=\pi_i(-L_{ij})>0\) exactly on \(E\). Define stationary mean jump
activity and spectral gap by
\[
 {\cal A}(L)=2\sum_{e\in E}c_e,\qquad
 g(L)=\lambda_{\min}(L|_{\mathbf1^\perp}).
\]
The budget fixes activity, not merely the scale-free product \(gT\).
Let
\[
 {\cal K}_\varepsilon=
 \{L:\operatorname{supp}_+(c)=E,\ {\cal A}(L)=1,\
                         g(L)=\varepsilon\}.
\]
The proof below establishes nonemptiness for every sufficiently small
\(\varepsilon>0\) under the nontrivial-threshold hypotheses. In the
two-state case these hypotheses cannot hold.

For either of the errors used below (an \(f\)-divergence or total variation),
define the actual first arrival time
\[
 \tau_D(L,\eta)=\inf\{t\ge0:D(\pi(1+e^{-tL}h),\pi)\le\eta\},
 \qquad
 {\cal T}_D(\varepsilon,\eta)=\inf_{L\in{\cal K}_\varepsilon}
                  \tau_D(L,\eta).
\]
Markov contraction makes the error nonincreasing. All claims optimize over
the complete class \({\cal K}_\varepsilon\), not just a displayed family.
The infimum need not be attained in the strictly positive-support class.

Let \({\cal B}(G)\) denote nontrivial cuts with both induced sides connected.
For \(S\in{\cal B}(G)\), \(P_S\) is the \(\pi\)-orthogonal conditional
expectation onto functions constant on \(S\) and \(S^c\). Put
\[
 b_D=\min_{S\in{\cal B}(G)}D(\pi(1+P_Sh),\pi),\qquad D_0=D(p,\pi).
\]
The assumption for the critical laws is \(0<b_D<D_0\).

##### 2. Main theorem for uniformly curved errors

Let \(f(1)=0\), and let \(f\) be \(C^2\) on a neighborhood of \([\ell,u]\), with
\[
 0<m\le f''(r)\le M_f<\infty\quad(\ell\le r\le u).
\]
Subtract \(f'(1)(r-1)\) to arrange \(f'(1)=0\); this leaves both \(f(1)=0\)
and the divergence unchanged:
\[
 D_f(q,\pi)=\sum_i\pi_i f(q_i/\pi_i).
\]
Assume \(0<b_f<D_f(p,\pi)\). There exist constants
\(\varepsilon_0,\delta_0,c,C>0\), depending only on the fixed data
\((G,\pi,p,f)\), such that for every \(0<\varepsilon\le\varepsilon_0\)
and \(|\delta|\le\delta_0\),
\[
 c\,{\cal F}(\varepsilon,\delta)
 \le {\cal T}_f(\varepsilon,b_f+\delta)
 \le C\,{\cal F}(\varepsilon,\delta),                       \tag{2.1}
\]
where
\[
 {\cal F}(\varepsilon,\delta)
 =1+\log\frac1{\varepsilon+\delta_+}+\frac{\delta_-}{\varepsilon},
 \quad \delta_+=\max(\delta,0),\quad\delta_-=\max(-\delta,0).
                                                               \tag{2.2}
\]
Choose the small constants so that
\(\varepsilon_0+\delta_0<1/2\),
\(\delta_0<b_f/2\), and
\(\delta_0<(D_f(p,\pi)-b_f)/2\). Thus all tolerances are positive,
strictly below the initial error, and all logarithms in (2.2) are positive.
The constants are uniform in the *joint* variation of \(\varepsilon,\delta\).

In particular, for a fixed tolerance in this neighborhood the optimal
absolute arrival time has the orders
\[
 \eta>b_f:\Theta(1),\qquad
 \eta=b_f:\Theta(\log(1/\varepsilon)),\qquad
 \eta<b_f:\Theta(1/\varepsilon).
                                                               \tag{2.3}
\]
At general activity \(A>0\), replace \(\varepsilon\) by \(g/A\) and
the time by \(A{\cal T}\), since \(L\mapsto L/A\) preserves support,
equilibrium, preparations, and the divergence target.

Examples include the squared \(L^2(\pi)\) density error
\(f(r)=(r-1)^2\), relative entropy \(f(r)=r\log r-r+1\), and squared
Hellinger error \(f(r)=(\sqrt r-1)^2\). Their curvature constants are
finite and strictly positive on the fixed positive interval.
For the squared density error, \(b_f\) is the square of the original
manuscript's norm threshold. The positivity of \(p\) in this extension is
explicit; the original theorem allowing zero coordinates remains intact.

##### 3. Universal lower bound over all rate choices

Set
\[
 K_\pi=\max_{i\ne j}(\pi_i^{-1}+\pi_j^{-1}),\qquad M=K_\pi/2.
\]
A conductance edge is a positive rank-one operator of norm
\(c_{ij}(\pi_i^{-1}+\pi_j^{-1})\). Hence activity one implies
\[
 \|L\|\le \operatorname{tr}L\le M.                              \tag{3.1}
\]
For any \(L\in{\cal K}_\varepsilon\), let \(S\) be a minimum-conductance
cut. Positivity makes it a graph bond. The original cut-gap lemma gives
\[
 \kappa=C_L(S)\le(n-1)\varepsilon/4.
\]
Delete just these crossing edges, writing \(L=L_0+B_S\). Then
\[
 \|B_S\|\le K_\pi\kappa\le K_0\varepsilon,\qquad
 K_0=K_\pi(n-1)/4.                                            \tag{3.2}
\]
The two components of \(L_0\) are connected, its kernel is
\(\operatorname{ran}P_S\), and \(\|L_0\|\le M\).
Duhamel's identity and contraction, valid also for the reducible
\(L_0\), yield
\[
 \|e^{-tL}h-e^{-tL_0}h\|_\pi\le K_0H\varepsilon t.              \tag{3.3}
\]

Both density trajectories stay in \([\ell,u]\) by the Markov maximum
principle. On this interval, \(D_f\) is Lipschitz in weighted Euclidean
norm with constant \(J=\max_{\ell\le r\le u}|f'(r)|\). To see this,
apply the scalar mean value theorem coordinatewise and use
\(\sum_i\pi_i|z_i|\le\|z\|_\pi\).

Put \(x=P_Sh\), \(y=(I-P_S)h\) and
\(b_S=D_f(\pi(1+x),\pi)\). Taylor expansion within each block cancels
the first-order term, because the block-weighted sum of \(y\) is zero:
\[
 \frac m2\|y\|_\pi^2\le D_f(p,\pi)-b_S
                     \le\frac{M_f}2\|y\|_\pi^2.               \tag{3.4}
\]
Since \(e^{-tL_0}h=x+e^{-tL_0}y\), (3.1) and the same identity imply
\[
\begin{split}
 D_f(\pi(1+e^{-tL_0}h),\pi)
 &\ge b_S+\frac m2e^{-2Mt}\|y\|_\pi^2\\
 &\ge b_S+\frac m{M_f}e^{-2Mt}(D_0-b_S)\\
 &\ge b_f+\frac m{M_f}e^{-2Mt}(D_0-b_f).                       \tag{3.5}
\end{split}
\]
The last step uses \(b_S\ge b_f\) and
\(0<(m/M_f)e^{-2Mt}\le1\). It therefore covers cuts for which
\(y=0\); no unproved lower bound on their fast component was assumed.

If the actual error is at most \(b_f+\delta\) at time \(t\), (3.3)--(3.5)
give the all-generator obstruction
\[
 c_0e^{-2Mt}\le \delta+K\varepsilon t,\qquad
 c_0=(m/M_f)(D_0-b_f)>0,\quad K=JK_0H>0.                      \tag{3.6}
\]
Reduce \(\delta_0<c_0/2\). The unique positive solution of the equality
in (3.6) is then a valid
explicit scalar lower certificate. At \(\delta=0\) it equals
\[
 \frac1{2M}W\!\left(\frac{2Mc_0}{K\varepsilon}\right).
\]
The Lambert function is only a convenient way of writing the monotone
scalar root; no asymptotic equality with the optimized time is claimed.

Equation (3.6) first yields \(t\ge\delta_-/(K\varepsilon)\).
Writing \(z=\varepsilon+\delta_+\), it also implies
\[
 c_0 e^{-2Mt}\le K_1z(1+t)
\]
for a fixed \(K_1\). For sufficiently small \(z\), the assumption
\(t<(4M)^{-1}\log(1/z)\) contradicts this inequality, because
\(z^{1/2}/[z(1+\log(1/z))]\to\infty\).
For the remaining compact range of \(z\), a fixed positive lower bound
on \(t\) suffices: Lipschitz continuity, (3.1), and contraction imply
\[
 D_0-D_f(\pi(1+e^{-tL}h),\pi)\le JMHt.
\]
Since the target is at least a fixed distance below \(D_0\),
\(t\ge t_{\min}>0\) uniformly. Taking the maximum of these three
lower bounds, then comparing the maximum with one third of their sum,
proves the left inequality in (2.1).

##### 4. A support-preserving family with an exact prescribed small gap

Choose a bond \(S\) minimizing \(b_f\). On all edges internal to its
two sides, put positive conductances defining \(A_0\); normalize
\({\cal A}(A_0)=1\). On every crossing edge choose positive
conductances defining \(B\), normalized by \({\cal A}(B)=1\).
There is at least one internal edge: otherwise both sides are singletons,
which would force \(D_0=b_f\). Write \(P=P_S,F=I-P\).
On the centered space, \(\operatorname{ran}P\) is one dimensional,
\[
 A_0|_F\ge aI_F\quad(a>0),\qquad PBP=\beta P\quad(\beta>0).
\]
For \(s>0\), set
\[
 L_s=(A_0+sB)/(1+s).
\]
Every original graph edge is strictly positive and activity is exactly one.

There are positive constants \(c_g,C_g,s_0\) such that
\[
 c_gs\le g(L_s)\le C_gs\quad(0<s\le s_0).                      \tag{4.1}
\]
For a proof, write a centered unit vector as \(x+y\), \(Px=x,Fy=y\).
The Rayleigh quotient is bounded above by \(s\beta/(1+s)\) by choosing
\(y=0\). For the lower bound let \(K_B=\|B\|\). Positivity of \(B\)
and Cauchy--Schwarz give
\[
 \langle x+y,(A_0+sB)(x+y)\rangle
 \ge a\|y\|^2+s\beta\|x\|^2-2sK_B\|x\|\|y\|.
\]
Young's inequality bounds the last magnitude by
\((a/2)\|y\|^2+(2s^2K_B^2/a)\|x\|^2\).
For \(s\le a\beta/(4K_B^2)\), the quotient is at least
\((a/2)\|y\|^2+(s\beta/2)\|x\|^2\), divided by \(1+s\).
After reducing \(s_0\) this is at least \(c_gs\).

Eigenvalues depend continuously on \(s\), and \(g(L_0)=0\). The
intermediate value theorem therefore supplies, for every sufficiently
small \(\varepsilon>0\), an \(s=s(\varepsilon)\in(0,s_0]\) with
\(g(L_s)=\varepsilon\). From (4.1),
\[
 \varepsilon/C_g\le s(\varepsilon)\le\varepsilon/c_g.          \tag{4.2}
\]
This proves the exact-gap feasibility used in the theorem; no claim of
monotonicity of the normalized gap is needed.

##### 5. Uniform finite-time estimates for the constructed family

Use the internal clock \(r=t/(1+s)\), so that the density perturbation
evolves under \(A_0+sB\). Write \(h_s(r)=x(r)+y(r)\) with
\(x=Ph_s,y=Fh_s\), and \(x_0=Ph\). Then
\[
 x'=-s\beta x-sPBFy,\qquad
 y'=-(A_0|_F+sFBF)y-sFBPx.
\]
Contraction gives \(\|x\|\le H\). Variation of constants gives
\[
 \|y(r)\|\le He^{-ar}+sK_BH/a.                                \tag{5.1}
\]
Retaining the slow exponential in the other variation-of-constants
formula, rather than bounding its integral by \(r\), gives
\[
 \|x(r)-e^{-s\beta r}x_0\|\le C_xs\quad(r\ge0,\ s\le s_0).     \tag{5.2}
\]
Indeed, for \(s\beta\le a/2\), the contribution from \(He^{-ar}\)
is at most \(2sK_BH/a\); the constant term in (5.1) contributes at
most \(sK_B^2H/(a\beta)\). These bounds are uniform for all \(r\).

The blockwise Taylor cancellation also gives
\[
 D_f(\pi(1+x+y),\pi)
 \le D_f(\pi(1+x),\pi)+(M_f/2)\|y\|^2.
\]
Together with (5.1)--(5.2), this yields
\[
 D_f(\pi(1+h_s(r)),\pi)
 \le D_f(\pi(1+e^{-s\beta r}x_0),\pi)
                         +C_1s+C_2e^{-2ar}.                 \tag{5.3}
\]
All constants are fixed; reduce \(s_0\le1\) to absorb terms of order \(s^2\).
For \(0\le q\le1\), curvature and \(f'(1)=0\) show that
\[
 -\frac{d}{dq}D_f(\pi(1+e^{-q}x_0),\pi)
 \ge m e^{-2q}\|x_0\|^2.
\]
Here \(x_0\ne0\), because \(b_f>0\). Thus there are fixed \(k>0\)
and \(q_0>0\) such that whenever \(s r\le q_0\),
\[
 D_f(\pi(1+h_s(r)),\pi)
 \le b_f-k s r+C_1s+C_2e^{-2ar}.                             \tag{5.4}
\]

Choose fixed \(K_2,K_3,K_4\) large enough, in that order, and put
\[
 r=K_2+K_3\log\frac1{s+\delta_+}+K_4\frac{\delta_-}{s}.        \tag{5.5}
\]
Take \(K_3\ge1/(2a)\) and \(K_2\) so large that the last
exponential in (5.4) is at most \((s+\delta_+)/2\), and
\(kK_2s\) covers \((C_1+1)s\). Take \(K_4\ge1/k\).
The right side of (5.4) is then at most \(b_f+\delta\).
Finally choose \(\delta_0\) and \(s_0\) small enough that
\(s r\le q_0\) holds for all the indicated parameters:
\(s\log(1/(s+\delta_+))\le s\log(1/s)\to0\) and
\(K_4\delta_-\le K_4\delta_0\). This ordering of choices removes
any circular dependence.
Equations (4.2), (5.5), and \(t=(1+s)r\) prove the upper bound
in (2.1).

##### 6. Total variation has a different critical law

Let
\[
 D_{\rm TV}(q,\pi)=\frac12\sum_i|q_i-\pi_i|,\quad
 b_{\rm TV}=\min_{S\in{\cal B}(G)}|p(S)-\pi(S)|.
\]
Assume \(0<b_{\rm TV}<D_{\rm TV}(p,\pi)\). There are constants
\(\varepsilon_0,\delta_0,c,C>0\), depending only on \(G,\pi,p\),
such that
\[
 c\left(1+\frac{\delta_-}{\varepsilon}\right)
 \le {\cal T}_{\rm TV}(\varepsilon,b_{\rm TV}+\delta)
 \le C\left(1+\frac{\delta_-}{\varepsilon}\right)              \tag{6.1}
\]
for all \(0<\varepsilon\le\varepsilon_0\) and
\(|\delta|\le\delta_0\).
In particular the critical time stays bounded as the spectral gap
vanishes under the same fixed activity constraint.

For the lower bound, remove a minimum cut as above. Its signed
probability-mass imbalance under \(L_0\) is constant. The total
variation error of the actual process is at least the absolute
imbalance on that cut, which is at least
\[
 b_{\rm TV}-C\varepsilon t.
\]
This proves the term \(\delta_-/\varepsilon\).
Also
\[
 |D_{\rm TV}(p,\pi)-D_{\rm TV}(\pi(1+e^{-tL}h),\pi)|
 \le \tfrac12\|h-e^{-tL}h\|_\pi\le MHt/2.
\]
A sufficiently small fixed \(\delta_0\) puts the target a positive
distance below the initial error and proves a uniform positive
lower bound on the time.

For the upper bound choose a minimizing bond, orienting it so
\(d_0=p(S)-\pi(S)=b_{\rm TV}>0\). The corresponding \(x_0=P_Sh\)
is strictly positive on \(S\) and strictly negative on \(S^c\).
Use \(L_s\) and the internal clock from Sections 4--5.
Fix a small \(q_0>0\). For \(sr\le q_0\), (5.2) keeps \(x(r)\)
close to the nonzero block constants \(e^{-s\beta r}x_0\).
Choose a large fixed \(r_0\) to make \(He^{-ar_0}\) small, and
then \(s_0\) small to control the remaining terms of (5.1)--(5.2).
For every \(r\ge r_0\) with \(sr\le q_0\), the exact density
perturbation has the same strict sign on each side of the cut.
Consequently,
\[
 D_{\rm TV}(\pi(1+h_s(r)),\pi)=d_S(r).
\]
Every cross-edge density difference is uniformly positive in this
window. The exact cut-flux equation therefore gives
\[
 d'_S(r)=-s\sum_{i\in S,j\notin S}c^B_{ij}
                            (h_{s,i}(r)-h_{s,j}(r))\le-s k
\]
for a fixed \(k>0\). Before \(r_0\), bounded densities give
\(|d_S(r_0)-d_0|\le C_0s\). Thus
\[
 d_S(r)\le b_{\rm TV}+C_0s-sk(r-r_0).
\]
The choice
\[
 r=r_0+C_0/k+1+\delta_-/(sk)
\]
reaches \(b_{\rm TV}+\delta\), also when \(\delta=0\).
Reduce \(\delta_0,s_0\) so this entire time window satisfies
\(sr\le q_0\). Convert to exact \(\varepsilon\) with (4.2).
This proves (6.1). No derivative of the absolute value at a kink
was used: the proof first establishes a strict sign chamber.

##### 7. Threshold corollaries and scope

For either error class, the positive-tolerance zero-normalized-time
criterion is
\[
 \inf_{L:\operatorname{supp}_+(c)=E}g(L)\tau_D(L,\eta)=0
 \quad\Longleftrightarrow\quad b_D\le\eta,\qquad \eta>0.
\]
The necessity uses the cut-deletion estimate
\(D(\pi(1+e^{-tL_0}h),\pi)\ge b_D\) and
\(\|B_S\|\le K_0g(L)\), without fixing activity.
For sufficiency at a strictly larger tolerance, the family \(L_s\)
reaches it in bounded time after activity normalization. At a
positive equality threshold, Sections 5--6 give at worst a
logarithmic time, while \(g(L_s)=O(s)\). If \(b_D=0\), the condition
\(\eta>0\) is strictly above the threshold. Targets at or above the
initial error are reached at time zero. These observations also cover
the threshold cases excluded from the nontrivial two-parameter laws.

The threshold differs with the choice of metric; comparisons of the
critical laws evaluate each error at its own exact threshold. We do
not equate numerical tolerances measured in different units.
Neither theorem solves the optimization of the first thermomajorization
crossing of two thermal preparations, nor the optimization of
time-dependent controls. It resolves an explicitly different
single-preparation, static-generator, all-rate-class objective.

The quantitative lower bound applies to *every* permitted positive-rate
choice with the fixed budget and gap. The upper family is only its
matching witness. This distinction is essential: plotting one
metastable trajectory cannot establish the optimal laws.

##### 8. Scope of the critical laws

The single-preparation critical logarithm requires additional geometric hypotheses to extend to arbitrary compact preparation sets. The block construction and activity normalization are classical.


##### 9. Exact leading behavior on a fully optimized three-state example

Take the path \(1-2-3\) with
\[
 \pi=(1/3,1/3,1/3),\qquad p=(2/5,9/20,3/20),\qquad
 h=(1/5,7/20,-11/20).
\]
At activity one, the symmetric edge rates \(a,d\) obey \(a+d=3/2\).
At gap \(\varepsilon\in(0,3/4)\), their product is
\(ad=\varepsilon(3-\varepsilon)/3\). There are exactly two admissible
generators, obtained by exchanging these two positive roots.
For the branch \(a\to0,d\to3/2\), the slow and fast eigenvalues are
\(\varepsilon\) and \(3-\varepsilon\).

The two limiting block vectors are
\[
 x=(1/5,-1/10,-1/10),\qquad
 \widetilde x=(11/40,11/40,-11/20).
\]
The vector \(x\) is a convex combination, with positive weights
\((1/11,5/11,5/11)\), of the three permutations of
\((-11/20,11/40,11/40)\). Strict convexity therefore gives
\(D_f(\pi(1+x),\pi)<D_f(\pi(1+\widetilde x),\pi)\).
Hence the first bond uniquely minimizes the curved-error threshold.
It also uniquely minimizes the TV threshold, since the two cut
imbalances are \(1/15\) and \(11/60\).

**Proposition 9.1.** For every \(f\) covered by Section 2, with its own
critical tolerance \(b_f=D_f(\pi(1+x),\pi)\),
\[
 \lim_{\varepsilon\downarrow0}
 \frac{{\cal T}_f(\varepsilon,b_f)}{\log(1/\varepsilon)}
 =\frac16.                                                   \tag{9.1}
\]
For total variation,
\[
 \lim_{\varepsilon\downarrow0}
 {\cal T}_{\rm TV}(\varepsilon,1/15)
 =\frac13\log(9/2).                                          \tag{9.2}
\]

**Proof of (9.1).** Let \(y=h-x=(0,9/20,-9/20)\).
The two spectral projections of the favorable branch converge to
the block and internal projections at order \(O(\varepsilon)\).
This follows directly from
\[
 P_\varepsilon=\frac{(3-\varepsilon)I-L_\varepsilon}
                         {3-2\varepsilon}
\]
on the centered two-dimensional space and \(a=O(\varepsilon)\).
The corresponding density trajectory differs uniformly for \(t\ge0\)
from \(e^{-\varepsilon t}x+e^{-(3-\varepsilon)t}y\) by
\(O(\varepsilon)\). The divergence differs by the same order.
In the ideal expression the blockwise first derivative in \(y\)
vanishes exactly. At \(t=c\log(1/\varepsilon)\), Taylor expansion gives
\[
 D_f(t)-b_f
 =-B_f\varepsilon t
    +K_f e^{-2(3-\varepsilon)t}
    +o(\varepsilon t)
    +o(e^{-2(3-\varepsilon)t})+O(\varepsilon),
\]
where
\[
 B_f=\sum_i\pi_i f'(1+x_i)x_i>0,\qquad
 K_f=\frac13 f''(9/10)(9/20)^2>0.
\]
The stated \(C^2\) regularity suffices for these Taylor remainders.
For every fixed \(c<1/6\) the positive fast term dominates; for every
fixed \(c>1/6\) the negative slow term dominates. Monotonicity of the
error brackets the hitting time and gives (9.1).
The exchanged branch has a limiting block divergence strictly above
\(b_f\). The cut-deletion lower bound therefore makes its hitting time
at least a fixed positive constant divided by \(\varepsilon\).
The displayed limit consequently optimizes the complete admissible class.

**Proof of (9.2).** At \(a=0,d=3/2\) the exact limiting trajectory is
\[
 h_0(t)=
 (1/5,\ -1/10+(9/20)e^{-3t},\
           -1/10-(9/20)e^{-3t}).
\]
Its TV error is strictly above \(1/15\) before
\(t_0=\log(9/2)/3\), and equals \(1/15\) afterwards. Uniform convergence
on compact time intervals proves the limiting lower bound \(t_0\).
To obtain an upper bound at the *exact* critical tolerance, retain the
first-order cut flux. For each fixed \(t\),
\[
 d_{\{1\}}(t)=\frac1{15}-\frac a3 I(t)+O(a^2),\qquad
 I(t)=\frac3{10}t-\frac3{20}(1-e^{-3t}).
\]
At \(t_0\),
\[
 I(t_0)=\frac1{10}\log(9/2)-\frac7{60}>0.
\]
For example, \(\log(9/2)>\log4>4/3>7/6\);
\(\log2>2/3\) follows by integrating
\(1/x\), or from the strict logarithmic-mean inequality.
Moreover \(I'(t)>0\) for \(t\ge t_0\).
For any fixed \(t>t_0\), the strict sign chamber persists for small
\(a>0\), so TV equals this cut mass and is strictly below \(1/15\).
This proves the upper limit \(t_0\).
The other rate branch has limiting cut mass \(11/60>1/15\)
and again costs order \(1/\varepsilon\). This proves (9.2). \(\square\)

The squared-density threshold and initial error in this example are
exactly \(1/50\) and \(31/200\), respectively. The TV threshold and
initial error are \(1/15\) and \(11/60\). The comparison is always at
each metric's own threshold; their numerical tolerances are not identified.


#### Part II. The geometry of a common preparation set

##### 1. Summary of the proposed contribution

The baseline's finite-precision theorem is valid for an arbitrary compact set of
preparations, with one generator shared by that set. A critical logarithmic
absolute-time law for a *single* preparation cannot be extended to every compact
set by replacing its norm with the maximum norm.

We give one fixed three-state reaction graph, one fixed positive equilibrium,
and two explicit preparation sets. Under unit stationary activity and an exactly
prescribed small spectral gap `epsilon`, optimization is over **every** static
reversible generator on that graph. At the critical cut threshold:

1. a two-element preparation set has optimal absolute time converging to
   `(log 2)/3`;
2. an explicit compact continuum has optimal time asymptotic to
   `(1/6) log log(1/epsilon)`.

The second example has strictly positive probabilities, a nonzero critical
tolerance, and an initial worst-case error strictly greater than the tolerance.
It is therefore not a zero-time or boundary-of-the-simplex degeneracy. Only two
generators satisfy the activity and gap constraints, and the worse orientation
has time at least a positive constant divided by `epsilon`; consequently the
example concerns the globally optimized static generator, not merely a selected
construction family.

The mechanism is a support envelope of the preparation set. A scalar envelope
`H(z)` balances the slow improvement `epsilon t` against the remaining fast
error. A suitable compact set gives `H(z)` of order `z^2 exp(-1/z)`, creating the
double logarithm.

##### 2. Fixed graph, budget, and exact enumeration of admissible generators

Let the graph be the path `1--2--3`, and let

\[
 \pi=(1/3,1/3,1/3).
\]

Write the symmetric jump rates on its two edges as `a,d>0`. The positive
Laplacian on density perturbations is

\[
 L(a,d)=\begin{pmatrix}
 a&-a&0\\-a&a+d&-d\\0&-d&d
 \end{pmatrix}.
\]

The stationary activity is

\[
 \mathcal A(L)=\sum_i\pi_i\sum_{j\ne i}Q_{ij}
             =\frac23(a+d).
\]

Thus unit activity is exactly `a+d=3/2`. The two positive eigenvalues have sum
`3` and product `3ad`. For `0<epsilon<3/4`, imposing the exact spectral gap
`g(L)=epsilon` leaves exactly two generators:

\[
 L_\epsilon=L(a_\epsilon,3/2-a_\epsilon),\qquad
 \widetilde L_\epsilon=L(3/2-a_\epsilon,a_\epsilon),
\]

where

\[
 a_\epsilon
 =\frac{3-\sqrt{9-\frac{16}{3}\epsilon(3-\epsilon)}}4
 =\frac{2\epsilon}{3}+O(\epsilon^2).
 \tag{2.1}
\]

Their spectra are exactly `{0,epsilon,3-epsilon}`. For stable numerical
evaluation one may instead use

\[
 a_\epsilon=
 \frac{2D_\epsilon}{3/2+\sqrt{9/4-4D_\epsilon}},\qquad
 D_\epsilon=\epsilon(3-\epsilon)/3.
 \tag{2.2}
\]

Indeed the characteristic polynomial on the mean-zero subspace is
`lambda^2-2(a+d)lambda+3ad`; conversely its sum and product determine the two
positive edge rates up to exchange. At equal edges the gap is `3/4`, so the
displayed range is feasible and avoids the double edge-rate root.

##### 3. Coordinates and preparation sets

Use the following orthonormal basis for the mean-zero subspace of
`L^2(pi)`:

\[
 v=(\sqrt2,-1/\sqrt2,-1/\sqrt2),\qquad
 w=(0,\sqrt{3/2},-\sqrt{3/2}).
 \tag{3.1}
\]

The vector `v` is the normalized block contrast for the cut `{1}|{2,3}`.
The contrast for `{1,2}|{3}`, in the sign convention with its positive coordinate
at state `3`, is

\[
 v_3=-\tfrac12v-\tfrac{\sqrt3}{2}w.
 \tag{3.2}
\]

Fix `beta=1/16`. Every density perturbation used below has norm at most
`2 beta`, hence coordinate magnitude at most `2 sqrt(3) beta<1`. Consequently

\[
 p(h)_i=\tfrac13(1+h_i)
\]

is a strictly positive probability vector for all our preparations.

The finite set is

\[
 \mathcal H_{\rm fin}=\{\beta v,2\beta w\},\qquad
 \mathcal U_{\rm fin}=\{p(h):h\in\mathcal H_{\rm fin}\}.
 \tag{3.3}
\]

For the continuum, put `r_0=exp(-4)` and

\[
 \phi(0)=0,\qquad
 \phi(r)=\frac{r}{\log(1/r)}\quad(0<r\le r_0).
\]

Define

\[
 h_r=\beta\left[\sqrt{1-\phi(r)}\,v+\sqrt r\,w\right],
 \qquad 0\le r\le r_0,
\]

\[
 \mathcal H_{\rm cont}=\{2\beta w\}\cup\{h_r:0\le r\le r_0\},
 \qquad \mathcal U_{\rm cont}=\{p(h):h\in\mathcal H_{\rm cont}\}.
 \tag{3.4}
\]

Both sets are compact, nonempty, and independent of `epsilon`. For either set,
the common worst initial norm is exactly

\[
 \chi_{\mathcal U}=2\beta.
\]

For the first path bond, `sup_h |<h,v>_pi|=beta`. For the other bond the
preparation `2 beta w` has projection of magnitude `sqrt(3) beta>beta`.
These are the only path bonds up to complementation. Therefore the baseline's
graph-sensitive common-preparation threshold is exactly

\[
 b_{G,\mathcal U_{\rm fin}}
 =b_{G,\mathcal U_{\rm cont}}=\beta>0.
 \tag{3.5}
\]

The parameter `beta` is a tolerance in the weighted norm, so its square is the
corresponding chi-square divergence threshold. In particular the nontriviality
condition `0<beta<chi_U` holds for both sets.

##### 4. Spectral rotation and elimination of the wrong orientation

On the ordered basis `(v,w)`, the first generator is

\[
 M_\epsilon=
 \begin{pmatrix}
 3a_\epsilon/2&-\sqrt3a_\epsilon/2\\
 -\sqrt3a_\epsilon/2&3-3a_\epsilon/2
 \end{pmatrix}.
 \tag{4.1}
\]

For sufficiently small `epsilon`, choose `theta_epsilon in (0,pi/4)` with

\[
 \tan(2\theta_\epsilon)
 =\frac{a_\epsilon}{\sqrt3(1-a_\epsilon)}.
\]

Then the normalized slow and fast eigenvectors are

\[
 v_\epsilon=\cos\theta_\epsilon\,v+\sin\theta_\epsilon\,w,
 \qquad
 w_\epsilon=-\sin\theta_\epsilon\,v+\cos\theta_\epsilon\,w,
\]

with eigenvalues `epsilon` and `3-epsilon`, respectively. Equation (2.1)
implies `theta_epsilon=O(epsilon)`.

For the exchanged generator `tilde L_epsilon`, its normalized slow direction
converges to `v_3`. The slow projection of `2 beta w` therefore tends in
magnitude to `sqrt(3) beta`. For all sufficiently small `epsilon` it has
magnitude at least `(3/2) beta`. Orthogonal spectral expansion gives

\[
 \|e^{-t\widetilde L_\epsilon}(2\beta w)\|_\pi
 \ge\tfrac32\beta e^{-\epsilon t}.
\]

Consequently

\[
 T_\beta(\widetilde L_\epsilon,\mathcal U)
 \ge\frac{\log(3/2)}{\epsilon}
 \tag{4.2}
\]

for either preparation set. This eliminates the second possible generator
whenever the first reaches tolerance in `o(1/epsilon)` time.

##### 5. Finite preparation sets can have a bounded critical time

**Theorem 5.1.** Let

\[
 \mathsf T_{\rm fin}(\epsilon)=
 \inf\{T_\beta(L,\mathcal U_{\rm fin}):
       \operatorname{supp}L=G,\ \mathcal A(L)=1,\ g(L)=\epsilon\}.
\]

Then

\[
 \lim_{\epsilon\downarrow0}\mathsf T_{\rm fin}(\epsilon)
 =\frac{\log2}{3}.
 \tag{5.1}
\]

**Proof.** The preparation `beta v` is already at tolerance and remains within
it because the semigroup contracts. For the other preparation, the exact
spectral formula is

\[
 \frac{\|e^{-tL_\epsilon}(2\beta w)\|_\pi^2}{\beta^2}
 =4\sin^2\theta_\epsilon e^{-2\epsilon t}
  +4\cos^2\theta_\epsilon e^{-2(3-\epsilon)t}.
 \tag{5.2}
\]

At each fixed `t`, this tends to `4 exp(-6t)`. At
`t_*=(log 2)/3` the limit equals one, and it is strictly above and below one at
`t_*−delta` and `t_*+delta`, respectively, for every sufficiently small
positive `delta`. Continuity and monotonicity of the error therefore place
the hitting time between these two times for sufficiently small `epsilon`.
Thus the hitting time for `L_epsilon` tends to `t_*`. Equation (4.2) excludes
the other admissible generator. QED.

This example pinpoints the failed inference in a naive compact-set extension:
the preparation that saturates the worst block error need not have any fast
error left to remove. A different preparation can determine the largest
initial error.

##### 6. The preparation support envelope

For `0<z<1`, define

\[
 H(z)=\max_{0\le r\le r_0}\{rz-\phi(r)\}.
 \tag{6.1}
\]

For `0<z<5/16` its maximizer is interior. To verify this, set
`u=log(1/r)>=4`, so the expression is `exp(-u)(z−1/u)`.
Its derivative in `u` vanishes exactly when

\[
 z=\frac1u+\frac1{u^2},\qquad
 u(z)=\frac{1+\sqrt{1+4z}}{2z}>4.
 \tag{6.2}
\]

The derivative is positive before this maximum and negative after it. The
value at the maximum is positive, and the endpoint at `r=0` has value zero.
Consequently

\[
 H(z)=\frac{e^{-u(z)}}{u(z)^2}.
 \tag{6.3}
\]

Since `1/z<u(z)<1/z+1`, one obtains the useful global small-`z` bounds

\[
 e^{-1/z-1}\frac{z^2}{(1+z)^2}
 \le H(z)\le e^{-1/z}z^2.
 \tag{6.4}
\]

In particular

\[
 H(z)=e^{-1}z^2e^{-1/z}(1+o(1))\quad(z\downarrow0).
 \tag{6.5}
\]

**Lemma 6.1 (uniform envelope comparison).** There exist fixed constants
`C,epsilon_0>0` such that for every `0<epsilon<epsilon_0` and every `t>=0`,

\[
 e^{-2\epsilon t}\,[1+H(z_\epsilon(t))-C\epsilon]
 \le
 \sup_{0\le r\le r_0}
 \frac{\|e^{-tL_\epsilon}h_r\|_\pi^2}{\beta^2}
 \le
 e^{-2\epsilon t}\,[1+H(z_\epsilon(t))+C\epsilon],
 \tag{6.6}
\]

where

\[
 z_\epsilon(t)=e^{-2(3-2\epsilon)t}.
\]

**Proof.** Write `alpha_r=sqrt(1-phi(r))` and `s_r=sqrt(r)`. Spectral
expansion, after division by `beta^2 exp(-2 epsilon t)`, gives exactly

\[
 (\alpha_r\cos\theta_\epsilon+s_r\sin\theta_\epsilon)^2
 +z_\epsilon(t)(-\alpha_r\sin\theta_\epsilon
                         +s_r\cos\theta_\epsilon)^2.
 \tag{6.7}
\]

Replacing the rotation by the identity changes this expression by at most
`C epsilon`, uniformly in `r` and `0<=z<=1`, because
`theta_epsilon=O(epsilon)` and `alpha_r^2+s_r^2<=1+r_0`. The unrotated
expression is exactly `1−phi(r)+zr`. Taking its supremum proves (6.6). QED.

The error in this lemma is uniformly `O(epsilon)`, not an uncontrolled error
relative to the tiny envelope. At a diverging critical hitting time the
decrease of the slow mode is order `epsilon t`, which dominates that error.

##### 7. An optimized double-logarithmic critical delay

**Theorem 7.1.** Let

\[
 \mathsf T_{\rm cont}(\epsilon)=
 \inf\{T_\beta(L,\mathcal U_{\rm cont}):
       \operatorname{supp}L=G,\ \mathcal A(L)=1,\ g(L)=\epsilon\}.
\]

Then

\[
 \boxed{\displaystyle
 \lim_{\epsilon\downarrow0}
 \frac{\mathsf T_{\rm cont}(\epsilon)}{\log\log(1/\epsilon)}
 =\frac16.}
 \tag{7.1}
\]

**Proof.** Set `Lambda=log(1/epsilon)`, and for any fixed `c>0` let
`t_c=c log Lambda`. Then `epsilon t_c ->0`, while

\[
 z_\epsilon(t_c)^{-1}
 =\Lambda^{6c}\exp[-4\epsilon c\log\Lambda]
 =\Lambda^{6c}(1+o(1)).
 \tag{7.2}
\]

For `c<1/6`, (6.4) implies

\[
 -\log H(z_\epsilon(t_c))
 =\Lambda^{6c}(1+o(1))+O(\log\Lambda)=o(\Lambda).
\]

Thus `H(z_epsilon(t_c))/(epsilon t_c)->infinity`. By the lower bound in
(6.6), and `exp(2 epsilon t_c)−1=2 epsilon t_c(1+o(1))`, some preparation
still has squared norm strictly above `beta^2` at `t_c`. Therefore the common
hitting time for `L_epsilon` exceeds `t_c`.

For `c>1/6`, the upper bound in (6.4) gives

\[
 H(z_\epsilon(t_c))=o(\epsilon t_c).
\]

Because `t_c->infinity`, also `C epsilon=o(epsilon t_c)`. The upper bound in
(6.6) is then strictly less than one for sufficiently small `epsilon`.
The remaining preparation `2 beta w` is also within tolerance by `t_c`:
formula (5.2) has first term `O(epsilon^2)` and second term tending to zero.
Therefore the common hitting time for `L_epsilon` is at most `t_c`.

Letting `c` approach `1/6` from either side establishes the limit for
`L_epsilon`. This time is `o(1/epsilon)`, so (4.2) excludes the other
admissible generator and establishes the optimized statement. QED.

##### 7.2 Consequences and limits

The graph, equilibrium, budget, preparation set and tolerance in (7.1) stay
fixed while only the prescribed spectral gap tends to zero. The preparation
continuum is not selected afresh with `epsilon`. This is essential: a
gap-dependent preparation would prove a weaker claim.

The result does not contradict a three-regime theorem for a fixed single
preparation. It shows that the quantifier “one generator for every preparation
in a compact set” retains meaningful geometric information at the boundary.
The baseline's exact cut threshold remains unchanged, but its equality endpoint
does not determine the absolute critical-time scale.

The construction is an explicitly specified preparation family, not a claim about a
specific experimentally controlled Gibbs-temperature interval. Its purpose is
to establish a rigorous sharp boundary on general compact-set theorems.

##### 7.3 The same examples are full-dimensional convex uncertainty bodies

For either of the two sets `H` above, replace it by

\[
 \widehat{\mathcal H}=\operatorname{conv}(\mathcal H\cup(-\mathcal H)),
 \qquad
 \widehat{\mathcal U}=\{\pi(1+h):h\in\widehat{\mathcal H}\}.
\]

This replacement leaves every asserted threshold and hitting time unchanged.
For every linear map `K`, convexity and evenness of the norm imply

\[
 \sup_{h\in\widehat{\mathcal H}}\|Kh\|_\pi
 =\sup_{h\in\mathcal H}\|Kh\|_\pi.
\]

The same statement holds for the absolute value of each linear cut functional.
The convex hull of a compact set in finite dimension is compact. It contains
the diamond with vertices `± beta v, ± 2 beta w`, and therefore has nonempty
interior in the two-dimensional mean-zero plane. It is centrally symmetric
around zero. Every member still has norm at most `2 beta`, so all corresponding
probabilities remain strictly positive with a uniform margin. Hence
`widehat U` is a compact centrally symmetric convex preparation body, centered
at equilibrium and wholly inside the probability simplex. The logarithmic
failure is not caused by a nonconvex or lower-dimensional uncertainty set.

##### 8. Other envelope scales (optional proved corollary)

The same proof applies when `phi(r)=r^q`, with any fixed `q>1`, on a sufficiently
small fixed interval `[0,r_0]`. Keep `2 beta w` and the same definitions of
`h_r` and `U`. For small `z`, elementary maximization gives

\[
 H_q(z)=(q-1)q^{-q/(q-1)}z^{q/(q-1)}.
\]

Replacing (6.4) by this identity in the argument above yields

\[
 \lim_{\epsilon\downarrow0}
 \frac{\mathsf T_q(\epsilon)}{\log(1/\epsilon)}
 =\frac{q-1}{6q}.
 \tag{8.1}
\]

To see both bounds explicitly, at `t=c log(1/epsilon)` the envelope has order
`epsilon^{6cq/(q-1)+o(1)}`. It dominates `epsilon t` when the exponent is less
than one and is negligible when that exponent is greater than one; rotation
errors remain `O(epsilon)=o(epsilon t)`. The alternate generator is again
excluded by (4.2). This gives every positive logarithmic leading coefficient
strictly smaller than `1/6`, despite the same fixed path, equilibrium,
activity budget and critical tolerance.

##### 9. A fixed-activity transport baseline, with explicit prior-art attribution

The following exact identity is useful context and can be proved in a short
self-contained paragraph. It is **not proposed as a new stand-alone result**:
the underlying scalar network-design elimination is a specialization of
existing basis-pursuit/electrical-energy variational identities; the
multi-commodity extension is likewise already present in optimal transport
network design.

For a connected graph `G`, a positive equilibrium `pi`, `b=p−pi`, and positive
edge conductances `c_e`, write `K_c=B diag(c) B^T`, with `B` an oriented incidence
matrix, and `L=D_pi^{-1}K_c`. The total stationary activity is
`A=2 sum_e c_e`. The unnormalized integrated squared density error is

\[
 J(L,p)=\int_0^\infty\|e^{-tL}(p/\pi-1)\|_\pi^2\,dt
       =\tfrac12 b^TK_c^\dagger b.
\]

Let `W_{1,G}(p,pi)=min_{Bf=b} sum_e |f_e|` be graph transport distance with
unit edge lengths. Thomson's principle and Cauchy--Schwarz give

\[
 \boxed{\displaystyle
 \inf_{c_e>0,\,2\sum c_e=A}J(L,p)
 =\frac{W_{1,G}(p,\pi)^2}{A}.}
 \tag{9.1}
\]

Indeed

\[
 b^TK_c^\dagger b=\min_{Bf=b}\sum_e f_e^2/c_e,
 \quad
 \left(\sum_e|f_e|\right)^2
 \le\left(\sum_e c_e\right)\left(\sum_e f_e^2/c_e\right).
\]

For a minimum-`l1` flow `f*`, choose `c_e=(A/2)|f_e*|/W_1` on its nonzero
edges. Every component of this supporting graph has balanced total `b`, so
the energy is well defined even if the limiting graph is disconnected. If
strict positivity on all prescribed edges is required, replace `c` by
`(1-delta)c+delta c^0` for any strictly positive budget-feasible `c^0`. The same
flow gives energy at most the limiting value divided by `1-delta`, proving
the infimum identity. The trivial case `p=pi` gives zero on both sides.

Layer cake also gives the exact identity

\[
 J(L,p)=\int_0^{\|h\|_\pi}2\eta\,\tau_\eta(L,p)\,d\eta.
 \tag{9.2}
\]

Thus (9.1) controls a weighted area under the whole accuracy-versus-absolute-
time curve, not the optimum at one specified tolerance. It cannot replace a
fixed-tolerance theorem or be used to claim the baseline's value gap closed.

Relevant prior results include the following.


- V. Bonifaci (2021), DOI `10.1007/s10589-021-00270-x`, Theorem 3.1: a
  basis-pursuit electrical-energy variational formula, from which (9.1)
  follows by specializing the linear map to graph incidence and eliminating
  the scale.
- A. Lonardi et al., *Physical Review Research* **3**, 043010 (2021), DOI
  `10.1103/PhysRevResearch.3.043010`, Section II.C, equations (6)--(10), and
  Appendix B: multi-commodity fluxes and fixed material-cost allocation,
  including conductances proportional to the edgewise Euclidean flux norm.
- The source identified in the baseline's bibliography as arXiv:2610.40704v1
  (Taye), Appendix D, already writes the time-integrated quadratic-distance
  spectral expression. Its exact metric normalization should be retained when
  comparing formulas.


The robust outer minimax extension is
an application of convex minimax duality to this existing network-design
identity and should not be presented as an unrelated original method.

##### 9.1 Diagnostics

A symbolic calculation checks eight
exact symbolic identities, including the full characteristic polynomial,
orthonormal coordinates, the two-dimensional generator, the other bond
projection, the probability radius, and the prescribed-gap equation.


At 100 decimal-digit arithmetic, the continuum objective is optimized via its
strictly concave scalar form and a derivative root, not by checking a finite
mesh of preparations. At `log(1/epsilon)=10,30,100,300,1000`, the respective
ratios `T/loglog(1/epsilon)` are approximately
`0.128018,0.152950,0.162690,0.165377,0.166287`; their analytic target is `1/6`.
The finite preparation example converges to `0.2310490601866484...=log(2)/3`.
These are finite numerical checks and do not replace any of the
proofs.


#### Appendix A. Complete preserved baseline proofs

The following results use the assumptions stated in this appendix.

##### Abstract

Which fixed preparations can equilibrate arbitrarily quickly relative to the slowest relaxation clock of a reversible reaction network? We answer this question at a specified nonzero error tolerance, for every finite connected reaction graph and every compact set of possible preparations. A single generator must work for the entire preparation set. The exact threshold is a minimum over graph cuts whose two induced sides are connected, of the worst normalized probability-mass imbalance across that cut. Below this threshold, an explicit positive bound holds uniformly over all reversible rate choices. At and above it, a family with fast internal equilibration and slower exchange realizes vanishing gap-normalized equilibration time. The equality case is included. For a full weighted-density uncertainty ball contained in the probability simplex, preparation uncertainty increases the threshold by exactly the ball radius.

For unrestricted transition topology, we also classify unbounded asymptotic spectral acceleration, compute its exact three-state optimum, and show inverse-linear sharpness of a general bound. A sparse three-state path separates the spectral and finite-tolerance notions: its spectral ratio is always one, although its normalized time to any fixed positive accuracy can tend to zero. All results are finite-dimensional and time independent. They do not assert zero physical equilibration time under a fixed rate budget. This research manuscript has not received external peer review or Lean verification.

##### 1. Scope and notation

Let $V=\{1,\ldots,n\}$ with $n\ge2$. Fix $\pi_i>0$ with $\sum_i\pi_i=1$, and a probability vector $p\ne\pi$. Zero coordinates of $p$ are allowed. Define
\[
 h_i=\frac{p_i}{\pi_i}-1,\qquad
 \langle f,k\rangle_\pi=\sum_i\pi_i f_i k_i,\qquad
 \chi=\|h\|_\pi>0.
\]
Then $\langle h,1\rangle_\pi=0$.

A backward generator $Q$ satisfies $Q_{ij}\ge0$ for $i\ne j$, $Q1=0$, and $\pi_iQ_{ij}=\pi_jQ_{ji}$. Its undirected positive-rate support is required to be connected. Thus $L=-Q$ is self-adjoint and nonnegative in $L^2(\pi)$, and its kernel consists of constants. Let $g(L)>0$ be its smallest positive eigenvalue. Let $\gamma(L,p)$ be the smallest positive eigenvalue whose entire eigenspace has a nonzero projection of $h$. This definition includes repeated eigenvalues. The likelihood perturbation at time $t$ is $e^{-tL}h$, and
\[
 \gamma(L,p)=-\lim_{t\to\infty}t^{-1}\log\|e^{-tL}h\|_\pi.
\]

All generators in this draft are time independent. The admissible class allows every pair of states to be joined and allows individual rates to be zero if the graph remains connected. We impose no fixed graph or activity budget. Ratios of rates are invariant under a common change of time units.

Strong Mpemba effects and suppression of a slow mode are established concepts [1,2]. Changing detailed-balance dynamics on linear chemical reaction networks is also established [3]. The candidate questions here concern the supremum of that ratio, and the possibility of vanishing gap-normalized time to fixed accuracy. Sections 6--8 also treat prescribed reaction graphs and a common generator for uncertain preparations.

##### 2. A cut-flux upper bound

Write
\[
 c_{ij}=\pi_iQ_{ij}=c_{ji},\quad
 C(S)=\sum_{i\in S,j\notin S}c_{ij},\quad
 \kappa=\min_{\varnothing\ne S\ne V}C(S)>0.
\]
Let
\[
 d(S)=p(S)-\pi(S),\quad
 \delta=\min_{\varnothing\ne S\ne V}|d(S)|,\quad
 C_\pi=\max_{i\ne j}\sqrt{\pi_i^{-1}+\pi_j^{-1}}.
\]

**Lemma 2.1.** Every admissible generator satisfies
\[
 g(L)\ge\frac{4\kappa}{n-1}.
\]

**Proof.** Order the values of a nonconstant real function $f$ as
$f_{\sigma(1)}\le\cdots\le f_{\sigma(n)}$, and let
$a_k=f_{\sigma(k+1)}-f_{\sigma(k)}\ge0$.
An edge crossing several ordered gaps contributes the square of their sum, which is at least the sum of their squares. For
$S_k=\{\sigma(1),\ldots,\sigma(k)\}$, this gives
\[
 \begin{split}
 \langle f,Lf\rangle_\pi
 &=\sum_{i<j}c_{ij}(f_i-f_j)^2\\
 &\ge\sum_{k=1}^{n-1}a_k^2 C(S_k)
 \ge\frac{\kappa}{n-1}(\max f-\min f)^2.
 \end{split}
\]
For completeness, if $a=\min f$, $b=\max f$ and $\mu=\sum_i\pi_i f_i$, then
$(f_i-a)(b-f_i)\ge0$ implies
$\operatorname{Var}_\pi(f)\le(\mu-a)(b-\mu)\le(b-a)^2/4$.
The Rayleigh characterization of the gap proves the claim. $\square$

**Lemma 2.2.** If $u$ is any real function, then
\[
 |u_i-u_j|\le C_\pi\|u\|_\pi.
\]
If $Lu=h$, then
\[
 |d(S)|\le C(S)C_\pi\|u\|_\pi.
\]

**Proof.** Apply weighted Cauchy--Schwarz to the vector with entries $1/\pi_i$ at $i$, $-1/\pi_j$ at $j$, and zero elsewhere. Detailed balance and cancellation of internal edges yield
\[
 \langle1_S,Lu\rangle_\pi
 =\sum_{i\in S,j\notin S}c_{ij}(u_i-u_j).
\]
This proves both assertions. $\square$

**Theorem 2.3.** If $\delta>0$, then
\[
 \frac{\gamma(L,p)}{g(L)}
 \le\frac{(n-1)C_\pi\chi}{4\delta}
\]
for every admissible generator.

**Proof.** Invert $L$ on the mean-zero subspace, and put $u=L^{-1}h$. Spectral expansion gives $\|u\|_\pi\le\chi/\gamma$. For a cut attaining $\kappa$,
\[
 \delta\le |d(S)|\le \kappa C_\pi\chi/\gamma.
\]
Combine this with Lemma 2.1. $\square$

The displayed constant is not claimed optimal. The statement controls all eigenvalue multiplicities and all relative scales among the rates.

##### 3. Exact classification of unbounded ratios

Let $\Pi f=\langle f,1\rangle_\pi1$. For a proper nonempty subset $S$, let $P_S$ be conditional expectation onto the two blocks $S,S^c$:
\[
 (P_Sf)_i=\frac{\sum_{j\in B}\pi_j f_j}{\pi(B)}
 \quad\text{when }i\in B\in\{S,S^c\}.
\]
These are orthogonal projections, with $P_S\Pi=\Pi P_S=\Pi$.

**Theorem 3.1.**
\[
 \sup_L\frac{\gamma(L,p)}{g(L)}=\infty
 \quad\Longleftrightarrow\quad
 \exists\,\varnothing\ne S\ne V:\ p(S)=\pi(S).
\]

**Proof.** If no such subset exists, $\delta>0$ because there are finitely many subsets. Theorem 2.3 gives a finite upper bound.

Conversely, suppose $d(S)=0$. For $0<\varepsilon<1$, define
\[
 L_\varepsilon=(I-P_S)+\varepsilon(P_S-\Pi).
\]
For $i\ne j$, the generator $-L_\varepsilon$ has rate $\varepsilon\pi_j$ across the two blocks, and rate
$(1-\varepsilon)\pi_j/\pi(B)+\varepsilon\pi_j$ inside a block $B$. These rates are strictly positive and satisfy detailed balance.

The mutually orthogonal spaces of constants, centered block-constant functions, and $\ker P_S$ have rates $0,\varepsilon,1$, respectively. Equal mass means $P_Sh=0$. Since $h\ne0$, this also ensures $\ker P_S\ne\{0\}$. Therefore $\gamma=1$, $g=\varepsilon$, and the ratio is $1/\varepsilon$. $\square$

For $n=2$ no proper equal-mass subset can occur when $p\ne\pi$, and the ratio is always one.

##### 4. Exact three-state optimum

Suppose $n=3$, and set $M=\max_{i<j}h_i h_j$. Weighted mean zero implies $M\ge0$, and $M=0$ exactly when one coordinate of $h$ vanishes.

**Theorem 4.1.** In the connected-support class,
\[
 A(p,\pi):=\sup_L\frac{\gamma(L,p)}{g(L)}
 =
 \begin{cases}
  1+\chi^2/M,&M>0,\\
  \infty,&M=0.
 \end{cases}
\]
When finite, the supremum is attained. If every off-diagonal rate must be strictly positive, the same finite number is a supremum, but is not attained.

**Proof.** A ratio greater than one forces $h$ to lie wholly in the faster eigenspace of the two-dimensional mean-zero space. Therefore, with $R=\gamma/g$,
\[
 L=g(I-\Pi)+g(R-1)P_h,\qquad
 P_h f=h\langle h,f\rangle_\pi/\chi^2.
\]
Its off-diagonal generator rates are
\[
 Q_{ij}=g\pi_j\left[1-\frac{(R-1)h_i h_j}{\chi^2}\right].
\]
Nonnegativity is exactly the stated upper bound if $M>0$. At equality the unique pair with equal signs has zero rate, while both opposite-sign pairs have positive rates, leaving a connected path. Every smaller $R>1$ has all off-diagonal rates positive. If $M=0$, every finite $R>1$ is admissible. Ratios equal to one do not affect the supremum. $\square$

Near a simple zero of one $h_i$, the other two entries are nonzero and have opposite signs. Thus $M$ vanishes linearly with the zero coordinate. The exact formula then diverges inversely with the smallest subset imbalance. This shows that the inverse-linear order of Theorem 2.3 cannot be improved uniformly.

##### 5. An exact thermal example

Use units with $k_B=1$, and define the Gibbs family
\[
 p_{\beta,i}=\frac{e^{-\beta E_i}}{Z(\beta)},\qquad
 Z(\beta)=\sum_i e^{-\beta E_i}.
\]
Take three distinct energies and strictly positive inverse temperatures
\[
 E=(0,\log(20/17),\log4),\qquad
 \beta_h=1,\qquad\beta_b=2.
\]
Writing $p=p_1$ and $\pi=p_2$, we obtain
\[
 p=\frac{(340,289,85)}{714},\qquad
 \pi=\frac{(400,289,25)}{714},\qquad
 h=(-3/20,0,12/5),\qquad \chi^2=\frac3{14}.
\]
The hot unnormalized weights are $(1,17/20,1/4)$; the bath weights are their coordinatewise squares. Hence every displayed probability is exact. The singleton containing the middle energy is balanced.

**Proposition 5.1.** Every inverse temperature $\beta_w\in(1,2)$ gives a warmer comparator $q=p_{\beta_w}$ that excites the slow block mode of Theorem 3.1. In the $L^2(\pi)$ distance, the hot state starts farther from the bath state than this comparator. For any tolerance
\[
 0<\eta<\frac{q(\{2\})-\pi(\{2\})}
 {\sqrt{\pi(\{2\})(1-\pi(\{2\}))}},
\]
the ratio of its arrival time to the hot state's arrival time tends to infinity as $\varepsilon\downarrow0$.

**Proof.** The logarithm of the middle-state probability has second derivative
$-\operatorname{Var}_{p_\beta}(E)<0$. Its values at $\beta=1,2$ agree, so it is strictly larger at every intermediate $\beta$. Therefore the centered block projection of $q/\pi-1$ is nonzero.

Furthermore,
\[
 1+\|p_\beta/\pi-1\|_\pi^2
 =\frac{Z(2\beta-\beta_b)Z(\beta_b)}{Z(\beta)^2}.
\]
If $U(\alpha)=\sum_i p_{\alpha,i}E_i$, the logarithmic derivative of the right side is $2[U(\beta)-U(2\beta-\beta_b)]<0$ for $\beta<\beta_b$, since $U'(\alpha)=-\operatorname{Var}_{p_\alpha}(E)<0$. All partition sums remain finite even if $2\beta-\beta_b$ is negative. Thus the initial-distance ordering is strict.

Under $L_\varepsilon$, the hot error is exactly $\chi e^{-t}$. The warmer error is at least $b_q e^{-\varepsilon t}$, where $b_q>0$ is the displayed normalized block imbalance. Hence
\[
 \tau_\eta(L_\varepsilon,q)\ge
 \varepsilon^{-1}\log(b_q/\eta),\qquad
 \tau_\eta(L_\varepsilon,p)=\log(\chi/\eta).
\]
The assumed tolerance is smaller than $b_q\le\|q/\pi-1\|_\pi<\chi$, so the denominator is positive. $\square$

**Proposition 5.2.** The three-state optimum along the Gibbs curve diverges inversely with $|\beta-1|$ on each side of $\beta=1$.

**Proof.** With the bath state fixed, the derivative of the middle density perturbation at the hot point is
\[
 h'_2(1)=U(1)-\log(20/17)
 =\frac5{42}\log\!\left[4(17/20)^5\right]>0.
\]
The last inequality follows from the integer inequality $4\cdot17^5>20^5$. The other two coordinates at $\beta=1$ are $-3/20$ and $12/5$, so for nearby $\beta$ the maximum positive pair product is a nonzero constant times $|\beta-1|$ on each side. The norm tends to $\sqrt{3/14}>0$. Apply Theorem 4.1. This establishes the order, not a universal leading coefficient. $\square$

##### 6. Finite accuracy and uncertain preparations

Let $\mathcal U$ be a nonempty compact set of probability distributions on $V$. The same generator must be used for every $p\in\mathcal U$. Define
\[
 h_p=p/\pi-1,\qquad
 \chi_{\mathcal U}=\sup_{p\in\mathcal U}\|h_p\|_\pi,
\]
and, for a fixed $\eta>0$,
\[
 \tau_\eta(L,p)=\inf\{t\ge0:\|e^{-tL}h_p\|_\pi\le\eta\},\qquad
 T_\eta(L,\mathcal U)=\sup_{p\in\mathcal U}\tau_\eta(L,p).
\]
The norm is nonincreasing and continuous. The hitting condition is attained, and
\[
 T_\eta(L,\mathcal U)
 \le g(L)^{-1}\max\{0,\log(\chi_{\mathcal U}/\eta)\}
\]
when $\chi_{\mathcal U}>0$. If $\chi_{\mathcal U}=0$, then every preparation is $\pi$ and $T_\eta=0$. Consequently the supremum of hitting times is also the earliest common time at which every preparation is within tolerance.

Now fix a connected undirected graph $G=(V,E)$. Let $\mathcal L(G,\pi)$ consist of generators reversible with respect to $\pi$ whose off-diagonal rates are strictly positive exactly on the edges of $G$. A **bond cut** is a proper nonempty subset $S$ for which both induced graphs $G[S]$ and $G[S^c]$ are connected. Write $\mathcal B(G)$ for these cuts, counting either or both complementary representatives. This set is nonempty: remove an edge from a spanning tree, and both resulting vertex sets are connected in $G$.

For each proper subset define
\[
 m_S=\pi(S),\quad a_S=\sqrt{m_S(1-m_S)},\quad
 D_{\mathcal U}(S)=\sup_{p\in\mathcal U}|p(S)-\pi(S)|.
\]
Set
\[
 b_{G,\mathcal U}
 =\min_{S\in\mathcal B(G)}\frac{D_{\mathcal U}(S)}{a_S},
 \qquad
 d_{G,\mathcal U,\eta}
 =\min_{S\in\mathcal B(G)}[D_{\mathcal U}(S)-\eta a_S].
\]
The order of the minimum over cuts and the supremum over preparations is essential. The graph and preparation set are held fixed during optimization of rates.

**Theorem 6.1 (sharp graph and precision threshold).** For every connected finite $G$, strictly positive $\pi$, nonempty compact preparation set $\mathcal U$, and $\eta>0$,
\[
 \boxed{\quad
 \inf_{L\in\mathcal L(G,\pi)}
 g(L)\,T_\eta(L,\mathcal U)=0
 \quad\Longleftrightarrow\quad
 b_{G,\mathcal U}\le\eta.
 \quad}
\]
If $b_{G,\mathcal U}>\eta$, then $\chi_{\mathcal U}>0$ and every admissible $L$ satisfies
\[
 \boxed{\quad
 g(L)T_\eta(L,\mathcal U)\ge
 \frac{4d_{G,\mathcal U,\eta}}
 {(n-1)C_\pi\chi_{\mathcal U}}>0.
 \quad}
\]
The threshold is exact; the positive lower-bound constant is not asserted to be optimal.

For a singleton preparation set, abbreviate $b_G(p,\pi)=b_{G,\{p\}}$. For the complete graph $K_n$, every proper cut is a bond. In this complete-graph case, write
\[
 b(p,\pi)=
 \min_{\varnothing\ne S\ne V}
 \frac{|p(S)-\pi(S)|}{\sqrt{\pi(S)(1-\pi(S))}}.
\]
Thus, in the unrestricted complete-transition class and for $0<\eta<\chi$,
\[
 \inf_Lg(L)\tau_\eta(L,p)=0
 \quad\Longleftrightarrow\quad b(p,\pi)\le\eta.
\]
Allowing zero rates while retaining connected support does not change this unrestricted conclusion: the lower bound holds for every connected-support generator, and the sufficient construction below has all rates positive.

##### 7. Proof of the precision threshold

##### 7.1 Why minimum cuts suffice

**Lemma 7.1.** If all graph edges have strictly positive weights, every minimum-weight cut has both induced sides connected.

**Proof.** Suppose the induced graph on a minimum-cut side $S$ has at least two connected components $S_1,\ldots,S_k$. There are no edges between different components, so
$C(S)=\sum_jC(S_j)$. Every term is positive because the full graph is connected. At least one $C(S_j)$ is strictly smaller than $C(S)$, a contradiction. Apply the same argument to $S^c$. $\square$

For a fixed admissible $L$ let $S_*$ attain $\kappa$. By Lemma 7.1, $S_*\in\mathcal B(G)$. Put $t=T_\eta(L,\mathcal U)$. For each preparation define
\[
 u_p(t)=\int_0^t e^{-sL}h_p\,ds.
\]
The finite-dimensional fundamental theorem of calculus and contraction give
\[
 Lu_p(t)=h_p-e^{-tL}h_p,\qquad
 \|u_p(t)\|_\pi\le t\chi_{\mathcal U}.
\]
Since the residual has mean zero,
\[
 |\langle1_S,e^{-tL}h_p\rangle_\pi|
 =|\langle1_S-m_S,e^{-tL}h_p\rangle_\pi|
 \le \eta a_S.
\]
The flux identity of Lemma 2.2 therefore yields
\[
 |p(S)-\pi(S)|\le\eta a_S+C(S)C_\pi t\chi_{\mathcal U}.
\]
Taking the supremum over $p$ and then setting $S=S_*$ gives
\[
 d_{G,\mathcal U,\eta}
 \le\kappa C_\pi t\chi_{\mathcal U}.
\]
If $b_{G,\mathcal U}>\eta$, every term defining $d_{G,\mathcal U,\eta}$ is positive. Lemma 2.1 gives the required positive lower bound. This proves necessity by contrapositive and uses no compactness argument for possibly unbounded generator matrices.

##### 7.2 Fast equilibration inside a permitted bond

For sufficiency choose a bond $S$ attaining $b_{G,\mathcal U}$ and let $P=P_S$, $F=I-P$. Choose strictly positive conductances on every edge within either side of the cut; let $A$ be the corresponding positive Laplacian, with no cross-cut edges. Choose strictly positive conductances on every cross-cut edge; let $B$ be their positive Laplacian. Define
\[
 L_R=RA+B,\qquad R\ge1.
\]
This operator has exactly the prescribed positive-rate support and is reversible. Both induced sides are connected, so $\ker A=\operatorname{ran}P$. If $F\ne0$, there is an $a>0$ such that $A|_F\ge aI_F$. Set $K=\|B\|_{\pi\to\pi}$.

On the one-dimensional centered block space,
\[
 PBP=\beta I,\qquad
 \beta=\frac{C_B(S)}{m_S(1-m_S)}>0.
\]
The centered block indicator is a Rayleigh test function, hence
\[
 0<g(L_R)\le\beta
\]
uniformly in $R$.

For $h(t)=e^{-tL_R}h_p$, write $x(t)=Ph(t)$ and $y(t)=Fh(t)$. Both have mean zero. Their equations are
\[
 x'=-PBPx-PBFy,\qquad
 y'=-(RA|_F+FBF)y-FBPx.
\]
Since $B\ge0$, the operator on $F$ in the second equation is at least $RaI_F$. Since the full semigroup is contractive, $\|x(t)\|_\pi\le\chi_{\mathcal U}$. Variation of constants gives
\[
 \|y(t)\|_\pi
 \le \chi_{\mathcal U}e^{-Rat}
       +\frac{K\chi_{\mathcal U}}{Ra}.
\]
Applying variation of constants to $x$, and using the integral of the previous estimate, gives
\[
 \|x(t)-e^{-\beta t}x(0)\|_\pi
 \le\frac{K\chi_{\mathcal U}}{Ra}(1+Kt).
\]
For every $p\in\mathcal U$,
\[
 \|Ph_p\|_\pi
 =\frac{|p(S)-\pi(S)|}{a_S}
 \le b_{G,\mathcal U}.
\]
Orthogonality of $x,y$ now gives the uniform estimate
\[
 \begin{split}
 \|e^{-tL_R}h_p\|_\pi^2
 \le{}&
 \left[
 b_{G,\mathcal U}e^{-\beta t}
 +\frac{K\chi_{\mathcal U}}{Ra}(1+Kt)
 \right]^2\\
 &+\left[
 \chi_{\mathcal U}e^{-Rat}
 +\frac{K\chi_{\mathcal U}}{Ra}
 \right]^2. \tag{7.1}
 \end{split}
\]

Take $t_R=2\log R/(Ra)$ for $R>1$. Then $t_R\to0$ and $e^{-Rat_R}=R^{-2}$. If $b_{G,\mathcal U}<\eta$, the right side tends to $b_{G,\mathcal U}^2<\eta^2$.

At the nontrivial boundary $b_{G,\mathcal U}=\eta>0$, the right side equals at most
\[
 b_{G,\mathcal U}^2 e^{-2\beta t_R}+O(R^{-1}),
\]
where the constant depends only on the fixed graph, chosen conductances, $\pi$, $\mathcal U$ and $\eta$, not on $R$ or $p$. Meanwhile,
\[
 \lim_{R\to\infty}
 \frac{R}{\log R}
 b_{G,\mathcal U}^2(1-e^{-2\beta t_R})
 =\frac{4\beta b_{G,\mathcal U}^2}{a}>0.
\]
Because $R^{-1}=o(\log R/R)$, the slow-block decrease dominates the error term. Thus every preparation is within tolerance by $t_R$ for all sufficiently large $R$, including equality of tolerance and threshold. Since $g(L_R)\le\beta$,
$g(L_R)T_\eta(L_R,\mathcal U)\le\beta t_R\to0$.

If $F=0$, both blocks are singletons and $n=2$. In that case the sole normalized cut imbalance equals $\|h_p\|_\pi$, so $b_{G,\mathcal U}=\chi_{\mathcal U}$. The condition $b_{G,\mathcal U}\le\eta$ means all preparations are already within tolerance at time zero. The same trivial argument handles $\chi_{\mathcal U}=0$ or $\eta\ge\chi_{\mathcal U}$. This completes the proof of Theorem 6.1. $\square$

##### 7.3 An exact complete-graph construction

For $G=K_n$, the simpler choice
\[
 L_R=R(I-P_S)+(P_S-\Pi)
\]
has gap one for $R\ge1$ and off-diagonal generator rates
\[
 Q_{ij}=
 \begin{cases}
  \pi_j,&i,j\text{ in different blocks},\\
  (R-1)\pi_j/\pi(B)+\pi_j,
    &i\ne j\text{ in the same block }B.
 \end{cases}
\]
All are positive. For a fixed preparation, with
$b_S=|p(S)-\pi(S)|/a_S$, one has the exact formula
\[
 \|e^{-tL_R}h\|_\pi^2
 =b_S^2e^{-2t}+(\chi^2-b_S^2)e^{-2Rt}. \tag{7.2}
\]
This explicitly displays the residual block mismatch. For a compact preparation set, the same formula holds separately for every $p$, with a common cut and common generator. It gives a shorter proof of the unrestricted special case but does not by itself establish the sparse-graph result.

##### 8. Preparation balls and the common-dynamics requirement

##### 8.1 An exact uncertainty penalty

Fix a central probability distribution $p^0$ and a radius $\rho\ge0$, let $h^0=p^0/\pi-1$, and consider the full mean-zero density ball
\[
 \mathcal U_\rho=
 \left\{p^0+\pi e:
 \langle e,1\rangle_\pi=0,\ \|e\|_\pi\le\rho\right\},
\]
where $(\pi e)_i=\pi_i e_i$. It is not implicitly clipped by nonnegativity.

**Theorem 8.1.** This entire ball lies in the probability simplex if and only if
\[
 0\le\rho\le
 \rho_{\rm prob}:=\min_i
 \frac{p_i^0}{\sqrt{\pi_i(1-\pi_i)}}.
\]
Under this condition, for any fixed connected graph $G$,
\[
 b_{G,\mathcal U_\rho}=b_G(p^0,\pi)+\rho,\qquad
 \chi_{\mathcal U_\rho}=\|h^0\|_\pi+\rho.
\]
Consequently, for $\eta>0$,
\[
 \inf_{L\in\mathcal L(G,\pi)}
 g(L)T_\eta(L,\mathcal U_\rho)=0
 \quad\Longleftrightarrow\quad
 b_G(p^0,\pi)+\rho\le\eta. \tag{8.1}
\]

**Proof.** The coordinate functional $e\mapsto\pi_i e_i$ on the mean-zero subspace has representing vector $1_{\{i\}}-\pi_i$, with norm $\sqrt{\pi_i(1-\pi_i)}$. Thus the exact minimum of coordinate $i$ over the ball is
$p_i^0-\rho\sqrt{\pi_i(1-\pi_i)}$. Every coordinate is nonnegative exactly under the stated condition, and the total mass is automatically one.

For a cut $S$, the functional $e\mapsto\langle e,1_S\rangle_\pi$ has representing vector $1_S-m_S$ and norm $a_S$. Therefore
\[
 \sup_{p\in\mathcal U_\rho}|p(S)-\pi(S)|
 =|p^0(S)-\pi(S)|+\rho a_S.
\]
Its upper bound follows from Cauchy--Schwarz; equality follows by choosing $e$ parallel or antiparallel to $1_S-m_S$, with the sign matching the central imbalance. Divide by $a_S$ and minimize over graph bonds. The norm supremum is $\|h^0\|_\pi+\rho$ by the triangle inequality, attained by an aligned perturbation; if $h^0=0$, use any unit mean-zero vector. Apply Theorem 6.1. $\square$

If $\eta\ge b_G(p^0,\pi)$, the admissible full-ball radii yielding a vanishing normalized worst-case time are exactly
\[
 0\le\rho\le\min\{\rho_{\rm prob},\,\eta-b_G(p^0,\pi)\}.
\]
If $\eta<b_G(p^0,\pi)$, not even radius zero has this property. A ball clipped at the boundary of the simplex may have a smaller support function, so the additive formula must not be used for a clipped ball without a separate computation.

##### 8.2 Individually favorable states can be jointly obstructed

Let $\pi=(1/3,1/3,1/3)$ and
\[
 p^A=(4,5,3)/12,\qquad p^B=(5,4,3)/12,\qquad
 \mathcal U=\{p^A,p^B\}.
\]
Each preparation has a balanced singleton, so each individually admits an unbounded spectral ratio in the unrestricted class. Each has $b(p,\pi)=0$ and $\chi^2=1/24$. But for every singleton cut the worst imbalance over $\mathcal U$ is $1/12$. Complementary cuts give the same normalized imbalance. Hence
\[
 b_{K_3,\mathcal U}=\frac1{4\sqrt2},\qquad
 b_{K_3,\mathcal U}^2=\frac1{32}.
\]
For $0<\eta<1/(4\sqrt2)$, no sequence of common reversible generators can drive the normalized worst-case time to zero. This establishes a strict gap between
$\min_S\sup_p$ and $\sup_p\min_S$ within the stated physical probability model.

##### 9. Topology and spectral-versus-operational boundaries

##### 9.1 Reaction topology changes the precision threshold

Take the four-state path $1-2-3-4$,
\[
 \pi=(1,1,1,1)/4,\qquad p=(7,7,3,3)/20.
\]
For the complete graph the cut $\{1,3\}$ is balanced, so $b(p,\pi)=0$. For the path, the only bond cuts, up to complementation, are the three prefixes. Their imbalances are $1/10,1/5,1/10$, giving
\[
 b_{\rm path}(p,\pi)=\frac{2}{5\sqrt3}>0,\qquad
 b_{\rm path}^2=\frac4{75}.
\]
Thus the same initial and equilibrium probabilities permit arbitrarily small normalized time at every positive tolerance on the complete graph, but not below this explicit threshold on the path.

##### 9.2 No spectral acceleration, yet arbitrarily small normalized arrival time

Consider the three-state path with
\[
 \pi=(1/3,1/3,1/3),\qquad
 p=(1/3,1/2,1/6),\qquad h=(0,1/2,-1/2).
\]
The endpoint singleton is balanced and is a graph bond. Thus Theorem 6.1 gives vanishing normalized arrival time for every fixed $\eta>0$.

Nevertheless the spectral ratio equals one for every positive-rate generator on this path. If it exceeded one, the two-dimensional mean-zero space would force $h$ to be the fast eigenvector. The endpoint equation
\[
 (Lh)_1=-Q_{12}h_2=\gamma h_1=0
\]
is impossible. The same endpoint argument applies to any strictly positive equilibrium vector on this three-state path and any probability preparation satisfying $h_1=0$ and $h_2h_3<0$. The uniform example above is a convenient exact instance of this general obstruction.

For a concrete family, take
\[
 L_R=
 \begin{pmatrix}
 1&-1&0\\
 -1&1+R&-R\\
 0&-R&R
 \end{pmatrix},\qquad R>0.
\]
Its two positive eigenvalues are
\[
 \lambda_\pm=1+R\pm\sqrt{R^2-R+1}.
\]
The gap tends to $3/2$ as $R\to\infty$, and the preceding endpoint argument ensures $\gamma=g$ for every finite $R$. The fast-block estimate in Section 7 still makes the error smaller than any fixed positive tolerance at times tending to zero. The slow component is small, not exactly absent. Exact asymptotic exponents and finite-accuracy arrival times therefore answer different questions.

##### 9.3 What fixed support does and does not permit

The flux proof implies a necessary condition for an unbounded spectral ratio on a fixed graph: there must be a balanced graph bond. Indeed, if all bond imbalances have a positive minimum, the spectral argument of Theorem 2.3 applies to a minimum cut, which is a bond. The path example shows that this necessary condition is not sufficient for exact spectral acceleration. A full fixed-graph classification of that spectral question is not claimed.

The finite-accuracy theorem is stronger in a different direction: it gives a necessary and sufficient condition for every graph, without requiring exact cancellation of an eigenmode. The tolerance must be strictly positive. For a nonstationary initial state, $e^{-tL}$ is invertible at every finite $t$, so exact arrival at $\pi$ never occurs at a finite time.

##### 10. Scientific interpretation and scope of originality

The objects describe finite reversible first-order reaction or conformation networks. The generator acts on likelihood ratios relative to a fixed equilibrium distribution. Energies and the prepared distribution stay fixed while kinetic barriers or reversible conductances vary. This interpretation follows the established Markovian chemical-kinetics framework [1--4]; no particular molecular system is experimentally identified here.

Under a common positive scaling $\alpha$,
\[
 g(\alpha L)=\alpha g(L),\quad
 \gamma(\alpha L,p)=\alpha\gamma(L,p),\quad
 \tau_\eta(\alpha L,p)=\alpha^{-1}\tau_\eta(L,p).
\]
Both optimized quantities are therefore invariant under a change of overall time scale. One may normalize a family by a common-rate cap or stationary mean activity using such scaling, but the invariant statements alone do not bound absolute physical time or the cost of changing barriers. In particular, a large contrast can reflect a very slow reference mode. Lower bounds on all rates, bounded kinetic ratios, prescribed barrier intervals, time-dependent controls, nonlinear reaction kinetics, nonreversible currents, infinite state spaces and quantum coherences are outside the theorems.

The known mechanism of matching populations of metastable regions is not a new claim. The present candidate contributions are: a universal converse for unbounded spectral ratios at fixed preparations; an exact three-state optimum; and, most centrally, a graph-sensitive and preparation-robust threshold for normalized finite-accuracy arrival times, including its equality endpoint. The sparse-path separation and the common-dynamics counterexample show why these conclusions cannot be inferred merely from the existence of a strong Mpemba effect.

The nearest published comparisons have different objectives:

- Klich et al. [1] develop the strong effect, its index and constructions of slow eigendirections.
- Vu and Hayakawa [2] give thermomajorization-based criteria and existence at arbitrary specified thermal temperatures, with fixed energies.
- Bera et al. [3] vary detailed-balance dynamics in reaction networks and study strong-effect regions and device performance. Comparison here uses the stated author-preprint version.
- The review [4] explains metastable population matching and practical finite-resolution issues. Its broad future directions are not a published statement of our precise variational question.
- Summer et al. [5] develop a resource-theoretic unification and discuss initial-state permutations and slow-mode weights for fixed dynamics.

Recent finite-time crossing papers [6,7] may be relevant to a broader priority search; the comparison does not cover their full texts. A minimum thermomajorization crossover time, which is mentioned as a future issue in [2], is not the same problem as the fixed-preparation, gap-normalized $L^2(\pi)$ arrival time optimized here. We do not claim to resolve that source's open question. No global priority claim is made.

##### 11. Verification and reproducibility

The proofs above establish the general statements using finite-dimensional spectral theory, cut identities, positivity and variation of constants. The numerical examples reported here include exact arithmetic for rational probabilities, projection identities, boundary generators and finite counterexamples. Further examples probe random reversible networks, cut-gap inequalities, the three-state optimum and both sides of the finite-tolerance threshold. These examples are reported in the text. Numerical results test implementation and illustrative instances; they do not replace the universal proofs.


##### References

1. I. Klich, O. Raz, O. Hirschberg and M. Vucelja, *Mpemba Index and Anomalous Relaxation*, Physical Review X **9**, 021060 (2019). DOI: [10.1103/PhysRevX.9.021060](https://doi.org/10.1103/PhysRevX.9.021060). Author preprint: arXiv:1711.05829.
2. T. V. Vu and H. Hayakawa, *Thermomajorization Mpemba Effect*, Physical Review Letters **134**, 107101 (2025). DOI: [10.1103/PhysRevLett.134.107101](https://doi.org/10.1103/PhysRevLett.134.107101). Author preprint: arXiv:2410.06686v2.
3. S. Bera, M. R. Walker and M. Vucelja, *Effect of dynamics on anomalous thermal relaxations and information exchange*, Journal of Chemical Physics **164**, 124109 (2026). DOI: [10.1063/5.0304953](https://doi.org/10.1063/5.0304953). Technical comparison uses arXiv:2308.04557v1; the final publisher text has not been verified.
4. G. Teza, J. Bechhoefer, A. Lasanta, O. Raz and M. Vucelja, *Speedups in nonequilibrium thermal relaxation: Mpemba and related effects*, Physics Reports **1164**, 1--97 (2026). DOI: [10.1016/j.physrep.2025.10.009](https://doi.org/10.1016/j.physrep.2025.10.009). Technical comparison uses arXiv:2502.01758v3.
5. A. Summer et al., *Resource-Theoretical Unification of Mpemba Effects: Classical and Quantum*, Physical Review X **16**, 011065 (2026). DOI: [10.1103/rbt4-psfd](https://doi.org/10.1103/rbt4-psfd). Comparison uses the publisher PDF, especially Sections I, II.B (9–18), IV (80–83), V (84–85) and Appendix C.1 through (C5). The quantum examples and appendix proofs were not checked in full.
6. *Finite-time Mpemba crossings with imperfect preparation*, arXiv:2610.41591 (2026). Original-source abstract/search record only; full text not verified.
7. *Mpemba effect as an entropy-production race: Finite-amplitude bounds on crossing times in Markovian relaxation*, arXiv:2610.40704 (2026). Original-source abstract/search record only; full text not verified.
