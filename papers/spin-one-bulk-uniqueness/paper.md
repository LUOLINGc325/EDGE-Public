# Periodic gaps, bulk uniqueness and boundary stability in quantum spin chains

目标读者：量子多体物理、数学物理及算子代数研究者。

## 摘要

For a translation-invariant finite-range spin chain we give an equivalence between a simple uniformly gapped ground level on long periodic rings and uniqueness of the invariant infinite-volume ground state with a simple gapped vacuum in its cyclic representation. The conclusion excludes all other algebraic ground states, and the periodic gaps converge to the actual vacuum gap. A local exchange of two copies removes a possible defect. Reconnection in the same representation compares the first two energy levels in the two geometries. We give a computer-assisted application to the spin-one antiferromagnetic Heisenberg chain, including exact finite inputs, and bound boundary influence by a stretched exponential. A separate result conditional on a preparation and energy inequality of Li and Zou extends screening to spatially varying weak perturbations. This AI-assisted research manuscript has not received external peer review.

## 精确命题

Consider the quasi-local algebra of a chain indexed by $\mathbb Z$, the norm completion of the union of its finite tensor products of matrix algebras. Each site has the same finite dimension $p\ge2$. Unless specified otherwise the interaction is fixed, translation invariant, self-adjoint and finite range. Write $H$ for its formal sum, so $[H,A]$ is a finite sum for each local observable $A$. A state $\theta$ is a ground state if $\theta(A^*[H,A])\ge0$ for every local $A$, including non-self-adjoint tests. Invariance below means invariance under translation by one site. A simple gapped vacuum means inequality (5) with some $\gamma>0$.

**Theorem A (spin one).** Let $S^\alpha$ be the spin-one generators with $\hbar=1$ and put $h_*=\sum_{\alpha=1}^3 S^\alpha\otimes S^\alpha$. Take the nearest-neighbor bond $h=h_*+\lambda h_*^2$ and an onsite real symmetric matrix $v$ in the Cartesian basis. Assume

$$
\lambda\le0,\qquad 4|\lambda|+\|v\|\le10^{-8}.
$$

There is exactly one ground state on the line, with no invariance requirement. Its vacuum gap is at least $\log(80/79)/(105/4)$. This includes the pure Heisenberg antiferromagnet $\lambda=0$, $v=0$. The proof uses the finite calculations of Section 2. Theorems B and C apply to this entire family.

**Theorem B (periodic and infinite systems).** The following are equivalent.

1. There is exactly one invariant ground state and it has a simple gapped vacuum.
2. There is exactly one ground state and it has a simple gapped vacuum.
3. For some integer $p_0\ge1$, every sufficiently large periodic ring of length divisible by $p_0$ has a simple ground level and a spectral gap bounded below by a common positive constant.

Under these conditions every positive-energy representation in the sense of Section 4.3 is an amplification of the vacuum representation. On all sufficiently large rings, without a divisibility condition, the ground level is simple. The difference of the two lowest eigenvalues counted with multiplicity converges to the vacuum gap. The ground energy differs from the length times the limiting energy density by an exponentially small amount. For the real transfer class in Section 1, the conditions are also equivalent to the existence of a pair satisfying (1) strictly.

**Theorem C (screening).** For a chain of Section 1 satisfying (1), let $J$ be an interval of at most $d$ sites with margins of $d$ sites on either side. Every state on this window satisfying the ground inequality (14) in the interior agrees on $J$ with the unique infinite ground state up to $C\exp(-c\sqrt d)$ in trace norm. Constants may depend on the chain. This includes ground states with arbitrary exterior couplings commuting with the tested interior algebra.

**Theorem D (conditional stability).** Under Theorem B and the extra Hypothesis P of Section 9, the screening estimate holds for the general finite-range chain with exponential decay $Ce^{-cd}$ when tests stay more than the interaction range from the exterior. For each fixed perturbation range there is a positive threshold in local interaction strength such that every perturbation below it, even spatially varying, has a unique infinite-volume ground state with a uniformly gapped simple vacuum for the perturbed interaction. The perturbed screening bound is $Ce^{-cd^\alpha}$ for some $\alpha>0$ with uniform constants. The sufficiently large perturbed periodic rings remain uniformly gapped with simple ground level.

## 正文

### Introduction and related work

A state obtained by cooling uniform rings cannot by itself rule out a defect trapped at a specific place on the infinite chain. The question is whether *any* state locally stable against changes on arbitrary finite sets can differ from that limit. For spin one, OpenAI [O] proposed the even-periodic gap proof. Tasaki [T, Theorem 2.1] proved uniqueness among invariant states using those inputs and explicitly discussed the remaining question on p. 42. For related purity arguments see Grover [G]. Lu [Lu, Table I and Supplement, Proposition S2] reports a stronger numerical periodic gap bound of $0.0729$ at the pure spin-one point for even lengths at least 36 and describes the reflection-positive bilinear–biquadratic region. Our argument is independent of that bound and makes no optimality claim for the perturbation range. Sections 1–3 develop the transfer argument of [O] and [T], with independent finite calculations and a reflection estimate for insertions. Sections 4–5 use the split property to exchange a long interval with a vacuum copy at arbitrarily small energy cost. Section 6 repeats the comparison inside shrinking intervals to obtain a uniform rate.

There are important earlier results on the exclusion and classification of sectors. Matsui [M97, M98, M01] treats classes including the AKLT chain. The formulation in [M98, Assumptions 5.1 and 5.3, Theorem 5.4] uses open-chain energy and low-spectrum assumptions. See also [M01, pp. 236–237] for the zero-energy setting. In the spin-one Heisenberg chain a bond singlet cannot occur with certainty on both adjacent bonds because a pure singlet marginal factorizes from the remaining site. We impose no zero-energy condition on individual bonds. The use of distant cuts to compare ground states has a precedent in Koma and Nachtergaele [KN, Section 2]. Recent work of De Roeck, Fraas and de O. Carvalho [DFC, Theorem 4.6 and Proposition 5.1] gives exponential decoupling and a localized splitting unitary. Such splitting can also be used to repair a doubled cut. Our proof constructs the needed repairs directly from the split representation and endpoint gaps.

The periodic-to-bulk gap comparison in one direction is familiar [Y, (13)]. We prove the converse estimate on the first excitation in Section 7. Section 8 closes two competing states on the same rings, adapting the local marginal repair in [L]. In particular [L, Supplement IV–VI] already supplies strong finite-size estimates and a possible alternative route to uniqueness through a bound on the total number of excitations after a change of coordinates. We give the equivalence and the finite criterion independently of that bound. Neither the odd-ring lower bound alone nor the exponential marginal estimate is claimed as a priority result.

Strong distant perturbations have been studied for weakly interacting systems [HTW], for invertible frustration-free systems [BDF] and, under additional hypotheses, for fermions [Te]. A weak change everywhere in the bulk is a different problem. Section 9 combines the preparation hypothesis of [L] with a local energy comparison for both kinds of perturbation. Sections 1–8 do not assume any assertion from a recent preprint. The finite data and the relevant arguments adapted from preprints are given explicitly.

### 1. A finite criterion and its transfer operator

We give the full argument for the numerical criterion used here, including its analytic and arithmetic parts. We follow the first initialization of [O], with a separate implementation and error analysis. Several simplifications below use an even block of sites even when an observable has smaller support.

Let the single-site dimension be $p$. Consider a real symmetric onsite term $v$ and a self-adjoint nearest-neighbor bond

$$
h=-\sum_{\alpha=1}^m B_\alpha\otimes B_\alpha
$$

with real matrices $B_\alpha$. The individual matrices need not be symmetric. Let $H_L$ be the sum of the translates of $v$ and $h$ on a periodic ring. For even $L\ge4$, write

$$
Z_L(b)=\operatorname{Tr}e^{-b H_L},\quad S(n,b)=\frac{Z_{2n}(b)}{Z_n(b)^2},\qquad T(n,b)=\frac{Z_n(2b)}{Z_n(b)^2}.
$$

Adding any constant per site leaves both ratios unchanged. Our finite hypothesis is

$$
S(k_0,b_0),\ T(2k_0,b_0)\ge 7/8,\qquad k_0\ge4\ \text{even},\quad b_0>0. \qquad (1)
$$

#### 1.1 Spatial trace and insertions

At each bond use the space of finite ordered histories of labels in $\{1,\ldots,m\}$ with times in $(0,b)$. Use Lebesgue measure on each ordered simplex, counting measure on labels and unit mass on the empty history. Its total measure is $e^{mb}$. Merge the histories incident at a site in time order, insert the matrices $B_\alpha$ in this order with evolution $e^{-\Delta t v}$ on every intervening time interval including the first and last, and trace. Disregard collisions, a null set. The kernel is real and symmetric under interchange of the histories. It defines a self-adjoint Hilbert–Schmidt operator $K_b$ on the history space $L^2$.

More generally, for $A$ on $l$ consecutive sites, integrate the internal histories, inserting $A$ in the trace of the tensor product of the site matrices. Call this operator $M_b(A)$. With $R=\max(1,\max_\alpha\|B_\alpha\|)$, each external event costs at most $R$ and each internal event $R^2$. Squaring the external bound and integrating gives

$$
\|M_b(A)\|_2\le p^l\|A\|\exp\{bl(\|v\|+mR^2)\},\qquad M_b(1)=K_b^l,
$$

where the subscript denotes Hilbert–Schmidt norm. Expanding $e^{-bH_L}$ in the bond terms with the onsite evolution retained, sorting all times gives exactly the integral over bond histories. There is one global order except on null sets. Absolute convergence follows from the bound $p^L e^{bL(\|v\|+mR^2)}$ times the product of insertion norms. The trace identity for the product of two Hilbert–Schmidt kernels now gives $Z_L=\operatorname{Tr}K_b^L$. For disjoint inserted blocks replace their stretches of $K_b$ by the corresponding $M_b(A)$ in cyclic order. This also proves the identity for simultaneous insertions on separated blocks without any commutation assumption with $H_L$.

#### 1.2 Propagation

Both ratios are purities $\sum_i w_i^2$ of probability lists, using the normalized $n$th powers of the absolute eigenvalues of $K_b$ for $S$ and the normalized Boltzmann weights for $T$. Squaring and renormalizing a list of purity $P$ gives a new defect (one minus purity) bounded by

$$
\frac{2\sum_{i< j}w_i^2 w_j^2}{P^2}\le f(1-P),\qquad f(x)=\frac{x^2}{2(1-x)^2}.
$$

Put $k_j=2^j k_0,\ b_j=2^j b_0,\ u_j=(10/79)(79/80)^{2^j}$. We claim $1-S(k_j,b_j),1-T(2k_j,b_j)\le u_j$. Indeed,

$$
S(k,2b)=\frac{S(k,b)^2 T(2k,b)}{T(k,b)^2},\qquad T(4k,b)=\frac{T(2k,b)^2 S(2k,2b)}{S(2k,b)^2}.
$$

First apply the spatial squaring bound to the first equality, then temporal squaring to the second. At each step the input purity is at least $(1-u_j)^3$, since

$$
f(1-(1-u)^3)=\tfrac12 u^2\left(\sum_{a=1}^3(1-u)^{-a}\right)^2\le (79/10)u^2,\quad 0\le u\le1/8.
$$

The resulting bound is $u_{j+1}\le u_j$. For $k=k_j\le L\le2k$ even, monotonicity of sequence norms gives $Z_L(b)\le Z_k(b)^{L/k}$ and $Z_L(2b)\ge Z_{2k}(2b)^{L/(2k)}$. Thus $T(L,b_j)\ge(1-u_j)^3>1/2$. The leading Boltzmann probability is at least this large, giving a simple ground state and

$$
e^{-b_j\,\mathrm{gap}(H_L)}\le\frac{3u_j}{1-3u_j}<(79/80)^{2^j}.
$$

In particular the gap is at least $\gamma=\log(80/79)/b_0$ for all such rings.

### 2. Verification for the spin-one chain

Use $\hbar=1$ and the Cartesian spin-one representation $S^\alpha=iG_\alpha$, $G_\alpha x=e_\alpha\times x$. Set $h_*= \sum_\alpha S^\alpha\otimes S^\alpha$ and first take $h=h_*,v=0$. The following finite argument uses the moments and variational parameters of [O, Sections 3–5, Appendices A and C]. We include precise details so that the preprint's numerical conclusions are not hypotheses.

#### 2.1 Twisted moments

In this section use shifted traces $Z_n(b,g)$ for $H_n(g)+an$ with $a=700741/500000$. Here $g$ rotates one end of the seam, $1$ means no twist, $P$ is a coordinate half turn and $C$ cyclically permutes the three axes. For proper signed permutations, $gG_\alpha g^{-1}=\epsilon_g(\alpha)G_{\sigma_g(\alpha)}$. Permuting each history's labels by $\sigma_g$ and multiplying the corresponding basis transformation by the product of the signs implements a real orthogonal representation $U_g$ on histories. Simultaneous rotation of both histories leaves the trace unchanged after including these signs. Hence $X=e^{-ab}K_b$ commutes with $U_g$, and applying the transformation to just one end in the cycle integral gives $Z_n(b,g)=\operatorname{Tr}(X^n U_g)$ (inverting the seam gives the same trace).

Decompose by the four characters of the diagonal sign subgroup of determinant one. The three nontrivial spaces are cyclically permuted by $C$, so they have identical eigenvalue lists for $X$, with common moment $N_n$. A fixed $P$ has signs $+,-,-$ there. In the invariant space split by the eigenvalues $1,\exp(\pm 2\pi i/3)$ of $U_C$. Real conjugation pairs the last two lists. Denote their common moment by $O_n$ and the first by $I_n$. Thus at each fixed temperature the three traces in order $1,P,C$ are

$$
I_n+2O_n+3N_n,\quad I_n+2O_n-N_n,\quad I_n-O_n.
$$

All even moments are nonnegative. Each of the three inverse linear combinations has coefficient absolute sum at most one.

#### 2.2 Nine short traces

**Table 1. Shifted traces by ring size and twist.** At $b=21/2$ the entries below are centers in units of $10^{-6}$, each with absolute error less than $10^{-5}$ in the trace.

| $n$ | identity | half turn | third turn | representatives |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 8945303 | 346734 | 939987 | 52 |
| 8 | 3741281 | 567167 | 984108 | 266 |
| 10 | 2327547 | 721090 | 1002613 | 1652 |

Here is a reproducible fixed-point proof of Table 1. For each twist $-3n/2\le H_n(g)\le n$. A single bond has eigenvalues $-2,-1,1$ by spin addition. On three sites the sum of two bonds couples the middle spin to the two outer spins of total spin $s=0,1,2$ and its minimum is at least $-3$ by the same rule. A seam on this open triple is removed by rotating one component. Summing over triples proves the bound.

Put $W=1-(H_n(g)+3n/2)/16$, a contraction. In the $S^z$ basis align the twist axis with $z$. At a word $x\in\{-1,0,1\}^n$ the diagonal of $16W$ is $16-3n/2-\sum x_i x_{i+1}$. For each oriented consecutive pair the allowed moves $(x_i,x_{i+1})\mapsto(x_i-t,x_{i+1}+t)$, $t=\pm1$, have coefficient $-1$ except on the seam where it is $-e^{it\alpha}$, $\alpha=0,\pi,2\pi/3$. These entries follow from the two ladder coefficients $\sqrt 2$ and the bond factor $1/2$. The choice of conjugate seam convention is immaterial. The total magnetization is fixed. Rotating a word moves the seam, which is restored by a diagonal spin rotation. Reversal and sign inversion each conjugate the seam. Therefore columns of the exact real-coefficient function of $W$ have equal norms within these orbits. The code groups all three symmetries, counts each word once and weights its representative by the full orbit size.

For $E=e^{84(W-1)}$ the desired trace is $e^x\|E\|_2^2$, $x=(3/2-a)bn$. Replace the exponential by the polynomial with coefficients $p_k=(84^k/k!)/\sum_{j=0}^{192}84^j/j!$ for $0\le k\le192$. Operator error is at most twice the Poisson tail $\tau$ above 192, by contraction and renormalization. The first omitted term times $1/(1-84/194)$ bounds the tail after multiplication by $e^{-84}$. Use $Q=2^{56}$. Starting at zero, for $k=192,\ldots,0$ replace the column by $W$ times the column with each coordinate floored in integer units, plus $\lfloor Qp_k\rfloor$ times the starting basis vector. Coordinates are the coefficients of $1,\exp(2\pi i/3)$. Each step introduces vector error at most $2\sqrt{8953}+1<191$ before division by $Q$, since the largest magnetization block has size 8953 (the central coefficient of $(1+x+x^2)^{10}$). The square root of the number of words is below 244. Consequently, with $Y$ the repeated computed columns divided by $Q$,

$$
\left|\|Y\|_2-\|E\|_2\right|\le d=193\cdot191\cdot244/Q+488\tau<2\cdot10^{-10}.
$$

The comparison here is of column norms, so rounding need not respect any symmetry. For the prescribed coefficient stream the largest intermediate vector norm is at most $Q+193\cdot191$, hence either integer coordinate is bounded by twice this number. The absolute row budget per coordinate is at most $13+18+4$ before division by 16, within signed 64-bit range. The signed right shift uses C++20 floor semantics. Squared coordinates use $u^2-uv+v^2$ and signed 128-bit arithmetic. To check total capacity, convexity on $[-3n/2,n]$ and $\operatorname{Tr}H_n(g)=0$ give $\|E\|_2^2/3^n\le 2/5+(3/5)e^{-5bn/2}<0.41$. Thus even the full positive sum is below $2^{127}$ after scaling by $Q^2$.

The file [thermal.txt](reproduction/thermal.txt) gives $Q^2\|Y\|_2^2$. The rational checker verifies $\|Y\|_2<1/4$, encloses $\|E\|_2^2$ by adding and subtracting $d(1/2+d)$, and bounds $e^x$ by its Taylor sum to order 100 plus the first omitted term with the geometric tail factor. The lower bound for $e^{84}$ uses order 245. These operations establish the stated intervals.

#### 2.3 A trial vector on 120 sites

Here are all data for the remaining finite input. Use the integer parameters of [O, Appendix C]. Write $\ell=(1,1,1,1,3,3,3,5)$ and $D=(-289,-84,-9,33,-22,27,71,-11)$. The entries $P_{ij}$ with $i=1,\ldots,4$ and $j=5,6,7$ form the following matrix, followed by the column for $i=5,6,7$ and $j=8$.

$$
\begin{pmatrix}-11&-35&-28\\-23&16&-49\\-6&-25&-20\\-34&9&-32\end{pmatrix},\qquad (1,2,-16)^t.
$$

The 26 indices are $(i,d)$ for $-\ell_i\le d\le\ell_i$ in steps of two starting at $-\ell_i$. For the three matrices $A_s$ in order $s=-1,0,1$, entries from $(i,d)$ to $(j,e)$ vanish unless $e=d+2s$. With $l=\ell_i$ and $r=(l+d)/2$, use the corresponding component of

* $D_i(2(l-r+1),d,-r-1)$ if $i=j$,
* $P_{ij}(2(l+1-r)(l+2-r),2(r+1)(l-r+1),(r+1)(r+2))$ for a listed forward pair,
* $-P_{ji}(2,-2,1)$ for a reversed pair, and zero otherwise.

The coefficient of a spin word is the trace of its ordered matrix product. Put $T_*=\sum_s A_s\otimes A_s$, $B_{st}=A_s A_t$ and $O_*=\sum_{stuv}(h_*)_{st,uv} B_{st}\otimes B_{uv}$ in the weight basis. Expanding both traces shows that $V=\operatorname{Tr}T_*^{120}$ is the squared norm and $U=\operatorname{Tr}(T_*^{118}O_*)$ is the unnormalized expectation of one bond. Cyclicity includes the seam. Both matrices preserve the difference of the two virtual weights. Computing the two integer traces blockwise in [trial.py](reproduction/trial.py) gives $V>0$ and $\lfloor-10^{12}U/V\rfloor=1401482105173$. Thus the lowest energy is below $-120a$, so the shifted untwisted trace at length 120 exceeds one at every positive temperature.

#### 2.4 From the table to (1)

At $21/2$, the tenth moments in the three sectors $I,O,N$ are bounded above by

$$
i=1.042655,\quad o=0.040041,\quad h'=0.401625.
$$

For sector $I$ use $F(x)=x^6(-2+10x^2)^2$ and for $N$ use $x^6(-25+100x^2)^2$. In either sector sum $F$ over the eigenvalues. This is bounded by the combination of the three central moments with coefficients $c^2,2cd,d^2$ for $F=x^6(c+dx^2)^2$, plus $10^{-5}(|c|+d)^2$. These bounds are strictly below $F(u)$ and $F(v_*)$ respectively, with $u=1.00245,\ v_*=0.88643$. By nonnegativity and monotonicity beyond the test points the absolute eigenvalues are bounded by the respective test points.

For $k=30,120$ define

$$
A_k=u^k+(i-u^{10})^{k/10},\quad B_k=o^{k/10},\quad C_k=v_*^k+(h'-v_*^{10})^{k/10}.
$$

These bound the sector moments. Indeed $u^{10}< i<2u^{10}$ and likewise for $v_*^{10},h'$. For a fixed mass below twice the cap, the sum of powers of order at least one is maximized by filling one entry up to the cap and putting the rest in a second entry. This follows by convexity on finite partial lists and passage to the limit. For the uncapped list use the power of the total mass.

Put $m'=A_{30}+2B_{30}+3C_{30}$, $p'=A_{30}+2B_{30}$, $q'=A_{120}+2B_{120}+3C_{120}$. Exact rational substitution gives

$$
(m')^5<1.45^2,\quad (p')^5<1.202^2,\qquad 1< q',\quad(q'-1)^5<0.0684^2.
$$

The two twisted length-30 traces are bounded by $p'$. Raising the positive physical weights to power $5/2$ increases the inverse temperature to $b_0=105/4$. At this temperature the untwisted thirtieth moment is at most $D_*=1.45$ and the two twisted traces are at most $1.202$. Hence $I_{30}\le1.225$ and $I_{30}+2O_{30}\le1.264$. For $w_i=|\lambda_i(X)|^{30}$ the fourth powers sum to more than one by the trial. Since $1.45(0.88)^3<1$, a weight exceeds $0.88$. This leading weight $w_0$ is unique and belongs to $I$ by multiplicities.

If $w_0\ge t$, write $x,y$ for the remaining $I$ mass and full paired $O$ mass. Then $x\le1.225-t$ and $x+y\le1.264-t$. By the sector repetitions the sum of the remaining squares is at most the maximum $R(t)$ of

$$
x^2+y^2/2+(1.45-t-x-y)^2/3
$$

on that polygon in the nonnegative quadrant. Convexity reduces it to the four vertices. At $t=0.88,0.99,0.998$ the maxima are $0.1359,0.0721,0.068404$. The first two bounds successively force $w_0>0.99$ and $w_0>0.998$ since the remaining fourth powers sum to at most $R(t)^2$. Therefore

$$
S(60,b_0)\ge(1+R(0.998)/0.998^2)^{-2}>0.8756.
$$

At length 120 the leading physical weight before normalization at $21/2$ exceeds one. The remaining total is at most $q'-1$. After raising to power $5/2$ the tail-to-leading ratio is less than $0.0684$. Thus $T(120,b_0)\ge(1+0.0684)^{-2}>0.8760$. The rational checks are given in [verify.py](reproduction/verify.py).

#### 2.5 A uniform family

For $h=h_*+\lambda h_*^2$, $\lambda\le0$, the extra matrices in Section 1 are $\sqrt{-\lambda}\,G_\alpha G_\beta$ for all nine ordered pairs. We may add any real symmetric onsite $v$ in the Cartesian basis. Put $\epsilon=4|\lambda|+\|v\|$. The norm change on $L$ sites is at most $L\epsilon$. By eigenvalue comparison the two purities at the seed decrease by factors no worse than $e^{-4k_0 b_0\epsilon}$ and $e^{-8k_0 b_0\epsilon}$ respectively. For $\epsilon\le10^{-8}$ both remain above $7/8$ by $e^{-x}\ge1-x$. This gives a common gap and the same bounds of Section 1. The interval is a sufficient one. We make no estimate of the actual phase boundary.

### 3. What the finite criterion implies in the bulk

Here and below $c,C$ denote strictly positive constants which may change from line to line. In the transfer estimates they can be chosen uniformly for bounded $p,m,R,\|v\|$ with the seed parameters fixed. Use unshifted traces. Set $k=k_j$, $b=b_j$ and let $\lambda$ be the largest absolute eigenvalue of $K_b$. Since $Z_L(b)\ge e^{-b L(\|h\|+\|v\|)}$ for even $L$, taking roots and letting $L$ increase gives $\lambda\ge e^{-b(\|h\|+\|v\|)}$. Write $Y=K_b/\lambda$. The purity bound implies that there is a unique largest-modulus eigenvalue, with rank-one projection $P$. The sign drops out in all the even powers used below. For even $s\ge k$,

$$
\|Y^s-P\|_1\le (u_j/(1-u_j))^{s/k}\le C e^{-cs}.
$$

Indeed the leading normalized spatial weight is at least the purity. The sum of all residual absolute $k$th powers of $Y$ is at most $u_j/(1-u_j)$, which goes to zero exponentially in $k$. Here $\|\cdot\|_1$ denotes trace norm.

Write $\rho_{L,b}$ for the normalized Gibbs state and $\omega_L$ for the periodic ground state. For every even $L\ge k$ we have

$$
\|\omega_L-\rho_{L,b}\|_1\le C(1+L/k)e^{-ck}. \qquad (2)
$$

To see this let $\lambda'$ be the corresponding modulus at $2b$. At length $2k$ use $Z_{2k}(b)\ge\lambda^{2k}$ and $Z_{2k}(2b)\le(\lambda')^{2k}/(1-u_{j+1})$. Since $T(2k,b)\ge1-u_j$, this gives $(\lambda'/\lambda^2)^{2k}\ge(1-u_j)(1-u_{j+1})$. At length $L$ use $Z_L(2b)\ge(\lambda')^L$ and $Z_L(b)\le\lambda^L/(1-u_j)$. The resulting lower bound on $T(L,b)$ is $[(1-u_j)(1-u_{j+1})]^{L/(2k)}(1-u_j)^2$. The trace distance in (2) is $2(1-p_{\max})$ for largest Gibbs probability $p_{\max}$, and the latter probability dominates $T$. This proves (2), including when its right side exceeds two.

#### 3.1 Comparing rings and blocks

The crude exponential bound on the insertion in Section 1 can be avoided. With $R_l$ the site reversal on a block of length $l$, and bar denoting entrywise conjugation in the real basis, we have

$$
M_b(A)^*=M_b(R_l\overline A R_l^*).
$$

Indeed interchange the two exterior histories and relabel the internal histories in reverse spatial order. The site matrices are real and unchanged by interchanging the two incident histories. Their chronological order is never reversed. Taking the complex conjugate now proves the identity, even for a non-product $A$. Hence for $2l\ge k$, writing $M=\lambda^{-l}M_b(A)$,

$$
\|M\|_2^2=\lambda^{-2l}\operatorname{Tr}\!\left[e^{-bH_{2l}}\left((R_l\overline A R_l^*)\otimes A\right)\right]
\le\|A\|^2/(1-u_j).
$$

The last step uses the trace bound for a positive density matrix and $\operatorname{Tr}Y^{2l}\le1/(1-u_j)$. We take even block lengths, padding with identities when needed. Write $\nu_b(A)=\operatorname{Tr}(PM)$. For even $L-l\ge k$ and $l\ge k$, the formula $\rho_{L,b}(A)=\operatorname{Tr}(M Y^{L-l})/\operatorname{Tr} Y^L$ yields

$$
|\rho_{L,b}(A)-\nu_b(A)|\le C\|A\|e^{-c(L-l)}. \qquad (3)
$$

The denominator is at least one. Taking the infinite-length limit at fixed $b=b_j$ shows that $\nu_b$ is a state and is consistent under padding.

Compare rings of even sizes $L\le L'\le2L$ on a block of length $l\le L/4$. For large $L$ choose the largest $k_j\le L/4$, so $k_j>L/8$, and pad the block to even length at least $k_j$ and at most $L/4+2$. Applying (2)–(3) on both rings gives a trace-norm difference at most $Ce^{-cL}$. Summing along doubling lengths with a last step of ratio at most two gives convergence along all even sizes to a translation-invariant state $\omega$ with

$$
\|(\omega_L-\omega)|_{[1,l]}\|_1\le Ce^{-cL},\qquad l\le L/4. \qquad (4)
$$

Here and below the trace norm on states is the full dual norm, without the factor $1/2$. For $l\le3k$ we have $\|(\nu_b-\omega)|_{[1,l]}\|_1\le Ce^{-c k}$ by (2)–(4) at $L=16k$. Passing the periodic spectral inequality to the limit gives, for every local observable $A$,

$$
\omega(A^*[H,A])\ge\gamma(\omega(A^*A)-|\omega(A)|^2). \qquad (5)
$$

#### 3.2 A separated insertion estimate

For self-adjoint $B$ with $\|B\|\le a_0 k$ supported on an even block of length $k\le l\le3k$, place $m'$ translates $B_i$ on an even ring with even intervening gaps of length at least $a_2 k$, including the closing gap. Fix $a_0>0$ sufficiently small and $a_2\ge1$ sufficiently large. Then

$$
\log\rho_{L,b}(\exp(\sum_i B_i))\le m'\log\big(\omega(e^B)+Ce^{-ck}\big). \qquad (6)
$$

Insert $M=\lambda^{-l}M_b(e^B)$ in the trace, with $\|M\|\le2e^{a_0k}$. For each following gap $s$ expand $Y^s=P+R_s$ with $\|R_s\|_1\le Ce^{-cs}$. The all-$P$ term is $z^{m'}$ for $z=\nu_b(e^B)\ge e^{-a_0 k}$. In a term with $a>0$ residuals, at least $(m'-2a)_+$ insertions have projections on both sides and give their scalar by $PMP=zP$. This cyclic count includes $m'=1$. Use the trace norm for one residual and operator norm for the rest. Bounding each remaining insertion relative to $z$ by $2e^{2a_0 k}$ bounds the term by

$$
z^{m'}\big(C\exp((4a_0-ca_2)k)\big)^a.
$$

Sum the binomial and use $\operatorname{Tr}Y^L\ge1$. Since $z\le e^{a_0 k}$ and $|z-\omega(e^B)|\le Ce^{a_0 k-c'k}$ by Section 3.1, choosing $a_0< c'/2$ and $ca_2>5a_0$ proves (6). This allows a growing number of insertions.

For any state $\eta$ on that ring with energy excess $E$ above its lowest energy $E_0(L)$, Jensen applied to the spectral measure of $\sum_i B_i-bH_L$ in $\eta$, then the unnormalized trace upper bound and Golden–Thompson, give

$$
\sum_i\eta(B_i)\le bE+\log(Z_L(b)e^{bE_0(L)})+m'\log(\omega(e^B)+Ce^{-ck}). \qquad (7)
$$

For $L$ bounded by a fixed polynomial in $k$, $L\ge k$, (2) makes the middle logarithm at most $Ce^{-ck}$, since it is minus the log of the ground probability. The order of the limits matters here.

#### 3.3 Qualitative uniqueness in the invariant class

For an arbitrary translation-invariant algebraic ground state $\theta$, the restriction to a length $L$ ring has energy excess bounded independently of $L$. Indeed reset the interval to the periodic ground vector by a channel with Kraus operators $A_i=|0_L\rangle\langle i|$ for an orthonormal basis of the interval. The energy change is $\sum_i\theta(A_i^*[H,A_i])\ge0$. The two exterior bonds and the closing bond contribute a bounded discrepancy. Apply (7) to this restriction with $B=tA$, $A=A^*$ of norm at most one supported on a fixed even block padded to $k$ sites and $|t|\le1$. Take $k^2$ copies with gaps the least even integer above $a_2 k$. The ring has polynomial length. Divide by $k^2$ and let $j$ increase. We obtain $t\theta(A)\le\log\omega(e^{tA})$. Taking both signs near zero proves $\theta(A)=\omega(A)$. This is a finite-size implementation of the separated-insertion idea of [T]. No assumption on the gap of $\theta$ entered this argument.

### 4. Removing the invariance hypothesis

We prove the qualitative result for any translation-invariant finite-range spin chain. The local Hilbert space is finite dimensional. No transfer representation is needed in this section. Suppose the invariant ground state $\omega$ is unique among invariant ground states and satisfies (5) for some $\gamma>0$.

We use the standard ground-state construction [BR]. In the cyclic representation of a ground state the dynamics is implemented by $e^{itG_0}$ with $G_0\ge0$ and invariant cyclic vector $\Omega$. Local observables form a core for the norm generator of finite-range spin dynamics. Local vectors are a core for the implementing Hamiltonian, as follows also by smoothing orbit vectors in time and approximating the smoothed observable in generator graph norm. Thus (5) gives $G_0\ge\gamma(1-|\Omega\rangle\langle\Omega|)$. It also implies purity. Indeed for any $B$ in the commutant and any represented local $A$,

$$
\langle\Omega,A e^{itG_0}B\Omega\rangle=\langle\Omega,B e^{-itG_0}A\Omega\rangle.
$$

The two spectral measures have opposite half-line supports. By uniqueness of Fourier transforms their common support is contained in $\{0\}$. Cyclicity shows that $B\Omega$ is invariant and hence scalar times $\Omega$. Applying cyclicity again shows that $B$ is scalar.

Let $\theta$ be any ground state. On either side of the origin the empirical measures of its translates by $\pm1,\ldots,\pm N$ have only $\delta_\omega$ as a weak limit. Indeed their limit barycenters are invariant ground states by telescoping and closedness. A probability measure with pure barycenter is concentrated there, by splitting the measure according to the expectation of each observable in a countable dense set. Compact metrizability gives convergence. Hence in any fixed finite window one can find arbitrarily distant cuts on each side with translated $\theta$ as close to $\omega$ as desired in trace norm.

#### 4.1 Repair of one cut

In the representation of $\omega\otimes\omega$ put $G=G_0\otimes1+1\otimes G_0$ and $\Xi=\Omega\otimes\Omega$. Write $H^{(2)}$ for the formal doubled Hamiltonian. At a cut let $\sigma$ exchange the two copies on just one half-line and let $K=\sigma(H^{(2)})-H^{(2)}$. Only crossing terms remain, so $K$ is local and $\sigma(K)=-K$.

The split theorem of Matsui [M, Corollary 1.6 in the linked version] applies to (5). For the entropy bound entering this implication see also [U, Theorem 4.4 and Example 4.5]. For a pure split state the two half-chain algebras in the representation are type I factors in tensor product position. Indeed the product representation for the split inclusion makes their joint von Neumann algebra a tensor product, here the full algebra of operators by purity. The swap of the corresponding half factors is implemented by a self-adjoint unitary $W$ on the doubled Hilbert space. It satisfies

$$
WGW=G+K. \qquad (8)
$$

The two generators implement the same dynamics, since conjugation by the half swap changes the formal interaction by $K$ and the bounded perturbation has the same derivation on the local core. Irreducibility gives equality up to a real scalar by comparison of the unitary groups. Conjugating twice and using $\sigma(K)=-K$ gives zero scalar.

For a local unitary $V$ define the local self-adjoint cut cost

$$
C(V)=K+\sigma(V^*[H^{(2)},V]). \qquad (9)
$$

Section 5 proves that its expectation in $\Xi$ can be made arbitrarily small by an ordinary local unitary. Only (5) and invariance of $\omega$ are used for that construction.

#### 4.2 Two cuts

Choose both orientations of local repair with background cost below $\epsilon$ in absolute value. Take a good cut on either side of a fixed test region for $\theta$ so that each cost has absolute expectation below $2\epsilon$ in $\theta\otimes\omega$. Require the supports enlarged by the interaction range to be disjoint and to miss the test region. Let $S_I$ be the exact swap of the finite interval between the cuts, and put $U=V_l V_r S_I$. Direct expansion gives

$$
U^*[H^{(2)},U]=C_l(V_l)+C_r(V_r). \qquad (10)
$$

The bulk sum is unchanged by the swap, and on the supports of the two commutators it acts as the respective inward half swap. Let $\Psi=U(\Omega_\theta\otimes\Omega)$ in the product ground representation. The first energy is nonnegative, so (5) bounds the squared norm outside the second vacuum by $4\epsilon/\gamma$. On the test region the second marginal is exactly $\theta$. Its trace distance to $\omega$ is at most $2\sqrt{4\epsilon/\gamma}$ by projection of the vector onto the second vacuum and the pure-state trace distance formula. Sending $\epsilon$ to zero proves uniqueness among all ground states.

This argument excludes a defect at any fixed position. It does not require that all the remote windows be good at once. In combination with Sections 1–3 it already settles qualitative uniqueness in the stated spin-one family.

#### 4.3 Positive-energy representations

Let $\pi$ be a nonzero nondegenerate representation with a strongly continuous unitary implementation of the dynamics, with generator bounded below. Subtract its spectral infimum. For a unit vector $\psi$ in the generator domain of energy expectation $E$, we first show that every limit of the empirical barycenters of translates of its state in either direction is a ground state.

Take any finite local Kraus family with $\sum A_i^*A_i=1$, and put $D=\sum A_i^*[H,A_i]$. The change in the generator expectation equals the expectation of $D$, since local operators preserve the domain and have the prescribed commutator. Split the translations $1,\ldots,N$ into $p'$ residue classes for $p'$ greater than the support diameter plus twice the interaction range. In one class apply all translated channels together, with the products of their Kraus operators. The change is the sum of the individual changes by the product rule, disjoint supports of enlarged regions and unitality. Each class costs at least $-E$ by positivity. Dividing by $N$ gives $\eta(D)\ge0$ at any barycenter limit $\eta$, also for negative translates. Unitaries $e^{itB}$ for local self-adjoint $B$ and both signs of $t$ give $\eta([H,B])=0$. For an arbitrary local $A$ use the pair $tA,(1-t^2A^*A)^{1/2}$. Its cost has quadratic coefficient $A^*[H,A]-[H,A^*A]/2$ by norm expansion in the finite algebra. This proves the assertion.

The barycenter limits are invariant by telescoping, so the pure barycenter argument supplies the same good cuts. Apply (10) to $\psi\otimes\Omega$. The total energy is at most $E+4\epsilon$ and the first generator is nonnegative. Taking $\epsilon$ to zero for each test region shows that the state of $\psi$ differs from $\omega$ in norm by at most $2\sqrt{E/\gamma}$, uniformly on the local unit ball and hence on its norm closure.

Choose $E<\gamma$ by the spectral theorem. If there were no nonzero intertwiner from the irreducible vacuum representation to $\pi$, the commutant of their direct sum would be block diagonal. The operator equal to $+1$ on one summand and $-1$ on the other would belong to the bicommutant. Kaplansky density would give state distance two, a contradiction. An intertwiner normalized to an isometry gives a vacuum copy. The closed span of all such copies is invariant under the implementing group by covariance of both representations. Its orthogonal complement, if nonzero, would again admit a bounded-below implementation, giving a further copy there. Thus the copies span. A maximal orthogonal family exhausts the representation, since otherwise some intertwiner has nonzero projection onto its reducing complement. This proves the amplification assertion about representations of the observable algebra.

### 5. Exponentially accurate local repair

For a fixed chain with a translation-invariant state satisfying (5), at either orientation of a cut there are an ordinary unitary $V_r$ and a unitary $\widetilde V_r$ with an auxiliary two-level system, both supported within $r$ sites on each side with

$$
\|C(V)\xi\|\le C e^{-cr}\quad\text{for both},\qquad \|C(\widetilde V_r)\|\le C. \qquad (11)
$$

Here $\xi$ is $\Xi$ with an extra initial factor $|0\rangle$ when using the auxiliary system. Formula (9) extends by the identity on this system and its Hamiltonian is zero. We prove this without the uniqueness assumption in the invariant class. This proof uses a two-sided form of Gaussian energy filtering, related to [DS]. Here we have two endpoint gaps, equal ground energies and a strictly positive overlap. We do not require a gapped interpolation.

#### 5.1 A local unitary from a nonzero overlap

Set $T_*=G+K=WGW$ and $\Phi=W\Xi$. Both $G$ and $T_*$ have a simple zero eigenvalue and gap at least $\gamma$. With the canonical tensor swap,

$$
q=\langle\Xi,\Phi\rangle=\operatorname{Tr}(\rho_\mathrm{half}^2)>0,
$$

by the Schmidt expansion across the cut, where $\rho_\mathrm{half}$ is the reduced density operator of the single vacuum. Split gives a tensor representation, so this is an ordinary trace-one density operator. Translation invariance fixes $q$ independently of the cut position. No lower bound uniform over all interactions is needed.

For the centered real Gaussian density $g_r$ of variance $r$ consider the contraction

$$
F_r=\int_{\mathbb R}g_r(t)e^{itT_*}e^{-itG}\,dt.
$$

Acting on $\Xi$ this is $e^{-rT_*^2/2}\Xi$. Its adjoint on $\Phi$ is $e^{-rG^2/2}\Phi$. Thus

$$
\|F_r\Xi-q\Phi\|+\|F_r^*\Phi-q\Xi\|\le2e^{-r\gamma^2/2}.
$$

For a buffer of radius $r$ take $G_r$ to be the sum of the terms of the doubled interaction wholly in the buffer. Choose $r$ large enough to contain $K$. Use the local contraction

$$
B_r=\int_{\mathbb R}g_r(t)e^{it(G_r+K)}e^{-itG_r}\,dt.
$$

Then $\|B_r-F_r\|\le Ce^{-cr}$. Indeed $Y(t)=e^{itT_*}e^{-itG}$ solves $Y'=iY\alpha_t(K)$, $Y(0)=1$, for the doubled dynamics. This follows on the common domain and then in norm from the integral equation with norm-continuous coefficient. For the local version replace $\alpha_t$ by the buffer dynamics. Their actions on $K$ differ by at most $C e^{v_1|t|-\mu r}$ by [LR, Theorem 3.1]. To detail the application, remove the finitely many terms crossing the buffer boundary. The difference is bounded by integrating the norms of their commutators with the buffer evolution of $K$ from zero to $|t|$, by bounded perturbation. The finite-range interaction has finite norm uniformly in the buffer for the decay function $e^{-\mu j}/(1+j)^2$ for fixed $\mu>0$. Its convolution estimate follows by taking one distance at least half the endpoint separation and summing the other inverse square. Each boundary term has distance at least $r-O(1)$ from $K$, which gives the asserted estimate after integration.

The two cocycles are unitary, so their norm difference is bounded by the integral of the coefficient error. Up to $|t|\le\kappa r$ with $v_1\kappa<\mu/2$ this is exponentially small. Outside use the bound two and the Gaussian tail. Moreover integration by parts gives

$$
[G_r,B_r]=i\int g_r'(t)e^{it(G_r+K)}e^{-itG_r}\,dt-KB_r.
$$

The boundary terms omitted from the commutator with $G$ have uniformly bounded total norm. Since $\|g'_r\|_1=O(r^{-1/2})$, we have $\|[G,B_r]\|\le C$.

#### 5.2 Two forms of repair

First obtain an ordinary unitary for Section 4. The two vector bounds and contractivity imply $\|(B_r^* B_r-q^2)\Xi\|\le C e^{-cr}$. Thus

$$
\|(|B_r|-q)\Xi\|\le q^{-1}\|(B_r^* B_r-q^2)\Xi\|.
$$

In the finite square matrix algebra extend the polar partial isometry to a unitary $U_r$ with $B_r=U_r|B_r|$. Then $q\|U_r\Xi-\Phi\|\le\|(|B_r|-q)\Xi\|+\|B_r\Xi-q\Phi\|$. Hence $V_r=U_r^*$ obeys

$$
\|V_r W\Xi-\Xi\|\le C e^{-cr}. \qquad (12)
$$

For a cost bounded in operator norm independently of $r$, adjoin one auxiliary two-level system with zero Hamiltonian and ordered basis $|0\rangle,|1\rangle$. Let the swaps act trivially there. Use

$$
S_r=\begin{pmatrix}0&B_r\\ B_r^*&0\end{pmatrix},\qquad
\widetilde V_r=\exp(i\pi S_r/(2q)).
$$

Under the isometry $J$ sending the two coordinate vectors to $\Phi\otimes|0\rangle,\Xi\otimes|1\rangle$, we have $\|S_rJ-J q X\|\le Ce^{-cr}$ with $X$ the two-by-two exchange matrix. Integrating the difference of the two unitary evolutions gives

$$
\|\widetilde V_r(\Phi\otimes|0\rangle)-i\Xi\otimes|1\rangle\|\le Ce^{-cr}.
$$

By the commutator estimate for $B_r$ and the integral formula for the exponential, $\|[G,\widetilde V_r]\|\le C$. No lower bound on the singular values of $B_r$ is required.

#### 5.3 Control of the energy

Write $V$ for either repair, $\xi$ for the original vacuum with the appropriate auxiliary vector if present, and $\zeta=V W\xi$. We have just proved $\|\zeta-\xi'\|\le Ce^{-cr}$ for a vector $\xi'$ of zero energy. By (8), $GW\xi=-K W\xi$, so $\|G^2 W\xi\|$ is bounded by $\|K\|^2+\|[G,K]\|$. The first and second commutators of either local unitary with $G$ are bounded by $Cr$ and $Cr^2$ by locality. The operators and their first commutators preserve the generator domain. Thus $\zeta$ lies in the domain of $G^2$ with $\|G^2\zeta\|\le Cr^2$. Consequently

$$
\|G\zeta\|^2=\langle\zeta-\xi',G^2\zeta\rangle\le Cr^2 e^{-cr}.
$$

By (8) the bounded difference $(V W)^*G(V W)-G$ is $C(V)$, proving (11) with a reduced exponent. For the auxiliary construction take the single-chain observable $D_r$ obtained by taking the matrix element of $C(\widetilde V_r)$ in $\Omega\otimes|0\rangle$ on the second chain and auxiliary system. We obtain

$$
\|D_r\|\le C_0,\qquad \omega(D_r^2)^{1/2}\le Ce^{-cr}. \qquad (13)
$$

Indeed taking this partial matrix element is contractive on vectors with the prescribed input factors. The uniform norm bound comes from the first commutator of $\widetilde V_r$.

### 6. Uniform screening of remote perturbations

Fix any chain of Section 1 satisfying (1). Let $J$ be a consecutive block of at most $d$ sites with $d$ additional sites on each side. Let $\theta$ be any state on this extended window which is locally stable on its interior. Precisely, for every operator $A$ supported away from the two outermost sites assume

$$
\theta(A^*[H,A])\ge0. \qquad (14)
$$

Only the interactions in the window are needed. The constants below are independent of its location, $J,d$ and $\theta$. We prove

$$
\|(\theta-\omega)|_J\|_1\le C\exp(-c d^{1/2}). \qquad (15)
$$

#### 6.1 The reference ring and the cost of a pair

Take $L=16d$ and identify the window with a segment of the ring. We may suppose $d$ large. Use the product of the window state and the periodic ground state $\omega_L$. For a pair of cuts in the interior margins exchange their intervening interval and then apply repairs with support radius $k=k_j$, as in (10), with one independent auxiliary system initialized to $|0\rangle$ at each cut. All enlarged repair neighborhoods are required to lie inside the margins, avoiding $J$ and both outermost sites. Write $\eta$ for the state on the reference ring after this operation and $E$ for its excess energy.

Every such exchange, starting afresh from $\theta\otimes\omega_L$, satisfies

$$
0\le E\le \theta(D_{l,L}+D_{r,L}),\qquad D_{x,L}=(\operatorname{id}\otimes\omega_L\otimes\langle0|\cdot|0\rangle)(C_x(\widetilde V_k)). \qquad (16)
$$

Indeed (10) is a local commutator identity on the window. The first energy change is nonnegative by (14), applied to the matrix elements of the unitary from the initial ring and auxiliary vector to an orthonormal basis of the ring and auxiliaries and summed. The second energy change is $E$. Also $\eta$ agrees with $\theta$ everywhere strictly inside the exchange away from the repairs, including joint marginals there. No smallness of the boundary interaction is used. With no repairs at all the same argument bounds $E$ by a constant $E_*$, since only the two crossing bonds in each copy enter.

Write $D_x$ for the corresponding cost reduced against $\omega$. The local support has length at most $2k+2$, and the norm is bounded by $C_0$ with $C_0\ge1$. Uniformly in the cuts, (4) and (11) imply

$$
\|D_{x,L}-D_x\|\le Ce^{-cL}.
$$

We will take $d$ comparable to $k^2$. Fix $t>0$ so small that $t C_0< a_0$ and $t C_0$ is less than half the decay exponent in (13). Take $B=t k D_x$. By the spectral theorem and (13),

$$
\omega(e^B)\le1+t k e^{t k C_0}\sqrt{\omega(D_x^2)}\le1+Ce^{-ck}.
$$

Use the same even block size for all cuts of a given orientation by padding with identities.

#### 6.2 Moving the cuts inward

Inside either of the two untouched portions of the margins that were transferred to the reference ring, choose $m'$ prospective cuts with supports separated by even gaps at least $a_2 k$. At each side take a common orientation. Use (7) for their translated $B$'s in $\eta$, where on these supports $\eta=\theta$. The closing gap is allowed to be longer. The total ring length is polynomial in $k$. Dividing by $m'$ and undoing the scaling proves

$$
\frac1{m'}\sum_x\theta(D_{x,L})\le C_2 E/m' + C e^{-ck}. \qquad (17)
$$

Indeed $b_j/(tk)=b_0/(tk_0)$ is independent of $k$. All exponential errors remain of that form with adjusted constants.

Use $m'=\lceil 4 C_2\rceil$ (increasing $C_2$ to at least one). Choose a cut on each side with expectation at most its average. Execute the next exchange with these cuts on the **original** product state. Formula (16) gives

$$
E_\mathrm{next}\le E/2+C e^{-ck}.
$$

The fresh start is essential. The earlier ring state is used only for the bound on the averages, so no cost of preparing that state is added to $E_\mathrm{next}$.

Here are details of the space budget. Reserve a strip of width $C_3 k$ per round in each margin, rounding up to even length. It fits $m'$ supports of even length at most $2k+4$, the least even gap above $a_2 k$ between consecutive supports, and at least $4k+8$ spare sites at each end. Each orientation can use its own grid. The unused part of the even ring gives an even closing gap larger than the required one. Start with an unrepaired exchange having cuts just inside the window, leaving the outermost two sites on each side untouched. Reserve the strips consecutively toward $J$, starting at least $4k+8$ sites inside these first cuts. For $k$ rounds the total width needed per side is at most $C_4 k^2$, including all padding, for a fixed $C_4$. The strips of the next round are strictly inside every possible previous pair and disjoint from the preceding repairs. Take the largest dyadic $k=k_j$ with $C_4 k^2\le d$. Then $d<4 C_4 k^2$, justifying the polynomial and lower bounds on $L$ used above. The constants for the insertion gap and for $C_2$ were fixed before $C_4$.

After $k$ rounds $E\le2^{-k}E_*+2C e^{-ck}$. The uniform ring gap gives $1-\eta(|0_L\rangle\langle0_L|)\le E/\gamma$. By the pure-state trace distance bound, $\|(\theta-\omega_L)|_J\|_1\le 2\sqrt{E/\gamma}$. Apply this same estimate to the window restriction of $\omega$, which also satisfies (14), with the identical reference ring. The triangle inequality proves (15). Increase $C$ for bounded $d$.

In particular a ground state of a chain with additional degrees of freedom or any self-adjoint boundary terms satisfies (14) if those terms commute with the tested interior algebra and the original interaction there is unchanged. Its restriction obeys (15), even for degenerate ground spaces and boundary terms whose norms grow with volume. The proof gives no lower bound on the gap of that perturbed chain.

### 7. Recovering all periodic gaps from one bulk representation

Return to the hypotheses of Section 4. Denote the actual vacuum gap by $\Delta$ and the periodic eigenvalues in increasing order, with multiplicity, by $E_n,E_n+\delta_n,\ldots$. We show

$$
E_n-n e_\infty\longrightarrow0,\qquad \delta_n\longrightarrow\Delta. \qquad (18)
$$

Here $e_\infty$ is the expectation in $\omega$ of the energy per site, using one representative per translation orbit of interaction terms. Take $n$ larger than twice the interaction range. No parity restriction is present. The periodic Hamiltonian is obtained by summing each of these terms once per site, wrapping indices cyclically.

#### 7.1 Cutting a ring out of the line

Cut between $0,1$ and between $n,n+1$. Exchange the two outgoing right halves **at the joins**, pairing $0$ with $n+1$ and $n$ with $1$. For a crossing term keep the sites on its left and move those on its right to the same offsets from the other cut. The resulting formal interaction is the sum of a ring on $[1,n]$ and a line on the complement with the gap in the labels closed. Let $K_n$ be this new formal sum minus the old one. Its norm is uniformly bounded. In coordinates on two fixed windows around the old cuts it is precisely $K$ of Section 4, with right half exchange. In coordinates on the two new joins, the reverse change $-K_n$ is the same $K$.

In the split representation let $J_1$ implement the relabeling that removes site $1$ into a separate single-site tensor factor and closes up the remaining line. More explicitly, the Hilbert space factors into the type I factors of the left and right halves. Splitting the first site off the right factor leaves an irreducible representation of sites $[2,\infty)$. This representation, translated back one step, is unitarily equivalent to the old irreducible right representation. Indeed translation in the full vacuum representation gives a normal isomorphism between the two right von Neumann factors respecting their local matrix algebras, and an isomorphism of full operator algebras is spatial on their defining Hilbert spaces. This gives $J_1$, leaving the left representation unchanged.

Let $B_1$ be the finite formal difference between the line with this site inserted and the closed-up line with the site decoupled, expressed in the new coordinates. Then

$$
J_1 G_0 J_1^*=1\otimes G_0+B_1+c_*1
$$

for a real $c_*$. The two operators apart from the scalar generate the same dynamics on the relabeled algebra by bounded perturbation on the local core, and the representation is irreducible. Iterating on the remaining line defines $J_n$. The successive differences telescope, since each subtracts the line used in the next step. Thus after reconnection

$$
J_n(G_0+K_n)J_n^*=H_n\otimes1+1\otimes G_0+n c_*1. \qquad (19)
$$

In particular the infimum is $a_n=E_n+n c_*$.

#### 7.2 The forward comparison

Fix $\epsilon>0$. By (8)–(12) there is an ordinary local unitary $V$ for the right half exchange with

$$
\langle\Xi,V^*(G+K)V\Xi\rangle<\epsilon.
$$

Indeed $G+K=WGW$ has vacuum $\Phi$ and one may take $V=V_r^*$ from (12). The vector $V\Xi$ is exponentially close to $\Phi$ and $\|(G+K)V\Xi\|\le Cr+\|K\|$, so the expectation is small. Equivalently this is the expectation of the local observable $V^*[H^{(2)},V]+V^* K V$.

Place this unitary on the two old windows and apply it to $\Omega$. The expectation of $G_0+K_n$ tends to the displayed value. Indeed the two-window observable is the same finite matrix for all large $n$, and the vacuum clusters. To see clustering, any weak operator limit of distant translates of a local operator commutes with the local algebra and is scalar by purity, with its scalar fixed by translation invariance. Expanding in a finite tensor basis suffices for the two windows. Hence $\limsup a_n\le0$.

#### 7.3 The reverse comparison and the first excitation

We record why the two lowest ring vectors look like the same vacuum near the seam. Every limit of cyclically invariant ring ground states on fixed windows is an invariant ground state by the local inequality. Therefore it equals $\omega$ and $E_n/n\to e_\infty$. More generally cyclically invariant states of excess $O(1)$ have the same limit. Apply the product-channel argument of Section 4.3 to a positive fraction of the sites with disjoint enlarged supports. Each translate has the same cost and their total is bounded below by minus the excess. Thus every limiting local channel cost is nonnegative, which implies the ground inequality as before.

In fact $\limsup\delta_n\le\Delta$. Use a simultaneous energy and translation ground vector, subtract the mean from a fixed local test operator and apply it to that vector. The Rayleigh quotient above $E_n$ converges to the quotient of the two sides of (5) with $\gamma$ omitted for any positive limiting variance. The infimum of these quotients is $\Delta$ by the local core property. This argument also applies at degeneracy, when $\delta_n=0$.

Choose two orthonormal simultaneous eigenvectors for the two lowest energies. The mean of their vector states converges locally to $\omega$, including at the periodic seam. The convergence holds uniformly for every unit vector in their span. Otherwise choose a violating sequence and its orthogonal partners. Their equal mixtures are the same means. Taking local subsequential limits contradicts purity of $\omega$.

Tensor this two-dimensional space with the exterior vacuum in (19). Put the same fixed $V$ from the forward comparison on the two **new** windows and transport back by $J_n^*$. On each unit vector the energy change from the reconnected generator before the unitary to the original generator after the unitary is the expectation of the same local observable $V^*[H^{(2)},V]+V^* K V$ in new coordinates. This uses the reverse change $-K_n$ and the commutator with the reconnected dynamics. These expectations have limsup at most $\epsilon$ uniformly, since the exterior is independent and the ring seam converges as just proved. On the lowest vector nonnegativity gives $\liminf a_n\ge-\epsilon$. On the full two-dimensional space there is a transformed vector orthogonal to $\Omega$, so

$$
\Delta\le a_n+\delta_n+\epsilon+o(1).
$$

Since $\epsilon$ is arbitrary we obtain $a_n\to0$, hence $c_*=-e_\infty$, and $\liminf\delta_n\ge\Delta$. This proves (18). In particular the ground vector is simple for all sufficiently large rings, including odd ones.

### 8. From periodic gaps to uniqueness without a transfer operator

We now assume only a fixed translation-invariant finite-range interaction on the line, with $\delta_n\ge g>0$ for every sufficiently large multiple of some fixed integer $p_0\ge1$. We derive the hypotheses of Section 4. The main point is to rule out another minimizing invariant state even when it has no known entanglement bound. We adapt the seam construction of Li and Zou [L, Supplement VI.C–D and XI, Lemmas XI.9–12]. We give the argument for infinite states, including a simultaneous recurrence argument, so none of the estimates of [L] are required.

#### 8.1 Absolute energy errors on the given sequence

Write the interaction as translates of a self-adjoint $h_0$ supported on $[1,R+1]$, $R\ge1$, and let $e_\infty$ be the minimum of $\theta(h_0)$ over invariant states. Restricting a minimizer to a ring changes the total energy from $ne_\infty$ by $O(1)$, while any limit along a subsequence of cyclically invariant ring ground states is invariant on the line. Thus $E_n/n\to e_\infty$ for the full sequence. Every invariant algebraic ground state has this density by the reset argument of Section 3.3, with a bounded number of crossing terms.

On any subsequence of the specified multiples take a further local limit $\omega$ of the ring vacua. It satisfies (5) with $g$ and is pure and split. Apply (19) with this $\omega$. That identity uses no uniqueness assumption. Since $K_n$ is uniformly bounded, $|E_n+n c_*|\le\|K_n\|$, so again $c_*=-e_\infty$. The two comparisons in Section 7 with only the lowest vector give $E_n-ne_\infty\to0$ along the further subsequence. The reverse comparison here uses just the chosen convergence to $\omega$ on the ring seam. This proves convergence of the absolute energy error along all specified multiples.

#### 8.2 A simultaneous choice of separations

Fix a finite collection of invariant states and a block length $l$. For arbitrarily large $m$ divisible by $p_0$, the joint density matrix on two length-$l$ blocks with starts separated by $m$ is arbitrarily close in trace norm to its block interchange, simultaneously in all these states.

Indeed each matrix entry is a matrix coefficient of $U^m$ for the unitary implementing translations in the direct sum of the cyclic representations. The interchanged entry is given by the same coefficient at $-m$ by invariance and commutation of disjoint observables. To see that the differences can be made small put $m=p_0 j$ and take the finitely many complex spectral measures for $U^{p_0}$. Approximate their atomic parts in variation by finitely many atoms. The positive integers $j$ for which all these phases to the $j$th power are close to one have bounded gaps, by compactness of the closed cyclic subgroup of the finite torus and a finite cover by translates of an identity neighborhood. For each nonatomic part the Cesàro mean of the squared moduli of its Fourier coefficients at $j$ or $-j$ tends to zero. Expand the square as a double integral and use dominated convergence off the diagonal, which has zero product variation. Thus a set of density one meets the return set at arbitrarily large indices with every continuous contribution small. Finite dimensionality proves the assertion.

#### 8.3 Closing a minimizing state on a ring

Fix two invariant minimizers. For either such state write $S(s)$ for the entropy of an interval of length $s$ with natural logarithms, $S(0)=0$, and $s_j=S(j)-S(j-1)$. By strong subadditivity and translation invariance, $s_j$ decreases to a finite limit $s_\infty$ (it cannot turn negative). Choose $b$ large for both states. Put $l=R+b$ and choose a common $m>3l$ as in Section 8.2. On the ring of size $2m$ arrange the blocks in order

$$
E_-\, B_-\, C\, B_+\, E_+\, D,
$$

with lengths $R,b,m-l,b,R,m-l$. Write $E=E_-\cup E_+$ and $B=B_-\cup B_+$. The reference marginal $\rho$ on the interval $E_- B_- C B_+ E_+$ comes from the line. The initial marginal on the arc omitting $C$, namely $B_+ E_+ D E_- B_-$, also comes from the line. Its restriction $\sigma_{EB}$ differs from $\rho_{EB}$ by at most $\varepsilon$ in trace norm by the common choice of $m$, since the two length-$l$ blocks have been interchanged without internal reversal.

In $\rho$ the conditional mutual information obeys

$$
I(E:C\mid B)=S(E\mid B)-S(E\mid BC)\le 2R(s_{b+1}-s_\infty).
$$

For the first term discard conditioning down to the neighboring buffer on each side, using the chain rule and strong subadditivity. The second is the difference of the entropies of two nested intervals, of lengths differing by $2R$. The bound is independent of $m$.

We need the marginal on $BC$ exactly right, since $C$ may be arbitrarily long. First correct $\sigma_B$ to $\rho_B$ by a channel on $B$ with small disturbance to any extension, as in [L, Lemma XI.9]. Put $D_+=(\sigma_B-\rho_B)_+$, $t=\operatorname{Tr}D_+\le\varepsilon/2$, $Y=\rho_B+D_+\ge\sigma_B,\rho_B$, $F=\sqrt{\rho_B}\,Y^{-1/2}$ on the support, zero elsewhere. This is a contraction and $F\sigma_B F^*\le\rho_B$. The failure probability $p=1-\operatorname{Tr}(F\sigma_B F^*)$ is at most $t$, by tracing $D_+$ against $Y^{-1/2}\sigma_B Y^{-1/2}\le1$. Add to $X\mapsto FXF^*$ a replacement branch of weight $\operatorname{Tr}((1-F^*F)X)$ and output state $(\rho_B-F\sigma_B F^*)/p$, arbitrary if $p=0$. Since $Y^{-1/2}\sqrt{\sigma_B}$ is contractive,

$$
\|(F-1)\sqrt{\sigma_B}\|_2^2\le\|\sqrt{\rho_B}-\sqrt Y\|_2^2\le t,
$$

where the last step uses operator monotonicity of the square root. Applying $F$ to a purification changes its vector by at most $\sqrt t$, so the total trace-norm disturbance is at most $2\sqrt t+t$.

Now apply the recovery channel $B\to BC$ of [J, Corollary 4.1, with the averaged map of Remark 2.2, (21), and the exact recovery property in Remark 2.4] for $\rho$. Its averaged rotated Petz formula sends $\rho_B$ exactly to $\rho_{BC}$ and it may be extended trace preservingly off the support. Applied to $\rho_{EB}$ it recovers $\rho$ within $2\sqrt{I(E:C\mid B)}$ in trace norm by the fidelity bound. Hence the actual output on $EBC$ is within

$$
\varepsilon+2\sqrt t+t+2\sqrt{2R(s_{b+1}-s_\infty)}
$$

of $\rho$ by contractivity. The marginal on the complementary interval $E_+ D E_-$ is unchanged. All terms wholly on either interval $BC$ or $E_+ D E_-$ therefore have their exact line expectations. At most $2R$ remaining terms meet the two joins and are contained in $EBC$. The total energy differs from $2me_\infty$ by at most $2R\|h_0\|$ times the displayed error.

Take $b\to\infty$ and $\varepsilon\to0$, using the same ring sizes for the two minimizers. Both constructed states have excess tending to zero by Section 8.1. The ring gap gives trace distance tending to zero from the same rank-one ground state. On any fixed block inside $D$ they retain their respective original marginals, proving equality. Every invariant ground state is a minimizer and a limit of ring vacua supplies one such state with (5). This proves the converse, hence also (18) on **all** sufficiently large sizes in the sense of its two limits.

#### 8.4 Exponential convergence and a converse to the finite test

For any chain of Theorem B, the periodic marginals converge exponentially in $n$ on intervals of length at most $n/4$. Under a periodic gap assumption [L, Proposition IV.1, (66)] compares two rings on intervals of length at most one twelfth of the smaller circumference. We supply a short proof using just the comparison already proved and local filtering.

Take two $n$-rings, cut one bond on each at the same position and reconnect into a $2n$-ring as in Section 7. Use the metric of the $n$-ring with the two copies in one cell. Both Hamiltonians have uniformly bounded range and strength, apart from additive scalars. Denote the centered ones by $G$ and $T_*$ and their vacua by $\psi$ and $\phi$. By (18) both gaps are at least $\Delta/2$ for large $n$, and $T_*-G=K+(2E_n-E_{2n})1$ with the scalar tending to zero. Use the fixed local unitary $V$ of Section 7.2 with $\epsilon<\Delta/8$. Since the input windows converge to the independent vacuum windows,

$$
\limsup_n\langle V\psi,T_*V\psi\rangle\le\epsilon.
$$

Thus $q_n=|\langle\phi,V\psi\rangle|\ge1/2$ eventually. Change the phase to take the overlap positive.

Average $e^{itT_*}V e^{-itG}$ against the Gaussian of Section 5 with $r=\lfloor n/8\rfloor$. The resulting contraction takes $\psi$ to within $Ce^{-cr}$ of $q_n\phi$, and its adjoint takes $\phi$ to within the same accuracy of $q_n\psi$. The integrand factors as the scalar phase times the cocycle for $K$ times the $G$-evolution of $V$. Both nonscalar factors admit the buffer approximations of Section 5.1 by the same Lieb–Robinson estimate. The polar argument of Section 5.2 thus gives a unitary on the buffer taking $\psi$ to $\phi$ up to error $Ce^{-cn}$. Outside the buffer the two states agree to that accuracy on the full unit ball. By translation invariance any interval of length $n/4$ or less can be placed there. Summing the comparisons along $n,2n,4n,\ldots$ gives the claimed estimate since the ring vacua converge locally to $\omega$. In particular

$$
|E_n-ne_\infty|\le Cn e^{-cn}.
$$

For the real transfer class of Section 1 this also proves necessity of a finite test. Take large even $k$ and $b=A k$ with $A\Delta/2>2\log p$. On sizes $k,2k$ the excited weights relative to the leading one sum to at most $p^{2k}e^{-b\Delta/2}$, tending to zero. Thus $T(2k,b)\to1$ and

$$
S(k,b)=e^{-b(E_{2k}-2E_k)}(1+o(1))\longrightarrow1.
$$

There is a pair in (1) with both inequalities strict, and by continuity $b$ can be taken rational. Conversely Section 1 and Section 8 imply Theorem B from any pair satisfying (1).

For each positive integer spin $S$, the irreducible representation is realized on real spherical harmonics of degree $S$, complexified. Its three infinitesimal real rotation matrices are skew-symmetric, so multiplication by $i$ gives the spin generators up to a common sign and the isotropic bond has exactly the form in Section 1. Consequently the simple gapped bulk assertion of Theorem B for that spin is equivalent to the existence of a strict finite certificate. For algebraic matrix entries one can enumerate even sizes and positive rational inverse temperatures, dovetailing rigorous exponential series enclosures. This search terminates for each spin satisfying the assertion. It supplies no general termination theorem for the family of all positive integers.

### 9. Stability and a stronger screening bound under a preparation hypothesis

The next results use an additional input. We state it explicitly to separate the logical status of the conclusions. Throughout this section take the equivalent hypotheses of Theorem B. On every sufficiently large ring let $\widehat H$ be the sum of $H_L$ and its complex conjugate on a second chain. Denote its lowest energy by $\widehat E$.

**Hypothesis P.** There is a unitary $T$ on the doubled ring taking its vacuum to a product vector $\Omega_*=\bigotimes_x e_x$ over doubled sites. With $Q_x=1-|e_x\rangle\langle e_x|$ on the indicated site,

$$
K_*=T(\widehat H-\widehat E)T^*\ge\kappa\sum_x Q_x,\quad \kappa>0. \qquad (19a)
$$

Conjugation by $T$ or $T^*$ takes each observable on an interval $X$ to within $C|X|\|A\|e^{-cn}$ in norm of the algebra on its $n$-neighborhood. All constants are independent of $L$.

This is the input proposed in [L, Supplement, Proposition IV.1, Theorems V.1 and VI.1, (88) and (156)]. Its fixed-range and size-consistency conditions hold for the interaction here, and (18) supplies the all-size periodic gap. We use P only in this section. The periodic weak-perturbation theorem itself is due to [L, Theorem I.1, spin part]. We give the needed transport argument to make the additional local conclusion precise.

#### 9.1 Stability in product coordinates

Perturb the first chain by an arbitrary Hermitian interaction $V=\sum_X V_X$ on the ring of fixed maximum diameter $R'$ with

$$
\|V\|_\mathrm{loc}=\sup_x\sum_{X\ni x}\|V_X\|\le\epsilon.
$$

We can also perturb the conjugate chain by its conjugate, doubling this budget. Constants may depend on $R'$ and on the reference interaction. We claim that for small enough $\epsilon$ the perturbed doubled Hamiltonian has a transformation with (19a) with $\kappa/2$ in place of $\kappa$, and with the locality error replaced by $C|X|\|A\|e^{-cn^\alpha}$ for some fixed $0<\alpha\le1$.

Here are details following the normal-form argument of [L, Supplement III]. Say that terms indexed by $x,r$ are shells if they are supported on the radius-$r$ ball about $x$. For $K_*$ and $V'=TVT^*$, with doubling understood, the shell bounds are $C e^{-cr}$ and $C\epsilon e^{-cr}$. Anchor each initial term at one point, sum at fixed anchor, conjugate and telescope normalized partial traces on growing balls, using twice the best local approximation error. Scalars do not affect dynamics.

Along $K(s)=K_*+sV'$, as long as the lowest eigenvalue $e(s)$ stays simple and separated by more than $g=\kappa/2$, choose a real even filter $w$ of integral one with Fourier support strictly inside $(-g,g)$ and $|w(t)|\le Ce^{-c\sqrt{|t|}}$. For example use the inverse Fourier transform of the bump proportional to $\exp(-1/(1-(2u/g)^2))$ on $|u|< g/2$, zero elsewhere, normalized at zero. Its derivatives of order $j$ have bounds $C^{j+1}(j!)^2$ by the Cauchy estimate on disks of radius a small fixed fraction of the distance to the endpoint, using exponential decay in the reciprocal distance there. Integrate by parts with $j$ a small multiple of $\sqrt{|t|}$.

With $\alpha_t^s$ the dynamics of $K(s)$ put

$$
\mathcal F_s(A)=\int w(t)\alpha_t^s(A)\,dt,\qquad D_s=\int w(t)\int_0^t\alpha_u^s(V')\,du\,dt.
$$

Let $U_0=1$ and $\dot U_s=-iU_sD_s$. Integration of the Heisenberg derivative gives $i[D_s,K(s)]=V'-\mathcal F_s(V')$, so

$$
\frac{d}{ds}(U_s K(s)U_s^*)=U_s\mathcal F_s(V') U_s^*.
$$

The filter has no matrix elements between the ground vector and its complement. The off-diagonal formula for the derivative of an isolated spectral projection (or differentiation of the eigenvalue equation) therefore makes the transported ground projection constant.

For clarity, the locality bounds used here follow from [LR, Theorem 3.1]. A shell bound $Ce^{-cr^\beta}$, $0<\beta\le1$, gives finite interaction norm for $F(j)=e^{-\mu j^\beta}/(1+j)^2$ at sufficiently small $\mu$, by summing over radii at least half the separation and at most $2r+1$ possible centers per site. The convolution estimate follows as in Section 5 by subadditivity. The bounds are uniform on rings. Summing the commutator estimate over the exterior of an $n$-neighborhood and averaging exterior unitaries gives local approximation error at most $C|X|\|A\|e^{v|t|-c'n^\beta}$ for an observable on $X$. This holds also for the inverse of a time-dependent evolution by reversing its generator in time. To filter the terms at one anchor, retain radii at most $n/2$ and times at most a small multiple of $n$ in absolute value, using the exponential shell bound for $K(s)$. The omitted integrals, including the factor $|t|$ for $D_s$, and the approximation errors are at most $C\epsilon e^{-c\sqrt n}$. Telescoping partial traces gives this stretched exponential shell bound for $D_s$ and for the filtered perturbation. Applying the same locality estimate to the evolution over $0\le s\le1$ generated by $D_s$ gives stretched exponential locality in both directions. For compositions take half the available enlargement at each step and absorb polynomial factors. In particular the transported filtered perturbation at each anchor has this approximation bound with prefactor $C\epsilon$.

Subtract the vacuum expectation at each anchor. Each centered transported term annihilates $\Omega_*$ by the filter property and transport of the vacuum. Their sum is the derivative of $U_s(K(s)-e(s))U_s^*$ by the eigenvalue derivative formula. Telescope now using **vacuum matrix elements** on the complement of growing balls. This still costs at most twice the best local approximation error and every difference annihilates the local product vacuum. A self-adjoint shell $a$ on $X$ annihilating the local vacuum is bounded above and below in form by $\pm\|a\|\sum_{x\in X}Q_x$. Summation and integration prove

$$
U_s(K(s)-e(s))U_s^*\ge(\kappa-C\epsilon s)\sum_x Q_x.
$$

Take $C\epsilon<\kappa/4$. The right side gives a gap strictly above $g$ throughout the interval of validity. Continuity on each ring extends the argument to $s=1$. This proves the claim with transformation $U_1T$. The single-chain gap follows by tensoring with the conjugate ground state. In particular perturbations need not be translation invariant.

#### 9.2 Localizing an exact vacuum cancellation

We prove an elementary fact that retains the exponential rate when $\epsilon=0$. Use $K$ for the centered, transformed doubled Hamiltonian, and $\beta=1$ in the unperturbed case or the stretched exponent in the perturbed case. By locality, $K$ has shells of norm at most $C e^{-cr^\beta}$. It has an exact decomposition with such bounds (possibly smaller $c$) in which every term kills the local vacuum.

Indeed center each initial shell in the product state. For the moment retain only shells on intervals of length less than $L/3$, grouping the remaining sum into a remainder of norm at most $Ce^{-c'L^\beta}$. For a retained shell $a_X$ decompose $a_X\Omega_*$ into components according to the first and last site orthogonal to the local vacuum along $X$, using the commuting projections $Q_x$. Each component is a vector $v_I$ on the intervening interval $I$, including its endpoints, times the vacuum outside. The component with no such site is zero. Subtract from $a_X$ the sum over these intervals of

$$
|v_I\rangle\langle\Omega_I|+|\Omega_I\rangle\langle v_I|,
$$

extended by identity, where $\Omega_I$ is the product vacuum on $I$. This kills the local vacuum and increases the norm by at most a quadratic factor in $|X|$. For the same $I$ the subtracted vectors sum to the projection of the retained total acting on $\Omega_*$ onto the excitation patterns with shortest containing arc $I$. Indeed a nonempty pattern contained in an arc shorter than $L/3$ has a unique such minimal arc, the same in every retained shell containing it. Since $K\Omega_*=0$, each vector sum is bounded by the norm of the remainder. There are at most $L^2$ arcs. The remainder plus all subtractions is a single full-ring term of stretched exponentially small norm that kills the vacuum too. This proves the assertion.

#### 9.3 Resetting an interior interval

Take $d$ sufficiently large. Use a window containing an interval $J$, $|J|\le d$, and margins of length $d$, with the actual fixed-range interaction, possibly perturbed. Require the local ground inequality for every test supported at distance greater than the interaction range from the exterior. On a ring of size $L=16d$ agreeing on the interaction terms wholly inside the window, extend the window state arbitrarily and tensor with a conjugate ring vacuum. Use a second independent doubled ring in its vacuum. In transformed coordinates let $p_x$ be the expectation of $Q_x$ in the first doubled ring.

For any interval $I$ at distance at least $d/3$ from the window exterior, swap $I$ between the two doubled rings in product coordinates. The total energy change is at least $-Ce^{-cd^\beta}$. In fact the physical unitary is within this norm error of a unitary supported on the $d/6$ enlargement, by locality. One can conjugate the individual site swaps separately, approximate each by a local unitary using polar decomposition, and telescope the product. Locality on two copies for a site swap follows by expansion in a fixed finite matrix basis. The total Hamiltonian has norm $O(d)$, absorbed into the error. For the approximating unitary the first physical chain has nonnegative energy change by the local ground inequality applied to its Kraus operators with the other factors initially independent. All remaining physical chains start in ground states.

In the first doubled ring the operation replaces $I$ by vacuum, leaving its exterior marginal unchanged. The second has the original marginal on $I$ and vacuum outside. The latter energy above vacuum is at least $\kappa'\sum_{x\in I}p_x$, with $\kappa'=\kappa/2$. To obtain an **upper** bound on this quantity, consider the compression of $K$ to $I$ by exterior vacuum matrix element. Its expectation in the original marginal is this same energy. Terms entirely inside $I$ contribute exactly their original expectation, and entirely exterior terms give zero.

For the requisite comparison, the first-ring energy change alone is at least $-Ce^{-cd^\beta}$ as well. To see this, only the first doubled ring is tested for its energy change, with the second doubled ring treated as an ancillary system. The first physical chain obeys the local inequality and its conjugate partner starts in a ground state. Therefore the sum of the original expectations of terms interior to $I$ is at most the change from crossing terms plus the error. Each crossing term on $X$ contributes in absolute value at most $\|a_X\|\sum_{x\in X}p_x$ in any of the original, reset or compressed states by Section 9.2. More explicitly, write $\sigma$ for the original state, $\sigma_o$ for the state reset on $I$ and $\sigma_i$ for the state reset on its complement. Then

$$
\sigma_i(K)\le Ce^{-cd^\beta}+(\sigma_i+\sigma_o-\sigma)(K).
$$

In the last combination all purely interior and purely exterior contributions cancel. It follows that

$$
\kappa'\sum_{x\in I}p_x\le C\sum_x e^{-c\,\mathrm{dist}(x,\partial I)^\beta}p_x+Ce^{-cd^\beta}. \qquad (20)
$$

Here $\partial I$ consists of its two endpoints. A crossing shell containing $x$ has radius at least half the distance to an endpoint up to one site, and the polynomial count of centers is absorbed by the exponential.

Fix a site $y$ within $d/8$ of $J$ and take $I$ to be the ball about $y$ of radius $r=0,\ldots,D=\lfloor d/3\rfloor$. Multiply (20) by $e^{-a r^\beta}$ and sum. For $s=\mathrm{dist}(x,y)$ the right coefficient is at most $C' e^{-a s^\beta}$ uniformly for $0< a< c/2$ by subadditivity and summability, since the endpoint distance is at least $|r-s|$. For $s\le D/2$ the left coefficient is at least $\kappa' M e^{-a M^\beta} e^{-a s^\beta}$ using $M$ consecutive radii starting at $s$, for $D\ge2M$. Take $M$ large and then $a$ small to absorb the right coefficient with a strictly positive margin. The other sites together cost at most $CL e^{-a(D/2)^\beta}$. Hence $p_y\le Ce^{-cd^\beta}$.

A union bound on the commuting projections in the $d/8$ enlargement gives trace distance at most $Ce^{-cd^\beta}$ from the product vacuum there by the pure-state bound. Transporting norm-one tests on $J$ into this enlargement gives the same bound against the physical ring vacuum. Comparing two window states via that same ring proves screening. For a weak interaction on the entire line one may take a ring perturbation retaining just the terms in the window. Subsequence limits of ring vacua on growing windows are ground states satisfying (5) with a common positive lower bound. The comparison proves uniqueness and thus convergence. This establishes the asserted local stability even for spatially varying weak perturbations, under P.

### Scope and reproducibility

For Theorem A combine (1), Sections 2–4 and the construction in Section 5. Theorem B uses Sections 4, 5, 7 and 8 and, for the finite test, Section 1. Theorem C uses Sections 1, 3, 5 and 6. Only Theorem D uses P. The proof gives no uniform positive lower bound as the spin increases and does not settle the Haldane conjecture for every integer spin. A bulk gap need not control the low-lying edge spectrum of an open chain.

The [reproduction instructions](reproduction/README.md) supply the exact commands and dependencies. The nine scaled trace integers in [thermal.txt](reproduction/thermal.txt) and the variational integers in [trial.txt](reproduction/trial.txt) can be regenerated from the included source. No numerical eigensolver or stochastic sampling is used.

## 参考文献

- [O] OpenAI, [The periodic spin-one Haldane gap](https://github.com/openai/math/blob/main/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf), September 24, 2026. The thermal moments, initialization and variational tensor parameters originate here.
- [T] H. Tasaki, [On the uniqueness of translation-invariant ground states of the S = 1 Heisenberg and J–D antiferromagnetic chains](https://arxiv.org/abs/2610.34330v2).
- [L] K. Li and L. Zou, [Stability of energy gap of macroscopic quantum matter](https://arxiv.org/abs/2611.06528v1). P refers specifically to the spin results in the supplement.
- [Lu] S. Lu, [Bridging gaps with tensor networks. From the Haldane gap and beyond](https://arxiv.org/abs/2611.11049v1).
- [G] T. Grover, [Extensions of the Haldane gap proof. Higher dimensions, near degeneracy, fermions and tensor-network states](https://arxiv.org/abs/2611.07400v1).
- [BR] O. Bratteli and D. W. Robinson, [Operator Algebras and Quantum Statistical Mechanics 2](https://doi.org/10.1007/978-3-662-03444-6), second edition, Springer, 1997.
- [M97] T. Matsui, [Translational symmetry breaking and soliton sectors for massive quantum spin models in 1+1 dimensions](https://doi.org/10.1007/s002200050193), Communications in Mathematical Physics 189, 127–144 (1997).
- [M98] T. Matsui, [Positive energy representations for quantum spin models in 1+1 dimensions](https://doi.org/10.4064/-43-1-309-320), Banach Center Publications 43, 309–320 (1998).
- [M01] 松井卓，[量子スピン系の数理 ― VBS状態を巡って](https://www.jstage.jst.go.jp/article/sugaku1947/53/3/53_3_225/_pdf), 数学 53, 225–240 (2001).
- [KN] T. Koma and B. Nachtergaele, [The complete set of ground states of the ferromagnetic XXZ chains](https://arxiv.org/abs/cond-mat/9709208v2).
- [M] T. Matsui, [Boundedness of entanglement entropy and split property of quantum spin chains](https://doi.org/10.1142/S0129055X13500177). Numbering from [the author version](https://arxiv.org/abs/1109.5778v1).
- [U] A. Ukai, [On Hastings factorization for quantum many-body systems in the infinite volume setting](https://doi.org/10.1063/5.0239332). Numbering from [the author version](https://arxiv.org/abs/2407.12324v1).
- [LR] B. Nachtergaele, R. Sims and A. Young, [Quasi-locality bounds for quantum lattice systems. Part I. Lieb–Robinson bounds, quasi-local maps, and spectral flow automorphisms](https://arxiv.org/abs/1810.02428v2).
- [Y] A. Young, [Quantum spin systems](https://arxiv.org/abs/2308.07848v1).
- [DS] W. De Roeck and M. Schütz, [Local perturbations perturb exponentially locally](https://arxiv.org/abs/1501.04571v2).
- [DFC] W. De Roeck, M. Fraas and B. de O. Carvalho, [Pure gapped ground states of spin chains are short-range entangled](https://arxiv.org/abs/2511.14699v3).
- [J] M. Junge, R. Renner, D. Sutter, M. M. Wilde and A. Winter, [Universal recovery maps and approximate sufficiency of quantum relative entropy](https://arxiv.org/abs/1509.07127v3).
- [HTW] J. Henheik, S. Teufel and T. Wessel, [Local stability of ground states in locally gapped and weakly interacting quantum spin systems](https://arxiv.org/abs/2106.13780v3).
- [BDF] S. Bachmann, W. De Roeck, B. Donvil and M. Fraas, [Stability of invertible, frustration-free ground states against large perturbations](https://arxiv.org/abs/2110.11194v4).
- [Te] S. Teufel, [Local determination of low-energy states in gapped fermion systems with weak long-range interactions](https://arxiv.org/abs/2610.40337v2).

## 文献可得性与查新范围

The comparison with [M97] is limited to its abstract and the author's later accounts [M98, M01]. No inference about the full hypotheses of [M97] is required. Preprint references identify the versions used. The literature comparison through December 14, 2026 does not establish priority.
