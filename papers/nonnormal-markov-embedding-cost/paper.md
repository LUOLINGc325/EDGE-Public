---
title: "Hidden normality under resource constraints"
subtitle: "Excess dissipation, positive normal dilations, and the cost of observable evidence"
date: "28 November 2026"
lang: en
---

# Abstract

We study when a coarse observation can be explained by a finite Markov generator that commutes with its stationary adjoint. Normality allows positive dissipation and is distinct from detailed balance. Three results describe the role of physical resources and observational information. First, every normal hidden chain with symmetric spectral gap at least $\nu$ pays an explicit excess entropy cost when its strictly positive three-label instantaneous coarse generator is nonnormal. The bound is independent of hidden cardinality, stationary minimum mass and microscopic exit-rate cap. Its coefficient is computable from observed stationary occupancies and transition fluxes. A six-state family shows that its linear order in the mixing floor is sharp for these data constraints. With a common exit-rate cap, the bound yields positive full-path separation and a dimension-independent consistent test for a nonempty fixed entropy interval above the target's own entropy.

Second, we embed classical finite orthogonal power dilations into deterministic finite-field observation coordinates. An entrywise $O(1/d)$ perturbation of a permutation permits a fixed reset fraction to produce a strictly positive normal Markov realization, with fixed exit-rate and mixing bounds. For a fixed open family of nonnormal targets, the optimal number of independent stationary pair experiments, even with adaptive lag selection in a bounded window, satisfies $\log n_{\rm pair}(D)=\Theta(D\log D)$.

Third, a finite-word inverse for a biased random walk yields positive normal approximations of every positive finite-state target in complete-path total variation with $\log D=O(L/\log L)$ and entropy $O(\log L)$, where $L=\log(1/\varepsilon)$. Thus growing independent full-path experiments can be hidden with subpolynomial state count and doubly logarithmic entropy in the number of experiments.

None of these statements identifies the sharp cost of full-path approximation over all normal architectures or settles closure for every fixed entropy budget. The earlier exact three-state spectral and thermodynamic results, and the finite-cap separation proofs used here, are retained in full.

## 1. Model, resources and observation channels

A hidden explanation consists of a finite row generator $G$, a strictly positive stationary row $\rho$, and a deterministic label map $\phi$. Its stationary adjoint is $G^\dagger=D_\rho^{-1}G^TD_\rho$. Normality means $[G,G^\dagger]=0$. Its symmetric and skew parts $S$ and $K$ then commute. Entropy production counts each unordered edge once as stationary current times the logarithm of the forward/reverse stationary-flux ratio. All logarithms are natural.

Three distinct observation contracts occur below. Instantaneous data comprise the label occupancy row $\pi$ and the stationary fluxes $F_{ab}$, or equivalently $\pi$ and $q_{ab}=F_{ab}/\pi_a$. The matrix $q$ is the compression $J^*GJ$; a generic label process is not Markov. An independent pair experiment reveals only $(Y_0,Y_t)$ from a fresh stationary realization, with $t$ in a fixed interval $[0,T]$. A complete-path experiment reveals the entire cadlag label trajectory, including jump times. Jointly retaining many pairs from a single path may reveal higher-order information and is not the independent-pair channel.

Physical constraints are specified separately: hidden state cap $D$, exit-rate cap $\Lambda$, symmetric spectral-gap floor $\nu$ (or a sufficient common all-start TV mixing bound), and entropy cap. These constraints are not interchangeable. Theorems using different entropy budgets or observation channels are not combined as if they described the same statistical model.

## 2. Main results and their exact scope

### 2.1 An observable excess-dissipation mechanism

For a positive, nonreversible three-label instantaneous generator $q$, put $\bar S=(q+q^\dagger)/2$ and $\bar K=(q-q^\dagger)/2$. On the $\pi$-mean-zero space let $B=\bar S^{-1}\bar K$. Part I defines a finite constant $C(q)$ using only $\pi$ and $q$ and proves

\[
\sigma(G)-\sigma(q)\ge
\Gamma(q;\nu):=\frac{4\nu}{C(q)^2}\|\operatorname{Sym}B\|^2.
\]

The right side is strictly positive exactly when $q$ is nonnormal. The theorem covers every finite normal hidden architecture and does not assume that the label process is Markov. It uses quantitative loss in the usual log-sum inequality, a three-label circulation identity, and a skew-adjoint resolvent forced by hidden normality. The microscopic exit-rate cap is unnecessary for this inequality.

For the nonnormal target

\[
Q_0=\frac1{12}\begin{pmatrix}-7&5&2\\1&-7&6\\6&2&-8\end{pmatrix},
\]

the stationary law is uniform, $\sigma(Q_0)=\log(45)/9$, and $\Gamma(Q_0;\nu)=\nu/2646$. At $\nu=1/16$ this gives the exact penalty 1/42336. Under a common exit-rate cap, full-path TV convergence to $Q_0$ forces instantaneous data to converge. Therefore every fixed entropy cap below $\sigma(Q_0)+1/42336$ leaves a positive path-TV separation, including a nonempty interval above $\sigma(Q_0)$. A confidence-set procedure based on stationary pairs has uniform finite-sample size control over all hidden dimensions and is consistent in this interval.

A strictly positive six-state normal family exactly reproduces the same stationary occupancies and instantaneous fluxes with excess entropy $(188/405)\nu+O(\nu^2)$ as $\nu$ decreases to zero. Hence the optimal extra cost for these data and resources has order $\Theta(\nu)$ over the entire hidden normal class. This is not a full-path approximation claim. Fixing fluxes while allowing the stationary occupancies to change is a weaker problem, for which the positive penalty need not hold.

### 2.2 A sharp resource law for independent pair experiments

Part II places a classical finite orthogonal dilation in finite-field label coordinates. If $q\ge3$ is a prime power and the fixed target lies in the specified open family near an equal-input generator with uniform stationarity, a $d=q^k$ state normal model exactly matches the first $(d-1)/(q-1)-1$ discrete pair moments. The target does not change with $d$. The constructed kernel is at least $J_d/2$ entrywise, so positivity, a common all-start mixing rate and an exit-rate cap hold together. Its entropy is at most $c\log(1+2d)$.

For the same null class with at most $D$ states and the stated rate, mixing and entropy budgets, let $n_{\rm pair}(D;\alpha,\beta)$ denote the smallest number of independent pair experiments achieving fixed errors $\alpha$ and $\beta$ with $\alpha+\beta<1$. The upper and lower bounds give

\[
\log n_{\rm pair}(D;\alpha,\beta)=\Theta(D\log D).
\]

The lower bound allows adaptive lag selection and arbitrary processing of the pair transcript. The upper bound charges separately for each sampled lag. This matches the exponential order for this specific information channel. It is not a complete-path complexity theorem and is not asserted for every positive target.

### 2.3 Complete-path approximation with slowly growing entropy

Part III first retains the exact weighted-cycle realization of finite stationary words. Its periodic-mixture representation is classical. A new finite-word inverse then allows a small probability of traversing a cycle backwards, while compensating the resulting observation memory through a non-Markov scenery law. A weighted operator-norm estimate makes the inverse word law strictly positive and stationary-consistent at every prescribed finite depth $m$.

After a fixed reset mechanism is added, the hidden chain remains positive and stationary-normal, with the same target-dependent exit-rate and mixing bounds at all depths. It has at most $r^{2m+1}$ states and the same Poisson/episode full-path error bounds as the one-way construction, while its entropy is bounded by $c\log(16m/a^4)$, where $a$ is the minimum entry of a fixed positive uniformized target kernel. The backward probability decreases with $m$; no fixed-entropy closure assertion follows.

For $L=\log(1/\varepsilon)$ and a fixed horizon, the construction supplies

\[
\log D=O(L/\log L),\qquad
\sigma=O(\log L)=O(\log\log(1/\varepsilon)).
\]

For $n$ independent fixed-length paths, appropriate normal models have $D_n=n^{o(1)}$, entropy $O(\log\log n)$, and $n$-path total-variation error tending to zero. The finite-depth inverse, not a claim about an unproved infinite inverse scenery, supports this conclusion.

## 3. Attribution and comparison

The following inputs retain their classical status: finite periodic representations of one-dimensional stationary block laws (Chazottes, Gambaudo, Hochman and Ugalde, ETDS 2012, DOI 10.1017/S0143385711000526); finite orthogonal power dilation and its Halmos/Egervary construction (Levy and Shalit, RMJM 2014, DOI 10.1216/RMJ-2014-44-1-203, author Section 1); finite-field trace identities; Poisson uniformization; log-sum entropy contraction; and standard TV and concentration principles. Each required mathematical input is proved or reproduced below.

Skinner and Dunkel, PNAS 118 e2024300118 (2021), DOI 10.1073/pnas.2024300118, formulate unrestricted hidden-network entropy inference as an optimization problem. Their one-step discussion explains why merging hidden states yields the usual coarse entropy optimum; retaining the observed occupancies does not prevent that merge. The D theorem adds a normality and mixing restriction and proves a positive structural excess. It does not contradict the unrestricted optimum, and its excess constant is not claimed optimal. The new pair theorem likewise adds positive stochastic realization and deterministic observations to the classical Hilbert-space dilation; abstract orthogonal dilation alone is not a positive Markov realization.

Closely related thermodynamic-inference results include Wu–Jia, Physical Review Letters 134,087103 (2025), DOI 10.1103/PhysRevLett.134.087103, and Ohga–Ito–Kolchinsky, Physical Review Letters 131,077101 (2023), DOI 10.1103/PhysRevLett.131.077101. The former has a given-topology inference framework, whereas the normal classes here allow architecture to vary within stated resources. The latter derives thermodynamic information from observable correlation asymmetry and spectral coherence. The present structural entropy penalty and finite-precision pair complexity neither erase their nonequilibrium information nor claim to supersede their conclusions. Normality is not equilibrium.

Version-specific comparisons and access limits are stated with the references. Bounded literature searches do not establish global priority. Appendices A--C provide the complete underlying three-state thermodynamic and finite-cap separation proofs, with local numbering.

# Reader's guide

## The question in plain language

A small collection of measured states can conceal a much larger microscopic network. We ask what can be inferred about the structure of that network when its speed, relaxation and dissipation are constrained. A normal generator commutes with its time-reversed adjoint. This permits irreversible currents and positive entropy production, so normality is a structural condition separate from detailed balance.

The answer depends on the information recorded. Instantaneous occupancies and fluxes describe only the first-order motion between labels. Independent two-time measurements retain a pair of labels at a chosen lag. A complete-path measurement retains the whole label trajectory and all visible jump times. The theorems below keep these experiments separate.

For three observed labels with positive instantaneous rates, a normal microscopic explanation with a fixed relaxation floor must pay a computable extra dissipation cost when the instantaneous coarse generator is nonnormal. Adding more hidden states cannot remove that bound. For an explicit family of targets, independent pair measurements have a sharply determined sample-complexity order as the hidden-state allowance grows. For full paths, a different construction simulates every positive finite-state target while requiring only doubly logarithmic growth of the entropy budget in the inverse error. The latter is a sufficient construction and does not determine the optimal full-path cost.

## Assumptions, outputs and boundaries

| Data retained | Target and resource assumptions | Established conclusion |
|---|---|---|
| Occupancies and instantaneous inter-label fluxes | Three labels; positive coarse rates and nonreversible $q$; normal hidden generator with symmetric gap at least $\nu$ | Extra entropy at least $\Gamma(q;\nu)$, for every finite hidden dimension (D1) |
| Short-lag pairs for estimating those data | The same structure, with a common exit-rate cap and a specified entropy cap | Uniform test size and consistency below $\sigma(Q)+\Gamma(Q;\nu)$ (F2--F3) |
| Independent stationary pairs, with adaptive bounded lags allowed | Fixed target in the positive-dilation family; at most $D$ hidden states; the common budgets in (P20) | $\log n_{\rm pair}(D)=\Theta(D\log D)$ (P3) |
| Complete stationary paths on a fixed horizon | Any strictly positive finite-state target; fixed target-dependent rate and mixing bounds | A normal positive realization with $\log d=O(L/\log L)$ and entropy $O(\log L)$, where $L=\log(1/\varepsilon)$ (H5) |

## Notation and conventions

| Symbol | Meaning |
|---|---|
| $G,\rho,\phi$ | Hidden row generator, positive stationary row, and deterministic observed label map |
| $G^\dagger=D_\rho^{-1}G^TD_\rho$ | Stationary adjoint; normality means $[G,G^\dagger]=0$ |
| $S,K$ | Self-adjoint and skew-adjoint parts of $G$; they commute for a normal generator |
| $\pi,q$ | Observed occupancies and instantaneous compressed generator; the label process need not be Markov |
| $Q_0$ | Fixed Markov target to be reproduced or distinguished |
| $d,D,\Lambda,\nu$ | Actual hidden cardinality, cardinality cap, exit-rate cap, and symmetric-gap floor |
| $\sigma,T,m$ | Entropy production per unit time, observation horizon, and finite word depth |
| $\|\cdot\|_{\rm TV}$ | Total variation, with one half of the absolute mass difference on finite spaces |

Symbols local to a section are introduced there. In Part II, $q$ denotes the prime-power alphabet size; in the bidirectional construction it denotes a reverse-step probability. These local meanings are separate from the coarse generator $q$ in Part I. The letter $S$ also denotes an entropy cap in Corollary H7, where the symmetric generator part is not being used. Matrix norms are operator norms in the stated stationary inner product unless another norm is explicitly specified. Entropy sums count each unordered edge once.

## Proof map

The entropy argument first turns loss under coarse graining into a quadratic current residual. Three-label stationarity makes this residual control the discrepancy between two compressed operators. Hidden normality forces one operator to be skew-adjoint; a gap bound then makes a nonzero symmetric discrepancy costly in entropy. The six-state construction demonstrates the sharp linear dependence on the gap floor for the specified occupancy-and-flux problem.

The pair construction begins with a classical finite orthogonal power dilation. Finite-field label coordinates make its alteration of a genuine permutation small in each matrix entry. A fixed amount of reset noise therefore preserves entrywise positivity while the required pair moments remain exact. Poisson uniformization and the finite-cap separation proof then provide the two directions of the sample-complexity estimate.

The complete-path construction represents finite stationary words by weighted cycles. Small reverse motion is compensated by solving a finite linear inverse problem for the scenery law. A relative-norm bound guarantees that the inverse remains a positive, consistent probability law. Reset episodes turn the exact finite-prefix match into a bound on the entire timed path, and the reverse rates control the entropy cost.

Part I contains D and F, Part II contains P, Part III contains W, H and U, and Part IV contains E, Q and L. Appendices A--C give all underlying three-state and finite-cap proofs. Their section numbers are local to the respective appendix; the lettered equation labels in the main text identify the relevant result family.

# Part I. A structural entropy penalty and its sharp mixing order

## A dimension-independent excess-dissipation bound for three-label observations of normal chains


### 1. Definitions and statement

Let G be a finite, irreducible stationary continuous-time Markov generator, with stationary probability rho>0. Its adjoint in L2(rho) is G-dagger. Assume G is normal and the symmetric part

\[
S=(G+G^\dagger)/2
\]

has spectral gap at least nu>0 on the rho-mean-zero subspace. Put K=(G-G-dagger)/2. Thus S is self-adjoint negative definite on that subspace, K is skew-adjoint, and SK=KS.

Partition the hidden states into three nonempty labels. Let pi_a be the rho-mass of label a, and let J embed a three-component function as the corresponding block-constant hidden function. Then J is an isometry from L2(pi) into L2(rho). The instantaneous coarse generator is

\[
q=J^*GJ,\qquad
q_{ab}=\frac1{\pi_a}\sum_{i:\phi(i)=a}\rho_i
                    \sum_{j:\phi(j)=b}g_{ij}\quad(a\ne b).
\tag{D1}
\]

It need not be the generator of a Markov observed process. Assume its off-diagonal rates are strictly positive and q is nonreversible. Define on L2(pi)

\[
\bar S=(q+q^\dagger)/2,\qquad
\bar K=(q-q^\dagger)/2,\qquad
B=\bar S^{-1}\bar K\quad\hbox{on }\mathcal H_0=\{f:\pi f=0\},
\tag{D2}
\]

and extend B to constants by B1=0. The inverse in (D2) is only on H0. Write Sym B=(B+B-dagger)/2 and let all norms of three-state operators use L2(pi).

For a!=b put

\[
\eta_{ab}=\frac{\bar K_{ab}}{\bar S_{ab}}.
\tag{D3}
\]

Every eta_ab is nonzero. Indeed three-state stationarity forces the antisymmetric stationary currents on the three oriented cycle edges to be one common nonzero number. For each label a choose one of the other labels b_a, and define the linear functional

\[
R_a(f)=f_{b_a}-f_a-
       \frac{(Bf)_{b_a}-(Bf)_a}{\eta_{a b_a}}.
\tag{D4}
\]

It is independent of the choice b_a. Define the finite, explicitly computable number

\[
C(q)=\max_{a,b\in\{1,2,3\}}
 \sup_{f\in\mathcal H_0,\;\|f\|_{L^2(\pi)}=1}
 \big|f_b-f_a-R_a(f)\big|.
\tag{D5}
\]

The case b=a is included; it controls currents inside a label. Let

\[
\sigma(G)=\sum_{i< j}(\rho_i g_{ij}-\rho_j g_{ji})
                     \log\frac{\rho_i g_{ij}}{\rho_j g_{ji}},
\]

and define sigma(q) with pi in the same convention. Infinite entropy causes no difficulty, so the proof below treats finite entropy.

**Theorem D1 (normality-specific excess dissipation).** Under these assumptions,

\[
\boxed{\quad
\sigma(G)-\sigma(q)
\;\ge\;
\Gamma(q;\nu)
:=\frac{4\nu}{C(q)^2}
       \|\operatorname{Sym}B\|^2.
\quad}
\tag{D6}
\]

In particular Gamma is strictly positive whenever q is nonnormal. The bound is independent of hidden cardinality, hidden minimum stationary mass, hidden exit-rate cap, and the choice of a realization architecture. It applies to the instantaneous coarse generator of any three-label observation, whether or not the observed process is Markov. A common exit-rate cap is needed only for the path-approximation corollary below.

A convenient, less sharp bound is obtained from

\[
C(q)\le \sqrt{\frac{2}{\pi_*}}
 \left(1+\frac{\|B\|}{\eta_*}\right),\qquad
\pi_*:=\min_a\pi_a,\quad
\eta_*:=\min_{a\ne b}|\eta_{ab}|.
\tag{D7}
\]

The spectral-gap assumption can in particular be verified from normality and the common all-start total-variation mixing bound

\[
\|\alpha e^{tG}-\rho\|_{\rm TV}\le e^{-\nu t}
\quad\text{for all probability rows alpha and all }t\ge0.
\tag{D8}
\]

Lemma D4 below explains why (D8) gives the required symmetric spectral gap for a normal generator.

### 2. Entropy loss controls microscopic affinity residuals

For i!=j let

\[
s_{ij}=\frac{g_{ij}+g^\dagger_{ij}}2,\qquad
k_{ij}=\frac{g_{ij}-g^\dagger_{ij}}2.
\]

Set eta_aa=0 and define

\[
\delta_{ij}=k_{ij}-\eta_{\phi(i)\phi(j)}s_{ij}.
\tag{D9}
\]

Thus delta_ij=k_ij on an internal-label edge. Terms with s_ij=0 are assigned delta_ij^2/s_ij=0; in the strictly positive-rate setting no such convention is needed.

**Lemma D2 (quantitative log-sum loss).**

\[
\sigma(G)-\sigma(q)
\ge 2\mathcal R,\qquad
\mathcal R:=\sum_i\rho_i\sum_{j\ne i}\frac{\delta_{ij}^2}{s_{ij}}.
\tag{D10}
\]

**Proof.** Orient one microscopic edge and write F=rho_i g_ij, F'=rho_j g_ji, t=F+F', and x=(F-F')/t. Its entropy contribution is t Phi(x), where

\[
\Phi(x)=x\log\frac{1+x}{1-x}=2x\operatorname{artanh}x,
\qquad \Phi''(x)=\frac4{(1-x^2)^2}\ge4.
\tag{D11}
\]

For all edges between fixed distinct labels a,b, orient from a to b. Their total t is T_ab=pi_a q_ab+pi_b q_ba, and their t-weighted mean x is eta_ab. Strong convexity and cancellation of the linear term therefore give

\[
\sum_{i\in a,j\in b}t_{ij}\Phi(x_{ij})
       -T_{ab}\Phi(\eta_{ab})
\ge 2\sum_{i\in a,j\in b}t_{ij}(x_{ij}-\eta_{ab})^2.
\tag{D12}
\]

An internal edge contributes only to sigma(G); Phi(x)>=2x^2 proves the same inequality with eta_aa=0. Finally s_ij=t/(2rho_i) and delta_ij=s_ij(x-eta_ab). Thus each of the two directed terms rho_i delta_ij^2/s_ij contributes t(x-eta_ab)^2/2, and their sum is t(x-eta_ab)^2. Summing (D12) and the internal-edge inequalities proves (D10). This also proves ordinary entropy contraction sigma(G)>=sigma(q). The finite-entropy assumption can be removed by extended-real interpretation. QED.

### 3. The three-label algebra and the normal resolvent

**Lemma D3 (residual intertwining).** With

\[
E=KJ-SJB:\mathcal H_0\longrightarrow L^2_0(\rho),
\tag{D13}
\]

one has the Dirichlet-energy estimate

\[
\|(-S)^{-1/2}E\|^2\le \frac{C(q)^2}{2}\mathcal R.
\tag{D14}
\]

If the hidden exit rates are at most Lambda, one also has the weaker direct norm estimate

\[
\|E\|^2\le \Lambda C(q)^2\mathcal R.
\tag{D14a}
\]

**Proof.** For a fixed f in H0 and a hidden i in label a, write

\[
C_{ab}(f)=\eta_{ab}(f_b-f_a)-((Bf)_b-(Bf)_a)
\quad(b\ne a).
\]

Since Sbar B=Kbar, the two numbers C_ab satisfy sum_{b!=a} Sbar_ab C_ab=0. Three-state stationarity also gives sum_{b!=a} Sbar_ab eta_ab=0. Both eta values are nonzero and only two labels occur in each sum. Hence C_ab/eta_ab is independent of b and equals R_a(f). This proves the asserted independence in (D4).

Using the off-diagonal generator actions,

\[
(Ef)_i
=\sum_{j\ne i}s_{ij}C_{a,\phi(j)}(f)
  +\sum_{j\ne i}\delta_{ij}(f_{\phi(j)}-f_a),
\]

where the first sum has zero terms on internal edges. Since K1=0,

\[
\sum_{j:\phi(j)\ne a}\eta_{a\phi(j)}s_{ij}
=-\sum_{j\ne i}\delta_{ij}.
\]

Consequently the exact residual formula is

\[
(Ef)_i=\sum_{j\ne i}\delta_{ij}
              \big(f_{\phi(j)}-f_a-R_a(f)\big).
\tag{D15}
\]

This step includes internal-label currents. Omitting them would invalidate the calculation. Put l_ab(f)=f_b-f_a-R_a(f). For a!=b, formula (D4) gives

\[
l_{ab}(f)=\frac{(Bf)_b-(Bf)_a}{\eta_{ab}}=l_{ba}(f).
\tag{D15a}
\]

The same symmetry is automatic for a=b. Furthermore rho_i delta_ij=-rho_j delta_ji. Thus for any real mean-zero hidden u,

\[
\langle u,Ef\rangle_\rho
=\frac12\sum_{i,j:\,i\ne j}\rho_i\delta_{ij}
        l_{\phi(i)\phi(j)}(f)(u_i-u_j).
\tag{D15b}
\]

Cauchy--Schwarz, (D5), and the symmetric Dirichlet-form identity give

\[
|\langle u,Ef\rangle_\rho|
\le\frac12 C(q)\|f\|\sqrt{\mathcal R}
       \left(\sum_{i,j:\,i\ne j}\rho_i s_{ij}(u_i-u_j)^2\right)^{1/2}
= C(q)\|f\|\sqrt{\frac{\mathcal R}{2}}
        \sqrt{\langle u,-Su\rangle_\rho}.
\tag{D15c}
\]

Taking the supremum over u proves (D14). Since all matrices are real, the real and complex operator norms coincide.

For the optional direct bound, stationarity gives g-dagger_ii=g_ii, so sum_{j!=i}s_ij=-g_ii<=Lambda. Cauchy--Schwarz in (D15) gives

\[
|(Ef)_i|^2
\le\Lambda C(q)^2\|f\|^2
                   \sum_{j\ne i}\frac{\delta_{ij}^2}{s_{ij}}.
\]

Average in rho and take the supremum over unit f to obtain (D14a). To verify (D7), an evaluation difference f_b-f_a has L2(pi) functional norm sqrt(1/pi_a+1/pi_b)<=sqrt(2/pi_*). For b!=a, (D4) gives f_b-f_a-R_a(f)=((Bf)_b-(Bf)_a)/eta_ab; for b=a it is -R_a(f). The triangle inequality proves (D7). QED.

**Proof of Theorem D1.** On L2_0(rho), define A=S^{-1}K. The spectral-gap assumption makes S^{-1} bounded by 1/nu. Normality gives SK=KS, and therefore

\[
A^*=K^*S^{-1}=-KS^{-1}=-S^{-1}K=-A.
\]

Multiplying (D13) by S^{-1} and compressing gives

\[
J^*AJ-B=J^*S^{-1}E.
\tag{D16}
\]

The first term on the left is skew-adjoint, because J is an isometry. Also

\[
J^*S^{-1}E
=-\big((-S)^{-1/2}J\big)^*\,(-S)^{-1/2}E,
\qquad
\|(-S)^{-1/2}J\|\le\nu^{-1/2}.
\]

Taking symmetric parts and applying (D14) yields

\[
\|\operatorname{Sym}B\|
\le C(q)\sqrt{\frac{\mathcal R}{2\nu}}.
\tag{D17}
\]

Combine (D17) and (D10) to obtain (D6). Finally

\[
2\operatorname{Sym}B
=\bar S^{-1}\bar K-\bar K\bar S^{-1}.
\]

This vanishes exactly when Sbar and Kbar commute, which is equivalent to normality of q. Also C(q)>0 directly from (D5): if C=0, its b=a cases force every R_a to vanish on H0, and then its b!=a cases force every evaluation difference f_b-f_a to vanish on H0, contradicting the two-dimensionality of H0. QED.

**Lemma D4 (mixing implies the required gap for normal G).** If normal G obeys (D8), every nonzero eigenvalue lambda has Re lambda<=-nu. For a mean-zero complex eigenfunction f and a state maximizing |f|,

\[
e^{t\operatorname{Re}\lambda}\|f\|_\infty
=|(e^{tG}f)(i)|\le2e^{-\nu t}\|f\|_\infty.
\]

Let t tend to infinity. Because a normal generator has an orthonormal eigenbasis and S has eigenvalues Re lambda in that basis, -S>=nu I on the mean-zero subspace. This argument does not claim the corresponding conclusion for a general nonnormal generator. QED.

### 4. Exact certificate for the original three-state target

Take

\[
Q_0=\frac1{12}
\begin{pmatrix}-7&5&2\\1&-7&6\\6&2&-8\end{pmatrix},
\qquad \pi=(1/3,1/3,1/3).
\tag{D18}
\]

Its entropy is sigma(Q0)=log(45)/9. In ordinary coordinates, which agree with the weighted adjoint because pi is uniform,

\[
B=\frac1{60}
\begin{pmatrix}-1&-11&12\\11&1&-12\\-10&10&0\end{pmatrix},
\quad
\operatorname{Sym}B=\frac1{60}
\begin{pmatrix}-1&0&1\\0&1&-1\\1&-1&0\end{pmatrix}.
\tag{D19}
\]

The nonzero eigenvalues of (Sym B)^2 are both 1/1200. Computing the nine functional norms in (D5) gives squared values

\[
\frac1{50}
\begin{pmatrix}381&81&111\\81&381&111\\111&111&441\end{pmatrix},
\qquad C(Q_0)^2=441/50.
\tag{D20}
\]

For the common bounds Lambda=2 and nu=1/16 used in the earlier construction,

\[
\boxed{\quad
\Gamma(Q_0;1/16)=\frac1{42336}
\approx2.3620559334845049\times10^{-5}.
\quad}
\tag{D21}
\]

Thus every finite normal hidden generator with symmetric gap at least 1/16 and instantaneous three-label generator exactly Q0 has entropy at least log(45)/9+1/42336, without needing an exit-rate bound for this conclusion. This number is a conservative rigorous lower bound, not an optimized gap or a measurement of the true minimum.

### 5. Passage from full-path approximation to a fixed-entropy obstruction

**Lemma D5 (coarse rates are stable under path TV with a rate cap).** Let X be a stationary three-state CTMC with generator Q and strictly positive stationary pi0. Let Y be a deterministic observation of a stationary finite CTMC G. Suppose both generators have exit rates at most Lambda, and their complete observed path laws on [0,T] have TV distance at most epsilon. Let pi and q be the stationary observed row and instantaneous generator (D1) of Y. Then

\[
|\pi_a-\pi_a^0|\le\varepsilon,
\qquad
|\pi_aq_{ab}-\pi_a^0Q_{ab}|
\le\frac\varepsilon h+4\Lambda^2h
\quad(0< h\le T,\ a\ne b).
\tag{D22}
\]

In particular, for 0< epsilon<=min{pi0_*/2,4Lambda^2 T^2}, choose h=sqrt(epsilon)/(2Lambda) to get

\[
\max_{a\ne b}|q_{ab}-Q_{ab}|
\le\frac{8\Lambda}{\pi^0_*}\sqrt\varepsilon
    +\frac{2\Lambda}{\pi^0_*}\varepsilon.
\tag{D23}
\]

If epsilon=0, (D22) with h decreasing to zero gives pi=pi0 and q=Q exactly; no zero sampling lag is used.

**Proof.** Marginalization proves the first bound and bounds each two-time joint atom by epsilon. For a rate-capped generator H, its infinity-operator norm is at most 2Lambda while e^{sH} has norm one. The integral Taylor remainder

\[
e^{hH}-I-hH=\int_0^h(h-s)e^{sH}H^2\,ds
\]

therefore has infinity norm at most 2Lambda^2 h^2. Apply it to each label indicator and average over stationary starting states in label a. For a!=b this bounds the error between the endpoint joint probability and h pi_a q_ab by 2Lambda^2 h^2 pi_a. Apply the same argument to Q and combine with the TV atom bound; replacing pi_a+pi0_a by two gives (D22). Divide the flux identity by pi_a>=pi0_*/2 and use Q_ab<=Lambda to obtain (D23). QED.

**Corollary D6 (a genuine fixed-entropy interval above visible dissipation).** Fix a strictly positive nonnormal three-state target Q, a horizon T>0, and common constants Lambda>=max exit(Q) and nu>0. Consider any sequence of finite normal hidden chains with exit rates at most Lambda and mixing bound (D8), whose deterministic three-label stationary path laws converge to the target law in TV on [0,T]. Then

\[
\liminf_n\sigma(G_n)
\ge\sigma(Q)+\Gamma(Q;\nu)
>\sigma(Q).
\tag{D24}
\]

Consequently, for every fixed entropy cap

\[
S_{\rm cap}<\sigma(Q)+\Gamma(Q;\nu),
\tag{D25}
\]

the infimum path TV over the same normal hidden class is strictly positive. This includes the nonempty interval sigma(Q)<=S_cap< sigma(Q)+Gamma and is therefore stronger than the general time-reversal obstruction S_cap< sigma(Q).

**Proof.** Lemma D5 gives pi_n->pi0 and q_n->Q. For all sufficiently large n, q_n is strictly positive and nonreversible. All the finite-dimensional quantities in (D2)--(D5) are continuous near Q: the mean-zero inverse can be written on the full space as (Sbar+1pi)^{-1}Kbar; the nonzero eta values stay away from zero; adjoints, finite operator norms, and the maximum of finitely many functional norms vary continuously. Thus sigma(q_n)+Gamma(q_n;nu) converges to sigma(Q)+Gamma(Q;nu). Apply Theorem D1 and take the lower limit. If the TV infimum under (D25) were zero, a sequence with TV tending to zero would contradict (D24). QED.

For Q0 in (D18), Lambda=2 and nu=1/16, the fixed interval in (D25) is

\[
\frac{\log45}{9}\le S_{\rm cap}
 <\frac{\log45}{9}+\frac1{42336}.
\tag{D26}
\]

The lower endpoint is included; the strict upper endpoint is essential. This does not settle the closure question for every fixed entropy cap above this interval, and it does not prove that entropy must diverge in every normal approximation.

### 6. The mixing-floor order is sharp for instantaneous three-label statistics

The common spectral gap is essential for a uniform positive excess-dissipation tax. The following six-state construction shows more: for the fixed target (D18), the linear dependence on the mixing floor in (D6) has the correct order over the entire normal hidden class. This concerns exact instantaneous coarse rates, not approximation of the complete target path law.

**Proposition D7 (six-state sharpness in the mixing floor).** For every 0< nu<1/4, there is a strictly positive-rate normal six-state generator G_nu whose deterministic three-label instantaneous generator is exactly Q0, whose stationary observed row is pi=(1/3,1/3,1/3), whose exit rates are below 2, and which obeys the mixing bound (D8). Its entropy satisfies

\[
\sigma(G_\nu)-\sigma(Q_0)
=\frac{188}{405}\nu+O(\nu^2)\quad(\nu\downarrow0).
\tag{D27}
\]

Consequently, if V(nu) denotes the infimum of sigma(G)-sigma(Q0) over all finite positive normal hidden generators having these instantaneous coarse rates, exit cap 2, and mixing bound (D8), then

\[
\frac{\nu}{2646}\le V(\nu)
\le\frac{188}{405}\nu+O(\nu^2),
\qquad V(\nu)=\Theta(\nu)\quad(\nu\downarrow0).
\tag{D28}
\]

**Proof.** First record a three-state time-change fact. Let q be any strictly positive stationary three-state generator with stationary row pi. Let t_ab=(pi_a q_ab+pi_b q_ba)/2 be its positive symmetric edge traffic, and choose C>0 so large that

\[
M_a=C\pi_a t_{bc}>1\qquad(\{a,b,c\}=\{1,2,3\}).
\tag{D29}
\]

The speed-changed generator A=diag(M)q has stationary weights r_a=pi_a/M_a=1/(C t_bc). Let w=sum_a r_a. Its symmetric off-diagonal rates in L2(r/w) are C t_ab t_bc. With

\[
\gamma=C(t_{12}t_{13}+t_{12}t_{23}+t_{13}t_{23}),
\]

they equal gamma r_b/w, so the complete symmetric part is gamma(1(r/w)-I). The antisymmetric part annihilates constants and has stationary row r/w; it therefore commutes with this scalar-plus-stationary-projection symmetric part. Thus A is normal. This fact does not assert that q itself is normal.

Now put q_b=Q0-nu(1pi-I), and use C=54 in (D29). The resulting speeds are

\[
M_1=M_2=2-2\nu,\qquad M_3=\frac32-2\nu,
\tag{D30}
\]

all greater than one when 0< nu<1/4. On three active and three inactive states, define

\[
G_0(\nu)=\operatorname{diag}(A,0_3),\qquad
A=\operatorname{diag}(M)q_b,
\]

\[
\rho_\nu=(r_1,r_2,r_3,\;\pi_1-r_1,\pi_2-r_2,\pi_3-r_3),
\qquad r_a=\pi_a/M_a,
\]

\[
G_\nu=G_0(\nu)+\nu(\mathbf1\rho_\nu-I_6).
\tag{D31}
\]

All six stationary masses are positive. The readout pairs the active and inactive copies of each label. G0 is rho-normal by the time-change fact and its block structure. It commutes with the rho stationary projection, so G_nu is normal as well. Reset makes every off-diagonal rate positive and gives (D8). Its coarse generator is q_b+nu(1pi-I)=Q0 exactly. The active exit rates are bounded by M_a(-Q0_aa)+nu, hence by 7/6+nu for a=1,2 and by 1+nu for a=3; inactive exits are below nu. All are below 2.

Every edge involving an inactive state carries only symmetric reset flux and produces zero entropy. On an active pair, the two fluxes are

\[
F_{ab}-\nu d_{ab}(\nu),\quad F_{ba}-\nu d_{ab}(\nu),
\quad F_{ab}=\pi_a(Q_0)_{ab},\quad
d_{ab}(\nu)=\pi_a\pi_b-r_a r_b.
\tag{D32}
\]

Their current is unchanged. At nu=0, the active masses are (1/6,1/6,2/9), so d12(0)=1/12 and d23(0)=d31(0)=2/27. Along the oriented cycle 12,23,31, each current is 1/9; the forward/reverse flux pairs are (5/36,1/36), (1/6,1/18), (1/6,1/18). Differentiating the three analytic logarithms in (D32) at zero therefore gives

\[
\frac19\frac1{12}\left(36-\frac{36}5\right)
  +2\cdot\frac19\frac2{27}(18-6)
=\frac4{15}+\frac{16}{81}=\frac{188}{405}.
\tag{D33}
\]

This proves (D27). Theorem D1 and (D19)--(D20) give Gamma(Q0;nu)=nu/2646 for every member of the class defining V; the constructed six-state chain supplies the upper bound. Thus (D28) follows. QED.

The six-state family remains substantially non-Markov under the three-label observation as nu tends to zero; the inactive copies create persistent label memory. No vanishing full-path error is asserted. Its purpose is to show why a common mixing floor is indispensable for the tax based on stationary occupancy and one-step flux, and why the linear nu order cannot be universally improved even when hidden dimension is only six and exit rates remain bounded.

### 7. Scope and exact diagnostics

The new theorem is specific to three observed labels; it permits arbitrary finite hidden dimension and arbitrary hidden normal architecture. The only three-label step is the two-neighbor linear relation used in Lemma D3. General r-label extensions are not asserted. The common mixing bound is used through normality to prevent the symmetric resolvent from becoming unbounded; it cannot simply be removed. The main excess-dissipation inequality does not use a rate cap. The cap is used in the optional direct norm estimate and in the passage from full-path TV to instantaneous rates.

The comparison is with the entropy of the instantaneous coarse generator. The observable inputs are the stationary occupancies pi and the stationary one-step fluxes F_ab=pi_a q_ab. Keeping F alone while permitting pi to change is a different problem. For the speed change A in the proof of Proposition D7, the normalized stationary row is r/w, so A itself has flux F/w. The rescaled normal generator A'=wA with stationary row r/w has flux exactly F and hence the same entropy as q, while its occupancies may differ from pi. No positive tax for that weaker data constraint is claimed.

No claim is made that a generic coarse observation is a Markov process. The target Markov property enters only in Lemma D5 and Corollary D6. Companion exact-algebra computations check (D19)--(D21), (D27)--(D33), and finite normal generators and partitions. Such diagnostics supplement the dimension-independent proof; they do not replace it.

# Part I continued. Observable fixed-budget statistical certificates

## A finite-sample observable certificate for the normality dissipation bound

This section derives statistical consequences of Theorem D1. The resource assumptions are a known hidden exit-rate cap Lambda, a known symmetric spectral-gap floor nu (or the stronger common total-variation mixing guarantee used there), and a proposed entropy-production cap S_cap.

### 1. Observable stationary flows

For a stationary three-label observation Y of a finite hidden CTMC, let

\[
\pi_a=\Pr(Y_0=a),\qquad
F_{ab}=\lim_{h\downarrow0}\frac{\Pr(Y_0=a,Y_h=b)}h
\quad(a\ne b).
\tag{F1}
\]

These are observable infinitesimal flows. They are not probabilities of consecutive visible jumps: invisible jumps between the two sampling times are allowed. They obey

\[
F_{ab}\ge0,\quad
\sum_{b\ne a}F_{ab}=\sum_{b\ne a}F_{ba},\quad
\sum_{b\ne a}F_{ab}\le\Lambda\pi_a.
\tag{F2}
\]

When pi is strictly positive, the instantaneous coarse generator has q_ab=F_ab/pi_a and q_aa=-sum_{b!=a}q_ab. It need not generate the full observed law.

Define the flow entropy

\[
\sigma(F)=\sum_{a< b}(F_{ab}-F_{ba})\log\frac{F_{ab}}{F_{ba}}.
\tag{F3}
\]

Use the usual extended-real conventions on zero flows. Let

\[
\mathcal L_{\Lambda,\nu}(\pi,F)=
\sigma(F)+\Gamma(q;\nu)
\tag{F4}
\]

on the open set where every pi_a and F_ab is positive and q is nonreversible. On the remaining feasible set define L=sigma(F). This extension is only for a conservative confidence-set test; it makes no assertion that the normality penalty is optimal or continuous on every boundary.

Every normal hidden chain in the stated resource class satisfies

\[
\mathcal L_{\Lambda,\nu}(\pi,F)\le\sigma(G)\le S_{\rm cap}.
\tag{F5}
\]

For the positive, nonreversible region this is Theorem D1. Elsewhere it is ordinary log-sum entropy contraction. If some observed label is empty, its rates are not used; the same conservative extension applies.

### 2. A uniform short-lag bias bound

**Lemma F1.** For every stationary hidden generator with exit rates at most Lambda, every deterministic readout, every h>0, and a!=b,

\[
\left|\frac{\Pr(Y_0=a,Y_h=b)}h-F_{ab}\right|
\le\Lambda^2h.
\tag{F6}
\]

This bound does not use normality, a lower bound on hidden stationary masses, or a bound on hidden cardinality.

**Proof.** Uniformize the hidden chain at rate Lambda. Write x=Lambda h, and let P=I+G/Lambda. For distinct labels a,b the contribution from exactly one Poisson event is e^{-x}hF_ab. The contribution R from at least two events satisfies

\[
0\le R\le\pi_a\Pr\{\operatorname{Pois}(x)\ge2\}
\le\pi_a x^2/2.
\]

Thus Pr(Y_0=a,Y_h=b)-hF_ab=R-(1-e^{-x})hF_ab. Both terms being subtracted are nonnegative. The second is at most pi_a x(1-e^{-x})<=pi_a x^2, because F_ab<=Lambda pi_a. Their difference in absolute value is at most their maximum, hence at most pi_a x^2<=Lambda^2h^2. Divide by h. The Lambda=0 case is trivial. QED.

This also improves the two-model flow comparison in D22 to epsilon/h+2Lambda^2h, but the earlier conservative constant is valid and is not needed to state this certificate.

### 3. A confidence-set test with dimension-independent size control

Observe n independent stationary pairs (Y_0^(i),Y_h^(i)) at one chosen lag 0< h<=T. Denote empirical first-symbol frequencies by pi_hat and empirical pair frequencies by J_hat. The two coordinates within a pair need not be independent. Define

\[
\eta_{n,\alpha}=\sqrt{\frac{\log(24/\alpha)}{2n}},\qquad
b_{n,h,\alpha}=\frac{\eta_{n,\alpha}}h+\Lambda^2h,
\quad 0<\alpha<1.
\tag{F7}
\]

Let C_n contain all pairs (pi,F) satisfying (F2), sum_a pi_a=1, and

\[
|\pi_a-\widehat\pi_a|\le\eta_{n,\alpha},\qquad
|F_{ab}-\widehat J_{ab}/h|\le b_{n,h,\alpha}
\quad(a\ne b).
\tag{F8}
\]

All coordinates pi_a are permitted to be zero in this confidence set. This avoids excluding a null model merely because an observed label has very small mass. Use the conservative definition of L at such boundary points.

**Theorem F2 (observable normality-budget rejection certificate).** Reject the hypothesis that the data come from a stationary normal hidden chain with the three stated resource bounds only when

\[
\inf_{(\pi,F)\in C_n}\mathcal L_{\Lambda,\nu}(\pi,F)>S_{\rm cap}.
\tag{F9}
\]

Then the rejection probability is at most alpha, uniformly over every finite hidden dimension and deterministic three-label readout in this null class.

**Proof.** Hoeffding's inequality applied to the three first-symbol indicators and nine pair-atom indicators, followed by a union bound, gives

\[
\Pr\!\left(\max_a|\widehat\pi_a-\pi_a|>\eta_{n,\alpha}
\ \text{or}\ 
\max_{a,b}|\widehat J_{ab}-J_{ab}|>\eta_{n,\alpha}\right)
\le24e^{-2n\eta_{n,\alpha}^2}=\alpha.
\]

On the complementary event, Lemma F1 places the true (pi,F) in C_n. Under the null, (F5) then prevents (F9). QED.

The infimum is over three stationary masses and six off-diagonal flows, with linear feasibility constraints. This is a finite-dimensional certificate, not a proposed optimization over hidden networks. A numerical implementation must use a certified lower bound for this infimum before rejection; an unverified local optimizer cannot guarantee the claimed test size. No numerical optimization implementation or practical sample-size improvement is claimed here.

### 4. Consistency in a fixed entropy interval above visible dissipation

Let Q be a fixed positive, nonnormal three-state target with exit rates at most Lambda, stationary pi^0, and flows F^0_ab=pi^0_a Q_ab. Assume

\[
S_{\rm cap}<\sigma(Q)+\Gamma(Q;\nu).
\tag{F10}
\]

Choose alpha_n=alpha/(n+1)^2 and h_n=T n^{-1/4}. Then h_n->0 and

\[
\eta_{n,\alpha_n}\to0,\qquad
\frac{\eta_{n,\alpha_n}}{h_n}+\Lambda^2h_n
=O_{T,\Lambda,\alpha}(n^{-1/4}\sqrt{\log n})\to0.
\tag{F11}
\]

**Corollary F3.** The test in F9 has size at most alpha_n under every finite normal hidden model in the fixed-budget null, and its rejection probability under the target Q tends to one.

**Proof.** On the concentration event for the target, every point of C_n lies within 2eta of pi^0 and within 2b of F^0, coordinatewise. Hence all of C_n is eventually in a neighborhood with positive masses and flows and nonzero circulation. The functional L is continuous there by the finite-dimensional inverse and norm formulas in D2–D5. The strict margin in (F10) therefore makes its infimum on C_n strictly exceed S_cap for all sufficiently large n. The concentration event has probability at least 1-alpha_n->1. QED.

For the original Q0, Lambda=2 and nu=1/16, the interval includes every fixed budget

\[
\frac{\log45}{9}\le S_{\rm cap}
<\frac{\log45}{9}+\frac1{42336}.
\tag{F12}
\]

This establishes consistent discrimination in a nonempty entropy interval above the visible entropy, with no hidden dimension cap. It does not identify the sharp maximum budget permitting discrimination; the explicit lower bound may be small. A fixed lag is sufficient if one can certify a strict margin after the bias bound in F6; the shrinking-lag statement supplies a general consistency result without assuming such a certificate in advance.

The observations here are independent stationary pairs. A record from one continuous trajectory requires a separate dependence analysis; independent-pair concentration is not silently applied to overlapping pairs from that trajectory. The mechanism uses microscopic normality, rate and mixing restrictions together with observed flows. It does not claim that normality is equilibrium or that ordinary time-reversal tests become invalid.

# Part II. Positive normal dilations and pair-experiment complexity

## Positive normal dilations with sharp pair-experiment complexity

The results below concern observations of one stationary pair from each independent experiment. A complete trajectory, or several pairs from the same trajectory with their joint information retained, is a different experiment.

### 1. Statement and fixed target family

Let q>=3 be a prime power. Write J_q=1 1^T/q and fix a real q-by-(q-1) matrix B with B^T B=I and B^T 1=0. Let A be any real (q-1)-by-(q-1) contraction. Set

\[
C_q=4(q-1),\qquad
\theta=\frac{1}{2(C_q+1)}=\frac{1}{2(4q-3)},
\qquad P_0=J_q+\theta B A B^T.
\tag{P1}
\]

The matrix P_0 is a strictly positive doubly stochastic transition matrix. Indeed each row of B has norm sqrt((q-1)/q), so

\[
(P_0)_{ab}\ge \frac{1-\theta(q-1)}q>0.
\]

Fix c>0, T>0, and Lambda>c. The target generator is Q_0=c(P_0-I), with stationary row pi=1/q. All these objects are fixed independently of the hidden dimension. We assume A is nonnormal. Then P_0 and Q_0 are nonnormal, because their commutators on 1-perp are respectively theta^2[A,A^T] and c^2 theta^2[A,A^T]. This gives an open family of nonnormal targets in a neighborhood of the equal-input generator among generators with uniform stationarity; it is not a theorem for every positive target.

**Theorem P1 (positive finite-state pair dilation).** For every integer k>=2, put

\[
d=q^k,\qquad v=\frac{d-1}{q-1},\qquad m=v-1.
\tag{P2}
\]

There is a d-state strictly positive doubly stochastic normal kernel K_d, and a deterministic readout phi into q labels with exactly uniform marginal, such that

\[
\Pr\{\phi(Z_0)=a,\phi(Z_j)=b\}
=\frac1q(P_0^j)_{ab},\qquad 0\le j\le m,
\tag{P3}
\]

for its stationary discrete chain. Moreover K_d>=J_d/2 entrywise. The continuous generator G_d=c(K_d-I) is normal, has strictly positive off-diagonal rates and exits below c< Lambda, and satisfies

\[
\|\alpha e^{tG_d}-\rho_d\|_{\rm TV}\le e^{-ct/2}
\quad\text{for every initial row alpha and every }t\ge0,
\qquad \rho_d=1/d.
\tag{P4}
\]

Its stationary entropy production obeys

\[
\sigma(G_d)\le c\log(1+2d).
\tag{P5}
\]

For every lag t in [0,T], the stationary observed pair law J_d(t) satisfies

\[
\|J_d(t)-J_0(t)\|_{\rm TV}
\le \xi_d(T):=\Pr\{\operatorname{Pois}(cT)\ge v\}.
\tag{P6}
\]

Thus m is linear in the number of hidden states. The state count is not exponential in this *pair-moment depth*. No equality of all (m+1)-word laws, and no complete-path TV bound of this order, is asserted.

### 2. Finite-field observation subspaces

Let F be the field with d=q^k elements, containing F_q, and let a be a primitive element of F. Regard F as the hidden state set with uniform probability. Let

\[
\phi(x)=\operatorname{Tr}_{F/F_q}(x),\qquad
\phi_j(x)=\operatorname{Tr}_{F/F_q}(a^j x).
\tag{P7}
\]

The trace is a nonzero F_q-linear map. For completeness, the polynomial x+x^q+...+x^{q^{k-1}} has nonzero leading coefficient and degree below q^k, so it cannot vanish on all of F. Its image is contained in F_q, hence nonzero linearity makes it surjective. The pairing (b,x)->Tr(bx) is nondegenerate: if b!=0, multiplication by b is a bijection and the trace functional remains nonzero.

Consequently phi_i and phi_j are independent uniform labels whenever a^{i-j} is not in F_q. To see this without a probability assumption, their two linear functionals are independent: a linear relation between them would, by the nondegenerate trace pairing, imply an F_q-linear relation between a^i and a^j. An independent pair of linear functionals maps uniform F onto uniform F_q^2.

The least positive exponent j with a^j in F_q is v=(d-1)/(q-1), because the cyclic subgroup F_q^* has order q-1. Thus phi_0,...,phi_{v-1} are pairwise independent, although they are not jointly independent.

Choose any enumeration of F_q by the q output labels. Define d-by-(q-1) matrices

\[
(V_j)_{x,b}=\sqrt{q/d}\,B_{\phi_j(x),b},\qquad 0\le j< v.
\tag{P8}
\]

Uniformity and pairwise independence give

\[
V_i^T V_j=\mathbf1_{i=j}I,
\qquad V_j^T\mathbf1=0.
\tag{P9}
\]

There are v(q-1)=d-1 columns, so these subspaces fill the orthogonal complement of the constant vector. Every row of every V_j has the same squared norm

\[
\|(V_j)_{x,\cdot}\|^2=(q-1)/d.
\tag{P10}
\]

Let S be the permutation operator (Sf)(x)=f(ax). Then S V_j=V_{j+1} for j< v-1. Since a^v belongs to F_q^*, there is an orthogonal (q-1)-by-(q-1) matrix R satisfying

\[
S V_{v-1}=V_0 R.
\tag{P11}
\]

It represents the permutation y->a^v y of the output alphabet in the B basis. This endpoint twist is retained; it is not assumed to be the identity.

### 3. A low-rank alteration of the permutation

Write D_A=(I-A^T A)^{1/2} and D_{A^T}=(I-AA^T)^{1/2}. The classical Halmos block

\[
\begin{pmatrix}A&D_{A^T}\\D_A&-A^T\end{pmatrix}
\tag{P12}
\]

is orthogonal. This follows, for example, from a real singular-value decomposition of A: A D_A=D_{A^T} A, and the two diagonal norm identities are the definitions of the defects. This standard block and the finite-power dilation mechanism are attributed inputs, not new claims.

Define U on the orthogonal decomposition from (P9) by fixing the constant vector and setting

\[
\begin{aligned}
U V_0&=V_0 A+V_1D_A,\\
U V_j&=V_{j+1} &&(1\le j\le v-2),\\
U V_{v-1}&=V_0D_{A^T}R-V_1 A^T R.
\end{aligned}
\tag{P13}
\]

The block (P12), followed on its second input by the orthogonal R, shows that U is orthogonal. All other blocks are the unchanged shifts, with orthogonal ranges. Also U1=U^T1=1.

For 0<=j<=v-1, the coefficient of V_0 in U^j V_0 is A^j:

\[
V_0^T U^j V_0=A^j.
\tag{P14}
\]

Indeed a component leaving V_0 enters V_1 and needs v-1 further applications to return. Before power v, the only contributions remaining in V_0 are repeated applications of A. This is the usual finite orthogonal power dilation.

Its placement in the finite-field basis controls every matrix entry. Subtracting S in the original hidden-state coordinates gives

\[
\begin{split}
E:=U-S={}&V_0 A V_0^T
+V_0(D_{A^T}-I)R V_{v-1}^T\\
&+V_1(D_A-I)V_0^T
-V_1 A^T R V_{v-1}^T.
\end{split}
\tag{P15}
\]

Each middle operator has norm at most one. The constant row norms (P10) and Cauchy--Schwarz therefore yield

\[
|E_{xy}|\le \frac{4(q-1)}d=\frac{C_q}d.
\tag{P16}
\]

The range of E is contained in ran(V_0)+ran(V_1), so its rank is at most 2(q-1). U need not be entrywise nonnegative. The bound (P16) is exactly what permits a fixed amount of reset noise to make it stochastic without making the target perturbation vanish as d grows.

### 4. Positivity, normality, moments and physical budgets

Set

\[
K_d=\theta U+(1-\theta)J_d.
\tag{P17}
\]

U fixes the constant vector, so K_d is doubly stochastic once entrywise positivity is established. Equations (P16)--(P17), and S>=0, give

\[
(K_d)_{xy}\ge\frac{1-\theta-\theta C_q}{d}=\frac1{2d}.
\tag{P18}
\]

Since U is orthogonal and commutes with J_d, K_d is real normal. On constants it is the identity, and on the centered subspace it is theta U. Let H be the isometric deterministic-readout embedding,

\[
H_{x,b}=\sqrt{q/d}\,\mathbf1_{\phi(x)=b}.
\]

Then H B=V_0. Using (P14),

\[
H^T K_d^j H=J_q+\theta^j B A^jB^T=P_0^j,
\qquad 0\le j\le v-1.
\tag{P19}
\]

Multiplication by the observed stationary weight 1/q turns (P19) into the pair-law identity (P3).

Because K_d>=J_d/2, write K_d=(J_d+L_d)/2, where L_d is a doubly stochastic kernel. Its reset part commutes with L_d. Therefore

\[
e^{tc(K_d-I)}=e^{-ct/2}e^{(ct/2)(L_d-I)}+(1-e^{-ct/2})J_d,
\]

which proves (P4) without a dimension-dependent prefactor. All off-diagonal rates are at least c/(2d)>0; every exit is c(1-K_{xx})< c.

For the entropy bound put b_q=1-theta+theta C_q. Entrywise,

\[
\frac1{2d}\le (K_d)_{xy}\le\theta S_{xy}+\frac{b_q}{d}
\le\theta+\frac{b_q}{d}.
\]

Thus every forward/backward ratio is at most R_d=2(theta d+b_q). More generally, with kappa=1-theta(1+C_q)=1/2, it is (theta d+b_q)/kappa. For d>=2,

\[
\theta d+b_q\le d+\kappa,
\]

because b_q-kappa=2theta C_q<=2(1-theta)<=(1-theta)d. Hence R_d<=1+2d. Under uniform stationarity,

\[
\begin{aligned}
\sigma(G_d)
&=\frac cd\sum_{x< y}(K_{xy}-K_{yx})\log\frac{K_{xy}}{K_{yx}}\\
&\le \frac cd\sum_{x\ne y}K_{xy}\log R_d
\le c\log(1+2d).
\end{aligned}
\]

The pairwise inequality uses |K_xy-K_yx|<=K_xy+K_yx. This proves (P5). It is an upper budget growing as log d, not a common finite entropy budget.

Uniformization gives

\[
e^{tG_d}=e^{-ct}\sum_{j\ge0}\frac{(ct)^j}{j!}K_d^j,
\qquad
e^{tQ_0}=e^{-ct}\sum_{j\ge0}\frac{(ct)^j}{j!}P_0^j.
\]

The first v terms have identical observed pair laws by (P19). Each remaining pair-law difference has TV at most one. The Poisson tail is increasing in its mean, which proves (P6) simultaneously for every t<=T. This completes the proof of Theorem P1.

### 5. Arbitrary state caps and the same normal null class

For every integer cap D>=q^2, choose k=floor(log_q D), d=q^k and v=(d-1)/(q-1). Then D/q< d<=D. The constructed G_d belongs to the class

\[
\mathcal N_D=\left\{(G,\phi):
\begin{array}{l}
G\text{ is a finite stationary-normal generator with at most }D\text{ states},\\
G_{xy}>0\ (x\ne y),\ \max_x(-G_{xx})<\Lambda,\\
\|\alpha e^{tG}-\rho\|_{\rm TV}\le e^{-ct/2}\quad(\forall\alpha,t\ge0),\\
\sigma(G)\le S_D:=c\log(1+2D)
\end{array}\right\}.
\tag{P20}
\]

The constructed member has exactly uniform hidden and observed stationary laws, but the class in (P20) allows arbitrary positive hidden stationary laws and arbitrary deterministic readouts. The construction is therefore a valid lower-bound alternative against the entire stated class. Its constants Lambda, c/2, c, theta, pi and Q_0 do not change with D.

Write xi_D for the tail in (P6) using this d. For sufficiently large D, v>cT and the elementary Chernoff estimate gives

\[
\xi_D\le e^{-cT}\left(\frac{ecT}{v}\right)^v,
\qquad
\log\frac1{\xi_D}\ge\frac{D\log D}{q(q-1)}-O_{q,c,T}(D).
\tag{P21}
\]

This fills all integer state caps with a constant-ratio field-size choice. No interpolation in the hidden-state count or change of the target is required.

There is also a matching pair-law approximation frontier. Define

\[
e_{\rm pair}(D,T)=\inf_{(G,\phi)\in\mathcal N_D}
\sup_{0\le t\le T}\|J_{G,\phi}(t)-J_0(t)\|_{\rm TV}.
\tag{P21a}
\]

The inherited separation theorem used explicitly in Section 7 supplies the lower bound zeta_D, while (P6) supplies the upper bound xi_D. Equations (P21) and (P26) therefore imply

\[
e_{\rm pair}(D,T)=\exp\{-\Theta_{Q_0,T,q,c}(D\log D)\}.
\tag{P21b}
\]

The supremum includes a finite separating set of lags for the lower bound; the upper construction controls all lags simultaneously. The infimum in this statement is over the entire normal class (P20), not just the finite-field construction.

### 6. The pair-only experiment and adaptive lags

In round i, an experimenter chooses a lag t_i in [0,T], possibly randomly and as a measurable function of all previous observations. A *fresh stationary realization*, independent of earlier realizations conditional on the chosen lag, supplies only the pair (Y_0,Y_{t_i}). The lag is retained in the transcript. A strategy and any final randomized test are the same under the target and the null. No other trajectory information is supplied.

**Proposition P2 (adaptive pair lower bound).** For every such n-round experiment, the transcript distributions under Q_0 and the single constructed normal G_d obey

\[
\|\mathcal L_{Q_0}(\text{transcript})-
\mathcal L_{G_d}(\text{transcript})\|_{\rm TV}\le n\xi_D.
\tag{P22}
\]

In particular, if a test rejects the normal class with probability at most alpha uniformly over N_D, its power at Q_0 is at most alpha+n xi_D.

**Proof.** Conditional on equal past transcripts, use the same randomized lag and couple the new pair maximally. The conditional disagreement probability is at most xi_D, uniformly over every possible chosen lag, by (P6). The probability of any discrepancy in n rounds is at most n xi_D. On the finite pair alphabet the maximal coupling can be chosen measurably from the continuous pair probabilities. Equivalently, the assertion is the usual induction for TV distance of sequential probability kernels. The test inequality follows from the TV bound on expectations of functions in [0,1]. The same constructed null works for every strategy; it is not selected after observing the strategy's random choices. QED.

This argument would be invalid for correlated pairs extracted from one retained trajectory. In that setting the conditional next-pair kernel contains higher-order information and is not controlled by (P6).

### 7. Matching exponential order of pair sample complexity

Fix alpha,beta in (0,1) with alpha+beta<1. Let n_pair(D;alpha,beta) be the smallest number of the independent stationary pair rounds above for which some strategy and test have type-I error at most alpha uniformly over N_D and type-II error at most beta at the fixed Q_0.

**Theorem P3 (pair sample complexity).** For every fixed nonnormal target in (P1),

\[
\log n_{\rm pair}(D;\alpha,\beta)=\Theta_{Q_0,T,q,c,\alpha,\beta}(D\log D).
\tag{P23}
\]

The constants in the two directions are not claimed equal. More explicitly,

\[
\frac{D\log D}{q(q-1)}-O(D)
\le\log n_{\rm pair}(D;\alpha,\beta)
\le6D\log D+O(D).
\tag{P24}
\]

**Lower bound.** Proposition P2 forces

\[
n\ge(1-\alpha-\beta)/\xi_D.
\]

Apply (P21). This lower bound permits arbitrary adaptive lag selection and arbitrary processing of the entire pair transcript.

**Upper bound.** Apply the inherited finite-hidden-state separation theorem to Q_0 with the same cap D and horizon T. With L=Q_0 (uniform stationarity), let

\[
a_0=\lambda_{\max}(LL^T-L^TL)>0,\quad B_0=\|L\|,
\quad \Delta_D=\min\{T/D,a_0/(20B_0^3)\},
\]
\[
\beta_D=a_0\Delta_D^2/2,\quad
A_D=2D(32D/\beta_D)^{D-1},\quad
\zeta_D=\frac{\beta_D}{20q(2A_D+5)}.
\tag{P25}
\]

Against every normal hidden model with at most D states, at least one lag j Delta_D, 1<=j<=D, has pair-law TV discrepancy at least zeta_D. This inherited theorem does not require rate, mixing or entropy bounds, and thus applies to N_D. Also

\[
\log(1/\zeta_D)\le3D\log D+O_{Q_0,T}(D).
\tag{P26}
\]

Use N independent pairs at each of the D predetermined lags. Estimate every q-by-q pair matrix. Classify as target if the maximum TV distance from the target matrices is less than zeta_D/2. If each empirical entry differs from its expectation by at most zeta_D/(2q^2), the empirical TV error for each matrix is at most zeta_D/4; the target and every null are correctly separated. Hoeffding's inequality and a union bound yield, for either error probability,

\[
2Dq^2\exp\{-N\zeta_D^2/(2q^4)\}.
\tag{P27}
\]

It suffices to choose

\[
N=\left\lceil\frac{2q^4}{\zeta_D^2}
\log\frac{2Dq^2}{\min(\alpha,\beta)}\right\rceil,
\qquad n=DN.
\]

Equations (P26)--(P27) prove the upper bound in (P24). The extra factor D correctly charges separately for the D lag experiments; it does not reuse all D pairs from a full trajectory for free. QED.

The matching order in (P23) concerns the logarithm of the required number of independent pair experiments. It is a genuine minimax-order conclusion for this specified information channel and fixed open target family, using the full normal null in (P20). It is not a matching full-path complexity theorem, not an optimal leading constant, and not a fixed-entropy closure theorem.

### 8. Exact finite witness and provenance of ingredients

The companion script uses q=4, k=2 and 3, d=16 and 64. It represents the finite fields directly, checks primitivity, all observation-subspace identities, the orthogonal dilation, entrywise positivity, doubly stochastic normality, and the first 4 and 20 pair moments using exact rational arithmetic. It takes A=(3/5)e_1e_2^T and the three centered Walsh contrasts. Its target kernel is fixed in both examples. It separately computes three-word laws so that pair matching is not mistaken for complete-block matching.

The separate oscillatory diagnostic retains those two original examples and adds q=4, d=16 with

\[
A=\begin{pmatrix}0&3/5&0\\-5/13&0&0\\0&0&0\end{pmatrix}.
\tag{P28}
\]

Its defects are D_A=diag(12/13,4/5,1) and D_{A^T}=diag(4/5,12/13,1). The target generator at c=1 has eigenvalues 0, -1, and -1 plus/minus i sqrt(3/13)/26. Its characteristic polynomial is checked exactly, as are its nonnormal commutator and nonzero fourth centered power. Thus the first four matched pair powers are not an artifact of a nilpotent target. The hidden kernel has minimum entry 1497/27040 and maximum exit 25503/27040<1. Pair TV is zero at powers 1--4 and 101/1930723600 at power 5, whereas its three-word TV is already 101/109850. This exact mismatch illustrates why the result is stated for pair experiments. Its entropy is approximately 0.01907175484589438 at c=1; this decimal is a high-precision diagnostic, not an interval-certified value.

The finite orthogonal power dilation is classical. Levy and Shalit, *Dilation theory in finite dimensions: the possible, the impossible and the unknown*, Rocky Mountain Journal of Mathematics 44(1), 203--221 (2014), DOI https://doi.org/10.1216/RMJ-2014-44-1-203, author manuscript arXiv:1012.4514v2, Section 1, equation (3), Theorem 1.3 and its proof, explicitly give the Halmos block and the linear-dimension finite-power dilation; their historical discussion attributes finite-power dilation to Egervary. The cited author version is available at https://arxiv.org/pdf/1012.4514. The finite-field trace identities are also classical algebra and are proved above for completeness.

The additional construction places this dilation in deterministic finite-alphabet observation coordinates with an entrywise O(1/d) perturbation of a permutation. It yields a fixed-noise strictly positive normal Markov realization and a matching D log D logarithmic sample complexity for adaptive independent pair experiments. The complete-path results and their unresolved general resource gap remain distinct.

# Part III. Exact weighted-cycle path realizations

## Exact finite-window cycle mixtures and resource-controlled normal realizations

The finite-window periodic-mixture principle is classical. This section supplies its constructive proof and derives controlled continuous-time and statistical consequences.

### 1. Exact cyclic representation of any stationary block law

Let the alphabet have size \(r\ge2\), let \(m\ge1\), and let \(\mu\) be a probability on words \(a_0\cdots a_m\) whose first and last \(m\)-symbol marginals agree. Thus \(\mu\) is a nonnegative unit-mass circulation on the de Bruijn graph with vertices \(a_0\cdots a_{m-1}\) and edges \(a_0\cdots a_m\), from its prefix to its suffix. Write \(V\le r^m\) and \(E\le r^{m+1}\) for the numbers of vertices and positive-weight edges.

**Lemma W1 (classical weighted cyclic representation, explicit size).** There are finitely many directed simple cycles \(C_j\), lengths \(1\le\ell_j\le V\), and positive numbers \(h_j\), such that
\[
 \mu(e)=\sum_{j:e\in C_j}h_j,\qquad
 \sum_j\ell_jh_j=1,\qquad k\le E.
\tag{W1}
\]
Consequently there is a finite disjoint union of cyclic words, a permutation \(S\) that advances each word, a positive probability row \(\rho\) constant on each cycle, and a deterministic symbol map \(\phi\), such that the stationary \((m+1)\)-symbol law of \(\phi(S^qZ)\), \(q=0,\ldots,m\), equals \(\mu\) exactly. One can take
\[
 d=\sum_j\ell_j\le EV\le r^{2m+1},\qquad
 \rho_{j,t}=h_j,\qquad w_j:=\ell_jh_j.
\tag{W2}
\]
No rationality assumption or approximation of probabilities is used. In particular this applies to every finite marginal of every stationary alphabet process, and not just to a first-order Markov chain.

**Proof.** Starting from any positive residual edge, follow positive edges. A vertex with a positive incoming edge has a positive outgoing edge by balance. Some vertex repeats because the graph is finite. The repeated segment is a directed simple cycle, of length at most \(V\), allowing a self-loop. Subtract from all cycle edges the smallest residual weight on the cycle. The residual stays nonnegative and balanced, and at least one positive edge disappears. After at most \(E\) steps the residual is zero. This proves the first and third assertions of (W1), and summing over edges proves the second.

For a cycle with vertices \(v_0,\ldots,v_{\ell-1}\), output the first letter of each vertex. The overlap rule on its edges implies that the cyclic output window of length \(m+1\) at phase \(t\) is the edge label starting at \(v_t\). This remains true when \(\ell< m+1\): read the phase indices modulo \(\ell\). Give each phase mass \(h_j\). The edge-window probability is therefore exactly (W1), and total mass is one. Copy phases belonging to different cycles even if their labels coincide. The permutation preserves \(\rho\), which is strictly positive on all retained states. The number-of-states bound follows from \(k\le E\), \(\ell_j\le V\). \(\square\)

**Attribution.** The one-dimensional locally invariant marginal polytope and its periodic-orbit extreme points are covered by Chazottes, Gambaudo, Hochman and Ugalde, *Ergodic Theory and Dynamical Systems* 32(5), 1485–1500 (2012), DOI [10.1017/S0143385711000526](https://doi.org/10.1017/S0143385711000526), Theorem 2 and Section 3; the author version is [arXiv:1011.2442v2](https://arxiv.org/pdf/1011.2442). Lemma W1 is supplied as a direct constructive proof of that classical circulation fact. Its exact representability is not claimed as new. We use the elementary \(EV\) size bound, without claiming optimality.

### 2. Positive normal continuous-time model with exact stationary readout

Let \(Q_0\) be an \(r\)-state row generator with all off-diagonal rates strictly positive and stationary row \(\pi>0\). Fix an exit-rate cap
\[
 \Lambda>b_0:=\max_i(-q^0_{ii}).
\]
Choose fixed constants, depending only on \(Q_0,\Lambda\), by
\[
 \nu=\tfrac12\min\left\{\min_{i\ne j}\frac{q^0_{ij}}{\pi_j},\;\Lambda-b_0\right\}>0,
\quad Q_b=Q_0-\nu(\mathbf1\pi-I),
\tag{W3}
\]
and choose
\[
 \max_i(-q^b_{ii})< c<\Lambda-\nu.
\tag{W4}
\]
This interval is nonempty: \(\max_i(-q^b_{ii})+\nu=\max_i(-q^0_{ii}+\nu\pi_i)<\Lambda\). Then \(P=I+Q_b/c\) has every entry strictly positive and stationary row \(\pi\).

Apply Lemma W1 to the stationary length-\(m+1\) \(P\)-chain law
\[
 \mu(a_0\cdots a_m)=\pi_{a_0}\prod_{q=0}^{m-1}P_{a_qa_{q+1}}.
\tag{W5}
\]
Define a row generator on its disjoint union of cycles by
\[
 G_m=c(S-I)+\nu(\mathbf1\rho-I).
\tag{W6}
\]

**Theorem W2 (controlled weighted-cycle realization).** For every \(m\ge1\), (W6) has at most \(r^{2m+1}\) states and has all of the following properties.

1. Every off-diagonal rate is strictly positive and every exit rate is strictly below \(\Lambda\).
2. Its stationary row is \(\rho>0\), and it is normal in \(L^2(\rho)\).
3. For every initial row \(\alpha\) and every \(t\ge0\),
   \[
   \|\alpha e^{tG_m}-\rho\|_{\rm TV}\le e^{-\nu t}.
   \tag{W7}
   \]
4. The deterministic readout has stationary marginal exactly \(\pi\), without rounding.
5. Let \(X\) be the stationary \(Q_0\)-chain and \(Z\) the stationary \(G_m\)-chain. For every \(T\ge0\), their complete cadlag path laws obey
   \[
   \|\mathcal L(\phi(Z_{[0,T]}))-\mathcal L(X_{[0,T]})\|_{\rm TV}
   \le \delta_m(T),
   \quad
   \delta_m(T):=
   \min\left\{\Pr\{\operatorname{Pois}(cT)\ge m+1\},\;
   (1+\nu T)\left(\frac{c}{c+\nu}\right)^{m+1},\;1\right\}.
   \tag{W8}
   \]
6. With the stationary entropy-production convention of Appendix A,
   \[
   \sigma(G_m)
   =c\sum_{j:\ell_j\ge3}w_j
      \log\left(1+\frac{c\ell_j}{\nu w_j}\right)
   \le c\log\left(1+\frac{cd}{\nu}\right).
   \tag{W9}
   \]

The constants \(c,\nu\) are the same for every \(m\), every accuracy and every time horizon. The nonuniform weights across cycles are permitted by stationary weighted normality; neither ordinary Euclidean normality nor uniform hidden stationarity is asserted.

**Proof of the algebraic properties.** In the \(\rho\)-weighted coordinates, \(S\) is the same permutation matrix because \(\rho\) is constant along each cycle. Thus it is orthogonal. Put \(v=(\sqrt{\rho_i})_i\). The weighted reset matrix is \(vv^T\), an orthogonal projection commuting with \(S\) and \(S^T\) since both fix \(v\). Therefore
\[
 L_m=D_\rho^{1/2}G_mD_\rho^{-1/2}
     =c(S-I)+\nu(vv^T-I)
\]
commutes with its transpose. The stationary equation follows from \(\rho S=\rho\) and \(\rho\mathbf1\rho=\rho\). All off-diagonal rates are at least \(\nu\rho_j>0\). A state in a cycle of length one has exit rate \(\nu(1-\rho_i)\); every other state has exit rate \(c+\nu(1-\rho_i)\). Both are strictly below \(c+\nu<\Lambda\). The commuting semigroups give
\[
 e^{tG_m}=e^{-\nu t}e^{ct(S-I)}+(1-e^{-\nu t})\mathbf1\rho,
\tag{W10}
\]
which proves (W7). The one-symbol marginal in Lemma W1 is \(\pi\).

**Proof of the path bound.** Use independent Poisson clocks: base rate \(c\) and reset rate \(\nu\). The target follows \(P\) at base events and resets independently to \(\pi\) at reset events. Its generator is \(c(P-I)+\nu(\mathbf1\pi-I)=Q_0\). The hidden process follows \(S\) at base events and resets independently to \(\rho\), giving (W6).

At time zero, and after each reset, prepare independently a stationary target \(P\)-prefix of \(m+1\) symbols and a stationary cycle prefix with the same distribution (W5), coupled to be identical with probability one. The future clocks are independent of these prefix pairs. If a prefix is exhausted, extend the target by its usual transition mechanism, and continue the hidden deterministic orbit. On each episode containing at most \(m\) base events, its entire symbol sequence matches. Reset-time symbols also match because the next prefix pair begins with the correct stationary marginal. Shared clock times therefore yield equality of the complete observed cadlag paths unless an episode contains at least \(m+1\) base events.

Such an episode requires at least \(m+1\) base events overall, proving the first bound in (W8). For the second, enumerate the episode starts: time zero and every reset time \(R_j\). After any such start, the probability that the next \(m+1\) combined-clock events are all base events is \(q^{m+1}\), where \(q=c/(c+\nu)\). Letting these future events occur even after time \(T\) only enlarges the failure event. The independent increments/strong Markov property at \(R_j\) give
\[
 \Pr(\text{failure by }T)
 \le q^{m+1}+\sum_{j\ge1}\Pr(R_j\le T)q^{m+1}
 =(1+\nu T)q^{m+1}.
\]
The sum is justified by nonnegativity and the reset-clock mean \(\mathbb E N_T^{\rm reset}=\nu T\). This establishes the second bound without treating reset events as failures. The coupling inequality proves (W8).

**Proof of the entropy identity.** Between distinct cycles, and between non-neighboring states in a cycle, reset fluxes satisfy \(\rho_i\nu\rho_j=\rho_j\nu\rho_i\), so they make zero contribution. A one-cycle contributes no base edge. A two-cycle has equal forward and reverse base rates \(c\), and equal within-cycle stationary masses, so its contribution is also zero. In a cycle of length \(\ell_j\ge3\), each of its \(\ell_j\) unordered neighboring pairs has stationary current \(ch_j\) and flux ratio \(1+c/(\nu h_j)\). The contribution is therefore \(c\ell_jh_j\log(1+c/(\nu h_j))\), which is (W9). To upper-bound it, add the nonnegative same expression for one- and two-cycles and apply Jensen's inequality with weights \(w_j>0\), \(\sum_jw_j=1\):
\[
 \sum_jw_j\log\left(1+\frac{c\ell_j}{\nu w_j}\right)
 \le\log\left(1+\frac c\nu\sum_j\ell_j\right).
\]
This proves (W9), including cases where the hidden model has only one or two states. \(\square\)

### 3. Resource bounds and an impossible lower-bound direction

Let \(T>0\) be fixed, and define \(e_{Q_0,\Lambda,\nu}(D,T)\) as the infimum of the full stationary observed-path TV error over positive normal hidden generators with at most \(D\) states, exit rates below \(\Lambda\), arbitrary deterministic readouts and mixing bound (W7). The class includes nonuniform hidden stationary laws. If the target weighted generator is nonnormal, the earlier finite-cap theorem proves \(e(D,T)>0\) for each fixed \(D\). The new construction bounds how quickly that positive error may vanish with the resource cap.

**Corollary W3 (superpolynomial dimension approximation).** For every integer \(D\ge r^3\), let
\[
 m_D=\left\lfloor\frac{\log D/\log r-1}{2}\right\rfloor.
\]
Then
\[
 e(D,T)\le\delta_{m_D}(T).
\tag{W11}
\]
For \(\lambda=cT>0\) and \(k=m_D+1>\lambda\), a Chernoff bound gives
\[
 e(D,T)\le e^{-\lambda}\left(\frac{e\lambda}{k}\right)^k.
\tag{W12}
\]
Consequently,
\[
 \log e(D,T)\le
 -\frac{\log D}{2\log r}\log\log D+O_{Q_0,\Lambda,T}(\log D),
\tag{W13}
\]
and \(D^p e(D,T)\to0\) for every fixed \(p>0\).

**Proof.** The integer choice ensures \(r^{2m_D+1}\le D\). Apply Theorem W2. Markov's inequality on \(e^{tN}\), with \(N\sim\operatorname{Pois}(\lambda)\) and \(t=\log(k/\lambda)>0\), gives (W12). Inserting \(k=(\log D)/(2\log r)+O(1)\) yields (W13). The final assertion follows because \(\log\log D\to\infty\). \(\square\)

Thus a universal lower bound \(e(D,T)\ge C D^{-p}\), with fixed \(C,p>0\), is false even for a fixed positive-rate nonnormal target, a fixed horizon, a fixed exit-rate cap, a fixed exponential mixing floor and an exact stationary observed marginal. This is a counterexample to that proposed strengthening of the earlier finite-cap estimate. It does not give a matching lower bound to (W13).

**Corollary W4 (accuracy and entropy envelopes).** Write \(L=\log(1/\varepsilon)\). At fixed \(T>0\), for every \(a>1\) and sufficiently small \(\varepsilon\), one can take
\[
 m=\left\lceil\frac{aL}{\log L}\right\rceil,
 \quad d\le\exp\left((2a\log r+o(1))\frac L{\log L}\right),
 \quad\sigma(G_m)\le(2ac\log r+o(1))\frac L{\log L},
\tag{W14}
\]
while obtaining path error at most \(\varepsilon\). For arbitrary \(T\ge0\) and \(0<\varepsilon<1\), it suffices instead to choose an integer \(m\ge1\) with
\[
 m+1\ge\frac{\log((1+\nu T)/\varepsilon)}{\log(1+\nu/c)}.
\tag{W15}
\]
For the asserted resource upper bounds, make the explicit near-minimal choice
\[
R=\frac{\log((1+\nu T)/\varepsilon)}{\log(1+\nu/c)},\qquad
m=\max\{1,\lceil R\rceil-1\}.
\]
It obeys (W15) and \(2m+1\le2R+3\). Thus
\[
d\le r^3\left(\frac{1+\nu T}{\varepsilon}\right)^{2\log r/\log(1+\nu/c)}.
\]
For this choice entropy is bounded by a target-dependent constant times \(1+\log((1+\nu T)/\varepsilon)\). Merely choosing an arbitrarily larger \(m\) in (W15) guarantees the error bound but does not guarantee this resource upper bound.

**Proof.** For (W14), \(k=m+1\) obeys \(k\log(k/(ecT))=aL(1+o(1))\), so (W12) is eventually at most \(e^{-L}\). The dimension and entropy estimates follow from (W2) and (W9). Formula (W15) comes directly from the second bound in (W8). \(\square\)

These are simultaneous upper bounds for one explicit construction, not optimal resource costs. In particular the logarithmic entropy upper bound from the old one-cycle realization is not a sharp necessary order: this construction improves it by \(\log\log(1/\varepsilon)\).

### 4. Growing numbers of finite path experiments

**Corollary W5 (subpolynomial hidden complexity can mask a fixed target).** Fix \(T>0\), and let \(n\to\infty\) independent stationary paths be observed. For every \(a>1\), choose
\[
 m_n=\left\lceil\frac{a\log n}{\log\log n}\right\rceil.
\]
There are positive normal hidden null models with exactly the same stationary observed marginal as \(Q_0\), the same fixed rate and mixing bounds, and resources
\[
 d_n\le\exp\left((2a\log r+o(1))\frac{\log n}{\log\log n}\right)=n^{o(1)},
 \qquad
 \sigma(G_{m_n})\le(2ac\log r+o(1))\frac{\log n}{\log\log n},
\tag{W16}
\]
whose \(n\)-path product law is at TV distance \(o(1)\) from the target product law. Therefore any sequence of tests with size at most \(\alpha\) uniformly over a null class containing these models has target rejection probability at most \(\alpha+o(1)\).

**Proof.** Formula (W12) yields \(\delta_{m_n}(T)\le n^{-a+o(1)}\), so the product TV is at most \(n\delta_{m_n}(T)=n^{1-a+o(1)}\to0\). For any test taking values in \([0,1]\), expectation differences are bounded by this TV. The resource statements follow from Theorem W2. \(\square\)

The null models may change with \(n\). This is uniform, resource-indexed indistinguishability. It does not preclude pointwise consistency for one fixed hidden model, known topology or bounded fixed dimension, and it is not a no-go theorem for detecting nonequilibrium: normal chains may have positive entropy production.

### 5. Exact finite diagnostics and scope of evidence

`verify_weighted_cycles.py` uses Python rational arithmetic to construct the cycle decomposition, to check every length-\(m+1\) block probability, and to verify positivity, stationarity, detailed commutation with the reversed generator, and the symbol marginal in finite examples. It treats cycles of lengths one and two separately in entropy, compares the derived entropy expression with a direct flux sum in ordinary floating arithmetic, and checks the Poisson-run upper bound against an independent finite-state run-count calculation. These finite diagnostics supplement but do not replace the proofs above.

The universal exact-block representation is classical. The results established here concern its normal positive continuous-time realization, finite-horizon resource bounds, a long-horizon renewal estimate, and growing independent experiments. Exact finite diagnostics supplement the general proofs.

# Part III continued. Bidirectional realization with logarithmic word-depth entropy

## Bidirectional normal realizations with logarithmic word-depth entropy cost

The finite periodic-mixture representation used below is the classical circulation result stated and attributed in Lemma W1. The additional step is a positive finite-depth inverse for a weakly backtracking scenery observation operator. No fixed-entropy closure theorem is asserted.

All logarithms are natural. A word of depth n has n+1 letters. Let P be a strictly positive r-state transition matrix, r>=2, with stationary row pi>0, and put

\[
a:=\min_{i,j}P_{ij}>0,\qquad
F_n(w_0\ldots w_n):=\pi_{w_0}\prod_{j=0}^{n-1}P_{w_jw_{j+1}}.
\tag{H1}
\]

### 1. A finite observation operator and its positive inverse

Fix m>=1. Let E_m be the finite-dimensional real vector space of all arrays x_n(w), 0<=n<=m, indexed by words of depth n. Give it the weighted norm

\[
\|x\|_F=\max_{0\le n\le m}\max_w\frac{|x_n(w)|}{F_n(w)}.
\tag{H2}
\]

The denominators are strictly positive. Let V_m be its linear subspace of stationary consistent block families: for every n>=1 and every depth-(n-1) word w,

\[
\sum_b x_n(wb)=x_{n-1}(w)=\sum_b x_n(bw).
\tag{H3}
\]

There is no normalization or positivity condition in the definition of V_m. The Markov family F belongs to V_m and has norm one.

For p=1-q, 0< q<1/2, define a linear operator R_q:E_m->E_m as follows. For each nearest-neighbor walk z=(z_0,...,z_n), z_0=0, with increments +/-1, let b(z) be its number of negative increments, let l(z)=max z-min z, and let u(z)=-min z. A word w of depth n is compatible with z if w_i=w_j whenever z_i=z_j. In that case there is a unique scenery word v of depth l(z), with v_{z_j-min z}=w_j: every integer in the visited interval is visited. Set

\[
(R_qx)_n(w)=\sum_{z:\,w\text{ compatible with }z}
 p^{n-b(z)}q^{b(z)}x_{l(z)}(v(z,w)),
\qquad (R_qx)_0=x_0.
\tag{H4}
\]

For a stationary scenery with block family x, this is exactly the block law seen by an independent walk with probabilities p,q.

**Lemma H1 (a uniform likelihood-ratio bound).** For a compatible pair (z,w), with b=b(z), l=l(z), u=u(z),

\[
\frac{F_l(v(z,w))}{F_n(w)}\le a^{-4b}.
\tag{H5}
\]

**Proof.** If b=0 the walk is monotone increasing, v=w, and the ratio is one. In general, l>=|z_n|>=n-2b, hence n-l<=2b. Also u<=b.

Every one of the l undirected edges in the scenery interval is crossed by the walk. Choose one crossing of each edge, choosing a positive-direction crossing whenever one exists. Let k be the number of edges for which only a negative-direction crossing exists; k<=b. In the quotient F_l(v)/F_n(w), cancel the l chosen transition factors. A chosen positive crossing cancels identically. A chosen negative crossing leaves a quotient P_{v_jv_{j+1}}/P_{v_{j+1}v_j}<=a^{-1}. The n-l unchosen denominator transition factors each give at most a^{-1}. Finally, stationarity gives

\[
\pi_{v_u}\ge\pi_{v_0}\prod_{j=0}^{u-1}P_{v_jv_{j+1}}
\ge\pi_{v_0}a^u.
\]

For u=0 this is equality. Thus the initial-mass quotient is at most a^{-u}. Multiplying the bounds gives a^{-(n-l+k+u)}<=a^{-4b}. This proof also covers repeated scenery letters and a walk whose endpoint is negative. \(\square\)

**Lemma H2 (preservation of stationary consistency).** R_q maps V_m into V_m.

**Proof.** First take a nonnegative x in V_m. Its top block x_m is a nonnegative circulation on the order-m de Bruijn graph. If its mass is positive, the finite periodic-mixture representation of Lemma W1, after normalization and then rescaling, realizes x_m as the top block of a finite nonnegative shift-invariant measure on bi-infinite periodic sceneries. Its lower blocks are exactly x_n by (H3). The zero-mass nonnegative case is zero. An independent nearest-neighbor random walk in a stationary scenery has a stationary colour record: shifting the time origin shifts the scenery by the walk's current position, and its law is unchanged by this integer translation. Its depth-n record uses no more than n+1 consecutive scenery sites, so its block family up to depth m is precisely (H4). That record has consistent stationary marginals, proving the assertion for nonnegative x.

For a general real x in V_m, let U_n(w)=r^{-(n+1)}. Choose M>0 so large that x_m+M U_m is nonnegative. The family x+M U is in V_m, and its lower levels are nonnegative by marginalization. Hence x=(x+M U)-M U is a difference of two nonnegative families in V_m. Linearity proves the claim. \(\square\)

**Theorem H3 (strictly positive finite-depth deconvolution).** Fix m>=1 and choose

\[
0< q\le\frac{a^4}{16m},\qquad p=1-q.
\tag{H6}
\]

There is a unique array mu in E_m with R_q mu=F. It belongs to V_m, has mu_0=pi, and for every 0<=n<=m and every word w,

\[
\frac34 F_n(w)<\mu_n(w)<\frac54 F_n(w).
\tag{H7}
\]

In particular all mu_n are strictly positive probability laws with the required stationary consistency. Thus a random walk with a nonzero reverse probability can reproduce every target Markov block up to depth m exactly, after changing the stationary scenery law.

**Proof.** Put E=R_q-I. The all-positive walk contributes p^n x_n(w). Apply Lemma H1 to every other walk and group them by the number b of negative steps. For each row of E at depth n,

\[
\begin{aligned}
\|E\|_F
&\le\max_{1\le n\le m}
\left[(1-p^n)+\sum_{b=1}^{n}\binom nb p^{n-b}q^b a^{-4b}\right]\\
&=\max_{1\le n\le m}\left[1+(p+qa^{-4})^n-2p^n\right]\\
&\le e^{mq/a^4}-1+2mq.
\end{aligned}
\tag{H8}
\]

Here incompatible walks only remove nonnegative terms, (1-q)^n>=1-nq, and p+qa^{-4}<=1+qa^{-4}. As a<=1, (H6) and e^{1/16}<=1/(1-1/16)=16/15 give

\[
\|E\|_F\le\frac1{15}+\frac18=\frac{23}{120}<\frac15.
\tag{H9}
\]

The finite-dimensional Neumann series (I+E)^{-1}=sum_{j>=0}(-E)^j converges in operator norm. Its unique solution mu=(I+E)^{-1}F obeys

\[
\|\mu-F\|_F\le\frac{\|E\|_F}{1-\|E\|_F}\|F\|_F
\le\frac{23}{97}<\frac14,
\tag{H10}
\]

which proves (H7). By Lemma H2, the restriction R_q:V_m->V_m is a linear endomorphism. It is injective because R_q is invertible on E_m. Since V_m is finite-dimensional, this restriction is surjective. The unique inverse of F in E_m therefore belongs to V_m. Equation (H4) at depth zero gives mu_0=pi; (H3) then makes every mu_n have mass one. This establishes positivity, normalization and consistency without assuming an infinite positive inverse. \(\square\)

For direct finite calculation, the inverse can also be computed depth by depth. The only walks with range n are the two monotone walks. Once mu_0,...,mu_{n-1} are known, let B_n(w) be the sum in (H4) over all other walks and put H_n(w)=F_n(w)-B_n(w). Then

\[
\mu_n(w)=\frac{p^nH_n(w)-q^nH_n(w^{\rm rev})}{p^{2n}-q^{2n}}.
\tag{H11}
\]

The denominator is positive. Formula (H11) is an exact rational algorithm when P,pi,q are rational. It also makes clear why a fixed q for all depths needs a separate positivity theorem: (H6) permits q to decrease with m.

### 2. Positive normal continuous-time realization

Fix a strictly positive off-diagonal target generator Q_0, its stationary row pi, an exit cap Lambda>max_i(-q^0_ii), and the constants c,nu>0 used in (W3)--(W4), so that

\[
P=I+\frac{Q_0-\nu(\mathbf1\pi-I)}c>0,
\qquad c+\nu<\Lambda.
\tag{H12}
\]

The strict inequality on c also ensures positive diagonal entries. Fix these constants for all m, accuracies and time horizons. Let a=min P_ij, take q_m=a^4/(16m) and p_m=1-q_m, and apply Theorem H3. Realize the stationary scenery block mu_m by Lemma W1 on disjoint finite cycles. Let S advance those cycles, let rho be its positive phase weights, and let phi be its deterministic letter readout. Thus S preserves rho and

\[
d_m\le r^{2m+1}.
\tag{H13}
\]

Define

\[
G_m=c\,[p_mS+q_mS^{-1}-I]+\nu(\mathbf1\rho-I).
\tag{H14}
\]

**Theorem H4 (logarithmic entropy in the matched depth).** Every G_m in (H14) has positive off-diagonal rates, exit rates below Lambda, stationary row rho, and is normal in L^2(rho). For every initial row alpha,

\[
\|\alpha e^{tG_m}-\rho\|_{\rm TV}\le e^{-\nu t}.
\tag{H15}
\]

Its stationary observed marginal is exactly pi. Let X be the stationary Q_0 chain and Z the stationary G_m chain. On the entire cadlag path space over [0,T],

\[
\|\mathcal L(\phi(Z_{[0,T]}))-\mathcal L(X_{[0,T]})\|_{\rm TV}
\le\delta_m(T)
:=\min\left\{\Pr\{\operatorname{Pois}(cT)\ge m+1\},
(1+\nu T)\left(\frac{c}{c+\nu}\right)^{m+1},1\right\}.
\tag{H16}
\]

Its entropy production satisfies

\[
\sigma(G_m)\le c(p_m-q_m)\log\frac{p_m}{q_m}
\le c\log\frac{16m}{a^4}.
\tag{H17}
\]

**Proof of normality, positivity, mixing and marginal.** The weighted matrix of S is an orthogonal permutation because rho is constant around each cycle. Its inverse is its transpose. The weighted reset projection vv^T, v_i=sqrt(rho_i), commutes with S and S^{-1}. Consequently every term in the weighted generator commutes with every adjoint term, proving normality. Every off-diagonal rate is at least nu rho_j>0. The total base exit rate is at most c, so every exit is less than c+nu< Lambda. Stationarity follows from rho S=rho and rho S^{-1}=rho. The base Markov semigroup preserves rho and commutes with the reset projection, giving

\[
e^{tG_m}=e^{-\nu t}e^{ct(p_mS+q_mS^{-1}-I)}
+(1-e^{-\nu t})\mathbf1\rho.
\]

This gives (H15). The scenery's one-letter marginal is mu_0=pi by Theorem H3, proving the observed marginal claim.

**Proof of the full-path estimate.** Use a base Poisson clock of rate c and an independent reset clock of rate nu. Between resets the hidden chain moves by S with probability p_m and by S^{-1} with probability q_m at each base event. At the beginning of an episode its phase has law rho. Every walk of at most m base steps visits an interval of at most m+1 consecutive cyclic scenery positions. Lemma W1 matches all such interval block laws to mu, including when a finite cycle wraps; stationarity handles an interval extending left of the initial phase. Equation R_{q_m}mu=F says exactly that the hidden observed prefix of m+1 symbols has the stationary P-chain prefix law.

At time zero and at each reset, couple this entire hidden prefix with an identical stationary target P prefix. The target evolves with P at base events and independently resets to pi, hence has generator Q_0. The hidden phase and its direction coins have their correct marginal law; after the prepared prefix ends, continue both processes by their respective ordinary transition mechanisms. Clocks are sampled independently of prefix pairs. The observed paths coincide whenever no episode has more than m base events. This event is guaranteed if the total base count is at most m, yielding the Poisson bound.

Alternatively, from time zero or any reset start, the probability that the next m+1 combined-clock events are all base events is (c/(c+nu))^{m+1}. Allowing these events to occur after T enlarges the failure event. By independent increments at reset stopping times and the expected number 1+nu T of episode starts by T, the union bound gives the second term in (H16). Nonnegative summation justifies summing over all reset starts. Reset events themselves are coupled successfully and are not failures. The coupling inequality gives full cadlag-path total variation, including jump times.

**Proof of the entropy estimate.** Let a cycle have length l, phase mass h and cycle mass w=lh. Lengths one and two contribute zero: the former has no base edge, and for the latter S=S^{-1} on the cycle, so the base rates in both directions are c. If l>=3, each adjacent unordered pair has stationary current c(p_m-q_m)h, and forward/reverse flux ratio

\[
\frac{cp_m+\nu h}{cq_m+\nu h}\le\frac{p_m}{q_m}.
\]

All remaining reset flows are reversible. Therefore the exact entropy formula is

\[
\sigma(G_m)=c(p_m-q_m)\sum_{j:\,l_j\ge3}w_j
\log\frac{cp_m+\nu h_j}{cq_m+\nu h_j}.
\tag{H18}
\]

The retained cycle masses sum to at most one. This gives the first bound in (H17); p_m-q_m<=1 and p_m<=1 give the second using q_m=a^4/(16m). \(\square\)

The entropy mechanism is different from the one-way permutation-reset family. A direct reverse base rate c q_m prevents a tiny phase mass rho_i from imposing a log(1/rho_i) entropy cost on its forward cycle edge. The earlier E6--E8 lower bounds concern the one-way generator and deterministic S words matching the target. Here the scenery words are mu rather than F, and random forward/backward observations match F. There is no contradiction with those architecture-specific lower bounds.

### 3. Accuracy, experimental and entropy-budget consequences

**Corollary H5 (double-logarithmic accuracy cost).** Fix T>0, let L=log(1/epsilon), and fix A>1. For sufficiently small epsilon, choose

\[
m=\left\lceil\frac{A L}{\log L}\right\rceil.
\]

The models in Theorem H4 have full-path error at most epsilon and satisfy

\[
\log d_m\le(2A\log r+o(1))\frac L{\log L},
\qquad
\sigma(G_m)\le c[\log L-\log\log L+O_{P,A}(1)].
\tag{H19}
\]

In particular sigma=O(log log(1/epsilon)). For arbitrary T>=0 and 0< epsilon<1, let

\[
R=\frac{\log((1+\nu T)/\varepsilon)}{\log(1+\nu/c)},
\qquad m=\max\{1,\lceil R\rceil-1\}.
\]

Then the episode bound gives error at most epsilon, d is at most a fixed power of (1+nu T)/epsilon, and

\[
\sigma(G_m)\le O_{P,c,\nu}\!\left(1+\log\bigl(1+\log((1+\nu T)/\varepsilon)\bigr)\right).
\tag{H20}
\]

**Proof.** For fixed T, the Poisson Chernoff bound is at most e^{-cT}(ecT/(m+1))^{m+1}. The chosen m makes its logarithm -A L(1+o(1)), hence eventually at most -L. Equations (H13) and (H17), with log m=log L-log log L+log A+o(1), give (H19). The explicit minimal integer choice in the long-window statement both ensures m+1>=R and bounds m by 1+R. Substitute these bounds in (H13), (H16) and (H17) to obtain (H20). \(\square\)

**Corollary H6 (growing independent experiments with much smaller entropy).** For n independent stationary paths of a fixed duration T>0, choose m_n=ceil(A log n/log log n), A>1. The product path law of normal hidden models from Theorem H4 is at TV distance at most n^{1-A+o(1)} from the target product law, while

\[
d_n\le\exp\!\left((2A\log r+o(1))\frac{\log n}{\log\log n}\right)=n^{o(1)},
\qquad \sigma(G_{m_n})=O(\log\log n).
\tag{H21}
\]

Thus uniform-size testing against a null class containing these models has target power at most its size plus o(1). The hidden model may vary with n; this is not a claim about pointwise consistency for a single fixed model or about arbitrary long single-trajectory experiments. The proof is the product-TV inequality n delta_{m_n}(T), followed by Theorem H4.

For the uniform target family in U1, let a_Q>0 be the common lower off-diagonal rate and let B be the common target exit cap. The common c,nu in U1 satisfy c>B and nu<=a_Q/2. Hence every uniformized entry has the common positive lower bound

\[
a_0=\min\left\{\frac{a_Q}{2c},\;1-\frac Bc\right\}>0.
\tag{H22}
\]

Use q_m=a_0^4/(16m); the same proof is uniform in the target. For the state budget D and m_D=floor((log D/log r-1)/2)>=1, the normal approximants lie in the simultaneous entropy budget

\[
S_D=c\log(16m_D/a_0^4)=O(\log\log D),
\tag{H23}
\]

while retaining the superpolynomial error envelope and the impossibility of uniformly distinguishing with any fixed polynomial number of independent fixed-window experiments. The measurable finite inversion (H11) and deterministic cycle-selection rule provide a measurable target-indexed construction.

**Corollary H7 (a large-entropy budget envelope, not closure at fixed entropy).** For fixed Q_0,Lambda,c,nu and T>0, let S tend to infinity and choose

\[
m(S)=\left\lfloor\frac{a^4}{16}e^{S/c}\right\rfloor.
\tag{H24}
\]

For all sufficiently large S this is at least one. Then sigma(G_{m(S)})<=S,

\[
\log d_{m(S)}=O(e^{S/c}),\qquad
\delta_{m(S)}(T)\le\exp[-\Omega(S e^{S/c})].
\tag{H25}
\]

Indeed m(S)=(a^4/16+o(1))e^{S/c}, and the Poisson logarithmic upper bound is -(m+1)log((m+1)/(ecT))-cT. For large S, both m and log((m+1)/(ecT)) are bounded below by fixed positive multiples of e^{S/c} and S, respectively. This proves (H25). It gives a quantitative upper envelope as S increases. For any one fixed finite S it supplies one finite positive error bound; it does not make that error zero, establish closure, or provide a matching general lower rate. When T=0, the exact one-label marginal gives delta_m(0)=0 directly; no logarithmic Poisson estimate is needed, and the bound in (H25) holds trivially. The positive upper bound for T>0 does not assert that the actual error is positive for every special target.

### 4. Limits and provenance

The proof of H3 uses a finite-dimensional Neumann argument, not a conjectural infinite Gibbs inverse. The admissible q_m decreases at least as 1/m in the proved uniform construction, and its entropy budget diverges logarithmically. Whether one can hold q>0 fixed while all inverse block probabilities stay nonnegative remains open here. Finite-depth floating examples are only diagnostics of that separate question.

The periodic-mixture input is the classical one-dimensional circulation result from Chazottes, Gambaudo, Hochman and Ugalde, *Ergodic Theory and Dynamical Systems* 32(5), 1485--1500 (2012), DOI 10.1017/S0143385711000526, Theorem 2 and Section 3. The likelihood-ratio inverse and its entropy consequence are separate from that classical representation theorem; no global priority claim is made. Blachere, den Hollander and Steif, *Annals of Probability* 39(5), 2018--2041 (2011), DOI 10.1214/11-AOP664, Theorem 1.3(i) and Section 2 concern regularity of colour-record conditional laws for strongly biased walks in binary iid scenery. They do not assert the positive inverse in H3 or a fixed-entropy realization of an arbitrary Markov target.

# Part III continued. Uniform target families and inherited experimental bounds

## Uniform simulation and testing bounds on positive generator families

The exact-cycle construction also permits the rate and mixing constants to be chosen before a target is selected from a positive rate family. This is a consequence of the construction, not a separate exact-normal-lumpability claim.

Fix an alphabet size $r\ge2$, numbers $a,B>0$, and $\Lambda>B$. Let $\mathcal Q(a,B)$ consist of all row generators $Q$ with $q_{ij}\ge a$ for $i\ne j$ and $\max_i(-q_{ii})\le B$. Assume this class is nonempty. Each generator has its unique positive stationary row $\pi_Q$. Put
\[
\nu=\tfrac12\min\{a,\Lambda-B\},\qquad
c=\tfrac12(B+\Lambda-\nu).
\tag{U1}
\]
Then $0<\nu<\Lambda-B$, $B< c<\Lambda-\nu$, and
$Q_b=Q-\nu(\mathbf1\pi_Q-I)$ has all off-diagonal entries positive and maximum exit rate at most $B$. Therefore the weighted-cycle construction applies with the same $c,\nu$ to every $Q\in\mathcal Q(a,B)$.

For each $m\ge1$ and $Q\in\mathcal Q(a,B)$ there is a positive stationary-normal hidden generator $G_{Q,m}$ and deterministic readout with
\[
d_{Q,m}\le r^{2m+1},\quad
\sigma(G_{Q,m})\le c\log(1+cr^{2m+1}/\nu),
\tag{U2}
\]
exit rates below $\Lambda$, total-variation mixing bound $e^{-\nu t}$, exact stationary readout $\pi_Q$, and
\[
\sup_{Q\in\mathcal Q(a,B)}
\|P_Q^T-P_{G_{Q,m},\phi}^{T}\|_{\rm TV}
\le\delta_m(T).
\tag{U3}
\]
Here $P^T$ denotes the full stationary readout-path law on $[0,T]$, and $\delta_m$ is (W8). All bounds are uniform over this entire generator family. A deterministic lexicographic cycle-removal algorithm gives a measurable choice of the finite realization: the stationary row is a rational continuous function of the positive rates, and each of the finitely many possible removal steps uses only comparisons, minima, addition and subtraction. Vanishing residual edges are omitted; no zero stationary state is retained.

### A no-polynomial-replication theorem

Fix $T>0$ and $p>0$. For $D\ge r^3$, let $m_D=\lfloor(\log_r D-1)/2\rfloor$ and
\[
S_D=c\log(1+cD/\nu).
\]
Let $\mathcal N_D$ be the class of deterministic observations of positive stationary-normal hidden generators with at most $D$ states, exit rates below $\Lambda$, mixing bound $e^{-\nu t}$, and entropy production at most $S_D$. For any integer $n_D\le D^p$ and any randomized test $0\le\psi_D\le1$ based on $n_D$ independent stationary paths of length $T$,
\[
\sup_{N\in\mathcal N_D}\mathbb E_{N^{\otimes n_D}}\psi_D\le\alpha_D
\quad\Longrightarrow\quad
\sup_{Q\in\mathcal Q(a,B)}\mathbb E_{(P_Q^T)^{\otimes n_D}}\psi_D
\le\alpha_D+n_D\delta_{m_D}(T)=\alpha_D+o(1).
\tag{U4}
\]
In particular the same holds on every nonempty nonnormal subfamily of $\mathcal Q(a,B)$. The output marginal of the comparison normal model equals the target marginal separately for each $Q$.

**Proof.** For each $Q$, use $G_{Q,m_D}$, which belongs to $\mathcal N_D$ by (U2). A product coupling gives total-variation distance at most $n_D\delta_{m_D}(T)$. Expectations of $[0,1]$-valued tests differ by at most that distance. The fixed-$T$ Poisson estimate (W13) makes $D^p\delta_{m_D}(T)\to0$, independently of $Q$ since $c$ is common. Taking the supremum proves (U4). $\square$

Complete paths contain all sampled values and jump-time information available from the given readout. Consequently (U4) also applies after any common observation channel or data-dependent sampling rule that is a measurable function of these paths and independent additional randomization. It makes no claim about interventions that change the hidden dynamics or change the readout partition.

### Fixed-window replication and one long trajectory are distinct experiments

For fixed $T$ and $n$ growing, choosing $m=\lceil b\log n/\log\log n\rceil$, $b>1$, gives the previously stated $n^{o(1)}$ hidden-state and $O(\log n/\log\log n)$ entropy envelope uniformly on $\mathcal Q(a,B)$. The difficult normal model may depend on $n$ and on $Q$.

For one continuous path with increasing horizon $T_D$, the same conclusion follows only when the actual bound $\delta_{m_D}(T_D)$ tends to zero. For example, the episode bound suffices if $(1+\nu T_D)(c/(c+\nu))^{m_D+1}\to0$. This includes $T_D=D^q$ for $0< q<\log(1+\nu/c)/(2\log r)$. No claim is made for arbitrary polynomially growing continuous horizons.

# Part IV. The one-way architecture lower bounds

## Entropy cost of permutation--reset realizations

### Scope

This is a proved resource lower bound for the explicit permutation--reset family used in the new upper construction. It is **not** a lower bound for all stationary-normal hidden chains. In particular, it does not settle whether a common entropy-production budget makes the entire normal hidden class closed in finite-horizon total variation.

Let a finite permutation `s` preserve a strictly positive stationary row `rho`: rho[s(i)]=rho[i]. Let S be its transition matrix and put

\[
G=c(S-I)+\nu(\mathbf 1\rho-I),\qquad c,\nu>0.
\]

The matrix G is rho-normal, and its off-diagonal rates are positive. Let phi map the hidden states to an alphabet of size r>=2. If I has law rho, let

\[
W_m=(\phi(I),\phi(sI),\ldots,\phi(s^mI)).
\]

All logarithms are natural. Write h2 for binary entropy and sigma for stationary entropy production per unit time, with each unordered edge counted once.

### Proposition E1: exact entropy-production identity

Let L be the union of permutation cycles of length at least three. Then

\[
\frac{\sigma(G)}c
=\sum_{i\in L}\rho_i\log\left(1+\frac{c}{\nu\rho_i}\right).
\tag{E1}
\]

Cycles of length one or two contribute zero. Edges not belonging to a directed permutation cycle also contribute zero.

**Proof.** For i in a cycle of length at least three and j=s(i), the forward and reverse stationary fluxes are rho_i(c+nu rho_j) and rho_j nu rho_i. Since rho_j=rho_i, their current is c rho_i and their ratio is 1+c/(nu rho_i). Distinct i in such cycles label distinct unordered forward/reverse edge pairs, including when the cycle has length three. In a two-cycle both directions acquire the same c rate, while loops do not contribute. The reset flows rho_i nu rho_j are symmetric on every remaining pair. Summing proves (E1).

### Proposition E2: a word-entropy lower bound

For every m>=1, without an injectivity requirement on phi,

\[
\frac{\sigma(G)}c
\ge H(W_m)-2\log r-\frac1e
   +\min\left\{0,\log\frac c\nu\right\}.
\tag{E2}
\]

The constant is intentionally conservative. It is independent of m, of the number and lengths of cycles, and of min rho.

**Proof.** Let A=1_{I in L} and alpha=P(A=0). If A=0, then W_m is periodic with period at most two and takes at most r^2 different values. Therefore

\[
H(W_m)\le h_2(\alpha)+2\alpha\log r
                    +(1-\alpha)H(I\mid A=1).
\tag{E3}
\]

The convention is that the last term is zero when alpha=1. From (E1) and log(1+x)>=log x,

\[
\frac{\sigma(G)}c
\ge (1-\alpha)H(I\mid A=1)
    -(1-\alpha)\log(1-\alpha)
    +(1-\alpha)\log(c/\nu).
\tag{E4}
\]

Combining (E3) and (E4), using 0 log 0=0, yields the stronger displayed inequality

\[
\frac{\sigma(G)}c\ge H(W_m)-2\alpha\log r
                         +\alpha\log\alpha
                         +(1-\alpha)\log(c/\nu).
\tag{E5}
\]

Now 2alpha log r<=2 log r, alpha log alpha>=-1/e, and (1-alpha)log(c/nu)>=min{0,log(c/nu)}. These prove (E2), including alpha=0 and alpha=1 by continuity.

### Corollary E3: sharp order for exact and approximate word encoders

Let P be a fixed strictly positive r-state transition matrix with stationary row pi, and let

\[
h(P)=-\sum_{a,b}\pi_aP_{ab}\log P_{ab}>0.
\]

If the law of W_m is exactly the stationary P-word law of length m+1, then

\[
\sigma(G)\ge c\,[H(\pi)+m h(P)-C_{r,c,\nu}],\qquad
C_{r,c,\nu}=2\log r+e^{-1}+\max\{0,\log(\nu/c)\}.
\tag{E6}
\]

Every target word has positive probability. Since each hidden state determines one word, the number D of hidden states obeys

\[
D\ge r^{m+1}.
\tag{E7}
\]

If instead the two word laws have TV distance at most delta, 0<=delta<=1-1/r^{m+1}, then

\[
\sigma(G)\ge c\,[H(\pi)+m h(P)
-\delta(m+1)\log r-h_2(\delta)-C_{r,c,\nu}].
\tag{E8}
\]

**Proof.** Stationary Markov entropy is H(pi)+m h(P). Substitute in (E2) for (E6). The support argument proves (E7). For (E8), set N=r^{m+1} and let eta be the actual total-variation distance, so 0<=eta<=delta<=1-1/N. A maximal coupling has mismatch probability eta. The chain rule gives |H(W)-H(W')|<=h2(eta)+eta log(N-1). The function f(x)=h2(x)+x log(N-1) is increasing on [0,1-1/N], since its derivative on the interior is log((N-1)(1-x)/x)>=0. Hence the last bound is at most h2(delta)+delta log(N-1)<=h2(delta)+delta(m+1)log r. Substitute the lower entropy bound in (E2).

For fixed strictly positive P and fixed c,nu>0, in the exact-word permutation--reset class the new real-circulation upper construction has log D=O(m) and sigma=O(m), while (E6)--(E7) give log D=Omega(m) and sigma=Omega(m). Thus the **orders of the resources in the matched word depth m are optimal inside this family**. This does not prove optimal costs as functions of continuous-path error epsilon for all such encoders, because an arbitrary accurate continuous-path encoder need not match every uniformized word law. It also does not prove optimality among all normal hidden chains.

### Unresolved broader questions

1. The new three-label theorem D1 supplies a positive extra-entropy floor under a common symmetric spectral-gap bound, and D6 turns it into a fixed-budget path obstruction with an exit-rate cap. Whether every larger fixed entropy budget separates remains unresolved; the one-way lower bound in this section does not decide that question.
2. Adding a fixed reverse rate to a shift creates memory for a Markov scenery. This observation does not rule out using a non-Markov scenery to compensate for the backtracking law.
3. Ordinary time-reversal relative-entropy lower bounds apply to arbitrary hidden models. They do not by themselves yield a normality-specific positive separation.
4. Neither minimum stationary mass nor hidden cardinality follows from an entropy budget: arbitrarily large independent reversible factors preserve entropy production.


# Part IV continued. The finite-cap separation theorem

## Explicit fixed-horizon separation and a sufficient testing regime

This note makes the earlier finite-cap theorem quantitative in the observation horizon. The underlying interpolation and compression estimates are inherited from Appendices B and C. The consequence below is not claimed to close the gap to the new constructive upper envelope.

Let $Q_0$ be a stationary finite target generator with strictly positive stationary row $\pi$, and put $L=D_\pi^{1/2}Q_0D_\pi^{-1/2}$. Assume $L$ is nonnormal. Write
\[
a=\lambda_{\max}(LL^*-L^*L)>0,\quad B=\|L\|>0,
\quad\pi_*=\min_i\pi_i.
\]
Fix $T>0$ and a hidden-state cap $D\ge2$. Define
\[
\Delta_D=\min\{T/D,a/(20B^3)\},\quad
\beta_D=\tfrac12a\Delta_D^2,\quad
A_D=2D(32D/\beta_D)^{D-1},
\]
\[
\zeta_D=\frac{\pi_*\beta_D}{20(2A_D+5)}.
\tag{Q1}
\]
Every deterministic observation of a stationary normal finite CTMC with at most $D$ states has full-path TV distance from the target on $[0,T]$ at least $\zeta_D$. No hidden exit-rate bound, entropy bound, mixing bound or lower stationary-mass bound is needed for this lower bound.

### Proof of an explicit nonnormal sampling interval

The target semigroup is a contraction in the stationary norm. For $R_t=e^{tL}-I-tL$,
\[
\|R_t\|\le\tfrac12t^2B^2e^{tB}.
\]
Expanding the commutator gives
\[
\|[e^{tL},e^{tL^*}]-t^2[L,L^*]\|
\le4tB\|R_t\|+2\|R_t\|^2
\le 2t^3B^3e^{tB}+\tfrac12t^4B^4e^{2tB}.
\tag{Q2}
\]
For $tB\le1$, the last expression is at most $10t^3B^3$. Since $a\le2B^2$, the choice $t=\Delta_D$ gives $tB\le1/10$ and $10tB^3\le a/2$. Weyl's elementary maximum-eigenvalue bound therefore yields
\[
\lambda_{\max}([e^{\Delta_DL},e^{\Delta_DL^*}])
\ge \tfrac12a\Delta_D^2=\beta_D>0.
\tag{Q3}
\]
In particular $0<\beta_D<1$.

Apply the previously proved cluster-contour interpolation/compression theorem to the target transition $e^{\Delta_DQ_0}$ and the sampled normal hidden transition. That theorem's proof can use any positive lower bound $\beta_D$ for the target commutator eigenvalue: take cluster scale $\beta_D/(4D)$ and approximation tolerance $\beta_D/4$. It gives at least $\zeta_D$ pair-law TV error at one of the lags $\Delta_D,\ldots,D\Delta_D$. All lags lie in $[0,T]$, and each pair law is a measurable projection of the whole path. This proves (Q1). Hidden states of zero stationary mass may first be removed; a finite normal weighted transition on the positive stationary support remains the model to which the previous theorem applies. $\square$

### Consequence for increasing hidden dimension

For fixed target and $T$, eventually $\Delta_D=T/D$ and $\beta_D=aT^2/(2D^2)$. Substituting in (Q1) gives
\[
\log(1/\zeta_D)\le3D\log D+O_{Q_0,T}(D).
\tag{Q4}
\]
Hence the earlier lower bound and the new normal-clock upper bound provide different, explicit sufficient regimes; they are not a matching minimax pair.

Let the target have $r$ observed states, and let $n$ independent stationary paths of length $T$ be available. For each lag $k\Delta_D$, $1\le k\le D$, estimate its $r\times r$ joint probability matrix $J_k$ empirically. Classify as target when
\[
\max_{1\le k\le D}\|\widehat J_k-J_k^0\|_{\rm TV}<\zeta_D/2.
\]
If every empirical entry differs from its expectation by at most $\zeta_D/(2r^2)$, every empirical matrix is within $\zeta_D/4$ of its true joint law. The triangle inequality then separates the target from every normal null with at most $D$ states. Hoeffding's inequality and a union bound over $Dr^2$ entries show that each error probability is at most
\[
2Dr^2\exp\{-n\zeta_D^2/(2r^4)\}.
\tag{Q5}
\]
Thus $n\ge(2r^4/\zeta_D^2)\log(2Dr^2/\alpha)$ suffices for both errors to be at most $\alpha$.

In particular, if $D=D_n$ satisfies $D_n\log(D_n+1)=o(\log n)$, both errors tend to zero. This is a sufficient consistency regime at fixed $T$; the target and its stationary distribution are treated as known. In contrast, the new construction shows uniform indistinguishability for a specific faster-growing budget $D_n=\exp(O(\log n/\log\log n))$ even with fixed hidden rate and mixing controls and a sublogarithmic entropy-production budget. The intervening region, and the exact threshold, remain unresolved.

# Part IV continued. The classical low-entropy endpoint

## A classical low-entropy obstruction, with an explicit TV certificate

This note spells out the standard time-reversal relative-entropy obstruction so that the new normal-realization upper bound is not misread as removing all entropy-budget restrictions. The result holds for every hidden stationary finite CTMC and is **not a new normality-specific theorem**. Its ingredients are the path relative-entropy identity for entropy production, data processing, and the variational formula for relative entropy.

Let X be a fixed stationary r-state CTMC with positive stationary row pi and strictly positive off-diagonal generator Q. Fix 0< h<=T and define

\[
J^0_h(a,b)=\pi_a(e^{hQ})_{ab},\quad
d_h=D(J^0_h\Vert (J^0_h)^T),\quad
K_h=\max_{a,b}\left|\log\frac{J^0_h(a,b)}{J^0_h(b,a)}\right|.
\]

All entries are positive, so K_h is finite. Let Y be a deterministic observation of any stationary finite CTMC G with entropy-production rate sigma(G)<=S. Assume its entire observed path law on [0,T] is within TV distance epsilon of that of X. Then

\[
d_h-hS\le 2K_h\varepsilon+
\log\left(1+(e^{K_h}-e^{-K_h})\varepsilon\right).
\tag{L1}
\]

Whenever K_h>0 this yields

\[
\varepsilon\ge
\frac{(d_h-hS)_+}{2K_h+e^{K_h}-e^{-K_h}}.
\tag{L2}
\]

**Proof.** Let J_h be the two-time law of Y. Marginalization gives TV(J_h,J_h^0)<=epsilon. Stationary path time reversal of G has relative entropy h sigma(G) on [0,h]; projecting to the two observed endpoints gives

\[
D(J_h\Vert J_h^T)\le h\sigma(G)\le hS.
\]

Take f(a,b)=log(J_h^0(a,b)/J_h^0(b,a)). The variational relative-entropy inequality gives

\[
D(J_h\Vert J_h^T)\ge E_{J_h}f-\log E_{J_h^T}e^f.
\]

Here E_{J_h^0} f=d_h and E_{(J_h^0)^T}e^f=1. The oscillations of f and e^f are at most 2K_h and e^{K_h}-e^{-K_h}. Total variation therefore bounds the expectation changes by their oscillations times epsilon, proving (L1). Use log(1+x)<=x for (L2). The proof also covers non-full-support J_h by the usual extended-real variational inequality.

As h decreases to zero,

\[
\frac{d_h}{h}\longrightarrow
\sigma(Q)=\sum_{a< b}(\pi_aq_{ab}-\pi_bq_{ba})
                         \log\frac{\pi_aq_{ab}}{\pi_bq_{ba}}.
\tag{L3}
\]

This follows by expanding off-diagonal transition probabilities hq_ab+O(h^2); the diagonal terms contribute zero because J_h^0(a,a) equals its transpose. If S< sigma(Q), choose a sufficiently small fixed h<=T so d_h>hS. Then K_h>0 and (L2) is a strictly positive separation certificate. Normality, hidden dimension, hidden minimum mass, mixing, and exit-rate bounds are unnecessary.

This identifies only the lower-budget region S< sigma(Q). It does not settle the finite-horizon closure of normal hidden CTMCs for any fixed S>=sigma(Q), nor a sharp entropy divergence rate required for approximation. The new constructive upper bounds and the permutation-reset word-entropy lower bounds must retain those qualifications.

Theorem D1 and Corollary D6 separately establish a normality-specific obstruction in a nonempty interval above sigma(Q), for positive nonnormal three-state targets with common spectral-gap and rate bounds. That extra conclusion uses the new structural argument, not the classical time-reversal argument in this section. Larger fixed entropy budgets remain unresolved.

# Remaining boundaries

The entropy penalty concerns three observed labels and stationary occupancies as well as instantaneous fluxes. Its sharp mixing-floor order concerns those exact data, not full-path approximation. The positive fixed-entropy separation interval is nonempty but does not cover every larger fixed budget. The pair-experiment theorem resolves a particular observation channel and a fixed open target family; it does not prove the same sample complexity for retained complete paths. The bidirectional complete-path construction supplies an upper resource envelope with a backwards probability that decreases with depth. It does not prove a positive infinite inverse scenery at one fixed backward probability, nor bounded-entropy closure. The one-way architecture entropy lower bound remains valid for its stated class and does not contradict the two-way inverse construction. The optimal full-path dimension and entropy costs across all normal architectures remain open. No arbitrary-intervention, known-topology, or dependent single-trajectory testing conclusion is silently inferred.

Finite exact algebraic checks and numerical entropy diagnostics supplement the universal written proofs. They do not certify every mathematical statement by enumeration. Numerical transcendental values are not interval-certified unless explicitly so labeled. No proof-assistant verification or external peer review is asserted.

# Appendix A. Three-state thermodynamics and hidden observations

This appendix gives the complete three-state thermodynamic arguments and the original hidden-observation results. Its local section and equation numbering is retained. The new resource results in Parts I--IV build on, and preserve, these mathematical statements.


## Abstract

Consider three-state continuous-time Markov jump generators with a prescribed strictly positive stationary distribution and prescribed eigenvalues $0,-u\pm i\omega$, where $u,\omega>0$. We characterize the loss caused by requiring the generator to commute with its stationary time reversal. Writing $p=\pi_1\pi_2\pi_3$ and $\kappa=\max_i\pi_i/\sqrt p$, the normal class requires $u>\kappa\omega$, strictly more damping than the unrestricted class whenever stationarity is nonuniform. More strongly, every entropy-production minimizer is nonnormal for every nonuniform stationary distribution, including parameters for which normal generators exist. At fixed nonuniform stationarity and frequency, the normal entropy diverges logarithmically as $u\downarrow\kappa\omega$, with coefficient $2r\sqrt p\,\omega$, where $r$ counts the largest stationary probabilities; the unrestricted optimum converges to a finite positive limit. Thus neither an additive nor a multiplicative bound controls the cost of enforcing normality. We give a sharp two-dimensional convex certificate for unavoidable nonnormality, an explicit commutator lower bound, and the strictly convex entropy frontier under a squared-anisotropy budget. Reversible negative-spectrum sampled matrices can force every finite-entropy embedding to be nonnormal. Two exact positive-rate matrices separately test a published embedding threshold and a later dimension assertion. The classical unrestricted threshold and previously obtained entropy convexity are explicitly attributed and re-proved. A further construction shows that any stationary positive finite-state Markov path law on a finite horizon can be approximated in total variation by a positive finite normal hidden CTMC, with uniform exit-rate and target-dependent mixing control. Its finite dimension and entropy costs are explicit; classical periodic approximation, normal lumpability and testing principles retain their attribution.

**Keywords:** Markov embedding; stochastic thermodynamics; entropy production; stationary normality; convex optimization; nonorthogonal modes.

## Introduction and contribution boundary

The eigenvalues of a stochastic generator specify its exponential decay and oscillation rates, but do not specify its eigenvectors or dissipation. Normality is an additional structural restriction: the generator must commute with its adjoint in the stationary inner product. For a Markov process this adjoint is its time-reversed generator. The restriction is often analytically convenient, so its feasibility and thermodynamic cost deserve a separate assessment.

Recent work connects eigenvector nonorthogonality with entropy production in linear Langevin and Ornstein--Uhlenbeck (OU) processes. Fyodorov et al. [5] derive a spectral-overlap representation and exhibit fixed-spectrum dissipation enhancement in random-matrix models. Nagayama et al. [6] establish an exact OU decomposition into a spectral contribution and a nonnegative nonnormal contribution, the latter vanishing exactly when the covariance-whitened drift is normal. Here we study a different model and a different constrained optimization: finite-state jump rates, a prescribed stationary probability row, and the complete nonzero spectrum. In this class, nonuniform stationary weights make normal generators strictly suboptimal. The result is a difference between model classes and constraints, not a contradiction of the OU theorems. It does not state that every increase in nonnormality lowers entropy.

The embedding motivation is equally concrete. Exact observations at one sampling interval can conceal irreversible dynamics, including three-state examples [4]. The unrestricted three-state repeated-negative-eigenvalue threshold is classical [1]. The fixed-stationary entropy fibre, its convex parametrization and unique minimum have also been derived in the preliminary calculation [9]. Those facts are prerequisites, not contributions of this manuscript. The earlier small-frequency expansion also implies departure of the minimizing flow from the isotropic point at nonuniform stationarity; Section 4 extends that local conclusion to every feasible nonzero frequency. The new question is the structural and thermodynamic price of the *normality constraint itself*.

The results are organized as follows. Section 3 characterizes the normal class, proves a strict threshold gap for every nonuniform stationary row, and shows an unbounded ratio between the two damping thresholds. Section 4 proves that the unique entropy-minimizing flow is normal if and only if stationarity is uniform. Section 5 establishes the fixed-distribution logarithmic divergence of the normality cost. Sections 6 and 7 provide sharp convex certificates, an explicit lower bound, and the entropy--nonnormality frontier. Section 8 transfers the results to reversible snapshots and supplies two independently scoped exact counterexamples. Sections 1 and 2, together with the existence and convexity portion of Section 4, supply attributed background with complete proofs. Section 10 adds a compression certificate and a constrained hidden-state realization, clearly distinguishing exact Markov observation from finite-horizon approximation.

All main generators have **six strictly positive off-diagonal rates**. A closed nonnegative-rate class is used only when explicitly stated. In the nonzero-frequency branch, a boundary rate vanishing in one direction makes entropy infinite; this distinction is essential to the endpoints and attainment claims. Throughout, logarithms are natural, entropy is measured in nats per unit time, and $\pi$ without a state subscript in numerical scaling factors denotes the circle constant. The stationary row is written $\boldsymbol\pi$ or $\boldsymbol\rho$ to distinguish it.

Exact symbolic checks and numerical illustrations are supplementary evidence. The written proofs below establish the quantified statements; no proof-assistant kernel verification is asserted.

## 1. Definitions and stationary-flow coordinates

**Definition 1.1 (model and adjoint).** Fix a probability row \(\boldsymbol\pi=(\pi_1,\pi_2,\pi_3)\) with all \(\pi_i>0\). Put
\[
p=\pi_1\pi_2\pi_3,\quad D=\operatorname{diag}(\pi_1,\pi_2,\pi_3),\quad
\Pi=\mathbf1\boldsymbol\pi,\quad H=I-\Pi,
\]
and fix \(u>0\), \(\omega>0\). The main class consists of real row-generators \(Q\) with all six off-diagonal rates positive, stationary row \(\boldsymbol\pi\), and spectrum
\[
\{0,-u+i\omega,-u-i\omega\}.
\tag{1.1}
\]
Its stationary time reversal is \(Q^\dagger=D^{-1}Q^TD\). Say that \(Q\) is \(\boldsymbol\pi\)-normal if \([Q,Q^\dagger]=0\). This is equivalent to ordinary normality of \(L=D^{1/2}QD^{-1/2}\).

**Lemma 1.2 (complete stationary-flow representation).** For edge \(\{j,k\}\) opposite state \(i\), let \(s_i\) be the average of its two stationary fluxes. Stationarity makes their oriented difference the same around the cycle \(1\to2\to3\to1\). Denote half this difference by \(j\). The fluxes on each oriented edge are then \(s_i+j\) and \(s_i-j\). Reversing all orientations changes \(j\) to \(-j\), exactly the operation \(Q\mapsto Q^\dagger\). Positive rates are equivalent to \(s_i>|j|\) for all \(i\).

For clarity, the reconstructed generator is
\[
Q(s,j)=\begin{pmatrix}
-(s_2+s_3)/\pi_1&(s_3+j)/\pi_1&(s_2-j)/\pi_1\\
(s_3-j)/\pi_2&-(s_1+s_3)/\pi_2&(s_1+j)/\pi_2\\
(s_2+j)/\pi_3&(s_1-j)/\pi_3&-(s_1+s_2)/\pi_3
\end{pmatrix}.
\]
Its row sums vanish and its stationary incoming and outgoing fluxes agree. Conversely, stationary balance at states 1 and 2 makes all three oriented flux differences equal, proving completeness and uniqueness of the representation.

**Lemma 1.3 (spectral and quadratic identities).** Define
\[
c_i=\frac1{\pi_j}+\frac1{\pi_k},\qquad
w_i=\frac1{\pi_i},\qquad W=\sum_iw_i.
\]
The trace constraint is
\[
\sum_i c_i s_i=2u. \tag{1.2}
\]
On \(v^\perp\), where \(v=(\sqrt{\pi_1},\sqrt{\pi_2},\sqrt{\pi_3})^T\), the negative symmetric part of \(L\) is
\[
\mathcal H(s)=\sum_i s_i b_{jk}b_{jk}^T,
\qquad b_{jk}=e_j/\sqrt{\pi_j}-e_k/\sqrt{\pi_k}.
\]
Its trace is \(2u\), and its determinant on this plane is
\[
\det\mathcal H(s)=\frac{s_1s_2+s_1s_3+s_2s_3}{p}. \tag{1.3}
\]
Indeed, the squared area of each pair of the three vectors \(b_{jk}\) equals \(1/p\), and the two-dimensional determinant expansion gives (1.3). The skew part of \(L\) on the same plane has rotation magnitude \(|j|/\sqrt p\). Consequently (1.1) is equivalent to (1.2) and
\[
\omega^2=\frac{s_1s_2+s_1s_3+s_2s_3+j^2}{p}-u^2. \tag{1.4}
\]

Set
\[
s_i^0=\frac{up}{\pi_i}=u\pi_j\pi_k,\qquad
\delta=s-s^0,\qquad T=\{\delta:c\cdot\delta=0\},
\]
and
\[
A=I-\mathbf1\mathbf1^T,\qquad
J(\delta)=-\sum_{i< k}\delta_i\delta_k=\tfrac12\delta^TA\delta.
\tag{1.5}
\]
The point \(s^0\) has \(\mathcal H(s^0)=uI\) on \(v^\perp\). The linear part of \(\sum_{i< k}s_is_k\) at \(s^0\) vanishes along \(T\), so (1.4) becomes
\[
j^2=p\omega^2+J(\delta).
\tag{1.6}
\]
The form \(J\) is positive definite on \(T\). To see this, write the traceless symmetric part of \(\mathcal H(s)\) on the two-plane as \(S_0\). Its eigenvalues are \(\pm\alpha\), and comparison of determinants gives
\[
\alpha^2=\frac{J(\delta)}p.
\tag{1.7}
\]
The map \(\delta\mapsto S_0\) on \(T\) is injective: if it vanishes, its extension by zero on \(v\) is the zero matrix, and its three off-diagonal entries force every \(\delta_i=0\).

**Lemma 1.4 (convex branch and boundary entropy).** Choose the positive cycle orientation and write
\[
h(\delta)=\sqrt{p\omega^2+J(\delta)}=\sqrt p\sqrt{\omega^2+\alpha^2}.
\]
The complete positive-rate class, modulo reversal, is therefore
\[
\Omega=\{s=s^0+\delta:\delta\in T,\ s_i>h(\delta)\ \forall i\}.
\tag{1.8}
\]
Define the closed feasible set in the trace plane by
\[
K=\{s=s^0+\delta:\delta\in T,\ s_i\ge h(\delta)\ \forall i\}.
\tag{1.9}
\]
Whenever \(\Omega\ne\varnothing\), convex mixing with any point of \(\Omega\) shows that \(K=\overline\Omega\). Both sets are convex, and \(K\) is compact because \(s_i\ge0\) and (1.2) bound every coordinate.

The entropy production is
\[
F(s)=\sigma(Q)=\sum_i2h(\delta)\log\frac{s_i+h(\delta)}{s_i-h(\delta)}.
\tag{1.10}
\]
In this nonzero-frequency class, finite entropy is equivalent to all six rates being positive. Indeed \(h\ge\sqrt p\omega>0\); an equality \(s_i=h\) makes exactly one flux on that edge zero and its reverse positive, so the extended entropy is infinite. This equivalence is specific to the present nonzero-frequency branch; it is not a general assertion about all generators.

## 2. The classical unrestricted threshold, reproduced

**Theorem 2.1 (classical unrestricted feasibility [1,9]).** Define
\[
\eta(\boldsymbol\pi)^2=
\begin{cases}
4/(pW^2)-1,&2\max_iw_i\le W,\\
\pi_k/(1-\pi_k),&2w_k>W.
\end{cases}
\tag{2.1}
\]
There can be at most one index in the second case. The formulas agree at equality. Then
\[
\Omega\ne\varnothing\quad\Longleftrightarrow\quad \omega< u\eta,
\qquad
K\ne\varnothing\quad\Longleftrightarrow\quad \omega\le u\eta.
\tag{2.2}
\]

Here is a direct proof, also useful below for uniqueness. On the closed trace simplex, put \(t=\min_i s_i\). The maximal feasible squared current is \(t^2\), so maximizing frequency is equivalent to maximizing
\[
\mathcal F(s)=\sum_{i< k}s_is_k+t^2. \tag{2.3}
\]
At a positive maximum, at least two coordinates are equal to \(t\). To prove this, suppose \(s_i=t< s_j\le s_k\) and fix \(a=s_j+t\), \(b=s_k+t\). Then \(\mathcal F=ab\), whereas the trace cost is
\[
c_ja+c_kb-(c_j+c_k-c_i)t,
\qquad c_j+c_k-c_i=2/\pi_i>0.
\]
Increase \(t\) to \(a/2\), preserving \(a,b\). This makes two coordinates equal to the minimum, preserves \(\mathcal F\), and strictly lowers trace cost. Rescaling to restore trace strictly increases \(\mathcal F\), a contradiction.

If the two minima are \(t\) and the remaining coordinate has label \(k\), let \(C=\sum_i c_i=2W\). The trace gives
\[
s_k=\frac{2u-(C-c_k)t}{c_k},\quad 0\le t\le 2u/C,
\quad
\mathcal F=\frac{4u}{c_k}t-\frac{2(C-2c_k)}{c_k}t^2.
\tag{2.4}
\]
This is strictly concave. Its unconstrained maximum has \(t=u/(C-2c_k)\) and lies in the interval exactly when \(c_k\le C/4\), equivalently \(2w_k\ge W\). Thus the maximizing flow triple \(s^{\max}\) is unique:

- If \(2\max_iw_i\le W\), all three coordinates are \(u/W\).
- If \(2w_k>W\), the two coordinates other than \(k\) equal \(u\pi_k/2\), and coordinate \(k\) is larger.

Substitution into (1.4) gives \(u^2\eta^2\). The maximum has all coordinates positive. Let \(t^{\max}=\min_i s_i^{\max}\). For \(0< r<1\), the interpolation
\[
s(r)=s^0+r(s^{\max}-s^0),\qquad j(r)=r t^{\max}
\]
has all six rates positive. By the quadratic identity (1.6), its frequency is exactly \(ru\eta\). This proves every strict frequency below the bound is realized. At the bound the unique flow triple has a one-way edge and infinite entropy. The positivity of \(\eta\) also follows directly by taking \(s=s^0\) and a sufficiently small nonzero current.

The unrestricted threshold is established in Chen and Chen [1, Proposition 2.5 and Theorem 2.6], with the strict-rate boundary distinguished here. The preliminary calculation [9] also contains (2.1) and this optimization argument. Neither the threshold nor its self-contained derivation is counted as a new result.

## 3. Exact normality criterion and its feasibility cost

**Theorem 3.1 (normality and the commutator identity).** On \(v^\perp\), write
\[
L=-uI+S+A_0,
\]
where \(S\) is symmetric and traceless with eigenvalues \(\pm\alpha\), and \(A_0\) is skew with rotation magnitude
\[
a=\sqrt{\omega^2+\alpha^2}>0.
\]
In an orthonormal basis diagonalizing \(S\), the commutator has off-diagonal entries of magnitude \(4\alpha a\). Consequently
\[
\mathcal N(Q):=\|D^{1/2}[Q,Q^\dagger]D^{-1/2}\|_F
=\|[L,L^T]\|_F
=4\sqrt2\,\alpha\sqrt{\omega^2+\alpha^2}.
\tag{3.1}
\]
In particular,
\[
Q\text{ is }\boldsymbol\pi\text{-normal}
\quad\Longleftrightarrow\quad \alpha=0
\quad\Longleftrightarrow\quad s=s^0.
\tag{3.2}
\]
This also follows from the fact that a nonzero two-dimensional skew matrix commutes with a traceless symmetric matrix only when the latter vanishes.

**Theorem 3.2 (normal feasibility and its strict gap).** Define
\[
M=\max_i\pi_i,\qquad \kappa=\frac M{\sqrt p}.
\tag{3.3}
\]
At the normal point the current is \(d=\sqrt p\omega\). Since \(\min_i s_i^0=up/M\), normal positive-rate generators exist exactly when
\[
u>\kappa\omega. \tag{3.4}
\]
They are precisely a time-reversed pair. In the nonnegative-rate class, the condition becomes \(u\ge\kappa\omega\); equality has infinite entropy.

**Strict gap.** For every nonuniform stationary distribution,
\[
\kappa>1/\eta. \tag{3.5}
\]
At uniform stationarity both sides equal \(\sqrt3\).

A direct perturbation proves strictness. At $u_0=\kappa\omega$, let $d=\sqrt p\,\omega$ and $s_i^0=u_0p/\pi_i$. The active set $I=\{i:\pi_i=M\}$ has at most two elements when stationarity is nonuniform. Choose $z\in T$ with $z_i>0$ on $I$; this is possible by compensating with an inactive coordinate in the positive weighted trace constraint. Along $s^0+\varepsilon z$,
\[
h(\varepsilon z)=d+O(\varepsilon^2),
\]
whereas each active flow increases linearly. The inactive inequalities are initially strict and remain strict for small positive $\varepsilon$. Thus the unrestricted positive-rate class is nonempty at $u_0$. Theorem 2.1 implies $u_0>\omega/\eta$, proving (3.5). At uniform stationarity the explicit formulas give equality.

**Corollary 3.3 (unbounded threshold ratio).** The threshold distortion is unbounded. For
\[
\boldsymbol\pi=(1-2\varepsilon,\varepsilon,\varepsilon),\quad 0<\varepsilon<1/3,
\]
the balanced formula applies, and
\[
\eta^2=\frac{\varepsilon(4-9\varepsilon)}{(2-3\varepsilon)^2},\qquad
\kappa=\frac{\sqrt{1-2\varepsilon}}\varepsilon,
\]
so the ratio between the normal and unrestricted required damping is
\[
\kappa\eta
=\frac{\sqrt{(1-2\varepsilon)(4-9\varepsilon)}}{\sqrt\varepsilon(2-3\varepsilon)}
\sim\varepsilon^{-1/2}\longrightarrow\infty.
\tag{3.6}
\]

## 4. Entropy convexity, attainment, and strict nonnormality of every minimizer

**Lemma 4.1 (inherited strict convexity and attainment [9]).** Assume \(\omega< u\eta\). The function \(h\) is strictly convex on the trace plane: it is the square root of a positive constant plus a positive definite quadratic form. For \(0< z<1\), the function
\[
f(z)=z\log\frac{1+z}{1-z}
\]
has \(f''(z)=4/(1-z^2)^2>0\). Therefore
\[
g(s,j)=2s f(j/s)=2j\log\frac{s+j}{s-j}
\]
is jointly convex on \(s>j>0\), by the perspective construction, and strictly increasing in \(j\). Combining this with strict convexity of \(h\) proves that (1.10) is strictly convex on \(\Omega\).

On approach to the boundary of \(\Omega\), at least one gap \(s_i-h\) tends to zero. Its entropy term diverges because \(h\ge d>0\). The trace bounds the domain, so the sublevel sets of \(F\) are compact within \(\Omega\). It follows that
\[
m(u,\omega;\boldsymbol\pi)=\min_{s\in\Omega}F(s)
\tag{4.1}
\]
is finite and positive, attained at a unique flow triple \(s^{E}\). The two current orientations yield exactly two minimizing generators, which are time reversals of each other. Continuity along a segment to the boundary also shows that the entropy image of this branch is \([m,\infty)\). These convexity and entropy-fibre facts are inherited from the preliminary calculation [9] and are not the new contribution here.

**Theorem 4.2 (normality of entropy minimizers if and only if uniform stationarity).** Assume \(\omega< u\eta\), so the positive-rate class is nonempty. If \(u\le\kappa\omega\), no normal positive-rate generator exists. Suppose therefore \(u>\kappa\omega\), so \(s^0\in\Omega\). The derivative of \(h\) along the trace plane vanishes at \(s^0\). Holding \(j=d\) fixed gives
\[
\frac{\partial g}{\partial s}(s_i^0,d)
=-\frac{4d^2}{(s_i^0)^2-d^2}.
\]
For \(s^0\) to be stationary under the trace constraint, the three numbers
\[
C_i=c_i\big((s_i^0)^2-d^2\big)
=(1-\pi_i)\left(\frac{u^2p}{\pi_i}-\omega^2\pi_i\right)
\tag{4.2}
\]
must be equal. Direct subtraction gives, with \(\{i,k,l\}=\{1,2,3\}\),
\[
C_i-C_k=(\pi_k-\pi_i)\pi_l(u^2+\omega^2). \tag{4.3}
\]
They are all equal if and only if \(\boldsymbol\pi\) is uniform. Thus at every nonuniform \(\boldsymbol\pi\), the normal point is not even a constrained stationary point, and strict convexity gives
\[
m(u,\omega;\boldsymbol\pi)<\sigma_N(u,\omega;\boldsymbol\pi)
\qquad(u>\kappa\omega),
\tag{4.4}
\]
where the common entropy of the two normal generators is
\[
\sigma_N=2\sqrt p\,\omega\sum_i
\log\frac{u\sqrt p+\omega\pi_i}{u\sqrt p-\omega\pi_i}.
\tag{4.5}
\]
For uniform stationarity, permutation symmetry and uniqueness force \(s^E=s^0\), so the entropy minimizers are normal. This completes the if-and-only-if characterization.

## 5. Divergent normal entropy cost at fixed nonuniform stationarity

**Theorem 5.1 (fixed-distribution unbounded normality cost).** Fix a nonuniform \(\boldsymbol\pi\) and \(\omega>0\). Put
\[
u_0=\kappa\omega,\qquad r=\#\{i:\pi_i=M\}\in\{1,2\}.
\]
The strict threshold gap gives \(\omega< u_0\eta\), so the unrestricted class is strictly feasible at \(u=u_0\). As \(u\downarrow u_0\) from above, each of the \(r\) active terms in (4.5) has denominator \(\sqrt p(u-u_0)\) and numerator tending to \(2M\omega\). The remaining terms have finite limits. Therefore
\[
\sigma_N(u,\omega;\boldsymbol\pi)
=2r\sqrt p\,\omega\log\frac{\omega}{u-u_0}+O_{\boldsymbol\pi,\omega}(1).
\tag{5.1}
\]

Meanwhile
\[
m(u,\omega;\boldsymbol\pi)\longrightarrow
m(u_0,\omega;\boldsymbol\pi)\in(0,\infty). \tag{5.2}
\]
Here is a compact proof that does not assume differentiability of the optimizer. Let \(\bar Q\) be an entropy minimizer at \(u_0\). For \(a=u-u_0\ge0\),
\[
Q_a=\bar Q+a(\Pi-I)
\]
has the same stationarity and frequency, real parts \(-u\), and still strictly positive rates. Its entropy tends to \(\sigma(\bar Q)\), proving the upper limit in (5.2). Conversely, take any sequence of minimizers with \(u\to u_0\) and bounded entropy. The trace gives bounded flows. If \(F\le C\), every gap obeys
\[
s_i-h\ge \frac{2d}{e^{C/(2d)}-1}>0,
\qquad d=\sqrt p\omega,
\tag{5.3}
\]
because its individual entropy term is at most \(C\). Every convergent subsequence therefore stays in the interior at the limiting trace, and continuity of entropy gives the lower limit in (5.2).

Equations (5.1)--(5.2) imply the sharp leading additive cost
\[
\sigma_N-m
=2r\sqrt p\,\omega\log\frac{\omega}{u-u_0}+O(1),
\tag{5.4}
\]
and an unbounded multiplicative cost,
\[
\frac{\sigma_N}{m}\longrightarrow\infty,
\qquad
\frac{\sigma_N/m}{\log(\omega/(u-u_0))}
\longrightarrow\frac{2r\sqrt p\,\omega}{m(u_0,\omega;\boldsymbol\pi)}.
\tag{5.5}
\]
At each value of \(u\), both optimizations have exactly the same stationary distribution and complex spectrum. The family varies \(u\); it does not purport to keep one sampled matrix fixed throughout that limiting family.

## 6. Quantitative nonnormality: sharp convex certificate and explicit bound

**Theorem 6.1 (sharp convex commutator certificate and attainment).** Continue to assume \(\omega< u\eta\). Define
\[
t_{\min}=\min_{s\in K}\alpha(s)^2
=\min_{\delta\in T}\left\{\frac{J(\delta)}p:
\sqrt{p\omega^2+J(\delta)}\le s_i^0+\delta_i\ (i=1,2,3)\right\}.
\tag{6.1}
\]
This is a strictly convex quadratic minimization with three second-order-cone constraints on a two-dimensional affine plane. More explicitly, if \(R:\mathbb R^2\to T\) is a linear isomorphism and \(C=R^TAR/(2p)>0\), then \(\delta=Rz\), \(\alpha^2=z^TCz\), and the constraints are
\[
\sqrt p\,\|(\omega,C^{1/2}z)\|_2\le s_i^0+(Rz)_i.
\]
There is a unique minimizer \(s^N\in K\). Density of \(\Omega\) in \(K\) makes (6.1) the exact infimum over positive-rate generators as well. Since (3.1) increases strictly with \(\alpha\), the sharp commutator infimum is
\[
\inf_{Q}\mathcal N(Q)
=4\sqrt2\sqrt{t_{\min}}\sqrt{\omega^2+t_{\min}}.
\tag{6.2}
\]

The endpoint and attainment distinctions are essential:

| Parameter range | \(t_{\min}\) | Position of its unique minimizer | Attainment among positive-rate generators |
|---|---:|---|---|
| \(u>\kappa\omega\) | \(0\) | normal point in \(\Omega\) | yes |
| \(u=\kappa\omega\), with nonuniform \(\boldsymbol\pi\) | \(0\) | normal point on \(\partial K\) | no |
| \(\omega/\eta< u<\kappa\omega\) | strictly positive | nonnormal point on \(\partial K\) | no |

For the last row, positivity follows because \(s^0\notin K\). The minimizer cannot be interior: from any interior point with nonzero \(\delta\), a sufficiently small move toward \(\delta=0\) remains interior and strictly reduces \(J\). The middle row shows why finite-rate nonnormality at the normal threshold does **not** imply a positive uniform commutator lower bound.

**Corollary 6.2 (necessary and sufficient multiplier certificate).** A global KKT certificate for (6.1) consists of \(\delta\in T\), \(\mu_i\ge0\), and \(\nu\in\mathbb R\), with \(h=\sqrt{p\omega^2+J(\delta)}\), satisfying primal feasibility, complementary slackness
\[
\mu_i(h-s_i^0-\delta_i)=0,
\]
and
\[
\frac{A\delta}{p}+\sum_i\mu_i\left(\frac{A\delta}{2h}-e_i\right)+\nu c=0.
\tag{6.3}
\]
Relative Slater feasibility holds because \(\Omega\ne\varnothing\), so these conditions are necessary and sufficient. Strict convexity makes the certified primal optimizer unique.

**Theorem 6.3 (explicit unavoidable nonnormality bound).** There is also an explicit lower bound requiring no optimization. Define
\[
B_0=I-\tfrac12\mathbf1\mathbf1^T+\tfrac p2 ww^T.
\]
One has \(B_0c=0\) and \(AB_0=I-(p/2)cw^T\). Cauchy--Schwarz in the positive quadratic form \(A\) restricted to \(T\) yields
\[
\delta_i^2\le(\delta^TA\delta)(B_0)_{ii}
=p\left(1+\frac p{\pi_i^2}\right)\alpha^2.
\tag{6.4}
\]
For a maximizing index \(\pi_i=M\), combine (6.4) with \(s_i\ge h\). After multiplication by \(\kappa\), this gives
\[
\kappa\sqrt{\omega^2+\alpha^2}
\le u+\sqrt{1+\kappa^2}\,\alpha.
\]
The left side minus the right side is strictly decreasing in \(\alpha\ge0\). Solving its zero gives
\[
\alpha\ge a_*
:=\max\left\{0,\ \kappa\sqrt{u^2+\omega^2}-u\sqrt{1+\kappa^2}\right\}.
\tag{6.5}
\]
In particular \(a_*>0\) exactly when \(u<\kappa\omega\), and
\[
\mathcal N(Q)\ge4\sqrt2\,a_*\sqrt{\omega^2+a_*^2}.
\tag{6.6}
\]
This closed-form bound is a valid lower certificate; it is not asserted to equal the sharp value (6.2).

## 7. The nonnormality--entropy Pareto frontier

**Theorem 7.1 (the entropy frontier).** Assume \(\omega< u\eta\). Let \(t_E=\alpha(s^E)^2\), where \(s^E\) is the unique entropy minimizer from Section 4. For every feasible budget \(t\), define
\[
E(t)=\min\{F(s):s\in\Omega,\ \alpha(s)^2\le t\}. \tag{7.1}
\]
For nonuniform \(\boldsymbol\pi\), one always has \(t_E>t_{\min}\). If the normal point is interior, Section 4 gives \(t_E>0=t_{\min}\). Otherwise the unique minimizer of \(\alpha^2\) is on the boundary and differs from the interior point \(s^E\), again proving strictness.

For every \(t>t_{\min}\), the admissible set in (7.1) is nonempty: mix \(s^N\) with an interior point and use continuity of \(\alpha^2\). Entropy sublevel compactness gives attainment, and strict convexity gives a unique optimizer \(s(t)\). For \(t\ge t_E\), \(E(t)=m\). For \(t_{\min}< t< t_E\), the budget is active, \(\alpha(s(t))^2=t\); otherwise a sufficiently small move toward \(s^E\) would remain feasible and strictly lower entropy.

The value function is strictly decreasing on \((t_{\min},t_E]\). Indeed, given \(t_1< t_2\le t_E\), a sufficiently small convex mixture of \(s(t_1)\) with \(s^E\) meets budget \(t_2\) and strictly improves the objective. It is strictly convex on this same interval: optimizers for distinct active budgets are distinct, their convex mixture is feasible for the mixed budget by convexity of \(\alpha^2\), and strict convexity of \(F\) gives the strict value inequality. The argument includes the endpoint \(t_E\).

If \(u>\kappa\omega\), the same statements extend to the closed interval \([0,t_E]\), with
\[
E(0)=\sigma_N. \tag{7.2}
\]
If \(u\le\kappa\omega\), the finite-rate budget \(t=t_{\min}\) is infeasible and
\[
E(t)\longrightarrow\infty\quad\text{as }t\downarrow t_{\min}. \tag{7.3}
\]
Otherwise a bounded sequence of entropies would have an interior convergent subsequence by the gap bound (5.3), giving an interior minimizer of \(\alpha^2\), contrary to Section 6.

**Corollary 7.2 (frontier certificate).** For an interior budget \(t_{\min}< t< t_E\), a global frontier certificate is the constrained first-order condition
\[
\nabla F(s)+\lambda\nabla\alpha^2(s)+\nu c=0,
\qquad \lambda>0,\qquad \alpha(s)^2=t,\qquad s\in\Omega.
\tag{7.4}
\]
Relative Slater feasibility and convexity make it necessary and sufficient. Here gradients may be taken in ambient coordinates after the explicit extension in Section 1; the multiplier \(\nu\) absorbs the trace-normal component. No such regular KKT assertion is needed at \(t=0\).

For uniform stationarity, \(t_E=t_{\min}=0\) and \(E(t)=m\) for every \(t\ge0\). Finally, because (3.1) is a strictly increasing function of \(\alpha^2\), (7.1) also parameterizes the full trade-off under a commutator cap. Convexity is asserted in the squared-anisotropy budget \(t\), not automatically in the commutator cap after nonlinear reparameterization.

## 8. Sampling consequences and the two separate exact witnesses

**Lemma 8.1 (complete frequency branches of an equal-input snapshot).** For \(\Delta>0\), an equal-input sampled matrix has the form
\[
P_\lambda=\Pi+\lambda H.
\]
Assume $P_\lambda$ is strictly positive, $0<|\lambda|<1$. It is reversible with respect to $\boldsymbol\pi$, because its off-diagonal stationary fluxes are $(1-\lambda)\pi_i\pi_j$. Every generator $Q$ satisfying $e^{\Delta Q}=P_\lambda$ has stationary row $\boldsymbol\pi$: commutation of $Q$ with its exponential gives $(\boldsymbol\pi Q)P_\lambda=\boldsymbol\pi Q$; the left eigenspace at 1 is spanned by $\boldsymbol\pi$, and $(\boldsymbol\pi Q)\mathbf1=0$ forces the coefficient to vanish. Hence $Q\Pi=\Pi Q=0$ and $Q$ acts on $\ker\boldsymbol\pi$ as a real two-dimensional operator. A generator with spectrum (1.1) exponentiates to this matrix whenever
\[
\lambda=e^{-u\Delta}\quad\text{and}\quad\omega\Delta\in2\pi\mathbb N_{>0},
\]
or
\[
\lambda=-e^{-u\Delta}\quad\text{and}\quad\omega\Delta\in\pi(2\mathbb N+1).
\tag{8.1}
\]
The exponential formula follows from $C=Q+uH$, $C^2=-\omega^2H$, and $C\Pi=\Pi C=0$:
\[
e^{tQ}=\Pi+e^{-ut}\left(\cos(\omega t)H+
\frac{\sin(\omega t)}{\omega}C\right).
\]
Conversely these are all nonzero-frequency branches. On the two-dimensional invariant subspace, a real logarithm of the scalar \(\lambda I\) has the indicated conjugate eigenvalues, or, when \(\lambda>0\), the two real eigenvalues \(-u\). In the latter case its nilpotent part must vanish, leaving the unique equilibrium branch \(-uH\).

**Theorem 8.2 (normal-forbidden reversible snapshots).** For negative \(\lambda\), put \(\omega_0=\pi/\Delta\). Positive-rate embedding exists iff \(u>\omega_0/\eta\), whereas a normal positive-rate embedding exists iff \(u>\kappa\omega_0\). Thus for every nonuniform \(\boldsymbol\pi\),
\[
\frac{\omega_0}\eta< u\le\kappa\omega_0
\tag{8.2}
\]
is a nonempty window in which every finite-entropy embedding is nonnormal. At the right endpoint a normal embedding with zero rates and infinite entropy does exist; therefore the word “finite” must not be dropped. For positive \(\lambda\), the equilibrium branch is always normal, so the corresponding statement applies only to nonzero-frequency embeddings.

**Corollary 8.3 (noncommuting time-reversed embeddings).** Whenever \(e^{\Delta Q}=P_\lambda\), one also has \(e^{\Delta Q^\dagger}=P_\lambda\). A nonnormal generator therefore gives a noncommuting time-reversed pair embedding the same reversible matrix.

### 8.1 A nonuniform positive-rate witness against the 2024 necessary threshold

**Example 8.4 (nonuniform exact witness).** Let
\[
\boldsymbol\rho=(1/2,3/10,1/5),\quad
B=\begin{pmatrix}-75&69&6\\15&-121&106\\165&9&-174\end{pmatrix},\quad
Q=\frac\pi{5\sqrt{239}}B.
\tag{8.3}
\]
All six rates are positive, \(B\mathbf1=0\), and \(\boldsymbol\rho B=0\). With \(\Pi_\rho=\mathbf1\boldsymbol\rho\) and \(H_\rho=I-\Pi_\rho\), exact arithmetic gives
\[
\det(zI-B)=z(z^2+370z+40200),\quad
(B+185H_\rho)^2=-5975H_\rho.
\]
Thus its eigenvalues after scaling are \(0,-37\pi/\sqrt{239}\pm i\pi\), and
\[
e^Q=\Pi_\rho-e^{-37\pi/\sqrt{239}}H_\rho.
\tag{8.4}
\]
This matrix is strictly positive, since it is the exponential of a generator with positive off-diagonal rates. For this stationary row, \(\kappa=5/\sqrt3\), but
\[
37\pi/\sqrt{239}<5\pi/\sqrt3,
\]
as witnessed by \(25\cdot239-3\cdot37^2=1868>0\). The actual unrestricted threshold is \(31\pi/\sqrt{239}\).

Baake and Sumner, *Embedding of Markov matrices for \(d\le4\)*, J. Math. Biol. 89, 23 (2024), DOI [10.1007/s00285-024-02112-w](https://doi.org/10.1007/s00285-024-02112-w), Proposition 3.8 and Eq. (12), give an unrestricted necessary threshold which reduces to \(u\ge\kappa\pi\) in these variables. Their published full text is at [PMC11607033](https://pmc.ncbi.nlm.nih.gov/articles/PMC11607033/). Witness (8.3) contradicts that necessity. Section 3 explains the narrower class for which this threshold is sharp: stationary normal generators. This tests only the stated necessity in Proposition 3.8 and Eq. (12), not all results of [2]. Its normal construction remains valid. The unrestricted threshold from [1] is consistent with the witness. This example is separate from the dimension claim below.

### 8.2 A uniform positive-rate witness against the 2025 dimension assertion

**Example 8.5 (uniform exact witness).** Let
\[
\boldsymbol\rho=(1/3,1/3,1/3),\quad
B=\begin{pmatrix}-7&5&2\\1&-7&6\\6&2&-8\end{pmatrix},\quad
Q=\frac\pi{\sqrt{11}}B.
\tag{8.5}
\]
The row and column sums of \(B\) vanish, and all six rates are positive. With \(\Pi=\mathbf1\mathbf1^T/3\), \(H=I-\Pi\), exact identities are
\[
\det(zI-B)=z(z^2+22z+132),\qquad
(B+11H)^2=-11H,
\]
and
\[
[B,B^T]=\begin{pmatrix}-8&0&8\\0&8&-8\\8&-8&0\end{pmatrix}\ne0.
\tag{8.6}
\]
Consequently
\[
e^Q=\Pi-e^{-\pi\sqrt{11}}H
\tag{8.7}
\]
is strictly positive and symmetric, while \(Q\) and \(Q^T\) are noncommuting positive-rate generators of it. Their commutator Frobenius norm is \(8\sqrt6\pi^2/11\).

Baake, Baake and Sumner, *Embedding of reversible Markov matrices*, [arXiv:2511.22800v1](https://arxiv.org/abs/2511.22800), [author-hosted full PDF](https://www.sfb1283.uni-bielefeld.de/preprints/sfb25065.pdf), Section 3.4, the paragraph immediately after Fact 3.19, asserts that the noncommutative case cannot occur in dimension three. The doubly stochastic witness (8.5) contradicts precisely that dimension assertion without any ambiguity about weighted versus ordinary transpose. This comparison refers to version 1 of the preprint [3]; it does not assert a verified journal publication or invalidate the paper's other results.

**Corollary 8.6 (minimal dimension).** Three is the smallest possible dimension under positive stationarity. Any two-state generator with stationary row \(\boldsymbol\rho>0\) obeys \(\rho_1q_{12}=\rho_2q_{21}\), hence equals its stationary time reversal and is normal. The three-state witness supplies attainability of this minimum.

## 9. Interpretation, verification, and limits

The new minimization result fixes the stationary row and both the real and imaginary parts of the nonzero spectrum. It says that the best generator in this class uses nonnormality, and that restricting to normal generators can be arbitrarily expensive even when the same stationary row is held fixed along the parameter family. It is stronger than a single counterexample and narrower than a general monotonicity law. At a fixed feasible triple $(u,\omega,\boldsymbol\pi)$ there remain many nonnormal generators with entropy much larger than either optimum.

The normality cost is particularly clear from the Pareto frontier. At nonuniform stationarity, the unconstrained entropy minimizer always has positive anisotropy. If normal generators exist, increasing the allowed squared anisotropy from zero initially improves the best attainable entropy; this continues strictly until the unrestricted minimum is reached. When normality is forbidden, a positive anisotropy floor may be unavoidable, but its limiting optimizer lies on a one-way boundary with infinite entropy. Smallest nonnormality and smallest dissipation are different optimizations.

**Proposition 9.1 (no absolute stationary-norm amplification).** These conclusions do not imply transient growth above the initial norm in $L^2(\boldsymbol\pi)$. For the Markov semigroup $T_t=e^{tQ}$, Jensen's inequality gives
\[
\sum_i\pi_i|(T_tf)_i|^2
\le\sum_i\pi_i\sum_j(T_t)_{ij}|f_j|^2
=\sum_j\pi_j|f_j|^2.
\]
The last equality uses stationarity. Thus $T_t$ is a contraction in the stationary norm, including for nonnormal generators. Comparisons with a spectral decay envelope are different statements and are not needed for any result here.

The exact examples are accompanied by a deterministic SymPy certificate checking stationarity, positive rates, characteristic polynomials, projection-square identities, commutators, and the rational threshold comparison. The exponential identities in the paper follow analytically from those polynomial identities, rather than from a floating-point matrix exponential. A separate numerical calculation illustrates the convex entropy minimum and its normality penalty. Its sampled values and optimizer residuals are diagnostics, not substitutes for the continuum proofs.

The direct sampling interpretation in Section 8 concerns an exactly known complete three-state transition matrix at a known interval. It does not classify general three-state sampled matrices or solve arbitrary-dimensional entropy optimization. Section 10 separately studies hidden observations and a negative finite-experiment identification result; that result changes the observation model and is not a hidden-state extension of Theorem 8.2. The divergence in Section 5 varies the decay parameter $u$; it does not vary generators while holding one sampled matrix fixed. The complete entropy fibre at fixed parameters is already part of the attributed background [9]. Positive-spectrum snapshots always possess the reversible principal branch, so Theorem 8.2 must not be transferred to them.

The relation to [5,6] is a comparison of models. Their OU analyses use linear drift and Gaussian covariance/noise structure; this manuscript uses positive jump rates and the logarithmic stationary-flow entropy. The present stationary adjoint and the OU covariance-weighted adjoint have analogous geometric roles, but their feasible sets and entropy functionals differ. Theorem 4.2 consequently does not disprove an OU result. General spectral thermodynamic bounds [7,8] likewise do not supply the constrained optimum or the normality penalty proved here.

Related optimal-transport results also show that the constraints determine which structural restrictions minimize dissipation. Remlein and Seifert [10] establish the possible optimality of nonconservative driving for finite-time jump-process transport. With symmetric rate parameters and a prescribed probability evolution fixed, van der Meer and Dechant [11] bound the conservative-driving cost by $4/3$ of the unrestricted optimum for equal load sharing. That restriction differs from stationary normality: every generator in our nonzero-frequency class, including the normal pair, already violates detailed balance. These transport results therefore neither provide nor contradict the unbounded normality cost at fixed stationary distribution and spectrum.

The literature comparisons are limited to the identified sources and versions. Absence from a bounded search is not an absolute priority guarantee. The claims and their proofs can be assessed independently of the finite diagnostic calculations.

## 10. Hidden-state observations: exact structure and finite-experiment limits

This section relates the three-state results to hidden-state observations. We now distinguish a flux-averaged instantaneous generator, an exactly Markovian observed process, and a process whose observed path law is only approximately Markovian. The distinctions are essential. Exact normal-chain lumpability is already covered by Gurvits and Ledoux [12]; periodic approximation, Markov types, uniformization and density-to-testing arguments have established precedents [13--17]. Circulant signal sources and HMM approximation also have prior literature [18,19]. The constrained finite positive normal realization and its explicit resource bounds below are presented with those ingredients attributed, rather than as a new general periodic-approximation principle.

### 10.1 Compression and a quantitative lumpability defect

Let $Q$ be an $n$-state row-generator with strictly positive off-diagonal entries and stationary row $\rho>0$. Partition its states into three nonempty blocks $B_a$. Define
\[
\pi_a=\sum_{i\in B_a}\rho_i,\qquad
E_{ia}=\mathbf1_{i\in B_a},\qquad
R_{ai}=\frac{\rho_i}{\pi_a}\mathbf1_{i\in B_a},\qquad q=RQE.
\tag{10.1}
\]
Then $RE=I_3$, $q\mathbf1=0$, $\pi q=0$, and the off-diagonal entries of $q$ are positive. They average the stationary flow between blocks. Without an invariance assumption, $q$ is an instantaneous generator and need not generate the observed transition functions at positive times.

Write $D_\rho=\operatorname{diag}(\rho)$, $D_\pi=\operatorname{diag}(\pi)$ and
\[
U=D_\rho^{1/2}E D_\pi^{-1/2},\quad U^TU=I_3,\quad
L=D_\rho^{1/2}QD_\rho^{-1/2},\quad A=U^TLU=D_\pi^{1/2}qD_\pi^{-1/2}.
\]
The instantaneous strong-lumpability defect is
\[
C=(I-UU^T)LU.
\]
It vanishes exactly when $QE=Eq$, the usual strong-lumpability intertwining. It is not, by definition, an observable measure of finite-data memory.

**Theorem 10.1 (dimension-independent commutator--defect bound).** Suppose the coarse generator has spectrum $0,-u\pm i\omega$, $u,\omega>0$, and anisotropy $\alpha$ as in Section 1. Then
\[
\|[L,L^T]\|_{\rm op}+\|C\|_{\rm op}^{\,2}
\ge 4\alpha\sqrt{\omega^2+\alpha^2}
\ge4a_*\sqrt{\omega^2+a_*^2},
\tag{10.2}
\]
where $a_*$ is the explicit coarse lower bound (6.5).

**Proof.** In an orthonormal decomposition into $\operatorname{range}(U)$ and its complement, write
\[
L=\begin{pmatrix}A&B\\ C&D\end{pmatrix}.
\]
Here the block representing $C$ has the same operator norm as the displayed defect. The upper-left block of $[L,L^T]$ is
\[
[A,A^T]+BB^T-C^TC.
\]
By the calculation in Theorem 3.1, the largest eigenvalue of $[A,A^T]$ is $b=4\alpha\sqrt{\omega^2+\alpha^2}$. Evaluating the preceding block on a corresponding unit vector gives at least $b-\|C\|_{\rm op}^2$, since $BB^T\ge0$. Compression cannot increase the operator norm, so (10.2) follows. The second inequality uses Theorem 6.3 and monotonicity of $a\sqrt{\omega^2+a^2}$. In particular, a normal microscopic generator with such a coarse spectrum must have $\|C\|_{\rm op}\ge2\sqrt{\alpha\sqrt{\omega^2+\alpha^2}}$. The statement uses operator norm; the coefficient is not the Frobenius coefficient $4\sqrt2$.

### 10.2 Entropy contraction and exact lifts

**Proposition 10.2 (entropy-preserving positive lift).** For the block averages (10.1), $\sigma(Q)\ge\sigma(q)$. Conversely, given a three-state generator $q$ with six strictly positive off-diagonal rates and stationary row $\pi$, any positive fine row $\rho$ with block masses $\pi$, and $\gamma>\max_a(-q_{aa})$, the generator
\[
Q_\gamma=EqR-\gamma(I-ER)
\tag{10.3}
\]
has strictly positive off-diagonal rates, stationary row $\rho$, and $Q_\gamma E=Eq$. It has the spectrum of $q$ together with $-\gamma$ repeated $n-3$ times. It satisfies
\[
\sigma(Q_\gamma)=\sigma(q),\qquad
\|[L_\gamma,L_\gamma^T]\|=\|[A,A^T]\|
\tag{10.4}
\]
for both operator and Frobenius norms, and is stationary normal if and only if $q$ is.

**Proof.** For $i\in B_a,j\in B_b$, set $f_{ij}=\rho_iq_{ij}^{\rm micro}$. For $a\ne b$ their block sum is $F_{ab}=\pi_aq_{ab}$. The log-sum inequality gives
\[
\sum_{i\in B_a,j\in B_b}f_{ij}\log\frac{f_{ij}}{f_{ji}}
\ge F_{ab}\log\frac{F_{ab}}{F_{ba}}.
\]
Summing over ordered distinct blocks and adding the nonnegative within-block entropy proves contraction. For (10.3), interblock rates equal $q_{ab}\rho_j/\pi_b$, while within-block off-diagonal rates equal $(\gamma+q_{aa})\rho_j/\pi_a$. These are positive. The row sums, stationarity and intertwining follow from $RE=I$, $R\mathbf1=\mathbf1$ and $\rho E=\pi$. In whitened coordinates,
\[
L_\gamma=UAU^T-\gamma(I-UU^T).
\]
This orthogonal block decomposition proves the spectral, normality and commutator statements. Within-block flows are reversible; on each interblock pair the forward/reverse ratio is the coarse ratio, and summing the common conditional weights gives equality of entropy.

Thus for a fixed partition and fine stationary row, the unrestricted and normal entropy infima over strongly lumpable positive-rate lifts with the prescribed coarse spectrum equal the corresponding three-state infima, with the infimum of an empty class defined as $+\infty$. Whenever the corresponding coarse class is feasible, its minimum is attained by a lift. If desired, the entire remaining spectrum can be fixed at $-\gamma$: choosing $\gamma>2u$ works for every coarse generator with trace $-2u$, since each exit rate is at most $2u$. This is an exact lifting consequence of standard entropy contraction, not a new general high-dimensional spectral optimization theorem.

### 10.3 Exact normal observation is a known rigid case

**Proposition 10.3 (finite normal weak-to-strong lumpability [12]).** Suppose a finite stationary normal Markov generator is observed through a deterministic partition, and the entire observed process, under the positive stationary initial row, is exactly a time-homogeneous CTMC with generator $q$. Then the partition is strongly lumpable and $q$ is stationary normal.

**Proof.** With the isometry $U$ for the partition, exact Markov observation implies
\[
U^*e^{tL}U=e^{tA}\quad(t\ge0),\qquad U^*L^kU=A^k\quad(k\ge0).
\]
Since $L$ is a finite normal matrix, polynomial interpolation on its distinct eigenvalues gives a polynomial $p$ with $L^*=p(L)$. Consequently $A^*=U^*L^*U=p(A)$. Writing $P_U=UU^*$,
\[
C^*C=U^*L^*(I-P_U)LU
=U^*p(L)LU-p(A)A=0.
\]
Thus $LU=UA$. A finite-dimensional invariant subspace of a normal operator is reducing, so its restriction $A$ is normal. This proves strong lumpability and the conclusion. The finite-dimensional hypothesis matters. Matching a single sampled transition matrix is insufficient. Gurvits--Ledoux [12, Theorem 18 and Corollary 19(2)] already establish the corresponding normal-chain equivalence; the argument here is a self-contained continuous-time proof of that known consequence.

### 10.4 A quantitative periodic-word lemma

**Lemma 10.4 (positive integer circulation and a cyclic word).** Let $P$ be a strictly positive transition matrix on $r\ge2$ symbols with stationary row $\pi$. Fix an integer $M\ge1$ and an integer $N\ge1$, and put $e_0=r^{M+1}$. There is a single cyclic word of length $n$ whose uniformly shifted length-$M+1$ word law $\mu_n$ satisfies
\[
N\le n\le N+2e_0,\qquad
\|\mu_n-\mu_P^{(M)}\|_{\rm TV}\le\frac{2e_0}{N},
\tag{10.5}
\]
where $\mu_P^{(M)}$ is the stationary Markov word law. Every symbol occurs. This is a quantitative implementation of classical periodic approximation [13--15].

**Proof.** The directed de Bruijn graph has length-$M$ words as vertices and length-$M+1$ words as edges. Its edge probabilities
\[
f(a_0\ldots a_M)=\pi_{a_0}\prod_{j=0}^{M-1}P_{a_ja_{j+1}}
\]
are positive, sum to one and have equal incoming and outgoing flow at every vertex. Round the real circulation $Nf$ to an integer circulation $g$ with $\lfloor Nf_e\rfloor\le g_e\le\lceil Nf_e\rceil$ as follows. In the subgraph of noninteger edges, an isolated fractional loop can be rounded immediately. Otherwise every incident vertex has at least two noninteger incidences: a single fractional incidence could not have integer divergence. The undirected multigraph therefore contains a cycle. Increase or decrease its edge values with signs following a traversal, preserving divergence, until some edge reaches an integer endpoint. No integer edge is changed. Repeating terminates after at most $e_0$ such steps and preserves all original floor/ceiling bounds.

Let $h_e=g_e+1$. The all-ones edge vector is a circulation because each de Bruijn vertex has $r$ incoming and $r$ outgoing edges. Thus $h$ is a strictly positive integer circulation on a strongly connected graph. An Euler tour of the resulting edge multiset produces a single cyclic word with window counts $h_e$. Its length is $n=\sum_eh_e$. Write $d_e=h_e-Nf_e\in[0,2]$ and $d=\sum_ed_e\le2e_0$; then $n=N+d$. Normalization expresses the word law as a mixture of $f$ with weight $N/(N+d)$ and another probability law with weight $d/(N+d)$, proving (10.5). The positive edge counts also ensure every symbol occurs.

### 10.5 Positive normal hidden realizations with controlled rates and mixing

**Theorem 10.5 (finite-horizon path approximation by normal clocks).** Let $Q^{(0)}$ be any $r$-state generator, $r\ge2$, with strictly positive off-diagonal rates and stationary row $\pi$. Fix an exit-rate cap
\[
\Lambda>\max_i(-q^{(0)}_{ii}).
\]
There exist constants $c,\nu>0$, depending only on $Q^{(0)}$ and $\Lambda$, with the following property. For every $T>0$ and $0<\varepsilon<1$, a finite CTMC $Z$ with a deterministic surjective readout $\phi$ can be chosen such that:

1. Its generator $G$ has all off-diagonal rates positive, is circulant and normal, and has the uniform stationary row $\mathbf u_n$.
2. Every microscopic exit rate is below $\Lambda$, and for every initial row $\zeta$ and every $t\ge0$,
   \[
   \|\zeta e^{tG}-\mathbf u_n\|_{\rm TV}\le e^{-\nu t}.
   \tag{10.6}
   \]
3. If $X$ starts from $\pi$ with generator $Q^{(0)}$, and $Z$ starts from $\mathbf u_n$, the laws on the full path space $D([0,T],\{1,\ldots,r\})$ satisfy
   \[
   \|\mathcal L(\phi(Z_{[0,T]}))-\mathcal L(X_{[0,T]})\|_{\rm TV}\le\varepsilon.
   \tag{10.7}
   \]
4. With
   \[
   M=\left\lceil cT(e-1)+\log\frac2\varepsilon\right\rceil,
   \]
   one may take
   \[
   n\le\frac{7(1+\nu T)r^{M+1}}{\varepsilon},\qquad
   \sigma(G)=c\log\left(1+\frac{nc}{\nu}\right).
   \tag{10.8}
   \]
   In particular the displayed entropy upper bound is $O_{Q^{(0)},\Lambda,T}(\log(1/\varepsilon))$ at fixed $T$ as $\varepsilon\downarrow0$.

The mixing rate $\nu$ is selected for the target and cap; it is not an arbitrarily prescribed positive mixing floor valid for every target. The dimension bound and entropy order are upper bounds for this construction, not optimality claims.

**Proof.** Put $b=\max_i(-q^{(0)}_{ii})$ and choose
\[
\nu=\tfrac12\min\left\{\min_{i\ne j}\frac{q^{(0)}_{ij}}{\pi_j},\ \Lambda-b\right\}>0.
\]
The base generator
\[
Q^{\rm b}=Q^{(0)}-\nu(\mathbf1\pi-I)
\]
has strictly positive off-diagonal rates and stationary row $\pi$. Moreover
\[
\max_i(-q^{\rm b}_{ii})+\nu
=\max_i(-q^{(0)}_{ii}+\nu\pi_i)<\Lambda.
\]
Choose any fixed $c$ strictly between $\max_i(-q^{\rm b}_{ii})$ and $\Lambda-\nu$. Uniformization gives the strictly positive stationary matrix $P=I+Q^{\rm b}/c$.

Set $\delta=\varepsilon/[2(1+\nu T)]$, $e_0=r^{M+1}$ and $N=\lceil2e_0/\delta\rceil$. Apply Lemma 10.4 and let $w_0,\ldots,w_{n-1}$ be its cyclic word. On its $n$ positions let $S$ advance one position, and define
\[
G=c(S-I)+\nu(\mathbf1\mathbf u_n-I),\qquad \phi(j)=w_j.
\tag{10.9}
\]
The forward-cycle rate is $c+\nu/n$ and every other off-diagonal rate is $\nu/n$. Here $n\ge e_0\ge4$, so distinct forward and reverse edges are available. The row exit rate is $c+\nu(1-1/n)<\Lambda$. Both $S$ and the uniform projection commute with each other and with their transposes, proving stationary normality. Their commuting semigroups give
\[
e^{tG}=e^{-\nu t}e^{ct(S-I)}+(1-e^{-\nu t})\mathbf1\mathbf u_n,
\]
which proves (10.6) for every initial row. Each of the $n$ forward edge pairs has stationary current $c/n$ and log flow ratio $\log(1+nc/\nu)$; all other pairs have zero current. Summing proves the entropy identity. Finally,
\[
n\le N+2e_0\le\frac{4(1+\nu T)e_0}{\varepsilon}+1+2e_0
\le\frac{7(1+\nu T)e_0}{\varepsilon},
\]
which yields the dimension and entropy upper bounds.

It remains to prove the full-path assertion. Use two independent Poisson clocks: a base clock of rate $c$ and a reset clock of rate $\nu$. The target follows transition matrix $P$ at base-clock times and is independently reset to row $\pi$ at reset times; this has generator $Q^{(0)}$. The hidden process advances one cyclic position at base-clock times and is reset to an independent uniform position at reset times; this has generator $G$.

Before running either clock, independently prepare a sequence of maximal coupling pairs. Each pair consists of a stationary $P$-chain prefix of length $M+1$ and the word prefix from a uniform cyclic position. By (10.5), its failure probability is at most $\delta$. Use the first pair initially and a fresh pair after each reset. Extend each target prefix by the Markov transition law when necessary. The pairs are independent of both clocks and of one another, so this construction has the required marginal laws. In particular, reset jumps themselves match on a successful pair, including the case of an unobserved self-transition.

Let $K_T$ and $R_T$ count base and reset events in $[0,T]$. If $K_T\le M$ and the first $1+R_T$ prefix pairs all succeed, the two observed cadlag trajectories agree at every time in $[0,T]$. Conditional union bounds and the independent Poisson moment generating function give
\[
\Pr(\text{some mismatch})
\le(1+\nu T)\delta+\Pr(K_T>M)
\le\frac\varepsilon2+\exp(cT(e-1)-M)
\le\varepsilon.
\]
This is a coupling bound on the entire path space, not merely on finitely many evaluations of the path. It proves (10.7). Stationarity of the hidden observation follows from the uniform initial position; its marginal only approximates a general irrational $\pi$, as required by the total-variation statement.

### 10.6 What finite experiments can certify

**Corollary 10.6 (uniform finite-experiment testing obstruction).** Fix a target $Q^{(0)}$, a cap $\Lambda$ and the resulting $\nu$ from Theorem 10.5. Consider any measurable, possibly randomized rejection rule $\psi\in[0,1]$ based on a fixed finite number of independent stationary observed paths, each on a fixed finite horizon. If its size is at most $a\in[0,1]$ uniformly over all finite positive stationary normal hidden generators with exit rates below $\Lambda$ and total-variation mixing bound (10.6), under arbitrary deterministic finite readouts, then its rejection probability under the target is at most $a$.

**Proof.** For one path the expectation of $\psi$ differs by at most the total-variation distance. Theorem 10.5 makes that distance arbitrarily small within the specified null class. For $k$ independent paths, the product-law distance is at most $k$ times the one-path distance; take the largest of the finitely many horizons and let the approximation error tend to zero. The conclusion follows. This is the usual density-to-testing implication [16], applied to the constrained realization just proved. It does not rule out pointwise asymptotic inference under a fixed hidden dimension, entropy budget or additional structural information.

For a nonnormal target generator, Proposition 10.3 excludes an exact finite normal realization of its full stationary Markov law. Theorem 10.5 nevertheless places that law in the finite-horizon total-variation closure of positive normal realizations, even with the stated rate and mixing control. The approximating hidden dimension grows; one fixed finite hidden model is not asserted to reproduce all horizons exactly. The defect $C$ from Theorem 10.1 is therefore not a lower bound on an observable finite-path discrepancy without further assumptions.

As a reproducible finite instance, the accompanying exact circulation script uses $Q^{(0)}=B/12$ from Example 8.5, $c=1$, $\nu=1/16$, $T=1/2$, $\varepsilon=1/4$ and $\Lambda=2$. It constructs a 1,422-position cyclic word. The exact word-law distance is approximately $0.0240922$, and the analytic whole-path upper bound is approximately $0.142399<1/4$. The displayed normal generator has entropy approximately $10.03245$. These numbers check a finite construction and are not a proof of optimal resource costs. All general guarantees above are established by the preceding arguments.

The standard ingredients and the known exact-lumpability endpoint substantially limit what can be claimed as new here. This section does not rebrand periodic approximation or non-testability as newly discovered. Its remaining contribution is the explicit positive finite normal CTMC realization with simultaneous path, rate, mixing and entropy control, together with the compression certificate. Wu and Jia [20] study parameter and nonequilibrium identification from coarse observations for a given transition topology, using exact long-trajectory information as well as finite-sample illustrations. Our unbounded-hidden-dimension, uniformly controlled finite-horizon testing question has a different null class and target property: normality is not equilibrium, and Corollary 10.6 does not invalidate their identification results.


# Appendix B. Finite hidden-cap separation

## A finite hidden-state separation from normal Markov chains

We quantify the fixed-dimension boundary of the finite-horizon approximation in Appendix A. Only two-time laws are needed at a bounded number of lags. The lower bound is independent of the minimum hidden stationary mass, of eigenvalue separation, and of the rates of a sampled continuous-time hidden chain. It depends strongly on the hidden dimension.

## 1. Discrete-time theorem

Fix an observed stationary Markov chain on \(s\ge2\) labels, with transition matrix \(P_0\) and positive stationary row \(\pi\). Let \(A=D_\pi^{1/2}P_0 D_\pi^{-1/2}\) and suppose
\[
 b=\lambda_{\max}(AA^*-A^*A)>0 .
\]
Any nonnormal matrix \(A\) satisfies this strict positivity since the Hermitian commutator is nonzero and traceless. Put \(\pi_*=\min_i\pi_i\). For a hidden cap \(D\ge2\) define
\[
 L_D=D2^{D-1},\quad K_D=D(1+(D-1)L_D),\quad
 H_D=(D-1)D^{D-1},
 \quad a_D(b)=L_D(4K_D/b)^{H_D}.
\]
Consider any stationary hidden Markov chain with at most \(D\) states, arbitrary positive stationary row, stationary-normal transition matrix, and any deterministic readout into the \(s\) labels. If \(J_k\) is its observed joint law at times \(0,k\) and \(J_k^0\) is the target law, then
\[
 \max_{1\le k\le D}\|J_k-J_k^0\|_{\rm TV}
 \ \ge\ \frac{\pi_* b}{20(2a_D(b)+5)} .
\]
The same is a lower bound for the total variation of the full observation block through time \(D\). The result includes hidden chains that are reducible as long as the stationary row is positive on their stated state set. A chain started with some zero stationary masses can be stated on its positive support instead.

### A polynomial estimate for a finite normal contraction

Let \(S\) be any normal contraction of size at most \(D\). For \(0< t<1\) there is a polynomial \(p\) of degree at most \(D-1\) whose coefficient sum \(a=\sum_\ell |p_\ell|\) and approximation satisfy
\[
 a\le L_D t^{-H_D},\qquad
 \|S^*-p(S)\|\le K_D t .
\]
Take the distinct eigenvalues of \(S\), all in the unit disk. For \(j=0,\ldots,D\), set \(t_j=t^{D^j}\). At scale \(t_j\) join eigenvalues at distance at most \(t_j\), and take connected components. Refining the scale can increase the number of components at most \(D-1\) times, so for some consecutive scales \(t_j,t_{j+1}\) the components are the same. They have diameter at most \(D t_{j+1}\) and any distinct components are separated by more than \(t_j\). Interpolate complex conjugation at one representative per component by Lagrange interpolation. Each numerator has coefficient sum at most \(2^{D-1}\), and the resulting coefficient bound is \(L_D t_j^{-(D-1)}\le L_D t^{-H_D}\). On the disk the derivative has magnitude at most \((D-1)L_D t_j^{-(D-1)}\). Thus at any eigenvalue the error is bounded by
\[
 D t_{j+1}\bigl(1+(D-1)L_Dt_j^{-(D-1)}\bigr)
 \le K_D t_j\le K_Dt.
\]
The spectral theorem gives the norm estimate. This scale selection handles coalescing eigenvalues without a gap assumption.

### Comparing powers and the commutator

Suppose first that every observed label has positive probability \(\tilde\pi_i\) under the hidden model. In stationary weighted coordinates its transition is a normal contraction \(S\). Let \(U\) be the isometry lifting an observed function to the hidden space and setting \(M_k=U^*S^kU\), with \(M=M_1\). Thus
\[
 M_k=D_{\tilde\pi}^{-1/2}J_kD_{\tilde\pi}^{-1/2}.
\]
Set \(e=\max_{k\le D}\|M_k-A^k\|\), including \(k=0\) with zero discrepancy. Normality gives
\[
 [M,M^*]=C^*C-BB^*,\qquad C=(I-UU^*)SU,
\]
where \(B\) is the upper off-diagonal block of \(S\) in these coordinates. With \(t=b/(4K_D)\), the polynomial estimate gives an approximation error \(\tau\le b/4\) and coefficient sum at most \(a_D(b)\). Since \(p(S)S\) has degree at most \(D\),
\[
 \|U^*S^*SU-p(A)A\|\le\tau+ae,\qquad
 \|M^*-p(A)\|\le\tau+ae.
\]
Subtracting \(M^*M\) and using \(\|A\|,\|M\|\le1\) yields
\[
 \|C\|^2=\|U^*S^*SU-M^*M\|\le 2\tau+(2a+1)e.
\]
The difference of the two commutators \([A,A^*]\) and \([M,M^*]\) has norm at most \(4e\). Consequently
\(b\le 2\tau+(2a+5)e\), which gives \(e\ge b/[2(2a_D(b)+5)]\).

Put \(\varepsilon=\max_{1\le k\le D}\|J_k-J_k^0\|_{\rm TV}\). If \(\varepsilon\ge\pi_*/2\) the desired inequality already holds. Otherwise every \(\tilde\pi_i\ge\pi_*/2\) by marginalization. Each matrix \(D_{\tilde \pi}^{-1/2}(J_k-J_k^0)D_{\tilde\pi}^{-1/2}\) has norm at most \(4\varepsilon/\pi_*\), by the entrywise absolute sum bound on \(J_k-J_k^0\). Also \(R=D_{\tilde\pi}^{-1/2}D_\pi^{1/2}\) satisfies \(\|R\|\le\sqrt2\) and \(\|R-I\|\le2\varepsilon/\pi_*\) by taking scalar square roots. This makes \(\|RA^kR-A^k\|\le(1+\sqrt2)2\varepsilon/\pi_*\). Adding the bounds gives \(e\le10\varepsilon/\pi_*\), and the theorem follows. A missing label implies \(\varepsilon\ge\pi_*\), already in the trivial branch.

## 2. Finite-horizon CTMC consequence and testing

Let \(Q_0\) be a finite stationary CTMC generator with positive stationary row \(\pi\) and nonnormal weighted generator \(L_0=D_\pi^{1/2}Q_0 D_\pi^{-1/2}\). For any positive observation horizon \(H\), choose a sufficiently small fixed \(\Delta\le H/D\). The weighted sampled \(A=e^{\Delta L_0}\) is nonnormal, since
\[
 [e^{\Delta L_0},e^{\Delta L_0^*}]
 =\Delta^2[L_0,L_0^*]+O(\Delta^3).
\]
The sampled hidden transition is still stationary normal whenever its generator is. Applying the theorem at \(\Delta,\ldots,D\Delta\) gives strictly positive lower total variation on the observed CTMC paths up to \(H\). No rate cap is used in this direction. The presence of stationary initialization remains essential.

For a fixed target and known cap, the pair-gap constant \(\zeta\) above gives a direct finite separating test. Estimate each entry of each \(J_k\) empirically from independent path replications. Test closeness to the target pair laws at threshold \(\zeta/2\) in the maximum of the pair total variations. If every one of the \(Ds^2\) empirical entries is within \(\zeta/(2s^2)\) of its true expectation, the target is accepted as target and every allowed normal hidden law is classified against it. Hoeffding and a union bound give a uniform sufficient replication count of order \(s^4\zeta^{-2}\log(Ds^2/\alpha)\) for error probability \(\alpha\). The test is specific to the fixed nonnormal target and its pair moments.

## 3. Examples and nearest results

A single lag is insufficient. Take a deterministic length-six cycle with uniform stationary law and readout word \(0,2,2,1,0,1\). Its coarse one-step transition is
\[
 \frac12\begin{pmatrix}0&1&1\\2&0&0\\0&1&1\end{pmatrix}.
\]
The micro transition is normal, while the macro matrix is nonnormal, as verified by integer arithmetic. The second-lag matrix differs from the square of the first. Mixing a positive fraction of the uniform transition into the fine permutation preserves both its normality and the single-lag distinction. This illustrates why the theorem uses several lags.

Exact weak-to-strong lumpability for finite normal chains is classical. Persistence of a nonnormal compression at just one lag is also compatible with that result. The additional estimate here controls the polynomial interpolation despite near-coincident spectra, then bounds the target commutator with finitely many observable discrepancies. This provides a positive explicit resource-dependent lower bound for the finite-horizon approximation problem. This appendix alone gives a conservative separation estimate. Part II combines the improvement in Appendix C with a positive construction to obtain a matching logarithmic sample-complexity order for independent pair experiments; Part I gives a separate entropy-limited obstruction. Neither conclusion identifies the optimal complete-path resource cost or entropy production in general. [Gurvits–Ledoux](https://doi.org/10.1016/j.laa.2005.02.007) · [HMM representation equivalence](https://www.sciencedirect.com/science/article/abs/pii/S0167691107001429)

The companion finite-cap verification program uses exact rational matrix arithmetic for the one-lag counterexample, the discrete commutator and the explicit positive bound for a sampled positive-rate CTMC. These finite checks supplement, and do not replace, the dimension-uniform proof.

# Appendix C. Cluster-contour polynomial interpolation

## A faster dimension dependence for separation from normal hidden chains

Use the observation laws and weighted normality of the preceding finite hidden-cap theorem. Let $A$ be the target weighted transition, $b=\lambda_{\max}(AA^*-A^*A)>0$, $\pi_*=\min_i\pi_i$, and suppose the hidden cap is $D\ge2$. Put
\[
 a_D'=2D(32D/b)^{D-1}.
\]
Then the maximum pair-law TV error for lags $1,\ldots,D$ is at least $\pi_* b/[20(2a_D'+5)]$. This replaces the previous dimension-growing exponent in the interpolation bound by order $D$.

**Uniform interpolation.** Let $S$ be a normal contraction of dimension at most $D$ with distinct eigenvalues $\lambda_1,\ldots,\lambda_k$. For $0< u<1$ connect nodes at distance at most $u$, and choose a representative of each connected component. Define a locally constant analytic function equal to the conjugate of the component representative on the union $\Omega$ of open radius-$r$ disks around its nodes, with a generic $u/4< r< u/3$. The unions for different components are disjoint. The finite circular-arc boundary of the full union has total length at most $2\pi D r$ and every boundary point is at distance at least $r$ from all nodes.

The Newton coefficient for the first $j+1$ nodes of this function is its divided difference, equal to
\[
 \frac1{2\pi i}\int_{\partial\Omega}
             \frac{F(z)\,dz}{\prod_{\ell=1}^{j+1}(z-\lambda_\ell)} .
\]
This follows from Cauchy's formula, with the boundary oriented including any holes. All nodes are interior. The coefficient is at most $D r^{-j}$ since $|F|\le1$. The $j$-factor Newton basis polynomial has coefficient sum at most $2^j$ because all nodes lie in the unit disk. Thus the interpolating polynomial $p$ of degree at most $D-1$ has coefficient sum at most $2D(8/u)^{D-1}$. At a node the discrepancy from its conjugate is at most $(D-1)u$ by connectivity. The spectral theorem gives the same operator error for $p(S)-S^*$. This construction interpolates constant data on clusters without dividing by their arbitrarily small internal node spacings.

Choose $u=b/(4D)$. If $M_k=U^*S^kU$ are the compressed moments and $e=\max_{k\le D}\|M_k-A^k\|$, the coefficient bound gives $\|U^*p(S)SU-p(A)A\|\le a_D'e$ and $\|U^*p(S)U-p(A)\|\le a_D'e$. Let $C=(I-UU^*)SU$ and $\tau=\|S^*-p(S)\|\le b/4$. The two comparisons and $\|M_1\|,\|A\|\le1$ imply
\[
 \|C\|^2=\|U^*S^*SU-M_1^*M_1\|\le2\tau+(2a_D'+1)e.
\]
Normality implies $M_1M_1^*-M_1^*M_1\preceq C^*C$, and the commutator changes by at most $4e$ between $A$ and $M_1$. Hence $e\ge b/[2(2a_D'+5)]$. As in the previous pair-law argument, when $\varepsilon$ is the maximum pair TV, a missing observed label or $\varepsilon\ge\pi_*/2$ is already sufficient. Otherwise the weighted stationary coordinates and entrywise total variation give $e\le10\varepsilon/\pi_*$. This proves the stated bound, and the same sampled continuous-time consequence follows.

The cluster-contour argument improves the explicit dimension dependence of the preceding finite-cap separation. Its constants remain conservative. Part II uses this estimate together with a positive normal construction to establish the matching logarithmic order for independent pair experiments; the optimal complete-path resource frontier remains open. [Gurvits–Ledoux](https://doi.org/10.1016/j.laa.2005.02.007)

# References

[1] Y. Chen and J. Chen. *On the Imbedding Problem for Three-State Time Homogeneous Markov Chains with Coinciding Negative Eigenvalues*. Journal of Theoretical Probability **24**, 928--938 (2011). DOI: [10.1007/s10959-010-0316-5](https://doi.org/10.1007/s10959-010-0316-5). Author manuscript: [arXiv:1009.2152](https://arxiv.org/abs/1009.2152). Proposition 2.5, Theorem 2.6 and Remark 5.

[2] M. Baake and J. Sumner. *Embedding of Markov matrices for $d\le4$*. Journal of Mathematical Biology **89**, 23 (2024). DOI: [10.1007/s00285-024-02112-w](https://doi.org/10.1007/s00285-024-02112-w). [Published full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11607033/). Section 3.1, Eq. (12), Proposition 3.8.

[3] E. Baake, M. Baake and J. Sumner. *Embedding of reversible Markov matrices*. [arXiv:2511.22800v1](https://arxiv.org/html/2511.22800v1), 27 November 2025. Section 3.4, Fact 3.19 and the following paragraph. Preprint version explicitly identified; no journal status is assumed.

[4] M. T. Bauer, U. Seifert and J. van der Meer. *Stroboscopic measurements in Markov networks: Exact generator reconstruction vs. thermodynamic inference*. Journal of Physics A: Mathematical and Theoretical **58**, 125001 (2025). DOI: [10.1088/1751-8121/adbc52](https://doi.org/10.1088/1751-8121/adbc52). [Author full text, arXiv:2412.15642v2](https://arxiv.org/html/2412.15642v2). Sections 3.2.2, 3.3 and 4.1.

[5] Y. V. Fyodorov, E. Gudowska-Nowak, M. A. Nowak and W. Tarnowski. *Nonorthogonal Eigenvectors, Fluctuation-Dissipation Relations, and Entropy Production*. Physical Review Letters **134**, 087102 (2025). DOI: [10.1103/PhysRevLett.134.087102](https://doi.org/10.1103/PhysRevLett.134.087102). [Author full text, arXiv:2310.09018v3](https://arxiv.org/html/2310.09018v3). Equation (16) gives the overlap representation; Eq. (21) is the large-size Rajan--Abbott model result. Their noise and model assumptions are retained.

[6] R. Nagayama, A. Kolchinsky and S. Ito. *Oscillatory-nonnormal decomposition of dissipation in Ornstein--Uhlenbeck processes*. [arXiv:2606.07263v2](https://arxiv.org/html/2606.07263v2), 1 July 2026. Equations (6)--(8) and the immediately following fixed-spectrum comparison; Appendix B discusses whitening and normality. Preprint; no formal journal publication is asserted.

[7] N. Ohga, S. Ito and A. Kolchinsky. *Thermodynamic Bound on the Asymmetry of Cross-Correlations*. Physical Review Letters **131**, 077101 (2023). DOI: [10.1103/PhysRevLett.131.077101](https://doi.org/10.1103/PhysRevLett.131.077101).

[8] A. Kolchinsky, N. Ohga and S. Ito. *A thermodynamic bound on spectral perturbations, with applications to oscillations and relaxation dynamics*. Physical Review Research **6**, 013082 (2024). DOI: [10.1103/PhysRevResearch.6.013082](https://doi.org/10.1103/PhysRevResearch.6.013082). [Author full text, arXiv:2304.01714v4](https://arxiv.org/html/2304.01714v4), Section III.2.

[9] *Nonuniform three-state entropy fibre*. Unpublished preliminary calculation. The convex entropy fibre, its parametrization and its unique minimizing flow are inherited from this calculation and are not claimed as new here. All mathematical statements used from it are reproduced with proofs in this appendix.

[10] B. Remlein and U. Seifert. *Optimality of nonconservative driving for finite-time processes with discrete states*. Physical Review E **103**, L050105 (2021). DOI: [10.1103/PhysRevE.103.L050105](https://doi.org/10.1103/PhysRevE.103.L050105). [Author version, arXiv:2103.08376v1](https://arxiv.org/abs/2103.08376v1).

[11] J. van der Meer and A. Dechant. *Near-optimality of conservative driving in discrete systems*. [arXiv:2602.18321v2](https://arxiv.org/html/2602.18321v2), 23 July 2026. The rate constraints and the equal-load-sharing bound are stated in Eqs. (3)--(6) and (13), respectively. The factor $4/3$ is the version-2 result; no journal publication is assumed.


[12] L. Gurvits and J. Ledoux. *Markov property for a function of a Markov chain: A linear algebra approach*. Linear Algebra and its Applications **404**, 85--117 (2005). DOI: [10.1016/j.laa.2005.02.007](https://doi.org/10.1016/j.laa.2005.02.007). [Author-hosted final PDF](https://ledoux.perso.math.cnrs.fr/JL-LG-LAA05.pdf). Section 2.2.4, Theorem 18 and Corollary 19(2).

[13] J. C. Kieffer. *On the Approximation of Stationary Measures by Periodic and Ergodic Measures*. Annals of Probability **2**(3), 530--534 (1974). DOI: [10.1214/aop/1176996671](https://doi.org/10.1214/aop/1176996671). Historical attribution only: the original full text was not available for the present comparison, and no proof depends on an unverified statement from it.

[14] J. Avigad. *Inverting the Furstenberg correspondence*. Discrete and Continuous Dynamical Systems **32**(10), 3421--3431 (2012). DOI: [10.3934/dcds.2012.32.3421](https://doi.org/10.3934/dcds.2012.32.3421). [Author manuscript, arXiv:1101.0575v3](https://arxiv.org/pdf/1101.0575v3), Theorem 3.1 and proof.

[15] P. Jacquet and W. Szpankowski. *Markov Types and Minimax Redundancy for Markov Sources*. IEEE Transactions on Information Theory **50**(7), 1393--1402 (2004). DOI: [10.1109/TIT.2004.830765](https://doi.org/10.1109/TIT.2004.830765). [Author manuscript](https://www.cs.purdue.edu/homes/spa/papers/red-f-markov.pdf), Sections 3.2 and 3.4.

[16] I. Loh. *Approximation with ergodic processes and testability*. Journal of Applied Probability **61**(3), 1040--1059 (2024). DOI: [10.1017/jpr.2023.89](https://doi.org/10.1017/jpr.2023.89). The final publisher abstract and metadata, and the [public precursor, *On the Testability of the Ergodic Hypothesis*](https://bpb-us-e1.wpmucdn.com/sites.northwestern.edu/dist/4/4952/files/2020/10/ErgodicTest.pdf), Eq. (2), Theorem 1 and Corollary 2, were checked. The precursor is not represented as the final journal text.

[17] M. Gregoratti. *Dilations à la Hudson--Parthasarathy of Markov Semigroups in Classical Probability*. Stochastic Analysis and Applications **26**(5), 1025--1052 (2008). DOI: [10.1080/07362990802286475](https://doi.org/10.1080/07362990802286475). [Author manuscript, arXiv:math/0702784v1](https://arxiv.org/pdf/math/0702784v1), Section 2, Eqs. (7)--(9).

[18] C. T. Mullis and K. Steiglitz. *Circulant Markov Chains as Digital Signal Sources*. IEEE Transactions on Audio and Electroacoustics **20**(4), 246--248 (1972). DOI: [10.1109/TAU.1972.1162391](https://doi.org/10.1109/TAU.1972.1162391). [Author PDF](https://www.cs.princeton.edu/~ken/circulant72.pdf). Its signal-synthesis result is not treated as a path-space total-variation theorem.

[19] L. Finesso, A. Grassi and P. Spreij. *Approximation of stationary processes by hidden Markov models*. Mathematics of Control, Signals, and Systems **22**(1), 1--22 (2010). DOI: [10.1007/s00498-010-0050-7](https://doi.org/10.1007/s00498-010-0050-7). Prescribed-size HMM approximation is a neighboring problem with different constraints and loss.

[20] B. Wu and C. Jia. *Parameter Inference and Nonequilibrium Identification for Markov Networks Based on Coarse-Grained Observations*. Physical Review Letters **134**, 087103 (2025). DOI: [10.1103/PhysRevLett.134.087103](https://doi.org/10.1103/PhysRevLett.134.087103). [Author full text, arXiv:2406.19586v2](https://arxiv.org/html/2406.19586v2), Introduction, Conclusions and Appendix B; the author version uses the title wording “Markovian systems”.

[21] D. J. Skinner and J. Dunkel. *Improved bounds on entropy production in living systems*. Proceedings of the National Academy of Sciences **118**(18), e2024300118 (2021). DOI: [10.1073/pnas.2024300118](https://doi.org/10.1073/pnas.2024300118). [Published full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8106300/), Eqs. (2)--(3) and the One-Step Estimator discussion. The unrestricted hidden-network optimization is distinct from the normality and mixing constraints in Part I.

[22] E. Levy and O. M. Shalit. *Dilation theory in finite dimensions: The possible, the impossible and the unknown*. Rocky Mountain Journal of Mathematics **44**(1), 203--221 (2014). DOI: [10.1216/RMJ-2014-44-1-203](https://doi.org/10.1216/RMJ-2014-44-1-203). [Author version, arXiv:1012.4514v2](https://arxiv.org/pdf/1012.4514), Section 1, Eq. (3) and Theorem 1.3. Finite-power dilation and its Egervary attribution are classical inputs.

[23] J.-R. Chazottes, J.-M. Gambaudo, M. Hochman and E. Ugalde. *On the finite-dimensional marginals of shift-invariant measures*. Ergodic Theory and Dynamical Systems **32**(5), 1485--1500 (2012). DOI: [10.1017/S0143385711000526](https://doi.org/10.1017/S0143385711000526). [Author version, arXiv:1011.2442v2](https://arxiv.org/pdf/1011.2442), Theorem 2 and Section 3.

[24] S. Blachere, F. den Hollander and J. E. Steif. *A crossover for the bad configurations of random walk in random scenery*. Annals of Probability **39**(5), 2018--2041 (2011). DOI: [10.1214/11-AOP664](https://doi.org/10.1214/11-AOP664). [Electronic reprint, arXiv:1103.1780v3](https://arxiv.org/pdf/1103.1780), Theorem 1.3(i), Lemma 2.4 and Section 2.1. The forward regularity statement does not supply the positive finite inverse proved here.
