# Exact mode suppression and preparation costs in reversible networks

Finite graph certificates, whole-band cancellation, and sharp activity frontiers


## Abstract

We study finite, time-independent, reversible kinetics with a fixed positive equilibrium law and prescribed initial preparations. The cumulative development first characterizes asymptotic leakage through connected balanced partitions and gives a finite exact-cancellation criterion on every graph for one slow nonconstant mode, with rational realizations and an NP-complete rational-input decision problem. We then establish two resource results beyond existence. On any connected core graph with one private leaf per core vertex, a fixed pair-balanced preparation can cancel the entire first band of nonconstant modes exactly while its spectral separation diverges. A polynomial invariant-subspace system with a nonsingular grounded-Laplacian Jacobian gives an analytic positive-rate realization. The construction extends to single-port rooted modules and attains the largest possible slow-band count when every preparation discrepancy is nonzero, including genuinely nondegenerate Gibbs examples. For the corona class, an exact Poisson identity forces all fixed-activity, exactly cancelling, diverging-ratio sequences to converge to the same private-edge rates. This gives a sharp preparation-dependent absolute fast rate, a quantitative finite-ratio upper bound, and a physical capacity threshold at fixed Arrhenius prefactor. For an arbitrary fixed tree and an arbitrary finite preparation family, the one-slow-mode optimal fast rate is the activity divided by a finite minimum of convex resistance costs. The constraints are linear preparation identities and a spectral matrix inequality; each feasible cut has a unique optimizer, and every optimum is exactly realizable by positive kinetics. Rate caps with an activity budget retain a convex characterization. A one-sided preparation-cone boundary produces an explicit inverse-distance cost law. In a six-state Gibbs family with two fixed temperatures, uniformly positive probabilities and uniformly separated energies, this law forces the optimal absolute fast rate to vanish although every positive parameter still allows an arbitrarily large spectral ratio. A newly balanced cut at the endpoint creates a discontinuous optimum. The statements concern spectral cancellation and rate resources; they do not establish a finite-time crossing between two thermal trajectories.

## Contribution and reading map

The complete proofs of the preceding development are retained in Sections 1–21. The new results are Sections 22–24; their theorem labels M, P and R distinguish the three arguments without renumbering earlier statements. The P labels in Section 23 are reserved for preparation-locked corona costs; the earlier complexity labels C1–C4 remain unchanged.

| Sections | Result and scope | Status within this cumulative text |
|---|---|---|
| 1–18 | Partition leakage frontier, complete-family transport, exact tree feasibility, activity and finite-ratio results | Retained, with original hypotheses |
| 19–21 | Arbitrary-graph one-mode finite certificates, rational-input complexity, four-state Gibbs cycle and its resource laws | Retained, with original hypotheses |
| 22 | Exact moving slow-band cancellation on corona graphs and rooted modules; maximal nonzero-discrepancy count | New construction and scope bounds |
| 23 | All-sequence corona rate rigidity, sharp fixed-activity limit and common-prefactor capacity boundary | New all-rate necessity and matching realization |
| 24 | Arbitrary-tree, finite-family convex resource equivalence; capped budgets; thermal resource singularity | New general resource theorem and explicit physical family |

For the resource question, read the framework in Section 1, the tree feasibility result in Section 17, and Section 24. For whole-band cancellation, read Sections 1–3 and 22–23. The two new resource theorems have different quantifiers: Section 23 allows many cancelled modes but one preparation on corona graphs; Section 24 allows arbitrary finite preparation families on trees but cancels one slow nonconstant mode. Neither is an arbitrary-graph, arbitrary-family, multi-band classification.

## Introduction and prior results

Detailed-balance finite-state kinetics describe, among other models, interconversion of finitely many conformations or internal states. A preparation may have zero overlap with a slow eigenmode and therefore relax through faster modes. The strong Mpemba effect names the thermal version of this spectral cancellation. It is useful to separate two questions: whether suitable kinetics can cancel a mode at a selected temperature, and how large a spectral advantage those kinetics can support while the temperature and energy levels remain fixed.

Klich, Raz, Hirschberg and Vucelja [1] established the geometric strong-effect framework and a construction realizing an arbitrary admissible slow eigenvector. Vu and Hayakawa [2] proved constructive occurrence for prescribed thermal preparations in a thermomajorization framework. Their existence result does not by itself give an arbitrarily large ratio of decay exponents. We take the fixed-preparation optimization of that ratio as the mathematical problem here, without identifying it with their question about first crossover times.

The physical picture of fast equilibration within wells followed by slow redistribution between wells is already established. Chétrite, Kumar and Bechhoefer [3], and Walker and Vucelja [4], connect disappearance of the slow stage to matching well probabilities in two-well approximations. Conditional-averaging projections and their stochastic-idempotent classification are classical [5]. Spectral separation and metastable regions are also the subject of Davies [6], and approximation of reduced Markov models has an extensive theory [7]. Projection of slow modes can fail to preserve positivity [8]. We do not claim these mechanisms or mathematical tools as new.

The result developed here is an optimization statement for a fixed family of initial distributions: a finite, rate-independent partition discrepancy equals the large-separation optimum, with an explicit finite-ratio bound and an example attaining its inverse-ratio order. The proof below derives the particular finite-state estimate it needs, rather than assuming a physical two-stage approximation. The dimension and equilibrium law stay fixed throughout the limiting statements. Sections 12–18 add the fixed-graph, exact tree-attainability, and activity-constrained results, while preserving the original unrestricted theorems and their precise scope. Comparison with Davies [6] is limited. A direct optimal-constant comparison with all classical metastability results is not asserted. A zero-count argument used later is standard exponential-polynomial theory, with a recent directly relevant preprint listed in [9]; no independent novelty is claimed for that ingredient.


The graph-specific results use further established foundations. Continuous-time rate-budget optimization and the path solution are treated by Sun, Boyd, Xiao and Diaconis [10]; prescribed-equilibrium and symmetry reductions occur in [11,12]. Equal aggregate exit rates are the classical generator condition for lumpability [13], while the required nonnegative and full-support transport tests come from network-flow theory [14,15]. Lin and Shirazi [16] study the inverse Fiedler problem on graphs and characterize its tree realization cone. We use the tree edge-flux identity as an existing tool, then impose fixed-preparation orthogonality and divergent spectral separation. The candidate increment in Theorem 17 is the resulting balanced-cut and positive-null-vector criterion, not the inverse construction itself.

The recent resource-theoretical treatment by Summer et al. [17] already relates slow-mode overlap, symmetries, and anomalous relaxation. Our paired-graph result does not introduce symmetry-selected mode avoidance. Its narrower claim is the exact minimum jump activity for fixed slow and fast rates, over all supported reversible kinetics under a complete preparation constraint. Davies I [18] further confirms that spectral clustering and metastable sets are classical. New access to indexed text improves the source coverage, but damaged formulas in that text and the unavailable full Davies II prevent a comprehensive optimal-constant priority claim. Recent kinetic-design [19] and near-complete-graph [20] papers are also recorded, at the limited source-access levels stated in their entries.

The scientific statements below are accompanied by reproducible exact algebra and finite numerical diagnostics. They have not been validated in a proof assistant and have not received external peer review.


The new whole-band result must also be compared with recent multi-mode preparation methods. Longhi [24] studies weakly interacting subnetworks, population matching and avoidance of slow manifolds, including a three-subnetwork example. Moroder, Binder and Goold [25] simultaneously suppress slow covariance modes by optimizing initialization for fixed dynamics. Beato and Teza [26] control unwanted Liouvillian modes through unitary preparation at a fixed generator. These works prevent any claim that multiple-mode cancellation or weak-coupling organization is itself new. Sections 22–23 instead hold the classical preparation and equilibrium fixed, adjust sparse reversible conductances, enforce exact cancellation at each positive coupling, and prove a cost law for every allowed high-ratio sequence.

Fastest mixing with a specified initial law is also an established subject: Fill and Kahn [27] prove comparison results on paths for suitable common initial conditions. Sun et al. [10, Section 6] already allow nonuniform equilibrium masses and linear costs in continuous-time fastest-mixing programs. The contribution in Section 24 is the equivalence between a preparation-constrained exact-cancellation problem over all positive tree rates and a finite family of resistance programs, together with sharp thermal resource singularity. Convex optimization and inverse-Fiedler edge flows themselves are established tools. Weighted inverse spectra and Jacobian methods have further direct antecedents [28,29]; their existence does not by itself decide the fixed-preparation resource problem.

The references distinguish final publications, author versions and abstract-only access. In particular the final weighted extension of [16], the full quantitative arguments of Davies [6,18], and some recent barrier-control work were not compared theorem by theorem. No exhaustive priority certificate is claimed. All conclusions below are mathematical statements with written proofs and reproducible finite checks, not experimental implementation or proof-assistant verification.

## 1. Framework and preparation mismatch

Let \(n\ge3\), \(1\le r\le n-2\), and let \(\pi_i>0\), \(\sum_i\pi_i=1\). Use the real Hilbert space \(L^2(\pi)\), with \(\langle u,v\rangle_\pi=\sum_i\pi_i u_i v_i\). A backward generator \(Q\) has \(q_{ij}\ge0\) for \(i\ne j\), row sums zero, and detailed balance \(\pi_iq_{ij}=\pi_jq_{ji}\). Irreducibility is assumed. Write \(H=-Q\); its eigenvalues are

\[
0=\lambda_0<\lambda_1\le\cdots\le\lambda_{n-1}.
\]

Set \(a=\lambda_r\), \(b=\lambda_{r+1}\), \(R_Q=b/a\). When \(R_Q>1\), let \(P\) be the orthogonal projection onto the first \(r+1\) eigenvectors, including constants; \(\Pi u=\langle1,u\rangle_\pi1\), and \(P_s=P-\Pi\) is the slow projection. Internal degeneracy within either band is allowed. The gap at the band boundary makes \(P\) unambiguous.

There are finitely many target initial distributions \(p^{(j)}\). Put

\[
g_j=p^{(j)}/\pi-1,\qquad \chi_j=\|g_j\|_\pi.
\]

Targets equal to \(\pi\) have \(\chi_j=0\) and impose no restriction; omit them in maxima below. If all targets equal \(\pi\), define all maxima to be zero. Define relative slow leakage

\[
\varepsilon(Q)=\max_j\frac{\|P_s g_j\|_\pi}{\chi_j}.
\]

Because every \(g_j\) is orthogonal to constants, \(P_sg_j=Pg_j\).

For a partition \(\mathcal C\) of \(\{1,\dots,n\}\) into exactly \(k=r+1\) nonempty blocks, define the conditional-average projection

\[
(C_{\mathcal C}u)_i=\frac{\sum_{\ell\in C}\pi_\ell u_\ell}{\pi(C)}\quad(i\in C).
\]

Define the partition discrepancy by the following finite expression:

\[
\Delta_r=\min_{|\mathcal C|=r+1}\max_j
\left[\frac{\sum_{C\in\mathcal C}(p^{(j)}(C)-\pi(C))^2/\pi(C)}{\sum_i(p_i^{(j)}-\pi_i)^2/\pi_i}\right]^{1/2}.
\tag{1}
\]

Thus \(0\le\Delta_r\le1\), and \(\Delta_r=0\) precisely when there exists one common \((r+1)\)-block partition for which every target preserves every block's equilibrium mass.

## 2. Strong-edge clustering lemma

Let \(c_{ij}=\pi_iq_{ij}=c_{ji}\), and put

\[
\tau=\frac{n-1}{4}a.
\]

Form the graph containing precisely the edges with \(c_{ij}>\tau\), and let \(k'\) be its number of connected components. Then \(k'\ge r+1\).

**Proof.** Retain only these strong conductances, giving a nonnegative self-adjoint Laplacian \(H_s\) with \(k'\)-dimensional kernel. For a component \(A\) with \(s=|A|\ge2\), choose a spanning tree, and let \(c_*\) be the smallest tree conductance. If \(u\) has weighted mean zero on this component, then weighted Popoviciu and Cauchy along a path from its minimum to its maximum give

\[
\sum_{i\in A}\pi_i u_i^2
\le\frac{\pi(A)}4(\max_Au-\min_Au)^2
\le\frac{\pi(A)(s-1)}{4c_*}\langle u,H_su\rangle_{\pi,A}.
\]

Since \(c_*>\tau\), \(\pi(A)\le1\), and \(s-1\le n-1\), the nonzero spectrum of \(H_s\) is strictly larger than \(4\tau/(n-1)=a\). Singleton components contribute no mean-zero subspace. As \(H\succeq H_s\), min-max implies \(\lambda_{k'}(H)>a\) when \(k'<n\). If \(k'\le r\), this contradicts \(\lambda_r(H)=a\). If \(k'=n\), the required conclusion already holds. \(\square\)

## 3. Quantitative approximation of the slow projection by a partition

Put

\[
K=\frac{(n-1)^2}{2\pi_{\min}}.
\tag{2}
\]

For \(R_Q>K\), the strong-edge graph has exactly \(r+1\) components. If \(C\) is its conditional-average projection, then

\[
\|P-C\|_{L^2(\pi)\to L^2(\pi)}\le\frac K{R_Q}.
\tag{3}
\]

**Proof.** Let \(H_w=H-H_s\) contain the weak edges. Its maximal exit rate is at most \((n-1)\tau/\pi_{\min}\); hence

\[
\|H_w\|\le2\max_i\frac{\sum_{j\ne i}c_{ij}^{(w)}}{\pi_i}
\le\frac{2(n-1)\tau}{\pi_{\min}}=Ka.
\tag{4}
\]

This norm estimate also follows directly from \((u_i-u_j)^2\le2u_i^2+2u_j^2\), so it does not require Gershgorin. On the \(k'\)-dimensional kernel of \(H_s\), the Rayleigh quotient of \(H\) is at most \(Ka\). If \(k'\ge r+2\), min-max would give \(b=\lambda_{r+1}(H)\le Ka\), contrary to \(R_Q>K\). Section 2 gives the reverse inequality, so \(k'=r+1\).

For \(u\in\operatorname{ran}C=\ker H_s\), \(Hu=H_wu\). As \(P\) commutes with \(H\), the fast spectral lower bound yields

\[
b\|(I-P)u\|\le\|H(I-P)u\|
=\|(I-P)H_wu\|\le Ka\|u\|.
\]

Thus \(\|(I-P)C\|\le K/R_Q\). Orthogonal projections of the same finite rank satisfy

\[
\|P-C\|=\|(I-P)C\|=\|(I-C)P\|.
\]

For completeness, the two one-sided errors are equal because the restrictions \(PC:\operatorname{ran}C\to\operatorname{ran}P\) and its adjoint have equal singular values, with both spaces of the same dimension. Their errors are \(\sqrt{1-\sigma_{\min}^2}\). Also \((P-C)^2\) is block diagonal relative to \(P\), with blocks \(P(I-C)P\) and \((I-P)C(I-P)\), giving the claimed norm identity. This proves (3). \(\square\)

## 4. Main finite-resource frontier

For every reversible irreducible \(Q\) with \(R_Q>1\),

\[
\boxed{\quad \Delta_r\le\varepsilon(Q)+\frac K{R_Q}.\quad}
\tag{5}
\]

For a requested ratio \(R>1\), let

\[
F(R)=\inf_{Q:\,R_Q\ge R}\varepsilon(Q),
\]

where the infimum may be taken either over irreducible nonnegative-rate generators or only over generators with all off-diagonal rates strictly positive. In either class,

\[
\boxed{\quad \max\{0,\Delta_r-K/R\}\le F(R)\le\Delta_r,\qquad
\lim_{R\to\infty}F(R)=\Delta_r.\quad}
\tag{6}
\]

**Proof of the lower bound.** If \(R_Q\le K\), (5) is trivial because \(\Delta_r\le1\). Otherwise, use the partition projection from (3), and for each target write

\[
\frac{\|Cg_j\|}{\chi_j}\le
\frac{\|Pg_j\|}{\chi_j}+\|C-P\|
\le\varepsilon(Q)+K/R_Q.
\]

The minimum over partitions cannot exceed this particular partition's maximum. For \(R_Q\ge R\), this gives the lower bound in (6).

**Construction for the upper bound.** Choose a partition attaining the finite minimum (1). For arbitrary \(b>a>0\), set

\[
Q=-bI+(b-a)C_{\mathcal C}+a\Pi.
\tag{7}
\]

This is self-adjoint in \(L^2(\pi)\), has zero row sums, and for \(i\ne j\)

\[
q_{ij}=a\pi_j+(b-a)\frac{\pi_j}{\pi(C)}\,\mathbf1_{\{i,j\in C\}} >0.
\]

Its eigenvalues are \(0\) on constants, \(-a\) on the \(r\)-dimensional mean-zero block-constant subspace, and \(-b\) on its orthogonal complement. Consequently \(R_Q=b/a\), and its leakage is exactly \(\Delta_r\). Taking \(b/a\ge R\) proves the upper bound. \(\square\)

### Exact-suppression consequence

There exists a sequence of reversible, all-positive-rate generators with every target's first \(r\) modes exactly suppressed and \(R_Q\to\infty\) **if and only if** \(\Delta_r=0\), equivalently if and only if a common balanced \((r+1)\)-block partition exists. When \(\Delta_r>0\), any exact-suppression generator satisfies

\[
R_Q\le K/\Delta_r.
\tag{8}
\]

There is no assumption that the slow subspace is fixed as the generator varies. The slow eigenspace may change with every choice of transition rates.

### Meaning of the normalization

The leakage is an \(L^2(\pi)\) spectral-amplitude quantity, not directly a total-variation mixing time. It is defined before time evolution. The spectral ratio alone compares decay exponents; it does not guarantee a bounded absolute physical completion time or a separation of arbitrary finite-time observables.

## 5. The order \(1/R\) is attained in a positive-temperature Gibbs example

Take \(n=3\), \(r=1\), \(E=(0,1,2)\), bath inverse temperature \(\beta_b=\log2\), and target \(\beta_t=2\log2\). Then

\[
\pi=(4,2,1)/7,\quad p=(16,4,1)/21,\quad
g=(1,-1,-2)/3,\quad \chi^2=10/63.
\]

The squared relative leakages of the three two-block partitions are respectively

\[
14/15,\quad 7/25,\quad 7/15,
\]

when the singled-out state is 1, 2, or 3. Hence

\[
\Delta_1=\sqrt7/5,
\]

attained uniquely by \(\{1,3\}\mid\{2\}\). An orthonormal basis of the mean-zero subspace is

\[
f_0=(\sqrt{2/5},-\sqrt{5/2},\sqrt{2/5}),\qquad
h=(\sqrt{7/20},0,-\sqrt{28/5}).
\]

Its target amplitudes are

\[
\langle g,f_0\rangle/\chi=\sqrt7/5,
\qquad \langle g,h\rangle/\chi=3\sqrt2/5.
\]

For any \(R>1\), set

\[
t_R=\frac1{2\sqrt{14}\,R},\qquad
f_R=\frac{f_0-t_Rh}{\sqrt{1+t_R^2}},\qquad
P_R=\Pi+f_R\otimes_\pi f_R,
\]

and define

\[
Q_R=-RI+(R-1)P_R+\Pi.
\tag{9}
\]

Its spectral rates are exactly \(1,R\). Its entries are all strictly positive off the diagonal: the largest opposite-sign product of \(f_R\) is

\[
\mu_R=\frac{1+\sqrt{14}\,t_R}{1+t_R^2},\qquad
0<\mu_R-1<\sqrt{14}t_R=\frac1{2R}<\frac1{R-1}.
\]

Thus every off-diagonal bracket \(R+(R-1)f_R(i)f_R(j)\) is positive. The positive coordinates are those at states 1 and 3, with state 3 the larger; the negative coordinate is state 2. The above product is therefore the actual worst bracket.

The resulting relative slow leakage is

\[
\varepsilon(Q_R)=
\frac{\sqrt7-3\sqrt2\,t_R}{5\sqrt{1+t_R^2}}.
\]

The numerator is positive for all \(R>1\), and the denominator is larger than 1 after removing its factor 5. Therefore

\[
\Delta_1-F(R)\ge\Delta_1-\varepsilon(Q_R)
>\frac{3}{10\sqrt7}\frac1R.
\tag{10}
\]

Together with (6), this proves that an \(o(1/R)\) general convergence estimate is impossible. This example uses strictly distinct finite energies, a finite positive bath inverse temperature, a finite positive target inverse temperature, and all-positive transition rates.

## 6. Sharp three-state exact-suppression ratio

For \(n=3,r=1\), a non-equilibrium target \(p\ne\pi\) determines a unique possible exact-suppression direction up to sign. Let \(v=\pi\times p\) in the ordinary coordinate space and normalize

\[
f=v/\sqrt{\sum_i\pi_i v_i^2}.
\]

Then \(\sum_i\pi_if_i=\sum_i p_i f_i=0\) and \(\|f\|_\pi=1\). Put

\[
A=\max_i f_i>0,\quad B=-\min_i f_i>0,\quad \mu=AB.
\]

One has \(\mu\ge1\), since

\[
0\le\sum_i\pi_i(A-f_i)(f_i+B)=AB-1.
\]

Equality holds exactly when \(f\) takes only the two values \(A,-B\), equivalently when its mean-zero line is the block-constant line of a two-block partition. For \(\mu>1\),

\[
\boxed{\quad\sup R_Q=\frac\mu{\mu-1}.\quad}
\tag{11}
\]

This is a full-model sharp result, not just a restricted construction. Indeed, every generator with this slow eigenvector has precisely the spectral form

\[
Q=-bI+b\Pi+(b-a)f\otimes_\pi f,
\]

whose off-diagonal entries are \(\pi_j[b+(b-a)f_if_j]\). Positivity is equivalent to \(R_Q<\mu/(\mu-1)\) for the all-positive class. Allowing nonnegative rates attains equality; because the eigenvalues remain \(0,a,b\) with \(a>0\), the resulting generator is still irreducible. When \(\mu=1\), every finite ratio is possible.

For the Gibbs example in Section 5, the exact-suppression vector is

\[
f=(1,-6,8)/(2\sqrt5),\qquad \mu=12/5,
\]

and the exact sharp ratio is \(12/7\). It is attained by the irreducible sparse generator

\[
Q=\frac17
\begin{pmatrix}
-5&3&2\\
6&-6&0\\
8&0&-8
\end{pmatrix}.
\tag{12}
\]

This matrix has stationary law \((4,2,1)/7\), rates \(1,12/7\), slow eigenvector \((1,-6,8)\), and target density deviation proportional to its fast eigenvector \((1,-1,-2)\).

For arbitrary equally spaced three-level energies \(E_i=E_0+(i-1)d\), \(d>0\), let \(q=e^{-\beta_b d}\), \(s=e^{-\beta_t d}\), with \(0<q,s<1\) and \(q\ne s\). A slow vector is proportional to \((qs,-(q+s),1)\). Formula (11) simplifies to

\[
R_{\max}=\frac{(q+s)(1+q+q^2)}{(1-qs)(q+s+qs)}.
\tag{13}
\]

In particular it is finite at every pair of distinct positive inverse temperatures. This statement excludes the exact equilibrium target \(q=s\), which imposes no suppression constraint; taking the limit \(s\to q\) of (13) is not the same problem as setting \(s=q\).

## 7. Positive-temperature Gibbs exceptional set

Fix distinct real energies \(E_1<\cdots<E_n\) and \(\beta_b>0\), with \(\pi_i=e^{-\beta_bE_i}/Z(\beta_b)\). For any fixed \((r+1)\)-block partition, the positive nonbath inverse temperatures that balance every block number at most \(n-r-1\), including common multiplicities. Consequently the set of target temperatures at which unbounded exact acceleration is possible is finite, with the elementary bound

\[
\#\mathcal E_r\le S(n,r+1)(n-r-1),
\tag{14}
\]

where \(S(n,r+1)\) is the Stirling number of the second kind. This is a valid bound, not a claim of a sharp union count.

**Proof.** For each of any \(r\) blocks, balancing is equivalent to

\[
F_C(\beta)=\sum_i(\mathbf1_{i\in C}-\pi(C))e^{-\beta E_i}=0.
\]

These \(r\) coefficient vectors are independent. For distinct exponents, any nonzero exponential polynomial with \(d\) terms has at most \(d-1\) real zeros counted with multiplicity. This follows by induction: multiply by the exponential with the smallest exponent to obtain a nonzero constant plus \(d-1\) exponentials, differentiate, and apply Rolle's theorem with multiplicities.

It follows that a confluent evaluation matrix at total multiplicity \(m\le n\) has column rank \(m\): any square submatrix formed by \(m\) distinct exponents is nonsingular, as otherwise a nonzero \(m\)-term exponential polynomial would have \(m\) zeros. If \(r\) independent coefficient vectors share zeros with total multiplicity \(m\), then \(r\le n-m\). Thus common total multiplicity is at most \(n-r\). The bath temperature is already a common zero, leaving at most \(n-r-1\) nonbath ones. Union over the finitely many partitions proves (14). \(\square\)

For several Gibbs targets, one common balanced partition is needed; balancing each target with a different partition does not suffice. For a generic nonbath target inverse temperature, \(\Delta_r>0\), and the exact ratio is uniformly bounded over all generators, even while their slow subspaces vary.

### Nonempty exceptional example

Take \(E=(0,1,3)\), \(q=e^{-\beta_b}=3/4\), and

\[
s=e^{-\beta_t}=(-9+\sqrt{849})/24\in(0,1),\quad s\ne q.
\]

The equation \(qs(q+s)=1\) holds. It implies

\[
\frac{s}{1+s+s^3}=\frac{q}{1+q+q^3}=48/139.
\]

Therefore \(\pi=(64,48,27)/139\) and the target balance the partition \(\{1,3\}\mid\{2\}\). Formula (7) gives exact suppression and arbitrary finite spectral ratios. Thus the exceptional set is not asserted to be empty.

## 8. Fixed mean jump activity

Uniform scaling of a generator changes neither \(R_Q\) nor leakage, so all the frontiers above remain true when every generator is required to have a prescribed positive stationary mean jump activity, provided there is no simultaneous incompatible bound on individual rates.

For the partition construction (7), put

\[
T_{\mathcal C}=\sum_{C\in\mathcal C}\frac{\sum_{i\in C}\pi_i^2}{\pi(C)},\quad S_2=\sum_i\pi_i^2.
\]

The activity equals

\[
\mathcal A=b(1-T_{\mathcal C})+a(T_{\mathcal C}-S_2).
\tag{15}
\]

Because \(r+1\le n-1\), at least one block contains two states, hence \(B=1-T_{\mathcal C}>0\). With fixed activity \(\mathcal A_0\) and ratio \(R=b/a\), choose

\[
a=\frac{\mathcal A_0}{RB+D},\quad b=\frac{R\mathcal A_0}{RB+D},\quad D=T_{\mathcal C}-S_2\ge0.
\]

Then \(a\to0\) and \(b\to\mathcal A_0/B<\infty\) as \(R\to\infty\). The unbounded ratio is achieved by slowing the eliminated band, not by making the retained fast exponent arbitrarily large at fixed activity. This limitation must remain explicit in any physical interpretation.

## 9. Fixed-subspace side result and independent consistency check

For a prescribed \(r\)-dimensional mean-zero subspace \(S\), let \(P\) project onto constants plus \(S\). Unbounded ratios preserving this exact slow subspace are possible if and only if \(P\) is entrywise nonnegative in its Markov coordinates, equivalently if \(P\) is a conditional-average projection onto a partition.

Necessity follows independently of Section 3: at intermediate times with \(at\to0\) and \(bt\to\infty\), \(e^{-tH}\to P\) in operator norm. Every semigroup is positivity preserving, so the limit is. The classification of positive stochastic idempotents is classical [5]. In the reversible case, a positive self-adjoint stochastic idempotent has one rank-one averaging block per connected component: the finite irreducible maximum principle makes its eigenvalue 1 simple on each component, and idempotence makes all other eigenvalues zero. The invariant weights identify the average as the \(\pi\)-conditional average. Sufficiency is (7).

If the symmetric-coordinate projection \(\widetilde P=D_\pi^{1/2}PD_\pi^{-1/2}\) has a negative entry of magnitude \(\delta>0\), then positivity of the semigroup implies, for every \(t>0\),

\[
\delta\le\|e^{-t\widetilde H}-\widetilde P\|
\le\max(1-e^{-at},e^{-bt}).
\]

Optimizing at \(1-e^{-at}=e^{-bt}\) gives

\[
R_Q\le\frac{\log\delta}{\log(1-\delta)}.
\tag{16}
\]

This bound is valid but not generally sharp. For a fixed subspace, an isotropic two-band construction has kernel \(K_S(i,j)=\sum_{\alpha=1}^r f_\alpha(i)f_\alpha(j)\), \(\mu=\max_{i\ne j}[-K_S(i,j)]\ge1\). When \(\mu>1\), the all-positive-rate class allows exactly \(R<\mu/(\mu-1)\); the irreducible nonnegative-rate class also allows equality. For \(n=3,r=1\) it coincides with the full-model formula (11); in larger dimensions it is only the exact bound within that two-band family.


## 10. Preparation uncertainty and finite-time consequences

The partition discrepancy is stable under an explicitly measured preparation error. Fix the same equilibrium law and suppose each nominal nonstationary centered density \(g_j\) is replaced by a nonstationary \(\widehat g_j\) satisfying

\[
\|\widehat g_j-g_j\|_\pi\le\eta\|g_j\|_\pi,
\qquad 0\le\eta<1.
\]

Let \(\widehat\Delta_r\) be the discrepancy of the perturbed targets. Then

\[
|\widehat\Delta_r-\Delta_r|\le2\eta.
\tag{17}
\]

Indeed, if \(u=g/\|g\|\) and \(\widehat u=\widehat g/\|\widehat g\|\), splitting the difference with denominator \(\|g\|\) gives
\(\|u-\widehat u\|\le2\|g-\widehat g\|/\|g\|\le2\eta\).
Every conditional-average projection is a contraction. The norm difference for each target is therefore at most \(2\eta\); finite maxima and minima preserve this bound. Consequently, if \(\widehat\varepsilon(Q)\) denotes the actual relative leakage, then

\[
\widehat\varepsilon(Q)\ge\Delta_r-2\eta-K/R_Q.
\tag{18}
\]

In particular, exact cancellation of all perturbed targets forces
\(R_Q\le K/(\Delta_r-2\eta)\) whenever \(\Delta_r>2\eta\).
This statement fixes the stationary law; it does not cover uncertain equilibrium weights.

The spectral quantity also supplies a direct persistence bound in the specified \(L^2(\pi)\) distance. For a target with relative slow amplitude \(\varepsilon_j\), orthogonality of the two spectral bands yields

\[
\varepsilon_j e^{-at}
\le \frac{\|e^{tQ}g_j\|_\pi}{\|g_j\|_\pi}
\le\sqrt{\varepsilon_j^2e^{-2\lambda_1t}
 +(1-\varepsilon_j^2)e^{-2bt}},\qquad t\ge0.
\tag{19}
\]

The lower bound follows because every rate in the slow band is at most \(a\); the upper bound uses the smallest nonzero rate \(\lambda_1\) and the fast-band lower edge \(b\). Reversibility ensures that the evolving centered density is \(e^{tQ}g_j\). If at least one target is nonstationary, there is a nonstationary target for which \(\varepsilon_j=\varepsilon(Q)\), so the discrepancy bound constrains its entire normalized trajectory from below by
\((\Delta_r-K/R_Q)_+ e^{-at}\).
If all targets equal equilibrium, their unnormalized deviations remain identically zero and no normalized trajectory is asserted. These statements do not compare two different initial distances, and are not claims of universal finite-time Mpemba crossings.


## 11. Assumptions, retained limitations, and reproduction

The model permits every finite detailed-balance rate matrix with the prescribed positive equilibrium law. In Sections 1–10, a restriction to a prescribed reaction graph, a common Arrhenius prefactor, geometric barriers or bounds on individual rates changes the feasible set. Sections 12–18 address selected graph and resource restrictions explicitly. The necessary obstruction remains valid for any subclass, but the constructive attainability statements need not. Nonreversible generators, quantum dynamics and nonlinear chemical kinetics are outside the theorem.

For \(r>1\), the ratio is \(\lambda_{r+1}/\lambda_r\), between the fast-band lower edge and the slow-band upper edge. It is not the ratio to \(\lambda_1\) if the slow band itself has widely separated rates. All convergence statements fix \(n\) and \(\pi\); the explicit constant grows with dimension and with \(1/\pi_{\min}\). No continuum or thermodynamic-limit uniformity follows. Within Sections 1–10, the finite-ratio optimization is solved only for the three-state exact-cancellation subproblem. Later sections add a fixed sparse-graph leakage curve and a paired-graph resource frontier; the general unrestricted envelope still determines its limiting value and a sharp order, not a sharp universal constant.

The discrepancy is an explicit minimum over a finite set of partitions. For rational equilibrium and target probabilities, \(\Delta_r^2\) is rational and can be computed exactly by finite enumeration, including a decision whether it is zero; this gives no polynomial-time algorithm in the number of states. For arbitrary real-valued input, computability requires a specified representation and error model. Finite enumeration alone does not make exact equality decidable, and floating-point calculations do not certify \(\Delta_r=0\). A finite exceptional-temperature union bound is not a sharp count. Repeated energy levels can create blocks balanced at every temperature, so distinctness of the energies is an essential hypothesis of the finiteness result. The equilibrium target itself has zero density deviation and is excluded from normalized expressions.

Exact algebra checks identities in explicit examples. Floating-point checks cover only the listed instances and tolerances. Neither category replaces the proofs for arbitrary generators.


## 12. Fixed reaction graphs: a connected-partition frontier

Let \(G=(V,E)\) be a fixed connected simple undirected graph, with \(|V|=n\). A generator supported by \(G\) has zero off-diagonal rate outside \(E\). We distinguish the nonnegative supported class, required to be irreducible, from the strictly supported class, whose conductance is positive on every allowed edge. The stationary law \(\pi\), preparations, band size \(r\), and all normalizations remain those in Section 1. Put \(k=r+1\).

Call a partition connected if each induced graph \(G[C]\) is connected, allowing singleton blocks. Let \(\mathfrak P_{G,k}\) be all connected partitions into \(k\) blocks, and define
\[
 \Delta_{G,r}=\min_{\mathcal C\in\mathfrak P_{G,k}}
 \max_j\frac{\|C_{\mathcal C}g_j\|_\pi}{\|g_j\|_\pi}.
 \tag{20}
\]
The nonstationary-target and empty-family conventions of Section 1 apply. This finite set of partitions is nonempty: cut \(k-1\) edges of a spanning tree. Let \(d_{\max}\) be the maximum degree and set
\[
 K_G=\frac{(n-1)d_{\max}}{2\pi_{\min}}.
\]

**Theorem 12 (graph-constrained frontier).** In either supported class, for every \(R>1\),
\[
 \max\{0,\Delta_{G,r}-K_G/R\}
 \le F_G(R):=\inf_{Q:R_Q\ge R}\varepsilon(Q)
 \le\Delta_{G,r},\qquad
 \lim_{R\to\infty}F_G(R)=\Delta_{G,r}.
 \tag{21}
\]
The upper bound is an infimum assertion; it need not be attained at any finite irreducible generator. In particular, \(\Delta_{G,r}=0\) implies \(F_G(R)=0\) for every \(R>1\), but does not imply exact suppression is attainable.

**Proof.** Use the strong-edge graph from Section 2 with threshold \(\tau=(n-1)a/4\). Its components are connected in \(G\), and its weak-edge norm satisfies \(\|H_w\|\le2d_{\max}\tau/\pi_{\min}=K_Ga\). The identical min-max and equal-rank projection argument gives exactly \(k\) components and \(\|P-C\|\le K_G/R_Q\) whenever \(R_Q>K_G\). The argument of Section 4 now minimizes only over connected partitions; below this threshold the claimed lower bound is trivial.

For the converse, fix a minimizing connected partition. Give every internal allowed edge a positive conductance, defining an internal Laplacian \(A\) with kernel \(\operatorname{ran}C\) and minimum positive eigenvalue \(\gamma>0\). Give every cross-block allowed edge a positive conductance, defining \(B\). Since \(G\) is connected, \(H_t=tA+B\) is irreducible and strictly supported for every \(t>0\). On the \(k\)-dimensional kernel of \(A\), its Rayleigh quotient is at most \(\|B\|\), so \(a_t\le\|B\|\). Since \(B\succeq0\), min-max gives \(b_t\ge t\gamma\). For \(t\gamma>\|B\|\), the slow projection is unambiguous and the same rank argument gives
\[
 \|P_t-C\|\le\frac{\|B\|}{t\gamma},\quad
 R_{Q_t}\ge\frac{t\gamma}{\|B\|},\quad
 \varepsilon(Q_t)\le\Delta_{G,r}+\frac{\|B\|}{t\gamma}.
 \tag{22}
\]
Taking \(t\to\infty\) for each fixed requested \(R\) proves the upper bound. \(\square\)

The construction gives a prescribed additive leakage tolerance above the partition optimum of (22), with error \(\eta>0\) and ratio threshold \(R\) by taking \(t\ge(\|B\|/\gamma)\max\{R,1/\eta\}\), with a strict inequality if needed to open the band gap. It does not enforce exact cancellation. Connected partitions, rather than arbitrary partitions, are the topology-dependent data of this asymptotic optimization.

### A smallest exact-versus-approximate obstruction

Take the path \(1-2-3\), uniform \(\pi\), and a nonzero target deviation proportional to \(g=(1,-1,0)\). For example, \(p=\pi+\delta(1,-1,0)\), \(0<\delta<1/3\), is strictly positive. The partition \(\{1,2\}\mid\{3\}\) is connected and balanced, so \(\Delta_{G,1}=0\). If the two positive conductances are \(x,y\), then \((Hg)_3=3y\ne0\). Thus \(g\) is never an eigenvector. In dimension three, cancellation of the sole slow mode would force \(g\) to be a fast eigenvector. Exact suppression is impossible for every irreducible supported generator, although the infimum of leakage is zero at every requested lower spectral ratio.

## 13. Exact suppression for complete preparation families

Write \(W=\operatorname{span}\{g_j\}\). We now assume
\[
 \dim W=n-k. \tag{23}
\]
This is the complete-family condition: the independent preparations fill the proposed fast subspace. It is a mathematical rank condition and does not assert that a single Gibbs-temperature family has this rank. For a partition \(\mathcal C\), let \(m_C=\pi(C)\) and \(\alpha_i^C=\pi_i/m_C\).

For two different blocks \(C,D\), call the pair transport-compatible when there is a nonnegative matrix \(M^{CD}\), supported on allowed \(G\)-edges from \(C\) to \(D\), with
\[
 \sum_{j\in D}M^{CD}_{ij}=\alpha_i^C,
 \qquad \sum_{i\in C}M^{CD}_{ij}=\alpha_j^D.
 \tag{24}
\]
Equivalently, the classical weighted Hall condition is
\[
 \sum_{i\in S}\alpha_i^C\le
 \sum_{j\in N_D(S)}\alpha_j^D
 \quad\hbox{for every }S\subseteq C. \tag{25}
\]
Indeed, apply finite max-flow/min-cut to source-to-left capacities \(\alpha_i^C\), allowed left-to-right edges, and right-to-sink capacities \(\alpha_j^D\). A flow of total one has exactly the required margins. A cut associated with \(S\) has sufficient capacity precisely when (25) holds. This transportation criterion is classical [14]; the result below uses it to classify a dynamical cancellation requirement.

The compatibility graph has blocks as its vertices and compatible pairs as its edges.

**Theorem 13 (complete-family exact-attainability criterion).** Under (23), the following are equivalent for the nonnegative supported irreducible class:

1. There are generators \(Q_\ell\) with exact simultaneous suppression of the first \(k-1\) nonconstant modes and \(R_{Q_\ell}\to\infty\).
2. There is a connected \(k\)-block partition \(\mathcal C\) such that \(W=\ker C_{\mathcal C}\), and its compatibility graph is connected.

For the strictly supported class, condition 2 is replaced by the same connected balanced partition together with the following condition: every block pair having any allowed cross-edge admits a matrix (24) that is positive on **every** allowed edge of that pair. In either case the partition, if it exists, is unique.

**Proof of necessity.** Exact suppression means \(W\subseteq\ker P_\ell\). Both spaces have dimension \(n-k\), hence \(P_\ell=P_{W^\perp}\) is one fixed projection. Theorem 12 supplies connected partition projections \(C_\ell\) with \(\|P_\ell-C_\ell\|\to0\). There are finitely many partitions; a subsequence has one constant \(C\), forcing \(P_{W^\perp}=C\). Thus \(W=\ker C\).

Each \(H_\ell\) commutes with its spectral projection \(C\). A function constant on blocks is therefore mapped to a function constant on blocks. Applying this to the indicator of a block \(D\) proves that the total rate \(q_{iD}=\sum_{j\in D}q_{ij}\) is independent of \(i\in C\); write it \(\bar q_{CD}\). This is the classical strong-lumpability condition [13]. Detailed balance gives
\[
 t_{CD}:=m_C\bar q_{CD}=m_D\bar q_{DC}
 =\sum_{i\in C,j\in D}c_{ij}.
\]
Whenever \(t_{CD}>0\), the normalized matrix \(M_{ij}=c_{ij}/t_{CD}\) satisfies (24). The positive quotient graph is connected because the original chain is irreducible. Hence the compatibility graph is connected. In the strictly supported class, every allowed cross-edge is positive, giving full support for each such pair. Uniqueness follows because equality of conditional-average projections identifies the same block-constant function space, whose coordinate equality classes are exactly its blocks.

**Proof of sufficiency.** Choose a connected spanning subgraph of the compatible quotient and positive totals \(t_{CD}\), with one feasible matrix (24) on each chosen pair. Set cross-edge conductances to \(t_{CD}M_{ij}^{CD}\). The resulting cross Laplacian \(B\) preserves block-constant functions, and by self-adjointness also \(W\). Its quotient is irreducible, with largest nonzero rate \(a_B>0\). Give each internal graph positive conductances, with internal Laplacian \(A\) and gap \(\gamma>0\) on \(W\). Then \(H_s=sA+B\) is irreducible, commutes with \(C\), has largest slow rate \(a_B\), and smallest fast rate at least \(s\gamma\). For \(s\gamma>a_B\), \(C\) is exactly its slow projection and every preparation is exactly suppressed. The ratio diverges. For the strictly supported class, use every block pair with an allowed edge and choose its full-support coupling; internal edges were already all positive. \(\square\)

### Full-support margin test

For completeness, a full-support matrix in (24) exists precisely when (25) holds and every equality case \(S\subseteq C\) has no allowed edge from \(C\setminus S\) into \(N_D(S)\). The latter condition is essential; strict inequalities for all proper subsets are not necessary when the bipartite support has several components.

Necessity follows by summing positive entries into \(N_D(S)\). For sufficiency, put a common small \(\epsilon>0\) on every allowed edge, then subtract these edge contributions from both margin vectors. The residual Hall slack for \(S\) is its original slack minus \(\epsilon\) times the number of edges from \(C\setminus S\) into \(N_D(S)\). Zero slacks remain zero by the equality condition; all finitely many positive slacks and all margins remain nonnegative for sufficiently small \(\epsilon\). Apply nonnegative weighted Hall to the residual problem and add back \(\epsilon\). This is a finite full-support transportation fact, consistent with the prior full-support criterion [15], not a new flow theorem.

### A topology-wide no-go statement on trees

**Corollary 13.1.** On any fixed tree, for \(2\le k\le n-1\) and any fixed preparation family satisfying (23), unbounded spectral ratios with exact simultaneous suppression are impossible.

**Proof.** Suppose a partition from Theorem 13 exists. Two connected induced blocks in a tree have at most one edge between them; two cross-edges and paths inside the two blocks would produce a cycle. A transport plan across one edge can have positive prescribed margins at all vertices of both blocks only if both blocks are singletons. Since \(k<n\), there is a nonsingleton block, which is therefore isolated in the compatibility graph. Since \(k\ge2\), the compatibility graph is disconnected, a contradiction. \(\square\)

The rank condition cannot be omitted. The corollary is not a claim that trees never exhibit a strong Mpemba effect, nor that exact cancellation at a finite ratio is universally forbidden. It excludes arbitrarily large separation for one fixed family that spans the full fast subspace. In contrast, for any connected partition of a tree, sufficiently small positive preparations spanning \(\ker C\) have \(\Delta_{G,r}=0\); their leakage infimum is zero, while exact suppression cannot be attained at any generator with that particular projection.

## 14. Absolute speed at a fixed stationary activity

Stationary mean jump activity is \(\mathcal A(Q)=\sum_i\pi_i(-q_{ii})=2\sum_{e\in E}c_e\). For a connected block graph \(G[C]\), define the unit-gap activity cost
\[
 \Gamma_C=\min\left\{2\sum_{e\subset C}c_e:
 H_C\succeq I-\Pi_C\text{ on }L^2(\pi|_C),\ c_e\ge0\right\},
 \quad \Gamma_{\mathcal C}=\sum_{C\in\mathcal C}\Gamma_C. \tag{26}
\]
A singleton has cost zero. Here \(\Pi_C\) is conditional averaging, the weights are the original unnormalized \(\pi_i\), and the inequality means gap at least one on block-mean-zero functions. The minimum exists: feasibility follows by scaling any connected internal Laplacian, and a bounded objective bounds every conductance. It is positive for every nonsingleton block. These are classical fastest-mixing semidefinite programs [10,11], expressed in stationary-activity units.

**Theorem 14 (exact large-ratio absolute-speed ceiling).** Fix a connected partition admitted by Theorem 13 and a complete family with \(W=\ker C\). Fix \(\mathcal A_0>0\). Over exactly suppressing irreducible supported generators of this activity, let \(B(R)\) be the supremum of their smallest fast rate \(b\) subject to \(R_Q\ge R\). Then
\[
 \lim_{R\to\infty}B(R)=\frac{\mathcal A_0}{\Gamma_{\mathcal C}},
 \qquad
 B(R)\le\frac{\mathcal A_0}{\Gamma_{\mathcal C}(1-2/R)}
 \quad(R>2). \tag{27}
\]
The same holds in the strictly supported class when its stronger compatibility condition is satisfied. Thus an unbounded ratio has a finite and graph-dependent absolute fast-rate ceiling.

**Proof.** Exact suppression and completeness force the slow projection to equal \(C\). Split \(H=H_{\rm int}+H_{\rm cross}\). Both terms preserve \(C\) and its orthogonal complement, since the cross term satisfies the lumpability condition. The quotient of \(H_{\rm cross}\) has nonzero eigenvalues bounded by \(a\). In \(L^2(m)\), it is bounded above by \(a(I-\Pi_m)\), so its exit rate at block \(C\) is at most \(a(1-m_C)\le a\). Every state of that block has the same cross-block exit rate. Consequently \(\|H_{\rm cross}\|\le2a\). For \(f\in W\),
\[
 \langle f,H_{\rm int}f\rangle\ge(b-2a)\|f\|^2.
\]
For \(R_Q>2\), (26) therefore gives
\[
 \mathcal A_0\ge\mathcal A(H_{\rm int})
 \ge\Gamma_{\mathcal C}(b-2a)
 \ge\Gamma_{\mathcal C}b(1-2/R).
\]

For attainment of the limiting ceiling, choose unit-gap internal optimizers in every nonsingleton block, forming \(A\), and a compatible cross term \(B\) as in Theorem 13. The internal total activity is \(\Gamma_{\mathcal C}\) and its least rate on \(W\) is one; otherwise simultaneous scaling down would lower the minimum. For \(H_t=A+tB\), the slow rates vanish linearly in \(t\), the fast minimum tends to one, and exact suppression holds for all sufficiently small \(t>0\). Multiply by \(\mathcal A_0/(\Gamma_{\mathcal C}+t\mathcal A(B))\). The fast rate tends to the right side of (27), and the ratio diverges. To require every internal allowed edge positive, add arbitrarily small positive internal conductances before taking the limit. This preserves invariance. Let the internal perturbation and the cross scale tend to zero together; their activity costs vanish, their internal least rate tends to one, and the ratio diverges, giving the same limit. \(\square\)

For complete internal graphs, \(\Gamma_C=m_C-\sum_{i\in C}\pi_i^2/m_C\). The generator \(I-\Pi_C\) attains this cost. Conversely, in symmetric coordinates the constraint is \(\widetilde H\succeq I-vv^T/m_C\), and activity is \(\operatorname{tr}(D_{\pi|_C}\widetilde H)\). Positive definiteness of \(D_{\pi|_C}\) proves the lower bound. Equality uniquely fixes this complete-graph generator. Every connected noncomplete internal graph has a strictly larger cost, since it cannot realize all of its positive off-diagonal conductances.

## 15. A full finite-ratio resource frontier on paired networks

Let \(H\) be an arbitrary connected simple graph on \(m\ge2\) vertices. Take two copies, labelled \(+\) and \(-\), and add only the matching cross-edges \((+,i)(-,i)\). Fix a strictly positive probability vector \(\alpha\), and set \(\pi_{\pm,i}=\alpha_i/2\). All internal conductances are allowed to differ between the two copies; no symmetry of the kinetics is assumed. Write \(\Gamma(H,\alpha)\) for the unit-gap minimum activity (26) on one normalized copy.

The preparations are any finite positive family whose centered densities span
\[
 W=\left\{f:\sum_i\alpha_i f_{+,i}=0,
                   \ \sum_i\alpha_i f_{-,i}=0\right\}.
 \tag{28}
\]
Such families exist: within each copy, use sufficiently small transfers of probability between a fixed reference vertex and every other vertex. They keep the two copy masses at \(1/2\), and yield \(2m-2\) independent deviations.

**Theorem 15 (exact three-resource frontier).** Among all irreducible reversible generators supported by this paired graph that exactly suppress the sole slow mode for this family, prescribe slow rate \(a>0\) and require every fast rate to be at least \(b>a\). The minimum stationary activity is exactly
\[
 \boxed{\quad \mathcal A_{\min}(a,b)
       =\frac a2+\Gamma(H,\alpha)b.\quad} \tag{29}
\]
It is attained in the nonnegative supported class. For the strictly supported class it is the infimum, attained whenever a unit-gap internal optimizer uses all internal allowed edges. For an activity budget \(\mathcal A_0\), the sharp supremum of the fast rate at a fixed slow rate is
\[
 b_{\max}(a)=\frac{\mathcal A_0-a/2}{\Gamma(H,\alpha)}
\]
when this number exceeds \(a\); the boundary is attained under the same support convention. At a fixed exact ratio \(\rho>1\), the sharp upper boundary (with the same attainment convention) is
\[
 a_* =\frac{\mathcal A_0}{\Gamma(H,\alpha)\rho+1/2},
 \qquad
 b_* =\frac{\mathcal A_0}{\Gamma(H,\alpha)+1/(2\rho)}.
 \tag{30}
\]

**Proof.** Completeness fixes the slow space to copy-constant functions. The only cross-edge leaving vertex \((+,i)\) is its matching edge. Invariance of the slow space forces all its rates to equal one number \(h\); detailed balance and equal counterpart masses give the same rate in the reverse direction. The quotient rates are \(h,h\), so \(a=2h\), and cross activity is exactly \(h=a/2\).

Let \(L_+,L_-\) be the two internal backward Laplacians, reversible for \(\alpha\), and \(K=(L_++L_-)/2\). For any \(f\perp1\) in \(L^2(\alpha)\), the vector \((f,f)\) belongs to \(W\), its cross-edge energy is zero, and its Rayleigh quotient is that of \(K\). Thus the fast lower bound forces \(K\succeq b(I-\Pi_\alpha)\). The actual internal activity is the average of the two internal activities, exactly the activity of \(K\), and is at least \(\Gamma(H,\alpha)b\). This proves the lower bound for unrestricted, possibly asymmetric kinetics.

Choose a unit-gap optimizer \(K_*\), use \(bK_*\) on both copies, and set every matching rate to \(h=a/2\). In the symmetric and antisymmetric copy coordinates, the spectra are respectively those of \(bK_*\) and \(bK_*+aI\). Hence the full spectrum consists of \(0,a\), rates \(b\lambda_\ell(K_*)\), and rates \(b\lambda_\ell(K_*)+a\), \(\ell\ge1\). It has the stipulated slow space and fast minimum exactly \(b\), with activity (29). Approximate internal minimizers of full support give the strict-class assertion. Equations (30) follow by setting \(b=\rho a\). \(\square\)

This is a restriction-to-preparations result. The complete family is essential to the necessity proof. The formula does not claim the same optimum for a single arbitrary thermal target or for nonlinear, nonreversible, or time-dependent dynamics.

### Paths, complete graphs, and a growing topology penalty

The following path calculation is a self-contained derivation of a classical fastest-mixing value [10, Section 5.2] in the present normalization; the path optimization itself is not claimed as new. Label a path by \(i=1,\ldots,m\), let \(\bar i=\sum_i\alpha_i i\), and put
\[
 c_e^*=\sum_{i\le e}\alpha_i(\bar i-i)
       =\sum_{i\le e<j}\alpha_i\alpha_j(j-i)>0,
 \quad e=1,\ldots,m-1. \tag{31}
\]
The right-hand expression makes positivity explicit. For every \(f\),
\[
 \operatorname{Var}_\alpha(f)
 =\sum_{i<j}\alpha_i\alpha_j(f_j-f_i)^2
 \le\sum_{i<j}\alpha_i\alpha_j(j-i)
       \sum_{e=i}^{j-1}(f_{e+1}-f_e)^2
 =\sum_e c_e^*(f_{e+1}-f_e)^2.
\]
Equality holds for \(f_i=i\), so the gap is one. Conversely, testing the unit-gap constraint on \(f_i=i\) gives \(\sum_ec_e\ge\operatorname{Var}_\alpha(i)\). Therefore
\[
 \Gamma(P_m,\alpha)=2\operatorname{Var}_\alpha(i). \tag{32}
\]
For uniform \(\alpha\), this is \((m^2-1)/6\). On the complete graph the value is \(1-\sum_i\alpha_i^2\), as proved after Theorem 14. Thus paired uniform paths and paired uniform complete graphs, with the same matching structure, activity budget, slow rate, and complete preparation constraint, have absolute fast-rate ceiling ratio
\[
 \frac{b_{\max}^{\rm complete}(a)}{b_{\max}^{\rm path}(a)}
 =\frac{m(m+1)}6 \tag{33}
\]
whenever both operate in the stated \(b>a\) regime. The same ratio holds for their limiting ceilings as the spectral ratio grows. It is one for \(m=2\), and grows quadratically. This compares the two specified graph families; it is not a claim that they extremize all topologies.

## 16. What is strengthened, and what remains outside the result

Sections 12–18 retain every theorem and correct boundary in Sections 1–11 and add fixed-graph questions that the preceding manuscript explicitly left open. The graph frontier replaces arbitrary partitions by connected ones. Its zero infimum is deliberately separated from exact attainability. Under an explicit full-rank preparation assumption, the latter admits a complete graph-and-mass criterion and a tree obstruction. An activity-constrained variational formula gives the absolute fast-rate ceiling, and the paired-network theorem solves the entire finite-ratio activity frontier for arbitrary internal graph and positive equilibrium weights.

Connected-component metastability, strong lumpability, weighted Hall transportation, fastest-mixing optimization, and convex symmetry reductions are established tools. Their use here is not evidence of independent invention. The candidate scientific increment is the all-allowed-kinetics optimization under a fixed simultaneous preparation constraint, including the exact-versus-infimum distinction and the resource identities (27)–(30). A literature comparison must decide whether these combinations are already implied by a directly matching predecessor; algebraic or numerical verification alone cannot settle that question.

The earlier results in Sections 12–18 leave incomplete preparation families on cyclic graphs unresolved outside the tree setting of Section 17. Section 19 of the present continuation resolves that exact classification for one slow mode on every graph; several slow modes remain outside its scope. Section 21 gives a single genuine Gibbs example with a sharp limiting activity ceiling and a sharp leading barrier-span cost, without solving the general finite-ratio thermal optimization problem. General finite-ratio \(F_G(R)\) remains open. The optimal \(K_G\), growing-dimension uniform leakage bounds, uncertainty in equilibrium probabilities, fixed bounded Arrhenius barrier ranges, nonlinear reactions, nonreversible dynamics, and physical implementations remain outside the conclusions. Infinite ratio still does not mean infinite absolute speed. No statement concerns the earliest finite-time thermal-trajectory crossover.


## 17. Every preparation family on a tree: an exact positive-cone test

The complete-family condition in Section 13 can be removed when there is one slow nonconstant mode and the allowed graph is a tree. This section assumes \(n\ge3\), \(r=1\), and an arbitrary finite family of probability preparations. Put
\[
 \delta_j(i)=p^{(j)}_i-\pi_i,
 \qquad \delta_j(S)=\sum_{i\in S}\delta_j(i).
\]
These are probability differences, not unweighted sums of the density deviations \(g_j\).

Cut an edge \(e\) of the tree into components \(C_+\) and \(C_-\). Root both components at the endpoint of the removed edge and orient every remaining edge away from its root. For each such internal edge \(h\), let \(S_h\) be its descendant subtree. Let \(\sigma_h=1\) in \(C_+\) and \(\sigma_h=-1\) in \(C_-\). Define the finite matrix
\[
 A^{(e)}_{jh}=\sigma_h\delta_j(S_h),
 \qquad h\in E\setminus\{e\}. \tag{34}
\]

**Theorem 17 (arbitrary-family tree criterion).** There is a sequence of reversible irreducible generators on the fixed tree, with exact simultaneous cancellation of their first nonconstant mode for every specified preparation and \(\lambda_2/\lambda_1\to\infty\), if and only if some edge cut \(e\) satisfies both
\[
 \delta_j(C_+)=0\quad\text{for every }j,
 \qquad
 A^{(e)}d=0\quad\text{for some }d\in(0,\infty)^{n-2}.
 \tag{35}
\]
The necessary and sufficient conditions use only the tree, the fixed equilibrium law, and the fixed preparations. Every irreducible generator on a tree is already positive on every allowed edge, so there is no additional support distinction here.

**Necessity.** By Theorem 12, along a sequence with divergent ratio, the slow projections approach conditional averaging on connected two-block partitions. Every such partition of a tree is a cut at one edge. There are only \(n-1\) choices, so pass to a subsequence with one fixed cut. Let \(f_\ell\) be its unit, mean-zero slow eigenvector, choosing the sign so that it converges to the unit block-constant vector positive on \(C_+\). The projection convergence implies this vector convergence: apply the rank-one mean-zero projections to the fixed unit block-constant vector and normalize. Exact orthogonality \(\sum_i\delta_j(i)f_\ell(i)=0\) and the limit give \(\delta_j(C_+)=0\), since the limiting two block values differ and \(\delta_j(V)=0\).

For all sufficiently large indices, \(f_\ell\) is strictly positive on \(C_+\) and strictly negative on \(C_-\), because the state space is finite and the limiting block values are nonzero. Sum the eigenvalue equation over \(S_h\). All internal edge terms cancel, leaving the tree-cut flux identity
\[
 c_h\bigl(f_\ell(\mathrm{child})-f_\ell(\mathrm{parent})\bigr)
 =\lambda_1\sum_{i\in S_h}\pi_i f_\ell(i). \tag{36}
\]
The right side has sign \(\sigma_h\); \(c_h,\lambda_1>0\). Thus
\(d_h=\sigma_h[f_\ell(\mathrm{child})-f_\ell(\mathrm{parent})]>0\).
On each rooted component, telescoping the values of \(f_\ell\) gives
\[
 \sum_i\delta_j(i)f_\ell(i)
 =\sum_{C=C_+,C_-}f_\ell(\mathrm{root}_C)\delta_j(C)
  +\sum_{h\ne e}\delta_j(S_h)
       [f_\ell(\mathrm{child})-f_\ell(\mathrm{parent})].
\]
The root terms vanish by the exact balance already obtained. The remaining expression is \((A^{(e)}d)_j\), proving (35).

**Sufficiency and explicit construction.** Put \(m_\pm=\pi(C_\pm)\), and let \(f_0\) take values \(1/m_+\) and \(-1/m_-\) on the respective blocks. Set \(u=0\) at both roots and assign internal differences
\(u(\mathrm{child})-u(\mathrm{parent})=\sigma_h d_h\).
The tree makes this assignment unique. Define
\[
 f_\epsilon=f_0+\epsilon\bigl(u-\langle1,u\rangle_\pi\bigr),\qquad \epsilon>0.
 \tag{37}
\]
It is mean zero. Telescoping, balance, and (35) give \(\sum_i\delta_j(i)f_\epsilon(i)=0\) for every \(j\), exactly for every \(\epsilon\). For sufficiently small positive \(\epsilon\), it has sign \(+\) on \(C_+\) and sign \(-\) on \(C_-\). Define the conductances by
\[
 c_h(\epsilon)=
 \frac{\sum_{i\in S_h}\pi_i f_\epsilon(i)}
      {f_\epsilon(\mathrm{child})-f_\epsilon(\mathrm{parent})}
 \quad(h\ne e),
\qquad
 c_e(\epsilon)=
 \frac{\sum_{i\in C_+}\pi_i f_\epsilon(i)}
      {f_\epsilon(\mathrm{root}_+)-f_\epsilon(\mathrm{root}_-)}.
 \tag{38}
\]
All conductances are positive. The denominator on the cut is the fixed positive number \(1/m_++1/m_-\), since both root values of \(u\) were zero. The internal conductances are of order \(1/\epsilon\), with positive leading constants \(\pi(S_h)/(m_{\sigma_h}d_h)\); the cut conductance tends to \(m_+m_->0\).

Every edge satisfies the cut identity (36) with rate one by definition. Subtracting the child-subtree identities from a parent-subtree identity, and using the total mean-zero identity at the root, proves the eigenvalue equation \(H_\epsilon f_\epsilon=f_\epsilon\) at every vertex. Removing the cut leaves two connected components whose internal positive eigenvalues grow at least as a positive constant times \(1/\epsilon\). Min-max and \(H_\epsilon\succeq H_{\rm int,\epsilon}\) give \(\lambda_2(H_\epsilon)\to\infty\). The full tree is irreducible, so its only zero eigenvalue is constant. The nonconstant vector \(f_\epsilon\) has eigenvalue one, while all eigenvalues from the second nonzero onward eventually exceed one. It is therefore the first nonconstant eigenvector, with \(\lambda_1=1\). Exact orthogonality and divergent ratio follow. \(\square\)

The edge-flux inverse eigenvector construction is classical; the recent inverse-Fiedler study [16] is a direct antecedent. The criterion (35) combines its positivity with the fixed-family orthogonality requirement and the two-block large-gap limit. It is not claimed as a new inverse-Fiedler construction.

### Effective decision and a single-preparation corollary

The strict cone test can be written as the linear feasibility problem \(A^{(e)}d=0\), \(d_h\ge1\): a strictly positive solution can always be scaled to meet these inequalities. Thus rational probability data give a finite rational linear-programming decision for each of the \(n-1\) cuts. This does not require solving a nonconvex rate optimization. Equivalently, the classical Stiemke alternative supplies an infeasibility certificate \(y\) with \((A^{(e)})^Ty\ge0\) and \((A^{(e)})^Ty\ne0\).

Here is the finite-cone argument for that alternative. Write \(A=A^{(e)}\) and let \(K=\{Au:u\ge0\}\), a closed finitely generated convex cone. A vector \(d\ge1\) with \(Ad=0\) exists exactly when \(-A1\in K\). If it does not exist, separation of a point from a closed convex cone gives \(y\) with \(y^Tz\ge0\) for every \(z\in K\) and \(y^T(-A1)<0\). Thus \(A^Ty\ge0\), and the sum of its entries is positive. Conversely, such a \(y\) has \(y^TAd>0\) for every \(d>0\), ruling out a positive null vector. This supplies an explicit dual certificate; no new theorem of alternatives is claimed.

For one non-equilibrium preparation, the test reduces to a balanced cut for which the signed internal subtree discrepancies contain both a strictly positive and a strictly negative entry. All entries zero would force the whole preparation to equal equilibrium: terminal-subtree differences recover every vertex difference, and block balance fixes the roots. For multiple preparations, separate positive and negative entries in each row are not sufficient; one common positive vector must solve every row simultaneously.

### Positive-temperature Gibbs preparations and the smallest possible tree

For distinct fixed energies and a fixed positive bath temperature, each tree-cut balance is an exponential-polynomial equation. Section 7 with \(r=1\) bounds its nonbath positive-temperature roots by \(n-2\). Hence the temperatures permitting unbounded exact suppression on a tree form a subset of at most \((n-1)(n-2)\) points, further filtered by (35). This is a finite union bound, not a sharp count.

No three-state tree admits such a non-equilibrium preparation: it has one internal edge after a cut, so the strictly positive null-vector condition forces its sole discrepancy to vanish, and then block balance forces equilibrium. Four states suffice even with distinct energies and finite positive bath and target temperatures.

For an explicit four-state example, index vertices by their energies \(E=(0,1,2,3)\). Take bath inverse temperature \(\beta_b=\log2\), so \(\pi=(8,4,2,1)/15\). Let
\[
 s=(\sqrt{41}-3)/4\in(1/2,1),\qquad
 \beta_t=-\log s>0,\qquad p_i=s^{E_i}/Z(s).
 \tag{39}
\]
Use the star centred at the energy-two state, with leaves of energies zero, one, and three. Since \((2s-1)(2s^2+3s-4)=4s^3+4s^2-11s+4=0\),
\[
 p_{E=1}=\frac{s}{1+s+s^2+s^3}=\frac4{15}=\pi_{E=1}.
\]
Cut the edge to the energy-one leaf. In the other block the two internal descendant sets are the energy-zero and energy-three leaves. Their probability discrepancies have opposite signs: \(p_0-\pi_0<0\) and \(p_3-\pi_3>0\). One way to see this is that for \(s>1/2\), the Gibbs likelihood ratio \(p_i/\pi_i\) strictly increases with energy and equals one at energy one. Choose the positive edge-difference weights \(d_0=p_3-\pi_3\), \(d_3=\pi_0-p_0\). They solve the single equation in (35). Equations (37)–(38) construct strictly positive rates on this one fixed tree with exact suppression of this one fixed thermal preparation and arbitrarily large spectral ratio.

Uniform rate scaling can impose any prescribed positive activity without changing this conclusion about ratios and cancellation. The resulting absolute fast rate stays bounded; no infinite physical cooling speed is claimed. This example is a thermal mode-cancellation statement for one preparation, not by itself a comparison of two initially ordered distances or a finite-time Mpemba crossing.


## 18. An exact leakage curve for a fixed three-state Gibbs network

For the original Gibbs data in Section 5, fix the sparse graph with edges \(\{1,2\}\) and \(\{1,3\}\). It is a tree, and its two allowed conductances are positive. Uniform time rescaling leaves leakage and the spectral ratio unchanged, so every allowed generator is represented uniquely by
\(c_{12}=1,c_{13}=t>0\). The two connected two-block partitions give
\(\Delta_{G,1}=\sqrt7/5\).

In the orthonormal basis \(f_0,h\) of Section 5, its mean-zero Laplacian is
\[
 M(t)=\begin{pmatrix}
 49/10&7\sqrt{14}/20\\
 7\sqrt{14}/20&35t/4+7/20
 \end{pmatrix}.
\]
Let \(D(t)=\sqrt{25t^2-26t+9}>0\). The positive decay rates and their ratio are
\[
 \lambda_\pm=\frac78(5t+3\pm D(t)),\qquad
 R(t)=\frac{5t+3+D(t)}{5t+3-D(t)}.
 \tag{40}
\]
The normalized target has basis coordinates \((\sqrt7/5,3\sqrt2/5)\). Since its slow projector is \((\lambda_+I-M)/(\lambda_+-\lambda_-)\), its squared leakage is
\[
 e(t)=\frac12-\frac{11t+1}{10D(t)}. \tag{41}
\]
The identity \(25D(t)^2-(11t+1)^2=56(3t-2)^2\) proves its unique zero at \(t=2/3\), where \(R(t)=12/7\).

**Theorem 18 (full sparse-graph leakage frontier).** Optimizing over every supported irreducible reversible generator on this graph gives
\[
 \boxed{
 F_G(R)=
 \begin{cases}
 0,&1<R\le12/7,\\[1mm]
 \displaystyle\sqrt{\frac{28R-47-\sqrt{49R^2-112R+49}}{75(R-1)}},
 &R>12/7.
 \end{cases}}
 \tag{42}
\]
For every finite \(R\) the optimum is attained. For \(R>12/7\), the unique optimal conductance ratio is
\[
 t_+(R)=\frac{7R^2-R+7+(R+1)\sqrt{7(7R^2-16R+7)}}{25R}.
 \tag{43}
\]
Uniqueness is modulo the uniform time rescaling removed above. This theorem concerns this fixed graph and the fixed Gibbs pair; it does not give the unrestricted complete-graph curve.

**Proof.** For \(R\le12/7\), the actual generator with \(t=2/3\) is feasible and has zero leakage. The threshold is a lower bound on its ratio, not an assertion that every smaller ratio is itself realizable. From (40),
\[
 \frac{R(t)}{(R(t)+1)^2}=\frac{14t}{(5t+3)^2},\qquad
 e'(t)=\frac{28(3t-2)}{5D(t)^3}. \tag{44}
\]
The ratio decreases until \(t=3/5\) and increases thereafter; its minimum is \((8+\sqrt{15})/7\). For \(R>12/7\), the feasible set is
\((0,t_-(R)]\cup[t_+(R),\infty)\), with
\(t_-<3/5<2/3<t_+\). The leakage derivative shows that only the two finite endpoints can minimize it. At either endpoint, put \(z=(R-1)/(R+1)>0\). Then \(D(t)=z(5t+3)\), and the ratio \((11t+1)/(5t+3)\) strictly increases with \(t\), with derivative \(28/(5t+3)^2\). Therefore \(e(t_+)<e(t_-)\), selecting the larger endpoint globally. Solving (44) yields (43).

To obtain (42) without an unexplained radical substitution, put \(v=R/(R+1)^2\) and \(x=t_+/(5t_++3)\). Equation (44) becomes \(14x(1-5x)/3=v\), so
\[
 x=\frac{1+\sqrt{1-30v/7}}{10},\qquad
 \frac{11t_++1}{5t_++3}=\frac{19+14\sqrt{1-30v/7}}{15}.
\]
Substitute this in (41), use \(D=z(5t+3)\), and use
\(\sqrt{1-30v/7}=\sqrt{7R^2-16R+7}/[\sqrt7(R+1)]\).
The result is exactly the squared expression in (42). All radicals and denominators are positive in the indicated regime. \(\square\)

The exact curve strengthens the inherited order-of-error example to a sharp constant for this sparse network:
\[
 \lim_{R\to\infty}R\left(\frac{\sqrt7}{5}-F_G(R)\right)
 =\frac3{5\sqrt7}. \tag{45}
\]
For example, expanding the explicitly positive square root gives
\(F_G(R)^2=7/25-6/(25R)+O(R^{-2})\), which proves (45). At the zero-leakage endpoint, its right-hand onset is
\[
 F_G(R)=\frac{7\sqrt{14}}{10}(R-12/7)
          +O((R-12/7)^2),\qquad R\downarrow12/7.
\]
Both statements are consequences of the closed formula. They do not change the need to specify a time resource before comparing absolute speeds.

## 19. Exact cancellation on every fixed graph

### 19.1. Exact problem and the two support conventions

Let $G=(V,E)$ be a finite connected simple undirected graph, $n=|V|\ge3$. Fix positive probabilities $\pi_i$, with sum one, and finitely many probability preparations $p^{(j)}$. Write

\[
 \delta_j(i)=p^{(j)}_i-\pi_i,
 \qquad D=\operatorname{diag}(\pi_i).
\]

A conductance vector $c=(c_e)_{e\in E}\ge0$ defines the reversible backward Laplacian

\[
 (H_cf)_i=\pi_i^{-1}\sum_{\{i,k\}\in E}c_{ik}(f_i-f_k).
\]

The **nonnegative supported convention** requires the positive-conductance support to be connected. The **strict supported convention** requires $c_e>0$ for every allowed edge. Its eigenvalues in $L^2(\pi)$ are

\[
 0=\lambda_0<\lambda_1\le\lambda_2\le\cdots.
\]

The question is whether there exists a sequence $c^{(l)}$ in the chosen convention with $\lambda_2/\lambda_1\to\infty$, such that the unique first nonconstant eigenvector, eventually defined by this strict gap, satisfies

\[
 \delta_j^T f^{(l)}=0\quad\text{for every preparation }j.
 \tag{G1}
\]

There is one slow nonconstant mode. The preparation span can have any rank, including rank zero. A finite ratio at a single generator is not the question; neither is merely vanishing rather than exactly zero leakage.

The theorem below gives a finite, exact algebraic criterion for arbitrary graphs, including cycles. It does **not** assert that a single-scale ansatz $f=f_0+t u$ always suffices. Its rational witnesses allow several vanishing orders. All rate and activity statements retain the normalization $\lambda_1=1$.

### 19.2. The finite structural choices

Choose the following finite data:

1. A partition $V=C_+\sqcup C_-$ into two nonempty connected induced subgraphs. Require the balance identities
   \[
   \delta_j(C_+)=0\quad\text{for every }j.
   \tag{G2}
   \]
2. A spanning tree $T_+$ of $G[C_+]$, and a spanning tree $T_-$ of $G[C_-]$. A singleton has the empty tree. Put $T=T_+\cup T_-$, so $|T|=n-2$.
3. On every allowed edge internal to either block, choose one of three types: tied, or either of the two orientations. Every cross-edge is oriented from $C_+$ to $C_-$.

Let $E_0$ be the tied internal edges and let $E_1=E\setminus E_0$ be the oriented edges. An orientation is interpreted as the direction of strictly decreasing $f$. Write $e=(u_e,v_e)$ for its tail and head, and let $B\in\mathbb R^{V\times E_1}$ have a $+1$ at the tail and a $-1$ at the head. Orientations containing a directed cycle cannot yield positive strict slack, but there is no need to pre-eliminate them.

For a positive scalar parameter $t$, consider the following linear program in variables $f_i$, $y_e$ for $e\in E_1$, and one common slack $z$. Its objective is to maximize $z$.

**Equalities:**

\[
 \sum_i\pi_i f_i=0,
 \quad \sum_{i\in C_+}\pi_i f_i=1,
 \quad \delta_j^T f=0\quad(\text{all }j),
 \quad By=Df,
 \tag{G3}
\]

\[
 f_u=f_v\quad(\{u,v\}\in E_0).
 \tag{G4}
\]

**Weak inequalities:**

\[
 0\le z\le1,
 \qquad -\pi_i^{-1}\le f_i\le\pi_i^{-1},
 \qquad 0\le y_e\le1,
 \tag{G5}
\]

\[
 f_i\ge z\ (i\in C_+),
 \qquad -f_i\ge z\ (i\in C_-),
 \qquad f_{u_e}-f_{v_e}\ge z\ (e\in E_1),
 \tag{G6}
\]

\[
 t y_e\ge f_{u_e}-f_{v_e}\quad(e\in T\cap E_1).
 \tag{G7}
\]

For the strict supported convention, add

\[
 y_e\ge z\quad(e\in E_1).
 \tag{G8}
\]

For the nonnegative supported convention, omit (G8). In both cases tied edges will receive a freely chosen positive conductance; zero gradient requires zero current, not zero conductance.

All coefficients except those in (G7) are independent of $t$. There are at most $n-2$ parameter-dependent rows. The boxes in (G5) make every feasible polytope compact. Configurations with optimum $z=0$ are not accepted.

### 19.3. Main classification

**Theorem A (finite infinitesimal linear criterion).** In either support convention, the following are equivalent.

1. Exact simultaneous suppression with $\lambda_2/\lambda_1\to\infty$ is possible on the fixed graph and fixed preparations.
2. One finite structural choice from Section 19.2 has a feasible LP point with $z>0$ for arbitrarily small positive $t$.
3. One finite structural choice has a single basic solution, rational in $t$, that is feasible with $z>0$ for every $t\in(0,\eta)$, for some $\eta>0$.
4. One finite structural choice and one LP basis pass the finite coefficient test in Section 19.6.

The resulting conductances can be chosen rational in $t$, with coefficients in the field generated by the input probabilities. Every numerator and denominator has degree at most $n-2$. For all sufficiently small positive $t$,

\[
 \lambda_1(H_{c(t)})=1,
 \qquad \lambda_2(H_{c(t)})\ge\frac{2}{(n-1)t},
 \qquad \delta_j^T f(t)=0.
 \tag{G9}
\]

The degree bound is an upper bound. No optimality or sharpness of $n-2$ is asserted.

#### 19.3.1 From a positive LP solution to exact kinetics

For $e\in E_1$, set

\[
 c_e(t)=\frac{y_e(t)}{f_{u_e}(t)-f_{v_e}(t)}.
 \tag{G10}
\]

For $e\in E_0$, set $c_e(t)=1/t$. Because $z>0$, the denominators in (G10) are strictly positive. Conductances are nonnegative, and in the strict convention they are positive. On every oriented edge in $T$, (G7) implies $c_e\ge1/t$; on tied tree edges this is true by construction. Thus the two block trees have strictly positive conductances.

Summing $By=Df$ over $C_+$ cancels all internal currents and gives

\[
 \sum_{e\text{ cross}}y_e=1.
 \tag{G11}
\]

There is therefore at least one positive cross conductance. The positive support connects both block trees and hence the entire graph. Tied edges contribute zero to $H_cf$. Equations (G3) and (G10) consequently give $H_cf=f$ at every vertex, exactly. The vector is nonconstant and mean zero.

It remains essential to prove that this is the first mode, rather than merely an arbitrary eigenvector. Let $L_T$ be the Laplacian containing just the two tree edge sets with conductances $1/t$. The full Laplacian dominates $L_T$ in quadratic-form order. Its kernel consists of block-constant functions and has dimension two.

For a nonsingleton block $C$, let $m_C=\pi(C)$, $s=|C|$, and let $v$ have zero weighted mean on $C$. The weighted variance identity and the unique tree paths give

\[
 \sum_{i\in C}\pi_i v_i^2
 =\frac1{m_C}\sum_{i<j\in C}\pi_i\pi_j(v_i-v_j)^2
 \le\frac{m_C(s-1)}2\sum_{e\in T_C}(\nabla_e v)^2
 \le\frac{n-1}{2}\sum_{e\in T_C}(\nabla_e v)^2.
 \tag{G12}
\]

For the first inequality, apply Cauchy–Schwarz along each path, bound its length by $s-1$, replace its edge sum by the sum over the entire tree, and use $\sum_{i<j}\pi_i\pi_j\le m_C^2/2$. A singleton contributes no mean-zero subspace. The nonzero eigenvalues of $L_T$ are therefore at least $2/((n-1)t)$. Min–max gives the same bound for $\lambda_2(H_c)$. When $t<2/(n-1)$, all modes from the second nonconstant one upward have eigenvalue greater than one. Irreducibility and the exact eigenpair $H_cf=f$ then force $\lambda_1=1$, with multiplicity one. The cancellation equations are (G3), proving (G9).

This argument uses a spanning-tree lower bound to certify spectral order globally. Checking only $By=Df$ would not suffice.

### 19.4. Necessity: the infinite-conductance graph

Suppose exact cancellation with divergent spectral ratio is possible. Rescale every generator to have $\lambda_1=1$, leaving its eigenvectors and ratios unchanged. Normalize a first eigenvector $v^{(l)}$ by

\[
 \sum_i\pi_i v_i^{(l)}=0,
 \qquad \|v^{(l)}\|_\pi=1.
\]

The finite-dimensional sphere is compact. After a subsequence, the eigenvectors converge. Since there are finitely many edges, take a further subsequence on which every $c_e^{(l)}$ converges in the compact extended interval $[0,\infty]$. Let $G_\infty$ contain exactly the edges whose conductance tends to infinity.

The energy identity is

\[
 1=\langle v^{(l)},H_{c^{(l)}}v^{(l)}\rangle_\pi
   =\sum_e c_e^{(l)}(\nabla_e v^{(l)})^2.
 \tag{G13}
\]

Consequently the limiting vector is constant on every connected component of $G_\infty$. There must be at least two components: if it were connected, its constant limit would have mean zero and norm one, which is impossible.

There cannot be three or more components. If there were, consider the space of functions constant on those components. Its dimension is at least three. Edges inside a component contribute no energy on this space; every edge between components has bounded conductance along the subsequence, because it was excluded from $G_\infty$. There are finitely many such edges, and all vertex masses stay fixed and positive. Hence the Rayleigh quotient on this at-least-three-dimensional space has a uniform finite upper bound. By min–max, $\lambda_2$ has that upper bound, contradicting $\lambda_2\to\infty$.

Thus $G_\infty$ has exactly two connected components $C_+,C_-$. They induce connected subgraphs of $G$. Its limiting mean-zero unit vector has distinct nonzero opposite signs on the two components. Choose its sign accordingly. For all sufficiently large $l$, the eigenvector is positive on $C_+$ and negative on $C_-$. Multiply it by a positive scalar so that

\[
 \sum_{i\in C_+}\pi_i f_i^{(l)}=1.
 \tag{G14}
\]

The mean on $C_-$ is then $-1$, and the limiting vector is

\[
 f_0(i)=\begin{cases}1/\pi(C_+),&i\in C_+,\\-1/\pi(C_-),&i\in C_-.
 \end{cases}
 \tag{G15}
\]

Passing exact orthogonality to this limit, and using $\delta_j(V)=0$, yields the balance condition (G2).

Choose one spanning tree from each component of $G_\infty$. Every conductance on their union tends to infinity. Set

\[
 t_l=\left(\min_{e\in T}c_e^{(l)}\right)^{-1}\longrightarrow0.
 \tag{G16}
\]

Each internal edge has one of the three gradient types, so a further subsequence fixes all these types. Cross-edge gradients are positive in the direction $C_+\to C_-$. For each oriented edge define

\[
 y_e^{(l)}=c_e^{(l)}\bigl(f_{u_e}^{(l)}-f_{v_e}^{(l)}\bigr).
 \tag{G17}
\]

Tied edges have zero gradient and zero current. The eigenvalue equation supplies (G3), and (G16) supplies (G7). The sign normalization gives $|f_i|\le1/\pi_i$.

#### The current bound is valid, including in the presence of cycles

Strictly decreasing potentials orient the active edges acyclically. All currents are nonnegative. Their divergences $\pi_i f_i$ are positive precisely in $C_+$, negative precisely in $C_-$, and have total positive mass one. Fix an active edge $u\to v$, and let $S$ consist of $u$ and every vertex that can reach $u$ along an active directed path. Acyclicity gives $v\notin S$; no active edge enters $S$. Summing the divergence equation over $S$ gives

\[
 0\le y_{u v}\le\sum_{e\text{ leaving }S}y_e
 =\sum_{i\in S}\pi_i f_i\le1.
 \tag{G18}
\]

This is why no uncontrolled circulation enters the LP and why the explicit current boxes lose no true solution. For the strict support convention every active current is strictly positive. Choose $z_l>0$ smaller than one and than all the finitely many quantities required to be positive in (G6), and additionally in (G8) when applicable. The resulting point satisfies the complete LP at $t=t_l$. This proves $1\Rightarrow2$ without assuming one perturbative scale.

### 19.5. A single rational branch and its degree

Fix a structural choice for which positive-slack feasibility occurs along $t_l\downarrow0$. Set

\[
 d=n+|E_1|+1,
 \qquad q=|T\cap E_1|\le n-2.
\]

For each $t_l$, the compact feasible polytope has a vertex maximizing $z$, and that vertex has $z>0$. At a vertex, select $d$ linearly independent active constraint rows, including a sufficient subset of the equality rows. There are finitely many possible row sets. One basis therefore recurs along an infinite subsequence. Its square coefficient matrix $M(t)$ has determinant not identically zero.

Each row of $M(t)$ is constant except for at most $q$ rows inherited from (G7), each affine in $t$. Its right-hand side is constant. Multilinearity of the determinant gives

\[
 \deg\det M(t)\le q,
 \qquad \deg\det M_k(t)\le q
 \tag{G19}
\]

for every Cramer replacement $M_k$. Thus all variables share one denominator and have representations

\[
 x_k(t)=N_k(t)/D_0(t),
 \qquad \deg N_k,\deg D_0\le q.
 \tag{G20}
\]

These functions match the selected vertex on an infinite sequence tending to zero. An equality residual, after clearing the denominator, is a polynomial with infinitely many roots and therefore vanishes identically. Every nonzero inequality residual polynomial has constant sign on some sufficiently small punctured right neighborhood of zero. Since it has the correct sign on the infinite subsequence, it has that sign throughout this neighborhood. The same reasoning gives $z(t)>0$ throughout a sufficiently small punctured right neighborhood. Shrinking that common neighborhood also makes $D_0(t)\ne0$. There are only finitely many constraints, so one $\eta>0$ works for all of them. This proves $2\Rightarrow3$.

For an oriented edge, the common denominator in (G20) cancels in (G10):

\[
 c_e(t)=\frac{N_{y_e}(t)}{N_{f_{u_e}}(t)-N_{f_{v_e}}(t)}.
 \tag{G21}
\]

Both polynomials have degree at most $q\le n-2$. The denominator cannot vanish identically, because the corresponding gradient is positive on $(0,\eta)$. Tied conductances are $1/t$, of degree at most one, and $1\le n-2$. This proves the conductance degree claim in Theorem A. If $q=0$, the basis variables are constant and tied internal tree edges still provide the required $1/t$ rates.

The argument does not invoke general semialgebraic quantifier elimination or an unbounded search over asymptotic scales. It uses finitely many structural choices and LP bases. Asymptotic linear-programming branches are classical, notably Jeroslow (1973); the present determinant count exploits the at most n-2 parameter-dependent internal-tree rows. It is not asserted to be an efficient deterministic enumeration.

### 19.6. Finite coefficient test and exact verification

For each chosen basis with $D_0(t)=\det M(t)\not\equiv0$, compute its Cramer variables. Verify the original equality residuals identically. For every weak inequality, put the residual over the common denominator $D_0$. The residual is nonnegative for all sufficiently small positive $t$ exactly when it is identically zero, or its numerator's first nonzero coefficient at zero has the same sign as the first nonzero coefficient of $D_0$. Require the latter, strictly positive alternative for $z$, not the identically-zero alternative.

An equivalent denominator-free test multiplies every residual by $D_0(t)^2>0$: if a residual is $N(t)/D_0(t)$, test the first nonzero coefficient of $N(t)D_0(t)$. A weak residual may be the zero polynomial; $z(t)$ must not be. Parameter-dependent rows (G7) raise the residual degree by at most one before this optional multiplication.

The test uses only finitely many exact field operations and coefficient sign comparisons. With rational input, all of these are rational arithmetic. With general real input, the result is an exact algebraic characterization over the ordered field generated by those inputs; it is not a claim that arbitrary uncomputable real data can be algorithmically supplied.

The coefficient test is equivalent to positive-slack feasibility on $(0,\eta)$, proving $3\Leftrightarrow4$. Together with Section 19.3.1, all directions in Theorem A follow.

#### Consequence for bit-model certification

For rational data, a positive instance has a certificate consisting of the two blocks, the edge types, the two spanning trees, and one LP basis. Its length is polynomial in the explicitly represented input size. Determinants of rational affine matrices of the present dimensions have polynomially bounded coefficient bit lengths after common denominators are cleared: each coefficient is a sum of at most $d!2^d$ products of $d$ input coefficients, so its logarithmic size is polynomial in $d$ and the input bit length. The determinant degrees are at most $n-2$. Standard exact polynomial arithmetic computes or checks them in polynomial time. The equality and leading-coefficient sign tests are likewise polynomial.

Hence the rational decision problem belongs to NP. This is a membership result, not a claim of deterministic polynomial-time solvability.

### 19.7. A polynomial existence bound for rate resources

**Corollary B (bounded hierarchy and a nonoptimal activity upper bound).** If the exact-unbounded-ratio problem is feasible, there is a witness family as in Theorem A in which each nonzero conductance has a Laurent leading exponent between $-(n-2)$ and $n-2$. In particular, for the normalization $\lambda_1=1$, every sufficiently large requested ratio $R$ can be achieved with

\[
 \mathcal A=2\sum_e c_e=O(R^{n-2}).
 \tag{G22}
\]

The ratio of largest to smallest positive conductance can be bounded by $O(R^{2n-4})$. In the strict support convention all conductances are included. The constants depend on the fixed graph, equilibrium, preparations, and chosen accepted basis. Neither exponent is claimed optimal or uniform over input families.

**Proof.** A nonzero ratio of two polynomials of degree at most $n-2$ has zero or pole order of absolute value at most $n-2$ at the origin. Tied-edge rates $1/t$ obey the same bound. After shrinking $\eta$, each oriented rate is either identically zero or positive with no further roots on the interval. There are finitely many rates, so their sum is $O(t^{-(n-2)})$, and every positive one is bounded below by a positive constant times $t^{n-2}$. Choose $t=2/((n-1)R)$, further restricted to the established interval, to obtain the ratio bound from (G9). The activity and dynamic-range bounds follow. For asymptotic $R\to\infty$, the interval restriction is automatic. $\square$

This is an existence upper bound at a fixed slow rate. It is not the exact activity optimum. Uniform rate scaling can impose a fixed total activity, but changes all absolute decay rates; unbounded ratio must not be reported as unbounded absolute cooling speed.

### 19.8. What this adds and what it does not

The inherited arbitrary-graph theorem gives an asymptotic **leakage infimum**, and its exact-attainability theorem assumes that preparations span the entire proposed fast subspace. The inherited arbitrary-family exact theorem applies to trees. Theorem A removes both of these restrictions for one slow mode: it treats every finite graph and every finite preparation family, distinguishes the two support conventions, and answers exact simultaneous cancellation with unbounded ratio. Its witness is a fully explicit finite object with exact coefficient verification; spectral order is certified by internal-tree growth rather than assumed from an inverse eigenvector equation.

The edge-current identity $By=Df$, conductance reconstruction by division by edge gradients, Fiedler-vector inverse problems, min–max, LP vertices, and Cramer's rule are established tools. In particular, Lin–Shirazi's inverse Fiedler work is a direct antecedent to the reconstruction step [16]. The mathematical addition studied here is the combination of a fixed preparation subspace, arbitrary graph support, a genuinely diverging spectral separation, an exact finite-basis decision criterion, and the $n-2$ rational-degree bound.

The theorem does not give a compact graph-only cut criterion, a general finite-ratio exact leakage curve, a sharp hierarchy-depth bound, a fastest-activity solution for arbitrary preparations, or a classification for several slow modes. It does not treat nonreversible, nonlinear, quantum, or time-dependent dynamics, nor physical Arrhenius bounds. Those limitations are retained explicitly.

## 20. Complexity and general barrier-span consequences

### 20.1. Precise decision problem

Input consists of a finite connected simple undirected graph on n >= 3 vertices, strictly positive rational equilibrium probabilities pi, and a finite list of rational probability preparations p^(j). Zero coordinates in a preparation are permitted; the hardness statement below uses strictly positive coordinates. The graph and all rational numbers have binary encodings. Let H be a reversible backward Laplacian with conductances c_e. In the full-support version every allowed c_e must be strictly positive. In the nonnegative-support version zero conductances are allowed, but the resulting generator must be irreducible.

The question is whether there is a sequence H_l for which the first nonconstant eigenvalue is simple, every preparation has exactly zero overlap with its eigenspace, and lambda_2(H_l)/lambda_1(H_l) tends to infinity. Scaling all conductances permits lambda_1=1. This is an existence problem for a sequence, not the decision of exact suppression at one prescribed finite ratio.

#### Theorem C1 (NP completeness)

For either support convention, this decision problem is NP complete. NP hardness already holds on complete graphs with uniform equilibrium and one strictly positive rational preparation. The proof establishes ordinary binary-encoded NP hardness; it does not establish strong NP hardness or hardness for one pair of distinct-temperature Gibbs distributions with fixed nondegenerate energies.

**Membership in NP.** Use the finite structural alternatives in the graph-certificate theorem: a two-block connected partition, edge tie/orientation types within each block, and one spanning tree inside each block. Their descriptions have polynomial length. The corresponding linear program has polynomially many variables and constraints; after choosing the structural alternative its coefficients are rational affine functions of t. At most n-2 internal-tree rows depend on t. The box constraints make the feasible region compact. Maximizing the common strict margin z, strict feasibility is equivalent to a positive optimum.

If feasibility occurs for a sequence t_l down to zero, choose an optimal extreme point for each t_l. Some basis occurs infinitely often. Its determinant is a nonzero polynomial, and Cramer's rule expresses every coordinate as P_i(t)/D(t), where both P_i and D have degree at most n-2. Every numerator and denominator is an exact determinant of a matrix with input coefficients or 0, +/-1, so their integer coefficients, after clearing input denominators row by row, have polynomial bit length. For a d by d matrix whose integer coefficient entries have at most L' bits, each coefficient is a sum of at most d! 2^d products of d integers, and therefore has O(d L' + d log d) bits. Clearing row denominators also costs polynomial bit length in the original input length. Here d and the number of constraints are polynomial in that length.

Substituting the rational coordinate functions into every equality gives a polynomial identity. Substituting into every weak or strict inequality and multiplying by the eventual sign of the common denominator yields a polynomial sign test at 0+. A nonzero polynomial is positive on a sufficiently small positive interval exactly when its lowest nonzero coefficient is positive; the identically zero polynomial is permitted for weak inequalities but not for the required z>0. Thus a certificate may supply the structural choice and rational polynomials. A deterministic checker verifies coefficient bit limits, the identities, and these first-coefficient signs in polynomial time. Equivalently it may supply a basis and compute the determinants itself by polynomial interpolation at polynomially many integer arguments, with exact rational arithmetic. The graph-certificate theorem converts the certified curve into the required family, so this is a sound NP certificate. The argument is not an appeal to unrestricted real quantifier elimination.

**Hardness.** Reduce PARTITION. For positive integers a_1,...,a_m with sum 2B, put n=m+2, pi_i=1/n and

    delta = eta (a_1,...,a_m,-B,-B),   eta=1/(2nB),   p=pi+delta.

Both negative coordinates of p are 1/(2n), the other coordinates are positive, and the entries sum to one. They have polynomial encoding length. For odd total weight in a conventional PARTITION input, output any fixed no instance; alternatively doubling all a_i before the construction yields the same reduction with an integer B. On the complete graph, the retained partition-discrepancy theorem gives unbounded exact suppression if and only if a nonempty proper subset S has delta(S)=0. A zero-sum subset cannot contain no negative coordinate unless it is empty. If it contains both negative coordinates, positivity of all a_i forces it to contain every positive coordinate and hence be the whole set. Therefore every nonempty proper zero-sum subset contains exactly one negative coordinate and positives summing to B. This is precisely a partition certificate. Conversely every subset of positives summing to B gives such a balanced subset.

For completeness, the sufficient complete-graph rates can be written without invoking a later algorithm. Let C be the conditional-average projection for that two-block partition, and Pi the constant projection in L2(pi). For any R>1 take H_R=R I-(R-1)C-Pi. Its off-diagonal generator rates are pi_j +(R-1)pi_j/pi(C_i) when i,j are in the same block and pi_j otherwise; they are all strictly positive. Its spectrum is 0,1,R,...,R. The balanced preparation is orthogonal to the unique nonconstant block-constant mode. Necessity is the retained large-gap partition theorem. This proves both versions of the hardness assertion. QED.

### 20.2. A cycle can be necessary for an incomplete preparation family

#### Theorem C2 (four-state witness)

On the cycle 1-2-3-4-1, let pi=(1,1,1,1)/4 and p=(5,3,6,2)/16. The single preparation has rank one, strictly smaller than the two-dimensional fast subspace. For every R>1, the conductances

    c_12=c_34=R/8,   c_23=c_41=1/8

give spectrum 0,1,R,R+1 and exact suppression of the unique slow mode. No spanning tree of the same cycle admits any sequence with exact suppression and unbounded lambda_2/lambda_1 for these fixed pi,p.

**Proof.** The backward Laplacian is four times the ordinary weighted graph Laplacian. The eigenvectors (1,1,1,1), (1,1,-1,-1), (1,-1,-1,1), and (1,-1,1,-1) have respective eigenvalues 0,1,R,R+1. The probability deviation is (1,-1,2,-2)/16, whose inner product with the slow eigenvector is zero.

The only nonempty proper balanced subsets are {1,2} and {3,4}: a direct check, or pairing the positive entries 1,2 with the negative entries -1,-2, proves this. Consequently any high-gap sequence on a spanning tree must approach that partition. Deleting edge 12 or 34 disconnects one induced block, violating connectedness. If edge 23 is deleted, the unique cut is edge 41. Root the positive block at vertex 1 and the negative block at vertex 4. The signed subtree discrepancies of the internal edges are delta_2=-1/16 and -delta_3=-2/16, both negative. If edge 41 is deleted, root the positive block at 2 and negative block at 3; the two signed discrepancies are delta_1=1/16 and -delta_4=2/16, both positive. Neither row has a strictly positive null vector. The retained arbitrary-family tree theorem excludes both trees. QED.

The example is not a new inverse-Fiedler construction, and the paired-cycle spectral diagonalization is already a special case of the earlier paired-network theorem. Its additional role is a minimal-state example with an incomplete nonstationary preparation family showing that searching only spanning trees is not a complete algorithm for the all-graph problem. The state-count statement follows because for n=3 the fast subspace has dimension one, while a nonstationary preparation has rank at least one. No thermal Gibbs claim is made for this uniform example: uniform pi has degenerate energies and a nonequilibrium Gibbs-temperature preparation is unavailable in that representation.

### 20.3. Polynomial conductance cost and logarithmic barrier span

#### Theorem C3 (data-dependent polynomial resource realization)

For any fixed input that satisfies the full-support existence criterion, there are positive constants A_*,D_*,R_* depending on that fixed input such that for every R>=R_* a full-support reversible generator can be chosen with lambda_1=1, lambda_2>=R, and

    stationary activity A(H) <= A_* R^(n-2),
    (max_e c_e)/(min_e c_e) <= D_* R^(2n-4).

These are universal degree bounds with data-dependent constants, not optimal costs, not bounds uniform in n or pi, and not a polynomial-time algorithm.

**Proof.** The graph-certificate theorem gives a single admissible rational family on 0<t<eta. Every nonzero conductance is a ratio of nonzero polynomials of degree at most n-2. Each therefore has an expansion c_e(t)=k_e t^v_e(1+O(t)), k_e>0 and -(n-2)<=v_e<=n-2. The freely assigned tied-edge conductances 1/t also obey these bounds because n>=3. Finitely many edges imply constants A',D'>0 with A(H_t)<=A' t^(-(n-2)) and max c_e/min c_e<=D' t^(-(2n-4)) for sufficiently small t. The tree Poincare bound supplies lambda_2>=kappa/t, with a fixed explicit kappa>0, and lambda_1=1 for small t. Set t=kappa/R and increase R_* to remain in the validity interval. This yields the displayed bounds. QED.

#### Theorem C4 (barrier-span order)

Fix inverse bath temperature beta>0 and a common attempt frequency nu>0, allow each graph edge an independently adjustable symmetric transition-state energy B_e, and fix state energies E_i giving pi_i=exp(-beta E_i)/Z. Use the reversible Arrhenius rates q_ij=nu exp[-beta(B_e-E_i)]. Require B_e>=max(E_i,E_j) for every allowed edge, and impose no upper bound on the common barrier offset. Let S_min(R) be the infimum of max B_e-min B_e over such full-support kinetics that exactly suppress the specified family, have a simple slow mode, and have ratio at least R. If the full-support existence criterion holds, then for all sufficiently large R,

    [log R-log K_G]/beta <= S_min(R)
       <= [(2n-4) log R+log D_*]/beta,

where K_G=(n-1)d_max/(2 pi_min) and the upper constant D_* may be enlarged from C3. In particular S_min(R) has order log R for this fixed feasible instance. The two leading constants are not asserted optimal.

**Lower bound.** Let c_min and c_max be the minimum and maximum allowed conductances. A spanning-tree path and weighted Popoviciu give, for every mean-zero f,

    ||f||_pi^2 <= (n-1)/(4 c_min) <f,Hf>_pi.

Thus lambda_1>=4c_min/(n-1). The inequality (f_i-f_j)^2<=2f_i^2+2f_j^2 gives lambda_max<=2 d_max c_max/pi_min. Therefore R_Q<=lambda_max/lambda_1<=K_G(c_max/c_min). In the Arrhenius parametrization c_e=(nu/Z) exp(-beta B_e), so log(c_max/c_min)=beta(max B_e-min B_e), proving the lower bound for every admissible generator.

**Upper bound and physical constraints.** For a family from C3 define B_e=-beta^(-1) log(Z c_e/nu). Adding one common constant to every B_e scales all rates equally, leaving the stationary law, exact cancellation, spectral ratio, and barrier span unchanged. Choose that constant large enough that B_e>=max(E_i,E_j) on all edges. The barrier span equals beta^(-1)log(c_max/c_min), which C3 bounds. This establishes the upper bound within the precise common-prefactor model. QED.

The theorem does not cover tied barrier controls, fixed upper barrier bounds, prescribed absolute fast rates, quantum kinetics, or a self-consistently changing pi. A large common barrier offset can slow every rate. Logarithmic barrier-span growth therefore does not mean unbounded absolute cooling speed or bounded completion time. The nonnegative-support version may use zero rates and is not represented by finite barriers on all allowed edges; C4 is explicitly for full support.

### 20.4. Source and priority boundaries

Network-flow inverse eigenvector construction (Lin and Shirazi), high-gain time-scale separation (Roy, Wan and Saberi), and asymptotic parametric linear programming (Jeroslow) have direct prior treatments. Linear-programming basic solutions, Cramer's rule, polynomial sign tests near zero, PARTITION hardness, and Arrhenius detailed balance are classical ingredients. The proposed increment is their exact joint consequence for all allowed kinetics with fixed preparation orthogonality, including the finite complete certificate and bounded rational rate family. NP completeness and the logarithmic barrier-span order require separate full verification and comparison with the strongest relevant prior literature.

## 21. A genuine Gibbs cycle with sharp resource costs

### 21.1. Fixed four-state thermal data

Let the allowed graph be the cycle with edges \(12,23,34,41\). Fix

\[
 \pi_1=\frac{2+\sqrt3}{10},\qquad
 \pi_2=\frac{2-\sqrt3}{10},\qquad
 \pi_3=\frac{6+\sqrt6}{20},\qquad
 \pi_4=\frac{6-\sqrt6}{20}.
 \tag{T1}
\]

These are positive probabilities. Their ordering is
\(\pi_3>\pi_1>\pi_4>\pi_2>0\), so none are equal. For any fixed bath inverse temperature \(\beta>0\), set

\[
 E_i=-\beta^{-1}\log\pi_i.
 \tag{T2}
\]

The energies are distinct and finite, and their bath partition function is one. The initial preparation at inverse temperature \(2\beta\) is

\[
 p_i=\frac{\pi_i^2}{\sum_k\pi_k^2},\qquad
 \sum_k\pi_k^2=\frac7{20}.
 \tag{T3}
\]

Both temperatures are strictly positive and finite. This is a true single Gibbs preparation for the same fixed nondegenerate energy landscape, not a family selected independently of the energies.

Put

\[
 m=\pi_1+\pi_2=\frac25,\qquad
 n=\pi_3+\pi_4=\frac35,
\]

\[
 a=\frac{\sqrt3}{70},\qquad b=\frac{\sqrt6}{28}.
 \tag{T4}
\]

Direct algebra gives

\[
 p-\pi=(a,-a,b,-b),\qquad 0<a<b.
 \tag{T5}
\]

For example, \(p_1=(7+4\sqrt3)/35\) and \(p_3=(21+6\sqrt6)/70\). The only nonempty proper subsets \(S\) with \(p(S)=\pi(S)\) are \(S=\{1,2\}\) and \(S=\{3,4\}\): no singleton is balanced; among the pairs, only \(a-a\) and \(b-b\) vanish because \(a,b>0\) and \(a\ne b\); a balanced triple would have a balanced singleton complement.

The preparation span has dimension one, strictly smaller than the fast-space dimension two. The construction below therefore concerns the incomplete-family regime.

### 21.2. Why a cycle and a moving eigenvector are both necessary here

Write \(C_+=\{1,2\}\) and \(C_-=\{3,4\}\). Let

\[
 \alpha=\frac{\pi_1}{m}=\frac{2+\sqrt3}{4},\qquad
 \zeta=\frac{\pi_4}{n}=\frac{6-\sqrt6}{12}.
 \tag{T6}
\]

Then \(\alpha>\zeta\). A mean-zero block-constant vector, normalized to have positive block mass one, is
\[
 f_0=(1/m,1/m,-1/n,-1/n).
\]
If this were an eigenvector with a positive eigenvalue \(\lambda\), the cross-edge \(14\) would have to carry current \(\lambda\alpha\) by the equation at vertex 1, and the very same current would have to equal \(\lambda\zeta\) by the equation at vertex 4. Internal gradients are zero and cannot alter either equation. Since \(\alpha\ne\zeta\), this is impossible. Thus no admissible generator has this exact block-constant slow eigenvector. A fixed block-constant slow space, as used by the inherited complete-family construction, cannot realize this single-preparation case.

Every spanning tree of this cycle also fails to permit exact cancellation with an unbounded first spectral ratio for these fixed thermal data. To prove this without a search:

* Deleting edge \(12\) or \(34\) disconnects one of the two blocks in the unique possible balanced partition. The necessary large-ratio connected-partition limit rules out these trees.
* Deleting edge \(23\) leaves cross-edge \(14\). Root \(C_+\) at 1 and \(C_-\) at 4. The two signed internal subtree discrepancies are \(-a,-b\), so no strictly positive linear combination is zero.
* Deleting edge \(41\) leaves cross-edge \(23\). The analogous discrepancies are \(a,b\), again with no positive null vector.

The latter two conclusions can either use the inherited tree criterion or be derived immediately by summing the eigenvalue equation over the two internal descendant subtrees: its conductances and first eigenvalue are positive, so the corresponding signed gradient weights must be strictly positive. Exact preparation orthogonality would require a positive combination of two numbers with the same sign to vanish.

This is not a claim that deleting any edge destroys every finite-ratio cancellation. It rules out the exact **unbounded-ratio** objective, with the same fixed graph masses and thermal preparation, on every supporting tree.

### 21.3. A one-parameter exact cycle construction

The two internal unit-gap conductances are

\[
 h_{12}=\frac{\pi_1\pi_2}{m}=\frac1{40},\qquad
 h_{34}=\frac{\pi_3\pi_4}{n}=\frac18.
 \tag{T7}
\]

Set

\[
 k=\frac{\alpha-\zeta}{b h_{12}+a h_{34}}
   =\frac{140}{3}(4-\sqrt2)>0,
 \tag{T8}
\]
\[
 q=\alpha-kb h_{12}=\zeta+ka h_{34}
   =\frac12+\frac{2\sqrt3-\sqrt6}{6}.
 \tag{T9}
\]

In particular \(0<\zeta<q<\alpha<1\). For \(0<t\le1\), define

\[
 \begin{aligned}
 f_1(t)&=\frac1m+b t\,\frac{\pi_2}{m},&
 f_2(t)&=\frac1m-b t\,\frac{\pi_1}{m},\\
 f_3(t)&=-\frac1n-a t\,\frac{\pi_4}{n},&
 f_4(t)&=-\frac1n+a t\,\frac{\pi_3}{n}.
 \end{aligned}
 \tag{T10}
\]

The block weighted sums are exactly \(1,-1\), the overall weighted mean is zero, and

\[
 (p-\pi)^T f
 =a(f_1-f_2)+b(f_3-f_4)
 =abt-abt=0.
 \tag{T11}
\]

The signs are positive on \(C_+\) and negative on \(C_-\). For example, \(\sqrt6<3\) gives \(b<3/28\), whence \(f_2>5/2-3/28>0\). Likewise \(a<1/35\) gives \(f_4<-5/3+1/35<0\); the other two signs are immediate.

Put

\[
 \begin{aligned}
 c_{12}(t)&=h_{12}(1+k/t),&
 c_{34}(t)&=h_{34}(1+k/t),\\
 c_{14}(t)&=\frac{q}{f_1(t)-f_4(t)},&
 c_{23}(t)&=\frac{1-q}{f_2(t)-f_3(t)} .
 \end{aligned}
 \tag{T12}
\]

Every allowed conductance is strictly positive. The cross denominators are positive because of the signs just proved. The backward Laplacian is \(H=D_\pi^{-1}L_c\), as in Section 1.

**Proposition T1 (exact thermal cancellation and spectral order).** For every \(0<t\le1\), \(H_{c(t)}f(t)=f(t)\), the first nonconstant eigenvalue is exactly one and simple, the preparation (T3) exactly suppresses this first mode, and

\[
 1+\frac{k}{t}\ \le\ \lambda_2(H_{c(t)})
 \ \le\ 1+\frac{k}{t}+M
 \tag{T13}
\]

for a fixed finite constant \(M\) independent of \(t\). Consequently \(\lambda_2/\lambda_1\to\infty\) and \(\lambda_2=k/t+O(1)\).

**Proof.** Orient the internal edge currents as \(1\to2\) and \(3\to4\), allowing the second signed current to be negative. Formula (T12) gives

\[
 J_{12}=b h_{12}(t+k),\qquad
 J_{34}=-a h_{34}(t+k),\qquad
 J_{14}=q,\qquad J_{23}=1-q.
 \tag{T14}
\]

At vertex 1, \(J_{12}+q=\alpha+b t h_{12}=\pi_1f_1\) by (T9). At vertex 2, \(-J_{12}+1-q=1-\alpha-b t h_{12}=\pi_2f_2\). At vertices 3 and 4, (T9) similarly gives \(J_{34}-(1-q)=\pi_3f_3\) and \(-J_{34}-q=\pi_4f_4\). These are exactly the four eigenvalue equations.

The internal-edge Laplacian has eigenvalues \(0,0,s,s\), where \(s=1+k/t\): each two-node component has nonzero eigenvalue \(c_{ij}(1/\pi_i+1/\pi_j)=c_{ij}/h_{ij}=s\). The cross-edge Laplacian is positive semidefinite, so min–max implies \(\lambda_2(H)\ge s>1\). The full support is connected and \(f\) is a nonconstant mean-zero eigenvector of eigenvalue one. Therefore it is the unique first nonconstant mode. Equation (T11) proves exact cancellation.

The functions \(c_{14},c_{23}\) extend continuously to \(t=0\), with positive limits. Their denominators stay bounded away from zero on \([0,1]\) by the preceding explicit sign bounds. The cross-edge Laplacian consequently has a uniform operator-norm bound \(M\). The additive eigenvalue bound gives \(\lambda_2(H)\le s+M\). This proves (T13). \(\square\)

The parameter \(t\) controls a family of kinetics, not a time coordinate along one evolving Markov chain.

### 21.4. The exact large-ratio activity ceiling for this single thermal target

Let

\[
 \Gamma=2(h_{12}+h_{34})=\frac3{10}.
 \tag{T15}
\]

Fix any stationary mean jump activity \(\mathcal A_0>0\). Consider **all** reversible irreducible generators supported by this cycle, not just (T12), that exactly suppress the first mode for the single preparation (T3), have activity \(\mathcal A=2\sum_e c_e=\mathcal A_0\), and satisfy \(\lambda_2/\lambda_1\ge R>1\). Let \(B(R)\) be the supremum of their \(\lambda_2\). Use either the nonnegative or strict support convention.

**Theorem T2 (sharp absolute fast-rate ceiling).**

\[
 \boxed{\ \lim_{R\to\infty}B(R)
          =\frac{\mathcal A_0}{\Gamma}
          =\frac{10}{3}\mathcal A_0.\ }
 \tag{T16}
\]

The statement optimizes over every permitted rate assignment for the fixed graph, equilibrium and genuine Gibbs target. It is not restricted to an invariant full preparation family or to symmetric kinetics. No claim is made that this is the exact finite-\(R\) frontier.

**Upper bound.** At activity \(\mathcal A_0\), the conductance vectors lie in a compact simplex. Along any sequence with \(R\to\infty\), take a convergent subsequence \(c^{(l)}\to c^*\); eigenvalues are continuous. They are uniformly bounded, so \(\lambda_1^{(l)}\to0\). If the limiting second rate is zero, it already obeys (T16). If its limit is \(b_*>0\), the limiting generator has exactly two zero eigenvalues, hence exactly two connected positive-support components. Take a convergent subsequence of mean-zero unit first eigenvectors. Its limit is constant on those components, has weighted mean zero and norm one, and remains orthogonal to \(p-\pi\). Therefore the component partition must be balanced.

Section 21.1 proves that its only possibility is \(12\mid34\). Thus both cross conductances vanish in the limit, the two internal conductances are positive, and

\[
 b_*=\min\{c^*_{12}/h_{12},\,c^*_{34}/h_{34}\},
 \qquad
 \mathcal A_0=2(c^*_{12}+c^*_{34})
             \ge\Gamma b_*.
 \tag{T17}
\]

This proves the universal upper limit. More formally, if the decreasing function \(B(R)\) had limiting value larger than \(\mathcal A_0/\Gamma\), select approximate maximizing generators along \(R_l\to\infty\) and apply this compactness argument, yielding a contradiction.

**Attainment of the limiting ceiling.** The activity of (T12) satisfies

\[
 \mathcal A(t)
 =\Gamma(1+k/t)+2(c_{14}(t)+c_{23}(t)).
 \tag{T18}
\]

Since \(1/m+1/n=25/6\),

\[
 c_{14}(t)+c_{23}(t)\longrightarrow mn=\frac6{25},
 \quad
 \mathcal A(t)=\frac{\Gamma k}{t}+\frac{39}{50}+O(t).
 \tag{T19}
\]

Normalize the conductances by

\[
 \widehat c_e(t)=\frac{\mathcal A_0}{\mathcal A(t)}c_e(t).
 \tag{T20}
\]

Uniform scaling preserves eigenvectors and spectral ratios. Its activity is exactly \(\mathcal A_0\), all four conductances remain positive, and (T13), (T19) yield

\[
 \widehat\lambda_2(t)
 =\frac{\mathcal A_0}{\mathcal A(t)}\lambda_2(t)
 \longrightarrow\frac{\mathcal A_0}{\Gamma}.
 \tag{T21}
\]

For each fixed requested \(R\), sufficiently small \(t\) satisfies its ratio constraint; thus \(B(R)\) is nonempty and at least this limiting value as a supremum. Combined with the upper bound, this proves (T16).

For reference, the normalized conductance limits are

\[
 \widehat c_{12}\to\frac{\mathcal A_0}{12},\qquad
 \widehat c_{34}\to\frac{5\mathcal A_0}{12},\qquad
 \widehat c_{14},\widehat c_{23}\to0.
 \tag{T22}
\]

The slow rate tends to zero. Thus the unbounded ratio does not mean an unbounded absolute fast rate or unbounded physical cooling speed.

### 21.5. A fixed common Arrhenius prefactor and genuine barrier constraints

This section adds explicit physical kinetic restrictions. Fix the same bath inverse temperature \(\beta>0\), the same distinct energies (T2), and one common attempt frequency \(\nu>0\). Rates have the Arrhenius form

\[
 q_{ij}=\nu e^{-\beta(B_{ij}-E_i)},\qquad
 B_{ij}=B_{ji}\ge\max\{E_i,E_j\}
 \quad(\{i,j\}\in E).
 \tag{T23}
\]

The bath partition function is one, so the conductance condition is exactly

\[
 c_{ij}=\nu e^{-\beta B_{ij}},
 \qquad
 0<c_{ij}\le\nu\min(\pi_i,\pi_j).
 \tag{T24}
\]

Let the stationary activity satisfy the explicit nonempty range

\[
 0<\mathcal A_0<12\nu\pi_2
 =\frac65(2-\sqrt3)\nu.
 \tag{T25}
\]

**Corollary T3 (the same sharp ceiling within the Arrhenius class).** Under (T25), the fixed-activity construction (T20) satisfies the genuine barrier restrictions (T23) for all sufficiently small positive \(t\). Therefore the exact large-ratio ceiling (T16) also holds when the optimization is restricted to this common-prefactor Arrhenius class.

**Proof.** For edge \(12\), (T22) and (T25) give
\(\widehat c_{12}\to\mathcal A_0/12<\nu\pi_2\). For edge \(34\),
\[
 \widehat c_{34}\to5\mathcal A_0/12
       <5\nu\pi_2<\nu\pi_4.
\]
The last inequality is exact:
\[
 \pi_4-5\pi_2=\frac{10\sqrt3-\sqrt6-14}{20}>0.
\]
Indeed \(10\sqrt3>14+\sqrt6\) follows by squaring positive sides, which reduces to \(98>28\sqrt6\), and \(7/2>\sqrt6\). The two cross conductances tend to zero, strictly below their positive caps. All four limiting cap inequalities are strict, so continuity makes (T24) hold for sufficiently small \(t\). Define
\[
 B_{ij}(t)=\beta^{-1}\log\!\frac{\nu}{\widehat c_{ij}(t)}.
\]
These barriers satisfy (T23) exactly, while retaining the prescribed activity and the common \(\nu\). No subsequent common barrier shift is needed. The all-rate upper bound in Theorem T2 remains valid for this subclass, and the same lower construction lies in it, proving the claimed equality. \(\square\)

The activity range (T25) is sufficient, not asserted maximal. Nor is an arbitrary fixed prefactor compatible with an arbitrary activity budget. Outside (T25) this note makes no equality claim for the restricted Arrhenius optimum.

### 21.6. A sharp leading barrier-span cost

For the fixed data and either unconstrained positive-barrier representation or the physically constrained class of Section 21.5, define the barrier span

\[
 S(B)=\max_{e\in E}B_e-\min_{e\in E}B_e
     =\beta^{-1}\log(c_{\max}/c_{\min}).
 \tag{T26}
\]

In the Section 21.5 class, retain the fixed common prefactor and activity range (T25). Let \(S_{\min}(R)\) be the infimum of this span among exactly suppressing admissible generators with first spectral ratio at least \(R\).

**Theorem T4 (sharp logarithmic leading cost).**

\[
 \boxed{\ S_{\min}(R)=\beta^{-1}\log R+O(1)
          \quad(R\to\infty).\ }
 \tag{T27}
\]

The \(O(1)\) constant may depend on the fixed data, activity and prefactor. This determines the leading coefficient, not the exact finite-\(R\) optimum.

**Universal lower bound.** Let \(H_{\mathbf1}\) have unit conductance on each cycle edge. Quadratic-form comparison gives
\[
 c_{\min}H_{\mathbf1}\preceq H_c
            \preceq c_{\max}H_{\mathbf1}.
\]
By min–max,
\[
 \frac{\lambda_2(H_c)}{\lambda_1(H_c)}
 \le K\,\frac{c_{\max}}{c_{\min}},\qquad
 K=\frac{\lambda_2(H_{\mathbf1})}
          {\lambda_1(H_{\mathbf1})}<\infty.
 \tag{T28}
\]
Thus \(S(B)\ge\beta^{-1}(\log R-\log K)\), regardless of the cancellation condition. An optional coarse explicit replacement is \(K\le6/\pi_{\min}\): the unit-conductance connected graph has gap at least \(2/3\) by a spanning-tree path bound, and its largest rate is at most \(4/\pi_{\min}\).

**Matching upper bound.** In the family (T12), both internal conductances are positive constants times \(1/t\) to leading order, and both cross conductances tend to positive constants. Therefore \(c_{\max}/c_{\min}=O(1/t)\), also after the common activity normalization. The spectral ratio is at least \(1+k/t\). For large requested \(R\), take \(t=k/(R-1)\), which lies in \((0,1]\) and eventually inside the physically allowed interval from Corollary T3. This gives ratio at least \(R\) and \(S(B)\le\beta^{-1}\log R+O(1)\). Together with (T28), it proves (T27). \(\square\)

The barrier span diverges even though the normalized internal conductances and the absolute fast rate approach finite positive limits. The diverging barriers are on the cross edges, whose conductances tend to zero. This explicitly distinguishes relative spectral acceleration from unlimited absolute speed.

### 21.7. Exact algebra and novelty boundaries

All numerical-looking constants in this note are exact radicals or rationals. The following rational isolating intervals suffice for elementary sign decisions:
\[
 7/5<\sqrt2<3/2,\quad
 17/10<\sqrt3<7/4,\quad
 12/5<\sqrt6<5/2.
\]
They follow by squaring positive endpoints. These intervals certify positivity, probability ordering, \(0<a<b\), and the displayed nonempty parameter ranges. The formula identities require exact algebra, not floating-point fitting.

Inverse eigenvector flows, two-block spectral separation, and semidefinite eigenvalue comparison are established tools. The example's candidate new content is its fixed nondegenerate Gibbs pair, impossibility on every supporting tree and for every fixed block-constant slow projection, an explicit variable-eigenvector cycle realization, the all-kinetics single-target sharp activity ceiling, and its simultaneous realization under one fixed Arrhenius prefactor with genuine barrier lower bounds. The logarithmic span coefficient is exact for this fixed instance. No priority claim is made.

The initial target is colder than the bath because its inverse temperature is \(2\beta\). The claim is exact thermal slow-mode suppression and rate/resource optimization. It does not by itself establish a finite-time Mpemba crossing between two initially ordered distances, a nonlinear chemical realization, a quantum effect, or an experimentally optimal device.


## 22. Exact cancellation of a maximal slow band

### 22.1. Statement on a corona graph

Let \(J\) be any connected simple graph on \(k\ge2\) vertices. Fix a strictly positive conductance \(b_{ij}\) on each allowed edge of \(J\). Form G by attaching one private leaf y_i to each core vertex x_i. There are 2k vertices. If J is a tree, so is G. Denote the positive stationary masses by

\[
 \pi_{x_i}=\alpha_i,\qquad \pi_{y_i}=\beta_i,
 \qquad m_i=\alpha_i+\beta_i,\qquad \sum_i m_i=1.
\]

Fix d_i>0 with d_i<beta_i and define a strictly positive preparation by

\[
 p_{x_i}=\alpha_i+d_i,\qquad p_{y_i}=\beta_i-d_i.
\]

Thus the target deviation has zero total mass on each private pair. Put

\[
 h_i=\frac{d_i}{\alpha_i}>0,\qquad
 \gamma_i=\frac{2\alpha_i\beta_i}{m_i}.
\]

The private-pair edge conductance c_i has pair relaxation rate

\[
 \nu_i=c_i\left(\alpha_i^{-1}+\beta_i^{-1}\right),
 \quad c_i=\frac{\alpha_i\beta_i}{m_i}\nu_i.
\]

**Theorem M1 (a whole slow band can be cancelled exactly).** Choose any \(\ell>0\) and fix \(\nu_k(t)=h_k/\ell\). There are \(\eta>0\) and real-analytic positive functions \(\nu_i(t)\), \(1\le i<k\), for \(|t|<\eta\), with

\[
 \nu_i(0)=h_i/\ell,
\]

such that the reversible generator H(t) with private conductances c_i(t)=alpha_i beta_i nu_i(t)/m_i and core conductances t b_ij satisfies, for every sufficiently small t>0:

1. Every allowed edge has positive conductance and the chain is irreducible.
2. All the first k-1 nonconstant modes have exactly zero overlap with p-pi; this is exact subspace orthogonality, including possible degeneracies inside the slow band.
3. Writing the spectrum in nondecreasing order as \(0=\lambda_0(t)<\lambda_1(t)\le\cdots\), we have

\[
 \lambda_k(t)\longrightarrow \min_i\frac{h_i}{\ell}>0,
 \qquad
 \frac{\lambda_{k-1}(t)}{t}\longrightarrow
 \mu_{\max}>0,
\]

where mu_max is the largest eigenvalue of M^{-1/2} L M^{-1/2}, M=diag(m_i), and L is the ordinary weighted Laplacian of J with weights b_ij. Consequently

\[
 \frac{\lambda_k(t)}{\lambda_{k-1}(t)}
 \sim \frac{\min_i h_i}{\ell\mu_{\max}t}\to\infty.
 \tag{M1}
\]

4. The entire slow subspace moves with t. If the h_i are not all equal, the target density deviation is not an eigenvector of any full-support generator on this corona, including the constructed family. The result therefore genuinely concerns simultaneous cancellation of a band; it does not reduce to keeping one target eigenvector fast.

The scalar rate functions need not have a known elementary closed form. Their germ is specified uniquely by the explicit finite polynomial system below after fixing nu_k. For rational input data, that system has rational coefficients and its Taylor coefficients can be computed recursively by rational linear algebra. The existence theorem does not assert a uniform or numerically explicit eta over all inputs.

### 22.2. A rational-coordinate proof with a nonsingular Jacobian

For a function f on the vertices write its pair coordinates as

\[
 f(x_i)=a_i+\frac{\beta_i}{m_i}z_i,
 \qquad
 f(y_i)=a_i-\frac{\alpha_i}{m_i}z_i.
 \tag{M2}
\]

Thus a_i is the pi-conditional mean on the pair and z_i is the value difference. These coordinates are orthogonal, with squared norm

\[
 \|f\|_\pi^2=a^TMa+z^TWz,
 \qquad W=\operatorname{diag}(\alpha_i\beta_i/m_i).
\]

Put T=diag(beta_i/m_i), D_alpha=diag(alpha_i), and define

\[
 A_{00}=M^{-1}L,\quad A_{01}=M^{-1}LT,
 \quad A_{10}=D_\alpha^{-1}L,\quad
 A_{11}=D_\alpha^{-1}LT.
\]

The matrix of H(t) in these coordinates is

\[
 \begin{pmatrix}
 tA_{00}&tA_{01}\\
 tA_{10}&D_\nu+tA_{11}
 \end{pmatrix},\qquad D_\nu=\operatorname{diag}(\nu_i).
 \tag{M3}
\]

Although this matrix need not be symmetric in Euclidean coordinates, it is self-adjoint for the positive Gram matrix diag(M,W). Formula (M3) follows directly from the core energy (a+Tz)^T L(a+Tz) and the private-pair energy sum_i c_i z_i^2; it does not assume spectral properties of the target.

We seek a k-dimensional invariant graph z=tY a. Substituting it in (M3) gives the polynomial matrix equation

\[
 \mathcal R(Y,\nu,t):=
 D_\nu Y+A_{10}
 +t(A_{11}Y-YA_{00})-t^2YA_{01}Y=0.
 \tag{M4}
\]

The target g=p/pi-1 has pair mean zero and pair difference g_z,i=d_i m_i/(alpha_i beta_i). Since W g_z=d, its inner product with the graph vector (a,tYa) is

\[
 \langle g,(a,tYa)\rangle_\pi=t\,d^TYa.
\]

Consequently exact cancellation against the graph is equivalent to

\[
 Y^T d=0. \tag{M5}
\]

There is only k-1 independent scalar equations in (M5) along solutions of (M4). Indeed, A00 1=A10 1=0, so (M4) times 1 gives

\[
 (D_\nu+tA_{11}-t^2YA_{01})Y1=0.
\]

The matrix in parentheses is invertible near t=0 and positive nu. Thus Y1=0 there, and 1^T Y^T d=0. It is enough to impose the first k-1 coordinates of (M5).

At t=0, equation (M4) uniquely gives

\[
 Y_0(\nu)=-D_\nu^{-1}A_{10},
 \qquad Y_0(\nu)^Td=-L(h_i/\nu_i)_{i=1}^k.
 \tag{M6}
\]

Set nu_i^0=h_i/ell. The last expression is -ell L1=0. Regard the k^2 entries of Y and nu_1,...,nu_{k-1} as unknowns, fix nu_k=nu_k^0, and use the k^2 equations (M4) and the first k-1 equations (M5). This is a square real polynomial system with t as parameter.

Its derivative in Y in the first block of equations is left multiplication by D_nu^0, hence invertible. Eliminating this block reduces the full Jacobian test to the derivative of the first k-1 coordinates of -L(h/nu). This Schur complement is exactly

\[
 J=L_{II}\operatorname{diag}\left(
 \frac{h_i}{(\nu_i^0)^2}:i\in I\right),
 \qquad I=\{1,\ldots,k-1\}. \tag{M7}
\]

The grounded Laplacian L_II is positive definite: extending x in R^{k-1} by x_k=0 gives x^T L_II x=sum_edges b_ij(x_i-x_j)^2, and its vanishing forces the extended vector constant on connected J, hence zero. Every diagonal factor in (M7) is positive. Therefore det J>0 and the full Jacobian is nonsingular.

The finite-dimensional real-analytic implicit function theorem now supplies unique analytic Y(t) and nu_i(t) in a neighborhood of this initial solution. Positivity of nu_i persists after shrinking the neighborhood. Equations (M4) and (M5) hold exactly, not just to a finite perturbation order. This proves the existence of an exactly target-orthogonal invariant k-dimensional graph.

It remains to prove that this graph is the actual slow subspace. At t=0, H has k zero eigenvalues and k positive eigenvalues nu_i^0. The core term is positive semidefinite. Hence, for positive t in the established neighborhood, the min-max principle gives

\[
 \lambda_k(H(t))\ge\min_i\nu_i(t).
\]

Testing the k-dimensional pair-constant subspace gives

\[
 \lambda_{k-1}(H(t))\le t\mu_{\max}.
\]

The invariant graph tends to the pair-constant subspace and the matrix representing its restriction is

\[
 t(A_{00}+tA_{01}Y(t)). \tag{M8}
\]

Its eigenvalues tend to zero and, for sufficiently small t, lie below min_i nu_i(t). Thus it is precisely the spectral subspace for lambda_0,...,lambda_{k-1}, not an arbitrary invariant subspace. Positivity of all rates and connectivity give a unique constant zero eigenvector. Continuity of the remaining eigenvalues proves lambda_k->min nu_i^0. Dividing (M8) by t and using its convergence to A00 proves the asserted slow-rate limit; A00 is similar to M^{-1/2}LM^{-1/2}. This establishes statements 1–3 of Theorem M1.

Finally, Y(0)=-D_nu^(-1)D_alpha^(-1)L is nonzero whenever k>=2 and J is connected. Therefore the graph z=tY(t)a is not fixed near zero. If g itself were an eigenvector with eigenvalue lambda, its nonzero value on leaf y_i forces nu_i=lambda at every private pair. At a core vertex the remaining eigenvalue equation is then (L_c h)_i=0, where L_c is the connected core weighted Laplacian of that generator. It follows that all h_i are equal. Its contrapositive proves statement 4. QED.

### 22.3. Explicit first derivative and exact diagnostics

The first rate correction is also available using only a grounded Laplacian solve. Define

\[
 w_i=\frac{h_i}{(\nu_i^0)^2}=\frac{\ell^2}{h_i},
 \qquad q=M^{-1}Lw.
\]

Then the branch fixed by nu_k(t)=nu_k^0 satisfies

\[
 \nu_i'(0)=\frac{q_i-q_k}{w_i},\quad i<k,
 \qquad \nu_k'(0)=0. \tag{M9}
\]

To verify this formula, first differentiate (M4) holding nu fixed. At t=0,

\[
 Y_t=D_\nu^{-1}A_{11}D_\nu^{-1}A_{10}
       -D_\nu^{-2}A_{10}A_{00}.
\]

The first term contributes zero to Y_t^T d, because A11^T D_nu^(-1)d=T L(h/nu)=ell T L1=0. The second contributes -L M^(-1)Lw. Including the derivatives of nu in (M6) yields

\[
 L\operatorname{diag}(w)\nu'(0)-L M^{-1}Lw=0.
\]

Since ker L=span{1} and nu_k'(0)=0, formula (M9) follows. This identity is a useful independent finite symbolic check of all coordinate and sign conventions. Numerical solutions of (M4)–(M5) at small positive t are finite diagnostics only; their residuals do not replace the implicit-function proof.

### 22.4. General rooted modules and the Poisson-potential mechanism

The private pairs are not essential for exact multi-mode existence. Let G be formed from k pairwise disjoint connected modules C_i, each with at least two vertices and one designated root o_i. All edges between modules join their designated roots, and the resulting core graph J is connected. Inside module i fix any strictly positive reversible Laplacian A_i with the given unnormalized stationary masses, and allow its whole internal rate scale s_i to vary.

Fix a preparation whose deviation delta has zero sum on each C_i, is strictly positive at o_i, and strictly negative at every other vertex of C_i. Write g=delta/pi. Let h_i=A_i^+g_i be the unique internal Poisson solution of conditional mean zero, and let v_i=h_i(o_i).

**Lemma M4.1.** Every v_i is strictly positive.

Proof. The internal conductance equation is L_i h_i=delta_i. At every nonroot vertex the right side is negative, so that vertex cannot be a global maximum: at a maximum the Laplacian coordinate is nonnegative. Hence the unique possible location of the maximum is the root. The solution is nonconstant, since delta_i is nonzero. Its positive-mass weighted mean is zero, so its maximum is strictly positive. QED.

**Theorem M4.2 (rooted-module band cancellation).** For every ell>0, taking s_i^0=v_i/ell and fixing s_k=s_k^0, there are positive analytic internal scales s_i(t) for small t and core conductances t b_e such that the first k-1 nonconstant modes are all exactly suppressed and lambda_k/lambda_{k-1}->infinity.

Proof. Decompose L^2(pi) into the k-dimensional conditional-constant space S and its orthogonal complement F. The internal Laplacian A(s) vanishes on S and is positive definite on F. The core Laplacian B produces the same invariant-graph Riccati equation, with the lower-right internal diagonal D_nu in (M4) replaced by A_F(s). It is invertible, so the graph is analytic. The first-order exact-orthogonality map, in block mass coordinates, is the negative block sum of B A(s)^+g. Since B acts only on roots, this is

\[
 -L(v_i/s_i)_{i=1}^k.
\]

At s_i=v_i/ell it vanishes. Its derivative in the first k-1 scales is L_II diag(v_i/(s_i^0)^2), which is nonsingular by Lemma M4.1 and the grounded-Laplacian argument. The same joint implicit-function theorem supplies exact, not first-order, cancellation. Positivity, irreducibility, and spectral ordering follow exactly as above, with the positive minimum internal fast eigenvalue in place of min nu_i. QED.

This theorem includes arbitrary internally connected rooted trees, not just stars, paths, or paired symmetric copies. Only one scalar rate scale per module is adjusted. The underlying mechanism is equality of the internal inverse-Poisson potentials at the physical intermodule ports. Directly balancing the preparation masses is necessary but does not enforce this potential matching; solving the full invariant-graph equations is what corrects every higher-order leakage term.

### 22.5. Genuine nondegenerate Gibbs realizations for every k

The following exact Gibbs family realizes the hypotheses of Theorem M1. Fix distinct rational theta_i in (0,1/3), i=1,...,k. Define

\[
 \tau=\left(2\sum_i\frac1{1+\theta_i^2}\right)^{-1},
 \quad
 \alpha_i=\frac{\tau(1+\theta_i)}{1+\theta_i^2},
 \quad
 \beta_i=\frac{\tau(1-\theta_i)}{1+\theta_i^2}.
 \tag{M10}
\]

These masses sum to one, and each pair satisfies

\[
 \alpha_i^2+\beta_i^2=\tau(\alpha_i+\beta_i).
\]

Consequently sum_v pi_v^2=tau. On the finite energy landscape E_v=-(log pi_v)/beta_b, beta_b>0, the bath distribution is exactly pi and the preparation at beta_t=2 beta_b is

\[
 p_v=\frac{\pi_v^2}{\tau}.
\]

It preserves each pair mass, and

\[
 p_{x_i}-\alpha_i=-(p_{y_i}-\beta_i)
 =d_i=\frac{\tau\theta_i(1-\theta_i^2)}{(1+\theta_i^2)^2}>0.
 \tag{M11}
\]

Strict positivity of p_y gives d_i<beta_i. Moreover alpha_i>tau>beta_i. The function (1+theta)/(1+theta^2) is strictly increasing for theta<sqrt(2)-1, while (1-theta)/(1+theta^2) is strictly decreasing on (0,1/3). Thus all 2k masses, and hence all 2k energies, are distinct. Their core density deviations are

\[
 h_i=d_i/\alpha_i=\frac{\theta_i(1-\theta_i)}{1+\theta_i^2},
\]

which are strictly increasing on (0,1/3), so they are not all equal. Theorem M1 therefore gives a genuine single nonbath-temperature Gibbs preparation on any chosen k-core corona graph, including every chosen core tree, which exactly suppresses all k-1 slow modes for arbitrarily large band separation. The target is not itself an eigenvector.

No special equality of energy levels, duplicated modules, identical local masses, or complete preparation span is used. The dimension and temperature are fixed for each realization. This does not assert a dimension-uniform implicit radius or a thermodynamic-limit theorem.

### 22.6. A sharp bound on how many modes can be separated and cancelled

**Proposition M6.1.** Fix any finite connected graph and one preparation with delta_v!=0 at every vertex. If exact suppression of r slow nonconstant modes with lambda_(r+1)/lambda_r->infinity is possible, then

\[
 r\le\lfloor n/2\rfloor-1. \tag{M12}
\]

Proof. The inherited graph-partition approximation theorem supplies a subsequential connected balanced partition into r+1 blocks. A balanced block cannot be a singleton when every delta_v is nonzero. Thus n>=2(r+1). QED.

For every even n=2k>=4, the genuine Gibbs tree construction (M10)–(M11) attains equality in (M12). Thus the maximum number of simultaneously cancelled, asymptotically separated slow modes is attained on sparse trees within a nondegenerate fixed-energy Gibbs family. This is a consequence of the new exact construction and the inherited necessary partition condition; the partition condition itself is not a new contribution.

For odd \(n\ge5\), Theorem M4.2 provides the same count with one three-vertex module and all others pairs. The restriction n>=5 retains k>=2 and a nonempty slow band; n=3 would give r=0, outside the band-ratio definition used here. A genuine Gibbs construction is also available: choose distinct positive numbers x_v, one >1 per module and all other module values <1, satisfying sum_(v in C) x_v^2=sum_(v in C)x_v. Such pair modules are given by (M10) after removing the common tau. For a three-vertex module choose two distinct u,v in (0,1), and take the root value x=(1+sqrt(1+4[u(1-u)+v(1-v)]))/2>1. Avoiding finitely many coincidences makes all values distinct. Set tau=1/sum_v x_v and pi_v=tau x_v. Then sum pi_v^2=tau and beta_t=2 beta_b again gives p_v=pi_v^2/tau with precisely the required signs and block balances. The maximum-principle and rooted-module theorem apply. This odd-dimensional extension is an existence argument, not a rational parametrization of all such Gibbs data.

The nonzero-deviation hypothesis is essential to (M12): an exactly balanced singleton can occur when one delta_v=0. The present statement makes no claim about the optimum count in that exceptional class.

### 22.7. Scope of this contribution

Proved here: an exact analytic construction on all connected core corona graphs; a general rooted-module construction; genuine nondegenerate Gibbs realizations of every even and odd module count; the maximal generic nonzero-deviation slow-band count; and the matching construction required by the whole-conductance-class activity ceiling.

Not proved here: a necessary-and-sufficient classification for all graphs and arbitrary preparation families at r>=2; uniform finite-radius numerical bounds; a prescribed finite-ratio optimality formula; or universal simultaneous control of arbitrary multiple independent preparations. The result does not flatten all slow eigenvalues to one; their leading spectrum is that of the chosen core graph with block masses. The polynomial system is an explicit mechanism and a locally unique exact continuation, not a claim that general semialgebraic feasibility alone solves the physical question.

The real-analytic implicit function theorem, invariant-subspace graph/Riccati equations, the min-max principle, grounded-Laplacian positivity, and Poisson potentials are established tools. Multiple-mode suppression and weakly coupled slow manifolds also precede this work [24–26]. The statement here keeps the preparation and equilibrium fixed, changes supported reversible rates, and gives exact cancellation at each sufficiently small positive coupling. It does not assert global priority for the underlying mechanisms.

## 23. Preparation-locked activity costs for corona networks

### 23.1. Model and notation

Let J be any connected simple graph on k >= 2 vertices. Its corona G has a core vertex x_i and a private leaf y_i for each i; its edges are x_i y_i and the core edges x_i x_j in J. Thus n=2k. Fix a strictly positive equilibrium law

\[
 \pi_{x_i}=\alpha_i,\qquad \pi_{y_i}=\beta_i,\qquad
 m_i=\alpha_i+\beta_i,\qquad \sum_i m_i=1.
\]

Here beta_i denotes a probability, not inverse temperature. A fixed strictly positive preparation has deviations

\[
 p_{x_i}-\alpha_i=d_i>0,\qquad
 p_{y_i}-\beta_i=-d_i,\qquad 0<d_i<\beta_i.
\]

Set g=p/pi-1, chi=||g||_pi, h_i=d_i/alpha_i, h_*=min_i h_i, and

\[
 \gamma_i=\frac{2\alpha_i\beta_i}{m_i},\qquad
 G_h=\sum_i\gamma_i h_i.
\tag{P1}
\]

Every allowed generator is reversible for pi. Its private-edge conductance is c_i>0, its core-edge conductances w_ij>=0 have connected positive support, and

\[
 \nu_i=\frac{c_i m_i}{\alpha_i\beta_i},\qquad
 \mathcal A(H)=\sum_i\gamma_i\nu_i+2\sum_{ij\in E(J)}w_{ij}.
\tag{P2}
\]

The nu_i are the nonzero rates of the isolated two-state blocks. The full spectrum is indexed 0=lambda_0<lambda_1<=...<=lambda_{2k-1}. Write a=lambda_{k-1}, b=lambda_k, R_H=b/a>1, and let P contain the first k eigenvectors, including constants. Exact simultaneous suppression means Pg=0. No equality of the k-1 nonconstant slow eigenvalues is assumed, and g is not required to be an eigenvector.

### 23.2. An exact Poisson identity

**Lemma P1 (all core potentials coincide).** Let H be any connected supported generator, and let u be the unique mean-zero solution of Hu=g. Then there is a scalar z such that

\[
 u_{x_i}=z,\qquad u_{y_i}=z-\frac{d_i}{c_i},\qquad
 (Cu)|_{\{x_i,y_i\}}=z-\frac{h_i}{\nu_i},
\tag{P3}
\]

where C is conditional averaging onto the private pairs. This holds regardless of exact suppression or scale separation.

**Proof.** Multiply the generator equation at each state by its equilibrium mass. The leaf equation reads c_i(u_{y_i}-u_{x_i})=-d_i. The sum of the core and leaf equations of pair i has right side d_i-d_i=0, and the private-edge currents cancel. Hence sum_j w_ij(u_{x_i}-u_{x_j})=0. A connected weighted graph has only constant harmonic functions: multiplying by u_{x_i} and summing gives sum_{ij}w_ij(u_{x_i}-u_{x_j})^2=0. Thus all core values are one z. Averaging the displayed leaf expression with masses alpha_i,beta_i gives z-beta_i d_i/(m_i c_i)=z-h_i/nu_i. This proves (P3). QED.

This identity concerns a Poisson solution, not merely the preparation vector. Its utility is that exact spectral suppression is preserved by H inverse on the mean-zero space.

### 23.3. Unique limiting partition and quantitative rate locking

**Lemma P2 (unique balanced connected k-partition).** The private pairs form the only connected k-block partition of G balanced by p and pi.

**Proof.** Since all d_i are nonzero, no singleton is balanced. A balanced partition into k blocks of 2k states must therefore have exactly two states in every block. A private leaf has only its own core as a neighbor, so any connected block containing that leaf must be its private pair. These k pairs exhaust the vertices. QED.

In fact every connected k-partition other than these pairs has a singleton, even without requiring balance: if all blocks had size at least two, all would have size two, and every leaf would again force its private pair. Therefore, writing pi_max=max_v pi_v and d_*=min_i d_i,

\[
 \Delta(\mathcal D)\ge\frac{d_*}{\chi\sqrt{\pi_{\max}}}
\tag{P4}
\]

for every other connected k-partition. Delta is the relative L2 block-mass discrepancy in Section 1, with a single preparation.

Put K=(2k-1)^2/(2 pi_min), m_*=min_i m_i. For exact suppression and

\[
 R_H>K\max\left\{1,\frac{\chi\sqrt{\pi_{\max}}}{d_*}\right\},
\tag{P5}
\]

the strong-edge partition in Sections 2–3 is necessarily the private-pair partition C. Indeed its discrepancy is at most K/R_H, whereas (P4) excludes all alternatives. Consequently

\[
 \|P-C\|\le K/R_H,\qquad
 \|H_{\rm core}\|\le Ka,\qquad
 \min_i\nu_i\ge b-Ka.
\tag{P6}
\]

The second bound follows because all inter-pair edges are weak for that strong-edge graph. The final bound is Weyl's inequality applied to H=H_pair+H_core, since H_pair has k zeros and positive eigenvalues nu_i. Neither bound assumes lumpability.

Since Pg=0, spectral calculus gives Pu=0 and ||u||<=chi/b. Applying C-P to u and (P3) gives

\[
 \left|bz-\frac{b h_i}{\nu_i}\right|
 \le\frac{K\chi}{R_H\sqrt{m_i}}.
\tag{P7}
\]

This is a finite-ratio locking inequality for every supported generator. It allows arbitrarily unequal or hierarchical positive core-edge conductances.

### 23.4. Sharp fixed-activity law over all allowed rates

Fix A0>0. For R>1 let B_J(R,A0) be the supremum of b over all exactly suppressing supported generators of activity exactly A0 with R_H>=R. We use the convention that the supremum is over a nonempty class for all sufficiently large R, as guaranteed by Theorem M1.

**Theorem P3 (preparation-locked sharp activity ceiling).**

\[
 \boxed{\quad\lim_{R\to\infty}B_J(R,A_0)
       =\frac{A_0 h_*}{G_h}.\quad}
\tag{P8}
\]

The same limit holds when every core edge allowed by J must have positive conductance. It is independent of the chosen connected core topology, but depends on the fixed preparation through every h_i.

For every R satisfying (P5) with R in place of R_H,

\[
 B_J(R,A_0)\le
 \frac{A_0}{G_h}
 \left(\frac{h_*}{1-K/R}
       +\frac{2K\chi}{R\sqrt{m_*}}\right).
\tag{P9}
\]

**Proof of the upper bound.** By (P6), nu_i/b>=1-K/R. Choose i_* with h_i*=h_*. Equation (P7) implies, for every i,

\[
 \frac{b h_i}{\nu_i}
 \le \frac{b h_*}{\nu_{i_*}}
       +\frac{2K\chi}{R\sqrt{m_*}}
 \le \frac{h_*}{1-K/R}
       +\frac{2K\chi}{R\sqrt{m_*}}=:D_R.
\]

Thus nu_i>=b h_i/D_R. The activity identity (P2) yields A0>=sum_i gamma_i nu_i>=b G_h/D_R, proving (P9) and the upper limit in (P8). This directly controls all generators, not only an analytic construction or a chosen symmetric family.

**Proof of attainment.** Theorem M1 in Section 22 gives, for any fixed positive conductance vector on the core J, a full-support family with core conductances epsilon w_ij, private-pair rates nu_i(epsilon)=h_i+O(epsilon), exact Pg=0, largest slow rate a(epsilon)=epsilon lambda_max(L_quot)+O(epsilon^2), and smallest fast rate b(epsilon)=h_*+O(epsilon). Here L_quot is the connected core Laplacian on block masses m_i and lambda_max(L_quot)>0. Its activity is G_h+O(epsilon). Multiply the entire generator by A0/A(epsilon). This preserves pi, the preparation, exact suppression and the spectral ratio, enforces activity exactly A0, and gives b(epsilon)->A0 h_*/G_h and R_H->infinity. For every sufficiently large required R choose epsilon sufficiently small. This proves the lower limit and both support conventions. QED.

The unconstrained internal fastest-mixing cost of these same pairs is G_0=sum_i gamma_i. Consequently the ratio of the exact-suppression ceiling to the free pair ceiling A0/G_0 equals

\[
 \mathfrak p=\frac{h_*\sum_i\gamma_i}{\sum_i\gamma_i h_i}\le1.
\tag{P10}
\]

Equality holds exactly when every h_i=h_*. Otherwise the preparation imposes a strict resource loss, even though its mass matches every limiting block perfectly. With fixed pi and h_1 tending to zero while the other h_i remain uniformly bounded away from zero and each preparation remains positive, this ratio tends to zero. Each fixed positive member still permits arbitrarily large spectral separation. Balanced block masses and feasibility therefore do not determine an absolute-speed guarantee.

### 23.5. Thermal realizations and dimensional scope

The nondegenerate Gibbs construction in Section 22.5 gives every even size \(n=2k\ge4\) in the present corona class. It fixes one energy landscape and the bath/preparation inverse temperatures \(\beta_b,2\beta_b\). All state probabilities are positive, all energies are distinct, and all \(d_i>0\). Equations (M10)–(M11) give
\[
h_i=\frac{\theta_i(1-\theta_i)}{1+\theta_i^2}.
\]
Thus Theorems P3–P4 apply to a genuine fixed thermal preparation in every such dimension. The odd-size construction in Section 22.6, for \(n\ge5\), proves exact band cancellation through general rooted modules; the closed corona resource formula does not claim that larger class.

Taking one \(\theta_i\downarrow0\) in the even construction makes the penalty (P10) tend to zero, but also approaches an energy degeneracy. Section 24 supplies a six-state thermal resource singularity with a uniform positive energy spacing, removing this limitation for the one-slow-mode tree problem.

### 23.6. Fixed common prefactor and physical barrier lower bounds

Fix beta_b>0, attempt frequency nu_att>0, and energies giving pi_v=e^(-beta_b E_v)/Z. A symmetric finite transition-state barrier B_e satisfies

\[
 q_{uv}=\nu_{\rm att}e^{-\beta_b(B_e-E_u)},\qquad
 c_e=\frac{\nu_{\rm att}}Z e^{-\beta_b B_e}.
\]

Thus B_e>=max(E_u,E_v) is exactly c_e<=kappa_e, where

\[
 \kappa_{uv}=\nu_{\rm att}\min(\pi_u,\pi_v).
\tag{P13}
\]

Let kappa_i be the private-edge cap and set

\[
 s_{\max}=\min_i\frac{2\kappa_i}{\gamma_i h_i},\qquad
 A_{\rm crit}=G_h s_{\max}.
\tag{P14}
\]

**Theorem P4 (joint physical attainability and capacity boundary).** If 0<A0<Acrit, the sharp fixed-activity ceiling (P8) is attainable as a limit in the full-support common-prefactor Arrhenius class satisfying all physical barrier lower bounds. If A0>Acrit, no sequence in that class of activity exactly A0, exact suppression and diverging R_H exists. The equality case A0=Acrit is not classified here.

**Proof of the constructive assertion.** The activity-normalized analytic family in P3 has private conductance limit c_i^0=(A0/G_h) gamma_i h_i/2. Strict A0<Acrit makes all these limits strictly below kappa_i. All positive core conductances tend to zero. Therefore every allowed edge respects its cap for sufficiently small epsilon, while activity remains exactly A0. Define each B_e by the logarithm above; all barriers are finite, symmetric, and satisfy their lower bounds at the same fixed nu_att. No additional common barrier shift is made.

**Proof of impossibility above the threshold.** We first prove that every fixed-activity exact sequence with diverging ratio has the same positive internal-rate limit. The activity bounds all conductances and hence all eigenvalues. Under (P5), each core edge is weak, with conductance at most (n-1)a/4. Because a=b/R_H tends to zero, total core activity tends to zero.

For the Poisson vector in P3 put t_i=h_i/nu_i>0. Its global mean-zero condition gives z=sum_i m_i t_i. Its decomposition into pair means and pair fluctuations yields the exact identity

\[
 \|Cu\|_\pi^2=\operatorname{Var}_m(t),\qquad
 \|u\|_\pi^2=\operatorname{Var}_m(t)
     +\sum_i\frac{\alpha_i m_i}{\beta_i}t_i^2.
\tag{P16}
\]

Indeed the fluctuation on pair i is g_i/nu_i, whose squared norm is d_i^2(1/alpha_i+1/beta_i)/nu_i^2=(alpha_i m_i/beta_i)t_i^2. Orthogonality makes the squared norms add. Since Pu=0, (P6) implies ||Cu||<=K||u||/R_H. Normalize t by t_max=max_i t_i. The normalized vectors lie in [0,1]^k with maximum one. Equation (P16) shows their weighted variance tends to zero. Every subsequential limit is therefore constant, and its maximum is one; all normalized coordinates tend to one. Thus nu_i/(s h_i)->1 simultaneously, where s=1/t_max may initially depend on the sequence. The activity identity, vanishing core activity and G_h>0 force s->A0/G_h. Consequently

\[
 \nu_i\longrightarrow \frac{A_0 h_i}{G_h},\qquad
 c_i\longrightarrow\frac{A_0\gamma_i h_i}{2G_h}.
\tag{P17}
\]

The smallest fast rate also tends to A0 h_*/G_h, by eigenvalue continuity as all core conductances vanish. In particular the proof does not assume a positive limiting fast rate, and rules out an attempt to evade the capacity threshold by collapsing only the smallest fast rate. Applying the internal caps c_i<=kappa_i to (P17) gives A0<=Acrit. This contradicts A0>Acrit. QED.

**Corollary P4.1 (all-rate rigidity).** Equation (P17) and the corresponding fast-rate limit hold for every exactly suppressing fixed-activity sequence with R_H tending to infinity, even without Arrhenius caps. Thus P8 is stronger than a matching pair of construction and upper bound: every such sequence has the same limiting private-edge rates and the same limiting absolute fast rate. Core topologies and relative core-edge scales may differ; no uniqueness of their vanishing rates is claimed.

### 23.7. Sharp leading barrier-span cost in the attainable range

For fixed 0<A0<Acrit, let S(R) be the infimum of barrier span max B_e-min B_e over the same full-support physical class with exact suppression, activity exactly A0, and R_H>=R. Then

\[
 S(R)=\frac{\log R}{\beta_b}+O(1)\quad(R\to\infty).
\tag{P15}
\]

**Proof.** Let c_min,c_max denote the minimum and maximum allowed conductances and d_max the maximum graph degree. A spanning-tree path bound gives lambda_1>=4c_min/(n-1), while the energy inequality gives lambda_max<=2d_max c_max/pi_min. Since lambda_{k-1}>=lambda_1 and lambda_k<=lambda_max,

\[
 R_H\le\frac{(n-1)d_{\max}}{2\pi_{\min}}\frac{c_{\max}}{c_{\min}}.
\]

Taking logarithms and using beta_b span=log(c_max/c_min) proves S(R)>=beta_b^(-1)log R-O(1). This form comparison is inherited from the baseline barrier argument, not a separately new inequality.

For the analytic physical family, internal private conductances converge to positive constants and every core conductance is epsilon times a positive constant, with a common smooth normalization bounded above and below. The quotient first-order matrix is a connected Laplacian, so a(epsilon)=epsilon a_1+O(epsilon^2), a_1>0, while b(epsilon)=b_0+O(epsilon), b_0>0. Hence R_H(epsilon)=b_0/(a_1 epsilon)+O(1) and span=beta_b^(-1)log(1/epsilon)+O(1). Choosing epsilon=c/R with one sufficiently small fixed c ensures R_H>=R for all sufficiently large R and gives the upper bound in (P15). QED.

### 23.8. Scope

Theorem M1 supplies the exact existence assertion. P9 supplies an effective all-rate finite-ratio bound; it is not the exact full finite-R optimum. P8 optimizes a spectral decay exponent rather than the first crossing time between thermal trajectories. The class allows independent control of every symmetric barrier and assumes time-independent, finite-state detailed balance. No claims are made about nonlinear reactions, coherent quantum dynamics, bounded maximum barrier height, or external experimental realization. The earlier results keep their original hypotheses and scope.

## 24. Exact preparation costs on trees

### 24.1. Relation to the preceding results

The preceding sections establish the arbitrary-family tree feasibility criterion
(Theorem 17), the complete-family activity ceiling (Theorem 14), the
paired-network finite-ratio formula (Theorem 15), and the sharp activity limit
for an incomplete-family Gibbs cycle (Theorem T2). The analysis below uses these
results together with classical tree edge-flux inverse eigenvector identities
[16], tree variance coordinates, inversion of positive definite matrix order,
fastest-mixing semidefinite optimization [10], and convex duality.

For an arbitrary finite preparation family on an arbitrary fixed tree, we prove
that the exact large-spectral-ratio optimum over all supported reversible
kinetics is a finite minimum of convex resistance programs. Every feasible
program has a unique minimizer, and its minimizer is exactly realizable by a
sequence that cancels all specified preparations. Physical rate caps also admit
an exact convex resource characterization when activity is a budget. Finally,
a preparation constraint can cause a sharp inverse-distance activity cost even
when equilibrium probabilities and genuine Gibbs energy spacings remain
uniformly nondegenerate. An explicit six-state thermal family realizes this
singularity with probability preparations.

Cancellation of the slow eigenmode is the condition studied here; these results
do not identify it with a finite-time crossing between two initial thermal
trajectories.

### 24.2. Setup and resistance geometry

Let \(T=(V,E)\) be a tree with \(n\geq 3\) vertices. Fix a strictly positive
probability law \(\pi\) and a finite family of probability preparations
\(p^{(j)}\). Write

\[
\delta_j(i)=p^{(j)}_i-\pi_i.
\]

For conductances \(c_e>0\) on every tree edge, \(H_c\) is the positive backward
Laplacian in \(L^2(\pi)\):

\[
\begin{aligned}
(H_cf)_i
  &=\frac{1}{\pi_i}\sum_{v:\,iv\in E}c_{iv}(f_i-f_v),\\
\langle f,H_cf\rangle_\pi
  &=\sum_{e=iv\in E}c_e(f_i-f_v)^2.
\end{aligned}
\]

Its stationary mean jump activity is \(\mathcal A(c)=2\sum_e c_e\). Its
eigenvalues satisfy \(0=\lambda_0<\lambda_1\leq\lambda_2\leq\cdots\), and we
impose \(\lambda_2/\lambda_1>1\). Exact suppression means that its first
nonconstant eigenvector \(f\) satisfies
\(\sum_i\delta_j(i)f_i=0\) for every \(j\). The normalization and sign of
\(f\) do not matter.

Cut an edge \(e\), obtaining connected components \(C_+\) and \(C_-\). Root
each component at its endpoint of \(e\). For
\(h\in I_e=E\setminus\{e\}\), orient \(h\) away from that root, let \(S_h\)
be the descendant subtree, and let \(\sigma_h\) be \(+1\) or \(-1\) according
to its component. Put \(m_C=\pi(C)\) and \(q_h=\pi(S_h)/m_C\). Call \(e\)
*balanced* if \(\delta_j(C_+)=0\) for every \(j\). Then both components have
zero preparation discrepancy.

For a balanced cut define the preparation matrix

\[
M^e_{jh}
  =\frac{\sigma_h\delta_j(S_h)\pi(S_h)}{m_{C(h)}}.
\tag{R1}
\]

Compared with the cone matrix in Theorem 17, \(M^e\) contains the positive mass
factor \(q_h\). Thus \(M^e r=0\) for \(r>0\) is equivalent to the preceding
tree feasibility criterion after the coordinate substitution \(d_h=q_h r_h\).

For edges \(h,\ell\) in the same component \(C\), define

\[
K^e_{h\ell}
  =\pi(S_h\cap S_\ell)
    -\frac{\pi(S_h)\pi(S_\ell)}{m_C},
\tag{R2}
\]

and set entries between different components to zero. Empty blocks are omitted
when a component is a singleton. The total matrix has size \(n-2\) and is
positive definite.

**Lemma R1 (variance and inverse-gap coordinates).** If \(c_h>0\) on \(I_e\)
and \(r_h=1/c_h\), let \(\gamma_e(c)\) be the smallest positive eigenvalue
of the disconnected internal generator. Then

\[
\gamma_e(c)\geq 1
\quad\Longleftrightarrow\quad
\operatorname{diag}(r)\preceq(K^e)^{-1}.
\tag{R3}
\]

All matrix inequalities in this section are Loewner inequalities. In
particular, every \(r\) satisfying (R3) obeys \(r_hK^e_{hh}\leq 1\).

**Proof.** Given increments \(x_h\) along the rooted edges in a component, set
the root value to zero and put
\(f_i=\sum_{h\text{ on the root-to-}i\text{ path}}x_h\). Expanding the
weighted variance gives

\[
\sum_{i\in C}\pi_i(f_i-\operatorname{mean}_C f)^2=x^T K_Cx.
\]

If this variance is zero, then \(f\) is constant. Its root value is zero, so
every increment vanishes. Hence \(K_C\) is positive definite. The Dirichlet
energy is \(x^T\operatorname{diag}(c)x\). The unit-gap condition is therefore
\(\operatorname{diag}(c)\succeq K\), equivalently
\(\operatorname{diag}(r)\preceq K^{-1}\), by the inverse-order identity for
positive definite matrices. Equivalently,
\(K^{1/2}\operatorname{diag}(r)K^{1/2}\preceq I\). Its positive rank-one
summand \(r_hK^{1/2}e_he_h^TK^{1/2}\) also lies below \(I\), yielding
\(r_hK_{hh}\leq 1\). \(\square\)

### 24.3. A convex preparation-constrained cost

For every balanced cut \(e\), define

\[
\begin{aligned}
\Gamma_e
  &=\min_r\;2\sum_{h\in I_e}\frac{1}{r_h},\\
\text{subject to}\qquad
  &r_h>0,\qquad M^e r=0,\\
  &\operatorname{diag}(r)\preceq(K^e)^{-1}.
\end{aligned}
\tag{R4}
\]

An infeasible cut has \(\Gamma_e=+\infty\). Let

\[
\Gamma_* =\min_{\text{balanced }e}\Gamma_e.
\tag{R5}
\]

If there are no balanced cuts, this minimum is defined to be \(+\infty\).

There are \(n-1\) cuts. All finite \(\Gamma_e\) are strictly positive.

**Theorem R2 (convexity, attainment, and uniqueness).** The program (R4) is
feasible if and only if the tree positive-cone criterion of Theorem 17 holds at
\(e\). Whenever feasible, its minimum is attained at a unique vector \(r^e\),
and the corresponding internal generator has gap exactly one. Its value is also
the following ordinary semidefinite-program value:

\[
\begin{aligned}
\text{minimize}\qquad &2\sum_h u_h,\\
\text{subject to}\qquad
  &Mr=0,\qquad\operatorname{diag}(r)\preceq K^{-1},\\
  &\begin{pmatrix}u_h&1\\1&r_h\end{pmatrix}\succeq0
    \quad\text{for every }h.
\end{aligned}
\tag{R6}
\]

Consequently rational \(\pi\) and preparations give rational
finite-dimensional SDP data. This does not assert that the optimizer is
rational or that exact algebraic optimization has been implemented.

**Proof.** A strictly positive vector in \(\ker M\) can be scaled down until
\(\operatorname{diag}(r)\prec K^{-1}\), so the matrix constraint causes no
additional feasibility obstruction. Conversely, a feasible vector is positive
and lies in \(\ker M\). The matrix constraint bounds every coordinate above.
On a nonempty finite objective sublevel, \(2\sum_h1/r_h\leq L\) implies
\(r_h\geq2/L\). This gives a compact positive feasible sublevel and thus
attainment. The objective is strictly convex on the positive orthant, while the
constraints define a convex set, proving uniqueness.

If the minimizing conductances have gap \(\gamma>1\), replacing \(r\) by
\(\gamma r\) keeps the homogeneous preparation constraint and, by Lemma R1,
still satisfies the unit-gap condition; it strictly reduces the objective.
Thus \(\gamma=1\). Each \(2\times2\) constraint in (R6) forces
\(r_h,u_h>0\) and \(u_hr_h\geq1\); minimizing sets \(u_h=1/r_h\). This
proves the SDP representation. \(\square\)

A convenient exact lower-bound certificate is the convex dual. With
\(X\succeq0\) and \(y\) arbitrary, set
\(z_h=X_{hh}+(M^Ty)_h\). For \(z_h\geq0\), weak duality gives

\[
\Gamma_e
\geq 2\sqrt{2}\sum_h\sqrt{z_h}
      -\operatorname{tr}(XK^{-1}).
\tag{R7}
\]

Indeed, \(2/r+zr\geq2\sqrt{2z}\), and the preparation and positive
semidefinite constraints give the stated inequality after summation. Relative
Slater holds when the positive cone is nonempty: use a small positive
\(\ker M\) vector, strict matrix slack, and strict \(2\times2\) epigraph
slack. Standard finite-dimensional conic duality then gives no duality gap.
The exact KKT equations, when a dual optimum is used, are

\[
z_h=\frac{2}{(r_h^e)^2},
\qquad
\operatorname{tr}\!\left[X\bigl(K^{-1}-\operatorname{diag}(r^e)\bigr)\right]=0,
\]

together with primal and dual feasibility. This describes a certificate; it
does not claim that the finite certificates below solve this dual.

### 24.4. The optimum over all supported kinetics

Fix \(A_0>0\). For \(R>1\), let \(B_T(R;A_0)\) be the supremum of
\(\lambda_2\) over all \(c>0\) on \(T\) such that
\(\mathcal A(c)=A_0\), \(\lambda_2/\lambda_1\geq R\), and all preparations
exactly suppress the first mode. The supremum of an empty set is defined to be
zero here. If \(\Gamma_*\) is finite, the feasible class is nonempty for every
sufficiently large \(R\).

**Theorem R3 (sharp general-tree preparation cost).**

\[
\lim_{R\to\infty}B_T(R;A_0)=\frac{A_0}{\Gamma_*}.
\tag{R8}
\]

If \(\Gamma_*=+\infty\), exact suppression with arbitrarily large ratios is
impossible. In the finite case there are constants \(C,R_0\), depending only
on the fixed input and a minimizing cut, such that

\[
B_T(R;A_0)\geq\frac{A_0}{\Gamma_*}-\frac{C}{R}
\qquad(R\geq R_0).
\tag{R9}
\]

Every optimizing accumulation point of conductances has one vanishing cut edge
\(e\) with \(\Gamma_e=\Gamma_*\), and its internal conductances are uniquely

\[
c_h^*=\frac{A_0/\Gamma_*}{r_h^e}.
\tag{R10}
\]

Conversely, each minimizing cut and its vector (R10) is an optimizing
accumulation point of an exactly suppressing, strictly positive family. The
assertion concerns all supported rates, beyond the particular
inverse-eigenvector construction.

**Proof: upper bound and necessity of the resistance constraints.** Fixed
activity puts the conductance vectors in a compact simplex and uniformly bounds
all eigenvalues. Choose a sequence with \(R_\ell\to\infty\) whose fast
rates converge to the limiting supremum \(b_*\). If \(b_*=0\), the claimed
upper bound is immediate. Otherwise, pass to a convergent subsequence
\(c^{(\ell)}\to c^*\). Then \(\lambda_1^{(\ell)}\to0\) and
\(\lambda_2(c^*)=b_*>0\). The limiting forest has exactly two connected
components. Since \(T\) is a tree, precisely one edge \(e\) has
\(c_e^*=0\), and all other edges have strictly positive limiting conductance.

Choose the sign and scale of the first eigenvectors \(f_\ell\) so that they
converge to \(f_0\), with values \(1/m_+\) and \(-1/m_-\) on the two
components. Such normalization is possible by spectral convergence: every
mean-zero normalized limiting vector in the two-dimensional kernel is this
vector up to sign and scale. Exact preparation orthogonality gives
\(\delta_j(C_+)=\delta_j(C_-)=0\), so \(e\) is balanced.

For every internal descendant subtree, the exact tree flux identity is

\[
c_h^{(\ell)}
  \bigl[f_\ell(\mathrm{child})-f_\ell(\mathrm{parent})\bigr]
=\lambda_1^{(\ell)}\sum_{i\in S_h}\pi_i f_\ell(i).
\]

Telescoping the preparation pairing over the two rooted components, the root
terms vanish because their discrepancies are exactly zero. Divide the remaining
zero pairing by \(\lambda_1^{(\ell)}>0\) and pass to the limit:

\[
\begin{aligned}
0
 &=\sum_h\frac{\delta_j(S_h)\sigma_h\pi(S_h)}
                   {m_{C(h)}c_h^*}\\
 &=(M^e r^*)_j,
 \qquad r_h^*=\frac{1}{c_h^*}.
\end{aligned}
\tag{R11}
\]

The internal gap of \(c^*\) is \(b_*\), its activity is \(A_0\), and
\(b_*r^*\) is feasible for the unit-gap program. Therefore
\(\Gamma_e\leq A_0/b_*\) and \(b_*\leq A_0/\Gamma_*\).

**Proof: exact construction through every optimizer.** Fix a feasible cut and
its minimizing resistance \(r\). Its conductances \(c_h=1/r_h\) have unit
internal gap. Set \(f_0=1/m_+\) on \(C_+\) and \(f_0=-1/m_-\) on
\(C_-\). Let \(u\) have zero values at the two roots and increments

\[
u(\mathrm{child})-u(\mathrm{parent})=\sigma_hq_hr_h.
\]

Replace \(u\) by \(u-\langle1,u\rangle_\pi\) and put
\(f_t=f_0+tu\). Balance and \(Mr=0\) show
\(\sum_i\delta_j(i)f_t(i)=0\) exactly, for every \(t\). For sufficiently
small \(t>0\), it has the prescribed strict signs on the two components.
Define conductances first with slow eigenvalue one by the preceding flux
construction, and then multiply them all by \(t\). Explicitly,

\[
\begin{aligned}
d_h(t)
 &=t\,\frac{\sum_{i\in S_h}\pi_i f_t(i)}
              {f_t(\mathrm{child})-f_t(\mathrm{parent})}
   &&(h\ne e),\\
d_e(t)
 &=t\,\frac{\sum_{i\in C_+}\pi_i f_t(i)}
              {f_t(\mathrm{root}_+)-f_t(\mathrm{root}_-)}.
\end{aligned}
\tag{R12}
\]

The internal values satisfy \(d_h(t)=c_h+O(t)\); more precisely, they are
affine in \(t\). The cut value is \(t m_+m_-+O(t^2)\). All are positive for
small \(t\). Subtracting subtree flux identities proves
\(H_{d(t)}f_t=tf_t\) at each vertex. The internal positive spectrum converges
to a spectrum with least value one; thus
\(\lambda_2(H_{d(t)})=1+O(t)\), and \(t\) is exactly its first nonconstant
rate for all sufficiently small \(t\). Its activity is \(\Gamma_e+O(t)\).

Scale every conductance by \(A_0/\mathcal A(d(t))\). Exact cancellation and
the ratio are unchanged, the activity becomes exactly \(A_0\), and the fast
rate tends to \(A_0/\Gamma_e\). Since \(\lambda_2(d(t))\geq1/2\) for small
\(t\), taking \(t=1/(2R)\) gives the ratio constraint and (R9). Eigenvalue
perturbation is \(O(t)\) in this finite-dimensional affine/quadratic family,
so the displayed error estimate follows.

For an optimizing accumulation point, all inequalities in the upper-bound
argument are equalities; its scaled resistance must be the unique minimizer
from Theorem R2. This proves (R10). The construction realizes every minimizing
cut. If no cut is feasible, the necessary tree criterion from Theorem 17
excludes every unbounded-ratio sequence. \(\square\)

### 24.5. Physical rate caps and activity budgets

The distinction between an exact activity and an activity *budget* is essential
when there are rate caps. Fix upper bounds \(u_e>0\) and a budget \(A_0>0\).
For every balanced feasible cut, define \(T_e(A_0,u)\) by

\[
\begin{aligned}
\text{minimize}\qquad &T,\\
\text{subject to}\qquad
 &r_h\geq\frac{1}{u_h},\qquad M^e r=0,\\
 &\operatorname{diag}(r)\preceq T(K^e)^{-1},\\
 &2\sum_h\frac{1}{r_h}\leq A_0.
\end{aligned}
\tag{R13}
\]

This is again a convex SDP using the same \(2\times2\) reciprocal epigraphs.
The cap on the separating edge does not appear in the limiting program, since
that edge's conductance vanishes. It must still be positive and below its cap
in every finite generator.

**Theorem R4 (sharp capped budget optimum).** Let \(B_{\mathrm{cap}}(R)\)
optimize \(\lambda_2\) over all exactly suppressing conductances
\(0<c_e\leq u_e\) with \(\mathcal A(c)\leq A_0\) and ratio at least
\(R\). Then

\[
\lim_{R\to\infty}B_{\mathrm{cap}}(R)
=\max_{\text{balanced feasible }e}\frac{1}{T_e(A_0,u)}.
\tag{R14}
\]

An empty supremum in \(B_{\mathrm{cap}}\) and an empty maximum on the right
are both defined as zero. If there is no feasible balanced cut, the tree
feasibility criterion of Theorem 17 excludes arbitrarily large
exact-suppression ratios, so the feasible class is empty for all sufficiently
large \(R\), and (R14) still holds.

Every feasible program (R13) attains a strictly positive minimum. In the common
Arrhenius model

\[
\begin{aligned}
q_{ij}&=\nu\exp[-\beta(B_{ij}-E_i)],\\
\pi_i&=\frac{\exp(-\beta E_i)}{Z},\\
B_{ij}&=B_{ji}\geq\max(E_i,E_j),
\end{aligned}
\]

with \(\beta,\nu\) and all \(E_i\) fixed, take

\[
u_{ij}=\nu\min(\pi_i,\pi_j).
\tag{R15}
\]

Then (R14) is the exact large-ratio fast-rate optimum within that same physical
class under the activity budget, with no change of the common prefactor.

**Proof.** Positive-cone feasibility supplies a resistance vector. Scale it up
to satisfy the caps and the budget, then choose \(T\) sufficiently large. A
feasible sublevel with \(T\) bounded has positive lower and upper coordinate
bounds from the caps and the matrix constraint, so attainment follows by
compactness. The minimum \(T\) is strictly positive. At an optimizer, the
internal gap is \(1/T\); otherwise \(T\) could be decreased without changing
any other constraint.

For an arbitrary high-ratio sequence with positive limiting fast rate, repeat
the compactness and flux argument of Theorem R3. Its limiting resistance has
\(Mr=0\), satisfies the internal caps and budget, and is feasible in (R13)
with \(T=1/b_*\). This proves the upper bound.

For the converse, apply construction (R12) to an optimizer's internal
conductances; the construction need not assume unit gap. The resulting internal
rates equal \(c_h+O(t)\), its cut rate is \(O(t)>0\), and its fast rate tends
to the optimal internal gap. Multiply every rate by \(1/(1+Lt)\), with \(L\)
large enough to keep every initially saturated internal cap satisfied and to
keep activity at most \(A_0\) if the budget was saturated. Such a finite
\(L\) exists because there are finitely many edges, their limiting
conductances are positive, and all first derivatives are finite. Unsaturated
constraints have slack; the cut rate eventually lies below its positive cap.
This leaves the limiting fast rate and spectral ratio unchanged. The preceding
positivity and exact-cancellation proof still applies. Finally,
\(c_{ij}=\pi_iq_{ij}=(\nu/Z)\exp(-\beta B_{ij})\), so the physical barrier
inequality is equivalent to (R15). \(\square\)

Theorem R4 uses \(\mathcal A\leq A_0\). At a saturated rate cap, extra
activity cannot necessarily be spent while preserving the exact preparation
constraints. A sufficient condition for Theorem R3 to retain its exact-activity
limiting optimum under the physical caps is that one minimizing design (R10)
has strict slack at every internal cap. Its fixed-activity construction then
lies under all caps for sufficiently small \(t\).

**Corollary R4.1 (sharp tree barrier-span coefficient).** If the tree
feasibility criterion holds, then in the full-support common-prefactor physical
class with any positive activity budget \(A_0\),

\[
\inf_{\substack{\text{exact suppression}\\
                 \lambda_2/\lambda_1\geq R}}
\left(\max_e B_e-\min_e B_e\right)
=\beta^{-1}\log R+O(1).
\tag{R16}
\]

The constants depend on the fixed data. The general lower bound in the
preceding sections gives \(R\leq K_Tc_{\max}/c_{\min}\). For the upper
bound, any feasible fixed resistance vector in (R12) has positive constant
limiting internal conductances and a single cut conductance of order \(t\).
Thus \(c_{\max}/c_{\min}=O(1/t)\), and the spectral ratio is at least
\(k/t\) for any fixed \(0<k<\gamma_e(c)\) and sufficiently small \(t>0\). A fixed preliminary scaling and the optional factor \(1/(1+Lt)\)
enforce the caps and budget without changing the conductance ratio. Choosing
\(t=k/R\) proves (R16). The logarithmic coefficient is a resource corollary
of the explicit tree witness and the preceding general lower bound.

### 24.6. Strict preparation penalties

Let \(\Gamma_e^0\) be (R4) with \(Mr=0\) omitted. It is the sum of the two
classical internal fastest-mixing activity costs [10]. Its resistance minimizer
\(r^{e,0}\) is unique by the same strict-convexity argument.

**Theorem R5 (exact equality and strict loss).** For every feasible balanced
cut,

\[
\begin{aligned}
\Gamma_e&\geq\Gamma_e^0,\\
\Gamma_e=\Gamma_e^0
&\quad\Longleftrightarrow\quad M^e r^{e,0}=0.
\end{aligned}
\tag{R17}
\]

Thus failure of a concrete linear test on the unconstrained unique optimizer
forces a strict absolute-speed penalty. Graph topology and equilibrium alone
do not determine this loss.

**Proof.** One minimizes the same objective on a subset of the unconstrained
feasible set. Equality would make the preparation-constrained minimizer an
unconstrained minimizer, hence the unique vector \(r^{e,0}\). The converse is
immediate. \(\square\)

The penalty can be arbitrarily large. The next result quantifies its critical
order.

### 24.7. A one-sided preparation-cone singularity

**Theorem R6 (one-sided preparation-cone singularity).** Suppose \(K(s)\)
converges to a positive definite \(K(0)\) as \(s\) decreases to zero. For one
preparation, suppose the resistance equality has the form

\[
\sum_{i\ne h}a_i(s)r_i=s\beta(s)r_h,
\tag{R18}
\]

where all \(a_i(s)>0\), \(\beta(s)>0\),
\(a_i(s)\to a_i(0)>0\), and \(\beta(s)\to\beta(0)>0\). Assume that the
internal-edge index set contains at least one \(i\ne h\), so that the sum
on the left is nonempty. Let \(\Gamma(s)\) minimize \(2\sum_i1/r_i\) over
positive resistances under this equality and
\(\operatorname{diag}(r)\preceq K(s)^{-1}\). Then

\[
\lim_{s\downarrow0}s\Gamma(s)
=\frac{2K_{hh}(0)}{\beta(0)}
  \left(\sum_{i\ne h}\sqrt{a_i(0)}\right)^2.
\tag{R19}
\]

In particular, the fixed-activity limiting fast rate is proportional to \(s\)
when this is the only feasible balanced cut. The statement concerns the
specified one-sided cone geometry; it does not assign this exponent to every
boundary.

**Proof of the lower bound.** Lemma R1 gives
\(r_h\leq1/K_{hh}(s)\). Weighted Cauchy–Schwarz gives

\[
\left(\sum_{i\ne h}\frac{1}{r_i}\right)
\left(\sum_{i\ne h}a_i(s)r_i\right)
\geq\left(\sum_{i\ne h}\sqrt{a_i(s)}\right)^2.
\]

Substitute (R18) and the bound on \(r_h\). After multiplying by \(s\) and
passing to the limit, this gives the right side of (R19) as a lower bound.

**Matching construction.** Put \(S(s)=\sum_{i\ne h}\sqrt{a_i(s)}\) and choose

\[
\begin{aligned}
r_h&=\frac{1-\sqrt{s}}{K_{hh}(s)},\\
r_i&=\frac{s\beta(s)r_h}{S(s)\sqrt{a_i(s)}}
       \qquad(i\ne h).
\end{aligned}
\]

For sufficiently small \(s\), these resistances are positive and satisfy
(R18). The matrix \(K^{1/2}\operatorname{diag}(r)K^{1/2}\) is a sum of
positive rank-one terms. Its norm is at most

\[
r_hK_{hh}+\sum_{i\ne h}r_iK_{ii}
=1-\sqrt{s}+O(s)\leq1
\]

for small \(s\). Thus the matrix constraint holds. Its objective, multiplied
by \(s\), tends to the right side of (R19); the \(h\)-coordinate
contribution tends to zero. This proves the limit. \(\square\)

### 24.8. A six-state genuine thermal singularity with separated energies

Here the bath and preparation inverse temperatures stay fixed at \(1\) and
\(2\). Every member has six distinct energies, all probabilities stay away
from zero, and even the limiting energies remain distinct. Only the kinetic
design changes within each fixed member when the ratio \(R\) tends to
infinity.

Label the states \(0,\ldots,5\) and use the fixed tree

\[
E=\{01,02,23,04,45\}.
\tag{R20}
\]

For \(0<s\leq10^{-4}\), set

\[
\begin{aligned}
z(s)&=\frac{\sqrt{1/25+4s}-1/5}{2},\\
t(s)&=\frac{7/17-\sqrt{49/289-4s}}{2},\\
w(s)&=\left(\frac35+z(s),\frac65,\frac5{17}+t(s),
             \frac{20}{17},\frac{15}{13},\frac3{13}\right).
\end{aligned}
\tag{R21}
\]

Let \(Z(s)=\sum_iw_i(s)\), and define the energies and distributions by

\[
\begin{aligned}
E_i(s)&=\log\frac{6/5}{w_i(s)},\\
\pi_i(s)&=\frac{w_i(s)}{Z(s)},\qquad
p_i(s)=\frac{w_i(s)^2}{Z(s)}.
\end{aligned}
\tag{R22}
\]

The energies have merely been shifted so that their minimum is zero. The
expressions for \(p\) are probabilities because

\[
\sum_iw_i(s)^2=\sum_iw_i(s)=Z(s).
\tag{R23}
\]

Thus \(\pi\) is exactly the Gibbs law at inverse temperature \(1\), and
\(p\) at inverse temperature \(2\). To verify (R23), each of the three
baseline pairs \((3/5,6/5)\), \((5/17,20/17)\), and \((3/13,15/13)\) has
sum of squares equal to its sum. The low-weight \(A\) perturbation contributes
\(z^2+z/5=s\) to this difference, while the low-weight \(B\) perturbation
contributes \(t^2-7t/17=-s\). They cancel exactly.

For the displayed range, \(0<z<1/2000\) and \(0<t<1/4000\). The six
weights therefore remain strictly ordered; their minimum pairwise logarithmic
spacing is at least \(\log(52/51)>0\), from the two closest fixed high
weights. They lie in a common positive compact interval. Normalization changes
neither energy spacings nor their ordering. These ordering and nondegeneracy
conclusions also hold at the \(s=0\) endpoint.

Write \(A=\{0,1\}\), \(B=\{2,3\}\), and \(C=\{4,5\}\). The probability
discrepancies obey

\[
\delta(A)=\frac{s}{Z},\qquad
\delta(B)=-\frac{s}{Z},\qquad
\delta(C)=0.
\tag{R24}
\]

The leaf discrepancies \(\delta_1\) and \(\delta_3\) are strictly positive,
while \(\delta_5\) is strictly negative. Therefore, for every \(s>0\) in this
interval, the only balanced tree cut is \(e=04\), with components
\(A\cup B\) and \(C\). Other cuts isolate leaf \(1\), the \(B\) pair,
leaf \(3\), or leaf \(5\), each of nonzero discrepancy.

Root \(A\cup B\) at state \(0\) and \(C\) at state \(4\). Its three
positive coefficients in (R1) correspond to \(h=01,23,45\), and its sole
negative coefficient to \(h=02\). Put

\[
\begin{aligned}
a_{01}&=\frac{\delta_1\pi_1}{m_{A\cup B}},
&a_{23}&=\frac{\delta_3\pi_3}{m_{A\cup B}},\\
a_{45}&=-\frac{\delta_5\pi_5}{m_C},
&\beta(s)&=\frac{m_B}{Z(s)m_{A\cup B}}.
\end{aligned}
\tag{R25}
\]

Then exact limiting feasibility requires

\[
a_{01}r_{01}+a_{23}r_{23}+a_{45}r_{45}
=s\beta(s)r_{02}.
\tag{R26}
\]

All four coefficients except the explicit \(s\) stay strictly positive at
\(s=0\). The cone is feasible for every \(s>0\). For the bridge \(h=02\),
\(K_{hh}=m_A m_B/m_{A\cup B}\), and therefore

\[
\frac{K_{hh}}{\beta(s)}=m_AZ(s)=\frac95+z(s).
\]

At \(s=0\), one has

\[
\begin{aligned}
Z_0&=\frac{5144}{1105},\\
(a_{01}^0,a_{23}^0,a_{45}^0)
  &=\left(\frac{33813}{1787540},\frac{24375}{1519409},
           \frac{425}{66872}\right).
\end{aligned}
\]

Define the exact positive constant

\[
\begin{aligned}
C_{\mathrm{th}}
 &=\frac{18}{5}
   \left(\sqrt{\frac{33813}{1787540}}
         +\sqrt{\frac{24375}{1519409}}
         +\sqrt{\frac{425}{66872}}\right)^2\\
 &\approx0.4257986931577593.
\end{aligned}
\tag{R27}
\]

**Corollary R6.1 (thermal activity blowup and speed collapse).** For this family,
with the two limits in the stated order,

\[
\begin{aligned}
\Gamma_*(s)&\sim\frac{C_{\mathrm{th}}}{s},\\
\lim_{s\downarrow0}\frac1s
  \left[\lim_{R\to\infty}B_T(R;A_0,s)\right]
 &=\frac{A_0}{C_{\mathrm{th}}}
   \approx2.348527640101276\,A_0.
\end{aligned}
\tag{R28}
\]

For each fixed \(s>0\), exact suppression and arbitrarily large spectral
ratios are possible. Nevertheless, their optimal absolute fast rate at fixed
activity tends to zero as \(s\) tends to zero. The single nonequilibrium
preparation, fixed temperatures, fixed tree, positive state probabilities, and
separated energies are all genuine throughout this assertion.

The same example can impose a single physical prefactor without altering the
optimum over all rates. Set \(A_0=1\) and \(\nu=12\). Throughout the
displayed parameter range, \(Z(s)<5\) and
\(\pi_{\min}>(3/13)/5=3/65\). Hence every Arrhenius cap in (R15) exceeds
\(36/65>1/2\). Every individual conductance of an activity-one generator is
at most \(1/2\). Thus every generator in this optimization already satisfies
the common-prefactor and \(B_e\geq\max(E_i,E_j)\) restrictions. The
singularity persists in that same fixed physical class even with these rate
caps imposed.

**Proof.** The only balanced cut is \(e=04\), and it is feasible. Apply
Theorems R3 and R6 to (R25)–(R26); the displayed \(K_{hh}/\beta\) identity
gives (R27). \(\square\)

At \(s=0\), the additional cut \(02\) becomes balanced. For that cut, the
internal descendant discrepancies have both signs: leaf \(1\) has positive
discrepancy, leaf \(5\) has negative discrepancy on the same positive side,
and the negatively oriented \(B\)-side leaf \(3\) contributes another
negative entry. The single-preparation tree criterion therefore supplies a
feasible positive cone and a finite cost. Thus the global optimal large-ratio
fast rate at \(s=0\) is strictly positive although its limit from \(s>0\)
is zero. Exact thermal suppression can have a discontinuous optimal resource
frontier at a newly available balanced partition. The endpoint data remain
feasible; continuity across this change of feasible partitions is not asserted.

### 24.9. Exact finite certificates without an SDP solver

For the one-negative-coefficient geometry in Theorem R6, let
\(a_i,\beta,K\) be the exact data at a fixed positive \(s\). Choose any
positive rational \(v_i\) for \(i\ne h\); for rational data, put

\[
\begin{aligned}
D&=\sum_{i\ne h}a_iv_i,\\
r_h&=\left[K_{hh}+\frac{s\beta}{D}
                   \sum_{i\ne h}v_iK_{ii}\right]^{-1},\\
r_i&=\frac{s\beta r_h}{D}\,v_i\qquad(i\ne h).
\end{aligned}
\tag{R29}
\]

These resistances satisfy the preparation equality exactly and obey

\[
\operatorname{tr}\!\left(K^{1/2}\operatorname{diag}(r)K^{1/2}\right)
=\sum_i r_iK_{ii}=1.
\]

Since that matrix is positive semidefinite, its largest eigenvalue is at most
one. Thus (R29) is an exact feasible certificate of the unit-gap inequality,
requiring neither floating-point eigenvalue inequalities nor an SDP solver.

The objective supplies a rigorous upper bound, while weighted Cauchy gives the
lower bound

\[
\frac{2K_{hh}}{s\beta}
  \left(\sum_{i\ne h}\sqrt{a_i}\right)^2+2K_{hh}
\leq\Gamma(s)\leq2\sum_i\frac1{r_i}.
\tag{R30}
\]

The lower bound may be weakened to rational arithmetic using lower rational
bounds on the square roots. Choosing rational \(v_i\) close to
\(1/\sqrt{a_i}\) makes the bounds asymptotically match as \(s\) decreases to
zero, provided that the relative rational-approximation errors also tend to
zero. Fixed-precision choices supply finite certified enclosures, not exact
asymptotic equality.

Rational points of the physical family are available without retaining any
irrational coefficient. Choose a rational \(q\) just below \(35/17\) and set

\[
\begin{aligned}
t&=\frac{35-17q}{85(q^2+1)},\qquad z=qt,\\
s&=\frac{7t}{17}-t^2.
\end{aligned}
\tag{R31}
\]

Then \(z^2+z/5=s\) and \(t^2-7t/17=-s\) exactly, and (R21) is recovered
with small positive \(s\). Hence all \(\pi,p,M,K\) and the certificates
(R29) are rational, while the two true thermal temperatures and distinct
physical energy levels remain as stated. Numerical values are diagnostics
beside these exact identities.

### 24.10. Scope and relation to earlier work

The results in this section concern finite, time-independent, reversible
kinetics on a fixed tree, one suppressed nonconstant mode, and fixed
preparation data within each optimization. They leave arbitrary-graph resource
optimization and the classification of multiple suppressed modes outside their
scope. Activity counts stationary jumps per unit time; it is not identified
with heat, fuel, or the apparatus's full energy cost. Theorem R4 uses a budget
when caps are present. Formula (R28) takes \(R\to\infty\) at each fixed
\(s\) before taking \(s\downarrow0\); no joint uniform-in-\(s\)
finite-\(R\) bound is claimed. The physical family is not presented as an
experimentally implemented device or as a finite-time Mpemba crossing.

Sun, Boyd, Xiao, and Diaconis [10] provide the classical fastest-mixing
semidefinite framework, including linear rate costs and nonuniform equilibrium.
Lin and Shirazi [16] provide the inverse-Fiedler tree-flow antecedent.
Fill and Kahn [27] study initial-law-dependent fastest mixing on paths, so
optimization for a prescribed initial law is itself an established subject.
The contribution here is the complete equivalence between the exact-cancellation
high-ratio optimum and preparation-linear resistance constraints, together with
the sharply quantified thermal resource singularity. The semidefinite-program
formulation uses the classical optimization framework [10].

## Verification examples and interpretation

The universal conclusions use the written proofs above. Finite checks independently test coordinate identities, construction formulas, scope boundaries and numerical implementations. They do not certify an implicit-function radius for all input data and do not replace the all-rate compactness or rigidity arguments.

| Computation | Input and result | Evidentiary scope |
|---|---|---|
| Exact multimode identities | 56 rational checks on four core examples | Gibbs normalization, invariant-graph coordinates, grounded Jacobian and first derivatives |
| Multimode branch diagnostics | 20 finite positive-coupling examples | Maximum normalized equation residual \(1.43\times10^{-14}\); relative slow leakage \(3.98\times10^{-16}\) |
| Exact thermal resource certificates | 245 rational checks at five thermal parameters | Probability identities, unique balanced cut, PSD certificates, rigorous cost bounds, exact inverse eigenvectors, activity and physical caps |
| Independent tree checks | 15 weighted trees and multiple preparations; 508 checks | Direct variance identities, exact vertex eigen-equations and independent finite spectrum comparisons |
| Independent corona/module checks | Full-generator spectral projection, without importing the invariant-graph solver | General rooted modules including internal cycles; maximum relative slow leakage below \(6\times10^{-16}\) |

The following enclosures for the six-state tree use rational cost bounds. They concern the high-ratio limiting optimum at each positive parameter.

For the smallest checked parameter, \(s\approx1.571994825\times10^{-9}\), exact rational arithmetic gives

\[
0.42579869332765944
\le s\Gamma_*(s)
\le 0.42579869655234581,
\]

where the decimal endpoints are outward-rounded representations of the stored rational bounds. The relative enclosure width is approximately \(7.57\times10^{-9}\). The small displayed width is a finite certificate, while the constant and limiting law follow from Theorem R6. The endpoint \(s=0\) is not part of the positive-parameter branch: a different balanced cut becomes available there. The order of limits in (R28) is essential, and no joint uniform finite-ratio estimate is inferred from the enclosures.

None of the results in this manuscript is represented as a Lean-verified theorem.

## References


1. I. Klich, O. Raz, O. Hirschberg and M. Vucelja, *Mpemba Index and Anomalous Relaxation*, Physical Review X **9**, 021060 (2019). DOI: [10.1103/PhysRevX.9.021060](https://doi.org/10.1103/PhysRevX.9.021060). Relevant portions: spectral geometry, Theorem 1, Appendix B.
2. T. V. Vu and H. Hayakawa, *Thermomajorization Mpemba Effect*, Physical Review Letters **134**, 107101 (2025). DOI: [10.1103/PhysRevLett.134.107101](https://doi.org/10.1103/PhysRevLett.134.107101). Relevant portions: Result 5 and Supplement S5; [author manuscript](https://arxiv.org/pdf/2410.06686).
3. R. Chétrite, A. Kumar and J. Bechhoefer, *The Metastable Mpemba Effect Corresponds to a Non-monotonic Temperature Dependence of Extractable Work*, Frontiers in Physics **9**, 654271 (2021). DOI: [10.3389/fphy.2021.654271](https://doi.org/10.3389/fphy.2021.654271). Relevant portions: Sections 2-5.
4. M. R. Walker and M. Vucelja, *Mpemba effect in terms of mean first passage time*, [arXiv:2212.07496v4](https://arxiv.org/abs/2212.07496v4) (2023). Small-diffusion double-well mechanism.
5. M. Dyer, C. Greenhill and M. Ullrich, *Structure and eigenvalues of heat-bath Markov chains*, Linear Algebra and its Applications **454**, 57-71 (2014). DOI: [10.1016/j.laa.2014.04.018](https://doi.org/10.1016/j.laa.2014.04.018). Relevant portion: Corollary 4.6.
6. E. B. Davies, *Metastable States of Symmetric Markov Semigroups II*, Journal of the London Mathematical Society **s2-26**, 541-556 (1982). DOI: [10.1112/jlms/s2-26.3.541](https://doi.org/10.1112/jlms/s2-26.3.541). Only publisher abstract and metadata inspected; no priority claim relative to uninspected detailed bounds.
7. M. Sarich, F. Noé and C. Schütte, *On the Approximation Quality of Markov State Models*, Multiscale Modeling & Simulation **8**, 1154-1177 (2010). DOI: [10.1137/090764049](https://doi.org/10.1137/090764049). An author-hosted manuscript was inspected for spectral coarse-graining background; the final publisher version was not compared line by line.
8. R. T. McGibbon and V. S. Pande, *Variational cross-validation of slow dynamical modes in molecular kinetics*, Journal of Chemical Physics **142**, 124105 (2015). DOI: [10.1063/1.4916292](https://doi.org/10.1063/1.4916292). Relevant portion: Appendix B on positivity of spectral truncations.
9. P. Emmerson, *Organizational Mechanics of Effective Cardinality Transitions* (2026), DOI: [10.5281/zenodo.21298061](https://doi.org/10.5281/zenodo.21298061). Preprint abstract inspected for exponential-polynomial zero counting; not a peer-reviewed benchmark, and full-text equivalence was not established.

10. J. Sun, S. Boyd, L. Xiao and P. Diaconis, *The Fastest Mixing Markov Process on a Graph and a Connection to a Maximum Variance Unfolding Problem*, SIAM Review **48**(4), 681–699 (2006). DOI: [10.1137/S0036144504443821](https://doi.org/10.1137/S0036144504443821). Author full text inspected in Sections 1.2, 4 and 5.2–5.3, including Result 5 and its attribution of the uniform-cost path optimization to Fiedler.
11. S. Boyd, P. Diaconis and L. Xiao, *Fastest Mixing Markov Chain on a Graph*, SIAM Review **46**(4), 667–689 (2004). DOI: [10.1137/S0036144503423264](https://doi.org/10.1137/S0036144503423264). Author text inspected for prescribed equilibrium and support-constrained convex optimization; its discrete-time objective differs from the present rate/activity problem.
12. S. Boyd, P. Diaconis, P. Parrilo and L. Xiao, *Fastest Mixing Markov Chain on Graphs with Symmetries*, SIAM Journal on Optimization **20**(2), 792–819 (2009). DOI: [10.1137/070689413](https://doi.org/10.1137/070689413). Author text inspected for Theorem 2.1, averaging, and Cartesian-product spectra.
13. J. P. Tian and D. Kannan, *Lumpability and Commutativity of Markov Processes*, Stochastic Analysis and Applications **24**, 685–702 (2006). DOI: [10.1080/07362990600632045](https://doi.org/10.1080/07362990600632045). Author full text inspected for Definition 2.9 and Theorems 2.10–2.11.
14. D. Gale, *A theorem on flows in networks*, Pacific Journal of Mathematics **7**(2), 1073–1082 (1957). DOI: [10.2140/pjm.1957.7.1073](https://doi.org/10.2140/pjm.1957.7.1073). Original text inspected for the supply-demand feasibility theorem.
15. P. Winkler, joint work with C. Coscia and M. Tassy, *Sets that Support a Joint Distribution*, Oberwolfach Report **57/2022**, pp. 3289–3290 in the Enumerative Combinatorics report. DOI: [10.4171/OWR/2022/57](https://doi.org/10.4171/OWR/2022/57). Author report inspected at Theorem 1, conditions A1–A2; cited for the full-support transportation criterion.
16. J. C.-H. Lin and M. N. Shirazi, *Inverse Fiedler vector problem of a graph*, Linear Algebra and its Applications **748**, 80–103 (2026). DOI: [10.1016/j.laa.2026.06.011](https://doi.org/10.1016/j.laa.2026.06.011). Publisher metadata/abstract and [arXiv:2410.09736](https://arxiv.org/abs/2410.09736) v1, Sections 1–2, were inspected. The final-version discrete-Schroedinger extension was not checked theorem by theorem; no complete weighted-mass equivalence audit is claimed.
17. A. Summer, M. Moroder, L. P. Bettmann, X. Turkeshi, I. Marvian and J. Goold, *Resource-Theoretical Unification of Mpemba Effects: Classical and Quantum*, Physical Review X **16**, 011065 (2026). DOI: [10.1103/rbt4-psfd](https://doi.org/10.1103/rbt4-psfd). Official metadata and selected full-text portions covering initial-state overlap optimization and symmetry modes were inspected; not a whole-paper proof audit.
18. E. B. Davies, *Metastable States of Symmetric Markov Semigroups I*, Proceedings of the London Mathematical Society **s3-45**(1), 133–150 (1982). DOI: [10.1112/plms/s3-45.1.133](https://doi.org/10.1112/plms/s3-45.1.133). Publisher abstract and indexed author-text portions at Theorems 3 and 5 were inspected. OCR corruption and blocked page images prevent certification of its exact quantitative constants.
19. S. Bera, M. R. Walker and M. Vucelja, *Effect of dynamics on anomalous thermal relaxations and information exchange*, Journal of Chemical Physics **164**, 124109 (2026). DOI: [10.1063/5.0304953](https://doi.org/10.1063/5.0304953). Publisher abstract and metadata inspected; author manuscript arXiv:2308.04557v1, selected sections II, VII and IX, was inspected in this continuation. The final publisher proof text was not audited line by line.
20. I. Klich and M. Vucelja, *Mpemba effect on near-complete graphs with independence Metropolis-Hastings dynamics*, Journal of Physics A: Mathematical and Theoretical **59**, 255002 (2026). DOI: [10.1088/1751-8121/ae7228](https://doi.org/10.1088/1751-8121/ae7228). Publication metadata only was checked; exact theorem overlap remains outside the available comparison.

21. R. G. Jeroslow, *Asymptotic Linear Programming*, Operations Research **21**(5), 1128–1141 (1973). DOI: [10.1287/opre.21.5.1128](https://doi.org/10.1287/opre.21.5.1128). The official abstract and metadata were inspected for rational-coefficient asymptotic LP and eventual local behavior; the full proof text was unavailable. No theorem-number or bit-complexity attribution is inferred from the abstract.
22. S. Roy, Y. Wan and A. Saberi, *On Time-Scale Designs for Networks*, Proceedings of the 47th IEEE Conference on Decision and Control (2008), 811–816. [Original proceedings manuscript](https://skoge.folk.ntnu.no/prost/proceedings/cdc-2008/data/papers/1258.pdf). Sections IIIA–D and Theorems 1–4 were inspected for forest reduction and high-gain spectral separation. Proofs omitted from the conference version are not represented as inspected.
23. J. A. Filar, E. Altman and K. E. Avrachenkov, *An asymptotic simplex method for singularly perturbed linear programs*, Operations Research Letters **30**(5), 295–307 (2002). DOI: [10.1016/S0167-6377(02)00152-9](https://doi.org/10.1016/S0167-6377(02)00152-9). Official indexed abstract and metadata inspected; full text unavailable. Cited as prior singular-constraint and Laurent-series LP methodology, not as an inspected proof of the present graph theorem.

24. S. Longhi, *Giant Mpemba Effect via Weak Interactions in Open Quantum Systems*, Entropy **28**(4), 427 (2026). DOI: [10.3390/e28040427](https://doi.org/10.3390/e28040427). Official full HTML inspected in Sections 2.2–2.3, the three-subnetwork example, Section 4 and the projection setup in Appendix A; not a complete proof audit.
25. M. Moroder, F. C. Binder and J. Goold, *Digitally optimized initializations for fast thermodynamic computing*, npj Unconventional Computing **3**, 57 (2026). DOI: [10.1038/s44335-026-00103-2](https://doi.org/10.1038/s44335-026-00103-2); [author version arXiv:2603.24183v2](https://arxiv.org/html/2603.24183v2). Official full PDF and selected author-text sections inspected for simultaneous mode preparation and retained-mode speedups; supplementary proofs not audited in full.
26. N. Beato and G. Teza, *Relaxation Control of Open Quantum Systems*, Physical Review Letters **136**, 070401 (2026). DOI: [10.1103/4frd-ck2z](https://doi.org/10.1103/4frd-ck2z). Official main-text PDF inspected for mode suppression, local-operation restrictions and discussion; supplemental proofs not audited in full.
27. J. A. Fill and J. Kahn, *Comparison inequalities and fastest-mixing Markov chains*, Annals of Applied Probability **23**(5), 1778–1816 (2013). DOI: [10.1214/12-AAP886](https://doi.org/10.1214/12-AAP886). Author full PDF abstract and introduction inspected for common initial-law path comparison scope; full proofs not independently audited.
28. S. M. Fallat, H. Gupta and J. C.-H. Lin, *Inverse eigenvalue problem for Laplacian matrices of a graph*, SIAM Journal on Matrix Analysis and Applications **46**(3), 1866–1886 (2025). DOI: [10.1137/24M1714472](https://doi.org/10.1137/24M1714472). Publication metadata and author-version scope inspected for weighted fixed-graph inverse spectra; final publisher proof text unavailable in this comparison.
29. M. Catral, S. M. Fallat, H. Gupta and J. C.-H. Lin, *The Strong Spectral Property and the Jacobian Method for Weighted Laplacian Matrices*, [arXiv:2602.18999v1](https://arxiv.org/html/2602.18999v1) (2026). Author preprint, selected introduction, Jacobian results and conclusion inspected; no journal publication asserted.
30. Z. Lu and O. Raz, *Nonequilibrium thermodynamics of the Markovian Mpemba effect and its inverse*, Proceedings of the National Academy of Sciences **114**(20), 5083–5088 (2017). DOI: [10.1073/pnas.1701264114](https://doi.org/10.1073/pnas.1701264114). Primary full text inspected in the theory section, including the common-prefactor symmetric-barrier model.
