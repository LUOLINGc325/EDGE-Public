---
title: "Equilibrium computation, selection complexity, and switching-robust learning in scalar linear-quadratic games"
subtitle: "Sharp counts, certified binary approximation, and exact block minimization beyond periodic schedules"
date: "27 November 2026"
lang: en
---

# Abstract

We study infinite-horizon scalar discrete-time linear-quadratic games with strictly positive state and own-control costs and independently varying player discounts. Stationary homogeneous linear feedback equilibria are verified against arbitrary causal unilateral deviations for every initial state. A structured quadratic matrix polynomial gives the degeneracy-inclusive sharp bound of one to $2^N-1$ distinct equilibria. A coercive inverse-response potential yields global offline convergence, and an explicit maximal-count region has a binomial Morse-index distribution. We then distinguish equilibrium search, performance-constrained selection, and learning. For rational input and precision $p$, a certified algorithm computes rational gains with unilateral regret at most $2^{-p}x_0^2$ in time polynomial in the game input length and $p$. Interval stopping avoids exact sign comparison of sums of radicals, and no root-separation or nondegeneracy condition is used. In contrast, prescribing the physically stable closed-loop multiplier $1/2$ is NP-complete on an explicit rational family via a weak SUBSET-SUM reduction; counting its equilibria is #P-complete. The reduction has an explicit closed-loop band in which even approximate Nash profiles are absent in no-instances. A tie-aware scalar search also contains a strict local minimum for every parameter vector, including degenerate endpoints. Finally, for general $C^2$ potentials with equal-dimensional strictly convex block sections and a response-graph transversality condition, we prove that every prescribed bounded-gap exact-update schedule has strict-saddle basins of Hausdorff dimension at most the ambient dimension minus the negative Hessian index. The proof allows zero Hessian eigenvalues and uses a common indefinite cone for all complete update words. An analytic relaxation retains null-set avoidance. The schedule may be nonperiodic, but the exceptional set depends on its path; arbitrary state-adaptive scheduling and unbounded-gap i.i.d. coordinate selection are outside this theorem.

# 1. Problem, contribution, and relation to prior work

The number of equilibria, the convergence of a learning rule, and the local stability types of its fixed points are different questions. Even a scalar state can support exponentially many strategic responses. A sign parametrization does not by itself bound the number of roots, because one sign branch can cross the same level three times. Algebraic multiplicity must also be distinguished from the number of different strategies. For learning, independently varying discount factors introduce a separate difficulty: one player's optimal response need not place the current profile in every other player's finite-cost domain.

We connect these questions for the scalar model with strictly positive state and own-control costs. First, a structured quadratic matrix polynomial gives a global bound on the complete stationary linear equilibrium set. Second, an inverse-response integral yields a coercive potential on all of $\mathbb R^N$, whose critical set is exactly that finite equilibrium set. The finite count then turns descent and vanishing increments into convergence to one equilibrium, without assuming nondegenerate critical points. Third, saturation of the polynomial root budget forces every branch crossing in an explicit maximal-count region to be simple. A rank-one inertia calculation converts those crossings into the full binomial distribution of Morse indices and the local stability types of damped simultaneous best responses.

The resulting algorithmic statements permit arbitrary real initial gains, including mixed signs and infinite initial costs. They concern offline gain iterations with known model parameters. They do not assert stability of a physical trajectory controlled by gains that change online. The explicit residual bounds, admissibility test and exact unilateral-regret formula also distinguish convergence to a stationary point from a certified approximate Nash condition.


The computational and dynamical extensions below answer questions not settled by the count or by convergence alone. Theorem C2 gives a polynomial binary-time certificate for one approximate equilibrium under the actual causal-deviation objective. Theorems H1--H3 contrast that search problem with prescribed stable-performance selection, including an explicit near-Nash separation. Theorem L1 identifies a strict local minimum on the same scalar curve, with a necessary tie rule at coincident branch endpoints. These statements distinguish an exact existence result from the output guarantee of a finite-precision algorithm.

Theorem G2 is independent of the LQ parametrization. It applies to general $C^2$ objectives whose equal-dimensional block sections have attained minima and positive-definite own-block Hessians. Along the allowed update edges, the mixed Hessian must be invertible on the entire source response graph. For every prescribed bounded-gap schedule, the basin of a strict saddle of negative Hessian index $k$ has Hausdorff dimension at most $nd-k$. Hessian zero modes are permitted. The decisive step is a uniform indefinite-cone decrement for all complete update words, followed by intrinsic graph coordinates and a controlled pullback through the first singular update. This covers nonlinear aggregative objectives as well as bilinearly coupled block networks. An analytic version needs only a nonzero mixed-determinant witness on each allowed source graph, but claims null-set avoidance rather than the sharp global dimension bound.

For orientation, Sections 2--6 establish equilibrium verification and counting; Sections 7--8 develop the potential and local geometry; Section 9 gives certified computation; Sections 10--11 treat selection complexity and minimum selection; Section 12 proves the general scheduling theorem. Section 13 specifies reproducible finite checks, and Section 14 collects the limits of the results.

## 1.1. Scope of the comparison

Nortmann, Sassano, and Mylvaganam [1] analyze the scalar undiscounted discrete-time game. Their Theorem 2 includes uniqueness for small autonomous dynamics and exactly $2^N-1$ equilibria for sufficiently large dynamics. Cavalagli, Bemporad, and Zanon [2] treat a common discount factor and explicitly state the global upper bound $2^N-1$, attributing it to [1]. We therefore do not claim first announcement of that numerical bound in the common-discount model. Our counting result allows all player discounts to vary independently and gives a complete proof covering coincident polynomial roots and coalescing strategy labels.

Two-player counting and computation are treated by Salizzoni, Ouhamma, and Kamgarpour [3]; the two-player common-discount analysis in [4] also studies best-response dynamics. Continuous-time scalar games have earlier counting and eigenstructure methods, including Engwerda [5--7]. Neither matrix lifting nor the number $2^N-1$ is a new general idea across LQ games. Bilir and Chicone [12] give a quadratic-matrix-polynomial inertia theorem under a nonsingular Hermitian leading coefficient and a definite Hermitian part of the linear coefficient. The leading coefficient here is singular. Our direct homotopy proof treats its lost degree explicitly, but the positive-Hermitian-part inertia mechanism is established prior methodology, not a new general spectral principle. The strategy multiplicity bound and the outer real branch are separate ingredients needed for the game count.

Player-specific discounting is also established modeling practice. Huang, Yang, Mu, and Mei [8, version 5] analyze finite-horizon approximation of an infinite-horizon equilibrium under sufficient convergence conditions. Their examples with infinitely many equilibria concern a vector-state affine model with richer costs, outside our assumptions. The related data-based work [9] has a different computational objective. The research preprint [10] studies the three-player symmetric threshold. We do not claim those modeling choices, symmetric classifications, or finite-horizon approximation results.

The unpublished manuscript [11] is a particularly close predecessor. It proves common-discount global learning, symmetric classifications, rank-one inertia relations, and a sharp bound on attractive equilibria with heterogeneous costs. Its stated finite-cost initialization for asynchronous learning extends to any real gain vector after one exact best response: with a common discount, that one update makes the current closed loop finite-cost for every player. It also explicitly allows history-dependent random activation with conditional probabilities bounded below. Those initialization and scheduling observations are therefore prior consequences or prior statements, not independent contributions here. With different discounts, a single player's response does not provide that common admissibility guarantee. The all-space coercivity and globally damped simultaneous convergence proved below address that case. The exact binomial Morse distribution uses the full spectral multiplicity budget together with the known rank-one inertia structure. In addition, the existence of a branch with three crossings follows from the fold construction in [11]; our rational three-to-one example supplies a specific exact total-game certificate, rather than a first existence claim for that phenomenon.

Best-response potentials are an established concept [13]. The inverse-response integral construction used here is a specialization of the construction in Zenou and Zhou [14, Theorem 2, equation (10), and Section 3.3 of the 2022 version]. The current extended-real costs are not smooth finite-valued payoffs on the whole gain space, so the best-response equivalence is verified directly. Neither the general potential concept nor integration of inverse aggregate responses is claimed as new. The model-specific content is the analytic all-space response formula, coercivity despite infinite-cost profiles, the global convergence and explicit damping guarantees, and the connection from the sharp root budget to the complete Morse portrait. The descent estimates use standard coordinate-minimization and smoothness arguments, proved here to make their domains and constants explicit.

Hosseinirad, Salizzoni, Alian Porzani, and Kamgarpour [15] characterize exact potential structures for finite-horizon LQ games, including restrictive conditions for coupled scalar feedback and broader decoupled classes. Their potential preserves all unilateral cost differences. Our potential preserves coordinate minimizers; an explicit finite-cost counterexample shows that it need not even preserve the ordering of arbitrary improvements. The models and potential notions must therefore be kept distinct. Aggregative best-response potentials [16] and inverse-activation energies in symmetric neural networks [17] provide additional methodological background, rather than new constructions claimed here.

The full texts of [1--4], [8--11], the cited versions of [14], the author manuscript of [15], and the relevant original equations of [17] were checked. Reference [13] was checked through its publisher record and the author's institutional thesis chapter containing the definition. For [5] an institutional bibliographic record was available, for [6] a bibliographic citation was located in later work, and for [7] an institutional abstract and metadata were available. For [12], the publisher abstract and an author-attributed full-text transcription were available, but a verified PDF was not obtained. Reference [16] was checked through its abstract and the author's correction notice; its full proof was not obtained. No universal priority or exhaustive-proof-comparison claim follows from this search. All mathematical statements below have self-contained proofs.


The scalar curve used for the approximation algorithm joins the low-root branch to one high-root branch. Its existence geometry is already contained in [1, proof of Theorem 2(ii)] and in the proof below; it is not itself a new method. The enumeration algorithm in [2, Algorithm 1 and Section V] explores sign patterns and has exponential worst-case branch count. Engwerda [24] already uses scalar halving for a unique equilibrium in a continuous-time regime. Theorem C2 instead certifies approximate gains and actual causal regret for all positive-cost discrete-time inputs, including multiple equilibria and zero radicands, with a binary complexity proof. It does not compute all equilibria or an exact algebraic representation.

Exact alternating minimization already has saddle-avoidance theory. Li, Zhu, and Tang [18, Theorem 8 and Assumptions 2--3] analyze two blocks with fixed alternation, analytic strong biconvexity, and a full-row-rank cross-Hessian condition at saddles. Lee et al. [19, Sections 5.3--5.4] treat fixed cyclic coordinate and block gradient methods. Chen, Li, and Lu [20] treat randomized coordinate gradients and randomized step sizes. Chen, Li, and Li [21] give a fixed-small-step i.i.d. coordinate-gradient theorem with global Hessian boundedness, local Hessian regularity, and nondegenerate saddle assumptions. Panageas, Piliouras, and Wang [22] already establish nonautonomous saddle-avoidance results for vanishing step sizes. Thus neither saddle avoidance, exact-update avoidance, nor nonautonomy alone is claimed as new. An earlier scalar fixed-cycle result [27] also already uses response-graph inverses and Gauss--Seidel instability; that result is a predecessor, not a new contribution of Section 12.

The theorem below combines an arbitrary prescribed bounded-gap word, equal-dimensional multiblock exact minimization, $C^2$ regularity, and an explicit negative-index dimension bound under graph transversality. It also allows Hessian zero modes, but that feature alone is already compatible with the hypotheses of some of the closest alternating-minimization and fixed-map results; it is not a separate novelty claim. The combination proved here requires control of switching products and global graph pullbacks, not only instability of a fixed cyclic derivative. The conclusions do not subsume the genuinely unbounded-gap i.i.d. coordinate schedules in [20--21]. Swenson et al. [23] is a further direct best-response saddle-avoidance predecessor. Only its institutional abstract and bibliographic metadata were obtained, so its exact time model and degeneracy hypotheses cannot be compared here. No first-best-response or exhaustive-priority claim is made. The n-sided Polyak--Lojasiewicz results of [26] use additional hypotheses for global linear rates; no such rate is claimed here.

Muşat and Boumal [28, Definitions 2.4--2.8 and Theorems 2.10 and 2.14] provide nonautonomous center-stable graphs and inverse-null globalization, including nonisolated unstable fixed points. Their hypothesis uses a fixed splitting and fixed norms for comparison maps $T_k$, which need not equal the actual derivatives. We deduct this general framework and the dimension consequences of graph parameterization from novelty. Section 12 instead derives common-word energy and response-graph estimates from explicit exact-block assumptions. Proposition N1 gives a quantitative example whose displayed per-sweep representation fails the published NPH conditions under every fixed local $C^1$ chart, including approximate comparison maps. This does not exclude reductions using longer blocks or time-dependent coordinates.

For the added comparisons, the stated theorem passages of [18--22] and the relevant algorithm sections of [24] were checked in official or author texts. The cited definitions and theorems of [28] were checked in its version-2 author PDF. The parsimonious #SUBSET-SUM fact used in Section 10 is Theorem 4 of [25], checked in indexed author text with publisher metadata; a publisher PDF was not obtained. Reference [23] remains an abstract-level comparison. These access limits are part of the novelty scope, and do not replace any proof in this paper.

## 1.2. Model and counted objects

Let $N\ge1$, $a\in\mathbb R$, and, for every $i\in\{1,\ldots,N\}$, let $b_i\ne0$, $q_i>0$, $r_i>0$, and $0 < \gamma_i\le1$. The original model is

$$
x_{t+1}=a x_t+\sum_{i=1}^N b_i u_{i,t},\qquad
J_i=\mathbb E\sum_{t=0}^{\infty}\gamma_i^t(q_i x_t^2+r_i u_{i,t}^2).
\tag{1}
$$

Put $v_{i,t}=b_i u_{i,t}$ and divide player $i$'s cost by the positive number $r_i/b_i^2$. With

$$
\sigma_i=\frac{b_i^2q_i}{r_i}>0,\qquad c_i=\gamma_i^{-1}\ge1,
\tag{2}
$$

the normalized model is

$$
x_{t+1}=a x_t+\sum_i v_{i,t},\qquad
J_i=\mathbb E\sum_{t=0}^{\infty}\gamma_i^t(\sigma_i x_t^2+v_{i,t}^2).
\tag{3}
$$

A profile is a vector $k\in\mathbb R^N$ of stationary homogeneous linear controls $v_{i,t}=k_i x_t$. It is counted if its costs are finite and, for every initial state, no player can decrease its expected cost by a causal unilateral deviation while the other players keep their linear feedbacks. Deviations may depend on the observed history and may be randomized; controls are real-valued and adapted, and costs are interpreted in $[0,\infty]$. A deviation of infinite cost cannot improve a finite equilibrium cost. The proofs below also show that the same profiles are obtained if the initial definition only tests stationary linear deviations.

The requirement for every initial state is essential. Testing only the trajectory starting at $x_0=0$ would make every homogeneous profile indistinguishable at zero cost. We count different gain vectors, not different sign labels or polynomial zeros. We do not enumerate arbitrary nonlinear equilibrium profiles, affine tracking equilibria, vector-state games, zero state costs, or games with cross-control costs.

Write

$$
z=a+\sum_i k_i,\qquad r_*:=\sqrt{\min_i c_i}.
\tag{4}
$$

Finite cost for all nonzero initial states is equivalent to $|z| < r_*$. Asymptotic stability of the original state dynamics requires $|z| < 1$. The latter condition is stricter exactly when $r_*>1$, equivalently when all discounts are strictly below one. If any player has discount one, the two conditions coincide.

# 2. Exact reduction to coupled quadratics

**Proposition 2.1 (Nash verification and sign reduction).** If $a=0$, the unique counted profile is $k=0$. If $a>0$, counted profiles are in bijection with pairs $(z,g)$ satisfying

$$
0 < z < r_*,\qquad g_i>0,\qquad
g_i^2-\left(\frac{c_i}{z}-z\right)g_i+\sigma_i=0,
\qquad a=z+\sum_i g_i,
\tag{5}
$$

through $k_i=-g_i$. For $a < 0$, apply the positive-$|a|$ construction and reverse the signs of $z$ and all $k_i$.

*Proof.* For a finite-cost linear profile, player $i$'s value is $P_i x_0^2$, where

$$
P_i=\frac{\sigma_i+k_i^2}{1-\gamma_i z^2}>0.
\tag{6}
$$

The set $|z| < r_*$ is open in $k_i$. Differentiating the cost of a unilateral linear perturbation at an equilibrium gives

$$
k_i(1-\gamma_i z^2)+\gamma_i z(\sigma_i+k_i^2)=0,
\quad\text{hence}\quad k_i=-\gamma_i zP_i.
\tag{7}
$$

Thus $a=z(1+\sum_i\gamma_iP_i)$, so $z$ has the sign of $a$. If $a=0$, both $z$ and all $k_i$ vanish. If $a>0$, putting $g_i=-k_i$ in (7) gives (5). This proves necessity. There is no missing equilibrium with infinite cost: with opponents' linear feedbacks fixed, a player can choose a finite linear control that sets the next state to zero, obtaining finite cost.

For sufficiency, suppose a finite-cost profile satisfies (7). Fix player $i$ and put $d_i=a+\sum_{j\ne i}k_j=z-k_i$. Equations (6)--(7) give the pointwise identity

$$
\sigma_i x^2+v^2+\gamma_i P_i(d_i x+v)^2-P_i x^2
=(1+\gamma_iP_i)(v-k_i x)^2.
\tag{8}
$$

Apply this identity to a causal deviation, multiply by $\gamma_i^t$, take expectations, and sum through time $T$. If the deviation has finite cost, positivity of $\sigma_i$ implies $\gamma_i^t\mathbb E x_t^2\to0$. The terminal term therefore vanishes as $T\to\infty$, yielding

$$
J_i-P_i x_0^2
=\mathbb E\sum_{t=0}^{\infty}\gamma_i^t(1+\gamma_iP_i)
(v_{i,t}-k_i x_t)^2\ge0.
\tag{9}
$$

Equality holds for the proposed feedback. Infinite-cost deviations do not improve it. This also proves that the zero profile is an equilibrium when $a=0$. All equations are preserved by simultaneous sign reversal of $a,z,k$. $\square$

For $a>0$, define

$$
h_i(z)=\frac{c_i}{z}-z,\quad
\rho_i=\sqrt{c_i+\sigma_i}-\sqrt{\sigma_i},\quad
\rho=\min_i\rho_i < r_*.
\tag{10}
$$

The physical domain of (5) is exactly $0 < z\le\rho$, and the two possible gains there are

$$
g_i^{\pm}(z)=\frac{h_i(z)\pm\sqrt{h_i(z)^2-4\sigma_i}}2.
\tag{11}
$$

Indeed, on $0 < z < r_*$ every $h_i$ is positive and strictly decreasing. Its discriminant is nonnegative exactly when $z\le\rho_i$. Both roots are positive. Conversely, (11) and the aggregate equation give (5). When a discriminant is zero, its two signs denote the same gain and must be merged.


# 3. A polynomial spectral certificate

In this section $a>0$. Let $d=2^N$ and work on $V=(\mathbb C^2)^{\otimes N}$, with its standard basis indexed by subsets $S\subseteq[N]$. A hat means that a $2\times2$ matrix acts on the indicated tensor factor and as the identity on all other factors. Define

$$
\begin{aligned}
E&=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
J_i=\begin{pmatrix}0&-\sqrt{\sigma_i}\\\sqrt{\sigma_i}&0\end{pmatrix},\\
D&=\sum_i\widehat E_i,\qquad C=\sum_i c_i\widehat E_i,
\qquad A=\sum_i\widehat J_i.
\end{aligned}
\tag{12}
$$

Thus $D_{SS}=|S|$, $C_{SS}=c_S:=\sum_{i\in S}c_i$, and $A^*=-A$. The matrix $A$ only connects subsets differing by one element. For $s\in[0,1]$, set

$$
Q_s(z)=z^2(D-I)+z(aI-sA)-C,
\qquad p_s(z)=\det Q_s(z)/z.
\tag{13}
$$

We write $Q=Q_1$ and $p=p_1$. The quotient in (13) is a polynomial, as the next theorem proves.

**Theorem 3.1 (exact half-plane index).** For every $s\in[0,1]$, the zero of $\det Q_s$ at the origin is simple and

$$
p_s(0)=a\prod_{\varnothing\ne S\subseteq[N]}(-c_S),\qquad
\deg p_s=2d-N-1.
\tag{14}
$$

The leading coefficient of $p_s$ is

$$
-a^N\prod_{m=2}^N(m-1)^{\binom Nm},
\tag{15}
$$

where an empty product equals one. The polynomial has no zero on the imaginary axis, exactly $d$ zeros in the open right half-plane, and exactly $d-N-1$ in the open left half-plane, all counted with algebraic multiplicity.

*Proof.* At $z=0$, $Q_s(0)=-C$ has only the empty-set basis vector in its kernel. Its nonempty-set block is invertible. The empty-set diagonal entry is $az-z^2$ and its couplings are $O(z)$. The Schur complement therefore gives

$$
\det Q_s(z)=a\prod_{S\ne\varnothing}(-c_S)\,z+O(z^2).
\tag{16}
$$

The coefficient is nonzero and independent of $s$, proving the first claim.

For the degree, divide each of the $N$ singleton rows by $z$ and every other row by $z^2$. Order nonsingleton rows and columns first. As $z\to\infty$, the scaled matrix tends to a block triangular matrix. Its first diagonal block is $\operatorname{diag}(|S|-1)_{|S|\ne1}$ and its second is $aI_N$. The upper-right block is zero. The singleton compression of $A$ vanishes because one bit flip cannot take one singleton to another singleton. Hence

$$
\lim_{z\to\infty}\frac{\det Q_s(z)}{z^{2d-N}}
=a^N\prod_{|S|\ne1}(|S|-1),
\tag{17}
$$

which is (15) and is nonzero. This also verifies the degree exactly; no missing leading roots are hidden at infinity.

For $z=iy\ne0$, divide the polynomial by $z$:

$$
Q_s(iy)/(iy)=iy(D-I)+aI-sA-C/(iy).
\tag{18}
$$

All terms other than $aI$ are skew-Hermitian. For every nonzero $v\in V$,

$$
\operatorname{Re}\bigl(v^*Q_s(iy)v/(iy)\bigr)=a\|v\|^2>0,
\tag{19}
$$

so the matrix is invertible. In conjunction with (14), this excludes every imaginary-axis zero of $p_s$.

The coefficients depend continuously on $s$ on a compact interval. The fixed nonzero leading coefficient gives a uniform bound on root moduli, and the fixed nonzero constant term prevents roots from approaching zero. Choose a sufficiently large right-half-disk enclosing all right-half-plane roots. Its boundary contains no zero for any $s$. The argument principle, or continuity of the polynomial root multiset, makes the number of zeros in it constant. The same applies in the left half-plane.

At $s=0$ the matrix is diagonal. After removing the origin its determinant factors as

$$
p_0(z)=(a-z)\prod_{i=1}^N(az-c_i)
\prod_{|S|\ge2}\bigl((|S|-1)z^2+az-c_S\bigr).
\tag{20}
$$

The first factor has one positive root, each singleton factor has one positive root, and each remaining quadratic has one positive and one negative root. There are $1+N+(d-N-1)=d$ positive roots and $d-N-1$ negative roots, with multiplicities. Homotopy invariance proves the theorem. $\square$

The theorem counts complex roots in half-planes. It does not assert that all right-half-plane roots are real or physically admissible. The case $N=1$ is included: $p$ has degree two, both of its roots are in the right half-plane, and only one can represent an equilibrium.

## 3.1. Equilibrium correspondence and the multiplicity bridge

For $z\ne0$, define the local matrices

$$
M_i(z)=h_i(z)E+J_i.
\tag{21}
$$

Their characteristic polynomials are $g^2-h_i(z)g+\sigma_i$. For either root $g$ a nonzero eigenvector is

$$
v_i(g)=(-\sqrt{\sigma_i},g)^{\mathsf T}.
\tag{22}
$$

Moreover,

$$
Q(z)=z\left((a-z)I-\sum_i\widehat M_i(z)\right).
\tag{23}
$$

**Proposition 3.2 (physical roots and distinct profiles).** A real number $z\in(0,\rho]$ is a zero of $p$ if and only if some choices of the gains in (11) satisfy the aggregate equation in (5). At a fixed such $z$, the number of different equilibrium gain vectors is at most

$$
\dim\ker Q(z)\le\operatorname{ord}_z p.
\tag{24}
$$

*Proof.* For an equilibrium, the tensor product $\bigotimes_i v_i(g_i)$ is nonzero and, by (23), lies in $\ker Q(z)$. Conversely, each $M_i(z)$ is triangularizable over $\mathbb R$ because its two characteristic roots are real on the physical interval. Tensoring these changes of basis makes the Kronecker sum upper triangular. Its diagonal entries are all sums of local roots, repeated with their algebraic multiplicities. Singularity of (23) therefore forces $a-z=\sum_i g_i$ for some choices, which are positive and satisfy Proposition 2.1. Triangularizability does not require diagonalizability at a repeated root.

For the first inequality in (24), keep the two vectors (22) when the corresponding gains are different, and keep only one vector when they coincide. The kept vectors are linearly independent in each factor. Extend them to a basis; their tensor products form a linearly independent family in $V$. Different gain vectors give different members of this family, and all equilibrium members lie in the kernel. This proves the first inequality even if many profiles share the same closed-loop multiplier.

For the second inequality, use the following elementary analytic-matrix fact. If an analytic square matrix $B(w)$ has kernel dimension $\nu$ at $w=z$ and its determinant is not identically zero, then the order of its determinant at $z$ is at least $\nu$. Indeed, constant invertible row and column changes reduce $B(z)$ to a block matrix with its last $\nu$ rows zero. Every entry of each of these rows of the transformed $B(w)$ is divisible by $w-z$. Extracting these factors from the determinant proves the claim. Apply it to $B=Q$; division by the nonzero number $z$ does not change the local order. $\square$

No equality between the number of profiles and the determinant multiplicity is asserted. At a discriminant endpoint, a triple zero can encode only one profile; an exact example is given in Section 6.

## 3.2. A right-half-plane root that cannot be an equilibrium

**Lemma 3.3 (outer real root).** Define

$$
R_i=\sqrt{c_i+\sigma_i}+\sqrt{\sigma_i},\qquad R=\max_i R_i.
\tag{25}
$$

For every $a>0$, $p$ has a positive real zero in $[R,\infty)$. Since $R>\sqrt{\max_i c_i}\ge r_*>\rho$, this zero is nonphysical.

*Proof.* On $z\ge R$, all $h_i(z)$ are negative and all discriminants are nonnegative. Write their two negative roots as

$$
n_i(z)=\frac{h_i(z)+\sqrt{h_i(z)^2-4\sigma_i}}2,
\quad f_i(z)=\frac{h_i(z)-\sqrt{h_i(z)^2-4\sigma_i}}2.
\tag{26}
$$

As $z\to\infty$, rationalization gives $n_i(z)=O(z^{-1})$, and $f_i(z)=h_i(z)-n_i(z)=-z+O(z^{-1})$. Thus

$$
F_0(z):=z+\sum_i n_i(z)\longrightarrow\infty,
\quad
F_j(z):=z+f_j(z)+\sum_{i\ne j}n_i(z)\longrightarrow0.
\tag{27}
$$

Choose $j$ with $R_j=R$. At $R$ its two roots coincide, so $F_0(R)=F_j(R)$. For any fixed $a>0$, take finite $z_1,z_2\ge R$ large enough that $F_j(z_1) < a < F_0(z_2)$. Concatenate the continuous curve $F_j$ from $z_1$ to $R$ with $F_0$ from $R$ to $z_2$. The intermediate value theorem produces an aggregate equal to $a$. The local roots still satisfy their quadratics, even though they are negative. Equations (22)--(23) therefore give a zero of $p$. The limit of $F_j$ may approach zero from either side; no sign assumption about that approach is used. $\square$

# 4. Sharp global count, existence, and explicit attainment

For a subset $S\subseteq[N]$, let

$$
G_S(z)=z+\sum_{i\in S}g_i^+(z)+\sum_{i\notin S}g_i^-(z),
\qquad 0 < z\le\rho.
\tag{28}
$$

The label $S$ specifies the high-gain coordinates; it is unique in the strict interior and can lose uniqueness at an endpoint.

**Theorem 4.1 (global cardinality and uniqueness).** Let $\mathcal E(a,c,\sigma)$ denote the set of counted profiles in (3). Then, for all the parameters in Section 1,

$$
1\le |\mathcal E(a,c,\sigma)|\le2^N-1.
\tag{29}
$$

If $|a|\le r_*$, this set has exactly one element. These conclusions include repeated parameters, tangencies, and simultaneous discriminant collisions.

*Proof.* It suffices to take $a>0$, since Proposition 2.1 treats zero and negative $a$. The all-low branch $G_\varnothing(z)$ tends to zero as $z\downarrow0$. Choose $j$ with $\rho_j=\rho$. The branch $G_{\{j\}}$ tends to infinity as $z\downarrow0$ and joins $G_\varnothing$ at $\rho$. Their joined ranges cover every positive level, so at least one profile exists.

If any coordinate is a high root, including a coincident endpoint root, then

$$
a\ge z+g_i\ge\frac{z+c_i/z}{2}>\sqrt{c_i}\ge r_*.
\tag{30}
$$

The strict inequality uses $z\le\rho < r_*\le\sqrt{c_i}$. Hence $a\le r_*$ permits only strict low roots. Each low root increases strictly with $z$ on $(0,\rho)$: $h_i$ decreases and $(h-\sqrt{h^2-4\sigma_i})/2$ decreases strictly with $h$. Thus $G_\varnothing$ is strictly increasing, and existence implies uniqueness.

For the upper bound, Proposition 3.2 bounds the number of different profiles at each physical root by its algebraic multiplicity. There are finitely many such roots by Theorem 3.1. Their total multiplicity is at most $d$ by the right-half-plane index, and Lemma 3.3 consumes at least one of these $d$ zeros outside the physical interval. Therefore the number of profiles is at most $d-1=2^N-1$. $\square$

**Theorem 4.2 (explicit full-count and stability thresholds).** Put

$$
A_{\rm full}=\rho+\sum_i g_i^+(\rho),\qquad
b_*:=\min\{\rho,1\},\qquad
A_{\rm stable}=b_*+\sum_i g_i^+(b_*).
\tag{31}
$$

If $|a|>A_{\rm full}$, there are exactly $2^N-1$ profiles. If $|a|>A_{\rm stable}$, there are exactly $2^N-1$ profiles and all are asymptotically stable in the original dynamics. Both are sufficient conditions; necessity and the equality cases are not claimed.

*Proof.* For every nonempty $S$, $G_S(z)\to\infty$ as $z\downarrow0$, because each selected high root is asymptotic to $c_i/z$. At $z=\rho$, $G_S(\rho)\le A_{\rm full}$. If $a>A_{\rm full}$, each nonempty branch therefore has a root in $(0,\rho)$. Different subsets give different gain vectors: at an interior point every pair of local roots is distinct, and a gain vector determines its own closed-loop multiplier through $z=a-\sum_i g_i$. There are at least $2^N-1$ profiles, so Theorem 4.1 makes this number exact. It also follows, as a consequence of the global bound, that each nonempty branch has exactly one root in this parameter region and the all-low branch has none.

Replace $\rho$ by $b_*$ in the same argument to obtain $2^N-1$ profiles with $0 < z < b_*\le1$. The global bound excludes any additional, possibly unstable profile. Sign symmetry proves the statements for negative $a$. Strict inequalities in the hypotheses keep the constructed roots away from every merging or neutral endpoint. $\square$

**Theorem 4.3 (explicit small-cost sharpness).** Fix $c_i\ge1$ and $w_i>0$, let $\sigma_i=\varepsilon w_i$, and write $C_{\rm tot}=\sum_i c_i$, $c_{\min}=\min_i c_i$. Suppose

$$
\alpha:=|a|>a_*:=\frac{C_{\rm tot}-(N-1)c_{\min}}{\sqrt{c_{\min}}}.
\tag{32}
$$

Let $\zeta>0$ be the unique solution of $C_{\rm tot}/\zeta-(N-1)\zeta=\alpha$, explicitly

$$
\zeta=\begin{cases}
C_{\rm tot}/\alpha,&N=1,\\[1mm]
\displaystyle\frac{2C_{\rm tot}}{\alpha+\sqrt{\alpha^2+4(N-1)C_{\rm tot}}},&N\ge2.
\end{cases}
\tag{33}
$$

Define

$$
z_0=\frac{\zeta+r_*}{2},\qquad
\varepsilon_0=\min_i\frac{(c_i-z_0^2)^2}{4w_i z_0^2}>0.
\tag{34}
$$

For every $0 < \varepsilon < \varepsilon_0$, the game has exactly $2^N-1$ distinct profiles.

*Proof.* The function $C_{\rm tot}/z-(N-1)z$ is strictly decreasing, and its value at $r_*$ is $a_*$. Thus $0 < \zeta < z_0 < r_*$. The bound on $\varepsilon$ makes all discriminants strictly positive at $z_0$, so $z_0 < \rho$. Since $0 < g_i^+(z_0) < h_i(z_0)$,

$$
G_{[N]}(z_0) < \frac{C_{\rm tot}}{z_0}-(N-1)z_0 < \alpha.
\tag{35}
$$

Every nonempty branch is no larger than $G_{[N]}$ at $z_0$ and tends to infinity at zero. Consequently each has a root in $(0,z_0)$. Distinctness and the global bound give the result exactly as in Theorem 4.2. $\square$

For interpretation only, the zero-cost limit on a nonempty high-root subset $S$ has equation $c_S/z-(|S|-1)z=\alpha$. Its positive root is below $r_*$ precisely when $\alpha>[c_S-(|S|-1)c_{\min}]/r_*$. The maximum of these subset thresholds is (32), because adding an index increases the numerator by $c_i-c_{\min}\ge0$. The theorem itself keeps $\varepsilon$ strictly positive and does not extend the model to zero state costs.

# 5. Common-discount disk index and exact algebraic enumeration

**Proposition 5.1 (common-discount disk index).** Suppose $c_i=c$ for every player and $a>\sqrt c$. Then $p$ has exactly $2^N-1$ zeros in $|z| < \sqrt c$, with algebraic multiplicity, and no zero on $|z|=\sqrt c$.

*Proof.* Put $z=\sqrt c\,w$, $\alpha=a/\sqrt c$, and $A'=A/\sqrt c$. After division by $c$, the homotopy polynomial becomes

$$
\widetilde Q_s(w)=w^2(D-I)+w(\alpha I-sA')-D.
\tag{36}
$$

On $|w|=1$, the Hermitian part of $\widetilde Q_s(w)/w$ is $(\alpha-\operatorname{Re}w)I$, which is positive definite. Indeed, the two $D$ terms have zero Hermitian part there. Hence no root crosses the unit circle. At $s=0$, the empty-set factor $w(\alpha-w)$ contributes just the root zero to the open disk. Every singleton root $1/\alpha$ is inside. For $m=|S|\ge2$, the factor $(m-1)w^2+\alpha w-m$ is negative at zero, positive at one, and negative at minus one. It has exactly one root in $(0,1)$ and the other below minus one. The determinant therefore has $1+N+(d-N-1)=d$ roots in the disk. Remove its simple zero at the origin and rescale. $\square$

The strict assumption $a>\sqrt c$ is used in the boundary positivity. The uniqueness part of Theorem 4.1 covers $|a|\le\sqrt c$ without any unsupported extension of this disk argument to equality.

## 5.1. Rational coefficients without square roots

The square roots in (12) are convenient for the index proof, but are unnecessary in computation. Replace $J_i$ by

$$
J^{\rm rat}_i=\begin{pmatrix}0&-\sigma_i\\1&0\end{pmatrix}.
\tag{37}
$$

With $T_i=\operatorname{diag}(\sqrt{\sigma_i},1)$, the original local matrix is $T_i^{-1}J_i^{\rm rat}T_i$. The diagonal matrices $E,D,C$ commute with the resulting tensor scaling, so the rational polynomial $Q^{\rm rat}$ is similar to $Q$ and has the same determinant. Equivalently, the positive weight $W_i=\operatorname{diag}(1,\sigma_i)$ makes $W_iJ_i^{\rm rat}$ skew-symmetric. For rational $a,c_i,\sigma_i$, all coefficients of $p$ are rational.

**Proposition 5.2 (complete finite algebraic enumeration).** For rational input data satisfying Section 1, there is a terminating exact procedure that returns every counted gain vector and its original-dynamics stability status, including all degeneracies.

*Proof and procedure.* If $a=0$, return zero. Otherwise reduce to $a>0$ by sign reflection. Construct $p=\det Q^{\rm rat}/z$ over $\mathbb Q$ and isolate its distinct real roots, retaining their multiplicities. Use exact algebraic-number comparison to keep precisely $0 < z\le\rho$. At each retained root compute the real algebraic gains (11); merge equal local gains before forming products. Enumerate the finite Cartesian product of these sets and keep precisely the tuples satisfying $a=z+\sum_i g_i$, testing equality in the real algebraic numbers. Return $k=-g$ and test $z < 1$ for asymptotic stability; equality means neutral dynamics. Finally reflect signs if the original $a$ was negative.

Real algebraic numbers admit effective exact arithmetic, equality and order tests, as well as square roots of nonnegative elements. One may represent them by defining polynomials and rational isolating intervals, perform the operations in real algebraic number fields, and decide equality by exact symbolic reduction or polynomial gcd and sign determination. Interval refinement separates unequal values; it is not used alone to certify equality. These standard real-algebraic operations terminate. Proposition 3.2 ensures that every retained determinant root has at least one valid tuple, and Proposition 2.1 proves both soundness and completeness of the returned profiles. Duplicate local labels are removed, and a profile cannot recur at a different $z$ because it determines $z$. This proves the procedure without assuming square-free determinants, separated branches, or numerical tolerances. $\square$

The matrix has dimension $2^N$ and the polynomial has degree $2^{N+1}-N-1$. This is a completeness method for moderate player counts, not a polynomial-time complexity claim. A single numerical root search per sign branch does not implement Proposition 5.2.


# 6. Exact finite certificates and a nonmonotone example

The general results above are analytic. This section supplies finite, independently computable certificates to test their construction and their delicate counting conventions. The certificates use rational arithmetic, exact real-root isolation and outward rational square-root bounds. Floating-point coordinates are used only for the illustrations.

## 6.1. Two independent polynomial constructions

One construction evaluates the rational matrix determinant by integer Bareiss elimination and then interpolates it exactly. It uses the unstructured degree bound $2d$ for $\det Q$, so the cancellation to degree $2d-N$ is checked rather than assumed.

The second construction uses recursive norms, independently of a matrix determinant. Define

$$
\Delta_i(z)=(c_i-z^2)^2-4\sigma_i z^2,
\qquad B(z)=2az+(N-2)z^2-\sum_i c_i.
\tag{38}
$$

Starting with $H_0(y)=y$, recursively set

$$
H_i(y)=H_{i-1}(y+\sqrt{\Delta_i})\,
H_{i-1}(y-\sqrt{\Delta_i}).
\tag{39}
$$

The product is a polynomial in $y,z$: odd powers of the new radical cancel. By induction its roots in $y$ are all signed sums $\sum_{j\le i}s_j\sqrt{\Delta_j}$, with multiplicity. The determinant factorization of (23), or its polynomial continuation from values where the local matrices are diagonalizable, gives

$$
p(z)=\frac{H_N(B(z))}{2^{d}z}.
\tag{40}
$$

In detail, the eigenvalues of $zM_i(z)$ are $(c_i-z^2\pm\sqrt{\Delta_i})/2$. Each eigenvalue of $Q(z)$ is therefore $(B(z)-\sum_i s_i\sqrt{\Delta_i})/2$. Taking their product proves (40) on a nonempty open set; polynomial identity extends it to every parameter degeneracy. Alternatively, upper triangularization gives the same product without a diagonalizability assumption.

The two constructions agree coefficient by coefficient in nine rational instances with $1\le N\le4$. Each instance additionally checks (14)--(15), isolates the physical roots, and recovers different control vectors. The algebraic enumeration procedure is general; these nine instances are finite checks, not a substitute for Theorem 4.1.

| Instance | $N$ | Degree of $p$ | Distinct physical roots | Sum of their multiplicities | Different profiles |
|:--|--:|--:|--:|--:|--:|
| One player | 1 | 2 | 1 | 1 | 1 |
| Two-player endpoint | 2 | 5 | 1 | 3 | 1 |
| Same two-player costs, larger drift | 2 | 5 | 2 | 3 | 3 |
| Unequal discounts, two players | 2 | 5 | 3 | 3 | 3 |
| Unequal discounts, three players | 3 | 12 | 7 | 7 | 7 |
| Unequal discounts, four players, $a=6$ | 4 | 27 | 9 | 9 | 9 |
| Same four-player data, $a=12$ | 4 | 27 | 15 | 15 | 15 |
| Three-player folded branch, $a=43/20$ | 3 | 12 | 3 | 3 | 3 |
| Same data, $a=217/100$ | 3 | 12 | 1 | 1 | 1 |

The full input vectors, polynomial coefficients, rational isolation intervals, excluded branch signs and control enclosures are supplied in the accompanying certificate data. Positive gain enclosures refer to $g$; the actual feedback controls have $k=-g$. The supplied script verifies these nine finite instances; it is not an implementation of Proposition 5.2 for arbitrary rational inputs. For these instances every competing nonidentical radical expression is excluded by rational intervals, and any remaining expressions are identical by permutations of equal parameter pairs. A determinant zero ensures at least one vanishes, so all remaining identical expressions vanish. An unresolved nonidentical branch causes an explicit assertion failure, not acceptance based only on an interval containing zero.

## 6.2. One branch can carry three equilibria

The existence of a three-crossing branch follows from the fold analysis in [11]. The following gives a specified rational instance and an exact total-game three-to-one certificate. Take

$$
N=3,\qquad c=(1,1,1),\qquad
\sigma=\left(\frac8{25},\frac8{25},\frac{221}{675}\right).
\tag{41}
$$

Put $t=(1/z-z)/2$ and $z=\sqrt{t^2+1}-t$. The branch with low roots for players one and two and a high root for player three is

$$
F(t)=2t+\sqrt{t^2+1}-2\sqrt{t^2-8/25}
+\sqrt{t^2-221/675},\qquad t\ge\sqrt{221/675}.
\tag{42}
$$

There is an exact local-maximum witness:

$$
t_*=1/\sqrt3,\quad F'(t_*)=0,\quad
F(t_*)=\frac{56}{15\sqrt3},\quad t_*F''(t_*)=-174 < 0.
\tag{43}
$$

These identities follow by differentiating (42); at $t_*$ the ratios $t/\sqrt{t^2+1}$, $t/\sqrt{t^2-8/25}$ and $t/\sqrt{t^2-221/675}$ are $1/2$, $5$ and $15/2$, respectively. The following exact count does not rely on estimating a critical point.

The physical endpoint is

$$
\rho=\sqrt{896/675}-\sqrt{221/675},\qquad
L:=\frac{579936}{10^6} < \rho < \frac{579937}{10^6}=:U.
\tag{44}
$$

Integer square-root bounds certify these inequalities. For $a=43/20$ and $a=217/100$, respectively, the exact polynomial factors are

$$
\begin{aligned}
p_{43/20}(z)&=-\frac{C_{43}(z)^2S_{43}(z)}{13604889600000000},\\[1mm]
p_{217/100}(z)&=-\frac{C_{217}(z)^2S_{217}(z)}{5314410000000000000000},
\end{aligned}
\tag{45}
$$

where

$$
\begin{aligned}
C_{43}(z)&=23220z^3+42659z^2-69660z+21600,\\
C_{217}(z)&=585900z^3+1089803z^2-1757700z+540000,
\end{aligned}
\tag{46}
$$

$$
\begin{aligned}
S_{43}(z)={}&501552000z^6+378810000z^5-5130830520z^4\\
&-1129189033z^3+10376971560z^2\\
&-7307722800z+1504656000,
\end{aligned}
\tag{47}
$$

$$
\begin{aligned}
S_{217}(z)={}&316386000000z^6+243054810000z^5\\
&-3263935235400z^4-759571992409z^3\\
&+6627945706200z^2-4636610910000z\\
&+949158000000.
\end{aligned}
\tag{48}
$$

Let $V(x)$ be the number of sign variations in the ordinary Sturm sequence of the monic square-free part, omitting zero entries. Exact rational evaluation gives:

| Drift | Factor | $V(0)$ | $V(L)$ | $V(U)$ | Physical roots |
|:--|:--|--:|--:|--:|--:|
| $43/20$ | $C_{43}$ | 1 | 1 | 1 | 0 |
| $43/20$ | $S_{43}$ | 4 | 1 | 1 | 3 |
| $217/100$ | $C_{217}$ | 1 | 1 | 1 | 0 |
| $217/100$ | $S_{217}$ | 3 | 2 | 2 | 1 |

None of the interval endpoints is a polynomial zero. Equal variations at $L$ and $U$ exclude every zero in the interval containing $\rho$. Thus (45) has exactly three and one distinct physical zeros, respectively; all are simple. Proposition 3.2 supplies at least one profile per zero and bounds the number there by one. Consequently the total numbers of different profiles are exactly three and one.

For $a=43/20$, outward rational radical bounds give opposite signs of $F(t)-43/20$ on the three disjoint intervals

$$
\begin{aligned}
I_1&=(573551/10^6,573552/10^6),\\
I_2&=(589238/10^6,589239/10^6),\\
I_3&=(627513/10^6,627514/10^6).
\end{aligned}
\tag{49}
$$

The left/right sign pairs are $(-,+)$, $(+,-)$ and $(-,+)$. Existence follows on each interval; the total physical-root count of three proves uniqueness on each and excludes any additional equilibrium. Thus all three equilibria lie on the same sign branch. At $217/100$, exact branch exclusion leaves the same branch and a single profile. Increasing $a$ between these two rational values has reduced the equilibrium count from three to one. No universal monotonicity of the number of profiles in $a$ is asserted.

![Three crossings of one branch at a=43/20 and one crossing at a=217/100. The curves visualize exact certificates; the count is established by rational Sturm calculations.](figures/reentrant_branches.png)

## 6.3. A triple determinant zero representing one strategy

For $N=2$, $c=(1,1)$, $\sigma=(9/16,9/16)$, and $a=2$,

$$
p(z)=-\frac{(2z-1)^3(2z^2+z-16)}4.
\tag{50}
$$

Its only physical zero is $z=\rho=1/2$, with algebraic multiplicity three. Both gains nevertheless coincide at $g_i=3/4$, so the only profile is $k=(-3/4,-3/4)$. This verifies concretely why (24) is an inequality. A separate finite-cost versus stability check takes $c=(5/2,5/2)$, the same costs, and $a=5/2$: the same profile then has $z=1$ and finite discounted costs, but is neutral rather than asymptotically stable. Direct substitution in (5) verifies the profile; no complete symmetric classification is required for this check.

## 6.4. An unequal-discount attainment example

For

$$
a=12,\quad c=(2,46/25,16/9,93/50),\quad
\sigma=(1/4,9/16,1,25/16),
\tag{51}
$$

the physical endpoint is $\rho=3/5$. Exact rational root isolation gives 27 real simple roots: 11 negative roots, 15 in $(0,3/5)$, and one positive root beyond the physical interval. Exact branch recovery yields 15 different profiles, all strictly stable. The same parameter vectors at $a=6$ have nine profiles. The figure is a display of these computed roots, not an assertion that the roots are all real for general parameters.

![All 27 roots for the unequal-discount four-player example, with an enlarged physical interval. Every root is real in this particular certificate.](figures/heterogeneous_n4_spectrum.png)

# 7. Global best-response learning on the whole real gain space

The iteration index in this section is an offline gain-computation index, not the physical time of the controlled plant. The inverse-response integration is the established construction discussed in Section 1.1 [13,14]. We verify its model-specific regularity, coercivity and causal best-response meaning on the entire real gain space.

## 7.1. A globally defined inverse response

Use the normalized model (3), and write the actual controls as $v_i=-g_i x$. Here $g\in\mathbb R^N$ is arbitrary; its coordinates need not be positive, and its current stationary costs need not be finite. Let $c_i=1/\gamma_i\ge1$, $\sigma_i>0$, and $a\in\mathbb R$. Define, for every real $u$,

$$
\phi_i(u)=\frac{2c_i u}{u^2+\sigma_i+
 \sqrt{(u^2+\sigma_i)^2+4c_i u^2}},\qquad
\rho_i=\sqrt{c_i+\sigma_i}-\sqrt{\sigma_i}.
\tag{52}
$$

**Lemma 7.1 (global inverse-response bounds).** The function $\phi_i$ is odd and real analytic on $\mathbb R$, has the sign of its argument, and satisfies $\phi_i(0)=0$, $\phi_i'(0)=c_i/\sigma_i$, and $|\phi_i(u)|\le\rho_i < \sqrt{c_i}$. For $u\ne0$,

$$
\begin{aligned}
c_i&=\phi_i(u)^2+\phi_i(u)(u+\sigma_i/u),\\
\phi_i'(u)&=-\frac{\phi_i(u)(1-\sigma_i/u^2)}
 {2\phi_i(u)+u+\sigma_i/u},\\
-\frac12& < \phi_i'(u)\le\frac{c_i}{\sigma_i}\quad(u\in\mathbb R).
\end{aligned}
\tag{53}
$$

*Proof.* The radicand in (52) is everywhere strictly positive and the denominator is positive. The formula is therefore real analytic, including at zero, and odd. Its expansion at zero gives the stated derivative. For $u\ne0$, rationalization gives the first identity in (53); differentiation gives the second.

It suffices to examine $u>0$, because $\phi_i'$ is even. For $0 < u < \sqrt{\sigma_i}$, the derivative is positive, and the derivative formula gives $\phi_i'(u)\le\phi_i(u)/u$. Formula (52) gives $\phi_i(u)/u\le c_i/(u^2+\sigma_i)\le c_i/\sigma_i$. For $u>\sqrt{\sigma_i}$ the derivative is negative. Its magnitude is strictly below $1/2$, since $1-\sigma_i/u^2 < 1$ and the denominator exceeds $2\phi_i(u)>0$. At $u=\sqrt{\sigma_i}$ the derivative is zero. Hence the positive maximum occurs at this point; the implicit identity then gives the value $\rho_i$. This proves every assertion. $\square$

Set

$$
U_i(u)=\int_0^u\phi_i(t)\,dt,\qquad
V_a(g)=\frac12\left(\sum_i g_i-a\right)^2+\sum_i U_i(g_i).
\tag{54}
$$

**Lemma 7.2 (global coercivity).** Each $U_i$ is even, real analytic, nonnegative, and zero only at zero. The function $V_a$ is nonnegative, real analytic, and coercive on $\mathbb R^N$. In particular all its sublevels are compact. For $M_i=\max\{\sqrt{\sigma_i},\sqrt{c_i}\}$,

$$
\begin{aligned}
0\le U_i(u)&\le\frac{c_i}{2\sigma_i}u^2,\\
V_a(g)\le\overline V_a(g)&:=
 \frac12\left(\sum_i g_i-a\right)^2+
 \frac12\sum_i\frac{c_i}{\sigma_i}g_i^2,\\
|g_i|&\le M_i\exp\!\left(\frac{3V_a(g)}{c_i}\right).
\end{aligned}
\tag{55}
$$

*Proof.* Oddness and the sign of $\phi_i$ give evenness and nonnegativity of $U_i$. The bound $0\le\phi_i(t)\le c_i t/\sigma_i$ for $t\ge0$ proves the upper bound by integration.

For $t\ge M_i$, formula (52) implies $\phi_i(t)\le c_i/t\le t$, and $\sigma_i/t\le t$. The implicit identity in (53) therefore yields

$$
\phi_i(t)=\frac{c_i}{\phi_i(t)+t+\sigma_i/t}\ge\frac{c_i}{3t}.
$$

Consequently $U_i(u)\ge(c_i/3)\log(|u|/M_i)$ whenever $|u|\ge M_i$. Since $V_a\ge U_i$, this proves the coordinate bound in (55); the case $|u| < M_i$ follows directly. The coordinate bounds bound every sublevel, proving coercivity. Continuity makes these bounded sublevels closed, hence compact. Analyticity follows by integrating the local real-analytic expansions of $\phi_i$. $\square$

Define $\psi_i(u)=u+\phi_i(u)$. By (53), $\psi_i'(u)>1/2$. Since $\phi_i$ is bounded, $\psi_i$ is an increasing analytic bijection from $\mathbb R$ onto $\mathbb R$, with analytic inverse $\beta_i$. Explicitly,

$$
\beta_i(d)=
\begin{cases}
0,&d=0,\\[1mm]
\displaystyle\frac{d^2-c_i-\sigma_i+
\sqrt{(d^2-c_i-\sigma_i)^2+4d^2\sigma_i}}{2d},&d\ne0.
\end{cases}
\qquad \psi_i(\beta_i(d))=d.
\tag{56}
$$

The explicit formula follows from $d\beta_i(d)^2+(c_i+\sigma_i-d^2)\beta_i(d)-d\sigma_i=0$ and selection of the root having the sign of $d$. It is interpreted at zero by the analytic inverse, not by division by zero. For $d>0$, $0 < \beta_i(d) < d$; oddness gives the negative case. In particular $|\beta_i(d)|\le|d|$ for every $d$.

For a fixed profile, put $z=a-\sum_i g_i$ and $d_i=a-\sum_{j\ne i}g_j$. Direct differentiation gives

$$
\begin{aligned}
\partial_iV_a(g)&=\psi_i(g_i)-d_i=\phi_i(g_i)-z,\\
\nabla^2V_a(g)&=\operatorname{diag}(\phi_i'(g_i))+\mathbf1\mathbf1^{\mathsf T},
\qquad \partial_{ii}V_a(g)>\frac12.
\end{aligned}
\tag{57}
$$

Thus every coordinate restriction is globally $1/2$-strongly convex and has unique minimizer $g_i=\beta_i(d_i)$.

## 7.2. Exact causal best-response representation

**Proposition 7.3 (best responses on the entire real space).** Fix any opponents' real gains and any player $i$. The unique stationary gain minimizing player $i$'s extended-real cost for any fixed nonzero initial state is $b_i=\beta_i(d_i)$. The linear control $v_i=-b_i x$ is also optimal among all causal, possibly randomized deviations, for every initial state. Accordingly the coordinate minimizers of $V_a$ are exactly these best-response gains, even if the current profile has infinite costs.

*Proof.* Put $z_i^*=d_i-b_i=\phi_i(b_i)$. Then $|z_i^*|\le\rho_i < \sqrt{c_i}$, so the proposed response has finite cost, with value coefficient

$$
\begin{gathered}
P_i^*=\frac{\sigma_i+b_i^2}{1-(z_i^*)^2/c_i}>0,\\
\sigma_i x^2+v^2+\frac{P_i^*}{c_i}(d_i x+v)^2-P_i^*x^2
 =\left(1+\frac{P_i^*}{c_i}\right)(v+b_i x)^2.
\end{gathered}
\tag{58}
$$

Indeed (53) implies $b_i=P_i^*z_i^*/c_i$ when $b_i\ne0$, and this also holds when $b_i=0$. This relation and the definition of $P_i^*$ verify the identity by expansion. The case $d_i=0$ has $b_i=z_i^*=0$ and $P_i^*=\sigma_i$.

Apply (58) along any causal deviation, multiply by $c_i^{-t}$, take expectations, and sum to a finite time. If the deviation has finite expected cost, strict positivity of $\sigma_i$ implies $c_i^{-T}\mathbb E x_T^2\to0$. The terminal term vanishes, and the difference from $P_i^*x_0^2$ equals a nonnegative expected sum of the squares on the right of (58). Infinite-cost deviations cannot improve the proposed finite value. This proves causal optimality.

For any different stationary gain and any $x_0\ne0$, either its cost is infinite or the square at time zero is strictly positive. Hence the minimizing stationary gain is unique. By (57) the same gain uniquely minimizes the potential along that coordinate. At the isolated initial state $x_0=0$, every stationary homogeneous gain has zero cost; uniqueness refers to a nonzero initial state or to a policy required to be optimal for all initial states. The proof does not assert uniqueness of the values of a causal strategy on histories it never reaches. $\square$

The conclusion is an exact **best-response representation**. It is not an exact cardinal potential for the actual costs, and it does not preserve every unilateral improvement. A finite-cost counterexample is given below.

**Corollary 7.4 (critical points).** The critical points of $V_a$ are exactly the counted equilibrium profiles, in the variables $k=-g$. There are between one and $2^N-1$ such points. If $a=0$, the only critical point is zero.

*Proof.* At a critical point, (57) gives $\phi_i(g_i)=z$ for every player. If $z=0$, each $g_i=0$ and therefore $a=0$. Otherwise all $g_i$ have the sign of $z$, and $a=z+\sum_i g_i$ has the same sign. Moreover $|z|\le\min_i\rho_i < r_*$. After reflection when $a < 0$, (53) gives exactly the coupled positive quadratics of Proposition 2.1, and Proposition 7.3 verifies their Nash property against all causal deviations. Conversely every equilibrium satisfies these coordinate optimality conditions. The cardinality bound follows from Theorem 4.1. $\square$

## 7.3. Global offline learning and quantitative residuals

For any real profile define the exact-response map and its residual by

$$
\begin{aligned}
T_i(g)&=\beta_i\!\left(a-\sum_{j\ne i}g_j\right),
&r_i(g)&=g_i-T_i(g),\\
\partial_iV_a(g)&=\omega_i(g)r_i(g),
&\frac12 < \omega_i(g)&\le1+\frac{c_i}{\sigma_i},\\
K&=\max_i\max\{c_i/\sigma_i,1/2\},
&L&=N+K.
\end{aligned}
\tag{59}
$$

Here $\omega_i(g)$ can be taken as the integral of $\psi_i'$ along the segment from $T_i(g)$ to $g_i$. Consequently $\|r(g)\|\le2\|\nabla V_a(g)\|$ and $\nabla V_a(g)\mathbin{\cdot}r(g)\ge\|r(g)\|^2/2$. Equation (57) gives $\|\nabla^2V_a(g)\|\le L$ everywhere, so the gradient is globally $L$-Lipschitz. All norms in this section are Euclidean unless a subscript indicates otherwise.

We use one elementary convergence observation. If a sequence remains in a compact set, its successive differences tend to zero, and all its cluster points belong to a finite set, it converges to one point. To see this, surround the finite set by disjoint balls with positive distances between them. Eventually every sequence member is in their union; otherwise compactness gives another cluster point outside that union. Eventually the steps are shorter than the distances between different balls, so the sequence cannot change balls. Applying this argument with successively smaller radii proves the observation. Square summability alone would not supply this final step.

Fix any deterministic $g^0\in\mathbb R^N$, and write $V_0=V_a(g^0)$ and $\overline V_0=\overline V_a(g^0)$. Both are finite even if every player's current cost is infinite.

**Theorem 7.5 (bounded-gap sequential responses).** At iteration $n$, replace exactly one coordinate $i_n$ by $T_{i_n}(g^n)$, using the current opponents' gains. Suppose every block of $B$ consecutive activations contains every player, for a fixed finite integer $B$. The full sequence converges to one equilibrium. For every integer $T>B$,

$$
\begin{aligned}
V_a(g^n)-V_a(g^{n+1})&\ge\tfrac14\|g^{n+1}-g^n\|^2,\\
\sum_{n=0}^{\infty}\|g^{n+1}-g^n\|^2&\le4V_0,\\
\min_{B\le n < T}\|\nabla V_a(g^n)\|^2&\le\frac{4NL^2B^2V_0}{T-B},\\
\min_{B\le n < T}\|r(g^n)\|^2&\le\frac{16NL^2B^2V_0}{T-B}.
\end{aligned}
\tag{60}
$$

*Proof.* Coordinate strong convexity in (57), evaluated at its exact minimizer, proves the first inequality. Telescoping and $V_a\ge0$ prove square summability. All iterates remain in the compact initial sublevel.

For $n\ge B$, each coordinate $i$ has been updated at some $q\in\{n-B,\ldots,n-1\}$. Its partial derivative is zero at $g^{q+1}$. Lipschitz continuity therefore gives

$$
|\partial_iV_a(g^n)|^2
\le L^2B\sum_{\ell=n-B}^{n-1}\|g^{\ell+1}-g^\ell\|^2.
$$

The right side tends to zero. Thus every cluster point is critical. The finite-critical-set observation and Corollary 7.4 give full-sequence convergence. Summing the displayed estimate over players and $B\le n < T$ counts each squared step at most $B$ times. Equation (60) follows, using $\|r\|^2\le4\|\nabla V_a\|^2$ for its last bound. These are best-iterate bounds, not last-iterate distance estimates. The schedule may be chosen adaptively if it obeys the bounded-gap condition; delayed or stale responses are not included. $\square$

**Theorem 7.6 (history-dependent random responses).** Let $\mathcal F_n$ contain the history up to $g^n$. Conditional on this history, select one player with probabilities $p_i^n=\mathbb P(i_n=i\mid\mathcal F_n)\ge p_{\min}>0$ almost surely, and perform its exact current-profile response. The sequence converges almost surely to one equilibrium, and for every integer $T\ge1$,

$$
\mathbb E\sum_{n=0}^{\infty}\|r(g^n)\|^2\le\frac{4V_0}{p_{\min}},
\qquad
\min_{0\le n < T}\mathbb E\|r(g^n)\|^2
\le\frac{4V_0}{p_{\min}T}.
\tag{61}
$$

*Proof.* The coordinate decrease in (60) holds pathwise. Conditioning on $\mathcal F_n$ gives expected decrease at least $\sum_i p_i^n r_i(g^n)^2/4\ge p_{\min}\|r(g^n)\|^2/4$. Taking expectations and telescoping proves the finite-sum bound and the stated minimum of expectations. Monotone convergence, equivalently Tonelli's theorem for the nonnegative series, proves the infinite-sum bound. Thus the residual-square series is finite almost surely. On that probability-one event $r(g^n)\to0$, all steps tend to zero, and every cluster point in the compact initial sublevel is critical. The finite-critical-set observation completes the proof. No independence assumption is used. Necessarily $p_{\min}\le1/N$; the condition requires a uniform lower bound, not merely infinitely many activations on some sample paths. $\square$

**Theorem 7.7 (globally damped simultaneous responses).** Let $0 < \eta\le1/(2L)$ be fixed. The simultaneous iteration converges from every real initial gain vector to one equilibrium, with

$$
\begin{aligned}
g^{n+1}&=g^n-\eta r(g^n),\\
V_a(g^n)-V_a(g^{n+1})&\ge\frac\eta4\|r(g^n)\|^2,\\
\min_{0\le n < T}\|r(g^n)\|^2&\le\frac{4V_0}{\eta T}
 \le\frac{4\overline V_0}{\eta T}\quad(T\ge1).
\end{aligned}
\tag{62}
$$

In particular, choosing $\eta=1/(2L)$ gives the upper bound $8L\overline V_0/T$.

*Proof.* The descent lemma and (59) imply

$$
V_a(g-\eta r)\le V_a(g)-\frac\eta2\|r\|^2+
 \frac{L\eta^2}{2}\|r\|^2
\le V_a(g)-\frac\eta4\|r\|^2.
$$

The residual-square series is summable, all steps vanish, and all iterates remain in a compact sublevel. Every cluster point has $r=0$, equivalently is critical. Corollary 7.4 and the finite-critical-set observation give convergence to one equilibrium. Telescoping gives (62). One aggregate sum suffices to form every $d_i$, so an iteration uses $O(N)$ scalar arithmetic operations and square roots. This is an operation count, not a bit-complexity claim. $\square$

None of these results requires a finite-cost starting point, uniqueness of equilibrium, or nondegeneracy. All preserve the potential sublevel, although they need not preserve joint finite cost during their initial iterations. They concern gain computation with fixed model parameters. They do not justify applying these changing gains to the physical plant during the computation.

For a concrete failure of joint finite-cost invariance, take $N=2$, $a=0$, $c=(4,1)$, $\sigma=(1,1)$ and $g^0=(2,-2)$. Initially $z=0$, so both costs are finite. Player one's exact response is $(\sqrt{17}-1)/4$, giving a new multiplier $z=(9-\sqrt{17})/4$. Since $4 < \sqrt{17} < 5$, this lies in $(1,5/4)$. Player one's new cost is finite, but player two's is infinite. Thus joint admissibility can be lost even after an exact response from a jointly finite-cost profile. The global potential still decreases.

## 7.4. Finite-cost and unilateral-regret certificates

The residual has a direct, global admissibility interpretation. With $b_i=T_i(g)$ and $z_i^*=d_i-b_i$, we have $z=z_i^*-r_i(g)$ and $|z_i^*|\le\rho_i$. Hence

$$
\begin{gathered}
|z|\le\rho_i+|r_i(g)|\quad\text{for every }i,\qquad
\delta:=\min_i(\sqrt{c_i}-\rho_i)>0,\\
\|r(g)\|_\infty < \delta\ \Longrightarrow\ |z| < r_*.
\end{gathered}
\tag{63}
$$

In particular, every learning sequence in Theorems 7.5–7.7 eventually consists of finite-cost profiles; for the random scheme this statement holds almost surely. Finite discounted cost need not mean asymptotic stability of the original plant.

For a current profile with $|z| < \sqrt{c_i}$, write $\mathcal R_i(g;x_0)$ for its cost minus the infimum over all causal unilateral deviations. This exact unilateral regret is

$$
\begin{aligned}
\mathcal R_i(g;x_0)&=x_0^2\,\frac{1+P_i^*/c_i}{1-z^2/c_i}\,r_i(g)^2,\\
P_i^*&=\frac{\sigma_i+b_i^2}{1-(z_i^*)^2/c_i}.
\end{aligned}
\tag{64}
$$

Indeed substitute the current stationary input $v_i=-g_i x$ into (58), sum over its trajectory $x_t=z^t x_0$, and use the convergent geometric series. The infimum is attained at the best response from Proposition 7.3. When $|z|\ge\sqrt{c_i}$ and $x_0\ne0$, the current cost and regret are infinite, and formula (64) is not used. When $x_0=0$, the stationary current cost and the optimal cost are both zero for every gain vector, so regret is zero separately; no expression $0\times\infty$ is needed.

**Corollary 7.8 (explicit unit-state $\varepsilon$-Nash iteration bound).** Fix the initial vector and the damping in Theorem 7.7, and let $\varepsilon>0$. Define

$$
\begin{aligned}
G_i&=M_i\exp(3\overline V_0/c_i),
&D_i&=|a|+\sum_{j\ne i}G_j,\\
B_i&=\frac{\sigma_i+D_i^2}{1-\rho_i^2/c_i},
&e_i&=1-\left(\frac{\sqrt{c_i}+\rho_i}{2\sqrt{c_i}}\right)^2>0,\\
C&=\max_i\frac{1+B_i/c_i}{e_i},
&\theta&=\min\{\delta^2/4,\varepsilon/C\}>0,\\
T&=\max\!\left\{1,\left\lceil\frac{4\overline V_0}{\eta\theta}\right\rceil\right\}.
\end{aligned}
\tag{65}
$$

At least one of $g^0,\ldots,g^{T-1}$ has finite costs for every player and unilateral regret at most $\varepsilon$ for $x_0=1$. For every initial physical state its regret is at most $\varepsilon x_0^2$. The first iterate whose squared residual is at most $\theta$ is such a certificate.

*Proof.* All iterates belong to $V_a\le V_0\le\overline V_0$, so (55) gives $|g_i|\le G_i$. Therefore $|d_i|\le D_i$, $|b_i|\le D_i$, and $P_i^*\le B_i$. If $\|r(g)\|^2\le\delta^2/4$, then

$$
|z|\le\rho_i+\delta/2\le(\sqrt{c_i}+\rho_i)/2 < \sqrt{c_i}.
$$

The current cost denominator is at least $e_i$. Formula (64), at unit initial state, thus bounds every regret by $C\|r(g)\|^2$. The best-iterate bound in (62) and the definition of $T$ give an iterate with residual square at most $\theta$. If $\overline V_0=0$, its explicit definition forces $g^0=0$ and $a=0$; this is already an exact equilibrium, and the convention $T\ge1$ is harmless. $\square$

The constants in (65) depend on the initial potential sublevel and can be exponentially large. This is not a gain-independent regret bound or a polynomial bit-complexity result. Nor is it a uniform absolute $\varepsilon$ guarantee over unbounded initial physical states: the correct scaling is $\varepsilon x_0^2$.

This dependence is substantive. For $N=2$, $a=0$, $c_i=\sigma_i=1$, take $g=(M,-M)$ with $M>0$. The current multiplier is zero, so both costs are finite and the plant is stable. Each residual has magnitude $(M^2+2-\sqrt{M^4+4})/(2M)$, which tends to zero, while each unit-state regret is $(M^2+2-\sqrt{M^4+4})/2$, which tends to one. A small residual without a gain or sublevel bound therefore does not imply uniformly small actual regret.

**Proposition 7.9 (the representation is not an ordinal cost potential).** A unilateral improvement between two finite-cost profiles can increase $V_a$.

*Proof.* Take one player, $a=2$, $c=\sigma=1$, and compare gains $u=11/10$ and $w=5/2$. Their multipliers are $9/10$ and $-1/2$, so both costs are finite. Their unit-state costs are respectively $221/19$ and $29/3$, and $221/19>29/3$ because $663>551$. On $[11/10,5/2]$, the function $\phi$ decreases and

$$
\phi(5/2)=\frac{\sqrt{1241}-29}{20}>\frac14,
$$

since $1241>34^2$. The quadratic term of $V_a(w)-V_a(u)$ is $-7/25$, while its integral term exceeds $(7/5)(1/4)=7/20$. Hence $V_a(w)-V_a(u)>7/100>0$. This is a strict cost improvement with strict potential increase. The best-response identities and descent theorems remain valid. $\square$

## 7.5. An undamped synchronous divergence example

**Proposition 7.10 (global damping cannot be omitted).** Let $N=3$, $a=0$, and $c_i=\sigma_i=1$. The unique equilibrium is zero. Nevertheless, undamped simultaneous exact responses from any $g^0=\xi_0\mathbf1$ with $\xi_0>0$ diverge in magnitude. With $L=4$ and $\eta=1/8$, the damped iteration from the same vector instead stays positive and converges geometrically to zero.

*Proof.* Denote the common inverse response by $\phi$ and response by $\beta$. For every $\xi>0$, formula (52) gives $0 < \phi(\xi)\le\xi/(\xi^2+1) < \xi$. Hence $\psi(\xi) < 2\xi$, so $\beta(2\xi)>\xi$. Oddness of $\beta$ gives the undamped recurrence and the damped bounds

$$
\begin{aligned}
g^n&=(-1)^n\xi_n\mathbf1,
&\xi_{n+1}&=\beta(2\xi_n)>\xi_n,
&\xi_n&\longrightarrow\infty,\\
\xi_0=1&\ \Longrightarrow\ \xi_1=(1+\sqrt5)/2,\\
\xi^+&=\frac78\xi-\frac18\beta(2\xi),
&\frac58\xi& < \xi^+ < \frac34\xi\qquad(\eta=1/8).
\end{aligned}
\tag{66}
$$

If the increasing undamped magnitudes had a finite limit, continuity would give $\beta(2\xi)=\xi$ at a positive limit, equivalently $\phi(\xi)=\xi$, a contradiction. The damped lower bound uses $\beta(2\xi) < 2\xi$, and the upper bound uses $\beta(2\xi)>\xi$. Thus the damped sequence remains positive and contracts. If desired the undamped failure can start at a finite-cost, plant-stable profile by choosing $0 < \xi_0 < 1/3$; subsequent gains still diverge. This is an offline response-iteration counterexample, not a claim about an online plant trajectory. $\square$


# 8. Exact Morse portrait in an explicit maximal-count regime

Use the potential and response functions from Section 7, and the branch functions $G_S$ and threshold $A_{\rm full}$ from (28) and (31). The Morse index is the number of negative Hessian eigenvalues. We first take $a>A_{\rm full}$; sign reflection then treats negative $a$. No distinctness of equilibrium closed-loop multipliers is assumed.

## 8.1. Simple downward crossings, including coincident multipliers

**Proposition 8.1.** Suppose $a>A_{\rm full}$. For every nonempty $S\subseteq[N]$, $G_S(z)=a$ has exactly one solution $z_S\in(0,\rho)$. The all-low branch has no solution. Every one of these branch crossings is simple, and

$$
G_S'(z_S) < 0.
\tag{67}
$$

These assertions allow distinct subsets $S$ to have the same $z_S$.

*Proof.* For a nonempty $S$, at least one high gain is asymptotic to $c_i/z$, so $G_S(z)\to+\infty$ as $z\downarrow0$. At the other endpoint,

$$
G_S(\rho)\le A_{\rm full} < a.
$$

The intermediate value theorem therefore supplies an interior solution on each of the $d-1$ nonempty branches. All discriminants are strictly positive in $(0,\rho)$. Different subsets give different ordered gain vectors there, even when some players have identical parameters. Theorem 4.1 leaves exactly one solution on each such branch and none on the all-low branch. There is also no endpoint solution because $G_S(\rho) < a$ for every $S$.

Fix any equilibrium multiplier $z_0\in(0,\rho)$. The local square roots in (11) are analytic in a neighborhood of $z_0$. In the prior polynomial construction, each local matrix $M_i(z)$ has the two distinct eigenvalues $g_i^\pm(z)$, and their tensor eigenvectors form a basis. The identity $Q(z)=z((a-z)I-\sum_i\widehat M_i(z))$ therefore gives the exact product

$$
\det Q(z)=z^d\prod_{S\subseteq[N]}\bigl(a-G_S(z)\bigr),
\qquad
p(z)=z^{d-1}\prod_{S\subseteq[N]}\bigl(a-G_S(z)\bigr).
\tag{68}
$$

The signs in this product can equivalently be indexed by the eigenvalue choices of the local matrices; both choices occur in the product. Let $r(z_0)$ be the number of subsets whose equilibrium multiplier equals $z_0$. Since $z_0\ne0$, (68) implies

$$
\operatorname{ord}_{z_0}p
=\sum_{S:z_S=z_0}\operatorname{ord}_{z_0}(a-G_S)
\ge r(z_0).
\tag{69}
$$

Summing over distinct physical equilibrium multipliers gives at least $d-1$ right-half-plane multiplicities. An outer positive real root lies strictly outside this set and contributes at least one further multiplicity. The exact right-half-plane index is $d$. Thus equality must hold throughout:

$$
\sum_{z_0}\operatorname{ord}_{z_0}p=d-1,
\qquad
\operatorname{ord}_{z_S}(a-G_S)=1
\quad\text{for every nonempty }S.
\tag{70}
$$

This proves simplicity of every individual branch crossing. It does not assert that each zero of the single polynomial $p$ is simple: if several profiles share $z_0$, the polynomial multiplicity there equals the number of those profiles.

Finally, uniqueness of the crossing and the endpoint signs imply $G_S-a>0$ to its left and $G_S-a < 0$ to its right. The derivative at the crossing is nonzero by (70), so it is strictly negative. This conclusion is local to the equilibrium; it does not assert monotonicity of the whole branch. $\square$

## 8.2. The bordered inertia calculation

**Lemma 8.2.** Let $\Delta=\operatorname{diag}(\delta_1,\ldots,\delta_N)$, with every $\delta_i\ne0$, and suppose exactly $m$ of the $\delta_i$ are negative. If

$$
\theta=1+\mathbf1^\top\Delta^{-1}\mathbf1 < 0,
$$

then $H=\Delta+\mathbf1\mathbf1^\top$ has $N-m+1$ positive eigenvalues, $m-1$ negative eigenvalues, and no zero eigenvalue.

*Proof.* Use the real symmetric bordered matrix

$$
B=\begin{pmatrix}\Delta&\mathbf1\\\mathbf1^\top&-1\end{pmatrix}.
\tag{71}
$$

Two explicit invertible congruences are

$$
\begin{pmatrix}I&0\\-\mathbf1^\top\Delta^{-1}&1\end{pmatrix}
B
\begin{pmatrix}I&-\Delta^{-1}\mathbf1\\0&1\end{pmatrix}
=\begin{pmatrix}\Delta&0\\0&-\theta\end{pmatrix},
\tag{72}
$$

and

$$
\begin{pmatrix}I&\mathbf1\\0&1\end{pmatrix}
B
\begin{pmatrix}I&0\\\mathbf1^\top&1\end{pmatrix}
=\begin{pmatrix}H&0\\0&-1\end{pmatrix}.
\tag{73}
$$

Sylvester's law of inertia applied to (72), together with $-\theta>0$, gives $\operatorname{In}(B)=(N-m+1,m,0)$, with entries ordered as positive, negative and zero counts. Equation (73) removes one negative eigenvalue and no positive or zero eigenvalue. Therefore $\operatorname{In}(H)=(N-m+1,m-1,0)$. This proves the full inertia, not merely the sign of its determinant. $\square$

## 8.3. The exact Morse census

**Theorem 8.3.** Throughout $a>A_{\rm full}$, every critical point of $V_a$ is nondegenerate. The point indexed by a nonempty high-root subset $S$ has Morse index

$$
\operatorname{ind}(g^S)=|S|-1.
\tag{74}
$$

Consequently, for $j=0,\ldots,N-1$, the number of critical points of Morse index $j$ is

$$
\#\{g:\nabla V_a(g)=0,\ \operatorname{ind}(g)=j\}
=\binom{N}{j+1}.
\tag{75}
$$

There are exactly $N$ strict local minima. Every other critical point is a saddle; there is no local maximum. For negative $a$, the same conclusions hold whenever $|a|>A_{\rm full}$, after reflection of all gains.

*Proof.* Let $g^S$ have multiplier $z_S$, and set $\delta_i=\phi_i'(g_i^S)$. Strict discriminants imply

$$
g_i^S>\sqrt{\sigma_i}\quad(i\in S),
\qquad
0 < g_i^S < \sqrt{\sigma_i}\quad(i\notin S).
$$

By (53), precisely the $|S|$ coordinates in $S$ have negative $\delta_i$, and no $\delta_i$ is zero. Differentiating the local inverse identity $\phi_i(g_i^\pm(z))=z$ gives

$$
\frac{d}{dz}g_i^\pm(z_S)=\frac1{\delta_i},
\qquad
G_S'(z_S)=1+\sum_i\frac1{\delta_i} < 0.
\tag{76}
$$

The Hessian is the matrix in Lemma 8.2, so its inertia is

$$
\operatorname{In}(\nabla^2V_a(g^S))
=(N-|S|+1,\ |S|-1,\ 0).
\tag{77}
$$

This proves nondegeneracy and (74). There is exactly one profile per nonempty subset, hence the binomial counts. A positive-definite Hessian occurs exactly for the $N$ singleton subsets and gives a strict local minimum. For $|S|\ge2$, (77) has both signs, since $N-|S|+1\ge1$. Such a point is a saddle, never a maximum. Every local minimum or maximum of the smooth function must be a critical point, so no further local extrema are omitted. Finally, $U_i$ is even and $V_{-a}(-g)=V_a(g)$, which preserves Hessian inertia under reflection. $\square$

The assertion concerns the explicit full-count region. It does not provide a bound of $N$, $N+1$, or any other such expression on attractors for arbitrary parameters outside that region. Nor does it say that the $N$ local minima have equal potential values or are all global minima.

## 8.4. Local stability of damped simultaneous best response

Define

$$
T_i(g)=\beta_i\left(a-\sum_{j\ne i}g_j\right),
\qquad
F_\eta(g)=(1-\eta)g+\eta T(g),
$$
$$
K=\max\left\{\frac12,\max_i\frac{c_i}{\sigma_i}\right\},
\qquad L=N+K.
\tag{78}
$$

**Proposition 8.4.** Let $0 < \eta\le1/(2L)$ and $a>A_{\rm full}$. At the equilibrium indexed by $S$, the linearization of $F_\eta$ has exactly $|S|-1$ real multipliers greater than one and $N-|S|+1$ multipliers in $(0,1)$. In particular, exactly the $N$ singleton-subset equilibria are locally asymptotically stable. All other equilibrium fixed points are unstable. The reflected classification holds for negative $a$ with $|a|>A_{\rm full}$, because oddness of the responses gives $F_{\eta,-a}(-g)=-F_{\eta,a}(g)$.

*Proof.* At a critical point $g^S$, let

$$
\mathsf D=\operatorname{diag}(1+\delta_i),
\qquad H=\nabla^2V_a(g^S).
\tag{79}
$$

Here $\mathsf D$ is an $N\times N$ matrix, distinct from the subset-cardinality matrix in the polynomial $Q$. By (53), $\mathsf D$ is positive definite and its smallest diagonal entry is greater than $1/2$. The inverse-function derivative of $\beta_i$ is $1/(1+\delta_i)$. Since $T_i$ does not depend on its own coordinate, direct differentiation gives

$$
DF_\eta(g^S)=I-\eta\mathsf D^{-1}H.
\tag{80}
$$

It is similar to the real symmetric matrix

$$
\mathsf D^{1/2}DF_\eta(g^S)\mathsf D^{-1/2}
=I-\eta\mathsf D^{-1/2}H\mathsf D^{-1/2}.
\tag{81}
$$

Let $B_H=\mathsf D^{-1/2}H\mathsf D^{-1/2}$. Congruence preserves the inertia of $H$, so $B_H$ has $|S|-1$ negative eigenvalues and $N-|S|+1$ positive eigenvalues, with none zero. Moreover, (53) gives $\|H\|_2\le N+K=L$, and hence

$$
\|B_H\|_2\le\frac{L}{\min_i(1+\delta_i)} < 2L.
\tag{82}
$$

Each linearization multiplier is $1-\eta\mu$, where $\mu$ is an eigenvalue of $B_H$. Positive $\mu$ therefore give multipliers strictly between zero and one; negative $\mu$ give multipliers strictly greater than one. The counts follow from Theorem 8.3. In particular, the fixed points are hyperbolic in this parameter and damping regime.

For completeness, local stability and instability can be obtained directly without a global avoidance theorem. After a fixed linear change of coordinates, the derivative is real diagonal. When all its entries lie in $(0,1)$, continuity of the derivative makes the map a contraction on a sufficiently small ball in the corresponding norm, proving local asymptotic stability.

If an expanding block is present, split the transformed coordinates as $(u,v)$, into contracting and expanding eigenspaces. Let the largest contracting multiplier be $\lambda_s < 1$, and the smallest expanding multiplier be $\lambda_u>1$. The nonlinear remainder satisfies $\|R(u,v)\|\le\varepsilon\|(u,v)\|$ on a sufficiently small fixed ball. Choose $\varepsilon>0$ so that

$$
\lambda_u-\sqrt2\varepsilon>1,
\qquad
\lambda_s+\sqrt2\varepsilon < \lambda_u-\sqrt2\varepsilon.
$$

On the cone $\|u\|\le\|v\|$, the next expanding component has norm at least $(\lambda_u-\sqrt2\varepsilon)\|v\|$, while the contracting component has norm at most $(\lambda_s+\sqrt2\varepsilon)\|v\|$. Thus the cone is invariant while the orbit remains in that ball, and the expanding component grows by a factor greater than one. Arbitrarily small nonzero initial points on the expanding subspace must therefore leave the fixed ball. This proves instability of the damped simultaneous map. Almost-everywhere avoidance for prescribed fair exact coordinate updates is proved separately in Section 12. $\square$


## 8.5. Exact finite inertia and divergence checks

For the four-player data (51), the endpoints are $(1,4/5,2/3,3/5)$. Since $g_i^+(\rho) < c_i/\rho-\rho$, the sum $\sum_i c_i=673/90$ gives

$$
A_{\rm full} < \frac{\sum_i c_i}{\rho}-3\rho
=\frac{2879}{270} < 12.
$$

Thus the example belongs to the stated Morse regime. The accompanying exact certificate rechecks the fifteen disjoint physical-root intervals by rational Sturm counts, excludes all competing radical branches, and certifies every local derivative sign and every strict inequality $G'_S(z_S) < 0$. A separate outward-rational-interval symmetric LDL calculation directly verifies each Hessian inertia. The resulting counts are

| Morse index | 0 | 1 | 2 | 3 |
|:--|--:|--:|--:|--:|
| Different equilibria | 4 | 6 | 4 | 1 |

These include exactly four strict local minima. The same certificate checks the response polynomial $f_\xi(b)=2\xi b^2+(2-4\xi^2)b-2\xi$, the signs $f_\xi(\xi)=-2\xi^3 < 0 < f_\xi(2\xi)=2\xi$, and the golden-ratio first step used in Proposition 7.10. No floating-point sign or eigenvalue decision is used. These finite checks supplement the general proofs.

# 9. Certified polynomial-bit approximation

## 9.1. A scalar search curve that does not enumerate branches

For rational parameters $a>0$, $c_i\ge1$, and $\sigma_i>0$, retain
$$
\rho_i=\sqrt{c_i+\sigma_i}-\sqrt{\sigma_i},\quad
\rho=\min_i\rho_i,\quad
\phi_i(u)=\frac{2c_i u}{u^2+\sigma_i+
\sqrt{(u^2+\sigma_i)^2+4c_i u^2}}.
$$
Select an index $j$ with $\rho_j=\rho$; among ties choose one with the smallest $\sigma_j$. The latter convention will be needed in Section 11. For $0\le z\le\rho$, let
$$
\ell_i(z)=
\frac{2\sigma_i z}{c_i-z^2+
\sqrt{(c_i-z^2)^2-4\sigma_i z^2}}.                 \tag{C1}
$$
The denominator is positive throughout this interval, and $\ell_i(0)=0$.
For $z>0$, this is exactly the low root $g_i^-(z)$.
For $0\le u\le a$, set
$$
z(u)=\phi_j(u),\qquad
v_j(u)=u,\qquad v_i(u)=\ell_i(z(u))\ (i\ne j),
\qquad F(u)=z(u)+\sum_i v_i(u).                 \tag{C2}
$$

**Proposition C1.** The function $F$ is continuous on $[0,a]$,
$$
F(0)=0< a< F(a),
$$
and every solution $F(u)=a$ yields a feedback Nash equilibrium $g=v(u)$. This is true at ties among the $\rho_i$, at local root collisions, and at degenerate equilibria.

*Proof.* Lemma 7.1 gives $0\le\phi_j(u)\le\rho_j=\rho$, with strict positivity for $u>0$. Formula (C1) is continuous on the full closed domain. Thus $F(0)=0$, while $F(a)=a+\phi_j(a)+\sum_{i\ne j}\ell_i(\phi_j(a))>a$. The intermediate value theorem gives a root. At a root $u>0$, put $z=\phi_j(u)>0$. The inverse-response identity gives
$$
c_j=z^2+z(u+\sigma_j/u),
$$
and every other component is a positive root of
$$
v_i^2-(c_i/z-z)v_i+\sigma_i=0.
$$
Together with $a=z+\sum_i v_i$, these are precisely the Nash verification equations. Also $z\le\rho<\sqrt{\min_i c_i}$, so every cost is finite. At a repeated local root the same gain is used once; distinct sign labels are not counted as distinct strategies. $\square$

The joined low/one-high existence curve is already present in the existence proof above and, for common discounts, in Nortmann--Sassano--Mylvaganam [1, proof of Theorem 2(ii)]. Reparameterizing that curve is not claimed as the new contribution. The claim below is its certified binary complexity, including near-collisions and cancellation in sums of radicals. Neither monotonicity of $F$ nor a lower bound on its root derivative is assumed.

## 9.2. An explicit modulus of continuity

Write
$$
R=1+\max_i c_i,\qquad
m_i=\frac{c_i\min\{1,\sigma_i\}}{c_i+\sigma_i}>0,\qquad
K_j=\max\{1/2,c_j/\sigma_j\}.
$$
These are rational numbers with encoding length polynomial in the input length. On $0\le z\le\rho_i$,
$$
c_i-z^2\ge c_i-\rho_i^2=2\sqrt{\sigma_i}\rho_i\ge m_i.                 \tag{C3}
$$
Indeed
$\rho_i=c_i/(\sqrt{c_i+\sigma_i}+\sqrt{\sigma_i})
\ge c_i/[2(c_i+\sigma_i)]$, since $c_i+\sigma_i\ge1$;
and $\sqrt{\sigma_i}\ge\min\{1,\sigma_i\}$.

Put
$$
D_i(z)=(c_i-z^2)^2-4\sigma_i z^2,\qquad
L_i=4R(c_i+R^2+2\sigma_i),
$$
$$
A_i=\frac{2\sigma_i}{m_i}+\frac{4\sigma_i R^2}{m_i^2},
\qquad
B_i=\frac{2\sigma_i R(1+L_i)}{m_i^2}.
$$
For $z,w\in[0,\rho]$, the polynomial derivative bound gives
$\lvert D_i(z)-D_i(w)\rvert\le L_i|z-w|$.
Using (C3), the quotient rule for differences, and
$\lvert\sqrt{s}-\sqrt{t}\rvert\le\sqrt{|s-t|}$ for $s,t\ge0$, one obtains
$$
|\ell_i(z)-\ell_i(w)|\le A_i|z-w|+B_i\sqrt{|z-w|}.                 \tag{C4}
$$
Here $\sqrt{L_i}\le1+L_i$ was used to keep the displayed constant rational.
The inverse-response derivative bound gives
$|z(u)-z(v)|\le K_j|u-v|$.
Consequently
$$
|F(u)-F(v)|\le A|u-v|+B\sqrt{|u-v|},                 \tag{C5}
$$
where
$$
A=1+K_j+K_j\sum_{i\ne j}A_i,\qquad
B=(1+K_j)\sum_{i\ne j}B_i.
$$
All constants are obtained by polynomially many rational arithmetic operations and have polynomial binary encoding length. They need not have polynomial numerical magnitude.

## 9.3. Approximate curve points give actual causal-regret certificates

Let
$$
K=\max_i\max\{1/2,c_i/\sigma_i\},\qquad L=N+K,
$$
$$
\underline\delta=\min_i\frac{m_i}{2c_i},\qquad
C_*=\max_i
\frac{4c_i^2}{m_i}
\left(1+\frac{\sigma_i+(a+2)^2}{m_i}\right).                 \tag{C6}
$$
**Lemma C3 (finite-cost causal-regret certificate).** Given a rational $0<\varepsilon<1$, choose
$$
\tau=\min\left\{\frac14,\frac{\underline\delta}{8},
\frac{\varepsilon}{16(1+C_*)}\right\},
\qquad \nu=\frac{\tau}{2L}.                 \tag{C7}
$$
Suppose $u\in[0,a]$, $|F(u)-a|\le\tau$, and rational nonnegative gains $g_i$ satisfy
$$
|g_i-v_i(u)|\le\nu.
$$
The component $g_j=u$ may be kept exactly. Then all the stationary costs at $g$ are finite and, for every player and every physical initial state,
$$
J_i(g;x_0)-\inf_{\text{causal unilateral deviations}}J_i(\,\cdot\,;x_0)
\le\varepsilon x_0^2.                 \tag{C8}
$$

*Proof.* Write $e=F(u)-a$ and $z=\phi_j(u)$. At the exact curve point $v=v(u)$, all the identities $\phi_i(v_i)=z$ hold, including at $u=0$. Its actual closed loop is $a-\sum_i v_i=z-e$. Hence every component of $\nabla V_a(v)$ equals $e$.
The coordinate derivative bounds and $\|g-v\|_\infty\le\nu$ give
$$
|\partial_iV_a(g)|\le\tau+(N+K)\nu\le2\tau.
$$
Since $\partial_iV_a(g)=\omega_i(g)r_i(g)$, with $\omega_i>1/2$, it follows that
$$
|r_i(g)|\le4\tau.                 \tag{C9}
$$
Moreover $\sum_i v_i=F(u)-z\le a+\tau$. Nonnegative rounding and $N\nu\le\tau/2$ therefore give
$\sum_i g_i\le a+3\tau/2$.
For the opponents' drift $d_i=a-\sum_{h\ne i}g_h$, this implies
$$
-2\le d_i\le a,\qquad |\beta_i(d_i)|\le|d_i|\le a+2.
$$
The optimal response value thus satisfies
$$
P_i^*/c_i
=\frac{\sigma_i+\beta_i(d_i)^2}{c_i-(z_i^*)^2}
\le\frac{\sigma_i+(a+2)^2}{m_i},
$$
because $|z_i^*|\le\rho_i$.
The actual stability margin obeys
$$
\sqrt{c_i}-\rho_i
=\frac{c_i-\rho_i^2}{\sqrt{c_i}+\rho_i}
\ge\frac{m_i}{2c_i}\ge\underline\delta.
$$
Using (C7)--(C9), the current closed loop $z_g$ satisfies
$$
|z_g|\le\rho_i+4\tau
\le\frac{\sqrt{c_i}+\rho_i}{2}<\sqrt{c_i}.
$$
Its cost denominator is bounded below by
$$
1-z_g^2/c_i\ge
\frac{\sqrt{c_i}-\rho_i}{2\sqrt{c_i}}
\ge\frac{m_i}{4c_i^2}.
$$
The exact Bellman regret identity (64) now gives, for $x_0=1$,
$$
\mathcal R_i(g;1)\le C_*r_i(g)^2\le16C_*\tau^2\le\varepsilon.
$$
The last inequality follows from $\tau\le1$ and
$16(1+C_*)\tau\le\varepsilon$.
For general $x_0$, the cost and regret multiply by $x_0^2$; for $x_0=0$, both costs are zero separately. $\square$

## 9.4. Polynomial binary complexity

**Theorem C2.** For rational input data of the original positive-cost scalar game and an integer precision parameter $p\ge1$, set $\varepsilon=2^{-p}$. A deterministic algorithm outputs rational stationary gains with the finite-cost causal-regret guarantee (C8). Its bit-operation count and output encoding length are polynomial in the total binary encoding length of the game and $p$. For an arbitrary rational tolerance the same statement holds with its full input encoding length included. The guarantee does not require nondegenerate equilibria, a spectral gap, a root-separation bound, or enumeration of sign patterns.

*Proof.* Reflection handles $a<0$, and $a=0$ is solved by $g=0$. All subsequent constants refer to $a>0$.

**Minimum endpoint.** Each $\rho_i^2=c_i+2\sigma_i-2\sqrt{\sigma_i(c_i+\sigma_i)}$ has algebraic degree at most two. Comparing two such numbers has fixed algebraic degree at most four. Rational squaring with sign checks, or fixed-degree real-root isolation, compares them exactly in polynomial binary time, including equality. This step has no sum-of-many-square-roots comparison.

**Search.** Maintain rational endpoints $l< r$ satisfying $F(l)< a< F(r)$, initially $l=0,r=a$. At $u=(l+r)/2$, compute a rational enclosure of $F(u)$ of width at most $\tau/2$. If the enclosure contains $a$, then $|F(u)-a|\le\tau/2$ and stop. If it lies strictly below $a$, replace $l$ by $u$; if it lies strictly above, replace $r$ by $u$. In every continuing step the strict sign bracket, and thus an exact root in the interval, is retained.

Stop also when
$$
r-l\le h_*:=\min\left\{1,
\left(\frac{\tau}{4(A+B+1)}\right)^2\right\}.
$$
At this point take its midpoint. An exact root remains inside the bracket, and (C5) gives
$$
|F(u)-a|\le A h_*+B\sqrt{h_*}\le\tau/4.
$$
Thus the number of iterations is at most
$$
1+\left\lceil\log_2^+(a/h_*)\right\rceil,
$$
which is polynomial in the input encoding length and $\log(1/\varepsilon)$. A nonmonotone branch or a root of high multiplicity does not change this argument.

**Certified evaluation.** The formulas for $\phi_j$ and $\ell_i$ use a constant number of rational operations and square roots per player, with nesting depth bounded independently of $N$. All denominator lower bounds are explicit positive rationals of polynomial encoding length: the denominator of $\phi_j(u)$ is at least $2\sigma_j$, and that of (C1) is at least $m_i$. Radicands in (C1) are known to be nonnegative at the exact argument by $z(u)\le\rho$; interval enclosures may therefore be intersected with $[0,\infty)$ before taking a square root. The square-root modulus $\sqrt{|s-t|}$ and (C4) show that polynomially many guard bits suffice even at a zero radicand. Each level can at worst double the required precision exponent, and the nesting depth is constant.

For completeness, if a nonnegative rational $q=s/t$ is to be square-rooted, the integer
$$
k=\left\lfloor\sqrt{\left\lfloor s\,2^{2p}/t\right\rfloor}\right\rfloor
$$
gives the enclosure $[k2^{-p},(k+1)2^{-p}]$. Integer division and integer square root take time polynomial in their bit lengths. Interval addition, multiplication and division with the stated denominator bounds therefore enclose each expression in polynomial time. Summation needs only an additional $O(\log N)$ precision allowance. If a radical sum cannot be sign-resolved at the chosen tolerance, the algorithm stops with the already sufficient residual certificate; it never invokes an exact radical-sum sign oracle.

Finally evaluate each $v_i(u)$ to error at most $\nu$, round to a nonnegative rational, and apply Lemma C3. All constants in (C7) have polynomial encoding length, so the output precision is polynomial as well. Converting normalized regret to the original player's cost units merely replaces $\varepsilon$ by a rational tolerance scaled by the input factors $r_i/b_i^2$; this adds only polynomial encoding length. $\square$

The theorem is a bit-complexity statement about approximate gains and actual unilateral regret. It is not an exact algebraic-output algorithm, an algorithm for all equilibria, a claim about the best equilibrium under an added performance constraint, or a guarantee of global-potential minimization. It uses known model parameters and does not authorize online physical application of intermediate trial points.


# 10. Prescribing a stable closed-loop multiplier: counting and robust selection complexity

Computing one equilibrium and selecting an equilibrium with a specified closed-loop performance impose different requirements. We make this distinction precise within the scalar model itself. All reductions in this section use undiscounted games with state-cost coefficients bounded between two positive numerical constants. The prescribed multiplier is the fixed physically stable number $1/2$. The approximation tolerance is measured by each player's benefit from an arbitrary causal unilateral deviation at initial state $x_0=1$, in the normalization of (3).

We use the standard decision problem SUBSET-SUM and its counting version. The parsimonious counting reduction establishing the latter's $\#\mathsf P$-completeness is recalled in [25, Theorem 4]. The contribution here is their embedding in feedback Nash selection, together with quantitative robustness to a multiplier interval and unilateral-regret tolerance.

## 10.1. A parsimonious reduction at a fixed stable multiplier

Let $w_1,\ldots,w_N$ be positive integers encoded in binary, put $M=\sum_iw_i$, and let $B$ be an integer with $0\le B\le M$. Define the game by

$$
t_i=\frac{w_i}{M},\qquad c_i=1,\qquad
\sigma_i=\frac{9/4-t_i^2}{4},\qquad
a=\frac{3N}{4}+\frac BM,\qquad z_0=\frac12.
\tag{H1}
$$

These rational data have binary encoding length polynomial in that of the SUBSET-SUM instance. They satisfy

$$
\frac5{16}\le\sigma_i<\frac9{16},\qquad a>0,\qquad\gamma_i=1.
$$

At $z=z_0$, the equilibrium quadratic in (5) becomes

$$
g_i^2-\frac32g_i+\sigma_i=0,\qquad
g_i=\frac34\pm\frac{w_i}{2M}.
\tag{H2}
$$

Both roots are positive and distinct. If the plus root is selected exactly on $S\subseteq[N]$, the aggregate discrepancy is

$$
z_0+\sum_i g_i-a
=\frac{\sum_{i\in S}w_i-B}{M}.
\tag{H3}
$$

**Theorem H1 (prescribed-multiplier existence and counting).** The subsets $S\subseteq[N]$ satisfying $\sum_{i\in S}w_i=B$ are in bijection with the feedback Nash equilibria of (H1) having closed-loop multiplier exactly $1/2$. Every such equilibrium is physically asymptotically stable. The bijection is between indexed subsets and distinct gain vectors, including when some weights coincide.

On this explicitly specified rational game family, deciding whether such an equilibrium exists is $\mathsf{NP}$-complete, and counting such equilibria is $\#\mathsf P$-complete. The decision hardness is weak; no strong hardness assertion is made.

*Proof.* Formula (H2) follows from the quadratic formula. The sum of the gains selected by $S$ is

$$
\sum_i g_i
=\frac{3N}{4}-\frac12+\frac{\sum_{i\in S}w_i}{M},
$$

which proves (H3). Thus the aggregate equation holds exactly when $S$ solves the SUBSET-SUM instance. Proposition 2.1 then verifies Nash optimality against all causal unilateral deviations. Conversely, every equilibrium with this multiplier has one of the two gains in (H2) in each coordinate, and its aggregate equation yields a subset solving the instance. Because $w_i>0$, changing the membership of any index changes its coordinate gain. Hence the correspondence is one-to-one. Finally, $|z_0|=1/2<1$ proves physical asymptotic stability.

For the complexity statements, a subset of indices is a polynomial certificate, and all the gains in (H2) and their aggregate equality can be checked by exact rational arithmetic. The correspondence is parsimonious, so the decision and counting hardness statements follow from SUBSET-SUM and $\#$SUBSET-SUM.

Membership can also be stated directly for a recognizable restricted language of rational game inputs, without supplying the original integers as auxiliary data. Require $c_i=1$, require the positive square roots

$$
t_i=\sqrt{9/4-4\sigma_i}
$$

to be rational with $\sum_i t_i=1$, and require $3N/4\le a\le3N/4+1$. These conditions are decidable in polynomial time: rational square roots are checked by perfect-square tests on the reduced numerator and denominator. A subset certificate is then checked by

$$
\sum_{i\in S}t_i=a-\frac{3N}{4}.
$$

Inputs outside this restricted family are rejected, or assigned count zero for the counting problem. The resulting decision language is in $\mathsf{NP}$, and the counting function is in $\#\mathsf P$. No membership assertion is made for arbitrary algebraic equilibrium data. Since (H1) is a polynomial reduction into this recognizable family, the stated completeness claims follow. $\square$

The special choice $B=M/2$, when $M$ is even, recovers a PARTITION reduction with $a=1/2+3N/4$. The SUBSET-SUM form has the advantage that it preserves the number of solutions exactly, without identifying complementary subsets.

## 10.2. A nonzero stable interval and an explicit root gap

For the instance (H1), set

$$
\delta=\frac1{100NM^2},\qquad
I=\left[\frac12-\delta,\frac12+\delta\right].
\tag{H4}
$$

Since $N,M\ge1$, the interval $I$ is contained in $[49/100,51/100]$. Write

$$
h(z)=\frac1z-z,\qquad D_i(z)=h(z)^2-4\sigma_i.
$$

On the larger interval $[49/100,51/100]$, direct rational bounds give

$$
0< h(z)<\frac85,\qquad
|h'(z)|<\frac{26}{5},\qquad
|D_i'(z)|<\frac{416}{25}<17.
\tag{H5}
$$

At $z=1/2$, $D_i(1/2)=t_i^2$, and $t_i\ge1/M$. The mean-value theorem therefore yields, for $z\in I$,

$$
D_i(z)\ge t_i^2-17\delta
\ge\left(1-\frac{17}{100N}\right)t_i^2
\ge\frac{t_i^2}{2}>0.
\tag{H6}
$$

In particular, every low and high branch remains smooth throughout $I$. Differentiating $g_i^\pm=(h\pm\sqrt{D_i})/2$ gives

$$
\begin{aligned}
|(g_i^\pm)'(z)|
&\le\frac{|h'(z)|}{2}
\left(1+\frac{h(z)}{\sqrt{D_i(z)}}\right)\\
&<3(1+2\sqrt2 M)\le12M.
\end{aligned}
\tag{H7}
$$

Consequently, for every sign subset $S$, the branch aggregate in (28) satisfies $|G_S'(z)|\le13NM$ on $I$, and hence

$$
|G_S(z)-G_S(1/2)|\le13NM\delta=\frac{13}{100M}.
\tag{H8}
$$

**Theorem H2 (stable-interval selection gap).** If the SUBSET-SUM instance has no solution, the game (H1) has no feedback Nash equilibrium whose multiplier lies in $I$. If it has a solution, the game has such an equilibrium at the center of $I$. Thus deciding whether a feedback Nash equilibrium has its multiplier in this rational stable interval is $\mathsf{NP}$-hard.

*Proof.* In a no-instance, (H3) is a nonzero integer divided by $M$, so

$$
|G_S(1/2)-a|\ge\frac1M
$$

for every $S$. Equation (H8) then shows that $G_S(z)\ne a$ throughout $I$. Every equilibrium in $I$ would belong to one of these smooth branches by (H6) and Proposition 2.1, a contradiction. For a yes-instance, Theorem H1 supplies an equilibrium at $1/2$. All multipliers in $I$ have modulus below one. The construction, including the rational endpoints of $I$, has polynomial binary length. $\square$

The width in (H4) can be exponentially small as a function of the bit length of the integer weights. The theorem is consequently a variable-precision, weak hardness result. It does not establish hardness for a fixed-width interval or a gap bounded below by an inverse polynomial in the input length.

## 10.3. The gap persists for arbitrary real approximate-Nash gains

We next allow approximate equilibria and impose no nonnegativity or simplex restriction on the gains. Define

$$
\varepsilon_0=\frac1{10000N^2M^4}.
\tag{H9}
$$

**Theorem H3 (regret-robust stable-interval hardness).** If the SUBSET-SUM instance has no solution, there is no stationary real gain vector $g\in\mathbb R^N$ whose actual multiplier $z=a-\sum_i g_i$ lies in $I$ and whose unilateral regret is at most $\varepsilon_0$ for every player at $x_0=1$. If the instance has a solution, the exact equilibrium at the center of $I$ has zero unilateral regret.

Therefore it is $\mathsf{NP}$-hard to distinguish between the following two promised cases:

1. an exact Nash equilibrium exists at the fixed stable multiplier $z=1/2$;
2. no $\varepsilon_0$-Nash profile has a multiplier in $I$.

*Proof.* Suppose, to obtain a contradiction, that a no-instance admits such a gain vector. Because $z\in I\subset(-1,1)$, every stationary cost is finite. Fix a player and abbreviate $\sigma=\sigma_i$, $g=g_i$, and $d=g+z$. Its stationary value coefficient is

$$
P=\frac{\sigma+g^2}{1-z^2}.
$$

Let $P_*$ denote its optimal unilateral value coefficient against the opponents' fixed gains. Proposition 7.3 identifies this value with the optimum over all causal deviations. The assumed regret bound gives $0\le P-P_*\le\varepsilon_0$. The scalar Bellman map is

$$
T(Q)=\sigma+\frac{d^2Q}{1+Q},\qquad T(P_*)=P_*.
$$

It is nondecreasing for $Q\ge0$. Completion of the square and monotonicity therefore give

$$
0\le P-T(P)
=\frac{(g-zP)^2}{1+P}
\le P-P_*\le\varepsilon_0.
\tag{H10}
$$

Define $Q_i(g)=g^2-h(z)g+\sigma_i$. The exact identity

$$
g-zP=-\frac{z}{1-z^2}Q_i(g)
$$

transforms (H10) into

$$
\begin{aligned}
Q_i(g)^2
&\le\varepsilon_0
\frac{(1-z^2)(1-z^2+\sigma_i+g^2)}{z^2}\\
&<5\varepsilon_0(g^2+2).
\end{aligned}
\tag{H11}
$$

The second inequality uses $z\ge49/100$, $1/z^2<5$, $1-z^2<1$, and $\sigma_i<9/16$.

We first prove $|g|<4$. If $|g|\ge4$, then $h(z)<8/5$ and $\sigma_i>0$ imply

$$
Q_i(g)\ge g^2-\frac85|g|\ge\frac35g^2.
$$

Using $g^2+2\le(9/8)g^2$, equation (H11) would yield

$$
\frac9{25}g^2\le\frac{45}{8}\varepsilon_0\le\frac{45}{8}.
$$

Its left side is at least $144/25>45/8$, a contradiction. Thus $|g|<4$, and (H11) yields $|Q_i(g)|<\sqrt{90\varepsilon_0}$.

Let $r_i^-< r_i^+$ be the two roots of $Q_i$. By (H6), their separation satisfies

$$
r_i^+-r_i^-=\sqrt{D_i(z)}\ge\frac{t_i}{\sqrt2}
\ge\frac1{\sqrt2 M}.
$$

Choose a nearer root $r_i$, breaking an equal-distance tie arbitrarily. For any real $g$, its distance from the other root is at least half the root separation: this is immediate both inside and outside the interval between the roots. Hence the factorization of $Q_i$ gives

$$
\begin{aligned}
|g-r_i|
&\le\frac{2|Q_i(g)|}{r_i^+-r_i^-}\\
&<2\sqrt{180}\,M\sqrt{\varepsilon_0}
<27M\sqrt{\varepsilon_0}.
\end{aligned}
\tag{H12}
$$

Let $S$ be the subset of coordinates where the selected root is high. Since $z=a-\sum_i g_i$ is the actual multiplier of the hypothesized approximate profile,

$$
\begin{aligned}
|G_S(z)-a|
&=\left|\sum_i(r_i-g_i)\right|\\
&<27NM\sqrt{\varepsilon_0}
=\frac{27}{100M}.
\end{aligned}
\tag{H13}
$$

Combining this with (H8) gives

$$
|G_S(1/2)-a|<\frac{40}{100M}<\frac1M,
$$

contradicting the integer gap in (H3). The yes-instance assertion follows from Theorem H1, and the encoding length of $\varepsilon_0$ is polynomial. This proves the promise hardness. $\square$

The proof does not infer small regret from a small algebraic residual. It proceeds in the opposite direction, starting from the actual causal-deviation regret and deriving the necessary branch proximity. The bound $|g_i|<4$ is proved, rather than imposed, so cancellation between arbitrarily large opposing gains cannot evade the contradiction. The normalization is also essential: for a general physical initial state, the corresponding absolute regret scales as $x_0^2$.

For the PARTITION specialization, a nonzero center discrepancy is at least $1/(2M)$; the same proof and constants still apply because $40/(100M)<1/(2M)$. Theorems H2--H3 do not assert hardness for a fixed approximation accuracy independent of the instance.

# 11. An attracting equilibrium on a single pivot curve

The one-dimensional pivot construction can also certify the existence of a strict local potential minimum. The exact statement concerns roots with a specified sign crossing. A finite-precision routine that stops solely on a small residual need not select such a root.

For the full heterogeneous-discount model and $a>0$, let $\rho=\min_i\rho_i$. Choose a pivot $j$ with $\rho_j=\rho$, and among all such players choose one with the smallest $\sigma_j$. Write $s_i=\sqrt{\sigma_i}$. For each player let $l_i(z)=g_i^-(z)$ denote its low branch on $[0,\rho_i]$, with $l_i(0)=0$. Define

$$
\begin{aligned}
p_j(u)&=u,&
p_i(u)&=l_i(\phi_j(u))\quad(i\ne j),\\
F(u)&=u+\phi_j(u)+\sum_{i\ne j}l_i(\phi_j(u)),
&&0\le u\le a.
\end{aligned}
\tag{L1}
$$

The curve is continuous because $0\le\phi_j(u)\le\rho\le\rho_i$. It satisfies $F(0)=0< a< F(a)$. Every root $F(u)=a$ gives an equilibrium: the common inverse-response value is $z=\phi_j(u)>0$, and the aggregate equation holds. Conversely, different roots give different pivot gains, so these roots are finite by Theorem 4.1.

Call $u_*$ an *upcrossing* if $F(u_*)=a$, $F(u)< a$ immediately to its left, and $F(u)>a$ immediately to its right. Such a root is isolated; its derivative may vanish.

**Theorem L1 (a strict minimum selected by an upcrossing).** Every upcrossing of (L1) is a strict local minimum of $V_a$. At least one upcrossing exists. The conclusion holds for arbitrary ties among the costs and discounts and for degenerate roots. In particular, it does not require $F'(u_*)\ne0$.

## 11.1. Positive-definite transverse low coordinates

*Proof of Theorem L1, first case.* Suppose $z_*:=\phi_j(u_*)<\rho$, or suppose $j$ uniquely attains $\rho$. Then every nonpivot coordinate is strictly below its own peak, so

$$
\phi_i'(l_i(z_*))>0\qquad(i\ne j).
$$

The Hessian block in these coordinates is positive definite by (57). Define

$$
K(z)=z+\sum_{i\ne j}l_i(z).
$$

This function is analytic and strictly increasing near $z_*$. For $u$ near $u_*$, the stationarity equations in the nonpivot coordinates have the analytic solution

$$
K(z(u))=a-u,\qquad y_i(u)=l_i(z(u))\quad(i\ne j).
$$

Indeed the actual multiplier of $(u,y(u))$ is $z(u)$, and each corresponding gradient equals $\phi_i(y_i(u))-z(u)=0$. The transverse Hessian remains positive definite in a sufficiently small neighborhood, so this stationary profile is the unique local transverse minimizer.

For the reduced potential $W(u)=V_a(u,y(u))$, differentiation gives

$$
W'(u)=\phi_j(u)-z(u),\qquad
\operatorname{sgn}W'(u)=\operatorname{sgn}(F(u)-a).
\tag{L2}
$$

To verify the sign equality, apply the increasing function $K$ and use

$$
K(\phi_j(u))-K(z(u))
=K(\phi_j(u))-(a-u)=F(u)-a.
$$

At an upcrossing, $W$ strictly decreases into $u_*$ and strictly increases out of it, hence has a strict local minimum there. Uniform positive definiteness of the transverse Hessian gives, after reducing the neighborhood if necessary,

$$
V_a(u,y)\ge W(u)+c\|y-y(u)\|^2
$$

for some $c>0$. This proves strict minimality in all coordinates. The proof includes higher-order upcrossings. For $N=1$ the transverse variables are absent and the same derivative identity applies directly.

## 11.2. Tied branch endpoints

The remaining case is $u_*=s_j$, $z_*=\rho$, with at least two players in

$$
I=\{i:\rho_i=\rho\}.
$$

At the maximum of each $\phi_i$ with $i\in I$, twice differentiating the defining identity in (53) gives

$$
\phi_i(s_i+t)=\rho-\frac{A_i}{2}t^2+O(t^3),\qquad
A_i=\frac{\rho}{s_i(s_i+\rho)}>0.
\tag{L3}
$$

For completeness, write the identity as

$$
c_i=\phi_i(u)^2+\phi_i(u)(u+s_i^2/u).
$$

At $u=s_i$, $\phi_i'(s_i)=0$. The second derivative therefore yields

$$
0=2(\rho+s_i)\phi_i''(s_i)+\frac{2\rho}{s_i},
$$

which is exactly (L3). Inverting the expansion on the low side gives, for $i\in I\setminus\{j\}$,

$$
l_i(\phi_j(s_j+t))
=s_i-\sqrt{A_j/A_i}\,|t|+O(t^2).
$$

The other low branches are analytic at $\rho$, so their change is $O(t^2)$. Consequently,

$$
F(s_j+t)-F(s_j)
=t-\sum_{i\in I\setminus\{j\}}\sqrt{A_j/A_i}\,|t|+O(t^2).
\tag{L4}
$$

The tie rule makes $s_j$ minimal and therefore $A_j$ maximal. Every square root in (L4) is at least one. If $|I|\ge3$, or if $|I|=2$ with unequal costs, the right-hand slope is strictly negative. The left-hand slope is strictly positive, which means that $F-a$ is negative on both sides of the endpoint root. Such a root cannot be an upcrossing.

The only tied endpoint that may be an upcrossing therefore consists of exactly two tied players having the same $\sigma$. Their common $\rho$ then forces the same $c$, because $c=\rho^2+2\rho\sqrt\sigma$. These two players have identical inverse-response functions. All other players are strictly low at the endpoint.

## 11.3. The identical-pair endpoint at every possible flat order

Relabel the identical pair as players 1 and 2, with common cost $\sigma=s^2$ and inverse response $\phi$. Use coordinates

$$
g_1=w+v,\qquad g_2=w-v.
$$

At the endpoint $w=s,v=0$, the Hessian quadratic form in the transverse variables $(w,g_3,\ldots,g_N)$ is

$$
\left(2\,dw+\sum_{i\ge3}dg_i\right)^2
+\sum_{i\ge3}\phi_i'(g_i)(dg_i)^2.
$$

Each coefficient in the second sum is positive, and vanishing of the form forces every $dg_i=0$ and then $dw=0$. Thus this transverse block is positive definite. Analytic local transverse minimization gives functions $w(v),y(v)$ and an even reduced potential $W(v)$; evenness follows from the symmetry exchanging players 1 and 2.

To determine its sign without assuming a particular leading Taylor order, set

$$
K_0(z)=z+\sum_{i\ge3}l_i(z),\qquad
w_0(v)=\sqrt{s^2+v^2},\qquad u(v)=w_0(v)+v.
$$

For $v>0$, the positive pair $u(v)$, $w_0(v)-v$ has product $s^2$. Its two inverse-response values coincide at

$$
z_0(v)=\phi(u(v)).
$$

This equality follows directly from the defining quadratic: for positive unequal $x,y$, the equation $\phi(x)=\phi(y)$ is equivalent to $xy=s^2$.

First minimize $V_a$ in $y=(g_3,\ldots,g_N)$ for fixed $(w,v)$, and call the resulting function $R(w,v)$. The minimizing variables satisfy

$$
K_0(z)=a-2w,\qquad y_i=l_i(z).
$$

The function $R$ is locally strictly convex in $w$, as follows from the positive-definite transverse block and its Schur complement. Its derivative is

$$
R_w(w,v)=\phi(w+v)+\phi(w-v)-2z.
$$

At $w=w_0(v)$, let $\widetilde z$ be the actual multiplier determined by $K_0(\widetilde z)=a-2w_0(v)$. Since $K_0$ is increasing,

$$
\begin{aligned}
\operatorname{sgn}R_w(w_0(v),v)
&=\operatorname{sgn}(z_0(v)-\widetilde z)\\
&=\operatorname{sgn}\{K_0(z_0(v))+2w_0(v)-a\}\\
&=\operatorname{sgn}(F(u(v))-a).
\end{aligned}
\tag{L5}
$$

The last equality uses that the second member of the identical pair is the low root when the first is $u(v)>s$. Because $R_w(w(v),v)=0$ and $R_w$ is locally strictly increasing in $w$,

$$
\operatorname{sgn}(w_0(v)-w(v))
=\operatorname{sgn}(F(u(v))-a).
$$

For positive $x>y$, one also has the exact sign identity

$$
\operatorname{sgn}(\phi(x)-\phi(y))
=\operatorname{sgn}(s^2-xy).
\tag{L6}
$$

Indeed the positive solution of $c=z^2+z(x+s^2/x)$ is strictly decreasing as a function of $x+s^2/x$. The difference of that argument between $x$ and $y$ is $(x-y)(1-s^2/(xy))$, which proves (L6).

Applying the envelope derivative to $W(v)=R(w(v),v)$, and then applying (L6), gives, for $v>0$,

$$
\begin{aligned}
\operatorname{sgn}W'(v)
&=\operatorname{sgn}\{\phi(w(v)+v)-\phi(w(v)-v)\}\\
&=\operatorname{sgn}\{s^2-w(v)^2+v^2\}\\
&=\operatorname{sgn}(F(u(v))-a).
\end{aligned}
\tag{L7}
$$

At an upcrossing, the final sign is positive for every sufficiently small $v>0$. Since $W$ is even, it has a strict local minimum at zero. Positive definiteness of the transverse block restores strict minimality in the full space. No assumption on a quartic, sextic, or other predetermined leading order has entered this argument.

These cases exhaust every root of (L1). Finally, $F-a$ is continuous, negative at 0, positive at $a$, and has finitely many roots. Reading the signs between its consecutive roots shows that at least one root must be an upcrossing. This proves Theorem L1. $\square$

## 11.4. Necessity of the tie rule and the learning interpretation

The secondary tie rule in Theorem L1 is essential. Take

$$
c=(5/4,9/4),\qquad \sigma=(1,4),\qquad a=7/2.
$$

Both players have $\rho_i=1/2$, and the endpoint equilibrium is $g=(1,2)$. Here the Hessian is the all-ones matrix, but (L3) gives $A_1=1/3$ and $A_2=1/10$. Along the zero-sum direction,

$$
V_a(g+t(1,-1))-V_a(g)
=\frac{-A_1+A_2}{6}t^3+O(t^4)
=-\frac7{180}t^3+O(t^4).
$$

Thus this equilibrium is not a local minimum. If the larger-cost player 2 were chosen as the pivot, the right-hand slope in (L4) would be $1-\sqrt{3/10}>0$, and the left-hand slope would also be positive. The endpoint would be an upcrossing despite being a nonminimum. The prescribed smaller-cost pivot instead gives right-hand slope $1-\sqrt{10/3}<0$, correctly excluding this endpoint.

The strict minima obtained in Theorem L1 are locally asymptotically stable for the damped simultaneous best-response iteration of Theorem 7.7. To see this, let $g_*$ be such a minimum, and choose a closed ball about $g_*$ lying within its strict-minimum neighborhood and containing no other critical point. Strict minimality and compactness give a positive gap

$$
\alpha=\min_{g\ \text{on the ball boundary}}\{V_a(g)-V_a(g_*)\}>0.
$$

Write $T(g)$ for the simultaneous response and $r(g)=g-T(g)$. For every partial damping parameter $0\le t\le\eta\le1/(2L)$, the global gradient and smoothness bounds in Section 7 give

$$
V_a(g-tr(g))
\le V_a(g)-\frac t2\|r(g)\|^2
+\frac{Lt^2}{2}\|r(g)\|^2
\le V_a(g).
$$

Start in a sufficiently small neighborhood inside the ball with $V_a(g)< V_a(g_*)+\alpha$. The continuous partial-damping segment cannot leave the ball, because a first boundary crossing would have potential at least $V_a(g_*)+\alpha$, contradicting the displayed descent inequality. Repeating this argument keeps the entire discrete orbit in the ball. Theorem 7.7 then forces it to converge to a critical point, which must be $g_*$. Applying the same construction with arbitrarily small balls proves local stability as well as attraction.

This exact root classification does not turn a finite-precision residual stopping rule into an attractor certificate. A numerical procedure can stop close to a tangency or a nonminimum zero, and an exact zero encountered without a sign test need not be an upcrossing. Theorem L1 proves the existence and classification of a strict-minimum root on the pivot curve, including its tied and degenerate boundary cases. Certifying that a particular finite output selects that root is an additional requirement.

# 12. Exact block responses under nonperiodic fair schedules

## 12.1. General nonlinear potentials and the main theorem

Exact coordinate minimization is singular as a map on the full state space: the updated block no longer depends on its previous value. Moreover, a nonperiodic sequence of updates does not define one autonomous sweep map. We address these two features separately. Response graphs provide the appropriate spaces on which to propagate small sets backwards, while a common indefinite quadratic form controls every complete bounded-length update word near a strict saddle.

Measure-zero saddle-convergence results for best-response dynamics in continuous-action potential games already appear in Swenson, Murray, Kar, and Poor [23]. For exact two-block alternating minimization, Li, Zhu, and Tang [18, Theorem 8] use analyticity and a saddle-local cross-Hessian rank condition. The results below concern prescribed nonperiodic bounded-gap schedules, permit zero Hessian eigenvalues at strict saddles, and distinguish a global geometric condition giving a quantitative dimension bound from an analytic condition giving null-set avoidance. The global geometric hypothesis is stronger than a rank assumption imposed only at the saddle; no general inclusion of the preceding alternating-minimization theorem is asserted.

General nonautonomous center-stable set and inverse-null arguments are available in [28]. The proof below establishes the structural estimates for exact block updates directly; that general dynamical framework is prior methodology.

Let there be $n\ge2$ blocks, each of dimension $d\ge1$, and set $m=nd$. Write $x=(x_1,\ldots,x_n)\in\mathbb R^m$, and let $E_i:\mathbb R^d\to\mathbb R^m$ be the canonical injection into block $i$. We impose the following assumptions on a potential $f:\mathbb R^m\to\mathbb R$:

1. $f$ is $C^2$.
2. Every diagonal Hessian block $H_{ii}(x)=E_i^\top\nabla^2f(x)E_i$ is positive definite at every $x\in\mathbb R^m$.
3. For every $i$ and every fixed $x_{-i}$, the section $u\mapsto f(x_1,\ldots,u,\ldots,x_n)$ attains its minimum on $\mathbb R^d$.

Sectional coercivity suffices for the third assumption. The second assumption makes each section strictly convex, so its minimizer $b_i(x_{-i})$ is unique. The implicit function theorem applied to the block first-order condition shows that $b_i$ is globally $C^1$. Define the exact block response by

$$
(T_i(x))_i=b_i(x_{-i}),\qquad (T_i(x))_j=x_j\quad(j\ne i).
\tag{G0}
$$

Its image is the response graph

$$
M_i=\{x:\partial_i f(x)=0\}
   =\{\Gamma_i(y):y\in\mathbb R^{m-d}\},
\tag{G1}
$$

where $\Gamma_i$ inserts $b_i(y)$ into block $i$ and leaves the other blocks equal to $y$. Thus $\Gamma_i$ is a global $C^1$ graph chart, and $T_i|_{M_i}$ is the identity.

Let $\mathscr E$ be a set of permitted directed transitions between distinct blocks. The main geometric hypothesis is

$$
\det H_{ij}(x)\ne0
\quad\text{for every }(i,j)\in\mathscr E
\text{ and every }x\in M_i,
\qquad H_{ij}(x)=E_i^\top\nabla^2f(x)E_j.
\tag{G2}
$$

It is sufficient to check this determinant on all of $\mathbb R^m$, although only its nonvanishing on the source response graph is required.

A schedule $\sigma=(i_0,i_1,\ldots)$ is prescribed independently of the choice of initial point. It is $B$-fair if every consecutive word of length $B$ contains every block index. It is admissible if each successive unequal pair $(i_t,i_{t+1})$ belongs to $\mathscr E$. Repeated indices are allowed. The corresponding trajectory is

$$
x^{t+1}=T_{i_t}(x^t),\qquad t\ge0.
$$

A strict saddle is a critical point $p$ whose Hessian has at least one negative eigenvalue. Other Hessian eigenvalues may vanish. Write $n_-(H)$ for the number of negative eigenvalues of a real symmetric matrix, counted with multiplicity.

**Theorem G2 (prescribed nonperiodic exact responses).** Suppose the block assumptions above and the response-graph transversality condition (G2) hold. Fix any admissible $B$-fair schedule. If $p$ is a critical point and $k=n_-(\nabla^2f(p))\ge1$, then its convergence basin

$$
\mathcal B_\sigma(p)=\{x^0:x^t\longrightarrow p\}
$$

is contained in a countable union of locally Lipschitz parameterized sets of dimension $m-k$. Consequently,

$$
\dim_{\mathrm H}\mathcal B_\sigma(p)\le m-k,
\qquad
\lambda_m(\mathcal B_\sigma(p))=0.
\tag{G4}
$$

Moreover, the set of initial points whose trajectories converge to any strict saddle has Lebesgue measure zero, without assuming that the set of strict saddles is countable.

Here a locally Lipschitz parameterized set of dimension $r$ is an image of a subset of $\mathbb R^r$ under a locally Lipschitz parameterization; countable local restrictions may be used. Its Hausdorff dimension is at most $r$. The exceptional set in Theorem G2 may depend on the entire schedule. The theorem does not assert that one null set works simultaneously for every schedule. Sections 12.2--12.7 prove the theorem.

## 12.2. Response-graph transitions and tangent geometry

The response graphs resolve the singularity of each ambient update. The exact transition condition can be read directly from a mixed Hessian block.

**Lemma G1 (local graph-transition criterion).** If $i\ne j$ and $x\in M_i$, then $T_j|_{M_i}:M_i\to M_j$ is a local $C^1$ diffeomorphism at $x$ if and only if $H_{ij}(x)$ is invertible.

*Proof.* The map $T_j$ preserves all blocks other than $j$, and its value is independent of the old block $x_j$. Hence

$$
\ker DT_j(x)=\operatorname{im}E_j.
$$

The defining equation of $M_i$ has surjective derivative because $H_{ii}(x)\succ0$, and therefore

$$
T_xM_i=\ker\bigl(E_i^\top\nabla^2f(x)\bigr).
$$

It follows that

$$
\ker D(T_j|_{M_i})(x)
=\{E_jv:H_{ij}(x)v=0\}.
\tag{G3}
$$

The source and target tangent spaces both have dimension $m-d$. Thus the restricted derivative is an isomorphism exactly when $H_{ij}(x)$ is invertible. Applying the inverse function theorem in graph coordinates proves the equivalence. $\square$

Lemma G1 is a local statement. Neither injectivity nor surjectivity of $T_j|_{M_i}$ on the entire graph is assumed in Theorem G2. Under (G2), the source graph admits a countable open cover on which the transition has $C^1$ local inverses. These local inverses will suffice for all backward propagation arguments. When $i=j$, the graph transition is the identity.

Fix a critical point $p$, put $H=\nabla^2f(p)$, and abbreviate

$$
D_i=E_i^\top HE_i\succ0,
\qquad
\mathcal E_i=T_pM_i=\ker(E_i^\top H).
$$

There is a direct sum

$$
\mathbb R^m=\operatorname{im}E_i\oplus\mathcal E_i.
\tag{S17}
$$

Indeed, for any $v\in\mathbb R^m$, subtracting $E_iD_i^{-1}E_i^\top Hv$ leaves a vector in $\mathcal E_i$; the intersection of the two summands is zero because $D_i$ is invertible. The summands are orthogonal for the bilinear form associated with $H$, since $E_i^\top Hv=0$ for $v\in\mathcal E_i$. If $H$ has $n_+(H)$ positive eigenvalues, $k$ negative eigenvalues, and $n_0(H)$ zero eigenvalues, Sylvester's law of inertia gives

$$
\operatorname{In}(H|_{\mathcal E_i})
=\bigl(n_+(H)-d,\ k,\ n_0(H)\bigr).
\tag{S18}
$$

In particular $k\le m-d$. Every response tangent space retains all negative directions in the sense of inertia, while the removed block contributes only positive directions.

## 12.3. A common energy decrement for complete update words

At a critical point, each exact response fixes $p$. Differentiating its first-order equation yields

$$
A_i:=DT_i(p)
=I-E_iD_i^{-1}E_i^\top H.
\tag{S5}
$$

This is a singular projection onto $\mathcal E_i$. Nevertheless, it satisfies the exact identity

$$
H-A_i^\top HA_i
=HE_iD_i^{-1}E_i^\top H\succeq0.
\tag{S6}
$$

For a word $w=(j_0,\ldots,j_{B-1})$, let

$$
A_w=A_{j_{B-1}}\cdots A_{j_0},
\qquad
R_w=H-A_w^\top HA_w.
$$

The word is complete if it contains every block index.

**Lemma S5 (complete-word decrement).** For every complete word $w$ of length $B$,

$$
R_w\succeq0,
\qquad
\ker R_w=\ker H.
\tag{S7}
$$

Consequently, if $P$ is the Euclidean orthogonal projector onto $(\ker H)^\perp$, there exist constants $c>0$ and $M\ge1$ such that, simultaneously for all complete words of length $B$,

$$
v^\top R_wv\ge c\|Pv\|^2,
\qquad
\|A_w\|_2\le M.
\tag{S9}
$$

*Proof.* Put $v^0=v$ and $v^{t+1}=A_{j_t}v^t$. Summing (S6) along the word gives

$$
v^\top R_wv
=\sum_{t=0}^{B-1}
  (E_{j_t}^\top Hv^t)^\top
  D_{j_t}^{-1}
  (E_{j_t}^\top Hv^t).
\tag{S8}
$$

Every term is nonnegative. If the sum vanishes, each block residual in (S8) vanishes. Formula (S5) then implies that every update leaves its vector unchanged, so $v^t=v$ throughout the word. Completeness implies $E_i^\top Hv=0$ for every $i$, hence $Hv=0$. Conversely, $Hv=0$ makes every update the identity on $v$, so $R_wv=0$. This proves (S7).

The restriction of each $R_w$ to $(\ker H)^\perp$ is positive definite. There are only finitely many complete words of length $B$. Taking the smallest of their positive restricted eigenvalues gives $c>0$, and taking the largest of their operator norms, or $1$ if larger, gives $M\ge1$. $\square$

Completeness, rather than a fixed order, is what enters the kernel argument. Repeated indices do not affect its validity. The conclusion also does not follow merely from an unstable eigenvalue of each $A_w$: the same quadratic form and the same positive decrement constant are available for the entire finite family.

## 12.4. A common tilted cone in the presence of zero modes

Let $K=\ker H$. Every matrix $A_i$, and therefore every $A_w$, fixes $K$ pointwise. The decrement (S9) is strict only perpendicular to $K$. We control the zero modes by changing the comparison form, without changing the potential or the algorithm.

For $\epsilon>0$, define

$$
Q_\epsilon=H+\epsilon I.
\tag{S10}
$$

Choose $\epsilon$ smaller than the absolute value of every negative eigenvalue of $H$ and of the finitely many restricted forms $H|_{\mathcal E_i}$, with their eigenvalues taken in Euclidean orthonormal coordinates on $\mathcal E_i$. By (S18), sufficiently small $\epsilon$ gives

$$
\operatorname{In}(Q_\epsilon)=(m-k,k,0),
\qquad
\operatorname{In}(Q_\epsilon|_{\mathcal E_i})=(m-d-k,k,0).
$$

**Lemma S6 (uniform tilted-cone decrement).** The parameter $\epsilon>0$ can be chosen so that, for some $\kappa>0$ and every complete word of length $B$,

$$
v^\top Q_\epsilon v\le0
\quad\Longrightarrow\quad
(A_wv)^\top Q_\epsilon(A_wv)
\le v^\top Q_\epsilon v-\kappa\|v\|^2.
\tag{S13}
$$

*Proof.* Decompose $v=u+z$, where $u\in K^\perp$, $z\in K$, and the decomposition is Euclidean orthogonal. The premise in (S13) gives

$$
0\ge u^\top Hu+\epsilon\|u\|^2+\epsilon\|z\|^2,
$$

and hence

$$
\epsilon\|z\|^2\le\|H\|_2\|u\|^2.
\tag{S11}
$$

Using $A_wz=z$, $R_wz=0$, and (S9), we obtain

$$
\begin{aligned}
&(A_wv)^\top Q_\epsilon(A_wv)-v^\top Q_\epsilon v\\
&=-u^\top R_wu
  +\epsilon\bigl(\|A_wu\|^2-\|u\|^2\bigr)
  +2\epsilon\langle z,(A_w-I)u\rangle\\
&\le\left[-c+\epsilon(M^2+1)
       +2(M+1)\sqrt{\epsilon\|H\|_2}\right]\|u\|^2.
\end{aligned}
\tag{S12}
$$

The term involving $z$ is controlled by (S11); its bound is of order $\sqrt\epsilon$, which is sufficient. Decrease $\epsilon$, while retaining the preceding inertia conditions, until

$$
\epsilon(M^2+1)+2(M+1)\sqrt{\epsilon\|H\|_2}\le\frac c2.
$$

Then the right-hand side of (S12) is at most $-c\|u\|^2/2$. Moreover, (S11) implies

$$
\|v\|^2\le\left(1+\frac{\|H\|_2}{\epsilon}\right)\|u\|^2.
$$

Thus (S13) holds with

$$
\kappa=\frac{c}{2(1+\|H\|_2/\epsilon)}>0.
\tag{S13a}
$$

All choices are uniform over the finite complete-word family. $\square$

No commutation of the products, common invariant stable subspace, or Euclidean contraction norm is required. The invariant expanding region is instead the negative cone of one nondegenerate indefinite quadratic form. Its positive tilt converts Hessian zero modes into positive directions while preserving the negative index on every response tangent space.

## 12.5. Nonlinear cone separation for a fixed future schedule

For a complete word $w=(j_0,\ldots,j_{B-1})$, let

$$
F_w=T_{j_{B-1}}\circ\cdots\circ T_{j_0}.
$$

Each map $F_w$ is globally $C^1$, fixes $p$, and has derivative $A_w$ at $p$. Since the family is finite, there is a function $\delta(r)\to0$ as $r\downarrow0$ such that

$$
\sup_w\sup_{z\in B_r(p)}\|DF_w(z)-A_w\|_2\le\delta(r).
$$

For $x,y\in B_r(p)$, put $v=x-y$. Integrating the derivative along the segment joining $y$ to $x$ gives

$$
F_w(x)-F_w(y)=(A_w+E_{w,x,y})v,
\qquad
\|E_{w,x,y}\|_2\le\delta(r).
$$

Therefore the difference between the quadratic form at this nonlinear displacement and at $A_wv$ has absolute value at most

$$
\|Q_\epsilon\|_2\bigl(2M\delta(r)+\delta(r)^2\bigr)\|v\|^2.
$$

Choose $r>0$ so this coefficient is at most $\kappa/2$, and write $U=B_r(p)$. Lemma S6 implies the nonlinear estimate

$$
\begin{split}
v^\top Q_\epsilon v\le0
\quad\Longrightarrow\quad
&[F_w(x)-F_w(y)]^\top Q_\epsilon[F_w(x)-F_w(y)]\\
&\le v^\top Q_\epsilon v-\frac\kappa2\|v\|^2
\qquad(x,y\in U).
\end{split}
\tag{S14}
$$

The derivative comparison uses a segment of starting points in the convex ball $U$. It does not require every intermediate image of that segment under an individual response to remain in $U$: the full compositions are globally defined and $C^1$, and their derivatives are continuous at $p$.

Fix a time $t\ge0$ and the future schedule $(i_t,i_{t+1},\ldots)$. Let $S_t(U)$ be the set of points in $U$ whose trajectories under this tail remain in $U$ at all subsequent times. Two points in $S_t(U)$ are compared under exactly the same future sequence.

**Lemma S7 (separation of trapped trajectories).** If $x,y\in S_t(U)$ and $x\ne y$, then

$$
(x-y)^\top Q_\epsilon(x-y)>0.
\tag{S15}
$$

*Proof.* Suppose first that the quadratic form is strictly negative. Partition the future schedule into consecutive words of length $B$, each of which is complete. Let $v_\ell$ be the difference between the two trajectories after $\ell$ such words, and put $q_\ell=-v_\ell^\top Q_\epsilon v_\ell>0$. Since both trajectories remain in $U$, (S14) applies at every block time and gives

$$
q_{\ell+1}\ge q_\ell+\frac\kappa2\|v_\ell\|^2
\ge\left(1+\frac{\kappa}{2\|Q_\epsilon\|_2}\right)q_\ell.
\tag{S16}
$$

This geometric growth contradicts boundedness of the differences of two trajectories trapped in $U$. If the initial quadratic form is zero, (S14) makes it strictly negative after the first complete word because $x\ne y$. The same contradiction then applies. $\square$

The constants depend on $p$, $B$, and $f$, but not on the choice of complete words encountered along the prescribed schedule. No uniform estimate for words of unbounded length has been used.

## 12.6. Intrinsic dimension of the trapped sets

An ambient thin-set estimate would not suffice: the first exact response is singular and maps the entire ambient space onto a graph. We instead prove the appropriate codimension within each response graph.

By the implicit function theorem and the direct sum (S17), a neighborhood of $p$ in $M_i$ has a chart

$$
\chi_i(v)=p+v+E_i h_i(v),
\qquad v\in\mathcal E_i,
\qquad h_i(0)=0,\quad Dh_i(0)=0.
\tag{S19}
$$

To obtain the derivative statement, differentiate the defining equation $\partial_i f(\chi_i(v))=0$ at zero. Its derivative in directions $v\in\mathcal E_i$ is $E_i^\top Hv=0$, while its derivative in the normal block is the invertible matrix $D_i$.

Choose a convex parameter ball around zero on which $\|Dh_i\|\le\tau$, with $\tau>0$ as small as desired. After shrinking the physical ball $U$, all points of $M_i\cap U$ lie in this chart, and their parameters lie in that convex ball. This can be done simultaneously for the finitely many indices. For two chart parameters $v,w$, write $z=v-w$ and $a=h_i(v)-h_i(w)$. Then $\|a\|\le\tau\|z\|$, and

$$
\begin{aligned}
&[\chi_i(v)-\chi_i(w)]^\top Q_\epsilon[\chi_i(v)-\chi_i(w)]\\
&=z^\top Q_\epsilon z
  +2\epsilon\langle z,E_i a\rangle
  +a^\top(D_i+\epsilon I)a.
\end{aligned}
\tag{S20}
$$

The mixed term involving $H$ vanishes because $z\in\mathcal E_i$. Consequently the absolute value of the last two terms is bounded by

$$
\bigl(2\epsilon\tau+(\|D_i\|_2+\epsilon)\tau^2\bigr)\|z\|^2.
$$

Split the Euclidean space $\mathcal E_i$ into the negative and positive eigenspaces of the restriction of $Q_\epsilon$:

$$
\mathcal E_i=\mathcal E_i^-\oplus\mathcal E_i^+,
\qquad
\dim\mathcal E_i^-=k,\quad
\dim\mathcal E_i^+=m-d-k.
$$

Let $\lambda_->0$ be the smallest absolute negative eigenvalue of this restriction, and let $\lambda_+\ge0$ be its largest positive eigenvalue, taking $\lambda_+=0$ if the positive subspace is zero. Make the chart sufficiently small that the error coefficient in (S20) is at most $\delta<\lambda_-/2$. For two distinct points of $S_t(U)\cap M_i$, Lemma S7 and (S20) imply, with $z=z_-+z_+$,

$$
(\lambda_--\delta)\|z_-\|^2
<(\lambda_++\delta)\|z_+\|^2.
\tag{S21}
$$

Thus projection of the chart parameters of the trapped set onto $\mathcal E_i^+$ is injective. On its image, the negative component is a Lipschitz function of the positive component, with a Lipschitz constant bounded by

$$
\sqrt{\frac{\lambda_++\delta}{\lambda_--\delta}}.
$$

Extend the negative component coordinatewise to a Lipschitz function on the positive subspace, and restrict the extension to the open set on which the resulting parameter lies in the chart domain. Composing with $\chi_i$ gives a locally Lipschitz parameterization containing the trapped set. A countable compact exhaustion makes this a countable collection of Lipschitz images if necessary. Hence

$$
S_t(U)\cap M_i
\quad\text{has a countable locally Lipschitz covering of dimension}\quad
m-d-k.
\tag{S22}
$$

No regularity or measurability of the projected parameter subset is needed for the Lipschitz extension. If $m-d-k=0$, (S21) precludes two distinct trapped points on the chart; the set is empty or a singleton. This includes saddles of the largest possible index for a coordinatewise strictly convex objective.

## 12.7. Global propagation, all strict saddles, and random schedules

We first complete the proof for one fixed saddle $p$. Any trajectory converging to $p$ eventually stays forever in the preceding neighborhood $U$. Thus for some integer $t\ge1$,

$$
x^t\in S_t(U)\cap M_{i_{t-1}}.
\tag{S23}
$$

The local set in (S23) has the intrinsic parameter dimension $m-d-k$ by (S22). Between the post-first-update graph $M_{i_0}$ and $M_{i_{t-1}}$, each transition is either an identity or, by Lemma G1 and (G2), a local $C^1$ diffeomorphism.

Consider one such local-diffeomorphism transition $L:M_i\to M_j$. Since $M_i$ is second countable, it admits a countable cover by open sets $V_a$ on which $L$ is a diffeomorphism onto an open set $W_a\subset M_j$. If a target set $E\subset M_j$ is contained in countably many locally Lipschitz parameterized sets of dimension $r$, then

$$
L^{-1}(E)
\subset\bigcup_a (L|_{V_a})^{-1}(E\cap W_a).
$$

Each inverse is $C^1$ and locally Lipschitz. Intersecting the parameterizations with these open target patches and taking a countable compact exhaustion preserves the same parameter dimension $r$. Therefore the inverse image is again contained in a countable union of locally Lipschitz parameterized sets of dimension $r$. This argument does not require a single global inverse for $L$. Iterating it along the finite prefix pulls the set in (S23) back to such a set $E_t\subset M_{i_0}$ of dimension $m-d-k$.

Let $\pi_{-i_0}$ delete block $i_0$. The first update factors exactly as

$$
T_{i_0}=\Gamma_{i_0}\circ\pi_{-i_0}.
$$

Because $\pi_{-i_0}\circ\Gamma_{i_0}$ is the identity, the initial points whose first updated state belongs to $E_t$ form, after a coordinate reordering, the cylinder

$$
\mathbb R^d\times\pi_{-i_0}(E_t).
$$

The projection $\pi_{-i_0}$ is linear and Lipschitz. Taking the products of its parameterizations with bounded boxes in $\mathbb R^d$ gives a countable locally Lipschitz covering of this cylinder of dimension

$$
(m-d-k)+d=m-k.
$$

Taking the union over all entrance times $t\ge1$ proves (G4). The null conclusion may also be read directly from Fubini's theorem after the intrinsic graph pullback. Using parameterized coverings is useful for the stronger dimension conclusion: it avoids relying on a product-dimension formula for arbitrary sets.

For the assertion about all strict saddles, select for each strict saddle a neighborhood on which Sections 12.4--12.6 apply. A countable subfamily $\{U_\ell\}_{\ell\ge1}$ covers the strict-saddle set because Euclidean space is second countable. If an orbit converges to any strict saddle $q$, then $q\in U_\ell$ for some $\ell$, and the orbit is eventually trapped in $U_\ell$. The two-orbit argument for this ball uses the Hessian at its center, which is a strict saddle, whether or not the limiting point equals that center. Each trapped set has positive intrinsic codimension. The countable union over balls, entrance times, and inverse patches is therefore null. This proves Theorem G2. $\square$

The same result has a pathwise probabilistic consequence.

**Corollary S3 (external random scheduling).** Let $\sigma$ be a random schedule such that almost every realization is admissible and $B(\sigma)$-fair for some finite integer $B(\sigma)$. Suppose the conditional distribution of $x^0$ given the entire schedule is absolutely continuous with respect to $\lambda_m$, almost surely. Then the joint probability that $x^t$ converges to a strict saddle is zero. In particular, this conclusion holds if the initial law has a density and the entire schedule is sampled independently of the initialization.

*Proof.* Equip the schedule space with the product sigma-algebra on the finite alphabet of block indices. Every finite iterate is jointly measurable in the initial state and the schedule, because it depends on only finitely many schedule coordinates and continuously on the initial state. The set where the iterates converge is measurable by the Cauchy criterion, and their limit on this set is a measurable function. The strict-saddle set

$$
\{p:\nabla f(p)=0,\ \lambda_{\min}(\nabla^2f(p))<0\}
$$

is Borel. Hence the convergence-to-strict-saddles event is jointly measurable. Conditional on an admissible schedule with a finite fairness bound, Theorem G2 makes the relevant initial-state set Lebesgue null. The conditional absolute-continuity assumption and disintegration then give probability zero. $\square$

For example, any externally sampled sequence of complete permutation sweeps is $2n$-fair, even when the permutation changes from sweep to sweep. On a complete transition graph, Corollary S3 applies to any probability law on such permutation sequences that is independent of the initial point. A uniform deterministic bound on $B(\sigma)$ across realizations is unnecessary. By contrast, independent identically distributed selection of one coordinate at a time has unbounded revisit gaps almost surely, so recurrence alone does not bring it under this corollary. Likewise, conditioning on a schedule chosen from the current state can destroy absolute continuity of the conditional initial law. No general state-adaptive avoidance statement follows from the pathwise theorem.

## 12.8. Analytic relaxation of global transversality

The preceding dimension bound uses nondegeneracy of every relevant graph transition at every source point. For a null-set conclusion, it is sufficient that the degenerate source set itself be intrinsically null. Analyticity provides a directly verifiable route to this weaker property.

Retain the block assumptions of Section 12.1, assume that $f$ is real analytic, and replace (G2) by the following witness condition: for every permitted transition $(i,j)\in\mathscr E$, there exists at least one point $x\in M_i$ such that

$$
\det H_{ij}(x)\ne0.
\tag{A1}
$$

The witness may depend on the edge and need not be a critical point. By the analytic implicit function theorem, each $b_i$ and each graph chart $\Gamma_i$ is real analytic. The graph $M_i$ is connected because it is a graph over all of $\mathbb R^{m-d}$. Thus

$$
y\longmapsto\det H_{ij}(\Gamma_i(y))
$$

is a real-analytic function on connected $\mathbb R^{m-d}$ that is not identically zero. Its zero set has Lebesgue measure zero. Equivalently,

$$
Z_{ij}=\{x\in M_i:\det H_{ij}(x)=0\}
$$

is intrinsically null on the source graph.

**Corollary A1 (analytic inverse-null propagation).** Under these analytic assumptions and (A1), every prescribed admissible $B$-fair schedule has a Lebesgue-null set of initial points whose trajectories converge to any strict saddle. Corollary S3 also holds under the same conditional-density assumption. A global Hausdorff-dimension bound of $m-k$ is not asserted under (A1).

*Proof.* The local calculations in Sections 12.3--12.6 require the positive diagonal Hessian blocks and $C^1$ regularity of the responses, but do not use mixed-block transversality. They therefore still produce an intrinsically null trapped set on each response graph, including when $H_{ij}(p)$ is singular at the saddle.

Let $E\subset M_j$ be intrinsically null. Outside $Z_{ij}$, Lemma G1 gives a countable cover by local inverse charts, each of which pulls $E$ back to an intrinsically null set. The rest of $(T_j|_{M_i})^{-1}(E)$ is contained in $Z_{ij}$, which is null as well. Thus every allowed graph transition has the inverse-null property. Propagating through each finite prefix, applying Fubini to the first graph projection, and taking the countable unions of Section 12.7 prove the deterministic assertion. The measurable-event argument and disintegration prove the random-schedule assertion. $\square$

The same conclusion holds for a $C^2$ potential if each $Z_{ij}$ is intrinsically null, whether or not analyticity is available. Analyticity is used only to deduce this property from one full-rank witness per edge. This analytic inverse-null argument is closely related to the maximal-rank argument in Li--Zhu--Tang's exact alternating-minimization analysis [18]. The common-cone argument is unchanged.

The distinction between the two versions is substantive. Under (G2), every finite inverse step preserves the parameter dimension $m-d-k$. Under (A1), a preimage can also include a portion of $Z_{ij}$, whose codimension need only be one. Null-set propagation survives, but the stronger global index-dependent dimension estimate need not follow from this argument.

## 12.9. Point convergence and open minimum basins

Saddle avoidance concerns the type of a limit when a limit exists. The same block assumptions also give a simple point-convergence criterion under boundedness and finite criticality.

**Corollary S2 (convergence and selection of minima).** Suppose the block assumptions of Section 12.1 hold, $f$ is coercive, and every compact set contains only finitely many critical points. Then every trajectory under any $B$-fair exact-response schedule converges to one critical point. If, in addition, either the geometric hypotheses of Theorem G2 or the analytic hypotheses of Corollary A1 hold, the schedule is prescribed and admissible, and every critical point is a local minimum or a strict saddle, then almost every initialization converges to a local minimum. If all critical points are nondegenerate, almost every initialization converges to a strict local minimum.

*Proof.* Exact minimization gives $f(x^{t+1})\le f(x^t)$. By coercivity, the initial sublevel set is compact, contains the whole trajectory, and has a finite lower bound for $f$. Its convex hull is compact. The diagonal Hessian blocks are continuous and positive definite, so their smallest eigenvalues have a common positive lower bound $\mu$ on this convex hull. Strong convexity along the updated block segment gives

$$
f(x^t)-f(x^{t+1})\ge\frac\mu2\|x^{t+1}-x^t\|^2.
\tag{S25}
$$

Summing shows that the steps are square summable and hence tend to zero. The gradient is Lipschitz on the same compact convex hull. At any time $t\ge B$, each block was updated at some time $\tau\in\{t-B,\ldots,t-1\}$, after which its block gradient was zero. Therefore, for a Lipschitz constant $L$,

$$
\|\partial_i f(x^t)\|
\le L\|x^t-x^{\tau+1}\|
\le L\sum_{s=t-B}^{t-1}\|x^{s+1}-x^s\|
\longrightarrow0.
$$

Every cluster point is consequently critical. There are finitely many critical points in the compact sublevel. A sequence with vanishing steps and finitely many cluster points can have only one cluster point: choose disjoint sufficiently small balls around the candidate cluster points; all sufficiently late terms lie in their union, and sufficiently small steps prevent movement between its separated components. Thus the trajectory converges. The avoidance conclusions of Theorem G2 or Corollary A1 identify the limit as a local minimum outside a null set. Nondegeneracy makes every such minimum strict. $\square$

The point-convergence part of this proof uses only the realized bounded-gap property; it does not require independence of the update decisions from the iterates. The additional almost-everywhere avoidance conclusion retains the prescribed-schedule or conditional-density requirement.

A nondegenerate local minimum has a common local attracting neighborhood for all $B$-fair exact-response schedules. To see this, let $p$ be such a minimum and choose $r>0$ so that $\nabla^2 f$ is positive definite on the closed ball $\overline B_r(p)$. Let

$$
\eta=\min_{\|x-p\|=r}(f(x)-f(p))>0,
\qquad 0<\delta<\eta,
$$

and put

$$
V=\{x\in B_r(p):f(x)< f(p)+\delta\}.
$$

If $x\in V$ and $y=T_i(x)$, then $f(y)\le f(x)$. The entire segment from $x$ to $y$ varies only block $i$, so sectional convexity bounds the potential on this segment by $f(x)$. If the segment left $B_r(p)$, it would meet its boundary at a point with potential at least $f(p)+\eta>f(x)$, a contradiction. Thus $y\in V$. Each individual response preserves $V$.

Starting from any $x\in V$, the orbit lies in the compact subset of $B_r(p)$ determined by its initial potential value. The argument in (S25) and the bounded-gap gradient estimate apply there. The only critical point in this ball is $p$, so every $B$-fair trajectory starting in $V$ converges to $p$, without needing global coercivity or global finite criticality.

For one fixed schedule, the entire basin of $p$ is open: each convergent orbit enters $V$ after a finite prefix, and continuity of that prefix gives an open neighborhood of initial points that also enter $V$. The basin is nonempty because it contains $V$. A distribution whose density is positive almost everywhere gives every such nonempty open basin positive probability. No uniform positive lower bound on these probabilities is implied.

## 12.10. Network, aggregative, and LQ specializations

**Symmetric block networks.** Consider

$$
f(x)=\sum_{i=1}^nF_i(x_i)
    +\sum_{1\le i< j\le n}x_i^\top W_{ij}x_j
    -\sum_{i=1}^n a_i^\top x_i,
\qquad W_{ji}=W_{ij}^\top,
\tag{S1}
$$

where each $F_i\in C^2$ has positive-definite Hessian everywhere and $\nabla F_i:\mathbb R^d\to\mathbb R^d$ is onto. Strict convexity makes this gradient injective, and its nonsingular derivative makes it a global $C^1$ diffeomorphism. Hence

$$
(T_i(x))_i=(\nabla F_i)^{-1}
 \left(a_i-\sum_{j\ne i}W_{ij}x_j\right).
\tag{S2}
$$

The block assumptions hold, and (G2) reduces to invertibility of $W_{ij}$ on permitted edges. In this special class, the graph transitions admit explicit global inverses.

**Lemma S4 (global network graph inverse).** If $i\ne j$ and $W_{ij}$ is invertible, then $T_j|_{M_i}:M_i\to M_j$ is a global $C^1$ diffeomorphism. For $y\in M_j$, its inverse is given by $x_\ell=y_\ell$ for $\ell\ne j$ and

$$
x_j=W_{ij}^{-1}
\left(a_i-\nabla F_i(y_i)-\sum_{\ell\ne i,j}W_{i\ell}y_\ell\right).
\tag{S4}
$$

*Proof.* The equation defining $M_i$ uniquely determines the displayed $x_j$ when the other coordinates are fixed. Since $y\in M_j$, the exact update of block $j$ at this $x$ is precisely $y_j$. Thus (S4) is a two-sided inverse. Both maps are $C^1$. $\square$

**Theorem S1 (network specialization).** For (S1), every prescribed $B$-fair schedule whose successive unequal indices are joined by invertible coupling blocks satisfies Theorem G2, including the basin dimension bound $m-k$, avoidance of all strict saddles, and the conclusions of Corollaries S2 and S3 under their additional assumptions.

This follows directly from Theorem G2. Lemma S4 is an additional property of the network form, not a step required for the general nonlinear theorem. A complete invertible-coupling graph permits arbitrary changes of order and bounded repetitions. A sparse coupling graph permits schedules following its invertible edges, provided they satisfy the bounded-gap coverage condition.

For instance, block soft-spin potentials with

$$
F_i(u)=\frac14\|u\|^4+\frac{\mu_i}{2}\|u\|^2,
\qquad \mu_i>0,
$$

satisfy the required block assumptions for every fixed collection of symmetric couplings. Their quartic terms also make the total potential coercive, even when the quadratic coupling is indefinite. Rotational symmetries can produce continua of critical points; finite criticality, when needed for Corollary S2, must therefore be checked separately.

**Nonlinear aggregative coupling.** More generally, let

$$
f(x)=\sum_iF_i(x_i)
   +C\left(\sum_i x_i\right)
   -\sum_i a_i^\top x_i.
\tag{G5}
$$

For distinct $i,j$,

$$
H_{ij}(x)=\nabla^2C\left(\sum_\ell x_\ell\right),
\qquad
H_{ii}(x)=\nabla^2F_i(x_i)
          +\nabla^2C\left(\sum_\ell x_\ell\right).
$$

Thus nonsingularity of $\nabla^2C$ everywhere, positivity of the displayed diagonal blocks, and attainment of every block minimum give a complete permitted transition graph for Theorem G2. Neither the coupling nor its curvature needs to be quadratic or bounded.

For a concrete coercive nonconvex family, take $0<\mu<1$, $\eta>0$, $a_i=0$, and

$$
F_i(u)=\frac14\|u\|^4-\frac\mu2\|u\|^2,
\qquad
C(s)=\frac12\|s\|^2+\frac\eta4\|s\|^4.
\tag{G6}
$$

Here $\nabla^2C(s)\succeq I$, every diagonal block is at least $(1-\mu)I$, and the individual quartic terms make $f$ coercive. At the origin,

$$
\nabla^2f(0)
=(\mathbf1\mathbf1^\top)\otimes I_d-\mu I_{nd}.
$$

Its negative index is $(n-1)d$. Therefore the origin's convergence basin has Hausdorff dimension at most $d$ for every prescribed $B$-fair schedule. This conclusion does not require isolated critical points elsewhere in the objective.

**Heterogeneous-discount scalar LQ gains.** In the notation of the preceding sections, the potential is

$$
V_a(g)=\frac12\left(\sum_i g_i-a\right)^2+\sum_iU_i(g_i),
\qquad U_i'=\phi_i.
$$

It has the network form (S1), up to an irrelevant additive constant, with

$$
d=1,
\qquad F_i(u)=\frac12u^2+U_i(u),
\qquad W_{ij}=1,
\qquad a_i=a.
$$

The previously established bounds $1+\phi_i'(u)>1/2$ and boundedness of $\phi_i$ imply that $F_i''>1/2$ and $F_i'(u)=u+\phi_i(u)$ is onto. Every transition is permitted. Coercivity and finite criticality were proved for this potential, so every prescribed $B$-fair exact-response trajectory converges from every real gain vector. The basin of any equilibrium whose Hessian has a negative eigenvalue is null.

In the maximal-count region $|a|>A_{\mathrm{full}}$, the equilibrium associated with a nonempty high-root subset $S$ has negative index $|S|-1$. Theorem S1 therefore gives

$$
\dim_{\mathrm H}\mathcal B_\sigma(g^S)
\le N-|S|+1.
\tag{S24}
$$

There are exactly $N$ nondegenerate minima, corresponding to $|S|=1$. For each prescribed $B$-fair schedule, their nonempty open basins cover almost every real initial gain vector. Thus almost every initialization has only these $N$ possible limiting outcomes among the $2^N-1$ equilibria, even when the order changes nonperiodically with a bounded revisit gap. This is a statement about offline gain iteration; it does not establish plant-state safety during online gain changes.

**Exact finite-word example with a zero mode.** The simultaneous positive, zero, and negative eigendirections in Lemma S6 can be illustrated by

$$
H=\begin{pmatrix}
1&2&1\\
2&1&1\\
1&1&2/3
\end{pmatrix},
\qquad
\operatorname{spec}(H)=\{-1,0,11/3\},
\qquad z=(-1,-1,3)^\top.
$$

There are $3^5-3\cdot2^5+3=150$ complete words of length $5$. The accompanying exact-rational computation forms $A_i=I-E_iH_{ii}^{-1}E_i^\top H$ and every $A_w$. For every word, $R_w=H-A_w^\top HA_w$ has rank $2$, annihilates $z$, and satisfies

$$
R_w\succeq\frac1{1000}\left(I-\frac{zz^\top}{11}\right).
$$

Positive semidefiniteness is certified by all principal minors using rational arithmetic. The maximum squared Frobenius norm of $A_w$ is $507<23^2$, so $M=23$ is valid in (S9). Taking $c=1/1000$, $\epsilon=10^{-12}$, and $\|H\|_2=11/3$, the tilt error in (S12) has the rational upper bound

$$
\begin{aligned}
\epsilon(M^2+1)+2(M+1)\sqrt{\epsilon\|H\|_2}
&<\frac{530}{10^{12}}+48\frac2{10^6}\\
&=\frac{9600053}{100000000000}
=0.00009600053<\frac c2.
\end{aligned}
$$

Thus (S13a) permits

$$
\kappa=\frac{3}{22000000000006000}>0.
$$

The computation also verifies that the restriction of $H+\epsilon I$ to each two-dimensional response tangent space has one eigenvalue of each sign. The script [verify_switching_cone.py](reproduction/verify_switching_cone.py) and its full per-word output [switching_cone_checks.json](reproduction/switching_cone_checks.json) reproduce these finite algebraic statements. The general nonlinear and measure-theoretic conclusions follow from the proofs above, independently of this example.

## 12.11. A quantitative distinction from fixed-splitting NPH assumptions

The non-autonomous center-stable set theorem of Muşat and Boumal [28, Definitions 2.4 and 2.8, Theorems 2.10 and 2.14] allows the comparison linear maps to differ from the derivatives of the iteration maps. Consequently, absence of a common invariant splitting for the derivatives alone does not establish failure of its hypotheses. The following example addresses the permitted approximation quantitatively. It satisfies Theorem G2, but its prescribed sequence of complete sweeps cannot satisfy the fixed-splitting NPH conditions in any one fixed local $C^1$ coordinate chart. The statement concerns this sweep sequence; it does not exclude a further reduction using longer blocks or time-dependent coordinate changes.

**Proposition N1 (a fair exact-response system without a direct fixed-chart NPH representation).** Consider the analytic coercive potential

$$
\begin{aligned}
f(x_1,x_2,x_3)
={}&\frac14(x_1^4+x_2^4+x_3^4)
   +\frac12x_1^2+\frac12x_2^2+\frac32x_3^2\\
 &+2x_1x_2+x_1x_3+x_2x_3,
\end{aligned}
\tag{N1}
$$

and its exact scalar-coordinate minimization maps $T_1,T_2,T_3$. On the response graph $M_3$, define

$$
F_-=T_3\circ T_2\circ T_1|_{M_3},
\qquad
F_+=T_3\circ T_1\circ T_2|_{M_3}.
\tag{N2}
$$

For $k=0,1,\ldots$, use $F_+$ when $k$ is a perfect square and use $F_-$ otherwise. The corresponding coordinate schedule is prescribed, nonperiodic, and $6$-fair. The potential satisfies all hypotheses of Theorem G2 on the complete transition graph, and the origin is a strict saddle of index one. Nevertheless, the origin is not an NPH unstable fixed point, in the sense of Muşat--Boumal's Definition 2.8, of this sequence of sweep maps expressed in any single fixed local $C^1$ chart of $M_3$. This includes representations with arbitrary comparison linear maps satisfying their prescribed approximation bounds, not only representations using the exact derivatives.

*Proof.* We first verify the potential and compute the reduced derivatives. Its diagonal Hessian entries are

$$
3x_1^2+1,\qquad 3x_2^2+1,\qquad 3x_3^2+3,
$$

and its mixed entries are the nonzero constants $H_{12}=2$ and $H_{13}=H_{23}=1$. Every coordinate section is coercive and strictly convex. The quartic terms make the full potential coercive as well. Thus the global response-graph transversality condition (G2) holds for every transition. The origin is critical and has Hessian

$$
H=
\begin{pmatrix}
1&2&1\\
2&1&1\\
1&1&3
\end{pmatrix},
\qquad
\operatorname{spec}(H)=\{-1,\,3-\sqrt2,\,3+\sqrt2\}.
\tag{N3}
$$

In particular, its negative index is one.

The graph $M_3$ is given by

$$
x_3^3+3x_3+x_1+x_2=0.
$$

Let $\Gamma_3(y_1,y_2)$ be its global graph chart over $(x_1,x_2)$, so that

$$
P:=D\Gamma_3(0)=
\begin{pmatrix}
1&0\\
0&1\\
-1/3&-1/3
\end{pmatrix}.
$$

Each map in (N2) is a global diffeomorphism of $M_3$ by Lemma S4. At the origin, the individual update derivatives are $A_i=I-E_iH_{ii}^{-1}E_i^\top H$. In the graph coordinates $(y_1,y_2)$, direct multiplication gives

$$
B_-=
\begin{pmatrix}
1/3&-5/3\\
-1/3&11/3
\end{pmatrix},
\qquad
B_+=
\begin{pmatrix}
11/3&-1/3\\
-5/3&1/3
\end{pmatrix}.
\tag{N4}
$$

With

$$
S=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
$$

the common change of basis produces

$$
C_\pm=S^{-1}B_\pm S
=
\begin{pmatrix}
1&\pm1\\
\pm7/3&3
\end{pmatrix}.
\tag{N5}
$$

The basis is also adapted to the positive and negative directions of the restricted Hessian:

$$
S^\top P^\top HPS=\operatorname{diag}(14/3,-2).
$$

Both matrices in (N5) have trace $4$ and determinant $2/3$. Put

$$
r=\sqrt{10/3},\qquad
\alpha=2-r\in(0,1),\qquad
\beta=2+r>1.
\tag{N6}
$$

Their eigenvalues are $\alpha$ and $\beta$. Corresponding stable and unstable eigenvectors can be chosen as

$$
\begin{array}{ll}
s_+=(1,1-r)^\top,&u_+=(1,1+r)^\top,\\
s_-=(1,r-1)^\top,&u_-=(1,-1-r)^\top.
\end{array}
\tag{N7}
$$

For four nonzero vectors determining these lines, define

$$
J=
\left|
\frac{\det(s_+,s_-)\det(u_+,u_-)}
{\det(s_+,u_+)\det(s_-,u_-)}
\right|.
\tag{N8}
$$

This number is unchanged by a common invertible linear change of coordinates and by independent nonzero rescalings of the four vectors. Substitution of (N7) gives

$$
J=\frac{r^2-1}{r^2}=\frac7{10}.
\tag{N9}
$$

We next derive a necessary bound on this invariant from the NPH approximation conditions. Suppose, to the contrary, that some fixed local $C^1$ chart yields an NPH representation of the prescribed sweep sequence. Its derivative at the origin makes a common invertible change of coordinates on the two derivative matrices. Denote the resulting derivatives by $\widetilde C_+$ and $\widetilde C_-$. They retain the eigenvalues in (N6) and the invariant in (N9).

By Definition 2.8, after a finite initial prefix there are fixed complementary spaces $E^{cs}$ and $E^u$, fixed norms on those spaces, and comparison maps $L_k$ preserving both spaces. The bounds include

$$
\begin{gathered}
1\le\lambda_k<\mu_k,\qquad
\|L_k y\|\le\lambda_k\|y\|\quad(y\in E^{cs}),\\
\|L_k z\|\ge\mu_k\|z\|\quad(z\in E^u),\qquad
\delta_k:=\varepsilon_k/4<(\mu_k-\lambda_k)/16,\\
\|Dg_k(0)-L_k\|\le\delta_k,
\end{gathered}
\tag{N10}
$$

where the last inequality follows from their local small-Lipschitz bound, and the full-space norm is the max-norm induced by the two component norms. The remaining NPH non-summability condition will not be needed.

The unstable dimension cannot be two. Otherwise $E^u=\mathbb R^2$, and for a nonzero eigenvector $v$ of $Dg_k(0)$ with eigenvalue $\alpha<1$, (N10) would imply

$$
\alpha\|v\|=\|Dg_k(0)v\|
\ge(\mu_k-\delta_k)\|v\|>\|v\|,
$$

because $\mu_k-\delta_k>\lambda_k\ge1$. This is impossible. Since an NPH unstable fixed point requires a nonzero unstable space, both $E^{cs}$ and $E^u$ must be one-dimensional.

Choose a unit vector for each of their fixed norms. In this common basis the induced norm is the usual max-norm, and for any one occurrence of either sweep we may write

$$
L=\operatorname{diag}(a,b),\qquad
\widetilde C=L+E,\qquad
|a|\le\lambda,\quad |b|\ge\mu,\quad
\|E\|_\infty\le\delta<(\mu-\lambda)/16.
\tag{N11}
$$

Let $\Delta=\mu-\lambda>0$. The two disks with centers $a,b$ and radius $\delta$ are disjoint because

$$
|b-a|\ge |b|-|a|\ge\Delta>16\delta.
$$

Gershgorin localization, applied also to the homotopy $L+tE$ for $0\le t\le1$, shows that each of these disks contains exactly one eigenvalue of $\widetilde C$. The eigenvalue $\alpha<1$ cannot belong to the disk centered at $b$, whose points all have modulus at least $|b|-\delta\ge\mu-\delta>1$. Hence $\alpha$ belongs to the disk centered at $a$, and $\beta$ belongs to the disk centered at $b$. In particular $\beta\ge\mu-\delta$. Also, $b<0$ is impossible: its disk lies strictly in the left half-plane because $|b|>\delta$, whereas the eigenvalue $\beta$ assigned to that disk is positive.

Write a stable eigenvector in this basis as $(y,z)^\top$. The second row of its eigenvalue equation gives

$$
E_{21}y+(b+E_{22}-\alpha)z=0.
$$

Since

$$
|b+E_{22}-\alpha|
\ge\mu-\delta-\alpha
>\Delta-\delta,
$$

we obtain

$$
|z|
\le\frac{\delta}{\Delta-\delta}|y|
<\frac1{15}|y|.
\tag{N12}
$$

For an unstable eigenvector, the first row instead gives

$$
(a+E_{11}-\beta)y+E_{12}z=0.
$$

Using $\beta\ge\mu-\delta$ yields

$$
|\beta-a-E_{11}|\ge\Delta-2\delta,
\qquad
|y|\le\frac{\delta}{\Delta-2\delta}|z|
<\frac1{14}|z|.
\tag{N13}
$$

Both sweep types occur infinitely often, so choose one occurrence of each beyond the finite NPH prefix. Their comparison maps and constants may differ; the splitting and its unit basis remain the same. Equations (N12)--(N13) therefore allow simultaneous representatives

$$
\widetilde s_\pm=(1,\rho_\pm)^\top,\qquad
\widetilde u_\pm=(q_\pm,1)^\top,
\qquad
|\rho_\pm|<1/14,\quad |q_\pm|<1/14.
$$

Computing (N8) with these representatives forces

$$
\begin{aligned}
J
&=\left|
\frac{(\rho_--\rho_+)(q_+-q_-)}
{(1-\rho_+q_+)(1-\rho_-q_-)}
\right|\\
&\le
\frac{4(1/14)^2}{(1-(1/14)^2)^2}
=\frac{784}{38025}
<\frac7{10}.
\end{aligned}
\tag{N14}
$$

This contradicts the coordinate-invariant value (N9). Thus no fixed chart, fixed splitting, and fixed pair of norms can satisfy the necessary NPH conditions, even with comparison maps different from the derivatives.

Finally, the selected sweep types are nonperiodic: the $F_+$ occurrences are infinite, but the gaps between their indices tend to infinity along consecutive squares. An eventually periodic binary sequence with infinitely many occurrences of a symbol has bounded gaps for that symbol. Both sweep types occur infinitely often. Concatenating their coordinate words $213$ and $123$ is $6$-fair, since every window of six updates contains a full aligned three-coordinate sweep. If the coordinate sequence were eventually periodic, its aligned three-letter word sequence would also be eventually periodic, which has just been excluded. This completes the proof. $\square$

The example separates two specific sufficient-condition frameworks. The common quadratic decrement used in Theorem G2 holds for all complete update words here, while the fixed-splitting small-Lipschitz requirements fail for the displayed sequence of sweeps. In fact, the sweep maps are already diffeomorphisms of the same response graph, so the obstruction in Proposition N1 persists after the initial singular ambient geometry has been removed. It is a failure of the joint local NPH approximation conditions, not a failure of inverse-null propagation on that graph.

For the original individual coordinate maps, there is an additional elementary obstruction to applying an ambient inverse-null theorem: each $M_i$ has ambient measure zero, but $T_i^{-1}(M_i)=\mathbb R^3$. Here response-graph reduction and the first-projection argument supply the missing step before inverse-null globalization. Local Lipschitz graph descriptions, inverse-null globalization, and the treatment of nonisolated saddles are shared with the preceding non-autonomous theory; those conclusions alone do not distinguish Theorem G2. Proposition N1 establishes only the precise fixed-chart, per-sweep distinction stated above. It makes no assertion that longer blocking or time-dependent changes of coordinates could never yield a different representation to which that theory applies.


# 13. Reproducible exact finite checks

The general statements are proved above. The accompanying scripts check distinct implementation and boundary risks with rational arithmetic; finite tests do not establish the universal theorems.

The file `code/certified_equilibrium.py` uses Python's `fractions.Fraction` and integer-square-root enclosures. It implements the endpoint comparison, interval search and output certificate of Section 9. Its nine deterministic cases include a single player, multiple equilibria, heterogeneous discounts, equal endpoints with unequal costs, an identical-pair collision, very small and large rational data, and negative and zero autonomous drift. Every output passes the exact rational finite-cost and causal-regret enclosure checks. Floating-point numbers in `results/search_diagnostics.json` are display values only; no acceptance decision uses them. Running `python code/certified_equilibrium.py --output results/search_diagnostics.json` reproduces the report from this package directory.

The file `code/verify_landscape_reduction.py` checks 249 weighted-instance/target pairs and 47,344 indexed-subset branch comparisons for Section 10. It checks the exact correspondence, two symbolic identities, and nine rational inequalities supporting the interval estimates. Its output is `results/landscape_reduction_checks.json`. It is not a search over all SUBSET-SUM instances or a substitute for the reduction proof.

The file `code/verify_switching_cone.py` checks a rational three-block Hessian with one negative, one zero, and one positive eigenvalue. For all 150 complete words of length five it verifies the decrement kernel and a common positive lower bound on the complement of the kernel, bounds the product norm, and checks the positive-tilt inequality. The corresponding `results/switching_cone_checks.json` supplies exact matrix and bound data. This diagnostic targets the zero-mode and switching-word steps in Section 12.

The earlier spectral, branch, inertia, and divergence certificates described in Sections 6 and 8 remain separate fixed-instance checks. The new algorithms do not turn those finite certificates into a general executable enumerator for every parameter vector. The code requires only Python's standard library for certified search and SymPy for the symbolic reduction and matrix diagnostics.

# 14. Interpretation and limits

The sharp count, efficient approximation, and constrained-selection hardness answer different computational questions. Exponentially many equilibria do not prevent computing some approximate equilibrium in polynomial binary time. Conversely, a specified physically stable multiplier can encode an indexed subset sum. The latter reduction is weak: the explicit bandwidth and regret tolerance can be exponentially small in the input encoding length. It gives neither strong NP-hardness nor hardness at constant accuracy. NP and #P membership are asserted only for the displayed rational family, where a subset is a polynomial certificate; no such membership claim is made for arbitrary real algebraic equilibrium systems.

The approximation theorem measures unilateral regret per unit initial-state energy and allows every causal unilateral deviation. Its output is a rational stationary profile with finite discounted costs. It does not promise that the returned profile lies in a local-minimum basin, that the equilibrium minimizes the potential globally, or that its physical closed loop is stable when discounts are below one. The exact upcrossing theorem establishes the existence of a strict local minimum on the curve, including degenerate cases; a small-residual stopping rule alone does not identify such a root. The separately constrained family in Section 10 is physically stable because its target multiplier is $1/2$.

The general exact-block theorem has explicit hypotheses: equal block dimensions, positive-definite own-block Hessians everywhere, attainment of each block minimum, and invertibility of the mixed Hessian on each allowed source response graph. Its null exceptional set may depend on the entire prescribed schedule. Externally randomized full sweeps are covered by conditioning; arbitrary state-adaptive rules and i.i.d. single-coordinate sampling with unbounded revisit gaps are not. Analytic graph transversality can be weakened to one nonzero determinant witness per allowed graph, but the resulting statement retains only null-set avoidance. Proposition N1 excludes only the stated fixed-chart, per-sweep NPH representation; it does not establish impossibility of every further reduction. Convergence to a point additionally needs the compactness and critical-set assumptions stated in Corollary S2. A decreasing potential alone does not supply them.

The scalar game results concern stationary homogeneous linear profiles with strictly positive state and own-control costs. Arbitrary causal deviations are permitted in equilibrium verification, but arbitrary nonlinear equilibrium profiles are not enumerated. The conclusions do not automatically extend to vector states, cross-control costs, semidefinite state penalties, or affine tracking. The general block-potential theorem is a separate optimization result, not a claim that arbitrary matrix-valued LQ games have the required potential. All gain iterations are offline computations with known parameters, and do not certify the safety of applying intermediate trial gains to a physical trajectory.

The earlier inverse-response potential and fixed-cycle graph geometry are explicitly attributed. The general switching proof and the certified precision analysis are compared only with the retrieved source scope described in Section 1.1. In particular the unavailable full theorem of [23] prevents an exhaustive priority conclusion about best-response saddle avoidance. This manuscript is a research manuscript, not a claim of external peer review or journal acceptance.

# References

1. B. Nortmann, M. Sassano, and T. Mylvaganam. *Feedback Nash equilibria for scalar N-player linear quadratic dynamic games*. Automatica **174** (2025), 112133. [DOI: 10.1016/j.automatica.2025.112133](https://doi.org/10.1016/j.automatica.2025.112133). [Institutional full text](https://spiral.imperial.ac.uk/server/api/core/bitstreams/af3f8901-8d0b-43ef-8e5d-be51e6a1aa34/content).

2. C. Cavalagli, A. Bemporad, and M. Zanon. *Characterization and Computation of Feedback Nash Equilibria in Scalar Discounted N-Player Linear Quadratic Games*. IEEE Control Systems Letters **10** (2026), 919--924. [DOI: 10.1109/LCSYS.2026.3703771](https://doi.org/10.1109/LCSYS.2026.3703771). [Institutional record and full text](https://iris.imtlucca.it/handle/20.500.11771/44278).

3. G. Salizzoni, R. Ouhamma, and M. Kamgarpour. *Nash equilibria in scalar discrete-time linear quadratic games*. European Control Conference (2025). [DOI: 10.23919/ECC65951.2025.11187226](https://doi.org/10.23919/ECC65951.2025.11187226). [Author manuscript, arXiv:2410.12544v2](https://arxiv.org/abs/2410.12544v2).

4. C. Cavalagli, A. Bemporad, and M. Zanon. *On Two-Player Scalar Discounted Linear Quadratic Games*. [arXiv:2603.13122v3](https://arxiv.org/html/2603.13122v3), 2 October 2026. Research preprint.

5. J. C. Engwerda. *The solution set of the N-player scalar feedback Nash algebraic Riccati equations*. IEEE Transactions on Automatic Control **45**(12) (2000), 2363--2368. [DOI: 10.1109/9.895575](https://doi.org/10.1109/9.895575). Institutional bibliographic record checked; full proof unavailable in this comparison.

6. J. C. Engwerda. *Solving the scalar feedback Nash algebraic Riccati equations: an eigenvector approach*. IEEE Transactions on Automatic Control **48**(5) (2003). [DOI: 10.1109/TAC.2003.811266](https://doi.org/10.1109/TAC.2003.811266). Bibliographic citation located in later work; full proof unavailable in this comparison.

7. J. C. Engwerda. *A numerical algorithm to find all feedback Nash equilibria in scalar affine quadratic differential games*. IEEE Transactions on Automatic Control **60**(11) (2015), 3101--3106. [DOI: 10.1109/TAC.2015.2411914](https://doi.org/10.1109/TAC.2015.2411914). [Institutional abstract and metadata](https://research.tilburguniversity.edu/en/publications/a-numerical-algorithm-to-find-all-feedback-nash-equilibria-in-sca/); full proof unavailable in this comparison.

8. S. Huang, X. Yang, Y. Mu, and W. Mei. *On Finite-Horizon Approximation of an Infinite-Horizon Feedback Nash Equilibrium in Discrete-Time LQ Games*. [arXiv:2506.19565v5](https://arxiv.org/html/2506.19565v5), 24 September 2026. Research preprint.

9. S. Huang, X. Yang, Z. Cao, and W. Mei. *Linear-Quadratic Discrete-Time Dynamic Games with Unknown Dynamics*. [arXiv:2506.22073v1](https://arxiv.org/abs/2506.22073v1), 27 June 2025. Research preprint.

10. Korea Superintelligence Labs (release). *The exact three-player threshold for maximal multiplicity of feedback Nash equilibria in the symmetric scalar discounted linear-quadratic game*. [Research manuscript](https://ideosphere.ai/papers/symfne-oddn), version 1, 7 September 2026. This source is a research preprint, not a peer-reviewed benchmark.

11. *Global Learning and Sharp Attractor Bounds in Scalar Discounted Linear-Quadratic Games*. Unpublished research manuscript, 25 November 2026; no author identified in the version examined. The accompanying literature record identifies the exact text examined. This source is not a peer-reviewed benchmark.

12. B. Bilir and C. Chicone. *A generalization of the inertia theorem for quadratic matrix polynomials*. Linear Algebra and its Applications **280** (1998), 229--240. [DOI: 10.1016/S0024-3795(98)10035-6](https://doi.org/10.1016/S0024-3795(98)10035-6). Publisher abstract and author-attributed full-text transcription checked; a verified PDF was not obtained.

13. M. Voorneveld. *Best-response potential games*. Economics Letters **66**(3) (2000), 289--295. [DOI: 10.1016/S0165-1765(99)00196-2](https://doi.org/10.1016/S0165-1765(99)00196-2). The definition was also checked in the author's [institutional thesis, Chapter 7](https://research.tilburguniversity.edu/files/320704/voorneveld.pdf); complete journal text was not obtained.

14. Y. Zenou and J. Zhou. *Network Games Made Simple*. CEPR Discussion Paper DP17542, 28 September 2022. [DOI: 10.2139/ssrn.4225140](https://doi.org/10.2139/ssrn.4225140). [Original full manuscript](https://www.math-econ-code.org/_files/ugd/f3efc0_9d4e34d8c419403f92ca40eab8bf352c.pdf), Theorem 2, equation (10), and Section 3.3. Updated as *SET*, [25 September 2026 version](https://economics.yale.edu/sites/default/files/2026-09/Zenou%20and%20Zhou%20WP%20Sept%202026.pdf), Theorem 3, equation (23), and Section 3.4.2. Working-paper versions; no formal journal status is inferred.

15. S. Hosseinirad, G. Salizzoni, A. Alian Porzani, and M. Kamgarpour. *On Linear Quadratic Potential Games*. Automatica **183** (2026), 112643. [DOI: 10.1016/j.automatica.2025.112643](https://doi.org/10.1016/j.automatica.2025.112643). [Accepted author manuscript, arXiv:2305.13476v4](https://arxiv.org/html/2305.13476v4), 3 November 2025. The publisher's typeset PDF was not separately inspected.

16. M. K. Jensen. *Aggregative games and best-reply potentials*. Economic Theory **43** (2010), 45--66. [DOI: 10.1007/s00199-008-0419-8](https://doi.org/10.1007/s00199-008-0419-8). Publisher abstract and the author's correction notice checked; complete published and corrected proofs were not obtained.

17. J. J. Hopfield. *Neurons with graded response have collective computational properties like those of two-state neurons*. Proceedings of the National Academy of Sciences of the USA **81**(10) (1984), 3088--3092. [DOI: 10.1073/pnas.81.10.3088](https://doi.org/10.1073/pnas.81.10.3088). [Original journal text](https://redwood.berkeley.edu/wp-content/uploads/2018/08/hopfield84.pdf), equations (7)--(10).


18. Q. Li, Z. Zhu, and G. Tang. *Alternating Minimizations Converge to Second-Order Optimal Solutions*. Proceedings of the 36th International Conference on Machine Learning, PMLR **97** (2019), 3935--3943. [Official paper and full text](https://proceedings.mlr.press/v97/li19n.html). No DOI was verified for this source.

19. J. D. Lee, I. Panageas, G. Piliouras, M. Simchowitz, M. I. Jordan, and B. Recht. *First-order methods almost always avoid strict saddle points*. Mathematical Programming **176** (2019), 311--337. [DOI: 10.1007/s10107-019-01374-3](https://doi.org/10.1007/s10107-019-01374-3). [Author text](https://arxiv.org/abs/1710.07406), Sections 5.3--5.4 checked.

20. Z. Chen, Y. Li, and J. Lu. *On the Global Convergence of Randomized Coordinate Gradient Descent for Nonconvex Optimization*. SIAM Journal on Optimization **33**(2) (2023), 713--738. [DOI: 10.1137/21M1460375](https://doi.org/10.1137/21M1460375). [Author text](https://arxiv.org/abs/2101.01323).

21. Z. Chen, Y. Li, and Z. Li. *Randomized coordinate gradient descent almost surely escapes strict saddle points*. [arXiv:2508.07535v1](https://arxiv.org/abs/2508.07535), 2025. Author PDF version checked; Algorithm 1, Assumptions 1--2, and Theorem 1. Research preprint.

22. I. Panageas, G. Piliouras, and X. Wang. *First-order methods almost always avoid saddle points: The case of vanishing step-sizes*. Advances in Neural Information Processing Systems **32** (2019). [Official full text](https://proceedings.neurips.cc/paper/2019/file/3fb04953d95a94367bb133f862402bce-Paper.pdf), Theorem 4.1.

23. B. Swenson, R. Murray, S. Kar, and H. V. Poor. *Best-Response Dynamics in Continuous Potential Games: Non-Convergence to Saddle Points*. 52nd Asilomar Conference on Signals, Systems and Computers (2018), 310--315. [DOI: 10.1109/ACSSC.2018.8645541](https://doi.org/10.1109/ACSSC.2018.8645541). Institutional abstract and metadata checked; full theorem and time model unavailable in this comparison.

24. J. Engwerda. *A Numerical Algorithm to Calculate the Unique Feedback Nash Equilibrium in a Large Scalar LQ Differential Game*. Dynamic Games and Applications **7** (2017), 635--656. [DOI: 10.1007/s13235-016-0201-7](https://doi.org/10.1007/s13235-016-0201-7).

25. G. Berbeglia and G. Hahn. *Counting feasible solutions of the traveling salesman problem with pickups and deliveries is #P-complete*. Discrete Applied Mathematics **157**(11) (2009), 2541--2547. [DOI: 10.1016/j.dam.2009.03.003](https://doi.org/10.1016/j.dam.2009.03.003). Theorem 4 on #SUBSET-SUM checked in indexed author text; publisher metadata checked, publisher PDF not obtained.

26. Y. Chao and J. Etesami. *Global Convergence to Nash Equilibrium in Nonconvex General-Sum Games under the n-Sided PL Condition*. [arXiv:2602.11835v1](https://arxiv.org/abs/2602.11835), 2026. Author manuscript identifying AAMAS 2026; no conference DOI verified here.

27. *Almost-everywhere saddle avoidance under cyclic exact best response*. Unpublished research note, November 2026; no author identified in the version examined. Fixed-cycle response-graph and Gauss--Seidel argument. This source is a predecessor, not a peer-reviewed benchmark.

28. A.-A. Muşat and N. Boumal. *A non-autonomous center-stable set theorem for saddle avoidance in optimization*. [arXiv:2603.02782v2](https://arxiv.org/abs/2603.02782v2), May 2026. Research preprint; Definitions 2.4--2.8 and Theorems 2.10 and 2.14 checked in the author PDF.
