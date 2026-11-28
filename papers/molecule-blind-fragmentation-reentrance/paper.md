# Finite-feedback stabilizability and optimal allocation in a discrete growth–fragmentation network

## Abstract

We study a population of compartments carrying substrate and inhibitor molecules. In the finite-order chemical family, autocatalytic substrate production, inhibitor production, and inhibitor-mediated substrate loss have mass-action count propensities; fragmentation independently assigns every molecule using the same daughter probabilities. The isolated finite-order feedback chemistry is nonexplosive, whereas the population can undergo infinitely many events in finite physical time. For fair binary allocation we determine exactly when some finite feedback strength can make the complete population nonexplosive. With substrate-production coefficient \(b>0\), inhibitor-production coefficient \(c>0\), and fragmentation coefficient \(\lambda\ge0\), define

\[
\Delta(b,c,\lambda)=\min_{q\ge0}
\{bq-(\lambda+c)+\lambda2^{1-q}\}.
\]

There exists a finite linear inhibitor coefficient stabilizing every finite initial population if and only if \(\Delta\lt 0\). If \(\Delta\ge0\), every feedback law that is finite at each inhibitor count admits positive-probability population explosion from every initial population containing a cell with at least two substrates. The equality case is essential: deleting a cell as soon as it creates an inhibitor gives a nonexplosive comparison process at \(\Delta=0\), while allowing one finite inhibitor excursion makes the original population explosive. Consequently a single finite linear feedback stabilizes all fragmentation coefficients if and only if \(c>b\). The proof combines finite-depth branching selection, uniform integer-count approximations, summable physical clocks, and a two-level inhibitor-weighted Lyapunov function. An explicit finite-size example gives a feedback-independent explosion probability and time bound. Separately, we solve the allocation design problem for the classical protected-lineage certificate: fair binary allocation is globally optimal through feedback order six, first loses optimality at order seven, and every finite-order optimum has a finite binary support characterized by a convex supporting inequality. All statements distinguish complete-population behavior from the behavior of an individually prescribed lineage.

## Overview and precise main statements

Fragmentation can repeatedly produce descendants with little inhibition. Following one prescribed descendant may therefore miss the cells responsible for explosive population growth. The question addressed here is whether making the local inhibitor response arbitrarily strong, but finite, can nevertheless suppress that population effect. The answer depends on an explicit spectral boundary, and its equality case differs from instantaneous removal of inhibited cells.

### The model

A state is a finite multiset of compartments \((s,i)\in\mathbb N_0^2\). In each compartment the transitions and physical rates are

| Event | Change | Rate |
|---|---|---:|
| Substrate production | \((s,i)\mapsto(s+1,i)\) | \(b s(s-1)\) |
| Inhibitor production | \((s,i)\mapsto(s,i+1)\) | \(c s\) |
| Substrate loss | \((s,i)\mapsto(s-1,i)\) | \(\beta(i)s(s-1)\) |
| Fragmentation | Replace a compartment by all its daughters | \(\lambda s\) |

Conditional on a fresh probability vector \(P\), all substrate and inhibitor molecules independently choose daughters with probabilities \(P\). The same vector is used for both species. Empty daughters remain in the state and are inert. There is no inflow, fusion, or compartment removal in the original model. Explosion means that the minimal population process has infinitely many events by a finite physical time; conservativeness means nonexplosion from every finite state.

For the main stabilizability theorem the allocation is \(P=(1/2,1/2)\), and \(\beta\) can be any nonnegative function with \(\beta(0)=0\) and \(\beta(i)\lt \infty\) at every integer. The retained chemical, tagged-lineage, and design results use the finite nonzero polynomial family

\[
\beta(i)=\sum_{r=1}^R\theta_r(i)_r,
\qquad \theta_r\ge0,
\qquad (i)_r=i(i-1)\cdots(i-r+1).
\]

### Theorem M1 — Exact finite-feedback stabilizability

Fix \(b,c>0\) and \(\lambda\ge0\), with fair binary molecular allocation. The following are equivalent:

1. \(\Delta(b,c,\lambda)\lt 0\).
2. There exists a finite \(d>0\) such that the full population with \(\beta(i)=di\) is conservative.
3. There exists some feedback function finite at every inhibitor count, vanishing at zero, for which the full population is conservative.

If \(\Delta\ge0\), then for every such finite feedback function and every finite initial population containing a cell with \(s\ge2\), the full population has strictly positive explosion probability. This is an impossibility statement for all finite feedback strengths and orders, not merely failure of a particular sufficient certificate.

*Proof.* If \(\Delta\lt 0\), continuity supplies \(q>0\) with \(\kappa(q)\lt 0\), even when the minimum occurs at zero. Theorem S4 gives a finite lower bound on \(\beta(i)\), \(i\ge1\), sufficient for conservativeness; a sufficiently large linear law satisfies it. This proves 1 implies 2, and 2 implies 3 is immediate. If \(\Delta>0\), Theorem P1 constructs an expanding inhibitor-free descendant tree for every finite feedback law. If \(\Delta=0\), Corollary C2 allows one inhibitor excursion and proves the same conclusion. These constructions include access from every stated finite initial condition. Thus 3 cannot hold when 1 fails. The separate constructive proofs below establish all three ingredients.

### Corollary M2 — One finite feedback can suppress every division rate exactly when \(c>b\)

For fixed \(b,c>0\), there is a finite \(d>0\) such that \(\beta(i)=di\) makes the complete population conservative for every \(\lambda\ge0\) if and only if \(c>b\). When \(c>b\), the explicit sufficient choice

\[
d\ge b\left(1+\frac{2b}{c-b}\right)
\]

works simultaneously for every \(\lambda\). When \(c\le b\), choosing \(\lambda=b/\log2\) defeats every finite feedback law, since \(\Delta=b-c\ge0\). The explicit sufficient strength is not claimed to be the smallest possible one.

*Proof.* The positive assertion is Corollary S6. The maximum of \(\Delta\) over division coefficients is \(b-c\), attained at \(b/\log2\), as calculated in Part IV. Theorem M1 gives the converse, including \(c=b\).

### The boundary and its singular equality case

Writing \(\ell=\log2\), define

\[
\Phi_b(\lambda)=
\begin{cases}
\lambda,&2\lambda\ell\le b,\\
\dfrac b\ell\left(1+\log\dfrac{2\lambda\ell}{b}\right)-\lambda,
&2\lambda\ell>b.
\end{cases}
\]

Then \(\Delta=\Phi_b(\lambda)-c\). In particular, finite-feedback stabilizability is exactly the strict inequality \(c>\Phi_b(\lambda)\). The inhibitor-free process obtained by killing a cell at its first inhibitor birth is conservative when \(c\ge\Phi_b(\lambda)\), including equality. That comparison process is used to prove bounds; it is not the original chemical model.

![Finite-feedback stabilizability under fair binary allocation](figures/stabilizability.svg)

*Figure 1.* Exact stabilizability regions for \(b=1\) and \(c>0\). Above the curve, a finite linear feedback can stabilize the whole population. On and below the curve, every finite feedback law admits positive-probability explosion from the nondegenerate initial states of Theorem M1. The figure describes existence of a stabilizing feedback, not the complete phase diagram at a prescribed feedback strength.

### Theorem M3 — A strict population-versus-lineage distinction

For the nonzero finite-order feedback family, let \(0\lt c\le b\) and \(\lambda=b/\log2\). The whole population explodes with positive probability, while every individually prescribed protected-tag construction, continued as its own process, becomes extinct in excess substrate in finite operational time almost surely and has infinite physical lifetime. For linear inhibition, any

\[
d>\frac{b^2}{8c\log2}
\]

makes the classical protected-lineage log-growth score negative at every positive division coefficient, although the population still explodes at \(\lambda=b/\log2\). No pathwise assertion is made about all descendant rays simultaneously, or about continuing a tagged cell inside a population after that population's minimal lifetime.

*Proof.* Theorem M1 gives the population statement, including equality \(c=b\). Under fair allocation the tagged score at the displayed division coefficient is \(-\mathbb E\beta(I_*)\lt 0\). The stationary tagged extinction theorem in Part I applies. The linear all-rate assertion follows by minimizing \(2dc/\lambda+\lambda\log2\), giving the threshold displayed above.

### Further results and proof guide

Theorem P3 supplies an explicit finite-size estimate: for \(b=1\), \(c=1/100\), \(\lambda=2\), any inhibitor-free initial size \(s\ge2^{25}\) satisfies

\[
\Pr\{T_{\rm pop}\le14336/s\}\ge1/127,
\]

uniformly over every finite feedback law. The bound is conservative and is proved by a finite branching block and exact arithmetic.

For allocation design, Theorems A1–A6 concern the protected-lineage certificate, whose cost is \(\lambda H+\sum_r\theta_r r!c^r/\prod_{k\le r}(\lambda A_k)\). They give a reduction from arbitrary finite random allocations to binary allocations at the same entropy rate, sharp joint entropy-product inequalities through order six, strict loss of fair optimality at order seven, and an optimal support bound of \(\lceil R/2\rceil\) at arbitrary order \(R\). These are certificate-design statements; they do not order the actual population explosion probabilities of two allocation laws.

Part I gives the model's complete chemical and tagged-lineage foundations, including the original slow and fast safety bounds and the tagged critical theorem. Part II proves the clean-descendant explosion mechanism and its finite quantitative witness. Part III proves explosion on the entire critical boundary by permitting one inhibitor excursion. Part IV proves the whole-population feedback safety estimate and the exact classification summarized above. Part V solves the allocation-certificate optimization problem.

### Relation to existing methods

Conditional birth–death generating functions with binomial disasters are established by Hermann and Pfaffelhuber; the zero-drift tagged extension uses Atkinson's recurrence theorem. Growth–fragmentation cumulants and branching selection are classical, and Bertoin and Stephenson prove a continuum local-explosion theorem. Doubly stochastic Yule cascades already show why conclusions about individually prescribed rays need not determine explosion of a whole tree. These ingredients are credited rather than claimed as new general principles. Here the substantive population result is the exact finite-feedback stabilizability classification for the integer-valued chemical process, including a critical boundary on which instantaneous pruning and every finite feedback give opposite answers. The proof does not presume an infinite-population nonexplosion hypothesis in order to construct the exploding genealogy. The allocation results extend the classical entropy–index-of-coincidence comparison to a particular sharp product of collision moments, with its exact order-six/order-seven transition; general Rényi information-diagram and convex-geometry methods are prior work.

The closest inspected sources, their precise roles, and limits of access are recorded in the bibliography and source discussion. These comparisons do not certify worldwide priority. The fixed-strength full-population phase diagram, exact explosion probabilities, and allocation designs optimizing those probabilities remain open here.

## Part I. Foundations: conservative chemistry, protected lineages, and reentrant bounds

This part fixes the model and proves the foundational results used in the subsequent population and allocation analysis. A compartment contains autocatalytic substrate and a catalytic inhibitor. The isolated chemistry is conservative, while each division allocates every molecule by the same conditionally independent rule. The resulting protected-lineage calculation supplies a sufficient condition for complete-population explosion, and two separate Lyapunov functions establish safety at sufficiently slow and sufficiently fast division. The critical stationary-lineage theorem in Section F8 completes the sign classification of that auxiliary process.

Explosion means accumulation of infinitely many jumps in finite physical time. The minimal population lifetime and the horizon of an independently continued tagged process are distinct objects. Exact conditional formulas below belong to the latter; their implication for the complete population is the one-sided comparison in (F3.9). The later population results extend the sufficient \(\Gamma>0\) picture by accounting for competition among multiple descendant lines.

The model belongs to the framework of chemical reaction networks in dynamic compartments [AHLL2026, DZ2020]. The linear catalytic chemistry and its operational time change have a direct antecedent in the selective-retention construction of [Anonymous2026], which keeps substrate together while inhibitors may leave. Here the same allocation acts on both species. Time-inhomogeneous branching formulas, immigration with catastrophes, and auxiliary-lineage methods have established antecedents [Kendall1948, HP2020, KPR2016, MS2024a, MS2024b]. Their formulas are included with proofs in the form needed for this discrete two-species construction.

### F1. Model and foundational statements

#### F1.1 Chemical counts and division

Fix \(b,c>0\), an integer \(R\ge1\), and numbers \(\theta_1,\ldots,\theta_R\ge0\), at least one of which is positive. For integer \(i\ge0\), let

\[
(i)_{\underline r}=i(i-1)\cdots(i-r+1),\qquad
\beta(i)=\sum_{r=1}^R\theta_r(i)_{\underline r}.
\tag{F1.1}
\]

The falling factorial is zero when \(i\lt r\). On nonnegative integers \(\beta\) is nonnegative, nondecreasing, and tends to infinity. A compartment with \(s\) substrate and \(i\) inhibitor molecules has the following reactions and **count propensities**:

| Reaction | Propensity |
|---|---|
| \(2S\longrightarrow3S\) | \(bs(s-1)\) |
| \(S\longrightarrow S+I\) | \(cs\) |
| \(rI+2S\longrightarrow rI+S\), for each \(r\) with \(\theta_r>0\) | \(\theta_r(i)_{\underline r}s(s-1)\) |

The aggregate substrate loss rate is \(\beta(i)s(s-1)\). Under a mass-action convention using binomial rather than falling-factorial counts, the corresponding constants are \(2b,c,2r!\theta_r\). Thus no rate convention is implicit. There is no empty-source reaction, compartment inflow, exit, or fusion.

The population state is a finite multiset of pairs \((s,i)\). Every initial population has finite compartment and molecule counts. A compartment fragments at rate \(\lambda s\), \(\lambda\ge0\). For the main common-allocation model, fix \(K\ge2\) and a law \(\nu\) on the simplex

\[
\Delta_K=\{p\in[0,1]^K:\textstyle\sum_jp_j=1\}.
\]

At each fragmentation a fresh \(P\sim\nu\) is drawn independently of the past and of other fragmentations. Given \(P\), every molecule of either species independently chooses daughter \(j\) with probability \(P_j\). All \(K\) daughters are retained, including empty ones. Random common \(P\) induces dependence after averaging: the correct assumption is **conditional** independence. The binary fair case has \(P=(1/2,1/2)\) deterministically and belongs to the original binary framework [AHLL2026]. The finite-\(K\) model is an explicit extension of that framework.

Write \(T_{\rm pop}\) for the lifetime of the minimal population jump process. It is conservative if \(\mathbb P(T_{\rm pop}\lt \infty)=0\) from every finite initial state. Retaining empty daughters makes each fragmentation a genuine population jump and makes its compartment-count increment exactly \(K-1\).

#### F1.2 Allocation quantities

Define

\[
A_k=1-\mathbb E\sum_{j=1}^K P_j^{k+1}\quad(k\ge1),\qquad
a=A_1,\qquad
H=\mathbb E\left[-\sum_jP_j\log P_j\right],
\tag{F1.2}
\]

where \(0\log0=0\). If \(a>0\), then \(A_k\ge a>0\) and \(0\lt H\le\log K\). For \(\lambda>0\), put

\[
B_r=\frac{\theta_r r!c^r}{\prod_{k=1}^r A_k},\qquad
\Gamma(\lambda)=b-\sum_{r=1}^R\frac{B_r}{\lambda^r}-\lambda H.
\tag{F1.3}
\]

Zero coefficients simply contribute zero. In the linear-inhibitor case \(\theta_1=d>0\),

\[
\Gamma(\lambda)=b-\frac{dc}{\lambda a}-\lambda H.
\tag{F1.4}
\]

#### Theorem F1 — Conservative chemistry, explosive common allocation

The isolated internal chemistry is conservative for every choice of the parameters above and every finite initial state. In the compartment model, suppose \(a>0\), \(\lambda>0\), and \(\Gamma(\lambda)>0\). Then every finite initial population containing a compartment with \(s\ge2\) has strictly positive probability of explosion.

More precisely, for any selected initial compartment \((s_0,i_0)\), \(s_0\ge2\), the independently continued tagged construction of Sections F2–F3 has a random positive mean factor \(M\) giving \(D_\infty=\int_0^\infty M(u)^{-1}du\lt \infty\) almost surely and

\[
\mathbb P(T_{\rm pop}\lt \infty)
\ge\mathbb E\left[1-\left(1-\frac1{bD_\infty}\right)^{s_0-1}\right]>0.
\tag{F1.5}
\]

With \(i_0\) fixed, the population explosion probability tends to one as \(s_0\to\infty\). Formula (F1.5) is a population **lower bound**, not a population probability identity.

#### Theorem F2 — Safety at slow and fast division

For arbitrary \(b,c,\beta\) as above:

1. **Slow division.** Fix \(\delta>0\), \(0\lt \alpha\le1\) with \(\alpha(b+\delta)\lt c\), and define

   \[
   h_0=1,\qquad
   h_{i+1}=h_i\left[1-\frac{\alpha(b+\delta-\beta(i))_+}{c}\right].
   \tag{F1.6}
   \]

   Let \(m=\min\{i:\beta(i)\ge b+\delta\}\), \(h_*=h_m>0\). For any allocation rule that conserves both molecule counts and creates at most \(K\) daughters, the complete population is conservative whenever

   \[
   0\le\lambda\le\lambda_0:=\frac{\alpha\delta h_*}{16K}.
   \tag{F1.7}
   \]

   Neither common allocation nor independent allocation is needed for this part.

2. **Fast division.** In the common conditional-independent model with \(a>0\), the complete population is conservative whenever

   \[
   \lambda a\ge2b.
   \tag{F1.8}
   \]

Both inequalities include equality. They are sufficient safety bounds, not claimed optimal thresholds. Admissible \(\alpha\) always exist; for example \(\alpha=\min\{1/2,c/[2(b+\delta)]\}\) works.

#### Corollary F3 — Reentrant regimes in a feedback class

Assume \(a>0\). The function \(\Gamma\) is strictly concave on \((0,\infty)\), tends to \(-\infty\) at both ends, and has a unique maximum. If its maximum is positive, its positive set is one nonempty bounded open interval. For the same chemistry and allocation law, every finite initial state is safe for sufficiently small and sufficiently large \(\lambda\), whereas an initial state with a compartment containing at least two substrates has positive explosion probability throughout that intermediate sufficient interval.

This statement establishes nonmonotonicity of explosion probability in \(\lambda\). It does not classify the gaps between the proved regions, or the full-population behavior at the two roots of \(\Gamma\).

### F2. Isolated chemistry and the protected lineage

#### F2.1 Isolated nonexplosion

When \(s=0\), all rates vanish. Starting from \(s\ge1\), substrate loss has zero rate at \(s=1\), so substrate never falls below one. Introduce operational time and its inverse by

\[
u(t)=\int_0^tS(r)dr,\qquad
t(u)=\int_0^u\frac{dv}{1+Z(v)},\qquad Z=S-1.
\tag{F2.1}
\]

Dividing each physical propensity by \(S\) gives operational rates

\[
(z,i)\to(z+1,i):bz,\quad
(z,i)\to(z-1,i):\beta(i)z,\quad
(z,i)\to(z,i+1):c.
\tag{F2.2}
\]

Thus \(I(u)=i_0+N_c(u)\). On bounded operational intervals immigration has finitely many jumps; substrate births are dominated by a Yule process of rate \(b\), so the operational chain is nonexplosive. Almost surely \(I\) reaches an integer \(m\) with \(\beta(m)>b\) in finite operational time. Thereafter \(Z\) is dominated by a linear birth-death process with per-particle birth rate \(b\) and death rate \(\beta(m)\). Starting from any finite number, that comparison process becomes extinct almost surely: its expected count tends to zero exponentially, which bounds its probability of remaining nonzero, and zero is absorbing. Consequently \(Z\) reaches zero in finite operational time. It stays zero thereafter, so \(t(u)\to\infty\). This proves isolated physical-time nonexplosion, not a claim about the deterministic mass-action ODE.

#### F2.2 A tag that leaves the count law unchanged

Choose one substrate in a selected compartment as a bookkeeping tag. At a substrate loss event at least one substrate survives. The tag can therefore be reassigned to a survivor if necessary; equivalently, realize each loss by removing an untagged substrate. Births add untagged substrates. This is a nonanticipating labelled augmentation of exactly the given count chain. No additional chemical species or altered propensity is introduced.

At fragmentation follow the daughter that receives the tag. Given \(P=p\), its index \(J\) has probability \(p_j\). Set \(Q=P_J\). For any nonnegative measurable \(g\),

\[
\mathbb E g(Q)=\mathbb E\sum_jP_jg(P_j).
\tag{F2.3}
\]

Thus

\[
Q>0\ \text{a.s.},\qquad
1-\mathbb E Q^k=A_k,\qquad
\mathbb E[-\log Q]=H\lt \infty.
\tag{F2.4}
\]

A zero entry of \(P\) cannot be selected by the tag. Conditional on \(Q=q\), the other substrate molecules and the inhibitor molecules independently follow the tag with probability \(q\). Their post-division counts are

\[
Z'=\operatorname{Bin}(Z,q),\qquad I'=\operatorname{Bin}(I,q).
\tag{F2.5}
\]

Conditioning on \(Q\) is sufficient: the joint conditional allocation law given \((P,J)\) depends on it only through \(P_J\). The tag need not remain on the same physical molecule forever. This qualification is essential to its legitimacy.

#### F2.3 Autonomous environment and all factorial moments

For the following analysis, construct the tagged process for every operational time \(u\ge0\) as a standalone auxiliary process. It will be coupled to a selected line of the minimal population only up to the population lifetime. Defining the auxiliary process beyond that stopping time does not continue the minimal population through an explosion. Conditional on its entire inhibitor and catastrophe environment, its substrate birth, death, and thinning variables are independent between particles.

Along the tagged line, \(S\ge1\), so (F2.1) is valid. In operational time its division times form a rate-\(\lambda\) Poisson process with fresh marks \(Q\). Its inhibitor process has rate-\(c\) immigration and binomial thinning with retention \(Q\) at those times. None of these operational rates depends on \(Z\). Conditional on this complete environment, \(Z\) has births \(bZ\), deaths \(\beta(I)Z\), and independent binomial thinning at the same catastrophes. Bounded-time nonexplosion again follows from a Yule upper bound and finitely many immigration and catastrophe events.

Construct the inhibitor on the entire real line from stationary marked Poisson inputs. An immigrant born \(x\) units before time zero survives with conditional probability equal to the product of the retention marks in that interval. Its mean survival probability is

\[
\mathbb E\prod_{k\le N_\lambda(x)}Q_k
=\exp[-\lambda ax].
\tag{F2.6}
\]

Conditional on the catastrophe times and retention marks, independent thinning of the Poisson immigrants implies

\[
I_*(0)\mid\text{catastrophes}\sim\operatorname{Poisson}(\Lambda),
\qquad
\Lambda=c\int_0^\infty\prod_{\tau_k\in(-x,0]}Q_k\,dx.
\tag{F2.7}
\]

The mean of \(\Lambda\) is \(c/(\lambda a)\lt \infty\), so it and the stationary inhibitor count are finite almost surely. For every positive integer \(r\), Tonelli's theorem and symmetry order the \(r\) immigrant ages. In the successive intervals between their ordered ages, the product contains respectively \(r,r-1,\ldots,1\) copies of each retention factor. The independent Poisson increments therefore give factors \(e^{-\lambda A_k x_k}\), \(k=1,\ldots,r\), after changing to the nonnegative age gaps. Hence

\[
\begin{aligned}
\mu_r:=\mathbb E(I_*(0))_{\underline r}
&=\mathbb E\Lambda^r\\
&=r!c^r\prod_{k=1}^r\int_0^\infty e^{-\lambda A_kx}\,dx
=\frac{r!c^r}{\lambda^r\prod_{k=1}^rA_k}\lt \infty.
\end{aligned}
\tag{F2.8}
\]

This is a direct calculation of classical immigration-catastrophe moments, not a novelty claim about those processes. For fixed retention, the pure-immigration specialization of [KPR2016, Lemma 3.1, equation (3.5)] already gives (F2.8). The products of \(1-\mathbb E Q^k\) also occur in the recent catastrophe-random analysis of Gallo and Roldán-Correa [GR2026]. The derivation above avoids assuming integrability before applying a stationary generator identity. We do not import their first-hitting-zero survival statement as a claim of absorbing extinction for our inhibitor, whose immigration continues after zero.

The stationary process is ergodic. One way to see this is to retain only immigrants from the previous \(L\) units. These truncations depend on finite windows of independent marked inputs, while their expected error is at most \(ce^{-\lambda aL}/(\lambda a)\). This construction yields mixing, hence ergodicity. Couple a process with any finite initial inhibitor count to the stationary version using the same future immigrants, catastrophes and survival marks. At time zero there are finitely many unmatched particles. Each survives for time \(x\) with probability \(e^{-\lambda ax}\), and all disappear in finite time almost surely. Thus the processes eventually agree.

Applying the ergodic theorem to the integrable \(\beta(I_*)\), using (F2.8), and applying the marked Poisson strong law gives

\[
\frac1u\int_0^u\beta(I(v))dv
\longrightarrow\sum_{r=1}^R\theta_r\mu_r,
\qquad
\frac1u\sum_{0\lt \tau_k\le u}\log Q_k\longrightarrow-\lambda H,
\quad\text{a.s.}
\tag{F2.9}
\]

These limits need not be independent. Integrability of \(|\log Q|\) follows from finite \(K\) and (F2.4); no lower bound on the positive coordinates of \(P\) is assumed.

### F3. A conditional branching identity and its clock

We state the calculation for a deterministic locally integrable path \(v(u)\ge0\), any locally finite catastrophe schedule, and marks \(0\lt Q_k\le1\). In the application \(v=\beta(I)\) is locally bounded. The classical linear-fractional generating function and its integral survival criterion are established in Hermann and Pfaffelhuber [HP2020, Lemma 4.9, Remark 4.10, Proposition 4.11, and Remark 4.12]. We reproduce the calculation to verify its application after conditioning on the complete shared environment, rather than attributing a new generating-function formula to this model. Let

\[
M(u)=\exp\left(bu-\int_0^uv(t)dt\right)\prod_{0\lt \tau_k\le u}Q_k,
\quad D(u)=\int_0^u\frac{dt}{M(t)},
\quad D_\infty=\lim_{u\to\infty}D(u).
\tag{F3.1}
\]

Let \(Z(0)=z_0\ge0\) and let \(Z\) branch with per-particle birth rate \(b\), death rate \(v(u)\), and catastrophe thinning. All expectations in this section are conditional on the deterministic environment. Births on bounded operational intervals are dominated by a Yule process. The number of individual deaths is at most the initial particle count plus the number of births, and there are finitely many scheduled catastrophes on each such interval. Local integrability of \(v\) therefore gives a well-defined nonexplosive operational process.

#### Lemma F4 — Moments and generating function

The process \(W(u)=Z(u)/M(u)\) is a nonnegative martingale, with

\[
\mathbb EW(u)^2=z_0(z_0-1)+2bz_0D(u)+\frac{z_0}{M(u)}.
\tag{F3.2}
\]

For one initial particle its generating function is

\[
G_u(x)=1-\frac{1-x}{M(u)^{-1}+bD(u)(1-x)},\qquad0\le x\le1.
\tag{F3.3}
\]

For \(z_0\) initial particles the generating function is \(G_u(x)^{z_0}\).

**Proof.** The first moment is \(z_0M\). If \(F=\mathbb E[Z(Z-1)]\), then between catastrophes
\(F'=2(b-v)F+2b\mathbb EZ\).
At retention \(q\), the first and second factorial moments are multiplied by \(q\) and \(q^2\). Integration of \(F/M^2\) proves (F3.2), while the branching property and the same first-moment evolution give the martingale assertion.

For completeness, write \(A=1/M\), \(B=bD\). Between catastrophes, \(A'=-(b-v)A\), \(B'=bA\) almost everywhere. These coefficient functions are absolutely continuous when \(v\) is locally integrable. Substitution of (F3.3) in the forward generating-function equation
\(\partial_uG=(x-1)(bx-v)\partial_xG\)
verifies the formula and the initial condition \(G_0(x)=x\). At a catastrophe,
\(G^+(x)=G^-(1-q+qx)\), which sends \(A\) to \(A/q\) and leaves \(B\) unchanged, exactly as (F3.1) requires. Successive composition, or uniqueness of the bounded-time transition probabilities for the nonexplosive linear process, proves (F3.3). Conditional families descended from different initial particles are independent. \(\square\)

#### Lemma F5 — Exact conditional tagged-clock law

For the standalone process defined for all operational times, define
\(T_{\rm tag}=\int_0^\infty(1+Z(u))^{-1}du\).
This is its physical clock horizon and is not defined by continuing the minimal full population after its lifetime. For \(z_0\ge1\),

\[
\mathbb P(T_{\rm tag}\lt \infty\mid\mathcal E)=
\begin{cases}
1-\left(1-\dfrac1{bD_\infty}\right)^{z_0},&D_\infty\lt \infty,\\
0,&D_\infty=\infty.
\end{cases}
\tag{F3.4}
\]

Here \(D_\infty\ge1/b\), so the expression is a probability. If \(z_0=0\), the clock is infinite deterministically.

**Proof.** Since \(v\ge0\) and \(Q\le1\), for \(t\ge u\),

\[
M(t)\le e^{b(t-u)}M(u),\qquad
\frac1{M(u)}\le b\int_u^\infty\frac{dt}{M(t)}.
\tag{F3.5}
\]

Also \(M(u)\le e^{bu}\), which proves \(D_\infty\ge1/b\). If \(D_\infty\lt \infty\), (F3.5) gives \(M(u)\to\infty\) and bounds \(1/M\) uniformly. Formula (F3.2) yields conditional \(L^2\) boundedness. Thus \(W\to W_\infty\) almost surely and in conditional \(L^2\), with conditional mean \(z_0\). This is not an assertion of an unconditional \(L^2\) bound over random environments.

At \(x=0\), (F3.3) and absorbing extinction give

\[
\mathbb P(Z\text{ eventually becomes }0\mid\mathcal E)
=\left(1-\frac1{bD_\infty}\right)^{z_0}.
\tag{F3.6}
\]

To exclude survival with a zero martingale limit, set \(x=e^{-t/M(u)}\) in (F3.3). Bounded convergence yields

\[
\mathbb E[e^{-tW_\infty}\mid\mathcal E]
=\left(1-\frac{t}{1+bD_\infty t}\right)^{z_0}.
\tag{F3.7}
\]

Let \(t\to\infty\). The mass at zero equals (F3.6). Extinction implies \(W_\infty=0\), so those two events agree up to a conditional null set. On \(W_\infty>0\), eventually \(Z\ge W_\infty M/2\), which makes the tail of the clock at most \((2/W_\infty)\int M^{-1}\lt \infty\). Its finite initial segment is at most the operational length of that segment. On extinction, \(Z=0\) after a finite time and the clock is infinite.

If \(D_\infty=\infty\), formula (F3.3) gives \(G_u(0)\to1\), irrespective of \(M\). Since zero is absorbing, extinction occurs in finite operational time almost surely. This proves (F3.4). \(\square\)

#### Proof of Theorem F1 and the population comparison

Use \(v=\beta(I)\). Equations (F2.8)–(F2.9) imply

\[
\frac{\log M(u)}u\longrightarrow
b-\sum_r\theta_r\mu_r-\lambda H=\Gamma(\lambda).
\tag{F3.8}
\]

For \(\Gamma>0\), eventually \(M(u)\ge e^{\Gamma u/2}\), so \(D_\infty\lt \infty\) almost surely. The conditional probability (F3.4) is strictly positive when \(z_0\ge1\), and hence so is its expectation.

Couple the standalone tagged process to the minimal population by assigning independent chemical and allocation inputs on the descendant tree and maintaining the nonanticipating tag. Before \(T_{\rm pop}\), the selected line agrees with the tagged construction. The standalone construction remains defined in operational time independently of whether another branch has already exhausted the population lifetime; no full population is asserted to exist after \(T_{\rm pop}\).

On \(\{T_{\rm tag}\lt \infty\}\), either \(T_{\rm pop}\lt T_{\rm tag}\), in which case explosion is already established, or the selected line agrees with the standalone trajectory at every physical time below \(T_{\rm tag}\). In the latter case, since \(\lambda>0\), the operational Poisson process on that line has infinitely many divisions. Their physical times accumulate at \(T_{\rm tag}\), and each division increases compartment count by \(K-1\). Thus the minimal population cannot have lifetime exceeding \(T_{\rm tag}\). We have proved the event inclusion

\[
\{T_{\rm tag}\lt \infty\}\subseteq\{T_{\rm pop}\le T_{\rm tag}\lt \infty\}
\tag{F3.9}
\]

under this coupling. Combining it with Lemma F5 proves (F1.5). This is a one-sided comparison: an untracked descendant may explode even when the independently continued tagged process eventually loses all untagged substrate.

The environment law is independent of \(s_0\) for fixed \(i_0\). The integrand in (F1.5) tends to one as \(s_0\to\infty\); dominated convergence proves the claimed limit of the population probability. The isolated assertion was proved in Section F2.1. \(\square\)

### F4. Complete-population Lyapunov bounds

Let \(C\) denote compartment count, \(S_{\rm tot}=\sum s\), \(I_{\rm tot}=\sum i\). Nonnegative monotone \(\beta\) gives the total event-rate bound

\[
q(x)\le bS_{\rm tot}^2+(c+\lambda)S_{\rm tot}
+\beta(I_{\rm tot})S_{\rm tot}^2.
\tag{F4.1}
\]

It counts all reaction and division attempts. The population has finite local rates at every finite state.

#### F4.1 Localization principle

Suppose \(V\ge1\) has finite sublevel sets and \(GV\le\kappa V\), with total event rates and positive jump increments bounded on each sublevel. For the first exit \(\tau_n\) from \(V\lt n\), the stopped Dynkin argument applied to \(e^{-\kappa t}V\) gives

\[
\mathbb P(\tau_n\le T)\le e^{\kappa T}V(x_0)/n.
\tag{F4.2}
\]

One can first stop at a finite number of events and then use the bounded-rate localization to justify the formula. Infinite jumps while staying in one sublevel are impossible because the total intensity there is bounded. An explosion must therefore leave all sublevels before its time, an event of probability zero by (F4.2). This is the standard nonexplosion Lyapunov argument, also presented in [AHLL2026, Appendix A]. Our applications explicitly verify the required properness and local rate control.

#### F4.2 Slow division for every finite-order feedback

Use (F1.6). Since \(0\lt \alpha(b+\delta)/c\lt 1\), every multiplier is in \((0,1]\). Monotonicity and divergence of \(\beta\) make \(m\) finite, and \(h_i=h_*\) for \(i\ge m\). In particular \(h_*\le h_i\le1\). Let

\[
f(s,i)=(s+1)^\alpha h_i,
\qquad F=\sum_{\rm cells}f(s,i),
\qquad V=1+C+I_{\rm tot}+F.
\tag{F4.3}
\]

Concavity of \(x^\alpha\) gives

\[
(s+2)^\alpha-(s+1)^\alpha\le\alpha(s+1)^{\alpha-1},
\quad
s^\alpha-(s+1)^\alpha\le-\alpha(s+1)^{\alpha-1}.
\]

The second inequality is needed for a positive-rate death only at \(s\ge2\); no derivative at zero is used. Combining these estimates with the exact inhibitor-creation term gives

\[
\begin{aligned}
G_{\rm chem}f(s,i)
&\le\alpha h_i(s+1)^{\alpha-1}
\left[(b-\beta(i))s(s-1)
-(b+\delta-\beta(i))_+s(s+1)\right]\\
&\le-\alpha\delta h_i s(s-1)(s+1)^{\alpha-1}.
\end{aligned}
\tag{F4.4}
\]

For the last step put \(t=b+\delta-\beta(i)\). The residual is \(ts(s-1)-t_+s(s+1)\), which equals \(-2ts\le0\) if \(t\ge0\), and is nonpositive if \(t\lt 0\). For integer \(s\ge2\),

\[
s(s-1)(s+1)^{\alpha-1}\ge s^{\alpha+1}/4.
\tag{F4.5}
\]

Indeed \(s-1\ge s/2\), \(s+1\le2s\), and \(2^{\alpha-1}\ge1/2\).

For any conservative split into at most \(K\) daughters, pathwise

\[
\sum_jf(s_j,i_j)-f(s,i)\le K(s+1)^\alpha\le2Ks^\alpha\quad(s\ge1).
\tag{F4.6}
\]

This uses no allocation independence. There is no division at \(s=0\). When (F1.7) holds, (F4.4)–(F4.6) show that for \(s\ge2\) the sum of chemical and division drifts of \(f\) is at most

\[
-D_0s^{\alpha+1},\qquad D_0=\alpha\delta h_*/8>0.
\tag{F4.7}
\]

Let \(L=c+\lambda(K-1)\). The remaining drift of \(C+I_{\rm tot}\) contributed by this cell is at most \(Ls\). The scalar expression \(Ls-D_0s^{\alpha+1}\) is bounded above on nonnegative reals by

\[
 B_0=\frac{\alpha}{\alpha+1}L
 \left[\frac{L}{D_0(\alpha+1)}\right]^{1/\alpha}.
\tag{F4.8}
\]

For \(s=0\) the drift is zero. For \(s=1\), the chemical drift of \(f\) is nonpositive and the total contribution is at most \(L+2K\lambda\). Consequently

\[
GV\le\max\{B_0,L+2K\lambda\}\,C\le\max\{B_0,L+2K\lambda\}V.
\tag{F4.9}
\]

The negative superlinear one-cell drift absorbs the linear production term before summation. For \(\alpha\lt 1\), properness uses a sublinear control of total substrate, namely

\[
S_{\rm tot}^{\alpha}\le\sum s^\alpha\le F/h_*.
\tag{F4.10}
\]

Thus every bounded \(V\)-sublevel bounds \(C,I_{\rm tot},S_{\rm tot}\), contains finitely many multiset states, and bounds (F4.1). Jump increments are bounded there as well, since each chemical event changes one molecule and a split has at most \(K\) daughters with conserved molecule counts. The localization principle proves (F1.7).

#### F4.3 Fast common allocation

Choose \(\eta>0\) and define

\[
V=1+C+S_{\rm tot}+I_{\rm tot}+\eta\sum s(s-1).
\tag{F4.11}
\]

The pair-count identity for common conditional-independent allocation is

\[
\mathbb E\sum_jS_j(S_j-1)=(1-a)s(s-1).
\tag{F4.12}
\]

It follows either by the multinomial factorial moment or by considering each ordered pair of distinct substrates. Substrate birth changes (F4.11) by \(1+2\eta s\), inhibitor birth by one, and substrate loss by \(-1-2\eta(s-1)\). Division has expected change \(K-1-\eta a s(s-1)\). Therefore

\[
\begin{aligned}
GV=\sum_{\rm cells}\bigl[&bs(s-1)
+\eta(2b-\lambda a)s^2(s-1)
+[c+\lambda(K-1)]s\\
&-\beta(i)s(s-1)[1+2\eta(s-1)]\bigr].
\end{aligned}
\tag{F4.13}
\]

If \(\lambda a\ge2b\), the cubic and inhibitor terms are nonpositive. Hence

\[
GV\le\max\{b/\eta,c+\lambda(K-1)\}V.
\tag{F4.14}
\]

This \(V\) directly bounds all three total counts. Equations (F4.1) and (F4.2) prove (F1.8), including its equality boundary. The two arguments prove Theorem F2. \(\square\)

#### F4.4 A sharper optional slow-rate certificate

If \(c>b\), choose \(0\lt \varepsilon\lt c-b\), and define

\[
\widetilde h_0=1,\qquad
\widetilde h_{i+1}=\widetilde h_i
\left[1-\frac{(b+\varepsilon-\beta(i))_+}{c}\right].
\]

Let \(\widetilde h_*\) be its positive eventual constant and \(R_0=\widetilde h_*^{-1}-1>0\). For \(\widetilde f=s\widetilde h_i\),

\[
G_{\rm chem}\widetilde f
=\widetilde h_i[(b-\beta(i))s(s-1)-(b+\varepsilon-\beta(i))_+s^2]
\le-\varepsilon\widetilde h_i s(s-1).
\]

Conservation at division bounds its drift by \(\lambda R_0\widetilde h_i s^2\). If \(\lambda R_0\le\varepsilon\), their sum is at most \(\lambda R_0\widetilde f\). For \(\widetilde V=1+C+I_{\rm tot}+\sum\widetilde f\), use \(S_{\rm tot}\le\sum\widetilde f/\widetilde h_*\). Then

\[
G\widetilde V\le
\left[\frac{c+\lambda(K-1)}{\widetilde h_*}+\lambda R_0\right]\widetilde V.
\tag{F4.15}
\]

The same localization proves safety for \(0\le\lambda\le\varepsilon/R_0\). This auxiliary certificate is used for the linear example below. It does not replace the unrestricted slow-rate theorem.

### F5. Quantitative consequences and nondegenerate initial states

#### F5.1 The sufficient explosive interval

Since some \(B_r>0\),

\[
\Gamma'(\lambda)=\sum_r rB_r\lambda^{-r-1}-H,
\qquad
\Gamma''(\lambda)=-\sum_r r(r+1)B_r\lambda^{-r-2}\lt 0.
\tag{F5.1}
\]

The derivative decreases from \(+\infty\) to \(-H\); the function tends to \(-\infty\) at zero and infinity. This proves the unique maximum and the interval assertion of Corollary F3 by continuity and strict monotonicity on either side of that maximum. Combining Theorems F1 and F2 proves the corollary.

For pure order-\(r\) inhibition, so only \(\theta_r>0\), the maximum occurs at

\[
\lambda_*=(rB_r/H)^{1/(r+1)}.
\]

Its positivity is equivalent to

\[
b^{r+1}>\frac{(r+1)^{r+1}}{r^r}B_rH^r.
\tag{F5.2}
\]

This follows by minimizing \(B_r\lambda^{-r}+H\lambda\) at its unique stationary point. For the linear case, the positive set is nonempty precisely when \(b^2>4dcH/a\), and its endpoints are

\[
\lambda_\pm=\frac{b\pm\sqrt{b^2-4dcH/a}}{2H}.
\tag{F5.3}
\]

These statements optimize the explicit lineage certificate, not the true population phase boundary.

#### F5.2 Explosion need not occur almost surely

For any \(a>0\), \(\lambda>0\), and finite initial state, the population explosion probability is strictly less than one. To prove this, note that
\(a=2\sum_{j\lt k}\mathbb E[P_jP_k]>0\).
Some fixed distinct \(j,k\) therefore have \(\mathbb E[P_jP_k]>0\). For each integer \(n\ge2\), the event that exactly one substrate goes to \(j\) and the other \(n-1\) go to \(k\) has probability
\(n\mathbb E[P_jP_k^{n-1}]>0\).
All other daughters then receive no substrate. Inhibitor allocation can take any of its finite possible values.

At any finite state with a cell containing at least two substrates, there is positive probability that the next event is division of that cell and has this substrate allocation. All competing rates are finite. A finite succession of such events, with no chemical reactions between them, decreases \(\sum(s-1)_+\) by one at each step. It thus has positive probability to reach a state with at most one substrate in each cell. The probabilities can depend on the finitely many intermediate inhibitor allocations; they remain positive, and a finite product or conditional expectation of strictly positive factors is positive.

In that terminal set, substrate cannot increase, the total inhibitor-creation rate is the constant \(cS_{\rm tot}\), and total division rate is the constant \(\lambda S_{\rm tot}\). Substrate loss also vanishes. The set is conservative. This gives a strictly positive nonexplosion probability. Combined with Theorem F1, every fixed finite initial state in its scope satisfies \(0\lt \mathbb P(T_{\rm pop}\lt \infty)\lt 1\), despite the limit one as its substrate count grows.

#### F5.3 Degenerate cases

If every initial compartment has at most one substrate, the preceding conservative-set argument applies immediately. The condition of an initial \(s\ge2\) compartment in Theorem F1 is essential.

If \(a=0\), then \(P\) is almost surely a simplex vertex: \(\sum P_j^2=1\) with \(\sum P_j=1\) forces this. At each division all molecules stay together and only empty daughters are added. Every initially nonempty family follows the isolated conservative chemistry. On a bounded physical interval its count path is bounded, so its cumulative division intensity is finite; a Poisson construction adds only finitely many empty daughters. With finitely many initial families the whole population is conservative for every \(\lambda\). Expressions dividing by \(a\) are not used in this case.

At \(\lambda=0\) the population is a finite collection of isolated conservative chemistries. Under \(a>0\) and \(\lambda>0\), Section F8 proves that the independently continued tagged process becomes extinct in finite operational time whenever \(\Gamma\le0\), including equality. Its physical clock then diverges. This single-line conclusion does not imply nonexplosion of the complete population.

### F6. Classical entropy bound and optimal linear certificate

For any finite deterministic probability vector \(p\), let \(G(p)=1-\sum p_j^2\) and \(H(p)=-\sum p_j\log p_j\). The sharp entropy–index-of-coincidence inequality of Harremoës and Topsøe [HT2001] is

\[
H(p)\ge2\log2\,G(p).
\tag{F6.1}
\]

We give the short proof needed here and its equality cases. For a binary vector, set
\(h(t)=-t\log t-(1-t)\log(1-t)\) and
\(f(t)=h(t)-4\log2\,t(1-t)\).
The function is symmetric about \(1/2\), and \(f(0)=f(1/2)=0\). On \((0,1/2)\),

\[
f''(t)=8\log2-\frac1{t(1-t)}
\]

is strictly increasing from \(-\infty\) to \(8\log2-4>0\). It has exactly one zero. Moreover \(f'(0+)=+\infty\), \(f'(1/2)=0\), and \(f'\) is negative just to the left of \(1/2\). Hence \(f'\) first changes from positive to negative and then rises to zero; \(f\) is strictly positive on \((0,1/2)\). This proves \(h(t)\ge4\log2\,t(1-t)\), with equality only at \(0,1/2,1\). The elementary fact \(\log2>1/2\) follows, for instance, by integrating \(1/x>1/2\) over \([1,2)\).

For more positive coordinates, write \(p=(t,(1-t)q)\). Then

\[
H(p)=h(t)+(1-t)H(q),\quad
G(p)=2t(1-t)+(1-t)^2G(q).
\]

Induction proves (F6.1). If there are at least three positive coordinates, \(0\lt t\lt 1\) and \(G(q)>0\), and the comparison has the additional strictly positive term \(2\log2\,t(1-t)G(q)\). Equality therefore holds exactly at a simplex vertex or at a vector with exactly two nonzero coordinates both equal to \(1/2\).

Taking expectations gives \(H\ge2\log2\,a\). Equality for a random vector holds exactly when it is almost surely supported on those deterministic equality vectors. For \(a>0\), some positive probability must be assigned to the two-equal-coordinate case.

In the linear-inhibitor case,

\[
\max_{\lambda>0}\Gamma(\lambda)=b-2\sqrt{dcH/a}.
\]

It follows that a common finite allocation law and a division coefficient satisfying this certificate exist **if and only if**

\[
b^2>8dc\log2.
\tag{F6.2}
\]

Necessity uses (F6.1); sufficiency uses deterministic fair binary allocation. Mixtures with vertex partitions also attain the minimal ratio \(H/a\) when they assign positive mass to fair binary support, with a correspondingly changed optimal \(\lambda\). This is sharpness of the **linear-inhibitor protected-lineage certificate over allocation laws**, not an exact criterion for population explosion. The conclusion in this section concerns linear inhibition; all \(A_1,\ldots,A_R\) enter higher-order inhibition through (F1.3). Later allocation results address that larger optimization problem. The inequality (F6.1), its sharp constant, and its information-theoretic origin are credited to Harremoës and Topsøe [HT2001].

### F7. Two explicit reentrant examples

#### F7.1 Linear inhibitor, including a sharper slow-rate bound

Take \(K=2\), \(P=(1/2,1/2)\), and

\[
b=4,\quad c=5,\quad\beta(i)=i/4.
\]

Then \(a=1/2\), \(H=\log2\). For the weighted-linear certificate in Section F4.4, choose \(\varepsilon=1/2\); its cutoff is 18 and

\[
\widetilde h_*=\frac{19!}{20^{18}}
=\frac{14849255421}{32000000000000000},\qquad
\lambda_0^{\rm lin}=
\frac{14849255421}{63999970301489158}
\approx2.320197236\times10^{-7}.
\tag{F7.1}
\]

Every finite initial population is safe on \([0,\lambda_0^{\rm lin}]\) and on \([16,\infty)\). The sufficient explosive interval is

\[
\frac{4-\sqrt{16-10\log2}}{2\log2}\lt \lambda\lt 
\frac{4+\sqrt{16-10\log2}}{2\log2},
\tag{F7.2}
\]

approximately \((0.7131,5.0577)\). At \(\lambda=2\),
\(\Gamma=11/4-2\log2>0\).
For initial state \((2,0)\), the first event is division with probability \(4/(8+10+4)=2/11\); it separates the two substrates with probability \(1/2\). That event reaches the conservative singleton set. Hence

\[
0\lt \mathbb P_{(2,0)}(T_{\rm pop}\lt \infty)\le10/11.
\tag{F7.3}
\]

The positive upper endpoint of the slow-rate safe interval in (F7.1) is a conservative proof constant. No accuracy claim is made for it as an actual phase transition.

#### F7.2 A quadratic inhibitor outside the weighted-linear assumption

Keep fair binary allocation, and set

\[
b=2,\quad c=1,\quad\beta(i)=\tfrac14 i(i-1).
\tag{F7.4}
\]

This is the higher-order reaction \(2I+2S\to2I+S\), with count propensity \(i(i-1)s(s-1)/4\). The stationary moments give \(A_1=1/2\), \(A_2=3/4\), and

\[
\Gamma(\lambda)=2-\frac4{3\lambda^2}-\lambda\log2.
\tag{F7.5}
\]

For the general slow-rate certificate, choose \(\delta=1\), \(\alpha=1/4\). The cutoff is \(m=4\), and the four nontrivial factors of (F1.6) are \(1/4,1/4,3/8,5/8\). Thus \(h_*=15/1024\), and

\[
0\le\lambda\le15/131072
\tag{F7.6}
\]

is safe. Fast division is safe for \(\lambda\ge8\). At \(\lambda=3/2\),

\[
\Gamma=\frac{38}{27}-\frac32\log2>0.
\tag{F7.7}
\]

For example \(\log2\lt 7/10\) makes the right side larger than \(193/540>0\). One elementary certificate of that logarithm bound is \(e^{7/10}>1+7/10+(7/10)^2/2+(7/10)^3/6>2\). For initial \((2,0)\), the division-first-and-separation event has probability \([3/(4+2+3)]/2=1/6\). Therefore

\[
0\lt \mathbb P_{(2,0)}(T_{\rm pop}\lt \infty)\le5/6.
\tag{F7.8}
\]

Here \(c\lt b\), so the weighted-linear sufficient condition of Section F4.4 does not apply. The general concave Lyapunov weight and the second stationary factorial moment provide the stated reentrant bounds.

### F8. The critical stationary environment

The sign of a long-run mean log growth determines the independently continued tagged process even at zero, provided the complete environment is stationary and ergodic. The zero-drift step is an application of Atkinson's recurrence theorem [Atkinson1976]; it is not a consequence of the ergodic theorem alone.

#### Theorem F6 — Extinction and survival under integrable stationary forcing

Let the operational branching process \(Z\) have constant per-particle birth rate \(b>0\), nonnegative locally integrable per-particle death rate \(v(u)\), and independent per-particle thinning at locally finite catastrophe times \(\tau_j\), with retentions \(Q_j\in(0,1]\). Conditional on the entire exogenous environment \(\mathcal E=(v,\{(\tau_j,Q_j)\})\), birth, death, and thinning variables are independent between descendant families. Assume that this environment is defined on the entire real line and is stationary and ergodic under translation by one unit, and that

\[
\mathbb E\int_0^1 v(u)\,du\lt \infty,
\qquad
\mathbb E\sum_{0\lt \tau_j\le1}(-\log Q_j)\lt \infty.
\tag{F8.1}
\]

With \(M,D,D_\infty\) as in (F3.1), set

\[
\gamma=\mathbb E\log M(1)
=b-\mathbb E\int_0^1v(u)\,du
-\mathbb E\sum_{0\lt \tau_j\le1}(-\log Q_j).
\tag{F8.2}
\]

For almost every environment and every finite integer \(z_0\ge1\):

1. If \(\gamma\le0\), then \(D_\infty=\infty\), and \(Z\) becomes extinct in finite operational time with conditional probability one. Its physical clock \(\int_0^\infty(1+Z(u))^{-1}du\) is infinite almost surely.
2. If \(\gamma>0\), then \(D_\infty\lt \infty\), and its conditional survival probability and finite-clock probability both equal

   \[
   1-\left(1-\frac1{bD_\infty}\right)^{z_0}>0.
   \tag{F8.3}
   \]

The same conclusions hold for a possibly nonstationary initial environment that can be coupled to such a stationary environment so that their subsequent death-rate paths and marked catastrophe schedules agree after an almost surely finite operational time. No mixing rate or second moment of the environment is required.

**Proof.** Let \(T\) be the invertible unit shift of the two-sided environment and let \(f=\log M(1)\). Assumption (F8.1) makes \(f\) integrable. Additivity over disjoint unit intervals gives

\[
\log M(n)=S_nf:=\sum_{j=0}^{n-1}f\circ T^j,
\qquad
\frac{S_nf}{n}\longrightarrow\gamma
\quad\text{almost surely}.
\tag{F8.4}
\]

For all \(t\ge s\), nonnegative death and retention at most one imply
\(M(t)\le M(s)e^{b(t-s)}\), as in (F3.5). Therefore

\[
\begin{aligned}
D_\infty
&\ge \sum_{n=0}^{\infty}\frac1{M(n)}
       \int_n^{n+1}e^{-b(t-n)}\,dt\\
&=\frac{1-e^{-b}}{b}
  \sum_{n=0}^{\infty}e^{-S_nf}.
\end{aligned}
\tag{F8.5}
\]

If \(\gamma\lt 0\), the terms on the right do not tend to zero and the integral diverges.

If \(\gamma>0\), apply the same growth bound between \(t\in[n,n+1]\) and \(n+1\). It gives

\[
M(t)\ge e^{-b}M(n+1),
\qquad
\int_n^{n+1}\frac{dt}{M(t)}
\le\frac{e^b}{M(n+1)}.
\tag{F8.6}
\]

By (F8.4), \(M(n+1)\ge\exp[\gamma(n+1)/2]\) for all sufficiently large \(n\). The upper bounds in (F8.6) are then summable, so \(D_\infty\lt \infty\). They also show \(M(t)\to\infty\) along all real times, rather than just integers.

Suppose now that \(\gamma=0\). If the environment probability space is non-atomic, Atkinson's recurrence theorem for a real integrable mean-zero additive cocycle over an invertible ergodic probability-preserving map gives

\[
\liminf_{n\to\infty}|S_nf|=0
\quad\text{almost surely}.
\tag{F8.7}
\]

The same conclusion holds in the atomic case without invoking that theorem. If an atom has positive mass, its distinct iterates under the invertible measure-preserving shift are atoms of the same mass. Their invariant union has probability one by ergodicity and consists of a finite cycle of, say, \(m\) atoms. A real measurable function is almost surely constant on each atom. The identity \(\mathbb Ef=0\) therefore says that the sum of these \(m\) values is zero. Hence \(S_{km}f=0\) almost surely for every positive integer \(k\), proving (F8.7) also in this case.

In particular, almost surely there are infinitely many distinct integers \(n\) for which \(|S_nf|\le1\). The corresponding terms of the sum in (F8.5) are at least \(e^{-1}\), so \(D_\infty=\infty\). This use of recurrence is what settles the critical case; the limit \(S_nf/n=0\) alone would not settle convergence of the integral.

For completeness, the conditional one-ancestor generating function from Lemma F4 can be written

\[
\bigl(1-G_u(x)\bigr)^{-1}
=\frac{1}{M(u)(1-x)}+bD(u),
\qquad 0\le x\lt 1.
\tag{F8.8}
\]

This is the classical branching-with-disasters identity of [HP2020]. The coefficient proof in Lemma F4 applies to locally integrable \(v\): between catastrophes \(1/M\) and \(bD\) obey absolutely continuous scalar equations, while a catastrophe multiplies \(1/M\) by \(1/Q_j\) and leaves \(bD\) continuous. Thus no extra regularity of the death-rate path has been used.

Setting \(x=0\) in (F8.8), then taking the \(z_0\)-th power of the generating function, gives

\[
\mathbb P(Z(u)>0\mid\mathcal E)
=1-\left(1-\frac1{M(u)^{-1}+bD(u)}\right)^{z_0}.
\tag{F8.9}
\]

When \(D_\infty=\infty\), this tends to zero. Because zero is absorbing, the events \(\{Z(u)>0\}\) decrease with time, and extinction occurs at a finite operational time almost surely. Once it occurs the physical-clock integrand equals one, so the clock is infinite. When \(\gamma>0\), (F8.6) and (F8.9) yield (F8.3) for survival. Lemma F5 identifies this survival event, up to a conditional null set, with a finite physical clock.

Finally, consider the coupling extension. If the original and stationary environments agree after a finite time \(U\), then, for all \(u\ge U\), their mean factors have a ratio that is constant, finite, and strictly positive. This follows by cancelling their identical post-\(U\) integrals and products. Each environment has a finite positive mean factor on compact intervals, since the integrated death rate and the finite collection of log retentions there are finite. Consequently their integrals of \(M^{-1}\) have the same convergence or divergence at infinity. All the conditional branching and clock identities apply to the whole original environment as well. The conclusions follow without requiring that the initial environment itself be stationary. \(\square\)

#### Corollary F7 — Complete sign classification for the protected lineage

In the chemical model of Section F1, assume \(a>0\) and \(\lambda>0\), and start the standalone protected process with any finite inhibitor count \(i_0\) and any finite untagged substrate count \(z_0=s_0-1\ge1\). Then:

- If \(\Gamma(\lambda)\le0\), the untagged substrate count reaches zero in finite operational time almost surely, and \(T_{\rm tag}=\infty\).
- If \(\Gamma(\lambda)>0\), conditional on almost every complete environment, the finite-clock event has probability (F8.3), with \(D_\infty\) constructed from that environment. Its unconditional probability is the expectation in (F1.5).

**Proof.** The stationary inhibitor process of Section F2.3 is a mixing function of two-sided marked Poisson inputs. Its joint environment, including the catastrophe times, the retentions, and the individual inhibitor survival variables, is therefore stationary and ergodic under unit shifts. The moment calculation (F2.8) gives

\[
\mathbb E\beta(I_*(0))
=\sum_{r=1}^R
\frac{\theta_r r!c^r}{\lambda^r\prod_{k=1}^r A_k}
\lt \infty.
\tag{F8.10}
\]

The expected log-retention loss per unit interval is \(\lambda H\lt \infty\). Thus (F8.1) holds and \(\gamma=\Gamma(\lambda)\). A finite initial inhibitor count couples to the stationary process after a finite operational time, as proved in Section F2.3. Theorem F6 and its coupling extension apply.

Conditioning on the entire inhibitor and catastrophe environment is legitimate although the two species share catastrophe times and retentions: conditional on these inputs and the inhibitor survival coins, the additional substrate thinning coins remain independent. It is precisely this conditional independence, established in (F2.5), that permits Lemmas F4–F5. \(\square\)

The corollary classifies a fixed nonanticipating protected lineage continued as an auxiliary process. It does not classify a population that can retain all daughters and thereby explore many possible lines. In particular, \(\Gamma\le0\) supplies no upper bound of zero on complete-population explosion probability.

### F9. Scope of the foundational conclusions

The preceding results concern finite-order nonnegative catalytic feedback, fresh identically distributed common division vectors with a uniformly finite number of daughters, and finite initial populations. They do not assert results for arbitrary reaction networks, state-dependent allocation laws, infinitely many daughters, fusion, or nonancestral interactions between compartments. The slow-division theorem allows more general conservative allocation rules, but still requires a uniform finite bound on daughter number.

Theorem F1 gives a sufficient criterion for complete-population explosion and a quantitative lower bound. Theorem F2 gives sufficient safety regions that include their stated equality boundaries. Corollary F7 gives an exact sign classification of the independently continued protected lineage, including its critical zero-drift case. These statements have different quantifiers: neither extinction of one selected line nor optimality of its allocation certificate determines the behavior of every descendant. The later population results analyze that additional selection among descendants, and the later allocation results extend the optimization beyond linear inhibition. No complete finite-feedback population phase diagram is implied by Part I alone.

## Part II. Clean-descendant explosion and a finite quantitative bound

### P1. Scope and notation

Use the original two-species compartment model. In a compartment with counts \((s,i)\), substrate birth has rate \(b s(s-1)\), inhibitor creation has rate \(c s\), substrate loss has rate \(\beta (i) s(s-1)\), and binary fair fragmentation has rate \(\lambda  s\). Every substrate and inhibitor molecule independently chooses one of the two daughters with probability \(1/2\). All descendants are retained. Here \(b,c,\lambda >0\), \(\beta (0)=0\), and each \(\beta (i)\) is finite and nonnegative. In particular the entire original finite nonzero falling-factorial inhibition family is allowed, with no upper bound on its coefficients or order.

Write \(h=\log  2\) and

\[
\kappa(q)=bq-(\lambda+c)+\lambda 2^{1-q},\qquad q\ge0.
\tag{P.1}
\]

The conclusions below are explosion **sufficient conditions for the original population**, not a necessity assertion at an arbitrary fixed inhibitor strength. Theorem P1 treats a strictly positive minimum in (P.1); Theorem C1 and Corollary C2 close its zero boundary using a larger selected subtree. The separate safety proof in Part IV supplies the nonexplosion side of the exact zero-inhibitor killed-subtree classification and the matching large-feedback boundary for the original population.

### P2. Main theorem: a genuine all-descendant sufficient condition

**Theorem P1.** Suppose

\[
\min_{q\ge0}\kappa(q)>0.
\tag{P.2}
\]

Then every finite initial population containing a compartment with at least two substrate molecules has strictly positive probability of explosion. This holds for every choice of \(\beta\) satisfying Section P1; for a clean initial cell, the successful construction is independent of the values \(\beta (i)\) for \(i\ge 1\). The finite access probability from a dirty initial cell may depend on the feedback function.

The criterion has the following explicit equivalent form. Let \(r=\lambda +c\) and \(a=r h/b\). Then (P.2) is equivalent to

\[
\lambda>c,
\quad\text{and}\quad
\begin{cases}
\text{no additional inequality},&a\le1,\\
\log(2\lambda h/b)+1-(\lambda+c)h/b>0,&a>1.
\end{cases}
\tag{P.3}
\]

In particular, if \(0\lt c\lt b\), choosing \(\lambda =b/h\) always satisfies (P.2).

The proof uses all daughters in an embedded tree. It is not a reinterpretation of the original one-tag drift condition.

#### P2.1. The exact inhibitor-free killed subtree

Start with a compartment having \(i=0\). Follow all its descendants, but remove a whole descendant family from the comparison process when its current compartment creates its first inhibitor. This is only a deletion in the comparison process. The original population remains unchanged, and any exploding comparison subtree implies explosion of the original population, possibly earlier on another branch.

While a retained cell has \(i=0\), it has no substrate deaths. In its operational time \(u=\int  S dt\), its excess substrate \(Z=S-1\) is a Yule process with per-particle birth rate \(b\), inhibitor creation occurs at rate \(c\), and division occurs at rate \(\lambda\). Thus the first division-or-killing time and its outcome can be represented by independent variables

\[
\tau\sim\operatorname{Exp}(r),\qquad
B\sim\operatorname{Bernoulli}(\lambda/r).
\tag{P.4}
\]

If \(B=0\) the comparison cell is killed. If \(B=1\), at time \(\tau\) its current substrate is divided binomially between both daughters. The same construction, with independent new inputs, is used at all retained descendants. It is exact in every finite substrate count. Different descendants use independent future inputs; the two sibling substrate counts need not be independent.

Every cell lifetime has finite operational length almost surely, and its Yule process has finitely many events on that length. A finite number of generations therefore consists of finitely many events almost surely. The infinite tree can be constructed from independent inputs indexed by finite binary words, without presupposing nonexplosion in physical time.

#### P2.2. The high-count skeleton and a finite block

For a cell starting with \(s\) substrates,

\[
S_s(u)=1+\sum_{j=1}^{s-1}Y_j(u),
\tag{P.5}
\]

where the \(Y_j\) are iid Yule processes initially equal to one. At any independent finite operational time \(\tau\), the strong law gives

\[
S_s(\tau)/s\longrightarrow e^{b\tau}
\quad\text{almost surely as }s\to\infty.
\tag{P.6}
\]

The allocation strong law then gives \(S_{\mathrm{child}}/s\longrightarrow e^{b\tau}/2\) for each daughter. Couple every node of a fixed finite binary tree using infinite independent lists of Yule families and allocation coins. Induction over the finite tree proves simultaneous convergence of all rescaled substrate counts. At every nonkilled node the limiting multiplier is strictly positive.

Fix an integer \(n\ge 1\), a desired block multiplier \(R>1\), a finite \(L>0\), and \(0\lt \delta \lt 2^{-n}\). A depth-\(n\) descendant is called good if every ancestor in its block divides before inhibitor creation, each of the \(n\) operational lifetimes is at most \(L\), every intermediate substrate count is at least \(\delta  s\) where \(s\) is the block's initial substrate, and the final substrate is at least \(R s\). Let \(N_s\) count good descendants; \(0\le N_s\le 2^n\).

In the skeleton the intermediate limiting multiplier at depth \(k\) is at least \(2^{-k}\). For any prescribed path, its limiting final log multiplier is

\[
b\sum_{j=1}^n\tau_j-nh.
\tag{P.7}
\]

The independent exponentials have continuous distributions, so the boundary of the final multiplier test and each lifetime cutoff has probability zero. Simultaneous finite-tree convergence therefore gives convergence in distribution of \(N_s\) to the corresponding skeleton count \(N_\infty\). Its mean is

\[
\mu_{n,R,L}
=\left(\frac{2\lambda}{r}\right)^n
\Pr\left\{
b\sum_{j=1}^n\tau_j\ge nh+\log R,
\ \max_j\tau_j\le L
\right\},
\tag{P.8}
\]

where the \(\tau _j\) in (P.8) are iid \(\operatorname{Exp}(r)\). Linearity of expectation, not independence of siblings, proves this identity.

**Finite-block lemma.** If \(\mu _{n,R,L}>1\) for one finite choice of \(n,R,L\), then the full population has positive explosion probability from all sufficiently large inhibitor-free cells.

**Proof.** Put \(D=2^n\). For each \(k=1,\ldots ,D\), the tail probabilities \(\Pr (N_s\ge k)\) converge to \(\Pr (N_\infty \ge k)\). For an integer \(s_*\) define

\[
q_k=\inf_{s\ge s_*}\Pr(N_s\ge k).
\]

The \(q_k\) decrease in \(k\) and, as \(s_*\) grows, converge to the skeleton tails. Hence \(s_*\) can be chosen so that \(\sum _{k=1}^D q_k>1\). Let \(X\) be the bounded integer offspring variable with tails \(\Pr (X\ge k)=q_k\). For every start size \(s\ge s_*\), \(N_s\) stochastically dominates \(X\).

Use fresh auxiliary uniform variables to couple the good-descendant counts from different blocks below by iid copies of \(X\); then retain only that many good descendants. Conditional on all previous history, future blocks rooted at distinct cells use independent fresh inputs, so this is an ordinary Galton-Watson process with mean \(\mathbb E X>1\). Its survival probability is strictly positive. Every surviving generation consists of cells of size at least \(R\) times the previous block size. A surviving bounded-offspring tree has an infinite genealogical path.

Before any division within a good block, substrate can only increase. If the block starts at size \(s\), all its ancestral cell starting sizes are at least \(\delta  s\). The physical time spent along the \(n\) cells of that block is consequently at most

\[
\frac{nL}{\delta s}.
\tag{P.9}
\]

Along an infinite retained path, the sum of physical times is bounded by

\[
\frac{nL}{\delta s_*}\sum_{j\ge0}R^{-j}\lt \infty.
\tag{P.10}
\]

The path contains infinitely many divisions. If no other branch explodes earlier, these are actual population jumps accumulating by the finite bound (P.10). Thus the original minimal population process explodes on survival of the embedded Galton-Watson tree. This proves the lemma. It is crucial that the proof controls every intermediate substrate count and every block lifetime; endpoint growth alone would not justify the physical clock bound. \(\square\)

#### P2.3. Why the scalar condition supplies a supercritical block

Take any fixed \(R>1\), for example \(R=2\), and first omit the lifetime cutoff. If \(a=rh/b\lt 1\), the law of large numbers shows that the probability in (P.8) without the cutoff tends to one as \(n\) grows. Since \(\lambda >c\), the prefactor base \(2\lambda /r\) is greater than one, and the mean eventually exceeds one.

For \(a\ge 1\), set

\[
z_n=na+(r/b)\log R.
\]

The gamma tail formula yields

\[
\Pr\left\{\sum_{j=1}^n\tau_j\ge (nh+\log R)/b\right\}
=e^{-z_n}\sum_{k=0}^{n-1}\frac{z_n^k}{k!}
\ge e^{-z_n}\frac{z_n^{n-1}}{(n-1)!}.
\tag{P.11}
\]

Using \(\log (n!)=n \log  n-n+o(n)\) in this elementary lower bound gives

\[
\liminf_{n\to\infty}\frac1n\log\mu_{n,R,\infty}
\ge\log(2\lambda h/b)+1-(\lambda+c)h/b.
\tag{P.12}
\]

At \(a=1\), the right side is \(\log (2\lambda /r)>0\); for \(a>1\) it is positive by (P.3). Thus some finite \(n\) has \(\mu _{n,R,\infty }>1\). For that fixed \(n\), monotone convergence as \(L\) increases supplies a finite \(L\) with \(\mu _{n,R,L}>1\). Choose any \(\delta \lt 2^{-n}\) and apply the finite-block lemma.

To verify (P.3), note that \(\kappa\) is strictly convex. Write \(x=\lambda  h/b\). If \(x\le 1/2\), its minimum on \(q\ge 0\) is \(\kappa (0)=\lambda -c\). Otherwise the unique minimum is at

\[
q_*=1+\log(x)/h,
\qquad
\frac hb\kappa(q_*)=\log(2x)+1-(\lambda+c)h/b.
\tag{P.13}
\]

If \(\lambda >c\) and \(a\le 1\), then either \(x\le 1/2\), or the expression in (P.13) is positive because \(\log (2x)>0\) and \(1-a\ge 0\). If \(\lambda >c\) and \(a>1\), then \(x>a/2>1/2\), and (P.13) gives exactly the second line of (P.3). Conversely a positive minimum implies \(\lambda >c\), and when \(a>1\) it implies the stated positive minimum. This proves the equivalence.

At \(\lambda =b/h\), \(x=1\), the minimizing exponent is \(q_*=1\), and \(\min _{q\ge 0} \kappa (q)=\kappa (1)=b-c>0\). This proves the promised \(c\lt b\) consequence without any optimization ambiguity.

#### P2.4. Access from every nondegenerate finite initial state

From a cell \((s,i)\) with \(s\ge 2\), the next event can, with positive probability, be a division allocating all \(s\) substrate molecules to one daughter and all \(i\) inhibitors to the other. This event has positive probability \(2^{-(s+i)}\) for the specified orientation, and all competing rates are finite. The chosen daughter is then \((s,0)\).

A finite prescribed sequence of substrate births, with no intervening inhibitor creation or division, raises this cell to any chosen finite substrate level with positive probability. The birth propensity is positive whenever \(s\ge 2\), and each prescribed next-event probability is positive. Thus the sufficiently large inhibitor-free starting state of the finite-block lemma is accessible with positive probability. Other initial compartments cannot prevent this event, and earlier explosion elsewhere already gives the desired conclusion. This finishes Theorem P1. \(\square\)

### P3. Strict separation from all individually prescribed protected tags

**Corollary P2.** In the original finite-order inhibition family, let \(0\lt c\lt b\) and choose \(\lambda =b/\log  2\). Then the complete population has positive explosion probability from every finite initial state containing a cell with \(s\ge 2\), while each independently continued, individually prescribed protected-tag construction has almost surely infinite physical lifetime.

**Proof.** Theorem P1 gives population explosion. For fair binary allocation the existing tagged-environment criterion is

\[
\Gamma=b-\lambda\log2-E\beta(I_*)=-E\beta(I_*)\lt 0.
\tag{P.14}
\]

The strict inequality holds because \(c,\lambda >0\) and the stationary immigration/thinning environment has positive probability of attaining every fixed finite inhibitor count; the original nonzero polynomial \(\beta\) is positive at some such count. The existing exact conditional branching formula then gives extinction of the excess substrate in finite operational time and infinite physical clock for each independently continued, prescribed nonanticipating protected-tag construction. The minimal population process stops at its explosion time; this statement neither supplies a population continuation past explosion nor asserts that every path in the uncountable boundary of the descendant tree is conservative. The successful path is selected by the surviving branching subtree. \(\square\)

For the linear model \(\beta (i)=di\), take

\[
d>\frac{b^2}{8c\log2}.
\tag{P.15}
\]

Then \(b^2\lt 8dc \log 2\), so the original protected-tag score is negative for **every** division coefficient \(\lambda >0\). Nevertheless \(\lambda =b/\log 2\) gives population explosion whenever \(c\lt b\).

This identifies a concrete obstruction in the original proof strategy: the one-line mean-log-growth condition can fail at every division rate while an inhibitor-free descendant selection produces actual explosion. Increasing every positive inhibition coefficient does not destroy this new mechanism.

### P4. A fully explicit numerical instance with finite-count and time bounds

The following strengthening avoids an unspecified large-count cutoff. It is deliberately conservative; it is a rigorous certificate, not an approximation to the optimal finite-size behavior.

**Theorem P3.** Take

\[
b=1,\qquad c=1/100,\qquad\lambda=2,
\tag{P.16}
\]

and fair binary allocation. For every \(\beta\) of Section P1, and every integer inhibitor-free initial substrate size

\[
s\ge 2^{25},
\]

the original population satisfies

\[
\Pr_{(s,0)}\{T_{\rm pop}\le14336/s\}\ge1/127.
\tag{P.17}
\]

For every finite \(s\ge 2\) and every finite \(i\), its explosion probability is positive. For all original nonzero finite-order inhibition laws the protected-tag score is strictly negative, because already \(1-2\log 2\lt 0\).

#### P4.1. The ideal seven-generation block

Use \(n=7\), require each operational lifetime to be at most \(L=4\), and require the ideal final mass multiplier to be at least \(4\). Let \(N\) be the resulting ideal good-descendant count. It is bounded by \(128\). By a union bound in the one-path expectation,

\[
EN\ge
\left(\frac{400}{201}\right)^7
\left[
e^{-z}\sum_{j=0}^{6}\frac{z^j}{j!}
-7e^{-201/25}
\right],
\quad z=\frac{1809}{100}\log2.
\tag{P.18}
\]

The accompanying exact-rational program certifies that the right side is greater than \(7/2\). The certificate uses only \(\log 2\lt 7/10\), monotonicity of \(e^{-z}\sum _{j=0}^6 z^j/j!\), and rational upper/lower Taylor bounds for the two exponentials. Thus it is an interval proof of a specific finite inequality, not a simulation or a replacement for the all-parameter argument of Theorem P1.

#### P4.2. A uniform finite-count error bound

Set \(\varepsilon =1/14\). Conditional on a cell's operational lifetime \(\tau\), let \(Y\) be the substrate count of one daughter before any killing is imposed. For start size \(s\ge 1\), the Yule and binomial variances give

\[
EY=\frac{1+(s-1)e^\tau}{2},\qquad
\operatorname{Var}(Y)=\frac{(s-1)e^{2\tau}+1}{4}
\le\frac{s e^{2\tau}}4.
\tag{P.19}
\]

If \(s\ge 2/\varepsilon =28\), the distance from the mean to \((1-\varepsilon )s e^\tau /2\) is at least \(\varepsilon  s e^\tau /4\). Consequently

\[
\Pr\{Y\lt (1-\varepsilon)s e^\tau/2\mid\tau\}
\le\frac4{\varepsilon^2s}.
\tag{P.20}
\]

This bound is uniform in the value of \(\tau\).

Condition on the entire potential depth-seven environment: all operation lifetimes and all division/killing flags, but not the Yule or allocation coins. Define the full potential count tree also at nodes whose comparison family would be killed; only its surviving subset is ultimately used. On the event that all preceding child-size inequalities hold, a parent at depth \(k-1\) has size at least \(s(13/28)^{k-1}\). Summing the first-failure probabilities over all edges at levels \(k=1,\ldots ,7\) yields the uniform conditional bound

\[
\Pr\{\text{some child-size inequality fails}\mid\text{environment}\}
\le\frac As,
\quad
A=1568\sum_{j=0}^6(56/13)^j
=\frac{62976426381344}{4826809}.
\tag{P.21}
\]

All uses of (P.20) have parent size at least 28 because \(s\ge 2^{25}\). Direct rational arithmetic gives \(A/2^{25}\lt 2/5\). Therefore, conditional on every environment, all child-size inequalities simultaneously hold with probability at least \(3/5\).

On this event, every ideal good descendant is a genuine descendant with final size at least

\[
4(13/14)^7s>2s,
\tag{P.22}
\]

and every intermediate size is at least \(s/256\). Thus the actual good-descendant count stochastically dominates the fixed offspring variable \(X=B N\), where \(B\) is an independent Bernoulli variable of parameter \(3/5\). Indeed for every integer \(j\), conditioning on the environment gives

\[
\Pr\{N_s\ge j\}\ge(3/5)\Pr\{N\ge j\}.
\tag{P.23}
\]

This domination holds for every \(s\ge 2^{25}\), with the same law of \(X\), and \(\mathbb EX>(3/5)(7/2)>2\).

#### P4.3. Survival and the physical clock

Retain offspring according to the fixed dominated law \(X\). It is bounded by \(D=128\) and has mean \(\mu >2\), so its survival probability \(p\) satisfies

\[
p\ge\frac{2(\mu-1)}{E[X(X-1)]}
\ge\frac{2(\mu-1)}{127\mu}
\ge\frac1{127}.
\tag{P.24}
\]

For completeness, the first inequality follows by inserting the extinction probability \(1-p\) into the generating function and using \((1-p)^k\le 1-kp+k(k-1)p^2/2\); positivity of \(p\) follows from the elementary supercritical Galton-Watson criterion.

Each block on a retained path consumes at most \(7*4*256/s=7168/s\) physical time and increases size by a factor at least two. Therefore a surviving infinite path has total physical duration at most

\[
\frac{7168}{s}\sum_{j\ge0}2^{-j}=\frac{14336}{s}.
\tag{P.25}
\]

Equations (P.24)-(P.25) prove (P.17). The finite-state accessibility argument of Section P2.4 gives positivity for every nondegenerate finite start. \(\square\)

### P5. A reusable finite-block certificate for general common allocation

The proof of the finite-block lemma extends directly to a fixed finite \(K\) and any iid law \(\nu\) of common allocation vectors. The high-count offspring multiplier at a division is \(e^{b \tau }P_j\) for daughter \(j\); the killing flag and lifetime remain (P.4). Declare a depth-\(n\) path good when all its flags are divisions, lifetimes are bounded by \(L\), partial multiplier products exceed some fixed \(\delta >0\), and its final multiplier exceeds \(R>1\). If the expected number of such paths is strictly greater than one, the original molecule-blind population explodes with positive probability.

The expectation equals

\[
K^n(\lambda/r)^n\Pr\left\{
\prod_{a=1}^k e^{b\tau_a}P^{(a)}_{J_a}>\delta\ \forall k\le n,
\ \prod_{a=1}^n e^{b\tau_a}P^{(a)}_{J_a}>R,
\ \max_a\tau_a\lt L
\right\},
\tag{P.26}
\]

where \(J_a\) are independent uniform indices in \(\{1,\ldots,K\}\), the \(P^{(a)}\) are iid with law \(\nu\), and the \(\tau _a\) are iid \(\operatorname{Exp}(r)\), all independent. Zero coordinates are simply excluded by the positive-product inequalities. Conditional on any positive coordinates, each partial product has a continuous distribution because \(b>0\) and the exponentials are continuous; hence boundary probabilities are zero. A finite-tree law-of-large-numbers argument is therefore valid without a uniform lower bound on the positive coordinates of \(P\).

Equation (P.26) is an exact finite-dimensional sufficient certificate for the whole population. No general necessary-and-sufficient classification for arbitrary allocation laws is asserted here.

## Part III. A one-inhibitor return closes every critical surface

The zero-inhibitor killed process is conservative when \(\Delta =\min  \kappa =0\), by Theorem S3. The original population can exploit an additional return from a cell with one inhibitor to an inhibitor-free daughter. Keeping just this return is sufficient to prove explosion at every such critical parameter, for every finite inhibition coefficient at inhibitor count one. No multitype spectral theorem is needed.

### C1. An exact one-type macrocell subtree

Put \(r=\lambda +c\) and \(d=\beta (1)\lt \infty\). Every macrocell starts with inhibitor count zero. Run it until a first division or inhibitor birth, with independent time \(\tau _0\sim \operatorname{Exp}(r)\) and outcome probabilities \(\lambda /r,c/r\).

* If the event is a division, keep both inhibitor-free daughters as the next macrocell generation.
* If the event is an inhibitor birth, keep the same cell with inhibitor count one. Run it until its next division or inhibitor birth, with a fresh independent time \(\tau _1\sim \operatorname{Exp}(r)\) and the same outcome probabilities. If it divides, keep only its inhibitor-free daughter as the next macrocell generation. If it creates a second inhibitor, delete the entire cell family from the comparison subtree.

At a division of an \(i=1\) cell, exactly one daughter has inhibitor count zero. Which daughter it is depends only on the inhibitor allocation coin, independently of all substrate allocation coins. Its substrate count is therefore an ordinary \(\operatorname{Bin}(S,1/2)\) variable. The other daughter is deleted from this comparison subtree. An empty daughter is also deleted. This is an exact deletion construction inside the original model; neither the rates nor the daughter allocation law of a retained cell are changed. It is coupled to the original population up to the latter's lifetime, which is all the comparison proof requires.

In operational time, the excess \(S-1\) has birth rate \(b\) per particle in both phases. Its per-particle death rate is zero in phase zero and \(d\) in phase one. A macrocell therefore has zero, one, or two children. In the high-count skeleton their substrate multipliers are

\[
\begin{cases}
e^{b\tau_0}/2 \text{ for each of two children},
&\text{with probability }\lambda/r,\\
e^{b\tau_0+(b-d)\tau_1}/2 \text{ for one child},
&\text{with probability }c\lambda/r^2,\\
\text{no children},&\text{with probability }c^2/r^2.
\end{cases}
\tag{C.1}
\]

The exponential times are independent of these outcome flags. At different macrocells all future inputs are independent. Sibling multipliers in the two-child outcome agree in the skeleton, and their finite-count allocations are dependent; neither fact is an independence assumption in the argument below.

Let \(\nu _d\) be the finite intensity measure of the log multipliers in (C.1): a two-child outcome contributes two atoms, and a one-child outcome contributes one. Its exponential moment is

\[
m_d(q)=\int e^{qy}\nu_d(dy)
=\frac{\lambda2^{-q}}{r-bq}
\left(2+\frac{c}{r-(b-d)q}\right),
\qquad 0\le q\lt q_{\max}:=r/b.
\tag{C.2}
\]

To check (C.2), the direct-division term is
\((2\lambda /r) 2^{-q} \mathbb E \exp (b q \tau _0)\); the return term is
\((c \lambda /r^2) 2^{-q} \mathbb E \exp (b q \tau _0) \mathbb E \exp ((b-d) q \tau _1)\).
The exponential transform \(\mathbb E \exp (a \tau )=r/(r-a)\) gives the formula. Because \(d\ge 0\), the second denominator is positive throughout the stated domain. The first term alone tends to infinity as \(q\) increases to \(q_\max\). The transform is finite on an open neighborhood of every point of \([0,q_\max )\), including a sufficiently small negative neighborhood of zero. These facts follow directly from the two denominators and hold even when \(b-d\) is negative or zero.

**Theorem C1 (finite-feedback macrocell criterion).** If

\[
\inf_{0\le q\lt r/b} m_d(q)>1,
\tag{C.3}
\]

then the original complete population explodes with positive probability from every finite initial state containing a cell with \(s\ge 2\). The only inhibition value entering (C.3) is \(d=\beta (1)\); all finite values \(\beta (i)\) for \(i\ge 2\) are arbitrary.

The proof is given in the following three subsections. Condition (C.3) is also a computable sufficient condition at fixed finite feedback, and can hold when \(\Delta \lt 0\); no necessity claim for the original population is made from this macrocell selection.

### C2. A self-contained one-type tilted finite-block lemma

For the skeleton let \(Z_n(B)\) count generation-\(n\) descendants whose total log multiplier lies in a Borel set \(B\). Independence of fresh offspring mechanisms, followed by conditional expectation and induction, gives

\[
E Z_n(B)=\nu_d^{*n}(B).
\tag{C.4}
\]

This is a first-moment identity; it does not require independence of children within one reproduction event. In particular, for each fixed \(R>1\), the expected number with mass multiplier at least \(R\) is \(\nu _d^{*n}([\log  R,\infty ))\).

The continuous positive function \(m_d\) tends to infinity at the finite right endpoint of its domain. It therefore attains its infimum at some \(q_*\) in \([0,q_\max )\). Let \(M=m_d(q_*)>1\) and define the probability measure

\[
Q_*(dy)=\frac{e^{q_*y}\nu_d(dy)}M.
\tag{C.5}
\]

Under \(Q_*\) the variable \(Y\) has finite second moment, because the transform (C.2) is finite on an open neighborhood of \(q_*\). Its variance is strictly positive: the direct-division component has positive weight and is the continuous nonconstant variable \(b \tau _0-\log 2\), and exponential tilting preserves that positive nonconstant component. Differentiation under the integral is justified by the same neighborhood of finite moments. If \(q_*>0\), its mean is \(m_d'(q_*)/M=0\); if \(q_*=0\), its mean is nonnegative by the one-sided derivative condition for a minimum. Let \(Y_1,Y_2,\ldots\) be iid with law \(Q_*\), and \(S_n=\sum  Y_j\).

If \(q_*=0\) and \(E_*Y>0\), the law of large numbers gives \(\Pr _*(S_n\ge \log  R)\longrightarrow 1\). If \(q_*=0\) and \(E_*Y=0\), the central limit theorem with the strictly positive finite variance gives \(\Pr _*(S_n\ge \log  R)\longrightarrow 1/2\). In both cases (C.4) equals \(M^n\) times this probability and tends to infinity.

If \(q_*>0\), choose \(a>0\) with \(q_* a\lt \log  M\). Exponential tilting yields

\[
\begin{split}
\nu_d^{*n}([\log R,\infty))
&=M^nE_*[e^{-q_*S_n}\mathbf1_{\{S_n\ge\log R\}}]\\
&\ge \exp\{n(\log M-q_*a)\}
\Pr_*\{\log R\le S_n\le an\}.
\end{split}
\tag{C.6}
\]

The probability on the last line tends to \(1/2\): after division by the standard deviation times \(\sqrt{n}\), the lower endpoint tends to zero and the upper endpoint tends to infinity, and the ordinary centered central limit theorem applies. Thus (C.6) also tends to infinity. This proves that some finite macro-generation depth \(n\) has expected number of endpoint multipliers at least \(R\) strictly exceeding one.

Fix such \(n\). In this finite potential tree each macrocell has at most two children and uses at most two independent exponential phase times. Require each used phase time along a counted path to be at most \(L\). As \(L\) increases, these restricted counts increase to the unrestricted count and are bounded by \(2^n\). Monotone convergence supplies one finite \(L\) for which their expectation still exceeds one. This proves the required skeleton finite-block assertion, including the boundary minimizer \(q_*=0\) and the right-hand moment-domain boundary.

### C3. Uniform operational-path concentration in the phase with one inhibitor

Endpoint concentration alone would be insufficient here: while inhibitor count is one, a finite-count cell can lose substrate and spend more physical time than its endpoint suggests. The following compact-time estimate controls that issue.

Let \(Z_m(u)\) be a linear birth-death process started at \(m\), with per-particle birth and death rates \(b,d\); put \(g=b-d\). It is the sum of \(m\) independent processes started at one and is nonexplosive on finite operational intervals, for instance by domination by a rate-\(b\) Yule process. The process

\[
M_m(u)=m^{-1}e^{-gu}Z_m(u)
\]

is a square-integrable martingale of mean one. Its quadratic variation or the second-moment differential equation gives

\[
E|M_m(L)-1|^2
=\frac{b+d}{m}\int_0^L e^{-gu}\,du.
\]

Doob's square-integrable martingale inequality consequently gives

\[
E\sup_{0\le u\le L}|M_m(u)-1|^2
\le\frac{4(b+d)}m\int_0^L e^{-gu}\,du.
\tag{C.7}
\]

The integral is finite for every fixed finite \(d,L\); it is exactly \(L\) when \(g=0\). Since \(S_s=1+Z_{s-1}\), (C.7) implies

\[
\sup_{0\le u\le L}
\left|\frac{S_s(u)}s-e^{gu}\right|
\xrightarrow[s\to\infty]{\Pr}0.
\tag{C.8}
\]

Indeed, multiply \(M_{s-1}-1\) by the bounded factor \((1-1/s)e^{gu}\); the remaining deterministic error has supremum at most \((1+e^{\max (g,0)L})/s\). The same estimate with \(d=0\) handles the phase with zero inhibitors. These operational representations remain exact at substrate count one, where the excess is zero; no inaccessible state zero has been inserted into a retained cell's chemical evolution.

At a division, for a parent count \(m\) tending to infinity, \(\operatorname{Bin}(m,1/2)/m\) tends in probability to \(1/2\), by its variance bound \(1/(4m)\). Conditional on a randomly sized parent, fresh reaction families and allocation coins are independent of the past. Induction over the fixed finite potential tree, using (C.8) at each phase and the binomial estimate at each division, therefore gives simultaneous convergence of the rescaled endpoint counts and all rescaled operational paths to the skeleton, on the event that the relevant phase times are at most \(L\). The parent sizes tend to infinity in probability because each finite skeleton multiplier is strictly positive. Only finitely many phases and divisions are involved, so a finite union of these probability bounds suffices. This argument does not use independence of sibling substrate counts.

For a path through at most \(n\) successful macrocells with phase times bounded by \(L\), every skeleton substrate value, including points during its phases, is at least

\[
\alpha=2^{-n}e^{-dnL}
\tag{C.9}
\]

times its block's initial substrate. Each completed macrocell divides once, the phase-zero growth is nonnegative, and each phase-one duration contributes a factor at least \(e^{-dL}\), which proves (C.9). Choose \(\delta =\alpha /2>0\).

For an actual block starting at \(s\), count only depth-\(n\) inhibitor-free macro-descendants satisfying the same time cutoffs, the endpoint condition \(S_{\mathrm{final}}\ge R s\), and the condition \(S(u)\ge \delta  s\) at every point along their block path. Call this count \(N_s\). It is at most \(2^n\). The path condition converges to an automatic skeleton condition by (C.8)-(C.9). Every finite path's final skeleton log multiplier has a continuous distribution, because it contains an independent nonzero \(b \tau _0\) component; hence the boundary \(S_{\mathrm{final}}/s=R\) has probability zero. The phase-time boundaries also have probability zero. Simultaneous finite-tree convergence therefore yields

\[
N_s\ \Longrightarrow\ N_\infty,
\qquad E N_\infty>1.
\tag{C.10}
\]

Here \(N_\infty\) is exactly the time-truncated skeleton count constructed in Section C2. This establishes a genuine finite-count comparison, even when \(d\) is much larger than \(b\). The resulting substrate cutoff is allowed to depend on the finite value \(d\).

### C4. A supercritical subtree with a finite physical clock

As in Section P2.2, for sufficiently large \(s_*\), the finitely many tail infima

\[
a_k=\inf_{s\ge s_*}\Pr(N_s\ge k),\qquad 1\le k\le2^n,
\]

are the tails of a bounded offspring variable \(X\) with \(\mathbb EX=\sum  a_k>1\). Each block started at any \(s\ge s_*\) stochastically dominates this same law. Independent fresh inputs in distinct descendant macrocells, together with independent thinning uniforms, embed an ordinary supercritical Galton-Watson process. On its positive-probability survival event, every retained block generation has initial substrate at least \(R\) times its parent's block size.

Every retained macrocell uses at most \(2L\) operational time. Throughout a good block starting at size \(s\), its ancestral cells have actual substrate at least \(\delta  s\). Therefore its total physical duration along a retained path is at most \(2nL/(\delta  s)\). An infinite path through surviving blocks has physical duration at most

\[
\frac{2nL}{\delta s_*}\sum_{j\ge0}R^{-j}\lt \infty.
\tag{C.11}
\]

It contains infinitely many actual divisions. If the full process has not already exploded on a different branch, its jumps thus accumulate by the finite time (C.11). The finite access argument of Section P2.4 reaches a sufficiently large inhibitor-free cell from any initial state containing \(s\ge 2\). This completes the proof of Theorem C1. \(\square\)

### C5. Critical explosion and the exact large-feedback sign boundary

**Corollary C2 (every killed-critical point is explosive at finite feedback).** If \(\Delta (b,c,\lambda )=0\), the original complete population has positive explosion probability for every finite nonnegative feedback function with \(\beta (0)=0\), from every finite initial population containing a cell with \(s\ge 2\).

**Proof.** With \(d=\beta (1)\), the direct-division part of (C.2) is

\[
m_0^{\rm kill}(q)=\frac{\lambda2^{1-q}}{r-bq},\qquad
m_0^{\rm kill}(q)-1=\frac{\kappa(q)}{r-bq}\ge0,
\quad 0\le q\lt r/b.
\tag{C.12}
\]

The extra return term in (C.2) is strictly positive throughout this domain, since \(b,c,\lambda >0\) and \(d\) is finite. Thus \(m_d(q)>1\) at every point. Continuity, attainment of the minimum, and divergence at the finite right endpoint, all established after (C.2), give \(\inf  m_d>1\). Theorem C1 applies. There is no missing \(q=0\) case: the same argument works when the minimum of \(\kappa\) occurs there, including \(\lambda =c\). \(\square\)

Combining Corollary C2 with Theorem P1 gives **feedback-independent explosion for \(\Delta \ge 0\)**, where feedback-independent means validity for every fixed finite feedback function. For \(\Delta >0\), the zero-inhibitor subtree gives a clean-start probability bound independent of all positive-inhibitor coefficients. At \(\Delta =0\), the construction and its probability may depend on \(\beta (1)\); no lower probability bound uniform as \(\beta (1)\) tends to infinity is asserted.

Combining this explosion result with Theorem S4 yields the following closed classification of *finite strong-feedback stabilizability*:

* If \(\Delta \lt 0\), there exists a finite \(d_*\) such that every feedback law satisfying \(\beta (i)\ge d_*\) for all \(i\ge 1\) makes the complete population nonexplosive. In particular a sufficiently large finite linear coefficient suffices.
* If \(\Delta \ge 0\), no finite nonnegative feedback law with \(\beta (0)=0\) removes the positive explosion probability from nondegenerate finite initial states.

The distinction at equality is genuine. The zero-inhibitor killed comparison process is nonexplosive at \(\Delta =0\), whereas the original process with every finite value of \(\beta (1)\) is explosive with positive probability. This compares two precisely defined processes; it makes no assertion that a pathwise or distributional limit as \(\beta (1)\) tends to infinity has been proved.

**Corollary C3 (uniform stabilization over division rates).** For the linear family \(\beta _d(i)=d i\), a single finite \(d\) making the original whole population nonexplosive for every \(\lambda \ge 0\) exists if and only if \(c>b\). The same necessity holds for every fixed finite feedback function with \(\beta (0)=0\), and the same sufficiency holds for functions bounded below by the explicit constant in Corollary S6.

**Proof.** If \(c>b\), Corollary S6 proves that
\(d\ge b(1+2b/(c-b))\) suffices for every division rate. If \(c\le b\), take \(\lambda =b/\log 2\). The scalar minimum is \(\Delta =b-c\ge 0\), so Theorem P1 or Corollary C2 gives positive population explosion probability for every fixed finite feedback law. \(\square\)

At the formerly unresolved endpoint \(c=b, \lambda =b/\log 2\), the protected score is still \(\Gamma =-\mathbb E \beta (I_*)\lt 0\) for every original nonzero finite-order inhibition law. The original population nevertheless explodes with positive probability by Corollary C2, while each independently continued prescribed tagged construction is conservative. This extends the separation of Corollary P2 to \(c=b\) with the same precise convention concerning the minimal population lifetime.

## Part IV. Power certificates and exact finite-feedback stabilizability

### S1. Model and conventions

Use the physical count rates of Section F1
\(b s(s-1)\), \(\beta (i) s(s-1)\), \(c s\), and \(\lambda  s\) for substrate
birth, substrate death, inhibitor birth, and fragmentation, respectively.
Here \(b,c>0\), \(\lambda \ge 0\), \(\beta (0)=0\), and \(\beta (i)\) is finite at every
integer. In the theorems about strong feedback assume additionally
\(\beta (i)\ge d\) for every \(i\ge 1\). In particular \(\beta (i)=d i\) and every
nonnegative polynomial feedback with linear coefficient at least \(d\)
qualify. All molecules are assigned independently to two fair daughters.
Both daughters, including inert empty daughters, are retained.

The zero-inhibitor pruned process starts with inhibitor count zero. An
inhibitor-birth event deletes that entire cell from the pruned process.
Otherwise substrate births and fair binomial division remain. It is an
exact selected subtree of the original process, up to the original lifetime.
In the pruned process a cell of size \(s\) is killed at rate \(c s\).
The pruning is a proof device, not a modification of the claimed chemical
model.

Write \(L=\log  2\) and, for real \(q\ge 0\),

\[
 B_q=bq+\lambda(2^{1-q}-1),\qquad
 \kappa(q)=B_q-c,
 \qquad \Delta(b,c,\lambda)=\min_{q\ge0}\kappa(q).
\]

### S2. Uniform power expansions

**Lemma S1.** For each fixed \(q>0\) there is a finite constant \(C_q\) such
that, for all integers \(s\ge 1\),

\[
\begin{split}
\left|s(s-1)((s+1)^q-s^q)-q s^{q+1}\right|&\le C_qs^q,\\
\left|s(s-1)((s-1)^q-s^q)+q s^{q+1}\right|&\le C_qs^q,\\
\left|2\mathbb E\operatorname{Bin}(s,1/2)^q-2^{1-q}s^q\right|
 &\le C_qs^{q-1}.
\end{split}
\]

Set \(0^q=0\). The constants need not be uniform as \(q\) approaches zero.

*Proof.* For the first two estimates apply Taylor's theorem to \(x^q\) on
\([s-1,s+1]\) for \(s\ge 2\), using a separate finite bound at \(s=1,2\) when
necessary. The first derivative is \(q s^{q-1}\); multiplying the
\(O_q(s^{q-2})\) remainder by \(s(s-1)\) and the omitted linear factor \(-s\)
gives \(O_q(s^q)\).

For the third estimate let \(B\sim \operatorname{Bin}(s,1/2)\) and \(m=s/2\). On \(B\ge m/2\),
Taylor's second derivative on the interval between \(B\) and \(m\) is bounded
in absolute value by a constant times \(s^{q-2}\). The expected quadratic
remainder is therefore at most \(C_q s^{q-2} \operatorname{Var}(B)=C_q s^{q-1}\).
On \(B\lt m/2\), the absolute difference
\(B^q-m^q-q m^{q-1}(B-m)\) is at most \(C_q s^q\). Exponential Markov with
\(t=\log  3\) gives

\[
 \Pr(B\lt s/4)\le\left(\frac23\,3^{1/4}\right)^s=\rho^s,
 \qquad \rho\lt 1
\]

because \(16\lt 27\). Since \(\sup _{s\ge 1} s \rho ^s\lt \infty\), this contribution
is also \(O_q(s^{q-1})\). The expectation of the *unrestricted* linear
Taylor term is zero. Thus the two event bounds prove the result, including
noninteger powers below one. Multiply by two and adjust the constant.

### S3. A localization lemma that retains the whole population

**Lemma S2.** Let \(q>0\) and \(h:\mathbb N_0\longrightarrow[\varepsilon,1]\) for some
\(\varepsilon >0\). Put

\[
 V(\mathcal X)=\sum_{(s,i)\in\mathcal X,\ s\ge1}h(i)s^q.
\]

If the physical population generator satisfies \(LV\le C V\) with \(C\ge 0\) at every
finite state, then the original whole-population process is nonexplosive.
The same statement applies to the pruned process with \(h=1\).

*Proof.* Localize first in finite sets of total substrate, inhibitor and
compartment counts. Dynkin's formula and multiplication by \(\exp (-Ct)\)
give the usual stopped nonnegative-supermartingale bound. Consequently,
for every finite \(T\) and positive \(n\),

\[
 \Pr\{V\text{ reaches }n\text{ by }T\text{ before the lifetime}\}
 \le e^{CT}V(\mathcal X_0)/n.
\]

To justify removal of the additional localizations, it is enough to show
that explosion while \(V\le n\) is impossible. This bound implies at most
\(n/\varepsilon\) active compartments and at most \((n/\varepsilon )^{1/q}\)
substrates in any one of them. Thus total substrate is bounded by a
deterministic finite constant depending on \(n,q,\varepsilon\). Substrate-birth,
inhibitor-birth and fragmentation intensities are bounded on this event.
Their counts on \([0,T]\) are dominated by Poisson counts with finite rates
using the standard stopped random-time-change construction. Substrate
deaths cannot outnumber initial substrate plus substrate births, because
fragmentation conserves substrate. Inhibitor counts increase only at the
already controlled inhibitor-birth events. Empty daughters are created
only by the already controlled division events. All jumps are therefore
finite in number, even though the death intensity itself need not have
a uniform bound in the unrestricted inhibitor count. This also proves
that the finite-state localizations can be removed. Finally send \(n\) to
infinity in the displayed bound.

This argument is why omitting inert empty cells and inhibitor counts
from \(V\) does not omit an explosion mechanism.

### S4. The nonexplosion half of the pruned-process classification

**Theorem S3.** The zero-inhibitor pruned process is nonexplosive whenever
\(\Delta (b,c,\lambda )\le 0\), including equality.

*Proof.* If there exists \(q>0\) with \(\kappa (q)\le 0\), apply Lemma S1 to
\(V=\sum  s^q\). Its generator is bounded above by

\[
 \mathcal LV\le \kappa(q)\sum s^{q+1}+C_{q,b,\lambda}\sum s^q
 \le C_{q,b,\lambda}V.
\]

The kill term is exactly \(-c s^{q+1}\). Lemma S2 applies. Suppose instead
the only nonpositive minimum occurs at \(q=0\). Then \(\lambda \le c\).
Within each living cell introduce operational time \(du=s dt\).
The first division-or-kill time is exponential with parameter
\(\lambda +c\), independently of the rate-\(b\) Yule evolution of \(s-1\).
It occurs after finite operational time and hence after finitely many
substrate births almost surely. At that event the cell has at most two
living children with probability \(\lambda /(\lambda +c)\) and none otherwise.
The entire genealogy is dominated by a binary Galton--Watson tree of mean
\(2\lambda /(\lambda +c)\le 1\). This nondegenerate tree is finite almost surely,
including the critical equality \(\lambda =c\) (recall \(c>0\)). Every finite
cell lifetime contains finitely many jumps, so the whole pruned process
has finitely many jumps. The case \(\lambda =0\) is included. Finally,
\(\kappa (q)\longrightarrow \infty\) as \(q\longrightarrow \infty\), so the two cases exhaust
\(\Delta \le 0\).

Together with the finite-count expanding-tree construction in Theorem P1, Theorem S3 gives an exact dichotomy for the pruned process: it is explosive with positive probability exactly when the minimum cumulant is strictly positive.

### S5. A two-level inhibitor weight closes the strong-feedback safe side

**Theorem S4 (explicit whole-population certificate).** Suppose there is
\(q>0\) such that \(\eta =-\kappa (q)>0\). Define \(A=B_q\).

If \(A\le 0\), the complete original population is nonexplosive for every
nonnegative feedback \(\beta\).

If \(0\lt A\lt c\), set

\[
 \varepsilon=\frac{c-A}{c}=\frac{\eta}{c},\qquad
 d_*(q)=\frac{A}{q}\left(1+\frac{\lambda2^{-q}}{c-A}\right).
\]

Then the complete original population is nonexplosive whenever
\(\beta (i)\ge d_*(q)\) for every \(i\ge 1\). The threshold inequality is closed.

*Proof.* In the first case use \(h(i)=1\). Inhibitor births do not change
\(V\), and substrate deaths only decrease it. Lemma S1 gives \(LV\le CV\)
since its leading coefficient is \(A\le 0\).

For the second case choose \(h(0)=1\) and \(h(i)=\varepsilon\) for \(i\ge 1\).
At a fair division, substrate and inhibitor daughter counts are
independent binomials, and

\[
 \mathbb Eh(\operatorname{Bin}(i,1/2))
 =\varepsilon+(1-\varepsilon)2^{-i}.
\]

For an inhibitor-free cell the leading coefficient of \(s^{q+1}\) in
\(LV\) is

\[
 bq+\lambda(2^{1-q}-1)+c(\varepsilon-1)
 =A-c+c\varepsilon=0.
\]

For an inhibited cell replace its death coefficient by the lower bound
\(d_*\); this is an upper bound on its generator contribution since each
death decreases \(h(i)s^q\). In particular the constants in the remainder
do not depend on an unbounded \(\beta (i)\). Inhibitor birth leaves its weight
unchanged. Since \(2^{-i}\le 1/2\), its leading coefficient is at most

\[
 \varepsilon(A-q d_*)+\lambda(1-\varepsilon)2^{-q}=0.
\]

Lemma S1 bounds all remaining terms by \(C s^q\), uniformly in \(i\).
Because \(h(i)\ge \varepsilon\), the population sum is at most \((C/\varepsilon )V\).
Apply Lemma S2. At finite small substrate counts the same uniform power
remainders apply, so no large-count-only conclusion is being used.

**Corollary S5 (exact finite-feedback stabilizability).** Fix \(b,c>0,\lambda \ge 0\)
and take \(\beta _d(i)=d i\) (or any family satisfying \(\beta _d(i)\ge d\) for
\(i\ge 1\)). If \(\Delta \lt 0\), the complete population is nonexplosive for every
sufficiently large finite \(d\). If \(\Delta \ge 0\), the expanding clean-subtree
theorem for the strict case and the one-inhibitor-return theorem for
the equality case give positive complete-population explosion probability for
*every* finite \(d\), and indeed for every finite nonnegative feedback
function, from any finite initial population with a cell satisfying \(s\ge 2\).
Here \(\Delta \ge 0\) implies \(\lambda >0\), and a single division can allocate all
substrate to one daughter and all inhibitors to the other with positive
probability. In the strict case \(\Delta >0\), for a clean initial cell the
same lower-bound event is independent of \(d\); for a dirty initial cell
no uniform-in-\(d\) lower probability is asserted. At equality, even the
clean-start event may depend on \(\beta (1)\). If the negative minimum for \(\Delta \lt 0\) occurs at
\(q=0\), continuity still supplies a positive \(q\) with \(\kappa (q)\lt 0\), as
required by S4.

Thus a finite stabilizing linear feedback exists exactly on the strict
negative side of the boundary. Its equality side is resolved by the
separate one-inhibitor-return construction, not by S4 alone. The full
fixed-\(d\) boundary inside \(\Delta \lt 0\) is not settled. Higher-order-only feedback with
\(\beta (1)=0\) is not covered by the strong-feedback safety claim; it is
still covered by the feedback-independent explosion theorem.

### S6. The boundary is explicit

For \(\lambda =0\), \(\Delta =-c\). For \(\lambda >0\), strict convexity in \(q\)
and differentiation give

\[
q_* = \max\left\{0,1+\frac{\log(\lambda L/b)}{L}\right\},
\]

\[
\Delta=\begin{cases}
\lambda-c,&2\lambda L\le b,\\
\displaystyle\frac bL\{1+\log(2\lambda L/b)\}-\lambda-c,
&2\lambda L>b.
\end{cases}
\]

These expressions agree with their first derivatives at the junction.
The function is strictly increasing up to \(\lambda =b/L\) and strictly
decreasing thereafter, with

\[
 \max_{\lambda\ge0}\Delta=b-c,\qquad
 \Delta(b,c,b/L)=b-c.
\]

Consequently the open set \(\Delta >0\) is nonempty exactly when \(c\lt b\).
Its lower endpoint is \(\lambda _-=c\) if
\(c\le b/(2L)\); otherwise it is the unique lower root of the second branch.
Its upper endpoint is the unique root above \(b/L\) of that branch. Both
endpoints are nonexplosive for the **pruned** process and explosive with
positive probability for the full original model at every finite feedback,
by the critical return theorem. At \(c=b\), the set \(\Delta \ge 0\) is the single
point \(\lambda =b/L\); at \(c>b\) it is empty. In particular this result gives
new full-population conclusions in parameter regions with negative
protected-lineage log growth, rather than renaming an old sufficient
lineage bound.

**Corollary S6 (uniform suppression when inhibitor production is faster
than substrate branching).** If \(c>b\), then

\[
 d\ge b\left(1+\frac{2b}{c-b}\right)
\]

is sufficient for nonexplosion of the complete original population for
every \(\lambda \ge 0\), whenever \(\beta (i)\ge d\) for all \(i\ge 1\).

*Proof.* For \(0\le \lambda \le 4b\), use \(q=1\), \(A=b\), and
\(\eta =c-b\); S4 requires only
\(d\ge b(1+\lambda /[2(c-b)])\), which the displayed bound implies.
For \(\lambda \ge 4b\), use \(q=2\) and \(A=2b-\lambda /2\le 0\), independently
of feedback. At the endpoint \(c=b\), the critical return theorem instead
proves that every finite feedback has positive explosion probability at
\(\lambda =b/L\).

## Part V. Exact allocation design for finite-order lineage certificates

### A1. What is solved and what is not

Theorem F1 proves positive population explosion when its protected
lineage score is positive. Section F6 optimizes allocation for linear inhibition.
This note solves the **universal fair-allocation range** exactly: fair binary
allocation optimizes that certificate over all finite random allocation laws
and all division coefficients whenever the highest inhibitor reaction order is
at most six. At order seven the assertion ceases to hold, and an explicit
biased binary law passes the certificate in a parameter regime where every
fair-binary/vertex mixture fails it. Fair binary is strictly locally suboptimal
for every pure order at least seven.

For arbitrary finite order, the optimization reduces to a finite-dimensional
strictly convex problem. An optimal design exists and uses at most
\(\lceil R/2\rceil\) distinct nondegenerate binary splits. A one-variable entropy
inequality gives a necessary and sufficient global optimality certificate.
This does **not** assert that every higher-order optimum is deterministic,
nor give a closed formula for every optimal bias.

All these statements concern the established sufficient lineage certificate.
Failure of that certificate, even after optimization over allocations, does
not imply population nonexplosion. The population-versus-lineage separation is proved in Theorem M3.

### A2. Definitions

Fix the chemistry parameters \(c>0\) and nonnegative coefficients
\(\theta _1,\ldots ,\theta _R\), with \(\theta _R>0\) after deleting trailing zero
coefficients. Put

\[
\gamma_r=\theta_r r!c^r.
\]

For a random allocation vector \(P\) in a finite simplex, write

\[
H=\mathbb E\left[-\sum_jP_j\log P_j\right],\qquad
A_k=\mathbb E\left[1-\sum_jP_j^{k+1}\right].
\]

Only nondegenerate laws, equivalently \(H>0\) or \(A_1>0\), enter the score.
For division coefficient \(\lambda >0\), define the certificate cost

\[
\mathcal C(\lambda,\nu)
=\lambda H+
\sum_{r=1}^R\frac{\gamma_r}{\prod_{k=1}^r(\lambda A_k)}.
\tag{A.1}
\]

The score in Theorem F1 is \(\Gamma =b-C\); hence Theorem F1 applies whenever \(b>C\).

For a binary split with probabilities \(p,1-p\), set

\[
h(p)=-p\log p-(1-p)\log(1-p),\quad
a_k(p)=1-p^{k+1}-(1-p)^{k+1},
\tag{A.2}
\]

and, for \(0\lt p\le 1/2\),

\[
d_k(p)=a_k(p)/h(p),\qquad d_k(0)=0.
\tag{A.3}
\]

The extension is continuous because
\(a_k(p)=(k+1)p+O(p^2)\) while
\(h(p)=p \log (1/p)+O(p)\). Coordinates equal to zero in a larger simplex are
allowed, as in the model of Section F1. Thus every binary design below is admissible
for every prescribed maximum daughter number \(K\ge 2\), by padding with zeros.

### A3. Multiway allocation is dominated by binary allocation at equal entropy rate

### Theorem A1 — Binary reduction

For every finite \(K\), nondegenerate random allocation law on \(\Delta _K\) and
division coefficient \(\lambda >0\), there exist a random binary allocation law
and a finite positive coefficient \(\lambda _B\) such that

\[
\lambda_B H_B=\lambda H,\qquad
\lambda_B A_{k,B}\ge\lambda A_k\quad(k\ge1).
\tag{A.4}
\]

Consequently the binary design has certificate cost at most the original
cost for every finite nonnegative feedback polynomial, simultaneously.
If the original law gives positive probability to a vector with at least
three positive coordinates, all the collision inequalities in (A.4) are
strict, and the cost strictly decreases whenever some \(\theta _r>0\).

The division coefficient generally changes; this is not a comparison at
fixed \(\lambda\).

**Proof.** For a deterministic vector \(p=(p_1,\ldots ,p_K)\), put
\(w_j=p_j+\ldots +p_K\). Whenever \(w_j>0\), put \(t_j=p_j/w_j\), for
\(j=1,\ldots ,K-1\). Ignore terms with \(w_j=0\). The entropy chain rule and a
telescoping identity give

\[
H(p)=\sum_{j=1}^{K-1}w_jh(t_j),
\tag{A.5}
\]

\[
1-\sum_{j=1}^Kp_j^{k+1}
=\sum_{j=1}^{K-1}w_j^{k+1}a_k(t_j).
\tag{A.6}
\]

For (A.6), each summand is
\(w_j^{k+1}-p_j^{k+1}-w_{j+1}^{k+1}\). For (A.5), the same cancellation
applies to \(-p_j \log  p_j-w_{j+1}\log  w_{j+1}+w_j \log  w_j\).
Both identities include zero coordinates by continuity.

Define a finite measure on nontrivial binary splits by

\[
\mu_B(B)=\lambda\,\mathbb E\sum_{j=1}^{K-1}
w_j\mathbf1_{\{0\lt t_j\lt 1\}}
\mathbf1_{\{\min(t_j,1-t_j)\in B\}}.
\tag{A.7}
\]

Its mass \(\lambda _B\) is positive because \(H>0\), and is at most
\(\lambda (K-1)\). Normalize it to obtain the binary law. Equations
(A.5)-(A.6), symmetry, and \(w_j^{k+1}\le w_j\) show (A.4).
If at least three coordinates are positive, after the first positive
coordinate is removed some nontrivial split has \(0\lt w_j\lt 1\); its term is
strictly increased for every \(k\ge 1\). Expectation preserves strictness on
an event of positive probability. All denominators in (A.1) are positive
and the cost is strictly decreasing in every collision rate used by a
positive feedback coefficient. This proves all assertions. QED.

This argument is about an exact design reduction of the specific lineage
criterion. It does not assert that replacing a population's division law
orders its actual explosion probability.

### A4. A sharp six-order entropy-product inequality

Write \(\ell =\log  2\) and \(a_k^*=1-2^{-k}\).

### Lemma A2 — Supporting entropy inequalities

For every finite deterministic probability vector \(p\) and each
\(r=1,\ldots ,6\),

\[
\sum_{k=1}^r\frac{1-\sum_jp_j^{k+1}}{a_k^*}
\le\frac r\ell H(p).
\tag{A.8}
\]

Equality holds exactly when \(p\) is a simplex vertex or has precisely two
positive coordinates, both equal to \(1/2\).

**Proof for binary vectors.** Set \(x=1-2p\), using symmetry to take
\(0\le p\le 1/2\), hence \(0\le x\le 1\). The elementary power series and finite
binomial expansion are

\[
h(p)=\ell-\sum_{n\ge1}\frac{x^{2n}}{2n(2n-1)},
\tag{A.9}
\]

\[
\frac{a_k(p)}{a_k^*}
=1-\sum_{n=1}^{\lfloor(k+1)/2\rfloor}
\frac{\binom{k+1}{2n}}{2^k-1}x^{2n}.
\tag{A.10}
\]

The series is absolutely convergent on \([0,1]\). For example, differentiate
it on \([0,1)\) to obtain the elementary log ratio, then use continuity at
\(x=1\); its coefficients are summable.

The difference of the right and left sides of (A.8) is

\[
F_r(x)=\sum_{n\ge1}c_{r,n}x^{2n},\qquad
c_{r,n}=B_{r,n}-\frac r{\ell\,2n(2n-1)},
\tag{A.11}
\]

where

\[
B_{r,n}=\sum_{k=\max(1,2n-1)}^r
\frac{\binom{k+1}{2n}}{2^k-1},
\]

with an empty sum equal to zero. The nonzero finite part is:

| \(r\) | \(B_{r,1}\) | \(B_{r,2}\) | \(B_{r,3}\) | signs of displayed \(c_{r,n}\) |
|---|---:|---:|---:|---|
| 1 | 1 | — | — | \(+\) |
| 2 | 2 | — | — | \(+\) |
| 3 | \(20/7\) | \(1/7\) | — | \(+,-\) |
| 4 | \(74/21\) | \(10/21\) | — | \(+,-\) |
| 5 | \(2609/651\) | \(625/651\) | \(1/31\) | \(+,+,-\) |
| 6 | \(942/217\) | \(2960/1953\) | \(40/279\) | \(+,+,-\) |

All coefficients after the displayed finite part are strictly negative.
Here is a short exact verification of the signs, independent of floating
point arithmetic. The atanh series gives

\[
\frac{56}{81}\lt \ell\lt \frac7{10},\qquad
\frac{56}{81}>\frac{217}{314}.
\tag{A.12}
\]

For the first coefficient, the sequence
\(k(k+1)/(2^k-1)\) is nonincreasing (equal at \(k=1,2\), then strictly
decreasing). Thus for \(r\le 6\) its average is at least
\((1884/217)/6=314/217>1/\ell\), proving \(c_{r,1}>0\).
For \(r=5,6\), the second coefficient is positive already from \(\ell >1/2\).
For \(r=3\) it is negative from \(\ell \lt 1\); for \(r=4\) it is negative from
\(\ell \lt 7/10\). The third coefficients for \(r=5,6\) are negative from
\(\ell \lt 1\). These inequalities prove every sign in the table. The
monotonicity of \(k(k+1)/(2^k-1)\) follows by cross multiplication; after
canceling \(k+1\), its next-minus-current numerator is
\((2-k)2^k-2\), which is negative for \(k\ge 2\).

The coefficients therefore have exactly one change from positive to
negative. Moreover \(\sum _n c_{r,n}=F_r(1)=0\), since at \(p=0\) both
entropy and all collision terms vanish. If the last positive coefficient
has index \(m\), then, for \(0\lt x\lt 1\),

\[
F_r(x)
\ge x^{2m}\sum_{n\ge1}c_{r,n}=0.
\]

For positive coefficients use \(x^{2n}\ge x^{2m}\); for negative
coefficients use \(x^{2n}\le x^{2m}\). The inequality is strict because
the negative tail is nonzero. At \(x=0\) and \(x=1\) equality holds. This
proves the binary claim with exactly the stated equality cases.

For a general vector apply (A.5)-(A.6). Each factor \(w_j^{k+1}\) is
at most \(w_j\), and the binary result applies at each node. A vector with
at least three positive coordinates makes a collision comparison strict,
as in Theorem A1. A biased binary vector also makes the binary inequality
strict. Vertices and fair binary vectors attain equality. QED.

### Theorem A3 — Sharp entropy-product bounds through order six

For every nondegenerate random finite allocation and \(r=1,\ldots ,6\),

\[
\boxed{\quad
\frac{H^r}{A_1A_2\cdots A_r}
\ge\frac{(\log2)^r}{\prod_{k=1}^r(1-2^{-k})}.
\quad}
\tag{A.13}
\]

Equality holds exactly for laws supported on simplex vertices and fair
two-coordinate vectors, with positive probability of a fair split.
The identity of the two positive coordinates may be randomized.

**Proof.** Take expectations in (A.8), divide by \(rH/\ell\), and apply
arithmetic-geometric mean to the positive numbers
\(\ell  A_k/(H a_k^*)\). This gives (A.13). If equality holds, the expected
nonnegative deficit in (A.8) is zero, so the deterministic equality cases
hold almost surely. Conversely, if the total probability of a fair split
is \(\tau >0\), then \(A_k=\tau  a_k^*\) and \(H=\tau  \ell\), giving equality.
QED.

### Corollary A4 — Full low-order design optimum

Suppose the highest active feedback order is \(R\le 6\). Then

\[
\inf_{K\ge2,\,\nu,\,\lambda>0}\mathcal C(\lambda,\nu)
=\min_{u>0}\left\{u\log2+
\sum_{r=1}^R\frac{\gamma_r}{u^r\prod_{k=1}^r(1-2^{-k})}\right\}.
\tag{A.14}
\]

The same infimum holds with any fixed \(K\ge 2\). The scalar minimizer is
unique; it solves

\[
\log2=\sum_{r=1}^R
\frac{r\gamma_r}{u^{r+1}\prod_{k=1}^r(1-2^{-k})}.
\tag{A.15}
\]

All minimizing allocation laws are exactly the fair-binary/vertex laws
above, with \(\lambda  \tau =u\). In particular deterministic fair binary
division is optimal. For a pure active order \(r\le 6\), the existence of a
positive lineage certificate for some admissible allocation law and
some positive division coefficient is equivalent
to

\[
b^{r+1}>
\frac{(r+1)^{r+1}}{r^r}\,
\frac{\theta_r r!c^r(\log2)^r}
{\prod_{k=1}^r(1-2^{-k})}.
\tag{A.16}
\]

**Proof.** Put \(x=\lambda  H\). Equation (A.13) bounds every inverse
product term in (A.1) from below by its fair-binary value at the same
\(x\), simultaneously. Set \(x=u \log 2\). The right side of (A.14) tends
to infinity at zero and infinity and is strictly convex. Its derivative
gives (A.15). Equality in any term with \(\theta _r>0\) forces the equality
law in A3; such laws attain the bound. The pure-order minimization is
elementary and yields (A.16). QED.

Part I's order-one entropy-collision argument is retained
and credited. A3 is a joint product inequality: for example a single
high collision ratio \(A_4/H\) need not be individually maximized by fair
binary division. That individual-coordinate assertion is neither used
nor true.

### A5. Order seven is the first failure of universal fair optimality

For deterministic binary allocation define

\[
L_r(p)=\log\prod_{k=1}^r\frac{a_k(p)}{h(p)}.
\tag{A.17}
\]

For pure order \(r\), minimizing certificate cost over \(\lambda\) is
equivalent to maximizing \(L_r\).

### Theorem A5 — Exact local symmetry transition

Fair binary allocation is a strict local maximum of \(L_r\) for
\(r=1,\ldots ,6\), and a strict local minimum for every integer \(r\ge 7\).
In the latter range it is strictly suboptimal for the pure-order
allocation problem. Together with A4, order seven is the exact first
reaction order at which a nonfair allocation can improve the universal
certificate optimum.

**Proof.** Symmetry gives \(L_r'(1/2)=0\). Direct differentiation gives

\[
L_r''(1/2)
=4\left\{\frac r{\log2}
-\sum_{k=1}^r\frac{k(k+1)}{2^k-1}\right\}.
\tag{A.18}
\]

For \(r\le 6\) the sign is negative by the exact argument for the first
coefficient in Lemma A2. At \(r=7\) the sum is

\[
\frac{251420}{27559}\lt 10\lt \frac7{\log2},
\]

where the second inequality uses \(\log 2\lt 7/10\). Increasing \(r\) past
seven adds
\(1/\log 2-(r+1)(r+2)/(2^{r+1}-1)>0\), because the second term is
less than one for \(r+1\ge 8\) and \(\log 2\lt 1\). Thus the sign is positive
for every later order. Analyticity near \(1/2\) and the nonzero second
derivative prove the strict local assertions. QED.

### Exact parameter witness

Take

\[
b=123/100,\qquad c=1,\qquad
\theta_7=1/5040,\qquad\theta_r=0\ (r\ne7).
\tag{A.19}
\]

Every fair-binary/vertex design has nonpositive best lineage score.
In contrast, the deterministic split \((1/3,2/3)\) at
\(\lambda =27/16\) has

\[
\Gamma>0.0018627289.
\tag{A.20}
\]

The positive lower bound is certified with exact rational arithmetic and
rigorous logarithm intervals, not rounded evaluations. For this split,
\(h=\log 3-(2/3)\log 2\) and every collision term is rational. The checker
also certifies

\[
\frac{\prod_{k=1}^7 a_k(1/3)/h(1/3)^7}
{\prod_{k=1}^7 a_k(1/2)/(\log2)^7}>1.0395911317.
\tag{A.21}
\]

Here \(\beta(i)=\binom{i}{7}\). Theorem F2's slow-division bound, with
\(\delta =77/100\) and \(\alpha =1/4\), has cutoff eight and
\(h_*=(1/2)^7(3/4)=3/512\). Thus the same biased-allocation population
is conservative for

\[
0\le\lambda\le\frac{231}{6553600}
\]

and Theorem F2's fast-division bound makes it conservative for
\(\lambda \ge 1107/200\), since \(A_1=4/9\). At \(\lambda =27/16\), (A.20)
proves positive explosion probability from every finite initial
population with an \(s\ge 2\) compartment. Thus the new design witness
also gives a fully explicit safe--explosive--safe example; its two
safe thresholds remain sufficient bounds rather than exact phase
boundaries.

For clarity, fair-binary **population safety** is not asserted in this
example. The exact statement is that biased allocation enlarges the
parameter region certified explosive by the existing protected-lineage
theorem. All initial-state and model hypotheses of that theorem still
apply.

### A6. Necessary and sufficient optimal-design certificates at every finite order

Define the compact convex set

\[
\mathscr K_R=\operatorname{conv}
\{(d_1(p),\ldots,d_R(p)):0\le p\le1/2\}.
\tag{A.22}
\]

### Theorem A6 — Convex reduction and finite support

For every finite nonnegative feedback polynomial of highest order \(R\),
the exact best lineage-certificate cost is

\[
C_*=
\min_{x>0,\ z\in\mathscr K_R\setminus\{0\}}
\left[x+\sum_{r=1}^R
\frac{\gamma_r}{x^r z_1\cdots z_r}\right].
\tag{A.23}
\]

The minimum has a unique pair \((x_*,z_*)\). It is attained by an
allocation law with at most \(\lceil R/2\rceil\) distinct nondegenerate binary
splits and a finite division coefficient. Therefore some admissible
allocation and division coefficient satisfy the original positive-score
criterion if and only if \(b>C_*\).

For a proposed pair, let

\[
T_r=\frac{\gamma_r}{x^r z_1\cdots z_r},\qquad
w_k=\sum_{r=k}^R\frac{T_r}{z_k}.
\tag{A.24}
\]

It is the global optimum if and only if it is feasible and

\[
x=\sum_{r=1}^RrT_r,
\qquad
\sum_{k=1}^Rw_k d_k(p)\le x\quad(0\le p\le1/2).
\tag{A.25}
\]

Every active split of an optimal design has equality in the latter
inequality. The optimizer need not be selected by local numerical
optimization: (A.25) is a global one-variable certificate.

**Proof.** A1 reduces the infimum to binary laws. For one such law,
put \(x=\lambda  H\) and \(z_k=A_k/H\). Entropy tilting yields

\[
z=\int d(p)\,\frac{h(p)\nu(dp)}H\in\mathscr K_R.
\tag{A.26}
\]

Conversely, a finite convex combination
\(z=\sum _j \alpha _j d(p_j)\) with \(p_j>0\) is realized by

\[
T=\sum_j\frac{\alpha_j}{h(p_j)},\quad
\nu_j=\frac{\alpha_j/h(p_j)}T,\quad
\lambda=xT.
\tag{A.27}
\]

It has the stipulated entropy rate and collision ratios.

All coordinates of the curve are bounded, and \(z_k\ge z_1\).
Its only point with \(z_1=0\) is zero. The objective in (A.23) tends
to infinity as \(x\) tends to zero, as \(x\) tends to infinity, or as
\(z_1\) tends to zero with \(x\) bounded. A nonempty compact sublevel
therefore contains a minimizer. On the positive orthant, the term
\(\gamma _R x^{-R}\prod _k z_k^{-1}\) is strictly convex: its Hessian is
the positive term itself times the sum of the outer product of its log
gradient and the positive diagonal matrix
\(\operatorname{diag}(R/x^2,1/z_1^2,\ldots ,1/z_R^2)\). All other terms are convex.
Consequently the full objective is strictly convex in \((x,z)\) and
the minimizer is unique.

The derivative in \(x\) gives the first equation of (A.25). The
negative derivative in coordinate \(z_k\) is \(w_k>0\). The convex
first-order condition in \(z\) is exactly maximization of \(w\cdot z\)
over \(K_R\). Since

\[
\sum_kw_kz_k=\sum_rrT_r=x,
\]

this is the second condition in (A.25). Convexity makes these
conditions sufficient as well as necessary.

It remains to justify a finite realizable representation, rather than a
possible limiting atom at \(p=0\). The supporting face in (A.25)
cannot contain zero because its support value is \(x>0\). Any convex
representation of \(z_*\) can therefore be taken from its active face,
where all selected \(p\) are strictly positive.

For the cardinality bound, set \(u=p(1-p)\). The recurrence

\[
s_0=2,\quad s_1=1,\quad s_n=s_{n-1}-u s_{n-2}
\]

for \(s_n=p^n+(1-p)^n\) shows that each \(a_k=1-s_{k+1}\) is a
polynomial in \(u\) with zero constant term and degree at most
\(\lfloor(k+1)/2\rfloor\). Thus the vectors \(d(p)\) lie in a linear
subspace of dimension at most \(D=\lceil R/2\rceil\). Their supporting face
has affine dimension at most \(D-1\): the support functional is not
constant on the entire convex set, since it is zero at zero and
positive elsewhere on the curve. Caratheodory's theorem in that face
gives a representation using at most \(D\) active points. Formula
(A.27) realizes it with finite rate. This also proves that the original
infimum is attained and establishes the final iff. QED.

### Equivalent entropy-envelope form

One may work directly with a finite binary event-intensity measure \(\mu\).
Let

\[
u_k=\int a_k(p)\mu(dp),\quad
x=\int h(p)\mu(dp),\quad
D_r=\gamma_r/(u_1\cdots u_r),\quad
\eta_k=\sum_{r=k}^R D_r/u_k.
\]

Then a feasible design is globally optimal exactly when

\[
h(p)\ge\sum_{k=1}^R\eta_k a_k(p)
\quad\text{for every }p\in[0,1/2],
\tag{A.28}
\]

with equality at every active split. Integration gives
\(x=\sum _k \eta _k u_k=\sum _r rD_r\); hence (A.28) includes the rate
stationarity condition. Conversely (A.28) and active equality are the
convex supporting inequalities for (A.23).

No efficient polynomial-time guarantee for obtaining this certificate
is asserted. The useful reduction is that a problem over all laws on
all finite simplexes has a finite-support solution and a single
one-dimensional global inequality. The explicit fair-optimal range
and first symmetry transition are proved separately, without assuming
the unproved claim that all later optima are deterministic.

## References


[AHLL2026] David F. Anderson, A. S. Howells, and Diego Rojas La Luz. Stochastic Reaction Networks Within Interacting Compartments with Content-Dependent Fragmentation. *Bulletin of Mathematical Biology* **88**, 106 (2026). [DOI: 10.1007/s11538-026-01659-7](https://doi.org/10.1007/s11538-026-01659-7).

[Anonymous2026] Anonymous. *Inhibitor segregation can make a nonexplosive reaction network explode*, version 1.0.0-candidate, 31 October 2026. Unrefereed manuscript. [DOI: 10.5281/zenodo.23837953](https://doi.org/10.5281/zenodo.23837953); [manuscript](https://github.com/ipitchford/inhibitor-segregation-explosion/blob/main/manuscript/inhibitor_segregation.tex).

[Atkinson1976] Giles Atkinson. Recurrence of Co-Cycles and Random Walks. *Journal of the London Mathematical Society* **s2-13** (1976), 486–488. [DOI: 10.1112/jlms/s2-13.3.486](https://doi.org/10.1112/jlms/s2-13.3.486). The original paper is reproduced in Appendix A of the [author's Warwick thesis](https://wrap.warwick.ac.uk/id/eprint/136838/1/WRAP_Theses_Atkinson_1976.pdf); its non-atomic hypothesis is handled explicitly in Theorem F6.

[DZ2020] Lorenzo Duso and Christoph Zechner. Stochastic reaction networks in dynamic compartment populations. *Proceedings of the National Academy of Sciences* **117**(37) (2020), 22674–22683. [DOI: 10.1073/pnas.2003734117](https://doi.org/10.1073/pnas.2003734117).

[GR2026] Sandro Gallo and Alejandro Roldán-Correa. *Immigration Processes with Binomial Catastrophes and Random Survival Parameters*. [arXiv:2605.24671v1](https://arxiv.org/html/2605.24671v1) (2026).

[HP2020] Felix Hermann and Peter Pfaffelhuber. Markov branching processes with disasters: Extinction, survival and duality to p-jump processes. *Stochastic Processes and their Applications* **130**(4) (2020), 2488–2518. [DOI: 10.1016/j.spa.2019.07.011](https://doi.org/10.1016/j.spa.2019.07.011). Full preprint version: [arXiv:1808.00073v2](https://arxiv.org/pdf/1808.00073v2), 7 January 2019. The conditional generating-function and survival calculations used here correspond to Lemma 4.9, Remark 4.10, Proposition 4.11, and Remark 4.12.

[HT2001] Peter Harremoës and Flemming Topsøe. Inequalities between entropy and index of coincidence derived from information diagrams. *IEEE Transactions on Information Theory* **47**(7) (2001), 2944–2960. [DOI: 10.1109/18.959272](https://doi.org/10.1109/18.959272).

[Kendall1948] D. G. Kendall. On the Generalized “Birth-and-Death” Process. *Annals of Mathematical Statistics* **19**(1) (1948), 1–15. [DOI: 10.1214/aoms/1177730285](https://doi.org/10.1214/aoms/1177730285).

[KPR2016] Stella Kapodistria, Tuan Phung-Duc, and Jacques Resing. Linear birth/immigration-death process with binomial catastrophes. *Probability in the Engineering and Informational Sciences* **30**(1) (2016), 79–111. [DOI: 10.1017/S0269964815000297](https://doi.org/10.1017/S0269964815000297). [Institutional preprint, 2015-006](https://www.eurandom.tue.nl/reports/2015/006-report.pdf). Lemma 3.1, equation (3.5), gives the factorial moments whose pure-immigration specialization is used here.

[MS2024a] Aline Marguet and Charline Smadi. Spread of parasites affecting death and division rates in a cell population. *Stochastic Processes and their Applications* **168** (2024), 104262. [DOI: 10.1016/j.spa.2023.104262](https://doi.org/10.1016/j.spa.2023.104262); [arXiv:2211.08265v2](https://arxiv.org/pdf/2211.08265v2).

[MS2024b] Aline Marguet and Charline Smadi. Parasite infection in a cell population: role of the partitioning kernel. *Journal of Mathematical Biology* **89**, 14 (2024). [DOI: 10.1007/s00285-024-02110-y](https://doi.org/10.1007/s00285-024-02110-y); [arXiv:2305.06962v3](https://arxiv.org/pdf/2305.06962v3).


[BS2016] Jean Bertoin and Robin Stephenson. Local explosion in self-similar growth-fragmentation processes. *Electronic Communications in Probability* **21** (2016), paper 66. [Full preprint, arXiv:1602.04957](https://arxiv.org/pdf/1602.04957).

[BCK2018] Jean Bertoin, Nicolas Curien, and Igor Kortchemski. Random planar maps and growth-fragmentations. *The Annals of Probability* **46**(1) (2018), 207–260. [DOI: 10.1214/17-AOP1183](https://doi.org/10.1214/17-AOP1183); [author-hosted published text](https://igor-kortchemski.perso.math.cnrs.fr/articles/AOP1183.pdf).

[DPTW2023] Radu Dascaliuc, Tuan N. Pham, Enrique Thomann, and Edward C. Waymire. Doubly stochastic Yule cascades (part II): The explosion problem in the non-reversible case. *Annales de l'Institut Henri Poincaré, Probabilités et Statistiques* **59**(4) (2023), 1907–1933. [DOI: 10.1214/22-AIHP1316](https://doi.org/10.1214/22-AIHP1316).

[Dadoun2020] Benjamin Dadoun. Self-similar growth-fragmentations as scaling limits of Markov branching processes. *Journal of Theoretical Probability* (2020). [DOI: 10.1007/s10959-019-00975-0](https://doi.org/10.1007/s10959-019-00975-0); [full author text, arXiv:1711.06675v2](https://arxiv.org/pdf/1711.06675v2).

[DSP2024] William Da Silva and Juan Carlos Pardo. Multitype self-similar growth-fragmentation processes. *ALEA, Latin American Journal of Probability and Mathematical Statistics* **21** (2024), 985–1040. [DOI: 10.30757/ALEA.v21-40](https://doi.org/10.30757/ALEA.v21-40); [published text](https://alea.impa.br/articles/v21/21-40.pdf).

[Harremoes2009] Peter Harremoës. Joint Range of Rényi Entropies. *Kybernetika* **45**(6) (2009), 901–911. [Published text](https://www.kybernetika.cz/content/2009/6/901/paper.pdf).

[BerrySanders2003] Dominic W. Berry and Barry C. Sanders. Bounds on general entropy measures. *Journal of Physics A: Mathematical and General* **36**(49) (2003), 12255–12265. [DOI: 10.1088/0305-4470/36/49/008](https://doi.org/10.1088/0305-4470/36/49/008); [author text, arXiv:quant-ph/0305059v3](https://arxiv.org/pdf/quant-ph/0305059v3).

[Yoo2026] Byungwoong Yoo. *Fragmentation perturbations and explosion in interacting compartments*, version 1.1.0 (2026). [DOI: 10.5281/zenodo.22728357](https://doi.org/10.5281/zenodo.22728357); [author's account](https://woongworks.com/en-fragmentation-law-explosion/). The author's account was available; the complete preprint was not independently retrieved.

[FiniteCatalyst2026] Anonymous. *Critical nonexplosion and phase transitions in finite-catalyst compartment systems*, version 1.0.0-candidate, revised 20 October 2026. Unrefereed manuscript. [DOI: 10.5281/zenodo.23505123](https://doi.org/10.5281/zenodo.23505123); [original manuscript](https://github.com/ipitchford/compartment-fragmentation-phase-classification/blob/main/paper.tex).

## Source discussion and boundaries of attribution

The continuum result [BS2016, Theorem 2.1] is a direct methodological antecedent for cumulants, branching selection, and a decreasing physical-time scale. Its finite-cumulant setup also includes a condition on the derivative at zero, so it is not invoked as a theorem covering all of our integer-model parameter regimes. Specializing a deterministic exponential-growth, fair-splitting, killed continuum system leads to the same scalar cumulant; this parameter correspondence is an interpretation, not a chemical theorem stated in that paper. Parts II–IV provide the integer-count transfer and the finite-feedback critical conclusion directly.

The distinction between a prescribed path and a selected explosive tree is already present in [DPTW2023]. The contribution of Theorem M3 is its realization inside this common-allocation chemical model and its connection to an exact feedback-stabilizability classification. [BCK2018] provides a substantial comparison for passing from discrete cell systems to whole branching structures: its main theorem concerns a functional scaling limit for planar-map cycle lengths, a different conclusion from the lifetime classification here. [Dadoun2020, Theorems 1–2] also treats discrete branching limits; its assumption H3 imposes a negative-cumulant region or specified zero-crossing behavior. We do not use that result to infer explosion in the complementary region. [DSP2024, Sections 3.2–3.3 and Theorem 4.3] develops multitype cumulants and a spine decomposition under stated spectral assumptions. Neither type-switching notation nor exponential tilting is claimed as a new general method here.

For the chemical setting, [AHLL2026] supplies the compartment framework and distinct explosion questions; [Anonymous2026] already gives the related selective-retention chemistry and clock. Our common molecular allocation does not retain all substrate by design. The account in [Yoo2026] describes an inflow-and-fusion construction; because its full manuscript was unavailable, no technical conclusion here relies on its uninspected proof. [DZ2020] supplies a general counting-process and moment framework, not a nonexplosion theorem contradicted by this work.

A close population-level antecedent is [FiniteCatalyst2026], which gives critical phase classification for a different compartment model. It has positive constant substrate immigration per compartment and a finite conserved catalyst population, with no inhibitor creation or feedback substrate death. Its catalyst-bearing compartments are bounded in number by the initial catalyst count, enabling a reduction through single-catalyst lines, passive-population control, and finite-catalyst induction. The present inhibitor count can keep increasing, and multiple substrate-bearing daughters remain active. Thus that classification is not a finite-feedback stabilizability theorem for the model here; no claim is made that population-level critical classification in compartment systems is itself unprecedented.

For allocation, the order-one bound in Part I is the \(k=1\) specialization of [HT2001, Theorem 2.6]. An author-uploaded complete text was available for this comparison, although the direct publisher page required a browser challenge. Theorems 1–3 and the higher-order discussion in [Harremoes2009] describe joint Rényi-entropy ranges, and [BerrySanders2003, Theorem 1] supplies general entropy-extremum forms under its derivative conditions. The particular collision-product inequalities, their random-allocation equality cases, and the first loss of fairness at order seven are proved in Part V. Entropy chain rules, arithmetic–geometric mean, strict convexity, and Carathéodory's theorem are established tools.

The inspected materials did not provide the same finite-feedback classification or the same order-six/order-seven product conclusion. This is a source-bounded comparison, not a certification of global priority. All new population claims refer to the specified model and finite initial states. In particular, “stabilizing” means nonexplosion; it does not assert positive recurrence, bounded moments, existence of an invariant population law, or convergence as feedback tends to infinity.

## Exact arithmetic and reproducibility

The finite quantitative bounds use rational arithmetic with rigorous logarithm and exponential intervals. The seven-generation explosion certificate verifies a lower bound above \(7/2\) for the ideal offspring mean and a uniform finite-count success factor of \(3/5\). The allocation certificate verifies the supporting-coefficient signs, the explicit seventh-order biased example, and its strict positive score. A separate exact generator calculation checks the joint substrate–inhibitor allocation and both weighted-power state classes in finite rational examples, including a negative control that changes inhibitor allocation.

These finite calculations support arithmetic constants and implementation fidelity. The statements over all population sizes, all finite feedbacks, infinite genealogies, and all allocation laws follow from the proofs in the text. Numerical experiments or a finite sample of generator states are not being substituted for those arguments.
