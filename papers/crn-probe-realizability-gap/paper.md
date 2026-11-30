# Stationary Chemical Design under Finite Kinetic Resources

Sharp mixing crossovers and exact activity-dissipation frontiers

# Abstract

Thermodynamic concentration bounds do not determine whether a single kinetic design realizes a proposed composition, or how rapidly the resulting system relaxes. We study finite linear reaction networks with passive reversible edges and two opposed driven channels. After deriving exact stationary regions and finite-rate resource formulas, we establish an operational boundary law: for every fixed positively realizable concentration profile on any passive graph, the best total-variation mixing time at fixed jump activity diverges as $(K-r)^{-1}$ exactly when the equal-profile subgraph has a component unanchored to either driven terminal. Otherwise bounded mixing remains possible. For the original parallel-path family we resolve varying profiles uniformly: the optimal time has order $\max\{1,W/(K-r)\}$ divided by the activity budget, where $W=\sum_i\theta_i(1-\theta_i)$. We then determine the complete activity-dissipation frontier at a prescribed actual spectral relaxation rate for all heterogeneous positive designs of a complete-interior network at a midpoint target. An exact triangular decomposition permits a lossless symmetry reduction, yielding explicit budget-feasibility conditions, a change of optimality regime, and sharp attained versus limiting endpoints. Matching total-variation bounds establish a genuine waiting-time cost independently of spectral-gap heuristics. A common positive rate floor instead produces an earlier attainable boundary with nonzero optimal relaxation rate. The results distinguish stationary feasibility, physical traffic, channel-resolved entropy, and autonomous relaxation in precisely specified models.

# 1. Question, scope, and relationship to prior work

Thermodynamic bounds for linear and catalytic biochemical networks [1] and general chemical reaction networks [2] constrain stationary concentration ratios and monomials at fixed driving. Their use to exclude an incompatible topology is a necessary-condition argument. We do not interpret those results as a proof that arbitrary simultaneous probe-compatible data can be realized by one collection of positive kinetic constants. Our inverse question requires that common collection. Taking logarithms also makes the scope of the probes important: throughout the stationary-envelope part, compatibility means zero-sum monomial exponents, equivalently affine inequalities in log ratios. It does not include arbitrary affine inequalities in absolute log concentrations.

There are two distinct design questions. The first is whether a proposed composition is attainable with specified finite kinetic resources. Sections 2-10 determine this for a family with two driven terminal channels and passive paths, retain an explicit robust probe-compatible obstruction, and give target-dependent feasibility certificates. Pairwise blowtorch bounds [3], thermodynamic flux feasibility [4,5], nonconvex concentration-feasibility regions [6], and classical convex separation and circulation theory [L14] are prior foundations. The general dual and cut arguments are applications of those tools. Their breadth is not claimed as a new universal feasibility principle.

The second question is operational: after a time-independent device realizing a composition has been chosen, how long must one wait to approach that composition? The qualitative possibility of a speed cost near pseudoequilibrium saturation is established in molecular templating work [L16], and weakly coupled Markov chains have a substantial prior theory [L18]. Section 11 identifies which edges every allowed realization is forced to weaken, proves a fixed-profile graph criterion with matching all-design mixing bounds, and resolves the joint concentration-profile crossover for the original family. Its lower bounds are for actual total variation and its upper bounds are explicit positive-rate constructions.

Section 12 treats a different, sharper optimization on a complete passive-interior network at a midpoint target. It covers every heterogeneous positive realization of that target and derives the exact two-resource frontier at a required actual spectral rate. Reversible fastest-mixing optimization and symmetry reduction are established [B2004,B2009]; thermodynamic constraints on the real nonreversible spectrum are also known [KOI2024]. We use an exact quotient specific to this family before applying reversible variational methods. We do not assume convexity of a general nonreversible spectral objective, identify a symmetric comparison gap with the physical spectral gap, or identify a spectral rate with a mixing-time reciprocal.

Multiple controlled barriers and finite perturbations are likewise not new. The response bounds in [L03], the finite multiedge identities in [L05], current multilinearity in [L04,L09], higher-order fluctuation control in [L06], and first-passage response in [L07,L08] concern closely related kinetic questions. Fixed resource optimization of steady currents is developed in [MZB2026,YD2026]. The exact targets compared here are autonomous mixing of a prescribed stationary composition and the simultaneous traffic-entropy cost of a required full-system spectral rate. Those objectives and their complete quantified design classes must be distinguished from a derivative, an optimized current, or a first-passage sensitivity.

The networks have ideal dilute concentrations, fixed chemostats, and independent time-independent paired kinetic prefactors. The additional internal passive edges in Section 12 are physical reactions and their traffic is charged. No experiment, nonlinear stability theorem, unknown-topology reconstruction, or time-dependent optimal control is asserted. The initial stationary-geometry results concern arbitrary mass $M\gt 0$; the mixing and spectral sections normalize $M=1$ and state the conversion explicitly. The volume comparison uses the declared log-ratio coordinates and is not a coordinate-free prevalence or experimental error probability. Literature comparisons are limited to the inspected sources, with supplementary-material limits stated in Section 13.

## Reading map

The static model and exact region are in Sections 2-3. Sections 4-6 explain the strongest affine envelope and its robust failure to certify simultaneous realization. Sections 7-10 give finite-rate, dissipation, and general target certificates. Lemmas M1-M3 isolate the dynamical tools; Theorems M4-M5 give the general-graph dichotomy and uniform profile crossover. Theorems R1-R3 establish the exact spectral and resource representation; Theorem R4 supplies the complete two-budget feasibility conditions; R5-R7 describe optimal speed, physical mixing, and the distinct finite-box boundary.

# 2. A thermodynamically consistent linear family

Fix $d\geq1$, total internal concentration $M\gt 0$, and $K\gt 1$. Write $h=\log K$. Internal species are $A,B,C_1,\ldots,C_d$, with concentrations $a,b,z_1,\ldots,z_d$. Take equal internal standard chemical potentials and two maintained fuel/waste concentrations in ratio $K$. For each $i$ there are passive reversible reactions $A\rightleftharpoons C_i\rightleftharpoons B$, and two distinct driven reactions


$$
A+F\rightleftharpoons B+W,\qquad A+W\rightleftharpoons B+F.
$$


Absorb the positive waste concentration into the kinetic prefactors. The net fluxes are


$$
J=\alpha(Ka-b)+\beta(a-Kb),\qquad I_i=p_i(a-z_i),\qquad H_i=q_i(z_i-b),\tag{2.1}
$$


where $\alpha,\beta,p_i,q_i\gt 0$. Forward/backward rate ratios are respectively $K$, $K^{-1}$, and $1$ on the passive edges, so local detailed balance holds with the specified chemical potentials. The ODE is


$$
\dot a=-J-\sum_i I_i,\qquad \dot b=J+\sum_i H_i,\qquad \dot z_i=I_i-H_i.\tag{2.2}
$$


The sum of all internal concentrations is $M$. At fixed chemostats the dynamics is linear: the off-diagonal rates are positive on a connected bidirected graph, and the columns of its generator sum to zero. The graph is irreducible. For every fixed collection of positive rates, the invariant composition on a mass simplex is unique, strictly positive, and globally attracting.

For completeness, the last assertion follows without assuming reversibility. For any $t_0\gt 0$, the matrix exponential $P=\exp(t_0Q)$ is column stochastic with every entry positive: uniformization expresses it as a positively weighted sum of powers of a stochastic matrix with a positive diagonal, and graph connectivity supplies a path between each pair of vertices. Put $\varepsilon=\min_{ij}P_{ij}\gt 0$ and $N=d+2$. On zero-sum vectors, $P$ has $\ell^1$ contraction factor at most $1-N\varepsilon\lt 1$, by subtracting the matrix whose entries are all $\varepsilon$. The simplex map thus has one fixed point and its iterates converge geometrically. Commutation of the semigroup and uniqueness make this a fixed point for every time, hence a stationary composition. The stochastic semigroup is nonexpansive between successive multiples of $t_0$, proving global convergence. Positivity of $P$ makes the fixed point strictly positive.

# 3. Exact stationary realizability

Let $r=b/a$, $s_i=z_i/a$, and $g_i=p_iq_i/(p_i+q_i)\gt 0$. Intermediate balance gives


$$
s_i=\frac{p_i+q_i r}{p_i+q_i}=1+\theta_i(r-1),\qquad \theta_i=\frac{q_i}{p_i+q_i}\in(0,1).\tag{3.1}
$$


Writing $g=\sum_i g_i$, terminal balance gives


$$
\alpha(K-r)+\beta(1-Kr)=g(r-1),\qquad
r=\frac{K\alpha+\beta+g}{\alpha+K\beta+g}.\tag{3.2}
$$


**Theorem 3.1 (complete positive-rate region).** A positive composition is stationary for some strictly positive finite prefactors in (2.1) if and only if precisely one of the following holds:

1. $1\lt r\lt K$ and $1\lt s_i\lt r$ for every $i$;
2. $K^{-1}\lt r\lt 1$ and $r\lt s_i\lt 1$ for every $i$;
3. $r=s_1=\cdots=s_d=1$.

**Proof.** Equation (3.1) gives the strict intermediate inequalities, or $s_i=1$ when $r=1$. In (3.2), subtracting $K$ times the denominator from the numerator gives $(1-K^2)\beta+(1-K)g\lt 0$. Conversely $K$ times the numerator minus the denominator is $(K^2-1)\alpha+(K-1)g\gt 0$. Thus $K^{-1}\lt r\lt K$.

For sufficiency, first take $1\lt r\lt K$. Define $\theta_i=(s_i-1)/(r-1)\in(0,1)$ and choose


$$
p_i=1/\theta_i,\qquad q_i=1/(1-\theta_i),\qquad \beta=1,
\qquad \alpha=\frac{d(r-1)+Kr-1}{K-r}.\tag{3.3}
$$


Then $g_i=1$ and $\alpha\gt 0$, and (3.1)-(3.2) hold exactly. The given total $M$ uniquely normalizes $a=M/(1+r+\sum_i s_i)$; this scaling preserves all stationary equations. For $r\lt 1$, interchange $A$ and $B$, hence replace $(r,s_i)$ by $(1/r,s_i/r)$, interchange $p_i,q_i$, and interchange $\alpha,\beta$. The transformed ratios satisfy the first case. For the uniform composition, choose $\alpha=\beta$ and any positive passive rates. All constructed rates are finite. The stability statement in Section 2 applies to each realization. $\square$

Define log-ratio coordinates $u=\log r$ and $w_i=\log s_i$. They parametrize the positive mass simplex bijectively through the normalization above. The exact attainable set is


$$
\mathcal A_h=\{0\lt u\lt h,\ 0\lt w_i\lt u\ \forall i\}
\cup\{-h\lt u\lt 0,\ u\lt w_i\lt 0\ \forall i\}\cup\{0\}.\tag{3.4}
$$


Strict positivity matters. Points with $u\neq0$ and $w_i=0$ or $w_i=u$, and points with $|u|=h$, are limit points but are not realizable with all prefactors strictly positive. The origin is realizable exactly.

# 4. Strongest affine log envelope

For a subset of finite-dimensional real space, define its closed affine envelope to be the intersection of all closed affine half-spaces containing it. This is its closed convex hull; it includes an uncountable collection of real probes and is therefore at least as strong as any selected list of chemical probes.

**Theorem 4.1 (hull and support function).** The closed convex hull of $\mathcal A_h$ is


$$
\mathcal H_h=\{(u,w): |u|\leq h,\quad |2w_i-u|\leq h\ \forall i\}.\tag{4.1}
$$


For any real $\gamma,\delta_1,\ldots,\delta_d$,


$$
\sup_{\mathcal A_h}\left(\gamma u+\sum_i\delta_iw_i\right)
=\frac h2\left(\left|2\gamma+\sum_i\delta_i\right|+\sum_i|\delta_i|\right).\tag{4.2}
$$


**Proof.** Every point in (3.4) satisfies (4.1), and so does its closure. Under the invertible linear change $v_i=2w_i-u$, the set (4.1) is the box $[-h,h]^{d+1}$. Its vertices have $u=h,w_i\in\{0,h\}$ or $u=-h,w_i\in\{-h,0\}$. Each is a limit of attainable points; for example approach $u=h$ from below and approach the desired endpoint of each interval $(0,u)$. Every box point is a convex combination of box vertices. Thus $\mathcal H_h\subseteq\overline{\operatorname{conv}}\mathcal A_h$, proving equality. Finally $\gamma u+\sum_i\delta_i w_i=(\gamma+\tfrac12\sum_i\delta_i)u+\tfrac12\sum_i\delta_i v_i$, whose maximum on the box is (4.2). $\square$

**Corollary 4.2 (all affine log probes are insufficient).** Any family of valid affine log-ratio inequalities, including every valid concentration-monomial chemical-probe inequality, contains $\mathcal H_h$. Because $\mathcal A_h\neq\mathcal H_h$, no such family alone characterizes joint kinetic realizability.

This statement does not require an assertion that a particular software implementation enumerates every probe or that each of its computed bounds equals the sharp support function. If a published probe construction gives a larger region, the obstruction still applies. We deliberately distinguish the strongest mathematically valid affine envelope from the output of a specific EFM algorithm.

**Theorem 4.3 (coordinate-specified volume gap).** In coordinates $(u,w_1,\ldots,w_d)$,


$$
\operatorname{Vol}(\mathcal A_h)=\frac{2h^{d+1}}{d+1},\qquad
\operatorname{Vol}(\mathcal H_h)=2h^{d+1}.\tag{4.3}
$$


**Proof.** The positive chamber has cross-section volume $u^d$ at $u\in(0,h)$, giving $h^{d+1}/(d+1)$ by Fubini and elementary integration. The negative chamber has equal volume; the origin and boundaries have zero measure. In the box coordinates used above, the inverse linear map has determinant $2^{-d}$, giving $(2h)^{d+1}2^{-d}=2h^{d+1}$ for the hull. $\square$


# 5. A rational three-species certificate and robust obstruction

Take $d=1$, $K=8$, and $M=1$. Direct substitution gives the two stationary states and prefactors


$$
x^+=(1,4,3)/8,\quad(p,q,\alpha,\beta)=(1,2,16,2),
$$


$$
x^-=(4,1,3)/8,\quad(p,q,\alpha,\beta)=(2,1,2,16).\tag{5.1}
$$


Their normalized componentwise geometric midpoint is $x^0=(2,2,3)/7$. Every internal reaction-compatible stoichiometric vector $\nu$ satisfies $\sum_j\nu_j=0$. Therefore normalization cancels in $\nu\cdot\log x$, and


$$
\nu\cdot\log x^0=\tfrac12\nu\cdot\log x^++\tfrac12\nu\cdot\log x^-.\tag{5.2}
$$


Any conservation-compatible affine chemical-potential bound valid for all stationary compositions holds at $x^0$. The zero-sum condition is essential because it removes the normalization factor in (5.2). Nevertheless $\dot z=p(a-z)+q(b-z)=-(p+q)/7\lt 0$ there for every positive $p,q$. The proposed state is not stationary for any driving strength, because neither powered channel enters this balance equation.

This is a robust separation in measured concentrations. If a normalized positive composition $x=(a,b,z)$ satisfies $\|x-x^0\|_\infty\lt 1/14$, then $z\gt a$ and $z\gt b$. Its passive balance is strictly negative for every positive choice of passive rates. Hence an open neighborhood is impossible at every value of $K$. Moreover $x^0$ has log coordinates $(u,w)=(0,\log(3/2))$, and $|u|\lt \log8$, $|2w-u|=\log(9/4)\lt \log8$. It is strictly inside $\mathcal H_{\log8}$. An explicit common tolerance is $\|x-x^0\|_\infty\leq1/56$ on the normalized simplex. Then $a,b\in[15/56,17/56]$ and $z\in[23/56,25/56]$, so $z\gt \max(a,b)$. Also $b/a\in[15/17,17/15]$ and $z^2/(ab)\in[529/289,25/9]$, which lie strictly inside the two envelope bounds $K^{-1}\lt b/a\lt K$ and $K^{-1}\lt z^2/(ab)\lt K$ for $K=8$. Hence this entire tolerance set is envelope-compatible but impossible for every driving strength. No probability distribution on measurement error is assumed.

# 6. A sharp distinction in inferred driving

For any target $(u,w)$, the least $h\geq0$ permitted by the strongest closed affine envelope is


$$
h_{\mathrm{aff}}(u,w)=\max\{|u|,\max_i|2w_i-u|\}.\tag{6.1}
$$


It is finite for every positive concentration vector. In contrast, if some intermediate lies strictly outside the interval joining the two terminal concentrations, the actual required driving is infinite: no $h\gt 0$ can repair passive balance. When the strict intermediate inequalities in (3.4) hold, the infimum of admissible actual driving is $|u|$, and every $h\gt |u|$ suffices; at $h=|u|\neq0$ it is not attained with all positive rates. At the equal-concentration composition the infimum is zero; at every positive driving strength this is still a dissipative steady state, not thermodynamic equilibrium.

Thus finite affine-bound inference is not a certificate of finite physical realizability on a fixed topology. The result is a failure of a converse decision rule, not of the valid rule that a violated necessary inequality excludes a topology.

# 7. Exact finite kinetic resources

The unrestricted construction separates concentration feasibility from thermodynamic inequalities. We now impose a finite positive range on every prefactor:


$$
0\lt \ell\leq\alpha,\beta,p_i,q_i\leq U\lt \infty,\qquad R=U/\ell\geq1.\tag{7.1}
$$


These effective first-order prefactors have the same units. The lower bound is indispensable: a common rescaling of every rate leaves the stationary composition unchanged. An upper bound alone cannot impose a stationary restriction.

For a nonuniform target $r\neq1$, put


$$
\theta_i=\frac{s_i-1}{r-1},\quad m_i=\max(\theta_i,1-\theta_i),\quad S=\sum_i m_i,
\qquad F_R(S)=\frac{RK+1+S}{R+K+S}.\tag{7.2}
$$


**Theorem 7.1 (complete finite-box frontier).** The target is stationary for prefactors satisfying (7.1) if and only if


$$
\frac1{R+1}\leq\theta_i\leq\frac R{R+1}\quad\text{for every }i,
\qquad F_R(S)^{-1}\leq r\leq F_R(S).\tag{7.3}
$$


All displayed boundary values are attained with strictly positive finite rates. The target $r=s_i=1$ is always attainable and is treated separately; if $r=1$ but some $s_i\neq1$, it is impossible. When $R=1$, only the uniform target is attainable.

**Proof.** Fixing $\theta_i$ and writing $\lambda_i=p_i+q_i$ gives $p_i=(1-\theta_i)\lambda_i$ and $q_i=\theta_i\lambda_i$. The box permits exactly


$$
\frac{\ell}{\min(\theta_i,1-\theta_i)}\leq\lambda_i
\leq\frac{U}{\max(\theta_i,1-\theta_i)}.
$$


This interval is nonempty exactly under the first conditions in (7.3). Since $g_i=\theta_i(1-\theta_i)\lambda_i$, its exact range is


$$
\ell m_i\leq g_i\leq U\min(\theta_i,1-\theta_i),\qquad g\geq\ell S.\tag{7.4}
$$


For $r\gt 1$, unrestricted feasibility first implies $r\lt K$, hence $K-r\gt 0$ and $1-Kr\lt 0$. Terminal balance implies


$$
\ell S(r-1)\leq g(r-1)=\alpha(K-r)+\beta(1-Kr)
\leq U(K-r)+\ell(1-Kr).
$$


Rearrangement gives $r\leq F_R(S)$. For sufficiency choose


$$
g_i=\ell m_i,\quad p_i=\ell m_i/\theta_i,\quad
q_i=\ell m_i/(1-\theta_i),\quad\beta=\ell,
$$


$$
\alpha=\ell\frac{(K+S)r-(1+S)}{K-r}.\tag{7.5}
$$


The profile conditions place $p_i,q_i$ in the box. Since $r\gt 1$, the last expression exceeds $\ell$; the bound $r\leq F_R(S)$ says precisely that it is at most $U$. The equations hold by substitution. Exchanging $A,B$ maps $r$ to $1/r$, $\theta_i$ to $1-\theta_i$, and interchanges the two active and each pair of passive prefactors. This preserves $S$ and proves the case $r\lt 1$. At $r=s_i=1$, choose all prefactors $\ell$. $\square$

**Corollary 7.2 (attained minimum rate contrast).** Fix a target satisfying Theorem 3.1, with $r\neq1$, and put $\rho=\max(r,1/r)$. Among all positive prefactors realizing it, the minimum of the largest prefactor divided by the smallest is


$$
R_{\min}=\max\left\{1,\max_i\frac{\theta_i}{1-\theta_i},
\max_i\frac{1-\theta_i}{\theta_i},
\frac{K\rho-1+S(\rho-1)}{K-\rho}\right\}.\tag{7.6}
$$


It is achieved by finite rates. The uniform target has $R_{\min}=1$; targets outside the unrestricted attainable set have $R_{\min}=+\infty$.

**Proof.** Rescale any candidate rates by their positive minimum. Theorem 7.1 then applies to $[1,R]$. Solving each profile constraint and $\rho\leq F_R(S)$ for $R$ yields exactly (7.6). Conversely its finite maximum obeys all the weak inequalities in Theorem 7.1, and (7.5), or its reflection, supplies an attaining realization. $\square$

For the rational state $(1,4,3)/8$ at $K=8$, equation (7.6) gives $R_{\min}=33/4$. The attaining rates are $(p,q,\alpha,\beta)=(1,2,33/4,1)$. The earlier rates in (5.1) are valid but not contrast-optimal.

**Corollary 7.3 (passive-path burden).** For $K\gt 1$, $R\gt 1$, the largest possible terminal ratio at fixed $d$ is


$$
r_{\max}=\frac{RK+1+d/2}{R+K+d/2},\qquad r_{\min}=r_{\max}^{-1}.\tag{7.7}
$$


The maximum is attained by $p_i=q_i=\ell$, $\alpha=U$, $\beta=\ell$. For fixed $R,K$,


$$
\max|\log(b/a)|=\frac{2(R-1)(K-1)}{d}+O(d^{-2})\quad(d\longrightarrow\infty).\tag{7.8}
$$


**Proof.** Always $S\geq d/2$, with equality exactly when every $\theta_i=1/2$. Differentiation gives $F_R'(S)=-(R-1)(K-1)/(R+K+S)^2\lt 0$. Formula (7.5) gives the attaining rates at $S=d/2$. Finally $r_{\max}=1+(R-1)(K-1)/(R+K+d/2)$; expansion of $\log(1+x)$ at zero gives (7.8). $\square$

This suppression law concerns compulsory passive pathways with a positive rate floor. It is not a statement about adding arbitrary freely removable reactions.

**Corollary 7.4 (the obstruction survives finite rates).** For any $K\gt 1$, $R\gt 1$, take $1\lt r\leq F_R(d/2)$ and $s_i=(1+r)/2$. Both this target and its $A/B$-swapped target are attainable within (7.1). The normalized geometric midpoint of the two has


$$
u=0,\qquad w_i=\log\frac{1+r}{2\sqrt r}\gt 0,
$$


because $(\sqrt r-1)^2\gt 0$. It is impossible under any positive rates. Thus the separation is present for finite kinetic ranges and globally stable dynamics, without a singular zero-rate limit.

# 8. Exact dissipation interval at a fixed target

Keep the two driven currents separate:


$$
J_+=\alpha(Ka-b),\qquad J_-=\beta(a-Kb).
$$


Use dimensionless chemical potentials, so the entropy-production expression below omits the common physical $R_{\mathrm{gas}}$ or $k_B$ factor appropriate to the concentration convention. Define


$$
\sigma=J_+\log(Ka/b)+J_-\log(a/(Kb))
+\sum_i\{I_i\log(a/z_i)+H_i\log(z_i/b)\}.
$$


Each term has the form $(v_+-v_-)\log(v_+/v_-)\geq0$. At stationarity, cancellation of internal chemical potentials gives


$$
\sigma=h(J_+-J_-),\qquad h=\log K.\tag{8.1}
$$


Aggregating the driven channels before evaluating dissipation would discard their circulating current and is not legitimate.

**Theorem 8.1 (complete entropy-production interval).** Fix a nonuniform target attainable in the box (7.1). Put $r_{\mathrm{hi}}=\max(1,r)$ and $r_{\mathrm{lo}}=\min(1,r)$, and retain $S$ from (7.2). The complete attainable range of $\sigma$ at this same target is the closed interval with endpoints


$$
\sigma_{\min}=a h\ell\,[S|r-1|+2(Kr_{\mathrm{hi}}-r_{\mathrm{lo}})],\tag{8.2}
$$


$$
\sigma_{\max}=a h\,[2U(Kr_{\mathrm{lo}}-r_{\mathrm{hi}})-\ell S|r-1|].\tag{8.3}
$$


Every value in this interval, including both endpoints, is attained. At the uniform stationary composition, $a=M/(d+2)$ and the range is


$$
[\,2ah\ell(K-1),\ 2ahU(K-1)\,].\tag{8.4}
$$


**Proof.** For $r\gt 1$ set $A=K-r\gt 0$, $B=Kr-1\gt 0$ and $T=g(r-1)$. Terminal balance reads $\alpha A-\beta B=T$ while $\sigma/(ah)=\alpha A+\beta B$. Since $g\geq\ell S$, every realization obeys


$$
\sigma/(ah)\geq\ell S(r-1)+2\ell B,\qquad
\sigma/(ah)\leq2UA-\ell S(r-1).
$$


Both extremes use the attainable choice $g=\ell S$ in (7.4). Keep the passive rates at the values in (7.5), put $T=\ell S(r-1)$, and vary


$$
\ell\leq\beta\leq(UA-T)/B,\qquad \alpha=(T+\beta B)/A.
$$


The interval is nonempty by target feasibility. Its upper endpoint is at most $U$, because $A\lt B$ for $r\gt 1$, and the reconstructed $\alpha$ remains in $[\ell,U]$. The entropy is continuous and affine in $\beta$, filling the entire interval between (8.2)-(8.3). Exchanging the terminals proves $r\lt 1$, including the change from $a$ to $b=ar$ in the normalization. For $r=1$, stationarity requires $\alpha=\beta$; varying this common value over $[\ell,U]$ gives (8.4). $\square$

In particular, the uniform composition is a nonequilibrium stationary state at $K\gt 1$, with nonzero opposed fuel currents. It must not be called thermodynamic equilibrium. Without a kinetic time scale, a composition alone gives no positive absolute lower dissipation rate: uniform rescaling of all rates rescales $\sigma$ while preserving the composition.

# 9. A general exact replacement using target-dependent kinetic multipliers

We next give a constructive feasibility formulation applicable also to nonlinear mass-action networks. This is an application of classical convex duality and circulation theory, not a claim that those tools or thermodynamic feasibility are new [4,5]. No nonlinear stability conclusion follows from this section.

Fix a positive target $x$, a finite stoichiometric matrix with columns $S_j\in\mathbb R^n$, and reference forward and reverse flux laws $F_j^+(x),F_j^-(x)\gt 0$. Set


$$
D_j(x)=F_j^+(x)-F_j^-(x),\qquad v_j=S_jD_j(x).
$$


Multiply both directions of each reaction by a common dimensionless factor $\kappa_j$. This preserves its forward/reverse ratio and local detailed balance. The reference model is part of the input. Raw rate constants of different molecularities generally have different dimensions, so a ratio of such unnormalized constants is not the resource studied here.

For a test vector $y\in\mathbb R^n$, define


$$
P_x(y)=\sum_j(y\cdot v_j)_+,\qquad
N_x(y)=\sum_j(-y\cdot v_j)_+.
$$


**Theorem 9.1 (exact multiplier criterion).** For $R\geq1$, the target is stationary for some $\kappa_j\in[1,R]$ if and only if


$$
P_x(y)\leq R N_x(y)\quad\text{for every }y\in\mathbb R^n.\tag{9.1}
$$


Define $q_x(y)=P_x(y)/N_x(y)$ when $N_x(y)\gt 0$, $q_x(y)=+\infty$ when $N_x(y)=0\lt P_x(y)$, and $q_x(y)=0$ when both vanish. The exact minimum contrast after common rescaling is


$$
R_*(x)=\max\{1,\sup_y q_x(y)\}.\tag{9.2}
$$


Whenever finite, this value is attained. It equals one if all $v_j=0$. Infinite value means that no strictly positive finite multiplier vector realizes the target.

**Proof.** The possible species-velocity vectors form the compact convex set


$$
Z_R=\sum_j[1,R]v_j.
$$


Stationarity is exactly $0\in Z_R$. For each $y$,


$$
\min_{z\in Z_R}y\cdot z=P_x(y)-R N_x(y).
$$


If $0\in Z_R$ all these minima are nonpositive. Conversely, suppose $0\notin Z_R$ and take a minimum-norm point $z_*\in Z_R$. It exists by compactness and is nonzero. For any $z\in Z_R$, the segment $z_*+t(z-z_*)$ lies in $Z_R$. Nonnegativity of the right derivative at zero of its squared norm gives $z_*\cdot z\geq\|z_*\|^2\gt 0$. Taking $y=z_*$ contradicts (9.1), proving the equivalence. Formula (9.2) is obtained by solving these inequalities for $R$. If its value is finite, the inequalities hold at that value itself and the equivalence supplies an attaining multiplier. Finally, any strictly positive finite multiplier vector can be divided by its smallest component, so it would produce a finite admissible contrast. $\square$

At a fixed rational target with rational reference fluxes, exact feasibility is a finite linear program in the multipliers. One can minimize a further variable $R$ with constraints $\sum_j\kappa_jv_j=0$ and $1\leq\kappa_j\leq R$. This uses established linear-programming algorithms and does not require enumerating elementary flux modes. It does not claim a new complexity result or automatic uncertainty control for inexact input data.

**Theorem 9.2 (linear networks: finite cut certificate).** In a linear reaction graph, orient each edge by the sign of $D_e(x)$ and give it weight $w_e=|D_e(x)|$. Omit zero-weight edges for the balance test. For a vertex subset $U$ write $w_{\mathrm{out}}(U)$ and $w_{\mathrm{in}}(U)$ for the total directed weights leaving and entering it. Then


$$
R_*(x)=\max\left\{1,\max_U\frac{w_{\mathrm{out}}(U)}{w_{\mathrm{in}}(U)}\right\},\tag{9.3}
$$


with a positive numerator over zero interpreted as infinity and $0/0$ ignored. This is the lower/upper-capacity circulation criterion in target-dependent chemical notation.

**Proof.** If a feasible weighted circulation has each edge between $w_e$ and $Rw_e$, then balancing a cut gives $w_{\mathrm{out}}(U)\leq Rw_{\mathrm{in}}(U)$. For sufficiency assume this for every cut, hence also the reverse inequality by taking its complement. For any vertex potential $y$, sort its finitely many distinct values and use upper-level vertex sets $U_t=\{v:y_v\geq t\}$. On an edge $a\to b$, the positive part of $w_e(y_b-y_a)$ is the integral, over $t$, of its weight entering $U_t$; the negative part is the corresponding outgoing integral. Summing over edges gives $P_x(y)=\int w_{\mathrm{in}}(U_t)\,dt$ and $N_x(y)=\int w_{\mathrm{out}}(U_t)\,dt$. These are finite sums over intervals between consecutive levels. The cut inequalities imply (9.1); Theorem 9.1 proves sufficiency. $\square$

For $x^0=(2,2,3)/7$, the cut containing $C$ alone has outward passive flow and no inward flow for every driving strength. It proves $R_*(x^0)=+\infty$, whereas all affine log-probe bounds in Section 5 are satisfied. This is an exact, finite certificate of the lost simultaneous-balance information.

# 10. Extension to arbitrary passive graphs

The star of two-edge paths is not the only network where joint feasibility is local and constructive. Let $G$ be any finite connected undirected passive graph with distinct terminals $A,B$. A positive conductance $k_{vw}=k_{wv}$ multiplies each passive difference $x_v-x_w$. Prescribe positive concentrations with $x_B\gt x_A$.

**Theorem 10.1 (inverse harmonic realization).** Positive conductances satisfying all interior balance equations exist if and only if every interior vertex obeys one of two alternatives: all its neighbors have the same concentration as that vertex; or it has both a strictly higher and a strictly lower neighbor.

**Proof.** Necessity follows because a positive weighted sum of numbers of one sign, at least one nonzero, cannot vanish. For sufficiency remove all equal-concentration edges and orient each remaining edge from high to low. Strict decrease makes this graph acyclic. An interior vertex incident to an outgoing edge has an incoming edge, and conversely, by the hypothesis. Consequently each strict edge extends upstream and downstream to terminal vertices. Such a path must start at $B$ and finish at $A$: a strictly decreasing path cannot connect a terminal to itself or go from the lower to the higher terminal. Choose one terminal path containing each strict edge, and sum their unit path flows. This assigns a strictly positive flow to every strict edge and balances every interior vertex. Divide that flow by the positive concentration difference along the edge to obtain its conductance. Equal-concentration edges can receive arbitrary positive conductances and contribute no net flow. $\square$

Attach the two driven $A/B$ channels from Section 2 to such a passive graph. For a nonuniform target the local condition, together with $K^{-1}\lt x_B/x_A\lt K$ (or the reflected terminal ordering), is necessary and sufficient for positive-rate stationary realization. Indeed the constructed passive conductances determine a positive effective conductance $g$ between the terminals, and terminal balance can be solved by the two active channels exactly as in (3.2). The equal-terminal case requires that every passive concentration equal the terminal value; connectedness and the maximum principle give this necessity, and equal active prefactors give sufficiency. The resulting system is still an irreducible linear generator and has the global stability proved in Section 2.

The electrical-network maximum principle and directed path decomposition are classical tools. This section records their precise application, including strict positivity, equal-concentration edges, and dangling passive pieces. It is not a classification of all driven topologies and does not imply sufficiency of affine probes for this wider class.

# 11. Operational mixing near the thermodynamic boundary

Stationary attainability does not specify how long the system takes to reach the designed composition. We now bound that physical waiting time uniformly over all allowed designs. The rate parameters remain constant in time. The resulting lower bounds therefore concern autonomous relaxation after a device has been chosen, rather than a time-dependent steering protocol.

For Markov notation in Sections 11-12, $Q$ is a row generator and $P_t=\exp(tQ)$ acts on row probability distributions. It is the transpose of the concentration generator used in Section 2. Concentration ODEs are still written for column vectors; their matrix is $Q^{\mathsf T}$. Transposition preserves the eigenvalues.

## 11.1. A fixed passive graph and concentration profile

Let $G=(V,E)$ be a finite connected undirected multigraph without self-loops, with $n\ge2$ vertices and distinct terminals $A,B$. A passive edge $e=\{v,w\}$ has the same positive transition rate $k_e$ in both directions. Add the two separate driven channels with rates $(K\alpha,\alpha)$ and $(\beta,K\beta)$ in the $A\to B$ and $B\to A$ directions, where $K\gt 1$ and $\alpha,\beta\gt 0$. Parallel channels can be aggregated in the state generator, but not in the entropy bookkeeping.

Fix a profile $\theta\in[0,1]^V$ satisfying $\theta_A=0$, $\theta_B=1$. Assume that it has a strictly positive harmonic realization: there are fixed numbers $c_e\gt 0$ such that


$$
\sum_{e=\{v,w\}}c_e(\theta_w-\theta_v)=0
\quad(v\notin\{A,B\}).\tag{M1}
$$


The sum includes each incident edge with its multiplicity. This is precisely the passive realization problem of Theorem 10.1. For $1\lt r\lt K$, define


$$
\varepsilon=K-r,\quad \delta=r-1,\quad
Z(r)=\sum_v(1+\delta\theta_v),\quad
\pi_v(r)=\frac{1+\delta\theta_v}{Z(r)},\quad a=Z(r)^{-1}.\tag{M2}
$$


We normalize total mass to one. Multiplying the physical mass by $M$ does not change the normalized mixing dynamics, but multiplies stationary activity and entropy production by $M$.

For a stationary generator, let


$$
\tau=\sum_{e=\{v,w\}}k_e(\pi_v+\pi_w)
+\alpha(K\pi_A+\pi_B)+\beta(\pi_A+K\pi_B).\tag{M3}
$$


This is the total expected number of jumps per unit time. Both directions of every physical channel are counted. It is neither net flux nor entropy production. With $P_t$ the transition semigroup, define


$$
t_{\mathrm{mix}}(\eta)=\inf\{t\ge0:\max_i\|P_t(i,\cdot)-\pi\|_{\mathrm{TV}}\le\eta\}.\tag{M4}
$$


The maximum over point initial states also bounds every initial probability distribution by convexity. All designs in this section are irreducible.

## 11.2. Concentration saturation forces weak edges

**Lemma M1 (all-design edge-current constraint).** If positive rates realize (M2), their passive conductances make $\theta$ harmonic. With


$$
C(k)=\sum_{e=\{B,w\}}k_e(1-\theta_w)\gt 0,
$$


they satisfy


$$
\alpha\varepsilon-\beta(Kr-1)=\delta C(k).\tag{M5}
$$


For every edge with $\theta_v\ne\theta_w$,


$$
k_e|\theta_v-\theta_w|\le C(k).\tag{M6}
$$


Consequently, an active-prefactor ceiling $\alpha\le U$ implies


$$
k_e\le\frac{U\varepsilon}{\delta|\theta_v-\theta_w|},\tag{M7}
$$


whereas a total activity budget $\tau\le\mathcal A$ implies


$$
k_e\le\frac{\mathcal A\varepsilon}
{a(K+r)\delta|\theta_v-\theta_w|}.\tag{M8}
$$


**Proof.** Substituting (M2) into each nonterminal balance cancels the positive factor $a\delta$ and gives harmonicity. The terminal balance is (M5). Orient each unequal-profile edge from high to low $\theta$, with flow $k_e|\Delta\theta_e|$. Choose a level strictly between the two endpoint values of a given edge. The corresponding upper-level cut contains $B$, excludes $A$, and has no incoming strict-profile flow. Summing harmonic balances over the cut shows that its total outward flow is $C(k)$. Each individual nonnegative edge flow is at most that total, proving (M6). Connectedness and the unequal terminal values imply $C(k)\gt 0$: equivalently, summing the harmonic identities against $\theta$ gives $C(k)=\sum_e k_e(\Delta\theta_e)^2\gt 0$. Equation (M7) follows from (M5). For (M8), the first active channel alone contributes $a\alpha(K+r)\le\mathcal A$ to (M3). $\square$

The level-cut argument is a classical positive-flow identity. Its use here identifies which physical rates every realization of a near-boundary composition must suppress. Equal-profile edges are deliberately absent from (M7)-(M8).

## 11.3. Two elementary operational estimates

**Lemma M2 (escape obstruction).** If a nonempty proper set $S$ obeys $\max_{i\in S}q(i,S^c)\le H$, then


$$
\max_i\|P_t(i,\cdot)-\pi\|_{\mathrm{TV}}\ge e^{-Ht}-\pi(S).\tag{M9}
$$


If $\pi(S)\le1/2$, this yields $t_{\mathrm{mix}}(1/4)\ge\log(4/3)/H$.

**Proof.** Start in $S$ and kill the chain at its first exit. If $s(t)$ is the survival probability, summing the killed forward equations gives $s'(t)\ge-Hs(t)$ and $s(0)=1$. Thus $P_t(i,S)\ge s(t)\ge e^{-Ht}$. The event $S$ is a valid total-variation test. $\square$

**Lemma M3 (connected-edge convergence certificate).** Suppose a connected spanning graph has both directed transition rates at least $m\gt 0$ on every edge, and $\min_i\pi_i\ge p\gt 0$. Then


$$
\max_i\|P_t(i,\cdot)-\pi\|_{\mathrm{TV}}
\le\frac{1}{2\sqrt p}\exp\!\left[-\frac{2pm}{n-1}t\right].\tag{M10}
$$


**Proof.** The symmetric stationary Dirichlet form satisfies


$$
\mathcal E(f,f)=\frac12\sum_{i,j}\pi_iq_{ij}(f_j-f_i)^2
\ge pm\sum_{\{i,j\}\in E_H}(f_j-f_i)^2.
$$


Choose a simple path of length at most $n-1$ between each ordered pair. The Cauchy-Schwarz inequality gives


$$
\operatorname{Var}_\pi(f)
=\frac12\sum_{i,j}\pi_i\pi_j(f_i-f_j)^2
\le\frac{n-1}{2}\sum_{\{i,j\}\in E_H}(f_j-f_i)^2.
$$


Therefore $\mathcal E\ge2pm\operatorname{Var}_\pi/(n-1)$. The density semigroup and the observable semigroup have the same symmetric form. Differentiating the squared $L^2(\pi)$ norm of a centered density and applying this inequality gives exponential norm decay. A point initial density has squared centered norm $1/\pi_i-1\le1/p$. Finally, Cauchy-Schwarz bounds total variation by one half of that norm. $\square$

This is a valid contraction certificate, not an identification of the symmetric gap with a nonreversible spectral gap. In (M2), $p=1/(nK)$ is valid uniformly in $r$ and the profile.

## 11.4. A complete fixed-profile dichotomy

Let $E_0$ be the passive edges whose endpoints have equal $\theta$. The connected components of $(V,E_0)$, retaining every vertex including isolated ones, will be called **plateau components**. A component containing neither terminal is **floating**. The two terminal components are different. The graph made from $E_0$ and the active $A$-$B$ link is connected exactly when there is no floating component.

**Theorem M4 (optimal mixing under fixed resources).** Fix $G,K,\theta$ satisfying (M1), and set $r_0=(K+1)/2$. For a positive activity budget $\mathcal A$, let $T_{\mathcal A}(r)$ be the infimum of $t_{\mathrm{mix}}(1/4)$ over all strictly positive time-independent designs having stationary law (M2) and $\tau\le\mathcal A$. For every $r\in[r_0,K)$:

1. If a floating plateau component exists, there are constants $0\lt c\lt C\lt \infty$, depending only on $G,K,\theta$, such that


$$
\frac{c}{\mathcal A(K-r)}\le T_{\mathcal A}(r)
\le\frac{C}{\mathcal A(K-r)}.\tag{M11}
$$


2. If none exists, there are such constants with


$$
\frac{c}{\mathcal A}\le T_{\mathcal A}(r)\le\frac{C}{\mathcal A}.\tag{M12}
$$


The same conclusions hold when $\tau\le\mathcal A$ is replaced by $\alpha\le U$, replacing $\mathcal A$ by $U$. In this latter version all within-plateau rates may be arbitrarily large in the class covered by the slow-case lower bound.

**Proof.** First suppose a floating component $D$ exists. Define the finite positive number


$$
B_D=\max_{v\in V}\sum_{\substack{e\in\partial D\\e\ni v}}|\Delta\theta_e|^{-1}.
$$


All edges of $\partial D$ have unequal profile, and neither driven channel crosses this cut. Under $\alpha\le U$, (M7) bounds the exit hazard on either side by $U\varepsilon B_D/(r_0-1)$. Choose the side with stationary mass at most one half and apply Lemma M2. This gives


$$
t_{\mathrm{mix}}(1/4)\ge
\frac{(r_0-1)\log(4/3)}{UB_D\varepsilon}.\tag{M13}
$$


Under the activity budget, $a\ge1/(nK)$ and (M8) instead give the all-design lower bound


$$
t_{\mathrm{mix}}(1/4)\ge
\frac{(K+r_0)(r_0-1)\log(4/3)}{\mathcal A nK B_D\varepsilon}.\tag{M14}
$$


For the upper bounds, fix the conductances $c_e$ in (M1) and write $C_c=C(c)\gt 0$. For a provisional scale $U\gt 0$, set


$$
\alpha=U,\qquad\beta=\frac{U\varepsilon}{2(Kr-1)},\qquad
k_e=\begin{cases}
\dfrac{U\varepsilon c_e}{2\delta C_c},&\Delta\theta_e\ne0,\\
Uc_e,&\Delta\theta_e=0.
\end{cases}\tag{M15}
$$


Every rate is strictly positive and finite. Equal-profile edges carry zero target current; all other harmonic currents have been scaled by the same factor. Thus harmonicity persists, $C(k)=U\varepsilon/(2\delta)$, and (M5) is exact. Since $\varepsilon\le(K-1)/2$ and $r-1\le K-1$, every passive edge rate is at least $U\varepsilon$ times a positive fixed constant. Lemma M3 applied to $G$ gives $t_{\mathrm{mix}}(1/4)\le C/(U\varepsilon)$.

When no floating component exists, $E_0$ plus the first active channel is already a connected graph. Every bidirectional rate on that graph is at least $U\min(1,\min_{e\in E_0}c_e)$, omitting the empty minimum if necessary. Lemma M3 therefore gives a bound $C/U$ independent of $\varepsilon$. All rates in (M15) are also at most $U$ times a finite constant independent of $r\in[r_0,K)$. The finite sum (M3) consequently obeys $\tau\le L U$ for a fixed finite $L\gt 0$. Choosing $U=\mathcal A/L$ proves the activity-budget upper bounds.

For completeness, the no-floating lower bound under an activity budget follows from any state $i$ with $\pi_i\le1/2$. Its exit rate obeys $q_i\le\mathcal A/\pi_i\le nK\mathcal A$, so Lemma M2 gives $\log(4/3)/(nK\mathcal A)$. Under the active ceiling, choose the cut between the two terminal plateau components. Its equal-profile edges do not cross, its passive rates obey (M7), and (M5) gives $\beta\le U\varepsilon/(Kr-1)$. The active rates and the sum of passive cross-cut rates are bounded by a fixed multiple of $U$ throughout $[r_0,K)$. Applying Lemma M2 to the side of mass at most one half proves $c/U$. $\square$

The dichotomy distinguishes compulsory weak exchange from harmless separation of time scales. A connected collection of fast equal-profile edges and the fast driven channel can maintain rapid mixing even though some positive prefactors vanish. The statement fixes the graph and profile: constants can deteriorate when profile differences shrink. The next theorem resolves that joint limit in the original family.

## 11.5. A uniform crossover for every original-family target

Return to the original $d\ge1$ passive paths $A$-$C_i$-$B$, with no additional internal edges. Let $n=d+2$, $r\in[r_0,K)$, and any $\theta_i\in(0,1)$. The target is


$$
\pi\propto(1,r,1+(r-1)\theta_1,\ldots,1+(r-1)\theta_d),\qquad
W(\theta)=\sum_i\theta_i(1-\theta_i).\tag{M16}
$$


**Theorem M5 (uniform profile-coalescence crossover).** For each fixed $d,K$ there are constants $0\lt c_{d,K}\le C_{d,K}\lt \infty$, independent of $r$ and the whole profile, such that


$$
\frac{c_{d,K}}{\mathcal A}\max\left\{1,\frac{W(\theta)}{K-r}\right\}
\le\inf_{\pi\ \text{stationary},\,\tau\le\mathcal A}t_{\mathrm{mix}}(1/4)
\le\frac{C_{d,K}}{\mathcal A}\max\left\{1,\frac{W(\theta)}{K-r}\right\}.\tag{M17}
$$


The same bound holds with an active ceiling $\alpha\le U$, replacing $\mathcal A$ by $U$. Every construction uses positive finite rates. The theorem allows $\theta$ to depend arbitrarily on $r$ while remaining in $(0,1)^d$.

**Proof.** Write $\lambda_i=p_i+q_i$ and $w_i=\theta_i(1-\theta_i)$. Exact intermediate balance forces


$$
p_i=(1-\theta_i)\lambda_i,\quad q_i=\theta_i\lambda_i,
\quad g_i=w_i\lambda_i.
$$


Under $\alpha\le U$, (M5) gives $\sum_iw_i\lambda_i\le U\varepsilon/\delta$, so some leaf obeys $\lambda_i\le U\varepsilon/(\delta W)$. Its stationary mass is below $1/2$, because $1+\delta\theta_i\lt r$ and the normalizing sum contains both terminal masses. Since $\lambda_i$ is its exact exit rate, Lemma M2 yields


$$
t_{\mathrm{mix}}(1/4)\ge\frac{\delta W\log(4/3)}{U\varepsilon}.\tag{M18}
$$


For $\tau\le\mathcal A$, use $U=\mathcal A/[a(K+r)]$ in this inequality. Together with the one-state activity lower bound from Theorem M4, this proves the lower half of (M17), for example with


$$
c_{d,K}=\frac{\log(4/3)}{nK}\min\{1,(r_0-1)(K+r_0)\}.
$$


The $c_K/U$ baseline lower bound under an active ceiling follows from a different cut: assign each leaf to $A$ if $\theta_i\le1/2$, and to $B$ otherwise. Every cross-cut passive rate is at most $2g_i$, so its total is at most $2U\varepsilon/\delta$. The active rates are bounded by $KU+K\beta+\beta$, with $\beta\le U\varepsilon/(Kr-1)$. The hazard on either side is at most a constant depending only on $K$ times $U$. Lemma M2 applies to the smaller-mass side.

For the upper bound choose


$$
L=U\min\left\{1,\frac{\varepsilon}{2\delta W}\right\},\quad
\alpha=U,\quad p_i=L(1-\theta_i),\quad q_i=L\theta_i,
\quad\beta=\frac{U\varepsilon-\delta LW}{Kr-1}.\tag{M19}
$$


The numerator defining $\beta$ lies between $U\varepsilon/2$ and $U\varepsilon$. Hence all rates are positive and (M5) holds with $C(k)=LW$. Each leaf has an edge of rate at least $L/2$ to its nearer endpoint; those $d$ edges and the first active channel form a connected spanning tree with both rates on every edge at least $L/2$. Lemma M3 gives


$$
t_{\mathrm{mix}}(1/4)\le\frac{nK(n-1)\log(2\sqrt{nK})}{L}.\tag{M20}
$$


Because $L\le U$, and $1/L=U^{-1}\max\{1,2\delta W/\varepsilon\}$, this proves the active-ceiling upper bound uniformly over all profiles. Put $b_0=(K-1)/[2(Kr_0-1)]$. The construction has $p_i,q_i\le U$ and $\beta\le b_0U$. Every exit rate, and hence the activity, is at most


$$
D_{d,K}U,\qquad D_{d,K}=\max\{K+d+b_0,\ d+1+Kb_0,\ 1\}.
$$


Choose $U=\mathcal A/D_{d,K}$. A valid explicit upper constant in (M17) is


$$
C_{d,K}=D_{d,K}nK(n-1)\log(2\sqrt{nK})\max\{1,2(K-1)\}.
$$


This proves the claimed uniform crossover. $\square$

For a fixed interior profile, $W$ stays positive and (M17) recovers inverse-distance slowing. If every leaf approaches one of the terminal profile levels so that $W=O(K-r)$, bounded activity permits bounded mixing time. Thus the divergent minimum rate contrast in Corollary 7.2 alone cannot diagnose operational slowing. The result is uniform in the profile at fixed $d,K$; it does not claim sharp constants uniform in growing dimension.

# 12. Exact relaxation resources at a prescribed composition

The preceding stationary inverse problem leaves open how rapidly a realized composition can be approached. This section solves a joint activity–dissipation–relaxation design problem on a specified nonreversible network. The optimization includes every heterogeneous choice of the declared positive rates. Its exact reduction to a reversible quotient is proved below; no general convexity of a nonreversible spectral abscissa is assumed.

Fastest mixing at a prescribed invariant law is an established optimization problem: Boyd, Diaconis, and Xiao [B2004] formulate the reversible problem as a semidefinite program, and Boyd and coauthors [B2009] develop symmetry reductions. Kolchinsky, Ohga, and Ito [KOI2024] relate the true nonreversible spectrum to entropy production and activity, including bounds on relaxation enhancement. Our result uses their distinction between an actual spectral rate and a reversible comparison rate, but addresses a different optimization: fixed physical channel affinities, a specified nonequilibrium composition, the total rate of physical jumps, and the exact joint resource frontier over all heterogeneous positive realizations in the network below. The general variational and symmetry tools are not new. The exact frontier and its attainable versus limiting endpoints are the statements being proved. These comparisons concern the cited results and do not establish global priority.

## 12.1. Model, target, and observables

Fix an integer $d\ge2$, write $n=d+2$, and fix $K\gt 1$ and $1\lt r\lt K$. Normalize the total concentration to one. There are two distinct driven channels between $A$ and $B$, with forward/backward rates $K\alpha,\alpha$ and $\beta,K\beta$. The passive edges $A\rightleftharpoons C_i\rightleftharpoons B$ have symmetric rates $p_i,q_i\gt 0$. In addition, every pair $C_i,C_j$ is joined by a passive symmetric edge of rate $t_{ij}=t_{ji}\gt 0$. All rates are finite and time independent. The target is


$$
\pi_A=a=\frac{2}{n(1+r)},\qquad
 \pi_B=ra,\qquad \pi_{C_i}=\frac1n=\frac{(1+r)a}{2}.
 \tag{R.1}
$$

Write $Q$ for the full row generator and $\widehat Q$ for the reversible quotient row generator introduced below. Their spectra must be distinguished; physical entropy is always evaluated on the original channels. Define the full spectral relaxation rate by

$$
\gamma(Q)=\min_{\lambda\in\operatorname{spec}(Q)\setminus\{0\}}
              (-\operatorname{Re}\lambda).
$$

This is an asymptotic exponential rate. Repeated eigenvalues may produce polynomial prefactors; $\gamma(Q)$ is not identified with a constant-one contraction bound or the reciprocal of a total-variation mixing time.

The total activity $\tau$ is the stationary expected number of physical reaction events per unit time, with both directions of each physical channel counted. The dimensionless entropy-production rate $\sigma$ is the sum, over those channels, of net current times log forward/backward stationary flux ratio. In particular, the two driven channels are kept separate when computing $\sigma$. For unnormalized total concentration $M$, both $\tau$ and $\sigma$ are multiplied by $M$; the generator's relaxation rates are unchanged.

Put

$$
\Delta_+=K-r,\quad \Delta_-=Kr-1,\quad
 H=K+1,\quad D=\Delta_++\Delta_-=(K-1)(r+1),\quad h=\log K.
 \tag{R.2}
$$

Both $\Delta_\pm$ are positive and $\Delta_-\gt \Delta_+$.

**Theorem R1 (all stationary realizations of the midpoint target).**
The target (R.1) is stationary if and only if

$$
p_i=q_i=:s_i\gt 0,\qquad
 \Delta_+\alpha-\Delta_-\beta=\frac{(r-1)S}{2},
 \qquad S=\sum_{i=1}^{d}s_i.
 \tag{R.3}
$$

Define

$$
\kappa=H(\alpha+\beta)+S,\qquad q=\frac{D}{2\Delta_+}\gt 1.
$$

The active parameters can equivalently be reconstructed as

$$
\alpha=\frac{\Delta_-\kappa}{HD}-\frac{S}{2H},\qquad
 \beta=\frac{\Delta_+\kappa}{HD}-\frac{S}{2H},
 \tag{R.4}
$$

and their strict positivity is equivalent to $\kappa\gt qS$.

**Proof.**
All $C_i/C_j$ fluxes vanish at (R.1). The balance at $C_i$ equals

$$
p_i(a-\pi_{C_i})+q_i(ra-\pi_{C_i})
       =\frac{a(r-1)}2(q_i-p_i).
$$

Since $r\gt 1$, this vanishes exactly when $p_i=q_i$. The remaining terminal balance is (R.3). Solving its linear equation together with the definition of $\kappa$ gives (R.4). Positivity of $\beta$ is $\kappa\gt qS$, and it implies positivity of $\alpha$, because $\Delta_-\gt \Delta_+$. Conversely these conditions give every balance equation. All edges are positive, so the linear system is irreducible and the invariant composition is unique and globally attracting. $\square$

The equality $\kappa=qS$ gives $\beta=0$. It will occur only as a boundary limit, never as an admissible strictly positive realization.

## 12.2. Full nonreversible spectrum and global symmetry reduction

For an arbitrary trajectory of a fixed realizing generator, let $u=a_t+b_t$, $v=b_t-a_t$, and $z_i(t)=x_{C_i}(t)$.

**Theorem R2 (exact spectral decomposition).**
The equations take the triangular form

$$
\begin{aligned}
 \dot u&=-Su+2\sum_i s_i z_i,\\
 \dot z_i&=s_i u-2s_i z_i+\sum_{j\ne i}t_{ij}(z_j-z_i),\\
 \dot v&=(K-1)(\alpha-\beta)u-\kappa v.
\end{aligned}
\tag{R.5}
$$

The first $d+1$ equations form a reversible Markov system with invariant law $(2/n,1/n,\ldots,1/n)$, rates $0\to i=s_i$, $i\to0=2s_i$, and $i\leftrightarrow j=t_{ij}$. If its gap is $\lambda_{\mathrm{quot}}$, the actual full relaxation rate is

$$
\gamma(Q)=\min\{\lambda_{\mathrm{quot}},\kappa\},\qquad
 \lambda_{\mathrm{quot}}\le\frac{nS}{d}.
 \tag{R.6}
$$

All full eigenvalues are real, although the original chain is generally nonreversible.

**Proof.**
Adding and subtracting the two terminal equations yields (R.5). The quotient rates satisfy detailed balance with the indicated law, so its eigenvalues are real. The triangular system adjoins exactly one eigenvalue, $-\kappa$, proving the first identity. Its Dirichlet form is

$$
\mathcal E(f,f)=\frac2n\sum_i s_i(f_i-f_0)^2
                  +\frac1n\sum_{i\lt j}t_{ij}(f_i-f_j)^2.
$$

The indicator of state $0$ has energy $2S/n$ and variance $2d/n^2$. Its Rayleigh quotient gives the bound in (R.6). $\square$

Let $T=\sum_{i\lt j}t_{ij}$.

**Theorem R3 (lossless optimization over the heterogeneous class).**
Every heterogeneous realization is weakly dominated in spectral relaxation rate by the symmetric realization

$$
s_i=s=S/d,\qquad t_{ij}=t=\frac{2T}{d(d-1)},
 \tag{R.7}
$$

with the same $\alpha,\beta$, target, activity, and entropy production. For this symmetric realization the nonzero full eigenvalues are

$$
-(2s+dt)\quad(d-1\text{ times}),\qquad -ns,\qquad -\kappa.
 \tag{R.8}
$$

Writing

$$
\chi=\frac{4r}{(1+r)^2},\quad
 \xi=\frac{2ah\Delta_+\Delta_-}{HD},\quad
 \zeta=\frac{ahD}{2H},\quad
 \omega=\frac{ah(r-1)}2,
 \tag{R.9}
$$

the exact physical resource costs are

$$
\tau=\frac{3S+\chi\kappa+2T}{n}
            =\frac{3S+\chi\kappa+d(d-1)t}{n},\qquad
 \sigma=\xi\kappa-\zeta S.
 \tag{R.10}
$$

The useful identity $\xi q-\zeta=\omega\gt 0$ holds.

**Proof.**
Average the quotient over all permutations of the intermediates. Its stationary law is invariant under this group. Every permuted Dirichlet form is at least $\lambda_{\mathrm{quot}}\operatorname{Var}(f)$; their average satisfies the same inequality. Hence the averaged quotient gap is no smaller. The value of $\kappa$ is unchanged, so Theorem R2 proves the assertion for the true full rate. Positivity, finiteness, and common interval constraints on the rates are preserved by averaging.

For uniform $s,t$, the subspace $u=0,\sum_i z_i=0$ has eigenvalue $-(2s+dt)$; the remaining nonstationary quotient mode has eigenvalue $-ns$. This gives (R.8).

The driven activity is $a[\alpha(K+r)+\beta(1+Kr)]$, the terminal/intermediate activity is $4S/n$, and the internal activity is $2T/n$. Substitution of (R.4) gives the activity formula. Stationary cancellation of the internal chemical potentials gives

$$
\sigma=ah(\Delta_+\alpha+\Delta_-\beta).
$$

Substitution of (R.4) gives the second formula in (R.10). Direct simplification gives $\xi q-\zeta=\omega$. Thus group averaging has exactly the same two resource costs. Conversely every averaged design belongs to the original class, proving that no optimizer is lost. $\square$

This argument does not apply permutation averaging to an arbitrary nonreversible spectral abscissa. It first uses the exact reversible quotient and retains the additional full-system eigenvalue.

## 12.3. Complete activity–dissipation frontier

A cost pair is Pareto dominated if another admissible pair has both costs no larger and at least one strictly smaller. At required spectral rate $\gamma$, the actual cost set consists of $(\tau(Q),\sigma(Q))$ from the declared strictly positive realizing generators satisfying $\gamma(Q)\ge\gamma$. The feasible upper-budget region consists of pairs $(\bar\tau,\bar\sigma)$ for which some such generator obeys $\tau(Q)\le\bar\tau$ and $\sigma(Q)\le\bar\sigma$. Closures below are Euclidean closures of the explicitly named set. A boundary point of a closed budget region need not be an actual cost pair.

Fix $\gamma\gt 0$, and require the actual rate $\gamma(Q)\ge\gamma$. Put $b=d/n$. By Theorem R3, it is sufficient and necessary to optimize symmetric designs. With

$$
x=S/\gamma,\qquad y=\kappa/\gamma,\qquad z_*=dt/\gamma,
$$

the complete conditions are

$$
x\ge b,\quad y\ge1,\quad y\gt qx,\quad z_*\gt 0,\quad
 z_*\ge1-2x/d.
 \tag{R.11}
$$

The costs become

$$
\frac{n\tau}{\gamma}=3x+\chi y+(d-1)z_*,
 \qquad \frac{\sigma}{\gamma}=\xi y-\zeta x.
 \tag{R.12}
$$

**Theorem R4 (exact two-resource frontier and attainability).**

If $qb\lt 1$, all Pareto-minimal costs are attained and parametrized by $b\le x\lt 1/q$:

$$
\tau(x)=\frac{\gamma}{n}
                [d-1+\chi+(1+2/d)x],\qquad
 \sigma(x)=\gamma(\xi-\zeta x).
 \tag{R.13}
$$

The right endpoint $x=1/q$ belongs only to the closure. An attaining design for each displayed point is

$$
S=x\gamma,\quad \kappa=\gamma,\quad
 s=x\gamma/d,\quad t=\frac{\gamma}{d}(1-2x/d),
 \tag{R.14}
$$

with active rates from (R.4).

Define

$$
\tau_0=\frac{\gamma(d+\chi)}{n},\qquad
 \tau_1=\frac{\gamma}{n}
          [d-1+\chi+(1+2/d)/q],\qquad
 \sigma_*=\frac{\omega\gamma}{q}.
$$

For finite upper budgets $\bar\tau,\bar\sigma$, a strictly positive realization with rate at least $\gamma$ exists exactly when $\bar\tau\ge\tau_0$ and

$$
\begin{cases}
 \displaystyle
 \bar\sigma\ge\gamma\xi
       -\zeta\frac{n\bar\tau-\gamma(d-1+\chi)}{1+2/d},
          &\bar\tau\lt \tau_1,\\[6pt]
 \bar\sigma\gt \sigma_*,&\bar\tau\ge\tau_1.
 \end{cases}
 \tag{R.15}
$$

If $qb\ge1$, the Pareto boundary of the closure of the attainable budget region is the single point

$$
\tau_*=\frac{\gamma}{n}(d+\chi qb),\qquad
 \sigma_*=\omega b\gamma.
 \tag{R.16}
$$

No strictly positive design attains either minimum, and no actual cost pair is Pareto minimal. The exact feasibility conditions for the two upper budgets are

$$
\bar\tau\gt \tau_*,\qquad \bar\sigma\gt \sigma_*.
 \tag{R.17}
$$

The transition $qb=1$ occurs at

$$
r_c=\frac{(d+4)K+d}{dK+d+4},\qquad 1\lt r_c\lt K.
 \tag{R.18}
$$

**Proof.**
For fixed $x$, both costs increase with $y$, and activity increases with $z_*$. Their lower limits therefore use $y=\max(1,qx)$ and $z_*=\max(0,1-2x/d)$, with limits used when a strict inequality prevents attainment. The resulting lower activity is strictly increasing for $x\ge b$: below $d/2$ its slope is $1+2/d$, plus the nonnegative contribution from $y$, and above $d/2$ its slope is $3$, again plus that contribution. The lower entropy has slope $-\zeta$ for $x\lt 1/q$ and slope $\xi q-\zeta=\omega\gt 0$ for $x\gt 1/q$.

When $qb\lt 1$, the only nondominated values are $b\le x\lt 1/q$. Here $x\lt 1\le d/2$, so (R.14) has $t\gt 0$, and $1\gt qx$, so its active rates are strictly positive. Its smallest full eigenvalue magnitude is exactly $\gamma$. The endpoint has $\beta=0$ and cannot be admitted. Below the endpoint activity $\tau_1$, the increasing activity bound limits $x$ to

$$
x\le\frac{n\bar\tau/\gamma-(d-1+\chi)}{1+2/d};
$$

substitution in the decreasing entropy bound proves the first line of (R.15). Above $\tau_1$, every positive realization has entropy strictly greater than $\sigma_*$, whereas the designs (R.14) approach it from above with activity below $\tau_1$. This proves necessity and sufficiency.

When $qb\ge1$, every feasible $x\ge b$ has $y\gt qx$. The increasing lower activity and the identity $\xi q-\zeta=\omega$ imply both strict inequalities in (R.17). Conversely take $x=b,z_*=b,y=qb+\delta$, where $\delta\gt 0$ is sufficiently small. All rates are positive and finite, the actual spectral rate is $\gamma$, and both costs approach (R.16). Each actual pair is therefore dominated by a closer limiting design. Finally, solving $qd/n=1$ for $r$ gives (R.18). $\square$

For moderate contrast, increasing the allowed activity can reduce the required entropy at the exact slope $-d\zeta$ until the limiting endpoint is approached. For strong contrast, the two resource infima belong to the same limiting design. This is a change in the declared resource optimization, not a claim of an unrelated physical phase transition.

## 12.4. Activity-limited spectral speed

**Corollary R5 (sharp speed and its boundary coefficient).**
For any activity budget $\bar\tau\gt 0$,

$$
\sup_{\tau\le\bar\tau}\gamma(Q)
       =\frac{n\bar\tau}{d+\chi\max(1,qb)}.
 \tag{R.19}
$$

The optimum is attained for $qb\lt 1$, and is a nonattained supremum for $qb\ge1$. If $\varepsilon=K-r\downarrow0$ with $K,d,\bar\tau$ fixed, then

$$
\sup_{\tau\le\bar\tau}\gamma(Q)
       \sim\frac{(K+1)n^2}{2K(K-1)d}\bar\tau\,\varepsilon.
 \tag{R.20}
$$

For a prescribed spectral rate,

$$
\inf_{\gamma(Q)\ge\gamma}\frac{\sigma}{\gamma}
       =\omega\max\{b,1/q\},
 \tag{R.21}
$$

and this infimum is not attained with $\beta\gt 0$.

**Proof.**
The activity minimum per required rate follows from (R.13) at $x=b$ or from (R.16). All rates and both costs scale linearly under a common time rescaling, yielding (R.19) and its attainability statements. For (R.20),

$$
q\sim\frac{K^2-1}{2\varepsilon},
 \qquad \chi\longrightarrow\frac{4K}{(K+1)^2};
$$

substitute these into (R.19). The entropy minimum is the endpoint of (R.13) or (R.16), giving (R.21). In either case attainment would require $\beta=0$. $\square$

The entropy cost of a finite target rate can remain finite near the thermodynamic concentration boundary while the activity needed for that rate diverges. Entropy production and total physical activity therefore impose distinct design constraints.

## 12.5. Matching bounds for actual mixing time

Use the convention

$$
t_{\mathrm{mix}}(1/4)
   =\inf\{t:\sup_\mu\|\mu P_t-\pi\|_{\mathrm{TV}}\le1/4\}.
$$

**Theorem R6 (unavoidable activity-limited delay and a matching realization).**
Every heterogeneous realization satisfies

$$
t_{\mathrm{mix}}(1/4)\ge
   \frac{3+\chi q}{n\tau}
      \log\frac{4n}{d+10}.
 \tag{R.22}
$$

For fixed $K,d,\bar\tau\gt 0$, the best mixing time among all positive realizing generators with activity at most $\bar\tau$ has order

$$
\inf_{\tau\le\bar\tau}t_{\mathrm{mix}}(1/4)
       =\Theta\!\left(\frac{1}{\bar\tau(K-r)}\right)
       \quad(r\uparrow K).
 \tag{R.23}
$$

This conclusion does not replace a nonnormal mixing time by the reciprocal of a spectral gap.

**Proof.**
At either terminal the total exit rate from the set $\{A,B\}$ is $S$, independently of the active transitions inside that set. Starting at a terminal, the probability of never having left the set by time $t$ is exactly $e^{-St}$. Its stationary mass is $2/n$, hence

$$
\sup_\mu\|\mu P_t-\pi\|_{\mathrm{TV}}\ge e^{-St}-2/n.
$$

Since $d\ge2$, the logarithm in (R.22) is positive. The time needed to bring this lower bound to $1/4$ is at least $S^{-1}\log[4n/(d+10)]$. Equations (R.4) and (R.10) give $\tau\gt (3+\chi q)S/n$. This proves (R.22), regardless of how large the internal rates are.

For the matching construction set

$$
\gamma=\frac{n\bar\tau}{d+\chi(qb+1)},\qquad
 S=b\gamma,\quad s=t=\gamma/n,\quad
 \kappa=(qb+1)\gamma,
 \tag{R.24}
$$

and reconstruct $\alpha,\beta$ using (R.4). Every rate is positive; in particular $\beta=\Delta_+\gamma/(HD)\gt 0$. The activity is exactly $\bar\tau$, and the full spectral rate is $\gamma$. All quotient deviations decay exactly at rate $\gamma$. With $\rho=(r-1)/(r+1)$, the remaining coordinate obeys

$$
\begin{aligned}
 v(t)-v_*
 &=e^{-\kappa t}(v(0)-v_*)\\
 &\quad+\rho\kappa(u(0)-u_*)
           \frac{e^{-\gamma t}-e^{-\kappa t}}{\kappa-\gamma}.
\end{aligned}
\tag{R.25}
$$

For $r$ sufficiently close to $K$, one has $\kappa\ge2\gamma$. For any initial probability distribution, the sum of leaf absolute deviations is at most $2e^{-\gamma t}$, the $u$ deviation is at most $e^{-\gamma t}$, and (R.25) bounds the $v$ deviation by $4e^{-\gamma t}$. The terminal absolute-deviation sum is exactly $\max(|u-u_*|,|v-v_*|)$. Thus total variation is at most $3e^{-\gamma t}$, and

$$
t_{\mathrm{mix}}(1/4)\le\frac{\log12}{\gamma}.
 \tag{R.26}
$$

In (R.22), $q=\Theta((K-r)^{-1})$. In (R.24), $\gamma=\Theta(\bar\tau(K-r))$. These give the two bounds in (R.23). $\square$

At coincident rates $\kappa=\gamma$, the fraction in (R.25) is interpreted by its limit $t e^{-\gamma t}$. Such a resonance occurs at an activity-optimal moderate-contrast design and may yield a Jordan prefactor; it does not affect the separate boundary mixing-time argument.

## 12.6. An attained optimum under a common finite rate box

The activity constraint permits positive rates to approach zero. A common strictly positive floor changes the boundary statement and must be treated separately. Here a rate box constrains the listed paired prefactors $\alpha,\beta,s_i,t_{ij}$; it does not constrain every directed physical rate to the same interval. In particular, $K\alpha$ may exceed $U$.

**Theorem R7 (complete finite-box relaxation optimum).**
Impose $0\lt \ell\le\alpha,\beta,s_i,t_{ij}\le U$, and set

$$
S_{\max}=\min\!\left\{dU,
       \frac{2[(K-r)U-(Kr-1)\ell]}{r-1}\right\}.
 \tag{R.27}
$$

The target is feasible exactly when $S_{\max}\ge d\ell$. In each feasible case, the largest actual spectral rate is attained and equals

$$
\max\gamma(Q)=\frac nd S_{\max}.
 \tag{R.28}
$$

Without the internal $C_i/C_j$ edges, with the same box on the remaining rates and $d\ge2$, the optimum is $2S_{\max}/d$.

**Proof.**
Balance (R.3) and the box imply

$$
d\ell\le S\le dU,\qquad
 S\le\frac{2(\Delta_+U-\Delta_-\ell)}{r-1}.
$$

These are necessary, and they give the upper bound in (R.28) by (R.6). When $S_{\max}\ge d\ell$, choose

$$
s_i=S_{\max}/d,\quad t_{ij}=U,\quad
 \alpha=U,\quad
 \beta=\frac{\Delta_+U-(r-1)S_{\max}/2}{\Delta_-}.
 \tag{R.29}
$$

Then $\ell\le\beta\le U$, because $\Delta_+\lt \Delta_-$, and every other rate lies in the box. The leaf-difference eigenvalue magnitude is $2S_{\max}/d+dU\ge nS_{\max}/d$. The terminal eigenvalue magnitude is

$$
H(U+\beta)+S_{\max}\gt 2U+S_{\max}\ge nS_{\max}/d.
$$

The remaining quotient eigenvalue has magnitude $nS_{\max}/d$, proving attainment and feasibility.

With no internal edges, permutation averaging is still valid. The leaf-difference eigenvalue becomes $2S/d$, and (R.29) without the internal rates attains $2S_{\max}/d$; the other eigenvalues are no smaller. $\square$

Adding the internal passive edges increases these maximal rates by exactly $n/2$. Those edges produce no entropy at the prescribed equal intermediate concentrations, but the attaining construction consumes additional activity $d(d-1)U/n$. It does not provide cost-free acceleration. At the finite-box concentration boundary, $S_{\max}=d\ell$ and the optimum is $n\ell$, which is positive. The vanishing speed in (R.20) concerns the distinct regime $r\uparrow K$ at a fixed total activity budget.

## 12.7. Scope

The exact Pareto formula applies to the declared complete-interior network and midpoint target, for all heterogeneous positive finite rates in that class. It does not solve fastest relaxation for arbitrary target compositions or arbitrary graphs. The terminal-set lower bound does not require a uniform internal design and remains valid with unrestricted internal acceleration. Physical channel activity, channel-resolved entropy, actual spectral relaxation, and total-variation mixing have been kept distinct.

The symmetry method and reversible variational formulas are established techniques [B2004,B2009]. The exact quotient makes them applicable to this nonreversible design problem. General thermodynamic spectral constraints [KOI2024] and constrained optimization of cycle currents [MZB2026,YD2026] are complementary precedents. The latter use different performance objectives; an optimized steady current does not by itself determine a mixing time. The present comparison is limited to the cited inspected results, including incomplete supplementary-material coverage documented separately.

# 13. Interpretation, evidence, and limits

The stationary and dynamical questions require distinct quantities. A dimensionless rate-contrast ratio determines whether a finite design can exist, but is invariant under multiplying all rates by a common positive number. It therefore cannot fix a physical waiting time. The activity budget in Sections 11-12 removes that time-rescaling freedom. Entropy production is a third quantity: passive transitions between equal stationary concentrations have zero entropy production and still consume activity. Counting those transitions is essential to the optimization.

Theorems M4-M5 turn the qualitative possibility of slow approach to a thermodynamic extremum into exact quantified design statements. Theorem M4 covers arbitrary fixed passive graphs and every positive realization of a fixed harmonic profile. Theorem M5 covers all profiles in the original parallel-path family uniformly, including profiles varying with the concentration gap. Its factor $W/(K-r)$ separates a thermodynamic gap from the occupancy pattern that actually becomes trapped. Neither conclusion is a new graph classification of convex stationary attainability. Theorem R4 instead gives exact simultaneous resource feasibility in a larger but specifically declared network at a midpoint target. Its lossless reduction is justified for every heterogeneous realization by Theorems R1-R3. These are different scopes, not an asserted solution of arbitrary-graph nonreversible fastest mixing.

The strict endpoint inequalities have a physical meaning. At a limiting optimum with $\beta=0$, one physical reaction channel has been removed. Such a point can be approached with positive rates but cannot be called attained in the declared model. Likewise, an earlier boundary produced by a common lower rate floor is different from the thermodynamic limit $r\uparrow K$ with rates allowed to approach zero. Theorem R7 makes that distinction explicit.

![Actual total-variation mixing times for declared constructive designs, not measured values of the all-design optimum. The fixed-profile floating example slows as the thermodynamic gap closes, the terminal-anchored example remains bounded, and the original-family profile-coalescence examples follow different crossover regimes. All curves use stationary activity one.](figures/boundary_mixing.png)

![Exact resource frontiers at a required actual spectral rate for the complete-interior model. The moderate-contrast segment consists of admissible designs except for its hollow limiting endpoint. In the strong-contrast panel, the marked point is the minimum of the closed budget region; every admissible budget lies strictly above it in both coordinates.](figures/resource_frontier.png)

The computational evidence has three roles. Exact rational baseline checks reconstruct stationary rates, compare finite-contrast formulas with directed cuts, and verify dissipation identities. Separate species-balance linear programs test the unreduced feasibility problem. New finite diagnostics check harmonic-profile constructions, their total-variation semigroups, heterogeneous full-generator eigenvalues, independently formulated resource linear programs, finite-box constructions, and the explicit relaxation formulas. These are finite reproducibility checks, not proofs for all real parameters. The preceding analytic proofs establish the general assertions; the accompanying reproduction record states actual test counts and tolerances.

The exact baseline statements in Sections 2-10 are retained, including the robust rational obstruction and their declared restrictions. Convex separation, Hoffman circulation, reversible Dirichlet variational principles, and symmetry averaging remain credited as established mathematics. Prior thermodynamic work [1,2] supplies necessary concentration constraints; it is not criticized for asserting an unproved universal common-rate sufficiency statement. Work on molecular templating [L16] already identifies qualitative speed issues near pseudo-equilibrium saturation. General entropy-versus-spectrum bounds [KOI2024], reversible fastest mixing [B2004,B2009], and constrained current optimization [MZB2026,YD2026] provide distinct precedents. Resource-dependent target holding and enzyme-cost optimization [L11,L12] are also established. This manuscript's claims concern the exact quantified results proved here, rather than the introduction of resource constraints themselves.

The literature review is bounded. The final Newton main text and an earlier versioned author preprint were inspected, but the final supplement was not exhaustively compared. The nearly uncoupled-chain source [L18] was available only at abstract level. The Mottes--Zhu--Brenner comparison uses its versioned main text and the specified cycle-current example; the Yang--Dill supplement was not exhaustively inspected. Such limits preclude a certificate of global priority. No new theorem is asserted for nonlinear global stability, unknown-network reconstruction, changing controls in time, all arbitrary target compositions, or uniform constants as the number of states tends to infinity. The manuscript supplies written proofs and reproducible finite checks; it does not claim external peer review or a completed machine-checked Lean proof.

The resulting design lesson is precise within these assumptions: a concentration target can force a bottleneck in every static implementation, but approaching a thermodynamic bound does not by itself force slow mixing. The profile and the permitted fast connections decide that question. When a true spectral specification is imposed, activity and physical-channel dissipation form a joint feasibility problem whose attained and limiting boundaries must be kept separate.

# References

1. S. Liang, P. De Los Rios, D. M. Busiello, *Thermodynamic Bounds on Symmetry Breaking in Linear and Catalytic Biochemical Systems*, Physical Review Letters 132, 228402 (2024). DOI: [10.1103/PhysRevLett.132.228402](https://doi.org/10.1103/PhysRevLett.132.228402).
2. S. Liang, P. De Los Rios, D. M. Busiello, *Thermodynamic Space of Chemical Reaction Networks*, Physical Review X 16, 041026 (2026). DOI: [10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5). Accepted preprint [arXiv:2407.11498v4](https://arxiv.org/html/2407.11498v4), 16 September 2026.
3. C. Maes and K. Netočný, *Heat Bounds and the Blowtorch Theorem*, Annales Henri Poincaré 14, 1193-1202 (2013). DOI: [10.1007/s00023-012-0214-8](https://doi.org/10.1007/s00023-012-0214-8). [Author manuscript](https://fys.kuleuven.be/english/staff/christ/files/pdf/pub/heatbouds.pdf).
4. A. Hoppe, S. Hoffmann, H.-G. Holzhütter, *Including metabolite concentrations into flux balance analysis: thermodynamic realizability as a constraint on flux distributions in metabolic networks*, BMC Systems Biology 1, 23 (2007). DOI: [10.1186/1752-0509-1-23](https://doi.org/10.1186/1752-0509-1-23). Source metadata and access scope are recorded in the accompanying source inventory.
5. D. De Martino, *Thermodynamics of biochemical networks and duality theorems*, Physical Review E 87, 052108 (2013). DOI: [10.1103/PhysRevE.87.052108](https://doi.org/10.1103/PhysRevE.87.052108). The publisher abstract and metadata were inspected; a claim of full-text comparison is not made here.

6. A. Akbari, J. T. Yurkovich, D. C. Zielinski, B. O. Palsson, *The quantitative metabolome is shaped by abiotic constraints*, Nature Communications 12, 3178 (2021). DOI: [10.1038/s41467-021-23214-9](https://doi.org/10.1038/s41467-021-23214-9). Relevant Results and Methods passages were available through indexed primary text; the detailed access scope is recorded in the source inventory.

**[L03]** Jeremy A. Owen; Todd R. Gingrich; Jordan M. Horowitz. *Universal Thermodynamic Bounds on Nonequilibrium Response with Biochemical Applications*. Physical Review X 10, 011066 (2020). DOI: [10.1103/PhysRevX.10.011066](https://doi.org/10.1103/PhysRevX.10.011066).

**[L04]** Robin Bebon; Thomas Speck. *Mutual Linearity Is a Generic Property of Steady-State Markov Networks*. Physical Review Letters 136, 137401 (2026). DOI: [10.1103/jcm3-57d8](https://doi.org/10.1103/jcm3-57d8).

**[L05]** Ruicheng Bao; Shiling Liang. *Nonlinear Response Identities and Bounds for Nonequilibrium Steady States*. arXiv:2412.19602v6; no journal publication verified. DOI: [10.48550/arXiv.2412.19602](https://doi.org/10.48550/arXiv.2412.19602).

**[L06]** Ruicheng Bao; Shiling Liang. *Exact Finite Response of Higher-Order Statistics in Nonequilibrium Networks*. Chinese Physics Letters 43(10), 100002 (2026). DOI: [10.1088/0256-307X/43/10/100002](https://doi.org/10.1088/0256-307X/43/10/100002).

**[L07]** Shiling Liang; Ruicheng Bao. *A Universal Control Budget for First-Passage Kinetics*. arXiv:2608.06368v2; no journal publication verified. DOI: [10.48550/arXiv.2608.06368](https://doi.org/10.48550/arXiv.2608.06368).

**[L08]** Ruicheng Bao; Shiling Liang. *Exact First-Passage Time Response Theory from Steady-State Response*. arXiv:2608.11202v1; no journal publication verified. DOI: [10.48550/arXiv.2608.11202](https://doi.org/10.48550/arXiv.2608.11202).

**[L09]** Sara Dal Cengio; Pedro E. Harunari; Vivien Lecomte; Matteo Polettini. *Mutual Multilinearity of Nonequilibrium Network Currents*. SciPost Physics 19, 111 (2025); arXiv:2502.04298v2 revised 2026-01-13. DOI: [10.21468/SciPostPhys.19.4.111](https://doi.org/10.21468/SciPostPhys.19.4.111).

**[L11]** Dmitri S. Pavlichin; Yihui Quek; Tsachy Weissman. *Minimum Power to Maintain a Nonequilibrium Distribution of a Markov Chain*. arXiv:1907.01582v1; no journal publication verified. DOI: [10.48550/arXiv.1907.01582](https://doi.org/10.48550/arXiv.1907.01582).

**[L12]** Elad Noor; Avi Flamholz; Arren Bar-Even; Dan Davidi; Ron Milo; Wolfram Liebermeister. *The Protein Cost of Metabolic Fluxes: Prediction from Enzymatic Rate Laws and Cost Minimization*. PLoS Computational Biology 12(11), e1005167 (2016). DOI: [10.1371/journal.pcbi.1005167](https://doi.org/10.1371/journal.pcbi.1005167).

**[L14]** László Lovász. *Flows on measurable spaces*. Geometric and Functional Analysis 31, 402–437 (2021). DOI: [10.1007/s00039-021-00561-9](https://doi.org/10.1007/s00039-021-00561-9).

**[L15]** Andreas Dechant. *Finite-Frequency Fluctuation-Response Inequality*. Physical Review Letters 136, 207101 (2026). DOI: [10.1103/3hs9-dz3d](https://doi.org/10.1103/3hs9-dz3d).

**[L16]** Benjamin Qureshi; Jenny M. Poulton; Thomas E. Ouldridge. *Thermodynamic limits in far-from-equilibrium molecular templating networks*. Newton 2, 100302 (2026); online 2025-11-14. DOI: [10.1016/j.newton.2025.100302](https://doi.org/10.1016/j.newton.2025.100302).

**[L18]** Refael Hassin; Moshe Haviv. *Mean Passage Times and Nearly Uncoupled Markov Chains*. SIAM Journal on Discrete Mathematics 5(3), 386–397 (1992). DOI: [10.1137/0405030](https://doi.org/10.1137/0405030).

**[B2004]** S. Boyd, P. Diaconis, and L. Xiao, “Fastest Mixing Markov Chain on a Graph,” *SIAM Review* **46**(4), 667–689 (2004). DOI: [10.1137/S0036144503423264](https://doi.org/10.1137/S0036144503423264). Prescribed nonuniform reversible laws are treated in §6.

**[B2009]** S. Boyd, P. Diaconis, P. A. Parrilo, and L. Xiao, “Fastest Mixing Markov Chain on Graphs with Symmetries,” *SIAM Journal on Optimization* **20**(2), 792–819 (2009). DOI: [10.1137/070689413](https://doi.org/10.1137/070689413).

**[KOI2024]** A. Kolchinsky, N. Ohga, and S. Ito, “Thermodynamic bound on spectral perturbations, with applications to oscillations and relaxation dynamics,” *Physical Review Research* **6**, 013082 (2024). DOI: [10.1103/PhysRevResearch.6.013082](https://doi.org/10.1103/PhysRevResearch.6.013082). The comparison uses the main spectral bounds and §IV; not every appendix proof was audited.

**[MZB2026]** F. Mottes, Q.-Z. Zhu, and M. P. Brenner, “Gradient-based optimization of exact stochastic kinetic models,” [arXiv:2601.14183v2](https://arxiv.org/html/2601.14183v2) (5 March 2026), §§S7–S7.1. The fixed-budget example concerns a three-state cycle current and an unweighted sum of rate constants. No journal publication is asserted here.

**[YD2026]** Y.-J. Yang and K. A. Dill, “Nonequilibrium theory for molecular machine design,” *Physical Review Research* **8**, 043104 (2026). DOI: [10.1103/c8kc-rklj](https://doi.org/10.1103/c8kc-rklj). The comparison uses the principal fixed-traffic and cycle-current design statements in §§II–III; the supplement was not exhaustively compared.
