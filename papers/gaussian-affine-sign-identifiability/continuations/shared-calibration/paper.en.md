# Shared calibration for comparison experiments and unbiased inference with noisy responses


## Abstract

We study acquisition of a retained vector in a radius-R Euclidean ball of dimension d>=2 using adaptive affine comparisons with unit normals. Every physical response path has a hard bound B on the sum of absolute normalized thresholds. The exact experiment-conversion and Gaussian acquisition statements below assume 0< B<=R. Exact real command precision, computation and input-independent real randomness are uncharged. We establish a general conversion theorem for finite comparison experiments: any causal M-query protocol whose nonzero-threshold margins satisfy a conditional anti-concentration bound L/R can be reproduced exactly, including its disclosed random seed and adaptive transcript, at expected cost O(d+M+log(R/B)+log^+ L) and physical offset cost at most 4B/63. Homogeneous nodes require no anti-concentration assumption. A one-query random-threshold experiment already requires a logarithmic budget penalty, and its retained-dither experiment cannot in general be obtained by postprocessing a Gaussian output.

For Gaussian smoothing, we give a direct pointwise exact simulator with a geometric refinement tail. In the high-resolution range s<=R/(64 sqrt(d)), its optimal worst-input expected comparison count is Theta(d[1+log(R/(s sqrt(d)))]+log(R/B)). This is a restricted source-acquisition result; exact Gaussian quantization and source-observing channel simulation are established antecedents.

A second conversion theorem handles known independent binary response errors. It evaluates arbitrary finite adaptive comparison trees with exactly the original mean by a signed inverse-channel correction, with an explicit second-moment bound that separates true-path utility from all-leaf magnitude. Finite majority amplification controls variance; it is not treated as exact bit recovery. Combined with a uniformly bounded-leaf shared-calibration encoder, this yields unbiased mean and unknown-mean covariance estimates for every ball-supported Borel law, with covariance risk at most 588 R^4/n, a finite query cap independent of n, and a hard pathwise offset budget. For the noisy construction let B0=min(B,R), so arbitrary B>0 is allowed. At fixed nonzero error probability, the cap is O([d+log(R/B0)] log{d[d+log(R/B0)]}). The noisy query cap is not claimed optimal. Support, likelihood-ratio and stopped-KL obstructions explain why these signed moment guarantees do not themselves provide an exact positive noisy Gaussian simulator.

## Organization and scope

Part A states the common experiment-conversion theorem and its precise conditional margin assumption. Part B gives the sharp Gaussian acquisition law and necessary noisy-channel boundaries. Part C supplies the constructive signed-tree and noisy statistical results. The supplement gives the established finite-depth Gaussian-scale and bounded-covariance theorems, with their complete assumptions and proofs; these are separate from the new contributions in Parts A--C.

The simulation kernels and conditional unbiased-encoding identities are pointwise in the held input before integration over a data law. Distribution-specific information and risk statements retain their separately stated hypotheses. Additional physical transcripts can contain information beyond the specified target output. The exact-real acquisition model does not measure digital command length, computation time, physical energy, or robustness to angular command errors. Constructive results assume a positive budget; zero-budget obstructions are stated separately. Section numbering and auxiliary notation are local to each part, while equation and theorem prefixes identify cross-references. In particular, the supplement's Gaussian scale parameter sigma differs from the smoothing standard deviation s in Part B.

# Part A. Universal transfer of smoothed affine-comparison experiments

## 1. Statement and exact access model

Let $d\ge2$, $R>0$, $0< B\le R$, and let a retained unknown input $x$ belong to the closed Euclidean ball $\mathcal B_R$. The available physical oracle returns

$$
\mathbf1\{A^Tx\le b\},\qquad \|A\|_2=1.
$$

Its response is exact. The cost consists of the number of calls and the sum of absolute **normalized** thresholds. The compiler must have $\sum |b|\le B$ on every finite or infinite path, including impossible bit histories. Exact real commands, independent real randomness, and operations on known quantities have no charge. No coordinate, norm, or other analog function of the unknown input is available.

The original protocol, denoted $\mathsf P$, is a causal randomized protocol using at most $M\ge1$ affine comparisons. Its commands satisfy

$$
\|a_t\|_2=1,\qquad |\theta_t|\le R,
\qquad V_t=\mathbf1\{a_t^Tx\le\theta_t\}.
\tag{UC1}
$$

It has no constraint on the sum of its thresholds. Its current command may depend on all prior original commands, returned bits and revealed random choices. It may use a fresh random dither in choosing the current command. The target includes the joint law of the original random seed, all original commands, all returned bits, its original stopping index and its final decision. It does not include the compiler's extra physical transcript.

Original zero-offset commands are allowed without any smoothing assumption: they will be issued directly. Here is the precise condition for all other commands. For every fixed $x$, let $\mathcal F_{t-1}$ describe the original execution immediately before the fresh randomness for comparison $t$ is revealed. If the protocol has already stopped, this slot is inactive. Whether a slot is active is $\mathcal F_{t-1}$-measurable. On an active slot, define the original margin

$$
\Delta_t=a_t^Tx-\theta_t
$$

and assume that its conditional subprobability law restricted to $\theta_t\ne0$ has a Lebesgue density bounded by $L/R$, for a known constant $L>0$, conditional on $\mathcal F_{t-1}$. All conditional statements are under the fixed-input law. The weaker near-zero condition

$$
\Pr_x\{t\text{ active},\ \theta_t\ne0,\ |\Delta_t|\le u\mid\mathcal F_{t-1}\}
\le\mathbf1_{\{t\text{ active}\}}\min\{1,2Lu/R\}
\quad(u>0)
\tag{UC2}
$$

is sufficient for everything below. In particular, arbitrary atoms in the margin at an original homogeneous node are permitted. The restriction is a subprobability law; it does not require conditioning on the event $\theta_t\ne0$ and dividing by that event's probability. A fresh independent threshold dither with density at most $L/R$, added to a past-measurable threshold and with $a_t$ selected before that dither, implies this condition, provided $|\theta_t|\le R$. Mere continuity of an unspecified random seed does not imply (UC2).

In particular, we do **not** condition (UC2) on the already revealed current threshold. Conditional on that threshold and the fixed input, the margin is deterministic. Later in the proof we apply (UC2) before its revelation and integrate; the adaptive retries do not require a posterior density bound.

Write

$$
\Lambda=\max\{1,L\},\qquad
q_* = \left\lceil\log_2\frac{64\Lambda R}{B}\right\rceil,
\qquad k_M=\lceil\log_2(8M)\rceil.
\tag{UC3}
$$

**Theorem UC1 (universal exact compiler).** There is an explicit compiler which, for every fixed $x\in\mathcal B_R$, terminates almost surely, reproduces the entire target experiment above exactly, and obeys the following bounds. Its total physical offset cost on every path is at most $4B/63$, and its physical comparison count $N$ satisfies

$$
\sup_{x\in\mathcal B_R}\mathbb E_xN
\le 2d-1+q_*+11M+2k_M+2.
\tag{UC4}
$$

Consequently,

$$
\sup_x\mathbb E_xN
=O\!\left(d+M+\log_2(R/B)+\log_2^+ L\right).
\tag{UC5}
$$

The constants are independent of the original protocol, its adaptation rule and its final decision space. No independence between the margins at different original steps is required. If $M=0$, the original output can simply be generated without querying the input.

The theorem compares two protocols with the same affine-comparison input access. It compiles an arbitrary member of a stated class, and its budget penalty is an additive calibration term. It is not an assertion that every member of the class individually needs this many queries.

## 2. One persistent homogeneous reference

First use $d$ zero-threshold comparisons to select $\sigma_i\in\{-1,1\}$ with $\sigma_i x_i=|x_i|$. At a zero coordinate take $\sigma_i=-1$. A tournament of $d-1$ homogeneous comparisons selects $j$ maximizing $|x_j|$, with deterministic ties. Its comparisons have normals proportional to $\sigma_i e_i-\sigma_j e_j$, with distinct indices. Fix any $\ell\ne j$.

For nonzero input only, let $m_x=|x_j|>0$ and $\rho=x_\ell/m_x\in[-1,1]$ be proof variables. A homogeneous query with normal proportional to

$$
e_\ell-c\sigma_j e_j
$$

returns $\mathbf1\{\rho\le c\}$. Bisection in the closed interval $[-1,1]$, keeping the appropriate closed endpoint at a comparison tie, produces after $q$ queries a midpoint $\alpha_q$ such that

$$
|\alpha_q|\le1,\qquad
v_q=e_\ell-\alpha_q\sigma_j e_j,
\qquad 1\le\|v_q\|_2\le\sqrt2,
\qquad |v_q^Tx|\le R2^{-q}.
\tag{UC6}
$$

All these queries have threshold zero. The construction is defined at $x=0$ without evaluating $\rho$ or dividing by $m_x$; every homogeneous bit then follows the fixed tie rule, and the residual in (UC6) is zero directly.

Only one bisection state is maintained. When a later operation requests a finer precision $q'$, extend that state to $\max\{q,q'\}$. There is no new tournament or fresh bisection for the next original comparison. The total number of reference queries equals the largest precision ever requested.

The norm bounds in (UC6) hold on every binary history, even if it cannot arise from an actual input. Only the residual estimate needs consistency with a real input. This distinction will permit the all-path budget guarantee.

## 3. A certified simulation of one original bit

Suppose the original protocol has requested its $t$-th comparison, with the concrete known command $(a_t,\theta_t)$. If $\theta_t=0$, issue that original unit-normal command directly, return its exact bit including any equality, and proceed to the next original step. This costs one query and zero offset. For a command with $\theta_t\ne0$, use attempts $r=0,1,2,\ldots$ and set

$$
\lambda_{t,r}=\frac{B}{64R}\,2^{-(t+r)},\qquad
\delta_r=\frac R\Lambda\,2^{-r},\qquad
q(t,r)=q_*+t+2r.
\tag{UC7}
$$

Extend the persistent homogeneous reference to precision at least $q(t,r)$, and use the resulting $v$. Its residual obeys

$$
|v^Tx|\le R2^{-q(t,r)}
\le\frac{B}{64\Lambda}\,2^{-(t+2r)}
=\lambda_{t,r}\delta_r.
\tag{UC8}
$$

The following two physical queries have a common unit normal:

$$
A_{t,r}=\frac{v+\lambda_{t,r}a_t}{\|v+\lambda_{t,r}a_t\|_2},
\qquad
b^-_{t,r}=\frac{\lambda_{t,r}(\theta_t-\delta_r)}
{\|v+\lambda_{t,r}a_t\|_2},
\qquad
b^+_{t,r}=\frac{\lambda_{t,r}(\theta_t+\delta_r)}
{\|v+\lambda_{t,r}a_t\|_2}.
\tag{UC9}
$$

The denominator is nonzero: $\|v+\lambda a_t\|\ge1-\lambda$, and every $\lambda_{t,r}\le1/64$. Let the returned pair be $(W^-,W^+)$. The following rule is measurable from known quantities and returned bits:

| Returned pair | Action |
| --- | --- |
| $(1,1)$ | Return original bit $V_t=1$ |
| $(0,0)$ | Return original bit $V_t=0$ |
| $(0,1)$ | Increase $r$ and retry the same original command |
| $(1,0)$ | Abort, as this is an impossible physical comparison history |

To prove correctness, abbreviate $\lambda=\lambda_{t,r}$, $\delta=\delta_r$, $\Delta=\Delta_t$ and $e=v^Tx$. The queried inequalities are exactly

$$
e+\lambda\Delta\le-\lambda\delta,
\qquad e+\lambda\Delta\le\lambda\delta.
\tag{UC10}
$$

If the first holds, then $\lambda\Delta\le-\lambda\delta-e\le0$, so the original non-strict comparison is true. If the second fails, then $\lambda\Delta>\lambda\delta-e\ge0$, so the original comparison is false. This handles equality at either physical threshold with the oracle's stated non-strict convention.

If the pair is ambiguous, then $-\lambda\delta< e+\lambda\Delta\le\lambda\delta$, so

$$
|\Delta_t|\le2\delta_r.
\tag{UC11}
$$

For every fixed nonzero margin, the right side eventually becomes smaller than its absolute value. Thus the retry loop terminates and returns exactly the original bit. There is no probabilistic possibility of returning the wrong bit. At a zero original margin the loop might fail to terminate; (UC2) makes that event null for each fixed input.

The compiler never evaluates $\Delta_t$ or $e$. They appear only in the proof. In particular, it does not resample the current dither on a retry; doing so would change the joint target experiment.

## 4. Hard budget on every path

The initialization, all precision extensions and all homogeneous bypasses have zero threshold cost. In every attempt, including those along an impossible history, $\|v\|\ge1$, $|\theta_t|\le R$, and $0<\delta_r\le R$. Therefore

$$
\begin{aligned}
|b^-_{t,r}|+|b^+_{t,r}|
&=\frac{\lambda_{t,r}
(|\theta_t-\delta_r|+|\theta_t+\delta_r|)}
{\|v+\lambda_{t,r}a_t\|_2}\\
&=\frac{2\lambda_{t,r}\max\{|\theta_t|,\delta_r\}}
{\|v+\lambda_{t,r}a_t\|_2}\\
&\le\frac{128}{63}\lambda_{t,r}R.
\end{aligned}
\tag{UC12}
$$

The exact absolute-value identity is why the two certification thresholds cost only $2R\lambda$ before normalization. Summing the entire rectangular array of possible attempts, which bounds every actual path,

$$
\begin{aligned}
\sum |b|
&\le\frac{128R}{63}\frac{B}{64R}
\sum_{t=1}^{M}2^{-t}\sum_{r=0}^{\infty}2^{-r}\\
&=\frac{4B}{63}(1-2^{-M})
\le\frac{4B}{63}< B.
\end{aligned}
\tag{UC13}
$$

This bound applies to an indefinitely unresolved comparison as well. It does not rely on expected spending, almost-sure termination, independence of retries, or consistency of all the returned bits.

For complete definition on histories outside the original protocol's genuine domain, the compiler checks that the requested original command has unit norm, $|\theta_t|\le R$, and index at most $M$. If any check fails, it aborts before issuing a physical query. It also aborts at the impossible pair $(1,0)$. No such abort is reached on a real execution of a protocol satisfying the hypotheses. Every returned reference midpoint stays in $[-1,1]$, even on impossible homogeneous histories, so the denominator bound remains valid there.

## 5. Conditional smoothing, termination and expected count

Fix $x$ and couple the original and compiled executions using exactly the same original random choices. Conceptually construct the original truth path first. On its active nonzero-offset steps, define $r_t$ to be the index of the terminating certification attempt, equivalently the number of ambiguous attempts preceding it. Set $r_t=0$ for an inactive slot or a directly issued homogeneous step.

By (UC2), every active nonzero-offset command has nonzero margin almost surely: let $u\downarrow0$. A finite union over $t\le M$ removes a null event. On the remaining original seed realizations, induction in $t$ shows that the compiler reaches the same original history, queries the same original command, terminates at that step by (UC11) or the homogeneous bypass, and returns its original bit. The compiler and original protocol therefore have the same stopping index and final decision. This induction establishes exactness before the complexity estimate; it avoids assuming that an erroneous simulated history has the original conditional margin distribution. The removed null set may depend on the fixed input; a common full-probability seed set simultaneously valid for all inputs is not asserted.

For integer $r\ge1$, reaching attempt $r$ entails ambiguity at attempt $r-1$. Consequently,

$$
\{r_t\ge r\}\subseteq
\{t\text{ active},\ \theta_t\ne0,\ |\Delta_t|\le 2\delta_{r-1}\}
=\{t\text{ active},\ \theta_t\ne0,\ |\Delta_t|\le (4R/\Lambda)2^{-r}\}.
\tag{UC14}
$$

Take probability before the current dither is drawn, using (UC2), and then integrate over the original past. This gives

$$
\Pr_x(r_t\ge r)
\le\min\{1,8(L/\Lambda)2^{-r}\}
\le\min\{1,8\,2^{-r}\}.
\tag{UC15}
$$

Any extra reference bits seen by the compiler do not invalidate this event inclusion. They may determine how many additional homogeneous bits are needed, but the ambiguity implication holds for every allowed current reference. We never condition the margin bound on the already known current command or on retry outcomes.

Summing the integer tail,

$$
\mathbb E_x r_t
\le\sum_{r=1}^\infty\min\{1,8\,2^{-r}\}
=3+\sum_{r=4}^\infty8\,2^{-r}=4.
\tag{UC16}
$$

Let $r_{\max}=\max_{1\le t\le M}r_t$. No stepwise independence is needed for the union bound

$$
\Pr_x(r_{\max}\ge r)\le\min\{1,8M2^{-r}\},
\qquad
\mathbb E_x r_{\max}\le k_M+1.
\tag{UC17}
$$

Indeed, sum the bound one through $k_M$, then bound the remaining geometric tail by $8M2^{-k_M}\le1$.

The compiler uses $2d-1$ initialization queries. Persistent ratio bisection uses at most

$$
\max_{t\le M}(q_*+t+2r_t)\le q_*+M+2r_{\max}
$$

queries in total. Certification uses two queries per attempt, while a bypass uses one query and has $r_t=0$. Both are bounded by $2(1+r_t)$ on an active slot, hence their total is at most $2M+2\sum_t r_t$. It follows pathwise on terminating executions that

$$
N\le2d-1+q_*+3M+2\sum_{t=1}^{M}r_t+2r_{\max}.
\tag{UC18}
$$

Combining (UC16)--(UC18) proves the explicit expectation (UC4). Since $q_*\le7+\log_2(R/B)+\log_2\Lambda$ and $k_M=O(M)$ for $M\ge1$, it also proves (UC5).

The logarithmic dependence on $L$ is paid only through the initial shared precision. Starting every original step at scale $R$, rather than $R/\Lambda$, would instead give the weaker $M\log L$ retry estimate. Similarly, restarting the reference at each original step would unnecessarily multiply the budget-calibration term by $M$.

The seed can be realized as a single complete random object for the coupling and joint-law assertion. That does not change the filtration used for the anti-concentration proof: future fresh dithers are not conditioned on before their scheduled revelation. All physical queries are deterministic functions of this original seed and observed oracle bits; no new input-dependent randomness is introduced.

## 6. Exact experiment and decision transfer

Let $S$ be the complete original random seed, $T\le M$ its original stopping index, and let its output be any measurable randomized decision

$$
D=F(S,T,(a_t,\theta_t,V_t)_{t\le T}).
$$

Additional final randomness may be included in $S$. The preceding coupling proves, for each fixed input,

$$
\mathcal L_x\big(S,T,(a_t,\theta_t,V_t)_{t\le T},D\big)_{
\mathrm{compiled}}
=\mathcal L_x\big(S,T,(a_t,\theta_t,V_t)_{t\le T},D\big)_{
\mathrm{original}}.
\tag{UC19}
$$

This is stronger than matching each returned bit marginal separately. It preserves the adaptations and the correlation with disclosed dithers. Integrating over any Borel input law on the ball preserves (UC19). For several retained inputs, this transfer applies only to a finite collection of calls, each with its own bounded original horizon and each satisfying the hypotheses of Theorem UC1 for that held input, conditional on the history supplied to the call. The calls must retain the original protocol's coupling of seeds and decisions. Sequential composition of these pointwise conditional identities preserves that specified joint experiment. For independently repeated protocols, expectations add and each held input keeps its own budget. No unrestricted transfer claim for cross-sample adaptive protocols is made without these per-call hypotheses.

All measurable tests, nonlinear estimators, randomized decisions and nonnegative loss risks based on the target experiment transfer exactly. These implications of equality in law are standard; the new content is the access conversion with (UC4) and (UC13). The additional physical transcript may reveal more information. No privacy claim or reverse experiment comparison is obtained by discarding it from the target.

## 7. A one-comparison instance requiring logarithmic budget overhead

The logarithmic budget term cannot be removed uniformly from this class, already for $d=2$, $M=1$ and fixed $L=4$. This is an existence statement, not a lower bound for every original protocol.

Let the original command have normal $a=e_1$, draw

$$
\theta\sim\operatorname{Unif}[R/4,R/2],
\qquad V=\mathbf1\{x_1\le\theta\},
\tag{UC20}
$$

and output just $V$, or additionally disclose $\theta$. For every input the margin has density $4/R$, and the original comparison count is one.

Let $U$ be uniform on the unit circle. Under $P_0$, take $X=(R/4)U$; under $P_1$, take $X=(3R/4)U$. Under $P_0$, $V=1$ almost surely. Under $P_1$, the event $U_1>2/3$ ensures $X_1>R/2\ge\theta$, hence $V=0$. Its probability is

$$
\Pr(U_1>2/3)=\frac{\arccos(2/3)}\pi>\frac14,
$$

because $2/3<\cos(\pi/4)$. Thus the two required output laws have total variation at least $1/4$.

Consider any exact simulator of (UC20) with the same hard physical offset budget, and put $Q=\sup_x\mathbb E_xN$. If $Q=\infty$, the lower bound below is automatic. If $Q<\infty$, its positive output separation implies $Q>0$. Suppose first that $B\le R/16$.

For a depth-$K$ binary comparison tree, couple the same public seed and the same circle direction under the two radii. Before the first different bit, a common command $(A,b)$ can distinguish the inputs only if $A^TU$ lies between $4b/R$ and $4b/(3R)$. This is an interval of length at most $3|b|/R$ inside $[-1/4,1/4]$. The circular projection density there is $1/(\pi\sqrt{1-z^2})<1$, and in particular at most $\sqrt2$.

For any binary tree of depth $K\ge1$ with path budget $B$, the sum of all installed node costs is at most $2^{K-1}B$. Induction proves this: a root cost $c$ leaves each subtree budget $B-c$, so the total is at most $c+2^{K-1}(B-c)\le2^{K-1}B$. Union bounding over the possible first-divergence nodes, and then averaging the independent seed, gives the convenient weaker bound

$$
\operatorname{TV}(P_0^{\text{truncated transcript}},
P_1^{\text{truncated transcript}})
\le2\sqrt2\,2^K B/R.
\tag{UC21}
$$

Set $K=\lceil16Q\rceil$, truncate the original simulator at that depth, and output a dummy value if it has not stopped. Each input law has noncompletion probability at most $Q/K\le1/16$. Output total variation cannot exceed that of the truncated transcript, so

$$
\frac14\le2\sqrt2\,2^K B/R+\frac18.
$$

Rearranging and using $K\le16Q+1$,

$$
\boxed{\quad Q\ge
\frac{\log_2(R/B)-11/2}{16},
\qquad 0< B\le R/16.\quad}
\tag{UC22}
$$

Together with (UC4) for $d=2,M=1,L=4$, this shows that the additive budget overhead is of logarithmic order on at least one fixed original experiment as $B/R\downarrow0$. The lower bound does not rely on an infinite target alphabet or a Gaussian channel.

At $B=0$, every physical comparison is homogeneous. Inputs $x$ and $cx$, $c>0$, have identical physical transcripts under the same seed, including stopping, so the output law must be equal. For the original experiment (UC20), the inputs $x=(R/4)e_1$ and $x'=(3R/4)e_1$ have respectively deterministic output one and zero. Consequently that experiment has no zero-budget simulator. The positive-budget theorem cannot be continued to zero budget by substituting $B=0$ into its calibration formula.

Some original protocols are already homogeneous or independent of the input, and need no budget-calibration overhead. No contrary universal per-instance assertion is intended.

## 8. Scope beyond Gaussian outputs

The compiler is not obtained merely by applying a decision rule to a Gaussian-smoothed output. For example, fix a unit normal $a$, draw $\theta$ uniformly on $[-R,R]$, and retain the pair

$$
(\theta,\mathbf1\{a^Tx\le\theta\}).
\tag{UC23}
$$

It is a one-comparison member of the class with $L=1/2$. For two inputs with $a^Tx< a^Tx'$, the event $\{a^Tx<\theta< a^Tx', V=1\}$ has positive probability at $x$ and zero probability at $x'$. Hence the two joint target laws need not be mutually absolutely continuous. In contrast, positive-variance Gaussian translates are mutually absolutely continuous, and any common input-blind output kernel preserves that property. A Gaussian output alone, followed by such a kernel, therefore cannot reproduce this retained-dither experiment. This establishes a precise distinction between the Gaussian output theorem and the present joint-experiment guarantee; it is not a claim that their geometric proof components are unrelated.

The proof combines the near-tangent homogeneous reference with a two-sided certificate for each requested affine comparison. A summable schedule allocates cost across the original query index and the retry index, while the shared reference incurs only the maximum requested precision. The target class and its comparison with a protocol using unrestricted thresholds are explicit.

Concrete non-Gaussian examples include fresh uniformly dithered comparison trees. At step $t$, choose a normal and a center $c_t$ from the original past, then set $\theta_t=c_t+W_t$, with $W_t$ independent uniform on $[-w,w]$, $|c_t|+w\le R$. This gives $L=R/(2w)$. Any finite adaptive classification tree, nonlinear Boolean aggregation, or measurable estimator based on those original bits and dithers is transferred jointly by one invocation of Theorem UC1. The original decision may have an arbitrary discrete or continuous range; its nonlinearity is irrelevant to the proof.

The theorem does not automatically cover every classical exact quantizer or channel simulator. Reusing a single dither across adaptive queries may violate the stated conditional anti-concentration bound. Unbounded original thresholds, an unbounded original query horizon, analog source-dependent commands, or a positive-probability zero margin at a nonzero offset also require separate arguments. A claim of applying the theorem to a named method must verify its actual comparison implementation and (UC2), not merely its desired output law.

In particular, deterministic nonzero-threshold programs with atoms at a decision boundary are outside the stated finite-expectation guarantee; homogeneous boundary atoms are handled by direct queries. A finite cap on compiler retries gives an approximation rather than (UC19). Exact normal precision remains essential to the specified physical interface, and neither arithmetic bit complexity nor robustness under response noise is included in (UC4).

## 9. Relation to prior work

Adaptive affine thresholds and scale recovery are established in one-bit sensing. Kamilov, Bourquard, Amini and Unser describe adaptive threshold selection from preceding measurements; Knudson, Saab and Ward study recovery of norm and signal from affine one-bit measurements; Baraniuk, Foucart, Needell, Plan and Wootters develop adaptive thresholds with exponentially decreasing reconstruction error [KBAU, KSW, BFNPW]. These are directly relevant antecedents for adaptive comparison access. The comparison here is limited to their stated models and objectives; it does not assert a theorem-by-theorem equivalence of the results.

Certified evaluation with increasing precision is also a classical method. Shewchuk's adaptive geometric predicates and Devillers--Preparata's analysis of arithmetic filters provide clear antecedents [S97, DP99]. Refining an error enclosure to certify a sign, and using anti-concentration to control expected refinement, are established techniques. Here they are combined with exact-normal comparison access and a summable normalized-offset budget shared across an arbitrary finite original protocol.

Exact Gaussian and other continuous-noise quantization is also established [AT20, LL25]. Those results observe the source at the encoder and primarily measure communication or quantizer performance. The present compiler assumes only comparison access and transfers the original comparison experiment itself, subject to (UC2). It does not improve a source-observing communication theorem under the same assumptions.

The comparison is with the specific access models and guarantees identified above. No exhaustive priority claim is made.

### Primary references and relevant sections

- **[KBAU]** Ulugbek S. Kamilov, Aurelien Bourquard, Arash Amini and Michael Unser, *One-Bit Measurements with Adaptive Thresholds*. Author manuscript, abstract and introduction/model: https://bigwww.epfl.ch/amini/Papers/OneBit.pdf .
- **[KSW]** Karin Knudson, Rayan Saab and Rachel Ward, *One-bit compressive sensing with norm estimation*, arXiv:1404.6853v3, 2016. Abstract and stated affine observation model: https://arxiv.org/abs/1404.6853 .
- **[BFNPW]** Richard Baraniuk, Simon Foucart, Deanna Needell, Yaniv Plan and Mary Wootters, *Exponential decay of reconstruction error from binary measurements of sparse signals*, arXiv:1407.8246, 2014. Abstract and stated adaptive-threshold objective: https://arxiv.org/abs/1407.8246 .
- **[S97]** Jonathan Richard Shewchuk, *Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates*, Discrete & Computational Geometry 18(3), 1997. Author's description of the certification/adaptive-accuracy technique and publication record: https://people.eecs.berkeley.edu/~jrs/jrspapers.html , section “Geometric Robustness.”
- **[DP99]** Olivier Devillers and Franco P. Preparata, *Further Results on Arithmetic Filters for Geometric Predicates*, Computational Geometry: Theory and Applications 13, 141--148, 1999. Author abstract describing certificates and statistical filter efficiency: https://arxiv.org/abs/cs/9907028 .
- **[AT20]** Eirikur Agustsson and Lucas Theis, *Universally Quantized Neural Compression*, NeurIPS 2020. Appendix C, especially scalar random scaling in equations (5)--(6), in the original supplement: https://proceedings.neurips.cc/paper/2020/file/92049debbe566ca5782a3045cf300a3c-Supplemental.pdf .
- **[LL25]** Chih Wei Ling and Cheuk Ting Li, *Rejection-Sampled Universal Quantization for Smaller Quantization Errors*, arXiv:2402.03030v2, 2025. Abstract and introduction on arbitrary continuous error laws and one-shot communication: https://arxiv.org/html/2402.03030v2 .

## 10. Query and budget accounting

The bound (UC4) follows from the following accounting, which keeps the dependence on $L$ and $\log(R/B)$ explicit:

$$
\begin{array}{rcl}
\text{initialization}&=&2d-1,\\
\text{total reference precision}&\le&q_*+M+2r_{\max},\\
\text{certification and bypass calls}&\le&2M+2\sum_t r_t,\\
\mathbb E r_t&\le&4,\\
\mathbb E r_{\max}&\le&\lceil\log_2(8M)\rceil+1,\\
\text{all-path threshold cost}&\le&4B/63.
\end{array}
$$

The only possible infinite genuine retry histories require a zero margin at a nonzero-offset original command; their probability is zero for each fixed input by the explicit smoothing hypothesis. Original homogeneous commands are issued directly and cannot create such retries. Exactness, expected count, and all-path spending therefore have distinct justifications.


# Part B. Sharp Gaussian acquisition and noisy-channel obstructions

## U1. Model, relation to prior work and main result

Fix $d\ge2$, $R>0$, $0< B\le R$ and $s>0$. A deterministic unknown vector x belongs to the closed Euclidean ball

$$
\mathcal B_R=\{x\in\mathbb R^d:\|x\|_2\le R\}.
$$

The only input-dependent observations are bits

$$
V=\mathbf1\{a^Tx\le b\},\qquad \|a\|_2=1.
$$

Commands, stopping decisions and the terminal output depend only on previous returned bits and input-independent randomness. No analog coordinate, norm, scale or extra input-dependent real message is supplied. The input can be retained between queries. Selecting exact real coefficients, evaluating known functions and using independent public real randomness are allowed without charge. The comparison count therefore is neither total digital message length nor computational runtime.

Let $N$ be the number of comparisons. The procedure must terminate almost surely at each fixed input $x$ and satisfy $\sum |b|\le B$ on every execution path, including the sum over all queries on an infinite path. The target output kernel is

$$
\mathcal L(Y\mid x)=K_x:=N_d(x,s^2I_d)\qquad(x\in\mathcal B_R).
\tag{U-0}
$$

Only this output law is specified. The controller transcript may contain additional information and is not asserted to have the privacy or sufficiency properties of the output. Let

$$
q_*(d,R,B,s)=\inf_{\Pi:\,\mathcal L_\Pi(Y\mid x)=K_x\ \forall x}
\sup_{x\in\mathcal B_R}\mathbb E_x N.
$$

**Main theorem.** There is a universal constant $C< \infty$ such that, whenever $0< s\le R/(64\sqrt d)$,

$$
\frac1{20}\left[d\left(1+\log_2\frac{R}{s\sqrt d}\right)+\log_2\frac RB\right]
\le q_*(d,R,B,s)
\le C\left[d\left(1+\log_2\frac{R}{s\sqrt d}\right)+\log_2\frac RB\right].
$$

The upper procedure actually spends at most 4B/31 and is given with explicit nonasymptotic counts below. Its sufficient bound is valid for every s>0 with the logarithm replaced by its positive part. The matching-order assertion is restricted to the displayed high-resolution regime. At B=0 the pointwise kernel (U-0) cannot be simulated on the whole ball, even if the response-bit allowance is unlimited.

Exact Gaussian channel simulation is an established target. Agustsson and Theis [AT20, Appendix C] obtain exact scalar Gaussian error by randomly scaling subtractive dithered quantization. Kobus, Theis and Gündüz [KTG24] describe this scalar antecedent while developing approximate vector constructions. Ling and Li [LL25] construct randomized vector quantizers with arbitrary continuous error laws and analyze one-shot communication in the high signal-to-noise regime. Accordingly, neither exact Gaussian error nor the transfer of decisions from equality of output experiments is claimed as a new general principle here.

The one-shot channel-simulation literature assumes that an encoder already observes its source and studies communication needed for a decoder to generate a specified conditional law. Rejection sampling, Poisson functional representation and dyadic constructions are established tools in that setting [CS24, GF24]. The present problem restricts how the encoder can acquire the source itself. Its contribution is the shared-calibration construction and matching expected comparison law under a hard pathwise sum of normalized offsets. No improvement over communication-only results under identical assumptions is asserted. The lower-envelope decomposition is related to classical minorization and multigamma coupling [MG98], and exact real sampling has established computational treatments [CE26].

Earlier comparison constructions recover scale information or estimate bounded-law means and covariances. The present target is stronger than any particular moment identity: it is equality of an entire conditional output experiment. It also has a different depth guarantee, namely finite expectation and a geometric tail in place of a common worst-path depth. The original fixed-depth moment statements remain separate results. None of random rotation, unbiased quantization, minorization, Fano's inequality, prefix entropy or stopped relative entropy is counted as a new general principle.

All logarithms in Sections U and LB are base two unless explicitly identified as natural logarithms. Section N uses natural logarithms for likelihood ratios and relative entropy. Write $\log_2^+v=\max\{0,\log_2 v\}$.

Set

$$
h=\min\{R/\sqrt d,s/8\},
\qquad
L=4d+2d\left\lceil\log_2\left(1+\frac{9R}{8h\sqrt d}\right)\right\rceil,
$$
$$
\lambda_0=\frac{B}{32RL},
\qquad
q_0=\left\lceil\log_2\frac{256LR^2}{Bh}\right\rceil.
\tag{U-1}
$$

**Theorem U1 (constructive exact simulation).** There is a procedure with the exact output law (U-0), hard offset budget at most 4B/31, and

$$
\mathbb E[N\mid x]\le
2d-1+q_0+L+\frac{2dh}{s}
+3\{\log_2^+(dh/s)+3\}.
\tag{U-2}
$$

In particular, for a numerical constant C independent of d,R,B,s,

$$
\sup_{\|x\|\le R}\mathbb E[N\mid x]
\le C\left[d\left\{1+\log_2^+\frac{R}{s\sqrt d}\right\}
+\log_2\frac RB\right].
\tag{U-3}
$$

Section LB proves the matching high-resolution lower bound. Theorem U1 uses the noiseless comparator.

## U2. Shared reference and coarse localization

Use d zero-threshold comparisons to obtain signs sigma_i in {-1,1} with sigma_i x_i=|x_i|; take sigma_i=-1 at zero. A homogeneous tournament uses d-1 additional queries to select j maximizing |x_j|, with fixed tie breaking. Choose a fixed l!=j. The tournament comparison is sigma_i x_i-sigma_j x_j<=0, whose nonzero normal can be normalized without changing its zero threshold.

For a nonzero input define M=|x_j|>0 and r=x_l/M in [-1,1], only as proof variables. A midpoint c of the current interval can be queried by

$$
\left\langle\frac{e_l-c\sigma_je_j}{\|e_l-c\sigma_je_j\|},x\right\rangle\le0.
\tag{U-ratio}
$$

This bit is exactly 1{r<=c}. The normal is always nonzero because l!=j. After q homogeneous bisections, the interval midpoint alpha satisfies |r-alpha|<=2^{-q} and |alpha|<=1. Retain this one bisection state throughout the procedure. At x=0 the ratio is not defined or evaluated by the algorithm; its fixed tie rules still produce alpha in [-1,1] and the scalar residual below equals zero directly.

After q_0 bisections define v_0=e_l-alpha_0 sigma_j e_j. For all inputs, including zero, 1<=||v_0||<=sqrt(2) and

$$
|v_0^Tx|\le R2^{-q_0}\le\frac{Bh}{256LR}
=\lambda_0h/8.
\tag{U-4}
$$

Let c_0=v_0^Tx/lambda_0 in the proof only. The observable scalar w_i=x_i+c_0 can be compared with any known a by querying normal (v_0+lambda_0 e_i)/||v_0+lambda_0 e_i|| at normalized threshold lambda_0 a/||v_0+lambda_0 e_i||. Changing the normal sign permits comparison of -w_i with a positive a.

Because |c_0|<=h/8 and sqrt(d)h<=R,

$$
\|w\|_2\le\|x\|_2+\sqrt d|c_0|\le9R/8.
\tag{U-5}
$$

Neither c_0 nor w_i is numerically exposed to the algorithm. They are proof variables describing exactly what each legal comparison observes.

### U2.1. Floating-scale scalar search

For each coordinate, first determine the sign of w_i with one zero-threshold comparison, assigning a fixed sign at zero. Let u_i=|w_i| for analysis. Compare u_i successively against h,2h,4h,... until the first successful upper threshold 2^j h. If j=0 the bracket is [0,h]. If j>=1 the bracket is [2^{j-1}h,2^j h]. Perform max(j-1,0) midpoint bisections, obtaining a closed interval of width at most h containing u_i, then restore its sign to obtain J_i containing w_i.

For u_i/h<=1 this uses two queries. For u_i/h>1, j=ceil(log_2(u_i/h)); the number is 1+(j+1)+(j-1)=2j+1, which is bounded by

$$
4+2\log_2(1+u_i/h).
\tag{U-6}
$$

Under the chosen zero convention and at every midpoint equality, retain closed interval endpoints; containment and the width bound are preserved. Since the final doubling threshold is either h or less than 2u_i, all thresholds on a genuine input have magnitude at most 9R/4, by (U-5) and h<=R.

Summing (U-6), using concavity of log and Cauchy--Schwarz,

$$
\sum_i N_i
\le4d+2d\log_2\left(1+\frac{\|w\|_1}{dh}\right)
\le4d+2d\log_2\left(1+\frac{9R}{8h\sqrt d}\right)
\le L.
\tag{U-7}
$$

For the definition on every possible bit path, impose an explicit cap of L coarse comparisons, and abort before issuing a scalar threshold greater than 3R in magnitude. On such an abort return an arbitrary output. Equations (U-5)--(U-7) prove that no actual x in the parameter ball ever reaches either abort. Their role is to make the cost claim valid even for impossible response histories.

Because lambda_0<=1/32 and the norm of v_0 is at least one, every issued normalized threshold has absolute value at most 3lambda_0 R/(1-lambda_0). Hence the coarse phase, on every path, costs at most

$$
\frac{3\lambda_0RL}{1-\lambda_0}
\le\frac{3B}{31}.
\tag{U-8}
$$

Define the first certified coordinate interval by

$$
I_{i,0}=(J_i+[-h/8,h/8])\cap[-R,R].
\tag{U-9}
$$

This interval contains x_i and has width at most 5h/4 on every genuine input. It is known from the finite transcript. If an impossible response history makes the intersection in (U-9) empty for any coordinate, abort immediately with an arbitrary output before using a midpoint, halfwidth or envelope. Containment proves that this extra abort never occurs for an actual input in the ball. It incurs no additional threshold cost.

## U3. Geometric refinement at bounded total cost

Continue the persistent ratio bisection. Let alpha_k be its midpoint after q_k total ratio comparisons and put v_k=e_l-alpha_k sigma_j e_j. At stage k>=1 set

$$
q_k=q_0+3k,
\qquad \lambda_k=\frac{B}{32dR}2^{-k},
\qquad e_k=\frac h4 4^{-k}.
\tag{U-10}
$$

Since L>=4d, (U-4) implies

$$
R2^{-q_k}\le\frac{Bh}{256LR}2^{-3k}
\le\frac{Bh}{128dR}2^{-3k}
=\lambda_ke_k.
\tag{U-11}
$$

For each coordinate still requiring refinement, let w_{i,k} be the midpoint of its current interval and issue

$$
\left\langle\frac{v_k+\lambda_ke_i}{\|v_k+\lambda_ke_i\|},x\right\rangle
\le\frac{\lambda_kw_{i,k}}{\|v_k+\lambda_ke_i\|}.
\tag{U-refine}
$$

Writing c_k=v_k^Tx/lambda_k in the proof, (U-11) gives |c_k|<=e_k, and the returned bit is exactly 1{x_i+c_k<=w_{i,k}}. If it is one, replace the upper endpoint by the minimum of its old value and w_{i,k}+e_k. If it is zero, replace the lower endpoint by the maximum of its old value and w_{i,k}-e_k. In each case the closed interval contains x_i, including comparison ties, and remains nested in its predecessor. The update is nonempty for every bit when the preceding interval is nonempty. Its width obeys W_k<=W_{k-1}/2+e_k, starting from W_0<=5h/4. Therefore

$$
W_{i,k}\le h2^{-k}\left(\frac54+\frac14\sum_{r=1}^k2^{-r}\right)
\le\frac32h2^{-k}.
\tag{U-12}
$$

All interval midpoints remain in [-R,R]. The infinite-stage normalized-threshold cost is at most

$$
\frac{32}{31}dR\sum_{k\ge1}\frac{B}{32dR}2^{-k}=B/31.
\tag{U-13}
$$

Equations (U-8) and (U-13) yield a total pathwise offset cost of at most 4B/31.

## U4. Exact Gaussian sampling from certified intervals

Let

$$
\phi_s(y)=\frac1{s\sqrt{2\pi}}\exp[-y^2/(2s^2)].
$$

For a closed interval I=[a,b] of center c and halfwidth H, define

$$
g_I(y)=\inf_{z\in I}\phi_s(y-z)
=\phi_s(|y-c|+H),
\qquad A(I)=\int_{\mathbb R}g_I(y)dy=2\Phi(-H/s).
\tag{U-14}
$$

The infimum is achieved at the endpoint farthest from y. Substituting u=|y-c|+H proves the mass formula. When I' is contained in I, g_{I'}>=g_I pointwise and A(I')>=A(I).

For coordinate i put g_{i,k}=g_{I_{i,k}}, A_{i,k}=A(I_{i,k}), and g_{i,-1}=0, A_{i,-1}=0. Since x_i belongs to every interval, g_{i,k}<=phi_s(y-x_i). By (U-12), g_{i,k} increases pointwise to phi_s(y-x_i); dominated convergence gives A_{i,k} increasing to one.

Independently for each coordinate draw U_i uniform on (0,1), and define

$$
K_i=\min\{k\ge0: U_i\le A_{i,k}\}.
\tag{U-15}
$$

At level zero the mass is already known and can be checked without any input query. At later levels the interval and its mass are known from the actual finite transcript. On K_i=k, sample Y_i from the known density

$$
\frac{g_{i,k}(y)-g_{i,k-1}(y)}{A_{i,k}-A_{i,k-1}}.
\tag{U-16}
$$

An event whose denominator vanishes has probability zero and may receive any output. The density in (U-16) is nonnegative and normalized; its CDF is the difference of two explicit Gaussian-tail integrals divided by the corresponding mass. Its usual generalized inverse, applied to an independent uniform variable, is a measurable function of known interval endpoints and independent randomness. This is an exact distributional construction under the stated real-computation model; no efficient floating-point or random-bit implementation is claimed.

For every fixed x,

$$
\Pr(K_i=k\mid x)=A_{i,k}-A_{i,k-1}.
$$

Thus for every Borel E, monotone convergence and telescoping give

$$
\Pr(Y_i\in E\mid x)
=\sum_{k\ge0}\int_E(g_{i,k}-g_{i,k-1})(y)dy
=\int_E\phi_s(y-x_i)dy.
\tag{U-17}
$$

The ideal full interval path for each coordinate is deterministic at fixed x. The pair of uniforms used for one coordinate is independent of the seeds for every other coordinate. Consequently the Y_i are conditionally independent given x. Their joint conditional distribution is exactly (U-0), despite the deterministic reference queries being shared.

The sampling operation in (U-16) is based only on known endpoints and fresh input-independent randomness. For clarity, its unnormalized scalar CDF has a closed expression. If I=[a,b], c=(a+b)/2 and h_I=(b-a)/2, then

$$
G_I(y)=\int_{-\infty}^y g_I(z)dz=
\begin{cases}
\Phi((y-b)/s),& y\le c,\\
\Phi((y-a)/s)+1-2\Phi(h_I/s),& y\ge c.
\end{cases}
\tag{U-cdf}
$$

The CDF of a positive-mass increment is (G_{I_{i,k}}-G_{I_{i,k-1}})/(A_{i,k}-A_{i,k-1}), with zero previous CDF at level zero. Its generalized inverse therefore defines the required measurable output map. Evaluation of this known one-dimensional function is part of the uncharged real computation. This exact sampling construction does not establish a finite-precision implementation.

Although a coordinate is actually stopped at K_i, its entire hypothetical interval sequence is defined by the deterministic schedule in U2--U3. At fixed x, these full sequences do not depend on any coordinate's random seed. Skipping a coordinate after it has stopped does not alter another coordinate's sequence or the persistent ratio midpoint at a later numbered stage. This justifies both the displayed stopping probabilities and the conditional independence used to obtain the product Gaussian channel.

## U5. Expected queries, tail and statistical transfer

Apply the construction of U4 to the intervals of U2--U3. The halfwidths satisfy h_{i,k}<=(3/4)h2^{-k} (and the initial halfwidth is <=5h/8). The inequality 2Phi(z)-1<=sqrt(2/pi)z for z>=0 then gives

$$
\Pr(K_i>k\mid x)\le (h/s)2^{-k}\le2^{-k}/8.
\tag{U-20}
$$

Summing directly, E K_i<=2h/s. The union bound gives P(K_max>k)<=min{1,(dh/s)2^{-k}}, where K_max=max_i K_i. For any a>0,

$$
\sum_{k\ge0}\min\{1,a2^{-k}\}\le\log_2^+a+3.
\tag{U-sum}
$$

For a<=1 the sum is 2a<=2. For a>1, split at ceil(log_2 a); the initial terms are at most one and the remaining geometric tail is at most two. Thus E K_max<=log_2^+(dh/s)+3. The count is at most 2d-1+q_0+L+sum_iK_i+3K_max. This proves (U-2). The density argument in U4 proves (U-0) exactly.

For completeness, let D=R/(s sqrt d). Then R/(h sqrt d)=max{1,8D}, so L=O(d[1+log_2^+D]). Also

$$
q_0\le1+\log_2 256+\log_2 L+\log_2(R/B)+\log_2(R/h),
$$

and log_2(R/h)=(1/2)log_2 d+log_2(max{1,8D}). Since d>=2, log d, log L, and log^+D are each bounded by a constant times d(1+log^+D). Finally 2dh/s<=d/4 and log_2^+(dh/s)<=log_2 d. These inequalities prove (U-3) with an absolute C, without hiding any dependence on the budget.

The query tail can be recorded explicitly: let k_*=max{0,ceil(log_2(dh/s))}. Then for integers u>=0,

$$
\Pr\{N>2d-1+q_0+L+(d+3)(k_*+u)\mid x\}\le2^{-u}.
\tag{U-23}
$$

The asymptotic order in (U-3) has no log n term. Independent repetition on an arbitrary sample array therefore transfers the full Gaussian-smoothed experiment exactly with a total expected comparison count equal to at most n times (U-2), while retaining B as a separate hard budget on each held sample.

For any integer k>=0, truncate after refinement level k and return a fixed fallback value for each unfinished coordinate. Couple this output with the exact procedure using the same seeds. They agree whenever every coordinate has stopped by k. Therefore

$$
\sup_{x\in\mathcal B_R}\operatorname{TV}(\mathcal L(Y^{(k)}\mid x),K_x)
\le\min\{1,(dh/s)2^{-k}\}.
\tag{U-24}
$$

The capped procedure has worst-path depth at most 2d-1+q_0+L+(d+3)k and retains the same hard budget. This is an approximation consequence of the exact random-depth construction, not an assertion that its fixed cap remains exact.

**Corollary U2 (standard decision transfer, with the acquisition cost of U1).** Let P be any Borel distribution on the input ball and X_1,...,X_n be independent with law P. Independently apply the simulator to each sample with the same known R,B,s. Conditional on the inputs, the outputs are independent with kernels K_{X_i}; consequently

$$
\mathcal L(Y_1,\ldots,Y_n)=\{P*N_d(0,s^2I_d)\}^{\otimes n}.
\tag{U-25}
$$

Every measurable randomized estimator, test or decision rule based only on these outputs has exactly its original law and risk in the Gaussian-smoothed experiment. For a nonnegative measurable loss this is equality of extended expectations; when a risk is finite its numerical value is unchanged. The simulator need not know P. Expected total comparisons are at most n times (U-2), and every held sample retains its own hard budget B. The full comparison transcript may have more information than the simulated output; no reverse simulation, equivalence of full transcripts, or differential-privacy guarantee is inferred from (U-25).


# Lower bounds for exact pointwise simulation

Set $Q=\sup_{x\in\mathcal B_R}\mathbb E_xN$. If Q is infinite every stated lower bound is automatic. All logarithms below are base two unless explicitly written as natural logarithms.

## LB1. Matching acquisition lower bound

**Theorem LB1.** If $s\le R/(64\sqrt d)$, every exact simulator in the stated model satisfies

$$\displaystyle Q\ge\frac1{20}\left\{d\left[1+\log_2\frac{R}{s\sqrt d}\right]+\log_2\frac RB\right\}.$$

The numerical constant 1/20 is not optimized. The proof applies to randomized variable-depth protocols, arbitrary exact command precision, arbitrary free computation, and any output garbling. It does not assert optimality of the same expression in the low-resolution regime s>R/(64 sqrt(d)).

### LB1.1. Prefix transcript information

Let X have any input law supported in B_R and let Z collect all input-independent random seeds, including final decoding randomness. Conditional on Z, the protocol is a deterministic binary decision tree. Its finite stopping transcripts form a prefix-free set. For a finite prefix tree, Kraft's inequality gives a subprobability mass 2^{-length} on its leaves, and nonnegativity of relative entropy after normalization gives H(T|Z=z)<=E[N|Z=z] bits. For a countable stopping tree, cap the tree at depth m: stopping leaves before m and surviving prefixes at m form a finite prefix-free set. Its entropy is at most E[min(N,m)|Z=z]. These finite transcript partitions increase to the full almost-surely finite transcript; their entropies increase to H(T|Z=z). Monotone convergence on the lengths proves the same inequality for the countable tree, including the extended case. Since X is independent of Z and Y is a function of (T,Z), data processing yields

$$I(X;Y)\le I(X;T,Z)\le H(T\mid Z)\le\mathbb E N\le Q.\tag{LB-1}$$

Conditioning on all random seeds is legitimate even when their distributions are continuous; each conditional transcript remains countable. The entropy bound charges input-response bits, not seed bits or real coefficient descriptions.

### LB1.2. Product-grid information

Put a=R/sqrt(d) and v=a/s>=64. Place k=floor(a/(4s))+1 equally spaced values with spacing 8s in [-a,a], and let each coordinate of X be uniform on this grid independently. The product grid lies in B_R. It has k>=v/4>=16 values per coordinate. Under the required channel, Y_i=X_i+sG_i, with independent standard Gaussian G_i.

Nearest-grid decoding of X_i from Y_i fails only if |G_i|>=4. By the elementary exponential Gaussian tail bound,

$$p_e\le2e^{-8}<1/16.$$

Let E be the error indicator of nearest-grid decoding. Then H(X_i|Y_i)<=H(E|Y_i)+H(X_i|E,Y_i)<=1+p_e log_2(k-1). This is Fano's elementary entropy argument and gives, in bits,

$$I(X_i;Y_i)\ge\frac{15}{16}\log_2 k-1\ge\frac{11}{16}\log_2 k.$$

Here log k>=4. Since v>=64, log k>=log v-2>=(2/3)log v. Independence of the input coordinates and of the target Gaussian channel gives

$$I(X;Y)=\sum_i I(X_i;Y_i)\ge\frac{11}{24}d\log_2 v.$$

Together with (LB-1), the weaker convenient inequality

$$Q\ge\frac d4\log_2 v\ge\frac32d.\tag{LB-2}$$

holds. In particular, D:=d(1+log v)<5Q.

Fano and the prefix entropy bound are established information-theoretic tools. Their role here is to lower-bound the adaptive acquisition oracle, where the encoder does not know x in advance.

### LB1.3. Radial coupling under a depth cap

Suppose first B<=R/16. Let U be uniform on S^{d-1}, and consider X_0=(R/4)U and X_1=(3R/4)U. Couple the same U and the same random seed in two executions of any deterministic depth-M comparison tree. Before the first differing bit, both executions have the same command (a,b). A difference requires a dot U to lie between 4b/R and 4b/(3R), an interval of length at most 3|b|/R inside [-1/4,1/4].

On this central interval the density of any unit projection of U is at most sqrt(d). For d=2 the density is 1/(pi sqrt(1-z^2))<1 there. For d>=3 it is c_d(1-z^2)^{(d-3)/2}; integrate the unnormalized density on [-1/sqrt(d),1/sqrt(d)] to see c_d<=sqrt(d). Indeed (1-1/d)^{(d-3)/2}>=exp(-1/2)>1/2, so its normalization integral exceeds 1/sqrt(d). The exponent is zero for d=3.

For a binary tree of depth M>=1 with pathwise sum|b|<=B, the sum of |b| over every installed internal node is at most 2^{M-1}B. Induct on M: a root of cost c leaves budget B-c in each subtree, so their total plus c is at most c+2^{M-1}(B-c)<=2^{M-1}B. Unreachable nodes may be pruned.

The first-divergence union bound consequently gives

$$\operatorname{TV}(P_0^{T_M,Z},P_1^{T_M,Z})\le2\sqrt d\,2^M\frac BR.\tag{LB-3}$$

The seed is input-independent and is conditioned on before averaging. A terminal stopping decision introduces no extra input-dependent branch. This is the same coupling mechanism as the earlier moment-specific comparison argument, applied here to a pair of spherical input laws and to stopped oracle transcripts.

### LB1.4. Separation required by the output kernel

The exact simulator's output under X_j is distributed as X_j+sG, with G independent of X_j. Markov's inequality gives

$$\Pr(\|sG\|\ge R/8)\le\frac{64ds^2}{R^2}\le\frac1{64}.$$

On its complement, ||Y_0||<=3R/8 while ||Y_1||>=5R/8. The event {||Y||< R/2} therefore separates the output laws with

$$\operatorname{TV}(K P_0,K P_1)\ge1-\frac2{64}=\frac{31}{32}.\tag{LB-4}$$

This argument does not require that the simulator actually draws an independent Gaussian internally; it uses only its exact output kernel.

### LB1.5. Truncating the expected-depth procedure

Take M=ceil(8Q). For each input law P_j, E_{P_j}N<=Q, so Pr_{P_j}(N>M)<=Q/M<=1/8. Truncate the actual protocol at M and output a fixed dummy value on unfinished paths. For both laws, this changes the output distribution by at most their respective noncompletion probability. The truncated output is a garbling of (T_M,Z), hence by (LB-3)-(LB-4),

$$\frac{31}{32}\le2\sqrt d\,2^M\frac BR+\frac14.$$

It follows that

$$\log_2\frac RB\le M+\frac12\log_2 d+\log_2\frac{64}{23}\le8Q+\frac12\log_2 d+3.$$

For d>=2, (1/2)log d+3<=2d. Equation (LB-2) absorbs this term and gives log(R/B)<=10Q. If B>R/16, the same weaker conclusion holds directly because log(R/B)<4<=2d<=2Q.

Together with D<5Q this implies D+log(R/B)<15Q, and the advertised constant 1/20 follows. All truncations are proof devices; the original exact simulator may have unbounded depth. The lower bound does not charge the stopping time twice and does not substitute a worst-case depth for an expected depth without this truncation argument.

## LB2. Zero-budget impossibility

At B=0 all commands are homogeneous. For any c>0, every comparison transcript on x and cx is identical under the same seed, by induction through the adaptive decisions, including stopping. Their output laws must therefore be identical. The distinct Gaussian means K_x and K_{cx} are not identical when x differs from cx. Thus no exact simulator exists on a ball of positive radius at zero budget, even with arbitrary finite or infinite response-bit allowances. The statement concerns this comparator model, not devices with an independent additive analog-noise scale.


# Boundaries under independently corrupted responses

The stopped likelihood-ratio and expected relative-entropy arguments below use established sequential change-of-measure principles [KCG16, B76, BNRT09]. Their application concerns the present restricted acquisition interface, not a new general stopping theorem. The noise acts after the commanded comparison and is distinct from angular uncertainty or an additive analog noise source.

## N1. Independent response errors

Let $\mathcal X\subseteq\mathbb R^d$ contain at least two points. A single input $x\in\mathcal X$ is held throughout the protocol. At query $t$, the algorithm selects a unit vector $a_t$ and a real threshold $b_t$, using only its data-independent randomness and the previously returned noisy bits. The noiseless answer is

$$
q_t(x)=\mathbf 1\{a_t^T x\le b_t\}.
$$

The returned answer is

$$
Y_t=q_t(x)\mathbin{\mathsf{xor}} E_t,
\qquad E_t\stackrel{\mathrm{iid}}\sim\operatorname{Bernoulli}(\varepsilon),
\qquad 0<\varepsilon<1/2.
\tag{N1}
$$

The error variables are independent of the input and of all algorithmic randomness. The same $\varepsilon$ is used at both input points in every comparison argument. The algorithm may know $\varepsilon$; allowing that knowledge only strengthens the impossibility statements.

Let $U$ collect **all** public and private random bits/reals used by the controller and decoder, including controller and decoder randomness generated later during execution. The unobserved channel-error variables E_t are not included in U and are never disclosed to the algorithm. Since these random choices are independent of $x$, they may be sampled initially without changing the experiment. Their joint law is denoted by $\mu$. A terminal output may be any measurable function of $(U,Y_1,\ldots,Y_N)$, where $N$ is a stopping time. Equivalently, any additional output garbling is allowed, provided it does not have an extra access channel to $x$.

Assume throughout the stopping-time results that

$$
\mathbb P_x(N<\infty)=1\quad\text{for every }x\in\mathcal X.
\tag{N2}
$$

Finite expectation is **not** included in (N2). When needed it is stated separately. No deterministic bound on $N$ is assumed unless explicitly stated.

A hard threshold budget $\sum_{t\le N}|b_t|\le B$ on every path may be imposed. The proofs below do not use this constraint and therefore apply for every $B$, including unrestricted offsets. They also do not charge command precision. The crucial access condition is that the commands, stopping decisions, and output cannot depend on unobserved analog coordinates of $x$. Otherwise a real command could itself leak the input and the model would be different.

Define the constants (natural logarithms)

$$
\lambda_\varepsilon=\log\frac{1-\varepsilon}{\varepsilon},
\qquad
D_\varepsilon=(1-2\varepsilon)\lambda_\varepsilon
=\operatorname{KL}(\operatorname{Bern}(\varepsilon)
\Vert\operatorname{Bern}(1-\varepsilon)).
\tag{N3}
$$

These are different quantities: $\lambda_\varepsilon$ controls pointwise likelihood ratios and $D_\varepsilon$ controls their mean growth. Replacing one by the other in the finite-depth claim is invalid.

## N2. Equivalence of stopped transcript laws

Write $T=(U,N,Y_{1:N})$. Conditional on a fixed seed $u$, the algorithm is a deterministic binary decision tree with a possibly infinite set of finite leaves. A given finite binary string $h=(h_1,\ldots,h_k)$ is an allowed stopping leaf or is not; this depends on $u,h$, not directly on $x$. For an allowed leaf its probability is

$$
w_x(u,h)=\prod_{t=1}^k p_x(h_t\mid u,h_{< t}),
\qquad
p_x(y\mid u,h_{< t})\in\{\varepsilon,1-\varepsilon\}.
\tag{N4}
$$

Thus $w_x(u,h)>0$ for every input and every allowed finite leaf. Relative to $\mu(du)$ times counting measure on the countable union $\bigcup_{k\ge0}\{0,1\}^k$, all stopped transcript laws have densities with exactly the same zero set. Assumption (N2) ensures that these densities carry total mass one. Hence, for each fixed pair $x,x'$,

$$
\mathcal L_x(T)\sim\mathcal L_{x'}(T).
\tag{N5}
$$

The possible exceptional seed sets for nontermination cause no difficulty. For a fixed input they have zero $\mu$-integrated stopping deficit; for the fixed pair one may remove the union of the two null sets. No simultaneous null-set assertion over an uncountable input class is required.

Every measurable output $Z=F(T)$, including output randomization absorbed into $U$, preserves mutual absolute continuity:

$$
K_x:=\mathcal L_x(Z)\sim K_{x'}:=\mathcal L_{x'}(Z).
\tag{N6}
$$

**Theorem N1 (hard-zero obstruction).** If a desired family of output laws contains two members that are not mutually absolutely continuous, no protocol satisfying (N1)–(N2) can simulate that family exactly, irrespective of the expected number of comparisons or threshold budget.

This rules out exact deterministic recovery, any nonconstant deterministic finite quantizer, and additive uniform noise $x+V$ where $V$ is uniform on a fixed nondegenerate bounded interval/ball. Distinct translates of such uniform laws have a positive-measure region belonging to one support but not the other. More generally the obstruction applies whenever the proposed translated compact-support laws are not equivalent; the statement is about laws, not merely the words “compact support.”

Allowing an event of nontermination of positive probability would change the output experiment. The result above explicitly excludes that loophole. Infinite expected length, while permitted, does not remove the obstruction if termination remains almost sure.

## N3. Bounded depth and bounded likelihood ratios

For an allowed leaf of length $k$, (N4) gives

$$
e^{-k\lambda_\varepsilon}
\le \frac{w_x(u,h)}{w_{x'}(u,h)}
\le e^{k\lambda_\varepsilon}.
\tag{N7}
$$

If $N\le m$ almost surely for every input, integration over any transcript event, followed by output garbling, yields

$$
e^{-m\lambda_\varepsilon}K_{x'}(A)
\le K_x(A)
\le e^{m\lambda_\varepsilon}K_{x'}(A)
\quad\text{for every measurable }A.
\tag{N8}
$$

Equivalently, $dK_x/dK_{x'}$ is bounded between these constants almost everywhere. The conclusion includes the seed if the seed is publicly disclosed; marginalizing it cannot weaken the bound.

**Theorem N2 (bounded-depth Gaussian impossibility).** Let $s>0$, and suppose $x\ne x'$. The Gaussian likelihood ratio

$$
\frac{dN(x,s^2I_d)}{dN(x',s^2I_d)}(z)
=\exp\left(
\frac{(x-x')^Tz}{s^2}
-\frac{\|x\|^2-\|x'\|^2}{2s^2}
\right)
\tag{N9}
$$

is unbounded above and has essential infimum zero. Therefore no common finite comparison depth can simulate $N(x,s^2I_d)$ exactly at both inputs under independent bit flips. This is true even if the input class consists of just these two points.

The statement concerns **exact** equality of output laws. It does not prohibit approximating those laws in total variation with a finite depth depending on the approximation tolerance.

## N4. Stopped relative entropy and expected query cost

For a terminal transcript define the log-likelihood ratio

$$
L_N=
\sum_{t=1}^{N}
\log\frac{p_x(Y_t\mid U,Y_{< t})}
{p_{x'}(Y_t\mid U,Y_{< t})}.
\tag{N10}
$$

At the same numerical history $(u,h_{< t})$, the policy asks the same command under both inputs. If its two noiseless answers agree, the one-step conditional KL is zero. If they differ, the two conditional response laws are $\operatorname{Bern}(\varepsilon)$ and $\operatorname{Bern}(1-\varepsilon)$, and either orientation has conditional KL $D_\varepsilon$. Let

$$
J_t(x,x')=
\mathbf1\{q_t(x;U,Y_{< t})\ne q_t(x';U,Y_{< t})\}.
\tag{N11}
$$

When $\mathbb E_xN<\infty$, the bound $|L_N|\le\lambda_\varepsilon N$ makes the sum integrable. Conditional expectation term by term, using that $\{N\ge t\}$ is measurable before query $t$, gives the exact identity

$$
\begin{aligned}
\operatorname{KL}(\mathcal L_x(T)\Vert\mathcal L_{x'}(T))
&=\mathbb E_x L_N\\
&=D_\varepsilon\,
\mathbb E_x\sum_{t=1}^{N}J_t(x,x')\\
&\le D_\varepsilon\,\mathbb E_xN.
\end{aligned}
\tag{N12}
$$

The first equality follows from the finite-leaf density ratio established in N2. Absolute convergence is justified by
$\sum_t\mathbb E_x[\mathbf1_{\{N\ge t\}}\lambda_\varepsilon] =\lambda_\varepsilon\mathbb E_xN<\infty$.
It is therefore unnecessary to invoke an optional-stopping theorem with unstated hypotheses.

Data processing under the output map now proves

$$
\boxed{
\operatorname{KL}(K_x\Vert K_{x'})
\le D_\varepsilon\,\mathbb E_xN.
}
\tag{N13}
$$

If $\mathbb E_xN=\infty$, (N13) is interpreted as the extended nonnegative inequality $\operatorname{KL}\le\infty$, and remains valid but uninformative. No undefined signed expectation is used to assert (N12) in that case. In particular, a target pair with infinite KL forces infinite expected length under the first input for any exact almost-surely terminating simulator.

There is also a bounded-horizon route to (N13): cap the transcript after $m$ queries, apply the conditional chain rule, and let the increasing observation sigma-fields reveal the full terminal transcript. Relative entropy increases to its full-information value. The direct finite-leaf proof above makes the stopping and seed assumptions more transparent.

## N5. Necessary cost of exact Gaussian smoothing

Suppose that the output is required to satisfy, pointwise for every held input,

$$
Z\mid x\sim N(x,s^2I_d).
\tag{N14}
$$

For two inputs the exact Gaussian relative entropy is

$$
\operatorname{KL}(K_x\Vert K_{x'})
=\frac{\|x-x'\|^2}{2s^2}.
\tag{N15}
$$

Combining with (N13), for each ordered pair $x,x'$,

$$
\boxed{
\mathbb E_xN\ge
\frac{\|x-x'\|^2}{2s^2D_\varepsilon}.
}
\tag{N16}
$$

If the domain contains antipodes $\pm Ru$, $\|u\|=1$, then both endpoint expectations obey

$$
\boxed{
\mathbb E_{Ru}N\ge\frac{2R^2}{s^2D_\varepsilon},
\qquad
\mathbb E_{-Ru}N\ge\frac{2R^2}{s^2D_\varepsilon}.
}
\tag{N17}
$$

Thus the same lower bound holds for the worst-input expected cost on the radius-$R$ ball. It is independent of dimension because the two-point restriction already forces it. It is also independent of $B$, so adding a hard offset budget cannot remove it.

Put $\rho=1-2\varepsilon$. Then

$$
D_\varepsilon=
\rho\log\frac{1+\rho}{1-\rho}
=2\rho^2+O(\rho^4)
\quad\text{as }\rho\downarrow0.
\tag{N18}
$$

For each fixed nonzero response-error probability, exact fine-scale Gaussian simulation has a necessary cost of order $(R/s)^2$. Near an uninformative response channel the lower bound has the additional factor $\rho^{-2}$. The limit $\varepsilon\downarrow0$ is deliberately singular: $D_\varepsilon\to\infty$, so this lower bound becomes vacuous for a noiseless comparator. This is compatible with a separate noiseless construction whose cost grows only logarithmically in $R/s$.

Equations (N16)--(N17) are necessary costs. No matching noisy-comparison simulator is supplied, and they do not characterize all attainable output kernels. Together with Theorem U1, they show that a fixed nonzero response-error probability forces at least quadratic fine-resolution cost where a noiseless comparator admits logarithmic dependence on R/s at fixed dimension.

## N6. A necessary stopping-time tail

For any integer $m\ge0$, a stopped leaf of length at most $m$ satisfies the upper ratio in (N7). Therefore, for any measurable output event $A$,

$$
K_x(A)
\le e^{m\lambda_\varepsilon}K_{x'}(A)
+\mathbb P_x(N>m).
\tag{N19}
$$

Taking a supremum over $A$ proves

$$
\mathbb P_x(N>m)
\ge
\sup_A\{K_x(A)-e^{m\lambda_\varepsilon}K_{x'}(A)\}.
\tag{N20}
$$

For equal-covariance Gaussian translates, let $a=\|x-x'\|/s>0$, and let $\Phi$ be the standard normal distribution function. The set maximizing the expression is the likelihood-ratio upper level set from (N9), which gives

$$
\mathbb P_x(N>m)\ge
\Phi\left(\frac a2-\frac{m\lambda_\varepsilon}{a}\right)
-e^{m\lambda_\varepsilon}
\Phi\left(-\frac a2-\frac{m\lambda_\varepsilon}{a}\right).
\tag{N21}
$$

The right-hand side is strictly positive for every finite $m$, because the Gaussian likelihood ratio exceeds any fixed positive finite constant on a set of positive probability. Consequently each individual endpoint of every nontrivial exactly simulated Gaussian pair requires an unbounded stopping-time support, not merely an unbounded supremum of deterministic depth limits over the input domain. Summing (N20) over $m\ge0$ supplies another expected-length lower bound. The identity in (N21) is a direct Gaussian likelihood-ratio calculation and is not claimed as a new divergence formula.


## U6. Scope, computational semantics and limitations

The exact simulator uses access to a retained input, exact normalized affine commands, public real randomness and uncharged operations on known scalar distributions. Tiny budgets are accommodated by near-tangent direction commands of increasingly fine precision. The theorem is a statement about information acquisition under this interface, not energy consumption, circuit robustness, floating-point precision or efficient evaluation of every output quantile.

The noiseless optimality result uses worst-input expected comparison count. Almost-sure termination and the refinement tail are proved, but a fixed worst-case cap is only provided for the approximate output kernel (U-24). No general impossibility of bounded-depth noiseless Gaussian simulation is inferred from a finite-leaf argument: after averaging an input-independent real seed, a finite family of conditional piecewise-constant kernels can yield a smooth marginal law. The finite-depth impossibility in N3 instead relies on the full-support binary response channel and its bounded likelihood ratios.

The matching expected-count expression is established for s<=R/(64 sqrt(d)). The constructive upper bound remains valid at larger smoothing scales; its dimension dependence is not claimed optimal there. The noisy analysis supplies support, likelihood-ratio, expected-cost and tail obstructions. It does not supply an optimal noisy simulator. Almost-sure termination is indispensable for the support-equivalence theorem, and finite expectation is needed only when the finite stopped-KL identity is invoked.

The pointwise simulation identity holds for all ball-supported input laws, including atoms and unknown means, but it gives a Gaussian-smoothed experiment. It does not recover unsmoothed samples or erase information from the internal transcript. The original fixed-depth Gaussian-scale and bounded-covariance results concern different targets and remain valid on their own stated hypotheses.

## References for the new simulation results

[AT20] Eirikur Agustsson and Lucas Theis. *Universally Quantized Neural Compression*. Advances in Neural Information Processing Systems 33 (2020). Appendix C, equations (5)--(6): https://proceedings.neurips.cc/paper/2020/file/92049debbe566ca5782a3045cf300a3c-Supplemental.pdf . Main paper: https://proceedings.neurips.cc/paper/2020/hash/92049debbe566ca5782a3045cf300a3c-Abstract.html .

[KTG24] Szymon Kobus, Lucas Theis and Deniz Gündüz. *Gaussian Channel Simulation with Rotated Dithered Quantization*. IEEE International Symposium on Information Theory (ISIT), 2024. Author version: https://arxiv.org/abs/2407.12970 . The introduction describes exact scalar Gaussian simulation from [AT20]; the paper's principal new vector construction is approximate.

[LL25] Chih Wei Ling and Cheuk Ting Li. *Rejection-Sampled Universal Quantization for Smaller Quantization Errors*. Author manuscript arXiv:2402.03030v2, 28 October 2025. https://arxiv.org/html/2402.03030v2 . The abstract and introduction state the arbitrary continuous-error construction and high-SNR one-shot communication comparison. These claims concern a source-observing quantizer and communication costs.

[CS24] Cheuk Ting Li. *Channel Simulation: Theory and Applications to Lossy Compression and Differential Privacy*. Foundations and Trends in Communications and Information Theory 21(6), 847--1106 (2024). DOI: https://doi.org/10.1561/0100000141 . Author manuscript: https://staff.ie.cuhk.edu.hk/~ctli/channelsim_ctli_accepted.pdf .

[MG98] Duncan J. Murdoch and Peter J. Green. *Exact Sampling from a Continuous State Space*. Scandinavian Journal of Statistics 25(3), 483--502 (1998). DOI: https://doi.org/10.1111/1467-9469.00116 . Author text: https://people.maths.bris.ac.uk/~mapjg/papers/MurdochGreenSJS.pdf .

[GF24] Daniel Goc and Gergely Flamich. *On Channel Simulation with Causal Rejection Samplers*. IEEE International Symposium on Information Theory (ISIT), 2024; author version arXiv:2401.16579v2. https://arxiv.org/abs/2401.16579 .

[KCG16] Emilie Kaufmann, Olivier Cappé and Aurélien Garivier. *On the Complexity of Best-Arm Identification in Multi-Armed Bandit Models*. Journal of Machine Learning Research 17(1), 1--42 (2016). https://jmlr.org/papers/volume17/kaufman16a/kaufman16a.pdf . Lemma 1 and Appendix A, especially Lemmas 18--19, provide directly relevant stopped change-of-measure statements.

[B76] M. V. Burnashev. *Data Transmission over a Discrete Channel with Feedback. Random Transmission Time*. Problems of Information Transmission 12(4), 250--265 (1976). Bibliographic record: https://www.mathnet.ru/eng/ppi1706 .

[BNRT09] Peter Berlin, Barış Nakiboğlu, Bixio Rimoldi and Emre Telatar. *A Simple Converse of Burnashev's Reliability Function*. IEEE Transactions on Information Theory 55(7), 3074--3080 (2009). DOI: https://doi.org/10.1109/TIT.2009.2021322 . Author manuscript: https://arxiv.org/pdf/cs/0610145 .

[CE26] Markus de Medeiros, Puming Liu, Kwing Hei Li, Alejandro Aguirre, Lars Birkedal and Joseph Tassarotti. *Verifying Exact Samplers for Continuous Distributions with a Discrete Program Logic*. LICS 2026, LIPIcs 380, 71:1--71:28. DOI: https://doi.org/10.4230/LIPIcs.LICS.2026.71 .

The bibliography identifies antecedents within the source-access and computational models stated above. The construction and converse used here are proved in full. The comparisons are restricted to the cited claims and do not constitute an exhaustive priority claim or external peer-review certification.


# Part C. Constructive BSC robustness and exact unbiased tree evaluation

All logarithms without an explicit base in Part C are natural logarithms.

## 0. Main result and scope

This part constructs an exactly unbiased **signed evaluation** of an arbitrary finite adaptive comparison tree. A finite majority block reduces the bit error probability, and a randomized inverse of the remaining binary channel removes its bias exactly. The majority response retains a nonzero error probability.

Combined with a bounded-leaf modification of the existing shared-calibration encoder, this proves the following. Let $d\ge2$, $R>0$, $B>0$, and let every affine comparison be independently flipped with a **known** probability $0<\varepsilon<1/2$. Put $\rho=1-2\varepsilon$, $B_0=\min\{B,R\}$, and

$$
A=4d-1+\left\lceil\log_2\frac{32d^{3/2}R}{B_0}\right\rceil
       +\left\lceil\log_2\rho^{-2}\right\rceil.
\tag{NC1}
$$

There is a fixed finite per-sample query cap

$$
Q\le16\rho^{-2}A\log(256dA)
\tag{NC2}
$$

and a comparison-only covariance estimator satisfying

$$
\sup_{P:\,P(B_R)=1}
\mathbb E_P\|\widehat\Sigma-\Sigma(P)\|_F^2
\le\frac{588R^4}{n},\qquad n\ge2.
\tag{NC3}
$$

All normals have unit length, and the sum of absolute offsets is at most $B$ on **every** noisy transcript path. The query cap is independent of $n$. For $n\ge2$, the estimator before any optional PSD projection is exactly unbiased. A single encoding is conditionally unbiased for its held vector and has second moment at most $13R^2$.

For fixed $\varepsilon$, the cap has order

$$
O_\varepsilon\!\left(
 [d+\log(R/B_0)]\log\{d[d+\log(R/B_0)]\}\right).
\tag{NC4}
$$

This establishes an all-sample-size statistical robustness statement. It does **not** prove the acquisition overhead optimal. It also does **not** construct an exact positive Gaussian channel $N(x,s^2I)$. The Gaussian lower bound in Part B remains unmatched by a positive noisy construction. Signed unbiased moment evaluation and exact simulation of an output distribution are different tasks.

The generic inverse-noise method is established mathematics. Relevant primary antecedents are unbiased loss correction under label noise [NDRT13], quasiprobability error cancellation [TBG17], and the classical repetition construction for noisy decision trees [FRPU94]. The contribution is the adaptive-tree implementation with an explicit pathwise budget, combined with shared calibration to retain dimension-independent covariance risk. Inverse-channel estimation and majority amplification are established ingredients.

## 1. Access assumptions

The held input $x$ is accessed only through commands

$$
q_v(x)=\mathbf1\{a_v^\top x\le b_v\},\qquad \|a_v\|_2=1.
\tag{NC5}
$$

The actual response is $q_v(x)\oplus E$, where fresh $E\sim\operatorname{Bern}(\varepsilon)$ is independent of the input, all earlier responses, and all algorithmic random seeds. Each repetition is a separate charged query. Normals, thresholds, later commands, stopping and decoded outputs may use only known model parameters, the independent seeds and observed responses. No exact sign is supplied to the algorithm, and it never numerically observes $x$.

The model uses the exact real command precision, exact arithmetic and independent real randomness specified in Parts A and B. In particular $\varepsilon$ is known exactly and a coin with a known probability given by a finite polynomial in $\varepsilon$ may be sampled from an independent uniform seed. This does not make the bit-flip channel noiseless. The theorem does not cover unknown, approximately calibrated, adversarial, persistent, or correlated flips.

For a randomized ideal comparison tree, write $U$ for its seed, sampled independently of $x$. Conditional on $U=u$, its depth is at most $m$. Every syntactic response path, including paths inconsistent with any noiseless input, must define valid unit-normal queries, valid leaves, and the stated offset budget. This full-path requirement is essential because noise reaches such paths. A partially specified tree must first be extended; the extension must preserve the bounds used below.

Let $F_0(x,U)\in\mathbb R^k$ be the output reached by the exact responses of the ideal tree. Assume constants $V>0$, $K<\infty$ satisfy

$$
\mathbb E_U\|F_0(x,U)\|^2\le V\quad\text{for every }x,
\qquad
\sup_{u,\,\text{all leaves }\ell}\|F(u,\ell)\|\le K.
\tag{NC6}
$$

These are different requirements: a small second moment along true noiseless paths does not by itself control incorrect noisy paths. The construction in Section 4 ensures both.

## 2. An exact signed evaluation of one node

First suppose the response noise probability is $p\in(0,1/2)$. The later majority block will provide this channel from the raw $\varepsilon$-channel. At an internal node with true response $q$, receive

$$
Y=q\oplus E_p,\qquad E_p\sim\operatorname{Bern}(p).
$$

Independently sample $C\sim\operatorname{Bern}(p)$, use the synthetic branch

$$
H=Y\oplus C,
\qquad
w=\frac{(-1)^C}{1-2p}.
\tag{NC7}
$$

For arbitrary vectors $v_0,v_1$, direct expansion gives

$$
\mathbb E[w v_H\mid q]=v_q.
\tag{NC8}
$$

Indeed, when $q=0$, the coefficient of $v_0$ is
$((1-p)^2-p^2)/(1-2p)=1$, and the coefficient of $v_1$ is
$((1-p)p-p(1-p))/(1-2p)=0$. The $q=1$ calculation swaps the labels. Equivalently,

$$
\mathbb E[w\mathbf1\{H=q\}\mid q]=1,
\qquad
\mathbb E[w\mathbf1\{H\ne q\}\mid q]=0.
\tag{NC9}
$$

The branch $H$ is still erroneous with probability

$$
\eta=\mathbb P(H\ne q)=2p(1-p)>0.
\tag{NC10}
$$

Thus this identity does not recover the true bit with zero error. Its negative weights cancel the contribution of incorrect branches in expectation.

The matrix identity behind (NC8) is

$$
\begin{pmatrix}1-p&p\\p&1-p\end{pmatrix}^{-1}
=\frac1{1-2p}
  \begin{pmatrix}1-p&-p\\-p&1-p\end{pmatrix}.
\tag{NC11}
$$

The one-node identity is the symmetric-noise specialization of the familiar unbiased correction in [NDRT13, Lemma 1]. Randomly sampling its signed coefficients is the standard quasiprobability principle in [TBG17]. The adaptive-tree argument below makes the resource and leaf-moment conditions explicit.

## 3. Universal finite-tree compiler

### Proposition NC-A: exact mean and second moment

Execute a single path of the ideal tree. At each visited internal node, make the query, perform (NC7), follow branch $H$, and multiply an accumulator $W$ by $w$. At the reached leaf return

$$
Z=W F(U,\ell),\qquad
W=\prod_{t=1}^{N}\frac{(-1)^{C_t}}{1-2p},\qquad N\le m.
\tag{NC12}
$$

All additional coins are mutually independent and independent of the original seed and response noises. They can be private and retained by the decoder, or included in the public seed; their visibility does not affect the proof. Then, for every fixed $x,u$,

$$
\mathbb E[Z\mid x,U=u]=F_0(x,u).
\tag{NC13}
$$

Moreover, under (NC6),

$$
\mathbb E[\|Z\|^2\mid x]
\le (1-2p)^{-2m}\,[V+2mpK^2].
\tag{NC14}
$$

**Proof of exact mean.** Start with leaves, where the remaining signed subtree evaluation is the leaf vector itself. At an internal node, condition on its observed preceding history and the fixed seed. By induction, the conditional expected continuation from each child is the ideal exact evaluation of that child's subtree at the same $x$. Apply (NC8) to these two vectors. This returns the ideal value of the child selected by the true comparison at this node. Induction to the root proves (NC13). Finite depth and the bound $\|Z\|\le K(1-2p)^{-m}$ justify every expectation. The argument permits query normals and offsets to depend arbitrarily on earlier synthetic branches.

**Proof of second moment.** Couple the synthetic execution to the exact tree with the same $U$. Let $G$ be the event that no synthetic branch differs from the true branch before the exact path reaches its leaf. Until the first difference the two trees are at the same node. At each such node, conditional on all previous history, the chance of a difference is $\eta\le2p$. Hence

$$
\mathbb P(G^c\mid x,U)\le m\eta\le2mp.
\tag{NC15}
$$

On $G$, the unweighted reached leaf value is exactly $F_0(x,U)$; on $G^c$, its norm is at most $K$. Therefore

$$
\mathbb E\|F(U,\ell)\|^2
\le\mathbb E[\|F_0(x,U)\|^2\mathbf1_G]
       +K^2\mathbb P(G^c)
\le V+2mpK^2.
$$

Finally $W^2=(1-2p)^{-2N}\le(1-2p)^{-2m}$. This proves (NC14). It does not assume the good event is independent of $U$, the leaf value, or the signed weight. $\square$

For fixed depth exactly $m$, one can also view the second moment as $(1-2p)^{-2m}$ times the ordinary leaf second moment under a channel with error rate $\eta=2p(1-p)$. This observation is not needed for the bound.

### Corollary NC-B: stable exact evaluation

Put $\kappa=\max\{1,K^2/V\}$. If

$$
p\le\frac1{16m\kappa},
\tag{NC16}
$$

then the compiled output has exactly the original mean and second moment at most $2V$. For $m=0$ no compilation is needed.

For the proof, (NC16) implies $p\le1/16$. The elementary inequality
$-\log(1-2p)\le4p$, valid for $0\le p\le1/4$, gives

$$
(1-2p)^{-2m}\le e^{8mp}\le e^{1/(2\kappa)}\le e^{1/2}.
$$

Also $2mpK^2\le V/8$. Therefore the right side of (NC14) is at most $(9/8)e^{1/2}V<2V$.

### Obtaining $p$ with finite repetitions

Choose an odd integer $L$. Freeze the currently requested query and repeat it $L$ times. Its majority response is a symmetric channel with known error probability

$$
p_L=\sum_{j=(L+1)/2}^{L}\binom Lj\varepsilon^j(1-\varepsilon)^{L-j}.
\tag{NC17}
$$

For $\rho=1-2\varepsilon$, the elementary Chernoff bound gives

$$
p_L\le e^{-L\rho^2/2}.
\tag{NC18}
$$

To see the bound without an additional assumption, let $E_1,\ldots,E_L$ be the flip indicators. The event is $\sum(E_i-\varepsilon)\ge L\rho/2$, and the standard bounded-variable exponential-moment bound $\mathbb Ee^{t(E_i-\varepsilon)}\le e^{t^2/8}$ yields (NC18) on optimizing $t=2\rho$.

Different blocks use disjoint raw channel noises, so they remain fresh $p_L$-channels conditional on the adaptively selected queries and all preceding history. Use **the exact value** $p=p_L$ in the additional coin and signed normalization. The upper bound in (NC18) is used only to select $L$; substituting the upper bound for $p_L$ in (NC7) would generally leave a bias.

If the original tree has cap $m$ and hard offset budget $C$, this implementation has cap $Lm$ and budget $LC$ on every path. Hence, to achieve a specified budget $B$, instantiate the original tree at budget $B/L$. A tree that has good behavior only at a single fixed budget does not automatically admit that rescaling. Section 4 verifies it for the present encoder.

For a tree whose $m,K,V$ are already fixed independently of the repeated-query budget, choosing the smallest odd
$L\ge2\rho^{-2}\log(16m\kappa)$ ensures (NC16). The resulting ordinary query overhead is $O(\rho^{-2}\log(m\kappa))$. Majority repetition itself is classical [FRPU94, Section 1.1]; the exact mean here comes from the inverse correction after repetition.

## 4. Shared calibration with bounded leaves

This section modifies only the importance-dither density in the encoder retained in the supplement, Part II, equations (C-4)--(C-21).

Its original density has an exponentially small minimum in $d$, even though its true-path second moment is dimension-independent. A uniform mixture removes that unnecessary obstacle to the generic compiler.

### 4.1. The ideal tree at any positive budget

Take a budget parameter $0< C\le R$, and define

$$
\lambda=\frac{C}{32dR},\qquad
q=\left\lceil\log_2\frac{32d^{3/2}R}{C}\right\rceil,
\qquad
m(C)=4d-1+q.
\tag{NC19}
$$

Draw a Haar orthogonal matrix $Q$, write $z=Qx$ for analysis, and use $d$ homogeneous comparisons to learn the coordinate signs. A tournament of $d-1$ homogeneous comparisons chooses a maximum-absolute-coordinate pivot $j$, with sign $s_j$. Choose an index $l\ne j$. Use $q$ homogeneous bisections of $[-1,1]$ for the ratio $z_l/|z_j|$; the comparison at midpoint $c$ is $z_l-cs_jz_j\le0$. The ratio is only a proof variable: the algorithm never observes $z$, computes that ratio, or divides by the pivot. At $x=0$ it still follows the fixed sign/tie conventions and the homogeneous comparison bits, so no division by zero occurs. Let $\alpha\in[-1,1]$ be the final midpoint. Put

$$
\tau=e_l-\alpha s_je_j,
\qquad a=R/\sqrt d,
\qquad c_*=(\tau^\top z)/\lambda.
\tag{NC20}
$$

On the exact-response path, $|c_*|\le a$. For $x=0$ this is immediate; otherwise it follows from the ratio error $2^{-q}\le\lambda/\sqrt d$ and $|z_j|\le R$. On **all** paths, including incorrect signs, pivots and ratio decisions,

$$
1\le\|\tau\|\le\sqrt2,\qquad \alpha\in[-1,1].
\tag{NC21}
$$

All homogeneous normalizations are well-defined: tournament candidates are distinct coordinates; ratio normal $e_l-cs_je_j$ has norm at least one.

### 4.2. A density with both good moments and a uniform floor

On $[-2R,2R]$, define

$$
f(t)=\frac{\exp[-t^2/(16a^2)]}{J},
\qquad
J=\int_{-2R}^{2R}\exp[-t^2/(16a^2)]\,dt,
$$

and replace $f$ by

$$
g(t)=\frac12 f(t)+\frac1{8R}.
\tag{NC22}
$$

This is a probability density; it is the equal mixture of $f$ and the uniform density on $[-2R,2R]$. In particular,

$$
g(t)\ge\frac12f(t),\qquad g(t)\ge\frac1{8R}.
\tag{NC23}
$$

Draw independent $T_i\sim g$. For each coordinate make the two comparisons with the **same** $T_i$, using

$$
a_i^\pm=\frac{\tau\pm\lambda e_i}{\|\tau\pm\lambda e_i\|},
\qquad
b_i^\pm=\frac{\lambda T_i}{\|\tau\pm\lambda e_i\|}.
\tag{NC24}
$$

Every normal $v$ written in the rotated coordinates is physically implemented as $Q^\top v$ acting on the held $x$; orthogonality of $Q$ preserves its unit norm and leaves its scalar offset unchanged.

The exact bits satisfy $Y_i^\pm=\mathbf1\{c_*\pm z_i\le T_i\}$. Decode the leaf by

$$
W_i=\frac{Y_i^- -Y_i^+}{2g(T_i)},\qquad F_0=Q^\top W.
\tag{NC25}
$$

For a corrupted tree path, use precisely the same leaf formula with its recorded synthetic dither bits; no true bits or unknown $c_*$ are used by the decoder.

### Proposition NC-C: three uniform bounds

For every fixed $\|x\|\le R$, the ideal encoder has

$$
\mathbb E[F_0\mid x]=x,
\qquad \mathbb E[\|F_0\|^2\mid x]\le12R^2.
\tag{NC26}
$$

Every seed and every leaf, including infeasible exact-response leaves, obey

$$
\|F(U,\ell)\|^2\le16dR^2.
\tag{NC27}
$$

Every path uses exactly $m(C)$ comparisons and offset cost at most $8C/63< C/7$.

**Unbiasedness.** On the exact path, $|c_*|\le a$ and $|z_i|\le R$, so $c_*\pm z_i\in[-2R,2R]$ for $d\ge2$. Conditional on $Q,x$, integrating the two indicators in (NC25) cancels the sampling density and gives

$$
\mathbb E[W_i\mid Q,x]
=\frac12\int_{-2R}^{2R}
 [\mathbf1\{t\ge c_*-z_i\}-\mathbf1\{t\ge c_*+z_i\}]\,dt
=z_i.
\tag{NC28}
$$

This also holds at negative coordinates and at zero.

**Second moment.** The paired indicators differ only on the interval between $c_*-z_i$ and $c_*+z_i$, so

$$
\mathbb E[W_i^2\mid Q,x]
=\frac14\int_{c_*-|z_i|}^{c_*+|z_i|}\frac{dt}{g(t)}
\le\frac12\int_{c_*-|z_i|}^{c_*+|z_i|}\frac{dt}{f(t)}.
\tag{NC29}
$$

Since $J\le4\sqrt\pi a$ and $|c_*|\le a$, the last expression is at most

$$
4\sqrt\pi\,a|z_i|
\exp\!\left(\frac{(|z_i|+a)^2}{16a^2}\right).
\tag{NC30}
$$

For $V_i=z_i/a$ under the Haar rotation,
$\mathbb EV_i^2\le1$ and $\mathbb E e^{V_i^2/4}\le\sqrt2$. To verify the latter, sphere moments give

$$
\mathbb E V_i^{2k}
\le(2k-1)!!,
\qquad
\sum_{k\ge0}\frac{(2k-1)!!}{4^k k!}=\sqrt2.
$$

Using $(|z_i|+a)^2\le2z_i^2+2a^2$ and Cauchy--Schwarz in (NC30),

$$
\mathbb E W_i^2
\le4\sqrt\pi e^{1/8}2^{1/4}a^2<12a^2.
\tag{NC31}
$$

Summing coordinates and using orthogonality proves (NC26). The argument is uniform over every $|c_*|\le a$; it does not suppose independence of $c_*$ and the rotated coordinates.

**All-leaf bound.** For any possible pair of recorded bits,
$|Y_i^- -Y_i^+|\le1$. The uniform floor in (NC23) implies $|W_i|\le4R$. Summing squares proves (NC27), regardless of whether the path has a valid calibration for the true input.

**Every-path budget.** Since $\lambda\le1/64$, (NC21) gives
$\|\tau\pm\lambda e_i\|\ge1-\lambda\ge63/64$. Each of the $2d$ nonzero offsets is at most $2\lambda R/(1-\lambda)$. Thus their sum is at most

$$
\frac{4d\lambda R}{1-\lambda}
=\frac{C}{8(1-\lambda)}\le\frac{8C}{63}.
\tag{NC32}
$$

All other offsets are zero. This proof depends only on the seed support and allowed path values, not on the correctness of earlier responses. The count is $d+(d-1)+q+2d=4d-1+q$. $\square$

## 5. Explicit repetition and calibration, without a circular parameter choice

We now choose a single odd repetition count before seeing any data. Let $B_0=\min\{B,R\}$, and set

$$
m_* =4d-1+\left\lceil\log_2\frac{32d^{3/2}R}{B_0}\right\rceil,
\qquad
t=\left\lceil\log_2\rho^{-2}\right\rceil,
\qquad A=m_*+t.
\tag{NC33}
$$

Let $L$ be the smallest odd positive integer satisfying

$$
L\ge2\rho^{-2}\log(256dA).
\tag{NC34}
$$

Instantiate the ideal encoder of Section 4 at budget

$$
C=B_0/L,
\qquad
m=m(C)=4d-1+\left\lceil\log_2\frac{32d^{3/2}RL}{B_0}\right\rceil.
\tag{NC35}
$$

Use $L$ raw repetitions at every node and perform the exact signed correction with $p=p_L$ from (NC17). These definitions are sequential and explicit: $A$, then $L$, then the ideal tree and its depth $m$.

### Lemma NC-D: parameter inequalities

The preceding choices satisfy

$$
m\le2A,
\qquad
p_L\le\frac1{128dm},
\qquad
L\le4\rho^{-2}\log(256dA).
\tag{NC36}
$$

**Proof.** For $d\ge2$ and $B_0\le R$, $m_*\ge14$, hence $A\ge14$ and $d\le A$. The elementary inequalities

$$
\log(256dA)\le\log(256A^2)\le A,
\qquad 4A\le2^A
$$

hold for $A\ge14$. Rounding up to the next odd integer adds less than two. Since $\rho^{-2}\ge1$ and $\log(256dA)\ge1$,

$$
L\le2\rho^{-2}\log(256dA)+2
\le4\rho^{-2}\log(256dA)\le4A\rho^{-2}.
$$

Consequently

$$
m\le m_*+\lceil\log_2L\rceil
\le m_*+t+\lceil\log_2(4A)\rceil
\le2A.
$$

Finally (NC18) and (NC34) give
$p_L\le1/(256dA)\le1/(128dm)$. $\square$

### Proposition NC-E: a noisy unbiased vector with a fixed cap

For every fixed $\|x\|\le R$, the compiled encoder satisfies

$$
\mathbb E[Z\mid x]=x,
\qquad
\mathbb E[\|Z\|^2\mid x]\le13R^2.
\tag{NC37}
$$

It has cap $Lm$, and every path costs at most $8B_0/63$.

The exact mean follows from (NC13) and (NC26). Apply (NC14) with $V=12R^2$, $K^2=16dR^2$, and $mp_L\le1/(128d)$. Then

$$
\begin{aligned}
\mathbb E\|Z\|^2
&\le e^{8mp_L}\,[12+32dmp_L]R^2\\
&\le e^{1/(16d)}(12+1/4)R^2\\
&\le e^{1/32}(49/4)R^2<13R^2.
\end{aligned}
\tag{NC38}
$$

The budget is $L$ times (NC32) with $C=B_0/L$, so it is at most $8B_0/63$ for every path. No expected-budget substitution is used. The bound also implies a finite deterministic output bound $\|Z\|^2<17dR^2$, though only the second moment is needed.

The constants are deliberately conservative. Exact binomial tails may permit a smaller $L$, including $L=1$ when the raw noise is already sufficiently small. Such optimizations are not required for the displayed theorem.

## 6. Unknown-mean covariance for every sample size

For each sample $X_i$, run **two fully independent encodings**, $Z_i^{(1)}$ and $Z_i^{(2)}$. This includes independent rotations, ideal-tree seeds, majority noises and inverse-correction coins, conditional on $X_i$. Independent dithers with a shared rotation are insufficient for the moment-product proof.

Two encodings have query cap

$$
2Lm\le4AL\le16\rho^{-2}A\log(256dA)
\tag{NC39}
$$

and every sample's offset cost is at most $16B_0/63< B$. This proves the acquisition and budget claims in (NC2).

Pair independent samples. For $j=1,\ldots,N=\lfloor n/2\rfloor$, define

$$
U_j=Z_{2j-1}^{(1)}-Z_{2j}^{(1)},
\qquad
V_j=Z_{2j-1}^{(2)}-Z_{2j}^{(2)},
\qquad
H_j=\frac{U_jV_j^\top+V_jU_j^\top}{4}.
\tag{NC40}
$$

Conditional on $X=x,X'=x'$, $U_j,V_j$ are independent and each has mean $x-x'$. Hence

$$
\mathbb E H_j
=\frac12\mathbb E[(X-X')(X-X')^\top]=\Sigma(P).
\tag{NC41}
$$

By conditional unbiasedness and (NC37),

$$
\mathbb E[\|U_j\|^2\mid x,x']
=\mathbb E\|Z(x)\|^2+\mathbb E\|Z(x')\|^2-2x^\top x'
\le28R^2,
\tag{NC42}
$$

and the same bound holds for $V_j$. Since
$\|H_j\|_F\le\|U_j\|\|V_j\|/2$, conditional independence gives

$$
\mathbb E\|H_j\|_F^2\le196R^4.
\tag{NC43}
$$

The $H_j$ are independent across disjoint sample pairs. Their average is unbiased, so

$$
\mathbb E\left\|\frac1N\sum_{j=1}^N H_j-\Sigma(P)\right\|_F^2
\le\frac{196R^4}{N}\le\frac{588R^4}{n},\qquad n\ge2.
\tag{NC44}
$$

At $n=1$, use the zero matrix; $\operatorname{tr}\Sigma(P)\le R^2$ gives risk at most $R^4$. The full-data lower bound in the Supplement, Part II, Section 4, obtained from $(1-p)\delta_0+(p/2)(\delta_{Re_1}+\delta_{-Re_1})$, still gives order $R^4/n$. Thus the **statistical rate** is minimax optimal, while no matching claim is made for the noisy query cap.

One compiled encoding per sample also gives an unbiased empirical or population mean estimate with squared Euclidean risk at most $13R^2/n$. Projection of the covariance estimate onto PSD matrices of trace at most $R^2$ can reduce loss, but the projected estimate need not remain unbiased.

## 7. Distinction from exact Gaussian simulation

The preceding output is a signed statistical estimator. Its negative weights are intrinsic to (NC11). It is not a positive probability kernel equal to the original tree's law. The a.s.-finite BSC support-equivalence result in Part B rules out exact reconstruction of a nonconstant deterministic sign, regardless of repetitions with finite or infinite expectation. Fixed-depth BSC protocols also have bounded pairwise output likelihood ratios, whereas two distinct Gaussian translates have unbounded ratios. Consequently the finite compiler cannot be reinterpreted as an exact Gaussian sampler.

In particular the noisy Gaussian lower bound

$$
\mathbb E_xN\ge\frac{\|x-x'\|^2}{2s^2D_\varepsilon},
\qquad
D_\varepsilon=(1-2\varepsilon)\log\frac{1-\varepsilon}{\varepsilon},
\tag{NC45}
$$

and its $2R^2/(s^2D_\varepsilon)$ endpoint specialization are **not** matched here. The mean/covariance result is compatible with that lower bound because it preserves specific moments at bounded variance, rather than every decision problem in the Gaussian experiment.

## 8. Prior work and claim boundary

The following primary sources identify the established ingredients and the scope of the comparison.

- **[NDRT13]** Nagarajan Natarajan, Inderjit S. Dhillon, Pradeep Ravikumar, Ambuj Tewari, *Learning with Noisy Labels*, NeurIPS 2013. Section 3, Lemma 1 gives an unbiased inverse-noise loss correction; its symmetric binary specialization is exactly the local matrix inverse used here. This source supports attribution of the local algebra, not the present affine-offset budget theorem. [Publisher record](https://proceedings.neurips.cc/paper/2013/hash/3871bd64012152bfb53fdf04b401193f-Abstract.html), [paper](https://proceedings.neurips.cc/paper_files/paper/2013/file/3871bd64012152bfb53fdf04b401193f-Paper.pdf).
- **[TBG17]** Kristan Temme, Sergey Bravyi, Jay M. Gambetta, *Error Mitigation for Short-Depth Quantum Circuits*, Physical Review Letters 119, 180509 (2017), DOI [10.1103/PhysRevLett.119.180509](https://doi.org/10.1103/PhysRevLett.119.180509). The quasiprobability section, equations (7)--(10), represents an ideal operation as a signed mixture of noisy ones, gives an unbiased signed estimator, and identifies squared coefficient mass as variance overhead. Supplement Section IV describes composition of such representations. The comparison concerns these formulas and their composition, rather than the supplementary examples. This is the correct attribution for probabilistic inverse-channel cancellation. [Author preprint](https://arxiv.org/pdf/1612.02058).
- **[FRPU94]** Uriel Feige, Prabhakar Raghavan, David Peleg, Eli Upfal, *Computing with Noisy Information*, SIAM Journal on Computing 23(5), 1001--1018 (1994), DOI [10.1137/S0097539791195877](https://doi.org/10.1137/S0097539791195877). Section 1.1 explicitly records majority compilation of a depth-$m$ noiseless tree with $O(m\log(m/\delta))$ noisy queries to make its failure probability small. The comparison concerns the model and Section 1.1, rather than later problem-specific lower bounds. That result is an approximate-correctness statement; the exact expectation here additionally uses signed cancellation. [Paper copy](https://cadmo.ethz.ch/education/lectures/HS18/SAADS/papers/computing_noisy_information.pdf).

Independent calibrated stochastic bit flips and adversarial angular perturbations define different access models. The present construction retains exact real directions, whereas angular perturbations may move the queried hyperplanes themselves. It adds a constructive all-$n$ guarantee with a deterministic depth cap and a hard offset budget. It does not establish robustness to finite normal precision, adversarial flips, or a changing unknown channel. Generic noise inversion and generic repetition must not be promoted as new inventions.

The construction gives a shared-calibration comparator encoder whose exact unbiased statistical utility survives the stated independently corrupted response interface, with explicit acquisition overhead and every-path resource accounting.

## 9. Algebraic checks and limitations

The mathematical proofs above carry the claims. The companion finite-tree diagnostic performs exact rational enumeration for three full or variable-depth trees, with 576 truth-assignment/noise cases, 4,352 terminal inverse identities, 576 vector-mean identities and 576 checks of the coupling second-moment inequality. The documented noise cases are $p\in\{1/8,1/32,1/128,49/100\}$. These finite algebra checks do not verify the geometric offset budget or replace the general proofs. The noncircular parameter inequalities in Lemma NC-D are proved directly above.

The main limitations are known independent noise, exact real command/seed access, unrestricted signed decoded values, and the absence of a matching noisy acquisition lower bound. Finite majority voting is used only to reduce the response-error probability; exact unbiasedness follows from the subsequent signed correction.


# Supplement: established finite-depth scale and covariance inference

The following self-contained results describe the established finite-depth statistical experiment with all assumptions and proofs included. They are not counted as new results of Parts A--C. Their fixed worst-path depth is distinct from the expected-depth guarantees of the exact experiment compilers. The Gaussian scale parameter sigma in the supplement is different from smoothing noise s in Part B.

## Supplementary abstract

We study statistical inference when a held vector can be accessed only through adaptive affine halfspace comparisons with unit normals. Every comparison, including a homogeneous one, counts toward a worst-path depth cap; the sum of absolute normalized thresholds on every sample path is at most a prescribed positive budget B. For an isotropic Gaussian vector in dimension d>=2, we construct a deterministic tree that retains a constant fraction of the full scale Fisher information and attains the full-data scale-risk order for every sample size using O(d+log(1/B)) comparisons. Its actual finite-experiment mean is inverted, so there is no fixed quantization-bias floor. A matching information lower bound shows that the query order is optimal for retaining a fixed fraction of full scale information.

We also give a randomized comparator implementation that is exactly conditionally unbiased for every vector in a radius-R ball and has a dimension-independent second moment. Only one finely localized coordinate ratio pays the small-threshold precision cost; paired common-dither comparisons cancel its unknown residual. Two conditionally independent encodings and independent sample pairs estimate the central covariance of any bounded Borel law, with completely unknown mean, at risk at most 432 R^4/n using at most 8d-2+2 ceil(log2(32 R d^(3/2)/B)) comparisons per sample. The cap is independent of n. A product-sign information lower bound and a full-dimensional radial coupling lower bound prove that, for any fixed admissible risk factor, the smallest cap supporting the full-data covariance-risk order uniformly over sample sizes has order d+log(R/B). Both lower arguments permit interleaving between samples.

These are query-complexity statements for an exact comparison model. They do not establish a physical energy law, robustness to inaccurate normals, an efficient exact Gaussian calibration algorithm, or a complete minimax surface below the full-risk threshold. Random rotation, unbiased compression, conditional-score bounds and covariance cross moments are established ingredients; the new conclusions concern their implementation and optimal acquisition cost under a hard pathwise threshold budget.

# 1. Experiment, baseline and contribution

The encoder holds a sample x in R^d but can access it only through bits

$$Y=\mathbf 1\{a^\top x\le b\},\qquad \|a\|_2=1.$$

The current command is a function of the previous transcript and any parameter-independent random seed. No analog norm, coordinate value or extra scalar scale is supplied to the encoder or decoder. Choosing real coefficients, evaluating known functions and retaining the analog sample between queries are permitted. Their numerical precision, running time, memory and physical cost are outside the charged resource model. Every possible execution path must obey the query and absolute-threshold caps. Zero-threshold queries count as comparisons. The seed is public side information independent of the unknown distribution; seed bits and coefficient descriptions are not counted as response bits. Thus a comparison count is not a total digital-message-length claim.

For Gaussian scale estimation, X is N_d(0,sigma^2 I_d), sigma belongs to [5/4,7/4], and 0< B<=1. For arbitrary bounded-law covariance, the class contains all Borel probability laws in the closed radius-R Euclidean ball, R>0, d>=2, and 0< B<=R. Loss is squared Frobenius covariance error. The latter class includes unknown means, singular laws and atoms, including at the origin.

Earlier comparison results concern the exact planar depth law, finite-direction restrictions, unrestricted-finite-depth experiment approximation and the rank information ceiling. Results for adversarial angular perturbations use a different model without a common query cap. The supplementary constructions address two finite-acquisition gaps: repeated high-dimensional calibration cost and dependence of vector-reconstruction accuracy on the final sample size.

| Question under the same exact comparator access | Comparison baseline | Result in this supplement |
| --- | --- | --- |
| Full-dimensional isotropic Gaussian scale information | O(d log(d/B)) comparisons through separate planar blocks | O(d+log(1/B)); matching order for a fixed fraction of full information |
| Full-data statistical risk from finite comparison depth | Reconstruction/experiment approximation with accuracy chosen using n | Exact unbiased bounded-vector encoding and covariance risk O(R^4/n), with depth independent of n |
| Bounded central covariance, unknown mean | No sharp common finite-depth threshold | A matching uniform-in-n query threshold of order d+log(R/B), with constants specified by the risk factor |

The comparisons are between mathematical resource classes. A statement of improved complexity does not imply a faster practical device: exact near-tangent normals have an increasing precision requirement when B decreases.

## 1.1. Relation to one-bit sensing and quantization

Dirksen, Maly and Rauhut [DMR22] estimate Gaussian correlations from one-bit coordinates and general subgaussian covariances with independent dithering and two bits per entry. Their operator-norm results make clear that low-bit covariance recovery itself is established. Dirksen and Maly [DM24] further study data-driven dithering. Our bounded-law theorem uses Frobenius risk and a different acquisition constraint; it is not an improvement of their operator-norm theorem under identical assumptions.

Adaptive binary recovery and norm estimation are also established [BFNPW17, KSW16]. Comparison-limited vector quantization already separates physical comparison counts from output codebook size [CR19]. Barnes, Han and Ozgur [BHO20] develop conditional-score and interactive communication information lower bounds. We reproduce the specialized score argument needed here rather than claiming a new general inequality.

Random rotation and unbiased compression with dimension-stable error are direct antecedents [SYKM17, DRIVE21, EDEN22, LV10]. DRIVE uses a scale computed from the full input and its rotated l1 norm; EDEN and Kashin-based constructions likewise permit analog preprocessing absent from our comparison-only interface. Recent DASHQuant [DASH26] further improves randomized-Hadamard quantization. Random rotation, a concentrated l1 statistic, unbiasedness, stochastic rounding and a constant second moment are therefore not independent novelty claims. What the present proofs add is a legal realization from affine bits alone with a hard sum of normalized offsets, together with matching acquisition-cost statements. Both unknown-mean covariance and the lower threshold are stated and proved here; they are not inferred from low-bit mean estimation by a title-level analogy.

The bibliography identifies official proceedings, publisher records and author manuscripts. For some historical neighboring papers, the available comparison is limited to their abstracts. No worldwide priority or external peer-review certification is asserted. The theorems below do not depend on the prior publication of an identically formulated open problem.

# Part I. Gaussian scale recovery with one calibration cost

## G1. Explicit Gaussian comparison theorem

Let `X ~ N_d(0, sigma^2 I_d)`, with `5/4 <= sigma <= 7/4`, and let `0 < B <= 1`. Each affine comparison uses a unit normal, may depend on earlier bits from the same sample, and charges the absolute threshold. Every execution path must have total charge at most B. The comparison count includes all zero-threshold queries.

Choose any even integer `2 <= r <= d` and define

$$
\epsilon_r=\frac1{32\sqrt r},\qquad M=4,
$$
$$
q_r=\left\lceil\log_2\frac{2M}{\epsilon_r}\right\rceil
    =\left\lceil\log_2(256\sqrt r)\right\rceil,
$$
$$
\kappa=\frac{B}{q_rM\sqrt r},\qquad
k_r(B)=\left\lceil\log_2\frac{4M}{\kappa\epsilon_r}\right\rceil
      =\left\lceil\log_2\frac{2048q_rr}{B}\right\rceil,
$$
$$
Q_r(B)=r+k_r(B)+q_r. \tag{G-2.1}
$$

**Theorem G1 (finite-depth dimension recovery).** There is one deterministic parameter-independent tree of depth at most `Q_r(B)` and pathwise offset budget at most B, with a decoder `A: transcript -> [0,4]`, such that, uniformly over the scale interval,

$$
\operatorname{Var}_\sigma(A)\le\frac3r,
\qquad g_{r,B}'(\sigma)\ge\frac14,
\qquad g_{r,B}(\sigma):=\mathbb E_\sigma A. \tag{G-2.2}
$$

Consequently its one-sample log-scale Fisher information satisfies

$$
\frac{25}{768}r\le I_\eta(T)\le2r,
\qquad \eta=\log\sigma. \tag{G-2.3}
$$

Repeat this same tree independently on n samples. Clip their average decoded value to `g_{r,B}([5/4,7/4])` and invert the known strictly increasing function `g_{r,B}`. The resulting estimator obeys

$$
\sup_\sigma\mathbb E_\sigma(\widehat\sigma-\sigma)^2
   \le\frac{48}{nr},
$$
$$
\sup_\sigma\mathbb E_\sigma
 \|\widehat\sigma^2I_d-\sigma^2I_d\|_F^2
 \le \min\left\{\frac94d,\frac{588d}{nr}\right\}. \tag{G-2.4}
$$

The normal choices are exact, the full sample is retained during its queries, and computation is not charged. No noisy-normal, arbitrary-covariance, unknown-mean or hardware claim is made by this theorem.

### Exact count and order

The count in (G-2.1), rather than an unspecified asymptotic depth, is the primary claim. In particular

$$
Q_r(B)\le r+\log_2(1/B)
 +\tfrac32\log_2 r+\log_2\!\left(9+\tfrac12\log_2r\right)+21.
\tag{G-2.5}
$$

This is `O(r + log(1/B))` for all even `r>=2`. Taking the largest even r at most d gives full-dimensional information and full-data isotropic risk order at depth `O(d + log(1/B))`. The separate-planar-block construction has sufficient depth `O(d log(d/B))`.

## 3. The tree, with a pathwise proof

Only the first r coordinates are used. Write `r=2h`. Query each coordinate sign at threshold zero. Set `s_i=+1` when `X_i>0` and `s_i=-1` otherwise. The tie convention is harmless even for the deterministic encoding claim because `s_i X_i=|X_i|` at zero.

In the coordinate subspace define

$$
u=\frac1{\sqrt r}(s_1,\ldots,s_r),\qquad
v=\frac1{\sqrt r}(s_1,\ldots,s_h,-s_{h+1},\ldots,-s_r).
\tag{G-3.1}
$$

Both are unit vectors and they are orthogonal. Put

$$
y=u^\top X=\frac{\|X_{1:r}\|_1}{\sqrt r},\qquad z=v^\top X.
$$

Then `|z|<=y`. If `y>0`, the ratio `t=z/y` belongs to `[-1,1]`.

### Zero-threshold ratio localization

At the midpoint c of the current interval in `[-1,1]`, query

$$
\left\langle\frac{v-cu}{\sqrt{1+c^2}},X\right\rangle\le0.
\tag{G-3.2}
$$

For `y>0` this is exactly `t<=c`. After `k=k_r(B)` steps, the interval midpoint `t_0` satisfies

$$
|t-t_0|\le2^{-k}\le\frac{\kappa\epsilon_r}{4M}.
\tag{G-3.3}
$$

The interval algorithm is defined on every bit string and always returns `t_0 in [-1,1]`. At `X_{1:r}=0` it need not estimate a meaningful ratio, but the later projection is zero and the encoding conclusion remains valid.

### Common attenuated projection

Define the branch-known unit normal

$$
a=\frac{(\kappa-t_0)u+v}{D},\qquad
D=\sqrt{1+(\kappa-t_0)^2}.
\tag{G-3.4}
$$

For `y>0`, put `e=(t-t_0)/kappa`; then

$$
a^\top X=\frac{\kappa y}{D}(1+e),
\qquad |e|\le\frac{\epsilon_r}{4M}<1.
\tag{G-3.5}
$$

Let

$$
S(X)=\frac{\|X_{1:r}\|_1}{r}=\frac y{\sqrt r}.
$$

Now carry out q ordinary bisection comparisons on the range `[0,M]`. If the current midpoint is `w in [0,M]`, use the normal a and threshold

$$
b_w=\frac{\kappa\sqrt r}{D}\,w. \tag{G-3.6}
$$

The returned bit is exactly the comparison `(1+e)S(X)<=w`. All the positive thresholds obey

$$
0\le b_w\le\kappa\sqrt r M=\frac Bq,
$$

because `D>=1`. Thus q radial comparisons cost at most B on **every possible path**, including impossible histories and arbitrarily large inputs. Earlier comparisons cost zero. The total depth is `r+k+q`.

Return the midpoint of the final bracket as A. For any nonnegative real argument w, bisection on `[0,M]` gives a midpoint within `M/2^(q+1)` of `min(w,M)`, including the saturated case `w>M`. Therefore, when `y>0`,

$$
|A-\min((1+e)S,M)|\le\frac M{2^{q+1}}
\le\frac{\epsilon_r}{4}.
\tag{G-3.7}
$$

For all `S>=0` and `e>-1`,

$$
|\min((1+e)S,M)-\min(S,M)|\le M|e|.
\tag{G-3.8}
$$

To check (G-3.8), for `S<=M` use the 1-Lipschitz property of clipping; for `S>=M`, the difference is zero if `e>=0`, while for `e<0` it is at most `M-(1+e)M`. Combining (G-3.3), (G-3.7) and (G-3.8) proves

$$
\boxed{|A(X)-T(X)|\le\epsilon_r/2\le\epsilon_r
\quad\hbox{for every }X\in\mathbb R^d,\qquad
T(X)=\min\!\left(\frac{\|X_{1:r}\|_1}{r},4\right).}
\tag{G-3.9}
$$

At `y=0`, all the radial comparisons have answer one and their output is at most `epsilon_r/4` from zero, so (G-3.9) also holds there. This is a deterministic all-input guarantee, not a typical-event assertion. In particular there is no anchor-rejection or tail-failure probability in the risk analysis.

## 4. Variance and the exact mean calibration

Write `X_{1:r}=sigma G`, with independent standard Gaussian coordinates, and set

$$
V_r=\frac1r\sum_{i=1}^r|G_i|,\qquad
\mu=\sqrt{2/\pi}.
$$

Then

$$
\mathbb E V_r=\mu,\quad
\operatorname{Var}V_r=\frac{1-2/\pi}{r},\quad
\mathbb E V_r^2\le1. \tag{G-4.1}
$$

The ideal statistic is `T=min(sigma V_r,4)`. Clipping is 1-Lipschitz, and the independent-copy expression for variance implies

$$
\operatorname{Var}_\sigma T
\le\frac{\sigma^2(1-2/\pi)}r. \tag{G-4.2}
$$

Its mean derivative is, by dominated differentiation,

$$
h_r'(\sigma)=\mathbb E[V_r\mathbf1\{\sigma V_r<4\}],
\qquad h_r(\sigma)=\mathbb E\min(\sigma V_r,4).
\tag{G-4.3}
$$

The event of equality has probability zero. Since `4/sigma>=16/7>2`,

$$
h_r'(\sigma)\ge\mathbb E[V_r\mathbf1\{V_r\le2\}]
\ge\mu-\tfrac12\mathbb E V_r^2
\ge\mu-\tfrac12. \tag{G-4.4}
$$

The last step used `V 1{V>2}<=V^2/2`.

Both A and T are bounded, parameter-independent functions of X. Their Gaussian expectations can be differentiated under the density. The sigma score of the r-dimensional Gaussian input is

$$
\dot\ell_\sigma(X)=\frac{\|X_{1:r}\|_2^2-r\sigma^2}{\sigma^3},
\quad\mathbb E_\sigma\dot\ell_\sigma=0,
\quad\mathbb E_\sigma\dot\ell_\sigma^2=\frac{2r}{\sigma^2}.
\tag{G-4.5}
$$

Here A uses only the first r coordinates, so the r-dimensional score is the correct one; no ambient d factor is incurred. Cauchy--Schwarz and (G-3.9) give

$$
|g_{r,B}'(\sigma)-h_r'(\sigma)|
=|\mathbb E_\sigma[(A-T)\dot\ell_\sigma]|
\le\epsilon_r\frac{\sqrt{2r}}\sigma
\le\frac{\sqrt2}{40}. \tag{G-4.6}
$$

Consequently

$$
g_{r,B}'(\sigma)\ge\sqrt{2/\pi}-\frac12-\frac{\sqrt2}{40}>\frac14.
\tag{G-4.7}
$$

For example, `sqrt(2/pi)>79/100` and `sqrt(2)<36/25` already prove the final strict inequality. This verifies monotonicity of the **actual finite transcript mean**, rather than of an ideal unquantized statistic.

Finally,

$$
\operatorname{Var}_\sigma A
\le2\operatorname{Var}_\sigma T+2\mathbb E_\sigma(A-T)^2
\le\frac{2(49/16)(1-2/\pi)+2/1024}{r}
<\frac3r. \tag{G-4.8}
$$

This proves (G-2.2). Differentiation is justified despite the discontinuous tree decoder: the decoder is bounded and independent of sigma, and the Gaussian density derivative has an integrable envelope on the compact scale interval.

### Why exact mean inversion matters

Dividing A by the unquantized mean coefficient mu would leave a fixed quantization bias. Such a bias can dominate `1/(nr)` as n grows. Instead define `g_{r,B}` from the actual legal finite tree, including its exact normals and thresholds. It is a known finite sum of Gaussian polyhedral-cell probabilities weighted by decoder values. No unobserved random radius, unknown device gain or parameter-dependent oracle is supplied to the estimator. Computational efficiency of evaluating this function is not asserted.

## 5. Information and risk

Let `s_sigma(T)` be the observed transcript score. It is the conditional expectation of (G-4.5) given the transcript. Hence

$$
g_{r,B}'(\sigma)=\operatorname{Cov}_\sigma(A,s_\sigma(T)).
$$

Cauchy--Schwarz, (G-4.7) and (G-4.8) yield

$$
I_\sigma(T)\ge\frac{(g_{r,B}')^2}{\operatorname{Var}A}\ge\frac r{48}.
$$

Thus `I_eta=sigma^2 I_sigma>=25r/768`. The upper bound `I_eta<=2r` is ordinary data processing from the r Gaussian coordinates. This particular upper bound does not require the adaptive rank cap.

For the risk statement let `bar A=n^{-1} sum A_i`, let `Pi` be Euclidean projection onto the interval `g_{r,B}([5/4,7/4])`, and set

$$
\widehat\sigma=g_{r,B}^{-1}(\Pi\bar A).
$$

Because `g_{r,B}'>=1/4`, its inverse is 4-Lipschitz. Projection cannot increase distance to `g_{r,B}(sigma)`. Independence across samples therefore gives

$$
\mathbb E_\sigma(\widehat\sigma-\sigma)^2
\le16\mathbb E_\sigma|\bar A-g_{r,B}(\sigma)|^2
\le\frac{48}{nr}.
\tag{G-5.1}
$$

Both scales are in `[5/4,7/4]`, so `|sigmahat^2-sigma^2|<=(7/2)|sigmahat-sigma|`, giving the second constant in (G-2.4). The covariance parameter interval has width 3/2, which gives the first bound in (G-2.4). All sample sizes, including n=1, are covered.

## 6. Comparison-count consequences and remaining scope

The information cap I_eta(T)<=2 min(d,m), justified also for interleaving below, makes order d comparisons necessary for one-sample scale information of order d. The following first-divergence coupling also makes a logarithmic budget overhead necessary.

For a tree of depth m and path budget B, the sum of absolute thresholds over all its internal nodes is at most `2^(m-1) B`. Coupling `X=sigma G` and `X'=sigma'G`, the first differing answer must be at a common reached node, and a standard normal projection must lie between its two scaled thresholds. A union bound and the bounded univariate Gaussian density give

$$
\operatorname{TV}(P_\eta^T,P_{\eta'}^T)
\le C\,2^mB\,|\eta-\eta'|. \tag{G-6.1}
$$

This bound is dimension independent. The sum is over **all installed nodes**, not a single realized path. Random seeds can be conditioned upon. Conditional coupling iterated over n samples gives the same estimate with n times its right side, including between-sample predictable choice of tree.

The resulting isotropic covariance minimax lower bound is

$$
\mathcal R_{n,d,m}(B)
\ge c d\min\left\{1,\frac1{n^2 2^{2m}B^2}\right\}. \tag{G-6.2}
$$

The information cap separately yields

$$
\mathcal R_{n,d,m}(B)
\ge c d\min\left\{1,\frac1{n\min(d,m)}\right\}. \tag{G-6.3}
$$

At n=1, any uniform constant-factor full-data risk guarantee as d grows forces `m>=c d` and `2^m B>=c sqrt(d)`. In particular its necessary query order is at least `d+log(1/B)` up to fixed constants (the sum and maximum differ by at most two). The construction above meets that order. For fixed small d and a very loose allowed constant factor, a constant-risk estimator already counts as a constant-factor n=1 guarantee; thus the necessity should be stated either in the growing-d regime, in terms of nontrivial risk constants, or for uniform full-data guarantees over all sample sizes. It should not be advertised as an exact finite `(d,m,B)` threshold.

The conclusions are the construction (G-2.1)--(G-2.4) and the explicit lower bounds (G-6.2)--(G-6.3). They close the multiplicative-versus-additive query-cost gap for the full-dimensional regime. They do **not** provide a matched formula throughout the sparse-depth transition; no such formula is asserted.

### 6.1. A matched full-information comparator-complexity corollary

There is also an information formulation with no sample-size qualification. Appendix A proves the radial information bound by summing contributions from individual cuts. It establishes, for each normalized threshold `|b_j|<=1`, an angularly averaged binary-cut contribution at most `C sqrt(d) |b_j|`. Its partition lemma then sums those contributions. Therefore the same proof gives

$$
I_\eta(Y_{\mathcal A})\le C\sqrt d\sum_j|b_j|
\tag{G-6.4}
$$

for any finite arrangement whose **individual** threshold magnitudes are at most one; no bound of one on their sum is needed. This is an extension of that bound's stated range by direct inspection of its proof, not an unsupported substitution into its original `sum |b_j|<=1` statement.

Given a deterministic adaptive tree, form the simultaneous arrangement of all its installed internal-node comparisons. That arrangement determines the tree transcript. Every node threshold is at most B, and their sum is at most `2^(m-1)B`. Thus

$$
I_\eta(T)\le
\min\{2\min(d,m),\ C\sqrt d\,2^mB\}. \tag{G-6.5}
$$

For randomized trees, reveal the parameter-independent seed and average the same bound. Together, the two ingredients give the necessity counterpart of Theorem G1.

Define `m_full(d,B)` to be the least depth of a legal protocol for which

$$
\inf_{5/4\le\sigma\le7/4}I_{\log\sigma}(T)\ge d/100.
$$

**Corollary G2.** For every `d>=2` and `0< B<=1`,

$$
c\{d+\log_2(1/B)\}\le m_{\rm full}(d,B)
\le C\{d+\log_2(1/B)\}. \tag{G-6.6}
$$

Constants c and C are numerical; this is an order result, not an exact minimum count.

**Proof.** For sufficiency use `r=2 floor(d/2)>=d/2`. Theorem G1 gives information at least `25d/1536>d/100`. Its explicit depth bound is at most a numerical constant times `d+log2(1/B)`.

For necessity the first term of (G-6.5) implies `m>=d/200`. The second implies

$$
m\ge \log_2(1/B)+\tfrac12\log_2d-\log_2(100C).
$$

If `log2(1/B)` exceeds twice the positive part of the last constant, this bounds m below by a constant times `log2(1/B)`; otherwise that logarithm is bounded by a numerical constant and the `d/200` bound, with `d>=2`, absorbs it after decreasing c. Taking the larger of the two bounds proves (G-6.6). All constants remain uniform over d and B. QED.

The fixed fraction `1/100` is chosen only to sit below the explicit construction's lower bound. This theorem neither proves near-lossless Fisher efficiency nor resolves the entire subthreshold information curve.


### Interleaved protocols in the lower bounds

The coupling bound for n observations remains valid for arbitrary interleaving by the one-sample hybrid-tree argument proved in Part III. For the information bound, augment every queried sample projection by its exact real value. Conditional on all previous real projections, different samples retain independent isotropic Gaussian residuals in their unobserved orthogonal complements. A newly reached normal either lies in the known span or reveals one fresh Gaussian innovation with log-scale information 2. At most min(d,m) innovations arise per sample. Thus the full interleaved transcript has information at most 2n min(d,m). Both lower mechanisms therefore cover arbitrary interleaving without assuming that a conditionally truncated sample is still an unconditioned Gaussian.

For completeness, the two-point conversion in (G-6.2) takes a log-scale separation
$\Delta=c\min\{1,(n2^mB)^{-1}\}$ inside the fixed parameter interval, so total variation is bounded away from one. The squared covariance separation is comparable to $d\Delta^2$. For (G-6.3), take
$\Delta=c\min\{1,[n\min(d,m)]^{-1/2}\}$ and use the quadratic-mean differentiable Gaussian experiment bound
$H^2(P_\eta^T,P_{\eta+\Delta}^T)\le \Delta^2\sup_u I_u(T)/4$, followed by the two-point testing inequality. Data processing preserves quadratic-mean differentiability for the fixed parameter-independent transcript kernel. Universal constants absorb the chosen Hellinger normalization.
These formulas with a denominator min(d,m) use m>=1. If m=0, the transcript has no sample information and the minimax covariance risk is of order d; equivalently interpret the capped inverse in (G-6.3) as one when its denominator is zero.

# Part II. Finite unbiased comparison encoding and central covariance

## C1. Finite-query covariance theorem

Let d >= 2, R > 0, 0 < B <= R, and let P be any Borel probability law supported by the closed Euclidean ball of radius R in R^d. The mean is completely unknown. An exact query returns

$$
Y=\mathbf 1\{a^\top x\le b\},\qquad \|a\|=1.
$$

The held sample may be queried repeatedly. Every realized path has a hard budget on the sum of absolute normalized offsets. All queries, including zero-offset queries, count toward the bit/depth cap. Parameter-independent real-valued random seeds, known to the decoder, are allowed, as in the preceding experiment.

Define

$$
\lambda=\frac{B}{32dR},\qquad
q=\left\lceil\log_2\frac{\sqrt d}{\lambda}\right\rceil,
\qquad m_0=8d-2+2q.
\tag{C-1}
$$

**Theorem C1 (finite-query bounded covariance).** At most m_0 queries per sample, with total offset cost at most B on every path, suffice for an estimator of the centered covariance satisfying

$$
\sup_{P:\,P(B_R)=1}
\mathbb E_P\|\widehat\Sigma-\Sigma(P)\|_F^2
\le \frac{432R^4}{n}\quad(n\ge2).
\tag{C-2}
$$

At n=1 the zero estimator has risk at most R^4. Conversely the full-data experiment already has minimax risk at least c R^4/n for a numerical c>0. Thus the statistical minimax order R^4/n is attained with

$$
m_0=O\!\left(d+\log(R/B)\right),
\tag{C-3}
$$

with no dependence of the query cap on n. This is an actual finite randomized comparator protocol, not an equality of infima as depth tends to infinity.

The reconstruction-based exact-comparator approach approximates individual vectors to tolerance epsilon and then takes epsilon or total-variation error to zero; its covariance-rate consequence requires an n-dependent precision. The robustness approach based on directional nets permits an arbitrarily large finite net. The present argument instead builds an exactly conditionally unbiased stochastic vector with a uniformly bounded second moment. No vanishing deterministic reconstruction bias remains to be paid for with log n queries. Only one coordinate ratio, rather than every directional coordinate, must absorb the log(R/B) precision expense.

The encoding mechanism is a comparator implementation: one finely located almost tangent reference plus paired importance-dither queries. Unbiased stochastic quantization, random rotations, and empirical-moment estimation are established ingredients and must not be counted as separate inventions.

## 2. A finite unbiased encoder

We first construct one random output Z from one held x with ||x|| <= R. It uses at most

$$
m_1=4d-1+q
\tag{C-4}
$$

queries and offset cost less than B/7. It satisfies, for every fixed x,

$$
\mathbb E[Z\mid x]=x,
\qquad
\mathbb E[\|Z\|^2\mid x]\le 6R^2.
\tag{C-5}
$$

The expectation includes the random rotation and the dithers. The conditional moment bound does not assert a dimension-independent pointwise bound on the decoded norm.

### 2.1. Rotation, signs, and one pivot

Draw an independent Haar orthogonal matrix Q, known to the decoder, and write z=Qx. A query with normal u in the rotated coordinates is implemented in the original coordinates by the unit normal Q^T u. This does not affect normalized offset cost.

Use d zero-offset comparisons to obtain signs s_i, with a fixed zero convention, so s_i z_i=|z_i|. Use d-1 further homogeneous comparisons in a tournament to select a maximum-absolute-coordinate pivot j. The comparison of |z_i| and |z_j| is the linear comparison s_i z_i-s_j z_j <= 0; its nonzero normal is normalized without changing zero cost. Resolve ties by a fixed rule.

For z != 0 let M=|z_j|>0. Select any fixed index l != j. The scalar ratio r=z_l/M lies in [-1,1]. Perform q bisections of this interval, using the homogeneous comparisons

$$
z_l-cs_jz_j\le0.
\tag{C-6}
$$

Every normal is nonzero, including c=0. Let alpha be the midpoint of the final interval. Then

$$
|\alpha-r|\le2^{-q}\le\lambda/\sqrt d.
\tag{C-7}
$$

The decoder never divides by M; M is only used in the correctness proof.

Put

$$
\tau=e_l-\alpha s_je_j,
\qquad a=R/\sqrt d,
\qquad c_*=(\tau^\top z)/\lambda.
\tag{C-8}
$$

Because alpha belongs to [-1,1],

$$
1\le\|\tau\|\le\sqrt2,
\qquad |\tau^\top z|\le M\lambda/\sqrt d\le\lambda a,
\qquad |c_*|\le a.
\tag{C-9}
$$

When x=0, all comparisons and the tie rules are well-defined, even though the proof variable r is not. In that case tau^T z=0 directly, so (C-9) still holds. Thus no exclusion of atoms at zero is needed.

### 2.2. Paired importance dithering

Let

$$
f(t)=\frac{\exp[-t^2/(16a^2)]}{J},\qquad
J=\int_{-2R}^{2R}\exp[-t^2/(16a^2)]\,dt,
\qquad -2R\le t\le2R.
\tag{C-10}
$$

This density depends only on known d,R, not on x or P. For each i draw T_i from f. Use the **same T_i for the two queries**

$$
a_i^\pm=\frac{\tau\pm\lambda e_i}{\|\tau\pm\lambda e_i\|},
\qquad
b_i^\pm=\frac{\lambda T_i}{\|\tau\pm\lambda e_i\|}.
\tag{C-11}
$$

The actual returned bits are exactly

$$
Y_i^\pm
=\mathbf1\{c_*\pm z_i\le T_i\}.
\tag{C-12}
$$

Set

$$
W_i=\frac{Y_i^- -Y_i^+}{2f(T_i)},
\qquad Z=Q^TW.
\tag{C-13}
$$

Since |c_*| <= a and |z_i| <= R, both endpoints c_* +/- z_i belong to [-2R,2R]; here d>=2. Direct integration gives

$$
\mathbb E[W_i\mid Q,x]
=\frac12\int_{-2R}^{2R}
\big[\mathbf1\{t\ge c_*-z_i\}-\mathbf1\{t\ge c_*+z_i\}\big]dt
=z_i.
\tag{C-14}
$$

This identity also covers negative z_i, and equals zero at z_i=0. Therefore E[Z|Q,x]=x, hence the first assertion of (C-5).

The common dither in (C-11) is essential for the second-moment estimate: the bit difference is zero outside the short interval between c_*-z_i and c_*+z_i. Two unrelated dithers do not produce this cancellation.

### 2.3. Uniform second moments after rotation

For a fixed Q and x, the paired-bit identity gives the exact formula

$$
\mathbb E[W_i^2\mid Q,x]
=\frac14\int_{c_*-|z_i|}^{c_*+|z_i|}\frac{dt}{f(t)}.
\tag{C-15}
$$

Also J <= 4 sqrt(pi) a. Since |c_*| <= a,

$$
\mathbb E[W_i^2\mid Q,x]
\le2\sqrt\pi\,a|z_i|
\exp\!\left(\frac{(|z_i|+a)^2}{16a^2}\right).
\tag{C-16}
$$

For a Haar rotation of any fixed ||x||<=R, put V=z_i/a. Then

$$
\mathbb E_Q V^2\le1,
\qquad
\mathbb E_Q e^{V^2/4}\le\sqrt2.
\tag{C-17}
$$

A self-contained proof of the second bound uses the sphere moments. If U is uniform on S^{d-1}, then

$$
\mathbb E U_i^{2k}
=\frac{1\cdot3\cdots(2k-1)}{d(d+2)\cdots(d+2k-2)}.
\tag{C-18}
$$

For example, write a standard Gaussian vector as independent radius times U, compare its even coordinate moments with its chi-square radial moments, and cancel. Thus E V^{2k} <= (2k-1)!!, because ||x||/R<=1. Summing the nonnegative power series gives

$$
\mathbb E e^{V^2/4}
\le\sum_{k\ge0}\frac{(2k-1)!!}{4^k k!}
=(1-1/2)^{-1/2}=\sqrt2.
$$

Using (|z_i|+a)^2 <= 2z_i^2+2a^2 and Cauchy-Schwarz in (C-16),

$$
\begin{aligned}
\mathbb E_{Q,T}W_i^2
&\le2\sqrt\pi e^{1/8}a^2\,
\mathbb E\big[|V|e^{V^2/8}\big]\\
&\le2\sqrt\pi e^{1/8}2^{1/4}a^2
<6a^2.
\end{aligned}
\tag{C-19}
$$

Summing coordinates and using orthogonality of Q proves E||Z||^2<=6R^2. No independence between c_* and z_i was assumed; (C-16) is uniform over every |c_*|<=a.

### 2.4. Every path satisfies the budget

By B<=R and d>=2, lambda<=1/64. Hence

$$
\|\tau\pm\lambda e_i\|\ge1-\lambda\ge63/64.
\tag{C-20}
$$

Every queried threshold in (C-11), for every random seed and every earlier bit path, obeys

$$
|b_i^\pm|\le\frac{2\lambda R}{1-\lambda}.
$$

The total nonzero-offset cost of one encoder is therefore bounded by

$$
\frac{4d\lambda R}{1-\lambda}
=\frac{B}{8(1-\lambda)}
\le\frac{8B}{63}<\frac B7.
\tag{C-21}
$$

The cost argument does not assume the input is in the target ball: alpha remains in [-1,1] and every sampled T_i remains in [-2R,2R] on all paths. The bounded input assumption is used for unbiasedness and moment control, not to rescue the budget.

The count is d sign queries + (d-1) pivot queries + q ratio queries + 2d dither queries = 4d-1+q. Each realized random seed defines a finite comparison tree with this same depth cap. As specified in the model, real direction and threshold description precision and arithmetic are not charged.

## 3. Unknown-mean central covariance without a reconstruction bias

For each sample X_i construct two encodings Z_i^(1),Z_i^(2), using **independent rotations, reference construction, and dithers**, conditionally independent given X_i. Two copies use at most m_0 queries and cost at most 16B/63 < B on every sample path.

It is insufficient for this proof to reuse one rotation and merely draw independent dithers: the bound (C-19) is averaged over rotations, and a conditional product of large second moments is not controlled by their separate averages.

Pair independent samples (X_{2j-1},X_{2j}), j=1,...,N with N=floor(n/2). Put

$$
U_j=Z_{2j-1}^{(1)}-Z_{2j}^{(1)},\qquad
V_j=Z_{2j-1}^{(2)}-Z_{2j}^{(2)},
$$

and

$$
H_j=\frac{U_jV_j^\top+V_jU_j^\top}{4}.
\tag{C-22}
$$

Conditional on the two original samples, U_j and V_j are independent and each has conditional expectation X_{2j-1}-X_{2j}. Consequently

$$
\mathbb E H_j
=\tfrac12\mathbb E[(X-X')(X-X')^\top]
=\Sigma(P).
\tag{C-23}
$$

This removes the mean without knowing it or estimating a nonlinear correction from the same noisy encoding.

By (C-5),

$$
\mathbb E[\|U_j\|^2\mid X,X']\le24R^2,
\qquad
\mathbb E[\|V_j\|^2\mid X,X']\le24R^2.
$$

Symmetrization does not increase Frobenius norm, so conditional independence yields

$$
\mathbb E\|H_j\|_F^2
\le\frac14\mathbb E[\|U_j\|^2\|V_j\|^2]
\le144R^4.
\tag{C-24}
$$

The H_j are independent across disjoint pairs. The average of the N matrices is unbiased and has risk at most 144R^4/N <= 432R^4/n for n>=2. If desired, projection onto the closed convex set of PSD matrices of trace at most R^2 cannot increase squared Frobenius loss, and bounds the output. Projection is not needed for the displayed proof.

The very same encoder also gives mean risk at most 6R^2/n by averaging one copy per sample. For a deterministic cloud x_1,...,x_n it estimates the empirical mean with the same bound, where expectation is solely over the encoder randomness.

## 4. Full-data statistical lower bound

This is a standard two-point argument, recorded to make the claim of statistical optimality precise. Let

$$
P_p=(1-p)\delta_0+\frac p2(\delta_{Re_1}+\delta_{-Re_1}),
\qquad \Sigma(P_p)=pR^2 e_1e_1^\top.
$$

Choose p_+/-=1/2 +/- epsilon with epsilon=1/(16 sqrt(n)). The full sample reveals the Bernoulli event X!=0; the conditional sign law supplies no additional p information. Therefore

$$
\chi^2(P_{p_+}\|P_{p_-})
=\frac{4\epsilon^2}{p_-(1-p_-)}
\le\frac4{63n}.
$$

The product total variation is less than 1/4, because its chi-square divergence is at most exp(4/63)-1<4/59. The squared covariance separation is 4 epsilon^2 R^4=R^4/(64n). The nearest-parameter testing argument then gives worst-case squared error at least

$$
\frac{\|\Sigma(P_+)-\Sigma(P_-)\|_F^2}{8}
(1-\operatorname{TV})
\ge\frac{3R^4}{2048n}.
\tag{C-25}
$$

This bound applies even with unquantized data, hence to every comparison protocol. Together with (C-2) it proves the R^4/n statistical rate for the displayed finite depth.


# Part III. Matching acquisition threshold for bounded covariance

## L1. Optimal threshold for all sample sizes

Fix a numerical constant K >= 432. Let m_K(d,beta) be the smallest nonnegative integer m with the following property: for every integer n >= 1, there exists a parameter-independent, possibly randomized and adaptive protocol using at most m affine comparisons of each held sample and a covariance estimator whose worst-case squared Frobenius risk over every Borel law in the radius-R ball is at most K R^4/n. Each normal is unit length, every sample's path satisfies sum |b_t| <= B, and beta=B/R belongs to (0,1]. Queries of different samples may be interleaved. Public randomness is independent of the data and is known to the decoder. Commands and stopping rules depend only on the existing transcript and that randomness. Exact real arithmetic and command precision are not charged.

The upper construction in Part II proves

$$
m_K(d,\beta)\le8d-2+2\left\lceil\log_2(32d^{3/2}/\beta)\right\rceil.
\tag{L1}
$$

We prove that for every fixed K >= 432 there is c_K>0 such that

$$
\boxed{c_K\{d+\log_2(1/\beta)\}\le m_K(d,\beta)
\le C\{d+\log_2(1/\beta)\},\quad d\ge2.}
\tag{L2}
$$

Constants may depend on the chosen risk factor K on the lower side. Taking K=432 gives one definite threshold with universal constants. This does not identify optimal leading constants or the entire risk surface below this threshold.

## 2. A communication lower bound that applies to arbitrary interleaving

Let D=d-1 and theta belong to [-1/2,1/2]^D. Let W_1,...,W_D be independent signs with E W_j=theta_j and let epsilon be an independent fair sign. Use the bounded distribution

$$
X=\frac R{\sqrt2}\left(\epsilon,\frac{\epsilon W_1}{\sqrt D},\ldots,
\frac{\epsilon W_D}{\sqrt D}\right).
\tag{L3}
$$

It satisfies ||X||=R and E X=0. Its covariance has

$$
\Sigma_{0j}=\frac{R^2\theta_j}{2\sqrt D}\quad(1\le j\le D).
\tag{L4}
$$

The observation X determines epsilon and W; no information is lost in this parametrization. Its score vector has independent, centered components

$$
S_j(W)=\frac{W_j-\theta_j}{1-\theta_j^2}.
\tag{L5}
$$

Each component has range of length at most 8/3. Hoeffding's elementary bounded-variable moment bound and independence give, for every unit v and real t,

$$
E_\theta e^{t\langle v,S\rangle}\le e^{(8/9)t^2}.
\tag{L6}
$$

Consequently, for any event A with probability p>0,

$$
\|E[S\mid A]\|^2\le\frac{32}{9}\log(1/p).
\tag{L7}
$$

Indeed Jensen applied to the conditional exponential gives t< v,E[S|A]> <= (8/9)t^2+log(1/p). Choose v in the direction of the conditional mean and minimize over positive t.

### 2.1. Rectangular transcript fibers

Condition on the public random seed. Any fixed complete transcript of a deterministic adaptive protocol restricts each independent sample X_i to a set C_i of values consistent with precisely the queries directed to that sample. All query commands are fixed once that transcript is fixed. Therefore its fiber is the Cartesian product of these C_i. This remains true under arbitrary interleaving and adaptive stopping. Empty fibers have zero probability and are omitted.

The samples are conditionally independent given the full transcript T. If U_i=E[S(X_i)|T], the observed score is sum_i U_i. For i != j,

$$
E[U_iU_j^\top]=E[E[S(X_i)S(X_j)^\top\mid T]]=0,
\tag{L8}
$$

using the conditional independence and the unconditional independence and zero score means. Thus the trace Fisher information is sum_i E||U_i||^2.

At a query directed to sample i, conditional on the previous history, that sample has its original law restricted to its current consistency set. The conditional probability of the returned bit is the ratio of the next and previous set probabilities. Multiplying these ratios over the queries to sample i gives P_theta(C_i(T)). Therefore

$$
E[-\log P_\theta(C_i(T))]
=E\sum_{\text{queries to }i}[-\log P(\text{bit}\mid\text{history})]
\le m\log2.
\tag{L9}
$$

The expectation of each summand is a binary conditional entropy at most log2; at most m such queries occur on every path. Padding with deterministic zero-information bits handles variable query counts. Applying (L7) to C_i(T), summing, and then averaging over seeds yields

$$
\operatorname{tr}I_\theta(T)\le\frac{32}{9}nm\log2.
$$

Full data separately have trace at most (4/3)nD. Both bounds together imply

$$
\operatorname{tr}I_\theta(T)\le4n\min(m,D).
\tag{L10}
$$

This is a self-contained specialization of the established conditional-score/communication argument, including its interactive form. It does not assume independent messages, independent conditional bit scores, or one-way acquisition.

### 2.2. A fully specified Bayesian bound

Use the product prior whose one-dimensional density is h(t)=2 cos^2(pi t) on [-1/2,1/2], zero at the endpoints. Its Fisher information is 4 pi^2. For any estimator of theta with finite Bayes squared error, integration by parts in each parameter gives

$$
D=E\langle\widehat\theta-\theta,\nabla_\theta\log p(\theta,T)\rangle.
$$

Cauchy-Schwarz, (L10), and orthogonality of likelihood and prior scores give

$$
E\|\widehat\theta-\theta\|^2
\ge\frac{D^2}{4n\min(m,D)+4\pi^2D}.
\tag{L11}
$$

The integration identity can first be applied to bounded estimators; clipping each coordinate to the parameter interval reduces error, so no generality is lost. Parameter differentiation is legitimate because the underlying sign alphabet is finite and its probabilities are smooth and strictly positive in the prior's interior. Seeds are conditioned on and then integrated.

Symmetrize any covariance estimator without increasing its loss and extract theta_hat_j=2 sqrt(D) Sigma_hat_(0,j)/R^2. The two symmetric off-diagonal entries in each coordinate imply

$$
\boxed{\sup_P E\|\widehat\Sigma-\Sigma(P)\|_F^2
\ge\frac{R^4D}{8n\min(m,D)+8\pi^2D}.}
\tag{L12}
$$

For a guarantee K R^4/n at every n, multiply (L12) by n/R^4 and let n tend to infinity. Necessarily

$$
m\ge\frac{D}{8K}\ge\frac d{16K}.
\tag{L13}
$$

This is a lower bound for all bit protocols under the per-sample count, so in particular it holds for the restricted affine comparisons regardless of their offset budget.

## 3. The logarithmic offset cost cannot be removed

Let V be uniform in the full d-dimensional unit ball. For t in {1/2,3/4}, set X_t=t R V. These are full-dimensional bounded laws. The covariance is

$$
\Sigma_t=\frac{t^2R^2}{d+2}I_d.
\tag{L14}
$$

Every unit projection of V has density proportional to (1-z^2)^((d-1)/2) on [-1,1], with supremum at most sqrt(d). To check the latter without an asymptotic estimate, on |z|<=1/sqrt(d) the unnormalized density is at least exp(-1/2)>1/2. This follows from log(1-u)>=-u/(1-u). Its normalizing integral is therefore at least 1/sqrt(d).

Couple two executions using X_(1/2)=RV/2 and X_(3/4)=3RV/4. At the first differing bit of a fixed one-sample tree, both executions have reached the same node. If that node has unit normal a and threshold b, disagreement requires a^T V between 2b/R and 4b/(3R). Its probability is at most (2/3)sqrt(d)|b|/R.

A depth-m binary tree whose every root-to-leaf absolute threshold sum is <=B has total absolute threshold sum over all nodes <=2^(m-1)B for m>=1. Proof: if the root costs c, its two subtrees have budget <=B-c and depth m-1; induction gives c+2*2^(m-2)(B-c)<=2^(m-1)B. Impossible branches may be pruned. Thus

$$
\operatorname{TV}(P_{1/2}^{T},P_{3/4}^{T})
\le\sqrt d\,2^m\beta.
\tag{L15}
$$

The deliberately loose constant also covers m=0, whose transcript is identical. Public seeds can be conditioned on.

For n samples, arbitrary interleaving still gives

$$
\operatorname{TV}(P_{1/2}^{\Pi},P_{3/4}^{\Pi})
\le n\sqrt d\,2^m\beta.
\tag{L16}
$$

A careful argument avoids assuming conditional samples remain untruncated: telescope the n input laws one sample at a time. Hold all other sample values and the seed fixed. The entire interactive computation is then a decision tree of that single varying sample with at most m queries to it; every intervening answer about another sample is a deterministic function of the existing path and the fixed values. Its output transcript is determined by the same at-most-m branch bits. The same path budget applies. Bound each hybrid difference by (L15), average over the fixed values, and use the triangle inequality. This justifies (L16) for interleaved as well as sequential protocols.

The covariance squared separation is

$$
\|\Sigma_{3/4}-\Sigma_{1/2}\|_F^2
=\frac{25R^4d}{256(d+2)^2}\ge\frac{25R^4}{1024d}.
\tag{L17}
$$

If n sqrt(d) 2^m beta <=1/2, nearest-parameter testing gives worst-case risk at least

$$
\frac{25R^4}{16384d}=c_0R^4/d,
\qquad c_0=25/16384.
\tag{L18}
$$

For a uniform guarantee K R^4/n, choose n=ceil(2K d/c_0). Then K/n<=c_0/(2d), contradicting (L18) unless

$$
2^m\beta>\frac1{2n\sqrt d}
\ge\frac1{2(2K/c_0+1)d^{3/2}}.
$$

Equivalently, with a numerical C_K depending only on K,

$$
m\ge\log_2(1/\beta)-\tfrac32\log_2d-C_K.
\tag{L19}
$$

Using a planar distribution embedded in a higher-dimensional space would not justify this argument: normals could point outside the support plane to reduce effective normalized costs. The full-dimensional ball family in (L14) explicitly avoids that loophole.

## 4. Combining the two necessary costs

Let L=log2(1/beta)>=0 and a_K=1/(16K). From (L13) and (L19), m>=a_K d and L<=m+(3/2)log2 d+C_K. Since log2 d<=d for d>=2, and the constant C_K can be increased to be nonnegative,

$$
d+L\le m+\{5/2+C_K/2\}d
\le\left[1+\{5/2+C_K/2\}/a_K\right]m.
$$

This gives the lower half of (L2). The explicit upper (L1) gives its upper half because log d is at most d and ceiling contributes only a constant. Both inequalities hold for all d>=2 and 0< beta<=1.

The dependence on n has a precise meaning: the same per-sample comparison cap works for all sample sizes, while the decoder/estimator may know n. No claim is made that m must be of this order for a single tiny n, when a constant estimator can already have large constant-factor risk. This distinction is essential for interpreting the threshold.


# Appendix A. Radial information per affine cut

For any finite arrangement in dimension $d$ with total normalized offset $B\le1$, and $\eta=\log\sigma$ on $[\log(5/4),\log(7/4)]$, the complete sign law satisfies $I_\eta(Y)\le CB\sqrt d$. The proof below makes the query lower bound self-contained. Only the per-cut bound uses the size restriction |beta_j|<=1; summing any finite number of such cuts does not require the sum of their costs to be at most one.


Write $X=\sigma R U$, with $U$ uniform on the unit sphere, $R\sim\chi_d$, and $R$ independent of $U$. Revealing $U$ can only increase information. Given $U$, each nonconstant sign is a radial threshold at $|\beta_j|/(\sigma|u_j^\top U|)$ in the standardized $R$ coordinate. A bit that is deterministic given $U$ can be omitted. In the physical radial coordinate, the thresholds are fixed while differentiating the log scale. The full physical radial score at the true scale is $R^2-d$, which increases with the radius.

We use a partition lemma. Let $S(Z)$ be a square-integrable, increasing, mean-zero score for an ordered real variable $Z$. For a partition at $a_1 < \cdots < a_J$, set $M=E[S\mid\text{interval}]$. The jumps of $M$ across cuts are nonnegative, denoted $\delta_j$. Thus
$$
M=\sum_j\delta_j\bigl(\mathbf1\{Z>a_j\}-P(Z>a_j)\bigr).
$$
The covariances between upper-threshold indicators are nonnegative, hence
$\mathrm{Cov}(M,I_j)\ge\delta_j\mathrm{Var}(I_j)$ for $I_j=\mathbf1\{Z>a_j\}$.
Consequently
$$
E M^2
=\sum_j\delta_j\mathrm{Cov}(M,I_j)
\le\sum_j\frac{\mathrm{Cov}(S,I_j)^2}{\mathrm{Var}(I_j)} .
\tag{A-R1}
$$
This is the sum of the binary threshold informations. Cuts with zero indicator variance can be removed. The conditional score identity follows by differentiating a fixed cell probability and dividing by its mass. Standard dominated differentiation for a Gaussian scale family applies on any compact positive interval.

Let $f_d,F_d$ be the density and distribution function of $\chi_d$. The binary log-scale information at standardized cut $a>0$ is
$$
I_d(a)=\frac{a^2 f_d(a)^2}{F_d(a)(1-F_d(a))}.
\tag{A-R2}
$$
We show
$$
\int_0^\infty \frac{f_d(a)^2}{F_d(a)(1-F_d(a))}\,da\le C\quad(d\ge3).
\tag{A-R3}
$$
Put $m=\sqrt{d-1}$, the mode. For $a\ge m$, on a right interval of length $1/(1+a-m)$, the log derivative $(m^2/r)-r$ is at least $-2(r-m)$, which bounds the integrated log decrease by a numerical constant. The same right interval argument of length one for $a < m$ uses the derivative bound $-2$ up to $m+1$. Thus $f_d(a)/(1-F_d(a))\le C(1+(a-m)_+)$. For $a\ge m/2$, a left interval of length $c/(1+(m-a)_+)$ stays above $m/4$, and on it the positive part of the log derivative is at most $5(m-r)_+$. This gives $f_d(a)/F_d(a)\le C(1+(m-a)_+)$. When $a < m/2$, on $[a(1-1/d),a]$ the density is at least $e^{-1}f_d(a)$, so $f_d(a)/F_d(a)\le Cd/a$. Here
$$
E(R-m)^2\le (2d+1)/(d-1),\quad E(R^{-2})=1/(d-2),\quad P(R\le m/2)\le e^{-c_0 d}.
$$
The first inequality uses $|R-m|=|R^2-m^2|/(R+m)$; the others follow by the Gamma integral and the negative exponential Markov bound for $R^2$. Cauchy–Schwarz bounds the integral on the small-radius part uniformly. Using $1/[F(1-F)]=1/F+1/(1-F)$ proves (A-R3).

For $d\ge3$, the density of $z=u_j^\top U$ has supremum at most $C\sqrt d$, by its formula proportional to $(1-z^2)^{(d-3)/2}$ and normalization. The expected (A-R2) with $a=|\beta_j|/(\sigma |z|)$ over the half-sphere of nonconstant bits is therefore at most $C\sqrt d|\beta_j|$ by the substitution $z=|\beta_j|/(\sigma a)$ and (A-R3). In dimension two the spherical density is bounded for $|z|\le1/2$ and the integral in (A-R3) is finite by the explicit Rayleigh density. For $|z|>1/2$, the Rayleigh formula gives $I_2(a)=a^4/(\exp(a^2/2)-1)\le2a^2$, so the contribution is $O(\beta_j^2)$. In dimension one the sign of $U$ is a fair bit and $I_1(a)\le Ca$ for $0 < a\le 4/5$ by the half-normal density. Applying (A-R1) proves the stated radial information upper bound.





# Scope and limitations of the supplementary results

The dimension d=1 is excluded from both supplementary constructions: a nontrivial perpendicular reference cannot be formed there. The positive-budget assumption is essential. At zero threshold budget, scale changes preserve every homogeneous comparison, even adaptively; no uniformly consistent covariance estimator exists over a scale family. The exact model is distinct from one with sample-dependent adversarial angular perturbations. No angular-noise guarantee is asserted for these precision-sensitive constructions.

The Gaussian theorem proves a full-dimensional information threshold and an all-n attainable risk, not a sharp formula in every low-depth regime. The bounded-law theorem proves an optimal common per-sample query cap for the full-data risk order uniformly over n. It does not require the same cap to be necessary for one small fixed n. Its constants are not optimized. Haar seeds and threshold densities may be sampled with arbitrary exact real precision in the mathematical model; finite precision implementation is a separate problem. The decoded unbiased vectors have a dimension-independent second-moment bound. No dimension-independent uniform bound on their realized norms is asserted. For each fixed d and R, the density f is continuous and strictly positive on its compact support, so the decoder in (C-13) does have a finite dimension-dependent bound on every realized leaf norm.

Results on simultaneous Gaussian and Student experiments, exact planar depth, direction dictionaries, and covariance or scale inference with adversarial angular perturbations retain their respective hypotheses. The exact-normal results here do not replace or weaken those assumptions.

# References

[DMR22] Sjoerd Dirksen, Johannes Maly, Holger Rauhut. Covariance estimation under one-bit quantization. The Annals of Statistics 50(6), 3538–3562 (2022). DOI: https://doi.org/10.1214/22-AOS2239 . Author version: https://arxiv.org/abs/2104.01280 .

[DM24] Sjoerd Dirksen, Johannes Maly. Tuning-Free One-Bit Covariance Estimation Using Data-Driven Dithering. IEEE Transactions on Information Theory 70(7), 5228–5247 (2024). DOI: https://doi.org/10.1109/TIT.2024.3358994 .

[BFNPW17] Richard G. Baraniuk, Simon Foucart, Deanna Needell, Yaniv Plan, Mary Wootters. Exponential Decay of Reconstruction Error From Binary Measurements of Sparse Signals. IEEE Transactions on Information Theory 63(6), 3368–3385 (2017). DOI: https://doi.org/10.1109/TIT.2017.2688381 .

[KSW16] Karin Knudson, Rayan Saab, Rachel Ward. One-Bit Compressive Sensing With Norm Estimation. IEEE Transactions on Information Theory (2016). DOI: https://doi.org/10.1109/TIT.2016.2527637 .

[CR19] Joseph Chataignon, Stefano Rini. Comparison-limited Vector Quantization. 53rd Asilomar Conference on Signals, Systems and Computers, 1035–1039 (2019). DOI: https://doi.org/10.1109/IEEECONF44664.2019.9048997 .

[BHO20] Leighton Pate Barnes, Yanjun Han, Ayfer Ozgur. Lower Bounds for Learning Distributions under Communication Constraints via Fisher Information. Journal of Machine Learning Research 21(236), 1–30 (2020). https://jmlr.org/papers/v21/19-737.html .

[SYKM17] Ananda Theertha Suresh, Felix X. Yu, Sanjiv Kumar, H. Brendan McMahan. Distributed Mean Estimation with Limited Communication. Proceedings of ICML, PMLR 70, 3329–3337 (2017). https://proceedings.mlr.press/v70/suresh17a.html .

[DRIVE21] Shay Vargaftik, Ran Ben-Basat, Amit Portnoy, Gal Mendelson, Yaniv Ben-Itzhak, Michael Mitzenmacher. DRIVE: One-bit Distributed Mean Estimation. Advances in Neural Information Processing Systems 34 (2021). https://proceedings.neurips.cc/paper/2021/hash/0397758f8990c1b41b81b43ac389ab9f-Abstract.html .

[EDEN22] Shay Vargaftik and coauthors. EDEN: Communication-Efficient and Robust Distributed Mean Estimation for Federated Learning. Proceedings of ICML, PMLR 162, 21984–22014 (2022). https://proceedings.mlr.press/v162/vargaftik22a.html .

[LV10] Yurii Lyubarskii, Roman Vershynin. Uncertainty Principles and Vector Quantization. IEEE Transactions on Information Theory 56(7), 3491–3501 (2010). DOI: https://doi.org/10.1109/TIT.2010.2048458 .

[DASH26] Ying Feng, Piotr Indyk, Michael Kapralov, Dmitry Krachun, Boris Prokhorov. DASHQuant: Provable Quantization with a Single Randomized Hadamard Transform. arXiv:2605.13810v2, 7 November 2026. Author record states acceptance at NeurIPS 2026; final proceedings metadata was not independently verified. https://arxiv.org/abs/2605.13810 .
