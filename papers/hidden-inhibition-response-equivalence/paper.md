# Feedback cycles determine the statistical cost of identifying inhibitory stabilization

## A uniform spectral modulus and matching resource exponents for unknown linear networks

29 November 2026. The results concern the linear Gaussian experiments specified below.

## Abstract

Whether an excitatory subnetwork is intrinsically unstable is a physical-coordinate target that is different from stability of the complete, inhibition-stabilized dynamics. We give a finite-information theory for this target over unknown linear networks with an arbitrary finite number of hidden inhibitory populations. For each known allowed excitatory graph $G$, let $r(G)$ be its longest simple directed cycle length, taking $r(G)=1$ for an off-diagonally acyclic graph. We first prove that the optimal uniform Hölder exponent of the Perron root on the bounded nonnegative matrix cone supported by $G$ is exactly $1/r(G)$. The bound is a nonasymptotic comparison of any two matrices and requires no eigenvector conditioning.

A calibrated endpoint protocol then recovers the physical excitatory drift uniformly in the hidden order. It combines independent stationary resets, bounded positive step inputs, polynomial interpolation on a fixed time window, and a computable Metzler confidence rectangle. Its sign certificate does not require a known network realization or Perron direction. At a spectral separation $\gamma$, its resource cost has order $\gamma^{-2r(G)}$ up to an explicit eighth power of a logarithmic ratio. A matching power-law lower bound holds against arbitrary adaptive controls, input records, stopping times and stationary resets, even when the complete hidden state path is revealed. The hard networks have uniformly bounded drift, uniform full-system and inhibitory stability, and uniformly bounded stationary noise. Thus the exact minimax power exponent is $2r(G)$. Suitable nondegenerate feedback or Perron-vector balance instead gives the quadratic exponent. The logarithmic factors, finite preparation time, unknown structural zeros and fixed timing-resolution constraints are not resolved here.

## 1. Problem and relation to the preceding research

Write the linearized drift in physical excitatory/inhibitory coordinates. Its complete matrix $A$ is stable, while its excitatory principal block $E$ is Metzler. Set


$$
\alpha(E)=\max\{\operatorname{Re}z:z\in\operatorname{spec}(E)\}.
$$


The two labels considered here are $\alpha(E)>0$, called inhibition stabilization, and $\alpha(E)<0$. The boundary is deliberately excluded from separated testing. The objective is to distinguish


$$
\alpha(E)\ge\gamma\qquad\text{from}\qquad\alpha(E)\le-\gamma,
\quad\gamma>0.
\tag{M1}
$$


The preceding research determined exact realization fibres from complete response and covariance functions, numerical target identifiability under additional noise supports, and exact statistical risks on a specified bounded four-state family. Those conclusions remain in the two fixed companion manuscripts reproduced in the complete mathematical input. Their distinct data contracts are retained. The present question was left open there: can one obtain a constructive finite-information guarantee over a general unknown multi-excitatory class, and a lower bound for that same class?

The present experiments acquire all their baseline information at a charged cost. They are not supplied with an exact response or covariance function for free. The deterministic step protocol also differs from the earlier unrecorded stationary-noise interventions. We do not turn a result for one observation contract into a result for another by changing notation.

## 2. Main resource theorem

Fix $m\ge1$, a known allowed directed graph $G$ on the excitatory coordinates, a full-drift bound $M\ge16$, and an output-variance bound $V\ge4$. Diagonal entries are unrestricted by the graph. An allowed edge may have zero weight; when exact positive support is considered, no uniform positive lower weight is assumed. Let $\mathcal C(G;M,V)$ be the class of finite-dimensional linear Gaussian systems described in Part II: all $m$ excitatory coordinates are observed and directly actuated; the total dimension is arbitrary finite and need not be known; $A$ is Hurwitz, $\|A\|_2\le M$, the leading block $E$ is Metzler with support contained in $G$, and every unforced stationary excitatory variance is at most $V$. One may additionally require Dale-compatible signs, a stable inhibitory principal block, minimality for the excitatory input/output pair, and a positive deterministic operating point. The lower-bound networks satisfy all these extra conditions. The uniform upper bound continues to hold after imposing them.

In a trial, a policy may choose a predictable excitatory input and a stopping time, then obtain a new independent stationary reset before another trial. Policies use the same nonanticipative decision rule for every unknown model and are admissible only when the resulting controlled experiment has a unique nonexplosive weak law, as specified in Part III. Its normalized expected resource is


$$
\mathcal B_A=\mathbb E_A N+
\mathbb E_A\sum_{j=1}^N\tau_j+
\mathbb E_A\sum_{j=1}^N\int_0^{\tau_j}\|u_j(t)\|^2\,dt.
\tag{M2}
$$


Each reset costs one unit in addition to elapsed trial time and squared-input energy. These are mathematical resource units, not a device energy balance. Preparation time required to produce exact independent stationary resets is not determined by this model.

Let $B^*_{\mathrm{vis}}(G,\gamma,\eta)$ be the infimum of the worst-case resource over policies with visible excitatory observations whose maximum error in (M1) is at most $\eta$. Let $B^*_{\mathrm{full}}$ allow observation of the complete state. The error is the maximum over both separated hypotheses, and an unresolved or abstaining output counts as an error. The worst-case resource is the supremum over that same separated model class. Unknown model parameters are not supplied to either policy. Allowing continuous path observations only strengthens the policies used in the lower bound; the constructive upper bound needs one endpoint from each trial.

**Theorem M (exact graph-dependent resource exponent).** For every fixed $G,M,V$ as above and $0<\eta<1/4$, there are positive constants $c,C,\gamma_0$, depending on the fixed class but not on the unknown hidden order, such that for $0<\gamma<\gamma_0$,


$$
c\,\gamma^{-2r(G)}\log\frac1{4\eta}
\le B^*_{\mathrm{full}}(G,\gamma,\eta)
\le B^*_{\mathrm{vis}}(G,\gamma,\eta)
\le C\,\gamma^{-2r(G)}
\left[\frac{\log(1/\gamma)}{\log\log(1/\gamma)}\right]^8
\log\frac{2m^2}{\eta}.
\tag{M3}
$$


The logarithmic expression is an asymptotic shorthand; Part II gives a terminating finite-parameter rule. In particular,


$$
\lim_{\gamma\downarrow0}
\frac{\log B^*_{\mathrm{vis}}(G,\gamma,\eta)}{\log(1/\gamma)}
=
\lim_{\gamma\downarrow0}
\frac{\log B^*_{\mathrm{full}}(G,\gamma,\eta)}{\log(1/\gamma)}
=2r(G).
\tag{M4}
$$


**Proof.** Part I provides the uniform exponent $1/r(G)$ with an explicit modulus. The precision in Part II, (U24), is of order $\gamma^{r(G)}$; (U7)–(U14) give its endpoint experiment count and (U16) certifies the label. Take a fixed amplitude $a=1$ and a fixed time window $T=1/M$. Its reset count, observed time and energy are all bounded by a fixed multiple of its trial count, establishing the last inequality. The constants are uniform over every finite hidden dimension because the Taylor remainder uses the full operator-norm bound and the noise bound is marginal.

For the first inequality take a longest allowed simple cycle and the two networks in Lemma Lw2. They belong to the same class, have labels separated by $\gamma$, and have complete-state transcript relative entropy bounded in Theorem Lw6. That result gives an explicit lower constant $1/[(2^{18}+16)(3^{r(G)}-1)^2]$, valid for the centered experiment. Its common-positive-drive extension changes only this absolute constant. Data processing gives the middle comparison. Taking logarithms in these bounds proves (M4). ∎

The theorem distinguishes allowed architecture from the conditioning of an individual fixed network. For example, the following allowed five-node graphs have different uniform exponents even though the same bounded, stable inhibitory embedding is available in each case.

| Allowed excitatory architecture | Longest simple directed cycle | Minimax margin exponent |
|---|---:|---:|
| Feedforward graph | 1 by convention | 2 |
| A tree with each edge allowed in both directions | 2 | 4 |
| Two directed triangles sharing one vertex | 3 | 6 |
| A directed five-cycle | 5 | 10 |

The two-triangle graph is one strongly connected component with five vertices. Its exponent is six, not the generic ten obtained from the matrix size or component size. No claim is made that every fixed positive matrix in a given architecture is this hard. Uniformly nondegenerate feedback gives a different class, studied below.

## 3. What is inherited from the literature

General spectral variation with exponent $1/m$, Jordan-root perturbations, max/min-plus circuit asymptotics, cycle-cover determinant expansions, Chebyshev differentiation, Gaussian relative entropy, drift-change likelihoods and information-theoretic testing inequalities are established tools. In particular, Xu, Guo and Ferrari-Trecate [XGF22] already combine finite-sample matrix estimation with spectral perturbation and give confidence-based stabilizability testing. Our generic dense exponent is not presented as a new spectral-estimation technique. Oymak and Ozay [OO22], Lee [Lee22], and Simchowitz, Boczar and Recht [SBR19] provide much stronger single-trajectory identification results for their respective observation contracts; the independent-reset protocol here does not replace them.

The graph claim is a uniform comparison between every two matrices in a fixed bounded support cone, together with its optimal exponent. Akian, Bapat and Gaubert [ABG98, ABG06] determine perturbation exponents and coefficients along structured asymptotic paths. Elsner and Johnson [EJ89] study zero-pattern and fixed-Perron-vector spectral inequalities. Kolotilina [K06] relates single-matrix spectral bounds to simple paths, circuits and circumference. Those are the closest identified structural antecedents. The present proof and source review distinguish the quantifiers and the direction of their inequalities. The net contribution claimed here is the uniform two-matrix graph modulus and its same-class finite-information resource law with a uniformly stable biological realization, rather than the broad statement that cycles affect eigenvalues.

No exhaustive priority certificate is claimed. The companion source record specifies which full manuscripts and sections were actually read and where only primary abstracts or indexed excerpts were available. The preceding exact-fibre results and known-reference statistical laws are preserved, not counted again toward the new contribution.

## 4. Reading route and remaining boundaries

Part I proves the graph modulus independently of the experimental model. Part II gives the exact finite endpoint design, explicit error constants, and certificates that may abstain when the data do not resolve the label. Part III supplies the stable hard family and the lower bound against adaptive policies; it also gives the quadratic lower bound on a nondegenerate class. The secondary-research supplement records the corresponding sufficient condition on positive feedback skeletons.

All timing and delivered inputs are calibrated, and the shortest interpolation time decreases as accuracy improves. Unknown observation filters, fixed timing-resolution floors, unknown graph support, finite reset preparation time, a single uncontrolled dependent trajectory, nonlinear or spiking networks, and the optimal logarithmic factors remain outside the proved claims. These limitations are part of the theorem's contract, not conclusions inferred from a finite numerical experiment.

# Part I. A sharp uniform graph modulus for the Perron root

## G1. The allowed graph and its cycle length

Fix a directed graph $G$ on $n\ge1$ vertices and allow every diagonal position. A nonnegative matrix is supported by $G$ if its unsupported entries are zero. Its support can be a proper subgraph. Write $\mathcal A(G,K)$ for these matrices with entries at most $K>0$. Let $r=r(G)$ be the largest simple directed cycle length, with $r=1$ in the absence of off-diagonal cycles. Reversing all arrows to change the adjacency convention does not change $r$.

Let $C_G$ count nonempty collections of vertex-disjoint directed simple cycles whose edges are colored blue or red, with at least one red edge on every selected cycle. Each choice of coloring is counted separately. Loops are allowed and count as cycles of length one. In particular $1\le C_G<\infty$, and


$$
C_G\le 2^n\sum_{v=1}^n\binom nv v!\le 2^n(n+1)!.
\tag{G1}
$$


For $\delta>0$ define


$$
q_\delta(t)=\frac\delta t\left(1+\frac Kt\right)^{r-1},\qquad t>0.
\tag{G2}
$$


This is strictly decreasing from infinity to zero. Let $\omega_{G,K}(\delta)$ be the unique positive solution of $q_\delta(t)=1/(2C_G)$, and set $\omega_{G,K}(0)=0$.

## G2. A complementary-minor estimate without normality

**Lemma G2.** If $A\ge0$, $z>\rho(A)$, $t=z-\rho(A)$, and $J$ is a set of vertices, then


$$
0<\frac{\det((zI-A)_{J^c,J^c})}{\det(zI-A)}\le t^{-|J|}.
\tag{G3}
$$


The determinant of a zero-dimensional matrix is one.

**Proof.** The resolvent $R=(zI-A)^{-1}$ is nonnegative by the Neumann series. For $0<\varepsilon< t$, take


$$
x=((\rho(A)+\varepsilon)I-A)^{-1}\boldsymbol1>0.
$$


Then $Ax\le(\rho(A)+\varepsilon)x$, and the same series gives $Rx\le(t-\varepsilon)^{-1}x$. Scaling by the positive diagonal matrix $\operatorname{diag}(x)$ makes each row sum of $R$ at most $(t-\varepsilon)^{-1}$. The principal submatrix on $J$ has the same row-sum bound, so every eigenvalue has modulus at most that number. Therefore $|\det R_{J,J}|\le(t-\varepsilon)^{-|J|}$.

Jacobi's complementary principal-minor identity identifies $\det R_{J,J}$ with the ratio in (G3). It is positive: every principal nonnegative submatrix of $A$ has spectral radius at most $\rho(A)$, and for a real matrix all nonreal eigenvalue factors occur in conjugate pairs while the real factors of $zI-A$ are positive. Let $\varepsilon$ decrease to zero. No symmetry, irreducibility or condition-number assumption has been used. ∎

## G3. Separating cycles that contain a perturbation

**Lemma G3.** Suppose $A,H\ge0$ are both supported by $G$. For a colored cycle collection $\Gamma$, let $V_\Gamma$ be its covered vertices, $c_\Gamma$ its number of cycles, $k_\Gamma$ its number of red edges, and $v_\Gamma=|V_\Gamma|$. Let $w_\Gamma$ be the product of entries of $A$ on blue edges and entries of $H$ on red edges. Then


$$
\det(zI-A-H)=\det(zI-A)+
\sum_\Gamma(-1)^{c_\Gamma}w_\Gamma
\det((zI-A)_{V_\Gamma^c,V_\Gamma^c}).
\tag{G4}
$$


In every summand, $k_\Gamma\ge1$ and $v_\Gamma\le r k_\Gamma$.

**Proof.** Expand the determinant by permutations, treating a diagonal choice as either $z$ or a one-cycle. Every directed cycle contributes one minus sign, also for a loop. Expand each $A+H$ edge into its blue or red term. Select precisely those cycles that contain a red edge. The remaining blue-only cycles use the complementary vertices and sum to the complementary determinant in (G4). This regrouping is bijective. Each selected cycle has at most $r$ edges and at least one red edge, proving the last bound. ∎

## G4. Uniform continuity and its optimal exponent

**Theorem G4.** For $A,B\in\mathcal A(G,K)$ and $\delta=\max_{ij}|A_{ij}-B_{ij}|>0$,


$$
|\rho(A)-\rho(B)|<\omega_{G,K}(\delta).
\tag{G5}
$$


Moreover,


$$
\omega_{G,K}(\delta)\sim
(2C_GK^{r-1}\delta)^{1/r}\qquad(\delta\downarrow0).
\tag{G6}
$$


The optimal uniform Hölder exponent on this bounded cone is exactly $1/r$.

**Proof of the upper bound.** Let $S$ be the zero-one mask of the allowed entries. Then $B\le A+\delta S$, so $\rho(B)\le\rho(A+\delta S)$. For $z=\rho(A)+t$, Lemmas G2–G3 bound the absolute value of each nonreference term, divided by $\det(zI-A)$, by


$$
\delta^kK^{v-k}t^{-v}
=\left(\frac\delta t\right)^k\left(\frac Kt\right)^{v-k}
\le q_\delta(t)^k.
\tag{G7}
$$


The last inequality follows from $v-k\le k(r-1)$, using $1+K/t$ to cover both $K/t\le1$ and $K/t\ge1$. When $t\ge\omega_{G,K}(\delta)$, one has $q_\delta(t)\le1/(2C_G)\le1/2$. Summing over the $C_G$ colored collections gives an absolute relative error at most one half. Hence


$$
\det(zI-A-\delta S)>0
\quad\text{for every }z\ge\rho(A)+\omega_{G,K}(\delta).
$$


This excludes the Perron root from the entire real ray. Positivity at only one point would not have been sufficient. Thus $\rho(B)<\rho(A)+\omega_{G,K}(\delta)$. Interchanging $A,B$ proves (G5), and the defining equation gives (G6). ∎

**Proof of sharpness.** Choose a longest cycle of length $r$. Put weight $K/2$ on its forward path and zero on its closing edge, with all other entries zero. The first matrix has spectral radius zero. Add a closing edge of weight $\delta< K/2$. The second has spectral radius


$$
(K/2)^{(r-1)/r}\delta^{1/r},
$$


because the characteristic polynomial on the cycle is $z^r-(K/2)^{r-1}\delta$. For $r=1$, vary one diagonal. No larger uniform exponent is possible.

If every allowed entry is required to be strictly positive, add the same $\varepsilon S$, with $\varepsilon=\delta^2$, to both matrices. For sufficiently small $\delta$ the spare $K/2$ margin keeps all entries at most $K$. The upper bound just proved changes each Perron root by $O(\varepsilon^{1/r})=o(\delta^{1/r})$, while the matrix difference remains $\delta$. The same sharp exponent follows. This approaches the boundary of the positive-support class; it does not contradict local Lipschitz continuity at a fixed irreducible matrix. ∎

An explicit accuracy form, useful without solving the defining scalar equation, is


$$
\delta\le\frac{t}{2C_G(1+K/t)^{r-1}}
\quad\Longrightarrow\quad
|\rho(A)-\rho(B)|< t.
\tag{G8}
$$


For two Metzler matrices with absolute entries at most $M$, shift both by $MI$. Their nonnegative shifts have entries at most $2M$, and $\alpha(E)=\rho(E+MI)-M$. The same theorem applies with $K=2M$ and exactly the same graph cycle length. If the off-diagonal graph is acyclic, the spectral abscissa is the largest diagonal entry and is directly 1-Lipschitz.

The graph is fixed and known. Computing a longest cycle may be expensive; no polynomial-time claim for a varying input graph is made. The interval certificate of Part II can be evaluated without computing the longest cycle, whose role is to specify its uniform statistical guarantee.

# Part II. Constructive estimation and confidence certificates

## 1. Exact experiment and the scope that changes

Fix a known number $m \ge  1$ of visible and directly actuated excitatory coordinates. The total state dimension $d \ge  m$ is any finite number and need not be known. Let


$$
dX=(A(X-\mu)+B_Eu)\,dt+D^{1/2}dW,
\qquad B_E=\binom{I_m}{0},\quad C_E=(I_m\ 0).
$$


The unknown matrix $A$ is Hurwitz, $\lVert A\rVert_2 \le  M$, with known $M>0$. Its leading block $E=C_E A B_E$ is Metzler. We may restrict to the inherited Dale class and require the complete inhibitory block to be Hurwitz, but the upper-bound argument does not need that extra requirement. The stationary mean $\mu$, diffusion $D$, hidden order, hidden connectivity, transfer function, and excitatory Perron vectors are unknown. Assume a known bound


$$
\operatorname{Var}(C_EX)_i\le V\quad(1\le i\le m)                 \tag{U1}
$$


in the unforced stationary state, with $V>0$. The variance bound is an independent assumption; neither a drift-norm bound nor a spectral stability margin alone supplies it uniformly for arbitrary nonnormal hidden systems.

Each trial starts in a fresh, independent unforced stationary state. At a chosen duration $0< t\le T$, either apply the known constant input $u(s)=a e_j$ on $[0,t]$ or apply zero input. The amplitude $a>0$ is fixed and known. Observe all $m$ excitatory coordinates once, at the endpoint. Baseline and stimulated trials are independent. The experiment allows no access to hidden states, instantaneous drift observations, exact transfer functions, or pre-given exact covariance kernels. Exact noiseless baseline data from the earlier structural theorem are **not** assumed in this finite-information contract.

The input is coordinatewise nonnegative, peak-bounded by $a$, and has squared-input energy at most $a^2 T$. It is an additive perturbation in the linear operating-point model. The proof makes no claim that Gaussian sample paths are nonnegative firing-rate paths or that arbitrary amplitude is compatible with a nonlinear biological preparation.

Define the $m$ by $m$ step-response matrix


$$
H_A(t)=C_E\int_0^t e^{As}\,ds\,B_E.
                                                               \tag{U2}
$$


Its values and Taylor expansion satisfy


$$
H_A(0)=0,\quad H_A'(0)=I_m,\quad H_A''(0)=E,
\qquad
H_A(t)=\sum_{k=0}^{\infty}\frac{t^{k+1}}{(k+1)!}C_EA^kB_E.
                                                               \tag{U3}
$$


The stationary covariance is unchanged by a deterministic input. A stimulated endpoint minus an independent baseline endpoint, divided by $a$, is therefore a Gaussian vector with mean $H_A(t)e_j$ and each marginal variance at most $2V/a^2$. Unknown stationary means cancel. No calibration of the individual variances is required.

Fresh stationary resets and exact knowledge of delivered amplitudes and sampling times are part of the contract. Their cost and possible finite preparation time are not silently absorbed into the trial count. Consecutive points of one long trajectory do not satisfy the independence used below.

## 2. A finite derivative-recovery rule

For an integer $L\ge 2$, take the Chebyshev–Lobatto times


$$
t_\ell=\frac T2(1+\cos(\ell\pi/L)),\qquad 0\le\ell\le L.
                                                               \tag{U4}
$$


In particular $t_L=0$. Let $p_f$ be the degree-at-most-$L$ polynomial interpolating a scalar function $f$ at these nodes. Define deterministic weights $w_\ell$ by


$$
p_f''(0)=\sum_{\ell=0}^L w_\ell f(t_\ell).
                                                               \tag{U5}
$$


They are computable directly by differentiating the Lagrange cardinal polynomials. Put $S_L=\sum_{\ell=0}^{L-1}|w_\ell|$; the zero-time datum is known exactly and needs no trial. The following useful bound is exact before omitting that datum:


$$
S_L\le\overline S_L:=\sum_{\ell=0}^L|w_\ell|
=\frac{4L^2(L^2-1)}{3T^2}.
                                                               \tag{U6}
$$


### Lemma U1: proof of the derivative-weight identity

Write $x_\ell=\cos(\ell\,\pi/L)$ and $q(x)=(1-x^2)T_L'(x)$, where $T_L(\cos \theta)=\cos(L \theta)$. For $\ell \ne  0$, the cardinal polynomial is


$$
\lambda_\ell(x)=\frac{q(x)}{q'(x_\ell)(x-x_\ell)}.
$$


The Chebyshev differential equation gives


$$
T_L'(1)=L^2,\quad
T_L''(1)=L^2(L^2-1)/3,\quad
T_L'''(1)=L^2(L^2-1)(L^2-4)/15.
$$


These follow successively by evaluating the equation and its derivatives at $1$. Thus $q'(1)=-2L^2$ and $q''(1)=-(2/3)L^2(2L^2+1)$. For interior nodes, $q'(x_\ell)=(-1)^{\ell+1}L^2$; the endpoint $\ell=L$ has the same sign and twice the magnitude. Therefore


$$
\lambda_\ell''(1)
=\frac{2L^2[6-(2L^2+1)(1-x_\ell)]}
 {3q'(x_\ell)(1-x_\ell)^2},\qquad\ell\ne0.
$$


The expression in square brackets is negative. Indeed, by the chord bound for sine on $[0,\pi/4]$, $1-\cos(\pi/L)\ge 4/L^2$, so $(2L^2+1)(1-x_\ell)>6$ for all $\ell\ge 1$. Consequently $\lambda_\ell''(1)$ has sign $(-1)^\ell$. The remaining value is $\lambda_0''(1)=(L^4-1)/15>0$, obtained from $q'''(1)/(3q'(1))$.

Since $T_L$ interpolates the values $(-1)^\ell$,


$$
\sum_{\ell=0}^L|\lambda_\ell''(1)|
=\sum_{\ell=0}^L(-1)^\ell\lambda_\ell''(1)
=T_L''(1).
$$


Reflection gives the same total at $-1$. Rescaling $x=2t/T-1$ multiplies the second derivative by $4/T^2$, proving (U6). This lemma is a direct finite-polynomial calculation; Chebyshev differentiation itself is a classical method, not claimed as a new principle.

### Lemma U2: a hidden-order-independent interpolation bias

For every matrix entry of (U2),


$$
\left|\sum_{\ell=0}^Lw_\ell(H_A(t_\ell))_{ij}-E_{ij}\right|
\le b_L(M,T):=
\frac{4e^{MT}}{3T}L^2(L^2-1)\frac{(MT)^L}{(L+1)!}.
                                                               \tag{U7}
$$


**Proof.** Truncate (U3) at polynomial degree $L$. The truncation has second derivative exactly $E$, and interpolation reproduces it exactly. Its entrywise remainder on $[0,T]$ is bounded by


$$
\sum_{k=L}^{\infty}\frac{M^kT^{k+1}}{(k+1)!}
\le T e^{MT}\frac{(MT)^L}{(L+1)!}.
$$


For the inequality, set $k=L+r$ and use $(L+1)!/(L+r+1)!\le 1/r!$. Applying (U6) to the nodal remainder gives (U7). The proof uses only the operator norm of $A$ and hence is uniform in its finite hidden dimension. ∎

## 3. Explicit finite-trial guarantee

Fix $0<\eta<1$ and an entrywise accuracy $\delta>0$. Choose any $L\ge 2$ satisfying $b_L(M,T)\le \delta/2$. Such an $L$ always exists. For an integer $N\ge 1$, at each nonzero-time node with nonzero weight make


$$
n_\ell=\left\lceil N\frac{|w_\ell|}{S_L}\right\rceil
                                                               \tag{U8}
$$


independent stimulated/baseline pairs for every input direction $j=1,\ldots ,m$. Let $\overline{Z}_{\ell,j}$ be their averaged divided difference. The estimator is


$$
\widehat E_{ij}=\sum_{\ell=0}^{L-1}w_\ell(\bar Z_{\ell,j})_i.
                                                               \tag{U9}
$$


If $w_\ell=0$, omit that node. $S_L>0$ because degree two must have a nonzero recovered second derivative and its value at zero alone is insufficient.

### Theorem U3: uniform reconstruction

If


$$
N\ge \frac{16V S_L^2}{a^2\delta^2}
      \log\frac{2m^2}{\eta},
                                                               \tag{U10}
$$


then, simultaneously for every allowed unknown model,


$$
\Pr_A\{\max_{i,j}|\widehat E_{ij}-E_{ij}|\le\delta\}\ge1-\eta.
                                                               \tag{U11}
$$


The number of pairs is at most $m(N+L)$; at most $2m(N+L)$ individual endpoint trials are used. The total observed run time is at most $2mT(N+L)$, excluding preparation/reset time. The total squared-input energy is at most $ma^2T(N+L)$.

**Proof.** For each entry the centered part of (U9) is Gaussian, and its variance is at most


$$
\frac{2V}{a^2}\sum_{\ell=0}^{L-1}\frac{w_\ell^2}{n_\ell}
\le\frac{2VS_L^2}{a^2N}.
$$


The first inequality uses independence between node/trial pairs. The second follows termwise from (U8). No independence between output coordinates is needed. The Gaussian tail bound and a union bound over $m^2$ entries give stochastic error at most


$$
\sqrt{\frac{4VS_L^2}{a^2N}\log\frac{2m^2}{\eta}}
$$


with probability at least $1-\eta$. Under (U10) this is at most $\delta/2$, and (U7) gives the other half. The rounding in (U8) adds at most $L$ pairs per direction. The time and energy counts follow directly from each duration being at most $T$. ∎

The construction requires no prior estimate of the mean, stationary covariance, hidden dimension, hidden drift, or eigenvectors. It requires the known bounds and controlled intervention/sampling operations in §1. Independent additive Gaussian measurement noise can be included by replacing $V$ with a valid bound for the total endpoint variance.

### Corollary U3a: sharing each baseline group reduces the resource count

At each used time node, collect one group of $n_\ell$ independent baseline endpoints and one group of $n_\ell$ independent stimulated endpoints for each of the $m$ input directions. All $m+1$ groups are independent, and groups at different nodes are independent. Use the same baseline average in all $m$ divided differences at that node.

The mean and the variance bound for each individual entry of (U9) are unchanged. Different columns now share a baseline noise contribution, but the proof of (U11) never required independence between columns: it used only a variance bound for each entry and a union bound. Hence the identical choices (U7), (U8), and (U10) give the identical confidence guarantee, with the stronger counts


$$
n_{\rm endpoints}\le(m+1)(N+L),\qquad
T_{\rm run}\le(m+1)T(N+L),\qquad
\mathcal E_{\rm input}\le ma^2T(N+L).
$$


For the normalized resource $B=\text{reset count}+\text{run time}+\text{input energy}$, this gives


$$
B\le\bigl[(m+1)(1+T)+ma^2T\bigr](N+L).
$$


This saves $m-1$ baseline groups per used node compared with independent pairing, without adding a model assumption. It is identical when $m=1$. The original paired implementation remains valid; no precision or rate conclusion depends on choosing the cheaper implementation.

### Corollary U4: fixed observation window and explicit logarithmic loss

Take $T=1/M$. Then


$$
b_L(M,1/M)=\frac{4eM}{3}\frac{L^2(L^2-1)}{(L+1)!},
\qquad
\overline S_L=\frac43M^2L^2(L^2-1).
                                                               \tag{U12}
$$


Choose $L$ as the first integer at least two satisfying the displayed bias condition. This is an entirely explicit terminating choice. As $\delta/M \to  0$,


$$
L=O\!\left(\frac{\log(M/\delta)}{\log\log(M/\delta)}\right).
                                                               \tag{U13}
$$


For fixed $m,M,V,a$, the trial count is therefore


$$
O\!\left(
\frac{mVM^4}{a^2\delta^2}
\left[\frac{\log(M/\delta)}{\log\log(M/\delta)}\right]^8
\log\frac{2m^2}{\eta}+mL\right),
                                                               \tag{U14}
$$


where (U13) is an asymptotic shorthand; for finite parameters use (U7), (U8), and (U10). A simple proof of (U13) uses the lower bound $(L+1)! \ge  ((L+1)/e)^{L+1}$: choosing $L$ a sufficiently large constant times $\log(M/\delta)/\log\log(M/\delta)$ dominates the $L^4$ factor in (U12).

The time window remains fixed. The smallest positive sampling time has order $T/L^2$, so progressively finer timing resolution is part of the stated implementation. The theorem does not give a uniform bound under a fixed positive sampling-time floor or unknown timing jitter.

## 4. Data-dependent ISN certificates valid for every unknown model

First project each diagonal estimate to the known interval $[-M,M]$ and each off-diagonal estimate to $[0,M]$, and call the result $\widetilde E$. Projection cannot increase its distance to the true entry. From this entrywise confidence rectangle define Metzler matrices $E^-$ and $E^+$ by


$$
E^-_{ii}=\max(-M,\widetilde E_{ii}-\delta),\qquad
E^+_{ii}=\min(M,\widetilde E_{ii}+\delta),
$$



$$
E^-_{ij}=\max(0,\widetilde E_{ij}-\delta),\qquad
E^+_{ij}=\min(M,\widetilde E_{ij}+\delta)\quad(i\ne j).
                                                               \tag{U15}
$$


If a structural zero graph is known, set the unsupported off-diagonal entries of both matrices to zero; those entries of $E$ are assumed zero under the same contract. On event (U11),


$$
E^-\le E\le E^+\quad\hbox{entrywise},\qquad
\alpha(E^-)\le\alpha(E)\le\alpha(E^+).
                                                               \tag{U16}
$$


For the spectral inequalities, shift all three Metzler matrices by a common sufficiently large multiple of the identity and use monotonicity of the spectral radius of nonnegative matrices. That monotonicity follows from entrywise monotonicity of all powers and the spectral-radius formula for a matrix norm.

Declare ISN if $\alpha(E^-) > 0$, declare strictly non-ISN if $\alpha(E^+) < 0$, and otherwise return an unresolved certificate. This rule has probability at most $\eta$ of issuing a false label, even without a prescribed separation margin. The abstention is part of its output contract.

For any vector $c>0$, including a vector selected after examining the data, a cheaper certificate is


$$
\min_i\frac{(E^-c)_i}{c_i}
\le\alpha(E)\le
\max_i\frac{(E^+c)_i}{c_i}.                       \tag{U17}
$$


This is the Collatz–Wielandt bracket; it remains valid when the matrices are reducible. For example, $Fc\le b c$ gives $\alpha(F)\le b$ by conjugation with $\operatorname{diag}(c)$ and a row-sum bound; the lower inequality follows by comparing powers of a nonnegative shift, or by applying a nonnegative left Perron vector. Because the entire confidence rectangle holds simultaneously, choosing $c$ adaptively from it incurs no additional probability penalty. This is an a posteriori data certificate, not an oracle choice of the unknown true Perron vector.

## 5. Margin guarantees without eigenvector conditioning

The following elementary perturbation lemma avoids assumptions of normality, an eigenvalue gap, or bounded Perron-vector condition numbers.

### Lemma U5: a finite-dimensional spectral modulus

If $B,F$ are complex $m$ by $m$ matrices with operator norms at most $R$ and $\lVert B-F\rVert_2\le \epsilon$, then


$$
|\alpha(B)-\alpha(F)|
\le[\epsilon(2R)^{m-1}]^{1/m}.                  \tag{U18}
$$


**Proof.** For any eigenvalue $\lambda$ of $F$ choose a unit right eigenvector. The smallest singular value of $\lambda I-B$ is at most $\epsilon$; all the others are at most $|\lambda|+\lVert B\rVert\le 2R$. Hence


$$
\prod_{\zeta\in\operatorname{spec}B}|\lambda-\zeta|
=|\det(\lambda I-B)|\le\epsilon(2R)^{m-1}.
$$


At least one eigenvalue of $B$ is within the right-hand side of (U18) of $\lambda$. Apply this to a rightmost eigenvalue and reverse $B,F$. ∎

General Hölder eigenvalue perturbation is established matrix theory. The note includes the elementary bound to keep constants and hypotheses explicit, not to claim its novelty.

### Theorem U6: uniform finite-window margin testing

Suppose $0<\gamma\le M$ and the true unknown model obeys $|\alpha(E)|\ge \gamma$. Set


$$
\delta_\gamma=
\frac{(\gamma/2)^m}{2m(4M)^{m-1}}.
                                                               \tag{U19}
$$


Run Theorem U3 with that precision. With probability at least $1-\eta$, the certificate (U16) resolves the correct sign. The upper bound is uniform over all allowed finite hidden orders.

**Proof.** On (U11), both perturbations $E^+-E$ and $E^--E$ have entrywise absolute value at most $2\delta_\gamma$, so operator norm at most $2m \delta_\gamma$. This precision is at most $M/(2m)$, so all three matrix norms are at most $2M$. Lemma U5 bounds the two spectral errors by


$$
[2m\delta_\gamma(4M)^{m-1}]^{1/m}=\gamma/2.
$$


If the true rate is at least $\gamma$, the lower certificate is at least $\gamma/2$; if it is at most $-\gamma$, the upper certificate is at most $-\gamma/2$. ∎

For fixed $m,M,V,a$ and $\eta$, the resulting number of trials is


$$
O\!\left(
\gamma^{-2m}
\left[\frac{\log(1/\gamma)}{\log\log(1/\gamma)}\right]^8
\right).                                                       \tag{U20}
$$


The upper bound in this part is paired with the same-class lower bound in Part III. The derivative estimator and the generic spectral-variation estimate are established kinds of tools; the graph-dependent uniform comparison is the additional ingredient in the main theorem.

### Corollary U7: the known feedback graph determines the margin exponent

Use Theorem G4 and equations (G6)–(G8) in Part I. Let $G$ be a fixed known allowed off-diagonal graph; diagonal positions are always allowed. Let $r=r(G)$ be its longest simple directed cycle length, with $r=1$ when the off-diagonal graph is acyclic. Let $C_G$ be the finite coloured-cycle count in that theorem, or any stated larger upper bound. All entries of the matrices in (U15) lie in $[-M,M]$ and have the same allowed graph. Hence their shifts by $M I$ are nonnegative with entry bound $2M$.

For $0<\gamma\le M$, set


$$
\delta_{\gamma,G}=
\frac{\gamma}{8C_G(1+4M/\gamma)^{r-1}}.
                                                               \tag{U24}
$$


Running Theorem U3 at precision (U24) makes the certificate (U16) resolve the correct sign with probability at least $1-\eta$ whenever $|\alpha(E)|\ge \gamma$.

**Proof.** Each confidence endpoint differs from the true matrix by at most $2\delta_{\gamma,G}$ entrywise. Substitute $t=\gamma/2$, $K=2M$, and perturbation size $2\delta_{\gamma,G}$ into the explicit precision form of G4. It bounds both spectral errors strictly below $\gamma/2$. The final sign argument is identical to Theorem U6. ∎

Consequently, for every fixed $G,M,V,a,\eta$, the trial count has the bound


$$
O\!\left(\gamma^{-2r(G)}
 \left[\frac{\log(1/\gamma)}{\log\log(1/\gamma)}\right]^8\right).
                                                               \tag{U25}
$$


This is a graph-restricted unknown-model **upper** bound. The dense strictly Dale case has $r=m$; allowing its positive entries to approach zero does not supply a uniform lower feedback bound. Known structural zero patterns form an explicitly broader extension of the inherited strict dense model. The experiment does not estimate the graph, and no polynomial-time algorithm for longest-cycle calculation is claimed. Directly checking the two confidence endpoints does not require calculating $r$; that invariant describes the guaranteed resource rate.

For the acyclic case, $\alpha(E)=\max_i E_{ii}$ exactly, so one can improve the conservative constants in (U24) by using $\delta=\gamma/4$. Part III supplies the same-contract lower bound.

## 6. A regularity regime with a quadratic margin exponent

Assume now that $E$ has a positive right Perron vector $r$, and the model class provides a known balance bound


$$
\frac{\max_i r_i}{\min_i r_i}\le\chi.
                                                               \tag{U21}
$$


The algorithm still does not know $r$. On (U11), each error matrix in (U15) obeys


$$
\left|\frac{((E^{\pm}-E)r)_i}{r_i}\right|
\le2m\chi\delta.
$$


Apply (U17), using the true positive vector only in the proof. It follows that


$$
|\alpha(E^{\pm})-\alpha(E)|\le2m\chi\delta.       \tag{U22}
$$


Therefore $\delta=\gamma/(4m \chi)$ suffices for the same correct-sign guarantee. For fixed class constants the trial count is $\gamma^{-2}$ times the logarithmic factor in (U20). No separation between the leading and subleading eigenvalues is needed.

A concrete sufficient condition for (U21), for $m\ge 2$, is $E_{ij}\ge \kappa>0$ for every $i\ne j$. Normalize $\max r_i=1$ and choose an index attaining it. Since $E+M I$ is nonnegative and $\alpha(E)+M\le 2M$, its eigen-equation gives $r_i\ge \kappa/(2M)$ for every other index. Thus one may use $\chi=2M/\kappa$.

More generally, if the allowed positive-edge graph is strongly connected with directed diameter $D_G$, every edge on that graph has weight at least $\kappa$, and all its other off-diagonal entries are nonnegative, propagation along a shortest directed path yields


$$
\chi\le(2M/\kappa)^{D_G}.                       \tag{U23}
$$


For $m=1$, (U22) holds with $\chi=1$ without an edge condition. These refinements distinguish small but fixed feedback margins from classes in which essential return edges are allowed to vanish. Corollary Lw7 gives a same-contract quadratic lower bound on an appropriate fixed nondegenerate family.

### A weaker sufficient condition on a general known graph

Global irreducibility is not required for a quadratic margin exponent. Decompose the known allowed graph $G$ into its strongly connected components $S$. Both the true matrix and its two confidence endpoints are block triangular in the same component order, even when some allowed weights vanish. Their spectral abscissae are the maxima of the corresponding diagonal-block spectral abscissae.

For every component of size greater than one, assume that the actual diagonal block has either a positive right Perron vector or a positive left Perron vector whose maximum/minimum ratio is at most a known $\chi_S$. The side may differ between blocks and models, and neither vector is known to the algorithm. A singleton block has $\chi_S=1$ automatically. Applying (U22) to the block or its transpose proves


$$
|\alpha(E^\pm)-\alpha(E)|
\le2\delta\max_S |S|\chi_S.                    \tag{U26}
$$


Thus precision $\delta=\gamma/[4 \max_S |S| \chi_S]$ gives the same uniform quadratic margin exponent. No lower bound is needed for edges between distinct strongly connected components: they do not change the eigenvalues of the block triangular matrix.

A verifiable graph-level sufficient assumption is weaker than a lower bound on every allowed edge. In each nontrivial component choose a fixed strongly connected directed backbone, require only its edge weights to be at least $\kappa_S>0$, and let $D_S$ be its directed diameter. Other allowed entries, inside or between components, can be zero or arbitrarily small. The true block is irreducible and the same positive-vector propagation proves


$$
\chi_S\le(2M/\kappa_S)^{D_S}.                  \tag{U27}
$$


For an acyclic off-diagonal graph all components are singletons, so this condition has no positive-edge hypothesis and gives the diagonal quadratic regime directly. Conditions (U26)–(U27) are **sufficient**, not an asserted necessary or weakest possible characterization of every class having a uniform Lipschitz Perron functional. The spectral-radius function can be Lipschitz on some restricted families for other reasons.

## 7. Retained boundaries and reproducibility obligations

1. The new upper bound is for all unknown drifts in §1; it is not the older known affine four-state reference-family upper bound relabelled as universal.
2. All E coordinates are directly stimulated separately and observed. The protocol uses up to $m$ coordinate directions; it is not a blind one-direction guarantee and does not contradict the inherited blind common-noise counterexample.
3. The covariance, response, and finite-input records are different experiments. The estimator uses deterministic calibrated step inputs and repeated endpoint means; it does not recover exact spectral factors from finitely many noisy power-spectrum samples.
4. The result requires no known hidden dimension but does require the uniform total drift norm and endpoint variance bounds. It does not cover unbounded hidden rates under unchanged constants.
5. Fresh stationary resets, precise timing, fixed drift and operating point across trials, and delivered-input calibration are explicit. Single-trajectory observations, preparation overhead, fixed positive time-resolution floors, unknown filtering, and nonlinear or spiking networks are outside this theorem.
6. The stated constants are conservative finite bounds. Optimal logarithmic factors, computational costs of numerical spectral certification, and experimentally attainable reset costs have not been determined.
7. If a finite-precision implementation is used, data rounding and outward interval calculations must be assigned part of the entrywise error budget. The mathematical estimator assumes real-valued endpoint observations; it is not an assertion of zero-cost infinite numerical precision.

The preceding exact equivalence geometry and finite-trial/logger results remain within their original contracts. They are preserved in the complete companions and are not counted again as new contributions.

# Part III. Information lower bounds in uniformly stable networks

## 1. What this note proves, and the data contract

The finite-information experiment in this note does **not** supply the complete noiseless baseline functions $K,\Gamma$ as free side information. Baseline information must be obtained through the charged experiments. This distinction is essential: the lower-bound pair below has slightly different passive laws, and exact knowledge of either law could distinguish it. The exact fixed-diffusion-fibre results S1–S4 in the preceding manuscript concern a different, ideal-data contract and remain valid without alteration.

The new result applies to unknown linear Gaussian networks with all excitatory coordinates available for direct calibrated control and observation, known independent diffusion, known excitatory support constraints, and uniform bounds on the full drift, its stability and its stationary covariance. It permits adaptive selection of input directions, arbitrary finite-energy predictable waveforms, feedback, adaptive stopping within a trial and an adaptive number of independently reset trials. The lower bound continues to hold if the investigator is given **the complete state path**, including the inhibitory populations, and the complete input record. Therefore it holds for the less informative excitatory-only endpoint or path experiments as well.

Let $G$ be an allowed directed support graph on the $m$ excitatory coordinates. A zero entry is permitted on an allowed edge; diagonal entries are free. If $G$ contains a simple directed cycle of length $r\ge2$, then identifying the sign of excitatory spectral abscissa with margin $\gamma$ can require resources of order $\gamma^{-2r}$. If there is no nontrivial cycle, the same construction with $r=1$ gives the usual $\gamma^{-2}$ lower bound. Part I proves the uniform graph modulus and Part II gives the matching upper exponent.

The norm, full-system stability, inhibitory stability and stationary covariance bounds below are all independent of $r,m,\gamma$. Thus poor conditioning of the excitatory growth-rate target persists even when the actual observed neural dynamics are uniformly stable and well behaved. Merely bounding the full drift and its stability does not impose a dimension-independent polynomial accuracy law for the target.

The initial presentation uses centered fluctuations; its positive working-point drives are witnesses, not free observed model parameters. Section 6.1 gives a stronger formulation with a **common, exactly known positive baseline drive** and positive unknown stationary means. Its information bound charges the data that estimate those means and has the same exponent and dimension-independent constants. No result here asserts that every ideal-baseline constraint from the preceding fibre theorem has been retained.

## 2. A uniformly stable Dale embedding

For a real $m\times m$ matrix $E$, define


$$
A(E)=\begin{pmatrix}E&-8I_m\\8I_m&-8I_m\end{pmatrix},
\qquad B_E=\binom{I_m}{0},\qquad C_E=(I_m\ 0),\qquad D=I_{2m}.
\tag{Lw1}
$$


The first $m$ coordinates are excitatory and the last $m$ inhibitory. All off-diagonal excitatory-column entries are nonnegative and all inhibitory-column entries are nonpositive when $E$ is Metzler. Zero connections are allowed in this support-constrained construction. With the unit-leak convention of the preceding manuscript, the positive diagonal requirement in the excitatory columns of $A+I$ is satisfied by the specific $E$'s below; the inhibitory diagonal entries of $A+I$ equal $-7$.

**Lemma Lw1 (uniform common Lyapunov certificate).** If $\|E\|_2\le3/2$, then


$$
\|A(E)\|_2\le16,\qquad
\|e^{A(E)t}\|_2\le2e^{-t/2},\qquad
\alpha(A(E))\le-1/2.
\tag{Lw2}
$$


Its inhibitory block has spectral abscissa $-8$. Its stationary covariance $\Sigma_E$ for diffusion $I_{2m}$ satisfies


$$
\frac1{32}I_{2m}\preceq\Sigma_E\preceq4I_{2m}.
\tag{Lw3}
$$


Both $(A(E),B_E)$ and $(C_E,A(E))$ are controllable/observable.

**Proof.** Put


$$
P=\begin{pmatrix}I_m&-I_m/3\\-I_m/3&2I_m/3\end{pmatrix}.
$$


Its two scalar eigenvalues are $(5\pm\sqrt5)/6$, so
$I/3\preceq P\preceq4I/3$. Direct multiplication gives


$$
A(0)^TP+PA(0)=-\frac{16}{3}I_{2m}.
$$


The remaining drift is $\Delta=\operatorname{diag}(E,0)$; hence


$$
\Delta^TP+P\Delta\preceq
2\|P\|_2\|E\|_2 I\preceq4I.
$$


Consequently $A(E)^TP+PA(E)\preceq-4I/3\preceq-P$.
Integrating $d(x^TPx)/dt\le-x^TPx$ proves the semigroup bound in (Lw2), and also the stated spectral bound, including complex eigenvectors. The decomposition into $\operatorname{diag}(E,-8I)$ and the skew off-diagonal matrix of norm 8 gives $\|A(E)\|\le16$.

The integral $\Sigma_E=\int_0^\infty e^{At}e^{A^Tt}\,dt$ is at most $4I$ by (Lw2). The inverse-exponential estimate gives $\|e^{A^Tt}v\|\ge e^{-16t}\|v\|$, so the same integral is at least $I/32$.

Finally,


$$
[B_E\ A(E)B_E]=\begin{pmatrix}I&E\\0&8I\end{pmatrix},
\qquad
\binom{C_E}{C_EA(E)}=\begin{pmatrix}I&0\\E&-8I\end{pmatrix}
$$


are invertible. These explicit matrices establish the required minimality. ∎

The stable embedding is useful because a nearly defective excitatory block does not entail either nearly unstable full dynamics or unbounded intrinsic fluctuations. The number 8 is a convenient fixed choice, not a claimed optimal stabilizing gain.

## 3. The exact cycle pair

For $r\ge2$, let $N_r$ have ones on its superdiagonal and zero elsewhere, and let $J_r=e_re_1^T$. For $0<\gamma\le1/10$ and $\sigma\in\{-1,+1\}$, put


$$
s_\sigma=(2+\sigma)\gamma,\qquad
E_{\sigma}^{(r)}=-2\gamma I_r+N_r+s_\sigma^rJ_r.
\tag{Lw4}
$$


For $r=1$, use the same formula with $N_1=0,J_1=[1]$, so that $E_\sigma^{(1)}=[\sigma\gamma]$.

If $m>r$, embed (Lw4) on the chosen directed cycle and put $-1/2$ on each remaining excitatory diagonal, with all other connections zero. Call the result $E_\sigma$.

**Lemma Lw2 (opposite labels and a small drift difference).** These matrices obey


$$
\alpha(E_\sigma)=\sigma\gamma,\qquad
\|E_\sigma\|_2\le6/5<3/2,
\tag{Lw5}
$$


and


$$
A_+-A_-=d_r(\gamma)\,e_re_1^T,
\qquad d_r(\gamma)=(3^r-1)\gamma^r,
\tag{Lw6}
$$


where the rank-one matrix in (Lw6) is in the full state coordinates. Their stationary covariance, full stability and inhibitory stability satisfy the common bounds in Lemma Lw1.

Both have a strictly positive deterministic working point and a strictly positive external drive. For example, take excitatory means $\boldsymbol1_m$ and inhibitory means $2\boldsymbol1_m$. The required drive is


$$
-A_\sigma\binom{\boldsymbol1_m}{2\boldsymbol1_m}
=\binom{16\boldsymbol1_m-E_\sigma\boldsymbol1_m}{8\boldsymbol1_m}>0.
\tag{Lw7}
$$


**Proof.** The weighted cyclic shift $N_r+s^rJ_r$ has characteristic polynomial $z^r-s^r$. Its eigenvalue with greatest real part is the positive root $s$, so the shifted spectral abscissa is $-2\gamma+s_\sigma=\sigma\gamma$. All extra diagonal blocks have eigenvalue $-1/2< -\gamma$. For $r\ge2$, the Euclidean norm of the weighted shift is $\max\{1,s^r\}=1$; adding the diagonal costs at most $2\gamma\le1/5$. The $r=1$ case is immediate. The difference changes only the wrap-around edge and is exactly (Lw6). Each row sum of $E_\sigma$ is at most 1, which proves (Lw7). ∎

For $r\ge2$, the excitatory matrices on the cycle are irreducible. They need not be reversible or normal. Their positive Perron vectors can be chosen as


$$
v_i=s^{i-1},\qquad w_i=s^{r-i},\qquad
w^Tv=r s^{r-1}.
$$


Their Euclidean eigenvalue condition number is therefore exactly


$$
\kappa_{\rm Perron}(s)
=\frac{1+s^2+\cdots+s^{2(r-1)}}{r s^{r-1}}.
\tag{Lw8}
$$


Thus this target condition number diverges as $\gamma^{-(r-1)}$ while all the actual full-dynamics bounds (Lw2)–(Lw3) remain unchanged. This is a concrete reason that a full-system norm/stability constraint alone cannot be substituted for a target-conditioning assumption.

## 4. Stationary initial states cost only quadratic information

Write $\Sigma_\pm$ for the two stationary covariances, and $d=d_r(\gamma)$. The following constants are intentionally loose and dimension independent.

**Lemma Lw3 (initial-distribution relative entropy).**


$$
\|\Sigma_+-\Sigma_-\|_F\le32d,
\qquad
D_{\rm KL}\bigl(N(0,\Sigma_+)\,\|\,N(0,\Sigma_-)\bigr)
\le2^{18}d^2.
\tag{Lw9}
$$


**Proof.** Subtract the two Lyapunov equations, using $A_+$ for the left-hand operator. With $\Delta A=A_+-A_-$,


$$
\Sigma_+-\Sigma_-=
\int_0^\infty e^{A_+t}
(\Delta A\,\Sigma_-+\Sigma_-\Delta A^T)e^{A_+^Tt}\,dt.
$$


The integrand has Frobenius norm at most
$4e^{-t}\cdot8\|\Delta A\|_F=32d e^{-t}$, proving the first bound.

For arbitrary covariances $S,T\succeq aI$, consider
$f(u)=D_{\rm KL}(N(0,T+u(S-T))\|N(0,T))$. The elementary Gaussian density formula gives $f(0)=f'(0)=0$ and


$$
f''(u)=\tfrac12\operatorname{tr}
\bigl[(T+u(S-T))^{-1}(S-T)
(T+u(S-T))^{-1}(S-T)\bigr]
\le\frac{\|S-T\|_F^2}{2a^2}.
$$


Integrating twice gives $f(1)\le\|S-T\|_F^2/(4a^2)$.
Use $a=1/32$ and the first bound in (Lw9), obtaining
$256\cdot32^2 d^2=2^{18}d^2$. No small-relative-error expansion or unproved asymptotic equivalence is used. ∎

## 5. Arbitrary adaptive controls and stopping times

In one trial the investigator starts from the unknown model's own independent stationary state and evolves


$$
dX_t=(A_\sigma X_t+B_Eu_t)\,dt+dW_t.
\tag{Lw10}
$$


The input $u$ may depend predictably on all observations so far, including the full state in the more informative comparison experiment. Trial termination $\tau$ may be any stopping time. A policy is nonanticipative, uses the same measurable decision rule under both models, has a unique nonexplosive weak law for the controlled experiment under each model, and has finite expected duration and input energy. The same well-posed interpretation is required for the bounded stopped localizations used below. Initially one may take bounded stopping times and bounded predictable controls; the finite-energy version follows by stopping/truncation of the stochastic likelihood and monotone limits. A policy cannot receive an uncharged model-dependent oracle in its initialization.

**Lemma Lw4 (charged occupation bound).** Under either model,


$$
\mathbb E_\sigma\int_0^\tau X_{1,t}^2\,dt
\le32+8\mathbb E_\sigma\tau
+32\mathbb E_\sigma\int_0^\tau\|u_t\|^2\,dt.
\tag{Lw11}
$$


**Proof.** On the same probability space write $X=X^0+z$, where $X^0$ uses the same stationary initial state and the same Brownian motion but no control, and


$$
z_t=\int_0^t e^{A_\sigma(t-s)}B_Eu_s\,ds.
$$


Define the positive semidefinite observation Gramian


$$
Q=\int_0^\infty e^{A_\sigma^Tt}e_1e_1^Te^{A_\sigma t}\,dt.
$$


It satisfies $A_\sigma^TQ+QA_\sigma=-e_1e_1^T$ and
$\operatorname{tr}Q=\int_0^\infty\|e^{A_\sigma^Tt}e_1\|^2dt\le4$.
In particular, $\mathbb E(X_0^TQX_0)=\operatorname{tr}(Q\Sigma_\sigma)\le16$.
Apply Itô's formula to $(X_t^0)^TQX_t^0$, stopped first at bounded localized times. The martingale term has zero expectation and the terminal quadratic form is nonnegative. Therefore


$$
\mathbb E\int_0^\tau (X_{1,t}^0)^2dt
\le16+4\mathbb E\tau.
$$


The limiting version follows by monotone convergence after localization; this argument is valid although $\tau$ depends on the controlled path, because $X^0$ is adapted to the same underlying filtration.

For each realized stopping time, truncate $u$ after $\tau$. The pathwise convolution inequality and $\int_0^\infty2e^{-t/2}dt=4$ give


$$
\int_0^\tau z_{1,t}^2dt\le16\int_0^\tau\|u_t\|^2dt.
$$


Finally use $(X_1^0+z_1)^2\le2(X_1^0)^2+2z_1^2$. This yields (Lw11). ∎

**Lemma Lw5 (one-trial information).** The full stopped-path experiment, including its initial state, stopping time and complete recorded input, satisfies


$$
D_{\rm KL}(\mathsf P_+\|\mathsf P_-)
\le d^2\left(2^{18}+16
+4\mathbb E_+\tau
+16\mathbb E_+\int_0^\tau\|u_t\|^2dt\right).
\tag{Lw12}
$$


**Proof.** The two policies use the same feedback rule. Hence the control term cancels from the difference of their conditional drifts. The Gaussian drift-change likelihood (Girsanov formula) gives initial relative entropy plus


$$
\frac12\mathbb E_+\int_0^\tau
\|(A_+-A_-)X_t\|^2dt
=\frac{d^2}{2}\mathbb E_+\int_0^\tau X_{1,t}^2dt.
$$


Substitute (Lw9) and (Lw11). For a bounded stopped likelihood this equality follows directly by taking the expectation of the stochastic-exponential logarithm; its stochastic integral has mean zero. Localize the likelihood and the control energy, then use the finite upper bound (Lw11) and lower semicontinuity of relative entropy for the finite-energy experiment. The resulting inequality (Lw12) is all that is needed. Observing less than the full state cannot increase it. ∎

The coefficient 16 in the constant term accounts for adaptive stopping of a stationary initial trajectory. If a trial duration is selected before its independent initial state is drawn, the uncontrolled occupation is simply at most $4\mathbb E\tau$; the extra 16 may then be removed. The more general form is retained to cover stopping rules within a trial.

## 6. The resource lower bound

Let a sequential experimental policy use an adaptive number $N$ of independent stationary resets. In trial $j$, choose its input and stopping time using all preceding data and its current observations. Include arbitrary randomization independent of the unknown model. Its total expected resource under model $\sigma$ is


$$
\mathcal B_\sigma=
\mathbb E_\sigma N+
\mathbb E_\sigma\sum_{j=1}^N\tau_j+
\mathbb E_\sigma\sum_{j=1}^N\int_0^{\tau_j}\|u_{j,t}\|^2dt.
\tag{Lw13}
$$


One unit is charged per independent reset, in addition to elapsed trial time and input energy. This is an explicit normalized mathematical budget, not a statement about the total physical energy of an experimental device. Any chosen physical positive weights for the three resources can be handled by changing the constant.

**Theorem Lw6 (uniform cycle-dependent minimax obstruction).** Suppose the class contains the pair (Lw4)–(Lw6), and a policy satisfies $\max_\sigma\mathcal B_\sigma\le B$. Write $R$ for its larger sign-classification error probability. Even with complete state paths and input records,


$$
\boxed{
R\ \ge\ \frac14\exp\{-C\,(3^r-1)^2\gamma^{2r}B\},
\qquad C=2^{18}+16.
}
\tag{Lw14}
$$


Consequently, to have $R\le\eta<1/4$, it is necessary that


$$
\boxed{
B\ \ge\
\frac{\log(1/(4\eta))}
{C(3^r-1)^2\gamma^{2r}}.
}
\tag{Lw15}
$$


The constant $C$ is independent of the number of excitatory and inhibitory populations and the chosen cycle length. For a fixed number $n$ of trials, each with expected duration at most $T_0$ and expected input energy at most $E_0$, the same lower bound holds with $B=n(1+T_0+E_0)$.

**Proof.** Conditional on past data, experimental randomization and action-selection kernels are the same under the two models. The relative-entropy chain rule thus adds only the conditional experimental divergences. Each reset is independent and has the stationary initial law used above. Applying Lemma Lw5 conditionally and summing gives


$$
D_{\rm KL}(\mathsf P_+^{\rm transcript}\|\mathsf P_-^{\rm transcript})
\le d^2\left[(2^{18}+16)\mathbb E_+N
+4\mathbb E_+\sum_j\tau_j
+16\mathbb E_+\sum_j\int\|u_j\|^2\right]
\le C d^2B.
$$


Truncating the number of trials proves the same statement for every integrable adaptive $N$. The total budget is charged under the actual laws, not an assumed parameter-independent schedule.

For any two laws with affinity $\rho=\int\sqrt{pq}$, Cauchy–Schwarz gives $\operatorname{TV}\le\sqrt{1-\rho^2}$. Thus equal-prior Bayes error is at least $\rho^2/4$, and maximum error is at least this Bayes error. Jensen's inequality gives
$\rho=\mathbb E_+\exp[-\tfrac12\log(d\mathsf P_+/d\mathsf P_-)]\ge\exp[-D_{\rm KL}/2]$. Therefore $R\ge\exp[-D_{\rm KL}]/4$. Substitute the transcript divergence and (Lw6). ∎

### Consequences with no hidden change of contract

1. **Fixed graph and small margin.** Every allowed simple directed $r$-cycle permits a lower-bound family with exponent $2r$, even if every excitatory population is independently controlled and all hidden states are also observed. Parts I–II provide that global perturbation and estimation argument.
2. **Dimension dependence at a fixed margin.** At $\gamma=1/10$, $d_r=(3/10)^r-(1/10)^r$. Hence the necessary resource is exponentially large in $r$, despite the same full drift bound 16, spectral margin $1/2$, inhibitory margin 8 and stationary covariance interval $[1/32,4]$.
3. **No time-free sample bound.** A single arbitrarily long trial can gather arbitrarily much information. It is therefore essential to charge duration. The theorem bounds total resources; it does not falsely claim that the number of trials alone controls all adaptive experiments.
4. **No free baseline oracle.** The pair's passive laws need not coincide. The theorem is for finite acquired information and cannot be applied after an exact infinite-precision baseline law is supplied free of charge. The original S3 fibre theorem and its counterexamples have different, explicitly stronger side information.
5. **No new general stochastic-calculus principle.** Cyclic Jordan-root sensitivity, Gaussian relative entropy, drift-change likelihoods and data processing are established tools. The claim here is the explicit uniformly stable, bounded-noise Dale realization, the arbitrary-policy charged information bound, and its graph-dependent consequence in this experimental contract.

### 6.1 The same obstruction with a common known positive baseline drive

For the cycle block let $E_0=-2\gamma I_r+N_r$, embedded with the same $-1/2$ diagonal on the remaining coordinates. Define the **same** drive under both models by


$$
b_E=16\boldsymbol1_m-E_0\boldsymbol1_m>0,
\qquad b_I=8\boldsymbol1_m>0.
\tag{Lw18}
$$


The real, noncentered experiment is now


$$
dX_t=(A_\sigma X_t+b+B_Eu_t)\,dt+dW_t,
\qquad X_0\sim N(\mu_\sigma,\Sigma_\sigma),
\tag{Lw19}
$$


where the investigator may know $b$ exactly, while $\mu_\sigma$ is not supplied by an oracle. Both mean vectors are strictly positive. Direct solution of $A_\sigma\mu_\sigma+b=0$ gives


$$
\mu_{E,\sigma}
=(8I-E_\sigma)^{-1}(8I-E_0)\boldsymbol1_m
=\boldsymbol1_m+s_\sigma^r(8I-E_\sigma)^{-1}e_r,
\qquad
\mu_{I,\sigma}=\mu_{E,\sigma}+\boldsymbol1_m.
\tag{Lw20}
$$


The matrix inverse is entrywise nonnegative, since $E_\sigma$ is Metzler and $8>\alpha(E_\sigma)$. Also $\|(8I-E_\sigma)^{-1}\|_2\le(8-6/5)^{-1}=5/34$. It follows that every excitatory mean lies in $[1,11/10]$, since $s_\sigma^r\le3/10$ and $(3/10)(5/34)=3/68<1/10$; every inhibitory mean lies in $[2,21/10]$.

Subtracting the mean equations, and using the rank-one difference, yields


$$
\mu_{E,+}-\mu_{E,-}
=d\,\mu_{E,-,1}(8I-E_+)^{-1}e_r.
$$


The two inhibitory means have the same difference. Therefore


$$
\|\mu_+-\mu_-\|_2
\le\sqrt2\,\frac{11}{10}\,\frac5{34}\,d
\le\frac{33}{136}d<\frac14d.
\tag{Lw21}
$$


The Gaussian initial-state divergence is the covariance divergence in (Lw9) plus $\tfrac12(\mu_+-\mu_-)^T\Sigma_-^{-1}(\mu_+-\mu_-)$. By (Lw3) and (Lw21), the extra term is at most $d^2$.

For the path term, write $X=\mu_\sigma+Z^0+z$, where $Z^0$ is the centered stationary uncontrolled process in Lemma Lw4 and $z$ is the controlled convolution. Using the three-term square bound and $|\mu_{\sigma,1}|\le11/10$,


$$
\mathbb E\int_0^\tau X_{1,t}^2dt
\le48+16\mathbb E\tau
+48\mathbb E\int_0^\tau\|u_t\|^2dt.
\tag{Lw22}
$$


The baseline drive cancels in the drift-change likelihood because it is identical and known under both hypotheses. Applying the same conditional chain rule as before proves


$$
D_{\rm KL}(\mathsf P_+^{\rm transcript}\|\mathsf P_-^{\rm transcript})
\le(2^{18}+32)d^2 B,
\quad
R\ge\frac14\exp\{-(2^{18}+32)(3^r-1)^2\gamma^{2r}B\}.
\tag{Lw23}
$$


This is the form appropriate when a calibrated baseline drive is part of the experiment. The means are genuine observations to be estimated, not preknown equalities. Their slight difference does not remove the lower bound, even though the investigator sees the complete state path. Full noiseless covariance/response functions remain excluded as free side information.

## 7. A well-conditioned class still requires the quadratic margin rate

The cycle lower bound does not imply that every fixed network has the difficult exponent $2r$. A fixed, nondegenerate irreducible family has a different local information scale.

Let $G$ be any fixed strongly connected excitatory support graph, and let $W$ be any fixed nonnegative irreducible matrix with precisely that off-diagonal support. Choose $c>0$ so small that


$$
E_0=c\bigl(W-\rho(W)I_m\bigr),\qquad \|E_0\|_2\le1/4.
\tag{Lw16}
$$


For $0<\gamma\le1/4$, put $E_\pm=E_0\pm\gamma I_m$, and use the embedding (Lw1). Then $\alpha(E_\pm)=\pm\gamma$, the positive left and right Perron vectors are fixed, and every spectral separation from the other excitatory eigenvalues is exactly the corresponding fixed separation for $E_0$. In particular the Perron condition number and the positive-vector balance are independent of $\gamma$. Both $\|E_\pm\|\le1/2$, so all common full-dynamics and covariance bounds still apply. For a positive Perron vector $v$, choose the positive working point $(v,2v)$; its external drive is $((16\mp\gamma)v,8v)>0$.

**Corollary Lw7 (nondegenerate quadratic lower bound).** For the same adaptive data and resource contract as Theorem Lw6, this two-point subfamily obeys


$$
R\ge\frac14\exp\{-4mC\gamma^2B\},\qquad C=2^{18}+16.
\tag{Lw17}
$$


Thus $B\ge[4mC\gamma^2]^{-1}\log(1/(4\eta))$ is necessary for worst-case error at most $\eta<1/4$. The conclusion concerns a fixed graph and a fixed nondegenerate Perron geometry. It is not a joint sharp minimax statement in both $\gamma$ and an arbitrarily variable condition-number bound.

**Proof.** The full drift difference is $2\gamma\operatorname{diag}(I_m,0)$, of Frobenius norm $2\gamma\sqrt m$. Lemma Lw3 therefore gives initial relative entropy at most $2^{18}\cdot4m\gamma^2$. For the stopped-path term, repeat Lemma Lw4 with


$$
Q_E=\int_0^\infty e^{A^Tt}C_E^TC_Ee^{At}\,dt,
\quad \operatorname{tr}Q_E\le4m,
\quad \operatorname{tr}(Q_E\Sigma)\le16m.
$$


The uncontrolled excitatory occupation is at most $16m+4m\mathbb E\tau$. The controlled convolution has the vector-valued pathwise bound $\int\|C_Ez_t\|^2dt\le16\int\|u_t\|^2dt$. Consequently


$$
\mathbb E\int_0^\tau\|C_EX_t\|^2dt
\le32m+8m\mathbb E\tau+32\mathbb E\int_0^\tau\|u_t\|^2dt.
$$


Multiplication by $(2\gamma)^2/2$, summation and the testing argument of Theorem Lw6 prove the result (bounding the energy coefficient by its larger $m$-multiple when necessary). ∎

This corollary also illustrates the exact limitation of using a fixed circuit class in the earlier manuscript: a quadratic rate on one well-conditioned family cannot establish a quadratic upper bound over all bounded-drift networks. The cycle family of §3 lies in the same rough full-system norm/stability/covariance bounds but approaches a different excitatory conditioning boundary.

## 8. Strict signs and exactly prescribed allowed support

The clean pair has zero connections. If the experimental class requires every allowed edge of $G$ to be positive and every permitted inhibitory edge to be negative, a common sufficiently small strict-sign perturbation can be added without changing the exponent. This paragraph is an optional extension with a factor-two adjustment of the margin; it does not assert that the exact equalities $\alpha(E_\pm)=\pm\gamma$ survive.

For $r\ge2$, the positive eigenvector of the cycle block has coordinates $1,s,\ldots,s^{r-1}$; set each extra excitatory coordinate to 1. Its least coordinate is at least $\gamma^{r-1}$. Add the same $\eta>0$ to every allowed off-diagonal excitatory edge, with $\eta\le\gamma^{r+1}/(100m)$. The Collatz upper estimate then shifts the maximum row ratio by at most $m\eta/\gamma^{r-1}\le\gamma^2/100$; spectral monotonicity gives the lower comparison. The two labels therefore still satisfy $\alpha(E_+)\ge\gamma$ and $\alpha(E_-)\le-\gamma/2$, and all added allowed edges are strict. For $r=1$ choose a coordinate of the diagonal hard pair and apply the same positive-vector estimate directly.

Add common negative inhibitory entries and common positive/negative E-to-I/I-to-E entries with the same magnitude as well. One explicit complete-inhibitory choice is $R=\eta\left(\begin{smallmatrix}H_G&-J\\J&-J\end{smallmatrix}\right)$, where $J$ is the all-ones matrix and $H_G$ has ones precisely on the allowed excitatory off-diagonal edges. Here $\|R\|_2\le2m\eta\le1/10$. The entire perturbation away from $A(0)$ has norm at most $6/5+1/10<3/2$, so the proof with the same $P$ still gives $\|e^{At}\|\le2e^{-t/2}$. The estimate $\|A(0)\|=8(1+\sqrt5)/2<13$, plus $13/10$, preserves the bound 16; hence (Lw3) is preserved with its original constants. The inhibitory block is $-8I-\eta J$ and still has spectral abscissa at most $-8$. The correction to $A(\boldsymbol1,2\boldsymbol1)^T$ is nonpositive, so (Lw7) remains a positive-drive witness. The cross-coupling matrices $\pm(8I+\eta J)$ are invertible, preserving the two-step minimality checks. The difference of the two full drifts remains precisely $d_re_re_1^T$, because the perturbation is common.

Rescale the initial margin parameter by a fixed factor to obtain any desired final margin. This leaves the power $\gamma^{-2r}$ unchanged. The exact-support extension should only be used with an explicitly specified allowed graph and perturbation magnitude; it is not an assertion that previously fixed zero edges can be changed without authorization.

## 9. Verification and remaining questions

The accompanying script `code/check_uniform_lower.py` checks the exact cycle characteristic polynomial, Perron eigenvectors, common Lyapunov identity, rank-one difference, minimality and positive working point over finitely many rational instances. A separate floating-point section checks stationary covariance and full stability on representative instances. These are development diagnostics; the proofs above establish the universal statements.

Not established here: exact minimax constants; the optimal allocation among reset count, elapsed time and input energy; sharp lower bounds when a complete noiseless baseline law is free; all possible restricted actuator/sensor geometries; nonlinear or spike-count models; or a global priority certificate.

# References for the new main manuscript

- **[XGF22]** Liang Xu, Baiwei Guo, Giancarlo Ferrari-Trecate. *Finite-sample-based Spectral Radius Estimation and Stabilizability Test for Networked Control Systems*. European Control Conference (ECC), 2087–2092 (2022). [DOI: 10.23919/ECC55457.2022.9838044](https://doi.org/10.23919/ECC55457.2022.9838044).

- **[OO22]** Samet Oymak, Necmiye Ozay. *Revisiting Ho–Kalman-Based System Identification: Robustness and Finite-Sample Analysis*. IEEE Transactions on Automatic Control 67(4), 1914–1928 (2022). [DOI: 10.1109/TAC.2021.3083651](https://doi.org/10.1109/TAC.2021.3083651).

- **[Lee22]** Holden Lee. *Improved rates for prediction and identification of partially observed linear dynamical systems*. ALT 2022, PMLR 167, 668–698 (2022). [Primary source](https://proceedings.mlr.press/v167/lee22a.html).

- **[SBR19]** Max Simchowitz, Ross Boczar, Benjamin Recht. *Learning Linear Dynamical Systems with Semi-Parametric Least Squares*. COLT 2019, PMLR 99, 2714–2802 (2019). [Primary source](https://proceedings.mlr.press/v99/simchowitz19a.html).

- **[WSJ21]** Andrew Wagenmaker, Max Simchowitz, Kevin Jamieson. *Task-Optimal Exploration in Linear Dynamical Systems*. ICML 2021, PMLR 139, 10641–10652 (2021). [Primary source](https://proceedings.mlr.press/v139/wagenmaker21a.html).

- **[TP21]** Anastasios Tsiamis, George J. Pappas. *Linear Systems Can Be Hard to Learn*. IEEE CDC 2021, 2903–2910 (2021). [DOI: 10.1109/CDC45484.2021.9682778](https://doi.org/10.1109/CDC45484.2021.9682778).

- **[TZMMP22]** Anastasios Tsiamis, Ingvar Ziemann, Manfred Morari, Nikolai Matni, George J. Pappas. *Learning to Control Linear Systems can be Hard*. COLT 2022, PMLR 178, 1–38 (2022). [Primary source](https://proceedings.mlr.press/v178/tsiamis22a/tsiamis22a.pdf).

- **[Elsner85]** Ludwig Elsner. *An optimal bound for the spectral variation of two matrices*. Linear Algebra and its Applications 71, 77–80 (1985). [DOI: 10.1016/0024-3795(85)90236-8](https://doi.org/10.1016/0024-3795(85)90236-8).

- **[MBO97]** Julio Moro, James V. Burke, Michael L. Overton. *On the Lidskii–Vishik–Lyusternik Perturbation Theory for Eigenvalues of Matrices with Arbitrary Jordan Structure*. SIAM Journal on Matrix Analysis and Applications 18(4), 793–817 (1997). [DOI: 10.1137/S0895479895294666](https://doi.org/10.1137/S0895479895294666).

- **[ME98]** Yanyuan Ma, Alan Edelman. *Nongeneric eigenvalue perturbations of Jordan blocks*. Linear Algebra and its Applications 273(1–3), 45–63 (1998). [DOI: 10.1016/S0024-3795(97)00342-X](https://doi.org/10.1016/S0024-3795(97)00342-X).

- **[ABG98]** Marianne Akian, Ravindra Bapat, Stéphane Gaubert. *Asymptotics of the Perron eigenvalue and eigenvector using max-algebra*. Comptes Rendus de l'Académie des Sciences, Série I, 327(11), 927–932 (1998). [DOI: 10.1016/S0764-4442(99)80137-2](https://doi.org/10.1016/S0764-4442(99)80137-2).

- **[ABG06]** Marianne Akian, Ravindra Bapat, Stéphane Gaubert. *Min-plus methods in eigenvalue perturbation theory and generalised Lidskiĭ–Višik–Ljusternik theorem*. Author preprint, INRIA RR-5104; arXiv version 3 (2006). [DOI: 10.48550/arXiv.math/0402090](https://doi.org/10.48550/arXiv.math/0402090).

- **[BS25]** Florian Bünger, Alberto Seeger. *Perturbation properties of the generalized spectral radius*. Linear and Multilinear Algebra 73(4), 633–648 (2025). [DOI: 10.1080/03081087.2024.2366951](https://doi.org/10.1080/03081087.2024.2366951).

- **[SCV23]** Shengling Shi, Xiaodong Cheng, Paul M. J. Van den Hof. *Single Module Identifiability in Linear Dynamic Networks With Partial Excitation and Measurement*. IEEE Transactions on Automatic Control 68(1), 285–300 (2023). [DOI: 10.1109/TAC.2021.3137787](https://doi.org/10.1109/TAC.2021.3137787).

- **[SC17]** Sadra Sadeh, R. Angus Silver, Thomas D. Mrsic-Flogel, Dylan Richard Muir. *Assessing the Role of Inhibition in Stabilizing Neocortical Networks Requires Large-Scale Perturbation of the Inhibitory Population*. Journal of Neuroscience 37(49), 12050–12067 (2017). [DOI: 10.1523/JNEUROSCI.0963-17.2017](https://doi.org/10.1523/JNEUROSCI.0963-17.2017).

- **[SC20]** Sadra Sadeh, Claudia Clopath. *Patterned perturbation of inhibition can reveal the dynamical structure of neural processing*. eLife 9, e52757 (2020). [DOI: 10.7554/eLife.52757](https://doi.org/10.7554/eLife.52757).

- **[Sanzeni20]** Alessandro Sanzeni, Bradley Akitake, Hannah C. Goldbach, Caitlin E. Leedy, Nicolas Brunel, Mark H. Histed. *Inhibition stabilization is a widespread property of cortical networks*. eLife 9, e54875 (2020). [DOI: 10.7554/eLife.54875](https://doi.org/10.7554/eLife.54875).

- **[WM26]** Yue Kris Wu, Kenneth D. Miller. *Inter-regional interactions uncouple within-region inhibition stabilization and paradoxical responses*. Preprint, version 1 (2026). [DOI: 10.64898/2026.09.09.750483](https://doi.org/10.64898/2026.09.09.750483).

- **[EJ89]** Ludwig Elsner, Charles R. Johnson. *Nonnegative matrices, zero patterns, and spectral inequalities*. Linear Algebra and its Applications 120, 225–236 (1989). [DOI: 10.1016/0024-3795(89)90380-7](https://doi.org/10.1016/0024-3795(89)90380-7).

- **[K06]** L. Yu. Kolotilina. *Bounds and inequalities for the Perron root of a nonnegative matrix. III. Bounds dependent on simple paths and circuits*. Journal of Mathematical Sciences 137(3), 4801–4814; translated from Zap. Nauchn. Sem. POMI 323 (2005), 69–93 (2006). [DOI: 10.1007/s10958-006-0279-3](https://doi.org/10.1007/s10958-006-0279-3).


# Complete companion A: exact realization and biological compatibility

# Global biological compatibility and noise-spectrum diagnostics for hidden inhibitory circuits

## From exact fixed-noise ambiguity to a bounded supplemental experiment

Research manuscript — 29 November 2026

## Abstract

We study the identification of inhibition stabilization in stable linear population
circuits with hidden inhibitory populations. We retain the complete fixed-noise,
fixed-input equivalence theorem and its dense opposite-label examples, and close
the global biological compatibility problem for the smallest ambiguous dense
architecture: one visible excitatory population, one actuated visible inhibitory
population, and two hidden inhibitory populations. The full compatible set is
reduced to a scalar covariance coordinate, orientation-independent cubic
stability inequalities, and twelve strict hidden-orientation inequalities.
For algebraic data this gives a finite exact decision procedure, including both
components of the hidden orthogonal group. For the reference four-state data the
entire biological growth-rate interval is
$(-1,\sqrt{38}/2-3)$; fixing the visible active mean and drive replaces its upper
endpoint by a specified cubic algebraic number.

We then specify a different experiment: an independent, calibrated excitatory
noise input whose realization is not recorded. For the classified four-state
data, one output-spectrum difference at any fixed frequency determines the
growth rate, with an exact adversarial-error separation threshold. More generally,
when the full inhibitory block is stable, normalized minimum-phase spectral
factorization recovers the complete excitatory drift block without knowing the
hidden order. A scalar logarithmic diagnostic is the classical Bode integral
specialized to this experiment; we state its exact correction for an unstable
inhibitory block. An explicit finite-band error certificate is independent of
hidden dimension under an operator-norm bound. Without a rate bound, dense
positive-workpoint circuits with fixed opposite growth margins have uniformly
arbitrarily close difference spectra on every fixed finite band.

The new global biological intersection and quantified observation statements are
distinguished from inherited realization theory, spectral factorization and Bode
identities. The supplemental noise input changes the information available; it
does not invalidate the original fixed-noise impossibility. The results concern
linearized rate fluctuations and deterministic spectral-error contracts, not
finite-time experimental confidence intervals or nonlinear spiking dynamics.

## Reading map and observation contracts

Sections 2–8 retain the original fixed-noise mathematical statements and proofs.
Section 9 describes their original information boundary; Sections 10–13 supply
the further results of this continuation. They use three explicitly different
contracts:

| Contract | Information and constraints | Main result |
|---|---|---|
| Original exact data | Complete calibrated inhibitory-input response and visible covariance, fixed order and diffusion | Complete compatible linear class and the original ambiguity |
| Global biological class | Same original data, strict Dale signs, stable inhibitory block; optional fixed visible mean/drive | Complete two-hidden sign certificate and exact reference intervals |
| Supplemental noise | Same drift across two experiments; a known independent E-noise covariance is added, with its realization unobserved | One-frequency conditional diagnosis; general spectral recovery and finite-band limits |

No statement silently transfers identification from the third contract to the
first. Complete E deterministic input-response identification is already an
elementary high-frequency consequence of the resolvent expansion; the noise
contract withholds that input realization and its cross-spectrum.

## 1. Scientific question and relation to prior theory

Inhibition stabilization describes a circuit whose excitatory subsystem would be unstable if inhibitory activity were held fixed, although the complete circuit is stable. Whether a perturbation establishes this mechanism depends on which populations are stimulated, which quantities are recorded, and what is assumed about hidden populations.

The experimental and theoretical work of Ozeki et al. [1] used intracellular conductance information and additional physiological tests. Litwin-Kumar et al. [2] distinguish a particular inhibitory population's firing rate from the net inhibitory input received by excitation in circuits with several inhibitory subtypes. Large-scale and patterned inhibitory perturbations address further limitations of population-averaged responses [3,4]. Wu and Miller [5] analyze how inter-regional feedback separates a local steady-state paradoxical response from local inhibition stabilization. These results motivate an experiment-specific question: can an observer identify inhibition stabilization from complete visible activity fluctuations and complete dynamical responses to calibrated inhibitory inputs?

The relevant mathematical foundation is established. Hayden, Yuan and Gonçalves [6] characterize equivalence of stochastic linear realizations. Their Section V permits independent intrinsic noise at every state, and its continuous-family example can retain the same identity noise covariance. Shi, Cheng and Van den Hof [7] study single-module identifiability from partial excitation and measurement using both input-response and output-spectrum information. Neither latent-state ambiguity, fixed-noise spectral equivalence, nor the use of joint response and fluctuation data is asserted to originate here. Van Seeventer and Salehkaleybar [9] study signs of OU drift entries from equal-time stationary covariance with known graph structure and unknown diagonal diffusion; our data and noise assumptions are different, and sign identifiability itself is not a new question.

We specialize that theory to a fixed input map and a neuronal stability functional. The exact covariance parameterization yields a simple span criterion for a visible self-coupling and an actuator-count threshold. We then enforce a collection of physical and inferential constraints simultaneously: dense Dale signs, a stable inhibitory subnetwork, known unit noise, preserved inhibitory actuation, minimal controlled realization, positive active baselines, and opposite inhibition-stabilization labels. The explicit examples distinguish a genuine failure of the specified experiment from a counterexample obtained by appending an invisible component or changing the stipulated noise model.

The activity-only observation model used here omits the synaptic-current measurements in [1,2]. The theorem does not contradict experiments using those additional channels. It also does not decide whether actual cortical circuits are inhibition stabilized.

## 2. Model and exact data

### 2.1 Linear stochastic experiment

Let $p\ge1$ coordinates be visible and $h\ge1$ coordinates hidden. Partition


$$
A=\begin{pmatrix}P&U\\V&W\end{pmatrix},\qquad
 B=\binom{B_o}{0},\qquad
 C=(I_p\ \ 0),\qquad
 D=\operatorname{diag}(D_o,D_h),                 \tag{2.1}
$$


where $D_o,D_h$ are fixed known positive diagonal matrices. The experiment is


$$
dX(t)=(AX(t)+Bu(t))\,dt+D^{1/2}d\mathcal W(t),
 \qquad Y(t)=CX(t).                              \tag{2.2}
$$


Here $\mathcal W$ is standard Brownian motion. The notation $W$ in (2.1) denotes a drift block, not the Brownian motion. Every compared model has the same $p,h,B,C,D$.

Assume that $A$ is Hurwitz, $(A,B)$ is controllable, and $(C,A)$ is observable. We call the latter two properties deterministic minimality. We do not replace them by a claim about the globally minimum order of a stochastic spectral factor.

The stationary covariance $\Sigma$ is the unique positive-definite solution of


$$
A\Sigma+\Sigma A^T+D=0.                         \tag{2.3}
$$


The ideal data are the two complete matrix-valued functions


$$
K_A(t)=Ce^{At}B,\qquad
 \Gamma_A(t)=Ce^{At}\Sigma C^T,\qquad t\ge0.       \tag{2.4}
$$


Thus we include all impulse-response times and all stationary covariance lags. This is more information than a static susceptibility, a paradoxical-response sign, or equal-time covariance. Negative covariance lags follow by transposition. Stationary output processes are Gaussian and continuous, so $\Gamma_A$ determines their finite-dimensional distributions and continuous-path law.

For a deterministic locally integrable input on a finite time interval, starting from the unforced stationary state,


$$
Y(t)=\eta(t)+\int_0^tK_A(t-s)u(s)\,ds,           \tag{2.5}
$$


where $\eta$ has the unforced stationary visible law. Equality of $K,\Gamma$ therefore gives equality of the complete visible experiment for every such prescribed input.

The full state dimension is fixed in the classification theorem. The explicit indistinguishable pair later remains a valid impossibility example if a larger model class is allowed, but does not classify all higher-order alternatives.

### 2.2 Neural interpretation

For the neuronal application, coordinate 1 is the only excitatory population; every other coordinate is inhibitory. Coordinates $2,\ldots,p$ are visible inhibitory populations and the remaining $h$ inhibitory populations are hidden. Time is nondimensionalized to unit leak, and the synaptic matrix is


$$
J=A+I.
$$


Our dense examples satisfy the stronger strict Dale conditions


$$
J_{i1}>0,\qquad J_{ij}<0\quad(j\ge2)             \tag{2.6}
$$


for every row $i$, including diagonal entries. The variables $X$ are signed fluctuations about an active baseline.

The excitatory-only growth rate is


$$
a_E=A_{11}=P_{11}.                              \tag{2.7}
$$


Since the full circuit is stable, $a_E>0$ means inhibition stabilization, abbreviated ISN; $a_E<0$ means strictly non-ISN. The boundary $a_E=0$ has neither strict label. Our examples additionally have a Hurwitz inhibitory principal block, so the non-ISN partner is not explained by an autonomously unstable inhibitory subnetwork.

The general linear classification does not require Dale signs. We state separately when its local deformations preserve strict neuronal sign and stability constraints.

## 3. Complete intervention-compatible equivalence class

Define


$$
Z=U^TD_o^{-1}B_o,\qquad
 X_H=HU^TD_o^{-1},                              \tag{3.1}
$$


and, for a symmetric $h\times h$ matrix $H$,


$$
R(H)=D_h-WH-HW^T-HU^TD_o^{-1}UH.               \tag{3.2}
$$


The covariance-equivalence construction underlying the next theorem is a specialization of [6]. Preserving the fixed deterministic input imposes the additional annihilation condition $HZ=0$.

**Theorem 3.1 (exact compatible visible drifts).** Under the assumptions of Section 2.1, the complete set of visible drift blocks among models with the same $K,\Gamma,p,h,B,C,D$ and deterministic minimality is


$$
\mathcal P=
 \left\{
 P-UHU^TD_o^{-1}:
 H=H^T,\ HZ=0,\ R(H)>0
 \right\}.                                      \tag{3.3}
$$


For each admissible $H$, every choice of invertible $T$ satisfying


$$
TR(H)T^T=D_h                                    \tag{3.4}
$$


gives a compatible realization by


$$
S=\begin{pmatrix}I_p&0\\TX_H&T\end{pmatrix},
 \qquad A'=SAS^{-1}.                             \tag{3.5}
$$


Conversely, every compatible realization is of this form. One continuous choice, equal to the identity at $H=0$, is


$$
T(H)=D_h^{1/2}R(H)^{-1/2}.                       \tag{3.6}
$$


The set (3.3) is for the stated linear Gaussian class. Global biological inequality or sparsity constraints can reduce it. At a strictly interior Dale-compatible model, sufficiently small admissible $H$, with (3.6), preserve the strict signs.

### 3.1 Proof of necessity

Equality of the impulse kernels implies equality of all Markov parameters


$$
CA^kB=CA'^kB\qquad(k\ge0).
$$


A self-contained minimal-realization argument is useful. On the reachable span, map


$$
\sum_k A^kBb_k\ \longmapsto\ \sum_k A'^kBb_k.
$$


If the first sum is zero, applying $CA^j$ for every $j$ and using Markov equality shows that the second sum has zero output after every additional power of $A'$. Observability of the primed model makes that sum zero. Reversing the argument gives an invertible map $S$. Its definition implies


$$
A'=SAS^{-1},\qquad SB=B,\qquad CS=C.             \tag{3.7}
$$


Since $C=(I_p\ 0)$, the last condition forces


$$
S=\begin{pmatrix}I_p&0\\TX&T\end{pmatrix}
$$


for some invertible $T$ and some $X$.

Pull the primed stationary covariance back to the original coordinates and write


$$
E=S^{-1}\Sigma'S^{-T}-\Sigma.
$$


Equality of covariance kernels and $CS=C$ give


$$
Ce^{At}EC^T=0\qquad(t\ge0).
$$


Differentiating at zero yields $CA^kEC^T=0$ for every $k$. Observability gives $EC^T=0$. Since $E$ is symmetric, it must have the form


$$
E=\bar H:=\operatorname{diag}(0,H),\qquad H=H^T. \tag{3.8}
$$


Subtracting the Lyapunov equations in the original coordinates gives


$$
S^{-1}DS^{-T}=D-A\bar H-\bar H A^T.             \tag{3.9}
$$


Equivalently, $S(D-A\bar H-\bar H A^T)S^T=D$. The visible-hidden block of this identity is zero exactly when


$$
D_oX^T=UH.
$$


Hence $X=X_H$. Substituting this equality into the hidden block gives


$$
TR(H)T^T=D_h.
$$


In particular, $R(H)$ is positive definite. Finally, the input condition $SB=B$ implies


$$
X_HB_o=HU^TD_o^{-1}B_o=HZ=0.
$$


Direct block multiplication in (3.5) now yields


$$
P'=P-UHU^TD_o^{-1}.
$$


This proves necessity and includes every compatible minimal realization.

### 3.2 Proof of sufficiency and actual realization

Let $H=H^T$, $HZ=0$, and $R(H)>0$. Choose $T$ by (3.6), so that $TR(H)T^T=D_h$, and define $S,A'$ by (3.5). The construction gives $CS=C$, $SB=B$, and therefore $K_{A'}=K_A$.

Set


$$
\Sigma'=S(\Sigma+\bar H)S^T.                    \tag{3.10}
$$


The same block multiplication used above proves (3.9), so


$$
A'\Sigma'+\Sigma'A'^T+D=0.
$$


Because $A'$ is similar to the Hurwitz matrix $A$ and $D>0$, the stable Lyapunov equation has a unique positive-definite solution. Thus (3.10) is a genuine stationary covariance. No separate unproved condition $\Sigma+\bar H>0$ is required: it follows from this argument.

Using $\bar HC^T=0$ and $CS=C$,


$$
Ce^{A't}\Sigma'C^T
 =Ce^{At}(\Sigma+\bar H)C^T
 =Ce^{At}\Sigma C^T.
$$


Hence $\Gamma_{A'}=\Gamma_A$. Controllability and observability are preserved by the similarity and the preserved input/output maps. Equation (3.6) is continuous near $H=0$ and gives $T(0)=I_h$, $S(0)=I$.

Strict Dale signs, a Hurwitz inhibitory block, and positivity of a specified baseline and its external drive are open conditions. Therefore they persist for sufficiently small $H$ whenever they hold strictly at the reference model. This local conclusion does not preserve an arbitrarily prescribed pattern of zero edges. ∎

### 3.3 Scope and coordinate invariance

The theorem is exact rather than a tangent-space relaxation. The positivity condition $R(H)>0$ gives an actual same-noise stable realization for every displayed drift. Local use merely avoids crossing additional biological inequality boundaries.

Hidden coordinates are not observed, but the identification tests below are invariant under the allowed changes of hidden coordinates. In (3.5),


$$
U'=UT^{-1},\qquad
 Z'=T^{-T}Z,\qquad U'^Te_i=T^{-T}U^Te_i.          \tag{3.11}
$$


Thus membership of $U^Te_i$ in $\operatorname{col}Z$, and the relevant rank differences, do not depend on a particular hidden basis. Constructing a compatible realization from finite, noisy data remains an estimation problem not solved here.

## 4. Identifiability and the number of independent interventions

For visible coordinate $i$, put


$$
u_i=U^Te_i,\qquad d_i=(D_o)_{ii}>0.
$$


The diagonal-noise hypothesis gives


$$
P'_{ii}-P_{ii}=-\frac{u_i^THu_i}{d_i}.           \tag{4.1}
$$


**Theorem 4.1 (self-coupling criterion).** The value $P_{ii}$ is globally identifiable in the fixed-dimensional linear model class if and only if


$$
u_i\in\operatorname{col}Z.                      \tag{4.2}
$$


At a model satisfying strict open biological constraints, the same condition is necessary and sufficient for local identification within that constrained class.

**Proof.** If $u_i\in\operatorname{col}Z$, every admissible $H$ annihilates $u_i$, so (4.1) is zero for every compatible model.

Otherwise let $v$ be the orthogonal projection of $u_i$ onto $\ker Z^T$. Then $v\ne0$, $v^Tu_i=\|v\|^2$, and


$$
H_t=t vv^T
$$


satisfies $H_tZ=0$. Since $R(0)=D_h>0$, $R(H_t)>0$ for all sufficiently small positive and negative $t$. Theorem 3.1 realizes these matrices, and


$$
P'_{ii}-P_{ii}
 =-\frac{t}{d_i}\|v\|^4.                         \tag{4.3}
$$


Thus the value varies on both sides of the reference value in arbitrarily small neighborhoods. Strict open biological constraints are preserved by the continuous construction. ∎

Local variation of the numerical value does not imply that its sign can be reversed from every reference model. A parameter far from zero can vary locally while retaining its sign. Section 5 provides a separate exact ISN/non-ISN pair, and Section 6 proves an open set of sign ambiguity near the ISN boundary.

**Theorem 4.2 (all visible drifts and additional input directions).** The entire visible block $P$ is identifiable if and only if


$$
\operatorname{col}(U^TD_o^{-1}B_o)
 =\operatorname{col}(U^T).                       \tag{4.4}
$$


When additional visible input directions may be freely chosen, the exact minimum number needed to make $P$ identifiable is


$$
\operatorname{rank}U
 -\operatorname{rank}(U^TD_o^{-1}B_o).            \tag{4.5}
$$


**Proof.** The left column space in (4.4) is always contained in the right one. If they agree, $HZ=0$ implies $HU^T=0$, and every drift in (3.3) equals $P$.

If the inclusion is strict, some $u_i$ lies outside $\operatorname{col}Z$. Theorem 4.1 then changes $P_{ii}$ in an actual compatible realization. This proves necessity, including local necessity under strict open constraints.

Each added input vector contributes at most one new dimension to the column space of $Z$. At least the difference (4.5) is therefore needed. Conversely, the linear map $w\mapsto U^TD_o^{-1}w$ maps onto $\operatorname{col}U^T$. Choose images extending a basis of the current span to a basis of that full space and choose visible preimages as the new input directions. Exactly (4.5) directions suffice. ∎

This is an algebraic actuator-design statement. It assumes that the relevant compatible coupling subspace is available; it is not a finite-sample, data-only design algorithm. If only a prescribed set of stimulation directions is physically available, the same span criterion decides whether that restricted set can succeed, but the unrestricted minimum (4.5) need not be attainable.

**Corollary 4.3 (generic hidden-count threshold).** Let $p=q+1$, with one visible excitatory population and $q\ge1$ visible inhibitory populations. Independently stimulate all visible inhibitory coordinates, so $B_o=(e_2,\ldots,e_p)$. In general position,


$$
\begin{array}{c|c}
 h\le q & a_E=P_{11}\text{ is identifiable}\\
 h>q & a_E=P_{11}\text{ is locally nonidentifiable}.
 \end{array}                                    \tag{4.6}
$$


**Proof.** Multiplication of the inhibitory rows of $U$ by the positive noise weights does not change their span. In general position, these $q$ rows have rank $\min(q,h)$. If $h\le q$, they span the full hidden space and hence contain $u_1$. If $h>q$, adjoining the excitatory row increases the rank from $q$ to $q+1$, so $u_1$ is outside the inhibitory span. Apply Theorem 4.1. ∎

Here “general position” excludes the vanishing of the corresponding maximal minors. Those exceptions are proper algebraic sets in the coupling parameters; on a nonempty open admissible parameter domain they have empty interior and Lebesgue measure zero. The exact criterion (4.2), not the generic count, applies to each specific circuit.

These admissible biological parameter domains are nonempty for every $q\ge1,h\ge1$. To verify this without adding silent states, write $n=q+1+h$, choose distinct negative diagonal entries with $A_{11}=-1/2$ and $A_{jj}<-1$ for $j\ge2$, and add small nonzero inhibitory edges along the directed chain $2\to3\to\cdots\to n\to1$. In that order the matrix is triangular, hence stable, and its inhibitory principal block is stable. Input $e_2$ reaches every state successively along the chain, giving a nonzero controllability determinant; output $e_1^T$ sees every state successively in the reverse order, giving a nonzero observability determinant. The signs and magnitudes of the chain edges do not cancel these determinants because the respective first-reaching terms are products of nonzero chain weights. The baseline $\mathbf1$ and drive $-A\mathbf1$ are positive when the edge weights are sufficiently small. Filling every missing edge by a sufficiently small value of its Dale-prescribed sign preserves these strict stability, positivity and minimality properties. The resulting parameter domain is open. The rank exceptions above cannot contain it, so it contains general-position models. For $h>q$, Theorem 4.1 gives actual locally equivalent Dale-compatible minimal models in this domain, without appending unobservable or uncontrollable states.

The rank counts independent spatial input directions. Repeating an experiment, using richer time waveforms, or choosing stimuli adaptively through the same input span does not increase it. Neither (4.6) nor Theorem 4.1 asserts opposite ISN labels for every $h>q$ circuit.

### 4.4 Exact scalar ranges as a consequence

The full set in Theorem 3.1 also determines a scalar range, rather than only a yes/no identification statement. By the Schur complement, $R(H)>0$ is equivalent to


$$
\begin{pmatrix}
 D_h-WH-HW^T & HU^T\\
 UH & D_o
 \end{pmatrix}>0,\qquad H=H^T,\quad HZ=0.         \tag{4.7}
$$


This is a strict linear matrix inequality on an affine linear subspace. Its feasible set is nonempty, convex, and relatively open, containing $H=0$. The functional
$\ell_i(H)=u_i^THu_i/d_i$ is linear in $H$. Therefore the set of compatible $P_{ii}$ values in the unconstrained linear model class is either a singleton or an open interval. In the nonconstant case, its endpoints are


$$
\inf P'_{ii}=P_{ii}-\sup_H\ell_i(H),\qquad
 \sup P'_{ii}=P_{ii}-\inf_H\ell_i(H),              \tag{4.8}
$$


with the infima and suprema taken over (4.7). To see openness without assuming attainment, at any feasible $H$, sufficiently small perturbations in the constraint subspace remain feasible; a direction on which $\ell_i$ is nonzero varies its image on both sides. Convexity then gives an open interval. The displayed bounds are infima and suprema over a strict-LMI domain; no endpoint-attainment claim is made.

For the base matrix in Section 5, every symmetric $H$ satisfying $HZ=0$ is $H=t vv^T$. The exact feasibility condition is $1+12t-2t^2>0$, and $a_E'=-t$. Hence its unconstrained compatible growth-rate interval is


$$
\left(-3-\frac{\sqrt{38}}2,\,
       -3+\frac{\sqrt{38}}2\right).               \tag{4.9}
$$


All values in this interval are realized by same-noise minimal stable linear models. This does not assert that all such models satisfy Dale signs or have stable inhibitory blocks; the global biological constraints may reduce the interval. The rational pair below verifies those constraints at two values of opposite sign. The strict-LMI reformulation is a direct consequence of the complete class, not an independent spectral-identification method or a finite-data algorithm.

## 5. A dense, rational ISN/non-ISN pair

### 5.1 A common base realization

Set $p=h=2$, $D=I_4$, $B=b=e_2$, $C=[I_2\ 0]$, and


$$
A_0=
 \begin{pmatrix}
 0&-2&-1&-2\\
 2&-4&-1&-1\\
 1&-1&-4&-1\\
 2&-1&-1&-4
 \end{pmatrix}.                                 \tag{5.1}
$$


The synaptic matrix $A_0+I_4$ has strict Dale signs. Direct calculation gives


$$
\chi_0(s)=(s+3)\bigl((s+3)^3+2\bigr),           \tag{5.2}
$$


$$
\det[b,A_0b,A_0^2b,A_0^3b]=-3,\qquad
 \det\binom{C}{CA_0}=-1.                         \tag{5.3}
$$


The roots of (5.2) are $-3$, $-3-c$, and
$-3+c/2\pm i\sqrt3c/2$, where $c=2^{1/3}<2$. Thus the full circuit is Hurwitz and the controlled realization is minimal. The inhibitory principal block has eigenvalues $-3,-3,-6$.

For later explicit calculations,


$$
U=\begin{pmatrix}-1&-2\\-1&-1\end{pmatrix},
 \quad W=\begin{pmatrix}-4&-1\\-1&-4\end{pmatrix},
 \quad v=\binom1{-1},
 \quad Uv=e_1,\quad Wv=-3v.                      \tag{5.4}
$$


The hidden difference direction $v$ is orthogonal to the row through which hidden activity reaches the actuated visible inhibitory population, while it affects the visible excitatory population.

### 5.2 A convenient explicit deformation

For transparent rational witnesses, use the following equivalent version of the covariance construction:


$$
S_t=\begin{pmatrix}I_2&0\\tve_1^T&I_2\end{pmatrix},
 \quad \widetilde A_t=S_tA_0S_t^{-1},
 \quad Q_t=\begin{pmatrix}0&0\\0&t vv^T\end{pmatrix}. \tag{5.5}
$$


The visible block of $\widetilde A_t$ is $P-t e_1e_1^T$. Block multiplication yields


$$
S_tS_t^T-\widetilde A_tQ_t-Q_t\widetilde A_t^T
 =\operatorname{diag}(I_2,R_t),
 \qquad R_t=I_2+(6t-t^2)vv^T.                    \tag{5.6}
$$


For this family, the pulled-back parameter in Theorem 3.1 is $H=t vv^T$. Its hidden-block embedding is $Q_t$; the initial shear leaves that embedding unchanged, while the final hidden normalization changes it to $\widehat Q_t$ below.

The eigenvalues of $R_t$ are $1$ and


$$
r(t)=1+12t-2t^2.
$$


For $r(t)>0$, define


$$
L_t=I_2+\bigl(r(t)^{-1/2}-1\bigr)\frac{vv^T}{2},
 \quad M_t=\operatorname{diag}(I_2,L_t),
 \quad T_t=M_tS_t,\quad A_t=T_tA_0T_t^{-1}.       \tag{5.7}
$$


Then $L_tR_tL_t^T=I_2$, $CT_t=C$, $T_tb=b$, and


$$
I_4=T_tT_t^T-A_t\widehat Q_t-\widehat Q_tA_t^T,
 \qquad \widehat Q_t=M_tQ_tM_t^T,\qquad
 \widehat Q_tC^T=0.                              \tag{5.8}
$$


If $\Sigma_0$ is the stationary covariance of $A_0$, the matrix


$$
\Sigma_t=T_t\Sigma_0T_t^T+\widehat Q_t            \tag{5.9}
$$


satisfies $A_t\Sigma_t+\Sigma_tA_t^T=-I_4$. Since $A_t$ is Hurwitz, it is the genuine positive-definite stationary covariance. Equations (5.8)–(5.9) establish equality of the entire covariance functions; similarity with preserved $b,C$ establishes equality of the response kernels. The hidden normalization changes neither visible drift nor the intervention channel. In particular,


$$
(A_t)_{11}=-t.                                  \tag{5.10}
$$


### 5.3 Exact witnesses and checks

Take


$$
t_N=\frac2{27},\quad \sqrt{r(t_N)}=\frac{37}{27},
 \qquad
 t_S=-\frac2{51},\quad \sqrt{r(t_S)}=\frac{37}{51}. \tag{5.11}
$$


The strictly non-ISN drift is


$$
A_N=
 \begin{pmatrix}
 -2/27&-2&-22/27&-59/27\\
 2&-4&-1&-1\\
 1292/999&-41/37&-4040/999&-1117/999\\
 1705/999&-33/37&-955/999&-3878/999
 \end{pmatrix}.                                 \tag{5.12}
$$


The ISN drift is


$$
A_S=
 \begin{pmatrix}
 2/51&-2&-58/51&-95/51\\
 2&-4&-1&-1\\
 1220/1887&-33/37&-7432/1887&-1697/1887\\
 4441/1887&-41/37&-2003/1887&-7738/1887
 \end{pmatrix}.                                 \tag{5.13}
$$


Every synaptic edge of $A_j+I_4$ has the strict sign required by its presynaptic population. Both full characteristic polynomials are (5.2), while the inhibitory principal characteristic polynomials are


$$
\chi_{I,N}(s)=(s+3)(s+6)(s+79/27),
 \quad
 \chi_{I,S}(s)=(s+3)(s+6)(s+155/51).              \tag{5.14}
$$


Thus both inhibitory-only systems are stable. The controllability determinants are $-81/37$ and $-153/37$. Observability is preserved by the similarities fixing $C$.

**Theorem 5.1 (fully connected opposite-label equivalence).** The two models (5.12)–(5.13), with common $b=e_2$, $C=[I_2\ 0]$, and known unit diffusion, are dense Dale-compatible minimal realizations. Their full circuits and inhibitory-only blocks are Hurwitz. Their excitatory-only growth rates are $-2/27$ and $2/51$, respectively. They have the same complete visible stationary process law and the same visible response to every deterministic input through $e_2$.

**Proof.** The rational checks establish signs, stability, minimality and the opposite growth signs. Equations (5.5)–(5.9) give equality of $K,\Gamma$ between each witness and $A_0$. Gaussianity gives equality of all stationary visible finite-dimensional distributions, and continuity gives equality of path laws. Under a prescribed input, (2.5) gives the same deterministic shift of that common law. ∎

No hidden component in these models is disconnected, uncontrollable or unobservable. Their noise covariances are exactly equal, not merely both diagonal. The ambiguity survives complete dynamical responses, not just a shared DC susceptibility.

The common transfer vector is


$$
C(sI-A_j)^{-1}e_2
 =
 \binom{(-2s-7)/F(s)}
 {(s^3+8s^2+20s+16)/((s+3)F(s))},
 \quad F(s)=(s+3)^3+2.                           \tag{5.15}
$$


The denominator cancellation in the first component does not make the two-output realization nonminimal; the second component and the controllability/observability checks retain the full order.

## 6. Sharp dimension and robustness statements

### 6.1 One hidden population: identification and its boundary

**Theorem 6.1 (one dense hidden population).** For one visible excitatory population, one visible actuated inhibitory population, and one hidden population, assume the model of Section 2.1 and a nonzero hidden-to-visible-inhibitory connection $A_{23}\ne0$. Then equality of $K,\Gamma$ forces equality of the whole visible block $P$, including $a_E$.

**Proof.** Here $Z$ is a one-row matrix with nonzero entry $A_{23}/d_2$; hence it spans the hidden space. Theorem 3.1 forces $H=0$. ∎

For clarity, a direct unit-noise proof is also short. Deterministic response equivalence forces a similarity


$$
T=\begin{pmatrix}1&0&0\\0&1&0\\s&0&\lambda\end{pmatrix},
 \qquad \lambda\ne0.
$$


The covariance difference in primed coordinates has the form
$Q=q e_3e_3^T$. The identity
$I=TT^T-A'Q-QA'^T$ has $(2,3)$ entry
$0=-qA_{23}/\lambda$, so $q=0$; its $(1,3)$ entry then gives $s=0$. The visible drift is unchanged.

The nonzero-edge hypothesis matters. Consider the nondense three-state base


$$
A_*=
 \begin{pmatrix}0&-2&-1\\2&-3&0\\1&-1&-3\end{pmatrix}.
                                                               \tag{6.1}
$$


Its characteristic polynomial is $s^3+6s^2+14s+13$, which is Hurwitz because all coefficients are positive and $6\cdot14>13$. Its controllability determinant is $1$, and stacking $C,CA_*$ gives observability. The inhibitory block is stable. The hidden-to-visible-inhibitory edge is exactly zero.

Set $S_t=I_3-t e_3e_1^T$, $Q_t=t e_3e_3^T$,
$r(t)=1+6t-t^2$, and
$M_t=\operatorname{diag}(1,1,r(t)^{-1/2})$.
The calculation (5.6) holds with one hidden coordinate. Therefore
$A_t=M_tS_tA_*S_t^{-1}M_t^{-1}$ has unchanged unit-noise data and excitatory growth $-t$. For small positive and negative $t$, all other strict signs, inhibitory stability and minimality persist. The missing edge remains missing. Thus one hidden population can suffice if density is dropped.

With no hidden population and deterministic minimality, all states are visible and the response-preserving similarity is the identity. In the dense two-population case, $A_{12}<0$ already makes $[e_2,Ae_2]$ invertible.

**Corollary 6.2 (least hidden count for the dense class).** Two is the smallest number of hidden inhibitory populations for which two models in the specified dense minimal class can have identical complete joint data but opposite strict ISN labels.

**Proof.** Zero and one are excluded above. Theorem 5.1 realizes two. ∎

### 6.2 An open set of sign ambiguity

**Theorem 6.3 (nonempty open set).** A nonempty open set of dense Dale-compatible four-population circuits has the following property: each circuit's exact observation equivalence class contains both an ISN and a non-ISN model, with the same known unit noise, the same $b,C$, stable inhibitory blocks, and minimal controlled realizations. Positive active baselines and positive external drives can be retained.

**Proof.** For $A=\left[\begin{smallmatrix}P&U\\V&W\end{smallmatrix}\right]$ near $A_0$, the matrix $U$ remains invertible. Put $v=U^{-1}e_1$, define $S_t,Q_t$ as in (5.5), and calculate


$$
R_t=I_2-t(Wvv^T+vv^TW^T)-t^2vv^T.              \tag{6.2}
$$


At $t=0$, $R_t=I_2$. For small $|t|$ it is positive definite; use its continuous positive inverse square root for the hidden normalization. The resulting model has the same data and noise and visible excitatory growth $P_{11}-t$.

At $A_0,t=0$, the strict Dale inequalities, full and inhibitory stability, controllability and observability hold with nonzero margins. By continuity, there exist a common neighborhood of $A_0$ and a $\delta>0$ in which all these requirements, and $R_t>0$, hold for $|t|<2\delta$. Shrink the neighborhood until $|P_{11}|<\delta/2$. The choices $t=P_{11}+\delta$ and $t=P_{11}-\delta$ give growth $-\delta$ and $+\delta$ and remain inside that common interval.

At the base matrix, the baseline $\mathbf1$ has external drive
$-A_0\mathbf1=(5,4,5,4)^T>0$. For nearby base matrices, the same baseline and its drive remain positive. Apply the response-preserving similarity to both baseline and drive. They stay positive for sufficiently small deformation, while the visible baseline remains unchanged because $CS=C$. ∎

This proves more than isolated algebraic equality, but less than an assertion that every nonidentifiable circuit permits a sign change. The distinction is essential.

## 7. Adaptive experiments and decision-theoretic consequences

**Theorem 7.1 (well-posed visible feedback does not separate equivalent models).** Suppose two models have the same $K,\Gamma$. Start each from its unforced stationary state. Let a common causal policy select $u$ from the visible history and from internal randomization independent of the unforced process. Assume the feedback Volterra equation


$$
y(t)=\eta(t)+\int_0^tK(t-s)\,
       \pi_s(y|_{[0,s]},\xi)\,ds                 \tag{7.1}
$$


has a unique measurable causal solution for the allowed $\eta,\xi$. Then the joint input-output experiment has the same law in both models.

**Proof.** The process $\eta$ has the same law in the two models, and the policy seed $\xi$ has the same independent law. Couple these two quantities identically. Equation (7.1) has the same kernel and policy in both cases. Uniqueness gives identical $y,u$ for the coupled inputs; hence their laws agree. ∎

A concrete covered class is a finite sequence of bounded, piecewise-constant stimulus choices made at predetermined decision times from the previously observed path. The solution is obtained successively over the intervals. Causal Lipschitz feedbacks with a unique measurable Volterra solution are also covered. We do not assert this result for ill-posed policies, hidden-state measurements, interventions on hidden populations, changes to the underlying circuit matrix $A$ or intrinsic covariance $D$, or additional physiological channels. A feedback input such as $u=\pi(Y)$ through the prescribed $Bu$ channel is allowed; its effective closed-loop drift is not an excluded change of the underlying model.

Repeated trials, each initialized by a fresh independent draw from the corresponding unforced stationary state and driven by fresh independent noise, remain indistinguishable under adaptive selection of later input waveforms by successive conditioning. Segments of one continuous experiment are already covered by the common-process coupling in Theorem 7.1. Merely stationary trial marginals with arbitrary additional hidden cross-trial coupling are not covered. Data-dependent visible stopping and reporting rules cannot separate equal full experiment laws. Increasing temporal resolution or using more sophisticated analysis also cannot separate exactly equal laws.

**Corollary 7.2 (sharp two-point risks).** For the pair in Theorem 5.1, any possibly randomized classifier of the strict ISN label based on the permitted experiments has worst-case error at least $1/2$. For an estimator of $a_E$, the worst-case expected absolute and squared errors are at least


$$
\frac{26}{459},\qquad
 \left(\frac{26}{459}\right)^2,                 \tag{7.2}
$$


respectively. For this two-point experiment, random guessing attains the classification bound and the constant midpoint attains both estimation bounds.

**Proof.** Under the common data law, the two opposite-label error probabilities sum to one. For any estimated value $z$, the sum of distances to $a_N=-2/27$ and $a_S=2/51$ is at least their gap $52/459$. For squared loss, their average is at least one quarter of the squared gap, by completing the square around their midpoint. Taking expectations gives the bounds. The stated constant rules attain them. ∎

These are direct consequences of exact experiment equivalence, not new statistical inequalities.

## 8. Active rate realizations and experiments that add information

### 8.1 Positive baselines do not make an OU process globally nonnegative

The two rational examples admit


$$
r_N^*=(1,1,39/37,35/37)^T,\quad
 h_N=(5,4,190/37,143/37)^T,                      \tag{8.1}
$$


$$
r_S^*=(1,1,35/37,39/37)^T,\quad
 h_S=(5,4,182/37,151/37)^T,                      \tag{8.2}
$$


with $h_j=-A_jr_j^*$. All entries are positive, and the visible baselines coincide.

Let $J_j=A_j+I_4$. The deterministic threshold-linear model


$$
\dot r=-r+[J_jr+h_j+e_2u]_+                    \tag{8.3}
$$


has the active equilibrium $r_j^*$ and Jacobian $A_j$. The rectifier arguments at equilibrium equal $r_j^*>0$. Since the stable linear response kernel has finite norm integral, sufficiently small bounded inputs keep the arguments inside the active region: bound the deviation by the convolution norm and choose the input amplitude so that the perturbation of every rectifier argument is smaller than the minimum baseline margin. In that region the deterministic equations are exactly linear. This gives an active rate-model realization of the local deterministic response statement.

The stochastic theorem concerns signed OU fluctuations. Nondegenerate Gaussian fluctuations have unbounded support and cannot stay globally nonnegative around a finite baseline. We do not claim exact path-law equivalence for stochastic rectified rate models at arbitrary amplitude, for spiking point processes, or for nonlinear changes of working point.

A common diffusion covariance $\sigma^2I$, for any $\sigma>0$, preserves all equalities because stationary covariances scale by $\sigma^2$. A small common noise level can improve the local approximation; it does not convert it into an exact globally nonnegative stochastic model.

### 8.2 A direct excitatory actuator

If a separately calibrated input can be applied directly to the excitatory coordinate, then


$$
H_{EE}(t)=e_1^Te^{At}e_1,\qquad
 H_{EE}'(0)=A_{11}.                              \tag{8.4}
$$


Equivalently, adding $e_1$ to $B_o$ places $u_1$ in the span in Theorem 4.1. Thus this extra spatial input direction identifies $a_E$ in the idealized model. Merely changing the time waveform in an existing inhibitory channel does not do so.

Equation (8.4) is an elementary response identity, not a new practical estimator. Unknown actuator filtering, gain calibration, finite bandwidth and measurement noise must be incorporated before differentiating experimental data at zero.

### 8.3 Measuring the complete recurrent inhibitory current

A different repair measures the entire recurrent inhibitory input into the excitatory population, not just one inhibitory population's rate. For deterministic mean responses in the one-excitatory-population model with no direct excitatory input, let


$$
I_{\rm inh}(t)=\sum_{j\ge2}A_{1j}x_j(t).
$$


Then


$$
\dot x_E(t)=a_Ex_E(t)+I_{\rm inh}(t).            \tag{8.5}
$$


For an impulse response,


$$
K_E'(t)=a_EK_E(t)+K_{\rm inh}(t).               \tag{8.6}
$$


If $K_E(t)\ne0$ at any measured time, this identity determines $a_E$. In the dense single-actuator examples, $K_E'(0)=A_{12}\ne0$, so $K_E$ is not identically zero.

The scientific distinction between net inhibitory input and subclass activity is already emphasized in [1,2]. We do not claim this additional measurement strategy as a new general principle. In particular, the present activity-only equivalence does not negate evidence based on complete synaptic-current measurements. The stochastic trajectory derivative is not used in (8.5)–(8.6); these are deterministic response equations.

## 9. Interpretation and remaining mathematical scope

The theorems distinguish three questions. First, the exact observation equivalence class can be parameterized while retaining the stipulated input and noise maps. Second, within that class, a particular self-coupling may or may not vary. Third, an ISN conclusion fails only when admissible variation reaches the opposite sign. The general span criterion settles the second question; the explicit pair and open-set argument settle the third for a concrete dense model family.

The equality of all available Gaussian process laws is stronger than failure of a chosen fitting algorithm. It implies that additional computation or more trials of that same experiment cannot identify the label in the exhibited pair. The diagnosis changes when new intervention directions or new physiological measurements are admitted. Those are changes in information, not merely improvements to the same estimator.

The model remains deliberately bounded. It assumes exact continuous-time response and covariance data, known finite order, independent white Gaussian intrinsic noise with fixed diagonal covariance, calibrated visible actuation, deterministic minimality, and a single excitatory population for the ISN interpretation. It does not provide an optimal finite-resolution estimator in identifiable cases, a classification for colored or state-dependent noise, a theorem for arbitrary nonlinear neural networks, or a treatment of several hidden excitatory modes.

The complete-equivalence mechanism and the joint-data perspective come from established identification theory [6,7]. The claims developed for this application concern the explicit constrained self-coupling criterion, the intervention/hidden-population count relation, and the smallest fully dense realizable opposite-label example. These distinctions should be maintained in subsequent use of the results.

## 10. Complete global biological sign certificate

### 10.1. Exact scope

There is one visible excitatory population, one visible inhibitory
population, and two hidden inhibitory populations. The visible inhibitory
population alone is actuated. The full drift is stable and its controlled
realization is controllable and observable. The known intrinsic noise
covariance is fixed, positive and diagonal.

Known positive diagonal scaling reduces the noise to `I₄` without changing
the diagonal drift entries, the signs of any synaptic coefficient of
`A+I`, stability, or positivity of baselines and drives. Rescale the known
input gain and visible measurements accordingly. It therefore suffices to
write the derivation with `D=I₄`, `B=e₂`, and `C=[I₂ 0]`.

Partition `A=[P U; V W]`, with all blocks two by two, and let `a=P₁₁`.
Assume the given reference is itself strictly Dale compatible, with a
Hurwitz inhibitory principal block. Original exact data `K,Γ` are retained
throughout, as are state dimension, fixed input map, and fixed noise.

If `det U=0`, strict density makes the inhibitory row of `U` nonzero and
the excitatory row proportional to it. Original Theorem 4.1 then identifies
`a` exactly in the entire linear equivalence class. Hence biological
restriction cannot create an ambiguity in its value or sign. This handles
the rank-deficient dense case completely.

For the remaining case assume `det U≠0`, and define


$$
v=U^{-1}e_1,\quad w=Wv,\quad
\mu=v^Tw,\quad \nu=v^Tv>0,\quad
\gamma=\det[v,w]^2\ge0,\quad c_0=\nu+\gamma>0.
\tag{10.1}
$$


### 10.2. Exact one-dimensional covariance coordinate

The input constraint is `HUᵀe₂=0`. Since `H` is symmetric and `Uᵀe₂` is
nonzero, its range lies in the one-dimensional orthogonal complement,
which is spanned by `v` because `Uv=e₁`. Consequently all and only such
`H` have the form `H=t vvᵀ`, for a real scalar `t`.

The residual noise is


$$
R(t)=I_2-t(wv^T+vw^T)-t^2vv^T,
\tag{10.2}
$$


and a direct two-by-two determinant identity gives


$$
d(t):=\det R(t)=1-2\mu t-c_0t^2.
\tag{10.3}
$$


For completeness, the coefficient of `t²` in the determinant of
`−t(wvᵀ+vwᵀ)−t²vvᵀ` is `−det[v,w]²`; cubic and quartic terms vanish
because every quadratic-in-`t` column is a multiple of `v`. Its trace
contributes `−2μt−νt²`, yielding (10.3).

Let


$$
t_\pm=\frac{-\mu\pm\sqrt{\mu^2+c_0}}{c_0}.
\tag{10.4}
$$


Then


$$
R(t)>0\quad\Longleftrightarrow\quad t_-< t< t_+.
\tag{10.5}
$$


Necessity follows from the determinant. Conversely, the determinant is
positive exactly between its two roots, an interval containing zero.
At zero `R=I`. A continuous symmetric eigenvalue cannot change sign on
that connected interval without making the determinant zero. Both
eigenvalues therefore remain positive everywhere in it.

Every compatible model is obtained, without any missed choice, from


$$
T=O R(t)^{-1/2},\quad O\in O(2),\qquad
S=\begin{pmatrix}I_2&0\\Ttve_1^T&T\end{pmatrix},
\quad A'=SAS^{-1}.
\tag{10.6}
$$


The visible block is


$$
P_t=P-t e_1e_1^T,
\qquad a'_E=a-t.
\tag{10.7}
$$


All full-system stability, fixed-noise compatibility, complete observation
equivalence, and deterministic minimality obligations are supplied by
the Theorem 3.1. This parameterization adds no
extra local approximation.

### 10.3. Inhibitory stability is independent of the hidden orientation

Write


$$
D_I=\begin{pmatrix}P_{22}&e_2^TU\\Ve_2&W\end{pmatrix},
\quad z=\binom0v,
\quad b_I^T=(P_{12},e_1^TU).
$$


The inhibitory principal block of `A'` is similar to


$$
D_I(t)=D_I+t z b_I^T
\tag{10.8}
$$


through the change of hidden coordinates `diag(1,T)`. The shear in (10.6)
acts only on the excitatory column; its effect on the inhibitory
principal block is the displayed rank-one update. In particular, its
spectrum and stability do not depend on `O`.

The determinant lemma as a polynomial identity gives


$$
\det(\lambda I-D_I(t))
=\det(\lambda I-D_I)-t\,b_I^T
\operatorname{adj}(\lambda I-D_I)z
=\lambda^3+c_1(t)\lambda^2+c_2(t)\lambda+c_3(t),
\tag{10.9}
$$


where all three coefficients are affine functions of `t`. Its Hurwitz
conditions are exactly


$$
c_1(t)>0,\quad c_2(t)>0,\quad c_3(t)>0,
\quad c_1(t)c_2(t)>c_3(t).
\tag{10.10}
$$


Thus every restriction in (10.10) is a univariate polynomial inequality of
degree at most two. This is the standard cubic Hurwitz test, not a
numerical eigenvalue heuristic.

### 10.4. Complete Dale feasibility with all hidden orthogonal factors

Define


$$
F_0(t)=V+tve_1^TP-twe_1^T-t^2ve_1^T,
\qquad M_0(t)=W+tve_1^TU,
\tag{10.11}
$$


and


$$
E(t)=UR^{1/2},\quad F(t)=R^{-1/2}F_0(t),
\quad M(t)=R^{-1/2}M_0(t)R^{1/2}.
\tag{10.12}
$$


The transformed blocks are exactly


$$
U'=EO^T,\qquad V'=OF,\qquad W'=OMO^T.
\tag{10.13}
$$


Since the given visible block already has strict signs, its only variable
Dale restriction is


$$
t< a+1.
\tag{10.14}
$$


The remaining twelve restrictions, without any hidden structural
assumptions, are


$$
(EO^T)_{ij}<0\quad(1\le i,j\le2),
\tag{10.15a}
$$


$$
(OF)_{i1}>0,\quad (OF)_{i2}<0\quad(i=1,2),
\tag{10.15b}
$$


$$
(OMO^T)_{12}<0,\quad(OMO^T)_{21}<0,
\tag{10.15c}
$$


$$
(OMO^T)_{11}+1<0,\quad(OMO^T)_{22}+1<0.
\tag{10.15d}
$$


**Theorem C (complete biological sign certificate).** In the nonsingular
`U` case, let `B(A)` be the real set of `t` that satisfy (10.5), (10.10), (10.14)
and, for at least one `O∈O(2)`, all of (10.15). Then the entire set of
biologically admissible excitatory growth rates compatible with the
specified data is exactly


$$
\{a-t:t\in B(A)\}.
\tag{10.16}
$$


There is an opposite-sign ambiguity precisely when `B(A)` intersects both
`(−∞,a)` and `(a,∞)`. The boundary growth zero is attainable precisely when
`a∈B(A)`. If the boundary is attainable, strictness and continuity imply
that both strict signs are attainable as well.

**Proof.** Any compatible biological model has (10.6) by complete-class
necessity, and therefore must satisfy (10.5), (10.10), (10.14) and (10.15). Conversely,
these conditions construct an actual equivalent stable minimal model by
(10.6); (10.10) gives inhibitory stability and (10.14)–(10.15) give all strict Dale
signs. A positive active baseline and positive drive exist automatically:
fix any positive visible baseline, set both hidden baseline coordinates
equal to a sufficiently large positive number, and use strict negativity
of all entries in each hidden column to obtain `−Ar>0`. Thus no unlisted
existential baseline restriction remains in this contract. The growth is
(10.7), which proves (10.16) and the sign assertions. ∎

The theorem is an exact test, not just a sufficient deformation family.
Its matrix inequalities still need to be decided. The next section gives
a fixed-dimensional, finite algebraic decision procedure for each `t`,
and a semialgebraic global formulation.

### 10.5. At most 66 angle sample cells for a fixed algebraic t

Use both components of the orthogonal group:


$$
O_+(x)=\frac1{1+x^2}
\begin{pmatrix}1-x^2&-2x\\2x&1-x^2\end{pmatrix},
\quad O_-(x)=O_+(x)\operatorname{diag}(1,-1),
\qquad x\in\mathbb R.
\tag{10.17}
$$


Each covers its component except a single point. Because all inequalities
are strict, feasibility at that omitted point implies feasibility at
nearby covered points. Thus testing (10.17) is sufficient and necessary for
existence of an eligible orientation, with no missed isolated solution.

For a fixed algebraic `A,t` obeying (10.5), all coefficients in (10.12) are real
algebraic. Inserting (10.17) into (10.15a) and (10.15b), and clearing the positive
denominator `1+x²`, gives eight strict polynomial inequalities of degree
at most two. Clearing `(1+x²)²` in (10.15c) and (10.15d) gives four of degree
at most four. Replace each sign by the form `polynomial>0`.

For either sign component, isolate all real roots of these twelve
polynomials. If any polynomial is identically zero, the component has no
solution because its associated inequality is strict. Otherwise the
total number of distinct roots is at most


$$
8\cdot2+4\cdot4=32.
$$


Between consecutive roots, and on the two unbounded outside intervals,
every polynomial has constant sign. One exact sample from each such cell
decides feasibility. No root point can be feasible because at least one
required polynomial vanishes there. Thus at most 33 sample cells per
orientation component, 66 across the two components, suffice after the
root isolations. This count is for angle-sign evaluation at fixed `t`;
it does not include the algebraic cost of root isolation, nor assert a
runtime bound for global elimination over `t`.

The procedure applies to rational/algebraic exact inputs. Floating point
coefficients without error control do not certify the signs.

### 10.6. Polynomial global formulation and endpoint structure

There is no need to retain a matrix square root in the global formula.
Let


$$
s>0,\quad s^2=d(t),\quad K=R(t)+sI_2,
\quad L=\det K>0,
\quad z_0=\sqrt{\operatorname{tr}R+2s}>0.
$$


For any positive definite two-by-two matrix,


$$
R^{1/2}=K/z_0,\qquad R^{-1/2}=z_0K^{-1}.
\tag{10.18}
$$


Define polynomial matrices


$$
\mathcal E=UK,\quad
\mathcal F=\operatorname{adj}(K)F_0,\quad
\mathcal M=\operatorname{adj}(K)M_0K.
$$


Write `O_ε=N_ε/(1+x²)`. Exactly the same twelve restrictions are


$$
-(\mathcal E N_\epsilon^T)_{ij}>0,
\tag{10.19a}
$$


$$
(N_\epsilon\mathcal F)_{i1}>0,\quad
-(N_\epsilon\mathcal F)_{i2}>0,
\tag{10.19b}
$$


$$
-(N_\epsilon\mathcal M N_\epsilon^T)_{ij}>0\quad(i\ne j),
\tag{10.19c}
$$


$$
-(N_\epsilon\mathcal M N_\epsilon^T)_{ii}
-L(1+x^2)^2>0\quad(i=1,2).
\tag{10.19d}
$$


Every denominator removed here is positive: `z₀`, `L` and powers of
`1+x²`. Consequently the formula consisting of (10.5), (10.10), (10.14),
`s>0,s²=d(t)`, and either branch of (10.19) is a polynomial existential
formula equivalent to the global biological problem.

For algebraic reference data, real quantifier elimination therefore
computes `B(A)` exactly as a semialgebraic set. It is open: for every
feasible `t` and orientation, continuity of `R(t)^{-1/2}` and all strict
inequalities preserves feasibility in a neighboring `t` interval.
It is bounded by (10.5). It is thus a finite union of bounded open intervals
with algebraic endpoints. The theorem does not assert connectedness;
forcing a single interval without proof could omit biological components.
The growth-rate set has the same finite-union structure. Any exact
elimination result should be accompanied by its sign cells or certificates,
not merely the optimizer output of an unconstrained LMI.

### 10.7. Optional observed mean and drive constraints

If a positive visible equilibrium `r_o` and visible drive `h_o` are also
prescribed, define the unique reference hidden equilibrium and its drive by


$$
r_h^0=U^{-1}(-h_o-Pr_o),\qquad
h_h^0=-Vr_o-Wr_h^0.
$$


Their reference values need not be positive; feasibility is decided after
the allowable hidden change. The full similarity and `Uv=e₁` show that
the only possible transformed hidden equilibrium and associated drive are


$$
r'_h=O R^{-1/2}(r_h^0+t v(r_o)_1),
\qquad
h'_h=O R^{-1/2}(h_h^0+t v(h_o)_1).
\tag{10.20}
$$


Necessity follows from the invertibility of `U'=UT^{-1}` in the visible
equilibrium equation; sufficiency follows by transforming both the
reference equilibrium and drive. Add positivity of all four entries in
(10.20) to (10.15). Each adds a polynomial inequality of degree at most two in
the angle variable after clearing positive denominators. At fixed
algebraic `t`, this gives at most 40 boundary roots per orthogonal
component, hence at most 82 sample cells in total. The same polynomial
global elimination and finite-open-interval structure remain valid.

Theorem B in `Section 11` is a worked exact endpoint
classification under this stronger observation contract. It illustrates
an active biological endpoint beyond the unconstrained noise interval.

### 10.8. What is and is not concluded

The original local span criterion alone did not determine global ISN
labels. The present certificate decides the full global label range in
the specified smallest ambiguous dense architecture, provided an exact
compatible realization is supplied. It explicitly separates invariant
inhibitory stability from orientation-dependent biological signs and
allows both components of the hidden orthogonal group.

This is not a stable inverse theorem for noisy observations, an algorithm
for recovering a compatible realization from finite data, a classification
at arbitrary hidden dimension, or a new theorem about nonlinear/spiking
circuits. Positive workpoint existence and fixed observed mean/drive are
different contracts. The finite elimination machinery is classical and is not asserted to originate here.

## 11. Exact reference intervals and active biological endpoints

### 11.1. Contract and notation

Use precisely the reference matrix and observations of Section 5:


$$
A_0=\begin{pmatrix}
0&-2&-1&-2\\
2&-4&-1&-1\\
1&-1&-4&-1\\
2&-1&-1&-4
\end{pmatrix},\qquad D=I_4,\quad B=e_2,\quad C=[I_2\ 0].
$$


All models are real, order four, deterministically minimal, stable, and have
the same complete response and visible stationary covariance as this matrix.
The biological restrictions are strict Dale signs on `A+I`, a Hurwitz
inhibitory principal submatrix, and existence of a positive active baseline
with a positive external drive. The latter existence condition is different
from prescribing and holding fixed the visible mean *and* the visible drive.
We treat that stronger contract separately in §11.5.

Write


$$
v=(1,-1)^T,\quad r(t)=1+12t-2t^2,\quad \rho=\sqrt{r(t)},
\quad k(t)=-1+6t-2t^2,
$$


and let `Q` have columns `(1,1)/sqrt(2)` and `(1,-1)/sqrt(2)`.
Every admissible hidden covariance correction is `H=t vvᵀ`, by the original
complete-class theorem and the one-dimensional kernel of `Uᵀe₂`.
Its residual noise has eigenvalues `1,r(t)`. Therefore the *entire* class is
parameterized by


$$
t\in(t_-,t_+),\qquad t_\pm=3\pm\frac{\sqrt{38}}2,
\qquad T=O\begin{pmatrix}1&0\\0&\rho^{-1}\end{pmatrix}Q^T,
\quad O\in O(2).
\tag{11.1}
$$


The full similarity is


$$
S=\begin{pmatrix}I_2&0\\Ttv e_1^T&T\end{pmatrix}.
$$


The visible excitatory growth rate is always `a_E=-t`, independently of `O`.
All these realizations retain full stability and deterministic minimality
because they are similarities preserving `B,C`.

### 11.2. All allowed hidden orientations, including both components

The visible inhibitory row of `UT⁻¹` is `−sqrt(2)` times the first column of
`O`, transposed. Strict inhibitory-to-inhibitory signs consequently require
both components of that column to be positive. After possibly permuting the
two hidden populations, every eligible orthogonal matrix has the unique form


$$
O=\begin{pmatrix}c&s\\s&-c\end{pmatrix},
\qquad c>0,\quad s>0,\quad c^2+s^2=1.
\tag{11.2}
$$


Indeed, an orthogonal matrix with positive first column has one of the two
orientations; swapping its rows changes the orientation, and still leaves
its first column positive. Such a swap is an allowed hidden-state
permutation because both hidden populations are inhibitory and their known
noise variances are equal. All the biological inequalities, including
inhibitory stability and positivity, are invariant under that permutation.
Thus (11.2) loses no feasible model. Put `x=s/c>0`.

Block multiplication gives


$$
P_t=\begin{pmatrix}-t&-2\\2&-4\end{pmatrix},
\quad U_t=\frac1{\sqrt2}
\begin{pmatrix}-3c+\rho s&-3s-\rho c\\-2c&-2s\end{pmatrix},
\tag{11.3}
$$



$$
V_t=\frac1{\sqrt2}
\begin{pmatrix}
3c+(k/\rho)s&-2c-(4t/\rho)s\\
3s-(k/\rho)c&-2s+(4t/\rho)c
\end{pmatrix},
\tag{11.4}
$$



$$
W_t=O\begin{pmatrix}-5&0\\-3t/\rho&t-3\end{pmatrix}O^T.
\tag{11.5}
$$


Define `β=3t/ρ`. In addition to `x>0` and the already fixed visible signs,
the complete strict Dale conditions reduce to the following scalar list:

| Source | Exact inequalities |
|---|---|
| Excitatory self-synapse | `t<1` |
| Hidden-to-visible excitatory row | `ρx<3` |
| Hidden responses to excitation | `3+(k/ρ)x>0`, `3x−k/ρ>0` |
| Visible inhibitory-to-hidden column | `1+(2t/ρ)x>0`, `x−2t/ρ>0` |
| Hidden off-diagonal synapses | `(t+2)+βx>0`, `(t+2)x−β>0` |
| Hidden diagonal synapses | `(2−t)x²+βx+4>0`, `4x²−βx+(2−t)>0` |

There are no omitted sign constraints. The second hidden-to-excitatory
coefficient in (11.3) is automatically negative, and the two hidden-to-visible
inhibitory coefficients are negative because `c,s>0`.

The inhibitory principal block has characteristic polynomial


$$
(z+3)(z+6)(z+3-t).
\tag{11.6}
$$


This polynomial is independent of `O`. Thus its stability restriction is
exactly `t<3`, which is implied by `t<1`.

### 11.3. Exact global biological range

**Theorem A.** Under the contract in §11.1, the entire set of compatible strict
biological excitatory growth rates is


$$
\boxed{\quad -1< a_E<\frac{\sqrt{38}}2-3.\quad}
\tag{11.7}
$$


Equivalently, the set of biological `t` values is exactly `(t_-,1)`.
Both signs occur, with zero as an interior boundary between labels. Neither
endpoint is included.

**Necessity.** Complete-class necessity gives `r(t)>0`, hence
`t_-< t< t_+`. Strict positivity of the excitatory self-synapse gives
`(A+I)₁₁=1−t>0`. Since `t_+>1`, this leaves `t_-< t<1`.

**Sufficiency for `t_-< t≤0`.** One has `−1/10< t_-<0`, `0< r≤1`, and
`k<0`. Choose


$$
x=\rho/3,\qquad c=(1+x^2)^{-1/2},\quad s=xc.
\tag{11.8}
$$


Then `ρx=r/3≤1/3<3`. The first hidden excitatory response is positive
because `3+k/3>0`: here `k=−1+6t−2t²>−81/50>−9`. The second is
positive since `k<0`. The visible inhibitory-to-hidden inequalities are
`1+2t/3>0` and `ρ/3−2t/ρ>0`. The hidden off-diagonal inequalities are
`2+2t>0` and `(t+2)ρ/3−3t/ρ>0`. The diagonal inequalities become


$$
\frac{(2-t)r}{9}+t+4>0,
\qquad \frac{4r}{9}+2-2t>0.
$$


All are strict, including at `t=0`. Thus every stated nonpositive `t` is
biologically feasible.

**Sufficiency for `0≤t<1`.** Choose


$$
x=(1+t)/\rho.
\tag{11.9}
$$


The outgoing hidden sign is `ρx=1+t<2<3`. After multiplication by the
positive denominators, the hidden excitatory-response inequalities become


$$
3r+k(1+t)=2+41t-2t^2-2t^3>0,
\qquad 3(1+t)-k=4-3t+2t^2>0.
$$


For the first, `t²,t³≤t` imply the lower bound `2+37t>0`.
For the second, `4−3t>1`. The visible inhibitory-to-hidden signs follow
from `1+2t(1+t)/r>0` and `x−2t/ρ=(1−t)/ρ>0`. The hidden off-diagonal
conditions are positive because `β≥0` and


$$
(t+2)x-\beta=(t^2+2)/\rho>0.
$$


Multiplying the two diagonal inequalities by `r` gives


$$
6+54t-5t^2-t^3>0,
\qquad 6+28t-15t^2+2t^3>0.
$$


They are bounded below by `6+48t` and `6+13t`, respectively. This completes
all Dale checks. Equation (11.6), similarity, and preserved `B,C` complete
stability and minimality.

**Positive baseline and drive.** Fix any positive visible baseline
`r_o=(r_E,r_I)`. Every entry in both hidden columns of the full constructed
drift is strictly negative: for hidden diagonals, `A_jj<−1`. Set both
hidden baseline coordinates equal to a common `L>0`. For sufficiently large
`L`, each component of `A(r_o,L,L)^T` is negative because the coefficient
of `L` is a strictly negative row sum of those two columns. Hence the
baseline and drive `h=−Ar` are both strictly positive. The visible baseline
is the prescribed one. The active threshold-linear model
`dot r=−r+[ (A+I)r+h ]_+` realizes this stable linearization. This argument
does not claim globally nonnegative OU sample paths. ∎

The lower growth endpoint `−1` is excluded by strict excitatory
self-coupling. The upper endpoint is excluded by a singular residual noise
matrix, so no invertible same-noise hidden normalization exists. The
inhibitory-stability boundary `t=3` does not become active here.

### 11.4. Why fixing the canonical whitening loses valid circuits

The canonical symmetric whitening in the original manuscript corresponds
to `c=s=1/sqrt(2)`, i.e. `x=1`. Its first hidden-to-excitatory coefficient is
`(ρ−3)/2`. Within the noise-feasible interval, it violates the strict
inhibitory sign exactly when


$$
3-\sqrt5\le t\le 3+\sqrt5.
$$


In the necessary biological range `t<1`, this is the segment
`3−sqrt(5)≤t<1`. For example `t=9/10` has
`r=509/50>9` and therefore fails that canonical sign test. Yet (11.9)
constructs a fully biological model at exactly that value. Thus checking
only `T=R^{-1/2}`, or tracking its connected feasible component, produces
an incorrect global biological bound. The free hidden orthogonal factor is
scientifically consequential, not a disposable coordinate convention once
Dale signs are imposed on the hidden populations.

### 11.5. Stronger contract: fixed visible mean and visible external drive

Suppose additionally that both models must have visible active baseline
`r_o=(1,1)` and visible drive `h_o=(5,4)`, the values of the reference
baseline `r⁰=1₄`, `h⁰=(5,4,5,4)`. Hidden means and drives remain unobserved
but must be positive. This was not part of the complete `K,Γ` observation
contract. It is an explicitly stronger experiment.

Since `U_t` is invertible, the prescribed visible equilibrium equation
uniquely determines the hidden mean. It equals the corresponding hidden
part of `Sr⁰`:


$$
r_h=\sqrt2\binom{c+(t/\rho)s}{s-(t/\rho)c}.
\tag{11.10}
$$


The associated hidden drive is the hidden part of `Sh⁰`:


$$
h_h=\frac1{\sqrt2}
\binom{9c+((1+10t)/\rho)s}{9s-((1+10t)/\rho)c}.
\tag{11.11}
$$


The mean inequalities in (11.10) follow from the already required Dale signs
for the visible inhibitory-to-hidden column. For `t≥0`, choice (11.9) also
makes (11.11) positive because
`9(1+t)−(1+10t)=8−t>0`.

For `t_-< t<0`, `1+10t>0`. Therefore positive hidden drive imposes


$$
x>x_L(t):=\frac{1+10t}{9\rho},
$$


whereas the positive hidden excitatory response imposes


$$
x< x_U(t):=\frac{-3\rho}{k(t)}.
$$


Their compatibility is exactly


$$
f(t):=27r(t)+(1+10t)k(t)
=26+320t+4t^2-20t^3>0.
\tag{11.12}
$$


Let `α` denote the unique root of `f` in `(−163/2000,−2/25)`.
It is approximately `−0.0813664240621079`.
On `(t_-,0)` the derivative `f'=320+8t−60t²` is positive, so the
necessary condition (11.12) is exactly `t>α`.

**Theorem B.** Under this stronger fixed-visible-mean-and-drive contract,
the exact global biological growth-rate interval is


$$
\boxed{\quad -1< a_E< -\alpha.\quad}
\tag{11.13}
$$


**Proof of sufficiency in the only new range `α< t<0`.** Begin at
`x=x_L(t)`. The second hidden drive is zero there, but every other
required inequality is strict. Increasing `x` sufficiently little then
makes both drives positive while preserving all the others. Here are exact
checks of that strictness; they avoid assuming that an arbitrary small
angle works.

The first hidden excitatory response is positive by `f(t)>0`, while the
second is positive because `k<0`. The outgoing inhibitory sign is
`ρx_L=(1+10t)/9<1/9<3`. The nonautomatic visible inhibitory-to-hidden
inequality is equivalent to


$$
g(t)=9+110t+2t^2>0.
$$


The nonautomatic hidden off-diagonal sign is equivalent to


$$
h(t)=6+76t+34t^2-6t^3>0.
$$


The nonautomatic hidden diagonal sign is equivalent to


$$
q(t)=326+3954t-198t^2-100t^3>0.
$$


All three are positive on `[−163/2000,0]`. One elementary certificate is
that their derivatives are positive there, and their values at the left
endpoint are respectively


$$
g=96569/2000000,\qquad
h=140338241/4000000000,\qquad
q=199037507/80000000.
$$


The remaining off-diagonal and diagonal inequalities are automatic for
negative `t`. The hidden mean positivity follows from the already strict
visible inhibitory column. Thus a sufficiently small positive increment
of `x_L` satisfies every restriction. Necessity is (11.12), together with
Theorem A. At `t=α`, the drive lower bound and excitatory-response upper
bound coincide, so their strict positivity cannot coexist. ∎

This refinement gives an algebraic endpoint arising from incompatible
biological positivity cones, rather than only the unconstrained residual
noise endpoint. It also shows why the mean/drive contract must be stated
before comparing compatibility intervals.

### 11.6. Scope of this contribution

The results classify the *entire* biological equivalence class of the
specified reference data, including all allowed hidden normalizations.
They are not further isolated numerical pairs, nor a claim that every
biologically constrained equivalence class has a single interval. The
general `q=1,h=2` orientation criterion is developed separately in
`Section 10`. The classification is for these exact data and is not a universal interval formula for all neural circuits.

## 12. A one-frequency supplemental-noise diagnostic

The new biological range can be connected to a bounded observation rather than
left only as an ideal model-class calculation. This is a conditional result
for the exact baseline data in Section 5. It does not supply recovery
of an arbitrary noisy baseline equivalence class.

Use every biological realization from Theorem A in
Section 11, with $a=A_{11}=-t$, including every admissible
hidden orientation. Add a known independent excitatory white-noise variance
$\delta>0$ without changing the drift, and observe only the excitatory
output-spectrum difference. Denote this difference divided by $\delta$
by $f_a(\omega)$. Then


$$
H_a(s)=e_1^T(sI-A)^{-1}e_1
=\frac{(s+6)(s+3+a)}{(s+3)^3+2}, \tag{P1}
$$



$$
f_a(\omega)=
\frac{(\omega^2+36)(\omega^2+(3+a)^2)}
{|(i\omega+3)^3+2|^2}. \tag{P2}
$$


**Proof.** The full characteristic polynomial is
$(s+3)((s+3)^3+2)$, unchanged under every allowed similarity. The inhibitory
principal characteristic polynomial is
$(s+3)(s+6)(s+3+a)$, independently of the hidden orientation. Their cofactor
ratio gives (P1), and the added independent-noise spectrum gives (P2).
This proof treats all hidden orientations, not only the explicit sufficient
families. $\square$

Define the known reference function $f_0$ by $a=0$, and

$$
R_a(\omega)=\frac{f_a(\omega)}{f_0(\omega)}
=\frac{\omega^2+(3+a)^2}{\omega^2+9}.
\tag{P3}
$$

On the entire biological range $a\in(-1,\sqrt{38}/2-3)$, one has $3+a>2$.
For every fixed $\omega\ge0$, $R_a(\omega)$ is strictly increasing in
$a$, and

$$
\operatorname{sign}(a)=\operatorname{sign}(R_a(\omega)-1),\qquad
a=-3+\sqrt{R_a(\omega)(\omega^2+9)-\omega^2}. \tag{P4}
$$

Thus a single exact scalar spectral-difference value at any prescribed
frequency identifies the growth rate throughout this known equivalence
class. No infinite-band factorization is needed for this specialized
diagnosis. It also holds for the stronger fixed-visible-mean/drive subclass,
with its narrower growth interval.

For a report $\widehat R$ and a certified absolute error
$|\widehat R-R_a(\omega)|\le\varepsilon$, the exact compatible growth set
is

$$
\{a\in(-1,\sqrt{38}/2-3):
R_a(\omega)\in[\widehat R-\varepsilon,\widehat R+\varepsilon]\}.
\tag{P5}
$$

It is obtained by intersecting the report interval with the range of the
strictly increasing function (P3) and applying (P4). This description is
necessary and sufficient: every biological $a$ in the interval has an actual
realization by Theorem A, and every such report is permitted by the error
contract. Endpoints inherited from the open biological interval remain open.
An empty intersection signals inconsistent data or a violated model/error
contract, not an inferred label.

In particular, $\widehat R-\varepsilon>1$ certifies positive growth and
$\widehat R+\varepsilon<1$ certifies negative growth. If the feasible
report interval has points both below and above one, both strict labels
remain possible. At exact equality, a zero-growth boundary may also remain;
the word "strict" must not be dropped.

For a fixed nonzero true $a$,

$$
|R_a(\omega)-1|=\frac{|6a+a^2|}{\omega^2+9}. \tag{P6}
$$

Under an equal absolute accuracy budget in the normalized ratio $R$,
lower frequency maximizes separation from the sign boundary; among
$\omega\ge0$, the maximum is at zero. This is a design statement for
the stated error normalization, not for unnormalized spectral errors or
finite-time sampling variance.

For a margin $0<\gamma<\sqrt{38}/2-3$, consider the alternatives

$$
a\le-\gamma\quad\text{versus}\quad a\ge\gamma
$$

within the biological interval. The gap between their closest exact
normalized spectra is

$$
R_{\gamma}(\omega)-R_{-\gamma}(\omega)
=\frac{12\gamma}{\omega^2+9}. \tag{P7}
$$

With the adversarial absolute error $\varepsilon$, uniform deterministic
separation is possible if and only if

$$
2\varepsilon<\frac{12\gamma}{\omega^2+9}. \tag{P8}
$$

For sufficiency, place the threshold at the midpoint
$1+\gamma^2/(\omega^2+9)$. Necessity follows because, at equality or above,
the two closed error intervals of the realizable boundary models
$a=\pm\gamma$ overlap. A common report then forces one deterministic
error, or worst-case randomized error at least $1/2$.

The exact-margin separation threshold (P8) uses the known margin and both
closed alternative sets. It is different from testing every nonzero growth
value with the fixed sign-boundary threshold $R=1$. With no positive margin,
every $\varepsilon>0$ leaves some opposite labels indistinguishable.

The original calibrated inhibitory-input response and fixed-noise
fluctuations cannot identify $a$ in this class. Formula (P4) becomes
available only because the added E-noise channel changes the permitted
experiment. If that injected noise waveform were itself recorded,
ordinary E transfer identification would already be available. The result
addresses the weaker knowledge of its variance and the output spectrum.

## 13. General noise-spectrum recovery and its finite-band limits

### N1. Experiment and normalization

Let all $m\geq1$ excitatory coordinates be observed, with an arbitrary finite
number $r\geq0$ of inhibitory coordinates, which need not be observed:


$$
A=\begin{pmatrix}E&F\\G&I\end{pmatrix},\qquad
C_E=(I_m\quad0),\qquad B_E=C_E^T .
$$


Here $I$ is the inhibitory drift block, not an identity matrix. The whole
drift $A$ and the principal block $I$ are Hurwitz. Two stationary experiments
have the identical drift and background diffusion. In the second experiment
only, an independent white Gaussian input with known positive-definite
covariance $Q$ is added through $B_E$. The realization of this additional
noise is not observed. The activity spectrum is observed; no cross-spectrum
with the injected noise is available. Use the two-sided angular-frequency
normalization


$$
S(\omega)=\int_{\mathbb R}\Gamma(t)e^{-i\omega t}\,dt .
$$


Stationary background noise, including fixed measurement noise independent of
the added input, cancels in the difference. Under the white OU background used
in the Sections 2–8, this follows immediately from the resolvent formula. More
general unchanged stationary additive backgrounds cancel by linearity provided
they are independent of the added noise and the needed spectra exist.


$$
\Delta S_E(\omega)=H(i\omega)QH(i\omega)^*,\qquad
H(s)=C_E(sI_{m+r}-A)^{-1}B_E. \tag{N1}
$$


We do not assume that noise injection leaves a biological operating point
unchanged automatically; this is an explicit experimental assumption.

### N2. Exact recovery of the entire excitatory block

**Theorem N2.** Within the class in N1, the complete matrix function
$\Delta S_E$ and $Q$ uniquely determine $H$, and therefore determine
$E$ and the sign of the excitatory spectral abscissa. Competing realizations
may have different inhibitory dimensions. No controllability, observability or
knowledge of the inhibitory order is required.

**Proof.** The resolvent is stable because $A$ is Hurwitz. The Schur formula
is a rational identity,


$$
H(s)^{-1}=sI_m-E-F(sI_r-I)^{-1}G. \tag{N2}
$$


The right side has no poles in the closed right half-plane because $I$ is
Hurwitz. Thus both $H$ and its rational inverse have no poles there; the
inverse is allowed its degree-one polynomial part. Also


$$
H(s)=s^{-1}I_m+s^{-2}E+O(s^{-3}). \tag{N3}
$$


Suppose $H_1,H_2$ are two such transfer matrices with the same difference
spectrum. Set $Z_j=H_jQ^{1/2}$ and $U=Z_2^{-1}Z_1$. Both $U$ and
$U^{-1}$ are proper real rational matrices without poles in the closed right
half-plane, and $U(\infty)=I_m$. Equality on the imaginary axis yields
$U(s)U(-s)^T=I_m$ as a rational identity: it holds at infinitely many
points without poles, so each entry of the rational difference vanishes
identically. Hence $U^{-1}(s)=U(-s)^T$. A left-half-plane pole of any
entry of $U$ would be a right-half-plane pole of an entry of $U^{-1}$,
which is impossible. There are no finite poles at all. A proper rational
matrix without finite poles is constant. Its normalization at infinity gives
$U=I_m$, hence $H_1=H_2$. The coefficient in (N3) identifies $E$.
All these statements are transfer-level identities; invisible cancelled
stable modes do not affect them. $\square$

The uniqueness step is standard minimum-phase spectral factorization, with
its normalization and model-to-factor implications supplied explicitly here.
It is not asserted to be a new spectral-factor theorem.

For $m>1$, recovering the full matrix $E$, rather than its trace, is
essential. A negative trace does not imply that every eigenvalue has negative
real part. The theorem does not replace matrix spectral factorization with a
scalar trace test.

### N3. Scalar logarithmic diagnostic and its exact failure term

Let $m=1$, write $a=E$, and put $Q=\delta>0$. Define
$f(\omega)=\Delta S_E(\omega)/\delta=|H(i\omega)|^2$.

**Theorem N3.** If both $A$ and $I$ are Hurwitz, then


$$
a=\frac1\pi\int_0^\infty \log\!\left(\omega^2f(\omega)\right)\,d\omega.
\tag{N4}
$$


More generally, if $A$ is Hurwitz and $I$ has no eigenvalue on the
imaginary axis, the same integral is


$$
\frac1\pi\int_0^\infty \log\!\left(\omega^2f(\omega)\right)\,d\omega
=a+2\sum_{\lambda\in\sigma(I)}\max(\Re\lambda,0), \tag{N5}
$$


where eigenvalues are counted with algebraic multiplicity. This is an exact
specialization of the classical logarithmic pole-zero/Bode integral.

**Proof.** Cofactor expansion gives


$$
H(s)=\frac{\det(sI_r-I)}{\det(sI_{r+1}-A)}. \tag{N6}
$$


Polynomial cancellations do not affect this identity or the trace calculation.
For a real monic polynomial, combine conjugate roots before integration. The
elementary full-line identity underlying the computation is


$$
\lim_{R\to\infty}\int_{-R}^R
\left[\log((\omega-b)^2+c^2)-\log(\omega^2)\right]\,d\omega
=2\pi|c| \quad(c\ne0). \tag{N7}
$$


To verify it, first translate $\omega$ by $b$. The difference of the two
shifted integration endpoints tends to zero: an antiderivative of
$\log(\omega^2)$ is $2\omega\log|\omega|-2\omega$, and the corresponding
endpoint difference is $O(1/R)$. At $b=0$, differentiation with respect
to $v=|c|>0$ gives
$\int_{\mathbb R}2v/(\omega^2+v^2)\,d\omega=2\pi$;
the integration constant is zero by scaling or by taking $v\downarrow0$.
Alternatively, the antiderivative gives the same identity directly.

Applied to a root $\lambda=c+ib$, (N7) contributes $2\pi|\Re\lambda|$.
The conjugate-root sums are even, so half of their full-line integral equals
their positive-half-line integral. Taking the numerator roots, the denominator
roots, and the additional zero at the origin supplied by $\omega^2$, one gets


$$
\frac1\pi\int_0^\infty\log(\omega^2f(\omega))\,d\omega
=\sum_{\lambda\in\sigma(I)}|\Re\lambda|
 -\sum_{\mu\in\sigma(A)}|\Re\mu|. \tag{N8}
$$


The sums have no net logarithmic divergence because the degrees differ by one.
The actual combined integrand is integrable: it is $2\log\omega+O(1)$
near zero, since $I$ and $A$ have no zero eigenvalue, and $O(\omega^{-2})$
at infinity because the matrices have real entries. No separate divergent
single-root integrals are subtracted without the common symmetric limit.

Since $A$ is Hurwitz, the second sum is $-\operatorname{tr}A$. The first
is $-\operatorname{tr}I+2\sum\max(\Re\lambda,0)$. Finally
$\operatorname{tr}A-\operatorname{tr}I=a$, proving (N5) and (N4).
$\square$

Even if the inhibitory block is allowed to be unstable, a strictly negative
value of the integral certifies $a<0$. A positive integral is inconclusive
without the inhibitory-stability assumption. The assumption is not inferred
from the same scalar spectrum by this theorem.

For the Sections 2–8's exact models, $a_N=-2/27$ and $a_S=2/51$.
Their original fixed-diffusion laws coincide, but their excitation-noise
difference spectra do not: (N4) takes two different values.

### N4. A finite-band deterministic certificate independent of hidden dimension

Exact recovery in N2 is not automatically stable from approximate data.
Here is a quantified scalar statement. Suppose $\|A\|_2\le M$, with a known
$M>0$. This also gives $\|I\|_2\le M$. Let $\Omega>M$, and suppose a
positive measured difference spectrum $\widehat f$ on $0<\omega\le\Omega$
satisfies


$$
\left|\widehat f(\omega)/f(\omega)-1\right|\le\eta<1. \tag{N9}
$$


Define


$$
\widehat a_\Omega=\frac1\pi\int_0^\Omega
\log(\omega^2\widehat f(\omega))\,d\omega,\qquad
L=-\log(1-\eta).
$$


**Theorem N4.** Under the stable-inhibitory assumptions of N3,


$$
|\widehat a_\Omega-a|
\le \frac{\Omega L}{\pi}
 +\frac{2M}{\pi}\log\frac{\Omega+M}{\Omega-M}
=:\mathcal E(M,\Omega,\eta). \tag{N10}
$$


In particular $\widehat a_\Omega>\mathcal E$ certifies ISN and
$\widehat a_\Omega<-\mathcal E$ certifies strictly non-ISN. The certificate
does not depend on the number of hidden populations. It is a deterministic
error contract, not a finite-sample confidence statement or a claimed minimax
rate.

**Proof.** Write $A=\left[\begin{smallmatrix}a&b\\c&I\end{smallmatrix}\right]$
and $A_\circ=\operatorname{diag}(0,I)$. The rank of
$K=A-A_\circ$ is at most two, and


$$
\|K\|_F^2=a^2+\|b\|^2+\|c\|^2
\le2M^2,\qquad \|K\|_*\le\sqrt2\,\|K\|_F\le2M. \tag{N11}
$$


The row and column bounds use the Euclidean operator norm of $A$.
For $k\ge1$, the telescoping identity, cyclicity of trace and
$|\operatorname{tr}(XY)|\le\|X\|_*\|Y\|_2$ give


$$
|\operatorname{tr}(A^k)-\operatorname{tr}(I^k)|
=|\operatorname{tr}(A^k)-\operatorname{tr}(A_\circ^k)|
\le 2kM^k. \tag{N12}
$$


For $\omega>M$, the convergent matrix logarithm series applied to (N6)
then yields


$$
\log(\omega^2f(\omega))
=\sum_{j\ge1}\frac{(-1)^j}{j\omega^{2j}}
\left[\operatorname{tr}(A^{2j})-\operatorname{tr}(I^{2j})\right].
\tag{N13}
$$


Odd terms have zero real part. Consequently


$$
|\log(\omega^2f(\omega))|
\le4\sum_{j\ge1}(M/\omega)^{2j}
=\frac{4M^2}{\omega^2-M^2}. \tag{N14}
$$


The right side is integrable on $(\Omega,\infty)$, giving the second
term of (N10). On the observed band,
$|\log\widehat f-\log f|\le-\log(1-\eta)=L$;
integration gives the first term. Combine with (N4). $\square$

The high-frequency part is $4M^2/(\pi\Omega)+O(M^4/\Omega^3)$.
The order $1/\Omega$ for omission of the tail cannot generally be improved:
in the one-state model $A=-M$, the actual tail is

$$
-\frac1\pi\int_\Omega^\infty\log(1+M^2/\omega^2)\,d\omega
=-\frac{M^2}{\pi\Omega}+O(M^4/\Omega^3).
$$

This observation is about the truncated integral, not the optimal use of exact
band data.

For $0<\eta<1$, the upper bound in (N10) is uniquely minimized at

$$
\Omega_*=M\sqrt{1+4/L},
$$

provided the experiment supplies that bandwidth. This follows by differentiating:
$\pi\,\partial_\Omega\mathcal E=L-4M^2/(\Omega^2-M^2)$.
The minimized bound is asymptotic to $4M\sqrt L/\pi$ as $L\downarrow0$.
This is an optimization of this explicit certificate, not a lower bound for
all possible estimators.

### N5. Low-frequency cutoff and absolute rather than relative error

The observation interval in N4 extends down to arbitrarily small positive
frequency. If data are available only on $[\omega_0,\Omega]$, a lower
frequency error term must be supplied; it cannot be silently omitted.
If, in addition, certified bounds $0< g_-\le|H(i\omega)|\le g_+$ hold
on $[0,\omega_0]$, then

$$
\left|\frac1\pi\int_0^{\omega_0}\log(\omega^2f(\omega))\,d\omega\right|
\le\frac{2}{\pi}\left[
\omega_0|\log\omega_0-1|
+\omega_0\max(|\log g_-|,|\log g_+|)
\right]
$$

for $0<\omega_0\le1$. This follows by the triangle inequality and
$\int_0^{\omega_0}|\log\omega|\,d\omega=\omega_0(1-\log\omega_0)$.
This auxiliary bound is coarse and dimensionally uses the same
nondimensional time convention as the Sections 2–8.

An absolute spectral error $|\widehat f-f|\le\varepsilon$ implies (N9)
only on a band with a verified positive floor $f\ge f_{\min}$, using
$\eta=\varepsilon/f_{\min}<1$. Subtracting two empirical spectra does not
automatically produce a positive estimate or this relative bound.

### N6. Why an a priori rate bound matters

**Theorem N6 (failure of uniform stability without a rate bound).**
Fix $0< a_0<1$, $\kappa>a_0$, and a finite bandwidth $\Omega>0$.
For $\sigma\in\{-1,+1\}$ and sufficiently large $d>1$, define

$$
A_{\sigma,d}=
\begin{pmatrix}
\sigma a_0&-\sqrt d\\
\sqrt d(\kappa+\sigma a_0)&-d
\end{pmatrix}. \tag{N15}
$$

Both are dense Dale-compatible one-excitation/one-inhibition drifts with
unit leak, positive active equilibria and drives, stable full and inhibitory
blocks, and a controllable/observable collocated E input-output pair. Their
excitatory growth rates are the fixed opposite numbers $\pm a_0$, but
their excitation-noise difference spectra converge uniformly, even in
relative error on $[0,\Omega]$, to the same spectrum

$$
f_\infty(\omega)=1/(\kappa^2+\omega^2).
$$

Thus no classifier using only an approximate difference spectrum on a fixed
finite band has a positive uniform tolerance over this unrestricted class.

**Proof.** The characteristic polynomial is

$$
s^2+(d-\sigma a_0)s+d\kappa.
$$

It is Hurwitz for $d>a_0$. The inhibitory block is $-d$.
The strict Dale signs hold since $1+\sigma a_0>0$, $1-d<0$,
the upper-right entry is negative and the lower-left entry positive.
For the common visible equilibrium $r_E=1$, choose

$$
r_I=(\kappa+\sigma a_0+1)/\sqrt d .
$$

Then

$$
-A_{\sigma,d}(r_E,r_I)^T=(\kappa+1,\sqrt d)^T>0.
$$

The visible baseline and visible drive even coincide for both signs.
With $B_E=e_1,C_E=e_1^T$, the two finite controllability/observability
determinants are respectively $\sqrt d(\kappa+\sigma a_0)\ne0$
and $-\sqrt d\ne0$.

The collocated transfer is

$$
H_{\sigma,d}(s)
=\frac{s+d}{s^2+(d-\sigma a_0)s+d\kappa}
=\frac{1+s/d}{s+\kappa+(s^2-\sigma a_0s)/d}. \tag{N16}
$$

For $s=i\omega$, $0\le\omega\le\Omega$, put

$$
z_{\sigma,d}(\omega)=
\frac{s^2-\sigma a_0s}{d(s+\kappa)} .
$$

Since $|s+\kappa|\ge\kappa$,

$$
|z_{\sigma,d}|\le
\frac{\Omega^2+a_0\Omega}{d\kappa}=:z_d\longrightarrow0.
$$

When $z_d<1$,

$$
\left|\frac{H_{\sigma,d}(i\omega)}{1/(i\omega+\kappa)}-1\right|
\le\frac{\Omega/d+z_d}{1-z_d}=:u_d\longrightarrow0.
\tag{N17}
$$

Consequently

$$
\sup_{[0,\Omega]}\left|f_{\sigma,d}/f_\infty-1\right|
\le2u_d+u_d^2\longrightarrow0 .
\tag{N18}
$$

Put $v_d=2u_d+u_d^2$. Whenever $v_d<1$, (N18) also gives
$\left|f_\infty/f_{\sigma,d}-1\right|\le v_d/(1-v_d)$.
For any prescribed positive multiplicative error tolerance, the common
reported function $f_\infty$ is therefore compatible with both models
under the measurement convention (N9) once $d$ is sufficiently large.
A deterministic classifier must err on
one of them, and a randomized classifier has worst-case error at least
$1/2$ in this adversarial common-report experiment. $\square$

This statement concerns the specified finite-band difference-spectrum
observation. It does not claim exact equality on an open frequency interval;
rational analytic continuation would make that a different problem. It is
also not a lower bound for protocols that observe the injected waveform,
measure additional populations, or use other original data channels.

### N7. Unknown observation filtering is a separate obstruction

Suppose the excitation output is instead passed through an unknown stable
minimum-phase scalar filter of unit high-frequency gain. Let $H_+$ and
$H_-$ be any two stable-minimum-phase transfers of the preceding class
with opposite E growth signs, and fix $\beta>0$. The two filters

$$
F_+(s)=(s+\beta)H_-(s),\qquad
F_-(s)=(s+\beta)H_+(s)
$$

are proper, stable, minimum phase, and converge to one at infinity.
Nevertheless $F_+H_+=F_-H_-$, so their filtered noise-difference spectra
are identical. Knowing only that the filter is stable and minimum phase
does not suffice for ISN identification. A known filter can be divided out
on bands where its gain is nonzero, with its uncertainty included in (N9).

The factor-swapping example is an elementary limitation, not an independent
discovery of unknown-filter nonidentifiability.

### N8. Scope of the supplemental experiment

The fixed-noise original class, its full biological label range, and the
supplemental noise experiment answer three distinct questions. The latter
adds a new spatial E input channel through its covariance, while withholding
its realization. It does not evade the original information lower bound.
Selective noise injection might be experimentally as difficult as selective
deterministic E actuation; no practical superiority is assumed.

The exact recovery theorem needs full continuous-frequency data. The
finite-band theorem requires certified spectral accuracy and a rate bound,
and does not supply an empirical spectral estimator, a finite-time confidence
interval, an unknown-drift-shift correction, or a theorem for spike trains
and nonlinear noise-induced operating-point changes. These are genuine
remaining scientific limitations.

## 14. Contribution boundaries and remaining work

The global sign certificate in Section 10 operates on an exact compatible
four-state realization. Its finite angle test includes every hidden normalization;
it is not equivalent to merely solving the unconstrained covariance LMI or
checking the positive symmetric whitening. The example in Section 11 shows why
the omitted rotations matter, and the fixed-visible-mean/drive endpoint shows
that a biological positivity cone can create an active boundary before residual
noise singularity.

The determinant identity, polynomial root isolation, real quantifier elimination,
minimum-phase factor uniqueness, and logarithmic pole-zero integration are
classical tools. The exact experimental contract and the proved conditional
accuracy statements specify their use here. Changing noise covariance as an
identification strategy is also prior: heteroskedastic structural identification
[10], covariance-shift identification [11], and diffusion-shift identification
of continuous-time latent SDEs [12] provide close conceptual precedents.
The last work assumes an invertible observation map; its stated theory does not
cover the rectangular hidden-state projection considered here. That distinction
does not by itself establish exceptional scientific impact.

The spectral-factor theorem is a specialized use of established rational
factorization [13], and the scalar logarithmic identity is a Bode formula [14].
Fixed-port similarity methods in network identifiability are also established
[15]. The manuscript does not claim that these mechanisms are new, nor that an
activity-only experiment contradicts conductance-based stabilization evidence
in [1]. Searches can compare accessible statements and assumptions; they do not
certify worldwide priority.

No stable reconstruction of an arbitrary compatible baseline realization from
finite samples has been proved. The general biological classification at more
than two hidden inhibitory populations remains open here. The finite-band
certificate assumes a certified spectral-error budget and a known rate bound;
no finite-duration spectrum estimator or optimal sample-complexity law is
provided. The noise-injection result requires a fixed underlying drift and
known injection covariance. Unknown filtering, shifts of the working point,
unobserved excitatory populations, and spiking or nonlinear models require
separate analysis.

## Appendix A. Exact stationary covariance certificate

For the unit-noise base matrix (5.1),


$$
\Sigma_0=
 \begin{pmatrix}
 1539/3103&352/3103&287/6206&352/3103\\
 352/3103&3383/18618&-93/6206&140/9309\\
 287/6206&-93/6206&447/3103&-93/6206\\
 352/3103&140/9309&-93/6206&3383/18618
 \end{pmatrix}.                                 \tag{A.1}
$$


Substitution verifies $A_0\Sigma_0+\Sigma_0A_0^T=-I_4$ using rational arithmetic. Positive definiteness also follows from stability and the integral formula


$$
\Sigma_0=\int_0^\infty e^{A_0t}e^{A_0^Tt}\,dt.
$$


For each rational witness, (5.9) supplies its exact covariance. The equality of the full lag functions follows algebraically, without truncating their Taylor series or sampling a finite set of lags.

The checks needed for the witnesses are all finite exact identities: similarity, preserved input and output maps, the noise identity (5.8), the Lyapunov equation, characteristic polynomials, controllability determinants, an observability minor, strict Dale signs, and positive baseline drives. The open-set and arbitrary-waveform results rely on the analytic proofs, not numerical simulations.

## References

[1] H. Ozeki, I. M. Finn, E. S. Schaffer, K. D. Miller and D. Ferster. Inhibitory stabilization of the cortical network underlies visual surround suppression. *Neuron* **62**(4), 578–592 (2009). [DOI: 10.1016/j.neuron.2009.03.028](https://doi.org/10.1016/j.neuron.2009.03.028).

[2] A. Litwin-Kumar, R. Rosenbaum and B. Doiron. Inhibitory stabilization and visual coding in cortical circuits with multiple interneuron subtypes. *Journal of Neurophysiology* **115**(3), 1399–1409 (2016). [DOI: 10.1152/jn.00732.2015](https://doi.org/10.1152/jn.00732.2015).

[3] S. Sadeh, R. A. Silver, T. D. Mrsic-Flogel and D. R. Muir. Assessing the role of inhibition in stabilizing neocortical networks requires large-scale perturbation of the inhibitory population. *Journal of Neuroscience* **37**(49), 12050–12067 (2017). [DOI: 10.1523/JNEUROSCI.0963-17.2017](https://doi.org/10.1523/JNEUROSCI.0963-17.2017).

[4] S. Sadeh and C. Clopath. Patterned perturbation of inhibition can reveal dynamical structure of neural processing. *eLife* **9**, e52757 (2020). [DOI: 10.7554/eLife.52757](https://doi.org/10.7554/eLife.52757).

[5] Y. K. Wu and K. D. Miller. Inter-regional interactions uncouple within-region inhibition stabilization and paradoxical responses. *bioRxiv* (2026), preprint. [DOI: 10.64898/2026.09.09.750483](https://doi.org/10.64898/2026.09.09.750483).

[6] D. Hayden, Y. Yuan and J. Gonçalves. Network identifiability from intrinsic noise. *IEEE Transactions on Automatic Control* **62**(8), 3717–3728 (2017). [DOI: 10.1109/TAC.2016.2640219](https://doi.org/10.1109/TAC.2016.2640219). Author preprint: [arXiv:1310.0375v2](https://arxiv.org/html/1310.0375v2), especially Lemma 2 and Section V, Lemma 6.

[7] S. Shi, X. Cheng and P. M. J. Van den Hof. Single module identifiability in linear dynamic networks with partial excitation and measurement. *IEEE Transactions on Automatic Control* **68**(1), 285–300 (2023). [DOI: 10.1109/TAC.2021.3137787](https://doi.org/10.1109/TAC.2021.3137787).

[8] A. Sanzeni, B. Akitake, H. C. Goldbach, C. E. Leedy, N. Brunel and M. H. Histed. Inhibition stabilization is a widespread property of cortical networks. *eLife* **9**, e54875 (2020). [DOI: 10.7554/eLife.54875](https://doi.org/10.7554/eLife.54875).

[9] G. van Seeventer and S. Salehkaleybar. Sign identifiability of causal effects in stationary stochastic dynamical systems. *arXiv:2603.08311v2* (9 July 2026), preprint. [DOI: 10.48550/arXiv.2603.08311](https://doi.org/10.48550/arXiv.2603.08311).



[10] R. Rigobon. Identification through heteroskedasticity. *The Review of
Economics and Statistics* **85**(4), 777–792 (2003).
[DOI: 10.1162/003465303772815727](https://doi.org/10.1162/003465303772815727).

[11] D. Rothenhäusler, C. Heinze, J. Peters and N. Meinshausen.
BACKSHIFT: Learning causal cyclic graphs from unknown shift interventions.
*Advances in Neural Information Processing Systems 28* (2015).
[Official proceedings paper](https://papers.nips.cc/paper_files/paper/2015/hash/92262bf907af914b95a0fc33c3f33bf6-Abstract.html).

[12] Y. Wang, W. Wang, H. Li, M. Gong and K. Zhang. Disentangling
continuous-time latent dynamics: Identifiability of latent SDEs via diffusion
shifts. *arXiv:2606.28228v3* (13 November 2026).
[Versioned author text](https://arxiv.org/html/2606.28228v3).
This citation uses the accessed preprint; it does not assert verified final
conference publication.

[13] D. J. Clements. A state-space approach to indefinite spectral
factorization. *SIAM Journal on Matrix Analysis and Applications* **21**(3),
743–767 (2000).
[DOI: 10.1137/S0895479897324469](https://doi.org/10.1137/S0895479897324469).
The accessed publisher abstract establishes the general factorization context;
the specific normalized uniqueness argument used here is proved in Section 13.

[14] K. J. Åström and R. M. Murray. *Feedback Systems: An Introduction for
Scientists and Engineers*, second-edition author manuscript, Chapter 14,
including the relative-degree-one Bode integral extension.
[Author-hosted chapter](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-limits_27Nov18.pdf).

[15] H. J. van Waarde, P. Tesi and M. K. Camlibel. Topology identification
of heterogeneous networks: Identifiability and reconstruction.
*Automatica* **123**, 109331 (2021).
[DOI: 10.1016/j.automatica.2020.109331](https://doi.org/10.1016/j.automatica.2020.109331).
The symbol used for interconnection in that work is not a diffusion covariance.


# Complete companion B: targeted interventions and reference-family statistics

# Targeted identification of inhibition stabilization

## Exact intervention geometry and finite-trial limits with imperfect input records

Research manuscript, 29 November 2026. Linear Gaussian population models; no animal-data validation or external peer review is claimed.

## Abstract

We distinguish two obstacles to inferring inhibition stabilization in a circuit with hidden inhibitory populations: exact observational ambiguity and limited information in a weak supplemental experiment. For arbitrary numbers of visible excitatory populations, we characterize numerical identifiability of their Perron growth rate on the complete fixed-diffusion, fixed-input realization fibre. With strictly feasible biological constraints, global constancy is equivalent to local constancy and to protection of either a specified left or a specified right Perron vector by the intervention span. Under a prescribed subspace of admissible noise directions, the minimum stochastic rank for this target is zero, one, or impossible. This is a reference-informed statement, not a blind design guarantee. Exact six-state rational circuits demonstrate both one-sided protection with an unidentified excitatory matrix and opposite labels that remain indistinguishable under a fixed positive common-noise direction.

We then give operational bounds on a single compact biological equivalence class with drift norm below 9 and full and inhibitory stability margins above 2. A fixed-duration random pulse reduces the complete composite label problem to a normal experiment with an affine gain. Discarding or perfectly recording the pulse amplitude yields exact minimax risks through chi-squared and Student distributions. An imperfect amplitude record gives a closed affinity formula and uniform matching finite-trial bounds across all recording accuracies. Recording noise that stays fixed as the probe weakens does not restore the quadratic sample-complexity endpoint. Finally, a two-dimensional cubic equation solves the leading waveform-design problem, with an explicit finite-amplitude approximation guarantee. The general matrix factorization, eigenvalue derivative, coherent/noncoherent detection scaling, and Fisher-design tools are established prior methods; the results concern their precise realization, target geometry and testing contracts here.

## Contribution and dependency map

| Result | Precise conclusion | Conditions that matter |
|---|---|---|
| S1-S2 | Noise covariances refine the exact fibre through their total support | Fixed known D and Q; all E observed; complete matrix spectra on all existing visible outputs; stable complete inhibitory block; baseline minimality |
| S3 | Global numerical Perron identifiability iff left or right target protection | Strict open biological constraints; irreducible Metzler E; fixed dimension; a numerical invariant rather than a sign iff away from zero |
| S4 and exact circuits | Reference-informed stochastic rank 0/1/impossible; blind rank-one failure | Arbitrary correlations within allowed directions; rank counts random modes rather than touched populations |
| M1-M4 | Exact endpoint risks and matching finite-trial bounds on one whole bounded reference class | Independent stationary resets; fixed pulse duration; known affine transfer family and background variance |
| L1-L4, L7 | Exact imperfect-record affinity; uniform composite risk bounds; separate nuisance-variance boundary | Recorder observes actual amplitude with independent known-scale noise; no transfer of the upper bound to arbitrary unknown networks |
| L5-L6 | Exact Fisher information and global leading waveform optimizer | Expected energy constraint; local information target; leading optimum has a controlled finite-amplitude approximation factor |

The structural theorem applies to general multi-E fibres. The statistical theorem supplies a concrete one-E family in which the same intervention problem has a complete finite-trial solution. The latter is a rigorously delimited realization of the former information question, not a general finite-sample estimator of the multi-E Perron criterion. A gap remains between the full structural class and the class with operationally matching statistical bounds.

## Relation to earlier results and literature

The preserved baseline [B0] already proves the complete fixed-D realization class, the scalar self-coupling span criterion, dense opposite-label examples, full biological compatibility for two hidden inhibitory populations, and full-rank supplemental-noise recovery. Its finite-band certificate is not a finite-sample theorem and is not advertised as minimax optimal. Those results and their proofs are preserved byte-for-byte in the companion baseline document; none is counted as a new result here. Appendix A reproduces the general realization prerequisite and its proof, and Appendix B reproduces the exact stationary covariance used by the finite-trial class.

Hayden, Yuan and Goncalves [HYG17] establish general stochastic-network realization and intrinsic-noise identifiability mechanisms. Shi, Cheng and Van den Hof [SCV23] study target-module identification under partial excitation and measurement and the contribution of unmeasured noise. Cao and Lindquist [CL24] provide the direct rank-deficient spectral-factor precedent. The eigenvalue derivative used in S3 is classical, and the structured sensitivity context is explicit in Noschese and Reichel [NR25]. The general idea that a target may be identifiable while a network is not is therefore not claimed as new; the specific global left-or-right condition on this constrained fibre is the result proved below.

The fourth- versus second-power weak-probe rates correspond to the classical difference between power-only and waveform-aware low-SNR detection, explicitly described by Tandra and Sahai [TS05]. Their noise-uncertainty work also precedes the general obstruction illustrated in L4. No new detection principle is claimed. Noisy-input information has a direct errors-in-variables precedent in Hjalmarsson et al. [HMRS11] and Aguero and Goodwin [AG08]. Their accessible abstracts and publisher previews were checked, but their full proofs were not obtained in this review. Exact containment of every special case is not ruled out. The net statistical statement here is the exact composite risk and uniformly bounded biological realization, together with the entire-recording-precision finite-trial guarantee L7. Bibliographic access limits and the search scope are specified in the companion sources record. No global-priority certification is made.

## Reading conventions

The three parts retain local labels S, M and L. The real parameter `t` in a similarity family is distinct from experimental duration `T`. The scalar `a` is the one-E growth rate in Parts II-III; vectors called `a,b` inside S10-S13 are local projected Perron directions. The symbol I without a subscript in the block formulas denotes an inhibitory drift; identity matrices are explicitly labelled where ambiguity is possible. A random-amplitude pulse is distinct from stationary white-noise injection: both protocols are specified separately and are never interchanged.

# Part I. Exact intervention geometry

## 1. Model and what is actually observed

There are m≥1 excitatory populations, q≥0 visible inhibitory populations, and
h≥1 hidden inhibitory populations. All excitatory populations are visible.
Write p=m+q and


$$
A=\begin{pmatrix}P&U\\V&W\end{pmatrix},\quad
C=(I_p\ 0),\quad B_0=\binom{B_o}{0},\quad
D=\operatorname{diag}(D_o,D_h)>0,
$$


where D is known and diagonal. Partition the visible coordinates with excitation
first; E is the leading m×m block of P, U_E is the first m rows of U, and D_E is
the corresponding positive diagonal block of D_o.

The reference satisfies the following assumptions.

- A is Hurwitz, (A,B_0) is controllable, and (C,A) is observable.
- The principal block I containing all q+h inhibitory coordinates is Hurwitz.
- A+Id has strictly positive excitatory columns and strictly negative inhibitory
  columns, including its diagonal entries. In particular E is irreducible
  Metzler. The result also permits other strict open biological inequalities.
- A positive active baseline and positive external drive exist. Prescribed
  positive visible means and drives may be retained when the reference has a
  strictly positive full-state witness. No additional exact edge-zero,
  parameter-equality, or hidden-state measurement constraints are imposed.

The baseline data are exactly the complete kernels K(t), Γ(t) of baseline §2,
with fixed p,h,B_0,C,D. In addition, in experiment j only, add independent
white noise through the excitatory coordinates with known covariance
Q_j∈Sym_m, Q_j≥0. The underlying A, background diffusion D, sensor mapping and
working point are unchanged. The realization of the added noise is not recorded.
The measured supplementary datum is the **complete matrix output-spectrum
difference on all p already visible coordinates**, including its cross-spectra:


$$
\Delta S_j(\omega)=G(i\omega)Q_jG(i\omega)^*,\qquad
G(s)=C(sI-A)^{-1}B_E,\quad
B_E=\binom{I_m}{0_{(q+h)\times m}}.                 \tag{S1}
$$


The full observed matrix in (S1), and not just separate scalar power spectra, is
used. No input/output cross-spectrum involving the added waveform is available.
The baseline Γ is calibrated to the stipulated D; an arbitrary unknown output
noise contaminating that baseline is not included in the fixed-D classification.
An unchanged independent measurement-noise spectrum would cancel in (S1), but
that cancellation alone would not repair a contaminated baseline Γ.

Put


$$
Q_\Sigma=\sum_jQ_j=LL^T,\qquad
\mathcal S=\operatorname{range}Q_\Sigma
           =\sum_j\operatorname{range}Q_j,         \tag{S2}
$$


where L has k=rank Q_Σ independent columns. If k=0, there is no supplementary
information and the later formulae use an empty L.

## 2. Rank-deficient noise determines the response on its support

**Lemma S1 (normalized rectangular factor).** In the model above, the collection
of output-spectrum differences determines G(s)L uniquely. Competing models may
have different inhibitory orders for this lemma. Consequently two models have
identical supplementary data if and only if their deterministic transfers agree
on the subspace $\mathcal S$. The entire collection has the same exact
identification content as its sum; covariance weights within a fixed support
do not change this exact equivalence relation.

**Proof.** Let Π_E select the first m rows of the visible output. The square
collocated transfer


$$
H_E(s)=\Pi_EG(s)
$$


is stable, and by the Schur identity


$$
H_E(s)^{-1}
=sI_m-E-F(sI_{q+h}-I)^{-1}J.                     \tag{S3}
$$


Here F,J are the excitation/inhibition coupling blocks; I in the inverse is
the inhibitory drift, with identity matrices explicitly subscripted.
Because I is Hurwitz, (S3) has no poles in the closed right half-plane and
has polynomial degree at most one. Furthermore
$H_E(s)=s^{-1}I_m+s^{-2}E+O(s^{-3})$.

For any full-column-rank L, let $L^\dagger=(L^TL)^{-1}L^T$. The tall factor
$V(s)=G(s)L$ has the rational left inverse


$$
J_L(s)=L^\dagger H_E(s)^{-1}\Pi_E,\qquad
J_L(s)V(s)=I_k.                                  \tag{S4}
$$


J_L has no closed-right-half-plane pole and grows at most linearly.
Now let $V_1V_1^*=V_2V_2^*$ on the imaginary axis. At each frequency their
column ranges agree and both have rank k by (S4). Therefore, with
$O(s)=J_{L,2}(s)V_1(s)$, one has $V_2O=V_1$ on the imaginary axis, hence
as a rational identity. The same equality of spectra gives $OO^*=I_k$
there. Reversing the factors yields
$O^{-1}=J_{L,1}V_2$.

Both O and its inverse are proper rational matrices without poles in the closed
right half-plane, and both tend to I_k at infinity. The unitary identity extends
rationally to $O^{-1}(s)=O(-s)^T$. A pole of O in the open left half-plane
would create a pole of its inverse in the open right half-plane. Thus O has
no finite poles, is constant by properness, and equals I_k by normalization.
It follows that $V_1=V_2$.

For PSD matrices, $\ker Q_\Sigma=\bigcap_j\ker Q_j$: the sum of the
nonnegative quadratic forms is zero precisely when every term is zero.
Taking orthogonal complements proves the support identity in (S2).
Each Q_j can therefore be written $L M_j L^T$ with a known PSD M_j.
The recovered G L determines every individual spectrum. Conversely equality of
all individual spectra gives equality of their sum and hence of G L. ∎

This proof supplies the model-specific stable left inverse and the calibrated
normalization at infinity. Uniqueness of full-column-rank minimum-phase factors
up to a constant right unitary factor is prior: Cao–Lindquist, Lemma 2.3,
continuous-time discussion in §5 and Appendix B [CL24].

## 3. Exact effect of noise supports on the fixed-D fibre

Define


$$
Z_0=U^TD_o^{-1}B_o,\qquad
Z=[\,Z_0\quad U_E^TD_E^{-1}L\,],\qquad
\mathcal Z=\operatorname{col}Z.                  \tag{S5}
$$


For symmetric hidden covariance corrections H, retain the baseline residual
matrix and shear:


$$
R(H)=D_h-WH-HW^T-HU^TD_o^{-1}UH,\qquad
X_H=HU^TD_o^{-1},
$$


$$
S_{H,T}=\begin{pmatrix}I_p&0\\TX_H&T\end{pmatrix},
\qquad TR(H)T^T=D_h.                             \tag{S6}
$$


**Theorem S2 (support-refined complete fibre).** All compatible models with the
baseline data and the supplementary spectra are precisely those baseline
Theorem 3.1 realizations for which


$$
H=H^T,\quad HZ=0,\quad R(H)>0,                   \tag{S7}
$$


and the resulting $S_{H,T}AS_{H,T}^{-1}$ satisfies the stipulated biological
inequalities and inhibitory stability. Their excitatory blocks are


$$
E_H=E-U_EHU_E^TD_E^{-1}.                         \tag{S8}
$$


Every sufficiently small symmetric H annihilating Z is biologically feasible
using the continuous whitening
$T=D_h^{1/2}R(H)^{-1/2}$.

**Proof.** The original complete-class theorem supplies (S6) and HZ_0=0 from
the baseline data. Lemma S1 makes equality of supplementary spectra equivalent
to equality of $C(sI-A)^{-1}B_EL$. Substituting the baseline similarity,


$$
C(sI-A)^{-1}(S_{H,T}^{-1}-I)B_EL=0.
$$


Expanding at infinity and using observability of (C,A) gives
$(S_{H,T}^{-1}-I)B_EL=0$. This is equivalent to
$S_{H,T}B_EL=B_EL$, and its hidden block is exactly
$HU_E^TD_E^{-1}L=0$. This proves necessity.

Conversely HZ=0 makes the similarity preserve both the original B_0 and B_E L.
The original proof supplies unchanged K,Γ and D; the added deterministic
transfer on $\mathcal S$, and hence every supplementary spectrum, is also
unchanged. Extracting the excitation block gives (S8).

At H=0, R=D_h>0 and T=I_h. Strict Dale signs, full and inhibitory stability,
positive means and drives, and minimality hold with strict margins and persist
continuously. If positive visible means and drives are prescribed, transform
the full positive reference vectors by S; their visible coordinates do not
change. This proves local biological feasibility. ∎

This theorem reuses the original realization theorem. The new information
contract supplies exactly the extra span in (S5). It does not treat an
unobserved excitatory population or a nonminimum-phase inhibitory block as if
the same argument applied.

## 4. Exact left-or-right protection of the Perron growth rate

Let $\lambda=\alpha(E)$, the largest real part among eigenvalues of E.
Irreducible Metzler Perron–Frobenius theory gives positive real vectors
$\ell,r>0$ with


$$
Er=\lambda r,\qquad \ell^TE=\lambda\ell^T,
\qquad \ell^Tr>0.                               \tag{S9}
$$


Let Π be the orthogonal projection in the hidden coordinate space onto
$\mathcal Z^\perp$, and set


$$
a=\Pi U_E^T\ell,\qquad
b=\Pi U_E^TD_E^{-1}r.                            \tag{S10}
$$


**Theorem S3 (global numerical identifiability of the mechanism).** The following
conditions are equivalent:

1. $\alpha(E')=\lambda$ for every biologically compatible model with all the
   stated baseline and supplementary data.
2. $\alpha(E')$ is locally constant at the reference in that biological fibre.
3. $a=0$ or $b=0$, equivalently


$$
\boxed{\quad U_E^T\ell\in\mathcal Z
\quad\hbox{or}\quad
U_E^TD_E^{-1}r\in\mathcal Z.\quad}                \tag{S11}
$$


If both membership conditions fail, a single explicit smooth admissible family
makes the numerical growth rate increase on one side of the reference and
decrease on the other. If the reference has $\lambda=0$, that family yields
both strict labels.

**Proof.** If b=0, every symmetric H with HZ=0 annihilates
$U_E^TD_E^{-1}r$. Thus (S8) gives $E_Hr=Er=\lambda r$.
The same positive r is an eigenvector of every compatible irreducible Metzler
E_H. Its eigenvalue must be the spectral abscissa: shifting E_H by a
sufficiently large scalar identity gives an irreducible nonnegative matrix,
whose eigenvector with strictly positive entries has the Perron eigenvalue.
Therefore $\alpha(E_H)=\lambda$ globally, without a path-connectedness
assumption on the biological fibre.

If a=0, $\ell^TE_H=\lambda\ell^T$, and the same argument applied to the
transpose gives global constancy. Hence (3) implies (1), and (1) trivially
implies (2).

For the converse suppose a,b are nonzero, and put


$$
K=ab^T+ba^T,\qquad H(t)=tK.                      \tag{S12}
$$


Since a,b are orthogonal to $\mathcal Z$, K is symmetric and KZ=0.
Theorem S2 supplies actual equivalent biological realizations for all
sufficiently small positive and negative t. The simple Perron eigenvalue of
$E(t)=E-tU_EKU_E^TD_E^{-1}$ is differentiable at zero. Differentiating
its eigen-equation and multiplying by $\ell^T$ cancels the eigenvector
derivative and yields the classical formula


$$
\lambda'(0)
=-\frac{a^TKb}{\ell^Tr}
=-\frac{\|a\|^2\|b\|^2+(a^Tb)^2}{\ell^Tr}<0.     \tag{S13}
$$


Thus it cannot be locally constant. The strict derivative gives growth values
on both sides of λ for sufficiently small t of opposite signs. At λ=0 these
are opposite strict ISN labels. ∎

The derivative formula and structured eigenvalue sensitivities are classical;
Noschese–Reichel, Propositions 1–2, explicitly review them [NR25]. The exact
step specific to this fibre is that vanishing of every allowed first derivative
forces one entire positive left or right eigenvector to survive every globally
admissible H, not only infinitesimal changes.

**Important distinction.** Theorem S3 classifies identifiability of the
numerical value α(E). It is not a necessary condition for a binary ISN label
to be constant. A varying growth rate can remain positive or negative over a
whole constrained fibre. Only the stated zero-growth boundary conclusion, or
an additional demonstrated crossing, yields opposite labels.

The alternative in (S11) is an OR. It cannot be replaced by an AND; the
nonsymmetric examples in §6 satisfy only one side.

## 5. Minimum stochastic rank for a target, and the oracle limitation

Let $\mathcal T\subseteq\mathbb R^m$ be a linear subspace of allowed
excitatory noise directions. No amplitude, coordinate-sparsity or independent
population-noise restrictions are imposed beyond support in $\mathcal T$.
Start with only the baseline $\mathcal Z_0=\operatorname{col}Z_0$, and define


$$
v_L=U_E^T\ell,\quad v_R=U_E^TD_E^{-1}r,\quad
\mathcal Z_{\mathcal T}
=\mathcal Z_0+U_E^TD_E^{-1}\mathcal T.            \tag{S14}
$$


**Corollary S4 (zero/one/impossible).** For a given actual reference model, the
minimum total stochastic rank, rank of the sum of supplementary covariances,
required to identify its numerical Perron growth is:

- zero if either v_L or v_R belongs to $\mathcal Z_0$;
- one if neither belongs to $\mathcal Z_0$, but at least one belongs to
  $\mathcal Z_{\mathcal T}$;
- impossible using directions in $\mathcal T$ if neither belongs to
  $\mathcal Z_{\mathcal T}$.

**Proof.** All admissible supports create a protected space contained in
$\mathcal Z_{\mathcal T}$, so the impossible case and zero-mode criterion
follow from S3. In the middle case write the protected target as
$v=z_0+U_E^TD_E^{-1}c$ with $z_0\in\mathcal Z_0,c\in\mathcal T$.
Use one covariance $Q=\delta cc^T$ with any δ>0. The augmented span contains
v, so S3 gives sufficiency. Zero modes fail by hypothesis. ∎

With unrestricted directions, c=r protects the right vector and
c=D_Eℓ protects the left vector. Both choices have strictly positive entries.
Thus one correlated noise mode can act on every excitatory population while
having covariance rank one.

For comparison, the whole E matrix is identifiable exactly when
$\operatorname{col}U_E^T\subseteq\mathcal Z$. With unrestricted new
directions its minimum stochastic rank is


$$
\dim\bigl(\mathcal Z_0+\operatorname{col}U_E^T\bigr)
-\dim\mathcal Z_0.                              \tag{S15}
$$


To prove necessity, choose a projected vector
$w=\Pi U_E^Te_i\ne0$ and H=tww^T; it changes E_ii by
$-t\|w\|^4/(D_E)_{ii}$ and is locally feasible. Sufficiency follows from
(S8). Each new direction contributes at most one dimension, while preimages
under $U_E^TD_E^{-1}$ of a quotient basis attain the difference in (S15).
This last rank argument is the E-block specialization of baseline Theorem 4.2.

**Oracle limitation.** The one-mode directions r and D_Eℓ refer to the actual
unknown E. This is a baseline-informed existence/design theorem, not a blind
uniform one-experiment guarantee over the original unknown equivalence class.
Choosing the Perron vector of an arbitrary compatible reference does not force
the true model's Perron direction to agree. After a rank-one experiment one may
check a right-protection witness: S1 determines Gc, whose high-frequency E
coefficient is Ec; if a calibrated c>0 satisfies Ec=λc, λ is necessarily
α(E). This is an exact-data check, not a finite-band estimator.

“One mode” counts independent stochastic directions, not the number of touched
populations and not the number of experiments. Diagonal-only noise covariance,
unknown gains, finite bandwidth or amplitude restrictions can change the design
problem.

## 6. Exact one-sided protection with a nonidentifiable E matrix

Take m=2,q=1,h=3, unit D, original input $B_0=e_3$, and
$C=[I_3\ 0]$. Define


$$
E=\begin{pmatrix}-19/100&1/10\\2/5&-19/100\end{pmatrix},
\quad
B=\begin{pmatrix}
1/10&1/5&3/10&2/5\\
2/5&1/10&3/10&1/4
\end{pmatrix},
$$


$$
D_I=\begin{pmatrix}
3&1/10&1/10&1/10\\
1/10&41/10&1/10&1/10\\
1/10&1/10&41/10&1/10\\
1/10&1/10&1/10&41/10
\end{pmatrix},\qquad
A=\begin{pmatrix}E&-B\\B^T&-D_I\end{pmatrix}.       \tag{S16}
$$


The first inhibitory coordinate is visible and the other three are hidden.
Every column of A+Id has its prescribed strict Dale sign. The exact characteristic
polynomial of A is


$$
s^6+\frac{392}{25}s^5+\frac{468513}{5000}s^4
+\frac{52023441}{200000}s^3
+\frac{318031037}{1000000}s^2
+\frac{30033879}{250000}s
+\frac{48003693}{4000000}.                       \tag{S17}
$$


All six rational Hurwitz determinants are positive, as recorded by the exact
certificate. The inhibitory block is symmetric strictly negative diagonally
dominant. Controllability from e_3 has determinant
$67111037/51200000000000000\ne0$; the square observability minor stacking
C and CA has determinant 1/400. The positive baseline 1 has positive drive,
and the transformed baseline/drive below remain positive.

The E Perron rate is 1/100, with $r=(1,2)^T,\ell=(2,1)^T$.
Add a single unrecorded noise direction $c=r$, so $Q=cc^T$.
For $v=(0,1,-1)^T$ in hidden coordinates,


$$
Uv=(1/10,-1/20,0)^T,\qquad Wv=-4v.
$$


Thus the augmented protected space has dimension two and orthogonal complement
span(v). It contains $U_E^Tr$, but not $U_E^T\ell$, because

$$
r^TU_Ev=0,\qquad \ell^TU_Ev=3/20.
$$


For H=t vv^T, the residual matrix is

$$
R(t)=I_3+(8t-t^2/80)vv^T,\qquad
\rho(t)^2=1+16t-t^2/40.
$$

Choose

$$
t=40/12487,\quad \rho=12803/12487,\quad
T=I_3+(\rho^{-1}-1)vv^T/2,\quad
S=\begin{pmatrix}I_3&0\\THU^T&T\end{pmatrix}.       \tag{S18}
$$

Then $TRT^T=I_3$, CS=C, Se_3=e_3 and $SB_Ec=B_Ec$.
The exact transformed matrix $A'=SAS^{-1}$ remains strictly Dale with stable
inhibitory block. Its E block is different:

$$
E'=\begin{pmatrix}
-237293/1248700&12489/124870\\
4995/12487&-237263/1248700
\end{pmatrix},                                  \tag{S19}
$$

but its eigenvalues are exactly $1/100$ and $-487043/1248700$.
Both models are strictly ISN and have identical complete baseline K,Γ and
identical added-noise output spectra on all three visible coordinates.

All stability, noise, minimality, signs, mean/drive positivity and equal-data
claims are checked with rational identities in structural_checks.py. No
frequency sampling is used for the equal-data assertion.

Replacing E in (S16) by E^T, keeping B,D_I unchanged, gives the left-only
version with the same c=(1,2). Its Perron left vector is (1,2), its right
vector is (2,1); the left condition holds while the right fails. The full
characteristic polynomial remains (S17), and its controllability determinant is
$-4903456723/51200000000000000\ne0$. The transformed E block is (S19)^T.

Without the supplementary noise, neither Perron target lies in the original
one-dimensional span Z_0. Thus the baseline alone does not identify the
numerical Perron rate at either reference. The new rank-one experiment really
changes that identification property.

## 7. A fixed positive common-noise direction can leave opposite labels

Keep the six-state architecture, unit noise, e_3 input and three visible
outputs, but set

$$
E_0=\begin{pmatrix}-1/5&1/10\\2/5&-1/5\end{pmatrix},
\quad
B=\frac1{10}\begin{pmatrix}1&2&3&4\\4&1&3&2\end{pmatrix},
\quad A_0=\begin{pmatrix}E_0&-B\\B^T&-D_I\end{pmatrix},              \tag{S20}
$$

where D_I is (S16). Now the Perron rate is zero and its positive vectors are
$r=(1,2)$, $\ell=(2,1)$. Fix the known added-noise direction
$c=(1,1)$, which touches both excitatory populations.

For the same hidden v=(0,1,−1), $Uv=(1/10,-1/10,0)$, Wv=−4v,
and v annihilates both original and supplementary protected directions.
Neither Perron target is protected:

$$
r^TU_Ev=-1/10,\qquad \ell^TU_Ev=1/10.
$$

For H=t vv^T the full exact compatible family has

$$
R(t)=I_3+(8t-t^2/50)vv^T,\quad
\rho(t)^2=1+16t-t^2/25,
$$


$$
E(t)=E_0-\frac{t}{100}
\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad
\operatorname{tr}E(t)=-2/5-t/50,\quad
\det E(t)=-t/1000.                              \tag{S21}
$$


Choose the two rational parameters

$$
t_+=200/401,\quad \rho_+=1201/401,\qquad
t_-=-200/3601,\quad \rho_-=1201/3601,             \tag{S22}
$$

and construct T,S exactly as in (S18). All of the following are certified by
exact rational checks.

- Both resulting full models are dense strictly Dale, with a Hurwitz full drift
  and a strictly negative diagonally dominant inhibitory principal block.
- They have positive active baselines/drives and identical visible means and
  visible drives inherited from the reference.
- Both retain minimality. At the reference, the controllability determinant is
  $685179/1000000000000000$, and det([C;CA_0])=3/1000.
- Their baseline input-response kernels and full visible stationary Gaussian
  laws coincide at the same D=I_6.
- The added noise direction B_Ec is fixed by each similarity. Thus their entire
  added 3×3 visible output-spectrum matrices also coincide, for any known
  variance amplitude δ>0 and any number of repetitions through that direction.

The common full characteristic polynomial is

$$
s^6+\frac{157}{10}s^5+\frac{9399}{100}s^4
+\frac{26167}{100}s^3+\frac{402261}{1250}s^2
+\frac{309487}{2500}s+\frac{12478301}{1000000};
$$

all its Hurwitz determinants are positive.

At t_+ the E determinant is −1/2005, giving a positive Perron rate.
At t_- the determinant is 1/18005 and its trace is −7182/18005,
giving a strictly negative Perron rate. More strongly, the certificate checks

$$
\alpha(E(t_+))>1/10000,\qquad
\alpha(E(t_-))<-1/10000.
$$

For the positive model, its characteristic polynomial is negative at 1/10000.
For the negative model, E(t_-)+(1/10000)Id is Hurwitz by its exact trace and
determinant. These are strict rational inequalities, not floating-point
eigenvalue judgements.

This pair is a sharp caution about interpreting S4. All E populations are
observed and reached by a positive common noise, yet a fixed rank-one
covariance need not protect the actual Perron direction. The indistinguishability
includes the original calibrated inhibitory response and known intrinsic
diffusion; it is not created by discarding those baseline channels.

## 8. Separate boundary: observing only I does not inherit the E lemma

The following distinct experiment has only the inhibitory coordinate visible.
It is not a counterexample within §1, which observes every E population, and
does not include a recorded deterministic I-input response.

Choose 0<γ<1, p>1+γ, c>0 and q>γ(p−γ), and let

$$
A_\sigma=\begin{pmatrix}
\sigma\gamma&-b_\sigma\\c&-(p+\sigma\gamma)
\end{pmatrix},\quad
b_\sigma=(q+\sigma\gamma p+\gamma^2)/c,\quad
\sigma\in\{-1,+1\}.                             \tag{S23}
$$

Their common characteristic polynomial is $s^2+ps+q$; both full systems and
both inhibitory blocks are stable and strictly Dale. With C_I=e_2^T,
the transfers from E and I to the recorded I output are respectively

$$
H_{IE,\sigma}(s)=c/(s^2+ps+q),\qquad
H_{II,\sigma}(s)=(s-\sigma\gamma)/(s^2+ps+q).
$$

For the same known positive diagonal background $D=\operatorname{diag}(d_E,d_I)$,

$$
S_{I,\sigma}(\omega)=
\frac{d_Ec^2+d_I(\omega^2+\gamma^2)}
{|-\omega^2+ip\omega+q|^2}.
$$

Adding any known I-only variance δ changes that spectrum by

$$
\delta\,\frac{\omega^2+\gamma^2}
{|-\omega^2+ip\omega+q|^2},
$$

also independent of σ. Both complete I-output Gaussian laws and every such
variance-intervention spectrum coincide despite excitatory growth ±γ.
The reason the rectangular lemma fails is explicit: the complementary block
to the observed I coordinate is the E block, which is unstable for σ=+1.

For a concrete rational witness take γ=1/4,p=3,q=2,c=1 and D=I_2:

$$
A_+=\begin{pmatrix}1/4&-45/16\\1&-13/4\end{pmatrix},
\quad
A_-=\begin{pmatrix}-1/4&-21/16\\1&-11/4\end{pmatrix}.
$$

Their positive equilibria $(5/4,1)$, $(3/4,1)$ have drives
$(5/2,2)$, $(3/2,2)$, respectively. Thus even the visible I mean and visible
I drive can coincide. The I-input/I-output realizations are minimal.

Recording the I-input waveform distinguishes these models because
H_II,+≠H_II,−. Observing E instead would change the information contract.
In particular this is not a claim that I-noise injection is always useless
when E is also observed: proportional manipulation of a known entire I
diffusion can sometimes be combined with the known baseline spectrum to
isolate a virtual E-noise spectrum.


# Part II. A bounded biological class and exact finite-trial risks

## 1. The bounded class is fixed before the noise strength changes

Retain the base four-population drift `A0`, the two visible coordinates, original inhibitory actuator `e2`, and unit background diffusion from §§5 and 11 of the preserved baseline document [B0]. Write


$$
A_0=\begin{pmatrix}0&-2&-1&-2\\2&-4&-1&-1\\1&-1&-4&-1\\2&-1&-1&-4\end{pmatrix},\quad
v_h=(1,-1)^T,\quad r(t)=1+12t-2t^2,
$$



$$
L_t=I_2+(r(t)^{-1/2}-1)v_hv_h^T/2,
\quad T_t=\operatorname{diag}(I_2,L_t)
\begin{pmatrix}I_2&0\\t v_he_1^T&I_2\end{pmatrix},
\quad A_t=T_tA_0T_t^{-1}.
$$


The parameter called `t` in this paragraph is a realization parameter; it is not experiment duration. Use the compact interval


$$
\mathcal T=[-2/51,2/27],\qquad a=-t\in\mathcal A=[-2/27,2/51].\tag{M1}
$$


The original derivation proves that every `A_t` has exactly the same complete visible stationary process law and original `e2` response. The following additional uniform bounds make the statistical experiment a **single bounded class**, with no hidden-rate divergence as the probe weakens.

**Lemma M1 (uniform biological, norm, and stability certificate).** For every `t` in (M1):

1. `A_t+I4` has strict Dale column signs, with the first column excitatory and the other three inhibitory.
2. `A_t` and its entire inhibitory principal block have spectral abscissa less than `-2`.
3. The Euclidean operator norm satisfies `||A_t||2 < 9`.
4. A positive equilibrium and positive external drive exist with the same visible equilibrium `(1,1)` and the same visible drive `(5,4)` for every `t`.

The same conclusions about Euclidean norm and stability hold after any hidden orthogonal coordinate change. Whenever that change preserves Dale signs and positive baseline/drive, it may be included in the statistical class: none of the response laws below depends on this hidden orientation.

**Proof.** Put `R=sqrt(r(t))`. The interval lies in `|t|≤2/27`, and `r` increases there, so


$$
37/51\le R\le37/27.\tag{M2}
$$


In hidden coordinates `w=(1,1)/sqrt(2)`, `z=(1,-1)/sqrt(2)`, the four drift blocks have the exact forms


$$
P_t=\begin{pmatrix}-t&-2\\2&-4\end{pmatrix},\quad
U_t=\begin{pmatrix}-3/\sqrt2&R/\sqrt2\\-\sqrt2&0\end{pmatrix},
$$



$$
V_t=\begin{pmatrix}3/\sqrt2&-\sqrt2\\(-1+6t-2t^2)/(\sqrt2 R)&-4t/(\sqrt2 R)\end{pmatrix},\quad
W_t=\begin{pmatrix}-5&0\\-3t/R&-3+t\end{pmatrix}.\tag{M3}
$$


Returning just the hidden coordinates to their original order, the first row of the upper-right block is `((-3+R)/2,(-3-R)/2)` and its second row is `(-1,-1)`, all strictly negative. Put `z_t=(-1+6t-2t²)/R`. The lower-left block has first column `((3+z_t)/2,(3-z_t)/2)` and second column `(-1-2t/R,-1+2t/R)`. The inequalities


$$
|z_t|\le\frac{1061\cdot51}{729\cdot37}<3,\quad
|2t/R|\le204/999<1
$$


give its strict signs. The lower-right block has diagonal entries `(-8+t∓3t/R)/2` and off-diagonal entries `(-2-t∓3t/R)/2`. Since


$$
|t|+3|t|/R\le2/27+306/999<2,
$$


its off-diagonals are negative and its diagonals remain negative after adding the unit leak. The visible block has the required signs because `1-t>0`.

Similarity gives `det(sI-A_t)=(s+3)((s+3)^3+2)`. Its roots have real parts at most `-3+2^(1/3)/2<-2`. The inhibitory characteristic polynomial is `(s+3)(s+6)(s+3-t)`, so all its roots are below `-2` as well.

Adding the squares in (M3) gives


$$
\|A_t\|_F^2=
\frac{3(24+284t-35t^2)}{1+12t-2t^2},\qquad
81-\|A_t\|_F^2=
\frac{9+120t-57t^2}{1+12t-2t^2}>0.\tag{M4}
$$


For the last inequality the numerator is increasing on (M1) and its value at `-2/51` is positive. The operator norm is no greater than the Frobenius norm.

Take the base equilibrium `r0=(1,1,1,1)^T` and drive `h0=-A0 r0=(5,4,5,4)^T`. Then `r_t=T_t r0`, `h_t=T_t h0` satisfy `-A_t r_t=h_t`. Their hidden equilibrium entries are `1±t/R>0`; their hidden drive entries are `(9±(1+10t)/R)/2>0`, since `(1+10|t|)/R≤(47/27)(51/37)<9`. Their visible entries are unchanged. Orthogonal conjugation preserves Euclidean norm and eigenvalues. QED.

This lemma does not turn an OU fluctuation into a globally nonnegative rate process; positivity refers to the active deterministic working point, exactly as in the baseline manuscript.

## 2. A finite experiment, with and without the probe record

Every trial is freshly and independently initialized in its unforced stationary state under the unknown member of (M1). Background Brownian paths and all probe randomizations are independent across trials. A duration of `T=1` is fixed in advance. An independent standard normal random number `Z` supplies a constant additive E input `u(s)=epsilon Z` for `0≤s≤1`. This is a random constant pulse, not white-noise injection. Its expected squared input energy per trial is `epsilon²` in these time units. The drift, background diffusion, and operating point do not change.

Only the final excitatory fluctuation `Y` is used. In the unrecorded protocol the scalar `Z` is discarded. In the recorded protocol the same `Z` is retained. These are two data contracts on the same biological class and the same physical random input.

By variation of constants and equality of the baseline visible process laws,


$$
Y=\epsilon g_a Z+\xi,\qquad
\xi\sim N(0,v),\quad v=1539/3103,\quad \xi\perp Z,\tag{M5}
$$



$$
g_a=\int_0^1 e_1^T e^{A_t s}e_1\,ds=g_0+a k.
\tag{M6}
$$


Indeed the already established E response is


$$
H_a(s)=\frac{(s+6)(s+3+a)}{(s+3)^3+2}=H_0(s)+a K(s),
\quad K(s)=\frac{s+6}{(s+3)^3+2}.
$$


Integrating its inverse Laplace transform proves (M6). The accompanying exact-arithmetic certificate proves the following strict rational enclosures; the decimals are convenient rational interval endpoints, not the basis of the proof:


$$
0.570499365478591< g_0<0.570499365478594,
$$


$$
0.150871926251407< k<0.150871926251411,
$$


$$
0.559323667237745< g_{-2/27}<0.559323667237749,
\quad
0.576415911606096< g_{2/51}<0.576415911606101.\tag{M7}
$$


In particular `k>0` and `g_a>0` throughout the whole compact biological class. Let `G=g_{2/51}`. All constants `A_t`, `v`, `g0`, `k`, `G`, the norm bound `9`, and the stability margin `2` are fixed independently of `epsilon` and the number of trials.

The certificate sums `sum_{j=0}^{64} (A^j)11/(j+1)!` exactly over the rationals for the two rational endpoint matrices. Since `||A||2<9`, its omitted tail in absolute value is bounded by


$$
R_{64}=\frac{9^{65}}{66!}\frac1{1-9/67}
<2.252\times10^{-31}.\tag{M8}
$$


The exact transfer identity then recovers `k` and `g0` from the endpoint gains. No numerical matrix exponential is needed for the certificate.

## 3. Composite ISN labels and exact minimax risk

Fix `0< gamma≤2/51`. The unknown excitatory growth parameter satisfies one of


$$
\mathcal A_-=[-2/27,-\gamma],\qquad
\mathcal A_+=[\gamma,2/51].\tag{M9}
$$


Members of the first set are strictly non-ISN and members of the second are ISN; the zero-margin region is excluded explicitly. All other coordinates in the compatible biological class are nuisance realizations that do not change (M5). Define minimax risk as the infimum, over all measurable randomized label rules using the stated data, of the largest error probability over (M9). This is a minimax statement on the **known reference equivalence class (M1)**. It is not an upper bound for all unknown stable drifts with norm less than `9`.

### Theorem M2: exact unrecorded minimax risk

Let `n≥1`, `epsilon>0`,


$$
w_\pm=v+\epsilon^2(g_0\pm\gamma k)^2,
$$


and let `F_n` be the continuous CDF of a chi-squared random variable with `n` degrees of freedom. There is a unique `c_n>0` satisfying


$$
F_n(c_n/w_+)+F_n(c_n/w_-)=1.\tag{M10}
$$


The unrecorded minimax rule declares ISN exactly when `sum_i Y_i²>c_n`, and its exact risk is


$$
R_U(n,\epsilon,\gamma)=F_n(c_n/w_+)
=1-F_n(c_n/w_-).\tag{M11}
$$


**Proof.** In the unrecorded protocol `Y∼N(0,w_a)`, with `w_a=v+epsilon²(g0+a k)²` strictly increasing in `a`. Thus, for any energy threshold, the largest false-ISN probability in `A-` is at `-gamma` and the largest missed-ISN probability in `A+` is at `+gamma`. At these boundaries the likelihood ratio is a strictly increasing function of `sum Y_i²`. The Neyman–Pearson inequality follows directly by integrating `(phi-phi_threshold)(p_+-lambda p_-)`: among tests with no larger false-ISN probability than a given threshold, that threshold has the smallest missed-ISN probability. Consequently a minimax rule can be taken to be such a threshold. Its two boundary errors vary continuously and strictly in opposite directions, from `(1,0)` to `(0,1)`, and equalize uniquely at (M10). Their common value minimizes their maximum. Since both boundary points are genuine members of the model class, this threshold also attains the lower bound for the composite problem. QED.

### Theorem M3: exact perfectly recorded minimax risk

Let `T_n` be a Student t random variable with `n` degrees of freedom. The perfectly recorded minimax rule declares ISN when


$$
\sum_{i=1}^n Z_i(Y_i-\epsilon g_0Z_i)>0,
\tag{M12}
$$


and its exact risk is


$$
R_R(n,\epsilon,\gamma)=
\Pr\{T_n\le-\epsilon\gamma k\sqrt{n/v}\}.
\tag{M13}
$$


**Proof.** Conditional on the probe vector, put `W=sum Z_i²>0`. The statistic in (M12) is normal with mean `epsilon a k W` and variance `v W`. Its error is at most `Phi(-epsilon gamma k sqrt(W/v))`, with equality at both boundary models. The likelihood ratio of the boundary pair is precisely a positive constant times (M12), so this equal-error test minimizes the average boundary error and hence gives a minimax lower bound attained throughout the composite class. Averaging over `W∼chi²_n` and introducing an independent `Z0∼N(0,1)` gives


$$
E\Phi(-\epsilon\gamma k\sqrt{W/v})
=\Pr\{Z_0/\sqrt{W/n}\le-\epsilon\gamma k\sqrt{n/v}\},
$$


which is (M13). QED.

For `epsilon=0` both experiments have risk `1/2`. No scalar amplitude can be inferred from a discarded record by a hidden substitution in (M12).

## 4. Matched finite-trial sample complexity

For the two boundary distributions, write `rho_U` and `rho_R` for their one-trial Hellinger affinities `int sqrt(p_- p_+)` and `h=-log rho`. Direct Gaussian integration gives


$$
\rho_U=\left(\frac{2\sqrt{w_-w_+}}{w_-+w_+}\right)^{1/2},
\quad
h_U=-\frac14\log\left(1-
\frac{4\epsilon^4\gamma^2g_0^2k^2}
{[v+\epsilon^2(g_0^2+\gamma^2k^2)]^2}\right),\tag{M14}
$$



$$
\rho_R=\left(1+\epsilon^2\gamma^2k^2/v\right)^{-1/2},
\quad h_R=\tfrac12\log(1+\epsilon^2\gamma^2k^2/v).\tag{M15}
$$


For clarity, (M15) follows by first conditioning on `Z`: the affinity of the two equal-variance conditional normals is `exp(-epsilon²gamma²k² Z²/(2v))`, whose expectation is the displayed expression.

**Theorem M4 (same-class matching lower and upper bounds).** For either protocol, its composite minimax risk obeys


$$
\frac14e^{-2nh}\le R(n)\le e^{-nh}.\tag{M16}
$$


Consequently, for any `0< alpha<1/4`, the smallest integer `n_alpha` with risk at most `alpha` satisfies


$$
\frac{\log(1/(4\alpha))}{2h}\le n_\alpha
\le\left\lceil\frac{\log(1/\alpha)}h\right\rceil.\tag{M17}
$$


Under the explicit weak-input contract `epsilon² G²≤v`, let


$$
J_U=\epsilon^4\gamma^2g_0^2k^2/v^2,
\qquad J_R=\epsilon^2\gamma^2k^2/v.
$$


Then


$$
J_U/4\le h_U\le4J_U/3,
\qquad J_R/4\le h_R\le J_R/2.\tag{M18}
$$


Thus the uniform, explicitly matched bounds are


$$
\frac{3}{8J_U}\log\frac1{4\alpha}
\le n_{U,\alpha}\le
\left\lceil\frac4{J_U}\log\frac1\alpha\right\rceil,
$$



$$
\frac1{J_R}\log\frac1{4\alpha}
\le n_{R,\alpha}\le
\left\lceil\frac4{J_R}\log\frac1\alpha\right\rceil.\tag{M19}
$$


In particular, for `0< alpha≤1/8`, `0< gamma≤2/51`, and `epsilon²G²≤v`, the sample complexities are respectively


$$
\Theta\!\left(\frac{v^2}{\epsilon^4\gamma^2g_0^2k^2}
\log\frac1\alpha\right),\qquad
\Theta\!\left(\frac{v}{\epsilon^2\gamma^2k^2}
\log\frac1\alpha\right),\tag{M20}
$$


with universal multiplicative constants apart from the stated fixed experiment constants. This is a finite-trial theorem, not just a Fisher-information expansion.

**Proof.** For any pair of probability densities with affinity `rho`, the equal-prior Bayes error is `(1-TV)/2`. Cauchy–Schwarz gives `TV≤sqrt(1-rho²)`, so this error is at least `rho²/4`. Conversely, the sum of errors of the likelihood-ratio test is `int min(p_-,p_+)≤rho`. Affinity tensorizes over independent trials. The minimax boundary lower bound and the threshold tests from M2/M3 extend these bounds to the composite class; the error sum bounds each boundary error, and an LR threshold's errors are still maximal at the boundary. This proves (M16) and then (M17).

For (M18), put `D=v+epsilon²(g0²+gamma²k²)` and `r=2epsilon²gamma g0 k/D`. The weak-input condition and positivity of `g0±gamma k` imply `v≤D≤2v` and `0≤r≤1/2`. Therefore `J_U≤r²≤4J_U`, while `r²/4≤-log(1-r²)/4≤r²/3`. Also `0≤J_R≤1` and `J_R/2≤log(1+J_R)≤J_R`. Substitute into (M14)–(M15), and then (M17). QED.

The exponents four and two describe how recording an otherwise identical weak random input changes information about the label. Gaussian mean-versus-covariance information scaling, Neyman–Pearson testing, Hellinger tensorization, and Student distributions are standard tools; the new work here is their exact same-class, bounded biological realization and matched operational statement, not a new Gaussian-testing principle.

## 5. Optional bounded baseline uncertainty and limitations

If the background diffusion is multiplied by a known factor `L>0`, all original visible equivalences still hold and (M5) has `v=L(1539/3103)`. Every theorem above remains valid with this `v`; all drift norm and stability bounds remain unchanged. Thus a finite sample guarantee over all background intensities requires a background-noise bound: for fixed `n`, `epsilon`, and `gamma`, letting `L` tend to infinity makes both protocol risks tend to `1/2`. This corollary alone does not provide a finite-sample estimator of an unknown `L`.

The independent-trial reset is substantive. Replacing these trials by adjacent time samples from one stationary trajectory does not preserve the product law and is not justified by this note. The background variance is known from the exact reference class. Unknown drift changes, logger precision, general unknown baselines, unknown filtering, spike observations, and arbitrary hidden order are not silently included. Logger error may be analyzed by a separately specified experiment. The upper bounds in M19 concern precisely the reference class M1/M9; the subclass can provide lower bounds in larger classes, but its upper bound does not transfer to them.


# Part III. Imperfect input records and waveform design

## L1. One explicitly specified trial

Let a trial use a scalar random probe amplitude `U = epsilon Z`, with `Z` standard normal. The recorded output under label `j in {0,1}` is


$$
Y_j=g_jU+\xi,\qquad W=U+\tau R,
$$


where `xi ~ N(0,v)`, `R ~ N(0,1)`, `v>0`, `epsilon>0`, `tau>=0`, and `Z,xi,R` are independent. The real gains `g_0,g_1` are fixed and distinct. The amplitude recorder is independent of the background and is the same under both hypotheses. All trials are independent, including their initial stationary background states. This is an expected-energy Gaussian input budget, not a peak-amplitude restriction.

Put


$$
s^2=\epsilon^2+\tau^2,\quad
\lambda=\frac{\epsilon^2}{s^2},\quad b=1-\lambda,
\quad w_j=v+g_j^2\epsilon^2b.
$$


The joint covariance of `(Y_j,W)` is


$$
\Sigma_j=\begin{pmatrix}
v+g_j^2\epsilon^2&g_j\epsilon^2\\
g_j\epsilon^2&s^2
\end{pmatrix}.
$$


Its determinant is `v s^2 + g_j^2 epsilon^2 tau^2 > 0`. Conditioning gives


$$
W\sim N(0,s^2),\qquad
Y_j\mid W\sim N(g_j\lambda W,w_j).
\tag{L1}
$$


The no-recorder protocol is the marginal law of `Y_j`. It is also the limit `tau -> infinity` of the information formula; an infinite-variance random variable itself is not part of a probability model.

## L2. Exact affinity and finite-sample testing bounds

Write `rho(P,Q)=int sqrt(pq)` for the Hellinger affinity, and `h=-log rho` for its information. Define `Delta=g_1-g_0` and `D=g_1^2-g_0^2`. Then the joint laws satisfy


$$
\rho=\left(\frac{2\sqrt{w_0w_1}}{w_0+w_1}\right)^{1/2}
\left(1+\frac{\Delta^2\epsilon^4}{2s^2(w_0+w_1)}\right)^{-1/2}.
\tag{L2}
$$


Equivalently, for


$$
t=\frac{D\epsilon^2b}{w_0+w_1},\qquad
x=\frac{\Delta^2\epsilon^2\lambda}{2(w_0+w_1)},
$$



$$
h=-\tfrac14\log(1-t^2)+\tfrac12\log(1+x).
\tag{L3}
$$


**Proof.** The affinity of two scalar normal densities with variances `w_0,w_1` and respective means `m_0,m_1` is


$$
\left(\frac{2\sqrt{w_0w_1}}{w_0+w_1}\right)^{1/2}
\exp\left(-\frac{(m_1-m_0)^2}{4(w_0+w_1)}\right).
$$


This follows by completing the square in the product of the square-root densities. Apply it conditionally in (L1), then use
`E exp(-c W^2)=(1+2cs^2)^(-1/2)` for `c>=0`. This proves (L2); using `(w_0+w_1)^2-4w_0w_1=(w_1-w_0)^2` proves (L3). No asymptotic approximation has been used.

For `N` independent trials let


$$
R_N=\inf_\phi\max\{P_0^{\otimes N}(\phi=1),P_1^{\otimes N}(\phi=0)\},
$$


allowing randomized tests. Then


$$
\frac14e^{-2Nh}\le R_N\le e^{-Nh}.
\tag{L4}
$$


**Proof.** Equal-prior Bayes risk is `(1-TV)/2` and is a lower bound for maximum-error minimax risk. Cauchy-Schwarz applied to `(sqrt p-sqrt q)(sqrt p+sqrt q)` gives `TV<=sqrt(1-rho^2)`; thus Bayes risk is at least `rho^2/4`. Affinity tensorizes. For the likelihood-ratio test, the sum of errors is `int min(p,q)<=int sqrt(pq)=rho`; each error is at most their sum. These arguments prove both bounds in (L4).

For a target error `0< alpha<1/4`, a necessary condition is
`N >= log(1/(4 alpha))/(2h)`, and `N >= log(1/alpha)/h` is sufficient. These are matching bounds up to universal constants for this specified pair experiment. A pair contained in a broader class supplies its lower bound, but not a uniform upper bound for that broader class.

## L3. Uniform recording-precision crossover

Set `G=max(|g_0|,|g_1|)` and assume `epsilon^2 G^2 <= v`. Define


$$
J=\frac{\Delta^2\epsilon^2\lambda}{v}
+\frac{D^2\epsilon^4b^2}{v^2}.
\tag{L5}
$$


Then, uniformly for every `tau>=0`,


$$
\frac{J}{64}\le h\le\frac{J}{8}.
\tag{L6}
$$


**Proof.** We have `v<=w_j<=2v`, hence `2v<=w_0+w_1<=4v`. Consequently `|t|<=1/2`, `0<=x<=1`,


$$
\frac{D^2\epsilon^4b^2}{16v^2}\le t^2\le
\frac{D^2\epsilon^4b^2}{4v^2},\qquad
\frac{\Delta^2\epsilon^2\lambda}{8v}\le x\le
\frac{\Delta^2\epsilon^2\lambda}{4v}.
$$


For `0<=z<=1/4`, `z<=-log(1-z)<=4z/3`; for `0<=x<=1`, `x/2<=log(1+x)<=x`. Substitute in (L3) to obtain the stronger bounds


$$
\frac{\Delta^2\epsilon^2\lambda}{32v}
+\frac{D^2\epsilon^4b^2}{64v^2}
\le h\le
\frac{\Delta^2\epsilon^2\lambda}{8v}
+\frac{D^2\epsilon^4b^2}{12v^2}.
$$


These imply (L6).

When `D != 0` and `v,g_0,g_1` are fixed, the following follow directly:

* No input record: `h` has order `epsilon^4`, so fixed-error sample size has order `epsilon^-4`.
* Perfect input record: `h=(1/2)log(1+Delta^2 epsilon^2/(4v))`, so sample size has order `epsilon^-2`.
* `tau=c epsilon^beta`, `c>0`, `0<=beta<1`: `h` has order `epsilon^(4-2 beta)`.
* `beta>=1`: `h` has order `epsilon^2`.

Thus a recorder with fixed nonzero absolute noise does not restore the quadratic weak-input rate as the probe vanishes. It must improve on the scale of the probe amplitude to obtain that endpoint. The power law is an information bound in the stated experiment, not a claim about all recording technologies. If `D=0`, the unrecorded marginal laws coincide exactly; every finite-noise recorder still distinguishes the pair because `Delta != 0`.

## L4. A baseline-calibration boundary

This is a separate nuisance-parameter contract. Suppose no amplitude is recorded, no baseline-only trials are supplied, and the unknown variance may be any `v in [v_min,v_max]`, with `0< v_min<=v_max`. Suppose `g_1^2>g_0^2`. The observable variance intervals are


$$
I_j=[v_{\min}+\epsilon^2g_j^2,\ v_{\max}+\epsilon^2g_j^2].
$$


They intersect exactly when


$$
\epsilon^2(g_1^2-g_0^2)\le v_{\max}-v_{\min}.
\tag{L7}
$$


If (L7) holds, choose a common variance in the intersection and the corresponding nuisance values under the two labels. The distributions then coincide for every `N`, and maximum-error minimax risk is exactly `1/2`. If the inequality is reversed, the two compact variance intervals are separated, and the sample second moment consistently separates them, uniformly over the intervals (for example by the exact scaled chi-square law and a fixed midpoint threshold).

With a finite-noise independent input record, the covariance `Cov(Y_j,W)=epsilon^2 g_j` differs between labels regardless of the nuisance variance. The joint families are identifiable even when (L7) holds. This conclusion requires the stipulated independence of recording noise; correlated recording noise would change the covariance equation.

## L5. Exact Fisher information and a controlled weak-input approximation

Let `g=g(a)` be differentiable. In one joint trial, the exact Fisher information in `a` is


$$
\mathcal I_a=g'(a)^2\left[
\frac{\epsilon^2\lambda}{w(a)}+
\frac{2g(a)^2\epsilon^4b^2}{w(a)^2}\right],\quad
w(a)=v+g(a)^2\epsilon^2b.
\tag{L8}
$$


**Proof.** Differentiate the conditional normal log density in (L1). The mean-score and variance-score are orthogonal because the centered normal third moment vanishes. Their variances are `(g'(a) lambda)^2 E[W^2]/w` and `(w'(a))^2/(2w^2)` respectively. Here `E[W^2]=s^2`, `w'=2gg' epsilon^2b`, and `lambda^2s^2=epsilon^2lambda`. This yields (L8). This is an exact information identity; a Cramer-Rao inequality or asymptotic efficiency claim is not needed.

For a real Hilbert-space waveform `u` with `||u||<=1`, suppose an established transfer calculation gives `g(a)=< h,u>+a< k,u>`. At `a=0`, define


$$
A_*=\epsilon^2\lambda/v,\quad
B_*=2\epsilon^4b^2/v^2,\quad
F(u)=\langle k,u\rangle^2
\left(A_*+B_*\langle h,u\rangle^2\right).
\tag{L9}
$$


For `delta=epsilon^2||h||^2/v`, uniformly over the waveform ball,


$$
(1+\delta)^{-2}F(u)\le\mathcal I_a(u)\le F(u).
\tag{L10}
$$


Indeed `v<=w<=v(1+delta)` and each denominator in (L8) is bounded accordingly. Therefore a maximizer of `F` achieves at least `(1+delta)^(-2)` times the largest exact Fisher information. This is a finite-input approximation guarantee. We do not call a maximizer of `F` an exact finite-input optimum.

## L6. Complete two-dimensional solution for the leading waveform design

Assume `h,k` are nonzero and `A_*,B_*>=0` are not both zero. Only the span of `h,k` is needed. If `B_*=0`, `u=+/-k/||k||` maximizes (L9). If `B_*>0`, replace `h` by its negative if necessary so that


$$
c=\frac{|\langle h,k\rangle|}{\|h\|\|k\|}\in[0,1],\quad
\theta=\arccos c,\quad B_0=B_*\|h\|^2.
$$


For `0< c<1`, let `e_1=k/||k||` and write `h/||h||=c e_1+s e_2`, `s=sqrt(1-c^2)`. The maximizing direction, up to overall sign, is


$$
u=\cos t\,e_1+\sin t\,e_2,\qquad 0< t\le\theta/2.
\tag{L11}
$$


Its `z=tan t` is the unique positive root of


$$
(A_*+B_0s^2)z^3+3B_0csz^2
+(A_*+B_0(2c^2-s^2))z-B_0cs=0.
\tag{L12}
$$


At `A_*=0` the solution is the bisector `t=theta/2`; as `A_*/B_0` increases, `t` decreases continuously toward zero. If `c=1`, the two vectors are aligned and `u=+/-e_1` is optimal. If `c=0`, the complete solution is


$$
|\langle u,e_1\rangle|^2=
\begin{cases}
1,&A_*\ge B_0,\\
(A_*+B_0)/(2B_0),&0\le A_*< B_0,
\end{cases}
\tag{L13}
$$


with the remaining norm in the `h` direction; either relative sign is optimal. Thus an actual threshold in leading design occurs in the orthogonal case, whereas the nonorthogonal case has a continuous interpolation.

**Proof.** Projection to `span{h,k}` keeps the two inner products unchanged and does not increase norm; normalization increases the nonnegative quadratic and quartic terms whenever the objective is positive. A maximum is positive, so it has norm one and lies in that span. In the acute coordinate choice the signs of the two coordinates can be aligned without decreasing the objective. The remaining objective, after dropping `||k||^2`, is


$$
f(t)=\cos^2t\,[A_*+B_0\cos^2(\theta-t)].
$$


It decreases for `t>theta`, and its stationary equation on `[0,theta]` is


$$
A_*\sin t=B_0\cos(\theta-t)\sin(\theta-2t).
\tag{L14}
$$


For `0< c<1`, the derivative is positive at zero and nonpositive at `theta/2`; it is strictly negative on `(theta/2,theta]`. Replacing `tan t` by `z` in (L14) gives (L12). The polynomial has positive leading coefficient, positive quadratic coefficient, a linear coefficient of either sign, and a negative constant. Its coefficient sequence has exactly one sign change, so Descartes' rule gives exactly one positive root; existence also follows from the intermediate value theorem. The root lies in `(0,tan(theta/2)]`. At a positive root the polynomial derivative is positive: substituting its own root equation gives `P'(z)=2(A_*+B_0s^2)z^2+3B_0csz+B_0cs/z>0`. Since `partial P/partial A_*=z(1+z^2)>0`, implicit differentiation shows the root strictly decreases with `A_*` when `B_0` is fixed. The endpoint statements follow by (L14). For `c=0`, put `x=cos^2t`; the objective is `A_*x+B_0x(1-x)`, whose concave maximum on `[0,1]` is (L13). The aligned case is immediate.

The no-recorder maximum is the familiar rank-two product formula
`max |< h,u>< k,u>|=(||h||||k||+|< h,k>|)/2`; the perfect-recorder endpoint has `max |< k,u>|=||k||` and hence `max F=A_*||k||^2`. These are endpoint tools, not claimed new principles. The scientifically testable conclusion is that the available recording accuracy changes which waveform is optimal under the same specified input budget, with the controlled approximation (L10).

## L7. Matching bounds for the entire bounded reference class with an imperfect record

Use exactly the independently certified biological class and fixed pulse in M1-M9: `a in [-2/27,2/51]`, `g_a=g_0+a k>0`, `k>0`, `v=1539/3103`, all full and inhibitory stability margins greater than `2`, and all drift norms less than `9`. Add only the recorder `W=epsilon Z+tau R` to the same trial. Fix `0< gamma<=2/51` and the two composite labels in M9. Write `n_alpha` for the smallest number of independent trials attaining worst-case error at most `alpha`. Assume `epsilon^2 G^2<=v`, where `G=g_{2/51}`. Define


$$
J_C=\frac{\epsilon^4\gamma^2k^2}{v(\epsilon^2+\tau^2)},\qquad
J_U=\frac{\epsilon^4\gamma^2g_0^2k^2}{v^2},\qquad K=J_C+J_U.
\tag{L15}
$$


For every `tau>=0` and `0< alpha<1/4`,


$$
\frac{\log(1/(4\alpha))}{4K}
\le n_\alpha\le
\left\lceil\frac{64}{K}\log\frac4\alpha\right\rceil.
\tag{L16}
$$


The same conclusion applies without a recorder by setting `J_C=0` and using the unrecorded experiment; it is not necessary to define an infinite-variance recorder. Consequently, for `alpha<=1/8`, the order `K^{-1} log(1/alpha)` is uniform in the label margin, probe strength and recording accuracy subject to the explicit weak-input condition. Both bounds now concern the **same whole bounded reference class**, not merely a pair. They still do not give an upper bound for arbitrary unknown drifts outside that class.

**Proof of the upper bound.** One available rule ignores the recorder and uses M2. M18-M19 show that
`n >= (4/J_U) log(1/alpha)` is sufficient. The second rule declares ISN when


$$
\frac1n\sum_{i=1}^n Y_iW_i>\epsilon^2 g_0.
\tag{L17}
$$


Its expectation is `epsilon^2 g_a`, so the distance from the threshold is at least `epsilon^2 gamma k` on either composite hypothesis. This statement is unaffected by `tau`.

Here is a direct concentration proof with constants. Put `X_i=Y_i/sqrt(2v)` and `Z_i'=W_i/s`, where `s=sqrt(epsilon^2+tau^2)`. Then `Var X_i<=1`, `Var Z_i'=1`. Both `X_i+Z_i'` and `X_i-Z_i'` are centered Gaussian, with respective variances `sigma_+^2,sigma_-^2`, and `sigma_+^2+sigma_-^2<=4`. If a variance is zero, its squared sum is deterministic. Otherwise, its normalized squared sum is chi-squared with `n` degrees of freedom. For any `q>0`,


$$
\Pr\left(\left|\frac1n\sum V_i^2-\sigma^2\right|>
2\sigma^2\left(\sqrt{q/n}+q/n\right)\right)\le2e^{-q}.
\tag{L18}
$$


For completeness, if `Q` is chi-squared with `n` degrees of freedom, its centered log moment-generating function is `n[-t-(1/2)log(1-2t)]`. For `0< t<1/2` this is at most `nt^2/(1-2t)` by the power series. Markov's inequality with `t=sqrt(q)/(sqrt(n)+2sqrt(q))` gives `Pr(Q-n>2sqrt(nq)+2q)<=exp(-q)`. For negative `t`, the centered log generating function is at most `nt^2`; use `t=-sqrt(q/n)` to obtain `Pr(n-Q>2sqrt(nq))<=exp(-q)`. Together they prove (L18).

Apply (L18) to both signs and use `XZ'=((X+Z')^2-(X-Z')^2)/4`. With probability at least `1-4exp(-q)`,


$$
\left|\frac1n\sum Y_iW_i-\epsilon^2g_a\right|
\le2\sqrt{2v}\,s\left(\sqrt{q/n}+q/n\right).
\tag{L19}
$$


Set `d=epsilon^2 gamma k/(2 sqrt(2v) s)`. Since `s>=epsilon` and `gamma k< G`, the weak-input assumption gives `d<=1/(2sqrt(2))`. If `n>=4q/d^2=32q/J_C`, both `sqrt(q/n)<=d/2` and `q/n<=d/2`. Thus (L19) is at most the threshold separation. Gaussian continuity makes the probability of equality at a fixed nontrivial threshold zero, so (L17) has error at most `4exp(-q)` uniformly over the class. Take `q=log(4/alpha)`.

Use whichever of these two certified rules requires fewer samples. Since `max(J_C,J_U)>=K/2`, the upper bound in (L16) follows. Selection of the rule uses only the known experiment constants, not the unknown label or gain.

**Proof of the lower bound.** The two models `a=+gamma` and `a=-gamma` belong to the very same class. For this pair, the quantity in (L5) is


$$
J=4J_C+16J_U b^2\le16K.
$$


The weak-input hypothesis holds at these endpoints, so (L6) gives `h<=2K`. Every composite rule must solve this pair. The lower bound in (L4) implies `n_alpha>=log(1/(4alpha))/(2h)>=log(1/(4alpha))/(4K)`, proving (L16).

The exact joint affinity (L2) is sharper than the constants in (L16). The theorem is a uniform rate result; it does not claim an exact minimax risk for every intermediate `tau`. The exact endpoint risks remain M11 and M13.

## Boundaries to retain

All finite-sample statements refer to independent repeated trials, fixed observation time, known candidate transfer structure, known probe variance, and a Gaussian linear operating point. A single correlated long record is a different experiment. An unknown operating-point shift, correlated recorder noise, unspecified baseline variance, finite bandwidth, arbitrary unknown hidden drift, nonlinear/spiking responses, or peak-bounded inputs require separate hypotheses. Original fixed-input observational equivalence is preserved: every gain distinction in this section uses the newly added E probe, not the old inhibitory input.

# Appendix A. The inherited realization prerequisite and its proof

The following general statement and proof are reproduced from [B0], with their original local section and equation labels retained. The scalar-neural specialization of [B0] is not imposed on this general linear prerequisite.

### 2.1 Linear stochastic experiment

Let $p\ge1$ coordinates be visible and $h\ge1$ coordinates hidden. Partition


$$
A=\begin{pmatrix}P&U\\V&W\end{pmatrix},\qquad
 B=\binom{B_o}{0},\qquad
 C=(I_p\ \ 0),\qquad
 D=\operatorname{diag}(D_o,D_h),                 \tag{2.1}
$$


where $D_o,D_h$ are fixed known positive diagonal matrices. The experiment is


$$
dX(t)=(AX(t)+Bu(t))\,dt+D^{1/2}d\mathcal W(t),
 \qquad Y(t)=CX(t).                              \tag{2.2}
$$


Here $\mathcal W$ is standard Brownian motion. The notation $W$ in (2.1) denotes a drift block, not the Brownian motion. Every compared model has the same $p,h,B,C,D$.

Assume that $A$ is Hurwitz, $(A,B)$ is controllable, and $(C,A)$ is observable. We call the latter two properties deterministic minimality. We do not replace them by a claim about the globally minimum order of a stochastic spectral factor.

The stationary covariance $\Sigma$ is the unique positive-definite solution of


$$
A\Sigma+\Sigma A^T+D=0.                         \tag{2.3}
$$


The ideal data are the two complete matrix-valued functions


$$
K_A(t)=Ce^{At}B,\qquad
 \Gamma_A(t)=Ce^{At}\Sigma C^T,\qquad t\ge0.       \tag{2.4}
$$


Thus we include all impulse-response times and all stationary covariance lags. This is more information than a static susceptibility, a paradoxical-response sign, or equal-time covariance. Negative covariance lags follow by transposition. Stationary output processes are Gaussian and continuous, so $\Gamma_A$ determines their finite-dimensional distributions and continuous-path law.

For a deterministic locally integrable input on a finite time interval, starting from the unforced stationary state,


$$
Y(t)=\eta(t)+\int_0^tK_A(t-s)u(s)\,ds,           \tag{2.5}
$$


where $\eta$ has the unforced stationary visible law. Equality of $K,\Gamma$ therefore gives equality of the complete visible experiment for every such prescribed input.

The full state dimension is fixed in the classification theorem. The explicit indistinguishable pair later remains a valid impossibility example if a larger model class is allowed, but does not classify all higher-order alternatives.


## 3. Complete intervention-compatible equivalence class

Define


$$
Z=U^TD_o^{-1}B_o,\qquad
 X_H=HU^TD_o^{-1},                              \tag{3.1}
$$


and, for a symmetric $h\times h$ matrix $H$,


$$
R(H)=D_h-WH-HW^T-HU^TD_o^{-1}UH.               \tag{3.2}
$$


The covariance-equivalence construction underlying the next theorem is a specialization of [HYG17]. Preserving the fixed deterministic input imposes the additional annihilation condition $HZ=0$.

**Theorem 3.1 (exact compatible visible drifts).** Under the assumptions of Section 2.1, the complete set of visible drift blocks among models with the same $K,\Gamma,p,h,B,C,D$ and deterministic minimality is


$$
\mathcal P=
 \left\{
 P-UHU^TD_o^{-1}:
 H=H^T,\ HZ=0,\ R(H)>0
 \right\}.                                      \tag{3.3}
$$


For each admissible $H$, every choice of invertible $T$ satisfying


$$
TR(H)T^T=D_h                                    \tag{3.4}
$$


gives a compatible realization by


$$
S=\begin{pmatrix}I_p&0\\TX_H&T\end{pmatrix},
 \qquad A'=SAS^{-1}.                             \tag{3.5}
$$


Conversely, every compatible realization is of this form. One continuous choice, equal to the identity at $H=0$, is


$$
T(H)=D_h^{1/2}R(H)^{-1/2}.                       \tag{3.6}
$$


The set (3.3) is for the stated linear Gaussian class. Global biological inequality or sparsity constraints can reduce it. At a strictly interior Dale-compatible model, sufficiently small admissible $H$, with (3.6), preserve the strict signs.

### 3.1 Proof of necessity

Equality of the impulse kernels implies equality of all Markov parameters


$$
CA^kB=CA'^kB\qquad(k\ge0).
$$


A self-contained minimal-realization argument is useful. On the reachable span, map


$$
\sum_k A^kBb_k\ \longmapsto\ \sum_k A'^kBb_k.
$$


If the first sum is zero, applying $CA^j$ for every $j$ and using Markov equality shows that the second sum has zero output after every additional power of $A'$. Observability of the primed model makes that sum zero. Reversing the argument gives an invertible map $S$. Its definition implies


$$
A'=SAS^{-1},\qquad SB=B,\qquad CS=C.             \tag{3.7}
$$


Since $C=(I_p\ 0)$, the last condition forces


$$
S=\begin{pmatrix}I_p&0\\TX&T\end{pmatrix}
$$


for some invertible $T$ and some $X$.

Pull the primed stationary covariance back to the original coordinates and write


$$
E=S^{-1}\Sigma'S^{-T}-\Sigma.
$$


Equality of covariance kernels and $CS=C$ give


$$
Ce^{At}EC^T=0\qquad(t\ge0).
$$


Differentiating at zero yields $CA^kEC^T=0$ for every $k$. Observability gives $EC^T=0$. Since $E$ is symmetric, it must have the form


$$
E=\bar H:=\operatorname{diag}(0,H),\qquad H=H^T. \tag{3.8}
$$


Subtracting the Lyapunov equations in the original coordinates gives


$$
S^{-1}DS^{-T}=D-A\bar H-\bar H A^T.             \tag{3.9}
$$


Equivalently, $S(D-A\bar H-\bar H A^T)S^T=D$. The visible-hidden block of this identity is zero exactly when


$$
D_oX^T=UH.
$$


Hence $X=X_H$. Substituting this equality into the hidden block gives


$$
TR(H)T^T=D_h.
$$


In particular, $R(H)$ is positive definite. Finally, the input condition $SB=B$ implies


$$
X_HB_o=HU^TD_o^{-1}B_o=HZ=0.
$$


Direct block multiplication in (3.5) now yields


$$
P'=P-UHU^TD_o^{-1}.
$$


This proves necessity and includes every compatible minimal realization.

### 3.2 Proof of sufficiency and actual realization

Let $H=H^T$, $HZ=0$, and $R(H)>0$. Choose $T$ by (3.6), so that $TR(H)T^T=D_h$, and define $S,A'$ by (3.5). The construction gives $CS=C$, $SB=B$, and therefore $K_{A'}=K_A$.

Set


$$
\Sigma'=S(\Sigma+\bar H)S^T.                    \tag{3.10}
$$


The same block multiplication used above proves (3.9), so


$$
A'\Sigma'+\Sigma'A'^T+D=0.
$$


Because $A'$ is similar to the Hurwitz matrix $A$ and $D>0$, the stable Lyapunov equation has a unique positive-definite solution. Thus (3.10) is a genuine stationary covariance. No separate unproved condition $\Sigma+\bar H>0$ is required: it follows from this argument.

Using $\bar HC^T=0$ and $CS=C$,


$$
Ce^{A't}\Sigma'C^T
 =Ce^{At}(\Sigma+\bar H)C^T
 =Ce^{At}\Sigma C^T.
$$


Hence $\Gamma_{A'}=\Gamma_A$. Controllability and observability are preserved by the similarity and the preserved input/output maps. Equation (3.6) is continuous near $H=0$ and gives $T(0)=I_h$, $S(0)=I$.

Strict Dale signs, a Hurwitz inhibitory block, and positivity of a specified baseline and its external drive are open conditions. Therefore they persist for sufficiently small $H$ whenever they hold strictly at the reference model. This local conclusion does not preserve an arbitrarily prescribed pattern of zero edges. ∎

### 3.3 Scope and coordinate invariance

The theorem is exact rather than a tangent-space relaxation. The positivity condition $R(H)>0$ gives an actual same-noise stable realization for every displayed drift. Local use merely avoids crossing additional biological inequality boundaries.

Hidden coordinates are not observed, but the identification tests below are invariant under the allowed changes of hidden coordinates. In (3.5),


$$
U'=UT^{-1},\qquad
 Z'=T^{-T}Z,\qquad U'^Te_i=T^{-T}U^Te_i.          \tag{3.11}
$$


Thus membership of $U^Te_i$ in $\operatorname{col}Z$, and the relevant rank differences, do not depend on a particular hidden basis. Constructing a compatible realization from finite, noisy data remains an estimation problem not solved here.


# Appendix B. Exact background covariance for the fixed reference class

This appendix reproduces [B0, Appendix A]. Its equation labels (5.1), (5.8) and (5.9) refer to the protected companion [B0]; the base matrix (5.1) is also reproduced in Part II above.

## The inherited exact covariance certificate

For the unit-noise base matrix (5.1),


$$
\Sigma_0=
 \begin{pmatrix}
 1539/3103&352/3103&287/6206&352/3103\\
 352/3103&3383/18618&-93/6206&140/9309\\
 287/6206&-93/6206&447/3103&-93/6206\\
 352/3103&140/9309&-93/6206&3383/18618
 \end{pmatrix}.                                 \tag{A.1}
$$


Substitution verifies $A_0\Sigma_0+\Sigma_0A_0^T=-I_4$ using rational arithmetic. Positive definiteness also follows from stability and the integral formula


$$
\Sigma_0=\int_0^\infty e^{A_0t}e^{A_0^Tt}\,dt.
$$


For each rational witness, (5.9) supplies its exact covariance. The equality of the full lag functions follows algebraically, without truncating their Taylor series or sampling a finite set of lags.

The checks needed for the witnesses are all finite exact identities: similarity, preserved input and output maps, the noise identity (5.8), the Lyapunov equation, characteristic polynomials, controllability determinants, an observability minor, strict Dale signs, and positive baseline drives. The open-set and arbitrary-waveform results rely on the analytic proofs, not numerical simulations.


# References and preserved material

- [B0] *Global biological compatibility and noise-spectrum diagnostics for hidden inhibitory circuits*, complete preceding research manuscript, 29 November 2026. Preserved source SHA-256: `d3295a43e47c61c849ef5544f6acb020752a4610d339adfa91021cf1a9bbc450`. Companion: [complete companion A](#complete-companion-a-exact-realization-and-biological-compatibility). This is a research source, not an externally peer-reviewed publication.
- [HYG17] D. Hayden, Y. Yuan and J. Goncalves, *Network Identifiability from Intrinsic Noise*, IEEE Transactions on Automatic Control 62(8), 3717-3728 (2017). DOI: https://doi.org/10.1109/TAC.2016.2640219. Author version: https://arxiv.org/html/1310.0375v2.
- [SCV23] S. Shi, X. Cheng and P. M. J. Van den Hof, *Single Module Identifiability in Linear Dynamic Networks With Partial Excitation and Measurement*, IEEE Transactions on Automatic Control 68(1), 285-300 (2023). DOI: https://doi.org/10.1109/TAC.2021.3137787. The published version was accessed through its institutional repository.
- [CL24] W. Cao and A. Lindquist, *Spectral Factorization of Rank-Deficient Rational Densities*, SIAM Journal on Control and Optimization 62(1), 776-798 (2024). DOI: https://doi.org/10.1137/23M1546622. Author version: https://arxiv.org/pdf/2212.06990.
- [NR25] S. Noschese and L. Reichel, *Sensitivity of Perron and Fiedler Eigenpairs to Structural Perturbations of a Network* (2025). DOI: https://doi.org/10.1002/nla.70041. Author version: https://arxiv.org/html/2509.16024v1.
- [TS05] R. Tandra and A. Sahai, *Fundamental limits on detection in low SNR under noise uncertainty*, Wireless Networks, Communications and Mobile Computing (2005). DOI: https://doi.org/10.1109/WIRLES.2005.1549453. Author manuscript: https://people.eecs.berkeley.edu/~sahai/Papers/Rahul_WirelessCom05.pdf.
- [TS08] R. Tandra and A. Sahai, *SNR walls for signal detection*, IEEE Journal of Selected Topics in Signal Processing 2(1), 4-17 (2008). DOI: https://doi.org/10.1109/JSTSP.2007.914879.
- [HMRS11] H. Hjalmarsson, J. Martensson, C. R. Rojas and T. Soderstrom, *On the accuracy in errors-in-variables identification compared to prediction-error identification*, Automatica 47(12), 2704-2712 (2011). DOI: https://doi.org/10.1016/j.automatica.2011.09.002. Access in this review: publisher abstract, introduction and preview, not full proof audit.
- [AG08] J. C. Aguero and G. C. Goodwin, *Identifiability of errors in variables dynamic systems*, Automatica 44(2), 371-382 (2008). DOI: https://doi.org/10.1016/j.automatica.2007.06.011. Access in this review: publisher abstract and introduction preview.

The formula-based figures illustrate proven contracts, not measured neural data. Exact finite matrix and rational enclosure certificates accompany the proofs; they do not replace proofs of universal statements and do not constitute proof-assistant verification.
