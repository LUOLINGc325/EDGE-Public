# Original cycle affinities bound finite-lag correlation asymmetry

**Research manuscript | 29 November 2026**

## Abstract

For a stationary finite-state continuous-time Markov process, we prove that the normalized asymmetry of two real state-observable correlations at any positive lag is bounded by the same microscopic cycle-affinity constant that bounds its short-time limit. This resolves the precise finite-lag conjecture of Ohga, Ito and Kolchinsky, Physical Review Letters 131, 077101 (2023), within its finite-state, time-homogeneous stationary setting. A real Hilbert-space Duhamel identity and an energy balance give a self-contained transfer argument, including zero denominators, reducible stationary support and one-way transitions. The underlying abstract contraction statement, including its energy-loss form, is a consequence of established sectorial-semigroup theory; we do not claim that operator result as new. We obtain strictness for nonconstant observables at finite positive lag in an irreducible driven chain, sharpness under slowing of all rates, and preservation under independent random observation times. A symmetric Poincare gap yields an explicit decaying envelope with a first-order coefficient attained by homogeneous rings. Separately, homogeneous odd rings show that sampled-cycle affinity can grow by an arbitrarily large factor at fixed microscopic total affinity. A seven-state example contradicts the arbitrary sampled-cycle bound in Eq. (23), and the checkpoint-path claim in Eq. (25), of Liang and Pigolotti, Physical Review E 108, L062101 (2023). This correction is confined to those assertions and does not challenge the finite-time correlation inequality of Vu, Vo and Saito expressed in sampled affinities. All statements concern the specified stochastic model; no experimental validation or proof-assistant verification is claimed.

## 1. The physical question and the two distinct resources

A finite-state model of a chemically driven cycle has two different descriptions at finite temporal resolution. Its generator records individual physical transitions. Its sampled transition matrix records the net result of all possible paths during an observation interval. A transition in the latter matrix can traverse several physical edges. A simple cycle in the sampled graph need not traverse a physical cycle only once.

Ohga, Ito and Kolchinsky [1] bounded the short-time normalized asymmetry of arbitrary state observables by the affinities of the original generator. Their Discussion and Supplement C, Eqs. (S37)–(S39), explicitly ask whether the identical bound holds at every positive lag. Vu, Vo and Saito [2] subsequently proved finite-time bounds, including a similarly shaped expression whose cycle affinities are constructed from the sampled transition probabilities. Their Eq. (14) is valuable, but it uses a different resource. Their reference [68] proposes a comparison between sampled and original affinities as a possible route to the original conjecture.

We settle the original conjecture without that comparison. The mathematical bridge is already implicit in the stronger contraction class of Arlinskii–Zagrebnov [3, Theorem 2.7]; a generator numerical-range interpretation of the thermodynamic sector is also explicit in Xu et al. [5]. We provide a short real-variable proof to expose the exact normalization and the absence of a normality assumption. Combining its known contraction geometry with a symmetric Poincare gap gives an explicit finite-lag envelope. Our additional odd-ring result shows why an unrestricted comparison of sampled-cycle and microscopic-cycle maxima cannot supply the missing step.

The main contributions are the original-resource finite-lag conclusion and the unbounded sampling obstruction. The gap envelope makes the time dependence explicit when a symmetric relaxation estimate is supplied. Duhamel's identity, the energy identity, the short-time affinity theorem, polygon isoperimetry, and general sectorial-semigroup preservation retain their prior attribution. We do not claim the first finite-time correlation bound, a new general operator theorem, or a statement about all possible optimized cycle decompositions.

## 2. Model, conventions and quantities

Let $V$ be a nonempty finite state set. Use a **row generator** $Q$: $q_{ij}\geq0$ for $i\ne j$, and $\sum_jq_{ij}=0$. A stationary probability $\pi$ satisfies $\pi Q=0$. The transition matrix is $P_t=e^{tQ}$. Thus $(P_tf)(i)$ is the conditional expectation of $f(X_t)$ given $X_0=i$. Correlations are


$$
C_{ba}(t)=\mathbb E_\pi[a(X_0)b(X_t)]
=\langle a,P_tb\rangle_\pi,\qquad
\langle f,g\rangle_\pi=\sum_i\pi_i f_i g_i. \tag{2.1}
$$


If some $\pi_i=0$, first restrict to $V_\pi=\{i:\pi_i>0\}$. This support is closed: stationarity at a state $j\notin V_\pi$ gives $0=\sum_{i\in V_\pi}\pi_iq_{ij}$, a sum of nonnegative terms. Hence every such outgoing rate vanishes. Values of an observable outside the support do not affect any quantity in this paper. On the support the inner product is positive definite. Irreducibility is unnecessary unless stated explicitly.

Write $Q^*$ for the adjoint in this inner product, set $A=-Q$, $S=(A+A^*)/2$, and define


$$
\mathcal E(f)=\langle f,Sf\rangle_\pi
=-\langle f,Qf\rangle_\pi
=\frac12\sum_{i,j}\pi_iq_{ij}(f_i-f_j)^2\geq0. \tag{2.2}
$$


At lag $t$, let


$$
\begin{aligned}
D_f(t)&=\langle f,(I-P_t)f\rangle_\pi
=\tfrac12\mathbb E_\pi[(f(X_t)-f(X_0))^2],\\
L_f(t)&=\|f\|_\pi^2-\|P_tf\|_\pi^2,\\
R_f(t)&=\|f-P_tf\|_\pi^2,\\
N_{ab}(t)&=C_{ba}(t)-C_{ab}(t)
=\langle a,(P_t-P_t^*)b\rangle_\pi.
\end{aligned} \tag{2.3}
$$


Stationarity and Jensen's inequality imply $\|P_tf\|_\pi\leq\|f\|_\pi$. In particular, $L_f,D_f,R_f$ are nonnegative, and the exact identity


$$
L_f(t)=2D_f(t)-R_f(t) \tag{2.4}
$$


will be central. The normalized asymmetry is defined only when $D_a(t)D_b(t)>0$:


$$
\chi_{ba}(t)=\frac{N_{ab}(t)}{2\sqrt{D_a(t)D_b(t)}}. \tag{2.5}
$$


For a directed simple cycle $c=(i_0,i_1,\ldots,i_{n_c}=i_0)$ with distinct vertices before closure, $n_c\geq3$, and positive forward rates, define its affinity


$$
F_c=\log\prod_{k=0}^{n_c-1}\frac{q_{i_ki_{k+1}}}{q_{i_{k+1}i_k}}. \tag{2.6}
$$


If a reverse rate vanishes, take $F_c=+\infty$. For bidirectional cycles use $|F_c|$, equivalently include both orientations. Set


$$
K(Q)=\max_c\frac{\tanh(|F_c|/(2n_c))}{\tan(\pi/n_c)},\qquad
\tanh(+\infty)=1, \tag{2.7}
$$


with maximum zero if no such cycle exists. The maximum may be taken on stationary support. Taking it on the entire original state graph can only enlarge the bound. Affinities and K are dimensionless; rates and the symmetric gap used below have units of inverse time. All rates are finite. Consequently $K(Q)$ is finite, including when some affinities are infinite. Two-edge backtracking cycles have affinity zero and are omitted.

## 3. Finite-lag theorem with the original affinity constant

**Theorem 3.1 (original-affinity bound).** Under Section 2, for every pair of real observables and every $t\geq0$,


$$
|N_{ab}(t)|\leq K(Q)\sqrt{L_a(t)L_b(t)}
\leq2K(Q)\sqrt{D_a(t)D_b(t)}. \tag{3.1}
$$


In particular, whenever (2.5) is defined,


$$
|\chi_{ba}(t)|\leq K(Q)
\sqrt{\left(1-\frac{R_a(t)}{2D_a(t)}\right)
\left(1-\frac{R_b(t)}{2D_b(t)}\right)}
\leq K(Q). \tag{3.2}
$$


The last inequality is exactly the finite-lag assertion in [1, Supplement C]. If one denominator is zero, (3.1) asserts that the numerator is zero, without assigning a value to an undefined ratio.

### 3.1 The established generator input

The short-time theorem of [1] is the following denominator-free inequality:


$$
|\langle u,(A-A^*)v\rangle_\pi|
\leq2K(Q)\sqrt{\mathcal E(u)\mathcal E(v)}. \tag{3.3}
$$


Appendix A recalls its cycle proof, including the empty-cycle and one-way limits. This step is prior work, not an additional claimed contribution. Its essential property for our argument is that it holds for **every** pair of real functions, so it can also be applied to their evolved conditional expectations.

### 3.2 A real Hilbert-space transfer calculation

**Lemma 3.2 (energy transfer).** Let $A$ act on a finite-dimensional real Hilbert space, let $S=(A+A^*)/2$ be nonnegative, and suppose


$$
|\langle u,(A-A^*)v\rangle|
\leq2k\sqrt{\langle u,Su\rangle\langle v,Sv\rangle}
\quad\text{for all }u,v,\qquad k\geq0. \tag{3.4}
$$


For $T_t=e^{-tA}$,


$$
|\langle u,(T_t-T_t^*)v\rangle|
\leq k\sqrt{(\|u\|^2-\|T_tu\|^2)
(\|v\|^2-\|T_tv\|^2)}. \tag{3.5}
$$


**Proof.** All functions below are differentiable matrix functions. The product rule applied to $T_{t-s}^*T_s$ gives


$$
T_t-T_t^*=
\int_0^tT_{t-s}^*(A^*-A)T_s\,ds. \tag{3.6}
$$


After pairing with $u,v$, the two arguments in the generator form are $T_{t-s}u$ and $T_sv$. Crucially, both are propagated by $T$; no unproved equality of forward and adjoint dissipations is used. Taking absolute values, applying (3.4), and then the integral Cauchy–Schwarz inequality yields


$$
|\langle u,(T_t-T_t^*)v\rangle|
\leq2k\left(\int_0^t\langle T_{t-s}u,ST_{t-s}u\rangle ds\right)^{1/2}
\left(\int_0^t\langle T_sv,ST_sv\rangle ds\right)^{1/2}. \tag{3.7}
$$


The energy identity


$$
\frac{d}{ds}\|T_sf\|^2=-2\langle T_sf,ST_sf\rangle
\quad\Longrightarrow\quad
\int_0^t\langle T_sf,ST_sf\rangle ds
=\frac{\|f\|^2-\|T_tf\|^2}{2} \tag{3.8}
$$


proves (3.5), after changing variables in the first integral. It also proves contraction and nonnegativity of the losses. This argument uses neither eigenvector expansions nor commutation of $A$ with $A^*$. $\square$

Apply Lemma 3.2 to (3.3) and then use (2.4). This proves Theorem 3.1. Restriction to stationary support was justified in Section 2, so zero stationary weights are already covered.

### 3.3 Precise relation to prior operator theory

For the complexification of the real Hilbert space, (3.4) is equivalent to a numerical-range sector condition of semi-angle $\alpha=\arctan k$. When $k>0$, Arlinskii–Zagrebnov [3, Theorem 2.7] places $T_t$ in the class specified by $\|T_t\sin\alpha\pm iI\cos\alpha\|\leq1$. Expanding these inequalities on a vector $ru+i r^{-1}v$, then minimizing over $r>0$, gives (3.5). At $k=0$, that norm condition alone is vacuous; instead (3.4) forces $A=A^*$, hence $T_t=T_t^*$ and (3.5) follows directly. This agrees with the separately specified self-adjoint endpoint in [3, Definition 2.1]. Thus even the loss-sensitive form is an established abstract consequence. Lemma 3.2 is a self-contained proof of the consequence needed here. The new physical conclusion is its application to the unchanged microscopic cycle constant in the explicitly stated conjecture.

## 4. Strictness, sharpness and observation-time uncertainty

**Proposition 4.1 (strict finite-lag inequality).** Suppose the chain is irreducible on its stationary support, $t>0$, $K(Q)>0$, and both observables are nonconstant there. Then


$$
|\chi_{ba}(t)|< K(Q). \tag{4.1}
$$


**Proof.** For an irreducible finite continuous-time chain, $P_t$ has strictly positive entries when $t>0$. This follows, for example, by uniformization: a positive-probability finite path connects each ordered pair and its term in the exponential series is positive. Formula (2.3) then gives $D_f(t)>0$ for every nonconstant $f$. If $P_tf=f$, a state attaining the maximum of $f$ is an average with strictly positive weights of all state values, forcing all values to agree. Thus $R_f(t)>0$ for nonconstant $f$. Both factors in (3.2) are strictly smaller than one. If $K=0$, (3.1) instead gives the exact equality $N=0$. $\square$

This does not give a smaller universal constant depending only on cycle affinities and topology.

**Proposition 4.2 (rate-independent sharpness).** Fix $n\geq3$, $p>q>0$, and any observation lag $t_0>0$. On the homogeneous bidirectional $n$-ring, scale all rates by $\varepsilon>0$. The affinities and $K(Q)$ are unchanged, while suitable sine and cosine observables satisfy


$$
\lim_{\varepsilon\downarrow0}|\chi_{ba}^{(\varepsilon)}(t_0)|=K(Q). \tag{4.2}
$$


**Proof.** Let $\theta=2\pi/n$, $a_j=\cos(\theta j)$, $b_j=\sin(\theta j)$, and use uniform stationary weights. Their common invariant real plane has damping and angular frequency


$$
\gamma=(p+q)(1-\cos\theta)>0,\qquad
\omega=(p-q)\sin\theta>0. \tag{4.3}
$$


Its normalized asymmetry in magnitude is


$$
\frac{e^{-\varepsilon\gamma t_0}|\sin(\varepsilon\omega t_0)|}
{1-e^{-\varepsilon\gamma t_0}\cos(\varepsilon\omega t_0)}
\longrightarrow\frac{\omega}{\gamma}
=\frac{p-q}{p+q}\cot(\pi/n)
=\tanh(F/(2n))\cot(\pi/n)=K(Q), \tag{4.4}
$$


where $F=n\log(p/q)$. The convergence follows from the first-order expansions of sine and exponential, and the positive leading coefficient $\gamma t_0$ in the denominator. The homogeneous-ring short-time equality mechanism is already in [1]; the scaling here explains its compatibility with strictness at every fixed positive set of rates. $\square$

**Theorem 4.3 (independent random lags).** Let $\mu$ be any Borel probability on $[0,\infty)$, independent of the stationary trajectory, and define $\overline P=\int P_t\,\mu(dt)$. Put bars on $N,D,L,R$ to mean integrals of the corresponding quantities in (2.3). Then


$$
|\overline N_{ab}|
\leq K(Q)\sqrt{\overline L_a\overline L_b}
\leq2K(Q)\sqrt{\overline D_a\overline D_b},\qquad
\overline L_f=2\overline D_f-\overline R_f. \tag{4.5}
$$


No finite mean of $\mu$ is required. The quantity $\overline L_f$ means $\|f\|^2-\int\|P_tf\|^2\mu(dt)$, not $\|f\|^2-\|\overline Pf\|^2$.

**Proof.** All integrands are bounded and continuous because the state space is finite and the semigroup is contractive. Integrate (3.1) and apply Cauchy–Schwarz in $L^2(\mu)$. Integrate (2.4) for the last identity. If $\mu((0,\infty))>0$, the chain is irreducible, and $f$ is nonconstant, then $\overline D_f,\overline R_f>0$ by Proposition 4.1's proof. Thus the strict normalized inequality also holds for such lag laws when $K>0$. If $\mu$ is concentrated at zero, only the denominator-free statement is used. $\square$

Random lag does not mean a stopping time chosen from the observed state or the trajectory. Such a rule generally does not produce a fixed mixture of $P_t$, so Theorem 4.3 makes no assertion about it.

### 4.1 An explicit bound when a relaxation scale is known

The affinity constant alone contains no clock. A relaxation assumption supplies one. Let $H_0=(\ker S)^\perp$ in the stationary Hilbert space, and suppose


$$
\mathcal E(f)\geq\lambda\|f\|_\pi^2\quad(f\in H_0),\qquad\lambda>0. \tag{4.6}
$$


In an irreducible chain, $H_0$ consists of mean-zero functions and $\lambda$ can be the smallest positive eigenvalue of the **self-adjoint** operator $S$. In a reducible stationary chain, constants on each traffic-connected component are removed. This is a symmetric Poincare constant, not a replacement by the smallest nonzero real part of the eigenvalues of a nonnormal generator. If $H_0=\{0\}$, all asymmetries vanish and the following assertions are vacuous for normalized ratios.

For $K\geq0$ and $0\leq r<1$, define


$$
B(K,r)=
\begin{cases}
0,&K=0\text{ or }r=0,\\[2pt]
\displaystyle\frac{r}{\sqrt{1-r^2}},
&K\geq\displaystyle\frac{2r}{\sqrt{1-r^2}},\\[7pt]
\displaystyle\frac{K\left(1+\sqrt{r^2-\frac{K^2}{4}(1-r^2)^2}\right)}
{2\left(1+\frac{K^2}{4}(1-r^2)\right)},
&0< K<\displaystyle\frac{2r}{\sqrt{1-r^2}}.
\end{cases} \tag{4.7}
$$


The two nonzero expressions agree at their shared boundary.

**Theorem 4.4 (affinity and symmetric-gap envelope).** Under (4.6), at every $t>0$,


$$
|N_{ab}(t)|\leq2B(K(Q),e^{-\lambda t})\sqrt{D_a(t)D_b(t)}. \tag{4.8}
$$


For $K>0$ and $0< r<1$, $B(K,r)< K$. Moreover, at fixed $K>0$,


$$
B(K,e^{-\lambda t})
=K\left[1-\frac{1+K^2}{2}\lambda t+O(t^2)\right]\quad(t\downarrow0),
\qquad B(K,e^{-\lambda t})\sim e^{-\lambda t}\quad(t\to\infty). \tag{4.9}
$$


The scalar formula (4.7) is the exact maximum permitted by the two inequalities (4.11) below. It is not asserted to be the sharp envelope over all Markov generators or all sectorial semigroups.

**Proof.** The zero-energy argument in Appendix A gives $\ker S\subseteq\ker A\cap\ker A^*$; the reverse inclusion needed for equality follows directly from $S=(A+A^*)/2$. Consequently $H_0$ is invariant under both semigroups, the orthogonal projection onto $\ker S$ is fixed, and removing that projection from observables changes none of $N,D,L,R$. On $H_0$, (3.8) and (4.6) give


$$
\frac{d}{dt}\|P_tf\|^2\leq-2\lambda\|P_tf\|^2,
\qquad\|P_t\|_{H_0\to H_0}\leq r=e^{-\lambda t}. \tag{4.10}
$$


Complexify this real space, with inner product conjugate-linear in the first argument. For $w=u+iv\ne0$, the imaginary part of $\langle w,P_tw\rangle$ is $N_{uv}$, and its norm loss is $L_u+L_v$. Equation (3.1), the arithmetic-geometric mean inequality, and Cauchy-Schwarz imply, for $z=\langle w,P_tw\rangle/\|w\|^2$,


$$
|z|\leq r,\qquad
2|\operatorname{Im}z|\leq K\left(1-\frac{\|P_tw\|^2}{\|w\|^2}\right)
\leq K(1-|z|^2). \tag{4.11}
$$


Here $K=K(Q)$. We maximize $|\operatorname{Im}z|/(1-\operatorname{Re}z)$ on this intersection. Symmetry allows $y=\operatorname{Im}z\geq0$, and replacing a negative $x=\operatorname{Re}z$ by $-x$ preserves both constraints and increases the objective. For the radius-$r$ disk alone the maximum is $r/\sqrt{1-r^2}$, at
$(x,y)=(r^2,r\sqrt{1-r^2})$. This point obeys the second constraint precisely when $K\geq2r/\sqrt{1-r^2}$.

In the other regime put $c=1/K$. The upper boundary of the second constraint is $y=g(x)=\sqrt{1+c^2-x^2}-c$. The quotient $g(x)/(1-x)$ is strictly increasing on $[0,r]$: its derivative has the sign of $1+c^2-x-c\sqrt{1+c^2-x^2}$, which is positive because the difference of the squares of the two nonnegative terms is $(1+c^2)(1-x)^2>0$. The disk-boundary quotient $\sqrt{r^2-x^2}/(1-x)$ increases up to $x=r^2$ and then decreases. Their positive intersection is


$$
y_* =\frac K2(1-r^2),\qquad
x_* =\sqrt{r^2-y_*^2}>r^2. \tag{4.12}
$$


For $0\leq x< x_*$ the smaller upper boundary is $g(x)$, and for $x>x_*$ it is the disk boundary. Thus the maximum is $y_* /(1-x_*)$. Rationalizing this quotient gives (4.7). The zero cases follow directly from (4.11).

It follows that $|\operatorname{Im}\langle w,P_tw\rangle|\leq B\operatorname{Re}\langle w,(I-P_t)w\rangle$. Substitute $w=su+i s^{-1}v$, $s>0$, and minimize $B(s^2D_u+s^{-2}D_v)$, giving (4.8); zero denominators follow either by a limiting choice of $s$ or by Theorem 3.1. In the disk-only branch $B\leq K/2$, and in the other branch (4.7) is strictly smaller than $K$. Expanding (4.7) at $r=e^{-\lambda t}\to1$ proves the first part of (4.9). For fixed $K>0$ and sufficiently small $r$, the disk-only branch applies, proving the second. $\square$

**Corollary 4.5 (first-order sharpness with a clock).** On the homogeneous ring of Proposition 4.2 without rate rescaling, $\lambda=\gamma$ is the symmetric gap, $K=\omega/\gamma$, and the sine/cosine pair satisfies


$$
|\chi_{ba}(t)|
=K\left[1-\frac{1+K^2}{2}\gamma t+O(t^2)\right]. \tag{4.13}
$$


Indeed the symmetric ring eigenvalues are $(p+q)(1-\cos(2\pi k/n))$, whose least positive value is $\gamma$; expanding (4.4) to its next order gives (4.13). Thus the first-order coefficient in (4.9) cannot be uniformly improved at these ring parameter pairs. This does not establish equality of (4.8) at a fixed positive lag.

The lens inequality in (4.11) is already part of the contraction geometry in [3]. That work's Theorem 3.4 gives a still smaller numerical-range set, which is not used in the closed expression (4.7). The additional result here is an explicit relaxation-dependent thermodynamic corollary and its normalization, not a new general numerical-range inclusion. The simpler inequality $|\chi|\leq K(1+r)/2$ also follows from (4.11), but retains a nonzero long-time ceiling; the disk intersection supplies the decay in (4.9).

## 5. Sampled cycles can accumulate arbitrarily many physical turns

For $t>0$, the transition matrix of an irreducible chain has all entries positive. For an ordered simple cycle in this sampled complete graph, define


$$
F_c^{\rm samp}(t)=\log\prod_{(i,j)\in c}\frac{P_t(i,j)}{P_t(j,i)}. \tag{5.1}
$$


These are also the off-diagonal cycle affinities of $(P_t-I)/t$. That division cancels from all forward/reverse ratios. Let $K_{\rm samp}(t)$ be (2.7) formed from all sampled simple cycles.

**Theorem 5.1 (odd-ring winding inflation).** Let $n=2m+1\geq5$, with clockwise rate $p>q>0$ and counterclockwise rate $q$. The sampled step-$m$ cycle


$$
0\longrightarrow m\longrightarrow2m\longrightarrow\cdots
\longrightarrow(n-1)m\longrightarrow0\pmod n \tag{5.2}
$$


is simple and obeys


$$
\lim_{t\downarrow0}F_{\rm skip}^{\rm samp}(t)=mF,
\qquad F=n\log(p/q). \tag{5.3}
$$


**Proof.** Any common divisor of $m$ and $2m+1$ divides one, so (5.2) visits every state exactly once. Let $U$ be the clockwise shift matrix. The commuting decomposition of the generator gives


$$
P_t=e^{-(p+q)t}\exp\{t(pU+qU^{-1})\}. \tag{5.4}
$$


To move from zero to $m$ in fewer than $m$ nearest-neighbor jumps is impossible; in exactly $m$ jumps the only route is $m$ clockwise jumps. Conversely the unique shortest route from $m$ to zero uses $m$ counterclockwise jumps. The remaining exponential series is absolutely convergent and is $O(t^{m+1})$ after removal of its first nonzero term. Consequently


$$
P_t(0,m)=e^{-(p+q)t}\left(\frac{p^mt^m}{m!}+O(t^{m+1})\right),\quad
P_t(m,0)=e^{-(p+q)t}\left(\frac{q^mt^m}{m!}+O(t^{m+1})\right). \tag{5.5}
$$


Their ratio tends to $(p/q)^m$. By translation invariance the same ratio occurs on every edge of (5.2), proving (5.3). Every finite $t>0$ in this argument has a legitimate positive transition matrix; no singular sampled matrix is used as the counterexample. $\square$

**Corollary 5.2 (unbounded separation at fixed drive).** Fix any $F>0$, and for each odd $n$ take $p/q=e^{F/n}$. Then


$$
\lim_{t\downarrow0}\frac{\tanh(F_{\rm skip}^{\rm samp}(t)/(2n))/\tan(\pi/n)}{K(Q)}
=\frac{\tanh(mF/(2n))}{\tanh(F/(2n))},\qquad
\frac1n\frac{\tanh(mF/(2n))}{\tanh(F/(2n))}
\longrightarrow\frac{2\tanh(F/4)}{F}>0. \tag{5.6}
$$


Thus, for any prescribed multiplier, some finite ring and some positive observation lag have $K_{\rm samp}(t)/K(Q)$ larger than that multiplier, while the original total affinity remains exactly $F$.

**Proof.** The only original simple cycles of length at least three are the two orientations of the ring, so $K(Q)=\tanh(F/(2n))/\tan(\pi/n)$. Use (5.3), continuity of $\tanh$, $m/n\to1/2$, and $\tanh x/x\to1$ at zero. For the existential finite-lag statement first choose a sufficiently large finite odd $n$, then a sufficiently small positive $t$. No uniform-in-$n$ remainder estimate or fixed common observation lag is asserted. $\square$

This shows an unbounded loss in the all-simple-cycle resource substitution, not an unbounded physical correlation asymmetry at fixed $F$. The latter remains bounded by Theorem 3.1. A minimum over cleverly chosen current-cycle decompositions is a different optimization problem and is not settled here.

## 6. A narrow correction to a published sampled-path bound

Liang and Pigolotti [4, final published p. L062101-4, Eq. (23)] assert that an arbitrary sampled-cycle affinity is at most the sum of the affinities of the original network. In a physical unicycle, that sum is its single positive orientation affinity $F$; counting both orientations in absolute value would give $2F$. Theorem 5.1 with $n=7,m=3$ gives a sampled **simple** cycle with affinity tending to $3F$, violating either convention for sufficiently small positive time.

There is a more direct comparison which avoids any convention about that sum. Write $h=\log(p/q)>0$. The sampled simple path


$$
0\longrightarrow3\longrightarrow6\longrightarrow2 \tag{6.1}
$$


has a forward/reverse probability-product log ratio tending to $9h$. In the original ring, the two simple paths from zero to two have entropy increments $2h$ and $-5h$. Therefore the sampled path exceeds the upper endpoint $2h$ of the interval claimed by [4, Eq. (25)]. This calculation targets the stated arbitrary-checkpoint-path quantifier, independently of any cycle-counting convention.

The point at which an endpoint-only path argument fails to transfer is visible in a nine-jump trajectory. The physical sequence


$$
(0,1,2,3,4,5,6,0,1,2)
$$


can meet the checkpoints $3,6,2$ at successive observation times. Reversing the first completed physical loop produces


$$
(0,6,5,4,3,2,1,0,1,2).
$$


In this new sequence the sole occurrence of state six precedes the sole occurrence of state three. It cannot meet those two ordered checkpoints. Hence the path transformation does not preserve the constrained temporal factors assumed in the step from Eq. (24) to Eq. (25) of [4]. This is an explanation of the obstruction; the limiting calculation (5.5) is the proof of the counterexample.

For a finite, exactly certified instance, set $n=7,p=2,q=1,t=1/100$. Uniformization with rate three gives


$$
e^{3t}P_t=\sum_{k=0}^{\infty}\frac{x^k}{k!}R^k,
\qquad x=3/100,\qquad R=I+Q/3. \tag{6.2}
$$


All entries of $R$ are nonnegative and its rows sum to one. Truncating after $k=8$ gives rational lower bounds. Each omitted entry is at most


$$
\frac{x^9}{9!}\frac1{1-x/10}, \tag{6.3}
$$


because the ratio of successive scalar terms is at most $x/10$. The accompanying standard-library certificate uses exact rational arithmetic to verify that the lower bound for entry $(0,3)$ exceeds four times the upper bound for entry $(3,0)$. Therefore the sampled cycle affinity is strictly greater than $7\log4=2F$ at the stated positive time. No rounded logarithm or floating-point matrix exponential is needed for this certification.

This correction does not refute [2, Eq. (14)], which expressly retains sampled affinities. It also does not assert that every other theorem of [4] is wrong, or that every possible optimized uniform current decomposition must contain the high-winding cycle. No such broader conclusion is used in this paper.

## 7. What the result permits one to infer

At a measured nonzero lag, the observed $|\chi_{ba}(t)|$ is a lower bound for $K(Q)$ of any stationary finite-state chemical network compatible with the assumptions. If a single physical cycle of known length $n$ is assumed, this gives


$$
|F|\geq2n\operatorname{artanh}\bigl(|\chi_{ba}(t)|\tan(\pi/n)\bigr) \tag{7.1}
$$


whenever the argument lies in $[0,1)$. This is an inference consequence of the established monotone function in (2.7), now valid at finite lag. An argument at least one is incompatible with a finite-affinity unicycle of that size under the model. For several physical cycles, only the maximum resource in (2.7) is certified; individual affinities cannot be assigned from this bound alone.

The loss $L_f$ depends on conditional expectations and is not determined by the single autocorrelation value alone. The simpler $D$-normalized bound needs only the stated two-time correlations. No unqualified experimental accessibility is claimed for every strengthening. Observation noise, finite-sample confidence intervals, parameter fitting and a choice of molecular states require additional analysis.

The model is time-homogeneous and stationary. A periodically driven process, a state-dependent observation time, a quantum process or a process with time-reversal-odd variables is outside the stated thermodynamic interpretation. Arbitrary hidden state-observation functions are allowed, but no assumption that the observed process itself is Markovian is necessary.

## 8. Verification scope and literature position

The main arguments are analytical. Exact rational uniformization certifies one finite seven-state counterexample. Numerical diagnostics check finite random generators and homogeneous rings, including nonnormal examples, without replacing the universal proof. No Lean theorem has been implemented or compiled for this manuscript.

The literature comparison distinguishes five facts. First, [1] supplies the microscopic short-time theorem and its precise finite-lag question. Second, [2] supplies finite-time results in sampled-affinity and dissipation resources. Third, [3] supplies the stronger abstract semigroup statement used here, and [5] already relates the thermodynamic generator constraint to numerical ranges. Fourth, [4] already discusses some coarse-affinity inflation, so the mere possibility of inflation is not our novelty claim; the odd-ring construction gives unbounded fixed-drive separation and contradicts its stated arbitrary sampled-cycle and sampled-path bounds. Fifth, recent eigenvalue-winding work [6] concerns spectral localization, not the arbitrary-observable all-lag theorem proved here.

Within the primary literature inspected for this manuscript, we did not locate an earlier statement resolving the exact original-affinity finite-lag conjecture. This is a bounded literature finding, not a certificate of worldwide priority. The text has not undergone external peer review.

## Appendix A. The known microscopic cycle inequality and boundary cases

This appendix records the short-time input in the conventions used here. The argument is the established cycle-current and polygon method of [1], with its classical geometric ingredient attributed there and in [7]. It is included to make the physical hypotheses and the zero-rate convention explicit.

Orient every unordered edge with nonzero stationary net flux so that


$$
j_e=\pi_iq_{ij}-\pi_jq_{ji}>0,\qquad
T_e=\pi_iq_{ij}+\pi_jq_{ji}>0,
\qquad h_e=j_e/T_e\in(0,1]. \tag{A.1}
$$


These nonnegative directed currents have zero divergence. Repeatedly follow positive-current edges until a vertex repeats, extract the resulting simple cycle, and subtract its smallest edge current. Flow balance guarantees that the walk cannot stop at a reached vertex; each subtraction eliminates at least one positive edge and never introduces a new edge. Thus finitely many subtractions yield


$$
j_e=\sum_{c\ni e}w_c,\qquad w_c>0. \tag{A.2}
$$


Opposite directions cannot both carry positive net current, so these cycles have length at least three. If no current remains, the skew form is zero.

For finite edge forces, let $f_e=\log(\pi_iq_{ij}/(\pi_jq_{ji}))>0$. Then $h_e=\tanh(f_e/2)$. The stationary weights telescope around each extracted cycle, giving $\sum_{e\in c}f_e=F_c$. Concavity of $\tanh$ on the positive half-line implies


$$
\sum_{e\in c}h_e\leq n_c\tanh(F_c/(2n_c)). \tag{A.3}
$$


If some reverse rate is zero, the right-hand side is $n_c$ and (A.3) follows directly from $h_e\leq1$; no logarithm of zero is evaluated as a real number.

Set $z_i=(u_i,v_i)$, and $\ell_e=\|z_j-z_i\|$. The classical polygon isoperimetric inequality, valid also for the absolute algebraic area of a closed polygon, is


$$
\left|\sum_{(i,j)\in c}(u_iv_j-v_iu_j)\right|
\leq\frac{(\sum_{e\in c}\ell_e)^2}
{2n_c\tan(\pi/n_c)}. \tag{A.4}
$$


Weighted Cauchy–Schwarz and (A.3) bound the right-hand side by


$$
\frac{K(Q)}2\sum_{e\in c}\frac{\ell_e^2}{h_e}. \tag{A.5}
$$


Using (A.2) and $j_e/h_e=T_e$, then including any zero-current traffic as an additional nonnegative contribution, gives


$$
|\langle u,(Q-Q^*)v\rangle_\pi|
\leq K(Q)\{\mathcal E(u)+\mathcal E(v)\}. \tag{A.6}
$$


When both energies are positive, replace $u,v$ by $ru,r^{-1}v$ and minimize $r^2\mathcal E(u)+r^{-2}\mathcal E(v)$ to obtain (3.3). If $\mathcal E(u)=0$, every edge carrying positive stationary traffic has $u_i=u_j$; hence $Qu=0$ and $Q^*u=0$ on the support, and the skew form vanishes. The same holds for $v$. This verifies the denominator-free extension without taking a singular ratio.

The only geometric theorem used in this appendix is the established polygon inequality (A.4), attributed above. It is a mathematical dependency of the microscopic-affinity theorem.

## References

1. N. Ohga, S. Ito and A. Kolchinsky. *Thermodynamic Bound on the Asymmetry of Cross-Correlations*. Physical Review Letters **131**, 077101 (2023). DOI: [10.1103/PhysRevLett.131.077101](https://doi.org/10.1103/PhysRevLett.131.077101). Author version: [arXiv:2303.13116v4](https://arxiv.org/abs/2303.13116v4); main Eqs. (2)–(3), Supplement C Eqs. (S37)–(S39), and the cycle proof.
2. T. Van Vu, V. T. Vo and K. Saito. *Dissipation, quantum coherence, and asymmetry of finite-time cross-correlations*. Physical Review Research **6**, 013273 (2024). DOI: [10.1103/PhysRevResearch.6.013273](https://doi.org/10.1103/PhysRevResearch.6.013273). Full author text: [arXiv:2305.18000v3](https://arxiv.org/html/2305.18000v3); Eqs. (14)–(15), Appendix D2 and reference [68].
3. Y. Arlinskii and V. A. Zagrebnov. *Numerical range and quasi-sectorial contractions*. Journal of Mathematical Analysis and Applications **366**, 33–43 (2010). DOI: [10.1016/j.jmaa.2010.01.036](https://doi.org/10.1016/j.jmaa.2010.01.036). Full author text: [arXiv:0810.3072](https://arxiv.org/pdf/0810.3072), especially Theorems 2.7 and 3.4.
4. S. Liang and S. Pigolotti. *Thermodynamic bounds on time-reversal asymmetry*. Physical Review E **108**, L062101 (2023). DOI: [10.1103/PhysRevE.108.L062101](https://doi.org/10.1103/PhysRevE.108.L062101). [Final published author-hosted PDF](https://shilingliang.com/files/papers/liang2023time-reversal.pdf), p. L062101-4, Eqs. (23)–(25); compared with [arXiv:2308.14497v3](https://arxiv.org/html/2308.14497v3).
5. G.-H. Xu, A. Kolchinsky, J.-C. Delvenne and S. Ito. *Thermodynamic Geometric Constraint on the Spectrum of Markov Rate Matrices*. Physical Review Letters **135**, 257102 (2025). DOI: [10.1103/z4t2-18cx](https://doi.org/10.1103/z4t2-18cx). Final published text, numerical-range section and sector comparison.
6. A. Kolchinsky, N. Ohga and S. Ito. *Cycle affinity and winding localize eigenvalues of Markov generators*. Physical Review Letters, accepted 25 November 2026. DOI: [10.1103/dhmz-wlwh](https://doi.org/10.1103/dhmz-wlwh). The comparisons here use the inspected author text [arXiv:2605.15884v3](https://arxiv.org/html/2605.15884v3), 8 October 2026, and concern its stated eigenvalue-localization results; the accepted-paper metadata do not establish that an uninspected final version has identical content.
7. K. Fan, O. Taussky and J. Todd. *An algebraic proof of the isoperimetric inequality for polygons*. Journal of the Washington Academy of Sciences **45**, 339–342 (1955). The polygon inequality is also stated and used in [1, Supplement B] and [2, Appendix D]. The original 1955 full text has not been independently inspected for this manuscript.
