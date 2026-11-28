---
title: "Conserved-resource response in reversible enzyme networks"
subtitle: "Exact envelopes, singular resource geometry, and a sharp gain–throughput frontier"
author: "Wen Weixiang"
date: "28 November 2026"
lang: en
---

# Abstract

Thermodynamic response bounds usually specify kinetic-rate or free-concentration inputs. A conserved-total input also changes sequestration, introducing a resource feedback that can dominate the free modified/unmodified substrate ratio. We establish an exact response theory for reversible enzymes sharing two free substrate states. For two enzymes, we retain total-enzyme monotonicity and the sharp occupancy envelope, and determine the kinetic supremum for every choice of substrate and enzyme totals, including the subcritical regime and its two competing extremal mechanisms. For any finite number of parallel single-complex enzymes, an affinity-controlled denominator and a constructive two-channel reduction give exact signed response envelopes at fixed occupancy geometry. At fixed totals, the absolute response to an arbitrary simultaneous logarithmic total perturbation is unbounded if and only if a nonempty proper enzyme subset has total equal to the substrate total and the perturbation is transverse to that equality. This criterion covers intersections of resource surfaces and yields a sharp universal safeguard for common dilution. It also permits an enzyme with zero net catalytic current to have unbounded total-input response. Finally, in the critical two-enzyme system with a fixed bimolecular association-rate ceiling, we determine the exact high-gain optimal throughput: the maximal flux under response at least \(h\) is asymptotic to \(KE^2 C_*(k)h^{-2}\), where the optimal coefficient is determined by a unique scalar algebraic root. Strictly positive reversible mechanisms attain every asserted supremum as a limit at the specified fixed resources. A self-contained contraction argument verifies global attraction for the elementary realizations. The claims concern deterministic steady response and the stated network class; they do not assert a general chemical-network theorem, a noise bound, or a universal speed frontier.


# Reader summary

An enzyme-total input changes two things at once: catalytic capacity and
the amount of substrate bound to enzymes. The second effect is a resource
feedback. If almost all substrate can be held in a selected enzyme pool,
changing that pool's capacity can strongly alter the small remaining
free substrate. The exact criterion below says which resource equalities
allow this effect to become arbitrarily large and which perturbation
directions cancel it.

For example, with three enzyme totals all equal to one and substrate
total two, any pair forms a critical occupied pool. Changing the first
enzyme total alone is transverse to a critical pool containing it and
can produce arbitrarily large response over admissible mechanisms.
Changing all three enzyme totals and the substrate total by the same
percentage is tangent to every such equality and retains a universal
finite response bound. These statements compare model designs; every
fixed strictly positive mechanism remains smooth.

Large response also has a throughput limitation once association rates
have a fixed ceiling. In the critical two-enzyme system, raising the
required response by a large factor reduces the best attainable flux
by the square of that factor, asymptotically. The paper proves both an
upper bound for all allowed mechanisms and positive reversible designs
that reach the optimal leading coefficient. This result concerns flux
at a stationary state and does not supply a stochastic precision or
finite-observation-time guarantee.

# 1. Questions, results, and scope

## 1.1 Conserved inputs change the response problem

Owen, Talla, Biddle, and Gunawardena [1] derive thermodynamic bounds for a reversible covalent switch in limiting substrate regimes, and ask whether the high-substrate bound extends to arbitrary abundance and whether conserved enzyme totals control the response monotonically. The measured output is the ratio of the two **free** substrate concentrations. A conserved total differs from a chemostatted free concentration because input changes redistribute substrate among all free and enzyme-bound forms.

For two enzymes with totals \(e,f\), substrate total \(S\), and fixed cycle affinity \(\log\chi=2\log k>0\), the kinetic supremum of the logarithmic response \(H_e\) is infinite precisely at \(S=e\). This does not mean that one fixed positive model is singular there: its steady state and response are smooth. Divergence concerns a sequence of different strictly positive mechanisms, each evaluated using a derivative that holds its own kinetics fixed.

The distinction also matters operationally. If every elementary rate is multiplied by \(c>0\), the vector field, flux, and nonzero linear relaxation rates are multiplied by \(c\), whereas the steady state, total-input response, and affinities stay fixed. Thus a universal gain–throughput bound requires a rate resource. We use a common ceiling \(K\) on specified bimolecular association rates, without imposing the same numerical ceiling on release rates of different physical units.

## 1.2 Main results and how to read them

The paper gives three connected sets of results.

First, Sections 2–7 establish the exact positive two-enzyme model, its elementary reversible realization, both response signs, the occupancy-conditioned sharp bound, and fixed-resource critical and above-critical constructions. Section 8 completes its full resource frontier. If \(a_0=(k+1)/(k-1)\) and
\[
q(t)=
\begin{cases}
(1-\sqrt{1-t})/2,&0\lt t\le1,\\
1,&t>1,
\end{cases}
\]
the exact subcritical supremum is
\[
\mathcal H(S,e,f;k)
=\max\left\{\frac{e}{a_0(e-S)},\frac{1}{a_0-q(S/f)}\right\}
\qquad(0\lt S\lt e).
\]
The value at \(t=1\) is \(1/2\), not its right limit. A jump of the optimized envelope at \(S=f\) can therefore coexist with smooth response in every individual mechanism.

Second, Section 9 treats \(m\ge2\) parallel single-complex enzymes with totals \(e_i\). The catalytic ratios \(\rho_i\) obey \(\max\rho_i/\min\rho_i\le k^2\). For a perturbation \(e_i(t)=e_i e^{h_it}\), \(S(t)=S e^{h_0t}\), Theorem M2 gives an exact finite list of channel-pair expressions for the signed response envelopes at each fixed geometry. Theorem M3 then proves
\[
\sup |H_h|=\infty
\quad\Longleftrightarrow\quad
\exists\,\varnothing\ne A\subsetneq\{1,\ldots,m\}:
\ S=\sum_{i\in A}e_i,\quad
\sum_{i\in A}e_i h_i-S h_0\ne0.
\]
The quantifier is existential over all critical subsets, including at intersections. Perturbations tangent to every critical equality stay uniformly bounded. In particular, scaling all totals together gives the sharp strict bound
\[
|H_{\mathrm{co}}|\lt (k-1)/2.
\]
The finite pair reduction is exact at fixed geometry. The singular-set classification is exact at fixed totals. We do not claim a closed-form finite optimal value in every resource region for arbitrary \(m\).

Third, Section 10 restricts to the elementary two-enzyme mechanism at \(S=e=E\), \(f=F\), \(\chi=k^2>1\). With all four association rates at most \(K\), let \(J_{\max}(h)\) be the supremum of positive stationary cycle flux over mechanisms with \(H_e\ge h\). We prove
\[
\lim_{h\to\infty}\frac{h^2J_{\max}(h)}{KE^2}=C_*(k),
\quad
C_*(k)=\frac{(s_*-1)^3(s_*+1)}{(2s_*^2+s_*+2)^2},
\]
where \(1\lt s_*\lt k\) uniquely solves
\[
s_*^3(2s_*+1)=k^2(s_*+2).
\]
A finite-gain inequality with this leading coefficient and a fixed offset holds for all positive mechanisms. The matching family keeps all totals, the cycle affinity, and the substrate standard-potential difference fixed. Section 11 proves that each elementary realization is globally attracting and computes the slowing rate of the matching family. This family calculation is not a universal optimal-speed theorem.

## 1.3 Relation to the closest existing results

The general existence and uniqueness of the two-enzyme steady state and its reduction from more elaborate enzyme mechanisms are already established [1,3]. Enzyme sequestration, ultrasensitivity, and resource competition are also established phenomena [4,5,8]. The earlier two-enzyme results retained here answer the finite-total question in [1] and provide the foundation for the larger resource geometry.

Thermodynamic response inequalities for finite Markov networks [2] control changes of transition rates. Their covalent-switch application uses free enzyme concentrations or the low-substrate regime. The conserved-input derivative here contains additional self-consistent occupancy feedback. Qian [6] already studies reversible covalent cycles and thermodynamic driving; we do not introduce that model. Reaction-rate response–fluctuation inequalities [7], support-size bounds for kinetic schemes [9], and equilibrium sharpness bounds with undepleted free ligand [10] concern different inputs or reservoirs and are not violated by the present results.

General sign-sensitivity methods for conserved quantities [13] and structural sensitivity theory [14] precede this work. Ramesh and Krishnan [15] classify biphasic responses from sequestration and shared enzymes in several signaling motifs. Accordingly, neither sign reversal nor regulation by binding alone is claimed as a newly discovered mechanism. The distinctions are the sharp finite-affinity response envelope, the complete subset-resource and input-direction criterion, and their positive-kinetic realizations for every finite channel count.

Deshpande and Ouldridge [16] optimize sequestration subject to throughput requirements with maintained free substrate and product concentrations. The OpEn framework [17] optimizes enzyme use at specified metabolite concentrations, thermodynamics, total enzyme, and elementary-rate limits. The new throughput result instead couples free concentrations through finite conserved substrate and imposes a lower bound on the total-enzyme response. Its contribution is the all-mechanism \(h^{-2}\) law and exact attainable coefficient under that feedback, rather than the introduction of kinetic budgets.

Recent thermodynamic-space theory [18] bounds stationary concentrations and affinities in general chemical reaction networks. Its network scope is broader; our response-derivative extrema and critical resource classification are different objects in a deliberately narrower class. Monotone chemical-network and futile-cycle convergence theory [19,20] supplies important precedents for stability. Our explicit contraction proof makes the realizations self-contained and is not counted as the discovery of global convergence.

The comparisons are restricted to the primary material actually examined. In particular, the full texts of [11,12] were unavailable in the earlier review, and [14,19,20] were checked through primary abstracts or publication records rather than a complete proof audit. No proof in this paper depends on an unseen theorem from those sources. Section 12 states further scope and evidence limits.

## 1.4 Notation and proof structure

| Symbol | Meaning and scope |
| --- | --- |
| \(x,y\), \(r=y/x\), \(w=x+y\) | Free substrate concentrations, their ratio, and their sum |
| \(S\); \(e,f\) or \(e_i\) | Conserved substrate and enzyme totals |
| \(u,v\) or \(u_i\); \(\beta_i\) | Complex occupancies and directional binding fractions |
| \(k>1\), \(h_\infty=(k-1)/2\) | Square-root affinity factor and high-substrate response constant |
| \(M=w+\sum_i e_i u_i(1-u_i)\) | Positive resource denominator scale |
| \(H_e,H_f,H_h\) | Logarithmic steady response to the specified total perturbation |
| \(J\), \(K\), \(C_*(k)\) | Cycle flux, bimolecular rate ceiling, and sharp large-gain throughput coefficient |

The two-enzyme equations and numerical labels are used in Sections 2–7. Labels S, M, T, and D distinguish the full resource frontier, multichannel response, throughput, and dynamics arguments. Local letters in the throughput optimization and elementary-rate section are redefined explicitly and do not change the earlier coefficient model. Each proof includes its own boundary and positive-realizability argument.


# 2. Exact steady model and response variables

## 2.1 Positive reduced model

Let $x,y>0$ denote the free concentrations of unmodified and modified substrate. Let $e,f>0$ denote the conserved totals of the forward and reverse enzymes, and let $S>0$ be total substrate. All eight kinetic coefficients

$$
a,b,c,d,A,B,C,D
$$

are strictly positive. Put

$$
D_E=1+ax+by,\qquad D_F=1+cx+dy.
\tag{1}
$$

The steady equations are

$$
G(x,y)=e\frac{Ax-By}{D_E}-f\frac{Dy-Cx}{D_F}=0,
\tag{2}
$$

$$
T(x,y)=x+y+e\frac{ax+by}{D_E}
              +f\frac{cx+dy}{D_F}=S.
\tag{3}
$$

For comparison with [1], $a,b,c,d$ are the reciprocals of its four total generalized Michaelis-Menten constants, and $(A,B,C,D)$ correspond to $(c_0^E,c_1^E,c_0^F,c_1^F)$. Equations (2)-(3) are its steady reduction. Our mathematical theorems are stated for this explicit positive coefficient model. Their interpretation for more elaborate mechanisms uses the established reduction in [1,3]; we do not assert a new graph-theoretic reduction. Section 3 derives an elementary realization directly, so all extremal constructions are independent of that external reduction.

The dimensionless cycle affinity and the common steady flux are

$$
\mathcal A=\log\chi,\qquad \chi=\frac{AD}{BC},\qquad
J=e\frac{Ax-By}{D_E}=f\frac{Dy-Cx}{D_F}.
\tag{4}
$$

Physical chemical work per completed cycle is $k_BT\mathcal A$. Fuel and waste activities are chemostatted and absorbed into effective rates; the driven cycle is not a closed fuel-free equilibrium system.

The response of interest is

$$
H_e=\left.\frac{\partial\log(y/x)}{\partial\log e}\right|_{S,f,\,\mathrm{kinetics}},\qquad
H_f=\left.\frac{\partial\log(y/x)}{\partial\log f}\right|_{S,e,\,\mathrm{kinetics}}.
\tag{5}
$$

These are derivatives along the locally unique steady branch. The next result establishes that this branch is globally well defined.

## 2.2 Existence, uniqueness, and smoothness

**Proposition 1 (known uniqueness, self-contained proof).** For every positive choice of coefficients and totals, (2)-(3) has exactly one positive solution. This solution is a smooth function of the positive parameters.

**Proof.** Direct differentiation gives

$$
G_x=\frac{e[A+(Ab+aB)y]}{D_E^2}
    +\frac{f[C+(Cd+cD)y]}{D_F^2}>0,
\tag{6}
$$

$$
G_y=-\frac{e[B+(Ab+aB)x]}{D_E^2}
    -\frac{f[D+(Cd+cD)x]}{D_F^2}\lt 0,
\tag{7}
$$

$$
T_x=1+\frac{ea}{D_E^2}+\frac{fc}{D_F^2}>0,\qquad
T_y=1+\frac{eb}{D_E^2}+\frac{fd}{D_F^2}>0.
\tag{8}
$$

The conservation curve in the closed first quadrant connects a unique positive point on each coordinate axis. Indeed, $T(x,0)$ and $T(0,y)$ increase continuously from zero to infinity. Between the intercepts, the implicit function theorem makes the curve a graph $y=y(x)$ with derivative $-T_x/T_y\lt 0$. Along it, $G$ has derivative $G_x-G_yT_x/T_y>0$. At the $y$-axis intercept $G\lt 0$; at the $x$-axis intercept $G>0$. The intermediate value theorem and strict increase give exactly one zero, and it lies in the positive quadrant. Finally,

$$
\Delta:=G_xT_y-G_yT_x>0
\tag{9}
$$

at every positive point. The implicit function theorem gives smooth parameter dependence near each solution, and uniqueness joins these local branches. $\square$

**Lemma 2 (flux sign and ratio interval).** The sign of $J$ is the sign of $AD-BC$. If $\chi>1$, then

$$
\frac CD\lt r:=\frac yx\lt \frac AB.
\tag{10}
$$

If $\chi\lt 1$, the inequalities reverse. If $\chi=1$, then $r=A/B=C/D$ and $J=0$.

**Proof.** Equation (2) rearranges to

$$
r=\frac{(e/D_E)A+(f/D_F)C}{(e/D_E)B+(f/D_F)D}.
\tag{11}
$$

This is a strictly weighted average of $A/B$ and $C/D$, with weights $(e/D_E)B$ and $(f/D_F)D$. The sign assertion follows from $J=ex(A-Br)/D_E$. The coincident-ratio case follows directly. $\square$

# 3. Elementary reversible realization and affinity

**Proposition 3 (no hidden feasibility relaxation).** Every positive eight-tuple in Section 2 is realized by two elementary one-complex reversible enzyme mechanisms. Their effective cycle forward/reverse rate-product ratio is $AD/(BC)$.

**Proof.** For $E$, use

$$
E+X\ \rightleftharpoons\ Z_E\ \rightleftharpoons\ E+Y.
\tag{12}
$$

Write $p_{E0},p_{E1}$ for association rates from $X,Y$, and $q_{E0},q_{E1}$ for releases to $X,Y$. Choose

$$
q_{E0}=B/b,\quad q_{E1}=A/a,\quad
p_{E0}=a(q_{E0}+q_{E1}),\quad
p_{E1}=b(q_{E0}+q_{E1}).
\tag{13}
$$

At steady state,

$$
Z_E=(ax+by)E_{\mathrm{free}},\quad
E_{\mathrm{free}}=e/D_E,
\tag{14}
$$

and net production of $Y$ through this enzyme equals
$q_{E1}Z_E-p_{E1}E_{\mathrm{free}}y=e(Ax-By)/D_E$.
For $F+X\rightleftharpoons Z_F\rightleftharpoons F+Y$, choose

$$
q_{F0}=D/d,\quad q_{F1}=C/c,\quad
p_{F0}=c(q_{F0}+q_{F1}),\quad
p_{F1}=d(q_{F0}+q_{F1}).
\tag{15}
$$

Its net production of $X$ is $f(Dy-Cx)/D_F$, and $Z_F=f(cx+dy)/D_F$. Conservation of $X,Y,Z_E,Z_F$ gives (3). Every displayed rate is positive. Around the forward catalytic cycle,

$$
\frac{p_{E0}q_{E1}p_{F1}q_{F0}}
     {q_{E0}p_{E1}q_{F1}p_{F0}}
=\frac{AD}{BC}.
\tag{16}
$$

Thus the extremal constructions below are genuine elementary mechanisms. $\square$

For clarity, local detailed balance can be imposed explicitly. In fixed reference concentration units define

$$
K_1=p_{E0}/q_{E0},\quad K_2=q_{E1}/p_{E1},\quad
K_3=p_{F1}/q_{F1},\quad K_4=q_{F0}/p_{F0}.
$$

Measure standard chemical potentials in units of $k_BT$. Set those of $X,E,F$ to zero, and take

$$
\mu_{Z_F}=\log K_4,\quad
\mu_Y=\log(K_3K_4),\quad
\mu_{Z_E}=\log(K_2K_3K_4).
\tag{17}
$$

Couple the first oriented association step to a chemostatted fuel-to-waste conversion with chemical-potential difference $\log\chi$. For that step the reactant-minus-product potential is $\log\chi-\mu_{Z_E}=\log K_1$; the other three differences are $\log K_2,\log K_3,\log K_4$. This verifies local detailed balance on every edge. Standard potentials may vary between mechanisms; a fixed cycle affinity does not impose a fixed potential landscape. In particular $\mu_Y-\mu_X=\log(D/C)$. The general sharpness families below need not preserve this difference. The critical family in Section 7 does preserve it, as well as the fuel driving. No sharpness claim is made for the additional constraint of fixing every standard potential.

# 4. Monotonicity for every affinity

**Theorem 4 (total-enzyme response signs).** At every positive steady state,

$$
\operatorname{sign}H_e=\operatorname{sign}(\chi-1),\qquad
\operatorname{sign}H_f=-\operatorname{sign}(\chi-1).
\tag{18}
$$

Consequently the free substrate ratio is strictly increasing in $e$ and strictly decreasing in $f$ when $\chi>1$, throughout the positive parameter domain. At equilibrium $\chi=1$, both responses vanish identically. Opposite driving reverses the signs.

**Proof.** Define $U_E=ax+by$ and $U_F=cx+dy$. Differentiate the two original equations with respect to $e$, while keeping $S,f$ and kinetics fixed. Cramer's rule and (9) give

$$
H_e=\frac{J}{xy\Delta}
\left[x+y+\frac{fU_F}{D_F^2}+\frac{eU_E}{D_ED_F}\right].
\tag{19}
$$

Here is a direct algebraic verification. With $v_E=(Ax-By)/D_E$ and $u=U_E/D_E$, implicit differentiation yields

$$
x_e=\frac{-v_ET_y+G_yu}{\Delta},\qquad
y_e=\frac{v_ET_x-G_xu}{\Delta}.
$$

The identities

$$
xT_x+yT_y=x+y+\frac{eU_E}{D_E^2}+\frac{fU_F}{D_F^2},
$$

$$
xG_x+yG_y=J(D_E^{-1}-D_F^{-1})
$$

reduce $e(y_e/y-x_e/x)$ to (19). The corresponding calculation for $f$ gives

$$
H_f=-\frac{J}{xy\Delta}
\left[x+y+\frac{eU_E}{D_E^2}+\frac{fU_F}{D_ED_F}\right].
\tag{20}
$$

All factors except $J$ and the displayed minus sign are strictly positive. Lemma 2 proves (18). Global strict monotonicity follows because Proposition 1 provides a smooth branch for every positive total and its derivative has the specified strict sign. $\square$

# 5. Exact response decomposition and sharp occupancy envelope

From now through Section 8, assume $\chi=k^2>1$, with $k>1$. Define the enzyme occupancies and the conditional binding contributions

$$
u=\frac{ax+by}{D_E},\quad v=\frac{cx+dy}{D_F},\qquad
\beta_E=\frac{by}{ax+by},\quad \beta_F=\frac{dy}{cx+dy}.
\tag{21}
$$

All four quantities lie strictly between zero and one. Occupancy is not a substrate modification fraction. Put $w=x+y$ and

$$
M=w+eu(1-u)+fv(1-v),\qquad
\Lambda=w+(1-v)(eu+fv),
\tag{22}
$$

$$
Z=e(1-u)+f(1-v),\quad
P_E=u(w+vZ),\quad P_F=v(w+uZ),
\tag{23}
$$

$$
R=vx+uy+uvZ.
\tag{24}
$$

The flux contribution to logarithmic inverse response is

$$
\kappa=\frac{Dr}{Dr-C}+\frac{Br}{A-Br},\qquad
\kappa_*:=\frac{k+1}{k-1}.
\tag{25}
$$

**Lemma 5 (affinity contribution).** One has $\kappa\ge\kappa_*>1$, with equality exactly when $r=\sqrt{AC/(BD)}$.

**Proof.** Let $\ell=C/D$ and $t=r/\ell$. Lemma 2 gives $1\lt t\lt k^2$. Elementary algebra yields

$$
\kappa-\kappa_*=
\frac{k+1}{k-1}\,
\frac{(t-k)^2}{(t-1)(k^2-t)}\ge0.
\tag{26}
$$

Equality is equivalent to $t=k$. $\square$

**Lemma 6 (exact finite-resource response).** The response equals

$$
H_e=\frac{\Lambda}{N},\qquad
N=\kappa M+P_E\beta_E-P_F\beta_F-(u-v)y.
\tag{27}
$$

Equivalently,

$$
N=\kappa M-R+P_E\beta_E+P_F(1-\beta_F).
\tag{28}
$$

**Proof.** Use differentials $dt=d\log r$, $dz=d\log x$, and $dq=d\log e$. The logarithm of the flux relation is

$$
\log(e/f)=\log\frac{Dr-C}{A-Br}+\log D_E-\log D_F.
$$

Its differential is

$$
dq=(\kappa+u\beta_E-v\beta_F)dt+(u-v)dz.
\tag{29}
$$

The conservation differential at fixed $S,f$ is

$$
0=Mdz+Qdt+eu\,dq,
\qquad Q=y+eu(1-u)\beta_E+fv(1-v)\beta_F.
\tag{30}
$$

Eliminating $dz$ gives

$$
[M+(u-v)eu]dq=
[\kappa M+M(u\beta_E-v\beta_F)-(u-v)Q]dt.
$$

The first bracket is $\Lambda$. Expanding the second gives $N$ in (27). The identity $P_F+(u-v)y=R$ gives (28). $\square$

**Lemma 7 (positive denominator margin).** The quantities $M,\Lambda,P_E,P_F$ are positive, and

$$
M-R=(1-v)x+(1-u)y+(1-u)(1-v)(eu+fv)>0.
\tag{31}
$$

In particular $N>\kappa_*M-R>(\kappa_*-1)M>0$.

**Proof.** Positivity follows from (21)-(23). Expanding $M-R$ gives (31); (28) and Lemma 5 then prove the strict inequalities. $\square$

**Theorem 8 (sharp envelope at fixed occupancies).** Fix $x,y,e,f>0$, $u,v\in(0,1)$, and $k>1$, and set $S=x+y+eu+fv$. Over all positive kinetic coefficients for which these data form the steady state and $AD/(BC)=k^2$,

$$
\boxed{\displaystyle\sup H_e=
\frac{\Lambda}{\kappa_*M-R}.}
\tag{32}
$$

No finite positive coefficient choice attains this supremum. Elementary reversible one-complex mechanisms approach it while all the stated data remain fixed.

**Proof.** Lemma 7 gives the strict upper bound. For the matching construction choose arbitrary $\beta_E,\beta_F\in(0,1)$ and reconstruct

$$
a=\frac{u(1-\beta_E)}{(1-u)x},\quad
b=\frac{u\beta_E}{(1-u)y},\quad
c=\frac{v(1-\beta_F)}{(1-v)x},\quad
d=\frac{v\beta_F}{(1-v)y}.
\tag{33}
$$

Set $r=y/x$ and $h=(e/f)(1-u)/(1-v)$, and take

$$
A=kr,\qquad B=1,\qquad C=hr,\qquad D=kh.
\tag{34}
$$

These coefficients satisfy (2), have affinity $k^2$, and have $\kappa=\kappa_*$. The occupancies and conservation equation are exactly the prescribed ones. Proposition 1 ensures that this constructed state is the actual unique steady state. Taking $\beta_E=\delta$, $\beta_F=1-\delta$ for $0\lt \delta\lt 1$ gives the exact response

$$
H_e(\delta)=
\frac{\Lambda}{\kappa_*M-R+\delta(P_E+P_F)}.
\tag{35}
$$

Letting $\delta\downarrow0$ proves (32). Proposition 3 realizes every member by positive elementary rates. Strict nonattainment follows because $P_E\beta_E+P_F(1-\beta_F)>0$. $\square$

# 6. Fixed-total bounds and the critical resource surface

Define

$$
h_\infty=\frac{k-1}{2}=\frac1{\kappa_*-1}.
\tag{36}
$$

For fixed $S,e,f,k>0$ with $k>1$, let $\mathcal H(S,e,f;k)$ be the supremum of $H_e$ over all positive eight-tuples with affinity $k^2$, evaluated at their unique steady states with those totals. This set of mechanisms is nonempty: choose any $u,v\in(0,1)$ with $eu+fv\lt S$, split the positive remainder into $x,y$, and use (33)-(34).

**Lemma 9 (conservation amplification).** At every such steady state,

$$
0\lt H_e\lt h_\infty\,\Gamma,\qquad
\Gamma:=\frac{\Lambda}{M}
=\frac{S-euv-fv^2}{S-eu^2-fv^2}.
\tag{37}
$$

If $S>e$ then $\Gamma\lt S/(S-e)$. If $S\lt e$ then $\Gamma\lt e/(e-S)$.

**Proof.** The first inequality is Lemma 7, and $S=w+eu+fv$ gives the rational expression. For $S>e$, the exact identity

$$
SM-(S-e)\Lambda
=e\{S(1-u)(1+u-v)+wv\}>0
\tag{38}
$$

proves the claim. For $S\lt e$, conservation implies $u\lt S/e\lt 1$. If $u\le v$, then $\Gamma=1+eu(u-v)/M\le1\lt e/(e-S)$. If $u>v$, then $M>eu(1-u)$ and

$$
\Gamma\lt 1+\frac{u-v}{1-u}
=\frac{1-v}{1-u}\lt \frac1{1-u}\lt \frac e{e-S}.
\tag{39}
$$

This proves both cases. $\square$

**Theorem 10 (fixed-total response classification).** For every $e,f,S>0$ and $k>1$:

1. If $S>e$, then
   $$
   \mathcal H(S,e,f;k)=h_\infty\frac S{S-e}.
   \tag{40}
   $$
2. If $S\lt e$, then
   $$
   \mathcal H(S,e,f;k)\le h_\infty\frac e{e-S}\lt \infty.
   \tag{41}
   $$
   (41) is a convenient finite bound; its exact replacement is Theorem S1 in Section 8.
3. If $S=e$, then $\mathcal H(S,e,f;k)=+\infty$.

Thus $\mathcal H(S,e,f;k)$ is finite if and only if $S\ne e$. The supremum in (40) is not attained by finite positive coefficients.

**Proof.** Lemma 9 gives finiteness, the upper bounds, and strictness for each finite mechanism. We prove the matching above-critical construction now; Section 7 proves the critical assertion.

Fix $S>e$. For sufficiently small $\delta>0$ set

$$
u=1-\delta,\quad v=\delta,\quad
w=S-e+\delta(e-f)>0,
\tag{42}
$$

$$
x=\frac{w\delta}{1+\delta},\quad y=\frac w{1+\delta},\quad
\beta_E=\delta,\quad\beta_F=1-\delta.
\tag{43}
$$

For example, $\delta\lt \min\{1/2,(S-e)/[2(e+f)]\}$ suffices for positivity. Construct the coefficients by (33)-(34). All three totals and the affinity remain fixed. As $\delta\downarrow0$,

$$
M\longrightarrow S-e,\quad
\Lambda\longrightarrow S,\quad
R\longrightarrow S-e.
\tag{44}
$$

The term $\delta(P_E+P_F)$ tends to zero: the occupancies, concentrations, and totals in (42)-(43) stay bounded. Equation (35), now applied to each varying geometry, therefore gives

$$
H_e\longrightarrow\frac S{(\kappa_*-1)(S-e)}.
$$

This is (40). Strictness in Lemma 9 rules out finite attainment. $\square$

**Corollary 11 (a measurable free-substrate safeguard).** If $(x+y)/S\ge\eta>0$, then

$$
H_e\lt h_\infty/\eta.
\tag{45}
$$

**Proof.** Since $\Lambda\lt S$ and $M>x+y$, equation (37) gives $H_e\lt h_\infty S/(x+y)\le h_\infty/\eta$. No optimality assertion is made for this simplified bound. $\square$

Theorem 10 classifies a supremum over kinetic models. A single fixed positive model always has a finite, smooth response, including when its totals satisfy $S=e$. The singularity occurs only along sequences of models. At equilibrium $k=1$, Theorem 4 gives zero response everywhere; the assumption $k>1$ is essential to the critical classification.

# 7. A stable, reversible family with fixed totals and affinity

## 7.1 Explicit critical family

**Theorem 12 (critical construction).** Fix design constants $E_0,F_0>0$ and $k>1$. For

$$
0\lt \varepsilon\lt \min(E_0/3,F_0),
\tag{46}
$$

set the baseline totals $S=e=E_0$, $f=F_0$, and choose

$$
a=b=\frac{E_0-3\varepsilon}{6\varepsilon^2},\qquad
c=d=\frac1{2(F_0-\varepsilon)},
\tag{47}
$$

$$
h=\frac{3\varepsilon}{F_0-\varepsilon},\qquad
A=k,\quad B=1,\quad C=h,\quad D=kh.
\tag{48}
$$

The unique steady state is $x=y=\varepsilon$, and the affinity is $\log\chi=2\log k$. Its sensitivity is

$$
H_e=\frac{E_0-(E_0/F_0)\varepsilon+(2/F_0)\varepsilon^2}
{\kappa_*[6\varepsilon-(9/E_0+1/F_0)\varepsilon^2]}
\sim\frac{E_0}{6\kappa_*\varepsilon}\longrightarrow\infty.
\tag{49}
$$

In computing this derivative, $E_0,F_0,\varepsilon,k$ in the rate design (47)-(48) are frozen. Only the enzyme total $e$ is perturbed around $E_0$; $S=E_0$ remains fixed. The perturbation does not move along a path with $S=e$.

**Proof.** At the claimed state,

$$
u=1-3\varepsilon/E_0,\quad v=\varepsilon/F_0,
\quad Z_E=E_0-3\varepsilon,\quad Z_F=\varepsilon.
\tag{50}
$$

Equation (3) follows by adding $2\varepsilon+Z_E+Z_F=E_0$. Both sides of (2) equal

$$
J=3(k-1)\varepsilon^2.
\tag{51}
$$

The affinity follows from (48), and Proposition 1 gives uniqueness. At this state $r=1$, $\beta_E=\beta_F=1/2$, $\kappa=\kappa_*$, and

$$
M=6\varepsilon-(9/E_0+1/F_0)\varepsilon^2,\qquad
\Lambda=E_0-(E_0/F_0)\varepsilon+(2/F_0)\varepsilon^2.
\tag{52}
$$

In (30), $Q=M/2$. Equation (27) therefore reduces to $H_e=\Lambda/(\kappa_*M)$, proving (49). The positivity of $M$ also follows directly from (22); no sign assumption on a formal denominator is needed. Taking the elementary limit proves unboundedness, completing Theorem 10. $\square$

**Example 13 (all totals equal to one).** For $E_0=F_0=1$,

$$
H_e=\frac{k-1}{k+1}\,
\frac{1-\varepsilon+2\varepsilon^2}{6\varepsilon-10\varepsilon^2}.
\tag{53}
$$

With $k=2$ and $\varepsilon=1/10$, this is $46/75>1/2$, whereas the conjectured affinity-only ceiling is $h_\infty=1/2$. Decreasing $\varepsilon$ gives arbitrarily larger violations with the same three totals and the same affinity.

## 7.2 Elementary rates and local stability

For the family in Theorem 12, the rates from Proposition 3 can be written particularly simply:

| Rate | Value |
| --- | --- |
| $p_{E0}=p_{E1}$ | $k+1$ |
| $q_{E0}$ | $6\varepsilon^2/(E_0-3\varepsilon)$ |
| $q_{E1}$ | $6k\varepsilon^2/(E_0-3\varepsilon)$ |
| $p_{F0}=p_{F1}$ | $3\varepsilon(k+1)/(F_0-\varepsilon)$ |
| $q_{F0}$ | $6k\varepsilon$ |
| $q_{F1}$ | $6\varepsilon$ |

Every rate is positive for every finite member. On any interval $0\lt \varepsilon\le\varepsilon_0\lt \min(E_0/3,F_0)$, all rates are uniformly bounded above; some approach zero. In the chemical-potential assignment (17), $K_3K_4=k$, so both the substrate potential difference $\mu_Y-\mu_X=\log k$ and the fuel driving $2\log k$ can be fixed along the family. Binding energies of the intermediate states vary.

**Proposition 14 (local asymptotic stability).** Every finite member of the critical family has a locally asymptotically stable steady state in the stoichiometric compatibility class of the full elementary mass-action system.

**Proof.** Write $z=Z_E$, $q=Z_F$, and $s=x+y=S-z-q$. Let $\alpha=p_{E0}=p_{E1}$, $\gamma=p_{F0}=p_{F1}$, $\lambda=q_{E0}+q_{E1}$, and $\mu=q_{F0}+q_{F1}$. The complex concentrations obey the closed system

$$
\dot z=\alpha(e-z)(S-z-q)-\lambda z,\qquad
\dot q=\gamma(f-q)(S-z-q)-\mu q.
\tag{54}
$$

At its positive steady state set

$$
p=\alpha(e-z)>0,\quad t=\gamma(f-q)>0,\quad
L_E=\alpha s+\lambda>0,\quad L_F=\gamma s+\mu>0.
$$

The Jacobian of (54) is

$$
\begin{pmatrix}-(p+L_E)&-p\\-t&-(t+L_F)\end{pmatrix}.
\tag{55}
$$

Its trace is negative and its determinant is $pL_F+tL_E+L_EL_F>0$, so both eigenvalues have negative real parts. The remaining independent coordinate may be taken as $y$, whose equation is

$$
\dot y=q_{E1}z+q_{F1}q-
[\alpha(e-z)+\gamma(f-q)]y.
\tag{56}
$$

Thus the full three-dimensional Jacobian is block triangular with the two eigenvalues above and the additional eigenvalue $-(p+t)\lt 0$. The vector field is smooth and the steady state is interior to its compatibility class. The local linearization stability theorem therefore gives local asymptotic stability. This statement does not assert global convergence or a uniform relaxation rate. $\square$

## 7.3 A second exact rational witness

**Example 15.** Take

$$
x=y=1,\quad e=5,\quad f=1,\quad S=7,
\qquad a=b=9/2,\ c=d=1/2,
$$

$$
(A,B,C,D)=(2,1,1,2).
\tag{57}
$$

The affinity is $\log4$, occupancies are $u=9/10$, $v=1/2$, and (2)-(3) hold exactly. Here $M=27/10$, $\Lambda=9/2$, $\kappa=3$, and $\beta_E=\beta_F=1/2$, giving $H_e=5/9>1/2$. As a check directly from the original equations,

$$
(x_e,y_e)=(-7/18,-5/18),\qquad
H_e=e(y_e/y-x_e/x)=5[(-5/18)-(-7/18)]=5/9.
$$

# 8. Complete two-enzyme resource frontier

## 8.1. Scope and notation

The positive coefficients and fixed totals are defined by equations (1)–(5). In particular the derivative
changes the conserved enzyme total \(e\), with \(S\), \(f\), and all kinetic
coefficients fixed. Optimization changes the underlying mechanism between
instances, not the definition of that derivative. The observable is the
logarithm of the **free** modified/unmodified ratio.

Write

\[
\chi=k^2>1,\qquad a_0=\frac{k+1}{k-1}>1,
\qquad h_\infty=\frac1{a_0-1}.
\]

The symbol \(a_0\) here is Section 5's \(\kappa_*\), not its
Michaelis binding coefficient \(a\). We use a different name below only to
avoid confusing the thermodynamic factor with an elementary association
constant.

Theorems 10 and 12 establish the exact fixed-total supremum when
\(S>e\), and unboundedness when \(S=e\). The theorem below determines the exact subcritical regime and gives two distinct
extremal mechanisms. The earlier statements remain valid: the new
subcritical value is no larger than their (nonsharp) upper bound.

Define for \(t>0\)

\[
q(t)=
\begin{cases}
\dfrac{1-\sqrt{1-t}}2,&0\lt t\le1,\\[3pt]
1,&t>1.
\end{cases}
\tag{S1}
\]

In particular \(q(1)=1/2\); its right-hand limit is \(1\). This distinction is
essential, and is not a removable endpoint convention.

## 8.2. Exact result

**Theorem S1 (all-resource optimized response).** For every \(S,e,f>0\)
and \(k>1\), the supremum \(\mathcal H(S,e,f;k)\) of the positive total-\(e\) response
over all positive eight-tuples of the model (1)–(5) with affinity \(k^2\)
is

\[
\boxed{
\mathcal H(S,e,f;k)=
\begin{cases}
\dfrac{S}{(a_0-1)(S-e)},& S>e,\\[6pt]
+\infty,&S=e,\\[6pt]
\dfrac1{a_0-\max\{a_0S/e,\ q(S/f)\}},&0\lt S\lt e.
\end{cases}}
\tag{S2}
\]

Equivalently, in the subcritical region,

\[
\mathcal H(S,e,f;k)=
\max\left\{
\frac{e}{a_0(e-S)},\quad
\frac1{a_0-q(S/f)}
\right\}.
\tag{S3}
\]

Every finite value is a strict supremum, not a maximum over finite
strictly positive coefficients. Both terms in (S3) are approached by
explicit elementary reversible mechanisms with all totals and affinity
fixed. The theorem optimizes over the same full positive coefficient class
as Theorem 10; it does not impose fixed binding energies,
fixed free-substrate ratio, bounded association rates, bounded release
rates, a throughput floor, or a common relaxation-time constraint.

The first two cases of (S2) are Theorems 10 and 12. The
following proof establishes the third case in full.

## 8.3. Geometry reduction

Set \(u,v\) to the forward and reverse enzyme occupancies, respectively,
and \(w=x+y\). The feasible interior geometry satisfies

\[
0\lt u,v\lt 1,\quad w=S-eu-fv>0,\quad 0\lt x\lt w,\quad y=w-x.
\tag{S4}
\]

As in Section 5, define

\[
\begin{aligned}
M&=w+eu(1-u)+fv(1-v)=S-eu^2-fv^2,\\
L&=w+(1-v)(eu+fv)=S-euv-fv^2,\\
Z&=e(1-u)+f(1-v),\\
R&=vx+uy+uvZ.
\end{aligned}
\tag{S5}
\]

The exact response and the sharp fixed-geometry envelope are

\[
H_e=\frac{L}{\kappa M-R+P_E\beta_E+P_F(1-\beta_F)}
\lt \frac{L}{a_0M-R},
\tag{S6}
\]

where \(P_E,P_F>0\), \(0\lt \beta_E,\beta_F\lt 1\), and \(\kappa\ge a_0\).
For each interior geometry the right-hand side is the supremum over
positive kinetics. This is Theorem 8, whose constructive
proof is recalled in Section 8.6.

For fixed \(u,v\), maximizing \(R\) over the split of \(w\) makes the
concentration of the substrate whose occupancy coefficient is smaller
tend to zero. Thus the geometry envelope is

\[
F(u,v)=\frac{L}{a_0M-[w\max\{u,v\}+uvZ]}.
\tag{S7}
\]

It is sufficient for an upper bound to permit these zero concentration
endpoints; the positive interior approaches them. The denominator is
positive. In fact \(M-R>0\) in the interior and its endpoint counterpart is
nonnegative, while \(a_0>1\).

We now assume \(s=S/e\lt 1\). Feasibility implies \(u\lt s\).

### 8.3.1. A resource inequality including the needed boundary

On the closure \(w\ge 0\), \(0\le u,v\lt 1\), \(eu+fv\le S\lt e\), and whenever
\(M,L>0\),

\[
\frac ML\ge1-s.
\tag{S8}
\]

Indeed \(L=M+eu(u-v)\). If \(u\le v\), then \(L\le M\), which proves
the stronger \(M/L\ge 1\). If \(u>v\), then

\[
\frac LM
=1+\frac{eu(u-v)}M
\le 1+\frac{u-v}{1-u}
=\frac{1-v}{1-u}
\le\frac1{1-u}\le\frac1{1-s}.
\]

Here \(M\ge eu(1-u)\) and \(u\le s\lt 1\). This weak form also applies
when \(w=0\), which will be used below. On the positive interior the
corresponding strict bounds hold.

## 8.4. Upper bound in the two occupancy sectors

Let

\[
A_*:=\frac1{a_0(1-s)}=\frac{e}{a_0(e-S)}.
\tag{S9}
\]

### 8.4.1. The sector \(u\ge v\)

The elementary identity

\[
M-[uw+uvZ]=(1-u)L
\tag{S10}
\]

turns (S7) into

\[
F(u,v)=\frac1{1-u+(a_0-1)M/L}
\le\frac1{(1-s)+(a_0-1)(1-s)}=A_*.
\tag{S11}
\]

Thus the entire forward-more-occupied sector is bounded by the first
term of (S3), not merely by the earlier coarse thermodynamic bound.

### 8.4.2. The sector \(u\lt v\)

Fix \(v\) with

\[
0\lt v\lt \min\{1,S/f\}.
\]

Put

\[
D=S-fv^2>0,\qquad
U=\min\left\{v,\frac{S-fv}{e}\right\}.
\tag{S12}
\]

For \(0\le u\le U\), the endpoint envelope in this sector is

\[
F_v(u)=
\frac{D-euv}
{(a_0-v)(D-eu^2)+(1-v)fv(v-u)}.
\tag{S13}
\]

The denominator is positive on the whole closed interval: \(M>0\),
\(a_0-v>0\), and \(v-u\ge 0\). In particular this remains true at
the possible mass boundary \(w=0\) since \(u\lt s\lt 1\).

The numerator of (S13) is affine in \(u\), and its denominator is a
concave quadratic in \(u\), with quadratic coefficient
\(-(a_0-v)e\lt 0\). Therefore

\[
F_v(u)\le\max\{F_v(0),F_v(U)\}
\quad(0\le u\le U).
\tag{S14}
\]

For completeness, let the right-hand side be \(C>0\). The polynomial
\(C\cdot\mathrm{denominator}-\mathrm{numerator}\) is concave and is nonnegative at both
endpoints. A concave function on an interval is at least the affine
interpolation of its endpoint values, hence is nonnegative throughout.
Division by the positive denominator proves (S14). This argument is a
global bound; it makes no unsupported assumption about the sign of the
derivative of \(F_v\).

If \(U=v\), the endpoint lies on the diagonal and is covered by (S11).
If \(U=(S-fv)/e\), it lies on the mass boundary \(w=0\). There

\[
L=(1-v)S,\qquad M-uvZ=(1-u)(1-v)S=(1-u)L,
\tag{S15}
\]

so the argument of (S11), using (S8), again gives \(F_v(U)\le A_*\).
Consequently

\[
F(u,v)\le\max\{A_*,F_v(0)\}
\tag{S16}
\]

throughout the second sector. All two-dimensional occupancy optimization
has thus reduced to a single explicit boundary function.

## 8.5. Exact reverse-enzyme boundary optimization

At \(u=0\), (S13) becomes

\[
F_v(0)=\frac1{a_0-Q_t(v)},\qquad
Q_t(v)=\frac{v(t-v)}{t-v^2},\qquad t=S/f,
\tag{S17}
\]

with \(0\lt v\lt \min(1,t)\).

If \(t>1\),

\[
1-Q_t(v)=\frac{t(1-v)}{t-v^2}>0,
\qquad Q_t(v)\longrightarrow1\quad(v\uparrow1).
\tag{S18}
\]

If \(0\lt t\le 1\), put \(r_0=\sqrt{1-t}\) and \(v_*=1-r_0\).
The exact identity

\[
\frac{1-r_0}{2}-Q_t(v)
=\frac{(1+r_0)[v-(1-r_0)]^2}{2(t-v^2)}\ge0
\tag{S19}
\]

proves the supremum \(q(t)\) in (S1). For \(t\lt 1\), \(v_*\) is
strictly inside \((0,t)\) and attains this scalar maximum; for \(t=1\)
the limiting endpoint \(v_*=1\) gives only a supremum. Combining
(S11), (S16), and (S17)--(S19) proves the upper bound in (S3).

## 8.6. Positive elementary mechanisms approach both terms

For any strictly positive geometry satisfying (S4), choose
\(\beta_E=\delta\), \(\beta_F=1-\delta\), with \(0\lt \delta\lt 1\), and set

\[
\begin{aligned}
a&=\frac{u(1-\delta)}{(1-u)x},&
b&=\frac{u\delta}{(1-u)y},\\
c&=\frac{v\delta}{(1-v)x},&
d&=\frac{v(1-\delta)}{(1-v)y}.
\end{aligned}
\tag{S20}
\]

With \(r=y/x\) and \(h=(e/f)(1-u)/(1-v)\), use

\[
(A,B,C,D)=(kr,\ 1,\ hr,\ kh).
\tag{S21}
\]

These coefficients are positive, have exactly the required steady
geometry, obey \(AD/(BC)=k^2\), and satisfy \(\kappa=a_0\). The
elementary realization of Proposition 3 gives positive association and release
rates. At the design state the exact response is

\[
H_e=\frac{L}{a_0M-R+\delta(P_E+P_F)}.
\tag{S22}
\]

No variation of the rate design occurs when taking the response
derivative. Each \(\delta\) defines one fixed mechanism.

### 8.6.1. The forward-sequestration branch \(A_*\)

Take a sufficiently small \(\delta>0\) and define

\[
v=\delta^2,\quad w=\delta,\quad
u=\frac{S-\delta-f\delta^2}{e},\quad
x=\delta^2,\quad y=\delta-\delta^2.
\tag{S23}
\]

For small enough \(\delta\), all variables meet (S4), and \(u\to s\lt 1\).
In (S22),

\[
L\to S,\quad M\to S(1-s),\quad R\to0,
\quad\delta(P_E+P_F)\to0.
\]

Hence \(H_e\to A_*\). All totals and affinity stay fixed.

### 8.6.2. The reverse-saturation branch when \(S>f\)

Set

\[
u=\delta^2,\quad v=1-\delta,\quad
w=S-e\delta^2-f(1-\delta),\quad
x=(1-\delta)w,\quad y=\delta w.
\tag{S24}
\]

The positive limiting free amount is \(S-f\). Thus
\(L,M,R\to S-f\), and the extra term in (S22) vanishes. Therefore
\(H_e\to 1/(a_0-1)\).

### 8.6.3. The endpoint \(S=f\)

Use the same definitions (S24); now
\(w=f \delta-e \delta^2>0\) for small enough \(\delta\). Directly,

\[
\frac L\delta\to2f,\qquad
\frac M\delta\to2f,\qquad
\frac R\delta\to f,\qquad
P_E+P_F=O(\delta).
\tag{S25}
\]

The last relation ensures the perturbation term in (S22) is
\(O(\delta^2)\), and not merely \(o(1)\), which is needed because
the denominator itself vanishes. Thus

\[
H_e\longrightarrow\frac{2}{2a_0-1}
=\frac1{a_0-1/2}.
\tag{S26}
\]

### 8.6.4. The interior reverse-occupancy branch when \(S\lt f\)

Let \(v=v_*=1-\sqrt{1-S/f}\), fix it at that value, and set

\[
u=\delta,\quad w=S-e\delta-fv_*,\quad
x=(1-\delta)w,\quad y=\delta w.
\tag{S27}
\]

Since \(S-fv_*=f \sqrt{1-S/f}[1-\sqrt{1-S/f}]>0\),
these are positive for small \(\delta\). Taking the limit in (S22)
gives \(1/[a_0-q(S/f)]\) by (S17)--(S19).

Thus both terms in (S3) are achievable as limiting sequences of
strictly positive elementary mechanisms. This finishes the proof of
Theorem S1. Strict nonattainment for every finite case follows already
from the first strict inequality in (S6), together with the global
envelope bound.

## 8.7. Explicit phase consequences

### 8.7.1. Which extremal mechanism is optimal?

For \(S\lt e\), the forward-sequestration branch is optimal exactly when

\[
a_0S/e\ge q(S/f).
\tag{S28}
\]

The reverse-enzyme branch is optimal under the reverse inequality.
At equality both limiting designs attain the same supremum. Thus the
finite-resource envelope depends on the reverse enzyme total \(f\) even
though the coarse subcritical bound (41) does not.

### 8.7.2. A finite jump at the reverse-enzyme resource surface

Fix \(S\lt e\) and vary \(f\) through \(S\). At \(f=S\),

\[
\mathcal H=
\max\left\{A_*,\frac1{a_0-1/2}\right\},
\]

whereas the limit from \(f\lt S\) is

\[
\max\left\{A_*,\frac1{a_0-1}\right\}.
\]

There is a strict downward jump on increasing \(f\) to \(S\) if and
only if

\[
S/e\lt 1/a_0.
\tag{S29}
\]

Indeed, a strict jump is equivalent to \(A_*\lt 1/(a_0-1)\), which is exactly \(a_0S/e\lt 1\).

No individual positive mechanism has a discontinuous response: the
noncompact optimization over mechanisms produces this jump. It should
not be described as bistability, a discontinuity of a fixed kinetic
model, or a dynamical phase transition without additional results.

### 8.7.3. The high-affinity limit may remain finite

When \(S\lt \min(e,f)\) or \(S=f\lt e\), letting \(k\to \infty\) gives

\[
\lim_{k\to\infty}\mathcal H(S,e,f;k)
=\frac1{1-\max\{S/e,q(S/f)\}}\lt \infty.
\tag{S30}
\]

Here affinity alone cannot overcome the resource restriction, even
after optimizing all positive kinetics. When \(f\lt S\lt e\), the
reverse-saturation branch instead diverges with \(h_\infty\).

### 8.7.4. Low-substrate optimized limit

For fixed \(e,f,k\),

\[
\lim_{S\downarrow0}\mathcal H(S,e,f;k)=\frac1{a_0}
=\frac{k-1}{k+1}.
\tag{S31}
\]

This is an optimized-over-kinetics statement, not a replacement for
published fixed-kinetics asymptotic theorems. It follows immediately
from (S1)--(S3), and needs no exchange of maximization with a
pointwise kinetic limit.

## 8.8. Other affinity direction and reverse-total perturbations

For \(\chi\lt 1\), exchanging \(X\) and \(Y\) maps

\[
(a,b,c,d,A,B,C,D)\mapsto(b,a,d,c,B,A,D,C)
\]

and replaces \(\chi\) by \(1/\chi\) while sending \(H_e\) to
\(-H_e\). Therefore the supremum of \(|H_e|\) for arbitrary
\(\chi\ne 1\) is (S2) with

\[
k=\max\{\sqrt\chi,1/\sqrt\chi\}.
\tag{S32}
\]

For \(\chi=1\), both enzyme-total responses are exactly zero by
Theorem 4. This equilibrium case must not be
obtained by substituting an infinite \(a_0\) into the critical branch.

Exchanging the two enzymes and \(X,Y\) sends \(-H_f\) to the
forward-enzyme response with totals \(e,f\) interchanged. Hence the
supremum of \(|H_f|\) is obtained from (S2) by swapping \(e\)
and \(f\). These are separate one-coordinate suprema; the theorem does
not assert they can be simultaneously attained by the same mechanism.


![Complete finite-resource envelope at \(k=2\). Panel (a) plots Theorem S1 against enzyme/substrate ratios; the color scale is clipped above 10. Panel (b) shows divergence at \(e=S\). Panel (c), with \(e/S=10\), displays the one-sided limit \(1/2\) and the value \(2/5\) at \(f=S\); the forward branch is \(10/27\). The hollow circle denotes the excluded one-sided limit. Every finite envelope value is a nonattained supremum over positive kinetics. The jump is produced by optimization, while each fixed positive mechanism has continuous response.](figures/resource_frontier.png){width=100%}

# 9. Parallel enzymes: exact envelopes and resource singularities

## 9.1. Model and physical realization

Let \(m\ge2\), \(e_i>0\), and \(S>0\). Put
\[
D_i=1+a_i x+b_i y,\qquad
G=\sum_{i=1}^m e_i\frac{A_i x-B_i y}{D_i},\qquad
T=x+y+\sum_{i=1}^m e_i\frac{a_i x+b_i y}{D_i}.
\tag{M1}
\]
All \(a_i,b_i,A_i,B_i\) are positive, and the steady equations are
\(G=0,T=S\). The elementary realization is
\[
E_i+X\rightleftharpoons Z_i\rightleftharpoons E_i+Y,
\quad q_{i0}=B_i/b_i,\quad q_{i1}=A_i/a_i,\quad
p_{i0}=a_i(q_{i0}+q_{i1}),\quad
p_{i1}=b_i(q_{i0}+q_{i1}).
\tag{M2}
\]
Thus every positive reduced coefficient choice has an exact elementary
mass-action realization, with \(e_i=E_{i,\mathrm{free}}+Z_i\).
Write \(\rho_i=A_i/B_i\). The pairwise cycle affinity between channels \(i,l\)
is \(\log(\rho_i/\rho_l)\). For \(k>1\), our kinetic class is
\[
\frac{\max_i\rho_i}{\min_i\rho_i}\le k^2,\qquad
\theta=\frac{k-1}{k+1},\qquad
h_\infty=\frac{\theta}{1-\theta}=\frac{k-1}{2}.
\tag{M3}
\]
This bounds all pairwise catalytic cycle affinities; it does not fix every
intermediate standard chemical potential. The sharp constructions below
also have maximum affinity exactly \(2\log k\).

Existence, uniqueness, and smoothness follow exactly as in Proposition 1: \(G_x>0,G_y\lt 0,T_x>0,T_y>0\), and the conservation
curve joins the coordinate axes. These signs and the intermediate value
argument extend term by term to any finite \(m\).

For arbitrary fixed real \(h_0,h_1,\ldots,h_m\), perturb
\[
S(t)=S e^{h_0t},\qquad e_i(t)=e_i e^{h_it},
\quad H_h=\left.\frac{d}{dt}\log\frac{y(t)}{x(t)}\right|_{t=0}.
\tag{M4}
\]
All kinetic coefficients are held fixed in this derivative. A single
enzyme-total response \(H_j\) is obtained with \(h_j=1\) and all other
components, including \(h_0\), zero.

## 9.2. Exact response and an affinity-controlled denominator

At a steady state define
\[
r=y/x,\quad w=x+y,\quad
u_i=\frac{a_ix+b_iy}{D_i},\quad
\beta_i=\frac{b_i y}{a_ix+b_iy},\quad
c_i=e_i u_i(1-u_i),
\]
\[
M=w+\sum_i c_i,\quad Q=y+\sum_i c_i\beta_i,\quad
p_i=\frac{e_i(1-u_i)B_i}{\sum_l e_l(1-u_l)B_l},\quad
\delta_i=p_i\left(\frac{\rho_i}{r}-1\right).
\tag{M5}
\]
Then \(p_i>0,\sum_i p_i=1,\sum_i p_i\rho_i=r\), and
\(\sum_i\delta_i=0\). Put
\[
U=\sum_i\delta_i u_i,\quad V=\sum_i\delta_i u_i\beta_i,\quad
C_h=\sum_i e_i u_i h_i-S h_0.
\tag{M6}
\]

**Theorem M1 (full conserved-input response).**
\[
\boxed{\quad
H_h=\frac{M\sum_i\delta_i h_i+C_h U}
{D},\qquad D=M(1+V)-UQ\ge(1-\theta)M>0 .
\quad}
\tag{M7}
\]
Moreover
\[
\tau:=\sum_{\delta_i>0}\delta_i=\tfrac12\sum_i|\delta_i|\le\theta.
\tag{M8}
\]

**Proof.** The steady flux identity is \(r=\sum_i p_i\rho_i\).
For the total perturbation let \(d\log x=dz\), \(d\log r=d\ell\).
Differentiating \(G=0\), or differentiating this weighted mean while allowing
the \(p_i\) to vary, gives
\[
(1+V)d\ell+U\,dz=\left(\sum_i\delta_i h_i\right)dt.
\]
Differentiating \(T=S\) gives
\[
M\,dz+Q\,d\ell+C_h\,dt=0.
\]
Elimination proves the equality in (M7).

For (M8), set \(a=\min\rho_i,b=\max\rho_i\). If \(a=b\), all \(\delta_i=0\).
Otherwise \(a\lt r\lt b\), and the chord bound for the convex function
\((z-r)_+\) on \([a,b]\) implies
\[
\tau=\frac{\sum_i p_i(\rho_i-r)_+}{r}
\le\frac{(b-r)(r-a)}{r(b-a)}
\le\frac{\sqrt b-\sqrt a}{\sqrt b+\sqrt a}\le\theta .
\]
The middle inequality is equivalent to \(r+ab/r\ge2\sqrt{ab}\).
Next \(q:=Q/M\) lies strictly between zero and one. Every
\(g_i=u_i(\beta_i-q)\) lies in \([-q,1-q]\), an interval of length one.
For a zero-sum signed vector of positive mass \(\tau\),
\(\sum_i\delta_i g_i\ge-\tau\). Consequently
\(D/M=1+\sum_i\delta_i g_i\ge1-\theta\).
This also proves the denominator statement without assuming a
quasi-steady dynamics approximation. \(\square\)

The total-variation chord bound is an elementary likelihood-ratio bound,
not a new general inequality. Its use here separates catalytic driving
from conserved concentration geometry.

## 9.3. Exact reduction to two active catalytic channels

Fix \(x,y,e_i,u_i>0\), with \(0\lt u_i\lt 1\), and
\(S=x+y+\sum_i e_i u_i\). The fixed geometry excludes the \(\beta_i\).
For distinct ordered indices \(a,b\), define
\[
N_{ab}=M(h_a-h_b)+C_h(u_a-u_b),
\]
\[
L_{ab,i}=M(u_a{\bf1}_{i=a}-u_b{\bf1}_{i=b})
             -(u_a-u_b)c_i,
\]
\[
D^-_{ab}=M-\theta(u_a-u_b)y+
                \theta\sum_i\min(0,L_{ab,i}).
\tag{M9}
\]
All these quantities are computable from the fixed geometry and input
direction; \(D^-_{ab}\ge(1-\theta)M\).

**Theorem M2 (sharp multichannel occupancy envelope).** Over all positive
kinetics with this steady geometry and affinity diameter at most
\(2\log k\),
\[
\boxed{\qquad
\sup H_h=
\max\left(\{0\}\cup
\left\{\frac{\theta N_{ab}}{D^-_{ab}}:
a\ne b,\ N_{ab}>0\right\}\right).
\qquad}
\tag{M10}
\]
The lower envelope is \(-\sup H_{-h}\). Thus both signed response
envelopes require only a finite list of ordered channel pairs.
This does not say that the other enzymes disappear: their bound substrate
and their contributions \(c_i\) remain in every term.

**Proof.** At fixed \(\beta\), (M7) is a linear-fractional function of
\(\delta\), with a positive denominator on the polytope
\[
\mathcal B_\theta=\{\delta:\sum_i\delta_i=0,\
                                  \tfrac12\|\delta\|_1\le\theta\}.
\]
Its vertices are \(\theta(\mathbf e_a-\mathbf e_b)\).
Including zero in the convex representation is harmless. The value at any
convex combination is a denominator-weighted average of the vertex values,
so its maximum is a vertex value (or zero when all responses vanish).
At such a vertex the numerator is \(\theta N_{ab}\). For \(N_{ab}>0\)
maximizing it over \(\beta\in[0,1]^m\) amounts to minimizing its denominator.
That denominator is
\[
M-\theta(u_a-u_b)y+\theta\sum_i L_{ab,i}\beta_i,
\]
whose minimum is exactly \(D^-_{ab}\). Boundary values of \(\beta_i\) are
limits from \((0,1)\).

It remains to verify attainability in the physical class, since merely
optimizing over \(\mathcal B_\theta\) would otherwise be a relaxation.
Take \(\rho_a=kr,\rho_b=r/k\), and \(\rho_i=r\) for other channels.
For \(m=2\), choose \(p_a=1/(k+1)\), \(p_b=k/(k+1)\).
For \(m>2\), assign each other channel mass \(\epsilon>0\) and put
\[
p_a=\frac{1-(m-2)\epsilon}{k+1},\quad
p_b=\frac{k[1-(m-2)\epsilon]}{k+1}.
\]
Then \(\sum p_i\rho_i=r\), and the resulting \(\delta\) tends to the chosen
vertex. Given any \(\beta_i\in(0,1)\), set
\[
a_i=\frac{u_i(1-\beta_i)}{(1-u_i)x},\quad
b_i=\frac{u_i\beta_i}{(1-u_i)y},\quad
B_i=\frac{p_i}{e_i(1-u_i)},\quad A_i=\rho_i B_i .
\tag{M11}
\]
All coefficients are positive, \(G=0,T=S\), and the affinity diameter is
exactly \(2\log k\). The uniqueness argument in Section 9.1 identifies this state as
the actual steady state. Taking the two limits in this construction
proves equality in (M10). \(\square\)

## 9.4. All fixed-total singular surfaces

For \(A\subseteq\{1,\ldots,m\}\), write \(e(A)=\sum_{i\in A}e_i\).
The parameter \(k>1\), all totals, and the input direction are fixed;
only positive kinetics in (M3) are optimized.

**Theorem M3 (transverse-resource criterion).**
The supremum of \(|H_h|\) is infinite if and only if there is a nonempty
proper subset \(A\) such that
\[
S=e(A),\qquad
C_A:=\sum_{i\in A}e_i h_i-S h_0\ne0.
\tag{M12}
\]
When (M12) holds, both signs of unbounded response can be obtained by
choosing the catalytic orientations. Every member of the realizing
sequence has positive rates and a unique steady state.

**Proof of necessity.** The domain \(0\le u_i\le1\),
\(\sum_i e_i u_i\le S\), with \(x,y\ge0\) and \(x+y=S-\sum e_i u_i\),
is compact. In (M7), the numerator stays bounded and
\(D\ge(1-\theta)M\). An unbounded sequence must therefore have a
subsequence with \(M\to0\).
Since
\[
M=w+\sum_i e_i u_i(1-u_i),
\]
this forces \(w\to0\) and \(u_i\to{\bf1}_{i\in A}\) for some \(A\), with
\(S=e(A)\). Because \(S>0\), \(A\ne\varnothing\).

If \(A\) is the full set, then
\[
|U|=\left|\sum_i\delta_i(u_i-1)\right|
\le\theta\max_i(1-u_i)
\le \frac{2\theta}{e_{\min}}M
\]
eventually; the last step uses \(u_i\ge1/2\) and
\(M\ge\sum_i e_i u_i(1-u_i)\).
All terms in \(H_h\) are then bounded.
If \(A\) is proper but \(C_A=0\), eventually
\[
|C_h|=\left|\sum_i e_i h_i(u_i-{\bf1}_{i\in A})\right|
\le2\max_i|h_i|\sum_i e_i u_i(1-u_i)\le2\max_i|h_i|M .
\]
Together with \(|U|\le\theta\) and the denominator bound this again
precludes divergence. The term \(\sum\delta_i h_i\) is bounded by
\(\theta(\max_i h_i-\min_i h_i)\).
If no subset satisfies (M12), every possible vanishing-denominator limit
has thus been covered, proving necessity by contradiction.

**Proof of sufficiency and realizability.** Suppose (M12) holds.
For small \(\epsilon>0\), prescribe
\[
u_i=1-\epsilon\quad(i\in A),\qquad
u_i=\epsilon^2\quad(i\notin A),\quad
w=\epsilon S-\epsilon^2 e(A^c)>0,\quad x=y=w/2.
\tag{M13}
\]
Set \(\beta_i=1/2\) for every channel. Choose \(a\in A,b\in A^c\)
and a fixed positive probability vector with
\(\rho_a=k,\rho_b=1/k,\rho_i=1\) otherwise, mean ratio one, and
\[
\delta_a=t\theta,\quad\delta_b=-t\theta,\quad\delta_i=0\ (i\ne a,b),
\]
where \(t=1\) for \(m=2\), and for \(m>2\) any fixed \(0\lt t\lt 1\)
can be used with positive mass on the other channels.
Use (M11) to construct the rates. Here \(Q=M/2,V=U/2\), so \(D=M\)
exactly, and
\[
M=2S\epsilon-S\epsilon^2-e(A^c)\epsilon^4,\quad
U=t\theta(1-\epsilon-\epsilon^2),\quad C_h=C_A+O(\epsilon).
\]
Therefore
\[
H_h\sim\frac{C_A t\theta}{2S\epsilon}.
\tag{M14}
\]
To reverse the leading sign, assign \(\rho_a=1/k,\rho_b=k\) and
\(p_a=tk/(k+1),p_b=t/(k+1)\), leaving the other probability masses
and their ratios \(\rho_i=1\) unchanged. The weighted mean remains one,
while \(\delta_a=-t\theta,\delta_b=t\theta\); hence \(U\) and the
leading response change sign. The probability assignment must be exchanged
together with the high and low ratios.
All enzyme totals, \(S\), and the chosen catalytic ratios are fixed along
each sequence. Only positive association/release rates vary.
The construction proves sufficiency. \(\square\)

**Corollary M4 (single-enzyme response).** For a specified channel \(j\),
\[
\sup|H_j|=\infty
\quad\Longleftrightarrow\quad
S=e(A)\ \text{for some proper subset }A\ni j.
\tag{M15}
\]
For two channels this is precisely the two-enzyme \(S=e_j\) surface.
For more channels, every proper occupied pool containing \(j\) supplies a
possible singular surface. These are singularities of a supremum over
models, not bifurcations of an individual positive model.

## 9.5. A quantitative finite bound away from the relevant surfaces

Set
\[
\Delta_j=\min_{\substack{A\ni j\\A\ne\{1,\ldots,m\}}}|S-e(A)|,
\qquad e_{\min}=\min_i e_i .
\]
If \(\Delta_j>0\), then every admissible mechanism satisfies
\[
|H_j|\le h_\infty
\left(1+\frac{2e_j}{\min(e_{\min},\Delta_j)}\right).
\tag{M16}
\]
This convenient global estimate is not claimed sharp.

**Proof.** Write \({\rm osc}(u)=\max u_i-\min u_i\). Equations (M7)-(M8)
give
\[
|H_j|\le h_\infty\left(1+\frac{e_j u_j\,{\rm osc}(u)}M\right).
\]
Round \(u\) to \(A=\{i:u_i\ge1/2\}\). Since
\(\min(u_i,1-u_i)\le2u_i(1-u_i)\),
\[
|S-e(A)|\le w+\sum_i e_i\min(u_i,1-u_i)\le2M .
\]
If \(j\notin A\), the second ratio is at most
\(e_j u_j/M\le1/(1-u_j)\le2\).
If \(A\) is the full set, it is at most \(2e_j/e_{\min}\), by the
estimate used in Theorem M3. Otherwise \(A\ni j\) is proper, so
\(M\ge\Delta_j/2\) and the ratio is at most \(2e_j/\Delta_j\).
Taking the largest of these three bounds proves (M16). \(\square\)

For fixed enzyme totals, approaching one of the relevant surfaces from
either side gives a matching order \(1/|S-e(A)|\).
For the upper order use (M16), choosing a sufficiently small neighborhood
of the surface distinct from other unequal subset sums.
For the lower order above the surface put \(S=e(A)+d\), let
\(u_A=1-\epsilon,u_{A^c}=\epsilon^2\), and take
\(\epsilon=o(d)\). Then \(w\sim d,M\sim d\) in the construction (M13).
Below the surface set \(S=e(A)-d\), \(\epsilon=2d/e(A)\);
then \(w\sim d,M\sim3d\).
In both cases \(U\) tends to a fixed nonzero number and the single-channel
numerator tends to \(e_jU\).
Coincident subset sums do not affect this local order statement.

## 9.6. Tangential inputs and co-dilution

The quantity \(C_A\) is the first derivative of
\(e(A;t)-S(t)\) at \(t=0\). Theorem M3 therefore identifies exactly the
input directions transverse to a critical resource hyperplane.
Tangential perturbations of every critical occupied pool stay uniformly
bounded at the fixed totals.

**Theorem M5 (sharp co-dilution safeguard).**
If \(h_0=h_1=\cdots=h_m=1\), then for every geometry and every positive
mechanism in (M3),
\[
H_{\rm co}=-\frac{wU}{D},\qquad |H_{\rm co}|\lt h_\infty .
\tag{M17}
\]
For each fixed \(m\ge2\), the constant is sharp over all positive totals
and kinetics.

**Proof.** Here \(\sum\delta_i h_i=0\) and
\(C_h=\sum e_i u_i-S=-w\). The strict bound follows from
\(|U|\le\theta\,{\rm osc}(u)\lt \theta\), \(M>w\), and (M7).
For sharpness take two channels with \(e_1=e_2=\epsilon^2\),
\(w=1,x=\epsilon,y=1-\epsilon,u_1=1-\epsilon,u_2=\epsilon\),
\(\beta_1=\epsilon,\beta_2=1-\epsilon\), and
\(\delta=\theta(1,-1)\). These data are realized by (M11).
Then \(M\to1,Q\to1,U\to\theta,V=0\); hence
\(H_{\rm co}\to-\theta/(1-\theta)=-h_\infty\).
For a specified \(m>2\), add \(m-2\) channels with
\(e_i=\epsilon^4,u_i=\beta_i=1/2,p_i=\epsilon,\rho_i=r\).
The two main channels receive the remaining probability mass
\(t=1-(m-2)\epsilon\), in the proportions \(1:k\) of (M11), so
\(\delta=t\theta(1,-1,0,\ldots,0)\). These positive additional
occupancies determine the slightly increased total \(S=w+\sum_i e_i u_i\)
and do not change any displayed limit. Thus the same sharp constant holds
for each finite fixed channel count.
The derivative always holds the rates fixed at the given member of the
sequence; changing the design between members is only for sharpness.
\(\square\)

## 9.7. A zero-current enzyme can have unbounded total response

Take \(m\ge3\) and three distinct channels \(j,a,b\). Let \(A\) be a
proper subset with \(j,a\in A\) and \(b\notin A\), so \(|A|\ge2\),
and \(S=e(A)\). Use the construction (M13), with active catalytic ratios
on \(a,b\) and \(\rho_j=r=1\).
The net stationary catalytic current through \(j\) is identically zero:
\[
J_j=e_j(1-u_j)B_j x(\rho_j-r)=0.
\]
Nevertheless \(\delta_j=0\), and (M14) gives
\[
H_j=\frac{e_j u_j U}{M}\longrightarrow+\infty.
\tag{M18}
\]
Reversing the catalytic pair reverses the response.
Thus the two-enzyme sign theorem does not generalize to multichannel
systems by substituting the target enzyme's own current sign.

The failure is not limited to exactly zero current. With three channels
\(A=\{j,a\}\), prescribe
\(\delta_a=\theta,\delta_j=\delta_b=-\theta/2\), achieved by assigning
\(\rho_a=k,\rho_j=\rho_b=1/k\) and splitting the low-ratio probability
mass equally. Then
\[
J_j\lt 0,\qquad
U=\frac{\theta}{2}(1-\epsilon-\epsilon^2)>0,\qquad
H_j=-\frac{\theta}{2}+\frac{e_j(1-\epsilon)U}{M}>0
\]
for all sufficiently small \(\epsilon\).
This is an explicit flux/total-response sign reversal with positive
reversible kinetics and fixed totals and affinities.


## 9.8. Contribution boundary

The elementary steady reduction, positivity and monotonicity tools,
likelihood-ratio chord inequality, and linear-fractional vertex principle
are standard. The results here combine them with exact physical
attainability to give the conserved-input pair envelope and the complete
subset-sum/transverse-input classification. General sensitivity signs and
sequestration-induced nonmonotonicity have earlier treatments [13–15].
The additional theorem is an exact magnitude and resource-singularity
classification for the stated finite-affinity class. Global attraction of
its elementary systems is proved in Section 11, rather than inferred from
uniqueness.

# 10. Sharp gain–throughput frontier at the critical total

## 10.1. Scope and notation

The primary new result below concerns the **elementary, completely reversible,
one-complex mechanism for each of two enzymes**. Its reduced steady equations
are equations (1)–(5). It is not claimed for arbitrary hidden
enzyme graphs. Let the fixed substrate and enzyme totals be

\[
S=e=E>0,\qquad f=F>0,
\]

and let the cycle affinity be \(\chi=k^2\), with fixed \(k>1\). Write
\(H=H_e>0\), and orient the steady cycle flux \(J>0\) as in equation (4). Association rates are denoted
\(p_{E0},p_{E1},p_{F0},p_{F1}\), and release rates by the corresponding
\(q\)'s. The association rates have the same bimolecular units; release rates
have different units and are **not** placed under the same numerical ceiling.
Fix an association-rate budget \(K>0\).

The bounds below in fact require only

\[
p_{E0},p_{E1}\le K. \tag{T1}
\]

Their sharp constructions also satisfy \(p_{F0},p_{F1}\le K\).
The dimensionless quantity \(H^2J/(KE^2)\) is invariant when every elementary
rate and the association-rate budget \(K\) are multiplied by the same positive
constant, as under a change of time units. With \(K\) fixed, this normalization
is not invariant under a rate rescaling; that fixed budget prevents the
otherwise unconstrained throughput rescaling. Thus these statements do
not conflict with the rate-rescaling obstruction explicitly discussed in
Owen et al. [1].

The response derivative always varies \(e\) at fixed \(S,F\) and fixed rates.
The equality \(S=e=E\) specifies the baseline point, not the differentiation
path.

## 10.2. A global quadratic gain-throughput inequality

Put

\[
h_\infty=(k-1)/2.
\]

**Theorem T1 (all positive mechanisms at the critical total).** Under (T1),
every positive mechanism at \(S=e=E\) satisfies

\[
\boxed{H^2J\lt KE^2h_\infty^2.} \tag{T2}
\]

**Proof.** Let \(u=Z_E/E\), \(v=Z_F/F\), \(w=x+y\), and
\(\delta=E(1-u)\). Conservation gives

\[
w+Fv=\delta. \tag{T3}
\]

Lemma 6's exact response formula and denominator margin give
\(H\lt h_\infty\Gamma\), where

\[
\Gamma=1+\frac{Eu(u-v)}{M},\qquad
M=w+Eu(1-u)+Fv(1-v).
\]

If \(u\le v\), then \(H\lt h_\infty\). The elementary net flux is less than
the forward association flux:

\[
0\lt J\lt p_{E0}\delta x\le K\delta x\lt KE^2,
\]

which proves (T2) in this case. If \(u>v\), then
\(M>Eu(1-u)\), so

\[
\Gamma\lt 1+\frac{u-v}{1-u}=\frac{1-v}{1-u}.
\]

Using \(x\lt w\lt \delta\) from (T3),

\[
H^2J
\lt h_\infty^2\frac{E^2(1-v)^2}{\delta^2}K\delta w
\le KE^2h_\infty^2.
\]

All variables are strictly positive and \(u,v\in(0,1)\), so the desired
strict bound follows. \(\square\)

This is a global finite-gain bound, but its prefactor is not asserted optimal.
The next theorem determines the exact leading prefactor of the strongest
possible throughput at large gain.

## 10.3. Sharp coefficient and finite-gain refinement

For \(1\lt s\lt k\), define

\[
\kappa(s;k)=\frac{k^2-1}{(s^2-1)(k^2/s^2-1)},
\]

\[
C(s;k)=\frac{s-1}{s+1}\frac{1}{4\kappa(s;k)^2}
=\frac{(s-1)^3(s+1)(k^2-s^2)^2}
 {4(k^2-1)^2s^4}. \tag{T4}
\]

There is a unique \(s_*(k)\in(1,k)\) satisfying

\[
s_*^3(2s_*+1)=k^2(s_*+2). \tag{T5}
\]

It is the unique maximizer of \(C(s;k)\). Set

\[
\boxed{C_*(k)=C(s_*;k)
=\frac{(s_*-1)^3(s_*+1)}{(2s_*^2+s_*+2)^2}.} \tag{T6}
\]

Finally define the explicit finite-gain offset

\[
B_0=h_\infty(1+E/F). \tag{T7}
\]

**Theorem T2 (finite-gain bound with the sharp leading constant).** Every
mechanism in Theorem T1 satisfies

\[
\boxed{J(H-B_0)_+^2\le KE^2C_*(k).} \tag{T8}
\]

In particular, when \(H>B_0\),

\[
J\le\frac{KE^2C_*(k)}{(H-B_0)^2}. \tag{T9}
\]

### 10.3.1. Exact elementary association constraint

Write

\[
p=\frac{A}{Br}>1,\quad q=\frac{Dr}{C}>1,\quad
pq=k^2,\quad
\kappa=1+\frac1{p-1}+\frac1{q-1}
=\frac{k^2-1}{(p-1)(q-1)}.
\]

Let \(\beta=\beta_E\), \(\theta=x/w\), and \(\alpha=w/\delta\).
All three belong to \((0,1)\). Put

\[
L_p=1+(p-1)\beta,\qquad
F_p(\beta,\theta)=
\frac{(p-1)\min\{\theta\beta,(1-\theta)(1-\beta)\}}{L_p}.
\tag{T10}
\]

**Lemma T3.** The budget (T1) implies the exact state-dependent inequality

\[
J\le K\delta^2\alpha F_p(\beta,\theta). \tag{T11}
\]

**Proof.** Let \(U=p_{E0}x+p_{E1}y\). The steady complex equation gives
\((q_{E0}+q_{E1})Z_E=\delta U\), and
\(\beta=p_{E1}y/U\). The definition of \(p\) gives
\(q_{E1}/q_{E0}=p\beta/(1-\beta)\). Consequently,

\[
J=q_{E1}Z_E-p_{E1}\delta y
=\delta U\frac{(p-1)\beta(1-\beta)}{L_p}.
\]

The association bounds give
\(U\le K\min\{x/(1-\beta),y/\beta\}\). Substitute
\(x=\theta\alpha\delta\), \(y=(1-\theta)\alpha\delta\) to obtain
(T11). \(\square\)

### 10.3.2. A uniform critical-geometry bound

Put \(t=\delta/E=1-u\). Conservation implies
\(Fv=(1-\alpha)\delta\). Define

\[
L=\Lambda/E=1-v+\alpha tv\le1,
\]

\[
A_0=M/\delta=2-t-(1-\alpha)v,
\qquad B_1=P_E/\delta=u(1+\alpha v),
\]

\[
D=\kappa A_0-B_1(1-\beta)+\alpha(u-v)\theta,
\qquad
D_0=2\kappa-1+\beta+\alpha\theta.
\tag{T12}
\]

The identity from Lemma 6 \(N=\kappa M-R+P_E\beta+P_F(1-\beta_F)\), and
\(R=P_E+\alpha\delta(v-u)\theta\), show

\[
N/\delta>D. \tag{T13}
\]

A direct identity, with no asymptotic remainder, is

\[
D-(1-t-v)D_0
=\kappa t+v\{(1+\alpha)\kappa-(1+\alpha u)(1-\beta)\}>0.
\tag{T14}
\]

Here \(\kappa>1\) and all other quantities have the stated positive-domain
bounds. Thus, whenever \(t+v\lt 1\),

\[
\frac{H^2J}{KE^2}
\lt \frac{\alpha F_p(\beta,\theta)}{(1-t-v)^2D_0^2}.
\tag{T15}
\]

**Lemma T4 (three-variable extremum).** For every \(p>1\), \(\kappa>1\),

\[
\sup_{0\lt \alpha,\beta,\theta\lt 1}
\frac{\alpha F_p(\beta,\theta)}
 {(2\kappa-1+\beta+\alpha\theta)^2}
=\frac{\sqrt p-1}{\sqrt p+1}\frac1{4\kappa^2}.
\tag{T16}
\]

**Proof.** For fixed \(\beta,\theta\), the factor
\(\alpha/(2\kappa-1+\beta+\alpha\theta)^2\) is strictly increasing
on \((0,1)\): its derivative has the sign of
\(2\kappa-1+\beta-\alpha\theta>0\). Its supremum is at
\(\alpha\uparrow1\). For fixed \(\beta\), the remaining function of
\(\theta\) increases on \((0,1-\beta)\) and decreases on
\((1-\beta,1)\). This follows by differentiating
\(\theta/(d+\theta)^2\) and \((1-\theta)/(d+\theta)^2\),
where \(d=2\kappa-1+\beta>1\). Its maximum therefore occurs at
\(\theta=1-\beta\), and the denominator becomes \(4\kappa^2\).
The last maximization is

\[
\max_{0\lt \beta\lt 1}\frac{(p-1)\beta(1-\beta)}{1+(p-1)\beta}
=\frac{\sqrt p-1}{\sqrt p+1},
\]

uniquely at \(\beta=1/(1+\sqrt p)\), as follows from its quadratic
derivative numerator \(1-2\beta-(p-1)\beta^2\). \(\square\)

### 10.3.3. Proof of Theorem T2 and optimization over affinity allocation

If \(H\le B_0\), (T8) is immediate. If \(H>B_0\ge h_\infty\), the
proof of Theorem T1 forces \(u>v\), and gives

\[
t\lt  h_\infty/H,\qquad
v\lt \delta/F=(E/F)t.
\]

Hence \(t+v\lt B_0/H\lt 1\). Apply (T15)-(T16), with
\(s=\sqrt p\in(1,k)\), to obtain

\[
\frac{H^2J}{KE^2}
\lt \frac{C(s;k)}{(1-B_0/H)^2}
\le\frac{C_*(k)}{(1-B_0/H)^2},
\]

which is (T8).

It remains to justify the maximizer used in (T6). Logarithmic differentiation
of (T4) shows that its interior critical points satisfy (T5). Equivalently,

\[
g(s):=\frac{s^3(2s+1)}{s+2}=k^2.
\]

The function \(g\) is strictly increasing on \((1,\infty)\), since
\(g'(s)/g(s)=3/s+2/(2s+1)-1/(s+2)>0\).
Moreover, \(g(1)=1\lt k^2\) and \(g(k)>k^2\). The derivative of (T4)
is positive before this unique root and negative after it, and (T4) tends to
zero at both endpoints. This proves unique maximality. Substituting
\(k^2=s_*^3(2s_*+1)/(s_*+2)\) in (T4) gives (T6).
\(\square\)

## 10.4. Exact large-gain optimal throughput

For fixed \(E,F,k,K>0\), with \(k>1\), let

\[
J_{\max}(h)=\sup\{J:\ H_e\ge h,\ S=e=E,\ f=F,\ \chi=k^2,
\ 0\lt p_{E0},p_{E1},p_{F0},p_{F1}\le K,
\ q_{E0},q_{E1},q_{F0},q_{F1}>0\}.
\tag{T17}
\]

The supremum is finite because \(J\lt p_{E0}(E-Z_E)x\le KE^2\).

**Theorem T5 (sharp gain-throughput law).**

\[
\boxed{\lim_{h\to\infty}\frac{h^2J_{\max}(h)}{KE^2}=C_*(k).}
\tag{T18}
\]

The same limit holds if only the two \(E\)-association rates are bounded
by \(K\). Thus neither unconstrained release kinetics nor the amount of
the opposing enzyme changes this leading constant.

### 10.4.1. Matching reversible construction

Fix any \(s\in(1,k)\), let

\[
b=k^2/s>s,\qquad
Q=\frac{(s-1)(1+b)}{b-s}>0,
\]

and take \(\varepsilon>0\) sufficiently small. Specify the steady state by

\[
Z_E=E(1-\varepsilon),\quad Z_F=E\varepsilon^2,
\quad w=E\varepsilon(1-\varepsilon),
\]

\[
x=\frac{s}{s+1}w,\qquad y=\frac1{s+1}w.
\tag{T19}
\]

All totals are exactly those in (T17). Set

\[
p_{E0}=p_{E1}=K,\quad
\lambda=KE\varepsilon^2,
\quad q_{E0}=\lambda/(s+1),\quad q_{E1}=s\lambda/(s+1),
\tag{T20}
\]

\[
p_{F0}=p_{F1}=\gamma
=\frac{KE\varepsilon Q}{F-E\varepsilon^2},
\quad \mu=KE(1-\varepsilon)Q,
\]

\[
q_{F0}=\frac b{1+b}\mu,\qquad q_{F1}=\frac1{1+b}\mu.
\tag{T21}
\]

For example,

\[
0\lt \varepsilon\lt \min\{1/2,\sqrt{F/(2E)},F/(2EQ)\}
\tag{T22}
\]

ensures that all rates are positive and \(\gamma\le K\). The elementary
cycle affinity is exactly
\(q_{E1}q_{F0}/(q_{E0}q_{F1})=sb=k^2\).
Direct substitution in both complex equations and the two opposing net fluxes
gives

\[
\boxed{J=KE^2\varepsilon^2(1-\varepsilon)\frac{s-1}{s+1}.}
\tag{T23}
\]

The stationary ratio is \(r=1/s\). Both enzymes have equal association
rates from \(X\) and \(Y\), so \(\beta_E=\beta_F=y/w\). Lemma 6's
exact response identity then reduces to \(H=\Lambda/(\kappa M)\), with
\(p=s^2\), \(q=k^2/s^2\), and \(\kappa=\kappa(s;k)\). Explicitly,

\[
M=E\{2\varepsilon-\varepsilon^2-(E/F)\varepsilon^4\},
\]

\[
\Lambda=E\{1-(E/F)\varepsilon^2(1-\varepsilon+\varepsilon^2)\},
\]

\[
H=\frac{1-(E/F)\varepsilon^2(1-\varepsilon+\varepsilon^2)}
 {\kappa\{2\varepsilon-\varepsilon^2-(E/F)\varepsilon^4\}}
\sim\frac1{2\kappa\varepsilon}. \tag{T24}
\]

Therefore

\[
\lim_{\varepsilon\downarrow0}\frac{H^2J}{KE^2}=C(s;k).
\tag{T25}
\]

The substrate standard-potential difference can also remain fixed: in the
assignment (17), \(\mu_Y-\mu_X=\log(D/C)=\log b\),
independent of \(\varepsilon\). All release rates are bounded above along
the family; the two \(E\)-release rates vanish quadratically, while the
\(F\)-association rates vanish linearly. No lower rate floor is claimed.

### 10.4.2. Proof of Theorem T5

Theorem T2 gives, for \(h>B_0\),

\[
J_{\max}(h)\le\frac{KE^2C_*(k)}{(h-B_0)^2},
\]

so the limit superior in (T18) is at most \(C_*(k)\). For the reverse
inequality choose \(s=s_*\) in (T19)-(T21). The response in (T24) is
continuous, tends to infinity as \(\varepsilon\downarrow0\), and is finite
on every compact subinterval away from zero. The intermediate value theorem
therefore supplies a member with \(H=h\) for every sufficiently large
\(h\), with \(\varepsilon\to0\) as \(h\to\infty\). Equation (T25)
gives the matching limit inferior. The upper bound only used (T1), whereas
the constructed family satisfies all four association ceilings, proving
the final statement as well. \(\square\)

**Useful consequences.** The exponent two is optimal; any purported uniform
\(J=O(H^{-2-\eta})\), \(\eta>0\), under the same constraints is false.
At fixed affinity the entropy-production rate in thermal units is
\(\dot\Sigma=J\log\chi\), so its maximum under the same gain constraint
has the corresponding leading constant \(2\log(k)C_*(k)KE^2\).
This is a throughput ceiling, not a lower energetic cost of high sensitivity.

The coefficient is strictly increasing in \(k\), is less than \(1/4\),
and tends to \(1/4\) as \(k\to\infty\). Monotonicity follows by keeping
\(p=s^2\) fixed and observing that \(\kappa\) decreases as \(k\)
increases; strictness follows by testing the old interior optimizer.
The upper bound \(1/4\) follows immediately from (T4), and the lower
approach follows by taking \(s\to\infty\), \(s/k\to0\).
Near equilibrium,

\[
s_*(k)-1\sim\frac35(k-1),\qquad
C_*(k)\sim\frac{54}{3125}(k-1)^3.
\tag{T26}
\]

For instance, \(C_*(2)\approx0.00526441301684929733\) and
\(s_*(2)\approx1.51651592754973224\).


![Sharp critical gain–throughput asymptotics with an association-rate ceiling. Panel (a) gives the exact coefficient \(C_*(k)\), including its near-equilibrium cubic expansion and large-affinity limit \(1/4\). Panel (b) uses \(S=e=E=F=K=1\), \(k=2\): the positive elementary matching family approaches \(J=C_*(2)/H^2\). All four association rates satisfy the ceiling. The uniform curve \(1/(4H^2)\) and refined curve \(C_*(2)/(H-1)^2\), \(H>1\), are upper bounds; neither is asserted to be the exact finite-\(h\) optimum.](figures/throughput_frontier.png){width=100%}

# 11. Global stability and relaxation of the elementary realizations

## 11.1. Global stability for any finite number of elementary enzymes

This is a self-contained bridge ensuring that the states above are global
attractors of the exact mass-action system. Global convergence of futile
cycles has substantial prior literature and is **not** asserted as a newly
discovered general phenomenon. Monotone chemical networks [19] and the futile-cycle theorem of Angeli and Sontag [20] are precedents. The following proof verifies the exact present system directly.

Consider \(m\ge1\) enzymes, each with one reversible complex,

\[
E_i+X\rightleftharpoons Z_i\rightleftharpoons E_i+Y.
\]

In this subsection only, let \(e_i>0\) be the conserved totals, \(a_i,b_i>0\) the two elementary association
rates, and \(c_i,d_i>0\) the releases to \(X,Y\). Eliminating the free
enzymes, but imposing no timescale approximation, gives

\[
\dot x=\sum_i c_i z_i-x\sum_i a_i(e_i-z_i),
\]

\[
\dot y=\sum_i d_i z_i-y\sum_i b_i(e_i-z_i),
\]

\[
\dot z_i=(e_i-z_i)(a_i x+b_i y)-(c_i+d_i)z_i.
\tag{D1}
\]

The compatibility polytope is

\[
\Omega_S=\{x,y,z_i\ge0:\ x+y+\sum_i z_i=S,\ 0\le z_i\le e_i\},
\quad S>0. \tag{D2}
\]

**Theorem D1 (unique global equilibrium and quantitative contraction).**
For every fixed set of positive rates and totals, (D1) has exactly one
equilibrium in \(\Omega_S\). All its components and all free-enzyme
concentrations are positive. Every solution starting anywhere in
\(\Omega_S\) converges exponentially to it. The following explicit
contraction estimate is valid.

Let \(n=m+2\), \(\lambda_i=c_i+d_i\), \(A_i=\max(a_i,b_i)\), and fix
arbitrary \(\tau,T>0\). Define

\[
\ell_i=\frac{e_i\lambda_i}{\lambda_i+A_iS}
 (1-e^{-(\lambda_i+A_iS)\tau}),
\]

\[
\eta=\min_i\{a_i\ell_i,b_i\ell_i,c_i,d_i\}>0,
\]

\[
R=\max\left\{\sum_i a_i e_i,\sum_i b_i e_i,
 \max_i(A_iS+\lambda_i)\right\}>0,
\]

\[
\epsilon_0=\frac12\min\left\{\frac1n,
 e^{-RT}\min\left(1,\eta T,\frac{\eta^2T^2}{2}\right)\right\},
\quad \rho=1-n\epsilon_0\in[1/2,1).
\tag{D3}
\]

For two solutions \(X(t),\widetilde X(t)\) in the same polytope,

\[
\|X(t+T)-\widetilde X(t+T)\|_1
\le\rho\|X(t)-\widetilde X(t)\|_1\quad(t\ge\tau).
\tag{D4}
\]

In particular, if \(X_*\) is the equilibrium, then for \(t\ge\tau\),

\[
\|X(t)-X_*\|_1
\le\rho^{\lfloor(t-\tau)/T\rfloor}\|X(0)-X_*\|_1.
\tag{D5}
\]

**Proof.** The boundary vector field points into (D2): \(\dot x\ge0\)
at \(x=0\), similarly for \(y\); \(\dot z_i\ge0\) at \(z_i=0\),
and \(\dot z_i=-\lambda_i e_i\lt 0\) at \(z_i=e_i\). The coordinate sum
is conserved. The polytope is compact and the vector field is locally
Lipschitz, so all forward solutions exist globally.

Set \(w_i=e_i-z_i\). Since \(a_i x+b_i y\le A_iS\),

\[
\dot w_i=\lambda_i e_i-(\lambda_i+a_i x+b_i y)w_i
\ge\lambda_i e_i-(\lambda_i+A_iS)w_i.
\]

Variation of constants or the scalar comparison principle gives
\(w_i(t)\ge\ell_i\) for \(t\ge\tau\), uniformly over initial states.

The Jacobian \(D\mathcal F\) of (D1) is Metzler. Its only nonzero
off-diagonal entries are

\[
\partial_{z_i}\dot x=a_i x+c_i,\quad
\partial_{z_i}\dot y=b_i y+d_i,\quad
\partial_x\dot z_i=a_i(e_i-z_i),\quad
\partial_y\dot z_i=b_i(e_i-z_i).
\tag{D6}
\]

Its columns sum to zero, and every leaving rate is at most \(R\).
For the difference of two solutions, the mean-value identity gives
\(\dot\Delta=Q(t)\Delta\), where

\[
Q(t)=\int_0^1D\mathcal F(\widetilde X(t)+s\Delta(t))\,ds.
\]

The polytope is convex, so \(Q(t)\) has the same Metzler, conservation,
and leaving-rate properties. For \(t\ge\tau\), all the edges of the
bidirected bipartite graph \(\{x,y\}\leftrightarrow\{z_i\}\) have
rates at least \(\eta\). This graph has directed diameter at most two.

Let \(U(t+T,t)\) be the transition matrix of \(Q\). Positivity of the
linear system and column conservation make it column stochastic. In the
Peano--Baker expansion for \(Q+RI\), the term along a path of length
zero, one or two gives, for every pair of indices,

\[
U_{ij}(t+T,t)\ge
e^{-RT}\min\{1,\eta T,\eta^2T^2/2\}\ge\epsilon_0.
\]

Write \(U=\epsilon_0\mathbf1\mathbf1^\top+\rho V\), where \(V\)
is column stochastic. Since \(\mathbf1^\top\Delta=0\),
\(\|U\Delta\|_1\le\rho\|\Delta\|_1\). This proves (D4).
The same positivity/conservation argument without a strict entry bound
shows nonexpansion in \(\ell^1\) on every time interval.

Consequently the flow map at time \(\tau+T\) is a strict contraction of
the complete metric space \(\Omega_S\). It has a unique fixed point
by the contraction-mapping theorem. Flow commutation shows that every
forward image of this fixed point is another fixed point of the same map;
uniqueness forces all those images to coincide. The point is therefore
an equilibrium, not a nonconstant periodic orbit. Any equilibrium is a
fixed point, so it is unique.

The free-enzyme bound implies \(e_i-z_i>0\) at equilibrium. If \(x=0\)
there, \(\dot x=\sum c_i z_i=0\) would force every \(z_i=0\), and
then \(y=S>0\) would give \(\dot z_i=e_i b_iS>0\), a contradiction.
The same argument proves \(y>0\); the complex equations then imply
\(0\lt z_i\lt e_i\). Finally iterating (D4) and using nonexpansion proves
(D5). \(\square\)

The Jacobian at equilibrium has a simple zero eigenvalue corresponding
to variation of \(S\), and all eigenvalues on the conserved tangent
subspace have negative real parts, as also follows directly from (D4).
The constants depend on the fixed positive rates and may deteriorate
along the high-gain sequence. No uniform relaxation speed is asserted
for the entire admissible family.

## 11.2. Relaxation of the throughput-optimal family

For (T19)-(T21), the complex subsystem closes exactly, and its negative
Jacobian is

\[
KE\begin{pmatrix}
2\varepsilon&\varepsilon\\
Q\varepsilon&Q(1-(E/F)\varepsilon^3)/(1-(E/F)\varepsilon^2)
\end{pmatrix}. \tag{D7}
\]

The remaining nonzero mode is
\(-KE\varepsilon(1+Q)\). The two eigenvalues of (D7) have positive
real parts; one tends to \(KEQ\), while the other is asymptotic to
\(2KE\varepsilon\). Thus the smallest positive decay rate satisfies

\[
g_\varepsilon\sim KE\varepsilon\min\{2,1+Q\}.
\tag{D8}
\]

At the throughput-optimal \(s=s_*\), (T5) gives

\[
Q=s_*+1/s_*-1/2>3/2.
\]

Hence

\[
\lim_{\varepsilon\downarrow0}\frac{H g_\varepsilon}{KE}
=\frac1{\kappa(s_*;k)}. \tag{D9}
\]

This proves critical slowing for the matching family and its precise
coefficient. It is **not** a universal sharp speed bound over arbitrary
kinetics. The universal optimization theorem established here is about
throughput.


# 12. Reproducibility, interpretation, and limitations

## 12.1 What the results do and do not optimize

The two-enzyme frontier optimizes all positive reduced kinetic coefficients at fixed totals and cycle affinity. Every finite optimum is a strict supremum approached by positive elementary mechanisms, not a finite mechanism with a zero rate. The multichannel theorem fixes the maximum pairwise catalytic affinity and specifies when each conserved-input direction can be amplified without a finite kinetic ceiling. At an intersection of resource surfaces, boundedness requires tangency to every critical proper subset; tangency to just one equality does not suffice.

For a two-enzyme model, \(\mathcal H\to h_\infty\) as \(S\to\infty\) with \(e,f,k\) fixed, while \(\mathcal H\to(k-1)/(k+1)\) as \(S\downarrow0\). These are limits of optimized suprema. The fixed-kinetics limiting theorems in [1] take different limits and remain valid. Affinity \(\chi=1\) gives zero response in the two-enzyme case. If every \(\rho_i\) is equal in the multichannel case, \(r\) is that common ratio and every response vanishes. The singular-set theorem assumes strictly positive allowed affinity diameter \(k>1\).

The throughput theorem places a ceiling on achievable flux under a high response requirement. At fixed affinity the entropy-production rate is \(J\log\chi\) in thermal units, so the corresponding maximum dissipation also falls as \(h^{-2}\). This is not a positive lower energetic cost of sensitivity. The constants in global convergence depend on the particular positive rates; neither that theorem nor the one-family slowing calculation supplies a uniform optimal-speed law.

## 12.2 Reproducible checks

The accompanying Python scripts use exact rational arithmetic or symbolic identities wherever feasible. Response checks independently differentiate the original steady equations and compare the resulting two-by-two linear solve with the derived formulas. They do not treat the new response expression as an independent derivative.

| Program | Main checks |
| --- | --- |
| check_response.py | The original two-enzyme equations, exact witnesses, perturbed-total derivatives, critical stability, and occupancy limits |
| sharp_frontier_check.py | Thirteen symbolic identities and 18 exact jump-threshold checks; 20,250 rational geometries and 60,750 response inequalities across 270 resource/affinity choices; positive near-extremizers |
| multichannel_check.py | Exact responses and bounds in 336 positive rational models with \(m=2,\ldots,8\), 14 fixed-resource singular witnesses, and six common-dilution sharpness witnesses |
| dynamics_verify.py | Six symbolic identities; 1,028 rational critical geometries; four 70-digit matching families with the full mass-action Jacobian and stable nonzero spectrum |

Finite diagnostics can expose algebra or implementation errors; the written proofs establish the universal quantifiers and limiting statements. Standard Python, SymPy, and mpmath suffice for the algebraic checks. No biological data are used, and every displayed family is a model calculation.

## 12.3 Remaining limits

All statements concern deterministic steady response of the free ratio \(y/x\), not the total amount of modified substrate. The elementary networks have one substrate per complex, two shared free substrate states, constant enzyme totals, and fully positive reversible kinetics. The multichannel class allows different pairwise catalytic affinities within the stated diameter; it does not impose one common chemostatted fuel for every channel or fix every intermediate standard chemical potential. A single two-enzyme cycle does admit the explicit local-detailed-balance realization in Section 3, and the throughput matching family preserves its stated substrate potential difference.

General enzyme mechanisms that reduce to equations (1)–(3) inherit the steady statements through the established reduction [1,3]. The elementary-rate budget and full-dynamics claims are not automatically transferred to arbitrary hidden enzyme graphs. Additional substrates, multisubstrate complexes, synthesis or degradation, varying fuels, finite observation times, stochastic molecular precision, and experimental feasibility require separate models and arguments.

The high-gain constructions allow some positive rates to approach zero and some free concentrations to vanish; no positive lower rate or concentration floor is imposed. They show mathematical attainability within the explicit class, without promising unrestricted biological performance. The sharp finite-\(h\) throughput frontier, the optimal speed frontier, and closed finite-resource constants for all multichannel regions are not solved here.

The literature comparison uses the available primary full texts or identified sections and discloses access limits. Qian [6] was read in its accepted author manuscript. For [11,12], only publisher abstracts/previews and metadata were available. For [14,19,20], this review did not independently inspect every proof. The comparison with [18] concerns its published main-result and conservation sections, not a line-by-line audit of that entire work. These limits prevent an exhaustive priority claim. This manuscript provides written mathematical proofs and executable diagnostics; it does not provide a completed proof-assistant verification. This manuscript has not undergone external peer review.


# References

1. J. A. Owen, P. Talla, J. W. Biddle, and J. Gunawardena. Thermodynamic bounds on ultrasensitivity in covalent switching. *Biophysical Journal* **122**(10), 1833-1845 (2023). [doi:10.1016/j.bpj.2023.04.015](https://doi.org/10.1016/j.bpj.2023.04.015).

2. J. A. Owen, T. R. Gingrich, and J. M. Horowitz. Universal Thermodynamic Bounds on Nonequilibrium Response with Biochemical Applications. *Physical Review X* **10**, 011066 (2020). [doi:10.1103/PhysRevX.10.011066](https://doi.org/10.1103/PhysRevX.10.011066).

3. T. Dasgupta, D. H. Croll, J. A. Owen, M. G. Vander Heiden, J. W. Locasale, U. Alon, L. C. Cantley, and J. Gunawardena. A fundamental trade-off in covalent switching and its circumvention by enzyme bifunctionality in glucose homeostasis. *Journal of Biological Chemistry* **289**, 13010-13025 (2014). [doi:10.1074/jbc.M113.546515](https://doi.org/10.1074/jbc.M113.546515).

4. B. M. C. Martins and P. S. Swain. Ultrasensitivity in Phosphorylation-Dephosphorylation Cycles with Little Substrate. *PLOS Computational Biology* **9**(8), e1003175 (2013). [doi:10.1371/journal.pcbi.1003175](https://doi.org/10.1371/journal.pcbi.1003175).

5. S. Feng, J. F. Ollivier, and O. S. Soyer. Enzyme Sequestration as a Tuning Point in Controlling Response Dynamics of Signalling Networks. *PLOS Computational Biology* **12**(5), e1004918 (2016). [doi:10.1371/journal.pcbi.1004918](https://doi.org/10.1371/journal.pcbi.1004918).

6. H. Qian. Thermodynamic and kinetic analysis of sensitivity amplification in biological signal transduction. *Biophysical Chemistry* **105**, 585-593 (2003). [doi:10.1016/S0301-4622(03)00068-1](https://doi.org/10.1016/S0301-4622(03)00068-1).

7. H.-M. Chun and J. M. Horowitz. Trade-offs between number fluctuations and response in nonequilibrium chemical reaction networks. *Journal of Chemical Physics* **158**, 174115 (2023). [doi:10.1063/5.0148662](https://doi.org/10.1063/5.0148662).

8. S. Legewie, N. Blüthgen, R. Schäfer, and H. Herzel. Ultrasensitization: Switch-Like Regulation of Cellular Signaling by Transcriptional Induction. *PLOS Computational Biology* **1**(5), e54 (2005). [doi:10.1371/journal.pcbi.0010054](https://doi.org/10.1371/journal.pcbi.0010054).

9. J. A. Owen and J. M. Horowitz. Size limits the sensitivity of kinetic schemes. *Nature Communications* **14**, 1280 (2023). [doi:10.1038/s41467-023-36705-8](https://doi.org/10.1038/s41467-023-36705-8).

10. R. Martinez-Corral, K.-M. Nam, A. H. DePace, and J. Gunawardena. The Hill function is the universal Hopfield barrier for sharpness of input–output responses. *Proceedings of the National Academy of Sciences USA* **121**(22), e2318329121 (2024). [doi:10.1073/pnas.2318329121](https://doi.org/10.1073/pnas.2318329121).

11. H. Qian and T. C. Reluga. Nonequilibrium Thermodynamics and Nonlinear Kinetics in a Cellular Signaling Switch. *Physical Review Letters* **94**, 028101 (2005). [doi:10.1103/PhysRevLett.94.028101](https://doi.org/10.1103/PhysRevLett.94.028101). Abstract and metadata checked; full text unavailable in this review.

12. P. Roy and G. Gangopadhyay. Non-equilibrium thermodynamics of Phosphorylation–dephosphorylation ultrasensitive transition and critical behavior of MAPK cascade circuits. *Journal of Chemical Sciences* **138**, 95 (2026). [doi:10.1007/s12039-026-02528-5](https://doi.org/10.1007/s12039-026-02528-5). Publisher preview checked; full text unavailable in this review.

13. E. D. Sontag. A technique for determining the signs of sensitivities of steady states in chemical reaction networks. *IET Systems Biology* **8**(6), 251–267 (2014). [doi:10.1049/iet-syb.2014.0025](https://doi.org/10.1049/iet-syb.2014.0025).

14. G. Shinar, U. Alon, and M. Feinberg. Sensitivity and Robustness in Chemical Reaction Networks. *SIAM Journal on Applied Mathematics* **69**(4), 977–998 (2009). [doi:10.1137/080719820](https://doi.org/10.1137/080719820). Publisher abstract and institutional metadata checked.

15. V. Ramesh and J. Krishnan. A unified approach to dissecting biphasic responses in cell signaling. *eLife* **13**, e86520 (version of record, 8 March 2024; accepted manuscript, 6 December 2023). [doi:10.7554/eLife.86520](https://doi.org/10.7554/eLife.86520). The inspected publisher v2 PDF carries the 2023 volume-12 masthead; model sections and version metadata were checked.

16. A. Deshpande and T. E. Ouldridge. Optimizing enzymatic catalysts for rapid turnover of substrates with low enzyme sequestration. *Biological Cybernetics* **114**, 653–668 (2020). [doi:10.1007/s00422-020-00846-6](https://doi.org/10.1007/s00422-020-00846-6). The model and optimization definitions were checked in the author manuscript.

17. A. Sahin, D. R. Weilandt, and V. Hatzimanikatis. Optimal enzyme utilization suggests that concentrations and thermodynamics determine binding mechanisms and enzyme saturations. *Nature Communications* **14**, 2618 (2023). [doi:10.1038/s41467-023-38159-4](https://doi.org/10.1038/s41467-023-38159-4).

18. S. Liang, P. De Los Rios, and D. M. Busiello. Thermodynamic Space of Chemical Reaction Networks. *Physical Review X* **16**, 041026 (2026). [doi:10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5).

19. P. De Leenheer, D. Angeli, and E. D. Sontag. Monotone chemical reaction networks. *Journal of Mathematical Chemistry* **41**, 295–314 (2007). [doi:10.1007/s10910-006-9075-z](https://doi.org/10.1007/s10910-006-9075-z). Primary abstract and author publication record checked.

20. D. Angeli and E. D. Sontag. Translation-invariant monotone systems, and a global convergence result for enzymatic futile cycles. *Nonlinear Analysis: Real World Applications* **9**, 128–140 (2008). [doi:10.1016/j.nonrwa.2006.09.006](https://doi.org/10.1016/j.nonrwa.2006.09.006). Publisher abstract and author publication record checked.
