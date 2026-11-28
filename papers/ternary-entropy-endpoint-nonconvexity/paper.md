---
title: "High-entropy convolution on ternary groups"
subtitle: "Exact optimizers and failure of generalized Mrs. Gerber convexity"
author: "Collaborative research manuscript"
date: "26 November 2026"
lang: en
---

# Abstract

For a finite abelian group, consider the minimum entropy of a sum of independent random variables when both input entropies are prescribed. We determine its upper-endpoint behavior on every elementary abelian ternary group. In the last entropy strip, every fixed nonuniform noise entropy has an open endpoint band on which the fully optimized envelope equals the scalar one-heavy ternary convolution curve. We classify all minimizing pairs: both laws are uniform within the cosets of the same codimension-one subgroup, and each quotient law has one heavy atom. A uniform spectral argument gives the exact endpoint response at every noise entropy, including the affine and constant regimes. The curved regime has strictly negative, divergent endpoint curvature. Consequently, the separate-convexity conjecture for general finite abelian groups fails even on the three-element group and fails on every left neighborhood of the maximal entropy in every dimension. We also give explicit finite three-point violations with a positive rational lower bound in each dimension. The classical entropy-versus-collision extremum and known fixed-Potts-channel nonconvexity are credited; the additional conclusion concerns optimization over the entire noise entropy level, together with exact local optimality and all equality cases.

# 1. Problem, notation, and relation to earlier work

Throughout, logarithms are natural, $0\log0=0$, and all groups are written additively. For an integer $d\ge1$, set

\[
G_d=(\mathbb Z/3\mathbb Z)^d,\qquad N=3^d,\qquad
M=N/3,\qquad L=\log N,\qquad b=\log M.
\tag{1.1}
\]

For a probability law $P$ on $G_d$, let

\[
H(P)=-\sum_gP(g)\log P(g),\qquad
\mathcal D(P)=L-H(P).
\tag{1.2}
\]

The uniform law is $U(g)=1/N$. Convolution is

\[
(P*Q)(g)=\sum_hP(g-h)Q(h).
\]

Define the fully optimized envelope

\[
f_d(x,y)=\min_{H(P)=x,\ H(Q)=y}H(P*Q),
\qquad (x,y)\in[0,L]^2.
\tag{1.3}
\]

The two random variables are independent. Coordinates within either random variable may have arbitrary dependence. Each entropy level is nonempty and compact: continuity along the segment from a point mass to $U$ gives every entropy in $[0,L]$, and continuity on the finite simplex gives compactness. Thus the minimum in (1.3) is attained. Translation of either input does not change any of the three entropies.

Jog and Anantharam conjectured that the analogous envelope is convex in either entropy separately for every finite abelian group [JA12, Conjecture 1; JA13, p. 2]. Their treatment of groups of order a power of two appeared in IEEE Transactions on Information Theory [JA14]. The paragraph following the preprint conjecture explicitly distinguishes the optimization in (1.3) from the minimum-output-entropy curve of a fixed channel. That distinction matters here.

For a fixed Potts channel, Gu and Polyanskiy established sharp entropy contraction, one-heavy extremizers, and the relevant endpoint nonconcavity in deficit coordinates [GP23, Propositions 17--18 and 26(ii), Appendix C]. Their results already contain the scalar curve and its cubic mechanism used below. The fact that a one-heavy law maximizes the Euclidean norm at fixed Shannon entropy is also classical [HT01; SI16, Theorem 1]. We give the short ternary proof to keep the argument self-contained, without claiming that lemma as new.

Lau and Nair prove Haar-coset extremality for unconstrained linear combinations of entropies on finite abelian groups [LN24; LN26, Theorem 6]. Those linear support inequalities do not determine the nonconvex envelope at every exact input-entropy pair. Their entropy-preserving convolution criterion is consistent with the affine construction below. Neither fixed-channel optimization nor unconstrained linear-functional optimization identifies the full set of optimizers in (1.3).

**Contribution.** We prove an exact open endpoint band for the jointly optimized envelope on every fixed $G_d$, classify all its minimizing pairs, and determine every entropy-constrained spectral extremizer. These results show that optimizing the noise law does not remove the known fixed-channel curvature. They provide a counterexample to the general finite-abelian separate-convexity conjecture in its precise two-entropy model, with an explicit finite certificate in every dimension.

The scope is local at the upper endpoint, together with an exact affine rectangle and a complete endpoint-response classification. We do not determine $f_d$ on its entire square, claim a dimension-uniform width of the local band, or address other odd primes.

# 2. Main results

For $0\le s\le1$, define the ternary one-heavy law and its entropy deficit by

\[
q_s=\left(\frac{1+2s}{3},\frac{1-s}{3},\frac{1-s}{3}\right),
\quad
D(s)=\frac{(1+2s)\log(1+2s)+2(1-s)\log(1-s)}3.
\tag{2.1}
\]

Thus $D(s)=\log3-H(q_s)$, $D(0)=0$, and $D(1)=\log3$. A nonzero linear map $\ell:G_d\to\mathbb Z/3\mathbb Z$ has fibers of size $M$. Its lift of a ternary law $p$ is

\[
(\mathcal L_\ell p)(g)=p(\ell(g))/M.
\tag{2.2}
\]

Write $Q_{s,\ell,j}(g)=q_s(\ell(g)-j)/M$, where $j\in\mathbb Z/3\mathbb Z$.

**Theorem A (exact local formula and all minimizers).** Fix $d\ge1$ and $b<y<L$. There is a unique $s\in(0,1)$ with $D(s)=L-y$, and there exists $\epsilon_{d,y}>0$ such that, whenever $0<\delta<\epsilon_{d,y}$ and $D(t)=\delta$,

\[
f_d(L-\delta,y)=L-D(st).
\tag{2.3}
\]

Every minimizing ordered pair is

\[
(P,Q)=(Q_{t,\ell,i},Q_{s,\ell,j})
\tag{2.4}
\]

for the same nonzero linear quotient $\ell$ and arbitrary $i,j\in\mathbb Z/3\mathbb Z$. Counting distinct laws rather than repeated character labels, there are exactly $9(N-1)/2$ such ordered pairs.

For each fixed $d,y$ as above,

\[
L-f_d(L-\delta,y)
=s^2\delta+\frac{s^2(1-s)}3\delta^{3/2}+O_{d,y}(\delta^2),
\tag{2.5}
\]

and, on a sufficiently small open band,

\[
\frac{\partial^2}{\partial x^2}f_d(x,y)
=-\frac{s^2(1-s)}{4\sqrt{L-x}}+O_{d,y}(1).
\tag{2.6}
\]

The formula is independent of dimension after subtracting $L$; the asserted band width need not be.

**Theorem B (complete endpoint response and spectral equality).** For a law $Q$, let

\[
\widehat Q(\ell)=\sum_g Q(g)e^{2\pi i\ell(g)/3},\qquad
\rho(Q)=\max_{\ell\ne0}|\widehat Q(\ell)|.
\tag{2.7}
\]

Then

\[
\lim_{\delta\downarrow0}\frac{L-f_d(L-\delta,y)}{\delta}
=R_d(y)^2,
\qquad
R_d(y)=\max_{H(Q)=y}\rho(Q),
\tag{2.8}
\]

where

\[
R_d(y)=
\begin{cases}
1,&0\le y\le b,\\
s,&b<y<L,\quad D(s)=L-y,\\
0,&y=L.
\end{cases}
\tag{2.9}
\]

In the middle regime the maximizing noise laws are exactly the $Q_{s,\ell,j}$. In the lower regime, equality $\rho(Q)=1$ holds exactly when the support of $Q$ is contained in a coset of some codimension-one subgroup. At $y=b$, this condition forces uniformity on that coset. At $y=L$, the only law is $U$.

**Theorem C (endpoint phase classification and nonconvexity).** If $0\le y\le b$ and $b\le x\le L$, then $f_d(x,y)=x$. If $y=L$, then $f_d(x,L)=L$ for every $x$. For every $b<y<L$, the function $x\mapsto f_d(x,y)$ is nonconvex on every interval $[L-\eta,L]$, $0<\eta\le L$. In particular, the general finite-abelian separate-convexity conjecture fails already when $d=1$.

**Theorem D (an explicit finite violation).** For every $d\ge1$, put

\[
s=\tfrac12,\quad t_1=\tfrac14,\quad t_2=\frac1{1000N},\quad
y=L-D(s),\quad \delta_i=D(t_i),\quad x_i=L-\delta_i,
\quad \lambda=\frac{\delta_2}{\delta_1}.
\tag{2.10}
\]

Then $0<\lambda<1$, $x_2=\lambda x_1+(1-\lambda)L$, and

\[
f_d(x_2,y)-\bigl[\lambda f_d(x_1,y)+(1-\lambda)f_d(L,y)\bigr]
>\frac1{10^9N^2}.
\tag{2.11}
\]

This certificate does not require knowing whether $x_1$ or $x_2$ lies in the band of Theorem A.

# 3. Ternary entropy geometry

## 3.1. Scalar identities

Direct differentiation gives

\[
D'(s)=\frac23\log\frac{1+2s}{1-s},\qquad
D''(s)=\frac2{(1+2s)(1-s)}=\frac2{1+s-2s^2}.
\tag{3.1}
\]

Thus $D$ is strictly increasing on $(0,1)$. Its Taylor expansion at zero is

\[
D(t)=t^2-\tfrac13t^3+\tfrac12t^4+O(t^5).
\tag{3.2}
\]

The Fourier coefficients of $q_s$ are $1,s,s$, so

\[
q_s*q_t=q_{st}.
\tag{3.3}
\]

For later use, $D''$ is strictly decreasing on $[0,1/4]$. For fixed $0<s<1$, define $E_s(t)=D(st)-s^2D(t)$. Its value and first derivative vanish at zero, and

\[
E_s''(t)=s^2[D''(st)-D''(t)]>0\quad(0<t\le1/4).
\]

Consequently,

\[
D(st)>s^2D(t)\quad(0<s<1,\ 0<t\le1/4).
\tag{3.4}
\]

## 3.2. The classical fixed-entropy modulus bound

**Lemma 3.1.** Let $p$ be a ternary probability law, and let $H(p)=H(q_s)$. Its nontrivial Fourier modulus $r$ satisfies $r\le s$. For $0<s<1$, equality holds exactly for the three translates of $q_s$. The same characterization holds at $s=0,1$ with the natural coincident-uniform and point-mass interpretations.

**Proof.** With $\omega=e^{2\pi i/3}$,

\[
r^2=|p_0+p_1\omega+p_2\omega^2|^2
=\frac{3\sum_jp_j^2-1}{2}.
\tag{3.5}
\]

It suffices to maximize the squared Euclidean norm at fixed entropy. Sort the coordinates as $a\ge c_1\ge c_2$. For fixed $a\in[1/3,1]$, entropy decreases as $c_1$ increases from $(1-a)/2$ to $\min(a,1-a)$. The largest possible entropy at this $a$ is

\[
h_{\max}(a)=H(a,(1-a)/2,(1-a)/2),
\]

and the smallest is $H(a,a,1-2a)$ on $[1/3,1/2]$, and $H(a,1-a,0)$ on $[1/2,1]$. Both envelopes are continuous and strictly decreasing away from their uniform endpoint. Hence, at each fixed entropy in $(0,\log3)$, the feasible largest coordinates form an interval, with a unique sorted law at each coordinate. Its right endpoint has $c_1=c_2$, and is $q_s$.

At an interior point of this interval, $a>c_1>c_2>0$. Differentiating the entropy constraint gives

\[
c_1'(a)=-\frac{\log(a/c_2)}{\log(c_1/c_2)},
\]

\[
\frac12\frac{d}{da}(a^2+c_1^2+c_2^2)
=(a-c_2)-(c_1-c_2)\frac{\log(a/c_2)}{\log(c_1/c_2)}>0.
\tag{3.6}
\]

The sign follows because $u\mapsto\log(u/c_2)/(u-c_2)$ is strictly decreasing for $u>c_2$. Continuity includes the endpoints $a=c_1$, $c_2=0$, and $c_1=c_2$. Thus the norm has a unique sorted maximum at $q_s$. Permuting its single heavy coordinate gives exactly its three translations. Uniformity and deterministic laws settle the entropy endpoints. $\square$

As a consequence, if $H(p)\ge H(q_s)$, then $r\le s$, with equality only when $H(p)=H(q_s)$ and $p$ is a translate of $q_s$. This follows by applying the lemma at the actual entropy and using strict monotonicity of $D$. Lemma 3.1 is the ternary instance of the earlier Shannon--collision extremum [HT01; SI16].

## 3.3. Polar coordinates

Every ternary law has the representation

\[
P_{r,\theta}(j)=\frac{1+2r\cos(\theta+2\pi j/3)}3
\tag{3.7}
\]

where the parameters satisfy nonnegativity. Put $\Delta(r,\theta)=\log3-H(P_{r,\theta})$. In a neighborhood of $r=0$, uniformly with angular derivatives of any fixed finite order,

\[
\Delta(r,\theta)=r^2-\tfrac13r^3\cos3\theta+O(r^4).
\tag{3.8}
\]

The identity follows from the Taylor series of $(1+z)\log(1+z)$ and the averages of the first three powers of $2\cos(\theta+2\pi j/3)$: they are $0,2,2\cos3\theta$. For $s\in(0,1)$, the local entropy level $\Delta(S(\phi),\phi)=D(s)$ has $S(0)=s$, $S'(0)=0$, and

\[
S''(0)=s-\frac{3s^2}{(1-s)\log((1+2s)/(1-s))}<0.
\tag{3.9}
\]

For completeness, at ((s,0)) one has

\[
\Delta_r=D'(s),\qquad
\Delta_{\phi\phi}=-sD'(s)+\frac{2s^2}{1-s}.
\]

Implicit differentiation gives (3.9). Its sign is $\log(1+z)<z$ at $z=3s/(1-s)>0$.

# 4. Spectral optimization and a uniform endpoint estimate

## 4.1. Quotients and spectral equality

The lift in (2.2) satisfies

\[
H(\mathcal L_\ell p)=\log M+H(p),\qquad
(\mathcal L_\ell p)*(\mathcal L_\ell q)=\mathcal L_\ell(p*q).
\tag{4.1}
\]

Indeed each quotient fiber contains $M$ points, and the convolution sum contains $M$ terms for each quotient summand. In particular $H(Q_{s,\ell,j})=L-D(s)$. Apart from its trivial Fourier coefficient, its only nonzero coefficients are at $\ell,-\ell$, both of modulus $s$. One can see the vanishing of the other coefficients by summing a nontrivial character over the kernel.

Suppose $b<y<L$ and $H(Q)=y$. For any nonzero $\ell$, the entropy chain rule and the bound for an $M$-point alphabet give

\[
H(\ell(Y))=H(Y)-H(Y\mid\ell(Y))\ge y-\log M=H(q_s).
\tag{4.2}
\]

Lemma 3.1 implies $|\widehat Q(\ell)|\le s$. Equality forces equality throughout (4.2): the quotient is a translate of $q_s$, and every conditional fiber law is uniform. All three quotient masses are positive because $s<1$. Thus $Q=Q_{s,\ell,j}$. Conversely every such law attains $s$. This proves the middle case and all its equality cases in (2.9).

For $0\le y\le b$, choose a law supported on a fixed kernel with entropy $y$. Such laws exist by continuity from a point mass to its uniform law. They have $|\widehat Q(\ell)|=1$, while every Fourier coefficient of any probability law has modulus at most one. Equality in the triangle inequality for a convex combination of unit complex numbers says that all characters with positive mass have the same value. Hence $|\widehat Q(\ell)|=1$ exactly when the support lies in one fiber of $\ell$. At entropy $b$, a law supported on at most $M$ points can have entropy $b$ only by being uniform on the full fiber. The case $y=L$ is the unique uniform law. This completes the spectral classification.

## 4.2. Entropy Hessian bounds

We record explicit estimates to justify optimizing before taking a limit. For any law $P$, Pinsker's inequality in natural units gives

\[
\|P-U\|_1\le\sqrt{2\mathcal D(P)}.
\tag{4.3}
\]

Here is a finite proof of the needed constant. Let $A=\{g:P(g)>U(g)\}$, $\alpha=P(A)$, and $\beta=U(A)$. The log-sum inequality gives $\mathcal D(P)\ge D_{\rm Ber}(\alpha\|\beta)$. The latter function has value and derivative zero at $\alpha=\beta$, and second derivative $1/[\alpha(1-\alpha)]\ge4$. Therefore it is at least $2(\alpha-\beta)^2$. Since $\alpha-\beta=\|P-U\|_1/2$, (4.3) follows. The uniform case is immediate; remaining endpoint cases follow by continuity.

If $a=P-U$ and $\mathcal D(P)=\delta$, the zero-sum property improves the individual coordinate bound to

\[
|a(g)|\le\tfrac12\|a\|_1\le\sqrt{\delta/2}.
\tag{4.4}
\]

Set $r=N\sqrt{\delta/2}$. When $r<1$, the integral Taylor formula applied to $\psi(z)=(1+z)\log(1+z)-z$, for which $\psi''(z)=1/(1+z)$, yields

\[
\frac{N}{2(1+r)}\|a\|_2^2
\le\mathcal D(P)\le
\frac{N}{2(1-r)}\|a\|_2^2.
\tag{4.5}
\]

Convolution by $Q$ averages translates, so $a*Q$ obeys the same coordinate bound. Plancherel on the finite group, applied to the zero-mean function $a$, gives

\[
\|a*Q\|_2\le\rho(Q)\|a\|_2.
\tag{4.6}
\]

Combining the lower bound for the input with the upper bound for its convolution gives the uniform estimate

\[
\mathcal D(P*Q)\le\rho(Q)^2\frac{1+r}{1-r}\delta,
\qquad r=N\sqrt{\delta/2}<1.
\tag{4.7}
\]

The constants do not depend on $P$, its perturbation direction, or $Q$.

## 4.3. Endpoint limit and the affine rectangle

For $b<y<L$, (4.7) and the spectral maximum give the upper bound

\[
\frac{L-f_d(L-\delta,y)}{\delta}
\le s^2\frac{1+r}{1-r}.
\]

The lifted pair $Q_{t,\ell,0},Q_{s,\ell,0}$, where $D(t)=\delta$, gives the lower bound $D(st)/D(t)$. By (3.2) this ratio tends to $s^2$. The bounds are uniform before taking the minimum, and prove (2.8) in the middle regime.

For any independent $X,Y$, conditioning on $Y$ and translation invariance give

\[
H(X+Y)\ge H(X+Y\mid Y)=H(X).
\tag{4.8}
\]

If $y\le b\le x$, choose $Q$ supported in $\ker\ell$ with entropy $y$, and $P=\mathcal L_\ell p$ with $H(p)=x-b$. This $P$ is invariant under the kernel, so $P*Q=P$. Equality in (4.8) proves $f_d(x,y)=x$. The lower-regime endpoint response is consequently one. Uniform noise gives $f_d(x,L)=L$ and response zero. This proves Theorem B and the affine and constant assertions of Theorem C. We make no complete equality classification for the affine rectangle.

# 5. Proof of the exact joint local formula

The proof has two global localization steps followed by a local uniqueness argument. All vector spaces in this section are finite dimensional, and $d,y$ are fixed with $b<y<L$. Bounds may depend on these fixed parameters.

## 5.1. Smooth coordinates at the uniform input

Let $\mathbb E$ denote expectation under $U$, and set

\[
\mathcal V=\{v:G_d\to\mathbb R:\mathbb Ev=0,\ \mathbb Ev^2=2\}.
\]

This is a compact sphere. Every nonuniform law sufficiently near $U$ has a unique density $1+rv$ with $r>0$, $v\in\mathcal V$. Its deficit is

\[
\mathbb E[(1+rv)\log(1+rv)]
=r^2-\frac{r^3}{6}\mathbb Ev^3+O(r^4).
\tag{5.1}
\]

Uniform positivity for small $r$ follows from compactness of $\mathcal V$. The expansion is uniform, including derivatives through order two in any smooth chart on the sphere. Put $a=\sqrt\delta$. Substitute $r=au$ in (5.1), divide by $a^2$, and extend analytically at $a=0$. The resulting equation is $u^2=1$ there, with derivative $2$ at $u=1$. The implicit-function theorem, and a finite cover of the compact sphere, give a unique positive radius

\[
r(a,v)=a+\frac{a^2}{12}\mathbb Ev^3+O_{C^2}(a^3).
\tag{5.2}
\]

For small positive $a$, these coordinates cover the entire input entropy level $\mathcal D(P)=a^2$: (4.3) places every such input near $U$, and the radial second derivative is positive before any density vanishes.

Let $T_Qv(g)=\sum_hQ(h)v(g-h)$. The output density is $1+rT_Qv$, so its deficit is

\[
F_a(v,Q)=a^2 A(v,Q)+a^3 B(v,Q)+O(a^4),
\tag{5.3}
\]

where

\[
A(v,Q)=\tfrac12\mathbb E(T_Qv)^2,\qquad
B(v,Q)=\tfrac16\{A(v,Q)\mathbb Ev^3-\mathbb E(T_Qv)^3\}.
\tag{5.4}
\]

The remainder is uniform in value over the compact product of the input sphere and the full noise entropy level. It is uniform in $C^2$ on each smooth noise chart used below. No smoothness of the entire entropy level at boundary laws is assumed.

## 5.2. Global localization

Plancherel and Section 4 imply $A(v,Q)\le s^2$. Equality forces $Q=Q_{s,\ell,j}$ for some nonzero $\ell$, and $v$ to lie in the real span of the two characters $\ell,-\ell$. To justify this assertion, equality in the spectral bound first gives $\rho(Q)=s$; the spectral equality classification then shows that its only nonzero nontrivial modes are $\ell,-\ell$, so equality in Plancherel excludes all other input modes.

Translate the noise to make $j=0$. The unit sphere in that character plane has the parameterization

\[
v_\theta(g)=2\cos(\theta+2\pi\ell(g)/3).
\tag{5.5}
\]

At such a leading-order maximizing pair, $T_Qv_\theta=sv_\theta$, $\mathbb Ev_\theta^3=2\cos3\theta$, and hence

\[
B(v_\theta,Q_{s,\ell,0})
=\frac{s^2(1-s)}3\cos3\theta.
\tag{5.6}
\]

For each small $a>0$, choose any global maximum of $F_a$; it exists by compactness. Comparison with the lifted one-heavy candidate and division by $a^2$ show that every limit point of maximizing pairs satisfies $A=s^2$. This first localizes the noise to the finite set of lifted one-heavy laws and the input to the corresponding character plane.

For the second step, comparison with the same candidate gives

\[
0\le \frac{A(v_a,Q_a)-s^2}{a}
+B(v_a,Q_a)-\frac{s^2(1-s)}3+O(a).
\tag{5.7}
\]

The first term is nonpositive. Along any convergent subsequence, the first localization and continuity of $B$ therefore force $\cos3\theta=1$. Translate the input independently to make $\theta=0$. This proves that all global maxima enter any prescribed collection of sufficiently small neighborhoods of the finite candidate set, once $a$ is small enough. The assertion is uniform over all maximizers: its failure would give a compact subsequence contradicting the two limit arguments. It excludes boundary noise laws and distant stationary points.

## 5.3. Coordinates transverse to a quotient

Fix one candidate with heavy cosets at zero. Write $\chi(g)=2\pi\ell(g)/3$ and

\[
g_{\rho,\phi}(g)=1+2\rho\cos(\phi+\chi(g)),\qquad
\mathcal W=\{z:\mathbb E[z\mid\ell]=0\}.
\tag{5.8}
\]

The vector space $\mathcal W$ is orthogonal to the constant and both real character modes and has dimension $N-3$. Every nearby noise density has the unique form $g_{S(\phi,z),\phi}+z$, $z\in\mathcal W$, where its deficit constraint determines $S$ by the implicit-function theorem. The derivative with respect to $\rho$ is $D'(s)>0$, and the center has full support. Consequently this is a smooth chart on a fixed neighborhood of $(\phi,z)=(0,0)$.

At the center, $S=s$, $S_\phi=S_z=0$, and

\[
S_{\phi\phi}=s-\frac{3s^2}{(1-s)\log((1+2s)/(1-s))}<0,
\tag{5.9}
\]

\[
S_{zz}[z,z]=-
\frac{\mathbb E[z^2/g_{s,0}]}{D'(s)}<0\quad(z\ne0),
\qquad S_{\phi z}=0.
\tag{5.10}
\]

To verify (5.10), differentiate $\mathbb E[h\log h]$, where $h=g_{\rho,\phi}+z$. Every first derivative in $z$ is the expectation of $z$ times a function of $\ell$, and vanishes by conditional mean zero. The same observation removes the mixed $\phi,z$ derivative. The second $z$ derivative at fixed $\rho,\phi$ is $\mathbb E[z^2/g_{s,0}]$. Implicit differentiation gives (5.10); (5.9) is (3.9).

Parameterize the nearby input sphere by

\[
v(\theta,w)=\sqrt{1-\mathbb Ew^2/2}\,v_\theta+w,
\qquad w\in\mathcal W.
\tag{5.11}
\]

This chart has $N-2$ coordinates, as required for $\mathcal V$. If $T_z$ denotes convolution by the signed density $z$ relative to $U$, Fourier supports give the exact identity

\[
A(\theta,w,\phi,z)
=S(\phi,z)^2(1-\mathbb Ew^2/2)
+\tfrac12\mathbb E(T_z w)^2.
\tag{5.12}
\]

Indeed $T_{g}w=0$, $T_zv_\theta=0$, and $T_zw$ remains orthogonal to the character plane. Here $T_g$ means convolution by the probability density $g$ relative to $U$. The first term in (5.12) is the squared norm of the character component, and the second is that of its orthogonal complement. In particular, $A$ is independent of $\theta$ everywhere in this chart.

At the center, its Hessian in the normal coordinates $n=(w,\phi,z)$ is block diagonal:

\[
A_{ww}[w,w]=-s^2\mathbb Ew^2,\qquad
A_{\phi\phi}=2sS_{\phi\phi}<0,
\tag{5.13}
\]

\[
A_{zz}[z,z]=-\frac{2s}{D'(s)}\mathbb E[z^2/g_{s,0}],
\tag{5.14}
\]

with all mixed normal blocks zero. The final term of (5.12) has total degree four in $(w,z)$, so it contributes no second derivative at zero. Thus the normal Hessian is strictly negative definite, also for $d=1$, when the $w,z$ spaces have dimension zero.

## 5.4. Strict local uniqueness

At the center, (5.6) gives

\[
B_{\theta\theta}=-3s^2(1-s)<0.
\tag{5.15}
\]

Choose a fixed small convex coordinate box on which $A_{nn}\preceq-cI$ and $B_{\theta\theta}\le-c'$ for some $c,c'>0$. By (5.3), its $C^2$ remainder, and the exact $\theta$-independence of $A$, for all sufficiently small $a>0$,

\[
(F_a)_{nn}\preceq-\tfrac c2a^2I,\qquad
(F_a)_{\theta\theta}\le-\tfrac{c'}2a^3,\qquad
\|(F_a)_{\theta n}\|\le Ca^3.
\tag{5.16}
\]

The Schur complement bounds the possible mixed-block loss by $(2C^2/c)a^4$, smaller than the negative $\theta$-term of order $a^3$. Hence the full Hessian is negative definite on that box for small $a$, and $F_a$ is strictly concave there.

The center is exactly stationary for every such $a$, rather than merely stationary to leading order. Angular derivatives vanish by reflection of the ternary quotient. For a $w$ direction, the first derivative of the input entropy at the center is a multiple of

\[
\mathbb E[w\log(1+rv_0)]=0.
\]

Therefore $r_w=0$, and $T_{Q_{s,\ell,0}}w=0$. For a $z$ direction, $S_z=0$ and $T_zv_0=0$. Both directions give zero first output-deficit derivative. This verifies stationarity in every local coordinate.

Strict concavity now makes the center the unique maximum in the box. Section 5.2 places every global maximum inside one of the finitely many such boxes. The lifted one-heavy pairs are all feasible and all attain $L-D(st)$, proving (2.3)--(2.4). A nonzero character and its negative define the same kernel and the same three cosets; these are the only duplications. There are $(N-1)/2$ kernels, three heavy input cosets and three heavy noise cosets, giving the stated count. This proves the optimizer assertion of Theorem A.

# 6. Curvature and nonconvexity

Solving $D(t)=\delta$ using (3.2) gives

\[
t=\sqrt\delta+\tfrac16\delta+O(\delta^{3/2}).
\]

Substitution into $D(st)$ proves (2.5). The inverse $t$ is analytic as a function of $\sqrt\delta$ near zero, by the same nonsingular implicit-function argument as in Section 5.1. Therefore its power series can be differentiated on a sufficiently small positive interval, and the remainder after the cubic term in $\sqrt\delta$ has bounded second derivative with respect to $\delta$. Since $x=L-\delta$, two differentiations give (2.6). This proves the remaining assertions of Theorem A.

There is also a shorter nonconvexity proof independent of the local uniqueness analysis. Fix $b<y<L$ and $s$ as before. At $x=L-D(t)$, the feasible lifted pair and (3.4) imply

\[
\frac{L-f_d(x,y)}{L-x}\ge\frac{D(st)}{D(t)}>s^2
\quad(0<t\le1/4).
\tag{6.1}
\]

Theorem B says the same ratio tends to $s^2$ as $x\uparrow L$. For a convex function $g$ on $[c,L]$, the right-endpoint secant $[g(L)-g(x)]/(L-x)$ is nondecreasing in $x$, and therefore cannot exceed its limit at $L$. Arbitrarily small positive $t$ in (6.1) contradict this condition in every left neighborhood. Along with the affine and constant regimes already proved, this completes Theorem C. For $d=1$, $b=0$, so every nontrivial noise entropy has this nonconvexity.

# 7. A finite certificate with rational margins

Use the parameters in Theorem D. At $x_1$, the feasible lifted pair gives

\[
f_d(x_1,y)\le L-R_1\delta_1,
\qquad R_1=\frac{D(1/8)}{D(1/4)}.
\tag{7.1}
\]

At $x_2$, (4.7), with $\rho(Q)^2\le1/4$ for every permitted noise, gives

\[
f_d(x_2,y)\ge L-R_2\delta_2,
\qquad R_2=\tfrac14\frac{1+r}{1-r},\quad
r=N\sqrt{\delta_2/2}.
\tag{7.2}
\]

Here are entirely rational estimates for their difference. Put $A(t)=1+t-2t^2$ and $E(t)=D(t/2)-D(t)/4$. For $0\le t\le1/4$, both $A(t)$ and $A(t/2)$ lie in $[1,9/8]$, and

\[
E''(t)=\frac{t(1-3t)}{4A(t/2)A(t)}\ge\frac{4t}{81}.
\tag{7.3}
\]

Since $E(0)=E'(0)=0$, integration gives $E(t)\ge2t^3/243$. Also $16/9\le D''(t)\le2$, so

\[
\tfrac89t^2\le D(t)\le t^2\quad(0\le t\le1/4).
\tag{7.4}
\]

At $t=1/4$, $E(t)\ge1/7776$ and $D(t)\le1/16$; hence

\[
R_1\ge\tfrac14+\tfrac1{486}.
\tag{7.5}
\]

For $t_2=1/(1000N)$, (7.4) yields $r\le1/(1000\sqrt2)<1/1000$, so

\[
R_2<\frac{1001}{3996}=\tfrac14+\tfrac1{1998}.
\tag{7.6}
\]

The chord through the actual values at $x_1,L$, evaluated at $x_2$, is at most $L-R_1\delta_2$, because $f_d(L,y)=L$. Combining (7.2), (7.5), and (7.6) gives a strict Jensen violation larger than

\[
\left(\frac1{486}-\frac1{1998}\right)\delta_2
=\frac{14}{8991}\delta_2
\ge\frac7{5057437500N^2}
>\frac1{10^9N^2}.
\tag{7.7}
\]

All directions of the comparisons are essential: a feasible pair bounds $f_d(x_1,y)$ from above, while the uniform spectral estimate bounds $f_d(x_2,y)$ from below. No unproved equality for either finite point is used. This proves Theorem D.

For reproducible numerical coordinates, the accompanying certificate evaluates logarithms of positive rationals by

\[
\log u=2\sum_{k=0}^{m-1}\frac{z^{2k+1}}{2k+1}+\mathcal R_m,
\quad z=\frac{u-1}{u+1},\quad
|\mathcal R_m|\le\frac{2|z|^{2m+1}}{(2m+1)(1-z^2)}.
\tag{7.8}
\]

Rational interval arithmetic then encloses $D(t_i)$, $x_i$, $y$, and the chord weight for sample dimensions. These computed enclosures illustrate the analytic certificate; they do not replace the proof for arbitrary $d$.

# 8. Interpretation and limits

The last entropy strip has three different upper-endpoint behaviors. Noise entropy at most $\log(N/3)$ can be hidden in a hyperplane, producing an exact affine rectangle. At larger nonmaximal noise entropy, the sharp spectral mode is forced onto a ternary quotient. Cubic entropy geometry chooses its one-heavy direction, and the normal Hessian excludes all other input and noise modes. At maximal noise entropy, convolution is uniform.

The decisive distinction from fixed-channel results is the global localization of every noise optimizer on its full entropy level, followed by strict local uniqueness in all transverse directions. The cubic scalar formula itself is an established Potts-channel phenomenon. The result neither contradicts the binary-power theorems of [JA14] nor asserts that all entropy-convolution inequalities fail.

The local band is existential for each fixed $d,y$. Its width is not estimated, and no uniformity as $y\downarrow b$, $y\uparrow L$, or $d\to\infty$ is asserted. The finite certificate has an explicit dimension-dependent margin and avoids this width issue. No formula is claimed for the remaining entropy square, and the complete minimizer set in the affine rectangle is not determined here.

The literature comparison is based on the original preprint and conference text of Jog--Anantharam, the author-hosted final Gu--Polyanskiy article, the Sakai--Iwata preprint, and the accessible Lau--Nair texts. The formal [JA14] journal metadata was verified, but its typeset full text was not obtained; [HT01] was checked through metadata and its explicitly attributed theorem in [SI16], rather than its full text. No assertion of worldwide priority or external peer review follows from these access-limited searches.

# References

**[JA12]** V. Jog and V. Anantharam. *The Entropy Power Inequality and Mrs. Gerber's Lemma for Abelian Groups of Order $2^n$.* arXiv:1207.6355v1, 2012. Conjecture 1 and the following discussion on p. 3. [Original preprint](https://arxiv.org/abs/1207.6355).

**[JA13]** V. Jog and V. Anantharam. *The Entropy Power Inequality and Mrs. Gerber's Lemma for Groups of Order $2^n$.* IEEE International Symposium on Information Theory, 2013. DOI: [10.1109/ISIT.2013.6620295](https://doi.org/10.1109/ISIT.2013.6620295). [Author manuscript](https://people.eecs.berkeley.edu/~ananth/2011%2B/JogAnantharam_ISIT2013_EPI_MGL.pdf).

**[JA14]** V. Jog and V. Anantharam. *The Entropy Power Inequality and Mrs. Gerber's Lemma for Groups of Order $2^n$.* IEEE Transactions on Information Theory **60**(7), 3773--3786, 2014. DOI: [10.1109/TIT.2014.2317692](https://doi.org/10.1109/TIT.2014.2317692). Journal metadata verified; technical comparison uses [JA12--13].

**[GP23]** Y. Gu and Y. Polyanskiy. *Non-linear Log-Sobolev Inequalities for the Potts Semigroup and Applications to Reconstruction Problems.* Communications in Mathematical Physics **404**, 769--831, 2023. DOI: [10.1007/s00220-023-04851-1](https://doi.org/10.1007/s00220-023-04851-1). [Author-hosted final article](https://people.lids.mit.edu/yp/homepage/data/nlsi_potts.pdf).

**[HT01]** P. Harremoës and F. Topsøe. *Inequalities between entropy and index of coincidence derived from information diagrams.* IEEE Transactions on Information Theory **47**(7), 2944--2960, 2001. DOI: [10.1109/18.959272](https://doi.org/10.1109/18.959272). Full text not obtained; relevant extremum checked in [SI16].

**[SI16]** Y. Sakai and K. Iwata. *Extremal Relations Between Shannon Entropy and $\ell_\alpha$-Norm.* arXiv:1601.07678v1, 2016. Theorem 1 and its attribution of the collision-probability case. [Full preprint](https://arxiv.org/abs/1601.07678).

**[LN24]** C. W. (Ken) Lau and C. Nair. *An Entropic Inequality in Finite Abelian Groups Analogous to the Unified Brascamp--Lieb and Entropy Power Inequality.* IEEE International Symposium on Information Theory, 3588--3593, 2024. DOI: [10.1109/ISIT57864.2024.10619257](https://doi.org/10.1109/ISIT57864.2024.10619257).

**[LN26]** C. W. (Ken) Lau and C. Nair. *An entropic inequality in finite Abelian groups analogous to the unified Brascamp--Lieb and Entropy Power Inequality.* Expanded author text, 24 pages, associated with the 2026 book-chapter version. Theorem 6 and Remark 3(2). [Author text](https://chandra.ie.cuhk.edu.hk/pub/papers/HC/doubling-discrete.pdf). The expanded text is distinguished from the 2024 conference publication.
