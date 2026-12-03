# Charge segregation and pairing in a microscopic model proposed for striped superconductivity

## Abstract

In a square-lattice electronic model proposed for a pair-density wave, hopping selects a half-filled Néel insulator from a classical degeneracy. For sufficiently strong nearest-neighbor attraction $v$ and finite hopping $t$, the zero-temperature half-filling plateau at $U=0$ has width $2t^2/v+O(t^3/v^2)$. At other interior fillings the bulk phases accommodate charge by changing the proportions of the insulator and either vacuum or filled band. A weak onsite interaction switches the system to direct vacuum–full coexistence at $U_c=-2t^2/v+O(t^3/v^2)$. An independent check at the published finite couplings places both reported response examples on the uniform side of the authors’ own pairing-only diagram.

Two first-order density jumps persist in a low-temperature regime that includes temperatures well above $t^2/v$. We give an explicit formula for the displacement of the scaled pressure corners across the ordered regime of the underlying Ising layers, taking the hopping limit first. At fixed particle number the two coexisting densities fix exactly how much charge scattering accumulates near zero wavevector.

With a neutralized Coulomb repulsion of strength $\alpha$, weak screening shifts this charge weight to wavevectors of order $\rho=\sqrt{\alpha/v}$ in the controlled window $(t/v)^3\ll\rho\ll(t/v)^2$. The largest eigenvalue for any fixed set of local pair fields, divided by volume, is at most $O(\rho)$. Sufficiently strong screening transfers the charge to longer lengths and gives an exact leading energy cost. These are results for the specified Hamiltonian. The charge geometry and any small residual pairing at fixed Coulomb strength remain undetermined.

## 1. Which equilibrium is being tested?

A stripe can mean a periodic modulation of the charge in the bulk, while a paired density wave has phase-coherent charge-$2e$ pairs at nonzero total momentum. A set of alternating large domains in a small sample can resemble either in a density profile. In particular a canonical sample can accommodate a fixed density by using two phases with different bulk fillings. Distinguishing such states requires the energy as a function of density and the correlation functions of the actual equilibrium phases. We apply both tests to the same itinerant Hamiltonian.

On an even square torus of $V=L^2$ sites use one spinful electronic orbital and set
$$
 H=T-v\sum_{i}\sum_{j:\,j\sim i} n_{i\uparrow}n_{j\downarrow}
       +U\sum_i n_{i\uparrow}n_{i\downarrow},\qquad K_\mu=H-\mu N,\quad v>0.
 \tag{1}
$$
Here $j\sim i$ are the four nearest neighbors. The sum counts both possible opposite-spin assignments on an undirected bond. The one-electron dispersion of $T$ is $-2t(\cos k_x+\cos k_y)+4t'\cos k_x\cos k_y$, with $t>0$, $t'=0.3t$. $U=0$ is the model in the published proposal. The small variable $U$ tests which competing densities take part in coexistence. All estimates below refer to this normalization. $N$ counts electrons, and $0\le n=N/V\le 2$. The bond term also equals $\sum_{\langle ij\rangle}[-(v/2)n_i n_j+2v S_i^z S_j^z]$. It favors opposite spin densities on neighboring sites. Ordinary real spin-independent hopping and zero magnetic field are used throughout.

Let $e(n,U)$ be the canonical ground-energy density in boxes tending to infinity with $N/V\to n$. Boundary terms have norm $O(L)$, so the usual tiling argument gives a convex canonical energy. Equivalently one can use the minimum energy over translation-averaged bulk states at fixed mean density. For the equality of these descriptions on affine intervals one can join large pieces in definite-number ground states and account for the interfaces. The reverse bound follows from the grand potential. We specify the periodic bulk state rather than assign a shape to an interface. A state may be periodic with respect to any fixed finite supercell. A cell-averaged local limit of finite canonical minimizers at the specified density is included.

For a fixed-support charge-two pair operator $b_x$ and an arbitrary wavevector $q$, the pairing test is $V^{-2}\sum_{x,y}e^{iq\cdot(x-y)}\langle b_x^\dagger b_y\rangle$. The charge Bragg test replaces the two pair operators by $n_x-\bar n$ and $n_y-\bar n$. In a specified bulk state one takes a large observation box after forming the thermodynamic state. Finite internal bond or orbital form factors are allowed. In each of the phases identified below, charge-rotation invariance gives $\langle b_x\rangle=0$, and the connected pair correlations decay exponentially. Summing their absolute values over a row bounds the largest pair-matrix eigenvalue independently of the observation volume. In a mixture the tests are affine. Spin Néel order is a different observable from charge stripe order.

**Theorem.** Fix any constant $C_U>2$, and put $a=t/v$. There is $a_0>0$ such that the following holds for $0\lt a\lt a_0$ and $|U|\le C_Ut^2/v$. There is one value $U_c$ separating two density regimes. For $U>U_c$ the vacuum, an insulating phase of density one with two staggered spin orientations, and the full band occur successively as $\mu$ increases. The transition values are
$$
 \mu_-=e(1,U),\qquad \mu_+=-4v+U-e(1,U).
 \tag{2}
$$
At $U=0$, they are $-2v\mp t^2/v+O(t^3/v^2)$. For $0\lt n\lt 1$ the canonical periodic bulk states are convex combinations of the vacuum and the two Néel orientations with total Néel weight $n$. For $1\lt n\lt 2$ the filled-band weight is $n-1$ and the Néel weight is $2-n$. At half filling only the two insulating orientations and their mixtures occur. For $U\lt U_c$ the vacuum and the full band meet at $\mu=-2v+U/2$. At any $0\lt n\lt 2$ their weights are $1-n/2$ and $n/2$. At $U_c$ all three densities coexist at that one chemical potential, with both spin orientations at density one. Each assertion concerns a periodic bulk minimizer at the specified density. Every such state lacks bulk periodic charge modulation and finite-range pair long-range order at any momentum. The location is
$$
 U_c=-2t^2/v+O(t^3/v^2).
 \tag{3}
$$
The error constants are independent of the volume. No numerical value of $a_0$ is claimed. In particular the theorem does not assign the partially filled phase at $v/t=5.9$. Sections on the published finite-coupling response use separate estimates.

## 2. Classical phases, boundaries and charge quantization

Write $d_i=n_{i\uparrow}n_{i\downarrow}$ and $s_i=n_i-2d_i$, the projector onto a singly occupied site. At $U=0,\mu=-2v$ the classical part of $K_\mu$ is exactly
$$
 H_0={v\over2}D,\qquad
 D=\sum_i\sum_{j\sim i}(n_{i\uparrow}-n_{j\downarrow})^2.
 \tag{4}
$$
The graph in this sum is two disjoint square lattices. One uses up orbitals on the even sublattice and down orbitals on the odd sublattice and the second uses the complementary orbitals. Zero energy therefore specifies two constant binary values. They give the vacuum, the full band and the two singly occupied Néel configurations. For any fixed neighborhood, a pattern that matches none of these four configurations has a broken bond in a fixed enlargement of that neighborhood. To see this, connect the relevant orbital sites in each of the two square graphs by paths of uniformly bounded length. A disagreement on either graph forces a disagreement on one of the paths. Summing over neighborhoods bounds the number of bad local blocks by $C D$. This supplies a positive, volume-independent Peierls constant in energy units of $v$. All four branches are separated in the local parameter space. Use the three diagonal perturbations $-(\mu+2v)N$, $U\sum d_i$ and $-h\sum_i(-1)^{x_i+y_i}(n_{i\uparrow}-n_{i\downarrow})$ for this check. The triples $(n,d,m)$ of the four backgrounds are $(0,0,0),(2,1,0),(1,0,1),(1,0,-1)$ and are affinely independent. The physical problem is the slice $h=0$.

We use the fermionic quantum Pirogov–Sinai theorem of Borgs and Kotecký for small local perturbations of a classical Peierls model with finitely many regular periodic reference states. Its Theorem 3.1 constructs the stable phases and gives uniform local convergence to reference phases and exponential clustering. Theorem 3.2 treats periodic boundary conditions. Lemma 3.3 treats the zero-temperature limits with a reference boundary in imaginary time. Theorem 3.4(i) fixes the density of a conserved local charge in each stable ground phase to its reference value. Finite-dimensional fermionic cells, even finite-range polynomials in the creation operators and bounded coordination in (1) meet its locality hypotheses. Dividing by $v$ makes the hopping norm per site $O(a)$. For an explicit classical local potential, interchange the two spin labels on the odd sublattice. The two binary graphs then have ordinary ferromagnetic equality bonds and all four references become constant colors. Split their squared differences equally between the incident site stars and put each diagonal field on its central site. A defective star costs at least $v/4$ over the minimum cell energy. The two hopping ranges remain local. This verifies the local Peierls condition used in the stated theorem. For probes periodic on doubled cells one may instead use translated rectangles of three by three doubled cells and divide every physical defect bond among all such rectangles containing both its endpoints, with equal positive weights summing to one. Both bit graphs are connected inside each rectangle. Any local pattern other than a constant color then pays at least a fixed multiple of $v$, while diagonal fields can be placed on the central doubled cell. This verifies the same Peierls condition on the full blocked support. The perturbation parameter is independent of the volume. The auxiliary fields are chosen in a small neighborhood where the classical Peierls bound with competing phases and the regularity condition hold. The expansion is valid down to zero temperature. This is an application of the cited theorem. The phase splitting and the charged-pair conclusion still require proof.

The zero-temperature phase number is exact since $N$ commutes with each finite-volume Hamiltonian and with the fixed-reference boundary dynamics. Each reference vector is an eigenvector of $N$, with density $0,1$ or $2$. These verify the hypotheses of the conserved-density theorem. The density-zero and density-two bulk states are the exact product vacuum and filled band because positivity gives zero probability of even one electron, or of even one hole, in any finite region of those states. In the two other phases the expectation of a local doublon projector is uniformly small whenever that phase is stable, by local convergence to the respective classical background. Reduce $a_0$ so their site-averaged doublon density is less than $1/6$ throughout the small parameter neighborhood. The two phases are related by the global spin flip, or by one lattice step. Their combined product fixes an oriented phase. It follows that $\langle n_i\rangle=1$ on both sublattices, even though their local spin expectations differ. Charge rotations fix each reference and the dynamics. The oriented phases have $\langle b_i\rangle=0$ exactly. Exponential clustering of bounded even local observables gives $\left|\langle b_x^\dagger b_y\rangle\right|\le C_b e^{-c\,{\rm dist}(x,y)}$, and similarly for the connected charge correlations. Mixing phases with different charge means adds a spatial constant to the density covariance. This constant affects $q=0$ alone.

**Completeness of the bulk comparison.** We give the boundary argument because listing the boundary-selected states alone would leave open an additional periodic phase. First use translations of the doubled cell. Here $f$ and the perturbing term are measured per doubled cell, so that the factor four converting to energy per site cancels in (5). For any local even self-adjoint probe $A$, perturb the energy per cell by $\eta A$ and sum its translates. For each fixed support take $|\eta|$ small enough to remain strictly inside the small-interaction norm of the fermionic theorem. One may append a redundant real parameter to the classical unfolding and use its scaled coefficient for the probe in the quantum interaction. Scaling it for this fixed $A$ controls the parameter derivative in the same weighted norm. The rank of the three energy differences stays three. Theorem 3.1 and its zero-temperature remark give continuous metastable energies, so the limiting stable label is stable at the unperturbed parameter point. The same four reference labels are available in this unfolding. Choose a stable pinned ground phase $\omega^\eta$. Along a sequence $\eta\to0$ pick a subsequence with constant label $j$. Its limit is a ground-energy minimizer of the unperturbed Hamiltonian by boundedness of the perturbation per cell. There is at most one such limiting state for this label at this parameter point. Indeed Lemma 3.3 of Borgs–Kotecký approximates any local expectation in a stable phase by its normalized reference-to-reference imaginary-time matrix element on a finite cylinder in space and time. Its error is bounded by $C_A\exp[-c\min(\tau/\beta_0,\operatorname{dist}(A,\partial\Lambda))]$, uniformly when the interaction stays inside a fixed small-norm margin. The finite cylinder expression is continuous at $\eta=0$. That a stable pinned state attains the ground-energy density follows also by averaging its local energy and applying (3.46) and (3.47) of the same source, with a vanishing boundary-to-volume ratio. Take $\eta\to0$ at fixed cylinder and then take its dimensions to infinity. Two subsequential limits with the same label agree on every local observable. The bound applies on sequences of stable phases only. This argument does not analytically continue an unstable branch. Each resulting label state has the unperturbed reference charge density. For example in the finite cylinder at $\eta=0$ the initial vector has definite $N$, the Hamiltonian conserves it, and the spatial boundary error per area tends to zero. Exponential clustering and closeness to the appropriate reference pass to the limit. Global spin flip at $h=0$ relates the two density-one labels, and a spin flip followed by a one-step translation fixes a particular orientation. The same uniqueness argument applies to limits arriving from neighboring values of the original parameters.

For any doubled-cell invariant minimizing state $\rho$, the variational inequalities for the perturbed minimum imply
$$
 f(0)+\eta\omega^\eta(A)\ \le\ f(\eta)\ \le\
 f(0)+\eta\rho(A).
 \tag{5}
$$
Use both signs of $\eta$. Thus the expectation of every such $A$ in $\rho$ is between the minimum and maximum over the finite set of stable or limiting label states at that point. Separation of compact convex sets gives exactly their convex hull. Odd observables vanish in physical even fermionic states. This is a zero-temperature probe argument. The finite-temperature tangent-functional completeness results of Fröhlich, Rey-Bellet and Ueltschi give related general background.

The conclusion includes any fixed translation period. Let $G=2\mathbb Z^2$ and let $\rho$ be invariant under another finite-index lattice of periods. Its intersection $H$ with $G$ has finite index $k$ in $G$. Average the orbit of $\rho$ over $G/H$ to obtain a $G$-invariant minimizer $\bar\rho=\sum_j w_j\omega_j$. On positive observables $\rho\le k\bar\rho$. Each distinct $\omega_j$ clusters under translations in $H$. One can use the uniqueness of the translation-ergodic decomposition here, or prove it directly. Choose a local bounded real observable $B$ whose means $b_j$ distinguish the active labels, for example an appropriate linear combination of local charge and staggered spin. For an $H$-box average $\bar A_R$, clustering implies $\bar A_R\to\omega_j(A)$ in state mean square for each $j$. A continuous partition of unity $\chi_j$ on the bounded range of $\bar B_R$ satisfying $\chi_j(b_k)=\delta_{jk}$ gives the same convergence for $\chi_j(\bar B_R)$. Apply domination to the positive square of $\bar A_R-\sum_j\omega_j(A)\chi_j(\bar B_R)$. Its expectation tends to zero in $\rho$. Along a common subsequence the numbers $\rho(\chi_j(\bar B_R))$ converge to nonnegative weights with sum one, independent of $A$. Since $\rho(\bar A_R)=\rho(A)$, these weights represent $\rho$ as a mixture of the same labels. In particular a periodic state with a longer charge-stripe period cannot evade this comparison.

## 3. The energy that selects the intermediate phase

We derive a volume-uniform estimate without expanding a metastable free energy through a transition. Let $g_0=\max(t,|t'|)$ and take $|U|=O(g_0^2/v)$. In the centered grand Hamiltonian, $\mu_*=-2v+U/2$, the diagonal terms are exactly $H_0-(U/2)\sum s_i$. For $U=0$ a nearest-neighbor hop in a locally perfect Néel state costs $4v$ because its source loses four occupied opposite-spin bonds and the target gains none. There are four such moves per site. A diagonal hop is Pauli blocked there. In the vacuum and filled states all hops vanish. This counting suggests an energy correction $-4t^2/(4v)$ per singly occupied site. The energy error at coexistence obeys
$$
 \left|f(\mu_*,U)-\min(0,-U/2-t^2/v)\right|
 \ \le\ C g_0^3/v^2 .
 \tag{6}
$$
Here $f$ is the zero-temperature grand-energy density.

Here is a local operator proof. Decompose each hopping term into parts $T_\omega$ changing $H_0$ by $\omega$. The energy change of a hop depends only on the occupations on its bond and adjacent bonds, so this is done with finite diagonal projectors and fixed enlarged support. There are finitely many nonzero frequencies, each an integer multiple of $v/2$. Terms obey $T_\omega^\dagger=T_{-\omega}$. Write $T_*=T-T_0$ and conjugate by $e^{S_1}$ with $S_1=\sum_{\omega\ne0}T_\omega/\omega$. Then $[S_1,H_0]=-T_*$. Up to an error in norm $CVg_0^3/v^2$, the result is
$$
 H_0-(U/2)\sum_i s_i+T_0+[S_1,T_0]+\tfrac12[S_1,T_*].
$$
A second generator, obtained by dividing each nonzero-frequency part of the second-order terms by its frequency, removes those parts with the same order of error. All these local operators are even and disjoint supports commute. For a sum of bounded finite-range terms of strength $b$ and a generator of local strength $s$, the norm of each fixed-order nested commutator of order $k$ is bounded by $C_k V b s^k$ because only connected overlapping supports contribute. The integral remainder for unitary conjugation preserves the norm bound on the final nested commutator. This proves the claimed uniform remainder for both transformations. The generators commute with total charge. Denote the surviving second-order term by $B_0$. The frequency-zero part of $[S_1,T_0]$ vanishes.

The short-range frequency-zero terms obey the quadratic-form estimates
$$
 \pm T_0\le Cg_0 D,\qquad
 \pm\left(B_0+(t^2/v)\sum_i s_i\right)\le C(g_0^2/v)D .
 \tag{7}
$$
For detail, group terms on overlapping bonds by a translation-covariant anchor and average over spin flip and lattice symmetries. Take a fixed ball containing each anchored support, its interaction neighbors and an exterior collar on both binary graphs of (4). If that ball matches a pure reference, $T_0$ cannot make a legal energy-preserving hop. A two-hop term of frequency zero cannot change such a patch off diagonally because the unchanged collar fixes both binary components, and every disagreement inside would raise the energy from zero local defects. On the clean patch the diagonal element of $\tfrac12[S_1,T_*]_0$ is $-\sum_m |T_{m0}|^2/(E_m-E_0)$ per anchor, by the definition of $S_1$. Only undoing the virtual move contributes. Its value per site is $-t^2/v$ on either Néel background and zero on the other two. Translation and spin flip give the same anchored value on the two parity sublattices. Consequently each Hermitian difference in (7) annihilates a clean local column and its row, and is bounded above and below by its local norm times the projection on a bad patch. Each bad patch implies at least one broken bond in a bounded ball. Summing these projectors costs at most $CD$ as in (4). This proves (7) without any assumption about the density of walls in a trial state.

For $g_0/v$ small, the positive term $vD/2$ absorbs both error forms in (7). The remaining diagonal term is $-(U/2+t^2/v)\sum_i s_i$, whose minimum per site is $\min(0,-U/2-t^2/v)$. Evaluating the transformed Hamiltonian in the classical vacuum or Néel product gives the matching upper estimate in (6). The same reasoning at fixed $N=V$ uses the product Néel vector or macroscopic vacuum/filled regions (whose boundary contribution per site vanishes). Thus
$$
 \left|e(1,U)-\min(-2v+U/2,-2v-t^2/v)\right|
 \le Cg_0^3/v^2 .
 \tag{8}
$$
As a direct check at $U=0$, tile horizontal nearest-neighbor dimers. Put one up electron in the orbital $(\cos\theta,\sin\theta)$ of each even–odd dimer and one down electron in $(\sin\theta,\cos\theta)$. There is exactly one electron of each spin per dimer. With $x=\sin(2\theta)$ the energy per site is $-2v+vx^2-tx$. Inter-dimer and diagonal hopping expectations vanish, including at the boundaries of the dimer cells. At $x=t/(2v)$ this is $-2v-t^2/(4v)$. Thus partial filling can strictly beat the vacuum/filled interpolation even at the finite couplings of the response calculation. This trial alone does not prove which partial-filling phase wins.

## 4. Density jumps, fixed number and order

Write $e_0=0$, $e_2=-4v+U$ and $e_1=e(1,U)$. The small-parameter phase theorem supplies a minimizing state at every $\mu$ near $-2v$ whose reference density is $0,1$ or $2$. Its energy in its own charge sector must equal the canonical infimum there. Conversely definite-number states at each of these densities are admissible grand competitors. We therefore have the exact lower envelope
$$
 f(\mu,U)=\min\{0,e_1-\mu,e_2-2\mu\}.
 \tag{9}
$$
The possible crossings all lie inside the small-parameter range by (8). At its lower and upper edges the stable phases are vacuum and filled. Monotonicity of $N$ as conjugate to $\mu$ and the endpoint densities extend their stability beyond this region. At a strict lower or upper branch there is no other periodic equilibrium state, by the completeness argument. At a nondegenerate density-one branch the two orientations have the same energy and form the complete set of extremal periodic phases.

To decide which branches meet, set $g(U)=e_2/2-e_1\ge0$. A macroscopic mixture at half filling gives nonnegativity. The function is convex and nondecreasing because $e_1$ is an infimum of linear functions of $U$, and any half-filled state has $0\le V^{-1}\langle\sum d_i\rangle\le1/2$. Equivalently $-g(U)=f(\mu_*,U)$ is the infimum of affine functions with slopes $-\langle\sum s_i\rangle/(2V)$. Whenever $g>0$, (9) forces a density-one minimizing phase at the center. Local closeness to a Néel reference gives $\langle\sum s_i\rangle/V>2/3$ there. Testing this same state at a larger $U$ gives $g(U')\ge g(U)+(U'-U)/3$ for $U'>U$ within the interval. Equation (8) places $g(U)$ within $C t^3/v^2$ of $\max(0,U/2+t^2/v)$. Above $-2t^2/v+2Ct^3/v^2$ it is positive. If it were positive below $-2t^2/v-4Ct^3/v^2$, the slope bound would violate the upper error at $-2t^2/v$. Since $C_U>2$ the interval includes both tests for small $a$. This proves existence, uniqueness of the onset, and (3). Beyond the onset there is no second return to zero. For $U\lt U_c$ the central coexistence point cannot have a stable Néel label, which would force a positive slope at once by the same test inside the flat interval. Compactness of the stable Néel states as $U\downarrow U_c$ and the uniform clustering and doublon bounds supply the two additional labels there. In particular the critical point involves three distinct densities and four distinct oriented bulk states. The assertion about two jumps or one follows by drawing the lower envelope (9), with the error on each transition from (8).

For the canonical conclusion, each state of density $n$ minimizing on an affine segment also minimizes the grand energy at the segment's slope, by convex duality. Conversely convex mixtures of the coexisting labeled phases with the indicated density attain the affine value. This last statement also holds in the exact-number thermodynamic definition. Choose blocks of even side $\ell$ with $1\ll\ell\ll L$. A finite Néel reference with zero-temperature imaginary-time projection on a block gives an exact-charge vector of one electron per site on average, with bulk energy approaching $e_1$ in a stable orientation. The other two vectors have zero or two electrons per site. Combine such vectors in the required volume fractions. Use $o(V)$ sites to correct the rounding to the desired integer $N$. Each block state has definite number and its density matrix is even, so disjoint blocks give a well-defined product on the fermionic algebra. Removing inter-block terms and adjusting the residual strips costs $O(V/\ell+\ell L)$ in norm, with constants depending on the fixed couplings. This supplies the canonical upper bound, with the lower bound furnished by (9). Phases with different density generate a constant term in a long-distance charge correlator, but no Bragg signal at a fixed nonzero $q$. The only periodic microscopic density pattern of a selected Néel phase resides in spin. The local charge-two tests from Section 1 vanish in every periodic equilibrium mixture by Section 2. This proves the advertised fixed-density discrimination for all noninteger fillings, including $n=0.8$ and $7/8$. Domain shape or barrier kinetics at a boundary are separate questions.

## 5. Tests at the reported couplings

The small parameter in the proof of the phase diagram has no certified numerical radius as large as $t/v=1/5.9$. At these separate, explicit parameter points there are nonetheless exact reservoir and fixed-density checks.

**Reservoir convention.** For $U=0$ write $N_h=2V-N$ and let $E_F=(-4v-2\mu)V$ be the grand energy of the completely filled state. The bond inequality $2n_{i\uparrow}n_{j\downarrow}\le n_{i\uparrow}+n_{j\downarrow}$ and the zero trace of the hopping matrix imply
$$
 K_\mu-E_F\ \ge\delta N_h,\qquad
 \delta=2v+\mu-(4t+4|t'|).
 \tag{10}
$$
The last term bounds the one-hole hopping norm from above in magnitude where needed. The hole kinetic energy is at least $-(4t+4|t'|)N_h$. Thus $\delta>0$ implies a unique full-band ground state and a uniform gap to every sector with holes. The same bound survives Peierls phases by the one-particle row sum, so the zero-temperature twist response vanishes. The wavevector of a putative pair does not enter this argument.

The thermal prediction is also restrictive. For $0\lt s\lt \delta$, trace in fixed-hole sectors of dimension $\binom{2V}{h}$ and use the filled state in the denominator. Jensen's inequality gives
$$
 {\langle N_h\rangle_\beta\over V}\le
 {2T\over s}\log(1+e^{-(\delta-s)/T}),\qquad
 K_{aa}^{\rm em}\le (2t+4|t'|){\langle N_h\rangle_\beta\over V}.
 \tag{11}
$$
The first inequality follows by bounding $\langle e^{sN_h/T}\rangle$ by $(1+e^{-(\delta-s)/T})^{2V}$. The second inequality also bounds the *static, long-wavelength* response used in Wang et al.'s Methods. To see this before taking either limit, apply on every hopping bond from $i$ to $j$ the small Peierls phase formed by the real and imaginary quadratures of the plane wave polarized in direction $a$. Their complex link form factor is $\ell_{ij}=(r_j-r_i)_a\int_0^1 e^{iq\cdot(r_i+s(r_j-r_i))}\,ds$. The squared quadratures add to $|\ell_{ij}|^2\le |(r_j-r_i)_a|^2$. With unit plane-wave normalization the diagonal static kernel at $q$ is the sum of the two real free-energy curvatures per site. At $q=0$ the sine probe vanishes and the cosine probe gives the uniform twist. Each real curvature subtracts a nonnegative Duhamel variance. Summing the two diamagnetic terms leaves a one-body hopping matrix with zero trace and row sum in absolute value at most $2t+4|t'|$, from the two axial and four diagonal neighbors. On a sector with $h$ holes its second quantization has expectation at most $h(2t+4|t'|)$, since the fully occupied trace is zero. This proves (11) uniformly on the finite torus and at all allowed probe momenta. It therefore applies when the static thermodynamic transverse limit is taken at $q\to0$. For $T\lt \delta$ set $s=T$ on the right in (11) and use $\log(1+x)\le x$. [Static response convention in the original Methods](https://arxiv.org/html/2506.13631#S4.SS4)

Wang et al. write their Figure 1 in the grand-canonical variables $x=-V_1/t=v/t$ and $y=-\mu/t$. Its plotting region has $5.5\le x\le6.7$ and $-1\le y\le1$. With $\mu$ the chemical potential in the printed Hamiltonian and $t'=0.3t$, (10) gives $\delta/t\ge4.8$ everywhere in that rectangle. The final article's Figures 2 and 4 use $(x,y)=(5.9,0.4)$ and $(5.8,0.5)$, respectively. At $T/t=0.128$ the exact upper bounds on $K_{aa}^{\rm em}/t$ are $1.61\cdot10^{-20}$ and $1.67\cdot10^{-19}$. The corresponding *unnormalized* positive transverse entries in the released files are $0.2028174$ and $0.2047900$. The discrepancy is insensitive to any fixed charge-normalization factor. The zero-temperature state of this literal grand Hamiltonian contains no holes to carry a current. The response arrays characterize a pairing solution of a different filling or a restricted energy functional.

**Effective chemical potential and the original figure data.** In a uniform spin-balanced Hartree treatment the nearest-neighbor term shifts the free dispersion. At density $n$, $\mu_{\rm eff}=\mu_{\rm bare}+2vn$. A nonuniform spin or density field gives site-dependent potentials. Wårdh and Granath explicitly absorb a uniform normal contribution into $\mu$ in a fixed-number calculation. Equation (10) must use the bare coefficient. A figure drawn in $\mu_{\rm eff}$ alone does not fix that coefficient unless the density and the reference prescription are supplied.

A second check uses just the author's own phase boundary and holds for either interpretation of the axis. The six active samples $(x,y)$ of the first-order line in the released Figure 1 code are
$$
 (5.5,1),\ (5.75,0.75),\ (5.95,0.5),\
 (6.18,0),\ (6.3,-0.5),\ (6.4,-1).
$$
The code requests a quadratic interpolating spline and draws 100 sampled values. The spline crosses $y=0.4$ at $6.01228660\lt x\lt 6.01228661$ and $y=0.5$ at $x=5.95$ exactly. Linear interpolation along the displayed polyline gives $6.01226924$ and $5.94997843$, respectively. At these two ordinates the uniform BCS region lies to the left of the first-order line. Both caption points lie on its uniform side. The Fourier-space response about a chosen PDW branch can still be computed there. A branch calculation alone cannot assign it the lowest free energy. The author repository identifies the second response with the filename fig3. It became Figure 4 in the journal. The independent certificate uses the raw data, not the normalization of the plotted differences. [Author code and figure data at a fixed revision](https://github.com/KernelW/arxiv2506.13631/tree/984eae099f0afbaaf15bcaedb31cfd7b82d214be)

**Fixed density at the numerical couplings.** A simple bound distinguishes homogeneous fermionic Gaussian competitors from the unrestricted thermodynamic minimum. For the general version write $p_{i\sigma}=\langle n_{i\sigma}\rangle$, $a_k=p_k(1-p_k)$, $\gamma_{kl}=\langle c_l^\dagger c_k\rangle$, and $F_{kl}=\langle c_k c_l\rangle$, with $k=(i,\sigma)$. For $i\uparrow,j\downarrow$ define
$$
 C_{ij}=\langle n_{i\uparrow}n_{j\downarrow}\rangle
  - p_{i\uparrow}p_{j\downarrow}+|\gamma_{i\uparrow,j\downarrow}|^2
  -|F_{i\uparrow,j\downarrow}|^2.
$$
Let $E=\langle H\rangle$ and $e_{\rm sep}=-2vn$ be the energy density of a macroscopic vacuum/filled trial at $U=0$. This names a trial, even where a competing antiferromagnet does better. The following inequality holds for any state of mean electron density $n$,
$$
 {E\over V}-e_{\rm sep}\ge {3v\over2V}\sum_k a_k+
 {v\over2V}\sum_{i,j\sim i}(p_{i\uparrow}-p_{j\downarrow})^2
 -{4t^2+4t'^2\over v}-{v\over V}\sum_{i,j\sim i}C_{ij}.
 \tag{12}
$$
Indeed the diagonal bookkeeping identity is $2N_{\rm av}-\sum_{i,j\sim i}p_{i\uparrow}p_{j\downarrow}
=2\sum_k a_k+\tfrac12\sum_{i,j\sim i}(p_{i\uparrow}-p_{j\downarrow})^2$. For any positive fermionic state its generalized one-particle covariance is a positive contraction, by the anticommutation relations applied to an arbitrary linear combination of creators and annihilators. Thus $\sum_{\ell\ne k}|\gamma_{k\ell}|^2+\sum_\ell |F_{k\ell}|^2\le a_k$. Since $F$ is antisymmetric, its sum restricted to directed unlike-spin neighbor pairs uses at most half the total squared norm. The normal exchange in the energy has favorable sign. Complete the square in $(v/2)\sum_{k\ne\ell}|\gamma_{k\ell}|^2+\operatorname{Tr}(T_1\gamma)$, where $T_1$ is the one-electron hopping matrix with $\operatorname{Tr} T_1^2/(2V)=4(t^2+t'^2)$. The result is (12). For a quasifree state Wick factorization sets $C_{ij}=0$. In a true fixed-number state $F$ vanishes and $C_{ij}$ can contain correlations characteristic of pairing. Thus (12) is a density and correlation requirement for the interacting state, rather than a Wick assumption about it.

There is an especially strong, convention-independent consequence at the actual couplings. Suppose the state has constant *local* populations $p_{i\uparrow}=p_{i\downarrow}=p$, $0\lt p\lt 1$, and is quasifree. No assumption is made on the spatial profile of its bond pairing or kinetic coherence. The hopping expectation obeys $E_T/V\ge-2\min(Ap,B(1-p))$, with $A=2.8t$ and $B=5.2t$ the two band edges measured from zero. This follows in the particle and hole pictures. Since $\min(Ap,B(1-p))\le(A+B)p(1-p)$, dropping the nonnegative squared normal coherence from the covariance budget gives
$$
 E/V-e_{\rm sep}\ \ge\ (3v-16t)p(1-p)>0
 \quad\text{throughout }5.5\le v/t\le6.7.
 \tag{13}
$$
Any Gaussian trial of this local density, including states with a phase-modulated anomalous expectation, loses by a strictly extensive energy. For spatially varying but locally balanced $p_i$, (12) trades the site variance of the density against a positive gradient cost. For example, if $p_i$ is a stripe profile of period $P$ along $x$ and constant in $y$, the two positive terms are at least $v\min(3,2-2\cos(2\pi/P))\,\bar p(1-\bar p)$ per site. Use the discrete Fourier Poincaré bound and $\operatorname{Var}p_i\le\bar p(1-\bar p)$. Global spin balance alone would incorrectly include the Néel product as a locally balanced state. Projecting a Gaussian pairing state onto an exact particle number can change its higher correlations. Equation (13) compares energy at fixed mean density, and (12) is available directly in each exact-number sector.

Finally consider the true two-particle threshold near either end at $\mu=-2v$, where the two saturated grand energies coincide. A pair of electrons gains at most one attractive bond. Its total kinetic energy is at least $-5.6t$. Two holes give an analogous kinetic bound $-10.4t$ and the same single mutual bond. Their grand excitation energies above the corresponding saturated product are at least $3v-5.6t$ for two electrons and $3v-10.4t$ for two holes. Both are positive in the whole plotted coupling interval. An onset of a dilute gas of isolated charge-two bound objects is preempted by a collective competitor on either side. The exact half-filled dimer trial has still lower grand energy at the center. These finite-coupling tests allow correlations and onsite occupations as stated. They do not assert the controlled strong-coupling classification at these values of $v/t$.

## 6. Comparison and limits

The two predictions of the phase theorem are fixed-density ones. In the strong-attraction regime the order in the middle phase is staggered *spin*, and off-center densities occur by changes in bulk volume fractions rather than condensation at a stripe wavevector. The diagonal next-neighbor hopping makes the band closer to that in the numerical proposal, but has no second-order virtual hop in the Néel reference. Quantum hopping therefore creates a plateau on the small scale $t^2/v$ even though the classical energy penalizes a defective bond on the scale $v$. The three-density meeting at negative onsite $U$ explains which phases are actually available to the canonical ensemble.

Loder, Kampf and Kopp studied finite-momentum pairing in a fixed-density variational treatment. Wårdh and Granath corrected the reported threshold and documented a chemical-potential convention. Loder and collaborators also retained magnetic and density Hartree channels for an opposite-spin near-neighbor attraction. They found a competing antiferromagnetic regime, and a subsequent treatment discussed strong-coupling phase separation. These studies anticipate the physical competitors. Our result fixes the thermodynamic phases and coexistence densities including finite hopping, for all charge densities in the proved regime, supplies a controlled leading coefficient and locates the switch at weak onsite attraction. Neither our result nor those comparisons exclude a PDW in other Hamiltonians. In particular Xu and collaborators obtain evidence for partially filled stripes and superconductivity for a *repulsive* doped Hubbard model by combining quantum Monte Carlo and density matrix renormalization methods. The sign, structure and competition of the interactions matter to that distinction.

**References and source access.** Original theorem statements and model papers are identified below. The quantitative points are reproduced from the public author deposit. These sources do not establish that a specific cuprate has the density interaction (1).

1. C. Borgs and R. Kotecký, *Low Temperature Phase Diagrams of Fermionic Lattice Systems*, Commun. Math. Phys. **208**, 575–604 (2000), especially Theorems 3.1, 3.2 and 3.4, Lemma 3.3. [Article](https://doi.org/10.1007/s002200050002).
2. N. Datta, R. Fernández and J. Fröhlich, *Low-temperature phase diagrams of quantum lattice systems. I. Stability for quantum perturbations of classical systems with finitely-many ground states*. [Article](https://doi.org/10.1007/BF02179651) and [full text](https://webspace.science.uu.nl/~ferna107/papers/pirogov.pdf). J. Fröhlich, L. Rey-Bellet and D. Ueltschi, *Quantum lattice models at intermediate temperatures*, Theorems 3.1, 4.1, 5.1. The spin-independent extended Hubbard example there has a distinct temperature and interaction regime. [Full text](https://arxiv.org/abs/math-ph/0012011).
3. K. Wang, Q. Chen, R. Boyack and K. Levin, *Anomalous superfluid density in pair-density-wave superconductors*, npj Quantum Materials **11**, 13 (2026). [Article](https://doi.org/10.1038/s41535-025-00843-7) and [author repository](https://github.com/KernelW/arxiv2506.13631/tree/984eae099f0afbaaf15bcaedb31cfd7b82d214be).
4. F. Loder, A. P. Kampf and T. Kopp, *Superconducting state with a finite-momentum pairing mechanism in zero external magnetic field*. [Author manuscript](https://arxiv.org/abs/0907.4345). J. Wårdh and M. Granath, *Effective model for a supercurrent in a pair-density wave*, especially Appendices A and B for fixed filling and the normal shift. [Author manuscript](https://arxiv.org/abs/1703.03781).
5. F. Loder, S. Graser, A. P. Kampf and T. Kopp, *Mean-field pairing theory for the charge-stripe phase of high-temperature cuprate superconductors*. [Article](https://doi.org/10.1103/PhysRevLett.107.187001). The related extended stripe calculation is [Modeling of superconducting stripe phases in high-Tc cuprates](https://doi.org/10.1088/1367-2630/13/11/113037).
6. H. Xu and collaborators, *Coexistence of superconductivity with partially filled stripes in the Hubbard model*, Science **384**, eadh7691 (2024). [Article](https://doi.org/10.1126/science.adh7691).

## 7. How warm can the two density jumps be?

The zero-temperature splitting is small compared with the energy needed to violate a bond. The two scales have different consequences in the Gibbs ensemble. Write $x=\mu+2v$, $j=t^2/v=va^2$, $U=h=0$, and denote the grand free energy per site at temperature $T>0$ by $f_T$. Put
$$
 m(x)=\min(0,-x-j,-2x),\qquad
 R(a,T)=Cva^3+4T\log(1+e^{-v/(4T)}).
 \tag{16}
$$
Here and below the constant is independent of volume. Fix $K>8$. For all sufficiently small $a>0$, uniformly for
$$
             0\lt T\le \frac{v}{K\log(1/a)},
 \tag{17}
$$
there are exactly two transition chemical potentials in a fixed small neighborhood of $-2v$. They satisfy
$$
 \mu_-(T)=-2v-j+O(R),\qquad \mu_+(T)=-2v+j+O(R).
 \tag{18}
$$
Between them the two spin-reversed Néel phases are the extremal periodic equilibrium states. On either outer side within this neighborhood the extremal periodic state is the thermal dilute or dense phase. At each transition one outer phase coexists with both Néel orientations. For every fixed $0\lt \eta\lt 1/8$ one can choose the small-coupling interval in (17) so that the densities of the three types are within $\eta$ of $0,1,2$. Each jump has size at least $1-2\eta$.

In particular the interval (17) contains temperatures with $T/t\to\infty$ and $T/j\to\infty$, even as its relative boundary error $R/j$ vanishes. At positive temperature density varies within a single phase. The width (18) measures the separation of *first-order jumps* and makes no prediction about dc transport.

**The free-energy comparison.** The rotations in Section 3 commute with total number. In the rotated frame, (7) and its defect estimate on $T_0$ leave, for small $a$,
$$
 H'\ \ge\ \tfrac v4 D-j\sum_i s_i-xN-CVva^3
 \ \ge\ \tfrac v4 D+Vm(x)-CVva^3.
 \tag{19}
$$
All energies in this display are grand energies. On the two connected equality graphs one root bit per graph and the set of disagreeing edges determine at most one configuration. There are $4V$ edges altogether. Consequently $\mathrm{Tr}\,e^{-vD/(4T)}\le4(1+e^{-v/(4T)})^{4V}$. The min–max principle applied to (19) bounds the quantum partition function even though the remainder does not commute with $D$. The reverse free-energy inequality uses the three rotated-back reference vectors in the Gibbs variational principle, each of which has zero entropy. Their energies agree with the corresponding onsite planes up to $CVva^3$. These estimates give
$$
                   |f_T(x)-m(x)|\le R(a,T).
 \tag{20}
$$
The two-bit prefactor contributes $T\log4/V$ before the thermodynamic limit. In (17), the thermal term divided by $j$ is at most $4a^{K/4-2}/[K\log(1/a)]$. This quantitative comparison controls the transition positions although the smooth within-phase densities themselves need not be computed.

**Identifying the jumps.** At positive temperature Borgs and Kotecký construct the stable periodic Gibbs states in Theorem 3.1(ii), prove uniform exponential equal-time clustering in (iii), and establish local closeness to their reference patterns in (iv). For completeness at fixed positive temperature use Fröhlich, Rey-Bellet and Ueltschi, Section 3 (the tangent-functional phase rule) and Theorem 4.1 (its almost-diagonal finite-state hypothesis). The two-bit colors on doubled cells have the Peierls gap of Section 2, and the three fields $x,U,h$ make the three classical branch differences independent. The nearly diagonal, finite-range even hopping is small in their interaction norm. The finite-temperature simplex in that theorem consists of the branches attaining the minimum free energy. Equivalently, both finite-temperature phase constructions write the same $f_T$ as a minimum of smooth branches whose gradients in the unfolding fields are close to four distinct affinely independent classical gradients. The superdifferential of either minimum is the convex hull of the active gradients, so the two constructions give the same number of extremal branches. The pinned Gibbs limits of Borgs and Kotecký are equilibrium states. Changing the spatial boundary affects finite-box free energy by at most a surface term. Clustering makes each extremal under doubled-cell translations, and their local reference probabilities distinguish the labels. Thus they exhaust the simplex. The spatial period reduction in Section 2 uses only clustering and positivity, so it applies to these Gibbs states for any fixed finite period. Choose the fields in the validity neighborhood of the phase rule and then $a,T/v$ small enough that a pure label's site density is within $\eta$ of its reference density.

The concave function $f_T(x)$ has supergradients equal to minus the equilibrium densities. If the interval of radius $8R$ around $x$ stays on one linear piece of $m$, the left and right secants in (20) put every such density within $1/4$ of that piece's integer density. Every stable label there must belong to the matching type, since its individual density is within $\eta$ of its own integer. Near $x=-j$ only the dilute and Néel types can occur, by monotonicity between the single-type intervals on either side. The dense type has density too high. The same argument interchanged applies at $+j$. A type of lower density cannot be stable anywhere to the right of a point occupied by the higher-density type. Closedness of the stable label sets gives exactly one boundary in each layer, with both types present at it. The spin flip ties the two Néel orientations. This proves (18), including first-order jumps and their multiplicities.

Write $n_\ell\lt n_r$ for the *actual* two coexisting densities at either boundary. Both Néel orientations have the same density. For any $n_\ell\lt n\lt n_r$ the canonical weights of the low and high density types are
$$
          w_\ell=\frac{n_r-n}{n_r-n_\ell},\qquad
          w_r=\frac{n-n_\ell}{n_r-n_\ell}.
 \tag{21}
$$
At positive temperature every equilibrium density lies strictly between zero and two. An equilibrium of density zero or two would be exactly the saturated product state. A diagonal product state with a density $p$ of independent thermal particles of one spin, or one-spin holes in the filled band, changes its energy by $O(p)$ and gains single-site entropy $-p\log p-(1-p)\log(1-p)$. This lowers the free energy for small $p$. There is also no affine open interval of $f_T$ at finite $\mu$. Otherwise an invariant Gibbs minimizer at an interior point would attain the affine function throughout that interval by the variational principle. It would be a $\beta$-KMS state for two different reservoir chemical potentials on the full CAR algebra. In its GNS representation the modular automorphism group is fixed by the state, so both dynamics would coincide there. The CAR representation is faithful. The two grand dynamics differ by a nontrivial charge rotation, as seen already on any pair annihilator. This contradiction uses the grand equilibrium on the full field algebra, where charged probes exist. Thus the one-sided Néel densities at the two transitions are strictly ordered. Exact half filling at an isolated point is compatible with this conclusion.

**Passing to the canonical ensemble.** On finite even tori take exact-number density matrices, with $N/V\to n$, and minimize energy minus $T$ times von Neumann entropy per site. The Legendre lower bound is $f_T(\mu)+\mu n$ at any supporting $\mu$. It is attained in the bulk by the mixture (21). One explicit recovery uses finite-box restrictions of the two Gibbs states in macroscopic proportions. Tile with disjoint large blocks and take the tensor product of their even, number-invariant restrictions. The boundary energy is of relative order the inverse block side. Entropy adds, and block entropies per site approach their mean entropies. At fixed block size the total charge of the product concentrates at its mean as the number of blocks goes to infinity. Resolving the product into exact total charge sectors costs at most $\log(2V+1)$ in entropy. Outside the typical sectors the probability tends to zero, and the free energy per site is bounded. Hence some typical sector attains the same upper bound to vanishing error. For prescribed numbers, leave a small fraction of sites in reserve so that a sector typical at the desired density on the other sites can be completed to the exact number on this fraction since $0\lt n\lt 2$. Filling the reserve costs at most its volume times a fixed constant and its boundary cost. First take the volume to infinity, then send the block size to infinity and the reserve fraction to zero. The same procedure at $T=0$ uses only energy. Conversely, translation averaging a finite torus state increases entropy by at most $\log V$. Subadditivity on disjoint blocks gives upper semicontinuity of the entropy density at a local limit of the averaged sequence. Its free-energy density therefore attains the supporting grand minimum, so the bulk classification applies to *every* such limiting sequence.

## 8. Exact thermal selection coefficient at fixed temperature

There is complementary information in the order of limits in which the temperature in units of $v$ is fixed first. Write $b=v/T$, $b_c=2\log(1+\sqrt 2)$ and fix $b>b_c$. At $t=x=0$ the two relabeled Ising layers both have coupling $b/4$ and spontaneous magnetization
$$
 m_b=[1-\sinh^{-4}(b/2)]^{1/8}.
$$
Call the dilute, Néel and dense sign choices $E,A,F$. Their densities are $1-m_b,1,1+m_b$, respectively. In this section $f_{b,t}(x)$ denotes $f_T(\mu=-2v+x)$ with the hopping specified by $t$ and $t'/t=0.3$. Uniformly on bounded sets of $y$,
$$
 \lim_{t/v\to0^+}\frac{f_{b,t}(y t^2/v)-f_{b,0}(0)}{t^2/v}
   =-\max_{q=E,A,F}\{A_q(b)+y n_q(b)\}.
 \tag{22}
$$
The two corners of this limiting function are at $y=\pm d(b)$. The displacement is a strictly positive *explicit* function throughout the classical ordered regime,
$$
\begin{split}
 d(b)&=2m_b\int_0^b G_b(\tau)^2\,d\tau,\\
 G_b(\tau)&=c_4\frac{\sinh(b-2\tau)}{\cosh b}
              +c_2\frac{\sinh((b-2\tau)/2)}{\cosh(b/2)},\\
 c_4&=\frac{2\tanh(b/2)-1}{2\tanh(b/2)-\tanh b},\qquad
 c_2=\frac{2(1-\tanh b)}{2\tanh(b/2)-\tanh b}.
\end{split}
 \tag{23}
$$
In particular $d(b)\to1$ as $b\to\infty$, and $d(b)\sim C_{\rm I}(b-b_c)^{1/8}$ as $b\downarrow b_c$, with $C_{\rm I}=2(2\sqrt2)^{1/8}\int_0^{b_c}G_{b_c}^2\,d\tau>0$. For each fixed sufficiently large $b$, the actual transitions of the weak-hopping model obey
$\mu_\pm=-2v\pm d(b)t^2/v+o_b(t^2/v)$. The density jump at either transition tends to $m_b$. At temperatures closer to the classical critical point (22) is a theorem about the limiting free energy. It does not locate the critical point of the model at finite hopping. In particular the exponent above is defined by taking the hopping limit **first**.

![Weak-hopping displacement as a function of temperature, with the one-eighth limiting power near the classical Ising temperature.](thermal-selection.svg)

*Figure 1.* Both limiting corners have displacement of magnitude $d$. The right panel resolves its decrease close to $T_{\rm I}=v/b_c$. For $v/T=2$, equation (23) gives $d=0.830299$. Actual finite-hopping jumps are established in the low-temperature regimes specified above.

**Reduction to a classical directional derivative.** Put $\beta=1/T$, $W=T_{\rm hop}/t$. At fixed $b\lt \infty$ the diagonal matrix elements in the occupation basis have the uniform expansion
$$
 -\beta^{-1}\log\!\left[e^{\beta E_\xi}
  \langle\xi|e^{-\beta(H_0+tW)}|\xi\rangle\right]
 =-t^2\!\!\sum_{\xi'\sim\xi}|W_{\xi'\xi}|^2 I_\beta(E_{\xi'}-E_\xi)
     + O_b(Vt^3/v^2),\quad
 I_\beta(\Delta)=\int_0^\beta(1-s/\beta)e^{-s\Delta}\,ds .
 \tag{24}
$$
The sum is over allowed single hops with their actual amplitudes. Each summand uses only its bond and the neighbors of its endpoints. To verify the uniform remainder, rescale energies by $v$. An interaction-picture hopping bond at imaginary time $0\le s\le\beta$ has a fixed enlarged support and norm bounded by $C e^{Cb}$, since the diagonal terms outside its adjacent bonds commute with it. Expand the time-ordered exponential with the $1/k!$ symmetrized time integral. Products on disjoint enlarged supports factor in the occupation product state since these are even operators and disjoint even subalgebras commute. Connected sets of bond events thus form an abstract hard-core polymer gas. For $k$ labeled events in a connected component containing a specified site, choose its root event in at most $Ck$ ways and a labeled spanning tree in at most $k^{k-2}$ ways for $k\ge2$. Once the root bond is chosen, each child bond touching its parent's enlarged support has at most $C$ choices, repetitions included. After time integration the activity sum per root, including an exponential weight for the support of at most $Ck$ sites, is bounded by $(C_b |t|/v)^k k^{k-1}/k!$, with constants enlarged for $k=1$. For small complex $t/v$ the usual hard-core polymer criterion gives an analytic log bounded by $C_b V$, uniformly in $\xi$ and the torus. Cauchy's estimate gives the stated third-order remainder. The first Taylor coefficient vanishes. At degree two a hop must be undone, which gives $I_\beta$ including its continuous value at $\Delta=0$. The factor $e^{\beta x N_\xi}$ is exact because $W$ conserves $N$.

It follows from (24) that the grand free energy differs by $O_b(t^3/v^2)$ per site from that of a *classical* perturbation of $H_0$ by $-j$ times a bounded local function per site (including $y n_i$). For the directional derivative of this classical free energy, evaluate the perturbation in its $j=0$ equilibrium states. More explicitly, these states provide the comparison in one direction. Compactness, upper semicontinuity of entropy density and the variational principle send every sequence of perturbed minimizers to an unperturbed minimizer. The energy of the perturbation is continuous on this simplex. This gives the opposite inequality, and uniformity on compact $y$ follows by the density bound $0\le n\le2$. At zero field the two-dimensional nearest-neighbor Ising Gibbs simplex is the convex hull of the plus and minus states (Aizenman–Higuchi). For the two independent layers the conditional law in a box given both exteriors factorizes. In a joint extremal Gibbs state the exterior tail is trivial. Taking conditional expectations of products and sending the box to infinity gives the product of the marginal expectations. Extremality then forces each marginal to be extremal as well. This justifies the four sign combinations even without assuming a periodic realization of a spin interface. The numbers $A_q$ in (22) are $v$ times the expectations per site of the sum in (24) at these signs.

**Why a square occurs.** In one plus Ising layer let $\sigma_i\in\{-1,1\}$, $H=\sum_{j\sim0}\sigma_j$. Define
$$
 R(s)=\langle {\bf1}_{\sigma_0=1} e^{-svH/2}\rangle_+,\qquad
 P(s)=\langle {\bf1}_{\sigma_0=-1} e^{svH/2}\rangle_+ .
$$
Their arguments are the two costs for flipping the site. An ordinary nearest-neighbor spin hop empties one occupied site and fills one empty site in *different* layers. For the two directions of an unordered spin bond, the statistical factors are $2RP$ for equal layer signs and $R^2+P^2$ for opposite signs. Diagonal hops stay in a single layer. Whole-layer reversal interchanges the two hop directions, so their sum is identical in every sign choice. There are four nearest-neighbor spin bonds per physical site, each of unit hopping modulus in $W$. The conditional Ising law gives $R(s)=P(\beta-s)$, hence
$$
 A_F=A_E,\qquad A_A-A_E
 =4v\int_0^\beta(1-s/\beta)[R(s)-P(s)]^2\,ds
 =2v\int_0^\beta[R(s)-P(s)]^2\,ds .
 \tag{25}
$$
At zero imaginary time their difference equals $m_b>0$, proving strict selection. Dividing by the density difference gives the kink displacement $d=(A_A-A_E)/m_b$.

To evaluate it, set $\tau=vs$, $Q_k=\Pr(H=k)-\Pr(H=-k)$ for $k=2,4$. Conditioning the central spin on its neighbors gives $R-P=\langle\sinh((b-2\tau)H/4)/\cosh(bH/4)\rangle_+$. The identities $\langle H\rangle=4m_b$ and $\langle\tanh(bH/4)\rangle=m_b$ imply $4Q_4+2Q_2=4m_b$ and $\tanh(b)Q_4+\tanh(b/2)Q_2=m_b$. Solving yields $Q_k=m_b c_k$ and $R-P=m_b G_b$, proving (23). The denominator in (23) is positive for $b>0$ by the double-angle identity. $G_b(0)=1$. As $b\to\infty$ the first hyperbolic-sine ratio has two boundary layers with total squared integral tending to $1/2$, as follows by integrating $\sinh^2$. $c_4\to1,c_2\to0$ and the second ratio has bounded squared integral. At $b_c$ the integral is finite, positive and analytic. The critical power follows from the given exact magnetization.

For fixed sufficiently large $b$ the finite-temperature phase theorem applies in the parameter $t/v$. Uniform convergence in (22) and concave secants select the single type on compact scaled intervals inside the three limiting linear pieces. Monotonicity and closedness, as in Section 7, force an actual first-order transition near each kink and no extra transitions in the regular low-temperature neighborhood. Taking $t\to0$ along either boundary, every local limit of a stable label is an equilibrium state of the unperturbed model by the variational principle and upper semicontinuity of the entropy. The clustering bound of Borgs and Kotecký, Theorem 3.1(iii), is uniform on this small-parameter neighborhood at fixed sufficiently large $b$. It passes to the limit and gives ergodicity under the doubled translations. Thus the limit is a single extremal product Ising state, and its local density or staggered moment identifies the label. Their limiting densities give the stated jump heights. The sufficiently small hopping at fixed $b$ can depend on $b$. No uniform extension up to $b_c$ is needed.

## 9. What finite systems must show in scattering

A macroscopic coexistence region has a quantitative signature even if the sequence of finite samples has irregular interfaces. Consider any sequence of exact-number states on even square tori of $V=L^2$ sites, $N/V\to n$, whose energy per site at $T=0$, or free energy per site at positive $T$ in one of the coexistence intervals above, approaches the canonical infimum. Set $n_L=N/V$,
$$
 \delta n_k=\sum_x e^{-ikx}(n_x-n_L),\qquad
 \nu_L=\frac1{V^2}\sum_{k\in(2\pi/L)\mathbb Z_L^2}
        \langle\delta n_k^\dagger\delta n_k\rangle\,\delta_k .
$$
Wavevectors live on the Brillouin torus, and the normalization uses its unit-mass Haar measure for densities below. For either two-density interval, with its true endpoints $n_\ell,n_r$,
$$
 \nu_L \ \rightharpoonup\
 (n-n_\ell)(n_r-n)\,\delta_0+g_n(k)\,dk .
 \tag{26}
$$
Here $g_n$ is the weighted sum of the connected charge structure factors of the two pure types and is a smooth bounded density. At zero temperature with $U=0$ the atom has mass $n(1-n)$ below half filling and $(n-1)(2-n)$ above. Although $\delta n_0$ vanishes identically on each exact-number sector, for arbitrarily small fixed neighborhoods of zero the accumulated nonzero-mode weight tends to the stated mass as the neighborhood shrinks *after* the volume limit. No hypothesis on domain shape enters.

Indeed each Fourier coefficient of $\nu_L$ is the spatially averaged two-point function of the centered charge, by discrete Fourier inversion. Every subsequential local limit of these averages lies in the supporting face by Sections 4 and 7. In each pure type the charge mean is translation independent (spin reversal relates the two orientations), and the connected correlations decay exponentially. Each contribution to the limit is therefore a constant squared mean shift plus a summable connected correlation. The squared shifts average to (26) by (21). The connected correlations are the same for the two reversed orientations. This identifies all coefficients uniquely. Bounded total mass and density of trigonometric polynomials give weak convergence. Circles around zero have zero limiting boundary mass, giving the claimed double limit without assigning a unique diverging domain size.

For a translate of any fixed even local charge-two operator $b_x$, and $B_L(q)=V^{-1}\sum_x e^{-iqx}b_x$, one also has
$$
 \sup_q \langle B_L(q)^\dagger B_L(q)\rangle\to0 .
 \tag{27}
$$
The analogous centered charge expression tends to zero uniformly for $q$ in compact sets away from zero modulo a reciprocal lattice vector. This statement includes non-grid trial wavevectors and sequences of samples that lack any prescribed translation symmetry. To see it, average modulated fields over boxes of side $s$ and then over all box origins. Periodic boundary crossings change the normalized field by at most $C\|b\|s/L$, uniformly in $q$. Operator Jensen's inequality bounds the squared norm in the state by the spatial average of squared local box fields, up to $O_b(s/L)$. For fixed $s$, local convergence after translation averaging is uniform in the modulating coefficients (finitely many matrix elements). In each pure state the $U(1)$ symmetry gives zero pair mean, and summing its exponentially decaying connected correlator bounds a normalized box field's square by $C_b/s^2$. For density there is also the squared uniform mean shift times $|s^{-2}\sum_{x\in[0,s)^2}e^{-iqx}|^2$, which tends uniformly to zero away from the origin. Taking $L$ first proves the claims. This argument permits large correlations at lengths that grow with the sample.

The staggered spin provides a separate check. In either two-type interval its spectral atom at $(\pi,\pi)$, with spin $n_\uparrow-n_\downarrow$, has weight $w_A M_A^2$, where $w_A$ is the total Néel fraction and $M_A$ its staggered moment per site. The two orientations have opposite one-point functions and equal squared moments. The outer phase is spin-flip invariant. Exponential clustering within the extremals leaves only an absolutely continuous connected part. This spin atom and the charge weight accumulating at zero are different scattering signals.

**Sources for the thermal and scattering results.** The competing spin-independent extended Hubbard model at intermediate temperature is treated by J. Fröhlich, L. Rey-Bellet and D. Ueltschi, Theorem 5.1, [original paper](https://arxiv.org/abs/math-ph/0012011). Its density phases follow in an intermediate-temperature regime with continuous internal spin degeneracy. Koma and Tasaki proved general two-dimensional finite-temperature correlation bounds for charged pairs, [original result](https://doi.org/10.1103/PhysRevLett.68.3248). Exponential decay in the phases identified here, the computed thermal displacement and the exact-number scattering law are the additional model-specific results. Our opposite-spin attraction gives discrete Néel order, a computable positive quantum splitting and its critical power in the stated order of limits. The crystalline and thermal phase rules used here follow C. Borgs and R. Kotecký, [original theorem](https://doi.org/10.1007/s002200050002). The polymer logarithm uses R. Kotecký and D. Preiss, [convergence criterion](https://doi.org/10.1007/BF01211762). The Ising inputs are C. N. Yang, [spontaneous magnetization](https://doi.org/10.1103/PhysRev.85.808), and M. Aizenman, [the planar Gibbs simplex](https://collaborate.princeton.edu/en/publications/translation-invariance-and-instability-of-phase-coexistence-in-th/). The $1/8$ exponent of the *Ising magnetization* is classical. The derived observable here is the displacement of the electronic scaled-pressure corners. None of these comparisons requires experimental data.

## 10. Can weak Coulomb repulsion turn the separated charge into a stripe superconductor?

Return to zero temperature and $U=0$, keeping both electronic hopping amplitudes. Vary the range of a weak repulsion in addition to its strength. On an even square torus set $V=L^2$, $a=t/v$, $\rho=\sqrt{\alpha/v}$, $j=va^2$, and $\widehat k=(4\sum_{d=1}^2\sin^2(k_d/2))^{1/2}$. Add the following positive neutralized term to the physical Hamiltonian,
$$
 C_\kappa(n)=\frac{\alpha}{2V}\sum_{k\ne0}
       \frac{n_k^\dagger n_k}{\sqrt{\widehat k^2+\kappa^2}},
 \qquad n_k=\sum_x e^{-ikx} n_x .
 \tag{28}
$$
The unscreened planar $1/r$ tail corresponds to $\kappa=0$. (28) also fixes the short-distance regularization and the zero-mode convention. The parameter $\kappa$ is an inverse screening length in lattice units. This is an explicit variation of (1). The preceding sections concern (1) itself.

Fix $n\in(0,1)\cup(1,2)$, write $u=n-\lfloor n\rfloor$, $\sigma_n^2=u(1-u)$, and take **all** exact-number sequences $n_L=N_L/V\to n$. Write $E_{\alpha,\kappa,L}$ and $E_{0,L}$ for the two ground energies in that same sector, including all spins, and $S_L(k)=V^{-2}\langle n_k^\dagger n_k\rangle$ for $k\ne0$. First take thermodynamic lower/upper limits at fixed couplings, then let $a,\rho$ tend to zero with
$$
                   a^3\ll\rho\ll a^2 .
 \tag{29}
$$
An example is $\alpha/v=a^5$. Number-conserving quantum ground states and mixed states with energy per site tending to their sector ground energy have the following properties. Constants may depend on the density and a fixed local pair field. We also allow translated copies of a fixed finite collection of such fields.

* For $\kappa/\rho\to0$, including zero screening, the canonical excess energy per site has upper and lower bounds of order $v\rho=\sqrt{\alpha v}$. For every error tolerance, two fixed numbers $0\lt c\lt C\lt \infty$ capture, up to that tolerance in the stated limits, the full charge weight $\sigma_n^2$ in the band $c\rho\lt \widehat k\lt C\rho$. In particular a nonvanishing amount of modulation is forced at lengths of order $\sqrt{v/\alpha}$.
* There is a constant $K_0\lt \infty$ such that for $K_0\rho\le\kappa\le1$, the excess energy has the exact leading coefficient
$$
       \frac{(E_{\alpha,\kappa,L}-E_{0,L})/V}{\alpha/(2\kappa)}
          \longrightarrow \sigma_n^2 .
 \tag{30}
$$
For every scale $q_*$ with $a^3\ll q_*\le1$, the charge weight above $q_*$ tends to zero. In particular this holds at any fixed positive multiple of $\rho$. The full weight $\sigma_n^2$ accumulates at smaller wavevectors. The same statement holds along subsequences. Convergence symbols for energies in this section mean that both thermodynamic lower and upper limits obey the stated subsequent coupling limit. No existence theorem for a new long-range thermodynamic limit is needed.
* In the first regime the largest eigenvalue of the physical pair correlation matrix of fixed-range pairs, divided by $V$, is $O_b(\rho)$. In the second it is $O_b(a^3)$. These bounds include arbitrary spatial eigenmodes and all center-of-mass momenta. Thus an order-one charge signal at the emergent scale is compatible only with a parametrically smaller local-pair condensate weight. The unscreened conclusion does not determine whether this band contains a Bragg peak, the domains form stripes, or a weak superconducting condensate survives at a fixed nonzero coupling. The location and character of the change between sufficiently weak screening and the sufficient threshold $K_0\rho$ remain open.

**Controlling a long-range interaction under the electronic rotation.** Let ${\cal U}=e^{S_2}e^{S_1}$ be the two local, number-conserving rotations of Section 3. $S_i$ are sums of bounded-range even generators of local strength $O(a^i)$. For charge $n'_x={\cal U}n_x{\cal U}^\dagger$, there exist edge operators $J_{x,d}$ with $\|J_{x,d}\|\le C a$ and $n'_x-n_x=\sum_d(J_{x,d}-J_{x-e_d,d})$. Indeed each local generator contribution $S_X$ obeys $\sum_{x\in X}[S_X,n_x]=0$. Route these finitely many changes along coordinate paths in a bounded rectangle to one root. Each edge receives only a bounded number of bounded contributions. Integrating their unitary conjugates from time zero to one gives the exact current for the first rotation, with its norm bound, as also for the second. Conjugation of all currents of the first step by the second preserves their norms and the divergence identity. The integrated currents may extend outside the initial paths. Only the uniform norm is used.

For every unit vector, or a purification of a mixed state, vector-valued Parseval and the Fourier divergence multipliers give
$$
 \frac1{V^2}\sum_{k\ne0}
 \frac{\|(n'_k-n_k)\psi\|^2}{\sqrt{\widehat k^2+\kappa^2}}\le C a^2 .
 \tag{31}
$$
Indeed multiplication by the divergence costs at most $\widehat k$ in norm and $\widehat k^2/\sqrt{\widehat k^2+\kappa^2}\le\widehat k\le2\sqrt2$. The unweighted sum has the same $O(a^2)$ bound. In particular the square roots of the dressed and bare Coulomb energies per site differ by at most $C\sqrt{\alpha}\,a$. This step controls a singular multiplier uniformly in the sample size.

In rotated variables and in the exact sector, put $e_{\rm app}(n_L)=-2vn_L-j\min(n_L,2-n_L)$. Let $P_x^{\rm w}$ indicate a doubly occupied site if $n\lt 1$, or an empty site if $n>1$. These are the site occupancies absent from the two neighboring reference densities. Set $d=V^{-1}\langle D\rangle$, $p_{\rm w}=V^{-1}\sum_x\langle P_x^{\rm w}\rangle$, and $c_\kappa=\langle C_\kappa(n)\rangle/V$ in the rotated state. The physical Coulomb energy in these variables uses $n'$. The short-range two-sided defect estimate of Section 3 gives a lower bound, before including the repulsion, of
$$
 e_{\rm app}(n_L)+c v d+2j p_{\rm w}-Cva^3 .
 \tag{32}
$$
Here $\min(n_L,2-n_L)-V^{-1}\sum\langle s_i\rangle=2p_{\rm w}$ exactly for $L$ large. The corresponding upper bound in any product occupation trial keeps $Cvd+2j p_{\rm w}+Cva^3$ instead. The unperturbed energy per site tends to $e_0(n)$ by the short-range canonical result, with $|e_0(n)-e_{\rm app}(n)|\le Cva^3$ uniformly by Sections 3–4. Using (31) and $(z-\delta)_+^2\ge z^2/2-\delta^2$ retains $c_\kappa/2$ on the right of (32), at an additional cost $C\alpha a^2$.

**Trial states at every prescribed number.** In the rotated variables choose product states made from the two adjacent densities, with the same Néel orientation wherever it occurs. For $n\lt 1$ put vacuum on the low sites and a Néel configuration on the high sites. For $n>1$ put Néel and full sites instead. The two reference colors differ in a single binary layer. Let $p$ be an integer of order $1/\rho$, take $L\gg p$, and first fill whole high columns. Choose $M=\lfloor(N_L-\lfloor n\rfloor V)/L\rfloor$ such columns. Partition the cyclic row into consecutive blocks of lengths between $p$ and $2p$. If their endpoints are $s_i$, put $\lfloor M s_{i+1}/L\rfloor-\lfloor M s_i/L\rfloor$ consecutive high columns into block $i$. This puts exactly $M$ high columns on the torus. The discrepancy of the number of high columns on any prefix relative to density $M/L$ is at most $2p+2$. Therefore the one-dimensional column indicator minus its mean is the discrete divergence of a periodic primitive bounded by $2p+2$. Fourier Cauchy–Schwarz, first for the charge and then its primitive, gives $V^{-2}\sum_{k\ne0}|n_k|^2/\widehat k\le Cp$ because the two squared norms with weights $1$ and $1/\widehat k^2$ are bounded by $C$ and $Cp^2$. The remaining fewer than $L$ high sites can be placed in one low column. Its additional squared unscreened seminorm per site is $O(1)$, using $\widehat k^{-1}\le C L$ and Parseval on the modified sites. The total number of broken edges is $O(V/p+L)$. Hence this trial has $d\le C/p+O(1/L)$, $p_{\rm w}=0$, $c_\kappa\le C\alpha p$ for every $\kappa\ge0$. Rotate back to the physical electron variables and apply (31) and (32). This proves an upper bound $Cv\rho+Cva^3+C\alpha a^2+o_L(1)$ on the excess over $E_{0,L}/V$, where at fixed couplings the finite-volume residual tends to zero. The trial geometry is used only for the upper bound.

**A matching lower bound without assuming domains.** Let $W_s$ be the normalized indicator of a lattice box of side $s$, $n^{(s)}_x=(W_s*n)_x$. Integer site occupancy in a fixed sector gives
$$
 V^{-1}\sum_x\langle(n_x-n_L)^2\rangle\ \ge\
  (n_L-\lfloor n_L\rfloor)(1-n_L+\lfloor n_L\rfloor).
 \tag{33}
$$
In fact the left side is this quantity plus $2p_{\rm w}$. These identities apply separately to rotated or physical densities and their respective wrong-site probabilities. On a nearest-neighbor bond, $|n_x-n_z|$ is bounded by the number of broken binary equality edges. Since the charge difference is bounded by two, summing along paths and using Jensen for the box average gives
$$
 V^{-1}\sum_x\langle(n_x-n^{(s)}_x)^2\rangle\le C s d .
 \tag{34}
$$
This is a diagonal operator inequality in expectations for every quantum state, with no assumption on spatial order. The geometric-series formula gives $|\widehat W_s(k)|\le\min(1,C/(s\widehat k))$, hence
$\sqrt{\widehat k^2+\kappa^2}\,|\widehat W_s(k)|^2\le C/s+\kappa$. Parseval bounds the variance of the smoothed density by $2(C/s+\kappa)c_\kappa/\alpha$. The triangle inequality with (33)–(34) shows, as $L\to\infty$,
$$
        \sigma_n^2\le C\big[s d+(s^{-1}+\kappa)c_\kappa/\alpha\big]+o_L(1).
 \tag{35}
$$
For $s$ of order $1/\rho$, $\kappa=o(\rho)$, its right side is controlled by $(vd+c_\kappa)/(v\rho)$. Equations (31)–(32) now give a lower bound $c_n v\rho-Cva^3-C\alpha a^2$ on the excess, with $c_n>0$. (29) absorbs the errors. This excludes an energy cheaper than the domain trial even in an unrestricted electronic Hilbert space. The same estimates show for every minimizing sequence that $d\le C\rho$, $p_{\rm w}\le C\rho/a^2$, and the physical Coulomb energy per site is at most $Cv\rho$.

**Where the scattering weight goes.** At $\widehat k\lt z\rho$ the physical Coulomb bound gives total weight at most $C(z+\kappa/\rho)$. At $\widehat k>Z\rho$, choose $s=\lceil A/(Z\rho)\rceil$ with a fixed $A>2C$ from the geometric-series estimate. Then $|1-\widehat W_s|\ge1/2$ in this region. Equations (34) and (31) show that the physical high-frequency mass is at most $C/Z+O(\rho+a^2)$ for fixed $Z$. The difference between the physical and rotated *local* wrong-occupancy projector has norm $O(a)$, by its first local commutator and unitary integration. Thus its mean tends to zero by (29), and the total physical charge weight tends to $\sigma_n^2$ by (33) and fixed total number. Together these bounds imply, in particular,
$$
 \lim_{Z\to\infty}\limsup_{\substack{a,\rho\to0\\(29),\,\kappa=o(\rho)}}
 \limsup_{L\to\infty}
 \left|\sum_{\rho/Z\lt \widehat k\lt Z\rho}S_L(k)-\sigma_n^2\right|=0 .
 \tag{36}
$$
The limits use canonical near-minimizers as above. At $n=7/8$ the weight is $7/64$. For the unfrustrated model this weight accumulates at zero in the thermodynamic limit by (26). Here the repulsion excludes both smaller and larger scales in the quantified sense.

At fixed $\alpha>0,\kappa=0$ there is a separate exact infrared consequence, without taking (29). For any exact-number sequence with bounded specific Coulomb energy, every limiting centered physical charge diffraction measure $\nu$ satisfies $\int d\nu/\widehat k\lt \infty$, with value $+\infty$ assigned to the integrand at zero. Indeed integrate the continuous truncations $\min(M,1/\widehat k)$ against the finite measures (their zero mode vanishes), pass to the weak limit and then send $M\to\infty$. In particular $\nu(\{0\})=0$ and $\nu(0\lt \widehat k\lt q)=o(q)$ at fixed limiting measure, by integrability near zero. This directly obstructs the macroscopic atom in (26). The rate is not asserted uniform in the joint limit.

**Screening at a sufficiently large multiple of the emergent wavevector.** Use an exact-number minimizing sequence of the unperturbed Hamiltonian for an upper trial. Its physical site variance is $\sigma_n^2+O(a)$ after the thermodynamic limit, since (32) with the unperturbed upper bound implies $p_{\rm w}\le Ca$ in the rotated state, and the local projector changes by $O(a)$. Since the screened multiplier is at most $1/\kappa$, the excess has upper bound $\alpha(\sigma_n^2+Ca)/(2\kappa)$.

For a sharper lower bound write $F(s)=\sum_{\widehat k>s}S^{\rm rot}_L(k)$ for the undressed charge in the rotated state. The box test (34) at side $\lceil A/s\rceil$ gives $F(s)\le Cd/s$ for $0\lt s\le2\sqrt2$ (trivially cap it at the total variance). Summing this inequality over scales gives
$$
 \sum_{k\ne0}\min\{1,(\widehat k/\kappa)^2\}S^{\rm rot}_L(k)
       =\frac2{\kappa^2}\int_0^\kappa s F(s)\,ds\ \le\ C d/\kappa .
$$
The physical and rotated total spectral amplitudes differ in squared norm by $O(a^2)$ as in (31), so inserting any multiplier between zero and one changes their quadratic forms by at most $Ca$ by Cauchy–Schwarz. Since $1-(1+z^2)^{-1/2}\le\min(1,z^2)$, the physical Coulomb energy per site is bounded below by
$\alpha[\sigma_{n_L}^2+2p_{\rm w}-Cd/\kappa-Ca]/(2\kappa)$, where $\sigma_{n_L}^2=\{n_L\}(1-\{n_L\})$. Add (32), subtract the upper trial, and choose $K_0$ large enough that $C\alpha/\kappa^2\le cv/2$ when $\kappa\ge K_0\rho$. The two local occupation and interface costs imply, in thermodynamic upper limits,
$$
                  d+a^2p_{\rm w}\le C(a^3+a\rho^2/\kappa)\le C'a^3 .
 \tag{37}
$$
Here $\rho\ll a^2$ matters. It follows that the physical weight above any $q_*\gg a^3$ is $O(a^3/q_*+a^2)$. The total weight tends to $\sigma_n^2$. Choose $a^3\ll q_*\ll\kappa$, possible since $\kappa\ge K_0\rho$ and $a^3\ll\rho$. Below this frequency the multiplier is $(1+o(1))/\kappa$. The physical short-range energy in the prescribed sector is at least the *exact* $E_{0,L}$, so no perturbation remainder enters its comparison with the screened excess. Inserting the surviving mass into (28) proves the lower half of (30), including when $\alpha/\kappa$ is smaller than the cubic error in the absolute short-range energy. The result determines an energy and an upper scale in momentum. It does not classify the screened domain geometry.

**Charge on windows smaller and larger than the domain scale.** Let $A_R(x)=R^{-2}\sum_{y\in x+[0,R)^2} n_y$. In the weakly screened regime the distribution of a measurement of $A_R(x)$, averaged over the window origin, tends to the two adjacent integer densities with probabilities $1-u,u$ if $R\rho\to0$. This includes windows whose size diverges. In the rotated basis (34) bounds the mean square difference of the block charge and its central site charge by $CRd=o(1)$. These operators are simultaneously diagonal. The local wrong-site probability vanishes, and the exact mean fixes the probabilities of the two remaining occupancies. Summing the divergence used for (31) over a box cancels all its internal edges, so rotation changes the block charge in operator norm by at most $Ca/R$. Uniform polynomial approximation transfers the limiting probability law to the physical measurement. In contrast, if $R\rho\to\infty$, the spatially averaged physical squared deviation from $n_L$ is at most $C[(R\rho)^{-1}+\kappa/\rho]$, by (28) and the Fourier box bound in (35). It tends to zero. The domain scale is thus detectable in the real-space density as well as in the scattering spectrum.

**A bound on every local pair eigenmode.** Let $b_x$ be a translate of a bounded fixed-support charge-two operator, $Q=V^{-1/2}\sum_x u_x b_x$ with $\sum_x|u_x|^2=1$. The maximum of $\langle Q^\dagger Q\rangle$ is the largest eigenvalue of the pair matrix divided by $V$. Surround the support by a fixed larger connected square with an untouched collar. Let $P_x$ project onto configurations having both binary layers constant there. The positive operator $1-P_x$ is bounded by the sum of broken edges in this square, and $\sum_x(1-P_x)\le C_b D$. One has $P_x b_x P_x=0$. Two clean basis configurations connected by a local operator agreeing on the untouched collar must have the same colors throughout the support. Changing its total charge is then impossible.

Split $Q=A+B$ using $b_x=b_x(1-P_x)+(1-P_x)b_x P_x$. Weighted Cauchy–Schwarz gives $\|A\psi\|^2,\|B^\dagger\psi\|^2\le C_b d$. Even terms on disjoint supports commute, and $\sum_{x,y:\,\mathrm{supp}_x\cap\mathrm{supp}_y\ne\varnothing}|u_xu_y|\le C_b$. Consequently $\|[B^\dagger,B]\|\le C_b/V$, hence $\|Q\psi\|^2\le C_b(d+1/V)$. A finite collection of shapes just enlarges the finite overlap constant. For the physical field in rotated variables,
$$
 {\cal U} b_x {\cal U}^\dagger=b_x+[S_1,b_x]+O_b(a^2)
 \tag{38}
$$
in operator norm uniformly in volume. The estimate follows by integrating the second commutator of $S_1$ with $b_x$ and the first commutator of $S_2$ with its local leading part. The displayed two local terms retain charge two and bounded support. Summing the local norm remainder against $u_x/\sqrt V$ costs at most $C_b a^2$ in amplitude. Thus the physical bound is $C_b(d+a^4+1/V)$. Inserting (32)–(37) proves the claims for all eigenmodes. An annular **integrated** charge weight and an upper bound on a pair **eigenvalue** are distinct observables. The momentum-resolved and window statements specify exactly what is inferred from each of them.

**An explicit upper trial and its normalization.** At rational $u$, take $p$ a multiple of its denominator and $L$ a multiple of $p$. A periodic straight slab of width $up$ has $D/V=2/p$. Its unscreened sum in the normalization $V^{-2}\sum_{k\ne0}|n_k|^2/\widehat k$, divided by $p$, tends to
$$
 {\cal F}(u)=\frac1{\pi^3}\sum_{m=1}^\infty\frac{\sin^2(\pi u m)}{m^3}.
 \tag{39}
$$
Indeed the finite sum before division by $p$ is
$(2p^2)^{-1}\sum_{m=1}^{p-1}\sin^2(\pi u m)/\sin^3(\pi m/p)$.
Pair $m$ with $p-m$ and use $\sin(\pi m/p)\ge2m/p$ on the lower half to apply dominated convergence. The leading interface energy is $v/p$. All defect-supported hopping corrections are $O(va/p)$ by Section 3. The physical trial Coulomb seminorm changes only by (31), with resulting energy difference $o(v\rho)$ for $p\asymp1/\rho$. Optimizing $v/p+\alpha p{\cal F}(u)/2$ yields a commensurate-sequence upper coefficient $\sqrt{2{\cal F}(u)}$ for the energy in units of $v\rho$. This provides a normalization check and identifies a trial energy, without asserting optimality of straight stripes.

**Comparison with other frustration mechanisms.** Jamei, Kivelson and Spivak described intermediate charge domains at a putative two-dimensional first-order transition in a coarse-grained theory, [original paper](https://doi.org/10.1103/PhysRevLett.94.056805). In particular, the square-root powers for domain size and energy already occur in the droplet and straight-stripe trials of Ortix, Lorenzana and Di Castro, equations (6)–(8) of their [two-dimensional study](https://doi.org/10.1103/PhysRevB.73.245117). Their subsequent [screening calculation](https://doi.org/10.1103/PhysRevB.75.195107) allows a compressible charged fluid. Our $\kappa$ is a prescribed multiplier in the electronic Hamiltonian. Löw and collaborators also investigated phase competition in a [classical Coulomb lattice model](https://doi.org/10.1103/PhysRevLett.72.1918). The competition between interface and nonlocal energies underlies Cinti and Otto's [interpolation inequalities](https://arxiv.org/abs/1509.01189). Giuliani and Seiringer establish actual periodic stripes for a classical competing-interaction Ising model with a different power-law regime, [original theorem](https://doi.org/10.1007/s00220-016-2665-0). In Hubbard simulations the recent study [Forestalled phase separation as the precursor to stripe order](https://doi.org/10.1038/s41467-025-66563-5) concerns a short-range repulsive model. Arrigoni and collaborators found enhanced finite-distance pairing correlations when adding Coulomb interactions in their numerical extended $t$-$J$ model, [original calculation](https://doi.org/10.1103/PhysRevB.65.134503). An absolute upper bound on a different model does not determine the sign of such a change. In [Kivelson, Fradkin and Emery's theory](https://doi.org/10.1038/31177) the collective dynamics of conducting stripes can support other outcomes. The present conclusions link the two length scales, the conserved electron density under quantum dressing and a bound for *every* fixed-range pair eigenmode in one microscopic model with nonzero hopping. They give an additional exact energy coefficient upon screening and make no inference about including Coulomb forces in the original numerical data.
