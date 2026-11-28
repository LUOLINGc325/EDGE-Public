---
title: "Information, Kinetics, and Statistical Cost of Net-Cycle Timing"
subtitle: "Exact reconstruction, near-stall precision, and finite local interventions in driven Markov rings"
date: "28 November 2026"
lang: en
---

# Abstract

We study the information contained in first-passage times through one positive net period of a continuous-time Markov ring, allowing arbitrary negative excursions. Exact timing data determine the affinity and a spectral polynomial but generally leave a positive-dimensional family of microscopic rates. We retain the sharp finite-moment reconstruction and the complete inverse-spectral description of this ambiguity, and develop the statistical and experimental consequences. For an unknown stage count bounded by $M$, any initial mixed Laplace-jet design of scalar cost $M+1$ reconstructs the timing law; the count is sharp even for deterministic adaptive designs within this observation class. Fixed positive Laplace frequencies yield uniformly bounded estimates of the spectral scale as the affinity approaches zero. With $N$ completed passages and unknown microscopic rates in a fixed positive compact class, one observable affinity estimator has a uniform squared-risk upper bound $K(A/N+N^{-2})$, matched in order by a local two-point minimax lower bound in the actual finite-ring experiment. The same estimator has a non-Gaussian critical limit when $NA$ is bounded and an asymptotically Gaussian risk $2A/N$ when $A\to0$ and $NA\to\infty$. With a fixed physical observation time $t$, completed record times alone instead attain squared-risk order $t^{-1}$, matching a lower bound even for the full jump path. Finally, the joint stopped aggregate law of the passage time and occupations of two adjacent phases identifies every labeled microscopic rate. One occupation marker, even supplemented by all amplitudes of its clock perturbation, cannot do so. Baseline timing and two specified finite local interventions at one phase provide an alternative exact reconstruction from three scalar timing laws; $3n-1$ exact moments suffice when $n$ is known. The classical inverse-spectral and inverse-Gaussian mechanisms are credited explicitly. The conclusions concern the stated ring, observation, and budget classes.

# Overview: three different information questions

The same ring can support three distinct inverse questions. What does the exact distribution of a single completed net cycle determine? How accurately can its identifiable affinity be estimated near stalling with finite resources? Which additional aggregate measurements or controlled interventions recover the microscopic rates that the timing marginal loses? Keeping the observation and resource convention explicit is essential: an exact distribution, $N$ completed samples, and a trajectory stopped at a fixed calendar horizon are different experiments.

The model and structural results are given in Sections 1–8. Write $u_i$ for a forward edge rate and $w_i$ for the rate on the reversed edge. For the positive net-period passage time $T$, put

$$
U=\prod_i u_i,\quad V=\prod_i w_i,\quad A=\log(U/V)>0,\quad
\rho=e^{-A},\quad P(s)=\det(sI-L).
$$

The exact identity

$$
H(s)^{-1}+\rho H(s)=1+\rho+P(s)/U,
\qquad H(s)=\mathbb E e^{-sT},
$$

connects the timing observation to a degree-$n$ polynomial. With
$D=(P+U+V)/\sqrt{UV}$ and $C=D'(0)$, it also gives

$$
H(s)=\exp\!\left\{A/2-\operatorname{arcosh}(D(s)/2)\right\},
\qquad \mathbb E T=\frac{C}{2\sinh(A/2)}.
$$

Here $A$ and $C$ are identifiable timing invariants; the individual rates generally are not. Exact identification of the invariant must therefore be distinguished from either estimation accuracy or full kinetic identification.

## Main results and assumptions

| Experiment | Assumptions and data | Conclusion | Proof |
|---|---|---|---|
| Exact unmarked timing | Positive rates, $A>0$, $3\le n\le M$; $M+1$ moments | Affinity, size, products, polynomial and full timing law; sharp lower bound | Sections 2–4 |
| All compatible microscopic rates | Same complete timing law | Classical Jacobi isospectral fiber; unique rates only for uniform forward and uniform reverse rates | Sections 5–8 |
| Exact designed observations | Any initial Laplace jets of total scalar cost $M+1$ | Same reconstruction; $n$ or fewer scalar jets cannot universally identify affinity at known $n$ | L1–L2 |
| $N$ completed net cycles | Unknown $3\le n\le M$, all rates in known $[r,R]$, $0< A\le A_0\le1$ | Implementable uniform risk upper bound and matching local two-point minimax lower bound of order $A/N+N^{-2}$ | L3–L5, S1–S2 |
| Near-stall limits | Same compact class; $NA\to a$ or $A\to0$, $NA\to\infty$ | Critical inverse-Gaussian/Levy experiment, convergence of actual risks, and Gaussian risk $2A/N$ | S3–S5 |
| Fixed calendar horizon $t$ | Net-cycle record times and right-censoring, same compact class including $A=0$ | Achievable squared risk $K/t$ and matching $c/t$ lower bound | B1–B3 |
| Stopped aggregate occupations | Joint law of $(T,O_0,O_1)$ at adjacent known phases | Every labeled rate; one occupation marker fails in the worst case | G1–G4 |
| Finite local interventions | Baseline; one phase's outgoing clock multiplier $c\ne1$; its forward multiplier $d>1$ | Three timing laws identify all rates by a rational inverse; $3n-1$ exact scalar moments suffice | G5–G6 |

The statistical constants may depend on $M,r,R,A_0$ and the chosen positive Laplace frequencies, but never on the unknown individual rates, their spectral gaps, or a positive lower bound on $A$. The endpoint $A=0$ is explicitly a recurrent boundary experiment; the original structural and intervention theorems retain $A>0$. All alternatives used for the statistical lower bounds can be chosen to have strictly positive affinity and rates. Rate bounds and the stage bound are inputs, not estimated guarantees for arbitrary hidden networks.

The stopped occupations are $O_i=\int_0^T1_{\{X_s\bmod n=i\}}\,ds$. These measurements require recognition of the selected phases and detection of a net-cycle endpoint. Each record retains only aggregate values, without the internal visit order or individual sojourn durations. The joint distribution in the two-marker theorem includes its mixed dependence; two separate marginal distributions are not substituted for it. The stated marker minimum is within this defined measurement class. The intervention theorem assumes exact, known, phase-specific multipliers on an otherwise unchanged system. Its three settings and finite-moment upper bound are not claimed optimal among all possible active experiments.

## Relation to established results

Cycle-passage fluctuation identities [BC14], characteristic-polynomial inverse counting statistics [B14, SK17], and visible-transition thermodynamic inference [MES22, HDPR22] are direct predecessors. The periodic Jacobi discriminant criterion and isospectral torus are classical [F80, EY12, E16, DKS10], as are the underlying Volterra flow and local spectral reconstruction [T00, GT98, GKM02]. Sections 1–8 supply the reduction to the precise positive net-cycle timing experiment; they do not claim those imported theories as new.

There are also direct kinetic-identification predecessors. Xiang and collaborators [XYD13, XZD24, XD25] identify cyclic generators using two adjacent observed states and sojourn/hitting distributions, including positive single cycles without a genericity restriction. Wu and Jia [WJ25] provide a general coarse-grained-trajectory framework for parameter recovery and nonequilibrium identification. Thus neither two neighboring states nor parameter inference from partial observations is a new principle. The conclusions here specify what remains identifiable after compression to a stopped aggregate vector, and give a separate finite-intervention protocol retaining only one timing variable per experimental run. They do not establish statistical sufficiency relative to a richer observed trajectory or an experimental-cost advantage.

Local spectral perturbation methods are likewise established. In particular, del Rio and Kudryavtsev [DRK12] reconstruct Green-function information from original and finitely perturbed mass-spring spectra and analyze the associated ambiguity. First-passage response inference is treated by Keidar and Reuveni [KR26]. The new protocol theorem is specific: two distinct, known finite rate multipliers at the same phase, added to the baseline net-cycle timing law, recover every labeled positive rate. The proof derives the necessary minors and directional cofactor directly from those three observations. It is not a claim that finite perturbations or Green-function inversion were first introduced here.

On the statistical side, inverse-Gaussian inference and zero-drift testing, including unknown Brownian scale, were studied by Nadas, Seshadri–Shuster and Chhikara–Folks. Bebon–Godec establish nonasymptotic first-passage uncertainty under their reversible-process assumptions, and Polettini–Neri discuss finite-data effective affinities using directional observations. Those precedents are detailed in S7. The statistical contribution here is a uniform, matching finite-ring result for an unknown microscopic nuisance: a fully observable estimator across the singular transition, actual risk limits, and matching attainable and impossible rates under both completed-sample and physical-time budgets. The exact fixed-root likelihood family in S5 supports local information comparisons; a full asymptotic equivalence of the unknown-nuisance experiment to a Gaussian or inverse-Gaussian family is not asserted.

The mathematical results below are complete written statements with proofs and explicitly identified classical inputs. Reproducible finite checks illustrate the formulas and implementations. They do not replace the general proofs. No machine-checked formalization or external peer-review acceptance is asserted.

## Notation and reading guide

Part II's known-affinity section K writes $\mathcal A$ for the affinity; elsewhere the same quantity is denoted by $A$. The expression $H^{-1}$ denotes the reciprocal transform $1/H$, not an inverse function. The locally defined interpolation weights $w_i$ in L3–L5 are distinguished by context from the edge rates of Section 1. Theorems S1–S5 restrict the affinity to $0\le A\le A_0\le1$; Part IV uses the class of L3 with $U\ge V$ and does not require that additional upper restriction. Throughout both statistical experiments, the rate bounds and stage upper bound are known inputs.

Readers primarily interested in estimation can follow L3–L5, S1–S4 and B1–B3 after the transform identity in Section 3. Readers interested in kinetic recovery can follow Sections 4–5 and G.1–G.6. The proofs and classical dependency statements of the retained exact inverse problem remain in Sections 1–8.

# Part I. Exact timing information and its kinetic ambiguity

# 1. Model, observation, and main statements

## 1.1. Positive periodic rings

Fix an integer $n\ge3$. Indices on rate arrays are read modulo $n$. Let

$$
u_i>0,\qquad w_i>0,\qquad i=0,\ldots,n-1,
\tag{1.1}
$$

Thus the rate vector lies in

$$
(u_0,\ldots,u_{n-1},w_0,\ldots,w_{n-1})\in(0,\infty)^{2n}.
\tag{1.2}
$$

On the lifted state space $\mathbb Z$, the process $X_t$ jumps from $k$ to $k+1$ at rate $u_k$, and from $k$ to $k-1$ at rate $w_{k-1}$. Thus $w_i$ reverses the edge whose forward rate is $u_i$. Periodicity makes all exit rates bounded, so this chain is nonexplosive. Define

$$
U=\prod_{i=0}^{n-1}u_i,\qquad
V=\prod_{i=0}^{n-1}w_i,\qquad
\rho=\frac VU,\qquad
A=\log\frac UV.
\tag{1.3}
$$

We assume $U>V$, or equivalently $0<\rho<1$ and $A>0$.

The quotient generator, acting on functions on the $n$ phases, is

$$
(Lf)_i=u_i f_{i+1}+w_{i-1}f_{i-1}-(u_i+w_{i-1})f_i.
\tag{1.4}
$$

Let

$$
P(s)=\det(sI-L),\qquad
\frac{P(s)}U=\sum_{j=1}^{n}p_js^j.
\tag{1.5}
$$

The polynomial $P$ is monic of degree $n$, $P(0)=0$, and $p_n=1/U>0$.

## 1.2. The timing marginal

Starting at an integer $k$, observe

$$
T=\inf\{t\ge0:X_t=k+n\}.
\tag{1.6}
$$

Negative excursions before $T$ are unrestricted. The observable is a first hitting time of a positive **net displacement**. It is distinct from a two-boundary exit time, and from the waiting time between arbitrary positive crossings of a visible edge. The positional definition does not require prior knowledge of $A$. Section 2 proves that its distribution is independent of the initial phase and has a finite exponential moment.

The data in the finite inverse problem are only the leading raw moments

$$
m_j=\mathbb E[T^j],\qquad 1\le j\le K.
\tag{1.7}
$$

Neither a reverse-passage distribution nor direction frequencies are included. Successive record passages from $kn$ to $(k+1)n$ give independent samples of this law when the observation identifies these record levels. Acquiring a net-cycle record can require signed crossings or net-position information; the restriction here concerns the timing statistic retained after acquisition.

The integer $n$ counts elementary positions in the observed cycle. It need not be the minimal period of a repeated rate pattern. For example, a uniform-rate chain still has the degree-$n$ identity below when the target displacement is $n$. Statements about recovering $n$ apply within this precisely specified ring class; they do not infer an unrestricted hidden-state dimension for arbitrary networks.

## 1.3. Main results

Write

$$
H(s)=\mathbb E[e^{-sT}],\qquad
h_0=1,\qquad h_j=\frac{(-1)^jm_j}{j!},
\tag{1.8}
$$

and calculate reciprocal coefficients by

$$
b_0=1,\qquad
b_j=-\sum_{k=1}^{j}h_kb_{j-k}.
\tag{1.9}
$$

The central identity is

$$
\boxed{H(s)^{-1}+\rho H(s)=1+\rho+\frac{P(s)}U.}
\tag{1.10}
$$

The results proved below are as follows.

1. **Sharp moment threshold.** If $3\le n\le M$, the first $M+1$ exact moments recover

   $$
   \rho=-\frac{b_{M+1}}{h_{M+1}},\qquad
   p_j=b_j+\rho h_j\quad(1\le j\le M).
   \tag{1.11}
   $$

   The degree and leading coefficient recover $n,U$, and then $V,A,P$ and $H$. For each fixed $n$, a strictly positive family with varying $\rho$ and identical first $n$ moments exists. Therefore $n+1$ is the sharp worst-case count when $n$ is known, and $M+1$ is sharp when only $n\le M$ is known.

2. **Spectral realizability.** The recovered polynomial

   $$
   D(s)=\frac{1+\rho+\sum_{j=1}^{M}p_js^j}{\sqrt\rho}
   \tag{1.12}
   $$

   determines whether the exact finite vector is realizable: its distinct real critical points must reach or exceed the alternating levels $2$ and $-2$ in the prescribed directions, and its band set $\{x:|D(x)|\le2\}$ must be strictly negative. The complete conditions, including the degree and positivity requirements, appear in Theorem 6.2.

3. **All compatible microscopic rates.** The complete passage law is equivalent to the periodic Jacobi discriminant $D$. Classical inverse spectral theory then identifies its labeled positive-rate fiber with $(S^1)^g$, where $g$ is the number of open finite gaps of the recovered band set. All $n-1$ gaps open gives dimension $n-1$; closed gaps reduce this dimension.

4. **Constructive nonuniqueness and exact uniqueness criterion.** The explicit global flow

   $$
   \dot u_i=2u_i(w_{i-1}-w_i),\qquad
   \dot w_i=2w_i(u_i-u_{i+1})
   \tag{1.13}
   $$

   preserves positivity and the entire passage law. It is stationary exactly when $u_i$ is constant and $w_i$ is constant. Conversely, the passage law of such a uniform model determines every individual rate. This dichotomy has a direct proof independent of the global isospectral-torus theorem.

The determinant method and inverse spectral theorems used here are established results. The manuscript's proposed contribution is their application to the complete inverse problem for this restricted timing marginal, including the sharp positive-realizable moment obstruction. Section 9 distinguishes this claim from nearby prior work and records the limits of the novelty assessment.

# 2. Probabilistic preparation

## 2.1. Exponential integrability

**Lemma 2.1.** For every model in Section 1, there exists $\eta>0$ such that $\mathbb E[e^{\eta T}]<\infty$.

**Proof.** Start at $0$, and let $\tau$ be the first exit from $(-n,n)$. Write $D_0=X_\tau/n\in\{-1,1\}$. From each of the finitely many internal sites, a prescribed monotone path reaches a boundary in at most $2n$ jumps. Positivity of the rates gives $t_0>0$ and $\delta>0$ with

$$
\inf_{x\in\{-n+1,\ldots,n-1\}}
\mathbb P_x(\tau\le t_0)\ge\delta.
$$

The Markov property implies a geometric bound on $\mathbb P_x(\tau>rt_0)$, so $\tau$ has a finite exponential moment.

The splitting probability $p=\mathbb P(D_0=1)$ equals $1/(1+\rho)$. Indeed, a harmonic hitting probability $f$ satisfies

$$
u_k(f_{k+1}-f_k)=w_{k-1}(f_k-f_{k-1}),
$$

With $\Delta_k=f_k-f_{k-1}$, periodicity gives $\Delta_{k+n}=\rho\Delta_k$. The increments from $0$ to $n$ sum to $\rho$ times the increments from $-n$ to $0$. Applying $f_{-n}=0$ and $f_n=1$ yields $f_0=1/(1+\rho)$. Thus $p>1/2$; put $q=1-p$.

Successive passages between neighboring multiples of $n$ produce independent identically distributed pairs $(\tau_j,D_j)$. Let

$$
S_r=\sum_{j=1}^{r}D_j,\qquad
K=\inf\{r\ge1:S_r=1\}.
$$

The biased random walk $S_r$ has $K<\infty$ almost surely, and

$$
T=\sum_{j=1}^{K}\tau_j.
$$

Set $r_0=\sqrt{q/p}$ and

$$
a(\eta)=\mathbb E[e^{\eta\tau};D_0=1],\qquad
b(\eta)=\mathbb E[e^{\eta\tau};D_0=-1].
$$

At $\eta=0$,

$$
c(0):=r_0a(0)+r_0^{-1}b(0)=2\sqrt{pq}<1.
$$

For a sufficiently small $\eta>0$, exponential integrability and continuity give $c(\eta)<1$. On $\{K=k\}$ we have $S_k=1$, and hence

$$
\begin{aligned}
r_0\mathbb E[e^{\eta T};K=k]
&=\mathbb E\!\left[
 e^{\eta\sum_{j=1}^{k}\tau_j}r_0^{S_k};K=k\right]\\
&\le\mathbb E\!\left[
 e^{\eta\sum_{j=1}^{k}\tau_j}r_0^{S_k}\right]
=c(\eta)^k.
\end{aligned}
$$

Summing proves the result. The argument is unchanged for any initial phase. $\square$

## 2.2. Phase independence

**Lemma 2.2.** The law of $T$ does not depend on the initial phase $k\bmod n$.

**Proof.** Decompose passage from $k$ to $k+n$ into the successive one-level passages from $k+j$ to $k+j+1$, $j=0,\ldots,n-1$. By the strong Markov property their durations are independent. Each duration's law depends only on its starting phase. Starting at a different phase cyclically permutes the same $n$ factors of the Laplace transform, so the product is unchanged. Each one-level duration is bounded by a whole-period passage from the same starting point; Lemma 2.1 supplies the required finiteness. $\square$

# 3. The exact polynomial identity

For a real boundary exponent $z$, define $L_z$ on one period by (1.4), with the conventions

$$
f_n=e^zf_0,\qquad f_{-1}=e^{-z}f_{n-1}.
\tag{3.1}
$$

Only the two noncontractible permutation cycles in a determinant expansion carry a net boundary exponent. They contribute $-Ue^z$ and $-Ve^{-z}$. Every other term has cancelling boundary factors. Evaluating at $z=0$ fixes the remaining polynomial, giving

$$
\det(sI-L_z)=P(s)+U+V-Ue^z-Ve^{-z}.
\tag{3.2}
$$

This argument uses the simple-ring assumption $n\ge3$; channel-labeled one- and two-phase models are outside the present convention.

**Proposition 3.1.** Equation (1.10) holds for every $s\ge0$ and analytically in a neighborhood of $0$.

**Proof.** For $k\le n$, put

$$
f_k=\mathbb E_k[e^{-s\tau_n}],\qquad
\tau_n=\inf\{t\ge0:X_t=n\}.
$$

We have $f_n=1$, $f_0=H(s)$, and, for $k\le0$, the strong Markov property and Lemma 2.2 give

$$
f_k=H(s)f_{k+n}.
\tag{3.3}
$$

First-step analysis yields, for $i=0,\ldots,n-1$,

$$
(s+u_i+w_{i-1})f_i=u_if_{i+1}+w_{i-1}f_{i-1}.
\tag{3.4}
$$

The vector $(f_0,\ldots,f_{n-1})$ is nonzero. Its boundary values satisfy

$$
f_n=H(s)^{-1}f_0,\qquad f_{-1}=H(s)f_{n-1}.
$$

Substitute $e^z=H(s)^{-1}$ in (3.2), set the determinant to zero, and divide by $U$. Lemma 2.1 gives analyticity around $0$. $\square$

The branch selected by $H(0)=1$ is

$$
H(s)=\frac{P(s)+U+V-
\sqrt{(P(s)+U+V)^2-4UV}}{2V}.
\tag{3.5}
$$

The square root is positive at $s=0$, where it equals $U-V$. The coefficient arguments below require only Proposition 3.1.

# 4. Finite moments: reconstruction and sharpness

## 4.1. Universal reconstruction

**Theorem 4.1.** Suppose $3\le n\le M$. The first $M+1$ exact moments of $T$ determine $\rho,A,n,U,V,P$ and the complete law of $T$. With (1.8)-(1.9), set

$$
\rho=-\frac{b_{M+1}}{h_{M+1}},\qquad
p_j=b_j+\rho h_j\quad(1\le j\le M).
\tag{4.1}
$$

Then

$$
\begin{aligned}
n&=\max\{j\le M:p_j\ne0\},&
U&=p_n^{-1},\\
V&=\rho U,& A&=-\log\rho,\\
P(s)&=U\sum_{j=1}^{n}p_js^j.
\end{aligned}
\tag{4.2}
$$

**Proof.** The recurrence (1.9) means $b_j=[s^j]H(s)^{-1}$. Since $\deg P\le M$, the coefficient at order $M+1$ in (1.10) vanishes. Moreover $T>0$ almost surely, so $m_{M+1}>0$ and $h_{M+1}\ne0$. This proves the first formula in (4.1). The lower-order coefficients give the remaining formulas. Finally $p_n=1/U>0$, so the degree cannot cancel. Equation (3.5), or uniqueness of Laplace transforms, recovers the complete law. $\square$

The proof has no repeated-spectrum or symmetric-rate exception. The same count of leading cumulants suffices, because finite vectors of raw moments and cumulants are related by invertible triangular polynomial transformations.

## 4.2. Full-law uniqueness without a dimension bound

**Proposition 4.2.** Within the union of the finite ring classes considered here, the complete law of $T$ determines $\rho$ and $n,U,V,P$ without an a priori upper bound on $n$.

**Proof.** Suppose the same $H$ obeys (1.10) with two different parameters $\rho_1\ne\rho_2$ and two finite polynomials. Subtracting the identities expresses $H$ as a polynomial in $s$. Yet $H(0)=1$ and, since $T>0$ almost surely, dominated convergence gives $H(s)\to0$ as $s\to+\infty$. This is impossible for a polynomial. Thus $\rho_1=\rho_2$. The polynomial $P/U$ then agrees, and its degree and leading coefficient recover $n$ and $U$, followed by $V$ and $P$. $\square$

## 4.3. A positive-rate realization lemma

A parameter count for the polynomial in (1.10) would not establish that moment-indistinguishable alternatives are valid positive-rate Markov models. The next lemma supplies that step.

**Lemma 4.3.** For every $n\ge3$, there is a strictly positive rate vector with $U>V$ where the map

$$
(u,w)\longmapsto(p_1,\ldots,p_n,\rho)
\tag{4.3}
$$

has rank $n+1$.

**Proof.** Choose pairwise distinct positive forward rates $u_i^*$. Fix

$$
w_0=\cdots=w_{n-2}=\varepsilon,
$$

and regard $(u_0,\ldots,u_{n-1},w_{n-1})$ as variable coordinates. Evaluate at $u=u^*$ and $w_{n-1}=\varepsilon$.

The polynomial coefficient functions extend smoothly to $w=0$ while $u$ stays positive. At that boundary point,

$$
P(s)=\prod_i(s+u_i)-U,\qquad
\frac{P(s)}U=\prod_i(1+s/u_i)-1.
\tag{4.4}
$$

Thus $p_j=e_j(1/u_0,\ldots,1/u_{n-1})$. The elementary-symmetric-function Jacobian is a Vandermonde determinant, and composition with $u_i\mapsto1/u_i$ gives

$$
\left|\det\left(\frac{\partial p_j}{\partial u_i}\right)
\right|_{w=0}
=\frac{\prod_{i< j}|u_i-u_j|}{U^{n+1}}>0.
\tag{4.5}
$$

Write the restricted Jacobian at positive $\varepsilon$ as

$$
\begin{pmatrix}
A_\varepsilon&B_\varepsilon\\
C_\varepsilon&D_\varepsilon
\end{pmatrix}.
\tag{4.6}
$$

The $n\times n$ block $A_\varepsilon$ converges to the invertible block in (4.5); its inverse is bounded. The column $B_\varepsilon$ remains bounded, since the $p_j$ are smooth rational functions with denominator $U$ bounded away from zero. At the evaluation point,

$$
\rho=\frac{\varepsilon^n}{U},\qquad
(C_\varepsilon)_i=-\frac{\varepsilon^n}{Uu_i},\qquad
D_\varepsilon=\frac{\varepsilon^{n-1}}U.
\tag{4.7}
$$

Its Schur complement therefore satisfies

$$
D_\varepsilon-C_\varepsilon A_\varepsilon^{-1}B_\varepsilon
=\frac{\varepsilon^{n-1}}U+O(\varepsilon^n),
\tag{4.8}
$$

and is nonzero for small positive $\varepsilon$. The full restricted Jacobian is invertible. At such a point all rates are strictly positive and $U>\varepsilon^n=V$. The boundary calculation is only a limit used to prove a positive interior statement. $\square$

**Lemma 4.4.** For $\rho<1$, the coordinates $(p_1,\ldots,p_n,\rho)$ and $(h_1,\ldots,h_n,\rho)$ are related by an invertible triangular analytic transformation.

**Proof.** The reciprocal recurrence gives

$$
b_j=-h_j+R_j(h_1,\ldots,h_{j-1})
$$

for a polynomial $R_j$. Hence

$$
p_j=(\rho-1)h_j+R_j(h_1,\ldots,h_{j-1}).
\tag{4.9}
$$

Solve successively for $h_j$. The diagonal derivative is $\rho-1\ne0$. The actual moments obey this recursion, so their analytic dependence also follows without differentiating a hitting-time expectation directly. $\square$

## 4.4. Matching impossibility theorem

**Theorem 4.5.** For every fixed $n\ge3$, there exist a positive $n$-stage model and an interval $I\subset(0,1)$ such that each $r\in I$ is realized by a positive $n$-stage model with $\rho=r$ and the same first $n$ moments as the original model. Consequently, $n+1$ leading exact moments are worst-case necessary and sufficient for affinity identification when $n$ is known.

**Proof.** Compose the map in Lemma 4.3 with the coordinate change in Lemma 4.4. The selected $n+1$ rate coordinates map locally invertibly to $(h_1,\ldots,h_n,\rho)$. The inverse function theorem gives a local analytic inverse. Hold $h_1,\ldots,h_n$ fixed and vary $\rho$ in a small interval. The resulting rates remain positive with $U>V$ because those conditions are open. Their raw moments agree exactly through order $n$, whereas $A=-\log\rho$ varies strictly. Sufficiency follows from Theorem 4.1 with $M=n$. $\square$

**Corollary 4.6.** For the class $3\le n\le M$, the sharp worst-case number is $M+1$. Without any upper bound on $n$, no finite universal number of leading moments identifies affinity.

**Proof.** For the first statement apply Theorem 4.5 at $n=M$. For a proposed universal count $K$, choose $n\ge\max\{3,K\}$ and use the same family. $\square$

## 4.5. Current and entropy production

Let $\pi$ be the stationary distribution of the finite quotient. Stationarity makes

$$
J=\pi_i u_i-\pi_{i+1}w_i
\tag{4.10}
$$

independent of $i$. The lifted chain has velocity $nJ$ by the finite-state ergodic theorem. At successive positive record passages, the strong Markov property and Lemma 2.2 give independent copies of $T$; their passage epochs divided by the number of periods converge to $m_1$. Taking the velocity along these epochs shows

$$
J=\frac1{m_1}.
\tag{4.11}
$$

The stationary Markov entropy-production rate, counting each undirected edge once, is

$$
\sigma=\sum_iJ\log\frac{\pi_i u_i}{\pi_{i+1}w_i}
=JA=\frac A{m_1}.
\tag{4.12}
$$

Under local detailed balance this is the physical entropy-production rate in units of Boltzmann's constant. This interpretation does not supply any additional observed data.

# 5. A positive-Bloch correspondence with periodic Jacobi operators

## 5.1. Forward construction

Associate to the rates

$$
a_i=\sqrt{u_iw_i}>0,\qquad b_i=-(u_i+w_{i-1}),
\tag{5.1}
$$

and define the periodic self-adjoint Jacobi operator on $\ell^2(\mathbb Z)$ by

$$
(\mathcal Jf)_i=a_if_{i+1}+a_{i-1}f_{i-1}+b_if_i.
\tag{5.2}
$$

Let $g=\prod_i a_i=\sqrt{UV}$, and let $\mathcal J_z$ denote the finite Bloch matrix with the boundary convention (3.1). When $z=i\theta$, it is Hermitian.

Choose $\phi_0=1$ and

$$
\frac{\phi_{i+1}}{\phi_i}=\sqrt{\frac{u_i}{w_i}}.
\tag{5.3}
$$

Then $\phi_{i+n}=e^{A/2}\phi_i$ and $\mathcal J\phi=0$. The formal gauge identity on the lift is

$$
L=\operatorname{diag}(\phi)^{-1}\mathcal J
\operatorname{diag}(\phi).
\tag{5.4}
$$

The Bloch function is generally unbounded on the lift, so (5.4) is not asserted as a bounded similarity on $\ell^2(\mathbb Z)$. It does yield the finite-dimensional similarity

$$
L_z\sim\mathcal J_{z+A/2}.
\tag{5.5}
$$

Combining this with (3.2) gives

$$
\det(sI-\mathcal J_z)
=P(s)+U+V-g(e^z+e^{-z})
=g\bigl(D(s)-2\cosh z\bigr),
\tag{5.6}
$$

where

$$
\boxed{D(s)=\frac{P(s)+U+V}{g}.}
\tag{5.7}
$$

This $D$ is the trace of the determinant-one period monodromy matrix. Indeed, the transfer recurrence is

$$
\begin{pmatrix}f_{i+1}\\f_i\end{pmatrix}
=
\begin{pmatrix}
(s-b_i)/a_i&-a_{i-1}/a_i\\1&0
\end{pmatrix}
\begin{pmatrix}f_i\\f_{i-1}\end{pmatrix}.
\tag{5.8}
$$

The determinant of the product over a period is one. Its trace is $D$, as follows from the Floquet eigenvalue condition and the leading coefficient in (5.6). Thus $D$ has degree $n$, leading coefficient $1/g>0$, and

$$
D(0)=2\cosh(A/2)>2.
\tag{5.9}
$$

All exponents in this manuscript are **whole-period boundary exponents**. Spreading the same exponent uniformly over the edges would use $A/(2n)$ per edge in (5.5).

**Lemma 5.1.** The spectrum of $\mathcal J$ is strictly negative.

**Proof.** On a unitary Bloch fiber,

$$
\langle f,-\mathcal J_{i\theta}f\rangle
=\sum_{i=0}^{n-1}
\left|\sqrt{u_i}f_i-\sqrt{w_i}f_{i+1}\right|^2,
\tag{5.10}
$$

where $f_n=e^{i\theta}f_0$. If this form vanishes and $f\ne0$, multiplication of the absolute-value ratios around the ring forces $\sqrt{U/V}=1$, contradicting $A>0$. Each $-\mathcal J_{i\theta}$ is therefore positive definite. Its smallest eigenvalue varies continuously with $\theta$ on a compact circle and has a positive minimum. The Floquet direct-integral decomposition proves the assertion. $\square$

The same decomposition identifies

$$
E=\{x\in\mathbb R:|D(x)|\le2\}=\operatorname{spec}(\mathcal J).
\tag{5.11}
$$

For $c=2\cos\theta\in(-2,2)$, the roots of $D(s)=c$ are the eigenvalues of the Hermitian matrix $\mathcal J_{i\theta}$. They are simple: the two monodromy multipliers are distinct when $\theta\notin\pi\mathbb Z$, so a Bloch eigenspace has dimension one. In particular, all $n$ zeros of $D$ are distinct and negative. It follows that $D$ is strictly increasing on $[0,\infty)$.

## 5.2. Inverse construction

**Theorem 5.2.** The map (5.1) is a real analytic bijection from positive rate arrays with $U>V$ onto positive-off-diagonal real $n$-periodic Jacobi operators with strictly negative spectrum.

**Proof.** Let such a Jacobi operator be given, with discriminant $D$. Since zero lies above all spectral bands, $D(0)>2$. Put

$$
\kappa=\operatorname{arcosh}(D(0)/2)>0.
\tag{5.12}
$$

The real Bloch matrix $\mathcal J_\kappa$ is irreducible Metzler. The characteristic identity gives $\det(-\mathcal J_\kappa)=0$. Its Perron spectral-bound eigenvalue $\lambda$ is real, simple, has a strictly positive eigenvector, and satisfies $\lambda\ge0$ because zero is an eigenvalue. The eigenvalue identity gives

$$
D(\lambda)=2\cosh\kappa=D(0).
$$

All zeros of $D$ are negative, so $D$ is strictly increasing on $[0,\infty)$. Hence $\lambda=0$. Perron-Frobenius provides a unique positive eigenvector up to scale. Lift it to the unique positive Bloch solution satisfying

$$
\mathcal J\phi=0,\qquad \phi_{i+n}=e^\kappa\phi_i.
\tag{5.13}
$$

Define

$$
u_i=a_i\frac{\phi_{i+1}}{\phi_i},\qquad
w_i=a_i\frac{\phi_i}{\phi_{i+1}},
\tag{5.14}
$$

These rates are positive and periodic. Their geometric means reproduce $a_i$, while (5.13) gives $b_i=-(u_i+w_{i-1})$. Also

$$
U=ge^\kappa,\qquad V=ge^{-\kappa},\qquad A=2\kappa>0.
\tag{5.15}
$$

Starting with rates, the positive Bloch solution (5.3) has precisely this multiplier, so uniqueness returns the original array. This proves bijectivity.

The forward map is analytic. For the inverse, $\kappa$ depends analytically on $D(0)>2$, and the simple positive eigenvector of $\mathcal J_\kappa$ depends locally analytically on the entries after normalization. A positive normalization such as $\sum_{i=0}^{n-1}\phi_i=1$ makes these local expressions agree. Therefore the inverse is analytic. $\square$

The opposite Bloch branch produces negative affinity. Fixing $U>V$ selects the branch in (5.13), so the theorem contains no unmentioned orientation quotient.

## 5.3. The discriminant is exactly the observed law

**Corollary 5.3.** Two models in this manuscript have the same complete law of $T$ if and only if they have the same discriminant $D$. In particular, if their stage counts are initially unknown, equality of laws forces their counts to agree.

**Proof.** The characteristic identity becomes

$$
H(s)^{-1}+\rho H(s)=\sqrt\rho D(s).
\tag{5.16}
$$

Because $D(s)>2$ for $s\ge0$, its probability branch is

$$
H(s)=\exp\!\left[
\operatorname{arcosh}\frac{D(0)}2-
\operatorname{arcosh}\frac{D(s)}2\right].
\tag{5.17}
$$

Thus $D$ determines $H$. Conversely Proposition 4.2 recovers $\rho$ and $P/U$ from $H$, and (5.7) recovers $D$. $\square$

Explicitly, writing $d_n$ for the leading coefficient of $D$,

$$
\begin{aligned}
g&=d_n^{-1},&
\kappa&=\operatorname{arcosh}(D(0)/2),\\
U&=ge^\kappa,& V&=ge^{-\kappa},\\
P(s)&=g\bigl(D(s)-D(0)\bigr).
\end{aligned}
\tag{5.18}
$$

# 6. Necessary and sufficient realizability of finite moment data

## 6.1. The classical inverse-spectral input

Call a real polynomial $D$ of degree $n$ **Jacobi admissible** when its leading coefficient is positive and it has $n-1$ distinct critical points

$$
c_1>c_2>\cdots>c_{n-1}
$$

satisfying

$$
(-1)^jD(c_j)\ge2,\qquad j=1,\ldots,n-1.
\tag{6.1}
$$

The sign alternation is part of the condition. An absolute-value bound on unspecified critical values alone is not the statement used here.

**Classical theorem C1 (periodic Jacobi discriminants).** A real degree-$n$ polynomial is the monodromy-trace discriminant of a positive-off-diagonal real $n$-periodic Jacobi operator if and only if it is Jacobi admissible.

This is an inherited theorem, not a result claimed as new here. Ferguson [F80, Theorem 4.2] gives the equivalent half-discriminant convention with thresholds $\pm1$. The accessible account of Eremenko and Yuditskii [EY12, Section 1, Example 2] states the inverse existence result in terms of all roots of the two equations $D=\pm2$ being real. Eichinger [E16, Section 1] also states sufficiency and describes a construction. Under the critical-point conditions above, monotonicity on successive critical intervals shows that both level equations have only real roots, with multiplicities at closed gaps included. Thus the normalizations and hypotheses agree.

The direct necessity can also be seen from the Bloch matrices in Section 5: $D-c$ has $n$ real simple zeros for every $c\in(-2,2)$. Rolle's theorem gives $n-1$ distinct critical points, and the persistence of all real roots as $c$ varies through $(-2,2)$ forces the alternating critical-value inequalities.

## 6.2. The exact finite-data criterion

**Theorem 6.2.** Let $M\ge3$, and let $m_1,\ldots,m_{M+1}$ be real numbers. Form $h_j,b_j$ by (1.8)-(1.9), and assume $h_{M+1}\ne0$. Put

$$
\rho=-\frac{b_{M+1}}{h_{M+1}},\qquad
q(s)=\sum_{j=1}^{M}(b_j+\rho h_j)s^j.
\tag{6.2}
$$

There is a model with positive rates, positive affinity, and $3\le n\le M$ whose first $M+1$ raw moments equal the supplied numbers if and only if:

1. $0<\rho<1$;
2. $q$ has degree $n\in\{3,\ldots,M\}$ and positive leading coefficient;
3. the polynomial

   $$
   D(s)=\frac{1+\rho+q(s)}{\sqrt\rho}
   \tag{6.3}
   $$

   is Jacobi admissible and its band set satisfies

   $$
   \{x\in\mathbb R:|D(x)|\le2\}\subset(-\infty,0).
   \tag{6.4}
   $$

**Proof.** Necessity follows from Theorem 4.1 and Section 5.

For sufficiency, classical theorem C1 gives a positive-off-diagonal periodic Jacobi operator with discriminant $D$. Condition (6.4) and Floquet theory make its spectrum strictly negative. Theorem 5.2 constructs positive-affinity rates. Their ratio $V/U$ equals the supplied $\rho$: by (6.3),

$$
D(0)=\frac{1+\rho}{\sqrt\rho},
$$

and the root in $(0,1)$ of this relation is unique.

Let $\widetilde H$ be the resulting passage transform. It satisfies

$$
\widetilde H^{-1}+\rho\widetilde H=1+\rho+q(s).
\tag{6.5}
$$

The truncated input series $1+\sum_{j=1}^{M+1}h_js^j$ satisfies the same identity through order $M+1$: orders $1$ through $M$ hold by definition of $q$, and order $M+1$ holds by definition of $\rho$. By (4.9), the coefficient recursion has diagonal $\rho-1\ne0$. Its solution is unique through each finite order. Therefore $\widetilde H$ agrees with the supplied $h_j$ through order $M+1$, proving moment agreement. $\square$

The theorem is a statement about exact finite real data. It does not assert numerical robustness of zero-degree tests or critical-point inequalities near degeneracy, and it does not certify an assumed ring model against arbitrary larger model classes.

**Example 6.3 (a valid timing distribution that fails the ring test).** Let $T$ have a gamma distribution with shape $5/2$ and rate $1$. Its transform is $H(s)=(1+s)^{-5/2}$, and its first four moments are

$$
(m_1,m_2,m_3,m_4)
=\left(\frac52,\frac{35}4,\frac{315}8,\frac{3465}{16}\right).
\tag{6.6}
$$

For $M=3$, the reciprocal series $(1+s)^{5/2}$ has coefficients

$$
(b_1,b_2,b_3,b_4)
=\left(\frac52,\frac{15}8,\frac5{16},-\frac5{128}\right).
$$

Since $h_4=1155/128$, the reconstruction gives

$$
\rho=\frac1{231},\qquad
q(s)=\frac{25s(21s^2+140s+184)}{1848}.
\tag{6.7}
$$

The inferred ratio lies in $(0,1)$ and every nonconstant coefficient of $q$ is positive. Nevertheless, with $K(s)=1+\rho+q(s)$, the cubic polynomial discriminant is

$$
\operatorname{Disc}_s K=-\frac{2595625}{4482324}<0.
\tag{6.8}
$$

Thus $K$ has one real root and a nonreal conjugate pair. The proposed Floquet discriminant $D=K/\sqrt\rho$ has the same roots, whereas a Jacobi-admissible discriminant has all its roots real. Theorem 6.2 therefore rejects these four moments as incompatible with a positive-affinity three-stage ring. The data come from a fully valid positive timing distribution; the failure is a specific restriction imposed by the ring dynamics, detected beyond positivity of the reconstructed coefficients.

# 7. All compatible rates and the spectral-gap geometry

## 7.1. Classical isospectral tori

For a Jacobi-admissible $D$, let $g_{\mathrm{gap}}$ be the number of indices $j$ for which (6.1) is strict. These are the open finite gaps; equality corresponds to two bands touching at a closed gap.

**Classical theorem C2 (periodic Jacobi isospectral torus).** The set of labeled positive-off-diagonal real $n$-periodic Jacobi coefficient arrays with a prescribed admissible discriminant $D$ is homeomorphic to

$$
(S^1)^{g_{\mathrm{gap}}}.
\tag{7.1}
$$

In particular $0\le g_{\mathrm{gap}}\le n-1$.

This is standard inverse spectral theory. Damanik, Killip, and Simon [DKS10, Sections 2.12-2.14, printed pp. 1946-1947] describe the correspondence with minimal Herglotz functions and one Dirichlet point on each gap circle, and state the resulting torus. Eichinger [E16] gives a character parametrization and the periodicity mechanism. We use the theorem with labels retained.

## 7.2. Passage-law fibers

**Theorem 7.2.** Fix a realizable passage law in the model class of this manuscript, with recovered discriminant $D$. Its full family of compatible positive-affinity rate arrays is homeomorphic to $(S^1)^{g_{\mathrm{gap}}}$. This is also the compatible family for its first $M+1$ exact moments whenever $n\le M$ is supplied.

**Proof.** By Theorem 5.2, rates and negative-spectrum Jacobi arrays are related by an analytic bijection with analytic inverse. By Corollary 5.3, equality of passage laws is exactly equality of discriminants. Every point of the isospectral torus for this $D$ has the same negative band set, so the whole torus lies in the domain of the inverse Doob construction. Apply classical theorem C2. The finite-moment statement follows because Theorem 4.1 recovers the complete law. $\square$

When every finite gap is open the dimension is $n-1$. This classification concerns the entire compatible family, not solely the trajectory of a chosen deformation. A one-parameter flow need not cover the torus.

**Corollary 7.3.** The following are equivalent for a realizable law:

1. the compatible labeled rate array is unique;
2. every finite Jacobi gap is closed;
3. the associated Jacobi coefficients are constant in $i$;
4. all forward rates are equal and all reverse rates are equal.

**Proof.** By Theorem 7.2 the fiber is a point exactly when $g_{\mathrm{gap}}=0$. A cyclic shift of the Jacobi coefficients preserves $D$. Therefore a singleton Jacobi fiber is fixed by a one-site shift, and its coefficients are constant. Conversely a constant Jacobi operator has the single band $[b-2a,b+2a]$ and no open finite gap. For constant coefficients the unique positive Bloch solution has a constant adjacent ratio, and (5.14) gives constant forward and reverse rates. Uniform rates plainly give constant Jacobi coefficients. $\square$

No cyclic-shift or reversal quotient has been taken. Applications that identify phase labels should apply their additional quotient explicitly.

# 8. Explicit globally positive deformations and a direct uniqueness proof

The flow below is the classical periodic Volterra or Kac-van Moerbeke flow in alternating rate coordinates, with a rescaling and reversal of flow time. The associated Jacobi coefficients obey the periodic Toda equations; these established integrable systems are discussed, for example, in [T00]. The flow itself is not claimed as new.

Here the dot denotes differentiation with respect to an auxiliary parameter indexing different rate models.

**Theorem 8.1.** For every positive initial rate array, the ODE

$$
\dot u_i=2u_i(w_{i-1}-w_i),\qquad
\dot w_i=2w_i(u_i-u_{i+1})
\tag{8.1}
$$

has a positive solution for all real flow times. It preserves $U,V,P$ and hence the complete passage law. Its vector field is zero exactly at separately uniform forward and reverse arrays.

**Proof.** The multiplicative form preserves positivity on a local solution. Direct summation gives

$$
\frac d{dt}\log U=0,\qquad
\frac d{dt}\log V=0,\qquad
\frac d{dt}\sum_i(u_i+w_i)=0.
\tag{8.2}
$$

Write $S=\sum_i(u_i(0)+w_i(0))$. As long as the positive solution exists,

$$
0< u_i,w_i\le S,\qquad
u_i\ge\frac{U}{S^{n-1}},\qquad
w_i\ge\frac{V}{S^{n-1}},
\tag{8.3}
$$

The lower bounds follow by isolating one factor in each preserved product. Thus the solution remains in a compact subset of the positive orthant. The ordinary differential-equation extension theorem gives existence for all positive and negative flow times.

Differentiate (5.1). A direct calculation gives

$$
\dot a_i=a_i(b_{i+1}-b_i),\qquad
\dot b_i=2(a_i^2-a_{i-1}^2).
\tag{8.4}
$$

Define $\mathcal B$ on the lift by

$$
(\mathcal Bf)_i=a_if_{i+1}-a_{i-1}f_{i-1},
\tag{8.5}
$$

and impose the same fixed Bloch boundary convention on $\mathcal B_z$. The next-nearest-neighbor terms in the commutator cancel. Its diagonal and nearest-neighbor entries are exactly (8.4), giving the Lax equation

$$
\dot{\mathcal J}_z=[\mathcal B_z,\mathcal J_z]
\tag{8.6}
$$

for every fixed complex $z$. Solve $\dot Q_z=\mathcal B_zQ_z$ with $Q_z(0)=I$. Differentiation shows that $Q_z^{-1}\mathcal J_zQ_z$ is constant. Hence the characteristic polynomial of each Bloch matrix is preserved. Since $\prod_i a_i=\sqrt{UV}$ is also constant, (5.6) preserves $D$ and therefore $P=gD-U-V$. Proposition 3.1 then preserves $H$.

Finally, strict positivity makes the vector field vanish only if $w_{i-1}=w_i$ and $u_i=u_{i+1}$ for every $i$. These are precisely the stated uniform arrays. $\square$

**Example 8.2.** Take

$$
n=3,\qquad (u_0,u_1,u_2)=(2,3,5),\qquad
(w_0,w_1,w_2)=(1,1,1).
$$

Then

$$
U=30,\quad V=1,\quad
P(s)=s^3+13s^2+44s,
\tag{8.7}
$$

and the initial rate derivative is

$$
\dot u=(0,0,0),\qquad \dot w=(-2,-4,6).
\tag{8.8}
$$

The curve is nonconstant, has positive rates globally, and preserves every passage moment and the affinity $\log30$. Its mean passage time is $44/29$. The stationary distribution and current at the initial model are

$$
\pi=\frac1{44}(21,13,10),\qquad J=\frac{29}{44}.
\tag{8.9}
$$

Let $\lambda_i=u_i+w_{i-1}$ be the phase escape rates. Along the same-law curve,

$$
\dot\lambda=(6,-2,-4),\qquad
\dot\pi=\left(-\frac4{11},-\frac3{22},\frac12\right)
\quad\text{at the initial point.}
\tag{8.10}
$$

These occupation derivatives follow by differentiating stationarity. Direct substitution gives $\sum_i\dot\pi_i=0$ and

$$
\dot\pi L=-\pi\dot L
=\left(\frac{38}{11},\frac7{22},-\frac{83}{22}\right),
\tag{8.11}
$$

which determines $\dot\pi$ uniquely because the quotient chain is irreducible. Thus the complete timing law, affinity, net current, and entropy production remain fixed while the phase occupancies and escape rates change. A nonconstant local continuum cannot be accounted for by a finite collection of phase relabelings, and fixed total escape-rate sum excludes a common change of time scale.

**Theorem 8.3.** Without using classical theorem C2, a passage law determines every individual labeled rate exactly if and only if its compatible model has uniform forward rates and uniform reverse rates.

**Proof.** Every nonuniform array lies on a nonconstant same-law curve by Theorem 8.1, so it is not identifiable.

For the converse, suppose $u_i=u$ and $w_i=w$, with $u>w>0$. A compatible array $(\widehat u,\widehat w)$ must have the same $n,U=u^n,V=w^n$ and $P$. The coefficient of $s^{n-1}$ in $P$ is the total escape-rate sum, so

$$
\sum_i(\widehat u_i+\widehat w_i)=n(u+w).
\tag{8.12}
$$

By two applications of the arithmetic-geometric mean inequality,

$$
\sum_i\widehat u_i\ge nu,\qquad
\sum_i\widehat w_i\ge nw.
\tag{8.13}
$$

Equality of the total forces equality in both. Therefore $\widehat u_i=u$ and $\widehat w_i=w$ for every $i$. $\square$

The flow changes the Jacobi root operator through every nonuniform point: (8.4) vanishes only for constant $a,b$, which by Theorem 5.2 means uniform rates. It cannot merely rescale that operator, because the finite periodic fiber has fixed trace $\operatorname{tr}\mathcal J_0=-S\ne0$. Thus the nontrivial same-law curves also change the symmetric root data; Section 9 compares this fact with root-based dynamical equivalence.

# Part II. Exact observation design and bounded invariant estimation

## K. Known-affinity feasibility and closed-gap adversaries

Let $T$ be the first passage time to one full positive net period of a nearest-neighbor periodic continuous-time chain with positive rates, length $n\ge3$, and known affinity $\mathcal A>0$. Write $H(u)=\mathbb E e^{-uT}$, $\rho=e^{-\mathcal A}$, and use the timing polynomial
\[
 D(u)=\rho^{-1/2}\{H(u)^{-1}+\rho H(u)\},\qquad D(0)=(1+\rho)/\sqrt\rho .
\]
For a ring this is the degree-$n$ Floquet discriminant of the symmetric periodic Jacobi operator obtained by conjugating the tilted recurrence. Its critical points lie below zero, are distinct, and its upper and lower extrema alternate above $2$ and below $-2$, with equality at closed gaps. The finite membership criterion here uses the usual discriminant condition for this rate-normalized polynomial with all bands below zero. The lower bound below requires only necessity of that condition.

## What counts as one datum

At any positive node $u_j$ one may observe an initial derivative jet $H(u_j),H'(u_j),\ldots,H^{(m_j-1)}(u_j)$. At zero we count the positive-order derivatives $H'(0),\ldots,H^{(m_0)}(0)$, because $H(0)=1$ is known. Put $k=m_0+\sum_{j\ge1}m_j$. One raw moment is one datum in the zero jet. All nodes other than zero are distinct.

**Theorem K1 (known-affinity design threshold).** At most $n$ stages and known affinity, any $n$ such exact data fix the only possible degree-at-most-$n$ candidate timing polynomial, hence suffice to test if some ring matches those data. Given a ring with a closed gap, any specified $k< n$ such data admit a positive timing law, realized by a finite mixture of Erlang chains, that agrees exactly with all $k$ data but is excluded as a ring of at most $n$ stages. One may certify this exclusion using any extension of the design to $n$ data. The extended data may lie arbitrarily close to those of the starting ring, while the candidate has degree $n$ and retains positive nonconstant coefficients.

This concerns the polynomial feasibility of the observations. A finite group of compatible observations need not show that an unrestricted timing law agrees with the fitted law away from those observations.

## Reconstruction and the adverse polynomial

At $H(u)>0$, the derivatives through any order of $D$ at that node are determined by the derivatives of $H$ to that order. Thus $n$ observations and the known $D(0)$ supply $n+1$ constraints of univariate Hermite interpolation on the degree-at-most-$n$ polynomial. To see uniqueness directly, a difference polynomial vanishes to order $m_0+1$ at zero and to order at least $m_j$ at each $u_j>0$, hence has more roots with multiplicity than its degree. Existence of a ring then reduces to its standard spectral feasibility test with the candidate polynomial. The degree is the stage count for an admissible ring in this observation model.

Now fix any reference ring with a closed gap at $x_c<0$, so that $\xi D(x_c)=2$ for $\xi\in\{+1,-1\}$ and $D'(x_c)=0$, $D''(x_c)\ne0$. Put
\[
 L(u)=u^{n-\sum_{j\ge1}m_j}\prod_{j\ge1}(u-u_j)^{m_j},\qquad D_\epsilon=D+\epsilon L .
\]
This has degree $n$ and the required vanishing multiplicities, since $k< n$. It is nonzero at $x_c$. At the nearby critical point of $D_\epsilon$ the signed value is
\[
 2+\epsilon \xi L(x_c)+O(\epsilon^2).
\]
Choose the sign that lowers it. For sufficiently small nonzero $\epsilon$ the candidate fails the necessary gap condition. Leading degree, positive nonconstant coefficients, and the critical point type persist under a small perturbation. The positivity of the original coefficients follows from the quotient characteristic polynomial: besides the zero root its roots have strictly negative real part, and real factors and conjugate quadratic factors after that root have positive coefficients.

At each node, solve locally $\rho^{-1/2}(H_\epsilon^{-1}+\rho H_\epsilon)=D_\epsilon$ through $H$ using the analytic implicit function theorem. The derivative in $H$ is nonzero because $H(u)\le1$ and $\rho<1$. Equality of the required derivatives of $D$ implies equality of the corresponding derivatives of $H$ for the original design. The same local branches generate derivative data for the extension to $n$ observations. These extended values converge to those of $H$ as $\epsilon\to0$ and interpolate uniquely to $D_\epsilon$.

## Realizing the perturbed data as a positive timing law

The derivative data, up to fixed signs, are expectations of the functions $t^\ell e^{-u_jt}$ for the corresponding orders, with the positive powers $t^\ell$ at zero. Together with the constant function their restrictions to $t>0$ are linearly independent. Indeed a vanishing linear combination is a sum of polynomials times exponentials with distinct decay parameters. Multiply by the exponential of the least decay, send $t$ to infinity, and its polynomial must vanish. Repeat over the remaining rates.

The reference timing law has moments of all needed orders and positive mass on every open subinterval of $(0,\infty)$. The latter follows from the positive probability of taking the $n$ consecutive forward jumps, whose waiting-time convolution has positive density on $(0,\infty)$. Consequently the vector of reference expectations lies in the interior of the convex hull of the evaluation curve of these data functions. For a proof, it is in the closed convex hull by integration. If on its boundary, a nonconstant supporting affine form would vanish in expectation while being nonnegative on the curve. Full support forces it to vanish on the whole curve, contradicting linear independence. In finite dimensions the interior of a convex hull equals the interior of its closure.

Choose finitely many points $t_\ell>0$ whose evaluation vectors have a convex hull containing an open ball about the reference vector. Replace the point at $t_\ell$ by an Erlang distribution of shape $M$ and rate $M/t_\ell$. Its data vector converges to the point evaluation as $M\to\infty$: convergence in probability handles the bounded functions at positive nodes, and the explicit Erlang moments handle the polynomial functions at zero. The ball can be shrunk by a fixed factor and remains contained in the perturbed finite convex hull for all large $M$, by continuity of its support function uniformly in unit directions. Thus all sufficiently small perturbed extended data vectors are realized exactly by finitely many nonnegative Erlang mixture weights. Such a mixture is a finite-state positive absorption-time model. By uniqueness of interpolation it cannot agree with a ring on the full extended data. This proves the lower bound for any chosen subcritical design, including arbitrary positive frequencies and derivative allocations.

## Comparison and remaining question

Consecutive moments had previously been used to distinguish feasible from infeasible candidate polynomials near closed gaps. The same obstruction applies at every mixed moment and Laplace design with fewer than $n$ scalar jet data when the affinity is known. More general nonlinear measurements and noisy membership testing require a different analysis. Unknown-affinity initial-jet reconstruction is addressed in L1–L2 below. The decision at a closed gap is not uniformly stable under arbitrarily small errors, as the positive timing laws above approach the reference data from the exterior.

## L1. Exact information threshold for arbitrary initial jets

Let a design consist of the first m0 positive derivatives at zero, and the
initial jets H(xj),...,H^(mj−1)(xj) at distinct positive nodes xj. Its scalar
cost is k=m0+sum(mj); the known value H(0)=1 is not charged. A raw moment is
equivalent to a derivative at zero. Assume positive affinity in this section,
so every derivative used exists.

**Theorem L1 (unknown-affinity reconstruction).** For 3≤n≤M, any such design
of cost M+1 determines rho, n, U, V, P, and the complete passage law. It also
gives an exact finite-data membership criterion in the original ring class.
Let Λ be the divided-difference functional of order M+1 on the node multiset
containing zero m0+1 times and xj mj times. Then

$$\rho=-\frac{\Lambda(H^{-1})}{\Lambda(H)}. \tag{L1}$$

The denominator never vanishes for a positive passage-time distribution.
Once rho is known, the unique degree-at-most-M interpolant B to the given
jets of H^(-1)+rho H, together with B(0)=1+rho, is recovered; its difference
q=B−1−rho equals P/U. The Theorem 6.2 applied to
D=B/sqrt(rho) is necessary and sufficient for ring membership. Supplied data
must in addition have H-values in (0,1] and must satisfy the chosen
probability branch at the nodes; for data actually obtained from a positive
timing law these restrictions hold automatically.

**Proof.** The identity H^(-1)+rho H=1+rho+P/U is polynomial of degree at
most M. Applying Λ gives (L1). For every t>0, the Hermite–Genocchi identity
for the exponential yields

$$(-1)^{M+1}\Lambda(e^{-t\,\cdot})
=t^{M+1}\int_{\Delta_{M+1}}
 e^{-t\sum_{i=0}^{M+1}\lambda_i x_i}\,d\lambda>0,\tag{L2}$$

where simplex measure has total mass 1/(M+1)!. Integrating against the
passage law proves the nonvanishing assertion. This identity can equally
be derived by successively applying the fundamental theorem of calculus
to the defining divided-difference recurrence; repeated nodes follow by
continuity. All required moments are finite, so the passage-law integration
is justified. Reciprocal-function jets are determined by the input jets
because H is positive. Vanishing of the highest divided difference says
precisely that the M+2 Hermite constraints admit a polynomial of degree at
most M, and the standard zero-count argument proves uniqueness. The
degree and leading coefficient of q recover n and U; V=rho U follows.

For membership, first compute the candidate rho and B, and require
0< rho<1, degree(q) in {3,...,M}, positive leading coefficient, and the
Jacobi-admissibility and negative-band conditions in Theorem 6.2.
That theorem's inverse Doob construction gives a positive ring. At every
node, the function y↦y^(-1)+rho y has strictly negative derivative on
0< y≤1. The candidate ring therefore takes the same probability-branch
value as the supplied data. Differentiating this nondegenerate implicit
identity successively proves equality of every supplied jet. At zero the
derivative is rho−1≠0. Conversely any ring must satisfy all these tests.
This proves necessity and sufficiency, including derivative data. □

**Theorem L2 (sharpness, including deterministic adaptation).** Fix n≥3.
For every initial-jet design of scalar cost k≤n, there are strictly positive
n-stage rings with different affinities and identical design data. Thus
M+1 is worst-case sharp for an unknown affinity under n≤M. The lower
bound also applies to deterministic adaptive protocols that request at
most n scalar initial-jet observations, with nodes and derivative orders
chosen from their preceding exact observations.

**Proof.** Original Lemma 4.3 provides a positive interior rate vector at
which selected n+1 rate coordinates map locally invertibly to
(p1,...,pn,rho). Work in this realizable open coordinate neighborhood.
For fixed rho, the differential taking polynomial perturbations
δq(s)=sum(j=1..n) δpj s^j to the prescribed H-jets is the polynomial
Hermite evaluation map followed by invertible lower-triangular blocks.
The latter fact follows from differentiating
H^(-1)+rho H=1+rho+q and from rho−H^(-2)≠0 at every node.
The polynomial evaluation map has rank k: extend its k conditions to n
initial-jet conditions, include the inherent root at zero, and use the
fact that a degree-n polynomial cannot have n+1 zeros with multiplicity
unless it vanishes identically. The implicit function theorem therefore
allows rho to vary in an interval while k selected polynomial coordinates
adjust to hold all k data fixed; the remaining coordinates are fixed.
The local positive-rate inverse realizes every resulting coordinate vector.

For an adaptive protocol run it on the full-rank reference vector and
freeze the finite design on that transcript. The just-constructed
alternative has the same observations at this design. Induction on the
query number shows that the deterministic protocol chooses the same
queries, observes the same answers, and stops with the same transcript.
Its output cannot correctly identify both different affinities. No claim
is made here about randomized protocols or arbitrary nonlinear functionals
that could themselves encode affinity. □

The lower bound concerns identification *within* positive ring models.
It differs from the known-affinity obstruction in Theorem K1, which
constructs non-ring positive timing laws agreeing at a subcritical design.
Neither finite-data theorem identifies an unrestricted timing law away
from the observations.

## L3. Uniformly bounded observations, including approach to equilibrium

Fix M≥3 and 0< r≤R. Let K be the finite union over 3≤n≤M of rate arrays
in [r,R]^(2n) with U≥V. Equality is included only as the equilibrium
boundary of the statistical theory; Part I's positive-affinity results
remain unchanged. At equilibrium, the periodic lifted chain is recurrent,
and its positive full-period passage is finite almost surely, although
its mean is infinite. This follows directly by the usual one-dimensional
scale-function hitting calculation: the edge increment products over
periods equal one, so the probability of hitting +n before −kn tends to
one as k→∞. Holding times are finite and the bounded rates prevent
explosion. The transform formula extends continuously to rho=1 for s>0,
and H(0)=1.

Choose distinct fixed nodes 0=x0< x1<...< x_(M+1). Set

$$w_i=\prod_{j\ne i}(x_i-x_j)^{-1},\qquad
 W=\sum_{i=1}^{M+1}|w_i|.\tag{L3}$$

Define

$$h_* = \left(\frac r{x_{M+1}+2R}\right)^M,\quad
 \rho_*=(r/R)^M,\quad p_* = \left(\frac{r e^{-2}}{2R}\right)^M,$$
$$\beta=p_*\frac{(3/(2R))^{M+1}}{(M+1)!}
 \exp[-Mx_{M+1}/R]>0.\tag{L4}$$

**Lemma L3.** Uniformly on K, H(xi)≥h_* and
|sum(i=0..M+1) wi H(xi)|≥beta. The formula (L1), with simple nodes,
also recovers rho=1 at equilibrium.

**Proof.** Retain only the trajectory of n consecutive forward jumps.
Its transform is the product of ui/(s+ui+w_(i−1)), which is at least
(r/(s+2R))^n≥h_*. On the same trajectory require every holding time to
belong to [1/(2R),1/R]. Each forward jump with this holding-time constraint
has probability at least (r/(2R))e^(−2); their product is at least p_*.
The total passage time is then between 3/(2R) and M/R. Apply (L2) for
each such t and retain only this event to get beta. For simple nodes the
divided difference is a finite linear combination of bounded transform
values, so integration is justified even when equilibrium moments are
infinite. The polynomial identity extends to rho=1. □

The constants are deliberately conservative finite guarantees, not optimal
experimental designs or claims of numerically favorable conditioning at
large M.

**Theorem L4 (finite-sample inversion).** Given N independent completed
passage times, let Hhat(xi)=N^(-1)sum(l=1..N)exp(−xi Tl), and Hhat(0)=1.
For any epsilon satisfying epsilon≤h_*/2 and W epsilon≤beta/2, with
probability at least 1−2(M+1)exp(−2N epsilon²), the raw ratio estimator

$$\widehat\rho_{\rm raw}=-
 \frac{\sum_i w_i/\widehat H(x_i)}
 {\sum_i w_i\widehat H(x_i)}\tag{L5}$$

is defined and obeys

$$|\widehat\rho-\rho|\le L_\rho\epsilon,
\quad |\widehat A-A|\le L_\rho\epsilon/\rho_*,
\quad L_\rho=\frac{2W(2/h_*^2+1)}\beta,\tag{L6}$$

where rhohat is clipped to [rho_*,1] and Ahat=−log rhohat.

**Proof.** Hoeffding's inequality and a union bound give simultaneous
absolute transform errors at most epsilon with the asserted probability.
On this event the denominator changes by at most W epsilon, while the
numerator changes by at most 2W epsilon/h_*². The true numerator equals
−rho times the true denominator. Hence the ratio error is bounded by
2W(2/h_*²+rho)epsilon/beta, which is at most (L6). Projection to an
interval containing rho cannot increase error. The logarithm has
Lipschitz constant 1/rho_* on this interval. □

For a globally defined estimator, first clip empirical transform values
below h_*/2, use a fixed rho in [rho_*,1] if the absolute denominator is
less than beta/2, and otherwise apply the ratio and interval projection.
This convention agrees with the displayed estimator on the good event.
The probability bound and bounded output imply mean squared error O(1/N),
uniformly over K, by integrating the sub-Gaussian error bound up to its
fixed validity radius and using its exponentially small tail outside that
radius. The constants depend only on the specified compact class and
design. This uniform result does not require a positive lower bound on A.
It is not claimed to be the sharp local rate near A=0; the later critical
experiment uses the total passage time to improve it.

## L5. A nuisance-scale estimator for the critical experiment

Let C=D'(0)=P'(0)/sqrt(UV). The directed matrix-tree identity gives
P'(0) as a sum of n² positive products of n−1 rates: each of n choices
of deleted cycle edge gives one tree, and each of n choices of root
gives its unique orientation. Thus valid fixed bounds are

$$C_- =\min_{3\le n\le M}\frac{n^2 r^{n-1}}{R^n}>0,
\qquad C_+=\max_{3\le n\le M}\frac{n^2 R^{n-1}}{r^n}<\infty.\tag{L7}$$

Let ell_i be the Lagrange basis for x0,...,xM. Using the preceding
globally defined rhohat and clipped transform values, put

$$\widehat B(0)=1+\widehat\rho,\qquad
\widehat B(x_i)=\widehat H(x_i)^{-1}
 +\widehat\rho\widehat H(x_i),\quad 1\le i\le M,$$
$$\widetilde C=\widehat\rho^{-1/2}
 \sum_{i=0}^{M}\ell_i'(0)\widehat B(x_i),\qquad
\widehat C=\operatorname{clip}_{[C_-,C_+]}\widetilde C.\tag{L8}$$

**Corollary L5.** For every fixed real p≥1 there is a finite constant
K_(L,p), depending only on p,M,r,R and the fixed nodes, such that

$$\sup_{\theta\in K}\mathbb E_\theta
 |\widehat C-C|^p\le K_{L,p}N^{-p/2}.\tag{L9}$$

In particular the second and fourth moments are O(N^(-1)) and O(N^(-2)).

**Proof.** On the good event of L4, reciprocal-transform errors and rho
errors are O(epsilon) with uniform constants. Every B-value error is
therefore O(epsilon). Differentiated interpolation is a fixed linear
functional with finite norm sum|ell_i'(0)|. Finally rho↦rho^(−1/2) is
Lipschitz on [rho_*,1], and the true B-value vector is uniformly bounded.
Consequently |Ctilde−C|≤K epsilon for a fixed finite K. Clipping does not
increase this error. For a nonnegative bounded error X use
E X^p=integral(0..infinity) p t^(p−1) P(X>t) dt. On a fixed initial
interval the L4 bound is at most 2(M+1)exp(−cNt²); beyond that interval
the fixed clipping bound times an exponentially small probability applies.
The change of variable t=v/sqrt(N) gives (L9); enlarge the constant for
the finitely many small N if needed. All inputs are bounded functions of the same completed
passages. No sample splitting or independence from their total time is
asserted or needed for a subsequent Slutsky argument. □

This provides a bounded-observation estimate of the spectral scale.
It supplies unknown-affinity exact design sharpness and an equilibrium-
uniform estimate of the scale in the singular statistical experiment;
the underlying Hermite interpolation, Hoeffding bound and matrix-tree
identity are standard tools and are not claimed as inventions.

# Part III. Affinity estimation through stalling

## S0. Model, constants, and observation budget

Fix `M >= 3`, `0 < r < R`, and `0 < A0 <= 1`. A model has `3 <= n <= M`,
all forward and backward rates in `[r,R]`, and affinity `0 < A <= A0`.
Write

\[
x=A/2,\quad D(0)=2\cosh x,\quad C=D'(0),\quad E=D''(0),
\quad k(s)=\operatorname{arcosh}(D(s)/2)-x.
\tag{S0.1}
\]

For its positive whole-period first-passage time,

\[
H(s)=\mathbb E e^{-sT}=e^{-k(s)}.
\tag{S0.2}
\]

The previous transform formula proves (S0.2). All nonconstant coefficients
of `D` are positive. Indeed `P(s)=det(sI-L)` has a zero root and otherwise
roots with strictly negative real parts. Factoring the remaining real
negative roots and conjugate pairs gives factors with positive
coefficients. This also follows from the directed-forest coefficient
formula. The finite union of rate boxes is compact, so its polynomial
coefficients and each fixed derivative are uniformly bounded. In addition

\[
0< C_-\le C\le C_+<\infty,\qquad
C_-=\min_{3\le n\le M}\frac{n^2r^{n-1}}{R^n},\quad
C_+=\max_{3\le n\le M}\frac{n^2R^{n-1}}{r^n}.
\tag{S0.3}
\]

These are the matrix-tree bounds in Corollary L5.
All constants below may depend on this fixed class and the fixed Laplace
design, but not on `A`, `N`, individual rates, or the unknown stage count.

The data for the first results are `N` independent **completed** passage
times `T1,...,TN`; write `S_N=sum Tj`. Corollary L5 supplies an estimator
`C_hat_N` from bounded transforms of these same observations such that

\[
C_-\le\widehat C_N\le C_+,\qquad
\sup_\theta\mathbb E_\theta|\widehat C_N-C|^p
 \le K_p N^{-p/2}\quad\text{for every fixed }p\ge1.
\tag{S0.4}
\]

No independence between `C_hat_N` and `S_N` is assumed. This observable
nuisance interface is the only input used from L3–L5. The rate
arrays, their identifiable invariants, and the isospectral fiber are not
known to the estimator.

The mean and variance follow by two differentiations of (S0.2):

\[
m=\mathbb E T=\frac{C}{2\sinh x},\qquad
v=\operatorname{Var}(T)
=\frac{C^2\cosh x}{4\sinh^3x}-\frac{E}{2\sinh x}.
\tag{S0.5}
\]

In particular

\[
\frac vm^2=\coth x-\frac{2E\sinh x}{C^2}
\le\coth x\le K/A,
\qquad c/A\le m\le K/A.
\tag{S0.6}
\]

Thus `C` is not an invented independent diffusion parameter: it is a
precisely identifiable invariant of the finite ring.

## S1. Uniform affinity risk with unknown microscopic rates

Define the single estimator

\[
\widehat A_N=
\left[2\operatorname{asinh}\!\left(\frac{\widehat C_N N}{2S_N}\right)
       -\frac2N\right]_+,
\qquad [z]_+=\max(z,0).
\tag{S1.1}
\]

The small correction is relevant at stalling; omitting it preserves the
uniform rate below.

**Theorem S1 (uniform adaptive risk).** There are finite constants `K,N0`
depending only on the specified compact model class and Laplace design
such that, for every `N >= N0`,

\[
\boxed{\quad
\sup_{\theta:\,A(\theta)=A}
\mathbb E_\theta(\widehat A_N-A)^2
\le K\left(\frac A N+\frac1{N^2}\right),
\quad 0< A\le A_0.\quad}
\tag{S1.2}
\]

The same bound at `A=0` holds for the recurrent boundary experiment.
Constants need not be numerically small when the stage bound is large.

### S1.1. Negative-moment lemma

**Lemma S1a.** For each fixed `p>0` there are `Kp,Np` such that

\[
NA\le1\Longrightarrow
 \mathbb E(N^2/S_N)^p\le K_p,
\tag{S1.3}
\]
\[
NA\ge1\Longrightarrow
 \mathbb E(Nm/S_N)^p\le K_p
\tag{S1.4}
\]

for `N >= Np`. The statements also hold with `NA <= B` for any fixed
finite `B`, with a constant depending on `B`.

**Proof.** On `0 <= s <= 1`, put `y=arcosh(D(s)/2)`. Positivity and
compactness of the polynomial coefficients give

\[
c s\le D(s)-D(0)\le K s.
\]

Here `0 <= x <= 1/2`, and `y` has a uniform upper bound. On this bounded
interval, `sinh z` is comparable to `z`; consequently

\[
c s\le y^2-x^2\le K s,
\qquad
k(s)=y-x\ge c\min(s/A,\sqrt s)\quad(A>0).
\tag{S1.5}
\]

For example the comparison follows by integrating `sinh z` from `x` to
`y`, and then using
`sqrt(x^2+c s)-x=c s/(sqrt(x^2+c s)+x)`.
There is also a bound valid without dividing by `A`:

\[
H(s)^N\le \exp(NA/2-cN\sqrt s),\quad 0\le s\le1,
\tag{S1.6}
\]

because `D(s)/2 >= 1+C_-s/2`.

For the large-`s` part, the initial holding time is exponential with rate
at most `Lambda=2R` and does not exceed `T`. Hence

\[
H(s)\le\frac\Lambda{\Lambda+s},\quad
H(1)\le q:=\frac\Lambda{\Lambda+1}<1,
\quad
H(s)^N\le q^{N/2}
 \left(\frac\Lambda{\Lambda+s}\right)^{N/2},\ s\ge1.
\tag{S1.7}
\]

For a positive random variable, Tonelli and the gamma integral give

\[
\mathbb E S_N^{-p}
=\frac1{\Gamma(p)}\int_0^\infty s^{p-1}H(s)^N\,ds.
\tag{S1.8}
\]

If `NA <= B`, apply (S1.6) and change variables `v=N^2 s`; the small-`s`
integral multiplied by `N^(2p)` is at most

\[
\frac{e^{B/2}}{\Gamma(p)}
\int_0^\infty v^{p-1}e^{-c\sqrt v}\,dv<\infty.
\]

The large-`s` integral is at most
`q^(N/2) Lambda^p B(p,N/2-p)`. Multiplication by `N^(2p)` stays bounded
and tends to zero, for `N>2p` (the beta function is `O(N^-p)`). This
proves (S1.3).

If `NA >= 1`, split the small-`s` integral at `A^2 <= 1`. On
`[0,A^2]`, (S1.5) bounds it by `Gamma(p)(A/(cN))^p`. On `[A^2,1]`, it
is at most

\[
2N^{-2p}\int_{NA}^\infty z^{2p-1}e^{-cz}\,dz.
\]

Since `Nm <= K N/A`, multiplication by `(Nm)^p` leaves a bounded
quantity in both cases; in the second case the factor is at most a
constant times `(NA)^(-p)`. For `s>=1`, use (S1.7), `A>=1/N`, and the
same exponentially small beta bound. This proves (S1.4). Taking a
larger fixed `Np` handles all required beta integrals. The proof is
uniform over the finite union of rate boxes. □

### S1.2. A lower-tail bound and inverse-mean error

**Lemma S1b.** For `A>0`,

\[
\mathbb P(S_N\le Nm/2)
\le \exp\left[-\frac{N m^2}{8\mathbb E T^2}\right]
\le \exp[-N(1-e^{-A})/16].
\tag{S1.9}
\]

If `NA>=1` and `W=Nm/S_N`, then

\[
\mathbb E(W-1)^2\le K/(NA).
\tag{S1.10}
\]

**Proof.** For `s>=0`, `e^{-sT} <= 1-sT+s^2 T^2/2`, so
`log H(s) <= -sm+s^2 E(T^2)/2`. Exponential Markov at
`s=m/(2 E(T^2))` gives the first inequality in (S1.9). By (S0.6),

\[
\frac{\mathbb E T^2}{m^2}\le1+\coth(A/2)=\frac2{1-e^{-A}},
\]

which gives the second. On `S_N>=Nm/2`,
`|W-1|<=2|S_N/(Nm)-1|`, so the squared-error contribution is at most
`4v/(Nm^2) <= K/(NA)`. On the complement, Cauchy--Schwarz, (S1.4)
with `p=4`, and (S1.9) bound it by `K exp(-cNA)`; this is at most
`K'/(NA)` when `NA>=1`. □

### S1.3. Proof of Theorem S1

First use the oracle scale `C`. Let
`G(C)=2 asinh(CN/(2S_N))`. Its value at `S_N=Nm` is exactly `A`, by
(S0.5). As a function of `W=Nm/S_N` it is `2 asinh(sinh(x) W)` and has
Lipschitz constant `2sinh(x) <= K A`. Thus when `NA>=1`,

\[
\mathbb E(G(C)-A)^2\le K A^2\mathbb E(W-1)^2\le K A/N.
\tag{S1.11}
\]

When `NA<=1`, `G(C)<=CN/S_N`, and (S1.3) with `p=2` gives instead
`E(G(C)-A)^2 <= K/N^2`.

For the scale-estimation error, the derivative of `G` in its argument is
at most `N/S_N`. Without assuming any independence, (S0.4),
Cauchy--Schwarz, and Lemma S1a give

\[
\begin{aligned}
\mathbb E(G(\widehat C_N)-G(C))^2
&\le N^2
 (\mathbb E|\widehat C_N-C|^4)^{1/2}
 (\mathbb E S_N^{-4})^{1/2}\\
&\le
\begin{cases}
K N^{-3},& NA\le1,\\
K/(Nm^2)\le K A^2/N,& NA\ge1.
\end{cases}
\end{aligned}
\tag{S1.12}
\]

Since `A<=1`, these terms are bounded by the asserted rate. Subtracting
`2/N` adds at most a constant times `N^-2` to the risk, after applying
the elementary squared triangle inequality. Projection to `[0,infinity)`
cannot increase distance from the true `A>=0`. This proves (S1.2). The
boundary proof uses only the `NA<=1` argument and does not assume a
finite boundary mean. □

## S2. A matching lower bound in the actual positive-rate ring class

The next bound concerns all estimators of the entire `N`-sample timing
data, not just moment or bounded-transform estimators.

Choose `n=3` and `r0` strictly between `r` and `R`, and take `A1>0`
small enough that the uniform rates

\[
u_i(A)=r_0e^{A/(2n)},\qquad w_i(A)=r_0e^{-A/(2n)}
\tag{S2.1}
\]

belong to the rate box for `0<=A<=A1`. Define

\[
\delta(A)=2r_0\{\cosh(A/(2n))-1\},\qquad
\kappa(s)=n\operatorname{arcosh}(1+s/(2r_0)).
\tag{S2.2}
\]

The equilibrium law `P0` exists and has transform `exp[-kappa(s)]`.
Indeed the smaller root of the one-level backward recurrence at equal
rates is `exp[-arcosh(1+s/(2r0))]`; the strong Markov property makes the
whole-period transform its `n`th power.
For every `A>0`, the actual ring passage law has the exact likelihood

\[
\frac{dP_A}{dP_0}(t)=\exp[A/2-\delta(A)t].
\tag{S2.3}
\]

For a direct proof, compare each stopped jump path to the equilibrium
walk: its net jump number is `n`, so the jump-rate likelihood contributes
`exp(A/2)`; the change in the constant escape rate contributes
`exp[-delta(A)t]`. Alternatively the Laplace transforms of both sides
are `exp[A/2-kappa(s+delta(A))]`. Normalization follows from
`kappa(delta(A))=A/2`.

The Hellinger affinity between the product laws is therefore exactly

\[
\mathcal H_N(A,B):=\int\sqrt{dP_A^{\otimes N}dP_B^{\otimes N}}
=\exp\!\left\{N\left[\frac{A+B}{4}
-n\operatorname{arcosh}\!\frac{\cosh(A/(2n))+\cosh(B/(2n))}{2}
\right]\right\}.
\tag{S2.4}
\]

**Theorem S2 (uniform local two-point minimax bound).** There are constants
`epsilon,c>0,N1` such that for every `N>=N1` and `0< A<=A1/2`, setting

\[
B=A+\epsilon\left(\sqrt{A/N}+1/N\right)
\tag{S2.5}
\]

gives `B<=A1` and, for every timing estimator `A_tilde`,

\[
\max\{\mathbb E_A(\widetilde A-A)^2,
        \mathbb E_B(\widetilde A-B)^2\}
\ge c\left(A/N+N^{-2}\right).
\tag{S2.6}
\]

Both alternatives are strictly positive-affinity rings. Thus Theorem S1
has the correct rate uniformly through the transition in the usual local
two-point minimax sense. It is not merely an upper bound on a shrinking
neighborhood where the estimator zero would suffice.

**Proof.** Put `t=(A+B)/(4n)` and `d=(A-B)/(4n)`. The arithmetic-mean
cosh identity and the decreasing derivative of `arcosh` give

\[
0\le n\{\operatorname{arcosh}(\cosh t\cosh d)-t\}
\le n\coth t(\cosh d-1)
\le K\frac{(A-B)^2}{A+B}.
\tag{S2.7}
\]

For example use `sinh t>=t`, and bound both cosh factors on the fixed
interval; one can take `K=cosh^2(A1/(2n))/8`. Write `y=NA`. The
right side of (S2.7), multiplied by `N` and evaluated at (S2.5), is at
most

\[
K\frac{\epsilon^2(\sqrt y+1)^2}
          {2y+\epsilon(\sqrt y+1)}\le4K\epsilon
\quad(0<\epsilon\le1),
\]

by separating `y<=1` and `y>=1`. Hence
`H_N(A,B)>=h0:=exp(-4K epsilon)>0`, uniformly in `N,A`.
The elementary affinity bound is
`TV(P,Q)<=sqrt(1-H(P,Q)^2)`. A test assigning an estimator to its nearer
parameter makes an error only when its absolute estimation error is at
least `(B-A)/2`. The sum of the two testing errors is at least `1-TV`.
Therefore the maximum of the two squared risks is at least

\[
\frac{(B-A)^2}{8}\{1-\sqrt{1-h_0^2}\}.
\]

Finally `(B-A)^2 >= epsilon^2(A/N+N^-2)`. Choose fixed epsilon and
increase `N1` so that `B<=A1`. This proves the claim. □

For relative mean squared error `eta^2`, the resulting order is
`N proportional to 1/(A eta^2)` when `eta` is bounded away from one
and `NA` is in the regular side. This statement is a rate comparison,
not an exact-confidence formula with a universal optimal constant.

## S3. The universal critical experiment and its actual risk

**Theorem S3.** Let the rate array and even the stage count vary with `N`
within the specified compact class. If `N A_N -> a` for some finite
`a>=0`, then

\[
Z_N:=\frac{S_N}{C_N N^2}\ \Longrightarrow\ Z_a,
\qquad
\mathbb E e^{-s Z_a}
=\exp\left[a/2-\sqrt{a^2/4+s}\right].
\tag{S3.1}
\]

No limit of the individual microscopic rates or of `C_N` is required.
The limiting variable has density

\[
f_a(z)=\frac1{2\sqrt\pi}\,z^{-3/2}
 \exp\left[a/2-\frac1{4z}-\frac{a^2z}{4}\right],\quad z>0.
\tag{S3.2}
\]

For `a>0` this is an inverse Gaussian distribution; for `a=0` it is
the one-sided one-half-stable (Levy) law. For every fixed `p>0`, the
negative `p`th moments in (S3.1) converge. In particular

\[
\mathbb E Z_a^{-1}=a+2,\quad
\mathbb E Z_a^{-2}=a^2+6a+12,\quad
\operatorname{Var}(Z_a^{-1})=2a+8.
\tag{S3.3}
\]

For the observable estimator (S1.1),

\[
N\widehat A_N\Longrightarrow (Z_a^{-1}-2)_+,
\qquad
\lim_{N\to\infty}N^2\mathbb E(\widehat A_N-A_N)^2
=\mathbb E\{(Z_a^{-1}-2)_+-a\}^2\le2a+8.
\tag{S3.4}
\]

**Proof.** Uniform polynomial bounds give, at `t=s/(C_NN^2)`,

\[
D_N(t)/2=\cosh(A_N/2)+\frac{s}{2N^2}+O(N^{-4}).
\]

The expansion `arcosh(1+z)=sqrt(2z)(1+O(z))` yields

\[
N\operatorname{arcosh}(D_N(t)/2)
\longrightarrow\sqrt{a^2/4+s}.
\]

Taking the `N`th power of the exact Laplace transform proves (S3.1).
The limit is continuous at zero, so it is a probability law and Laplace
convergence determines convergence in distribution. To verify (S3.2),
substitute `z=1/(4y^2)` into its Laplace integral and use
`integral_0^infinity exp(-y^2-b^2/y^2)dy=(sqrt(pi)/2)exp(-2b)`.
For completeness, differentiating this last integral in `b>0` and then
substituting `y=b/v` shows its derivative equals minus twice itself;
its value at zero is the Gaussian half-integral. This proves the identity.

Negative moment convergence follows from (S1.8), with the domination
(S1.6) after rescaling and the exponentially small large-`s` term (S1.7),
exactly as in Lemma S1a. The bounds for a slightly higher power also
give uniform integrability. Substituting `q=sqrt(a^2/4+s)` into the
integral for the first two negative moments gives (S3.3).

The clipping bounds and (S0.4) show `C_hat_N/C_N -> 1` in every fixed
power mean. Its product with `C_NN^2/S_N` has vanishing second-moment
error by Cauchy--Schwarz and the bounded fourth negative moment. Also
`0<=z-asinh(z)<=z^3/6` for `z>=0`; the bounded sixth negative moment
therefore justifies replacing `2N asinh(C_hat_N N/(2S_N))` by
`C_hat_N N^2/S_N` in second moment. Projection is one-Lipschitz. This
proves both convergence and the equality of risks in (S3.4). Finally
projection cannot increase error relative to `a>=0`, while
`Z_a^{-1}-2` has mean `a` and variance `2a+8`. □

This is not a new assertion that Brownian first-passage laws are inverse
Gaussian. The content is the uniform reduction of the actual finite
periodic-ring timing experiments, with arbitrary unknown microscopic
rates, an observable scale, and convergence of the risk rather than
only weak convergence.

### Optional joint nuisance statement

For any fixed finite vector of bounded functions `f(T)`, let its centered
sample average be normalized by `sqrt(N)`. Along any sequence in S3 on
which its covariance matrix converges to `Sigma`, it converges jointly
with `Z_N` to an independent pair `(Normal(0,Sigma),Z_a)`. To see this,
expand the one-observation mixed transform in the bounded vector
`u(f-Ef)/sqrt(N)` through second order. The mixed first-order term is
at most `K N^-1/2 E(1-exp(-sT/(C_NN^2)))=O(N^-3/2)`; the mixed
second-order change is `O(N^-2)`, and the bounded third-order remainder
is `O(N^-3/2)`. Raising to the `N`th power leaves the Gaussian factor
and (S3.1). This explains why scale estimation from a fixed collection
of bounded transforms has no first-order penalty in the critical limit.
It is not a claim of full-experiment equivalence with all nuisance
parameters over arbitrary noncompact families.

## S4. The Gaussian side and a single estimator across both regimes

**Theorem S4.** For any sequence in the compact class with
`A_N -> 0` and `N A_N -> infinity`, the same estimator (S1.1) obeys

\[
\frac{\widehat A_N-A_N}{\sqrt{2A_N/N}}
\Longrightarrow \mathcal N(0,1),
\qquad
\mathbb E(\widehat A_N-A_N)^2
\sim\frac{2A_N}{N}.
\tag{S4.1}
\]

**Proof.** Equations (S0.5) give uniformly
`m~C/A` and `v~2C^2/A^3`. The first four derivatives of
`arcosh(D(s)/2)` at zero are `O(A^(1-2j))`, for derivative order `j`:
the derivatives of `D` are bounded, and the `j`th derivative of
`arcosh(z)` at `z=cosh(A/2)` is `O(A^(1-2j))`. Finite composition
differentiation proves the assertion. In particular the fourth
cumulant of `T` is `O(A^-7)`, and its fourth central moment is
`O(A^-7)`. The Lyapunov ratio for the sum is thus `O((NA)^-1)`;
the triangular-array central limit theorem gives

\[
\frac{S_N-Nm}{\sqrt{Nv}}\Longrightarrow\mathcal N(0,1).
\tag{S4.2}
\]

For the risk statement one must also control inverse tails. Put
`Z=(S_N-Nm)/(Nm)` and `y=NA`. The independent-sum fourth-moment
formula and the cumulant bounds give

\[
\mathbb EZ^2=\frac v{Nm^2}\sim\frac2y,\qquad
\mathbb EZ^4=O(y^{-2})\quad(y\to\infty).
\tag{S4.3}
\]

On `|Z|<=1/2`, `W-1=-Z/(1+Z)` and its squared value differs from
`Z^2` by at most `K|Z|^3`. The latter expectation is `O(y^-3/2)`.
The upper-tail contribution `Z>1/2` is `O(y^-2)` by (S4.3). On
`Z<-1/2`, Lemmas S1a and S1b give exponentially small contributions,
using bounded inverse moments of sufficiently high fixed order.
Consequently

\[
\mathbb E(W-1)^2\sim v/(Nm^2),\qquad
\mathbb E(W-1)^4=O(y^{-2}).
\tag{S4.4}
\]

For `g(W)=2asinh(sinh(x)W)`, `g'(1)=2tanh(x)~A` and
`sup_{W>=0}|g''(W)|<=K A^2`. Taylor's formula, (S4.4), and Cauchy--Schwarz
therefore give
`E(g(W)-A)^2~(2tanh(x))^2 v/(Nm^2)~2A/N`.
The nuisance-scale error has risk at most `K A^2/N` by (S1.12), which
is `o(A/N)` because `A->0`. The correction and the projection change
the estimator by at most `2/N`; this is negligible relative to
`sqrt(A/N)` when `NA->infinity`. The same expansions with (S4.2)
prove the distributional assertion. □

The rate transition is consequently at `NA` of order one. On its
regular side the relative error is of order `(NA)^(-1/2)`; at and below
it the non-Gaussian experiment (S3.1), not a uniform Gaussian
approximation to high sample moments, governs affinity inference.

## S5. Exact likelihood submodels and the limits of relative recovery

The preceding critical law has an exact microscopic likelihood embedding
around every strictly positive equilibrium ring, not only a homogeneous
one. Let `J0` be the equilibrium symmetric Jacobi root operator, with
top band edge zero and discriminant `D0`. Set

\[
\kappa(\delta)=\operatorname{arcosh}(D_0(\delta)/2),\quad
J_\delta=J_0-\delta I,\qquad\delta>0.
\tag{S5.1}
\]

The existing positive-Bloch inverse Doob correspondence applies to
`J_delta`, whose spectrum is strictly negative. It gives strictly
positive rates, affinity `A(delta)=2kappa(delta)`, and transform

\[
H_\delta(s)=e^{\kappa(\delta)-\kappa(\delta+s)}.
\tag{S5.2}
\]

The rates tend to the original equilibrium rates as `delta` decreases
to zero: the finite real-Bloch matrix has a simple Perron ground state
at `(delta,kappa)=(0,0)`, so its positive normalized eigenvector is
continuous there. Thus the whole small family stays in an interior
compact positive-rate box. Uniqueness of Laplace transforms gives

\[
\frac{dP_\delta}{dP_0}(t)=e^{\kappa(\delta)-\delta t},\qquad
\frac{dP_\delta^{\otimes N}}{dP_0^{\otimes N}}
=e^{N\kappa(\delta)-\delta S_N}.
\tag{S5.3}
\]

Therefore `S_N` is an exactly sufficient statistic within this fixed-root
submodel. Its product Hellinger affinity is

\[
\exp N\left\{\frac{\kappa(\delta)+\kappa(\epsilon)}2
                    -\kappa((\delta+\epsilon)/2)\right\}.
\tag{S5.4}
\]

Writing `C0=D0'(0)>0`, one has
`kappa(delta)=sqrt(C0 delta)+O(delta^(3/2))`. If `delta_N(a)` is chosen
so that `A(delta_N(a))=a/N`, then

\[
\delta_N(a)=\frac{a^2}{4C_0N^2}+O(N^{-4}),\qquad
\frac{dP_{\delta_N(a)}^{\otimes N}}{dP_0^{\otimes N}}
\Longrightarrow \exp[a/2-a^2 Z_0/4].
\tag{S5.5}
\]

The joint convergence holds for each finite collection of `a` values.
Each limiting likelihood integrates to one by (S3.1), so this is a
genuine nondegenerate limiting likelihood experiment, not just a
distributional mnemonic. Its pairwise affinities equal

\[
\exp\left[\frac{a+b}{4}-\sqrt{\frac{a^2+b^2}{8}}\right].
\tag{S5.6}
\]

In particular `NA_N->0` makes the product experiment indistinguishable
in total variation from the equilibrium reference; taking two positive
affinities `A_N` and `2A_N` proves failure of uniform relative
consistency below that scale.

For comparison, the exact Fisher information for affinity in this
fixed-root submodel is

\[
I_A=\frac{-\kappa''(\delta)}{4\kappa'(\delta)^2}
\sim\frac1{2A}\quad(A\downarrow0).
\tag{S5.7}
\]

Indeed the score is `1/2-delta'(A)T`, the variance of `T` is
`-kappa''(delta)`, and `delta'(A)=1/(2kappa'(delta))`.
For `A_N->0` and `NA_N->infinity`, likelihood ratios at
`A_N+h sqrt(2A_N/N)` converge to `exp(hG-h^2/2)` with standard normal
`G`. The following local calculation is needed; a global `O(A^4)`
error cannot simply be dropped when multiplied by `N`. Put
`r_N=sqrt(2A_N/N)` and abbreviate `A=A_N`. Since `r_N/A->0`, the
whole local Taylor interval has positive affinity. Implicit inversion
of `D0(delta)=2cosh(A/2)`, with `D0'(0)>0`, shows that `delta(A)` is
analytic and even near zero, with `delta'''(A)=O(A)`. The exact
log-likelihood ratio is

\[
h r_N\{N/2-\delta'(A)S_N\}
-\frac{h^2r_N^2}{2}\delta''(A)S_N
-\frac{h^3r_N^3}{6}\delta'''(\xi_N)S_N,
\tag{S5.8}
\]

where `xi_N` is between `A` and `A+h r_N`. Here the exact identities
`delta'(A)m=1/2` and `delta''(A)m=I_A` follow by differentiating
`kappa(delta(A))=A/2`. The centered first term has limiting variance
`r_N^2 N I_A->1` and is asymptotically Gaussian by S4. The variance
bound gives `S_N/(Nm)->1` in probability, so
`r_N^2 delta''(A)S_N -> 1`. Finally `S_N=O_p(N/A)` and
`delta'''(xi_N)=O(A)`, hence the last term is
`O_p(A^(3/2)/sqrt(N))=o_p(1)`, uniformly for bounded `h`.
This proves the likelihood assertion without requiring `N A^4->0`.
It verifies the regular local scale within the actual microscopic
model. No novel status is claimed for the general theory of
exponential-family likelihoods or inverse Gaussian inference.

## S6. The cost of completed samples and a fixed-time lower bound

For every strictly positive affinity the total accumulated process time
has exact mean

\[
\mathbb E S_N=\frac{N C}{2\sinh(A/2)}.
\tag{S6.1}
\]

If `NA_N->a>0`, its ratio to `C_NN^2` tends to `1/a`. If `NA_N->0`,
this normalized mean diverges, even though all fixed nontrivial
quantiles converge to those of the finite random variable `Z0`.
At exact equilibrium the mean is infinite. Thus `N^2` at stalling
denotes a distributional or quantile scale, not a finite expected time.
On the regular side, `N` of order `1/(A eta^2)` for relative affinity
accuracy `eta` costs expected accumulated process time of order
`C/(A^2 eta^2)`. This concerns total physical process time; parallel
wall-clock execution is a separate resource convention.

**Proposition S6 (deterministic-time information lower bound).** On the
homogeneous subfamily (S2.1), observe even the full jump path up to a
fixed time `t`. For `A,B` in a fixed small neighborhood of zero,

\[
\operatorname{KL}(\mathbb P_A^{[0,t]},\mathbb P_B^{[0,t]})
=t\{u_A\log(u_A/u_B)-u_A+u_B
       +w_A\log(w_A/w_B)-w_A+w_B\}
\le Kt(A-B)^2.
\tag{S6.2}
\]

The formula follows directly from the independent Poisson positive and
negative jump counts of the homogeneous lifted walk. As a function of
`B`, the bracket vanishes with its first derivative at `B=A`, and its
second derivative is `(u_B+w_B)/(4n^2)`, uniformly bounded. Any completed
record times and the unfinished-record censoring at time `t` are a
measurable function of this full path, so the same KL upper bound holds
for those timing data. Choose two positive parameters separated by
`epsilon/sqrt(t)` and use Pinsker and the two-point argument of S2.
Their maximum squared estimation risk is at least `c/t`. Thus the
completed-sample `1/N` local scale does not furnish a faster-than-
`t^(-1/2)` affinity scale under a deterministic physical-time budget.
This proposition alone is only a lower bound; a matching timing-only
fixed-horizon estimator is provided by Theorem B1 below.

## S7. Attribution and bounded novelty statement

The inverse Gaussian family, the Levy endpoint, exponential tilting, and
tests for zero Brownian drift are classical. In particular:

1. A. Nadas, *Best Tests for Zero Drift Based on First Passage Times in
   Brownian Motion*, Technometrics 15 (1973), 125--132,
   DOI `10.1080/00401706.1973.10489016`.
2. V. Seshadri and J. J. Shuster, *Exact Tests for Zero Drift Based on First
   Passage Times in Brownian Motion*, Technometrics 16 (1974), 133--134,
   DOI `10.1080/00401706.1974.10489159`. The original article discusses
   unknown diffusion as a nuisance and exact finite-sample testing.
3. R. S. Chhikara and J. L. Folks, *Optimum Test Procedures for the Mean
   of First Passage Time Distribution in Brownian Motion with Positive
   Drift (Inverse Gaussian Distribution)*, Technometrics (1976),
   DOI `10.1080/00401706.1976.10489423`.
4. R. Bebon and A. Godec, *Controlling Uncertainty of Empirical
   First-Passage Times in the Small-Sample Regime*, Physical Review
   Letters 131 (2023), 237101, DOI `10.1103/PhysRevLett.131.237101`.
   Their reversible-process concentration and sample-mean confidence
   results must not be presented as absent from previous work.
5. M. Polettini and I. Neri, *Multicyclic Norias: A First-Transition
   Approach to Extreme Values of the Currents*, Journal of Statistical
   Physics (2024), DOI `10.1007/s10955-024-03236-5`, includes finite-data
   effective-affinity estimation and comparison near stalling using
   directional visible-transition statistics.

The conclusion established here is the all-compact-ring timing-only
transition theorem: a fully observable estimator with uniform risk
`A/N+N^-2`, an actual positive-ring lower bound of the same order, the
same estimator's non-Gaussian and Gaussian risk limits, arbitrary
microscopic nuisance and variable bounded stage count, and the
distinction between completed-sample and physical-time budgets.
The literature comparison is bounded by the sources and access limitations stated here; no global-priority certificate is implied.

# Part IV. A fixed physical observation horizon

## B1. Observable experiment

Translate the lift so that X_0=0; the phase labels and rate array retain
their corresponding origin. The estimates below hold for every initial
phase after this translation. Let S_k=T_1+...+T_k be successive positive full-period record times,
S_0=0. At a deterministic calendar time t the observer retains

$$R_t=\max\{k\ge0:S_k\le t\},\qquad (T_1,...,T_{R_t}),\tag{B1}$$

and knows that the next duration exceeds t−S_(R_t). No phase path,
direction sequence, negative record, occupation marker, or individual
transition rate is supplied. This is a genuine censored renewal
experiment; completed intervals alone are not treated as an independent
sample of a deterministic size after selection by the deadline.

For R_t≥1 compute the L5 estimator C_hat_(R_t) on the completed intervals.
Choose any fixed value in [C_-,C_+] when R_t=0. Define

$$\widehat A_t=2\operatorname{arsinh}
 \left(\frac{\widehat C_{R_t}R_t}{2t}\right).\tag{B2}$$

It is harmless to clip this to [0,M log(R/r)], the affinity range of K.
The uncompleted interval is not used except through R_t, so the estimator
is measurable from the stated experiment.

**Theorem B1 (uniform calendar-budget upper bound).** There is a finite
K_B, depending only on the compact rate bounds, stage upper bound, and
L5 transform design, such that for every t≥1,

$$\sup_{\theta\in K} \mathbb E_\theta
  (\widehat A_t-A)^2\le K_B/t.\tag{B3}$$

The microscopic rates and actual stage count are unknown. The bound holds
uniformly as A decreases to zero, including the recurrent boundary. It
does not rely on independent censoring of a completed-sample statistic.

### A uniform record-count estimate

Put d_i=(u_i−w_(i−1))/n and let π be the quotient's invariant distribution.
The stationary period current is J=sum_i π_i d_i. On the finite quotient
solve the centered Poisson equation

$$L\chi=J\boldsymbol 1-d,\qquad \pi\chi=0.\tag{B4}$$

It is solvable because the right side has zero π-mean. For every fixed n,
all generators in [r,R]^(2n) are irreducible. The inverse on the centered
space is continuous over this compact class, and only finitely many n
occur. Equivalently use the inverse of L−1π, which is nonsingular because
zero is a simple generator eigenvalue and the remaining eigenvalues have
negative real parts. The normalized solution χ is therefore bounded by
a class-dependent constant. This argument is a proof of a finite uniform
constant, not a numerically evaluated conditioning claim.

The lifted process satisfies

$$X_s/n=Js+M_s-\chi_{X_s\bmod n}+\chi_{X_0\bmod n},\tag{B5}$$

where M is a square-integrable martingale from Dynkin's formula. Its jump
sizes are bounded by 1/n+2||χ||∞ and its total jump rate by 2R. Consequently

$$\mathbb E\sup_{0\le s\le t}|M_s|^2\le K t.\tag{B6}$$

This is the L² maximal inequality and the predictable quadratic variation
identity for a bounded-jump compensated Markov martingale. It does not
require stationary initial data.

Because the lifted chain is nearest-neighbor,

$$R_t=\left\lfloor\max_{0\le s\le t}X_s/n\right\rfloor.\tag{B7}$$

The net current is nonnegative when U≥V. For U>V the identity of Section 4.5
gives J=1/E T=(U−V)/P'(0); for U=V detailed balance gives J=0. Since
the maximum of Js over [0,t] is Jt, (B5)–(B7) imply pathwise

$$|R_t-Jt|\le \sup_{s\le t}|M_s|+2\|\chi\|_\infty+1.$$

Therefore, uniformly on K,

$$\mathbb E(R_t-Jt)^2\le K(t+1).\tag{B8}$$

Also

$$J=\frac{2\sinh(A/2)}{C},\qquad C=D'(0),\tag{B9}$$

holds at equilibrium by continuity as well as at positive affinity. The
current and C are uniformly bounded; C is also bounded below by L5.

### A bound valid at the random sample size

**Lemma B2.** For all integers m≥1,

$$\mathbb E_\theta\sup_{k\ge m}
 |\widehat C_k-C|^2\le K/m\quad\hbox{uniformly on }K.\tag{B10}$$

**Proof.** For each transform node let
Z_(k,i)=sum_(l=1..k)(e^(−xi T_l)−H(xi)). The infinite sequence T_l is
iid by the strong Markov property at positive record times, including at
equilibrium where every individual record time remains finite almost
surely. Each Z_(k,i) is a discrete-time bounded-increment martingale.

The construction in L4–L5 is locally uniformly Lipschitz on a fixed
neighborhood of the true transform vector. Outside that neighborhood its
output error is bounded by C_+−C_- while the largest transform error is
at least a fixed positive radius. Thus for a fixed class-dependent K,
the following deterministic inequality holds for every sample vector:

$$|\widehat C_k-C|\le
 K\max_i |Z_{k,i}|/k.\tag{B11}$$

This includes the denominator fallback and both clipping operations.
On the dyadic block 2^j m≤k<2^(j+1)m, Doob's inequality yields

$$\mathbb E\sup_{2^jm\le k<2^{j+1}m}
 \frac{|Z_{k,i}|^2}{k^2}
 \le \frac{4\mathbb E|Z_{2^{j+1}m,i}|^2}{2^{2j}m^2}
 \le \frac{8}{2^j m}.$$

Use sup_j a_j≤sum_j a_j for nonnegative a_j, sum the geometric series
and the finite set of nodes, and apply (B11). This proves (B10).
In particular it can be used pathwise on an event R_t≥m; no independence
or stopping-time property of R_t is needed. □

### Proof of Theorem B1

The derivative of 2 asinh(x/2) is at most one for x≥0. Equations (B2)
and (B9) therefore give

$$|\widehat A_t-A|
\le C_+|R_t/t-J|+J|\widehat C_{R_t}-C|.\tag{B12}$$

The first squared term has expectation O(1/t) by (B8). If J²t≤4, the
second squared term is also O(1/t) by boundedness of C-estimates. Otherwise
Jt>2sqrt(t)≥2. Set m=floor(Jt/2)≥Jt/4 and E={R_t≥Jt/2}. On E,
Lemma B2 bounds the C-error by the supremum over k≥m, so

$$J^2\mathbb E[(\widehat C_{R_t}-C)^2;E]
\le KJ^2/m\le KJ/t\le K/t.$$

On the complementary event |R_t−Jt|≥Jt/2. Markov's inequality and
(B8) give P(E^c)≤K/(J²t). Boundedness of the C-error then gives
J² E[(C_hat_(R_t)−C)²;E^c]≤K/t. Combine these estimates with
(a+b)²≤2a²+2b² to prove (B3). □

## B3. Fixed-calendar lower bound in the actual ring class

The following elementary submodel suffices and does not replace the
whole ring model by a Brownian approximation. Fix n≥3 and r0 strictly
inside the supplied rate interval, and set

$$u_i(A)=r_0e^{A/(2n)},\qquad
w_i(A)=r_0e^{-A/(2n)}.\tag{B13}$$

Restrict A to a sufficiently small fixed neighborhood of zero, so that
all rates stay within the bounds. The entire lifted path up to time t
contains independent Poisson forward and backward counts of respective
rates u(A),w(A). For any A,B in this neighborhood its path-law relative
entropy is exactly

$$t\{u(A)\log[u(A)/u(B)]-u(A)+u(B)
 +w(A)\log[w(A)/w(B)]-w(A)+w(B)\}.$$

Taylor's theorem on the positive compact rate interval bounds this by
K t(A−B)². Take two strictly positive affinities A=a0/sqrt(t) and
B=(a0+eta)/sqrt(t), for fixed a0>0 and sufficiently small eta>0;
for small t increase the constant or restrict t above a fixed threshold.
The path-law total variation is at most a fixed q<1 by the relative
entropy bound and Pinsker's inequality. Data processing applies to every
record-time experiment in (B1), including its censoring information.
The elementary two-point estimation inequality now gives

$$\inf_{\widehat A}\sup_{A\in\{a_0/\sqrt t,
(a_0+\eta)/\sqrt t\}}
 \mathbb E_A(\widehat A-A)^2\ge c/t.\tag{B14}$$

Indeed thresholding an estimator at the parameter midpoint gives the
usual testing inequality; at least one risk is at least
(B−A)²(1−q)/8. Thus the O(1/t) squared-risk order of B1 cannot be
improved uniformly, even by an observer of the entire microscopic path.
The numerical constants in (B3) and (B14) are not asserted to match.

This lower bound requires a nondegenerate rate interval containing this
positive submodel. The upper bound remains true for a singleton or other
degenerate parameter class; such a class need not have nonzero minimax risk.

## B4. Meaning of the two budgets

The fixed-N completed-passage experiment and the fixed-t censored renewal
experiment are different statistical experiments. The companion statistical
theorems prove squared-risk order A/N+N^(−2) for the former near equilibrium.
Here the attainable and necessary uniform order is t^(−1). There is no
conflict: for A>0,

$$\mathbb E S_N=\frac{NC}{2\sinh(A/2)},\tag{B15}$$

which is of order N/A near equilibrium. In the critical window A=a/N,
with a>0 fixed, the mean completion time is of order N². At A=0 the
mean completion time is infinite; N² there describes a distributional or
quantile scale, not an expected completion cost. Simply replacing a random
completed sample count by its expectation would not prove (B3); the
record-count martingale and random-index bound above are what justify
the fixed-calendar result.

All assertions refer to the retained record timing statistics and known
compact rate/stage bounds. No numerical optimality, constant-optimal
calendar experiment, experimental ease of acquiring net-cycle records,
or extension to unknown multicyclic networks is claimed.

# Part V. Resolving the missing microscopic kinetics

## G.1. Exact observation class and attribution

Let the phase labels be known modulo an integer `n >= 3`. On the lift, the jump from `i` to `i+1` has rate `u_i > 0`, and the jump from `i` to `i-1` has rate `w_{i-1} > 0`. Put

\[
 U=\prod_i u_i,\quad V=\prod_i w_i,\quad
 \rho=V/U\in(0,1),\quad A=-\log\rho,
 \quad P(s)=\det(sI-L).
\]

The stopping time is `T = inf{t: X_t = X_0+n}`. Negative excursions are permitted. A phase marker supplies only the total occupation accumulated before this stopping time,

\[
 O_i=\int_0^T\mathbf 1_{\{X_t\equiv i\pmod n\}}\,dt.
 \tag{G1}
\]

The data below are laws of the random vector `(T,O_i: i in S)`, not a time-ordered state trace, jump counts, direction-labeled waiting distributions, or the full continuously observed trajectory. Obtaining a net-cycle record and recognizing the marked phases are assumptions about acquisition; no experimental-cost advantage is asserted.

Part I establishes that the unmarked law determines `n,U,V,P` and the Jacobi discriminant `D=(P+U+V)/sqrt(UV)`, and that rates correspond analytically and one-to-one to negative-spectrum periodic Jacobi arrays on the positive-affinity branch. We use those results. Principal-minor determinant identities, endpoint continued fractions, and local spectral uniqueness are classical tools, not new mathematical principles claimed here. In particular, Teschl's two-point Green-function uniqueness theorem and single-point reflection example predate this work [GT98, Theorem 4.1 and Remark 4.2]; [GKM02, Theorem 4.6] gives matrix-valued extensions. Partial-observation generator identification using two adjacent states is already treated in [XYD13, XZD24] and the original authors' later account [XD25]. That account includes all stationary single-cycle positive-rate models in its relevant class and describes a cut-to-birth-death reconstruction. Neither the two-state count, coverage of positive rings, nor the recursive spectral principle is claimed new here. The specific conclusion is the exact sufficiency and insufficiency of the *stopped aggregate* laws in (G1), together with the explicit finite local-rate-intervention design in G6.

## G.2. The stopped occupation transform exposes principal minors

For `s >= 0` and `z_i >= 0`, define

\[
 H_S(s,z)=\mathbb E\exp\left(-sT-\sum_{i\in S}z_iO_i\right),
 \quad P_S(s,z)=\det\left(sI-L+\sum_{i\in S}z_i E_{ii}\right).
\]

For a subset `B` of phase labels, write

\[
 C_B(s)=\det(sI-L)_{B^c,B^c},\qquad C_\varnothing=P.
\]

The determinant of the empty matrix is one. All minors retain the *original* diagonal escape rates; no reflecting boundary correction is made when rows and columns are deleted.

**Theorem G1 (marked transform).** The vector in (G1) has a law independent of the starting phase, and

\[
 H_S(s,z)^{-1}+\rho H_S(s,z)
 =\frac{P_S(s,z)+U+V}{U},
 \qquad
 P_S(s,z)=\sum_{B\subseteq S}\left(\prod_{i\in B}z_i\right)C_B(s).
 \tag{G2}
\]

Consequently, for a fixed set of phase markers, its complete stopped aggregate law is equivalent to the unmarked invariants together with the polynomials `C_B` for every nonempty subset of markers.

**Proof.** Decompose passage through a period into the `n` successive first passages from one integer to the next. The strong Markov property makes their occupation-time vectors independent. A change of initial phase cyclically reorders the same `n` vector distributions. Convolution of probability laws on the nonnegative orthant is commutative, proving phase independence. Every such duration and its marked occupation are bounded by a whole-period duration from the same start, so the exponential-integrability result in Section 2.1 is sufficient whenever derivatives at zero are used.

Fix the target at `n` and let `f_k` be the killed-transform expectation for hitting it from `k <= n`. First-step conditioning gives

\[
 (s+z_{k\bmod n}+u_k+w_{k-1})f_k
 =u_k f_{k+1}+w_{k-1}f_{k-1},
 \tag{G3}
\]

where unmarked `z` coordinates are zero. Phase independence and the strong Markov property give `f_k = H_S f_{k+n}` for `k <= 0`. Thus the nonzero vector of one-period values satisfies the finite recurrence with Bloch multiplier `H_S^{-1}`. In the determinant expansion only the two oriented whole-ring cycles carry this multiplier. Their contributions are `-U/H_S` and `-V H_S`. At multiplier one, the determinant is `P_S`. The vanishing determinant therefore gives the first equality in (G2). This reasoning includes `s=z=0` by continuity.

The second equality is ordinary multilinearity in the marked diagonal entries. Since `H_S <= 1` and `rho < 1`, the function `h -> h^{-1}+rho h` is strictly decreasing on `(0,1]`. Thus the transform is the unique probability branch of (G2); no extraneous quadratic branch is admissible.

The unmarked restriction identifies `U,V,P` by the existing results. The observed transform then identifies `P_S` by the first equality of (G2), and its polynomial coefficients identify each principal minor. Conversely these polynomials determine the transform for every nonnegative argument, hence the joint law by uniqueness of multivariate Laplace transforms. ∎

For two markers at phases `0,1`, the new polynomial data are exactly

\[
 P_{\{0,1\}}(s,z_0,z_1)
 =P(s)+z_0 C_0(s)+z_1 C_1(s)+z_0z_1 C_{01}(s).
 \tag{G4}
\]

The mixed term is essential to the reconstruction below. Separate marginal distributions of `(T,O_0)` and `(T,O_1)` are not silently substituted for their joint distribution.

## G.3. Elementary endpoint reconstruction

**Lemma G2 (continuant reconstruction).** Consider a real symmetric tridiagonal matrix of size `m >= 1`, with diagonal entries `-lambda_j` and strictly positive squared off-diagonal entries `c_j`. Let `F_1(s)` be its monic characteristic polynomial and `F_2(s)` the characteristic polynomial after deleting the first endpoint. The pair `(F_1,F_2)` determines all `lambda_j,c_j` in their endpoint order.

**Proof.** Put `F_{m+1}=1`. For `m=1`, `F_1=s+lambda_1` and there is nothing more to reconstruct. In general the determinant recurrence is

\[
 F_j=(s+\lambda_j)F_{j+1}-c_jF_{j+2}.
 \tag{G5}
\]

Because both polynomials are monic and their degrees differ by one, polynomial division determines the quotient `s+lambda_j`. The negative remainder has degree exactly two less than `F_j`, with strictly positive leading coefficient `c_j`. Dividing by it gives the next monic polynomial `F_{j+2}`. This procedure continues until a linear polynomial and the constant one remain. Positivity ensures that no denominator or genuine recurrence step vanishes. These identities prove both existence of the reconstruction on true input and uniqueness; no root separation, generic simplicity condition, or open-gap assumption is required. ∎

This is the familiar finite Jacobi endpoint continued-fraction algorithm, supplied explicitly to show which exact data are being used.

## G.4. Two adjacent aggregate occupation markers suffice globally

**Theorem G3 (two adjacent markers).** For every positive-affinity positive-rate ring with `n >= 3`, the joint law of `(T,O_0,O_1)` determines every labeled rate. This holds at uniform rates and at closed spectral gaps as well as in the generic open-gap region. The adjacency of the two known phase labels is an assumption.

**Proof.** By Theorem G1, the data determine `U,V,P,C_0,C_1,C_{01}`. Deletion of phase zero breaks the cycle into the path `1,2,...,n-1`. Along a path the positive birth-death generator minor is diagonally similar to a symmetric tridiagonal matrix with

\[
 \lambda_i=u_i+w_{i-1},\qquad a_i^2=u_iw_i.
 \tag{G6}
\]

Therefore `C_0` is the characteristic polynomial of this Jacobi path and `C_{01}` its endpoint-deletion polynomial. Lemma G2 recovers `lambda_1,...,lambda_{n-1}` and `a_1^2,...,a_{n-2}^2` in their labeled order.

Deletion of phase one gives the path ordered as `0,n-1,n-2,...,2`, with characteristic polynomial `C_1`; deletion of its first endpoint gives the same `C_{01}`. Apply Lemma G2 in this order. In particular it recovers `lambda_0` and `a_{n-1}^2`. The repeated interior coefficients agree because the data come from a genuine ring. Finally

\[
 a_0=\frac{\sqrt{UV}}{a_1a_2\cdots a_{n-1}}>0.
 \tag{G7}
\]

Thus the full labeled Jacobi array `a_i>0,b_i=-lambda_i` is known. Its spectrum is strictly negative by the existing positive-rate correspondence. Choose

\[
 \kappa=\tfrac12\log(U/V)>0.
\]

The positive Bloch nullvector is unique up to a positive scalar and has multiplier `exp(kappa)`. The existing inverse Doob formula

\[
 u_i=a_i\phi_{i+1}/\phi_i,
 \qquad w_i=a_i\phi_i/\phi_{i+1}
 \tag{G8}
\]

therefore recovers all rates uniquely. The orientation is fixed by the positive-affinity branch; the negative-affinity branch is not an unreported ambiguity. For `n=3`, the two path matrices have size two and `C_{01}` is linear, so the same argument applies without alteration. ∎

**Regularity scope.** The operations in Lemma G2 are rational operations with positive denominators on the image of true positive-rate data. Taking positive square roots and a Perron eigenvector on a simple positive branch are locally analytic operations. Hence this reconstruction has a locally analytic inverse on the realizable-data image, even at closed internal gaps. This is a local exact-parameter statement. It does not assert a global noise constant, behavior uniformly at vanishing rates or affinity, or a sample-complexity bound.

**Finite clock implementation.** The same polynomial information can be acquired without preserving occupations by four timing-law settings: baseline, phase-zero clock multiplied by a known `c_0 != 1`, phase-one clock multiplied by a known `c_1 != 1`, and both multipliers together. Each phase clock multiplies both rates *leaving that phase*. Writing `delta_i=c_i^{-1}-1`, factor the row multipliers out of the determinant to obtain

\[
 \frac{P_{c_0,c_1}(s)}{c_0c_1}
 =P(s)+s\delta_0 C_0(s)+s\delta_1 C_1(s)
   +s^2\delta_0\delta_1C_{01}(s).
 \tag{G9}
\]

The single-clock settings give the two linear terms; the joint setting then supplies the mixed term. Clock changes leave `rho` unchanged, and they preserve strict positivity for every positive multiplier.

## G.5. One marker, and all amplitudes of one clock, are insufficient

Let `pi` be the stationary distribution of `L`. Define its stationary time reversal `L^*=diag(pi)^{-1} L^T diag(pi)`. Reflect phase labels by `i -> -i` after this reversal. The resulting positive-affinity ring has rates

\[
 \widetilde u_i=\frac{\pi_{-i-1}u_{-i-1}}{\pi_{-i}},
 \qquad
 \widetilde w_i=\frac{\pi_{-i}w_{-i-1}}{\pi_{-i-1}}.
 \tag{G10}
\]

**Theorem G4 (sharp worst-case occupation-marker count).** One known phase occupation marker does not suffice for full labeled-rate identification, even if its entire joint law with `T` is known exactly. Two adjacent markers are sufficient by Theorem G3. Thus two is the minimum marker count for universal identification in this specified aggregate-observation model.

**Proof.** Stationary reversal and reflection preserve the generator characteristic polynomial. Multiplication of (G10) around the cycle gives `tilde U=U` and `tilde V=V`, since the stationary factors telescope. The reflection fixes phase zero, and transpose plus diagonal similarity preserves its principal minor. Hence the original and transformed models have equal `P,U,V,C_0`. By Theorem G1 their joint laws of `(T,O_0)` coincide.

There are models for which the two arrays are different. A fully rational example is

\[
 (u_0,u_1,u_2)=(2,3,5),\qquad (w_0,w_1,w_2)=(1,1,1),
 \qquad \pi=(21,13,10)/44.
\]

The transformed array is

\[
 \widetilde u=(50/21,39/10,42/13),
 \qquad \widetilde w=(21/10,10/13,13/21).
 \tag{G11}
\]

Both have `U=30,V=1`,

\[
 P=s^3+13s^2+44s,\qquad C_0=s^2+10s+21,
\]

but their labeled rates differ. No estimator receiving only this joint aggregate distribution can distinguish them. Since zero markers cannot give more information than one marker, and Theorem G3 gives a universally sufficient two-marker design, the worst-case threshold is two. ∎

The one-marker failure is not restricted to three stages. For every `n >= 3`, take the periodic Jacobi array `a_i=1`, `b_1=-4`, and `b_i=-3` at all other phases. Its spectrum is at most `-1`, by the elementary row-sum quadratic-form bound. The existing inverse Doob correspondence therefore produces a positive-affinity positive-rate model. Reflection about zero moves the exceptional diagonal from phase one to phase `n-1`, so the reflected array is distinct. The same argument gives a different positive-affinity model with identical one-marker data. Thus the two-marker worst-case count holds for each fixed `n >= 3` as well.

The reflection mechanism is an established spectral ambiguity [GT98]; the assertion proved here is its realization as identical *whole stopped aggregate probability laws* in the original positive-affinity model. No claim is made that two arbitrary nonadjacent markers always work. For example, on an even cycle the reflection can fix two opposite marked phases simultaneously.

**Corollary G5 (one clock is insufficient at every amplitude).** Knowing the unmarked timing law after *every* positive rescaling of both outgoing rates at phase zero still does not identify all rates in general.

**Proof.** Under such a rescaling by `c`, jump probabilities are unchanged and only holding times at phase zero change by the factor `1/c`. Coupling the same jump sequence and exponential clocks gives

\[
 T^{(c)}=T+(c^{-1}-1)O_0.
 \tag{G12}
\]

The right side is positive also when `c>1`, because `0 <= O_0 <= T`. Thus the two models in (G11), which have the same joint aggregate law, have the same `T^{(c)}` law for every `c>0`. Equivalently, direct row multilinearity gives `P_c=cP+(1-c)sC_0`, and their invariant triples remain equal for every `c`. ∎

## G.6. Three timing laws from two interventions at one phase

Two distinct kinds of perturbation at one marked phase recover information that arbitrary amplitudes of a single clock cannot.

Use three experimental settings on the same labeled ring:

1. its baseline rates;
2. both outgoing rates at phase zero multiplied by a known `c>0`, `c != 1`;
3. only the forward outgoing rate `u_0` multiplied by a known `d>1`.

Only the distribution of the same net-cycle completion time is retained in each setting. The inequality `d>1` ensures positive affinity without knowing it in advance. These are finite interventions, not infinitesimal derivatives.

**Theorem G6 (single-phase hybrid intervention).** The three timing laws in this design identify every labeled rate, for every strictly positive model in the stated class. There is no generic-position or gap-separation condition.

**Proof.** The existing timing-law reconstruction identifies `P,U,V` in the baseline, `P_c` in setting two, and `P_d` in setting three. The invariants must obey `U_c=cU,V_c=cV,U_d=dU,V_d=V`.

Clock row multilinearity gives

\[
 C_0(s)=\frac{P_c(s)-cP(s)}{(1-c)s}.
 \tag{G13}
\]

The apparent division by `s` is exact polynomial division; the numerator has zero constant coefficient.

Changing `u_0` changes just row zero of `sI-L`. Thus its determinant is affine in this rate, and

\[
 F(s):=\frac{P_d(s)-P(s)}{d-1}
 =u_0\{C_0(s)-K(s)\},
 \quad K(s)=\operatorname{adj}(sI-L)_{1,0}.
 \tag{G14}
\]

Since `C_0` is monic of degree `n-1` and `K` has degree `n-2`, the coefficient of `s^{n-1}` in `F` is exactly `u_0>0`. Hence `u_0` and then `K=C_0-F/u_0` are known.

For the simple ring, the cofactor in (G14) has the exact two-path expansion

\[
 K(s)=w_0 C_{01}(s)+\prod_{j=1}^{n-1}u_j
     =w_0 C_{01}(s)+U/u_0.
 \tag{G15}
\]

For completeness, expand the cofactor as a determinant with one row and one column removed, or equivalently append a formal edge from zero to one and inspect the permutation cycle containing that edge. The remainder of that cycle is a simple directed path from one to zero. On a simple cycle graph there are exactly two such paths: the one-edge backward path of weight `w_0`, whose unused vertices contribute the determinant after deleting zero and one; and the forward path `1,2,...,n-1,0`, of weight `u_1...u_{n-1}`, which uses every remaining vertex. Permutation signs cancel the signs of the off-diagonal entries on each such path. This proves (G15). For `n=3` the same two paths are distinct and the minor is linear; no two-state parallel-edge convention is used.

The leading coefficient of `K` is `w_0>0`. Therefore

\[
 C_{01}(s)=\frac{K(s)-U/u_0}{w_0}
 \tag{G16}
\]

is known. Lemma G2 applied to `(C_0,C_{01})` gives `lambda_1,...,lambda_{n-1}` and `a_1^2,...,a_{n-2}^2`. Starting from the recovered `w_0`, use

\[
 u_j=\lambda_j-w_{j-1},\qquad
 w_j=a_j^2/u_j\quad (1\le j\le n-2),
 \qquad u_{n-1}=\lambda_{n-1}-w_{n-2}.
 \tag{G17}
\]

Every difference and denominator is strictly positive because the input is generated by the actual positive model, and the induction recovers its entries exactly. The coefficient of `s^{n-1}` in `P` is `sum_i lambda_i`; thus

\[
 \lambda_0=[s^{n-1}]P-\sum_{j=1}^{n-1}\lambda_j,
 \qquad w_{n-1}=\lambda_0-u_0>0.
 \tag{G18}
\]

All rates have been recovered by specified algebraic operations. Their products reproduce the already known `U,V`. This proves uniqueness. ∎

The proof supplies a rational inverse from polynomial coefficients: no inverse-spectral existence theorem or eigenvalue calculation is needed for this hybrid scheme. On any fixed positive model its inverse is analytic, because all divisors displayed in the algorithm are nonzero. For arbitrary noisy or incompatible data the intermediate signs may fail; this theorem does not replace a validation or statistical procedure for such inputs.

**Finite exact moments.** If `n` is known, `n+1` baseline moments identify `rho,U,V,P`. The clock setting has known ratio `rho`, and the forward setting has known ratio `rho/d`. Moreover, their forward products are already known to be `cU` and `dU`. The first `n-1` moments in each setting determine normalized polynomial coefficients of orders one through `n-1` by the known-ratio recurrence; the degree-`n` coefficients are the already known reciprocals `1/(cU)` and `1/(dU)`. Thus both monic polynomials are recovered. A total of `3n-1` exact scalar moments is therefore a sufficient finite-data implementation of Theorem G6. This is an upper bound; neither this scalar count nor the number three of arbitrary intervention settings is claimed minimal. If only `n<=M` is known, use `M+1` baseline moments, recover `n`, then take `n-1` moments in each new setting.

## G.7. Scope, prior results, and remaining questions

The two-marker result treats a specific compressed observation protocol. It does not supersede visible-transition or time-ordered partial-observation inference, and it does not claim that adjacent-state spectral uniqueness is new. The single-phase intervention theorem distinguishes two perturbation directions; it does not contradict the one-clock impossibility. The explicit reflection pair proves equality of full probability laws, whereas the older adversarial Laplace-jet result proves only equality on specified finitely many observations. These are different statements.

The direct generator-inference comparison is as follows. The observations described in [XYD13, XZD24, XD25] include state-specific arrival/departure information and sojourn/hitting distributions. The general coarse-grained-path sufficient-statistic method of [WJ25] also treats parameter recovery and cyclic examples. Here the retained per-record observation is only the three-dimensional vector `(T,O_0,O_1)`; internal visit order and individual sojourns are discarded. The proof establishes identification from that particular compressed experiment. It does not establish statistical sufficiency, absence of Fisher-information loss, or a practical accuracy advantage over the richer paths. Independently, Theorem G6 retains only one scalar duration per run in three fixed local-intervention settings. Existing first-passage response inference [KR26] is a necessary methodological predecessor; no novelty is assigned to perturbation-based inference itself.

No result in G1–G6 removes the assumption of positive affinity, strict positivity of all rates, known cyclic labeling, or the exact net-period stopping rule. Theorems G3 and G6 do include closed internal gaps, uniform rates, and `n=3`. The baseline law determines the ring size within this model when a complete law is supplied; no identification of arbitrary hidden-network size is implied. A finite observation-design optimization and sharp finite-sample constants for microscopic-rate recovery remain open.

The accompanying exact program checks determinant, cofactor, continued-fraction and rational-rate reconstruction identities on finite families and checks the rational indistinguishable pair. These finite checks are diagnostics, not the proofs of the quantified theorems.

# Scope, limitations, and verification

The structural and intervention conclusions are exact identification statements within the positive, time-independent nearest-neighbor ring model. Branches, parallel hidden channels, non-Markov holding times, unknown labeling, intervention leakage, and different stopping rules require new analysis. They are not covered by simply fitting a timing polynomial. The equilibrium endpoint used for statistical limits is not silently inserted into the strict negative-spectrum structural inverse theorem.

The bounded-transform construction gives uniform invariant estimation on a specified compact class. It does not make closed-gap membership testing robust to arbitrary noise, nor does it provide uniformly reliable exact stage detection. Exact finite-data feasibility is compatible with unrestricted non-ring timing laws agreeing on all observed data; Theorem K1 displays that limitation. Statistical guarantees for individual-rate reconstruction under the occupation or intervention protocols, optimal intervention selection, and sharp finite-sample constants remain open.

Completed passages and a fixed physical-time horizon have different losses and acquisition costs. At $A=0$, passage time is finite almost surely but has infinite mean. The $N^2$ stalling scale is a quantile/distributional scale, not a finite expected completion time. For positive $A$, $\mathbb ES_N=NC/[2\sinh(A/2)]$. These facts and the fixed-horizon upper and lower bounds preclude interpreting the $N^{-1}$ local affinity scale as a faster physical-time estimation rate.

The lower bounds are order comparisons on true finite positive-rate subfamilies. They do not identify a global minimax constant for every nuisance class. The normal risk constant $2$ and the critical risk limit concern the stated estimator and asymptotic regimes. The fixed-root likelihood limit is not a theorem of full asymptotic experiment equivalence with arbitrary unknown nuisance.

The exact-reconstruction and cofactor diagnostics cover rational models of several stage counts, including repeated periods and closed gaps. Critical-law quadrature diagnostics cover homogeneous and nonhomogeneous finite rings, negative inverse moments, and exact Hellinger affinities. Their roles are to check algebraic implementations and asymptotic formulas; none replaces the quantified proofs or establishes an empirical advantage on experimental data.

## Additional source-access boundary

The source search includes recent abstract-only neighbors on arbitrary-strength first-passage responses (Bao–Liang, arXiv:2608.11202) and fixed-time state-occupation laws (Pemmasani, arXiv:2611.14587). Their primary indexed abstracts were available, but full texts could not be inspected. They are retained as access-limited leads, not treated as proven non-collisions or as published flagship benchmarks. The observation in the latter is reported as state occupation at a deterministic horizon, whereas G1–G6 use a stopping time at positive net winding and a specified compressed record. This difference does not replace a full-text priority comparison. The published kinetic-inference and classical inverse-Gaussian neighbors discussed above remain essential deductions from the novelty claim.

The current/record fluctuation relationship itself is also established background. Garilli and Frezzato [GF25] treat the relation between precision of integrated currents and transition recurrence times. Raghu and Neri [RN25] study effective affinities for generic currents and their first-passage and Gaussian connections. Their inspected statements do not supply the particular unknown-microscopic-nuisance risk bounds proved here. A more recent Garilli preprint [G26] reports a general record-time/current precision equivalence in its official indexed abstract. Its primary full text was not accessible, so only that abstract-level scope is used and no theorem-level non-overlap certification is claimed. The new statistical claim rests on explicit estimators, uniform actual risks, and matching lower bounds for the experiments defined in S0 and B1, rather than a new general current/record identity.

## Earlier inference and dynamical-equivalence context

## 9.1. Existing inference methods

Bauer and Cornu [BC14] establish cycle-affinity first-passage relations, including the relation between positive and negative winding passages. Phase-independent cycle-passage laws and affinity inference from two directions are therefore prior ingredients. The observation retained here is one positive whole-cycle law, or only finitely many of its moments.

Bruderer et al. [B14] develop the characteristic-polynomial approach to inverse counting statistics. Their single counted-transition setup reconstructs a general finite-system polynomial from finitely many long-time cumulants, with exceptional singular cases. Stegmann and Koenig [SK17] extend this approach using generalized factorial cumulants and more general nonnegative counting increments. Consequently, finite-cumulant characteristic-polynomial reconstruction itself is not the proposed novelty here. The exact sparse identity (1.10), its universal leading-moment formula, and the positive-rate matching obstruction must be assessed as a specific refinement of that program.

The PRX studies of van der Meer, Ertel, and Seifert [MES22] and Harunari et al. [HDPR22] infer thermodynamic and topological properties from visible-transition sequences and direction-labeled waiting-time laws. Their unicyclic conclusions recover exact affinity or dissipation from data that include directional information. This manuscript fixes a different retained statistic. It does not claim that collecting net-cycle record times is experimentally easier than collecting those transition statistics.

Gingrich and Horowitz [GH17] connect large-deviation current fluctuations and first-passage fluctuations. The finite-cycle identity used here is exact at a one-period threshold, and the sufficiency proof does not rely on a large-threshold approximation. The distinction should not obscure the common current/passage inversion mechanism.

## 9.2. Dynamical equivalence and integrable systems

Verley [V22, equation (21)] defines dynamical-equivalence classes using proportional symmetric edge factors and escape rates. In the present simple ring those root data are precisely $a_i$ and $-b_i$. The nontrivial curves in Section 8 keep their discriminant fixed while changing these root data; fixed trace rules out a common rescaling. The observation-equivalence fiber addressed here therefore contains deformations beyond holding the root operator fixed. This is a comparison of explicit hypotheses, not a claim that previous work sought or excluded this larger classification.

Andrieux [A24, Section I, equations (4)-(8)] treats discrete-time rings using proportional Hadamard products $P\circ P^T$. Affinity varies along those equivalence curves. That observation differs from the present fiber, on which the full passage law and affinity are fixed.

The global torus and polynomial-admissibility results are classical Jacobi theory, and the Volterra/Toda flow is a classical integrable system. Their mathematical proofs are not new contributions of this manuscript. The positive-Bloch map, the exact relationship to the specified observed law, and the realizability and information conclusions are the reductions that connect those results to the inverse timing problem.

## Classical dependencies and access limits

The probabilistic transform reduction, the finite-moment reconstruction, the full-rank positive-rate lower-bound construction, the inverse Doob correspondence, the explicit global rate flow, and the direct uniform-rate uniqueness proof are supplied in this manuscript.

Two specialized results are imported with their complete statements and conventions: C1, the periodic Jacobi discriminant characterization, and C2, the isospectral-torus theorem. In Theorem 6.2 all C1 hypotheses are checked explicitly: degree, positive leading coefficient, distinct alternating critical points, and negative spectral location. In Theorem 7.2 the full C2 torus remains inside the inverse-Doob domain because its common spectrum is negative. Closed gaps are included through non-strict critical-value inequalities, and each open gap contributes one circle.

Standard foundational inputs are the strong Markov property, the ergodic theorem for finite-state continuous-time chains, the inverse function theorem, finite-dimensional Perron-Frobenius theory for irreducible Metzler matrices, simple-eigenvalue perturbation, ordinary differential-equation existence and extension, and the Floquet decomposition of a bounded periodic Jacobi operator. Any later formal treatment must use genuine proved interfaces for these results. A mathematical citation is not a completed formalization.

Source-access limitation: the original Ferguson PDF was not directly inspectable in this session because its publisher endpoint returned HTTP403. The accessible inverse-existence statements and their normalization were checked directly in [EY12] and [E16]; those are the inspected supporting accounts used here. The global torus statement was read directly in [DKS10, Sections 2.12-2.14]. This access distinction is retained so the source record does not imply that an unread original proof was checked.

Independent symbolic and numerical diagnostics may accompany this manuscript. They are not used as substitutes for any proof above.

# References

**[BC14]** M. Bauer and F. Cornu, *Affinity and Fluctuations in a Mesoscopic Noria*, Journal of Statistical Physics **155** (2014), 703-736. DOI: [https://doi.org/10.1007/s10955-014-0969-z](https://doi.org/10.1007/s10955-014-0969-z). Primary preprint: [https://arxiv.org/abs/1402.2422](https://arxiv.org/abs/1402.2422).

**[B14]** M. Bruderer, L. D. Contreras-Pulido, M. Thaller, L. Sironi, D. Obreschkow, and M. B. Plenio, *Inverse counting statistics for stochastic and open quantum systems: the characteristic polynomial approach*, New Journal of Physics **16** (2014), 033030. DOI: [https://doi.org/10.1088/1367-2630/16/3/033030](https://doi.org/10.1088/1367-2630/16/3/033030). Primary full text: [https://arxiv.org/pdf/1311.2673](https://arxiv.org/pdf/1311.2673).

**[SK17]** P. Stegmann and J. Koenig, *Inverse counting statistics based on generalized factorial cumulants*, New Journal of Physics **19** (2017), 023018. DOI: [https://doi.org/10.1088/1367-2630/aa5a70](https://doi.org/10.1088/1367-2630/aa5a70). Primary full text: [https://arxiv.org/pdf/1611.02043](https://arxiv.org/pdf/1611.02043).

**[MES22]** J. van der Meer, B. Ertel, and U. Seifert, *Thermodynamic Inference in Partially Accessible Markov Networks: A Unifying Perspective from Transition-Based Waiting Time Distributions*, Physical Review X **12** (2022), 031025. DOI: [https://doi.org/10.1103/PhysRevX.12.031025](https://doi.org/10.1103/PhysRevX.12.031025).

**[HDPR22]** P. E. Harunari, A. Dutta, M. Polettini, and E. Roldan, *What to Learn from a Few Visible Transitions' Statistics?*, Physical Review X **12** (2022), 041026. DOI: [https://doi.org/10.1103/PhysRevX.12.041026](https://doi.org/10.1103/PhysRevX.12.041026).

**[GH17]** T. R. Gingrich and J. M. Horowitz, *Fundamental Bounds on First Passage Time Fluctuations for Currents*, Physical Review Letters **119** (2017), 170601. DOI: [https://doi.org/10.1103/PhysRevLett.119.170601](https://doi.org/10.1103/PhysRevLett.119.170601). Author PDF: [https://gingrich.chem.northwestern.edu/papers/PhysRevLett.119.170601.pdf](https://gingrich.chem.northwestern.edu/papers/PhysRevLett.119.170601.pdf).

**[V22]** G. Verley, *Dynamical equivalence classes for Markov jump processes*, Journal of Statistical Mechanics: Theory and Experiment (2022), 023211. DOI: [https://doi.org/10.1088/1742-5468/ac4981](https://doi.org/10.1088/1742-5468/ac4981). Author PDF: [https://pperso.ijclab.in2p3.fr/page_perso/Verley/Papers/Verley2022vol2022.pdf](https://pperso.ijclab.in2p3.fr/page_perso/Verley/Papers/Verley2022vol2022.pdf).

**[A24]** D. Andrieux, *Revealing hidden structures and symmetries in nonequilibrium transport*, arXiv:2401.14496v2 (2024). Primary preprint: [https://arxiv.org/pdf/2401.14496](https://arxiv.org/pdf/2401.14496).

**[F80]** W. E. Ferguson Jr., *The construction of Jacobi and periodic Jacobi matrices with prescribed spectra*, Mathematics of Computation **35** (1980), 1203-1220. DOI: [https://doi.org/10.1090/S0025-5718-1980-0583498-3](https://doi.org/10.1090/S0025-5718-1980-0583498-3). Theorem 4.2 uses the half-discriminant normalization.

**[EY12]** A. Eremenko and P. Yuditskii, *Comb functions*, Contemporary Mathematics **578** (2012), 99-118. DOI: [https://doi.org/10.1090/conm/578/11472](https://doi.org/10.1090/conm/578/11472). Author PDF: [https://www.math.purdue.edu/~eremenko/dvi/combs2.pdf](https://www.math.purdue.edu/~eremenko/dvi/combs2.pdf). Relevant passage: Section 1, Example 2, author-PDF pp. 3-4.

**[E16]** B. Eichinger, *Periodic GMP Matrices*, SIGMA **12** (2016), 066. DOI: [https://doi.org/10.3842/SIGMA.2016.066](https://doi.org/10.3842/SIGMA.2016.066). Primary full text: [https://arxiv.org/pdf/1601.07303](https://arxiv.org/pdf/1601.07303). Relevant periodic-Jacobi discussion: Section 1, pp. 2-3.

**[DKS10]** D. Damanik, R. Killip, and B. Simon, *Perturbations of orthogonal polynomials with periodic recursion coefficients*, Annals of Mathematics **171** (2010), 1931-2010. DOI: [https://doi.org/10.4007/annals.2010.171.1931](https://doi.org/10.4007/annals.2010.171.1931). Official PDF: [https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p11-p.pdf](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p11-p.pdf). Relevant isospectral-torus statement: Sections 2.12-2.14, printed pp. 1946-1947.

**[T00]** G. Teschl, *Jacobi Operators and Completely Integrable Nonlinear Lattices*, Mathematical Surveys and Monographs **72**, American Mathematical Society, 2000. Authorized author PDF: [https://www.mat.univie.ac.at/~gerald/ftp/book-jac/jacop.pdf](https://www.mat.univie.ac.at/~gerald/ftp/book-jac/jacop.pdf).

**[DRK12]** R. del Rio and M. Kudryavtsev, *Inverse problems for Jacobi operators I: interior mass-spring perturbations in finite systems*, Inverse Problems **28** (2012), 055007. DOI: [https://doi.org/10.1088/0266-5611/28/5/055007](https://doi.org/10.1088/0266-5611/28/5/055007). Primary author text: [https://arxiv.org/pdf/1106.1691](https://arxiv.org/pdf/1106.1691). Finite local perturbations, Green-function recovery, and associated ambiguity are established ingredients.

Statistical references and the explicit distinction between the classical Brownian and the present finite-ring experiment are listed in S7. Geometry references below identify their actually inspected material; full-text limitations are not endorsements of uninspected proofs.

- **[GT98]** G. Teschl, *Trace Formulas and Inverse Spectral Theory for Jacobi Operators*, Communications in Mathematical Physics **196** (1998), 175–202. DOI: https://doi.org/10.1007/s002200050419. Author text: https://www.mat.univie.ac.at/~gerald/ftp/articles/TraceJac.pdf. Local Green-function uniqueness and single-site reflection are existing results.
- **[GKM02]** F. Gesztesy, A. Kiselev, K. A. Makarov, *Uniqueness Results for Matrix-Valued Schrödinger, Jacobi, and Dirac-Type Operators*, Mathematische Nachrichten **239–240** (2002), 103–145. Primary preprint: https://arxiv.org/abs/math/0004120. Theorem 4.6 is the relevant matrix-valued Jacobi comparison.
- **[XYD13]** Xu Yan Xiang, Xiang Qun Yang, Ying Chun Deng, *Identifying Q-Matrix of Cyclic Markov Chain*, Acta Mathematica Sinica, Chinese Series **56** (2013), 735–750. DOI: https://doi.org/10.12386/A2013sxxb0073. The original publisher abstract and metadata were checked; the original full proof was not retrieved. The authors' later account below supplies accessible technical scope.
- **[XZD24]** Xuyan Xiang, Jieming Zhou, Yingchun Deng, Xiangqun Yang, *Identifying the generator matrix of a stationary Markov chain using partially observable data*, Chaos **34** (2024), 023132. DOI: https://doi.org/10.1063/5.0156458. Publisher metadata and the author abstract were checked; the original full proof was not retrieved.
- **[XD25]** Xuyan Xiang, Yingchun Deng, *Parameter estimation for stationary Markovian systems based on partially observable information*, Scientia Sinica Mathematica **55** (2025), 1527–1548. DOI: https://doi.org/10.1360/SSM-2024-0260. Official authors' full account: https://files.sciengine.com/pdfs/1674-7216/A1C187E8E40245FC8A7DC6EE7AAE2C9D.pdf. Sections 3.1–3.6 and the ring reconstruction discussion were independently inspected for this comparison; this is not a claim that every original-paper proof was re-audited.
- **[WJ25]** Bingjie Wu, Chen Jia, *Parameter Inference and Nonequilibrium Identification for Markov Networks Based on Coarse-Grained Observations*, Physical Review Letters **134** (2025), 087103. DOI: https://doi.org/10.1103/PhysRevLett.134.087103. Primary author text: https://arxiv.org/pdf/2406.19586. The general coarse-grained-path framework, cyclic example and numerical inference discussion were independently inspected; its supplemental uniqueness proofs were not fully audited here.
- **[KR26]** T. D. Keidar and S. Reuveni, *Universal linear response of first-passage kinetics: A framework for prediction and inference*, Physical Review Research **8** (2026), 023135. DOI: https://doi.org/10.1103/c7wy-ddrc. Existing first-passage response and inference ideas must be credited; the present scheme concerns finite, known local rate interventions and full microscopic identification in the ring class.


**[RN25]** A. Raghu and I. Neri, *Effective Affinity for Generic Currents in Markov Processes*, Journal of Statistical Physics **192** (2025), 50. DOI: [https://doi.org/10.1007/s10955-025-03433-w](https://doi.org/10.1007/s10955-025-03433-w). Publisher version in the authors' institutional repository: [https://kclpure.kcl.ac.uk/ws/portalfiles/portal/335880384/s10955-025-03433-w.pdf](https://kclpure.kcl.ac.uk/ws/portalfiles/portal/335880384/s10955-025-03433-w.pdf). The model, first-passage discussion, and Gaussian comparison were inspected; no complete re-audit of every appendix proof is asserted.

**[GF25]** A. Garilli and D. Frezzato, *Interrelation between precisions on integrated currents and on recurrence times in Markov jump processes*, Physical Review E **112** (2025), 044141. DOI: [https://doi.org/10.1103/27gn-7w5d](https://doi.org/10.1103/27gn-7w5d). Author accepted manuscript: [https://arxiv.org/pdf/2510.23439](https://arxiv.org/pdf/2510.23439). Its abstract and stated current/recurrence scope were inspected; it is credited as background, not used as an unproved premise of a new theorem.

**[G26]** A. Garilli, *Exact asymptotic equivalence between precisions of record-times and integrated currents*, arXiv:2609.09479 (2026). Primary indexed abstract: [https://arxiv.org/abs/2609.09479](https://arxiv.org/abs/2609.09479). The official indexed abstract was retrieved; direct primary full-text retrieval was unavailable. This is an access-limited preprint comparison, not a published flagship benchmark or a certified non-collision.
