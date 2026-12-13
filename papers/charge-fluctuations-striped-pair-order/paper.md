# Charge fluctuations from the boundary scale to saturation and a joint test of striped pair order

## 摘要

An equal-time number distribution can be difficult to infer from a static response, and even its full knowledge can miss pairing. We bound the distribution by a variational inequality on a real field in imaginary time. In a two-dimensional projected electronic model with spontaneous stripe and pair order we prove a zero-temperature block charge window of positive probability at scale $\sqrt{r\log r}$ and macroscopic tails $\exp[-\Theta(r^2\min(r,\beta))]$. Here $r$ is the even block side and $\beta\ge1$ the inverse temperature for the full Gibbs trace. The order assertion concerns zero temperature. We obtain bounds for signed Hubbard hopping even at fixed populations. A separate two-copy measurement distinguishes striped pair coherence from a classical mixture with precisely the same original charge distribution. A finite-size criterion excludes mixtures of separately ordered branches and gives exponentially small false positives against mixtures of ordinary Slater determinants.

## 精确命题

Theorem 1 bounds canonical zero-temperature redistribution by the energy of the separated pieces. Lemma 2 and (7)–(10) give matching exponents in one ordered state. Lemma 3 and Theorem 4 convert a static source inequality to local full counting bounds, applied in Corollary 5 and Theorem 6. Section 11 (including Theorem 7 on local limits) gives a criterion for a macroscopic stripe-weighted pair eigenvalue using two identical, independent preparations. All charge, temperature, geometry and projection restrictions are stated in the respective results.

## 正文

### Introduction

Three observations may coincide in a sample with no pair coherence at all. They are a stripe peak, suppression of charge segregation and large boundary fluctuations. We first resolve the scale of the fluctuations and then ask which additional measurement certifies joint order. Sections 1–7 give the energy test, the ordered example and controls. Sections 8–12 develop the finite-temperature bounds, a matching typical scale and an interference measurement. The comparisons in Sections 7 and 12 separate these claims from earlier exponents, response inequalities and pairing measurements.


### 1. The charge measurement

Let $V=L^d$ be an even periodic box. Assume a finite-dimensional local Hilbert space and an integer site charge $0\le n_i\le g$. Internal degrees of freedom and charge-sector multiplicities are allowed. When discussing electrons, choose a unit of conserved particle number and include the electronic charge factor when converting a measured density. Write $H=\sum_X h_X$. Terms have diameter at most $R$, bounded support size and norm, and bounded incidence per site, independently of $L$. In a fermion algebra use local even Hamiltonian terms. Conservation of $N=\sum_i n_i$ permits us to average each term under the global charge rotation, without enlarging its support or increasing its norm, so that every term conserves the charge on its own support.

Take adjacent halves $A=\{0\le x_1 < L/2\}$ and $B=A^c$. The variable of interest is the total $N_A$ in one geometrical half, with $\bar k=N |A|/V$. It is different from the staggered sum at a stripe wavevector. Let $H_A$ and $H_B$ contain the terms wholly inside each piece and $H_\partial=H-H_A-H_B$. Write $E_D(j)$ for the minimum energy of $H_D$ at charge $j$ and $E$ for the minimum of $H$ in the selected total-$N$ sector. Impossible charges are assigned $+\infty$. Suppose that for fixed $0 < \eta_0 < \eta$ and all sufficiently large $L$ the following **finite-domain energy cost** holds for some $\delta>0$:
$$
\min_{j\ge\bar k+\eta_0 V}\{E_A(j)+E_B(N-j)\}-E-\|H_\partial\|\ \ge\ \delta V.
\tag{1}
$$
A spatially varying Hamiltonian can be used directly with its own domain energies in (1). If a field already loads one half macroscopically, the test can fail.

**Theorem 1.** For every normalized ground state in this sector,
$$
 \Pr_\Psi(N_A-\bar k\ge\eta V)\ \le\ \exp[-c_\eta L^{d+1}]
\tag{2}
$$
for sufficiently large $L$. The lower tail has the same bound when the corresponding opposite redistribution costs energy. Ground-state mixtures obey the same statements. No positivity of occupation amplitudes, translation symmetry or spectral gap is used in (1)–(2).

**Thermodynamic reading of (1).** For a homogeneous or periodically modulated material let $e(\rho)$ be its fixed-density ground-energy density, shared by the large domains of the chosen shape. At $N/V\to\rho$, a split with limiting densities $\rho_A,\rho_B$ costs per site
$$
 D(\rho_A,\rho_B)=\tfrac12[e(\rho_A)+e(\rho_B)]-e(\rho),\qquad
 (\rho_A+\rho_B)/2=\rho .
\tag{3}
$$
If the infimum of (3) for the feasible tail in (1) (or a slightly enlarged closed tail to absorb rounding) is strictly positive, (1) follows. More generally a cost only beyond a specified threshold $\eta_0$ controls every fixed larger departure $\eta$. Here the canonical energies must converge along the relevant density and shape sequences, and $\|H_\partial\|=O(L^{d-1})$. Equivalently, one may require the corresponding uniform lower limits for the subdomain energies and upper limit for $E/V$. To see uniformity for a fixed finite-range periodic model, tile arbitrarily large boxes by copies of an open subdomain in a canonical ground state and bound the cut terms by their total norm. This gives $E_D(j)\ge |D|e(j/|D|)-O(|\partial D|)$ for commensurate rectangles, uniformly in $j$. The usual canonical thermodynamic limit at the target filling supplies the upper limit. For arbitrary coefficients the finite-domain statement requires none of these identifications. A straight segment of $e$ describing macroscopic phase separation can remove the cost in (3). Strict convexity at all densities is unnecessary.

### 2. Why a length multiplies the volume

A direct cut-counting argument sees the interface but only one transfer at a time. We instead weight charge by how far it lies inside $A$. Let $w=\lfloor\kappa L\rfloor$ with fixed $0 < \kappa < 1/8$, define $f_i=\min(w,\operatorname{dist}(i,A^c))$, zero off $A$, and set $U=\sum_i f_i n_i$. Distances are measured in fixed lattice units. They are Lipschitz on any support of the Hamiltonian, with a range constant if longer finite bonds occur. On the entire Hilbert space
$$
 0\le wN_A-U\le C_d g w^2 L^{d-1}.
\tag{4}
$$
Only the inner boundary layer of width $w$ contributes. Choose $\kappa$ so the right side is at most $(\eta-\eta_0)wV/3$. A single term of $H$ can change $U$ by at most an integer $b$ independent of $w,L$. Subtract any one $f_{i_0}$ on its support in the charge change. What remains is at most $g|X|\max_{i\in X}|f_i-f_{i_0}|$ since the unweighted support charge is conserved. Fermionic signs affect no part of this bandwidth estimate.

Set $Q_r={\bf1}_{U\ge r}$ and $p_r=\langle Q_r\rangle_\Psi$. At $r\ge r_0=\lceil w(\bar k+\eta_0 V)\rceil$, the range of $Q_r$ has $N_A\ge\bar k+\eta_0 V$. In each local-charge block $H_A+H_B$ is bounded below by the energy sum in (1), even for a vector with correlated spin states across the cut. Consequently $Q_r(H-E)Q_r\ge\delta VQ_r$. The eigenvector equation and bandwidth give
$$
 \delta V\sqrt{p_r}\ \le\ \|Q_r H{\bf1}_{r-b\le U < r}\Psi\|
 \ \le\ J_0 V\sqrt{p_{r-b}-p_r},\qquad J_0 V\ge\sum_X\|h_X\|.
\tag{5}
$$
A bounded termwise shift of the energy is immaterial. If $p_r=0$ the ensuing inequality is automatic. Otherwise (5) also follows from taking the expectation of the compressed equation. It implies $p_r\le\theta p_{r-b}$ with $\theta=J_0^2/(J_0^2+\delta^2) < 1$. The measured event has $U\ge w[\bar k+(2\eta+\eta_0)V/3]$ by (4). Between these thresholds there are at least $c'_\eta VL$ steps of width $b$. Iterating (5) and using $p_r\le1$ proves (2). The additional factor $L$ is the distance charge must travel to create an order-one density difference. It does not rely on an independent-sampling assumption about lattice sites.

A simple consequence concerns wavefunction ansätze. In a finite-capacity canonical ensemble with a full-support classical weight with uniformly bounded finite-range energy density, every allowed occupation configuration has probability at least $e^{-C V}$. This follows by bounding its numerator below, its partition function above and the number of configurations by an exponential in $V$. Arbitrary configuration-dependent phases in a pure quantum state do not change that probability. If at least one such allowed configuration realizes the event in (2), the state cannot be a ground state satisfying (1) for that event. This conclusion concerns the exact state or its exact diagonal probability distribution. Small variational energy errors or accurately estimated typical correlations do not bound these rare probabilities.

### 3. When the exponent is sharp

Here it is important to specify the extra dynamics. In a tensor-product occupation basis with exactly one basis state for each local occupation and capacity $g$, suppose all off-diagonal entries of $H$ are nonpositive and every allowed nearest-neighbor transfer has magnitude at least $t_*>0$. Additional sign-compatible moves are allowed. Assume the physical graph contains a square mesh in primitive coordinates, and first take $d=2$. Each sector is irreducible. Its normalized ground vector can be chosen strictly positive.

**Lemma 2.** Every feasible microscopic occupation pattern $y$ in this sector has $|\Psi(y)|^2\ge \exp(-C VL)$, with $C$ independent of the target pattern and of $L$.

Give the particles and vacancies labels for routing only. Represent a cell by $g$ slots and assign all labels to a target slot of the same type. The bipartite multigraph of source and destination cells is $g$-regular. Decompose its edges into $g$ perfect matchings by Hall's theorem and removal one matching at a time. This creates $g$ colors, one label of each color at every source and every destination. Work on one color at a time.

For a single color, the graph of source and target **rows** is $L$-regular. Decompose it into $L$ matchings to assign one intermediate column to each label, all distinct within each source and target row. Permute each row to its intermediate columns, each column to destination rows, and finally each row to destination columns. A line of $L$ sites permits any permutation in at most $L$ successive disjoint-neighbor rounds by odd-even transposition sorting. Run parallel lines simultaneously. This takes at most $3gL$ rounds total and uses only the open mesh inside the torus. Exchanging two particles or two vacancies relabels identical objects. Exchanging a particle and a vacancy is one allowed physical transfer because the prescribed destination has an empty slot. All actual transfers in a round are on disjoint physical bonds.

Choose $J_0$ as in (5) and set $\tau=1/t_*$. The real matrix $K=J_0V I-H$ is entrywise nonnegative. For a round with $m$ genuine transfers the $m!$ orders of applying them are all allowed and give terms of weight at least $t_*^m$ in $(K^m)_{yx}$. The Taylor coefficient cancels the factorial, giving $(e^{-\tau H})_{yx}\ge e^{-\tau J_0V}$, also for $m=0$. The identity $\Psi=e^{\tau E} e^{-\tau H}\Psi$ transfers a lower bound on the initial amplitude to the final one at cost at most $e^{-2\tau J_0V}$ per round. Start from a maximal amplitude whose square is at least $(g+1)^{-V}$. We obtain
$$
 |\Psi(y)|^2\ge (g+1)^{-V}\exp[-12 g J_0 VL/t_*].
\tag{6}
$$
No lower bound of this type is asserted for arbitrary signed fermion amplitudes. The upper and lower estimates together give $\exp[-\Theta(L^3)]$ for a nonempty event in a two-dimensional model obeying both sets of assumptions.

### 4. A stable electronic stripe with coherent pairs

Put four hard-core spin-singlet pair orbitals in each cell. A concrete choice uses four spinful orbitals with the local empty and doubly occupied states retained in each orbital. Project their product onto its permutation-symmetric subspace. The normalized vector $|n\rangle$ with $n$ singlets is the uniform superposition over the $\binom4n$ placements. Write $B^\dagger$ for the sum of the four on-orbital electron-pair creators between these subspaces. Counting placements gives $B^\dagger|n\rangle=\sqrt{(4-n)(n+1)}|n+1\rangle$. The electron number in a cell is $2n$. Thus $N$ in this pair model always counts pairs, and $N=2V$ is $4V$ electrons. The construction is a local projected electronic Hamiltonian with fixed finite cell dimension. It has no applied stripe potential or pair field.

Take a two-dimensional torus with $L$ divisible by four, oriented bonds $(1,0),(1,1)$ and their reverses, and coordination $z=4$. Both lattice translations are symmetries. Increasing $x$ by one reverses $\epsilon_i=(-1)^{x_i}$. The primitive coordinates $(u,v)=(x-y,y)$ identify the bond graph with the nearest-neighbor square torus. At $S=2$ consider
$$
 H_J=J\sum_{\langle ij\rangle}\left[(n_i-S)(n_j-S)
 -\tfrac12(B_i^\dagger B_j+B_j^\dagger B_i)\right],\qquad J>0,
 \tag{7}
$$
where each undirected bond occurs once. Let $S_i^z=n_i-S$ and $S_i^+=\epsilon_i B_i^\dagger$. These operators obey the spin-$S$ algebra in the projected cell. Thus (7) is $J\sum_{\langle ij\rangle}\mathbf S_i\cdot\mathbf S_j$. The spin in this identification acts on pair occupation. Physical electron spin is already zero in each retained pair.

**Joint order at fixed number.** The balanced bipartite antiferromagnet has a unique finite-volume singlet ground state, by the Lieb–Mattis theorem. It lies in $N=SV$. The zero-temperature square-lattice long-range-order theorem of Neves and Perez applies at spin two. With $M_a=V^{-1}\sum_i\epsilon_i S_i^a$ it gives $\liminf_{L\to\infty}\langle\sum_aM_a^2\rangle\ge m_*^2>0$. The stripe amplitude in pair units is $M_z$. The uniform physical pair amplitude is $M_x+iM_y=V^{-1}\sum_i B_i^\dagger$. Its squared amplitude bounded away from zero implies an extensive eigenvalue of the pair correlation matrix. For the finite singlet both squared components are positive in the limit by rotation invariance. A joint test rules out an ensemble composed entirely of branches with just one of the two orders:
$$
 \liminf_{L\to\infty}\langle M_z(M_x^2+M_y^2)M_z\rangle
 \ \ge\ 2m_*^4/15 .
 \tag{8}
$$
Indeed $\|[M_a,M_b]\|\le S/V$. Boundedness gives subsequential limits for all moments. Modulo moment errors tending to zero the operators commute, for instance in the quotient of bounded sequences by sequences of vanishing norm. The positive limiting state on their commutative algebra therefore defines a probability measure on a compact subset of $\mathbb R^3$. The singlet makes it rotation invariant. Conditional on a nonzero radius $r$, its orientation is uniform. The angular integral of $u_z^2(1-u_z^2)$ is $2/15$. Jensen's inequality for $r^2$ and the lower bound on its mean give (8) on every convergent subsequence. In particular simultaneous nonzero stripe and pair amplitudes have positive limiting weight. Certain symmetry-selected directions can display only one component. The charge-conserving finite-volume witness (8) needs no choice of pair phase. It diagnoses static long-range order at zero temperature.

**The energy of segregating these same charges.** The Gaussian-domination inequality of Dyson, Lieb and Simon for the bipartite Heisenberg antiferromagnet gives a quantitative lower bound on each uniform magnetization sector. Here are the field and normalizations. Put $\tau_i=\epsilon_i S_i^z$ and let $D$ be the unnormalized nearest-neighbor graph Laplacian, with $(f,Df)=\sum_{\langle ij\rangle}(f_i-f_j)^2$ and $D\epsilon=2z\epsilon$. Gaussian domination for a shift of the differences in one spin component reads
$$
 \operatorname{Tr}e^{-\beta[H_J-J(\tau,D\phi)+(J/2)(\phi,D\phi)]}
 \le \operatorname{Tr}e^{-\beta H_J}.
$$
It applies on the transformed even square torus. To identify the physical response, take $\phi_i=B\epsilon_i/(2Jz)$. The shifted Hamiltonian is $H_J-B\sum_iS_i^z+VB^2/(4Jz)$. The zero-temperature trace inequality holds for every real $B$. Testing the sector $\sum_i S_i^z=M$ and maximizing $BM-VB^2/(4Jz)$ yields
$$
 E_L(M)-E_L(0)\ \ge\ zJ M^2/V.
 \tag{9}
$$
For the bulk canonical density this gives $e(S+m)\ge e(S)+zJm^2$ for $|m|\le S$. The material is homogeneous. Open slabs in the original coordinates can tile arbitrarily large periodic squares: translating tiles preserves the Hamiltonian and the removed bonds have bounded norm and surface density $O(1/L)$. Product trial states on these tiles therefore give $E_A(j)\ge |A|e(j/|A|)-O(L)$ uniformly in $j$, with the same conclusion for $B$. The canonical energy at the central density converges to $e(S)$ by the finite-range thermodynamic limit (or tile a fixed almost-minimizing larger and smaller rectangle and bound its seams). For excess $j-\bar k\ge\eta_0 V$ each half has density difference of magnitude at least $2\eta_0$. The per-site excess in (3) is at least $4zJ\eta_0^2$. The cut can affect the energy by only $O(L)$. Thus (1) holds for every fixed $0 < \eta_0 < S/2$. This statement excludes coexistence by a Maxwell split across the central density, including arbitrarily small fixed positive splits. It leaves the microscopic staggered charge pattern in (8) intact.

**Sharpness in the same state.** Every single-pair hop allowed by the cell capacity has matrix element of magnitude at least $Jg/2=JS$, with a negative sign in the pair basis. The configuration graph is connected at fixed number. Lemma 2 gives the lower bound for the configuration $D_0$ with $n=2S$ on $A$ and zero on $B$. It has excess $SV/2=V$. Combining with (2), in this one canonical state, for each fixed $0 < \eta\le1$,
$$
 \exp(-C_\eta L^3)\ \le\ \Pr(N_A-SV/2\ge\eta V)\ \le\ \exp(-c_\eta L^3).
 \tag{10}
$$
This includes the endpoint, where the event is exactly $D_0$. The constants in (10) bound the scale of the logarithm. A limiting rate function or a measured coefficient for an electronic material requires further input.

**Selecting a stripe sign while keeping the rare-event scale.** One can realize the joint moment in a canonical ground-state limit with a positive mean stripe. Pass to a subsequence of the singlets with a limiting macroscopic distribution as above. Choose $0 < a < b < r_0$ with positive mass at radii greater than $r_0$, and put $I=[a,b]$. The distribution of $M_z$ has no atom at the positive endpoints by spherical invariance. Set $F_L=\exp[-\lambda_L\operatorname{dist}(M_z,I)]$, $\lambda_L=\log L$, and normalize $F_L\Psi_L$. It stays in $N=2V$ pairs ($4V$ electrons). The norm squared of the unnormalized sequence tends to the positive mass of $M_z\in I$. This follows by trapping the filter between the indicator of $I$ and the indicator of a slightly enlarged interval plus an exponentially small number. The same trapping with continuous cutoff approximants, using the limiting commutative joint law, gives a stripe mean at least $a$ and a strictly positive limiting uniform pair intensity. For the transverse polynomial, Cauchy–Schwarz controls the error of replacing the filter by a continuous cutoff in the state norm. In particular weight at radii above $r_0>b$ contributes positively to that intensity.

Each allowed transfer changes $M_z$ by at most $2/V$. In the positive occupation basis the ground-state Dirichlet identity writes the excess-energy numerator as $\frac12\sum_{x\ne y}(-H_{xy})\Psi_x\Psi_y[F_L(x)-F_L(y)]^2$. The Lipschitz constant of the filter is $\lambda_L$. The sum of the unweighted hopping terms is $O(V)$ by their norm bound. The total energy excess is $O(\lambda_L^2/V)=o(1)$. Any local thermodynamic limit is a ground state. Put $T=H_J-E_L(0)I$ and take its low-energy spectral projection. Indeed the global excess $o(1)$ implies norm distance $o(1)$ from its normalization in $0\le T\le\sqrt{\langle T\rangle}$. For that projected state $\|T\varphi'_L\|\to0$, and $\langle O^\dagger[H,O]\rangle_{\varphi'_L}\ge-o(1)$. The commutator is local and bounded, so the unprojected limit obeys the same ground-state condition. The selected states are invariant under translations preserving the two-column cell. Jensen's operator inequality after averaging translates of a finite block transfers the lower bound on the global squared pair average to its block squared average (or take blocks that tile the periodic box and average their placements). Taking volume to infinity before block size therefore gives long-range pair order also in a local limit. Finally $e^{-C\lambda_L}\le F_L\le1$ on the full basis and its squared norm is bounded below. Thus every diagonal event has probability between $e^{-C'\lambda_L}$ and a fixed constant times its probability in the exact finite singlet. Both sides of (10) persist along this same stripe-sign selection. The selected finite vectors are asymptotically ground states. No statement about every extremal phase is needed.

There is also an exact boundary check on this very rare probability. The saturated configuration has $4L$ distinct allowed hops, with amplitude $-JS$ each. Its diagonal energy is $H_{D_0D_0}=2JS^2V-8JS^2 L$. Translation in $y$, the shear reflection $(x,y)\mapsto(x,x-y)$ interchanging the bond directions, and inversion about the middle of the slab (with the corresponding translation and $y$ inversion) permute the $4L$ final configurations transitively. The unique positive eigenvector is invariant under these permutations. Evaluating its eigenvalue equation on $D_0$ therefore gives, for every neighbor $D_1$,
$$
 \frac{\Pr(D_1)}{\Pr(D_0)}
 =\left[\frac{2JS^2V-8JS^2 L-E_L(0)}{4JSL}\right]^2 .
 \tag{11}
$$
In particular the ratio divided by $L^2$ converges to $[(2JS^2-e(S))/(4JS)]^2$, at least $S^2$ by the alternating fully occupied/empty product trial state. The formula relates the microscopic probability ratio to a bulk energy without suggesting that these exponentially rare endpoint configurations are easy to sample.

### 5. Ordinary electron hopping

The upper theorem requires conserved charge and locality, both present for unprojected fermions. For a concrete signed example, take the standard spinful square-lattice Hubbard model with nearest-neighbor hopping of magnitude $t>0$ and onsite interaction $U n_\uparrow n_\downarrow$ for any finite real $U$. Work at one electron per site. The bottom and top densities have $e(0)=0$ and $e(2)=U$. A product of singlet ground states of disjoint two-site Hubbard dimers is a canonical trial state. The singly occupied singlet mixes with the symmetric doubly occupied state with matrix element of magnitude $2t$. The lower eigenvalue is $(U-\sqrt{U^2+16t^2})/2$ per dimer. All hopping expectation between dimers vanishes by their fixed charges. Hence
$$
 \tfrac12[e(0)+e(2)]-e(1)\ \ge\
 (U+\sqrt{U^2+16t^2})/4>0.
 \tag{12}
$$
The one-particle hopping norm is at most $zt$. With $k$ electrons near vacuum, the many-body hopping norm is at most $ztk$ and the interaction norm at most $|U|k$. Near a full lattice with $k$ holes the corresponding deviations from the energy of the filled state are bounded by $(zt+|U|)k$, as follows by the hole transformation or by counting sites with missing electrons. These uniform bounds ensure continuity at both endpoints. Equation (12) then gives (1) beyond some $\eta_0 < 1/2$ sufficiently close to $1/2$. For such a threshold $\eta_0$ and any fixed $\eta_0 < \eta\le1/2$, (2) bounds near-complete macroscopic segregation by $\exp[-c(U,t,\eta)L^3]$. This application assumes neither a particular Hubbard ordered phase nor a sign rule for its ground state. The explicit coexistence and the sharp lower estimate (10) are proved in (7).

### 6. An exact signed free-fermion benchmark

Take spinless fermions on a $2q$ by $q$ torus, $q\ge3$ odd, with hopping $-t$ on the two directions in (7). At half filling the energy is $-2t(\cos k_x+\cos(k_x+k_y))$. Write $k_x=\pi m/q$, $k_y=2\pi n/q$ with $|n|\le(q-1)/2$. The energy equals $-4t\cos(\pi n/q)\cos(\pi(m+n)/q)$. Exactly $q$ consecutive $m$ in each $n$ block are occupied and there are no zero modes. Let $D$ fill the entire first $q$ columns and leave the rest empty. Fourier transforming in $y$ within the slab is a unitary change of rows of its Slater determinant. Each block is a normalized $q$ by $q$ Vandermonde determinant on consecutive $2q$th roots. The overall probability is
$$
 \Pr(D)=\left[(2q)^{-q}\prod_{h=1}^{q-1}
 (2\sin(\pi h/(2q)))^{2(q-h)}\right]^q,\qquad
 \lim_{q\to\infty}\frac{-\log\Pr(D)}{q^3}=\frac{7\zeta(3)}{2\pi^2}.
 \tag{13}
$$
The logarithm is a Riemann sum with an integrable $\log x$ endpoint, controlled by comparing the first $\varepsilon q$ terms to the integral of $|\log x|$. Its limit is $-2\int_0^1(1-x)\log[2\sin(\pi x/2)]\,dx$. Abel regularization of the cosine series for the logarithm gives $2\sum_{j\ge1}(1-(-1)^j)/(\pi^2 j^3)$, equal to (13). Summing the single-particle energies gives $E=-4t/\sin^2(\pi/(2q))$. An independent real-space check forms the occupied one-body projector on the $q^2$ selected sites and computes its determinant by Cholesky factorization. At $q=3,5,7,9$ the directly computed and product values agree within $2.2\cdot10^{-9}$ in $\log\Pr(D)$. The product gives $0.4262785754$ at $q=3001$ against a limiting coefficient $0.4262783988$. These are calculated values, not measurements. The Fermi sea has no pair-condensation assumption. It shows in closed form how the same exponent can occur with ordinary fermionic signs.

### 7. Physical scope and previous results

A positive thermodynamic redistribution cost imposes a constraint on any candidate ground-state occupation distribution, including a candidate with stripe and pairing order. A trial state assigning an allowed macroscopic rearrangement at least $\exp(-C V)$ probability fails (2). Multiplying its amplitudes by arbitrary phases cannot restore that property of its distribution. The obstruction applies to bounded finite-range classical Gibbs weights in the fixed-number sector with full on-site support: there are at most $d_0^V$ configurations and any two classical energies differ by at most $C V$. It does not exclude wavefunctions carrying zeros or long-range Jastrow interactions. Conversely a small probability alone does not establish the energy inequality.

Crawford, Ng and Starr already proved the $d+1$ power for the emptiness formation probability in a spin-$1/2$ XXZ model and covered blocks smaller than the whole torus. Theorem 1 replaces the model-specific comparison with the canonical energy cost (1), permits signed charge transport and any fixed feasible imbalance above the barrier. Lemma 2 is an independent mobility-based lower estimate at a fixed aspect ratio. The common large-deviation power itself is prior work. Results on the distribution of an energy observable or on classical restrictions of quantum Gibbs states address different hypotheses. Earlier one-dimensional Slater determinant work also gives superextensive empty-interval costs. Equation (13) is a soluble two-dimensional control and is not needed for the theorem.

Xu and coauthors numerically studied pairing and partially filled stripes in the square-lattice Hubbard model with added hopping. Their evidence concerns superconductivity in a more microscopic setting. Here (7) gives an exact shared quantum state, (8) tests joint order and (9) tests phase separation. The symmetry unifies the two components; (7) does not establish a finite neighborhood of couplings with both orders, a finite-temperature superconducting phase, or a material-specific gap. Bourgund and coauthors reported signatures of individual stripes in a mixed-dimensional cold-atom Fermi–Hubbard system. Density images motivate defining a measurable region count, but the extremely rare tails in (10) have not been identified in those data. Neither the signs of a local Josephson matrix element nor order parameters alone can certify the positive energy cost in (1).

### 8. From a static pressure bound to a distribution of projective measurements

We now address blocks much smaller than the ambient sample. Write $Q(f)=\sum_i f_i q_i$ for the local number measured relative to a fixed reference, with $\|q_i\|\le g$. Let $\langle\cdot\rangle_\beta$ denote a normalized Gibbs trace, full or in a common reducing sector of $H$ and all $q_i$. Write $\mathcal Z$ for its partition function and
$$
 p_\beta(h)=\beta^{-1}\log[\mathcal Z(H-Q(h))/\mathcal Z(H)] .
$$
We never identify the projective moment generating function with this pressure. Even their second derivatives can differ. The following conversion uses a time-dependent real field on an interval in imaginary time.

**Lemma 3 (trace bound).** For any continuous piecewise smooth real vector $u$ on $[0,\beta]$ with $u(\beta)-u(0)=f$,
$$
 \log\langle e^{Q(f)}\rangle_\beta\le
 \int_0^\beta [p_\beta(\dot u(t))+D_H(u(t))]\,dt,\qquad
 D_H(u)=\|\operatorname{Herm}(e^{Q(u)}He^{-Q(u)})-H\|.
 \tag{14}
$$
Here $\operatorname{Herm}(A)=(A+A^\dagger)/2$. Under the locality hypotheses of Section 1 with local conservation of the measured charge,
$$
 D_H(u)\le C_K\sum_X\|h_X\|(\operatorname{osc}_X u)^2
 \quad\text{if }\max_X\operatorname{osc}_X u\le K.
 \tag{15}
$$

**Proof.** The matrix $e^{Q(u(t))}e^{-tH}e^{-Q(u(0))}$ starts at the identity and solves the left evolution equation with generator $G=Q(\dot u)-e^{Q(u)}He^{-Q(u)}$. Its final trace equals the unnormalized numerator by cyclicity. Approximate this evolution by ordered exponentials of step generators over intervals of lengths $a_j$, including all breakpoints. The absolute trace is at most the product of Schatten norms $\|e^{a_jG_j}\|_{\beta/a_j}$ by Hölder. For $p\ge1$,
$$
 \|e^{aG}\|_p\le(\operatorname{Tr} e^{pa\operatorname{Herm}G})^{1/p}.
$$
Indeed use the Lie product formula with $n$ factors of the Hermitian exponential times the unitary skew exponential and apply Hölder with all exponents $np$. Eigenvalue monotonicity bounds the resulting trace for each step by the partition function with field $\dot u$ times $e^{\beta D_H(u)}$. Divide by $\mathcal Z(H)$ and pass to the Riemann limit. For (15), subtract a constant field separately on each support using conservation. The remaining local exponent has norm at most $g|X|\operatorname{osc}_X u$. In the conjugation series the Hermitian part retains only even commutators, each of order $j$ bounded by $\|h_X\|(2g|X|\operatorname{osc}_X u)^j/j!$ including its coefficient. This proves (15) without any condition on signs.

**Theorem 4 (local fluctuations).** Use the bounded finite-range, bounded-incidence Hamiltonians of Section 1 with commuting site charges and termwise conservation of the measured charge as in (15). In dimension $d\ge1$, group sites into unit cells or fixed adjacent dimers. Assume, uniformly in size and in the temperatures under consideration, the pressure bound
$$
 p_\beta(h)\le A\sum_i h_i^2
 \tag{16}
$$
for real fields constant on each group. Take a block $B$ of whole groups of side $r$ on a periodic mesh, $2\le r\le L/2$, and $X_B=Q({\bf1}_B)$. Here and below bounded aspect ratios and a fixed shear of the coordinate axes are allowed, with side lengths comparable to $r$ and no larger than half the corresponding period. Groups use fixed rectangular mesh coordinates. Allow also a half torus of width $L/2$ with $r=L/2$. Constants may depend on the fixed model and shape. In units fixed independently of size, for $\beta\ge1$, $b=\min(r,\beta)$, $|\lambda|\le c_0 b$,
$$
 \log\langle e^{\lambda X_B}\rangle_\beta
 \le C r^{d-1}\lambda^2
 \left[\frac r b+\log\frac b{\max(1,|\lambda|)}\right].
 \tag{17}
$$
For $\beta=\infty$ this holds for the normalized ground-space trace if (16) holds along $\beta\to\infty$. In particular
$$
 \Pr(|X_B|\ge\eta r^d)\le 2\exp[-c_\eta r^d\min(r,\beta)]\qquad(\eta>0).
 \tag{18}
$$
At zero temperature, uniformly for $0 < x\le r^d$,
$$
 \Pr(|X_B|\ge x)\le 2\exp\!\left[-\frac{c x^2}{r^{d-1}(1+\log(r^d/x))}\right].
 \tag{19}
$$
The variance is bounded by $C r^{d-1}(1+\log r)$ there. All these conclusions concern an actual number measurement. The constants are independent of the exterior volume.

**Proof.** We supply details of the extension into imaginary time. Put $P=r^{d-1}$ and $F={\bf1}_B$. For dyadic $s\ge1$ define $F_s$ on group coordinates by averaging $F$ over translates by $\{0,\ldots,s-1\}^d$, using periodic continuation. Then $F_1=F$. For $s\le r$,
$$
 \|F_s-F\|_1\le CPs,\quad
 \|F_{2s}-F_s\|_2^2\le CPs,\quad
 \sum_X\|h_X\|(\operatorname{osc}_X F_s)^2\le CP/s .
$$
Indeed differences are confined to the $O(s)$ boundary layer, containing at most $CPs$ sites, and a bounded shift changes the averaging cube by a fraction at most $C/s$. These estimates include the fixed group multiplicity. Also $\|F_s\|_2^2\le C r^d$.

Choose $S$ the largest dyadic at most $b$. Start at $s_0$ the smallest dyadic at least $\max(1,|\lambda|)$, so $s_0\le S$ for $c_0\le1/4$. Starting at the final time and moving backwards, interpolate linearly from $\lambda F_s$ to $\lambda F_{2s}$ in time $s/4$ for $s=s_0,2s_0,\ldots,S/2$, then to zero in time $S/4$. Extend by zero. Total time is at most $S/2$. Local oscillations stay bounded since $|\lambda|/s_0\le1$. By (14)–(16), each doubling costs at most $CP\lambda^2$ and the final ramp at most $C\lambda^2(P+r^d/S)$. For $s_0>1$ replacing $F_{s_0}$ by $F$ costs at most $g|\lambda|\|F_{s_0}-F\|_1\le CP\lambda^2$ in log moment, by commutativity. This yields (17), with the constant term absorbed by $r/b$. A fixed small multiple of $b$ as tilt gives (18) since $\epsilon\log(1/\epsilon)\to0$. For (19) use $\lambda=\epsilon x/[P(1+\log(r^d/x))]$ and its negative. The bracket in (17) is at most $(3+\log(1/\epsilon))(1+\log(r^d/x))$, so sufficiently small fixed $\epsilon$ works. At the origin (17) gives zero mean and the variance bound by Taylor expansion.

**Beyond a quadratic field bound.** A one-sided version of (18) needs only a static tangent bound on a single local field. For example suppose $p_\beta(h{\bf1}_B)\le h\eta r^d/4$ at some fixed $h>0$. Smooth the indicator to $F_s$ at a scale $s\asymp\delta r$ with $\delta$ small enough that the change of pressure is at most $h\eta r^d/8$ by the operator norm, and the change of measured charge is at most $\eta r^d/8$. Use a linear ramp from zero to $h\tau F_s$ in the last $\tau=\epsilon b$ time units. Its gradient cost is at most $C h^2\tau^3 P/s$, hence at most $h\tau\eta r^d/8$ by decreasing $\epsilon$ after fixing $\delta,h$. Chernoff gives (18) for the upper tail for large $r$. For a homogeneous grand canonical trace of a bounded finite-range system, differentiability of the zero-temperature pressure density at the chosen chemical potential with derivative the reference density suffices for any fixed $\eta$ at sufficiently large $r,\beta$. Indeed deleting the cut changes each log partition function divided by $\beta$ by $O(P)$, the exterior cancels, and the open block pressure density differs from its ground value by at most the log local dimension divided by $\beta$. Use the bulk limit at both fields after choosing $h$ by differentiability. This argument does not assume a differentiable pressure in the canonical assertion of Section 1.

### 9. Signed hopping, fixed particle number and arbitrary filling for the spin test

**Corollary 5.** On the meshes and for the regions of Theorem 4 take bounded real finite-range spin-independent hopping, and fixed nonzero on-site interaction. For the repulsive Hubbard model with fixed $U>0$, real bounded finite-range hopping on a bipartite graph with only intersublattice hopping, (17)–(19) hold for the charge relative to one electron per site, in the exact half-filled canonical ensemble and in the particle-hole symmetric grand ensemble. For the attractive model with real spin-independent hopping, even on a nonbipartite graph, they hold for $n_\uparrow-n_\downarrow$ at any fixed equal populations or in the spin-symmetric grand ensemble. Spin-independent bounded scalar potentials are allowed in the latter attractive case. At zero temperature the statement concerns normalized ground projections, hence individual pure ground states when unique. The uniform connected balanced half-filled repulsive example has a unique ground state by Lieb's theorem [19]. No lower formation bound or logarithmic variance lower bound is inferred for repulsive Hubbard charge.

**Proof and comparison.** This uses the Gaussian domination method of Kubo and Kishi [15,16]. Here are the finite canonical details. In the first case shift the chemical potential to $U/2$ (a constant correction canonically), and particle-hole transform down spin with opposite signs on the two sublattices. The kinetic operators of up particles and down holes are identical real matrices in their respective occupation spaces. Centered charge becomes $q_i=n_{i1}-n_{i2}$ and the Hamiltonian up to constants is
$$
 K_1+K_2+\frac{U}{2}\sum_i q_i^2 .
$$
Total half filling means precisely equal populations of the two species after transformation. In the attractive case use the original species and $|U|$ instead of $U$, absorbing the identical linear term into each $K$. Write $u=|U|$. Complete squares for the field, leaving the scalar correction $-\sum_i h_i^2/(2u)$. In each Trotter slice of duration $a$ represent the shifted potential exponential by the expectation of $\exp(i\sqrt{au}\sum_i z_i(q_i-h_i/u))$ with independent standard real normal $z_i$. After separating the scalar phase, the trace in each equal-population block is the squared modulus of the one-species trace of the ordered product, since the kinetic matrices are real and the two imaginary fields conjugate. A sum of such blocks stays nonnegative. The unrestricted trace likewise gives an absolute square. Drop the scalar phase by the triangle inequality and take the product limit. This proves (16) with $A=1/(2u)$. The static estimate alone controls a time-integrated response. Equations (14)–(17) turn it into a bound for the whole equal-time counting distribution. Compared with (12) the positive-$U$ result applies to every fixed positive excess, both signs, and subregions arbitrarily small relative to the sample.

### 10. Sharp scales in the same interacting striped ground state

**Theorem 6.** For (7) in primitive coordinates take a square $B$ of even side $r\le L/2$, and let $X_B=N_B-2r^2$ in pair units. For every fixed $0 < \eta\le2$, uniformly in $L$ at sufficiently large $r$, in the full Gibbs trace for $\beta\ge1$ including the ground limit,
$$
 e^{-C r^2\min(r,\beta)}
 \ \le\ \Pr(X_B\ge\eta r^2)
 \ \le\ 2 e^{-c_\eta r^2\min(r,\beta)} .
 \tag{20}
$$
Both signs obey this bound and (17). At zero temperature,
$$
 \operatorname{Var} X_B\asymp r\log r,\qquad
 \Pr(a\sqrt{r\log r}\le |X_B|\le A_0\sqrt{r\log r})\ge p_0>0
 \tag{21}
$$
with fixed constants, and (19) holds. The zero-temperature assertions include the ground state of (8) at fixed number. The finite-temperature assertions use no claim of thermal pair order. All bounds uniform in the ambient size also pass to local limits at fixed $r$ first.

**Static fields.** Pair horizontal neighbors of the primitive square grid into disjoint dimers so the block consists of dimers. In the convention of Section 4, Gaussian domination implies
$$
 p_\beta(h)\le(2J)^{-1}(\epsilon h,D^+\epsilon h)
 \quad\text{when }(\epsilon,h)=0
 \tag{22}
$$
by using $\phi=J^{-1}D^+\epsilon h$, with $D^+$ the inverse off constants, zero on constants. The quadratic form is the least squared norm of a bond flow with divergence $\epsilon h$. Indeed the gradient of $D^+\epsilon h$ is such a flow and is orthogonal to all divergence-free flows, with the divergence convention adjoint to the gradient. For a dimer-constant field the required flow can be put on the dimer edges alone with squared norm $\sum h_i^2/2$. This gives (16). A field at the exact stripe momentum would violate the orthogonality condition. The block geometry removes that obstruction, and Theorem 4 proves the upper bounds. For (20), use the one-sided Chernoff argument of (18).

**A local return bound.** Use the nonpositive off-diagonals of (7) in the occupation basis. Write $P_F$ for fullness of $B$ and $D_0'$ for a square of side $2r$ containing it, of volume $v=4r^2$. Let $H_o$ contain only bonds entirely outside $D_0'$. Then $\|H-H_o\|\le C v$. For $\beta$ at most a fixed multiple of $r$, retain in $e^{-\beta H}$ just the exterior motion and bound the remaining diagonal energy above by $Cv$. This gives entrywise domination of $e^{-C\beta v} I_{D_0'}\otimes e^{-\beta H_o}$, where $H_o$ acts on the exterior. Entrywise domination here and below follows by shifting both negative Hamiltonians by the same scalar to nonnegative matrices and comparing powers. The partition function is at most $e^{C\beta v}5^v\operatorname{Tr}_o e^{-\beta H_o}$ by the norm bound. Thus $\Pr(F)\ge 5^{-r^2}e^{-2C\beta v}$.

For larger $\beta$, fix $s=6gr/t_*$ with $g=4$ and $t_*=JS$, and suppose $\beta\ge2s$. Between any two local patterns of equal number, Lemma 2's routing within the open square of side $2r$ uses at most $6gr$ rounds. Retain only the exterior motion and the single-transfer adjacency inside the square with constant coefficient $t_*$ in $-H$, bounding the remaining diagonal below by $-Cv$. The two retained operators commute across the cut. As in the factorial argument of Lemma 2, for any such local endpoints the corresponding block of $e^{-sH}$ dominates $e^{-Csv}e^{-sH_o}$ entrywise, padding by idle rounds. For every inside total at least $g r^2$ there is a local endpoint full on $B$. Route to one such endpoint and back to the initial pattern. Keeping just the blocks with equal initial and final inside pattern yields
$$
 e^{-sH}P_F e^{-sH}\ \ge_{\rm entry}\ 
 e^{-2Csv} P_{\ge g r^2}^{D_0'}\otimes e^{-2sH_o}.
$$
Take the trace against the entrywise nonnegative $e^{-(\beta-2s)H}$. The spin flip $n_i\mapsto4-n_i$ preserves both evolutions and maps the allowed inside totals to a set whose union with them is all totals. Hence at least half the unrestricted trace on the right remains. For $H$ eigenvectors of energy $E_j$, scalar Jensen gives $\langle j|e^{-2sH_o}|j\rangle\ge e^{-2s(E_j+Cv)}$, with an implicit inside identity. After normalization this proves $\Pr(F)\ge e^{-4Csv}/2$. Combining the intervals, including the constant factor between $r$ and $2s$, proves the lower half of (20). Particle-hole symmetry gives the empty event. No power of $L$ enters the price of returning to the starting pattern.

**Matching typical scale.** We give the finite-singlet argument because a broken-state one-point function would vanish here. Set $\mathcal Q=(\pi,\pi)$ in primitive coordinates, $S_a(k)=V^{-1/2}\sum_x e^{ikx}S_x^a$, and $s_a(k)=\|S_a(k)\Psi\|^2$. For nonzero $|k|\le k_0$ with $k_0$ small fixed, (22) gives
$$
 s_y(\mathcal Q-k)\le C/|k|.
 \tag{23}
$$
To see this, rotate the spin component by singlet symmetry and use the real and imaginary parts of the normalized mode as separate Hermitian observables $T$. For each, (22) at zero temperature bounds $E-\min\operatorname{spec}(H-tT)$ by $C t^2/|k|^2$, since the Laplacian eigenvalue at $k$ is comparable to $|k|^2$. Nondegenerate finite-matrix perturbation around the singlet gives $\sum_{j>0}|\langle j|T|\Psi\rangle|^2/(E_j-E)\le C/|k|^2$. The sum weighted instead by $E_j-E$ equals $\langle[T,[H,T]]\rangle/2\le C$, since each of $O(V)$ bonds meets two coefficients of size at most $V^{-1/2}$. Cauchy–Schwarz gives (23), using zero one-point functions and both Hermitian components. No size-independent gap enters.

Now put $A=S_z(k)$ and $B'=M_x S_y(\mathcal Q-k)$. The commutator is
$$
 [A,B']=iS_y(\mathcal Q+k)S_y(\mathcal Q-k)/V-iM_x^2 .
$$
By (8)'s singlet argument $\langle M_x^2\rangle$ is bounded below, and the first term in expectation is $O(1/(V|k|))=O(1/L)$. Meanwhile $\|B'\Psi\|+\|(B')^\dagger\Psi\|\le C/\sqrt{|k|}$ by (23), moving $M_x$ to the left in the adjoint using $[S_y(\mathcal Q+k),M_x]=-iS_z(k)/V$. Both $A$ and $A^\dagger$ have ground-vector norm $\sqrt{s_z(k)}$ by commutativity. Bounding the commutator expectation by Cauchy–Schwarz yields $s_z(k)\ge c|k|$ at every such momentum.

By translation invariance,
$$
 \operatorname{Var} X_B= V^{-1}\sum_k s_z(k)|D_r(k_1)D_r(k_2)|^2,\qquad
 D_r(t)=\sum_{j=0}^{r-1} e^{ijt}.
$$
In $|k_2|\le1/r$ the sum of $|D_r(k_2)|^2/L$ is at least $c r$ by counting the grid points including zero. Take disjoint dyadic bands $a\le k_1 < 2a$ with $C_0/r\le a\le k_0/4$ for a sufficiently large fixed $C_0$. Each contains $n\asymp La$ successive frequencies. The sum of $\sin^2(rk_1/2)$ there is at least $n/2-1/(2\sin(\pi r/L))\ge n/4$ by the geometric sum and $r\le L/2$. Thus $L^{-1}\sum_{\rm band} k_1|D_r(k_1)|^2\ge c$. Summing gives the lower variance in (21). The upper follows from (17). At $\lambda=\pm(r\log r)^{-1/2}$ that same bound gives a uniformly bounded exponential moment of the absolute normalized variable, hence a uniform fourth moment. Apply Paley–Zygmund to its square and then remove the upper tail by Markov to prove (21).

The variance law is a rigorous order estimate, without a limiting prefactor. Neither (19) nor the endpoints (20)–(21) supply a matching lower rate throughout the intermediate range.

### 11. Reading stripes, pair coherence and segregation in one experiment

The cost of a density fluctuation alone cannot identify pairing. Even the complete diagonal of the state survives dephasing in the occupation basis. We give a joint test using two independently prepared copies, balanced **single-electron** mixing, independent binary spin phases and spin-resolved occupation readout. Two-copy interferometry and interferometric pair detection precede this work. The points here are the same-branch criterion, its finite-size error and a uniform null bound.

**Protocol and criterion.** Let $m$ be the number of disjoint spinful orbitals, $p_i=c_{i\downarrow}c_{i\uparrow}$, and $n_i^{\rm e}$ their electron counts. Allow any density operator $\rho$ commuting with electron number. Use real weights $|s_i|\le1$. For stripe inference take a specified nonzero-wavevector modulation with the uniform background removed, such as alternating signs on equal sublattices. General weights test just the corresponding weighted density. Put
$$
 Z=\frac{1}{2m}\sum_i s_i n_i^{\rm e},\qquad
 C_{ij}=\langle p_i^\dagger p_j\rangle,\quad
 W_{ij}=\langle Z p_i^\dagger p_j Z\rangle,\quad
 D_{ij}=\langle Z p_i^\dagger p_j\rangle .
$$
Angular brackets denote a one-copy expectation. The positive matrix $W$ is the unnormalized pair matrix after weighting the state by its stripe amplitude on both sides. Use two copies in $\rho\otimes\rho$. At each orbital independently choose $\theta_i$ uniformly in $\{0,\pi/2\}$. For each spin $\sigma=+1,-1$ measure the output number difference of a balanced mixer with input observable
$$
 d_{i\sigma}=e^{i\sigma\theta_i}c_{i1\sigma}^\dagger c_{i2\sigma}
 +e^{-i\sigma\theta_i}c_{i2\sigma}^\dagger c_{i1\sigma}.
$$
This follows by counting the sum and difference modes $(c_{i1\sigma}\pm e^{i\sigma\theta_i}c_{i2\sigma})/\sqrt 2$. Record $Y_i=d_{i+}d_{i-}\in\{-1,0,1\}$, $Y=m^{-1}\sum_iY_i$, and $Z_+=(Z_1+Z_2)/2$. Every summed local charge across the copies is unchanged and readable, including $Z_+$ and the summed charge in either half. The mixer acts on the full electron Fock space after preparation, even for a projected input.

**Joint fluctuation theorem.** Including the random choices in the expectation, $F=\mathbb E[Z_+^2Y^2]$ satisfies
$$
 \left|F-\frac{\operatorname{Tr}(WC)+\|D\|_F^2}{m^2}\right|\le\frac3m,
 \qquad
 \frac{\operatorname{Tr}(W^2)}{m^2}-\frac5m
 \le F\le\frac{2\lambda_{\max}(W)}m+\frac3m .
 \tag{J1}
$$
Thus a probability bounded away from zero for simultaneous $|Z_+|,|Y|\ge a$ for some fixed $a>0$ is equivalent to positive $\liminf\lambda_{\max}(W)/m$. Indeed $a^4\Pr(\text{joint})\le F\le a^2+\Pr(\text{joint})$. At finite size a joint frequency $p$ (population probability) certifies $\lambda_{\max}(W)/m\ge(a^4p-3/m)/2$. When each normalized readout has deterministic absolute error at most $r < a$, apply this bound with $a-r$ to a reported threshold $a$. A true event at $a+r$ also survives the readout. With $k$ independent preparations the frequency error exceeds $b$ with probability at most $2e^{-2kb^2}$ by Hoeffding's inequality. These guarantees assume the specified copy preparation and gates.

**Proof.** The opposite phases remove the two spin-exchange terms on averaging, leaving
$X_i=p_{i1}^\dagger p_{i2}+p_{i2}^\dagger p_{i1}$.
The sign follows by moving the first down-spin creator past the up-spin annihilator and restoring the order in the pair annihilator. Distinct orbitals use independent phases. For $i\ne j$ the expectation of $Z_+^2Y_iY_j$ is that of $Z_+ X_i X_j Z_+$. By charge invariance only opposite pair transfers survive. For one direction the one-copy operators are $p_i^\dagger p_j$ and its adjoint. Expanding the two factors of $Z_+$ and adding the reverse direction gives
$$
 \Re(W_{ij} C_{ji})+\tfrac12(|D_{ij}|^2+|D_{ji}|^2).
$$
Restoring both algebraic diagonals costs at most $2m$ in the unnormalized sum. The measured diagonal contributes at most $m$. This gives the first estimate.

In a purification $\psi$ let the columns of $U,V'$ be $p_i\psi,p_i Z\psi$, respectively. Then $C=U^*U$, $W=V'^*V'$, $D=V'^*U$. Both trace terms $\operatorname{Tr}(WC)$ and $\|D\|_F^2$ are at most $\lambda_{\max}(W)\operatorname{Tr} C$. Also $W'=(ZU)^*(ZU)\le C$, and $[Z,p_i]=-s_i p_i/m$ gives $|W'_{ij}-W_{ij}|\le2/m$ by comparing columns of norms at most one. Consequently $\operatorname{Tr}(WC)\ge\operatorname{Tr}(WW')\ge\operatorname{Tr}(W^2)-2m$, proving (J1).

This test excludes a sample that merely alternates between stripe-only and pair-only branches. In any decomposition $\rho=\sum_b q_b\rho_b$, even without number conservation of the branches, $\lambda_{\max}(W_b)\le m\langle Z^2\rangle_b$ by the trace, and $\lambda_{\max}(W_b)\le\lambda_{\max}(C_b)+2$ by the preceding comparison. If the weighted average of $\min(\langle Z^2\rangle_b,\lambda_{\max}(C_b)/m)$ vanishes asymptotically, the joint probability tends to zero by convexity of the largest eigenvalue. The converse in (J1) concerns the specified pair channel. It does not certify phase stiffness, a unique microscopic mechanism or a particular pairing symmetry.

**Application to (7).** Here $m=4V$, $s_i=\epsilon_x$ on each orbital in cell $x$, and $Z=M_z/4$. For the unit vector $u_i=m^{-1/2}$,
$$
 \frac{u^*Wu}{m}
 =\frac1{256}\langle M_z(M_x^2+M_y^2)M_z\rangle .
$$
Indeed the total pair creator and annihilator preserve the symmetric subspace and their normalized commutator vanishes in the central sector. Equation (8) yields $\liminf F\ge (2m_*^4/(15\cdot256))^2$. In the very same readout, the averaged half-sample excess in pair units $[(N_A^{(1)}+N_A^{(2)})/2-SV/2]$ exceeds or equals $\eta V$ with probability between $e^{-2C_\eta L^3}$ and $2e^{-c_\eta L^3}$ by independence before mixing and (10). Removing this event and its opposite leaves the positive joint lower limit unchanged for sufficiently small fixed thresholds. The opposite tail follows by exchanging halves. No claim of positive weight for joint order conditioned on an extreme segregation event is needed.

**Slater null theorem.** For any two Slater determinants, including different orbitals and arbitrary spin mixing, and for classical mixtures of such product inputs,
$$
 \Pr(|Y|\ge a)\le 2 e^{-ma^2/8}. \tag{J2}
$$
This includes dephasing the striped state in the complete electron occupation basis, which leaves **every** original charge probability unchanged. It also includes the spinful control formed from two spin copies of (13), whose completely filled half has the square of (13).

For a fixed phase the scalar inequality $e^{ty}\le\cosh t+y\sinh t$ holds for $|y|\le1$. Multiply over commuting outcomes, then average independently, obtaining
$$
 \mathbb E e^{tmY}\le (\cosh t)^m
 \left\langle\prod_i(1+X_i\tanh t)\right\rangle_{12}.
$$
In the expansion each direction of transfer must occur equally often, say on disjoint sets $I,J$ of $k$ orbitals each. For a Slater input the one-copy matrix element is, up to sign, the minor of its one-body projector on the $2k$ spin modes of $I$ and the $2k$ of $J$, by the determinant rule. The other copy uses reversed indices. For fixed $I$, the sum over $J$ of the absolute product of these two minors is at most one. Indeed the exterior power of each projector is a contraction, so the squared entries of any row or column, even before restriction to paired subsets, sum to at most one. Apply Cauchy–Schwarz. Summing over $I$ bounds the moment generating function by
$(\cosh t)^m(1+\tanh^2 t)^m\le(\cosh(2t))^m\le e^{2mt^2}$.
Use $t=\pm a/4$ and linearity under mixing. This bound concerns a specified null class. For general states without pair order (J1) guarantees vanishing joint probability without imposing an exponential rate.

**Operational separation from free states.** Write $\mathcal S$ for the convex hull of fixed-number Slaters, allowing different numbers in the mixture. If the joint event at threshold $a$ has population probability $p$, then in natural logarithms
$$
 \inf_{\sigma\in\mathcal S} D_{\rm rel}(\rho\Vert\sigma)
 \ge \frac12\left[p(ma^2/8-\log2)-\log 2\right]. \tag{J3}
$$
Apply monotonicity of quantum relative entropy under the randomized binary test to the two tensor squares. The classical binary relative entropy against probability $q$ is at least $p\log(1/q)-\log2$. Equation (J2) bounds $q$ and additivity gives (J3), also by continuity or the support convention at zero. Thus the distance in relative entropy is extensive in the ground state (7), even though a member of $\mathcal S$ exactly reproduces all its original number statistics. For a trace distance perturbation of size $\delta$ the measured probability drops by at most $2\delta$, by telescoping the tensor square. This conclusion is specific to number-conserving Slaters. A mixture over phases of paired Gaussian states is a different reference class.

There is also a direct wavefunction consequence. If a normalized pure input is $\sum_\ell a_\ell|\Phi_\ell\rangle$ in normalized Slaters, applying the square root of the joint event's positive measurement operator to two copies and using the triangle inequality and (J2) gives
$$
 \left(\sum_\ell|a_\ell|\right)^4 \ge (p/2)e^{ma^2/8}.
$$
For orthonormal determinants this forces exponentially many terms by Cauchy–Schwarz, even after optimizing the one-electron basis, and the perturbation bound preserves the conclusion at sufficiently small fixed error. For nonorthogonal expansions the assertion is about coefficient cost only.

**Unknown short-range channels.** On $2m$ one-electron modes, let the candidate pairs be any edges of bounded degree $\Delta$ between distinct modes. Keep the same global $Z$ with arbitrary individual mode weights of modulus at most one and denominator $2m$. For an edge use its two modes as the two mixer labels. Greedy edge coloring gives at most $2\Delta-1$ matchings when $\Delta\ge1$. In one matching retain only its edges in the sum for $Y$, still dividing by $m$. For unmatched modes measure their combined counts directly. The preceding proofs apply with all matrix dimensions bounded by $m$, the commutator coefficient now the sum of the two weights divided by $2m$. In particular (J1) and (J2) keep their constants. For the full edge matrix $W$,
$$
 \max_j\|W_{jj}\|\le \|W\|\le\sum_j\|W_{jj}\| ,
$$
where $jj$ denotes a matching principal block. This follows by writing $W$ as a Gram matrix and adding the operators of the column blocks times their adjoints. Choosing a matching uniformly per shot therefore detects an extensive eigenvalue for the union in the same positive-liminf sense, even if the best matching varies with size. A fixed-range singlet is a linear combination in this space. Detection in the union alone does not identify the relative bond signs of a $d$-wave order parameter.

**Order of limits and a selected ground state.** Finite-volume joint order need not survive in a fixed observation window. For instance put a fully alternating double/empty stripe in one of two equal slabs and a symmetric equal-amplitude superposition of all patterns of half as many pairs as orbitals in the other slab. Use even lengths with both sublattices balanced in each slab and mix uniformly over translates. Both slabs have the same mean density. With $m$ total orbitals the first slab supplies $Z=\pm1/4$ up to an error of root mean square $O(m^{-1/2})$ from the second slab (sampling without replacement). For $n=m/2$ orbitals in that slab the off-diagonal pair matrix entries are $(n/2)^2/[n(n-1)]$ by counting placements. For the global uniform unit vector $u$, this yields $u^*Cu/m\to1/16$ and $u^*Wu/m\to1/256$ since the error in replacing $Z$ on the state vector tends to zero and the averaged pair operator has norm at most one. Yet every fixed window sees a mixture of the two bulk states in the thermodynamic limit. The probability of meeting a seam tends to zero. For a local interpretation we take that limit first and only then enlarge the window.

**Theorem 7.** For (7) take the stripe-selected filtered subsequence of Section 4 and any convergent local subsequence thereof. Its limiting ground state has nonzero mean stripe and nonvanishing joint test probability on increasing even primitive squares. On those same squares it obeys both sides of (20) at zero temperature, including saturation, with possibly changed constants.

**Proof.** Write $\Phi_L=F_L\Psi_L/\|F_L\Psi_L\|$ and pass further so the unfiltered local limit $\omega$ also exists. The selected limit $\omega_I$ on the projected cells satisfies $\omega_I\le C_I\omega$ as positive functionals, where $C_I$ is the inverse limiting filter norm squared. Indeed for each fixed local operator $A$ one has $\|[A,F_L]\|\to0$. Expand in local matrix units, each connecting occupations with stripe change $O_A(1/V)$, and use the Lipschitz constant $\log L$. Thus $\|A F_L\Psi_L\|\le\|A\Psi_L\|+o(1)$. This proves domination on local squares, with the same constant for every fixed support after taking the limit. In particular the upper bound of (20) survives.

For even squares $B$ put $M_j(B)=|B|^{-1}\sum_{i\in B}\epsilon_i S_i^j$. The selected stripe mean is at least $a>0$ for every such window, by invariance under translations preserving the two sublattices. The same commutative moment argument as in (8) applies as $r\to\infty$ with commutator error $O(r^{-2})$. Along every common moment subsequence the selected limiting law is dominated by $C_I$ times the unfiltered law, by testing polynomial squares and uniform approximation. The latter is rotation invariant and gives zero mass to the nonzero vertical axis. The selected law has positive mean vertical component, so it assigns positive mass to points with both nonzero vertical and nonzero transverse components. Therefore the mixed fourth moment in (8) for windows has strictly positive liminf (otherwise take a common subsequence attaining zero). The local state still commutes with window number by global gauge invariance. Apply (J1) with $m=4|B|$ and the uniform mode as before. In a window the normalized pair commutator contributes at most $O(1/|B|)$, which vanishes. In particular this iterated test excludes any fixed decomposition of the limiting state into branches in which either the window stripe second moment or the normalized largest pair eigenvalue tends to zero in each branch, by bounded convergence and the branch bound after (J1). Extremality is not needed.

For the lower tail estimate one cannot reverse the domination of states. Fix $r$ first, use the buffer and $s$ of Section 10, put $G=P_{\ge gr^2}^{D_0'}$ and $T=H_J-E_L(0)I$. Write $p=\|G\Phi_L\|^2$. The excluded sector of the buffer has density less than one pair per cell. By the upper bound for the unfiltered state on the buffer and the bounded normalization cost, $p\ge1/2$ for large $r$ and then sufficiently large $L$. The filtered vectors have nonnegative entries and $\langle T\rangle_{\Phi_L}=o(1)$, hence $\|(1-e^{-sT})\Phi_L\|^2\le s\langle T\rangle_{\Phi_L}=o(1)$ at fixed $r$. The entrywise return bound gives
$$
 \langle P_F\rangle_{\Phi_L}+o(1)
 \ge e^{-2Csv}\langle G\Phi_L|e^{-2s(H_o-E_L(0))}|G\Phi_L\rangle .
$$
Here $G$ commutes with the exterior Hamiltonian. Since $H_o-E_L(0)\ge-Cv$ and its full expectation is at most $Cv+o(1)$, its expectation in the normalized $G$ vector is at most $(2Cv+o(1))/p$. Jensen now gives a lower bound of order $\exp(-C' r^3)$ after taking $L\to\infty$. Use the sector of totals at most $g(v-r^2)$ for emptiness and the other upper tail for its complement. This proves the assertion for both signs without a uniform-in-$L$ estimate on the inverse of the filter.

### 12. Scope, comparisons and checks

The pressure conversion and the interference test answer different parts of one inference problem. For instance one can measure the two-copy average in a primitive square of (20) along with the stripe and mixer readouts. As for the slab, independence bounds the positive tail between the square of the one-copy probability and twice that probability. Typical fluctuations at zero temperature retain order $\sqrt{r\log r}$ by independence, (21)'s variance comparison and its fourth-moment proof. All these unrotated region statistics, from the typical scale to saturation, are exactly unchanged by complete local number dephasing. The joint readout separates these states at fixed thresholds and fixed statistical confidence without sampling a single exponentially rare event.

Complex rotations with a quadratic cost and trace Hölder estimates already appear in the work of Koma and Tasaki [23] and Benassi, Fröhlich and Ueltschi [24] on two-point decay. Here the path in (14) has an endpoint difference that inserts the measured observable. The pressure of its time derivative pays for the nonperiodic path, and cutting off the small spatial scales at the tilt in (17) removes a spurious logarithmic loss for macroscopic events. Conservation is necessary for this argument. With independent spins, $H=-\sum_i\sigma^x_i$ and $q_i=\sigma^z_i$, the field pressure is at most $\sum_i(\sqrt{1+h_i^2}-1)\le\sum_i h_i^2/2$, yet ground-state block variance equals the block volume.

Shastry [21] combines an uncertainty inequality with infrared bounds to obtain the small-momentum scale in a broken state with staggered first moment. We use the product with $M_x$ to work in the exact finite singlet where that first moment vanishes, then sum a window of momenta and control higher moments. Crawford, Ng and Starr [1, Theorem 1.1] obtained the thermal length cutoff for spin-half XXZ emptiness. Song et al. [12] found the multiplicative logarithm by modified spin waves with numerical comparison, and bipartite fluctuations are established diagnostics [13]. The new estimates derive the projective counting law from a static field inequality without a positive path measure, and prove both typical and extreme orders in a common singlet via (20)–(23). They give no universal logarithmic lower bound for systems with a charge gap. The pseudospin relation of density and pair order [9], numerical phase-separation tests in supersolids [10], and superextensive free-fermion holes [11] all predate this construction. Equation (7) has locked symmetry components. It leaves open the fate of the coexistence under generic anisotropy and does not settle the doped Hubbard question of [7].

Kraus et al. [25] develop fermionic pairing witnesses. Even the exponential order in (J2) can be inferred from concentration of determinantal measures [22]. Conditional on phases, the output of a pure product Slater input is Slater, with a projection determinantal law of rank at most $4m$. The Hamming Lipschitz constant of $mY$ is one. Its conditional mean is a sum of bounded single-orbital functions of independent phases with zero overall mean by number conservation of each input. Theorem 3.1 of [22] and Hoeffding therefore suffice for exponential order by splitting the threshold, with the zero-rank case trivial. We give the direct minor bound with explicit constant and use it jointly with the stripe-weighted spectral test.

Two-copy mixing, phase-sensitive pair detection and efficient pairing protocols [14,17,18,20] are established. Mark et al. use global controls and a mapping, and Weitenberg et al. address phase-sensitive, including $d$-wave, correlations. Our result concerns a joint criterion for mixtures, a uniform exponential bound for product Slater mixtures, and its cost consequences under assumed local phase control. No advantage in hardware or reconstruction of pair symmetry is claimed. Independent copies are essential to the criterion. An arbitrary correlated preparation need not satisfy it. Positive joint weight does not establish charge stiffness or select a unique thermodynamic pure phase.

The analytic proofs are independent of numerical data. Run `node reproduction/verify-slab.mjs` for the determinant check of (13). Floating-point last digits depend on the runtime. For additional finite checks run `python3 reproduction/check.py` with NumPy and SciPy. These test the finite measurement and partition identities only.

## 参考文献

1. N. Crawford, S. Ng and S. Starr, *Emptiness formation probability*. Communications in Mathematical Physics **345**, 881–922 (2016). [Article](https://doi.org/10.1007/s00220-016-2689-5) and [full manuscript](https://arxiv.org/abs/1410.3928).
2. E. H. Lieb and D. C. Mattis, *Ordering energy levels of interacting spin systems*. Journal of Mathematical Physics **3**, 749–751 (1962). [Article](https://doi.org/10.1063/1.1724276).
3. E. Jordão Neves and J. Fernando Perez, *Long range order in the ground state of two-dimensional antiferromagnets*. Physics Letters A **114**, 331–333 (1986). [Article](https://doi.org/10.1016/0375-9601(86)90571-2).
4. F. J. Dyson, E. H. Lieb and B. Simon, *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*. Journal of Statistical Physics **18**, 335–383 (1978). [Article](https://doi.org/10.1007/BF01106729). A derivation with explicit field conventions is J. E. Björnberg and D. Ueltschi, Corollary 5.3 in [Reflection positivity and infrared bounds for quantum spin systems](https://arxiv.org/abs/2204.12896).
5. I. Arad, T. Kuwahara and Z. Landau, *Connecting global and local energy distributions in quantum spin models on a lattice*. Journal of Statistical Mechanics (2016) 033301. [Article](https://doi.org/10.1088/1742-5468/2016/03/033301).
6. W. De Roeck, C. Maes, K. Netočný and M. Schütz, *Locality and nonlocality of classical restrictions of quantum spin systems with applications to quantum large deviations and entanglement*. Journal of Mathematical Physics **56**, 023301 (2015). [Article](https://doi.org/10.1063/1.4906767).
7. H. Xu and collaborators, *Coexistence of superconductivity with partially filled stripes in the Hubbard model*. Science **384**, eadh7691 (2024). [Article](https://doi.org/10.1126/science.adh7691).
8. D. Bourgund and collaborators, *Formation of individual stripes in a mixed-dimensional cold-atom Fermi–Hubbard system*. Nature **637**, 57–62 (2025). [Article](https://doi.org/10.1038/s41586-024-08270-7).
9. S. Q. Shen and X. C. Xie, [Pseudospin SU(2) Symmetry Breaking, Charge Density Wave and Superconductivity in the Hubbard Model](https://arxiv.org/abs/cond-mat/9504019) (1995 preprint).
10. G. G. Batrouni and R. T. Scalettar, [Phase separation in supersolids](https://doi.org/10.1103/PhysRevLett.84.1599) (2000).
11. G. Gouraud, P. Le Doussal and G. Schehr, [Hole probability for noninteracting fermions in a $d$-dimensional trap](https://arxiv.org/abs/2104.08574) (2021 preprint).
12. H. F. Song, N. Laflorencie, S. Rachel and K. Le Hur, [Entanglement Entropy of the Two-Dimensional Heisenberg Antiferromagnet](https://doi.org/10.1103/PhysRevB.83.224410) (2011).
13. S. Rachel et al., [Detecting Quantum Critical Points using Bipartite Fluctuations](https://arxiv.org/abs/1110.0743) (2011 preprint).
14. T. Kitagawa et al., [Phase sensitive measurements of order parameters for ultracold atoms through two particles interferometry](https://arxiv.org/abs/1001.4358) (2010 preprint).
15. K. Kubo and T. Kishi, [Rigorous bounds on the susceptibilities of the Hubbard model](https://doi.org/10.1103/PhysRevB.41.4866) (1990).
16. T. Miyao, [Upper bounds on the charge susceptibility of many-electron systems coupled to the quantized radiation field](https://arxiv.org/abs/1405.0112) (2014 preprint).
17. D. K. Mark et al., [Efficiently Measuring $d$-Wave Pairing and Beyond in Quantum Gas Microscopes](https://doi.org/10.1103/dqyf-kl8x) (2025).
18. C. Weitenberg et al., [Protocols for a many-body phase microscope](https://arxiv.org/abs/2602.12142) (2026).
19. E. H. Lieb, [Two theorems on the Hubbard model](https://doi.org/10.1103/PhysRevLett.62.1201) (1989).
20. H. Pichler et al., [Thermal vs. Entanglement Entropy: A Measurement Protocol for Fermionic Atoms with a Quantum Gas Microscope](https://arxiv.org/abs/1302.1187) (2013 preprint).
21. B. S. Shastry, [Bounds for correlation functions of the Heisenberg antiferromagnet](https://physics.ucsc.edu/~sriram/papers/paper_55.pdf), J. Phys. A 25, L249–L253 (1992).
22. R. Pemantle and Y. Peres, [Concentration of Lipschitz functionals of determinantal and other strong Rayleigh measures](https://arxiv.org/abs/1108.0687) (2014).
23. T. Koma and H. Tasaki, [Decay of superconducting and magnetic correlations in one- and two-dimensional Hubbard models](https://doi.org/10.1103/PhysRevLett.68.3248) (1992).
24. C. Benassi, J. Fröhlich and D. Ueltschi, [Decay of correlations in 2D quantum systems with continuous symmetry](https://arxiv.org/abs/1612.02478) (2016 preprint).
25. C. V. Kraus et al., [Pairing in fermionic systems](https://arxiv.org/abs/0810.4772) (2009).
