# Complete chemical-probe data and the limits of kinetic inference

## Abstract

Static chemical-probe ranges describe which chemical potentials can be attained when positive kinetic prefactors are varied. They do not specify how a particular autonomous mechanism returns to a steady state. We study this distinction while holding fixed considerably more than scalar probes: stoichiometric increments, chemostat affinities, the complete positive steady-state attainable set, a positive target composition, and directional steady reaction flows. The unobserved variable is the allocation of common catalysts to reaction complexes.

For an arbitrary reversible integer mass-action network with a strictly positive conservation law, we prove an exact finite Taylor-jet realization criterion. Every prescribed finite tangent jet at the target is attainable by positive autonomous catalytic lifts if and only if the reaction directions carrying nonzero net target flow span the stoichiometric tangent space. Every compact family of target jets can be realized on one fixed finite lifted network by a positive affine family of rate constants, with the original directional flows preserved after aggregation. Separately, any selected pair of jets admits two mechanisms with identical corresponding microscopic directional flows and identical reaction-order distributions. The common microscopic observation record in this last statement is constructed for the selected pair; it is not fixed in advance for all jets.

With a fixed catalytic degree q and fixed resolved directional flows, the uncertainty set is finite at the level of single integer complexes. Its exact worst derivative norm and directional Fisher quadratic form are nevertheless attained by pure-species catalysts. For a connected monomolecular internal baseline, we obtain the exact common-Fisher-contraction threshold q K<1 for the entire allowed class. The data-dependent constant K has a finite formula using activity-weighted effective resistances and signed current divergences. An entropy-based upper bound on K yields a transferable sufficient certificate, with a near-equilibrium constant and a finite-force two-channel threshold that are attained by explicit reversible mechanisms. Finally, four distinct cubic internal reactions give two globally contracting networks with the same microscopic target flows, rate constants, bounded rate contrast, activity and entropy production, but arbitrarily different optimal global contraction rates. We provide exact hitting times and explain why the rate ratio does not imply an unbounded delay at fixed nonzero tolerance.

The earlier static attainability, connected-module, finite-core, finite-contrast, and allocation-optimization results are retained in full. The new conclusions do not require that convexification discard information: the paired mechanisms have the same complete positive attainable set itself. They concern deterministic autonomous mass-action dynamics and do not assert equality of stochastic fluctuations, stationary intervention responses, or thermodynamic observables along entire trajectories.

## 1. The inverse problem and its two data levels

Let a reversible internal reaction have increment s_e and fixed affinity function a_e(x). Multiplying both directional rates by the same positive concentration function leaves s_e and a_e unchanged. At a positive state it also preserves the set of steady-state equations attainable by varying independent positive prefactors, because the multiplication can be absorbed into those prefactors at that state. We ask what additional local dynamical information becomes available when directional target flows and a molecularity restriction are supplied.

The scientific issue is an exact realizability and inference question. Treating elasticities as freely adjustable real numbers can overestimate what ordinary integer mass-action chemistry permits. Conversely, proving one stable and one unstable example gives no complete certificate for all mechanisms compatible with measured data. The results below supply both a realizability theorem and a complete common-metric certificate for a defined finite-degree class.

| Observation level | Fixed information | Remaining freedom | Exact conclusion |
| --- | --- | --- | --- |
| Original-channel aggregate flows | Original increments and affinities, complete attainable geometry, target, both directional flows of every original channel; a finite lifted network is then chosen | Positive clone weights, subject to the directional aggregate constraints | Any prescribed compact set of finite jets is realized on one fixed network when driven rank is full |
| Resolved-flow comparison for a selected pair | A common finite list of increments, affinities, reaction orders and both target flows per expanded label | Allocation of the integer common catalysts | Any selected pair of finite jets can have one identical resolved observation record, chosen for that pair |
| Fixed resolved data and fixed catalytic degree q | Species, base reaction increments/affinities, target, directional flows, degree and number of resolved labels | A finite list of possible integer catalyst allocations | Exact worst derivative norm and Fisher quadratic form; for a connected monomolecular baseline, common strict Fisher contraction holds exactly when q K<1 |
| Fully specified complexes | The preceding data and every actual reactant/product complex | No kinetic derivative ambiguity in ordinary mass action at the target | The directional flows determine rate constants and all derivatives |

In all rows, the attainable geometry is the union over independently varied positive prefactors, not the equilibrium set of one fixed parameter vector. Knowing all constant-force probe endpoints is weaker than knowing that full geometry; the paired constructions preserve the stronger object. Neither object is a complete map of labelled perturbations of rate constants to stationary responses.

## 2. Main results

### 2.1 Exact implementation of local dynamical freedom

The finite-jet theorem specifies the exact rank obstruction, preserves the physical reaction increments and reversible ratios, uses no new internal species, and compiles the required local multipliers into positive polynomials with ordinary integer exponents. Positivity is achieved on the entire conserved mass simplex before applying classical homogeneous degree elevation. This prevents the proof from silently replacing mass action with arbitrary signed feedback or fractional-order kinetics. Its compact-family version gives one fixed network and an affine positive parameter section, which is stronger than reconstructing a different network independently for each jet.

The degree and clone count can grow with the chosen target family. This cost is material. No uniform molecularity or synthesis-cost claim is made for the unrestricted realization theorem. At detailed balance every net channel current vanishes, and the target Jacobian is exactly rigid under all normalized common-catalyst modifications. Full driven rank, rather than merely positive dissipation, is required for universal tangent dynamics.

### 2.2 An exact finite-resource certificate from resolved stationary data

For the finite-degree problem let A_e=f_e+b_e, j_e=f_e-b_e, and L_A=S diag(A_e)S^T. For a connected monomolecular internal graph with at least two species, define

$$
\mathcal K=\max_{w\;\mathrm{nonconstant}}
\frac{(\max_i w_i-\min_i w_i)\sum_e|j_e|\,|s_e^Tw|}
     {w^TL_Aw}.
$$

Then all degree-q common-catalyst allocations strictly dissipate the target Fisher quadratic form if and only if q K<1. Equality is an attained zero direction; beyond it an actual integer allocation has a positive direction. A finite maximization over species pairs and channel signs computes K using L_A^+. Thus the criterion uses the measured resolved current geometry, rather than discarding it in a scalar entropy estimate. It is exact for the stated common-metric property. In higher dimension failure of common Fisher contraction does not by itself imply a positive-real-part eigenvalue.

The readily measured total entropy production Sigma gives the weaker certificate

$$
q^2\Sigma R_{\max}<2,
\qquad
R_{\max}=\max_{i\ne k}(e_i-e_k)^TL_A^+(e_i-e_k).
$$

The proof explicitly uses the established current/activity/entropy inequality; the square-root entropy factor is not claimed as a new inequality. The new role of that estimate is as a projection of the exact mechanism-class criterion. A two-channel, two-species family saturates the refined finite-force criterion and approaches the constant 2 with actual integer degrees and genuine unstable eigenvalues. This supplies a realized boundary, not just a matrix perturbation estimate.

### 2.3 A bounded cubic example with exact global rates

The four-channel family uses X+Y=2, fixed chemostats F=7 and W=1, and fixed internal reaction degree three. For each $0\lt\delta\le1/4$, its fast and slow members have identical per-label rate multipliers, both directional target flows, and order distributions. Their common multiplier inventory is 2, multiplier contrast is at most 2, target activity is 16 and target entropy production is 12 log 7. No multiplier or target directional flow vanishes as delta tends to zero. In the scalar concentration coordinate t=(X-Y)/2, the systems are

$$
\dot t_{\rm fast}=-16t[(2-\delta)+b_\delta t^2],
\qquad
\dot t_{\rm slow}=-16t[\delta+b_\delta t^2],
\qquad b_\delta=(1-4\delta)/3\ge0.
$$

Both have a unique globally attracting positive equilibrium. Their optimal uniform exponential rates, pairwise Euclidean contraction rates and pairwise Fisher-Rao contraction rates are respectively 16(2-delta) and 16 delta. The ratio is unbounded. This conclusion is about mechanisms with identical resolved target measurements. It is not an optimization theorem over all rate allocations constrained only by total activity. It also does not imply an unbounded hitting-time ratio at a fixed positive tolerance: the exact hitting-time calculation exhibits the necessary precision dependence.

## 3. Relation to established results

The following results supply established tools and delimit the contribution of the present analysis.

- **Structural kinetic and thermokinetic modelling.** Steuer et al., PNAS 103 (2006), 11868–11873, [DOI 10.1073/pnas.0600013103](https://doi.org/10.1073/pnas.0600013103), separates measured steady-state quantities from local elasticities. Liebermeister's [Structural Thermokinetic Modelling, DOI 10.3390/metabo12050434](https://doi.org/10.3390/metabo12050434) incorporates thermodynamic constraints and kinetic derivative freedom. We do not claim that stationary fluxes first became insufficient to determine dynamics here. The finite-jet result instead gives an exact positive-integer reversible realization and identifies its rank obstruction and catalyst-degree cost.
- **Catalytic control.** Himeoka et al., Communications Physics (2026), [DOI 10.1038/s42005-026-02727-z](https://doi.org/10.1038/s42005-026-02727-z), relates local stabilizability to global controllability in catalytically controlled reaction systems. The author proof text [arXiv:2505.06834v3](https://arxiv.org/html/2505.06834v3) supplies detailed cone and feedback arguments. Common nonnegative rate multipliers and local feedback freedom are prior ideas. Our autonomous integer mechanism, exact finite jets, fixed-network compact family and resolved-flow pairing are additional restrictions and conclusions; global controllability is not asserted here.
- **Mass-action inverse realization.** Craciun et al., Mathematical Biosciences and Engineering 17 (2020), 862–892, [DOI 10.3934/mbe.2020046](https://doi.org/10.3934/mbe.2020046), studies realization with structural properties. Plesa, Nonlinear Dynamics 113 (2025), 31149–31173, [DOI 10.1007/s11071-025-11622-1](https://doi.org/10.1007/s11071-025-11622-1), realizes robust polynomial dynamical features in the same dimension with controlled degree increase. General mass-action expressivity is therefore not a novelty claim. The comparison here fixes the original reaction directions, reversible ratios and directional target flows and asks for exact finite coefficients.
- **Polynomial positivity.** Powers and Reznick, Journal of Pure and Applied Algebra 164 (2001), 221–229, [DOI 10.1016/S0022-4049(00)00155-9](https://doi.org/10.1016/S0022-4049(00)00155-9), develops effective Pólya bounds. Positive-coefficient degree elevation is a classical ingredient. A self-contained bound is proved to make the mass-action construction finite and auditable; it is not counted as new polynomial theory.
- **Thermodynamic current and speed bounds.** Yoshimura and Ito, Physical Review Letters 127 (2021), 160601, [DOI 10.1103/PhysRevLett.127.160601](https://doi.org/10.1103/PhysRevLett.127.160601), proves deterministic reaction-network uncertainty and speed limits. Its Eqs. (7)–(9) already contain the current/activity/entropy inequality used in our resource bound. Its trajectory and concentration-drift bounds and the present derivative-inference criterion are compatible. Our exact K keeps the resolved current geometry and classifies the common Fisher quadratic form over all admitted catalyst placements; the scalar entropy inequality is only a corollary of that classification.

- **Common Lyapunov functions and structural contraction.** Al-Radhawi and Angeli, IEEE CDC (2014), 3101–3106, [DOI 10.1109/CDC.2014.7039867](https://doi.org/10.1109/CDC.2014.7039867), develops a common-Lyapunov description of reaction-network uncertainty. Al-Radhawi, Angeli and Sontag, *A computational framework for a Lyapunov-enabled analysis of biochemical reaction networks*, PLoS Computational Biology **16** (2020), e1007681, [DOI 10.1371/journal.pcbi.1007681](https://doi.org/10.1371/journal.pcbi.1007681), develops structural and computational consequences. Their *On structural contraction of biological interaction networks*, [arXiv:2307.13678v4](https://arxiv.org/abs/2307.13678v4), 19 February 2026, [DOI 10.48550/arXiv.2307.13678](https://doi.org/10.48550/arXiv.2307.13678), treats structural nonexpansivity and contraction in polyhedral norms for monotone kinetic classes. Robustness over uncertain kinetics, finite extremal-matrix descriptions, common Lyapunov functions and logarithmic-norm contraction are therefore established ideas. Part R concerns a different specified class: measured directional target flows, bounded integer common catalysts and the frozen target Fisher metric. The exact radius and threshold are for that class, rather than a new general common-Lyapunov principle.
- **Effective resistance and signed Laplacians.** Zelazo and Bürger, *On the Definiteness of the Weighted Laplacian and its Connection to Effective Resistance*, IEEE CDC (2014), 2895–2900, [DOI 10.1109/CDC.2014.7039834](https://doi.org/10.1109/CDC.2014.7039834), establishes effective-resistance criteria for signed-Laplacian definiteness. In particular, Theorem III.3 bounds a single negative edge magnitude by the inverse effective resistance of the positive network. The resistance quotient, pseudoinverse reduction and exact matrix-definiteness threshold are established tools. The chemical content of Part R is the uncertainty set induced by normalized integer catalyst allocations and fixed directional flows, together with its exact reduction to the stated finite formula.
- **Chemical approximation and parameter families.** Dack, Qureshi, Ouldridge and Plesa, *Recurrent neural chemical reaction networks that approximate arbitrary dynamics*, Cell Systems **17** (2026), 101572, [DOI 10.1016/j.cels.2026.101572](https://doi.org/10.1016/j.cels.2026.101572), gives universal chemical approximation on compact sets over finite time intervals, using auxiliary fast chemical species. Dack, Plesa and Ouldridge, *Recurrent neural chemical reaction networks trained to switch dynamical behaviours through learned bifurcations*, Journal of the Royal Society Interface **23** (2026), 20260169, [DOI 10.1098/rsif.2026.0169](https://doi.org/10.1098/rsif.2026.0169), studies parameter-dependent dynamical behavior in a fixed reaction architecture. Chemical approximation and family realization are thus established subjects. Theorems J2, J4 and J5 instead assert exact finite jets without new internal species, retain prescribed reversible reaction increments and affinity ratios, and specify the distinct aggregate-flow and resolved-flow matching conclusions.
- **Thermodynamic network geometry.** Dal Cengio, Lecomte and Polettini, *Geometry of Nonequilibrium Reaction Networks*, Physical Review X **13** (2023), 021040, [DOI 10.1103/PhysRevX.13.021040](https://doi.org/10.1103/PhysRevX.13.021040), provides thermodynamic graph geometry and near-equilibrium relaxation/Hessian structure. Liang, De Los Rios and Busiello, *Thermodynamic Space of Chemical Reaction Networks*, Physical Review X **16** (2026), 041026, [DOI 10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5), develops thermodynamic constraints on stationary concentrations. The present comparison preserves the complete attainable steady-state set in Parts J–G; it does not dispute those necessary thermodynamic constraints or promote a local derivative statement to a global dynamical one.

### 3.1 Versions and scope of the comparisons

The source-specific comparisons above use the versions and passages listed here. A comparison based on selected passages does not exclude an unexamined theorem or establish global priority.

| Work | Version and material used | Limit of the comparison |
| --- | --- | --- |
| Al-Radhawi–Angeli (2014) | Original CDC publication metadata; expanded author manuscript dated 29 October 2017, §§3.2–3.3 and §6, including Theorems 2, 3, 15 and 16 | The expanded manuscript is not identified as a separate Systems & Control Letters publication |
| Al-Radhawi–Angeli–Sontag (2020) | Publisher HTML: rank-one cone and common-Lyapunov construction, structural-attractivity statements and computational methods | The comparison is with the stated kinetic-uncertainty class and inspected results |
| Al-Radhawi–Angeli–Sontag (2026 version) | Author manuscript arXiv:2307.13678v4, including kinetic assumptions, results and Lemma 3.7 with its proof | A preprint version is cited; no journal publication status is asserted |
| Zelazo–Bürger (2014) | Author full paper, §III, Theorems III.3–III.4 and their Schur-complement proofs; publication metadata verified against the institutional record | The comparison uses the theorem statements rather than the abstract's direction of the inequality |
| Dack et al., Cell Systems (2026) | Published 24-page article for the model and results; author version arXiv:2406.03456v2, Appendix A.1 for the theorem and proof | The version-specific approximation hypotheses are retained; the article is not treated as an exact constrained-jet theorem |
| Dack et al., Journal of the Royal Society Interface (2026) | Published DOI, volume and article metadata; author version arXiv:2602.02374v1, §3 and bifurcation examples | The final published proofs were not inspected; conclusions about the construction are limited to the author version |
| Dal Cengio–Lecomte–Polettini (2023) | Publisher PDF, §V.A, Eqs. (58)–(65) and Appendix C12 | The comparison concerns the inspected linear-response and graph-geometric statements |
| Liang–De Los Rios–Busiello (2026) | Published 27-page article: model, main stationary bounds and the stated exclusion of persistent oscillations from that analysis | Static thermodynamic bounds are treated as established; no incompatible global-dynamics claim is attributed to the source |

## 4. Organization, notation and mathematical scope

The proofs are organized into five parts: J, finite Taylor-jet realization; C, Jacobian allocation geometry and exact degree certificates; R, finite-resource robustness and entropy estimates; G, the four-channel global example; and B, static attainability and relaxation design. Section headings carry the part letter. Theorem and equation numbers remain local to their part: for example, equation (4.4) in Part R is distinct from an equation with the same number elsewhere. References within a part use its local numbering; references across parts name the part explicitly. Part B contains the complete static, finite-core, finite-contrast and allocation arguments. Every catalytic construction has positive rates, integer complexes, paired reversible directions and an explicit target normalization. Exact symbolic checks of low-dimensional polynomial identities and resource equalities supplement the proofs; they do not replace the general arguments.

The general network results concern finite local derivatives and, where specified, a frozen target metric. Global contraction-rate statements are confined to the explicitly solved one-dimensional family in Part G. Local Fisher contraction, Hurwitz stability, global attraction and fixed-tolerance hitting times are distinguished throughout.

---

## Part J. Finite Taylor-jet realization with fixed thermodynamic and steady-flow data

Classical polynomial positivity and local feedback freedom are ingredients of the construction. The result concerns their exact implementation under the chemical and observational constraints stated below.

### J.1 Model, permitted changes, and observations

There are N internal species, m reversible channels, and an internal stoichiometric matrix S with columns s_e=beta_e-alpha_e. The reactant and product vectors alpha_e,beta_e have nonnegative integer entries. Fixed chemostat factors are included in positive effective constants k_e^+,k_e^-:

    v_e(x)=k_e^+ x^alpha_e-k_e^- x^beta_e,
    f_0(x)=sum_e s_e v_e(x).

The constants' ratios are fixed. If the original channels obey local detailed balance with specified chemical potentials and chemostats, all transformations below preserve that local detailed-balance relation. Both directions of a channel are multiplied by the same positive concentration function. This is a mathematical mass-action realization result; high molecularity need not correspond to a physically elementary reaction.

Fix a strictly positive steady state x_*, let T=im S, and assume a strictly positive conservation vector c with c^T S=0. Set M=c^T x_*>0. The closed simplex H={x>=0:c^T x=M} is compact; the positive compatibility class is C=(x_*+T) intersect R_{>0}^N. There may be additional independent conservation laws. Define

    F_e=k_e^+ x_*^alpha_e>0,
    B_e=k_e^- x_*^beta_e>0,
    j_e=F_e-B_e,
    A_*=S diag(j_e),
    U=im A_*=span{s_e:j_e != 0} subset T.

Since x_* is steady, A_*1=sum_e s_e j_e=0. Gross activity and entropy production at this state are

    activity=sum_e(F_e+B_e),
    sigma=sum_e (F_e-B_e) log(F_e/B_e)>=0.

All rates and all derivatives below are in fixed concentration/time units. The comparison does not replace activity by a sum of rate constants with heterogeneous dimensions.

A permitted catalytic lift replaces channel e by finitely many reversible channels with reaction complexes alpha_e+gamma and beta_e+gamma, gamma in N_0^N, and constants a_{e,gamma}k_e^+, a_{e,gamma}k_e^- with a_{e,gamma}>0. Equivalently, the original net current is multiplied by

    C_e(x)=sum_gamma a_{e,gamma} x^gamma,
    C_e(x_*)=1.

The normalization preserves F_e and B_e after summing the clones of each original channel. A homogeneous degree-D lift uses only |gamma|=D. Its original channel's forward and reverse total internal reaction orders are respectively |alpha_e|+D and |beta_e|+D. Conservation, original reaction increments, chemostat increments, and fixed equilibrium-constant ratios remain unchanged.

Two observation levels must not be confused. At the aggregate level the measured directional flows are (F_e,B_e) for the original channels. At the resolved level each expanded clone has its own directional-flow measurement. A fixed finite list of resolved flows, fixed integer reaction orders, and fixed stoichiometry admits only finitely many assignments of integer complexes, hence only finitely many jets. The general realization theorem at a fixed network uses aggregate measurements. A separate pair-matching theorem below strengthens a pairwise comparison to resolved measurements; its common resolved flow list is constructed after the pair of target jets is selected.

### J.2 Classical positive-coefficient lemma, with a transparent finite bound

**Lemma J1 (Pólya degree elevation; classical).** Let q(y)=sum_{|beta|=d} q_beta y^beta be a homogeneous real polynomial strictly positive on the standard simplex Delta={y>=0:sum y_i=1}. Write mu=min_Delta q>0 and L=sum_beta |q_beta|. For every integer D>=d satisfying

    D > L d(d-1)/(2 mu),

all coefficients of (sum_i y_i)^(D-d) q(y) are strictly positive. For d=0 the conclusion is immediate.

*Proof.* For |alpha|=D, divide the coefficient of y^alpha by the positive multinomial coefficient D!/alpha!. The result is

    b_alpha=sum_{|beta|=d} q_beta (alpha)_beta/(D)_d,

where (alpha)_beta is the product of coordinatewise falling factorials, zero when beta is not coordinatewise bounded by alpha. The ratio (alpha)_beta/(D)_d is the probability of a prescribed ordered color word of composition beta when drawing d distinct labelled objects without replacement from a population with color counts alpha. The probability of the same word under independent sampling with replacement is (alpha/D)^beta. Couple the two drawings until the first repeated label. The chance of such a repeat is at most binom(d,2)/D by a union bound on equal pairs. Consequently

    |(alpha)_beta/(D)_d-(alpha/D)^beta| <= d(d-1)/(2D).

Thus $|b_\alpha-q(\alpha/D)|\le L d(d-1)/(2D)\lt\mu$, and $b_\alpha>0$. This establishes the claim. This elementary bound is used for effective existence, and is not claimed as a new polynomial-positivity theorem. The general result and substantially studied bounds belong to the classical Pólya literature, including Powers and Reznick (2001).

### J.3 Exact finite-jet realization and its necessary rank condition

Write J^k_0(T,T) for the finite-dimensional vector space of Taylor jets through order k of C^k maps from a neighborhood of 0 in T to T that vanish at 0. Derivatives are in concentration coordinates restricted to T. The following statement concerns exact finite Taylor coefficients, not equality of vector fields on an open set.

**Theorem J2 (finite-jet criterion).** Let k>=1 and assume the model and positive conservation law of Section 1. The following are equivalent:

1. U=T, or equivalently rank A_*=dim T.
2. Every element of J^k_0(T,T) is realized at x_* by a finite homogeneous catalytic lift of the original reversible mass-action network, normalized by C_e(x_*)=1.

The degree and the number of clones may depend on the requested jet. There are no new internal species, no negative rate constants, no real or fractional reaction orders, and no time-dependent or externally evaluated feedback functions. Neither a uniform degree bound over unbounded target jets nor preservation of the original molecularity is asserted.

*Proof of sufficiency.* Choose a matrix R whose columns form a basis of T and write x=x_*+Rz locally. Express the original vector field in these tangent coordinates as

    g_0(z)=sum_e r_e v_e(x_*+Rz),

where s_e=R r_e. Let A have columns r_e j_e. Its image is the entire tangent coordinate space, so fix a linear right inverse Q, A Q=I. Seek polynomials p_e(z) with p_e(0)=1 such that sum_e r_e p_e(z)v_e(x_*+Rz) has the target k-jet. The constant term vanishes because x_* is steady. Suppose all homogeneous coefficients of p_e below degree ell have already been fixed. At degree ell, their contributions with the positive-degree terms of v_e are known. The still unknown degree-ell polynomial vector p^(ell) appears only as A p^(ell). For every monomial of degree ell, apply Q to the residual target coefficient. This solves that degree exactly. Induction from ell=1 to k gives real polynomials p_e of degree at most k with constant term one. The construction is affine in the target jet.

Extend the tangent coordinate map z linearly from T to the ambient space, so the p_e become real polynomials in x with p_e(x_*)=1. It is essential to make these extensions positive on the entire mass simplex H, not just its possibly lower-dimensional compatibility-class slice. By continuity there is a neighborhood of x_* in which all p_e>=1/2. On the compact set H outside a smaller such neighborhood, ||x-x_*||^(2k+2) has a positive lower bound and the p_e have a finite lower bound. Choose finite constants K_e>=0 large enough that

    P_e(x)=p_e(x)+K_e ||x-x_*||^(2k+2)>0

on H. At x_* this addition has zero derivatives through order k (indeed through order 2k+1). It preserves the requested jets and P_e(x_*)=1.

Let d be a common degree at least the degrees of all P_e, and let L_c(x)=c^T x/M. Homogenize in this positive linear form:

    H_e(x)=sum_alpha p_{e,alpha} x^alpha L_c(x)^(d-|alpha|),

where p_{e,alpha} are the coefficients of P_e. This is homogeneous of degree d and equals P_e on H. Introduce y_i=c_i x_i/M. In y coordinates H is the standard simplex and each H_e is strictly positive there. Apply Lemma J1 and raise all polynomials to a common sufficient degree D by multiplying by a power of sum y_i (equivalently L_c(x)). The resulting homogeneous polynomials C_e have strictly positive coefficients in all degree-D monomials in x. They equal P_e on H, so their restrictions to C have the same jets and C_e(x_*)=1. Expand every monomial as an actual reversible catalytic clone. Every rate is strictly positive, and the resulting vector field has the requested k-jet. All asserted invariances follow from multiplying both directions by the same C_e. This proves sufficiency.

*Proof of necessity.* Any differentiable normalized common multipliers satisfy, at the steady state,

    Df_C(x_*)|_T-Df_0(x_*)|_T
       = sum_e s_e j_e (DC_e(x_*)|_T).

Thus the image of every attainable difference of first derivatives lies in U. If U is a proper subspace of T, choose a linear map T->T with an image vector outside U. That first-derivative difference cannot be realized. Any k-jet universality with k>=1 would include that first derivative, a contradiction. The zero-dimensional case is vacuous and satisfies U=T. This proves the equivalence.

**Corollary J3 (detailed-balance rigidity).** If every j_e=0, every normalized catalytic lift has exactly the original first derivative at x_*. Its linear stability cannot be changed by this operation. In the original concentration metric, writing D_*=diag(x_*),

    Df_0(x_*)=-sum_e F_e s_e s_e^T D_*^(-1),

so its restriction to T is strictly negative in the D_*^(-1) metric when T has positive dimension. A vanishing aggregate current obtained by merging oppositely driven channels is not channelwise detailed balance and cannot be substituted into this corollary.

### J.4 One fixed lifted network realizes an arbitrary compact family of jets

**Theorem J4 (uniform finite realization at the aggregate observation level).** Under U=T, let K be any compact subset of J^k_0(T,T). There exist one finite degree D and one fixed mass-action network consisting of every degree-D catalytic clone of every original channel such that every jet in K is realized by a choice of strictly positive constants on that same network. The constants can be chosen as affine functions of the target jet on K. For all these choices, the two aggregate directional flows of every original channel at x_* are exactly F_e and B_e, and the original stoichiometry, affinities, conservation laws, and expanded reaction-order distribution are the same.

*Proof.* Replace K by its compact convex hull in the finite-dimensional jet space. In the proof of Theorem J2 the coefficients of p_e depend affinely and continuously on the target jet. On a compact set they are uniformly bounded, so there is a common neighborhood of x_* where every p_e>=1/2. Compactness of K times H then gives common finite K_e in the positivity construction. The minimum positivity margin on that compact product is strictly positive; after homogenization the coefficient L1 norms are uniformly bounded. Lemma J1 consequently admits a single D for every e and every jet in K. Every operation after the addition of the common K_e is affine in the target jet. Hence the resulting coefficient vector, and thus all clone rate constants, is affine in that jet and strictly positive on K. Each C_e(x_*)=1 gives the asserted aggregate flow invariance. The resolved individual-clone flows generally vary with the jet; no stronger invariance is asserted for this family.

### J.5 Matching all resolved microchannel flows between any selected pair

**Theorem J5 (pairwise resolved-flow matching).** Select any two target k-jets satisfying the setup of Theorem J2 with U=T. There are two finite autonomous reversible integer mass-action realizations of those jets that have:

- the same original species and stoichiometric compatibility classes;
- the same list of labelled channel increments and chemostat increments;
- the same fixed forward/backward equilibrium-constant ratios;
- identical forward and backward flows at x_* for every corresponding expanded channel;
- identical forward and backward total internal reaction orders for every corresponding expanded channel;
- identical gross activity and entropy production at x_*;
- the same complete positive steady-state attainable set when their individual positive kinetic prefactors are allowed to vary independently, and therefore all identical scalar chemical-probe ranges derived from that set.

The common finite list of resolved channels, their common degree, and their common positive flows are constructed for this chosen pair. They are not an observation vector fixed in advance and universal for all possible target jets.

*Proof.* Obtain two homogeneous multiplier lists C_e^A,C_e^B at one common degree D. Write their coefficients a^A_{e,gamma},a^B_{e,eta}, and set

    p^A_{e,gamma}=a^A_{e,gamma} x_*^gamma,
    p^B_{e,eta}=a^B_{e,eta} x_*^eta.

These are strictly positive probability vectors, since both multipliers equal one at x_*. Label corresponding channels by triples (e,gamma,eta) and use common weight

    w_{e,gamma,eta}=p^A_{e,gamma} p^B_{e,eta}>0.

In realization A give this labelled clone catalyst gamma and scale both original constants by w/x_*^gamma. In realization B give it catalyst eta and scale them by w/x_*^eta. At x_* both directional flows are respectively w F_e and w B_e in both systems, exactly. Summing over eta in A or over gamma in B gives the originally constructed multipliers, so the target jets are unchanged. Since |gamma|=|eta|=D, all corresponding total reaction orders agree. All thermodynamic identities follow channel by channel; this is stronger than equality of aggregate entropy production.

For the steady-attainability assertion, fix any positive state x in a given compatibility class. At that state any positive prefactors of the clones aggregate to an effective positive original-channel prefactor, because all factors x^gamma are positive and the forward/backward ratio is unchanged. Thus a steady state of the lifted network is attainable in the original network. Conversely, given any positive original prefactor at x, divide it into arbitrary strictly positive summands among that channel's clones and divide those summands by the corresponding positive x^gamma. This gives positive clone prefactors whose aggregate current at x equals the original current. Therefore the sets of attainable positive steady states are exactly equal. This statement quantifies over all independent positive prefactors separately at each tested state. It does not assert equality of the two fixed-parameter equilibrium sets, their stable subsets, or their trajectory laws.

### J.6 Exact inference consequences and limits

At the aggregate-flow observation level, Theorem J4 gives a single finite network whose thermodynamic observation map is constant on a parameter family realizing any prescribed compact collection of local jets. At the resolved-flow level, Theorem J5 gives pairwise ambiguity: any chosen stable and unstable linearizations, for example, can occur in a pair with identical resolved steady thermodynamic measurements and reaction-order lists. Any deterministic inference rule depending only on these identical observations must return the same output for that pair. It therefore cannot be correct for both members on a property that differs between their prescribed jets. This is an exact non-identifiability result with specified missing information: the concentration dependence or the species allocation of catalysts is not part of the observation.

These statements do not say that fixed fully known complexes fail to identify the Jacobian: the complexes together with resolved directional flows identify it explicitly. Nor do they rule out useful bounds once a fixed degree, fixed concentration scales, a spectral margin, or additional elasticities are known. A finite-degree resource analysis is needed to describe that boundary. They do not contradict thermodynamic uncertainty relations, stochastic fluctuation bounds, speed limits that use trajectory information, or finite-time response bounds under their own assumptions. The result is about autonomous deterministic mass-action dynamics inferred from the listed stationary observations.

Theorems J2 and J4 concern finite jets; neither asserts exact realization of arbitrary smooth vector fields on an open set, a global conjugacy, a global phase portrait, a parameterized Hopf bifurcation, or a uniform practical synthesis cost. Such stronger claims require separate proofs.

### J.7 Classical ingredients and scope of the realization theorem

The rank/right-inverse argument and freedom of local kinetic derivatives have close antecedents in structural kinetic modelling, generalized modelling, and catalytically controlled reaction systems. Positivity on a compact simplex followed by homogeneous degree elevation is classical Pólya machinery. Mass-action universality, same-dimensional polynomial realization, and robust dynamical realization are also established subjects. The present realization theorem combines exact arbitrary finite jets, preassigned reaction increments and affinity ratios, positive integer autonomous kinetics, preserved target directional flows, the fixed-network compact-family statement, and the pairwise resolved-flow/order matching. Common-catalyst multiplication itself is an established operation.

Primary comparisons for these realization statements include: Steuer et al., PNAS (2006), DOI 10.1073/pnas.0600013103; Vassena and Stadler, Proc. R. Soc. A (2024), DOI 10.1098/rspa.2023.0694; Himeoka et al., Communications Physics (2026), DOI 10.1038/s42005-026-02727-z, with author proof text arXiv:2505.06834v3; Craciun et al., Mathematical Biosciences and Engineering 17 (2020), DOI 10.3934/mbe.2020046; Plesa, Nonlinear Dynamics 113 (2025), DOI 10.1007/s11071-025-11622-1; and Powers and Reznick, Journal of Pure and Applied Algebra 164 (2001), pp. 221–229, DOI 10.1016/S0022-4049(00)00155-9 (metadata verified from the author's university publication page). The comparison concerns the stated conjunction of constraints, rather than a general claim of mass-action universality.

---

## Part C. Catalytic Jacobian realization and the exact degree budget

### C.1 Exact chemical model and the question

Let a reversible mass-action mechanism have internal species vector `x` in the positive orthant of `R^N`. Channel `e` has internal reactant and product complexes `alpha_e,beta_e` in `N_0^N`, internal stoichiometric vector `s_e=beta_e-alpha_e`, and positive forward/reverse flux functions

$$
j_e^+(x)=k_e^+x^{\alpha_e},\qquad
j_e^-(x)=k_e^-x^{\beta_e},\qquad
j_e(x)=j_e^+(x)-j_e^-(x).
$$

Fixed chemostatted factors have been absorbed into `k_e^+` and `k_e^-`. Each reversible channel can have one positive common multiplier without changing its forward/reverse ratio. A consistent full internal-plus-chemostatted realization is assumed already given. Write `S=[s_1 ... s_m]` and `T=im S`, of dimension `d>=1`.

Fix a positive stationary point `x_*` and its **individual original channel fluxes** `f_e^+=j_e^+(x_*)>0` and `f_e^-=j_e^-(x_*)>0`. Put

$$
j_e^*=f_e^+-f_e^-,\qquad
D=\operatorname{diag}(x_*),\qquad
A=S\operatorname{diag}(j^*).
$$

Stationarity is exactly `A 1_m=0`. Let `bar J_0` be the ambient concentration Jacobian at `x_*`, and let `J_0=bar J_0|_T` be its restriction to the tangent space `T`. Use the same bar/restriction convention for the modified Jacobian. Define the **driven stoichiometric space**

$$
U=\operatorname{im}A
 =\operatorname{span}\{s_e:j_e^*\ne0\}\subseteq T.
$$

A common catalyst is a nonnegative integer complex `gamma_e` added to *both* sides of channel `e`. Multiplying both of its old rate constants by `x_*^{-gamma_e}` makes its new flux functions

$$
\widetilde j_e^\pm(x)
 =j_e^\pm(x)(x/x_*)^{\gamma_e}.
\tag{1}
$$

This is ordinary reversible mass action, with integer complexes. It preserves the full stoichiometric column, the affinity function, and both one-way fluxes at the target. No arbitrary real reaction order is introduced.

### C.2 The exact Jacobian identity and the discrete limitation

**Lemma 1.** If `Gamma` has row `gamma_e^T`, then

$$
\widetilde J-J_0=A\Gamma D^{-1}\big|_T.
\tag{2}
$$

**Proof.** Differentiate each product in (1). The multiplier equals one at `x_*`, and its gradient there is `gamma_e^T D^{-1}`. Therefore the added vector-field derivative of channel `e` is `s_e j_e^* gamma_e^T D^{-1}`. Summing gives (2). Its image is in `U`, and every conservation law remains a left null vector. $\square$

If every channel receives the same total catalytic degree `q`, then `Gamma 1_N=q 1_m` and

$$
(\overline{\widetilde J}-\overline J_0)x_*=A\Gamma1_N=qA1_m=0.
\tag{3}
$$

This is an identity for the ambient Jacobians. It imposes a radial constraint on their tangent restrictions only when `x_*` belongs to `T`; no tangent map is applied to `x_*` when `x_*` is outside its domain.

For fixed integer `q`, there are only finitely many allowed monomial arrays `Gamma`. Consequently **a single monomial per channel at fixed degree cannot realize an arbitrary continuous family of prescribed Jacobians**. Across all integer degrees the class remains countable. Any continuum realization assertion must identify the legal source of continuous coefficients.

At detailed balance, all `j_e^*=0`, so `A=0`; all common-catalyst modifications normalized at the target leave the entire Jacobian unchanged. More generally, any covector annihilating `U` sees an unchanged row of the Jacobian. These are actual obstructions, not failures of a particular construction.

### C.3 A legal continuous class at one fixed integer degree

For a fixed integer `q>=1`, replace each original channel `e` by `N` parallel labeled reversible channels `(e,i)`. In channel `(e,i)`, add the integer catalyst `q X_i` to both sides. Choose positive weights `p_ei`, summing to one for each `e`, and use rate constants

$$
k_{ei}^{\pm}=p_{ei}\,k_e^\pm/(x_{*,i})^q.
\tag{4}
$$

The effective multiplier of original channel `e` is then

$$
P_e(x)=\sum_{i=1}^N p_{ei}(x_i/x_{*,i})^q.
\tag{5}
$$

At `x_*`, the sum of its one-way subchannel fluxes is exactly the original pair `(f_e^+,f_e^-)`. Every subchannel has positive rates. Its full stoichiometric column and affinity function are the original ones, and all original reactant/product molecularities are increased by exactly `q`.

The added Jacobian is

$$
\Delta=qAPD^{-1}|_T,\qquad
P_{ei}>0,\quad P1_N=1_m.
\tag{6}
$$

Allowing nonnegative weights describes the closure, where zero-weight subchannels can instead be omitted. Keeping every subchannel positive gives the relative interior of the closed image set.

#### C.3.1 Coordinates and the finite-degree polytope

Choose any basis matrix `R:N x d` for `T` and any left inverse `R^ell`, so `R^ell R=I_d`. Put

$$
B=R^\ell A,\qquad V=D^{-1}R.
$$

The closed set of coordinate perturbations at degree `q` is exactly

$$
q\mathcal Z,\qquad
\mathcal Z=\{BPV:P\ge0,\ P1_N=1_m\}.
\tag{7}
$$

This is a finite polytope, the linear image of a product of `m` ordinary simplices. It is not an unrestricted elasticity approximation. Each of its points is achieved by the explicitly given finite mass-action mechanism (4), and each positive parallel construction of that specified form has this image.

In fact (7) describes the whole class of normalized positive homogeneous mass-action catalyst mixtures of degree `q`, not merely the pure-species implementation (4). A finite mixture for channel `e` has normalized weights `w_ea>=0`, summing to one, and integer catalysts `gamma_ea` with `|gamma_ea|=q`. Its derivative at the target depends only on the average `sum_a w_ea gamma_ea`, which is an arbitrary point of `q` times the standard simplex. Conversely every such average is realized by (4). Zero-weight clones can be omitted; no zero reaction rate is needed.

The constant-row matrix `P_0=(1/N)1_m1_N^T` satisfies `BP_0V=0`, because `B1_m=0`. Since `P_0` lies in the relative interior of the product of simplices, zero lies in the relative interior of `Z`.

#### C.3.2 Exact linear span and the radial obstruction

**Theorem 2.** The affine span of `Z`, viewed as linear maps on `T`, is

$$
\mathcal L
=\{L:T\longrightarrow U:\
Lx_*=0\text{ if }x_*\in T\}.
\tag{8}
$$

If `x_*` is not in `T`, the displayed condition is vacuous. Moreover,

$$
\bigcup_{q\in\mathbb N,\ q\ge1}q\operatorname{relint}\mathcal Z
=\mathcal L.
\tag{9}
$$

**Proof.** Differences from `P_0` are precisely row-sum-zero matrices `E`, subject only to smallness for local admissibility. In coordinates their image is `BEV`.

The rows of `EV` lie in the span of the row differences `v_i-v_N` of `V`. The annihilator of this row span consists of those `z` for which `Vz` is a scalar multiple of `1_N`, equivalently `Rz` is a scalar multiple of `x_*`. Thus it is zero if `x_*` is not in `T`, and otherwise is the one-dimensional preimage of `span{x_*}`. The possible columns are exactly `im B`, the coordinate form of `U`. Products `BEV` span the corresponding tensor product of these output and covector spaces; elementary rank-one choices of `E` show surjectivity onto that tensor product. This proves (8).

For any `L` in this linear space, choose a row-sum-zero `E` with `BEV=L`. For all sufficiently large integer `q`, every entry of `P_0+E/q` is strictly positive. It has row sums one, and `qB(P_0+E/q)V=L`. This proves (9), including all boundary directions by using a larger degree. $\square$

**Corollary 3 (full tangent realization).** Every prescribed real linear map `K:T->T` is the target tangent Jacobian of a construction (4), at some finite common integer degree, if and only if

$$
U=T\quad\text{and}\quad x_*\notin T.
\tag{10}
$$

Here every construction is compared with the same fixed base mechanism and fluxes, and the degree may depend on `K`. Necessity follows from (8). Sufficiency applies (9) to `K-J_0`.

A strictly positive conservation law `c^T S=0`, with `c_i>0`, automatically implies `x_*` is not in `T`, because `c^Tx_*>0`. In the standard mass-conserving setting only the driven-rank condition `span{s_e:j_e^* !=0}=T` remains.

#### C.3.3 An explicit finite degree rather than an existence limit

Assume (10). Choose `C` with `BC=I_d` and `L` with

$$
LV=I_d,\qquad L1_N=0.
$$

The latter exists because `[V,1_N]` has full column rank. For the coordinate target difference `Delta`, set

$$
E=C\Delta L.
$$

Then `E1_N=0` and `BEV=Delta`. Any integer satisfying

$$
q>N\max_{e,i}(-E_{ei})
\tag{11}
$$

gives the strictly positive design `P=P_0+E/q`. This is an explicit sufficient degree, not asserted optimal. The support-function and dual analysis in Section C.3.4 determines the sharp budget.

#### C.3.4 The exact minimum degree and a separating certificate

This subsection fixes the original channel target flux pairs, while allowing their positive clone weights to be chosen. It does **not** freeze every expanded microscopic flux beforehand. Let `b_e` be column `e` of `B` and `v_i^T` row `i` of `V`. The support function of (7), for the Frobenius pairing, is exactly

$$
h_{\mathcal Z}(H)
 =\sum_{e=1}^{m}\max_{1\le i\le N}b_e^T H v_i.
\tag{11a}
$$

Indeed each stochastic row is optimized independently at a simplex vertex. This formula is nonnegative: choosing the same column index in all rows has value zero because `sum_e b_e=0`. It vanishes exactly for functionals annihilating `L`.

For a feasible coordinate perturbation `Delta` in `L`, define the Minkowski gauge

$$
g(\Delta)=\inf\{t\ge0:\Delta\in t\mathcal Z\}.
$$

It has an exact primal linear program and dual certificate:

$$
\begin{aligned}
g(\Delta)
 &=\min_{Q\ge0,\ t\ge0}
 \{t:Q1_N=t1_m,\ BQV=\Delta\}\\
 &=\max_H\{\langle H,\Delta\rangle:
    \sum_e\max_i b_e^THv_i\le1\}.
\end{aligned}
\tag{11b}
$$

The dual is an ordinary linear program after introducing unrestricted real `a_e` with `a_e>=b_e^T H v_i` for every `i` and `sum_e a_e<=1`. To derive it, use the Lagrangian

$$
\langle H,\Delta\rangle+
t(1-\textstyle\sum_e a_e)+
\sum_{e,i}Q_{ei}(a_e-b_e^THv_i).
$$

Feasibility follows from Theorem 2. The bounded closed polytope `Z` contains zero in its relative interior, so the gauge is finite on `L`, positive for every nonzero `Delta`, and attained. Standard finite-dimensional linear-program duality, or directly the separating-hyperplane theorem for `t Z`, gives (11b). Infeasibility at a proposed integer degree `q` has the exact witness

$$
\langle H,\Delta\rangle>q\,h_{\mathcal Z}(H).
\tag{11c}
$$

If zero-weight clones are omitted, the least common added integer degree needed for one target is

$$
q_{\min}=\lceil g(\Delta)\rceil.
\tag{11d}
$$

Here degree zero is allowed only for `Delta=0`; if degree is required to be positive, take the maximum with one. If every one of the specified `mN` extreme clones must instead have a strictly positive rate, a nonzero perturbation requires `q>g(Delta)`, so the minimum is `floor(g(Delta))+1`. Equality at an integer gauge is attainable with a reduced support, but not with all the prescribed clone weights positive.

For two target perturbations `Delta_A,Delta_B`, the matching construction in Section 4 imposes **no further degree penalty**. Their exact least common degree, allowing unused clone labels to be omitted in both mechanisms, is

$$
q_{\min}^{\rm pair}
=\left\lceil\max\{g(\Delta_A),g(\Delta_B)\}\right\rceil.
\tag{11e}
$$

Necessity follows by applying (7) to each mechanism. For sufficiency choose the two stochastic matrices at this degree, take their product coupling, and omit precisely the labels with zero product weight. The remaining corresponding labels have strictly positive rates in both networks. At most `mN^2` labels are needed. A requirement that all `mN^2` labels remain present with positive rates replaces the weak gauge inequality by the strict one for every nonzero target.

These are sharp degree statements in the specified catalyst-mixture class, with fixed original target fluxes. They are not assertions of global minimal molecularity among all possible additional-species or changed-stoichiometry mechanisms. For rational base data, rational `x_*`, and rational targets in a rational tangent basis, the feasible linear programs have rational solutions. The resulting normalized rate constants and product-coupling weights can consequently all be chosen rational at the integer degree in (11d) or (11e).

### C.4 Two arbitrary Jacobians with the same detailed microscopic target data

The previous construction matches aggregate fluxes of every original channel. The following coupling also matches **every labeled expanded microchannel's individual one-way fluxes**, exactly across two networks.

**Theorem 4 (matched microscopic pair).** Under (10), fix any two real maps `K_A,K_B:T->T`. There are two finite reversible mass-action mechanisms with:

1. the same internal species, labeled microscopic stoichiometric columns, full chemical conservation laws, chemostats, and affinity function for every labeled microscopic channel;
2. the same finite total catalytic degree `q` added to every channel, hence exactly the same reactant and product molecularity for each channel label;
3. the same target `x_*` and the same forward and reverse fluxes of every labeled microscopic channel at that target;
4. the same complete positive stationary attainable set when their independent positive prefactors range freely, and thus the same complete chemical-probe interval map;
5. tangent Jacobians `K_A` and `K_B` at `x_*`, respectively.

Both mechanisms can use exactly `m N^2` labeled channels. Duplicate reaction complexes are allowed as distinct physical channels with separate common multipliers. The matching target microflux vector is constructed jointly with the two mechanisms; it is **not** claimed that an arbitrary externally prescribed vector of all `m N^2` microfluxes permits arbitrary Jacobians.

**Proof.** Choose a common degree `q` sufficiently large that positive row-stochastic matrices `P^A,P^B` realize the target Jacobian differences by (6). For each original `e` introduce labels `(e,i,j)` and set

$$
w_{eij}=P^A_{ei}P^B_{ej}>0.
$$

For mechanism A, give label `(e,i,j)` catalyst `qX_i` and rates `w_eij k_e^pm/(x_{*,i})^q`. For mechanism B, use catalyst `qX_j` and rates `w_eij k_e^pm/(x_{*,j})^q`. The stoichiometric column and all external changes are identical in both mechanisms, because a common catalyst cancels from the reaction column. At `x_*`, both one-way fluxes of that *same label* are exactly `w_eij f_e^pm`. Thus affinity, local entropy-production contribution, and gross activity of every microchannel agree. The microscopic reactant and product degrees agree label by label: each is the original degree plus `q`.

Summing over `j` in A recovers `P^A_ei`; summing over `i` in B recovers `P^B_ej`. This gives the two target Jacobians.

For stationary attainability, at any positive concentration every catalyst monomial is positive. Independent positive common prefactors of the duplicates can produce any positive effective common prefactor for the corresponding original channel. Conversely their sum is such a positive prefactor. Therefore the attainable stationary sets of both expanded mechanisms equal the original set at every positive point in each compatibility class. This statement concerns existence of prefactors, not equality of the entire rate-to-state maps or trajectories. The common full stoichiometric column space also makes the legal common probe space identical. Consequently the exact scalar ranges and their homogeneous endpoint map agree. $\square$

Theorem 4 gives stable/unstable pairs, arbitrary real and nonnormal tangent spectra, and matched pairs whose local linear dynamics are specified before the construction. It does not establish the existence of a nonlinear limit cycle merely by specifying an imaginary spectrum. That stronger consequence requires finite-jet or global dynamical arguments.

The exact stationary-set identity is stronger than matching just its convex hull. It does not state that the sets of *stable* attainable states agree; stability is precisely the information being varied.

### C.5 Small exact witness: equal channels and resources, stable versus bistable

Use internal species X,Y with `x+y=2` and a chemostatted fuel pair `F/W=2`. Two base reversible channels are

$$
X+F\rightleftharpoons Y+W,\qquad
X+W\rightleftharpoons Y+F.
$$

Set both standard reversible rate constants to one. Taking `F=2,W=1` gives base net currents `j_1=2x-y` and `j_2=x-2y`, both oriented X to Y. At `x_*=y_*=1`, their one-way pairs are `(2,1)` and `(1,2)`, their net currents are `1,-1`, and stationarity holds.

Mechanism A adds catalyst `4X` to channel 1 and `4Y` to channel 2. Mechanism B exchanges those catalysts. The ordinary mass-action equations for Y are

$$
\dot y_A=x^4(2x-y)+y^4(x-2y),
\qquad
\dot y_B=y^4(2x-y)+x^4(x-2y).
\tag{12}
$$

Every channel is strictly positive, reversible, and has internal forward and reverse order 5; including the fuel or waste molecule, each side has order 6. Corresponding microscopic channels have exactly the same stoichiometry, affinities, target one-way fluxes, and these molecularities. The total target gross activity is `6`, and entropy production in units `k_B T=1` is `2 log 2` for both mechanisms. No large-resource limit is involved.

Write `z=y-1`, so `x=1-z` and $-1\lt z\lt1$. Exact expansion yields

$$
\dot z_A=-2z(z^2+7)(3z^2+1),
\qquad
\dot z_B=2z(1-14z^2-3z^4).
\tag{13}
$$

The target is globally attractive for A on the positive mass interval and has derivative `-14`. For B it has derivative `+2` and is unstable. B has exactly two other positive equilibria,

$$
z_\pm=\pm\sqrt{(-7+2\sqrt{13})/3}.
$$

They lie strictly inside `(-1,1)`. At either one the derivative is

$$
-56z_\pm^2-24z_\pm^4<0,
$$

using `1=14z_pm^2+3z_pm^4`; hence both are locally exponentially stable. The endpoint vector field points inward and the signs in (13) give the two attraction basins directly. Thus identical detailed target thermodynamics and reaction order coexist with monostable and bistable dynamics.

When the two independent common prefactors are allowed to range over all positive values, *both* mechanisms have exactly the same positive stationary ratio set

$$
\frac12\lt y/x<2.
\tag{14}
$$

Indeed outside this interval both unmultiplied net currents have the same strict sign, whereas inside they have opposite signs and positive catalyst values. Their two positive common multipliers can therefore uniquely be chosen up to scale to cancel the currents at any prescribed ratio in the interval. At either endpoint one current is zero and the other nonzero, so endpoints are excluded. Thus the complete stationary scalar interval family agrees, as do full conservation laws. The target channel identity and microscopic flows require no parallel duplication in this example.

Exact symbolic expansion verifies these identities for the explicit example; finite algebraic checks supplement the general proofs above.

The degree is sharp for these two target derivatives within the specified fixed-flux catalyst class. With tangent basis `R=(-1,1)^T`, one has `B=(1,-1)`, `V=(-1,1)^T`, and `Z=[-2,2]`. The base tangent derivative is `-6`, so the two required perturbations are `-8,+8` and both have gauge four. Formula (11e) therefore gives minimum common degree four, attained here without extra clones. More generally an unstable target in this example requires `-6+2q>0`, so integer degree four is also the first that can produce a positive target eigenvalue. At degree three the extremal possible derivative is zero.

### C.6 Application to the paired mechanisms in Part B

Mechanism B in Part B has currents

$$
I_1=k_1(x-y),\ I_2=k_2(Kx-y),\
I_3=k_3(xy-z^2),\ I_4=k_4(xy/K-z^2).
$$

At every attainable interior target, `r=y/x` lies strictly between `1` and `K`, while `q_0=z^2/(xy)` lies strictly between `1/K` and `1`. Therefore all four original channel net currents are nonzero. The two independent stoichiometric directions span the mass-conserving tangent space. The hypotheses of Theorem 4 consequently hold at **every** positive attainable target of that mechanism, and likewise for its shared-pool construction in the complete `2n`-dimensional tangent space.

It is essential to count the original driven channels separately. Aggregating each opposing pair produces zero net current at stationarity, but those aggregate channels discard the nonzero physical cycle flux and cannot be used to infer detailed-balance rigidity.

For mechanism A in Part B at the waist `r=sqrt(K),s=1`, its third and fourth currents vanish. Its driven subspace is then smaller than the full tangent space, so the theorem explicitly identifies a local control obstruction at that target. This is a meaningful rank boundary rather than a claim that every driven steady state permits unrestricted local dynamics.

### C.7 Boundaries and observation levels

- The finite-degree convex image (7) and the all-Jacobian result use positive parallel **mass-action** channels; they do not assume arbitrary independent kinetic elasticity entries.
- The single-monomial class is discrete. Exact arbitrary-target statements for it would be false without additional hypotheses or a joint matching construction.
- Fixed degree imposes a bounded polytope. Universal realization uses a finite degree that may depend on the requested Jacobians; it is not a universal low-molecularity claim.
- Fixed target activity/entropy are not assertions about the same activity/entropy along an entire trajectory, or the same enzyme, fabrication, or molecularity cost.
- The two networks' complete attainable stationary sets agree, but their prefactor-to-state maps and stable-state subsets need not agree.
- The universal pair is existential with matched detailed microfluxes constructed for that pair. It does not universally solve realization for an externally fixed full expanded microflux vector.
- Structural kinetic modelling and chemical network realization provide the established context summarized in introductory Section 3. The conclusions here retain the specified integer, reversible and observational constraints.

#### C.7.1 What is fixed in an observational fibre

The distinction between two observation levels is essential. If the target original channel flux pairs are fixed but clone weights are free, the fixed-degree Jacobian fibre is the compact polytope (7). If instead a finite list of fully resolved elementary mass-action microchannels is fixed, together with every individual target forward/reverse flux, every channel's stoichiometric vector and integer degree, then its fibre is a **finite set**, not the whole polytope. In the common-catalyst class with `M` labels and degree `q`, at most

$$
\binom{q+N-1}{N-1}^{M}
$$

integer catalyst assignments are possible. Given such an assignment, the target one-way fluxes uniquely determine all rate constants, because `x_*` is strictly positive. Thus every finite jet of the vector field is fixed by one of finitely many choices. Different assignments can give identical jets, so this is only an upper bound on the fibre's size. A fully resolved observation that also fixes the reaction complexes has a singleton vector-field fibre.

The matched-pair theorem has the logical form: **for every pair of target Jacobians, there exists a common finite observation record and two mechanisms realizing that pair**. The common record, channel count, and degree may depend on the pair. It does not provide one fixed resolved observation record containing all possible Jacobians. The same distinction applies to the finite-jet extension.

### C.8 Connection to finite-jet realization

Under a strictly positive conservation law, the finite-jet construction of Part J extends the Jacobian argument while requiring positivity on the entire mass simplex. Start with `A_*` of full tangent rank. In tangent coordinates, solve each homogeneous Taylor degree for the multiplier coefficients using the same right inverse of `A_*`; every multiplier has constant term one, so the target microscopic original flows remain fixed. The result is a finite polynomial multiplier with a prescribed jet and positive value at the target.

Extend that tangent-coordinate polynomial linearly to ambient coordinates. Add a sufficiently large positive multiple of `||x-x_*||^{2(k+1)}`. This does not change its `k`-jet, and makes the polynomial strictly positive on the **entire compact positive mass simplex**, not merely the lower-dimensional compatibility-class slice. Positivity near the target follows from its value one; on the compact complement of a small ball the added term has a strictly positive minimum, proving the claim.

Use weighted variables `y_i=c_i x_i/(c^T x_*)` for a strictly positive conservation vector `c`. Homogenize on `sum y_i=1`, then apply the positive-coefficient homogeneous-polynomial theorem to obtain a larger degree with all coefficients strictly positive. Multiplication by additional powers of `sum y_i` unifies degrees across channels and both target jets without changing their restrictions to the mass simplex. The microscopic matching construction of Theorem 4 generalizes by taking a product coupling over the finite common support of degree-`D` monomials.

The scope clarification is necessary: positivity only on the original compatibility-class slice is insufficient for directly invoking the homogeneous positive-coefficient theorem on the full standard simplex. The ambient positivity correction above supplies the missing hypothesis. The required positive-coefficient result, including its hypotheses and a finite bound, is stated and proved as Lemma J1 in Part J.

The same construction is uniform on compact families of prescribed jets, as in Theorem J4 in Part J. The recursively constructed multiplier coefficients are affine functions of the desired jet. For any compact set of desired jets, its closed convex hull is compact in the finite-dimensional jet space. Coefficient bounds give one common positive neighborhood of `x_*`; one common correction constant makes all multipliers positive on the entire mass simplex; compactness gives a common positive lower bound and coefficient bound. Homogenization and the positive-coefficient theorem then admit one degree `D` for all targets and channels. All transformations of the coefficients remain affine, and `c_e(x_*)=1` already gives the normalization without division by a target-dependent quantity. Thus one fixed finite integer network, including all degree-`D` catalyst clones, has a positive affine prefactor section realizing the entire compact family while preserving original-channel aggregate target fluxes. Its fully resolved microscopic target fluxes vary with the requested jet, so this statement is fully consistent with the finite-fibre observation above.

---

## Part R. Finite common-catalyst resources: local robustness and entropy bounds

This part establishes local bounds in the frozen target metric. It does not
assert global stability for a general nonlinear network.

### R.1 Model and the information held fixed

There are n>=2 internal species and m reversible mass-action channels. Fixed
chemostat activities are absorbed into the rate constants. Channel e has
internal source and product complexes alpha_e,beta_e and stoichiometric vector
s_e=beta_e-alpha_e. Let S have columns s_e. At a fixed positive stationary
composition x*, write

$$
 f_e=k_e^+(x^*)^{\alpha_e}>0,\quad
 b_e=k_e^-(x^*)^{\beta_e}>0,\quad
 j_e=f_e-b_e,\quad A_e=f_e+b_e,\quad Sj=0.
$$

Define the total gross activity, absolute current and dimensionless entropy
production by

$$
 {\cal A}=\sum_e A_e,\qquad
 \tau=\sum_e |j_e|,\qquad
 \Sigma=\sum_e j_e\log(f_e/b_e).
$$

Boltzmann's constant, or the common thermal factor, has been suppressed. Each
term in Sigma is nonnegative. The definition uses paired microscopic channels;
merging opposite driven channels before computing Sigma loses information.

Fix a nonnegative integer q. Add a common internal catalyst complex gamma_e
to both sides of channel e, with gamma_e in the nonnegative integer lattice
and sum_i gamma_ei=q. Replace both rate constants by
k_e^+/(x*)^gamma_e and k_e^-/(x*)^gamma_e. This preserves, channel by channel:

- the full stoichiometric column, including chemostats;
- the target forward and reverse fluxes f_e,b_e;
- affinity log(f_e/b_e), target activity and entropy production;
- the increment q in both forward and reverse internal reaction order.

The analysis can use the simplex gamma_e in q Delta_(n-1). Its linear extrema
are actual integer monomials q X_i. Convex intermediate choices can be
implemented by positive parallel clones; no cloning is needed for the
extremizers proved below. At a non-target state, the new net flux is the old
net flux multiplied by (x/x*)^gamma_e. Consequently the positive stationary
attainable set, when positive channel prefactors are independently variable,
is unchanged: at each x the map on prefactors is a positive diagonal
bijection. Full stoichiometry is also unchanged, so all probe quantities
defined from that set and stoichiometry agree.

This statement does not say that the stationary set at one fixed kinetic
parameter vector is unchanged, or that global trajectories are unchanged.

### R.2 Exact Jacobian perturbation

Let H=diag(1/x_i*), let T=im(S), and let E=H^(1/2)T be the tangent space in
the frozen Fisher coordinates. Let P_E be the Euclidean orthogonal projector
onto E. For the baseline Jacobian J_0 at x*, write
K_0=H^(1/2)J_0H^(-1/2), restricted to E. The catalyst changes it by

$$
 \Delta J=\sum_e j_es_e\gamma_e^TH,\qquad
 \Delta K=\sum_e j_e t_e\gamma_e^TH^{1/2},\qquad
 t_e=H^{1/2}s_e.
 \tag{2.1}
$$

If T={0}, all internal vector fields and Jacobians vanish and there is no
nontrivial tangent dynamics. In that case the radii below are zero by
convention; no maximum over an empty unit sphere is taken. In the remainder
of the local analysis assume dim(T)>=1.

Proof: differentiate the product of the old net flux and
(x/x*)^gamma_e at x*. The product equals one there; its gradient is
gamma_e^T H. In particular, detailed balance j=0 makes the entire target
Jacobian invariant under every such modification, of any degree.

For z in E, put w=H^(1/2)z and osc(w)=max_i w_i-min_i w_i. Then

$$
 \boxed{\ 
 \max_{\gamma_e\in q\Delta}z^T\Delta Kz
 =\frac q2\,\operatorname{osc}(w)
                  \sum_e|j_e|\,|s_e^Tw|.\ }
 \tag{2.2}
$$

The minimum is the negative of the maximum. To prove it, set
c_e=j_es_e^Tw. Stationarity implies sum_e c_e=0. A positive c_e is
maximized by selecting gamma_e=q e_i at a maximizer of w; a negative c_e
uses a minimizer. Thus the answer is
q max(w) sum c_e^+ + q min(w) sum c_e^-
=q osc(w) sum |c_e|/2. These allocations have integer degree exactly q.

Equation (2.2) is an exact statement about the symmetric part in a fixed
metric. Positive numerical abscissa is not, in dimensions greater than one,
equivalent to a positive spectral abscissa.

#### R.2.1 Exact operator radius and diameter

Define

$$
 \ell_{x,T}=\max_{i\ne k}
    \|P_E H^{1/2}(e_i-e_k)\|_2,\qquad
 M_j=\max_{\epsilon\in\{-1,1\}^m}
    \left\|\sum_e\epsilon_e j_et_e\right\|_2 .
$$

For the induced Euclidean operator norm on E,

$$
 \boxed{\quad
 \max_\gamma\|\Delta K\|_2
       ={q\over2}\ell_{x,T}M_j,\qquad
 \max_{\gamma,\widetilde\gamma}
       \|\Delta K-\Delta\widetilde K\|_2
       =q\ell_{x,T}M_j .
 \quad}
 \tag{2.3}
$$

For fixed unit z, each scalar gamma_e^T w ranges independently over
q[min w,max w]. Since sum_e j_e t_e=0, the image Delta K z ranges over
(q osc(w)/2) times the zonotope
{sum_e u_e j_e t_e: |u_e|<=1}. Its greatest Euclidean norm is M_j and is
attained at a sign vertex. Maximizing osc(w) over unit z in E gives
ell_(x,T). The maximizing choices use only two species. Exchanging these
two catalyst choices reverses the entire extremizing matrix, proving the
diameter claim as well as the radius.

Explicitly, for a maximizing pair i,k and sign vector epsilon, choose
gamma_e=(q/2)[(e_i+e_k)+epsilon_e(e_i-e_k)]. The common part cancels by
stationarity, leaving the rank-one extremizer

$$
 \Delta K={q\over2}
    \left(\sum_e\epsilon_e j_et_e\right)
       (e_i-e_k)^TH^{1/2}.
$$

Its restricted operator norm is exactly the product in (2.3).

If T={v:1^Tv=0}, then E is perpendicular to sqrt(x*), and

$$
 \ell_{x,T}=\max_{i\ne k}\sqrt{1/x_i^*+1/x_k^*}.
$$

Thus concentration degeneration must be excluded from a uniform numerical
resource estimate. For example, x_i*>=x_min>0 gives
ell_(x,T)<=sqrt(2/x_min).

### R.3 Entropy controls the local freedom

Set

$$
 C_j=\sum_e{j_e^2\over A_e},\qquad
 M_A=H^{1/2}S\operatorname{diag}(A_e)S^TH^{1/2}.
$$

The elementary identity

$$
 j_e\log(f_e/b_e)
 =2A_e r_e\operatorname{artanh}r_e
 \ge 2A_e r_e^2,\qquad r_e=j_e/A_e
$$

gives C_j<=Sigma/2. Also

$$
 M_j=\max_{\|z\|_2=1,z\in E}
          \sum_e|j_e|\,|t_e^Tz|
 \le\sqrt{C_j\lambda_{\max}(M_A)}.
$$

The equality on the left is the dual formula for the norm of the finite
sign set; the inequality is weighted Cauchy--Schwarz. Therefore

$$
 \boxed{\quad
 \max_\gamma\|\Delta K\|_2
 \le {q\over2}\ell_{x,T}
       \sqrt{ {\Sigma\over2}\lambda_{\max}(M_A)}.
 \quad}
 \tag{3.1}
$$

For a general nonlinear baseline, suppose
sym(K_0)|_E <= -g I_E with g>0. Then every admitted degree-q modification
is strictly locally dissipative in the frozen Fisher metric if the
right side of (3.1) is less than g. Its guaranteed linear contraction
rate is at least g minus that bound. A strict local bound also gives a
local nonlinear contraction neighborhood by continuity, with any smaller
positive rate. This is not a global theorem.

The same estimate supplies a necessary resource lower bound for a requested
Jacobian displacement:

$$
 q\ge {2\|\Delta K_{\rm requested}\|_2\over\ell_{x,T}M_j}.
$$

When the denominator vanishes, every reachable displacement is zero. This
necessary norm bound is weaker than the full exact allocation polytope;
it is not asserted to characterize all reachable matrices.

#### R.3.1 Finite-force refinement

Let g(r)=r artanh(r) on [0,1), and define r_Sigma by

$$
 r_\Sigma\operatorname{artanh}r_\Sigma
      ={\Sigma\over2{\cal A}},\qquad 0\le r_\Sigma<1.
$$

Since g''(r)=2/(1-r^2)^2>0, Jensen's inequality gives

$$
 \tau\le {\cal A}r_\Sigma
       \le\sqrt{{\cal A}\Sigma/2}.
 \tag{3.2}
$$

Equality in the first inequality holds when all absolute edge affinities
are equal, apart from zero-weight channels. If
L_s=max_e ||H^(1/2)s_e||, then M_j<=L_s tau. Hence a second bound is
(q/2) ell_(x,T) L_s A r_Sigma. Unlike the square-root entropy estimate,
it remains bounded as the force diverges at fixed activity.

### R.4 Exact threshold for a monomolecular internal baseline

Now assume each internal base channel is X_u ↔ X_v; its chemostat
stoichiometry may be arbitrary and fixed. Suppose the undirected internal
graph is connected, so T=1-perp. Parallel driven channels are permitted.
Let

$$
 L_A=S\operatorname{diag}(A_e)S^T,\qquad
 E_A(w)=w^TL_Aw,\qquad
 V_j(w)=\sum_e|j_e|\,|s_e^Tw|.
$$

For an uncatalyzed channel,

$$
 J_0=\frac12\sum_e\left[-A_es_es_e^T+
           j_es_e(e_u+e_v)^T\right]H.
$$

The current part has zero quadratic form: its contribution at w is
sum_e j_e(w_v^2-w_u^2)/2
=sum_i w_i^2(Sj)_i/2=0. Thus

$$
 \operatorname{sym}K_0=-\frac12H^{1/2}L_AH^{1/2}.
 \tag{4.1}
$$

Combining (2.2) and (4.1), the exact worst directional quadratic form is

$$
 -\frac12 E_A(w)
 +\frac q2\operatorname{osc}(w)V_j(w).
 \tag{4.2}
$$

Define the dimensionless robustness constant

$$
 \boxed{\quad
 {\cal K}=\max_{w\ {\rm nonconstant}}
 { \operatorname{osc}(w)V_j(w)\over E_A(w)}.
 \quad}
 \tag{4.3}
$$

Adding a constant to w and rescaling w change neither the quotient.
Connectedness makes E_A positive modulo constants and ensures attainment.

The complete degree-q class is strictly dissipative in the frozen target
Fisher metric if and only if q K<1. At q K=1 an admitted monomial
allocation has a zero direction and none has a positive direction.
At q K>1 an admitted monomial allocation has a positive direction.
When all j_e=0, K=0 and every finite q is strictly dissipative.

The condition at q K>1 is failure of this common-metric contraction
property. It does not, in higher dimension, assert a dynamically unstable
eigenvalue. The two-species example below has only one tangent dimension,
where these notions do coincide.

#### R.4.1 A finite closed formula, without a continuous directional optimization

Let a_ik=e_i-e_k, let b_epsilon=S diag(j) epsilon, and let L_A^+ be the
Moore--Penrose inverse. Then

$$
 \boxed{
 {\cal K}=\frac12
 \max_{\substack{i\ne k\\\epsilon\in\{-1,1\}^m}}
 \left[
 |a_{ik}^TL_A^+b_\epsilon|
 +\sqrt{(a_{ik}^TL_A^+a_{ik})
             (b_\epsilon^TL_A^+b_\epsilon)}
 \right].}
 \tag{4.4}
$$

The absolute value can be omitted if all epsilon and -epsilon are both
included. Formula (4.4) is finite but exponentially large in the number
of channels; no polynomial-time complexity claim is made.

Proof. For fixed w, osc(w)=max_(i,k) a_ik^T w and
V_j(w)=max_epsilon b_epsilon^T w. Both finite sets are centrally
symmetric. Their product is the maximum of (a^Tw)(b^Tw) over pairs.
After quotienting out constants and writing y=L_A^(1/2)w, the problem
for one pair is the top Rayleigh quotient of
(u v^T+v u^T)/2, with u=L_A^(+1/2)a and
v=L_A^(+1/2)b. Its nonzero eigenvalues are
(u^Tv +/- ||u||||v||)/2. Since b and -b both occur, choose their
orientation so u^Tv>=0; the upper eigenvalue is attained, including
in one tangent dimension. Maximizing gives (4.4). This orientation
step avoids treating a spurious zero eigenvalue as an available direction
in the one-dimensional antiparallel case.

#### R.4.2 Extra conservation laws

The connected-graph hypothesis is essential for using L_A^+ for every
species pair. For a disconnected monomolecular graph, cross-component
catalysis can couple the tangent dynamics while preserving the mass of
each component. Set W=H im(S), choose any full-rank basis N of W, and put

$$
 G=N(N^TL_A N)^{-1}N^T.
$$

The restriction of L_A to W is positive definite. Formulas (4.3)--(4.4)
remain valid if w is restricted to W and L_A^+ is replaced by G.
The quotient and its value are independent of the chosen basis N.
Cross-component a_ik need not lie in im(S), so simply retaining L_A^+
would be incorrect. In the connected case, a_ik,b_epsilon are both
orthogonal to constants, and the G and L_A^+ bilinear forms agree on
them. For a general non-monomolecular baseline, (4.1) need not hold;
Sections 2--3, with an explicitly verified baseline gap, are the valid
general results.

### R.5 Transferable activity--entropy stability certificate

For the connected graph define its activity-weighted resistance diameter

$$
 R_{\max}=\max_{i\ne k}(e_i-e_k)^TL_A^+(e_i-e_k).
$$

The resistance inequality osc(w)^2<=R_max E_A(w), weighted
Cauchy--Schwarz V_j(w)<=sqrt(C_j E_A(w)), and the monomolecular bound
V_j(w)<=tau osc(w) give

$$
 {\cal K}\le
 \eta_j:=\min\{\sqrt{C_jR_{\max}},\,\tau R_{\max}\}
 \le
 \eta_\Sigma:=
 \min\{\sqrt{\Sigma R_{\max}/2},
             {\cal A}r_\Sigma R_{\max}\}.
 \tag{5.1}
$$

For every degree-q allocation,

$$
 \operatorname{sym}K
 \preceq
 -\frac12(1-q{\cal K})H^{1/2}L_AH^{1/2}.
 \tag{5.2}
$$

In particular q^2 Sigma R_max<2 is a simple sufficient certificate.
The sharper finite-force certificate is q eta_Sigma<1. If
lambda_A is the smallest positive eigenvalue of
H^(1/2)L_AH^(1/2), the frozen-metric local contraction rate is at least
(1-q eta_Sigma)lambda_A/2 when that expression is positive.

The law has three distinct contents:

1. Detailed balance gives exact rigidity, without a small-perturbation
   approximation.
2. At fixed target, graph and gross flows, the full fixed-degree Jacobian
   class collapses as entropy production tends to zero.
3. For a baseline with a nondegenerate activity gap, instability or loss
   of common-metric contraction needs a catalyst degree that diverges
   at least on the inverse-square-root entropy scale.

Gross activity alone does not fix graph resistance, the activity spectral
gap, or target concentration degeneration. Omitting those conditions
would make a purported uniform rate bound false.

### R.6 Two channels attain the resource scale and the nonlinear threshold

Take X+Y=2c, target X=Y=c. There are two parallel reversible X↔Y
channels whose target directional fluxes are respectively (f,b) and
(b,f), with f>b>0. Put

$$
 \phi=\log(f/b),\quad
 r={f-b\over f+b}=\tanh(\phi/2),\quad
 {\cal A}=2(f+b),\quad\tau=2(f-b),\quad
 \Sigma=\phi\tau.
$$

For the stabilizing assignment add qX to the positive-current channel
and qY to the negative-current channel. For the exchanged assignment
add qY and qX, respectively. Normalize rate constants at c as in
Section 1. With t=(X-Y)/(2c), the dynamical eigenvalues at t=0 are

$$
 \nu_{\rm stable}=-({\cal A}+q\tau)/c,\qquad
 \nu_{\rm exchanged}=(q\tau-{\cal A})/c.
 \tag{6.1}
$$

Both mechanisms have the same degree, target directional flux of each
channel, total activity and entropy production. The real critical degree
is

$$
 q_c=1/r=\coth(\phi/2).
 \tag{6.2}
$$

For integer degree, strict instability first becomes possible at
floor(q_c)+1; equality is the nonhyperbolic case if q_c is integral.
Here R_max=1/A, C_j=tau^2/A, r_Sigma=r and K=r.
Consequently the exact directional threshold and the refined entropy
certificate are both attained, at every force.

As phi tends to zero,

$$
 {\Sigma\over{\cal A}}=\phi\tanh(\phi/2)\sim{\phi^2\over2},
 \qquad
 q_c\sqrt{\Sigma/{\cal A}}
       =\sqrt{\phi/\tanh(\phi/2)}\longrightarrow\sqrt2.
 \tag{6.3}
$$

Thus the square-root entropy scale and the constant 2 in
q^2 Sigma R_max<2 cannot be improved uniformly in the near-equilibrium
regime. In each paired comparison the channel count and order are
matched exactly.

The sharpness claim also holds with integer chemical degrees, not merely
a continuous critical-degree parameter. Set q_n=n and
r_n=(1+1/n)/n for integers n>=2, fix A and c, and take
f_n=A(1+r_n)/4, b_n=A(1-r_n)/4. Both directional fluxes are positive.
Then q_n r_n=1+1/n>1, so the exchanged model is genuinely unstable, while

$$
 q_n^2{\Sigma_n\over{\cal A}}
 =2(1+1/n)^2\,{\operatorname{artanh}r_n\over r_n}
 \longrightarrow2.
$$

Thus replacing 2 by any larger universal constant would incorrectly
certify a member of this integer-degree sequence as contractive and
stable. Within each paired comparison the degree and all target channel
fluxes are identical; the sequence increases their common degree.

#### R.6.1 Global classification in this two-channel family

For q>1, the nonzero equilibria of the exchanged assignment satisfy

$$
 t=r\tanh(q\operatorname{artanh}t),\qquad -1\lt t<1.
 \tag{6.4}
$$

For t>0, h_q(t)=tanh(q artanh(t))/t decreases strictly from q to 1.
To check this, set u=artanh(t)>0. The sign of h_q' is the sign of
q sinh(2u)-sinh(2qu), which is negative because sinh(v)/v is strictly
increasing for v>0. Since r<1, the requested crossing value 1/r is
strictly above the endpoint limit 1. It follows that:

- qr<1: the center is the unique globally attracting equilibrium;
- qr=1: the center remains globally attracting, with cubic leading
  decay and no positive exponential asymptotic rate;
- qr>1: the center is unstable and there are exactly two stable
  nonzero equilibria, one on each side.

The stabilizing assignment has the unique globally attracting center
for every q, since its net flux has the sign of t. Positive invariance
also follows directly from the finite inward vector field at the
endpoints. For integer q>=1, the exchanged field at t=+1 is
-2^(q+1)b/c and at t=-1 is +2^(q+1)b/c; the stabilizing field has the
same signs with b replaced by f.
For q=0 or q=1 the exchanged mechanism is globally attracting for
every allowed finite force; qr=1 cannot occur with q=1 and b>0.
For q=2 the nonzero equilibria are exactly
t=+/-sqrt(2r-1).

The pitchfork and autocatalytic mechanism themselves are familiar
ingredients. Here their threshold is located exactly on the stated
information-preserving resource boundary, and the network criteria
(4.3)--(5.2) specify the corresponding general local restriction.

---

## Part G. Four distinct cubic channels with identical microscopic resources and different exact global rates

The resource bounds of Part R give the general local principle. This
explicit one-dimensional family permits separate global proofs. Familiar
autocatalytic pitchforks are not claimed as a new phenomenon.

### G.1 Definition of the paired networks

The internal species are X,Y, with X+Y=2. The chemostats are fuel F and waste
W, held at [F]=7 and [W]=1. All standard chemical potentials can be chosen
equal. For each reversible full reaction, the same positive microscopic
multiplier kappa_e is used in both directions, so the construction is
consistent with these chemostat affinities.

For the main, globally contracting family choose

$$
 0\lt \delta\le1/4,\qquad
 \rho={2(1-\delta)\over3},\qquad
 b_\delta={1-4\delta\over3}=2\rho-1.
$$

The target is x*=(1,1). The paired microscopic multipliers are

$$
 (\kappa_1,\kappa_2,\kappa_3,\kappa_4)
       =(\rho,1-\rho,\rho,1-\rho).
$$

The four reactions in each network are distinct, even when a reversible
reaction is identified with its orientation reversal.

| Channel | Fast network | Slow network | Multiplier |
|---|---|---|---|
| 1 | 3X+F ↔ 2X+Y+W | X+2Y+F ↔ 3Y+W | rho |
| 2 | 2X+Y+F ↔ X+2Y+W | 2X+Y+F ↔ X+2Y+W | 1-rho |
| 3 | X+2Y+W ↔ 3Y+F | 3X+W ↔ 2X+Y+F | rho |
| 4 | 2X+Y+W ↔ X+2Y+F | 2X+Y+W ↔ X+2Y+F | 1-rho |

Every forward and reverse internal monomial has degree three. Every full
reaction complex, including its one chemostat molecule, has degree four.
This is an ideal higher-order mass-action realization; it is not asserted
to be an elementary enzyme mechanism.

Each reaction is obtained from the internal conversion X↔Y by adding a
common internal degree-two catalyst complex to both sides. Fast uses
(2X,X+Y,2Y,X+Y); slow uses (2Y,X+Y,2X,X+Y). The microscopic multiplier of
every corresponding channel is identical in the two networks. Thus this
particular example requires neither a target-dependent rate normalization
nor a change in its rate constants between the pair.

### G.2 Exactly matched information and resources

The following statements hold for every fixed delta in the specified range.

#### G.2.1 Stoichiometry and order

In the species order (X,Y,F,W), channels 1,2 have full stoichiometric column
(-1,1,-1,1), and channels 3,4 have (-1,1,1,-1), in both networks.
The two full conservation laws are X+Y and F+W. The internal conserved
mass, target, channel count and forward/reverse order of every label agree.
The fuel/waste conservation statement refers to the full reaction system;
in the chemostatted dynamics their activities are externally maintained.

#### G.2.2 Microscopic target directional fluxes

At X=Y=1, the forward/reverse flux pairs, label by label, are

$$
 (f_1,b_1)=(7\rho,\rho),\quad
 (f_2,b_2)=(7(1-\rho),1-\rho),\quad
 (f_3,b_3)=(\rho,7\rho),\quad
 (f_4,b_4)=(1-\rho,7(1-\rho)).
 \tag{2.1}
$$

This is equality at the microscopic label level, not just after merging
channels. Channels 1,2 have affinity log(7), while 3,4 have affinity
-log(7). Their currents sum to zero, so x* is stationary.

The total paired prefactor inventory, target gross activity and target
entropy production are

$$
 \sum_{e=1}^4\kappa_e=2,\qquad
 {\cal A}=\sum_e(f_e+b_e)=16,\qquad
 \Sigma=\sum_e(f_e-b_e)\log(f_e/b_e)=12\log7.
 \tag{2.2}
$$

If forward and reverse rate constants are counted separately, the inventory
is 4 in both networks. All these totals are independent of delta.
The per-label vector (2.1) varies with delta but matches exactly within each
fast/slow pair. Even the combined directional fluxes within each affinity
class remain fixed across delta.

Moreover

$$
 1/3<1-\rho\le1/2\le\rho<2/3,\qquad
 \max_e\kappa_e/\min_e\kappa_e\le2.
$$

Non-strict endpoint bounds [1/3,2/3] are convenient and valid uniformly.
No microscopic multiplier or target flux vanishes as delta tends to zero.
The limiting slow dynamics loses hyperbolicity by cancellation, while all
listed material resources remain nondegenerate.

#### G.2.3 Full positive stationary attainable set and complete probes

Here, as in the baseline probe model, the attainable set is the union over
independently variable positive channel multipliers, with chemostats fixed.
The current of a positive-affinity channel is a positive catalyst monomial
times (7X-Y), and that of a negative-affinity channel is a positive
catalyst monomial times (X-7Y).

At a positive state, all catalyst monomials are positive. Positive channel
weights can sum to zero exactly when

$$
 1/7\lt Y/X<7.
 \tag{2.3}
$$

Indeed the positive-affinity group then has positive current and the
negative-affinity group negative current; choose arbitrary positive weights
inside each group and rescale one entire group to balance. Outside the
interval all nonzero currents have one sign. At either endpoint one group
is zero and the other has a strict sign, so no positive choice balances.

Thus the full positive stationary attainable set is identical, before any
convexification. On X+Y=2 it is the same open interval of compositions.
The conclusion also holds if the sum of freely variable multipliers is
fixed at 2, because a common positive rescaling normalizes that sum without
affecting stationarity.

The full stoichiometric matrix and reservoir parameters also agree.
Consequently the two networks have the same complete probe interval map,
and the same image of this attainable set under every admissible probe
observable. This assertion concerns the usual positive-prefactor
attainability class. It does not impose the entire target vector (2.1)
while scanning other states, and it does not claim the same attainable
set under arbitrary additional bounds on every individual multiplier.

For the main delta>0 family, both networks at their specified fixed
multiplier vector also have exactly the same stationary set: the single
point x*. The stronger delta<0 extension below has different fixed-parameter
stationary sets, while retaining the same probe attainability class.

### G.3 Exact global reduction

Use the mass coordinate

$$
 t=(X-Y)/2,\qquad X=1+t,\quad Y=1-t,\quad -1\lt t<1.
$$

The uncatalyzed positive and negative affinity currents are 6+8t and
-6+8t. Since dt/ds=dX/ds, where s denotes physical time, direct expansion
gives

$$
 \boxed{
 {dt_{\rm fast}\over ds}
      =-16t[(2-\delta)+b_\delta t^2],\qquad
 {dt_{\rm slow}\over ds}
      =-16t[\delta+b_\delta t^2].
 }
 \tag{3.1}
$$

For clarity, the degree-two stabilizing pair contributes the current
16t(5/2+t^2), the exchanged pair contributes 16t(-1/2+t^2), and the
common XY-catalyzed pair contributes 16t(1-t^2). Weighting the first
or second pair by rho and the last by 1-rho gives (3.1).

For $0\lt\delta\le1/4$, both coefficients a and b in

$$
 F_{a,b}(t)=-16t(a+bt^2)
 \tag{3.2}
$$

are nonnegative, with a>0. The vector field points inward at both
endpoints, has the sign opposite to nonzero t, and has no other zero.
Solutions exist globally, stay in (-1,1), and converge to t=0.

### G.4 Exact rate definitions, kept distinct

Let Phi_s denote the flow of (3.2). The following are three distinct
properties. For this particular family their best exponents all equal
16a; that equality is proved for each metric and not inferred from the
target linearization alone.

#### G.4.1 Uniform convergence to the target in a fixed norm

Define

$$
 \lambda_{\rm target}
 =\sup\{\lambda:
 |\Phi_s(t_0)|\le e^{-\lambda s}|t_0|
 \text{ for all }s\ge0,\ -1\lt t_0<1\}.
$$

Since d|t|/ds=-16|t|(a+bt^2)<=-16a|t|,
lambda_target>=16a. The derivative at the equilibrium is F'(0)=-16a.
Taking t_0 to zero in the alleged uniform estimate gives
exp(-16as)<=exp(-lambda s), so lambda<=16a. Therefore
lambda_target=16a.

The Euclidean composition distance to x* is sqrt(2)|t|, so the same
exponent applies. The frozen Fisher norm at x*=(1,1) is exactly the
Euclidean norm. Allowing a fixed finite prefactor in front of the
exponential does not permit a larger asymptotic exponent: the magnitude of every nonzero
trajectory has a positive finite multiple of exp(-16as) as its leading
large-time asymptotic.

#### G.4.2 Contraction between arbitrary trajectories in a fixed norm

Define

$$
 \lambda_{\rm pair}
 =\sup\{\lambda:
 |\Phi_s(t_0)-\Phi_s(u_0)|
 \le e^{-\lambda s}|t_0-u_0|
 \text{ for all }s\ge0,\ t_0,u_0\in(-1,1)\}.
$$

Here F'(t)=-16(a+3bt^2)<=-16a. The scalar mean-value theorem and
Gronwall give lambda_pair>=16a. Taking both initial values to zero
gives the opposite bound. Thus lambda_pair=16a, also in the full
Euclidean or frozen target-Fisher composition norm.

#### G.4.3 Contraction in the state-dependent Fisher--Rao metric

This requires a separate argument. On the mass slice, the full variable
Fisher metric is

$$
 ds_{\rm FR}^2={dX^2\over X}+{dY^2\over Y}
             ={2\,dt^2\over1-t^2}.
$$

Set theta=arcsin(t). The intrinsic distance is

$$
 d_{\rm FR}(t,u)=\sqrt2\,|\arcsin(t)-\arcsin(u)|.
$$

The transformed vector field is

$$
 {d\theta\over ds}=-16\tan\theta(a+b\sin^2\theta),
$$

and its derivative is

$$
 -16\left[
 a\sec^2\theta+
 b\big(\tan^2\theta+2\sin^2\theta\big)\right]\le-16a.
$$

The same scalar contraction proof now establishes pairwise Fisher--Rao
contraction with exponent 16a. The derivative at theta=0 proves
optimality. This also gives the best Fisher--Rao target-convergence
exponent. These variable-metric conclusions are specific to the displayed
one-dimensional proof; the general network analysis in Part R makes only local,
frozen-metric claims.

#### G.4.4 The paired rates

Consequently, for all three precisely defined rate notions,

$$
 \boxed{\quad
 \lambda_{\rm fast}=16(2-\delta),\qquad
 \lambda_{\rm slow}=16\delta,\qquad
 {\lambda_{\rm fast}\over\lambda_{\rm slow}}
          ={2-\delta\over\delta}\longrightarrow\infty.
 \quad}
 \tag{4.1}
$$

This holds at fixed channel count, identical channel-by-channel reaction
orders, target, conserved mass, full stoichiometry, complete probes,
paired microscopic rate constants, paired target directional fluxes,
total prefactor inventory, total target activity, total target entropy
production and uniformly bounded contrast.

### G.5 Exact hitting times and their limits

An asymptotic rate ratio need not be a finite-accuracy completion-time
ratio. This family makes the distinction explicit.

Let $0\lt\epsilon\lt|t_0|\lt1$ and $a>0,b\ge0$. Squaring (3.2), z=t^2 obeys
z'=-32z(a+bz), with solution

$$
 z(s)={a z_0e^{-32as}
       \over a+bz_0(1-e^{-32as})}.
 \tag{5.1}
$$

The first time at which |t|<=epsilon is exactly

$$
 \boxed{\quad
 T(a,b;t_0,\epsilon)=
 {1\over32a}
 \log{t_0^2(a+b\epsilon^2)
       \over\epsilon^2(a+bt_0^2)}.
 \quad}
 \tag{5.2}
$$

The same formula applies for negative t_0 by symmetry.

#### G.5.1 Fixed absolute accuracy

For the slow network, delta tends to zero with fixed nonzero t_0 and
fixed epsilon. Since b_delta tends to 1/3, (5.2) has the finite limit

$$
 T_{\rm slow}\longrightarrow
 {3\over32}\left({1\over\epsilon^2}-{1\over t_0^2}\right).
 \tag{5.3}
$$

It is the exact hitting time of the critical cubic equation
t'=-(16/3)t^3. The fast hitting time also has a finite limit,
obtained by inserting a=2,b=1/3 into (5.2). Therefore no claim of a
diverging hitting-time ratio at a fixed absolute tolerance follows
from (4.1).

#### G.5.2 Accuracy on the crossover scale

Take epsilon=c_0 sqrt(delta), with c_0>0 fixed and t_0 fixed nonzero.
For sufficiently small delta this is below |t_0|. Then

$$
 T_{\rm slow}\sim
 {1\over32\delta}\log(1+3/c_0^2),\qquad
 T_{\rm fast}\sim {1\over64}\log(1/\delta),
$$

and

$$
 {T_{\rm slow}\over T_{\rm fast}}
 \sim {2\log(1+3/c_0^2)\over\delta\log(1/\delta)}
 \longrightarrow\infty.
 \tag{5.4}
$$

This is a precise finite-accuracy manifestation of the slow linear
region: its width is of order sqrt(delta). It does not replace the
fixed-accuracy qualification above.

### G.6 Bounded-resource extension through a global bifurcation

Allow -1/4<=delta<=1/4. Then
rho is in [1/2,5/6] and every microscopic multiplier lies in
[1/6,5/6], so contrast is at most 5. All resource identities (2.1)--(2.2),
all stoichiometry/order matches and the probe attainable-set equality
remain valid. The fast system remains globally contracting, with
rate 16(2-delta).

The slow system has the exact trichotomy:

- delta>0: unique globally attracting center, with exact exponential
  contraction rate 16delta;
- delta=0: unique globally attracting center, with cubic algebraic
  decay and best exponential contraction rate zero;
- delta<0: unstable center and two stable equilibria
  t=+/-sqrt(-3delta/(1-4delta)). Every positive initial t converges
  to the positive equilibrium; every negative one to the negative
  equilibrium. Their dynamical eigenvalue is 32delta<0, so their
  local decay rate is -32delta.

This is a classification of the displayed globally invariant interval,
not merely a local bifurcation assertion. In the delta<0 regime the
specified fixed-parameter stationary sets differ between the networks;
the invariant complete-probe object is the union over positive kinetic
prefactors, as defined in Section 2.

### G.7 Scope and non-conclusions

The claim fixes the actual microscopic prefactor or target-flux vector
within each paired comparison. It establishes that the listed observations
and resources do not determine the global relaxation exponent, and do
not give a positive uniform lower bound over the allowed catalyst
placements and matched instances.

It does not prove that the two mechanisms have separated best rates
when all channel allocations may be redesigned under only one total
activity constraint. Redesigning rho can remove the slow network's
near-critical allocation. An all-allocation optimum is a different
optimization problem and is not inferred from this example.

It also does not state that every transient, every fixed-tolerance
settling time, or every nonlinear observable differs by the rate ratio.
Equations (5.2)--(5.4) state exactly which operational comparison holds.

The mathematical ingredients include standard scalar contraction,
mass-action catalyst multiplication and a familiar pitchfork. The
comparison concerns the simultaneous matching of the listed chemical
observations and resources, the exact contraction exponents and the
separate precision dependence of hitting times.

---

## Part B. Static attainability and sharp relaxation design

This part supplies the complete paired-mechanism, static-attainability, finite-resource and relaxation-design arguments used elsewhere. Theorem and equation numbers are local to Part B. Sections B.1–B.6 establish the static and stable-capability geometry; Sections B.7–B.9 address allocation, finite contrast and operational consequences.

### B. Abstract

Complete scalar concentration ranges can agree for two reaction mechanisms even when their joint stable capabilities differ. We determine how a fixed total kinetic budget changes the dynamical content of this ambiguity. For a shared-pool mass-action family with arbitrary heterogeneous targets, we solve the optimization over all positive autonomous channel allocations whenever an explicit balance criterion holds. The exact minimum budget for a prescribed local spectral gap is an additive closed expression in the target concentrations. The criterion is necessary and sufficient for that expression to be optimal. At driving ratio $K>1$, every attainable target satisfies it once the number of modules reaches the sharp uniform threshold $1+\lceil\sqrt K\rceil$. Two mechanisms with the same complete stationary interval data, mass and total budget have different optimized relaxation rates even at a common attainable target; their ratio is unbounded in the dilute large-system limit and their speed ranking reverses at an exact concentration threshold. A finite common kinetic contrast breaks exact interval equivalence. We prove that the complete normalized data distance is of order $1/R$, independently of system size, and obtain a constrained optimum and bounded-error decision limits under the same resource class. A control using the original channels' gross activity at the common target makes the two optimal numerical rates equal, while their attainment differs. This explicitly locates the resource dependence of the prefactor-budget separation. All baseline joint-realizability results are retained with their original hypotheses. The rates are local asymptotic decay exponents; total prefactors have a specified ideal catalytic interpretation, not an unrestricted interpretation as power or general enzyme cost. Weighted-regression geometry, fastest-mixing semidefinite design and balanced-vector geometry are used as established tools.

### B. Reading map and contribution boundary

Sections 1--6 specify the paired chemical mechanisms and prove the complete stationary-interval and stable-capability results used throughout. Section 7 contains the principal new resource theorem: every target-realizing parameter vector is reduced to two positive numbers per module, and a sharp geometric criterion yields the all-allocation optimum. Section 8 treats the distinct finite-contrast observation model, including its precision normalization and its genuine leakage of mechanism information. Section 9 states the resulting operational inference limits and a carefully specified ideal catalyst implementation.

The general tools have clear predecessors. Positive weighted least-squares geometry [3,4], finite-dimensional spectral design and its geometric dual [13], and balanced-vector correlation-matrix criteria [14] are not claimed as new. Our contribution is the explicit solution and exact balance-to-optimality equivalence for this stoichiometrically constrained mass-action design problem, its sharp drive-dependent domain threshold, and the optimized dynamical separation between mechanisms with identical static summaries. The complete finite-contrast data law is proved separately. Literature comparison is bounded and does not certify global priority.

The total $M$ concerns the reacting core. The total budget $B$ concerns positive, time-independent effective prefactors after one fixed concentration and time normalization. A local spectral gap, global attraction, and a uniform finite-amplitude settling time are different quantities; only the first is optimized here. The shared-pool formulas use $n\ge2$ where transverse modes are essential, and the all-target uniform count is stated explicitly.

### B.1 Question, model and scope

Knowing every permitted range of one observable is different from knowing which observables can occur together. Here the observables are logarithms of concentration monomials. A chemical probe with internal stoichiometric vector $p_0$ reads $p_0^T\log x$, up to a fixed energetic offset. Changing a reversible channel's common prefactor preserves its forward/reverse ratio but can alter the stationary concentrations. The question is whether all exact scalar ranges, taken together, determine the set of stable concentrations that one common prefactor choice can produce.

The probe construction and necessary thermodynamic inequalities of Liang, De Los Rios and Busiello [1, Eqs. (24), (29) and Sec. IV.C] provide the starting point. Their inference test is explicitly one-sided. We do not attribute a joint-sufficiency conjecture to that work. Earlier linear and catalytic bounds include [2,6,8]. Nonconvex thermodynamic feasibility and sign-compatible stationary fluxes are also established subjects [5]. Likewise, the geometry of all positive weighted-regression estimates predates the present chemical question [3,4].

Global concentration ranges have already been distinguished from joint feasibility in nonconvex metabolic concentration spaces [9, discussion following Eqs. (78)--(79)]. Shared-species composition of reaction networks [10], stability analysis of decomposed networks with shared species [11], and the assembly of full-network steady states by matching shared concentrations [12] are also established tools. Our contribution is the paired quantitative conclusion under all the stated conditions: identical complete scalar intervals, common physical conservation and drive, a stable capability separation for every size, and an interior realization with uniform finite positive prefactors. Neither interval insufficiency nor shared-species composition alone is claimed as new.

All concentrations and time are nondimensionalized once and for all. Let $S_0\in\mathbb Z^{N\times m}$ be the internal stoichiometric matrix, of rank $d\ge1$, with one oriented column per reversible channel. Choose a rational factorization

$$
S_0=RS,\qquad R\in\mathbb Q^{N\times d},\quad
S\in\mathbb Q^{d\times m},                                      \tag{1}
$$

where $R$ has full column rank and $S$ has full row rank. The positive compatibility class through $x^0>0$ is

$$
\mathcal C=(x^0+\operatorname{im}R)\cap\mathbb R_{>0}^N.
$$

Write $u=R^T\log x$. Fixed standard chemical potentials and chemostatted chemical potentials determine $h\in\mathbb R^m$. With the chosen orientations, the dimensionless affinities are

$$
a(u)=h-S^Tu.
$$

For channel $e$, let $\beta_e$ be its internal product complex. Its net mass-action current can be written

$$
J_e=\kappa_e x^{\beta_e}\bigl(e^{a_e(u)}-1\bigr),\qquad
\kappa_e>0.                                                     \tag{2}
$$

Chemostatted monomials are absorbed into the positive effective reverse prefactor $\kappa_e$. A choice of all $\kappa_e$ is constant in time. The choices are independent across channels; there is no shared-enzyme constraint, fixed dissipated-power constraint, or feedback control. Local detailed balance is assumed to come from a consistent full reaction model, not from arbitrary thermodynamic assignments to a closed system.

Define the stationary attainable set in reduced log coordinates by

$$
\mathcal U(S,h)=
\{u: \exists x\in\mathcal C,\ R^T\log x=u,
             \exists\kappa\in\mathbb R_{>0}^m,\ S_0J(x;\kappa)=0\}.
                                                                    \tag{3}
$$

The general results below concern positive stationary states, whether stable or unstable. Stability is proved separately for the two explicit mechanisms. All closures and convex hulls are in finite-dimensional real space. Endpoints of scalar intervals may require limiting prefactors and need not be attained by strictly positive finite parameters.

#### Main conclusion

There exist two finite reversible mass-action mechanisms with identical internal species, full real conservation structure, fixed fuel drive and all exact scalar chemical-probe intervals, but different joint stable steady-state attainable sets. One mechanism realizes every point in the common envelope interior as a locally exponentially stable steady state, while the other excludes an open subset of that interior for every positive choice of kinetics.

Sections 2 and 3 prove this statement. Section 4 supplies exact rational certificates and a common bounded dimensionless prefactor constraint. Section 5 explains the information boundary and the assumptions under which it holds. Section 6 proves a connected arbitrary-size amplification, including an interior core with uniform finite positive prefactors and an exact decision-risk consequence.

### B.2 What the complete probe family records

#### B.2.1 A global coordinate on each positive compatibility class

**Lemma 1 (classical entropy coordinate).** The map $x\mapsto R^T\log x$ is a bijection from $\mathcal C$ onto $\mathbb R^d$.

**Proof.** For a prescribed $u$, choose $\ell\in\mathbb R^N$ with $R^T\ell=u$, possible because $R^T$ is surjective. On the closed nonnegative affine class

$$
\overline{\mathcal C}_+=
(x^0+\operatorname{im}R)\cap\mathbb R_{\ge0}^N
$$

minimize

$$
F_\ell(x)=\sum_i x_i(\log x_i-1)-\ell^Tx,
\qquad 0\log0:=0.
$$

This function is continuous, bounded below and coercive: each scalar summand grows faster than linearly at infinity and is bounded below on $[0,\infty)$. A minimizing sequence therefore has a bounded subsequence, whose limit lies in the closed feasible set. The minimum is attained. A boundary minimizer is impossible. Indeed, move from a boundary point toward the strictly positive $x^0$ by $x(\varepsilon)=(1-\varepsilon)x+\varepsilon x^0$. The formerly zero coordinates contribute $c\varepsilon\log\varepsilon+O(\varepsilon)$ with $c>0$, while all initially positive coordinates contribute only $O(\varepsilon)$. Thus $F_\ell$ strictly decreases for small positive $\varepsilon$.

At the resulting positive minimizer, variations in $\operatorname{im}R$ give $R^T(\log x-\ell)=0$, hence $R^T\log x=u$. To prove uniqueness, suppose $x-x'=Rq$ and both points have the same image. Then

$$
0=q^TR^T(\log x-\log x')
 =\sum_i(x_i-x_i')(\log x_i-\log x_i').
$$

Every summand is nonnegative and vanishes only when its two arguments agree. Therefore $x=x'$. This proves the lemma. $\square$

This is an entropy-duality form of classical Birch geometry; see [7, Proposition 10] for its chemical context. It is a coordinate fact, not a stability assertion for arbitrary driven networks.

#### B.2.2 Exact positive-weight realization

Define

$$
\psi(t)=
\begin{cases}(e^t-1)/t,&t\ne0,\\1,&t=0.\end{cases}
$$

It is strictly positive. Equation (2) becomes $J_e=w_ea_e$, where $w_e=\kappa_ex^{\beta_e}\psi(a_e)>0$. Conversely, for any fixed positive target $x$ and any $w>0$, setting

$$
\kappa_e=\frac{w_e}{x^{\beta_e}\psi(a_e)}>0                       \tag{4}
$$

produces that current at the target. These are ordinary constant prefactors once the target is selected. In particular, zero affinity is allowed and does not require closing a channel.

**Proposition 2 (exact representation).** For $W=\operatorname{diag}(w_1,\ldots,w_m)$,

$$
\mathcal U(S,h)=
\left\{(SWS^T)^{-1}SWh:\ w_e>0\ \text{for every }e\right\}.       \tag{5}
$$

**Proof.** Since $R$ is injective, $S_0J=0$ is equivalent to $SJ=0$. Equations (2) and (4) therefore make stationarity equivalent to

$$
SW(h-S^Tu)=0.                                                   \tag{6}
$$

For nonzero $z$, $z^TSWS^Tz=\sum_e w_e(s_e^Tz)^2>0$, since the columns $s_e$ span $\mathbb R^d$. Thus the matrix is invertible and (6) has exactly the solution in (5). Lemma 1 supplies the corresponding unique concentration point in the prescribed class; (4) supplies finite positive kinetics. Both implications follow. $\square$

At a given candidate $u$, joint realization is consequently a finite linear feasibility problem in $w$. Strict positivity can be replaced by $w_e\ge1$ in (6), because any strictly positive solution can be scaled by the reciprocal of its smallest component. This equivalence is for the unconstrained-prefactor model (3); it does not impose an arbitrary resource budget for free.

#### B.2.3 Classical basis geometry

Let $\mathfrak B$ be the nonempty finite family of size-$d$ column sets $B$ for which $\det S_B\ne0$. Define

$$
u_B=(S_B^T)^{-1}h_B,
\qquad P(S,h)=\operatorname{conv}\{u_B:B\in\mathfrak B\}.          \tag{7}
$$

**Lemma 3 (weighted-regression identity).** For every positive $w$,

$$
u(w)=\sum_{B\in\mathfrak B}q_B(w)u_B,
\qquad
q_B(w)=\frac{\det(S_B)^2\prod_{e\in B}w_e}
 {\sum_{C\in\mathfrak B}\det(S_C)^2\prod_{e\in C}w_e}.            \tag{8}
$$

All $q_B$ are positive and their sum is one. Moreover,

$$
\operatorname{conv}\overline{\mathcal U(S,h)}=P(S,h).            \tag{9}
$$

**Proof.** Cauchy--Binet gives the denominator in (8) as $\det(SWS^T)$. To compute coordinate $i$ by Cramer's rule, replace column $i$ of $SWS^T$ by $SWh$. The resulting matrix is $SWT_i$, where $T_i$ is $S^T$ with column $i$ replaced by $h$. Cauchy--Binet and Cramer's rule on each $S_B^T$ give the numerator $\sum_B\det(S_B)^2(\prod_{e\in B}w_e)(u_B)_i$. This proves (8).

It follows that $\mathcal U\subseteq P$. For a fixed basis $B$, take $w_e=1$ on $B$ and $w_e=\varepsilon>0$ off $B$. Every other basis weight has at least one factor $\varepsilon$, so $q_B\to1$ and $u(w)\to u_B$ as $\varepsilon\downarrow0$. All vertices used in (7) lie in $\overline{\mathcal U}$. The finite convex hull $P$ is compact, proving (9). $\square$

The determinant formula and convex-hull principle are classical [3]. The broader geometry of the complete weighted-regression set was studied earlier by Gilstein and Leamer [4]. We include the proof to fix the positive-weight and boundary conventions, not to claim a new regression theorem.

#### B.2.4 Matching support-minimal probes to basis values

For a reduced probe direction $p\in\mathbb R^d$, a pathway is a vector $\alpha\in\mathbb R^m$ satisfying $S\alpha=p$. Both signs of a channel coefficient are allowed because every channel is reversible. A pathway is support-minimal when no other solution has a proper subset of its nonzero coordinates. For $p=0$, the empty pathway is the unique support-minimal solution. With fixed energetic offsets, the logarithmic endpoints of the probe inequality are the extrema of $h^T\alpha$ over these pathways. This is the support-minimal extended-cycle construction in [1], with the appended probe coefficient fixed to $-1$.

**Lemma 4 (pathway-basis correspondence).** For each $p$, the set of pathway values is exactly

$$
\{h^T\alpha:\ S\alpha=p,\ \alpha\text{ support-minimal}\}
 =\{p^Tu_B:B\in\mathfrak B\}.                                  \tag{10}
$$

**Proof.** A support-minimal solution has linearly independent supporting columns. Otherwise a nonzero dependence $z$ supported there permits replacing $\alpha$ by $\alpha-tz$, with $t$ chosen to cancel one nonzero entry and with no new entries created. Extend its independent support to a column basis $B$. The basis solution has the same coefficients, padded by zeros. Hence

$$
h^T\alpha=h_B^TS_B^{-1}p=p^Tu_B.
$$

Conversely, the solution supported on a basis has an independent nonzero support. A solution with a proper subset would yield a nonzero dependence within that support, which is impossible. Thus its zero entries can be removed and the remaining pathway is support-minimal. In the extended internal matrix, its support plus the probe is a circuit: independent original support excludes a smaller dependence not containing the probe, while pathway minimality excludes a smaller dependence containing it. For $p=0$ both sides of (10) are $\{0\}$. $\square$

**Theorem 5 (complete interval map).** The intersection of all support-minimal scalar probe bounds is

$$
\left\{u:\min_{B\in\mathfrak B}p^Tu_B\le p^Tu
                  \le\max_{B\in\mathfrak B}p^Tu_B
                  \ \text{for every }p\right\}
 =P(S,h)=\operatorname{conv}\overline{\mathcal U(S,h)}.            \tag{11}
$$

For each $p$, its actual attainable scalar range is a singleton if the values $p^Tu_B$ are all equal, and otherwise is exactly

$$
\left(\min_B p^Tu_B,\ \max_B p^Tu_B\right).                      \tag{12}
$$

**Proof.** Lemma 4 identifies the endpoint family. A compact convex set is the intersection of its supporting halfspaces, so (7) and finite-dimensional separation prove the first equality in (11); Lemma 3 proves the second. Formula (8) makes every nonconstant scalar value strictly between the two endpoints. The map $w\mapsto u(w)$ is continuous on the path-connected positive orthant, so its projection under $p^T$ is an interval. The basis limits in Lemma 3 approach both endpoints. The interval must therefore be precisely (12). The constant case follows directly from (8). $\square$

There are two physical details behind the quantifier “every $p$.” First, a full chemical probe must lie in the real column space of the full internal-plus-external stoichiometric matrix. Every rational reduced direction $p$ has a rational internal pathway solution. Using the same coefficients on the full columns gives a full rational probe; multiplication by an integer makes its stoichiometry integral. Its positive and negative parts are legitimate product and reactant complexes. Second, if the probe has a fixed external energetic offset $h_p$, its affinity is $h_p-p^Tu$, and an extended cycle has offset $h^T\alpha-h_p$. The known $h_p$ cancels when the bound is expressed for $p^Tu$. No external direction has been silently discarded. Rational directions are dense, and the support function of the finite polytope is continuous, so these integer-realizable probes give the same intersection in (11). For a nonzero full probe required not to be an original channel, a sufficiently large integer multiple avoids the finitely many original columns without changing its homogeneous inequality. The zero probe gives only a tautology and is unnecessary for the intersection.

Throughout, complete interval data mean the numeric lower/upper functions indexed by common rational reduced directions, or equivalently by full integer probes that are legal for both candidate mechanisms after homogeneous rescaling. The data do not include a list indicating which reactions are original channels. Mechanism-specific omissions in a raw probe catalogue would themselves reveal structural information and are outside this summary.

The theorem identifies precisely the information in this interval map. It does not assert $\overline{\mathcal U}=P$, convexity of $\mathcal U$, or stability of every point of $\mathcal U$.

### B.3 Two mechanisms with identical intervals

Fix $L>0$, $K=e^L$ and $A=e^{L/2}=\sqrt K$. Three internal species have concentrations $x,y,z>0$ and conserved total $x+y+z=M>0$. In the common coordinates

$$
u=\log(y/x),\qquad v=\log(z/x),
$$

the inverse map is $(x,y,z)=M(1,e^u,e^v)/(1+e^u+e^v)$. Define the closed parallelogram

$$
P=\{(u,v):0\le u\le L,\ (u-L)/2\le v\le u/2\}.                \tag{13}
$$

#### B.3.1 A linear mechanism with a joint gap

Mechanism A has four independent reversible channels, with effective net currents

$$
J_1=k_1(x-y),\quad J_2=k_2(Kx-y),\quad
J_3=k_3(x-z),\quad J_4=k_4(y/A-z),\qquad k_i>0.                 \tag{14}
$$

The dynamics is $\dot x=-J_1-J_2-J_3$, $\dot y=J_1+J_2-J_4$, $\dot z=J_3+J_4$. Its reduced data are

$$
S_A=\begin{pmatrix}1&1&0&-1\\0&0&1&1\end{pmatrix},\qquad
h_A=(0,L,0,-L/2)^T.                                           \tag{15}
$$

**Proposition 6 (exact capability of A).** Its attainable set is

$$
\begin{aligned}
\mathcal U_A={}&\{0\lt u\lt L/2,\ u-L/2\lt v\lt 0\}\\
 &\cup\{(L/2,0)\}\\
 &\cup\{L/2\lt u\lt L,\ 0\lt v\lt u-L/2\}.                                \tag{16}
\end{aligned}
$$

For every fixed positive $k$, its unique positive normalized steady state is globally exponentially attractive on the nonnegative total-$M$ simplex.

**Proof of the attainable set.** Let $r=y/x$, $s=z/x$ and $c=k_3k_4/(k_3+k_4)>0$. Solving the $z$ and $y$ balances gives

$$
r=\frac{k_1+Kk_2+c}{k_1+k_2+c/A},\qquad
s=\frac{k_3+k_4r/A}{k_3+k_4}.                                 \tag{17}
$$

The first ratio is strictly greater than 1 because its numerator minus denominator is $(K-1)k_2+c(1-1/A)>0$. It is strictly smaller than $K$ because $K$ times the denominator minus the numerator is $(K-1)k_1+c(K/A-1)>0$. The second ratio lies strictly between $1$ and $r/A$ unless $r=A$, in which case $s=1$. Taking logarithms proves necessity in (16).

For sufficiency, take $1\lt r\lt K$ with $r\ne A$ and $s$ strictly between $1$ and $r/A$. Put

$$
t=\frac{s-r/A}{1-r/A}\in(0,1),\quad
k_3=\frac1{1-t},\quad k_4=\frac1t,
$$

$$
k_1=\frac{|r/A-1|+1}{r-1},\qquad
k_2=\frac{r/A-1+k_1(r-1)}{K-r}.                                \tag{18}
$$

Every prefactor is finite and positive, $c=1$, and substitution in (17) gives the prescribed $(r,s)$. At $r=A,s=1$, choose $k_1=K-A$, $k_2=A-1$, $k_3=k_4=1$. These satisfy the two balances directly. Normalization gives the unique concentration with the target ratios. $\square$

**Proof of stability.** The dynamics is $\dot x=Qx$, with positive off-diagonal entries and zero column sums. Equations (17) provide a unique positive stationary vector $\pi$ normalized by $\sum_i\pi_i=1$. The nonnegative simplex is forward invariant because at a zero coordinate its derivative is nonnegative. For $x-M\pi=\operatorname{diag}(\pi)r$, define $V=\tfrac12\sum_i\pi_ir_i^2$. Using $Q\pi=0$ and zero column sums gives

$$
\dot V=-\frac12\sum_{i,j}Q_{ij}\pi_j(r_i-r_j)^2.                \tag{19}
$$

Since $\sum_i\pi_ir_i=0$, one has $\sum_{i,j}\pi_i\pi_j(r_i-r_j)^2=2\sum_i\pi_ir_i^2$. Let $\epsilon=\min_{i\ne j}Q_{ij}/\pi_i>0$. Equation (19) implies $\dot V\le-2\epsilon V$. This proves global exponential convergence and uniqueness on the fixed simplex. $\square$

The five independent-column basis points of (15) are

$$
(0,0),\ (0,-L/2),\ (L,0),\ (L,L/2),\ (L/2,0).                \tag{20}
$$

The last point is inside the convex hull of the first four. Thus Theorem 5 gives exactly the envelope (13), including every rational chemical-probe direction, not merely coordinate ratios.

#### B.3.2 A bimolecular mechanism realizing the envelope interior

Mechanism B has the four effective currents

$$
I_1=k_1(x-y),\quad I_2=k_2(Kx-y),\quad
I_3=k_3(xy-z^2),\quad I_4=k_4(xy/K-z^2).                        \tag{21}
$$

Writing $f=I_1+I_2$ and $g=I_3+I_4$, its dynamics is

$$
(\dot x,\dot y,\dot z)=(-f-g,f-g,2g).                          \tag{22}
$$

Its two independent stoichiometric directions imply that stationarity is equivalent to $f=g=0$.

**Proposition 7 (exact capability of B).** The attainable set of B is $\mathcal U_B=\operatorname{int}P$. For every fixed positive $k$, its unique positive steady state on the mass simplex is locally exponentially stable.

**Proof.** At a positive steady state,

$$
\frac yx=\frac{k_1+Kk_2}{k_1+k_2}\in(1,K),\qquad
\frac{z^2}{xy}=\frac{k_3+k_4/K}{k_3+k_4}\in(1/K,1).             \tag{23}
$$

These are exactly $0\lt u\lt L$ and $(u-L)/2\lt v\lt u/2$. Conversely, for any such point put $r=e^u$, $q=e^{2v-u}$, and choose

$$
k_1=K-r,\quad k_2=r-1,\quad
k_3=q-1/K,\quad k_4=1-q.                                      \tag{24}
$$

They are strictly positive and give the two required ratios in (23). For fixed parameters these ratios determine $y=rx$, $z=\sqrt{rq}\,x$; the total fixes the unique positive steady state.

For stability, let $\alpha=k_1+Kk_2$, $\beta=k_1+k_2$, $\gamma=k_3+k_4/K$, $\delta=k_3+k_4$. In coordinates $(x,y)$ with $z=M-x-y$, define $p=\gamma y+2\delta z>0$ and $q_0=\gamma x+2\delta z>0$. The Jacobian of (22) is

$$
J=\begin{pmatrix}-\alpha-p&\beta-q_0\\
                 \alpha-p&-\beta-q_0\end{pmatrix},             \tag{25}
$$

with $\operatorname{tr}J=-(\alpha+\beta+p+q_0)\lt 0$ and $\det J=2(\alpha q_0+\beta p)>0$. Its eigenvalues have strictly negative real parts: real roots have positive product and negative sum, and conjugate roots have real part half the trace. The vector field is polynomial, so the usual linearization criterion yields local exponential stability.

For completeness, this last criterion can be justified by taking $H=\int_0^\infty e^{J^Tt}e^{Jt}\,dt$. The negative real parts make the integral finite, $H$ positive definite and $J^TH+HJ=-I$. Writing the local vector field as $J\eta+O(\|\eta\|^2)$, the derivative of $\eta^TH\eta$ is at most $-\tfrac12\|\eta\|^2$ in a sufficiently small neighborhood. The upper and lower quadratic bounds on $H$ then give exponential decay and ensure the trajectory stays in that neighborhood. $\square$

The reduced data are

$$
S_B=\begin{pmatrix}1&1&-1&-1\\0&0&2&2\end{pmatrix},\qquad
h_B=(0,L,0,-L)^T.                                             \tag{26}
$$

Every basis selects one column from each parallel pair. Its four basis points are exactly the first four points of (20). The entire scalar interval family is therefore identical to A's. Since every attainable point of either mechanism is stable, their scalar intervals also agree when attainable states are restricted to stable ones.

#### B.3.3 Matching full chemical conservation and driving

The preceding effective networks have a common locally detailed-balanced realization. Introduce the same fuel and waste species $F,W$, fix $[F]/[W]=\sqrt K$, and take equal dimensionless standard chemical potentials. Use the following full reversible reactions:

| Channel | Mechanism A | Mechanism B |
|:--|:--|:--|
| 1 | $X\rightleftharpoons Y$ | $X\rightleftharpoons Y$ |
| 2 | $X+2F\rightleftharpoons Y+2W$ | $X+2F\rightleftharpoons Y+2W$ |
| 3 | $X\rightleftharpoons Z$ | $X+Y\rightleftharpoons2Z$ |
| 4 | $Y+W\rightleftharpoons Z+F$ | $X+Y+2W\rightleftharpoons2Z+2F$ |

Equal forward/reverse microscopic standard constants in each pair, with an independently adjustable common multiplier, give (14) and (21) after absorbing positive chemostatted factors. For instance, A's fourth current is proportional to $y[W]-z[F]=[F](y/\sqrt K-z)$, while B's fourth is proportional to $xy[W]^2-z^2[F]^2=[F]^2(xy/K-z^2)$.

Both full five-species column spaces are exactly

$$
\{\Delta:\Delta X+\Delta Y+\Delta Z=0,
               \ \Delta F+\Delta W=0\}.                        \tag{27}
$$

Indeed, the first two columns generate an internal $X\to Y$ direction and a nonzero pure fuel-exchange direction. The third provides an independent internal direction in both networks; in B it is $(-1,-1,2)$, a linear combination of the usual two internal transfer directions. Thus each full matrix has rank three and its left kernel consists precisely of the two displayed conservation laws. In particular, the full allowed real probe spaces agree. Every common integer probe outside the two finite channel lists has the same external offset and the same interval endpoints by Theorem 5. Scaling probes to avoid those lists preserves all directions.

The full reactions need not be elementary bimolecular steps; fuel-assisted channels have higher molecularity. B's two aggregated concentration reactions have a detailed-balanced form at their stationary point, but the original four channels still carry driven opposing currents. We do not infer zero dissipation from cancellation of an aggregate current. The equality in (27) is an equality of real stoichiometric spaces; it does not identify integer event lattices in a discrete stochastic model.

Equations (16) and (23), together with the equal complete intervals and the stability proofs, establish the main conclusion.

![Stable attainable sets in reduced log coordinates at driving ratio 16. Both mechanisms have the same dashed probe envelope. The blue triangles and their common waist are the attainable set of A; the teal interior is the attainable set of B. The red target is excluded by A and stably realized by B. The two blue reference points have the red point as their log-coordinate midpoint. All triangle edges except the waist are excluded under strictly positive finite prefactors.](figures/probe_geometry.png)

### B.4 Exact finite witnesses

Set $K=16$, $A=4$ and $M=1$. Consider

$$
c_*=(x_*,y_*,z_*)=\frac1{49}(8,32,9).                           \tag{28}
$$

Its log ratios are $u_*=L/2$ and $v_*=\log(9/8)$. Because $1/2\lt 9/8\lt 2$, it lies strictly inside (13). Consequently it strictly satisfies both ends of every nonconstant scalar probe bound.

In mechanism A, however,

$$
\dot z(c_*;k)=-\frac{k_3+k_4}{49}\lt 0
\qquad\text{for every }k\in\mathbb R_{>0}^4.                    \tag{29}
$$

Thus it is not stationary for any positive choice, and (16) shows it is not even in $\overline{\mathcal U_A}$ in log coordinates. An open neighborhood of it is excluded. This is a pointwise impossibility certificate independent of parameter fitting.

Two A-attainable reference states and their prefactors are

| State | $(y/x,z/x)$ | Prefactors $(k_1,k_2,k_3,k_4)$ |
|:--|:--|:--|
| $(4,8,3)/15$ | $(2,3/4)$ | $(1,1/28,2,2)$ |
| $(16,128,27)/171$ | $(8,27/16)$ | $(1,1,16/11,16/5)$ |

Their normalized componentwise geometric mean is $c_*$. Indeed, their ratio products are $2\cdot8=4^2$ and $(3/4)(27/16)=(9/8)^2$. Both reference states have globally stable positive kinetics, so the midpoint gap is not caused by unstable reference solutions or zero rates.

In B, take $k=(4,1,13,35)$. The two aggregate currents are

$$
f=20x-5y,\qquad g=\frac{243}{16}xy-48z^2.                     \tag{30}
$$

At $c_*$ both are exactly zero. The reduced Jacobian has trace $-7121/98$ and determinant $1080$, giving strict local exponential stability. The original currents include $I_1=-96/49$, $I_2=96/49$, $I_3=2275/2401$ and $I_4=-2275/2401$; their nonzero cancellations also make the distinction from thermodynamic equilibrium explicit.

The comparison survives a common, finite **dimensionless effective-prefactor** constraint

$$
\sum_{i=1}^4k_i=1,\qquad 1/141\le k_i\lt 1/2.                    \tag{31}
$$

For the two A reference states use, respectively,

$$
\frac1{141}(28,1,56,56),\qquad
\frac1{366}(55,55,80,176).
$$

For B's target use $(192,48,65,175)/480$. The first pair remains in ratio $4:1$ and the second in ratio $13:35$, so both zero aggregate currents are preserved. Every displayed vector satisfies (31) by rational arithmetic. Equation (29) remains negative for every A choice satisfying the same constraint. This finite certificate does not assert that the **constrained** complete probe intervals of A and B agree: their exact interval equivalence was proved for independently variable positive prefactors. Nor does (31) represent equal enzyme amounts, microscopic rate constants, dissipated power or experimental cost. Different reaction orders must be nondimensionalized before these effective numbers can even be added.

The accompanying baseline arithmetic script verifies the rational witnesses, the two basis lists, symbolic instances of (8), the Jacobian signs and 472 inverse-construction cases from (18), together with a separate waist check. Its current reproducible run contains 546 assertions in total. Separate scripts check the resource, activity and precision results below. These finite computations supplement the proofs; they do not certify the quantifier over all probes or all positive parameters.

### B.5 Interpretation and limits

The complete interval map depends only on $P(S,h)$. By (12), it contains not only valid outer bounds but the exact scalar attainable range for each individual probe. Any rule whose input consists only of those intervals receives identical input for A and B, yet the answer to “can the target (28) be realized as a stable steady state?” differs. No deterministic reconstruction from that summary can answer the question correctly for both mechanisms. This is a statement about a specified information restriction, not an impossibility theorem for all chemical inference.

The information discarded is the simultaneous positive-current compatibility in (6). Different extrema, and even different individually realizable interior scalar values, may require different prefactor choices. Joint concentration data evaluated against the original stoichiometric model can distinguish the mechanisms. Access to the actual reaction matrix, flux signs, time-dependent measurements, grouped-state observables or perturbation responses supplies information beyond this interval map. In particular, the claim does not encompass every inequality in the literature, such as ratios of sums of states in catalytic models [2].

The mathematical inputs also delimit the contribution. Positive weighted least squares, its determinant formula and its nonconvex image geometry are classical [3,4]. Thermodynamic sign feasibility and nonconvex spaces are known [5]. Fixed-drive kinetic manipulation is established [6]. The present result combines the exact chemical-probe mapping on a fixed conservation class with a physically matched pair whose entire scalar attainable data agree while its stable joint capability differs. No claim of a new regression geometry, first nonconvex chemical example, or general graph-topology classification is required.

The model assumes ideal activities, local detailed balance, fixed chemostats and independent channel prefactors. General stationary realization in Section 2 is not a general stability theorem. The explicit stability results concern deterministic concentration dynamics; they do not cover finite-copy stochastic effects, reaction-event parity, spatial transport, delays, hidden intermediates, finite reservoir depletion or robustness to shared catalytic constraints. Formal fuel-assisted reactions are thermodynamically consistent models, not experimental synthesis protocols. Literature comparison is bounded: the older regression papers and some linear-kinetic predecessors were accessible at abstract or metadata level, so absence of a directly matching earlier construction is not a proof of global priority. All mathematical claims made here have self-contained proofs independent of such an absence claim.

### B.6 A connected family with exponential loss inside a finite-rate core

The three-species comparison can be extended while retaining one shared internal pool and one fuel pair. The resulting concentration dynamics is coupled through that pool; it is not a disjoint collection of independently normalized systems. We quantify the lost joint capability inside a compact region strictly separated from every probe-envelope boundary, and supply uniformly bounded positive realizers there.

#### B.6.1 Construction and full cross-module interval equivalence

Fix $K=16$, $L=\log16$, an integer $n\ge1$ and total $M>0$. The internal species are $X,Y_1,Z_1,\ldots,Y_n,Z_n$. For each index $i$, use the four channels of A, respectively B, with $(X,Y,Z)$ replaced by $(X,Y_i,Z_i)$. The species $X$ is shared by all modules. The same two chemostats have $[F]/[W]=4$ throughout. There are $2n+1$ internal species and $4n$ reversible channels. “Connected” here means that the species interaction graph is connected through $X$; no assertion of a single linkage class in the graph of chemical complexes is intended.

Use coordinates $u_i=\log(y_i/x)$, $v_i=\log(z_i/x)$. Their inverse on the unique internal conservation class is

$$
x=\frac{M}{1+\sum_i(e^{u_i}+e^{v_i})},\qquad
y_i=xe^{u_i},\quad z_i=xe^{v_i}.                              \tag{32}
$$

**Theorem 8 (connected paired amplification).** For every $n\ge1$ and $M>0$, the two networks have the same full real reaction space and the same exact attainable interval for every common scalar chemical probe, including probes mixing different modules. Their stationary and stable attainable sets coincide, respectively, with

$$
\mathcal U_{A,n}=\mathcal U_A^n,\qquad
\mathcal U_{B,n}=(\operatorname{int}P)^n,
\qquad P_n=P^n.                                               \tag{33}
$$

A has a unique globally exponentially attractive steady state for each positive parameter choice. B has a unique positive steady state for each choice, locally exponentially stable on its full mass-conservation class. Relative to $2n$-dimensional Lebesgue measure in these specified log coordinates,

$$
\frac{\operatorname{vol}_{2n}(\mathcal U_{A,n})}
     {\operatorname{vol}_{2n}(P_n)}=2^{-n},\qquad
\frac{\operatorname{vol}_{2n}(\mathcal U_{B,n})}
     {\operatorname{vol}_{2n}(P_n)}=1.                          \tag{34}
$$

**Proof of structure and stationary sets.** The $y_i,z_i$ balances involve only the two reduced rows of module $i$. In A they are the balances used in (17); in B they force $g_i=f_i=0$. Once all these balances hold, the $x$ balance follows from conservation of $x+\sum_i(y_i+z_i)$. Thus no extra stationary equation is imposed by the common pool. The reduced stoichiometric matrix is block diagonal with the blocks (15), respectively (26), although the time-dependent concentration equations are coupled through $x$. The individual positive constructions and (32) prove the two exact product sets. For fixed positive parameters, each module fixes its two ratios, and (32) gives the unique positive state.

In both full networks, the internal directions $X\to Y_i$ together with $X\to Z_i$ span the entire $2n$-dimensional internal zero-sum space. For B, the latter directions are obtained as real linear combinations of $X\to Y_i$ and $X+Y_i\to2Z_i$. Subtracting the first two columns of any module supplies the common pure fuel-exchange direction. Hence the full matrices have rank $2n+1$ and the same left kernel, spanned by the total internal concentration and $F+W$. The common allowed full probe space is therefore established, not inferred solely from the reduced blocks.

Every basis of the block-diagonal reduced matrix selects a basis in each block. Its basis point is the tuple of the selected block points, so its convex hull is $P^n$ for both networks. More explicitly, for any cross-module direction $p=(p_1,\ldots,p_n)$ the two endpoints are $\sum_i\min_{z\in P}p_i^Tz$ and $\sum_i\max_{z\in P}p_i^Tz$. Theorem 5 gives the exact scalar interval, with the same full-probe offset cancellation as before. This proves equality for arbitrary mixed probes, not just for probes within one module.

The area of $P$ is $L^2/2$, while the two triangles of (16) have total area $L^2/4$ and the waist contributes zero area. Finite product measure gives (34). The stability statements, proved next, make these stationary volumes stable-capability volumes as well. $\square$

**Proof of stability on the full coupled class.** For A, use the same normalized stationary vector $\pi$ and quadratic form as in (19), now in dimension $2n+1$. The balance identity (19) still holds, but some off-diagonal matrix entries are zero, so the complete-graph lower bound used for three species must not be reused. Index the common pool by 0 and put

$$
\nu=\min_{j\ne0}\frac{Q_{j0}\pi_0+Q_{0j}\pi_j}{2}>0.
$$

Every internal species has a positive reversible edge to $X$, so $\nu$ is positive. Since $\sum_j\pi_jr_j=0$,

$$
\sum_j\pi_jr_j^2
 \le\sum_j\pi_j(r_j-r_0)^2
 \le\sum_{j\ne0}(r_j-r_0)^2.
$$

Keeping only these star edges in (19) yields $\dot V\le-2\nu V$. The simplex is invariant and the convergence is global and exponential for each fixed parameter choice.

For B, aggregate each parallel pair into the two reversible concentration reactions $X\rightleftharpoons Y_i$ and $X+Y_i\rightleftharpoons2Z_i$. At its positive steady state $c^*$, each aggregate pair is balanced. Let $T$ contain their $2n$ independent full internal stoichiometric columns, $D$ be the positive diagonal matrix of their common forward/backward equilibrium one-way fluxes, and $H=\operatorname{diag}(1/c_j^*)$. Direct differentiation of the mass-action monomials gives the full Jacobian

$$
J_*=-TD T^T H.                                                \tag{35}
$$

On the tangent space $\mathcal T=\{\eta:\sum_j\eta_j=0\}=\operatorname{im}T$,

$$
\eta^THJ_*\eta=-\|D^{1/2}T^TH\eta\|^2.
$$

If this vanishes, $H\eta$ is orthogonal to $\mathcal T$ and so equals a multiple of the all-ones vector. Then $\eta$ is the same multiple of $c^*$, and its zero sum forces $\eta=0$. Compactness of the tangent unit sphere therefore bounds this quadratic form above by $-\lambda\|\eta\|^2$ for some $\lambda>0$. The polynomial nonlinear remainder is $O(\|\eta\|^2)$, so the derivative of $\tfrac12\eta^TH\eta$ remains strictly negative with a quadratic bound in a sufficiently small positive neighborhood. Quadratic norm equivalence gives local exponential stability of the full coupled system. This uses only the aggregated concentration dynamics; it does not assert detailed balance of the original driven channels. $\square$

#### B.6.2 The exponential separation persists away from boundaries

Define a compact parallelogram strictly inside $P$ by

$$
Q=\left\{(u,v):\frac14\le\frac uL\le\frac34,
                   \quad\frac14\le\frac{u-2v}{L}\le\frac34\right\}.
                                                                    \tag{36}
$$

**Theorem 9 (uniform finite-prefactor core).** Every target in $Q^n$ is a locally exponentially stable B steady state realized with the per-module constraints

$$
\sum_{j=1}^4 k_{ij}=1,\qquad
\frac1{30}\le k_{ij}\le\frac7{15}\lt \frac12
\quad\text{for all }i,j.                                      \tag{37}
$$

The constants do not depend on $n$ or $M$. Even allowing A completely unrestricted positive prefactors, its stable attainable portion of $Q^n$ has exactly the fraction

$$
\frac{\operatorname{vol}_{2n}(\mathcal U_{A,n}\cap Q^n)}
     {\operatorname{vol}_{2n}(Q^n)}=2^{-n}.                     \tag{38}
$$

**Proof.** For any module of a target in $Q^n$, put $r=e^u\in[2,8]$ and $q=e^{2v-u}\in[1/8,1/2]$. Choose

$$
(k_1,k_2,k_3,k_4)
=\frac1{30}(16-r,\ r-1,\ 16q-1,\ 16-16q).                    \tag{39}
$$

Both pairs sum to $1/2$. Their aggregate coefficients are $\alpha=r/2$, $\beta=1/2$, $\gamma=q/2$, $\delta=1/2$, so the target ratios satisfy both balances exactly. The first and fourth prefactors belong to $[4/15,7/15]$; the second and third belong to $[1/30,7/30]$. This proves (37), and Theorem 8 proves stability after the common normalization (32).

For the volume statement introduce $a=u/L-1/2$ and $b=(u-2v)/L-1/2$. The region $Q$ becomes the square $[-1/4,1/4]^2$, with constant absolute Jacobian $L^2/2$ for the inverse map $(a,b)\mapsto(u,v)$. Condition (16) becomes $|b|\lt |a|$, together with the single point $(a,b)=(0,0)$. Swapping $a,b$ exchanges the two strict inequalities; the two diagonals have zero area. Exactly half the square is A-attainable. Its product therefore has fraction $2^{-n}$ in $Q^n$. $\square$

The total sum of all network prefactors in (37) is $n$, not one. There is no uniform convergence-time assertion as $n$ grows. These are fixed dimensionless effective-prefactor constraints, not an identification of enzyme or power budgets. We have not asserted equality of the probe intervals after restricting kinetics to (37), or after restricting all observable states to $Q^n$. The identical interval data in Theorem 8 always refer to the full positive-prefactor model. Theorem 9 shows that the large capability difference detected with that data is not an artifact of singular rates or target points approaching the envelope boundary.

A single rational target family makes the separation concrete:

$$
x_*=\frac{8M}{8+41n},\qquad
y_{i,*}=\frac{32M}{8+41n},\qquad
z_{i,*}=\frac{9M}{8+41n}.                                    \tag{40}
$$

It belongs to $Q^n$. The same B prefactor vector $(192,48,65,175)/480$ in every module realizes it and satisfies (37). In A, for each module and every positive parameter choice,

$$
\dot z_i=-\frac{M(k_{i3}+k_{i4})}{8+41n}\lt 0.                   \tag{41}
$$

#### B.6.3 A precisely specified decision consequence

Let $\mu_n$ be normalized Lebesgue measure on $Q^n$ in the log coordinates above. A design query supplies a target $u\in Q^n$ and the common **unrestricted** complete interval data of Theorem 8. The underlying mechanism is either $A_n$ or $B_n$, and the target is drawn independently of that choice. The data carry no mechanism-specific channel-membership labels. A rule using only this information may output “stably realizable” with any measurable probability $\rho(u)\in[0,1]$. Risk means the probability of a wrong answer averaged over $u\sim\mu_n$ and the rule's randomization; the worst case is then taken over the two mechanisms, not over individual targets.

**Corollary 10 (exact two-model risk).** The minimum worst-case risk over such randomized interval-only rules is

$$
\inf_\rho\max\{\mathcal E_A(\rho),\mathcal E_B(\rho)\}
=\frac{1-2^{-n}}2.                                           \tag{42}
$$

**Proof.** Write $H_n=\mathcal U_{A,n}\cap Q^n$, which is measurable and has $\mu_n(H_n)=2^{-n}$. B is capable at every target. On $H_n$ the two correct labels agree; on its complement they disagree. Consequently

$$
\mathcal E_A(\rho)+\mathcal E_B(\rho)
=2\int_{H_n}(1-\rho)\,d\mu_n+\mu_n(Q^n\setminus H_n)
\ge1-2^{-n}.
$$

At least one risk is therefore at least $(1-2^{-n})/2$. Equality is achieved by $\rho=1$ on $H_n$ and $\rho=1/2$ on its complement. This rule uses knowledge of the fixed two-model family but not of which mechanism is present. $\square$

The two-hypothesis risk argument is elementary and is not offered as a new statistical method. Its content here comes from the chemically consistent, connected, uniformly finite-rate family to which it applies. The target measure is a specified geometric design measure, not an experimentally established concentration distribution. If the worst case were also taken over targets, the corresponding randomized bound would be $1/2$ for every $n$, rather than (42).



### B.7 Exact total-budget relaxation design

#### B.7.1 Model, target and performance

The spectral optimization below uses the variational framework of continuous-time fastest-mixing design [13, Sections 1.2, 3--4 and 6]. Here the design variables are constrained by a target-preserving chemical realization; the second aggregate reaction has a three-species stoichiometric vector, rather than an independently variable ordinary graph edge. Its exact coefficient reduction is part of the theorem.

There are $2n+1$ species $X,Y_1,Z_1,\ldots,Y_n,Z_n$, with positive conserved total $M$. Set $K>1$. Mechanism B has aggregate currents

$$
 f_i=k_{i1}(x-y_i)+k_{i2}(Kx-y_i),\qquad
 g_i=k_{i3}(xy_i-z_i^2)+k_{i4}(xy_i/K-z_i^2).
$$

Its dynamics is

$$
 \dot y_i=f_i-g_i,\quad \dot z_i=2g_i,\quad
 \dot x=-\sum_i(f_i+g_i).
$$

Fix a target using

$$
 1\lt r_i\lt K,\quad 1/K\lt q_i<1,\quad s_i=\sqrt{r_iq_i},\quad
 a=\frac{M}{1+\sum_i(r_i+s_i)}.
$$

Thus $c^*=a(1,r_1,s_1,\ldots,r_n,s_n)$. At a steady state, the leaf equations force $f_i=g_i=0$ separately. Consequently **every** strictly positive prefactor vector realizing this target has the form

$$
\begin{aligned}
 k_{i1}&=\beta_i\frac{K-r_i}{K-1},&
 k_{i2}&=\beta_i\frac{r_i-1}{K-1},\\
 k_{i3}&=\delta_i\frac{Kq_i-1}{K-1},&
 k_{i4}&=\delta_i\frac{K(1-q_i)}{K-1},
\end{aligned}                                                     \tag{R1}
$$

with arbitrary $\beta_i,\delta_i>0$. The converse follows by substitution. In particular,

$$
 \sum_{i,j}k_{ij}=\sum_i(\beta_i+\delta_i)=B.                    \tag{R2}
$$

The performance criterion is the smallest positive decay rate of the Jacobian restricted to the fixed-total tangent space, denoted $\lambda(c^*;k)$. This is the local spectral gap at the target. It determines the slowest linear asymptotic relaxation mode; it is not asserted to equal a uniform finite-amplitude settling-time guarantee. All these Jacobian eigenvalues are real because the aggregate mechanism is detailed balanced at its stationary point.

Let

$$
 \Lambda_B(c^*)=\sup\{\lambda(c^*;k): k>0,\ c^*\text{ stationary},\
                                           \sum_{i,j}k_{ij}=B\}.
$$

The optimum exists. To see this, normalize to $B=1$ and use the compact closure of the simplex in the $2n$ variables $\beta_i,\delta_i$. On this closure, define the gap as the smallest eigenvalue of the decay matrix on the fixed mass tangent space, including zero. With this extension the gap is continuous at the boundary. Setting any one variable to zero removes one of $2n$ linearly independent aggregate stoichiometric directions, so the gap on the $2n$-dimensional mass tangent space is zero there. Every positive vector has a positive gap. Hence a maximizer lies in the strictly positive simplex. Homogeneity handles arbitrary $B>0$.

#### B.7.2 A complete spectral representation

Let $e_0,e_{Y_i},e_{Z_i}$ be the ambient coordinate vectors, and define

$$
 \tau_i=e_{Y_i}-e_0,\qquad \sigma_i=2e_{Z_i}-e_0-e_{Y_i}.
$$

Let $T$ contain these $2n$ columns, in module order. They are linearly independent and span the zero-sum tangent space. With

$$
 H=\operatorname{diag}(1/c_j^*),\quad
 D=\operatorname{diag}_{i}(\beta_i r_i a,\ \delta_i s_i^2a^2),
$$

direct differentiation gives

$$
 J_*=-TDT^TH.                                                  \tag{R3}
$$

The symmetric matrix $S=H^{1/2}TDT^TH^{1/2}$ has one zero eigenvalue with eigenvector $\sqrt{c^*}$; its other eigenvalues are the decay rates. They equal the eigenvalues of

$$
 G=D^{1/2}T^THTD^{1/2}>0.
$$

Indeed, these are the two Gram matrices of $H^{1/2}TD^{1/2}$, so they have the same positive singular-value squares. A direct calculation of the Gram entries gives

$$
 G=\operatorname{diag}_{i}(G_i)+vv^T,                           \tag{R4}
$$

where

$$
 G_i=\begin{pmatrix}
 \beta_i&-\sqrt{a q_i\beta_i\delta_i}\\
 -\sqrt{a q_i\beta_i\delta_i}&a\delta_i(q_i+4s_i)
 \end{pmatrix},\qquad
 v_i=\binom{\sqrt{r_i\beta_i}}{s_i\sqrt{a\delta_i}}.
$$

For verification, before multiplying by $D^{1/2}$,

$$
 T^THT=
 \frac1a\operatorname{diag}_{i}
 \begin{pmatrix}1/r_i&-1/r_i\\-1/r_i&1/r_i+4/s_i\end{pmatrix}
 +\frac1a{\bf1}{\bf1}^T.
$$

Thus the whole shared-pool coupling is exactly one positive rank-one addition, although the actual concentration dynamics is coupled.

The local $2\times2$ block $G_i$ has the same trace and determinant as

$$
 L_i=\begin{pmatrix}
 \beta_i+a q_i\delta_i&-2a\delta_i\sqrt{s_iq_i}\\
 -2a\delta_i\sqrt{s_iq_i}&4a s_i\delta_i
 \end{pmatrix}
 =\beta_i e_1e_1^T+a\delta_i w_iw_i^T,\quad
 w_i=(\sqrt{q_i},-2\sqrt{s_i})^T.                              \tag{R5}
$$

Both are positive definite. Their common trace and determinant are

$$
 \beta_i+a(q_i+4s_i)\delta_i,\qquad4a s_i\beta_i\delta_i.
$$

Hence their spectra coincide. In particular, if every $L_i\ge\gamma I$, then (R4) implies $\lambda(c^*;k)\ge\gamma$.

#### B.7.3 Exact local cost and explicit positive design

Put

$$
 C_i=1+\frac{s_i}{4r_i}+\frac{1}{2\sqrt{a r_i}}
                                  +\frac{1}{4a s_i}.           \tag{R6}
$$

##### Lemma R1

For a single block (R5), the minimum of $\beta_i+\delta_i$ subject to its smaller eigenvalue being at least $\gamma>0$ is exactly $\gamma C_i$. It is attained at

$$
\begin{aligned}
 \beta_i^\gamma&=\gamma\left(1+\frac{s_i}{4r_i}
                                      +\frac1{4\sqrt{a r_i}}\right),\\
 \delta_i^\gamma&=\gamma\left(\frac1{4a s_i}
                                      +\frac1{4\sqrt{a r_i}}\right).
\end{aligned}                                                     \tag{R7}
$$

**Proof.** Write

$$
 m_i=\frac{1+\sqrt{a q_i}}{2\sqrt{a s_i}}.
$$

For $z=(1,m_i)^T$, the two rank-one terms in (R5) have quadratic forms $\beta_i$ and $\delta_i$, because
$\sqrt a(\sqrt{q_i}-2\sqrt{s_i}m_i)=-1$. Also

$$
 \|z\|^2=1+m_i^2=C_i.
$$

If $L_i\ge\gamma I$, then
$\beta_i+\delta_i=z^TL_iz\ge\gamma C_i$. This proves the lower bound without differentiating an eigenvalue.

For (R7), set $b_i=\sqrt{a q_i}>0$. Direct substitution gives

$$
 L_i-\gamma I
 =\gamma b_i
       \binom{m_i}{-1}\begin{pmatrix}m_i&-1\end{pmatrix}\ge0.  \tag{R8}
$$

Its null vector is $z$. Thus the smaller eigenvalue is exactly $\gamma$, and the sum in (R7) is $\gamma C_i$. $\square$

Inserting (R7) into (R1) gives the actual four positive mass-action prefactors in each module. None of these choices is a limit, a missing reaction or a variable state feedback.

#### B.7.4 Exact arbitrary-target total-budget law under a balance condition

Define

$$
 h_i=\sqrt a\,(\sqrt{r_i}+\sqrt{s_i}m_i)
   =\frac{1+\sqrt a(2\sqrt{r_i}+\sqrt{q_i})}{2}.                \tag{R9}
$$

##### Theorem R2 — exact all-rate optimum

Suppose $n\ge2$ and

$$
             2\max_i h_i\le\sum_i h_i.                        \tag{R10}
$$

Then

$$
 \boxed{\quad\Lambda_B(c^*)=\frac{B}{\sum_i C_i},\qquad
 B_{\min}(c^*,\gamma)=\gamma\sum_i C_i.\quad}                  \tag{R11}
$$

The optimizing prefactors are the strictly positive values (R1), (R7), with $\gamma=B/\sum_iC_i$. This is an optimum over **every** legal positive prefactor choice realizing the specified target, including arbitrarily heterogeneous ones.

**Proof of the lower bound and attainment.** Apply Lemma R1 to every module with the common $\gamma=B/\sum_iC_i$. The total budget equals $B$, and (R4) gives the required full-network gap at least $\gamma$.

The following planar fact is classical. Equivalently, a correlation matrix can annihilate the vector of lengths exactly when that vector is balanced; see [14, Section 3.2, Theorem 3.4 and its earlier attributions]. We give an elementary proof to keep the present argument self-contained.

**A finite planar lemma.** For positive numbers $h_1,\ldots,h_n$, condition (R10) is equivalent to the existence of unit vectors $u_i\in\mathbb R^2$ such that $\sum_i h_i u_i=0$. Necessity follows by taking the norm of one term. For sufficiency, $n=2$ has equal lengths and opposite vectors, and $n=3$ follows from the elementary triangle construction, allowing a degenerate triangle. For $n\ge4$, merge the two smallest lengths into their sum. The merged length is at most the sum of the remaining lengths since the two next-smallest lengths dominate the merged pair termwise. Every other length retains its original triangle inequality. Induct on the shorter list, then give the two merged lengths the same unit vector. This proves the lemma.

**Proof of the matching all-rate upper bound.** Take any realizing rates with budget $B$, and choose the unit vectors above. For each coordinate $\ell=1,2$, form an ambient whitened vector $z^{(\ell)}$ with

$$
 z_0^{(\ell)}=0,\quad z_{Y_i}^{(\ell)}=(u_i)_\ell,\quad
 z_{Z_i}^{(\ell)}=m_i(u_i)_\ell.
$$

By (R9) and polygon closure,
$(\sqrt{c^*})^Tz^{(\ell)}=\sum_i h_i(u_i)_\ell=0$.
These are valid vectors in the orthogonal complement of the zero mode.

From the actual stoichiometry, the quadratic form of the full symmetric stiffness is

$$
 z^TSz=\sum_i\left[
 \beta_i(z_{Y_i}-\sqrt{r_i}z_0)^2
 +a\delta_i(-s_i z_0-\sqrt{q_i}z_{Y_i}
                                      +2\sqrt{s_i}z_{Z_i})^2\right].
$$

For the two test vectors, Lemma R1's cancellation and $\|u_i\|=1$ give

$$
 \sum_{\ell=1}^2(z^{(\ell)})^TSz^{(\ell)}
          =\sum_i(\beta_i+\delta_i)=B,\qquad
 \sum_{\ell=1}^2\|z^{(\ell)}\|^2=\sum_i(1+m_i^2)=\sum_i C_i.
$$

For any valid vector, its quadratic form is at least $\lambda$ times its squared norm. Summing proves $B\ge\lambda\sum_iC_i$. At least one test vector is nonzero, and the argument also allows one of them to vanish. This proves the exact upper bound and attainment. $\square$

##### Corollary R3 — every heterogeneous target in the original compact core

For the original $K=16$ core $Q^n$, one has

$$
 r_i\in[2,8],\qquad q_i\in[1/8,1/2].
$$

For every $n\ge3$, condition (R10) holds automatically. Therefore (R11) is exact for **every target of $Q^n$**, with no equality assumption across modules.

**Proof.** The expression in (R9) satisfies

$$
 \frac12+\frac{9\sqrt2}{8}\sqrt a
 \ \le h_i\le\
 \frac12+\frac{9\sqrt2}{4}\sqrt a
 \ < 2\left(\frac12+\frac{9\sqrt2}{8}\sqrt a\right).
$$

For $n\ge3$, the sum of the two smallest terms already exceeds the largest term. Hence (R10). $\square$

Writing $R_\Sigma=\sum_i(r_i+s_i)$, the exact minimum budget is

$$
\frac{B_{\min}}{\gamma}
=n+\frac14\sum_i\frac{s_i}{r_i}
 +\frac{\sqrt{1+R_\Sigma}}{2\sqrt M}\sum_i r_i^{-1/2}
 +\frac{1+R_\Sigma}{4M}\sum_i s_i^{-1}.                       \tag{R12}
$$

This is a closed formula in the full heterogeneous target. In particular, for fixed $M>0$, the worst and best budgets over this core have the same order $\gamma n^2/M$. The square-root term is a genuine positive correction of order $\gamma n^{3/2}/\sqrt M$, not an unproved remainder. The equilibrium ratio data determine every term of (R12).

The inverse statement is $\Lambda_B=\Theta(BM/n^2)$ when $M$ is fixed and $n$ grows. If $M$ is allowed to scale, the uniform order is
$(B/n)\min\{1,M/n\}$; it would be incorrect to extend the dilute $BM/n^2$ expression to arbitrary large $M/n$.

##### Targets without the balance condition

For completeness, for any legal target and $n\ge2$, irrespective of (R10),

$$
 \gamma\left(\sum_i C_i-\max_i C_i\right)
 \le B_{\min}(c^*,\gamma)
 \le\gamma\sum_i C_i.                                        \tag{R13}
$$

The upper bound is the design (R7). For the lower bound, if two local blocks $G_i$ each have an eigenvalue below $\gamma$, choose a vector in the span of those two eigenvectors orthogonal to $v$. Its Rayleigh quotient in (R4) is below $\gamma$. Thus at most one block can have a smaller eigenvalue below $\gamma$. Lemma R1 forces budget at least $\gamma C_i$ in all other modules. Dropping the largest $C_i$ gives (R13).

No exact formula for arbitrary nonbalanced $n=2$ targets is claimed here. They remain a finite semidefinite optimization problem, and the original baseline conclusions are not altered by this scope limit.

##### Theorem R4 — the balance criterion is also necessary

For every $n\ge2$ and every legal target, the identity
$\Lambda_B(c^*)=B/\sum_iC_i$ holds **if and only if** (R10) holds.
If (R10) fails, then the explicit equal-local-gap design (R7) is strictly suboptimal:

$$
                    \Lambda_B(c^*)>\frac{B}{\sum_iC_i}.       \tag{R26}
$$

This is a complete criterion for the exact closed formula, not an exact solution of the remaining nonbalanced optimization problem.

**Proof of necessity.** Put $\gamma=B/\sum_iC_i$, and start with (R7). Each $G_i-\gamma I$ has rank one and a positive null vector: its off-diagonal entry is strictly negative, so the smaller-eigenvalue eigenvector has entries of the same positive sign. Every entry of $v$ in (R4) is positive. Hence the $\gamma$-eigenspace of the full Gram matrix has dimension exactly $n-1$, and the other $n+1$ eigenvalues are strictly larger than $\gamma$.

In whitened concentration coordinates, this eigenspace is exactly

$$
 E=\left\{z:\ z_0=0,\ z_{Y_i}=t_i,\ z_{Z_i}=m_it_i,\
                                 \sum_i h_it_i=0\right\}.     \tag{R27}
$$

Indeed, the displayed vectors have the local null directions in (R8), lie in the zero-mode complement, and their leaf components are mapped to $\gamma$ times themselves. The root component is also zero: symmetry and
$S\sqrt{c^*}=0$ force it to vanish once the leaf sum
$\sum_i h_it_i$ vanishes. This gives $n-1$ independent vectors and therefore the whole eigenspace.

If (R10) fails, relabel so that $h_1>H_0:=\sum_{i>1}h_i$. Set
$q'_1=-1$ and $q'_i=h_i/H_0$ for $i>1$. (These $q'_i$ are perturbation weights, not the target ratios $q_i$.) Multiply both $\beta_i^\gamma$ and $\delta_i^\gamma$ by

$$
                  1+\varepsilon q'_i/C_i.
$$

For sufficiently small positive $\varepsilon$, all parameters remain positive. The target is unchanged, and the budget change is exactly
$\varepsilon\gamma\sum_iq'_i=0$. Since the full whitened stiffness is linear in $\beta,\delta$, its first-order change on (R27) is

$$
 \varepsilon\gamma\sum_i q'_i t_i^2.
$$

Write $w_i=h_i/H_0$, $i>1$. On $E$,
$t_1=-(H_0/h_1)\sum_{i>1}w_it_i$. Jensen's elementary square inequality gives

$$
\begin{aligned}
 \sum_iq'_it_i^2
 &=\sum_{i>1}w_it_i^2
       -(H_0/h_1)^2\left(\sum_{i>1}w_it_i\right)^2\\
 &\ge [1-(H_0/h_1)^2]\sum_{i>1}w_it_i^2>0
\end{aligned}
$$

for every nonzero vector in $E$. Thus the perturbation is positive definite on the whole minimal eigenspace. The rest of the spectrum is separated from $\gamma$ by a positive finite-dimensional gap.

For an explicit perturbation justification, decompose a unit vector as $e+f$, where $e\in E$, $f\perp E$ in the zero-mode complement. Suppose the unperturbed gap on this complement is $d>0$, the derivative is at least $c>0$ on $E$, and its operator norm is at most $L\lt \infty$. The perturbed Rayleigh difference from $\gamma$ is at least

$$
 \varepsilon c\|e\|^2+(d-\varepsilon L)\|f\|^2
                          -2\varepsilon L\|e\|\|f\|.
$$

Young's inequality absorbs the last term into
$(\varepsilon c/2)\|e\|^2+(2\varepsilon L^2/c)\|f\|^2$.
Choosing $\varepsilon>0$ small enough makes both remaining coefficients positive. Hence the perturbed full gap strictly exceeds $\gamma$. The sufficiency was Theorem R2. $\square$

##### Corollary R5 — complete attainable-domain coverage above a sharp module count

For general $K>1$, if

$$
                         n\ge1+\lceil\sqrt K\rceil,           \tag{R28}
$$

then the exact formula (R11) holds for **every** $M>0$ and **every** positive attainable target of mechanism B, not merely for a compact interior core.
For $K=16$, this says $n\ge5$ on all of
$(\operatorname{int}P)^n$.

**Proof.** Throughout the full attainable domain,
$1\lt r_i\lt K$ and $K^{-1}\lt q_i<1$. Formula (R9) gives

$$
 \frac{1+\sqrt a(2+K^{-1/2})}{2}
 \lt h_i<
 \frac{1+\sqrt a(2\sqrt K+1)}2.
$$

The ratio of the upper endpoint to the lower endpoint is strictly smaller than $\sqrt K$, since
$(2\sqrt K+1)=\sqrt K(2+K^{-1/2})$, while the constant term in the numerator is only one. Thus $\max h_i\lt \sqrt K\min h_i$, and (R28) makes the sum of the other $n-1$ terms larger than the maximum.

This is the smallest integer count ensuring the conclusion simultaneously for all totals $M>0$ and all targets. If $n\ge2$ and $n-1\lt \sqrt K$, put one target near $r=K,q=1$ and all other targets near $r=1,q=K^{-1}$. Let $M\to\infty$, which makes $a\to\infty$ at these fixed ratios. The ratio of the large $h$ to each small one approaches $\sqrt K>n-1$. Choosing finite interior ratios sufficiently near the endpoints and then a sufficiently large finite $M$ produces a strict violation of (R10). Theorem R4 then proves failure of the exact formula. For $n=1$, at the canonical design the single rank-one addition in (R4) strictly lifts its smaller block eigenvalue, because both $v$ and the block's smaller-eigenvalue vector are positive; thus the same formula also fails there. No infinite or boundary parameter is used in the actual counterexample. $\square$

#### B.7.5 Symmetric targets and the precise allocation transition

If $r_i=r$, $s_i=s$, $q=s^2/r$, then $a=M/[1+n(r+s)]$, and (R10) holds for every $n\ge2$. Hence

$$
 \Lambda_B=
 \frac{B}{n}\,
 \frac{4sa}{1+a(q+4s)+2\sqrt{aq}}.                            \tag{R14}
$$

The per-module budget is $b=B/n$. With $D_0=1+a(q+4s)+2\sqrt{aq}$, the exact optimum is

$$
 \beta_*=\frac{b[a(q+4s)+\sqrt{aq}]}{D_0},\qquad
 \delta_*=\frac{b(1+\sqrt{aq})}{D_0}.                          \tag{R15}
$$

Thus at fixed $M,r,s$ and large $n$, $\delta_*$ is asymptotic to $B/n$, whereas $\beta_*$ is asymptotic to $B\sqrt{qM/(r+s)}\,n^{-3/2}$. The concentration-order distinction induces an optimal **unequal allocation**, beyond uniform division of a previous per-module budget.

There is also a spectral derivation useful for an independent check. Under uniform $\beta,\delta$, (R4) splits into $n-1$ identical transverse blocks $G_0$, and one collective block $G_0+nvv^T$. The collective block is a positive rank-one addition, so its smaller eigenvalue cannot be below that of $G_0$. Therefore the full gap is exactly

$$
 \lambda(\beta,\delta)=
 \frac{\beta+a(q+4s)\delta
 -\sqrt{[\beta+a(q+4s)\delta]^2-16sa\beta\delta}}2.             \tag{R16}
$$

With a fixed per-module sum $\beta+\delta=b$, Lemma R1 immediately yields (R14)-(R15).

For an independent optimization proof over all heterogeneous rates, the full $S$, at the fixed symmetric target, depends linearly on the rate parameters; the smallest eigenvalue on the fixed zero-mode complement is concave. Averaging over all module permutations preserves target and budget and cannot decrease the gap. Thus uniform parameters suffice. This same argument preserves the additional contrast constraints below.

#### B.7.6 Exact common-contrast constrained optimum at the excluded rational target

For $n\ge2$, take the baseline separating ratios $r=4$, $s=9/8$, $q=81/256$, so

$$
 a=M/(1+41n/8).
$$

Add the common constraint on **all $4n$ positive prefactors**

$$
        k_e\le R k_f\quad\text{for every pair }e,f.            \tag{R17}
$$

This is equivalent to a global maximum-to-minimum contrast at most $R$. It is a set of linear inequalities and is invariant under module permutation. Symmetrization is therefore still valid.

The four uniform module rates are

$$
 (\tfrac45\beta,\ \tfrac15\beta,\ \tfrac{13}{48}\delta,\
                                          \tfrac{35}{48}\delta).
$$

Let $t=\beta/\delta$. The constrained feasible set is nonempty exactly for $R\ge4$, and then it is exactly

$$
 \ell_R=\frac{175}{48R}\le t\le\frac{65R}{192}=u_R.            \tag{R18}
$$

Indeed, the two within-pair contrasts require $R\ge4$ and $R\ge35/13$. All cross-pair inequalities reduce to the displayed lower and upper bounds. Their consistency requires $R^2\ge140/13$, which is already implied by $R\ge4$.

With $b=B/n$, define

$$
 F_a(t)=\frac{b}{2(1+t)}
 \left[t+a(q+4s)-\sqrt{(t+a(q+4s))^2-16sa\,t}\right].          \tag{R19}
$$

The exact optimum over all legal target-realizing rates satisfying the common budget and contrast is

$$
 \boxed{\quad \Lambda_{B,R}=F_a(t_R),\quad
 t_R=\min\{u_R,\max\{\ell_R,t_*\}\},\quad
 t_*=\frac{a(q+4s)+\sqrt{aq}}{1+\sqrt{aq}}.\quad}              \tag{R20}
$$

To justify clipping, in the variable $\beta\in(0,b)$, the block (R5) is an affine combination of two nonparallel, nonorthogonal rank-one matrices. The smallest eigenvalue is strictly concave: equality in eigenvalue concavity on a nontrivial interval would require a common minimizing eigenvector of the two rank-one matrices, but their nonparallel, nonorthogonal directions have no common eigenvector. The unique maximizer is (R15), and the map $\beta\mapsto t=\beta/(b-\beta)$ is increasing. Restriction to an interval therefore clips that maximizer to its endpoints. Formula (R16) gives (R19).

The smallest $R$ for which the unconstrained exact optimum is available is

$$
 R_{\rm crit}=\max\left\{4,\frac{175}{48t_*},\frac{192t_*}{65}\right\}.
                                                                    \tag{R21}
$$

As $a\downarrow0$,

$$
 t_*\sim \frac9{16}\sqrt a,\qquad
 R_{\rm crit}\sim\frac{175}{27\sqrt a}.
$$

Thus exact recovery of the unconstrained fastest rate needs contrast of order $\sqrt{n/M}$ in this dilute large-$n$ regime. **This is not a change in the order of the fastest rate.** Every fixed $R\ge4$ still gives order $BM/n^2$, with a smaller constant. In fact, at fixed $R$,

$$
 \frac{\Lambda_{B,R}}{(B/n)\,4sa}
       \longrightarrow \frac1{1+175/(48R)}\qquad(a\downarrow0).
$$

No claim that the exact constrained scalar interval data of mechanisms A and B coincide follows from this theorem.

#### B.7.7 Same complete static data and same total budget can conceal a large speed difference

##### B.7.7.1 Exact data equality survives a total-budget constraint

In either baseline mechanism, every vector field and its Jacobian are linear in the common prefactor scale. Replacing a positive vector $k$ by
$Bk/\sum_e k_e$ preserves its stationary state, and multiplies all decay rates by a positive number. It therefore preserves stability as well. Consequently, fixing the common positive total budget $\sum_e k_e=B$, with no other kinetic constraint, does **not** change either mechanism's stable attainable set or any of its exact scalar attainable intervals.

The original exact interval equivalence therefore holds under the same prescribed $B$ and $M$. This observation alone is elementary; its quantitative consequence requires the optimized all-rate gaps above.

##### B.7.7.2 An exact common-target comparison

Use the common symmetric waist target $r=4,s=1$, namely

$$
 c^*=\frac{M}{1+5n}(1,4,1,\ldots,4,1),\qquad n\ge2.
$$

This target is genuinely attainable in **both** mechanisms; no artificial zero speed is assigned to an infeasible target. In A, stationarity forces

$$
 k_{i1}=\frac45\beta_i,\quad k_{i2}=\frac15\beta_i,
 \quad k_{i3}=u_i,\quad k_{i4}=v_i
$$

for positive $\beta_i,u_i,v_i$. At this target the aggregate linear chain is reversible. The same concavity and permutation averaging argument permits uniform $\beta,u,v$ when optimizing the gap under
$n(\beta+u+v)=B$.

Its transverse $2\times2$ symmetric block is

$$
 A_{\rm tr}=\begin{pmatrix}
 \beta+v/4&-v/2\\-v/2&u+v
 \end{pmatrix}.                                               \tag{R22}
$$

The collective block is a positive rank-one addition after the standard Gram transformation, so the full gap is the smaller eigenvalue of (R22). For a direct check, write the reversible conductance matrix in the transfer basis
$(e_{Y_i}-e_0,e_{Z_i}-e_0)$. The local conductance block is
$a\begin{pmatrix}4\beta+v&-v\\-v&u+v\end{pmatrix}$,
and the concentration Hessian Gram is a block diagonal leaf term plus one shared-root rank-one term. The transverse nonzero spectra are those of (R22), and the collective block adds a positive rank-one matrix.

The positive-definite trace-one matrix

$$
 Z=\begin{pmatrix}1/2&1/8\\1/8&1/2\end{pmatrix}
$$

satisfies
$\operatorname{tr}(ZA_{\rm tr})=(\beta+u+v)/2$. Hence its smaller eigenvalue is at most $(\beta+u+v)/2$. Equality with $Z>0$ would require $A_{\rm tr}$ to be a scalar matrix, which forces $v=0$. This is excluded by strictly positive channels. Taking $v\downarrow0$ and $\beta=u=(B/n-v)/2$ approaches equality. Therefore

$$
 \boxed{\qquad\sup_k\lambda_A=\frac{B}{2n},\qquad
          \text{the supremum is not attained for }k>0.\qquad}  \tag{R23}
$$

The strictly positive uniform choice

$$
 (k_{i1},k_{i2},k_{i3},k_{i4})
      =\frac{B}{15n}(4,1,5,5)
$$

has exact full-network gap $B/(3n)$, since the two transverse eigenvalues are $B/(3n)$ and $3B/(4n)$.

For B, (R14) at $q=1/4,s=1$ gives the attained optimum

$$
 \boxed{\qquad\Lambda_B
  =\frac{B}{n}\frac{4a}{1+\sqrt a+17a/4},
  \qquad a=\frac{M}{1+5n}.\qquad}                              \tag{R24}
$$

The ratio of A's optimal supremum to B's optimal rate is exactly

$$
 \frac{1+\sqrt a+17a/4}{8a}
      \sim\frac{5n}{8M}\quad(n\to\infty,\ M\text{ fixed}).      \tag{R25}
$$

Thus complete scalar stationary interval data, even augmented by the same total effective-prefactor budget and the same conserved amount, do not determine the achievable asymptotic relaxation rate up to any size-independent multiplicative factor. The mismatch has an optimized lower and upper calculation; it cannot be removed by reallocating B's allowed channel prefactors.

##### B.7.7.3 Exact concentration crossover

The comparison is not that B is always slower. The ratio of the optimal values in (R25) is

$$
 {\cal R}(a)=\frac1{8a}+\frac1{8\sqrt a}+\frac{17}{32},
$$

which strictly decreases with $a$. The equation ${\cal R}(a)=1$ is
$15(\sqrt a)^2-4\sqrt a-4=0$, or
$(3\sqrt a-2)(5\sqrt a+2)=0$. Consequently the crossover occurs exactly at

$$
 a=4/9,\qquad M=\frac49(1+5n).                                \tag{R29}
$$

Below this concentration, A's supremal rate is strictly greater than B's maximum rate, so some strictly positive A designs are faster than every B design. Above it, B's attained optimum is strictly faster than every A design. At the crossing the numerical optimal values are equal, but B attains its optimum while A only approaches it. In the high-concentration limit, ${\cal R}(a)\to17/32$. Any exact dynamic feasibility decision must respect this attainment distinction; a threshold strictly between unequal optimal values avoids it.

#### B.7.8 Global attraction, stated separately from the optimized local rate

For fixed positive parameters, B's unique positive steady state is in fact globally attractive on the nonnegative mass simplex. This is a standard detailed-balance entropy argument specialized here, not a claim of a new general stability principle.

The simplex is forward invariant and compact, so polynomial solutions exist globally. Every nonzero-mass initial condition enters the positive simplex for every positive time. One direct proof writes

$$
 \dot x=-x\sum_i(\alpha_i+\gamma_i y_i)
                         +\sum_i(\beta_i y_i+\delta_i z_i^2),
$$

where $\alpha_i=r_i\beta_i,\ \gamma_i=q_i\delta_i$. Variation of constants shows that $x$ becomes and remains positive. Then the corresponding linear-source equation for each $y_i$, followed by the positive-source equation for $z_i$, gives positivity of all coordinates.

On the positive simplex take
$V(c)=\sum_j[c_j\log(c_j/c_j^*)-c_j+c_j^*]$.
For each aggregate reversible pair with forward/backward fluxes $F,R$, its contribution to $-\dot V$ is $(F-R)\log(F/R)$. The elementary inequality

$$
 (F-R)\log(F/R)\ge4(\sqrt F-\sqrt R)^2
$$

therefore gives $\dot V\le-W(c)$, where $W$ is a nonnegative continuous function on the whole compact simplex. Its zeros require every aggregate pair to balance. There is no boundary such zero: $x=0$ forces every $y_i=z_i=0$; when $x>0$, all balances force positive $y_i,z_i$. Thus its only zero on the mass simplex is $c^*$.

Since $V$ is bounded below, $\int_0^\infty W(c(t))dt\lt \infty$. The trajectory has bounded derivative on the compact simplex, so $W(c(t))$ is uniformly continuous. The usual interval argument then forces $W(c(t))\to0$, and compactness plus uniqueness of its zero gives $c(t)\to c^*$.

This proves global attraction but does not replace a quantitative global entropy-dissipation estimate by the local gap. The optimized formulas (R11), (R14), (R20) and (R24) retain their explicitly local asymptotic meaning.


### B.8 Finite kinetic contrast and complete-probe precision

#### B.8.1 The common resource class

Use the original mechanisms $A_n$ and $B_n$ with $K=16$, $n\ge1$, total concentration $M>0$ and the same fixed dimensional normalization. For a total effective-prefactor budget $B>0$ and contrast $R\ge1$, impose

$$
\mathcal K_n(B,R)=\left\{k\in\mathbb R_{>0}^{4n}:\sum_{i,j}k_{ij}=B,
\quad k_{ij}\le Rk_{ab}\text{ for every pair of channels}\right\}.
$$

The budget is a sum of nondimensional effective prefactors. This set is a nonempty compact convex polytope: each component is at least $B/[1+(4n-1)R]$. Scaling every channel by a common positive number scales the concentration vector field and every local relaxation rate by that number, but leaves all stationary ratios unchanged.

Let $U_A(R)$ and $U_B(R)$ be the single-module sets of two log ratios obtained with $k_j\in[1,R]$. The stationary attainable log-ratio sets under the common resource class are exactly

$$
\mathcal U_{A,n}(B,R,M)=U_A(R)^n,\qquad
\mathcal U_{B,n}(B,R,M)=U_B(R)^n. \tag{P1}
$$

**Proof.** Divide any admissible vector by its smallest entry. Every resulting entry lies in $[1,R]$, so each module lies in the indicated single-module set. Conversely, select a witness in $[1,R]^4$ for each module, concatenate them, and multiply by $B$ divided by their sum. The resulting vector has the required global budget and contrast, with the same stationarity equations. The shared-pool normalization (32) fixes $M$ and imposes no additional ratio equation. Both directions use the actual channel currents, including B's different molecularities. Stability follows from the full-network proofs in Section 6. The stationary-state maps are continuous, and the resource sets are compact and connected. Consequently each scalar range is a closed interval with attained endpoints. $\square$

Write

$$
a_R=\frac{R+16}{R+1},\qquad b_R=\frac{1+16R}{R+1}.
$$

The B set is the explicit parallelogram

$$
P_R=\left\{(u,v):\log a_R\le u\le\log b_R,
\quad\log(a_R/16)\le2v-u\le\log(b_R/16)\right\}. \tag{P2}
$$

Indeed, $y/x$ and $z^2/(xy)$ depend on separate parameter pairs, and each pair ratio independently spans $[1/R,R]$. The old core $Q$ lies in $P_R$ if and only if $R\ge14$. Necessity follows from its corner $r=2$ or $q=1/8$; substitution of the four endpoints proves sufficiency. The explicit baseline realization (39) has per-module sum one and contrast at most fourteen. Multiplying every rate by $B/n$ realizes every point of $Q^n$ with $k_{ij}\in[B/(30n),7B/(15n)]$.

A's constrained set is contained in its old two-triangle set in each module. Thus, with the original uniform probability measure $\mu_n$ on $Q^n$,

$$
\begin{aligned}
\mu_n\bigl(\mathcal U_{A,n}(B,R,M)\cap Q^n\bigr)&\le2^{-n},\\
\mu_n\bigl(\mathcal U_{B,n}(B,R,M)\cap Q^n\bigr)&=1
\qquad(R\ge14).
\end{aligned}\tag{P3}
$$

No equality is asserted for the finite-contrast A fraction.

#### B.8.2 Exact leakage of one scalar endpoint

For the probe $u=\log(y/x)$, the maximal stationary ratios are

$$
\max_{U_B(R)}e^u=\frac{16R+1}{R+1},\qquad
\max_{U_A(R)}e^u=\frac{16R+3/2}{R+9/8}. \tag{P4}
$$

For A, put $c=k_3k_4/(k_3+k_4)$. Then $r=(k_1+16k_2+c)/(k_1+k_2+c/4)$. Its derivative in $k_1$ is negative and its derivative in $k_2$ is positive for every allowed $c$. Set $k_1=1$ and $k_2=R$. The derivative in $c$ is then negative, and $c$ has minimum $1/2$ at $k_3=k_4=1$. This proves the A formula with an attained endpoint. The B formula follows from the same first-pair monotonicity. Their positive logarithmic difference is

$$
\delta_R=\log\left(1+\frac{12R-3}{128R^2+140R+12}\right)>0. \tag{P5}
$$

Hence the exact interval datasets differ for every finite $R\ge1$. Moreover, $R\delta_R\to3/32$ as $R\to\infty$. Exact unrestricted equivalence therefore cannot be transferred to this constrained resource class.

#### B.8.3 All mixed probes: a matching precision order

For $C\in\{A,B\}$ and $p\in\mathbb R^{2n}$, define the upper endpoint

$$
h_{C,n,R}(p)=\max_{u\in\mathcal U_{C,n}(B,R,M)}p^Tu.
$$

Lower endpoints equal $-h_{C,n,R}(-p)$, so this records the complete intervals. Define their normalized distance by

$$
D_{n,R}=\sup_{\|p\|_1\le1}
\left|h_{A,n,R}(p)-h_{B,n,R}(p)\right|. \tag{P6}
$$

This norm fixes observable precision: multiplying a probe by a scalar also multiplies its permitted error. Arbitrary stoichiometric multiplication supplies no free precision amplification. By continuity, rational directions give the same supremum.

For every $n\ge1$ and $R\ge14$,

$$
D_{n,R}=D_{1,R},\qquad
\delta_R\le D_{1,R}\le\eta_R:=\log\left(1+\frac{75}{4R}\right). \tag{P7}
$$

Thus $D_{n,R}=\Theta(R^{-1})$, uniformly in $n,B,M$. This determines the order, not the exact distance or its leading constant.

**Dimension independence.** Product structure yields $h_{C,n,R}(p)=\sum_i h_{C,1,R}(p_i)$. Positive homogeneity and the triangle inequality bound the difference by $D_{1,R}\sum_i\|p_i\|_1=D_{1,R}\|p\|_1$. Concentrating a direction in one module proves equality of the suprema. Equation (P4) gives the lower bound.

**The upper bound.** Let $P$ be the unrestricted parallelogram with vertices $(0,0)$, $(0,-\log4)$, $(\log16,0)$ and $(\log16,\log4)$. Both constrained sets lie in $P$. Put $c=R/(R+1)$ and

$$
r_- =\frac{R+16+c}{R+1+c/4},\qquad
r_+ =\frac{1+16R+c}{1+R+c/4}.
$$

In the same vertex order, choose the following four admissible A vectors:

$$
(R,1,R,1),\quad(R,1,1,R),\quad(1,R,R,1),\quad(1,R,1,R). \tag{P8}
$$

The first two have $r=r_-$ and the last two have $r=r_+$. In each case $s=(k_3+k_4r/4)/(k_3+k_4)$. For $R\ge14$,

$$
\begin{aligned}
1\lt r_-<4,&\qquad r_--1\le\frac{63}{4R},\\
8\lt r_+<16,&\qquad16-r_+\le\frac{18}{R+1}.
\end{aligned}
$$

At the first vertex, the $u$ error is at most $\log(1+63/(4R))$ and the $v$ error is at most $\log(1+1/R)$. At the second, $4s=1+[3+R(r_--1)]/(R+1)$, so the $v$ error is at most $\eta_R$. At the third, the two errors are at most $\log(1+9/(4R))$ and $\log(1+3/R)$. At the fourth,

$$
\frac4s=1+\frac{12+R(16-r_+)}{4+Rr_+}
\le1+\frac{15}{4R},
$$

and the $u$ error has the preceding bound. Every vertex of $P$ therefore has an actual A witness within $\eta_R$ in infinity norm.

For B, the independent coordinates $u$ and $2v-u$ have endpoint errors at most $\log a_R\le\log(1+15/R)$. The $v$ error is at most half the sum of these errors. Thus every $P$ vertex has a B witness within $\log(1+15/R)\le\eta_R$. For $\|p\|_1\le1$, choose a vertex maximizing $p^Tu$ and its witness in either set. This proves $0\le h_P(p)-h_{C,1,R}(p)\le\eta_R$. Both deficits lie in the same interval $[0,\eta_R]$, so the absolute difference between them is at most $\eta_R$. $\square$

Explicit constants are $9/(289R)\le\delta_R$ and $\eta_R\le75/(4R)$ for $R\ge14$. The first follows from $\log(1+x)\ge x/(1+x)$, $12R-3\ge9R$ and $128R^2+152R+9\le289R^2$.

#### B.8.4 A deterministic bounded-error observation model

The unknown mechanism is one of the two specified networks. The observation is a function $z(p)$ on rational directions $\|p\|_1\le1$ satisfying $\sup_p|z(p)-h_{C,n,R}(p)|\le\varepsilon$. It may contain infinitely many endpoints. Errors are adversarial and uniformly bounded, with no independence assumption. Negative directions encode lower endpoints.

The two closed error balls intersect if and only if $\varepsilon\ge D_{1,R}/2$. Necessity is the triangle inequality; sufficiency follows from $z=(h_A+h_B)/2$. Consequently:

- If $\varepsilon\lt \delta_R/2$, a threshold between the two possible $u$ endpoints identifies the mechanism perfectly.
- If $R\ge14$ and $\varepsilon\ge\eta_R/2$, all normalized endpoints admit a common observation. At the excluded target $r_i=4,s_i=9/8$, no randomized rule has worst-case stable-realizability error below $1/2$; a fair coin attains this bound when B is feasible.
- For uniformly distributed targets in $Q^n$ and $R\ge14$, the same observation gives worst-case averaged realizability error at least $(1-2^{-n})/2$, because the labels differ on measure at least $1-2^{-n}$. This is a lower bound, not the exact finite-contrast average risk.

If the decision includes a local rate threshold $\gamma$, these statements apply where an admissible B realization with that rate is proved. The interval observation is computed over the entire budget-and-contrast class. No equality or closeness is asserted for a different dataset containing only fast states. The following rate certificate enters the decision without redefining the supplied data.

#### B.8.5 A uniform attainable rate on the full core

The equal-pair baseline construction has $\beta_i=\delta_i=B/(2n)$. Let $a=x^*=M/[1+\sum_i(r_i+s_i)]$. By (R3)--(R5), the positive decay spectrum of the full concentration Jacobian equals that of the $2n$-dimensional reaction Gram matrix. This is a block diagonal matrix plus a positive semidefinite rank-one term. Each block has trace $(B/(2n))[1+a(q_i+4s_i)]$ and determinant $4as_i(B/(2n))^2$. Its smaller eigenvalue is at least determinant divided by trace.

On $Q$, one has $r_i\in[2,8]$, $q_i\in[1/8,1/2]$ and $s_i\in[1/2,2]$. Therefore the whole-network local gap is at least

$$
\gamma_0(n,B,M)=\frac{BM}{n[1+10n+(17/2)M]}. \tag{P9}
$$

Indeed, $q_i+4s_i\le17/2$, $s_i\ge1/2$ and $a\ge M/(1+10n)$. The block bound is at least $(B/n)a/[1+(17/2)a]$, an increasing function of $a$. Substitution proves (P9). This is a uniform attainable lower bound, not the exact heterogeneous optimum. Combining $R\ge14$, $\varepsilon\ge\eta_R/2$ and $\gamma\le\gamma_0$ proves the averaged decision bound under the three stated resource, precision and speed conditions.

The Gram matrix has size $2n$. The concentration Jacobian has size $2n+1$ and a mass-conservation zero eigenvalue. The explicit correspondence in (R3)--(R5) is what turns the block estimate into a bound on the complete coupled dynamics.

### B.9 Operational consequences and resource interpretation

#### B.9.1 Exact static data can conceal a dynamic decision

Use the common waist target in Section 7.7 and suppose $a=M/(1+5n)<4/9$. The interval data of the two mechanisms, computed over all positive rates with total budget $B$, are exactly equal. Nevertheless,

$$
\Lambda_B\lt \sup\lambda_A.
$$

For any prescribed threshold $\gamma$ strictly between these two values, B cannot realize that target with local gap at least $\gamma$, whereas A can. The latter follows from the positive sequence approaching its strict supremum; it does not assert attainment at the endpoint. A rule receiving only the common interval summary, $n,M,B$, and this common target receives identical inputs for opposite correct answers. Its minimum worst-case randomized decision error is exactly $1/2$: the sum of its two error probabilities is one, and a fair coin attains the bound. This elementary statistical argument is an operational consequence of the optimized all-rate bounds, not a new general testing theorem. At the exact concentration crossover the A supremum is not attained, so endpoint decisions must retain that distinction.

The contrast-constrained version uses a different data space. For $n\ge2$ and $R\ge14$, choose the excluded target $r_i=4,s_i=9/8$ and a speed threshold no larger than the exact attained value (R20). If the error tolerance is at least $\eta_R/2$, Section 8 gives a common valid observation of all normalized directional endpoints. A cannot make this target stationary; B can meet the stated speed threshold with the same total budget and contrast. The worst-case decision error is again exactly $1/2$. For uniformly distributed targets in $Q^n$, a threshold at most (P9) gives the averaged lower bound $(1-2^{-n})/2$. These data are budget-and-contrast interval data; they have not been redefined to include only fast states.

#### B.9.2 A limited ideal catalytic implementation of the budget

An effective-prefactor sum can be given a concrete ideal mass-action meaning. For each original reversible channel, put a separate species $E_e$ on both sides of that channel. Its net stoichiometric coefficient is zero, so its concentration stays constant during a run. With specified equal bare catalytic sensitivities after a single fixed reference normalization, the effective common forward/reverse multiplier is $k_e=[E_e]$. Allocating a total ideal catalyst inventory $\sum_e[E_e]=B$ then realizes the mathematical budget used above. Catalytic multiplier control is established in [15]; practical protein costs generally require rate-law and enzyme-specific weights [16].

This construction is an interpretation within a precisely specified ideal model. Explicit catalysts increase the full species list and add conserved inventories; the single total $M$ and the probe coordinates in this paper refer to the reacting core, with catalyst allocations treated as design parameters. Including a catalyst also increases the molecularity of its full reaction. No shared-enzyme binding intermediate, saturation model, general protein cost, power budget or experimental synthesis claim follows from this construction. Local detailed-balance ratios are unchanged because the same catalyst multiplies both directions.

#### B.9.3 An exact control using target gross activity

Flux-based activities and sums of effective prefactors are distinct resources [20]. The following control quantifies that distinction within the same paired mechanisms.

This section concerns only the common waist target of the specified A/B pair, with $K=16$ and $n\ge2$. It does not assert a general weighted-resource theorem. The performance remains the local Jacobian spectral gap. The alternative resource below is evaluated at the prescribed stationary target; it is not a requirement that instantaneous activity remain constant along the entire relaxation trajectory.

##### B.9.3.1 Original-channel gross activity

Fix

$$
 c^*=a(1,4,1,\ldots,4,1),\qquad
 a=\frac{M}{1+5n}>0.
$$

For each of the original $4n$ reversible channels, write its forward and reverse one-way mass-action fluxes as $j_e^+(c;k)$ and $j_e^-(c;k)$. Define

$$
 \mathcal A(c^*;k)
      =\sum_{e=1}^{4n}\bigl[j_e^+(c^*;k)+j_e^-(c^*;k)\bigr].
                                                               \tag{A1}
$$

Each specified channel's one-way flux is counted once, with no extra multiplier for the number of molecules it changes. Thus (A1) is neither a sum of net currents nor a stoichiometrically weighted species turnover. The forward and reverse contributions are summed before any cancellation.

For A, every positive target-realizing vector has the form

$$
 k_{i1}=4\beta_i/5,\quad k_{i2}=\beta_i/5,\quad
 k_{i3}=u_i,\quad k_{i4}=v_i,\qquad \beta_i,u_i,v_i>0.
$$

For B, the corresponding parametrization is

$$
 k_{i1}=4\beta_i/5,\quad k_{i2}=\beta_i/5,\quad
 k_{i3}=\delta_i/5,\quad k_{i4}=4\delta_i/5,\qquad
 \beta_i,\delta_i>0.
$$

The individual forward-plus-reverse fluxes at the target are:

| Original channel | Mechanism A | Mechanism B |
| --- | --- | --- |
| 1 | $5a k_{i1}$ | $5a k_{i1}$ |
| 2 | $20a k_{i2}$ | $20a k_{i2}$ |
| 3 | $2a u_i$ | $5a^2 k_{i3}$ |
| 4 | $2a v_i$ | $5a^2 k_{i4}/4$ |

Therefore the exact resource constraints are

$$
 \boxed{\mathcal A_A=2a\sum_i(4\beta_i+u_i+v_i),\qquad
        \mathcal A_B=2a\sum_i(4\beta_i+a\delta_i).}             \tag{A2}
$$

These expressions also equal the gross flux sums of the two aggregated reaction pairs in B, and of the three aggregated edges in A, because aggregation sums forward fluxes and reverse fluxes separately. This equality does not imply that the original driven channels are individually balanced. For example, the first two original currents are
$-12a\beta_i/5$ and $+12a\beta_i/5$; B's third and fourth original currents are $+3a^2\delta_i/5$ and $-3a^2\delta_i/5$. Their cancellation leaves positive gross activity.

##### B.9.3.2 Exact optimized comparison

Let $\mathcal A_0>0$ be the common allowed target activity. Over all strictly positive target-realizing rates satisfying $\mathcal A(c^*;k)=\mathcal A_0$,

$$
 \boxed{
 \sup_k\lambda_A(c^*;k)
   =\max_k\lambda_B(c^*;k)
   =\frac{\mathcal A_0}{10an}
   =\frac{\mathcal A_0}{2(M-a)}.
 }                                                             \tag{A3}
$$

B attains this value with positive rates. A has the same supremum but never attains it while all original channel prefactors remain positive.

###### Reduction to uniform modules

At this target the two aggregate concentration dynamics are reversible/detailed balanced. Their negative fixed-target Jacobians are similar through the same positive concentration Hessian to symmetric positive semidefinite decay matrices. These matrices depend linearly on their rate parameters. The smallest eigenvalue on the fixed orthogonal complement of the zero mode is the infimum of linear Rayleigh quotients, hence is concave in the rates.

Averaging a legal design over all permutations of the $n$ modules preserves the target, positivity and (A2), and cannot decrease its gap. It therefore suffices for the optimal upper bounds to consider uniform $\beta,u,v$, respectively uniform $\beta,\delta$.

For $n\ge2$, the transverse-mode matrices are

$$
 L_A=\begin{pmatrix}\beta+v/4&-v/2\\-v/2&u+v\end{pmatrix},
 \qquad
 L_B=\begin{pmatrix}\beta+a\delta/4&-a\delta\\-a\delta&4a\delta\end{pmatrix}.
                                                               \tag{A4}
$$

The full gap equals the smaller eigenvalue of the displayed matrix. To check that the collective mode cannot introduce a smaller rate, for B the full positive-spectrum Gram matrix is
$I_n\otimes G_B+{\bf1}_n{\bf1}_n^T\otimes ww^T$, where

$$
 G_B=\begin{pmatrix}\beta&-\sqrt{a\beta\delta}/2\\
          -\sqrt{a\beta\delta}/2&17a\delta/4\end{pmatrix},
 \qquad w=(2\sqrt\beta,\sqrt{a\delta})^T.
$$

The matrices $G_B$ and $L_B$ have the same trace and determinant. The $n-1$ transverse blocks are $G_B$, and the collective block is $G_B+nww^T$. For A, put
$C=\begin{pmatrix}4\beta+v&-v\\-v&u+v\end{pmatrix}$
and $D_0=\operatorname{diag}(1/4,1)$. Its corresponding Gram matrix is

$$
 I_n\otimes C^{1/2}D_0C^{1/2}
 +{\bf1}_n{\bf1}_n^T\otimes C^{1/2}{\bf1}_2{\bf1}_2^TC^{1/2}.
$$

This follows by using the transfer basis
$(e_{Y_i}-e_X,e_{Z_i}-e_X)$: the reversible conductance block is $aC$, and the concentration-Hessian Gram is $a^{-1}$ times a block-diagonal leaf term plus the common-root rank-one term. The transverse block has the same spectrum as $D_0^{1/2}CD_0^{1/2}=L_A$; the collective block is a positive rank-one addition. Thus (A4) gives the full gap in both cases. The assumption $n\ge2$ is essential to this transverse-mode argument.

###### B: an attained maximum

Let $z=(2,1)^T$. Directly from (A4),

$$
 z^TL_Bz=4\beta+a\delta,\qquad \|z\|^2=5.
$$

Hence

$$
 \lambda_B\le\frac{4\beta+a\delta}{5}
       =\frac{\mathcal A_0}{10an}=:\gamma_0.
$$

Choose

$$
       \beta=\frac98\gamma_0,\qquad
       \delta=\frac{\gamma_0}{2a}.                            \tag{A5}
$$

Then $4\beta+a\delta=5\gamma_0$, so the prescribed activity is exact. Moreover,

$$
 L_B-\gamma_0 I
   =\gamma_0
      \begin{pmatrix}1/4&-1/2\\-1/2&1\end{pmatrix}\ge0,
$$

with null vector $z$. Thus the full gap is exactly $\gamma_0$. In terms of the original positive prefactors, the attaining vector in every module is

$$
 (k_{i1},k_{i2},k_{i3},k_{i4})
     =\left(\frac9{10}\gamma_0,\frac9{40}\gamma_0,
                          \frac{\gamma_0}{10a},
                          \frac{2\gamma_0}{5a}\right).        \tag{A6}
$$

For an additional spectral check, its full positive decay spectrum consists of $\gamma_0$ with multiplicity $n-1$, $9\gamma_0/4$ with multiplicity $n$, and $(1+5n)\gamma_0$ with multiplicity one.

###### A: the same supremum, without attainment

Suppose a uniform positive A design has gap at least $\gamma>0$. Write

$$
 L_A-\gamma I=\begin{pmatrix}\alpha&-v/2\\-v/2&d\end{pmatrix}.
$$

Positive semidefiniteness implies $\alpha,d\ge0$ and
$\alpha d\ge v^2/4$. Expressing the activity cost gives

$$
\begin{aligned}
 4\beta+u+v
 &=5\gamma-v+4\alpha+d\\
 &\ge5\gamma-v+4\sqrt{\alpha d}\\
 &\ge5\gamma+v>5\gamma.
\end{aligned}                                                    \tag{A7}
$$

Thus every positive uniform design has gap strictly below
$\mathcal A_0/(10an)$. The symmetry reduction proves the same strict upper bound for every heterogeneous positive design: its uniform average is still positive, has the same activity, and has at least its gap.

Conversely, for $0\lt \varepsilon<1$, choose

$$
 \beta=u=\gamma_0(1-\varepsilon),\qquad
 v=5\gamma_0\varepsilon.                                      \tag{A8}
$$

The activity is exactly $\mathcal A_0$. The transverse matrix is

$$
 L_A=\gamma_0(1-\varepsilon)I
      +v\begin{pmatrix}1/4&-1/2\\-1/2&1\end{pmatrix},
$$

so the full gap equals $\gamma_0(1-\varepsilon)$. All original prefactors remain positive. Letting $\varepsilon\downarrow0$ proves the claimed supremum; attaining it would require a zero fourth-channel prefactor.

##### B.9.3.3 What the control comparison changes

At this same target, a fixed sum of effective prefactors produced different optimized A/B rates and a dilute large-$n$ ratio proportional to $n/M$. Replacing that resource by original-channel target activity removes the difference between their optimal **numerical values**, while leaving the attainment distinction.

There is no contradiction. At B's activity-optimal design, its total effective-prefactor requirement is

$$
      \sum_{i,j}k_{ij}=n\gamma_0\left(\frac98+\frac1{2a}\right).
$$

A's sequence (A8) uses
$n\gamma_0(2+3\varepsilon)$, approaching $2n\gamma_0$.
At fixed $M$, maintaining the same target activity permits B's bimolecular prefactors to grow with dilution. The original prefactor-budget comparison forbids that extra allocation. The two optimization problems therefore impose genuinely different resource constraints.

Equation (A3) is a transparent control showing that the earlier speed separation depends on the chosen resource definition. It does not invalidate the exact prefactor-budget formulas. It also does not identify activity with dissipation, give a trajectory speed limit, impose an activity bound away from the target, or extend the result to arbitrary targets or reaction networks.

#### B.9.4 Relation to kinetic control and response results

The thermodynamic probe bounds of [1] supply necessary concentration and topology restrictions. Their one-sided inference claim is preserved. Time-dependent optimal control under local rate capacities and an adiabatic dissipation objective [17] is a different optimization from a positive autonomous allocation at a fixed target. Thermodynamic response inequalities [18] and finite-perturbation response bounds [19] also concern different observation models. Our precision error is an explicitly normalized deterministic endpoint error, not intrinsic state fluctuations or a derived sample-size law. Flux-activity speed limits [20] use kinetic quantities distinct from a sum of bare prefactors, and local spectral decay is distinct from their trajectory speed.

The exact formulas here apply to the stated shared-pool mechanism. For smaller module counts with an unbalanced target, (R13) and the strict improvement theorem remain valid, but a general closed optimum is not supplied. No analogous all-target formula is asserted for arbitrary reaction hypergraphs. Equality of all finite-contrast datasets is false for this pair; (P7) proves its quantitative replacement. The dilute $BM/n^2$ scaling assumes fixed $M$ as $n$ grows, while the uniform core law is $(B/n)\min\{1,M/n\}$. Global attraction proved in Section 7.8 does not change the optimized quantity into a global contraction constant. These boundaries are part of the conclusions.

![Exact common-target relaxation capacities and certified finite-contrast data bounds. Left: for fixed total concentration $M=1$, the optimized B rate decreases with module count while the A supremum is $B/(2n)$; the plotted vertical quantity is $n\lambda/B$. Right: proven lower and upper bounds for the half-distance between complete normalized interval datasets. The shaded region represents an unresolved constant range, not numerical uncertainty or measured data.](figures/resource_precision.png)


### B. References

1. S. Liang, P. De Los Rios and D. M. Busiello, *Thermodynamic Space of Chemical Reaction Networks*, Physical Review X **16**, 041026 (2026). [DOI: 10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5). Published 26 October 2026; see Eqs. (24), (29), Secs. IV.C--D.
2. S. Liang, P. De Los Rios and D. M. Busiello, *Thermodynamic Bounds on Symmetry Breaking in Linear and Catalytic Biochemical Systems*, Physical Review Letters **132**, 228402 (2024). [DOI: 10.1103/PhysRevLett.132.228402](https://doi.org/10.1103/PhysRevLett.132.228402).
3. A. Ben-Tal and M. Teboulle, *A geometric property of the least squares solution of linear equations*, Linear Algebra and its Applications **139**, 165--170 (1990). [DOI: 10.1016/0024-3795(90)90395-S](https://doi.org/10.1016/0024-3795(90)90395-S).
4. C. Z. Gilstein and E. E. Leamer, *The Set of Weighted Regression Estimates*, Journal of the American Statistical Association **78**(384), 942--948 (1983). [DOI: 10.1080/01621459.1983.10477044](https://doi.org/10.1080/01621459.1983.10477044).
5. M. G. Gollub, H.-M. Kaltenbach and J. Stelling, *Probabilistic thermodynamic analysis of metabolic networks*, Bioinformatics **37**(18), 2938--2945 (2021). [DOI: 10.1093/bioinformatics/btab194](https://doi.org/10.1093/bioinformatics/btab194).
6. C. Maes and K. Netočný, *Heat Bounds and the Blowtorch Theorem*, Annales Henri Poincaré **14**, 1193--1202 (2013). [DOI: 10.1007/s00023-012-0214-8](https://doi.org/10.1007/s00023-012-0214-8).
7. G. Craciun, A. Dickenstein, A. Shiu and B. Sturmfels, *Toric dynamical systems*, Journal of Symbolic Computation **44**(11), 1551--1565 (2009). [DOI: 10.1016/j.jsc.2008.08.006](https://doi.org/10.1016/j.jsc.2008.08.006).
8. M. M. Lin, *Circuit Reduction of Heterogeneous Nonequilibrium Systems*, Physical Review Letters **125**, 218101 (2020). [DOI: 10.1103/PhysRevLett.125.218101](https://doi.org/10.1103/PhysRevLett.125.218101). Consulted at abstract/metadata level.
9. A. Akbari, J. T. Yurkovich, D. C. Zielinski and B. O. Palsson, *The quantitative metabolome is shaped by abiotic constraints*, Nature Communications **12**, 3178 (2021). [DOI: 10.1038/s41467-021-23214-9](https://doi.org/10.1038/s41467-021-23214-9).
10. J. C. Baez and B. S. Pollard, *A Compositional Framework for Reaction Networks*, Reviews in Mathematical Physics **29**, 1750028 (2017). [DOI: 10.1142/S0129055X17500283](https://doi.org/10.1142/S0129055X17500283). Author manuscript: arXiv:1704.02051v5.
11. Y. Lu, C. Gao and D. Dochain, *Chemical reaction network decomposition technique for stability analysis*, Automatica, 110650 (2022). [DOI: 10.1016/j.automatica.2022.110650](https://doi.org/10.1016/j.automatica.2022.110650). Author manuscript: arXiv:2102.10636.
12. B. S. Hernandez, P. V. N. Lubenia, M. D. Johnston and J. K. Kim, *A framework for deriving analytic steady states of biochemical reaction networks*, PLOS Computational Biology **19**(4), e1011039 (2023). [DOI: 10.1371/journal.pcbi.1011039](https://doi.org/10.1371/journal.pcbi.1011039).

13. J. Sun, S. Boyd, L. Xiao and P. Diaconis, *The Fastest Mixing Markov Process on a Graph and a Connection to a Maximum Variance Unfolding Problem*, SIAM Review **48**(4), 681--699 (2006). [DOI: 10.1137/S0036144504443821](https://doi.org/10.1137/S0036144504443821). Author manuscript inspected at Sections 1.2, 3--4 and 6.
14. J. Saunderson, V. Chandrasekaran, P. A. Parrilo and A. S. Willsky, *Diagonal and Low-Rank Matrix Decompositions, Correlation Matrices, and Ellipsoid Fitting*, SIAM Journal on Matrix Analysis and Applications **33**(4), 1395--1416 (2012). [DOI: 10.1137/120872516](https://doi.org/10.1137/120872516). Author manuscript arXiv:1204.1220; Section 3.2, Theorem 3.4 and its earlier attributions.
15. Y. Himeoka, S. A. Horiguchi, N. Shiraishi, F. Xiao and T. J. Kobayashi, *Local stabilizability implies global controllability in catalytically-controlled reaction networks*, Communications Physics (2026). [DOI: 10.1038/s42005-026-02727-z](https://doi.org/10.1038/s42005-026-02727-z). Published 8 July 2026; publisher record and author manuscript arXiv:2505.06834v3 inspected.
16. E. Noor, A. Flamholz, A. Bar-Even, D. Davidi, R. Milo and W. Liebermeister, *The Protein Cost of Metabolic Fluxes: Prediction from Enzymatic Rate Laws and Cost Minimization*, PLOS Computational Biology **12**, e1005167 (2016). [DOI: 10.1371/journal.pcbi.1005167](https://doi.org/10.1371/journal.pcbi.1005167).
17. Y. Zhang, Q. Ouyang and Y. Tu, *Geometry of Optimal Control in Chemical Reaction Networks in the Adiabatic Limit*, Physical Review Letters **134**, 018001 (2025). [DOI: 10.1103/PhysRevLett.134.018001](https://doi.org/10.1103/PhysRevLett.134.018001).
18. J. A. Owen, T. R. Gingrich and J. M. Horowitz, *Universal Thermodynamic Bounds on Nonequilibrium Response with Biochemical Applications*, Physical Review X **10**, 011066 (2020). [DOI: 10.1103/PhysRevX.10.011066](https://doi.org/10.1103/PhysRevX.10.011066).
19. R. Bao and S. Liang, *Nonlinear Response Identities and Bounds for Nonequilibrium Steady States*, arXiv:2412.19602v6 (2026 version). [Author preprint](https://arxiv.org/html/2412.19602v6). No journal publication is claimed for the inspected version.
20. R. Nagayama, K. Yoshimura and S. Ito, *Infinite variety of thermodynamic speed limits with general activities*, Physical Review Research **7**, 013307 (2025). [DOI: 10.1103/PhysRevResearch.7.013307](https://doi.org/10.1103/PhysRevResearch.7.013307).
