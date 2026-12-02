# Observation channels and graph-dependent resource laws for entropy production

Adaptive endpoint budgets, first-jump records, and unknown regular transition rates

30 November 2026

## Abstract

We determine how an observation channel and a local graph structure change the resources required to estimate stationary entropy production. For a fixed finite-state continuous-time Markov chain, we supply its positive stationary law and bound its exit rates by $M$. With all directed rates at least $M\rho$, at most $N$ adaptively chosen endpoint observations, and a total chosen-window duration at most $T$, the minimax expected absolute error is, up to fixed constants,

$$M\min\left\{\log(1+\rho^{-1}),\ \log\left(1+\frac1{\rho\sqrt N}+\frac1{\sqrt{\rho MT}}\right)\right\}.$$

Recording only the first-jump destination or the absence of a jump changes the count cost: under the same window budgets the risk has order $M\min\{\log(1+\rho^{-1}),\log(1+[\rho\min\{N,MT\}]^{-1/2})\}$. No jump timestamps or subsequent jump identities are required for this achieving estimator. On a known sparse support with one potentially vanishing directed rate and all remaining rates unknown but bounded away from zero, the endpoint count exponent is determined by the shortest replacement path. If that path has length $r\ge2$, the count term becomes $(N\rho^{r/(r-1)})^{-1/2}$, while the time term remains $(\rho MT)^{-1/2}$. A nondegenerate stationary boundary is required for the matching lower bound. The proofs combine uniform information bounds for every starting state and every waiting time, an edgewise matrix-log risk bound, and a nuisance-sensitive transition-probability inversion. They include both small- and large-error regimes. The graph theorem does not cover multiple vanishing rates, unknown support, hidden states, or dimension-uniform limits.

# 1. Problem, results, and relation to previous work

## 1.1. What information is recorded?

A finite-state jump process can be observed at the end of a chosen interval or at its transition events. These are distinct statistical records. A final state reached through a rare reverse jump can also be reached through several ordinary jumps. A first-jump destination separates these possibilities without requiring the jump's precise time. Both observation choices and the difficulty of missing reverse transitions have a substantial prior literature [5--8,10,14]. Our question is quantitative: when the smallest rate, number of observations, and total observation time vary together, what error can any admissible design achieve, and what design attains that order?

We use row generators and natural logarithms. For a known positive stationary law $\pi$, the target is the full stationary entropy-production rate

$$\sigma(Q)=\sum_{i< j}(\pi_iq_{ij}-\pi_jq_{ji})\log\frac{\pi_iq_{ij}}{\pi_jq_{ji}},$$

with Boltzmann's constant set to one. On a known sparse support the sum omits pairs absent in both directions. The rate scale $M$ and the target have units of inverse time. The floor $\rho$ is dimensionless. All results concern expected absolute error, not a data-derived lower bound on entropy production, relative error, or prediction of one trajectory's random entropy.

Each experimental window begins at a chosen state, and its positive finite duration is chosen using previous recorded data and independent private randomization. Resetting is allowed. The resource $T$ is the sum of chosen window lengths, even if some windows are physically run in parallel. It is not wall-clock completion time, an expected-time budget, or a thermodynamic reset-energy budget. In the first-jump experiment an early jump does not refund the rest of the chosen interval. These conventions make the comparisons use the same charged resources.

## 1.2. Main resource laws

Write $\tau=MT$ and $L_\rho=\log(1+1/\rho)$. The notation $\asymp$ below means two inequalities with positive constants independent of $N,T,M,\rho$ on a fixed sufficiently small interval $0< \rho\le\rho_0$. Constants can depend on fixed dimension, stationary masses, and, where applicable, the fixed graph and regular-rate bounds.

**All positive rates, endpoints only.** The minimax risk divided by $M$ is

$$\min\{L_\rho,\log(1+(\rho\sqrt N)^{-1}+(\rho\tau)^{-1/2})\}$$

**Same class, first-jump destination or no jump.** The minimax risk divided by $M$ is

$$\min\{L_\rho,\log(1+[\rho\min\{N,\tau\}]^{-1/2})\}$$

**Same class, complete paths, unrestricted finite window count.** The minimax risk divided by $M$ is

$$\min\{L_\rho,\log(1+(\rho\tau)^{-1/2})\}$$

**Known sparse graph, one possibly rare direction, other rates unknown and bounded away from zero, endpoints.** The minimax risk divided by $M$ is

$$\min\{L_\rho,\log(1+(N\rho^{r/(r-1)})^{-1/2}+(\rho\tau)^{-1/2})\}$$

The last result assumes a stationary boundary generator with strict slack in the regular-rate and exit constraints. It is a multivariable unknown-generator result, not merely a calibrated one-parameter example. Its lower bound is proved on an explicitly specified one-edge subfamily; its upper bound estimates all the regular rates from the same endpoint data. The shortest replacement path $r$ is measured in the known support with the marked direction removed. Since every other undirected edge has both orientations, it is the shortest cycle through that edge minus one. A bridge cannot support this stationary one-direction singular boundary.

For a sufficiently small target error $M\varepsilon$, the resource consequences are especially transparent:

| Record and class | Count order | Duration order |
|---|---|---|
| Endpoints, positive class | $\rho^{-2}\varepsilon^{-2}$ | $MT\asymp\rho^{-1}\varepsilon^{-2}$ |
| First-jump labels | $\rho^{-1}\varepsilon^{-2}$ | $MT\asymp\rho^{-1}\varepsilon^{-2}$ |
| Endpoints, sparse graph | $\rho^{-r/(r-1)}\varepsilon^{-2}$ | $MT\asymp\rho^{-1}\varepsilon^{-2}$ |

The count and time conditions must hold together. For the graph result, a single lag of order $\rho^{1/(r-1)}/M$, shortened when the time budget requires it, achieves the rate. The theorem covers $r=2,3,4,\ldots$ for fixed graphs; it does not take a dimension-uniform limit as $r$ increases.

## 1.3. Existing mechanisms and the increment proved here

The distinction between discrete transition-matrix likelihoods and complete jump-path likelihoods is classical [7]. Exact generator reconstruction from an ideal sampled propagator is also a separate established problem [8]. The present claims do not credit matrix logarithms, CTMC likelihoods, two-point testing, or a singular logarithmic target as new principles. Optimal estimation of singular information functionals, including KL divergence under direct sampling, has an extensive theory [1]. Thermodynamic inference from visible transitions and waiting-time distributions already provides important general frameworks [2,4].

The most direct dynamical antecedent is ben-Avraham, Dorosz, and Pleimling [14]. They compare interval and event sampling, and for a cycle of length $L$ explicitly exhibit reverse endpoint probabilities of order $t^{L-1}$ and an effective reverse-rate regularization of order $t^{L-2}$. Thus the short-time path power and its crossover with a small reverse rate are prior mechanisms. Maier, Seifert, and van der Meer [9] use short-time powers to determine shortest hidden paths and discuss the statistical difficulty of extracting those limits. We do not claim to have discovered that graph distances govern short-time matrix-exponential entries.

The new mathematical claims in this manuscript concern optimal statistical resources. The graph information bound applies to every starting state and every positive waiting time, and therefore to all adaptive reset policies. It converts the existing path mechanism into a matching minimax exponent. The unknown-nuisance extension proves that the same exponent persists when every regular transition rate is unknown: the effect of nuisance errors on the marked endpoint probability is $O(qh^2+h^r)$, which allows the rare rate to be recovered at its graph-specific scale. This is distinct from substituting a known scalar response into an elementary binomial calculation.

Finite-data thermodynamic inference and the tradeoff between resolution and sampling statistics are already explicit in [3,5,6]. Our statements should not be read as the first observation that a finer record may require more data. Biddle [10] obtains long-time entropy-production recovery from all jump identities and total duration without individual timestamps; Prech and collaborators [11] solve a different optimal-inference problem for elapsed time from event sequences. Here one first-jump category per chosen window suffices to attain a specified uniform rate over an unknown positive-generator class. This is a sufficient observation channel; no minimal-alphabet or minimal-information necessity theorem is asserted.

Recent work on hidden-region excursions includes a quantum-dot experiment and explicit finite-sampling discussion [15]. Those observations and targets are different from fully visible, actively reset states and full entropy-production risk. We do not claim to solve hidden-topology inference, to improve an experimental bound in those works, or to resolve an exact conjecture stated by their authors. The accessible texts were checked for overlap; this limited review is not a certification of global priority. For [12] and [13] only abstracts, indexed passages, or metadata were inspected in this round; [16] is retained from the preceding source record and its full text was not newly verified.

## 1.4. Proof structure and boundaries

Part U gives an explicit endpoint estimator and its risk. Part L proves count and time lower bounds under arbitrary adaptive designs. Part J proves the first-jump and complete-path laws. Part G establishes the graph information lemma, calibrated-family matching bounds, and the unknown-regular-rate extension. The count information bound in Part L follows from the $r=2$ case of Lemma G1, whose proof is included in this manuscript; it does not rely on an unavailable earlier lemma.

The unrestricted-time endpoint theorem was already obtained in the earlier analysis and is preserved as the $T\to\infty$ order. Its exact three-state spectral fibers and entropy-image geometry are not altered by this companion paper. They are inherited results, not counted as new contributions. Infinite uniform risk without a common positive floor is likewise not presented as a newly discovered generic singular-functional phenomenon.

The new results keep dimension and the positive stationary law fixed. They do not establish uniform constants for growing graphs, vanishing stationary masses, multiple simultaneously rare directions, hidden states, clock errors, unobserved resets, or a single uninterrupted natural trajectory without reset access. Numerical computations below are finite diagnostics; they do not replace the all-parameter proofs. This research manuscript has not undergone external peer review.

# Part U. Joint endpoint budgets: upper bound

## U0. Statement and normalization

Fix $d \ge  3$ and a strictly positive probability vector $\pi$. Let $Q$ be a row generator with $\pi Q = 0$, off-diagonal rates at least $M \rho$, and every exit rate at most $M$. An experiment may reset to chosen starting states, observe only endpoints, make at most $N$ observations, and use waiting times whose sum is at most $T$ almost surely. The sum is the sum of all experimental holding times, including when separate trajectories could physically run in parallel. Reset cost is not included.

Put $\tau = M T$ and define

\[
\Psi(N,\tau,\rho)=\min\left\{\log(1+\rho^{-1}),\ \log\left(1+\frac1{\rho\sqrt N}+\frac1{\sqrt{\rho\tau}}\right)\right\}.
\tag{U0.1}
\]

There is a constant $C = C(d,\pi)$ such that the minimax absolute-error risk for the stationary entropy production satisfies

\[
R_{N,T}(M,\rho)\le C M\Psi(N,MT,\rho)
\tag{U0.2}
\]

for every $M>0$, integer $N\ge 1$, $T>0$, and nonempty class with $0< \rho\le \rho_0$, where any sufficiently small fixed $\rho_0< 1$ is allowed. This is proved below by a deterministic, balanced reset design and an explicit estimator. The estimator uses a matrix logarithm defined by a uniformly convergent series. It does not solve a constrained fitting problem.

An equivalent rate expression includes $1/(\rho \tau)$ inside the second logarithm. It is equivalent to (U0.1), with absolute multiplicative constants, because for $A,B\ge 0$,

\[
\log(1+A+B)\le\log(1+A+B+B^2)\le2\log(1+A+B).
\tag{U0.3}
\]

Indeed, $1+A+B+B^2 \le  (1+A+B)^2$. Taking the minimum with the same first term preserves these two-sided factor-two bounds. Part L proves the matching lower bound.

Replacing $Q$ by $Q/M$ and every duration by $M$ times that duration reduces the proof to $M=1$. Entropy production scales linearly in $M$. Throughout U1--U5, $M=1$.

## U1. A scalar logarithm lemma requiring only a heterogeneous mean-square bound

**Lemma U1.** Let $0< \eta\le x\le 1$, let a random variable $X$ take values in $[\eta,1]$, and suppose

\[
\mathbb E(X-x)^2\le K\left(\frac{x}{s}+\frac1n\right)
\tag{U1.1}
\]

for positive $s,n$ and a fixed $K>0$. Then

\[
\mathbb E|\log X-\log x|
\le C_K\log\left(1+\frac1{\eta\sqrt n}+\frac1{\sqrt{\eta s}}\right).
\tag{U1.2}
\]

No unbiasedness, independence, exponential tail estimate, or special distribution of $X$ is required.

*Proof.* Define

\[
a=\frac1{\eta\sqrt n},\quad b=\frac1{\sqrt{\eta s}},\quad
r=\frac{x}{\eta}\ge1,\quad R=a+b.
\]

If $V=\mathbb E(X-x)^2$, then

\[
\frac V{x^2}\le K\left(\frac{b^2}{r}+\frac{a^2}{r^2}\right)\le KR^2.
\tag{U1.3}
\]

On overestimation, Jensen's inequality and Cauchy--Schwarz give

\[
\mathbb E\bigl[(\log X-\log x)_+\bigr]
\le\mathbb E\log\left(1+\frac{|X-x|}{x}\right)
\le\log(1+\sqrt K R).
\tag{U1.4}
\]

For underestimation with $X\ge x/2$, use

\[
\log(x/X)\le 2|X-x|/x,\qquad \log(x/X)\le\log2.
\]

Its expectation is at most $\min(\log 2, 2 \sqrt{K} R)$, hence at most $C_K \log(1+R)$.

For $X< x/2$, the lower truncation $X\ge \eta$ implies $r>2$. The contribution is bounded by

\[
\log r\;\min\left\{1,4K\left(\frac{b^2}{r}+\frac{a^2}{r^2}\right)\right\}.
\tag{U1.5}
\]

If $R\le 1$, use $r^{-2}\le r^{-1}$ and $\sup_{r\ge 1}(\log r)/r=1/e$ to bound (U1.5) by $4K R^2/e \le  C_K \log(1+R)$.

If $R>1$, choose $L=\max(e,8K,1) R^2$. For $r\le L$, (U1.5) is at most $\log L \le  C_K \log(1+R)$. For $r>L$, it is at most $4K R^2(\log r)/r$. The function $(\log r)/r$ decreases for $r\ge e$, so this is at most $4K R^2(\log L)/L \le  C_K \log(1+R)$. Adding the three contributions proves the lemma. $\square$

The lower truncation and the $x$ in the variance term are both essential to this particular proof. Replacing (U1.1) by a rate-independent mean-square bound would lose the desired rare-rate dependence.

## U2. An explicit short-time estimator with edgewise risk

Take $m\ge 1$ independent endpoint observations from each starting state, all with a common lag $h$, where

\[
0< h\le h_*:=\frac1{8(d-1)}.
\tag{U2.1}
\]

There are $d m$ observations and their total duration is $d m h$. Let $P=\exp(hQ)$ and let $\overline P_{ij}$ be the empirical transition frequency from row $i$, based on its $m$ observations. For $i\ne j$, set

\[
\widehat P_{ij}=\min\{\bar P_{ij},h\},\qquad
\widehat P_{ii}=1-\sum_{j\ne i}\widehat P_{ij}.
\tag{U2.2}
\]

Only the off-diagonal empirical frequencies are clipped; the diagonal is then reconstructed. The true off-diagonal probability satisfies

\[
0\le P_{ij}\le1-e^{-h}\le h.
\tag{U2.3}
\]

The first inequality in (U2.3) follows since reaching a different state requires at least one jump, and the probability of no jump at the initial state is at least $e^{-h}$. Clipping toward $[0,h]$ therefore cannot increase the error of any off-diagonal empirical frequency. The matrix $\widehat P$ is stochastic, since its off-diagonal row sum is at most $(d-1)h\le 1/8$.

Define

\[
B=P-I,\quad \widehat B=\widehat P-I,\quad E=\widehat P-P.
\]

In the induced row-sum norm,

\[
\|B\|_\infty\le2h,\qquad
\|\widehat B\|_\infty\le2(d-1)h=:r_h\le1/4.
\tag{U2.4}
\]

Thus the real matrix series

\[
L(X)=\sum_{k\ge1}\frac{(-1)^{k+1}}k X^k
\]

converges absolutely at both $B$ and $\widehat B$. Set

\[
\widetilde Q=h^{-1}L(\widehat B),\qquad
\widehat q_{ij}=\max\{\rho,\min\{1,\widetilde Q_{ij}\}\}\quad(i\ne j).
\tag{U2.5}
\]

No assertion is made that the off-diagonal estimates together with their row-sum diagonals have stationary law $\pi$; that property is unnecessary for a scalar estimator. The final scalar estimate in U3 is defined directly from the estimated directed flows.

**Lemma U2.** Uniformly over the parameter class, for each $i\ne j$,

\[
\mathbb E(\widehat q_{ij}-q_{ij})^2
\le C_d\left(\frac{q_{ij}}{mh}+\frac1m\right).
\tag{U2.6}
\]

*Proof.* The same convergent logarithm satisfies $L(P-I)=hQ$. One direct justification is to differentiate $L(\exp(tQ)-I)$ for $0\le t\le h$; all relevant matrices commute with $Q$, and the derivative is $Q$. The row-norm bounds keep the series and its derivative uniformly convergent on this interval. The value at $t=0$ is zero.

For all $k\ge 1$, telescoping the noncommuting difference gives

\[
\|\widehat B^k-B^k\|_\infty\le k r_h^{k-1}\|E\|_\infty.
\]

Removing the linear term in the logarithm therefore gives

\[
\left\|h^{-1}\{L(\widehat B)-L(B)-E\}\right\|_\infty
\le\frac{r_h}{h(1-r_h)}\|E\|_\infty
\le C_d\|E\|_\infty.
\tag{U2.7}
\]

The crucial factor is $h$ in the unscaled nonlinear remainder. Hence the error in a rare edge retains its own sampling variance in the direct term $E_{ij}/h$; the other edges only enter the remainder without a factor $1/h$.

By nonexpansiveness of clipping and the variance of a binomial frequency,

\[
\mathbb E E_{ij}^2\le\frac{P_{ij}(1-P_{ij})}{m}\le\frac{P_{ij}}m
\quad(i\ne j).
\tag{U2.8}
\]

Since the true and fitted matrices have row sum one, $E_{ii}=-\sum_{j\ne i}E_{ij}$. Cauchy--Schwarz gives

\[
\|E\|_\infty^2
\le4(d-1)\sum_i\sum_{j\ne i}E_{ij}^2.
\]

The total off-diagonal probability in each row is at most $h$. Thus

\[
\mathbb E\|E\|_\infty^2\le4d(d-1)h/m.
\tag{U2.9}
\]

Also $\|Q\|_\infty\le2$, and the exponential remainder gives

\[
P_{ij}\le hq_{ij}+C h^2,
\tag{U2.10}
\]

with an absolute constant valid for $h\le 1/4$, because
$\|\exp(hQ)-I-hQ\|_\infty\le\exp(2h)-1-2h\le Ch^2$.

Equations (U2.7)--(U2.10) and $(a+b)^2\le 2a^2+2b^2$ imply

\[
\mathbb E(\widetilde Q_{ij}-q_{ij})^2
\le \frac{2P_{ij}}{mh^2}+C_d\frac hm
\le C_d\left(\frac{q_{ij}}{mh}+\frac1m\right).
\]

Every true off-diagonal rate belongs to $[\rho,1]$, so the final scalar projection in (U2.5) cannot increase its error. This proves (U2.6). $\square$

## U3. From directed-flow estimates to entropy production

For $i\ne j$, let $f_{ij}=\pi_i q_{ij}$ and $\widehat f_{ij}=\pi_i \widehat q_{ij}$, and set

\[
\widehat\sigma=
\sum_{i< j}(\widehat f_{ij}-\widehat f_{ji})
\log\frac{\widehat f_{ij}}{\widehat f_{ji}}.
\tag{U3.1}
\]

Both true and estimated directed flows lie in $[\eta,1]$, with $\eta=\pi_{\min} \rho$. Lemma U2 implies, putting $s=mh$,

\[
\mathbb E(\widehat f_{ij}-f_{ij})^2
\le C_d\left(\frac{f_{ij}}s+\frac1m\right).
\tag{U3.2}
\]

The factor $\pi_i^2 q_{ij}$ is at most $f_{ij}$, so no inverse stationary-mass factor is needed in (U3.2). Stationary-mass dependence enters via $\eta$.

For a pair $a=f_{ij}$, $b=f_{ji}$, $a'=\widehat f_{ij}$, and $b'=\widehat f_{ji}$, write $\phi(a,b)=(a-b)\log(a/b)$. The elementary product decomposition yields

\[
\begin{aligned}
|\phi(a',b')-\phi(a,b)|
\le{}& (|a'-a|+|b'-b|)\log(1/\eta)\\
&+|\log a'-\log a|+|\log b'-\log b|.
\end{aligned}
\tag{U3.3}
\]

Here $|a'-b'|\le 1$ and $|\log(a/b)|\le \log(1/\eta)$ have been used.

Lemma U1 bounds the two log terms by a constant times

\[
L=\log\left(1+\frac1{\eta\sqrt m}+\frac1{\sqrt{\eta s}}\right).
\tag{U3.4}
\]

The coefficient errors in (U3.3) also have this bound. Indeed, their expectations are at most

\[
C_d\{\min(1,s^{-1/2})+\min(1,m^{-1/2})\}.
\]

For $0\le u\le 1$, concavity of $\log(1+u z)$ as a function of $u$ gives

\[
u\log(1/\eta)\le2\log(1+u/\sqrt\eta),\qquad
u\log(1/\eta)\le\log(1+u/\eta).
\tag{U3.5}
\]

Use the first inequality for $u=\min(1,s^{-1/2})$ and the second for $u=\min(1,m^{-1/2})$, then enlarge their right-hand sides to the untruncated arguments. This absorbs both coefficient terms into $C_d L$.

Summing the fixed number of unordered pairs gives

\[
\mathbb E|\widehat\sigma-\sigma(Q)|
\le C_{d,\pi}\log\left(1+\frac1{\rho\sqrt m}+\frac1{\sqrt{\rho mh}}\right).
\tag{U3.6}
\]

This estimate also has a deterministic cap $C_{d,\pi} \log(1+1/\rho)$. Each of $\widehat\sigma$ and $\sigma(Q)$ is nonnegative and at most $d(d-1) \log(1/\eta)/2$; hence their absolute difference is at most that number. The fixed constant $\log(1/\pi_{\min})$ is absorbed by $\log(1+1/\rho)$.

## U4. Satisfying both budgets

If $N\ge d$, set

\[
m=\lfloor N/d\rfloor,\qquad
h=\min\{h_*,T/(dm)\}.
\tag{U4.1}
\]

This uses exactly $dm\le N$ observations and deterministic total duration $dmh\le T$. No pilot observations, random stopping-time overhead, unrecorded trajectory observations, or uncharged waiting periods are used. Since $m\ge N/(2d)$ for $N\ge d$,

\[
\frac1{\rho\sqrt m}\le\frac{\sqrt{2d}}{\rho\sqrt N},
\quad
\frac1{\sqrt{\rho mh}}
=\max\left\{\frac1{\sqrt{\rho mh_*}},\sqrt{\frac d{\rho T}}\right\}
\le C_d\left(\frac1{\rho\sqrt N}+\frac1{\sqrt{\rho T}}\right).
\tag{U4.2}
\]

We used $\rho\le 1$ in the last step. Substituting into U3.6 and combining with its deterministic cap proves U0.2 for $N\ge d$ and $M=1$.

If $1\le N< d$, use the zero estimator without observations. The true entropy is bounded by $C_{d,\pi} \log(1+1/\rho)$. Also

\[
\log(1+1/\rho)\le\sqrt d\log(1+1/(\rho\sqrt N)),
\]

using $\sqrt N\le \sqrt d$ and the elementary inequality $\log(1+c x)\le c \log(1+x)$ for $c\ge 1$. Thus the same upper bound holds, including the minimum in U0.1. At most $N$ observations are permitted, so no-data estimation is admissible. If an alternative convention insists on exactly $N$ rounds, add ignored arbitrarily short observations with total time at most $T$; this does not alter the estimator's risk.

Rescaling back to $M$ finishes the proof of U0.2.

## U5. Scope and computational interpretation

The upper theorem covers the entire positive-generator parameter class, not only a selected three-state lower-bound family. It has fixed $d,\pi$; its constants are not uniform as $d$ grows or a stationary mass tends to zero. It charges the sum of observation durations, allows controlled resetting, and observes endpoints only.

The estimator is explicitly defined by empirical row counts, clipping, a matrix power series, and scalar logarithms. The proof is an exact-real mathematical construction. It does not provide bit-complexity or a finite-precision numerical error theorem. An implementation may truncate the series with its geometric tail bound, but that additional numerical tolerance must be accounted for if one claims a fully certified finite computation.

The new analytic mechanism relative to a coarse Frobenius fit is the decomposition $\log(\widehat P)-\log(P)=E+O_d(h\|E\|)$, combined with a scalar logarithm risk lemma that keeps the edgewise variance. This is what separates the direct rare-jump physical-time term from the endpoint-mixing count term. The prior mechanisms and the scope of the new statistical claims are discussed in Section 1.3.

# Part L. Joint endpoint budgets: lower bound

## L1. Parameters, observations, and the joint lower bound

Fix an integer $d\ge3$ and a positive stationary probability vector $\pi$.
For $M>0$ and $\rho>0$, write
\[
\mathcal G(M,\rho)=\{Q:Q\mathbf1=0,\ \pi Q=0,
 q_{ij}\ge M\rho\ (i\ne j),\ -q_{ii}\le M\}.
\]
The target is
\[
\sigma(Q)=\sum_{i< j}(\pi_iq_{ij}-\pi_jq_{ji})
                  \log\frac{\pi_iq_{ij}}{\pi_jq_{ji}}.
\]
An endpoint policy makes at most $N\ge1$ observations. At a round it selects,
from the previous recorded history and parameter-independent private
randomization, a reset state and a positive finite window length. It observes
only the final state of a fresh conditionally independent chain in that
window. Under every parameter, the number of windows is at most $N$ and the
sum of their **chosen lengths** is at most $T$ almost surely. In particular,
the cost is not the time of the first jump. A stopped policy is represented
by an absorbing STOP record, which costs no time and observes nothing;
padding never adds an actual window.

Put $\tau=MT$ and define
\[
L_\rho=\log(1+\rho^{-1}),\quad
L_N=\log(1+(\rho\sqrt N)^{-1}),\quad
L_T=\log\{1+(\rho\tau)^{-1/2}+(\rho\tau)^{-1}\}.
\]
For sufficiently small $\rho_0>0$, depending only on $d,\pi$, the minimax
absolute risk satisfies
\[
R_{N,T}(M,\rho)\ \ge\ cM\min\left\{L_\rho,
 \log\left(1+\frac1{\rho\sqrt N}
              +\frac1{\sqrt{\rho\tau}}+\frac1{\rho\tau}\right)\right\}
\tag{L1}
\]
for every $M,T>0$, every integer $N\ge1$, and $0< \rho\le\rho_0$.
The proof is below. Part U proves the matching endpoint upper bound.

At the level of fixed-factor rates the last term inside the logarithm can
be omitted: for $x,y\ge0$,
\[
\log(1+x+y)\le\log(1+x+y+y^2)\le2\log(1+x+y).
\tag{L2}
\]
Thus (L1) is equivalent to the simpler lower bound with only the count term
and $(\rho\tau)^{-1/2}$.

## L2. A fixed-stationary-law family

It suffices first to work at $M=1$. Set $a=\pi_{\min}/(8d)$ and
$0\le\theta\le a$. Specify stationary directed flows by
\[
f_{12}=3a+\theta,\quad f_{21}=\theta,\quad
f_{23}=f_{31}=4a,\quad f_{32}=f_{13}=a.
\tag{L3}
\]
On every other unordered edge put both flows equal to $a$. Define
$q_{ij}(\theta)=f_{ij}/\pi_i$ off the diagonal and choose diagonal entries
to make the row sums zero. The circulation on $1\to2\to3\to1$ is $3a$;
all remaining currents vanish. Hence $\pi Q_\theta=0$. Every exit rate is
at most $(d+2)a/\pi_{\min}< 1/2$. For
$\rho\le a/4$ and $\rho\le\theta\le a$, the generator belongs to
$\mathcal G(1,\rho)$.

The target equals
\[
s(\theta)=3a\log\frac{3a+\theta}{\theta}+6a\log4,
\quad
-s'(\theta)=\frac{9a^2}{\theta(3a+\theta)}\ge\frac{9a}{4\theta}.
\tag{L4}
\]
Consequently, whenever $0< \rho< \rho+\delta\le a$,
\[
s(\rho)-s(\rho+\delta)
\ge\frac{9a}{4}\log(1+\delta/\rho).
\tag{L5}
\]
Only two off-diagonal rates vary: $q_{12}$ and $q_{21}$. The nonzero
stationary current is retained even as the latter rate approaches zero.

## L3. Relative entropy of a fully observed window

For positive generators $Q,Q'$ started in the same deterministic state,
the density ratio of a jump path on $[0,t]$ is the product of the ratios
$q_{ij}/q'_{ij}$ at its jumps, multiplied by
$\exp\{-\int_0^t(r_{X_s}-r'_{X_s})\,ds\}$, where $r_i=-q_{ii}$.
Taking its logarithm and expectation, the jump compensator identity gives
\[
D(\mathsf P_{Q,i,t}^{\rm path}\Vert\mathsf P_{Q',i,t}^{\rm path})
=\mathbb E_Q\int_0^t\sum_{j\ne X_s}
\left[q_{X_sj}\log\frac{q_{X_sj}}{q'_{X_sj}}
                       -q_{X_sj}+q'_{X_sj}\right]ds.
\tag{L6}
\]
This can also be obtained directly by integrating the finitely many-jump
path densities: the rates are bounded, so jump counts are dominated by a
Poisson process; for the fixed positive pair the log rate ratios are finite,
and the integrability needed to exchange the sum and expectation follows.

Let
\[
g(x,\delta)=\delta-x\log(1+\delta/x),\qquad x,\delta>0.
\]
The elementary inequality $\log(1+z)\ge z/(1+z)$ implies
\[
0\le g(x,\delta)\le\frac{\delta^2}{x+\delta}.
\tag{L7}
\]
Apply (L6) in the orientation $Q_\theta$ versus $Q_{\theta+\delta}$.
The nonzero local contributions are
$g(3a+\theta,\delta)/\pi_1$ in state 1 and
$g(\theta,\delta)/\pi_2$ in state 2. Thus, with
$C_0=1/\pi_{\min}$, uniformly over every start state and $t>0$,
\[
D(\mathsf P_{\theta,i,t}^{\rm path}\Vert
  \mathsf P_{\theta+\delta,i,t}^{\rm path})
\le C_0t\frac{\delta^2}{\theta+\delta}.
\tag{L8}
\]
The orientation matters: reversing the pair gives a different expression
and need not satisfy this same bound. Endpoint data are a measurable
coarsening of the path, so (L8) also bounds a single endpoint record.

## L4. Adaptive policies and both information budgets

Conditional on a common recorded history, the policy's next action kernel
has the same law under both parameters. The action therefore contributes
zero conditional KL. Conditional on the action, apply (L8). The relative
entropy chain rule, padded by STOP records to length $N$, yields
\[
D(\mathbb P_\theta^{\mathcal A}\Vert
  \mathbb P_{\theta+\delta}^{\mathcal A})
\le C_0\frac{\delta^2}{\theta+\delta}
   \mathbb E_\theta\sum_k t_k
\le C_0T\frac{\delta^2}{\theta+\delta}.
\tag{L9}
\]
The same statement holds for policies that record complete trajectories in
each chosen window and choose future windows from those trajectories. No
common upper bound on their finite number of windows is needed for (L9).
For a random almost surely finite number, truncate at $m$ windows and pass
to the full record by the increasing-sigma-field characterization of
relative entropy. The deterministic time bound controls every truncation.

For endpoint policies, the $r=2$ case of Lemma G1 gives a constant
$C_1(d,\pi)$ such that each window, however long or short, has relative
entropy at most $C_1\delta^2$. Therefore
\[
D(\mathbb P_\theta^{\mathcal A}\Vert
  \mathbb P_{\theta+\delta}^{\mathcal A})
\le\min\left\{C_1N\delta^2,
 C_0T\frac{\delta^2}{\theta+\delta}\right\}.
\tag{L10}
\]
The family (L3) satisfies the assumptions of Lemma G1: at its boundary only the direction $2\to1$ is missing, its shortest replacement path has length two, and the two varying flows preserve the stationary law. Thus the bound covers all reset states and all positive window lengths. It is not a statement about full-path information.

For $MQ_\theta$, the time in (L9)-(L10) is replaced by $MT=\tau$.
The count term is unchanged, since Lemma G1 holds at every
normalized waiting time. Target differences are multiplied by $M$.

## L5. Two-point bound and the count term

For any two observation laws $P_0,P_1$ with scalar targets separated by
$\Delta$, every estimator satisfies
\[
\max_i\mathbb E_i|\widehat s-s_i|
\ge\frac{\Delta}{2}(1-\|P_0-P_1\|_{\rm TV}).
\tag{L11}
\]
Indeed, integrate $|z-s_0|+|z-s_1|\ge\Delta$ against the common part of
the laws. Pinsker's inequality gives TV at most $1/2$ if KL is at most
$1/2$.

Choose $b_N>0$ depending only on $d,\pi$ with
$b_N\le a/4$ and $C_1b_N^2\le1/2$. Put
$\theta=\rho$ and $\delta_N=b_N/\sqrt N$. Both parameters are in
the class when $\rho\le a/4$, and (L10) bounds their KL by $1/2$.
Using (L5), (L11), and
$\log(1+bx)\ge b\log(1+x)$ for $0< b\le1$ gives
\[
R_{N,T}(M,\rho)\ge c_N M L_N.
\tag{L12}
\]
Adding a time budget cannot invalidate this lower bound; it only reduces
the available policies.

## L6. The time term, including the rare-count and no-information regimes

For $\rho,\tau>0$, let
\[
x=x(\rho,\tau)=\frac{1+\sqrt{1+4\rho\tau}}{2\tau}.
\quad\text{Then}\quad
\tau\frac{x^2}{\rho+x}=1.
\tag{L13}
\]
Let $b_T\in(0,1]$ satisfy $C_0b_T\le1/2$ and define
\[
\delta_T=b_T\min\{a/4,x\}.
\tag{L14}
\]
The function $f_\rho(z)=z^2/(\rho+z)$ is increasing on $z\ge0$ and
satisfies $f_\rho(bz)\le b f_\rho(z)$ for $0< b\le1$. Hence
$C_0\tau f_\rho(\delta_T)\le C_0b_T\le1/2$.
The same two-point argument works against every endpoint policy and every
fully observed path policy obeying the time budget.

With $u=\rho\tau$,
\[
\frac{x}{\rho}=\frac{1+\sqrt{1+4u}}{2u}
\asymp u^{-1/2}+u^{-1}.
\tag{L15}
\]
For example, $\sqrt{1+4u}\le1+2\sqrt u$ gives the upper bound,
whereas the left side is at least each of $u^{-1}$ and $u^{-1/2}$,
and hence at least half their sum. Since logarithms are increasing,
\[
\log(1+\min\{a/4,x\}/\rho)
=\min\{\log(1+(a/4)/\rho),\log(1+x/\rho)\}.
\]
Fixed positive multiplicative constants inside $\log(1+z)$ change its
value by at most fixed factors, by concavity. Equations (L5), (L11), and
(L13)-(L15) therefore prove
\[
R_{N,T}(M,\rho)\ge c_T M\min\{L_\rho,L_T\}.
\tag{L16}
\]
The same inequality holds for the full-path minimax risk without any count
budget. This handles arbitrary small $T$, for which the lower bound
saturates at the finite range scale rather than diverging.

## L7. Combining the resources

Since $N\ge1$, $L_N\le L_\rho$. For any nonnegative $A\le L$ and $B$,
\[
\max\{A,\min(L,B)\}=\min\{L,\max(A,B)\}.
\]
Also, for $u,v\ge0$,
\[
\max\{\log(1+u),\log(1+v)\}
\le\log(1+u+v)
\le2\max\{\log(1+u),\log(1+v)\}.
\]
Combine (L12) and (L16), then apply these inequalities. This proves
(L1). The constants are uniform jointly in $N,T,M,\rho$ in the stated
domain. They can depend on the fixed stationary law and dimension.

## L8. Zero floor and scope

Without a common positive floor, every finite time budget has infinite
uniform absolute risk even when every jump path is available. Fix a small
constant $\delta>0$ with $C_0\tau\delta\le1/2$ and let
$\theta\downarrow0$. The path information bound remains bounded because
$\delta^2/(\theta+\delta)\le\delta$, while (L5) diverges. Each member
still has strictly positive rates. This is a minimax claim, not infinite
risk at every fixed parameter. Related finite-time unbounded-risk observations and singular-functional mechanisms are discussed in Section 1.3.

The results do not price reset energy, permit hidden states, remove the
known-$\pi$ assumption, or establish optimal dimension dependence. The
budget is chosen window time. The inherited exact-spectrum subclass is not used here and is not claimed to inherit this new joint
frontier without a separate proof.

# Part J. First-jump labels and full paths

## J1. Two observation channels

The **first-jump-label experiment** makes at most $N$ adaptive windows,
with reset state and positive finite length chosen before each window.
The sum of chosen window lengths is at most $T$ almost surely under every
parameter. Its record is one categorical value: either no jump occurred,
or the destination of the first jump. It records neither the first-jump
time, any later jumps, nor the final state. Even when a jump occurs early,
the entire chosen window length is charged. Thus there is no unmentioned
early-return time saving.

The **full-path experiment** may record every state and every jump time in
each window, choose subsequent windows from all the recorded information,
and reset between windows. The sum of the chosen lengths is at most $T$
almost surely. There is no numerical cap on the finite number of windows.
An almost surely finite number is also allowed by truncation of the record.
This model does not assert that a single uninterrupted natural trajectory
achieves the same upper bound without resetting.

Set $\tau=MT$, $s_* = \min\{N,\tau\}$, and
\[
\mathfrak L_\rho(s)=\min\left\{\log(1+\rho^{-1}),
                    \log(1+(\rho s)^{-1/2})\right\},\qquad s>0.
\tag{J1}
\]
There are positive constants $c,C,\rho_0$, depending only on fixed
$d\ge3$ and $\pi>0$, such that
\[
cM\mathfrak L_\rho(s_*)\le
R^{\rm first}_{N,T}(M,\rho)\le C M\mathfrak L_\rho(s_*)
\tag{J2}
\]
and
\[
cM\mathfrak L_\rho(\tau)\le
R^{\rm path}_{T}(M,\rho)\le C M\mathfrak L_\rho(\tau)
\tag{J3}
\]
for $M,T>0$, integers $N\ge1$, and $0< \rho\le\rho_0$.
The logarithmic form can equivalently include
$(\rho s)^{-1}$ in addition to $(\rho s)^{-1/2}$; this changes bounds
by at most universal fixed factors, not their order.

All constants may deteriorate with $d$ or $\pi_{\min}$. These are
fixed-dimensional statistical laws. The no-floor class has infinite risk
at every finite $T$, including for the full-path experiment, by Part L.

## J2. First-jump lower bound

Use the family $Q_\theta$ in (L3) at $M=1$ and the orientation
$Q_\theta$ versus $Q_{\theta+\delta}$. Let $\zeta$ be the first-jump
time. For a window starting at state $i$, its first-jump-label record is
a measurable function of the path stopped at $t\wedge\zeta$.
In this family every state's exit rate is bounded below by a positive
constant $r_*$ depending only on $d,\pi$; for example $r_*=a$ is a
valid conservative bound from (L3).

The stopped-path likelihood identity gives the same local KL integrand
as (L6) until the stopping time. The integral is legitimate directly from
the survival density and first-jump density, or by the bounded-time
compensator identity. Consequently
\[
D(\mathsf P_{\theta,i,t}^{\rm first}\Vert
  \mathsf P_{\theta+\delta,i,t}^{\rm first})
\le C_0\frac{\delta^2}{\theta+\delta}
     \mathbb E_\theta(t\wedge\zeta)
\le C_2\min\{t,1\}\frac{\delta^2}{\theta+\delta}.
\tag{J4}
\]
Here $\mathbb E(t\wedge\zeta)=(1-e^{-r_i t})/r_i$
is at most $\min(t,1/r_*)$. The constant $C_2$ absorbs $r_*^{-1}$.
This statement remains true if the precise first-jump time is supplied;
the categorical model used for the upper bound is weaker.

For an adaptive policy, the action kernels contribute no KL. Under the
hard family, scale each chosen window by $M$. Since
\[
\sum_k\min\{Mt_k,1\}\le\min\left\{N,M\sum_k t_k\right\}
\le s_*,
\]
the chain rule proves
\[
D(\mathbb P_\theta^{\mathcal A,\rm first}\Vert
  \mathbb P_{\theta+\delta}^{\mathcal A,\rm first})
\le C_2s_*\frac{\delta^2}{\theta+\delta}.
\tag{J5}
\]
The STOP convention handles random early termination without charging
extra windows. Use the perturbation (L13)-(L14) with $\tau$ replaced by
$s_*$, followed by the target separation (L5). The two-point bound proves
the lower half of (J2). The lower half of (J3) is precisely (L16), without
the count constraint. Its bound holds even for adaptive policies based on
full paths, rather than only on first-jump labels.

## J3. An elementary log-risk lemma for smoothed counts

**Lemma J1.** If $K\sim\operatorname{Bin}(m,p)$ with integer $m\ge1$
and $0< p\le1$, then for $\widehat p=(K+1)/(m+1)$,
\[
\mathbb E\left|\log\frac{\widehat p}{p}\right|
\le C\log\left(1+(mp)^{-1/2}+(mp)^{-1}\right)
\tag{J6}
\]
with a universal finite constant $C$.

*Proof.* Write $\mu=mp$. The logarithm in (J6) differs from
$\log((K+1)/\mu)$ by the deterministic term
$\log(m/(m+1))$, whose magnitude is at most $1/m$.

For $0< \mu\le2$, the positive part is at most
$\log(1+(K+1)/\mu)$. Jensen bounds its expectation by
$\log(2+1/\mu)$. The negative part is bounded by $\log2$ because
$K+1\ge1$. These quantities and $1/m$ are bounded by a universal
multiple of the right-hand logarithm in (J6).

For $\mu\ge2$, on $K+1\ge\mu/2$ use
$|\log y|\le2|y-1|$ for $y\ge1/2$. Its contribution is at most
$2(\sqrt\mu+1)/\mu$. On $K+1< \mu/2$, the logarithm has magnitude
at most $\log\mu$. The elementary binomial Chernoff bound
$\Pr(K\le\mu/2)\le e^{-\mu/8}$ follows from
$\mathbb E2^{-K}=(1-p/2)^m\le e^{-\mu/2}$ and Markov's inequality.
Hence the second contribution is at most
$e^{-\mu/8}\log\mu\le C/\sqrt\mu$. Also $1/m\le1/\sqrt\mu$.
For $\mu\ge2$, $\log(1+\mu^{-1/2}+\mu^{-1})$ is comparable to
$\mu^{-1/2}$. This proves the lemma. $\square$

This lemma needs no independent estimation of a variance, no normal
approximation, and no large-count assumption. In particular it does not
replace a rare-count regime by an invalid globally linearized logarithm.

## J4. A deterministic design and an exact inverse

Normalize $M=1$ and fix $h_0=1/4$. When $N\ge2d$, set
\[
m=\lfloor N/d\rfloor,\qquad
h=\min\{h_0,\tau/(dm)\},\qquad s=mh.
\tag{J7}
\]
For each state $i$, run $m$ independent windows of length $h$ starting at
$i$. Then $dm\le N$, $dmh\le\tau$, and
\[
c_d\min\{N,\tau\}\le s\le C_d\min\{N,\tau\}.
\tag{J8}
\]
For instance $m\ge N/(2d)$ and
$s=\min\{mh_0,\tau/d\}$ prove (J8).

Let $r_i=\sum_{j\ne i}q_{ij}\le1$. The first-jump probabilities are
\[
p_{i0}=e^{-r_i h},\qquad
p_{ij}=\frac{q_{ij}}{r_i}(1-e^{-r_i h})\quad(j\ne i).
\tag{J9}
\]
The probabilities obey
\[
e^{-h_0}h q_{ij}\le p_{ij}\le h q_{ij},\qquad
e^{-h}\le p_{i0}\le1.
\tag{J10}
\]
Define $f(x)=-\log x/(1-x)$ for $x< 1$ and $f(1)=1$. Then the
inverse in each row is the exact identity
\[
q_{ij}=\frac{p_{ij}}h f(p_{i0}).
\tag{J11}
\]
It does not drop multiple-jump terms by an approximation. Only the first
jump was recorded, so the competing-risk formula (J9) is exact.

On $[e^{-h_0},1]$, $1\le f\le e^{h_0}$ and both $f$ and $\log f$
have a uniformly bounded derivative. To verify the endpoint smoothly,
use the integral representation
\[
f(x)=\int_0^1\frac{du}{x+(1-x)u}.
\tag{J12}
\]
Differentiation under this elementary bounded integral bounds
$|f'(x)|\le e^{2h_0}/2$.

Let $K_{ij}$ count the first-jump category $j$ in the $m$ windows from
state $i$, and let $K_{i0}$ count the no-jump category. Form
\[
\widehat p_{ij}=\frac{K_{ij}+1}{m+1},\qquad
\widehat p_{i0}=\operatorname{clip}_{[e^{-h},1]}(K_{i0}/m),
\]
\[
\widehat q_{ij}=\operatorname{clip}_{[\rho,1]}
       \left\{\frac{\widehat p_{ij}}h f(\widehat p_{i0})\right\}.
\tag{J13}
\]
The estimates need not satisfy the stationary equations or even the exit
bound as a collection. The target estimate is the explicit positive-flow
plug-in functional, not the entropy rate of a claimed fitted generator.
This distinction avoids an unnecessary constrained inverse problem.

## J5. Rate and logarithm errors

Clipping a positive number to an interval containing the truth reduces
both absolute error and absolute logarithm error. Binomial first-category
marginals and (J10) give
\[
\mathbb E|\widehat p_{ij}-p_{ij}|
 \le \sqrt{p_{ij}/m}+1/m,
\quad
\mathbb E|\widehat p_{i0}-p_{i0}|
 \le\sqrt{h/m}.
\tag{J14}
\]
No independence of the counts in one row is asserted or required.
Expand the product in (J13) as
$\widehat p f(\widehat p_0)-p f(p_0)
 = (\widehat p-p)f(\widehat p_0)+p[f(\widehat p_0)-f(p_0)]$.
Using the boundedness and Lipschitz property of $f$, $p\le hq$, and
$h\le h_0$ yields
\[
\mathbb E|\widehat q_{ij}-q_{ij}|
\le C\left(\sqrt{q_{ij}/s}+s^{-1}\right).
\tag{J15}
\]
In this calculation the second product term is bounded by
$Cq_{ij}\sqrt{h/m}=Cq_{ij}h/\sqrt s\le C\sqrt{q_{ij}/s}$.

By (J11), the logarithm splits into a count contribution and a
normalization contribution. Lemma J1 and (J10)-(J14) give
\[
\mathbb E\left|\log\frac{\widehat q_{ij}}{q_{ij}}\right|
\le C\log\left(1+(s q_{ij})^{-1/2}+(s q_{ij})^{-1}\right)
       +C\sqrt{h/m}.
\tag{J16}
\]
For $s\ge1$, the last term is absorbed into the logarithm because
$q_{ij}\le1$ and $\sqrt{h/m}=h/\sqrt s\le h_0/\sqrt s$.
Consequently, for $s\ge1$,
\[
\mathbb E\left|\log\frac{\widehat q_{ij}}{q_{ij}}\right|
\le C\log\left(1+(\rho s)^{-1/2}+(\rho s)^{-1}\right).
\tag{J17}
\]

## J6. Entropy-production error and all small-budget cases

Set $\widehat f_{ij}=\pi_i\widehat q_{ij}$ and evaluate
\[
\widehat\sigma
=\sum_{i< j}(\widehat f_{ij}-\widehat f_{ji})
                 \log(\widehat f_{ij}/\widehat f_{ji}).
\tag{J18}
\]
Every estimated and true flow lies in $[\pi_{\min}\rho,1]$.
For $\phi(a,b)=(a-b)\log(a/b)$, the product identity implies
\[
|\phi(a,b)-\phi(\widehat a,\widehat b)|
\le(|a-\widehat a|+|b-\widehat b|)|\log(a/b)|
 +|\widehat a-\widehat b|
     (|\log(a/\widehat a)|+|\log(b/\widehat b)|).
\tag{J19}
\]
For $s\ge1$, summing (J15), (J17), and (J19) yields
\[
\mathbb E|\widehat\sigma-\sigma|
\le C_{d,\pi}\left[
s^{-1/2} L_\rho+
\log\{1+(\rho s)^{-1/2}+(\rho s)^{-1}\}\right].
\tag{J20}
\]
The coefficient-error term does not impose an extra logarithmic rate.
For $x=s^{-1/2}\in[0,1]$ and $z=\rho^{-1}\ge1$, concavity gives
\[
\log(1+x\sqrt z)\ge x\log(1+\sqrt z)
                       \ge\tfrac12x\log(1+z).
\tag{J21}
\]
Thus the first term in (J20) is absorbed by the second. Equation (L2)
removes the redundant square term inside its logarithm. Pointwise,
both $\widehat\sigma$ and $\sigma$ also lie between zero and
$C_{d,\pi}L_\rho$; this follows pair by pair from the flow interval.
The risk of this same estimator is therefore at most
$C\mathfrak L_\rho(s)$.

If $N\ge2d$ but the resulting $s< 1$, use the constant estimator zero.
Its error is at most $C L_\rho$, and
$\log(1+(\rho s)^{-1/2})\ge\tfrac12L_\rho$, so this is still at
most $C\mathfrak L_\rho(s)$. If $N< 2d$, again use zero. Now
$s_*\le2d$ and
\[
\log(1+(\rho s_*)^{-1/2})
\ge\min\{1,(2d)^{-1/2}\}\log(1+\rho^{-1/2})
\ge c_d L_\rho.
\]
These are all bounded and vanishing budget cases; none require an
unavailable positive number of samples from every row.

Finally use (J8). A fixed multiplicative change in $s$ changes
$\mathfrak L_\rho(s)$ by at most a fixed factor. Scaling the rates and
windows back by $M$ multiplies the target and error by $M$.
This proves the upper half of (J2).

## J7. Full paths

The full-path experiment can implement the label experiment and ignore
everything after its first jump, while still paying each whole window.
For $\tau$ above a fixed constant, choose $m=\lfloor\tau/(d h_0)\rfloor$
windows per state of length $h_0$, with a harmless smaller count if needed
to ensure total length at most $\tau$. Equivalently, choose any integer
$m$ with $c_d\tau\le m\le C_d\tau$ and $dmh_0\le\tau$.
Then $s=mh_0\asymp_d\tau$, and the preceding upper proof gives
$CM\mathfrak L_\rho(\tau)$. For $\tau$ below the fixed threshold,
the zero estimator has the same rate by the small-budget argument.
The complete-path lower bound (L16) proves the other half of (J3).

No exact event-time measurements are required for this achieving
construction. The only additional within-window information used is the
first destination and whether the window contained any jump.

## J8. Operational consequences and limits

For small target normalized error $\varepsilon$, the first-jump-label
experiment has necessary and sufficient orders
\[
N\asymp_{d,\pi}\rho^{-1}\varepsilon^{-2},\qquad
MT\asymp_{d,\pi}\rho^{-1}\varepsilon^{-2};
\tag{J22}
\]
both resources must reach these orders. The full-path experiment needs
only the time order in (J22), with no count budget. In the same fixed
parameter class, the inherited endpoint count obstruction is
$N\gtrsim\rho^{-2}\varepsilon^{-2}$ even with unrestricted total
waiting time. The difference is caused by recording a rare first
transition before indirect returns can mask its origin. It cannot be
credited to precise clock measurements or to observing all later jumps,
because this upper construction uses neither.

The comparison changes the observation channel.
Its identical physical-time convention charges complete chosen windows in
both channels and treats all resets as free. It does not cover thermal
reset costs, observation errors, partial state access, unknown stationary
laws, or the one-natural-trajectory problem. The standard first-jump
likelihood, add-one regularization, and two-point method are not claimed as
new statistical principles; their distinction from the present resource laws is explained in Section 1.3.

# Part G. Graph-dependent resource laws

## G1. A precise one-edge family

Let $V$ be a finite set of $d\ge3$ states and let $\pi$ be a strictly positive probability row. Fix a row generator $Q_0$ with $\pi Q_0=0$, which is irreducible. Fix distinct states $i,j$ such that the stationary flow from $i$ to $j$ is zero and that from $j$ to $i$ is $J>0$. Every other unordered pair has either two positive directed flows or two zero directed flows. Thus this is the only one-way edge of $Q_0$. All its positive rates are fixed, strictly positive numbers.

Let $H$ have off-diagonal entries $H_{ij}=1/\pi_i$, $H_{ji}=1/\pi_j$, all other off-diagonal entries zero, and row-sum-zero diagonals. Then $H\mathbf1=0$ and $\pi H=0$. Put

$$Q_\theta=Q_0+\theta H,\qquad 0\le\theta\le a.$$

Choose a fixed $0< a< 1/8$ sufficiently small, and rescale the fixed family if necessary, so that every exit rate is at most one. This is a normalization, not an assertion that the rates outside the varying pair can be changed during an experiment. For $\theta>0$ the two varying stationary flows are $\theta$ and $J+\theta$. All other flows are fixed. The stationary entropy production is therefore

$$S(\theta)=S_*+J\log\frac{J+\theta}{\theta},\qquad
|S'(\theta)|=\frac{J^2}{\theta(J+\theta)}. \tag{G1}$$

Here $S_*$ is the finite entropy contribution of the other unordered pairs. In particular there are constants $c,C>0$ such that

$$c|\log\theta-\log\theta'|\le |S(\theta)-S(\theta')|
\le C|\log\theta-\log\theta'| \tag{G2}$$

for $0< \theta,\theta'\le a$. The entire family, including $Q_0,H,J,\pi$, is supplied to the statistician; only $\theta$ is unknown. This is a calibrated one-parameter statistical model. It is not the class of all unknown sparse generators on a given graph.

Let $r$ be the directed graph distance from $i$ to $j$ in the positive-rate graph of $Q_0$. Irreducibility gives $2\le r\le d-1$. Set

$$\beta=\frac{r-2}{r-1},\qquad \alpha=2-\beta=\frac r{r-1}. \tag{G3}$$

For $0< \rho\le\rho_0< a/4$, restrict $\theta\in[\rho,a]$. Here $\rho$ is a lower bound on the normalized rare stationary flow, not exactly the off-diagonal rate floor of Parts U and L; the corresponding rare rate is $\theta/\pi_i$, so the two conventions differ only by a fixed known factor. Fixed physical scale $M>0$ replaces $Q_\theta$ by $MQ_\theta$ and $S$ by $MS$.

## G2. Joint-budget theorem

In each round the statistician may choose any starting state and any positive finite waiting time from previous actions and endpoints, with independent private randomization. It observes only the final state. There are at most $N$ rounds and the sum of chosen waiting times is at most $T$ almost surely. Charging the sum also applies to physically parallel experiments. Reset energy is not included.

**Theorem G.** For this fixed family there are constants $c,C,\rho_0>0$ such that, for every integer $N\ge1$, $T,M>0$ and $0< \rho\le\rho_0$, the minimax expected absolute error satisfies

$$cM\Phi_r(N,MT,\rho)\le R^{\rm end}_{N,T}(M,\rho)
\le CM\Phi_r(N,MT,\rho), \tag{G4}$$

where

$$\Phi_r(N,\tau,\rho)=\min\left\{\log(1+\rho^{-1}),
\log\left(1+\frac1{\sqrt{N\rho^\alpha}}+\frac1{\sqrt{\rho\tau}}\right)\right\}. \tag{G5}$$

The upper bound uses a single deterministic lag of order
$\min\{\rho^{1/(r-1)},\tau/N\}/M$, always starts at the rare edge's tail, and inverts a single known transition probability. The lower bound covers all adaptive choices of starting state and lag.

For fixed small target error $M\varepsilon$, with $0< \varepsilon\le\varepsilon_0$, the simultaneous necessary and sufficient resource orders are

$$N\asymp \rho^{-r/(r-1)}\varepsilon^{-2},\qquad
MT\asymp \rho^{-1}\varepsilon^{-2}. \tag{G6}$$

Both conditions are required; arbitrarily increasing one resource cannot compensate for violating the other. The constants in this statement are fixed-family constants, not uniform over graph size or graph geometry. The proof follows.

## G3. Graph-sensitive semigroup information

For $0\le\theta< \theta'\le a$, set $\delta=\theta'-\theta$ and $s=\theta'=\theta+\delta$.

**Lemma G1.** For every starting state $x$ and every $t>0$,

$$D_{\rm KL}\big(P_\theta(t)_{x\cdot}\Vert P_{\theta'}(t)_{x\cdot}\big)
\le C\delta^2s^{-\beta},\qquad P_\theta(t)=e^{tQ_\theta}. \tag{G7}$$

For $0< t\le1$, two more informative bounds hold simultaneously:

$$D_{\rm KL}\big(P_\theta(t)_{x\cdot}\Vert P_{\theta'}(t)_{x\cdot}\big)
\le C\delta^2\min\{t/s,t^{2-r}\}. \tag{G8}$$

*Path bound.* Relative entropy between complete CTMC paths over a fixed interval of length $t$, with the same initial state, is the expected integral of

$$\sum_{y\ne X_u}\{q_{X_uy}\log(q_{X_uy}/q'_{X_uy})-q_{X_uy}+q'_{X_uy}\}.$$

Only the varying pair contributes. For a flow $z$ increased to $z+\delta$, its bracket is a fixed factor times
$g(z,\delta)=\delta-z\log(1+\delta/z)$, with $g(0,\delta)=\delta$. The elementary inequality

$$g(z,\delta)\le\frac{\delta^2}{z+\delta} \tag{G9}$$

follows by setting $u=\delta/z$ and using $\log(1+u)\ge u/(1+u)$. For the rare flow $z=\theta$ this gives $C\delta^2/s$, and for the opposite flow $z=J+\theta$ it gives the same upper bound. Integrating for time $t$ and discarding the unobserved path proves the $t/s$ part of (G8). The formula remains valid at $\theta=0$ by the stated convention or monotone continuity.

*Graph bound.* Let $d_0(x,y)$ be the directed distance in the boundary graph and $d_1(x,y)$ that in the graph with the additional rare edge. For $x\ne y$, both are positive. A shortest path in the latter graph is simple and uses the new edge at most once. Replacing that edge by a boundary path of length $r$ gives

$$d_0(x,y)\le d_1(x,y)+r-1. \tag{G10}$$

Every boundary path uses uniformly positive rates and all exit rates are bounded. The probability of executing its prescribed sequence and no other jump gives, uniformly for $0< t\le1$,

$$P_{\theta'}(t)_{xy}\ge c_{xy}t^{d_0(x,y)}. \tag{G11}$$

For diagonal entries use the no-jump bound, so the corresponding lower bound is a fixed positive constant. To bound derivatives, entries $(Q_\theta^k)_{xy}$ vanish identically in $\theta$ when $k< d_1(x,y)$: a product of $k$ matrix entries cannot connect the states in fewer graph edges, even with diagonal factors. The derivative of the exponential series therefore starts at $k=d_1(x,y)$. Uniform boundedness of $Q_\theta$ and $H$, and the identity
$\partial_\theta Q_\theta^k=\sum_{l=0}^{k-1}Q_\theta^lH Q_\theta^{k-1-l}$, show

$$|\partial_\theta P_\theta(t)_{xy}|\le C_{xy}t^{d_1(x,y)}\quad(x\ne y). \tag{G12}$$

For $x=y$, the identity term has zero derivative, giving $O(t)$. Combining (G10)--(G12) and integrating the derivative between $\theta$ and $\theta'$ yields

$$\max_y\frac{|P_\theta(t)_{xy}-P_{\theta'}(t)_{xy}|}{P_{\theta'}(t)_{xy}}
\le C\delta t^{-(r-1)}. \tag{G13}$$

Duhamel's formula and stochastic row-norm one give
$\sum_y|P_\theta(t)_{xy}-P_{\theta'}(t)_{xy}|\le C\delta t$.
Consequently, using $D_{\rm KL}(p\Vert q)\le\sum_y(p_y-q_y)^2/q_y$,

$$D_{\rm KL}\le
\left(\max_y\frac{|p_y-q_y|}{q_y}\right)\sum_y|p_y-q_y|
\le C\delta^2t^{2-r}. \tag{G14}$$

This establishes the graph part of (G8) without assuming that the diameter of the boundary graph equals $r$.

*Large times.* Irreducibility at $\theta=0$ and compactness in $\theta$ give a common strictly positive lower bound on all entries of $e^{Q_\theta}$. A common Doeblin contraction gives constants $B,\gamma>0$ such that
$\|e^{tQ_\theta}-\Pi\|_\infty\le Be^{-\gamma t}$, with $\Pi=\mathbf1\pi$. As $H\Pi=\Pi H=0$, Duhamel's formula with both stationary projections removed gives
$\|P_\theta(t)-P_{\theta'}(t)\|_\infty\le C\delta t e^{-\gamma t}$.
For $t\ge1$ the row probabilities are bounded below, hence the endpoint divergence is at most $C\delta^2$.

Finally split small times at $t_*=s^{1/(r-1)}$. Below $t_*$ use the path bound, and above $t_*$ use the graph bound. Both are at most $C\delta^2s^{-\beta}$. The large-time bound is no larger because $0< s< 1$. This proves (G7). $\square$

## G4. Lower bounds for all adaptive experiments

Conditionally on a recorded history, a design uses the same action kernel under both parameters. The action contributes zero conditional relative entropy. The chain rule, Lemma G1, and the path bound give, respectively,

$$D_{\rm KL}(\mathbb P_\theta^{\mathcal A}\Vert\mathbb P_{\theta'}^{\mathcal A})
\le CN\delta^2s^{-\beta},\qquad
D_{\rm KL}(\mathbb P_\theta^{\mathcal A}\Vert\mathbb P_{\theta'}^{\mathcal A})
\le C\tau\delta^2/s. \tag{G15}$$

Here $M=1$ and $\tau=T$; the second inequality uses the almost-sure sum-of-waits budget. Stopping is represented by a parameter-independent STOP action, not by uncharged extra observations. The same argument includes all private randomization.

For target values separated by $\Delta$, Pinsker's inequality and the overlap two-point bound imply a maximum absolute-error risk at least $\Delta/4$ whenever the chosen history divergence is at most $1/2$.

For the count lower bound put $x=(N\rho^\alpha)^{-1/2}$ and $\theta=\rho$. If $x\le1$, choose $\delta=b\rho x$, where $b>0$ is a fixed small constant. Then $N\delta^2/(\rho+\delta)^\beta\le b^2$, and (G2) gives a target gap at least $c\log(1+x)$. If $x>1$, choose

$$\delta=b\min\{a/4,N^{-1/\alpha}\}. \tag{G16}$$

Since $\rho+\delta\ge\delta$, the count information is bounded by $CN\delta^\alpha\le Cb^\alpha$. Without the cap, $\delta/\rho=bx^{2/\alpha}$, and $1\le2/\alpha< 2$; thus its logarithm dominates a fixed multiple of $\log(1+x)$. With the cap, the target gap is at least a fixed multiple of $L_\rho=\log(1+1/\rho)$. Also $N\ge1$ and $\alpha\le2$ imply $\log(1+x)\le L_\rho$. Choosing $b$ sufficiently small proves the count lower bound $c\log(1+x)$ in every regime. The constants may depend on $a,r$.

For the time lower bound let

$$u=\frac{1+\sqrt{1+4\rho\tau}}{2\tau},\qquad
\delta=b\min\{a/4,u\}. \tag{G17}$$

The identity $\tau u^2/(\rho+u)=1$ and monotonicity imply $\tau\delta^2/(\rho+\delta)\le b$ for $0< b\le1$. The target gap is at least

$$c\min\{L_\rho,\log(1+(\rho\tau)^{-1/2})\}. \tag{G18}$$

For completeness, with $z=(\rho\tau)^{-1/2}$, the uncapped ratio $u/\rho=(z^2+\sqrt{z^4+4z^2})/2$ lies between $\max\{z,z^2\}$ and $z+z^2$. The cap yields a constant fraction of $L_\rho$. Also $\log(1+z+z^2)$ lies between $\log(1+z)$ and $2\log(1+z)$.

The maximum of the count and capped time lower bounds controls (G5): $\log(1+x+z)\le\log(1+x)+\log(1+z)\le2\max\{\log(1+x),\log(1+z)\}$, and truncation by $L_\rho$ preserves this comparison because the count term is already at most $L_\rho$. This proves the lower half of Theorem G.

## G5. A matching endpoint estimator

Let $p_\theta(h)=P_\theta(h)_{ij}$. The boundary shortest-path expansion and differentiability give fixed constants $h_0,c,C>0$ such that, for all $0< h\le h_0$ and $0\le\theta\le a$,

$$p_\theta(h)\le C(\theta h+h^r),\qquad
\partial_\theta p_\theta(h)\ge ch. \tag{G19}$$

Indeed, at $\theta=0$, all powers below $r$ in the $(i,j)$ entry vanish, and the $r$th coefficient is positive. Uniformly in $\theta$, the derivative is $hH_{ij}+O(h^2)$, with $H_{ij}>0$. Shrinking $h_0$ proves the second inequality, and integration from zero proves the first. These arguments also show $p_0(h)=c_rh^r+O(h^{r+1})$ with $c_r>0$.

Take $N$ independent observations with initial state $i$ and common lag

$$h=\min\{h_0\rho^{1/(r-1)},\tau/N\}. \tag{G20}$$

Let $\bar p$ be the frequency of endpoint $j$. Project $\bar p$ onto the interval $[p_\rho(h),p_a(h)]$ and define $\widehat\theta$ by the inverse of the strictly increasing $p_\theta(h)$. Projection cannot increase distance to the true probability, and the inverse is Lipschitz with constant $1/(ch)$. Thus

$$\mathbb E_\theta(\widehat\theta-\theta)^2
\le C\left(\frac\theta{Nh}+\frac{h^{r-2}}N\right). \tag{G21}$$

The clipped logarithm lemma U1 in Part U applies with $\eta=\rho$, $s=Nh$ and $n=N/h^{r-2}$ (positive real values of $n,s$ are allowed). It yields

$$\mathbb E|\log\widehat\theta-\log\theta|
\le C\log\left(1+\frac{h^{(r-2)/2}}{\rho\sqrt N}
+\frac1{\sqrt{\rho Nh}}\right). \tag{G22}$$

Because $h\le h_0\rho^{1/(r-1)}$, the first term is at most a constant times $(N\rho^\alpha)^{-1/2}$. The second is the maximum of a constant times this count term and $(\rho\tau)^{-1/2}$. Hence (G22) is at most $C\log(1+x+z)$. The estimate $S(\widehat\theta)$ and the true value both lie in an interval of diameter at most $CL_\rho$, by (G2), so the deterministic cap is also valid. This proves the upper bound in (G4). Rescaling durations and entropy gives general $M$.

The single-lag design remains order optimal in the large-error regimes. The theorem is a two-sided multiplicative rate statement for logarithmic loss in the rare parameter; it does not identify equal leading constants there. In particular $\log(1+x^{2/\alpha})$ and $\log(1+x)$ are comparable for $x\ge1$, which is the reason the small- and large-error regimes share (G5).

## G6. Realization of every exponent and scope

For every integer $r\ge2$, take a cycle of $r+1$ states with any fixed strictly positive $\pi$. Orient it $1\to2\to\cdots\to r+1\to1$. Give the pair $1\to2$ and $2\to1$ stationary flows $J+\theta$ and $\theta$. On each other cycle pair give the forward and reverse flows $J+b$ and $b$, with fixed $J,b>0$. All other flows are zero. The net current $J$ is the same on each cycle edge, so stationarity holds. At $\theta=0$ the only missing direction in the bidirectional support is $2\to1$; its shortest remaining directed route is $2\to3\to\cdots\to r+1\to1$, of length $r$. Taking $J,b,a$ small gives the normalized exit bound. This realizes every exponent $r/(r-1)$ in Theorem G.

For $r=2$, the count complexity is $\rho^{-2}\varepsilon^{-2}$, agreeing with the complete-positive-class theorem. For $r=3$ it is $\rho^{-3/2}\varepsilon^{-2}$; for $r=4$ it is $\rho^{-4/3}\varepsilon^{-2}$. The exponent tends to one along longer fixed cycles, but constants are not controlled uniformly as $r$ increases. A graph-independent or growing-dimension conclusion does not follow.

The varying pair has fixed nonzero net stationary current, and a missing reverse flow creates the logarithmic singularity. Theorem G itself treats calibrated one-edge families. The following extension allows all the remaining rates to be unknown, while requiring them to remain uniformly separated from zero. Neither theorem treats multiple simultaneously disappearing edges, hidden states, or an unknown stationary law.

## G7. Unknown regular rates on a known sparse graph

Let $\mathcal E$ be the directed support obtained by giving both orientations to every edge of a fixed connected undirected graph. Mark one directed edge $e=(i,j)$, and assume its undirected edge is not a bridge. Let $r\ge2$ be the shortest path length from $i$ to $j$ in $\mathcal E\setminus\{e\}$. Fix $\pi>0$ and a constant $a_*>0$. At unit rate scale, consider the class

$$\begin{aligned}
\mathcal K(\rho)=\{Q:\;&Q\mathbf1=0,\quad \pi Q=0,\quad -q_{xx}\le1,\\
&q_e\in[\rho,1],\quad q_f\in[a_*,1]\quad(f\in\mathcal E\setminus\{e\}),\\
&q_f=0\quad(f\notin\mathcal E,\ f\text{ off diagonal})\}.
\end{aligned} \tag{G23}$$

Every rate in the support, including every regular rate, is unknown. The support, marked direction, lower bound $a_*$, stationary law, and unit rate bound are known. Entropy sums only over supported unordered pairs. At general scale $M$, all the rates and the bounds in (G23) are multiplied by $M$.

For a matching lower bound impose the following nondegeneracy condition on the fixed graph and regular-rate constraints: after relaxing the marked-edge lower bound to zero, they admit a boundary generator $Q_0$ with $q_e=0$, all other supported rates strictly greater than $a_*$, all exit rates strictly less than one, and $\pi Q_0=0$. The reverse edge then has a positive stationary flow. Such a $Q_0$ is irreducible because the undirected edge is not a bridge. Adding a small symmetric stationary flow on the marked pair remains inside all regular and exit constraints. The existence and slack of $Q_0$ are assumptions on the class, not something inferred from the observed data.

**Theorem G2 (unknown-nuisance graph law).** Under the preceding nondegeneracy condition, the minimax endpoint risk over $\mathcal K(\rho)$ satisfies exactly the two-sided order (G4)--(G5), with constants depending on the fixed graph, $\pi,a_*$ and a boundary witness. In particular all the other transition rates can be unknown without changing the exponent $r/(r-1)$. The upper bound below is valid for every nonempty class (G23); the boundary witness is only needed for its matching lower bound.

*Lower bound.* Use the family $Q_0+\theta H$ of G1, with sufficiently small fixed upper parameter. Its rare rate is $\theta/\pi_i$. Taking the flow floor to be $\pi_i\rho$ embeds the entire family in (G23) for all sufficiently small $\rho$. Theorem G and fixed-factor comparability of the logarithmic rate under $\rho\mapsto\pi_i\rho$ give the lower bound. Restricting the unknown-generator class to this calibrated subfamily can only reduce its minimax risk, so Theorem G gives the required lower bound. The statistician knows the family but is not given the unknown parameter or any parameter-dependent transition rate.

*Upper bound: preliminary nuisance estimates.* For $N\ge d$, use $m=\lfloor N/d\rfloor$ observations from every starting state, all at

$$h=\min\{c_0\rho^{1/(r-1)},\tau/(dm)\}, \tag{G24}$$

where $c_0>0$ is a sufficiently small fixed constant depending on the graph and dimension, chosen below both $1/[8(d-1)]$ and the uniform monotonicity threshold for (G26). Apply the empirical-matrix clipping and matrix-log construction of U2 to the complete matrix of endpoint probabilities. That construction and its error proof do not require positive rates on unsupported edges. On each supported regular edge $f$ clip the resulting estimate to $[a_*,1]$. Write $A$ for the vector of true regular rates and $\widehat A$ for these estimates. Lemma U2, or its coarser bound before the final positive clipping, gives

$$\mathbb E\|\widehat A-A\|_{\max}^2\le C/(mh). \tag{G25}$$

This uses only the bounded rates and fixed number of entries. Supported regular rates are in the clipping interval, and $h\le1$. Unsupported rates are subsequently set exactly to zero; they are known structural zeros, not empirically thresholded rates.

*The transition-probability sensitivity that removes nuisance contamination.* For a possible rare rate $u\in[\rho,1]$ and regular vector $B\in[a_*,1]^{|\mathcal E|-1}$, form the row generator $Q(u,B)$ by the known support and row sums. It need not have stationary law $\pi$ or exit bound one; its exit rates are uniformly bounded by $d-1$. Define
$p(u,B)=\{\exp(hQ(u,B))\}_{ij}$. Uniformly over this parameter box and sufficiently small $h$,

$$\begin{aligned}
\partial_u p(u,B)&\ge h/2,\\
|p(u,B)-p(u,B')|&\le C(uh^2+h^r)\|B-B'\|_{\max}.
\end{aligned} \tag{G26}$$

The first bound is the expansion $\partial_u p=h+O(h^2)$, uniform on a compact box. To justify the second, inspect the matrix exponential series. For $1\le k< r$, every monomial connecting $i$ to $j$ in $Q(u,B)^k$ contains the marked off-diagonal rate $u$: if it did not, its non-diagonal factors would give a boundary path of length at most $k< r$. The $k=1$ entry equals $u$ and has zero derivative with respect to $B$. For $2\le k< r$, derivatives with respect to a regular coordinate therefore have a factor $u$ and are uniformly $O(u)$. The tail starting at $k=r$ has derivative $O(h^r)$, by $\partial Q^k=\sum Q^l(\partial Q)Q^{k-1-l}$ and the uniform matrix norm bound. Diagonal entries, which are linear combinations of the same rates, do not invalidate the path argument: diagonal factors do not move between vertices. Summing and integrating along the line segment from $B$ to $B'$ proves (G26), including $r=2$ when the finite middle sum is empty.

Let $q=q_{ij}$ be the true rare rate. The same path argument at $u=0$, followed by the uniform first derivative, gives

$$p(q,A)\le C(qh+h^r). \tag{G27}$$

*Rare-rate inversion.* Let $\bar p$ be the empirical frequency of endpoint $j$ among the $m$ observations from state $i$. Project it onto $[p(\rho,\widehat A),p(1,\widehat A)]$ and invert the strictly increasing map $u\mapsto p(u,\widehat A)$; call the result $\widehat q$. The interval contains $p(q,\widehat A)$, so projection and (G26) give the deterministic inequality

$$|\widehat q-q|\le\frac2h\big\{|\bar p-p(q,A)|
+C(qh^2+h^r)\|\widehat A-A\|_{\max}\big\}. \tag{G28}$$

No independence between $\bar p$ and $\widehat A$ is required. Squaring, using the binomial variance of $\bar p$, (G25), and (G27), gives

$$\begin{aligned}
\mathbb E(\widehat q-q)^2
&\le C\left\{\frac q{mh}+\frac{h^{r-2}}m
+\frac{q^2h}m+\frac{h^{2r-3}}m\right\}\\
&\le C\left\{\frac q{mh}+\frac{h^{r-2}}m\right\}. \end{aligned} \tag{G29}$$

The last step uses $q\le1$, $h\le1$, and $r\ge2$. This is the same heterogeneous error structure as in the calibrated case, now with all regular rates estimated from the same observations.

*Entropy risk.* Lemma U1 with $\eta=\rho,s=mh,n=m/h^{r-2}$ controls the logarithmic rare-rate error by

$$C\log\left(1+\frac{h^{(r-2)/2}}{\rho\sqrt m}
+\frac1{\sqrt{\rho mh}}\right). \tag{G30}$$

For supported regular edges, the rate and logarithm errors are at most a constant times $\min\{1,(mh)^{-1/2}\}$ because both true and estimated rates are in $[a_*,1]$. Insert all estimates into the stationary-flow entropy formula using the known $\pi$. It is a scalar plug-in estimator; no assertion is made that its fitted rate matrix has stationary law $\pi$. Product decomposition as in U3 shows that the only additional singular coefficient term is bounded by
$C\min\{1,(mh)^{-1/2}\}\log(1+1/\rho)$, plus the rare coefficient error times the same logarithm. The rare absolute error is at most
$C\{\min(1,(mh)^{-1/2})+\min(1,h^{(r-2)/2}/\sqrt m)\}$
by (G29). The inequalities in U3.5, or the concavity inequality
$u\log(1+1/\rho)\le2\log(1+u/\sqrt\rho)$ for $0\le u\le1$, bound the first coefficient term by the time term in (G30). For the second use
$u\log(1+1/\rho)\le\log(1+u/\rho)$.
Thus the entire entropy error is bounded by (G30). Both estimate and truth also have magnitude at most $C\log(1+1/\rho)$.

Substituting (G24), and using $m\ge N/(2d)$, proves the upper half of (G4)--(G5). For $N< d$ the zero estimator suffices: since $1\le\alpha\le2$ and $N< d$, the count logarithm is at least a fixed multiple of $L_\rho$. This handles every positive budget without a missing row-sampling assumption. Rescaling restores $M$. $\square$

## G8. The bridge obstruction and interpretation

If the marked undirected edge is a bridge, no boundary witness of G7 can exist. Indeed, summing $\pi Q=0$ over one component after removing the bridge equates the two stationary flows across that edge. Setting one to zero would force the reverse flow to vanish, contradicting its fixed positive lower bound. This observation is a condition on the existence of the logarithmically singular stationary boundary, not a minimax theorem for a different reversible class.

For every nonbridge marked edge, the shortest alternative path length is the length of the shortest undirected cycle containing that edge minus one. A circulation on such a cycle plus positive symmetric flows on the remaining support constructs a stationary boundary with the required positivity; scaling sufficiently makes all exit rates less than one. Thus suitable positive regular lower bounds admit witnesses on every such fixed graph. A particular prescribed $a_*$ can still make the class empty or remove the needed slack, which is why G7 states its witness assumption explicitly.

Theorem G2 consequently identifies a topology-dependent statistical exponent in a genuinely multivariable unknown-generator problem. It requires one potentially vanishing directed rate and all other supported rates bounded away from zero. It does not classify multiple vanishing directions, arbitrary unknown graph support, hidden-state observation, or vanishing stationary masses.

# Finite diagnostics and verification scope

The accompanying reproducibility package evaluates finite parameter grids, exact symbolic identities, likelihood comparisons, estimator diagnostics, and graph-specific examples. These calculations provide implementation and consistency checks. They are not exhaustive searches over generators, certified numerical minimax optimization, interval proofs of continuous inequalities, or physical experiments. The all-parameter statements above rest on their mathematical proofs. Constants in the rate statements are not numerically optimized. The package records the actual checks and software versions separately; none of the statistical conclusions is inferred solely from a plotted fit or a finite test grid.

# References

**[1]** Y. Bu, S. Zou, Y. Liang, V. V. Veeravalli. Estimation of KL Divergence: Optimal Minimax Rate. *IEEE Transactions on Information Theory* **64**(4), 2648–2674 (2018). [DOI: 10.1109/TIT.2018.2805844](https://doi.org/10.1109/TIT.2018.2805844).

**[2]** Jann van der Meer, Benjamin Ertel, Udo Seifert. Thermodynamic Inference in Partially Accessible Markov Networks: A Unifying Perspective from Transition-Based Waiting Time Distributions. *Physical Review X* **12**, 031025 (2022). [DOI: 10.1103/PhysRevX.12.031025](https://doi.org/10.1103/PhysRevX.12.031025).

**[3]** Andreas Dechant, Shin-ichi Sasa. Improving Thermodynamic Bounds Using Correlations. *Physical Review X* **11**, 041061 (2021). [DOI: 10.1103/PhysRevX.11.041061](https://doi.org/10.1103/PhysRevX.11.041061).

**[4]** Pedro E. Harunari, Annwesha Dutta, Matteo Polettini, Édgar Roldán. What to Learn from a Few Visible Transitions’ Statistics?. *Physical Review X* **12**, 041026 (2022). [DOI: 10.1103/PhysRevX.12.041026](https://doi.org/10.1103/PhysRevX.12.041026).

**[5]** Jonas H. Fritz, Benjamin Ertel, Udo Seifert. Entropy estimation for partially accessible Markov networks based on imperfect observations: Role of finite resolution and finite statistics. *Physical Review E* **111**, 044106 (2025). [DOI: 10.1103/PhysRevE.111.044106](https://doi.org/10.1103/PhysRevE.111.044106).

**[6]** Marco Baiesi, Tomohiro Nishiyama, Gianmaria Falasco. Effective estimation of entropy production with lacking data. *Communications Physics* **7**, 264 (2024). [DOI: 10.1038/s42005-024-01742-2](https://doi.org/10.1038/s42005-024-01742-2).

**[7]** Mogens Bladt, Michael Sørensen. Statistical inference for discretely observed Markov jump processes. *Journal of the Royal Statistical Society Series B* **67**(3), 395–410 (2005). [DOI: 10.1111/j.1467-9868.2005.00508.x](https://doi.org/10.1111/j.1467-9868.2005.00508.x).

**[8]** Malena T. Bauer, Udo Seifert, Jann van der Meer. Stroboscopic measurements in Markov networks: Exact generator reconstruction vs. thermodynamic inference. *Journal of Physics A: Mathematical and Theoretical* (2025). [DOI: 10.1088/1751-8121/adbc52](https://doi.org/10.1088/1751-8121/adbc52).

**[9]** Alexander M. Maier, Udo Seifert, Jann van der Meer. From observed transitions to hidden paths in Markov networks. *Physical Review Research* **7**, 033067 (2025). [DOI: 10.1103/p4k1-1dvb](https://doi.org/10.1103/p4k1-1dvb).

**[10]** John W. Biddle. A method for calculating entropy production without knowing transition rates or dwell times. *Physica A: Statistical Mechanics and its Applications* **700**, 131934 (2026). [DOI: 10.1016/j.physa.2026.131934](https://doi.org/10.1016/j.physa.2026.131934).

**[11]** Kacper Prech, Gabriel T. Landi, Florian Meier, Nuriya Nurgalieva, Patrick P. Potts, Ralph Silva, Mark T. Mitchison. Optimal Time Estimation and the Clock Uncertainty Relation for Stochastic Processes. *Physical Review X* **15**, 031068 (2025). [DOI: 10.1103/rpls-mp8z](https://doi.org/10.1103/rpls-mp8z).

**[12]** Xin Li, Anatoly B. Kolomeisky. Mechanisms and topology determination of complex chemical and biological network systems from first-passage theoretical approach. *The Journal of Chemical Physics* **139**, 144106 (2013). [DOI: 10.1063/1.4824392](https://doi.org/10.1063/1.4824392).

**[13]** Miguel Aguilera, Sosuke Ito, Artemy Kolchinsky. Inferring Entropy Production in Many-Body Systems Using Nonequilibrium Maximum Entropy. *Physical Review Letters* **136**, 077101 (2026). [DOI: 10.1103/xgkj-dxzh](https://doi.org/10.1103/xgkj-dxzh).

**[14]** Daniel ben-Avraham, Sven Dorosz, Michel Pleimling. Entropy production in nonequilibrium steady states: A different approach and an exactly solvable canonical model. *Physical Review E* **84**, 011115 (2011). [DOI: 10.1103/PhysRevE.84.011115](https://doi.org/10.1103/PhysRevE.84.011115).

**[15]** Guilherme Fiusa, Jann van der Meer, Tan Van Vu, Vivek Wadhia, Natalia Ares, Gabriel T. Landi, Pedro E. Harunari. Thermodynamic inference from excursions into hidden states: theory and quantum-dot experiment. Preprint (2026). [arXiv:2611.37763v1](https://arxiv.org/abs/2611.37763v1).

**[16]** Hasegawa. Statistical Decision Theory in Thermodynamics. Preprint (2026). [arXiv:2610.26617v1](https://arxiv.org/abs/2610.26617v1).
