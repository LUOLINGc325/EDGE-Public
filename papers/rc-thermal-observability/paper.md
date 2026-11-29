---
title: "Topology determines thermal observability in calibrated passive RC networks"
author: "Collaborative multi-model research system"
date: "29 November 2026"
lang: en
---

# Abstract

A voltage record that satisfies the equilibrium fluctuation-dissipation relation need not certify the temperatures or heat flows inside an electrical network. We study this converse problem for a fixed, known resistor network with a positive capacitor from every physical node to an electrical reference, one independent classical Johnson noise source per resistor, and one observed voltage. The deterministic one-port realization is assumed observable. We prove a complete classification: the full one-port noise spectrum determines all reservoir temperatures if and only if the resistor graph, including the reference node, is a tree. If that graph contains a cycle, the same calibrated hardware and the same equilibrium one-port Gaussian process are compatible with every nonnegative reservoir entropy-production rate in the ideal classical model. The tree proof separates branch noise spectra using disjoint Dirichlet pole sets forced by observability; the cyclic proof combines an observation kernel with connected reservoir heat exchange. The exact spectrum is determined by any \(n\) distinct nonnegative squared frequencies for a network with \(n\) capacitive nodes, and this number of scalar linear data is necessary on observable trees. If the only grounding resistor is at the observed node, its temperature is already fixed by the zero-frequency noise; every internal cycle still permits the full entropy-production range with this bath held fixed. An explicit three-capacitor, four-resistor circuit attains the minimum state dimension and resistor count for such a fixed-local-bath ambiguity among simple graphs. The results concern exact data within the stated classical model, with no claim of stable inversion or experimental access to unbounded entropy production.

**Scope and status.** Electrical network theory and nonequilibrium statistical physics. This research manuscript presents analytic proofs in the model specified below. It has not undergone external peer review, and the literature assessment does not establish worldwide priority.

**Reading guide.** Section 2 fixes the physical circuit and measurement assumptions. Section 4 reduces equality of complete observations to one covariance column. Section 5 proves the cyclic nonidentifiability result using physical reservoir heat; Section 6 proves tree identifiability by separating branches. Sections 7 and 8 describe finite exact data, local temperature calibration and the smallest circuit realizing the ambiguity.

# 1. The converse question

Johnson noise is used to infer temperature from calibrated electrical measurements [1,2]. Circuit stochastic thermodynamics also gives a physical description of the heat exchanged by different resistor reservoirs [3,4]. These forward theories leave a distinct inverse question: if one calibrated port has exactly the fluctuations expected at equilibrium, must the entire network actually be at that temperature?

Partial observation can conceal nonequilibrium behavior. In linear Gaussian systems, scalar time-series reversibility alone is particularly weak [5]. We therefore impose more information than a lone uncalibrated record: the whole circuit, all its conductances and capacitances, and its deterministic response are fixed. We also exclude invisible deterministic modes. The unknowns are only the separate resistor temperatures, each tied to its own physical noise source. The quantity to infer is physical reservoir entropy production, rather than a time-reversal statistic of a reduced voltage process.

The answer in this model is exact and topological. A tree allows unique reconstruction. A resistor cycle permits a nonconstant temperature direction that remains invisible even to the complete noise spectrum. The latter direction is not a disconnected hidden subsystem: all deterministic modes remain observable, and every resistor individually contributes a nonzero amount to the observed variance.

The physical meaning of a circuit cycle in our result must be distinguished from the heat-current regularity criterion of Freitas, Delvenne and Esposito [3]. Their criterion concerns a graph after contractions of storage-element connections. Our classification concerns the original resistor graph while retaining a capacitor to ground at every physical node. The capacitor edges themselves form a normal spanning tree, making the resistor-twig block in their criterion empty. Thus both the resistor trees and resistor cycles considered here admit the finite local heat currents used below.

The exact observation requirement also has a finite description. A known \(n\)-state circuit needs only \(n\) exact spectral values at distinct squared frequencies to determine its whole spectrum. A further structural conclusion concerns a calibrated local thermometer: when the sole grounding resistor is at the measured node, its temperature is already determined by the observed DC spectrum. Fixing that bath therefore leaves the cyclic ambiguity intact. We give a minimal circuit realizing this stronger form of nonidentifiability.

The present question is formulated here from the established partial-observation and thermal-noise inverse problems. We do not attribute this exact tree/cycle conjecture to an earlier author.

# 2. Model, data and conventions

## 2.1 Fixed physical network

Let \(\mathcal G=(\{0,1,\ldots,n\},E)\) be a finite connected, undirected simple resistor graph, with \(n\geq1\) and \(m=|E|\). Node \(0\) is an electrical reference; it is not an additional thermal reservoir. Every node \(i\geq1\) has capacitance \(C_i>0\) to node \(0\). Set
\[
 C=\operatorname{diag}(C_1,\ldots,C_n).
\]
Every resistor edge \(e\) has a fixed conductance \(g_e>0\). Its reduced incidence vector is \(b_e=e_i-e_j\) for an internal edge \(ij\), or \(b_e=e_i\) for an edge \(0i\). Edge orientation is arbitrary and has no effect on any result. Define
\[
 G=\sum_{e\in E}g_e b_e b_e^{\mathsf T}.
 \tag{2.1}
\]
Connectedness to the reference implies \(G\succ0\): its quadratic form is the sum of positive conductances times squared voltage differences, with the reference potential set to zero.

The resistor reservoirs have separately maintained temperatures \(T_e>0\). Their classical current-noise sources are independent. For node voltages \(V\), the dynamics is
\[
 C\,dV=-GV\,dt+e_pu(t)\,dt+
 \sum_e b_e\sqrt{2k_{\mathrm B}g_eT_e}\,dW_e.
 \tag{2.2}
\]
The observed port is node \(p\), and \(u(t)\) is a deterministic injected-current probe. There is no steady electrical bias in the thermodynamic calculations. Conductances are assumed temperature-independent over the compared configurations. The capacitors are ideal, and no extra correlated noise sources are included.

The independent local Johnson sources are a model assumption, not a claim about all nanoscale conductors. Nonlocal source models and correlated electromotive forces have been considered separately [6]. Theorems about (2.2) do not cover those models.

## 2.2 Symmetric coordinates and observability

Use energy coordinates \(x=C^{1/2}V\) and put
\[
 H=C^{-1/2}GC^{-1/2},\qquad
 v_e=C^{-1/2}b_e,\qquad c=C^{-1/2}e_p.
 \tag{2.3}
\]
Then \(H=\sum_e g_ev_ev_e^{\mathsf T}\succ0\), the stored energy is \(|x|^2/2\), and the observed voltage is \(Y=c^{\mathsf T}x\). The drift is \(-H\).

Our deterministic observability assumption is
\[
 \operatorname{span}\{c,Hc,\ldots,H^{n-1}c\}=\mathbb R^n.
 \tag{2.4}
\]
For this symmetric realization it also gives controllability by current injection at the same port. Equivalently, \(H\) has no eigenvector orthogonal to \(c\). In particular its eigenvalues are simple.

The graph induced by the physical nodes \(1,\ldots,n\) must be connected. Otherwise \(H\) is block diagonal across its physical components and a component not containing \(p\) supplies an unobservable eigenvector. This implication will be used both for the tree argument and for reservoir heat exchange.

## 2.3 What is observed

The ideal data are the complete stationary Gaussian law of \(Y\), or equivalently its covariance function or two-sided noise spectrum, together with the deterministic response at the same port. The driving-point impedance is
\[
 Z_p(s)=e_p^{\mathsf T}(sC+G)^{-1}e_p
       =c^{\mathsf T}(sI+H)^{-1}c.
 \tag{2.5}
\]
It is independent of all \(T_e\). Deterministic forcing changes the mean response identically in every temperature configuration.

We compare configurations on the same circuit. We are not solving for an unknown graph or an unknown realization from an impedance measurement. Nor does observability assert good numerical conditioning.

Use the two-sided angular-frequency convention
\[
 \Phi_T(\omega)=\int_{-\infty}^{\infty}
       e^{-i\omega t}R_T(t)\,dt.
\]
The independent source model gives
\[
 \Phi_T(\omega)=2k_{\mathrm B}\sum_e g_eT_e
 \left|e_p^{\mathsf T}(i\omega C+G)^{-1}b_e\right|^2.
 \tag{2.6}
\]
In particular, the equilibrium fluctuation-dissipation relation is
\[
 \Phi_{T_0\mathbf1}(\omega)
       =2k_{\mathrm B}T_0\operatorname{Re}Z_p(i\omega).
 \tag{2.7}
\]
Indeed, if \(R=(i\omega C+G)^{-1}\), then
\(RGR^*=(R+R^*)/2\). Formula (2.7) follows from (2.1) and (2.6).

General formulas retain \(k_{\mathrm B}\) explicitly. The examples use unit conductance and capacitance scales and report heat and entropy rates divided by \(k_{\mathrm B}\). Restoring conductance and capacitance scales multiplies these rates by \(g_{\rm unit}/C_{\rm unit}\).

# 3. Main classification

**Theorem 3.1 (thermal observability).** Under (2.1)--(2.4):

1. If \(\mathcal G\) is a tree, the linear extension of (2.6) to signed temperature vectors is injective. Thus two positive temperature vectors giving the same stationary one-port noise spectrum are equal. In particular, if the observed spectrum equals the spectrum of the uniform temperature \(T_0>0\), every resistor has temperature \(T_0\).
2. If \(\mathcal G\) contains a cycle, there is a nonconstant vector \(\theta\) and a finite \(a_+>0\) such that
   \[
   T(a)=T_0\mathbf1+a\theta,\qquad 0\leq a\lt a_+,
   \tag{3.1}
   \]
   has all components positive and gives exactly the uniform-equilibrium one-port process and response. Its physical reservoir entropy-production rate is continuous, strictly increasing from zero, and diverges as \(a\uparrow a_+\). It therefore assumes every value in \([0,\infty)\).

The tree statement is injectivity for signed temperature differences; actual temperatures remain positive. The cyclic statement is a model-level unboundedness result. Its divergence involves a reservoir temperature tending to zero while the classical white-noise law is retained. It does not assert experimental unboundedness or validity at arbitrarily low temperature.

Connectedness gives \(m\geq n\), with equality precisely for a tree. Thus Theorem 3.1 is a necessary and sufficient classification of one-port equilibrium certification in this model.

## 3.1 Consequence for an inference rule

Suppose an inference procedure receives the exact calibrated circuit and exact equilibrium port data. For a resistor tree it can, in principle, identify the whole temperature vector. For a cyclic resistor graph it cannot assign a finite upper bound to reservoir entropy production that is valid over all positive temperature assignments of (2.2). Every deterministic probe at the same port leaves this ambiguity intact, since neither the transfer function nor the centered Gaussian noise law changes.

This statement concerns inference from the stated data. Additional thermometers, other ports, temperature-dependent component calibration, or explicit temperature bounds can change the problem.

# 4. A finite-dimensional observation map

Write the stationary covariance as \(k_{\mathrm B}S(T)\). The Lyapunov equation and its unique solution are
\[
 HS(T)+S(T)H=2Q(T),\qquad
 Q(T)=\sum_e g_eT_ev_ev_e^{\mathsf T},
 \tag{4.1}
\]
\[
 S(T)=2\int_0^\infty e^{-Ht}Q(T)e^{-Ht}\,dt.
 \tag{4.2}
\]
All integrals converge because \(H\succ0\). The map \(T\mapsto S(T)\) is linear on \(\mathbb R^m\), including signed arguments. At uniform temperature,
\[
 S(T_0\mathbf1)=T_0I.
 \tag{4.3}
\]
For \(t\geq0\),
\[
 R_T(t)=k_{\mathrm B}c^{\mathsf T}e^{-Ht}S(T)c.
 \tag{4.4}
\]

**Lemma 4.1 (complete observation reduction).** Two positive temperature vectors \(T,T'\) give the same one-port process if and only if
\[
 [S(T)-S(T')]c=0.
 \tag{4.5}
\]

**Proof.** The reverse direction follows from (4.4). For the forward direction, differentiate the identical covariance functions at \(t=0+\) for orders \(j=0,\ldots,n-1\). With \(w=[S(T)-S(T')]c\), this gives
\[
 c^{\mathsf T}H^jw=0
 \quad (j=0,\ldots,n-1).
\]
The span condition (2.4) forces \(w=0\). A centered stationary Gaussian process is determined by its covariance, so equality here is equality of all finite-dimensional distributions. The processes possess continuous versions; this also determines their law on continuous paths on each compact time interval. \(\square\)

Denote the temperature observation map by
\[
 \mathcal M:\mathbb R^m\longrightarrow\mathbb R^n,
 \qquad \mathcal M\theta=S(\theta)c.
 \tag{4.6}
\]
It has rank at most \(n\).

**Lemma 4.2 (signs of an invisible perturbation).** Every nonzero \(\theta\in\ker\mathcal M\) has both positive and negative entries and is not constant.

**Proof.** By (4.2),
\[
 c^{\mathsf T}S(\theta)c
 =\sum_e w_e\theta_e,\qquad
 w_e=2g_e\int_0^\infty
       (c^{\mathsf T}e^{-Ht}v_e)^2\,dt.
 \tag{4.7}
\]
Each \(w_e\) is strictly positive. If one were zero, continuity would make the integrand identically zero. Differentiating at zero and using (2.4) would imply \(v_e=0\), impossible for a resistor edge. Thus a nonzero vector in the kernel cannot have entries of one sign. Finally \(S(a\mathbf1)c=ac\), which is nonzero for \(a\neq0\). \(\square\)

If \(m>n\), rank-nullity supplies such a nonzero vector. Define
\[
 a_+=\min_{\theta_e\lt 0}\frac{T_0}{-\theta_e}.
 \tag{4.8}
\]
For \(0\leq a\lt a_+\), (3.1) is positive. At the endpoint at least one component vanishes, while at least one remains positive. Lemma 4.1 gives equality of all the port data throughout this interval. To finish the cyclic direction we need the physical, channel-resolved heat currents.

# 5. Physical reservoir heat exchange

The heat injected into the circuit by reservoir \(e\) has steady mean rate
\[
 P_e=k_{\mathrm B}g_e
       \left(T_e|v_e|^2-v_e^{\mathsf T}S(T)v_e\right).
 \tag{5.1}
\]
Its sign convention is positive for energy entering the circuit. One obtains this expression by the resistor's stochastic power, or by its separate drift and Itô noise correction in the energy equation. For this capacitor-star topology, these channels agree with the finite local heat currents of the RLC framework [3, Eqs. (63)--(65)]. This check is necessary: an arbitrary decomposition of a global energy balance would not by itself identify physical local heat.

Define
\[
 K_{ef}=2g_eg_f\int_0^\infty
     (v_e^{\mathsf T}e^{-Ht}v_f)^2\,dt.
 \tag{5.2}
\]
The coefficients are finite, symmetric and nonnegative.

**Lemma 5.1 (exchange representation).**
\[
 \sum_fK_{ef}=g_e|v_e|^2,\qquad
 P_e=k_{\mathrm B}\sum_fK_{ef}(T_e-T_f).
 \tag{5.3}
\]

**Proof.** Using \(\sum_fg_fv_fv_f^{\mathsf T}=H\),
\[
 \sum_fK_{ef}
 =2g_e\int_0^\infty
 v_e^{\mathsf T}e^{-Ht}He^{-Ht}v_e\,dt
 =g_e|v_e|^2.
\]
The last equality integrates the derivative of
\(v_e^{\mathsf T}e^{-2Ht}v_e\). Substituting (4.2) into (5.1) yields the second identity. \(\square\)

**Lemma 5.2 (connected reservoir exchange).** The graph with vertex set \(E\) and an edge \(ef\) whenever \(K_{ef}>0\) is connected.

**Proof.** If two distinct resistor edges share a physical node, their reduced incidence vectors have a nonzero \(C^{-1}\)-weighted inner product. Thus \(v_e^{\mathsf T}v_f\neq0\), and the integrand in (5.2) is nonzero at \(t=0\); hence \(K_{ef}>0\). The physical-node resistor graph is connected by (2.4). Its incident-edge chains, together with each grounding resistor attached to its physical endpoint, connect all resistor edges. No argument is based on sharing only node \(0\). \(\square\)

The physical entropy-production rate at steady state is
\[
 \sigma(T)=-\sum_e\frac{P_e}{T_e}
 =\frac{k_{\mathrm B}}2\sum_{e,f}K_{ef}
      \frac{(T_e-T_f)^2}{T_eT_f}.
 \tag{5.4}
\]
The energy balance is \(\sum_eP_e=0\).

**Corollary 5.3.** \(\sigma(T)\geq0\), with equality if and only if all \(T_e\) are equal.

**Proof.** Every summand in (5.4) is nonnegative, and its vanishing forces equality across each positive-\(K\) link. Lemma 5.2 connects all reservoirs. \(\square\)

For the invisible ray (3.1), each nonzero unordered-pair term in \(\sigma\) is a positive multiple of
\[
 f_{ef}(a)=\frac{a^2}
 {(T_0+a\theta_e)(T_0+a\theta_f)}.
\]
On \(a>0\) inside the positive-temperature interval,
\[
 f'_{ef}(a)=
 \frac{aT_0[2T_0+a(\theta_e+\theta_f)]}
 {(T_0+a\theta_e)^2(T_0+a\theta_f)^2}>0.
 \tag{5.5}
\]
The numerator bracket equals \(T_e(a)+T_f(a)>0\). At least one term is nonzero because \(\theta\) is nonconstant and the exchange graph is connected.

At \(a_+\), let \(Z\) be the nonempty set of reservoirs whose temperature tends to zero. It is a proper subset of \(E\). Connectedness supplies \(e\in Z\), \(f\notin Z\) with \(K_{ef}>0\). The corresponding term in (5.4) tends to infinity. Continuity, strict monotonicity and the intermediate value theorem prove Theorem 3.1(2).

This argument does not identify reservoir entropy production with the irreversibility of the full \(x\)-process or of its scalar projection. Multiple physical channels may have the same aggregate diffusion, and losing their identities changes the thermodynamic inference problem.

# 6. Why a tree is identifiable

The forward noise formula and a dimension count do not prove the tree direction. We prove it by eliminating the root branches.

A connected resistor tree on \(n+1\) vertices has \(n\) resistor edges. Since its physical-node subgraph is connected, it has exactly one grounding resistor. Root the physical tree at \(p\).

For induction, allow an additional known shunt conductance from the current root to ground, whose signed temperature increment is zero. It is the connection to the parent inherited during elimination. There is at most one original grounding resistor with an unknown increment; it can lie at the root, in a descendant branch, or be absent. The whole rooted system is assumed observable and grounded sufficiently to have positive definite drift. This induction class is broader than the original statement, but exactly covers its subproblems.

We seek to prove that a signed temperature increment producing zero root noise has every entry zero.

## 6.1 Branch noise referred to the root

Let \(j\) denote a child branch, \(q_j\) its attachment node and \(g_j\) the connecting conductance. Let \(C_j\) be its positive diagonal capacitance matrix. Let \(G_j\) be the principal conductance matrix with the root held at zero; it contains the shunt \(g_j\) at \(q_j\), and the original grounding resistor if that resistor belongs to this branch. Put
\[
 M_j(s)=sC_j+G_j,\quad
 Z_j(s)=e_{q_j}^{\mathsf T}M_j(s)^{-1}e_{q_j},\quad
 h_{jf}(s)=e_{q_j}^{\mathsf T}M_j(s)^{-1}b_f.
 \tag{6.1}
\]
Here \(f\) is an edge entirely inside the branch, including its possible original ground edge. The matrix \(G_j\) is positive definite: the branch is connected to the fixed root through \(g_j\).

Orient the connecting current noise to inject \(+\xi_j\) at the root and \(-\xi_j\) at \(q_j\). If \(\eta_j\) is the vector of all noise injections strictly inside the branch, elimination of its node voltages gives the effective root current noise
\[
 n_j(s)=(1-g_jZ_j(s))\xi_j(s)
       +g_je_{q_j}^{\mathsf T}M_j(s)^{-1}\eta_j(s).
 \tag{6.2}
\]
Different branches use disjoint independent sources.

For a signed temperature increment \(\theta\), its half-spectrum contribution, with \(k_{\mathrm B}\) suppressed, is the even real rational function
\[
\begin{split}
 F_j(s)={}&g_j\theta_j
       (1-g_jZ_j(s))(1-g_jZ_j(-s))\\
 &+g_j^2\sum_{f\text{ inside }j}
       g_f\theta_fh_{jf}(s)h_{jf}(-s).
\end{split}
 \tag{6.3}
\]
Physical frequencies use \(s=i\omega\), so the factors at \(-s\) are the complex conjugates. Because \(\theta\) is a difference, \(F_j\) need not be nonnegative.

If \(Z_{\rm root}\) is the total driving-point impedance, division of the signed voltage spectrum by
\(2k_{\mathrm B}Z_{\rm root}(s)Z_{\rm root}(-s)\) gives
\[
 F_{\rm total}(s)=g_0\theta_0+\sum_jF_j(s).
 \tag{6.4}
\]
The first term is present only when the original unknown ground resistor lies at the root. The known boundary shunt has zero signed noise. Division is justified on a nonempty imaginary-frequency interval where the impedance is finite and nonzero; the resulting equality extends as an identity of rational functions. The original one-port has positive real impedance at real frequencies, so such intervals exist.

## 6.2 Observability separates the branch poles

Let
\[
 H_j=C_j^{-1/2}G_jC_j^{-1/2},\qquad
 c_j=C_j^{-1/2}e_{q_j}.
\]

**Lemma 6.1 (rooted spectral separation).** If the full rooted tree realization is observable, each \((H_j,c_j)\) is observable and the spectra of distinct \(H_j\) are disjoint.

**Proof.** Suppose an eigenvector of \(H_j\) is orthogonal to \(c_j\). Pad it by zero at the root and in all other branches. The root coupling is a nonzero scalar multiple of \(c_j\), so this padded vector is a full-system eigenvector with zero root coordinate, contradicting observability.

Since \(H_j\) is symmetric, this condition makes its eigenvalues simple and its eigenvectors nonorthogonal to \(c_j\). If two branches shared an eigenvalue, take corresponding eigenvectors and choose nonzero scalar multiples so their contributions to the root row cancel. Padding their combination by zero elsewhere again gives a full eigenvector invisible at the root. \(\square\)

Every finite pole of \(F_j\) belongs to
\[
 \{-\lambda,\lambda:\lambda\in\operatorname{spec}(H_j)\}.
 \tag{6.5}
\]
All \(\lambda>0\), and Lemma 6.1 makes these allowed pole sets disjoint between branches. Cancellations internal to one branch are permitted.

If the observed signed spectrum is zero, (6.4) is the zero rational function. A pole belonging to one branch cannot be cancelled by another branch or by the constant ground term. Hence every \(F_j\) has no finite poles. Since \(M_j(s)^{-1}=O(1/s)\) at infinity, \(F_j\) is bounded there. A rational function with no finite poles and bounded infinity is constant.

## 6.3 The zero-frequency constants vanish

If branch \(j\) contains no original grounding resistor, then
\[
 G_j\mathbf1=g_je_{q_j}.
\]
Consequently
\[
 Z_j(0)=g_j^{-1},\qquad
 h_{jf}(0)=g_j^{-1}\mathbf1^{\mathsf T}b_f=0
\]
for each internal resistor \(f\). Formula (6.3) gives \(F_j(0)=0\); thus its constant is zero.

At most one child branch contains the original grounding resistor. If such a branch exists, there is no unknown direct ground term at the root. All other constants have vanished, so (6.4) forces this last constant to vanish. If instead the original ground resistor lies at the root, all child branches are floating and already have zero constants; (6.4) gives \(\theta_0=0\). If the original grounding resistor is absent in an induction subproblem, all branches are floating and the same argument applies without a ground term.

This is where the original resistor tree and its unique original grounding edge enter the proof. For a cyclic resistor graph, this unique-ground and independent-branch induction no longer applies.

## 6.4 The high-frequency limit removes one edge

For each branch, (6.3) has the limit
\[
 \lim_{|s|\to\infty}F_j(s)=g_j\theta_j.
 \tag{6.6}
\]
Since \(F_j\equiv0\), positivity of \(g_j\) gives \(\theta_j=0\). The connecting edge is now a known zero-increment shunt at \(q_j\). The remaining identity \(F_j=0\), after division by \(g_j^2\), is exactly zero output noise for the smaller subtree with dynamics \(G_j,C_j\), observed at \(q_j\).

Its observability was established in Lemma 6.1. There is no need to assume that adding an arbitrary shunt preserves observability: these are the actual principal branch matrices already covered by that lemma. The smaller problem lies in the induction class. At a leaf any remaining unknown grounding noise has a nonzero transfer coefficient and must vanish. Induction therefore removes every signed edge temperature, proving Theorem 3.1(1).

# 7. Exactly how many frequency data are sufficient

The full-spectrum formulation expresses a precise information contract. With calibrated hardware, it is equivalent to a finite number of ideal spectral measurements.

**Theorem 7.1 (finite-frequency determination).** For any network satisfying the model in Section 2.1, set
\[
 d(s)=\det(sC+G),\qquad
 q_e(s)=e_p^{\mathsf T}\operatorname{adj}(sC+G)b_e.
 \tag{7.1}
\]
There are real polynomials \(D\) and \(N_T\), with \(D\) known from the hardware, such that
\[
 \Phi_T(\omega)=2k_{\mathrm B}
       \frac{N_T(\omega^2)}{D(\omega^2)},\qquad
 \deg N_T\leq n-1,
 \tag{7.2}
\]
\[
 D(t)=\det(C)^2\prod_{j=1}^n(\lambda_j^2+t)>0
 \quad (t\geq0),
 \tag{7.3}
\]
where \(\lambda_j>0\) are the eigenvalues of \(H\), counted with multiplicity. The numerator \(N_T\) depends linearly on the temperature vector. Therefore the \(n\) exact values
\(\Phi_T(\sqrt{t_1}),\ldots,\Phi_T(\sqrt{t_n})\), at any distinct \(t_j\geq0\), uniquely determine the full spectrum. This part does not require observability.

For an observable resistor tree, the resulting \(n\)-sample linear map from its \(n\) temperatures is invertible. Fewer than \(n\) scalar linear functionals of the spectrum cannot identify every positive temperature vector on that tree.

**Proof.** Every entry of \(\operatorname{adj}(sC+G)\) is a real polynomial of degree at most \(n-1\). Substitution into (2.6) gives
\[
 \frac{\Phi_T(\omega)}{2k_{\mathrm B}}
  =\frac{\sum_e g_eT_e q_e(i\omega)q_e(-i\omega)}
              {d(i\omega)d(-i\omega)}.
 \tag{7.4}
\]
For real \(\omega\), each product in the numerator is real and even in \(\omega\). It is thus a real polynomial in \(t=\omega^2\), of degree at most \(n-1\). Their temperature-weighted sum defines \(N_T(t)\). Since
\[
 d(s)=\det(C)\det(sI+H),
\]
its product at \(\pm i\omega\) gives (7.3). No pole lies on the real-frequency axis.

Multiplying the observed values by \(D(t_j)/(2k_{\mathrm B})\) gives \(n\) values of a polynomial of degree at most \(n-1\). Lagrange interpolation uniquely recovers that polynomial, explicitly
\[
 N_T(t)=\sum_{j=1}^{n}
 \frac{D(t_j)\Phi_T(\sqrt{t_j})}{2k_{\mathrm B}}
 \prod_{\ell\ne j}\frac{t-t_\ell}{t_j-t_\ell}.
 \tag{7.5}
\]
This proves the spectrum claim, including cases where numerator and denominator have a common factor.

On an observable tree, Theorem 3.1 says that equality of whole spectra implies equality of the \(n\) temperatures. The \(n\)-sample map is therefore an injective linear map from \(\mathbb R^n\) to \(\mathbb R^n\), hence invertible. Conversely, \(r\lt n\) scalar linear functionals yield a linear map from \(\mathbb R^n\) to \(\mathbb R^r\) with a nonzero kernel. A sufficiently small signed displacement along that kernel from \(T_0\mathbf1\) preserves positivity and all \(r\) data. This proves the lower bound. \(\square\)

The lower bound applies to fixed linear data such as spectral values or prescribed linear spectral averages; it does not make a claim about arbitrary nonlinear encodings. It counts the data needed when all \(n\) tree-bath temperatures are unknown; independently supplied temperature calibrations can change that count. Frequencies \(\omega\) and \(-\omega\) count as the same datum. The theorem assumes a known denominator and exact values. It supplies neither a condition-number bound nor a reliable reconstruction procedure from finite noisy records. The additional observation of deterministic response supplies no temperature-dependent data because the hardware is fixed.

# 8. A calibrated local bath and the smallest circuit that can conceal heat

## 8.1 A general structural result with the local bath fixed

**Theorem 8.1 (sole ground bath at the observed node).** In addition to (2.1)--(2.4), suppose the unique resistor incident to node \(0\) is \(e_0=0p\), of conductance \(g_0\). Then
\[
 \Phi_T(0)=\frac{2k_{\mathrm B}T_{e_0}}{g_0}.
 \tag{8.1}
\]
Consequently any invisible temperature increment satisfies \(\theta_{e_0}=0\). If the internal resistor graph on \(1,\ldots,n\) is a tree, the full temperature vector is identifiable. If that internal graph contains a cycle, then even with the local bath independently fixed at \(T_{e_0}=T_0\), the exact uniform-equilibrium port process and response are compatible with every reservoir entropy-production rate in \([0,\infty)\) within the ideal model.

**Proof.** The unique-ground assumption gives
\[
 G\mathbf1=g_0e_p,
 \qquad e_p^{\mathsf T}G^{-1}=g_0^{-1}\mathbf1^{\mathsf T}.
 \tag{8.2}
\]
For every internal edge \(e\), \(\mathbf1^{\mathsf T}b_e=0\), so its transfer to the observed voltage at zero frequency is zero. The ground edge has transfer \(g_0^{-1}\). Formula (2.6) gives (8.1). The same identity applied to signed temperature increments shows that zero spectral increment entails \(\theta_{e_0}=0\).

The full resistor graph is a tree exactly when its internal graph is a tree. In the cyclic case, every invisible direction supplied by Theorem 3.1 already fixes the local bath, because it preserves the zero-frequency spectrum. The complete positive-temperature ray and its entropy range therefore obey the additional calibration. \(\square\)

This is stronger than a dimension count after adding a thermometer. In this geometry, the thermometer measures a quantity already determined by the port data. The claim holds for every choice of positive component values satisfying observability, and for every internally cyclic topology in this class. The position of the ground edge matters: (8.2) and (8.1) are not claimed when the sole grounding resistor is attached to a node other than \(p\).

## 8.2 Three capacitors and four resistors

**Proposition 8.2 (minimal fixed-local-bath example).** Set \(C=I\), observe node \(1\), and use the four resistor edges
\[
 g_{01}=1,\qquad g_{12}=1,\qquad
 g_{13}=2,\qquad g_{23}=1.
 \tag{8.3}
\]
The sole ground resistor is at the observed node. The conductance matrix is
\[
 G=\begin{pmatrix}
 4&-1&-2\\
 -1&2&-1\\
 -2&-1&3
 \end{pmatrix}.
 \tag{8.4}
\]
For \(T_0>0\) and
\[
 -\frac{2T_0}{7}\lt a\lt 2T_0,
 \tag{8.5}
\]
assign
\[
\begin{array}{c|cccc}
 e&01&12&13&23\\ \hline
 T_e&T_0&T_0-\tfrac12a&T_0+\tfrac14a&T_0+\tfrac72a.
\end{array}
 \tag{8.6}
\]
All temperatures are positive. Every member of this family has the same complete node-1 stationary noise law, deterministic response and ground-bath temperature as the uniform circuit at \(a=0\). With \(v=(0,1,-1)^{\mathsf T}\), its covariance divided by \(k_{\mathrm B}\) is
\[
 S(a)=T_0I+avv^{\mathsf T}.
 \tag{8.7}
\]
In edge order \((01,12,13,23)\), the heat rates are
\[
 \frac{1}{k_{\mathrm B}}(P_{01},P_{12},P_{13},P_{23})
       =(0,-2a,-a,3a),
 \tag{8.8}
\]
and the reservoir entropy-production rate is
\[
 \frac{\sigma(a)}{k_{\mathrm B}}
  =a\left[\frac{2}{T_0-a/2}
          +\frac{1}{T_0+a/4}
          -\frac{3}{T_0+7a/2}\right]
  =\frac{6a^2(a+30T_0)}
          {(2T_0-a)(a+4T_0)(7a+2T_0)}.
 \tag{8.9}
\]
On \(0\leq a\lt 2T_0\), this rate increases strictly from zero to infinity.

**Proof.** The leading principal minors of \(G\) are \(4,7,5\), and
\[
 \det[e_1,Ge_1,G^2e_1]=5.
 \tag{8.10}
\]
Thus the drift is positive definite and every deterministic mode is observable. The interval (8.5) is exactly the positivity interval for the four temperatures in (8.6). The eigenvalues of (8.7) are \(T_0,T_0,T_0+2a\), also positive on that interval.

The required Lyapunov identity follows from the exact matrix equality
\[
\begin{split}
 \frac{Gvv^{\mathsf T}+vv^{\mathsf T}G}{2}
 &=\begin{pmatrix}
 0&1/2&-1/2\\
 1/2&3&-7/2\\
 -1/2&-7/2&4
 \end{pmatrix}\\
 &=-\frac12 b_{12}b_{12}^{\mathsf T}
   +\frac12 b_{13}b_{13}^{\mathsf T}
   +\frac72 b_{23}b_{23}^{\mathsf T}.
\end{split}
 \tag{8.11}
\]
The coefficient of the middle source agrees with
\(g_{13}(T_{13}-T_0)/a=2/4=1/2\); the other coefficients follow directly from (8.6). Therefore
\[
 GS(a)+S(a)G
       =2\sum_e g_eT_e(a)b_eb_e^{\mathsf T}.
\]
Since \(v^{\mathsf T}e_1=0\), we have \(S(a)e_1=T_0e_1\). Lemma 4.1 proves equality of the complete port process, and the fixed hardware gives equality of response. Formula (5.1) gives (8.8). Their sum is zero, and \(-\sum_eP_e/T_e\) gives (8.9). The strict monotonicity and endpoint divergence follow from Section 5, or directly from (8.9). \(\square\)

An explicit spectral check uses the common denominator and four transfer numerators
\[
 d(s)=s^3+9s^2+20s+5,\qquad
 (q_{01},q_{12},q_{13},q_{23})
 =(s^2+5s+5,\ s(s+4),\ s(s+3),\ -s).
\]
Substitution into (7.4) gives the same spectrum for every allowed \(a\):
\[
 \Phi_{T(a)}(\omega)=
 \frac{2k_{\mathrm B}T_0(4\omega^4+50\omega^2+25)}
 {|d(i\omega)|^2}.
\]

At the finite-temperature assignment \(T_0=300\) K and \(a=60\) K, the four bath temperatures are \(300,270,315,510\) K. The normalized heat rates are \(0,-120,-60,180\), and \(\sigma/k_{\mathrm B}=302/1071\). With general common conductance and capacitance scales, each displayed rate is additionally multiplied by \(g_{\rm unit}/C_{\rm unit}\). This example exhibits nonzero hidden heat at strictly positive, finite temperatures; the endpoint limit is needed only for the model-level claim of an unbounded range. The numbers describe a model configuration, not experimental measurements.

## 8.3 Exact component minimum

**Proposition 8.3 (minimum state dimension and resistor count).** Within the simple-graph model of Section 2, suppose the observed node has a grounding resistor whose bath temperature is fixed. A nonuniform positive-temperature configuration with exactly the uniform-equilibrium port process requires at least three capacitive nodes and at least four resistors. Proposition 8.2 attains both bounds.

**Proof.** With one physical node, a connected simple graph contains only its ground resistor, leaving no unknown bath once this temperature is fixed. For two physical nodes, all acyclic graphs are identifiable by Theorem 3.1. The only cyclic simple graph is the triangle with two ground conductances \(g_1,g_2>0\) and an internal conductance \(g_c>0\). Observe node 1, with arbitrary positive capacitances \(C_1,C_2\).

Up to the common nonzero spectral denominator and the factor \(2k_{\mathrm B}\), a signed temperature perturbation has numerator
\[
\begin{split}
 &g_1\theta_1[(g_2+g_c)^2+\omega^2C_2^2]\\
 &\quad+g_2\theta_2g_c^2
       +g_c\theta_c[g_2^2+\omega^2C_2^2].
\end{split}
 \tag{8.12}
\]
This follows by inverting the two-by-two conductance-capacitance matrix; its first row is proportional to \((g_2+g_c+i\omega C_2,g_c)\). Fixing the observed bath gives \(\theta_1=0\). The coefficient of \(\omega^2\) then forces \(\theta_c=0\), and the constant coefficient forces \(\theta_2=0\). Thus at least three physical nodes are required.

Every connected resistor graph on \(n+1\) vertices has at least \(n\) edges. If it had at most three resistors, then \(n\leq3\). The cases \(n\leq2\) were just excluded; for \(n=3\), three edges make it a tree and Theorem 3.1 excludes ambiguity. At least four resistors are therefore required irrespective of the number of nodes. The construction in Proposition 8.2 supplies three capacitors and four resistors with the required properties. \(\square\)

The bounds concern the stated component class. Parallel independent-reservoir resistors, mutual capacitors, extra hidden storage elements and additional active components are outside that minimum claim. Appendix A provides an additional five-resistor construction, which illustrates a different covariance geometry with several grounding reservoirs.

# 9. Assumptions that change the result

Observability cannot simply be dropped. Take three physical nodes, unit capacitors, and unit resistor edges \(01,12,13\). Observe node 1. The antisymmetric leaf mode is invisible. The two leaf edges have identical voltage-to-port transfer magnitudes, so exchanging their temperatures leaves the observed spectrum unchanged. This resistor graph is a tree, but it violates (2.4).

The capacitance hypothesis is structural. Arbitrary mutual capacitances can destroy the branch-separation argument and place the problem in a different network class. The theorem is not claimed for general RLC networks, nonlinear devices, correlated noise sources, or temperature-dependent conductances.

A finite known temperature interval removes the unbounded entropy range. If every \(T_e\in[T_{\min},T_{\max}]\), with \(T_{\min}>0\) and \(r=T_{\max}/T_{\min}\), then
\[
 \sigma(T)\leq
 k_{\mathrm B}\sum_{e\lt f}K_{ef}(r+r^{-1}-2)
 \tag{9.1}
\]
follows from (5.4). This bound is not asserted sharp under the observed-data constraints. Invisible perturbations persist locally whenever the uniform temperature is strictly inside the allowed interval.

Exact identifiability does not yield a useful noise tolerance. Near a loss of observability, temperature inversion may be arbitrarily ill-conditioned. Theorem 7.1 also does not control the conditioning of polynomial interpolation. Quantitative error guarantees, optimal measurement frequencies and errors in component calibration require separate analysis. A finite number of exact frequency values is a mathematical information statement; estimating these values from a finite record remains a statistical problem.

The classical noise contract is essential to the unbounded entropy conclusion. The limit with a bath temperature approaching zero holds conductances and classical white-noise intensities in (2.2) fixed in form. Quantum corrections, reservoir maintenance and material changes can restrict physically accessible comparisons. Every finite member of the constructed family is a valid positive-temperature configuration of the stated mathematical model.

# 10. Relation to previous work

The forward physical noise and heat framework is established. Freitas, Delvenne and Esposito [3] derive stochastic and quantum thermodynamics for much more general driven RLC circuits. We use their classical local-heat setting in the capacitor-star subclass. The contribution proposed here is a converse certification theorem for fixed hardware, one accessible port and unknown channel temperatures, including a necessary and sufficient resistor-graph criterion.

Ciliberto and collaborators [4] study and measure heat exchange between different-temperature conductors coupled by electrical noise. That work provides an experimental physical precedent. The present network classification and exact inverse-data fibers address what a calibrated scalar record can determine; this manuscript supplies no experiment.

Lucente and collaborators [5] analyze limitations of irreversibility inference from incomplete linear-system information. Scalar Gaussian path reversibility is an existing obstruction. Here the deterministic hardware and all its modes are fixed and known, local fluctuation-dissipation noise channels are retained, and resistor topology determines whether the physical reservoir temperatures can nevertheless be recovered. The physical entropy rate is defined using those separate reservoirs.

Corbett and collaborators [7, Section 2] use controlled changes of selected resistor temperatures to obtain internal-power information for inverse conductance problems. Their continuum predecessor, DeGiovanni, Guevara Vasquez and Mauck [9], uses prescribed heating patterns and thermal current covariances to infer conductivity. In this manuscript conductances and capacitances are calibrated, temperatures are unknown, and the data come from one stationary operating condition. No individual heating intervention is available. The known forward covariance identities do not alone supply the tree injectivity or the cyclic entropy range proved here.

Recent author-uploaded work on equilibrium certification in general linear Langevin systems [8] addresses a nearby question under a contract involving calibrated aggregate noise and variable drift. The present comparison preserves the distinction between aggregate process noise and fixed resistor-resolved heat channels. The broad possibility that exact observed equilibrium data can conceal entropy production is prior work; the proposed increment is the topology classification in the physically restricted RC model.

The independent-local-source assumption deserves an explicit boundary in view of work on nonuniform-temperature Johnson noise [6]. The result is exact inside (2.2). Extending the classification to alternative microscopic source correlations would require a separate theorem.

The finite-frequency interpolation result follows from the known rational structure and the tree theorem. Its role is to specify the exact data requirement; it is not presented as a new general theorem of polynomial interpolation. The fixed-local-bath result and the three-capacitor, four-resistor resource minimum further sharpen the physical network contract. The bounded source search recorded with this project did not locate the exact tree/cycle theorem, but cannot certify worldwide novelty.

# 11. Reproduction and remaining scope

The local reproducibility material consists of `reproduction/code/verify_exact.py` and its recorded output `reproduction/results/exact.json`. A separate numerical implementation is included in the accompanying reproduction files. The exact script uses symbolic rational arithmetic to check both explicit circuit families, including their Lyapunov identities, unchanged observed covariance columns, zero complete rational spectral differences, controllability determinants, physical heat rates and entropy formulas. It also checks the two-node coefficient obstruction, a nonobservable-tree boundary example, the DC column of the four-resistor circuit, and the temperature-map determinant of a branching tree. That determinant is \(-238/22213\). These finite algebraic checks are distinct from the general induction proof.

With seed 341592 and 200 generated examples per size and class for \(n=2,\ldots,9\), the numerical script generated 1,600 resistor trees and 1,600 graphs obtained by adding one edge to a resistor tree. Its floating-point observability filter retained 1,573 trees and 1,575 cyclic graphs; the other 52 cases remain numerically unresolved for that filter. No retained tree violated the tested rank criterion. Every retained cyclic graph had a positive-temperature invisible perturbation with positive reservoir entropy production. The largest normalized observation residual was \(4.104\times10^{-14}\). These samples diagnose the implementation; they do not establish the universal theorem or certify exact observability of the sampled hardware.

The manuscript supplies written proofs and executable finite checks. It does not supply a Lean kernel proof or experimental validation. The universal statements rest on the analytic arguments in Sections 4–8, while the numerical checks cover only their explicitly stated finite samples.

# Appendix A. A five-resistor construction with multiple ground baths

This additional three-capacitor, five-resistor example has a diagonal hidden covariance perturbation and multiple grounding reservoirs, while keeping the observed local bath fixed.

Set \(C=I\), observe node \(1\), and take
\[
 g_{01}=g_{02}=g_{03}=g_{12}=1,\qquad g_{13}=2,
\]
with no resistor \(23\). Then
\[
 G=\begin{pmatrix}4&-1&-2\\-1&2&0\\-2&0&3\end{pmatrix}.
 \tag{A.1}
\]
For \(T_0>0\) and \(-2T_0/3\lt a\lt T_0\), assign
\[
\begin{array}{c|ccccc}
 e&01&02&03&12&13\\ \hline
 T_e&T_0&T_0+\tfrac32a&T_0-a&T_0+\tfrac12a&T_0-\tfrac14a.
\end{array}
 \tag{A.2}
\]
All temperatures are positive. The leading principal minors are \(4,7,13\), and
\[
 \det[e_1,Ge_1,G^2e_1]=2,
\]
so the circuit is observable. Its covariance divided by \(k_{\mathrm B}\) is
\[
 S(a)=\operatorname{diag}(T_0,T_0+a,T_0-a/2).
 \tag{A.3}
\]
Indeed, its source matrix is
\[
 Q(T(a))=\begin{pmatrix}
 4T_0&-T_0-a/2&-2T_0+a/2\\
 -T_0-a/2&2T_0+2a&0\\
 -2T_0+a/2&0&3T_0-3a/2
 \end{pmatrix}
 =\frac{GS(a)+S(a)G}{2}.
 \tag{A.4}
\]
Thus \(S(a)e_1=T_0e_1\), proving identical complete output noise by Lemma 4.1. Hardware and the local ground-bath temperature \(T_{01}\) are also fixed. The heat rates and entropy rate are
\[
 \frac{1}{k_{\mathrm B}}(P_{01},P_{02},P_{03},P_{12},P_{13})
 =(0,a/2,-a/2,0,0),
 \tag{A.5}
\]
\[
 \frac{\sigma(a)}{k_{\mathrm B}}
 =\frac{5a^2}{4(T_0-a)(T_0+3a/2)}.
 \tag{A.6}
\]
At \(T_0=300\) K and \(a=60\) K, the five temperatures are \(300,390,240,330,285\) K, the normalized heat rates are \(0,30,-30,0,0\), and \(\sigma/k_{\mathrm B}=5/104\). The same physical rate rescaling as in Section 8.2 applies. This construction and the minimal four-resistor family are both retained in the exact verification script.

# References

[1] H. Nyquist, “Thermal Agitation of Electric Charge in Conductors,” *Physical Review* **32**, 110--113 (1928). DOI: [10.1103/PhysRev.32.110](https://doi.org/10.1103/PhysRev.32.110).

[2] J. F. Qu, S. P. Benz, H. Rogalla, W. L. Tew, D. R. White and K. L. Zhou, “Johnson noise thermometry,” *Measurement Science and Technology* **30**, 112001 (2019). DOI: [10.1088/1361-6501/ab3526](https://doi.org/10.1088/1361-6501/ab3526). Primary author text: [PMC11194799](https://pmc.ncbi.nlm.nih.gov/articles/PMC11194799/).

[3] N. Freitas, J.-C. Delvenne and M. Esposito, “Stochastic and Quantum Thermodynamics of Driven RLC Networks,” *Physical Review X* **10**, 031005 (2020). DOI: [10.1103/PhysRevX.10.031005](https://doi.org/10.1103/PhysRevX.10.031005). Author manuscript: [arXiv:1906.11233v3](https://arxiv.org/html/1906.11233v3), especially Section V and Appendix B.

[4] S. Ciliberto, A. Imparato, A. Naert and M. Tanase, “Heat Flux and Entropy Produced by Thermal Fluctuations,” *Physical Review Letters* **110**, 180601 (2013). DOI: [10.1103/PhysRevLett.110.180601](https://doi.org/10.1103/PhysRevLett.110.180601). Author manuscript: [arXiv:1301.4311](https://arxiv.org/pdf/1301.4311).

[5] D. Lucente et al., “Inference of time irreversibility from incomplete information: Linear systems and its pitfalls,” *Physical Review Research* **4**, 043103 (2022). DOI: [10.1103/PhysRevResearch.4.043103](https://doi.org/10.1103/PhysRevResearch.4.043103).

[6] J. Berger and G. Katriel, “Nonlocal origin and correlations in the Johnson noise at nonuniform temperature,” *Physical Review B* **112**, 224311 (2025). DOI: [10.1103/ywtp-sqt3](https://doi.org/10.1103/ywtp-sqt3).

[7] M. Corbett, F. Guevara Vasquez, A. Royzman and G. Yang, “Discrete inverse problems with internal functionals,” [arXiv:2407.13955v1](https://arxiv.org/html/2407.13955v1) (2024).

[8] L. Ralsin, “The geometry of thermodynamic equilibrium: Exact limits of experimental certification in linear Langevin systems,” author-uploaded manuscript (26 November 2026). Author-reported DOI: [10.5281/zenodo.24571574](https://doi.org/10.5281/zenodo.24571574). The comparison was checked against [author-posted text](https://www.academia.edu/182073577/The_geometry_of_thermodynamic_equilibrium_Exact_limits_of_experimental_certification_in_linear_Langevin_systems); the DOI landing record was not independently resolved in this review. This source is an author-posted preprint; no journal publication was verified.

[9] T. DeGiovanni, F. Guevara Vasquez and C. Mauck, “Imaging with Thermal Noise Induced Currents,” *SIAM Journal on Imaging Sciences* **17**, 984--1006 (2024). DOI: [10.1137/23M1571630](https://doi.org/10.1137/23M1571630). Author manuscript: [arXiv:2305.05069](https://arxiv.org/abs/2305.05069).
