# Sharp Autonomous-Memory Resource Laws for Quantum-Repeater Waiting

# Abstract

We quantify the benefit of retaining two ready inputs before swapping in a two-link quantum repeater with one storage position per link. Each memory undergoes autonomous dephasing through a fixed finite-dimensional local environment; generation is independent Bernoulli, swapping is instantaneous and consumes both inputs. The competing immediate controller has the same selective-generation, rejection, replacement and idling actions, so only simultaneous storage of two ready inputs differs. We first solve the rare-generation limit over all causal policies for every continuous memory profile on a compact recurrent phase group. The optimal delayed and immediate reward fluxes are specified by separate scalar positive-part roots involving, respectively, an exact common-time phase envelope and the fresh-partner reward. Bounded potentials give finite-loss, finite-horizon converse certificates, and threshold acceptance followed by a uniformly bounded phase-search wait matches them. For a local environment of dimension $D$, the largest high-loss waiting advantage is $\Theta(D)$ when the two conditional bath evolutions commute and $\Theta(D^2)$ when they need not commute. The converse permits arbitrary bath states, spectral degeneracies and resonances. A maximally mixed bath with mutually unbiased conditional eigenbases attains the square exponent using fixed Hamiltonians of uniformly bounded spectral bandwidth. We also obtain an exact large-dimension coefficient relative to the original mandatory-immediate baseline and explicit finite-loss certificate conditions. The limits fix each environment before loss increases; recurrence time, frequency resolution, initialization cost and additional irreversible noise are not suppressed or treated as dimension-uniform guarantees. Complete earlier cutoff, monotone-control and scheduled-revival results are included to state the precise scope of the extension.

# 1. Introduction

The quality of a stored elementary entangled pair can depend strongly on when it is consumed. Existing work formulates repeater scheduling as a Markov decision process, optimizes holding times and cutoffs, calculates distributions of decoherence, and distinguishes output processing with and without age or quality labels [K22, S22, KSS23, GCT25]. More recent work includes heterogeneous holding-time optimization with communication delays [M26H], renewal and continuous-time models of swapping throughput [M26C], and comparisons of distillation and swapping schedules under noisy memories [C26D]. These contributions already establish that timing and control choices matter. Finite-environment dephasing and entanglement revival are also established physical mechanisms [GPS04, DLH09, YGN23, B07, B14].

The question here is quantitative and constrained: with the same two central storage positions, generation process, bath preparation and autonomous Hamiltonian, how much can a controller gain solely by keeping both ready inputs instead of immediately swapping or discarding one? A prescribed age-dependent recovery schedule can make the loss of immediate swapping arbitrarily large. Such a construction does not quantify the autonomous environmental resources needed for the advantage. Conversely, the existence of finite-dimensional recurrences does not show that two randomly generated inputs can be made useful together: their age difference is fixed under a common wait.

We give a sharp-order answer in the dimension of each local bath. For every fixed bath of dimension $D$, the high-loss advantage is at most $2\ln2\,D^2$. Commuting conditional bath evolutions improve this bound to $2\ln2\,D$. Both powers are attained up to absolute constants, even against an immediate controller that already permits every other action in the full model. In the noncommuting construction, two mutually unbiased conditional eigenbases produce a coherence with $D^2$ effective frequencies from a $D$-level bath. A common-time phase compromise, rather than independently chosen revivals of the two inputs, supplies a uniform positive delayed reward.

The supporting control theorem is exact in the high-loss limit. If $f$ is the reward when one partner is fresh and $Q$ is the best reward reachable by a common phase translation at a fixed age difference, then the delayed and enlarged-immediate coefficients solve


$$
c_F=\int(sQ-c_F/2)_+,\qquad c_I=\int(sf-c_I/2)_+.
$$


The proof covers arbitrary causal histories. A finite Cesàro correction of a one-input potential bounds every full policy; a threshold acceptance rule and a counted finite wait attain the same coefficient. The result therefore supplies an optimal-control comparison, rather than only exhibiting an improved waiting policy.

## 1.1. Contribution relative to established tools and models

| Established result or method | Scope used here | Additional statement proved here |
|---|---|---|
| Swapping-policy Markov decision models [K22, S22] | Several actions, finite-state or raw-rate optimization | Exact rare-generation constants for continuous recurrent age profiles and all causal continuing-throughput policies |
| Cutoff and holding-time analysis [KSS23, G26, M26H, M26C] | Fixed or optimized holding times, noise distributions, heterogeneous links and specified delays | A comparison in which both controllers already have the same rejection, replacement, generation and idling actions, with only two-input holding changed |
| Noise-resolved processing [GCT25] | Phase-noise and age-labelled output rewards | The optimal timing and environmental-dimension cost of making such labelled rewards available |
| Finite-bath dephasing and environment echo [GPS04, DLH09, YGN23] | Coherence dynamics and swapped entanglement | Matching $D$ and $D^2$ laws for optimal stochastic synchronization under commuting and noncommuting conditional bath dynamics |
| Quantum recurrence and finite-time spectral bounds [BL57, SF12] | Recurrence, spectral averaging and gap sensitivity | Uniform finite common-time searches and all-policy reward-rate certificates that retain recurrence and near-resonance costs |
| Autonomous-clock resource accounting [E17] | Dimension and thermodynamic costs of timekeeping | A different resource question: optimal entanglement-reward throughput gained by waiting, without claiming clock accuracy or thermodynamic optimality |

The spectral expansion, Haar averaging, renewal-reward law, threshold optimization and entropy series are established tools. The contribution is their complete connection to the specified all-causal resource comparison, including matching autonomous constructions and the fixed-age-difference constraint. The distinction between commuting and noncommuting $D$-level baths is not a claim of superiority over every classical hidden process: the square-exponent construction has a classical positive-frequency representation with $D^2$ terms.

## 1.2. Scope and reading route

The exact assumptions and policy classes are stated first. The recurrent-control theorem then supplies both limiting roots and finite-loss certificates. A geometric lemma evaluates the common-time phase envelope. The dimension converse and the mutually unbiased construction prove the resource exponents and their finite-loss versions. A complete appendix gives the earlier nonautonomous recovery constructions, the monotone action-elimination theorem, and all cutoff results used as the original comparison class.

Throughout, the high-loss limit fixes the bath and its Hamiltonians before sending the generation probability to zero. Dimension limits are subsequent limits across a family of fixed baths. The results neither optimize bath initialization energy nor assert a polynomial recurrence-time bound. Additional irreversible dissipation, extra central memories, nonzero swapping or communication latency, and general coherent control require different models.

# 2. Autonomous dephasing model and policy classes

Each elementary pair has a fresh environment of Hilbert-space dimension
$D\geq1$, initialized in a fixed density matrix $\rho$. The two links use
identical parameters and independent copies of this state. During each unit
storage interval their central qubit and its own environment evolve by the
same controlled unitary

$$
{\cal U}=|0\rangle\langle0|\otimes U_0+
          |1\rangle\langle1|\otimes U_1.                 \tag{D0}
$$

Equivalently, choose Hermitian logarithms $H_0,H_1$ and the time-independent
controlled Hamiltonian with these two blocks. The interaction is autonomous
after initialization: it is not changed according to a prescribed age schedule.
The two conditional bath unitaries need not commute.

With a harmless convention for conjugation, the coherence is

$$
\kappa(k)=\operatorname{Tr}(\rho U_0^{-k}U_1^k),\qquad k\in\mathbb Z.
                                                               \tag{D2}
$$

Only its modulus matters below. We have $\kappa(0)=1$ and $|\kappa(k)|\leq1$.
An age-aware local phase correction at an output is allowed in every compared
policy class. The phase-Bell reward of a successful swap of ages $a,b$ is

$$
q(a,b)=h(|\kappa(a)\kappa(b)|),\quad
 h(x)=1-h_2((1+x)/2),\quad 0\leq x\leq1.               \tag{D3}
$$

Here $h_2$ is binary entropy in bits. Each fresh environment is discarded when
its pair is discarded or swapped; it cannot later restore an already delivered
pair. The generation and swap random variables are independent of the baths.

The full class $\mathcal F$ has the complete classical causal controls in the
baseline: selective generation, idling, discarding, post-arrival rejection or
replacement, and retaining both inputs before swapping. The larger immediate
class $\mathcal I_+$ has all the same controls, except that at a boundary with
both inputs present it must swap or discard at least one before time advances.
Thus its only missing action is simultaneous storage of both inputs. The
historical baseline $\mathcal B$ attempts both empty links, allows its original
keep/discard decisions, and swaps immediately on a double arrival. We have
$\mathcal B\subseteq\mathcal I_+\subseteq\mathcal F$.

Let $C_{\mathcal A}(p,s)$ denote optimal asymptotic expected reward per slot in
class $\mathcal A$, from the empty state, for identical Bernoulli generation
probability $0< p<1$ and independent swap success $0< s\leq1$. The results compare these
exact classes with the same bath, memory count, generation process and reward.
In particular, the fair comparison $\mathcal F/\mathcal I_+$ attributes its
gain solely to retaining both inputs.

For phase-Bell outputs the functional in (D3) is operationally justified by
the maximally correlated state hashing lower bound and relative-entropy
upper bound [R01, DW05, C11]. For a fixed finite list of age labels, the exact distillable
entanglement of the corresponding product output is the sum of these rewards.
The process produces conditionally independent fresh-environment outputs.
The controller has no bath access. Each Bell outcome has probability
$1/4$; after its known Pauli correction the reduced output coherence is
either $\kappa(a)\kappa(b)$ or $\kappa(a)\overline{\kappa(b)}$, up to
a known phase, and therefore has the modulus in (D3). This statement
does not assert that a Bell measurement leaves the joint bath state
unconditioned. For continuing streams
one may bin the observed coherence labels and use ordinary block distillation.
The control theorems concern this explicit age-labelled reward flux. They do
not replace it by a general unassisted channel capacity or a claim about
arbitrary nonstationary quantum encodings.


At an integer boundary, each link is empty or holds one pair of integer age. A newly generated pair has age zero. The controller may discard stored inputs or perform an allowed instantaneous swap, then choose which empty links to attempt during the next unit interval. Attempts succeed independently with probability $p$, conditional on the complete preceding history. Retained pairs increase their ages by one; new successes have age zero. Decisions at the next boundary occur before another interval advances. There is at most one attempt per link per interval. Swapping consumes both inputs even on failure and has success probability $s$ independent of generation and the baths. The controller has no advance access to outcomes. An initial supplied pair is not a free continuing source; finite-horizon bounds retain its potential term. The complete mathematical timing convention and the original mandatory class are restated in Appendix R.


# 3. Recurrent-control theorem

We use the model and policy classes of Section 2. The following compact-group formulation includes every finite spectral coherence in that model, using the closure of its discrete frequency orbit.

Let $G$ be a compact metrizable abelian group with normalized Haar measure $m$. Let $\omega$ generate a dense cyclic subgroup, and write $T\theta=\theta+\omega$. Let $\kappa:G\to\mathbb C$ be continuous, with $|\kappa|\le1$ and $\kappa(0)=1$. The age-$n$ coherence is $\kappa(n\omega)$. Set


$$
h(x)=1-h_2((1+x)/2),\quad 0\le x\le1,
 \qquad q(a,b)=h(|\kappa(a\omega)\kappa(b\omega)|).
$$


The reward is the age-labelled phase-Bell functional justified in Section 2; it is not an unrestricted quantum-channel capacity.

Define


$$
f(\theta)=h(|\kappa(\theta)|),\qquad
 Q(g)=\max_{x\in G}h(|\kappa(x)\kappa(x+g)|).                 \tag{H1}
$$


The maximum exists, $Q$ is continuous, $0\le f\le Q\le1$, and $Q(g)=Q(-g)$. To verify continuity, use uniform continuity of the two-variable maximand; its uniform change bounds the change of its maximum.

Thus $\mathcal F$ and $\mathcal I_+$ differ only by two-input holding. All three allow arbitrary causal histories and private randomization within their respective actions. Let $C_{\mathcal J}(p)$ be the supremum of asymptotic expected reward flux in class $\mathcal J$; one may use $\sup_\pi\limsup_{T\to\infty}\mathbb E[B_T]/T$. The upper bounds below hold for every finite horizon from empty, so they also control this convention and every policy without a rate limit.

## 3.1. Main exact limit

For any continuous $g:G\to[0,1]$ not identically zero, define $c(g)$ as the unique solution


$$
c=\int_G [s g(\theta)-c/2]_+\,dm(\theta).                    \tag{H2}
$$


The right side minus $c$ is continuous and decreases by at least the increase in $c$. Its value at zero is positive, and its value at $2s/3$ is nonpositive, since $[sg-s/3]_+\le2s/3$. Consequently


$$
0< c(g)\le 2s/3.
$$


**Theorem H (full causal rare-generation limits).** For the model above,


$$
\boxed{\lim_{p\downarrow0}\frac{C_F(p)}p=c(Q),\qquad
 \lim_{p\downarrow0}\frac{C_I(p)}p=c(f),\qquad
 \lim_{p\downarrow0}\frac{C_B(p)}p=\frac{2s}{3}\int_G f\,dm.} \tag{H3}
$$


The group, memory, Hamiltonian frequencies, and bath dimension remain fixed in the limit $p\downarrow0$. No uniformity over frequencies, dimension, or a closing spectral resonance is asserted.

The first two constants admit the exact equivalent optimization


$$
c(g)=\sup_{0\le a\le1}\frac{2s\int a g\,dm}{2+\int a\,dm},   \tag{H4}
$$


where measurable $a$ are allowed. The supremum is attained by the threshold
$a=\mathbf1_{\{sg>c(g)/2\}}$; it is also the supremum over continuous $a$.

### Proof of (H4), including continuous approximation

Put $c=c(g)$ and $v=c/2$. For every admissible $a$,


$$
\int a(sg-v)\,dm\le\int(sg-v)_+\,dm=c.
$$


Rearranging gives the upper bound in (H4). The positive-set indicator attains equality. It has positive measure because $c>0$. The continuous functions


$$
a_\delta(\theta)=\min\{1,[s g(\theta)-v]_+/\delta\}
$$


approach the same value by dominated convergence. More quantitatively,


$$
0\le c-\frac{2s\int a_\delta g\,dm}{2+\int a_\delta\,dm}
 =\frac{2\int r(1-a_\delta)\,dm}{2+\int a_\delta\,dm}
 \le\delta/4,\qquad r=(sg-v)_+,                              \tag{H5}
$$


because $r(1-r/\delta)\le\delta/4$ when $0\le r\le\delta$ and vanishes when $r\ge\delta$.

## 3.2. The ergodic input

For each continuous $u:G\to\mathbb R$,


$$
A_Nu(\theta):=N^{-1}\sum_{j=0}^{N-1}u(\theta+j\omega)
 \longrightarrow\int u\,dm
$$


uniformly in $\theta$. For a torus this follows first for every Fourier character from the finite geometric-series formula, uniformly in its initial phase, then for trigonometric polynomials, then for continuous functions by uniform approximation. The same character/approximation argument holds on a compact monothetic abelian group. In particular there is a finite $N$ for every requested positive uniform error. This is a classical equidistribution tool, not a claimed new theorem.

An explicit finite certificate in the torus case is available when a real trigonometric polynomial $P$ uniformly approximates $u$ within $\eta$:


$$
\sup_\theta|A_Nu(\theta)-\int u\,dm|
 \le2\eta+\sum_{k\ne0}|\widehat P_k|
       \min\{1,2/[N|1-e^{i k\cdot\omega}|]\}.                \tag{H6}
$$


Only the finitely many frequencies in $P$ enter this bound. Near-resonances can make the required $N$ large; no frequency-independent bound is inferred.

## 3.3. Finite-loss, finite-horizon upper certificate for F

Take $g=Q$, $c=c(Q)$, $v=c/2$, and $r(\theta)=[sQ(\theta)-v]_+$. Fix $\epsilon>0$ and choose $N\ge1$ such that


$$
\sup_\theta A_N(r\circ T)(\theta)\le c+\epsilon.
$$


Define the nonnegative continuous function


$$
\psi(\theta)=\frac1N\sum_{j=0}^{N-1}(N-1-j)r(T^{j+1}\theta),
 \qquad M=\sup\psi\le s(N-1)/2.                              \tag{H7}
$$


An exact telescoping identity gives


$$
r(T\theta)+\psi(T\theta)-\psi(\theta)
       =A_N(r\circ T)(\theta)\le c+\epsilon.                  \tag{H8}
$$


For each fixed loss parameter $p$, put


$$
U(E)=0,\qquad U(i,a)=v+p\psi(a\omega),
$$


and for both inputs present put


$$
U(a,b)=\max\{sQ((b-a)\omega),v\}+pM.                       \tag{H9}
$$


These potentials are bounded and nonnegative. They may depend on $p$, but their deterministic bound is at most $s+pM$.

**Every zero-time action is dominated by the potential.** A successful-reward expectation at immediate swapping is $sq(a,b)\le sQ((b-a)\omega)$. Discarding one pair leaves a potential at most $v+pM$; discarding both leaves zero. Therefore expected immediate reward plus post-action potential does not exceed pre-action potential. This handles rejection/replacement and any finite zero-time action sequence. There is no zero-time generation.

**An empty-state interval.** Attempting both links gives next potential


$$
2p(1-p)(v+p\psi(0))+p^2(s+pM)
 \le pc+p^2(s+3M).                                         \tag{H10}
$$


Here $Q(0)=1$ because $\kappa(0)=1$, and $v\le s/3$. Attempting one link gives $p(v+p\psi(0))$, which is at most the same bound. Idling gives zero.

**One input, phase theta.** Attempting the missing link gives


$$
(1-p)(v+p\psi(T\theta))
 +p(\max\{sQ(T\theta),v\}+pM)-(v+p\psi(\theta))
$$


$$
=p\{r(T\theta)+\psi(T\theta)-\psi(\theta)\}
        +p^2\{M-\psi(T\theta)\}
 \le p(c+\epsilon)+p^2M.                                  \tag{H11}
$$


If it does not attempt, the increment is $p[\psi(T\theta)-\psi(\theta)]\le p(c+\epsilon)$ by (H8) and $r\ge0$.

**Both inputs, no discard.** During a wait, their phase difference is invariant, so (H9) is unchanged. If either input is discarded before the interval, combine the zero-time inequality with the applicable empty/single case.

All actions are now covered. Conditional expectations with respect to the actual complete policy history, followed by telescoping, give for every finite horizon


$$
E B_T\le h_p T+U(X_0)-EU(X_T),\qquad
 h_p=p(c+\epsilon)+p^2(s+3M).                               \tag{H12}
$$


In particular, from empty,


$$
\boxed{C_F(p)\le p(c(Q)+\epsilon)+p^2(s+3M).}               \tag{H13}
$$


This is an explicit finite-loss certificate once $N$ or a certified $M$ is supplied. It makes no stationarity, Markov-policy, regeneration, or finite-age assumption on the competing controller. Take $p\downarrow0$ at fixed $\epsilon,N,M$, then $\epsilon\downarrow0$, to obtain the upper limit in (H3).

## 3.4. Upper certificate for the enlarged immediate class

Use the same construction with $g=f$, $c=c(f)$, $v=c/2$. A double-ready state in class $\mathcal I_+$ is only an instantaneous decision state; it never survives a timed interval. If it was formed from an old input at phase $T\theta$ and a new input, its best reward-plus-continuation value is


$$
\max\{s f(T\theta),\ v+p\psi(T\theta),\ v+p\psi(0),\ 0\}
 \le\max\{s f(T\theta),v\}+pM.                             \tag{H14}
$$


The same (H10)--(H12) follows. Simultaneous fresh arrivals have reward $s$. Rejection while retaining either the old or the new pair is explicitly included in (H14). There is no assumed equality of $\mathcal I_+$ and the original baseline $\mathcal B$. Thus


$$
C_I(p)\le p(c(f)+\epsilon)+p^2(s+3M_f).                    \tag{H15}
$$


## 3.5. Uniform finite waiting to an almost optimal joint phase

Fix $\epsilon>0$. The two-variable function in (H1) is uniformly continuous. Hence there is a group-metric radius $\delta>0$ such that replacing its first argument by a point within $\delta$ changes its value by at most $\epsilon$, uniformly over the phase difference.

A finite forward orbit segment $\{0,\omega,\ldots,L\omega\}$ is a $\delta$-net of $G$: density and compactness give a finite subcover. Translates of that net remain $\delta$-nets in a translation-invariant metric. Therefore, for every pair of current ages $a,b$, some integer $0\le\ell\le L$ satisfies


$$
q(a+\ell,b+\ell)\ge Q((b-a)\omega)-\epsilon.                \tag{H16}
$$


The bound $L$ is uniform over *all* age pairs for this fixed environment and accuracy. It may depend severely on frequencies, dimension, and accuracy. Both ages advance by the same $\ell$; their difference is never changed. This is not the invalid assumption that two arbitrary input ages can each be independently reset or separately brought to a perfect revival.

The controller only uses observed ages and a predetermined search over $0,\ldots,L$. Its action is to retain both inputs; it neither measures nor changes the bath. The added wall-clock waiting time is counted and is at most $L$ per accepted swap attempt.

## 3.6. A rare-hazard lemma and the matching lower bound

Let continuous $a:G\to[0,1]$ have mean $\mu>0$. Starting with one fresh input, attempt the missing link in every slot. If it succeeds at age $n$, accept it with probability $a(n\omega)$ using an independent private coin. Otherwise discard the new input and retain the old one. Let $S_p$ be the number of intervals until acceptance. Its exact survival law is


$$
P(S_p>n)=\prod_{j=1}^n[1-p a(j\omega)].                    \tag{H17}
$$


For any continuous bounded $b:G\to\mathbb R$,


$$
p E S_p\longrightarrow1/\mu,
 \qquad E b(S_p\omega)\longrightarrow\frac{\int a b\,dm}{\mu}.
                                                                    \tag{H18}
$$


### Proof of the hazard lemma

Uniform Cesaro convergence of $a$ gives, for fixed $t>0$ and $n=\lfloor t/p\rfloor$,


$$
\log P(S_p>n)=-p\sum_{j\le n}a(j\omega)+O(p^2 n)
       \longrightarrow-\mu t.
$$


For sufficiently long fixed blocks, every block average of $a$ is at least $\mu/2$. Dividing into those blocks bounds survival by
$\exp[-p(\mu/2)(n-N_0)]$. This gives the integrable exponential tail needed for Riemann-sum convergence of $p\sum_n\Pr(S_p>n)$ and proves the first limit.

For the second limit use the exact formula


$$
E b(S_p\omega)
 =\sum_{n\ge1}p\,a(n\omega)b(n\omega)P(S_p>n-1).
$$


On every scaled compact time interval the survival factors converge uniformly to $\exp(-\mu pn)$, apart from an initial interval of vanishing scaled length. Uniform Cesaro convergence of the continuous product $ab$, followed by summation by parts, gives the limit $(\int ab\,dm)\int_0^T e^{-\mu t}\,dt$. The same exponential tail controls the remainder. Sending $T$ to infinity proves (H18). This proof also applies for a deterministic initial phase other than zero.

### Renewal strategy and exact finite-p expressions

Start empty, attempt both links until the first nonempty outcome. Its mean time is
$1/[p(2-p)]$. The probability this outcome has only one occupied link is


$$
u_p=2(1-p)/(2-p),
$$


and the simultaneous-outcome probability is $1-u_p=p/(2-p)$.

On a simultaneous outcome swap immediately. Otherwise apply the acceptance rule above. In class $\mathcal F$, after accepting, wait the $\ell\le L$ from (H16), then swap. In class $\mathcal I_+$, swap immediately after acceptance, with no such wait. Every swap consumes the inputs, so these are identically distributed independent cycles with fresh input/environment preparations and independent generation coins.

For $\mathcal F$, write $\nu=\int aQ\,dm$. The exact cycle duration obeys


$$
E D_p\le\frac1{p(2-p)}+u_p(E S_p+L),                      \tag{H19}
$$


while the cycle expected reward is at least


$$
s\{1-u_p+u_p[E Q(S_p\omega)-\epsilon]\}.                 \tag{H20}
$$


The quotient of (H20) by the right side of (H19) is therefore a certified achievable finite-$p$ flux. The expectations appearing here are the explicit geometric-hazard series in (H17)--(H18); finite truncation errors can be bounded by the same exponential survival estimate. This is an existence and computable finite-data recipe, not a polynomial-time complexity claim.

By the renewal-reward law and (H18),


$$
\liminf_{p\downarrow0}C_F(p)/p
 \ge\frac{2s(\nu-\epsilon\mu)}{2+\mu}.                    \tag{H21}
$$


Approximate the optimal threshold by the continuous $a_\delta$ of (H5), and then send $\epsilon,\delta$ to zero. This proves the lower bound $c(Q)$. The $\mathcal I_+$ proof is identical with $g=f$, no waiting, $L=0$, and $\epsilon=0$, and proves $c(f)$.

## 3.7. Mandatory-immediate baseline B

For a common cutoff $m\in\mathbb N_0\cup\{\infty\}$, the all-causal convex-hull theorem in Appendix R gives the exact scalar flux


$$
C_{B,m}(p)=
 \frac{s p^2[1+2\sum_{k=1}^{m}(1-p)^k f(k\omega)]}
      {1+2p\sum_{k=1}^{m}(1-p)^k}.                          \tag{H22}
$$


Directional cutoffs have no larger scalar optimum in the homogeneous case, as proved in Appendix R. Put $d=\int f\,dm$, $r=1-p$,
$A_m=p\sum_{k\le m}r^k$, and $B_m=p\sum_{k\le m}r^kf(k\omega)$.
The Cesaro mean of $f(k\omega)$ is $d$. Abel summation of its partial-sum discrepancies proves


$$
\sup_m|B_m-dA_m|\longrightarrow0\quad(p\downarrow0).       \tag{H23}
$$


For completeness, if $S_n=\sum_{k=1}^n(f(k\omega)-d)$, then $S_n=o(n)$. The weighted discrepancy is


$$
p r^mS_m+p^2\sum_{k=1}^{m-1}r^k S_k,
$$


For all $k\ge K$, bound $|S_k|\le\epsilon k$; the finite $k< K$ part tends to zero with $p$. The tail bounds $\sup_m pmr^m\le1$ and $p^2\sum_kk r^k\le1$ prove (H23) uniformly over every loss-dependent cutoff. This uniform step is necessary; fixed-cutoff limits alone would not control the all-policy optimum.

Now


$$
C_{B,m}(p)/p=s\frac{p+2B_m}{1+2A_m},\qquad0\le A_m\le r.
$$


The limiting function $2sdA/(1+2A)$ increases in $A$. Hence the uniform upper limit is at most $2sd/3$; cutoff infinity has $A_\infty=r\to1$ and attains that limit. This proves the last formula in (H3).

## 3.8. Quantitative universal comparisons

For every $g$,


$$
\frac{2s}{3}\int g\,dm\le c(g)\le s\int g\,dm,\qquad
 c(g)\le2s/3.                                              \tag{H24}
$$


The lower bound chooses $a=1$; the first upper bound follows directly from (H2). The upper-support root is Lipschitz in its reward function:


$$
|c(g)-c(\widetilde g)|\le s\int|g-\widetilde g|\,dm,        \tag{H25}
$$


because the defining residual changes by at most that amount and its decrease in $c$ is at least one. A uniform certified approximation of $g$ therefore gives a certified approximation of its limiting optimum. In particular,


$$
1\le\lim_{p\downarrow0}\frac{C_F(p)}{C_I(p)}
   =\frac{c(Q)}{c(f)}
   \le\frac1d,\quad
 \lim_{p\downarrow0}\frac{C_F(p)}{C_B(p)}
   =\frac{3c(Q)}{2s d}\le\frac1d.                          \tag{H26}
$$


The same bound applies to the fair comparison with only the ability to wait jointly changed. It does not imply that the two immediate policy classes have equal constants.

## 3.9. Scope boundaries

The theorem is an exact high-loss limit for one fixed almost-periodic memory law and the stated architecture. It is not uniform in bath size or frequencies. The recurrence wait and ergodic averaging constants can be very large, and their finite-loss cost is visible in (H13), (H19), and (H20). Frequency resolution, bath initialization, coherence lifetime of the full bath, classical search computation, and an independent Markovian dephasing component are separate physical resources. Their omission from the model is not a claim that they are free in a laboratory. In particular fixed additional Markovian decay destroys the exact recurrent premise and requires a different analysis.


# 4. Exact common-time phase geometry

Let $D\geq1$, let $w_1,\ldots,w_D\geq0$ satisfy $\sum_{j=1}^D w_j=1$, and let $\theta_1,\ldots,\theta_D$ be real phases. Define


$$
H_w(\theta)=\max_{|z_j|=1}
     \left|\sum_j w_j z_j\right|
     \left|\sum_j w_j z_j e^{i\theta_j}\right|.
$$


**Lemma C1 (phase compromise identity).**


$$
\boxed{H_w(\theta)=\left[\max_{\varphi\in[0,2\pi]}
       \sum_j w_j\left|\cos\frac{\theta_j+\varphi}{2}\right|
                         \right]^2.}                       \tag{C2}
$$


In particular,


$$
4/\pi^2\le H_w(\theta)\le1.                               \tag{C3}
$$


### Proof

Write $A=\sum_jw_jz_j$, $B=\sum_jw_jz_je^{i\theta_j}$. Choose $\varphi$ so $A$ and $e^{i\varphi}B$ have the same argument; the zero case is harmless. Then


$$
2\sqrt{|AB|}\le|A|+|B|
 =|A+e^{i\varphi}B|
 \le2\sum_jw_j|\cos((\theta_j+\varphi)/2)|.
$$


This proves the upper bound in (C2).

Let $C(\varphi)$ be the sum on its right and choose a maximizing $\varphi_0$. Discard zero weights. No summand with positive weight can vanish at a maximizer: at such a zero its one-sided derivative has a strictly positive jump, while the remaining terms have finite one-sided derivatives; the resulting positive derivative jump is incompatible with the left derivative being nonnegative and the right derivative being nonpositive at a local maximum. Consequently $C$ is differentiable at $\varphi_0$ and $C'(\varphi_0)=0$.

Put $\eta_j=\theta_j+\varphi_0$ and


$$
z_j=e^{-i\eta_j/2}\operatorname{sgn}(\cos(\eta_j/2)).
$$


This expression is invariant under changing an $\eta_j$ representative by $2\pi$. Set


$$
S=\sum_j w_j\operatorname{sgn}(\cos(\eta_j/2))\sin(\eta_j/2)
   =-2C'(\varphi_0)=0.
$$


Then $A=C(\varphi_0)-iS=C(\varphi_0)$ and
$e^{i\varphi_0}B=C(\varphi_0)+iS=C(\varphi_0)$. Their product of moduli is exactly $C(\varphi_0)^2$, proving equality.

Finally, the average over $\varphi$ of each absolute cosine is $2/\pi$. Hence the maximum of their weighted sum is at least $2/\pi$; squaring gives the lower bound in (C3). The upper bound follows because the weighted sum is at most one. QED.

In the incommensurate autonomous construction below, the variables $z_j$ are approximated by a **single common waiting time** along the dense torus; they are not separately adjustable physical controls. For that incommensurate spectrum the waiting orbit is dense jointly in the $z_j$, so the supremum over waiting equals (C2). A global phase can normalize $z_1=1$ without changing either modulus; the $(D-1)$-torus suffices. The uniform finite-wait approximation from Theorem H makes the associated wall-clock cost finite for every fixed error and fixed $D$.

The fixed age-difference phases $\theta_j$ are never erased or independently changed. Usually $H_w(\theta)<1$: waiting compromises between the two different input ages rather than assuming both can have perfect revival simultaneously.

Thus the full-model orbit reward is exactly


$$
Q_w(\theta)=h(H_w(\theta)),\qquad
 f_w(\theta)=h(|\sum_jw_j e^{i\theta_j}|).                  \tag{C4}
$$



# 5. Spectral support and the all-bath converse

Write the distinct eigenphases of $U_0,U_1$ as $\alpha_a,\beta_b$, with
spectral projections $P_a,Q_b$. Then

$$
\kappa(k)=\sum_{a,b}t_{ab}e^{ik(\beta_b-\alpha_a)},\qquad
 t_{ab}=\operatorname{Tr}(\rho P_aQ_b).                 \tag{D4}
$$

The coefficients need not be real or positive. Merge all equal frequencies
modulo $2\pi$, discard zero resulting coefficients, and write the result as
$\kappa(k)=\sum_{\ell=1}^{N}c_\ell e^{ik\omega_\ell}$, where the retained
$\omega_\ell$ are pairwise distinct modulo $2\pi$. There are at most $D^2$
terms and $\sum_\ell c_\ell=1$.

### Lemma D2 (spectral collision bound)

For every environment above,

$$
m_2:=\lim_{n\to\infty}\frac1n\sum_{k=1}^n|\kappa(k)|^2
      =\sum_{\ell=1}^{N}|c_\ell|^2\geq\frac1N\geq\frac1{D^2}. \tag{D5}
$$

If $U_0U_1=U_1U_0$, one can use a common orthonormal eigenbasis.
Consequently $N\leq D$, and $m_2\geq1/D$.

**Proof.** Expand the square. An off-diagonal term is the Cesaro mean of
$e^{ik(\omega_\ell-\omega_j)}$. Its geometric partial sum is bounded by
$2/|1-e^{i(\omega_\ell-\omega_j)}|$, so its mean tends to zero.
The diagonal means are one. Cauchy--Schwarz gives
$1=|\sum_\ell c_\ell|^2\leq N\sum_\ell|c_\ell|^2$.
For commuting unitaries simultaneous diagonalization gives
$\kappa(k)=\sum_{j=1}^D\rho_{jj}e^{ik(\beta_j-\alpha_j)}$,
with nonnegative weights summing to one; merging can only reduce the count.
No nonresonance, positivity of the noncommuting coefficients, or simple
spectrum is required. $\square$

### Lemma D3 (entropy comparison and the immediate limit)

Put $a_0=1/(2\ln2)$. On $[0,1]$,

$$
h(x)=\frac1{\ln2}\sum_{m=1}^{\infty}
       \frac{x^{2m}}{(2m)(2m-1)},\qquad
 a_0x^2\leq h(x)\leq x^2,
$$


$$
0\leq h(x)-a_0x^2\leq(1-a_0)x^4.                    \tag{D6}
$$

The Cesaro mean $d=\lim_n n^{-1}\sum_{k=1}^n h(|\kappa(k)|)$ exists, and

$$
d\geq a_0m_2,\qquad
 \lim_{p\downarrow0}\frac{C_{\mathcal B}(p,s)}p=\frac{2s}{3}d. \tag{D7}
$$


**Proof.** Differentiate $h$ on $(-1,1)$:
$h'(x)=\operatorname{atanh}(x)/\ln2$. Integrating its power series gives (D6)
inside the interval, and monotone convergence at $x=1$ gives the endpoint
sum one. All coefficients are positive. Bounding $x^{2m}$ by $x^2$, and
by $x^4$ for $m\geq2$, gives the inequalities.

The orbit of the finite frequency vector has a compact subgroup closure.
Translation by that vector is uniquely ergodic on its closure, with Haar
probability. This can also be proved directly: Cesaro means of nontrivial
characters vanish by the same geometric-sum argument; trigonometric
polynomials approximate continuous functions uniformly. Hence the continuous
function $h(|\sum c_\ell z_\ell|)$ has a Cesaro mean. Apply the first bound
in (D6) to get $d\geq a_0m_2$.

For completeness, the limit for the entire baseline class is uniform over
cutoffs, not just a lower bound for the keep-forever policy. Its previously
proved all-causal convex-hull theorem reduces reward optimization, for this
homogeneous model and any bounded sequence $f_k$, to

$$
C_{\mathcal B}(p,s)
 =\sup_{m\in\mathbb N_0\cup\{\infty\}}
 \frac{s p^2(1+2\sum_{k=1}^m(1-p)^k f_k)}
 {1+2p\sum_{k=1}^m(1-p)^k}.                          \tag{D8}
$$

Let $E_m=\sum_{k=1}^m(f_k-d)$. For every $\epsilon>0$ there is $K_\epsilon$
with $|E_m|\leq\epsilon m+K_\epsilon$ for all $m$. Summation by parts gives,
uniformly in $m$, with $r=1-p$,

$$
\left|p\sum_{k=1}^m r^k(f_k-d)\right|
 \leq\epsilon p\sum_{k=1}^m r^k+pK_\epsilon .
                                                               \tag{D9}
$$

The same bound holds for $m=\infty$ by limits. Write
$x_m=p\sum_{k=1}^m r^k\in[0,r]$. Formula (D8), divided by $p$, differs
uniformly by at most $s(p+2\epsilon+2pK_\epsilon)$ from
$2sdx_m/(1+2x_m)$. The latter increases with $x_m$, and its infinite-cutoff
value tends to $2sd/3$. Let $p$ tend to zero and then $\epsilon$ to zero.
This proves (D7) without assuming that an optimal cutoff is fixed in $p$.
$\square$

### Theorem D4 (all-bath resource converse)

For every fixed $D$-dimensional autonomous bath and each $s\in(0,1]$,

$$
\limsup_{p\downarrow0}
 \frac{C_{\mathcal F}(p,s)}{C_{\mathcal I_+}(p,s)}
 \leq\frac1d\leq2\ln2\,N\leq2\ln2\,D^2.              \tag{D10}
$$

For commuting conditional unitaries, the last bound improves to
$2\ln2\,D$. The same upper bounds hold if the denominator is the smaller
baseline class $\mathcal B$.

**Proof.** An output reward is at most one. The monotone-memory
action-completeness theorem in Appendix R applied to the constant reward $q=1$ gives the
raw-rate bound for every full causal policy,

$$
C_{\mathcal F}(p,s)\leq \frac{s p(2-p)}{3-2p}.        \tag{D11}
$$

Equivalently, its bounded raw-count potential supplies the same all-history
upper bound; discarding or selectively attempting cannot increase it.
Since $\mathcal B\subseteq\mathcal I_+$, divide (D11) by the denominator
in (D7). Its positive limiting coefficient proves (D10).
The argument has no finite-age truncation and no stationarity assumption on
the competing policy. $\square$

There is also a directly computable bound at each finite $p$:

$$
\frac{C_{\mathcal F}(p,s)}{C_{\mathcal I_+}(p,s)}
 \leq
 \frac{2-p}{p+2p\sum_{k=1}^{\infty}(1-p)^k h(|\kappa(k)|)}. \tag{D12}
$$

Indeed the denominator uses the keep-forever baseline rate before taking
any limit. In a truncation at $K$, the omitted quantity
$2p\sum_{k>K}(1-p)^kf_k$ is between zero and $2(1-p)^{K+1}$.
Thus (D12) is certifiable without an unquantified claim that a given
experimental loss is already asymptotic.

### Corollary D4a (explicit finite-loss dimension converse)

For the merged spectral representation in (D5), define the finite
nonresonance sum

$$
A_\omega=\sum_{\ell\ne j}
 \frac{|c_\ell|\,|c_j|}{|1-e^{i(\omega_\ell-\omega_j)}|}.
$$

Empty sums are zero. For

$$
0< p\leq\frac{m_2}{2(m_2+A_\omega)}
$$

one has the nonasymptotic guarantee

$$
\frac{C_{\mathcal F}(p,s)}{C_{\mathcal I_+}(p,s)}
 \leq \frac{4\ln2}{m_2}
 \leq4\ln2\,D^2,                                    \tag{D12a}
$$

or $4\ln2\,D$ in the commuting case.

To prove it, expand the absolutely convergent geometric Abel sum. With
$r=1-p$,

$$
p\sum_{k\geq1}r^k|\kappa(k)|^2
 =\sum_{\ell,j}c_\ell\overline{c_j}
       \frac{pr e^{i(\omega_\ell-\omega_j)}}
            {1-r e^{i(\omega_\ell-\omega_j)}}.
$$

Its diagonal part is $rm_2$. Since
$|1-r e^{it}|^2=p^2+r|1-e^{it}|^2$, the absolute off-diagonal
contribution is at most $pA_\omega$. Hence the Abel moment is at least
$m_2-p(m_2+A_\omega)\geq m_2/2$. Apply $h(x)\geq a_0x^2$
in (D12), bound its numerator by two, and obtain (D12a).
The threshold is expressed entirely in the fixed bath's finite spectral
data. It displays rather than suppresses the cost of near-resonances.

# 6. A noncommuting family attaining the square exponent

Take $\rho=I_D/D$. In one basis let
$U_0=\operatorname{diag}(e^{i\alpha_0},\ldots,e^{i\alpha_{D-1}})$.
Let $F_D$ be the discrete Fourier unitary, and set
$U_1=F_D\operatorname{diag}(e^{i\beta_0},\ldots,e^{i\beta_{D-1}})F_D^\ast$.
The two eigenbases have squared overlap $1/D$. Choose
$\alpha_0=\beta_0=0$, and choose the remaining $2D-2$ phases such that
$1,\alpha_1/(2\pi),\ldots,\alpha_{D-1}/(2\pi),
\beta_1/(2\pi),\ldots,\beta_{D-1}/(2\pi)$ are rationally independent.
For example, take $2\pi$ times the fractional parts of distinct square
roots of primes. Rational independence is unchanged by subtracting these
integers. Both conditional Hamiltonians then have spectra in $[0,2\pi)$:
their operator norms are bounded independently of $D$. This specifies
one fixed pair of Hamiltonians for each $D$;
no parameter is retuned as $p$ tends to zero.

Writing
$A_D(x)=D^{-1}\sum_{j=0}^{D-1}e^{ix_j}$ with $x_0=0$,
directly expanding the trace gives

$$
\kappa(k)=
 \left(\frac1D\sum_{a=0}^{D-1}e^{-ik\alpha_a}\right)
 \left(\frac1D\sum_{b=0}^{D-1}e^{ik\beta_b}\right).      \tag{D13}
$$

The integer-time orbit is dense and uniquely ergodic on
$\mathbb T^{D-1}\times\mathbb T^{D-1}$. This is simultaneous density of the
joint phase vector, not independence of the two physical ages.

For a relative phase vector $\theta$ define

$$
H_D(\theta)=
 \max_x |A_D(x)A_D(x+\theta)|
 =
 \left[
 \max_{\phi\in[0,2\pi]}
 \frac1D\sum_{j=0}^{D-1}\left|\cos\frac{\theta_j+\phi}{2}\right|
 \right]^2.                                         \tag{D14}
$$

The geometric identity is Lemma C1 in Section 4.
In particular $4/\pi^2\leq H_D(\theta)\leq1$ for every $\theta$.
The two appearances of $x$ in (D14) are tied: the age difference is fixed.
One is not allowed to select the two memory phases independently.

For (D13), the independent phase coordinates of the two spectral factors
give the exact best delayed reward at relative phase $(\theta,\eta)$:

$$
Q_D(\theta,\eta)=h(H_D(\theta)H_D(\eta)),\qquad
 Q_D\geq q_\square:=h(16/\pi^4)>0.                   \tag{D15}
$$

The phase corrections and the common waiting time achieve (D15) arbitrarily
closely. More precisely, for every $\epsilon>0$ there is a finite
$L(D,\epsilon,U_0,U_1)$ such that from every current joint phase and for
every relative phase, at least one integer waiting time $0\leq\ell\leq L$
has reward at least $Q_D-\epsilon$. Density, compactness and uniform
continuity prove this uniform statement. The same common time is used for
both memories; the fixed relative phase is never changed.

### Lemma D5 (exact immediate moments of the family)

Let Haar integrals be normalized, and write

$$
d_D=\int h(|A_D(x)A_D(y)|)\,dx\,dy.
                                                               \tag{D16}
$$

Then

$$
\frac{a_0}{D^2}\leq d_D\leq\frac1{D^2},\qquad
 0\leq d_D-\frac{a_0}{D^2}
 \leq (1-a_0)\frac{(2D^2-D)^2}{D^8}.                 \tag{D17}
$$

In particular $D^2d_D\longrightarrow a_0$.

**Proof.** Multiplying all $D$ phases by an independent common uniform
phase does not change $|A_D|$. Thus its magnitude has the same distribution
whether $x_0=0$ and the other phases are independent uniform, or all $D$
phases are independent uniform. Character orthogonality gives
$\int|A_D|^2=1/D$. In the fourth moment only the index matchings
$(i=j,k=l)$ or $(i=l,j=k)$ survive, with the all-equal overlap subtracted:
$\int|A_D|^4=(2D^2-D)/D^4$. The two torus factors are independent under
Haar measure. Apply (D6) and multiply their second or fourth moments.
$\square$

### Theorem D6 (sharp dimension order, fair action comparison)

For the fixed family (D13), the high-loss limits in the homogenization
theorem exist, and

$$
\lim_{p\downarrow0}
 \frac{C_{\mathcal F}(p,s)}{C_{\mathcal I_+}(p,s)}
 \ \geq\ \frac{2q_\square}{3d_D}
 \ \geq\ \frac{2q_\square}{3}D^2.                    \tag{D18}
$$

Together with (D10), this proves that the largest high-loss gain over
fixed $D$-dimensional autonomous baths is $\Theta(D^2)$, with absolute
constants independent of $D$ and $s$.

**Proof.** The full-model coefficient $c_F$ and immediate-model coefficient
$c_I$ are respectively the unique roots

$$
c_F=\int(sQ_D-c_F/2)_+,\qquad
 c_I=\int(sf_D-c_I/2)_+,\quad f_D=h(|A_D(x)A_D(y)|).
                                                               \tag{D19}
$$

The first is at least $2s q_\square/3$: substitute this number in its
strictly decreasing root residual, using $Q_D\geq q_\square$.
The second is at most $s\int f_D=s d_D$, by dropping the subtractive term.
Both are positive, so their ratio gives (D18). In particular this lower
bound competes with the enlarged immediate class, not merely a fixed
cutoff, and the upper bound covers all full causal policies.
Every individual environment, and its recurrence bound for any chosen
accuracy, is held fixed before taking $p\downarrow0$. $\square$

An even simpler delayed policy already proves an order-$D^2$ lower bound
against the original baseline: generate until two inputs are present,
retain them for at most $L$ extra slots to reach a reward at least
$q_\square-\epsilon$, and swap. Its rate is at least

$$
\frac{s(q_\square-\epsilon)}
 {(3-2p)/(p(2-p))+L}.                                \tag{D20}
$$

This formula is finite-$p$ and explicitly charges the waiting time. It
does not require solving the full optimal policy.

### Corollary D6a (a finite-loss interval attaining the square order)

The construction has a certifiable positive loss interval on which its
fair gain is already at least a constant times $D^2$. Choose a finite
waiting cover $L$ that guarantees reward at least $q_\square/2$ in
(D15). Choose $N\geq1$ such that, for every initial joint spectral phase,
the $N$-step average of $f_D$ is at most $3/(2D^2)$; such an $N$ exists
because its Haar mean is at most $1/D^2$. It can be verified with the
finite Fourier discrepancy bound in Theorem H.
For every

$$
0< p\leq p_D^\ast:=
 \min\left\{\frac12,\frac1{2\max(1,L)},
                    \frac1{D^2(3N-1)}\right\},
$$

the same fixed bath obeys

$$
\frac{C_{\mathcal F}(p,s)}{C_{\mathcal I_+}(p,s)}
 \geq \frac{q_\square}{8}D^2.                         \tag{D20a}
$$


Here is a direct proof, avoiding an unknown optimal root in the
certificate. In the immediate-class upper-potential proof take the trial
$c_0=s/D^2$, $v=c_0/2$, and $r=(sf_D-v)_+$. Its $N$-step averages are at
most $3s/(2D^2)=c_0+s/(2D^2)$. The proof of that upper bound uses only
this inequality, not equality of the trial residual's mean with $c_0$.
Its nonnegative correction has $M\leq s(N-1)/2$. Therefore

$$
C_{\mathcal I_+}(p,s)
 \leq p\,\frac{3s}{2D^2}+p^2\,\frac{s(3N-1)}2
 \leq \frac{2sp}{D^2}.
$$

For the simple delayed policy, the empty-to-both mean generation time
is $(3-2p)/(p(2-p))\leq3/(2p)$. The assumption $pL\leq1/2$
makes the total mean cycle time at most $2/p$. Its expected reward is
at least $s q_\square/2$, hence its flux is at least $s q_\square p/4$.
Dividing proves (D20a).

The construction of $N$ and $L$ terminates for the specified fixed
nonresonant bath. Their values can be very large; (D20a) supplies an
explicit certificate format, not a polynomial bound in dimension or a
claim about an unspecified laboratory loss.

# 7. Commuting baths and the sharp linear order

Set $U_0=I_D$, $\rho=I_D/D$, and let $U_1$ have $D-1$ relative eigenphases which, after division by $2\pi$, are rationally independent together with $1$, as above. For $D=1$ this relative phase list is empty. Then $\kappa(k)=A_D(k\theta)$,
$f_D^{\rm com}=h(|A_D|)$ and
$Q_D^{\rm com}=h(H_D)$. Consequently

$$
\frac{a_0}{D}\leq d_D^{\rm com}:=\int h(|A_D|)\leq\frac1D,
\quad Q_D^{\rm com}\geq q_{\rm com}:=h(4/\pi^2)>0.
                                                               \tag{D21}
$$

The root comparison in Theorem H gives

$$
\frac{2q_{\rm com}}3D
 \leq
 \lim_{p\downarrow0}
 \frac{C_{\mathcal F}^{\rm com}(p,s)}
 {C_{\mathcal I_+}^{\rm com}(p,s)}
 \leq2\ln2\,D.                                      \tag{D22}
$$

The maximum high-loss gain among commuting conditional bath unitaries is
therefore $\Theta(D)$. The dimension-square family, with noncommuting
conditional evolution, exceeds this entire commuting class by an
unbounded factor in this specified resource accounting.

The comparison is **not** a dimension-independent superiority over all
classical hidden environments. Indeed, the coherence (D13) itself has a
classical positive-frequency representation with $D^2$ terms. The resource
being compared is $D$ bath levels under commuting versus noncommuting
conditional dynamics. A classical simulator with a different number of
hidden states or different operational controls is a different comparison.

# 8. Large-dimension coefficients of the constructed family

The following sharpening requires no central limit theorem.
Let $\Theta_j$ be independent uniform phases. The empirical functions

$$
F_D(\phi)=D^{-1}\sum_{j=0}^{D-1}
 |\cos((\Theta_j+\phi)/2)|
$$

are uniformly $1/2$-Lipschitz in $\phi$. At each fixed $\phi$, their
variance is at most $1/D$ and their mean is $2/\pi$; one fixed phase
instead of one random phase changes their supremum by at most $1/D$.
For a fixed finite mesh, the sum of the pointwise mean-square errors tends
to zero. The Lipschitz bound then extends convergence to the entire
circle, after the mesh spacing is made small. Thus

$$
H_D(\Theta)\longrightarrow 4/\pi^2
 \quad\hbox{in }L^1,
 \qquad
 Q_D\longrightarrow q_\square
 \quad\hbox{in }L^1.                                 \tag{D23}
$$

Uniform continuity of $h$ on $[0,1]$ justifies the second convergence,
also when its derivative is unbounded at one.

For bounded nonnegative $u,v$ on the same probability space, the
root-continuity estimate (H25), already proved above, is

$$
|c_u-c_v|\leq s\int|u-v|.                            \tag{D24}
$$

Applying this to (D23) gives

$$
c_{F,D}\longrightarrow 2s q_\square/3,\qquad
 \lim_{D\to\infty}\frac1{D^2}
 \left[\lim_{p\downarrow0}
 \frac{C_{\mathcal F}(p,s)}{C_{\mathcal B}(p,s)}\right]
 =2\ln2\,q_\square.                                  \tag{D25}
$$

For the fair immediate class, the same exact finite-$D$ root (D19)
continues to specify its coefficient. Without invoking a distributional
limit for the small coherence fluctuations, the already proved bounds give

$$
\frac{4\ln2}{3}q_\square
 \leq \liminf_{D\to\infty}\frac{c_{F,D}}{D^2c_{I,D}}
 \leq \limsup_{D\to\infty}\frac{c_{F,D}}{D^2c_{I,D}}
 \leq 2\ln2\,q_\square.                              \tag{D26}
$$

Here $c_{I,D}\geq2sd_D/3$ follows from inclusion of the baseline.
The commuting analogue of (D25) has $D$ in place of $D^2$ and
$q_{\rm com}$ in place of $q_\square$. These are nested limits.

# 9. Resource accounting and limitations

The dimension $D$ is the dimension of each local bath, not the product of
the two independent baths, whose joint dimension is $D^2$. The lower
construction uses a maximally mixed bath. If its purification is required
as an explicit additional accessible resource, the enlarged resource
dimension must be recounted; the theorem does not silently identify these
two conventions. Fresh initialization is required per generated elementary
pair, and its energetic or thermodynamic cost is not optimized.

The Hamiltonian is fixed and autonomous, but the controller may still use
the ages already available in the baseline. A near-optimal waiting rule
uses phase knowledge and, for a prescribed accuracy, a finite uniformly
bounded search. It may require very long waiting times or very precise
frequencies. The exact finite-$p$ certificate, the discrepancy constants,
and $L$ expose this cost rather than declaring it negligible at a specified
laboratory loss. No upper bound on $L$ polynomial in $D$, inverse accuracy,
or frequency precision is asserted.

The main robustness is structural in a stated order of limits, not a
dimension-uniform fixed-noise theorem: for each fixed bath, approximation
errors can be controlled and then $p$ made sufficiently small. Adding
irreversible dissipation at a fixed nonzero rate can destroy recurrence
and change the result. General noisy gates, loss during the waiting
interval, coherent controllers, extra central memories and nonzero
communication/swap latency require different models.

The square exponent answers a resource question absent from the previous
unbounded-schedule construction. No fixed finite bath has an unbounded
$p\downarrow0$ gain by (D10), but increasing a counted autonomous resource
does produce an unbounded optimal gain, and the dimension dependence is
matched from both sides. This does not claim the exact best constant over
all $D$-dimensional baths or a complete classification of every memory.


# 10. Spectral participation and an exact periodic boundary case

## 10.1. Positive spectral weights

For a commuting bath, combine identical sampled frequencies and write its coherence as $\kappa(k)=\sum_jw_je^{ik\omega_j}$, where $w_j\ge0$ and $\sum_jw_j=1$. Character orthogonality and (D6) give


$$
m_2=\sum_jw_j^2,\qquad d\ge\frac{\sum_jw_j^2}{2\ln2}.
$$


The all-policy comparison (H26) therefore yields the refined bound


$$
\lim_{p\downarrow0}\frac{C_{\mathcal F}(p)}{C_{\mathcal I_+}(p)}
\le\frac{2\ln2}{\sum_jw_j^2}.
$$


The inverse spectral participation can be smaller than the ambient bath dimension. This refinement uses the actual effective spectral weights, not an assertion that every $D$-level bath has the uniform-bath advantage.

## 10.2. A finite periodic bath with no leading waiting advantage

Take the uniform $L$-frequency clock spectrum $\omega_j=2\pi j/L$, $j=0,\ldots,L-1$. Then $\kappa(n)=1$ when $L$ divides $n$ and is zero otherwise. On the finite phase group $\mathbb Z/L\mathbb Z$,


$$
f(g)=Q(g)=\mathbf1_{\{g=0\}}.
$$


Indeed, a nonzero age difference modulo $L$ can never be converted by a common wait into two ages both divisible by $L$. Solving (H2) gives


$$
c(Q)=c(f)=\frac{2s}{2L+1},\qquad
\lim_{p\downarrow0}\frac{C_{\mathcal F}(p)}{C_{\mathcal I_+}(p)}=1.
$$


The original mandatory-immediate coefficient remains $2s/(3L)$. This exact case distinguishes that narrower baseline from the enlarged immediate class and rules out the incorrect intuition that finite-dimensional recurrence alone lets two arbitrarily aged inputs revive perfectly together.

# 11. Reproducibility and source-access boundaries

The proofs above establish the all-causal and infinite-age statements. Finite-state diagnostics independently encode every permitted instantaneous boundary action followed by one timed interval, so no uncounted waiting slot is inserted at a new arrival. Three autonomous periodic memories, four positive generation probabilities and all three policy classes give 36 Bellman linear programs. The original-baseline optima agree with their independent cutoff formula; the scaled optima approach the separate limiting constants in Theorem H. The complete five-frequency clock reproduces the exact no-leading-advantage example in Section 10. These floating-point calculations test model encoding and search for contradictions; they are not proofs of an irrational-frequency or asymptotic theorem. The earlier exact revival checks and finite-age diagnostics are specified with the corresponding results in Appendix R.

The literature comparison is bounded by the material actually obtained. For [M26H] the inspected original sections include assumptions A1--A4, Theorems 1--3, the expected-fidelity section and Appendix A; for [M26C] they include the model, approximate renewal cycles, continuous-time Markov chain results and cutoff optimization. The original HTML of [C26D] was read through its main analytical and numerical sections. These sources narrow the earlier abstract-only access boundary. They do not establish the all-policy autonomous resource law proved here, and neither their broad topic nor the absence of an identified matching theorem certifies global priority.

For [H26DT], inspected original indexed sections describe passive memory identification and numerical controller comparisons. Its indexed abstract contains unresolved numerical placeholders, so it is not used here as a quantitative benchmark. The precise finite-bath models in [DLH09] and the environment-echo connection in [GPS04] establish relevant mechanisms; the reference to [YGN23] is limited to its publisher metadata and abstract. The recurrence citation [BL57] supplies historical background. No conclusion here is attributed to a source beyond the stated inspected scope. The present work reports mathematical results and finite diagnostics, without asserting experimental validation or external peer acceptance.

# Appendix R. Complete cutoff, monotone-control and scheduled-revival results

This appendix records the preceding mathematical results in full. Its nonautonomous prescribed recovery schedules are separate models from the autonomous environments in Sections 2--10. Theorem M supplies the raw-rate converse used above; the cutoff hull supplies the original class $\mathcal B$. Equation and theorem labels in the following retained text keep their original names; the autonomous controlled-unitary equation was labelled (D0) to avoid collision with the appendix's recurrence-density equation (D1).

# Part I. Expanded controls and monotone memories

## 1. Exact expanded action model and timing

There are two elementary Bell-pair links and one storage position on each link. At an integer boundary a link is either empty or occupied by a pair of integer age. A newly generated pair has age zero. A generation interval has length one; pairs retained through it increase their ages by one, and successful new generations have age zero at its end. A pair stored for $k$ intervals therefore has age $k$. Empty-link generation successes are conditionally independent Bernoulli trials with fixed probabilities $0< p_1,p_2<1$, conditional on the entire admissible past.

At a slot boundary the controller may discard any subset of stored links. If both links are occupied it may perform an instantaneous swap, or retain both. A swap consumes both stored links on success and failure and succeeds independently with fixed probability $s\in(0,1]$. After these instantaneous operations, the controller chooses any subset of the empty links to attempt during the next interval. It can leave an empty link unattempted. Each link is attempted at most once in an interval, and the attempted subset is chosen before its outcomes are seen. At the next boundary the controller may retain either subset of the newly available pairs, swap if both are occupied, or retain both for future slots. In particular, post-arrival replacement, rejection of the new link while retaining the old link, delayed swapping, empty-system idling and single-link generation are permitted.

This is a wider class than the baseline model, but it is not arbitrary quantum control: no extra memories, purification, encoding, environment access, generation in an occupied memory without first discarding it, or multiple adaptive trials within one slot are allowed. A swap has no positive time cost. A model in which a swap consumes a separate slot is a different model.

All policies may use the complete classical history and independent private randomness. They have no advance access to generation outcomes or to hidden noise/environment variables. At a swap of ages $a,b$, a successful output has a bounded mark with conditional mean $q(a,b)\in[0,1]$, conditional on the complete information available before that swap and on success. Deterministic marks are included. Actual random marks must be in $[0,1]$, rather than merely having means in that range. The control decision does not inspect an otherwise unmodeled fresh quality realization before deciding whether to swap.

For horizon $T$, let $A_T$ be the number of successful swaps and $B_T$ their total marks. Finite-horizon certificates count all operations from the empty state at time zero through the selected terminal boundary. One may assign a boundary swap to either adjacent interval consistently. No generation is possible in zero time, and each successful generation is used at most once. The asymptotic rates do not depend on this harmless boundary convention. If initial memories are supplied, the potential or counting boundary terms stated below must be retained.

## 2. Main monotone-memory theorem: all upper supports reduce to the old scalar equation

Assume throughout this section that $q(a,b)$ is nonincreasing separately in $a,b$. Put


$$
q_0=q(0,0),\qquad q_1(k)=q(k,0),\qquad q_2(k)=q(0,k),\qquad k\ge1.
$$


Fix a support normal $\mu\ge0,\lambda\in\mathbb R$ such that


$$
w_0=\lambda+\mu q_0\ge0,
\quad w(a,b)=\lambda+\mu q(a,b),
\quad w_i(k)=\lambda+\mu q_i(k).
$$


Thus $w_i(k)\le w_0$, and each $w_i$ is nonincreasing. Write $r_i=1-p_i$, $b=p_1p_2$, $a_1=p_1r_2$, $a_2=p_2r_1$. Whenever $i$ occurs, $j$ denotes the other link.

Define $h$ to be the unique real root


$$
0=G(h):=s b w_0-h+
 \sum_{i=1}^{2}a_i\sum_{k\ge1}r_j^{k-1}
       [s p_jw_i(k)-h]_+ . \tag{M1}
$$


The root and its interpretation for the baseline keep/discard class follow from the baseline proof, but a self-contained derivation is as follows. For deterministic directional cutoff $\mathbf n=(n_1,n_2)\in(\mathbb N_0\cup\{\infty\})^2$, set


$$
L(\mathbf n)=1+\sum_i a_i\sum_{k=1}^{n_i}r_j^{k-1},
\quad W(\mathbf n)=s b w_0+
\sum_i a_i s p_j\sum_{k=1}^{n_i}r_j^{k-1}w_i(k).
$$


Here $W$ is expected scalar reward in one empty-start excursion; it is not the two-memory potential used later. The maximum of $W-hL$ includes the positive marginal terms of each decreasing sequence and excludes its negative terms, hence equals $G(h)$. Geometric tails are uniform, and $1\le L\le L_{\max}:=1+a_1/p_2+a_2/p_1$. Consequently $G$ is continuous, strictly decreasing with decrease at least $h_2-h_1$ between $h_1< h_2$, and has both infinite endpoint limits. Its unique zero is


$$
h=\max_{\mathbf n}W(\mathbf n)/L(\mathbf n).
$$


The compactness of the one-point compactified cutoff product and the geometric-tail continuity justify attainment including infinite thresholds. Cutoff $(0,0)$ gives


$$
h\ge s b w_0\ge0. \tag{M2}
$$


### Theorem M (action completeness for monotone memory)

For the complete expanded action model of Section 1, every admissible causal policy satisfies


$$
\mathbb E[\lambda A_T+\mu B_T]
\le hT+U(X_0)-\mathbb E U(X_T)
\le hT+U(X_0). \tag{M3}
$$


Here $h$ is the one-dimensional root (M1), and $U$ is the bounded explicit potential defined below. In particular $U(E)=0$, so the finite-horizon expected support bound from an empty state is exactly $hT$. The optimal asymptotic support in this larger model equals $h$, and is achieved by a baseline directional cutoff; all causal histories, infinite ages and both-memory waiting are covered.

This theorem concerns the stated set of upper supports. It does **not** claim equality of the entire old and new $(R,C)$ regions. Idling, for example, adds $(0,0)$ even when the old non-idling class has a positive minimum rate.

### Proof: the potential

For a single stored pair on link $i$, whose next attempted missing-link generation would give old age $k\ge1$, define


$$
V_i(k)=\sum_{m=k}^{\infty}r_j^{m-k}
                 [s p_jw_i(m)-h]_+,
\qquad v_i=V_i(1). \tag{M4}
$$


The state currently has age $k-1$, even if the controller elects not to attempt the missing link in the next slot. Decreasing marginal coefficients give


$$
V_i(k)=\max\{0,s p_jw_i(k)-h+r_jV_i(k+1)\}, \tag{M5}
$$


and $V_i(k)$ is nonincreasing in $k$. The key bounds are


$$
0\le V_i(k)\le s w_0,
\qquad V_i(k+1)\le s[w_i(k)]_+. \tag{M6}
$$


Indeed $h\ge0$ and $w_i(m)\le w_0$ make every positive part at most $s p_jw_0$; its geometric sum is $s w_0$. Replacing $w_0$ by $[w_i(k)]_+$ proves the second inequality. Root (M1) also gives


$$
h=s b w_0+a_1v_1+a_2v_2. \tag{M7}
$$


For either link $i$,


$$
h-p_i v_i=p_j\{p_i(s w_0-v_i)+r_i v_j\}\ge0. \tag{M8}
$$


This is the essential comparison between retaining one fresh link and the value of using a whole generation slot.

Set $U(E)=0$, $U(i,a)=V_i(a+1)$, and on a state with both links occupied at ages $a,b$, set


$$
U(1,a;2,b)=\max\{s w(a,b),V_1(a+1),V_2(b+1),0\}. \tag{M9}
$$


This potential is between zero and $s w_0$, and is coordinatewise nonincreasing on the both-occupied states. At a boundary, instantaneous swapping has conditional expected scalar reward $s w(a,b)$ and leaves empty state. Discarding one link leaves its partner's single-state potential; discarding both leaves zero. Thus every instantaneous choice obeys


$$
\mathbb E[\hbox{immediate scalar reward}+U(\hbox{post-choice state})\mid\hbox{past}]
\le U(\hbox{pre-choice state}). \tag{M10}
$$


The same holds for a finite sequence of such zero-time choices. There is no zero-time generation, so at most one swap occurs in such a sequence.

### Proof: all timed actions

**Empty state.** Attempting both links has next-state potential


$$
bU(0,0)+a_1v_1+a_2v_2=h,
$$


because $U(0,0)=s w_0$ by (M6). Attempting only link $i$ gives $p_i v_i\le h$ by (M8); attempting neither gives zero. Subsequent instantaneous decisions cannot increase expected accumulated reward plus potential, by (M10).

**One stored link $i$, age $k-1$.** Not attempting the missing link gives $V_i(k+1)\le V_i(k)\le h+V_i(k)$. If link $j$ is attempted, failure gives $V_i(k+1)$, and success gives a both-occupied state whose potential, by (M6), is exactly


$$
U(i,k;j,0)=\max\{s w_i(k),v_j\}. \tag{M11}
$$


If $s w_i(k)\ge v_j$, the expected next potential is the old keep action and (M5) gives the required upper bound $h+V_i(k)$. If $s w_i(k)< v_j$, (M8) implies $s p_jw_i(k)< p_jv_j\le h$. Monotonicity then makes every positive part in $V_i(k)$ and $V_i(k+1)$ vanish. The expected next potential is $p_jv_j\le h=h+V_i(k)$. This is exactly the case in which a successful partner would be more valuable as a retained fresh link than as an immediate output; the old empty action already dominates the alleged improvement.

**Both occupied.** With neither discarded, no generation is possible, and a one-slot wait changes ages to $a+1,b+1$. Coordinatewise monotonicity gives $U(a+1,b+1)\le U(a,b)\le h+U(a,b)$. If any link is discarded or swapped before the interval, apply (M10) and then the appropriate empty or single-state timed inequality. These cases exhaust all allowed choices.

Combining pre-boundary choices, one timed interval, and post-boundary choices therefore gives the one-slot inequality for the full actual history. Summing conditional expectations telescopes $U$, proving (M3). A maximizing baseline cutoff is itself an admissible expanded policy. Its regenerative law attains $h$, proving equality of optimal supports. This proof has no finite-age truncation and does not assume that a controller is Markov, stationary or regenerative. $\square$

### Almost-sure and concentration versions

For deterministic or bounded random marks with the stated conditional means, bounded martingale differences give


$$
\limsup_{T\to\infty}\frac{\lambda A_T+\mu B_T}{T}\le h
\quad\text{almost surely}. \tag{M12}
$$


A precise conservative bound can be stated with $M=|\lambda|+\mu$, $U_{\max}=\sup U\le s w_0$, and $D=4M+U_{\max}$. Assigning both a pre-interval and post-interval swap to one interval permits at most two scalar rewards; their sum is in $[-2M,2M]$. Therefore the centered difference of scalar reward plus next potential is bounded by $D$. Azuma gives, for $D>0$,


$$
\Pr\{\lambda A_T+\mu B_T>hT+U(X_0)+D\sqrt{2T\log(1/\delta)}\}\le\delta.
$$


With a convention having at most one swap per assigned interval, a smaller constant is available. No sharp concentration constant is claimed. Countably many rational normals followed by continuity can make (M12) simultaneous over the admissible support cone. A controller need not have a single long-run rate.

### Corollary M1: exact constrained rate remains unchanged

For any $0\le\phi\le q_0$, the largest asymptotic rate under $C\ge\phi R$ is identical in the baseline cutoff class and the expanded full-history class. It has the variational form


$$
R^*(\phi)=\inf_{\eta\ge0}h(1-\eta\phi,\eta). \tag{M13}
$$


The relevant support always obeys $w_0=1+\eta(q_0-\phi)\ge1$, so Theorem M applies even though the rate weight $1-\eta\phi$ may be negative. For $\phi< q_0$, cutoff zero is strictly feasible; finite-dimensional separation of the compact baseline rate-flux hull gives strong Lagrange duality. The full model is bounded above by the same supports and contains the baseline maximizers. At $\phi=q_0$, take $\phi_n\uparrow q_0$; compactness of the old hull makes the restricted optimum continuous from below along this approach, and the full bound passes to the endpoint. If $q_0=0$, the constraint is vacuous and the rate support alone suffices.

The same number bounds every finite-horizon expected rate whose expected flux satisfies the requirement, when starting empty. This does not assert that a stationary optimum is reached exactly at every finite horizon. For $\phi>q_0$, no positive output rate is feasible, but the enlarged idle-capable class can attain zero.

### Corollary M2: certified one-dimensional computation for the full model

Let $h_K$ be the root after restricting both sums in (M1) to $1\le k\le K$. Then


$$
0\le h-h_K\le\sum_i\frac{a_i r_j^K}{p_j}
 [s p_j w_i(K+1)-h_K]_+
\le s w_0\sum_i a_i r_j^K.
$$


The first inequality is the baseline geometric-tail argument plus the unit lower slope of $G$; the last uses $h_K\ge s b w_0\ge0$. Theorem M identifies the same certified number with the full two-memory optimum. This eliminates an infinite two-age state space for the stated supports rather than merely numerically solving a large truncated MDP.

## 3. Revival memories: a fully specified physical counterexample to extending monotonicity

### 3.1 A valid but deliberately nondivisible memory process

Fix an integer $K\ge2$. Every newly generated elementary link is an ideal Bell pair between an outer endpoint and one central-memory qubit. The central qubit is supplied with a fresh private environment qubit in $|+\rangle$. During its first storage interval apply controlled $Z$ between the central memory and this environment; during its $K$-th storage interval apply the same controlled $Z$ again. There are no other couplings. The environment remains the **same** coherent qubit until this elementary pair is consumed or discarded; it is not reset between storage intervals.

Thus the central-memory reduced channel is identity at age zero, complete $Z$-dephasing at ages $1,\ldots,K-1$, and identity at every age $k\ge K$, because $CZ^2=I$. This is a legitimate scheduled system-environment evolution. It is not a time-homogeneous Markov semigroup or a CP-divisible sequence of reduced channels. It is an intentionally structured non-Markovian memory with a revival.

At a swap, an ideal Bell measurement consumes both central memories and the usual classical Pauli correction is applied at the outer endpoints. All associated environments are discarded and remain inaccessible; no later environment coupling acts on an already delivered outer pair. A failed swap also consumes and discards both resources. This prevents a spurious interpretation in which a bad delivered pair could later recover via an unmodeled echo.

Define


$$
\gamma_K(0)=1,\qquad
\gamma_K(k)=0\ (1\le k< K),\qquad
\gamma_K(k)=1\ (k\ge K).
$$


Given input ages $a,b$, a successful corrected output is


$$
\rho_{a,b}=
\frac{1+\gamma_K(a)\gamma_K(b)}2|\Phi^+\rangle\langle\Phi^+|
+\frac{1-\gamma_K(a)\gamma_K(b)}2|\Phi^-\rangle\langle\Phi^-|. \tag{R1}
$$


If the product is one this is one perfect ebit. If it is zero it is the separable state


$$
\tfrac12(|00\rangle\langle00|+|11\rangle\langle11|).
$$


The generation and Bell-outcome histories do not reveal the private environment phase. Conditional on the observed age/success record, independent fresh environments make the output a tensor product of these perfect or separable pairs. Its total distillable entanglement equals the number of perfect pairs: discarding the separable pairs achieves that number, while adding separable states cannot create entanglement or increase the resource supplied by the perfect pairs. Thus the mark


$$
q_K(a,b)=\gamma_K(a)\gamma_K(b)\in\{0,1\} \tag{R2}
$$


has a direct operational meaning as the exact ebit yield of the age-labelled outputs in this construction. This claim is about the output ensemble of the specified unencoded scheduling architecture, not the unrestricted capacity of a general quantum channel. Quantum controls other than the scheduled memory evolution, generation, swapping, waiting and discarding are not part of the allowed policy class.

### 3.2 Exact best yield in the baseline swap-immediately class

Take homogeneous $p_1=p_2=p\in(0,1)$, $r=1-p$, and fixed swap success $s\in(0,1]$. In the baseline model every non-simultaneous swap has one fresh input and one input of age $k\ge1$, hence reward $f_k=\gamma_K(k)$; simultaneous arrivals give $f_0=1$.

The baseline all-causal cutoff convex-hull representation remains valid for arbitrary bounded quality sequences; only its concave-frontier simplification needs monotonicity. Therefore maximizing ebit flux is equivalent to maximizing over common fixed cutoffs. (Directional cutoff vectors in the homogeneous model are weighted chords between common-cutoff points, so they do not increase a linear objective.) Let


$$
H_m=1+2\sum_{k=1}^{m}r^k,
\qquad J_m=1+2\sum_{k=K}^{m}r^k,
\qquad C_m=\frac{s p^2J_m}{r+pH_m}.
$$


For $m< K$, $J_m=1$ and $C_m$ decreases with $m$, so the best such cutoff is zero with yield $s p^2$. For $m\ge K$, write


$$
J_m=H_m-2\sum_{k=1}^{K-1}r^k=H_m-A,
$$


where $A\ge0$. The derivative of $(H-A)/(r+pH)$ is $(r+pA)/(r+pH)^2>0$, so the best cutoff in this range is infinity. This proves the exact all-causal baseline value


$$
C_{\rm immediate}(p,K,s)
=s\max\left\{p^2,\frac{p^2+2p r^K}{3-2p}\right\}. \tag{R3}
$$


In particular it equals $s p^2$ precisely when $r^{K-1}\le p$, with equality of the two strategies on the boundary.

### 3.3 A simple delayed-swap strategy

Start empty and attempt both available links until both have succeeded, retaining the first arrival. Let $T_1,T_2$ be independent geometric waiting times on $\{1,2,\ldots\}$. If they are equal, swap immediately. Otherwise, once the second pair arrives, retain both for $K$ additional slots, then swap. All successful outputs of this policy are perfect: both inputs are fresh in the simultaneous case; in the other case the younger input has age $K$ and the older has still larger age.

Every swap attempt clears both inputs irrespective of success. Consequently cycles are independent with expected reward $s$ and mean duration


$$
\mathbb E\max(T_1,T_2)+K\Pr(T_1\ne T_2)
=\frac{3-2p}{p(2-p)}+\frac{2rK}{2-p}.
$$


The resulting exact ebit rate is


$$
C_{\rm wait}(p,K,s)
=\frac{s p(2-p)}{3-2p+2prK}. \tag{R4}
$$


This policy needs only delayed swapping in addition to the original generation/retention rules; the larger collection of actions in Section 1 is unnecessary for this lower bound.

There are strictly better finite-parameter variants, which are not required for the asymptotic theorem. For example, swap immediately when the already-stored input is already mature (age at least $K$); only a gap $1\le|T_1-T_2|< K$ then triggers the $K$-slot wait. The exact denominator in (R4) becomes $3-2p+2prK(1-r^{K-1})$. A different allowed policy keeps a first single arrival, suppresses or rejects the missing-link generations until its age reaches $K$, and then accepts the first missing success. Its rate is $s p(2-p)/(3-2p+2pr(K-1))$. These variants do not alter the limiting constant below and should not be confused with a proof of the exact full finite-parameter optimum.

### 3.4 Universal bound over all full-history expanded policies

Let $N_0(T)$ count swap attempts with two fresh inputs, and $N_M(T)$ swap attempts with at least one mature input of age at least $K$, among the first $T$ generation slots from an empty state. Every swap attempt capable of a perfect output is in one of these classes; attempts using a blackout-age input have zero ebit reward. Double counting is avoided by assigning the double-fresh attempts only to $N_0$.

Every double-fresh attempt uses two successful generations from the same slot. Even if the controller later chooses whether to use that outcome, there is at most one such attempt per double-success generation slot. Conditional generation independence and selection of attempts before outcomes give


$$
\mathbb E N_0(T)\le p^2T. \tag{R5}
$$


For every mature-input swap attempt choose one mature input. Its residence interval from generation to the attempt has length at least $K$. It cannot contain any earlier swap attempt: every such attempt, including a failed or zero-reward one, would have consumed both memories, including the chosen input. Therefore the selected residence intervals for different mature-input swap attempts are disjoint and lie in the observation interval. Hence, pathwise,


$$
N_M(T)\le T/K. \tag{R6}
$$


This disjoint-residence proof also covers a mature-plus-fresh output. Requiring both inputs to be mature would be an incorrect proof, because such outputs are not the only useful ones. If an occupied initial state is supplied, an additional initial-residence boundary term is needed (at most one mature attempt before the first clearing swap); the asymptotic statement is unchanged.

Swap success is independently $s$, so conditional expectation over the success flags multiplies the two attempt bounds by $s$. If $D_T$ is the number of perfect delivered pairs, then


$$
\mathbb E D_T\le s(p^2+K^{-1})T. \tag{R7}
$$


This holds for every causal policy in the full two-memory action model, including randomization, delayed swaps, selective generation, post-arrival replacement, all discards and arbitrary idling. The same asymptotic bound holds almost surely after applying bounded martingale laws to double-success opportunities and independent swap-success flags.

An independent throughput bound, obtained from Theorem M with the constant quality kernel and rate objective, is


$$
C^*_{\rm full}(p,K,s)
\le\min\left\{\frac{s p(2-p)}{3-2p},\ s(p^2+K^{-1})\right\}. \tag{R8}
$$


Together (R4) and (R7) give explicit lower and upper bounds without restricting the full-policy optimizer to a finite state truncation.

### Theorem R (unbounded action-class loss and matched optimal scaling)

Let $p\downarrow0$, keep fixed $s\in(0,1]$, and choose


$$
K(p)=1+\left\lceil\frac{\log p}{\log(1-p)}\right\rceil. \tag{R9}
$$


For sufficiently small $p$, $K\ge2$, $r^{K-1}\le p$, and


$$
K(p)\sim\frac{\log(1/p)}p,
\quad pK\longrightarrow\infty,
\quad p^2K\longrightarrow0.
$$


Equations (R3), (R4) and (R7) therefore yield


$$
C_{\rm immediate}=s p^2,
\qquad
C^*_{\rm full}\sim\frac{s}{K(p)}
\sim\frac{s p}{\log(1/p)}, \tag{R10}
$$


and consequently


$$
\frac{C^*_{\rm full}}{C_{\rm immediate}}
\sim\frac1{p\log(1/p)}\longrightarrow\infty. \tag{R11}
$$


Indeed $C_{\rm wait}/(s/K)=p(2-p)K/[3-2p+2prK]\to1$, while the normalized upper bound $s(p^2+1/K)/(s/K)=1+p^2K\to1$. This proves the full-policy leading constant, not merely a favorable ratio for two proposed strategies. $\square$

The parameter dependence is essential: this is a family of revival memories with $K=K(p)$, not a fixed memory device with a new loss exponent as its optical loss varies. For fixed $K$, the immediate strategy can already have order-$p$ ebit yield. If an end-to-end transmissivity convention sets $η=p^2$, (R10) translates to $2s\sqrt{η}/\log(1/η)$ for this scheduled-memory family, while the baseline is $sη$. Such a translation must retain the stated memory scaling and generation model; it is not a general quantum-channel capacity theorem.

## 4. A smaller exact replacement-only counterexample

For checking the algebra and isolating just post-arrival replacement, take $p=1/10,s=1,K=2$, so $q_0=1,q_1=0,q_k=1$ for $k\ge2$. The exact best baseline yield from (R3) is $43/700$.

Consider the policy which never pre-discards and always attempts the missing link. If a partner succeeds when the older input has age one, discard the older input and retain the new one; if it succeeds at an older age, swap. The aggregate Markov states are empty $E$, one fresh stored input $F$, and an input already of age at least one $A$ (whose next successful partner yields age at least two). Their transition rows are


$$
P=\begin{pmatrix}
82/100&18/100&0\\
0&1/10&9/10\\
1/10&0&9/10
\end{pmatrix},
$$


where the empty self-transition includes a simultaneous-success swap. The stationary vector is $(1/3,1/15,3/5)$, and the ebit reward is $1/100$ per empty slot and $1/10$ per aged slot. Its yield is


$$
\frac1{3}\frac1{100}+\frac35\frac1{10}
=\frac{19}{300}>\frac{43}{700},
\qquad\frac{19/300}{43/700}=\frac{133}{129}.
$$


This is a strict separation using replacement alone. It is not claimed to be optimal for the full action class. It is weaker than Theorem R but gives a small rational diagnostic and an explicit witness that monotonicity in Theorem M cannot simply be dropped.

## 5. One fixed scheduled memory process already gives an unbounded subsequence separation

The following construction strengthens Theorem R by fixing the entire age-dependent memory process before choosing the loss parameters. It is a fixed process with an unbounded externally scheduled age clock, not a time-homogeneous finite autonomous bath with no control resources.

For integers $n\ge2$, set


$$
N_n=2^{2^n},\qquad
W_n=\left\lfloor\frac{N_n}{\sqrt{\log N_n}}\right\rfloor,\qquad
\mathcal S=\{0\}\cup\bigcup_{n\ge2}
 \{N_n,N_n+1,\ldots,N_n+W_n\}.
$$


The intervals are disjoint. Fix the coherence profile $\gamma(k)=1_{\mathcal S}(k)$ for all time, and set $q(a,b)=\gamma(a)\gamma(b)$. It has the same exact Bell/separable operational interpretation as (R1)–(R2). One environment qubit suffices: apply the first $CZ$ at age one; toggle again at each $N_n$ and at each $N_n+W_n+1$. Every stored pair uses its own fresh environment and its own reset age clock. The process does not depend on $p$.

Let $p_n=2\log(N_n)/N_n$, keep $s\in(0,1]$ fixed, and let $n\to\infty$. Then


$$
C_{\rm immediate}(p_n)
 \sim 4s\,p_n^{3/2},\qquad
C_{\rm full}^*(p_n)
 \sim\frac{s}{N_n}
 \sim\frac{s p_n}{2\log(1/p_n)}, \tag{F1}
$$


and


$$
\frac{C_{\rm full}^*(p_n)}{C_{\rm immediate}(p_n)}
 \sim \frac{1}{8\sqrt{p_n}\log(1/p_n)}
 \longrightarrow\infty. \tag{F2}
$$


### Proof of the exact immediate-swap leading order

Write $N=N_n$, $L=\log N$, $p=2L/N$, $r=1-p$,
$M=N_{n-1}+W_{n-1}$, and
$A=\sum_{2\le j< n}(W_j+1)$. The growth of $N_n$ gives


$$
M\sim\sqrt N,\qquad
A\sim W_{n-1}\sim\sqrt{\frac{2N}{L}},\qquad
pM\longrightarrow0. \tag{F3}
$$


For any common cutoff $m$, the baseline exact formula is


$$
C_m=\frac{s p^2\{1+2\sum_{1\le k\le m,\ k\in\mathcal S}r^k\}}
 {r+pH_m}.
$$


The denominator is $1+2p\sum_{k=1}^m r^k\ge1$. Every good age is either at most $M$ or at least $N$. Consequently, uniformly over every finite or infinite cutoff,


$$
C_m\le s p^2(1+2A)+2s p r^N. \tag{F4}
$$


The infinite tail bound deliberately includes all ages beyond $N$, so it also covers every later window without an omitted infinite tail. Since
$r^N=\exp(-2L+o(1))=N^{-2}(1+o(1))$, the last term is negligible compared with $p^2A$.

Taking $m=M$ includes every earlier window. The condition $pM\to0$ implies $r^k=1+o(1)$ uniformly for $k\le M$, while $r+pH_M=1+O(pM)=1+o(1)$. Therefore


$$
C_M\sim 2s p^2 A
 \sim 8\sqrt2\,s\frac{L^{3/2}}{N^{3/2}}
 =4s p^{3/2}. \tag{F5}
$$


The old all-causal convex-hull theorem for arbitrary bounded rewards transfers the cutoff upper/lower bounds to the full baseline class.

### Proof of the full-action upper bound

A swap with nonzero ebit yield either uses an input of age at least $N$, or both input ages are at most $M$. In the first case, the disjoint-residence argument of (R6), applied to swap attempts and including failures, gives at most $T/N$ such attempts from empty initial state.

For the second case, let $u,v$ be the birth times of its two inputs. Then $|u-v|\le M$. Realize the generation process using independent potential Bernoulli variables $X_{i,t}$ of parameter $p$ for every link $i$ and every slot $t$, including slots in which that link is not attempted. Actual successes are a subset of these potential successes. This realization is legitimate because the conditional generation probabilities are fixed and independent, and the controller chooses an attempted subset before the slot's outcomes. Every actual young-input swap corresponds to a distinct potential pair $(u,v)$ with $X_{1,u}=X_{2,v}=1$ and $|u-v|\le M$. Different swaps cannot reuse a generated input. Hence


$$
\mathbb E N_{\rm young}(T)
 \le p^2(2M+1)T. \tag{F6}
$$


The count remains an upper bound when the control decisions are adaptive: the latent coins are independent, and the actual choices only remove potential pairs. This is not an assertion that adaptively selected actual successes at different times are themselves independent.

Multiplication by the independent swap success probability gives


$$
C_{\rm full}^*(p)
 \le s\{N^{-1}+p^2(2M+1)\}
 =\frac{s}{N}(1+o(1)), \tag{F7}
$$


because $Np^2(2M+1)=O(L^2/\sqrt N)\to0$.

### Proof of the full-action lower bound

In each empty-start cycle generate both links, retaining the first until the second arrives. Let $D=|T_1-T_2|$. Retain both for exactly $N$ additional slots. At that time swap if $D\le W_n$ and discard both otherwise. This is deliberately a simple admissible strategy; the controller already knows the eventual decision when the second link arrives, but may choose to wait uniformly for this calculation.

The cycle length has mean


$$
\frac{3-2p}{p(2-p)}+N,
$$


and the expected ebit yield is


$$
s\Pr(D\le W_n)
=s\left(1-\frac{2r^{W_n+1}}{2-p}\right).
$$


On the accepted event the ages are $N$ and $N+D$, both in the same good window. On the rejected event no output is claimed. Since $pW_n\sim2\sqrt L\to\infty$, the acceptance probability tends to one. Since the mean generation time divided by $N$ is asymptotic to $3/(4L)$, the cycle rate is $s/N(1+o(1))$. This matches (F7), proving the second part of (F1).

Finally $\log(1/p)=L-\log(2L)\sim L$; substitution into the ratio proves (F2). $\square$

This theorem is a subsequence statement. It establishes an unbounded ratio for one fixed, explicitly specified scheduled memory profile, not a single equivalent at every small $p$. It uses increasingly late broad revival windows and a clock with an unbounded predetermined schedule. The environment dimension is two, but the scheduling resource is not a finite autonomous clock. The model does not charge energy or controller complexity for this external schedule; no claim about those resources is made.

## 6. Finite-target perturbation stability, including a certified tenfold example

The asymptotic constructions use exact zero-coherence blackout intervals. The following lemma supplies a finite-parameter open-neighborhood statement without falsely extending it to a fixed-noise uniform asymptotic separation.

### Lemma P (reward-kernel Lipschitz bound)

Fix the generation, storage, action, observation and independent swap-success laws. Use a common policy space based on this same history; reward kernels are deterministic functions of the observed pre-swap state, rather than additional observations which change the controlled transition law. Suppose $q,\widetilde q:[\text{swap states}]\to[0,1]$ satisfy
$\|q-\widetilde q\|_\infty\le\eta$. For any of the specified policy classes and either expected or almost-sure asymptotic reward rates,


$$
|H(q)-H(\widetilde q)|\le s\,\min(p_1,p_2)\eta, \tag{P1}
$$


where $H$ is the supremum reward flux over the class.

**Proof.** Let $N(T)$ count swap attempts from an empty initial state. Every swap consumes a distinct successful elementary generation on each link, including swaps which fail. If $G_i(T)$ counts actual successful generations, then
$N(T)\le G_i(T)$ pathwise, while
$\mathbb E G_i(T)=p_i\mathbb E[\text{number of attempts on link }i]\le p_iT$.
Using the same histories, swap flags and policy, the reward difference is at most $\eta$ per successful swap. Conditional independence of the success flags gives the expected bound
$s\eta\,\mathbb E N(T)\le s\eta\min_i p_iT$.
For almost-sure rates, bounded martingale laws give
$G_i(T)/T\le p_i+o(1)$ and the number of successful swaps is
$sN(T)+o(T)$, so the same normalized bound holds. Taking limsups and then suprema over the common policy space proves both inequalities in (P1). A fixed occupied initial state adds only a bounded resource term. $\square$

For the revival family with $r^{K-1}\le p$, put $h_w=C_{\rm wait}(p,K,s)$ and $h_a=sp^2$. For any target $B>1$ such that $h_w>Bh_a$, every perturbed kernel satisfying


$$
\eta<\frac{h_w-Bsp^2}{sp(1+B)} \tag{P2}
$$


still has


$$
\frac{H_{\rm full}(\widetilde q)}
 {H_{\rm immediate}(\widetilde q)}>B. \tag{P3}
$$


Indeed the numerator is at least $h_w-sp\eta$ and the denominator at most $sp^2+sp\eta$; (P2) is exactly the strict inequality after multiplying through. The denominator remains positive in the physical perturbations below. If a general perturbed kernel makes the denominator zero while the numerator is positive, the intended comparison is stronger and is expressed without division.

### Physical coherence profiles

For real nonnegative dephasing coherences $c_1(a),c_2(b)\in[0,1]$, the standard age-labelled Bell-phase output has reward


$$
q(a,b)=Q(c_1(a)c_2(b)),\qquad
Q(c)=1-h_2((1+c)/2),
$$


when its exact distillable entanglement formula is used. The identity is established by hashing and a matching relative-entropy bound [R01,DW05,C11]. Indeed the two nonzero eigenvalues of the phase-Bell state are $(1+c)/2$ and $(1-c)/2$, its marginal entropy is one, and hashing achieves $1-h_2((1+c)/2)$. The separable comparison state $\sigma=(|00\rangle\langle00|+|11\rangle\langle11|)/2$ gives $D(\rho(c)\Vert\sigma)=1-h_2((1+c)/2)$, an upper bound on distillable entanglement. For products, the same comparison tensorizes and its relative entropy adds. This supplies the usual regularized, ideal-output-processing interpretation of the age-resolved reward, not a finite-block or arbitrary nonstationary-stream claim. The binary $0/1$ construction in Section 3 has the direct finite-output interpretation proved there.

If both coherence profiles are perturbed by at most $\delta\le1/2$ uniformly, their products differ by at most $2\delta$, so the binary-entropy arguments differ by at most $\delta$. The elementary binary entropy modulus gives


$$
\|q-\widetilde q\|_\infty\le h_2(\delta). \tag{P4}
$$


For completeness, with a fixed difference $\epsilon$, the derivative of
$h_2(x+\epsilon)-h_2(x)$ is nonpositive on its domain because $h_2'$ is decreasing. Its extreme values are therefore $\pm h_2(\epsilon)$ at the endpoints. For $\epsilon\le\delta\le1/2$, monotonicity of $h_2$ on $[0,1/2]$ proves (P4).

These are physically admissible scheduled dephasing profiles: for any prescribed real $c(k)\in[0,1]$, a qubit environment initially in $|0\rangle$ can have total controlled evolution at age $k$ taking its state, conditional on system state $|1\rangle$, to
$c(k)|0\rangle+\sqrt{1-c(k)^2}|1\rangle$, and leaving it $|0\rangle$ conditional on $|0\rangle$. Consecutive relative controlled rotations realize these total unitaries. This observation again uses scheduled, age-dependent couplings and does not turn the process into a time-homogeneous Markov bath.

### A fully rational non-small example

Take $p=1/100$, $K=460$, and $s=1$. The exact integer inequality


$$
99^{459}\le100^{458}
$$


proves $r^{K-1}\le p$. Hence


$$
h_a=\frac1{10000},\qquad
h_w=\frac{199}{120880},\qquad
\frac{h_w}{h_a}=\frac{24875}{1511}>16.
$$


For any reward perturbation $\eta\le1/200$, the bounds become


$$
H_{\rm full}(\widetilde q)
\ge\frac{199}{120880}-\frac1{20000},\qquad
H_{\rm immediate}(\widetilde q)\le\frac3{20000}.
$$


The first lower bound is strictly greater than ten times the second upper bound; the strict margin can be checked by rational arithmetic.

If each physical coherence profile is perturbed by at most $\delta=1/4096$, then


$$
h_2(\delta)\le\delta\log_2(e/\delta)
<14/4096<1/200.
$$


The first inequality follows from $-(1-\delta)\log(1-\delta)\le\delta$; the second uses $\log_2e<2$. Thus the example has a certified greater-than-tenfold improvement throughout a nonzero uniform neighborhood of valid real coherence profiles. This is a relative neighborhood inside the class $[0,1]^{\mathbb N_0}$, not a statement that every arbitrary perturbed matrix function is a physical quantum process.

For a fixed positive perturbation floor, (P1) does **not** preserve the asymptotic unbounded separation as $p\to0$: the allowed bound in (P2) decreases with the chosen parameter. A nonzero blackout coherence can also give the immediate-swap class a reward of order $p$. No uniform fixed-noise high-loss claim is made.


## 7. A recurrence-density obstruction to unbounded separation

The sparse schedule in Section 5 has a mathematical role, not just a presentation role. This section gives an explicit obstruction for more recurrent quality profiles. Suppose the homogeneous model has a bounded nonnegative reward $q(a,b)\le1$, with $q(0,0)=1$, and the two immediate-swap reward sequences coincide: $q(k,0)=q(0,k)=f_k$. No monotonicity of this kernel is assumed. Define its discounted age density by


$$
A_f(p)=p\sum_{k\ge1}(1-p)^k f_k.
$$


**Theorem D (positive-density obstruction).** For every $0< p<1$ and the same action and success laws as in Section 1,


$$
1\le\frac{C^*_{\rm full}(p)}{C^*_{\rm immediate}(p)}
\le\frac{2-p}{p+2A_f(p)}. \tag{D1}
$$


Consequently, if $\liminf_{p\downarrow0}A_f(p)\ge d>0$, then the upper limit of the ratio is at most $1/d$. In particular, for a fixed periodic sequence with positive period mean $\bar f$, its upper limit is at most $1/\bar f$. If $f_k=1$ for every sufficiently large $k$, the ratio tends to one. This last case includes every fixed finite revival age $K$ in Section 3.

**Proof.** The baseline keep-forever policy is admissible and has exact flux


$$
C_\infty(p)=\frac{sp^2(1+2\sum_{k\ge1}(1-p)^k f_k)}{3-2p}
=\frac{sp\{p+2A_f(p)\}}{3-2p}.
$$


Every reward is at most one. Theorem M applied to the constant quality kernel, or the corresponding raw-rate calculation, bounds every full-class flux by $sp(2-p)/(3-2p)$. Divide this bound by the achievable immediate-class flux. Inclusion of policy classes gives the lower bound in (D1), and $C^*_{\rm immediate}\ge sp^2>0$ justifies division.

For a period-$L$ sequence, let $r=1-p$. Directly summing its periods yields


$$
A_f(p)=\frac{p\sum_{k=1}^{L}r^k f_k}{1-r^L}
\longrightarrow \frac1L\sum_{k=1}^L f_k=\bar f.
$$


If $f_k=1$ eventually, the finitely many earlier differences contribute $O(p)$ to $A_f$, while $p\sum_{k\ge1}r^k=r\to1$. Thus $A_f\to1$ and (D1) squeezes the ratio to one. $\square$

A more general sufficient condition is positive lower Cesàro density:
$\liminf_{n\to\infty}n^{-1}\sum_{k=1}^n f_k\ge d>0$.
Writing $S_n=\sum_{k=1}^n f_k$, summation by parts gives


$$
A_f(p)=p^2\sum_{n\ge1}r^nS_n.
$$


For every $\epsilon>0$, all sufficiently large $n$ satisfy $S_n\ge(d-\epsilon)n$. Since $p^2\sum_{n\ge1}nr^n=r$, the omitted finite prefix tends to zero and $\liminf A_f\ge d$. This verifies the obstruction without requiring a periodic or Markov model.

For the phase-Bell functional, a fixed positive lower bound $c_0$ on the single-input coherence at every positive age gives $f_k\ge1-h_2((1+c_0)/2)>0$ and hence a finite high-loss ratio bound. Thus a fixed residual-coherence floor throughout the ideal blackout intervals destroys this particular unbounded-ratio conclusion, even when the floor is small. A bound on loss of coherence at the good ages alone is a different perturbation and does not imply such a floor.

Theorem D is a necessary-condition bound for unbounded advantage, not a characterization of every profile for which waiting helps. It neither proves that zero discounted density is sufficient nor constructs an autonomous finite bath. It also does not extend the fixed-process result from its stated subsequence to all small $p$.


# Appendix A. Preserved cutoff results

This appendix reproduces the mathematical body of the preceding cutoff study, including its model, full proofs and exact diagnostic example. Section and theorem numbers in this appendix refer to that study. Its symbols $L$, $P$, $Z$, $H_m$ and $J_m$ are local to that study. It concerns the restricted non-idling, forced-immediate-swap action class. In particular, its complete rate-region statement is not a statement about the enlarged class of the main text.

The mathematical proof of the convex-hull representation uses only boundedness of the quality sequence. Monotonicity is needed for the ordered adjacent-segment frontier and its sharp stationary-policy comparisons. This distinction is what permits the main text's revival arguments to use the hull without using the monotone-frontier corollary.

## A.2. Exact model and observable quantities

There are two elementary links and one intermediate node. At the beginning of every slot the state is empty, or consists of exactly one stored link and its age $a\in\{0,1,\ldots\}$. An empty slot attempts both elementary links. Their successes are independent, each with probability $p\in(0,1)$. A simultaneous success is swapped immediately and the state becomes empty. A single success leaves a stored link of age zero.

In a stored state the controller either discards the link, after which the same slot is an empty-slot attempt, or keeps it and attempts the missing link. Keeping increases the stored age by one. If the missing link succeeds, swapping occurs immediately; if it fails, the aged stored link remains. Every swap succeeds independently with probability $s\in(0,1]$; both successful and failed swaps clear both links. There are no idle slots or costs for discarding. The slot length is fixed and swaps have no additional latency.

Conditional on a successful swap at waiting age $k$, its assigned quality is $f_k$, where $0\le f_k\le1$ and $f_{k+1}\le f_k$. This is a scalar output model, not a statement that every such sequence arises from a fixed time-homogeneous quantum channel. A physical example is a pair of Werner links with exponential depolarization, for which $f_k$ can be the output Werner parameter. Bell-state fidelity is then $(1+3f_k)/4$. Independence of swap success from age and quality is part of the model.

A policy may depend on the complete previous observed history and private randomness independent of future generation and swapping randomness. Once the second link succeeds, it cannot reject that link, retain just the fresh one, postpone swapping, purify, encode, or alter the quantum operation. Thus 'all policies' below always means all causal keep/discard policies in this action class.

Let $A_T$ count successfully delivered pairs in the first $T$ slots and $B_T$ sum their assigned qualities. When the limits exist define


$$
R=\lim_{T\to\infty}A_T/T,\qquad C=\lim_{T\to\infty}B_T/T,\qquad F=C/R.
$$


We call $C$ quality flux. A mean-quality requirement is $C\ge\phi R$. It does not assert $f_k\ge\phi$ for each delivered pair. Linear interpolation belongs in $(R,C)$ coordinates; interpolating $(R,F)$ is generally wrong.

## A.3. Fixed cutoffs and regenerative episodes

The common cutoff $m\in\overline{\mathbb N}_0:=\{0,1,\ldots,\infty\}$ permits at most $m$ additional missing-link attempts after a single arrival. Cutoff zero therefore stores no link across slots. An episode starts empty, waits until at least one generation succeeds, and ends at the resulting swap or at a subsequent discard. A new episode can begin without an idle slot after a discard.

Put $t=1-p$, $q=p(2-p)$ and


$$
H_m=1+2\sum_{k=1}^{m}t^k,\qquad J_m=f_0+2\sum_{k=1}^{m}t^k f_k.
$$


All infinite sums converge. In one episode, the mean duration, the probability of a swap attempt, and the mean quality before the independent swap-success factor are respectively


$$
D_m=\frac{t+pH_m}{q},\quad N_m=\frac{p^2H_m}{q},\quad W_m=\frac{p^2J_m}{q}.\tag{3.1}
$$


Consequently


$$
R_m=\frac{s p^2H_m}{t+pH_m},\qquad C_m=\frac{s p^2J_m}{t+pH_m},\qquad F_m=\frac{J_m}{H_m}.\tag{3.2}
$$


To verify (3.1), the initial empty phase has mean duration $1/q$. Conditional on leaving it, a simultaneous success has probability $p^2/q$ and each possible single arrival has probability $pt/q$. The missing link has geometric waiting time. Its truncated mean is $\sum_{k=1}^m t^{k-1}$, and it succeeds at waiting age $k$ with probability $p t^{k-1}$. Substitution gives the expressions. These derive the model independently and recover the known exponential-noise formulas of [G26].

In particular $R_0=sp^2$, $F_0=f_0$, and $R_\infty=sp(2-p)/(3-2p)$. The rates strictly increase with $m$. If the quality sequence strictly decreases, $F_m$ strictly decreases to $F_\infty$.

## A.4. All causal cutoffs and the convex attainable region

**Theorem 4.1.** The attainable limiting $(R,C)$ pairs are exactly the convex hull of the compact set $\{(R_m,C_m):m\in\overline{\mathbb N}_0\}$. Every almost-sure subsequential limit of a causal policy's empirical rate and flux lies in that hull.

**Proof.** At the start of an episode fix its past history. Along a hypothetical string of missing-link failures, pre-sample all private decisions. The first discard decision defines a random cutoff, possibly infinite. The pre-sampled choices are independent of the future missing-link successes. They can differ according to which elementary link arrived first, but in the homogeneous model the two branches have identical duration and reward formulas. Averaging the two branch distributions gives a distribution $\nu$ on common cutoffs, and the conditional episode duration and reward vector is


$$
\sum_m\nu_m(D_m,sN_m,sW_m).\tag{4.1}
$$


This assertion applies to conditional means; it does not assert that episodes of an adaptive policy are independent. If an affine support inequality $uR+vC\le h$ holds at all fixed-cutoff points, (4.1) gives conditional mean episode excess $uA+vB-hD\le0$ for every history. Episode duration is dominated by a geometric empty-phase time plus an independent geometric missing-link time. These variables have a uniform exponential tail, independently of the cutoff decisions. Episode reward is bounded. Hence the associated martingale differences have uniformly bounded second moments. The martingale strong law follows, for example, by applying convergence of $\sum_n Z_n/n$ (the variances are summable) and Kronecker's lemma. The episode excess divided by the number of episodes has nonpositive limsup. The final unfinished episode has length $o(T)$ almost surely, by the exponential tail and Borel--Cantelli. Each episode takes at least one slot. This proves the support inequality in wall-clock time for all rational $(u,v)$ simultaneously, and continuity extends it to all supports. The hull is closed because the cutoff set including infinity is compact and its image lies in $\mathbb R^2$. Separation now puts all limit points inside it.

Conversely, for a finite convex combination with time weights $\theta_j$, choose cutoff $m_j$ independently at episode starts with probabilities


$$
\alpha_j=\frac{\theta_j/D_{m_j}}{\sum_\ell\theta_\ell/D_{m_\ell}}.\tag{4.2}
$$


The ordinary regenerative strong law then gives exactly the desired time-weighted combination. A point in a convex hull in $\mathbb R^2$ uses at most three points, so this constructs every hull point. An infinite cutoff still has finite moments and causes no exception. This proves the theorem. $\square$

## A.5. Exact upper frontier and mean-quality optimization

**Theorem 5.1.** The upper boundary of the attainable region is the polygonal chain joining $(R_m,C_m)$ to $(R_{m+1},C_{m+1})$, with its limiting endpoint at infinity. Its slopes are nonincreasing, and are strictly decreasing whenever $f_{m+2}< f_{m+1}$.

**Proof.** Set $x=H_m$, $y=J_m$, and $\delta=2t^{m+1}$. The next point replaces $(x,y)$ by $(x+\delta,y+\delta f_{m+1})$. Direct subtraction of the two fractional expressions gives


$$
L_m:=\frac{C_{m+1}-C_m}{R_{m+1}-R_m}
=\frac{(t+pH_m)f_{m+1}-pJ_m}{t}.\tag{5.1}
$$


Using the same increment at the next step cancels the other terms and yields


$$
L_{m+1}-L_m=\frac{t+pH_{m+1}}{t}(f_{m+2}-f_{m+1})\le0.\tag{5.2}
$$


Thus the chain is concave and lies above every convex combination of its vertices. It is itself attainable by Theorem 4.1, proving the boundary assertion. $\square$

**Corollary 5.2.** Assume $f_k$ strictly decreases. If $F_{m+1}<\phi\le F_m$, the maximum admissible rate is the intersection of $C=\phi R$ with the $m$th frontier segment. Define


$$
A=R_m(F_m-\phi),\qquad B=R_{m+1}(\phi-F_{m+1}).
$$


When $A+B>0$, its time weight on cutoff $m$ is $\theta=B/(A+B)$ and


$$
R^*(\phi)=\theta R_m+(1-\theta)R_{m+1}.\tag{5.3}
$$


For $\phi\le F_\infty$, use cutoff infinity. For $\phi>f_0$, no policy in this non-idling model meets the requirement. At $\phi=F_m$ the fixed cutoff $m$ suffices. The time mixture has to be implemented using (4.2), not by confusing time weights with episode probabilities.

For merely nonincreasing quality the same geometric boundary statement holds, but plateaus may collapse adjacent segments and uniqueness is not claimed. A mean-quality optimum can always be obtained on one such segment. Deterministic schedules of episode types with limiting empirical proportions can also implement the same limit; private randomness is a convenient construction rather than a necessary resource.

## A.6. A sharp loss for one common stationary cutoff

Let $R_{\rm common}(\phi)$ be the best rate among fixed common cutoffs satisfying $F_m\ge\phi$. We use a supremum if the infinite endpoint is approached. Assume $f_k$ strictly decreases.

**Theorem 6.1.** For $\phi\in(F_\infty,f_0]$,


$$
1\le\frac{R^*(\phi)}{R_{\rm common}(\phi)}
\le C_3(p):=\frac{3-2p}{1+2p-2p^2}<3.\tag{6.1}
$$


For every fixed $p\in(0,1)$ and every such quality sequence,


$$
\sup_{\phi\in(F_\infty,f_0]}
\frac{R^*(\phi)}{R_{\rm common}(\phi)}=C_3(p).\tag{6.2}
$$


**Proof.** Between $F_m$ and $F_{m+1}$ the best fixed common cutoff is $m$, while $R^*$ is at most $R_{m+1}$. A direct calculation gives


$$
\frac{R_{m+1}}{R_m}
=1+\frac{2t^{m+2}}{H_m(t+pH_{m+1})}.\tag{6.3}
$$


The numerator decreases and each denominator factor increases with $m$. The maximum is at zero, where (6.3) equals $C_3(p)$. As $\phi$ decreases to $F_1$ from above, cutoff zero remains the best common fixed cutoff while the optimal mixture rate approaches $R_1$. This attains the supremum in (6.2), which need not be a maximum. Finally $C_3(p)<3$ for $0< p<1$, and $C_3(p)\to3$ as $p\downarrow0$. $\square$

This is not a separation from all deterministic policies. A deterministic controller may use different cutoffs for the two arrival directions or share cutoffs across episodes. Those larger baselines need separate analysis. Nor is it a threefold improvement in quantum channel capacity, arbitrary chain performance, or secure-key capacity.

## A.7. Sharp loss of all stationary directional cutoffs

The common-cutoff baseline is narrower than the full class of deterministic stationary keep/discard policies. Such a stationary policy is described, from a fresh single arrival, by its first discard age on each arm, hence by a directional pair $(m,n)\in\overline{\mathbb N}_0^2$. Decisions at ages after that first discard are unreachable and immaterial. This is still not the class of deterministic history-dependent policies.

Define


$$
h_{m,n}=1+\sum_{k=1}^m t^k+\sum_{k=1}^n t^k,\qquad
j_{m,n}=f_0+\sum_{k=1}^m t^kf_k+\sum_{k=1}^n t^kf_k.
$$


The episode vectors are the arithmetic mean of those for common cutoffs $m$ and $n$. Thus


$$
R_{m,n}=\frac{s p^2h_{m,n}}{t+ph_{m,n}},\quad
C_{m,n}=\frac{s p^2j_{m,n}}{t+ph_{m,n}},\quad
F_{m,n}=\frac{j_{m,n}}{h_{m,n}}.\tag{7.1}
$$


The normalized point is on the chord between the two common-cutoff points, with weights proportional to $D_m,D_n$, generally not equal weights. Let $R_{\rm directional}(\phi)$ denote the best admissible rate over all such pairs.

**Theorem 7.1.** Under strictly decreasing $f_k$, for fixed $0< p<1$,


$$
\sup_{0\le\phi\le f_0}
\frac{R^*(\phi)}{R_{\rm directional}(\phi)}
=C_2(p):=\frac{2-p}{1+p-p^2}<2.\tag{7.2}
$$


The supremum over $p$ is two. The ratio equals one for $\phi\le F_\infty$. These are sharp suprema and need not be attained at a threshold.

**Proof of the upper bound.** It suffices to use the feasible comparison subsequence


$$
E_{2m}=(m,m),\qquad E_{2m+1}=(m,m+1).
$$


Its effective $h$ values are $H_m$ and $H_m+t^{m+1}$, with successive increments $t^{m+1},t^{m+1}$. Rates increase, mean qualities strictly decrease, and every odd point lies on the corresponding frontier segment. For $r(h)=sp^2h/(t+ph)$,


$$
\frac{r(h+\delta)}{r(h)}
=1+\frac{t\delta}{h\{t+p(h+\delta)\}}.\tag{7.3}
$$


The increment on the right decreases with $h$ and increases with $\delta$. The successive rate ratios along the comparison sequence are therefore nonincreasing, and the first is $R_{0,1}/R_{0,0}=C_2(p)$. Given $F(E_j)\ge\phi>F(E_{j+1})$, the full deterministic optimum is at least $R(E_j)$, while the all-causal frontier rate is at most $R(E_{j+1})$. This proves the upper bound. The comparison sequence is only a subset, not a claimed complete optimizer list.

**Proof of sharpness.** Any nonzero pair $(m,n)$ includes at least the quality-weight block $f_0+tf_1$, of weight $1+t$. Every additional contribution has quality at most $f_1$, strictly below


$$
F_{0,1}=\frac{f_0+tf_1}{1+t}.
$$


Consequently $F_{m,n}\le F_{0,1}$ for every nonzero pair, including infinite cutoffs. Equality holds only at $(0,1),(1,0)$. Above $F_{0,1}$ the only admissible stationary directional pair is $(0,0)$. As $\phi$ tends to $F_{0,1}$ from above, the continuous causal frontier tends to $(R_{0,1},C_{0,1})$. The ratio tends to $C_2(p)$. Finally $C_2(p)\to2$ as $p\downarrow0$. $\square$

**Example 7.2 (exact achievable improvement).** Take $p=1/2$, $s=1$, $f_k=2^{-k}$, and $\phi=6/7$. Every stationary directional policy other than $(0,0)$ has quality at most $5/6$. Its best admissible rate is therefore $1/4$. At each episode start choose $(0,1)$ with probability $4/5$ and $(0,0)$ with probability $1/5$. The mean duration is $8/5$, mean successful count is $7/15$, and mean quality sum is $2/5$. Thus $R=7/24$, $F=6/7$, and the rate ratio is $7/6$. This lies on the first frontier segment. In particular the averaging is performed on episode vectors before dividing by time.

**Example 7.3 (nonadjacent pairs cannot be discarded).** Let $p=1/2$, $s=1$, $f_0=1$, $f_1=9/10$, and $f_k=(899/1000)2^{-(k-2)}$ for $k\ge2$. At $\phi=239/250$, the pair $(0,2)$ has $R=7/22$ and $F=957/1000$, so is feasible and faster than $(0,1)$, whose rate is $3/10$. The next comparison point $(1,1)$ has quality $19/20<\phi$, and all later comparison points have lower quality. Therefore retaining only $E_j$ would not solve the exact deterministic directional optimization. This does not affect Theorem 7.1, whose upper bound uses a feasible subset and whose sharpness compares with every pair.

## A.8. Heterogeneous links and finite-horizon attainability

We now allow $0< p_1,p_2<1$ and different bounded quality sequences $q_i(k)\in[0,1]$ for a successful output when link $i$ was stored and the missing link $j\ne i$ arrives at its $k$th attempt. Simultaneous arrivals have quality $q_0\in[0,1]$. Section 8 does not require monotonicity. The slot order and actions remain exactly those of Section 2. In particular, successful-partner rejection or replacement is still excluded. All output-quality marks may be taken deterministic; the arguments also work for random marks taking values in $[0,1]$ whose conditional means, given the complete admissible history and successful delivery, equal the specified $q_i(k)$ or $q_0$. Conditional on that complete history, the next link-generation trials must retain their stated independent Bernoulli laws.

Put $r_i=1-p_i$, $b=p_1p_2$, $a_1=p_1r_2$, and $a_2=p_2r_1$. For a directional cutoff pair $\mathbf n=(n_1,n_2)$ define one *excursion* to start with an empty double-attempt slot and end immediately before the next empty double-attempt slot. Unlike the episode of Section 3, this excursion can end with the first double failure. The change of regenerative unit affects neither rates nor policy semantics. Its duration, expected successful count and quality sum are


$$
L(\mathbf n)=1+\sum_{i=1}^2a_i\sum_{k=1}^{n_i}r_j^{k-1},\tag{8.1}
$$



$$
P(\mathbf n)=s\left[b+\sum_{i=1}^2a_i(1-r_j^{n_i})\right],\tag{8.2}
$$



$$
Z(\mathbf n)=s\left[bq_0+\sum_{i=1}^2a_ip_j\sum_{k=1}^{n_i}r_j^{k-1}q_i(k)\right].\tag{8.3}
$$


Here $j\ne i$ in each summand and $r_j^\infty=0$. Write $z(\mathbf n)=(P/L,Z/L)$ and


$$
\mathcal C=\operatorname{conv}\{z(\mathbf n):\mathbf n\in\overline{\mathbb N}_0^2\}.
$$


The formulas follow by counting the probability $a_i r_j^{k-1}$ of reaching attempt $k$ in an excursion. Also


$$
1\le L(\mathbf n)\le L_{\max}:=1+a_1/p_2+a_2/p_1.
$$


**Theorem 8.1 (finite-horizon outer inclusion).** Start the system empty. For every positive integer $T$ and every causal keep/discard policy,


$$
\left(\frac{\mathbb E A_T}{T},\frac{\mathbb E B_T}{T}\right)\in\mathcal C.\tag{8.4}
$$


Moreover $\mathcal C$ is compact, and each point of $\mathcal C$ is attained in both expected and almost-sure long-run averages by mixing at most three deterministic threshold pairs at excursion starts.

**Proof.** Let $e$ be the expected fraction of the first $T$ slots that execute an empty double attempt, including immediate discards followed by an empty attempt. Let $x_{i,k}$ be the expected fraction executing the $k$th missing-link attempt while holding $i$. Since the initial state is empty, the action inflows obey


$$
e+\sum_{i,k}x_{i,k}=1,\quad
0\le x_{i,1}\le a_i e,\quad
0\le x_{i,k+1}\le r_jx_{i,k}.\tag{8.5}
$$


These are inequalities because the policy can discard, and the horizon can end before an available continuation. They follow by conditional expectation of independent generation trials; no stationarity is assumed. They imply $e\ge1/L_{\max}>0$. The reward identities are


$$
R_T^e=s\left[be+\sum_{i,k}p_jx_{i,k}\right],\quad
C_T^e=s\left[bq_0e+\sum_{i,k}p_jq_i(k)x_{i,k}\right].\tag{8.6}
$$


Define survival numbers $u_i(k)=x_{i,k}/(a_i e r_j^{k-1})$. They decrease from at most one to a nonnegative limit. They therefore specify a random threshold $N_i$: its zero mass is $1-u_i(1)$, its mass at $n\ge1$ is $u_i(n)-u_i(n+1)$, and its infinity mass is $\lim_k u_i(k)$. Choose any joint distribution $\nu$ with these marginals. By nonnegative summation, (8.1)--(8.6) give


$$
\mathbb E_\nu L=1/e,\quad
\mathbb E_\nu P=R_T^e/e,\quad
\mathbb E_\nu Z=C_T^e/e.
$$


Thus the weights $\pi(\mathbf n)=e\nu(\mathbf n)L(\mathbf n)$ sum to one and represent $(R_T^e,C_T^e)$ as the barycenter of $z(\mathbf n)$. Geometric tails make $z$ continuous on the compact product of the one-point compactifications $\overline{\mathbb N}_0$. Its image is compact, and its convex hull in two dimensions is compact. This also justifies the countable barycenter inclusion without an omitted closure.

For achievability, represent a desired point by at most three points using planar Caratheodory. If their time weights are $\pi_\ell$, use excursion selection probabilities proportional to $\pi_\ell/L(\mathbf n_\ell)$. Excursion durations and the age-based conditional-mean rewards have uniformly bounded second moments, so the regenerative law applies to them. If actual random quality marks are used, subtract their conditional-mean marks slot by slot. The resulting bounded martingale differences have sum $o(T)$ almost surely. This transfers the same limit to actual quality rewards even when those marks are correlated across excursions. Bounded rewards then also give convergence of the expected rates. $\square$

**Corollary 8.2.** If the half-plane $C\ge\phi R$ intersects $\mathcal C$, the largest rate in that intersection is attained by a mixture of at most two deterministic directional thresholds. Indeed an optimizing point can be chosen on a supporting face of the compact planar convex set. The face is a point or a segment; its endpoints are extreme points of $\mathcal C$ and belong to the original compact threshold image. A line-segment or singleton body is covered by the same argument. This is a concrete specialization of classical constrained-control convexity, not a new general convexity principle.

## A.9. An explicit scalar equation and certificates for all histories

Assume now that each $q_i(k)$ is nonincreasing. For any $\lambda\in\mathbb R$ and $\mu\ge0$ define


$$
h(\lambda,\mu)=\max_{(R,C)\in\mathcal C}(\lambda R+\mu C).
$$


Allowing negative $\lambda$ is necessary. The Lagrangian for maximizing rate with $C\ge\phi R$ has normal $(1-\eta\phi,\eta)$, $\eta\ge0$. Looking only at nonnegative rate weights can miss high-quality operating points.

**Theorem 9.1 (single real root).** The number $h(\lambda,\mu)$ is the unique real zero of


$$
G(g)=sb(\lambda+\mu q_0)-g
+\sum_{i=1}^2a_i\sum_{k\ge1}r_j^{k-1}
\big[sp_j(\lambda+\mu q_i(k))-g\big]_+,\tag{9.1}
$$


where $[x]_+=\max(x,0)$. An optimal threshold on arm $i$ includes its positive marginal coefficients, may include tied zero coefficients, and stops before any negative coefficient. Zero and infinite thresholds are allowed.

**Proof.** Substitution of (8.1)--(8.3) gives


$$
\lambda P(\mathbf n)+\mu Z(\mathbf n)-gL(\mathbf n)
=sb(\lambda+\mu q_0)-g
+\sum_i a_i\sum_{k=1}^{n_i}r_j^{k-1}
\{sp_j(\lambda+\mu q_i(k))-g\}.
$$


Each brace sequence is nonincreasing. The largest prefix sum includes exactly the positive terms, up to optional zero terms. Maximizing separately over the two arms therefore gives (9.1). Equivalently, $G$ is the maximum of continuous affine functions of $g$ with slopes $-L(\mathbf n)\in[-L_{\max},-1]$. Geometric tails give continuity. For $g_2>g_1$,


$$
G(g_2)\le G(g_1)-(g_2-g_1).\tag{9.2}
$$


It tends to positive infinity as $g\to-\infty$ and negative infinity as $g\to+\infty$. Its unique zero is precisely the maximum reward/time ratio, by the compactness and positivity of $L$. $\square$

**Negative-root check.** With $\mu=0$ and $\lambda<0$, the optimum is threshold $(0,0)$ and $h=\lambda s b<0$. Every arm coefficient is then $\lambda s(p_j-b)<0$. A routine that clips the root to zero, or silently adds idle time, would be solving a different control problem.

For a stored state whose next missing-link attempt would be $k$, set


$$
V_E=0,\qquad
V_i(k)=\sum_{m=k}^{\infty}r_j^{m-k}
\big[sp_j(\lambda+\mu q_i(m))-h\big]_+.\tag{9.3}
$$


The potentials are nonnegative and uniformly bounded. Nonincreasing marginals imply


$$
V_i(k)=\max\{0,sp_j(\lambda+\mu q_i(k))-h+r_jV_i(k+1)\},\tag{9.4}
$$


and the root equation says


$$
sb(\lambda+\mu q_0)+a_1V_1(1)+a_2V_2(1)=h.\tag{9.5}
$$


**Theorem 9.2 (every finite horizon).** For every causal policy, every initial state $x$, and every integer $T\ge1$,


$$
\mathbb E[\lambda A_T+\mu B_T]
\le hT+V(x)-\mathbb E V(X_T)
\le hT+V(x).\tag{9.6}
$$


**Proof.** In an empty slot (9.5) gives equality for expected scalar reward plus next potential. In a stored state a discard executes the empty action, whose expected scalar reward plus next potential is $h\le h+V_i(k)$. Keeping satisfies the same inequality by (9.4). Condition on the actual full history before each decision and sum these one-slot inequalities. Potentials telescope. No Markov or stationary restriction on the controller is used. $\square$

This also supplies an explicit concentration certificate. Put $M=|\lambda|+\mu$, $V_{\max}=\sup_x V(x)$, and $B=2(M+V_{\max})$. For $B>0$, bounded martingale differences applied to scalar reward plus next potential give, for $0<\delta<1$,


$$
\Pr\!\left\{\lambda A_T+\mu B_T>
hT+V(x)+B\sqrt{2T\log(1/\delta)}\right\}\le\delta.\tag{9.7}
$$


Here $B_T$ is the accumulated quality defined in Section 2, whereas the constant $B$ is only a deviation bound. To see the bounded increment, conditional scalar reward lies in $[-M,M]$ and next potential in $[0,V_{\max}]$. Its centered difference is bounded in absolute value by $2M+V_{\max}\le B$. The Bellman drift is nonpositive, so the usual exponential-supermartingale argument yields (9.7). When $B=0$ the assertion is deterministic. This is a conservative finite-time bound, not a claim that its constant is sharp.

**Almost-sure extension in every direction.** For $\mu<0$, replace the positive-part sum in (9.1) by the supremum of the actual weighted prefix sums. Define $V_i(k)$ analogously as the supremum, over all remaining stopping ages including immediate discard, of the remaining discounted prefix. The marginals are bounded and geometrically weighted, so this potential is bounded and nonnegative and satisfies the same Bellman maximum equation. The unique-root proof uses $1\le L\le L_{\max}$ unchanged. For each real normal, the martingale strong law in (9.6) yields an almost-sure limsup bounded by its support value. Taking a countable intersection over rational normals, then using separation and bounded empirical rates, proves that every empirical subsequential limit lies in $\mathcal C$. An arbitrary controller need not have one limiting rate; oscillating policies are not excluded or falsely declared convergent.

## A.10. Certified truncation and diagnostic boundaries

Let $h_K$ be the root of (9.1) with ages restricted to $1,\ldots,K$. It is the optimum over thresholds at most $K$, so $h_K\le h$. The omitted nonnegative tail at $h_K$ is bounded, by monotonicity of each quality sequence, by


$$
\varepsilon_K=
\sum_i\frac{a_i r_j^K}{p_j}
\big[sp_j(\lambda+\mu q_i(K+1))-h_K\big]_+.\tag{10.1}
$$


Equation (9.2) now implies


$$
0\le h-h_K\le\varepsilon_K.\tag{10.2}
$$


Thus finite truncation can be certified rather than silently equated with the infinite-age theorem. If only the first $K$ qualities are known, the larger $q_i(K)$ may replace $q_i(K+1)$ when $K\ge1$. A floating-point calculation of $h_K$ must separately include its root-finding error before being used as a rigorous numerical certificate.

The monotonicity assumption is essential for the positive-part simplification, though not for Theorem 8.1. For example, with a missing-link probability $1/2$, scalar reward equal to quality, and trial quality sequence $0,1,0,0,\ldots$, take $g=1/5$. The first two marginal coefficients are $-1/5,3/10$, discounted by $1,1/2$. Every nonempty prefix through the second attempt has nonpositive sum, whereas summing positive terms alone gives $3/20$. The controller cannot take the profitable later attempt without reaching it through the unprofitable first one. The exact prefix formula handles this; (9.1) does not apply to that nonmonotone sequence.

The point $(0,0)$ is not adjoined to $\mathcal C$. The model has no idle action and keeps generating fresh simultaneous successes with positive frequency. If idle or output filtering is introduced, support values and attainable sets must be changed. The bounds are also conditional on fixed full-history conditional generation laws and quality means; merely knowing unconditional averages in a learnable correlated environment is insufficient.

## Exact example data

For $p=1/2$, $s=1$, $f_k=2^{-k}$:

| Directional cutoff | Delivery rate | Quality flux | Mean quality |
| --- | --- | --- | --- |
| $(0,0)$ | $1/4$ | $1/4$ | $1$ |
| $(0,1)$ | $3/10$ | $1/4$ | $5/6$ |
| $(1,1)$ | $1/3$ | $1/4$ | $3/4$ |
| The mixture in Example 7.2 | $7/24$ | $1/4$ | $6/7$ |

These numbers concern the quality parameter $f$. If it denotes the Werner parameter, the corresponding Bell fidelity is $(1+3f)/4$; the threshold $f=6/7$ corresponds to Bell fidelity $25/28$. The waiting ages are dimensionless slot counts.


# Appendix B. Exact calibration for exponential phase-Bell rewards

This appendix calibrates the action-completeness theorem on a familiar, explicitly specified reward. Let


$$
Q(x)=1-h_2\!\left(\frac{1+e^{-x}}2\right),\qquad x\ge0,
$$


where $h_2$ is binary entropy in bits and $0\log0=0$. For the phase-Bell state


$$
\rho(u)=\frac12\bigl(|00\rangle\langle00|+|11\rangle\langle11|+u|00\rangle\langle11|+u|11\rangle\langle00|\bigr),
$$


the known hashing reward and exact distillable entanglement are $1-h_2((1+u)/2)$ [R01,DW05,C11]. The phase factors multiply under ideal corrected Bell swapping [KSS23,GCT25]. With independent exponential storage dephasing and effective coherence time $\tau$ per elementary link, the reward at ages $(a,b)$ is $Q((a+b)/\tau)$. Here $\tau$ is the coherence time of the whole stored elementary-link state, not automatically the single-qubit $T_2$ of either constituent. The mathematical figure of merit optimized below is the long-run sum of these age-resolved hashing rewards per generation slot. We do not assume that every nonstationary output stream has a well-defined distillation rate or infer a finite-key security statement from that sum. For the finite-cutoff optimizing policies the output ages have finitely many values, and independent fresh phase errors permit ordinary age-class hashing with ideal output storage.

For homogeneous $0< p<1$, fixed independent swap success $s>0$, let $H(p,\tau)$ be the optimum of this reward functional over the complete expanded action class. Theorem M applies. Put $r=1-p$ and $\alpha=p\tau$.

**Theorem E1 (exact root and continuum error).** There is a unique $z_d\in(0,1)$ satisfying


$$
z_d=p+2p\sum_{k\ge1}r^k[Q(k/\tau)-z_d]_+,
$$


and $H(p,\tau)=spz_d$. An optimal common cutoff includes exactly the positive marginals $Q(k/\tau)>z_d$, with a possible tied zero marginal. Its integer boundary differs by at most one from $\tau Q^{-1}(z_d)$.

For every $\alpha>0$, define $z(\alpha)$ as the unique solution in $(0,2/3)$ of


$$
z=2\alpha\int_0^\infty e^{-\alpha x}[Q(x)-z]_+\,dx.
$$


Then for $0< p\le1/2$ and every $\tau>0$,


$$
z(\alpha)-3p\le z_d\le z(\alpha)+p. \tag{E1}
$$


**Proof.** Substitute $q_0=1$, $q_i(k)=Q(k/\tau)$ and $h=spz_d$ into (M1). After division by $sp$ its root equation is exactly the one displayed. $Q$ is continuous, strictly decreasing from one to zero, so the positive marginals form a finite prefix, and rounding gives the cutoff assertion. This is an assertion about $z_d$, not directly about $z(\alpha)$.

For the integral root, the right side minus $z$ is continuous and strictly decreasing with decrease at least the increment in $z$. At zero it is positive; at $2/3$ it is strictly less than $2(1-2/3)-2/3=0$, because $Q(x)<1$ for $x>0$. This proves existence and uniqueness. Write $\beta=-\tau\log(1-p)\ge\alpha$. For $z\in[0,1]$, the function $f_z(x)=e^{-\beta x}[Q(x)-z]_+$ is nonnegative and decreasing. Its right Riemann sum obeys


$$
0\le 2\alpha\int_0^\infty f_z(x)\,dx-2p\sum_{k\ge1}f_z(k/\tau)\le2p(1-z).
$$


The change from exponent $\beta$ to $\alpha$ contributes an additional nonnegative error bounded by


$$
2\alpha\int_0^\infty(e^{-\alpha x}-e^{-\beta x})\,dx
=2(1-\alpha/\beta)\le2p.
$$


The last step follows from $-\log(1-p)\le p/(1-p)$. Thus, if $F_d,F_\alpha$ denote the two root functions, $-3p\le F_d(z)-F_\alpha(z)\le p$. Both functions decrease at rate at least one. Evaluating at either root proves (E1). $\square$

Let $c=1/(2\log2)$ and define


$$
I=1-\frac{\pi^2}{24\log2},\qquad
J=I-\frac{\zeta(3)}{8\log2}.
$$


All logarithms other than the explicitly base-two entropy are natural. The Euler constant is denoted by $\gamma_{\mathrm E}$.

**Theorem E2 (sharp short-memory scaling function).** As $\alpha\downarrow0$,


$$
\begin{aligned}
z(\alpha)={}&2I\alpha-2I\alpha^2\log(1/\alpha)\\
&-\{2J+2I\log[c/(2I)]+2I\}\alpha^2
+O\!\left(\alpha^3\log^2(1/\alpha)\right),
\end{aligned} \tag{E2}
$$


and


$$
Q^{-1}(z(\alpha))
=\tfrac12\log(1/\alpha)+\tfrac12\log[c/(2I)]
+O(\alpha\log(1/\alpha)). \tag{E3}
$$


**Proof.** Expanding the even entropy series gives


$$
Q(x)=\frac1{\log2}\sum_{n\ge1}\frac{e^{-2nx}}{2n(2n-1)}.
$$


Nonnegative summation justifies integration term by term, including at the endpoint. The partial-fraction identities


$$
\frac1{u^2(u-1)}=\frac1{u-1}-\frac1u-\frac1{u^2},\qquad
\frac1{u^3(u-1)}=\frac1{u-1}-\frac1u-\frac1{u^2}-\frac1{u^3}
$$


at $u=2n$ imply $\int Q=I$ and $\int xQ=J$ using the alternating harmonic sum $\log2$, $\sum(2n)^{-2}=\pi^2/24$ and $\sum(2n)^{-3}=\zeta(3)/8$. The same series gives $Q(x)=ce^{-2x}+O(e^{-4x})$ as $x\to\infty$, and every polynomially weighted integral of $Q$ is finite.

Write $z=z(\alpha)$ and $x_*=Q^{-1}(z)$. The defining equation gives $z\le2I\alpha$, so $z\to0$. Dominated convergence in $z/(2\alpha)=\int e^{-\alpha x}[Q(x)-z]_+dx$ then gives $z/(2I\alpha)\to1$. The tail estimate and inversion of the last asymptotic yield


$$
x_* =\tfrac12\log(c/z)+O(z),\qquad
\int_{x_*}^\infty Q(t)dt=z/2+O(z^2).
$$


For $t\ge0$, $|e^{-\alpha t}-1+\alpha t|\le\alpha^2t^2/2$. Expanding on $[0,x_*]$, then restoring the $Q$ tails, gives


$$
\int_0^{x_*}e^{-\alpha t}(Q(t)-z)dt
=I-zx_*-z/2-\alpha J
+O(z^2+\alpha z x_*^2+\alpha^2). \tag{E4}
$$


For example, the omitted $Q$ first-moment tail is $O(z(x_*+1))$, and its contribution is absorbed in $O(\alpha z x_*^2)$ for large $x_*$. The exponential remainder involving $z$ is bounded by the corresponding integral of $Q$ because $0\le Q-z\le Q$ on the retained interval. These bounds justify the remainder without a uniform Taylor expansion on an unbounded interval.

The root equation and (E4) first imply $z=2I\alpha+O(\alpha^2\log(1/\alpha))$. Substituting $x_*=(\log(c/z))/2+O(z)$ into the root equation gives


$$
z=2I\alpha-\alpha z\log(c/z)-\alpha z-2J\alpha^2
+O(\alpha^3\log^2(1/\alpha)).
$$


The derivative of $z\log(c/z)$ is $O(\log(1/\alpha))$ near $2I\alpha$, so replacing $z$ by its first approximation inside the last two terms changes only the displayed remainder. This gives (E2), and inversion gives (E3). $\square$

**Theorem E3 (long-memory deficit).** As $\alpha\to\infty$,


$$
z(\alpha)=\frac23-\frac{\log(2\alpha)+\gamma_{\mathrm E}}
{3\alpha\log2}+O\!\left(\frac{\log\alpha}{\alpha^2}\right). \tag{E5}
$$


Moreover $Q^{-1}(z(\alpha))\to x_\infty$, where $Q(x_\infty)=2/3$ and $x_\infty>0$.

**Proof.** Substitute $y=\alpha x$ in the root equation. Every convergent subsequence of the bounded roots must satisfy $z=2(1-z)$ by dominated convergence, so $z\to2/3$. Hence $x_*$ tends to the positive inverse point and is bounded below away from zero. Extending the integral of $Q-z$ beyond $x_*$ costs at most a constant times $e^{-c_0\alpha}$ for some $c_0>0$. Consequently


$$
3z=2-2\mathbb E[1-Q(Y/\alpha)]+O(e^{-c_0\alpha}),\qquad Y\sim\mathrm{Exp}(1).
$$


For $t\downarrow0$, elementary entropy expansion gives


$$
1-Q(t)=\frac{t}{2\log2}\{\log(2/t)+1\}+O(t^2\log(1/t)).
$$


Split the $Y$ integral at a fixed small multiple of $\alpha$. The tail is exponentially small. On the remaining part the remainder has expectation $O((\log\alpha)/\alpha^2)$; the bounded interval away from zero can be absorbed into the same bound. Using $\mathbb EY=1$ and $\mathbb E(Y\log Y)=1-\gamma_{\mathrm E}$ gives


$$
\mathbb E[1-Q(Y/\alpha)]
=\frac{\log(2\alpha)+\gamma_{\mathrm E}}{2\alpha\log2}
+O((\log\alpha)/\alpha^2),
$$


and proves (E5). $\square$

**Limit-order qualifications.** Equations (E2)--(E5) concern the continuum root. The finite-$p$ translation always carries the additive $O(p)$ of (E1) in $H/(sp)$. Thus $H\sim2sIp^2\tau$ follows when $p\to0$, $\tau\to\infty$, and $p\tau\to0$; it is not asserted for fixed $\tau$. Preserving the small-$\alpha$ second-order constant requires $p=o(\alpha^2)$, while preserving its stated remainder is justified, for example, by $p=O(\alpha^3\log^2(1/\alpha))$. For the large-$\alpha$ constant correction it suffices that $p=o(1/\alpha)$; retaining the displayed remainder needs $p=O((\log\alpha)/\alpha^2)$ under this error bound. At fixed $p$ and $\tau\to\infty$, the discrete root tends instead to $(2-p)/(3-2p)$. The one-slot rounding claim concerns the discrete inverse threshold and does not remove these limiting restrictions.

The numerical constants $I\approx0.4067154447921873$, $J\approx0.1899402531603508$, and $x_\infty\approx0.1312265538443430$ are diagnostics for the formulas. Their decimal values are not premises of any proof.


# References

[G26] J. Grimbergen, S. Haldar, Á. G. Iñesta and S. Wehner. *Probabilistic Cutoffs in Homogeneous Quantum Repeater Chains*. arXiv:2602.14738v1 (2026), Sections II--III and Appendix B. [Source](https://arxiv.org/html/2602.14738v1).

[K22] S. Khatri. *On the design and analysis of near-term quantum network protocols using Markov decision processes*. AVS Quantum Science **4**, 030501 (2022), Section V and Appendix A. DOI: 10.1116/5.0084653. [Source](https://arxiv.org/html/2207.03403v2).

[S22] E. Shchukin and P. van Loock. *Optimal Entanglement Swapping in Quantum Repeaters*. Physical Review Letters **128**, 150502 (2022). DOI: 10.1103/PhysRevLett.128.150502. [Source](https://doi.org/10.1103/PhysRevLett.128.150502).

[KSS23] L. Kamin, E. Shchukin, F. Schmidt and P. van Loock. *Exact rate analysis for quantum repeaters with imperfect memories and entanglement swapping as soon as possible*. Physical Review Research **5**, 023086 (2023), Section II.2, Eqs. (10)--(12), for the phase-noise model, and Eqs. (42)--(45), for the waiting/dephasing generating functions. DOI: 10.1103/PhysRevResearch.5.023086. [Source](https://arxiv.org/html/2203.10318v1).

[GCT25] K. Goodenough, T. Coopmans and D. Towsley. *On noise in swap-asap repeater chains: exact analytics, distributions and tight approximations*. Quantum **9**, 1744 (2025), Sections 2.2 and 5.2. DOI: 10.22331/q-2025-05-15-1744. [Source](https://quantum-journal.org/papers/q-2025-05-15-1744/).

[I23] Á. G. Iñesta, G. Vardoyan, L. Scavuzzo and S. Wehner. *Optimal entanglement distribution policies in homogeneous repeater chains with cutoffs*. npj Quantum Information **9**, 46 (2023). DOI: 10.1038/s41534-023-00713-9. [Source](https://doi.org/10.1038/s41534-023-00713-9).

[R01] E. M. Rains. *A semidefinite program for distillable entanglement*. IEEE Transactions on Information Theory **47**(7), 2921--2933 (2001), Theorem 6.2. DOI: 10.1109/18.959270. [Source](https://arxiv.org/abs/quant-ph/0008047).

[DW05] I. Devetak and A. Winter. *Distillation of secret key and entanglement from quantum states*. Proceedings of the Royal Society A **461**, 207--235 (2005), Theorem 10. DOI: 10.1098/rspa.2004.1372. [Source](https://arxiv.org/abs/quant-ph/0306078).

[C11] M. F. Cornelio, M. C. de Oliveira and F. F. Fanchini. *Entanglement irreversibility from quantum discord and quantum deficit*. Physical Review Letters **107**, 020502 (2011), supplementary Theorem 2 and Eq. (18). DOI: 10.1103/PhysRevLett.107.020502. [Source](https://arxiv.org/abs/1007.0228).

[B07] B. Bellomo, R. Lo Franco and G. Compagno. *Non-Markovian Effects on the Dynamics of Entanglement*. Physical Review Letters **99**, 160502 (2007). DOI: 10.1103/PhysRevLett.99.160502. [Source](https://doi.org/10.1103/PhysRevLett.99.160502).

[B14] B. Bylicka, D. Chruściński and S. Maniscalco. *Non-Markovianity and reservoir memory of quantum channels: a quantum information theory perspective*. Scientific Reports **4**, 5720 (2014). DOI: 10.1038/srep05720. [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4104480/).

[O15] A. Orieux et al. *Experimental on-demand recovery of entanglement by local operations within non-Markovian dynamics*. Scientific Reports **5**, 8575 (2015). DOI: 10.1038/srep08575. [Source](https://doi.org/10.1038/srep08575).

[N16] A. Nourmandipour and M. K. Tavassoly. *Entanglement swapping between dissipative systems*. Physical Review A **94**, 022339 (2016). DOI: 10.1103/PhysRevA.94.022339. [Source](https://arxiv.org/abs/1607.07960).

[P18] F. A. Pollock et al. *Operational Markov condition for quantum processes*. Physical Review Letters **120**, 040405 (2018). DOI: 10.1103/PhysRevLett.120.040405. [Source](https://doi.org/10.1103/PhysRevLett.120.040405).

[M26H] Van Sy Mai, Richard J. La, Abdella Battou. *Optimal Holding Times for Entanglement Swapping*. arXiv preprint 2611.06823 (2026). [Primary source](https://arxiv.org/abs/2611.06823).

[M26C] Van Sy Mai, Richard J. La, Abdella Battou, Abderrahim Amlou, Cory Nunn. *On the Swapping Capacity of a Quantum Repeater*. arXiv preprint 2608.11429 (2026). [Primary source](https://arxiv.org/abs/2608.11429).

[C26D] Siddharth Chander, Xinan Chen, Allen Zang. *Entanglement Distillation and Swapping Scheduling in Quantum Repeaters with Noisy Memories*. arXiv preprint 2607.24557v1 (2026). [Primary source](https://arxiv.org/html/2607.24557v1).

[H26DT] Muhammad Waqas Haseeb. *Model-Uncertainty-Aware Digital Twins for Non-Markovian Quantum Repeater Memories*. arXiv preprint 2610.34506 (2026). [Primary source](https://arxiv.org/abs/2610.34506).

[BL57] P. Bocchieri, A. Loinger. *Quantum Recurrence Theorem*. Physical Review 107, 337 (1957). DOI: 10.1103/PhysRev.107.337. [Primary source](https://journals.aps.org/pr/abstract/10.1103/PhysRev.107.337).

[SF12] Anthony J. Short, Terence C. Farrelly. *Quantum equilibration in finite time*. New Journal of Physics 14, 013063 (2012). DOI: 10.1088/1367-2630/14/1/013063. [Primary source](https://arxiv.org/html/1110.5759v1).

[E17] Paul Erker, Mark T. Mitchison, Ralph Silva, Mischa P. Woods, Nicolas Brunner, Marcus Huber. *Autonomous Quantum Clocks: Does Thermodynamics Limit Our Ability to Measure Time?*. Physical Review X 7, 031022 (2017). DOI: 10.1103/PhysRevX.7.031022. [Primary source](https://arxiv.org/pdf/1609.06704).

[GPS04] T. Gorin, T. Prosen, T. H. Seligman, W. T. Strunz. *Connection between decoherence and fidelity decay in echo dynamics*. Physical Review A 70, 042105 (2004). DOI: 10.1103/PhysRevA.70.042105. [Primary source](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.70.042105).

[DLH09] J. Dajka, J. Łuczka, P. Hänggi. *Entanglement swapping in presence of dephasing*. Physica Status Solidi B 246(5), 936–940 (2009). DOI: 10.1002/pssb.200881551. [Primary source](https://www.physik.uni-augsburg.de/theo1/hanggi/Papers/525.pdf).

[YGN23] Mei Yu, Otfried Gühne, Stefan Nimmrichter. *Exact entanglement dynamics of two spins in finite baths*. Physical Review A 108, 022415 (2023). DOI: 10.1103/PhysRevA.108.022415. [Primary source](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.108.022415).
