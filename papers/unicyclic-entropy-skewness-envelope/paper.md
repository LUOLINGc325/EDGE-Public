---
title: "Sharp Entropy First-Passage Skewness Bounds for Unicyclic Markov Chains"
date: "26 November 2026"
lang: en
---

## Abstract

For a continuous-time Markov chain on a ring with \(N\geq3\) states, positive finite transition rates, and positive cycle affinity \(A\), consider the time at which accumulated medium entropy first reaches a large positive threshold. We prove that its threshold-scaled skewness has the sharp infimum
\[
 \min_{1\leq n\leq N}s(A/n),\qquad
 s(a)=2\sqrt a\,
 \frac{1+4e^a+e^{2a}}{\sqrt{(e^a-1)(1+e^a)^3}}.
\]
This is the lower envelope conjectured by Wampler and Barato. The central result is a variational theorem for normalized real polynomials for which two prescribed translates have only negative real roots. A minimizer has enough active critical-value constraints to leave at most one inactive critical point. The multiplier signs locate that point at the far left, and a second-variation calculation excludes it. The remaining polynomials are affine Chebyshev polynomials, including lower-degree limits. We give complete passage-time and spectral reductions, and construct positive finite-rate families approaching every branch of the envelope. The passage argument controls arbitrary fixed initial-phase distributions and negative individual entropy increments. It also identifies the original cut-edge convention and medium entropy at the level of asymptotic passage cumulants.

## 1. Introduction and attribution

Wampler and Barato introduced threshold-scaled first-passage skewness in stochastic thermodynamics and proposed an affinity-dependent lower envelope for unicyclic networks [1, Section 4.2]. Petkov proved the three-state case and recorded general-state passage and spectral reductions, leaving the coefficient minimization open for \(N\geq4\) [2, Section 7 and Appendix A]. Relations between current and first-passage generating functions are established in the broader framework of Gingrich and Horowitz [3].

For precise identification of the conjecture, equation (20) of arXiv:2110.14540v1 prints the sign \(\leq\), while its surrounding discussion, Figure 1, and the reported position of the sampled values describe a lower bound. The statement proved here is the lower-bound direction \(\mathcal S\geq\min_n s(A/n)\) expressed by that discussion.

The new mathematical step here is the polynomial variational theorem in Section 4. It solves the required minimization in every degree, rather than substituting \(N\) into a cubic calculation. The conclusion for every finite \(N\) follows from this theorem and an explicit construction that realizes all lower-degree branches as limits of positive finite-rate \(N\)-state rings.

The envelope, the general principle of current/passage inversion, and the two Hermitian entropy tilts are prior ingredients. The final classification of polynomials with completely active alternating critical values by Chebyshev polynomials is classical structure, not the new extremal step. The reduction in Section 3 is included to make the result self-contained and to fix the observable and its limiting cumulants. Its local inversion proof uses one-step passage recurrences. No pointwise bound on a current generating function is differentiated to infer a third-cumulant inequality.

The physical question is whether thermodynamic driving and a bound on the number of stages constrain non-Gaussian timing fluctuations even when all microscopic rates are unknown. Earlier work on cycle-completion skewness and kurtosis considered enzymatic schemes with an irreversible final transition [4]; its general-state bounds were supported numerically, with an analytic two-state analysis. Affinity-dependent current generating-function bounds [5] and steady-state current cumulant ratios [6] concern related but different quantities. In particular, the current ratio called skewness in [6] is not the standardized passage-time third cumulant used here. Our theorem determines the entire lower boundary for the latter observable in the stated ring class. It does not replace the broader-network conclusions of [3] or establish finite-sample statistical inference guarantees.

The result concerns a single ring, \(A>0\), and the scaled third cumulant of a positive-threshold passage time. It makes no assertion about multicyclic networks, equilibrium \(A=0\), or a kurtosis bound.

## 2. Model and main theorem

Fix \(N\geq3\). States are indexed modulo \(N\), and reverse rates are indexed by the edge they reverse:
\[
 L_{i,i+1}=u_i>0,\qquad
 L_{i+1,i}=w_i>0,\qquad
 L_{ii}=-(u_i+w_{i-1}).
 \tag{2.1}
\]
All rates are finite. Set
\[
 U=\prod_{i=0}^{N-1}u_i,\qquad
 V=\prod_{i=0}^{N-1}w_i,\qquad
 A=\log(U/V)>0.
 \tag{2.2}
\]
A clockwise crossing of edge \(i\) contributes
\[
 \ell_i=\log(u_i/w_i)
 \tag{2.3}
\]
to medium entropy; a reverse crossing contributes \(-\ell_i\). Individual \(\ell_i\) need not be positive. Let \(\Sigma(t)\) be the accumulated entropy, with \(\Sigma(0)=0\). For a threshold \(b>0\), define
\[
 T_b=\inf\{t\geq0:\Sigma(t)\geq b\}.
 \tag{2.4}
\]
The initial state has an arbitrary fixed probability distribution \(\rho\) on the \(N\) states. For a random variable with an exponential moment, \(\kappa_j\) denotes its \(j\)-th cumulant. Define
\[
 \mathcal S(L)=
 \lim_{b\to\infty}
 \sqrt b\,\frac{\kappa_3(T_b)}{\kappa_2(T_b)^{3/2}}.
 \tag{2.5}
\]
The theorem includes existence of this limit.

**Theorem 2.1 (sharp lower envelope).** For every chain satisfying (2.1)--(2.2), \(T_b\) is almost surely finite and has a positive exponential moment for every \(b>0\). The limit (2.5) exists, is finite, and is independent of \(\rho\). Moreover,
\[
 \mathcal S(L)\ \geq\ \min_{1\leq n\leq N}s(A/n),
 \tag{2.6}
\]
where
\[
 s(a)=2\sqrt a\,
 \frac{1+4e^a+e^{2a}}{\sqrt{(e^a-1)(1+e^a)^3}},
 \qquad a>0.
 \tag{2.7}
\]
For fixed \(N\) and \(A\), the right side of (2.6) is the infimum over all positive finite rates of affinity \(A\). The branch \(s(A/N)\) is realized by homogeneous rates. Every branch \(s(A/n)\), \(1\leq n < N\), is approached by a family of \(N\)-state chains whose rates remain positive and finite at every finite parameter value.

The same value of \(\mathcal S\) is obtained if the increments \(\ell_i\) in the observation are replaced by any fixed real increments \(\xi_i\) satisfying \(\sum_i\xi_i=A\). In particular, the medium-entropy convention and the convention assigning the full increment \(A\) to one clockwise cut edge have the same scaled passage skewness.

The last assertion is proved through exact passage decompositions, rather than through a bounded-difference argument followed by an unjustified exchange of differentiation and limits.

## 3. Passage cumulants and the spectral polynomial

### 3.1. Exponential moments of upward passages

Lift the chain to a nearest-neighbor chain \(X_t\) on \(\mathbb Z\). At site \(m\), the right and left jump rates are \(u_{m\bmod N}\) and \(w_{m-1\bmod N}\). Conditional on initial phase \(i\), take \(X_0=i\). The jump rates are bounded, so the lift is nonexplosive.

Let \(\pi\) be the stationary distribution of the phase chain. Stationarity makes
\[
 J=\pi_i u_i-\pi_{i+1}w_i
 \tag{3.1}
\]
independent of \(i\). Since
\[
 e^A=\prod_i\frac{\pi_i u_i}{\pi_{i+1}w_i}
     =\prod_i\left(1+\frac{J}{\pi_{i+1}w_i}\right)>1,
 \tag{3.2}
\]
we have \(J>0\): if \(J\leq0\), every positive factor in the product would be at most one. The stationary displacement rate of the lift is
\[
 \sum_i\pi_i(u_i-w_{i-1})=NJ>0.
 \tag{3.3}
\]

For real \(\eta\), introduce the displacement-tilted phase matrix
\[
 (K_\eta v)_i=
 u_i e^\eta v_{i+1}
 +w_{i-1}e^{-\eta}v_{i-1}
 -(u_i+w_{i-1})v_i.
 \tag{3.4}
\]
Its Perron eigenvalue \(\mu(\eta)\) is analytic near zero. The simple eigenvalue at zero has right vector \(\mathbf1\) and left vector \(\pi\), so
\[
 \mu(0)=0,\qquad
 \mu'(0)=\pi K'_0\mathbf1=NJ>0.
 \tag{3.5}
\]
Choose a sufficiently small \(\eta < 0\) for which \(\mu(\eta) < 0\), and a positive right eigenvector \(v\). The finite-phase tilted semigroup gives
\[
 \mathbb E_m\!\left[
 e^{\eta(X_t-m)}v_{X_t\bmod N}\right]
 =e^{\mu(\eta)t}v_{m\bmod N}.
 \tag{3.6}
\]
The expectation is finite: the number of jumps up to \(t\) is dominated by a Poisson random variable with a finite rate, and each displacement is \(1\) or \(-1\).

Write \(\tau_m\) for the first hit of \(m+1\), starting from \(m\). On \(\{\tau_m>t\}\), nearest-neighbor paths satisfy \(X_t\leq m\). Because \(\eta < 0\), (3.6) implies
\[
 \mathbb P_m(\tau_m>t)
 \leq \frac{v_{m\bmod N}}{\min_jv_j}\,e^{\mu(\eta)t}.
 \tag{3.7}
\]
Consequently every \(\tau_m\) has an exponential moment with any exponent strictly between \(0\) and \(-\mu(\eta)\). This common choice works for all phases. Successive upward passages are independent by the strong Markov property, and their laws are \(N\)-periodic. Every finite upward passage therefore has an exponential moment.

For later use, define the one-step Laplace transforms and the cycle transform by
\[
 f_i(s)=\mathbb E_i e^{-s\tau_i},\qquad
 B(s)=\prod_{i=0}^{N-1}f_i(s),\qquad
 G(s)=-\log B(s).
 \tag{3.8}
\]
They are analytic in a common complex neighborhood of zero; the logarithm is the branch with \(G(0)=0\). The transform \(B\) is the Laplace transform of an \(N\)-level upward passage from every initial phase, since multiplying all \(N\) phase transforms is unaffected by their cyclic order.

### 3.2. Nonmonotone entropy boundaries and initial mixtures

This subsection allows any observation increments \(\xi_i\in\mathbb R\) with \(\sum_i\xi_i=A\), while retaining the rates (2.1)--(2.2). Define \(F:\mathbb Z\to\mathbb R\) by
\[
 F(0)=0,\qquad F(m+1)-F(m)=\xi_{m\bmod N}.
 \tag{3.9}
\]
Then
\[
 \Sigma_\xi(t)=F(X_t)-F(i),\qquad
 F(m+N)=F(m)+A,\qquad
 F(m)=\frac ANm+\beta_{m\bmod N}
 \tag{3.10}
\]
for a fixed periodic sequence \(\beta\). Put
\(\Delta=\max_i\beta_i-\min_i\beta_i\).
For \(b>\Delta\), the integer
\[
 m_i(b)=\min\{m\in\mathbb Z:F(m)-F(i)\geq b\}
 \tag{3.11}
\]
exists and exceeds \(i\). Indeed, \(F(m)\) tends to the corresponding infinities as \(m\to\pm\infty\), and \(F(m)-F(i)\leq\Delta\) for \(m\leq i\).

Every site below \(m_i(b)\) fails the threshold, and a nearest-neighbor path cannot reach a larger site without first visiting \(m_i(b)\). Hence the exact identities
\[
 T_b=\inf\{t\geq0:X_t=m_i(b)\},\qquad
 m_i(b+A)=m_i(b)+N
 \tag{3.12}
\]
hold, even when some \(\xi_i\) are negative and \(F\) is not monotone. For an arbitrary \(b>0\), choose an upper site whose \(F\)-value exceeds \(F(i)+b\). Its hitting time dominates \(T_b\). Section 3.1 therefore proves almost-sure finiteness and an exponential moment for every threshold.

Fix \(b_0>\Delta\). For \(b\geq b_0\), write
\[
 b=kA+r,\qquad k\in\mathbb Z_{\geq0},\quad
 r\in[b_0,b_0+A).
 \tag{3.13}
\]
Let \(d_i(r)=m_i(r)-i>0\). These integers take only finitely many values as \(i\) and \(r\) vary: the linear term and bounded periodic term in (3.10) give uniform bounds for \(m_i(r)\) on this bounded threshold interval. Equation (3.12) and independence of successive passages give
\[
 \mathbb E_i e^{-sT_b}
 =B(s)^k R_{i,r}(s),\qquad
 R_{i,r}(s)=\prod_{j=0}^{d_i(r)-1}f_{i+j\bmod N}(s).
 \tag{3.14}
\]
After mixing the initial state,
\[
 \mathbb E_\rho e^{-sT_b}
 =B(s)^k H_{\rho,r}(s),\qquad
 H_{\rho,r}(s)=\sum_i\rho_iR_{i,r}(s).
 \tag{3.15}
\]
For fixed \(\rho\), the functions \(H_{\rho,r}\) belong to a finite collection of analytic functions, each equal to one at zero. They are all nonzero on some common disk around zero; their analytic logarithms have uniformly bounded derivatives there. Thus, for every fixed integer \(j\geq1\),
\[
 \kappa_j(T_b)
 =\frac bA\,(-1)^{j+1}G^{(j)}(0)+O(1),
 \qquad b\to\infty.
 \tag{3.16}
\]
The bounded remainder need not converge. This argument takes the logarithm after forming the initial mixture, so it does not average conditional cumulants incorrectly.

An \(N\)-level passage contains an independent initial exponential holding time. To see the independence, construct a jump using an exponential holding time independent of the choice of exit edge and the subsequent trajectory. The remaining time to the target depends only on that exit edge and subsequent trajectory. The cycle-passage variance is therefore strictly positive. In the notation (3.8),
\[
 -G''(0)>0.
 \tag{3.17}
\]
Combining (3.16)--(3.17) proves that the limit in (2.5) exists and equals
\[
 \mathcal S(L)=\sqrt A\,
 \frac{G'''(0)}{[-G''(0)]^{3/2}}.
 \tag{3.18}
\]
Neither \(B\) nor \(G\) depends on the increments \(\xi_i\). This proves the asserted invariance under all observation conventions with the same positive total increment \(A\), as well as independence of the fixed initial distribution.

### 3.3. A local transform identity from a passage recurrence

Return to the medium-entropy increments (2.3), and define the entropy-tilted backward matrix
\[
 (L_zv)_i=
 u_i e^{z\ell_i}v_{i+1}
 +w_{i-1}e^{-z\ell_{i-1}}v_{i-1}
 -(u_i+w_{i-1})v_i.
 \tag{3.19}
\]
Let
\[
 P(x)=\det(xI-L)=x^N+a_{N-1}x^{N-1}+\cdots+a_2x^2+a_1x,
 \quad C=U+V,\quad D=U-V>0.
 \tag{3.20}
\]
The zero eigenvalue of the irreducible finite-state generator is simple, and all other eigenvalues have strictly negative real part. The product of their negatives is positive: real factors are positive and conjugate pairs give positive squared moduli. Thus \(a_1=P'(0)>0\).

The determinant expansion gives
\[
 \det(xI-L_z)=P(x)+C-Ue^{Az}-Ve^{-Az}.
 \tag{3.21}
\]
Indeed, the factors on an adjacent two-cycle cancel the entropy tilts. The only permutations with an uncancelled tilt are the full clockwise and anticlockwise cycles, which contribute \(-Ue^{Az}\) and \(-Ve^{-Az}\). At \(z=0\), these terms are \(-U\) and \(-V\), giving (3.21). This argument applies to every \(N\geq3\).

To connect (3.21) to \(G\) without optional stopping, condition a one-step passage on its first jump. For real \(s\geq0\),
\[
 (s+u_i+w_{i-1})f_i(s)
 =u_i+w_{i-1}f_{i-1}(s)f_i(s).
 \tag{3.22}
\]
After a first left jump, the path must first return one level and then complete an independent copy of the original passage. The exponential moments already established analytically continue (3.22) to a neighborhood of zero.

For small \(s\), choose \(h_0(s)=1\) and define nonzero values on all integers by
\[
 h_{m+1}(s)=h_m(s)/f_{m\bmod N}(s).
 \tag{3.23}
\]
Equation (3.22) implies
\[
 s h_m=u_i h_{m+1}+w_{i-1}h_{m-1}-(u_i+w_{i-1})h_m,
 \quad i=m\bmod N.
 \tag{3.24}
\]
Moreover, \(h_{m+N}=e^{G(s)}h_m\). Let \(F\) now be the medium-entropy potential (3.9) and set
\[
 z=G(s)/A,\qquad v_m=e^{-zF(m)}h_m.
 \tag{3.25}
\]
Since \(F(m+N)-F(m)=A\), the vector \(v_m\) is \(N\)-periodic. Equation (3.24) becomes \(L_zv=sv\). Using (3.21) yields
\[
 Ue^{G(s)}+Ve^{-G(s)}=P(s)+C.
 \tag{3.26}
\]
At \((s,G)=(0,0)\), the derivative of the left side with respect to \(G\) is \(D>0\). The analytic solution through zero is therefore unique, and
\[
 G(s)=
 \operatorname{arcosh}\!\left(\frac{P(s)+C}{2\sqrt{UV}}\right)
 -\frac A2.
 \tag{3.27}
\]
Here and below, \(\operatorname{arcosh}\) denotes the analytic branch agreeing with the positive real value at \(\cosh(A/2)>1\).

Let \(\lambda(z)\) denote the analytic eigenvalue of \(L_z\) through zero. It is simple near zero, so the constructed eigenpair also proves the local identity
\[
 \lambda(G(s)/A)=s,\qquad G(s)=A\,\lambda^{-1}(s).
 \tag{3.28}
\]
In particular, (3.26) gives \(G'(0)=a_1/D>0\), and hence \(\lambda'(0)=AD/a_1>0\). This local inverse will be useful in the sharpness construction.

### 3.4. Two Hermitian tilts and normalization

Set
\[
 k=\tanh(A/4),\qquad
 c=\coth(A/2)=\frac{k+k^{-1}}2,\qquad
 h=\operatorname{csch}(A/2)=\frac{k^{-1}-k}2.
 \tag{3.29}
\]
For \(z=-\tfrac12+i\theta/A\), the matrix \(L_z\) is Hermitian. For \(v\in\mathbb C^N\),
\[
 v^*(-L_z)v
 =\sum_{i=0}^{N-1}
 \left|\sqrt{u_i}\,v_i
       -e^{i\theta\ell_i/A}\sqrt{w_i}\,v_{i+1}\right|^2.
 \tag{3.30}
\]
If this sum vanishes and some \(v_i\ne0\), propagation around the ring gives
\(1=e^{A/2-i\theta}\), impossible because \(A>0\). If one coordinate is zero, all are zero. Therefore \(-L_z\) is positive definite.

At \(\theta=0\) and \(\theta=\pi\), (3.21) respectively becomes
\[
 P(x)+C-2\sqrt{UV}=P(x)+kD,
 \qquad
 P(x)+C+2\sqrt{UV}=P(x)+D/k.
 \tag{3.31}
\]
Both polynomials have only strictly negative real roots, counted with multiplicity.

Define the dimensionless normalized polynomial
\[
 q(x)=D^{-1}P(Dx/a_1)
     =x+p x^2+r x^3+\cdots,
 \qquad
 p=\frac{a_2D}{a_1^2},\quad
 r=\frac{a_3D^2}{a_1^3}.
 \tag{3.32}
\]
Both \(q+k\) and \(q+k^{-1}\) have only negative real roots. With
\[
 g(x)=G(Dx/a_1)
     =\operatorname{arcosh}\!\left(\frac{q(x)+c}{h}\right)-\frac A2,
 \tag{3.33}
\]
direct differentiation gives
\[
 g'(0)=1,\qquad
 -g''(0)=c-2p,\qquad
 g'''(0)=3c^2-1-6cp+6r.
 \tag{3.34}
\]
Positive time rescaling cancels from (3.18). Consequently,
\[
 \frac{\mathcal S(L)}{\sqrt A}
 =\Phi(q):=
 \frac{3c^2-1-6cp+6r}{(c-2p)^{3/2}}.
 \tag{3.35}
\]
The problem has thus reduced to minimizing \(\Phi\) under the two real-root constraints.

## 4. A polynomial variational theorem in every degree

Fix \(0 < k < 1\) and an integer \(N\geq1\). Use the constants \(c,h,A\) from (3.29), equivalently \(A=4\operatorname{artanh}k\). Let \(\mathcal K_N\) be the set of real polynomials \(q\) of degree at most \(N\) such that
\[
 q(0)=0,\qquad q'(0)=1,
 \quad q+k\ \hbox{and}\ q+k^{-1}
 \ \hbox{have only strictly negative real roots}.
 \tag{4.1}
\]
Roots are counted with multiplicity; a degree drop is allowed. Write \(p=[x^2]q\) and \(r=[x^3]q\), taking missing coefficients to be zero.

For \(1\leq n\leq N\), let \(T_n\) be the Chebyshev polynomial satisfying \(T_n(\cosh t)=\cosh(nt)\), and put
\[
 z_n=\frac{A}{2n},\qquad
 q_n(x)=hT_n\!\left(\cosh z_n+\frac{\sinh z_n}{n}x\right)-c.
 \tag{4.2}
\]

**Theorem 4.1 (two-level polynomial minimization).** The set \(\mathcal K_N\) is compact in coefficient space, \(c-2p\) is uniformly positive on it, and
\[
 \min_{q\in\mathcal K_N}\Phi(q)
 =\min_{1\leq n\leq N}\Phi(q_n)
 =\frac1{\sqrt A}\min_{1\leq n\leq N}s(A/n).
 \tag{4.3}
\]
Every minimizer is one of the polynomials \(q_n\).

### 4.1. Compactification and a positive denominator

For fixed \(t>0\), the conditions on \(q+t\), together with \(q(0)=0\) and \(q'(0)=1\), are equivalent to
\[
 q(x)+t=t\prod_{j=1}^N(1+y_jx),
 \qquad
 y_j\geq0,\quad \sum_jy_j=1/t.
 \tag{4.4}
\]
Positive \(y_j\) represent finite negative roots; \(y_j=0\) represents a missing degree. In particular, zero values of \(y_j\) do not introduce a finite root at zero. The coefficient map from the compact simplex in (4.4) is continuous. Thus \(\mathcal K_N\), the intersection of the two compact coefficient images for \(t=k\) and \(t=k^{-1}\), is compact. It is nonempty because \(q(x)=x\) belongs to it.

Taking \(t=k^{-1}\) gives \(\sum_jy_j=k\), and therefore
\[
 p=k^{-1}\sum_{i < j}y_i y_j
 \leq \frac{k(N-1)}{2N}.
 \tag{4.5}
\]
It follows that
\[
 c-2p\geq c-k+k/N>0.
 \tag{4.6}
\]
All coefficients are nonnegative, and the leading coefficient of a polynomial of its actual degree is positive. The continuous functional \(\Phi\) consequently attains a minimum.

We analyze a minimizer in the coefficient space of its actual degree \(n\), not by assuming that its degree remains \(N\).

### 4.2. Critical points, local constraints, and multiplier rank

Suppose \(q\in\mathcal K_N\) has degree \(n\geq2\). Its derivative has exactly \(n-1\) distinct negative roots
\[
 v_1 < \cdots < v_{n-1} < 0.
 \tag{4.7}
\]
Rolle's theorem places all derivative roots between negative endpoint roots. To see that they are simple, recall that for a real-rooted polynomial \(f\), away from its roots,
\[
 (f'/f)'=-\sum_j\frac{m_j}{(x-\alpha_j)^2} < 0,
 \tag{4.8}
\]
where the distinct roots are \(\alpha_j\) with multiplicities \(m_j\). Thus a derivative zero away from the roots of \(f\) is simple. A repeated derivative zero must be a root of \(f\). Applied to both \(q+k\) and \(q+k^{-1}\), a repeated root of \(q'\) would therefore be a root of both distinct translates, which is impossible.

The rightmost critical point is a minimum, since the leading coefficient is positive. Define
\[
 \sigma_i=(-1)^{\,n-i};
 \tag{4.9}
\]
\(\sigma_i=1\) at a maximum and \(\sigma_i=-1\) at a minimum. In a sufficiently small neighborhood preserving the degree and the ordered simple negative critical points, membership in \(\mathcal K_N\) is equivalent to
\[
 q(v_i)\geq-k\quad(\sigma_i=1),\qquad
 q(v_i)\leq-k^{-1}\quad(\sigma_i=-1).
 \tag{4.10}
\]
Indeed, for either level \(-k\) or \(-k^{-1}\), these inequalities give one crossing on each successive monotonicity interval. A level attained at an extremum contributes a double root shared by the two adjacent intervals. The outer intervals provide the two outer crossings. All roots are negative because all critical points are negative and the final increasing branch has \(q(0)=0\), above both levels. The converse follows from the interlacing of roots and extrema of each real-rooted translate.

Write these inequalities explicitly as \(g_i(q)\geq0\), where
\[
 g_i(q)=
 \begin{cases}
 q(v_i)+k,&\sigma_i=1,\\
 -q(v_i)-k^{-1},&\sigma_i=-1.
 \end{cases}
 \tag{4.10a}
\]
Use coordinates \(a_j=[x^j]q\), \(j=2,\ldots,n\). Critical points depend smoothly on these coefficients, and
\[
 d\bigl(q(v_i)\bigr)=dq(v_i)
 \tag{4.11}
\]
because \(q'(v_i)=0\). The gradient of the corresponding feasible inequality, written with a nonnegative left side, is
\[
 \sigma_i(v_i^2,v_i^3,\ldots,v_i^n).
 \tag{4.12}
\]
Any collection of these gradients is linearly independent: its first as many columns form a nonzero diagonal matrix times a Vandermonde matrix. Thus the linear-independence constraint qualification holds, including at endpoint-polynomial double roots.

### 4.3. At most one inactive critical point

For \(n\geq3\),
\[
 \Phi_r=6(c-2p)^{-3/2}>0.
 \tag{4.13}
\]
Suppose a local minimizer has \(m\) active critical points
\(w_1 < \cdots < w_m\).
The usual multiplier necessary condition gives
\[
 \Phi_{a_j}=\sum_{\ell=1}^m\lambda_\ell w_\ell^j,
 \qquad j=2,\ldots,n,
 \tag{4.14}
\]
where \(\lambda_\ell\) has the sign of the corresponding \(\sigma_i\), or is zero. More precisely, \(\lambda_\ell=\mu_\ell\sigma_i\) with \(\mu_\ell\geq0\).

If \(m\leq n-3\) and \(m\geq1\), the equations with \(j=4,\ldots,m+3\) have zero left side. Their coefficient matrix is a Vandermonde matrix times the nonzero factors \(w_\ell^4\), so every \(\lambda_\ell\) vanishes. This contradicts (4.13) and the equation with \(j=3\). The case \(m=0\) gives the same contradiction directly. Hence
\[
 m\geq n-2.
 \tag{4.15}
\]

Now suppose \(m=n-2\geq1\). Set
\[
 R(x)=\prod_{\ell=1}^m(x-w_\ell).
 \tag{4.16}
\]
The \(m-1\) equations with \(j=4,\ldots,n\) have a one-dimensional nullspace. The standard Lagrange interpolation identity for polynomials of degree at most \(m-2\) gives
\[
 \lambda_\ell=\frac{C_0}{w_\ell^4R'(w_\ell)}
 \tag{4.17}
\]
for a constant \(C_0\). This also applies for \(m=1\), when there are no such equations. Evaluating the partial-fraction identity for \(1/R\) at zero gives
\[
 \sum_{\ell=1}^m\frac1{w_\ell R'(w_\ell)}
 =-\frac1{R(0)}.
 \tag{4.18}
\]
Consequently the \(j=3\) equation reads
\[
 \Phi_r=-\frac{C_0}{R(0)}.
 \tag{4.19}
\]
Every \(w_\ell < 0\), so \(R(0)>0\); hence \(C_0 < 0\), and no multiplier in (4.17) is zero. Their signs are
\[
 \operatorname{sign}\lambda_\ell=(-1)^{m-\ell+1}
 =(-1)^{n-\ell-1}.
 \tag{4.20}
\]
If an active point occurs before the unique inactive critical point, its original index is \(i=\ell\), whose allowed sign is \((-1)^{n-\ell}\), opposite to (4.20). There can be no such active point. Thus the only possible inactive point is the leftmost one, \(v_1\).

### 4.4. Excluding the remaining inactive point by a feasible second variation

Assume \(v_1\) is inactive and \(v_2,\ldots,v_{n-1}\) are active. By the rank calculation, the active equalities define a smooth one-dimensional manifold in the \(n-1\) coefficient coordinates. Its tangent polynomials vanish at zero to order at least two and at \(v_2,\ldots,v_{n-1}\). A nonzero tangent polynomial therefore has nonzero \(x^2\) coefficient; otherwise it would have at least \(n+1\) roots counted with multiplicity while having degree at most \(n\). Hence \(p=a_2\) is a local coordinate on the manifold. With this parameter,
\[
 \frac{dq(x)}{dp}
 =x^2\prod_{i=2}^{n-1}(1-x/v_i)
 =\frac{x^2q'(x)}{1-x/v_1}.
 \tag{4.21}
\]
The right side is a polynomial; the displayed quotient cancels the factor associated with \(v_1\).

Set
\[
 b_i=-1/v_i>0,\qquad
 H=\sum_{i=2}^{n-1}b_i.
 \tag{4.22}
\]
Because \(v_1\) is the most negative critical point, \(b_1 < b_i\) for \(i\geq2\). The \(x^3\) coefficient of (4.21) gives
\[
 \frac{dr}{dp}=H.
 \tag{4.23}
\]
Differentiate \(q'(v_i)=0\) along this manifold for \(i\geq2\). Using (4.21), the derivative with respect to \(x\) of its right side at \(v_i\) is
\(v_i^2q''(v_i)/(1-v_i/v_1)\).
Since the critical points are simple,
\[
 \frac{dv_i}{dp}=-\frac{v_i^2}{1-v_i/v_1},
 \qquad
 \frac{db_i}{dp}=-\frac{b_i}{b_i-b_1},
 \qquad
 H'=-\sum_{i=2}^{n-1}\frac{b_i}{b_i-b_1} < 0.
 \tag{4.24}
\]
Also \(q'(0)=1\) gives \(q'(x)=\prod_i(1+b_ix)\), so
\[
 2p=\sum_{i=1}^{n-1}b_i,\qquad H < 2p < c.
 \tag{4.25}
\]
The last inequality follows from (4.6).

Write \(d=c-2p>0\). Along the active manifold,
\[
 \frac{d\Phi}{dp}=3\mathcal B\,d^{-5/2},
 \qquad
 \mathcal B=c^2-1-2cp+6r+2H(c-2p).
 \tag{4.26}
\]
At a stationary point, \(\mathcal B=0\), and differentiation gives
\[
 \frac{d^2\Phi}{dp^2}
 =6\bigl[H-c+H'(c-2p)\bigr]d^{-5/2} < 0.
 \tag{4.27}
\]
This is an actual feasible second variation. The omitted constraint at \(v_1\) is strict, all critical points remain simple and negative, and the degree and leading coefficient remain unchanged in a sufficiently small neighborhood. Thus both directions on this active manifold remain feasible by (4.10). A local minimum is impossible.

Every minimizer of actual degree \(n\geq3\) therefore has all \(n-1\) critical points active.

### 4.5. The two lowest degrees

For degree one, normalization forces \(q=x\).

For degree two, \(q=x+px^2\), and the two discriminant conditions are equivalent to \(0 < p\leq k/4\). Direct differentiation yields
\[
 \frac{d}{dp}\Phi(p,0)
 =\frac{3(c^2-1-2cp)}{(c-2p)^{5/2}}.
 \tag{4.28}
\]
At any interior stationary point the second derivative is
\[
 -6c(c-2p)^{-5/2} < 0.
 \tag{4.29}
\]
Hence a minimizing quadratic must have \(p=k/4\), where its unique critical value is active. The endpoint \(p=0\) is the degree-one polynomial already included.

### 4.6. Classification of the fully active polynomials

Let \(q\) have actual degree \(n\geq2\) and all critical points active. Define
\[
 \Delta(x)=\frac{q(x)+c}{h}.
 \tag{4.30}
\]
Its simple critical points take the values \(+1\) at maxima and \(-1\) at minima. Each is therefore a root of \(\Delta^2-1\) of exactly multiplicity two. All roots of \(\Delta^2-1\) are negative real, by the two translate conditions. After cancelling these \(2n-2\) roots against \((\Delta')^2\), precisely two simple roots remain, one on each outer monotonicity interval. Denote them by \(\alpha < \beta < 0\). They cannot coincide or be critical points: any further multiple root of \(\Delta^2-1\) would also be a root of \(\Delta'\), contradicting the already exact multiplicities. Comparing leading coefficients gives
\[
 \frac{\Delta(x)^2-1}{\Delta'(x)^2}
 =\frac{(x-\alpha)(x-\beta)}{n^2}.
 \tag{4.31}
\]
For \(x>\beta\), both \(\Delta(x)>1\) and \(\Delta'(x)>0\). Integrating the positive square root of (4.31), with \(\Delta(\beta)=1\), gives
\[
 \operatorname{arcosh}\Delta(x)
 =n\operatorname{arcosh}
 \left(\frac{2x-\alpha-\beta}{\beta-\alpha}\right).
 \tag{4.32}
\]
Thus, as a polynomial identity,
\[
 \Delta(x)=T_n(ax+b),\qquad
 a=\frac2{\beta-\alpha}>0,\quad
 b=\frac{-\alpha-\beta}{\beta-\alpha}>1.
 \tag{4.33}
\]
Since \(\Delta(0)=c/h=\cosh(A/2)\), one has \(b=\cosh z_n\), where \(z_n=A/(2n)\). The normalization \(q'(0)=1\), together with
\[
 T'_n(\cosh z_n)
 =n\frac{\sinh(nz_n)}{\sinh z_n},
 \qquad h\sinh(nz_n)=1,
 \tag{4.34}
\]
forces \(a=\sinh z_n/n\). Therefore \(q=q_n\) as defined in (4.2). The degree-one formula also gives \(q_1=x\).

Conversely, each \(q_n\) lies in \(\mathcal K_N\). Its normalization follows directly from (4.34), and the roots of \(T_n(y)-1\) and \(T_n(y)+1\) all lie in \([-1,1]\), counted with multiplicity. The affine substitution in (4.2) sends each of them to a negative \(x\), since \(\cosh z_n>1\).

### 4.7. Objective values and conclusion of the variational proof

For a general feasible \(q\), the function \(g\) in (3.33) has the derivatives (3.34). For \(q_n\), the analytic identity \(T_n(\cosh t)=\cosh(nt)\) gives
\[
 g_n(x)=n\operatorname{arcosh}
 \left(\cosh z_n+\frac{\sinh z_n}{n}x\right)-\frac A2.
 \tag{4.35}
\]
Therefore
\[
 -g_n''(0)=\frac{\coth z_n}{n},\qquad
 g_n'''(0)=\frac{2\cosh^2z_n+1}{n^2\sinh^2z_n}.
 \tag{4.36}
\]
Substitution yields
\[
 \sqrt A\,\Phi(q_n)
 =\sqrt{A/n}\,
   \frac{2\cosh^2z_n+1}{\sqrt{\sinh z_n\cosh^3z_n}}
 =s(A/n).
 \tag{4.37}
\]
Compactness provides a minimizer. Sections 4.2--4.6 show that every minimizer is one of the \(q_n\), and every \(q_n\) is feasible. Equation (4.37) proves Theorem 4.1.

## 5. Sharpness by contracting fast symmetric clusters

Fix the original number \(N\), the affinity \(A>0\), and an integer \(1\leq n\leq N\). Choose \(u>w>0\) with
\[
 u/w=e^{A/n},\qquad a=A/n.
 \tag{5.1}
\]
When \(n=N\), homogeneous rates \(u_i=u\), \(w_i=w\) have entropy-tilted eigenvalue
\[
 \lambda_0(z)=u(e^{az}-1)+w(e^{-az}-1),
 \tag{5.2}
\]
because the tilted matrix has constant row sum equal to this expression and the eigenvalue through zero is simple. Equations (3.18) and (3.28) give \(\mathcal S=s(A/N)\).

For \(n < N\), partition the \(N\) cyclically ordered vertices into \(n\) nonempty consecutive clusters \(C_0,\ldots,C_{n-1}\) of sizes \(m_0,\ldots,m_{n-1}\), with \(\sum_jm_j=N\). Within every cluster, set both directions on every internal edge equal to \(M>0\). On the boundary edge from the last vertex of \(C_j\) to the first vertex of \(C_{j+1}\), set
\[
 u_{\mathrm{boundary},j}=m_j u,\qquad
 w_{\mathrm{boundary},j}=m_{j+1}w.
 \tag{5.3}
\]
All rates are positive and finite for finite \(M\), and
\[
 \prod_{\mathrm{edges}}\frac{u_i}{w_i}
 =\prod_{j=0}^{n-1}\frac{m_j u}{m_{j+1}w}
 =(u/w)^n=e^A.
 \tag{5.4}
\]
Thus the affinity is exactly fixed, not merely asymptotically fixed.

### 5.1. Effective tilted matrix, including one and two clusters

All internal entropy increments vanish. Across boundary \(j\), the forward increment is
\[
 a+\log m_j-\log m_{j+1}.
 \tag{5.5}
\]
Write the full tilted matrix as
\[
 L_M(z)=M B+C(z),
 \tag{5.6}
\]
where \(B\) is the direct sum of symmetric path generators inside the clusters and \(C(z)\) contains the boundary transitions and their untilted exit diagonals. The matrix \(C(z)\) is analytic in \(z\). The kernel of \(B\) consists of cluster-constant vectors, and its orthogonal complement has a strictly negative definite restriction of \(B\).

Let \(E\) embed a vector of cluster values as a vector constant on each cluster, and let \(\Pi\) average over each cluster. Then \(\Pi E=I\), and the compressed matrix \(H(z)=\Pi C(z)E\) acts by
\[
 \begin{aligned}
 (H(z)v)_j={}&
 u e^{az}(m_j/m_{j+1})^zv_{j+1}\\
 &+w e^{-az}(m_j/m_{j-1})^zv_{j-1}
 -(u+w)v_j.
 \end{aligned}
 \tag{5.7}
\]
The factors \(m_j\) in (5.3) cancel the stationary fraction \(1/m_j\) at the relevant boundary vertex of the fast symmetric cluster.

Let \(D_m(z)=\operatorname{diag}(m_j^z)\) and let \(S\) be cyclic forward shift on cluster indices. Then
\[
 H(z)=D_m(z)H_0(z)D_m(z)^{-1},
 \qquad
 H_0(z)=u e^{az}S+w e^{-az}S^{-1}-(u+w)I.
 \tag{5.8}
\]
The eigenvalue through zero is precisely (5.2).

These formulas retain the counting channels in the degenerate cluster cases. If \(n=2\), \(S=S^{-1}\), but the two terms in (5.8) carry different factors \(e^{az}\) and \(e^{-az}\); they must be summed only after tilting. If \(n=1\), \(S=I\), and the compressed matrix is the scalar
\[
 u(e^{az}-1)+w(e^{-az}-1).
 \tag{5.9}
\]
It describes counted boundary events within the single fast cluster. It is not replaced by the zero generator of an unobserved one-state process.

At \(z=0\), \(H_0(0)\) has a simple eigenvalue zero. For \(n\geq2\), its other Fourier-mode eigenvalues have real parts
\((u+w)(\cos(2\pi j/n)-1) < 0\).
For \(n=1\), simplicity holds because the matrix is scalar.

### 5.2. Joint analyticity and convergence of passage derivatives

Set \(\varepsilon=M^{-1}\). Choose a fixed orthonormal basis adapted to \(\ker B\) and its orthogonal complement. In this basis,
\[
 L_M(z)=
 \begin{pmatrix}
 C_{00}(z)&C_{01}(z)\\
 C_{10}(z)&\varepsilon^{-1}B_1+C_{11}(z)
 \end{pmatrix},
 \tag{5.10}
\]
where \(B_1\) is invertible. The matrix \(C_{00}(z)\) is similar to \(H(z)\), the change of basis accounting for the normalization of the cluster indicator vectors.

For \((\varepsilon,z,\lambda)\) near \((0,0,0)\), the inverse fast block extends analytically as
\[
 \begin{aligned}
 &(\varepsilon^{-1}B_1+C_{11}(z)-\lambda I)^{-1}\\
 &\hspace{15mm}=
 \varepsilon[B_1+\varepsilon(C_{11}(z)-\lambda I)]^{-1}.
 \end{aligned}
 \tag{5.11}
\]
The corresponding Schur-complement determinant is
\[
 \begin{aligned}
 \mathcal F(\varepsilon,z,\lambda)=\det\bigl[
 C_{00}(z)-\lambda I
 -\varepsilon C_{01}(z)
 [B_1+\varepsilon(C_{11}(z)-\lambda I)]^{-1}
 C_{10}(z)\bigr].
 \end{aligned}
 \tag{5.12}
\]
It is analytic across \(\varepsilon=0\). At \((0,0,0)\), its derivative with respect to \(\lambda\) is nonzero because zero is a simple eigenvalue of \(C_{00}(0)\). The analytic implicit-function theorem therefore gives a jointly analytic eigenvalue \(\lambda(\varepsilon,z)\) near \((0,0)\), with
\[
 \lambda(0,z)=\lambda_0(z).
 \tag{5.13}
\]
For small positive \(\varepsilon\), the full matrix at \(z=0\) is an irreducible Markov generator. Its simple zero eigenvalue is the branch just constructed, so this germ is the physical entropy eigenvalue used in (3.28). Joint analyticity implies convergence of every fixed \(z\)-derivative at zero; it gives more than pointwise convergence of eigenvalues.

At \(\varepsilon=0\),
\[
 \partial_z\lambda(0,0)=a(u-w)>0.
 \tag{5.14}
\]
A second application of the analytic implicit-function theorem gives a jointly analytic local inverse \(Z(\varepsilon,s)\) satisfying
\(\lambda(\varepsilon,Z(\varepsilon,s))=s\).
For each small positive \(\varepsilon\), (3.28) identifies its cycle-passage exponent as
\[
 G_\varepsilon(s)=A Z(\varepsilon,s).
 \tag{5.15}
\]
Thus every fixed derivative of \(G_\varepsilon\) at zero converges to the corresponding derivative of
\[
 G_0(s)=
 n\left[
 \operatorname{arcosh}\!\left(\frac{s+u+w}{2\sqrt{uw}}\right)
 -\frac a2\right].
 \tag{5.16}
\]
In particular,
\[
 -G_0''(0)=\frac{n(u+w)}{(u-w)^3}>0,\qquad
 G_0'''(0)=\frac{2n(u^2+4uw+w^2)}{(u-w)^5}.
 \tag{5.17}
\]
The strictly positive limiting denominator permits passage to the skewness ratio in (3.18):
\[
 \begin{aligned}
 \lim_{M\to\infty}\mathcal S(L_M)
 &=2\sqrt{A/n}\,
   \frac{u^2+4uw+w^2}{\sqrt{u-w}\,(u+w)^{3/2}}\\
 &=s(A/n).
 \end{aligned}
 \tag{5.18}
\]
This includes \(n=1\) and \(n=2\). For each finite \(M\), \(\mathcal S(L_M)\) is first defined by taking the threshold \(b\to\infty\). Only afterwards is \(M\to\infty\) taken. No interchange of the two limits is used.

## 6. Proof of the main theorem and the equality criterion

Section 3 proves finiteness, exponential moments, existence of scaled skewness, and independence from the fixed initial distribution and the observation convention with total increment \(A\). It assigns every physical chain a polynomial \(q\in\mathcal K_N\) satisfying (3.35). Theorem 4.1 gives
\[
 \mathcal S(L)=\sqrt A\,\Phi(q)
 \geq \min_{1\leq n\leq N}s(A/n).
 \tag{6.1}
\]
Section 5 supplies positive finite-rate families approaching every branch and homogeneous rates realizing the branch with \(n=N\). Taking a branch that minimizes the finite list proves the asserted sharp infimum. This completes the proof of Theorem 2.1.

The variational classification gives the following precise equality statement without requiring an additional inverse spectral rigidity theorem.

**Corollary 6.1 (polynomial equality condition).** For positive finite \(N\)-state rates of affinity \(A>0\), equality in (2.6) holds if and only if
\[
 D^{-1}P(Dx/a_1)
 =hT_N\!\left(\cosh\frac{A}{2N}
       +\frac1N\sinh\frac{A}{2N}\,x\right)-c
 \tag{6.2}
\]
and
\[
 s(A/N)=\min_{1\leq n\leq N}s(A/n).
 \tag{6.3}
\]
In particular, the sharp infimum is attained by some positive finite-rate \(N\)-state chain if and only if (6.3) holds. If \(s(A/N)>\min_{1\leq n\leq N}s(A/n)\), no positive finite-rate \(N\)-state chain attains the infimum.

**Proof.** The physical polynomial (3.32) has degree exactly \(N\), since \(P\) is monic and \(D,a_1>0\). Every polynomial minimizer is one of the \(q_n\), of exact degree \(n\). Equality therefore forces \(q=q_N\) and the branch condition (6.3). Conversely these two conditions give equality through (3.35) and (4.37). When (6.3) holds, homogeneous rates attain the infimum. \(\square\)

Equation (6.2) is a characterization in terms of the characteristic polynomial. A claim that it forces all individual rates to be homogeneous would require a separate inverse spectral argument and is not made here.

## References

[1] T. Wampler and A. C. Barato, “Skewness and kurtosis in stochastic thermodynamics,” *Journal of Physics A: Mathematical and Theoretical* **55** (2022), 014002. DOI: [10.1088/1751-8121/ac3b0c](https://doi.org/10.1088/1751-8121/ac3b0c). Preprint: [arXiv:2110.14540](https://arxiv.org/abs/2110.14540).

[2] S. Petkov, “A sharp lower bound for entropy first-passage skewness in a three-state Markov ring,” author preprint, [hexagon:2611.00566v1](https://hexagonmath.org/pdf/2611.00566v1), 2026. The manuscript states that it has not been peer reviewed. The three-state theorem and the general-state reductions are credited here as prior work; the general-state minimization is explicitly left open in its Section 7.

[3] T. R. Gingrich and J. M. Horowitz, “Fundamental bounds on first passage time fluctuations for currents,” *Physical Review Letters* **119** (2017), 170601. DOI: [10.1103/PhysRevLett.119.170601](https://doi.org/10.1103/PhysRevLett.119.170601). Preprint: [arXiv:1706.09027](https://arxiv.org/abs/1706.09027).

[4] A. C. Barato and U. Seifert, “Skewness and kurtosis in statistical kinetics,” *Physical Review Letters* **115** (2015), 188103. DOI: [10.1103/PhysRevLett.115.188103](https://doi.org/10.1103/PhysRevLett.115.188103). Author manuscript: [arXiv:1510.03279v1](https://arxiv.org/abs/1510.03279v1).

[5] P. Pietzonka, A. C. Barato, and U. Seifert, “Affinity- and topology-dependent bound on current fluctuations,” *Journal of Physics A: Mathematical and Theoretical* **49** (2016), 34LT01. DOI: [10.1088/1751-8113/49/34/34LT01](https://doi.org/10.1088/1751-8113/49/34/34LT01). Author manuscript: [arXiv:1605.07542v2](https://arxiv.org/abs/1605.07542v2).

[6] K. Ptaszyński, “Bounds on skewness and kurtosis of steady-state currents,” *Physical Review E* **106** (2022), 024119. DOI: [10.1103/PhysRevE.106.024119](https://doi.org/10.1103/PhysRevE.106.024119). Author manuscript: [arXiv:2204.08421](https://arxiv.org/abs/2204.08421).

## Disclosure and verification status

This manuscript was developed with AI assistance. It has not undergone external peer review, and no machine-checked proof is claimed. The mathematical arguments are stated in full so that their assumptions, limiting operations, and proposed contribution can be independently assessed.
