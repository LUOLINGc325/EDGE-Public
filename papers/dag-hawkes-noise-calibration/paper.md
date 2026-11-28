---
title: "Identifiability and sharp statistical scales in contaminated Hawkes DAGs"
subtitle: "Third-order inversion, weak-interaction minimax bounds, and regular causal flux"
author: "Wen Weixiang"
date: "27 November 2026"
lang: en
---

# Abstract

We study stationary multivariate Hawkes processes on an unknown labelled directed acyclic graph, observed after independent Poisson events with unknown coordinatewise rates have been added. The kernels are arbitrary nonnegative causal integrable functions. We retain the constructive third-order identification theory: the observed mean, integrated covariance and ordinary integrated third cumulants identify the integrated graph and every active parent's latent, immigration and contamination rates; only the immigration-plus-contamination rate is identifiable at a sink. Supplying the ordinary matrix spectrum identifies all kernels almost everywhere. We then give a sharp statistical classification when the dimension and a common delay bound are fixed and every nonzero integrated edge lies in $[\kappa,2\kappa]$. For squared maximum-coordinate loss, the minimax risks for the edge matrix, the zero-padded active rate vector and the direct offspring flux are respectively of orders $\min\{\kappa^2,(T\kappa^2)^{-1}\}$, $\min\{1,(T\kappa^4)^{-1}\}$ and $\min\{\kappa^2,T^{-1}\}$. Exact directed support has error bounded above and below on the exponential information scale $T\kappa^2$. All lower bounds concern the complete observed event record. A weighted perturbation analysis prevents source deletion from multiplying the weak-signal singularity at each graph depth. A positive-lag covariance envelope both separates edges from indirect dependence and controls the loss of the flux estimator when the nonlinear inverse fails. Without knowing $\kappa$, the edge matrix has minimax squared risk of order $T^{-1/2}$ over the union of weak scales, whereas flux and the all-node immigration-plus-contamination background retain order $T^{-1}$. Removing a common delay bound destroys uniform graph and calibration recovery, even in two dimensions. The sharp weak-scale statements do not cover networks containing arbitrarily disparate strong and weak edges or a growing dimension; the broader population identification and the earlier conservative separated-class inverse remain valid and are included with their complete proofs.

# Part I. Sharp inference under uniformly weak interactions

## S1. Observation, targets and principal conclusions

A type-$j$ latent event produces type-$i$ children according to an independent Poisson process with causal density $h_{ij}$. Write $A_{ij}=\int_0^\infty h_{ij}(t)\,dt$; thus columns index parents. The nonzero entries of $A$ form an unknown labelled finite DAG. Latent immigrants have rates $\mu_i>0$, and the observed record is $Y_i=N_i+P_i$, where the $P_i$ are independent homogeneous Poisson processes with rates $\eta_i\ge0$, independent of the whole latent network. We observe the event times and types in $[0,T]$, with no origin labels, genealogy, topological ordering or observed prehistory. The process is stationary on the real line before restriction. Set

\[
R=(I-A)^{-1}=I+A+\cdots+A^{d-1},\qquad
\nu=R\mu,\qquad m=\nu+\eta,
\]
\[
J=A\operatorname{diag}(\nu),\qquad
b_0=\mu+\eta=m-J\mathbf1.
\tag{S1}
\]

The entry $J_{ij}$ is the stationary intensity of direct type-$j$ to type-$i$ offspring. It is a different target from the per-parent reproduction amplitude $A_{ij}$ or the unknown true parent rate $\nu_j$. The symbol $b_0$ denotes the all-node background vector; the scalar $b=(d-1)\tau$ used below denotes a cluster-span bound.

Let $\mathcal A(A)=\{j:\exists i,\ A_{ij}>0\}$ be the active-parent set. For fixed-dimensional loss define

\[
G(A,\mu,\eta)=
\big((\mathbf1_{j\in\mathcal A}\nu_j)_{j=1}^d,
     (\mathbf1_{j\in\mathcal A}\mu_j)_{j=1}^d,
     (\mathbf1_{j\in\mathcal A}\eta_j)_{j=1}^d,
     (\mathbf1_{j\notin\mathcal A}(\mu_j+\eta_j))_{j=1}^d\big).
\tag{S2}
\]

The mask is part of $G$. In particular, its padded sink coordinates must not be confused with the unmasked continuous vector $b_0$. Separate sink immigration and contamination are not identifiable, even from the full law. Our matching rate for $G$ is supported below by a subfamily whose first vertex remains active, so a varying contamination coordinate in that subfamily is exactly a coordinate of this target.

For upper bounds fix $d\ge2$, $0\lt a\le M$, $B\ge1$ and $\tau>0$. The class $\mathcal W_\kappa$ consists of the preceding models with

\[
A_{ij}\in\{0\}\cup[\kappa,B\kappa],\quad
\mu_i\in[a,M],\quad \eta_i\in[0,M],\quad
\operatorname{supp}(h_{ij})\subset[0,\tau].
\tag{S3}
\]

All kernel shapes within their support are unknown; no height or smoothness bound is imposed. Put $V=2M$, $H=6dVB^2$ and choose a fixed positive

\[
\kappa_0\le\min\{1/4,(2dB)^{-1},a/(8H)\}.
\tag{S4}
\]

Every sharp statement assumes $0<\kappa\le\kappa_0$. Constants may depend on the displayed fixed class parameters and on $\kappa_0$, but not on $T$, $\kappa$, graph topology or the unknown kernel shapes. Their dependence on dimension is not optimized. The lower bounds use the normalized subclass $a=1,M=4,B=2,\tau=1$, with the same sufficiently small $\kappa_0(d)$ from (S4). Lower-bound constructions that remain valid up to $1/4$ are always restricted to this common range when combined with the upper bounds. A nondegenerate unknown-amplitude interval, such as $B=2$, matters: if $B=1$, a present edge has known magnitude, so the amplitude-calibration lower experiment is no longer the same.

For a matrix or vector target $Q$, write
\[
\mathfrak R_Q(T,\kappa)=\inf_{\widehat Q}
 \sup_{\theta\in\mathcal W_\kappa}
 E_\theta\|\widehat Q-Q(\theta)\|_{\max}^2.
\]
The infimum ranges over all measurable estimators of the complete record. For directed support use its exact-recovery error probability, denoted $\mathfrak R_E$. In the normalized class the following bounds hold, with positive constants $c,C$.

**Theorem S (sharp fixed-dimensional classification).** For every $T>0$ and $0<\kappa\le\kappa_0(d)$,

| Target | Minimax risk or error |
|---|---|
| Integrated edge matrix $A$ | $\mathfrak R_A\asymp\min\{\kappa^2,(T\kappa^2)^{-1}\}$ |
| Identifiable masked rate vector $G$ | $\mathfrak R_G\asymp\min\{1,(T\kappa^4)^{-1}\}$ |
| Direct offspring flux $J$ | $\mathfrak R_J\asymp\min\{\kappa^2,T^{-1}\}$ |
| All-node background $b_0=\mu+\eta$ | $\mathfrak R_{b_0}\asymp\min\{1,T^{-1}\}$ |
| Exact labelled directed support | $\frac14 e^{-2T\kappa^2/3}\le\mathfrak R_E\le\min\{1,C e^{-cT\kappa^2}\}$ |

The edge and rate upper bounds are proved in Theorems W and R. The positive-lag construction proves the graph upper bound in Theorem G and the regular flux/background upper bounds in Theorem F. Theorems L3, L5 and L5F give full-record lower bounds. For the background lower bound, the empty-graph submodel has independent Poisson observations and $b_0=m$. Fix all coordinates except $\mu_1$, set $\eta_1=1$, and compare $\mu_1=2$ with $2+\delta$, where $\delta=c_1\min\{1,T^{-1/2}\}$. Both models belong to every normalized $\mathcal W_\kappa$. Their record relative entropy is at most $T\delta^2/3$, the target separation is $\delta$, and the two-point inequality (L2) gives the displayed lower order. This also establishes the short-record saturation without a missing boundary term.

The range $\kappa^{-2}\ll T\ll\kappa^{-4}$ has a precise interpretation. The graph can be recovered with probability tending to one while active rate calibration and relative edge amplitude $A/\kappa$ remain uniformly inestimable. The absolute matrix $A$ can still approach zero in squared error because the whole parameter class shrinks with $\kappa$. Flux is not subject to the same factorization obstruction: its minimax error is $T^{-1}$ whenever $T\kappa^2$ is large. This distinguishes the amount of causal event transport from its decomposition into a transmission amplitude and a true source rate.

Theorems A and AF further construct estimators not using $\kappa$. Over $\mathcal U=\bigcup_{0<\kappa\le\kappa_0}\mathcal W_\kappa$, including the empty graph, their matching squared risks are $T^{-1/2}$ for $A$ and $T^{-1}$ for $J$ and $b_0$, truncated by a constant for short records. These are worst-case statements over the union, not a scale-by-scale oracle guarantee. The active calibration vector is not uniformly consistently estimable over this union. Theorem L7 shows that even graph consistency fails uniformly if the common support bound is removed.

### S1.1. What is inherited and what changes

The general Hawkes integrated cumulant identities are classical [JHR15, A18]. Parts II and III retain the earlier all-DAG source calibration and deletion theory, the exact second-order fibres, the minimal third-order requirement, the count-DAG corollary, and the common-profile full-record mixture lower bound [V26, D26]. Appendix R retains the conservative sparse-signature inverse for arbitrary separated edge strengths [Q26]. Those statements and proofs are not claimed as new statistical mechanisms here.

Part I adds a quantitative invariant for the complete third-order tensor: every source-rate error occurs in deletion multiplied by at least two weak outgoing factors, and every recovered-column error occurs multiplied by a weak mixed cumulant. Consequently the input error need only be $O(\kappa^2)$, independent of graph depth, and the inverse errors are $O(e/\kappa)$ for $A$ and $O(e/\kappa^2)$ for $G$. This sharp improvement applies to comparable weak interactions; it does not improve the arbitrary-strength sparse-signature theorem merely by changing its constants. The positive-lag envelope, the graph/calibration scale separation, the globally controlled flux risk and their matching full-record lower bounds complete a statistical classification rather than another population identification assertion.

### S1.2. Relation to statistical and noisy-observation precedents

Bonnet et al. [B25] treat the same added-Poisson observation mechanism, including heterogeneous-noise cases. Their low-dimensional exponential-kernel spectral results are direct antecedents. UNHaP [U25] provides parametric marked-event unmixing. Clean first- and second-order inversion [BM16] permits recurrent stable networks and has a different observation model. Achab et al. [A18] estimate clean Hawkes structure using integrated second and third cumulants; uniqueness of the population moment equation is an assumption of their consistency theorem. None of these distinctions removes the need to prove uniform control of a noisy inverse near a disappearing edge.

Nonasymptotic Hawkes risk bounds and adaptation are already established. Reynaud-Bouret and Schbath [RS10] prove clean univariate kernel oracle and minimax results, with logarithmic losses in the adaptive upper bounds; Hansen et al. [HRR15] develop point-process concentration and Lasso oracle inequalities. Davis and Kresin [DK26] study clean compact-memory estimating equations under identification and rank conditions. Linkerhägner et al. [L26] give optimal logarithmic observation-time dependence on dimension for clean exponential Hawkes support recovery, at a fixed sufficiently small interaction scale and with the initial Markov state included in the experiment. Their upper constants depend on that scale. Our sharp exponents instead describe vanishing interactions in a fixed-dimensional contaminated experiment with arbitrary supported kernels and no observed initial state. We do not claim an optimal high-dimensional upper bound.

The cancellation principles behind singular rates are prior in mixture theory [HN16, HK18], and the particular latent-root mixture argument is inherited from Proposition P7.7. We reprove the needed full-record bound with its exact observation enrichment; the additional lower conclusions match a broader arbitrary-noise upper theorem and separate its targets. Similarly, slow excitation can be confounded with immigration in long-memory Hawkes models [HM26]. Our no-span result is an explicit delayed, spread-out, two-node coupling for directed support and contaminated active-rate calibration, not a general priority claim about memory-induced difficulty. The comparison to the 2026 works uses the indicated primary preprint versions; their strongest statements are confined to the models and information actually specified there.

### S1.3. Reading guide and notation

Sections S2–S7 contain the sharp statistical analysis. Parts II and III reproduce the complete population and common-profile proof chains needed here, retaining their original result and equation labels. In Part I, $G$ means (S2), and $b_0$ is always the unmasked background; local lower-bound proofs may use a graph estimator denoted $\widehat E$ instead. Equation prefixes W, PL, L and A distinguish the new proof chains. The cluster-span scalar $b$ is unrelated to $b_0$. All cumulants are ordinary counting-measure cumulants, including repeated-point terms; replacing them by factorial cumulants changes the formulas.



## S2. Weighted source deletion and finite-record inversion

### S2.1. Resolvent bounds

Fix an integer `d >= 2`, numbers `0 < a <= M < infinity`, `B >= 1`, and a delay bound `tau > 0`. Use the common small-scale bound (S4). In particular, $\kappa_0\le\min\{1,(2dB)^{-1}\}$.

For `0 < kappa <= kappa_0`, let `W_kappa` consist of labelled nonnegative acyclic integrated matrices `A` with

\[
A_{ij}\in\{0\}\cup[\kappa,B\kappa],\qquad
\mu_i\in[a,M],\qquad \eta_i\in[0,M].
\tag{W1}
\]

There is no supplied graph, topological ordering, source partition, noise direction, or lower bound on the noise rates. The Hawkes kernels are arbitrary nonnegative causal functions supported in `[0,tau]`, with integrals `A`. As before, `nu=(I-A)^{-1}mu`, `m=nu+eta`, and `C,K` are the ordinary integrated covariance and third cumulant tensor, including repeated-point terms. For iid Poisson count DAGs, the same `A,mu,eta` class is used and ordinary cumulants are taken per replicate.

Let `V=2M` and `R0=2B`. The path expansion and `d B kappa <= 1/2` imply

\[
a\le\nu_i\le V,\quad 0\le R_{ij}\le R_0\kappa\ (i\ne j),\quad R_{ii}=1.
\tag{W2}
\]

Indeed a path of length `l` has weight at most `(B kappa)^l`, and there are at most `d^(l-1)` such paths between fixed distinct vertices. Summing the finite geometric upper bound proves the off-diagonal estimate. The row-sum bound for `R` gives `nu <= 2M`.

Source deletion preserves every remaining `nu_i` and `eta_i`, and only deletes rows and columns of `A`. Consequently (W2) remains valid at every population elimination stage. Its new immigration rates remain at least `a`; an upper bound on them is not needed separately because they are at most their corresponding `nu_i <= V`.

### S2.2. A quantitative source-deletion lemma

Consider any current population residual on a nonempty vertex set `J`. Its mean, covariance and third tensor are denoted by `m,C,K`. Suppose an empirical residual `mhat,Chat,Khat` has maximum entrywise error at most `z`, with `mhat` included. There are constants `c0>0`, $L\lt\infty$, depending only on `(d,a,M,B)`, for which the following holds whenever

\[
z\le c_0\kappa^2.
\tag{W3}
\]

#### Source and active-parent selection

Choose the lexicographically first `s` satisfying

\[
|\widehat C_{ss}-\widehat m_s|\le a\kappa^2/2.
\tag{W4}
\]

For a true source the population difference is zero. For a nonsource, some remaining direct parent `h` satisfies `A_sh >= kappa`; the identity

\[
C_{ss}-m_s=\sum_{h\ne s}\nu_h R_{sh}^2
\]

therefore gives a difference at least `a kappa^2`. If `2z <= a kappa^2/4`, test (W4) accepts every source and no nonsource. There is always at least one source. In particular, selection under (W3) gives a valid topological elimination step.

Put `chat_i=Chat_is` for `i != s`, and retain the calibration indices

\[
\widehat I_s=\{i\ne s:\widehat c_i\ge a\kappa/2\}.
\tag{W5}
\]

For a source, `c_i=nu_s R_is`. Thus `c_i <= V R0 kappa`. If the source is active, any descendant minimal in reachability is a direct child and has `c_i >= a kappa`; it belongs to (W5) whenever `z <= a kappa/4`. If it is inactive, all `c_i=0`, and (W5) is empty. For every retained index, `c_i >= a kappa/4` on the same event. No lower bound is required for long-path reachability weights, and a nonretained coordinate is still used when reconstructing the entire column below.

#### Calibration and column recovery

For a retained index write

\[
q_i=K_{sii}-c_i,\qquad
\widehat q_i=\widehat K_{sii}-\widehat c_i.
\]

The source identity implies

\[
q_i\ge c_i^2/\nu_s\ge q_0\kappa^2,
\qquad q_0=a^2/(16V),
\qquad c_i^2/q_i\le\nu_s.
\tag{W6}
\]

Moreover a minimal descendant is retained and attains equality in the final ratio. Thus the maximum over the data-dependent retained set still equals `nu_s` at the population values. Since `|qhat_i-q_i| <= 2z`, sufficiently small `c0` gives `qhat_i >= q0 kappa^2/2`.

Set

\[
\widetilde\nu_s=\max_{i\in\widehat I_s}
                  \frac{\widehat c_i^2}{\widehat q_i},\qquad
\widehat\nu_s=\Pi_{[a,V]}\widetilde\nu_s,
\tag{W7}
\]

where `Pi` denotes Euclidean interval projection. The true rate is in the projection interval. As `c_i,chat_i=O(kappa)` under (W3),

\[
|\widehat c_i^2-c_i^2|\le C\kappa z,
\]

and hence

\[
\left|\frac{\widehat c_i^2}{\widehat q_i}
      -\frac{c_i^2}{q_i}\right|
\le \frac{|\widehat c_i^2-c_i^2|
             +V|\widehat q_i-q_i|}{|\widehat q_i|}
\le C z\kappa^{-2}.
\]

Maximum and interval projection are nonexpansive for this scalar error. Consequently

\[
|\widehat\nu_s-\nu_s|\le C z\kappa^{-2}.
\tag{W8}
\]

For every remaining `i`, including calibration indices omitted in (W5), set

\[
\widehat r_i=\Pi_{[0,R_0\kappa]}
                    (\widehat c_i/\widehat\nu_s).
\tag{W9}
\]

The true `r_i=R_is=c_i/nu_s` lies in the interval. Division is uniformly safe since both rates are at least `a`, so

\[
\|\widehat r-r\|_\infty
\le C(z+\kappa |\widehat\nu_s-\nu_s|)
\le C z\kappa^{-1}.
\tag{W10}
\]

For an inactive source simply delete its coordinate; no latent rate is fitted.

#### Weighted error propagation

Apply the exact source-deletion formulas to the empirical quantities:

\[
\widehat C'_{ij}=\widehat C_{ij}
                -\widehat\nu_s\widehat r_i\widehat r_j,
\]

\[
\widehat K'_{ijk}=\widehat K_{ijk}
 -\widehat r_i\widehat K_{sjk}
 -\widehat r_j\widehat K_{sik}
 -\widehat r_k\widehat K_{sij}
 +2\widehat\nu_s\widehat r_i\widehat r_j\widehat r_k.
\tag{W11}
\]

The restricted `mhat` is unchanged. The empirical residual need not itself be the signature of a legal branching model. Only its distance to the exact legal population residual is used.

The crucial estimate is

\[
\max_{j,k\ne s}|K_{sjk}|\le H_K\kappa
\tag{W12}
\]

for a constant `H_K=H_K(d,M,B)`. By the source identity,

\[
K_{sjk}=\nu_s\left(r_jr_k+
                  \sum_{\ell\ne s}r_\ell S_{j\ell}S_{k\ell}\right),
\qquad S=(I-A_{J\setminus\{s\}})^{-1}.
\]

Each `r_l <= R0 kappa`, while the fixed-size entries of `S` are uniformly bounded. This proves (W12), including the important repeated-child case `j=k`. There is no term of order one in this mixed tensor because the source index is different from the remaining indices; independent Poisson observation noise contributes no such term.

Using the explicit clipping in (W7),(W9), the covariance correction has error

\[
\begin{split}
|\widehat\nu_s\widehat r_i\widehat r_j-\nu_s r_i r_j|
&\le R_0^2\kappa^2|\widehat\nu_s-\nu_s|
   +2V R_0\kappa\|\widehat r-r\|_\infty\\
&\le C z.
\end{split}
\tag{W13}
\]

For a mixed term, split the difference using the true mixed tensor:

\[
|\widehat r_i\widehat K_{sjk}-r_iK_{sjk}|
\le H_K\kappa\|\widehat r-r\|_\infty+R_0\kappa z
\le C z.
\tag{W14}
\]

The cubic correction satisfies

\[
|\widehat\nu_s\widehat r_i\widehat r_j\widehat r_k-
      \nu_s r_i r_j r_k|
\le R_0^3\kappa^3|\widehat\nu_s-\nu_s|
  +3V R_0^2\kappa^2\|\widehat r-r\|_\infty
\le C\kappa z\le C z.
\tag{W15}
\]

Equations (W11)--(W15) prove that the new residual error is at most `L z`, with **L independent of kappa**. Inactive-source deletion only restricts tensors and does not increase the error. This proves the quantitative source-deletion lemma.

### S2.3. Uniform reconstruction theorem

**Theorem W (weighted global elimination on the full weak-DAG class).** For fixed `(d,a,M,B)`, there are constants `c,C>0`, independent of `kappa` and of the unknown topology, such that the following holds. If

\[
e=\max\{\|\widehat m-m\|_{\max},
        \|\widehat C-C\|_{\max},
        \|\widehat K-K\|_{\max}\}\le c\kappa^2,
\tag{W16}
\]

the algorithm (W4)--(W11), followed by unit-triangular inversion, recovers a valid topological elimination order and the exact active-parent set. It yields

\[
\|\widehat A-A\|_{\max}\le C e/\kappa,
\tag{W17}
\]

and maximum error at most `C e/kappa^2` in all active coordinates `nu_j,mu_j,eta_j` and in every sink sum `mu_j+eta_j`. Thresholding the reconstructed off-diagonal coefficients at `kappa/2` recovers the exact labelled edge set. The constant in (W16) can be chosen to guarantee this last assertion simultaneously.

*Proof.* If `L` is the preceding lemma's residual-error multiplier, stage `t` has error at most `L^t e`. There are at most `d` stages. Choose `c <= c0/max(1,L^d)`. The lemma then applies at every stage and always chooses a true source. All fitted source rates have error at most `C L^d e/kappa^2`; all recovered off-diagonal columns of `R` have error at most `C L^d e/kappa`. Previously eliminated rows in the new column are exactly zero. An inactive source has no remaining descendants, so its column is exactly a unit vector; no true active vertex can be removed as a sink because its true children cannot be deleted before it.

In the fitted topological order `Rhat=I+Lhat` is unit lower triangular, with every off-diagonal entry between zero and `R0 kappa`. Define

\[
\widetilde A=I-(I+\widehat L)^{-1}
            =\widehat L-\widehat L^2+\cdots+(-1)^d\widehat L^{d-1}.
\]

This finite polynomial has uniformly bounded derivative on the fixed bounded box under consideration; its error is therefore `C e/kappa`. Project each possible off-diagonal entry onto `[0,B kappa]`; this cannot increase its distance to the true entry. Shrink the constant `c` until this entrywise error is at most `kappa/4`. Thus a true zero is below `kappa/2`, and a true nonzero is above `kappa/2`. Set entries below that threshold to zero. Exact support is recovered, and the same error order continues to hold.

Set all padded inactive latent/noise-rate coordinates to zero. For active `j`, compute

\[
\widehat\mu_j=\widehat\nu_j-
                \sum_{h\in\widehat{\mathcal A}}\widehat A_{jh}\widehat\nu_h,
\qquad \widehat\eta_j=\widehat m_j-\widehat\nu_j.
\]

For a fitted sink compute

\[
\widehat b_{0,j}=\widehat m_j-
                 \sum_{h\in\widehat{\mathcal A}}\widehat A_{jh}\widehat\nu_h.
\]

Here `Acal` is the active-parent set, already known exactly on (W16). Since `A=O(kappa)`, rates are bounded, and only fixed-dimensional sums occur, these errors are bounded by `C e/kappa^2`. Final projection onto their true deterministic bounds preserves the errors: `[a,M]` for active immigration, `[0,M]` for active contamination, `[a,V]` for active latent rate, and `[a,2M]` for a sink sum. No unavailable latent sink rate is used in any formula, because a sink has no outgoing column. This proves the theorem. $\square$

#### Algorithm away from the deterministic good event

To make the estimator defined everywhere, terminate with a bounded default if there is no eligible source or if a retained denominator is below `q0 kappa^2/2`. Clip rates and columns as specified. On the good event, these failure branches never occur. Ensure the final graph matrix lies entrywise in `[0,B kappa]` and all output rate coordinates lie in their deterministic bounds, even if the inferred active set is wrong. A bounded default may be the empty graph with every active-coordinate placeholder zero. This default need not be a correct model fit; it is only a total definition of an estimator on bad data.

### S2.4. Finite-record risk theorem

Define `G` to be the fixed-dimensional vector of active `nu,mu,eta` (zero padded at sinks) and the sink coordinates of `b_0=mu+eta` (zero padded at active vertices). The mask is part of this target. The class deliberately has no active outgoing scale smaller than `kappa`; uniform estimation of the separate source/noise split without such separation is impossible.

**Theorem R (different weak-signal losses for edges and rates).** Under (W1) and bounded kernel support, there is an estimator based only on the complete observed event record on `[0,T]` for which

\[
\sup_{\theta\in\mathcal W_\kappa}
 E_\theta\|\widehat A-A\|_{\max}^2
 \le C\min\{\kappa^2,(T\kappa^2)^{-1}\},
\tag{W18}
\]

\[
\sup_{\theta\in\mathcal W_\kappa}
 E_\theta\|\widehat G-G\|_{\infty}^2
 \le C\min\{1,(T\kappa^4)^{-1}\},
\tag{W19}
\]

and

\[
\sup_{\theta\in\mathcal W_\kappa}
 P_\theta\{\widehat{\operatorname{supp}}(A)\ne\operatorname{supp}(A)\}
 \le C\min\{1,(T\kappa^4)^{-1}\}.
\tag{W20}
\]

Constants depend only on the fixed class constants. The same statements hold for `n` independent noisy Poisson count-DAG replicates with `n` in place of `T`.

*Proof.* A cluster has at most `d-1` generations and span at most `(d-1)tau`. The central/outer independent-window construction of Theorem E1 gives unbiased estimates of every component of `(m,C,K)`. The sixth-moment argument is uniform in `kappa` because all reproduction means, immigrant rates and contamination rates are bounded uniformly in (W1). If sufficiently many blocks fit inside the record, their number is at least `cT`, and

\[
E e^2\le C/T.
\tag{W21}
\]

No independence between different entries of the same estimated signature is required: the squared maximum is bounded by the sum of the entrywise squared errors. Only the number of entries, which depends on fixed `d`, enters the constant.

Let `Egood={e <= c kappa^2}`. On this event, (W17) bounds squared edge loss by `C e^2/kappa^2`, while rate loss is bounded by `C e^2/kappa^4`. Off this event, the clipped edge loss is at most `B^2 kappa^2`, not a constant independent of kappa. Thus, by (W21) and Markov's inequality,

\[
E\|\widehat A-A\|_{\max}^2
\le C E e^2/\kappa^2
    +C\kappa^2 P(e>c\kappa^2)
\le C/(T\kappa^2).
\]

The edge loss is always at most `B^2 kappa^2`, giving (W18). Rate loss is uniformly bounded, so the same calculation gives (W19). Exact support on `Egood` gives (W20). For short records define the bounded default; enlarging the constants gives the same displays. Independent count replicates replace the window groups and have the identical bounded-sixth-moment argument. $\square$


The full-tensor support bound (W20) is sufficient for inversion, but it is not the sharp support rate. Theorem G below exploits event-time orientation to reach the faster information scale $T\kappa^2$. The sparse repeated-index inverse in Appendix R applies to a larger amplitude class and retains its separate conservative bound.



## S3. Observable moments with uniform constants

### S3.1. Exact windows, including repeated-point terms

Assume every kernel is supported in `[0,tau]`, and the latent graph is acyclic on `d` vertices. Every cluster has at most `d-1` generations and total temporal span at most

\[
b=(d-1)\tau.
\]

Fix `L >= max(1,b)`, and define the central and outer intervals

\[
W_c=[L,2L),\qquad W_o=[0,3L),\qquad
X_i=Y_i(W_c),\quad Z_i=Y_i(W_o).
\tag{F5}
\]

Then exactly

\[
E X_i=Lm_i,\qquad
\operatorname{Cov}(X_i,Z_j)=LC_{ij},\qquad
\operatorname{cum}(X_i,Z_j,Z_k)=LK_{ijk}.
\tag{F6}
\]

Here indices may coincide. No boundary correction or asymptotic approximation is being suppressed.

To prove (F6), use the Poisson immigrant-cluster expression for a joint cumulant of counts: each contributing ordered tuple of points comes from one immigrant cluster. In the covariance case take a tuple `(u_i,u_j)`, and in the third-order case take `(u_i,u_j,u_k)`; repetitions of a single point are permitted and required for ordinary cumulants. Integrate the immigrant translation over the real line. If the first point is translated into the central interval, every other point lies within distance `b` of it and hence inside the outer interval. The permitted translation interval for the first point has length exactly `L`. Thus each ordered cluster tuple contributes `L`, yielding `L` times the total reduced ordinary cumulant mass. The independent noise is a singleton-cluster process; when all indices agree it contributes `L eta_i`, also captured by the count products. This proves (F6), including all coincidence masses.

The larger outer windows are essential: ordinary same-window cumulants on a finite interval would omit tuples straddling its boundary. The present central-anchor construction removes that bias exactly.

### S3.2. Observable unbiased scores without known centering

Let `(X_r,Z_r)`, `r=1,2,3`, be three independent copies of the pair in (F5). Define

\[
S_i^{(1)}=X_{1i}/L,
\]

\[
S_{ij}^{(2)}=
\frac{(X_{1i}-X_{2i})(Z_{1j}-Z_{2j})}{2L},
\]

\[
S_{ijk}^{(3)}=
\frac{(X_{1i}-X_{2i})(Z_{1j}-Z_{2j})
      (Z_{1k}+Z_{2k}-2Z_{3k})}{2L}.
\tag{F7}
\]

Their expectations are respectively `m_i,C_ij,K_ijk`. The second assertion follows by expanding the two independent copies. For the third, replace each of the three scalar coordinates by its centered version; all displayed differences are unchanged. Expanding the product leaves only the triple product from copy 1 and the triple product from copy 2. Both have expectation `cum(X_i,Z_j,Z_k)=L K_ijk`, so division by `2L` gives the claim. This argument is valid for repeated indices as well as distinct indices. Neither the true mean nor latent labels enter the scores.

To obtain the copies from a single stationary record, use outer windows

\[
W_r=[5Lr,5Lr+3L),\qquad r=0,1,\ldots,
\]

with their translated central subwindows. The gaps have length `2L>b`. No immigrant cluster can hit two such windows, so the restrictions are independent: they are functions of disjoint regions of the marked Poisson immigrant-cluster space. Their translated distributions are the same by stationarity. Group successive windows in triples. With

\[
n=\left\lfloor\frac{T}{15L}\right\rfloor,
\tag{F8}
\]

the first `3n` windows fit in `[0,T]`, since the last right endpoint is `15Ln-2L`. The `n` score vectors are iid. Average (F7) to obtain `mhat,Chat,Khat`. If a symmetric tensor is desired, average the estimated entries over index permutations; the target is symmetric, and this averaging does not increase maximum-norm error.

### S3.3. Uniform variance bound and independence from kernel peaks

Consider the weak-DAG class `W_kappa`, with $0\lt\kappa\le\kappa_0$, immigrant rates at most `M`, noise rates at most `M`, and every nonzero integrated edge at most `B kappa`. Put

\[
q_0=dB\kappa_0\le 1/2.
\]

Let `U` be the total size, including the root, of a scalar Poisson(`q0`) Galton--Watson family stopped after generation `d-1`. An actual immigrant cluster's total size is stochastically dominated by `U`: each event's total offspring count has Poisson mean at most `dB kappa <= q0`, and the actual DAG has no more than `d-1` generations. The distribution of `U` has finite moments of every order. For example, if `g_r(t)` is the moment generating function for depth `r`,

\[
g_0(t)=e^t,\qquad
g_r(t)=\exp\{t+q_0(g_{r-1}(t)-1)\},
\tag{F9}
\]

so its first six moments are explicitly computable finite derivatives.

All latent roots that can contribute to an outer window lie in an origin interval of length `3L+b`. Summed over types their intensity is at most `(3L+b)dM`. Observation-noise points in the window have intensity at most `3LdM`; they are singleton marks and are dominated by `U>=1`. Hence the total observed outer-window count is dominated by a compound Poisson sum with rate

\[
\Lambda=(6L+b)dM\le7LdM
\tag{F10}
\]

and marks distributed as `U`. This is a count domination; it does not constrain the temporal density or height of a kernel.

For a triple of independent windows, let `N` dominate the sum of their three outer-window counts. It suffices to take `N` compound Poisson with rate `3 Lambda` and marks `U`. In (F7) every central count is bounded by its outer total. Consequently

\[
|S_i^{(1)}|\le N/L,\qquad
|S_{ij}^{(2)}|\le N^2/(2L),\qquad
|S_{ijk}^{(3)}|\le N^3/L.
\tag{F11}
\]

Thus all three scores have uniformly bounded second moments, controlled only by `E N^2,E N^4,E N^6` and `L`. The constants depend on `(d,M,B,kappa_0,tau)` but **not on kappa, the unknown labelled graph, any kernel peak height, or the individual delay shape**. Lower rate bound `a` is needed for inversion, not for this count-moment bound.

Let `p=d+d^2+d^3`, and let `V_6` bound the second moments of all scores in (F7). Independence across triples gives variance at most `V_6/n` for each averaged component. If

\[
e=\max\{\|\widehat m-m\|_{\max},
        \|\widehat C-C\|_{\max},
        \|\widehat K-K\|_{\max}\},
\]

then, without any independence assumption between coordinates,

\[
E e^2\le \frac{pV_6}{n}
         \le\frac{30LpV_6}{T}
\quad\text{for }T\ge30L.
\tag{F12}
\]

The inequality uses `max x_r^2 <= sum x_r^2`. A fixed split of independent triples into pilot and main samples preserves the same `C/T` bounds and supplies their required independence for scale adaptation. For shorter records, the bounded defaults in the parameter estimators handle risk statements; there is no claim of a nonexistent full triple.

The retained Section 7 states an even broader fixed-dimensional variance bound under a latent-rate lower bound and a covariance operator-norm upper bound. There the bounding offspring mean can be taken as `d sqrt(M/a)`, which need not be subcritical: truncation after `d-1` generations still gives finite uniform sixth moments. Its proof therefore also does not assume a kernel peak-height bound. The new class makes the constants especially transparent through `q0 <= 1/2`.



## S4. Positive-lag graph recovery and regular flux

### S4.1. Covariance orientation and the one-sided envelope

Fix $d\ge2$, $0\lt a\le M$, $B\ge1$ and $\tau>0$. Every nonzero A_ij belongs to [kappa,B kappa], immigrant rates lie in [a,M], and independent Poisson contamination rates lie in [0,M]. All nonnegative causal $L^1$ kernels have support in [0,tau]. The unknown labelled graph is acyclic. Put V=2M, R0=2B, b=(d-1)tau and L=max(1,b). Reduce kappa_0, if necessary, so that

\[
 \kappa_0\le \min\{1/4,(2dB)^{-1},a/(8H)\},
 \qquad H=6dVB^2 .
\tag{PL1}
\]

The resolvent kernel is the finite matrix convolution
\(\Psi=I\delta_0+h+\cdots+h^{*(d-1)}\).
For i not equal to j, let Gamma_ij be the covariance measure in the convention that the type-i event is at time t after the type-j event at time zero. Then

\[
 \Gamma_{ij}=\sum_\ell \nu_\ell\,\Psi_{i\ell}*\widetilde\Psi_{j\ell},
 \qquad D_{ij}=\Gamma_{ij}((0,b]).
\tag{PL2}
\]

The independent observation noise has no off-diagonal covariance. All off-diagonal resolvent entries are $L^1$ densities, so no cross-coordinate mass at zero is lost. Define the causal flux
\(J=A\operatorname{diag}(\nu)\); J_ij is the stationary intensity of direct type-j to type-i offspring, and \(b_0=\mu+\eta=m-J\mathbf1\).

**Lemma PL (a uniform one-sided second-order approximation).** For every i not equal to j,

\[
 0\le D_{ij}-J_{ij}\le H\kappa^2.
\tag{PL3}
\]

*Proof.* The term ell=j in (PL2) is \(\nu_j\Psi_{ij}\), since acyclicity gives \(\Psi_{jj}=\delta_0\). Its positive-lag mass is \(\nu_jR_{ij}\). The term ell=i is anti-causal and contributes zero. Every other term is a convolution of two off-diagonal nonnegative densities and has total mass \(\nu_\ell R_{i\ell}R_{j\ell}\). Since all terms are nonnegative,

\[
0\le D_{ij}-\nu_j A_{ij}
\le \nu_j(R_{ij}-A_{ij})
 +\sum_{\ell\ne i,j}\nu_\ell R_{i\ell}R_{j\ell}.
\]

The finite path count gives \(R_{ij}\le2B\kappa\) and
\(R_{ij}-A_{ij}\le2dB^2\kappa^2\).
Using \(\nu_\ell\le V\), the last display is at most
\([2dVB^2+4(d-2)VB^2]\kappa^2\le H\kappa^2\).
All delays in a finite resolvent path are at most b, so (0,b] contains the whole causal term. This proves the lemma.

Consequently an edge implies D_ij>=a kappa, while an absent edge implies D_ij<=a kappa/8 under (PL1). Positivity supplies this margin without a faithfulness condition, a known topological order, or known kernel shapes.

### S4.2. Observable unbiased positive-lag scores

For two independent copies X,X' of the observed process restricted to [0,3L], with their times aligned to that interval, define

\[
 Q_{ij}(X,Z)=\int_{[L,2L]}X_j(ds)\,Z_i((s,s+b]),
 \qquad
 S_{ij}=\frac{Q_{ij}(X,X)-Q_{ij}(X,X')}{L}.
\tag{PL4}
\]

Only distinct types i,j are used. Ordinary second moment measures and stationarity give

\[
 \mathbb E Q_{ij}(X,X)=L b\,m_i m_j+L D_{ij},
 \qquad
 \mathbb E Q_{ij}(X,X')=L b\,m_i m_j.
\tag{PL5}
\]

Thus E S_ij=D_ij. The score uses neither event-origin labels nor a known mean. The open left endpoint in (s,s+b] implements a strictly positive lag.

A single stationary record supplies independent such scores. Use length-3L windows starting at times 5Lr, r=0,1,..., and pair successive windows. Their gaps have length 2L>b, while every immigrant cluster has span at most b. The restrictions are independent because no immigrant cluster can hit two windows; their driving Poisson cluster regions are disjoint. For \(n=\lfloor T/(10L)\rfloor\), the first 2n windows fit inside [0,T], and their paired score vectors are iid.

There is a finite known-class bound \(\mathbb E S_{ij}^2\le V_S\), independent of kappa and of the kernel shapes. One explicit construction is as follows. Let q0=dB kappa_0<=1/2, and let Z be the total size of a Poisson(q0) Galton-Watson family truncated at depth d-1. A length-3L observed count, summed over all types, is dominated by a compound Poisson sum with root rate \(7LdM\) and marks Z. This includes all latent roots from [-b,3L] and all observation-noise roots in [0,3L]. Since Z has every finite moment, the sum has a finite fourth moment. If N is a compound Poisson sum with rate \(14LdM\) and marks Z, then \(V_S=\mathbb E N^4/L^2\) bounds the second moment in (PL4). Its moments can be evaluated by finite Poisson compound-moment recursions. No bounded peak-height assumption on a kernel is used.

The score average therefore satisfies

\[
 \mathbb E\|\widehat D-D\|_{\max}^2\le C/T
\tag{PL6}
\]

for records of length at least 20L, with a bounded default for shorter records.

### S4.3. Sharp graph-recovery information scale

**Theorem G (graph upper bound).** On W_kappa satisfying (PL1), a computable estimator using only positive-lag event pairs satisfies

\[
 \sup_{\theta\in W_\kappa}
 \Pr_\theta\{\widehat E\ne E(A)\}
 \le C_d\exp(-c_d T\kappa^2).
\tag{PL7}
\]

Constants may depend on d,a,M,B,tau, but not on T,kappa, the graph or the kernel shapes.

*Proof.* Use the iid scores in (PL4). Divide them into groups of size
\(s=\lceil128 V_S/(a^2\kappa^2)\rceil\), ignore a final incomplete group, and take coordinatewise medians of the group means. For any coordinate, Chebyshev's inequality shows that one group mean deviates by more than a kappa/4 with probability at most 1/8. Independence across groups and a Bernoulli Hoeffding bound give a median error probability at most exp(-c G), where G is the number of full groups. Threshold its median at a kappa/2.

By (PL3), every nonedge is below a kappa/8 and every edge is at least a kappa. Hence simultaneous errors at most a kappa/4 give precisely E(A). A union bound over d(d-1) coordinates and \(G\ge c'T\kappa^2\) for sufficiently long records prove (PL7). When there are fewer than one or two full groups, use an arbitrary graph and increase C_d so that its displayed bound is at least one. All constants are independent of kappa. The output is the true DAG on the success event; no acyclic projection is needed for the bound.

Theorem L3 below supplies a full-event-record different-support experiment with
\[
\inf_{\widehat E}\sup_{\theta\in W_\kappa}
 \Pr_\theta(\widehat E\ne E(A))
 \ge \tfrac14\exp(-2T\kappa^2/3)
\]
for the normalized class a=1,M=4,B=2,tau=1. It is a testing lower bound on the whole event record, not on covariance summaries. Thus graph recovery uses the \(T\kappa^2\) information scale. This result is distinct from the calibration scale \(T\kappa^4\).

### S4.4. Weighted reconstruction of causal flux

Let \(W=(R-I)\operatorname{diag}(\nu)\). Every inactive column is zero. At the true source-removal step for an active s, the off-diagonal residual covariance column is exactly \(c_i=\nu_sR_{is}=W_{is}\). All earlier removed rows in that column are zero. Store the empirical residual c directly, before dividing by the fitted rate.

On the weighted-elimination good event \(e\le c\kappa^2\), this yields
\[
 \|\widehat W-W\|_{\max}\le Ce.
\tag{PL8}
\]
Theorem W's reconstruction has
\(\|\widehat R-R\|_{\max}\le Ce/\kappa\), while
\(\|W\|_{\max}\le C\kappa\).
Unit-triangular inversion is a fixed finite polynomial with uniformly bounded derivative on the reconstruction box. Since
\[
 J=R^{-1}W,
\]
the raw flux estimate
\(\widetilde J=\widehat R^{-1}\widehat W\) satisfies
\[
 \|\widetilde J-J\|_{\max}\le Ce
\tag{PL9}
\]
on the same good event. If source selection or a denominator check fails, use zero as the raw flux estimate.

The good-event inequality by itself is not a uniform root-T theorem: a bad source decision could otherwise cost order kappa rather than order kappa squared. A separate observable projection resolves that issue.

For each off-diagonal coordinate project \(\widetilde J_{ij}\) onto
\[
 I_{ij}(\widehat D)
 =
 [\,\max(0,\widehat D_{ij}-H\kappa^2),
        \max(0,\widehat D_{ij})\,],
\tag{PL10}
\]
and finally onto [0,VB kappa]. Set the diagonal to zero. Write the result as \(\widehat J\).

The true J_ij belongs to I_ij(D) by (PL3); both endpoints of I are 1-Lipschitz functions of D. Thus on the good event
\[
 |\widehat J_{ij}-J_{ij}|
 \le |\widetilde J_{ij}-J_{ij}|+|\widehat D_{ij}-D_{ij}|.
\tag{PL11}
\]
On the bad event, without any control on the raw inverse, interval membership gives
\[
 |\widehat J_{ij}-J_{ij}|
 \le H\kappa^2+|\widehat D_{ij}-D_{ij}|.
\tag{PL12}
\]
The final deterministic clipping cannot increase either error.

**Theorem F (uniform regular flux risk).** Using the same fixed-length windows for the second- and third-order statistics, without requiring the two sets of statistics to be independent, the preceding estimator satisfies
\[
 \sup_{\theta\in W_\kappa}
  \mathbb E_\theta\|\widehat J-J\|_{\max}^2
 \le C\min\{\kappa^2,T^{-1}\}.
\tag{PL13}
\]
Moreover \(\widehat b_0=\widehat m-\widehat J\mathbf1\), projected coordinatewise onto [a,2M], estimates \(b_0=\mu+\eta\) at mean-square rate at most \(C\min\{1,T^{-1}\}\).

*Proof.* The unbiased signature estimates have \(\mathbb E e^2\le C/T\); (PL6) gives the analogous D bound. Markov's inequality gives
\(\Pr(e>c\kappa^2)\le C/(T\kappa^4)\).
Square (PL11)-(PL12), take expectations and use (PL9):
\[
 \mathbb E\|\widehat J-J\|_{\max}^2
 \le C\mathbb E e^2+C\mathbb E\|\widehat D-D\|_{\max}^2
       +CH^2\kappa^4\Pr(e>c\kappa^2)
 \le C/T.
\]
The final box constraint gives the independent upper bound C kappa squared. The identity $b_0=m-J\mathbf1$ and the mean estimator yield the last claim. Short-record cases are absorbed by bounded defaults and enlarged constants. This proof uses a second-order causal envelope to control catastrophic inverse errors; it does not infer an unconditional risk from a conditional Lipschitz bound.

A matching full-record lower bound for J is obtained by varying one weak edge amplitude with its active source rate fixed; it is a different perturbation from the first-order-cancellation calibration submodel. The complete construction and its matching risk are proved in Theorem L5F.



## S5. Full-record minimax lower bounds

### S5.1. A precise normalized class

For a labelled finite DAG, an edge from parent `j` to child `i` has nonnegative causal kernel `h_ij`, integral `A_ij`, and support in `[0,1]`. Latent immigration rates satisfy `mu_i in [1,4]`. Independent Poisson observation contamination has arbitrary coordinatewise rates `eta_i in [0,4]`. Write `nu=(I-A)^(-1)mu`, observed rate `m=nu+eta`, integrated covariance `C=(I-A)^(-1)diag(nu)(I-A)^(-T)+diag(eta)`, and direct causal flux `J=A diag(nu)`.

The normalized weak class used below has

\[
0<\kappa\le\kappa_0(d)\le\tfrac14,\qquad A_{ij}\in\{0\}\cup[\kappa,2\kappa],\qquad
\mu_i\in[1,4],\quad\eta_i\in[0,4].
\]

This is exactly the normalized class of Theorem S; the small upper endpoint is fixed by (S4). Some submodel calculations also hold for the larger range up to $1/4$, which does not enlarge the upper theorem's scope. Every lower-bound subfamily below also satisfies the extra condition `||C||op<=6`, although that is not needed as an additional definition of the main class.

The observation is the complete vector of event times and types restricted to `[0,T]`. No latent origin or genealogy is observed. All lower bounds apply to arbitrary measurable estimators of this complete record. Extra isolated coordinates with `mu_i=2, eta_i=1` can be added independently without changing any two-coordinate calculation or the covariance operator bound.

The upper endpoint must leave a genuinely unknown amplitude interval for the calibration lower bound. The explicit calibration subfamily uses amplitudes in `[kappa,3kappa/2]`. For every fixed upper ratio `B>1`, a smaller nondegenerate parameter interval gives the same exponents with constants depending on `B`. The claim does **not** extend to `B=1`: then the magnitude of an existing edge is known exactly, and the calibration experiment changes.

### S5.2. Testing inequalities

For laws `P,Q`, write `TV(P,Q)` for total variation and `rho(P,Q)=int sqrt(dP dQ)` for their Hellinger affinity. Jensen's inequality under `P` gives

\[
\rho(P,Q)\ge e^{-\mathrm{KL}(P,Q)/2}.
\]

The Cauchy--Schwarz inequality gives `TV <= sqrt(1-rho^2)`. Consequently,

\[
1-\operatorname{TV}(P,Q)\ge\tfrac12e^{-\mathrm{KL}(P,Q)}. \tag{L1}
\]

Every test has a sum of errors at least `1-TV`. If two real target values are separated by `Delta`, assigning an estimate to the nearer target gives

\[
\max\{E_P(\widehat\theta-\theta_P)^2,E_Q(\widehat\theta-\theta_Q)^2\}
\ge\frac{\Delta^2}{8}(1-\operatorname{TV}(P,Q))
\ge\frac{\Delta^2}{16}e^{-\mathrm{KL}(P,Q)}. \tag{L2}
\]

These inequalities also apply to one selected coordinate of a vector estimator.

### S5.3. Sharp-scale graph-support lower bound

**Theorem L3 (an edge requires the `T kappa^2` scale).** In the normalized weak class, for any `d>=2` and `T>0`,

\[
\inf_{\widehat E}\sup_\theta
P_\theta\{\widehat E\ne E_\theta\}
\ge\frac14\exp\{-\tfrac23T\kappa^2\}. \tag{L3}
\]

The subfamily has strictly positive observation noise and the same observed mean in both models. The candidate normalized shape `g=1_[0,1]` may be supplied in both hypotheses: the models have `h_21=beta g` with `beta` equal to zero or `kappa`. This identical side information does not reveal which edge is present. Thus the bound does not arise from unknown kernel smoothness or the ability to observe a mean change.

*Proof.* Let model 0 have no edge, immigration `(mu_1,mu_2)=(2,2)` and contamination `(eta_1,eta_2)=(1,1)`. Model 1 has

\[
h_{21}(u)=\kappa\mathbf1_{[0,1]}(u),\quad
(\mu_1,\mu_2)=(2,2-2\kappa),\quad(\eta_1,\eta_2)=(1,1).
\]

In both models `nu=(2,2)` and `m=(3,3)`. Model 1 has

\[
C_1=\begin{pmatrix}3&2\kappa\\2\kappa&3+2\kappa^2\end{pmatrix},
\quad \|C_1\|_{\rm op}\le3+2\kappa+2\kappa^2<4,
\]

and model 0 has `C_0=3I`. Their immigration rates are at least `3/2`.

Consider a more informative experiment reporting the true parent process `H_1` on `[-1,T]`, the parent contamination `P_1` on `[0,T]`, and the full observed child process `Y_2` on `[0,T]`. The first two reported processes have the same law under both models. Their superposition on `[0,T]` recovers the original observed parent, by a map independent of the model.

Conditional on the reported parent points, the child is an inhomogeneous Poisson process. Its intensity is `ell_0(t)=3` under model 0 and

\[
\ell_1(t)=3-2\kappa+\kappa H_1((t-1,t])
\]

under model 1. These are strictly positive intensities. For any deterministic positive intensities, the Poisson likelihood and Campbell identity give the relative entropy integral `int[ell_1 log(ell_1/ell_0)-ell_1+ell_0]`. Since

\[
x\log(x/y)-x+y\le (x-y)^2/y\quad(x,y>0),
\]

the conditional entropy is at most `(kappa^2/3) int_0^T (H_1((t-1,t])-2)^2 dt`. The interval count is Poisson with mean and variance two. Conditional entropy averaging and data processing therefore give

\[
\operatorname{KL}(P_1^T,P_0^T)\le\tfrac23T\kappa^2. \tag{L4}
\]

There is no additive boundary cost: the extra prehistory is parameter independent and has zero relative entropy, while only child observations on the length-`T` interval are compared. A graph estimator induces a test by asking whether it reports the edge `1->2`; a wrong test decision implies a wrong graph. Equation (L1) proves (L3). Independent isolated nodes extend the construction to every `d`. $\square$

#### S5.3.1. A dimension-explicit exact-recovery obstruction

Take `p=floor(d/2)` disjoint two-node blocks and allow each block independently to have model 0 or model 1 above. The covariance matrix is block diagonal, so the same bound `||C||op<4` holds. Put the uniform product prior on the `p` binary edge choices.

For one block the optimal equal-prior test error is `(1-TV)/2`, hence at least

\[
e_T=\tfrac14e^{-(2/3)T\kappa^2}.
\]

The data and posterior factor across blocks. Integrating the maximum joint posterior mass shows that the largest possible probability of recovering the full binary edge vector is the product of the best single-block success probabilities. An unrestricted graph estimator cannot improve this Bayes success probability. Thus

\[
\inf_{\widehat E}\sup_\theta P_\theta\{\widehat E\ne E_\theta\}
\ge1-(1-e_T)^p\ge1-\exp\{-p e_T\}. \tag{L5}
\]

In particular, `T kappa^2` must be at least a constant multiple of `log d` for uniformly small exact-graph error over these normalized growing-dimensional classes. This is a lower bound, not by itself a dimension-uniform upper theorem for general DAGs.

### S5.4. Calibration and edge-amplitude information

The next comparison is an explicit non-common-profile reparametrization of the **same observed experiment** as Proposition P7.7 retained in Part III. The mixture cancellation and block enrichment proof are inherited, not a new mechanism. Its role here is to supply a complete-record matching lower bound for newly proved arbitrary-noise, unknown-DAG upper bounds and to distinguish graph recovery from quantitative calibration.

For `lambda in [1,2]`, set

\[
\begin{split}
\mu_1=\nu_1=4-\lambda,&\qquad \eta_1=\lambda,\\
A_{21}=\frac{3\kappa}{4-\lambda},&\qquad h_{21}=A_{21}\mathbf1_{[0,1]},\\
\mu_2=3-3\kappa,&\qquad \eta_2=1,\qquad \nu_2=3.
\end{split} \tag{L6}
\]

All remaining edges vanish. Here the contamination vector `(lambda,1)` does not have the previous unknown common-amplitude form. The sink contamination is fixed and may even be disclosed to the estimator. Both observed rates equal four, and

\[
C=\begin{pmatrix}4&3\kappa\\3\kappa&4+9\kappa^2/(4-\lambda)\end{pmatrix},
\quad \|C\|_{\rm op}\le161/32<6. \tag{L7}
\]

The amplitudes lie in `[kappa,3kappa/2]` and all immigration rates are above one. The parent observation is a homogeneous Poisson process of rate four. Conditional on each observed parent point, its true-origin indicator is Bernoulli with probability `rho=(4-lambda)/4`. A true parent produces Poisson offspring of mean `3kappa/(4-lambda)`. The total independent child background is `mu_2+eta_2=4-3kappa`. These three features determine the observed experiment and coincide exactly with the previous common-profile lower-bound experiment.

**Proposition L4 (inherited full-record entropy bound in a non-common-profile family).** An absolute finite `K` satisfies

\[
\operatorname{KL}(P_{\lambda,\kappa}^{T},P_{\lambda',\kappa}^{T})
\le K(T+2)(\lambda-\lambda')^2\kappa^4. \tag{L8}
\]

One possible explicit constant is

\[
K=\frac{81}{169}E_{N\sim\operatorname{Pois}(4)}[N^3e^{(9/104)N}].
\]

*Verification of the inherited bound.* For `epsilon>0`, `t>=0`, and `rho in [1/2,3/4]`, put

\[
Q_{\rho,t,\epsilon}=(1-\rho)\operatorname{Pois}(\epsilon)+\rho\operatorname{Pois}(\epsilon+t/\rho).
\]

Relative to `P0=Pois(epsilon)`, write `L_b(k)=exp(-b)(1+b/epsilon)^k` and `f_rho=1-rho+rho L_(t/rho)`. We have `f_rho>=1/4`. The identity `E0[L_b L_c]=exp(bc/epsilon)` gives, with `b=t/rho` and `x=b^2/epsilon`,

\[
\partial_\rho f_\rho=L_b-1-b\partial_bL_b,\qquad
E_0[(\partial_\rho f_\rho)^2]=e^x(1-x+x^2)-1\le x^2e^x.
\]

The fundamental theorem of calculus in `L2(P0)`, followed by Cauchy--Schwarz and `KL<=chi^2`, proves

\[
\operatorname{KL}(Q_{\rho,t,\epsilon},Q_{\rho',t,\epsilon})
\le64(\rho-\rho')^2t^4\epsilon^{-2}e^{4t^2/\epsilon}. \tag{L9}
\]

Derivatives in this argument are a polynomial times a fixed exponential in a Poisson variable and are uniformly square-integrable on the compact `rho` interval.

Partition all parent roots into `I_k=[k,k+1)`. Their offspring lie in `J_k=[k,k+2)`. Give every block independent child background of rate `r=(4-3kappa)/2` on `J_k`; exactly two blocks cover almost every time, so superposition gives the required homogeneous background. Report for each contributing block its root configuration and its offspring-plus-background configuration, but not origin labels. These blocks are independent, and restriction and superposition recover the original record. At most `ceil(T)+1<=T+2` blocks contribute.

Conditional on a block's `n` roots, split its background equally into `n` streams and attach one stream to each root's possible offspring; for `n=0` keep the parameter-independent background. This is an additional valid enrichment and does not reveal whether a root is true or whether a point is offspring. On the root's unit-length offspring support the mixed count has (L9) with `t=3kappa/4` and `epsilon=r/n`; given the count, positions are uniform and parameter independent. Outside this support the stream is background only. Conditional additivity gives

\[
64(\rho-\rho')^2t^4\frac{n^3}{r^2}e^{4t^2n/r}
\]

for the block's entropy. Here `N~Pois(4)`, `r>=13/8`, `4t^2/r<=9/104`, and `rho-rho'=-(lambda-lambda')/4`. Averaging over `N` gives the stated `K`, and independent block additivity and data processing prove (L8). $\square$

**Theorem L5 (calibration and edge-amplitude lower bounds).** In the subfamily below vertex 1 is always active, so its raw contamination, immigration and latent rates are coordinates of the masked target (S2). The conclusion therefore lower-bounds the risk of $G$, not a nonexistent identifiable vector of all sink noise rates.

 On the normalized weak class, for absolute `c>0`,

\[
\inf_{\widehat\eta_1}\sup_\theta E_\theta(\widehat\eta_1-\eta_1)^2
\ge c\min\{1,(T\kappa^4)^{-1}\}, \tag{L10}
\]

where the supremum can be restricted to (L6). The same holds for the active parent's immigration or latent rate. Also

\[
\inf_{\widehat A}\sup_\theta E_\theta\|\widehat A-A\|_\infty^2
\ge c\min\{\kappa^2,(T\kappa^2)^{-1}\}. \tag{L11}
\]

Both lower bounds persist if the graph, normalized kernel shape, and sink contamination are disclosed.

*Proof.* Compare `lambda_0=1` with `lambda_1=1+delta`, where

\[
\delta=\min\{1,\epsilon_0/\big(\sqrt{T+2}\,\kappa^2\big)\}
\]

and `epsilon_0>0` is a fixed sufficiently small constant. Equation (L8) bounds the relative entropy by `1/2`. The first target separation is `delta`. The edge separation is

\[
\frac{3\kappa}{3-\delta}-\kappa=\frac{\kappa\delta}{3-\delta}\ge\frac{\kappa\delta}{3}.
\]

Apply (L2). The inequality `(T+2)kappa^4 <= 3 max{1,Tkappa^4}` converts the bound into (L10) for every positive `T`. Multiplication by `kappa^2` yields (L11). Every disclosed feature is identical under the two models. $\square$

**Interpretation and non-claims.** The relative edge-amplitude loss for `A/kappa` has the same `T kappa^4` barrier as calibration. In contrast, exact support can operate at the `T kappa^2` scale by Theorem G. For a sequence with `kappa^-2 << T << kappa^-4`, graph error can vanish while active-rate and relative-amplitude risk stay bounded away from zero. Absolute edge error can still vanish because all edge magnitudes themselves tend to zero. This distinction should be explicit in any interpretation.

The weighted edge signal `nu_1 A_21=3kappa` is constant throughout (L6). Therefore this family does **not** furnish the same lower bound for `A diag(nu)`, nor for an arbitrary different continuous quotient target. Sink immigration and contamination are generally not separately identifiable; no theorem here pretends otherwise.

#### S5.4.1. Many independent calibration coordinates

Use `p` independent copies of (L6), with `lambda_j in {1,1+delta}`. The whole model has a known disjoint-edge graph and the same covariance norm bound. With the uniform product prior, each coordinate's optimal bit-error probability is at least

\[
\tfrac14\exp\{-K(T+2)\delta^2\kappa^4\}.
\]

Exact binary recovery fails with probability at least `1-exp(-p e_delta)`. Taking

\[
\delta^2=\min\left\{1,\frac{\log(p+1)}{2K(T+2)\kappa^4}\right\}
\]

makes this error uniformly bounded below by a positive constant. A maximum coordinate estimation error less than `delta/2` would recover every bit. Hence the maximum-coordinate squared risk for active rates is at least

\[
c\min\left\{1,\frac{\log(p+1)}{(T+2)\kappa^4}\right\}, \tag{L12}
\]

and the analogous edge risk has an extra factor `kappa^2`. For squared Euclidean loss a coordinatewise product-prior argument instead yields `cp min{1,((T+2)kappa^4)^(-1)}`. These are normalized dimension-explicit lower bounds only; matching dimension constants in the general-DAG upper theorem require separate work.

#### S5.4.2. The regular direct-flux target has a different matching lower bound

The perturbation (L6) holds `J_21=nu_1 A_21` constant and cannot prove a lower bound for that target. The following different family varies the edge amplitude while keeping its true source rate fixed.

**Theorem L5F (sharp root-time direct-flux risk).** On the same normalized weak class, for every $d\ge2$, $0\lt\kappa\le\kappa_0(d)$, and $T>0$,

\[
\inf_{\widehat J}\sup_\theta
 E_\theta\|\widehat J-J\|_{\max}^2
 \ge c\min\{\kappa^2,T^{-1}\}, \tag{L12F}
\]

where an absolute $c>0$ suffices. The bound remains valid with the one-edge graph, the normalized kernel, the source immigration rate, and both contamination rates known. The submodel calculation below also applies for every $0\lt\kappa\le1/4$; its combination with Theorem F uses the common range (S4).

*Proof.* For `beta in [kappa,2kappa]`, define

\[
\mu_1=2,\quad\eta_1=1,\quad h_{21}(u)=\beta\mathbf1_{[0,1]}(u),
\qquad\mu_2=2-2\beta,\quad\eta_2=1. \tag{L12G}
\]

The latent rates are `nu=(2,2)`, the observed rates are `m=(3,3)`, and `J_21=2beta`. Since `beta<=1/2`, both immigration rates lie in `[1,4]` and the contamination rates lie in `[0,4]`. Moreover,

\[
C_\beta=\begin{pmatrix}3&2\beta\\2\beta&3+2\beta^2\end{pmatrix},
\qquad\|C_\beta\|_{\rm op}\le3+2\beta+2\beta^2\le\tfrac92<6.
\]

As in Theorem L3, enrich the experiment with the true parent roots on `[-1,T]` and the parent contamination on `[0,T]`. Their law is independent of `beta`. Conditional on the roots, the observed child is Poisson with intensity

\[
\ell_\beta(t)=3+\beta[N(t)-2],\qquad
N(t)=H_1((t-1,t])\sim\operatorname{Pois}(2).
\]

For any `beta,beta' in [kappa,2kappa]`, the reference intensity `ell_beta'(t)>=3-2beta'>=2`. The same Poisson entropy inequality gives

\[
\begin{split}
\operatorname{KL}(P_\beta^T,P_{\beta'}^T)
&\le E\int_0^T
\frac{(\beta-\beta')^2[N(t)-2]^2}{\ell_{\beta'}(t)}\,dt\\
&\le \tfrac12(\beta-\beta')^2\int_0^TE[N(t)-2]^2dt
=T(\beta-\beta')^2. \tag{L12H}
\end{split}
\]

This bounds the whole event-record experiment by data processing. Again the parameter-independent extra prehistory introduces no additive entropy term.

Choose `beta_0=kappa` and `beta_1=kappa+delta`, with

\[
\delta=\min\{\kappa,(2\sqrt T)^{-1}\}.
\]

Both parameters are admissible, their relative entropy is at most `1/4`, and the flux separation is `2delta`. Equation (L2) gives maximum coordinate risk at least `delta^2 exp(-1/4)/4`. Since `delta^2>=min{kappa^2,T^(-1)}/4`, (L12F) holds with `c=exp(-1/4)/16`. Independent isolated nodes extend the construction. All disclosed features are identical at the two tested parameters. $\square$

Combined with Theorem F, this proves the regular minimax rate `min{kappa^2,T^(-1)}`. The result distinguishes the directly transported causal flux `J` from its factorization into the small transmission amplitude `A` and the unknown true source rate `nu`. The flux can be estimated at root-time scale while factor calibration remains singular.



## S6. Adaptation to an unknown weak scale

### S6.1. An observable scale surrogate

Keep `V=2M` and assume `kappa_0 <= min(1,(2dB)^(-1))`. Define the known constant

\[
C_* =\max\{a,\;2VB+4dVB^2\}.
\tag{A1}
\]

For a nonempty graph in `W_kappa`, let

\[
t_* = \max_{i\ne j} C_{ij}.
\]

Then

\[
a\kappa\le t_*\le C_*\kappa.
\tag{A2}
\]

For the upper bound, write

\[
C_{ij}=\nu_jR_{ij}+\nu_iR_{ji}
       +\sum_{h\ne i,j}\nu_hR_{ih}R_{jh}.
\]

Acyclicity makes at most one of `R_ij,R_ji` positive. Thus (W2) gives

\[
C_{ij}\le2VB\kappa+4(d-2)VB^2\kappa^2\le C_*\kappa.
\]

For the lower bound, a finite nonempty DAG has a source with an outgoing edge. At that source `s` and a direct child `i`, `C_is=nu_s R_is >= a kappa`. For an empty graph, `t_*=0` and `A=0`.

Use a fixed positive fraction of the independent count windows to construct a pilot covariance estimate `Cpilot`. Set

\[
t=\Pi_{[0,C_*\kappa_0]}
       \max_{i\ne j} C^{\rm pilot}_{ij}.
\tag{A3}
\]

Both maximum and scalar interval projection are nonexpansive in the maximum norm, so the window moment bound gives

\[
E(t-t_*)^2\le C/T.
\tag{A4}
\]

Use disjoint independent window groups for the main complete signature estimate. Its error `e_main` satisfies `E e_main^2 <= C/T` independently of the pilot. This can be done within one record because the existing fixed-span windows are iid. For short records use the zero matrix.

### S6.2. An estimator that does not use the weak scale

Put `rho_T=T^(-1/4)`. If `t <= rho_T`, return `Ahat=0`. Otherwise set

\[
\lambda=\frac{t}{2C_*},\qquad
\overline B=\frac{4BC_*}{a}.
\tag{A5}
\]

Run the weighted source-elimination estimator on the independent main signature with tuning scale `lambda` in place of `kappa`, upper edge coefficient `Bbar` in place of `B`, the same lower rate bound `a`, and the same latent-rate upper bound `V`. Use its complete failure guards and final edge clipping. In particular the output always obeys

\[
0\le\widehat A_{ij}\le\overline B\lambda
                      =\frac{2B}{a}t.
\tag{A6}
\]

This estimator is explicit and uses only the known class constants, observation length and observed data. There is no unknown signal scale in its definition.

### S6.3. Uniform adaptive edge risk

**Theorem A (unknown-scale minimax upper order).** The estimator above satisfies

\[
\sup_{0<\kappa\le\kappa_0}\ \sup_{\theta\in\mathcal W_\kappa}
 E_\theta\|\widehat A-A\|_{\max}^2
 \le C\min\{1,T^{-1/2}\}.
\tag{A7}
\]

It also applies to independent noisy Poisson count-DAG replicates, replacing `T` by the number of observations. This is a uniform worst-case statement over the union, not an oracle claim of `min(kappa^2,1/(T kappa^2))` at every unknown scale.

*Proof.* Treat sufficiently long records; bounded defaults handle the rest. Write `epsilon=t-t_*` and `rho=T^(-1/4)`.

If the true graph is empty, (A6) and (A4) give

\[
E\|\widehat A\|_{\max}^2\le C E t^2\le C/T.
\]

For a nonempty graph fix any `kappa` for which it belongs to the stated class. If `kappa <= K rho`, where `K=max(1,4/a)`, then (A2),(A4),(A6) yield, without any success-event argument,

\[
\begin{split}
E\|\widehat A-A\|_{\max}^2
&\le C\kappa^2+C E t^2\\
&\le C\kappa^2+C E\epsilon^2
\le C T^{-1/2}.
\end{split}
\tag{A8}
\]

Now suppose `kappa > K rho`. Let

\[
E_p=\{|\epsilon|\le a\kappa/2\}.
\]

On this event, (A2) implies

\[
\frac{a\kappa}{2}\le t\le\frac{3C_*\kappa}{2},
\qquad
\frac{a\kappa}{4C_*}\le\lambda\le\frac{3\kappa}{4}.
\tag{A9}
\]

In particular `t > rho`, so the main elimination runs. Every true nonzero edge is at least `kappa >= lambda` and at most

\[
B\kappa\le\overline B\lambda.
\]

The true latent rates remain in `[a,V]`, and every true off-diagonal resolvent entry is at most `2B kappa <= 2Bbar lambda`. Those are precisely the scale-dependent invariants used by the weighted source-deletion lemma. They continue to hold after every true source deletion. The lemma does not need a separate geometric-series hypothesis on the enlarged product `Bbar lambda`: that hypothesis originally served only to establish these already verified true-model bounds. The fitted triangular inverse is a finite polynomial on a fixed bounded box, so its derivative constant is uniform in `lambda` as well.

Consequently, conditional on any pilot value in `E_p`, the main estimator has the same risk argument as (W18), with `lambda` as the scale:

\[
E[\|\widehat A-A\|_{\max}^2\mid t]
 \le\frac{C}{T\lambda^2}
 \le\frac{C}{T\kappa^2}.
\tag{A10}
\]

The conditional moment bound is valid because pilot and main window groups are independent. Since `kappa > K T^(-1/4)`, the right side is at most `C T^(-1/2)`.

On `E_p^c`, use the unconditional box constraint (A6), `t=t_*+epsilon`, and `t_* <= C_* kappa`:

\[
\|\widehat A-A\|_{\max}^2
\le C\kappa^2+C\epsilon^2.
\]

By (A4) and Markov's inequality,

\[
E[\|\widehat A-A\|_{\max}^2\mathbf1_{E_p^c}]
\le C\kappa^2\frac{E\epsilon^2}{a^2\kappa^2/4}
   +C E\epsilon^2
\le C/T.
\tag{A11}
\]

Combining (A8)--(A11) proves (A7). The count-DAG argument is identical with iid replicated signatures. $\square$

### S6.4. Regular flux without knowing the weak scale

This section uses the positive-lag score `Dhat` from Section S4 and is specific to the time-stamped Hawkes experiment. It is not asserted for the iid count experiment on the basis of that score.

Use the same pilot and the same scale threshold. On `t>rho_T`, let `Jraw` be the weighted raw flux estimate obtained by storing residual covariance columns before source-rate division. On `t<=rho_T`, set `Jraw=0`. In both cases define

\[
\kappa_+(t)=2t/a,
\quad
I_{ij}(\widehat D,t)
 = [\max(0,\widehat D_{ij}-H\kappa_+(t)^2),
      \max(0,\widehat D_{ij})].
\tag{A12}
\]

Project `Jraw_ij` onto this interval, then onto `[0,(2VB/a)t]`; set diagonal entries to zero. Call the result `Jhat`. This construction also does not use `kappa`.

**Theorem AF (adaptive regular flux and background).** With the same independent pilot/main split,

\[
\sup_{0<\kappa\le\kappa_0}\sup_{\theta\in\mathcal W_\kappa}
 E\|\widehat J-J\|_{\max}^2\le C\min\{1,T^{-1}\}.
\tag{A13}
\]

Therefore `bhat_0=mhat-Jhat 1`, clipped to `[a,2M]`, estimates the all-node background `b_0=mu+eta` at the same squared-risk order. The claim does not estimate the separate active noise rates uniformly when the interaction scale can vanish.

*Proof.* The same positive-lag identity gives `0 <= D_ij-J_ij <= H kappa^2`, and the main score satisfies `E||Dhat-D||_max^2 <= C/T`.

The final interval projection onto `[0,(2VB/a)t]` adds at most `C|epsilon|` to any preceding scalar error. Indeed, for a nonempty graph,

\[
0\le J_{ij}\le VB\kappa\le(VB/a)t_*,
\]

so its distance to that final box is at most `(2VB/a)|t-t_*|`. For an empty graph `J=0`, which is always in the box.

Consider first `kappa <= K rho_T` (including the empty graph by taking `kappa=0` just for these bounds). Whatever the raw estimate is, projection into (A12) gives the deterministic bound

\[
|\widehat J_{ij}-J_{ij}|
\le |\widehat D_{ij}-D_{ij}|
   +H\kappa^2+H(2t/a)^2+C|\epsilon|.
\tag{A14}
\]

The pilot was clipped in (A3), so `epsilon` is deterministically bounded by a known constant. Thus

\[
E\epsilon^4\le C E\epsilon^2\le C/T,
\quad
E t^4\le 8t_*^4+8E\epsilon^4
       \le C\kappa^4+C/T.
\]

Squaring (A14) gives `C/T`, because `kappa^4 <= C/T` in the present regime.

For `kappa > K rho_T`, split by `E_p` as in Theorem A. On `E_p`, the raw flux estimator runs, `lambda` is comparable to `kappa`, and the uniform weighted-elimination argument gives `|Jraw-J| <= C e_main` whenever `e_main <= c lambda^2`. Also `kappa_+(t) >= kappa` and `kappa_+(t) <= C kappa`. Thus the true `J` lies in the interval (A12) with `D` in place of `Dhat`; the final box contains it as well. On the good main event the risk contribution is bounded by `C E e_main^2+C E||Dhat-D||^2`. On the bad main event the interval width is at most `C kappa^2`, giving conditional squared loss at most `C kappa^4+C||Dhat-D||^2`. Conditional Markov and (A9) therefore give

\[
E[\|\widehat J-J\|^2\mathbf1_{E_p}]
\le C/T+C\kappa^4\frac{C}{T\lambda^4}\le C/T.
\]

No independence between the main `Dhat` and main cumulant signature is used here. On the bad pilot event the final box bounds squared loss by `C kappa^2+C epsilon^2`; (A11)'s argument again gives `C/T`. Finally `b_0=m-J1` and a mean estimate with squared error `C/T` prove the background statement. $\square$

### S6.5. Matching orders and limits of adaptation

The upper orders are minimax sharp on the normalized union. For the edge lower bound choose $\kappa_T=\min\{\kappa_0,c_2T^{-1/4}\}$ in the calibration family (L6), with $c_2>0$ fixed and small. The two endpoints can be separated by a fixed positive change of $\lambda$ while their complete-record relative entropy remains bounded. Their edge separation is a constant multiple of $\kappa_T$, yielding squared risk at least $c\min\{1,T^{-1/2}\}$, with constants allowed to depend on $\kappa_0$. For $J$, fix one admissible positive scale and apply Theorem L5F; its risk lower bound is at least a constant multiple of $\min\{1,T^{-1}\}$. The empty-graph Poisson comparison after Theorem S gives the same lower order for $b_0$. Finally, by letting the scale vanish fast enough in (L6), the active-rate separation stays fixed while the full-record divergence stays arbitrarily small. Hence the minimax risk of $G$ over the union is bounded below by a positive constant for every $T$.


- The edge guarantee is the global `T^(-1/2)` squared-risk order over the weak-scale union. It does not promise the scale-known oracle risk at arbitrarily small scales; demanding zero risk at the exact null from such an oracle statement would be untenable.
- Latent/noise splitting is not uniformly consistent on this union: the matching calibration lower bound stays bounded away from zero when `T kappa^4` tends to zero. The continuous edge matrix, direct-event flux and background are different targets.
- `B` and the finite delay bound remain known fixed class constants. The procedure adapts to the global interaction scale, not to arbitrary spread ratios or unbounded delay support.
- The adaptive flux proof requires time-stamped positive-lag data. The adaptive edge proof and its upper order also hold for independent count-DAG observations.


## S7. The boundary imposed by a common delay bound

This result concerns the original broad `L1` causal-kernel class. It resolves an actual boundary of uniform inference, without asserting a sharp rate as a finite span bound grows.

**Lemma L6 (a spread-out Poisson offspring stream looks Poisson in a fixed window).** Let parent roots on the line form a Poisson process of rate `nu`. A parent at `u` generates an independent Poisson offspring process of intensity

\[
\frac{A}{W}\mathbf1_{[u+L,u+L+W]}(t)\,dt,
\]

with `A,W>0`. Let `Z` be the superposed offspring restricted to `[0,T]`, and let `Pi` be homogeneous Poisson of rate `nu A` on that window. Then

\[
\operatorname{TV}(\mathcal L(Z),\mathcal L(\Pi))
\le\frac{3\nu A^2T^2}{2W}. \tag{L13}
\]

Adding the same independent Poisson background cannot increase this bound.

*Proof.* For a root at `u`, the expected number of offspring in the window is

\[
z(u)=\frac{A}{W}|[0,T]\cap[u+L,u+L+W]|.
\]

We have `sup_u z(u)<=AT/W` and `int z(u)du=AT`, so `int z(u)^2du<=A^2T^2/W`.

Poisson marking splits parent clusters according to whether they have zero, one, or at least two points inside the observation window. The singleton clusters form an ordinary Poisson point process, independent of the multi-point clusters, with intensity density

\[
\lambda_1(t)=\nu\int\frac{A}{W}\mathbf1_{[u+L,u+L+W]}(t)e^{-z(u)}\,du\le\nu A.
\]

The mean number of multi-point clusters is at most `(nu/2) int z(u)^2du`, since `P(Pois(z)>=2)<=z^2/2`. The missing intensity needed to raise the singleton process to homogeneous rate `nu A` has total mass

\[
\int_0^T[\nu A-\lambda_1(t)]dt
=\nu\int z(u)(1-e^{-z(u)})du\le\nu\int z(u)^2du.
\]

Couple the observed offspring process and the target Poisson process using the same singleton process, removing the multi-point clusters from the former and adding an independent Poisson process of the missing intensity to the latter. The two coupled configurations differ only if a multi-point cluster or a missing-intensity point occurs. A union bound and the two displayed expectations prove (L13). $\square$

**Theorem L7 (unbounded memory prevents uniform graph consistency).** Drop the common support restriction but retain causal nonnegative integrable kernels, dimension two, `mu_i in [1,4]`, and `eta_i in [0,4]`. Every model used below additionally satisfies `||C||op<=6`. Fix any $0\lt\alpha\le1/4$ as the nonzero edge magnitude. For every finite `T>0`,

\[
\inf_{\widehat E}\sup_\theta P_\theta\{\widehat E\ne E_\theta\}\ge\tfrac12, \tag{L14}
\]

where the supremum can be restricted to the empty graph and a single-edge family with `A_21=alpha`. The same impossibility holds if a common candidate normalized kernel `g` is supplied to the estimator, with the only two amplitude hypotheses `h_21=0 g` and `h_21=alpha g`. Thus the auxiliary information is identical under both hypotheses and never reveals edge existence.

*Proof.* Use the two models of Theorem L3 with `kappa=alpha`, except replace the uniform `[0,1]` kernel by `h_21=(alpha/W)1_[L,L+W]`, choosing `L>=T`. Rates and integrated covariance are unchanged. Every parent that can generate a child in `[0,T]` lies outside the observed parent interval, up to a null endpoint. Thus the observed parent and child records in `[0,T]` are independent in the nonempty model, as they also are in the empty model.

In the empty model the child is homogeneous Poisson of rate three. In the nonempty model the independent background rate is `3-2alpha`, and offspring have mean intensity `2alpha`. Lemma L6 with `nu=2` implies joint-record total variation at most `3alpha^2T^2/W`. Therefore every test has maximum error at least `(1-3alpha^2T^2/W)/2`. Let `W` tend to infinity inside the parameter class. To make the auxiliary-information claim precise, at each fixed `L,W` give both experiments exactly the same deterministic function `g(t)=W^(-1)1_[L,L+W](t)`. The unknown amplitude is zero under the null and `alpha` under the alternative. The common function supplies no information about that binary choice. Its change as `W` varies is harmless: the testing lower bound holds for every estimator, including an estimator taking this common function as an input, at each fixed `W`. $\square$

**Calibration counterpart.** Replace the uniform kernel in (L6) by the same delayed spread-out shape, choose `L>=T`, and compare `lambda=1` and `lambda=2`. For each model the observed parent is Poisson of rate four and independent of the child within the window. The child background is `4-3kappa`; its offspring intensity is `3kappa`. Lemma L6 bounds the total variation from independent rate-four Poisson records by at most

\[
\frac{27}{4}\frac{\kappa^2T^2}{W},
\]

because `nu_1 A_21^2<=9kappa^2/2`. By the triangle inequality the two record laws approach each other in total variation as `W->infinity`, while source-noise rates differ by one and the edge amplitudes differ by `kappa/2`. Equation (L2) before its entropy step gives minimax active-rate squared risk at least `1/8` and edge squared risk at least `kappa^2/32`, as suprema over this family. The graph and the normalized kernel can be known throughout.

This is a failure of uniform recovery over unbounded kernel spans, not a contradiction of pointwise consistency for a fixed integrable kernel. The quantitative bound `O(kappa^2 T^2/W)` is a valid coupling bound; it is **not** claimed to identify the sharp dependence on a given finite span limit.



# Part II. Complete identification theory

The following sections retain the broader population theory of [V26], with the original proof and equation labels. They impose only their explicitly stated assumptions; the comparable weak-edge restriction of Part I is not needed for the identification results. Section 7 supplies the original observable-window construction used in Part I.

# 2. Model and observable cumulants

## 2.1. Arbitrary coordinatewise Poisson contamination

**Definition G1 (observed acyclic Hawkes model).** Let the labelled type set be \([d]=\{1,\ldots,d\}\), with \(d\ge1\). The latent process \(H\) is the stationary Poisson immigration-cluster version of a linear Hawkes process with immigration rates \(\mu_i>0\) and nonnegative causal kernel functions \(h_{ij}\in L^1(\mathbb R)\). Thus \(h_{ij}(t)=0\) for \(t\lt 0\), and an event of type \(j\) produces type-\(i\) offspring according to a Poisson process with intensity \(h_{ij}(t)\,dt\). Define

\[
A_{ij}=\int_0^\infty h_{ij}(t)\,dt,\qquad
R=(I-A)^{-1},\qquad \nu=R\mu.
\tag{G1}
\]

The labelled directed graph with an edge \(j\to i\) precisely when \(A_{ij}>0\) is acyclic. We observe

\[
Y_i=H_i+P_i,\qquad m_i=\nu_i+\eta_i,
\tag{G2}
\]

where the \(P_i\) are mutually independent homogeneous Poisson processes of unknown rates \(\eta_i\ge0\), independent of \(H\). The vector \(\eta\) is unrestricted: its direction and coordinate ratios need not be known. Every event type is observed, but event origins and genealogies are not. There is no thinning or unobserved process coordinate. Equality of kernels always means equality almost everywhere.

In some simultaneous permutation of rows and columns, \(A\) is strictly lower triangular. In particular,

\[
A^d=0,\qquad R=I+A+\cdots+A^{d-1}.
\tag{G3}
\]

Consequently \(R\) is nonnegative and unit lower triangular in that order. No bound smaller than one on an individual edge weight is needed. A vertex is a *source* if its row of \(A\) is zero. It is an *active parent* if its column of \(A\) is nonzero, and a *sink* otherwise. A sink may have incoming edges; an isolated vertex is both a source and a sink.

## 2.2. Ordinary integrated cumulants

Write \(Y_i(W)\) for the number of type-\(i\) observed events in a bounded interval \(W\). We use ordinary cumulants, including the contributions from repeated occurrences of the same point. Define

\[
C_{ij}=\lim_{T\to\infty}\frac{1}{T}
\operatorname{cum}\bigl(Y_i([0,T)),Y_j([0,T))\bigr),
\]

\[
K_{ijk}=\lim_{T\to\infty}\frac{1}{T}
\operatorname{cum}\bigl(Y_i([0,T)),Y_j([0,T)),Y_k([0,T))\bigr).
\tag{G4}
\]

The first-order rate is \(m_i=T^{-1}\mathbb E Y_i([0,T))\). Thus \(C\) is the zero-frequency covariance matrix and \(K\) is the complete third integrated cumulant tensor. These are statistics of the observed process. They do not require the canonical cluster measure, a partition into realized clusters, or the recovery of hidden parent labels.

**Lemma G2 (existence of the integrated cumulants).** Under Definition G1, all moments of counts on bounded windows are finite. The limits in (G4) exist. More generally, if \(Z^{(s)}\) denotes the vector of total type counts in a cluster rooted at one immigrant of type \(s\), including the root, then for every integer \(p\ge1\) and every type tuple \((i_1,\ldots,i_p)\),

\[
\lim_{T\to\infty}\frac1T
\operatorname{cum}\bigl(Y_{i_1}([0,T)),\ldots,Y_{i_p}([0,T))\bigr)
=\sum_s\mu_s\mathbb E\!\left[\prod_{q=1}^pZ_{i_q}^{(s)}\right]
+\eta_{i_1}\mathbf1_{\{i_1=\cdots=i_p\}}.
\tag{G5}
\]

No moment assumption on offspring delays is required.

*Proof.* Each descendant follows a directed path, so a cluster has at most \(d-1\) generations. Independent Poisson offspring with finite means, iterated a fixed finite number of times, give a finite total cluster size almost surely and finite moments of every order. The cluster points have finite locations almost surely, even when a delay distribution has infinite first moment.

For a cluster configuration \(\xi\), put \(N_\xi(W-u)=\xi((W-u)\times[d])\) and \(|\xi|=\xi(\mathbb R\times[d])\). For any bounded interval \(W\),

\[
\int_\mathbb R N_\xi(W-u)^p\,du
\le |\xi|^{p-1}\int_\mathbb R N_\xi(W-u)\,du
=|W|\,|\xi|^p.
\tag{G6}
\]

The expected intensity of immigrant clusters hitting \(W\) is finite, since their hit indicator is bounded by \(N_\xi(W-u)\). Formula (G6) then gives finite moments of the associated compound-Poisson count vector. Differentiating its log generating function, or first truncating the immigrant construction and then using (G6), yields

\[
\operatorname{cum}\bigl(Y_{i_1}(W),\ldots,Y_{i_p}(W)\bigr)
=\sum_s\mu_s\int_\mathbb R
\mathbb E\!\left[\prod_{q=1}^pZ_{i_q}^{(s)}(W-u)\right]du
+\eta_{i_1}|W|\mathbf1_{\{i_1=\cdots=i_p\}},
\tag{G7}
\]

where \(Z_i^{(s)}(B)\) counts type-\(i\) points of the rooted cluster in \(B\).

For \(W=[0,T)\), expand the product into ordered tuples of cluster points. A tuple whose temporal span is \(D\) contributes the translation length \((T-D)_+\). After division by \(T\), this converges to one and is bounded by one. There are at most \(|Z^{(s)}|^p\) tuples, with finite expectation. Dominated convergence proves (G5). The same cluster construction gives finite nonnegative reduced ordinary cumulant measures: their total masses are exactly the right side of (G5). \(\square\)

In particular, repeated-index entries in (G4) include Poisson coincidence terms. The source identities below use these terms explicitly; replacing ordinary cumulants by factorial cumulants without the corresponding corrections changes the formulas.

## 2.3. Cluster moments and the third-order identity

The integrated Hawkes cumulant formulas are established tools; see Jovanović et al. [JHR15] and Achab et al. [A18]. We give a finite-generation derivation to specify the normalization, repeated-index terms, and the effect of arbitrary Poisson contamination.

**Lemma G3 (integrated covariance and third cumulant).** Set

\[
D=\operatorname{diag}(\nu),\qquad Q=RDR^{\mathsf T}.
\tag{G8}
\]

Then

\[
C=Q+\operatorname{diag}(\eta),
\tag{G9}
\]

and, for all \(i,j,k\),

\[
\begin{aligned}
K_{ijk}={}&\sum_\ell\bigl(
R_{i\ell}R_{j\ell}Q_{k\ell}
+R_{i\ell}R_{k\ell}Q_{j\ell}
+R_{j\ell}R_{k\ell}Q_{i\ell}
-2\nu_\ell R_{i\ell}R_{j\ell}R_{k\ell}
\bigr)\\
&+\eta_i\mathbf1_{\{i=j=k\}}.
\end{aligned}
\tag{G10}
\]

*Proof.* Let

\[
M_s(t)=\mathbb E\exp\!\left(\sum_i t_iZ_i^{(s)}\right)
\]

be the total-cluster moment-generating function. The independent Poisson offspring construction gives

\[
M_s(t)=\exp\!\left\{t_s+\sum_\ell A_{\ell s}\bigl(M_\ell(t)-1\bigr)\right\}.
\tag{G11}
\]

This recursion terminates along the DAG, so the functions are finite in a neighborhood of zero and can be differentiated there. Define

\[
u_i^s=\mathbb EZ_i^{(s)},\qquad
V_{ij}^s=\mathbb E[Z_i^{(s)}Z_j^{(s)}],\qquad
W_{ijk}^s=\mathbb E[Z_i^{(s)}Z_j^{(s)}Z_k^{(s)}].
\]

The first two derivatives of (G11) give

\[
u_i^s=R_{is},\qquad
V_{ij}^s=R_{is}R_{js}+\sum_\ell A_{\ell s}V_{ij}^\ell
=\sum_\ell R_{\ell s}R_{i\ell}R_{j\ell}.
\tag{G12}
\]

For the last equality, solve the finite recursion in the root index using \((I-A^{\mathsf T})^{-1}=R^{\mathsf T}\). Since \(\sum_s\mu_sR_{\ell s}=\nu_\ell\), Lemma G2 and (G12) give (G9).

The third derivative of (G11) gives

\[
\begin{aligned}
W_{ijk}^s={}&V_{ij}^sR_{ks}+V_{ik}^sR_{js}+V_{jk}^sR_{is}
-2R_{is}R_{js}R_{ks}
+\sum_\ell A_{\ell s}W_{ijk}^\ell.
\end{aligned}
\tag{G13}
\]

Indeed the second derivative of the exponent in (G11) is \(V_{ij}^s-R_{is}R_{js}\), explaining the coefficient \(-2\). Solve (G13) in the root index, multiply by \(\mu_s\), and sum over \(s\). Lemma G2 gives the clean third cumulant as

\[
\sum_\ell\nu_\ell
\left(V_{ij}^\ell R_{k\ell}+V_{ik}^\ell R_{j\ell}
+V_{jk}^\ell R_{i\ell}-2R_{i\ell}R_{j\ell}R_{k\ell}\right).
\tag{G14}
\]

Substituting (G12) and exchanging finite sums, for example,

\[
\sum_\ell\nu_\ell V_{ij}^\ell R_{k\ell}
=\sum_a R_{ia}R_{ja}\sum_\ell\nu_\ell R_{a\ell}R_{k\ell}
=\sum_aR_{ia}R_{ja}Q_{ka}.
\]

The independent coordinatewise Poisson processes add only the last term of (G10). \(\square\)

The familiar second-order spectral formula, in the normalization in which a Poisson process of rate \(r\) has constant spectrum \(r\), is

\[
F(\omega)=R(\omega)D R(\omega)^*
+\operatorname{diag}(\eta),\qquad
R(\omega)=(I-B(\omega))^{-1},
\]

\[
B_{ij}(\omega)=\int_0^\infty e^{-i\omega t}h_{ij}(t)\,dt.
\tag{G15}
\]

It follows by the finite resolvent convolution expansion, or by the standard Hawkes covariance identity [BM16]. Nonnegative kernels have zero integral exactly when they vanish almost everywhere, so a single topological ordering triangularizes every \(B(\omega)\). The entries are continuous, \(F(0)=C\), and \(F(\omega)\to\operatorname{diag}(m)\) as \(|\omega|\to\infty\).

# 3. Source calibration and exact deletion

## 3.1. Recognizing a source without knowing its noise rate

**Lemma G4 (observable source criterion).** A vertex \(s\) is a source if and only if \(C_{ss}=m_s\). For any source \(s\) and any \(i\ne s\),

\[
c_i:=C_{is}=\nu_sR_{is}.
\tag{G16}
\]

In particular, \(c_i>0\) precisely when \(i\) is a descendant of \(s\).

*Proof.* Since \(R_{ii}=1\), (G9) gives

\[
C_{ii}-m_i
=\sum_{\ell\ne i}\nu_\ell R_{i\ell}^2\ge0.
\tag{G17}
\]

All latent rates are strictly positive. Equality therefore holds exactly when row \(i\) of \(R\) equals \(e_i^{\mathsf T}\). Multiplying that row identity by \(I-A\) shows that row \(i\) of \(A\) vanishes. Conversely, a zero row of \(A\) gives the corresponding unit row of \(R\) by (G3). For a source \(s\), row \(s\) of \(R\) is \(e_s^{\mathsf T}\), so its off-diagonal covariance is (G16). The positive-entry reachability interpretation follows from the nonnegative finite path expansion (G3). \(\square\)

## 3.2. A maximum-ratio calibration formula

**Theorem G5 (exact calibration of an active source).** Let \(s\) be a source with at least one descendant, and define \(c_i\) by (G16). Then

\[
\boxed{\displaystyle
\nu_s=\max_{i:c_i>0}\frac{c_i^2}{K_{sii}-c_i},
\qquad \eta_s=m_s-\nu_s.}
\tag{G18}
\]

Every denominator in the maximum is strictly positive. The formula does not assume that a topological order, an immediate child, or the source noise rate is known.

*Proof.* For \(i,j\ne s\), substitute the source row \(R_{s\ell}=\mathbf1_{\{s=\ell\}}\) into (G10). Since \(Q_{s\ell}=\nu_sR_{\ell s}\), the first two terms cancel the \(-2\) term, and the noise term is absent. Thus

\[
K_{sij}=\nu_s\sum_\ell R_{\ell s}R_{i\ell}R_{j\ell}.
\tag{G19}
\]

For \(i=j\), separate \(\ell=s\) and \(\ell=i\), and use (G16):

\[
K_{sii}=\frac{c_i^2}{\nu_s}+c_i
+\sum_{\ell\ne s,i}c_\ell R_{i\ell}^2.
\tag{G20}
\]

Every summand is nonnegative. If \(c_i>0\), the denominator in (G18) is therefore at least \(c_i^2/\nu_s>0\), and the displayed ratio is at most \(\nu_s\).

Choose \(i\) minimal under reachability among the nonempty finite set of descendants of \(s\). No distinct \(\ell\ne s,i\) can both descend from \(s\) and precede \(i\). Hence every term in the final sum of (G20) vanishes for this \(i\), and its ratio equals \(\nu_s\). Other parents of \(i\) outside the descendants of \(s\) cause no difficulty: their \(c_\ell\) is zero. Taking the maximum proves the first formula, and the observed mean proves the second. \(\square\)

If a source has no descendants, all its \(c_i\) vanish. It is then isolated in the current graph, and its observed coordinate is a Poisson process whose latent/noise split cannot be identified. The recursion below deletes it without attempting the undefined maximum over an empty set.

## 3.3. A deletion operation on observable signatures

**Lemma G6 (exact source deletion).** Let \(s\) be an active source, let \(J=[d]\setminus\{s\}\), and set \(r_i=c_i/\nu_s\) for \(i\in J\), with \(\nu_s\) supplied by (G18). Define, for indices in \(J\),

\[
m'_i=m_i,\qquad C'_{ij}=C_{ij}-\nu_sr_ir_j,
\tag{G21}
\]

\[
\boxed{\displaystyle
K'_{ijk}=K_{ijk}-r_iK_{sjk}-r_jK_{sik}-r_kK_{sij}
+2\nu_sr_ir_jr_k.}
\tag{G22}
\]

Then \((m',C',K')\) is exactly the ordinary integrated signature of a valid Hawkes model on the smaller DAG with kernel matrix \(h_{JJ}\), latent rates \(\nu_J\), contamination rates \(\eta_J\), and immigration rates

\[
\mu'_J=\mu_J+A_{Js}\nu_s>0.
\tag{G23}
\]

If \(s\) has no descendants, simply restrict \(m,C,K\) to \(J\); this gives the same conclusion with \(A_{Js}=0\), without choosing a latent rate for \(s\).

*Proof.* Place \(s\) first and retain any ordering of \(J\). Block inversion gives

\[
R=\begin{pmatrix}1&0\\r&S\end{pmatrix},\qquad
S=(I-A_{JJ})^{-1},\qquad
r=SA_{Js}.
\tag{G24}
\]

The rate equation \(\nu=\mu+A\nu\) gives (G23). In particular the smaller immigration rates remain strictly positive. Write

\[
Q_0=S\operatorname{diag}(\nu_J)S^{\mathsf T},
\qquad Q_{JJ}=\nu_srr^{\mathsf T}+Q_0.
\tag{G25}
\]

Equation (G21) is now the covariance formula of the smaller model.

For the third tensor, let \(K^0\) be the clean tensor obtained from (G10) with \(S,\nu_J,Q_0\). Define

\[
U_{ij}=\nu_s\sum_{\ell\in J}r_\ell S_{i\ell}S_{j\ell}.
\tag{G26}
\]

In (G10) for \(i,j,k\in J\), the term \(\ell=s\) contributes \(\nu_sr_ir_jr_k\). For \(\ell\in J\), the parts involving the rank-one component in (G25) contribute \(r_iU_{jk}+r_jU_{ik}+r_kU_{ij}\). Therefore

\[
K_{ijk}=K^0_{ijk}+\eta_i\mathbf1_{\{i=j=k\}}
+\nu_sr_ir_jr_k+r_iU_{jk}+r_jU_{ik}+r_kU_{ij}.
\tag{G27}
\]

Meanwhile (G19) gives \(K_{sij}=\nu_sr_ir_j+U_{ij}\). Substituting these identities into (G22) cancels all source terms and leaves exactly \(K^0_{ijk}+\eta_i\mathbf1_{\{i=j=k\}}\), the observed third tensor of the smaller model. If there are no descendants, \(r=0\) and all source contributions disappear, so restriction suffices. \(\square\)

The deletion lemma is an algebraic identity for cumulant signatures. It does not assert that the marginal process obtained by discarding the source coordinate has the law of the smaller Hawkes model. The actual marginal retains clustered descendants generated by the removed source; the explicit subtractions in (G21)-(G22) are essential.

# 4. Global identification and the full-law quotient

## 4.1. Recovery from the finite integrated signature

**Theorem G7 (constructive third-order identification).** Under Definition G1, \((m,C,K)\) determines the labelled integrated adjacency matrix \(A\). It determines \((\mu_j,\eta_j,\nu_j)\) for every active parent \(j\), and it determines

\[
b_j:=\mu_j+\eta_j
\tag{G28}
\]

for every sink \(j\). Two models have the same \((m,C,K)\) if and only if their integrated adjacency matrices agree, their immigration and contamination rates agree on every active parent, and their sums \(b_j\) agree on every sink. Kernel shapes with the same integrated adjacency are unrestricted by this equivalence.

*Proof.* We first construct the recovery, by induction on \(d\). For \(d=1\), the DAG is empty: \(A=0\), the only vertex is a sink, and \(b_1=m_1\). Suppose the assertion is available in smaller dimensions. Lemma G4 recognizes all available sources from the diagonal of \(C-\operatorname{diag}(m)\), so choose any one of them, say \(s\).

If \(s\) has a descendant, its nonzero cross-covariance vector detects this fact, Theorem G5 recovers \(\nu_s\) and \(\eta_s\), and (G16) recovers \(r=R_{Js}\). Apply Lemma G6 and the induction hypothesis to the resulting signature on \(J\). The latter determines \(A_{JJ}\), hence \(S=(I-A_{JJ})^{-1}\). The block identity (G24) gives the entire resolvent and adjacency:

\[
R=\begin{pmatrix}1&0\\r&S\end{pmatrix},\qquad
A=I-R^{-1}.
\tag{G29}
\]

If \(s\) has no descendants, take \(r=0\) and restrict the signature. The same block reconstruction applies, while the source's split remains unspecified. Thus induction recovers the labelled matrix \(A\), regardless of the choices between simultaneous sources.

A vertex that is active in the original graph retains a descendant until its own source-removal step: a topological source-removal procedure cannot delete a child before its parent. Consequently every original active parent is calibrated exactly once. Removing previous sources changes immigration rates as in (G23), but leaves every remaining latent rate \(\nu_j\) and contamination rate \(\eta_j\) unchanged. The recovered rates are therefore the original ones.

After reconstructing \(A\), the original immigration rate at an active parent is

\[
\mu_j=\nu_j-\sum_k A_{jk}\nu_k,
\qquad \eta_j=m_j-\nu_j.
\tag{G30}
\]

Every \(k\) appearing with \(A_{jk}>0\) is itself an active parent, so all quantities used in (G30) are identified. For a sink,

\[
b_j=m_j-\sum_kA_{jk}\nu_k>0.
\tag{G31}
\]

Again, only identified parent rates appear. These deterministic formulas prove necessity in the stated equivalence.

For sufficiency, a sink generates no descendants. Its independent contamination can therefore be absorbed into its immigration stream without changing the observation law. Replace each sink's immigration rate by \(b_j\) and its contamination rate by zero. When the quantities listed in the theorem agree, the resulting canonical models have the same integrated adjacency, the same immigration rates, and the same remaining contamination rates. Cluster total-count distributions depend only on the offspring means \(A\), not on the delay shapes, as is also explicit in (G11). Formula (G5) shows that the two canonical models have the same \((m,C,K)\). This proves sufficiency and explains why the integrated signature places no further restriction on kernel shapes. \(\square\)

For every identified sink sum \(b_j\), all and only the admissible splits are

\[
0\le\eta'_j\lt b_j,\qquad \mu'_j=b_j-\eta'_j.
\tag{G32}
\]

The upper endpoint is excluded by strict positivity of immigration. These choices are independent across sinks. The canonical choice \(\eta'_j=0\) is always available. An isolated vertex is handled by the same formula.

## 4.2. Kernel recovery and equivalence to full-law identification

**Theorem G8 (second-order spectrum plus integrated order three).** Under Definition G1, the information \((m,F,K)\), where \(F\) is the complete complex matrix spectrum and \(K\) is only the integrated third tensor, determines every kernel almost everywhere, the immigration and contamination rates of every active parent, and the sum \(\mu_j+\eta_j\) at every sink. Its equivalence classes are exactly those of the full stationary observation law.

The full-law equivalence family itself is established in [I26] for more general stable Hawkes networks. The assertion here is the sufficiency and explicit inversion of ordinary observable low-order information on an unknown DAG. The canonical cluster-size information used in [I26] is not being identified with ordinary cumulants.

*Proof.* Since \(C=F(0)\), Theorem G7 recovers \(A\), its active-parent set, and the corresponding rates. Choose the canonical representative that absorbs sink contamination into sink immigration. Define

\[
\bar\eta_j=\begin{cases}\eta_j,&j\text{ is active},\\0,&j\text{ is a sink},\end{cases}
\qquad
\bar\nu_j=\begin{cases}\nu_j,&j\text{ is active},\\m_j,&j\text{ is a sink}.\end{cases}
\tag{G33}
\]

These quantities are identified and strictly positive where required. A sink column of every \(B(\omega)\) is zero, so \(R(\omega)e_j=e_j\) at a sink. Consequently the noise subtraction produces

\[
\bar Q(\omega):=F(\omega)-\operatorname{diag}(\bar\eta)
=R(\omega)\operatorname{diag}(\bar\nu)R(\omega)^*.
\tag{G34}
\]

The recovered graph supplies a topological ordering valid at every frequency. In that order, the unit lower triangular factor of (G34) with prescribed positive diagonal \(\operatorname{diag}(\bar\nu)\) is unique. Explicitly, for \(i>j\),

\[
R_{ij}(\omega)
=\frac{\bar Q_{ij}(\omega)-\sum_{k\lt j}
 R_{ik}(\omega)\bar\nu_k\overline{R_{jk}(\omega)}}{\bar\nu_j},
\qquad R_{ii}(\omega)=1.
\tag{G35}
\]

Thus \(B(\omega)=I-R(\omega)^{-1}\) is determined, and uniqueness of the Fourier transform on \(L^1(\mathbb R)\) identifies every kernel almost everywhere. If spectra are initially given only almost everywhere, their continuous versions agree everywhere, so evaluation at zero remains justified.

Equality of the full stationary observation laws implies equality of \((m,F,K)\), by Lemma G2 and the covariance construction. Conversely, equality of \((m,F,K)\) gives equal kernels, equal active-parent parameters, and equal sink sums. Absorbing sink noise gives identical canonical Hawkes models with identical remaining independent contamination. Hence the original observation laws agree. This proves equality of the two equivalence relations. \(\square\)

The theorem requires neither a third-order spectrum nor the full family of finite-window distributions. The third-order input is one finite tensor. On the other hand, \((m,C,K)\) alone recovers integrated interactions rather than delay shapes; the frequency-dependent second-order information in Theorem G8 cannot simply be omitted when kernel recovery is intended.

## 4.3. Arithmetic scope of the reconstruction

**Proposition G9 (population operation count).** Given the exact entries of \((m,C,K)\), the construction in Theorem G7 uses \(O(d^4)\) arithmetic operations and comparisons, with \(O(d^3)\) storage.

*Proof.* At a stage with \(n\) remaining vertices, source recognition examines \(n\) diagonal equalities. Testing the source cross-covariance vector and evaluating (G18) uses \(O(n)\) operations and comparisons. The covariance update uses \(O(n^2)\) operations and the tensor update uses \(O(n^3)\). There are at most \(d\) stages, and \(\sum_{n=1}^d n^3=O(d^4)\). The stored source columns assemble the resolvent, whose triangular inverse costs at most \(O(d^3)\) operations. Dense storage of the current third tensor costs \(O(d^3)\). \(\square\)

This is an exact-population arithmetic statement. It does not bound rational bit growth, discretization of an arbitrary spectrum, or the computational complexity of a statistically regularized estimator. Source equalities and positive denominators are exact features of an admissible population signature; they are not instructions to apply the same tests unchanged to noisy empirical moments. No uniform stability near vanishing edges follows from the operation count.

## 4.4. The third cumulant order is necessary in general

**Proposition G10 (complete second-order information is insufficient).** In every dimension \(d\ge3\), there are two models satisfying Definition G1 with identical observed means and identical complete second-order matrix spectra, but different active-parent contamination rates and different kernels. They are distinguished by an integrated third cumulant. Therefore the maximal required cumulant order is exactly three over the model class of Theorem G8, although order three need not be necessary on each individual graph.

*Proof.* First take \(d=3\), with edges \(1\to3\) and \(2\to3\), and fix any nonnegative causal probability density \(g\). Let both models have observed mean \(m=(4,4,4)\), sink latent rate \(\nu_3=3\), sink contamination \(\eta_3=1\), and sink immigration \(\mu_3=1\). The remaining parameters are

| Parameter | First model | Second model |
|---|---:|---:|
| \(\nu_1=\mu_1\) | \(2\) | \(3\) |
| \(\nu_2=\mu_2\) | \(2\) | \(3/2\) |
| \(\eta_1\) | \(2\) | \(1\) |
| \(\eta_2\) | \(2\) | \(5/2\) |
| \(h_{31}\) | \(g/2\) | \(g/3\) |
| \(h_{32}\) | \(g/2\) | \(2g/3\) |

All unlisted kernels vanish. In both models the incoming contribution to \(\nu_3\) is two, so the specified sink immigration is indeed one. Every immigration rate is positive and every contamination rate is nonnegative. Formula (G15) gives the same full spectrum in both cases:

\[
F(\omega)=
\begin{pmatrix}
4&0&\overline{\widehat g(\omega)}\\
0&4&\overline{\widehat g(\omega)}\\
\widehat g(\omega)&\widehat g(\omega)&4+|\widehat g(\omega)|^2
\end{pmatrix}.
\tag{G36}
\]

Indeed each source-target covariance coefficient is one, while the coefficient of \(|\widehat g|^2\) in the target diagonal is

\[
\frac12+\frac12=\frac13+\frac23=1.
\]

However, the source has only the direct target as a descendant, so (G20) gives

\[
K_{133}=1+\frac1{\nu_1}
=\begin{cases}3/2,&\text{first model},\\4/3,&\text{second model}.\end{cases}
\tag{G37}
\]

The models are therefore distinct at integrated order three, and their active-parent noise rates and kernels differ. For \(d>3\), append identical independent isolated coordinates to both models. This preserves the second-order equivalence and the third-order distinction. Theorem G8 supplies the universal sufficiency of order three, whereas this example rules out universal sufficiency of order at most two. It makes no necessity claim for each fixed topology or for dimensions one and two. \(\square\)

# 5. The exact second-order fibre on two-layer networks

The third-order theorem applies to an arbitrary unknown DAG. To describe precisely what fails at second order, we now restrict to networks in which every directed path has length at most one. The graph, its source–receiver partition, and all coordinatewise Poisson contamination rates remain unknown. The kernels are nonnegative, causal and integrable, and every immigration rate is strictly positive.

## 5.1. Observable partition and reciprocal-rate coordinates

Let $m$ denote the observed mean, let $F(\omega)$ be the full complex matrix spectrum, and write $C=F(0)$. Define

$$
S=\{i:C_{ii}=m_i\},\qquad T=[d]\setminus S.
$$

Then $S$ is exactly the set of vertices with no incoming edge, and $T$ consists of the nonisolated receivers. Indeed, a source has flat spectrum $m_i$, whereas a receiver satisfies

$$
C_{tt}-m_t=\sum_{s\in S}\nu_s A_{ts}^2>0.
$$

Every edge goes from $S$ to $T$. An isolated vertex lies in $S$ and has no outgoing edge. Let $S_+$ be the active sources, namely those whose column in $C_{TS}$ is nonzero. Nonnegativity of the kernels ensures that a column vanishes at frequency zero precisely when every kernel in that column vanishes almost everywhere.

For $s\in S_+$, set

$$
g_s(\omega)=F_{T,s}(\omega),\qquad c_s=g_s(0),\qquad
E(\omega)=F_{TT}(\omega)-\operatorname{diag}(m_T),\qquad
x_s=\nu_s^{-1}.
$$

Block multiplication in the Hawkes spectral identity gives

$$
g_s(\omega)=\nu_s\widehat h_{T,s}(\omega),\qquad
E(\omega)=\sum_{s\in S_+}x_sg_s(\omega)g_s(\omega)^*.
\tag{SF1}
$$

Write $k_s$ for the unique nonnegative causal $L^1$ vector function with Fourier transform $g_s$. Such a function exists because the supplied data arise from a model in the stated class. No assumption that $g_s$ is integrable as a function of frequency is required: $k_s$ is characterized by uniqueness of the Fourier transform on $L^1$.

**Theorem SF (complete two-layer second-order fibre).** Fix admissible data $(m,F)$ from the two-layer class. The entire collection of parameter choices in that class producing these data is parametrized by

$$
\mathcal X_F=
\left\{x\in\mathbb R^{S_+}:
x_s\ge m_s^{-1},\quad
\sum_{s\in S_+}x_sg_s(\omega)g_s(\omega)^*=E(\omega)
\text{ for every }\omega\in\mathbb R\right\},
\tag{SF2}
$$

together with independent choices of the sink noise rates described below. For an active source,

$$
\nu_s=\mu_s=x_s^{-1},\qquad
\eta_s=m_s-x_s^{-1},\qquad
h_{t,s}=x_sk_{t,s}.
\tag{SF3}
$$

For a receiver $t\in T$, put

$$
b_t=m_t-\sum_{s\in S_+}c_{t,s}.
$$

The data necessarily satisfy $b_t>0$, and the complete admissible interval is

$$
0\le\eta_t\lt b_t,\qquad
\nu_t=m_t-\eta_t,\qquad
\mu_t=b_t-\eta_t.
\tag{SF4}
$$

For an isolated coordinate $s\in S\setminus S_+$, the complete interval is $0\le\eta_s\lt m_s$, with $\nu_s=\mu_s=m_s-\eta_s$. All unlisted kernels are zero.

*Proof.* The spectral identity proves the necessity of (SF1)–(SF3). The mean endogenous intensity entering receiver $t$ is

$$
\sum_{s\in S_+}A_{ts}\nu_s
=\sum_{s\in S_+}(x_sc_{t,s})x_s^{-1}
=\sum_{s\in S_+}c_{t,s}.
$$

Consequently, strict positivity of its immigration rate is exactly (SF4). In particular, the receiver means impose no additional constraint on $x$. An isolated coordinate is an independent Poisson process, so its two rates can be split in exactly the stated interval.

Conversely, take any finite vector in (SF2) and any sink-rate choices in the stated intervals. Equation (SF3) defines nonnegative causal integrable kernels on the same two-layer DAG. All immigration rates are strictly positive. A DAG imposes no upper stability bound on an individual edge weight, since its integral matrix is nilpotent. The resulting means have the prescribed values. Its source–source spectral block is $\operatorname{diag}(m_S)$, its receiver–source columns are $g_s$, and its receiver–receiver block is prescribed by (SF1). Thus its complete spectrum equals $F$. The observable vectors $c_s$ fix graph support, and Fourier uniqueness gives exactly the kernels in (SF3). This proves both directions. $\square$

The theorem describes a second-order fibre within the two-layer class. Distinct active-source choices need not have the same full law. By contrast, the sink intervals are genuine full-law ambiguities, because independent sink contamination can be merged with or split from sink immigration.

If only $(m,C)$ is supplied, the same argument gives the complete fibre of integrated parameters:

$$
\mathcal X_0=
\left\{x_s\ge m_s^{-1}:
\sum_{s\in S_+}x_sc_sc_s^{\mathsf T}
=C_{TT}-\operatorname{diag}(m_T)\right\}.
\tag{SF5}
$$

The integral matrix is $A_{ts}=x_sc_{t,s}$, and the rate intervals are unchanged. Arbitrary nonnegative causal integrable kernels with these integrals give the same zero-frequency information; kernel shapes are not identified by $(m,C)$ alone.

## 5.2. Exact identification at interior and boundary points

Define the real-linear maps

$$
\mathcal L_Fx=\sum_{s\in S_+}x_sg_s(\cdot)g_s(\cdot)^*,
\qquad
\mathcal L_0x=\sum_{s\in S_+}x_sc_sc_s^{\mathsf T}.
$$

Their domains are finite dimensional, although the output of $\mathcal L_F$ is a matrix-valued function. For a feasible vector $x$, let

$$
Z(x)=\{s:x_s=m_s^{-1}\}.
$$

These are precisely the active sources whose contamination rate is zero.

**Proposition ID (pointwise identification criterion).** A feasible vector $x$ is the unique element of its full-spectrum fibre if and only if

$$
\ker\mathcal L_F\cap
\{z\in\mathbb R^{S_+}:z_s\ge0\text{ for every }s\in Z(x)\}
=\{0\}.
\tag{ID1}
$$

The identical criterion with $\mathcal L_0$ characterizes uniqueness in the zero-frequency fibre.

*Proof.* If $x'$ is another feasible vector, then $z=x'-x$ is a nonzero kernel vector, and every coordinate with $x_s=m_s^{-1}$ has $z_s\ge0$. Conversely, suppose a nonzero kernel vector satisfies these sign conditions. Every coordinate not in $Z(x)$ has positive slack above its lower bound. Since there are finitely many coordinates, $x+\delta z$ obeys all lower bounds for sufficiently small $\delta>0$. It has the same image under the linear map, so it is a second feasible vector. $\square$

At a point with strictly positive contamination at every active source, $Z(x)$ is empty. Identification is then equivalent to real linear independence of the functions $g_sg_s^*$, or of the matrices $c_sc_s^{\mathsf T}$ for zero-frequency data. More generally, with $m$ and the cross-spectra fixed, the map from all admissible source rates to the excess spectrum is injective on its whole domain exactly when these functions are linearly independent.

Full column rank is not necessary at boundary points. If every active source is uncontaminated, $x$ is at every lower endpoint. A nonnegative nonzero vector cannot lie in either kernel: evaluation at frequency zero would give a nonnegative combination of nonzero positive semidefinite matrices equal to zero. Hence the all-uncontaminated source point is identified even if the corresponding frame is rank deficient.

The active-source feasible set is compact. For each $s$, select a receiver $t$ with $c_{t,s}>0$. Taking the corresponding diagonal entry of (SF5) gives

$$
m_s^{-1}\le x_s\le
\frac{C_{tt}-m_t}{c_{t,s}^2}.
$$

Both fibres are closed, so these coordinate bounds imply compactness. Isolated coordinates have been excluded from $S_+$ and need not satisfy such an upper bound in reciprocal-rate coordinates.

## 5.3. A sharp zero-frequency dimension bound

Let $q=|S_+|\ge1$ and $r=|T|\ge1$.

**Theorem ZF (sharp dimension bound).** At a point with strictly positive contamination on all active sources, zero-frequency identification requires

$$
q\le\frac{r(r+1)}2.
\tag{ZF1}
$$

The bound is sharp. For each $q$ satisfying (ZF1), there are strictly positive source-to-receiver cross-vectors for which all active source noise rates are identified. Independence holds outside a Lebesgue-null algebraic set in the space of unconstrained strictly positive cross-vectors.

*Proof.* The matrices $c_sc_s^{\mathsf T}$ belong to the real symmetric $r\times r$ matrix space, which has dimension $r(r+1)/2$. Proposition ID therefore proves necessity.

For sharpness, consider the vectors $e_i$, $1\le i\le r$, and $e_i+e_j$, $1\le i\lt j\le r$. Their outer products form a basis of the symmetric matrix space: the first group supplies the diagonal matrices, and each remaining product contributes one unique off-diagonal coordinate after diagonal subtraction. Every subset of these outer products is linearly independent. Choose any $q$ of the vectors, then add a sufficiently small positive constant to every coordinate. A nonzero minor remains nonzero, while all cross-vectors become strictly positive. Every receiver then has an incoming edge. Choosing positive source means, an interior vector $x$, and receiver means above their total cross-masses realizes the vectors as an admissible Hawkes model by Theorem SF.

Finally, the relevant minors are polynomial functions of the vector entries, and at least one such polynomial is not identically zero. Rank failure is contained in its zero set and therefore has Lebesgue measure zero. $\square$

The restriction to interior noise points is essential, as the boundary example following Proposition ID shows.

## 5.4. Full spectra remove the receiver-count bound

**Theorem FS (one receiver and arbitrarily many sources).** For every finite $q\ge1$, there is a two-layer model with $q$ active sources and one receiver in which the source contamination rates are identified by the full second-order spectrum. If $q>1$, the same model is not identified by zero-frequency information at interior noise points.

*Proof.* Choose pairwise distinct positive numbers $a_s$ and positive cross-masses $c_s$. Prescribe the observable source-to-receiver cross-kernels and cross-spectra as

$$
k_s(t)=c_sa_se^{-a_st}\mathbf1_{t\ge0},\qquad
g_s(\omega)=\frac{c_sa_s}{a_s+i\omega}.
$$

Put $b_s=a_s^2$ and $u=\omega^2$. Then

$$
|g_s(\omega)|^2=\frac{c_s^2b_s}{b_s+u}.
\tag{FS1}
$$

Suppose a real linear combination of the functions in (FS1) vanishes for $u\ge0$. Multiplication by $\prod_s(b_s+u)$ gives a polynomial identity. Evaluation at $u=-b_j$ leaves only the $j$th coefficient, multiplied by a nonzero constant. Thus every coefficient is zero.

In fact, any $q$ distinct nonnegative values $u_1,\ldots,u_q$ suffice. A linear combination vanishing at these values has, after multiplication by the common denominator, a numerator of degree at most $q-1$ with $q$ distinct roots. That numerator is identically zero, and the preceding evaluation argument again forces all coefficients to vanish. The sampling matrix is therefore nonsingular.

By Proposition ID, full-spectrum identification follows. At frequency zero, all outer products are the positive scalars $c_s^2$, so the map has rank one. For $q>1$, an interior point consequently has a nontrivial zero-frequency fibre. Admissibility follows by choosing an interior reciprocal-rate vector and a receiver mean larger than $\sum_sc_s$, as in Theorem SF. $\square$

These are population statements. Finite-frequency sufficiency assumes the exact observable spectral entries at those frequencies; it does not provide a finite-sample estimator or assert that a general unknown kernel belongs to an exponential family.

# 6. Arbitrarily severe spectral conditioning and its third-order resolution

The full spectrum can distinguish arbitrarily many source noise rates, but identification alone does not bound the inverse condition number. A family with coalescing kernel time scales exhibits every finite order of spectral deterioration. Ordinary integrated third cumulants resolve this deterioration without requiring the time scales to separate.

## 6.1. Sharp coalescence order

Fix $q\ge2$, $b>0$, and pairwise distinct real numbers $t_1,\ldots,t_q$. For sufficiently small $\varepsilon>0$, all $b_s=b+\varepsilon t_s$ are positive. In the one-receiver construction of Theorem FS, set $c_s=1$ and $a_s=\sqrt{b_s}$. Define

$$
(\mathcal L_\varepsilon z)(u)
=\sum_{s=1}^qz_s\frac{b+\varepsilon t_s}{b+\varepsilon t_s+u},
\qquad u\ge0.
$$

**Theorem CO (arbitrary-order spectral ill-conditioning).** For any fixed norm on $\mathbb R^q$,

$$
\inf_{\|z\|=1}\sup_{u\ge0}|(\mathcal L_\varepsilon z)(u)|
\asymp\varepsilon^{q-1},\qquad\varepsilon\downarrow0.
\tag{CO1}
$$

Thus the inverse condition number has sharp order $\varepsilon^{-(q-1)}$. The comparison constants may depend on $q$, $b$, the fixed numbers $t_s$, and the chosen norm.

*Proof: upper bound.* The $(q-1)\times q$ Vandermonde matrix with entries $t_s^k$, $0\le k\le q-2$, has rank $q-1$. Choose a unit vector $z$ in its kernel, so

$$
\sum_{s=1}^qz_st_s^k=0,\qquad 0\le k\le q-2.
$$

For $f(v,u)=v/(v+u)$, every derivative of fixed positive order in $v$ is bounded uniformly over $u\ge0$ and $v$ in a compact positive neighborhood of $b$. Taylor expansion at $b$ through order $q-2$ has a remainder bounded uniformly by a constant times $\varepsilon^{q-1}$. The displayed cancellations remove all earlier terms, proving

$$
\sup_{u\ge0}|(\mathcal L_\varepsilon z)(u)|
\le K\varepsilon^{q-1}.
$$

*Proof: lower bound.* Fix any $q$ distinct nonnegative test points $u_1,\ldots,u_q$. For an arbitrary vector $z$, put

$$
y_\ell=\sum_{s=1}^qz_s\frac{b_s}{b_s+u_\ell},\qquad
D(u)=\prod_{s=1}^q(u+b_s),\qquad
P(u)=\sum_{s=1}^qz_sb_s\prod_{k\ne s}(u+b_k).
$$

Then $\deg P\le q-1$ and $P(u_\ell)=y_\ell D(u_\ell)$. Lagrange interpolation at the fixed nodes implies

$$
|P(-b_s)|\le K\max_\ell|y_\ell|
$$

uniformly for small $\varepsilon$. The bound follows because the nodes remain fixed, the $b_s$ remain in a fixed compact positive interval, and all interpolation basis polynomials are bounded at $-b_s$. On the other hand,

$$
P(-b_s)
=z_sb_s\prod_{k\ne s}(b_k-b_s)
=z_sb_s\varepsilon^{q-1}\prod_{k\ne s}(t_k-t_s).
$$

Every fixed product on the right is nonzero, and the $b_s$ have a uniform positive lower bound. Equivalence of norms in $\mathbb R^q$ gives

$$
\|z\|\le K\varepsilon^{-(q-1)}\max_\ell|y_\ell|
\le K\varepsilon^{-(q-1)}
\sup_{u\ge0}|(\mathcal L_\varepsilon z)(u)|.
$$

Taking $\|z\|=1$ proves the lower bound and completes the proof. $\square$

These ill-conditioned directions are realized by genuine Hawkes models. Choose a reciprocal-rate vector $x^0$ in a fixed compact interior box above its coordinate lower bounds, and perturb it by a sufficiently small fixed multiple of the unit cancellation vector from the upper-bound proof. For each $\varepsilon$, keep all observed means, cross-spectra and receiver noise fixed. Theorem SF yields two valid models. Only the receiver excess spectrum changes, by order at most $\varepsilon^{q-1}$; all first-order and source-to-receiver second-order data remain identical. Every integrated outgoing cross-mass is one, and the kernel amplitudes remain bounded away from zero. The obstruction is therefore spectral coalescence, rather than vanishing interaction strength.

On a fixed compact positive reciprocal-rate box, the coordinate map $x_s\mapsto\eta_s=m_s-x_s^{-1}$ is bi-Lipschitz. The same deterioration therefore applies to recovery of the source noise rates. This conclusion concerns a second-order inverse problem. It does not give a lower bound for procedures using the complete event record, which also contains higher-order information.

## 6.2. Mixed third cumulants separate the source contributions

Let $K$ denote the ordinary integrated third cumulant tensor, with coincidence contributions included. In a two-layer network, for $s\in S_+$ and $t,u\in T$,

$$
K_{s,t,u}
=\nu_s\left(A_{ts}A_{us}+\mathbf1_{t=u}A_{ts}\right).
\tag{CO2}
$$

To verify (CO2), consider the Poisson cluster initiated by one source-$s$ immigrant. It contributes exactly one source-$s$ point. Its receiver counts are independent Poisson variables with means $A_{ts}$. The source immigration stream has rate $\nu_s=\mu_s$. Other source immigration streams, receiver immigration and every independent false-positive stream contribute zero to this mixed cumulant. The Poisson cluster cumulant identity therefore gives (CO2), including the additional diagonal term when $t=u$.

Combining (CO2) with $c_{t,s}=\nu_sA_{ts}$ yields

$$
K_{s,t,u}-\mathbf1_{t=u}C_{st}
=x_sc_{t,s}c_{u,s}.
\tag{CO3}
$$

For each active source select a receiver with $c_{t,s}>0$. Then

$$
x_s=\frac{K_{s,t,t}-C_{st}}{C_{st}^2}.
\tag{CO4}
$$

Thus the mixed third cumulants recover each source contribution separately, regardless of linear dependence among the second-order outer products. Together with the second-order counterexample and the arbitrary-DAG recovery theorem, this establishes the strict distinction between second-order spectral information and third-order integrated information.

In the family of Theorem CO, $c_{t,s}=1$ for every source, so (CO4) reduces to $x_s=K_{s,t,t}-1$. This formula is independent of all kernel time scales. Hence third-order recovery remains uniformly well-conditioned as $\varepsilon\downarrow0$, while the second-order inverse condition number diverges at order $\varepsilon^{-(q-1)}$. More generally, (CO4) is locally Lipschitz with constants independent of time-scale separation on compact sets of moments with $c_{t,s}$ bounded away from zero. This is an exact resolution of the spectral obstruction by a different information order.

# 7. Observable finite-window estimation and consistency

The population results in Sections 2–6 require only integrable kernels. This section adds a known support bound to construct estimators from one stationary record. It does not use an observed genealogical partition.

## 7.1. Exact third-order window identities

Assume every kernel is supported in $[0,\tau]$, with known $\tau>0$. Put $b=(d-1)\tau$ and $L=\max\{1,b\}$. Every immigrant cluster lies between its root time and $b$ time units later. For a block beginning at $t$, define

$$
X=Y([t+L,t+2L)),\qquad Z=Y([t,t+3L)).
\tag{E1}
$$

**Theorem E1 (observable unbiased cumulant signatures).** Exactly,

$$
\mathbb EX=Lm,\qquad
\operatorname{Cov}(X_i,Z_j)=LC_{ij},\qquad
\operatorname{cum}(X_i,Z_j,Z_k)=LK_{ijk}.
\tag{E2}
$$

For three independent copies $(X_a,Z_a)$, $a=1,2,3$, the statistic

$$
V_{ijk}=\frac{(X_{1i}-X_{2i})(Z_{1j}-Z_{2j})
 (Z_{1k}+Z_{2k}-2Z_{3k})}{2L}
\tag{E3}
$$

is unbiased for $K_{ijk}$, including repeated indices.

*Proof.* The cluster cumulant representation in Lemma G2 constructs a reduced ordinary third cumulant measure. Every contributing triple belongs to a single immigrant cluster, so each of the two other times is within $b$ of the first. If the first time is in the central interval of (E1), both other times are in the outer interval. Integration over their positions therefore captures the entire reduced cumulant measure; integration over the first time contributes $L$. This proves the third identity. The covariance identity is the same two-point argument, and the mean identity is stationarity. Diagonal coincidence masses are included throughout.

For (E3), center each of its three coordinate variables at its own expectation; the displayed differences are unchanged. After expansion and use of independence of the three copies, all terms vanish except the product of the three centered variables from copy 1 and the corresponding product from copy 2. Each expectation is the mixed third cumulant in (E2). Division by $2L$ proves the assertion. $\square$

Use windows starting at $5Lk$, and group them into disjoint triples. The outer intervals have length $3L$ and gaps $2L>b$. Their immigrant-origin windows are disjoint, so all pairs $(X_k,Z_k)$ are independent. For $n=\lfloor T/(15L)\rfloor\ge1$, the $3n$ windows fit inside $[0,T]$. On the same triples, use the mean statistic $(X_1+X_2+X_3)/(3L)$ and the symmetric covariance statistic

$$
U_{ij}=\frac{(X_{1i}-X_{2i})(Z_{1j}-Z_{2j})
 +(Z_{1i}-Z_{2i})(X_{1j}-X_{2j})}{4L}.
\tag{E4}
$$

Averaging gives unbiased $\widehat m,\widehat C,\widehat K$. The third tensor can be symmetrized over its three indices without changing its expectation or the variance order.

**Proposition E2 (uniform signature mean-square bound).** Fix $d,\tau,a,M$, where $a>0$. Over models with $\nu_i\ge a$ and $\|C\|_{\mathrm{op}}\le M$, there is a finite constant $B$, depending only on these fixed quantities, such that

$$
\mathbb E\left[
 \|\widehat m-m\|_2^2+\|\widehat C-C\|_F^2+
 \|\widehat K-K\|_F^2\right]\le B/n.
\tag{E5}
$$

*Proof.* Since $C_{ii}\ge\nu_jR_{ij}^2$ and $0\le A_{ij}\le R_{ij}$, each edge is at most $\sqrt{M/a}$. Also $\nu_i\le m_i\le C_{ii}\le M$, so immigrant and observation-noise rates are bounded. A finite-depth scalar Poisson branching process whose offspring mean bounds $d\sqrt{M/a}$ dominates the total progeny through $d-1$ generations. It has a uniformly finite sixth moment. Counts in each fixed outer window are bounded by a finite-rate compound Poisson sum of these clusters from an origin interval of length $3L+b$, plus bounded-rate Poisson noise. Their sixth moments are uniformly bounded. Hölder's inequality bounds the second moments of (E3); the lower-degree mean and covariance scores satisfy the same bound. Independent averaging over triples gives a $1/n$ variance bound for every entry, and there are only finitely many entries. $\square$

For $T\ge30L$, (E5) is $O(T^{-1})$. No uniform bound on kernel height or smoothness is used. This is a rate for the observable signature. Near a disappearing edge, it does not imply the same rate for all unweighted latent or noise parameters.

## 7.2. A consistent inverse without treating exact equalities as an empirical algorithm

The source test in Lemma G4 uses an exact population equality. Applying it verbatim to an empirical covariance matrix is not justified. A separate minimum-distance construction establishes statistical estimability.

Let $\Theta$ be the compact union of all labelled acyclic nonnegative matrices with entries at most $B_A$, immigrant rates in $[a,B_\mu]$, and noise rates in $[0,B_\eta]$, for fixed positive bounds. For $\theta=(A,\mu,\eta)$ write $\nu=(I-A)^{-1}\mu$ and let $\mathcal S(\theta)=(m,C,K)$. This is a continuous finite-dimensional map, since the resolvent is the finite polynomial $I+A+\cdots+A^{d-1}$. Define

$$
\mathcal G(\theta)=
\left(A,\ A\operatorname{diag}(\nu),\ b=\mu+\eta\right).
\tag{E6}
$$

**Theorem E3 (consistent identifiable structure).** With bounded kernel support, a measurable minimum-distance estimator over $\Theta$ is uniformly mean-square consistent for $\mathcal G$. Here uniformity is over all Hawkes models with $(A,\mu,\eta)\in\Theta$ and kernels supported in the same $[0,\tau]$ with integrals $A$; the finite-record law may also depend on the kernel shapes. At each fixed true model it is strongly consistent for $\mathcal G$ and for every true active parent's $\nu_j,\mu_j,\eta_j$. The theorem does not estimate the separate sink immigration/noise split.

*Proof.* The global identification theorem implies that $\mathcal G$ is constant on each fibre of $\mathcal S$. Every nonzero column of $A$ has identified $\nu_j$; zero columns annul the remaining unknown latent rates. Also $b=m-A\nu$, so $b$ is identified at every coordinate. Compactness implies that

$$
\omega(\delta)=\sup\{\|\mathcal G(\theta)-\mathcal G(\theta')\|:
 \theta,\theta'\in\Theta,\
 \|\mathcal S(\theta)-\mathcal S(\theta')\|\le\delta\}
\longrightarrow0\quad(\delta\downarrow0).
\tag{E7}
$$

Indeed, otherwise a sequence of counterexamples has convergent parameter subsequences with identical limiting signatures but different limiting values of the continuous map $\mathcal G$, contradicting fibre constancy.

Every point of $\Theta$ is realizable by choosing $h_{ij}(t)=(A_{ij}/\tau)\mathbf1_{[0,\tau]}(t)$. Choose a fixed countable dense sequence $(\theta_r)$ in $\Theta$. Given the block signature estimator, choose the first $r$ whose distance to it is at most $1/n$ above the infimum over that sequence. The selection is measurable. Continuity, density, and the triangle inequality give

$$
\|\mathcal S(\widehat\theta)-\mathcal S(\theta)\|
\le2\|\widehat{\mathcal S}-\mathcal S(\theta)\|+1/n.
\tag{E8}
$$

Uniform sixth-moment bounds hold on this compact class, so Proposition E2 applies with a sufficiently large covariance bound. For fixed $\delta>0$, boundedness of $\mathcal G$, (E7), (E8), and Markov's inequality yield

$$
\sup_\theta\mathbb E\|\mathcal G(\widehat\theta)-\mathcal G(\theta)\|^2
\le \omega(\delta)^2+O((n\delta^2)^{-1})
\tag{E9}
$$

for sufficiently large $n$. First let $n\to\infty$ and then $\delta\downarrow0$. This proves uniform mean-square consistency. The independent block scores have finite first moments, so the strong law gives fixed-model signature convergence. Equations (E7)–(E8) then give strong convergence of $\mathcal G$.

For a true active parent $j$, choose $i$ with $A_{ij}>0$. Eventually the corresponding estimated entry is positive, and

$$
\nu_j=\frac{[A\operatorname{diag}(\nu)]_{ij}}{A_{ij}}
\tag{E10}
$$

is a continuous ratio at that true parameter. Thus $\widehat\nu_j\to\nu_j$, $\widehat\eta_j=\widehat m_j-\widehat\nu_j\to\eta_j$, and $\widehat\mu_j=\widehat b_j-\widehat\eta_j\to\mu_j$. Here $\widehat m$ in the latter expression may be the fitted model mean; either version converges. $\square$

The construction proves existence, not a polynomial-time empirical optimization algorithm. The modulus in (E7) is not an explicit recovery rate. Unweighted noise coordinates cease to be identifiable when their outgoing column vanishes, so global uniform continuity of those coordinates would be false without additional separation assumptions.

# 8. Several known contamination profiles

The arbitrary-coordinate recovery theorem also settles contamination parametrizations with several known spatial profiles. The resulting parameter classification is an application of that theorem and elementary linear algebra; no further identification mechanism is needed.

Let $V\in[0,\infty)^{d\times p}$ be known and suppose

$$
\eta=V\theta,\qquad\theta\in[0,\infty)^p.
$$

Return to an arbitrary finite DAG. Let

$$
U=\{j:A_{:,j}\ne0\},\qquad S=[d]\setminus U
$$

be the active-coordinate set and the sink set, respectively; isolated vertices are included in $S$. The third-order recovery theorem determines $A$, $\nu_U$ and $\eta_U$. For each sink define

$$
b_s=m_s-\sum_{j\in U}A_{sj}\nu_j>0.
\tag{MP1}
$$

This is the identifiable sum $\mu_s+\eta_s$.

**Theorem MP (complete multi-profile amplitude fibre).** The set of all admissible amplitude vectors producing the same signature $(m,C,K)$ is exactly

$$
\mathcal P=
\left\{\theta\in[0,\infty)^p:
V_U\theta=\eta_U,\quad V_S\theta\lt b_S\right\},
\tag{MP2}
$$

where the sink inequalities are coordinatewise and strict. If the full second-order spectrum is also supplied, the kernels are fixed by the kernel-recovery theorem, and every amplitude vector in (MP2), with the corresponding baselines, produces the same full observation law. Without that spectrum, (MP2) still gives the entire amplitude fibre, while kernel shapes with the recovered integral matrix need not be fixed.

*Proof.* Every model sharing $(m,C,K)$ has the same integral matrix and the same active noise coordinates by the third-order theorem. Therefore it must satisfy the equality in (MP2). Sink columns of $A$ vanish. For a candidate amplitude vector satisfying that equality, the sink latent and immigration rates are

$$
\nu_s=m_s-(V\theta)_s,\qquad
\mu_s=\nu_s-\sum_{j\in U}A_{sj}\nu_j
=b_s-(V\theta)_s.
$$

Strict positivity of $\mu_s$ is precisely the strict sink inequality. All active latent and immigration rates remain fixed: sink rates never enter another coordinate's incoming intensity, because sink columns vanish.

Conversely, every vector in (MP2) defines strictly positive baselines. Fix any kernel matrix realizing the recovered integral matrix and the supplied data. Altering only the sink immigration/noise splits preserves its observation law, by independent splitting of the sink Poisson immigration streams. Thus every allowed vector is realizable and no other vector is admissible. If the full spectrum is supplied, the recovered kernel matrix is unique almost everywhere, so this construction describes the full-law amplitude fibre. $\square$

For an admissible amplitude vector, let $Z(\theta)=\{k:\theta_k=0\}$.

**Corollary MP (interior rank and boundary-cone criteria).** The amplitude vector $\theta$ is pointwise identifiable if and only if

$$
\ker V_U\cap
\{z\in\mathbb R^p:z_k\ge0\text{ for every }k\in Z(\theta)\}
=\{0\}.
\tag{MP3}
$$

In particular, if every amplitude is strictly positive,

$$
\theta\text{ is identifiable}
\iff\operatorname{rank}(V_U)=p.
\tag{MP4}
$$

At such an interior point, the local fibre dimension is $p-\operatorname{rank}(V_U)$.

*Proof.* Another point in (MP2) supplies a nonzero vector in the intersection in (MP3). Conversely, suppose such a vector $z$ exists. Nonnegativity of the currently zero coordinates is preserved by $\theta+\delta z$ for $\delta>0$. The other coordinates have positive slack. Every sink inequality is strict, so for sufficiently small $\delta>0$ these finitely many inequalities also remain satisfied. This constructs a second feasible point. At an interior point there are no sign constraints, proving (MP4). In a sufficiently small neighborhood, the remaining strict inequalities are inactive, and the fibre is an open part of the affine space with direction $\ker V_U$, giving the dimension formula. $\square$

Boundary points require (MP3), rather than the rank condition alone. For example, $V_U=(1,1)$ and $\eta_U=0$ force $\theta=(0,0)$ uniquely, although the rank is one. For positive $\eta_U$, interior points on $\theta_1+\theta_2=\eta_U$ are not identified. A profile supported only on sinks supplies a nonnegative kernel direction and its unconstrained amplitude cannot be identified. Redundant profile parametrizations are also included: dependence among the columns of $V$ can prevent coefficient identification even when the physical noise vector is fixed.

The one-profile visibility criterion follows by taking $p=1$. A nonzero profile entry on an active coordinate identifies the amplitude; a profile supported entirely on sinks leaves it invisible. For several profiles, full column rank of $V_U$ also supplies the deterministic perturbation bound

$$
\|\theta-\theta'\|_2
\le\sigma_{\min}(V_U)^{-1}
\|\eta_U-\eta'_U\|_2.
\tag{MP5}
$$

This bound concerns a fixed active set. It does not assert uniform stable graph recovery across edges whose strengths tend to zero.

# 9. A second model: Poisson count DAGs with measurement error

Let $A\ge0$ be an unknown labelled acyclic matrix. In a topological order, generate nonnegative integer counts by independent reproduction:

$$
X_i=I_i+\sum_j\sum_{r=1}^{X_j}B_{ijr},\qquad
I_i\sim\operatorname{Pois}(\mu_i),\quad
B_{ijr}\sim\operatorname{Pois}(A_{ij}),
\tag{D1}
$$

where all displayed elementary variables are independent and $\mu_i>0$. An empty sum is zero; a zero edge uses identically zero offspring. Equivalently, conditional on all earlier coordinates,

$$
X_i\mid X_{\mathrm{earlier}}\sim
\operatorname{Pois}\left(\mu_i+\sum_jA_{ij}X_j\right).
\tag{D2}
$$

Observe $Y_i=X_i+E_i$ with independent $E_i\sim\operatorname{Pois}(\eta_i)$, where every $\eta_i\ge0$ is unknown. These are noisy counts, not event times.

**Theorem D1 (fixed-order identification of contaminated count DAGs).** The ordinary mean, covariance, and third cumulants of $Y$ determine $A$, all active-parent $\mu_j,\eta_j$, and each sink sum $\mu_j+\eta_j$. These quantities characterize the entire observation-law equivalence class within (D1). The deterministic inverse is exactly the source calibration and deletion algorithm of Sections 3–4. Second order is insufficient in general.

*Proof.* Label the Poisson immigrants in (D1) and independently reproduce each labelled individual down the finite DAG. Summing the descendants of all immigrants has the conditional law (D2), so this is a valid construction of the model. The total descendant-vector generating functions are the same $M_s$ as in Lemma G3. Consequently the log moment-generating function of $Y$ is

$$
\log\mathbb E e^{t^\mathsf TY}
=\sum_s\mu_s(M_s(t)-1)+\sum_s\eta_s(e^{t_s}-1).
\tag{D3}
$$

Differentiation through degree three gives exactly the signature in Lemma G3, now without a long-time normalization. Theorem G5, Lemma G6, and Theorem G7 apply verbatim to this algebra. At a sink, the conditional count is Poisson with mean $\mu_i+\sum_jA_{ij}X_j$; adding independent $\operatorname{Pois}(\eta_i)$ changes only its constant rate to $\mu_i+\eta_i$. The sink does not feed any other equation. Independent sink splitting therefore preserves the whole observation law, and equality of the first three moments already forces every other parameter to agree. The three-vertex construction in Section 4 gives the same means and covariance in (D1), but different third cumulants. $\square$

With independent replications of $Y$, the mean and covariance difference scores and (E3) apply with $X=Z=Y$ and $L=1$. They give unbiased signature estimators. Bounded finite-dimensional parameter classes have uniformly bounded sixth moments by finite-depth branching. The proof of Theorem E3 therefore gives the corresponding consistency result with the number of independent replications in place of observation time.

The identity-link Poisson and Poisson-thinning structural models themselves are prior [GCH26]; source overdispersion recognition is prior [PR15]. The extension here is unknown independent Poisson measurement error together with a fixed third-order unconditional inverse. General exogenous distributions, binomial thinning, latent confounders, and non-Poisson measurement errors are outside this corollary.

# 10. Scope and retained common-profile results

The full recovery theorem assumes a finite labelled DAG, nonnegative causal integrable Hawkes kernels, strictly positive immigrant rates, and independent coordinatewise homogeneous Poisson false positives. It allows zero contamination, zero edges, simultaneous sources, isolated nodes, multiple paths, and non-generic weights. The arithmetic inverse does not require edge separation, while Part I supplies sharp statistical error rates on the comparable weak-edge class and Appendix R retains a conservative larger-class bound. All coordinates are observed. Cycles, inhibition, missing event types, detection thinning, non-Poisson contamination, growing dimension, and a stable infinite-dimensional kernel inverse are not covered.

Part III reproduces the established one-profile theory with its exact mathematical scope. In that specialization $\eta=\lambda v$, with known $v\ge0$. It gives a determinant-based second-order inverse, a cross-graph noise condition number proportional to inverse visible energy, and a matching $\min\{1,(T\kappa^4)^{-1}\}$ full-record minimax risk on a normalized common-noise class. These are retained results, not new claims credited to the third-order continuation. The full-record lower bound has an independent experiment-comparison proof; the spectral coalescence result in Section 6 is not substituted for it. Labels in the retained part carry the prefix P to distinguish them from the current global theorems.

# Part III. Retained common-profile theory

This part records the one-profile results of [D26], including their complete proofs and original assumptions. The conclusions are retained for comparison and for their sharp full-record information bound; they are not attributed to the new third-order inverse. The local symbols in this part follow its stated model, with the noise vector constrained to $\eta=\lambda v$.

# P2. Model and elementary second-order facts

## P2.1. Assumptions and notation

**Definition P2.1 (observed acyclic Hawkes model).** Fix an integer $d\ge1$ and a known vector $v\in[0,\infty)^d\setminus\{0\}$. Write $V=\operatorname{diag}(v)$. The latent process $H=(H_1,\ldots,H_d)$ is the canonical stationary Poisson immigration-cluster version of a linear Hawkes process. Its immigration rates satisfy $\mu_i>0$, and its causal kernels satisfy $h_{ij}\in L^1(\mathbb R)$, $h_{ij}\ge0$ almost everywhere, and $h_{ij}(t)=0$ for $t\lt 0$. Put

$$
A_{ij}=\int_0^\infty h_{ij}(t)\,dt.
\tag{P2.1}
$$

An edge $j\to i$ is present precisely when $A_{ij}>0$. This labelled graph is assumed acyclic. We observe $Y_i=H_i+P_i$, where the $P_i$ are independent homogeneous Poisson processes of rates $\lambda v_i$, independent of $H$, and $\lambda\ge0$ is unknown. There is no thinning and no hidden process coordinate. Event types are observed; their Hawkes/Poisson origin and branching parentage are not.

In some simultaneous permutation of rows and columns, $A$ is strictly lower triangular. Thus $A^d=0$, and no upper bound smaller than one on an individual edge weight is required. The stationary intensity and observed mean rate are

$$
R_0=(I-A)^{-1}=\sum_{k=0}^{d-1}A^k,\qquad
\nu=R_0\mu>0,\qquad m=\nu+\lambda v.
\tag{P2.2}
$$

All identifiability statements compare models with the same labelled dimension and known vector $v$. Kernel equality means equality almost everywhere.

We use angular frequency $\omega$ and the normalization in which a Poisson process of rate $r$ has constant spectrum $r$. Define

$$
B(\omega)_{ij}=\int_0^\infty e^{-i\omega t}h_{ij}(t)\,dt,
\quad R(\omega)=(I-B(\omega))^{-1},
\quad D=\operatorname{diag}(\nu).
\tag{P2.3}
$$

The same topological ordering triangularizes every $B(\omega)$, because a nonnegative integrable kernel has integral zero exactly when it vanishes almost everywhere. Throughout, a matrix spectrum includes its off-diagonal complex entries.

**Lemma P2.2 (finite-generation stationarity).** The model in Definition P2.1 is well-defined, has finite mean on bounded intervals, and each immigrant has a cluster with at most $d-1$ generations of descendants. All moments of its total cluster size are finite. Its mean is (P2.2).

*Proof.* Each descendant follows a directed edge, and a directed path in a $d$-vertex acyclic graph has at most $d-1$ edges. The number of children of every type is Poisson with finite mean $A_{ij}$. Induction over the remaining graph depth gives finite moments of every order for total progeny. Independent Poisson immigration on the whole real line defines a stationary cluster process. For a bounded window $W$, integration over the location of an immigrant shows that the expected number of cluster points in $W$ is $|W|$ times the expected total progeny; summing types gives local finiteness almost surely. The generation means sum to $\sum_{k=0}^{d-1}A^k\mu$. For higher moments, if a cluster has $Z$ points and $N_C(W-t)$ of them lie in a shifted window, then $N_C(W-t)^p\le Z^{p-1}N_C(W-t)$ and integration in $t$ is at most $|W|Z^p$. Poisson integration therefore also gives finite count moments on bounded windows. $\square$

**Lemma P2.3 (spectral representation).** The reduced covariance measure is finite, its Fourier transform is continuous, and the observed Bartlett spectrum is

$$
F(\omega)=R(\omega)D R(\omega)^*+\lambda V.
\tag{P2.4}
$$

In particular, with $C=F(0)$,

$$
C=R_0 D R_0^\mathsf T+\lambda V,\qquad
\lim_{|\omega|\to\infty}F(\omega)=\operatorname{diag}(m).
\tag{P2.5}
$$

*Proof.* This is the usual Hawkes covariance identity [BM16, B25]. A finite-depth derivation suffices here. Let $M$ be the compensated Hawkes random measure. Different types have zero cross quadratic variation and the expected quadratic variation of type $i$ is $\nu_i\,dt$. The centered counting measure $X=dH-\nu\,dt$ satisfies $X=dM+h*X$. Iteration terminates after $d-1$ convolutions, so its transfer measure is $I\delta_0+h+\cdots+h^{*(d-1)}$. These matrix measures have finite total mass. Computing the covariance of deterministic integrals against $M$ yields the convolution of this transfer, $D\delta_0$, and the reflected transpose transfer. Fourier transformation gives $RDR^*$. Independent Poisson superposition adds $\lambda V$. Continuity follows from integrability. The Riemann-Lebesgue lemma gives $B(\omega)\to0$, proving the high-frequency limit. $\square$

Thus supplying the mean separately is convenient but redundant when the entire continuous spectrum is known. The zero-frequency matrix can also be interpreted as the long-window covariance rate; the finite covariance measure in Lemma P2.3 gives this by dominated convergence.

# P3. A determinant inequality for triangular response

**Lemma P3.1 (principal-minor domination).** Let $R$ be a complex matrix that is unit lower triangular after a simultaneous permutation, and let $D=\operatorname{diag}(D_1,\ldots,D_d)>0$. For every index set $I$, including the empty set,

$$
\det (RDR^*)_{II}\ge\prod_{i\in I}D_i.
\tag{P3.1}
$$

*Proof.* The statement is invariant under the simultaneous permutation. Cauchy-Binet applied to $R_{I,:}D^{1/2}$ gives

$$
\det (RDR^*)_{II}
=\sum_{J:\,|J|=|I|}|\det R_{I,J}|^2\prod_{j\in J}D_j.
\tag{P3.2}
$$

The $J=I$ term is $\prod_{i\in I}D_i$, since every principal submatrix of a unit triangular matrix has determinant one. Every other term is nonnegative. For $I=\varnothing$ both sides equal one. $\square$

**Theorem P3.2 (determinant increase and its exact first coefficient).** Under Lemma P3.1, let $V=\operatorname{diag}(v)$ with $v\ge0$, and put $B=I-R^{-1}$. Then

$$
G(c)=\det(RDR^*+cV)-\det(D+cV)
\tag{P3.3}
$$

has zero constant term and nonnegative coefficients as a polynomial in $c$. Its coefficient of $c$ is

$$
G'(0)=\det(D)\,\Gamma_V(B,D),\qquad
\Gamma_V(B,D)=\sum_{i,j}\frac{v_j|B_{ij}|^2}{D_i}.
\tag{P3.4}
$$

Consequently, for $c\ge0$,

$$
G(c)\ge c\det(D)\Gamma_V(B,D).
\tag{P3.5}
$$

Moreover, $\Gamma_V=0$ if and only if $RVR^*=V$, and in this case $G$ is the zero polynomial. If $\Gamma_V>0$, then $G(c)>0$ for every $c>0$.

*Proof.* For any matrix $Q$, diagonal perturbation expansion gives

$$
\det(Q+cV)=\sum_{I\subseteq[d]}c^{d-|I|}
\left(\prod_{j\notin I}v_j\right)\det Q_{II}.
\tag{P3.6}
$$

Lemma P3.1 proves coefficientwise nonnegativity after subtracting the expression with $Q=D$. The constant terms coincide since $\det R=1$. Jacobi's determinant derivative and $(RDR^*)^{-1}=(I-B)^*D^{-1}(I-B)$ give

$$
G'(0)=\det D\left\{
\operatorname{tr}[(I-B)^*D^{-1}(I-B)V]-\operatorname{tr}(D^{-1}V)
\right\}.
\tag{P3.7}
$$

The diagonal of $B$ is zero. The linear terms in $B$ in (P3.7) therefore vanish, and the quadratic term is exactly (P3.4). This also specifies the placement of the weight $v_j$: it weights the source column, not the receiving row.

If $\Gamma_V=0$, every column $B_{:,j}$ with $v_j>0$ vanishes. Hence $(I-B)e_j=e_j$ and $Re_j=e_j$ for those indices. This gives $RVR^*=V$ and $R(D+cV)R^*=RDR^*+cV$, so $G\equiv0$. Conversely, $RVR^*=V$ implies this last determinant identity for all $c$, hence $G'(0)=0$ and $\Gamma_V=0$. Finally (P3.5) and its strict version follow from the nonnegative coefficients. $\square$

Theorem P3.2 is a finite matrix statement. It does not require real or nonnegative entries of $R$. Its later graph interpretation uses nonnegative Hawkes kernels.

# P4. Complete identification and the invisible family

Define the observable polynomial and the parameter-free feasible interval

$$
P(s)=\det(C-sV)-\prod_{i=1}^d(m_i-sv_i),\qquad
J_m=\left[0,\min_{i:\,v_i>0}\frac{m_i}{v_i}\right).
\tag{P4.1}
$$

Its degree is at most $d-1$, since the degree-$d$ terms cancel. Define the weighted outgoing interaction energy

$$
E_v(A)=\sum_{i,j}v_j A_{ij}^2,\qquad
\Gamma_v(A,\nu)=\sum_{i,j}\frac{v_j A_{ij}^2}{\nu_i}.
\tag{P4.2}
$$

Since $A\ge0$, the conditions $Av\ne0$, $E_v(A)>0$, and $\Gamma_v(A,\nu)>0$ are equivalent. They mean that at least one type whose noise profile is positive has an outgoing edge. We call this the *visible* case.

**Theorem P4.1 (visible noise is the smallest root).** In Definition P2.1, if $Av\ne0$, then $P$ is not the zero polynomial. The noise amplitude $\lambda$ is its smallest nonnegative real root and belongs to $J_m$. For $0\le s\lt \lambda$,

$$
P(s)\ge(\lambda-s)\det(D)\Gamma_v(A,\nu)>0,
\qquad
P'(\lambda)=-\det(D)\Gamma_v(A,\nu)\lt 0.
\tag{P4.3}
$$

No other admissible acyclic Hawkes model with the same $m,C,v$ can have a different noise amplitude.

*Proof.* By (P2.5), $P(\lambda)=\det(R_0DR_0^\mathsf T)-\det D=0$. Positive latent rates imply $\lambda\in J_m$. Put $c=\lambda-s$ in Theorem P3.2. Since $m-sv=\nu+cv$, this gives the first assertion of (P4.3). Differentiation at $s=\lambda$ gives the second. In particular $P$ is nonzero and has no smaller nonnegative root.

For completeness, another admissible model could initially appear to be invisible. But its representation and Theorem P3.2 would then make the same observable polynomial identically zero, a contradiction. Every other admissible model is therefore visible, and its amplitude must also be the smallest nonnegative root of the same polynomial. $\square$

The theorem does not state that every root is an admissible model or that all larger roots are absent. The smallest-root prescription and subsequent reconstruction use exact population data.

**Theorem P4.2 (complete invisible family; full-law specialization of [I26]).** The following are equivalent: $Av=0$; $E_v(A)=0$; and the polynomial $P$ is identically zero. In this case every kernel and the vector

$$
\mu^0=(I-A)m=\mu+\lambda v
\tag{P4.4}
$$

are identifiable from the first- and second-order data. The full collection of admissible parameter pairs giving the same observation law, with this uniquely identified kernel matrix, is exactly

$$
0\le\lambda'\lt L_0,\qquad
\mu'=\mu^0-\lambda'v,\qquad
L_0=\min_{i:\,v_i>0}\frac{\mu^0_i}{v_i}.
\tag{P4.5}
$$

The upper endpoint is excluded because every immigration rate must be strictly positive. No visible model shares these first- and second-order data.

*Proof.* If $Av=0$, nonnegativity implies $h_{ij}=0$ almost everywhere for every source index $j$ with $v_j>0$. Therefore $R(\omega)e_j=e_j$ for every such index and every frequency. It follows that

$$
R(\omega)V R(\omega)^*=V,\qquad
F(\omega)=R(\omega)\operatorname{diag}(m)R(\omega)^*.
\tag{P4.6}
$$

At zero frequency Theorem P3.2 gives $P\equiv0$. Conversely, differentiation of $P$ at the true amplitude gives $P'(\lambda)=-\det D\,\Gamma_v(A,\nu)$, so $P\equiv0$ forces $Av=0$.

There is also a path-law argument. Added Poisson points enter only types with no outgoing effects. They can therefore be merged into those types' independent immigration streams without changing any descendants. The observed process is exactly a clean Hawkes process with the same kernels and immigration vector $\mu^0$. Setting $\lambda'=0$ gives a canonical representative. The reconstruction in Section P5, applied with innovation diagonal $\operatorname{diag}(m)$, identifies its integrated graph and all kernels. Positivity of $\mu'=\mu^0-\lambda'v$ is exactly (P4.5). Every value in this interval is realized by independent splitting of the sink immigration streams and hence has the same full law.

Any other model sharing that law shares the moments and has $P\equiv0$, so is invisible. Reconstruction with $\lambda'=0$ forces its kernels and $\mu^0$ to agree. Thus (P4.5) lists all possibilities. The nonzero-polynomial conclusion in Theorem P4.1 excludes a visible alias. $\square$

**Corollary P4.3 (positive profiles).** If $v_i>0$ for all $i$, every nonempty acyclic graph is completely identifiable from first and second order. The only exception for the noise/baseline split is the empty graph, whose observed components are independent Poisson processes. If $d=1$, the acyclicity assumption forces precisely this exception.

If the excluded profile $v=0$ were allowed, the physical noise would always be zero and $\lambda$ would be a redundant parameter with range $[0,\infty)$. No visibility or stability claim is intended for that redundant parametrization.

# P5. Recovering the graph and all kernels

**Lemma P5.1 (known-diagonal source recovery).** Suppose

$$
Q=(I-A)^{-1}D(I-A)^{-\mathsf T},
\tag{P5.1}
$$

where $D>0$ is known and $A$ is a labelled acyclic matrix with zero diagonal. Then $Q,D$ uniquely determine $A$. A source vertex is exactly an index satisfying $Q_{ii}=D_i$.

*Proof.* Write $R=(I-A)^{-1}$. Every diagonal entry of $R$ is one, so

$$
Q_{ii}=D_i+\sum_{j\ne i}|R_{ij}|^2D_j.
\tag{P5.2}
$$

Equality holds exactly when row $i$ of $R$ is $e_i^\mathsf T$. Multiplying this row identity by $I-A$ shows that row $i$ of $A$ is zero. Conversely, a zero row of $A$ is a zero row of every positive power, so gives this equality.

Choose any source $i$ and put $J=[d]\setminus\{i\}$. Its Schur complement is

$$
Q^{\rm new}=Q_{JJ}-Q_{Ji}Q_{iJ}/D_i
=R_{JJ}D_JR_{JJ}^\mathsf T,
\qquad R_{JJ}=(I-A_{JJ})^{-1}.
\tag{P5.3}
$$

Indeed $Q_{Ji}=D_iR_{Ji}$, and the source has no incoming edge, so removal of its index commutes with restriction of the inverse on the remaining indices. Repeating (P5.2)-(P5.3) finds a topological order. Every model with the same $Q,D$ must recognize the same available sources at each step. In the selected order, a unit lower triangular factor and a prescribed positive diagonal in (P5.1) are unique, by the usual elimination recursion. Hence $R$ and $A=I-R^{-1}$ are unique. Arbitrary choices among simultaneous sources do not change the labelled answer. $\square$

This lemma is an elementary version of the known-innovation-variance identification principle [PB14, LB14]. It does not require a Gaussian observation distribution or a faithfulness assumption.

**Theorem P5.2 (zero-frequency parameters and full-spectrum kernels).** In the visible case, $m,C$ uniquely determine $\lambda,A,\mu$. In the invisible case they determine $A,\mu^0$ and the interval (P4.5). In both cases the full continuous matrix spectrum determines every $L^1$ kernel almost everywhere.

*Proof.* In the visible case apply Theorem P4.1 and Lemma P5.1 to $Q=C-\lambda V$ and $D=\operatorname{diag}(m-\lambda v)$; then use $\mu=(I-A)(m-\lambda v)$. In the invisible case use the canonical value $\lambda=0$, $Q=C$, and $D=\operatorname{diag}(m)$.

Choose the recovered topological order. For every $\omega$, the matrix $F(\omega)-\lambda V$ has the unit lower triangular factorization $R(\omega)D R(\omega)^*$. Its diagonal factor equals this same known $D$. Sequential elimination therefore recovers $R(\omega)$ uniquely. Explicitly, for $i>j$,

$$
R_{ij}(\omega)=\frac{Q_{ij}(\omega)-\sum_{k\lt j}R_{ik}(\omega)D_k\overline{R_{jk}(\omega)}}{D_j},
\qquad R_{ii}(\omega)=1,
\tag{P5.4}
$$

where $Q(\omega)=F(\omega)-\lambda V$. Recover $B(\omega)=I-R(\omega)^{-1}$. The integrated support order is valid for all frequencies by nonnegativity of the kernels. Fourier uniqueness on $L^1(\mathbb R)$ identifies the kernels almost everywhere. If spectra were initially specified almost everywhere, their continuous versions agree everywhere, so the use of zero frequency remains valid. $\square$

The algorithm is a population construction. At noisy empirical moments, exact source equalities and exact determinant roots need not hold. Section P7 uses a separate minimum-distance estimator rather than silently applying these equalities to noisy input.

# P6. Sharp conditioning of the noise inverse

**Lemma P6.1 (determinant perturbation).** If $X,Z$ are positive semidefinite $d\times d$ matrices with operator norms at most $M$, then

$$
|\det X-\det Z|\le dM^{d-1}\|X-Z\|_{\rm op}.
\tag{P6.1}
$$

If vectors $x,z$ have entries in $[0,M]$, their coordinate products differ by at most $dM^{d-1}\|x-z\|_\infty$.

*Proof.* Along the segment between the matrices, all singular values are at most $M$. The derivative of determinant is the adjugate paired with the perturbation; the adjugate operator norm is at most $M^{d-1}$ and its trace pairing is at most $dM^{d-1}\|X-Z\|_{\rm op}$. Integrate over the segment. The product bound follows either by the same diagonal argument or telescoping one factor at a time. $\square$

**Theorem P6.2 (uniform noise inverse over different graphs).** Fix $d$, $v\ge0$, $a>0$, $M>0$, and $\kappa>0$. Consider any two visible models satisfying

$$
\nu_i\ge a,\qquad \|C\|_{\rm op}\le M,
\qquad E_v(A)\ge\kappa^2.
\tag{P6.2}
$$

Their graphs and topological orders may differ. Their noise amplitudes obey

$$
|\lambda_1-\lambda_2|
\le\frac{dM^d}{a^d\kappa^2}
\left(\|C_1-C_2\|_{\rm op}+\|m_1-m_2\|_\infty\right).
\tag{P6.3}
$$

*Proof.* Since $R_{ii}=1$, $C_{ii}\ge m_i\ge\nu_i$, so every observed and latent mean is at most $M$. Order the models so that $\lambda_1\le\lambda_2$ and put $c=\lambda_2-\lambda_1$. Evaluate the polynomial of model 2 at $\lambda_1$. Theorem P3.2 gives

$$
P_2(\lambda_1)\ge c\det(D_2)\Gamma_v(A_2,\nu_2)
\ge c a^d\kappa^2/M.
\tag{P6.4}
$$

For model 1, $P_1(\lambda_1)=0$. Both $C_i-\lambda_1V$ are positive definite and bounded above by $C_i$ in the semidefinite order. Their operator norms are therefore at most $M$. The entries of $m_i-\lambda_1v$ are positive and at most $M$. Applying Lemma P6.1 to the two parts of the polynomial bounds their difference by

$$
dM^{d-1}\left(\|C_1-C_2\|_{\rm op}+\|m_1-m_2\|_\infty\right).
\tag{P6.5}
$$

Combine (P6.4)-(P6.5). $\square$

Only a total weighted energy lower bound is used. An individual edge can be arbitrarily weak or can disappear, provided sufficient visible interaction remains elsewhere. This observation concerns $\lambda$ alone.

**Proposition P6.3 (sharp inverse-square amplification).** The power $\kappa^{-2}$ in a uniform deterministic inverse bound cannot be replaced by a smaller power, even if the complete matrix spectrum is given and the rates remain in a fixed compact positive range.

*Proof.* Let $d=2$, $v=(1,1)$ and $m=(4,4)$. Fix a nonnegative probability density $g$ on positive times. For $0\lt b\lt 1/4$ consider a first model with $\lambda=1$, $\nu=(3,3)$ and the single kernel $h_{21}=b g$. Its immigration vector is $(3,3-3b)$. For $0\lt \delta\le1$ define a second model by

$$
\lambda'=1+\delta,\qquad \nu'=(3-\delta,3-\delta),
\qquad h'_{21}=\frac{3b}{3-\delta}g.
\tag{P6.6}
$$

Its immigration vector is $(3-\delta,3-\delta-3b)>0$. All these rates are bounded above and below independently of $b$. Both observed means and both cross spectra agree exactly. The first diagonal spectrum is constantly four. The only difference is

$$
F'_{22}(\omega)-F_{22}(\omega)
=\frac{3\delta b^2}{3-\delta}|\widehat g(\omega)|^2.
\tag{P6.7}
$$

Since $|\widehat g|\le1$ and $\widehat g(0)=1$, the supremum operator norm discrepancy over all frequencies equals $3\delta b^2/(3-\delta)$. The noise difference is $\delta$, while both weighted energies are comparable to $b^2$. Taking $\delta=1$ and $b\downarrow0$ proves the claim. Taking small $\delta$ also gives the same local conditioning. $\square$

**Proposition P6.4 (graph recovery has a separate obstruction).** A uniform Lipschitz bound for the entire integrated adjacency matrix does not follow from Theorem P6.2, even if visible energy is bounded below.

*Proof.* Take known noise zero, latent diagonal $D=I_2$, and the two opposite-edge graphs $A=bE_{21}$ and $A'=bE_{12}$, $0\lt b\lt 1$. Their baselines are positive and both observed means are $(1,1)$. Their covariance matrices are

$$
\begin{pmatrix}1&b\\b&1+b^2\end{pmatrix},\qquad
\begin{pmatrix}1+b^2&b\\b&1\end{pmatrix}.
\tag{P6.8}
$$

The covariance discrepancy has order $b^2$ while the adjacency discrepancy has order $b$. Add the same independent two-node component with a fixed nonzero edge to both models and take a positive profile on all four types. Total visible energy then stays bounded away from zero. The first block still rules out a uniform Lipschitz bound for $A$. $\square$

This proposition is a zero-frequency graph-stability statement. It neither proves an optimal global Hölder theorem nor a lower bound for a full point-process statistical experiment.

# P7. Estimation from one finite-memory record

This section adds a known support bound. The preceding identification and deterministic inverse theorems do not need it.

**Assumption P7.1 (finite memory and a uniform parameter class).** Fix $d\ge2$, $v\ge0$ nonzero, $\tau>0$, $a>0$, $M>0$, and $\kappa>0$. All kernels are supported in $[0,\tau]$. In addition to (P6.2), require $\mu_i\ge a$ for all $i$. The class is assumed nonempty. Constants in this section may depend on $d,v,\tau,a,M$, but not on $T$, $\kappa$, the unknown graph, or the shapes of the kernels.

**Lemma P7.2 (bounded cluster span and independent windows).** Under Assumption P7.1, every immigrant cluster is contained in the interval from its immigration time to $b_0=(d-1)\tau$ time units later. Point-process observations on intervals separated by more than $b_0$ are independent. Counts on each fixed-length interval have uniformly bounded fourth moments over the class.

*Proof.* A descendant path has at most $d-1$ edges and each edge contributes at most $\tau$ delay. A window $W=[u,w]$ can therefore receive Hawkes events only from immigrants in $[u-b_0,w]$. Windows separated by more than $b_0$ use disjoint regions of the independently marked immigration Poisson processes; the observation Poisson processes also have independent increments.

For the uniform moment bound, $C_{ii}\ge\nu_j(R_0)_{ij}^2$ and $A_{ij}\le(R_0)_{ij}$ imply $A_{ij}\le\sqrt{M/a}$. Every event's total offspring count is stochastically bounded by a Poisson variable of mean $d\sqrt{M/a}$. A scalar branching process with that mean, stopped after generation $d-1$, has a finite fourth total-progeny moment depending only on these bounds. The total immigrant rate is at most $dM$, and the false-positive rate is at most $dM$. Counts on a fixed window are dominated by a finite-rate compound Poisson sum of those bounded-depth cluster sizes plus the noise count. This gives the stated fourth moment uniformly. No bound on the pointwise height or smoothness of the kernels is used. $\square$

**Lemma P7.3 (an unbiased finite-window zero-frequency identity).** Set $L=\max\{1,b_0\}$. For any $t$, let

$$
X=Y([t+L,t+2L)),\qquad Z=Y([t,t+3L)).
\tag{P7.1}
$$

Then

$$
\mathbb EX=Lm,\qquad \operatorname{Cov}(X,Z)=LC.
\tag{P7.2}
$$

*Proof.* Let $K_{ij}$ be the finite reduced covariance measure, including the same-type Poisson atom at zero. Independence in Lemma P7.2 gives support in $[-b_0,b_0]$. For a time $s$ in the central interval $[t+L,t+2L)$, the full support of its covariance lags lies inside $[t,t+3L)$. Thus integrating first over the surrounding interval yields $K_{ij}(\mathbb R)=C_{ij}$, and integration over the central interval gives $LC_{ij}$. Endpoints have no effect on the integral; the diagonal atom is included. Stationarity gives the mean formula. $\square$

The identity is exactly unbiased; it is not an asymptotic approximation by a long count window.

**Proposition P7.4 (moment estimates from independent block pairs).** For $n=\lfloor T/(10L)\rfloor\ge1$, form $2n$ windows at $t_k=5Lk$, $0\le k\lt 2n$, and obtain $(X_k,Z_k)$ from (P7.1). All these pairs are independent and identically distributed. For $0\le j\lt n$ put

$$
W_j=\frac{X_{2j}+X_{2j+1}}{2L},\qquad
U_j=\frac{\Delta X_j\Delta Z_j^\mathsf T+
\Delta Z_j\Delta X_j^\mathsf T}{4L},
\tag{P7.3}
$$

where $\Delta X_j=X_{2j}-X_{2j+1}$ and similarly for $Z$. Define $\widehat m=n^{-1}\sum_j W_j$ and $\widehat C=n^{-1}\sum_jU_j$. Then they are unbiased and

$$
\mathbb E\left[\|\widehat m-m\|_\infty^2+
\|\widehat C-C\|_{\rm op}^2\right]\le K/n
\tag{P7.4}
$$

for a constant $K$ as in Assumption P7.1.

*Proof.* The outer windows have length $3L$ and gaps $2L>b_0$. Lemma P7.2 gives independence. Independent identically distributed copies satisfy $\mathbb E[\Delta X\Delta Z^\mathsf T]=2\operatorname{Cov}(X,Z)=2LC$. Since $C=C^\mathsf T$, (P7.3) is unbiased. Its squared Frobenius norm is bounded by a constant times $\|\Delta X\|^2\|\Delta Z\|^2$, whose expectation is uniformly bounded by Cauchy-Schwarz and Lemma P7.2. Independence across pairs gives the $1/n$ variance bound entrywise; Frobenius and Euclidean bounds dominate the norms in (P7.4). Every required window lies in $[0,T]$. $\square$

**Theorem P7.5 (single-record noise-risk upper bound).** Under Assumption P7.1, there is a measurable estimator based only on the observed record on $[0,T]$ such that

$$
\sup \mathbb E(\widehat\lambda-\lambda)^2
\le K_1\min\left\{1,\frac{1}{T\kappa^4}\right\}.
\tag{P7.5}
$$

The supremum is over that class. The estimator need not know the graph or any kernel shape. Theorem P7.8 supplies a matching minimax lower bound on a normalized common-noise class.

*Proof.* Work with finite-dimensional triples $\theta=(A,\nu,\lambda)$ satisfying Assumption P7.1's moment and baseline inequalities. Acyclicity is a finite union of closed triangular support constraints. The bounds in Lemma P7.2 bound $A$; $\nu\in[a,M]^d$, and $\lambda\le M/\max_i v_i$. Consequently the triple set $\Theta$ is compact. Its moment map $\theta\mapsto(m_\theta,C_\theta)$ is continuous because $R_0$ is a finite matrix polynomial. Infinite-dimensional kernel compactness is unnecessary: the moment map depends only on these triples.

Fix a countable dense subset $(\theta_r)_{r\ge1}$ of $\Theta$. For $n\ge1$, take the first index $r$ whose distance

$$
\|\widehat C-C_{\theta_r}\|_{\rm op}
+\|\widehat m-m_{\theta_r}\|_\infty
\tag{P7.6}
$$

is at most $1/n$ above the infimum over this countable set. Such an index exists, is measurable, and gives a valid member of the class. Let $\widehat\lambda$ be its amplitude. With $e=\|\widehat C-C\|_{\rm op}+\|\widehat m-m\|_\infty$, density and the triangle inequality bound its moment discrepancy from the true parameter by $2e+1/n$. Theorem P6.2 and Proposition P7.4 give

$$
\mathbb E(\widehat\lambda-\lambda)^2
\le K_2\kappa^{-4}(n^{-1}+n^{-2}).
\tag{P7.7}
$$

Both amplitudes are also bounded by $M/\max_i v_i$, giving a constant bound. For $T\ge20L$, $n\ge T/(20L)$ and (P7.5) follows. For smaller $T$ use the estimator zero and enlarge $K_1$; the energy is itself uniformly bounded by the fixed model bounds, so this enlargement is independent of $\kappa$. $\square$

The construction is a statistical existence result over a compact finite-dimensional model set. It does not supply a polynomial-time finite-sample graph-search algorithm. The sharp deterministic example in Proposition P6.3 does not by itself prove a statistical lower bound for the full point-process experiment.

## P7.1. A matching lower bound for the complete event record

We now prove that the fourth-power loss of information can be intrinsic to the complete continuous-time observation, not only to a moment estimator. The lower bound is stated on a normalized subfamily of Assumption P7.1; it does not assert the same lower bound for every possible fixed noise profile.

Write $\operatorname{Pois}(b)$ for the Poisson distribution with mean $b$. The following elementary mixture estimate will be applied after enriching the observations with suitable noisy labels.

**Lemma P7.6 (latent-root Poisson-mixture information).** For $\varepsilon>0$, $t\ge0$, and $1/2\le\rho\le3/4$, put

$$
Q_{\rho,t,\varepsilon}
=(1-\rho)\operatorname{Pois}(\varepsilon)
+\rho\operatorname{Pois}(\varepsilon+t/\rho).
\tag{P7.8}
$$

For any $\rho,\rho'\in[1/2,3/4]$,

$$
\operatorname{KL}(Q_{\rho,t,\varepsilon},Q_{\rho',t,\varepsilon})
\le64(\rho-\rho')^2t^4\varepsilon^{-2}
\exp(4t^2/\varepsilon).
\tag{P7.9}
$$

*Proof.* Relative to $P_0=\operatorname{Pois}(\varepsilon)$, define

$$
L_b(k)=e^{-b}(1+b/\varepsilon)^k,
\qquad f_\rho=1-\rho+\rho L_{t/\rho}.
\tag{P7.10}
$$

The density $f_\rho$ is at least $1/4$. The Poisson generating function gives $\mathbb E_0[L_bL_c]=\exp(bc/\varepsilon)$. With $b=t/\rho$, differentiation yields

$$
\partial_\rho f_\rho=L_b-1-b\partial_bL_b,
\qquad
\mathbb E_0[(\partial_\rho f_\rho)^2]
=e^x(1-x+x^2)-1\le x^2e^x,
\quad x=b^2/\varepsilon.
\tag{P7.11}
$$

For clarity, $\mathbb E_0L_b=1$, $\mathbb E_0\partial_bL_b=0$, $\mathbb E_0[L_b\partial_bL_b]=(b/\varepsilon)e^x$, and $\mathbb E_0[(\partial_bL_b)^2]=(\varepsilon^{-1}+b^2\varepsilon^{-2})e^x$ prove the identity. The inequality follows from $(1-x)e^x\le1$ for $x\ge0$. All differentiations hold in $L^2(P_0)$ on the compact range of $\rho$: derivatives are a polynomial in $k$ times a fixed exponential in $k$, and a Poisson variable has every exponential moment.

By the fundamental theorem of calculus in this space and Cauchy-Schwarz,

$$
\chi^2(Q_{\rho,t,\varepsilon},Q_{\rho',t,\varepsilon})
\le4\mathbb E_0(f_\rho-f_{\rho'})^2
\le4(\rho-\rho')^2\sup_{\alpha\in[1/2,3/4]}
\mathbb E_0[(\partial_\alpha f_\alpha)^2].
\tag{P7.12}
$$

Since $b\le2t$, (P7.11) proves the right side of (P7.9). Finally $\operatorname{KL}\le\chi^2$ follows from $\log u\le u-1$. The case $t=0$ has identical laws and is included. $\square$

**Proposition P7.7 (full-record information bound).** For $0\lt\kappa\le1/4$ and $\lambda\in[1,2]$, consider a two-type model with $v=(1,1)$ and

$$
\nu_1=\nu_2=4-\lambda,\quad
\mu_1=4-\lambda,\quad \mu_2=4-\lambda-3\kappa,
\quad h_{21}(s)=\frac{3\kappa}{4-\lambda}\mathbf1_{[0,1)}(s),
\tag{P7.13}
$$

all other kernels being zero. If $\mathbb P_{\lambda,\kappa}^{T}$ denotes its complete observed event-record law on $[0,T)$, then an absolute constant $K$ satisfies

$$
\operatorname{KL}(\mathbb P_{\lambda,\kappa}^{T},
\mathbb P_{\lambda',\kappa}^{T})
\le K(T+2)(\lambda-\lambda')^2\kappa^4
\quad (T>0).
\tag{P7.14}
$$

*Proof.* The observed first type is a homogeneous Poisson process of rate four. Conditional on its points, their true-immigrant indicators are independent Bernoulli variables with probability $\rho=(4-\lambda)/4$. A true root produces Poisson offspring with intensity $(t/\rho)g$, where $t=3\kappa/4$ and $g=\mathbf1_{[0,1)}$. The second type additionally has independent Poisson background of rate $q=\mu_2+\lambda=4-3\kappa$, independent of $\lambda$.

Partition the observed roots into $I_k=[k,k+1)$, $k\in\mathbb Z$. Offspring of roots in $I_k$ lie in $J_k=[k,k+2)$. Independently for every $k$, put a Poisson background of rate $q/2$ on $J_k$. Exactly two such intervals cover almost every point of the line. The superposition of these independent backgrounds is therefore a homogeneous Poisson process of rate $q$, independent of the roots and all offspring. This constructs exactly the stationary joint observation law.

Consider the more informative experiment that reports, for each $k=-1,\ldots,\lceil T\rceil-1$, the root configuration in $I_k$ and the superposition of that block's offspring and background in $J_k$, with its block index. It does not report the Bernoulli indicators, the parents, or the offspring/background origin of any point. Different blocks are independent. Restricting the roots to $[0,T)$ and superposing and restricting the second-type blocks produces the original full record. No other root block can contribute to $[0,T)$, and both background contributions at every interior time are included. This restriction-and-superposition map is the same for all $\lambda$.

Every root block has $N\sim\operatorname{Poisson}(4)$, with conditional root positions uniform in its unit interval, and this marginal law is independent of $\lambda$. Fix $N=n\ge1$ and its root positions. Enrich the block observation once more: divide its background of rate $r=q/2$ on $J_k$ into $n$ independent streams of rate $r/n$, and superpose the $j$th background with the possible offspring of the $j$th root. Report these $n$ mixed streams with their root indices. Summing them recovers the preceding block observation. A root index labels a mixture with background; it does not reveal whether the root is true or whether any reported point is an offspring. Conditional on the roots these mixed streams are independent.

For one stream, on its root's unit-length offspring support the total count has law $Q_{\rho,t,\varepsilon}$ with $\varepsilon=r/n$. Given that count, the point positions are uniform and independent of $\rho$. Outside that support the stream is background alone and also independent of $\rho$. Its point-process relative entropy is therefore exactly the count-law relative entropy in Lemma P7.6. Additivity and data processing give the conditional block bound

$$
\operatorname{KL}(\text{block}_\rho,\text{block}_{\rho'}\mid\text{roots})
\le64(\rho-\rho')^2t^4\frac{n^3}{r^2}
\exp(4t^2n/r).
\tag{P7.15}
$$

When $n=0$ the block contains only parameter-independent background and its relative entropy is zero. Here $r\in[13/8,2]$, $t\le3/16$, and hence $4t^2/r\le9/104$. The Poisson exponential moment identity implies

$$
\mathbb E_{N\sim\operatorname{Poisson}(4)}[N^3e^{(9/104)N}]\lt\infty.
\tag{P7.16}
$$

Averaging (P7.15), using the conditional chain rule and $|\rho-\rho'|=|\lambda-\lambda'|/4$, bounds one joint block's relative entropy by $K(\lambda-\lambda')^2\kappa^4$. The extra background split may depend on the observed $n$, but its superposition always has the same rate $r$, so the comparison map is valid for every root configuration. Relative entropy adds over independent blocks. There are $\lceil T\rceil+1\le T+2$ blocks. Data processing under restriction and superposition proves (P7.14). $\square$

**Theorem P7.8 (sharp weak-interaction minimax rate).** Fix $d\ge2$. Let $\mathcal H_\kappa$ be the entire model class of Assumption P7.1 with $v=\mathbf1_d$, $\tau=1$, $a=1$, $M=6$, and $0\lt\kappa\le1/4$. For constants $0\lt c\le C\lt\infty$ depending only on $d$, the minimax risk based on the complete continuous-time event record satisfies, for every $T>0$,

$$
c\min\left\{1,\frac1{T\kappa^4}\right\}
\le\inf_{\widehat\lambda}\sup_{H\in\mathcal H_\kappa}
\mathbb E_H(\widehat\lambda-\lambda_H)^2
\le C\min\left\{1,\frac1{T\kappa^4}\right\}.
\tag{P7.17}
$$

The infimum is over all measurable estimators of the observed event times and types. The lower bound remains valid on a subfamily whose graph and normalized kernel shape are known; the edge amplitude is unknown. Thus higher-order or event-time procedures cannot uniformly improve the weak-interaction exponent, although the upper-bound estimator only needs estimated first- and second-order moments.

*Proof.* The upper bound is Theorem P7.5. For the lower bound use (P7.13). Its baseline and latent rates are at least one, its energy is $(3\kappa/(4-\lambda))^2\ge\kappa^2$, and its observed covariance matrix is

$$
C=\begin{pmatrix}
4&3\kappa\\
3\kappa&4+9\kappa^2/(4-\lambda)
\end{pmatrix}.
\tag{P7.18}
$$

Its operator norm is at most $4+3\kappa+9\kappa^2/(4-\lambda)\le161/32\lt6$. For $d>2$, add isolated coordinates with $\mu_i=\nu_i=4-\lambda$ and independent contamination of rate $\lambda$. Their observed processes are independent Poisson processes of rate four, so they add no relative entropy and leave the covariance bound intact. This embeds the family in $\mathcal H_\kappa$ for every $d\ge2$.

Compare $\lambda_0=1$ and $\lambda_1=1+\delta$, where

$$
\delta=\min\left\{1,\frac{\eta}{\sqrt{T+2}\,\kappa^2}\right\}
\tag{P7.19}
$$

and $0\lt\eta\le1$ is an absolute constant small enough that Proposition P7.7 makes the relative entropy at most $1/2$. Pinsker's inequality then gives total variation at most $1/2$. Given any estimator, choose the nearer of the two amplitudes as a test. On a wrong decision its squared error is at least $\delta^2/4$; the sum of the two error probabilities is at least one minus total variation. Its maximum risk is consequently at least $\delta^2/16$. Finally,

$$
(T+2)\kappa^4\le3\max\{1,T\kappa^4\},\qquad
\delta^2\ge\frac{\eta^2}{3}\min\{1,(T\kappa^4)^{-1}\},
\tag{P7.20}
$$

which proves the bound for all $T>0$, including short records. Every member of this family has the same labelled graph, normalized kernel shape, and observed mean, so providing that information does not invalidate the lower bound. The noise amplitude and the edge amplitude must still be inferred. $\square$

The distinction between Propositions P6.3 and P7.7 is essential. A small spectral discrepancy alone does not control the law of a point-process record. The mixture calculation above controls that full law after a genuinely more informative independent-block experiment; it is this step that turns the deterministic conditioning exponent into the minimax information limit.



# Appendix R. Retained quantitative sparse-signature inversion

Fix $d\ge2$, $\tau>0$, $a>0$ and $M<\infty$. Consider the stationary directed acyclic Hawkes model with nonnegative kernels supported in $[0,\tau]$, arbitrary unknown coordinatewise independent Poisson observation noise, immigrant rates at least $a$, and integrated covariance operator norm at most $M$. Let each nonzero integral $A_{ij}$ be at least $\kappa$, where $0<\kappa\le1$. Write $\nu=(I-A)^{-1}\mu$, $m=\nu+\eta$, and $R=(I-A)^{-1}$. An active vertex has a nonzero outgoing column of $A$. The identifiable vector consists of $A$, the active rates $(\nu_i,\mu_i,\eta_i)$, and the sink sums $\mu_i+\eta_i$, written as a fixed-dimension vector with zero padding for unused coordinates. The objective here is the integrated graph and those rates, without estimating kernel shapes.

## Result

There is a thresholded reconstruction using only $(m,C,(K_{sii})_{s\ne i})$ with the following uniform guarantees. Let the maximum entrywise absolute input error be $e$ and take $0<\kappa\le1$. If $e\le c\kappa^{2d}$, the algorithm finds a valid elimination order, selects exactly the active vertices, and makes error at most $L e\kappa^{-2(d-1)}$ in the identifiable vector. Constants depend on $(d,a,M)$. If additionally $e\le c'\kappa^{2(d-1)+1}$, thresholding the off-diagonal recovered edges at $\kappa/2$ recovers the exact directed support. In particular, the stronger sufficient condition $e\le c''\kappa^{2d}$ guarantees both. With independent-window moment estimates, clipping the returned identifiable coordinates to bounded intervals gives
\[
\sup E\|\widehat{\mathcal G}-\mathcal G\|_\infty^2
 \le C\min(1,T^{-1}\kappa^{-4d}),\qquad
\sup P(\widehat{\operatorname{supp}}(A)\ne\operatorname{supp}(A))
 \le C\min(1,T^{-1}\kappa^{-4d}).
\tag{R1}
\]
The weak-edge exponent is a sufficient upper bound. For each fixed separated class containing a nondegenerate interval of active noise rates with fixed latent graph and kernels, the $T^{-1}$ order cannot be improved even with the entire event record.

## Population operations

Let $P$ be the already deleted topological prefix and $J$ the remaining vertices. With removed active columns known, set
\[
D_{si}=\sum_{h\in P}\nu_hR_{sh}R_{ih},
\quad C^J=C_{JJ}-D,\quad
U^J_{i,h}=\sum_{\ell\in J}R_{\ell h}R_{i\ell}^2.
\]
Previously removed sinks contribute zero. A current source is characterized by $C^J_{ss}=m_s$, whereas at a nonsource the difference is at least $a\kappa^2$: a remaining direct parent $h$ contributes $\nu_hR_{sh}^2$ and $R_{sh}\ge A_{sh}$. The identity follows by deleting the earlier covariance contributions from $C=R\operatorname{diag}(\nu) R^\top+\operatorname{diag}(\eta)$. When $s$ is a source, $c_i=C^J_{si}=\nu_sR_{is}$ for $i\ne s$. A source is active exactly when some $c_i\ge a\kappa$. Indeed its outgoing edge targets have not yet been deleted, and a direct child has at least that much covariance.

For the repeated-index third moments define
\[
H_{si}=\sum_{h\in P}
 (2R_{sh}R_{ih}C_{ih}+R_{ih}^2C_{sh}-2\nu_hR_{sh}R_{ih}^2),\qquad
B_{si}=K_{sii}-H_{si}-\sum_{h\in P}\nu_hR_{sh}U^J_{i,h}.
\]
The previously derived repeated-index deletion identity gives
\[
B_{si}-c_i
 =\frac{c_i^2+2c_iD_{si}}{\nu_s}
   +\sum_{\ell\in J\setminus\{s,i\}}c_\ell R_{i\ell}^2 .
\tag{R2}
\]
The extra sum is nonnegative and vanishes at a minimal descendant $i$ in the remaining reachability order. This descendant is necessarily a direct child, so some maximizing ratio in (R2) uses $c_i\ge a\kappa$. For any nonempty subset of indices with that child and with $c_i>0$, the maximum of $(c_i^2+2c_iD_{si})/(B_{si}-c_i)$ therefore equals $\nu_s$. Once the rate is known the entire column is $R_{is}=c_i/\nu_s$ for $i\ne s$. The initial new residual row is $U^{J\setminus\{s\}}_{i,s}=(B_{si}-2R_{is}D_{si})/\nu_s-R_{is}^2$. Old residual entries subtract $R_{sh}R_{is}^2$, and $D$ adds the known rank-one covariance term. These are the sparse population operations; the modification below sets their empirical thresholds and bounds the total error.

## Stability of the thresholded algorithm

At each step use the lexicographically first index with empirical $|C^J_{ss}-m_s|\le a\kappa^2/2$. Compute empirical $c_i$ and keep those with $\widehat c_i\ge a\kappa/2$ for calculating the maximal ratio. A source with an empty kept set is treated as a sink. A nonempty kept set gives an active source, and the estimated column is reconstructed with the entire vector of empirical $c_i$, including the indices omitted from the calibration maximum. No threshold on long-path reachability weights is needed.

For the induction fix the true elimination order along the choices actually made. All exact stored quantities are uniformly bounded. In particular $a\le\nu_i\le M$, $R_{ih}^2\le M/a$, and the dimension is fixed, so each finite polynomial in those entries is uniformly bounded. If the current input and previous state entries have combined maximum error $z$, the polynomial intermediates above have error at most $C_0 z$ on a fixed bounded neighborhood. For $C_0 z\le a\kappa^2/4$, the source test accepts exactly the genuine sources. Every empirically kept calibration index then has true $c_i\ge a\kappa/4$, and all true children with $c_i\ge a\kappa$ are kept. Hence the true maximum over this empirically chosen set equals $\nu_s$ and the empty-set decision is exact. For each kept index $q=B_{si}-c_i\ge a^2\kappa^2/(16M)$ by (R2). When $z\le c_0\kappa^2$, all empirical denominators are at least half that deterministic lower bound. Using true numerator $N$ and ratio $N/q\le\nu_s\le M$ yields the direct perturbation inequality
\[
\left|\frac{\widehat N}{\widehat q}-\frac{N}{q}\right|
\le \frac{|\widehat N-N|+M|\widehat q-q|}{|\widehat q|}
\le C_1 z\kappa^{-2}.
\]
The maximum is 1-Lipschitz in max norm. On reducing $c_0$ if necessary the fitted $\widehat\nu_s\ge a/2$, so the remaining divisions have bounded reciprocals and errors at most $C_2 z\kappa^{-2}$. At a sink the algorithm only restricts the previous matrices and makes no division. Thus a single nonsink update multiplies the current error bound by at most $L_0\kappa^{-2}$ and a sink update need not increase it.

There are at most $d-1$ nonsink updates. A uniform sufficient condition for entry into every step's admissible error neighborhood and a correct source test at the final step is $e\le c\kappa^{2d}$ with $c$ depending on $d,a,M$. Each fitted rate and the assembled triangular $R$ differ from the population values by at most $C e\kappa^{-2(d-1)}$. The inverse of a unit triangular matrix is the finite polynomial in its strictly triangular part, so obtaining $A=I-R^{-1}$ has the same error order. Active $\mu_i=\nu_i-\sum_h A_{ih}\nu_h$ and $\eta_i=m_i-\nu_i$ and sink sums $m_i-\sum_h A_{ih}\nu_h$ are likewise obtained with bounded derivative. The edge support condition follows from the minimum positive edge $\kappa$. Empirically the algorithm can return a bounded default if an eligibility or denominator test fails and clip numerical outputs to deterministic bounds. These changes leave the proved behavior on the good event, by taking a denominator test at half the known lower bound.

## Sampling and matching fixed-margin order

The earlier independent-window argument supplies unbiased estimates of each entry with squared error $O(1/T)$. To specify the needed inputs, each cluster has span at most $(d-1)\tau$. Take outer windows of length $3L$ with gaps $2L$ and central windows of length $L$, for $L>(d-1)\tau$. For each pair of vectors $X,Z$ of central and outer counts, $E X_i=Lm_i$, $\operatorname{Cov}(X_i,Z_j)=LC_{ij}$, and $\operatorname{cum}(X_s,Z_i,Z_i)=LK_{sii}$. All cluster points connected to a point in the central window lie within the outer window when computing these cumulant measures. With three independent copies the third score is
\[
(2L)^{-1}(X_{1s}-X_{2s})(Z_{1i}-Z_{2i})
            (Z_{1i}+Z_{2i}-2Z_{3i}),
\]
which is unbiased by centering and expanding. Along with the analogous two-copy covariance difference and the average central count, independent triples supply the estimates. Sixth moments of counts are uniformly bounded: the edge bound $\sqrt{M/a}$ yields a uniformly bounded total offspring mean and the depth is at most $d-1$. A finite-rate compound Poisson sum of these cluster sizes and bounded-rate noise dominates each fixed-window count. Therefore the squared max signature error has expectation $O(T^{-1})$, since only finitely many entries occur. Clipping the parameter output bounds its loss on the bad event $\{e>c\kappa^{2d}\}$. Markov's inequality for this event and the good-event stability give (R1), with constants enlarged for short records.

For a fixed class with a genuine active-noise parameter interval, restrict to two interior rates separated by $c/\sqrt T$ near a positive rate and keep all true kernels and latent rates fixed. Revealing the noise count process separately from the latent process can only increase statistical information. Its relative entropy on $[0,T]$ is $T[\eta_0\log(\eta_0/\eta_1)+\eta_1-\eta_0]$, bounded by a small constant at this separation. The usual two-point test yields the claimed $T^{-1}$ lower order for estimating the noise coordinate.

The separated algorithm extends the sparse population inverse to empirical data under arbitrary coordinatewise noise. It does not characterize a sharp exponent as $\kappa\downarrow0$ on this larger arbitrary-strength class. Part I resolves that question on the distinct comparable weak-edge class by using the full third tensor. Achab et al. match second and repeated-index third cumulants in the clean setting. Jovanović, Hertz and Rotter derive the general Hawkes cumulant formulas. The quantitative threshold and reconstruction use nonnegative acyclic reproduction and the noisy diagonal. [Achab et al.](https://proceedings.mlr.press/v70/achab17a.html) [Jovanović, Hertz and Rotter](https://doi.org/10.1103/PhysRevE.91.042802)


# References

[B25] A. Bonnet, F. Cheysson, M. Martinez Herrera and M. Sangnier (2025). *Spectral analysis for the inference of noisy Hawkes processes*. Scandinavian Journal of Statistics **52**(4), 2061-2109. DOI: [10.1111/sjos.70018](https://doi.org/10.1111/sjos.70018). Primary motivating source; see the introduction, Propositions 3 and 7, and Section 7.

[BM16] E. Bacry and J.-F. Muzy (2016). *First- and Second-Order Statistics Characterization of Hawkes Processes and Non-Parametric Estimation*. IEEE Transactions on Information Theory **62**(4), 2184-2202. DOI: [10.1109/TIT.2016.2533397](https://doi.org/10.1109/TIT.2016.2533397). Author preprint: [arXiv:1401.0903](https://arxiv.org/abs/1401.0903).

[PB14] J. Peters and P. Bühlmann (2014). *Identifiability of Gaussian structural equation models with equal error variances*. Biometrika **101**(1), 219-228. DOI: [10.1093/biomet/ast043](https://doi.org/10.1093/biomet/ast043).

[LB14] P.-L. Loh and P. Bühlmann (2014). *High-Dimensional Learning of Linear Causal Networks via Inverse Covariance Estimation*. Journal of Machine Learning Research **15**(88), 3065-3105. [Official paper page](https://jmlr.org/papers/v15/loh14a.html). See Corollary 8 and Theorem 9.

[M22] S. W. Mogensen (2022). *Equality constraints in linear Hawkes processes*. Proceedings of the First Conference on Causal Learning and Reasoning, Proceedings of Machine Learning Research **177**, 576-593. [Official paper page](https://proceedings.mlr.press/v177/mogensen22a.html). The Hawkes-to-SEM integrated-covariance reduction is prior work.

[Z17] K. Zhang, M. Gong, J. Ramsey, K. Batmanghelich, P. Spirtes and C. Glymour (2017). *Causal Discovery in the Presence of Measurement Error: Identifiability Conditions*. [arXiv:1706.03768](https://arxiv.org/abs/1706.03768); [author workshop PDF](https://www.causalai.net/causal-uai17/papers/9.pdf). The measurement-error and sink-merging mechanisms are prior work.

[T26] Y. Tang, C. Kresin, B. Baeumer and T. Wang (2026). *Spectral analysis of multivariate stationary Hawkes processes*. [arXiv:2604.10376v1](https://arxiv.org/html/2604.10376v1). The abstract, model, main theorem statements and discussion concern clean Hawkes spectral inference; this comparison is not a re-audit of all technical appendices.


[S26] J. Shin, J. Chung, S. Hwang and G. Park (2026; online 2025). *Discovering causal structures in corrupted data: frugality in anchored Gaussian DAG models*. Computational Statistics & Data Analysis **213**, 108267. DOI: [10.1016/j.csda.2025.108267](https://doi.org/10.1016/j.csda.2025.108267). Publisher abstract and official institutional metadata checked; full text unavailable for this comparison.

[I26] Collaborative multi-model research system (26 November 2026). *Hawkes Processes with Missed and Spurious Events: Identification, calibration, and nonparametric recovery*. Unpublished companion manuscript, version SHA-256 `b5af3ddd321da348d1a46d6dad3a72bd36740e26fd71c0803986d45f60232676`, Sections M.6, D.1, D.7, and E.2-E.3. The supplied text establishes the prior full-law results credited above; it has not undergone external peer review.

[HK18] P. Heinrich and J. Kahn (2018). *Strong identifiability and optimal minimax rates for finite mixture estimation*. The Annals of Statistics **46**(6A), 2844-2870. DOI: [10.1214/17-AOS1641](https://doi.org/10.1214/17-AOS1641). Technical comparison uses the author preprint [arXiv:1504.03506v1](https://arxiv.org/pdf/1504.03506), Section 2, under its earlier title *Minimax rates for finite mixture estimation*.

[HN16] N. Ho and X. Nguyen (2016). *Convergence rates of parameter estimation for some weakly identifiable finite mixtures*. The Annals of Statistics **44**(6), 2726-2755. DOI: [10.1214/16-AOS1444](https://doi.org/10.1214/16-AOS1444). [Author full text](https://dept.stat.lsa.umich.edu/~xuanlong/Papers/weak_ident_conv.pdf). The comparison concerns the weak-identifiability mechanism and lower-bound framework, not every result for every mixture family.

[A18] Massil Achab, Emmanuel Bacry, Stéphane Gaïffas, Iacopo Mastromatteo, and Jean-François Muzy. *Uncovering Causality from Multivariate Hawkes Integrated Cumulants*. Journal of Machine Learning Research **18**(192), 1–28, 2018. [Official article](https://jmlr.org/papers/v18/17-284.html); [official full text](https://jmlr.org/papers/volume18/17-284/17-284.pdf). An earlier version appeared in ICML 2017, Proceedings of Machine Learning Research **70**, 1–10: [official record](https://proceedings.mlr.press/v70/achab17a.html).

Access: the official JMLR full text was inspected, including equations (8)–(9), Theorem 3, and Appendix B; no DOI is supplied by the checked JMLR/PMLR records.

[JHR15] Stojan Jovanović, John Hertz, and Stefan Rotter. *Cumulants of Hawkes point processes*. Physical Review E **91**, 042802, 2015. DOI: [10.1103/PhysRevE.91.042802](https://doi.org/10.1103/PhysRevE.91.042802). Author version: [arXiv:1409.5353v2](https://arxiv.org/html/1409.5353v2).

Access: the author full text and arXiv journal/DOI metadata were inspected; the final APS typeset text was not separately compared line by line.

[PR15] Gunwoong Park and Garvesh Raskutti. *Learning Large-Scale Poisson DAG Models based on OverDispersion Scoring*. Advances in Neural Information Processing Systems **28**, 2015. [Official proceedings record](https://papers.nips.cc/paper_files/paper/2015/hash/fccb60fb512d13df5083790d64c4d5dd-Abstract.html); [official full text](https://proceedings.neurips.cc/paper_files/paper/2015/file/fccb60fb512d13df5083790d64c4d5dd-Paper.pdf).

Access: the official proceedings metadata and complete author-hosted PDF were inspected, especially Theorem 3.1 and the overdispersion construction; no DOI was verified.

[GCH26] Penggang Gao, Ming Cai, and Hisayuki Hara. *Causal DAG Identification for Count Data via Poisson Thinning Structural Equation Models*. arXiv:2609.06098v1, 5 September 2026. [Record](https://arxiv.org/abs/2609.06098); [author PDF](https://arxiv.org/pdf/2609.06098).

Access: the official 35-page PDF was downloaded and inspected at Definition 3, Proposition 10, Theorem 12, and the relevant proofs/discussion; no journal acceptance or journal DOI is asserted.

[U25] Virginie Loison, Guillaume Staerman, and Thomas Moreau. *UNHaP: Unmixing Noise from Hawkes Processes*. Proceedings of the 28th International Conference on Artificial Intelligence and Statistics, Proceedings of Machine Learning Research **258**, 1342–1350, 2025. [Official proceedings record](https://proceedings.mlr.press/v258/loison25a.html); [official full text](https://raw.githubusercontent.com/mlresearch/v258/main/assets/loison25a/loison25a.pdf).

Access: the formal AISTATS PDF including its appendices was downloaded and the observation model, inference procedure, and scope were inspected; the differently titled 2024 preprint was not substituted for the final version.

[JL26] Jiwon Jung and Kiseop Lee. *Common Signals, Spurious Cross-Excitation, and Identification in Multivariate Hawkes Processes*. arXiv:2610.19428v1, 14 October 2026. [Record](https://arxiv.org/abs/2610.19428); [author full text](https://arxiv.org/html/2610.19428v1).

Access: the official author HTML was inspected at the Cox-immigration model, Proposition 2, Theorem 3, and the local-versus-global limitations; this is a preprint, not a verified journal publication.

[K26] Conor Kresin, Yifu Tang, Boris Baeumer, and Ting Wang. *Orientation in Poisson Cluster Processes via Imaginary Bispectra*. arXiv:2605.13004v1, 13 May 2026. [Record](https://arxiv.org/abs/2605.13004); [author full text](https://arxiv.org/html/2605.13004v1).

Access: the official author HTML was inspected at the matched reversible comparison class, Theorems 2 and 5, and the third-order contrasts; no journal publication is asserted.

[T21] William Trouleau, Jalal Etesami, Matthias Grossglauser, Negar Kiyavash, and Patrick Thiran. *Cumulants of Hawkes Processes are Robust to Observation Noise*. Proceedings of the 38th International Conference on Machine Learning, Proceedings of Machine Learning Research **139**, 10444–10454, 2021. [Official record](https://proceedings.mlr.press/v139/trouleau21a.html); [official full text](https://proceedings.mlr.press/v139/trouleau21a/trouleau21a.pdf).

Access: the official full text was inspected at the independent timestamp-translation model and its cumulant invariance theorem; no result for added unlabelled Poisson events is attributed to that paper.

[A17] M. Achab, E. Bacry, S. Gaïffas, I. Mastromatteo and J.-F. Muzy (2017). *Uncovering Causality from Multivariate Hawkes Integrated Cumulants*. Proceedings of the 34th International Conference on Machine Learning, Proceedings of Machine Learning Research **70**, 1–10. [Official article and full text](https://proceedings.mlr.press/v70/achab17a.html). The expanded journal version [A18] is the principal technical comparison.

[D26] W. Wen (26 November 2026). *Self-calibration of Poisson contamination in acyclic Hawkes networks: Exact identification, sharp inverse conditioning, and the full-record minimax information limit*. Unpublished earlier manuscript, version SHA-256 `9fea27710dbb9eacaa57bb02e812df270322c4ec477d197206d6d5103299f622`. Part III reproduces its Sections 2–7 with prefixed labels. The present paper expands its known-profile setting to arbitrary coordinatewise Poisson contamination using third-order information.


[V26] W. Wen (26 November 2026). *Third-order self-calibration of contaminated Poisson branching DAGs: Global recovery, exact second-order fibres, and a minimal observable cumulant order*. Earlier manuscript, SHA-256 `ac3bef3ff0e6fc6a0fd821cb5f62099e86684c5dd6cf0e2762103edce1ce857a`. Its complete mathematical core is retained in Parts II and III.

[Q26] W. Wen (26 November 2026). *Quantitative thresholded inversion of the sparse noisy-Hawkes signature*. Earlier research note, SHA-256 `29d43f9299e74c5c148532324d762c0a6ff13a13a42dd2ecf7b5486a8aadb712`. Its conservative arbitrary-strength result and proof are retained in Appendix R.

[RS10] P. Reynaud-Bouret and S. Schbath (2010). *Adaptive estimation for Hawkes processes; application to genome analysis*. The Annals of Statistics **38**(5), 2781–2822. DOI: [10.1214/10-AOS806](https://doi.org/10.1214/10-AOS806). [Publisher reprint](https://arxiv.org/pdf/0903.2919). The technical comparison uses the full reprint, especially Section 6.

[HRR15] N. R. Hansen, P. Reynaud-Bouret and V. Rivoirard (2015). *Lasso and probabilistic inequalities for multivariate point processes*. Bernoulli **21**(1), 83–143. DOI: [10.3150/13-BEJ562](https://doi.org/10.3150/13-BEJ562). The comparison concerns its clean point-process oracle and concentration framework.

[L26] J. Linkerhägner, M. Bortolasi, L. Baldassari, M. V. de Hoop and I. Dokmanić (2026). *On Minimal Observation Time for Recovering Latent Hawkes Networks*. [arXiv:2605.08400v2](https://arxiv.org/abs/2605.08400v2), 17 November 2026. The model, observation scheme and main upper/lower theorems were inspected in the primary version; no unverified proceedings DOI is assigned.

[DK26] L. Davis and C. Kresin (2026). *Optimal Estimating Equations for Compact-Memory Hawkes Processes*. [arXiv:2606.22730v1](https://arxiv.org/abs/2606.22730v1). The comparison concerns the stated clean model and its identification/rank assumptions, not a claim for hidden Poisson contamination.

[HM26] M. Herrera-Marín (2026). *Minimax and adaptive inference for branching ratios under long memory*. [arXiv:2609.38267v1](https://arxiv.org/abs/2609.38267v1). The introduction, model and main-result overview were inspected. The detailed spectral relative-entropy argument was not independently audited for this comparison, and no journal acceptance is asserted.
