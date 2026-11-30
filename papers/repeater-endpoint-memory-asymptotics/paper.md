# Resource and quality frontiers for endpoint memories in quantum repeater chains

Optimal precommitted launches, absolute output laws, and general relative certificates

# Abstract

Endpoint storage couples the noise in a quantum repeater chain to the largest
of its link preparation times. We determine an exact asymptotic resource and
quality frontier in a specified parallel-attempt, instantaneous-swap,
pure-phase-noise model. Each link receives a positive integer number of
installed attempt modes, with a total budget shared by all links. All
nonnegative integer launch times fixed before the cycle are allowed. For
every fixed nondecreasing bounded reward of the final coherence that
vanishes continuously at zero, the optimal reward per elapsed slot is,
up to a term tending to zero, a two-curve Poisson envelope. Balanced banks
and one of four simple endpoint launch schedules attain it. The upper bound
covers arbitrary heterogeneous banks and unbounded launch profiles, and
retains the integer-resource lattice rather than imposing a continuous
resource relaxation.

For a fixed fidelity threshold, the reward counts completed pairs meeting
that threshold individually, conditional on their readiness records. The
frontier becomes two finite Poisson sums, with a unique timing transition
whenever delaying an endpoint enlarges the accepted failure-count range.
Exact rational finite certificates show a greater-than-sixfold increase
over simultaneous launch at a 90% per-accepted-pair fidelity requirement in
two parameterized chain instances with identical installed budgets.
These examples compare the displayed schedules; they do not assert exact
finite global optimality.

Two additional developments address distinct analytical obstacles. First,
we give absolute-output laws with explicit errors for reversible correlated
readiness, including negative spectrum, and all asymptotic regimes of a
varying geometric failure probability. Second, for a nonnegative reversible
finite-band transfer kernel with a supplied verified absolute spectral gap,
we construct relative certificates without a closed Perron eigenfunction.
For fixed rational model parameters the cutoff and the compressed-output
bit cost are polynomial in $\log(N+1)$ and $\log(1/\varepsilon)$.
The gap itself is an input, not something a finite Rayleigh witness alone
can certify. Complete earlier iid and specified birth-death results are
retained as a separate part with their proofs.

The launch optimum is over precommitted schedules, and the fidelity
statement concerns the specified noise channel. Adaptive starts, cutoffs,
probabilistic swaps, purification, coding, propagation delays, and key
capacity are outside that optimization theorem. No external peer review or
worldwide priority is asserted.

# 1. The question and the answer

Suppose a chain has many independently attempted elementary links. A
successful link waits for neighboring successes and, at the two ends, for
the whole chain to be ready. Increasing parallel attempts makes late
successes rarer, but uses installed hardware. Starting an endpoint later
can reduce its storage exposure, while increasing the cycle time and
possibly adding storage inside the chain. The optimization problem must
account for both effects and compare the same resource budget.

Write $q_0\in(0,1)$ for a single-mode failure probability and let link
$i$ receive $m_i\ge1$ integer modes. Its per-slot failure probability
is $q_i=q_0^{m_i}$. A launch offset $d_i\in\mathbb N_0$ is fixed in
advance, with $\min_i d_i=0$. With independent geometric waits
$\Pr(Y_i=k)=(1-q_i)q_i^k$, set

$$
X_i=d_i+Y_i,\quad M=\max_iX_i,\quad
 V=\sum_{i=1}^{n-1}|X_i-X_{i+1}|,\quad C=1+M.
$$

The actual first possible success slot is one, so a cycle with all links
immediately ready lasts one slot. For fixed $0\lt a\lt 1$, $0\le l,r\le1$,
the retained coherence is

$$
W=a^Vl^{M-X_1}r^{M-X_n},
$$

using $0^0=1$ at a zero-retention endpoint. Conditional on the readiness
record, the delivered Bell state has fidelity $(1+W)/2$. Independent
restarting cycles give the reward rate $\mathbb Eg(W)/\mathbb EC$, not
the expectation of the per-cycle ratio.

If the installed budget is $B$, put $k=\lfloor B/n\rfloor$,
$s=B-nk$, and

$$
\theta_n=(n-s)q_0^k+s q_0^{k+1}.
$$

This is the smallest possible sum of link failure probabilities. It is
attained by banks whose sizes differ by at most one. For a Poisson random
variable $K$ with mean $\theta_n$, define

$$
t=lr,\quad m_*=\max\{a^2,ar,al\},\qquad
 w_0(0)=1,\quad w_0(j)=t a^{2j}\ (j\ge1).
$$

The central result is

$$
\sup_{\sum m_i\le B_n,\ \boldsymbol d}
 \frac{\mathbb Eg(W)}{\mathbb EC}
 =\max\left\{
 \frac{\mathbb Eg(w_0(K))}{2-e^{-\theta_n}},
 \frac{\mathbb Eg(m_*a^{2K})}{2}
 \right\}+o(1).
$$

This holds for each fixed nondecreasing $g:[0,1]\to[0,1]$ with
$g(0)=0$, right continuity at zero, and $g(1)>0$. In particular,
positive jumps, including fixed quality thresholds, are allowed. The
convergence is uniform on every compact positive range of $\theta_n$,
and the theorem also handles $\theta_n\to0$ or infinity. The budget
sequence need not have a convergent lattice phase.

The simultaneous schedule realizes the first curve. Launching only the
left endpoint, only the right endpoint, or both endpoints one slot late
gives coefficients $ar,al,a^2$, respectively; the largest realizes the
second curve. These four schedules suffice in the stated limit even
though the competing banks can be very uneven and the competing offsets
can grow without bound. The proof does not discard such competitors by
assumption.

# 2. A finite high-quality decision

Choose a single-mode failure probability $q_0=1/2$, internal retention
$a=49/50$, endpoint retentions $l=1/5$, $r=99/100$, and acceptance
threshold $W\ge4/5$. Every accepted pair then has conditional Bell
fidelity at least $9/10$ in this model. These parameters describe an
asymmetric endpoint-memory regime, not a claim of calibrated hardware.

For $n=4096$, give each link 11 installed modes. Then $q=1/2048$,
$nq=2$, and the total budget is 45,056 modes. An exact binomial
good-event certificate and a rational duration bound give the following
outward-widened intervals, in qualified pairs per time slot.

| Predetermined launch | Qualified delivery rate, 4096 links | Qualified delivery rate, 65536 links |
| --- | ---: | ---: |
| All links together | [0.07093272, 0.07411185] | [0.07247593, 0.07267471] |
| Left endpoint one slot late | [0.47164110, 0.47528836] | [0.47354637, 0.47377445] |
| Right endpoint one slot late | [0, 0.00170845] | [0, 0.00010681] |
| Both endpoints one slot late | [0.47128222, 0.47541645] | [0.47352389, 0.47378248] |

For the 65,536-link instance each of the 65,536 links
has 15 modes, so $q=1/32768$, $nq=2$, and the budget is 983,040.
Within each column all four schedules use the same installed modes,
including the modes left idle before an endpoint launch. In both cases the
certified lower bound for left delay exceeds six times the certified upper
bound for simultaneous launch. The intervals for left and double delay
overlap; no finite winner between those two is certified here.

The transparent reason for the difference is the accepted failure count.
For simultaneous launch only the Poisson count $K=0$ meets the threshold.
For the best delayed schedule, $K=0,1,2,3,4$ meet it. At mean two, the
limiting rates are therefore $e^{-2}/(2-e^{-2})$ and
$e^{-2}\sum_{j=0}^4 2^j/j!/2$. The finite statements above are established
without replacing the binomial distribution by this limit.

The numerical record is `results/QUALITY_CERTIFICATES.json`, reproduced by
`code/verify_quality.py`. A separate directed matrix certificate in
`results/SCHEDULE_CERTIFICATES.json` evaluates the linear coherence reward
for 24 finite chain/schedule combinations. The finite full-class upper
bounds in S19 and Q16 can be conservative; a small gap to their global upper
bound is not claimed for these examples.

# 3. Position relative to prior work

Goodenough, Coopmans and Towsley [GCT25] already display the retained-endpoint
maximum penalty before omitting it from their main exact generating-function
analysis. The physical maximum term is inherited. Brand, Coopmans and
Elkouss [BCE20] already provide efficient waiting-time and fidelity
algorithms. Finite-state recursion and truncation by themselves are not new
contributions of this work.

Kamin et al. [KSSV23] analyze finite memories, parallel attempts, several
initial distribution orders, and whether endpoints are measured immediately
or stored. Their success-triggered endpoint starts differ from starts fixed
before the cycle. The present theorem does not solve their broader
adaptive protocol questions or key-rate conjectures. Its assertion is an
exact long-chain optimum over the complete stated static class, including
heterogeneous integer mode allocation. The identity
$q=q_0^m$ and the algebraic consequence of a logarithmic per-link mode
scale are standard and are not counted as separate novel mechanisms.

Shchukin and van Loock [SV22] optimize waiting times in a probabilistic-swap
model by Markov decision methods. Collins et al. [CJK07] investigate
multiplexing to overcome finite-memory constraints with a different nested
architecture. Neither architecture is asserted to be contained by the
instantaneous deterministic-swap model here. They provide direct precedents
for optimal protocol questions and memory-resource tradeoffs. The relevant
distinction is the explicit all-static-allocation quality frontier under
the exact random-wait endpoint functional, rather than the generic ideas
of optimization, multiplexing, or later launching.

Liu, Marano and Win [LMW24] establish fidelity-constrained resource
performance with negligible memory decoherence in their model. Recent
work on general monotone rate/fidelity objectives [BMTV26] and on dynamic
programming for fidelity thresholds [YFRG25] shows that nonlinear utility
and a quality constraint are also established objectives. The closest
inspected formulations use sequential latency composition or stated
waiting/noise approximations and do not give the exact random-wait
static-bank-and-launch frontier proved here. This comparison is bounded
by the precise access scopes in the source register; it is not a claim
that all possible related formulations have been excluded.

The general certificate in Part IV uses classical spectral-projector
locality and finite-propagation ideas, compared with Benzi, Boito and
Razouk [BBR13]. Exponential decay of a gapped projector is not claimed as
a new phenomenon. The added conclusion is a positive, maximum-penalized
infinite-path relative certificate with a computed normalization,
controlled negative-spectrum contribution, a non-exponential lower
prefactor, and explicit fixed-model compressed arithmetic complexity.
The gap premise remains externally verified. The prior two solvable
models and their classical spectral antecedents are separately retained
in Part V.

# 4. Proof map and precise boundaries

The main optimization proof has four steps. On an explicitly described good
event, isolated one-slot failures give an exact path coherence formula.
Large total launch variation is excluded by a uniform exponential bound.
A disjoint-edge matching argument excludes allocations with a large total
failure mass. Finally, any permanently weak links are conditioned on:
their realized waits become deterministic offsets, and a bound uniform
over all such offsets controls the conditional reward divided by the
original conditional mean duration. This step rules out a hidden
advantage from exceptional weak links. Integer balancing then identifies
the sharp scalar resource coordinate.

For a general reward, the good-event identity is combined with a
total-variation Poisson coupling. This works even at a discontinuous
quality threshold, because it compares exact discrete values rather than
using a continuity argument on $g$. The acceptance cutoff reduces the
frontier to two Poisson cumulative probabilities. A positive-coefficient
polynomial ratio proves that a nontrivial timing switch is unique.

Part III treats absolute output for fixed-law correlated fields and for
geometric triangular arrays. These are simultaneous-start mathematical
laws, not the resource-and-schedule optimization of Parts I--II. The
correlated laws use a specified stationary readiness model; they do not
supply a free physical generator for that field. A near-critical
birth-death counterexample shows why fixed-law estimates cannot be applied
uniformly to arbitrary varying correlations.

Part IV permits a noncompact reversible transfer kernel of finite
bandwidth, but assumes an isolated positive Perron eigenvalue with a
verified absolute gap. A finite witness separates that eigenvalue from
the supplied remainder bound. The witness alone cannot verify the gap:
an unseen distant sticky state may create an additional high eigenvalue
while leaving any inspected finite prefix unchanged. The exact arithmetic
result requires rational kernel data and rational positive endpoint
retention factors, with the model fixed as chain length and tolerance
vary. It does not assert uniform cost as the gap closes, nor expand an
exponentially small factored number into all its digits.

Part V reproduces the complete earlier baseline, including its own local
part labels and reading map. Statements there about fixed protocols,
solvable models, or omissions refer to that retained development. The new
claims, different model limits, and broader premises are stated in Parts
I--IV. All theorem labels C, M, and numerical labels in Part V retain
their prior meaning; S, Q, A, and G label the new parts. No earlier correct
result is replaced by the new scaling limit.

The mathematical conclusions assume ideal initial Bell pairs, pure phase
storage noise, independent per-mode attempts for the optimization theorem,
instantaneous deterministic swaps, and zero communication delay. Modes
are charged as installed resources, and rejected quality cycles consume
time. The results make no finite-distance engineering forecast, key-rate
claim, or optimality claim over adaptive quantum repeater architectures.


## Notation and reading convention

| Symbol in Parts I and II | Meaning |
|---|---|
| $n$, $B_n$, $m_i$ | Number of elementary links, total installed-mode budget, and modes assigned to link $i$ |
| $q_0$, $q_i=q_0^{m_i}$ | Single-mode and effective link failure probabilities per slot |
| $d_i$, $Y_i$, $X_i=d_i+Y_i$ | Predetermined launch offset, geometric waiting time, and readiness time |
| $M$, $V$ | Largest readiness time and sum of adjacent readiness differences |
| $a$, $l$, $r$ | Internal, left-endpoint, and right-endpoint coherence retention per slot |
| $W$, $C=1+M$ | Final coherence weight and elapsed cycle length |
| $g$, $z$ | Fixed bounded monotone reward, or a fixed acceptance threshold |
| $\theta_n$ | Minimum total effective failure mass under the integer installed budget |

The convention $0^0=1$ means that zero waiting causes no storage loss.
Part III uses decay rates and permits a different preparation law; Part IV
states its own kernel hypotheses. Part V retains the earlier local notation
and theorem labels.

# Part I. Installed-resource and precommitted-start frontier

## S.1. The physical model and the optimization class

Fix a single-mode failure probability $q_0\in(0,1)$, an internal coherence
retention factor $a\in(0,1)$, and endpoint factors $l,r\in[0,1]$.
The convention $0^0=1$ is used when an endpoint has zero retention.
There are $n\ge3$ elementary links. Link $i$ has an integer bank size
$m_i\ge1$, and its effective per-slot failure probability is
$q_i=q_0^{m_i}$. All elementary attempts and all time slots are independent.
A successful slot provides one ideal elementary Bell pair; unused successes
are discarded. This is the familiar independent parallel-attempt model, not
a new model of multiplexing.

A deterministic start schedule is a vector $d_i\in\mathbb N_0$ fixed before
the cycle begins. It does not depend on observed successes. Normalize
$\min_i d_i=0$. Let

$$
\Pr(Y_i=k)=(1-q_i)q_i^k,\qquad X_i=d_i+Y_i,\qquad
 M=\max_i X_i,\quad V=\sum_{i=1}^{n-1}|X_i-X_{i+1}|.
$$

The physical ready time is $1+X_i$. Ideal instantaneous deterministic
swapping is performed as soon as adjacent pairs are available. The
pure-phase-noise coherence and the completed-cycle duration are

$$
W=a^V l^{M-X_1}r^{M-X_n},\qquad C=1+M.
$$

Repeated independent cycles have coherence reward per elapsed slot

$$
{\cal R}(\boldsymbol m,\boldsymbol d)=\frac{\mathbb E W}{\mathbb E C}.
 \tag{S1}
$$

This is not $\mathbb E[W/C]$, a secret-key rate, an entanglement capacity,
or a claim about adaptive protocols. The averaged Bell fidelity is
$(1+\mathbb EW)/2$, as in the retained baseline.

For an installed bank budget $B\ge n$, an integer, define

$$
{\cal R}_n^*(B)=
 \sup_{\substack{m_i\in\mathbb N,\ \sum_i m_i\le B\\
                 d_i\in\mathbb N_0,\ \min_i d_i=0}}
 {\cal R}(\boldsymbol m,\boldsymbol d).
 \tag{S2}
$$

The budget counts installed parallel modes, including unused endpoint modes
and modes idle during a delayed launch. No preparation, communication,
purification, or error-correction resource is silently made free.
Communication and operation delays are excluded by the stated model.

Put $c=1-a^2$, $t=lr$, and

$$
E(\theta)=e^{-c\theta},\quad P(\theta)=e^{-\theta},\quad
 \Phi(\theta)=tE(\theta)+(1-t)P(\theta),\quad
 m_*=\max\{a^2,ar,al\}.
$$

Define four rate curves and their envelope:

$$
R_0(\theta)=\frac{\Phi(\theta)}{2-P(\theta)},\quad
 R_L(\theta)=\frac{arE(\theta)}2,\quad
 R_R(\theta)=\frac{alE(\theta)}2,\quad
 R_{LR}(\theta)=\frac{a^2E(\theta)}2,\quad
 R_*(\theta)=\max\{R_0,R_L,R_R,R_{LR}\}.
 \tag{S3}
$$

Their schedules are respectively simultaneous launch, only the left endpoint
one slot late, only the right endpoint one slot late, and both endpoints one
slot late. Interior links launch at slot one in all four cases.

## S.2. Exact sparse approximation for an arbitrary start schedule

This section allows any independent geometric probabilities $0\le q_i\lt 1$;
$q_i=0$ means $Y_i=0$. Write

$$
S=\sum_iq_i,\quad \epsilon=\max_iq_i,\quad
 T=\sum_{i=1}^{n-1}|d_i-d_{i+1}|,\quad D=\max_i d_i,\quad
 u=D-d_1,\quad v=D-d_n,\quad A=\{i:d_i=D\},
$$


$$
P_A=\prod_{i\in A}(1-q_i),\qquad
 Q=\prod_{i=1}^n(1-cq_i),\qquad
 Q_{\bar A}=\prod_{i\notin A}(1-cq_i),
$$


$$
F(\boldsymbol q,\boldsymbol d)
 =a^T l^u r^v\{tQ+(1-t)P_AQ_{\bar A}\}.
 \tag{S4}
$$


**Theorem S1 (finite schedule squeeze).** For every such vector and schedule,

$$
|\mathbb EW-F|\le
 \delta:=\sum_iq_i^2+\sum_{i=1}^{n-1}q_iq_{i+1}
       +\sum_{i\in J}q_i
 \le 2\epsilon S+(2T+2)\epsilon,
 \tag{S5}
$$

where $J$ is the union of the two endpoint indices and the endpoints of
all edges on which $d_i\ne d_{i+1}$. Also

$$
D+2-P_A\ \le\ \mathbb EC\
 \le D+2-P_A+\sum_i\frac{q_i^2}{1-q_i}.
 \tag{S6}
$$

Consequently

$$
\frac{(F-\delta)_+}
 {D+2-P_A+\sum_iq_i^2/(1-q_i)}
 \le{\cal R}\le
 \frac{\min(1,F+\delta)}{D+2-P_A}.
 \tag{S7}
$$

All expressions in S4--S7 are rational for rational inputs. The bounds are
finite inequalities, not a claim that their width is always small.

**Proof.** Set $B_i=1_{\{Y_i\ge1\}}$; these are independent Bernoulli
variables with parameters $q_i$. Call a realization good if no $Y_i\ge2$,
no neighboring pair of $B_i$'s is one, and $B_i=0$ on $J$.
On a good realization every delayed success lies in a flat portion of the
deterministic schedule, is not an endpoint, and is isolated. It therefore
adds exactly two to $V$. Thus, with $K=\sum_iB_i$,

$$
V=T+2K,\quad M=D+1_{\{\sum_{i\in A}B_i>0\}},\quad X_1=d_1,\quad X_n=d_n.
$$

The corresponding ideal bounded random variable is

$$
a^Tl^ur^v a^{2K}t^{1_{\{\sum_{i\in A}B_i>0\}}}.
$$

It agrees with $W$ on the good event and lies in $[0,1]$ everywhere.
Its expectation is S4 by independence. The union bound gives S5, since
$\Pr(Y_i\ge2)=q_i^2$, the neighboring Bernoulli probability is $q_iq_{i+1}$,
and $|J|\le2T+2$ because each nonzero integer jump contributes at least one
to $T$.

Let $M_0=D+1_{\{\sum_{i\in A}B_i>0\}}$. Always $M\ge M_0$. If a top-level
site has $Y_i\ge1$, then
$M-M_0\le\max_i(Y_i-1)_+$. If none does, a site below $D$ is at least one
integer level lower, giving the same inequality. Hence

$$
0\le M-M_0\le\sum_i(Y_i-1)_+,\qquad
 \mathbb E(Y_i-1)_+=q_i^2/(1-q_i).
$$

This proves S6, and division by positive durations proves S7. $\square$

## S.3. Uniform control of every deterministic schedule

**Lemma S2 (large variation cannot hide an advantage).** If
$\epsilon\lt a^2$, then

$$
\mathbb EW\le a^T
 \prod_i\frac{1-q_i}{1-q_i/a^2}
 \le a^T
 \exp\!\left\{\frac{(a^{-2}-1)S}{1-\epsilon/a^2}\right\}.
 \tag{S8}
$$

**Proof.** The triangle inequality gives
$V\ge T-\sum_i|Y_i-Y_{i+1}|\ge T-2\sum_iY_i$.
Discard the endpoint factors, take expectations, and use the geometric
moment generating function. Finally use $\log(1+x)\le x$. $\square$

**Lemma S3 (deterministic profile reduction).** Every nonconstant normalized
integer schedule satisfies

$$
a^Tl^ur^v\le m_*.
 \tag{S9}
$$

**Proof.** If both endpoints are at height $D$, reaching the minimum zero
and returning requires $T\ge2D\ge2$, giving $a^T\le a^2$.
If only the left endpoint is at $D$, then $v\ge1,T\ge1$, giving
$a^Tr^v\le ar$; the other orientation gives $al$.
If neither endpoint is at $D$, visiting a maximum requires
$T\ge u+v\ge2$, giving a bound by $a^2lr\le a^2$.
These alternatives exhaust the possibilities. $\square$

Every function in S3 is continuous and nonincreasing on $[0,\infty)$.
The positive branches and their envelope are strictly decreasing when
$0\lt a\lt 1$; a branch with a zero endpoint factor is identically zero.
For $R_0$, the numerator is positive and strictly decreasing while the
denominator is positive and increasing.

**Theorem S4 (uniform sparse optimization).** Fix $C_0>0$. Choose an integer
$H_0\ge1$ with

$$
\frac{a^{H_0}}2 e^{\,2(a^{-2}-1)C_0}\le R_0(C_0).
 \tag{S10}
$$

Such an integer exists. If $S\le C_0$ and
$\epsilon\le\min(1/2,a^2/2)$, then for every normalized deterministic schedule

$$
{\cal R}(\boldsymbol q,\boldsymbol d)
 \le R_*(S)+\epsilon(2C_0+2H_0+2).
 \tag{S11}
$$

Moreover, if $\epsilon_n\to0$, $S_n\to\theta\lt \infty$, then the supremum
over all deterministic schedules tends to $R_*(\theta)$. Each branch is
attained in the limit by the corresponding one of the four schedules in S3.

**Proof.** First consider the zero schedule. In S4 its ideal reward is
$t\prod_i(1-cq_i)+(1-t)\prod_i(1-q_i)$. The elementary bound
$\prod_i(1-zq_i)\le e^{-zS}$ bounds this by $\Phi(S)$.
The duration is at least $2-\prod_i(1-q_i)\ge2-e^{-S}$.
The error in S5 is at most $2\epsilon S+2\epsilon$, so S11 follows.

For a nonconstant schedule with $T\lt H_0$, S4 and S9 give
$F\le m_*Q\le m_*e^{-cS}$; S6 gives a duration at least two.
The S5 error proves S11. For $T\ge H_0$, S8 and the duration bound two
give a rate at most the left side of S10. This is at most
$R_0(C_0)\le R_*(S)$. This treatment is uniform over arbitrary schedules,
including schedules whose number of jumps, maximum, or variation grows
with $n$.

For the lower bound, $\sum_iq_i^2\le\epsilon S\to0$. Hence
$\prod_i(1-zq_i)\to e^{-z\theta}$ for $z\in[0,1]$. The zero schedule
has reward $\Phi(\theta)$ and duration $2-e^{-\theta}$.
For the three endpoint-delay schedules, $T=1,1,2$, $D=1$, and the top
set contains at most two endpoints. Its total failure probability tends to
zero. S4--S6 give reward $arE,alE,a^2E$ and duration two, respectively.
Together with S11 these prove the limit. $\square$

For homogeneous $q_n$ and a bounded-variation sequence of profiles, one
can retain more information. If $T,D,d_1,d_n$ are fixed along a subsequence,
$|A|/n\to f$, and $nq_n\to\theta$, then

$$
\mathbb EW\longrightarrow
 a^Tl^{D-d_1}r^{D-d_n}E(\theta)
 \{t+(1-t)e^{-a^2\theta f}\},\quad
 \mathbb EC\longrightarrow D+2-e^{-\theta f}.
 \tag{S12}
$$

This is an immediate specialization of the finite theorem, with its proof
already included. It is not needed as an extra compactness assumption in S4.

## S.4. A universal installed-resource converse

**Lemma S5 (shift-uniform matching bound).** For arbitrary independent
geometric ready times and any deterministic integer schedule,

$$
\mathbb EW\le
 \exp\!\left[-\frac{1-a}{2}
       \left(\sum_iq_i-q_{\max}\right)\right].
 \tag{S13}
$$

When $n$ is even, $q_{\max}$ can be deleted.

**Proof.** For independent $Y_i,Y_j$,

$$
\sup_k\Pr(Y_i-Y_j=k)
 \le \min\{\sup_x\Pr(Y_i=x),\sup_y\Pr(Y_j=y)\}
 =1-\max(q_i,q_j).
$$

Thus for any integer shift $h$,

$$
\mathbb E a^{|Y_i-Y_j+h|}
 \le a+(1-a)\Pr(Y_i-Y_j+h=0)
 \le 1-(1-a)\max(q_i,q_j)
 \le e^{-(1-a)(q_i+q_j)/2}.
$$

Discard all endpoint factors and retain only disjoint edges
$(1,2),(3,4),\ldots$ in the internal variation. Their random variables are
independent. Multiplication proves the bound, with at most one unmatched
vertex. $\square$

For installed banks $q_i\le q_0\lt 1$, simultaneous launch also gives

$$
\mathbb EW\ge\prod_i(1-q_i)\ge e^{-S/(1-q_0)},\qquad
 \mathbb EC\le1+\sum_i\frac{q_i}{1-q_i}
 \le1+\frac{S}{1-q_0}.
 \tag{S14}
$$

The first event in this lower bound is that every link succeeds in its first
slot, on which there is no storage noise.

**Corollary S6 (necessary and sufficient resource scale).** For any sequence
of installed-bank allocations, a positive asymptotic lower bound on the
best deterministic-schedule coherence reward rate is possible if and only
if $S_n=\sum_iq_0^{m_i}$ is eventually bounded. The same criterion holds for
the best absolute mean coherence. If $S_n\to\infty$, both optima tend to
zero. Conversely, convergence of either optimum to zero implies
$S_n\to\infty$.

**Proof.** S13 gives the upper implications. S14 gives a uniform strictly
positive lower bound on every subsequence with bounded $S_n$. $\square$

Define the exact balanced-allocation function, for $B\ge N$,

$$
k=\lfloor B/N\rfloor,\quad s=B-Nk,\qquad
 F_{\rm bal}(N,B)=(N-s)q_0^k+s q_0^{k+1}.
 \tag{S15}
$$

Here $B,N,k,s$ are integers and $0\le s\lt N$.

**Lemma S7 (balanced banks minimize the failure mass).** The minimum of
$\sum_{i=1}^Nq_0^{m_i}$, for $m_i\ge1,\sum_i m_i\le B$, is S15.
It is achieved by bank sizes differing by at most one. For fixed $B$,
$F_{\rm bal}(N,B)$ is increasing in $N$.

**Proof.** All the budget is used because increasing any bank strictly
decreases its failure probability. If $m_i\ge m_j+2$, transferring one
mode from $i$ to $j$ changes their sum by

$$
q_0^{m_i-1}+q_0^{m_j+1}-q_0^{m_i}-q_0^{m_j}
 =(1-q_0)(q_0^{m_i-1}-q_0^{m_j})\lt 0.
$$

Repeated balancing terminates and proves the formula. Removing one link
from any feasible $N+1$-link allocation leaves a feasible $N$-link
allocation with smaller failure sum. Taking minima proves monotonicity.
$\square$

Put $\theta_n=F_{\rm bal}(n,B_n)$. Since

$$
n q_0^{B_n/n}\le\theta_n\le q_0^{-1}nq_0^{B_n/n},
 \tag{S16}
$$

bounded $\theta_n$ is equivalent to

$$
B_n\ge \frac{n}{-\log q_0}\log n-O(n).
 \tag{S17}
$$

This is a necessary total installed-mode budget for every deterministic
schedule and every heterogeneous allocation in the specified model, and
balanced allocation attains the order. It is not a lower bound for all
quantum-repeater architectures.

## S.5. Complete critical-budget optimum, including heterogeneous banks

The need for the next argument is substantive. S4 alone assumes that every
individual failure probability tends to zero. A competing allocation can
leave a few permanently weak links. They cannot simply be assumed away.

**Theorem S8 (global allocation-and-start frontier).** For fixed
$q_0\in(0,1)$, $a\in(0,1)$, $l,r\in[0,1]$, and arbitrary integer budgets
$B_n\ge n$,

$$
{\cal R}_n^*(B_n)-R_*(F_{\rm bal}(n,B_n))\longrightarrow0.
 \tag{S18}
$$

The convergence is uniform over budgets for which $\theta_n$ lies in any
fixed compact subset of $(0,\infty)$. Balanced installed banks and the
best of the four start schedules attain this limit. This conclusion
optimizes over all heterogeneous integer allocations and all deterministic
integer launch schedules; it does not optimize adaptive policies.

Here is an explicit finite upper bound supporting the assertion. Choose
$C_0>q_0$ and $0\lt \epsilon\le\min(1/2,a^2/2)$, put
$J=\lceil C_0/\epsilon\rceil\lt n$, and choose $H_0$ as in S10. Then

$$
{\cal R}_n^*(B)\le
 \min\left\{1,\
 \max\left[
 e^{-(1-a)(C_0-q_0)/2},\
 R_*(F_{\rm bal}(n-J,B))+
 \epsilon(2C_0+2H_0+2)
 \right]\right\}.
 \tag{S19}
$$

This upper bound does not enumerate allocations or schedules. The finite
lower bound is the maximum of S7 for the four schedules under a balanced
allocation. S19 can be conservative; it is not claimed to solve the exact
finite optimization.

**Proof of S19.** Consider any allocation. If $S>C_0$, S13 bounds its rate
by the first branch. Otherwise let
$I_{\rm bad}=\{i:q_i>\epsilon\}$; its cardinality $k$ is at most $J$.
Condition on all the random waits at these bad links. They become fixed
integer additions to their deterministic launch offsets. Give each such
link a new zero random wait, hence a geometric parameter zero, and leave the
good links unchanged. This is an exact conditional representation, not a
replacement of the original law by a different unconditioned preparation.

Subtract the minimum of the resulting offsets. Storage differences and
endpoint gaps are unchanged and the elapsed duration can only decrease.
For this normalized conditional system S4 applies uniformly, because every
remaining random parameter is at most $\epsilon$, and

$$
S_{\rm good}\le C_0,\qquad
 S_{\rm good}\ge F_{\rm bal}(n-k,B)\ge F_{\rm bal}(n-J,B).
$$

The first lower bound spends even the bad links' modes on the good links,
so it is a valid relaxation. By S11 and the monotonicity of $R_*$, every
conditional reward is at most

$$
\{R_*(F_{\rm bal}(n-J,B))+\epsilon(2C_0+2H_0+2)\}
 \times\hbox{its conditional original mean duration}.
$$

Integrating this inequality and then taking the ratio proves the second
branch of S19. All durations are integrable because the offsets are finite
and geometric waits have finite means. Taking the supremum proves S19.

For clarity, conditioning does not create an admissible adaptive policy.
It is used only for an upper bound, uniform over the newly fixed offsets.
The attained lower bound remains one of four schedules fixed in advance.

**Proof of the critical limit.** Balanced allocation has
$\max_iq_i\le\theta_n/(nq_0)$. Thus S4 and the four-schedule lower bound
give the claimed liminf when $\theta_n\to\theta\in(0,\infty)$.
For the upper bound choose $C_0$ so large that the first branch of S19 is
strictly below $R_*(\theta)$, and choose $\epsilon=n^{-1/3}$.
Then $J=O(n^{1/3})$ and $H_0$ may be fixed independently of $n$.

To account rigorously for integer bank sizes, let

$$
\varphi(x)=q_0^{\lfloor x\rfloor}
       \{1-(1-q_0)(x-\lfloor x\rfloor)\},\qquad x\ge1.
$$

This continuous piecewise linear function satisfies
$F_{\rm bal}(N,B)=N\varphi(B/N)$, and its logarithm is Lipschitz with
constant $L_0=(1-q_0)/q_0$. Therefore

$$
F_{\rm bal}(n-J,B)\ge F_{\rm bal}(n,B)
 (1-J/n)\exp\!\left[-\frac{L_0BJ}{n(n-J)}\right].
 \tag{S20}
$$

If $\theta_n$ stays in a positive finite compact interval, S16 implies
$B_n/n=O(\log n)$. The multiplicative factor in S20 tends to one uniformly.
The reverse inequality follows from Lemma S7. The error term in S19 tends
to zero, proving the uniform critical conclusion.

If $\theta_n\to0$, balanced banks give simultaneous-cycle reward and inverse
duration tending to one by S14 with $S=\theta_n$, so the optimum tends to
one, which equals $R_*(0)$. If $\theta_n\to\infty$, S13 and S7 force the
optimum to zero, as does S3. Any budget sequence has subsequences on which
$\theta_n$ tends to zero, infinity, or a positive finite limit (taking
further subsequences when needed). These cases prove S18 for arbitrary,
possibly oscillating integer budgets. $\square$

## S.6. The timing transition and a concrete parameter point

**Corollary S9 (unique timing transition).** If $m_*\le t$, simultaneous
launch is optimal throughout the limiting frontier. If $m_*>t$, there is a
unique $\theta_c>0$ determined by

$$
2(m_*-t)=2(1-t)e^{-a^2\theta_c}+m_*e^{-\theta_c}.
 \tag{S21}
$$

Simultaneous launch is strictly optimal below this value; an endpoint-delay
schedule attaining $m_*$ is strictly better above it. Ties between delay
branches are retained.

**Proof.** Divide the comparison $R_0\ge m_*E/2$ by $E>0$ and rearrange
to S21 with the appropriate inequality. If $m_*\le t$ it always holds.
Otherwise the right side decreases strictly from $2(1-t)+m_*$ to zero.
At zero it exceeds $2(m_*-t)$, because $2-m_*>0$; the latter is positive.
The intermediate value theorem and strict monotonicity prove the assertion.
$\square$

In particular $m_*>t$ holds exactly when
$\min(l,r)\lt a$. Nontrivial delayed-start improvement thus requires at least
one endpoint memory to retain coherence less well per slot than an internal
memory. If $l=r=a$, simultaneous launch remains optimal. No homogeneous
parallel-launch conjecture is thereby refuted.

For $a=4/5,l=1/5,r=9/10,\theta=2$, the best delayed schedule is the left
endpoint one slot late, because $m_*=ar=18/25$. Its limiting rate is
$(9/25)e^{-18/25}$. The simultaneous rate is

$$
\frac{(9/50)e^{-18/25}+(41/50)e^{-2}}{2-e^{-2}}.
 \tag{S22}
$$

Their comparison is exact through S21; numerical values will be generated
separately and labelled as such. The example is a model design comparison,
not an experimental prediction.

Let $c_0=-\log q_0$. In a critical budget regime
$B_n/(n\log n)\to1/c_0$, installed-mode-normalized coherence reward
${\cal R}_n^*(B_n)/B_n$ satisfies, whenever $\theta_n\to\theta\lt \infty$,

$$
n\log n\,\frac{{\cal R}_n^*(B_n)}{B_n}
 \longrightarrow c_0R_*(\theta).
 \tag{S23}
$$

This explicitly charges the installed parallel modes. It does not count
only the elementary pairs that happened to succeed.

## S.7. Attribution and research boundaries

The swap-ASAP stochastic model, independent multiplexing formula,
renewal-reward interpretation, and earlier sequential or mixed preparation
strategies are prior work. The candidate increment is the exact
allocation-and-deterministic-start envelope S18, its uniform finite upper
certificate S19, the exclusion of arbitrary growing-variation schedules and
permanently weak links, and the explicit asymmetric-memory timing boundary.
The logarithmic resource order alone is not claimed as a new general
repeater principle.

The proof uses elementary independent-event estimates, geometric laws,
matching bounds, balancing, and conditioning. Those tools are not invented
here. Technical novelty and disciplinary significance require independent
comparison with the strongest inspected sources.

No probabilistic swaps, adaptive starts, elementary-pair infidelity,
non-phase memory noise, finite communication time, purification, coding,
arbitrary state-generation resource model, or security result is included.
Existing baseline results are preserved separately and are not overwritten
or silently made uniform in the parameters by this continuation.


# Part II. The fixed-quality reward frontier

All statements use the installed-resource model and deterministic,
precommitted start schedules in S.1. They do not extend the optimization
class to history-dependent starts, cutoffs, purification, or coding.

## Q.1. From coherence reward to individually qualified deliveries

Let $g:[0,1]\to[0,1]$ be fixed, nondecreasing, satisfy $g(0)=0$, be
right-continuous at zero, and satisfy $g(1)>0$. No continuity at any positive
argument is required. Define

$$
\mathcal R^{g}(\boldsymbol m,\boldsymbol d)
 =\frac{\mathbb E g(W)}{\mathbb E C},\qquad
 \mathcal R^{g,*}_n(B)=\sup_{\boldsymbol m,\boldsymbol d}{\cal R}^{g}
 \tag{Q1}
$$

over exactly the feasible allocations and schedules in S2. This is a
renewal reward rate, since each completed cycle is independent of the next.

An operational example is

$$
g_z(w)=1_{\{w\ge z\}},\qquad 0\lt z\le1.
 \tag{Q2}
$$

In the specified ideal-initial-pair, pure-phase-noise model, a delivered pair
with known readiness history has Bell fidelity $(1+W)/2$. Accepting exactly
those completed pairs with $W\ge z$ therefore gives a rate of individually
qualified pairs, each of fidelity at least $(1+z)/2$. Rejected cycles still
consume their entire duration. This statement presumes the readiness record
is available and the noise parameters are known. It does not identify the
rate with a secret-key rate or with entanglement capacity.

Use $a,l,r,t=lr,m_*$ from S.1 and let $K_\theta$ have the Poisson law with
mean $\theta$. Set

$$
w_0(0)=1,\qquad w_0(k)=t a^{2k}\quad(k\ge1),
$$


$$
R_0^g(\theta)=\frac{\mathbb E g(w_0(K_\theta))}{2-e^{-\theta}},
 \qquad R_d^g(\theta)=\frac{\mathbb E g(m_*a^{2K_\theta})}{2},
 \qquad R_*^g=\max\{R_0^g,R_d^g\}.
 \tag{Q3}
$$

The delayed expression is achieved by whichever of the three one-slot
endpoint schedules has coefficient $m_*$. Ties can be resolved arbitrarily.
Both numerator sequences are nonincreasing in $k$, and Poisson variables
can be coupled by adding an independent Poisson increment. Hence both
curves, and their maximum, are nonincreasing in $\theta$. Their dependence
on $\theta$ is continuous, including at zero: the series converge uniformly
on compact mean intervals because the summands are bounded. Also
$R_0^g(\theta)>0$ for every finite $\theta$, owing to the event $K=0$.

## Q.2. Uniform reduction of all deterministic schedules

Write $S=\sum_iq_i$, $\epsilon=\max_iq_i$, and $T$ as in S.2.
For independent $B_i\sim\operatorname{Bernoulli}(q_i)$,

$$
d_{\rm TV}\!\left(\sum_iB_i,\operatorname{Poisson}(S)\right)
 \le\sum_iq_i^2\le\epsilon S.
 \tag{Q4}
$$

Here total variation is the supremum of event-probability differences.
Indeed, the total variation distance between $\operatorname{Bernoulli}(q)$
and $\operatorname{Poisson}(q)$ is exactly $q(1-e^{-q})\le q^2$.
Couple the independent coordinates, use the union bound, and push the
coupling through summation. In particular, expectations of any function
valued in $[0,1]$ differ by at most Q4, even when that function jumps.

**Lemma Q1 (bounded-variation schedules).** If $S\le C_0$ and $T\le H$,
then

$$
\mathcal R^{g}(\boldsymbol q,\boldsymbol d)
 \le R_*^g(S)+\epsilon(3C_0+2H+2).
 \tag{Q5}
$$

**Proof.** On the good event in the proof of S1 the exact coherence is
$a^Tl^ur^v a^{2K}t^{1_{\{K_A>0\}}}$. The probability of its complement
is at most $\delta\le2\epsilon S+(2T+2)\epsilon$.
For the constant normalized schedule, this coherence is $w_0(K)$.
Replacing its bounded reward by the Poisson expectation costs at most
$\epsilon S$. Moreover S6 gives
$\mathbb EC\ge2-\prod_i(1-q_i)\ge2-e^{-S}$. Division by this number,
which is at least one, proves the simultaneous-curve upper bound with
error $\delta+\epsilon S$.

For a nonconstant schedule, S3 and monotonicity of $g$ give, on the good
event, $g(W)\le g(m_*a^{2K})$. Its duration is at least two. Apply Q4 and
the same complement bound, and divide by at least two. The slightly larger
common error in Q5 bounds both cases. $\square$

**Lemma Q2 (large variation and large failure mass).** For $0\lt \zeta\le1$,

$$
\mathbb Eg(W)\le g(\zeta)+\frac{\mathbb EW}{\zeta}.
 \tag{Q6}
$$

If $\epsilon\le a^2/2$ and $S\le C_0$, S2 implies

$$
\mathbb Eg(W)\le g(\zeta)
 +\frac{a^T}{\zeta}\exp\{2(a^{-2}-1)C_0\}.
 \tag{Q7}
$$

For arbitrary installed allocations $q_i\le q_0$, S5 gives

$$
\mathbb Eg(W)\le g(\zeta)
 +\zeta^{-1}\exp\{-(1-a)(S-q_0)/2\}.
 \tag{Q8}
$$

**Proof.** Split the expectation at $W\le\zeta$, bound the first part by
$g(\zeta)$, the other by its probability, and use Markov's inequality.
Insert S8 or the matching bound (S13). $\square$

For each finite $C_0$, choose $\zeta>0$ sufficiently small that
$g(\zeta)\le R_0^g(C_0)$. This is possible by right continuity at zero.
Choose an integer $H\ge1$ such that

$$
a^H\exp\{2(a^{-2}-1)C_0\}/\zeta\le R_0^g(C_0).
 \tag{Q9}
$$

Every schedule with $T>H$ has duration at least two, so Q7 bounds its
reward rate by $R_0^g(C_0)\le R_*^g(S)$. Combining with Q5 gives a uniform
bound over all deterministic schedules, without bounding their maximum
start time in advance.

## Q.3. Joint resource and schedule optimality

Let $\theta_n=F_{\rm bal}(n,B_n)$, with the exact balanced failure mass
from S7. Thus if $k=\lfloor B_n/n\rfloor$, $s=B_n-nk$,

$$
\theta_n=(n-s)q_0^k+s q_0^{k+1}.
 \tag{Q10}
$$


**Theorem Q3 (all fixed monotone rewards).** For every fixed admissible
$g$, fixed $q_0,a\in(0,1)$, fixed $l,r\in[0,1]$, and every integer
sequence $B_n\ge n$,

$$
\mathcal R^{g,*}_n(B_n)-R_*^g(\theta_n)\longrightarrow0.
 \tag{Q11}
$$

The convergence is uniform when $\theta_n$ ranges over a compact subset
of $(0,\infty)$. A balanced allocation and the best of the four schedules
in S3 attain the limiting frontier. The assertion is for each fixed reward
function; it is not a uniform-in-$g$ claim or a result for thresholds that
vary with $n$.

**Proof.** First suppose $\theta_n$ stays in a compact positive interval.
A balanced allocation has $\max_iq_i\le\theta_n/(nq_0)\to0$.
For each of the four fixed schedules the same good event gives the exact
coherence $w_0(K)$, or respectively $ar a^{2K},al a^{2K},a^2a^{2K}$,
outside a set of probability tending uniformly to zero. In a delayed
schedule its endpoint Bernoulli variables are zero on that event, so its
top-level event causes no extra factor. The Bernoulli-to-Poisson error Q4
tends uniformly to zero. Formula S6 gives the limiting durations
$2-e^{-\theta_n}$ and two. This proves attainment uniformly on compacts,
including at every positive jump of $g$.

For the upper bound, first exclude allocations with $S>C_0$. Q8 and
$\mathbb EC\ge1$ make their rates arbitrarily small by first choosing
$\zeta$ small and then $C_0$ large. For the others set
$\epsilon_n=n^{-1/3}$, and condition on the waiting times at sites with
$q_i>\epsilon_n$. There are at most
$J_n=\lceil C_0/\epsilon_n\rceil$ such sites. Each realization merely
adds fixed integers to their original schedule and replaces their random
failure probabilities by zero. Subtracting the minimum of all these
offsets leaves $W$, hence $g(W)$, unchanged and can only shorten the
conditional cycle duration. Lemmas Q1--Q2 apply uniformly to every such
conditional schedule, with an $H$ independent of the conditioning.

The remaining failure mass is at least $F_{\rm bal}(n-J_n,B_n)$, by the
same budget relaxation and balancing argument as S8. Monotonicity of Q3
therefore gives a common conditional upper bound

$$
U_n=R_*^g(F_{\rm bal}(n-J_n,B_n))
       +\epsilon_n(3C_0+2H+2).
$$

The conditional inequality is
\(\mathbb E[g(W)\mid\mathcal B]\le
U_n\mathbb E[C\mid\mathcal B]\), so it survives integration; no ratio of
conditional expectations is incorrectly averaged. The integer-budget estimate (S20), together with (S16), implies
$F_{\rm bal}(n-J_n,B_n)-\theta_n\to0$ uniformly on the compact range.
Continuity of Q3 finishes the compact proof.

If $\theta_n\to0$, balanced simultaneous launches have all waits zero
with probability tending to one and mean duration tending to one; their
rate tends to $g(1)$. Every rate is at most $g(1)$, and Q3 tends to that
same value. If $\theta_n\to\infty$, every allocation has $S\ge\theta_n$,
so Q8 and right continuity at zero force the optimal rate to zero. The
Poisson expectations in Q3 also tend to zero, since $a^{2K_\theta}\to0$
in probability and $g$ is bounded and right-continuous at zero. Every
sequence of $\theta_n$ has a subsequence in one of the preceding regimes,
which proves Q11 without requiring $\theta_n$ itself to converge.
$\square$

The fixed-quality nonzero-rate resource boundary is consequently the same
$n\log n/(-\log q_0)-O(n)$ budget as S7: bounded failure mass is necessary
and sufficient for a positive lower bound on the optimal rate. This
follows because $R_0^g(\theta)\ge g(1)e^{-\theta}/2$, whereas Q8 rules
out unbounded failure mass along a subsequence. The condition concerns a
liminf rate and therefore requires an eventual uniform bound on that mass.

## Q.4. Exact quality thresholds and a unique timing transition

For $g_z$ define the finite integers

$$
k_0=\max\bigl(\{0\}\cup\{k\ge1:t a^{2k}\ge z\}\bigr),
$$


$$
k_d=\max\{k\ge0:m_*a^{2k}\ge z\},
 \quad\text{with }k_d=-1\text{ if the set is empty}.
 \tag{Q12}
$$

All equality cases are included, exactly as the acceptance rule requires.
Let $P_j(\theta)=e^{-\theta}\sum_{h=0}^{j}\theta^h/h!$ for $j\ge0$,
and $P_{-1}=0$. Then

$$
R_0^{z}(\theta)=\frac{P_{k_0}(\theta)}{2-e^{-\theta}},\qquad
 R_d^{z}(\theta)=\frac{P_{k_d}(\theta)}2.
 \tag{Q13}
$$


**Theorem Q4 (quality-specific switch).** If $k_d\le k_0$, simultaneous
launch is optimal among the four limiting schedules for every finite
$\theta$. If $k_d>k_0$, there is exactly one positive $\theta_z$ such
that

$$
(2-e^{-\theta_z})P_{k_d}(\theta_z)=2P_{k_0}(\theta_z).
 \tag{Q14}
$$

Simultaneous launch wins below it, the delayed schedule with coefficient
$m_*$ wins above it, and they tie at it.

**Proof.** The first statement follows from $P_{k_d}\le P_{k_0}$ and
$2-e^{-\theta}\lt 2$. For the second put $b=k_d>j=k_0$. The ratio

$$
P_b/P_j=1+
 \frac{\sum_{h=j+1}^b\theta^h/h!}{\sum_{h=0}^j\theta^h/h!}
$$

is strictly increasing for positive $\theta$. Indeed the derivative of
the latter quotient has a numerator that is a sum of strictly positive
terms $(h-i)\theta^{h+i-1}/(h!i!)$, with $h>j\ge i$.
The ratio tends to one at zero and diverges at infinity.
Multiplication by the strictly increasing positive factor
$2-e^{-\theta}$ gives a function starting at one and diverging, which
crosses two exactly once. $\square$

## Q.5. A finite certificate against every allocation and schedule

For a threshold $0\lt z\le1$, Markov's inequality gives the sharper bound
$\mathbb E g_z(W)\le\mathbb EW/z$, without introducing $\zeta$.
Fix $C_0>q_0$, $0\lt \epsilon\le\min\{1/2,a^2/2\}$,
$J=\lceil C_0/\epsilon\rceil\lt n$, and choose integer $H\ge1$ so that

$$
a^H e^{2(a^{-2}-1)C_0}/(2z)\le R_0^z(C_0).
 \tag{Q15}
$$

Exactly the conditioning proof above, now with explicit constants, gives

$$
\mathcal R^{z,*}_n(B)\le
 \min\!\left\{1,
 \max\!\left[
 z^{-1}e^{-(1-a)(C_0-q_0)/2},\,
 R_*^z(F_{\rm bal}(n-J,B))+\epsilon(3C_0+2H+2)
 \right]\right\}.
 \tag{Q16}
$$

This is a valid finite upper bound over the full optimization class. Its
constants can be conservative, so it must not be confused with a useful
small finite optimality gap in every numerical example.

For a concrete homogeneous allocation $q_i=q$ and any of the four
schedules, compute its exact good-event complement bound $\delta$ in S5.
Let $K\sim\operatorname{Binomial}(n,q)$, and let $k$ be its relevant
quality index from Q12, with the delayed coefficient chosen for that
specific schedule. Then

$$
(\Pr(K\le k)-\delta)_+\le\Pr(W\ge z)
 \le\min\{1,\Pr(K\le k)+\delta\}.
 \tag{Q17}
$$

For the three delayed schedules, on the good event the top-level endpoint
waits are zero, which verifies Q17 directly rather than approximating a
discontinuous indicator by a smooth function. For simultaneous launch use
the convention $k=k_0$. Combined with the exact duration enclosure S6,
Q17 is a wholly rational finite qualified-rate certificate. It compares
the four displayed schedules; a finite claim of global optimality still
requires Q16 or another valid global upper bound.

## Q.6. Scope of the new operational conclusion

The coefficient $m_*$, together with the quality index, decides whether
waiting one slot before launching an endpoint can improve qualified
output. The same installed bank budget is charged to all schedules.
The result optimizes over all heterogeneous integer bank allocations and
all predetermined integer starts in the long-chain limit. It does not
assert that an endpoint launch conditioned on observed middle-link
success, a cutoff policy, or purification cannot perform better.
The asymptotic scale is fixed per-elementary-mode failure, fixed per-slot
retention, and a growing installed budget; it is not a fixed-total-distance
optical loss model. These distinctions are part of the theorem, not claims
that competing architectures have been excluded.


# Part III. Absolute-output laws

## 1. Model and notation

There are $n\ge2$ readiness times $X_0,\ldots,X_N\in\mathbb N_0$, where $N=n-1$. Define


$$
V_N=\sum_{i=0}^{N-1}|X_{i+1}-X_i|,\qquad
 M_n=\max_{0\le i\le N}X_i,
$$



$$
Z_n=E\exp\{-\alpha_n V_N-\beta_{L,n}(M_n-X_0)
                         -\beta_{R,n}(M_n-X_N)\}.
\tag{A1}
$$


All rates are nonnegative and finite unless a limiting boundary is explicitly stated. Write $b_n=\beta_{L,n}+\beta_{R,n}$. Under the inherited ideal swapping and pure phase-noise model, the mean Bell fidelity is $(1+Z_n)/2$. This does not identify a key rate or a capacity. The base paper uses both $X_1,\ldots,X_n$ and $X_0,\ldots,X_N$; they are the same indexing convention.

The first purpose is to determine absolute, rather than ideal-endpoint-relative, output in a joint weak-noise/long-chain regime. The second purpose is to expose the different sparse-delay and lattice regimes when the readiness distribution itself changes with $n$. Elementary concentration and extreme-value arguments used below are established tools, not independent novelty claims.

## 2. A quantitative reduction that does not require independent preparation

**Lemma A1 (deterministic-scale reduction).** Suppose all readiness times have the same finite mean $m_1$, $E V_N=Nv$, and for chosen numbers $t_n>0,D_n,C_n\ge0$,


$$
E|V_N-Nv|\le D_n,\qquad E|M_n-t_n|\le C_n.
$$


Then


$$
|Z_n-e^{-\alpha_n Nv-b_n t_n}|
 \le \min\{1,\ \alpha_n D_n+b_n(C_n+m_1)\}.
\tag{A2}
$$


**Proof.** Put $S=\alpha_nV_N+b_nM_n-\beta_{L,n}X_0-\beta_{R,n}X_N\ge0$ and $s=\alpha_nNv+b_nt_n\ge0$. The function $e^{-x}$ is 1-Lipschitz on $[0,\infty)$. Thus $|Ee^{-S}-e^{-s}|\le E|S-s|\le\alpha_nD_n+b_nC_n+\beta_{L,n}EX_0+\beta_{R,n}EX_N$. Both quantities lie in $[0,1]$, yielding the minimum. No independence is used. $\square$

This bound is an absolute error for an order-one limiting coherence. It is distinct from the previous paper's relative certificate for an exponentially small fixed-noise coherence.

### 2.1 A general reversible-chain version with a computable bound

Let $X_i$ be stationary with reversible Markov kernel $P$, invariant law $\mu$, and a certified Poincare gap $\delta\in(0,1]$:


$$
\langle f,Pf\rangle_\mu\le(1-\delta)\|f\|_2^2
 \quad\text{whenever }\mu f=0.
\tag{A3}
$$


No positive-semidefinite assumption is made; even eigenvalue $-1$ is allowed by this condition. Suppose there are $h>0$ and $0\lt c_-\le1\le c_+\lt \infty$ such that


$$
c_-e^{-hk}\le\mu\{X\ge k\}\le c_+e^{-hk}\quad(k=0,1,2,\ldots).
\tag{A4}
$$


Set $D_i=|X_{i+1}-X_i|$, $v=ED_i$, $\sigma_D^2=\operatorname{Var}D_i\lt \infty$, and $f(x)=E[D_i\mid X_i=x]$. Let $\sigma_f^2=\operatorname{Var}_\mu f\le\sigma_D^2$. All of these parameters refer to the actual preparation law, not to the coherence-tilted law.

**Theorem A2 (reversible preparation, finite absolute error).** Define


$$
t_n=\frac{\log n}{h},\quad
 D_n=\sqrt{N\left(\sigma_D^2+\frac{2\sigma_f^2}{\delta}\right)},
$$



$$
C_n=1+\frac{\log c_++1+e^{-1}
                  +\log\!\left(\frac{n}{N\delta c_-}\right)}{h}.
\tag{A5}
$$


Then the hypotheses of Lemma A1 hold with these $D_n,C_n$. One can use $m_1=E_\mu X\le c_+/(e^h-1)$. In particular, for fixed model parameters, $A,B_L,B_R\ge0$, and


$$
\alpha_n=A/N,\qquad\beta_{j,n}=B_j/\log n,
$$



$$
Z_n\longrightarrow\exp\left[-Av-\frac{B_L+B_R}{h}\right],
\tag{A6}
$$


with the explicit error


$$
E_n=\min\left\{1,
 \frac{A\sqrt{\sigma_D^2+2\sigma_f^2/\delta}}{\sqrt N}
 +\frac{(B_L+B_R)(C_n+m_1)}{\log n}\right\}.
\tag{A7}
$$


The same bound is uniform over any specified parameter class with common positive lower bounds for $h,\delta,c_-$, common upper bounds for $c_+,\sigma_D^2,\sigma_f^2,m_1,A,B_L+B_R$, and $n\ge2$.

**Proof, variation.** Reversibility and symmetry of $D_i$ imply $E[D_i\mid X_{i+1}=x]=f(x)$. Therefore, for $k\ge1$,


$$
\operatorname{Cov}(D_0,D_k)=\langle f-v,P^{k-1}(f-v)\rangle_\mu.
$$


Write $F_N(t)=\sum_{k=1}^{N-1}(N-k)t^{k-1}$, taking $F_1=0$. For $0\le t\le1-\delta$, $0\le F_N(t)\le N/\delta$. For $-1\le t\le0$, its alternating terms have nonincreasing magnitudes, hence $0\le F_N(t)\le N-1\le N/\delta$. The spectral theorem on the mean-zero subspace then gives


$$
\operatorname{Var}V_N=N\sigma_D^2+2\langle f-v,F_N(P)(f-v)\rangle
 \le N(\sigma_D^2+2\sigma_f^2/\delta).
$$


Cauchy--Schwarz proves the asserted $L^1$ bound. This argument explicitly retains possible negative spectrum.

**Proof, the maximum.** For $u\ge0$, the union bound and $A4$ give


$$
\Pr(M_n>t_n+u)\le\min\{1,c_+e^{-hu}\}.
$$


Integration yields $E(M_n-t_n)_+\le(\log c_++1)/h$.

For an integer $m\ge0$, put $B=\{0,\ldots,m\}$, $Q=1_BP1_B$. For any $g$ supported in $B$, $A3$, Cauchy--Schwarz, and $\mu(B)=1-\mu(B^c)$ give


$$
\langle g,Qg\rangle\le(1-\delta)\|g\|^2+\delta(\mu g)^2
 \le[1-\delta\mu(B^c)]\|g\|^2.
$$


Because the kernel of $Q$ is nonnegative,


$$
|\langle g,Qg\rangle|\le\langle|g|,Q|g|\rangle,
$$


so the same number bounds its full operator norm, including its negative spectrum. Consequently


$$
\Pr(M_n\le m)=\langle1_B,Q^N1_B\rangle
 \le e^{-N\delta\mu(B^c)}
 \le e^{-N\delta c_-e^{-h(m+1)}}.
\tag{A8}
$$


For $0\le u\lt t_n$, the event $M_n\lt t_n-u$ uses $m=\lceil t_n-u\rceil-1$. The last bound is at most


$$
\exp\{-c_ne^{h(u-1)}\},\qquad c_n=N\delta c_-/n\in(0,1].
$$


Bound the integral by 1 until $u=1+h^{-1}\log(1/c_n)$, then integrate $e^{-e^{hv}}$. Since $\int_0^\infty e^{-e^z}\,dz\le e^{-1}$,


$$
E(t_n-M_n)_+\le1+\frac{\log(1/c_n)+e^{-1}}h.
$$


Adding the upper deviation gives $A5$. The tail-sum identity proves the displayed mean bound. Lemma A1 completes the proof. $\square$

**Corollary A3 (fixed-law necessary and sufficient budgets).** In Theorem A2, suppose $v>0$, and define


$$
\mathcal A_n=\alpha_nNv,\qquad
 \mathcal B_n=b_n\frac{\log n}{h}.
\tag{A9}
$$


For arbitrary nonnegative rate sequences:

1. $\liminf Z_n>0$ if and only if $\mathcal A_n+\mathcal B_n$ is eventually bounded.
2. $Z_n\to0$ if and only if $\mathcal A_n+\mathcal B_n\to\infty$.
3. $Z_n\to1$ if and only if $\mathcal A_n+\mathcal B_n\to0$.
4. If $\mathcal A_n\to a\in[0,\infty)$ and $\mathcal B_n\to b\in[0,\infty)$, then $Z_n\to e^{-a-b}$.

**Proof.** The theorem gives $V_N/(Nv)\to1$, $M_n/t_n\to1$, and $X_0/t_n,X_N/t_n\to0$ in probability. On a probability-(1-o(1)) event all three nonnegative contributions to the exponent lie between fixed positive fractions and fixed finite multiples of their budgets. Their sum is therefore bounded below by $c(\mathcal A_n+\mathcal B_n)$. Jensen gives a positive lower bound on subsequences where the sum of budgets is bounded, because $EV_N=Nv$ and $EM_n/t_n$ is bounded. These upper and lower bounds prove 1--3 by subsequences; Lemma A1 proves 4. If only one of the budgets is nonzero, its corresponding probability event suffices. $\square$

## 3. The reflected birth--death model

Take $0\lt p\lt q$, $p+q\le1$, $d=1-p-q$, and $\eta=p/q$. The transition kernel is the base manuscript's $M1$: an up move has probability $p$, a down move has probability $q$ away from zero, and down attempts at zero are reflected. The stationary law is $\mu_i=(1-\eta)\eta^i$.

The base manuscript's Proposition M1 with $a=1$ proves a Poincare gap


$$
\delta=(\sqrt q-\sqrt p)^2>0.
\tag{A10}
$$


This is a bound on the actual transition operator and does not depend on the memory noise rates. Thus Theorem A2 applies with $h=-\log\eta$, $c_-=c_+=1$, $m_1=p/(q-p)$, and $v=2p$.

There is a sharper elementary bound for the internal variation. Let $U_N$ count up moves. The conditional probability of each up indicator, given the entire past, is exactly $p$; induction on a finite sequence of indicators shows that they are independent Bernoulli((p)), so $U_N\sim\operatorname{Bin}(N,p)$. Counting up and down moves pathwise gives


$$
V_N=2U_N+X_0-X_N.
\tag{A11}
$$


Consequently


$$
E|V_N-2Np|\le2\sqrt{Np(1-p)}+\frac{2p}{q-p}.
\tag{A12}
$$


**Theorem A4 (absolute birth--death output, explicit finite bound).** For $\alpha_n=A/N$, $\beta_{j,n}=B_j/\log n$, and $A,B_j\ge0$, put


$$
z_* =\exp\left[-2pA-\frac{B_L+B_R}{-\log\eta}\right],
$$



$$
C_n^{\rm BD}=1+\frac{1+e^{-1}+\log\!\left(\frac n{N\delta}\right)}{-\log\eta}.
$$


Then


$$
|Z_n-z_*|\le E_n^{\rm BD}:=
 \min\left\{1,
 \frac{2A\sqrt{p(1-p)}}{\sqrt N}
 +\frac{2Ap}{N(q-p)}
 +\frac{B_L+B_R}{\log n}
       \left(C_n^{\rm BD}+\frac p{q-p}\right)\right\}.
\tag{A13}
$$


For fixed parameters, $E_n^{\rm BD}\to0$. Common bounds on a compact parameter box away from $p=0,q=p$ give a uniform computable error. The formula includes $A=0$, either $B_j=0$, both $B_j=0$, and the nonlazy case $p+q=1$, in which negative spectrum can occur.

**A useful uniform internal bound.** For every stationary reflected chain with $Np\ge1$, including (p,q) depending on $n$,


$$
\frac{E|V_N-2Np|}{2Np}\le\frac2{\sqrt{Np}}.
\tag{A14}
$$


To see this, write $r=(q-p)/p$. Bound $A12$ gives relative error at most $(Np)^{-1/2}+(Npr)^{-1}$. Alternatively generate iid proposed moves (+1,-1,0) with probabilities (p,q,d). The total number $T_N$ of nonzero proposals is binomial with parameter $p+q$; subtract the number $C_N$ of blocked down proposals at zero to obtain $V_N=T_N-C_N$. Stationarity gives $EC_N=N(q-p)$, hence


$$
\frac{E|V_N-2Np|}{2Np}
 \le\sqrt{\frac{2+r}{4Np}}+r.
$$


If $r\ge(Np)^{-1/2}$, use the first bound. Otherwise $r\le1$, and the second is less than $2/\sqrt{Np}$. This does not prove a uniform endpoint-maximum law as $q-p\to0$.

**Exact boundary counterexample.** The formula $(M_n-X_0)\sim\log n/(-\log\eta)$ cannot be extrapolated to arbitrary $p_n,q_n$. Take $p_n=1/4$, $q_n=1/4+1/n^2$. These are allowed for every $n\ge2$, and $h_n=\log(1+4/n^2)\le4/n^2$. Every path has both endpoint gaps at most $N$, whereas $t_n=\log n/h_n\ge n^2\log n/4$. Thus each endpoint gap divided by $t_n$ is at most $4N/(n^2\log n)\to0$, deterministically. In particular, with zero internal noise and $b_n=B/t_n$, the actual coherence tends to 1, whereas a mistaken extension of the fixed-law limit would give $e^{-B}\lt 1$ for $B>0$. The constants in (A13) correctly lose uniformity; no near-critical extension is asserted.

## 4. Independent geometric preparation, uniformly in readiness

Now let $X_0,\ldots,X_N$ be iid with


$$
\Pr(X_i=k)=(1-\eta)\eta^k,\qquad0\lt \eta\lt 1.
\tag{A15}
$$


The parameter $\eta$ may depend on $n$. Define


$$
h=-\log\eta,\quad v(\eta)=\frac{2\eta}{1-\eta^2},\quad
 t=\frac{\log n}{h},\quad
 \mathcal A=\alpha N v(\eta),\quad\mathcal B=bt.
\tag{A16}
$$


**Lemma A5 (moments and maximum).** One has


$$
E|X-Y|=\frac{2\eta}{1-\eta^2},\qquad
 E|X-Y|^2=\frac{2\eta}{(1-\eta)^2},
\tag{A17}
$$



$$
\operatorname{Var}V_N\le\frac{6N\eta}{(1-\eta)^2},\qquad
 \frac{E|V_N-Nv|}{Nv}\le
 R_n:=\sqrt{\frac32}\frac{1+\eta}{\sqrt{N\eta}},
\tag{A18}
$$



$$
E|M_n-t|\le1+\frac{1+e^{-1}}h,
 \qquad EX_0=\frac\eta{1-\eta},\qquad
 \frac{EX_0}{t}\le\frac1{\log n}.
\tag{A19}
$$


**Proof.** For $k\ge1$, $\Pr(|X-Y|=k)=2(1-\eta)\eta^k/(1+\eta)$. The ordinary geometric power sums give $A17$. In $V_N$, terms at distance at least two are independent. There are at most $N-1$ adjacent covariance pairs, each bounded in absolute value by the variance of one term. Thus $\operatorname{Var}V_N\le3N E|X-Y|^2$, giving $A18$.

For the maximum, $\Pr(M_n\le m)=(1-\eta^{m+1})^n\le e^{-n\eta^{m+1}}$. For $u\ge0$, $\Pr(M_n>t+u)\le e^{-hu}$, so the upper mean deviation is at most (1/h). For $u>1$, $\Pr(M_n\lt t-u)\le e^{-e^{h(u-1)}}$, so the lower mean deviation is at most $1+e^{-1}/h$. The endpoint bound uses $-\eta\log\eta\le1-\eta$. $\square$

**Theorem A6 (uniform joint absolute-output approximation).** For all $n\ge2$, $0\lt \eta\lt 1$, and nonnegative rates,


$$
\boxed{\quad
 |Z_n-e^{-\mathcal A-\mathcal B}|
 \le\min\left\{1,
 \mathcal A\sqrt{\frac32}\frac{1+\eta}{\sqrt{N\eta}}
 +\mathcal B\frac{h+2+e^{-1}}{\log n}\right\}.\quad}
\tag{A20}
$$


This follows directly from Lemma A1 and Lemma A5. In particular, if $h_n=o(\log n)$, $\mathcal A_n\to a\lt \infty$, and $\mathcal B_n\to b\lt \infty$, then $n\eta_n\to\infty$ and $Z_n\to e^{-a-b}$. For fixed $\eta$, choosing $\alpha_n=A/N$, $\beta_{j,n}=B_j/\log n$ gives the absolute-output limit


$$
Z_n\to\exp\left[-A\frac{2\eta}{1-\eta^2}
                   -\frac{B_L+B_R}{-\log\eta}\right].
\tag{A21}
$$


All constants in $A20$ are explicit even when $\eta\to0$ or $\eta\to1$. Its error tends to zero under the stated sufficient scale controls; no hidden fixed-parameter constant is used.

### 4.1 Necessary and sufficient budgets throughout the dense-delay regime

The condition $h=o(\log n)$ suffices for the uniform simple-limit statement $e^{-\mathcal A-\mathcal B}$. Without it a lattice effect can in general persist; it is not a necessary condition for every degenerate choice of budgets, and it is not required for the resource criterion.

**Theorem A7 (dense-delay budget classification).** Suppose $n\eta_n\to\infty$. For arbitrary nonnegative rate sequences, the four conclusions below hold:


$$
\liminf Z_n>0\ \Longleftrightarrow\
 \mathcal A_n+\mathcal B_n=O(1),
\tag{A22}
$$



$$
Z_n\to0\ \Longleftrightarrow\
 \mathcal A_n+\mathcal B_n\to\infty,
 \qquad
 Z_n\to1\ \Longleftrightarrow\
 \mathcal A_n+\mathcal B_n\to0.
\tag{A23}
$$


For $n\eta>1$, a useful finite pair of inequalities is


$$
e^{-\mathcal A-\mathcal B(1+1/\log n)}
 \le Z_n\le\min\{1,\varepsilon_n+e^{-\mathcal A/2-\mathcal B/4}\},
\tag{A24}
$$


where


$$
\varepsilon_n=4R_n^2+
 \exp[-\min\{n\eta,n^{1/3}\}]+2n^{-1/12}.
\tag{A25}
$$


**Proof.** Jensen and $EM_n\le t+1/h$ give the lower bound. Chebyshev gives $\Pr(V_N\lt Nv/2)\le4R_n^2$. Since $n\eta>1$, $t>1$. If $t\le3$, $\Pr(M_n\lt t/3)\le e^{-n\eta}$. If $t>3$,


$$
\Pr(M_n\lt t/3)\le e^{-n\eta^{\lceil t/3\rceil}}
 \le e^{-n^{1/3}},
$$


because $\lceil t/3\rceil\le t/3+1$ and $\eta>n^{-1/3}$. Each endpoint satisfies $\Pr(X_j>t/12)\le n^{-1/12}$. Off the union of these bad events, $V_N\ge Nv/2$ and both endpoint gaps are at least $t/4$. This proves $A24$. Under $n\eta_n\to\infty$, $\varepsilon_n\to0$.

The lower and upper bounds prove the positive-liminf and zero-limit equivalences by subsequences. If the budgets tend to zero, Jensen forces $Z_n\to1$. If the sum stays above some positive number on a subsequence, the upper bound stays below one there; this proves the remaining converse. $\square$

The dense-delay qualification is essential: if $n\eta_n$ is bounded, even arbitrarily bad memories retain the all-ready contribution, as the next theorem shows.

### 4.2 Exact-maximum reduction and the intermediate lattice regimes

Let $L_n(\eta,b)=Ee^{-bM_n}$, with the exact CDF $\Pr(M_n\le m)=(1-\eta^{m+1})^n$. Then


$$
|Z_n-e^{-\mathcal A}L_n(\eta,b)|
 \le\min\{1,\mathcal A R_n+
                 \min(2\eta,b\eta/(1-\eta))\}.
\tag{A26}
$$


To prove this, first replace $\alpha V_N$ by its deterministic mean while retaining the nonnegative endpoint gaps; the error is at most $\mathcal A R_n$. Next replace both gaps by $M_n$. The two multipliers differ by at most $\beta_LX_0+\beta_RX_N$, and they are identical when both endpoints are zero. Their mean difference is therefore at most the displayed minimum. This proof is uniform in $b$, including limits $b\to\infty$.

For example, suppose $\eta_n\to0$, $n\eta_n\to\infty$, and for an integer $k\ge2$,


$$
n\eta_n^k\to\lambda\in(0,\infty),\qquad
 \mathcal A_n\to a\lt \infty,\qquad b_n\to b\in[0,\infty].
$$


Then the maximum lies in $\{k-1,k\}$ with probability tending to one, with limiting probabilities $e^{-\lambda}$ and $1-e^{-\lambda}$. Formula $A26$ gives


$$
Z_n\to e^{-a}
 \left[e^{-(k-1)b}e^{-\lambda}
       +e^{-kb}(1-e^{-\lambda})\right].
\tag{A27}
$$


The same formula has the expected one-point limits when $n\eta_n^k\to0$ while $n\eta_n^{k-1}\to\infty$, or $n\eta_n^k\to\infty$ while $n\eta_n^{k+1}\to0$. This identifies why replacing an order-one lattice maximum by $\log n/h$ can give an incorrect constant even though the resource criterion $A22$ remains valid.

### 4.3 Sparse delays: a different, uniform Poisson law

**Theorem A8 (finite sparse-delay approximation).** Let


$$
z=e^{-b},\qquad w=e^{-2\alpha},\qquad
 R_n=(1-z)(1-\eta)^n+z(1-\eta+\eta w)^n.
\tag{A28}
$$


Then, for every $n\ge2$, $0\lt \eta\lt 1$, and all nonnegative rates,


$$
|Z_n-R_n|\le\min\{1,(2n-1)\eta^2+2\eta\}.
\tag{A29}
$$


This bound is independent of the magnitudes and asymmetry of the memory rates.

**Proof.** Couple the physical path with $K=\sum_{i=0}^N1_{\{X_i\ge1\}}\sim\operatorname{Bin}(n,\eta)$. On the event that every readiness time is 0 or 1, the endpoints are zero, and no two nonzero readiness times are adjacent, one has $V_N=2K$, $M_n=1_{\{K>0\}}$, and therefore $W=w^Kz^{1_{\{K>0\}}}$. The probability of the complementary event is at most


$$
n\eta^2+(n-1)\eta^2+2\eta.
$$


Since both coupled observables lie in $[0,1]$, their mean difference is bounded by that probability. The binomial generating function yields


$$
E[w^Kz^{1_{\{K>0\}}}]
 =(1-z)\Pr(K=0)+zEw^K=R_n.
$$


This proves $A29$. $\square$

For $\theta_n=n\eta$, the finite Poissonized expression


$$
\Phi(\theta_n,\alpha,b)
 =(1-e^{-b})e^{-\theta_n}
   +e^{-b}e^{-\theta_n(1-e^{-2\alpha})}
\tag{A30}
$$


obeys


$$
|R_n-\Phi(\theta_n,\alpha,b)|
 \le\frac{n\eta^2}{2(1-\eta)}.
\tag{A31}
$$


Indeed, uniformly for $s\in[0,1]$,


$$
0\le e^{-n\eta s}-(1-\eta s)^n
 \le\frac{n\eta^2}{2(1-\eta)},
$$


using $0\le-\log(1-x)-x\le x^2/[2(1-x)]$. Formula $A28$ is a convex combination of two such powers.

Consequently, if $n\eta_n\to\theta\lt \infty$, $\alpha_n\to\alpha\in[0,\infty]$, and $b_n\to b\in[0,\infty]$,


$$
\boxed{\quad
 Z_n\to e^{-\theta}+e^{-b}
       \big[e^{-\theta(1-e^{-2\alpha})}-e^{-\theta}\big].\quad}
\tag{A32}
$$


At infinity, $e^{-\infty}=0$. Complete-loss factors are defined by their monotone limits, with a zero waiting gap contributing factor 1. These boundary cases follow from the same finite bound:

- $\theta=0$: $Z_n\to1$ for arbitrary rate sequences, even without rate convergence.
- $\alpha=0$: the limit is $e^{-\theta}+e^{-b}(1-e^{-\theta})$.
- $b=0$: the limit is $e^{-\theta(1-e^{-2\alpha})}$.
- $\alpha=\infty$ or $b=\infty$: the limit is $e^{-\theta}$.
- If $\sup_n n\eta_n\lt \infty$, then the all-zero path alone gives a positive asymptotic lower bound, regardless of the memory-rate sequences.

## 5. Design interpretation and exact limitations

The preceding results distinguish three quantities: the probability of immediate readiness, the sum of internal waiting differences, and the extra endpoint maximum gaps. They cannot be replaced by one memory budget in all readiness regimes.

For any claimed limiting target $f_*\in(1/2,1)$, define $z_*=2f_*-1$. Bounds $A13$, $A20$, or $A29$--$A31$ give a rigorous sufficient decision whenever the computed lower bound for $Z_n$ exceeds $z_*$, or the computed upper bound is below $z_*$. If an interval straddles the threshold, it is inconclusive. A vanishing error guarantee does not decide a finite-size sign at an exactly critical limiting threshold. The previously established finite relative evaluator can refine such cases; no automatic sign claim is made here.

The sparse law is especially relevant when a specified preparation mechanism makes its effective failure probability of order (1/n). If independent parallel attempts are used, the identity $\eta=(1-p_0)^m$ is the standard effective-success law and is not claimed as new. This part proves the resulting observable law. Optimality of installed-mode allocation and resource lower bounds are established separately in Parts I and II. No physically implementable correlated readiness mechanism is established here; that would require a separate construction and comparison with prior repeater literature.

All new assertions here concern the inherited fixed swap-ASAP / pure phase-noise observable. There is no claim about optimized swapping policies, secret-key rates, distillation, quantum capacity, depolarizing noise, or experimentally validated devices.

## 6. Relation to the preserved work

- The old fixed-noise asymptotics and relative finite certificates remain valid and are not re-counted as new.
- Absolute output is determined for the fixed-iid and fixed-birth--death models with computable error. The reversible preparation theorem supplies a broader mechanism.
- The iid triangular-array theorem changes the preparation law with chain length and separates a dense-delay resource criterion, a finite lattice regime, and a sparse Poisson regime. It does not silently reuse a fixed-parameter asymptotic.
- General finite-band relative certification, including finite-boundary Jacobi kernels under explicit hypotheses, is treated in Part IV.


# Part IV. General positive relative certificates

## 1. Result and exact scope

Finite-boundary Jacobi kernels can be treated through a more general
finite-propagation argument. It does not require an explicit Perron
eigenfunction, a closed formula for the Perron eigenvalue, positive
semidefiniteness, compactness, or a Markov interpretation of a clipped path.
The certificate applies to a fixed, reversible, nonnegative, finite-bandwidth
transfer kernel with an independently verified absolute spectral gap and
exponentially bounded stationary masses. It includes possibly negative
nonprincipal spectrum. The analytic bounds cover all nonnegative finite endpoint decay rates; the exact rational computation and bit-complexity conclusion require rational retention factors $l,r\in(0,1]$.

The method returns a factored interval


$$
s^N[\ell,u],\qquad
0\lt \ell\le Z_N/s^N\le u,
\qquad (u-\ell)/\ell\le\varepsilon.
\tag{G1}
$$


Here the normalization base $s$ is rational and is computed from finite
sections; the unknown infinite Perron eigenvalue is not an exact input.
For every fixed model satisfying the stated certificates, the required
height is $O(\log(N+1)+\log(1/\varepsilon))$, and the complete bit cost
is polynomial in those two quantities, after reading the tolerance input.
Constants are model dependent. There is no uniform polynomial claim in a
vanishing spectral gap, vanishing transition probabilities, or parameters
allowed to change with $N$.

The conclusion is conditional on the specified spectral certificate. The
argument does not claim that every birth-death perturbation retains an
isolated Perron eigenvalue or that certifying the gap is uniformly cheap.

## 2. Inputs and observable

Let $\mu=(\mu_i)_{i\ge0}$ be a probability mass function with
$\mu_i>0$. Let $Q=(Q_{ij})_{i,j\ge0}$ satisfy:

1. $Q_{ij}\ge0$, $\sum_jQ_{ij}\le1$, and
   $\mu_iQ_{ij}=\mu_jQ_{ji}$.
2. For a fixed integer $w\ge1$, $Q_{ij}=0$ if $|i-j|>w$.
   Its undirected support is connected.
3. Known positive rational constants $c_-,\theta_-,C_+,r_+$, with
   $c_-\le1$, $0\lt \theta_-,r_+\lt 1$, and $C_+\ge1$, certify

$$
\mu_i\ge c_-\theta_-^i,\qquad
   \sum_{i>m}\mu_i\le C_+^2r_+^{2m}
   \quad(i,m\ge0).
   \tag{G2}
$$

4. The finite input entries $\mu_i,Q_{ij}$ up to height $H$ are
   rational and can be produced exactly with bit length and bit cost
   polynomial in $H$, for the fixed model.

Write $D_\mu=\operatorname{diag}(\mu_i)$,
$T=D_\mu^{1/2}QD_\mu^{-1/2}$, and $u_i=\sqrt{\mu_i}$.
The isometric realization of $Q$ on $\ell^2(\mu)$ is understood
when an unbounded diagonal similarity would otherwise be ambiguous.
Weighted Jensen and reversibility give


$$
\sum_i\mu_i\left(\sum_jQ_{ij}f_j\right)^2
\le\sum_{ij}\mu_iQ_{ij}f_j^2
=\sum_j\mu_jf_j^2\sum_iQ_{ji}
\le\sum_j\mu_jf_j^2.
\tag{G3}
$$


Thus $T$ is a bounded, selfadjoint contraction, with real nonnegative
matrix entries and bandwidth $w$. It need not be positive semidefinite.

The additional spectral input consists of a rational $0\lt \sigma\lt 1$,
a nonzero rational nonnegative vector $f$ supported on $0,\ldots,K$,
and the following verified statements:


$$
\operatorname{spec}(T)\setminus\{\lambda\}\subset[-\sigma,\sigma],
\quad \lambda>\sigma\text{ is a simple eigenvalue},
\quad
R:=\frac{\sum_{ij}\mu_if_iQ_{ij}f_j}
        {\sum_i\mu_if_i^2}>\sigma.
\tag{G4}
$$


It is sufficient instead to certify that the spectral subspace above
$\sigma$ has dimension at most one, there is no spectrum below
$-\sigma$, and the displayed
Rayleigh quotient exceeds $\sigma$; the variational principle then
supplies the isolated simple top eigenvalue. The proofs below use
$R\le\lambda\le1$, not an exact value of $\lambda$.

Nonnegativity and connected support let the unit top eigenfunction
$h$ be chosen strictly positive: replacing a real maximizing eigenvector
by its absolute value cannot decrease its Rayleigh quotient, and a zero
coordinate then propagates through the eigenvalue equation to every
connected neighbor.

For fixed rational $l,r\in(0,1]$, define, for $N\ge0$,


$$
Z_N=\sum_{x_0,\ldots,x_N\ge0}
\mu_{x_0}\prod_{j=0}^{N-1}Q_{x_jx_{j+1}}
l^{M-x_0}r^{M-x_N},\qquad M=\max_jx_j.
\tag{G5}
$$


The finite sum of path masses is at most one, so this nonnegative series
converges. The original correlated repeater model is the special case
$Q_{ij}=P_{ij}a^{|i-j|}$. More general symmetric edge penalties are
allowed if they preserve the input conditions of Section 2 and the spectral condition (G4). No assertion about a physical protocol
for producing an arbitrary correlated readiness law is made.

For a height $H$, $L_{H,N}$ denotes exactly the same path sum restricted
to $M\le H$. It is a killed restriction, not a reflected or clipped
Markov chain. Let $T_H,Q_H$ denote the principal restrictions.

## 3. Localization from a finite witness

Choose a rational $c_0>0$ satisfying


$$
c_0^2\le\frac{R-\sigma}{1-\sigma},\qquad c_0\le1,
\qquad q:=\sigma/R\in(0,1).
\tag{G6}
$$


Let $v=D_\mu^{1/2}f/\|D_\mu^{1/2}f\|_2$ and
$c=\langle v,h\rangle$. Both vectors are nonnegative. By the spectral
theorem,


$$
R\le\lambda c^2+\sigma(1-c^2),\qquad
c^2\ge\frac{R-\sigma}{\lambda-\sigma}
\ge\frac{R-\sigma}{1-\sigma}\ge c_0^2.
\tag{G7}
$$


Set $S=T/\lambda$. On $h^\perp$,
$\|S^k\|\le q^k$ for every integer $k\ge0$, with no restriction
on the signs of the other eigenvalues. For $H\ge K$, put


$$
\delta_H=c_0^{-1}q^{\lfloor(H-K)/w\rfloor}.
\tag{G8}
$$


**Lemma G1 (explicit Perron tail).**

$$
\|1_{\{i>H\}}h\|_2\le\delta_H.
\tag{G9}
$$


**Proof.** Take $k=\lfloor(H-K)/w\rfloor$. Finite propagation places
$S^kv$ inside $0,\ldots,K+kw\subseteq0,\ldots,H$. Since
$S^kv=ch+S^k(v-ch)$, applying the tail projection and using (G7)
gives $c\|1_{i>H}h\|\le q^k$. This proves (G9). This elementary
power-filter proof is an instance of established locality of gapped
spectral projections, not a claim of new spectral theory. $\square$

## 4. A uniform tail bound for every power

For $H\ge K$, define the entirely rational number


$$
E_H=C_+r_+^{\lfloor H/2\rfloor}
       +\delta_H+q^{\lfloor H/(2w)\rfloor}.
\tag{G10}
$$


**Lemma G2 (uniform power envelope).** For every $k\ge0$,

$$
\|1_{i>H}S^ku\|_2\le E_H.
\tag{G11}
$$


**Proof.** Let $t=\lfloor H/(2w)\rfloor$. If $k\le t$, the part
of $u$ supported on $0,\ldots,H-kw$ cannot reach above $H$
after $k$ steps. Because $\|S^k\|\le1$,


$$
\|1_{i>H}S^ku\|
\le\|1_{i>H-kw}u\|
\le C_+r_+^{H-kw}
\le C_+r_+^{\lfloor H/2\rfloor}.
$$


If $k>t$, write $u=\langle u,h\rangle h+u_\perp$. Since
$\|u\|=1$, (G9) and the absolute spectral bound give


$$
\|1_{i>H}S^ku\|
\le\delta_H+q^k\le\delta_H+q^t.
$$


The sum in (G10) bounds either case. In particular, the envelope is
uniform in the power $k$, not merely a fixed-time truncation estimate.
$\square$

## 5. Positive finite enclosure of the complete path observable

**Theorem G3 (infinite-support error with bulk scaling).** For every
$N\ge0$, $H\ge K$, and fixed $l,r\in(0,1]$,


$$
0\le Z_N-L_{H,N}\le\lambda^N(N+1)E_H^2.
\tag{G12}
$$


**Proof.** Remove the endpoint penalty, which lies in $[0,1]$, from
paths that leave the height interval, and union bound their visit times.
The unpenalized weight of paths having $x_j>H$ equals


$$
\langle T^ju,1_{i>H}T^{N-j}u\rangle
=\lambda^N
\langle 1_{i>H}S^ju,1_{i>H}S^{N-j}u\rangle.
\tag{G13}
$$


All path weights are nonnegative, so no cancellation is being discarded.
Cauchy--Schwarz and Lemma G2 bound each term by $\lambda^NE_H^2$.
There are $N+1$ visit times. Tonelli justifies the countable path
expansions. $\square$

Unlike a probability tail divided by an exponentially small answer,
(G12) has already extracted the correct bulk exponential. Unlike a
principal-eigenvalue asymptotic, it is a finite-$N$ bound.

The positive finite evaluation is explicit. Set $t=lr$, and for
$0\le i\le m$,


$$
w^{(m)}_i=\mu_i l^{m-i},\qquad z^{(m)}_i=r^{m-i},
\qquad B_{m,N}=(w^{(m)})^TQ_m^Nz^{(m)}.
$$


Then


$$
L_{H,N}=(1-t)\sum_{m=0}^{H-1}B_{m,N}+B_{H,N}.
\tag{G14}
$$


For a path of actual maximum $M\le H$, the factor accumulated in
(G14) is
$(1-t)\sum_{m=M}^{H-1}t^{m-M}+t^{H-M}=1$.
This proves the identity. When $t=1$, both endpoints are noiseless,
the sum vanishes, and only $B_{H,N}$ remains. Thus (G14) is valid at
zero or one zero endpoint decay without division by $1-t$.

## 6. A computable polynomial lower bound

Write $\lambda_J$ for the largest eigenvalue of $T_J$. If
$\delta_J\le1/2$, the truncated true eigenfunction gives


$$
\lambda_J\ge\lambda(1-2\delta_J).
\tag{G15}
$$


Indeed, for $h_J=1_{i\le J}h$,


$$
\lambda-
\frac{\langle h_J,T_Jh_J\rangle}{\|h_J\|^2}
=\frac{\langle h_J,T(h-h_J)\rangle}{\|h_J\|^2}
\le\frac{\lambda\delta_J}{\sqrt{1-\delta_J^2}}
\le2\lambda\delta_J.
$$


For $N\ge1$, choose a height $J_N\ge K$ such that


$$
\delta_{J_N}\le\frac1{4N}.
\tag{G16}
$$


The exact rational inequality (G16) can be checked by increasing the
integer height, with no transcendental evaluation. It needs only
$J_N=O(\log(N+1))$. For every $H\ge J_N$,


$$
\frac{L_{H,N}}{\lambda^N}
\ge\frac{c_-}{2}(\theta_-lr)^{J_N}.
\tag{G17}
$$


To prove this, restrict to paths of height at most $J_N$. On those
paths the endpoint factor is at least $(lr)^{J_N}$. If $e\ge0$
is a unit Perron eigenvector of $T_{J_N}$, each coordinate of $e$
is at most one. The vector $u_{J_N}$ is coordinatewise at least
$\sqrt{c_-\theta_-^{J_N}}e$. Nonnegativity of every entry of
$T_{J_N}^N$ gives


$$
u_{J_N}^TT_{J_N}^Nu_{J_N}
\ge c_-\theta_-^{J_N}\lambda_{J_N}^N.
$$


From (G15)--(G16) and Bernoulli's inequality,
$(\lambda_{J_N}/\lambda)^N\ge(1-1/(2N))^N\ge1/2$.
This proves (G17). This argument works for odd $N$, because it uses
entrywise nonnegative powers; it does not drop negative eigenvalues
from a quadratic-form expansion.

**Optional stronger lower bound.** Define the rational constant


$$
\xi=\frac{\sum_i\mu_if_i^2}{(\max_i f_i)^2},\qquad
\alpha_0=\xi c_0^2>0.
\tag{G17a}
$$


If $q^N\le\alpha_0/2$, the factor
$c_-\theta_-^{J_N}/2$ in (G17) can be replaced by
$\alpha_0/4$. Indeed, for every $J\ge K$, the finite restriction
has $\lambda_J\ge R>\sigma$, with every other eigenvalue in
$[-\sigma,\sigma]$, by the variational principle and compression.
Its unit nonnegative top eigenvector $e_J$ obeys
$\langle v,e_J\rangle\ge c_0$, by the same Rayleigh argument as
(G7). Since $u_J\ge\sqrt\xi v$ coordinatewise, its top projection
has squared size at least $\alpha_0$. Keeping a signed remainder,
the spectral theorem therefore gives


$$
u_J^TT_J^Nu_J
\ge\lambda_J^N\alpha_0-\sigma^N\|u_J\|^2
\ge\lambda_J^N(\alpha_0-q^N).
\tag{G17b}
$$


Applying (G16) gives the stated stronger bound for the killed
expectation. The negative remainder in (G17b) is indispensable for
odd powers. The threshold on $N$ is an explicit fixed-model
integer; the original lower bound handles every smaller $N$.

## 7. Computing a rational normalization without knowing the ground state

For $N\ge1$, choose $J_s\ge K$ with


$$
\delta_{J_s}\le R/(8N).
\tag{G18}
$$


Equation (G15) and $\lambda\le1$ imply
$0\le\lambda-\lambda_{J_s}\le2\delta_{J_s}\le R/(4N)$.
Compute a rational enclosure $[a_s,b_s]$ of $\lambda_{J_s}$ of
width at most $R/(4N)$. No square roots in the matrix entries are
needed: for a rational test value $z$,


$$
z>\lambda_{J_s}\quad\Longleftrightarrow\quad
zD_{\mu,J_s}-D_{\mu,J_s}Q_{J_s}
\text{ is positive definite}.
\tag{G19}
$$


The matrix on the right is symmetric and rational. Strict Sylvester
tests, or exact rational LDL with correct zero-pivot handling, support
bisection in $[0,1]$. At a failed positive-definiteness test, the
midpoint is a lower-side value; equality is also on that side. Exact
fraction-free determinant computation gives a polynomial bit bound.
There is no reliance on floating signs near a root.

Set


$$
s=\min\{1,b_s+2\delta_{J_s}\}.
\tag{G20}
$$


Then


$$
\lambda\le s\le\lambda+R/(2N)
\le\lambda(1+1/(2N)),\qquad
                 (\lambda/s)^N\ge1/2.
\tag{G21}
$$


For the last assertion, the binomial theorem gives
$(1+1/(2N))^N\le\sum_{k\ge0}2^{-k}=2$.
Define the positive rational number


$$
D_N=\frac{c_-}{4}(\theta_-lr)^{J_N}.
\tag{G22}
$$


Equations (G17) and (G21) imply
$L_{H,N}/s^N\ge D_N$ for all $H\ge J_N$.
When $q^N\le\alpha_0/2$, one may replace $D_N$ by the maximum
of its original value and $\alpha_0(lr)^{J_N}/8$, using (G17b).
This is a constant lower bound when both endpoints are noiseless.
The normalization is not assumed to be an exact algebraic number.
Only its rational finite-section enclosure enters the computation.

## 8. Choice of cutoff and final interval

Take $0\lt \varepsilon\le1$, and choose $H\ge J_N$ so that


$$
e_{N,H}:=(N+1)E_H^2\le\varepsilon D_N/4.
\tag{G23}
$$


The input constants are fixed, $E_H$ decays geometrically, and
$\log D_N^{-1}=O(\log(N+1))$. Thus a sufficient height satisfies


$$
H=O(\log(N+1)+\log(1/\varepsilon)).
\tag{G24}
$$


All height choices can be made by exact rational inequalities. Compute
(G14), with $Q_m$ replaced by $Q_m/s$, using positive directed
arithmetic to get an interval $[\ell,v]$ containing $L_{H,N}/s^N$,
with each endpoint at absolute distance at most


$$
\zeta=\varepsilon D_N/8
\tag{G25}
$$


from that exact finite value. The final output is


$$
s^N[\ell,v+e_{N,H}].
\tag{G26}
$$


Since $s\ge\lambda$, Theorem G3 proves inclusion. In addition,
$\ell\ge D_N-\zeta\ge D_N/2$, and the interval width is at most
$2\zeta+e_{N,H}\le\varepsilon D_N/2$. Its relative width is therefore
at most $\varepsilon$. This completes the mathematical certificate.

For $N=0$, the path has one coordinate and both endpoint gaps vanish.
Return $Z_0=1$ exactly. This is the only small-length fallback required;
the construction above includes every $N\ge1$.

## 9. Full bit complexity, including conservative directed rounding

The following deliberately conservative bound suffices for polynomial
complexity. It is not claimed to be an optimal implementation.

Let $d=H+1$. For every finite restriction and every integer $k\ge0$,
reversible similarity and $\|T_m/s\|_2\le1$ imply


$$
\|(Q_m/s)^k\|_\infty
\le\sqrt d\sqrt{\max_{i\le m}\mu_i/\min_{i\le m}\mu_i}
\le\frac{d}{c_-\theta_-^H}.
\tag{G27}
$$


Take $B=\max\{2,1/R,d/(c_-\theta_-^H)\}$. Every exact scalar
intermediate in nonnegative binary matrix powering, its nonnegative
partial dot products, and the finite Abel sum can be bounded by $B$.
For example, each product or partial sum in a matrix product is at most
the corresponding entry of the exact next matrix power, bounded by
(G27). Boundary vectors have nonnegative entries at most one and left
mass at most one. The exact normalized ceiling terms are at most one
by the symmetric-operator norm bound. The positive Abel partial sums
are at most the final killed expectation, itself at most one.

An explicit safe upper bound on the number of scalar arithmetic
operations in one complete circuit is


$$
M_H=32d^4(\lceil\log_2(N+1)\rceil+2),
\tag{G28}
$$


enlarging it if the implementation uses a less efficient circuit.
Construct all exact rational finite inputs first. Round each input and
each addition or multiplication outward to a dyadic grid $2^{-P}$,
using separate lower and upper executions. Lower values remain
nonnegative. If errors at previous nodes are at most $E\le1$, a
new product has error at most $(2B+1)E+2^{-P}$; an addition has
error at most $2E+2^{-P}$, and input rounding at most $2^{-P}$.
Induction through the circuit is therefore bounded by


$$
2^{-P}(2B+3)^{M_H}.
\tag{G29}
$$


Choose the integer $P$ so that this quantity is at most $\zeta$.
Since $\zeta\le1$, the same bound closes the condition $E\le1$
at every intermediate node. Both final endpoint errors are at most
$\zeta$, as required in Section 8.

Here $\log B=O(H)$, \(\log\zeta^{-1}=O(\log(N+1)+
\log(1/\varepsilon))\), and $M_H$ is polynomial in $H,\log(N+1)$.
Consequently $P$, every dyadic numerator bit length, the number of
operations, and their standard integer-arithmetic cost are polynomial
in $\log(N+1)+\log(1/\varepsilon)$, for the fixed input model.
The finite generalized-eigenvalue bisection has dimension
$J_s+1=O(\log(N+1))$, needs $O(\log(N+1))$ bisection steps, and
uses rational matrices whose entry bit lengths are polynomial in
$J_s+\log(N+1)$. Exact determinant or fraction-free LDL costs are
therefore polynomial as well.

For a rational tolerance $\varepsilon=u/v\in(0,1)$ encoded with
possibly redundant input bits, read the input once and set
$k=\operatorname{bitlen}(v)-\operatorname{bitlen}(u)+1$,
$\varepsilon^{\prime}=2^{-k}$. Then
$\varepsilon^{\prime}\le\varepsilon\lt 4\varepsilon^{\prime}$; use this
dyadic tolerance throughout the arithmetic. The input-reading cost is
charged separately, and the remaining cost is polynomial in
$\log(N+1),k$. Equivalently, prescribe the dyadic tolerance directly.
The exact rational number $s^N$ is kept in factored form. Expanding
its numerator and denominator generally takes $\Theta(N)$ bits and
is neither performed nor included in the claim.

## 10. Finite-boundary birth-death corollary

Consider an irreducible reversible birth-death chain with positive
up/down rates where allowed. Beyond a fixed height $L$, let the
up/down/hold rates equal rational $p,q,d$, with
$0\lt p\lt q$, $p+q+d=1$; the finitely many boundary rates may differ.
For fixed rational $a\in(0,1]$, put
$Q_{ij}=P_{ij}a^{|i-j|}$. Its stationary mass has an exactly geometric
tail with ratio $p/q$. The prefix and tail normalization are rational.
Explicit constants in (G2) and polynomial bit generation of all finite
entries follow immediately. The bandwidth is one.

If this weighted Jacobi operator has a verified isolated Perron
eigenvalue separated in absolute value from the remaining spectrum,
it satisfies the theorem after choosing a finite nonnegative rational
Rayleigh witness above an admissible $\sigma$. Such a witness exists
by finite-support density and positivity of the Perron eigenfunction;
its one-time search is preprocessing for the fixed model. A supplied
witness makes the Rayleigh part of the certificate finite and immediately
checkable. It does not independently verify the infinite spectral-gap
condition (G4): distant sticky defects can leave the entire inspected
finite prefix unchanged while creating another eigenvalue above the
supplied remainder bound.

The constant-coefficient Jacobi tail provides a familiar way to verify
the spectral hypothesis: its essential band is
$[d-2a\sqrt{pq},d+2a\sqrt{pq}]$, and finitely many boundary equations
reduce exterior eigenvalues to a finite algebraic root problem.
Every negative exterior eigenvalue must be checked too. The theorem
does not replace that check by a positive-spectrum assumption.

More generally the theorem applies even without an eventually constant
tail, provided the explicit rational finite-entry, mass-envelope, and
absolute-gap inputs hold. It gives the finite-boundary extension without solving the perturbed
Perron recurrence or assuming an exact Doob transform is available.

## 11. A boundary-perturbed example with negative spectrum

Let


$$
P_{0,0}=3/4,\ P_{0,1}=1/4;\qquad
P_{1,0}=3/4,\ P_{1,2}=1/4;\qquad
P_{i,i-1}=2/3,\ P_{i,i+1}=1/3\quad(i\ge2),
\tag{G30}
$$


with all omitted entries zero. It has stationary law


$$
\mu_0=12/19,\quad\mu_1=4/19,\quad
\mu_i=(6/19)2^{-i}\quad(i\ge2).
\tag{G31}
$$


Take $a=3/4$. The symmetrized off-diagonals are
$3\sqrt3/16,\sqrt6/8,\sqrt2/4,\sqrt2/4,\ldots$, and the only
nonzero diagonal is $T_{00}=3/4$. The off-diagonal operator has norm
at most $18/25$: use
$3\sqrt3/16\lt 21/64$, $\sqrt6/8\lt 5/16$,
and $\sqrt2/4\lt 9/25$, then bound every row sum by $18/25$.
Deleting coordinate zero also leaves norm at most $18/25$.
Hence there is no spectrum below $-18/25$, and at most one spectral
point above $18/25$. The Rayleigh value at coordinate zero alone is
$3/4>18/25$, already establishing the required isolated top.
A four-coordinate rational witness $f_i=2^{-i}$, $0\le i\le3$,
improves the constants: $R=2934/3355$, $q=671/815$, and
$c_0=7/10$ is valid because
$(R-\sigma)/(1-\sigma)=2592/4697>49/100$.
These rational identities are recorded by `verify_general_certificate.py`.

Negative spectrum is present: the Rayleigh quotient of
$(e_i-e_{i+1})/\sqrt2$ for $i\ge2$ is $-\sqrt2/4\lt 0$.
Thus a PSD proof would not cover this example. Valid mass constants are
$c_-=6/19,\theta_-=1/2,C_+=1,r_+=3/4$.
This example changes two boundary layers and is not the exact geometric
eigenvector case of the inherited Part II.

## 12. Related methods and scope

The inherited paper already supplies two certified evaluators for its
two specific kernels. The present theorem gives sufficient conditions for
a larger banded reversible class. Transfer matrices, binary powering, the
Rayleigh principle, positive interval arithmetic, finite-section spectral
approximation, and gapped spectral localization are established methods.

A directly relevant source for the last mechanism is M. Benzi,
P. Boito, and N. Razouk, “Decay Properties of Spectral Projectors with
Applications to Electronic Structure,” SIAM Review 55(1), 3--64 (2013),
DOI [10.1137/100814019](https://doi.org/10.1137/100814019).
Publisher metadata and an author-hosted full text were found during this
development; no exhaustive theorem-by-theorem priority certification has
been completed. The primary candidate increment is the positive relative
certificate for the endpoint-maximum path functional, with a computable
normalization and full infinite-tail/rounding/bit bound under one set of
checkable hypotheses.

The hypotheses and output convention are essential: (G4) is an absolute,
not merely one-sided, gap; bandwidth is bounded; and a lower stationary-mass
envelope is supplied. The complexity bound holds for each fixed model.
Zero endpoint decay rates and odd powers with negative spectrum are included
by the stated arguments. The finite-section normalization and factored
output must be retained, and killed paths must be distinguished from a
capped or reflected chain. No extension after dropping these hypotheses
or changing these conventions is asserted.


# Part V. Retained baseline with complete proofs


## Abstract

Retaining the endpoint qubits of a swap-ASAP repeater chain introduces the
maximum of all preparation times into the accumulated memory noise. A sharp
long-chain equivalent can have a large finite-size error, while a probability
tail bound can be uninformative for an exponentially small mean coherence.
We give a deterministic two-sided relative approximation method for this
observable. Killing preparation times above a finite height gives a lower
bound; capping them at that height gives an upper bound. For independent
preparation with a known exponential tail envelope, an explicit argument
proves that the required height is
$O(\log(n+1)+\log(1/\varepsilon))$. For fixed positive rational
geometric or negative-binomial parameters, certified spectral scaling and
positive directed arithmetic yield polynomial bit complexity in these two
logarithms, with a factored representation of the exponentially small answer.

The method includes asymmetric and zero endpoint-noise rates and does not
select a branch of an asymptotic phase diagram. An executed three-stage,
1,000,001-link certificate has relative width below
$6.079\times10^{-17}$. A separate sixteen-link example determines the
endpoint retention threshold for mean Bell fidelity 0.9 with a bracket of
width below $10^{-7}$.

We also analyze a specified spatially correlated preparation law, whose
transfer operator is a noncompact reflected birth-death Jacobi operator.
Classical finite-strip spectral formulas are explicitly attributed. The
maximum-penalized expectation has a complete endpoint asymptotic, with an
upper-boundary factor that cannot be discarded in the supercritical regime.
A different positive-sum certificate handles this correlated model. Relative
to ideal endpoint memories, a positive asymptotic coherence fraction is
maintained exactly when the sum of endpoint decay rates is of order at most
$1/\log n$. The previously established independent-readiness asymptotic
theory, including polynomial tails multiplying the exponential and its
critical window, is retained with its proofs in Part III.

All physical statements concern the specified ideal swapping and pure phase
noise models. The correlated preparation law is an explicit mathematical
assumption, not a free preparation protocol. No capacity, optimized key rate,
experimental performance, or external peer-review result is asserted.

## Reading map and relation to previous results

Part I is the finite relative-certification result. It states the probability
model, proves the cutoff and arithmetic bounds, and gives exact certificate
semantics. Part II develops the distinct correlated model, including the
infinite-tail certificate and the retained-memory criterion. Part III retains
the complete independent-readiness asymptotic development. Equation labels
$Cj$ belong to Part I, labels $Mj$ to Part II, and labels such as
$(3.9)$ to the retained Part III. Numbered section references within each
part are local to that part unless another part is named.

Goodenough, Coopmans and Towsley [GCT25] give generating functions and sharp
approximations for swap-ASAP noise and identify retained endpoint memories as
an analytical extension. The present certified evaluator does not claim to
solve their full endpoint generating-function problem. Brand, Coopmans and
Elkouss [BCE20] already give efficient waiting-time and fidelity algorithms
for long repeater chains. Thus finite transfer calculations, time truncation,
and efficient evaluation themselves are inherited tools. The contribution
here is the complete relative guarantee for the stated retained-endpoint
observable, including its infinite-support error, normalization, rounding,
and effective resource bound. Kamin et al. [KSSV23] provide another direct
antecedent for finite memory and rate analysis.

The solvable Jacobi ingredients of Part II have close predecessors in the
Motzkin slit models of Brak et al. [BIRW07], the height-restricted meanders
with arbitrary initial and final heights and wall-event markers studied by
Polychronakos [P22], and the half-line birth-death spectra reviewed by
Doliwa and Siemaszko [DS24]. Logarithmic reflected-walk maxima are also
classical; see Hansen [H06, Example 2.7] and the earlier results cited there.
The additional work in Part II is the all-ceiling endpoint-maximum
functional, the transfer to its endpoint-tilted path law, and a complete
finite certificate. These established finite-strip and extreme-value
mechanisms are not counted as new results. The iid and correlated finite
certificates use different upper-tail arguments. The capped Markov history
is not silently replaced by a Markov chain reflected at the cutoff.

The fixed-protocol objective differs from the swapping optimization of
Shchukin and van Loock [SV22]. The latter result is not subsumed here.
Finite literature searches do not establish worldwide priority.

## Part I. Finite relative certification

### I.1. Setting and the finite squeeze

Let $n \ge  1$, let $\mu_i > 0$ be a probability mass function on the nonnegative integers, and let $0 \lt  a,l,r \le  1$. For a path $x=(x_1,...,x_n)$ write


$$
W(x)=a^{\sum_{i=1}^{n-1}|x_i-x_{i+1}|}
l^{\max_i x_i-x_1}r^{\max_i x_i-x_n},\qquad
Z_n=\sum_x W(x)\prod_i\mu_{x_i}.
$$


These parameters are $a=e^{-\alpha}$, $l=e^{-\beta_L}$, $r=e^{-\beta_R}$. Let


$$
\tau_H=\sum_{i>H}\mu_i,\quad
p^{(H)}_i=\mu_i\; (0\le i\le H),\quad
\widehat p^{(H)}_i=\begin{cases}\mu_i&i\lt H,\\\mu_H+\tau_H&i=H.\end{cases}
$$


For a finite nonnegative mass vector $p$, without requiring normalization, let $Z_n[p]$ be the same finite path polynomial. Define


$$
L_H=Z_n[p^{(H)}],\qquad U_H=Z_n[\widehat p^{(H)}].
$$


**Theorem C1 (monotone, relative-error finite enclosure).** For every $H \ge  0$,


$$
0\lt \mu_0^n\le L_H\le L_{H+1}\le Z_n\le U_{H+1}\le U_H\le1.
\tag{C1}
$$


Both endpoints tend to $Z_n$ as $H \to  \infty$. Consequently $U_H/L_H \to  1$, and for every prescribed positive relative tolerance there exists a finite successful cutoff. This result makes no tail assumption and does not use a spectral approximation.

**Proof.** The lower quantity is exactly $E[W(X); \max X_i \le  H]$, so monotone convergence gives the lower assertions; the all-zero path gives strict positivity. Set $f_H(t)=\min(t,H)$. This nondecreasing contraction satisfies


$$
|f_H(x)-f_H(y)|\le |x-y|,\quad
f_H(M)-f_H(x)\le M-x\quad (M\ge x).
$$


Thus $W(f_H(X)) \ge  W(X)$. Independent clipping produces exactly the probability vector $\widehat p^{(H)}$, proving the upper bound. As $H$ increases, each clipped difference and each clipped maximum gap increases monotonically to its true value, hence $W(f_H(X))$ decreases to $W(X)$. Dominated convergence proves convergence and upper monotonicity. Division by the strictly positive $Z_n$ yields the relative assertion. $\square$

This is stronger than the absolute probability tail bound $n \tau_H$: it compares two exactly specified, finite expectations at the same exponentially small coherence scale. It does not itself claim that a chosen cutoff is sufficient; the ratio must actually be certified, or the sufficient cutoff theorem below applied.

### I.2. Finite transfer computation

Set $N=n-1$, $t=lr$. For a finite mass vector $p$ on $0,...,m$ let


$$
(T_p)_{ij}=p_j a^{|i-j|},\quad
(f_{p,m})_i=p_i l^{m-i},\quad(g_m)_i=r^{m-i},
$$



$$
S_m[p]=f_{p,m}^{T}T_p^N g_m.
$$


Multiplying along paths shows


$$
S_m[p]=\sum_{x\in\{0,...,m\}^n}
\Big(\prod_i p_{x_i}\Big)a^{V(x)}l^{m-x_1}r^{m-x_n}.
$$


Abel summation, or the finite identity $(1-t)\sum_{m=M}^{H-1}t^{m-M}+t^{H-M}=1$, gives


$$
L_H=(1-t)\sum_{m=0}^{H-1}S_m[p^{(m)}]+S_H[p^{(H)}],
\tag{C2}
$$



$$
U_H=(1-t)\sum_{m=0}^{H-1}S_m[p^{(m)}]+S_H[\widehat p^{(H)}].
\tag{C3}
$$


The formulas include $t=1$: the sum vanishes and only the terminal matrix expression remains. In particular,


$$
U_H-L_H=S_H[\widehat p^{(H)}]-S_H[p^{(H)}].
\tag{C4}
$$


Binary powering computes the finite expressions with $O((H+1)^4 \log(n+1))$ nonnegative scalar additions and multiplications. This is an arithmetic-operation count, not on its own a bound on bit complexity. Positive directed rounding preserves the enclosure.

### I.3. An explicit relative cutoff bound with no inverse-coherence factor

Use the symmetric matrix $K_p=(\sqrt{p_i p_j}a^{|i-j|})$. For probability or subprobability vectors it is positive semidefinite and has trace at most one, because $a^{|i-j|}$ is the Gram matrix of unit vectors. Write $\widehat\lambda_H$ for the top eigenvalue of $K_{\widehat p^{(H)}}$ and $\lambda_J$ for that of $K_{p^{(J)}}$. Both are at least $\mu_0$.

**Gram perturbation fact for the pairs used below.** Compare the law capped at $H$ with the subprobability law killed above $J$, embedded in the same coordinates, where $0 \le  J \le  H$. The associated kernels differ in operator norm by at most $2 \sqrt{\tau_J}$. This statement is not a comparison of the full infinite law with its capped version. Indeed form the synthesis maps $F_p e_i=\sqrt{p_i} g_i$ for the unit Gram vectors. Their operator norms are at most their Hilbert--Schmidt norms, which are at most one. For this specific pair the squared Hilbert--Schmidt norm of their difference is at most $\tau_J$, as verified immediately below. Therefore, writing $\tau=\tau_J$,


$$
\|F_p^*F_p-F_q^*F_q\|
\le (\|F_p\|+\|F_q\|)\|F_p-F_q\|
\le2\sqrt\tau.
$$


For $K_{\widehat p^{(H)}}$ versus embedded $K_{p^{(J)}}$ with $J\lt H$, the squared norm is exactly the total capped mass above $J$, namely $\tau_J$. For $J=H$ it is $(\sqrt{\mu_H+\tau_H}-\sqrt{\mu_H})^2 \le  \tau_H$. Thus the same bound covers both cases.

For compact formulas below retain the weaker constant 3, to keep all sufficient conditions uniform.

**Theorem C2 (explicit relative error).** Let $n\ge 2$, $N=n-1$, and choose integers $0 \le  J \le  H$ with


$$
3N\sqrt{\tau_J}/\mu_0\le1.
\tag{C5}
$$


Writing $b=-\log(lr) \ge 0$, one has


$$
0\le\frac{U_H-L_H}{L_H}
\le\frac{e^{bJ+1}}{\mu_0}
\left(2+\frac{3N}{\mu_0}\right)\sqrt{\tau_H}.
\tag{C6}
$$


**Proof.** The normalized boundary vectors at height $H$ are


$$
w_{L,p}(i)=\sqrt{p_i}\,l^{H-i},\qquad
w_{R,p}(i)=\sqrt{p_i}\,r^{H-i}.
$$


Their norms are at most one. Switching between capped and killed law changes each boundary vector by norm at most $\sqrt{\tau_H}$. Both symmetric matrix norms are at most $\widehat\lambda_H$; monotonicity of their nonnegative entries supplies the Perron comparison. Telescoping powers and boundaries in (C4) therefore yields


$$
U_H-L_H\le\sqrt{\tau_H}
\left(2+\frac{3N}{\mu_0}\right)\widehat\lambda_H^N.
\tag{C7}
$$


In detail, the two boundary replacements contribute at most $2 \sqrt{\tau_H} \widehat\lambda_H^N$; the $N$ matrix replacements contribute at most $3N \sqrt{\tau_H} \widehat\lambda_H^{N-1}$, and $\widehat\lambda_H\ge \mu_0$ gives (C7).

The Gram perturbation fact and the Rayleigh principle give


$$
\widehat\lambda_H\le\lambda_J+3\sqrt{\tau_J},\qquad
(\widehat\lambda_H/\lambda_J)^N\le e.
\tag{C8}
$$


For the lower bound, restrict to all coordinates at most $J$. On this set the endpoint multiplier is at least $e^{-bJ}$. Set $u=(\sqrt{\mu_i})_{i\le J}$ and let $h\ge 0$ be a unit top eigenvector of $K_{p^{(J)}}$. Positive semidefiniteness gives


$$
L_H\ge e^{-bJ}u^TK_{p(J)}^Nu
\ge e^{-bJ}\lambda_J^N\langle u,h\rangle^2.
$$


Entrywise $K_{p^{(J)}}\le uu^T$, because $a\le 1$. Taking its quadratic form at the nonnegative $h$ implies $\lambda_J \le  \langle u,h\rangle^2$. Consequently


$$
L_H\ge\mu_0 e^{-bJ}\lambda_J^N.
\tag{C9}
$$


Combine (C7)--(C9). No lower bound of the form $\mu_0^n$ is used in this comparison, and no $1/Z_n$ occurs in (C6). $\square$

**Corollary C3 (logarithmic cutoff).** Suppose $\tau_m \le  A \exp(-\rho m)$ for known positive $A,\rho$. A sufficient choice is


$$
J=\max\left\{0,\left\lceil\frac{\log A+2\log(3N/\mu_0)}{\rho}\right\rceil\right\},
$$



$$
H\ge\max\left\{J,\left\lceil\frac{2}{\rho}
\left[bJ+1+\tfrac12\log A+
\log\frac{2+3N/\mu_0}{\mu_0\varepsilon}\right]\right\rceil\right\}
\tag{C10}
$$


to achieve $U_H/L_H \le  1+\varepsilon$. For fixed model parameters, this is $H=O(\log(n+1)+\log(1/\varepsilon))$. An exponential-polynomial tail satisfies an exponential envelope at any strictly smaller exponent; explicit exponential moments provide checkable constants. For a negative-binomial law with $k$ stages and parameter $q$, any rational $v$ with $1\lt v\lt 1/q$ gives


$$
\tau_H\le v^{-(H+1)}\left(\frac{1-q}{1-qv}\right)^k.
$$


The cutoff guarantee is deliberately conservative. The computed C1 ratio is normally far tighter.

For rational inputs one need not evaluate the logarithms or square roots in the displayed sufficient choices. Increment $J$ until the exact rational comparison $9N^2 \tau_J \le  \mu_0^2$ holds, then increment $H\ge J$ until


$$
9\tau_H\left(2+3N/\mu_0\right)^2
\le\varepsilon^2\mu_0^2(lr)^{2J}.
\tag{C10a}
$$


Since $e\lt 3$, this also suffices in (C6). The exponential envelope bounds the number of increments by the same logarithmic order. These exact comparisons remove transcendental evaluation from the cutoff algorithm.

### I.4. Certified normalization and bit complexity

The following argument supplies a sufficient computational regime. The files also support a faster floating heuristic for choosing a rational scale; that heuristic affects efficiency only and is never used as an inequality premise.

Throughout this section take $n \ge  2$ and $N=n-1 \ge  1$, rational input parameters, and finite masses. The separate case $n=1$ has $W=1$ and $Z_1=1$ exactly and needs no eigenvalue normalization. Let $s$ be rational with


$$
\widehat\lambda_H\le s\le\widehat\lambda_H(1+1/N).
\tag{C11}
$$


There is a direct exact construction. Set $A_{ij}=a^{|i-j|}$, $D=\operatorname{diag}(\widehat p^{(H)})$. For $0\lt a\lt 1$ and $H\ge 1$,


$$
A^{-1}=\frac1{1-a^2}
\begin{pmatrix}
1&-a&&\\
-a&1+a^2&-a&\\
&\ddots&\ddots&\ddots\\
&&-a&1
\end{pmatrix}.
$$


The symmetric matrices $D^{1/2} A D^{1/2}$ and $A^{1/2} D A^{1/2}$ have the same eigenvalues (they are the two Gram matrices of the invertible product $A^{1/2}D^{1/2}$). Hence $t>\widehat\lambda_H$ exactly when $t A^{-1}-D$ is positive definite. Sylvester's criterion is the exact rational tridiagonal recurrence


$$
d_0=t/(1-a^2)-p_0,\quad
d_i=t c_i/(1-a^2)-p_i-
\frac{t^2a^2}{(1-a^2)^2d_{i-1}},
$$


with $c_i=1+a^2$ at interior indices and $c_H=1$. Stop and answer false as soon as a pivot is nonpositive. All pivots positive means $t>\widehat\lambda_H$. Bisect between $\max_i p_i$ and $\sum_i p_i=1$ until width at most $\mu_0/N$; the upper endpoint meets (C11). If a pivot is zero, the midpoint is classified on the lower side, which preserves the bracket. The cases $a=1$ and $H=0$ are rank one and exact. The implementation `certified_reference_scale` uses 32 extra bisection bits for readable numerical normalization.

Here is a conservative precision bound, avoiding an optimal rounding claim. Let $d=H+1$, let $m_*$ be the smallest strictly positive mass used in any truncated or capped matrix, and put $K=d/m_* \ge 1$. Diagonal similarity and the spectral bound (C11) imply, for every integer $j\ge 0$ and every finite matrix in the calculation,


$$
\|(T_p/s)^j\|_\infty\le K.
\tag{C12}
$$


Indeed $T_p=D_p^{-1/2}K_pD_p^{1/2}$, and a coarse Euclidean-to-maximum-norm estimate gives at most $\sqrt{d/m_*}$, which is bounded by $K$. Every exact vector intermediate with initial maximum norm at most one also has maximum norm at most $K$.

Round each positive input and each scalar product outward to a grid of width $\delta=2^{-P}$. At a matrix or matrix-vector product, if both incoming errors have induced infinity norm at most $E\le 1$, the outgoing error is at most


$$
(2K+1)E+d\delta.
\tag{C13}
$$


Use a topological ordering of all multiplications for one binary power and its final boundary contraction; there are at most $B=2\lceil\log_2(N+1)\rceil+3$ stages, and (C13) bounds each successive maximum error. Initial matrix error is at most $d \delta$. Thus the error in any such intermediate is bounded by $d \delta (2K+2)^{B+1}$. A final boundary dot product and the sum of at most $d$ terms add at most a fixed factor $4d^2$. Given final tolerance $0\lt \varepsilon\le 1$, set $\eta=\varepsilon/16$. A sufficient precision is any $P$ for which


$$
16d^3\,2^{-P}(2K+2)^{B+1}
\le \eta\mu_0(lr)^J/9.
\tag{C14}
$$


This also keeps every intermediate error below one. Under (C5),(C11), (C9) gives the normalized signal bound


$$
L_H/s^N\ge\mu_0(lr)^J/e^2>\mu_0(lr)^J/9.
\tag{C15}
$$


Use (C10) or (C10a) with truncation tolerance $\varepsilon/2$, so the exact finite endpoints satisfy $U_H \le  (1+\varepsilon/2)L_H$. Equation (C14) ensures that each computed normalized endpoint differs from its exact normalized endpoint by at most $\eta L_H/s^N$. Consequently the ratio of the outward-rounded upper endpoint to the outward-rounded lower endpoint is at most


$$
\frac{1+\varepsilon/2+\varepsilon/16}{1-\varepsilon/16}
=1+\frac{(10/16)\varepsilon}{1-\varepsilon/16}
\le1+\frac23\varepsilon\le1+\varepsilon.
\tag{C16}
$$


The last inequality uses $\varepsilon\le 1$. This is an explicit tolerance allocation; it does not rely on calling an unspecified arithmetic error "small".

For fixed positive rational $q,a,l,r$, fixed stage number, and geometric or negative-binomial readiness, all finite masses have $O(H)$ input bits (up to logarithmic combinatorial factors), and $\log K=O(H)$. The scale bisection uses $O(\log(n+1))$ rational steps; tridiagonal pivot numerators and denominators have polynomially bounded bit lengths by determinant recurrences. Equation (C14) gives


$$
P=O(H\log(n+1)+\log(1/\varepsilon)).
$$


Together with (C10), this proves a polynomial bit-operation bound in $\log(n+1)$ and $\log(1/\varepsilon)$ for this fixed rational input class, using integer multiplication and fraction operations of polynomial bit complexity. This does not assert such a bound for an arbitrary oracle-specified distribution, for noncomputable real inputs, or for the uncertified heuristic normalization mode.

### I.5. Exact directed arithmetic in the implementation

`cert_interval.py` stores interval endpoints as nonnegative integers divided by $2^P$. To multiply matrices, it forms every dot product with exact Python integer products and sums, then divides by $2^P$ using floor for the lower endpoint and ceiling for the upper endpoint. All input fractions are similarly enclosed. Because all entries and coefficients in C2--C3 are nonnegative, interval monotonicity is exact; there is no floating eigensolver in the acceptance decision.

Every reported enclosure has the precise meaning


$$
s^N\frac{I_-}{2^P}\le Z_n\le s^N\frac{I_+}{2^P}.
$$


It is unnecessary to expand the enormous rational number $s^N$. A relative certificate passes only if the exact integer inequality


$$
I_+\,\varepsilon_{\rm den}
\le I_-\,(\varepsilon_{\rm den}+\varepsilon_{\rm num})
$$


holds with $I_- > 0$. Decimal output is explicitly a display approximation, not an inequality endpoint. Coherence ratios for the same readiness/internal parameters use the same scale and exponent, so their exact rational enclosures cancel $s^N$ completely.

### I.6. Executed result and scope

At $n=1\,000\,001$, negative-binomial stages $k=3$, $q=a=1/2$, $l=r=1/4$, cutoff $H=25$, and $P=128$, the fully rational scale option gives


$$
s=219372507968038523/576460752303423488,
$$



$$
I_-=101275249632367683404237741298099,
\quad I_+=101275249632367689560092797506045.
$$


The exact quotient $(I_+-I_-)/I_-$ is below $6.079\times10^{-17}$. The displayed normalized interval is approximately

$[2.97621209552412904008454e-7, 2.97621209552412922098886e-7]$.

The raw certificate, exact scale bracket, and integer endpoints are in `cert_nb3_million_certified_scale.json`. The run took about one second in this environment; timings are observations, not complexity proofs. A distinct finite path-enumeration implementation checked 288 parameter cases and 384 cutoff-monotonicity comparisons exactly, with no failures (`cert_exact_validation.json`).

The result supplies an actual finite-chain relative certificate, including at a chain length where the old asymptotic had order-one deviations. It neither certifies the old floating evaluation of asymptotic constants nor changes the v2 long-chain proof. It concerns the specified mean-coherence observable and pure phase-noise model; it is not a quantum capacity, secret-key rate, optimal scheduling, experimental, or external peer-review claim. The certificate is a finite numerical theorem under the stated model and does not certify an asymptotic remainder.


### I.7. A finite endpoint-memory design threshold

The finite certificate supports a decision at a non-negligible output
fidelity. Fix independent geometric readiness with $q=1/2$, internal
per-step coherence retention $a=99/100$, and $n=16$. Give both endpoints
the same per-step retention $c\in(0,1]$. Define

$$
F(c)=\frac{1+E[a^{V_n}c^{2M_n-X_1-X_n}]}2.
 \tag{C17}
$$


**Proposition C4 (threshold existence, uniqueness, and certificate).**
There is one and only one $c_*\in(0,1)$ with $F(c_*)=9/10$, and

$$
\frac{10201303}{10240000}\lt c_*\lt \frac{1275163}{1280000}.
 \tag{C18}
$$

The decimal endpoints are exactly 0.99622099609375 and 0.99622109375.
The bracket width is $1/10240000$. Retention at or above the upper
endpoint guarantees the stated target, while retention at or below the
lower endpoint fails it in the same model.

**Proof.** Put $D=2M_n-X_1-X_n\ge0$. Dominated convergence proves
continuity of $E[a^{V_n}c^D]$ on $(0,1]$. It is strictly increasing:
the readiness law assigns positive probability to a path with $D>0$,
and $a^{V_n}>0$ on that path. The integer certificates at the two
rational endpoints have upper fidelity strictly below $9/10$ and
lower fidelity strictly above $9/10$, respectively. The intermediate
value theorem and strict monotonicity establish both assertions.
The complete rational interval endpoints and cross-multiplication decisions
are in `results/memory_threshold.json`; they are obtained by (C2)--(C3)
with height 45, 160 fractional bits, and exact scale one. $\square$

The target $9/10$ was fixed before refining the bracket. Coarser
certificates give $F(0.9962)\lt 0.899944910135$ and
$F(0.9963)>0.900207044212$. This is a fixed-protocol mean Bell-fidelity
requirement. It does not price a memory device or identify a secret-key rate.
For this particular sixteen-link target, the absolute probability-tail
bound $n\tau_{45}=2^{-42}$ also separates the same two bracket endpoints
from $9/10$. Thus this example demonstrates usability, not a decision
that specifically requires the new relative-error method.

## Part II. Spatially correlated preparation

### II.0. Scope and inherited methods

The independent model in Part III assumes independent link-ready times. Here adjacent ready
times form an explicitly specified stationary reflected birth–death chain.
Consequently neighboring ready times differ by at most one time step. This is
an abstract model of correlated preparation. It is **not** the probability law
of the old independent geometric-success protocol, and no cost-free procedure
for producing the correlations is asserted.

The Jacobi operator, its boundary bound state, finite-strip root equation,
and exponentially small spectral displacement belong to classical
birth–death/adsorbing Motzkin-path analysis. A directly relevant primary
source is R. Brak, G. K. Iliev, A. Rechnitzer and S. G. Whittington,
“Motzkin path models of long chain polymers in slits,” J. Phys. A:
Math. Theor. 40 (2007), 4415–4437,
DOI https://doi.org/10.1088/1751-8113/40/17/001;
author manuscript https://personal.math.ubc.ca/~andrewr/pubs/motz_slit.pdf.
Its finite-width generating functions, edge-wall spectral equations and
arbitrary endpoint matrix elements are prior machinery, not independent
original claims here.

The additional analysis concerns the complete **maximum-penalized all-ceiling
expectation**, its endpoint phases including the upper-ceiling boundary-layer
constant, a finite-chain relative-certification procedure, and a precisely
defined retained-versus-ideal endpoint-memory criterion.

### II.1. Model, parameters, and exact finite identity

Take

$$
0\lt p\lt q,\qquad p+q\le1,\qquad d=1-p-q,\qquad
 \eta=p/q\in(0,1).
$$

Let $X_0,\ldots,X_N$, where $N=n-1$, be a stationary Markov chain on
$\mathbb N_0$ with initial mass $\mu_i=(1-\eta)\eta^i$ and transitions

$$
P_{i,i+1}=p,\quad P_{i,i-1}=q,\quad P_{i,i}=d\quad(i\ge1),
 \qquad P_{0,1}=p,\quad P_{0,0}=d+q.
$$

All unlisted transitions vanish. Detailed balance is immediate from
$\mu_i p=\mu_{i+1}q$.

Fix $0\lt a\le1$, write $\alpha=-\log a$, and take finite nonnegative
endpoint rates $\beta_L,\beta_R$. Set

$$
M=\max_{0\le j\le N}X_j,\quad
 V=\sum_{j=0}^{N-1}|X_{j+1}-X_j|,\quad
 W=a^V e^{-\beta_L(M-X_0)-\beta_R(M-X_N)},\quad Z_n=E W.
$$

The same pure-phase/noisy-storage calculation as in Part III
gives mean Bell fidelity $(1+Z_n)/2$ and negativity $Z_n/2$, under
the same ideal Bell-pair and ideal instantaneous swapping assumptions.
This does not identify a secret-key rate or quantum capacity.

Let $P_a(i,j)=P(i,j)a^{|i-j|}$. The reversible symmetrization is

$$
T_{ij}=\sqrt{\mu_i/\mu_j}\,P_a(i,j),\qquad
 T=dI+tA+q|0\rangle\langle0|,\qquad t=a\sqrt{pq},
 \tag{M1}
$$

where $A$ is the nearest-neighbor adjacency operator on the half-line.
For $m\ge0$, $T_m$ denotes its principal restriction to $0,\ldots,m$.
Put $v_{\beta,m,i}=\sqrt{\mu_i}e^{\beta i}$. Then

$$
B_{m,N}=v_{\beta_L,m}^{T}T_m^N v_{\beta_R,m}
       =E[a^V e^{\beta_L X_0+\beta_R X_N};\,M\le m].
 \tag{M2}
$$

Indeed multiplying transition factors telescopes all square-root
stationary weights, leaving the original Markov path probability.

If $b=\beta_L+\beta_R>0$, Tonelli gives

$$
Z_n=(1-e^{-b})\sum_{m\ge0}e^{-bm}B_{m,N}.
 \tag{M3}
$$

For each path, the inner geometric sum starts at its actual maximum.
This is an auxiliary-ceiling expansion, not clipping the Markov chain,
not reflecting the chain at $m$, and not a timeout protocol. The
restriction $T_m$ is a **killed** restriction.

### II.2. Explicit infinite spectrum, including possible negative spectrum

Define

$$
c=a\sqrt{\eta},\qquad \rho=c^2=a^2\eta,\qquad
 \lambda=d+q+a^2p=1-p(1-a^2),\qquad
 \sigma=d+2a\sqrt{pq}.
 \tag{M4}
$$

Then $0\lt \rho\lt 1$, and

$$
\lambda-\sigma=(\sqrt q-a\sqrt p)^2>0.
 \tag{M5}
$$


**Proposition M1.** The top eigenvalue of $T$ is $\lambda$, is simple,
and has normalized positive eigenvector

$$
h_i=\sqrt{1-\rho}\,c^i.
 \tag{M6}
$$

The remaining spectrum is contained in $[d-2t,d+2t]$, so its absolute
value is at most $\sigma\lt \lambda$. In particular $\|T\|=\lambda$.
Every finite restriction has top eigenvalue $\lambda_m\lt \lambda$;
all its nonprincipal eigenvalues have absolute value at most $\sigma$.
Moreover $\|T_m\|=\lambda_m$: the finite matrix is symmetric and
entrywise nonnegative, so its Perron eigenvalue is its spectral radius.
This identity is also used in the lower-maximum bound in Lemma M6.

**Proof.**
Substitution into (M1) proves $Th=\lambda h$, both at 0 and in the
interior. The free half-line operator $dI+tA$ has spectrum
$[d-2t,d+2t]$; this follows, for example, from the sine transform.
Adding the positive rank-one operator $q|0\rangle\langle0|$ cannot
create spectrum below the lower endpoint and creates at most one
eigenvalue above the upper endpoint: on the codimension-one subspace
$x_0=0$, every Rayleigh quotient is at most $d+2t$, so the min–max
principle excludes two independent directions above that number.
The explicit eigenvalue in (M5) therefore accounts for all exterior
upper spectrum. A solution to the second-order eigenvector recurrence
with prescribed first coordinate is unique, proving simplicity.
The same rank-one min–max argument applies to each finite restriction.
The lower bound $d-2t\ge-\sigma$ uses $d\ge0$.
The full spectral norm is thus $\lambda$, even when $d-2t\lt 0$.
Strict $\lambda_m\lt \lambda$ follows because equality would make a
finite-support top eigenvector into the full eigenvector, contradicting
(M6). $\square$

This argument does not invoke compactness. The infinite operator has
essential spectrum; it is not the trace-class iid kernel.

The truncated geometric vector gives the explicit Rayleigh bound

$$
\lambda-\lambda_m
 \le {q(1-\rho)\rho^{m+1}\over1-\rho^{m+1}}.
 \tag{M7}
$$

To verify it, put $x=P_m h$. Only coordinate $m$ of
$(T_m-\lambda)x$ is nonzero, equal to $-t h_{m+1}$.
Thus

$$
\lambda-\frac{\langle x,T_mx\rangle}{\|x\|^2}
 =\frac{t h_mh_{m+1}}{1-\rho^{m+1}}
 =\frac{q(1-\rho)\rho^{m+1}}{1-\rho^{m+1}}.
$$

In particular $\lambda_m\to\lambda$.

### II.3. Finite-strip root and spectral defect

For all sufficiently large $m$, $\lambda_m>\sigma$. Define the
unique $z_m\in(0,1)$ through

$$
\lambda_m=d+t(z_m+z_m^{-1}).
$$

Since the displayed dispersion relation decreases on $(0,1)$,
$\lambda_m\lt \lambda$ implies $c\lt z_m\lt 1$, and $z_m\to c$.
The boundary equations give

$$
z_m-c=z_m^{\,2m+3}(1-cz_m).
 \tag{M8}
$$

The algebraic solution $z=1$ is extraneous because the corresponding
candidate eigenvector vanishes. Only the interior solution
associated with $\lambda_m>\sigma$ is used.

A positive unit eigenvector is

$$
h_i^{(m)}=
 A_m\{z_m^i-z_m^{2m+2-i}\},\quad 0\le i\le m,
 \tag{M9}
$$

where $A_m>0$ is fixed by unit Euclidean norm. Formula (M9) enforces
the killed condition at $m+1$; substituting the equation at 0
produces (M8).

**Proposition M2.**

$$
\lambda-\lambda_m
 =q(1-\rho)^2\rho^{m+1}\{1+o(1)\}.
 \tag{M10}
$$

Moreover $A_m\to\sqrt{1-\rho}$, $m(z_m-c)\to0$, and
$h_i^{(m)}\le C c^i$ for one constant $C$ and all $0\le i\le m$.

**Proof.**
Bound (M7) and the nonzero derivative
$t(1-c^{-2})$ show $z_m-c=O(\rho^m)$. Therefore
$(z_m/c)^{2m+3}\to1$. Equation (M8) now yields

$$
z_m-c\sim c^{2m+3}(1-c^2).
$$

First-order expansion of the dispersion relation gives (M10).
For the normalization in (M9), the exact squared unnormalized norm is

$$
\frac{(1-z_m^{2m+2})(1+z_m^{2m+4})}{1-z_m^2}
 -2(m+1)z_m^{2m+2}.
$$

It tends to $1/(1-\rho)$, proving the limit of $A_m$.
For large $m$, $(z_m/c)^i\le(z_m/c)^m$ is bounded uniformly,
and the second term in (M9) is nonnegative. This proves the asserted
uniform envelope; finitely many small restrictions are absorbed by
increasing $C$. $\square$

### II.4. The upper-ceiling boundary layer

Let

$$
C_0=\sqrt{(1-\eta)(1-\rho)},\quad
 s=-\log\rho,\quad \beta_c=-\log(a\eta),\quad
 D=\frac{q}{\lambda}(1-\rho)^2\rho .
 \tag{M11}
$$

For one endpoint, write $H_{\beta,m}=\langle v_{\beta,m},h^{(m)}\rangle$.

**Proposition M3.**

$$
H_{\beta,m}\sim A(\beta)\,
 e^{(\beta-\beta_c)_+m} m^{\,1_{\{\beta=\beta_c\}}},
 \tag{M12}
$$

where

$$
A(\beta)=
 \begin{cases}
 \displaystyle C_0/(1-e^{\beta-\beta_c}),&\beta\lt \beta_c,\\
 C_0,&\beta=\beta_c,\\
 \displaystyle
 \frac{C_0(1-\rho)}
 {(1-e^{-(\beta-\beta_c)})(1-\rho e^{-(\beta-\beta_c)})},
 &\beta>\beta_c.
 \end{cases}
 \tag{M13}
$$


**Proof.**
For $\beta\lt \beta_c$, dominated convergence follows from the uniform
bound in Proposition M2 and summability of $e^{(\beta-\beta_c)i}$.
For the critical rate, (M9) gives a sum of $m+1$ terms whose bulk
values tend uniformly to $C_0$, because
$(z_m/c)^i=1+o(1)$ uniformly on $0\le i\le m$.
The subtracted reflected term contributes only $O(1)$.
After division by $m$, the result is $C_0$.
For $\delta=\beta-\beta_c>0$, reverse the index $i=m-k$.
For each fixed $k$,

$$
e^{-\delta m}\sqrt{\mu_{m-k}}\,
 e^{\beta(m-k)}h^{(m)}_{m-k}
 \longrightarrow C_0 e^{-\delta k}(1-\rho^{k+1}).
$$

Proposition M2 bounds the terms by a constant times $e^{-\delta k}$,
so dominated convergence gives

$$
C_0\sum_{k\ge0}e^{-\delta k}(1-\rho^{k+1})
 =\frac{C_0(1-\rho)}{(1-e^{-\delta})(1-\rho e^{-\delta})}.
$$

This is (M13). $\square$

The supercritical coefficient differs from simply importing the iid
formula. The principal restriction has a genuine upper Dirichlet
boundary layer, whose factor $1-\rho^{k+1}$ remains visible when
the endpoint concentrates within $O(1)$ of the ceiling.

### II.5. Complete maximum-penalized asymptotic

Set

$$
\theta=\min(\beta_L,\beta_c)+\min(\beta_R,\beta_c),\quad
 \kappa=\theta/s,\quad k_c=1_{\{\beta_L=\beta_c\}}+
 1_{\{\beta_R=\beta_c\}},\quad
 y_N=\log(ND)/s.
$$

For $b>0$, $\kappa>0$. Define the same positive periodic lattice
function as in Part III:

$$
{\cal P}_{\kappa,s}(y)=\sum_{j\in\mathbb Z}
 \exp\{-\kappa s(j-y)-e^{-s(j-y)}\}.
 \tag{M14}
$$


**Theorem M4.** For all fixed model parameters in Section 1 with $b>0$,

$$
\boxed{\;
 Z_n=\lambda^N
 (1-e^{-b})A(\beta_L)A(\beta_R)D^{-\kappa}s^{-k_c}
 N^{-\kappa}(\log N)^{k_c}
 \{{\cal P}_{\kappa,s}(y_N)+o(1)\}.
 \;}
 \tag{M15}
$$

There is no unclaimed uniformity as $p,q,a,\beta_L,\beta_R$ approach
a boundary. The exact fixed-parameter coefficient is strictly positive.
The periodic function, including its positivity and nonconstancy, is
the lattice-summation result already proved in Part III.

**Proof.**
For each $m$, the finite spectral theorem and Proposition M1 yield

$$
B_{m,N}=\lambda_m^N H_{\beta_L,m}H_{\beta_R,m}+R_{m,N},
 \qquad
 |R_{m,N}|\le\sigma^N\|v_{\beta_L,m}\|\|v_{\beta_R,m}\|.
 \tag{M16}
$$

This bound is valid without discarding negative eigenvalues and for
both parities of $N$. Put $r=-\log\eta$ and
$u_j=\min(\beta_j,r/2)$. Then

$$
e^{-bm}\|v_{\beta_L,m}\|\|v_{\beta_R,m}\|
 \le(1-\eta)(m+1)e^{-(u_L+u_R)m}.
$$

Because $b>0$, $u_L+u_R>0$; summing (M16) in (M3) therefore gives
an error bounded by a fixed constant times $\sigma^N$.
It is negligible relative to the right side of (M15).

By (M10), $(\lambda-\lambda_m)/\lambda\sim D\rho^m$.
For $m=y_N+O(1)$,

$$
(\lambda_m/\lambda)^N
 =\exp\{-ND\rho^m+o(1)\}.
$$

Combining this with (M12) gives the local summand

$$
A(\beta_L)A(\beta_R)\,
 e^{-\theta m}m^{k_c}
 \exp\{-ND\rho^m\}\{1+o(1)\}.
$$

After extracting $(ND)^{-\kappa}(\log N/s)^{k_c}$, its sum is
precisely (M14).

To justify extending the window, (M10) and positivity of every finite
defect give one $c_1>0$ such that
$1-\lambda_m/\lambda\ge c_1\rho^m$ for every $m$.
Proposition M2 and the geometric sums in Proposition M3 give

$$
e^{-bm}H_{\beta_L,m}H_{\beta_R,m}
 \le c_2 e^{-\theta m}(m+1)^{k_c}.
$$

Thus every principal summand is bounded by
$c_2 e^{-\theta m}(m+1)^{k_c}e^{-c_1N\rho^m}$.
Above $y_N+R$, the exponential $e^{-\theta(m-y_N)}$ gives a
uniformly summable tail after normalization. Below $y_N-R$, the
factor $\exp[-c e^{s(y_N-m)}]$ dominates all remaining exponential
and polynomial factors. First take $N\to\infty$ in a fixed shifted
window, then $R\to\infty$; these two bounds complete dominated
lattice summation. $\square$

When $\beta_L=\beta_R=0$, set

$$
H_0^2=\frac{(1-\eta)(1-\rho)}{(1-a\eta)^2}.
$$

The separate spectral identity gives the stronger finite estimate

$$
\left|\frac{Z_n(0,0)}{\lambda^N}-H_0^2\right|
 \le (1-H_0^2)(\sigma/\lambda)^N.
 \tag{M17}
$$

Here $\|\sqrt\mu\|=1$, so $1-H_0^2$ is exactly the squared
nonprincipal component. At $N=0$, (M17) still holds.

### II.6. Finite-chain certificates with a controlled relative width

Write $t_j=e^{-\beta_j}$, so $0\lt t_j\le1$, $t_Lt_R\lt 1$.
For $J\ge0$, define the finite positive sum

$$
L_{J,N}=(1-t_Lt_R)\sum_{m=0}^J
 (t_Lt_R)^m\,v_{\beta_L,m}^{T}(T_m/\lambda)^N v_{\beta_R,m}.
 \tag{M18}
$$

This is not the same as the expectation restricted to $M\le J$;
it is the finite partial sum of the positive Abel series.

**Theorem M5.**

$$
L_{J,N}\le Z_n/\lambda^N\le L_{J,N}+E_J,
 \tag{M19}
$$

where, with
$u=\exp[-\min(\beta_L,r/2)-\min(\beta_R,r/2)]\lt 1$, one may take

$$
E_J=(1-t_Lt_R)(1-\eta)
 \frac{u^{J+1}\{(J+2)-(J+1)u\}}{(1-u)^2}.
 \tag{M20}
$$

For equal endpoint rates $t_L=t_R=t\lt 1$, the sharper closed bound is

$$
E_J=
 \begin{cases}
 \displaystyle
 \frac{(1-t^2)\eta^{J+2}-(1-\eta)t^{2J+4}}{\eta-t^2},
 &\eta\ne t^2,\\[6pt]
 \eta^{J+1}\{(J+2)-(J+1)\eta\},&\eta=t^2.
 \end{cases}
 \tag{M21}
$$

All three expressions are positive.

**Proof.**
The lower bound follows from (M3). For every $m$,

$$
|v_L^T(T_m/\lambda)^Nv_R|\le\|v_L\|\|v_R\|,
$$

because $\|T_m\|\le\|T\|=\lambda$. Apply the exponential envelope
from Section 5 to the omitted nonnegative series and evaluate
$\sum_{m>J}(m+1)u^m$; this gives (M20).
When the endpoints coincide, Cauchy–Schwarz uses the identical
vectors and

$$
t^{2m}\|v_{\beta,m}\|^2
 =(1-\eta)\sum_{i=0}^m\eta^i t^{2(m-i)}.
$$

Summing this finite convolution over $m>J$ gives (M21); its positivity
is also immediate from the sum before cancellation. $\square$

If directed arithmetic encloses $L_{J,N}$ in $[\ell,u]$, then

$$
\ell\le Z_n/\lambda^N\le u+E_J,\qquad
 \frac{(u+E_J)-\ell}{\ell}
\tag{M22}
$$

is a verified relative interval-width upper bound whenever $\ell>0$.
It includes rounding and the entire infinite-ceiling tail.
The bulk exponential $\lambda^N$ is kept factored out; thus small
physical coherence does not cause underflow or invalidate the
relative certificate. This is a finite-$n$ statement, not a
claimed remainder bound for (M15).

Combining (M17) and (M22) gives a finite operational certificate for

$$
R_n=\frac{Z_n(\beta_L,\beta_R)}{Z_n(0,0)},
$$

the fraction of coherence retained relative to otherwise identical
ideal endpoint memories. With
$e_N=(1-H_0^2)(\sigma/\lambda)^N\lt H_0^2$,

$$
\frac{\ell}{H_0^2+e_N}\le R_n
 \le\frac{u+E_J}{H_0^2-e_N}.
 \tag{M23}
$$

A required retained fraction $\tau$ is certified when the left
side is at least $\tau$; it is ruled out when the right side is
below $\tau$. This criterion concerns the stated mean-coherence
ratio only, and does not count preparation resources or certify a
positive key rate.

#### Stable rational evaluation

The positive Doob transform has exact transitions

$$
P^*_{i,i+1}=a^2p/\lambda,\quad
 P^*_{i,i-1}=q/\lambda,\quad
 P^*_{i,i}=d/\lambda,\quad
 P^*_{0,0}=(d+q)/\lambda.
 \tag{M24}
$$

Its rows sum to one; its finite restrictions are substochastic.
The stationary mass is $\mu_i^*=(1-\rho)\rho^i$.
This is the transform of the infinite operator before restriction;
it is not an invented reflection at the upper ceiling.

The normalized $m$-term without its factor $1-t_Lt_R$ can be
evaluated as $w^T(P_m^*)^N z$, where

$$
w_i=(1-\eta)\eta^i(t_L/a)^{m-i},
 \qquad z_i=(a t_R)^{m-i}.
 \tag{M25}
$$

The identity follows from
\(P_a/\lambda=\operatorname{diag}(a^i)P^*
\operatorname{diag}(a^{-i})\).
If $t_L\le a$, then $\sum_iw_i\le1$ and $0\le z_i\le1$;
the certificate example satisfies this condition.
For rational $p,q,a,t_L,t_R$, all operations in (M24)–(M25) are
rational. The accompanying script uses a common dyadic denominator,
rounding every nonnegative product/sum down for the lower matrix and
up for the upper matrix. Monotonicity of nonnegative arithmetic
proves interval inclusion inductively through binary exponentiation.

For $p=1/6,q=1/3,a=1/2,t_L=t_R=1/4$,

$$
\eta=1/2,\quad\rho=1/8,\quad\lambda=7/8,\quad
 H_0^2=7/9,\quad \sigma/\lambda\lt 6/7.
$$

The last rational bound follows from $\sqrt2\lt 3/2$.
With $J=60$ and 192 fractional bits, the actual integer
calculation in markov_certificate.py gives:

| $n$ | lower bound for $Z_n/\lambda^{n-1}$ | upper bound | relative interval width |
|---|---:|---:|---:|
| 10 | 0.41916650719030256622029337508593352 | 0.41916650719030256668495144900829256 | $1.109\,10^{-18}$ |
| 1000 | 0.0097977831653827066401156122104742702 | 0.0097977831653827071047736861328333134 | $4.743\,10^{-17}$ |
| 1000001 | 0.0000055320097699393298618880621559000407 | 0.0000055320097699397945199619845149431867 | $8.400\,10^{-14}$ |

The decimal columns are displays of exact rational endpoints in
markov_certificates.json, not outward-rounded decimal replacements.
Use those rational endpoints for strict comparisons. At the
million-link point the retained fraction is tightly enclosed near
$7.112583989922\,10^{-6}$. The total coherence still contains
$(7/8)^{1000000}$; no usable macroscopic entanglement claim follows
from presenting the normalized value.

The stored rational endpoints include the entire omitted-ceiling bound and every directed-rounding operation.
The separate exact path-enumeration script markov_verify_exact.py
has also been run: 100 path-versus-Doob partial-Abel identities,
24 finite Rayleigh-defect identities, 44 exact eigenvector equations,
and 5 directed-interval inclusions all passed (173 checks total).
The cases include asymmetric endpoints, one noiseless endpoint,
zero internal damping, and a nonlazy chain with possible negative
spectrum. These finite checks do not prove the asymptotic theorem.

### II.7. Sharp endpoint-memory scaling for a specified retained fraction

Let $Q_N^0$ be the path law weighted only by internal coherence,
$dQ_N^0/dP=a^V/Z_n(0,0)$.

**Lemma M6.**

$$
M/\log N\longrightarrow1/s,\qquad
 X_0/\log N\longrightarrow0,\qquad X_N/\log N\longrightarrow0
 \quad\hbox{in }Q_N^0\hbox{-probability}.
 \tag{M26}
$$


**Proof.**
The exact Doob representation is

$$
E_P[a^V F]/\lambda^N
 =\frac{1-\eta}{1-\rho}
 E_{P^*,\mu^*}[g(X_0)g(X_N)F],\qquad g(i)=a^{-i}.
 \tag{M27}
$$

It follows either by multiplying (M24), or from the similarity in
(M25). The expectation in the denominator of the resulting weighted
probability is at least one, because $g\ge1$.

First suppose $a\lt 1$. Define

$$
\gamma=\frac{d+a(p+q)}{\lambda}\lt 1,\quad
 B=\frac{q(1-a)}{\lambda},\quad
 C=\frac{B}{1-\gamma}.
$$

The inequality $\gamma\lt 1$ is equivalent to
$(1-a)(q-ap)>0$. Direct evaluation of $P^*g$ gives

$$
P^*g\le\gamma g+B{\bf1}_{\{0\}},\qquad
 E_i g(X_k)\le\gamma^k g(i)+C.
 \tag{M28}
$$

By reversibility, conditional on $X_k=i$ under the stationary
$P^*$ chain, past and future are independent and have those same
conditional expectations. Thus

$$
E[g(X_0)g(X_N);\,X_k>m]
 \le \gamma^N A_2(m)
  +C(\gamma^k+\gamma^{N-k})A_1(m)+C^2A_0(m),
 \tag{M29}
$$

where the geometric tail sums are

$$
A_2(m)=\frac{1-\rho}{1-\eta}\eta^{m+1},\quad
 A_1(m)=\frac{1-\rho}{1-a\eta}(a\eta)^{m+1},\quad
 A_0(m)=\rho^{m+1}.
$$

Summing (M29) over $k=0,\ldots,N$ proves

$$
Q_N^0(M>m)\le
 (N+1)\gamma^N A_2(m)
 +\frac{2C}{1-\gamma}A_1(m)
 +(N+1)C^2A_0(m).
 \tag{M30}
$$

For $m=\lfloor(1+\varepsilon)\log N/s\rfloor$, all three
terms tend to zero. The same one-time bound (M29) with $k=0,N$
proves tightness of both endpoints, uniformly for large $N$.

For the lower maximum tail, (M2) at zero endpoint rates gives

$$
Q_N^0(M\le m)
 =\frac{v_{0,m}^T T_m^N v_{0,m}}{Z_n(0,0)}
 \le \frac{\lambda_m^N}{Z_n(0,0)}.
$$

Proposition M2 and (M17) make this tend to zero at
$m=\lfloor(1-\varepsilon)\log N/s\rfloor$.
When $a=1$, $g=1$, $Q_N^0=P$, and the upper bound is simply
$(N+1)\eta^{m+1}$; the same spectral lower-tail argument applies.
This proves (M26). $\square$

**Theorem M7.** Allow the endpoint rates to depend on $n$, retaining
nonnegativity, and set $b_n=\beta_L(n)+\beta_R(n)$. If
$b_n\log n\to u\in[0,\infty]$, then

$$
\boxed{\quad
 \frac{Z_n(\beta_L(n),\beta_R(n))}{Z_n(0,0)}
 \longrightarrow e^{-u/s},\quad e^{-\infty}=0.
 \quad}
 \tag{M31}
$$

In particular a positive asymptotic lower bound on the retained
fraction holds if and only if $b_n\log n$ is eventually bounded.

**Proof.**
Under $Q_N^0$, both gaps
$(M-X_0)/\log n$ and $(M-X_N)/\log n$ tend in probability to
$1/s$. Their convex combination with weights
$\beta_L/b_n,\beta_R/b_n$ has the same limit, even if those weights
vary with $n$; this follows by bounding the combination between
the minimum and maximum of the two gaps. If $b_n\log n\to u\lt \infty$,
the endpoint multiplier converges in probability to $e^{-u/s}$.
It is between zero and one, so its expectation converges as well.
If $b_n\log n\to\infty$, on a set whose $Q_N^0$-probability
tends to one the multiplier is at most
$\exp[-b_n\log n/(2s)]$, and the expectation tends to zero.

If $b_n\log n$ is eventually bounded by $K$, tightness of
$M/\log n$ supplies $A\lt \infty$ and $c>0$ such that
$Q_N^0(M\le A\log n)\ge c$ eventually; hence the ratio is at
least $c e^{-AK}>0$. Conversely an unbounded sequence has a
subsequence tending to infinity, along which the previous argument
forces the ratio to zero. $\square$

Writing $\beta_j=1/T_j$ in units of the model's time step,
the criterion is
$(T_L^{-1}+T_R^{-1})\log n=O(1)$.
For a convergent scaled budget, a target limiting fraction
$\tau\in(0,1)$ corresponds to
$u\le-s\log\tau$. This is a requirement relative to ideal endpoints,
not a statement that the internally noisy chain itself preserves a
fixed absolute fidelity advantage.

### II.8. A rigorously delimited comparison with independent preparation

There is one model-comparison statement that does not require
calling the correlations free resources. Suppose in addition

$$
\delta=d-2\sqrt{pq}>0,\qquad a\lt 1.
$$

Let $K$ be Part III's iid transfer operator for the
same geometric marginal $\mu$, and let $\lambda_{\rm iid}$
be its top eigenvalue.

**Proposition M8.**

$$
\lambda_{\rm iid}
 \le\frac{\lambda-\delta}{1-\delta}\lt \lambda.
 \tag{M32}
$$


**Proof.**
Let $S$ be the reversible symmetrization of the unweighted
birth–death transition matrix. Its unit top eigenvector is
$v=\sqrt\mu$, its top eigenvalue is one, and all other spectral
values are at least $\delta$. Therefore

$$
S\ge\delta I+(1-\delta)|v\rangle\langle v|
$$

as quadratic forms. Entrywise multiplication by the positive
semidefinite kernel $a^{|i-j|}$ preserves this inequality on every
finite principal matrix by the Schur product theorem. Passing
to finitely supported test vectors gives

$$
T\ge\delta I+(1-\delta)K.
$$

Evaluate at a top unit vector of $K$:
$\lambda\ge\delta+(1-\delta)\lambda_{\rm iid}$.
Since $\lambda\lt 1$ and $0\lt \delta\lt 1$, rearrangement proves (M32).
$\square$

Theorem M4 and the iid theorem in Part III then show exponentially larger
mean coherence in this stated correlated law than in the iid law,
for any fixed identical nonnegative endpoint rates: both have the
same boundary exponents and logarithmic factors, while the bulk
rates satisfy (M32). Their lattice phases and prefactors differ
and remain bounded above and below by positive constants.
This is a comparison of two fully specified stochastic laws with
the same one-link marginal. It does not price the resources needed
to create spatial correlations, and does not imply a universal
ordering for arbitrary correlated laws.


## Part III. Retained independent-readiness asymptotic theory

### III.1. Research question and relation to earlier work

In a repeater chain, successful elementary pairs must wait for
neighboring links. If the end users retain their qubits until the
entire chain is complete, their storage intervals depend on the
maximum of all ready times. The internal waiting cost is local along
the chain; the endpoint cost involves a global maximum. Our question
is how this maximum changes the sharp large-$n$ mean coherence.

The distinction matters even when the exponential decay rate is already
known: two formulas with the same exponential rate can differ by an
unbounded power of $n$, or by critical powers of $\log n$. This
manuscript quantifies that distinction for a specified model. It does
not establish a hardware advantage or optimize a protocol.

Goodenough, Coopmans, and Towsley [GCT25] give all-length internal-noise
generating functions and exponentially accurate approximations. They
explicitly write the endpoint factor on page 6 before dropping it in
their main analytic treatment. Their discussion identifies the analytic
endpoint extension as a remaining direction. Kamin et al. [KSSV23]
already distinguish immediate endpoint measurement from retained
endpoint storage and analyze finite chains. Thus neither endpoint
noise nor the adjacent-difference cost is introduced here.

The transfer-matrix relationship with solid-on-solid height models is
also established, including in [GCT25]. Owczarek and Prellberg [OP93]
analyze fields, surface interactions, and endpoint-height fugacities.
Our claim is confined to the exact maximum-penalized boundary
asymptotic, its distributional mechanism, and the general tail class
specified below. Classical spectral theory, extreme-value ideas,
lattice summation, and the Gamma function are not claimed as inventions.

A related optimization result is due to Shchukin and van Loock [SV22].
They optimize raw waiting time with probabilistic swaps and include
classical communication. We instead fix a deterministic instantaneous
protocol and analyze endpoint coherence. Neither theorem subsumes the
other.

### III.2. Model and observable

#### III.2.1 Ready times and protocol

Let $\mu=(\mu_i)_{i\ge0}$ be a probability mass function with
$\mu_i>0$ for every $i$. Let $X_1,\ldots,X_n$ be independent
with this law. The physical ready time is $X_i+d_0$, with a common
fixed positive integer shift $d_0$. Put


$$
M_n=\max_{1\le i\le n}X_i,\qquad
 V_n=\sum_{i=1}^{n-1}|X_i-X_{i+1}|.
 \tag{2.1}
$$


Every link is prepared in parallel, successful links are held, and
adjacent available pairs are swapped immediately. Swaps succeed
deterministically and take no time. A new independent cycle starts only
after the full chain is ready. There is no cutoff, purification,
error-correcting code, extra acknowledgement delay, or regeneration of
an already successful link within a cycle.

Every successfully prepared elementary link is assumed to be an ideal
Bell pair. Only storage after its ready time is noisy in this model;
preparation-side noise and imperfect local swap operations are excluded.

For the principal asymptotic we assume


$$
\mu_i\sim C_0\,i^\nu q^i\quad(i\to\infty),\qquad
 C_0>0,\quad 0\lt q\lt 1,\quad \nu\ge0.
 \tag{2.2}
$$


This is a tail condition only; it does not assign a meaning to
$0^\nu$, or restrict a finite prefix beyond positivity.
Examples include the geometric law and the negative-binomial law.
The spectral result in Section 5 needs only positivity and summability.

#### III.2.2 Phase damping and end-state interpretation

Let $\alpha\ge0$ be the internal coherence-decay rate per stored-qubit
time step, and let $\beta_L,\beta_R\ge0$ be the endpoint rates.
Define


$$
W_n=\exp\{-\alpha V_n-\beta_L(M_n-X_1)-\beta_R(M_n-X_n)\},
 \qquad Z_n=\mathbb E W_n.
 \tag{2.3}
$$


At an intermediate node the earlier qubit waits for exactly the
difference between its two incident ready times. Its two qubits are
then consumed by a Bell measurement. The endpoint qubits instead
survive until the maximum ready time. In the pure phase-noise model,
independent phase flips multiply their coherence factors under
ideal swapping. This follows either by tracking the parity of
independent $Z$ flips through Bell measurements or by composing their
two-component Bell-diagonal distributions.

After correction of the ideal Pauli frame, the averaged output is


$$
\bar\rho_n=
 \frac{1+Z_n}{2}|\Phi^+\rangle\langle\Phi^+|
 +\frac{1-Z_n}{2}|\Phi^-\rangle\langle\Phi^-|.
 \tag{2.4}
$$


In the computational basis this state has diagonal entries
$1/2,0,0,1/2$ and off-diagonal entries $Z_n/2$ between
$|00\rangle$ and $|11\rangle$.
Consequently its Bell fidelity is $(1+Z_n)/2$, and its partial
transpose has eigenvalues $1/2,1/2,Z_n/2,-Z_n/2$. Its negativity is
$Z_n/2$. In particular, $Z_n$ is a coherence, not the fidelity
itself. These identities are specific to pure phase noise.

The asymptotic limit keeps the ready-time law and all per-step rates
fixed. Increasing the number of links at a fixed total geographic
distance would change these parameters and is a different limit.

### III.3. Main theorems

#### III.3.1 Constants and the periodic function

Write


$$
r=-\log q,\quad a=e^{-\alpha},\quad
 \rho=qa^2,\quad s=-\log\rho=r+2\alpha,\quad
 \beta_c=r+\alpha.
 \tag{3.1}
$$


On the real Hilbert space $\ell^2(\mathbb N_0)$, set


$$
K_{ij}=\sqrt{\mu_i\mu_j}\,a^{|i-j|}.
 \tag{3.2}
$$


Let $\lambda>0$ be its simple largest eigenvalue and $h>0$ its
unit eigenvector. Section 5 proves the existence of


$$
c=\lim_{i\to\infty}\frac{h_i}{\sqrt{\mu_i}a^i}>0,\qquad
 D=\frac{c^2C_0\rho}{1-\rho}>0.
 \tag{3.3}
$$


For an endpoint rate define


$$
A(\beta)=
 \begin{cases}
  \displaystyle\sum_{i\ge0}\sqrt{\mu_i}e^{\beta i}h_i,
      &\beta\lt \beta_c,\\[3pt]
  \displaystyle cC_0/(\nu+1),&\beta=\beta_c,\\[3pt]
  \displaystyle cC_0/(1-e^{-(\beta-\beta_c)}),&\beta>\beta_c .
 \end{cases}
 \tag{3.4}
$$


Every series or constant in (3.4) is positive and finite in its stated
range. Suppose $b=\beta_L+\beta_R>0$. Put


$$
\theta=\min(\beta_L,\beta_c)+\min(\beta_R,\beta_c),
 \qquad \kappa=\theta/s>0,
 \tag{3.5}
$$



$$
k_c=\#\{j\in\{L,R\}:\beta_j=\beta_c\},\quad
 k_+=\#\{j\in\{L,R\}:\beta_j>\beta_c\},\quad
 g=(\nu+1)k_c+\nu k_+.
 \tag{3.6}
$$


For $N=n-1>1$, set $L=\log N$ and


$$
y_N=\frac{L+\nu\log L+\log D-\nu\log s}{s}.
 \tag{3.7}
$$


The universal lattice function is


$$
\mathcal P_{\kappa,s}(x)=
 \sum_{j\in\mathbb Z}
 \exp\{-\kappa s(j-x)-e^{-s(j-x)}\}.
 \tag{3.8}
$$


#### III.3.2 Sharp coherence asymptotic

**Theorem 3.1.** Under (2.2), for every fixed finite
$\alpha,\beta_L,\beta_R\ge0$ with $b>0$,


$$
\boxed{
 Z_n=\lambda^N\,C_*\,
 N^{-\kappa}L^{\,g-\nu\kappa}
 \{\mathcal P_{\kappa,s}(y_N)+o(1)\},
 }\tag{3.9}
$$


where


$$
C_*=(1-e^{-b})A(\beta_L)A(\beta_R)
      D^{-\kappa}s^{\nu\kappa-g}.
 \tag{3.10}
$$


The periodic function is continuous, strictly positive, bounded above
and below by positive constants, and nonconstant. Thus (3.9) is also
an asymptotic equivalent with a multiplicative $1+o(1)$ error.
The remainder is for fixed parameters; no uniformity at a phase
boundary is implicit.

The full ready-time law determines $\lambda,c,A(\beta)$.
Its tail parameters determine the exponents, critical rate, and
the shape of the crossover below. This is the precise scope of the
universality statement.

If both endpoint rates vanish, the separate formula is


$$
Z_n=H_0^2\lambda^N+O(\lambda_2^N),\qquad
 H_0=\sum_i\sqrt{\mu_i}h_i,
 \tag{3.11}
$$


where $0\le\lambda_2\lt \lambda$ bounds the remaining spectrum.
If $\alpha=0$, then $\lambda=1$, $h_i=\sqrt{\mu_i}$,
and $c=1$; this rank-one case is included in (3.9).
For $\alpha>0$, $\lambda\lt 1$.
Neither $\lambda$ nor this exponential rate depends on
the endpoint rates.

For geometric readiness, $\nu=0$, symmetric positive endpoints
satisfy the more transparent order law


$$
Z_n=
 \begin{cases}
  \Theta(\lambda^{n-1}n^{-2\beta/s}),&0\lt \beta\lt \beta_c,\\
  \Theta(\lambda^{n-1}n^{-2\beta_c/s}(\log n)^2),&\beta=\beta_c,\\
  \Theta(\lambda^{n-1}n^{-2\beta_c/s}),&\beta>\beta_c .
 \end{cases}
 \tag{3.12}
$$


The word transition in this paper refers to these boundary and
subexponential regimes. It is not a nonanalyticity of the bulk
free energy $\log\lambda$.

#### III.3.3 Which histories contribute to the mean?

Define a new probability law on readiness histories by


$$
\frac{dQ_n}{dP}=\frac{W_n}{Z_n}.
 \tag{3.13}
$$


This is an analytical reweighting. It describes the histories that
dominate average coherence. It is not the law of ordinary successful
rounds, a scheduling rule, or a physical postselection procedure.

**Theorem 3.2.** Under the hypotheses of Theorem 3.1,


$$
M_n/\log n\longrightarrow1/s
 \quad\text{in }Q_n\text{-probability},
 \tag{3.14}
$$


and the pair $(X_1/M_n,X_n/M_n)$ converges weakly to independent
coordinates $Y_L,Y_R$, with


$$
Y_j=
 \begin{cases}
  0,&\beta_j\lt \beta_c,\\
  \operatorname{Beta}(\nu+1,1),&\beta_j=\beta_c,\\
  1,&\beta_j>\beta_c .
 \end{cases}
 \tag{3.15}
$$


The beta density is $(\nu+1)t^\nu$ on $[0,1]$.
Set the ratios to zero on $M_n=0$, an event with vanishing
$Q_n$-probability. Independence is a statement about the scaled
limit, not about unscaled waiting gaps.

Under the original independent readiness law, by contrast,
$M_n/\log n\to1/r$ and each fixed endpoint divided by $M_n$
tends to zero. The supercritical mean is therefore supported by
atypical histories. Saturation of its exponent does not mean that
poor endpoint memories cease to damage typical generated states.

#### III.3.4 Critical-window theorem

Choose a nonempty subset $J$ of the two endpoints. Give those
endpoints baseline rate $\beta_c$, keep any other endpoint rate
fixed, and set


$$
\beta_j(n)=\beta_c+\frac{u_j}{\log n}\quad(j\in J).
 \tag{3.16}
$$


For $u$ in a fixed compact set these rates are nonnegative for
all sufficiently large $n$. Denote the associated coherence by
$Z_n(u)$.

**Theorem 3.3.** Uniformly on every compact subset of
$\mathbb R^J$,


$$
\boxed{
 \frac{Z_n(u)}{Z_n(0)}
 \longrightarrow
 \prod_{j\in J}\Psi_\nu(u_j/s),\qquad
 \Psi_\nu(v)=(\nu+1)\int_0^1 t^\nu e^{-v(1-t)}\,dt .
 }\tag{3.17}
$$


Under the correspondingly weighted law, a window endpoint has
limiting fraction density


$$
f_{\nu,u_j}(t)=
 \frac{t^\nu e^{u_jt/s}}
      {\int_0^1 v^\nu e^{u_jv/s}\,dv},\qquad0\le t\le1.
 \tag{3.18}
$$


The limiting coordinates remain independent. For geometric readiness,


$$
\Psi_0(v)=
 \begin{cases}(1-e^{-v})/v,&v\ne0,\\1,&v=0.\end{cases}
 \tag{3.19}
$$


This ratio removes the lattice-periodic multiplier. It describes
a width $1/\log n$ in the rate parameter; it does not justify
substituting a fixed-parameter expansion arbitrarily close to criticality.

### III.4. Exact finite identities and the auxiliary ceiling

For $m\ge0$, write $K_m$ for the compression to indices
$0,\ldots,m$, and let
$v_{\beta,m}=(\sqrt{\mu_i}e^{\beta i})_{i=0}^m$.
Matrix multiplication yields


$$
B_{m,n}=v_{L,m}^{T}K_m^{n-1}v_{R,m}
 =E[e^{-\alpha V_n+\beta_LX_1+\beta_RX_n};M_n\le m].
 \tag{4.1}
$$


Since all path weights are nonnegative, Tonelli's theorem and the
geometric series give the exact Abel identity


$$
Z_n=(1-e^{-b})\sum_{m\ge0}e^{-bm}B_{m,n}.
 \tag{4.2}
$$


For a finite $J$,


$$
E[W_n;M_n\le J]
 =(1-e^{-b})\sum_{m=0}^{J-1}e^{-bm}B_{m,n}
  +e^{-bJ}B_{J,n}.
 \tag{4.3}
$$


The missing contribution is bounded by


$$
0\le Z_n-E[W_n;M_n\le J]
 \le P(M_n>J)\le n\sum_{i>J}\mu_i.
 \tag{4.4}
$$


Equations (4.3)--(4.4) justify a finite computation of the scalar
expectation with an explicit absolute tail bound. A floating-point
eigensolver by itself does not certify an infinite-chain asymptotic.

There is also an exact probability interpretation. Independently
of the path under $Q_n$, draw $G$ with
$P(G=k)=(1-e^{-b})e^{-bk}$, and put $C=M_n+G$.
The joint path-and-ceiling weight is proportional to


$$
(1-e^{-b})e^{-bm}
 \left(\prod_i\mu_{X_i}\right)
 e^{-\alpha V_n+\beta_LX_1+\beta_RX_n}
 {\bf1}_{\{M_n\le m\}}.
 \tag{4.5}
$$


The ceiling marginal is exactly the summand in (4.2), divided by
$Z_n$. The offset $C-M_n=G$ has the same tight geometric law for
every $n$. This ceiling is an analytic device, not a timeout.

### III.5. A universal spectral estimate

The following argument is useful because it requires only
$\mu_i>0$ and $\sum_i\mu_i=1$, not the tail assumption (2.2).

#### III.5.1 Positive compact operator and gap

For $0\lt a\lt 1$, the kernel $a^{|i-j|}$ is the Gram kernel of


$$
g_i=\sqrt{1-a^2}\sum_{k\le i}a^{i-k}e_k\quad\text{in }\ell^2(\mathbb Z).
$$


For $a=1$, use the same unit vector for every $g_i$.
The synthesis map with columns $\sqrt{\mu_i}g_i$ is
Hilbert--Schmidt because the sum of squared column norms is one.
Therefore $K$ is positive semidefinite and trace class, with
$\operatorname{tr}K=1$.

Compactness supplies a top eigenvalue $\lambda\ge\mu_0>0$.
Taking absolute values in a Rayleigh maximizer cannot decrease
the quadratic form; since all entries are positive, a sign-changing
vector would strictly increase it. The resulting nonnegative
eigenvector is strictly positive by its eigenvalue equation.
The top eigenspace is one-dimensional: a second vector orthogonal
to this strictly positive one would change sign and contradict
the same strict Rayleigh argument. Hence the rest of the spectrum
lies in $[0,\lambda_2]$ for some $\lambda_2\lt \lambda$.

Let $(\lambda_m,h^{(m)})$ be the top unit positive eigenpair of
$K_m$, extended by zero. The variational principle and norm
convergence of compact compressions give


$$
\mu_0\le\lambda_m\lt \lambda,\quad
 \lambda_m\to\lambda,\quad h^{(m)}\to h\text{ in }\ell^2.
 \tag{5.1}
$$


Strict inequality follows by adding a small positive coordinate
outside the finite support of a top vector. By min-max, every
nonprincipal eigenvalue of $K_m$ is at most $\lambda_2$.

If $a=1$, then $K=|\sqrt\mu\rangle\langle\sqrt\mu|$,
so $\lambda=1,\lambda_2=0,h=\sqrt\mu$.
If $a\lt 1$, a positive $2$-by-$2$ principal minor has
determinant $\mu_0\mu_1(1-a^2)>0$; the positive operator
therefore has more than one positive eigenvalue and trace one,
so $\lambda\lt 1$.

#### III.5.2 Uniform eigenvector tails

Set


$$
z_i=\sqrt{\mu_i}a^i,\quad u_i=\sqrt{\mu_i}a^{-i},
 \quad \bar\mu_i=\sum_{j>i}\mu_j.
$$


For a tail after $J$, the weighted supremum row sums satisfy


$$
\sum_{j>J}K_{ij}\frac{z_j}{z_i}
 =\sum_{J\lt j\le i}\mu_j+
   \sum_{j>i}\mu_j a^{2(j-i)}
 \le\bar\mu_J\longrightarrow0.
 \tag{5.2}
$$


Choose $J$ with $\bar\mu_J\lt \mu_0/2$.
Across the low-to-high block, $K_{ij}=z_i u_j$ for
$i>J\ge j$. The low coordinates of each unit eigenvector
are bounded by one, so their forcing in the weighted norm
$\sup_{i>J}|v_i|/z_i$ is uniformly bounded.
The tail resolvent is a Neumann series with bound
$1/(\mu_0-\bar\mu_J)$. This gives a constant $C$ such that


$$
h_i\le Cz_i,\qquad h_i^{(m)}\le Cz_i\quad(i\le m).
 \tag{5.3}
$$


For the infinite eigenvector the weighted solution coincides
with the $\ell^2$ solution, because the ordinary tail
operator norm is at most its trace $\bar\mu_J\lt \mu_0$.
Thus the weighted bound has not been assumed circularly.

Write $A_i=h_i/z_i$, $A_i^{(m)}=h_i^{(m)}/z_i$, and define


$$
c=\lambda^{-1}\sum_{j\ge0}\mu_j A_j,\qquad
 c_m=\lambda_m^{-1}\sum_{j=0}^m\mu_j A_j^{(m)}.
$$


The eigenvector equation gives


$$
c-A_i=\lambda^{-1}\sum_{j>i}
       \mu_jA_j(1-a^{2(j-i)}),
 \tag{5.4}
$$


with the identical finite sum and $c_m,\lambda_m,A_j^{(m)}$
for $i\le m$. By (5.3),


$$
A_i=c+O(\bar\mu_i),\qquad
 A_i^{(m)}=c_m+O(\bar\mu_i)
 \quad\text{uniformly for }m\ge i.
 \tag{5.5}
$$


Fixed-coordinate convergence and dominated convergence imply
$c_m\to c>0$. This proves (3.3)'s eigenvector limit.

#### III.5.3 A sharp finite-section eigenvalue defect

Let $S_m=\sum_{j>m}\mu_j a^{2j}$ and
$\delta_m=\sum_{j>m}h_j^2$.
Equation (5.5) gives $\delta_m\sim c^2S_m$.
Put $x=P_mh$, $y=(I-P_m)h$, and
$R_m=\langle x,K_mx\rangle/\|x\|^2$.
An exact calculation yields


$$
\lambda-R_m
 =\frac{\lambda\delta_m-\langle y,Ky\rangle}{1-\delta_m}
 =\lambda\delta_m(1+o(1)),
 \tag{5.6}
$$


since the tail compression norm is at most $\bar\mu_m=o(1)$.

The cross-block vector satisfies


$$
|(P_mKy)_i|=u_i\sum_{j>m}z_jh_j\le C u_iS_m.
$$


Therefore


$$
\|P_mKy\|^2\le C S_m^2\sum_{i=0}^m\mu_i a^{-2i}=o(S_m),
 \tag{5.7}
$$


where the last step uses the elementary bound


$$
S_m\sum_{i=0}^m\mu_i a^{-2i}
 \le a^{2(m+1)}\bar\mu_m\,a^{-2m}
       \sum_{i=0}^m\mu_i
 \le a^2\bar\mu_m\to0.
$$


The squared residual of $x/\|x\|$ at its Rayleigh quotient
is thus $o(\delta_m)$. For sufficiently large $m$,
$R_m>\lambda_2$, and the Temple bound gives


$$
0\le\lambda_m-R_m
 \le
 \frac{\|(K_m-R_m)x/\|x\|\|^2}{R_m-\lambda_2}
 =o(\delta_m).
$$


For completeness, if a finite self-adjoint matrix has top
eigenvalue $A$ and all remaining eigenvalues at most $B\lt R$,
its spectral measure at a unit vector obeys
$E[(X-A)(X-B)]\ge0$. Rearranging gives
$\operatorname{Var}(X)\ge(A-R)(R-B)$, the stated bound.
Combining the estimates proves


$$
\boxed{1-\lambda_m/\lambda\sim c^2
         \sum_{j>m}\mu_j a^{2j}.}
 \tag{5.8}
$$


This estimate is valid for every strictly positive probability
mass $\mu$. In the rank-one case $a=1$, it is exact with
$c=1$ and $\lambda_m=\sum_{i\le m}\mu_i$.

### III.6. Tail class, endpoint projections, and a uniform spectral remainder

Under (2.2), summing the exponential-polynomial tail gives


$$
S_m\sim\frac{C_0\rho}{1-\rho}m^\nu\rho^m,\qquad
 1-\lambda_m/\lambda\sim Dm^\nu e^{-sm}.
 \tag{6.1}
$$


To justify the first equivalent, divide the sum by
$m^\nu\rho^{m+1}$, set $j=m+1+k$, and use dominated
convergence with a polynomial times $\rho^k$.

Define
$H_m(\beta)=\langle v_{\beta,m},h^{(m)}\rangle$.
Then


$$
H_m(\beta)=\sum_{i=0}^m
  \mu_i e^{(\beta-\alpha)i}A_i^{(m)}
 \sim
 \begin{cases}
 A(\beta),&\beta\lt \beta_c,\\
 A(\beta)m^{\nu+1},&\beta=\beta_c,\\
 A(\beta)m^\nu e^{(\beta-\beta_c)m},&\beta>\beta_c.
 \end{cases}
 \tag{6.2}
$$


For a subcritical rate, domination by a summable exponential
weight proves convergence. At criticality, the principal sum is
$c_m C_0m^{\nu+1}/(\nu+1)$; the contribution of the
$O(\bar\mu_i)$ error is bounded because
$\bar\mu_i=O((1+i)^\nu q^i)$.
For a supercritical rate, write $j=m-i$, divide by
$m^\nu e^{(\beta-\beta_c)m}$, and dominate by a
geometrically decaying function of $j$. The limiting geometric
sum gives the denominator in (3.4).
These arguments also show that a finite change to the readiness
law can change constants but not the listed exponents.

Finite spectral expansion and min-max yield


$$
B_{m,n}=H_m(\beta_L)H_m(\beta_R)\lambda_m^N+E_{m,n},
 \quad
 |E_{m,n}|\le
 \lambda_2^N\|v_{L,m}\|\,\|v_{R,m}\|.
 \tag{6.3}
$$


The bound is valid even when either infinite endpoint vector
does not belong to $\ell^2$. From (2.2),


$$
\|v_{\beta,m}\|
 \le C(m+1)^{(\nu+1)/2}
       e^{(\beta-r/2)_+m}.
$$


After multiplication by $e^{-bm}$, the remaining exponential
rate is
$-\min(\beta_L,r/2)-\min(\beta_R,r/2)\lt 0$.
Hence the full error in (4.2) is $O(\lambda_2^N)$.
The leading summation weight is


$$
e^{-bm}H_m(\beta_L)H_m(\beta_R)
 \sim A(\beta_L)A(\beta_R)m^g e^{-\theta m}.
 \tag{6.4}
$$


### III.7. Lattice summation and the proof of Theorem 3.1

**Lemma 7.1.** Let $s,D,\theta,A>0$, $\nu,g\ge0$,
and suppose $0\lt \ell_m\lt 1$, $f_m>0$, with


$$
1-\ell_m=Dm^\nu e^{-sm}(1+o(1)),\qquad
 f_m=A m^g e^{-\theta m}(1+o(1)).
$$


Set $\kappa=\theta/s$, $L=\log N$, and $y_N$ as in
(3.7). Then


$$
\sum_{m\ge0}f_m\ell_m^N=
 A D^{-\kappa}s^{\nu\kappa-g}
 N^{-\kappa}L^{g-\nu\kappa}
 \{\mathcal P_{\kappa,s}(y_N)+o(1)\}.
 \tag{7.1}
$$


**Proof.** Write $m=\lfloor y_N\rfloor+j$ and $t=m-y_N$.
For any bounded range of integers $j$, $m/(L/s)\to1$.
Uniformly on this moving window,


$$
N(1-\ell_m)=e^{-st}(1+o(1)),\qquad
 \ell_m^N=e^{-e^{-st}}(1+o(1)).
$$


Dividing $f_m$ by the prefactor in (7.1) gives
$e^{-\theta t}(1+o(1))$.
These are comparisons with functions of the moving $t$;
they require no convergence of the fractional part of $y_N$.

For the upper tail $t\ge J$, the normalized summands are
bounded by $C(1+t)^g e^{-\theta t}$.
Their sum vanishes as $J\to\infty$, uniformly for large $N$.

For $y_N/2\le m\le y_N-J$, comparability in the first
hypothesis gives $N(1-\ell_m)\ge c e^{-st}$. The normalized
summands are bounded by
$C e^{-\theta t}\exp(-c e^{-st})$.
This is a summable, double-exponentially decreasing left-tail
bound.

Choose $m_0\ge1$ so both asymptotic comparisons hold for
$m\ge m_0$. If $m_0\le m\lt y_N/2$, then
$m^\nu\ge1$ and
$N(1-\ell_m)\ge c N^{1/2}L^{-\nu/2}$.
Since $\sum_m f_m\lt \infty$, this range is negligible compared
with any power of $N$. For the finite set $m\lt m_0$, all
$\ell_m$ are strictly below one, so it is exponentially
negligible. The central-window convergence followed by
$J\to\infty$ proves the lemma. $\square$

Apply the lemma to
$\ell_m=\lambda_m/\lambda$ and (6.4), using (6.1).
Equation (4.2) contributes the factor $1-e^{-b}$.
The $O(\lambda_2^N)$ remainder is smaller than the stated
answer by an exponential factor. This proves (3.9).

For (3.11), apply the spectral decomposition directly to the
square-summable vector $\sqrt\mu$; no Abel sum is needed.

The series (3.8) converges uniformly for $x\in[0,1]$:
its positive tail is exponentially small and its negative tail
double-exponentially small. It is continuous and 1-periodic.
It is positive everywhere, hence has a positive minimum on this
compact interval.

For any integer $l$, its Fourier coefficient is


$$
\int_0^1\mathcal P_{\kappa,s}(x)e^{-2\pi ilx}\,dx
 =\int_{\mathbb R}e^{-\kappa st-e^{-st}}e^{2\pi ilt}\,dt
 =\frac1s\Gamma\left(\kappa-\frac{2\pi il}{s}\right).
 \tag{7.2}
$$


Absolute integrability justifies the rearrangement, and
$u=e^{-st}$ proves the final equality. The Gamma function
has no zeros [DLMF5]. Thus the coefficient with $l=1$ is
nonzero and the periodic function is nonconstant.
This mathematical conclusion does not assert a large observable
oscillation amplitude.

### III.8. Localization and the critical crossover

#### III.8.1 The ceiling concentrates at the moving saddle

The positive leading ceiling weights are comparable, for
large $m$, to


$$
\lambda^N(m+1)^g e^{-\theta m}
       \exp[-cN m^\nu e^{-sm}],
 \tag{8.1}
$$


with different fixed $c>0$ in upper and lower estimates.
A single index near $\lfloor y_N\rfloor$ supplies a
normalization lower bound of the order in (3.9).
The tail estimates in Lemma 7.1 therefore prove


$$
C-y_N=O_{Q_n}(1).
 \tag{8.2}
$$


The summed absolute spectral error is negligible relative to
that normalization, so it cannot spoil tightness.
Because $C-M_n=G=O_P(1)$ under the exact construction,
$M_n/\log n\to1/s$.

We also need control beyond convergence in probability.
For each fixed $T>0$, the same estimates give


$$
\sup_{n\ge n_0(T)}
 E_{Q_n}\exp(T M_n/\log n)\lt \infty.
 \tag{8.3}
$$


To see this explicitly, use $M_n\le C$.
On the right of $y_N$, the extra factor is at most a
bounded multiple of
$\exp(T(C-y_N)/\log n)$, which is dominated by half
the existing $e^{-\theta(C-y_N)}$ decay for large $n$.
On the left it is bounded. For the spectral error, inserting
$e^{Tm/\log n}$ still leaves a summable exponential,
since eventually $T/\log n$ is less than half
$\min(\beta_L,r/2)+\min(\beta_R,r/2)$.
Its sum remains $O(\lambda_2^N)$ uniformly.
Using (8.3) with a larger $T$ also gives the needed uniform
integrability.

#### III.8.2 Endpoint distributions

For bounded endpoint test functions $f,g$, the numerator
at a fixed ceiling replaces (4.1) by


$$
(v_{L,m}f)^T K_m^N(v_{R,m}g).
$$


Its principal term factors, and for
$\|f\|_\infty,\|g\|_\infty\le1$ the error bound is still
(6.3). Thus, after summing over ceilings, the normalized error
vanishes. The principal endpoint law at ceiling $m$ is


$$
\pi_{\beta,m}(i)=
 \frac{\mu_i e^{(\beta-\alpha)i}A_i^{(m)}}{H_m(\beta)},
 \quad0\le i\le m.
 \tag{8.4}
$$


If $\beta\lt \beta_c$, domination gives a proper limiting
discrete law, so $i/m\to0$.
If $\beta=\beta_c$, weighted Riemann sums and (5.5) give
the density $(\nu+1)t^\nu$.
If $\beta>\beta_c$, the distance $m-i$ is tight:
its limiting weights are proportional to
$e^{-(\beta-\beta_c)(m-i)}$. In particular $i/m\to1$.

Mixing over $C$, use (8.2), $C\to\infty$, and the tight
offset $C-M_n$. Product test functions give independence
in the two-coordinate scaled limit. Uniform approximation
of continuous functions on $[0,1]^2$ by finite sums of
products gives full joint weak convergence. No entrywise or
total-variation bound is inferred from an operator-norm bound.
This proves Theorem 3.2.

For comparison under the original law, the tail in (2.2)
implies, for each $\epsilon>0$,


$$
P(M_n>(1+\epsilon)\log n/r)\to0,\qquad
 P(M_n\lt (1-\epsilon)\log n/r)\to0.
$$


The first is a union bound; the second follows from
$(1-\bar\mu_k)^n\le e^{-n\bar\mu_k}$.
A fixed $X_1/\log n\to0$ in probability because it has a
fixed distribution. These prove the raw-law comparison
following (3.15).

#### III.8.3 Proof of the crossover and the tilted beta law

At the baseline critical rates there is an exact identity


$$
\frac{Z_n(u)}{Z_n(0)}
 =E_{Q_n(0)}
 \exp\left[-\sum_{j\in J}
       u_j\frac{M_n-X_j}{\log n}\right].
 \tag{8.5}
$$


Theorem 3.2 gives joint convergence of these scaled gaps to
independent $(1-Y_j)/s$, where
$Y_j\sim\operatorname{Beta}(\nu+1,1)$.
For negative $u_j$, uniform integrability follows from
(8.3), since each gap is at most $M_n$.
Taking expectations proves the product in (3.17).

For $\max_j|u_j|\le U$, the difference between the
expectations at $u$ and $v$ is at most


$$
\|u-v\|_\infty E_{Q_n(0)}
 \left[
 \left(\sum_{j\in J}\frac{M_n-X_j}{\log n}\right)
 e^{U\sum_{j\in J}(M_n-X_j)/\log n}
 \right].
$$


This is uniformly bounded by a higher exponential moment
from (8.3). Equicontinuity and a finite-net argument give
uniform convergence on compact sets. Inserting a bounded
continuous joint test function in (8.5) proves (3.18);
the limiting change of measure is a product tilt, so
scaled independence is preserved.

Useful checks on the crossover are


$$
\Psi_\nu(0)=1,\qquad \Psi_\nu'(0)=-1/(\nu+2),
 \tag{8.6}
$$



$$
\Psi_\nu(v)\sim(\nu+1)/v\quad(v\to+\infty),\qquad
 \Psi_\nu(-w)\sim\Gamma(\nu+2)e^w/w^{\nu+1}
       \quad(w\to+\infty).
 \tag{8.7}
$$


The first line follows by differentiation under a bounded
integral. For positive $v$, set $x=v(1-t)$ and use
dominated convergence; for negative $v=-w$, set $x=wt$
and use the Gamma integral. These are properties of the
limiting function, not uniform-in-$u$ extensions of
Theorem 3.3 to growing windows.

### III.9. Multistage preparation and a per-time consequence

#### III.9.1 Negative-binomial readiness

Let $k\ge1$ be an integer and $0\lt p\lt 1$, $q=1-p$.
The number of failures before $k$ Bernoulli successes has law


$$
\mu_i=\binom{i+k-1}{k-1}p^kq^i.
 \tag{9.1}
$$


Then $\nu=k-1$, $C_0=p^k/(k-1)!$, and the physical
ready time is $i+k$.
A common shift cancels from $V_n$ and both endpoint gaps,
so all three main theorems apply exactly to this readiness
law. At a critical endpoint the limiting fraction is
$\operatorname{Beta}(k,1)$.

This is an explicit stochastic multistage example, not a
claim that an arbitrary hardware protocol follows (9.1).
Before using it for a device, one must establish independent
Bernoulli stages, the ready-state quality, and whether
intermediate-stage storage adds noise excluded from (2.3).
The readiness law itself is not a new physical model.

For example, take $q=1/2$, $\alpha=\log2$, so
$s=3\log2$, $\beta_c=2\log2$.
For geometric readiness and symmetric endpoints, the
polynomial exponent is $4\min(\beta/\beta_c,1)/3$.
For $k=2$, at two critical endpoints the logarithmic
exponent becomes $2(\nu+1)-\nu\kappa=4-4/3=8/3$.
In addition, the periodic phase contains
$\log\log(n-1)/s$, absent from the geometric case.

#### III.9.2 Coherence reward per completed cycle

Under (2.2),


$$
E[M_n+d_0]\sim\frac{\log n}{r}.
 \tag{9.2}
$$


For a proof, first use the preceding maximum concentration
for the lower bound. For the upper bound split the tail sum
at $k_0=\lceil(1+\epsilon)\log n/r\rceil$. Beyond $k_0$,
the union bound and the exponential-polynomial tail give a
sum bounded by
$Cn(1+k_0)^\nu q^{k_0}=o(1)$.
Thus the limsup after division by $\log n$ is at most
$(1+\epsilon)/r$, and let $\epsilon\downarrow0$.

Independent restarted cycles have a bounded reward
$W_n$ and a finite expected duration. The renewal-reward
law therefore gives the long-run coherence reward per step


$$
\mathcal Y_n=\frac{Z_n}{E[M_n+d_0]}
             =\frac r{\log n}Z_n(1+o(1)).
 \tag{9.3}
$$


This is a specified observable, not channel capacity,
optimized entanglement rate, or a security proof.
It shows that the endpoint power and critical logarithms
survive conversion to a per-time figure of merit.

### III.10. Reproduction, limitations, and contribution boundary

The delivered standard-library exact checker compares
direct path enumeration with a separate dynamic recursion
and finite Abel formula. It covers geometric and two-stage
negative-binomial readiness, no internal noise and positive
internal noise, zero/asymmetric/symmetric endpoint rates,
and one-link edge cases. Its 240 rational identities all
agree. Additional rational intervals use (4.4).
These finite checks verify the implementation of identities,
not the infinite asymptotic.

The numerical diagnostic uses finite matrices and ordinary
floating point, factors out $\lambda^{n-1}$, and compares
the result with (3.9). It includes $k=1,2,3$ readiness
laws and a critical-window comparison.
At $q=1/2,\alpha=\log2,n=1{,}000{,}001$, the geometric
finite-computation/asymptotic ratios are approximately
0.9974 (subcritical), 0.8729 (critical), and 0.9484
(supercritical). The slow critical convergence is retained,
not hidden by a tolerance chosen to declare an asymptotic
pass. These numbers are illustrative and are not certified
error bounds for a physical device.

For the two-stage readiness law at the same chain length, the corresponding
ratios are about 0.7415, 2.1296, and 0.9322; for three stages they are
0.4123, 4.1279, and 0.9924. Thus a very long but finite chain can still
be far from the leading equivalent, particularly at criticality.
The asymptotic theorem supplies a fixed-parameter limit. Part I supplies a separate finite-size relative certificate for the expectation, without asserting a finite remainder estimate for the leading asymptotic. All these diagnostics, including
the large deviations from one, are preserved in the result file.

The retained iid asymptotic analysis establishes the combination of:

- the sharp all-length endpoint asymptotic, with its
  coefficient and lattice phase;
- a spectral finite-section defect valid for every
  strictly positive readiness mass;
- a complete boundary classification for exponential tails
  with polynomial prefactors;
- the coherence-weighted endpoint law and locally uniform
  critical crossover.

The exact stochastic model, classical spectral principles,
SOS correspondence, and generic lattice-oscillation method
are attributed to earlier work. Finite searches cannot
establish global novelty or publication priority.

The iid statements of this part do not treat correlated link-ready times (the separate law in Part II does),
nonidentical internal memories, probabilistic swapping,
finite communication delay, active cutoffs, non-Markovian
memory noise, purification, or error correction.
The asymptotic tail class does not cover finite support,
heavy tails, stretched exponentials, or missing lattice
sites. The stronger general spectral estimate alone does
not imply the main phase diagram outside its tail class.
No complete endpoint generating function or protocol
optimality theorem is claimed.

The second research version preserves the first version's
geometric theorem and adds the readiness-tail extension,
weighted-history law, and critical-window result. It also
replaces a case-split residual estimate with the simpler
universal bound in (5.7); the logical scope is strengthened.
The finite relative-certification results of Part I are additional to this retained asymptotic development.

## References and access scope

**[GCT25]** K. Goodenough, T. Coopmans, D. Towsley.
*On noise in swap ASAP repeater chains: exact analytics,
distributions and tight approximations*. Quantum **9**, 1744
(2025). DOI: [10.22331/q-2025-05-15-1744](https://doi.org/10.22331/q-2025-05-15-1744).
[Publisher full text](https://quantum-journal.org/papers/q-2025-05-15-1744/pdf/),
36 pages, inspected. Model and endpoint factor: pp.2--6;
remaining analytic directions: discussion. The full
endpoint finite-size generating function is not solved here.

**[KSSV23]** L. Kamin, E. Shchukin, F. Schmidt, P. van Loock.
*Exact rate analysis for quantum repeaters with imperfect
memories and entanglement swapping as soon as possible*.
Physical Review Research **5**, 023086 (2023).
DOI: [10.1103/PhysRevResearch.5.023086](https://doi.org/10.1103/PhysRevResearch.5.023086).
[Author preprint v1](https://arxiv.org/html/2203.10318v1),
model and Appendix E inspected. Publisher/preprint
differences have not been exhaustively compared.

**[SV22]** E. Shchukin and P. van Loock.
*Optimal Entanglement Swapping in Quantum Repeaters*.
Physical Review Letters **128**, 150502 (2022).
DOI: [10.1103/PhysRevLett.128.150502](https://doi.org/10.1103/PhysRevLett.128.150502).
[Publisher metadata](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.128.150502);
[author preprint v1](https://arxiv.org/html/2109.00793v1).
Original theory and model inspected; no exhaustive
preprint/final-layout comparison is claimed.

**[OP93]** A. L. Owczarek and T. Prellberg.
*Exact solution of the discrete (1+1)-dimensional SOS model
with field and surface interactions*. Journal of Statistical
Physics **70**, 1175--1194 (1993).
DOI: [10.1007/BF01049427](https://doi.org/10.1007/BF01049427).
[Author-hosted full text](https://webspace.maths.qmul.ac.uk/t.prellberg/papers/pub003.pdf).
Endpoint-height fugacity and the field/surface phase
analysis were inspected in the independent source review.
Those classical ingredients are not claimed as new.

**[T26]** L. Tavanti.
*Analytical computation of entanglement distribution time
in first-generation quantum repeater chains*.
npj Quantum Information (2026).
DOI: [10.1038/s41534-026-01299-8](https://doi.org/10.1038/s41534-026-01299-8).
[Publisher article](https://www.nature.com/articles/s41534-026-01299-8).
Full text inspected in the source review. Readiness-time
composition is relevant background; this review does not
establish the present mean-coherence boundary theorem.

**[DLMF5]** NIST Digital Library of Mathematical Functions,
[Section 5.2](https://dlmf.nist.gov/5.2). Used only for
the classical Gamma integral and absence of Gamma zeros.

Further inspected and unavailable near-neighbor records,
versions, queries, and limits are enumerated in the
accompanying novelty and source files. They are not treated
as mathematical premises of this self-contained proof.



**[BCE20]** S. Brand, T. Coopmans and D. Elkouss. *Efficient computation of the
waiting time and fidelity in quantum repeater chains*. IEEE Journal on
Selected Areas in Communications **38**(3), 619--639 (2020).
DOI: [10.1109/JSAC.2020.2969037](https://doi.org/10.1109/JSAC.2020.2969037).
[Institutional accepted manuscript](https://pure.tudelft.nl/ws/portalfiles/portal/69717527/08972391.pdf).
The algorithm, complexity and omitted-probability discussion were inspected;
we do not claim that its protocol is identical to the retained-endpoint
observable treated here.

**[BIRW07]** R. Brak, G. K. Iliev, A. Rechnitzer and S. G. Whittington.
*Motzkin path models of long chain polymers in slits*. Journal of Physics A:
Mathematical and Theoretical **40**, 4415--4437 (2007).
DOI: [10.1088/1751-8113/40/17/001](https://doi.org/10.1088/1751-8113/40/17/001).
[Author manuscript](https://personal.math.ubc.ca/~andrewr/pubs/motz_slit.pdf).
The finite-strip pole equations, boundary-weight models, exponential
finite-width shifts and arbitrary endpoint matrix elements are established
antecedents of the spectral ingredients used in Part II.

**[DS24]** A. Doliwa and A. Siemaszko. *Spectral quantization of discrete random
walks on half-line and orthogonal polynomials on the unit circle*. Quantum
Information Processing **23**, 384 (2024).
DOI: [10.1007/s11128-024-04594-5](https://doi.org/10.1007/s11128-024-04594-5).
Open full text; the birth-death/Jacobi correspondence and the constant
coefficient spectral example were inspected.

**[H24]** N. J. Higham. *The power of bidiagonal matrices*. Electronic Journal
of Linear Algebra **40** (2024).
DOI: [10.13001/ela.2024.8297](https://doi.org/10.13001/ela.2024.8297).
The Kac--Murdock--Szegő matrix structure is classical. The inverse used in
Part I can also be checked by direct multiplication; its formula is not
claimed as a new result.

**[P22]** A. P. Polychronakos. *Length and area generating functions for
height-restricted Motzkin meanders*. Physical Review E **105**, 024102 (2022).
DOI: [10.1103/PhysRevE.105.024102](https://doi.org/10.1103/PhysRevE.105.024102).
[Author manuscript, arXiv:2110.06235v2](https://arxiv.org/pdf/2110.06235).
The finite matrix, arbitrary endpoints, determinant formulas and wall-event
markers in Sections 2, 3.1 and 3.4 were inspected. The complete bosonization
and cluster-expansion arguments were not independently audited.

**[H06]** N. R. Hansen. *The maximum of a random walk reflected at a general
barrier*. Annals of Applied Probability **16**(1), 15--29 (2006).
DOI: [10.1214/105051605000000610](https://doi.org/10.1214/105051605000000610).
[Electronic author reprint](https://arxiv.org/pdf/math/0603208).
The definitions, main result statements and Example 2.7 were inspected.
The logarithmic scale and arithmetic tightness for a constant reflecting
barrier are established background, not a new general extreme-value law
of the present paper.


# Additional references and inspected scope

The retained baseline has its own reference list. The following list
records the additional comparisons and the access limits used in this
continuation. The publication status and access scope of each source are
stated explicitly.

**[GCT25]** Kenneth Goodenough, Tim Coopmans, Don Towsley. *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations*. Quantum, 9, 1744, 2025-05-15. DOI: [10.22331/q-2025-05-15-1744](https://doi.org/10.22331/q-2025-05-15-1744).

Inspected scope: Sections 2–3.1, analytic scope, binning discussion, section 6 discussion; selected text rather than complete proof audit.

**[KSSV23]** Lars Kamin, Evgeny Shchukin, Frank Schmidt, Peter van Loock. *Exact rate analysis for quantum repeaters with imperfect memories and entanglement swapping as soon as possible*. Physical Review Research, 5, 023086, 2023. DOI: [10.1103/PhysRevResearch.5.023086](https://doi.org/10.1103/PhysRevResearch.5.023086).

Inspected scope: Sections IV.1–IV.4.5, V.6–V.7, appendix E.1–E.5 and F/G discussion; not the entire 58-page proof appendix.

**[BCE20]** Sebastiaan Brand, Tim Coopmans, David Elkouss. *Efficient computation of the waiting time and fidelity in quantum repeater chains*. IEEE Journal on Selected Areas in Communications, 38, 3, 619–639, 2020. DOI: [10.1109/JSAC.2020.2969037](https://doi.org/10.1109/JSAC.2020.2969037).

Inspected scope: Cover, abstract, introduction and algorithm scope; no complete truncation proof audit.

**[SV22]** Evgeny Shchukin, Peter van Loock. *Optimal Entanglement Swapping in Quantum Repeaters*. Physical Review Letters, 128, 150502, 2022-04-13. DOI: [10.1103/PhysRevLett.128.150502](https://doi.org/10.1103/PhysRevLett.128.150502).

Inspected scope: Abstract, introduction, model, MDP optimal-waiting scope and numerical-chain discussion; not an independent proof verification.

**[CJK07]** O. A. Collins, S. D. Jenkins, A. Kuzmich, T. A. B. Kennedy. *Multiplexed Memory-Insensitive Quantum Repeaters*. Physical Review Letters, 98, 060502, 2007-02-07. DOI: [10.1103/PhysRevLett.98.060502](https://doi.org/10.1103/PhysRevLett.98.060502).

Inspected scope: Abstract and main text pages 1–4 including finite-lifetime model, multiplexing versus parallelism, N=1 formula and higher-level simulations.

**[LMW24]** Zhenyu Liu, Stefano Marano, Moe Z. Win. *Establishing High-Fidelity Entanglement in Quantum Repeater Chains*. IEEE Journal on Selected Areas in Communications, 42, 7, 1763–1778, 2024. DOI: [10.1109/JSAC.2024.3380092](https://doi.org/10.1109/JSAC.2024.3380092).

Inspected scope: Front matter, section II.B memory assumption, Theorem 1, its asymptotic scaling, remarks and conclusion; not full proof audit.

**[MPS26]** Piotr Masajada, Aby Philip, Alexander Streltsov. *Asymptotic Limits of Entanglement Transmission*. 2026, 2026-08-20, 2605.23443v2.

Inspected scope: Main model, Theorems 3–5, proof outlines and discussion; not all supplemental proofs.

Publication status: preprint no journal verified.

**[DT21]** Wenhan Dai, Don Towsley. *Entanglement Swapping for Repeater Chains with Finite Memory Sizes*. 2021-11-22, 2111.10994v1. DOI: [10.48550/arXiv.2111.10994](https://doi.org/10.48550/arXiv.2111.10994).

Inspected scope: Abstract, continuous-time generation and swapping model, Section III memory allocation, selected theorem scope and conclusion. Not a complete proof audit.

Publication status: preprint no journal verified.

**[ER26]** Karim S. Elsayed, Amr Rizk. *Balancing Quantum Memories in Asymmetric Repeaters for High-Fidelity Entanglement Distribution*. 2026-04-27, 2604.24554v1. DOI: [10.48550/arXiv.2604.24554](https://doi.org/10.48550/arXiv.2604.24554).

Inspected scope: Ten-page PDF: abstract, Section III dynamic allocation objective and approximation, selected comparison results. Not all proofs or numerical runs.

Publication status: preprint no journal verified.

**[GKvHBW26]** Jeroen Grimbergen, Sounak Kar, Michal van Hooft, Conor Bradley, Stephanie Wehner. *Dynamic Multiplexing Policy for a Quantum Router*. PRX Quantum, 2607.07539v1. DOI: [10.1103/1s61-6lf2](https://doi.org/10.1103/1s61-6lf2).

Inspected scope: APS accepted record, author preprint abstract and model assumptions A1–A7, policy comparison scope. Not the entire numerical study.

Publication status: accepted not final published version verified.

**[PSSTK24]** Shahrooz Pouryousef, Hassan Shapourian, Alireza Shabani, Ramana Kompella, Don Towsley. *Resource Placement for Rate and Fidelity Maximization in Quantum Networks*. IEEE Transactions on Quantum Engineering, 5, 4100716, 2024-07-23. DOI: [10.1109/TQE.2024.3432390](https://doi.org/10.1109/TQE.2024.3432390).

Inspected scope: Publisher metadata and abstract only.

**[GEW21]** Kenneth Goodenough, David Elkouss, Stephanie Wehner. *Optimizing repeater schemes for the quantum internet*. Physical Review A, 103, 032610, 2021-03-18. DOI: [10.1103/PhysRevA.103.032610](https://doi.org/10.1103/PhysRevA.103.032610).

Inspected scope: Publisher/author search metadata and abstract; no full-text theorem audit.

**[BBR13]** Michele Benzi, Paola Boito, Nader Razouk. *Decay Properties of Spectral Projectors with Applications to Electronic Structure*. SIAM Review, 55, 1, 3–64, 2013-02-07. DOI: [10.1137/100814019](https://doi.org/10.1137/100814019).

Inspected scope: Publisher metadata; abstract/introduction, graph locality, Section 8 polynomial-approximation and gapped-projector statements, Section 10 infinite tridiagonal example and selected relative-error discussion. Not the full 62-page proof corpus.

**[WKJ12]** Nick Whiteley, Nikolas Kantas, Ajay Jasra. *Linear variance bounds for particle approximations of time-homogeneous Feynman–Kac formulae*. Stochastic Processes and their Applications, 122, 4, 1840–1865, 2012. DOI: [10.1016/j.spa.2012.02.002](https://doi.org/10.1016/j.spa.2012.02.002).

Inspected scope: Publisher search metadata/abstract and author-institution summary; publisher full text returned 403.

**[BMTV26]** Leonardo Bacciottini, Subhransu Maji, Don Towsley, Gayane Vardoyan. *Utility-Based Path Selection and Configuration in Quantum Networks via Layered Shortest Paths*. 2026-09-14, 2609.16198v1. DOI: [10.48550/arXiv.2609.16198](https://doi.org/10.48550/arXiv.2609.16198).

Inspected scope: Abstract, introduction, related work and Section III model including rate/fidelity composition and memory-noise restriction. Not all FPTAS and scalarization proofs.

Publication status: preprint no journal verified.

**[YFRG25]** Yukun Yang, Xiaojie Fan, C. R. Ramakrishnan, Himanshu Gupta. *Near-Optimal Techniques for Distributed Entanglement Generation and Purification*. 2026-11-15, 2503.14712v3. DOI: [10.48550/arXiv.2503.14712](https://doi.org/10.48550/arXiv.2503.14712).

Inspected scope: Abstract, Sections II–III model/optimality scope and Section VIII memory-decoherence treatment. Not all 52-page DP/LP proofs or simulations.

Publication status: preprint v3 no journal publication verified.

**[AK25]** Guus Avis, Stefan Krastanov. *Optimization of quantum-repeater networks using stochastic automatic differentiation*. Physical Review Research, 7, 033111, 2025-08-01. DOI: [10.1103/2g9m-h3jm](https://doi.org/10.1103/2g9m-h3jm).

Inspected scope: Publisher metadata and abstract only.

# Verification status

The conclusions are supported by the written proofs and the explicitly
reported finite checks. A complete Lean verification has not been supplied.
Finite numerical checks do not replace the asymptotic or infinite-dimensional
arguments, and no external peer-review or experimental validation is claimed.
