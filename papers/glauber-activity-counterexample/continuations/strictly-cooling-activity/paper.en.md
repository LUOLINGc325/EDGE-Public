# Near-unit dynamical activity under strictly cooling single-spin Ising dynamics

## Abstract

Cooling does not impose a nontrivial universal pointwise upper bound on the
activity of single-spin heat-bath dynamics, even for connected zero-field
pairwise Ising systems initialized in a genuine positive-temperature Gibbs law.
For every positive tolerance, we construct a finite system, a finite strictly
increasing inverse-temperature schedule, and a deterministic update index at
which the probability of an actual spin flip exceeds one minus that tolerance.
The sharp all-time supremum is therefore one. The mechanism separates three
roles: a metastable hub orientation favored by the initial Gibbs weights,
independent driver clocks that subsequently reverse the hubs, and a large
population of followers that reacts to the concentrated median hub-switching
time. An integer gap in the hub local fields accounts exactly for reverse
influence from every follower configuration. We give explicit preparation and
concentration errors, the finite-system pulse law, and finite-temperature and
strict discrete-schedule transfers. A rational finite-clock calculation
illustrates the mechanism separately from the general proof. The previously
proved one-half bound for the first two updates on every Boolean energy
landscape is retained with its full proof in Appendix A. The result is about
pointwise activity; it does not determine the average over an entire annealing
history or typical activity in spin-glass ensembles.

## 1. Model, main theorem, and comparison problem

Let $\Omega_n=\{-1,+1\}^n$, and let
$$
H(s)=\sum_{1\le i\lt j\le n}J_{ij}s_i s_j,\qquad J_{ij}\in\mathbb R.
\tag{1}
$$
There are no one-body terms. The interaction graph has an edge when
$J_{ij}\ne0$; connectedness will be required. For finite $b>0$, let
$\gamma_b(s)=e^{-bH(s)}/\sum_xe^{-bH(x)}$. Write $P_b$ for a single
uniform random-scan heat-bath update, including its probability of leaving the
configuration unchanged. If $s^{(i)}$ flips site $i$, its acceptance is
$$
c_i^b(s)=\frac1{1+\exp\{b[H(s^{(i)})-H(s)]\}}.
\tag{2}
$$
The update activity, evaluated before that attempted update, is
$$
\mathcal A_b(p)=\sum_s p(s)a_b(s),\qquad
a_b(s)=\frac1n\sum_{i=1}^n c_i^b(s).
\tag{3}
$$
For $0\lt b_0\lt b_1\lt \cdots\lt b_M\lt \infty$, the physical initial law is
$p_0=\gamma_{b_0}$, and $p_\ell=p_{\ell-1}P_{b_\ell}$.
The $\ell$-th attempted update has activity
$\mathcal A_{b_\ell}(p_{\ell-1})$.

**Theorem 1 (sharp all-time supremum).** For every $0\lt \delta\lt 1$, there
exist a finite $n\ge2$, a connected zero-field pairwise Hamiltonian (1), a
finite strictly increasing positive inverse-temperature schedule, and a
deterministic index $1\le\ell\le M$ such that
$$
\mathcal A_{b_\ell}(p_{\ell-1})>1-\delta.
\tag{4}
$$
Every finite instance has activity strictly less than one. Consequently the
supremum over this class is exactly one, and no universal constant less than
one bounds its activity at every update.

All spins, including the two reference spins used in the construction, are
genuine dynamical sites selected with the same probability. The initial Gibbs
law is not replaced by a prescribed nonequilibrium ordered state. No frustrated
edge, clock, or reaction of the followers is omitted from the Hamiltonian.
The parameters and system size may depend on $\delta$; a bounded-degree,
fixed-size, fixed-temperature-range, or typical-disorder statement is not made.
By rescaling $H$ and all inverse temperatures oppositely, any prescribed
positive bound on individual coupling magnitudes can be imposed, while the
dimensionless products and the activity remain the same.

The motivating all-update activity conjecture is equation (39) of Luo et al.
[1]; their equations (30)–(33) fix the dynamics and equation (57) supplies a
zero-field pairwise spin-glass example. Earlier regular-graph counterexamples
do not constitute single-spin Ising examples [2,3]. The sharp two-update
regular-graph result [2] gives
$1/2+\lfloor d^2/8\rfloor/(2d^2)$, even on connected regular bipartite
graphs. In contrast, the Boolean-cube first-two-update ceiling in Appendix A
holds for arbitrary energies and passive initial laws. Theorem 1 resolves the
remaining all-time zero-field pairwise question in the opposite direction.

The proof proceeds through a finite-state continuous-time chain only as an
auxiliary calculation. Sections 2–8 establish a near-unit pulse using genuine
Gibbs preparation and finite parameters. Section 9 transfers the strict
inequality to a deterministic discrete scan with strictly increasing
temperatures. Sections 10–12 describe the exact pulse law, its large-system
profile, deterministic sweep-time realization, and perturbation stability.

## 2. Explicit zero-field two-body Hamiltonian

Use two reference spins `r,r'`, `k` hub spins `h_j`, `m` driver spins `v_{j,l}` per hub, and `N` follower spins `u_a`. Every spin takes values in `{-1,+1}`. Let `k` be odd, and let `m >= 4` be divisible by 4. Put

$$
n=N+km+k+2,\qquad U=\sum_{a=1}^{N}u_a,\qquad V_j=\sum_{l=1}^{m}v_{j,l}.
$$

Set the follower field scale to 1. Choose positive parameters `D,epsilon,K` and define

$$
a=D\left(\frac m2+\frac14\right),\qquad
H=-Krr'-ar\sum_{j=1}^{k}h_j
-\frac1k\left(\sum_{j=1}^{k}h_j\right)U
-(D+\epsilon)r\sum_{j,l}v_{j,l}
D\sum_{j,l}h_jv_{j,l}.
\tag{G1}
$$

This is a connected pairwise Hamiltonian with no one-body term. It is invariant under simultaneous reversal of every spin. No reference spin is imposed externally; the finite term `-Krr'` supplies the reference lock.

The conditional local fields, in the convention `H=constant-spin*field`, are

$$
\begin{aligned}
g_r&=Kr'+a\sum_jh_j+(D+\epsilon)\sum_{j,l}v_{j,l}, &g_{r'}&=Kr,\\
g_{h_j}&=ar+U/k-DV_j, &g_{v_{j,l}}&=(D+\epsilon)r-Dh_j,\\
g_{u_a}&=k^{-1}\sum_jh_j.
\end{aligned}
\tag{G2}
$$

Define the strictly positive reference margin

$$
\Delta=K-ka-km(D+\epsilon)>0.
\tag{G3}
$$

The two references, if initially aligned, cannot change in zero-temperature heat-bath dynamics: their local fields remain aligned with them, regardless of the remaining spins. At a finite inverse temperature `B`, until the first erroneous reference update their conditional error probabilities are at most `exp(-2B Delta)`.

All estimates below are invariant under global reversal. We may condition on `r=+1`; this does not remove the global symmetry of the actual initial Gibbs law.

## 3. Genuine Gibbs initialization

Put

$$
c=\frac1{10},\qquad \beta_0=c/D,
\quad 0\lt \epsilon\le D/10.
\tag{G4}
$$

Let the actual initial law be the full Gibbs law proportional to `exp(-beta_0 H)`. Integrating out the followers and drivers, conditional on `r=+1`, gives hub weights proportional to

$$
\exp\left(\beta_0 a\sum_jh_j\right)
\prod_{j=1}^{k}\left[2\cosh\{\beta_0(D+\epsilon-Dh_j)\}\right]^m
\left[2\cosh\left(\frac{\beta_0}{k}\sum_jh_j\right)\right]^N.
\tag{G5}
$$

The `r'` factor separates. If exactly `q` hubs are negative, the follower factor is at most its value at all positive hubs, because `|sum_j h_j| \le  k` and `cosh` increases with absolute argument. Hence the ratio of that hub configuration's weight to the all-positive configuration is at most `z^q`, where

$$
z=e^{-2\beta_0a}
\left[\frac{\cosh\{\beta_0(2D+\epsilon)\}}
{\cosh(\beta_0\epsilon)}\right]^m.
\tag{G6}
$$

The elementary inequality `log cosh x \le  x^2/2` and `epsilon/D \le  1/10` give

$$
\log z\le -c(m+1/2)+\frac m2(2c+c\epsilon/D)^2
\le -\frac m{16}.
\tag{G7}
$$

Indeed `c-(21/100)^2/2 = 1559/20000 > 1/16`; the extra `-c/2` only improves the bound. We have therefore proved

$$
\Pr(\exists j:h_j\ne r)
\le (1+e^{-m/16})^k-1.
\tag{G8}
$$

Since `r'` only couples to `r`,

$$
\Pr(r'\ne r)=\frac1{1+e^{2\beta_0K}}
\le e^{-2\beta_0K}.
\tag{G9}
$$

Write

$$
e_0=(1+e^{-m/16})^k-1+e^{-2\beta_0K}.
\tag{G10}
$$

Conditioning the actual Gibbs law on the good initialization event `r'=r` and `h_j=r` for every hub costs at most `e_0` in total variation. Under that conditional law and `r=+1`, all drivers and followers are independent, with respective means

$$
\eta_0=\tanh(\beta_0\epsilon),\qquad \tanh\beta_0.
\tag{G11}
$$

No assumption of a non-Gibbs initialized ordered follower population has been made.

## 4. A finite warm preparation stage

Give every spin an independent rate-one Poisson clock. On ringing, resample that spin from its heat-bath conditional at inverse temperature `B`, where

$$
B>\beta_0,\qquad B\epsilon\le1/8,\qquad D>8N/k.
\tag{G12}
$$

Run for a finite time `T>0`. Define an auxiliary preparation process that keeps `r,r',h_1,...,h_k` fixed at `+1`, but updates drivers and followers using their actual conditional heat baths. In that auxiliary process drivers remain independent with means bounded by `tanh(B epsilon) \le  1/8`. Followers have field 1.

At any fixed time, Hoeffding's inequality for `m` independent variables in `[-1,1]` yields

$$
\Pr\{V_j>m/4\}\le e^{-m/128}.
\tag{G13}
$$

If `V_j \le  m/4`, then uniformly over all follower configurations

$$
g_{h_j}\ge a-N/k-Dm/4
> D(m/4+1/8)\ge mD/8.
\tag{G14}
$$

Thus the probability of an erroneous hub resampling at such a clock ring is at most `exp(-B mD/4)`. Until the first departure from the frozen auxiliary references or hubs, the actual process and auxiliary process can use identical clocks and uniforms. The union bound over clock rings, or Campbell's formula, gives a coupling error at most

$$
e_{\rm warm}=kT\{e^{-m/128}+e^{-BmD/4}\}
+2T e^{-2B\Delta}.
\tag{G15}
$$

The driver-tail estimate is applied in the frozen auxiliary process. It is not incorrectly applied to a law conditioned on having had no prior failure. The first-failure coupling is what transfers it to the true process.

At the end of auxiliary preparation, the drivers and followers are still independent, all hubs and references are positive, and the common driver mean is

$$
\eta=e^{-T}\tanh(\beta_0\epsilon)
+(1-e^{-T})\tanh(B\epsilon)\in[0,1/8].
\tag{G16}
$$

Each follower is negative with probability at most

$$
e_F=e^{-T}+e^{-2B}.
\tag{G17}
$$

This is a bound on the expected negative fraction, not a claim that every follower is positive. It avoids a spurious extra factor `N` in preparation cost. The exact pulse formula below also permits these imperfectly prepared followers.

## 5. Cold-stage decoupling and an exact trigger mechanism

Now consider the limiting zero-temperature heat bath for a finite cold time, starting from the auxiliary warm law. References stay positive by (G3). Driver fields are either `epsilon` or `2D+epsilon`, both strictly positive. Thus a negative driver becomes positive at its first cold clock ring, and no driver ever becomes negative.

The stronger choice `D>8N/k`, together with the quarter-unit offset in `a/D`, removes follower feedback from the sign of every hub field:

$$
\frac{g_{h_j}}D=\frac m2+\frac14+\frac{U}{kD}-V_j,
\qquad \left|\frac{U}{kD}\right|\lt \frac18.
\tag{G18}
$$

Because `m` is divisible by 4 and `V_j` is an even integer,

$$
g_{h_j}>0\iff V_j\le m/2,
\qquad
g_{h_j}\lt 0\iff V_j\ge m/2+2.
\tag{G19}
$$

There are no zero hub fields, and these signs hold for every possible follower configuration.

Let `Z_j(t)` count the still-negative drivers for hub `j`, and let

$$
q=m/4-1,\qquad
\tau_j=\inf\{t\ge0:Z_j(t)\le q\}.
\tag{G20}
$$

At cold time `t`, `Z_j(t)` has the binomial law

$$
Z_j(t)\sim\operatorname{Bin}\left(m,\frac{1-\eta}{2}e^{-t}\right).
\tag{G21}
$$

Hub `j` stays positive until its first clock after `tau_j`, then turns negative permanently. Its switching time is

$$
T_j=\tau_j+E_j,
\qquad E_j\sim\operatorname{Exp}(1),
\tag{G22}
$$

with independent `E_j` and driver histories. In particular, the `T_j` are iid and are independent of every follower clock and initial follower value. This uses the memoryless property of a Poisson clock at an independent driver stopping time; it does not assert that every hub flips as soon as it becomes eligible.

Since `k` is odd, the follower field switches sign exactly once, at the sample median

$$
S=T_{((k+1)/2)}.
\tag{G23}
$$

It is positive before `S` and negative after `S`. If all followers start positive, their expected cold activity at deterministic time `t` is exactly

$$
\Phi(t)=\mathbb E\left[e^{-(t-S)}\mathbf1_{\{S\le t\}}\right].
\tag{G24}
$$

The hub clock delay is essential: for a single hub the trigger stays broad and the elementary exponential pulse cannot approach 1. Many independent hubs concentrate the median trigger, not the individual switching times.

For a follower whose initial cold negative probability is `q_0`, independent of the hub/driver processes, the exact formula is

$$
a_F(t)=\Phi(t)+q_0e^{-t}\{1-2F_S(t)\}.
\tag{G24a}
$$

Indeed, conditional on `S>t`, its negative probability and activity are `q_0e^{-t}`. Conditional on `S=s\le t`, its positive probability and activity are `e^{-(t-s)}-q_0e^{-t}`. Integrating these disjoint cases proves (G24a). In particular `|a_F(t)-Phi(t)|\le q_0\le e_F`; no all-positive preparation or factor `N` is required. The sign-insulated hub dynamics is the reason the triggering time is independent of all follower data and clocks.

## 6. Uniform finite-parameter pulse estimate

The following estimate avoids any unquantified law-of-large-numbers step and applies to the actual warm follower law.

Choose

$$
0\lt s\le1/8,\qquad m\ge16/s,
\qquad
t_0=\log\{2(1-\eta)\}.
\tag{G25}
$$

Here `t_0 >= log(7/4)>s`. At time `t`, the driver magnetization per spin has mean

$$
\mu(t)=1-(1-\eta)e^{-t}.
\tag{G26}
$$

For `t_-=t_0-s` and `t_+=t_0+s`,

$$
\mu(t_-)=1-e^s/2\le1/2-s/2,
$$
$$
\mu(t_+)=1-e^{-s}/2\ge1/2+7s/16.
\tag{G27}
$$

The second estimate uses `1-e^{-s} >= s-s^2/2` and `s\le 1/4`. As `2/m \le  s/8`, another Hoeffding bound gives, simultaneously for all hubs, an event with failure probability at most

$$
e_D=2k e^{-ms^2/32}
\tag{G28}
$$

on which

$$
V_j(t_-)\le m/2,
\qquad V_j(t_+)\ge m/2+2\quad (1\le j\le k).
\tag{G29}
$$

Equivalently `tau_j in (t_-,t_+]` for every hub. Driver monotonicity makes these two-time checks sufficient for the whole preceding and following intervals.

For each hub define two comparison spins: an early spin flips at its first hub clock after `t_-`, and a late spin flips at its first hub clock after `t_+`. On the event (G29), the early spin is at most the actual hub, and the actual hub is at most the late spin, pointwise for all times. These comparison processes use only hub clocks.

Put

$$
b_-=t_0+\log2-2s,
\qquad b_+=t_0+\log2+2s.
\tag{G30}
$$

The early spins at `b_-` have independent common mean `e^s-1 >= s`. The late spins at `b_+` have independent common mean `e^{-s}-1 \le  -s/2`. Hoeffding therefore bounds the probability that their sums have the wrong sign by

$$
e_H=e^{-ks^2/2}+e^{-ks^2/8}
\le2e^{-ks^2/8}.
\tag{G31}
$$

Except on an event of probability at most `e_D+e_H`, the actual hub sum stays positive throughout `[0,b_-]` and stays negative throughout `[b_+,infinity)`. The monotonicity of the comparison sums justifies the interval statement; there is no hidden union over a continuum of times.

A follower that starts positive and has no clock ring in the interval `(b_-,b_+]` is consequently still positive at `b_+`, where its field is negative and its next heat-bath update flips it with probability 1. The interval has length `4s`. A union bound gives the cold-stage follower activity lower bound

$$
e^{-4s}-e_F-e_D-e_H.
\tag{G32}
$$

This bound remains valid without assuming independence between a good-event indicator and a follower trajectory: the failures are subtracted by a union bound. In fact the cold good event is defined solely from drivers and hub clocks, but that additional independence is not needed.

Compare only the follower contribution to activity, whose range is [0,N/n]. Each total-variation coupling error therefore costs at most (N/n) times that error. Combining initial and warm-stage couplings gives the finite explicit estimate for the true Gibbs-initialized, finitely warm-prepared, zero-temperature-tested process:

$$
\boxed{
\mathcal A_{\rm CT,\infty}(T,b_+)
\ge
\frac N{N+km+k+2}
\left[e^{-4s}-e_F-e_D-e_H-e_0-e_{\rm warm}\right].
}
\tag{G33}
$$

Only follower activity is used in this lower bound. All other spins contribute nonnegative activity. The total number of spin updates per unit time is `n`; `mathcal A` is still the probability of a flip at a uniformly chosen attempted update, hence it lies in `[0,1]`.

## 7. Consistent parameter selection

Every error in (G33) can be made arbitrarily small with finite parameters in the following order; the order prevents circular scale assumptions.

1. Choose `s>0` small enough that `e^{-4s}` is as close to 1 as required.
2. Choose an odd `k` large enough that `e_H` is small.
3. Choose finite positive `T,B` large enough that `e_F=e^{-T}+e^{-2B}` is small.
4. Choose `m`, divisible by 4 and at least `16/s`, large enough that all three quantities `(1+e^{-m/16})^k-1`, `2k e^{-ms^2/32}`, and `kT e^{-m/128}` are small.
5. Choose finite `N` large enough that `N/(N+km+k+2)` is close to 1.
6. Choose `D` so large that `D>8N/k`, `beta_0=(1/10)/D\lt B`, and `kT e^{-BmD/4}` is small.
7. Choose any positive `epsilon \le  min(D/10,1/(8B))`. Thus all driver fields in the cold limit are strictly positive, while warm driver polarization stays below `1/8`.
8. Choose finite `K>ka+km(D+epsilon)` so large that both `exp(-2 beta_0 K)` and `2T exp(-2B Delta)` are small.

The time `b_+` is then defined by the actual finite parameters via (G16), (G25), and (G30). All estimates are uniform for `eta in [0,1/8]`, so choosing `epsilon` and `K` late does not invalidate earlier choices.

For any requested `delta>0`, choose the individual errors with a strict spare margin so that the right side of (G33) exceeds `1-delta/2`. This is a finite construction, although not an optimized one.

## 8. Removing the zero-temperature idealization

For the now-fixed finite graph and finite couplings, let the cold inverse temperature `C` tend to infinity. Each conditional heat-bath probability converges to its zero-temperature value, including `1/2` at a zero local field. Therefore the finite-state generator matrices and the activity observables converge entrywise. Matrix exponentials at the fixed finite cold time `b_+` converge as well. There exists a finite `C>B` for which the actual finite-temperature activity is still greater than `1-delta`, with the spare margin chosen in Section 7.

There is no exchange of an unbounded-volume limit and a low-temperature limit: all graph sizes, couplings, preparation times, and cold test times are fixed before `C` is chosen.


## 9. Deterministic discrete scans and strict cooling

Let a finite zero-field pairwise Hamiltonian have n spins. Write P_b for one
uniform random-scan heat-bath update at inverse temperature b, and a_b(s) for its
conditional flip probability. The continuous-time process in which every site
has a rate-one clock has generator L_b = n(P_b-I), hence

    exp(T L_b) = exp(-n T) sum_{j>=0} (n T)^j P_b^j / j!.

Take finite 0 \lt  b0 \lt  B \lt  C and nonnegative finite T,t. If

    gamma_b0 exp(T L_B) exp(t L_C) a_C > q,

then there are finite nonnegative integers i,j such that

    gamma_b0 P_B^i P_C^j a_C > q.

Indeed the left side is the countable convex combination of these quantities
with independent Poisson(nT), Poisson(nt) weights. If every term were at most q,
its average would be at most q. No claim about a particular most-likely count is
needed. The test is the next attempted update, after i+j previous attempts.

The resulting discrete schedule has plateaus. For these fixed finite i,j, every
entry of every update matrix and of the Gibbs initial distribution is a
continuous function of the finite couplings and inverse temperatures. The
strict positive excess therefore survives sufficiently small perturbations.
Replace the B plateau by i strictly increasing numbers near B and the C plateau
and final test temperature by j+1 strictly increasing numbers near C. Keep these
neighborhoods disjoint and above b0. This gives exactly the required strictly
increasing, positive, finite inverse-temperature sequence. If the observed
activity exceeds 1/2, the established first-two-update theorem implies that its
test index is at least three; there is no contradiction with that theorem.


## 10. Exact finite-clock law and the limiting activity pulse

Keep the finite gadget from Section 5, let
$p=(1-\eta)/2$, $q=m/4-1$, and $r_k=(k+1)/2$. Denote the eligibility
CDF, one-hub switching CDF, and median switching CDF by $F_\tau,F_T,F_S$.
The exact formulas are
$$
F_\tau(t)=\sum_{z=0}^{q}\binom mz(pe^{-t})^z(1-pe^{-t})^{m-z},
\qquad
F_T(t)=\int_0^t e^{-(t-v)}F_\tau(v)\,dv,
\tag{P1}
$$
$$
F_S(t)=\sum_{i=r_k}^{k}\binom ki F_T(t)^i[1-F_T(t)]^{k-i}.
\tag{P2}
$$
The eligibility time can have an atom at zero, which is included in (P1).
The added independent exponential clock makes $F_T$ continuous, with
$F_T(0)=0$, and
$F_T'(t)=F_\tau(t)-F_T(t)$. Its density is positive for $t>0$: the
positive probability of eligibility at time zero already gives a positive
contribution. Thus the median law has no atoms. Equations (P1)–(P2) follow
from the binomial driver law, the convolution with an exponential clock, and
the order-statistic event that at least $r_k$ hubs have switched.

Writing
$$
\Phi(t)=\int_0^t e^{-(t-v)}\,dF_S(v)
=F_S(t)-\int_0^t e^{-(t-v)}F_S(v)\,dv,
\tag{P3}
$$
and letting $q_0$ be the follower negative probability after auxiliary warm
preparation, the **entire** auxiliary cold activity is exactly
$$
\mathcal A_\infty^{\rm aux}(t)=
\frac{N[\Phi(t)+q_0e^{-t}(1-2F_S(t))]
       +kmpe^{-t}+k[F_\tau(t)-F_T(t)]}{N+km+k+2}.
\tag{P4}
$$
For the driver term, only a still-negative driver flips at its next clock.
For a hub, the flip event at a test clock is $\tau_j\le t\lt T_j$, of
probability $F_\tau(t)-F_T(t)$. References do not flip. The follower term
is (G24a). Adding these mutually exclusive choices of site proves (P4).
This is a finite-system law, not an assumption of simultaneous individual hub
flips. All local-field feedback is retained through the sign separation (G19).

**Proposition 2 (pulse profile away from its switching point).** There is a
sequence of finite prepared gadgets and finite cold inverse temperatures for
which the expected activity at cold sweep time $t$ converges, uniformly on
every compact interval not containing $t_* = \log4$, to
$$
f(t)=
\begin{cases}
0,&0\le t\lt \log4,\\
e^{-(t-\log4)},&t>\log4.
\end{cases}
\tag{P5}
$$
No value at $t=\log4$ is asserted by this proposition.

To prove it, take $s\downarrow0$, choose the remaining parameters by
Section 7 with every displayed error tending to zero, and choose
$B\epsilon\to0$. Then $\eta\to0$, so $t_0\to\log2$.
Equations (G28)–(G31) imply $S\to\log4$ in probability. Also
$q_0\to0$ and $N/n\to1$. On a compact interval to the left of
$\log4$, $\Phi(t)\le\Pr(S\le t)$ tends uniformly to zero. On a
compact interval to its right, split the expectation in (G24) into
$|S-\log4|\le\varepsilon$ and its complement. On the first event,
the integrand converges uniformly to $e^{-(t-\log4)}$; the second event
has vanishing probability and the integrand lies in [0,1]. The other-site
fraction tends to zero, so (P4) gives (P5). The initial and warm coupling
errors vanish by the same parameter choices. Finally, for each finite model
choose its finite cold temperature so that the matrix-exponential and
activity errors are arbitrarily small on the relevant bounded time interval.
A diagonal choice over increasing bounded intervals proves the assertion.

For any fixed $c\in(1/2,1)$, compact subintervals of
$(\log4,\log4+\log(1/c))$ therefore have expected activity above $c$
for all sufficiently accurate members of the sequence. This is a pulse on
the ordinary unconditioned process. It is not a trajectory ensemble biased
towards high activity. Section 11 transfers such a fixed finite-model window
to a deterministic discrete schedule. Neither (P4) nor (P5) implies a bound
on the average taken from the original Gibbs initialization over the whole
preparation and cooling history.

## 11. Deterministic sweep-time transfer by replication

The existence bridge above is enough to disprove a universal bound. A stronger
transfer is available when a time window or an activity profile is desired.
Take R independent copies of the same n-spin Hamiltonian. Their total
Hamiltonian is still zero-field and pairwise, with Rn sites, and the initial
Gibbs law is a product. In each global random-scan attempt, a fixed copy is
selected with probability 1/R and receives one update P_b. Its exact marginal
kernel is

    Q_{b,R} = I + (P_b-I)/R.

Consequently, after floor(RnT) warm attempts and floor(Rnt) cold attempts, the
expected aggregate activity of all R copies equals the one-copy expression

    gamma_b0 Q_{B,R}^{floor(RnT)} Q_{C,R}^{floor(Rnt)} a_C.

The copies need not remain independent under discrete global scan; exchangeable
one-copy marginals suffice for this equality. The elementary finite-matrix
Euler limit gives, uniformly for t in every fixed bounded interval,

    Q_{C,R}^{floor(Rnt)} -> exp(nt(P_C-I)).

One proof expands log(I+A/R)=A/R+O(R^-2) for the fixed bounded matrix A=P_C-I;
the exponent error is O(R^-1) uniformly for t in a compact interval. The finitely
many small R may be discarded. The warm factor has the same limit. Thus any
strict continuous-time lower bound throughout a compact interval transfers to
one deterministic finite discrete schedule for all corresponding time indices,
for sufficiently large R. It concerns expected activity, not a pathwise claim
that every attempted spin actually flips.

A finite collection of strict inequalities is preserved by the strictly
increasing temperature perturbation from Section 9. If a connected interaction
graph is desired, add sufficiently small nonzero pair couplings between copies.
Finite-horizon continuity preserves the same strict inequalities and global
spin-reversal symmetry. The unperturbed single gadget is already connected.

## 12. Stability and exactly describable parameters

Finite-horizon activity is continuous in all couplings and inverse temperatures.
Hence any strict example has a nonempty open parameter neighborhood, with the
same number of spins and attempted updates, consisting of strict examples.
This yields perturbation stability, rather than a numerical equality case.

It also permits descriptions for which every Gibbs weight and every heat-bath
transition is rational. Given a strict finite example, choose a large integer M
and integers J'_ij approximating M J_ij. Choose a rational r>1 sufficiently close
to one, and increasing positive integers k_l with

    M k_l log(r) approximately b_l.

Use integer couplings J'_ij and inverse temperatures k_l log(r). Rescaling the
Hamiltonian shows that their effective dimensionless products approximate the
original b_l J_ij arbitrarily well. All Boltzmann weights are integer powers of
the positive rational r, and all transition probabilities, normalization
constants and finite-step activities are rational. For close enough
approximations the strict excess survives. This is an existence statement for
an exact finite certificate; it does not claim that a huge state matrix has
been enumerated or that a particular rational instance has been computed.


## 13. Consequences, comparison with prior work, and limits

Theorem 1 determines the best pointwise universal activity constant for the
stated Ising class. Its value is the elementary probability ceiling one;
monotone cooling and thermal initialization supply no smaller universal
constant. The counterexample is not produced by a nonuniform scan, a chosen
nonequilibrium initial distribution, external fields, multispin moves, or a
heating step. The combination of an entropic preparation layer, an insulated
integer threshold, and an order-statistic switch gives a quantitative family
and a pulse law, rather than an isolated sign violation.

Generic thermodynamic speed limits involve activity as a physical rate [4–6].
The present result restricts the validity of replacing the actual stepwise
activity by a universal half ceiling in this particular annealing class; it
does not refute speed limits that retain the actual activity. Topological
Wasserstein speed limits [5] also remain valid: our result concerns a proposed
additional dynamical ceiling, not their transport inequalities. Discrete-time
entropy-production conventions must be distinguished when drawing further
consequences [7]. No new entropy-production or energy-relaxation bound is
claimed here.

Quenched Ising systems and activity-biased ensembles already have rich
dynamical behavior [8,9]. Our claim is not the first cooling-induced response
or finite-time change in an Ising system. It is the sharp no-smaller-constant
result under the exact, unbiased, Gibbs-initialized, strictly cooling,
zero-field pairwise single-spin model, with a construction that keeps every
site dynamical and its reverse influence explicit. The public regular-graph
two-step result [2] is a related mathematical baseline, but its configuration
graphs and energy functions do not settle this model.

Decorated-spin thermodynamics and delayed relaxation also have a substantial
prior history. Miyashita, Tanaka, and Hirano [10] studied nonmonotonic
correlation relaxation in a frustrated, zero-field pairwise Ising cluster
after a quench from a finite-temperature Gibbs state. Tanaka and Miyashita
[11] quantified entropy-induced kinetic suppression in decorated lattices.
Kikuchi, Togawa, and Tanaka [12] analyzed how auxiliary spins alter effective
temperature and local flip rates in simulated annealing. Thus cosh integration
over auxiliary spins, entropic effects, and nonmonotonic relaxation are
background mechanisms. The additional ingredients here are the threshold
whose sign is independent of the follower configuration, concentration of the
median of asynchronous hub switches, and amplification into normalized
activity of the entire spin system. Together they yield the sharp all-time
supremum under the stated Gibbs-start, zero-field, uniform single-spin
constraints. The comparison is limited to the primary works examined and
does not assert exhaustive priority.

Several questions remain outside the proof. The average activity from the
original initialization over an entire finite schedule may satisfy additional
inequalities; a high pulse does not answer that question. The construction
uses growing system size, unbounded interaction degree and separated scales.
It gives no typical-instance conclusion for SK disorder, no claim of faster
optimization, and no resource-efficient physical implementation. The coupling
magnitudes can be uniformly rescaled, but this does not bound all
dimensionless inverse-temperature products. The first-two-update result in
Appendix A remains valid and prevents the constructed violation from occurring
in either of those two attempts.

The arguments here are written finite-state probability and analysis proofs.
Any computational tables are finite diagnostics or exact evaluations of their
stated expressions, not a replacement for those proofs. No machine-checked
proof or external peer-review acceptance is claimed.

## References

1. Y. Luo, Y.-Z. Zhen, X. Liu, D. Ebler and O. Dahlsten, *Bound on annealing performance from stochastic thermodynamics, with application to simulated annealing*, Physical Review E **108**, 054119 (2023). [DOI](https://doi.org/10.1103/PhysRevE.108.054119); [author manuscript](https://arxiv.org/html/2311.10424v1).
2. *The sharp two-step activity bound for Glauber annealing on regular graphs*, public research manuscript, fixed source version (2026). [Full text](https://github.com/LUOLINGc325/EDGE-Public/blob/a2c6b6218c09defa05db9e7890bd56fbadce4b38/papers/glauber-activity-counterexample/continuations/sharp-two-step-activity/paper.en.md). This is a related research manuscript, not a claimed peer-reviewed publication.
3. *A Bridge Mechanism for Excess Activity in Glauber Annealing*, public research manuscript, fixed source version (2026). [Full text](https://github.com/LUOLINGc325/EDGE-Public/blob/a2c6b6218c09defa05db9e7890bd56fbadce4b38/papers/glauber-annealing-activity-counterexample/paper.en.md).
4. N. Shiraishi, K. Funo and K. Saito, *Speed Limit for Classical Stochastic Processes*, Physical Review Letters **121**, 070601 (2018). [DOI](https://doi.org/10.1103/PhysRevLett.121.070601).
5. T. V. Vu and K. Saito, *Topological Speed Limit*, Physical Review Letters **130**, 010402 (2023). [DOI](https://doi.org/10.1103/PhysRevLett.130.010402).
6. J. S. Lee, S. Lee, H. Kwon and H. Park, *Speed Limit for a Highly Irreversible Process and Tight Finite-Time Landauer's Bound*, Physical Review Letters **129**, 120603 (2022). [DOI](https://doi.org/10.1103/PhysRevLett.129.120603).
7. S. Lee, J. S. Lee and J.-M. Park, *Speed limits for discrete-time Markov chains*, Physical Review E **112**, 044132 (2025). [DOI](https://doi.org/10.1103/51w9-15cd).
8. J. Meibohm and M. Esposito, *Finite-Time Dynamical Phase Transition in Nonequilibrium Relaxation*, Physical Review Letters **128**, 110603 (2022). [DOI](https://doi.org/10.1103/PhysRevLett.128.110603). The present comparison uses the publisher abstract and metadata, rather than asserting a full audit of this work.
9. J. Guioth and R. L. Jack, *Dynamical phase transition in the activity-biased fully-connected random field Ising model: connection with glass-forming systems*, Journal of Statistical Mechanics: Theory and Experiment **2021**, 103206. [DOI](https://doi.org/10.1088/1742-5468/ac2895). The comparison is limited to the retrieved primary description of the activity-biased ensemble.

10. S. Miyashita, S. Tanaka and M. Hirano, *Nonmonotonic Relaxation in Systems with Reentrant-Type Interaction*, Journal of the Physical Society of Japan **76**, 083001 (2007). [DOI](https://doi.org/10.1143/JPSJ.76.083001); [author manuscript](https://arxiv.org/pdf/cond-mat/0702359).
11. S. Tanaka and S. Miyashita, *Mechanism of Slow Relaxation due to Screening Effect in a Frustrated System*, Journal of the Physical Society of Japan **78**, 084002 (2009). [DOI](https://doi.org/10.1143/JPSJ.78.084002); [author manuscript](https://arxiv.org/pdf/0711.3261).
12. S. Kikuchi, N. Togawa and S. Tanaka, *Dynamical process of a bit-width reduced Ising model with simulated annealing*, IEEE Access **11**, 95493–95506 (2023). [DOI](https://doi.org/10.1109/ACCESS.2023.3310875); [author manuscript](https://arxiv.org/html/2304.12796v2).

# Appendix A. The preserved two-update Boolean-cube theorem

This appendix retains the full previously established arbitrary-energy
two-update result, with equation labels prefixed by A. Its stronger Hamiltonian
scope and shorter time scope are distinct from Theorem 1. In particular,
the all-time counterexample does not weaken or discard these correct bounds.

## A.1. Model and statement

Fix an integer $n\geq1$, let $\Omega=\{-1,+1\}^n$, and let $H:\Omega\to\mathbb R$ be any finite-valued energy function. For a configuration of all spins except $i$, define its local field by

$$
h_i(s_{-i})=\frac{H(s_i=-1,s_{-i})-H(s_i=+1,s_{-i})}{2}.
\tag{A1}
$$

Thus the dependence of $H$ on $s_i$, with all other spins fixed, is a constant minus $s_i h_i$. For an inverse temperature $r\geq0$, write

$$
m_i^r(s_{-i})=\tanh\!\bigl(rh_i(s_{-i})\bigr).
\tag{A2}
$$

A heat-bath update chooses a coordinate uniformly from $\{1,\ldots,n\}$ and resamples it from its Gibbs conditional distribution at inverse temperature $r$. If coordinate $i$ is selected, the probability that it changes sign is

$$
c_i^r(s)=\frac{1-s_i m_i^r(s_{-i})}{2}.
\tag{A3}
$$

This is the Glauber acceptance probability $1/[1+e^{r(H(s^{(i)})-H(s))}]$, where $s^{(i)}$ denotes the configuration with spin $i$ flipped. Let $P_r$ denote the resulting Markov transition on probability laws. For any law $p$, define the activity of an update at inverse temperature $r$ by

$$
\mathcal A_r(p)
=\frac1n\sum_{i=1}^n\mathbb E_p[c_i^r]
=\frac12-\frac1{2n}\sum_{i=1}^n
  \mathbb E_p[s_i m_i^r].
\tag{A4}
$$

The quantity is evaluated **before** the update whose temperature is $r$.

We call a probability law $p$ **energy-passive** when

$$
H(s)\leq H(t)\quad\Longrightarrow\quad p(s)\geq p(t)
\qquad(s,t\in\Omega).
\tag{A5}
$$

Thus equal-energy configurations have equal probabilities. Nonnegative probabilities are allowed to vanish. All inverse temperatures below are finite. Starting from a passive law $p$, consider the two updates

$$
p_0=p,\qquad p_1=P_b p,\qquad p_2=P_c p_1,
\qquad b,c\geq0.
\tag{A6}
$$

No ordering between $b$ and $c$ is required.

**Theorem A.1 (two-update bound).** For the process in (A6),

$$
\mathcal A_b(p)\leq\frac12,
\tag{A7}
$$

and

$$
\boxed{
\mathcal A_c(p_1)
\leq\frac12-
\frac1{2n^2}\sum_{i=1}^n
\mathbb E_p
\left[
\tanh(bh_i)\tanh(ch_i)
\right]
\leq\frac12.}
\tag{A8}
$$

Consequently, the arithmetic mean of the two actual update activities is at most $1/2$. If $p$ has full support, $b>0$, $c>0$, and $H$ is nonconstant, the first inequality in (A8) implies $\mathcal A_c(p_1)\lt 1/2$. The coefficient $1/(2n^2)$ in the diagonal gap is sharp, as shown in Section A.4.

The theorem applies to arbitrary higher-order Boolean interactions and arbitrary external fields. In particular, it includes every finite zero-field pairwise Ising Hamiltonian.

**Gibbs corollary.** For every $a\geq0$, the Gibbs law
$\gamma_a(s)=e^{-aH(s)}/\sum_x e^{-aH(x)}$ is passive and has full support. Thus Theorem A.1 applies to every triple of finite inverse temperatures $a,b,c\geq0$, including the physical cooling regime $a\leq b\leq c$.

## A.2. A conditional two-spin inequality

We first prove the only nontrivial positivity statement used in the argument.

**Lemma A.2 (passive two-spin block).** On the four states $s,t\in\{-1,+1\}$, let

$$
E(s,t)=-us-vt-Jst.
\tag{A9}
$$

Here $u,v,J\in\mathbb R$. Let $w(s,t)\geq0$ be any weights that are nonincreasing in $E$, in the sense of (A5). The weights need not sum to one. Let $T_s^b$ and $T_t^b$ be conditional heat-bath expectation operators for this energy at inverse temperature $b$. If $b,c\geq0$, then

$$
\sum_{s,t} w(s,t)\left[
T_t^b\{s\tanh(c(u+Jt))\}
+T_s^b\{t\tanh(c(v+Js))\}
\right]\geq0.
\tag{A10}
$$

### A.2.1. Expansion and elementary inequalities

Changing the sign of one spin changes the sign of $J$ and of its associated field. This bijective relabeling preserves the energy ordering, passivity of the weights, heat-bath transitions and the corresponding alignment observables. It therefore suffices to prove the lemma for $J\geq0$.

For $r\geq0$, define

$$
A_r(x)=\frac{\tanh(r(x+J))+\tanh(r(x-J))}{2},
\qquad
B_r(x)=\frac{\tanh(r(x+J))-\tanh(r(x-J))}{2}.
\tag{A11}
$$

The function $A_r$ is odd and $B_r$ is even. For $x\geq0$, the following facts hold:

$$
0\leq A_r(x)\leq1,\qquad 0\leq B_r(x)\leq1.
\tag{A12}
$$

Moreover, $A_r(x)$ is nondecreasing in $x$, while $B_r(x)$ is nonincreasing on $[0,\infty)$. The first assertion follows from monotonicity of $\tanh$. For the second, when $r>0$, use

$$
B_r(x)=
\frac{\sinh(2rJ)}{\cosh(2rx)+\cosh(2rJ)};
\tag{A13}
$$

when $r=0$, both functions vanish. Two further useful consequences of (A11) are

$$
0\leq x\leq J\ \Longrightarrow\ B_r(x)\geq A_r(x),
\tag{A14}
$$

$$
x\geq J\ \Longrightarrow\ A_r(x)\geq B_r(x).
\tag{A15}
$$

We will also use the identities

$$
A_r(x)+B_r(x)=\tanh(r(x+J)),\qquad
A_r(x)-B_r(x)=\tanh(r(x-J)).
\tag{A16}
$$

Heat-bath resampling of $t$, with $s$ fixed, gives conditional mean $\tanh(b(v+Js))=A_b(v)+B_b(v)s$. Expanding the two terms in (A10) therefore gives

$$
F(s,t)=K+C_s s+C_t t,
\tag{A17}
$$

where

$$
\begin{aligned}
K&=B_c(u)B_b(v)+B_c(v)B_b(u),\\
C_s&=A_c(u)+B_c(u)A_b(v),\\
C_t&=A_c(v)+B_c(v)A_b(u).
\end{aligned}
\tag{A18}
$$

Thus it remains to prove $\sum_{s,t}w(s,t)F(s,t)\geq0$.

### A.2.2. Fields of the same sign

By flipping both spins and exchanging them when necessary, assume $u\geq v\geq0$. All three coefficients $K,C_s,C_t$ in (A18) are nonnegative. We additionally claim that $F_{+-}=K+C_s-C_t\geq0$. Using (A16), write

$$
F_{+-}=A_c(u)-A_c(v)
+B_c(u)\tanh(b(v+J))-B_c(v)\tanh(b(u-J)).
\tag{A19}
$$

If $u\leq J$, every term on the right, with the two $A_c$ terms grouped together, is nonnegative. Suppose $u\geq J$, and put $x=\tanh(b(v+J))$ and $y=\tanh(b(u-J))$; both belong to $[0,1]$.

If $u-v\leq2J$, then $x\geq y$, and $B_c(u)\leq B_c(v)$. Consequently,

$$
\begin{aligned}
F_{+-}
&\geq A_c(u)-A_c(v)+(B_c(u)-B_c(v))y\\
&\geq A_c(u)-A_c(v)+B_c(u)-B_c(v)\\
&=\tanh(c(u+J))-\tanh(c(v+J))\geq0.
\end{aligned}
\tag{19a}
$$

If $u-v\geq2J$, both $u-J$ and $u+J$ are at least $v+J$, so $A_c(u)\geq\tanh(c(v+J))=A_c(v)+B_c(v)$. Dropping the nonnegative $B_c(u)x$ and using $y\leq1$ in (A19) gives

$$
F_{+-}\geq A_c(u)-A_c(v)-B_c(v)\geq0.
\tag{19b}
$$

The nondecreasing energy orders and prefix sums are then:

| Parameter regime | Energy order | Prefix sums of $F$ |
|---|---|---|
| $u\leq J$ | $++ , -- , +- , -+$ | $F_{++},\ 2K,\ 2K+F_{+-},\ 4K$ |
| $v\leq J\leq u$ | $++ , +- , -- , -+$ | $F_{++},\ 2(K+C_s),\ 2K+F_{+-},\ 4K$ |
| $J\leq v$ | $++ , +- , -+ , --$ | $F_{++},\ 2(K+C_s),\ 3K+C_s+C_t,\ 4K$ |

All entries are nonnegative. To verify the order, observe that $E_{++}$ is minimal, $E_{+-}\leq E_{-+}$, $E_{--}-E_{+-}=2(u-J)$, and $E_{--}-E_{-+}=2(v-J)$. The summation-by-parts argument in Section A.2.4 therefore proves the lemma in this case.

### A.2.3. Opposite-sign fields

After exchanging the two spins and, if needed, flipping both spins, we may assume

$$
u\geq w\geq0,\qquad v=-w.
\tag{A20}
$$

Then

$$
\begin{aligned}
K&=B_c(u)B_b(w)+B_c(w)B_b(u)\geq0,\\
C_s&=A_c(u)-B_c(u)A_b(w),\\
C_t&=-A_c(w)+B_c(w)A_b(u).
\end{aligned}
\tag{A21}
$$

We establish three inequalities:

$$
F_{++}\geq0,\qquad F_{+-}\geq0,
\qquad u\geq J\ \Longrightarrow\ C_s\geq0.
\tag{A22}
$$

First, the monotonicity properties following (A12), together with $u\geq w$, give

$$
C_s+C_t
=A_c(u)-A_c(w)
+B_c(w)A_b(u)-B_c(u)A_b(w)\geq0.
\tag{A23}
$$

Since $F_{++}=K+C_s+C_t$, its nonnegativity follows.

Next, expand

$$
\begin{aligned}
F_{+-}
={}&A_c(u)+A_c(w)\\
&+B_c(u)[B_b(w)-A_b(w)]
+B_c(w)[B_b(u)-A_b(u)].
\end{aligned}
\tag{A24}
$$

If $u\leq J$, both square brackets are nonnegative by (A14). In the mixed regime $w\leq J\leq u$, put
$x=\tanh(b(J-w))$ and $y=\tanh(b(u-J))$, so $0\leq x,y\leq1$. Equation (A24) becomes

$$
F_{+-}=A_c(u)+A_c(w)+B_c(u)x-B_c(w)y.
\tag{A25}
$$

If $u+w\leq2J$, monotonicity of $\tanh$ gives $x\geq y$. Since $B_c(u)\leq B_c(w)$ and $y\leq1$,

$$
\begin{aligned}
F_{+-}
&\geq A_c(u)+A_c(w)+(B_c(u)-B_c(w))y\\
&\geq A_c(u)+A_c(w)+B_c(u)-B_c(w)\\
&=\tanh(c(u+J))-\tanh(c(J-w))\geq0.
\end{aligned}
\tag{25a}
$$

If $u+w\geq2J$, both $u-J$ and $u+J$ are at least $J-w$. Hence $A_c(u)\geq\tanh(c(J-w))=B_c(w)-A_c(w)$. Dropping the nonnegative $B_c(u)x$ and using $y\leq1$ in (A25) gives

$$
F_{+-}\geq A_c(u)+A_c(w)-B_c(w)\geq0.
\tag{25b}
$$

Finally, if $J\leq w\leq u$, use the ungrouped form of (A24), the bounds $A_b(u),A_b(w)\leq1$, and (A15):

$$
F_{+-}
\geq K+[A_c(u)-B_c(u)]+[A_c(w)-B_c(w)]
\geq0.
\tag{A26}
$$

These three cases prove the second assertion of (A22). For its last assertion, (A12) and (A15) give, when $u\geq J$,

$$
C_s=A_c(u)-B_c(u)A_b(w)
\geq A_c(u)-B_c(u)\geq0.
\tag{A27}
$$

### A.2.4. Energy ordering and summation by parts

Omitting the common additive constant, the energies under (A20) are

$$
E_{++}=-J-u+w,
\quad E_{--}=-J+u-w,
\quad E_{+-}=J-u-w,
\quad E_{-+}=J+u+w.
\tag{A28}
$$

The signs of $u-J$ and $w-J$ yield the following nondecreasing energy orders and corresponding prefix sums of $F$:

| Parameter regime | Energy order | Prefix sums of $F$ |
|---|---|---|
| $u\leq J$ | $++ , -- , +- , -+$ | $F_{++},\ 2K,\ 2K+F_{+-},\ 4K$ |
| $w\leq J\leq u$ | $++ , +- , -- , -+$ | $F_{++},\ 2(K+C_s),\ 2K+F_{+-},\ 4K$ |
| $J\leq w$ | $+- , ++ , -- , -+$ | $F_{+-},\ 2(K+C_s),\ 2K+F_{+-},\ 4K$ |

For example, $E_{--}-E_{+-}=2(u-J)$, $E_{++}-E_{+-}=2(w-J)$, and $E_{--}-E_{++}=2(u-w)\geq0$; $E_{-+}$ is maximal. These identities verify all three orders. Boundary equalities allow either listed order of the tied states.

Every prefix sum in the table is nonnegative by (A21)–(A27). In either the same-sign or opposite-sign case, let $q_1\geq q_2\geq q_3\geq q_4\geq0$ be the passive weights in the relevant order, and let $S_\ell$ be the corresponding prefix sums. Summation by parts gives

$$
\sum_{r=1}^{4}q_rF_r
=(q_1-q_2)S_1+(q_2-q_3)S_2+(q_3-q_4)S_3+q_4S_4
\geq0.
\tag{A29}
$$

Equal energies have equal weights under the passivity convention (A5), so ties cause no ambiguity. The identity also covers zero weights and the identically zero four-state weight vector. This completes the proof of Lemma A.2. $\square$

## A.3. Proof of the dimension-free theorem

Define the alignment observable

$$
M_i^c(s)=s_i m_i^c(s_{-i}).
\tag{A30}
$$

Let $T_j^b$ denote heat-bath expectation when only coordinate $j$ is resampled. Because the coordinate is selected uniformly,

$$
\sum_i\mathbb E_{p_1}M_i^c
=\frac1n\sum_{i,j}\mathbb E_p[T_j^bM_i^c].
\tag{A31}
$$

For $i=j$, the local field does not depend on the resampled spin, and its new conditional mean is $m_i^b$. Therefore

$$
T_i^bM_i^c=m_i^b m_i^c
=\tanh(bh_i)\tanh(ch_i)\geq0.
\tag{A32}
$$

For $i\ne j$, freeze all coordinates except $i,j$. Any function on the remaining four points has a unique expansion

$$
H(s_i,s_j\mid s_{-\{i,j\}})
=C-u s_i-v s_j-Js_i s_j.
\tag{A33}
$$

The coefficients may depend on the frozen coordinates. Restricting the weights $p(s)$ to this four-state face preserves their energy ordering. The fields for the two coordinates are $u+Js_j$ and $v+Js_i$. Apply Lemma A.2 directly to the four **unnormalized** weights on the face, and sum over all frozen configurations. A zero-mass face contributes zero, so no conditional probability on a null event is needed. This gives

$$
\mathbb E_p
[T_j^bM_i^c+T_i^bM_j^c]\geq0.
\tag{A34}
$$

Grouping the ordered off-diagonal terms in (A31) into unordered pairs and using (A32)–(A34), we obtain

$$
\sum_i\mathbb E_{p_1}M_i^c
\geq\frac1n\sum_i\mathbb E_p
[\tanh(bh_i)\tanh(ch_i)].
\tag{A35}
$$

Substitution into (A4) proves (A8).

For the first update, fix $s_{-i}$ and write $p_+,p_-$ for the two unnormalized endpoint weights. If $h_i\geq0$, then $H(+1,s_{-i})\leq H(-1,s_{-i})$, so passivity gives $p_+\geq p_-$. If $h_i\leq0$, both inequalities reverse. Therefore

$$
(p_+-p_-)\tanh(bh_i)\geq0.
\tag{A36}
$$

Summing (A36) over all $s_{-i}$ and all $i$ proves (A7). Averaging (A7) and (A8) proves the asserted bound on the two-update mean.

Finally, the Boolean cube is connected. If $H$ is nonconstant, some single-spin edge has unequal endpoint energies. The associated $h_i$ is nonzero on at least one face, which has positive $p$-probability when $p$ has full support. When $b,c>0$, the corresponding product in (A32) is strictly positive. All other products are nonnegative, making the subtracted term in (A8) strictly positive. This proves strictness. $\square$

## A.4. Sharpness of the diagonal coefficient

Let $p$ be uniform, fix $h\ne0$, and take the one-body energy

$$
H(s)=-h s_1.
\tag{A37}
$$

The uniform law is passive under (A5). The local field is $h_1=h$, while every other local field vanishes. During the first random-scan update, coordinate 1 is selected with probability $1/n$. If selected, its new mean is $\tanh(bh)$; otherwise its mean remains zero. Hence

$$
\mathbb E_{p_1}s_1=\frac{\tanh(bh)}n,
\qquad
\mathcal A_c(p_1)=\frac12-
\frac{\tanh(bh)\tanh(ch)}{2n^2}.
\tag{A38}
$$

This attains (A8) exactly. For positive $b,c$, the product is strictly positive, so no larger universal coefficient can replace $1/(2n^2)$ in front of the same diagonal sum.

## A.5. Interpretation and boundary of the result

The activity conjecture for simulated annealing asks for an upper bound at each update, not merely at equilibrium. Equation (A8) confirms this bound at the second update on the full Boolean-cube proposal graph, for the larger class of passive initial laws and with no temperature-order restriction. The estimate is uniform in dimension, in the interaction order and in all coupling signs. Its essential structural ingredient is the compatibility of the two coordinate conditional fields with a common four-state energy function.

Theorem A.1 alone does not prove the bound after three or more updates. The present proof supplies no invariant ensuring that the updated distribution meets the initial energy-ordering hypothesis, so the argument leading to (A34) cannot be iterated without an additional result. Neither a failed local-passivity argument nor finite numerical searches would settle the all-time question; Theorem 1 of the main text resolves it negatively.

The result is also distinct from arbitrary regular proposal-graph statements. The previously archived regular-graph counterexamples use proposal graphs that are not the random single-spin Boolean cube. They therefore do not contradict the present theorem.



# Appendix B. An exact finite parameter certificate

This appendix gives a specific finite Hamiltonian and finite preparation and
test temperatures. It certifies a continuous-time activity above 57/100 from
the true Gibbs law; Section 9 then proves the existence of a finite
deterministic strictly cooling discrete schedule for the same Hamiltonian.
Appendix C gives a separate, completely specified connected replica witness,
including exact integer counts and every strictly increasing temperature.

## B.0. Rational evaluation of the cold clock expressions

For fair initial drivers and $\ell=m/4\ge2$, put $z=e^{-t}$. Expanding
the binomial tail in (P1) yields
$$
F_\tau(t)=1+\sum_{h=\ell}^{m}c_hz^h,
\qquad
c_h=(-1)^{h-\ell+1}\binom mh\binom{h-1}{\ell-1}2^{-h}.
\tag{B0a}
$$
To verify the coefficient, use
$\binom mj\binom{m-j}{h-j}=\binom mh\binom hj$ and
$\sum_{j=0}^{\ell-1}(-1)^j\binom hj=(-1)^{\ell-1}\binom{h-1}{\ell-1}$
for $h\ge\ell$. The coefficients from degree one through $\ell-1$
vanish. There is no degree-one term, so convolution in (P1) gives
$$
F_T(t)=1-z+\sum_{h=\ell}^{m}c_h\frac{z-z^h}{h-1}.
\tag{B0b}
$$
At $t=\log r$ with rational $r>1$, (B0b) and (P2) are rational.
Moreover, restricting (G24) to $a\lt S\le b$ gives
$$
\Phi(b)\ge e^{-(b-a)}[F_S(b)-F_S(a)].
\tag{B0c}
$$
For $m=200,k=101,N=2{,}020{,}000$, exact rational evaluation certifies
$$
\frac N{N+km+k+2}\frac35
 [F_S(\log5)-F_S(\log3)]>\frac{23}{40}.
\tag{B0d}
$$
For orientation, the one-hub CDFs are approximately 0.319807292210 and
0.591836734721, and the median CDFs are approximately 0.000085673049 and
0.969006028603. The ideal total-activity lower bound is approximately
0.575567193173. These rounded numbers are not used to decide the strict
inequality.

The accompanying standard-library script [verify_trigger_certificate.py](reproduction/verify_trigger_certificate.py)
performs the calculation with exact fractions. It independently reconstructs
the one-hub CDF from the pure-death chain: conditional on $j$ initially
negative drivers, the successive eligibility waiting rates are
$j,j-1,\ldots,\ell$, followed by the hub rate one. If $j\lt \ell$,
only that hub rate remains. Adding a distinct rate $j$ multiplies each
existing survival coefficient at rate $r$ by $j/(j-r)$, and the new
coefficient at rate $j$ is one minus their sum. Convolution of exponentials
proves this recurrence. Averaging over $j\sim\mathrm{Bin}(m,1/2)$ gives
a second exact evaluation, which agrees with (B0b) at both test times.
The calculation validates these finite expressions; the dynamical and
initialization arguments are given explicitly below.

## B.1. Fixed finite Hamiltonian and temperatures

Use the Hamiltonian (G1) with

$$
 m=200,\quad k=101,\quad N=100km=2{,}020{,}000,\quad F=1,
$$
$$
 D=320{,}000,\quad a=D(100+1/4)=32{,}080{,}000,
 \quad K=10^{13},\quad \epsilon=10^{-20}.
$$

There are n=N+k(m+1)+2=2,040,303 spins. The system starts in its **exact Gibbs
law** at inverse temperature beta0=1/(10D). It evolves at beta1=20 for clock
time 30, then at beta2=10^22 for clock time log 5. Every site has rate one.
The mean activity is evaluated at that last time using beta2. In particular,
the order is 0\lt beta0\lt beta1\lt beta2\lt infinity.

The continuous-time calculation and the temporary constant-temperature
stages will subsequently be transferred to a finite sequence of uniform
single-site attempted updates with strictly increasing finite temperatures.
That transfer is not inferred merely from an approximate simulation.

The hub-feedback bound is FN/(kD)=1/16. Thus its field in reference units is

$$
 B_j/D=100+1/4+U/(kD)-V_j,
$$

which is positive precisely when V_j\le 100 and negative precisely when
V_j>=102. Its magnitude is at least 3D/16. Further,

$$
 K>ka+km(D+\epsilon),
$$

so both aligned references are strictly stable at zero temperature for every
configuration of the other spins. There is no external field or frozen site
in the Hamiltonian.

Write E=7/19. The elementary exponential series gives e>19/7, so
exp(-j)\lt E^j for every positive integer j. This rational majorant will make all
reported numerical error bounds independently checkable.

## B.2. The true Gibbs initial distribution is close to aligned hubs

Conditional on a reference sign r, the probability r' differs from r is exactly

$$
 (1+\exp(2\beta_0K))^{-1}\lt e^{-40}.
$$

After summing out drivers, a hub opposite to r has relative local weight

$$
 \rho=e^{-2\beta_0a}
 \left\{\frac{\cosh[\beta_0(2D+\epsilon)]}
                  {\cosh(\beta_0\epsilon)}\right\}^{m}.
$$

Summing out followers multiplies a hub configuration by
cosh(beta0 sum_j h_j/k)^N. Its value is no larger than its value for all hubs
equal to r. Consequently the probability of at least one wrong hub is bounded
by (1+rho)^k-1. This comparison uses the full Gibbs normalizer; it does not
ignore the follower feedback in the initial law.

Since beta0(2D+epsilon)\lt 201/1000 and log cosh x\le x^2/2,

$$
 \log\rho\lt -20.05+100(0.201)^2=-16.0099\lt -16.
$$

The elementary inequality log cosh x\le x^2/2 follows by integrating tanh x\le x
for x>=0 and evenness. Since k E^16\lt 1, the total bad-initial-state probability
is at most

$$
 \delta_{\rm Gibbs}=\frac{k E^{16}}{1-kE^{16}}+E^{40}.     \tag{B1}
$$

Here we used (1+x)^k\le 1/(1-kx) for 0\le kx\lt 1, which follows by bounding each
binomial coefficient by k to the corresponding power.

Conditional on all hubs and both references having the common sign r, the
initial driver spins are independent, with positive probability
(1+tanh(beta0 epsilon))/2. Conditional follower spins are also independent;
their precise initial law is not needed for the preparation estimate.

## B.3. Warm-stage coupling and the driver path bound

Compare the real beta1 dynamics to an ideal warm process that retains the
initial aligned hubs and references while using the same independent site
clocks and heat-bath random numbers for drivers and followers. Until a hub or
reference first disagrees with this ideal process the two systems coincide.

In the ideal warm process all driver spins evolve independently, toward positive
probability p1=(1+tanh(20 epsilon))/2. At every deterministic time, each driver
has positive probability at most p1\lt 5001/10000. This domination also holds just
after any specified driver-clock ring: that site's new spin has law p1, and
the other driver spins remain independent with smaller positive probabilities.

Call a driver group unsafe if V_j>=92. This requires at least 146 positive
drivers out of 200. For Y distributed as Bin(200,p), p\le 5001/10000, Markov's
inequality applied to 3^Y gives the elementary **rational** bound

$$
 \Pr(Y\ge146)\le\frac{(1+2p)^{200}}{3^{146}}
 \le\frac{(10001/5000)^{200}}{3^{146}}\lt E^{21}.             \tag{B2}
$$

The final strict comparison is checked by the exact program. A group can first
become unsafe only initially or at one of its own driver clocks. Counting bad
post-clock states by their expected number, or equivalently conditioning on
each Poisson clock event, proves that any group is ever unsafe during the
30-unit warm period with probability at most

$$
 \delta_{\rm drivers}=k(1+30m)E^{21}.                    \tag{B3}
$$

No maximum over an uncountable collection of independent time samples is
claimed in (B3). The finite-rate paths are piecewise constant and the expected
number of relevant clock rings is exactly 30km.

When all groups are safe, each V_j is an even integer at most 90. Hence every
hub has positive field at least

$$
 a-N/k-90D=3{,}260{,}000.
$$

The probability that a hub becomes negative at one of its rate-one heat-bath
attempts is then less than exp(-40). The same, much weaker than available,
bound holds for a bad update of either aligned reference. A union bound over
expected clock counts therefore gives

$$
 \delta_{\rm hub/ref}=30(k+2)E^{40}.                     \tag{B4}
$$

Equations (B3)-(B4) bound failure of the real/ideal warm coupling. They do not
assume that the actual hubs are fixed by an external device.

## B.4. Prepared follower state and independent fair drivers

In the ideal warm process a follower has constant field +1 in reference
coordinates. A follower can fail to be +1 at warm time 30 only if it has not
rung (probability exp(-30)) or its last heat-bath draw was negative (probability
less than exp(-40)). Thus

$$
 \delta_{\rm followers}=N(E^{30}+E^{40})                 \tag{B5}
$$

bounds the probability that any follower is not positive then.

The ideal warm drivers are independent at time 30. Their positive probability
lies between their initial value and p1. Since tanh x\le x, their product law
can be coupled with independent fair spins with failure probability at most

$$
 \delta_{\rm fair}=km\,(20\epsilon)/2.                 \tag{B6}
$$

Use the original, unconditioned independent ideal-driver law in this coupling;
conditioning it on absence of a rare bad trajectory would unnecessarily
destroy independence. Coupling failure probabilities are added instead.

Combining (B1), (B3), (B4), (B5) and (B6), the total variation distance between the
real warm endpoint and the ideal initial distribution of the cold-stage formula is at most

$$
 \delta_{\rm warm}
 =\frac{k E^{16}}{1-kE^{16}}+E^{40}
 +k(1+30m)E^{21}+30(k+2)E^{40}
 +N(E^{30}+E^{40})+10km\epsilon
 \lt \frac1{2000}.                                       \tag{B7}
$$

The computed rational upper bound is about 0.000485834335. This decimal is
illustrative; the strict comparison in (B7) is integer arithmetic in the script.

## B.5. Finite cold temperature versus the ideal cold process

Couple the actual beta2 heat-bath dynamics to the zero-temperature cold process
using the same clocks and random draws. On every ideal reachable configuration,
driver fields have magnitude at least epsilon, follower fields have magnitude
at least 1/k because k is odd, hub fields have magnitude at least 3D/16, and
reference fields are bounded below by the strict global reference margin.
Thus every field magnitude is at least epsilon. A finite-temperature draw
disagrees with the zero-temperature preferred sign with probability at most

$$
 e^{-2\beta_2\epsilon}=e^{-200}\lt E^{200}.
$$

During time log 5\lt 2, the expected total number of clock rings is below 2n.
Adding the possible discrepancy in the final activity observable itself,
the difference between finite and zero-temperature mean activity is at most

$$
 \delta_{\rm cold}=(2n+1)E^{200}\lt \frac1{2000}.           \tag{B8}
$$

This is about 7.58 times 10^-81. No temperature is taken to infinity in the
actual model; zero temperature is only the comparison process.

## B.6. A finite continuous-time violation from a true Gibbs state

The exact cold-stage rational certificate proves ideal activity at time log 5
greater than 23/40, using only the follower contribution. Activity always lies
in [0,1], so total variation coupling errors bound its expected error directly.
Equations (B7)-(B8) imply that the stated finite Hamiltonian, exact Gibbs initial
law and three finite temperatures have final mean activity greater than

$$
 \frac{23}{40}-\frac1{2000}-\frac1{2000}
 =\frac{287}{500}>\frac{57}{100}>\frac12.                \tag{B9}
$$

Keeping the full exact rational certificate gives the stronger lower bound
0.575081358838... . The deterministic strictly cooling transfer follows from Section 9. Appendix C supplies a fully specified connected replica witness with exact integer update counts and rational strictly increasing temperatures.

# Appendix C. A completely specified finite discrete witness

This appendix specifies a connected Hamiltonian, its number of spins, its
true initial Gibbs law, the exact integer update counts, and a closed formula
for every update temperature. All couplings and temperatures are rational.
The logarithm below only defines an integer whose decimal value is separately
certified using rational bounds. The accompanying reproducible certificate
is [verify_explicit_discrete_witness.py](reproduction/verify_explicit_discrete_witness.py).

The input from Appendix B is the fixed base
gadget with n0=2,040,303 spins. From its exact Gibbs law at
b0=1/3,200,000, after rate-one-per-site heat bath at b1=20 for time 30 and at
b2=10^22 for time log 5, its mean b2-activity satisfies

$$
 A_{\rm CT}>\frac{23}{40}-\frac1{2000}-\frac1{2000}
             =\frac{287}{500}.                         \tag{C1}
$$

The full rational certificate gives a stronger bound, but the margin in (C1)
is sufficient here. In particular, we do not subtract a positive error from
an unquantified bound A_CT>57/100 and retain the same lower bound.

## C.1. The fixed base Hamiltonian

One component has references r,r', hubs h_j (1\le j\le 101), drivers v_{jq}
(1\le q\le 200), and followers u_l (1\le l\le 2,020,000). Set

$$
 k=101,\quad m=200,\quad N=2{,}020{,}000,\quad F=1,
$$
$$
 D=320{,}000,\quad a=32{,}080{,}000,\quad K_0=10^{13},
 \quad \epsilon=10^{-20}.
$$

Its Hamiltonian is

$$
 H_0=-K_0rr'-a r\sum_jh_j
     -\frac1{k}\left(\sum_jh_j\right)\left(\sum_lu_l\right)
     -(D+\epsilon)r\sum_{j,q}v_{jq}
     +D\sum_jh_j\sum_qv_{jq}.                           \tag{C2}
$$

It consists exclusively of pair interactions and its interaction graph is
connected. All omitted pair couplings are zero. A labeling by consecutive
integers is obtained by listing r,r', then hubs in increasing j, then drivers
in lexicographic (j,q) order, then followers in increasing l.

For every spin and every configuration,

$$
 |H_0(s^i)-H_0(s)|\lt B:=4\cdot10^{13}.                    \tag{C3}
$$

Indeed the largest possible local-field upper bound is
K0+ka+km(D+epsilon)\lt 2*10^13; the corresponding bounds for r', a hub, a
driver and a follower are K0, a+N/k+mD, 2D+epsilon and 1, respectively.
The energy change is twice the local field magnitude. The program checks
these inequalities with rational arithmetic.

## C.2. Replicas, connectivity and the exact schedule

Take

$$
 R=10^{30},\quad S=R n_0,
 \quad W=30S,\quad C=\lfloor S\log5\rfloor,
 \quad L=W+C,
$$
$$
 \eta=10^{-200},\qquad \kappa=10^{-300}.                 \tag{C4}
$$

The completely specified integers are

```text
S = 2040303000000000000000000000000000000
W = 61209090000000000000000000000000000000
C = 3283741001053032296599053069859390319
L = 64492831001053032296599053069859390319
number of updates, including the tested update =
    64492831001053032296599053069859390320
```

Let H_R be the sum of R disjoint copies of (C2). The final connected witness is

$$
 H_* = H_R-\kappa\sum_{c=1}^{R-1}r'_c r'_{c+1}.          \tag{C5}
$$

Thus H_* is still a finite zero-field pairwise Ising Hamiltonian, now with a
connected interaction graph on exactly S spins. The chain edges in (C5) are
ferromagnetic and join consecutive component reference spins. Global spin
inversion remains an exact symmetry. No site is frozen or externally driven.

Start in the exact Gibbs distribution for **H_*** at beta0=b0. Specify every
subsequent inverse temperature by

$$
 \beta_\ell=
 \begin{cases}
 20+\ell\eta,&1\le\ell\le W,\\
 10^{22}+(\ell-W)\eta,&W+1\le\ell\le L+1.
 \end{cases}                                           \tag{C6}
$$

Since W eta\lt 1 and (C+1)eta\lt 1, the full sequence satisfies

$$
 0\lt \beta_0\lt \beta_1\lt \cdots\lt \beta_{L+1}\lt \infty.
$$

At every one of these updates choose a coordinate uniformly among all S
coordinates, apply the original heat-bath rule and include its stay
probability. The quantity to be certified is the activity of update L+1,
evaluated from the distribution after exactly L updates and using beta_{L+1}.

## C.3. Deterministic replica approximation, with an explicit error

First use H_R and the two unperturbed update temperatures b1,b2. Write P_b for
the single-component random-scan heat-bath kernel, in column convention. A
fixed component is selected with probability 1/R in each global attempt, so
its marginal evolves exactly by

$$
 Q_{b,R}=I+\frac{P_b-I}{R}.                             \tag{C7}
$$

This assertion does not require components to remain independent after the
deterministic global attempts. Their marginals remain identical by permutation
symmetry, and the expected global activity equals the activity of one such
marginal.

Let A=P_b-I. Its induced l1 operator norm is at most two. Both I+A/R and
exp(A/R) are stochastic matrices. The exponential series gives

$$
 \|e^{A/R}-(I+A/R)\|_{1\to1}
 \le\frac{2e^{2/R}}{R^2}.
$$

Telescoping j powers and using stochastic contraction shows that their action
on any probability vector differs in total variation by at most
j exp(2/R)/R^2. The continuous-time base generator is n0(P_b-I), so W/R=30n0
is exactly the warm exponent. For the cold exponent,

$$
 0\le n_0\log5-C/R\lt 1/R.
$$

Integrating A exp(tA) bounds the resulting extra total variation by 1/R.
Since R>=4 gives exp(2/R)\lt 2 and log 5\lt 2, the deterministic marginal after
W warm and C cold attempts differs from the continuous-time base endpoint by
less than

$$
 \delta_R:=\frac{64n_0+1}{R}
 =\frac{130579393}{10^{30}}.                            \tag{C8}
$$

Activity takes values in [0,1], so this same total variation bound controls
the difference of its expectations. The expected global unperturbed activity
at the next attempted update therefore exceeds 287/500-delta_R.

## C.4. Strict temperature increments

For an energy difference Delta with |Delta|\le B, the flip probability
(1+exp(beta Delta))^{-1} has beta derivative of magnitude at most B/4.
Using the same selected coordinate and the same uniform heat-bath random
number gives a one-update disagreement probability at most
(B/4)|beta-beta'|. This applies to the whole replica system because its
single-spin energy differences still satisfy (C3).

The total change in the distribution after the W+C attempts when replacing
the plateaus by (C6) is at most

$$
 \frac{B\eta}{8}\{W(W+1)+C(C+1)\}.
$$

The final activity observable changes by at most B eta(C+1)/4. Thus the sum
of the state and observable errors is bounded by the convenient rational
quantity

$$
 \delta_\beta:=\frac{B\eta}{4}(L+2)^2.                 \tag{C9}
$$

The exact program verifies delta_beta\lt 10^-100; its numerical size is about
4.16*10^-112. Strict monotonicity is an exact statement about the rational
temperatures (C6), not about their rounded machine representations.

## C.5. The connecting edges and the exact connected Gibbs law

The perturbation V=H_*-H_R has sup norm at most R kappa. The density ratio
between the two Gibbs initial laws lies between exp(-2b0 R kappa) and
exp(2b0 R kappa). Since 2b0 R kappa\lt 1/2, the elementary bound
exp(x)-1\le 2x gives the conservative total variation bound

$$
 \delta_{\rm init,conn}\le4b_0R\kappa.                \tag{C10}
$$

This explicitly replaces the product Gibbs initial law by the true Gibbs law
of the connected Hamiltonian; product structure is not asserted for H_*.

A spin has at most two new chain neighbors, so its flip energy changes by at
most 4kappa. The logistic derivative with respect to its energy argument is
at most beta/4. For beta\le beta_max\lt 2*10^22, a one-update coupling error is
therefore at most beta_max kappa. Applying the same bound to the final
activity observable yields

$$
 \delta_{\rm conn}:=
 4b_0R\kappa+(L+1)(2\cdot10^{22})\kappa.               \tag{C11}
$$

The program verifies delta_conn\lt 10^-230; its size is about 1.29*10^-240.
This comparison holds for the already strictly increasing schedule (C6).

## C.6. Certified activity of the specified update

The integer/rational script verifies

$$
 \delta_R+\delta_\beta+\delta_{\rm conn}\lt \frac1{1000}.
$$

Combining (C1), (C8), (C9) and (C11), the completely specified connected,
zero-field, pairwise, Gibbs-initialized, strictly cooling discrete system
(C5)-(C6) obeys

$$
 \boxed{\mathcal A_{\beta_{L+1}}(p_L)
   >\frac{287}{500}-\frac1{1000}
   =\frac{573}{1000}>\frac{57}{100}>\frac12.}           \tag{C12}
$$

All indices and all Hamiltonian coefficients in (C12) are fixed above. No
selection of a favorable random update sequence or random number of updates
is made. The number of sites is very large, but finite; no efficiency or
minimal-size claim is attached to this witness.

## C.7. Exact certification of the cold integer C

The program uses the positive rational expansion

$$
 \log5=2\sum_{j=0}^{\infty}
             \frac{(2/3)^{2j+1}}{2j+1}.
$$

After M=200 terms, the remaining tail is positive and no larger than

$$
 \frac{2(2/3)^{2M+1}}{(2M+1)(1-(2/3)^2)}.
$$

Multiplication of both rational endpoints by S and taking their integer floors
gives the same printed C. The width of that multiplied interval is less than
5*10^-37. This uniquely verifies the integer in (C4), without a floating-point
logarithm. The rest of the certificate uses only integer and rational
arithmetic, together with the analytic estimates proved above and the base
continuous-time lower bound (C1).
