# Layer balance, the full pair spectrum and zero-source charge stripes in electron bilayers

## 摘要

Does a stripe allow an interlayer condensate with no uniform component? For two interacting time-reversed layers coupled by antiferromagnetic rung exchange we bound the largest eigenvalue of the entire interlayer two-particle matrix by the square root of twice the uniform singlet intensity. The implication from condensation to uniform pairing requires neither bounded pair size nor a prescribed spin wavefunction. We give a spin-rotation-invariant projected electron model on a connected two-dimensional graph in which the unique balanced canonical ground state has spontaneous period-four charge order and uniform rung order, including a joint lower bound. In a different, strongly imbalanced member of the mirror class, the full canonical ground ensemble has spontaneous period-two stripes and macroscopic period-four pairing but bounded uniform structure factor. Both examples use local, designed intralayer interactions. The results concern equal-time order and do not establish superfluid stiffness.

## 精确命题

For the layers and ensembles defined below, write $R=\sum_i R_i$, $V$ for the sites per layer and $\lambda$ for the top eigenvalue of the interlayer pair Gram matrix in a normalized one-particle orbital basis. For the finite-range corollaries we assume uniformly bounded sizes of fixed-radius balls. We ask whether coherence of order $V$ in that spectrum forces $\langle R^\dagger R\rangle$ of order $V^2$, whether actual unpinned stripes and pair order can occur together at fixed density, and what fails on removing charge balance. Theorems 1–2 give finite-range and phase-probe comparisons, including a quantitative bias experiment in a pinned array. Theorem 3 gives the unrestricted bound $\lambda^2\le 2\langle R^\dagger R\rangle$. Theorems 4–5 answer the two zero-source questions by separate constructions. Neither is a phase diagram of the finite-source array.

## 正文

### Physical setting and prior work

Numerical calculations on doped Hubbard systems find competition and coexistence between stripes and superconductivity. A stripe may modulate the magnitude of an otherwise uniform pair field. A pure pair-density wave would additionally place the leading pair coherence at nonzero center-of-mass momentum without an extensive uniform component. The two possibilities are distinguishable in a number-conserving pair structure factor. We study pairs made from an electron in each of two layers. Earlier bilayer simulations find strong rung-singlet correlations, and layer-polarized ladders can exhibit oscillatory correlations. A theorem that holds at balance can identify a microscopic condition which these finite-momentum instabilities must escape. [Xu et al., Science](https://doi.org/10.1126/science.adh7691) · [Qu et al.](https://doi.org/10.1103/PhysRevLett.132.036502) · [Oh, May-Mann and Zhang, preprint](https://arxiv.org/abs/2602.04945)

Let $\Lambda$ contain $V$ sites in one layer. Write $a_{i\sigma}$ for an annihilation operator in its physical Hilbert space, with the no-double-occupancy projection where specified. Let $\Theta$ be a fixed antiunitary identification with the second layer, chosen as physical spin time reversal in the same site basis. We use a bar for $\Theta X\Theta^{-1}$. The second layer has Hamiltonian $\bar K$ when the first has Hamiltonian $K$. Each $K$ preserves particle number and may include hopping, interactions, frustration and spatially varying potentials. The external fields used to select a stripe domain must keep this identification. Initially there is no single-electron interlayer hopping. The interlayer term is a sum of antiferromagnetic exchanges $J_i(\mathbf S_{1i}\cdot\mathbf S_{2i}-n_{1i}n_{2i}/4)$, $J_i\ge0$. We use units in which $k_B=1$.

We consider the Gibbs ensemble at equal chemical potentials, a fixed equal-number sector $N_1=N_2=n$, or the ensemble restricted to $N_1-N_2=0$. Statements at zero temperature hold for the corresponding Gibbs limit and limits selected by compatible fields. They need not hold in arbitrary vectors from a degenerate ground space. All limiting inequalities below apply along sequences of these finite systems. They require no assumption that the stripe period or the pair form factor is selected spontaneously.

With physical layer order $1,2$, define the normalized singlet and the rung operator
$$
 P_{ij}^{\dagger}
 =\frac{c_{1i\uparrow}^{\dagger}c_{2j\downarrow}^{\dagger}
             -c_{1i\downarrow}^{\dagger}c_{2j\uparrow}^{\dagger}}{\sqrt2},
 \qquad R_i=P_{ii}.
$$
Set $G_{ik}=\langle R_i^\dagger R_k\rangle$ and $S_R(0)=V^{-1}\sum_{ik}G_{ik}$. An extensive structure factor means $S_R(0)/V$ has positive lower limit, or positive upper limit if the hypothesis is along a subsequence. Its normalization measures pair coherence and is different from charge stiffness. The positions of both electrons are physical. The matched spin and phase conventions are the same as those of a spatially uniform external pair source.

### Comparison for all finite-range interlayer singlets

**Theorem 1.** The rung kernel is real and entrywise nonnegative. Every pair of interlayer singlets obeys
$$
 \big|\langle P_{ij}^{\dagger}P_{kl}\rangle\big|^2\le G_{ik}G_{jl}. \tag{1}
$$
For $P_W=\sum_{ij}W_{ij}P_{ij}$, define $r(W)=\max_i\sum_j|W_{ij}|$ and $c(W)=\max_j\sum_i|W_{ij}|$. Then
$$
 \langle P_W^\dagger P_W\rangle\le r(W)c(W)\,V S_R(0). \tag{2}
$$
In particular the normalized structure factor $V^{-1}\langle P_W^\dagger P_W\rangle$ of any family with uniformly bounded $r(W)$ and $c(W)$ (in particular, bounded coefficients at fixed range on lattices with uniformly bounded ball sizes, also after multiplication by a plane wave) cannot grow faster than a constant times $S_R(0)$. For a set of bonds of maximal outgoing and incoming degrees $d_o,d_i$, let $\Gamma$ be its singlet pair Gram matrix. In the projected space,
$$
 \frac{S_R(0)}{V}\ \ge\ \frac{1}{d_o d_i}\left(\frac{\lambda_{\max}(\Gamma)}{V}\right)^2 . \tag{3}
$$
This last statement permits the leading natural orbital to be unknown and spatially nonuniform.

*Reflection in the layer index.* Represent the physical layer-1 annihilator by $a\otimes I$ and the layer-2 annihilator by $(-1)^{N_1}\otimes a_2$. This implements cross-layer anticommutation. The unitary on the first factor with eigenvalue $(-1)^{n(n-1)/2}$ in sector $n$ sends $a^\dagger(-1)^{N_1}$ to $a^\dagger$. It leaves number-preserving first-layer terms fixed. The physical singlet becomes
$$
 P_{ij}^\dagger=2^{-1/2}\sum_\sigma a_{i\sigma}^{\dagger}\otimes\overline{a_{j\sigma}^{\dagger}}
$$
in this representation. Spin reversal gives $\overline{S^a}=-S^a_2$ and $\bar n=n_2$. Thus the unperturbed Hamiltonian has the form
$$
 H=K\otimes I+I\otimes\bar K-\sum_\alpha g_\alpha C_\alpha\otimes\bar C_\alpha,\qquad g_\alpha\ge0. \tag{4}
$$
For the stated exchange the $C_\alpha$ are $S_i^a$ or $n_i$, with coefficients $J_i$ or $J_i/4$. Compressing electron operators to the projected one-layer Hilbert space preserves this representation.

For finite inverse temperature $\beta$, expand the exponential in the last sum of (4) about the commuting one-layer terms. Each ordered integral has nonnegative weight and integrand $M\otimes\bar M$, where $M$ is a time-ordered product of $e^{-sK}$ and the same ordered list of $C_\alpha$. The series converges in norm in each finite system. In a fixed equal-number sector the numerator of $\langle X\otimes\bar Y\rangle$ is the sum or integral of
$$
 \operatorname{Tr}(\Pi_n M X)\,\overline{\operatorname{Tr}(\Pi_n M Y)}
$$
with these nonnegative weights. The full trace uses $\Pi_n=I$ in this formula. Projection to equal layer numbers without specifying $n$ sums the matching terms over $n$. This proves positivity of the sesquilinear form $(X,Y)\mapsto\langle X\otimes\bar Y\rangle$ and its Cauchy–Schwarz inequality. The argument applies to arbitrary interacting $K$. It is an application of reflection positivity in the tensor-product space. [Jaffe and Janssens](https://doi.org/10.1016/j.jfa.2016.11.014) · [Lieb](https://doi.org/10.1103/PhysRevLett.62.1201)

*From local to macroscopic pairs.* For labels $\sigma,\tau$ put $X_{ik}^{\sigma\tau}=a_{i\sigma}^\dagger a_{k\tau}$. Then
$$
 \langle P_{ij}^\dagger P_{kl}\rangle
  =\tfrac12\sum_{\sigma,\tau}\langle X_{ik}^{\sigma\tau}\otimes
                 \overline{X_{jl}^{\sigma\tau}}\rangle .
$$
On a rung the sum is a sum of squared norms for the positive form, so $G_{ik}\ge0$. Cauchy–Schwarz on the direct sum of the four spin components proves (1) with coefficient one. Multiplying its square root by $|W_{ij}W_{kl}|$ and applying Cauchy–Schwarz in the four indices, the factor containing $G_{ik}$ is bounded by $r(W)^2\sum G_{ik}$, and the one containing $G_{jl}$ by $c(W)^2\sum G_{jl}$. This gives (2).

For (3), the projected singlet has norm at most one. If $\lambda>0$ and $\psi$ is a normalized eigenvector of $\Gamma$, then $\lambda|\psi_e|^2\le\Gamma_{ee}\le1$ for every bond. Use (2) with $W=\psi$ and $r(W)\le d_o/\sqrt{\lambda}$, $c(W)\le d_i/\sqrt{\lambda}$. This yields $\lambda^2\le d_o d_i V S_R(0)$. The proof applies to all fixed degrees, including a finite number of microscopic bond orientations. This finite-degree argument alone does not bound a pairing channel of range increasing without control with system size.

The ensemble assumption has a sharp limitation. Consider uncoupled projected rungs with local Hamiltonian $J(\mathbf S_1\cdot\mathbf S_2-n_1n_2/4)+(J/2)(n_1+n_2)$, $J>0$. The empty state and the normalized rung singlet both have energy zero. A single electron or a triplet costs positive energy. Use $R_Q=\sum_r e^{iQ\cdot r}R_r$ and $S_R(Q)=\langle R_Q^\dagger R_Q\rangle/V$. Consequently $(\sum_r e^{-iQ\cdot r}R_r^\dagger)^n|0\rangle$, when normalized, is a balanced pure ground state for every reciprocal-grid $Q$. If $\sum_r e^{iQ\cdot r}=0$, counting empty and occupied rungs gives $S_R(Q)=n(V-n+1)/V$ and $S_R(0)=n(n-1)/[V(V-1)]$. Indeed, for distinct sites $i,j$ the matrix element is $n(V-n)e^{iQ\cdot(r_i-r_j)}/[V(V-1)]$ and the diagonal is $n/V$. For $n/V$ tending to a number strictly between zero and one, this state has a single extensive finite-momentum component. It is one chosen vector in an extensively degenerate ground space, outside the equilibrium-state claim of Theorem 1. For an equilibrium stripe domain selected by matched density fields, all inequalities hold at each field and volume and pass to the corresponding ordered limits. This distinction matters when inferring an ordered phase from trial wavefunctions.

In a stripe supercell a finite-momentum harmonic of an already uniform condensate is allowed. Equations (1)–(3) exclude a finite-range interlayer condensate that has macroscopic weight at finite momentum and no macroscopic uniform rung weight. They also constrain divergent finite-range structure factors in geometries with only algebraic order. They leave the possibility of no interlayer condensate, multiple modes, layer-internal pairing and higher-charge order open.

### Static phase-sensitive response

**Theorem 2.** Add a set of local rung pair sources with independently chosen phases in the fixed electronic hopping gauge,
$$
 H(\theta)=H-\sum_i h_i\big(e^{i\theta_i}R_i^\dagger+e^{-i\theta_i}R_i\big),\qquad h_i\ge0 .
$$
For any finite system, all temperatures and all $h_i$,
$$
 F(\theta)\ge F(0). \tag{5}
$$
Use the grand trace with equal layer chemical potentials or restrict it to $N_1-N_2=0$. A fixed-$(n,n)$ projected Hamiltonian eliminates the source and does not define this experiment. Ground energies follow from the zero-temperature limit. With two sets of contacts, (5) compares a common phase with a relative phase $\pi$, and with every other phase difference. For two matched contacts it gives a nonnegative static cross response wherever a second-order Taylor expansion in the two source amplitudes exists at zero. At a zero-temperature crossing we assert only the finite-source inequality unless differentiability to this order is established.

*Proof.* In the same tensor representation, each rung creation or annihilation source is a positive sum of terms $X\otimes\bar X$ multiplied by one phase factor. Insert these terms together with the exchange in the time-ordered exponential expansion. The trace of each term before its external phase is an absolute square, or a sum of such squares in the balanced-difference ensemble. The identity word gives a strictly positive contribution. The triangle inequality gives $|Z(\theta)|\le Z(0)$. The physical trace is real and positive, which proves (5). Indeed, when the expansion exists, simultaneous sign reversal is a global gauge rotation. If $F(u,v)=F(0,0)+a u^2+b v^2-\chi u v+o(u^2+v^2)$, then $F(t,-t)-F(t,t)=2\chi t^2+o(t^2)\ge0$ implies $\chi\ge0$. A free energy minimized at zero does not specify each Fourier coefficient of its logarithm. Equality between some phases is possible. At $t_\perp=0$ the two layer numbers are separately conserved in $H$. Here the probe injects a pair at one position and removes it at another. It measures spatial coherence of a pair spanning the layers. [A noninteracting junction comparison](https://doi.org/10.1103/PhysRevB.65.012504) · [Interacting junctions with negative coupling](https://doi.org/10.1103/PhysRevB.43.3740)

### Controlled loss of the phase inequality in a striped array

In this section only, we vary a physical layer bias in a single particle-number-conserving model family before turning on the same two contacts. One cell consists of two open chains with three sites $L,C,R$ per chain. The hopping in each chain is $-t$, the intrachain exchange on each nearest-neighbor bond is $J_\parallel(\mathbf S_i\cdot\mathbf S_j-n_in_j/4)$, and each rung has the same exchange with coupling $J_\perp$. Each site allows the three states $0,\uparrow,\downarrow$. In units $t=1$, use $J_\perp=1$, $J_\parallel=1/3$, and add
$$
 -\sum_{\ell=1}^2 n_{\ell C}-\mu(N_1+N_2)-b(N_1-N_2),\qquad \mu=-1/4 .
$$
The probe is $-h(X_L\pm X_R)$, $X_i=R_i^\dagger+R_i$, $h=\sqrt{2}/16$. The plus sign is common phase. We compare with the minus sign at the same bias, chemical potential and contact amplitudes. For $h=0$, the ground sector changes from $(N_1,N_2)=(2,2)$ at $b=0$ to $(2,1)$ at $b=3/4$. At fixed chemical potential the mean total density changes as well as the layer imbalance. The geometry and all couplings are identical.

Let $\delta(b)=E_\pi(b)-E_0(b)$ for this isolated cell. The local Hilbert space has dimension $3^6=729$. A second calculation based on exact integer arithmetic gives the following open energy intervals. All values in the table are in units of $t$.

| Bias $b$ | Bounds on $\delta(b)$ | Lower bound on the zero-source density-field energy increase |
| --- | --- | --- |
| $0$ | $(0.0337728282,\,0.0337728294)$ | $0.0029970638$ |
| $3/4$ | $(-0.0135478320,\,-0.0135478308)$ | $0.0190695042$ |

The last column uses $H+gO$, $g=1/32$, and
$$
 O=\sum_\ell\left[n_{\ell C}-(n_{\ell L}+n_{\ell R})/2\right].
$$
It compares $g>0$ to $g=0$ with both pair sources switched off. In particular the center is electron-richer than the mean of the two ends at both biases. The spin-degenerate ground sector, where present, is included in the statement. For the isolated cell the three positive zero-source transitions in layer difference, from 0 to 1, 1 to 2 and 2 to 3, occur respectively at approximately $b=0.634424$, $0.847187$ and $2.247316$ (see the zeroSourceBiasCrossings entries of the [response computation](reproduction/trimer-results.json)). With the fixed nonzero probes the first sector crossings occur at $b_\pi\in(0.6112173836,0.6112173848)$ and $b_0\in(0.6585380438,0.6585380450)$ for the alternating and common sources, respectively. The certificate compares every sector, including those of larger imbalance. On $0\le b\le3/4$ the isolated difference is constant up to $b_\pi$, equals $b_*-b$ between the two crossings, and is constant again above $b_0$. This follows because each sector energy shifts exactly by $-b(N_1-N_2)$. Its unique zero belongs to $b_*\in(0.6449902124,0.6449902136)$. The zero-source and finite-source thresholds probe different Hamiltonians. The isolated-cell static response $-\partial_{h_L}\partial_{h_R}E|_{h=0}$ is approximately $2.32313$ at zero bias and $-1.01046$ at $b=3/4$. It includes both particle addition and removal. The equal-time $\langle R_L^\dagger R_R\rangle$ values are approximately $0.21920$ and $-0.04961$. The sign reversal can be tested with either observable, with different normalizations and physical meanings. The separate response certificate bounds the two static response values within $(2.30,2.35)$ and $(-1.03,-0.99)$, respectively, by combining a finite-source difference with a spectral remainder bound.

**Spectral certification.** Canonical site and spin ordering fixes all fermionic signs. The Hamiltonian is block diagonal in $N_1-N_2$ and total $S^z$ even when the source is present. For a rational energy trial value one can count the eigenvalues below it using the inertia of the full set of real symmetric blocks. The choice of $h$ cancels the $1/\sqrt2$ singlet factor. Ordinary hopping, exchange, both sources, the bias and the density probe therefore all have rational matrix elements. Multiplication by a common denominator gives integer blocks. Fraction-free elimination gives exact signs of successive leading principal minors at the chosen endpoints. Each pivot sign is the ratio of successive minor signs by symmetric elimination. The number of negative pivot signs is the number of eigenvalues below the trial energy. The certificate uses endpoints that are not eigenvalues of the integer blocks or any of their leading principal submatrices. This ensures the stated intervals without a floating-point spectral assumption. The second script checks full-source energies and computes susceptibilities and densities. Its separate density tilt uses $O/2$ at the same numerical coupling. The density column in the table and the parameter window in (7) use the first script with the full $O$. All four Fock states on two sites containing one electron in each layer enter the spin exchange with its physical fermionic signs. [Exact certificate](reproduction/certify-trimer.mjs) · [Certified intervals](reproduction/trimer-certificate.json) · [Independent computation](reproduction/verify-trimer.mjs)

**Connected two-dimensional array.** Tile the plane with these cells along $x$ and $y$. Connect $R_n$ to $L_{n+1}$ within each layer, and each of the three sites to its counterpart in the next row, with ordinary projected electron hopping of amplitude $\tau>0$. Here $n$ counts cells along $x$. This gives eight added bonds per cell when each bond is counted once. The norm of a spin-summed projected hopping on one distinct bond is $\tau$: it exchanges the empty and singly occupied endpoints on the one-electron subspace. The Hamiltonian conserves both layer numbers in the absence of sources. The externally imposed period-three potential defines stripes parallel to $y$. The adjacent ends $R_n,L_{n+1}$ form a single matched contact stripe. Choose an even number of cells along $x$; the alternating arrangement gives $L_n$ phase $(-1)^n$ and $R_n$ phase $(-1)^{n+1}$, in the notation of real source signs. Each contacted stripe has a constant phase and neighboring contacted stripes have opposite phases. A common change of both source signs has no energy effect in an isolated cell.

Write $f_{\pi,\tau,T}$ and $f_{0,\tau,T}$ for the free energies per cell. If there are $M$ cells, the change in either total free energy due to the added hopping is at most $8M\tau$ by the Gibbs variational principle. At zero coupling the difference is exactly the isolated-cell difference at that temperature. Since the cell Hilbert-space dimension is 729, $E-T\log729\le F_T\le E$ for either isolated boundary-source choice. Uniformly in $M$,
$$
 \left| f_{\pi,\tau,T}(b)-f_{0,\tau,T}(b)-\delta(b)\right|
 \le16\tau+T\log729 . \tag{6}
$$
For example, throughout $0<\tau\le1/2048$, $0\le T\le1/2000$, the right side is less than $0.01111$. Both source energy signs in the table persist in the thermodynamic limit at the two specified biases. There is also a quantitative enclosure for every sign change of the connected array on $0\le b\le3/4$. Let $d=16\tau+T\log729$, smaller than the absolute values of both plateaus. The isolated-cell piecewise formula and (6) confine all zeros of the array difference to $[b_*-d,b_*+d]$. At least one zero is attained since the array difference is Lipschitz in $b$, with constant at most six per cell. For $\tau\le1/32768$ and $T\le1/8192$ this gives the enclosure $(0.64369,0.64629)$, including uncertainty in $b_*$. The bulk bound need not imply uniqueness inside this interval.

The density modulation itself can be certified on a smaller simultaneous interval. With both pair sources off, the concavity of the free energy per cell in the term $+g\sum O$ implies that its secant from zero to $g$ is a lower bound on the average $\langle O\rangle$ at zero perturbation. This also follows by using any zero-field Gibbs state as a variational trial state at $g$. For a ground-state ensemble the same argument applies. In (6) replace the two source choices by $g$ and $0$. Then
$$
 \frac1M\Big\langle\sum O\Big\rangle_{\tau,T,b}
 \ge 32\,[E_{\mathrm{cell}}(g,b)-E_{\mathrm{cell}}(0,b)-16\tau-T\log729] . \tag{7}
$$
Taking $0<\tau\le 1/32768,\ 0\le T\le 1/8192$ leaves a strictly positive density contrast at both biases, while both opposite phase preferences in (6) persist. This ties the sign comparison to actual charge stripes, with positive transverse electronic hopping, at each point of that window. The density order is pinned by the potential. The response in (6) is at a fixed nonzero source. Repeating phase-sensitive contacts makes the energy difference extensive even in an array of weakly coupled junctions, so (6) does not establish spontaneous finite-momentum superconductivity. The no-source exclusion (1)–(3) holds separately at balance and is not restricted to weak intercell coupling.

### Relation to earlier work and scope

A general partition-function reflection inequality was already proved for Majorana systems by Jaffe and Pedrocchi. Its structure helps explain why rephasing the matched sources costs free energy. The model-specific content of (5) is the identification of the physical spin-singlet source and the layer and particle-number conditions under which the comparison works. [Jaffe and Pedrocchi, Proposition 8](https://doi.org/10.1007/s00023-014-0311-y)

In Kramers-symmetric auxiliary-field ensembles, Zhang and Bultinck bound the exchange contribution to bilinear correlations. A comparison of full connected correlations requires control of the direct contribution, for instance its vanishing in the channels compared. Here reflection relates two entire interacting Hilbert spaces, and the source-free comparison controls bounded row- and column-sum singlet probes without assuming a quadratic one-layer representation. The positive-cone method is established. The additional content is the constraint on the physical interlayer-pair sector, the phased many-contact free energy and its demonstrated limit in one model family. [Zhang and Bultinck](https://doi.org/10.1103/pxsx-33qy) · [Jaffe and Janssens](https://doi.org/10.1016/j.jfa.2016.11.014)

Mixed-dimensional optical ladders with suppressed interleg hopping and appreciable antiferromagnetic exchange have exhibited hole binding in real space. Gate-controlled sign reversal of a Josephson response has also been measured for a semiconductor quantum dot. The former anchors the Hamiltonian class and the latter the meaning of the phase-sensitive observable. Neither measurement supplies an input to the proofs or a measurement of striped bilayer condensation. Finite-momentum vertices in inequivalent hybridized layers, intralayer $d$-wave pairing and loss of a conserved layer charge are distinct regimes. [Hirthe et al., Nature](https://doi.org/10.1038/s41586-022-05437-y) · [van Dam et al., Nature](https://doi.org/10.1038/nature05018) · [Liu et al.](https://doi.org/10.1103/PhysRevLett.133.156503)

### The entire interlayer spectrum

**Theorem 3.** Let $a,b$ range over **spin orbitals**, $1,\dots,2V$, using the conjugate basis in layer two. In the tensor convention above, put $B_{ab}^\dagger=a_a^\dagger\otimes\overline{a_b^\dagger}$ and $\Gamma_{ab,cd}=\langle B_{ab}^\dagger B_{cd}\rangle$. For the matched ensembles of Theorem 1,

$$
 \lambda_{\max}(\Gamma)^2\le \langle I,\Gamma I\rangle_{\mathrm{HS}}
 =2\langle R^\dagger R\rangle,\qquad
 \frac{S_R(0)}{V}\ge\frac12\left(\frac{\lambda_{\max}(\Gamma)}{V}\right)^2 .
 \tag{8}
$$

Here $I$ is the identity matrix flattened in the two orbital indices. Conversely $\lambda_{\max}\ge S_R(0)$ by testing $I/\sqrt{2V}$. Thus Yang off-diagonal long-range order anywhere in the interlayer block and extensive uniform rung order are equivalent at positive density. The claim allows a natural orbital spread over all $V^2$ site pairs, triplet components, disorder and fragmentation. It does not apply to a pair taken from a single layer.

*Proof.* In fact $\Gamma$ acts on matrices by a completely positive map. In the word expansion for (4), let $A_{ac}=\operatorname{Tr}(\Pi_n M a_a^\dagger a_c)$ for each word and sector (use the full trace as appropriate). The summand in $\Gamma_{ab,cd}$ is $A_{ac}\overline{A_{bd}}$ times a common nonnegative weight including normalization. Hence the action is a sum or integral of $F\mapsto A F A^\dagger$. This remains true in finite-volume zero-temperature limits by closedness, or simply pass the final bound to the limit. As a Gram matrix it is also self-adjoint and positive on Hilbert–Schmidt space. A top eigenmatrix can be chosen Hermitian by taking real and imaginary Hermitian parts. For such an eigenmatrix $F=F_+-F_-$, replacing it by $|F|$ cannot decrease the Rayleigh quotient since $\operatorname{Tr} F_+\Gamma(F_-)\ge0$. Normalize the resulting positive top eigenmatrix $D$ to $\operatorname{Tr}D^2=1$.

For any unit vector $u$, the unit test $uu^\dagger$ represents removing electrons in two normalized conjugate orbitals. Each annihilator has norm at most one, including after projection as a compression. Therefore

$$
 1\ge\langle uu^\dagger,\Gamma(uu^\dagger)\rangle_{\mathrm{HS}}
 \ge\lambda(u^\dagger D u)^2 .
$$

For $\lambda>0$ this gives $1\le\|D\|_{\mathrm{op}}\operatorname{Tr}D\le\operatorname{Tr}D/\sqrt\lambda$. Testing $I$ in the same spectral inequality proves (8). Zero eigenvalue needs no argument. For a matching of bonds, (3) has a sharper coefficient for its restricted Gram matrix.

The argument uses the positive cone of matrices on spin orbitals. The Kramers auxiliary-field and fluctuating Gaussian bounds of Zhang and Bultinck and of Zhang concern the nonlocal Wick contractions under different hypotheses. We require a physical split into conjugate interacting layers and a positive word expansion. We neither assume Gaussian conditional states nor encompass arbitrary hybridized sign-free models. The two-particle spectrum itself is standard, including its use for nonuniform superconductivity [Wietek](https://doi.org/10.1103/PhysRevLett.129.177001).

### Zero-source coexistence in a projected, spin-symmetric system

**Theorem 4.** There is a size-independent finite-range choice of $K$ with projected sites, spin SU(2) symmetry, translation by one in $x$ and by four in $y$, and only the stated rung coupling $J_i=1$ between layers. Every allowed spin-preserving single hop along a connected two-dimensional set of bonds has a nonzero matrix element. At $N_1=N_2=V/2$ the ground state is unique. For

$$
 A=R/V,\qquad B=V^{-1}\sum_{x,y}e^{i\pi x/2}(n_{1,x,y}-1/2)
$$

the lower limits of $\langle B^\dagger B\rangle$, $\langle A^\dagger A\rangle$ and $\langle A^\dagger B^\dagger B A\rangle$ are all positive. The last test detects co-occurrence, which separate expectations could miss in a mixture of two disjoint phases. Translation symmetry forces $\langle B\rangle=0$ in finite volume. The Bragg peak breaks a symmetry of the Hamiltonian in the correlation sense. No pair field or period-four potential in $x$ is present.

*How the intralayer Hamiltonian is obtained.* On the full projected layer choose a strictly positive number-preserving matrix $\psi$. For $C_{i\alpha}=S_i^x,S_i^y,S_i^z,n_i/2$ define

$$
 \Phi(X)=\sum_{i,\alpha}C_{i\alpha}X C_{i\alpha},\qquad
 K\psi+\psi K=\Phi(\psi).                                      \tag{9}
$$

The positive sums of eigenvalues of $\psi$ give a unique Hermitian solution, which preserves number. Identifying a vector with its coefficient matrix in conjugate bases, (4) acts by $X\mapsto KX+XK-\Phi(X)$. In every fixed balanced block $\psi_n$ is a nonzero eigenvector of this linear operator with eigenvalue zero. Normalize it in Hilbert–Schmidt norm.

For clarity, (9) is a detailed-balance parent construction. If $\rho$ is proportional to $\psi^2$, conjugating a completely positive Heisenberg jump $X\mapsto L^\dagger X L$ by $X\mapsto \rho^{1/4}X\rho^{1/4}$ with $L=\rho^{1/4} C\rho^{-1/4}$ gives $X\mapsto CXC$. The Hermitian left and right terms with stationary vector $\psi$ then obey (9). Detailed balance, purification, the connection to Wightman order and classical weights for bosonic supersolids are prior mechanisms [Ding et al., Fang et al., Liu et al., Lu et al., Han and Kivelson]. Our restrictions are the fixed physical exchange, mobile projected electrons, exact canonical selection within one block and a simultaneous order estimate for their bare operators.

Here are direct spectral arguments. Hermitian and anti-Hermitian parts of an eigenmatrix give Hermitian eigenmatrices after multiplication by a scalar if needed. For Hermitian $X$, replacing it by $|X|$ leaves the $K$ energy unchanged and can only lower the energy from $-\Phi$, by the nonnegative cross trace of its positive and negative parts as in Theorem 3. A positive ground matrix therefore exists and has positive overlap with $\psi_n$, proving that the minimum is zero. If $Y\ge0$ is a ground matrix and $v\in\ker Y$, the quadratic form of (9) with $Y$ in place of $\psi$ shows $Y^{1/2}C_{i\alpha}v=0$ for all $i,\alpha$. The equation then gives $YK v=0$. Hence irreducibility of $K$ and the $C$ on that number sector forces every nonzero positive ground matrix to be definite. Any other independent Hermitian ground matrix would give a singular nonzero positive combination with $\psi_n$ by varying its coefficient to the first boundary of the positive cone. This proves uniqueness under irreducibility.

*Weights and locality.* Take a torus of width $2m$, height $m$, $4\mid m$, sending $m$ to infinity. In a projected occupation string $s$ put $z_i=2n_i-1$. Choose $k_*,k_0,k_1,k_2,k_3>2$ linearly independent over the rationals, for instance square roots of $5,7,11,13,17$ respectively (independent sign flips in their multiquadratic field). Define

$$
 W(s)=\sum_{x,y}\big[k_{y\bmod 4}z_{x,y}z_{x,y+1}-k_*z_{x,y}z_{x+2,y}\big],
 \qquad D_s=e^{W(s)/2},\qquad \psi=U D U^\dagger .
$$

Use four layers of gates, first for direction $(0,1)$ then $(1,1)$, in each case first from even rows and then from odd rows. Each step is a matching. The gate from $i$ to $j$ is $\exp(\epsilon L_{ji})$, where

$$
 L_{ji}=\sum_\sigma(a_{j\sigma}^\dagger a_{i\sigma}-a_{i\sigma}^\dagger a_{j\sigma}).
$$

These choices preserve the stated translations and spin rotations. Since the spin components in $\Phi$ are summed isotropically, uniqueness of the Sylvester solution transfers the symmetries to $K$. The occupation basis may be taken real for $D$ and $U$. For $C'=U^\dagger C U$ each contribution to $U^\dagger K U$ has entries

$$
 (C'DC')_{st}/(D_s+D_t).
$$

The support of $C'$ lies in a bounded gate neighborhood. Outside it $s,t$ and the intermediate string must agree. Factors in $D$ from bonds entirely outside that neighborhood cancel, so only the neighborhood and its classical interaction neighbors enter. For the fermion signs, order the neighborhood first in the exterior algebra. Even local operators there act without exterior parity strings. The same ordering proves locality after restoring the original site labels. Conjugating back by $U$ preserves bounded range. This gives a finite list of uniformly bounded analytic local terms for all large tori, without a number-sector-dependent operator in the definition of $K$.

*Electron motion and irreducibility.* At angle zero, $\Phi(D)=ND$ and $K=N/2$ on the layer, where $N$ is its particle number. A dot denotes differentiation there. For a legal one-electron hop $t\to s$ on a gate edge in sector $n$, $\dot\psi_{st}=(D_t-D_s)L_{st}$ with $L$ the sum of gate generators. The two changed sites give zero in $\Phi(\dot\psi)_{st}$. Each common occupied site contributes $\dot\psi_{st}$, since the hopping is unchanged by a common spin flip there, $D$ is spin independent and $\sum_\alpha C_{i\alpha}^2=n_i$. Thus

$$
 \dot K_{st}=\frac{D_s-D_t}{D_s+D_t} L_{st}.                    \tag{10}
$$

The two outer vertical bonds below the lower endpoint and above the upper endpoint have distinct weights $k_{y-1},k_{y+1}$ (indices modulo four, lower row $y$). Each occurs only once in the changed vertical bonds. Each contributes a nonzero coefficient to $W(s)-W(t)$. Independence rules out a tie, including on diagonal hops. The fermionic sign in $L_{st}$ has unit magnitude. By locality there are only finitely many such matrix elements up to ordering signs and translations. For all sufficiently small fixed $0<|\epsilon|$ every one remains nonzero with a common positive lower bound in magnitude. These are generally environment-dependent hoppings. They connect the projected configurations even when they separate the two electrons of a rung singlet.

Local densities and spins generate the diagonal string projectors and all spin changes at occupied sites. Sandwiching $K$ between string projectors now supplies the matrix units of allowed hops. The two directions generate the torus, and edge transpositions on a connected graph generate all permutations of occupied and empty sites. Equal-bit interchanges can be omitted. The resulting string graph is connected, so the generated algebra is full. This proves the asserted canonical uniqueness.

*Canonical stripe estimate.* Before applying the gates, the one-layer charge marginal is proportional to $\exp W$ at $n=V/2$, since each string of charges has $2^n$ spin choices. Write $x=2u+p$, $p=0,1$ and $s_{puy}=(-1)^u z_{2u+p,y}$. Before conditioning, these are independent identical ferromagnetic Ising sheets of $N_0=m^2$ sites each, with all couplings above two. Here the unconstrained probability is defined directly on charges after removing the constant spin multiplicity. Each physical sheet particle count has a law $p_j=p_{N_0-j}$ by global sign reversal. The half-filling event has probability $\sum_j p_j^2\ge1/(N_0+1)$.

On one sheet use dual disagreement edges with weights at most $a=e^{-4}$ per edge. The allowed subgraphs have even degrees and zero total winding modulo two, by consistency of spins reconstructed from crossing parity. Each gives exactly two assignments. Decompose each deterministically into edge-disjoint simple cycles. For a prescribed edge-disjoint list with zero total winding modulo two, deletion injects configurations containing the list in their decomposition into allowed subgraphs, bounding the probability by $a$ raised to the total length. The decomposition need not be preserved by deletion.

There are at most $4N_0 3^{\ell-1}$ cycles of length $\ell$ by counting rooted non-backtracking walks. Set $b_m=(4N_0/3)(3a)^m/(1-3a)$. A cycle of length at least $m$ either has zero winding modulo two or belongs to a family of nonzero winding cycles, all this long. In the latter case the total parity is zero, so there are two with equal class or three with distinct nonzero classes summing to zero. A union bound and deletion bound the probability of any long cycle by $b_m+b_m^2+b_m^3$.

Each shorter cycle lifts to a plane polygon bounding a disk with at most $\ell^2$ sites, since its spans are smaller than $m$. With no long cycles all spins outside the disks agree by crossing parity. Thus $|M_p|=|\sum_{u,y}s_{puy}|\le N_0/2$ requires $Y=\sum_{\mathrm{short}}\ell^2\ge N_0/4$. Expanding the product of $1+(e^{\ell^2/m}-1)\mathbf{1}_{\mathrm{cycle\ present}}$ over candidate short cycles, each possible marked list permits deletion. Hence

$$
 \log {\mathbb E}e^{Y/m}
 \le\frac{4N_0}{3}\sum_{\ell=4}^{m-1}(3a)^\ell(e^{\ell^2/m}-1)
 \le\frac{4N_0}{3m}\sum_{\ell\ge4}\ell^2(3ea)^\ell <\frac{N_0}{8m}.
$$

Indeed $3ea<0.15$ and successive summands have ratio at most $25(0.15)/16$. By Markov's inequality and the conditioning estimate,

$$
 \Pr\{\min_p|M_p|\le N_0/2\mid n=V/2\}
 \le 2(N_0+1)(b_m+b_m^2+b_m^3+e^{-m/8})=:\delta_m .
$$

In this basis $B=(M_0+iM_1)/(2V)$, so $|B|^2\ge1/32$ except for that exponentially small probability.

*Bare pairing, joint test and domains.* The following argument for the pair intensity also works at arbitrary fixed gate angles for the stated eigenvector. For $X=a_{i\sigma}^\dagger a_{j\tau}$ let $Y=U^\dagger X U$. The matrix elements of $Y$ change only a bounded number of sites near the endpoints. Even in a basis with fermion ordering strings, exterior occupations are unchanged. Consequently $D_s/D_t\ge c>0$ whenever $Y_{st}\ne0$, with $c$ independent of the separation and volume. One may take $c=\exp[-4k_{\max}d]$ if the two neighborhoods together contain at most $d$ sites, counting at most four incident bonds per site. Then

$$
 \operatorname{Tr}D Y D Y^\dagger\ge c\operatorname{Tr}D^2 YY^\dagger.
$$

Use traces in sector $n$ and sum over distinct $i,j$ and spins. On projected sites $\sum_{i\ne j,\sigma,\tau}XX^\dagger=2n(V-n)I$ by counting occupied-empty pairs. The reflection formula used for (1) for $G_{ij}$ in the pure positive matrix state gives
$\langle A^\dagger A\rangle\ge c n(V-n)/V^2=c/4$ after division by $2V^2\operatorname{Tr}D^2$. This lower bound is for actual rung removal, without dressing the observable in the physical model.

Let $\Omega$ be the normalized vectorized $D_n$. At angle zero restrict its strings to each of the four open sign quadrants of $(M_0,M_1)$ and normalize to $\Omega_q$. Translation by one in $x$ cycles the quadrants, and ties have probability at most $\delta_m$, so their weights approach $1/4$. In a quadrant the same pair estimate holds at angle zero up to $o(1)$: for a typical occupied-empty hop the altered string stays in the quadrant because each sheet sum changes by at most four. In the trace sum keep just those typical initial strings, using the same $c$ with $d$ enlarged if necessary. For either the full vector or a quadrant vector the atypical norm is $O(\sqrt{\delta_m})$. Pair removal at one site changes the complex eigenvalue of $B$ by at most $1/V$, so the image under $A$ of the typical space lies in $|B|^2\ge1/64$ for large volumes. Since $\|A\|\le1$ this proves

$$
 \liminf \|BA\Omega_q\|^2\ge c/256,\qquad
 \liminf \|BA\Omega\|^2\ge c/256 .
$$

Each quadrant also has both signed Fourier components of $\langle B\rangle$ of magnitude at least $1/8-o(1)$ with the specified signs. Conjugating $A,B$ by $\mathcal U=U\otimes\bar U$ changes each operator in norm by at most $C|\epsilon|$, by telescoping the bounded number of gates touching each summand in its finite light cone. The same estimate applies to $BA$ and the squared norms on unit vectors. Thus a common fixed nonzero interval of small angles preserves strict positive lower bounds and the signs of the quadrant means. The complete dressed vector is the unique fixed-filling ground state already proved above.

There is more than a large finite-volume variance. With $H'=\mathcal U^\dagger H\mathcal U$ and $P_q$ the first-layer sign projector, $H'\Omega=0$ gives $H'P_q\Omega=[H',P_q]\Omega$. Each bounded local term changes each $M_p$ by at most a fixed number. Its commutator vanishes on typical strings. Summing over terms gives $\|H\mathcal U\Omega_q\|\le C' V\sqrt{\delta_m}$. The four sectors are orthogonal. By min-max the first four canonical energies lie between zero and $2C' V\sqrt{\delta_m}$, with only one exactly zero. Any local-limit subsequence of each dressed branch is a ground state for layer-number-preserving local tests, since $\langle O^\dagger [H,O]\rangle\ge-o(1)$ for every such fixed $O$ by canonical nonnegativity. These limits have distinct modulated densities by $4\times4$ periodicity and the signed means. For any fixed square window, averaging its normalized rung sum over all translates recovers $A$. Convexity of squared norm bounds the spatial average of the window intensities below by the full intensity. Periodicity reduces this to sixteen translates, so it passes to the local limit. Their normalized sums differ by boundary-to-area errors as the window grows. Hence every such branch retains rung order. Extremality of the limits is not required.

The design is tuned. All balanced blocks have minimum zero, so no positive inverse compressibility or selection of half filling by a chemical potential is asserted. The ground energy degeneracy across fillings does not affect uniqueness within the specified canonical sector.

### Removing balance can remove the uniform component

**Theorem 5.** Within the same class (4), now without site projection, there is a finite-range connected two-dimensional example with positive exchange on every rung and a strongly imbalanced fixed pair of layer counts. Its zero-source canonical ground ensemble has spontaneous period-two charge order, including on the orbitals carrying pair coherence. With $R_Q=\sum_i e^{iQX_i}R_i$ and $S_R(Q)=\langle R_Q^\dagger R_Q\rangle/V$,

$$
 S_R(0)=O(1),\qquad
 \lim S_R(\pi/2)/V=\rho(1-\rho)/(2\cdot724^2)>0 .
 \tag{11}
$$

Here $0<\rho<1$, $\rho\ne1/2$. This example is deliberately large, with spin-dependent interactions and a phase gradient in conditional hoppings. Momentum is in the fixed electronic gauge of the physical contacts. The conclusion is failure of a universal implication after dropping balance. It does not identify a critical polarization or imply spontaneous selection of a wavevector in an unbiased band.

*Orbitals and Hamiltonian.* Reset $m$ to the number of cells on a square torus of horizontal size divisible by four, both sides tending to infinity. Each cell $x$ contains a core and two link sites for its outgoing horizontal and vertical edges. Each of these three active sites carries $q=240$ additional auxiliary sites. One more site $F_x$ controls a local binary variable. Thus there are $A_0=3m$ active and $V=724m$ total sites per layer. All sites in a cell can have the same horizontal coordinate $X$ and distinct vertical offsets. In physical layer one use $f=\uparrow,g=\downarrow$, and in layer two the time-reversed $f=\downarrow,g=-\uparrow$. Conjugate every coefficient in going from layer one to two. The only interlayer terms are the original exchange including its density part, with $J=2$ at active sites, $1/1000$ at auxiliary sites and $J_F=1000$ on the control sites.

Use the following one-layer terms, writing $n$ for onsite charge, $u_i=n_{g,i}$ for active sites and $z_x=n_{g,F_x}$. Include
$$
 \sum_{i\ {\mathrm{active}}}n_{f,i}u_i+C,\qquad
 C=\sum_{i,\ a\ {\mathrm{attached\ to}}\ i}\sum_{s=f,g}(n_{s,a}-u_i)^2 .
$$
Add $J_F[n/4+n(2-n)]$ on each control site and the nonnegative term
$$
 \sum_x[(z_x+z_{x+e_x}-1)^2+(z_x-z_{x+e_y})^2].
$$
Together with exchange the control onsite term vanishes exactly on the two states with both layers empty or both full. On their orthogonal complement with projector $B_x$ it is at least $J_F/4$: a full-empty mismatch costs $J_F/2$, and a single occupancy incurs at least $J_F$ plus the linear term against exchange bounded below by $-J_F$.

Set $\nu_x=1/3$ when $z_x=1$, $1/2$ otherwise. For a link $e=(x,y)$ let $b_e=|e\rangle+\nu_x|x\rangle+\nu_y|y\rangle$, with the endpoint kets denoting cores. Put $D_i=\exp(i\pi X_i/2)$. The active kinetic term is
$$
 2\sum_e\left[\left|\sum_i b_{ei}u_i f_i\right|^2+
 \left|\sum_i b_{ei}D_i(1-u_i) f_i^\dagger\right|^2\right],
 \qquad |L|^2=L^\dagger L .
$$
Only phase differences occur, so translation by one cell is exact. Connect the active sites by core-link incidences and the auxiliary sites to their active sites. Include on each of these bonds
$$
 W_{ij}=(n_{g,i}-n_{g,j})^2-g_i^\dagger g_j-g_j^\dagger g_i\ge0.
$$
Indeed this vanishes on the empty and full two-mode states and has eigenvalues zero and two in the one-particle space. Connect each control site to its core by $(n_{f,F_x}+n_{f,F_{x+e_x}}-1)^2 W_{F_x,x}$, with commuting prefactor. All these terms vanish on the two ground patterns below. The active $f$ orbitals hop on a connected two-dimensional graph in the selected sector. Auxiliary sites are used to enforce the sector and do not provide conduction there.

*Enforcing the sector.* Fix only
$$
 N_1=A_0+2q A_0+r+m,\qquad N_2=A_0-(m-r)+m,
 \qquad 0 < r < m,\quad r/m\to\rho .
$$
The proposed patterns have $u_1=1,u_2=0$ on all active sites, full auxiliaries in layer one and empty in layer two, and identical alternating columns of full and empty control sites. On active sites use $c_i=f_{1i}$ and $h_i=D_i^* f_{2i}^\dagger$. In such patterns the exchange spin flips vanish by exclusion or parallel spins. Its diagonal part is $-n_{f1}n_{f2}$, giving $n_{c,i}n_{h,i}$ after adding the one-layer term. Thus the remaining Hamiltonian is exactly
$$
 2T+U_0,\quad T=\sum_{s=c,h}s^\dagger B s,\quad B=\sum_e|b_e\rangle\langle b_e|,
 \qquad U_0=\sum_i n_{c,i}n_{h,i},
$$
with $r$ particles of color $c$ and $m-r$ of color $h$.

To justify this reduction on the full fixed-number space, define the comparison $T$ using layer one's controls for both colors. With those bits held fixed let $C_0$ be the link-by-core matrix with entry $\nu_x$ at incidences. Since each link has two ends and each core degree four, $\|C_0\|^2\le2$. The nonzero spectrum of $B$ is that of $I+C_0 C_0^\dagger$ in $[1,3]$. Its kernel projector $P$ has core block $(I+C_0^\dagger C_0)^{-1}$ and link block $C_0(I+C_0^\dagger C_0)^{-1}C_0^\dagger$, from the graph of $-C_0$. Thus $p_i=P_{ii}\ge2/27$ even on the links. Write $\tilde s=Ps$, $\hat s=(I-P)s$ and $N_P,N_\perp$ for the two band counts summed over colors.

The projected local occupations $\tilde n_{si}=\tilde s_i^\dagger\tilde s_i$ lie between zero and $p_i$ by anticommutation. Multiply $(p_i-\tilde n_{ci})(p_i-\tilde n_{hi})\ge0$, divide by $p_i$ and sum. Since $\operatorname{Tr}P=m$,
$$
 N_P-m\le\sum_i\tilde n_{ci}\tilde n_{hi}/p_i,\qquad
 \sum_i\tilde n_{ci}\tilde n_{hi}\le3(U_0+N_\perp).
$$
The second bound follows by taking squared norms in $\tilde h_i\tilde c_i=h_i c_i-h_i\hat c_i-\hat h_i\tilde c_i$, moving $\hat h_i$ to the right and using contraction of the remaining annihilators. As $N_\perp\le T$, we have
$$
 T+U_0\ge k(N_c+N_h-m),\qquad k=2/83 .
 \tag{12}
$$
This holds blockwise for every choice of control bits and hence as an operator.

Let $D_g=\sum_i(1-u_{1i}+u_{2i})$, $E=\sum_a(2-n_{1a}+n_{2a})$ on auxiliaries, $B_b=\sum_x B_x$, $C_t=C_1+C_2$. Substituting both counts gives
$$
 N_c+N_h-m=D_g+E-\sum_x(n_{1,F_x}-n_{2,F_x})\ge D_g+E-2B_b,\qquad
 E\ge2qD_g-C_t .
$$
The last inequality holds for each attached spin separately by its mismatch penalty.

The active onsite and exchange energy is at least $U_0-3D_g$. Each correct spectator pattern is invariant for that onsite term and gives equality to $U_0$ locally. Else exchange is at least $-2$ and the local repulsion at most one. The two kinetic terms together are at least $T-6D_g-32B_b$. Indeed, keep just the electron square in layer one and hole square in layer two. At fixed controls and spectator bits let $v$ list the corresponding annihilators applied to a vector, $M$ mask the correct sites and $b$ have rows $b_e^\dagger$. Then $\|bv\|^2\le2\|bMv\|^2+6\|(I-M)v\|^2$. For the second layer replacing its controls in the ideal comparison by those of layer one affects at most four links per mismatch. Each link square has norm at most $3/2$, so even $12B_b$ would cover this replacement. Auxiliary exchange costs at most $E/1000$ since it vanishes for empty layer two there. All estimates are quadratic-form inequalities and need no simultaneous conservation of the masks. With (12) this gives, retaining also the two nonnegative column penalties $I_{\mathrm{col}}$,
$$
 H\ge(k-9)D_g+(k-1/1000)E+C_t+(250-32-2k)B_b+I_{\mathrm{col}}.
$$
Substitute $E\ge480D_g-C_t$. All remaining coefficients are positive since $480(k-1/1000)>9$. Thus a zero-energy vector is confined to the proposed patterns, with just the two translated choices of columns.

*Exact ground space.* In each pattern the flat one-body modes are spanned by $a_{x,s}^\dagger=s_x^\dagger-\nu_x\sum_{e\ni x}s_e^\dagger$ for color $s$. In a fixed order take the coefficient of $w^{m-r}$ in
$$
 \prod_x(a_{x,c}^\dagger+w a_{x,h}^\dagger)|0\rangle_{c,h}.
$$
The common spinor makes local double occupation impossible, so this is a nonzero zero mode. Conversely, the vanishing kinetic energy puts all particles in the flat subspace. Expand in the exterior basis of those independent modes. Core annihilators are dual to the corresponding labels. Double annihilation at every core forces at most one particle per label, hence exactly one. At each shared link double annihilation removes the two endpoint labels with common factor $\nu_x\nu_y$ and opposite signs for the two color orders. Independence of the remaining wedge basis forces equal coefficients upon exchanging the colors. Connectivity generates all permutations. This proves uniqueness per pattern by the Mielke–Tasaki mechanism. The two patterns give the full canonical zero-energy space.

*Measured orders.* Write $a=r/m$, $b_0=r(m-r)/[m(m-1)]$. On active sites
$$
 G_{ij}=\tfrac12 D_i D_j^*
 [a\delta_{ij}p_i+b_0(p_i p_j-|P_{ij}|^2)] .
$$
Indeed the spectator contribution vanishes on removal and addition, while $f_{1i}^\dagger f_{2i}^\dagger=D_i c_i^\dagger h_i$. The common-spinor determinant projects to the filled spatial flat determinant times the symmetric fixed-color wavefunction. In $c_i^\dagger h_i h_j^\dagger c_j$ the contraction gives $a\delta_{ij}p_i$. For different particles the symmetric color exchange has weight $r(m-r)/[m(m-1)]$ and the two-site occupation of the spatial determinant is the displayed minor, also zero for coincident sites. The inactive sites give only bounded diagonal terms by orthogonality of the changed occupations. The remainder after removing the rank-one term has bounded operator norm by $\sum_j |P_{ij}|^2=p_i\le1$. Two-cell translation preserves $p_i$ and reverses $D_i$, giving $\sum_i D_i p_i=0$, whereas the $Q=\pi/2$ test aligns all phases and $\sum_i p_i=m$. This proves (11) in each pattern and in their Gibbs mixture.

On cores $\langle n_{1x}+n_{2x}\rangle=2+(2a-1)p_x$. For $\nu_x=1/3$, convexity gives $p_x\ge 1/(1+4/9)=9/13$. For $\nu_x=1/2$, use $(1+t)^{-1}\le1-t/3$ on $[0,2]$ in the core block to get $p_x\le2/3$. Thus the absolute contrast is at least $|2a-1|/39$. The expected square of the staggered core charge is at least $m^2(2a-1)^2/(4\cdot39^2)$ by Jensen within each pattern, hence also after mixing. Total cell charge also has a Bragg peak: control charges differ by four, auxiliary charges coincide, and each of three active-site means can change by at most one. This establishes charge order on the paired orbitals as well as in the whole array.

### What is and is not tested

The projected construction has correlated intralayer terms beyond the usual hopping-plus-exchange Hamiltonian. Its charge order is spontaneous in the horizontal direction. The imbalanced example uses a different unprojected Hamiltonian and a large fixed cell. Their common restriction is the antiferromagnetic rung interaction with conjugate number-preserving layers. The third, finite-contact experiment changes the bias in a single pinned Hamiltonian and must be interpreted at its specified source strength. In particular none of these results computes an infinitesimal threshold for losing uniform coherence in a standard doped bilayer. Pair-density-wave solutions in designed flat bands already exist (Han et al.). The purpose of (11) is to enforce such a failure inside the mirror-exchange class with only two global charge constraints. We make no claim of priority for the general existence of charge and pair order, nor of experimental or materials identification.

For the cell table, run the two standalone Node.js scripts in [the reproduction directory](reproduction/README.md). The integer calculation certifies energy intervals. The other script supplies separate numerical checks. Theorems 3–5 use analytic arguments independent of these outputs.

## 参考文献

- C. N. Yang, [Concept of off-diagonal long-range order and the quantum phases of liquid He and of superconductors](https://doi.org/10.1103/RevModPhys.34.694).
- E. H. Lieb, [Two theorems on the Hubbard model](https://doi.org/10.1103/PhysRevLett.62.1201). A. Jaffe and B. Janssens, [Reflection positive doubles](https://doi.org/10.1016/j.jfa.2016.11.014). A. Jaffe and F. L. Pedrocchi, [Reflection positivity for Majoranas](https://doi.org/10.1007/s00023-014-0311-y).
- X. Zhang and N. Bultinck, [Constraints from antiunitary symmetries on phase diagrams of sign problem free models](https://doi.org/10.1103/pxsx-33qy). X. Zhang, [Bilinear correlations in fluctuating Gaussian states with anti-unitary symmetries](https://arxiv.org/abs/2609.01724) and [Origin of superconductivity in bilayer nickelates](https://doi.org/10.1103/h16z-tqcl).
- H. Xu et al., [Coexistence of superconductivity with partially filled stripes in the Hubbard model](https://doi.org/10.1126/science.adh7691). X.-Z. Qu et al., [Bilayer t-J-J perpendicular model and magnetically mediated pairing](https://doi.org/10.1103/PhysRevLett.132.036502). H. Oh, J. May-Mann and Y.-H. Zhang, [Incommensurate pair-density-wave correlations in a two-leg ladder](https://arxiv.org/abs/2602.04945).
- Z. Han and S. A. Kivelson, [Models of interacting bosons with exact ground states](https://doi.org/10.1103/PhysRevB.111.174520), especially Eqs. (23)–(24). Z. Han et al., [Quantum geometric nesting and solvable model flat-band systems](https://doi.org/10.1103/PhysRevX.14.041004).
- Z. Ding, B. Li and L. Lin, [Efficient quantum Gibbs samplers with Kubo–Martin–Schwinger detailed balance condition](https://doi.org/10.1007/s00220-025-05235-3). D. Fang et al., [Quantum Gibbs sampling through the detectability lemma](https://doi.org/10.1103/gfv4-qc3s).
- Z. Liu et al., [Diagnosing strong-to-weak symmetry breaking via Wightman correlators](https://arxiv.org/abs/2410.09327). S. Lu, P. Zhu and Y.-M. Lu, [Bilayer construction for mixed state phenomena](https://arxiv.org/abs/2411.07174).
- H. Tasaki, [Ferromagnetism in the Hubbard models with degenerate single-electron ground states](https://doi.org/10.1103/PhysRevLett.69.1608). A. Mielke and H. Tasaki, [Ferromagnetism in the Hubbard model](https://doi.org/10.1007/BF02108079).
- For the physical context of the probes see also S. Hirthe et al., [Magnetically mediated hole pairing in fermionic ladders of ultracold atoms](https://doi.org/10.1038/s41586-022-05437-y) and J. A. van Dam et al., [Supercurrent reversal in quantum dots](https://doi.org/10.1038/nature05018).
