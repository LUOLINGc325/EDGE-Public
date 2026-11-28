# Adaptive kernel confidence and sharp inference under model uncertainty

27 November 2026. Research manuscript.

## Abstract

We study how local kernel geometry controls confidence and observation
cost under sequential sampling. For compact unions of positive local-energy
balls on a finite metric graph, we identify the sharp function-dependent
cost of an honest uniform confidence band. The constant is
\[
 S(f)=\int_G\max_\theta\bigl(1-E_\theta(f)\bigr)_+w_\theta(x)\,dx.
\]
An explicit procedure learns the unknown function, estimates this geometry,
and combines conditional validation with a bounded-cost fallback. Its
coverage holds over the entire union for conditional sub-Gaussian errors.
At every fixed function, its expected cost has the sharp constant S(f)
when confidence tends to one before resolution tends to zero. A symmetric
stopped-likelihood argument and localized extremals give the matching
lower bound for all honest adaptive bands in the Gaussian submodel.

We also prove simultaneous ordinary-KRR confidence bounds for second-order
local-energy kernels on finite graphs and resolve the all-design growth
of the uncompressed signed-layer certificate for the fixed one-dimensional
Matérn-3/2 kernel. The latter certificate has a square-root logarithmic
upper bound, attained in order along explicit repeated designs. A
fourth-order energy argument converts it to logarithmic normalized
adaptive confidence width. Ordinary fixed-ridge GP-UCB consequently
attains cumulative regret with polynomial exponent 5/8, matching the
known minimax exponent up to logarithmic factors when a valid RKHS norm
bound is known. The model assumptions and quantifiers for these tasks
are kept separate throughout.

## Explanation and result map

A function that has nearly used up a candidate model's energy budget has
little room for an additional hidden excursion. The remaining budget is
\((1-E_\theta(f))_+\). Multiplying it by the local resistance density
describes where that candidate can still hide an excursion. If only one
candidate is known to be valid, the procedure must account for the largest
such possibility at each location. Its integral gives the sharp local
observation cost. The unknown function can be learned in an initial stage
whose cost is negligible in the stated confidence-first limit; a separate
validation step preserves coverage even when that initial estimate is poor.

| Result | Model information supplied | Output and guarantee | Principal scope |
| --- | --- | --- | --- |
| Part I, U1--U7 | Candidate union and a specified template | Exact template-certification constant and explicit sampling design | Fixed graph; compact uniformly positive coefficient families in U6; confidence limit before resolution limit |
| Part I, U8 | Candidate union; neither the true function nor a valid index | Honest band with a data-chosen center; sharp pointwise expected observation constant S(f) | Finite-sample union coverage; pointwise efficiency; conditional sub-Gaussian upper bound and Gaussian lower bound |
| Part II, Theorems 1--5 | Every displayed kernel uses a valid norm bound | Ordinary-KRR common-event calibration, matching fixed-kernel width order, and fixed-kernel optimization | General positive second-order local energies on a fixed finite graph; each sampling policy has its own probability event |
| Parts III--IV | Fixed Matérn-3/2 kernel; fixed positive ridge for asymptotic rates | Matching signed-layer growth, logarithmic normalized confidence, and ordinary GP-UCB exponent 5/8 | All deterministic designs for the certificate; every predictable policy for confidence; known valid norm bound for regret |

The general smooth-feature result in Part III concerns a certificate
obstruction. It does not provide a statistical lower bound or an
all-design upper bound for every smooth kernel. The unknown-valid-model
band theorem in Part I does not assert an optimization-regret oracle.

**Notation.** In Part I, sigma is the known positive noise scale and
epsilon is the desired band radius. In Parts II--IV, sigma_n(x) denotes
posterior standard deviation and R is a sub-Gaussian noise scale. The
matrix ridge convention is K+lambda^2 I throughout. Each part states its
own function-class assumptions. Equations in Part I carry U labels,
Part II uses numerical labels, Part III uses H labels, and Part IV uses
M labels. Section numbers are local to their part.

**Proof routes.** The template game is solved by a remaining-energy
compactness argument and a translated local-extremal calculation. The
unknown-center result adds strong-H1 pilot consistency, conditional
validation, and a paired-alternative lower bound. For fourth-order
Matérn sections, contraction of tail energy across zeros controls the
sum over sign components; within each component, a real-rooted
differential Rolle argument bounds level-set complexity.

## Reading guide and principal results

Part I solves the local sequential design problem for a union of energy
balls, then proves that one procedure can learn an unknown function and
return an honest confidence band at the same sharp observation constant.
The constant is the integral of the pointwise maximum of each candidate's
remaining energy times its local resistance density. The procedure knows
the model family, but neither the true function nor a valid candidate index.
Coverage is finite-sample and uniform over the union. Expected-cost
efficiency is pointwise, with confidence tending to one before spatial
resolution tends to zero; no uniform joint-limit claim is made.

Part II develops the simultaneous local-energy KRR theory with full
proofs. Part III gives a geometric-cluster lower bound and its
general first-derivative extension for the uncompressed signed-layer
certificate. Part IV proves the matching square-root logarithmic
all-design upper bound for the fixed Matérn-3/2 kernel. Combined with the
retained common-noise theorem, it gives logarithmic normalized noise
width and ordinary fixed-ridge GP-UCB regret with polynomial exponent
5/8. The latter theorem requires a known valid norm bound for that fixed
kernel. A sufficient-certificate lower bound is not a statistical lower
bound, and no unknown-valid-candidate regret oracle is asserted.

# Part I. Optimal exploration for uniform certification

# The energy-slack envelope law for sequential uniform certification

## Abstract

A valid kernel confidence bound need not identify which of several proposed kernel-norm certificates is true. We quantify the exploration required to certify a uniform neighborhood of a specified function when only one certificate is assumed valid. For a finite family of one-dimensional local-energy balls on a finite metric graph, we solve the small-resolution optimal-design game explicitly. At a template \(f_0\) lying strictly inside at least one ball, its answer is determined by
\[
 S(f_0)=\sum_e\int_e
 \max_j\bigl(1-E_j(f_0)\bigr)_+ w_{j,e}(x)\,dx.
\]
Here \(w_j\) is normalized resistance density and \(E_j\) is the complete normalized energy, including its killing measure. The optimal information per observation is asymptotic to \(\epsilon^4/(2\sigma^2S(f_0))\). We prove matching sequential lower and upper bounds, with the risk limit taken before the spatial-resolution limit. An explicit design samples in proportion to the energy-slack envelope, with a vanishing amount of mass at graph vertices. At the zero template, a separate constructive theorem gives nonasymptotic expected stopping bounds without a logarithm of the grid size, and matching lower dependence on the resistance envelope, accuracy, and confidence. The unknown valid candidate can cost linearly in the number of candidates even when every single kernel has bounded diagonal and bounded total resistance. These initial results concern template certification. Sections 7--9 extend them to compact infinite families, robust noise, and a procedure learning an unknown signal with the same sharp local observation constant. They do not establish a best-candidate oracle for optimization regret.

## 1. Models, certification, and retained scope

Let \(G\) be a finite connected compact metric graph with at least one edge. Each edge has a positive physical length and a fixed orientation. Loops and parallel edges are allowed; a loop contributes two incidences at its vertex. Write \(q\) for the number of edges.

A finite, known list of candidate energies is
\[
 E_j(f)=\sum_e\int_e\frac{|f'_e(x)|^2}{w_{j,e}(x)}\,dx
       +\int_G f^2\,d\nu_j,\qquad j=1,\ldots,K.                 \tag{U1}
\]
Functions are real, continuous at vertices, and edgewise \(H^1\). The resistance densities \(w_j\) are strictly positive and piecewise constant on a common finite partition of the edge interiors. Each \(\nu_j\) is a finite nonnegative Borel measure with \(\nu_j(G)>0\). In particular, every \(E_j\) is a squared Hilbert norm, and its unit ball
\[
 {\cal C}_j=\{f:E_j(f)\le1\}
\]
is compact in \(C(G)\). To see compactness, the derivative term bounds edgewise increments by Cauchy--Schwarz, and positive total killing mass bounds one constant mode; connectedness propagates that bound to the whole graph. Arzelà--Ascoli gives uniform precompactness. A uniform limit of an energy-bounded sequence belongs to the same ball by weak lower semicontinuity of the derivative term and convergence of the finite-measure term. The finite union
\[
 {\cal F}=\bigcup_{j=1}^K{\cal C}_j                              \tag{U2}
\]
is therefore compact in \(C(G)\). Only membership in this union is assumed.

For an original RKHS norm with resistance derivative \(r'_j\), killing measure \(\mu_j\), and a positive declared norm bound \(b_j\), normalization gives \(w_j=b_j^2r'_j\) and \(\nu_j=\mu_j/b_j^2\). Thus (U1) is a subclass of the local-energy family developed in the retained manuscript. The new assumption of a finite common coefficient partition is used in the explicit sharp design law; it is not imposed retrospectively on the older confidence theorem.

A known template \(f_0\) is continuous and edgewise \(H^1\), and satisfies \(E_j(f_0)<1\) for at least one \(j\). It need not belong to every candidate ball. Observe
\[
 Y_t=f(X_t)+\sigma Z_t,\qquad \sigma>0,                          \tag{U3}
\]
where \(Z_t\) are independent standard Gaussians. Locations are predictable from past observations and independent algorithmic randomization. Repeated locations and arbitrary computation are permitted.

Fix \(0<\epsilon\) sufficiently small that the compact alternative set
\[
 {\cal A}_\epsilon=\{g\in{\cal F}:\|g-f_0\|_\infty\ge\epsilon\}   \tag{U4}
\]
is nonempty. A certifier may stop at a stopping time \(\tau\), declaring that the signal is within \(\epsilon\) of \(f_0\). It is \(\delta\)-sound if
\[
 \sup_{g\in{\cal A}_\epsilon}{\mathbb P}_g(\tau<\infty)\le\delta. \tag{U5}
\]
It is template-complete if \({\mathbb P}_{f_0}(\tau<\infty)=1\). Expected sample size is evaluated at \(f_0\). An infinite expectation is allowed in lower bounds. Soundness at the equality boundary is stronger than needed for the closed band \(f_0\pm\epsilon\).

Before certification, outputting the full a priori envelope of \({\cal F}\), and after certification outputting \(f_0\pm\epsilon\), gives an anytime honest band. Such a band need not shrink away from the chosen template. Theorems U1--U5 alone do not promise finite stopping away from their supplied template. Theorem U8 below removes the supplied-template input and guarantees finite completion at every signal. Optimization regret remains a separate task.

The old local-energy simultaneous KRR results are retained in full in Part II. Their broader conditionally sub-Gaussian noise assumptions, their maximum-principle proof, their norm-validity requirements, and their unresolved general optimization questions remain unchanged. Gaussian noise in (U3) gives the exact likelihood identities and lower bounds. Section 8 supplies the worst-case conditional sub-Gaussian extension, also used by Theorem U8.

## 2. Exact sequential information game at fixed resolution

For a probability measure \(\pi\) on \(G\), put
\[
 J_\epsilon(\pi)
  =\min_{g\in{\cal A}_\epsilon}
      \int_G(g-f_0)^2\,d\pi,\qquad
 J_\epsilon^*=\sup_{\pi\in{\cal P}(G)}J_\epsilon(\pi).            \tag{U6}
\]
The minimum exists by compactness. The map in \(\pi\) is upper semicontinuous, since it is an infimum of continuous affine functions; hence the supremum is attained. It is positive: a measure with positive density on every edge has strictly positive integral for every alternative, and compactness makes the minimum positive.

Let \(V(\epsilon,\delta)\) be the infimum of \({\mathbb E}_{f_0}\tau\) over all sound, template-complete certifiers.

**Theorem U1 (fixed-resolution information characterization).** Under (U1)--(U5),
\[
 V(\epsilon,\delta)\ge
 \frac{2\sigma^2\log(1/\delta)}{J_\epsilon^*},\qquad
 \lim_{\delta\downarrow0}
 \frac{V(\epsilon,\delta)}{\log(1/\delta)}
 =\frac{2\sigma^2}{J_\epsilon^*}.                               \tag{U7}
\]
For each fixed design \(\pi\) with \(J_\epsilon(\pi)>0\), an explicit likelihood-intersection stopping rule attains the analogous limit with \(J_\epsilon(\pi)\). The general likelihood principle and change-of-measure argument are established sequential-testing methods; the explicit solution of their infinite-dimensional design game is Theorem U2.

### 2.1. Lower bound, including unbounded stopping times

Consider any eligible rule with \(0<{\mathbb E}_{f_0}\tau<\infty\). Define its expected occupation measure
\[
 \bar\pi(B)=
 \frac{{\mathbb E}_{f_0}\sum_{t\le\tau}{\bf1}_{\{X_t\in B\}}}
      {{\mathbb E}_{f_0}\tau}.                                 \tag{U8}
\]
This is a probability measure. Under any alternative \(g\), the same algorithm uses the same conditional sampling kernel at a given history. Therefore the relative entropy of the stopped histories through \(\tau\wedge n\) equals
\[
 \frac1{2\sigma^2}{\mathbb E}_{f_0}
     \sum_{t\le\tau\wedge n}(g(X_t)-f_0(X_t))^2.
\]
Data processing to the event \(\{\tau\le n\}\) gives a lower bound by its binary relative entropy. Under \(f_0\) the event probability tends to one; under \(g\) it is at most \(\delta\). Monotone convergence consequently yields
\[
 \frac{{\mathbb E}_{f_0}\tau}{2\sigma^2}
       \int(g-f_0)^2\,d\bar\pi\ge\log(1/\delta).
\]
The same inequality is trivial if the expectation is infinite. Taking the infimum over \(g\), followed by the supremum in (U6), proves the first assertion. There is no conditioning on a realized response-dependent design.

### 2.2. Likelihood-intersection construction

Sample locations independently from a fixed \(\pi\), independently of all noises, and reveal each location before its response. For \(g\in{\cal A}_\epsilon\), let \(L_n(g)\) be the log likelihood of the template divided by the likelihood of \(g\):
\[
 L_n(g)=\frac1{2\sigma^2}\sum_{t=1}^n
 \left[(Y_t-g(X_t))^2-(Y_t-f_0(X_t))^2\right].
\]
Stop at
\[
 \tau_\delta=\inf\left\{n\ge1:
        \inf_{g\in{\cal A}_\epsilon}L_n(g)\ge\log(1/\delta)
                  \right\}.                                  \tag{U9}
\]
The infimum is measurable: the alternative class is compact and has a countable dense subset in the uniform norm, and each finite-data score is continuous in that norm.

For each fixed true alternative \(g\), \(\exp L_n(g)\) is a nonnegative likelihood-ratio martingale. Stopping by (U9) implies that this particular martingale has reached \(1/\delta\), so Ville's inequality proves (U5). Neither a union bound over kernels nor a mixture prior over the alternatives is used in this soundness argument.

At the template write \(h=g-f_0\). Then
\[
 L_n(g)=\frac1{2\sigma^2}\sum_{t=1}^n
              \{h(X_t)^2-2\sigma Z_t h(X_t)\}.                 \tag{U10}
\]
The compact class of these \(h\)'s is bounded by some \(M<\infty\). For any fixed \(a>0\), a finite uniform-norm net, Hoeffding's inequality for the bounded terms \(h(X_t)^2\), and Gaussian exponential bounds for \(\sum Z_t h(X_t)\) show that constants \(C_a,c_a>0\) satisfy
\[
 {\mathbb P}_{f_0}\left\{
   \inf_g L_n(g)/n< J_\epsilon(\pi)/(2\sigma^2)-a
 \right\}\le C_a e^{-c_a n}.                                   \tag{U11}
\]
Here is a direct justification of the net step. If \(\|h-\tilde h\|_\infty\le r\), their square terms differ by at most \(2Mr+r^2\), and their noise terms differ in absolute value by at most \(2\sigma r n^{-1}\sum|Z_t|\). The last average exceeds any fixed number larger than \({\mathbb E}|Z_1|\) with exponentially small probability, by its finite moment generating function. Choose \(r\) so these errors are below the desired margin, and apply the finite union bound only to this fixed net. Its size is constant as \(\delta\) decreases.

Writing \(I=J_\epsilon(\pi)/(2\sigma^2)>0\), choose \(0< a< I\). For \(n\ge\log(1/\delta)/(I-a)\) the event \(\{\tau_\delta>n\}\) is contained in the event in (U11). Summing the exponential tail proves
\[
 \limsup_{\delta\downarrow0}
 \frac{{\mathbb E}_{f_0}\tau_\delta}{\log(1/\delta)}
 \le\frac1{I-a}.
\]
Let \(a\downarrow0\). This also proves finite expectation and template completeness. Applying the lower argument to a fixed iid design gives the reverse bound because
\[
 {\mathbb E}_{f_0}\sum_{t\le\tau}h(X_t)^2
 ={\mathbb E}_{f_0}\tau\int h^2\,d\pi;
\]
the indicator \(\{\tau\ge t\}\) is determined before \(X_t\). Choosing a maximizer of (U6) proves (U7).

For a fixed candidate and query \(x\), imposing \(g(x)\ge f_0(x)+\epsilon\), or the corresponding negative inequality, leaves a convex quadratic minimization over its energy ball. The Hilbert projection onto the representers at the observed points and at \(x\) preserves all evaluations and cannot increase energy. Thus each such inner problem reduces exactly to a finite-dimensional convex quadratic problem. The remaining minimization over \(x\in G\) is a global one-dimensional search. We do not assert a polynomial-time exact optimizer or turn a numerical lower bound into a sound certificate without a certified error bound.

## 3. An explicit solution: the energy-slack envelope

Define the available energies, their spatial envelope, and its mass by
\[
 s_j=(1-E_j(f_0))_+,\qquad
 W_e(x)=\max_{1\le j\le K}s_jw_{j,e}(x),\qquad
 S=\sum_e\int_e W_e(x)\,dx.                                    \tag{U12}
\]
At least one \(s_j\) is positive, so \(W\) is bounded above and below by positive constants on the graph and \(S>0\). The maximum is taken before integration. The entire energy of \(f_0\), including killing, enters \(s_j\).

Let \(m_\epsilon\) be the measure
\[
 dm_\epsilon=W_e(x)\,dx
       +\epsilon^2\sum_{v\in V(G)}\deg(v)\,\delta_v,\qquad
 \pi_\epsilon=\frac{m_\epsilon}{S+2q\epsilon^2}.                \tag{U13}
\]
The second term has vanishing total mass; it controls excursions at vertices.

**Theorem U2 (sharp local design law).** For fixed \(G\), candidates, and template as in Section 1,
\[
 \lim_{\epsilon\downarrow0}\frac{J_\epsilon^*}{\epsilon^4}
 =\lim_{\epsilon\downarrow0}
       \frac{J_\epsilon(\pi_\epsilon)}{\epsilon^4}
 =\frac1S.                                                    \tag{U14}
\]
In particular, the density proportional to \(W\), with the vertex correction in (U13), is asymptotically optimal among all sampling measures, including singular measures and measures depending on \(\epsilon\).

**Corollary U3 (sharp sequential cost and order of limits).**
\[
 \lim_{\epsilon\downarrow0}
   \epsilon^4\left[
      \lim_{\delta\downarrow0}
       \frac{V(\epsilon,\delta)}
            {2\sigma^2\log(1/\delta)}
             \right]=S.                                      \tag{U15}
\]
The likelihood rule using the explicit design \(\pi_\epsilon\) attains the same iterated limit. The limit is first in confidence, for fixed resolution, and then in resolution. No uniform assertion over every joint path \((\epsilon,\delta)\to(0,0)\) follows from this statement.

### 3.1. The edge inequality and boundary correction

For any real \(H^1\) function \(h\) on an edge with endpoints \(v,w\), and any \(x\) on that edge, integration of \((h^2)'=2hh'\) from both endpoints gives
\[
 h(x)^2\le
 \frac{h(v)^2+h(w)^2}{2}
 +\left(\int_e Wh^2\right)^{1/2}
  \left(\int_e\frac{|h'|^2}{W}\right)^{1/2}.                   \tag{U16}
\]
The formula also applies to a loop with its endpoint value counted twice.

Put \(A=\int_GWh^2\), \(b=\sum_v\deg(v)h(v)^2\), and
\(D=\sum_e\int_e|h'|^2/W\). If \(\|h\|_\infty\ge\epsilon\),
\[
 1\le \frac{b}{2\epsilon^2}
       +\sqrt{\frac{A}{\epsilon^4}\,D}.                        \tag{U17}
\]
If \(D\le1+\eta\) with \(\eta\ge0\), elementary minimization of
\(u+v\) subject to \(v/2+\sqrt{u(1+\eta)}\ge1\), \(u,v\ge0\),
gives
\[
 A+\epsilon^2b\ge\frac{\epsilon^4}{1+\eta}.                    \tag{U18}
\]
One may verify the minimization by setting \(t=\sqrt u\): for
\(0\le t\le(1+\eta)^{-1/2}\) the objective is at least
\(t^2+2-2\sqrt{1+\eta}\,t\), whose minimum on that interval is the endpoint value \(1/(1+\eta)\); for larger \(t\) the \(u\) term already has that size. At \(\eta=0\) the lower bound is exactly \(\epsilon^4\).

For \(f_0=0\), every \(g\in{\cal F}\) satisfies \(D\le1\) directly since \(W\ge w_j\) for its valid candidate. Thus in this case there is the finite-resolution inequality
\[
 J_\epsilon(\pi_\epsilon)
       \ge\frac{\epsilon^4}{S+2q\epsilon^2}.                   \tag{U19}
\]

### 3.2. Why the correct budget is remaining energy

For general \(f_0\), it is not valid to replace the difference energy by \(1-E_j(f_0)\) at an arbitrary finite distance. A compactness argument is needed to obtain that budget at the relevant small-distance scale.

Suppose \(\epsilon_n\downarrow0\), \(g_n\in{\cal A}_{\epsilon_n}\), and
\[
 \int(g_n-f_0)^2\,dm_{\epsilon_n}=O(\epsilon_n^4).              \tag{U20}
\]
After passing to a subsequence, all \(g_n\) belong to one \({\cal C}_j\).
Their \(W\)-weighted \(L^2\) distance to \(f_0\) tends to zero.
Compactness of \({\cal C}_j\) in \(C(G)\) then implies
\(g_n\to f_0\) uniformly, and \(f_0\in{\cal C}_j\).
Moreover \(g_n\rightharpoonup f_0\) in the energy Hilbert space:
every weakly convergent subsequence has that same uniform limit.
With \(h_n=g_n-f_0\),
\[
 E_j(h_n)
 =E_j(g_n)-E_j(f_0)
     -2\langle f_0,h_n\rangle_{E_j}
 \le1-E_j(f_0)+o(1).                                         \tag{U21}
\]

If \(E_j(f_0)<1\), then \(W\ge s_jw_j\), so
\[
 \sum_e\int\frac{|h'_n|^2}{W}
 \le E_j(h_n)/s_j\le1+o(1).
\]
If \(E_j(f_0)=1\), then \(E_j(h_n)=o(1)\). Since \(W\) and
\(w_j\) are positive bounded piecewise constant densities on a fixed
finite partition, their ratio is bounded, and the same derivative
quantity is \(o(1)\). A candidate with \(E_j(f_0)>1\) cannot occur in (U20).
Thus (U18) gives
\[
 \liminf_n\epsilon_n^{-4}
    \int h_n^2\,dm_{\epsilon_n}\ge1.                           \tag{U22}
\]
If (U20) fails along a subsequence, the desired lower bound is immediate. A contradiction argument using approximate minimizers therefore proves
\(\liminf J_\epsilon(\pi_\epsilon)/\epsilon^4\ge1/S\).

This argument includes templates that lie on the boundary of some candidates and outside others. It uses a strict interior point of at least one candidate; the case with \(S=0\) is not covered.

### 3.3. Local extremals against every possible design

Split the graph into the fixed coefficient cells. On cell \(\ell\), choose a candidate \(j(\ell)\) attaining
\(W_\ell=s_{j(\ell)}w_{j(\ell),\ell}>0\).
Use the resistance coordinate \(r=W_\ell x\) on that cell.
Its length in this coordinate is \(L_\ell\), and \(\sum L_\ell=S\).

Fix \(0<\eta<1\) and \(K_0>0\). Define the compactly supported profile
\[
 \psi_{K_0}(u)=
 \frac{(e^{-|u|}-e^{-K_0})_+}{1-e^{-K_0}},\qquad
 c_{K_0}=\int|\psi'_{K_0}|^2
       =\frac{1+e^{-K_0}}{1-e^{-K_0}},\qquad
 d_{K_0}=\int\psi_{K_0}^2.                                    \tag{U23}
\]
Both \(c_{K_0}\) and \(d_{K_0}\) tend to one as \(K_0\to\infty\).
Set \(a=(1+\eta)\epsilon\) and
\(b=a^2c_{K_0}/(1-\eta)\).
For every center \(z\) whose distance from the ends of the resistance
cell is at least \(K_0b\), put
\[
 h_z(r)=a\psi_{K_0}((r-z)/b)
\]
on that cell and zero elsewhere. Its maximum is \(a>\epsilon\).
Its derivative energy in candidate \(j(\ell)\) is exactly
\[
 \int\frac{|h'_z(x)|^2}{w_{j(\ell)}(x)}\,dx
   =s_{j(\ell)}\int|h'_z(r)|^2\,dr
   =s_{j(\ell)}(1-\eta).                                     \tag{U24}
\]

Uniformly over all these centers, the derivative cross term with \(f_0\)
tends to zero. Indeed Cauchy--Schwarz bounds it by a fixed constant
times the square root of the derivative energy of \(f_0\) on the support;
the support length tends uniformly to zero and the finitely many
derivative integrands are integrable. The killing cross term is bounded
by \(a\|f_0\|_\infty\nu_j(G)\), and the killing energy of the bump is
bounded by \(a^2\nu_j(G)\). Both tend to zero uniformly.
Since finitely many positive slacks occur among the selected candidates,
\[
 E_{j(\ell)}(f_0+h_z)
 \le E_{j(\ell)}(f_0)
       +s_{j(\ell)}(1-\eta)+o(1)<1
\]
for all sufficiently small \(\epsilon\). Therefore
\(f_0+h_z\in{\cal A}_\epsilon\).

Let \(\pi\) be any probability measure, without restrictions on atoms
or dependence on \(\epsilon\). For each fixed observation location \(y\),
integration over all admissible centers gives
\[
 \sum_\ell\int h_z(y)^2\,dz\le a^2 b\,d_{K_0}.                 \tag{U25}
\]
Only the cell containing \(y\) can contribute; at vertices or cell
boundaries all these bumps vanish. If there are \(P\) coefficient cells,
their total admissible center length is \(S-2PK_0b\) for small
\(\epsilon\). Fubini's theorem supplies at least one admissible \(z\)
with
\[
 \int h_z^2\,d\pi\le
 \frac{a^2 b\,d_{K_0}}{S-2PK_0b}.                              \tag{U26}
\]
This bound is uniform over \(\pi\). Consequently
\[
 \limsup_{\epsilon\downarrow0}
       \frac{J_\epsilon^*}{\epsilon^4}
 \le \frac{(1+\eta)^4c_{K_0}d_{K_0}}{(1-\eta)S}.
\]
First send \(\eta\downarrow0\), then \(K_0\to\infty\).
Together with (U22), this proves Theorem U2. No smoothness of the
killing measures, no conditioning on a chosen sampling design, and no
finite-grid approximation to the lower game is used.

## 4. Constructive nonasymptotic certification at zero

The sharp iterated limit should not be confused with a joint
nonasymptotic bound. This section supplies a separate explicit algorithm
and a finite-resolution lower bound for \(f_0=0\).

Now \(W=\max_jw_j\), \(S=\int W\), and
\(D_*=\max_j\nu_j(G)\). Choose a fixed grid containing all vertices and
subdivide each edge in its \(W\)-resistance coordinate with gaps at
most \(\epsilon^2/4\). The number \(M\) of distinct grid points satisfies
\[
 M\le |V(G)|+q+4S/\epsilon^2.                                  \tag{U27}
\]
For every \(f\in{\cal F}\),
\[
 |f(x)-f(y)|\le
       \left(\int_{[x,y]}W\right)^{1/2}
\]
on a common edge. Thus \(\|f\|_\infty\ge\epsilon\) implies that
one fixed grid point has absolute value at least \(\epsilon/2\).
Using the nearest grid point actually gives a strictly smaller
interpolation allowance than \(\epsilon/2\); the stated bound is safe.

Visit grid points in any fixed order. At one point let
\(S_m=\sum_{i=1}^mY_i\) denote its successive local observations.
Put \(a=\epsilon/2\), \(L=\log(1/\delta)\), and stop sampling that point
when
\[
 \frac{ma^2}{2\sigma^2}-\frac{a|S_m|}{\sigma^2}\ge L.           \tag{U28}
\]
Proceed to the next point. Certify the zero template only after all
points have stopped.

**Theorem U4 (no grid-size logarithm).** The preceding procedure is
\(\delta\)-sound for the entire union and is template-complete at zero.
For \(0<\delta<1\),
\[
 {\mathbb E}_0\tau
 \le M\left[1+\frac{\sigma^2}{\epsilon^2}
                   \{16\log(1/\delta)+256\}\right].            \tag{U29}
\]
The same soundness and expectation bound hold for adapted conditional
mean-zero \(\sigma\)-sub-Gaussian errors. This broader noise assertion
does not extend the exact-information formulas of Sections 2--3.

**Proof.**
At a point with mean \(\mu\ge a\),
\[
 \exp\{-aS_m/\sigma^2+ma^2/(2\sigma^2)\}
\]
is a test supermartingale; for \(\mu\le-a\), the analogous positive-sign
process is a test supermartingale. Event (U28) forces both processes
above \(1/\delta\). For each fixed bad \(f\), choose one fixed violating
grid point and the appropriate sign. The event that every point
certifies is contained in that single erroneous crossing event,
whose probability is at most \(\delta\). Conditional on the random
time at which sampling that point begins, the same supermartingale
argument applies. A union bound over points is unnecessary.

At zero, for \(m\ge m_0=\lceil4\sigma^2L/a^2\rceil\), failure of (U28)
at time \(m\) implies \(|S_m|>am/4\). Conditional sub-Gaussianity gives
\[
 {\mathbb P}_0(\tau_{\rm point}>m)
 \le2\exp\{-a^2m/(32\sigma^2)\}.
\]
Summing the tail from \(m_0\), and bounding the decreasing exponential
sum by its integral from \(m_0-1\) or, more simply, bounding the tail
from zero after the first \(m_0\) terms, yields
\[
 {\mathbb E}_0\tau_{\rm point}
 \le m_0+2/(1-e^{-a^2/(32\sigma^2)}).
\]
To obtain precisely the displayed constant without a discrete
overshoot term, use the alternative estimate
\[
 \sum_{m=m_0}^{\infty}
       2e^{-a^2m/(32\sigma^2)}
 \le \int_{m_0-1}^{\infty}
       2e^{-a^2t/(32\sigma^2)}dt
 \le 64\sigma^2/a^2
\]
when \(m_0\ge1\). Therefore
\({\mathbb E}_0\tau_{\rm point}\le
 1+4\sigma^2L/a^2+64\sigma^2/a^2\).
Insert \(a=\epsilon/2\), and sum conditional expected costs over the
successive points. Every point stops almost surely at zero, so the
finite sequence is template-complete. This proves (U29). \(\square\)

**Theorem U5 (finite-resolution necessity for every policy).**
Put \(\alpha_\epsilon=1-4\epsilon^2D_*>0\).
For coefficient cells of physical lengths \(\ell_l\) and envelope
densities \(W_l\), every \(\delta\)-sound certifier at zero with success
probability at least \(1-\beta>\delta\) satisfies
\[
 {\mathbb E}_0\tau\ge
 \frac{\sigma^2}{2\epsilon^2}
   {\rm kl}(1-\beta,\delta)
 \sum_l\left\lfloor
       \frac{\alpha_\epsilon\ell_lW_l}{16\epsilon^2}
          \right\rfloor.                                    \tag{U30}
\]
If all killing measures are supported at vertices, take
\(\alpha_\epsilon=1\).

**Proof.**
In each cell choose a candidate attaining \(W_l\). Place disjoint
triangular tents of height \(2\epsilon\) and base length
\(16\epsilon^2/(\alpha_\epsilon W_l)\), extending them by zero.
Each has derivative energy \(\alpha_\epsilon\) in that candidate
and killing energy at most \(4\epsilon^2D_*\); with vertex killing,
the latter is zero. Each is therefore an admissible alternative.
Sequential Gaussian relative entropy for its certification event is
at least \({\rm kl}(1-\beta,\delta)\), by the truncated-stopping argument
of Section 2.1. Since its squared height is at most \(4\epsilon^2\),
the expected number of samples inside its positive support is at least
\(\sigma^2{\rm kl}(1-\beta,\delta)/(2\epsilon^2)\).
All tent interiors are disjoint. Summing gives (U30). \(\square\)

At \(\beta=0\) the binary entropy is exactly \(\log(1/\delta)\). Under the present convention, a positive probability of never certifying gives infinite expected certification time, so the beta-general inequality can then be vacuous. A finite-time abstention model would require a separately defined total observation time; no such model is asserted here.
Since \(\sum\lfloor x_l\rfloor\ge(\sum x_l-P)_+\), (U29)--(U30)
match \(S\sigma^2\epsilon^{-4}\log(1/\delta)\) up to numerical
constants at sufficiently fine resolution and, for example,
\(0<\delta\le1/4\). Their explicit finite-scale forms retain the
partition and killing corrections. They do not impose an unjustified
asymptotic order on arbitrary growth of the model family.

If an arbitrary honest band has maximal width \(<2\epsilon\) at zero
with probability \(1-\beta\), the same tents give (U30) with
\({\rm kl}(1-\beta-\delta,\delta)\), when its first argument exceeds
\(\delta\): on the event that the narrow band also covers zero, it
excludes each height-\(2\epsilon\) tent. This is a lower bound on all
legitimate exploration strategies, unlike the older example that
sampled only a point where the alternatives coincide.

## 5. Linear cost of an unknown valid certificate

The next example separates the absence of a candidate-count term in
a simultaneous noise event from the exploration necessary for honest
inference over a union.

Partition \([0,1]\) into \(K\ge2\) intervals \(I_j\) of length \(1/K\).
For \(0<\eta\le1\), set
\[
 w_j(x)=K\,{\bf1}_{I_j}(x)+\eta\,{\bf1}_{I_j^c}(x),\qquad
 E_j(f)=f(0)^2+\int_0^1\frac{|f'|^2}{w_j}.                     \tag{U31}
\]
These energies have genuine kernels
\[
 k_j(s,t)=1+\int_0^{\min(s,t)}w_j(x)\,dx.
\]
Each kernel diagonal is at most \(2+\eta<4\), and each single-model
total resistance is \(1+\eta(1-1/K)\le2\). For \(f_0=0\), the
union envelope is \(W(x)=K\) everywhere, hence \(S=K\).
Theorem U2 gives
\[
 J_{\epsilon,{\rm union}}^*/\epsilon^4\to1/K,
 \qquad
 J_{\epsilon,j}^*/\epsilon^4
     \to[1+\eta(1-1/K)]^{-1}.                                  \tag{U32}
\]
Thus the ratio of optimal sequential certification costs converges to
\[
 \frac{K}{1+\eta(1-1/K)}.                                      \tag{U33}
\]
For each fixed \(K,\eta\), this is a statement in the stated iterated
limits. It is not a uniform simultaneous limit in \(K\) and
\(\epsilon^{-1}\). The finite-scale bounds in Section 4 state what is
available before that limit. The maximum resistance density in this example grows with K; bounded kernel diagonals do not provide a common resistance-Lipschitz constant independent of K.

No strategy can replace the envelope integral by the largest
individual total resistance with a universal constant independent
of \(K\). This conclusion covers arbitrary adaptive sampling,
randomized policies, stopping, and computation. It neither asserts
a universal linear-\(K\) regret lower bound nor contradicts
kernel-balancing algorithms whose goal is optimization.

For a nonzero template, replacing \(w_j\) by the remaining-energy
densities \(s_jw_j\) is essential. A candidate whose ball contains the
template only on its boundary has zero first-order slack in (U12);
a candidate that excludes the template is locally inactive. This is
not obtained by the norm triangle bound
\((1+\sqrt{E_j(f_0)})^2\), which in general gives a strictly larger,
incorrect leading constant.

## 6. Novelty boundaries and unresolved scopes

The sequential likelihood construction, Ville's inequality,
finite-arm intersection--union tests, and stopped Gaussian
change-of-measure bounds are background methods. Neiswanger and Ramdas
(ALT 2021) already construct function-valued confidence sequences
valid under arbitrary sequential sampling and misspecified GP priors.
Emmenegger, Mutný and Krause (NeurIPS 2023) develop sequential
likelihood-based confidence sets, including RKHS models.
Kaufmann, Koolen and Garivier (NeurIPS 2018) characterize finite-arm
minimum testing. Cai and Low (Annals of Statistics 2004) and Cai,
Low and Xia (Annals of Statistics 2013) establish between-class and
function-local modulus principles. Bull (Annals of Statistics 2013)
studies spatially adaptive sensing in nonparametric regression.
Active removal of a dimension logarithm has precedents in distilled
sensing and adaptive sensing; it is not claimed as a new principle.

The specific content of these results is the optimized graph
energy-slack formula (U12)--(U15), its explicit asymptotically optimal
sampling measure, its proof against arbitrary designs using local
extremals, the nonasymptotic whole-union certification comparison,
and the bounded-diagonal example (U31)--(U33). A literature check
must assess these precise statements rather than the existence of
anytime confidence sets in general.

The assumptions and limitations are substantive:

* The family, graph, coefficient partition, killing measures and
  template are fixed for the sharp spatial limit.
* Theorems U1--U7 assume that at least one candidate contains the supplied
  template strictly. Theorem U8 also treats boundary-only signals: their
  normalized epsilon-to-the-minus-four cost vanishes, without a finer rate.
* Sections 1--8 concern a supplied template. Section 9 learns the signal
  and its energy-slack envelope using an explicitly counted pilot and
  capped verification, while preserving uniform finite-sample honesty.
* Gaussian errors provide the lower information bound. Sections 8 and 9
  establish the matching worst-case guarantee for conditional
  sub-Gaussian errors, not an identical information constant for every
  individual non-Gaussian noise law.
* The sharp result is an iterated limit. The separate finite-resolution
  theorem supplies an order comparison, not its sharp constant.
* The likelihood minimization can be computationally difficult.
  Representer reduction is not a certified polynomial-time complexity result.
* No full oracle regret result for misspecified candidates is asserted.
* Literature comparisons are limited to the accessible sources described below;
  no global priority is asserted.



## 7. Compact infinite families of resistance functions

The finite-family formula has an extension that permits an infinite family
of spatially varying coefficients. It requires compactness and uniform
coercivity; it is not an assertion for every uncontrolled collection of
kernels.

Let \(\Theta\) be a compact metric space. Fix a finite partition of each
edge into positive-length cells. On each closed cell,
\(\theta\mapsto w_\theta\) is continuous into \(C(I)\) with its uniform
norm. Values at coefficient interfaces may be assigned either adjacent
value, since they do not affect the energy integrals. Assume
\[
 0< c\le w_\theta(x)\le C<\infty
\]
for all coefficients and almost every edge point. Let
\(\theta\mapsto\nu_\theta\) be weakly continuous as a map into finite
nonnegative Borel measures on \(G\), with
\(\inf_\theta\nu_\theta(G)>0\). Weak continuity and compactness also imply
a common finite upper bound on their total masses. Define \(E_\theta\)
by (U1), and let
\[
 {\cal F}=\bigcup_{\theta\in\Theta}\{f:E_\theta(f)\le1\}.
\]
Take a specified continuous edgewise \(H^1\) template with
\(E_{\theta_0}(f_0)<1\) for some \(\theta_0\). Set
\[
 s_\theta=(1-E_\theta(f_0))_+,\qquad
 W(x)=\max_{\theta\in\Theta}s_\theta w_\theta(x),\qquad
 S=\int_GW.                                                    \tag{U34}
\]
All maxima exist. On each coefficient cell, \(W\) is continuous and
bounded above and below by positive constants.

**Theorem U6 (compact-family extension).** Theorems U1--U3, including
the exact sharp constant, the explicit vertex-corrected design
\(\pi_\epsilon\), and the iterated expected-cost limit, remain valid
for this family. The upper bound (U29) of Theorem U4 at \(f_0=0\)
also remains valid with the new envelope \(W\). The explicit floor
formula (U30) was stated for piecewise constant coefficients and is
not asserted verbatim for arbitrary continuous coefficients.

This theorem allows genuinely infinite-dimensional compact coefficient
families, for example all resistance densities in a fixed bounded,
uniformly positive Hölder ball of positive exponent, together with a
weakly compact family of killing measures of masses in a fixed positive
interval. The parameter may encode the entire resistance function,
rather than just a finite list of scales. Compactness remains a
substantive assumption.

### 7.1. Compactness of the union and continuity of slack

Uniform coefficient bounds and a positive lower killing mass give a
common sup-norm bound and a common \(1/2\)-Hölder modulus along the
finitely many edges for every member of the union. Indeed, if the
energy is at most one, averaging the edgewise path inequality against
\(\nu_\theta/\nu_\theta(G)\) gives a uniform value bound, and
\(\int|f'|^2\le C\) gives the increment bound.

For any sequence \(f_n\in{\cal C}_{\theta_n}\), take a subsequence with
\(\theta_n\to\theta\), \(f_n\to f\) uniformly, and derivatives converging
weakly in edgewise \(L^2\). Uniform convergence of \(1/w_{\theta_n}\)
on every cell and weak lower semicontinuity imply
\[
 \int |f'|^2/w_\theta
       \le\liminf_n\int|f_n'|^2/w_{\theta_n}.
\]
Also
\[
 \int f_n^2\,d\nu_{\theta_n}\longrightarrow\int f^2\,d\nu_\theta:
\]
the error from replacing \(f_n^2\) by \(f^2\) is bounded by their uniform
difference times a common mass bound; weak convergence handles the
remaining fixed continuous integrand. Thus \(E_\theta(f)\le1\), and
the union is compact in \(C(G)\).

For fixed \(f_0\), the same coefficient convergence and weak convergence
of measures make \(E_\theta(f_0)\), and hence \(s_\theta\), continuous.
Compactness of the image of \(\Theta\) in each \(C(I)\) gives uniform
equicontinuity in the spatial coordinate. Since \(0\le s_\theta\le1\),
the maximum in (U34) is continuous on each cell. The one strict
candidate \(\theta_0\) makes
\(W\ge s_{\theta_0}w_{\theta_0}\ge s_{\theta_0}c>0\).

Theorem U1 depends only on compactness of \({\cal F}\) and continuity
of its functions, so its lower and upper likelihood arguments apply
unchanged. Its finite uniform-norm net is a net of the compact signal
class; it is not a counting argument over \(\Theta\).

### 7.2. Remaining energy for a moving candidate

To prove the lower half of the design law, consider any
\(\epsilon_n\downarrow0\), \(g_n\in{\cal C}_{\theta_n}\) satisfying
(U20), and put \(h_n=g_n-f_0\). The union compactness just proved
implies \(h_n\to0\) uniformly. Passing to a subsequence gives
\(\theta_n\to\theta\), weak derivative convergence \(h_n'\rightharpoonup0\),
and \(E_\theta(f_0)\le1\). The crucial variable-coefficient cross term
satisfies
\[
 \sum_e\int\frac{f_0'h_n'}{w_{\theta_n}}\longrightarrow0,        \tag{U35}
\]
because \(f_0'/w_{\theta_n}\to f_0'/w_\theta\) strongly in \(L^2\)
on the finite partition, while \(h_n'\) is weakly convergent and
bounded. The killing cross term tends to zero by the uniform
convergence of \(h_n\), boundedness of \(f_0\), and common mass bound.
Therefore
\[
 E_{\theta_n}(h_n)\le1-E_{\theta_n}(f_0)+o(1).                  \tag{U36}
\]

If \(E_\theta(f_0)<1\), the slacks \(s_{\theta_n}\) are eventually
bounded away from zero and \(W\ge s_{\theta_n}w_{\theta_n}\).
Equations (U36) and (U18) yield the same \(1/S\) lower bound as
before. If \(E_\theta(f_0)=1\), then \(E_{\theta_n}(h_n)=o(1)\);
the uniform ratio bound \(w_{\theta_n}/W\le C/(s_{\theta_0}c)\)
makes its \(W\)-derivative energy \(o(1)\), so (U18) again applies.
A limiting candidate with \(E_\theta(f_0)>1\) is excluded by
the compactness argument. This proves the required lower bound
without assuming that a finite candidate index eventually repeats.

### 7.3. Finite local approximations to the envelope

For the upper game bound, fix \(0<\zeta< S\). Refine the coefficient
partition into finitely many cells of sufficiently small physical
diameter. On each refined cell \(I_l\), choose a representative point
\(x_l\) and a candidate \(\theta_l\) attaining \(W(x_l)\).
Define a positive constant
\[
 \widetilde W_l=s_{\theta_l}\min_{x\in I_l}w_{\theta_l}(x).
\]
Then \(\widetilde W_l\le W(x)\) on that cell. Uniform
equicontinuity of \(W\) and of all \(w_\theta\) implies that the
refinement can be chosen so
\[
 \widetilde S=\sum_l|I_l|\widetilde W_l\ge S-\zeta.             \tag{U37}
\]
The chosen candidates have positive slack, because \(W(x_l)>0\).
There are only finitely many selected candidates for this fixed
refinement.

Repeat the localized-profile construction of Section 3.3 in the
coordinate \(r=\widetilde W_l x\). Its derivative energy in the
selected actual candidate is bounded by, rather than equal to,
\(s_{\theta_l}(1-\eta)\), because
\(\widetilde W_l\le s_{\theta_l}w_{\theta_l}(x)\).
All cross-term and killing estimates remain valid. The Fubini
argument now gives
\[
 \limsup_{\epsilon\downarrow0}
       \epsilon^{-4}J_\epsilon^*\le\frac1{\widetilde S}
       \le\frac1{S-\zeta}.
\]
Send \(\zeta\downarrow0\). This proves the upper half of (U14) and
therefore the entire sharp law and Corollary U3.

At zero, every signal has derivative energy at most one in the
envelope \(W=\max_\theta w_\theta\). The resistance-coordinate
grid and scalar tests of Section 4 therefore apply directly.
No choice of a “true index” from data is required.

## 8. A robust interpretation of the sequential constant

There is also a precise extension of the upper statistical argument,
distinct from claiming that every noise law has Gaussian information.
Keep the compact signal classes above and the fixed-design sampling
rule. Instead of iid Gaussian noise, assume adapted errors satisfying
\[
 {\mathbb E}[\exp(a\varepsilon_t)\mid{\cal F}_{t-1}]
       \le\exp(a^2\sigma^2/2)\quad(a\in\mathbb R),
\]
with the current design location included in the pre-response
filtration. For a fixed \(g\), use the same quadratic score \(L_n(g)\)
as in Section 2.2, without calling it the actual log likelihood under
a non-Gaussian law. Under true signal \(g\),
\[
 L_n(g)=\sum_{t\le n}
       \left[-\frac{h(X_t)\varepsilon_t}{\sigma^2}
             -\frac{h(X_t)^2}{2\sigma^2}\right],
 \qquad h=g-f_0.
\]
Its exponential is a nonnegative test supermartingale. Thus (U9)
is sound uniformly over the conditional sub-Gaussian class.

At the template, bounded predictable weights have sub-Gaussian
exponential tails, so the noise term for each member of the fixed
finite uniform-norm net obeys the same exponential estimate needed
in (U11). In addition,
\[
 {\mathbb E}[\exp(a|\varepsilon_t|)\mid{\cal F}_{t-1}]
       \le2\exp(a^2\sigma^2/2)
\]
controls the net error. The iid design controls the empirical square
terms as before. These estimates are uniform over admissible error
laws. Consequently the fixed-design rule satisfies
\[
 \limsup_{\delta\downarrow0}
 \frac{\sup_{\text{admissible errors}}
           {\mathbb E}_{f_0}\tau_\delta}{\log(1/\delta)}
 \le\frac{2\sigma^2}{J_\epsilon(\pi)}.                          \tag{U38}
\]

**Corollary U7 (robust minimax constant).** If the certifier must be
sound for every such error law and performance is its worst expected
sample size at \(f_0\), then the minimax value has exactly the same
fixed-resolution limit (U7) and spatial limit (U15).
The upper bound is (U38); the Gaussian model belongs to this class
and supplies the matching lower bound. This is a worst-case
statement over noise laws. A particular lighter-noise distribution
may permit a smaller sample constant.



## 9. Honest bands for an unknown signal

The template in Theorems U1--U7 is specified before sampling. This section
removes that input. A single procedure, which knows only the union class,
learns a center from data and returns a confidence band for an unknown
signal. Its expected observation count adapts to the same remaining-energy
geometry. The coverage guarantee is uniform over the entire union and is
finite-sample. The efficiency statement is pointwise in the signal, in the
iterated limit stated below; it is not a uniform efficiency assertion over
an H1 ball or a simultaneous limit in precision and confidence.

Use the compact-family assumptions of Section 7. They include finite
families as a special case. Write q for the number of edges and

\[
 W_0(x)=\max_{\theta\in\Theta}w_\theta(x),\quad S_0=\int_GW_0,
 \quad W_f(x)=\max_\theta(1-E_\theta(f))_+w_\theta(x),
 \quad S(f)=\int_GW_f.                                      \tag{U39}
\]

The unknown signal is any f in F. Here S(f) may be zero. A band of
radius epsilon means a reported function c and the set of all continuous
functions g with ||g-c||_infinity <= epsilon. Let N_sigma denote all
conditional sigma-sub-Gaussian error laws described in Section 8.

**Theorem U8 (one honest procedure learns the local geometry).** There is
a family of procedures A_(epsilon,delta), independent of the true f,
with a finite deterministic observation budget for every fixed
epsilon,delta, returning a radius-epsilon band C, such that

\[
 \inf_{f\in{\cal F}}\inf_{P\in{\cal N}_\sigma}
             P_f\{f\in C\}\ge1-\delta.                    \tag{U40}
\]

For every fixed f in F, its total observation count T satisfies

\[
 \limsup_{\epsilon\downarrow0}\epsilon^4
 \left[\limsup_{\delta\downarrow0}
 \frac{\sup_{P\in{\cal N}_\sigma}{\mathbb E}_{f,P}T}
                         {2\sigma^2\log(1/\delta)}\right]
 \le S(f).                                                 \tag{U41}
\]

Conversely, every family of almost surely terminating radius-epsilon
bands honest over F in the Gaussian model satisfies, at every fixed f
with S(f)>0,

\[
 \liminf_{\epsilon\downarrow0}\epsilon^4
 \left[\liminf_{\delta\downarrow0}
 \frac{{\mathbb E}_{f,\mathrm{Gaussian}}T}
                         {2\sigma^2\log(1/\delta)}\right]
 \ge S(f).                                                 \tag{U42}
\]

Thus the same explicit function of the true signal is the sharp local
constant for honest bands with a center learned from observations.
The upper and lower bounds match, even though neither the signal nor
a valid candidate index is supplied to the procedure. The lower bound
uses two opposite feasible perturbations, rather than losing a factor
by comparing just one alternative to the event of covering f.
If S(f)=0, (U41) gives
a vanishing normalized cost; no finer rate at such a boundary point is
asserted.

### 9.1. A pilot with strong H1 consistency

There is a known finite bound B on the H1 norm of every element of F.
For example, uniform ellipticity bounds the derivative norm, and the
positive lower killing mass bounds one average value. The path
inequality then bounds all values. The continuous, edgewise H1 space on
the finite graph is a Hilbert space and embeds continuously in C(G).

Put L=log(2/delta), increasing it to 1 if necessary. On each edge take
N=ceil(L^(1/8)) equal physical subintervals. At each distinct grid point
take r=ceil(L^(1/2)) observations. A common graph vertex is sampled once
and its estimate is used on all incident edges. Interpolate the sample
means linearly on each edge and project the resulting function radially
onto the closed H1 ball of radius B+1. Denote this pilot by f_hat.
Its observation count is O(L^(5/8))=o(L).

For each fixed f in F, the piecewise linear interpolant of the noiseless
grid values converges strongly to f in H1: on each cell its derivative
is the average of f', and these cell averages converge in L2. The value
part follows from the path inequality or the same approximation.
Conditional sub-Gaussian errors are martingale differences. Each nodal
sample-mean error has second moment at most sigma^2/r. Summing the
piecewise linear derivative and value energies therefore gives

\[
 \sup_{P\in{\cal N}_\sigma}
 {\mathbb E}_{f,P}\|I_N\bar Y-I_N f\|_{H^1}^2
       \le C_G\sigma^2(1+N^2)/r=o(1).                      \tag{U43}
\]

This estimate can also use (a-b)^2 <= 2a^2+2b^2 and does not require
independence between nodal estimates. Hilbert-ball projection is
nonexpansive and fixes f. Thus f_hat converges strongly in H1 in
probability, uniformly over admissible error laws, for each fixed f.
The convergence is not claimed uniformly over f in F.

On a fixed bounded H1 ball, uniform ellipticity and the common finite
upper killing mass imply

\[
 \sup_\theta|E_\theta(u)-E_\theta(v)|
                    \le C_B\|u-v\|_{H^1}.                \tag{U44}
\]

For the derivative term apply Cauchy--Schwarz to
(u'-v')(u'+v')/w_theta. For the killing term use the sup-norm
embedding and the common mass bound. Consequently, if
W_hat=max_theta (1-E_theta(f_hat))_+ w_theta, then
W_hat -> W_f uniformly on the finite coefficient cells, in the same
pointwise, noise-uniform probability sense. Always 0 <= W_hat <= W_0.

### 9.2. A continuous design and a finite verification cap

It suffices to specify 0< epsilon<=1/2. Set b=epsilon and

\[
 \widehat\pi_\epsilon=
 \frac{(\widehat W+bW_0)\,dx+
                 \epsilon^2\sum_v\deg(v)\delta_v}
      {\widehat S+bS_0+2q\epsilon^2},\qquad
 \pi_{0,\epsilon}=
 \frac{W_0\,dx+\epsilon^2\sum_v\deg(v)\delta_v}
      {S_0+2q\epsilon^2}.                                  \tag{U45}
\]

For each fixed epsilon, the design is continuous in W_hat, including
when the estimated total slack is zero. It converges in total variation
to pi_(f,epsilon), obtained by replacing W_hat by W_f. Moreover

\[
 \widehat\pi_\epsilon\ge\kappa\pi_{0,\epsilon},\qquad
 \kappa=\frac{b}{1+b}>0.                                  \tag{U46}
\]

Indeed, the numerator dominates b times the base numerator, and
S_hat <= S_0. The ratio b(S_0+2q epsilon^2)/
((1+b)S_0+2q epsilon^2) is at least b/(1+b).

Use fresh observations at iid locations with distribution
pi_hat_epsilon, with each location revealed before its response. Define

\[
 Q_n(g)=\frac1{2\sigma^2}\sum_{t=1}^n
           \{(Y_t-g(X_t))^2-(Y_t-\widehat f(X_t))^2\}.
                                                                    \tag{U47}
\]

Accept and return the band centered at f_hat at the first n for which

\[
 \inf_{g\in{\cal F}:\|g-\widehat f\|_\infty\ge\epsilon}
                           Q_n(g)\ge L.                   \tag{U48}
\]

An empty infimum is +infinity. The alternative set is compact, and
the score is continuous. Joint measurability with respect to the random
pilot and finite data follows by minimizing, over the fixed compact F,
Q_n(g)+m(epsilon-||g-f_hat||_infinity)_+ and sending the integer m to
infinity. Every penalized minimum is measurable by a fixed countable
dense subset of F. The minima increase to the constrained minimum:
compactness gives a convergent subsequence of minimizers with zero
constraint violation whenever the limit is finite; if the alternative
set is empty, the penalty is uniformly positive and the limit is
+infinity. This is an explicitly defined, possibly
computationally expensive optimization rule; no polynomial-time claim
is made for a general compactly indexed family.

Here is a cap depending only on known class parameters. For f,g in F,
the W_0 derivative energy of g-f is at most 4. The edge inequality
used in (U18), applied at height epsilon/2, gives

\[
 \|g-f\|_\infty\ge\epsilon/2
 \quad\Longrightarrow\quad
 \int(g-f)^2d\pi_{0,\epsilon}\ge
 j_0:=\frac{\epsilon^4}{64(S_0+2q\epsilon^2)}.              \tag{U49}
\]

To verify the constant, let A=int W_0(g-f)^2 and
B_v=sum_v deg(v)(g(v)-f(v))^2. Then
(epsilon/2)^2 <= B_v/2+sqrt(4A). Minimization over B_v>=0
gives A+(epsilon/2)^2 B_v >= (epsilon/2)^4/4;
the larger atomic weight epsilon^2 can only help.
Define

\[
 d_0=\frac{\kappa j_0}{4\sigma^2},\qquad
                         H=\lceil4L/d_0\rceil.            \tag{U50}
\]

Stop this verification stage after at most H observations. If it has
not accepted, use the fallback below. H is finite and O_epsilon(L).

### 9.3. A guaranteed fallback and finite-sample honesty

Make a deterministic grid in the W_0 resistance coordinate on every
edge, with gaps at most epsilon^2/16, including all vertices. There
are at most

\[
 M_\epsilon\le |V|+q+16S_0/\epsilon^2
\]

distinct locations. At each location obtain

\[
 m=\left\lceil\frac{32\sigma^2}{\epsilon^2}
                     \log\frac{4M_\epsilon}{\delta}\right\rceil
                                                               \tag{U51}
\]

fresh observations, and interpolate their averages linearly in this
resistance coordinate. Return the radius-epsilon band with this center.
The signal's W_0 derivative energy is at most one, so its oscillation
on each grid interval is at most epsilon/4. If every nodal sample mean
has error at most epsilon/4, the interpolated center has uniform error
at most epsilon/2. Conditional sub-Gaussian concentration and a union
bound show that this event has conditional probability at least
1-delta/2, also after an arbitrary preceding pilot and verification
history. Its cost M_epsilon m is O_epsilon(L), deterministically.

For the early-acceptance branch, condition on the entire pilot. If
||f-f_hat||_infinity >= epsilon, f is one of the alternatives in (U48).
Under true f, exp(Q_n(f)) is a test supermartingale by the conditional
MGF bound, even though f_hat is random and need not belong to F.
Acceptance implies this particular process has crossed exp(L)>=2/delta.
Ville's inequality bounds its probability by delta/2. If
||f-f_hat||_infinity < epsilon, the proposed band already covers f.
Combining the two branches proves (U40). All sample counts are bounded
by the pilot count plus H+M_epsilon m. Finite completion is therefore
unconditional; no statement that a misspecified template eventually
passes its test is needed.

### 9.4. Expected cost at each unknown signal

Write J^f_r(pi)=inf_{g in F:||g-f||_infinity>=r}
int(g-f)^2 d pi. For fixed epsilon, the limiting design pi_(f,epsilon)
has full support and all these nonempty separated alternatives have
strictly positive J. Conditional on the pilot, the per-observation
mean of (U47), under the actual true f, is exactly

\[
 D_{\widehat f,\widehat\pi}(g)=
 \frac{\int(g-f)^2d\widehat\pi
             -\int(\widehat f-f)^2d\widehat\pi}{2\sigma^2}.
                                                               \tag{U52}
\]

This identity, rather than an assumption that f_hat equals f, is the
reason the verification stage can adapt.

We record the uniform concentration needed for expectations. For any
fixed t>0 there are finite C_t,c_t>0, independent of the pilot, of its
bounded H1 center, of the design distribution, and of the allowed error
law, such that

\[
 P\left\{\inf_g\frac{Q_n(g)}n
             <\inf_g D_{\widehat f,\widehat\pi}(g)-t
                  \mid\hbox{pilot}\right\}
                         \le C_t e^{-c_t n}.               \tag{U53}
\]

The infima may be restricted to the compact alternative set in (U48).
To prove the bound simultaneously over F, take a finite uniform-norm
net of F. At its finitely many points, bounded-square iid design
averages obey Hoeffding bounds; predictable bounded-weight noise sums
obey the conditional sub-Gaussian bound. Replacing g by a net point
changes the normalized score by at most a constant times the net
radius times (1+n^(-1) sum |error_t|). The latter average has uniform
exponential tails since
E[exp(a|error_t|)|past,X_t] <= 2 exp(a^2 sigma^2/2).
All value bounds are common because f and f_hat lie in known bounded
H1 balls. These facts give (U53), including after conditioning on the
pilot. No net of the coefficient parameter space is needed.

Fix a in (0,1/2) and eta>0. Strong pilot consistency and total-variation
design continuity imply, outside an event with probability tending to
zero uniformly over allowed error laws,

\[
 \inf_{\|g-\widehat f\|_\infty\ge\epsilon}
 D_{\widehat f,\widehat\pi}(g)
 \ge\frac{J^f_{(1-a)\epsilon}(\pi_{f,\epsilon})}{2\sigma^2}
                                                            -\eta.
                                                               \tag{U54}
\]

For example use ||f_hat-f||_infinity <= a epsilon, the uniform bound
on the squared integrands, and total-variation convergence. Independently,
(U46), (U49), and sufficiently small pilot error imply that the same
infimum is at least d_0: take ||f_hat-f||_infinity <= epsilon/2
and its square at most kappa j_0/2. Therefore (U53) shows that, on a
good pilot, the chance verification reaches H is exponentially small
in L. Bad pilots have probability o(1). The probability of using the
fallback is consequently o(1), uniformly over the noise laws.

Let I=J^f_((1-a)epsilon)(pi_(f,epsilon))/(2 sigma^2)>0 and choose
eta< I/3. Summing (U53) from n>=ceil(L/(I-2eta)) gives, on a good pilot,
the upper bound L/(I-2eta)+O_eta(1) on the expected verification count.
On bad pilots that count is at most H=O_epsilon(L). Fallback cost is
O_epsilon(L) times an o(1) probability, and the pilot costs o(L).
First let delta decrease to zero and then eta decrease to zero. Thus

\[
 \limsup_{\delta\downarrow0}
 \frac{\sup_P{\mathbb E}_{f,P}T}{2\sigma^2\log(1/\delta)}
       \le \frac1{J^f_{(1-a)\epsilon}(\pi_{f,\epsilon})}.
                                                               \tag{U55}
\]

For S(f)>0 put r=(1-a)epsilon. The limiting design in (U45) dominates
the sharp template design pi^sharp_(f,r) by the factor

\[
 \frac{S(f)+2qr^2}{S(f)+bS_0+2q\epsilon^2}\longrightarrow1
                   \quad(\epsilon\downarrow0).             \tag{U56}
\]

Theorem U6 gives J^f_r(pi^sharp_(f,r))~r^4/S(f). Multiply (U55)
by epsilon^4, let epsilon decrease, and then let a decrease to zero.
This proves (U41) for positive slack.

If S(f)=0, every candidate that contains f has energy exactly one.
For r=(1-a)epsilon,

\[
 \frac{J^f_r(\pi_{0,\epsilon})}{\epsilon^4}
                                      \longrightarrow+\infty.\tag{U57}
\]

Indeed, otherwise choose g_n in the alternative set with integral
O(epsilon_n^4). The uniformly positive, cellwise continuous density of pi_0,epsilon and
union compactness force g_n -> f uniformly. Select their candidate
parameters theta_n along a convergent subsequence. The moving-candidate
argument (U35)--(U36) gives E_(theta_n)(g_n-f)=o(1): the limiting
candidate contains f and therefore has energy one at f. Since
W_0>=w_(theta_n), the W_0 derivative energy D_n tends to zero.
Meanwhile A_n=int W_0(g_n-f)^2=O(epsilon_n^4).

To handle maxima at vertices as well as in edge interiors, use a fixed
edge trace inequality, without discarding D_n. In the W_0 resistance
coordinate an edge has a fixed length R_e>0. For any h in H1 on it,
integrating h(x)^2-h(y)^2 and averaging over y gives

\[
 \|h\|_{\infty,e}^2
       \le\frac{1}{R_e}\int_e W_0h^2
          +2\sqrt{\left(\int_eW_0h^2\right)
                        \left(\int_e|h'|^2/W_0\right)}.
                                                               \tag{U57a}
\]

Choose an edge containing a maximum point, including an incident edge
when that point is a vertex. With R_min=min_e R_e>0, this implies
r^2 <= A_n/R_min+2 sqrt(A_n D_n)=o(epsilon_n^2), a contradiction.
Finally, when S(f)=0 the limiting design pi_(f,epsilon) in (U45)
dominates pi_0,epsilon by the coefficient
b(S_0+2q epsilon^2)/(bS_0+2q epsilon^2), which tends to one because
b=epsilon. Hence its J/epsilon^4 also diverges. Equation (U55) proves
(U41) with right side zero. No alteration of (U45) is needed.

### 9.5. The all-policy lower bound for unknown centers

Fix f with S(f)>0. Infinite expected cost makes the lower bound
immediate, so suppose E_f T< infinity. We first prove a symmetric
stopped-experiment lemma. Let h be any bounded function for which
g_+=f+h and g_-=f-h both belong to F and ||h||_infinity>epsilon.
No radius-epsilon band can contain both g_+ and g_-. Write
A_+={g_+ not in C} and A_-={g_- not in C}. Then A_+ union A_- is
the whole stopped sample space and P_(g_+)(A_+),P_(g_-)(A_-)<=delta.
Under true f, define

\[
 D=\sum_{t\le T}\frac{h(X_t)^2}{2\sigma^2},\qquad
 M=\sum_{t\le T}\frac{h(X_t)\varepsilon_t}{\sigma^2}.
                                                               \tag{U58}
\]

The stopped log likelihood ratios of f to g_+ and g_- are D-M and
D+M respectively. Predictability of X_t and Gaussian errors imply
E_f M^2=2 E_f D. This identity follows first for T truncated at n;
bounded h and E_f T< infinity give L2 convergence of the martingale,
and monotone convergence of its quadratic variation.
For any u>0, change of measure on each of the events A_+,A_- yields

\[
 P_f\{D+|M|< u\}\le2e^u\delta.                              \tag{U59}
\]

Indeed, on that event both log likelihood ratios are below u and at
least one failure event occurs; its f probability is at most e^u
times its probability under the corresponding alternative. The stopped
likelihood identity is justified by finite stopped transcripts and
then increasing horizons; the procedures terminate almost surely
under each member of F.

Put ell=log(1/delta), u=ell-sqrt(ell), and, for sufficiently large ell,
c_delta=u(1-2 exp(-sqrt(ell)))>0. If d=E_f D, then (U59) and
Cauchy--Schwarz imply d+sqrt(2d)>=c_delta. Solving this quadratic
inequality gives the uniform bound

\[
 {\mathbb E}_fD\ge
 b_\delta:=c_\delta+1-\sqrt{2c_\delta+1},\qquad
                       b_\delta/\log(1/\delta)\to1.       \tag{U60}
\]

It holds for every such symmetric perturbation, regardless of the
sampling policy or the random reported center.

Now use the compact-family finite-cell approximation of Section 7.3
with total resistance S_tilde>=S(f)-zeta, for 0< zeta< S(f). On each
cell choose its strictly valid candidate. Fix eta in (0,1), K>0, set
a=(1+eta)epsilon, and form the truncated exponential profile h_z of
Section 3.3, with scale

\[
 t_a=\frac{a^2 c_K}{1-\eta},\qquad
 c_K=\int\psi_K'^2,\quad d_K=\int\psi_K^2.
\]

Both f+h_z and f-h_z belong to the selected energy ball for every
allowed center z once epsilon is small enough. The bump consumes at
most (1-eta) times that candidate's slack. The absolute values of both
cross terms vanish uniformly over centers by the same absolute
continuity and killing-mass bounds as before. This proves two-sided
feasibility; it does not assume a globally symmetric union around f.

Let P be the finite number of refined cells and restrict each center
to be at least K t_a from its cell endpoints. The total length of the
allowed centers, in their local resistance coordinates, is
S_tilde-2P K t_a for small epsilon. For every physical point y, the
same exact Fubini calculation gives

\[
 \sum_{\text{cells}}\int h_z(y)^2\,dz\le a^2 t_a d_K.
                                                               \tag{U61}
\]

Apply (U60) to every h_z and integrate it over all centers. Tonelli's
theorem applies to the nonnegative stopped squared terms; adaptively
chosen X_t cause no change. Equations (U58) and (U61) imply

\[
 {\mathbb E}_fT\ge
 \frac{2\sigma^2 b_\delta
                    (\widetilde S-2P Kt_a)}{a^2 t_a d_K}
 =\frac{2\sigma^2 b_\delta(1-\eta)
                    (\widetilde S-2P Kt_a)}{a^4c_Kd_K}.
                                                               \tag{U62}
\]

First let delta decrease to zero at fixed epsilon, then let epsilon
decrease to zero. Finally send eta down to zero, K to infinity
(c_K d_K -> 1), and zeta down to zero. This proves the sharp lower
bound (U42). It uses the honesty requirement at the paired alternatives
but does not require the output center to be consistent under f as a
separate assumption. For a procedure honest for all sub-Gaussian laws,
its worst-law expected cost is at least its Gaussian expected cost.

### 9.6. What adaptation this result does and does not establish

The new procedure has no supplied true template, no supplied valid
candidate index, and no assumption that every candidate norm bound is
valid. It estimates the entire slack envelope from data and has a
uniform finite-sample coverage guarantee. At each fixed signal its
expected cost attains the sharp constant of a lower bound for every
honest adaptive procedure, in the iterated asymptotic sense of (U41)--
(U42). The lower bound is governed by the union envelope rather than
the best single candidate. The bounded-diagonal example of Section 5
therefore remains an obstruction to an unpenalized best-candidate
sample-complexity oracle, even though the true signal is unknown.

The result does not assert a regret oracle, adaptation between
different smoothness orders, a rate uniform over all signals, or a
joint limit when epsilon and delta change together. These distinctions
matter: the pilot's H1 approximation bias has no uniform convergence
rate on an H1 ball, and the proof deliberately takes delta to zero
first. The exact local constant now applies to both supplied-template
certification and bands whose center is learned from noisy data.


## 10. Closest comparisons for the additional results

Estimating an optimal sampling distribution from data and stopping by a
likelihood threshold are established ideas. Poiani, Bernasconi and Celli
(AISTATS 2026, Section 2 and Theorems 2--3) develop asymptotically optimal
pure exploration with possibly infinitely many correct answers, for a
fixed finite set of experiments and finite-dimensional answer spaces.
Theorem U8 instead has a continuum of sampling locations and an
infinite-dimensional union of functions. Its contribution is the explicit
sharp energy-slack integral, the proof that it remains attainable with an
unknown center, and the paired localized lower bound against all adaptive
bands. Infinite answers or estimated oracle sampling alone are not novelty
claims.

Gamboa and Roustant (2025 preprint, Sections 1--3) construct global RKHS
confidence regions from exact function observations on an iid random
design, using control of an estimated RKHS norm. This is a direct
precedent for norm-informed bands. Theorem U8 has noisy adaptive
sampling, uniform coverage over an unknown-valid energy union, and a
matching expected sequential cost. The comparison here is to the
accessible 2025 manuscript; its 2026 Electronic Journal of Statistics
publication record is listed separately, without claiming a line-by-line
comparison to an inaccessible final PDF.

For the fourth-order result in Part IV, Scarlett, Bogunovic and Cevher
(COLT 2017, Theorem 2) give the worst-case regret lower exponent used
there. Existing nearly optimal GP bandit procedures and generic sequential
confidence-set constructions are not new. The specific conclusion is
for the unchanged ordinary fixed-ridge Matérn-3/2 KRR predictor under
predictable noisy sampling. The proof controls sign components by
fourth-order energy contraction and real-rooted differential Rolle
arguments. It does not rely on treating a response-dependent design as
independent of its errors.

The October 2026 preprint by Takeno, Iwazaki and Takeuchi studies
UCB-style algorithms with Gaussian data thinning and a phased-elimination
combination. Only its official indexed abstract was accessible in this
comparison, so no unverified theorem-level separation from its full text
is asserted. The present proof is self-contained about its own fixed
kernel, fixed ridge, and conditional sub-Gaussian scope. Publication
priority is not certified by these comparisons.

## References for the new certification results

- [S01] T. Tony Cai, Mark G. Low. *An adaptation theory for nonparametric confidence intervals*. The Annals of Statistics, 2004. DOI: [10.1214/009053604000000049](https://doi.org/10.1214/009053604000000049).
- [S02] Marc Hoffmann, Richard Nickl. *On adaptive inference and confidence bands*. The Annals of Statistics, 2011. DOI: [10.1214/11-AOS903](https://doi.org/10.1214/11-AOS903).
- [S03] Adam D. Bull. *Honest adaptive confidence bands and self-similar functions*. Electronic Journal of Statistics, 2012. DOI: [10.1214/12-EJS720](https://doi.org/10.1214/12-EJS720).
- [S04] Willie Neiswanger, Aaditya Ramdas. *Uncertainty quantification using martingales for misspecified Gaussian processes*. Algorithmic Learning Theory; Proceedings of Machine Learning Research, 2021. [Primary source](https://proceedings.mlr.press/v132/neiswanger21a.html).
- [S05] Nicolas Emmenegger, Mojmír Mutný, Andreas Krause. *Likelihood Ratio Confidence Sets for Sequential Decision Making*. Advances in Neural Information Processing Systems 36, 2023. DOI: [10.52202/075280-1159](https://doi.org/10.52202/075280-1159).
- [S06] Hamish Flynn, David Reeb. *Tighter Confidence Bounds for Sequential Kernel Regression*. AISTATS; Proceedings of Machine Learning Research, 2025. [Primary source](https://proceedings.mlr.press/v258/flynn25a.html).
- [S07] Juliusz Ziomek, Masaki Adachi, Michael A. Osborne. *Bayesian Optimisation with Unknown Hyperparameters: Regret Bounds Logarithmically Closer to Optimal*. Advances in Neural Information Processing Systems 37, 2024. DOI: [10.52202/079017-2741](https://doi.org/10.52202/079017-2741).
- [S08] Yusha Liu, Aarti Singh. *Adaptation to Misspecified Kernel Regularity in Kernelised Bandits*. AISTATS; Proceedings of Machine Learning Research, 2023. [Primary source](https://proceedings.mlr.press/v206/liu23c.html).
- [S09] Parnian Kassraie, Jonas Rothfuss, Andreas Krause. *Meta-Learning Hypothesis Spaces for Sequential Decision-making*. ICML; Proceedings of Machine Learning Research, 2022. [Primary source](https://proceedings.mlr.press/v162/kassraie22a.html).
- [S10] Parnian Kassraie, Nicolas Emmenegger, Andreas Krause, Aldo Pacchiano. *Anytime Model Selection in Linear Bandits*. Advances in Neural Information Processing Systems 36, 2023. DOI: [10.52202/075280-1282](https://doi.org/10.52202/075280-1282).
- [S11] Emilie Kaufmann, Olivier Cappé, Aurélien Garivier. *On the Complexity of Best-Arm Identification in Multi-Armed Bandit Models*. Journal of Machine Learning Research, 2016. [Primary source](https://www.jmlr.org/beta/papers/v17/kaufman16a.html).
- [S12] Sebastian Arnold, Georgios Gavrilopoulos, Benedikt Schulz, Johanna Ziegel. *Sequential model confidence sets*. Journal of the Royal Statistical Society Series B, 2026. DOI: [10.1093/jrsssb/qkag066](https://doi.org/10.1093/jrsssb/qkag066).
- [S13] Larry Wasserman, Aaditya Ramdas, Sivaraman Balakrishnan. *Universal inference*. Proceedings of the National Academy of Sciences, 2020. DOI: [10.1073/pnas.1922664117](https://doi.org/10.1073/pnas.1922664117).
- [S14] Steven R. Howard, Aaditya Ramdas, Jon McAuliffe, Jasjeet Sekhon. *Time-uniform, nonparametric, nonasymptotic confidence sequences*. The Annals of Statistics, 2021. DOI: [10.1214/20-AOS1991](https://doi.org/10.1214/20-AOS1991).
- [S15] Adam D. Bull. *Spatially-adaptive sensing in nonparametric regression*. The Annals of Statistics, 2013. DOI: [10.1214/12-AOS1064](https://doi.org/10.1214/12-AOS1064).
- [S16] Jarvis Haupt, Rui M. Castro, Robert Nowak. *Distilled Sensing: Adaptive Sampling for Sparse Detection and Estimation*. IEEE Transactions on Information Theory, 2011. DOI: [10.1109/TIT.2011.2162269](https://doi.org/10.1109/TIT.2011.2162269).
- [S17] Rui M. Castro. *Adaptive sensing performance lower bounds for sparse signal detection and support estimation*. Bernoulli, 2014. DOI: [10.3150/13-BEJ555](https://doi.org/10.3150/13-BEJ555).
- [S18] Emilie Kaufmann, Wouter M. Koolen, Aurélien Garivier. *Sequential Test for the Lowest Mean: From Thompson to Murphy Sampling*. Advances in Neural Information Processing Systems 31, 2018. [Primary source](https://proceedings.neurips.cc/paper/2018/hash/7c78335a8924215ea5c22fda1aac7b75-Abstract.html).
- [S19] T. Tony Cai, Mark G. Low, Yin Xia. *Adaptive confidence intervals for regression functions under shape constraints*. The Annals of Statistics, 2013. DOI: [10.1214/12-AOS1068](https://doi.org/10.1214/12-AOS1068).
- [S20] Haichen Hu, David Simchi-Levi. *Tight Sequential Confidence Intervals for Online Kernel Regression*. arXiv preprint, 2026. [Primary source](https://arxiv.org/abs/2611.19772).
- [S21] Ami Tavory, Noa Cohen. *Prequential E-Values for Selected-GP Near-Optimality Certificates*. arXiv preprint; formal workshop status not verified from accessible primary text, 2026. [Primary source](https://arxiv.org/abs/2609.39123).



22. Poiani, R., Bernasconi, M. and Celli, A. (2026). Pure Exploration with Infinite Answers. AISTATS, PMLR 300:2989--2997. Proceedings: https://proceedings.mlr.press/v300/poiani26a.html . Accessible author manuscript: https://arxiv.org/pdf/2505.22473 .
23. Gamboa, F. and Roustant, O. (2025). Non-asymptotic confidence regions on RKHS. The Paley-Wiener and standard Sobolev space cases. https://arxiv.org/pdf/2507.06657 . Published 2026 record: Electronic Journal of Statistics 20(2), 4763--4794, DOI:10.1214/26-EJS2591; final published text was not used for a theorem-level comparison here.
24. Scarlett, J., Bogunovic, I. and Cevher, V. (2017). Lower Bounds on Regret for Noisy Gaussian Process Bandit Optimization. COLT, PMLR 65:1723--1742. https://proceedings.mlr.press/v65/scarlett17a.html .
25. Takeno, S., Iwazaki, S. and Takeuchi, I. (2026). Near-Optimal Regret Bounds for UCB-Style Gaussian Process Bandits via Data Thinning. arXiv:2610.28136. https://arxiv.org/abs/2610.28136 . Official indexed abstract only in the present comparison.

# Part II. Simultaneous local-energy confidence theory

This part proves the simultaneous local-energy confidence theory, including its fixed-kernel lower bounds, selection obstructions, and optimization consequences. Its general signed-layer theorem is the input to Parts III--IV. Those parts prove matching square-root logarithmic certificate growth and a logarithmic adaptive statistical upper bound for the fixed Matérn-3/2 kernel; a matching logarithmic statistical lower bound is not proved.

# Simultaneous adaptive confidence for local-energy kernels on metric graphs

## Abstract

We study ordinary kernel ridge regression under predictable sampling and conditionally sub-Gaussian noise on a finite compact metric graph. The kernels are the reproducing kernels of positive second-order local energies, expressed in resistance coordinates with an arbitrary finite nonnegative killing measure. A single measurable noise event controls every time, every query, every positive ridge parameter, and every kernel in this infinite-dimensional family, including response-dependent selections. The bound contains no cardinality or covering-number term for the kernel family. At fixed geometric and regularization scales its posterior-normalized noise width is of order the square root of a logarithm of sample size. For every individual fixed kernel and ridge, a deterministic repeated design gives a matching Gaussian lower order. Two selection counterexamples identify limits: graph complexity can cost a square-root factor, and exponentially small ridge can permit square-root-sample-size noise fitting even on one interval. An all-time noise-energy bound provides the matching extreme-scale upper order. Finally, a direct interpolation argument bounds the information gain by the square root of sample size. Ordinary fixed-ridge GP-UCB consequently attains the optimal three-quarter polynomial regret exponent on each fixed graph energy ball, up to logarithmic factors. An envelope policy also has an oracle comparison when every candidate norm certificate is valid, while a two-kernel construction shows linear regret if this is weakened to existence of one valid candidate. Beyond local energies, we derive a computable signed-layer certificate for arbitrary one-dimensional canonical-Hölder kernel families; fixed Matérn-3/2 examples show why positivity and a compressed variation bound cannot be assumed. The signed certificate does not by itself establish a worst-design logarithmic rate. All results concern fixed RKHS signals; they do not assume that the signal is sampled from a Gaussian process.

## 1. Model and main results

### 1.1. Local energies and their kernels

Let $G$ be a fixed finite connected compact metric graph with $E\ge1$ edges, $V$ vertices, and positive edge lengths $\ell_e$. Loops and parallel edges are allowed. Each oriented edge is identified with $[0,\ell_e]$, with the prescribed endpoint identifications. Write $\ell_* =\max_e\ell_e$.

A parameter $\theta$ specifies strictly increasing Lipschitz homeomorphisms

$$
r_{\theta,e}:[0,\ell_e]\longrightarrow[0,R_{\theta,e}],
\qquad r_{\theta,e}(0)=0,
\qquad R_{\theta,e}>0,
\tag{1}
$$

and a finite nonnegative Borel measure $\nu_\theta$ with $0\lt \nu_\theta(G)\lt \infty$. Choose any finite positive constant $D_\theta$ such that

$$|r_{\theta,e}(s)-r_{\theta,e}(t)|\le D_\theta|s-t|\quad\text{on every edge}. \tag{2}$$

The family need not have a common $D_\theta$, a common spectral gap, or a common bound on kernel amplitude or killing mass. Define $H_\theta$ to be the continuous functions on $G$ whose resistance-coordinate representatives $U_e=u_e\circ r_{\theta,e}^{-1}$ belong to $H^1([0,R_{\theta,e}])$. Its inner product is

$$
\mathcal E_\theta(u,v)
=\sum_e\int_0^{R_{\theta,e}} U'_e(s)V'_e(s)\,ds
+\int_G uv\,d\nu_\theta.
\tag{3}
$$

Section 2 proves that this is an RKHS, with continuous kernel $k_\theta$. In particular, all point evaluations are nonzero.

The familiar expression $\sum_e\int a_e u'_e v'_e\,dt+\int uv\,d\nu$ is included by taking $r_e(t)=\int_0^t a_e(s)^{-1}\,ds$, where $a_e$ is measurable, finite almost everywhere, and bounded below by a positive constant. No uniform upper bound on $a_e$ is required. Formula (3), rather than an informal differential operator, specifies the domain when coefficients are unbounded. Nonnegative integrable potentials, interior killing atoms, vertex Robin masses, and finite singular killing measures are included. We do not assert the results for signed potentials or arbitrary nonlocal quadratic energies.

### 1.2. Sequential observations and the unchanged predictor

Let $(\mathcal F_i)_{i\ge0}$ be a filtration, let $X_i\in G$ be $\mathcal F_{i-1}$-measurable, and require each noise $\varepsilon_i$ to be $\mathcal F_i$-measurable. The filtration therefore contains the observation history. We observe

$$Y_i=f(X_i)+\varepsilon_i,\qquad
\mathbb E[e^{a\varepsilon_i}\mid\mathcal F_{i-1}]
\le e^{a^2R^2/2}\quad(a\in\mathbb R). \tag{4}$$

Here $f$ is fixed, $R\ge0$, and independent policy randomization can be included in the filtration. A statement for a parameter $\theta$ requires $f\in H_\theta$; write $B_\theta=\|f\|_{H_\theta}$. Any genuinely valid upper bound can replace $B_\theta$. Kernel selection does not itself estimate or certify this norm.

For $n\ge1$, a parameter $\theta$, and any $\lambda>0$, put

$$
K=(k_\theta(X_i,X_j))_{i,j\le n},\quad
k_X(x)=(k_\theta(X_i,x))_{i\le n},\quad A=K+\lambda^2I,
$$
$$
\mu_{n,\theta,\lambda}(x)=k_X(x)^TA^{-1}Y_{1:n},\qquad
\sigma_{n,\theta,\lambda}(x)^2
=k_\theta(x,x)-k_X(x)^TA^{-1}k_X(x).
\tag{5}
$$

These are ordinary KRR quantities; neither the estimator nor its normalization is replaced. The final design is never conditioned on as though it were independent of the noises. At $n=0$, set $\mu_0=0$ and $\sigma_0(x)^2=k_\theta(x,x)$.

### 1.3. Explicit simultaneous bound

Fix $0\lt \delta\lt 1$. For integers $j\ge0$ and $n\ge1$, define

$$
M_j=2^j,\quad J_j=E\frac{M_j(M_j+1)}2+V,\quad p=2E+1+V,
\tag{6}
$$
$$
u_{n,j}=\log\frac{6J_j n^2(n+1)(j+1)(j+2)}\delta,
\qquad v_n=\log\frac{6n(n+1)}\delta,
\tag{7}
$$
$$
j(n,\theta,\lambda)=
\left\lceil\log_2\max\left\{1,\frac{D_\theta\ell_*n^2}{\lambda^2}\right\}\right\rceil,
\qquad H_n=2n\log2+4\log(3/\delta),
\tag{8}
$$
$$
Q_{n,\theta,\lambda}(\delta)
=\min\left\{\sqrt{2p\,u_{n,j(n,\theta,\lambda)}}+\sqrt{2v_n},\ \sqrt{H_n}\right\}.
\tag{9}
$$

**Theorem 1 (all times, all local-energy kernels, and all positive ridges).** Under the adapted sequential model of Section 1.2, an explicit measurable event of probability at least $1-\delta$ satisfies, simultaneously for every $n\ge1$, every admissible $\theta$ for which $f\in H_\theta$, every $\lambda>0$, and every $x\in G$,

$$
\frac{|f(x)-\mu_{n,\theta,\lambda}(x)|}
{\sigma_{n,\theta,\lambda}(x)}
\le B_\theta+\frac R\lambda Q_{n,\theta,\lambda}(\delta).
\tag{10}
$$

The denominator is strictly positive. The event allows arbitrary measurable choices of the kernel, ridge, query, and inspection time after the available responses have been seen. It is constructed without a union over kernels. In particular, there is no cardinality or metric-entropy charge for the family of resistance maps and killing measures.

If $D_\theta\le D_0$ and $\lambda\ge\lambda_0>0$, then

$$Q_{n,\theta,\lambda}(\delta)
\le C_{G,D_0,\lambda_0}\sqrt{\log(n/\delta)}
\quad(n\ge2), \tag{11}$$

uniformly in the kernel and ridge. Equation (10), rather than (11), is the assertion when the geometric scale or ridge is allowed to degenerate with $n$. In particular, (10) is not a claim of a constant independent of $\lambda$ multiplying $\sqrt{\log n}$ for all $\lambda>0$.

For a fixed kernel $k_\theta$ and ridge $\lambda$, let $\rho^*_{n,\theta,\lambda}(\delta;B,R)$ be the smallest deterministic scalar radius giving simultaneous spatial coverage in (5), for every adapted sequential model of Section 1.2 with $\|f\|_{H_\theta}\le B$. This optimizes the scalar radius, not the estimator.

**Theorem 2 (matching fixed-kernel order).** For every fixed $\theta$ and $\lambda>0$ there are positive constants depending only on $G,\theta,\lambda$ such that

$$
\rho^*_{n,\theta,\lambda}(\delta;B,R)
\asymp_{G,\theta,\lambda}
B+\frac R\lambda\sqrt{\log(n/\delta)},
\quad n\ge4,\quad0\lt \delta\le\tfrac14.
\tag{12}
$$

The noise lower bound already uses deterministic locations and independent Gaussian errors. It is not a lower bound for every estimator, a fixed prespecified query, or an additional penalty due to adaptive design. The constants in the lower bound are not uniform over degenerating kernels.

Theorems 3 and 4 below show, respectively, that graph-size dependence and an extreme-small-ridge square-root-$n$ regime cannot be removed from all-kernel statements. Theorem 5 gives a fixed-kernel information-gain bound and a matching polynomial regret exponent for sequential optimization. Sections 7–9 then treat confidence-envelope kernel selection, a general signed-layer certificate, and explicit limits of two higher-order proof shortcuts.

### 1.4. Relation to existing work

Vakili, Scarlett and Javidi [V21] formulated the tight online RKHS confidence problem. Lattimore [L23] developed adaptive regression lower bounds. Hu and Simchi-Levi [HS26] announce a worst-kernel discrete-time characterization using a different combined kernel; the present source check reaches its official indexed abstract, not its full theorem statements. We make no assertion about every result in that unavailable text. Our positive theorem is restricted to the local energies (3).

Adaptive regularization is already established by Durand, Maillard and Pineau [DMP18]. Flynn and Reeb [FR25] improve general sequential confidence sets, and Whitehouse, Ramdas and Wu [WRW23] obtain improved kernel-bandit bounds by a general concentration and regularization analysis. The claim here is the simultaneous logarithmic width over a specified infinite-dimensional local-energy family, rather than the first adaptive tuning rule or a general improvement for every kernel.

Markov kernels and their sparse precision structure are classical; see Ding and Zhang [DZ18] and the metric-graph constructions and inference theory of Bolin, Simas and Wallin [BSW26]. Li, Sanz-Alonso and Yang [LSY26] study Bayesian optimization on metric graphs using covariance operators $L^{-2\alpha}$. Their Theorem 2.4 assumes $\alpha>1/2$, and their displayed confidence multiplier retains an information-gain term. For a positive second-order operator $L$, our energy kernel is $L^{-1}$, corresponding to the rough endpoint $\alpha=1/2$. This is a precise point of comparison, not a claim that optimization on graphs is new.

Existing methods also address unknown hyperparameters [BSK19, CLH22, ZAO24], under different signal models, expanding RKHS classes, or finite candidate families. Ziomek, Adachi and Osborne [ZAO24N] already prove an oracle comparison for unknown length scale and extend their balancing method to unknown RKHS norm. The final proceedings Theorem 4.1 and Appendix F are the relevant comparison. Our envelope application assumes all norm certificates are valid and does not improve their unknown-valid-candidate result. The interval-atomic dual norm underlying signed multiscale bounds is also established [GLM18]; Section 8 gives its predictable-design KRR application without claiming a new duality principle. Recent official indexed abstracts report near-optimal UCB-style results using data thinning under Gaussian noise [TII26], and broad kernel-bandit lower bounds including low-smoothness Matérn rates [MS26]. Their full texts were unavailable in this source check. Accordingly, we do not claim that the three-quarter minimax exponent itself is new, or that earlier UCB-style algorithms all lack near-optimal rates. Our optimization statement concerns the unchanged predictor, a fixed ridge, and the full local-energy graph class.

The usual maximum-principle tools, Gaussian decomposition, information-gain regret reduction, and bandit change-of-measure argument used below are attributed background methods. The contributions are the uniform statistical conclusions, their fixed-kernel rate characterization, and the explicit limits of simultaneous selection. The mathematical arguments are given here and do not import an uninspected result. No global-priority claim or claim for all Matérn smoothness parameters is made.

## 2. The energy space and posterior geometry

### 2.1. Completeness, evaluation, and finite interpolation

For two points joined by a graph path, Cauchy-Schwarz in resistance coordinates gives

$$
|u(x)-u(y)|\le\sqrt{R_{\mathrm{path}}(x,y)}
\left(\sum_e\int|U'_e|^2\right)^{1/2}.
\tag{13}
$$

Every simple path has resistance length at most $R_{\mathrm{tot}}=\sum_eR_{\theta,e}$. If $m_\nu=\nu_\theta(G)>0$, averaging (13) against $\nu_\theta/m_\nu$ yields

$$
|u(x)|\le
m_\nu^{-1/2}\|u\|_{L^2(\nu_\theta)}
+\sqrt{R_{\mathrm{tot}}}\left(\sum_e\int|U'_e|^2\right)^{1/2}
\le(m_\nu^{-1/2}+\sqrt{R_{\mathrm{tot}}})\|u\|_{H_\theta}.
\tag{14}
$$

Zero energy forces a constant on a connected graph and then forces that constant to vanish. An energy-Cauchy sequence has uniformly convergent continuous representatives, Cauchy derivatives in the finitely many resistance-coordinate $L^2$ spaces, and a limit satisfying the edgewise fundamental theorem of calculus and vertex matching conditions. Uniform convergence and the finiteness of $\nu_\theta$ handle the measure term. Thus $H_\theta$ is complete and evaluations are continuous. Riesz representation supplies $k_\theta$. Equation (13) makes the evaluation representers continuous in their RKHS norm, and therefore makes the kernel jointly continuous.

The constant function one belongs to $H_\theta$, so each evaluation is nonzero. Piecewise affine interpolation in resistance coordinates realizes arbitrary values at finitely many distinct graph points, with consistent endpoint values at vertices. Consequently their evaluation functionals are independent and their Gram matrix is strictly positive definite. Repeated observation points are nevertheless allowed in (5), since $\lambda>0$ makes $A$ invertible without distinctness.

### 2.2. Resolvent identity

For a finite design and query $x$, write

$$h_x(t)=k_\theta(x,t)-k_X(x)^TA^{-1}k_X(t).$$

The finite-rank resolvent identity, or direct substitution, gives

$$
\mathcal E_\theta(h_x,v)
+\lambda^{-2}\sum_i h_x(X_i)v(X_i)=v(x)
\quad(v\in H_\theta).
\tag{15}
$$

In particular,

$$
\|h_x\|_{H_\theta}^2+
\lambda^{-2}\sum_i h_x(X_i)^2=h_x(x)=\sigma(x)^2>0.
\tag{16}
$$

If the right side were zero then $h_x=0$, contradicting (15) with $v=1$. No normalization such as $k_\theta(x,x)\le1$ is needed.

**Lemma 1 (positivity, query maximum, and subunit influence).** For every design, kernel, ridge, and query,

$$
0\le h_x(t)\le h_x(x),\qquad
z_i=(A^{-1}k_X(x))_i\ge0,\qquad
\sum_i z_i\le1,\qquad h_x(X_i)=\lambda^2z_i.
\tag{17}
$$

**Proof.** Sobolev truncations are valid on every resistance edge. Testing (15) with $h_- =\max\{-h_x,0\}$ gives

$$-\mathcal E_\theta(h_-,h_-)-\lambda^{-2}\sum_i h_-(X_i)^2=h_-(x)\ge0,$$

so $h_x\ge0$. Put $M=h_x(x)>0$ and $b=(h_x-M)_+$. Its value at $x$ is zero, while

$$\mathcal E_\theta(h_x,b)=\mathcal E_\theta(b,b)+M\int b\,d\nu_\theta.$$

The empirical term in (15) is also nonnegative. Hence $b=0$, proving the global maximum without any restriction on graph cycles.

Matrix multiplication gives $h_x(X_i)=\lambda^2z_i$. To prove the mass bound, define $m(t)=k_X(t)^TA^{-1}\mathbf1$. Its weak equation has right side $\lambda^{-2}\sum_i v(X_i)$. Use $b=(m-1)_+$, subtract the empirical right side, and use the zero derivative of a constant to obtain

$$\mathcal E_\theta(b,b)+\int b\,d\nu_\theta+\lambda^{-2}\sum_i b(X_i)^2=0.$$

Thus $m\le1$, and $m(x)=\sum_i z_i$. This proves (17). $\square$

**Lemma 2 (shape and modulus).** On an edge not containing the query in its interior, $h_x$ is convex in resistance coordinates. On the query edge it is convex separately to the left and right of the query. For $a\ge0$, the strict superlevel set on edge interiors is a union of at most $2E+1$ intervals. Counting vertices separately adds at most $V$ singleton components. Moreover, on the same physical edge,

$$|h_x(s)-h_x(t)|\le\sigma(x)\sqrt{D_\theta|s-t|}. \tag{18}$$

**Proof.** Compactly supported tests in a resistance-edge interior are admissible. In distributional form, away from the query, (15) states

$$
d h'_x=h_x\,d\widetilde\nu_\theta
+\lambda^{-2}\sum_{i:X_i\text{ in the edge}}h_x(X_i)\delta_{r(X_i)}.
\tag{19}
$$

Here $\widetilde\nu_\theta$ is the pushforward of the interior killing measure. The right side is a finite nonnegative measure. The derivative has a nondecreasing representative, so $h_x$ is convex there. On the source edge, its distributional second derivative contains in addition one negative unit atom at the query; split the edge there.

For a convex function on an interval, a strict superlevel set has at most two interval components. On the source edge there are at most three: below the global maximum, the two components adjacent to the query join through it; at or above the maximum the strict superlevel set is empty. Strictly monotone coordinate changes preserve these component counts. The possible observation atoms and their multiplicities do not add components. Finally, apply (13) on the segment between $s,t$ and use $\|h_x\|_{H_\theta}\le\sigma(x)$ from (16). $\square$

The normalized weights

$$g_x(t)=\frac{h_x(t)}{\lambda^2\sigma(x)}$$

satisfy, simultaneously and pathwise,

$$
g_x\ge0,\qquad
(\sup_G g_x)\sum_i g_x(X_i)\le\lambda^{-2},\qquad
\sum_i g_x(X_i)^2\le\lambda^{-2},
\tag{20}
$$
$$|g_x(s)-g_x(t)|\le\lambda^{-2}\sqrt{D_\theta|s-t|}
\quad\text{on each edge}. \tag{21}$$

The first budget follows by multiplying the maximum $\sigma(x)/\lambda^2$ by the mass bound $1/\sigma(x)$; the second follows from (16). These two distinct budgets will supply the shape bound and energy cap.

## 3. A common noise event

### 3.1. Deterministic spatial cells and predictable sums

For each $j$, partition every open edge interior into $M_j$ consecutive physical-coordinate cells, with a fixed half-open convention at internal cell boundaries. Retain every graph vertex as its own singleton cell. The cells constitute a genuine disjoint partition of $G$. The elementary sets are consecutive blocks of cells on one edge and vertex singletons. Their number is exactly $J_j$ in (6).

For one such deterministic set $I$, set

$$S_{I,n}=\sum_{i\le n}\mathbf1_{\{X_i\in I\}}\varepsilon_i,
\qquad N_{I,n}=\sum_{i\le n}\mathbf1_{\{X_i\in I\}}.$$

Predictability and (4) imply, by iteration,

$$\mathbb E\exp\{aS_{I,n}-a^2R^2N_{I,n}/2\}\le1. \tag{22}$$

Suppose first $R>0$. For each integer $m\in\{1,\ldots,n\}$ choose $a=\sqrt{2u_{n,j}}/(R\sqrt m)$. Markov's inequality on $\{N_{I,n}=m\}$, followed by the corresponding negative tilt, gives

$$\Pr\{|S_{I,n}|\ge R\sqrt{2m u_{n,j}},\ N_{I,n}=m\}\le2e^{-u_{n,j}}.$$

Union over sets, counts, times, and resolutions bounds the total failure probability by

$$
\sum_{n\ge1,j\ge0}2J_jn e^{-u_{n,j}}
=\frac\delta3\sum_{n\ge1}\frac1{n(n+1)}
\sum_{j\ge0}\frac1{(j+1)(j+2)}=\frac\delta3.
\tag{23}
$$

On the resulting event,

$$|S_{I,n}|\le R\sqrt{2u_{n,j}N_{I,n}}\quad\text{for all }n,j,I. \tag{24}$$

The zero-count case is exactly zero. A second use of (4) gives, except with total probability at most $\delta/3$,

$$|\varepsilon_i|\le R\sqrt{2v_i}\quad\text{for every }i\ge1. \tag{25}$$

The finite-time derivation followed by a countable intersection avoids any measurability assertion about an uncountable kernel supremum.

### 3.2. Lower envelopes and layer integration

Let $g\ge0$ be any continuous, possibly response-selected function whose strict superlevel sets have at most $p$ elementary interval or vertex components, whose budget is $(\sup g)\sum_i g(X_i)\le A_0^2$, and whose edge modulus is $|g(s)-g(t)|\le L_0\sqrt{|s-t|}$. For an edge cell $C$, use the lower envelope $a_C=\inf_{\overline C}g$; for a vertex cell use its exact value. Then

$$0\le a_{C(X_i)}\le g(X_i),\qquad
g(X_i)-a_{C(X_i)}\le L_0\sqrt{\ell_*/M_j}. \tag{26}$$

At any level, eligible edge cells form at most the number of interval components of the continuous strict superlevel set. In fact, two eligible closed cells in one component have every intervening closed cell in that component; continuity and compactness make its infimum strictly above the level. Vertex cells add at most their stated singleton count. Thus (24) and Cauchy-Schwarz over at most $p$ disjoint blocks give a bound $R\sqrt{2p u_{n,j}N_a}$ for the noise sum on the lower-envelope superlevel set, where $N_a$ is its observation count.

Finite layer integration, followed by Cauchy-Schwarz in the level variable, now gives

$$
\left|\sum_i a_{C(X_i)}\varepsilon_i\right|
\le R\sqrt{2p u_{n,j}}\int_0^{a_*}\sqrt{N_a}\,da
\le R\sqrt{2p u_{n,j}}\sqrt{a_*\sum_i a_{C(X_i)}}
\le A_0 R\sqrt{2p u_{n,j}},
\tag{27}
$$

where $a_* =\max_i a_{C(X_i)}$. When $a_*=0$ the sum vanishes. From (25)-(26), the remainder is at most $nL_0\sqrt{\ell_*/M_j}R\sqrt{2v_n}$. Consequently the same event works for every such $g$, every admissible value of its constants, and every $j$.

Apply this to (20)-(21), with $A_0=1/\lambda$, $L_0=\sqrt{D_\theta}/\lambda^2$, and $j$ from (8). The remainder is at most $(R/\lambda)\sqrt{2v_n}$.

### 3.3. A time-uniform noise-energy cap

Let $Z$ be an auxiliary independent standard Gaussian. The identity $\mathbb E_Ze^{Zt/\sqrt2}=e^{t^2/4}$, conditional Tonelli, and (4) show

$$\mathbb E[e^{\varepsilon_i^2/(4R^2)}\mid\mathcal F_{i-1}]
\le\mathbb E_Ze^{Z^2/4}=\sqrt2. \tag{28}$$

Therefore

$$\exp\left\{\sum_{i\le n}\frac{\varepsilon_i^2}{4R^2}-\frac{n\log2}{2}\right\}$$

is a nonnegative supermartingale starting at one. The nonnegative-supermartingale maximal inequality, proved by stopping at its first crossing and applying the expectation bound, gives with probability at least $1-\delta/3$,

$$\sum_{i\le n}\varepsilon_i^2\le R^2H_n\quad\text{for every }n. \tag{29}$$

Equations (20) and (29) yield $|\sum_i g_x(X_i)\varepsilon_i|\le(R/\lambda)\sqrt{H_n}$, simultaneously in every posterior weight under consideration.

### 3.4. Completion of Theorem 1

The signal-noise decomposition is

$$f(x)-\mu_{n,\theta,\lambda}(x)
=\mathcal E_\theta(h_x,f)-\sum_i z_i\varepsilon_i. \tag{30}$$

By (16) its normalized signal term is at most $B_\theta$, and the normalized noise term is $\sum_i g_x(X_i)\varepsilon_i$. Intersecting the three events above proves (10) with their smaller bound. If $R=0$, the conditional MGF assumption forces all noises to vanish almost surely; the bias inequality alone proves the statement without any division by $R$.

If $D_\theta\le D_0$ and $\lambda\ge\lambda_0$, then $j=O_{D_0,\ell_*,\lambda_0}(1+\log n)$ and $\log J_j=O_G(1+j)$. Substitution in (7) proves (11). At $n=0$, the RKHS Cauchy-Schwarz bound applies. All-time validity also applies at any almost surely finite stopping time. No optimal iterated-logarithm constant is asserted.

## 4. Matching lower bounds for every fixed kernel

Fix $\theta$ and choose one edge of resistance length $R_e>0$. For $m\ge1$, let its $m$ distinct interior sites have resistance coordinates $jR_e/(m+1)$. Write $K_m$ for their kernel matrix and $Q_m=K_m^{-1}$.

**Lemma 3 (interpolation precision bound).** With $C_\theta=8/R_e+\nu_\theta(G)$,

$$Q_m\preceq C_\theta m I_m. \tag{31}$$

**Proof.** For values $y_1,\ldots,y_m$, interpolate affinely in resistance coordinates with endpoint values $y_0=y_{m+1}=0$, and set the function to zero off this edge. It is vertex-compatible, including for a loop. Its derivative energy is

$$\frac{m+1}{R_e}\sum_{j=0}^m(y_{j+1}-y_j)^2
\le\frac{4(m+1)}{R_e}\sum_{j=1}^m y_j^2.$$

Its killing energy is at most $\nu_\theta(G)\max_j y_j^2$. The minimum-norm interpolant has squared norm $y^TQ_my$, proving (31). $\square$

For $n\ge4$, set $m=\lfloor\sqrt n\rfloor$, $q=\lfloor n/m\rfloor$, and distribute all $n$ observations at the $m$ sites with multiplicities $q_j\in\{q,q+1\}$. Then $q\ge m$. Use $f=0$ and independent $N(0,R^2)$ errors. If $D_m=\operatorname{diag}(q_j)$, $C=(Q_m+\lambda^{-2}D_m)^{-1}$, and $S=\operatorname{diag}(C_{jj})$, grouping repeated observations gives a normalized Gaussian vector with covariance

$$\Sigma=\frac{R^2}{\lambda^4}S^{-1/2}CD_mCS^{-1/2}. \tag{32}$$

Indeed, if $e_j$ is the sum of the errors at site $j$, the predictor there is $\lambda^{-2}Ce$, its variance normalization is $C_{jj}$, and $\operatorname{Cov}(e)=R^2D_m$. These identities also follow from the normal equations of minimum-norm interpolation followed by the diagonal observation penalty.

By (31),

$$\frac{\lambda^2}{q+1+\lambda^2C_\theta m}I\preceq C\preceq\frac{\lambda^2}{q}I,
\qquad CD_mC\succeq qC^2,\qquad S\preceq\frac{\lambda^2}{q}I.$$

Positive congruences, without commuting different matrices, therefore give

$$\Sigma\succeq
\left[\frac{R}{\lambda(2+C_\theta\lambda^2)}\right]^2I.
\tag{33}$$

For $R>0$ put $a=R/[\lambda(2+C_\theta\lambda^2)]$. The Gaussian vector has a representation in distribution $a\xi+\eta$, where $\xi$ has independent standard normal coordinates and $\eta$ is an independent Gaussian with the residual positive semidefinite covariance. Conditional on $\eta$, a translated interval has Gaussian probability at most that of the centered interval of the same length. Hence

$$\Pr\{\max_j|Z_j|\le t\}\le[2\Phi(t/a)-1]^m,$$

and necessarily

$$\rho^*_{n,\theta,\lambda}\ge
\frac{R}{\lambda(2+C_\theta\lambda^2)}
\Phi^{-1}\left(\frac{1+(1-\delta)^{1/m}}2\right).
\tag{34}$$

For completeness, the quantile is bounded below by a universal positive constant times $\sqrt{\log(n/\delta)}$ when $n\ge4$ and $\delta\le1/4$. To see this, put $p_0=1-(1-\delta)^{1/m}$. Since $1-e^{-x}\le x$ and $-\log(1-\delta)\le4\delta/3$, we have $p_0\le4\delta/(3m)\le1/6$. For $0\lt p\le1/6$, the normal quantile $t=\Phi^{-1}(1-p/2)$ obeys $t\ge c\sqrt{\log(1/p)}$: the ratio is continuous and positive on every compact subinterval, while the elementary lower tail estimate obtained by integrating the density on $[t,t+1/(t+1)]$ bounds $\log(1/p)$ by a constant multiple of $1+t^2$. Thus a universal $c>0$ exists on this whole range. Finally, $m\ge\sqrt n/2$ implies $\log(1/p_0)\ge c'\log(n/\delta)$ on the stated domain. This establishes the noise half of (12), including arbitrarily small $\delta$. If $R=0$ it is absent.

For the bias half, choose distinct points $x_0,x_1$ and put

$$d^2=k(x_1,x_1)-\frac{k(x_0,x_1)^2}{k(x_0,x_0)}>0,
\qquad
f=\frac B d\left(k_{x_1}-\frac{k(x_0,x_1)}{k(x_0,x_0)}k_{x_0}\right).$$

Observe only $x_0$ with zero noise. Then $\|f\|=B$, $f(x_0)=0$, $f(x_1)=Bd$, and $\mu=0$. Because $\sigma(x_1)\le\sqrt{k(x_1,x_1)}$,

$$\rho^*_{n,\theta,\lambda}\ge
B\sqrt{1-\frac{k(x_0,x_1)^2}{k(x_0,x_0)k(x_1,x_1)}}. \tag{35}$$

The maximum of the two separate lower bounds is at least half their sum with the smaller constant. Together with Theorem 1 this proves Theorem 2 for all $B,R\ge0$.

## 5. Limits of simultaneous kernel selection

### 5.1. A topology-dependent cost

**Theorem 3 (bounded killing selection on a star).** For the star graph with $m\ge1$ unit edges, there is a predetermined family of $2^m$ local-energy kernels, all with conductivity one and leaf killing coefficients at most six, for which a response-selected member satisfies

$$\Pr\left\{\frac{|\mu_m(o)|}{\sigma_m(o)}
\ge\frac{3Rm}{16\sqrt{m+1}}\right\}\ge\frac12. \tag{36}$$

Here the query $o$ is the fixed center, $f=0$, $\lambda=1$, and the design takes one sample at each leaf with independent Rademacher noise $\pm R$.

**Proof.** For $\eta\in\{0,6\}^m$, define

$$\mathcal E_\eta(u,u)=\sum_{j=1}^m\int_0^1|u'_j|^2
+u(o)^2+\sum_{j=1}^m\eta_j u(v_j)^2. \tag{37}$$

Minimum-energy interpolation between vertex values is affine on every edge, so the precision matrix on vertices has $Q_{00}=m+1$, $Q_{jj}=1+\eta_j$, $Q_{0j}=Q_{j0}=-1$, and other off-diagonal entries zero. Adding one observation at each leaf increases its diagonal by one. The posterior representer at $o$ therefore satisfies

$$h(v_j)=\frac{h(o)}{2+\eta_j},\qquad
h(o)=\left[1+\sum_j\left(1-\frac1{2+\eta_j}\right)\right]^{-1}\ge\frac1{m+1}. \tag{38}$$

Choose $\eta_j=0$ on positive noise and six on negative noise. If $s$ is the number of positive signs, then

$$\frac{\mu_m(o)}{\sigma_m(o)}
=R\sqrt{h(o)}\left(\frac{s}{2}-\frac{m-s}{8}\right). \tag{39}$$

The binomial symmetry event $s\ge m/2$ has probability at least $1/2$ and makes the bracket at least $3m/16$. This proves (36). $\square$

Thus no all-kernel confidence result can have a constant independent of growing graph complexity. This is a selection lower bound on a growing graph, not a fixed-kernel lower bound or a proof that the logarithmic factors in the upper bound are sharp as $E$ grows.

### 5.2. An extreme-small-ridge cost on one interval

**Theorem 4 (fine-scale selection can attain the energy cap).** For every $n\ge2$ and

$$0\lt \lambda^2\le\frac1{2^{n+1}\log(200n)}, \tag{40}$$

there is a predictable design on $[0,1]$, independent Rademacher noise $\pm R$, and a measurable choice from a predetermined finite family of admissible local-energy kernels such that, with $f=0$ and fixed query zero,

$$\Pr\left\{\frac{|\mu_n(0)|}{\sigma_n(0)}>
\frac{R\sqrt n}{3\lambda}\right\}\ge\frac12
\quad(R>0). \tag{41}$$

All candidates have conductivity at least one; every individual candidate has finite bounded piecewise constant coefficients. The family is not required to have an upper coefficient bound independent of $n,\lambda$.

**Proof.** Start with $(L_0,U_0)=(0,1)$ and choose $X_i=(L_{i-1}+U_{i-1})/2$. On positive noise replace $L_{i-1}$ by $X_i$; on negative noise replace $U_{i-1}$ by $X_i$. These choices are predictable. Put $c=(L_n+U_n)/2$ and $d=2^{-n-1}$. Every positive observation is at most $c-d$, and every negative observation is at least $c+d$.

Set

$$s=d^{-1}\log(200n),\qquad A_0=100(n+2)/\lambda^2,$$
$$a_c(t)=\begin{cases}A_0,&t\lt c,\\1,&t>c,\end{cases}
\qquad q_c(t)=s^2\mathbf1_{(c,1]}(t),$$
$$\mathcal E_c(u,u)=\int_0^1a_c(t)|u'(t)|^2\,dt+\int_0^1q_c(t)u(t)^2\,dt. \tag{42}$$

There are at most $2^n$ possible values of $c$, so the family is predetermined and selection is measurable. Each energy has positive killing mass and belongs to (3), with $D_\theta\le1$. Its natural endpoint conditions are Neumann.

Let $h$ be the posterior representer of evaluation at zero and let $h_0=h(0)$. The weak equation gives flux $a_ch'(0+)=-1$, $a_ch'(1-)=0$, and a nonnegative distributional flux derivative away from zero. Thus $-1\le a_ch'\le0$, and

$$h(t)\ge h_0-A_0^{-1}\quad(0\le t\le c). \tag{43}$$

On the right, compare with the solution without observation killing,

$$v(t)=h(c)\frac{\cosh(s(1-t))}{\cosh(s(1-c))}.$$

The positive-part test for $h-v$, which vanishes at $c$ and has natural Neumann boundary at one, shows $0\le h\le v$. Since $\cosh y\le e^y$ and $\cosh y\ge e^y/2$ for $y\ge0$,

$$h(t)\le2h_0e^{-s(t-c)},\qquad
\int_c^1s^2h(t)\,dt\le s h_0. \tag{44}$$

Write $N_+$ for the number of positive noises. Each negative observation has $h(X_i)\le h_0/(100n)$. Testing the weak equation with the constant one and using (40) gives

$$1=\int q_ch+\lambda^{-2}\sum_i h(X_i)
\le h_0\left[s+\lambda^{-2}(N_++1/100)\right],$$
$$h_0\ge\frac{\lambda^2}{N_++101/100}. \tag{45}$$

It follows that $A_0^{-1}/h_0\le1/100$, so each positive observation has $h(X_i)\ge99h_0/100$. On $N_+\ge n/2$, equations (43)-(45) imply

$$
\frac{\mu_n(0)}{\sigma_n(0)}
\ge\frac R\lambda
\frac{(99/100)N_+-1/100}{\sqrt{N_++101/100}}
\ge\frac{R\sqrt n}{3\lambda}.
\tag{46}
$$

The last inequality is strict for $n\ge2$: its numerator is at least $49N_+/50$ for $N_+\ge1$, its denominator is at most $\sqrt{(201/100)N_+}$, and $N_+\ge n/2$. Binomial symmetry gives the event probability at least $1/2$. $\square$

At fixed confidence, (29) has order $(R/\lambda)\sqrt n$, so (41) matches its extreme-scale order. The theorem does not assert this obstacle for a single fixed exponential kernel, for a family with a common fixed upper coefficient bound, or for every intermediate regularization regime.

## 6. Information gain and optimization on a fixed graph

The following section fixes $\theta$ and $\lambda$. Changing kernels is supported by the confidence event, but a fixed-kernel determinant identity cannot be silently used across kernel changes.

### 6.1. A direct empirical spectral bound

Write $\kappa^2=\sup_{x\in G}k_\theta(x,x)\lt \infty$. For a multiset of $T$ points, order the eigenvalues of its Gram matrix as $\eta_1\ge\cdots\ge\eta_T\ge0$.

**Lemma 4 (uniform empirical spectrum and information gain).** There is a finite constant $C_{\theta,G}$, independent of the design and $T$, such that

$$\eta_j(K_T)\le\frac{C_{\theta,G}T}{j^2},\qquad1\le j\le T. \tag{47}$$

Consequently, for the maximum information gain over multisets,

$$\Gamma_T(\theta,\lambda)
=\sup_{X_{1:T}}\frac12\log\det(I+\lambda^{-2}K_T)
\le\frac\pi{2\lambda}\sqrt{C_{\theta,G}T}. \tag{48}$$

**Proof.** Divide every physical edge into $m$ equal cells and project $H_\theta$ orthogonally onto the span of the grid evaluation representers. That span has dimension at most $d_m=V+E(m-1)$. A function orthogonal to the span vanishes at the grid. If $x$ lies between consecutive grid points with resistance distances $r_1,r_2$ to them, the two fundamental-theorem bounds give

$$|u(x)|^2\le\frac{r_1r_2}{r_1+r_2}\int_{\mathrm{cell}}|U'|^2
\le\frac{D_\theta\ell_*}{4m}\|u\|_{H_\theta}^2. \tag{49}$$

At grid points the value is zero. Hence the residual kernel has diagonal at most $D_\theta\ell_*/(4m)$. Its Gram matrix $B_m$ is positive semidefinite with trace at most $TD_\theta\ell_*/(4m)$, and $K_T=A_m+B_m$ with $\operatorname{rank}(A_m)\le d_m$.

For $j\ge j_0=\max\{4V,8E\}$, choose $m=\lfloor j/(4E)\rfloor$. Then $m\ge j/(8E)$ and $d_m\le j/2$. The rank form of the eigenvalue min-max principle gives

$$\eta_j(K_T)\le\eta_{j-d_m}(B_m)
\le\frac{\operatorname{tr}B_m}{j-d_m}
\le\frac{4ED_\theta\ell_* T}{j^2}.$$

For $j\lt j_0$, use $\eta_j(K_T)\le T\kappa^2$. Thus (47) holds with

$$C_{\theta,G}=\max\{j_0^2\kappa^2,4ED_\theta\ell_*\}.$$

For $b=\sqrt{C_{\theta,G}T}/\lambda$, monotonicity of $x\mapsto\log(1+b^2/x^2)$ implies

$$\sum_{j\ge1}\log(1+b^2/j^2)
\le\int_0^\infty\log(1+b^2/x^2)\,dx=\pi b.$$

The last identity follows by scaling and an integration by parts. This proves (48). $\square$

### 6.2. Upper confidence optimization

Let $\|f\|_{H_\theta}\le B$. Define $\beta_0=B$, and for $n\ge1$ use the explicit upper multiplier in (10) with $B$ replacing $B_\theta$. Consider any predictable policy choosing a maximizer of

$$x\longmapsto\mu_{t-1}(x)+\beta_{t-1}\sigma_{t-1}(x). \tag{50}$$

Continuity and compactness ensure existence; a measurable maximizing choice is part of the policy specification. Let $\mathcal R_T=\sum_{t=1}^T[f(x^*)-f(X_t)]$ for a maximizer $x^*$ of $f$.

**Theorem 5 (optimal fixed-graph polynomial regret exponent).** For every fixed $G,\theta,\lambda$ and $B,R>0$, policy (50) satisfies, simultaneously in $T$, with probability at least $1-\delta$,

$$\mathcal R_T
\le2\beta_T^*\sqrt{\frac{2\kappa^2T\Gamma_T(\theta,\lambda)}
{\log(1+\kappa^2/\lambda^2)}}
=O_{G,\theta,\lambda,B,R}\!\left(T^{3/4}\sqrt{\log(eT/\delta)}\right),
\tag{51}
$$

where $\beta_T^*=\max_{0\le t\lt T}\beta_t$. Conversely, for every causal randomized policy under independent Gaussian noise of variance $R^2$, its worst-case expected cumulative regret over the same fixed energy ball is at least $c_{G,\theta,B,R}T^{3/4}$ for all sufficiently large $T$. Thus the polynomial exponent is optimal; optimal logarithmic factors are not claimed.

**Upper-bound proof.** On Theorem 1's event, optimism and (50) give instantaneous regret at most $2\beta_{t-1}\sigma_{t-1}(X_t)$. The block determinant identity gives

$$\sum_{t=1}^T\log\left(1+\frac{\sigma_{t-1}(X_t)^2}{\lambda^2}\right)
=\log\det(I+\lambda^{-2}K_T)\le2\Gamma_T.$$

Since $0\le\sigma_{t-1}^2\le\kappa^2$, concavity of $\log(1+x)$ gives

$$\sum_{t=1}^T\sigma_{t-1}(X_t)^2
\le\frac{2\kappa^2\Gamma_T}{\log(1+\kappa^2/\lambda^2)}.$$

Cauchy-Schwarz proves (51); (11) and (48) give its order. $\square$

**Lower-bound proof.** Choose one resistance edge of length $R_e$. Partition it into $M$ equal open subintervals. For each $j$, let $\psi_j$ be the triangular tent of height one on its subinterval, zero elsewhere. It is continuous on the graph and has derivative energy $4M/R_e$. Put $C_0=4/R_e+\nu_\theta(G)$ and $b=B/\sqrt{C_0}$. Then

$$f_j=(b/\sqrt M)\psi_j,\qquad \|f_j\|_{H_\theta}\le B. \tag{52}$$

Write $\epsilon=b/\sqrt M$, and let $N_j$ count queries in the open support of the $j$th tent; these counts have sum at most $T$. Let $P_0$ denote the trajectory law at the zero signal, and $P_j$ that at $f_j$. Gaussian likelihood ratios and the sequential chain rule, including the same conditional policy randomization in both laws, give

$$\operatorname{KL}(P_0\Vert P_j)
=\frac1{2R^2}\mathbb E_0\sum_{t=1}^Tf_j(X_t)^2
\le\frac{\epsilon^2}{2R^2}\mathbb E_0N_j. \tag{53}$$

The total-variation bound for a variable in $[0,T]$, followed by Pinsker and Cauchy-Schwarz over $j$, implies

$$\frac1M\sum_{j=1}^M\frac{\mathbb E_jN_j}{T}
\le\frac1M+\frac\epsilon{2R}\sqrt{T/M}. \tag{54}$$

Outside the $j$th support, regret under $f_j$ is exactly $\epsilon$ per query, and inside it is nonnegative. Hence average expected regret is at least

$$\epsilon T\left(1-\frac1M-\frac\epsilon{2R}\sqrt{T/M}\right). \tag{55}$$

Choose $M=\max\{4,\lceil b\sqrt T/R\rceil\}$. The parenthesis is at least $1/4$. Once $b\sqrt T/R\ge4$, we have $M\le2b\sqrt T/R$, and some alternative has expected regret at least

$$\frac{\sqrt{bR}}{4\sqrt2}T^{3/4}. \tag{56}$$

This proof applies to every causal randomized policy, not just KRR-based ones. The bump and information-theoretic reduction are standard methods; their role here is to delimit the fixed graph energy class exactly. $\square$

## 7. Kernel selection with valid and invalid norm certificates

### 7.1. A simultaneous oracle under valid norm certificates

Let $\Theta_0=\{\theta_1,\theta_2,\ldots\}$ be a nonempty finite or countable predetermined family of admissible local-energy kernels on the same finite compact metric graph. For every $\theta\in\Theta_0$, specify a fixed ridge $\lambda_\theta\gt 0$ and a finite known certificate $b_\theta\ge0$. Suppose that the single unknown fixed signal satisfies

$$f\in\bigcap_{\theta\in\Theta_0}
\{u\in H_\theta:\|u\|_{H_\theta}\le b_\theta\}.$$

Each kernel uses all observations and its ordinary KRR mean and posterior standard deviation. Define

$$\beta_{0,\theta}=b_\theta,\qquad
\beta_{n,\theta}=b_\theta+
\frac R{\lambda_\theta}Q_{n,\theta,\lambda_\theta}(\delta)
\quad(n\ge1),$$
$$U_{n,\theta}(x)=\mu_{n,\theta,\lambda_\theta}(x)
+\beta_{n,\theta}\sigma_{n,\theta,\lambda_\theta}(x),
\qquad U_n(x)=\inf_{\theta\in\Theta_0}U_{n,\theta}(x).$$

Here $Q$ is exactly the common-event multiplier of Theorem 1. At round $t$, let a predictable policy choose an exact or approximate maximum of this lower envelope:

$$U_{t-1}(X_t)\ge\max_{x\in G}U_{t-1}(x)-\eta_t,
\qquad \eta_t\ge0.$$

The nonnegative tolerances can be deterministic or predictable. The algorithm does not replace any KRR mean or variance. Its acquisition function is an envelope of ordinary upper confidence bounds; it need not be the ordinary UCB acquisition function of one single selected kernel on the whole domain.

Write

$$\kappa_\theta^2=\max_{x\in G}k_\theta(x,x),\qquad
\gamma_T(\theta;X)=\frac12\log\det(I+\lambda_\theta^{-2}K_{T,\theta}),
\qquad \beta^*_{T,\theta}=\max_{0\le n\lt T}\beta_{n,\theta}.$$

**Theorem 6 (confidence-envelope intersection oracle).** An exact predictable maximizing policy exists for every finite or countable family above. On the single event of Theorem 1, simultaneously for every horizon $T\ge1$,

$$\mathcal R_T
\le\sum_{t=1}^T\eta_t+
2\inf_{\theta\in\Theta_0}
\sum_{t=1}^T\beta_{t-1,\theta}
\sigma_{t-1,\theta,\lambda_\theta}(X_t), \tag{57}$$

and consequently

$$\mathcal R_T\le\sum_{t=1}^T\eta_t+
\inf_{\theta\in\Theta_0}
2\beta^*_{T,\theta}
\sqrt{\frac{2\kappa_\theta^2T\gamma_T(\theta;X)}
{\log(1+\kappa_\theta^2/\lambda_\theta^2)}}. \tag{58}$$

Replacing the realized information gain by its maximum $\Gamma_T(\theta,\lambda_\theta)$ is valid. In particular, for every fixed comparator $\theta$, the second term has order $O_\theta(T^{3/4}\sqrt{\log(eT/\delta)})$. No factor involving the cardinality of $\Theta_0$ is introduced. The infimum in (57) or (58) can be evaluated after observing the entire trajectory.

**Proof of the bound.** On the common event, every candidate confidence interval covers the same $f$. Therefore $f(x)\le U_n(x)$ everywhere, and for every individual $\theta$,

$$U_n(x)-f(x)\le U_{n,\theta}(x)-f(x)
\le2\beta_{n,\theta}\sigma_{n,\theta,\lambda_\theta}(x).$$

If $x^*$ maximizes $f$, then

$$f(x^*)-f(X_t)
\le U_{t-1}(x^*)-f(X_t)
\le U_{t-1}(X_t)-f(X_t)+\eta_t
\le2\beta_{t-1,\theta}\sigma_{t-1,\theta,\lambda_\theta}(X_t)+\eta_t.$$

This holds for every fixed comparator $\theta$ on the same event. Summing and taking the infimum gives (57). For each fixed $\theta$, the actual adaptive trajectory obeys its own, unchanged determinant identity:

$$\sum_{t=1}^T\log\left(1+
\frac{\sigma_{t-1,\theta,\lambda_\theta}(X_t)^2}{\lambda_\theta^2}\right)
=2\gamma_T(\theta;X).$$

Since $\sigma^2\le\kappa_\theta^2$, concavity of the logarithm gives

$$\sum_{t=1}^T\sigma_{t-1,\theta,\lambda_\theta}(X_t)^2
\le\frac{2\kappa_\theta^2\gamma_T(\theta;X)}
{\log(1+\kappa_\theta^2/\lambda_\theta^2)}.$$

Cauchy-Schwarz now gives (58). The fixed-comparator order follows from the paper's empirical spectral bound and confidence multiplier. This argument never adds log determinants from different kernels into one purported telescoping identity.

**Existence and predictability.** For a fixed finite history, each $U_{n,\theta}$ is continuous in $x$. Ordinary local-energy KRR has nonnegative influence weights with sum at most one. Thus, independently of whether a norm certificate is valid, all its posterior means lie between $\min\{0,Y_1,\ldots,Y_n\}$ and $\max\{0,Y_1,\ldots,Y_n\}$. Because the added uncertainty terms are nonnegative, $U_n$ is bounded below uniformly in the candidate index. It is bounded above by the continuous function of any one candidate. Hence $U_n$ is a finite upper semicontinuous function on the compact graph, and it attains its maximum.

For completeness, measurability can be proved directly without assuming continuity of the infinite envelope. Enumerate the candidates, and put $U_n^{(m)}=\min_{j\le m}U_{n,\theta_j}$. For any fixed nonempty compact subset $C$ of the graph,

$$\max_C U_n=\lim_{m\to\infty}\max_C U_n^{(m)}. \tag{59}$$

Indeed, the right-hand maxima decrease. A convergent subsequence of their maximizing points, together with continuity of every finite-index candidate, shows that the limit is attained by the infinite envelope. The opposite inequality follows from $U_n\le U_n^{(m)}$. Each finite-envelope maximum is a measurable function of the history: its value equals the supremum over a fixed countable dense subset of $C$. Equation (59) therefore makes the infinite-envelope maximum measurable as well.

Order the finitely many closed edges of the graph. Choose the first edge on which the full maximum is attained. Repeatedly choose the first closed half of the current edge interval on which that same maximum remains attained. These decisions are measurable by (59); the nested intervals have a unique coordinate limit, and upper semicontinuity ensures that its graph point is a maximizer. The resulting selector is measurable with respect to the past observations and is therefore predictable. Vertices, loops, and duplicate endpoint representations cause no problem because the edge ordering fixes the choice. A finite family is handled by repeating its last entry. This also establishes existence for every nonnegative approximation tolerance. $\square$

For a finite candidate family, a minimizing kernel at the selected point can additionally be chosen by its first minimizing index. For a countable family, a first candidate within any positive tolerance of the infimum can similarly be chosen measurably. Neither observation implies that the chosen point globally maximizes that particular candidate's UCB. The correct algorithmic claim is the envelope policy above.

Theorem 6 is an intersection oracle: every norm certificate is required to be true. Its proof is a confidence-intersection argument plus a fixed-comparator potential bound. It does not estimate the certificates, establish union adaptation, or claim that these generic tools are new. Optimization of an infinite envelope is also an oracle operation; no finite computational complexity guarantee is asserted.

### 7.2. A finite-horizon failure with one valid candidate

**Theorem 7 (the naive union shortcut can have linear regret).** For every integer horizon $T\ge1$, there are two admissible local-energy kernels on $[0,1]$, positive declared norm bounds $b_g=3$ and $b_b=1$, and a fixed continuous signal for which exactly one bound is valid, such that the exact lower-envelope policy above, with $\eta_t=0$ at every round, has

$$\mathcal R_T=T$$

deterministically. Both candidates have a valid common resistance-Lipschitz bound $D=2$, ridge $\lambda=1$, and kernel diagonal at most two. The calibration uses the positive sub-Gaussian scale $R=1$ and $\delta=1/4$; the actual noises are identically zero. The good kernel and the signal are independent of $T$. The bad kernel is chosen in advance as a function of the horizon.

**Proof.** Set $a=1/2$ and $M=2048T$. The good kernel is

$$k_g(s,t)=e^{-|s-t|},$$

with its usual energy from Section 10. Choose

$$f(x)=\begin{cases}1,&0\le x\le a,\\2x,&a\le x\le1.\end{cases}$$

Its good-kernel norm is explicitly

$$\|f\|_{H_g}^2
=\frac12\int_0^1(f'^2+f^2)\,dx
+\frac12[f(0)^2+f(1)^2]
=1+\frac56+\frac52=\frac{13}3\lt 9.$$ 

Thus $b_g=3$ is valid. The maximum of $f$ is two at one, whereas every point of $[0,a)$ has value one.

For the bad candidate use the positive local energy

$$\mathcal E_b(u,u)=
\frac12\int_0^a|u'|^2\,dx+
\frac M2\int_a^1|u'|^2\,dx+M u(a)^2. \tag{60}$$

Its resistance map has slope two on the left and $2/M$ on the right, so $D_b=2$ is valid. The killing measure is the finite positive atom $M\delta_a$. Decomposing a function into its value at $a$ and its two anchored increments gives the kernel exactly:

$$k_b(x,y)=
\begin{cases}
M^{-1}+1-2\max(x,y),&x,y\le a,\\
2\min(x,y)/M,&x,y\ge a,\\
M^{-1},&\text{one point on either side of }a.
\end{cases} \tag{61}$$

The formulas agree when an argument is $a$. Equivalently, the anchored increments on each edge have Brownian resistance covariance, and the common value at $a$ has variance $M^{-1}$. In particular,

$$k_b(0,0)=1+M^{-1},\qquad
\sup_{x\in[a,1]}k_b(x,x)=2/M,\qquad
\sup_x k_b(x,x)\lt 2. \tag{62}$$

The bad norm certificate is false: (60) gives $\|f\|_{H_b}^2=2M\gt 1$.

At time zero the good upper bound is the constant three, and the bad upper bound is $\sqrt{k_b(x,x)}\lt \sqrt2$. The latter has its unique maximum at zero. Hence the first envelope decision is necessarily $X_1=0$, with response one. Its bad posterior mean at zero is

$$\mu_{1,b}(0)=\frac{1+M^{-1}}{2+M^{-1}}\gt \frac12. \tag{63}$$

Suppose inductively that all $n$ observations so far are in $[0,a)$, so every response is one. Nonnegative subprobability influence weights imply $0\le\mu_{n,b}(x)\le1$ for all $x$. The ordinary one-observation update after adding a point $z$ with response one is

$$\mu_{n+1,b}(x)=\mu_{n,b}(x)+
\frac{h_{n,b}(x,z)}{1+\sigma_{n,b}(z)^2}
[1-\mu_{n,b}(z)]. \tag{64}$$

The posterior Green function $h_{n,b}(x,z)$ is nonnegative, and the bracket is nonnegative by the preceding subprobability bound. Thus these updates increase the mean pointwise. In particular, (63) remains a strict lower bound on $\mu_{n,b}(0)$.

For the good candidate, the noiseless RKHS bias inequality gives $U_{n,g}(0)\ge f(0)=1$, even though the supplied calibration scale is $R=1$. Therefore

$$U_n(0)=\min\{U_{n,g}(0),U_{n,b}(0)\}\gt \frac12. \tag{65}$$

On the other hand, the bad KRR solution minimizes

$$\sum_{i=1}^n[u(X_i)-1]^2+\|u\|_{H_b}^2.$$

Comparison with $u=0$ gives $\|\mu_{n,b}\|_{H_b}\le\sqrt n$. For $x\in[a,1]$, (62) and the reproducing property consequently imply

$$\mu_{n,b}(x)\le\sqrt{2n/M},\qquad
\sigma_{n,b}(x)\le\sqrt{2/M}. \tag{66}$$

For $1\le n\lt T$, the energy-cap part of the prescribed multiplier gives

$$\beta_{n,b}=1+Q_{n,b,1}(1/4)
\le1+\sqrt{2n\log2+4\log12}
\le1+\sqrt{14T}\le5\sqrt T.$$ 

Here $\log2\lt 1$, $\log12\lt 3$, and $T\ge1$ suffice. Therefore every point of the right half satisfies

$$U_n(x)\le U_{n,b}(x)
\le\sqrt{2T/M}+5\sqrt T\sqrt{2/M}
=\frac6{32}=\frac3{16}\lt \frac12. \tag{67}$$

Equations (65)-(67) force every maximizing decision through horizon $T$ to remain in the left half, irrespective of tie-breaking. Every such query has regret one, proving the assertion. The same separation persists under approximation errors strictly less than $5/16$ after the first exact decision. $\square$

This example is entirely within the local-energy kernel family. The failure comes from intersecting a true confidence band with a falsely narrow band, not from lack of an all-kernel noise event. Theorem 1 would remain correct for the bad kernel if its actual norm, rather than the false certificate one, were used.

The horizon-dependent family proves that the naive envelope rule has no uniform union-oracle guarantee whose right side is only the good fixed candidate's sublinear bound and family-independent constants of the displayed bounded scales. It does not assert linear asymptotic regret for one fixed pair as $T\to\infty$, nor rule out balancing, elimination, explicit exploration, or other algorithms that cope with invalid candidates.


## 8. A computable signed certificate beyond local-energy kernels

### 8.1. A finite signed-layer functional

Let distinct sample locations be $t_1\lt \cdots\lt t_m$ in $[0,1]$, with positive integer multiplicities $r_1,\ldots,r_m$ summing to $n$. Suppose an observation at $t_j$ receives weight $w_j$; all repeated observations at a given location have this same weight. For $a\ge0$, let $\mathcal B_+(a)$ be the maximal consecutive runs of indices on which $w_j>a$, and let $\mathcal B_-(a)$ be those on which $w_j\lt -a$. Put $r(B)=\sum_{j\in B}r_j$ and define

$$
\mathcal L(w;r)=\int_0^\infty
\left(\sum_{B\in\mathcal B_+(a)}\sqrt{r(B)}+
\sum_{B\in\mathcal B_-(a)}\sqrt{r(B)}\right)\,da.
\tag{68}
$$

This is a finite, explicitly computable integral. If $0=a_0\lt a_1\lt \cdots\lt a_q$ are the distinct positive values of $|w_j|$, it equals

$$
\sum_{s=0}^{q-1}(a_{s+1}-a_s)
\left(\sum_{B\in\mathcal B_+(a_s)}\sqrt{r(B)}+
\sum_{B\in\mathcal B_-(a_s)}\sqrt{r(B)}\right).
\tag{69}
$$

For the zero vector the sum is empty and its value is zero. Splitting a location into consecutive copies with the same weight leaves $\mathcal L$ unchanged. Thus one may also sort the full $n$-vector of observation weights and take every multiplicity equal to one. No arithmetic issue concerning equal observed locations is left implicit.

Define the variation with zero values outside the ordered sample by

$$
V_0(w)=|w_1|+\sum_{j=1}^{m-1}|w_{j+1}-w_j|+|w_m|,
\qquad \|w\|_{1,r}=\sum_jr_j|w_j|.
\tag{70}
$$

Let $p(a)$ be the total number of positive and negative runs, and $N(a)=\sum_{j:|w_j|>a}r_j$. Discrete coarea gives

$$\int_0^\infty p(a)\,da=\tfrac12V_0(w),\qquad
\int_0^\infty N(a)\,da=\|w\|_{1,r}.$$

For example, the first equality follows by counting the entry and exit of each signed run after adjoining a zero at each end. At each adjacent pair $(b,c)$, integration of the number of crossed positive and negative thresholds is exactly $|b-c|$; every run has two boundaries. Applying Cauchy–Schwarz first to the runs and then to the level variable yields

$$
\mathcal L(w;r)\le
\sqrt{\tfrac12 V_0(w)\|w\|_{1,r}}.
\tag{71}
$$

Also $\mathcal L(w;r)\le\|w\|_{1,r}$, since $\sqrt{r(B)}\le r(B)$. These are upper bounds; the compressed expression in (71) need not have the same order as $\mathcal L$.

### 8.2. A simultaneous certificate for arbitrary Hölder kernel families

Let $(\mathcal F_i)$ be a filtration. Require $X_i\in[0,1]$ to be $\mathcal F_{i-1}$-measurable, $\varepsilon_i$ to be $\mathcal F_i$-measurable, and

$$Y_i=f(X_i)+\varepsilon_i,\qquad
\mathbb E[e^{a\varepsilon_i}\mid\mathcal F_{i-1}]
\le e^{a^2R^2/2}\quad(a\in\mathbb R).$$

The signal $f$ is fixed. Consider every real positive-semidefinite kernel $k$ with an RKHS $H_k$ whose canonical metric obeys, for some $0\lt \alpha\le1$ and finite $L\ge0$,

$$d_k(s,t)=\|k(s,\cdot)-k(t,\cdot)\|_{H_k}
\le L|s-t|^\alpha. \tag{72}$$

No common $\alpha$ or $L$ is required. For $\lambda>0$, define the ordinary KRR quantities

$$A=K+\lambda^2I,\quad z=A^{-1}k_X(x),\quad
\mu(x)=z^TY,\quad \sigma(x)^2=k(x,x)-k_X(x)^TA^{-1}k_X(x).$$

Only parameters for which $f\in H_k$ enter a coverage claim, and $B_k$ must be a valid upper bound on $\|f\|_{H_k}$. In particular, selecting a kernel does not certify its signal norm.

For $j\ge0$ set $M_j=2^j$, $J_j^{\mathrm{s}}=M_j(M_j+1)/2$, and, for $0\lt \delta\lt 1$,

$$
u^{\mathrm{s}}_{n,j}=\log\frac{6J_j^{\mathrm{s}} n^2(n+1)(j+1)(j+2)}\delta,
\quad v_n=\log\frac{6n(n+1)}\delta,
\quad H_n=2n\log2+4\log(3/\delta).
\tag{73}
$$

For $\sigma(x)>0$, form $\mathcal L(z)$ by sorting observation weights by their sample locations as in (68), including their multiplicities. Define

$$\mathcal A=\frac{\lambda\mathcal L(z)}{\sigma(x)},\qquad
\mathcal C=\frac{\lambda^2 V_0(z)\|z\|_1}{\sigma(x)^2}.
\tag{74}$$

Here $\|z\|_1$ sums over all $n$ observations; $V_0$ may use either the full ordered vector or the distinct locations. Repeated observations have equal $z_i$, because the identical corresponding rows of $Kz+\lambda^2z=k_X(x)$ give $\lambda^2(z_i-z_l)=0$.

**Theorem 8 (observable signed certificate).** An explicit measurable event of probability at least $1-\delta$ satisfies, simultaneously for every $n\ge1$, every kernel and metric constants in (72), every $\lambda>0$, and every query with $\sigma(x)>0$,

$$
\frac{|f(x)-\mu(x)|}{\sigma(x)}
\le B_k+\frac R\lambda
\min\left\{
\inf_{j\ge0}\left[
\sqrt{2u^{\mathrm{s}}_{n,j}}\,\mathcal A+
\frac{n\,3^{1-\alpha}L}{\lambda}\,2^{-j\alpha}\sqrt{2v_n}
\right],\ \sqrt{H_n}\right\}.
\tag{75}
$$

In particular, let

$$j_*=
\left\lceil\frac1\alpha\log_2
\max\{1,n\,3^{1-\alpha}L/\lambda\}\right\rceil.$$

Then the first term in the minimum is at most

$$\sqrt{2u^{\mathrm{s}}_{n,j_*}}\,\mathcal A+\sqrt{2v_n}
\le \sqrt{u^{\mathrm{s}}_{n,j_*}\mathcal C}+\sqrt{2v_n}.
\tag{76}$$

The bound includes measurable choices of kernel, ridge, query, and almost surely finite inspection time made after observing the responses. The event does not use a union over kernels. The infimum over the countable resolutions is available on that same event.

If $\sigma(x)=0$, then $f(x)=\mu(x)=0$, so the unnormalized error is exactly zero; no division by zero is made. At $R=0$ the noise vanishes almost surely and only the RKHS bias bound remains.

**Proof.**

**A kernel-free interval event.** Partition $[0,1]$ into $M_j$ consecutive half-open cells, assigning the right endpoint one to the last cell. The collection of all nonempty consecutive cell blocks has cardinality $J_j^{\mathrm{s}}$. Every block is a deterministic Borel subset, so its membership indicators are predictable. For one such block $I$, write

$$S_{I,n}=\sum_{i\le n}\mathbf1_{\{X_i\in I\}}\varepsilon_i,
\qquad N_{I,n}=\sum_{i\le n}\mathbf1_{\{X_i\in I\}}.$$

Adaptedness permits iteration of the conditional MGF. For a fixed real $a$,

$$\mathbb E\exp\{aS_{I,n}-a^2R^2N_{I,n}/2\}\le1.$$

For each possible positive count $b\le n$, use the two tilts $a=\pm\sqrt{2u^{\mathrm{s}}_{n,j}}/(R\sqrt b)$ and Markov's inequality. A union over blocks, counts, times, and resolutions has probability at most

$$\sum_{n\ge1,j\ge0}2J_j^{\mathrm{s}}n e^{-u^{\mathrm{s}}_{n,j}}
=\frac\delta3\sum_{n\ge1}\frac1{n(n+1)}
\sum_{j\ge0}\frac1{(j+1)(j+2)}=\frac\delta3.$$

Thus $|S_{I,n}|\le R\sqrt{2u^{\mathrm{s}}_{n,j}N_{I,n}}$ holds simultaneously. A zero count gives a zero sum. The scalar tails and another union bound give $|\varepsilon_i|\le R\sqrt{2v_i}$ simultaneously outside an additional event of probability $\delta/3$.

**The posterior interpolant.** Put

$$h(t)=k(x,t)-\sum_i z_i k(X_i,t).$$

Direct expansion of $Az=k_X(x)$ gives

$$h(X_i)=\lambda^2z_i,\qquad
\|h\|_{H_k}^2+\lambda^2\|z\|_2^2=\sigma(x)^2.
\tag{77}$$

Consequently the sample values $g_i=z_i/\sigma(x)=h(X_i)/(\lambda^2\sigma(x))$ satisfy

$$|g_i-g_l|\le (L/\lambda^2)|X_i-X_l|^\alpha.$$

On the distinct locations, join these sample values by linear segments and extend constantly to both endpoints of $[0,1]$. Denote this interpolant by $G$. Its variation with zero extension is exactly $V_0(z)/\sigma(x)$; no variation between unsampled locations from the original posterior function is introduced.

The interpolant has Hölder constant at most $3^{1-\alpha}L/\lambda^2$. Within one interpolation segment of length $d$, its increment over a length $a\le d$ is at most $(L/\lambda^2)d^{\alpha-1}a\le(L/\lambda^2)a^\alpha$. If two points lie in different segments, split their increment into the first partial segment, the increment between observed knots, and the last partial segment. The respective lengths add to at most the original distance. Concavity yields $a^\alpha+b^\alpha+c^\alpha\le3^{1-\alpha}(a+b+c)^\alpha$. Constant exterior pieces do not increase the estimate. For one distinct location the interpolant is constant.

**Signed lower envelopes.** On each grid cell $C$, let

$$a_C^+=\inf_{\overline C}G_+,
\qquad a_C^-=\inf_{\overline C}G_-,
\qquad b_C=a_C^+-a_C^-,$$

where $G_+=\max(G,0)$ and $G_-=\max(-G,0)$. For an observation in $C$, only its own sign can contribute a nonzero lower envelope. If the cell crosses zero, both envelopes are zero and the same modulus bounds the value at the observation. Therefore

$$|g_i-b_{C(X_i)}|
\le (3^{1-\alpha}L/\lambda^2)2^{-j\alpha}.
\tag{78}$$

Fix a positive level $a$. Each component of $\{G>a\}$ is an interval, possibly ending at a boundary, whose observed points form exactly one of the consecutive runs of $\{g_i>a\}$. An interval containing no observation can be omitted. This assertion uses piecewise linear interpolation: it creates no interior extremum between two observed knots; its constant exterior pieces likewise create no component without the adjacent observed knot. The cells whose closed versions lie strictly in this component form at most one consecutive block. Their observation count is at most the multiplicity of the corresponding sample run. The same statements hold for $\{-G>a\}$.

Apply the common block inequality separately to these positive and negative cell blocks and sum their absolute bounds. Integrating over $a$ gives

$$\left|\sum_i b_{C(X_i)}\varepsilon_i\right|
\le R\sqrt{2u^{\mathrm{s}}_{n,j}}\,\mathcal L(g)
=R\sqrt{2u^{\mathrm{s}}_{n,j}}\,\frac{\mathcal L(z)}{\sigma(x)}.
\tag{79}$$

The layers at the finitely many knot magnitudes have zero Lebesgue measure and cause no endpoint ambiguity. Equation (78), the scalar noise event, and $v_i\le v_n$ bound the residual by

$$\frac{n\,3^{1-\alpha}L}{\lambda^2}2^{-j\alpha}R\sqrt{2v_n}.$$

This proves the first term in (75) simultaneously for every possible interpolant; $G$ is not assumed predictable, nor are the final locations conditioned on as independent of the noise.

**Energy cap and signal.** Conditional Gaussian integration gives

$$\mathbb E[e^{\varepsilon_i^2/(4R^2)}\mid\mathcal F_{i-1}]\le\sqrt2.$$

The resulting nonnegative exponential supermartingale and the maximal inequality yield $\sum_{i\le n}\varepsilon_i^2\le R^2H_n$ for every $n$, outside probability $\delta/3$. Equation (77) gives $\|z\|_2/\sigma(x)\le1/\lambda$, hence the second term in (75). Finally,

$$f(x)-\mu(x)=\langle h,f\rangle_{H_k}-z^T\varepsilon,$$

and $\|h\|/\sigma\le1$ gives the bias $B_k$. Taking the intersection of the three countably defined events proves the theorem. When $\sigma=0$, (77) gives $h=0$ and $z=0$, hence $k(x,\cdot)=0$ and $f(x)=0$. The zero-noise case follows from the conditional MGF assumption. $\square$

### 8.3. Interpretation of the certificate

At fixed $\alpha,L,\lambda$, $j_*=O(\log n)$ and $u^{\mathrm{s}}_{n,j_*}=O(\log(n/\delta))$. Thus a deterministic bound on $\mathcal A$ would imply the desired logarithmic normalized width. Theorem 8 instead gives an observable certificate for any realized design without assuming such a bound. Always $\mathcal A\le\sqrt n$ by (77), while the energy cap already has this worst general order. Nonnegative second-order Green weights admit stronger structural bounds, as in Sections 2 and 3. The theorem itself neither proves nor disproves a uniform bound on $\mathcal A$ for higher-order Matérn kernels.

This section uses its own closed-interval cell partition and its own probability-$1-\delta$ event. To assert the bounds of both Theorem 1 and Theorem 8 on one event with failure probability at most $\delta$, apply each with failure probability $\delta/2$ and intersect their events.


## 9. What the higher-order certificate does not establish

### 9.1. Failures of positivity, query maximality, and truncation

**Proposition 1 (three failed higher-order shortcuts).** Use the ordinary Matérn-3/2 kernel

$$k(s,t)=\phi(|s-t|),\qquad \phi(d)=(1+d)e^{-d},\quad 0\le s,t\le1.$$

For completeness, its Fourier transform on the real line is $4/(1+\omega^2)^2>0$, obtained by differentiating the elementary transform of $e^{-a|t|}$ with respect to $a$ at one. This verifies positive definiteness directly and identifies its real-line RKHS energy, up to the Fourier normalization, with $\tfrac14\int(u''^2+2u'^2+u^2)$. Restriction to the interval gives the usual $H^2$ space with the induced endpoint energy.

It satisfies (72) with $\alpha=L=1$, because

$$d_k(s,t)^2=2[1-(1+d)e^{-d}]
=2\int_0^d te^{-t}\,dt\le d^2.$$

**Negative weights.** For query zero, observation locations $a,2a$, and ridge $\lambda$, the second coefficient of $(K+\lambda^2I)^{-1}k_X(0)$ has numerator

$$e^{-2a}\{\lambda^2(1+2a)-a^2\}.$$

The determinant is strictly positive. With $a=1/2$ and $\lambda^2=1/16$, the numerator is $-1/(8e)$. Equivalently, after the single observation at $1/2$, the posterior section at query zero has value $h_0(1)=-2/(17e)$. Positive weights and a nonnegative posterior section therefore fail in the requested kernel family.

**The query is not a maximum.** After one observation at zero, for an interior query $x\in(0,1)$,

$$h_x(t)=\phi(|t-x|)-\frac{\phi(x)\phi(t)}{1+\lambda^2},\qquad
\left.\partial_t h_x(t)\right|_{t=x}
=\frac{x(1+x)e^{-2x}}{1+\lambda^2}>0.$$

So $h_x(t)>h_x(x)$ immediately to the right of the query, for every positive ridge. The maximum argument cannot be recovered merely by choosing a larger fixed ridge.

**The truncation test is unavailable.** The function $u(t)=t-1/2$ belongs to $H^2([0,1])$, but its positive part has a delta measure as second distributional derivative and does not belong to $H^2$. Thus the positive-part tests used for second-order energies cannot be substituted unchanged in a fourth-order energy proof.

These statements invalidate particular proof steps. None is a lower bound showing that the optimal adaptive confidence width for Matérn-3/2 is polynomial.

### 9.2. Failure of row stability and of the compressed variation certificate

**Proposition 2 (a fixed-kernel clustered-design obstruction).** Fix this same kernel, ridge $\lambda=1$, query one, and an integer $m\ge2$. Observe zero $m$ times and $d_m=m^{-1/2}$ $m$ times. Write $\tau=1/m$, $a_m=\phi(d_m)$, $b=\phi(1)=2/e$, and $c_m=\phi(1-d_m)$. The coefficients on the two sample averages are

$$w_m=\left[\begin{pmatrix}1&a_m\\a_m&1\end{pmatrix}+\tau I\right]^{-1}
\binom b{c_m}.$$

Consequently

$$w_{m,0}+w_{m,1}=\frac{b+c_m}{1+\tau+a_m},\qquad
w_{m,1}-w_{m,0}=\frac{c_m-b}{1+\tau-a_m}. \tag{80}$$

Each of the $m$ individual observations at a site receives its corresponding aggregate coefficient divided by $m$. Let $v_m$ be the posterior variance at one before adding a direct observation there. Exact diagonalization gives

$$v_m=1-\frac{(b+c_m)^2}{2(1+\tau+a_m)}
-\frac{(c_m-b)^2}{2(1+\tau-a_m)}. \tag{81}$$

Put $d=m^{-1/2}$. Taylor expansion with its usual analytic remainder gives

$$a_m=1-\tfrac12d^2+\tfrac13d^3+O(d^4),\qquad
c_m-b=e^{-1}d+O(d^3).$$

Substitution into (80)–(81) proves

$$\frac{w_{m,1}-w_{m,0}}{\sqrt m}\longrightarrow\frac2{3e},\qquad
w_{m,0}+w_{m,1}\longrightarrow\frac2e,\qquad
v_m\longrightarrow v:=1-\frac{13}{3e^2}>0. \tag{82}$$

Positivity of $v$ follows, for example, from $e>5/2$, so $3e^2>75/4>13$. The first two limits imply $w_{m,0}\lt 0\lt w_{m,1}$ for all sufficiently large $m$. Therefore the ordinary KRR row obeys

$$\frac{\|z^{\mathrm{old}}\|_1}{\sqrt m}\longrightarrow\frac2{3e}. \tag{83}$$

This is a fixed kernel on a fixed compact interval at a fixed ridge. A universal row-$\ell^1$ stability claim over arbitrary designs is false.

Now add **one** observation at the query point one. The standard rank-one update, which follows directly from block matrix inversion, gives

$$z_{m,0}=\frac{w_{m,0}}{m(1+v_m)},\qquad
z_{m,1}=\frac{w_{m,1}}{m(1+v_m)},\qquad
q_m=\frac{v_m}{1+v_m},\qquad \sigma_m^2=q_m. \tag{84}$$

The first two weights have multiplicity $m$, and $q_m$ has multiplicity one. For large $m$, their order is $z_{m,0}\lt 0\lt z_{m,1}\lt q_m$. Hence

$$V_0(z)=2q_m-2z_{m,0},\qquad
\|z\|_1=\frac{w_{m,1}-w_{m,0}}{1+v_m}+q_m.$$

The compressed certificate in (74) diverges:

$$\frac{\mathcal C_m}{\sqrt m}\longrightarrow
\frac4{3e(1+v)}>0. \tag{85}$$

Thus no fixed constant bounds this $\mathcal C$ for all Matérn-3/2 designs, even with $\lambda=1$. The bound obtained by inserting (71) into Theorem 8 can have an artificial $n^{1/4}$ factor.

The uncompressed signed-layer functional avoids that particular loss. Directly from its two nonzero level ranges,

$$\mathcal L(z)=\sqrt m\,|z_{m,0}|+
(\sqrt{m+1}-1)z_{m,1}+q_m,$$

so

$$\mathcal A_m\longrightarrow
\frac{v+2/(3e)}{\sqrt{v(1+v)}}\lt \infty. \tag{86}$$

For independent unit Gaussian noise under this deterministic design, the actual normalized prediction variance also stays bounded, converging to

$$\frac{2/(9e^2)+v^2}{v(1+v)}.$$

There is consequently no contradiction with a possible polylogarithmic confidence theorem. Equations (83) and (85) precisely rule out two proposed sufficient-condition shortcuts, while (86) identifies the sharper quantity that remains to be controlled.

The multiresolution norm and its interval-atomic dual are established tools [GLM18, Section 4.1, equation (15)], developed there for a regular deterministic grid and independent sub-Gaussian errors. Theorem 8 applies a signed-layer decomposition to ordinary KRR under predictable locations, using fixed physical grids and lower-envelope approximation. It does not introduce a new coarea identity or atomic-duality principle. Part IV proves a square-root logarithmic bound on $\lambda\mathcal L(z)/\sigma$ for all Matérn-3/2 designs. Even a counterexample to that sufficient functional bound would not alone establish a statistical lower bound.

## 10. Examples, limits, and reproducibility

On $[0,1]$, choosing $r(t)=2t$ and $\nu=(1/2)\,dt+(1/2)\delta_0+(1/2)\delta_1$ makes (3) the energy

$$\tfrac12\int_0^1(u'v'+uv)\,dt+\tfrac12[u(0)v(0)+u(1)v(1)],$$

whose reproducing kernel is $e^{-|s-t|}$. Thus Theorem 2 recovers the fixed exponential-kernel width order. On general finite graphs, positive potentials and Robin masses give nonstationary Green kernels. Potentials and resistance maps may be selected using the same responses to which (10) is applied, with the norm and scale conditions stated there.

The uniform logarithmic-rate family in Theorem 1 does not include all positive definite kernels. Positive local energy and its maximum principle are essential to that design-uniform rate. Theorem 8 supplies a signed certificate for a broader class, without a universal bound on its observed layer functional. The paper does not solve the full fixed-kernel question for every Matérn smoothness, squared-exponential kernels, multidimensional elliptic domains, or nonlocal coupling energies. We neither estimate $B_\theta$ or $R$ for free nor claim uniformly sharp constants over degenerating geometries. The all-time boundary is valid but not asserted to have optimal sequential constants. Theorems 3-4 do not give the complete joint minimax phase diagram in growing graph size and ridge scale.

The optimization statement (51) fixes the kernel and ridge. Confidence validity for arbitrarily changing kernels is not itself a regret guarantee for an arbitrary changing-kernel algorithm. Theorem 6 provides a specific envelope policy when all candidate norm certificates are valid; Theorem 7 shows that existence of only one valid candidate does not justify that policy. Theorem 2's lower bound fixes the KRR center and normalization; only the optimization lower bound in Theorem 5 quantifies over all policies.

Finite computational checks can verify exact posterior matrices for atomic killing and piecewise constant conductivities, repeated observations, and the star formulas. On such finite node sets, eliminating unsampled edge interiors by affine resistance interpolation is exact, not a finite-element approximation. These checks are diagnostics accompanying the analytic arguments; they do not prove the universal assertions for arbitrary measures, predictable sampling, or infinite parameter families.

## References

- **[V21]** S. Vakili, J. Scarlett, and T. Javidi. *Open Problem: Tight Online Confidence Intervals for RKHS Elements*. COLT 2021, PMLR 134. [Official conference paper](https://www.learningtheory.org/colt2021/virtual/static/images/vakili21a.pdf).
- **[L23]** T. Lattimore. *A Lower Bound for Linear and Kernel Regression with Adaptive Covariates*. COLT 2023, PMLR 195:2095-2113. [Official proceedings](https://proceedings.mlr.press/v195/lattimore23b.html).
- **[HS26]** H. Hu and D. Simchi-Levi. *Tight Sequential Confidence Intervals for Online Kernel Regression*. arXiv:2611.19772. [Official record](https://arxiv.org/abs/2611.19772). Current comparison is limited to the accessible official indexed abstract; full text was not available in this source check.
- **[DMP18]** A. Durand, O.-A. Maillard, and J. Pineau. *Streaming Kernel Regression with Provably Adaptive Mean, Variance, and Regularization*. JMLR 19(17):1-34, 2018. [Official paper](https://jmlr.org/papers/v19/17-404.html).
- **[FR25]** H. Flynn and D. Reeb. *Tighter Confidence Bounds for Sequential Kernel Regression*. AISTATS 2025, PMLR 258:3844-3852. [Official proceedings](https://proceedings.mlr.press/v258/flynn25a.html).
- **[WRW23]** J. Whitehouse, A. Ramdas, and S. Z. Wu. *On the Sublinear Regret of GP-UCB*. NeurIPS 36:35266-35276, 2023, Main Conference Track. DOI: [10.52202/075280-1532](https://doi.org/10.52202/075280-1532).
- **[DZ18]** L. Ding and X. Zhang. *Scalable Stochastic Kriging with Markovian Covariances*. [Author preprint](https://arxiv.org/abs/1803.02575). The accessible abstract and author publication record supply Markov-covariance and sparse-precision background; the full proof was not inspected.
- **[BSW26]** D. Bolin, A. B. Simas, and J. Wallin. *Statistical Inference for Gaussian Whittle-Matérn Fields on Metric Graphs*. JRSS B 88(5):1805-1823, 2026. DOI: [10.1093/jrsssb/qkag074](https://doi.org/10.1093/jrsssb/qkag074). Comparison uses the publisher metadata, abstract, and introduction, not an exclusion based on every technical result.
- **[LSY26]** W. Li, D. Sanz-Alonso, and R. Yang. *Bayesian Optimization on Networks*. Journal of Computational Physics 558 (2026), 114819. DOI: [10.1016/j.jcp.2026.114819](https://doi.org/10.1016/j.jcp.2026.114819). Technical comparison uses [arXiv:2510.27643v2](https://arxiv.org/html/2510.27643v2), 27 March 2026.
- **[BSK19]** F. Berkenkamp, A. P. Schoellig, and A. Krause. *No-Regret Bayesian Optimization with Unknown Hyperparameters*. JMLR 20(50):1-24, 2019. [Official paper](https://jmlr.org/papers/v20/18-213.html).
- **[CLH22]** A. Capone, A. Lederer, and S. Hirche. *Gaussian Process Uniform Error Bounds with Unknown Hyperparameters for Safety-Critical Applications*. ICML 2022, PMLR 162:2609-2624. [Official paper](https://proceedings.mlr.press/v162/capone22a.html).
- **[ZAO24]** J. Ziomek, M. Adachi, and M. A. Osborne. *Beyond Lengthscales: No-regret Bayesian Optimisation with Unknown Hyperparameters of Any Type*. [arXiv:2402.01632v1](https://arxiv.org/html/2402.01632v1), 2024. Comparison uses the accessible setup and finite-candidate formulation; a later formal acceptance is not asserted.
- **[TII26]** S. Takeno, S. Iwazaki, and I. Takeuchi. *Near-Optimal Regret Bounds for UCB-Style Gaussian Process Bandits via Data Thinning*. [arXiv:2610.28136](https://arxiv.org/abs/2610.28136), 2026. Official indexed abstract only; full text unavailable in the current check.
- **[MS26]** C. Ma and J. Scarlett. *A General $\widetilde\Omega(\sqrt{T\gamma_T})$ Lower Bound for Kernel Bandits*. [arXiv:2610.11082](https://arxiv.org/abs/2610.11082), 2026. Official indexed abstract only; full text unavailable in the current check.

- **[ZAO24N]** J. Ziomek, M. Adachi, and M. A. Osborne. *Bayesian Optimisation with Unknown Hyperparameters: Regret Bounds Logarithmically Closer to Optimal*. NeurIPS 37, 2024, Main Conference Track. DOI: [10.52202/079017-2741](https://doi.org/10.52202/079017-2741). Comparison uses the final proceedings PDF, Theorem 4.1, Appendix B, and Appendix F (Theorem F.1); the arXiv v1 has different appendix numbering.
- **[GLM18]** M. Grasmair, H. Li, and A. Munk. *Variational Multiscale Nonparametric Regression: Smooth Functions*. Annales de l’Institut Henri Poincaré Probabilités et Statistiques 54(2):1058–1097, 2018. DOI: [10.1214/17-AIHP832](https://doi.org/10.1214/17-AIHP832). The author-posted [full text](https://arxiv.org/pdf/1512.01068), Section 4.1, equation (15), was inspected; the publisher endpoint was unavailable.


# Part III. A sharp multiscale obstruction for the signed-layer certificate

# A geometric-cluster theorem for the uncompressed Matérn signed-layer certificate

This part disproves a uniform constant bound for the uncompressed
signed-layer functional, even with a fixed Matérn-3/2 kernel, a fixed
positive ridge, and a query at an observed location. The exact functional
is used with all observation multiplicities. The conclusion concerns a
sufficient certificate; the actual Gaussian noise variance in these
designs is computed separately. Part IV supplies the matching upper order.

## 1. Statement

Use

\[
k(s,t)=(1+|s-t|)e^{-|s-t|},\qquad s,t\in[0,1].
\]

Fix any ridge \(\lambda>0\). For an integer \(J\) and \(h=h_J>0\), put

\[
t_j=h2^{-j},\quad m_j=4^j,\qquad j=0,\ldots,J-1.
\tag{H1}
\]

There are \(m_j\) observations at \(t_j\), and the query is \(x=h\). Thus the
query itself is observed once, the total sample count is

\[
N_J=(4^J-1)/3,
\tag{H2}
\]

and the kernel and ridge are not selected after seeing the noise. Let \(z\)
be the ordinary KRR coefficients on the individual observations, let
\(\sigma_J^2\) be its ordinary posterior variance, and let \(\mathcal L(z)\)
be exactly the signed-layer functional (68) in Part II.
Repeated points retain their full multiplicities. Write

\[
\mathcal A_J=\frac{\lambda\mathcal L(z)}{\sigma_J}.
\]

**Theorem H1.** Suppose \(h\to0\), \(Jh^3\to0\), and
\(\rho_J=Jh^2/\lambda^2\to\rho\in(0,\infty]\). Then

\[
\sigma_J^2\sim\frac{\lambda^2 h^2}{\lambda^2+Jh^2},\qquad
\mathcal L(z)\longrightarrow
\frac1{\sqrt3}\frac{\rho}{1+\rho},
\tag{H3}
\]

with the convention \(\rho/(1+\rho)=1\) at infinity, and

\[
\frac{\mathcal A_J}{\sqrt J}\longrightarrow
\frac1{\sqrt3}\sqrt{\frac{\rho}{1+\rho}}.
\tag{H4}
\]

In particular:

* \(h=\lambda J^{-1/2}\) gives
  \(J\sigma_J^2/\lambda^2\to1/2\),
  \(\mathcal L(z)\to1/(2\sqrt3)\), and
  \(\mathcal A_J/\sqrt J\to1/\sqrt6\).
* For any fixed \(1/3< a<1/2\), choosing \(h=\lambda J^{-a}\) gives
  \(J\sigma_J^2/\lambda^2\to1\),
  \(\mathcal L(z)\to1/\sqrt3\), and
  \(\mathcal A_J/\sqrt J\to1/\sqrt3\).

For all sufficiently large \(J\), \(h\le1\), so all points belong to the
original fixed interval. Since \(\log N_J\sim J\log4\), these are explicit
\(\Theta(\sqrt{\log N_J})\) growth laws. Hence for **every fixed**
\(\lambda>0\) there is no finite design-uniform constant \(C_\lambda\)
bounding the uncompressed \(\lambda\mathcal L(z)/\sigma\).

## 2. Positive conditional-kernel decomposition

Define

\[
a(t)=(1+t)e^{-t},\qquad b(t)=te^{-t}.
\]

There is the exact identity

\[
k(s,t)=a(s)a(t)+b(s)b(t)+r(s,t),
\tag{H5}
\]

where

\[
r(s,t)=4\int_0^{\min(s,t)}(s-u)(t-u)e^{-(s+t-2u)}\,du.
\tag{H6}
\]

In particular, \(r\) is positive semidefinite: its feature at \(u\ge0\) is
\(2(t-u)e^{-(t-u)}\mathbf1_{u\le t}\). Identity (H5) follows by elementary
integration in (H6), or by expanding its right hand side for \(s\le t\).
Also

\[
0\le r(t,t)\le\frac43t^3.
\tag{H7}
\]

No unproved Gaussian conditional-distribution result is needed here. The
two finite features have the natural interpretation of the value and
derivative at the left endpoint, but (H5)--(H7) are algebraic kernel facts.

Reduce repeated observations to the \(J\) distinct locations. An individual
observation in group \(j\) has coefficient \(w_j\), and set
\(Z_j=\sqrt{m_j}w_j\). Define

\[
U_j=\sqrt{m_j}a(t_j),\quad V_j=\sqrt{m_j}b(t_j),\quad
R_{ij}=\sqrt{m_i m_j}\,r(t_i,t_j),\quad
q_j=\sqrt{m_j}r(t_j,h).
\]

The reduced normal equations are exactly

\[
(\lambda^2I+UU^T+VV^T+R)Z=a(h)U+b(h)V+q.
\tag{H8}
\]

Using (H7), geometric multiplicities are crucial:

\[
\operatorname{tr}R
\le\frac43h^3\sum_{j=0}^{J-1}2^{-j}\le\frac83h^3,
\quad r(h,h)\le\frac43h^3,
\quad \|q\|_2\le\sqrt{r(h,h)\operatorname{tr}R}=O(h^3).
\tag{H9}
\]

The last bound follows termwise from positive semidefiniteness. All implicit
constants below may depend on the fixed \(\lambda\), not on \(J\).

## 3. The signed-layer functional is stable for these multiplicities

For a subset \(S\subseteq\{0,\ldots,J-1\}\), let

\[
F(S)=\sum_{B\text{ a consecutive component of }S}
\sqrt{\sum_{j\in B}4^j}.
\]

The order in (H1) is the reverse of increasing spatial position. Reversing
the entire order does not alter its consecutive components or \(\mathcal L\).

**Lemma H2.** For any two real group-weight vectors \(u,v\),

\[
|\mathcal L(u;m)-\mathcal L(v;m)|
\le\sum_{j=0}^{J-1}2^j|u_j-v_j|.
\tag{H10}
\]

**Proof.** Changing one membership bit at index \(j\) changes \(F\) by at
most \(2^j\). The only case requiring attention is the joining or splitting
of two adjacent components. Let their masses be \(A\) on the lower-index
side and \(B\) on the higher-index side, and let \(m=4^j\). Then

\[
A\le\sum_{i< j}4^i=(m-1)/3< m,
\]

and the change on inserting \(j\) is

\[
\Delta=\sqrt{A+m+B}-\sqrt A-\sqrt B.
\]

Subadditivity of square roots gives \(\Delta\le\sqrt m\), while
\(\sqrt{A+m+B}\ge\sqrt B\) gives
\(\Delta\ge-\sqrt A\ge-\sqrt m\). If there is only one adjacent
component, the change lies between zero and \(\sqrt m\); an isolated point
has change exactly \(\sqrt m\).

The signed-layer functional is

\[
\int_0^\infty [F(\{j:u_j>s\})+F(\{j:u_j<-s\})]ds.
\]

Changing the scalar \(u_j\) to \(v_j\) changes the two membership indicators
on level sets of total Lebesgue length
\(|(u_j)_+-(v_j)_+|+|(u_j)_--(v_j)_-|=|u_j-v_j|\).
The one-coordinate bound follows by integration. Telescoping through all
coordinates proves (H10). \(\square\)

This stability statement is specific to the geometrically increasing
multiplicities. An unrestricted signed-layer functional need not have this
same weighted-l1 Lipschitz property. For example, two very heavy blocks
separated by a light block can merge or split at a large layer cost.

## 4. Removing the residual kernel preserves the asymptotics

Let \(Z^0\), \(w^0\), and \(\sigma_0^2\) denote the same KRR quantities
for the rank-two kernel \(k_0(s,t)=a(s)a(t)+b(s)b(t)\), at the same locations,
multiplicities, and ridge. Since both resolvents have norm at most
\(\lambda^{-2}\), subtracting their normal equations gives

\[
\|Z-Z^0\|_2
\le\lambda^{-2}\bigl(\|q\|_2+\|R\|_{\rm op}\|Z^0\|_2\bigr)
=O(h^3).
\tag{H11}
\]

Here \(\lambda\|Z^0\|_2\le\sigma_0\le1\), by the ordinary posterior
energy identity, so the bound is uniform in \(J\). By Lemma H2 and
Cauchy--Schwarz,

\[
|\mathcal L(w;m)-\mathcal L(w^0;m)|
\le\|Z-Z^0\|_1\le\sqrt J\|Z-Z^0\|_2=O(\sqrt J h^3)=o(1).
\tag{H12}
\]

The posterior variance is a minimum of squared feature residual plus
\(\lambda^2\) times squared coefficient norm. Splitting the kernel features
according to (H5) therefore gives the deterministic sandwich

\[
\sigma_0^2\le\sigma_J^2
\le\sigma_0^2+
\bigl(\sqrt{r(h,h)}+\sqrt{\operatorname{tr}R}\|Z^0\|_2\bigr)^2
=\sigma_0^2+O(h^3).
\tag{H13}
\]

In particular, the full positive-definite Matérn kernel, not just a formal
linear approximation, will have the claimed limits.

## 5. Exact rank-two reduction and layer limit

Write

\[
A=U^TU,\quad B=U^TV,\quad C=V^TV,\quad
S=\lambda^2+C-\frac{B^2}{\lambda^2+A}.
\]

For suitable coefficients \(c_a,c_b\), the individual weights are

\[
w_j^0=c_a a(t_j)+c_b b(t_j),
\]

where the two-dimensional normal equations give exactly

\[
c_b=\frac{b(h)-B a(h)/(\lambda^2+A)}{S},\qquad
c_a=\frac{a(h)-Bc_b}{\lambda^2+A},
\tag{H14}
\]

and

\[
\sigma_0^2=
\frac{\lambda^2a(h)^2}{\lambda^2+A}
+\frac{\lambda^2[b(h)-B a(h)/(\lambda^2+A)]^2}{S}.
\tag{H15}
\]

Taylor bounds on the fixed interval \([0,h]\), with geometric summation,
give

\[
\begin{aligned}
A&=N_J+O(Jh^2),\\
B&=h(2^J-1)+O(Jh^2),\\
C&=Jh^2+O(h^3),\\
\frac{B^2}{\lambda^2+A}&=3h^2(1+o(1)).
\end{aligned}
\tag{H16}
\]

For example, \(a(t)^2=1+O(t^2)\),
\(a(t)b(t)=t+O(t^2)\), and \(b(t)^2=t^2+O(t^3)\).
The needed sums are \(\sum m_j=N_J\), \(\sum m_jt_j=h(2^J-1)\),
\(\sum m_jt_j^2=Jh^2\), and \(\sum m_jt_j^3\le2h^3\).
Since \(N_J\) grows exponentially and \(h\to0\), (H14)--(H16) imply

\[
c_b\sim\frac{h}{\lambda^2+Jh^2},\qquad
\sigma_0^2\sim\frac{\lambda^2h^2}{\lambda^2+Jh^2}.
\tag{H17}
\]

Moreover, replacing \(w_j^0\) by \(c_bh2^{-j}\) costs \(o(1)\) in
\(\mathcal L\). Indeed Lemma H2 bounds this cost by

\[
|c_a|\sum_j2^j|a(t_j)|
+|c_b|\sum_j2^j|b(t_j)-t_j|
\le O(2^{-J}+|c_b|h)+O(|c_b|h^2)=o(1).
\tag{H18}
\]

Here (H14) gives the first bound, and \(b(t)-t=O(t^2)\) gives the second.
For large \(J\), \(c_b>0\). The exact layer value of the reference sequence
\(2^{-j}\) is

\[
D_J=\frac1{\sqrt3}\left[
\sum_{j=1}^{J-1}\sqrt{1-4^{-j}}+2\sqrt{1-4^{-J}}
\right],\qquad \frac{D_J}{J}\longrightarrow\frac1{\sqrt3}.
\tag{H19}
\]

This follows directly from integrating its consecutive positive superlevel
sets, each having mass \((4^{j+1}-1)/3\). Consequently

\[
\mathcal L(w^0;m)=c_bhD_J+o(1)
\longrightarrow\frac1{\sqrt3}\frac{\rho}{1+\rho}.
\tag{H20}
\]

By (H17), the relative variance error from (H13) is at most a constant times

\[
\frac{h^3}{\lambda^2h^2/(\lambda^2+Jh^2)}
=h+Jh^3/\lambda^2\longrightarrow0.
\]

Combining (H12), (H13), (H17), and (H20) proves (H3)--(H4).
\(\square\)

## 6. The actual Gaussian noise does not have this divergence

For every design, the posterior identity gives
\(\lambda^2\|z\|_2^2\le\sigma_J^2\). For this particular deterministic
design family the more precise limit is

\[
\frac{\lambda^2\|z\|_2^2}{\sigma_J^2}
\longrightarrow\frac{\rho}{1+\rho}.
\tag{H21}
\]

To verify it, the rank-two formula yields

\[
\|Z^0\|_2^2
=c_a^2 A+2c_ac_b B+c_b^2 C
\sim \frac{Jh^4}{(\lambda^2+Jh^2)^2}.
\]

The projection of \(V\) onto \(U\) changes its squared norm by
\(B^2/A=O(h^2)=o(Jh^2)\); intercept terms not involving \(c_b\) vanish
exponentially. Equation (H11), divided by the scale in (H17), then transfers
the limit to the full kernel. In particular, for independent unit Gaussian
noise the normalized prediction noise is Gaussian with variance converging
to \(\lambda^{-2}\rho/(1+\rho)\). At \(\lambda=1\) this is \(1/2\) in the
first displayed construction and one in the second.

Thus (H4) identifies an accumulating loss in this sufficient layer
certificate. It does **not** demonstrate a polynomial confidence width,
invalidate a possible \(\sqrt{\log N}\) statistical confidence theorem, or
give an adaptive-regret lower bound.

## 7. Reproduction and its scope

From the directory containing the companion `code/` and `results/` folders:

```bash
python code/higher_order_layers.py --output results/higher_order_layers.json
```

The program evaluates the actual Matérn kernel using (H5)--(H6), exact
multiplicity reduction, and a scaled two-feature Woodbury formula. It never
constructs the \(N_J\)-by-\(N_J\) matrix and does not use covariance
subtraction of nearly equal unit entries. The small-\(t\) residual is computed
from the convergent integral-moment series. The results are floating-point
diagnostics, not interval-certified inequalities or a substitute for the
analytic proof above.

Representative recorded values at \(\lambda=1\):

| \(h\) | \(J\) | \(\mathcal A_J\) | \(\mathcal L(z)\) | \(J\sigma_J^2\) | Actual normalized Gaussian variance |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(J^{-1/2}\) | 64 | 2.84335969 | 0.25967531 | 0.53379893 | 0.36937547 |
| \(J^{-1/2}\) | 256 | 6.04394298 | 0.27220961 | 0.51928546 | 0.42552535 |
| \(J^{-2/5}\) | 64 | 2.89719990 | 0.34600155 | 0.91280737 | 0.38302923 |
| \(J^{-2/5}\) | 256 | 6.35067567 | 0.39285613 | 0.97964147 | 0.46940815 |

As a separate consistency check, the stable formulas were compared to a
direct solve of \(K_{\rm distinct}+\operatorname{diag}(1/m_j)\) at
\(J=2,4,6,8\). Maximum observed absolute differences were below
\(2\times10^{-16}\) for \(\sigma^2\) and \(1.1\times10^{-14}\) for
\(\mathcal L\). These values are diagnostics only.

## 8. Sharpness and statistical scope

Theorem H1 rules out a uniform constant for the signed-layer functional.
Every all-design bound must allow square-root logarithmic growth along
the constructed sequence. Part IV proves a matching all-design upper
order and obtains logarithmic normalized confidence width from the
signed-layer theorem of Part II. The bounded actual Gaussian variance
in (H21) makes clear why this certificate lower bound does not establish
a matching statistical lower bound.

## 9. The same obstruction for every nondegenerate smooth feature jet

The mechanism is not specific to one differential operator or to a Matérn
formula. The following generalization isolates its actual sufficient
conditions.

**Theorem H3 (first-jet obstruction).** Let \(k(s,t)=\langle\Phi(s),\Phi(t)\rangle\)
be a real kernel on \([0,1]\), with values of \(\Phi\) in a real Hilbert
space. Suppose there are vectors \(\phi_0,\phi_1\), numbers \(C<\infty\)
and \(\beta>0\), and a neighborhood of zero on which

\[
\|\Phi(t)-\phi_0-t\phi_1\|\le Ct^{1+\beta},\qquad
\phi_0\ne0,\quad
d:=\left\|\phi_1-
\frac{\langle\phi_1,\phi_0\rangle}{\|\phi_0\|^2}\phi_0\right\|>0.
\tag{H22}
\]

Fix \(\lambda>0\), use (H1)--(H2) with
\(h=\lambda/(d\sqrt J)\), and query \(h\). Then

\[
\frac{J\sigma_J^2}{\lambda^2}\longrightarrow\frac12,\qquad
\mathcal L(z)\longrightarrow\frac1{2\sqrt3},\qquad
\frac{\lambda\mathcal L(z)}{\sigma_J\sqrt J}\longrightarrow\frac1{\sqrt6}.
\tag{H23}
\]

The same deterministic-design actual-noise ratio as in (H21) tends to
\(1/2\). In particular no finite uniform-constant signed-layer certificate
holds for such a kernel at any fixed positive ridge.

**Proof.** Take \(e_0=\phi_0/\|\phi_0\|\), and take \(e_1\) to be the unit
vector in the orthogonal derivative direction in (H22). Let \(P\) be the
orthogonal projection onto their span and write

\[
a(t)=\langle\Phi(t),e_0\rangle=a_0+ct+O(t^{1+\beta}),\qquad
b(t)=\langle\Phi(t),e_1\rangle=dt+O(t^{1+\beta}),
\]

where \(a_0=\|\phi_0\|>0\). The residual kernel

\[
r(s,t)=\langle(I-P)\Phi(s),(I-P)\Phi(t)\rangle
\]

is positive semidefinite and has
\(r(t,t)\le C^2t^{2+2\beta}\). Thus its reduced weighted trace is at most

\[
\sum_{j=0}^{J-1}4^j r(h2^{-j},h2^{-j})
\le\frac{C^2h^{2+2\beta}}{1-2^{-2\beta}}
=O(h^{2+2\beta}).
\tag{H24}
\]

The derivations (H8), (H11), and (H13) use only positivity of this residual
kernel. They now give

\[
\|Z-Z^0\|_2=O(h^{2+2\beta}),\quad
|\mathcal L(w;m)-\mathcal L(w^0;m)|
=O(\sqrt J h^{2+2\beta})=o(1),\quad
0\le\sigma_J^2-\sigma_0^2=O(h^{2+2\beta})=o(J^{-1}).
\tag{H25}
\]

For the two retained features,

\[
A\sim a_0^2N_J,\quad
B\sim a_0dh(2^J-1),\quad
C=d^2Jh^2+O(h^{2+\beta})=\lambda^2+o(1).
\]

The \(O(h^{2+\beta})\) bound follows by summing the remainder in \(b^2\)
against \(4^j\); its geometric ratio is \(2^{-\beta}\). For \(A\) and
\(B\), split off their leading terms and sum the displayed Taylor errors;
the errors divided by the exponentially growing leading terms tend to zero.
It follows that \(B^2/(\lambda^2+A)=O(h^2)=o(1)\), so
\(S\to2\lambda^2\). Since \(b(h)\sim dh\), formulas (H14)--(H15) imply

\[
c_b\sim\frac{dh}{2\lambda^2},\qquad
\sigma_0^2\sim\frac{d^2h^2}{2}=\frac{\lambda^2}{2J}.
\]

Lemma H2 again permits replacement of \(w_j^0\) by \(c_bdh2^{-j}\).
The intercept cost is
\(O(2^{-J}+|c_b|h)=o(1)\); the derivative-feature remainder costs
\(O(|c_b|h^{1+\beta})=o(1)\), because
\(\sum 2^j(h2^{-j})^{1+\beta}=O(h^{1+\beta})\).
Consequently

\[
\mathcal L(w^0;m)=c_bdhD_J+o(1)\longrightarrow\frac1{2\sqrt3}.
\]

This and (H25) prove (H23). The noise-ratio calculation follows by the same
two-feature Schur-complement calculation as in Section 6, with
\(d^2Jh^2/\lambda^2=1\). \(\square\)

### 9.1. Spectral-moment corollary, including smooth Matérn and squared exponential kernels

Suppose a real stationary kernel has the representation

\[
k(s,t)=\int_{\mathbb R}\cos(\omega(s-t))\,d\mu(\omega),
\]

where \(\mu\) is a finite positive measure,
\(\mu(\mathbb R)>0\), \(\int\omega^2\,d\mu>0\), and

\[
\int |\omega|^{2+2\beta}\,d\mu(\omega)<\infty
\quad\text{for some }0<\beta\le1.
\tag{H26}
\]

Then Theorem H3 applies. Indeed use the real feature map
\(\Phi(t)(\omega)=(\cos(\omega t),\sin(\omega t))\) in
\(L^2(\mu;\mathbb R^2)\). At zero, its value is \((1,0)\), its derivative
is \((0,\omega)\), and these two vectors are orthogonal. The elementary
bound

\[
|e^{iu}-1-iu|\le C_\beta |u|^{1+\beta}
\]

follows by treating \(|u|\le1\) with Taylor's theorem and \(|u|>1\) with
the triangle inequality. Integrating its square proves (H22) with
\(d^2=\int\omega^2d\mu\).

In one dimension, a fixed Matérn kernel of smoothness \(\nu>1\) has
spectral density proportional to
\((\kappa^2+\omega^2)^{-\nu-1/2}\). It satisfies (H26) for any
\(0<\beta<\min\{\nu-1,1\}\). A fixed squared exponential kernel has a
Gaussian spectral density and satisfies (H26), for example with \(\beta=1\).
Thus the obstruction includes all these fixed kernels and fixed positive
length scales. The spectral formulas and their conventions are documented
in Rasmussen and Williams, *Gaussian Processes for Machine Learning*
(MIT Press, 2006), Chapter 4, equations (4.9) and (4.15), inspected at
[primary source](https://gaussianprocess.org/gpml/chapters/RW4.pdf) on 2026-11-27. The
geometric-cluster conclusion is proved here from those formulas, not quoted
from that source.

For perspective, the simpler kernel \(k(s,t)=1+st\) already satisfies the
first-jet assumptions with zero residual. The theorem therefore diagnoses a
general limitation of this coarea certificate, rather than establishing
a new statistical difficulty specific to an infinite-dimensional Matérn
process. This separates the certificate limitation from unavoidable statistical loss.


# Part IV. Matching Matérn certificate bounds and ordinary GP-UCB

# Matching upper bound for the Matérn-3/2 signed-layer certificate

## 1. Real-line variational formulation, including boundary conditions

Fix \(k(s,t)=(1+|s-t|)e^{-|s-t|}\) on \([0,1]\), any finite design
\(X_1,\ldots,X_n\in[0,1]\) with repetitions allowed, a query \(x\in[0,1]\),
and \(\lambda>0\). Define the ordinary KRR weights and posterior section

\[
z=(K+\lambda^2I)^{-1}k_X(x),\qquad
h(t)=k(x,t)-\sum_{i=1}^n z_i k(X_i,t),\quad t\in\mathbb R.
\tag{M1}
\]

The same stationary kernel is used on the whole real line in this definition.
This is the minimum-energy extension associated with the restricted kernel;
in particular no additional Dirichlet or Neumann endpoint condition is imposed
at zero or one. Its real-line energy is

\[
\mathfrak a(u,v)=\frac14\int_{\mathbb R}
(u''v''+2u'v'+uv)\,dt
+\lambda^{-2}\sum_i u(X_i)v(X_i),\qquad u,v\in H^2(\mathbb R).
\tag{M2}
\]

The identity \((D^2-1)^2 k(s,\cdot)=4\delta_s\) holds distributionally:
the function and its first two derivatives are continuous at \(s\), while
its third derivative has jump four. Decay at both infinities permits
integration by parts, giving

\[
\mathfrak a(h,v)=v(x),\qquad
h(X_i)=\lambda^2z_i,\qquad
\mathfrak a(h,h)=h(x)=\sigma(x)^2>0.
\tag{M3}
\]

Equivalently,

\[
L_0h=4\delta_x-4\lambda^{-2}\sum_i h(X_i)\delta_{X_i},
\qquad L_0=(D^2-1)^2.
\tag{M4}
\]

Repetitions simply repeat a nonnegative atomic energy term. At an atom where
\(h=0\), the corresponding jump and atomic energy are both zero.

For \(t\in\mathbb R\), let the right tail energy be

\[
E(t)=\frac14\int_t^\infty(h''^2+2h'^2+h^2)\,ds
+\lambda^{-2}\sum_{i:X_i\ge t}h(X_i)^2.
\tag{M5}
\]

At zero endpoints it is immaterial whether endpoint atoms are assigned to
the left or right, because their contributions vanish.

## 2. Energy contraction between two zeros on one side of the query

**Lemma M1.** If \(x< a< b\le1\), \(a\ge0\), and \(h(a)=h(b)=0\), then

\[
E(b)\le5\bigl(E(a)-E(b)\bigr),\qquad
E(b)\le\frac56 E(a).
\tag{M6}
\]

The reflected statement holds on the left of the query.

**Proof.** Put \(\ell=b-a\le1\), and define

\[
\eta(t)=
\begin{cases}
0,&t\le a,\\
3s^2-2s^3,&a< t< b,\ s=(t-a)/\ell,\\
1,&t\ge b.
\end{cases}
\]

Then \(\eta\in W^{2,\infty}(\mathbb R)\),
\(0\le\eta\le1\), \(|\eta'|\le3/(2\ell)\), and
\(|\eta''|\le6/\ell^2\) almost everywhere. The first derivative is
continuous at both junctions, so its second weak derivative has no delta
term. Consequently \(v=\eta^2h\in H^2(\mathbb R)\), and \(v(x)=0\).
Testing (M3) with \(v\) is therefore legitimate even at all observation
atoms. Direct expansion gives

\[
0=\frac14\int\eta^2(h''^2+2h'^2+h^2)
+\lambda^{-2}\sum_i\eta(X_i)^2h(X_i)^2+C_I,
\tag{M7}
\]

where every term in

\[
C_I=\int_a^b\eta\eta' h''h'
+\frac12\int_a^b(\eta'^2+\eta\eta'')h''h
+\int_a^b\eta\eta'h'h
\tag{M8}
\]

is supported in \(I=[a,b]\). Since \(h\) vanishes at both endpoints,
the Dirichlet and mean-zero Poincaré inequalities give

\[
\|h\|_{L^2(I)}\le\frac\ell\pi\|h'\|_{L^2(I)},\qquad
\|h'\|_{L^2(I)}\le\frac\ell\pi\|h''\|_{L^2(I)}.
\tag{M9}
\]

The second applies because \(\int_a^b h'=h(b)-h(a)=0\).
Using these inequalities and \(\ell\le1\),

\[
|C_I|\le
\left(\frac{3}{2\pi}+\frac{33}{8\pi^2}+\frac{3}{2\pi^3}\right)
\|h''\|_{L^2(I)}^2
\le\frac{73}{72}\|h''\|_{L^2(I)}^2.
\tag{M10}
\]

The last bound only uses \(\pi\ge3\). The nonnegative main terms in (M7)
are at least \(E(b)\), because \(\eta=1\) there, while

\[
E(a)-E(b)\ge\frac14\|h''\|_{L^2(I)}^2.
\]

Thus \(E(b)\le(73/18)(E(a)-E(b))\le5(E(a)-E(b))\), which proves (M6).
No sign condition on \(h\) inside \([a,b]\) was used. Zeros of any
multiplicity are allowed. Reflection about \(x\) proves the other side.
\(\square\)

## 3. Level-set complexity inside a true sign component

**Lemma M2.** Let \(I\) be an open interval not containing the query \(x\)
on which \(h\) is strictly positive. For every \(c>0\), the observed points
in \(I\) where \(h>c\) have at most three consecutive runs. The same holds
with \(-h\) on an interval where \(h<0\).

**Proof.** On \(I\), (M4) gives the measure identity

\[
L_0(h-c)=-4\lambda^{-2}\sum_{i:X_i\in I}h(X_i)\delta_{X_i}-c\,dt.
\tag{M11}
\]

This is a strictly negative distribution: convolution with any nonnegative
unit-mass smooth mollifier, on a compact subinterval of \(I\), is strictly
negative. The constant term has the displayed sign because \(L_0c=c\).

If there were four observed runs, choose one high point from each run and
one separating low point between each pair. Their seven positions, in
order, would have values alternating between \(>c\) and \(\le c\).
Repetitions of the same location cannot create an intervening low point.
Choose \(c'\) strictly between \(c\) and the smallest of the four high
values. Then all seven inequalities relative to \(c'\) are strict. They
are contained in a compact subinterval of \(I\).

Mollify \(h-c'\) with sufficiently small support. Uniform convergence on
that compact interval preserves all seven strict inequalities. Its smooth
mollification \(u\) therefore has at least six distinct zeros between
the seven witness points, while (M11) gives \(L_0u<0\) throughout their
convex hull.

This is impossible by repeated weighted Rolle. For a smooth function \(v\),
zeros at \(r\) ordered points imply that \((D-a)v\) has at least \(r-1\)
zeros between them: apply ordinary Rolle to \(e^{-at}v(t)\). Iterating for
the four real first-order factors of
\(L_0=(D-1)^2(D+1)^2\), six zeros of \(u\) yield at least two zeros of
\(L_0u\), contradicting strict negativity. This argument also handles
observation atoms, where the unmollified third derivative can jump.

For a negative component use \(g=-h>0\). Away from \(x\),
\(L_0g=-4\lambda^{-2}\sum_i g(X_i)\delta_{X_i}\), so exactly the same
proof applies. If an outer domain endpoint is part of a run, its witness
can be moved a sufficiently small distance into the open interval by
continuity before mollifying. \(\square\)

The query is deliberately excluded from this lemma: its positive delta
source in (M4) would invalidate (M11). In the proof below all observations
exactly at the query will be put in a separate block, and the remaining
positive component containing the query is split into its left and right
parts. No atom at \(x\) is ignored in the energy formulation.

## 4. A finite Lorentz bound on each component

Define

\[
Q_n=\sum_{i=1}^n(\sqrt i-\sqrt{i-1})^2\le1+\log n.
\tag{M12}
\]

The bound follows from
\((\sqrt i-\sqrt{i-1})^2\le1/i\) and the elementary harmonic-sum bound.
Let a block contain \(m\le n\) observations, counting repeated locations,
all in one of the sign intervals of Lemma M2. Put \(u_i=|z_i|\) in that
block and \(N_u(s)=\#\{i:u_i>s\}\). At each level there are at most three
consecutive runs, so Cauchy--Schwarz over the runs gives

\[
\mathcal L(z_{\rm block})\le\sqrt3\int_0^\infty\sqrt{N_u(s)}\,ds.
\tag{M13}
\]

If \(u_{(1)}\ge\cdots\ge u_{(m)}\ge0\) are the magnitudes in decreasing
order, exact finite layer integration and summation by parts give

\[
\int_0^\infty\sqrt{N_u(s)}\,ds
=\sum_{i=1}^m u_{(i)}(\sqrt i-\sqrt{i-1})
\le\sqrt{Q_m}\,\|z_{\rm block}\|_2.
\tag{M14}
\]

Therefore

\[
\mathcal L(z_{\rm block})\le\sqrt{3Q_n}\,\|z_{\rm block}\|_2.
\tag{M15}
\]

Splitting an ordered vector into consecutive blocks can only increase the
sum of its signed-layer functionals: at each level, any run cut into parts
has \(\sqrt{\text{total count}}\le\sum\sqrt{\text{part count}}\).
This assertion does not require convexity or a triangle inequality for the
signed-layer functional. Splitting at a zero between two unobserved locations
is allowed, and samples whose weight is exactly zero contribute nothing.

## 5. Global assembly and matching order

The function \(h\) has only finitely many zeros in \([0,1]\). To see this,
between consecutive knots in \(\{x,X_1,\ldots,X_n\}\), it has the form
\((A+Bt)e^t+(C+Dt)e^{-t}\), analytic beyond each closed knot interval.
Such a nonzero analytic expression has only finitely many zeros on that
closed interval. It cannot vanish identically on an open interval:
then the four states \(h,h',h'',h'''\) vanish, and uniqueness for the
constant-coefficient equation propagates them to the next knot. At a knot
other than \(x\), the jump of \(h'''\) is proportional to \(h\), hence
zero. Propagating as far as \(x\) would force \(h(x)=0\), contradicting
(M3). This also rules out accumulation of zeros at knots. Repeated or
contact zeros may be retained in the finite zero list.

Partition observations with \(X_i>x\) by the true zeros on that side, and
partition observations with \(X_i< x\) in the same way. The sign intervals
nearest \(x\) do not include \(x\); every other interval lies between
successive true zeros or between the last zero and a domain endpoint.
Observations with \(X_i=x\) form a separate block. Zero-valued observations
may be omitted throughout.

For any block on the right, its empirical energy obeys

\[
\lambda^2\|z_{\rm block}\|_2^2
=\lambda^{-2}\sum_{i\in\rm block} h(X_i)^2
\le\text{the full energy on that block}.
\tag{M16}
\]

The first block has energy at most \(\sigma^2\). If the subsequent zero
endpoints are \(r_1< r_2<\cdots\), Lemma M1 gives

\[
E(r_j)\le(5/6)^{j-1}E(r_1)\le(5/6)^{j-1}\sigma^2.
\]

Consequently, including possible empty intervals does no harm, and

\[
\sum_{\rm right\ blocks}\|z_{\rm block}\|_2
\le\frac\sigma\lambda
\left(1+\sum_{j=0}^{\infty}(5/6)^{j/2}\right)
=\frac\sigma\lambda(7+\sqrt{30}).
\tag{M17}
\]

Reflection gives the same bound on the left. If one side is empty, its
contribution is zero. All repeated query points have identical weight, so
their block contributes precisely \(\sqrt r\,|z_x|\) to \(\mathcal L\),
where \(r\) is their count. The posterior energy identity bounds this by
\(\sigma/\lambda\). This handles the positive source at the query without
using Lemma M2 there.

Combining (M15)--(M17) with the splitting inequality proves the following.

**Theorem M3 (uniform upper bound).** For every design of size \(n\ge1\) on
\([0,1]\), every query, every multiplicity, and every \(\lambda>0\),

\[
\frac{\lambda\mathcal L(z)}{\sigma(x)}
\le 1+2\sqrt3(7+\sqrt{30})\sqrt{Q_n}
\le45\sqrt{1+\log n}.
\tag{M18}
\]

The constants are not claimed optimal. The order in \(n\) cannot be
improved to \(o(\sqrt{\log n})\) uniformly over designs, by Theorem H1 in Part III. Both that lower bound and (M18) concern the actual
uncompressed signed-layer functional. Its growth does not by itself
specify the optimal statistical confidence width.

## 6. Consequence for ordinary adaptive Matérn KRR

The fixed Matérn-3/2 kernel has canonical metric constant one:

\[
d_k(s,t)^2=2[1-(1+|s-t|)e^{-|s-t|}]
=2\int_0^{|s-t|}u e^{-u}\,du\le|s-t|^2.
\]

Under the exact filtration and fixed-RKHS-signal assumptions in Theorem 8
of Part II, its kernel-free signed-layer event therefore
applies with \(\alpha=L=1\). Let

\[
j_n=\left\lceil\log_2\max\{1,n/\lambda\}\right\rceil,
\quad M_j=2^j,\quad J_j=M_j(M_j+1)/2,
\]

\[
u_{n,j}=\log\frac{6J_j n^2(n+1)(j+1)(j+2)}\delta,
\qquad v_n=\log\frac{6n(n+1)}\delta.
\]

For every given predictable sampling rule, substituting (M18) into that
theorem gives an event of probability at least \(1-\delta\) on which,
simultaneously for every time \(n\ge1\) and every query,

\[
\frac{|f(x)-\mu_n(x)|}{\sigma_n(x)}
\le B+\frac R\lambda\left[
45\sqrt{2(1+\log n)u_{n,j_n}}+\sqrt{2v_n}
\right],
\tag{M19}
\]

where \(B\ge\|f\|_{H_k}\) is a valid norm bound. The event is constructed
for that sampling process; no common event across different policies is
asserted. In contrast, the deterministic inequality (M18) holds pointwise
for every design. The same bound permits
data-dependent queries and almost surely finite inspection times. The
pre-existing theorem also allows response-dependent ridge selection on its
common event; the asymptotic statement here fixes a positive ridge. At
fixed \(\lambda\) and \(\delta\), the normalized noise term in (M19) is
\(O(\log n)\), rather than a positive power of sample count. This is an
upper guarantee, not a claim that the extra square root of logarithm over
the optimal possible statistical rate is necessary.

No estimator is changed: the predictor remains ordinary KRR on all the
observations with its original fixed ridge. There is no thinning,
independence assumption on the selected design, or conditioning on a
response-dependent design as if it were deterministic.

## 7. A design-uniform information-gain bound

This section is included so that the optimization consequence does not rely
on an unproved empirical spectral claim.

Let \(\Phi(t)=k(t,\cdot)\) in the real-line RKHS. At every point its
Hilbert derivative exists. The exact value-and-derivative decomposition
(H5)--(H7), translated to a grid point \(a\), shows that projection onto
\(\operatorname{span}\{\Phi(a),\Phi'(a)\}\) leaves squared residual at most
\((4/3)|t-a|^3\) for \(t\ge a\).

Use the \(M\) left grid endpoints \(a_j=j/M\), \(j=0,\ldots,M-1\), and
project onto all their value and derivative features. This subspace has
dimension at most \(2M\). Every point of \([0,1]\), including one, lies
at distance at most \(1/M\) to the right of one such endpoint. Thus for
every design the Gram matrix splits as

\[
K=K_M+R_M,\quad K_M,R_M\succeq0,\quad
\operatorname{rank}K_M\le2M,\quad
\operatorname{tr}R_M\le\frac43 nM^{-3}.
\tag{M20}
\]

If \(\xi_1\ge\cdots\ge\xi_n\ge0\) are the eigenvalues of \(K\), the
minimum trace left after orthogonal projection onto a subspace of dimension
\(2M\) is \(\sum_{i>2M}\xi_i\). Projection onto the range of \(K_M\)
therefore bounds that sum by \(\operatorname{tr}R_M\). For \(j\ge4\),
choose \(M=\lfloor j/4\rfloor\), so \(M\ge j/8\) and \(j-2M\ge j/2\).
It follows that

\[
\xi_j\le\frac{(4/3)nM^{-3}}{j-2M}
\le\frac{4096}{3}n j^{-4}.
\]

For \(j=1,2,3\), use \(\xi_j\le\operatorname{tr}K=n\). Hence the simple
constant \(C_0=4096\) works for every index:

\[
\xi_j\le C_0 n j^{-4}.
\tag{M21}
\]

Define \(\gamma_n=\sup_X\tfrac12\log\det(I+K_X/\lambda^2)\). Since
\(t\mapsto\log(1+a/t^4)\) is decreasing and integrable on \((0,\infty)\),

\[
\begin{aligned}
\gamma_n
&\le\frac12\sum_{j\ge1}\log\left(1+\frac{C_0n}{\lambda^2j^4}\right)\\
&\le\frac12\int_0^\infty\log\left(1+\frac{C_0n}{\lambda^2t^4}\right)dt
=\frac\pi{\sqrt2}\left(\frac{C_0n}{\lambda^2}\right)^{1/4}.
\end{aligned}
\tag{M22}
\]

For completeness, after scaling the integration variable, integration by
parts gives
\(\int_0^\infty\log(1+t^{-4})dt=4\int_0^\infty(1+t^4)^{-1}dt
=\pi\sqrt2\). This yields the explicit constant in (M22).

## 8. Ordinary fixed-ridge GP-UCB consequence

Let \(\beta_n\) be the right hand side of (M19), with \(\beta_0=B\).
Use its monotone envelope if necessary, and at time \(t\) maximize
\(\mu_{t-1}(x)+\beta_{t-1}\sigma_{t-1}(x)\) over the compact interval.
On the common confidence event,

\[
f(x_*)-f(X_t)\le2\beta_{t-1}\sigma_{t-1}(X_t).
\]

The matrix determinant identity gives

\[
2\gamma_T\ge\sum_{t=1}^T
\log(1+\sigma_{t-1}(X_t)^2/\lambda^2).
\]

Since \(0\le\sigma_{t-1}(X_t)^2\le1\),
\(\log(1+u/\lambda^2)\ge u/(1+\lambda^2)\) for \(0\le u\le1\).
Therefore Cauchy--Schwarz yields

\[
R_T\le2\beta_T
\sqrt{2(1+\lambda^2)T\gamma_T}
=O\bigl(T^{5/8}\operatorname{polylog}(T/\delta)\bigr)
\tag{M23}
\]

at fixed \(\lambda,B,R\). The maximizer exists by continuity; choosing
its leftmost point gives a measurable selection, so the rule is
predictable. If only an approximate maximizer is selected, the sum of its
declared maximization errors is added to the bound.

**Comparison with a primary lower theorem.** Scarlett, Bogunovic and Cevher,
*Lower Bounds on Regret for Noisy Gaussian Process Bandit Optimization*,
COLT 2017, PMLR 65:1723--1742,
[Theorem 2, equation (6)](https://proceedings.mlr.press/v65/scarlett17a/scarlett17a.pdf),
give a worst-case expected cumulative-regret lower bound
\(\Omega(B^{d/(2\nu+d)}s^{2\nu/(2\nu+d)}T^{(\nu+d)/(2\nu+d)})\)
under independent \(N(0,s^2)\) noise and a valid RKHS ball of radius
\(B>0\), with fixed kernel parameters and \(s/B\le c\sqrt T\) for a
sufficiently small constant \(c\). In their normalization our kernel has
\(d=1,\nu=3/2,\ell=\sqrt3\). For fixed \(B,s>0\), their lower exponent
is therefore \(5/8\). Our confidence result includes this noise model
with \(R=s\). For a known horizon choose \(\delta=T^{-2}\); since
\(|f(x)|\le B\), the failure event contributes at most
\(2BT\delta=2B/T\) to expected regret. Thus (M23) matches the minimax
polynomial exponent for this fixed kernel and known valid \(B\), up to
logarithmic factors. It does not establish logarithmically sharp regret
or a regret guarantee when the valid model or norm bound is unknown.

## 9. Scope of the fourth-order argument

The argument applies to the original kernel, repeated observations,
and the exact layer functional. It uses
real-line variational extension, not new interval boundary assumptions.
The contraction lemma applies across true zeros of any multiplicity;
layer complexity applies only within true same-sign intervals away from
the query. Query observations are handled separately. The lower-order
terms of the fourth-order energy remain present in every cutoff identity.
