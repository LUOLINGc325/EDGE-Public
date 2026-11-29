# Thermodynamic completeness and retention limits of one-species chemical memories

## Exact realizations, arbitrary memory geometry, and a sharp state–barrier frontier

Research manuscript, 29 November 2026. Developed through a collaborative multi-model research process. No external peer review or proof-assistant verification is claimed.

### Abstract

Thermodynamic bounds restrict where chemical steady states may lie, but do not by themselves determine which configurations can coexist or how robust their separation can be. We solve three complementary design problems for one internal species with reversible unit-step mass-action channels coupled to two fixed reservoirs. First, for a fixed polynomial drift, reaction order and clock, explicit coefficient recurrences give all realizations and their common extrema of traffic, local jump noise, macroscopic steady-state dissipation and adjacent escape barriers. The exact chemical master equations share the same finite-volume drift. We retain the sharp catalytic-order-five three-state threshold $b/a>27/2$ and an exact finite-volume counterexample to unrestricted hitting-time monotonicity. Second, allowing arbitrary finite catalytic order, we prove a power-substitution equivalence for complete realization sets. It gives exact prescribed-root budgets, a constructive completeness theorem for every alternating set of simple positive roots strictly inside the reservoir window, and a sharp geometric capacity law with positive logarithmic clearance. Thus a fixed nonzero affinity imposes no bound on the raw number of deterministic stable states if catalytic order is unrestricted. Third, this unlimited count has a sharp retention cost. The supremum $H_r(a,b)$ of the minimum of all adjacent bidirectional quasipotential barriers is a unique scalar shooting value, approached by thermodynamically legal finite networks but never attained. Writing $I=a+b-2(b-a)/\log(b/a)$, we prove $I/r< H_r< I/(r-1)$ and $(r-1)H_r\to I$. The two-state limiting separator is the logarithmic mean. Finally, a necessary and sufficient discrete-concavity criterion yields exact finite-volume discounted-residence ordering under common birth/death increments; a nonincreasing microscopic drift is sufficient at every discount. A certified counterexample separates this ordering from all-time survival ordering. The results distinguish deterministic capacity, large-volume barriers and finite-volume reliability; they do not assume a fixed-order or bimolecular implementation of the all-order optimum.

### Reading map and resource constraints

Sections 1–12 retain the preceding manuscript's fixed-drift realization theory, saturated-degree budgets, order-five threshold and counterexample. Sections 13–15 add, respectively, all-order thermodynamic completeness, the sharp state–barrier frontier, and conditional exact finite-volume reliability results. These are different optimization problems: fixed-drift results keep the deterministic clock; all-order results vary the drift and reaction degree while keeping the two absolute reservoir concentrations fixed. Common rate rescaling does not change a quasipotential barrier, but changes physical holding times.

The inherited numerical records in Section 11 are identified as such. This continuation separately reruns the exact order-five and finite-volume counterexample certificates, and provides new rational power-lift and finite-chain certificates plus explicitly labeled floating-point frontier illustrations. Scientific proofs are included below; finite computation does not replace them.

## 1. Question, model and relation to prior work

The inverse question is deliberately stricter than asking whether a stationary concentration is thermodynamically allowed: after fixing the entire function $f$, which chemical realizations remain possible, and can one realization optimize the noise and retention of all its stable states at once? The relevant comparison keeps the coefficient of the highest power fixed. A uniform slowing of the system is therefore not an admissible way to reduce dissipation.

Thermodynamic bounds on stationary concentrations and reaction affinities are available for much more general reaction networks [1]. Drift-preserving noise control, including changes in stochastic switching, is already known [2]. Related fluctuation-response inequalities apply to the same single-species unit-step channel class [3]. Dynamically equivalent reaction realizations can be represented by linear inequalities [4,5]. Moreover, the coordinate-lattice property of the inequalities below is a special case of the established theory of distributive polyhedra [6], and general two-variable linear inequalities have existing algorithms [7]. Our contribution is the exact constrained chemical realization problem and its common sharp physical endpoints, with explicit formulas for this chain of coefficient constraints. We do not claim a new general theory of lattices, linear programming, or noise control.

The root-budget and capacity results must also be distinguished from prior work. One-species multistationarity classification is known [8], arbitrary prescribed-root constructions occur in multisite phosphorylation [9], and the three-root Schlögl driving expression is explicit in Smith [10]. We recover that three-root expression and extend the constrained characterization to arbitrary saturated degree and separation budgets. Section 9 then treats a genuinely different optimization: the drift is allowed to vary while the maximum catalytic order and reservoir window stay fixed. Its threshold $27/2$ is not a claim about a prescribed drift or a universal bound for general biochemical networks. Standard stochastic thermodynamics supplies the interpretation of jump-process quasipotentials and channel-resolved entropy production [11]; our exit argument is included to specify exactly which lifetime claim is justified.

### 1.1 Physical normalization

Concentration is measured relative to a fixed standard concentration, and time is measured in a fixed unit. Thus $x,a,b$ below are dimensionless concentrations, and the numerical coefficient vector of $f$ fixes the time scale. Fix an integer $m\geq0$ and two effective reservoir concentrations

$$
0< a< b< \infty.
\tag{1.1}
$$

The reservoir chemical-potential difference is $k_BT\log(b/a)$ per molecule, after incorporating fixed standard chemical potentials. It is a driving affinity, not the entropy produced per switch or per unit time.

For each $i=0,\ldots,m$, the permitted reversible reactions are

$$
iX+A\rightleftharpoons(i+1)X,
\qquad iX+B\rightleftharpoons(i+1)X.
\tag{1.2}
$$

Let $k_i^a,k_i^b\geq0$ be their reverse coefficients. Their forward coefficients are respectively $a k_i^a$ and $b k_i^b$. A zero coefficient removes the entire reversible channel; it does not introduce an irreversible reaction. Every occupied channel has finite positive forward and reverse rate coefficients. High-order reactions are interpreted as the stated ideal mass-action model. No reduction to a bimolecular enzyme mechanism, or experimental implementation, is asserted.

Define

$$
c_i=k_i^a+k_i^b,
\qquad \alpha_i=a k_i^a+b k_i^b,
\qquad Q_c(x)=\sum_{i=0}^{m}c_i x^i.
\tag{1.3}
$$

The birth and death density functions and the deterministic drift are

$$
b_c(x)=\sum_{i=0}^{m}\alpha_i x^i,
\qquad d_c(x)=xQ_c(x),
\qquad f(x)=b_c(x)-d_c(x).
\tag{1.4}
$$

Our input is an arbitrary real polynomial

$$
f(x)=\sum_{i=0}^{m+1} f_i x^i,
\qquad f_0>0,\qquad f_{m+1}=-\lambda< 0.
\tag{1.5}
$$

No sign condition on an intermediate coefficient, and no assumption on the number of positive roots, is imposed.

### 1.2 The complete realization set

Set $c_{-1}=0$. Coefficient comparison in (1.4) is equivalent to

$$
c_m=\lambda,
\qquad \alpha_i=f_i+c_{i-1}\quad(0\leq i\leq m).
\tag{1.6}
$$

Consequently the full set of aggregate realizations in the fixed channel family is

$$
\mathcal C(f;a,b)=
\left\{c\in[0,\infty)^{m+1}:c_m=\lambda,
\quad ac_i\leq f_i+c_{i-1}\leq bc_i\quad(0\leq i\leq m)\right\}.
\tag{1.7}
$$

This description is exact in both directions. For every $c\in\mathcal C$, the unique split into the two fixed reservoirs is

$$
k_i^a=\frac{bc_i-\alpha_i}{b-a},
\qquad k_i^b=\frac{\alpha_i-ac_i}{b-a}.
\tag{1.8}
$$

Both rates are nonnegative, and substituting them into (1.3) recovers $c_i,\alpha_i$. If $c_i=0$, (1.7) forces $\alpha_i=0$, so both channels are absent. In particular $c_0\geq f_0/b>0$ and $\alpha_0=f_0>0$.

“All realizations” in this paper means (1.2) with these fixed reservoirs, orders and drift. Adding other species, reaction orders, or jumps of size different from one creates a different problem.

## 2. Exact realizability and the greatest traffic

Define untruncated upper sequences

$$
U_{-1}=0,
\qquad U_i=\frac{f_i+U_{i-1}}a\quad(0\leq i\leq m),
\tag{2.1}
$$

$$
V_m=\lambda,
\qquad V_{i-1}=bV_i-f_i\quad(m\geq i\geq0).
\tag{2.2}
$$

The term $V_{-1}$ is included.

**Theorem 2.1 (complete feasibility test and greatest realization).** The set $\mathcal C(f;a,b)$ is nonempty if and only if

$$
U_i\geq0\ (0\leq i\leq m),\qquad
V_i\geq0\ (-1\leq i\leq m),\qquad U_m\geq\lambda.
\tag{2.3}
$$

When it is nonempty, its unique coordinatewise greatest element is

$$
c_i^+=\min\{U_i,V_i\}.
\tag{2.4}
$$

Thus every feasible $c$ satisfies $c_i\leq c_i^+$ for every $i$, and all these upper bounds are attained by one realization.

### Proof of Theorem 2.1

For a feasible $c$, the left inequality in (1.7) implies $c_i\leq(f_i+c_{i-1})/a$. Starting from $c_{-1}=0$ gives $c_i\leq U_i$ by forward induction. The right inequality gives $c_{i-1}\leq bc_i-f_i$. Starting from $c_m=\lambda$ gives $c_i\leq V_i$ by backward induction, including $i=-1$. Nonnegativity and $c_m=\lambda$ prove (2.3).

Conversely assume (2.3). Extend (2.4) by $c_{-1}^+=\min(0,V_{-1})=0$. Then $c^+\geq0$ and $c_m^+=\min(U_m,\lambda)=\lambda$. The recurrences give

$$
f_i+U_{i-1}=aU_i,
\qquad f_i+V_{i-1}=bV_i.
$$

Since $U_i,V_i\geq0$ and $a\leq b$,

$$
a\min(U_i,V_i)
\leq\min(aU_i,bV_i)
=f_i+\min(U_{i-1},V_{i-1})
\leq b\min(U_i,V_i).
\tag{2.5}
$$

This proves all constraints (1.7). The already proved upper bounds show that $c^+$ dominates every feasible vector. Uniqueness follows. $\square$

For a symmetric coefficient test, write

$$
P_k(t)=\sum_{j=0}^{k} f_jt^j,
\qquad S_k(t)=\sum_{j=k}^{m+1}f_jt^{j-k}.
\tag{2.6}
$$

**Corollary 2.2 (prefix and suffix test).** Realizability is equivalent to the finite list

$$
P_k(a)\geq0,
\qquad S_k(b)\leq0
\qquad(0\leq k\leq m+1).
\tag{2.7}
$$

Indeed $U_i=a^{-i-1}P_i(a)$ and $V_i=-S_{i+1}(b)$, including $V_{-1}=-f(b)$. Also $U_m\geq\lambda$ is equivalent to $f(a)\geq0$. The two endpoint signs $f(a)\geq0$, $f(b)\leq0$ alone do not replace the intermediate conditions.

## 3. The least traffic, lattice structure and implementation

Define truncated lower sequences

$$
L_{-1}=0,
\qquad L_i=\max\left\{0,\frac{f_i+L_{i-1}}b\right\},
\tag{3.1}
$$

$$
R_m=\lambda,
\qquad R_{i-1}=\max\{0,aR_i-f_i\}.
\tag{3.2}
$$

The forward range is $0\leq i\leq m$ and the backward range is $m\geq i\geq0$.

**Theorem 3.1 (least realization).** If $\mathcal C$ is nonempty, its unique coordinatewise least element is

$$
c_i^-=\max\{L_i,R_i\}.
\tag{3.3}
$$

### Proof of Theorem 3.1

Every feasible $c$ satisfies

$$
c_i\geq\max\{0,(f_i+c_{i-1})/b\},
\qquad c_{i-1}\geq\max\{0,ac_i-f_i\}.
$$

Forward and backward induction therefore give $c\geq L,R$. In particular $L_m\leq\lambda$ and $R_{-1}=0$. Extend (3.3) to $i=-1$ by the same maximum formula. Then $c^-_{-1}=0$, $c^-_m=\lambda$, and all entries are nonnegative.

For the upper constraint $f_i+c^-_{i-1}\leq bc^-_i$, first suppose the maximum at $i-1$ is $L_{i-1}$. Then $f_i+L_{i-1}\leq bL_i\leq bc^-_i$. If instead it is $R_{i-1}>0$, (3.2) gives $f_i+R_{i-1}=aR_i\leq bc^-_i$. When it is $R_{i-1}=0$, the $L$ branch also applies because $L_{i-1}=0$.

For the lower constraint, equivalently $ac^-_i-f_i\leq c^-_{i-1}$, the $R_i$ branch follows immediately from (3.2). On the $L_i>0$ branch, $bL_i=f_i+L_{i-1}$ and hence $aL_i-f_i\leq L_{i-1}\leq c^-_{i-1}$. If $L_i=0$ is maximal, then $R_i=0$ and the $R$ branch applies. Ties and zero truncations are covered. Thus $c^-$ is feasible, and the universal lower bounds prove its least property and uniqueness. $\square$

**Proposition 3.2 (structure of the realization set).** A nonempty $\mathcal C$ is a compact convex polytope, closed under coordinatewise minimum and maximum. It generally is not the entire box $[c^-,c^+]$.

### Proof of Proposition 3.2

The defining constraints are linear and closed, and $0\leq c_i\leq U_i$ bounds every coordinate. This proves compactness and convexity. For a coordinatewise maximum of two feasible vectors, choose the vector attaining the current coordinate to check the lower inequality, and the vector attaining the preceding coordinate to check the upper inequality. For a coordinatewise minimum, reverse those choices. The fixed endpoints are preserved. This direct argument is also the applicable specialization of distributive-polyhedron theory [6].

For a strict example of the final qualification, take

$$
f(x)=6-11x+6x^2-x^3,\qquad a=1/2,\quad b=7.
\tag{3.4}
$$

The formulas give $c^-=(11,0,1)$ and $c^+=(12,1,1)$. The vector $(11,1,1)$ lies between them but violates the order-one constraint: $\alpha_1=f_1+c_0=0< ac_1=1/2$. $\square$

A common interpolation $c^\theta=(1-\theta)c^-+\theta c^+$, $0\leq\theta\leq1$, is feasible by convexity. All recurrences require $O(m)$ real arithmetic and comparison operations. This is an arithmetic-operation statement, not a linear bit-complexity claim for arbitrary rational inputs.

The case $m=0$ is included: the sole candidate is $c_0=\lambda$, feasible exactly when $a\lambda\leq f_0\leq b\lambda$. The strict inequality $a< b$ is needed for the two-reservoir split; its zero-width limit is a separate equilibrium problem.

## 4. Exact finite-volume chemical master equations

For a volume parameter $\Omega>0$ and integer population $n\geq0$, put

$$
h_k^\Omega(n)=\frac{(n)_k}{\Omega^k},\qquad h_0^\Omega(n)=1,
\tag{4.1}
$$

where $(n)_k=n(n-1)\cdots(n-k+1)$ and $(n)_k=0$ for $k>n$. Standard rate conventions absorb the factorial constants of identical reactants into the kinetic coefficients. The exact mass-action birth and death rates are

$$
\beta_c^\Omega(n)=\Omega\sum_{i=0}^{m}\alpha_i h_i^\Omega(n),
\qquad
\delta_c^\Omega(n)=\Omega\sum_{i=0}^{m}c_i h_{i+1}^\Omega(n).
\tag{4.2}
$$

The generator on a test function $\phi$ is

$$
\mathcal L_c^\Omega\phi(n)=
\beta_c^\Omega(n)[\phi(n+1)-\phi(n)]
+\delta_c^\Omega(n)[\phi(n-1)-\phi(n)],
\tag{4.3}
$$

with the death term zero at $n=0$. Birth is strictly positive everywhere and death is strictly positive for $n\geq1$, since $\alpha_0=f_0>0$ and $c_0>0$.

**Theorem 4.1 (same microscopic drift, sharp microscopic noise).** Every realization of $f$ has exactly the same instantaneous population drift,

$$
\beta_c^\Omega(n)-\delta_c^\Omega(n)
=\Omega\sum_{j=0}^{m+1}f_j h_j^\Omega(n).
\tag{4.4}
$$

If $c\leq\widetilde c$ are two realizations, then

$$
\beta_{\widetilde c}^\Omega(n)-\beta_c^\Omega(n)
=\delta_{\widetilde c}^\Omega(n)-\delta_c^\Omega(n)
=q^\Omega(n):=\Omega\sum_{i=0}^{m}(\widetilde c_i-c_i)h_{i+1}^\Omega(n)\geq0.
\tag{4.5}
$$

Consequently $c^-$ and $c^+$ simultaneously minimize and maximize the concentration quadratic-variation rate $(\beta_c^\Omega+\delta_c^\Omega)/\Omega^2$ at every integer state and every positive volume.

### Proof of Theorem 4.1

Substitute $\alpha_i=f_i+c_{i-1}$ into (4.2). The two sums in $c_{i-1}$ cancel after shifting the index; the remaining highest coefficient is $-c_m=f_{m+1}$. This proves (4.4). For two realizations, $\widetilde\alpha_i-\alpha_i=\widetilde c_{i-1}-c_{i-1}$, with zero differences at indices $-1$ and $m$. The same index shift gives (4.5). Falling factorials are nonnegative for integer $n$, proving the order. Applying (4.5) to $c^-\leq c\leq c^+$ proves the simultaneous extremes. $\square$

For $n\geq1$ the generator difference is exactly

$$
(\mathcal L_{\widetilde c}^\Omega-\mathcal L_c^\Omega)\phi(n)
=q^\Omega(n)[\phi(n+1)+\phi(n-1)-2\phi(n)].
\tag{4.6}
$$

At $n=0$, $q^\Omega(0)=0$. Thus convex discrete test functions have nonnegative generator difference. We do not infer a general process convex order from this local identity. Likewise identical instantaneous drifts do not imply identical mean population trajectories: the distributions entering the expectation of the nonlinear drift can differ. Drift-preserving symmetric noise is a known mechanism [2]; the new constrained endpoints select its extreme admissible amounts within (1.2).

### 4.1 Existence and stationary weights

For fixed $\Omega$, (4.4) is a polynomial in $n$ with negative leading coefficient. It is therefore bounded above by a finite constant $C$. Stop the process when it first reaches an integer $M>n_0$. Dynkin's formula on the finite stopped chain gives

$$
\mathbb E_{n_0}N_{t\wedge\tau_M}\leq n_0+Ct
$$

after replacing $C$ by a nonnegative upper bound. Hence $\Pr(\tau_M\leq t)\leq(n_0+Ct)/M$. Explosion would require leaving every finite set, since rates on each finite set are bounded. Letting $M\to\infty$ proves nonexplosion.

Define $w_0=1$ and

$$
\frac{w_{n+1}}{w_n}=\frac{\beta_c^\Omega(n)}{\delta_c^\Omega(n+1)}.
\tag{4.7}
$$

The numerator has degree $m$ and positive leading coefficient, while the denominator has degree $m+1$ and positive leading coefficient. Thus the ratio is at most $K/(n+1)$ for all sufficiently large $n$, for some finite $K$. The sum of the weights and all their polynomial moments are finite. The normalized weights satisfy detailed balance for the aggregate birth-death chain and give its unique stationary distribution. Nonexplosion justifies the conservative chain to which this standard detailed-balance construction applies. This aggregate reversibility does not set the physical entropy production of the resolved reservoir channels to zero.

## 5. Macroscopic noise and reservoir-resolved dissipation

The macroscopic local noise intensity is

$$
\mathcal A_c(x)=b_c(x)+d_c(x)=f(x)+2xQ_c(x).
\tag{5.1}
$$

All rates $b_c(x),d_c(x)$ are positive for $x>0$. The nonnegative coefficient order yields

$$
Q_{c^-}(x)\leq Q_c(x)\leq Q_{c^+}(x),
\qquad
\mathcal A_{c^-}(x)\leq\mathcal A_c(x)\leq\mathcal A_{c^+}(x)
\quad(x>0).
\tag{5.2}
$$

If a realization differs from an endpoint, the respective inequality is strict for every $x>0$: a nonzero polynomial with nonnegative coefficients is positive on the positive half-line.

At a hyperbolic stable equilibrium $s$, let $\kappa=-f'(s)>0$. The associated linear-noise Ornstein-Uhlenbeck model is

$$
dY=-\kappa Y\,dt+\sqrt{\mathcal A_c(s)}\,dW.
$$

Its stationary variance, obtained from $d\mathbb E Y^2/dt=-2\kappa\mathbb E Y^2+\mathcal A_c(s)$, is

$$
v_c(s)=\frac{\mathcal A_c(s)}{2\kappa}
=\frac{sQ_c(s)}\kappa.
\tag{5.3}
$$

This is the local linear-noise variance for the rescaled concentration fluctuation $\sqrt\Omega(N/\Omega-s)$, not the exact variance of the full finite-volume stationary distribution. The deterministic relaxation rate $\kappa$ is fixed for all realizations.

### 5.1 One physical thermodynamic convention

For reservoir $z\in\{a,b\}$, the macroscopic net production current is

$$
J_z(x)=(z-x)\sum_i k_i^z x^i.
\tag{5.4}
$$

The macroscopic entropy-production density, divided by $k_B$ and expressed in the concentration and time units fixed in Section 1.1, is

$$
\sigma_c(x)=J_a(x)\log(a/x)+J_b(x)\log(b/x).
\tag{5.5}
$$

This sums the resolved reversible reaction currents and their affinities; every individual contribution $(z-x)k_i^z x^i\log(z/x)$ is nonnegative. It is not the entropy production assigned after concealing the reservoir label.

The same convention is consistent with the exact master equation. For an occupied order-$i$ channel and $n\geq i$,

$$
\frac{\beta_{i,z}^\Omega(n)}{\delta_{i,z}^\Omega(n+1)}
=\frac{z\Omega}{n+1},
\tag{5.6}
$$

because $(n+1)_{i+1}=(n+1)(n)_i$. Its logarithm equals $\log z-\log((n+1)/\Omega)$: the reservoir term minus the discrete ideal-mixing chemical potential. Whenever occupied channels from both reservoirs share a population edge, the difference between their logarithmic rate ratios, with the $b$-channel first, is $\log(b/a)$, independently of their reaction orders.

**Theorem 5.1 (all steady-state dissipations have the same extremizers).** For every deterministic steady state $s>0$ of $f$,

$$
\sigma_c(s)=
\log(b/a)\frac{(b-s)(s-a)}{b-a}\,Q_c(s).
\tag{5.7}
$$

Every such $s$ lies in $[a,b]$. Therefore $c^-$ simultaneously minimizes and $c^+$ simultaneously maximizes (5.7) at every deterministic steady state. At an interior steady state the optimum is strict for any distinct realization. Stability is not required for the identity.

### Proof of Theorem 5.1

For $0< x< a$, every occupied summand $x^i(\alpha_i-xc_i)$ with $c_i>0$ is positive by (1.7); for $x>b$ each is negative. Since $c_0>0$, at least one summand is present. Thus a positive root lies in $[a,b]$. At a root, $\sum_i\alpha_i s^i=sQ_c(s)$. From (1.8),

$$
\sum_i k_i^b s^i=\frac{(s-a)Q_c(s)}{b-a},
\qquad
J_b(s)=\frac{(b-s)(s-a)Q_c(s)}{b-a}.
$$

Also $J_a(s)=-J_b(s)$. Substitution in (5.5) gives (5.7). Its coefficient of $Q_c(s)$ is nonnegative on $[a,b]$ and positive in the interior. Equation (5.2) proves the result. $\square$

At a hyperbolic stable equilibrium $s$, combining (5.3) and (5.7) gives the exact relation within the local linear-noise description

$$
\sigma_c(s)=
\log(b/a)\frac{(b-s)(s-a)}{(b-a)s}\,\kappa v_c(s).
\tag{5.8}
$$

The physical statement is conditional on fixed $f,a,b$ and this channel family: removing avoidable traffic improves local quietness and steady-state dissipation together. It does not assert a universal absence of thermodynamic trade-offs. In particular (5.7) is a macroscopic steady-state density, not the finite-volume stationary-distribution average of microscopic entropy production.

## 6. Common extrema of all adjacent-well barriers

Let $s< u$ be consecutive positive roots with $s$ stable and $f< 0$ on $(s,u)$. The rightward jump-process barrier is

$$
H_c(s,u)=\int_s^u\log\frac{d_c(x)}{b_c(x)}\,dx.
\tag{6.1}
$$

If $\ell< s$ are consecutive roots with $s$ stable and $f>0$ on $(\ell,s)$, the leftward barrier is

$$
H_c(s,\ell)=\int_\ell^s\log\frac{b_c(x)}{d_c(x)}\,dx.
\tag{6.2}
$$

The rates are positive on these compact positive intervals, so the integrals are finite and positive. The same definitions apply to explicitly chosen interior absorbing thresholds, with their different stopping interpretation stated.

**Theorem 6.1 (simultaneous barrier endpoints).** The least-traffic realization $c^-$ maximizes every barrier (6.1) and (6.2) simultaneously over $\mathcal C$. The greatest realization $c^+$ minimizes every such barrier simultaneously. Whenever the relevant interval has positive length, either endpoint is the unique optimizer of that barrier unless the realization set is a singleton.

### Proof of Theorem 6.1

Fix a concentration and put $D=d_c(x)>0$, so $b_c(x)=D+f(x)>0$. On an interval where $f< 0$,

$$
\frac{\partial}{\partial D}\log\frac{D}{D+f}
=\frac{f}{D(D+f)}< 0.
\tag{6.3}
$$

On an interval where $f>0$,

$$
\frac{\partial}{\partial D}\log\frac{D+f}{D}
=-\frac{f}{D(D+f)}< 0.
\tag{6.4}
$$

For any other realization, $d_{c^-}(x)\leq d_c(x)\leq d_{c^+}(x)$ at every positive $x$. These inequalities are strict throughout the positive half-line if the corresponding coefficient vectors differ. Integrating (6.3) or (6.4) proves the simultaneous bounds and strictness. $\square$

This common optimization is a consequence of a single traffic order; the number of wells does not represent a corresponding number of independent mathematical mechanisms. The complete drift, stable-state locations and deterministic relaxation rates remain fixed throughout the comparison.

## 7. A precise compact-basin lifetime theorem

We now justify the lifetime interpretation directly for the exact jump process. Fix

$$
0< \ell< s< u< \infty,
\quad f(s)=0,\quad f'(s)< 0,
\quad f>0\text{ on }(\ell,s),\quad f< 0\text{ on }(s,u).
\tag{7.1}
$$

The boundaries can be the adjacent unstable roots of an interior stable state, or explicitly chosen interior thresholds. Let

$$
A_\Omega=\lceil\Omega\ell\rceil,
\quad B_\Omega=\lfloor\Omega u\rfloor,
\quad i_\Omega=\operatorname{round}(\Omega s),
$$

and let $\tau_\Omega$ be the first hit of either integer boundary by the chain (4.2), started at $i_\Omega$. All parameters and thresholds stay fixed as $\Omega\to\infty$. Set

$$
V_c(x)=\int_s^x\log\frac{d_c(y)}{b_c(y)}\,dy,
\quad H_L=V_c(\ell),\quad H_R=V_c(u).
\tag{7.2}
$$

Both barriers are positive. The potential is nonnegative on $[\ell,u]$, with its unique minimum zero at $s$.

**Theorem 7.1 (exact-CME exit exponent).** Under (7.1),

$$
\log\mathbb E_{i_\Omega}\tau_\Omega
=\Omega\min\{H_L,H_R\}+O(\log\Omega).
\tag{7.3}
$$

In particular the limit of $\Omega^{-1}\log\mathbb E\tau_\Omega$ equals the smaller barrier. If merely $i_\Omega/\Omega\to s$, the same limit holds, without the asserted logarithmic remainder. This is a classical type of one-dimensional escape result; the following proof fixes the exact rate model and avoids treating a diffusion truncation as exact.

### 7.1 Exact finite-chain occupation formula

For a fixed sufficiently large volume, abbreviate the integer boundaries by $A< B$ and the interior start by $i$, with $A< i< B$. In (7.4), use the original rates $\beta_n,\delta_n$ from (4.2), before imposing absorption at the boundaries. Define positive weights with $w_i=1$ and

$$
\frac{w_{n+1}}{w_n}=\frac{\beta_n}{\delta_{n+1}},
\quad k_n=w_n\beta_n=w_{n+1}\delta_{n+1},
\quad r_n=k_n^{-1},
\quad \mathcal R(p,q)=\sum_{n=p}^{q-1}r_n.
\tag{7.4}
$$

For interior $i,j$, the expected occupation time of $j$ before absorption is

$$
G(i,j)=w_j\frac{
\mathcal R(A,\min\{i,j\})\mathcal R(\max\{i,j\},B)}{
\mathcal R(A,B)}.
\tag{7.5}
$$

To verify this, hold the weights fixed and write $h(n)=G(n,j)/w_j$ and $F_n=k_n[h(n+1)-h(n)]$. The flux equals $\mathcal R(j,B)/\mathcal R(A,B)$ to the left of $j$ and $-\mathcal R(A,j)/\mathcal R(A,B)$ to the right, so $F_n-F_{n-1}=-\mathbf1_{\{n=j\}}$. Since $w_n\mathcal Lh(n)=F_n-F_{n-1}$, we obtain $\mathcal L G(n,j)=(w_j/w_n)(F_n-F_{n-1})=-\mathbf1_{\{n=j\}}$, with zero boundary values. First-step conditioning gives the same equation for the expected occupation time. Absorption has finite mean: from every state a path of at most $B-A$ jumps reaches a boundary with a uniformly positive probability, while holding rates have a positive minimum on the finite set. Uniqueness follows from the finite maximum principle, since a harmonic interior extremum propagates to the zero boundary. This proves (7.5).

Summing occupations gives the exact sandwich

$$
G(i,i)\leq\mathbb E_i\tau\leq
G(i,i)\sum_{j=A+1}^{B-1}w_j,
\qquad
G(i,i)=\frac{\mathcal R(A,i)\mathcal R(i,B)}{\mathcal R(A,B)}.
\tag{7.6}
$$

Indeed each resistance factor in (7.5) is at most its corresponding diagonal factor, so $G(i,j)\leq w_jG(i,i)$.

### 7.2 Uniform asymptotics of the exact rates

On a fixed compact positive interval containing $[\ell,u]$, the finite-product identity

$$
\frac{(n)_k}{\Omega^k}
=\prod_{r=0}^{k-1}\left(\frac n\Omega-\frac r\Omega\right)
$$

implies that the polynomial extensions of $\beta_n/\Omega$ and $\delta_n/\Omega$ differ from $b_c$ and $d_c$ by $O(\Omega^{-1})$ in the $C^1$ norm. Positivity gives uniform lower bounds for these functions for large $\Omega$. Thus, uniformly over the edges,

$$
\log\frac{\beta_n}{\delta_{n+1}}
=-V_c'(n/\Omega)+O(\Omega^{-1}).
\tag{7.7}
$$

The denominator shift by one lattice unit contributes another $O(\Omega^{-1})$, not a new macroscopic potential. Summing (7.7), using the bounded derivative of $V_c'$, yields the uniform Riemann-sum estimate

$$
\log w_n=-\Omega[V_c(n/\Omega)-V_c(i/\Omega)]+O(1).
\tag{7.8}
$$

There are $O(\Omega)$ terms with error $O(\Omega^{-1})$, which explains the uniform $O(1)$ remainder. Likewise

$$
\log r_n=\Omega[V_c(n/\Omega)-V_c(i/\Omega)]-\log\Omega+O(1).
\tag{7.9}
$$

The left resistance sum has its largest exponential contribution near $\ell$; the right sum has its largest near $u$. Retaining the boundary-nearest edge gives a lower bound, and multiplying the largest term by the $O(\Omega)$ number of edges gives an upper bound. Consequently

$$
\log\mathcal R(A,i)=\Omega[H_L-V_c(i/\Omega)]+O(\log\Omega),
$$
$$
\log\mathcal R(i,B)=\Omega[H_R-V_c(i/\Omega)]+O(\log\Omega).
\tag{7.10}
$$

The sum of the two resistances has the maximum of their exponential rates, including the equal-barrier case. For the nearest-grid start, $V_c(i/\Omega)=O(\Omega^{-2})$ because $V_c(s)=V_c'(s)=0$. Since $V_c\geq0$,

$$
1\leq\sum_j w_j\leq C\Omega\exp\{\Omega V_c(i/\Omega)\}.
\tag{7.11}
$$

Its logarithm is $O(\log\Omega)$. Substitution of (7.10) and (7.11) into (7.6) proves (7.3). For a general start tending to $s$, use $V_c(i/\Omega)\to0$ in the same sandwich after division by $\Omega$. $\square$

**Corollary 7.2.** For every fixed compact stopping problem (7.1), $c^-$ gives the largest mean-exit exponent and $c^+$ gives the smallest. For a fixed distinct ordered pair of realizations the exponent gap is strict, so their mean exit times are ordered for all sufficiently large volumes. No uniform threshold volume or prefactor is claimed.

The proof does not cover natural outer basins with boundary $0$ or $\infty$. An interior artificial absorbing threshold defines its own stopping time; it is not silently identified with the natural basin. Hitting a separator is also distinct from completing a transition into another well. Barrier ordering in Section 6 remains valid independently of these lifetime interpretations.

## 8. Prescribed roots and thermodynamic memory budgets

This section imposes an additional saturated-degree assumption. It is not a capacity theorem for arbitrary larger reaction orders or for networks with hidden species.

Fix $r\geq2$, put $N=2r-1$, $m=N-1$, and prescribe distinct positive roots

$$
0< x_1< \cdots< x_N,
\qquad f(x)=-\lambda\prod_{j=1}^N(x-x_j),\quad\lambda>0.
\tag{8.1}
$$

The odd-indexed roots are stable and the even-indexed roots unstable, since the derivative signs alternate starting with $f'(x_1)< 0$. Thus this is the smallest polynomial degree that can support $r$ alternating hyperbolic stable states. Define

$$
S=\sum_{j=1}^N x_j,
\qquad T=\sum_{j=1}^N x_j^{-1},
\qquad H=T^{-1}.
\tag{8.2}
$$

**Theorem 8.1 (exact prescribed-root realization).** The drift (8.1), including its scale $\lambda$, has a realization in (1.2) if and only if

$$
a\leq H,\qquad b\geq S.
\tag{8.3}
$$

A realizing least-traffic network uses only even catalytic orders. If $e_k$ denotes the elementary symmetric polynomial of degree $k$ in the roots, with $e_0=1$, its coefficients are

$$
c_{2j}^-=\lambda e_{N-2j-1},
\qquad \alpha_{2j}=\lambda e_{N-2j},
\qquad c_{2j+1}^-=\alpha_{2j+1}=0.
\tag{8.4}
$$

For the complete two-reservoir topology with every $k_i^a,k_i^b$ strictly positive, (8.3) is replaced by $a< H$ and $b>S$.

### Proof of Theorem 8.1

The coefficients are $f_i=\lambda(-1)^i e_{N-i}$. Since $\alpha_1=f_1+c_0\geq0$, every realization satisfies $c_0\geq\lambda e_{N-1}$. Also $\alpha_0=\lambda e_N\geq ac_0$, giving $a\leq e_N/e_{N-1}=H$. At the other end, $f_m=\lambda e_1=\alpha_m-c_{m-1}\leq b\lambda$, giving $b\geq e_1=S$.

For sufficiency, (8.4) reproduces every coefficient of $f$. Its occupied effective equilibrium concentrations are $e_{k+1}/e_k$ for the corresponding even-order indices. For positive roots,

$$
S e_k\geq(k+1)e_{k+1},
$$

because the expansion on the left contains each product on the right plus additional nonnegative terms. Hence $e_{k+1}/e_k\leq S$. Applying the same inequality to reciprocal roots and using $e_k(x)=e_N(x)e_{N-k}(1/x)$ gives $e_{k+1}/e_k\geq1/T=H$. Thus every occupied ratio belongs to $[a,b]$, and (1.8) realizes it with the two fixed reservoirs. For every even $i< m$, the inequality $\alpha_{i+1}\geq0$ forces $c_i\geq-f_{i+1}$. The last coordinate is fixed separately as $c_m=\lambda$. Together with $c_i\geq0$ at odd indices, these bounds show that (8.4) is the least realization.

If all bath channels are positive, then $c_1>0$ forces $c_0>\lambda e_{N-1}$, and $c_{m-1}>0$ forces $\alpha_m>\lambda e_1$; thus the inequalities on $a,b$ are strict. Conversely assume strict slack and put $\gamma=(a+b)/2$. Choose all odd $c_i=\varepsilon>0$, set each even $c_i$ with $i< m$ equal to its value in (8.4) plus $\gamma\varepsilon$, and keep $c_m=\lambda$. Every odd effective ratio is then $\gamma$. The even ratios tend to their original values in $[H,S]\subset(a,b)$ as $\varepsilon\downarrow0$. For sufficiently small positive $\varepsilon$ all ratios lie strictly in $(a,b)$ and both rates in (1.8) are positive. The drift is still exactly $f$ by (1.6). $\square$

The three-root specialization is credited to the existing Schlögl analysis in [10]. The higher-degree statement is presented with its full budget and topology restrictions, rather than as a discovery of chemical multistability itself.

### 8.1 Number of stable states at saturated degree

From (8.3),

$$
\frac ba\geq ST\geq N^2,
\tag{8.5}
$$

where the second inequality is Cauchy-Schwarz. Equality in it requires all roots to coincide. Therefore $r\geq2$ distinct stable states at degree $2r-1$ require $b/a>(2r-1)^2$. This condition is also sufficient: choose distinct roots arbitrarily close to one common positive value, for which $ST$ approaches $N^2$, and rescale all roots so that both conditions (8.3) fit the prescribed window. Specifically a scaling factor $t$ exists exactly when the interval $[a/H,b/S]$ is nonempty.

Thus the infimum driving affinity is

$$
\Delta_{\inf}(r)=2\log(2r-1),
\tag{8.6}
$$

and it is not attained by distinct roots. A repeated critical root must not be counted as several robust memory states.

### 8.2 Fixed stable concentrations

Prescribe only the stable roots $s_1< \cdots< s_r$. The unstable roots must satisfy $u_j\in(s_j,s_{j+1})$. Here the reservoir window itself is allowed to be chosen; for an already fixed pair $a,b$, the separate inequalities (8.3) remain necessary.

Set

$$
S_*=s_1+s_r+2\sum_{j=2}^{r-1}s_j,
\qquad
T_*=s_1^{-1}+s_r^{-1}+2\sum_{j=2}^{r-1}s_j^{-1}.
\tag{8.7}
$$

**Theorem 8.2 (stable-position driving infimum).** Over all intervening unstable roots and all allowed windows, the infimum of $b/a$ is

$$
\left(1+\sqrt{S_*T_*}\right)^2.
\tag{8.8}
$$

For $r=2$, it is attained with $u_1=\sqrt{s_1s_2}$ and the endpoint window from (8.3). For $r\geq3$, it is an unattained infimum in the simple-root class.

### Proof of Theorem 8.2

By Theorem 8.1 the smallest window ratio for a complete root tuple is the product of the sum and reciprocal sum of its roots. First allow the closed intervals $u_j\in[s_j,s_{j+1}]$. In logarithmic coordinates $y_j=\log u_j$, the logarithm of this product is a sum of two log-sum-exp functions and hence convex. Its derivative in $y_j$ has the sign of $u_j^2T-S$, where $S,T$ are the sum and reciprocal sum of all stable and unstable roots.

Set $t=\sqrt{S_*/T_*}$ and choose

$$
u_j^*=\min\{s_{j+1},\max\{s_j,t\}\}.
\tag{8.9}
$$

The number $t$ lies strictly between $s_1$ and $s_r$: $S_*/T_*$ is a positive weighted mean of the squared stable concentrations, with weights proportional to their multiplicities divided by concentration. All intervals left of $t$ select their upper endpoint, all intervals right select their lower endpoint, and the one containing $t$ selects $t$. If $t$ equals an interior stable root, the same counting statement holds with that value repeated. Consequently

$$
S=S_*+t,\qquad T=T_*+1/t,\qquad S/T=t^2.
\tag{8.10}
$$

The derivative vanishes for an interior coordinate, is nonnegative at a chosen lower endpoint, and nonpositive at a chosen upper endpoint. These are the sufficient first-order conditions for minimizing a convex differentiable function over a box. They prove global minimality. Substituting (8.10) gives $(S_*+t)(T_*+1/t)=(1+\sqrt{S_*T_*})^2$.

The open box of distinct interlacing roots is dense in the closed box, so the same value is its infimum. With $r=2$ the single selected root is interior. With $r\geq3$, the disjoint open intervals cannot all contain the same $t$, and at least one selected unstable root collides with a stable endpoint. Strict convexity in the logarithmic unstable coordinates, due to the fixed positive stable-root terms in each log-sum-exp, excludes a different interior minimizer with the same value. This proves nonattainment. $\square$

### 8.3 A positive stable-to-separator clearance

A count alone allows arbitrarily close roots. Impose instead a logarithmic clearance $\eta>0$ between every pair of successive roots,

$$
\log(x_{j+1}/x_j)\geq\eta\qquad(1\leq j< N).
\tag{8.11}
$$

This controls both sides of every neighboring stable-to-unstable separation; it is stronger than separating stable readout levels alone.

**Theorem 8.3 (sharp clearance budget at saturated degree).** A fixed window $[a,b]$ supports a root tuple obeying (8.11) at degree $N=2r-1$ if and only if

$$
\frac ba\geq
\left[\frac{\sinh(N\eta/2)}{\sinh(\eta/2)}\right]^2.
\tag{8.12}
$$

Equality is attained by a geometrically spaced root tuple and an admissible finite-rate network with possibly absent channels.

### Proof of Theorem 8.3

Write $y_j=\log x_j$. Then

$$
ST=N+2\sum_{i< j}\cosh(y_j-y_i)
\geq N+2\sum_{i< j}\cosh((j-i)\eta)
=\left[\frac{\sinh(N\eta/2)}{\sinh(\eta/2)}\right]^2.
\tag{8.13}
$$

The inequality uses the strict increase of $\cosh$ on the positive half-line. The equality is the product of the two finite geometric series for $x_j=e^{(j-(N+1)/2)\eta}$. Thus necessity follows from (8.3). For sufficiency choose those roots and rescale them to fit $a\leq H$, $b\geq S$, which is possible exactly when (8.12) holds. Apply (8.4) and (1.8). $\square$

As $\eta\downarrow0$, the right side tends to $N^2$, recovering the distinct-root infimum. Neither (8.6) nor (8.12) applies to a larger permitted degree with fewer positive roots, to hidden-state realizations, or to arbitrary chemical networks.

## 9. A sharp three-state capacity threshold beyond saturated degree

Section 8 assumes saturated degree. We now solve a first nonsaturated capacity problem: the largest permitted catalytic order is five, so a sixth-degree drift may include one negative root. The absolute reservoir window is fixed, while the drift is allowed to vary in this section.

### 9.1 Model and exact claim

Fix absolute concentrations $0< a\le b< \infty$. Consider the scalar mass-action drift
$$
f(x)=\sum_{n=0}^{5}c_nx^n(K_n-x),\qquad
c_n\ge0,\qquad \sum_n c_n>0,\qquad a\le K_n\le b.
\tag{9.1}
$$

A term with $c_n=0$ is absent. Each active term is reversible, with positive forward coefficient $c_nK_n$ and reverse coefficient $c_n$. The order ceiling five refers to the exponent $n$; the corresponding elementary written reaction $nX+A\rightleftharpoons(n+1)X$ has molecularity at most six. No bimolecular implementation theorem is asserted.

A positive equilibrium $r$ is hyperbolic stable precisely when $f(r)=0$ and $f'(r)< 0$.

#### Theorem 9.1: exact global threshold

For the fixed absolute interval $[a,b]$, a drift of the form (9.1) with three distinct hyperbolic stable positive equilibria exists if and only if
$$
\boxed{\frac ba>\frac{27}{2}.}
\tag{9.2}
$$

Equivalently, the infimum of the required dimensionless affinity span is $\log(27/2)$. The infimum is not attained by three hyperbolic stable equilibria. An order-five coalescence attains the limiting ratio.

The necessity covers all drifts of actual degree at most six in this class, not only a particular sparse reaction pattern, a centered root, a chosen collision family, or a presumed symmetric optimizer. The sufficiency explicitly rescales root locations to fit any prescribed absolute $a,b$ satisfying (9.2).

The proof below is independent of a conjectured center-of-window principle. Indeed, that principle is false here.

### 9.2 Reduction to actual degree five or six

Let $p$ and $q$ be the least and greatest active orders in (9.1). Factor
$$
f(x)=x^p g(x),\qquad
g(x)=\sum_{j=0}^{q-p}c_{p+j}x^j(K_{p+j}-x).
\tag{9.3}
$$

The polynomial $g$ has positive constant coefficient, negative leading coefficient, and actual degree
$$
N=q-p+1\le6.
$$

Its positive equilibria coincide with those of $f$, and at every such root
$$
f'(r)=r^p g'(r).
\tag{9.4}
$$
Thus stability signs and hyperbolicity are preserved. This factorization is only a mathematical reduction for positive equilibria; it is not a claim that the two stochastic reaction networks are identical.

Three distinct hyperbolic stable roots force at least two additional distinct roots between them. Indeed, immediately to the right of a stable root the drift is negative, while immediately to the left of the next stable root it is positive, so continuity supplies an intervening zero. Therefore $N\ge5$.

If $N=5$, all five roots are positive, distinct and simple. If $N=6$, there are five positive simple roots and exactly one negative root. To justify simplicity of the intervening roots, each must change sign from negative to positive and hence has odd multiplicity; multiplicity at least three would already force total degree at least seven. In degree six, the remaining factor is real and linear, and the signs of the constant and leading coefficients force its root to be negative.

Consequently it suffices to treat degrees five and six. Degrees below five cannot support the stated three stable roots.

### 9.3 Degree five already needs width at least 25

Suppose
$$
g(x)=-\lambda\prod_{j=1}^{5}(x-r_j),\qquad
\lambda>0,\quad r_j>0.
\tag{9.5}
$$

Write $e_k$ for the elementary symmetric functions of these five roots, and define
$$
S=\sum_jr_j=e_1,\qquad T=\sum_j1/r_j=e_4/e_5.
\tag{9.6}
$$

In the normalized order-zero-through-four realization,
$$
g_0=\lambda e_5,\quad g_1=-\lambda e_4,\quad
g_4=\lambda S,\quad c_4=\lambda.
$$

Coefficient comparison gives $g_i=\alpha_i-c_{i-1}$, with $c_{-1}=0$ and $a c_i\le\alpha_i\le b c_i$. Thus $c_0\ge-g_1=\lambda e_4$, so
$$
a\le\frac{g_0}{c_0}\le\frac{e_5}{e_4}=\frac1T.
$$
Likewise $g_4=\alpha_4-c_3\le b c_4=b\lambda$, so $b\ge S$. Hence
$$
\frac ba\ge ST\ge25.
\tag{9.7}
$$

The last inequality follows directly from
$$
ST-25=\sum_{i< j}\frac{(r_i-r_j)^2}{r_ir_j}\ge0.
\tag{9.8}
$$
It is strict when the roots are distinct. This case cannot beat $27/2$.

### 9.4 Degree six: necessary coefficient inequalities

We now write every possible degree-six drift with five positive roots as
$$
g(x)=-\lambda(x+t)\prod_{j=1}^{5}(x-r_j),\qquad
\lambda>0,\quad t>0,\quad r_j>0.
\tag{9.9}
$$

The remaining negative root is $-t$. The leading coefficient is $-\lambda$, so the last reverse coefficient is $c_5=\lambda$. No time normalization is hidden: all inequalities below divide by the explicit positive $\lambda$.

Expansion gives
$$
\begin{array}{lll}
g_0=\lambda t e_5,&
g_1=\lambda(e_5-t e_4),&
g_2=\lambda(t e_3-e_4),\\
g_4=\lambda(t e_1-e_2),&
g_5=\lambda(e_1-t),&
g_6=-\lambda.
\end{array}
\tag{9.10}
$$

Only these coefficients are needed for the lower bound.

#### 4.1 Two prefix inequalities

The lower window constraints imply
$$
g_0+a g_1\ge0,\qquad
g_0+a g_1+a^2g_2\ge0.
\tag{9.11}
$$

For completeness, $g_0=\alpha_0\ge ac_0$, and
$$
g_0+ag_1=g_0+a(\alpha_1-c_0)\ge a\alpha_1\ge a^2c_1.
$$
Adding $a^2g_2=a^2(\alpha_2-c_1)$ proves the second inequality, since the result is at least $a^2\alpha_2\ge0$. These are consequences of realizability, not assumptions about the roots.

#### 4.2 Two suffix inequalities

From $g_5=\alpha_5-c_4$, $c_5=\lambda$, and $\alpha_5\le b\lambda$,
$$
b\lambda-g_5\ge c_4\ge0.
$$
Also $g_4=\alpha_4-c_3\le bc_4$. Therefore
$$
b\lambda-g_5\ge0,\qquad
\lambda b^2-b g_5-g_4\ge0.
\tag{9.12}
$$

These hold even when some relevant coefficients of $g$ have an unexpected sign.

### 9.5 Reduction to a dimensionless scalar inequality

Use $S,T$ from (9.6), and put
$$
A=tT,\qquad B=S/t,\qquad
y_L=t/a,\qquad y_R=b/t.
\tag{9.13}
$$
These auxiliary $A,B$ are not birth or death rate functions. All four variables are positive, and
$$
AB=ST\ge25,\qquad \frac ba=y_Ly_R.
\tag{9.14}
$$

For five positive numbers,
$$
e_2(r)\le\frac25S^2,\qquad
e_2(1/r)\le\frac25T^2.
\tag{9.15}
$$
These follow from the sum-of-squares inequality. For example,
$$
\frac25S^2-e_2(r)=
\frac1{10}\sum_{i< j}(r_i-r_j)^2\ge0.
\tag{9.16}
$$

Define
$$
\Phi_z(y)=y^2-(z-1)y-z+\frac25z^2.
\tag{9.17}
$$

The prefix inequalities (9.11), divided by the positive $\lambda t e_5$ and multiplied by appropriate positive powers of $y_L$, give
$$
y_L\ge A-1,
$$
and
$$
y_L^2-(A-1)y_L-A+t^2e_2(1/r)\ge0.
$$
Because $t^2e_2(1/r)\le(2/5)A^2$,
$$
y_L>0,\qquad y_L\ge A-1,\qquad \Phi_A(y_L)\ge0.
\tag{9.18}
$$

The suffix inequalities (9.12), divided by $\lambda t$ or $\lambda t^2$, similarly give
$$
y_R\ge B-1,
$$
and
$$
y_R^2-(B-1)y_R-B+e_2(r)/t^2\ge0.
$$
Using $e_2(r)/t^2\le(2/5)B^2$,
$$
y_R>0,\qquad y_R\ge B-1,\qquad \Phi_B(y_R)\ge0.
\tag{9.19}
$$

#### 5.1 A positive lower-envelope function

For $z>0$, define
$$
h(z)=
\begin{cases}
\displaystyle
\frac{z-1+\sqrt{1+2z-\frac35z^2}}{2},
&0< z< \frac52,\\[2mm]
z-1,&z\ge\frac52.
\end{cases}
\tag{9.20}
$$

For $0< z< 5/2$, the constant coefficient of $\Phi_z$ is
$$
-z+\frac25z^2=z\left(\frac25z-1\right)< 0.
$$
Thus its two roots have opposite signs, its discriminant is positive, and $h(z)$ is its positive root. Consequently $y>0$ and $\Phi_z(y)\ge0$ force $y\ge h(z)$.

For $z\ge5/2$, the inequality $y\ge z-1$ already gives $y\ge h(z)>0$. At $z=5/2$, both formulas equal $3/2$.

Applying this to (9.18)–(9.19),
$$
\frac ba=y_Ly_R\ge h(A)h(B).
\tag{9.21}
$$

No monotonicity of $h$, and no unproved symmetry reduction, is used.

### 9.6 The key scalar inequality, including every case

#### Lemma

For $A,B>0$ satisfying $AB\ge25$,
$$
h(A)h(B)\ge\frac{27}{2}.
\tag{9.22}
$$

Equality is possible only when
$$
\{A,B\}=\left\{10,\frac52\right\}.
\tag{9.23}
$$

If $AB>25$, the inequality is strict.

#### Proof: both $A,B\ge5/2$

In this case $h(A)=A-1$ and $h(B)=B-1$. Since
$$
(A-\tfrac52)(B-\tfrac52)\ge0,
$$
we have
$$
A+B\le\frac25AB+\frac52.
$$
It follows that
$$
h(A)h(B)=AB-A-B+1
\ge\frac35AB-\frac32
\ge15-\frac32=\frac{27}{2}.
\tag{9.24}
$$

Equality requires $AB=25$ and one factor in $(A-5/2)(B-5/2)$ to vanish. Hence the pair must be $\{10,5/2\}$. If $AB>25$, the last inequality in (9.24) is strict.

#### Proof: one variable below $5/2$

The two variables cannot both be below $5/2$, since their product is at least 25. By symmetry write the smaller variable as $z\in(0,5/2)$. The other is at least $25/z>10$, so
$$
h(A)h(B)\ge\left(\frac{25}{z}-1\right)h(z).
\tag{9.25}
$$

Set
$$
L(z)=\frac{27z}{2(25-z)}>0.
\tag{9.26}
$$
A direct exact calculation gives
$$
\Phi_z(L(z))
=
\frac{
z(2z-5)(4z^2-65z+1150)
}{
20(z-25)^2
}.
\tag{9.27}
$$

Every factor has a controlled sign. Here $z>0$, $2z-5< 0$, and the denominator is positive. Also
$$
4z^2-65z+1150
\ge1150-65(5/2)=1975/2>0.
$$
Thus $\Phi_z(L(z))< 0$. Since $L(z)>0$ and $h(z)$ is the unique positive root of this upward-opening quadratic, we obtain $L(z)< h(z)$. Therefore
$$
\left(\frac{25}{z}-1\right)h(z)
>
\frac{25-z}{z}\frac{27z}{2(25-z)}
=\frac{27}{2}.
\tag{9.28}
$$

This case is always strict. Together with (9.24), it proves the lemma. $\square$

### 9.7 Global necessity and equality rigidity

Equations (9.21)–(9.22) imply $b/a\ge27/2$ for the degree-six case. For five distinct positive roots, (9.8) gives $AB>25$, so the scalar lemma makes the inequality strict:
$$
\frac ba>\frac{27}{2}.
\tag{9.29}
$$

Combining this with the degree reduction and the degree-five bound proves the necessity in Theorem 9.1.

If a limiting degree-six configuration attains $b/a=27/2$, the scalar lemma and (9.8) force all five positive roots to coincide at some $r>0$. Since $T=5/r$ and $S=5r$, (9.23) then implies
$$
t=2r\quad\text{or}\quad t=r/2.
\tag{9.30}
$$

Thus a possible equality configuration is necessarily an asymmetric coalescence family, not a generic centered fifth-order degeneracy. This is an equality constraint for the proved lower bound; no claim about other unrelated degeneracies is being inferred.

### 9.8 An attained degenerate boundary

At scale $r=1$, the first equality family has the exact sparse realization
$$
\begin{aligned}
-(x-1)^5(x+2)
&=9\left(\frac29-x\right)
 +10x^2\left(\frac32-x\right)
 +x^5(3-x).
\end{aligned}
\tag{9.31}
$$

Its three active equilibrium setpoints are $2/9,3/2,3$, so the actual width is
$$
\frac{3}{2/9}=\frac{27}{2}.
\tag{9.32}
$$

The fivefold root is at $1$, whereas the geometric center of the thermodynamic interval is
$$
\sqrt{(2/9)\cdot3}=\sqrt{2/3}\ne1.
\tag{9.33}
$$

This off-center realization warns against assuming that an optimum must occur at the geometric center of the reservoir window. It does not yet provide three hyperbolic stable roots, which is why the explicit perturbation below is necessary.

### 9.9 Five simple roots arbitrarily close to the sharp threshold

Let $0< \varepsilon\le1/10$, put $z=\varepsilon^2$, and prescribe
$$
f_\varepsilon(x)=-(x+2)
\prod_{k=-2}^{2}\bigl(x-(1+k\varepsilon)\bigr).
\tag{9.34}
$$

There are exactly five distinct positive roots $1-2\varepsilon,1-\varepsilon,1,1+\varepsilon,1+2\varepsilon$, plus the negative root $-2$. The first, third and fifth positive roots are hyperbolic stable; the second and fourth are hyperbolic unstable. This follows either from the alternating sign of the factored polynomial or from
$$
f_\varepsilon'(r_j)=-(r_j+2)\prod_{k\ne j}(r_j-r_k)\ne0.
$$

Expansion gives
$$
\begin{aligned}
f_\varepsilon(x)
={}&(2-10z+8z^2)
+(-9+25z-4z^2)x\\
&+(15-15z-4z^2)x^2
-(10+5z)x^3
+5zx^4+3x^5-x^6.
\end{aligned}
\tag{9.35}
$$

An exact realization uses the active orders $0,2,4,5$:
$$
\begin{array}{c|c|c}
n&c_n&K_n\\ \hline
0&9-25z+4z^2&
\dfrac{2-10z+8z^2}{9-25z+4z^2}\\[2mm]
2&10+5z&
\dfrac{15-15z-4z^2}{10+5z}\\[2mm]
4&5z/3&3\\
5&1&3+5z/3
\end{array}
\tag{9.36}
$$
and $c_1=c_3=0$.

All active coefficients are positive for $0< z\le1/100$. In this range,
$$
0< K_0< 1/4< 1< K_2\le3/2< 3< K_5.
\tag{9.37}
$$
For example $K_2>1$ follows from $5-20z-4z^2>0$, and $K_0< 1/4$ follows from $1+15z-28z^2>0$.

Consequently the actual smallest containing window is
$$
a_z=K_0,\qquad b_z=K_5,
$$
with width
$$
R(z)=
\frac{(3+5z/3)(9-25z+4z^2)}{2-10z+8z^2}.
\tag{9.38}
$$

Direct subtraction yields
$$
R(z)-\frac{27}{2}
=
\frac{z(225-413z+20z^2)}
{3(2-10z+8z^2)}.
\tag{9.39}
$$

For $0< z\le1/100$, this is positive and less than $40z$: its numerator is at most $225z$, while its denominator is at least $3(19/10)=57/10$, giving a coefficient $750/19< 40$.

Thus $R(z)\to27/2$ from above as $z\downarrow0$, without assuming any unproved monotonicity or general collision principle.

### 9.10 Fitting any fixed absolute window

Let the prescribed $a,b$ satisfy $R=b/a>27/2$, and set $\Delta=R-27/2>0$. Choose explicitly
$$
z=\min\left\{\frac1{100},\frac{\Delta}{80}\right\},\qquad
\varepsilon=\sqrt z.
\tag{9.40}
$$

By (9.39), $R(z)-27/2< 40z\le\Delta/2$, hence $R(z)< R$. Let
$$
q=\frac{a}{a_z}>0.
\tag{9.41}
$$
Scale every active setpoint and coefficient by
$$
K_n'=qK_n,\qquad c_n'=q^{-n}c_n.
\tag{9.42}
$$

Then
$$
\sum_n c_n'x^n(K_n'-x)=q f_\varepsilon(x/q).
\tag{9.43}
$$

The smallest setpoint is exactly $a$, while the largest is
$$
q b_z=aR(z)< aR=b.
$$
Thus every active setpoint lies in the given absolute interval $[a,b]$. The five positive equilibria are $q(1+k\varepsilon)$, and differentiation of (9.43) shows that their derivative signs and hyperbolicity are unchanged. This proves sufficiency for the fixed absolute window and completes Theorem 9.1. $\square$

### 9.11 Fully rational five-simple-root certificate

Taking $\varepsilon=1/10$ gives
$$
f(x)=-
(x-\tfrac45)(x-\tfrac9{10})(x-1)
(x-\tfrac{11}{10})(x-\tfrac65)(x+2).
\tag{9.44}
$$

Its expanded coefficients are
$$
f(x)=
\frac{1188}{625}
-\frac{5469}{625}x
+\frac{9281}{625}x^2
-\frac{201}{20}x^3
+\frac1{20}x^4+3x^5-x^6.
\tag{9.45}
$$

The exact active data are
$$
\begin{array}{c|c|c}
n&c_n&K_n\\ \hline
0&5469/625&396/1823\\
2&201/20&37124/25125\\
4&1/60&3\\
5&1&181/60
\end{array}
\tag{9.46}
$$

The actual width is
$$
\frac{181/60}{396/1823}
=\frac{329963}{23760}
\approx13.88733164983165< 16.
\tag{9.47}
$$

At the five positive roots, the exact derivatives are respectively
$$
-\frac{21}{3125},\quad
\frac{87}{50000},\quad
-\frac3{2500},\quad
\frac{93}{50000},\quad
-\frac{24}{3125}.
\tag{9.48}
$$
They certify three stable and two unstable hyperbolic equilibria. The accompanying standard-library rational-arithmetic script checks the factorization, coefficient identity, window bounds, derivatives, and comparison with $27/2$. These checks support reproducibility; they do not replace the general proof above.


The theorem concerns this reversible one-species channel class, with absent channels allowed. It does not determine the capacity curve for arbitrary order or general reaction networks. Earlier work on higher-order autocatalytic feedback and thermodynamic criticality [12] is relevant prior context; its full treatment was not retrieved in this search, so priority relative to all its high-order cases is not asserted.

## 10. A finite-volume boundary to the lifetime interpretation

The common barrier optimizer does not maximize every first-passage time at every finite volume. The following exact counterexample fixes the entire drift, both reservoirs, the exact CME and the stopping rule. It concerns a one-sided target that permits excursions into another well; it is not a counterexample to Theorem 7.1.

### 10.1 Exact input and two ordered realizations

Let

$$
f(x)=-(x-\tfrac25)(x-\tfrac35)(x-4)
(x-\tfrac{21}5)(x-\tfrac{27}5),\quad
 a=\frac{252}{3659},\quad b=\frac{511}{10}.
\tag{10.1}
$$

The ascending coefficient vector is

$$
f=\left(\frac{13608}{625},-\frac{65862}{625},
\frac{19383}{125},-\frac{1873}{25},\frac{73}{5},-1\right).
\tag{10.2}
$$

The exact realization recurrences give

$$
c^-=\left(\frac{65862}{625},0,\frac{1873}{25},0,1\right),
$$
$$
c^+=\left(\frac{197586}{625},\frac{13388281}{4375},
\frac{194007}{100},\frac{73}{2},1\right).
\tag{10.3}
$$

Set $c^\theta=c^-+(c^+-c^-)/8$. The exact reservoir splits (1.8) are nonnegative for both endpoints, and convexity makes $c^\theta$ feasible. The full rational splits and all constraint slacks accompany the certificate. The two compared chains therefore satisfy $c^-\leq c^\theta$, have identical instantaneous drift at every integer state, and differ by a nonnegative symmetric birth/death increment as in (4.5).

Take $\Omega=10$, start at population $35$, and absorb upon hitting $47$. The lower boundary is the natural state $0$, with death propensity zero and the usual positive birth propensity. The finite state space is $\{0,\ldots,47\}$. All transient rates are the exact falling-factorial propensities (4.2).

### 10.2 An exact rational verification

For a general finite upward-hitting problem with target $K$, write $T_n$ for the mean time to hit $K$ from $n$. The transient generator equations are

$$
-1=\beta_n(T_{n+1}-T_n)+\delta_n(T_{n-1}-T_n),
\qquad T_K=0,\quad\delta_0=0.
\tag{10.4}
$$

Set $h_n=T_n-T_{n+1}$. First-step conditioning yields the positive recurrence

$$
h_0=1/\beta_0,\qquad
h_n=\frac{1+\delta_nh_{n-1}}{\beta_n},\qquad
T_i=\sum_{n=i}^{K-1}h_n.
\tag{10.5}
$$

The finite absorbing chain has finite mean absorption time and its Dirichlet equations have a unique solution, so (10.5) gives the exact MFPT. For rational input all entries of this recurrence are rational. Applying it to (10.1)–(10.3) gives the rigorously enclosing rational-decimal intervals

$$
0.1401626187961189< T_{35}(c^-)< 0.1401626187961190,
$$
$$
0.1449405428420185< T_{35}(c^\theta)< 0.1449405428420186.
\tag{10.6}
$$

The interval endpoints are exact terminating decimals, not floating-point tolerances. Their inequalities are checked by integer cross multiplication against the full rational outputs. In particular,

$$
T_{35}(c^\theta)>T_{35}(c^-),\qquad
\frac{T_{35}(c^\theta)}{T_{35}(c^-)}
=1.034088433042547199\ldots.
\tag{10.7}
$$

Thus increasing traffic from the common minimum increases this particular finite-volume one-sided hitting time by approximately $3.4088\%$. The accompanying search-run report records agreement with an independent floating-point tridiagonal solve to relative error below $1.2\times10^{-14}$. A separate local review obtained errors below $3.3\times10^{-14}$ with another floating-point implementation. The strict conclusion uses the rational calculation, not either tolerance.

### 10.3 Why this does not contradict the barrier theorem

The exact microscopic drift changes from positive to negative between populations $35$ and $36$, and from negative to positive between $47$ and $48$. Its location is different from the macroscopic root times volume because the propensity uses falling factorials. The one-sided problem nevertheless permits excursions to the lower basin before eventual absorption at $47$.

For comparison, impose an additional left absorbing boundary at $6$ or $7$. Exact tridiagonal elimination, followed by substitution into every original generator equation, gives zero rational residual and the following means:

| Left absorbing state | Right absorbing state | $T_{35}(c^-)$ | $T_{35}(c^\theta)$ |
|--:|--:|--:|--:|
| 6 | 47 | 0.0152516660864 | 0.00316266348352 |
| 7 | 47 | 0.0138498385107 | 0.00276280135680 |

The displayed decimals are rounded; the accompanying solutions and zero residuals are exact rational numbers. Those two diagnostics have the opposite ordering. They are not a proof of finite-volume two-sided monotonicity in general. Their right boundary corresponds to concentration $4.7$, beyond the macroscopic separator $4.2$, so they are not direct instances of the sign condition (7.1). All four adjacent macroscopic barriers of (10.1) also retain the strict order $H(c^-)>H(c^\theta)>H(c^+)$. The counterexample therefore establishes a genuine limit on replacing a macroscopic local barrier statement by an arbitrary finite-volume target-hitting statement. The boundary condition and the target are part of the theorem.

## 11. Exact examples and computational checks

### 11.1 A prescribed bistable cubic

Take $f(x)=6-11x+6x^2-x^3$, $a=1/2$ and $b=7$. The stable states are $1,3$, separated by the unstable state $2$. The recurrences give

$$
c^-=(11,0,1),\qquad c^+=(12,1,1).
\tag{11.1}
$$

The intermediate point $(11,1,1)$ is not feasible, as explained after Proposition 3.2. For the two actual endpoints the local OU variance coefficients $v_c(s)$ are respectively $(6,30)$ and $(7,36)$ at the two stable states. These are the linear-noise approximation, not an exact identity for the finite-volume stationary variance. Their macroscopic barriers are

| Barrier | Least traffic $c^-$ | Greatest traffic $c^+$ |
|:--|--:|--:|
| $1\to2$ | 0.0134602958987476071 | 0.0113445937482508597 |
| $3\to2$ | 0.00573042084636472040 | 0.00476887913595559147 |

The barriers were evaluated with 80-digit tanh-sinh quadrature and checked by 110-digit Gauss-Legendre quadrature; agreement was approximately $10^{-84}$. These small barriers demonstrate why a volume parameter must be specified before discussing a chemical memory lifetime. A positive asymptotic barrier alone does not imply a useful finite-volume retention time.

The preceding numerical table is retained from the earlier study. Its historical illustration is not needed for the proof and is not reproduced here.

### 11.2 Independent algebraic and optimization checks

The inherited implementation and its recorded diagnostics use Python rational arithmetic for coefficient recurrences, reservoir splits and finite-volume drift identities. An independent linear program is constructed directly from (1.7), with each coordinate separately minimized and maximized. Across 360 generated feasible models of degrees 1 through 12, 4680 such LP solves agreed with the explicit endpoints to a largest scaled error of $2.482\times10^{-12}$. The generated cases include interior, boundary and sparse-channel realizations. Each candidate endpoint was also checked exactly against all inequalities. These random tests concern feasible inputs; they are not an exhaustive test of all infeasibility branches.

Three rational examples and 690 state/volume checks verify the exact falling-factorial CME drift and the equal birth/death increment. This evidence complements, rather than replaces, the symbolic arguments. The complete inputs, software versions, random seeds, residuals and rational coefficients are included in the reproduction files.

Finite-volume first-passage diagnostics for the cubic were also computed. At $\Omega=5000$, the least/greatest-traffic lifetime ratio was approximately $39566.57$ for hitting $2\Omega$ from $\Omega$, with the natural boundary at zero. For downward hitting from $3\Omega$, reflecting high-state cutoffs at $8\Omega$ and $10\Omega$ gave a ratio approximately $123.377$. The downward computation is a truncation diagnostic; agreement between cutoffs is not a proved error bound for the infinite chain. Neither diagnostic establishes finite-volume first-passage monotonicity for other inputs or boundary conditions.

## 12. Boundaries of the fixed-drift and fixed-order results

The strongest optimization statement fixes the entire polynomial drift, its normalization, all permitted reaction orders and both reservoirs. Under these constraints the least traffic simultaneously minimizes local jump noise and macroscopic steady-state physical dissipation, and maximizes every nondegenerate adjacent barrier. There is no trade-off between those particular objectives inside this realization class. This statement does not compare networks with different deterministic response speeds, different species, different reservoir budgets or different jump sizes.

The finite-volume drift identity is stronger than agreement of the mean-field limit. Nevertheless equal instantaneous drift at the same state does not imply equal mean trajectories from a common distribution: nonlinear functions are averaged against different evolving distributions. Likewise the aggregate birth-death chain is reversible in stationarity, while its physically resolved reservoir channels can dissipate. Coarse-graining away the channel labels would erase that dissipation.

The exit theorem concerns a compact interval with positive left endpoint, a stable point inside, fixed coefficients and large volume. It gives a logarithmic exponent, with the smaller of the two barriers controlling first exit. It supplies neither an escape prefactor nor a theorem for natural zero/infinity boundaries or successful commitment to a remote well. No universal ordering of finite-volume first-passage times is asserted.

The root budgets in Section 8 apply to saturated degree: every polynomial root is one of the prescribed positive roots. Increasing the permitted degree can change the minimum driving budget because extra roots outside the positive concentration range become possible. Therefore the saturated-degree count is not a universal bound on arbitrary higher-order implementations. High-order ideal mass-action channels may also be difficult to realize experimentally; replacing them by an enzyme network would require separate deterministic and stochastic inheritance arguments.

Finally, this manuscript claims a specialized constrained design result. General lattice closure and endpoint existence are credited to existing distributive-polyhedron theory; generic two-variable-inequality optimization is also established. The three-root thermodynamic expression and deterministic-drift-preserving noise control have direct precedents. Literature search did not identify an identical complete formulation, but absence of a search hit does not establish priority or major disciplinary significance.



## 13. Exact power lifting and order-unrestricted thermodynamic completeness

Generic chemical mappings and positive time reparameterizations have established precedents [13]. The results here impose the same two fixed reservoir constraints throughout and establish exact feasibility equivalence and exact positive-root geometry.

### 13.1 Scope and notation

This section extends the realization results in Sections 2–3 and the prescribed-root results in Section 8. For a real polynomial

$$
g(y)=\sum_{j=0}^{d}g_jy^j,
\qquad d\ge1,\qquad g_0>0,\qquad g_d=-\lambda< 0,
$$

write \(\mathcal C(g;A,B)\) for its aggregate reversible mass-action realizations

$$
g(y)=\sum_{j=0}^{d-1}c_jy^j(K_j-y),
\qquad c_j\ge0,\qquad A\le K_j\le B,
$$

where \(c_{d-1}=\lambda\) and \(0< A< B< \infty\). Absent channels are allowed. Equivalently, with \(c_{-1}=0\),

$$
\alpha_j=g_j+c_{j-1},
\qquad Ac_j\le\alpha_j\le Bc_j.
$$

The fine and coarse reservoir concentrations below are different. All coefficients are finite, and both directions of every occupied reversible channel have positive coefficients. No implementation using only bimolecular reactions is asserted.

Replacing \(g\) by \(g(x^q)\) changes the complete drift. It preserves the ordered positive-root phase portrait and, under the explicit reservoir transformation below, the exact feasibility problem. It does not preserve the original relaxation rates, quasipotential or finite-volume chemical master equation.

### 13.2 Exact power-substitution equivalence

**Theorem P1 (complete feasibility equivalence).** Fix an integer \(q\ge1\) and \(0< a< b\). Put

$$
A=a^q,\qquad B=b^q,\qquad F(x)=g(x^q).
$$

The degree of \(F\) is \(qd\), and its maximal catalytic order is \(qd-1\). Then

$$
\mathcal C(F;a,b)\ne\varnothing
\quad\Longleftrightarrow\quad
\mathcal C(g;a^q,b^q)\ne\varnothing.
$$

Every fine realization collapses to a coarse realization through

$$
d_j=c_{qj+q-1},
\qquad
\beta_j=g_j+d_{j-1},
\qquad
0\le j< d,\qquad d_{-1}=0.
$$

Conversely, every coarse realization has a fine lift whose effective equilibrium concentration is constant throughout each active block.

**Proof.** Let \(\alpha_n=F_n+c_{n-1}\). In the block
\(n=qj,\ldots,qj+q-1\), only the first polynomial coefficient can be nonzero. Hence

$$
\alpha_{qj}=g_j+c_{qj-1}=\beta_j,
\qquad
\alpha_{qj+\ell}=c_{qj+\ell-1}
\quad(1\le\ell< q).
$$

Iterating \(ac_n\le\alpha_n\le bc_n\) over the \(q\) positions gives

$$
a^qc_{qj+q-1}\le\beta_j\le b^qc_{qj+q-1}.
$$

The last reverse coefficient is \(\lambda\), so \(d\) is a coarse realization. This argument includes zero blocks and requires no division.

Conversely, let \(d_j\ge0\) and
\(\beta_j\in[a^qd_j,b^qd_j]\) describe a coarse realization. If \(d_j=0\), then \(\beta_j=0\); choose the entire fine block to be zero. Otherwise set

$$
k_j=\left(\frac{\beta_j}{d_j}\right)^{1/q}\in[a,b],
$$

and define

$$
c_{qj+\ell}=d_jk_j^{q-1-\ell},
\qquad
\alpha_{qj+\ell}=k_jc_{qj+\ell},
\qquad 0\le\ell< q.
$$

The identity

$$
(k-x)\sum_{\ell=0}^{q-1}k^{q-1-\ell}x^\ell=k^q-x^q
$$

shows that this block contributes
\(d_jx^{qj}(k_j^q-x^q)\). Summing the blocks gives \(g(x^q)\), proving the converse. \(\square\)

The prefix/suffix criterion in Section 2 provides a second verification. Every fine prefix evaluated at \(a\) is a coarse prefix evaluated at \(a^q\). Every fine suffix evaluated at \(b\) is a positive power of \(b\) times a coarse suffix evaluated at \(b^q\). Thus lifting introduces no additional feasibility condition.

**Corollary P1.1 (positive roots and stability).** The positive zeros \(y_i\) of \(g\) correspond bijectively, with their multiplicities preserved, to
\(x_i=y_i^{1/q}\) of \(F\). At a simple zero,

$$
F'(x_i)=qx_i^{q-1}g'(y_i),
$$

so hyperbolic stability is preserved. There are no other positive zeros. The affinity \(\log(B/A)\) is divided by \(q\), whereas the degree is multiplied by \(q\). The leading coefficient remains \(-\lambda\); this transformation is not a uniform change of the time scale.

**Corollary P1.2 (exact fiber endpoints and global traffic extrema).** Fix a coarse realization \(d,\beta\) as above. Every fine lift satisfies the simultaneous sharp coordinate bounds

$$
\underline c_{j,\ell}
\le c_{qj+\ell}\le
\overline c_{j,\ell},
\qquad 0\le\ell< q,
$$

where

$$
\underline c_{j,\ell}
=\max\left\{
\frac{\beta_j}{b^{\ell+1}},
a^{q-1-\ell}d_j
\right\},
\qquad
\overline c_{j,\ell}
=\min\left\{
\frac{\beta_j}{a^{\ell+1}},
b^{q-1-\ell}d_j
\right\}.
$$

Both bound vectors are feasible throughout each block. They are therefore its least and greatest fine lifts.

**Proof.** The first \(\ell+1\) inequalities in the block imply

$$
\frac{\beta_j}{b^{\ell+1}}
\le c_{qj+\ell}\le
\frac{\beta_j}{a^{\ell+1}},
$$

and the remaining inequalities imply

$$
a^{q-1-\ell}d_j
\le c_{qj+\ell}\le
b^{q-1-\ell}d_j.
$$

These are the stated necessary bounds. For the lower vector, if the current coordinate is \(\max(X,Y)\), the preceding coordinate is \(\max(bX,aY)\). Thus

$$
a\max(X,Y)\le\max(bX,aY)\le b\max(X,Y).
$$

For the upper vector, the corresponding inequalities are

$$
a\min(X,Y)\le\min(aX,bY)\le b\min(X,Y).
$$

The initial condition is checked against \(\beta_j\), and the final coordinate equals \(d_j\), using \(a^qd_j\le\beta_j\le b^qd_j\). The formulas also apply when \(d_j=\beta_j=0\). Hence both vectors are feasible. \(\square\)

Let \(d^-,d^+\) denote the coordinatewise least and greatest coarse realizations from Sections 2–3, and put

$$
\beta_j^\pm=g_j+d_{j-1}^\pm.
$$

Each displayed bound is nondecreasing in \(d_j\) and \(\beta_j\). The least fine realization is consequently
\(\underline c(d^-,\beta^-)\), and the greatest is
\(\overline c(d^+,\beta^+)\). Thus power substitution transfers the complete sharp traffic extrema, not only the positive roots.

If \(a,b,d,\beta\) are rational, both fiber endpoints are rational. The \(q\)-th roots used in the constant-\(k_j\) construction are therefore unnecessary for exact rational certification.

### 13.3 Exact budgets for powered prescribed roots

Let \(N=2r-1\) be odd, with \(r\ge2\), and prescribe distinct positive numbers

$$
0< z_1< \cdots< z_N.
$$

Fix \(\lambda>0\) and an integer \(q\ge1\). Define

$$
F_q(x)=-\lambda\prod_{i=1}^{N}(x^q-z_i^q),
\qquad
S_q=\sum_{i=1}^{N}z_i^q,
\qquad
T_q=\sum_{i=1}^{N}z_i^{-q}.
$$

**Theorem P2 (sharp budget for the complete powered drift).** The drift \(F_q\), of maximal catalytic order \(qN-1\), has a realization in the prescribed absolute reservoir window \([a,b]\) if and only if

$$
a\le T_q^{-1/q},
\qquad
b\ge S_q^{1/q}.
$$

Equivalently, \(a^qT_q\le1\) and \(S_q\le b^q\). If both fine bath channels at every order must be strictly positive, both inequalities must be strict; strict inequalities also suffice.

The odd-indexed \(z_i\) are exactly its \(r\) hyperbolic stable positive equilibria, and the even-indexed \(z_i\) are hyperbolic unstable. When the absolute position of the reservoir window is free, the minimum ratio for this complete drift is

$$
R_q(z)=(S_qT_q)^{1/q}.
$$

**Proof.** Apply P1 to

$$
g(y)=-\lambda\prod_{i=1}^{N}(y-z_i^q),
$$

and apply Theorem 8.1 to its positive roots \(z_i^q\) and the coarse window \([a^q,b^q]\). The stability statement follows from P1.1, or directly from the signs of the product. Strict positivity of all fine bath channels implies positivity of all coarse channels and strict coarse bath ratios, proving strict necessity. Lifting a strictly positive coarse realization proves strict sufficiency. \(\square\)

For a direct check of necessity, let \(e_k\) denote the elementary symmetric polynomials in the coarse roots \(z_i^q\). The fine coefficient prefix ending at index \(q\) is
\(\lambda(e_N-a^qe_{N-1})\), and the suffix beginning at \(q(N-1)\) is
\(\lambda(e_1-b^q)\). Their required signs give the two inequalities in P2.

The positive multiplier that preserves the phase portrait is explicit. With

$$
f_0(x)=-\lambda\prod_{i=1}^{N}(x-z_i),
$$

we have

$$
F_q(x)=f_0(x)H_q(x),
\qquad
H_q(x)=\prod_{i=1}^{N}
\left(\sum_{\ell=0}^{q-1}x^\ell z_i^{q-1-\ell}\right).
$$

The polynomial \(H_q\) has strictly positive coefficients and is positive for \(x\ge0\). Thus the complete positive phase portrait is unchanged; the speed along it changes. This is not preservation of the complete deterministic drift.

For \(N\ge2\), each of

$$
\left(\sum_i z_i^q\right)^{1/q},
\qquad
\left(\sum_i z_i^{-q}\right)^{1/q}
$$

is strictly decreasing for real \(q>0\), by strict monotonicity of finite positive \(\ell_p\) norms. Consequently \(R_q\) strictly decreases and

$$
\lim_{q\to\infty}R_q=\frac{z_N}{z_1},
\qquad
\frac{z_N}{z_1}< R_q\le
N^{2/q}\frac{z_N}{z_1}.
$$

The strict lower bound follows because each sum contains at least two positive terms. The upper bound follows from
\(S_q\le Nz_N^q\) and \(T_q\le Nz_1^{-q}\). The network construction always uses integer \(q\). Real \(q\) is used here only to express norm monotonicity and limits, not to introduce noninteger mass-action exponents.

### 13.4 Prescribed roots with unrestricted finite catalytic order

**Theorem P3 (complete window obstruction).** Let \(N\ge3\) be odd and let \(z_1< \cdots< z_N\) be distinct positive numbers. A reversible two-reservoir mass-action realization of some finite catalytic order has exactly these positive equilibria, all simple with alternating stability beginning and ending stable, if and only if

$$
a< z_1< \cdots< z_N< b.
$$

An explicit sufficient choice is \(F_q\) from P2, with integer \(q\ge1\) satisfying

$$
q\ge
\frac{\log N}
{\min\{\log(z_1/a),\log(b/z_N)\}},
\qquad
m=qN-1.
$$

Equality in this sufficient order bound is allowed when absent channels are permitted. A strict bound suffices when both bath channels at every order must be strictly positive.

**Proof of necessity.** For \(0< x< a\), every occupied term
\(c_nx^n(K_n-x)\) is positive; for \(x>b\), every such term is negative. Thus every positive equilibrium lies in \([a,b]\). If \(a\) itself is an equilibrium, all nonnegative terms
\(c_na^n(K_n-a)\) must vanish. Hence \(K_n=a\) for every occupied channel and

$$
f(x)=(a-x)Q(x),
\qquad Q(x)>0\quad(x>0).
$$

Then \(a\) is the only positive equilibrium. The same argument applies to \(b\). Since \(N\ge3\), neither boundary can be a root.

**Proof of sufficiency and the order bound.** Put

$$
\delta=\min\{\log(z_1/a),\log(b/z_N)\}>0.
$$

If \(q\delta\ge\log N\), then

$$
a^qT_q
=\sum_i(a/z_i)^q
\le N(a/z_1)^q\le1,
$$

and

$$
\frac{S_q}{b^q}
=\sum_i(z_i/b)^q
\le N(z_N/b)^q\le1.
$$

Theorem P2 gives the realization and exactly the specified positive roots. Every root has a finite nonzero derivative. Thus the construction supplies \(r=(N+1)/2\) hyperbolic stable states and does not count a multiple root as several states. \(\square\)

**Corollary P3.1 (prescribed stable levels).** For \(r\ge2\) and \(s_1< \cdots< s_r\), a realization of some finite catalytic order has exactly these hyperbolic stable positive equilibria if and only if

$$
a< s_1< \cdots< s_r< b.
$$

Choose one unstable separator in each open interval
\((s_j,s_{j+1})\) and apply P3. The resulting number of unstable positive equilibria is exactly \(r-1\). Over all reservoir windows and catalytic orders, the infimum ratio for these stable levels is

$$
\frac{s_r}{s_1},
$$

and is not attained. Necessity follows from strict inclusion. Sufficiency follows by taking \(a< s_1\) and \(b>s_r\) arbitrarily close to the stable endpoints. This differs from the saturated-degree stable-position infimum
\((1+\sqrt{S_*T_*})^2\) in Section 8.

For \(r=1\), a single stable level \(s\) can be realized at order zero for every \(s\in[a,b]\), including either endpoint.

**Corollary P3.2 (stable-state counts at fixed affinity).** For every fixed reservoir ratio \(R=b/a>1\) and every finite integer \(r\ge2\), a realization of some finite catalytic order has exactly \(r\) hyperbolic stable positive equilibria. Therefore a bound on the number of stable states cannot depend only on positive affinity in this ideal channel family; it must impose an additional restriction, such as catalytic order or separation.

### 13.5 Explicit catalytic order and affinity tradeoff

Put \(N=2r-1\) and \(A=\log R>0\). For every positive integer \(q\) satisfying

$$
qA>2\log N,
$$

some \(N\) distinct positive roots sufficiently close to \(\sqrt{ab}\) satisfy P2. In particular,

$$
q=\left\lfloor\frac{2\log N}{A}\right\rfloor+1,
\qquad
m=qN-1
$$

is a sufficient catalytic-order ceiling for exactly \(r\) stable states. If \(2\log N/A\) is not an integer, its ceiling already satisfies the strict inequality; the displayed floor-plus-one choice handles all cases.

An explicit choice of simple roots is

$$
\varepsilon=\frac12\left(\frac A2-\frac{\log N}{q}\right)>0,
\qquad
z_i=\sqrt{ab}\,
\exp\left[
\frac{2\varepsilon}{N-1}
\left(i-\frac{N+1}{2}\right)
\right].
$$

Indeed,

$$
\max_i\left|\log\frac{z_i}{\sqrt{ab}}\right|=\varepsilon
$$

and

$$
\sum_i\exp\left(q\log\frac{z_i}{\sqrt{ab}}\right)
\le Ne^{q\varepsilon}< e^{qA/2}.
$$

The same estimate applies to the reciprocal roots. Thus both feasibility inequalities have strict slack.

For a specified order ceiling \(M\), set

$$
q=\left\lfloor\frac{M+1}{N}\right\rfloor.
$$

If \(q\ge1\) and \(R>N^{2/q}\), the class of order at most \(M\) contains a realization with at least \(r\) stable states. This is a sufficient capacity bound, not an exact classification for every \(M\).

At fixed \(R\), the explicit construction satisfies

$$
m\le
(2r-1)\left[
\frac{2\log(2r-1)}{\log R}+1
\right]-1
=\frac4{\log R}\,r\log r+O(r).
$$

Consequently, if \(C_M(R)\) is the maximum number of hyperbolic stable positive equilibria at order at most \(M\), then

$$
\liminf_{M\to\infty}
\frac{C_M(R)\log M}{M}
\ge\frac{\log R}{4}.
$$

The general polynomial-degree bound

$$
C_M(R)\le\left\lfloor\frac{M+2}{2}\right\rfloor
$$

still applies. The logarithmic gap between the constructive bound and this degree bound remains open here; these estimates are not a sharp fixed-order capacity law.

The three-state result of Section 9 also lifts: order \(6q-1\) supports three stable states whenever

$$
R>(27/2)^{1/q}.
$$

This is the exact threshold within the class \(g(x^q)\) with
\(\deg g\le6\). It is not an optimality assertion for every polynomial of catalytic order \(6q-1\).

### 13.6 Capacity with a positive logarithmic clearance

Let \(N=2r-1\ge3\) and require a fixed clearance \(\eta>0\) between every consecutive pair of positive equilibria:

$$
\log(z_{i+1}/z_i)\ge\eta
\qquad(1\le i< N).
$$

**Theorem P4 (sharp finite-\(q\) budget in the power family).** Among the drifts \(F_q\) with \(N\) simple positive roots satisfying this clearance, the minimum achievable reservoir ratio is

$$
R_q(N,\eta)=
\left[
\frac{\sinh(Nq\eta/2)}
{\sinh(q\eta/2)}
\right]^{2/q}.
$$

Equality is attained by geometrically spaced roots and an admissible finite-rate realization. Rescaling centers the roots in the required window, so this is an exact window criterion, not merely an asymptotic bound.

**Proof.** Apply Theorem 8.3 to the coarse roots \(y_i=z_i^q\), whose consecutive logarithmic clearance is \(q\eta\), and then apply P1. A geometric fine root tuple attains equality. \(\square\)

The logarithm of this budget is

$$
A_q(N,\eta)
=(N-1)\eta+
\frac2q\log\left(
\sum_{k=0}^{N-1}e^{-qk\eta}
\right).
$$

It strictly decreases to \((N-1)\eta\), with

$$
0< A_q(N,\eta)-(N-1)\eta
\le
\min\left\{
\frac{2\log N}{q},
\frac2q\log\frac1{1-e^{-q\eta}}
\right\}.
$$

Strict decrease also follows from the norm monotonicity in P2 applied to a fixed geometric tuple.

**Theorem P5 (sharp clearance criterion over all finite orders).** A two-reservoir realization of some finite catalytic order has exactly \(r\) hyperbolic stable positive equilibria and logarithmic clearance \(\eta\) between all \(2r-1\) consecutive positive equilibria if and only if

$$
\log(b/a)>2(r-1)\eta.
$$

The affinity infimum is \(2(r-1)\eta\) and is not attained for \(r\ge2\). If

$$
\delta=\log(b/a)-(N-1)\eta>0,
$$

then the sufficient integer choice

$$
q\ge\frac{2\log N}{\delta},
\qquad q\ge1,\qquad m=qN-1
$$

follows from P4. Its exact hyperbolic-sine expression can certify smaller \(q\).

**Proof.** Necessity holds for every network in the model. By the necessity argument in P3, all its positive equilibria are strictly inside \((a,b)\). Their logarithmic span is therefore strictly less than \(\log(b/a)\), while the clearance condition makes that span at least \((N-1)\eta\). Sufficiency follows from P4 and the limit of \(A_q\). Only the sufficiency construction uses power lifting; arbitrary networks need not have that form. \(\square\)

For fixed \(A=\log(b/a)>0\) and \(\eta>0\), the maximum possible \(r\) over all finite orders in this full-clearance class is

$$
\left\lceil\frac{A}{2\eta}\right\rceil.
$$

When \(A/(2\eta)\) is an integer, the strict inequality in P5 excludes the next state.

If only successive stable readout levels must differ in logarithmic concentration by \(\eta_s>0\), with no separate separator clearance, the exact criterion over all finite orders becomes

$$
\log(b/a)>(r-1)\eta_s.
$$

Place unstable roots at geometric midpoints and apply P5 with
\(\eta=\eta_s/2\). The corresponding infimum is again not attained for \(r\ge2\).

### 13.7 Scope and limitations

All results above concern the stated one-species, reversible, unit-jump, ideal mass-action class with finite coefficients. P1 transfers feasibility and root stability under a specified change of reservoir concentrations; it does not identify the finite-volume stochastic processes of the coarse and fine models.

The P2 threshold is exact for the specified complete polynomial \(F_q\), and P4 is exact within that family for a specified \(q\). Neither gives the sharp capacity curve for arbitrary fixed maximal catalytic order. In contrast, P3 and P5 are globally sharp when any finite catalytic order may be chosen: their necessary bounds hold for every allowed network, and power lifting supplies sufficiency.

Every constructed equilibrium has a nonzero hyperbolic derivative, but no uniform lower bound on relaxation rates or barriers is asserted as \(r\) or \(q\) varies. Multiplying \(\lambda\) can impose a time normalization at one state; it does not by itself control every state's lifetime.

The roots and clearances are distinct throughout the stated simple-root constructions. The degree \(qN\) is not a count of positive roots: there are exactly \(N\) positive equilibria. Comparisons with general kinetic or chemical realizations using a positive time multiplier must retain the additional fixed-two-reservoir and local detailed-balance restrictions imposed here; the mathematical construction alone does not establish priority.

### 13.8 Exact checks of the fiber formulas

A deterministic rational-arithmetic sweep used seed \(9074\), powers
\(q=1,\ldots,6\), coarse degrees \(d=1,\ldots,6\), and \(20\) generated feasible coarse realizations for each pair \((q,d)\). It checked both fiber endpoints in every case: \(1{,}440\) constructed fine realizations in total. Every fine channel inequality and the terminal leading coefficient were verified exactly, and every check passed.

These finite computations supplement the proof of P1.2. They do not replace its all-parameter argument or constitute independent mathematical review.

### 13.9 An exact minimal-power certificate algorithm

For rational data
\(0< a< z_1< \cdots< z_N< b\) and rational \(\lambda>0\), define

$$
L(q)=\sum_i(a/z_i)^q,
\qquad
U(q)=\sum_i(z_i/b)^q.
$$

Both sums strictly decrease to zero as the positive integer \(q\) increases. Theorem P2 says that \(q\) is feasible precisely when

$$
L(q)\le1,\qquad U(q)\le1.
$$

Double \(q\) until both inequalities hold, then use integer binary search to find the smallest feasible \(q\). All comparisons are rational and exact. The coarse least coefficients from Theorem 8.1, followed by the lower-fiber formulas in P1.2, produce a completely rational realization, including its split between the two reservoirs.

This is a terminating exact certificate algorithm for the prescribed-root power family. It does not establish that the resulting order is smallest among arbitrary polynomials.

### 13.10 Reproduction and exact network examples

The rational sweep in Section 13.8 is implemented by the function
\(\mathrm{exact\_fiber\_sweep}\) in the script
*code/power_lift_certificate.py*. It uses the stated seed and parameter ranges and Python's exact rational arithmetic throughout.

The script ran successfully and produced
*results/power_lift_certificate.json* (\(87{,}874\) bytes). This file contains the producing script's SHA-256, every coarse and fine polynomial coefficient, all forward and reverse coefficients for both reservoirs, the exact budget sums, infeasibility at \(q-1\), and the exact root derivatives.

The following three full network certificates passed.

| Reservoir window | Five prescribed positive roots | Minimum \(q\) in the power family | Maximum catalytic order | Stable positive roots |
|---|---|---:|---:|---|
| \([1,2]\) | \(6/5,\ 7/5,\ 3/2,\ 8/5,\ 9/5\) | \(7\) | \(34\) | \(6/5,\ 3/2,\ 9/5\) |
| \([1,6/5]\) | \(21/20,\ 43/40,\ 11/10,\ 9/8,\ 23/20\) | \(21\) | \(104\) | \(21/20,\ 11/10,\ 23/20\) |
| \([1,2]\) | \((7/5)(11/10)^i,\ i=-2,-1,0,1,2\) | \(6\) | \(29\) | \(140/121,\ 7/5,\ 847/500\) |

The last example has exact consecutive logarithmic clearance
\(\log(11/10)\). Its affinity-infimum ratio over all finite orders is
\((11/10)^4\), strictly below the actual ratio \(2\), as required. All three examples have reservoir ratios strictly below \(27/2\). Their larger catalytic ceilings explain why they do not contradict the order-five threshold in Section 9.

From the continuation directory, reproduce all examples and the rational sweep with:

~~~sh
python code/power_lift_certificate.py
~~~

These records establish reproducibility of the listed exact finite examples. They do not constitute external peer review or proof-assistant verification.


## 14. Sharp packing of adjacent bidirectional retention barriers

Quasipotential descriptions and thermodynamic bounds on transitions between attractors are established [11,15]. Here the optimization is over all finite-order legal networks with the same reservoir endpoints.

### R0. Optimization class and the object being optimized

Fix two reservoirs $0< a< b$, and allow any finite catalytic order. A legal network has

$$
Q(x)=\sum_{i=0}^m c_i x^i,\qquad
P(x)=\sum_{i=0}^m\alpha_i x^i,\qquad
ac_i\leq\alpha_i\leq bc_i,
$$

with $c_i\geq0$, $c_0>0$, $c_m>0$, and drift $f=P-xQ$. The two-bath decomposition is $k_i^a=(bc_i-\alpha_i)/(b-a)$ and $k_i^b=(\alpha_i-ac_i)/(b-a)$. Put $K=P/Q$. Then $a\leq K(x)\leq b$ for every $x>0$.

For an integer $r\geq2$, consider networks with exactly $2r-1$ simple positive equilibria

$$
a< s_0< u_1< s_1< \cdots< u_{r-1}< s_{r-1}< b,
$$

where the $s_j$ are stable and the $u_j$ unstable. Write $n=r-1$. With

$$
V'(x)=\log\frac{xQ(x)}{P(x)}=\log\frac{x}{K(x)},
$$

define the directed adjacent barriers and their minimum

$$
h_j^+=\int_{s_{j-1}}^{u_j}V'(x)\,dx,\quad
h_j^-=-\int_{u_j}^{s_j}V'(x)\,dx,\quad
\mathcal H=\min_{1\leq j\leq n}\{h_j^+,h_j^-\}.
$$

The quantity is a large-volume quasipotential exponent in concentration units. It is not an entropy per transition, an absolute retention time, or a finite-volume error probability. Multiplying every rate by one positive constant leaves it unchanged.

Let $H_r(a,b)$ denote the supremum of $\mathcal H$ over this whole class. Unlike fixed-drift optimization, both the drift and its degree can change here. The supremum will be finite and strictly positive but not attained by a finite network.

### R1. A one-dimensional packing problem

Define

$$
\Delta=\log(b/a),\quad A(x)=\log(x/a),\quad B(x)=\log(b/x),
$$

$$
F(x)=\int_a^x A(t)dt=x\log(x/a)-x+a,
$$

$$
G(x)=\int_a^x B(t)dt=x\log(b/x)+x-a(\Delta+1).
$$

Both $F$ and $G$ are continuous and strictly increasing on $[a,b]$, although their derivatives vanish at one endpoint. They have continuous inverses on their respective ranges, and $F(x)+G(x)=\Delta(x-a)$.

For $h>0$, define the greedy up/down maps wherever their inverse arguments lie in these ranges:

$$
U_h(x)=F^{-1}(F(x)+h),\qquad
D_h(u)=G^{-1}(G(u)+h),\qquad M_h=D_h\circ U_h.
$$

#### Theorem R1 (unique optimal packing and scalar shooting)

There is exactly one positive $h=H$ for which

$$
t_0=a,\qquad v_j=U_H(t_{j-1}),\qquad
t_j=D_H(v_j)\quad(1\leq j\leq n),\qquad t_n=b.
\tag{R1}
$$

Every inverse in this equation is defined. The resulting partition is strictly ordered, and all its $2n$ directed envelope areas equal $H$:

$$
F(v_j)-F(t_{j-1})=G(t_j)-G(v_j)=H.
$$

The value $H$ is also the maximum, over all ordered partitions

$$
a=t_0\leq v_1\leq t_1\leq\cdots\leq v_n\leq t_n=b,
$$

of the minimum of those $2n$ envelope areas.

##### Proof

The partition set is compact and its minimum-area functional is continuous, so a maximum exists. A strictly ordered partition gives positive areas, so the maximum is positive. For any proposed $h>0$, a partition with all areas at least $h$ exists if and only if the greedy recursion starting at $a$ is defined for all $n$ cells and its final point is at most $b$. Indeed, any such partition dominates the greedy points by induction, since $F,G$ and their inverses are increasing. Conversely, a successful greedy recursion can be made into a partition ending at $b$ by enlarging its final down interval; this preserves all area lower bounds.

If a maximal feasible $h$ had greedy endpoint strictly below $b$, all inverse arguments in its recursion would be strictly inside their upper ranges. Continuity of the finite recursion would permit a larger $h$, a contradiction. Therefore its endpoint is $b$. Each greedy intermediate point is a strictly increasing function of $h$ whenever defined, so two different positive values cannot both end at $b$. Positive $h$ also makes every subinterval nonzero. This proves all assertions. QED.

This is a scalar shooting characterization with monotone inverse functions. It does not require optimizing polynomial coefficients or guessing a catalyst order.

### R2. Universal barrier upper bound

For every legal network,

$$
-B(x)\leq V'(x)\leq A(x),\qquad a\leq x\leq b.
\tag{R2}
$$

Consequently $h_j^+\leq F(u_j)-F(s_{j-1})$ and $h_j^-\leq G(s_j)-G(u_j)$. If $\mathcal H=h>0$, induction gives

$$
M_h^{\circ j}(a)< s_j\quad(1\leq j\leq n).
$$

The strictness follows already from $a< s_0$ and strict increase of the maps. The inverses are defined because the actual roots supply feasible upper endpoints. In particular the final greedy point is strictly below $b$. Theorem R1 then implies

$$
\mathcal H< H.
\tag{R3}
$$

The same upper bound applies to any chosen consecutive string of $r$ stable states in a larger network, provided the intervening roots are simple and there are no extra roots inside those adjacent intervals. The main optimization uses exactly $r$ stable states.

### R3. Thermodynamically legal feedback approximation

#### Lemma R2 (positive-coefficient density with fixed reservoirs)

Let $K_*(x)$ be smooth on $(0,\infty)$, constant near $0$ and for sufficiently large $x$, and take all its values in a fixed compact subinterval of $(a,b)$. On every compact positive $x$ interval there is a sequence of legal polynomial networks for which $K_m=P_m/Q_m$ converges to $K_*$ together with its first derivative. Every coefficient at every order can be split into two strictly positive bath channels.

##### Proof

Fix a scale $\ell>0$, set $u=x/(\ell+x)$, and define $k(u)=K_*(\ell u/(1-u))$ with its constant endpoint extensions. This is smooth on $[0,1]$. Its Bernstein polynomial is

$$
\mathcal B_mk(u)=\sum_{i=0}^m {m\choose i}k(i/m)u^i(1-u)^{m-i}.
$$

After substituting $u$, it is exactly the legal feedback ratio

$$
Q_m(x)=(\ell+x)^m,\quad
P_m(x)=\sum_{i=0}^m {m\choose i}k(i/m)\ell^{m-i}x^i.
\tag{R4}
$$

The coefficients satisfy $c_i={m\choose i}\ell^{m-i}>0$ and $\alpha_i/c_i=k(i/m)\in(a,b)$, so both bath coefficients are positive. For completeness, uniform convergence follows from uniform continuity and the binomial representation: split the expectation of $|k(I/m)-k(u)|$ into $|I/m-u|\leq\delta$ and its complement, whose probability is at most $1/(4m\delta^2)$. The derivative identity

$$
(\mathcal B_mk)'(u)=m\sum_{i=0}^{m-1}{m-1\choose i}
[k((i+1)/m)-k(i/m)]u^i(1-u)^{m-1-i}
$$

and uniform continuity of $k'$ similarly give uniform derivative convergence: each bracket times $m$ is a local average of $k'$, and $i/m$ differs from $i/(m-1)$ by at most $1/m$. Composition with the smooth coordinate change gives $C^1$ convergence on compact positive intervals. These are classical Bernstein approximation facts; their translation into fixed-reservoir mass-action coefficients is the point used here. QED.

#### Lemma R3 (root preservation)

Suppose $K_*(x)-x$ has exactly $2r-1$ zeros in $[a,b]$, all simple, with positive sign at $a$ and negative sign at $b$. Then the approximants in Lemma R2, for all sufficiently large $m$, have exactly the same number and order of positive roots and the same stability types, with corresponding roots converging. Their directed adjacent barriers converge.

##### Proof

Choose disjoint small closed neighborhoods of the roots on which the derivative of $K_*-x$ has a fixed nonzero sign. On their complement the continuous function has a strictly positive minimum absolute value. $C^1$ convergence implies that each neighborhood contains exactly one zero and that the complement contains none. All positive roots of any legal approximant lie in $(a,b)$ because $a< K_m(x)< b$. Thus there are no extra positive roots outside the checked compact interval. Since $Q_m>0$, the sign of $f_m'=Q_m(K_m'-1)$ at a root is the same as that of $K_m'-1$. Uniform convergence of $\log(x/K_m(x))$ and convergence of integration endpoints give convergence of every barrier. QED.

### R4. Sharpness and nonattainment

#### Theorem R4 (exact capacity-retention frontier)

The supremum $H_r(a,b)$ equals the unique shooting value $H$ in Theorem R1. It is approached by networks of finite, increasing catalytic order, with exactly $r$ hyperbolic stable states, exactly $r-1$ hyperbolic unstable states, and strictly positive channels to both reservoirs at every admitted order. No finite network in the stated class attains it.

##### Proof of sharpness

Use the optimal partition $(t_j,v_j)$ from R1. The desired limiting slope is $A(x)$ on each $(t_{j-1},v_j)$ and $-B(x)$ on each $(v_j,t_j)$. It is the slope obtained by switching the effective feedback concentration between $a$ and $b$. Its directed areas all equal $H$, but its discontinuities and endpoint minima are not themselves a finite-network construction.

We now approximate it by smooth legal feedbacks with precisely the required roots. Choose small $\varepsilon>0$, put $a_\varepsilon=a+\varepsilon$, $b_\varepsilon=b-\varepsilon$, and choose transition neighborhoods of all interior partition points so small that they are disjoint and lie strictly inside $(a_\varepsilon,b_\varepsilon)$. Away from these neighborhoods use the slope $\log(x/a_\varepsilon)$ on up intervals and $\log(x/b_\varepsilon)$ on down intervals. Near an interior stable point, interpolate using

$$
W(x)=\log(x/b_\varepsilon)+\chi(x)\log(b_\varepsilon/a_\varepsilon),
\tag{R5}
$$

where a smooth step $\chi$ increases from $0$ to $1$. Its derivative is positive at every zero of $W$, so the transition contains exactly one simple stable root. Near an unstable point use a decreasing step. It can be chosen so that its derivative is sufficiently negative wherever $W$ can vanish: the zero condition is

$$
\chi(x)=\frac{\log(b_\varepsilon/x)}{\log(b_\varepsilon/a_\varepsilon)}.
$$

On that fixed interior neighborhood the right-hand side stays in a compact subinterval of $(0,1)$. A fixed smooth strictly decreasing step, compressed to a sufficiently small interval, has derivative less than $-1/[x\log(b_\varepsilon/a_\varepsilon)]$ throughout the corresponding middle range of its values. Hence $W'< 0$ at any zero; endpoint signs and monotonic crossing give exactly one simple unstable zero. More explicitly, all potential zeros are confined to that middle range, where $W$ is strictly decreasing; outside it the sign is fixed.

Use the constant feedback $a_\varepsilon$ below the first unstable transition, and the constant feedback $b_\varepsilon$ above the last. These give the two remaining simple stable zeros at $a_\varepsilon$ and $b_\varepsilon$. Internal stable transitions supply the other $r-2$ stable zeros. Formula R5 always satisfies $K_*(x)=x\exp[-W(x)]\in[a_\varepsilon,b_\varepsilon]$. It glues smoothly to the constant feedback pieces, which can be continued to $0$ and infinity. There are exactly $2r-1$ roots.

As $\varepsilon$ and the transition widths tend to zero, these roots tend to the optimal partition points, and $W$ tends in $L^1([a,b])$ to the desired alternating slope. All $2n$ directed barriers therefore tend to $H$. Lemmas R2 and R3 then approximate each smooth feedback by a finite legal mass-action network with the same root count and arbitrarily close barriers. A diagonal choice gives networks with $\mathcal H\to H$. Inequality R3 proves nonattainment. QED.

The proof supplies no practical small-order bound for near-optimal retention. The power construction in the companion geometry theorem has a quantitative order bound for prescribed roots, but it is not asserted to be retention-optimal.

### R5. Explicit two-state optimum and all-state bounds

Define the logarithmic mean and a positive thermodynamic concentration budget

$$
L=\frac{b-a}{\log(b/a)},\qquad I=a+b-2L.
\tag{R6}
$$

#### Corollary R5 (two states)

The optimal limiting separator is $L\in(a,b)$ and

$$
H_2(a,b)=F(L)=L\log(L/a)-L+a.
\tag{R7}
$$

Indeed, the two equal areas are $F(v)=G(b)-G(v)$. Since $F+G=\Delta(x-a)$, this gives $v=a+G(b)/\Delta=(b-a)/\Delta$. The logarithmic mean lies strictly between $a$ and $b$, for example by the integral mean value theorem for $1/x$.

#### Theorem R6 (finite-state sandwich and sharp large-state limit)

For every integer $r\geq2$,

$$
\frac{I}{r}< H_r(a,b)< \frac{I}{r-1},
\qquad
\lim_{r\to\infty}(r-1)H_r(a,b)=I.
\tag{R8}
$$

In particular the relative error of replacing $H_r$ by $I/(r-1)$ is explicitly bounded by $1/r$ when normalized by that upper approximation. Also $H_{r+1}< H_r$.

##### Proof

Put $w(x)=A(x)B(x)/\Delta$. Direct integration yields

$$
\int_a^b w(x)dx=a+b-2(b-a)/\Delta=I>0.
$$

Consider one optimal cell $[s,u,t]$ with $\int_s^u A=\int_u^t B=H_r$. Since $A+B=\Delta$,

$$
\int_s^t w-H_r
=\frac1\Delta\left[
\int_s^u A(x)(A(u)-A(x))dx
+\int_u^t B(x)(B(u)-B(x))dx\right].
\tag{R9}
$$

Both terms are strictly positive. Moreover $A(u)-A(x)\leq\log(u/s)$ on the up interval and $B(u)-B(x)\leq\log(t/u)$ on the down interval, with strict integral inequalities. Consequently

$$
0< \int_s^t w-H_r< \frac{H_r}{\Delta}\log(t/s).
$$

Summing over the $n=r-1$ cells telescopes the logarithms to $\Delta$ and gives $0< I-nH_r< H_r$. This is R8 and its limit. Strict decrease in $r$ follows because the first $n$ greedy cells at $H_r$ already reach $b$, whereas any positive additional cell needs extra space; continuity and uniqueness of shooting imply a strictly smaller value. QED.

The endpoints in R8 are estimates of the exact shooting value, not claimed optimal substitutes for it. Under a common concentration scaling, $H_r(ca,cb)=cH_r(a,b)$ and $I(ca,cb)=cI(a,b)$. At fixed geometric center $s=\sqrt{ab}$ and small affinity $\Delta$,

$$
I=2s\left[\cosh(\Delta/2)-\frac{2\sinh(\Delta/2)}\Delta\right]
=\frac{s\Delta^2}{6}+O(\Delta^4).
$$

This is a joint concentration-window and affinity constraint; affinity alone without a concentration scale does not fix $I$.

### R6. Exact logical scope of stochastic retention

For each fixed network, the inherited finite-chain large-volume exit theorem applies separately to compact sign-consistent basins with positive endpoints. An interior stable state has exit exponent equal to the smaller of its two adjacent barriers. At an extreme stable state, the definition directly measures neighboring separator crossings without asserting an absorbing boundary condition outside the memory range. A suitable artificial outer boundary with a larger barrier is not guaranteed: on the left, $K\leq b$ implies $\int_\ell^{s_0}\log(K(x)/x)dx\leq s_0[1+\log(b/s_0)]$ for every $0< \ell< s_0$, which can be much smaller than the inward-barrier optimum for a wide reservoir window.

In particular the theorem proves the exact optimum of the minimum adjacent bidirectional barrier. To interpret it as a global compact-readout exit exponent for every state, the outer boundaries must be specified and their additional barriers checked. It does not supply a uniform finite-volume theorem over increasing catalyst order or state count. The correct order is: choose a finite network; take its large-volume limit; then optimize the resulting exponent. A simultaneous limit in $m,r,\Omega$ requires further estimates. Common rescaling of all rates changes mean lifetimes while preserving $H_r$, so no absolute lifetime bound follows without a clock normalization.

Finite reaction order, catalytic complexity, rate dynamic range, the cost of writing/erasing, finite-volume prefactors, and a bimolecular implementation are distinct resources. None is claimed controlled by the all-order frontier. The separate finite-chain concavity criterion provides a conditional finite-volume comparison rather than removing these qualifications.


### R7. Numerical illustration and catalytic cost

For $a=1,b=2,r=3$, monotone shooting gives $H_3\approx0.0483835188258$. The limiting equal-area partition is approximately $(1,1.3268150,1.4606372,1.5765172,2)$. These are floating-point evaluations of Theorem R1, not certified numerical intervals. The reproduction program checks 21 frontier cases and the equal-area residuals.

A smooth feedback with endpoint margin $0.015$ and transition half-width $0.015$ illustrates the construction. Its Bernstein approximants at orders $200$ and $800$ have only three detected roots and therefore do not realize the requested three stable states. Orders $3200$ and $12800$ have five detected roots, with minimum adjacent barriers approximately $0.01314835$ and $0.02920351$. Root counts here are numerical grid/bracketing diagnostics; Lemma R3 supplies the all-sufficiently-large-order proof, and no practical minimal order is asserted. The smooth feedback itself remains below the frontier because its smoothing parameters are fixed.

![The left panel numerically evaluates the exact shooting characterization. The right panel illustrates a legal smooth feedback and its finite-order approximation; crossings with the diagonal alternate in stability. Numerical curves do not replace the proofs, and the displayed order is not claimed optimal.](figures/capacity_retention.png)


## 15. Exact finite-volume ordering and its reliability boundary

### 1. What closes and what remains open

This note proves an exact necessary and sufficient curvature criterion for robustness of finite-chain discounted residence times to arbitrary pointwise increases of birth and death rates that preserve their difference. A nonincreasing microscopic drift makes this criterion hold at every discount, for every starting state and every finite noise increase. Applied to the inherited chemical realization lattice, it gives simultaneous exact finite-volume extrema of mean readout-window exit times and all exponentially discounted residence objectives. A direct falling-factorial estimate supplies an explicit sufficient volume threshold on any concentration window where the macroscopic drift derivative is bounded strictly below zero.

This is a two-sided absorbing-window result. A small readout window around a stable concentration can meet the hypothesis even when the entire interval between adjacent unstable roots does not. It therefore does **not** settle arbitrary finite-volume full-basin monotonicity for the chemical class. It also does not give an all-time survival-probability ordering. The latter distinction is genuine: an exactly certified four-interior-state birth-death example has a single inward drift sign change and nonincreasing drift, smaller mean exit times after common noise is added, and strictly larger survival probabilities at time 2 from every starting state. That example is in the general birth-death class; it is not asserted to have a two-reservoir mass-action realization.

A separate classical capacity construction gives a directly computable finite-volume failure-probability certificate for any chosen chemical network. This helps translate a barrier discussion into an explicit error tolerance and holding time without pretending that a quasipotential exponent is an operational reliability guarantee.

The elementary resolvent, positive-kernel, uniformization and electrical-network methods used below belong to established birth-death theory. A nearby primary reference for discrete-gradient, Feynman–Kac and stochastic-comparison methods is Chafaï–Joulin [14]. Its stated comparison hypotheses differ from the common-rate increment studied here. A limited search did not identify this precise combination of conclusions; that does not establish priority.

### 2. Setup and a sharp robust-order criterion

Let the finite state space be the integers from $A$ to $B$, with absorbing endpoints, and let $I=\{A+1,\ldots,B-1\}$ be nonempty. At each interior state let $\lambda_i>0$ and $\delta_i>0$. On functions extended by zero at the endpoints, write

$$
(Lv)_i=\lambda_i(v_{i+1}-v_i)+\delta_i(v_{i-1}-v_i),\qquad
\mu_i=\lambda_i-\delta_i,\qquad
(\Delta^2v)_i=v_{i+1}-2v_i+v_{i-1}.
$$

For a vector $q\geq0$, put

$$
\lambda_i^q=\lambda_i+q_i,\qquad \delta_i^q=\delta_i+q_i,
\qquad L^q=L+D_q\Delta^2,
$$

where $D_q$ is diagonal. Both chains have the same instantaneous drift $\mu_i$. Let $\tau$ and $\tau^q$ be their absorption times. For $z\geq0$ define

$$
u_z(i)=\mathbb E_i\!\left[\int_0^\tau e^{-zt}\,dt\right]
       =[(zI-L)^{-1}{\bf1}]_i.
\tag{F1}
$$

At $z=0$ this is the mean exit time. At $z>0$,

$$
\mathbb E_i[e^{-z\tau}]=1-z u_z(i).
\tag{F2}
$$

Every entry of $G_z^q=(zI-L^q)^{-1}$ is strictly positive. One direct proof is to integrate the killed transition kernel against $e^{-zt}$: for any two interior states a nearest-neighbor path connecting them stays in the interior and has positive probability in positive time. Absorption is almost sure with a finite mean on this finite chain, so the integral also exists at $z=0$.

#### Theorem F1. Necessary and sufficient criterion

For a fixed baseline chain and fixed $z\geq0$, the following are equivalent:

1. For every vector $q\geq0$, $u_z^q(i)\leq u_z(i)$ at every starting state.
2. $\Delta^2u_z(i)\leq0$ at every interior state.

The exact comparison identity is

$$
u_z^q-u_z=G_z^q D_q\Delta^2u_z.
\tag{F3}
$$

If the curvature is strictly negative on at least one state where $q_i>0$ and is nonpositive everywhere, then the ordering is strict at every starting state.

**Proof.** Applying $zI-L^q$ to $u_z^q-u_z$ gives $D_q\Delta^2u_z$, which proves (F3). Positivity of $G_z^q$ proves sufficiency and the strict version. Conversely, if $\Delta^2u_z(j)>0$, choose $q$ positive only at $j$. Then the right side of (F3) is strictly positive at every interior state, contradicting statement 1. QED.

The quantifier “every pointwise $q$” is essential to necessity. The chemical realization class supplies a restricted family of $q$ vectors, so the curvature criterion is sufficient there but need not be necessary for comparison within that restricted family.

A quantitative byproduct follows when $\Delta^2u_z\leq0$. Put

$$
\eta=\min_i q_i[-\Delta^2u_z(i)],\qquad
\Gamma=\max_i q_i[-\Delta^2u_z(i)].
$$

Since $G_z^q{\bf1}=u_z^q$, (F3) gives

$$
\eta u_z^q(i)\leq u_z(i)-u_z^q(i)\leq\Gamma u_z^q(i).
\tag{F4}
$$

This is a computable finite-change bound. It does not require a perturbative approximation.

### 3. A drift-only sufficient condition at every discount

#### Theorem F2. Nonincreasing drift implies strict discounted concavity

If $\mu_i$ is nonincreasing over the interior states, then

$$
\Delta^2u_z(i)< 0\qquad (i\in I, z\geq0).
\tag{F5}
$$

Consequently, for every nonzero $q\geq0$, every starting state and every $z\geq0$,

$$
u_z^q(i)< u_z(i).
\tag{F6}
$$

For $z>0$ this is equivalently the strict Laplace-transform order

$$
\mathbb E_i[e^{-z\tau^q}]>\mathbb E_i[e^{-z\tau}].
\tag{F7}
$$

No symmetry of the rates, constancy of the added noise, diffusion approximation, or large-volume limit is assumed. An inward drift sign change is physically useful for a memory window but is not required in this theorem.

**Proof.** Extend $u=u_z$ by zero at the endpoints. Let

$$
d_i=u_i-u_{i-1}\quad(A+1\leq i\leq B),\qquad
w_i=d_{i+1}-d_i,
$$

and set $g_i=1-zu_i$. We have $u_i>0$, hence $d_{A+1}>0$ and $d_B< 0$. Also $g_i>0$: it equals 1 at $z=0$ and equals $\mathbb E_i e^{-z\tau}$ when $z>0$. The resolvent equation gives both identities

$$
\lambda_i w_i=-g_i-\mu_i d_i,
\qquad
\delta_i w_i=-g_i-\mu_i d_{i+1}.
\tag{F8}
$$

Suppose $w_i\geq0$ somewhere. The first identity excludes $d_i=0$.

If $d_i>0$, the first identity implies $\mu_i< 0$ and $d_{i+1}\geq d_i>0$. If $i=B-1$ this already contradicts $d_B< 0$. Otherwise, using $g_{i+1}=g_i-zd_{i+1}$ and $\mu_{i+1}\leq\mu_i$, we get

$$
\lambda_{i+1}w_{i+1}
=-g_i+(z-\mu_{i+1})d_{i+1}
\geq -g_i-\mu_i d_i\geq0.
$$

This propagates $w\geq0$ and positive $d$ to the right boundary, again contradicting $d_B< 0$.

If $d_i< 0$, the first identity implies $\mu_i>0$, and the second then forces $d_{i+1}< 0$. If $i=A+1$ this contradicts $d_{A+1}>0$. Otherwise, using $g_{i-1}=g_i+zd_i$ and $\mu_{i-1}\geq\mu_i$, we get

$$
\delta_{i-1}w_{i-1}
=-g_i-(z+\mu_{i-1})d_i
\geq-g_i-\mu_i d_i\geq0.
$$

Thus $d_{i-1}\leq d_i< 0$ and the contradiction propagates to the left boundary. Both cases are impossible, proving strict concavity. Theorem F1 proves the remaining assertions. QED.

Every nonnegative mixture of the discounted residence objectives inherits this common maximizer whenever the mixture is finite. One should name this conclusion as a Laplace-transform or discounted-residence ordering. It is weaker than a comparison of the entire exit-time distribution.

### 4. Exact chemical application with an explicit volume threshold

Keep the inherited two-reservoir model, its fixed polynomial drift

$$
f(x)=\sum_{j=0}^{m+1} f_jx^j,
$$

and its common feasible coefficient extrema $c^-\leq c\leq c^+$. Write

$$
h_j^\Omega(n)=\frac{(n)_j}{\Omega^j}.
$$

The exact population drift is shared by all realizations:

$$
\mu_\Omega(n)=\Omega\sum_{j=0}^{m+1}f_jh_j^\Omega(n).
\tag{F9}
$$

For ordered coefficients $c\leq\widetilde c$, the increments of birth and death rates are the same and nonnegative:

$$
q_\Omega(n)=\Omega\sum_{i=0}^m(\widetilde c_i-c_i)h_{i+1}^\Omega(n)\geq0.
\tag{F10}
$$

These are the inherited exact CME identities, not new derivations of mass-action kinetics. Applying Theorem F2 gives:

#### Corollary F3. Simultaneous finite-volume readout extrema

On any integer absorbing window for which $\mu_\Omega(n)$ is nonincreasing on the interior, $c^-$ maximizes and $c^+$ minimizes $u_z(i)$ for every interior starting state and every $z\geq0$, over the entire realization lattice. Comparison is strict whenever the corresponding coefficient difference produces $q_\Omega(n)>0$ at some interior state. Differences in reaction orders that cannot fire anywhere in the window do not produce a strict comparison.

The condition can be checked exactly from the prescribed drift coefficients without solving for each chemical realization. The identity

$$
\mu_\Omega(n+1)-\mu_\Omega(n)
=\sum_{j=1}^{m+1}j f_j h_{j-1}^\Omega(n)
\tag{F11}
$$

is particularly convenient.

For an a priori bound, suppose $0< \ell< u$ and

$$
f'(x)\leq-\kappa< 0\quad(\ell\leq x\leq u).
$$

Define

$$
C_f(u)=\frac12\sum_{j=3}^{m+1}j|f_j|(j-1)(j-2)u^{j-2}.
\tag{F12}
$$

If $\Omega\ell\geq m$ and $\Omega>C_f(u)/\kappa$, then the microscopic drift is strictly decreasing on the interior of the window

$$
A=\lfloor\Omega\ell\rfloor,\qquad B=\lceil\Omega u\rceil.
\tag{F13}
$$

**Proof of the bound.** For $n/\Omega=x\leq u$ and $n\geq k-1$, all the factors in $h_k^\Omega(n)=\prod_{j=0}^{k-1}(x-j/\Omega)$ lie in $[0,x]$. Telescoping the products gives

$$
0\leq x^k-h_k^\Omega(n)
\leq\frac{k(k-1)}{2\Omega}u^{k-1}.
$$

Insert $k=j-1$ into (F11) and bound each signed coefficient error by its absolute value. The result is

$$
\mu_\Omega(n+1)-\mu_\Omega(n)
\leq f'(n/\Omega)+\frac{C_f(u)}{\Omega}
\leq-\kappa+\frac{C_f(u)}{\Omega}< 0.
$$

Every relevant interior state has concentration in $(\ell,u)$ and has enough molecules for the product estimate by the assumed lower bound on $\Omega\ell$. QED.

For the inherited cubic $f(x)=6-11x+6x^2-x^3$, reservoirs $(1/2,7)$ and endpoints $c^-=(11,0,1)$, $c^+=(12,1,1)$, take $[\ell,u]=[3/4,5/4]$. Then $\kappa=11/16$, $C_f(u)=15/4$, so $\Omega>60/11$ and $3\Omega/4\geq2$ suffice. At $\Omega=16$, absorption at 12 and 20, and initial state 15, exact rational computations give the following rounded values:

| Discount $z$ | Least-traffic residence | Greatest-traffic residence |
|---:|---:|---:|
| 0 | 0.0422891788953 | 0.0362528368862 |
| 1 | 0.0407748913969 | 0.0351361242772 |
| 10 | 0.0307976136981 | 0.0274819994130 |

`finite_verify.py` verifies feasibility, the shared microscopic drift, strict monotonicity, discrete concavity and the ordering using rational arithmetic. These are readout-window results in the inherited normalization, not experimentally calibrated holding times.

### 5. Why mean/Laplace ordering is not all-time reliability ordering

Consider absorbing endpoints 0 and 5 and the following interior rates:

| State | Baseline birth | Baseline death | Shared drift | Common increment |
|---:|---:|---:|---:|---:|
| 1 | 24 | 21 | 3 | 0 |
| 2 | 20 | 28 | -8 | 1 |
| 3 | 1 | 10 | -9 | 0 |
| 4 | 3 | 12 | -9 | 0 |

The drift is nonincreasing and changes sign only once. The mean exit vectors before and after the increment are, respectively,

$$
\left(\frac{218}{1287},\frac{947}{3432},\frac{1931}{5148},\frac{472}{1287}\right),
\qquad
\left(\frac{451}{2667},\frac{1469}{5334},\frac{333}{889},\frac{977}{2667}\right).
$$

Every coordinate of the second vector is smaller. Theorem F2 also gives strict discounted-residence ordering for every discount. Nevertheless, with $S_i(t)=\mathbb P_i(\tau>t)$ and $S_i^q(t)=\mathbb P_i(\tau^q>t)$,

$$
S_i^q(1/10)< S_i(1/10),\qquad S_i^q(2)>S_i(2)
\quad(i=1,2,3,4).
\tag{F14}
$$

Thus the survival curves cross. At time 2 the differences are approximately $(3.07499,5.48941,6.81653,6.25797)\times10^{-6}$, but the proof does not depend on these rounded values.

#### Exact finite-time certificate

Let $P=I+L/50$ and $P^q=I+L^q/50$. Both are substochastic nonnegative rational matrices. Uniformization gives

$$
e^{50t}\,[S^q(t)-S(t)]
=\sum_{k=0}^{\infty}\frac{(50t)^k}{k!}
[(P^q)^k{\bf1}-P^k{\bf1}].
$$

Each coordinate of the vector in square brackets is between -1 and 1. If $x=50t< N+2$, the absolute remainder after term $N$ is bounded by the rational number

$$
R_N(x)=\frac{x^{N+1}}{(N+1)!}\frac{1}{1-x/(N+2)}.
\tag{F15}
$$

At $t=1/10$, $N=50$, every coordinate of the negative truncated sum exceeds $R_N$ in absolute value by a factor greater than $2.66\times10^{29}$. At $t=2$, $N=200$, every positive truncated coordinate exceeds $R_N$ by a factor greater than $6.61\times10^{12}$. `finite_verify.py` performs these comparisons exactly with Python `Fraction`; it also solves the two rational Poisson systems exactly. Hence (F14) is a rigorous fixed-time counterexample, not a simulation or an eigenvalue-only extrapolation.

The example demonstrates a limitation of the general drift-only criterion. It does not prove a corresponding reversal inside the narrower chemical lattice. No claim of such chemical realizability is made here.

### 6. Finite-time error certificates that can actually be used

#### 6.1 Laplace certificate optimized by least traffic

For any $z>0$ and $T>0$, Markov's inequality applied to $e^{-z\tau}$ gives

$$
\mathbb P_i(\tau\leq T)
\leq \min\{1,e^{zT}[1-z u_z(i)]\}.
\tag{F16}
$$

One may take the infimum over $z>0$. Under Corollary F3, least traffic minimizes every member of this family of upper bounds, and therefore its optimized bound as well. This does not mean that least traffic minimizes the actual failure probability at every horizon. To certify a target error $\varepsilon$, it is sufficient to exhibit a specific positive $z$ for which the right side is at most $\varepsilon$.

#### 6.2 Capacity certificate without a drift-monotonicity assumption

Fix an interior reference state $s$. Let $v_s=1$, let $v_A=v_B=0$, and define $v_i$ for other states as the probability of hitting $s$ before absorption. Then $0< v_i\leq1$ and $Lv_i=0$ for $i\ne s$. Put

$$
\kappa_s=-Lv_s
=\lambda_s(1-v_{s+1})+\delta_s(1-v_{s-1})>0.
$$

Since $Lv\geq-\kappa_s v$, positivity of the killed semigroup gives

$$
\mathbb P_i(\tau>T)=(e^{TL}{\bf1})_i
\geq(e^{TL}v)_i\geq v_i e^{-\kappa_sT}.
\tag{F17}
$$

For clarity, the last inequality follows by differentiating $e^{\kappa_st}e^{tL}v$: its derivative is $e^{\kappa_st}e^{tL}(L+\kappa_sI)v\geq0$. In particular,

$$
\mathbb P_s(\tau\leq T)\leq1-e^{-\kappa_sT}\leq\kappa_sT.
\tag{F18}
$$

Thus $\kappa_sT\leq-\log(1-\varepsilon)$ is a sufficient exact finite-volume condition for error at most $\varepsilon$. An initial distribution $\nu$ is handled by replacing $v_i$ in (F17) by $\sum_i\nu_i v_i$.

The constant is computed by one-dimensional resistances. Normalize reversible interior weights by $w_s=1$ and $w_{i+1}/w_i=\lambda_i/\delta_{i+1}$. For interior edges set $r_i=1/(w_i\lambda_i)$, and for the left boundary edge set $r_A=1/(w_{A+1}\delta_{A+1})$. For the right edge the same formula gives $r_{B-1}=1/(w_{B-1}\lambda_{B-1})$. Then

$$
R(A,s)=\sum_{i=A}^{s-1}r_i,\qquad
R(s,B)=\sum_{i=s}^{B-1}r_i,\qquad
\kappa_s=\frac{1}{R(A,s)}+\frac{1}{R(s,B)}.
\tag{F19}
$$

Without the normalization $w_s=1$, divide the right side by $w_s$. Harmonicity means that conductance times each edge difference of $v$ is constant on each side of $s$, which proves (F19). This is the usual resistance/capacity construction, included for an operationally checkable bound rather than claimed as a new probabilistic technique. `finite_verify.py` checks the harmonic equations and the inequality $Lv+\kappa_sv\geq0$ exactly for both chemical endpoints in the example.

Unlike the discounted certificate, no common-traffic optimization of $\kappa_s$ is established here. One computes it for the chosen network.

### 7. Relation to the new barrier-packing theorem

The sharp barrier capacity in Section 14 $H_r(a,b)$ concerns a large-volume action exponent across a family of different networks. The finite-chain results above impose the following interpretation boundary:

- Fix a finite network, its rate normalization, its readout or basin endpoints, and its number of stable states before taking $\Omega\to\infty$. The constants hidden in a logarithmic lifetime asymptotic may depend on all those choices.
- Approaching a barrier supremum by increasing reaction order and then taking a large-volume limit requires an explicit iterated-limit statement. Neither the inherited asymptotic theorem nor this note controls a joint limit with increasing degree, shrinking root separation and increasing volume.
- For actual two-sided failure at an interior state, use the smaller left/right escape barrier. For the two outermost stable states, adjacent interwell barriers alone do not specify an external readout boundary or account for its exit cost.
- There is a concrete left-edge obstruction: because $K(x)\leq b$, the quasipotential cost of exiting left from $s_0$ to any positive lower threshold is at most $s_0[1+\log(b/s_0)]$. This follows by integrating $\log(K(x)/x)\leq\log(b/x)$ from 0 to $s_0$. For near-optimal packings with $s_0\to a$, the upper bound tends to $a[1+\log(b/a)]$. At large $b/a$ the two-state adjacent optimum can exceed this number. Thus one cannot generally repair the outermost readout claim merely by moving a positive left boundary closer to zero.
- A fixed positive action barrier is not a fixed-time error guarantee. Multiplying all rates by a constant leaves the barrier unchanged and rescales physical time. Equations (F16) or (F18) give a finite-chain check once the rates, $T$, $\varepsilon$ and $\Omega$ are specified.
- The local monotone-drift readout window can differ from the entire basin between separators. Do not apply Corollary F3 to a whole basin unless its exact microscopic drift satisfies the hypothesis, or verify the sharp curvature condition directly.

These are material qualifications to a reliability interpretation, not objections to a correctly scoped barrier-packing theorem.

### 8. Reproduction and provenance

Run from the supplementary project directory:

```bash
python code/finite_verify.py
```

The script writes `reproduction/results/finite_results.json`, including exact fractions, the chemical drift checks, the two uniformization comparison margins, and Python/SymPy versions. Its decisive assertions are all exact rational comparisons. The exploratory search is not cited as positive or negative theorem evidence.

**Primary method reference.** [14] Djalil Chafaï and Aldéric Joulin, “Intertwining and commutation relations for birth-death processes,” *Bernoulli* **19**(5A), 1855–1879 (2013), DOI [10.3150/12-BEJ433](https://doi.org/10.3150/12-BEJ433), [arXiv:1011.2331](https://arxiv.org/abs/1011.2331), [author-hosted manuscript](https://perso.math.univ-toulouse.fr/joulin/files/2013/12/cj_final.pdf). The article establishes discrete-gradient/Feynman–Kac methods and stochastic comparison results; its birth/death monotonicity hypotheses must not be silently identified with the fixed-drift common increment considered here.

The realization extrema and exact chemical drift/increment identities used here are established in Sections 2–4; the barrier and boundary comparisons refer to Sections 7 and 10.


## 16. What is jointly established and what is not

The reservoir interval is a complete geometric constraint for the placement of any finite alternating sequence of hyperbolic positive equilibria when reaction order is allowed to grow. It does not bound their raw count. Positive spatial clearance does impose a sharp count constraint, and the minimum adjacent bidirectional escape barrier has a separate exact frontier with a $1/r$ asymptotic. The power-lift construction controls specified roots with an explicit order budget; the smooth-feedback construction proves sharp barrier attainability in the closure of all finite orders. The latter is not asserted to have a practical order bound.

The original fixed-drift optimization remains valid and is not replaced by these all-order statements. Its least realization jointly optimizes the stated local-noise, steady-state-dissipation and large-volume-barrier quantities. The new finite-chain result adds exact mean and discounted-residence extrema when the microscopic drift is nonincreasing on the specified absorbing readout window. Its necessary and sufficient criterion applies to arbitrary pointwise common-rate increments; necessity need not carry over to the restricted polynomial increment family. Neither this result nor the original barrier order implies all-time survival ordering, as the new exact birth-death counterexample shows.

The main frontier concerns adjacent separator crossings. Artificial outer absorbing boundaries, laboratory error criteria, clock calibration, writing costs, a bound on coefficient dynamic range, increasing-order uniform large-volume limits, and faithful bimolecular realizations require separate analysis. These limitations do not change the precise geometric and barrier optimization problems solved here. No theorem for general multispecies networks, arbitrary jump sizes, or experimentally realized devices is asserted. The available literature search identifies distinctions from the strongest checked primary sources; it is not a proof of universal priority.


## References


[1] S. Liang, P. De Los Rios and D. M. Busiello. *Thermodynamic Space of Chemical Reaction Networks*. Physical Review X **16**, 041026 (2026). DOI: [10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5).

[2] T. Plesa, K. C. Zygalakis, D. F. Anderson and R. Erban. *Noise control for molecular computing*. Journal of the Royal Society Interface **15**, 20180199 (2018). DOI: [10.1098/rsif.2018.0199](https://doi.org/10.1098/rsif.2018.0199).

[3] H.-M. Chun and J. M. Horowitz. *Trade-offs between number fluctuations and response in nonequilibrium chemical reaction networks*. Journal of Chemical Physics **158**, 174115 (2023). DOI: [10.1063/5.0148662](https://doi.org/10.1063/5.0148662).

[4] G. Craciun, M. D. Johnston, G. Szederkényi, E. Tonello, J. Tóth and P. Y. Yu. *Realizations of kinetic differential equations*. Mathematical Biosciences and Engineering **17**(1), 862–892 (2020). DOI: [10.3934/mbe.2020046](https://doi.org/10.3934/mbe.2020046).

[5] B. Ács, G. Szlobodnyik and G. Szederkényi. *A computational approach to the structural analysis of uncertain kinetic systems*. Computer Physics Communications **228**, 83–95 (2018). DOI: [10.1016/j.cpc.2018.03.002](https://doi.org/10.1016/j.cpc.2018.03.002).

[6] S. Felsner and K. B. Knauer. *Distributive lattices, polyhedra, and generalized flows*. European Journal of Combinatorics **32**(1), 45–59 (2011). DOI: [10.1016/j.ejc.2010.07.011](https://doi.org/10.1016/j.ejc.2010.07.011).

[7] D. S. Hochbaum and J. Naor. *Simple and Fast Algorithms for Linear and Integer Programs with Two Variables Per Inequality*. SIAM Journal on Computing **23**(6), 1179–1192 (1994). DOI: [10.1137/S0097539793251876](https://doi.org/10.1137/S0097539793251876).

[8] B. Joshi and A. Shiu. *Which Small Reaction Networks Are Multistationary?* SIAM Journal on Applied Dynamical Systems **16**(2), 802–833 (2017). DOI: [10.1137/16M1069705](https://doi.org/10.1137/16M1069705).

[9] M. Thomson and J. Gunawardena. *Unlimited multistability in multisite phosphorylation systems*. Nature **460**, 274–277 (2009). DOI: [10.1038/nature08102](https://doi.org/10.1038/nature08102).

[10] E. Smith. *Intrinsic and Extrinsic Thermodynamics for Stochastic Population Processes with Multi-Level Large-Deviation Structure*. Entropy **22**(10), 1137 (2020). DOI: [10.3390/e22101137](https://doi.org/10.3390/e22101137).

[11] G. Falasco and M. Esposito. *Macroscopic stochastic thermodynamics*. Reviews of Modern Physics **97**, 015002 (2025). DOI: [10.1103/RevModPhys.97.015002](https://doi.org/10.1103/RevModPhys.97.015002).

[12] G. Nicolis and S. C. Nicolis. *Feedbacks, nonlinearities and nonequilibria: A thermodynamic perspective*. Journal of Theoretical Biology **458**, 1–9 (2018). DOI: [10.1016/j.jtbi.2018.08.039](https://doi.org/10.1016/j.jtbi.2018.08.039). The source-access record identifies the limitation on retrieving its full high-order treatment.


[13] T. Plesa. *Mapping dynamical systems into chemical reactions*. Nonlinear Dynamics **113**, 31149–31173 (2025). DOI: [10.1007/s11071-025-11622-1](https://doi.org/10.1007/s11071-025-11622-1).

[14] D. Chafaï and A. Joulin. *Intertwining and commutation relations for birth–death processes*. Bernoulli **19**(5A), 1855–1879 (2013). DOI: [10.3150/12-BEJ433](https://doi.org/10.3150/12-BEJ433). Author manuscript: [arXiv:1011.2331](https://arxiv.org/abs/1011.2331).

[15] D. Santolin, N. Freitas, M. Esposito and G. Falasco. *Bridging Freidlin-Wentzell large deviations theory and stochastic thermodynamics*. Physical Review E **111**, 024106 (2025). DOI: [10.1103/PhysRevE.111.024106](https://doi.org/10.1103/PhysRevE.111.024106). Related Langevin escape-bound source; the current source check retrieved its official abstract/metadata, not its complete text.
