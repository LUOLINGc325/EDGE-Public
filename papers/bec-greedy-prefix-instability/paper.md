# Rare-information guessing: uniform rank laws and optimal message geometry

**Wen Weixiang**

Research manuscript, 26 November 2026.

## Abstract

A helper observes independent uniform source bits through a memoryless channel
and sends one of a fixed number of messages to a guesser of the whole source.
For a binary erasure channel with retention probability \(h\), we prove a
finite-block approximation to the complete posterior-optimal rank
distribution. Its error is at most \(4Mh\), simultaneously for every
blocklength, every rank cutoff, and every randomized \(M\)-message helper.
The leading profile is Gaussian and its amplitude is the sum of the Euclidean
norms of the first-level posterior coefficients. This reduction yields the
sharp high-erasure optimum for three messages, with an explicit \(O(h)\)
remainder for every fixed positive guessing moment. The gain coefficient
is \(3\sqrt3/4\) times the two-message coefficient.
We characterize every asymptotically optimal two- and three-message helper:
diffuse halfspaces and equilateral three-sector rules, respectively, emerge
without being assumed, as do balanced message probabilities and asymptotic
determinism. A sparse fourth-moment deficit makes these inverse statements
possible and shows that \(nh\to\infty\) is necessary and sufficient for the
binary optimum to be attainable along joint blocklength/noise limits.
The same method gives the dimension-uniform small-retention asymptotic and
a two-sided inverse theorem for prediction from erasures. Finally, the sharp
two- and three-message constants extend to arbitrary rare-information
channels with symmetric posterior means, uniformly even when the informative
symbols become arbitrarily weak. A four-message construction strictly
improves on two independent observed-majority bits. Exact four-message
optimality and fixed-noise optimality are not asserted.

## 1. Model, results, and relation to earlier work

Let \(X=(X_1,\ldots,X_n)\) consist of independent uniform signs. In the erasure
model, \(Y_i=R_iX_i\), where the independent \(R_i\) have Bernoulli law of
parameter \(h\in(0,1)\). Zero denotes an erasure. A helper is a stochastic
kernel \(b=(b_1,\ldots,b_M)\) on the observation space, with \(b_a\ge0\) and
\(\sum_a b_a=1\). Message \(a\) is sent with conditional probability \(b_a(Y)\).
The decoder assigns a permutation of the \(N=2^n\) source strings to every
message. The true string's rank is \(R_b\in\{1,\ldots,N\}\).

Write
\[
\begin{aligned}
q_a(X)&=\mathbb E[b_a(Y)\mid X],\qquad \mu_a=\mathbb E b_a(Y),\\
\alpha_{ai}&=\mathbb E[b_a(Y)Y_i],\qquad
\sigma_a=\|\alpha_a\|_2,\qquad S(b)=\sum_{a=1}^M\sigma_a .
\end{aligned}                                                       \tag{1}
\]
The posterior-optimal decoder sorts \(q_a\) in decreasing order. This single
order minimizes every nondecreasing rank loss, since exchanging two
misordered masses improves all such losses. Ties may be resolved in any
deterministic order.

Let \(\varphi,\Phi\) be the standard normal density and distribution function,
and set
\[
g(t)=\varphi(\Phi^{-1}(t))\quad(0\lt t\lt 1),\qquad g(0)=g(1)=0,
\]
\[
\begin{gathered}
c_0=\sqrt{2/\pi},\qquad A_2=c_0,\qquad A_3=\frac{3\sqrt3}{4}c_0,\\
\kappa_s=(s+1)\mathbb E[Z\Phi(Z)^s],\qquad Z\sim N(0,1).
\end{gathered}                                                       \tag{2}
\]
In particular \(A_2\), a rank-profile amplitude, differs from the
first-moment coefficient \(A_2\kappa_1=\sqrt2/\pi\).

**Theorem 1 (uniform finite-block rank law).** For every \(M,n\ge1\),
every \(h\in(0,1)\), every randomized helper, and every integer
\(0\le k\le N\),
\[
\left|\Pr(R_b\le k)-\frac{k}{N}
-S(b)\,g\!\left(\frac{k}{N}\right)\right|\le4Mh.                      \tag{3}
\]
No message-balance, low-influence, large-blocklength, or deterministic-helper
assumption is imposed.

For \(s\gt 0\), define
\[
D_s(n)=\frac1N\sum_{r=1}^N r^s,\qquad
\gamma_{M,s}(1-h)=\limsup_{n\to\infty}\min_b
 \frac{\mathbb E R_b^s}{D_s(n)}.                                    \tag{4}
\]
The notation \(1-h\) is the erasure probability. At a fixed blocklength,
randomization cannot improve the minimum: fix the randomized helper's optimal
decoder orders, choose a least-loss message at every observation, and then
reoptimize the decoder.

**Theorem 2 (sharp two- and three-message bounds).** If \(M\in\{2,3\}\),
\(0\lt h\lt 1/2\), and \(s\gt 0\), then
\[
\begin{split}
A_M\kappa_s\sqrt h-4M(s+1)h
&\le1-\gamma_{M,s}(1-h)\\
&\le A_M\kappa_s\sqrt{\frac h{1-2h}}+4M(s+1)h.
\end{split}                                                       \tag{5}
\]
Thus, for every fixed positive \(s\),
\[
1-\gamma_{M,s}(1-h)=A_M\kappa_s\sqrt h+O_s(h).                        \tag{6}
\]
The same helper sequence attains the leading optimum simultaneously at all
normalized rank cutoffs and for all fixed bounded continuous increasing
rank losses. Three messages are an alphabet of size three, not the full
four-message alphabet available with two bits.

Our inverse results appear in Sections 6 and 7. For two messages they give a
necessary-and-sufficient weighted-halfspace description and the sharp joint
limit feasibility condition \(nh\to\infty\). For three messages they force
equilateral directions, diffuse observation projections, and convergence
of the actual message rule to the induced maximizing-sector rule.
Section 8 gives a sharp endpoint and a two-sided inverse theorem for
prediction from erasures. Section 9 extends the rank law and sharp constants
to rare symmetric posterior-mean channels.

The fixed-message guessing model and the distinction between noise before
and after the helper's decision are due to the existing guessing literature
[1,2]. A preceding manuscript [9] proved the high-erasure failure of greedy
dictator and the two-message leading constant \(A_2\kappa_s\), with an
unspecified \(o(\sqrt h)\) error. We preserve and credit those results.
A separate companion [10] studies growing moment orders, finite-block
phases, and the exactly half-erased channel. None of those results is counted
as a new theorem here. The new contributions are the finite-block full-rank
reduction, its sharp message-geometry consequences and error bounds,
complete near-optimizer classifications, and the rare-channel and
prediction consequences proved below.

Gaussian approximation, posterior sorting, Fourier projection, Gaussian
sector geometry, and the arcsine identity are established tools. In
particular, the Gaussian maximum/mean-width connection is classical [7].
Our three-message converse uses a scalar range identity and proves an
upper bound over every actual erasure helper; it does not assume a general
multivariate Gaussian comparison.

## 2. Posterior projection and upper integrated quantiles

**Lemma 2.1 (first-level projection).** For the quantities in (1),
\[
\begin{gathered}
q_a=\mu_a+L_a+Q_a,\qquad L_a(X)=\sum_i\alpha_{ai}X_i,\\
\|Q_a\|_2\le h,\qquad |\alpha_{ai}|\le h,\qquad \sum_a\alpha_a=0 .
\end{gathered}                                                       \tag{7}
\]
The intentionally loose constants cover all stochastic helpers.

**Proof.** For a Walsh set \(A\subseteq[n]\),
\(\mathbb E[X_A\mid Y]=\prod_{i\in A}Y_i\). The functions
\(\psi_A(Y)=h^{-|A|/2}\prod_{i\in A}Y_i\) are an orthonormal family on
observation space. They need not form a complete basis there. The source
Walsh coefficient of \(q_a\) is \(h^{|A|/2}\beta_{a,A}\), where
\(\beta_{a,A}=\mathbb E[b_a(Y)\psi_A(Y)]\). Bessel's inequality gives
\(\sum_A\beta_{a,A}^2\le\mathbb E b_a^2\le1\).
Parseval on the complete source Walsh basis gives
\(\|Q_a\|_2^2\le h^2\). Also
\(|\alpha_{ai}|\le\mathbb E|Y_i|=h\), and summing the coefficients over
messages yields \(\mathbb E Y_i=0\). In fact
\(|\alpha_{ai}|\le h/2\), by separating \(Y_i=1\) and \(Y_i=-1\);
we shall use this sharper bound only in the three-message inverse proof.
\(\square\)

For an integrable real variable \(V\), let
\[
U_V(t)=\int_{1-t}^1 F_V^{-1}(u)\,du
=\inf_{z\in\mathbb R}\{tz+\mathbb E(V-z)_+\},\qquad 0\le t\le1.        \tag{8}
\]
At endpoints use the continuous extension. This upper integrated quantile
selects the largest mass \(t\), fractionally at a quantile atom.

**Lemma 2.2 (top-mass stability).** At \(t=k/N\), for a uniform list of \(N\)
values, \(U_V(t)\) is their largest-\(k\) sum divided by \(N\). Moreover,
\[
\sup_{0\le t\le1}|U_V(t)-U_W(t)|\le W_1(V,W),\qquad
U_{\sigma Z}(t)=\sigma g(t),\quad \sigma\ge0.                        \tag{9}
\]

**Proof.** The first assertion follows by choosing a quantile in (8);
the infimum's minimizers bracket exactly the top mass. For every coupling,
the positive-part function implies
\(|\mathbb E(V-z)_+-\mathbb E(W-z)_+|\le\mathbb E|V-W|\) uniformly in \(z\).
Taking infima and then the infimum over couplings proves the first bound.
Alternatively, the monotone quantile coupling attains the one-dimensional
Wasserstein distance. Integrating \(z\varphi(z)\) over the largest normal
tail proves the last identity. These arguments include atoms and ties.
\(\square\)

**Lemma 2.3 (normal approximation at the unnormalized scale).** If
\(L=\sum_i a_iX_i\) and \(\sigma^2=\sum_i a_i^2\gt 0\), then
\[
W_1(L,\sigma Z)\le
3\,\frac{\sum_i|a_i|^3}{\sigma^2}\le3\max_i|a_i|.                    \tag{10}
\]
If \(\sigma=0\), the distance is zero.

**Proof.** This is the classical Lipschitz Stein estimate [3, Theorem 3.1],
rescaled explicitly. A short verification is useful. For a smooth
1-Lipschitz test, the normal Stein solution has
\(\|f''\|_\infty\le2\). Put \(a_i'=a_i/\sigma\),
\(T=L/\sigma\), and \(T_i=T-a_i'X_i\). Independence and Taylor's formula give
\[
\left|\mathbb E[Tf(T)]-\sum_i(a_i')^2\mathbb E f'(T_i)\right|
\le\sum_i|a_i'|^3,
\]
\[
\left|\mathbb E f'(T)-\sum_i(a_i')^2\mathbb E f'(T_i)\right|
\le2\sum_i|a_i'|^3.
\]
The Stein equation, smooth approximation, and multiplication by \(\sigma\)
give (10). This is a standard probability estimate, not a new
normal-approximation theorem. \(\square\)

**Proof of Theorem 1.** The exact top-posterior identity is
\[
\Pr(R_b\le k)=\sum_a U_{q_a}(k/N)
=k/N+\sum_a U_{q_a-\mu_a}(k/N).                                    \tag{11}
\]
The constants contribute \(k/N\) because \(\sum_a\mu_a=1\); no conditioning
on a message of possibly zero probability is needed.
Replacing \(q_a-\mu_a\) by \(L_a\) costs at most \(h\), by (7) and (9).
Replacing \(L_a\) by \(\sigma_a Z\) costs at most \(3h\), by (10).
Sum over messages. The Gaussian variables are comparison variables for
integrated quantiles, not fictitious legal channel posteriors. \(\square\)

## 3. Sparse projection bounds and the message geometry

**Lemma 3.1 (uniform sparse absolute moment).** If \(0\lt h\lt 1/2\), then for
every real vector \(w\),
\[
\mathbb E|\langle w,Y\rangle|
\le c_0\sqrt{\frac h{1-2h}}\,\|w\|_2.                              \tag{12}
\]

**Proof.** Normalize \(\|w\|_2=1\), and put
\(W=\langle w,Y\rangle/\sqrt h\). Its characteristic function is positive:
\[
\phi_W(t)=\prod_i[1-h+h\cos(tw_i/\sqrt h)].
\]
With \(u_i=h[1-\cos(tw_i/\sqrt h)]\in[0,2h]\), use
\(\log(1-u)\ge-u/(1-2h)\) and \(1-\cos x\le x^2/2\). They imply
\[
\phi_W(t)\ge\exp[-t^2/(2(1-2h))].                                  \tag{13}
\]
For an integrable real variable \(V\), the standard absolute-moment identity
is
\[
\mathbb E|V|=\frac2\pi\int_0^\infty
 \frac{1-\mathbb E\cos(tV)}{t^2}\,dt.                              \tag{14}
\]
It follows by scaling the Dirichlet integral and Tonelli's theorem.
Applying (13) and evaluating the Gaussian integral in (14) gives
\(\mathbb E|W|\le c_0/\sqrt{1-2h}\). Homogeneity finishes the proof.
This argument and its two-message use are inherited from [9]; the
absolute-moment method is classical [8]. \(\square\)

**Lemma 3.2 (sharp message-energy upper bounds).** For \(M=2,3\),
\[
S(b)\le A_M\sqrt{\frac h{1-2h}}.                                   \tag{15}
\]

**Proof.** With two messages, \(\alpha_2=-\alpha_1\). The signed helper
\(b^\pm=2b_1-1\) has coefficient vector \(2\alpha_1\), and
\[
2\|\alpha_1\|_2=\mathbb E[b^\pm\langle w,Y\rangle]
\le\mathbb E|\langle w,Y\rangle|,\quad
w=\alpha_1/\|\alpha_1\|_2,
\]
when the vector is nonzero. Equation (12) gives the result, including the
zero case.

For three messages choose \(u_a=\alpha_a/\sigma_a\) when \(\sigma_a\gt 0\),
and an arbitrary unit vector otherwise. Then
\[
S=\mathbb E\sum_{a=1}^3b_a(Y)\langle u_a,Y\rangle
\le\mathbb E\max_{a\le3}\langle u_a,Y\rangle.                        \tag{16}
\]
The three projections have a jointly symmetric law. For three real numbers,
\[
\max z_a-\min z_a=\tfrac12\sum_{a\lt b}|z_a-z_b|.
\]
Symmetry therefore yields
\[
\mathbb E\max_{a\le3}\langle u_a,Y\rangle
=\tfrac14\sum_{a\lt b}\mathbb E|\langle u_a-u_b,Y\rangle|.              \tag{17}
\]
If \(d_{ab}=\|u_a-u_b\|_2\), then
\[
\sum_{a\lt b}d_{ab}^2=9-\|u_1+u_2+u_3\|_2^2\le9,\qquad
\sum_{a\lt b}d_{ab}\le3\sqrt3.                                       \tag{18}
\]
Apply (12) to each term of (17) and then (18).
This is an unrestricted helper bound, not a restriction to geometric
encoding rules. The identity (17) is specific to three numbers and is not
asserted for arbitrary message count. \(\square\)

## 4. Gaussian-block constructions and sharp operational bounds

**Lemma 4.1 (attainability of Gaussian cell centroids).** Fix a dimension
\(d\), a finite Gaussian-measurable partition \(C_1,\ldots,C_M\) of
\(\mathbb R^d\), and assume its boundaries have Gaussian measure zero.
Let \(z_a=\mathbb E[G\mathbf1_{G\in C_a}]\) for \(G\sim N(0,I_d)\).
At every fixed \(h\gt 0\) there are deterministic helpers such that
\[
S(b_n)\longrightarrow\sqrt h\sum_a\|z_a\|_2.                       \tag{19}
\]

**Proof.** Divide the source into \(d\) blocks \(I_j\) whose sizes grow, and
form \(V_{n,j}=|I_j|^{-1/2}\sum_{i\in I_j}Y_i\). Send the cell containing
\(V_n/\sqrt h\), using any deterministic boundary rule.
At fixed \(h\), the ordinary vector CLT gives \(V_n\Rightarrow\sqrt hG\).
Uniform second moments give convergence of first moments restricted to
cells with null boundaries. Permutation symmetry within a block makes
\(\alpha_{ai}\) constant there, and
\[
\sqrt{|I_j|}\,\alpha_{ai}
=\mathbb E[V_{n,j}\mathbf1_{\text{message }a}].
\]
The Euclidean norm of this aggregate vector equals \(\sigma_a\).
Its limit is \(\sqrt h z_a\), proving (19).
Equal block sizes with fewer than \(d\) ignored coordinates define a
construction for every sufficiently large integer \(n\), not just a
subsequence. \(\square\)

For two messages use the two half-lines; their centroid norms sum to \(c_0\).
For three messages use the three sectors of angle \(2\pi/3\) centered at
equally spaced unit vectors \(u_1,u_2,u_3\) in the plane. Rotational symmetry
gives \(z_a=t_3u_a\), where
\[
t_3=\frac1{2\pi}
 \left(\int_0^\infty r^2e^{-r^2/2}\,dr\right)
 \left(\int_{-\pi/3}^{\pi/3}\cos\theta\,d\theta\right)
=\frac{\sqrt3}{2\sqrt{2\pi}}.                                     \tag{20}
\]
Thus \(3t_3=A_3\).

**Theorem 4.2 (all-cutoff optimal envelope).** Define
\[
\mathcal B_M(h,t)=\limsup_{n\to\infty}\sup_b
 \Pr(R_b\le\lfloor t2^n\rfloor).
\]
For \(M=2,3\), \(0\lt h\lt 1/2\), and \(0\le t\le1\),
\[
\begin{split}
t+A_M\sqrt h\,g(t)-4Mh
&\le\mathcal B_M(h,t)\\
&\le t+A_M\sqrt{\frac h{1-2h}}\,g(t)+4Mh .
\end{split}                                                       \tag{21}
\]
The estimates are uniform in \(t\). The lower estimate is achieved by the
same construction at all cutoffs.

**Proof.** Combine Theorem 1, Lemma 3.2, Lemma 4.1, and continuity of \(g\).
For each fixed \(h\), the lower construction exists for all sufficiently
large blocklengths. The floor error tends uniformly to zero; uniform
continuity of \(g\) controls its corresponding argument error.
The endpoints are included with loose but valid bounds. \(\square\)

**Proof of Theorem 2.** For \(V=R_b/N\),
\(\mathbb E V^s=\int_0^1s t^{s-1}[1-\Pr(V\le t)]\,dt\).
Apply the finite-block upper CDF bound to every helper, and the lower
bound to the common construction, before taking any optimized
blocklength limit. Also \(D_s(n)/N^s\to1/(s+1)\).
The error integrates to at most \(4Mh\), since
\(\int_0^1s t^{s-1}dt=1\), including \(0\lt s\lt 1\).
Integration by parts or the change \(t=\Phi(z)\) gives
\[
(s+1)\int_0^1s t^{s-1}g(t)\,dt=\kappa_s.                            \tag{22}
\]
Finally \(1-\limsup(\text{cost})=\liminf(\text{gain})\); the common
construction's bound holds along all sufficiently large \(n\).
These facts prove both sides of (5), with the original order of limits.
\(\square\)

**Corollary 4.3 (fixed increasing losses).** Let \(\ell\) be bounded,
continuous, and nondecreasing on \([0,1]\), and let \(M=2,3\).
Define \(C_{M,\ell}(h)=\limsup_{n\to\infty}\min_b\mathbb E\ell(R_b/2^n)\).
As \(h\downarrow0\), the reduction
\(\int_0^1\ell(t)\,dt-C_{M,\ell}(h)\) has leading term
\[
A_M\sqrt h\int_0^1g(t)\,d\ell(t),
\]
with absolute error at most
\(4Mh\,\operatorname{Var}(\ell)+O(h^{3/2})\).
The same constructions work for every such fixed loss.

**Proof.** Integrate the rank-CDF bounds against the positive
Lebesgue--Stieltjes measure \(d\ell\). Its total mass is
\(\operatorname{Var}(\ell)\); the difference between the two square-root
amplitudes is \(O(h^{3/2})\). If a relative cost ratio is used, its baseline
must be positive. Indicator cutoffs are already covered directly by (21).
The statement concerns the blocklength limit, not a replacement of a
finite discrete baseline by its integral. \(\square\)

**Lemma 4.4 (energy characterizes first-order moment gain).** For fixed
\(M=2,3\) and \(s\gt 0\), writing
\(\Delta_{n,s,M}(b)=1-\mathbb E R_b^s/D_s(n)\), one has
\[
\sup_{n,b}
\left|\frac{\Delta_{n,s,M}(b)}{\sqrt h}
-\kappa_s\frac{S(b)}{\sqrt h}\right|\longrightarrow0
\quad(h\downarrow0).                                             \tag{23}
\]

**Proof.** For any sequence, (15) bounds \(S/\sqrt h\); pass to a
subsequence on which every \(\sigma_a/\sqrt h\) converges.
If a coefficient norm vanishes after this scaling, its sorted linear
contribution is bounded by \((s+1)\sigma_a=o(\sqrt h)\).
For a nonzero limiting norm,
\(\max_i|\alpha_{ai}|/\sigma_a\le h/\sigma_a\to0\), so (10) gives normal
convergence of the normalized linear score in \(W_1\).
This branch also forces \(n\to\infty\), since
\(\sigma_a\le\sqrt n\,h\).
The upper integrated quantiles converge uniformly; their rank-loss
integrals converge to (22). The higher-order terms cost \(O_{M,s}(h)\)
by (7). If every limiting norm is zero, the elementary sorted linear
bound and the same remainder suffice, without requiring \(n\to\infty\).
A violating sequence would contradict these alternatives, proving the
uniform assertion. \(\square\)

## 5. A strict four-message separation

**Theorem 5 (tetrahedral encoding improves on two independent majorities).**
For every fixed \(s\gt 0\), let \(C_n^{\mathrm{tet}}(h)\) and
\(C_n^{\mathrm{square}}(h)\) be the costs \(\mathbb E R_b^s/D_s(n)\)
of the regular-tetrahedral construction and two observed-majority bits
on disjoint growing blocks. For all sufficiently small \(h\gt 0\),
\[
\limsup_{n\to\infty} C_n^{\mathrm{tet}}(h)
\lt \liminf_{n\to\infty} C_n^{\mathrm{square}}(h).
\]
Their leading gain amplitudes are, respectively,
\[
W_{\mathrm{tet}}=\sqrt{\frac3\pi}
 \left(1+\frac2\pi\arcsin\frac13\right),\qquad
W_{\mathrm{square}}=\frac2{\sqrt\pi},\qquad W_{\mathrm{tet}}\gt W_{\mathrm{square}}.     \tag{24}
\]
Every blocklength limit point of either gain \(1-C_n(h)\) is within
\(16(s+1)h\) of \(\kappa_s W\sqrt h\).
An ordinary blocklength limit of either named scheme is not needed.

**Proof.** Use Lemma 4.1 with Gaussian Voronoi cells of four regular
tetrahedron vertices \(u_a\in\mathbb R^3\). Each centroid is parallel to its
vertex, with positive coefficient. Symmetry and the covariance
representation give
\[
\sum_a\|z_a\|=\mathbb E\max_a\langle u_a,G\rangle
=\sqrt{4/3}\,\mathbb E\max_{a\le4}Z_a,
\]
where \(Z_a\) are independent standard normals. Integration by parts yields
\(\mathbb E\max_{a\le4}Z_a=12\int\varphi(x)^2\Phi(x)^2dx\).
The density proportional to \(\varphi(x)^2\) is \(N(0,1/2)\).
For independent \(U,V\sim N(0,1)\), \(X\sim N(0,1/2)\),
\(\mathbb E\Phi(X)^2=\Pr(X-U\ge0,X-V\ge0)\).
The two differences have correlation \(1/3\). The Gaussian wedge-angle
formula gives this probability as
\(1/4+\arcsin(1/3)/(2\pi)\), proving \(W_{\mathrm{tet}}\).

The two disjoint majority bits give four planar quadrants, each with
centroid \((\pm1,\pm1)/(2\sqrt{2\pi})\). Their norms sum to
\(W_{\mathrm{square}}\). Theorem 1 and (19), integrated as above, give both
schemes' limit-point bounds with error \(16(s+1)h\). Finally
\[
\sqrt3\left(1+\frac2\pi\arcsin\frac13\right)
\gt \frac{7\sqrt3}{6}\gt 2,
\]
using \(\arcsin(1/3)\gt 1/3\), \(\pi\lt 4\), and \(147\gt 144\).
The positive first-order difference dominates the combined remainder
\(32(s+1)h\), proving the stated strict limsup/liminf separation.
This theorem compares these two specified schemes. It neither proves
global four-message optimality nor compares with every pair of arbitrary
biased one-bit encoders. \(\square\)

## 6. Binary rigidity and the necessary blocklength scale

In this section represent the two-message helper by its signed conditional
mean \(b(Y)\in[-1,1]\). Its signed source score has expansion
\[
v_b=\mathbb E[b(Y)\mid X]=\mu+L+Q,\qquad
L=\sum_i\alpha_iX_i,\quad \alpha_i=\mathbb E[b(Y)Y_i].
\]
Put \(\sigma=\|\alpha\|_2\), \(r=\sigma/\sqrt h\). Here
\(\sigma=S\) from the two-message formulation, since the two probability
coefficient vectors are \(\alpha/2\) and \(-\alpha/2\).
When \(\sigma\gt 0\), the canonical weights are \(w=\alpha/\sigma\).
For any unit weights let
\[
T_w=\langle w,X\rangle,\quad W_w=\langle w,Y\rangle/\sqrt h,\quad
\mathcal E_4(w,h)=h^{-1}\sum_iw_i^4.                               \tag{25}
\]
An observation halfspace \(B_w\) is the sign of \(\langle w,Y\rangle\),
with a fixed sign at a tie. A balanced source halfspace \(H_w\) uses the
usual sign off its zero set and any odd completion on that set; taking
\(H_w(X)=X_1\) on \(\langle w,X\rangle=0\) is one exact choice.
Then \(H_w(-X)=-H_w(X)\) and \(\mathbb E H_w=0\) in every finite dimension.

**Lemma 6.1 (a quantitative sparse fourth-energy deficit).** If
\(0\lt h\le1/4\), \(\|w\|_2=1\), and
\(\max_i|w_i|/\sqrt h\le A\), then
\[
\mathbb E|W_w|
\le\frac{c_0}{\sqrt{1-2h}}-C_A\mathcal E_4(w,h),\qquad
C_A=\frac{7e^{-1/A^2}}{360\pi A^3}\gt 0.                             \tag{26}
\]

**Proof.** Put \(a_i=w_i/\sqrt h\) and retain the notation \(u_i\) from
the proof of Lemma 3.1. On \(I_A=[1/(2A),1/A]\) every \(|a_it|\le1\).
The alternating cosine series gives
\[
1-\cos z\le z^2/2-z^4/24+z^6/720
\le z^2/2-z^4/30\quad(|z|\le1).
\]
Consequently
\[
\sum_i u_i\le t^2/2-t^4\mathcal E_4/30,\qquad
\phi_{W_w}(t)\ge
g_h(t)\exp\!\left(\frac{t^4\mathcal E_4}{30(1-2h)}\right),
\]
where \(g_h(t)=e^{-t^2/[2(1-2h)]}\).
For every \(t\), (13) gives \(\phi_{W_w}(t)\ge g_h(t)\).
Subtract the convergent absolute-moment representations (14).
On \(I_A\), \(g_h(t)\ge e^{-1/A^2}\), and
\(\int_{I_A}t^2dt=7/(24A^3)\). Using \(e^x-1\ge x\) and
\((1-2h)^{-1}\ge1\) gives exactly (26).
The difference integrand is nonnegative, justifying restriction to this
fixed interval. \(\square\)

**Corollary 6.2 (canonical finite-deficit bounds).** For a binary helper
with \(r\ge1/2\) and \(0\lt h\le1/4\), let
\[
\delta=\frac{c_0}{\sqrt{1-2h}}-r,\qquad
C_*=\frac{7e^{-1/4}}{2880\pi}.
\]
Its canonical weights satisfy
\[
\mathcal E_4(w,h)\le\delta/C_*,\qquad
\mathbb E[|W_w|(1-b(Y)\operatorname{sgn}_+(W_w))]\le\delta.          \tag{27}
\]

**Proof.** The coordinate bound \(|\alpha_i|\le h\) gives
\(\max_i|w_i|/\sqrt h\le1/r\le2\).
Also the canonical identity is
\(r=\mathbb E[b(Y)W_w]\le\mathbb E|W_w|\).
Apply (26) with \(A=2\). The second quantity in (27) is exactly
\(\mathbb E|W_w|-r\), including ties. \(\square\)

**Lemma 6.3 (diffuseness and robustness).** Along \(h_j\downarrow0\),
if unit weights satisfy \(\mathcal E_4(w_j,h_j)\to0\), then
\(T_{w_j}\) and \(W_{w_j}\) both converge to a standard normal,
their absolute first moments converge to \(c_0\), and their zero-atom
probabilities vanish. For centered source \(f\) and square-integrable
observation \(q\),
\[
\|\mathbb E[f(X)\mid Y]\|_2\le\sqrt h\,\|f\|_2,\qquad
\|\mathbb E[q(Y)\mid X]-\mathbb E q\|_2
\le\sqrt h\,\|q-\mathbb E q\|_2.                                  \tag{28}
\]

**Proof.** The source maximum weight is at most
\((h\mathcal E_4)^{1/4}\to0\); (10) gives its normal convergence.
For observations, set \(a_i=w_i/\sqrt h\) and
\(u_i=h[1-\cos(a_it)]\). At every fixed \(t\),
\[
\left|\sum_i u_i-t^2/2\right|\le t^4\mathcal E_4/24,\qquad
\sum_i u_i^2\le h t^2,\qquad \max_i u_i\le2h.
\]
Hence \(\log\phi_{W_w}(t)\to-t^2/2\). The characteristic-function
continuity theorem proves the observation limit. Both variances are one,
so their absolute values are uniformly integrable. Weak convergence
to a continuous normal law also makes the zero atoms vanish.

For (28), conditional expectation maps a nonconstant source Walsh
character \(X_A\) to the orthogonal product \(\prod_{i\in A}Y_i\)
of squared norm \(h^{|A|}\le h\). Parseval proves the first estimate.
The second is its Hilbert-space adjoint bound, tested against centered
unit source functions. \(\square\)

In particular, first-level coefficient vectors of two signed helpers obey
\[
\|\alpha_b-\alpha_{b'}\|_2\le\sqrt h\,\|b-b'\|_2.
\]
If \(f,f'\) are balanced source functions in \([-1,1]\) and \(b,b'\)
are observation functions in \([-1,1]\), (28) gives
\[
|\mathbb E[fb]-\mathbb E[f'b']|
\le\sqrt h\left(\sqrt{2\mathbb E|f-f'|}
                 +\sqrt{2\mathbb E|b-b'|}\right).                 \tag{29}
\]
For the coefficient estimate apply Bessel to
\(\mathbb E[(b-b')Y_i/\sqrt h]\); for (29) split the difference and
use exact source balance. This factor \(\sqrt h\) is essential:
unscaled \(L^1\) closeness alone would not give a first-order comparison.

**Theorem 6.4 (complete binary near-optimizer classification).**
For arbitrary \(h_j\downarrow0\), dimensions \(n_j\), and randomized signed
helpers \(b_j\), the following are equivalent:

1. For one fixed \(s\gt 0\),
   \(\Delta_{n_j,s,2}(b_j)/\sqrt{h_j}\to c_0\kappa_s\).
2. The same holds for every fixed \(s\gt 0\).
3. \(\|\alpha_{b_j}\|_2/\sqrt{h_j}\to c_0\).
4. The canonical weights exist eventually,
   \(\mathcal E_4(w_j,h_j)\to0\), and
   \(\mathbb E_Y|b_j-B_{w_j}|\to0\).
5. There exist unit weights \(u_j\) with
   \(\mathcal E_4(u_j,h_j)\to0\) and
   \(\mathbb E_Y|b_j-B_{u_j}|\to0\).

**Proof.** The first three conditions are equivalent by (23) and
\(\kappa_s\gt 0\). Under condition 3, eventually \(r\ge1/2\) and
\(\delta\to0\); (27) yields canonical fourth-energy convergence.
Let \(d=\mathbb E[|W_w|(1-b\operatorname{sgn}_+(W_w))]\to0\).
For every \(a\gt 0\),
\[
\mathbb E|b-\operatorname{sgn}_+(W_w)|
\le2\Pr(|W_w|\le a)+d/a.                                        \tag{30}
\]
Lemma 6.3 permits taking the upper limit and then \(a\downarrow0\).
This proves condition 4, which implies condition 5.

Under condition 5, the diffuse halfspace \(B_{u_j}\) satisfies
\(\langle\alpha_{B_{u_j}},u_j\rangle/\sqrt{h_j}
=\mathbb E|W_{u_j}|\to c_0\).
The upper norm bound (15) therefore forces
\(\|\alpha_{B_{u_j}}\|_2/\sqrt{h_j}\to c_0\).
The coefficient robustness after (28), with
\(\|b-B_u\|_2\le\sqrt{2\mathbb E|b-B_u|}\), transfers this limit to \(b_j\).
It implies condition 3 and finishes the equivalence. \(\square\)

**Corollary 6.5 (sharp joint-limit feasibility and emergent balance).**
Along given pairs \((n_j,h_j)\) with \(h_j\downarrow0\), a binary helper achieving the full
high-erasure leading constant exists if and only if \(n_jh_j\to\infty\).
Every first-order optimal helper also satisfies
\(\mathbb E b_j\to0\) and \(\mathbb E(1-b_j^2)\to0\).

**Proof.** Canonical necessity follows from
\(\mathcal E_4(w,h)\ge1/(nh)\).
For sufficiency use equal weights, whose fourth-energy is exactly
\(1/(nh)\), in Theorem 6.4. For emergent balance, the corresponding
observation halfspace becomes balanced by Lemma 6.3; its \(L^1\)
distance from the helper vanishes. The estimate
\(1-b^2\le2|b-B_w|\) proves asymptotic determinism. \(\square\)

The effective dimension \(d_{\mathrm{eff}}=1/\sum_iw_i^4\) of the canonical
weights must in fact satisfy \(h d_{\mathrm{eff}}\to\infty\).
This condition concerns the helper's effective weights, not simply its
ambient input dimension.

**Proposition 6.6 (an explicit distance bound).** With the assumptions
and notation of Corollary 6.2, for every \(a\gt 0\),
\[
\mathbb E|b-B_w|
\le\frac{8a}{\sqrt{2\pi}}+
       \frac{6\sqrt{\delta/C_*}+\delta}{a}.                        \tag{31}
\]
In particular the distance is \(O(\delta^{1/4})\) as \(\delta\downarrow0\).

**Proof.** The standard Stein estimate for the unit-variance independent
observation summands gives
\[
W_1(W_w,Z)\le3h^{-1/2}\sum_i|w_i|^3
\le3\sqrt{\mathcal E_4(w,h)}.
\]
Use the triangular cutoff that equals one on \([-a,a]\), vanishes
outside \([-2a,2a]\), and has Lipschitz constant \(1/a\).
It gives
\(\Pr(|W_w|\le a)\le4a/\sqrt{2\pi}
+3\sqrt{\mathcal E_4}/a\).
Combine this with (27) and (30), then optimize \(a\).
No optimal distance exponent is claimed. \(\square\)

The canonical/existential qualifier in Theorem 6.4 is necessary.
Take a displayed weight \(h^{1/5}\) on one coordinate and spread the
remaining squared mass equally over sufficiently many other coordinates
with their count times \(h\) tending to infinity. This representation has
\(\mathcal E_4\ge h^{-1/5}\to\infty\).
Nevertheless its observation halfspace differs from the majority on
the other coordinates only if the exceptional coordinate is retained,
an event of probability \(h\). Coefficient robustness makes it first-order
optimal. Its canonical weights satisfy the theorem. Thus the theorem
cannot be strengthened to every possible representation of a near-optimal
helper.

## 7. Intrinsic rigidity for three messages

**Theorem 7 (complete ternary near-optimizer classification).**
Consider any sequence \(h_j\downarrow0\) and randomized three-message
helpers, with \(\alpha_a,\sigma_a,S\) as in (1).
First-order optimality for one fixed positive moment, equivalently
\(S/\sqrt h\to A_3\), forces
\[
\frac{\sigma_a}{\sqrt h}\to t_3,\qquad
\langle u_a,u_b\rangle\to-\tfrac12\ (a\ne b),\qquad
h^{-1}\sum_i u_{ai}^4\to0,                                      \tag{32}
\]
where \(u_a=\alpha_a/\sigma_a\) exists eventually and \(t_3\) is (20).
For any maximizing label
\(a^*(Y)\in\arg\max_a\langle u_a,Y\rangle\),
\[
\mathbb E[1-b_{a^*(Y)}(Y)]\longrightarrow0.                       \tag{33}
\]
Conversely, eventual positivity of the \(\sigma_a\), the pairwise
inner-product and fourth-energy conditions in (32), and (33) imply
first-order optimality for every fixed positive moment.
The message probabilities tend to \(1/3\), and
\((\langle u_a,Y\rangle/\sqrt h)_{a=1}^3\) converges to the centered
normal vector with unit diagonal covariance and off-diagonal covariance
\(-1/2\).

**Proof.** We give the distinct steps because the sparse-observation
limit cannot be inferred just from a source CLT.

First no \(\sigma_a/\sqrt h\) can vanish along a subsequence.
If, for example, \(\sigma_3=o(\sqrt h)\), then
\(\alpha_1+\alpha_2+\alpha_3=0\) implies
\(|\sigma_1-\sigma_2|\le\sigma_3\).
Applying the binary bound to \(2b_1-1\) gives
\(2\sigma_1\le c_0\sqrt{h/(1-2h)}\).
Hence \(S/\sqrt h\le c_0+o(1)\lt A_3\), a contradiction.
Thus each scaled norm is bounded below eventually.

Let \(P=\sum_{a\lt b}\|u_a-u_b\|\).
The chain (16)--(18) forces \(P\to3\sqrt3\) and
\[
\frac{\mathbb E\max_a\langle u_a,Y\rangle-S}{\sqrt h}\to0.          \tag{34}
\]
Equality in the limiting Cauchy inequality in (18) gives all three
distances tending to \(\sqrt3\) and
\(\|u_1+u_2+u_3\|\to0\).
Taking inner products in \(\sum_a\sigma_a u_a=0\) now gives
\(\sigma_a-\frac12\sum_{b\ne a}\sigma_b=o(\sqrt h)\).
Together with \(S/\sqrt h\to A_3\), this proves equal norm limits \(t_3\).

For a pair let \(w_{ab}=(u_a-u_b)/\|u_a-u_b\|\).
The individual scalar deficits from (12) are nonnegative, and their
sum, divided by \(\sqrt h\), tends to zero by the tight chain above.
Therefore
\(\mathbb E|\langle w_{ab},Y\rangle|/\sqrt h\to c_0\).
The coordinate bound \(|\alpha_{ai}|\le h/2\), the positive norm limits,
and the distance limits give
\(\max_i|w_{ab,i}|/\sqrt h\le A\) for a fixed finite \(A\).
Lemma 6.1 forces \(h^{-1}\sum_iw_{ab,i}^4\to0\).
Put \(\bar u=(u_1+u_2+u_3)/3\).
Its norm tends to zero and \(\max_i|\bar u_i|/\sqrt h\) is bounded;
thus \(\sum_i\bar u_i^4/h\to0\).
Each \(u_a\) is \(\bar u\) plus a fixed linear combination of two
pairwise differences. The inequality
\((x+y+z)^4\le27(x^4+y^4+z^4)\) proves its fourth-energy condition.

For every fixed \(\lambda\in\mathbb R^3\), the observation linear
combination has fourth-moment sum
\[
h^{-1}\sum_i\left(\sum_a\lambda_a u_{ai}\right)^4\to0.
\]
Its variance tends to \(\lambda^\top G\lambda\) for the stated
rank-two covariance \(G\). The Lyapunov CLT applies if this limit is
positive; otherwise \(L^2\) convergence suffices.
Cramér--Wold gives the joint observation limit, including its degeneracy.

Let \(T_a=\langle u_a,Y\rangle/\sqrt h\), let \(V=\max_a T_a\), and
let \(D\) be the largest minus the second-largest projection.
Pointwise
\[
V-\sum_a b_aT_a\ge D(1-b_{a^*}).
\]
The expectation of the left side tends to zero by (34).
For any \(a\gt 0\),
\(\mathbb E(1-b_{a^*})\le
\mathbb E[V-\sum_a b_aT_a]/a+\Pr(D\le a)\).
The limiting Gaussian has distinct coordinates almost surely, so take
the upper limit and then \(a\downarrow0\) to obtain (33).
Each label is the Gaussian maximum with probability \(1/3\);
the message probabilities have the same limit.

For the converse, the direction and fourth-energy conditions give
the same joint normal limit. Its first moments converge since
\(\mathbb E\max_a|T_a|^2\le3\).
Moreover,
\[
0\le V-\sum_a b_aT_a
\le2\max_a|T_a|(1-b_{a^*}).
\]
Cauchy--Schwarz and (33) make its expectation vanish.
It follows that
\(S/\sqrt h=\mathbb E\sum_a b_aT_a\to\mathbb E\max_a G_a=A_3\).
Lemma 4.4 gives the moment assertion. \(\square\)

This is an intrinsic classification. Directions and labels may vary with
dimension and noise; it does not impose a fixed coordinate plane or one
prescribed block construction.

## 8. Prediction from erasures and a two-sided inverse theorem

For a balanced source Boolean function \(f\), define
\[
\Phi_h(f)=\mathbb E|\mathbb E[f(X)\mid Y]|
=\max_{b:\,|b|\le1}\mathbb E[f(X)b(Y)],\qquad
\mathcal N(h)=\sup_{n\ge1}\sup_{f:\,\mathbb Ef=0}\Phi_h(f).          \tag{35}
\]
The source functions in the supremum are Boolean. The best observation
response need not be balanced. This precise distinction agrees with the
prediction formulation in [4,5].

**Theorem 8.1 (dimension-uniform endpoint).** For \(0\lt h\lt 1/2\),
\[
\frac2\pi\arcsin\sqrt h\le\mathcal N(h)
\le\frac2\pi\sqrt{\frac h{1-2h}}+4h.                               \tag{36}
\]
In particular \(\mathcal N(h)=2\sqrt h/\pi+O(h)\).
The upper bound holds also for all balanced source functions in \([-1,1]\).

**Proof.** For any signed helper use \(v_b=\mu+L+Q\).
Exact source balance eliminates \(\mu\), and
\[
\mathbb E[fb]\le\mathbb E|L|+h
\le c_0\sigma+4h
\le\frac2\pi\sqrt{\frac h{1-2h}}+4h.
\]
The middle estimate is (10) tested against absolute value.
All estimates are uniform in dimension.
For the lower bound, use source majority on an odd number of bits and
observed majority. At each fixed \(h\), their standardized sums converge
jointly to unit normals with correlation \(\sqrt h\).
The Gaussian sign correlation, obtained from the angle of the positive
quadrant, is \(2\arcsin(\sqrt h)/\pi\). Taking odd blocklengths to infinity
proves the lower bound. \(\square\)

The exact arcsine upper bound for all balanced functions is a refined
conjecture in [5]. Equation (36) establishes its leading small-retention
asymptotic with no influence assumption. It does not prove the exact
conjectured inequality at any fixed positive \(h\).
Fixed-noise bounds under low-influence assumptions are established
in [6]; they have a different hypothesis and error order.

**Lemma 8.2 (matched diffuse halfspaces).** If \(h_j\downarrow0\) and
\(\mathcal E_4(w_j,h_j)\to0\), then
\[
\frac{\mathbb E[H_{w_j}(X)B_{w_j}(Y)]}{\sqrt{h_j}}\to2/\pi.         \tag{37}
\]

**Proof.** Set \(\beta_j=\alpha_{B_{w_j}}/\sqrt{h_j}\).
Then
\(\langle\beta_j,w_j\rangle=\mathbb E|W_{w_j}|\to c_0\),
while \(\|\beta_j\|\le c_0+o(1)\) by (15).
Expanding the square shows
\(\|\beta_j-c_0w_j\|_2\to0\).
The source halfspace is exactly balanced, so the score's constant
vanishes in its correlation. Its \(L^2\) coefficient error is \(o(1)\),
and \(\|Q\|_2/\sqrt h\le\sqrt h\).
Therefore the left side of (37) equals
\(c_0\mathbb E[H_{w_j}\langle w_j,X\rangle]+o(1)
=c_0\mathbb E|T_{w_j}|+o(1)\to c_0^2\).
The equality includes tied source sums. \(\square\)

**Theorem 8.3 (two-sided inverse theorem).** For balanced
\(f_j:\{-1,1\}^{n_j}\to[-1,1]\), arbitrary observation helper means
\(b_j\in[-1,1]\), and \(h_j\downarrow0\), the following are equivalent:

1. \(\mathbb E[f_j(X)b_j(Y)]/\sqrt{h_j}\to2/\pi\).
2. There exist unit weights \(w_j\) with
   \(\sum_iw_{ji}^4=o(h_j)\) such that
   \(\mathbb E_X|f_j-H_{w_j}|\to0\) and
   \(\mathbb E_Y|b_j-B_{w_j}|\to0\).

In the first condition's case one may choose the canonical first-level
weights of \(b_j\).

**Proof.** The upper-bound chain in Theorem 8.1, or its unscaled Stein
estimate, forces \(\|\alpha_{b_j}\|/\sqrt{h_j}\to c_0\).
Theorem 6.4 gives canonical diffuseness and the observation-side
approximation. Let \(T=L/\sigma\). Then
\[
\mathbb E[f_jT]
=\frac{\mathbb E[f_jb_j]+O(h_j)}{\sigma_j}\to c_0,
\qquad \mathbb E|T|\to c_0.
\]
The resulting weighted source sign deficit vanishes. Apply the same
small-interval argument as (30) to the source normal limit.
Changing the fixed sign convention at a tie to the odd completion
changes the distance by at most \(2\Pr(T=0)\to0\).
This proves necessity.

Conversely, Lemma 8.2 gives the leading correlation for the matched
halfspaces. Estimate (29), with both source functions exactly balanced,
changes it by \(o(\sqrt h)\) under the two asserted \(L^1\) approximations.
This proves sufficiency. \(\square\)

**Corollary 8.4 (source-only classification).** Along \(h_j\downarrow0\),
for balanced Boolean \(f_j\),
\(\Phi_{h_j}(f_j)/\sqrt{h_j}\to2/\pi\) if and only if there exist unit
weights \(w_j\) with \(\sum_iw_{ji}^4=o(h_j)\) and
\(\mathbb E_X|f_j-H_{w_j}|\to0\).
Consequently the full endpoint is attainable along given dimensions
if and only if \(n_jh_j\to\infty\).

**Proof.** Choose a best sign response in (35) for necessity and apply
Theorem 8.3. For sufficiency choose the matched observation halfspace
and use (29) and (37). The dimension condition is necessary by
\(\mathcal E_4\ge1/(nh)\); it is sufficient using an odd number of
equal-weight source bits no greater than \(n\), discarding at most one.
\(\square\)

## 9. Universality for rare informative observations

We now permit a general memoryless channel with a uniform sign input
\(X\) and observation \(O\) in a standard Borel space. Define the
posterior mean \(Z=\mathbb E[X\mid O]\in[-1,1]\). Assume its marginal
law is symmetric, and put
\[
p=\Pr(Z\ne0),\qquad \eta=\mathbb E Z^2,\qquad 0\lt \eta\le p\lt 1/2.       \tag{38}
\]
The source has independent copies of this channel. The helper may use
the whole \(O^n\), including any ancillary part, and is not restricted
to the posterior mean. The channel may vary as \(p\downarrow0\), with
no lower bound on \(\eta/p\).
Here \(\eta\) denotes posterior-mean variance, not the reverse-channel
KL strong-data-processing coefficient used in [1, Section 4].

Define \(q_a=\mathbb E[b_a(O^n)\mid X]\),
\(\alpha_{ai}=\mathbb E[b_a(O^n)Z_i]\), and \(S=\sum_a\|\alpha_a\|\).
Let \(\gamma_{M,s}(Q)\) be (4) for this fixed channel \(Q\).

**Theorem 9.1 (rare-channel rank law and sharp message constants).**
For every \(M,n\), every helper, and every rank cutoff,
\[
\left|\Pr(R_b\le k)-k/N-Sg(k/N)\right|
\le4M\sqrt{p\eta}.                                                \tag{39}
\]
For \(M=2,3\), one has
\[
S\le A_M\sqrt{\frac{\eta}{1-2p}},
\]
\[
\begin{split}
A_M\kappa_s\sqrt\eta-4M(s+1)\sqrt{p\eta}
&\le1-\gamma_{M,s}(Q)\\
&\le A_M\kappa_s\sqrt{\frac{\eta}{1-2p}}
          +4M(s+1)\sqrt{p\eta}. 
\end{split}                                                       \tag{40}
\]
In particular
\[
1-\gamma_{M,s}(Q)=A_M\kappa_s\sqrt\eta
                    +O_s(\sqrt{p\eta})                           \tag{41}
\]
uniformly over the stated channel family, including arbitrary
\(\eta/p\to0\). The same sign and three-sector constructions, applied
to sums of observed posterior means, achieve the leading constants.

**Proof.** Conditional independence gives
\(\mathbb E[X_A\mid O^n]=\prod_{i\in A}Z_i\).
The products of \(Z_i/\sqrt\eta\) form an orthonormal family on
observation space. Repeating the Bessel--Parseval argument yields
\[
q_a=\mu_a+L_a+Q_a,\qquad \|Q_a\|_2\le\eta,\qquad
|\alpha_{ai}|\le\mathbb E|Z|/2\le\sqrt{p\eta}/2,\qquad
\sum_a\alpha_a=0.                                                 \tag{42}
\]
The coordinate bound uses \(0\le b_a\le1\), \(\mathbb E Z=0\), and
Cauchy--Schwarz on \(\{Z\ne0\}\).
The proof of Theorem 1 now gives error
\(M(\eta+3\sqrt{p\eta})\le4M\sqrt{p\eta}\).
This proves (39) without any restriction on the ancillary observation.

For a unit vector \(w\), the characteristic function of
\(W=\langle w,Z^n\rangle/\sqrt\eta\) is
\[
\phi_W(t)=\prod_i(1-u_i(t)),\quad
u_i(t)=\mathbb E[1-\cos(tw_iZ_i/\sqrt\eta)]\in[0,2p].
\]
Symmetry makes this real and positive, and
\(\sum_i u_i(t)\le t^2/2\).
The logarithmic estimate and absolute-moment integral from Lemma 3.1 give
\[
\mathbb E|\langle w,Z^n\rangle|
\le c_0\sqrt{\frac{\eta}{1-2p}}.                                  \tag{43}
\]
The two-message opposite-vector argument and the three-message range
identity prove the asserted energy bounds.

Fix a channel with \(\eta\gt 0\). Form finitely many normalized block sums
of \(Z_i\). The ordinary CLT gives a centered normal limit with covariance
\(\eta I\). As in Lemma 4.1, the coefficient aggregates are the cell
first moments; signs and equilateral sectors have
\(S\to A_M\sqrt\eta\).
Unused coordinates extend the construction to every blocklength.
Integrate (39) against rank moments, exactly as in Theorem 2, to obtain
(40). For \(p\downarrow0\), the difference of the two energy amplitudes
is \(O(p\sqrt\eta)\), proving (41) uniformly.
At no point is a positive lower bound on \(\eta/p\) used. \(\square\)

**Corollary 9.2 (rare-channel prediction endpoint).** For the analogue
\(\mathcal N(Q)\) of (35),
\[
\frac2\pi\arcsin\sqrt\eta
\le\mathcal N(Q)
\le\frac2\pi\sqrt{\frac{\eta}{1-2p}}+4\sqrt{p\eta}.                 \tag{44}
\]
Thus \(\mathcal N(Q)=2\sqrt\eta/\pi+O(\sqrt{p\eta})\) uniformly
as \(p\downarrow0\).

**Proof.** For a signed helper, (42) holds with the loose coordinate
bound \(\sqrt{p\eta}\). The high-degree remainder is at most \(\eta\).
Source balance, the Stein estimate, and (43) give the upper bound.
For a fixed channel, the standardized source sum and observed
posterior-mean sum have correlation
\(\mathbb E[XZ]/\sqrt\eta=\sqrt\eta\), since
\(\mathbb E[XZ]=\mathbb E Z^2\).
Odd source majority and the sign of the observed sum give the lower
bound by their joint CLT and the arcsine identity. \(\square\)

**Example 9.3 (rare noisy reveals).** Suppose the source is revealed
with probability \(p\), then independently flipped with probability
\(\delta_p\lt 1/2\); otherwise an erasure is observed.
Writing \(a_p=1-2\delta_p\gt 0\), its posterior mean takes the values
zero and \(\pm a_p\), and \(\eta=p a_p^2\).
For \(M=2,3\),
\[
1-\gamma_{M,s}(Q)=A_M\kappa_s a_p\sqrt p+O_s(a_pp).                 \tag{45}
\]
The relative error tends to zero even when \(\delta_p\to1/2\)
arbitrarily quickly. Random observed reliability levels with symmetric
posterior-mean law are also covered through (38).

The rare-zero hypothesis cannot be replaced by \(\eta\to0\) alone.
For a pure binary symmetric channel of reliability \(\rho\downarrow0\),
\(Z=\pm\rho\), so \(\eta=\rho^2\) but \(p=1\).
The known dictator strategy [1] has blocklength-limit gain
\(\rho(1-2^{-s})\): its two posterior levels each occupy half of the
source list, and integrating \(t^s\) over its two halves gives that
formula. At \(s=1\) this is \(\rho/2\), strictly larger than the
rare-channel coefficient \((\sqrt2/\pi)\rho\).
This provides an explicit boundary to the universality statement.

## 10. Scope, comparisons, and remaining questions

The conclusions concern independent uniform binary sources, a fixed finite
helper alphabet, and actual posterior-optimal ranks.
Theorems 1 and 9.1 are finite-block statements about every helper.
The optimized moment formulas take the blocklength limit at a fixed
channel before the channel degenerates. The inverse theorems instead
allow arbitrary joint sequences of blocklength and erasure probability.
These are distinct statements, each with its own proved quantifiers.

The binary and ternary inverse results are complete asymptotic
classifications in the erasure model. They do not identify exact
optimizers at a fixed positive retention. There are many diffuse
weighted directions; unweighted majority is not uniquely selected.
Message balance and asymptotic determinism are conclusions rather than
assumptions. Source balance, in contrast, is an essential hypothesis
for the prediction problem: removing it permits an order-one constant
correlation.

For four or more messages the construction in Section 5 is a lower bound,
not a full converse. The classical Gaussian simplex/mean-width problem
[7] concerns optimization within a Gaussian geometric model.
Even a solution of that geometric problem would not by itself justify
a replacement of all sparse observations by Gaussian vectors.
Our exact three-message result avoids that gap through (17).

The finite-rank reduction, upper integrated quantile continuity, and
classical Stein bound should also be distinguished. The individual
probability tools are not claimed as original. The result specific to
this problem is their uniformly controlled combination for every actual
helper, and the subsequent sharp operational and inverse consequences.
The sparse fourth-energy deficit (26) provides the additional necessary
control of observation sums, which a source-side normal limit alone
cannot supply.

The closest established guessing comparison is [2], which solves noisy
oracle answers, including an \(M\)-ary completely symmetric answer
channel. There the helper knows the source before answering; here a
memoryless channel acts before the helper. Its exact modulo ordering is
not an erasure-helper converse. The original work [1] includes general
fixed-bit helpers and general binary-input channel bounds; neither that
definition nor the use of a posterior score is claimed as new.
The positive-rate compressed-side-information problem [12] instead
allows a description of length proportional to blocklength and determines
an exponential guessing rate. A fixed-message multiplicative improvement
vanishes under that exponential normalization. Its broad lossy-source
theorem and the present fixed-alphabet endpoint neither imply nor replace
one another.

For erasure prediction, [4,5] give finite-dimensional majority comparisons
and counterexamples, while [6] proves Gaussian bounds with low-influence
hypotheses. Theorem 8.1 supplies a leading endpoint uniform in dimension
without that hypothesis; Theorems 8.3--8.4 identify every sequence
attaining it. The exact fixed-\(h\) arcsine conjecture remains unproved
here. General invariance principles [11] remain broader results on
different hypotheses and are not replaced by this endpoint analysis.
The erasure-prediction discussion in [13, Section 5] records the general
correlation upper bound \(\sqrt h\) and the majority lower bound
\((2/\pi)\arcsin\sqrt h\), leaving a leading-constant gap at small \(h\).
Theorem 8.1 closes that endpoint gap, and Theorem 8.3 classifies all
asymptotically optimal pairs. This comparison concerns the prediction
results of [13], not its separate Unique Games hardness theorem.

The documented source comparison has not found an existing theorem with
the complete combination of quantifiers and conclusions proved here.
This is a bounded literature conclusion, not a worldwide-priority
certificate. The complete text of the original guessing paper,
the relevant erasure-prediction papers, the normal-approximation chapter,
and the relevant published comparison theorem were inspected.
Unpublished companion results are attributed explicitly.

Finite exact-arithmetic and numerical checks can detect errors in the
rank identities, normalization, and examples. They cannot prove the
continuum statements or inverse theorems; the arguments above do that.
This manuscript has not undergone external journal peer review or
proof-assistant verification.

Open problems include the all-helper four-message constant, fixed-noise
optimal rules, higher-order terms beyond the established remainder,
the optimized finite-\(nh\) profile, and a corresponding inverse theorem
for every rare informative channel in Section 9. None is used as an
assumption or counted as a delivered conclusion.

## References

[1] N. Weinberger and O. Shayevitz. Guessing with a Bit of Help.
*Entropy* **22**(1), 39 (2020).
[DOI: 10.3390/e22010039](https://doi.org/10.3390/e22010039).

[2] N. Ardimanov, O. Shayevitz, and I. Tamo. Minimum Guesswork With an
Unreliable Oracle. *IEEE Transactions on Information Theory*
**66**(12), 7528--7538 (2020).
[DOI: 10.1109/TIT.2020.3033305](https://doi.org/10.1109/TIT.2020.3033305).
The author version is [arXiv:1811.08528](https://arxiv.org/abs/1811.08528).

[3] L. H. Y. Chen, L. Goldstein, and Q.-M. Shao.
*Normal Approximation by Stein's Method*. Springer (2011),
Chapter 3, Theorem 3.1.
[DOI: 10.1007/978-3-642-15007-4](https://doi.org/10.1007/978-3-642-15007-4).

[4] P. Ivanisvili and X. Xie. Counterexample to majority optimality in
NICD with erasures. Preprint (2025).
[arXiv:2510.20013](https://arxiv.org/abs/2510.20013).

[5] P. Kamath, R. Kumar, and P. Manurangsi. When Majority Fails:
Tight Bounds for Correlation Distillation Conjectures. Preprint (2026),
version 1, especially Conjecture 2 and the small-retention results.
[arXiv:2604.06590v1](https://arxiv.org/abs/2604.06590v1).

[6] E. Mossel. Gaussian Bounds for Noise Correlation of Functions.
*Geometric and Functional Analysis* **19**, 1713--1756 (2010).
[DOI: 10.1007/s00039-010-0047-x](https://doi.org/10.1007/s00039-010-0047-x).

[7] Z. Kabluchko, A. E. Litvak, and D. Zaporozhets.
Mean width of regular polytopes and expected maxima of correlated Gaussian
variables. *Journal of Mathematical Sciences* **225**(5), 770--787 (2017).
[Author version, arXiv:1511.08479v3](https://arxiv.org/abs/1511.08479v3).

[8] A. Havrilla and T. Tkocz. Sharp Khinchin-type inequalities for symmetric
discrete uniform random variables. *Israel Journal of Mathematics*
**246**(1), 281--297 (2021).
[DOI: 10.1007/s11856-021-2244-8](https://doi.org/10.1007/s11856-021-2244-8).
Its lower comparison is not the upper bound proved in Lemma 3.1.

[9] W. Wen. One-Bit Guessing over Erasure Channels: Finite-prefix instability
and the sharp high-erasure optimum. Unpublished research manuscript,
25 November 2026. The two-message leading constant and the full
high-erasure greedy-dictator counterexample are prior results.

[10] W. Wen. One-bit guessing at growing moment orders: optimal high-moment
powers, a half-erasure solution, and finite-block phase transitions.
Unpublished research manuscript, 26 November 2026. The present paper
does not reassert those results as new.

[11] E. Mossel, R. O'Donnell, and K. Oleszkiewicz. Noise stability of functions
with low influences: Invariance and optimality. *Annals of Mathematics*
**171**(1), 295--341 (2010).
[DOI: 10.4007/annals.2010.171.295](https://doi.org/10.4007/annals.2010.171.295).

[12] R. Graczyk, A. Lapidoth, N. Merhav, and C. Pfister.
Guessing Based on Compressed Side Information.
*IEEE Transactions on Information Theory* **68**(7), 4244--4256 (2022).
[DOI: 10.1109/TIT.2022.3158475](https://doi.org/10.1109/TIT.2022.3158475).

[13] R. O'Donnell and J. Wright. A new point of NP-hardness for Unique Games.
*Proceedings of the 44th Annual ACM Symposium on Theory of Computing*
(STOC 2012), 289--306.
[DOI: 10.1145/2213977.2214005](https://doi.org/10.1145/2213977.2214005).
The cited prediction results are in Section 5 of the
[extended author version](https://www.cs.cmu.edu/~odonnell/papers/ug-hardness.pdf).
